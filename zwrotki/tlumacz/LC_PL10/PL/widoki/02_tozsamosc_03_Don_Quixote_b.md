# Grzesznik #03: Don Quixote — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Don Quixote** (돈키호테) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] Heishou Pack - Wei Branch — Don Quixote — 흑수 - 미
- ID Tożsamości: `10313` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 6 · HP bazowe: 82 · szybkość: 2–5 / 3–7 / 4–7 / 4–7
- odporności: Slash ×0,5 (Endured), Penetrate ×2 (Fatal), Hit ×1 (Normal) · słowa kluczowe: Rupture, Sinking

1. [Karta Tożsamości — tytuł] 흑수 - 미
   źródło: Personalities.json :: dataList[id=10313].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heishou Pack -\nWei Branch
   PL: Wataha Heishou -\nGałąź Wei
2. [Karta Tożsamości — nazwa] 돈키호테
   źródło: Personalities.json :: dataList[id=10313].name
   limit: do 40 znaków
   EN: Don Quixote
   PL: Don Quixote
3. [Karta Tożsamości — nazwa z tytułem] 돈키호테
   źródło: Personalities.json :: dataList[id=10313].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 돈키호테의 열세번째 인격
   źródło: Personalities.json :: dataList[id=10313].desc
   limit: do 120 znaków
   EN: Don Quixote's 13th Identity
   PL: Trzynasta Tożsamość Don Quixote
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 돌파
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=1].name ; dataList[id=1031301].levelList[level=2].name ; dataList[id=1031301].levelList[level=4].name
   kontekst: grzech: Lust · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Breakthrough
   PL: Przełamanie
6. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL:
7. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +1 [Sinking] Count
   PL:
8. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL:
9. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL:
10. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">대상의 [Burst]과 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Burst], [Sinking]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">If target has 6+ ([Burst] + [Sinking]), Coin Power +1</style>
   PL:
11. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1031301].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count<style="highlight"></style>
   PL:
12. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1031301].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +1 [Sinking] Count<style="highlight"></style>
   PL:
13. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1031301].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL:
14. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1031301].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]<style="highlight"></style>
   PL:
15. [Umiejętność 1 (×3) (ulepszenie 4) — opis] <style="highlight">대상에게 [CrushMarks]이 있으면, 피해량 +25%</style>\n대상의 [Burst]과 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=4].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CrushMarks], [Burst], [Sinking]
   znaczenie tagów: [CrushMarks] = 파쇄흔 / Shattermark; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">If target has [CrushMarks], deal +25% damage</style>\n<style="highlight">Coin Power +1 for every 6 ([Burst] + [Sinking]) on target (max 2)</style>
   PL:
16. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 파죽지세
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=1].name ; dataList[id=1031302].levelList[level=2].name ; dataList[id=1031302].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Hit · moc bazowa: 4 · monety: 3 (+4)
   limit: do 50 znaków
   EN: Seize the Momentum, Shatter the Wall
   PL: Niepowstrzymany impet
17. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
20. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
21. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">대상의 [Burst]과 [Sinking]의 합이 6 이상이면, 코인 위력 +1\n[StartBattle] 자신에게 [GrownHorns]이 있으면, 이 스킬의 마지막 코인이 [SuperCoin]으로 변경됨</style>
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=2].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Burst], [Sinking], [StartBattle], [GrownHorns], [SuperCoin]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: <style="highlight">If target has 6+ ([Burst] + [Sinking]), Coin Power +1\n[StartBattle] If this unit has [GrownHorns], convert the last Coin of this Skill into [SuperCoin]</style>
   PL:
22. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1031302].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1031302].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=2].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=2].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 자신에게 [GrownHorns]이 있으면, 수치 1당 이 코인 최종 피해량의 5%만큼 참격 피해 (최대 15%)</style>
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=2].coinlist[#2].coindescs[#2].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [GrownHorns]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]
   EN: <style="highlight">[OnSucceedAttack] Deal Slash damage equal to 5% of this Coin's final damage for every [GrownHorns] Stack on this unit (max 15%)</style>
   PL:
27. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 대상의 [Burst]과 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[StartBattle] 자신에게 [GrownHorns]이 있으면, 이 스킬의 마지막 코인이 [SuperCoin]으로 변경되고 <style="highlight">수치 1당 마지막 코인의 피해량 +5% (최대 15%)</style>
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=4].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Burst], [Sinking], [StartBattle], [GrownHorns], [SuperCoin]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: <style="highlight">Coin Power +1 for every 6 ([Burst] + [Sinking]) on target (max 2)</style>\n[StartBattle] If this unit has [GrownHorns], convert the last Coin of this Skill into [SuperCoin]; <style="highlight">the last Coin deals +5% damage for every [GrownHorns] Stack on this unit (max 15%)</style>
   PL:
28. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] <style="highlight">2</style> 부여
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Burst]
   PL:
29. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] <style="highlight">2</style> 부여
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Sinking]
   PL:
30. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신에게 [GrownHorns]이 있으면, 수치 1당 이 코인 최종 피해량의 <style="highlight">10%</style>만큼 참격 피해 (최대 <style="highlight">30%</style>)
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [GrownHorns]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]
   EN: [OnSucceedAttack] Deal Slash damage equal to <style="highlight">10%</style> of this Coin's final damage for every [GrownHorns] Stack on this unit (max <style="highlight">30%</style>)
   PL:
31. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 파쇄각 [破碎角]
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=3].name ; dataList[id=1031303].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Hit · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Crushing Horns [破碎角]
   PL: Kruszące rogi
32. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 대상의 [Burst]과 [Sinking]의 합이 6 이상이면, 코인 위력 +1\n[StartBattle] 자신에게 [GrownHorns]이 있으면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] [GrownHorns] 3 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=3].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [Sinking], [StartBattle], [GrownHorns], [SuperCoin], [WhenUse]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]
   EN: If target has 6+ ([Burst] + [Sinking]), Coin Power +1\n[StartBattle] If this unit has [GrownHorns], convert all Coins of this Skill into [SuperCoin]\n[WhenUse] Gain 3 [GrownHorns]
   PL:
33. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL:
36. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL:
37. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 1 — opis] 대상에게 패닉 타입 변경 효과가 있으면, 수치 1당 피해량 +5% (최대 15%)
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=3].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: - If target has any of the Panic type changing effects, +5% damage for every Stack (max 15%)
   PL:
38. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 25%만큼 참격 피해
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal (25% of this Coin's final damage) Slash damage
   PL:
39. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [CrushMarks] 3 부여
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=3].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [CrushMarks]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CrushMarks] = 파쇄흔 / Shattermark
   EN: [OnSucceedAttack] Inflict 3 [CrushMarks] next turn
   PL:
40. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 대상의 [Burst]과 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[StartBattle] 자신에게 [GrownHorns]이 있으면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경되고 <style="highlight">수치 1당 피해량 +10% (최대 30%)</style>\n[WhenUse] [GrownHorns] 3 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=4].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Burst], [Sinking], [StartBattle], [GrownHorns], [SuperCoin], [WhenUse]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]
   EN: <style="highlight">Coin Power +1 for every 6 ([Burst] + [Sinking]) on target (max 2)</style>\n[StartBattle] If this unit has [GrownHorns], convert all Coins of this Skill into [SuperCoin] and <style="highlight">deal +10% damage for every [GrownHorns] Stack on this unit (max 30%)</style>\n[WhenUse] Gain 3 [GrownHorns]
   PL:
41. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">+2</style> [Burst] Count
   PL:
42. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">+2</style> [Sinking] Count
   PL:
43. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL:
44. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]<style="highlight"></style>
   PL:
45. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 1 — opis] 대상에게 패닉 타입 변경 효과가 있으면, 수치 1당 피해량 <style="highlight">+10%</style> (최대 <style="highlight">30%</style>)
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: - If target has any of the Panic type changing effects, <style="highlight">+10%</style> damage for every Stack (max <style="highlight">30%</style>)
   PL:
46. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 25%만큼 참격 피해\n<style="highlight">- 대상에게 [CrushMarks]이 있으면 효과가 강화되어, 대신 50%만큼 참격 피해</style>
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [CrushMarks]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CrushMarks] = 파쇄흔 / Shattermark
   EN: [OnSucceedAttack] Deal (25% of this Coin's final damage) Slash damage\n<style="highlight">- If target has [CrushMarks], strengthen this effect and deal (50% of this Coin's final damage) Slash damage instead
   PL:
47. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [CrushMarks] 3 부여\n<style="highlight">- 대상에게 패닉 타입 변경 효과가 있으면, 추가로 대상의 [Sinking] 횟수 3 증가 (턴당 1회)</style>
   źródło: Skills_personality-03.json :: dataList[id=1031303].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [CrushMarks], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [CrushMarks] = 파쇄흔 / Shattermark; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [CrushMarks] next turn\n<style="highlight">- If target has any of the Panic type changing effects, inflict +3 [Sinking] Count (once per turn)</style>
   PL:
48. [Obrona (ulepszenia 1,4) — nazwa] 가로막는 것들을 모조리 박살내주겠네!
   źródło: Skills_personality-03.json :: dataList[id=1031304].levelList[level=1].name ; dataList[id=1031304].levelList[level=4].name
   kontekst: grzech: Glut. · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 60 znaków
   EN: I shall crush all that standeth in our way!
   PL: Zmiażdżę wszystko, co nam drogę zastępuje!
49. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 다음 턴에 [GrownHorns] 3 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [GrownHorns]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]
   EN: [DuelCounter] \n[WhenUse] Gain 3 [GrownHorns] next turn
   PL:
50. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n<style="highlight">대상의 [Burst]과 [Sinking]의 합 3당, 최종 위력 +1 (최대 3)</style>\n[WhenUse] 다음 턴에 [GrownHorns] 3 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031304].levelList[level=4].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [Burst], [Sinking], [WhenUse], [GrownHorns]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]
   EN: [DuelCounter]\n<style="highlight">Final Power +1 for every 3 ([Burst] + [Sinking]) on target (max 3)</style>\n[WhenUse] Gain 3 [GrownHorns] next turn
   PL:
53. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031304].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031304].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [Pasywka bojowa (od ulepszenia 1) — nazwa] 망양지탄 [亡羊之嘆]
   źródło: Passives.json :: dataList[id=1031302].name
   limit: do 50 znaków
   EN: Lament of the Lost Sheep [亡羊之嘆]
   PL: Lament nad zagubioną owcą
56. [Pasywka bojowa (od ulepszenia 1) — opis] 홍원 군주 홍루와 [HeishouCombo] 발동 시, 홍원 군주 홍루가 [HeishouComboCountHonglu]으로 아래 효과 얻음\n- 스킬로 [Burst] 위력 또는 횟수 부여 시, [Sinking] 1 부여 (턴당 3회)\n\n대기 해제 또는 복귀로 등장한 턴에 [GrownHorns] 3 얻음
   źródło: Passives.json :: dataList[id=1031302].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [HeishouCombo], [HeishouComboCountHonglu], [Burst], [Sinking], [GrownHorns]
   znaczenie tagów: [HeishouCombo] = 존명 / Exalted Command; [HeishouComboCountHonglu] = 흑수환염[黑獣丸染] / Heishou Bolus Contamination [黑獣丸染]; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]
   EN: When activating [HeishouCombo], The Lord of Hongyuan Hong Lu gains the following effect as the [HeishouComboCountHonglu] effect:\n- Inflict 1 [Sinking] upon inflicting [Burst] Potency or Count by using a Skill (3 times per turn)\n\nOn the turn this unit Substituted or Returned to the field, gain 3 [GrownHorns]
   PL:
57. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 홍원 군주 홍루가 특수 효과를 얻음
   źródło: Passives.json :: dataList[id=1031302].summary
   limit: do 120 znaków
   EN: The Lord of Hongyuan Hong Lu gains special effect
   PL:
58. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Glut., posiadane 3× Gloom) — nazwa] 발파각쇄
   źródło: Passives.json :: dataList[id=1031301].name
   limit: do 40 znaków
   EN: Explosive Battering Ram
   PL: Wybuchowy taran
59. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Glut., posiadane 3× Gloom) — opis] 대상의 [Burst]과 [Sinking]의 합 2당 피해량 +1% (최대 15%)\n- 정신력이 없는 대상이면, 이 효과와 최댓값이 2배로 증가\n\n자신에게 [GrownHorns]이 있으면, 적을 공격할 때 기본 스킬 마지막 코인의 피해량 +10%\n- 수비 스킬을 장착한 스킬 슬롯 공격 시, 대신 마지막 코인의 피해량 +20%\n- 합 가능 수비 스킬과 합 진행 시, 추가로 합 위력 +1
   źródło: Passives.json :: dataList[id=1031301].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [Sinking], [GrownHorns]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]
   EN: Deal +1% damage for every 2 ([Burst] + [Sinking]) on target (max 15%)\n- Double this effect and max value against Non-SP targets\n\nIf this unit has [GrownHorns], the last coin of this unit's Base Skills deals +10% damage\n- When attacking Skill Slots equipped with a Defense Skill, the last Coin deals +20% damage instead\n- When Clashing against a Clashable Guard Skill, Clash Power +1
   PL:
60. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Glut., posiadane 3× Gloom) — podsumowanie] 대상의 [Burst], [Sinking]에 비례하여 피해량이 증가\n[GrownHorns]이 있으면, 기본 스킬 마지막 코인 피해량이 증가
   źródło: Passives.json :: dataList[id=1031301].summary
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [Sinking], [GrownHorns]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]
   EN: Deal more damage based on [Burst] and [Sinking] on target\nIf this unit has [GrownHorns], the last Coin of this unit's Base Skills deals more damage
   PL:
61. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Glut., posiadane 3× Gloom) — nazwa] 발파각쇄
   źródło: Passives.json :: dataList[id=1031311].name
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
62. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Glut., posiadane 3× Gloom) — opis] <style="highlight">대상의 정신력이 0 미만이면, 피해량이 (-대상의 정신력/3)%만큼 증가 (최대 15%, 소수점 버림)</style>\n\n대상의 [Burst]과 [Sinking]의 합 2당 피해량 +1% (최대 15%)\n- 정신력이 없는 대상이면, 이 효과와 최댓값이 2배로 증가\n\n자신에게 [GrownHorns]이 있으면, 적을 공격할 때 기본 스킬 마지막 코인의 피해량 <style="highlight">+15%</style>\n- 수비 스킬을 장착한 스킬 슬롯 공격 시, 대신 마지막 코인의 피해량 <style="highlight">+30%</style>\n- 합 가능 수비 스킬과 합 진행 시, 추가로 합 위력 <style="highlight">+3</style>
   źródło: Passives.json :: dataList[id=1031311].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Burst], [Sinking], [GrownHorns]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [GrownHorns] = 발각[發角] / Burgeoning of Horns [發角]
   EN: <style="highlight">Deal (-Target's SP / 3)% more damage against targets at less than 0 SP (max 15%, rounded down)</style>\n\nDeal +1% damage for every 2 ([Burst] + [Sinking]) on target (max 15%)\n- Double this effect and max value against Non-SP targets\n\nIf this unit has [GrownHorns], the last coin of this unit's Base Skills deals <style="highlight">+15%</style> damage\n- When attacking Skill Slots equipped with a Defense Skill, the last Coin deals <style="highlight">+30%</style> damage instead\n- When Clashing against a Clashable Guard Skill, Clash Power <style="highlight">+3</style>
   PL:
63. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Glut., posiadane 3× Gloom) — podsumowanie] 대상의 [Burst], [Sinking]에 비례하여 피해량이 증가\n[GrownHorns]이 있으면, 기본 스킬 마지막 코인 피해량이 증가
   źródło: Passives.json :: dataList[id=1031311].summary
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
64. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Glut., posiadane 3× Gloom) — nazwa] 살을 뚫고 자라나는 뿔
   źródło: Passives.json :: dataList[id=1031321].name
   limit: do 40 znaków
   EN: Flesh-Rending Horn Growth
   PL: Róg rozdzierający ciało
65. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Glut., posiadane 3× Gloom) — opis] 속도가 가장 빠른 아군이 [Burst] 횟수 또는 [Sinking] 횟수를 2 이상 보유한 적에게 기본 공격 스킬 적중 시, [DefenseDown] 1 부여 (턴당 2회)
   źródło: Passives.json :: dataList[id=1031321].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [Burst], [Sinking], [DefenseDown]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Ally with the fastest Speed: On Hit using a Base Attack Skill against enemies that have 2+ [Burst] Count or [Sinking] Count, inflict 1 [DefenseDown] (2 times per turn)
   PL:
66. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Glut., posiadane 3× Gloom) — podsumowanie] [Burst], [Sinking] 보유한 적에게 기본 공격 스킬 적중 시, [DefenseDown] 1 부여
   źródło: Passives.json :: dataList[id=1031321].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Burst], [Sinking], [DefenseDown]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: On Hit using a Base Attack Skill against enemies that have [Burst] or [Sinking], inflict 1 [DefenseDown]
   PL:
67. [Kwestia głosowa [get_10313_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=get_10313_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
68. [Kwestia głosowa [get_10313_1] (Identity Acquisition)] 그대들… 참으로 덥다는게요…? 본인은 으으으, 지금 당장에라도 얼어죽을 것 같소만… 에취!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=get_10313_1].dlg
   limit: do 160 znaków
   EN: Ye jest, surely... how can ye speak of heat...? By my troth, *groan* I could perish of cold this very moment... Achoo!
   PL: Wam… zaprawdę jest gorąco…? Ja zaś, brrr, zaraz chyba zamarznę na śmierć… Apsik!
69. [Kwestia głosowa [lobby_morning_10313_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=lobby_morning_10313_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
70. [Kwestia głosowa [lobby_morning_10313_1] (Morning Greeting)] 그거 아시는가…? 새카만 밤보다… 후우우… 이제 막 해가 뜨는 지금 이 순간이 가장 춥다네… 이제야 좀 따듯해질 줄 알았건만, 으으…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=lobby_morning_10313_1].dlg
   limit: do 290 znaków
   EN: Knowest thou this, perchance...? Cold as the dark of night may be... *shiver* 'tis this very moment when the first light breaketh, that the chill is the fiercest... I had hoped 'twould have warmed by now, but alas! *groan*
   PL: Czy wiesz…? Nie czarna noc… fuuu… lecz ta oto chwila, gdy wschodzi słońce, jest najzimniejsza… A myślałam, że wreszcie się ociepli, brrr…
71. [Kwestia głosowa [lobby_noon_10313_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=lobby_noon_10313_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
72. [Kwestia głosowa [lobby_noon_10313_1] (Afternoon Greeting)] 왜 여기를 봐도 저기를 봐도 하나 같이 차가운 먹거리만 파는지. …허엇! 이 냄새는…?! 아아니, 이 계절, 이 날씨에도 고래빵 장수가 나와있다니! 도, 도도돈이… 그, 그대. 남는 동전 좀 있는가?
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=lobby_noon_10313_1].dlg
   limit: do 310 znaków
   EN: Wherefore doth every shop about sell naught but cold food? ... Aah! That scent, could it be...?! Even in this season and weather, a whale-bread merchant maketh trade! C-c-coin, coin... Ho, friend... Hast thou any coin to spare, perchance?
   PL: Czemuż gdzie nie spojrzeć, wszędzie sprzedają jeno zimne jadło? …Ojej! Ten zapach…?! Nie może być, w tej porze roku, w tę pogodę wyszedł handlarz wielorybich wafelków! P-p-pieniążki… T-ty. Masz może zbędną monetę?
73. [Kwestia głosowa [lobby_night_10313_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=lobby_night_10313_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
74. [Kwestia głosowa [lobby_night_10313_1] (Evening Greeting)] 으음… 밤은 춥네… 이럴 때는 따끈한 이불을 둘둘 둘러싸고 구석에서 자는 것이 제일… 아… 나가야만 하는가…? 아, 알았네… 준비하겠네…\n저, 이불이 딱 알맞게 데워져서… 5분만 더… 있다가 가면 안 되겠는가?
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=lobby_night_10313_1].dlg
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Nngh... the night air chilleth to the bone... At times such as this, naught beats curling beneath a toasty blanket and drifting to slumber... Ahh... must I head out...? V-very well... I shall prepare...\nBut this blanket hath been warmed to such perfection... Prithee, just 5 minutes more... might we tarry but so long?
   PL: Hmm… noc jest zimna… W taką porę najlepiej owinąć się ciepłą kołdrą i spać w kąciku… Ach… muszę wyjść…? D-dobrze… już się szykuję…\nTylko że kołdra nagrzała się w sam raz… Czy nie mogłabym zostać… jeszcze pięć minut?
75. [Kwestia głosowa [smalltalk_10313_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=smalltalk_10313_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
76. [Kwestia głosowa [smalltalk_10313_1] (Chatter #1)] 있잖소, 옛날에는 말일세…? 본인도 이곳 저곳을 누비면서 여행이란 걸 한 적이 있었던 것 같네. 처음 보는 곳도 가보고… 무시무시하다는 맹수도…\n으으! 미환으로 뿔이 솟은 날 부터, 자꾸 이런 다네. 대체 본인은 그렇게 무서운 일을 어떻게 잘도 하고 다녔을지…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=smalltalk_10313_1].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hearken to me. In days of yore, I, too, traversed lands afar and wide. I beheld sights unseen... and faced beasts most fearsome...\nNngh! Ever since the Wei Bolus hath wrought these horns upon me, oft do I find my mind in a haze—how had I ever the mettle for such feats?
   PL: Wiesz, dawniej…? Zdaje się, że i ja przemierzałam różne strony, podróżując. Byłam w miejscach, których nigdy nie widziałam… a straszliwe bestie…\nBrrr! Odkąd pigułka Wei wypuściła mi rogi, ciągle tak mam. Jakimże cudem robiłam tak straszne rzeczy?
77. [Kwestia głosowa [smalltalk_10313_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=smalltalk_10313_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
78. [Kwestia głosowa [smalltalk_10313_2] (Chatter #2)] 우리의 쓸모는 앞을 막아서는 모든 것들을 부숴 길을 여는 것에 있는데, 어휴… 그런 무서운 일을 어찌 맨정신에 하겠는가.\n쓰임이 있어야 할 때는 재갈을 쥔 주군께서 우리의 목줄을 당기시지. 그러면 마치 뭔가에라도 쫓기는 듯이 초조해지면서… 앞에 놓인 것들에겐 아무런 두려움이 느껴지지 않아진다네.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=smalltalk_10313_2].dlg
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Our worth lieth in shattering all that blocketh the path ahead, *sigh* but alas, who among us could perform such frightful toil with a sound mind? When our lord hath need of us, he draweth the leash tight. Then, forsooth, a fretful disquiet taketh hold, as though some unseen burden driveth us onward... and naught doth seem too fearsome anymore.
   PL: Nasza przydatność polega na tym, by kruszyć wszystko, co zastępuje drogę, i ją otwierać, ale ojej… któż by robił tak straszne rzeczy na trzeźwo?\nGdy jesteśmy potrzebne, nasz pan, który trzyma cugle, ściąga nam obroże. Wtedy ogarnia nas niepokój, jakby coś nas goniło… i przestajemy się bać tego, co przed nami.
79. [Kwestia głosowa [smalltalk_10313_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=smalltalk_10313_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
80. [Kwestia głosowa [smalltalk_10313_3] (Chatter #3)] …헛?! 시, 실례했네… 잠깐 정신을 놓으면 옆에 있는 사람한테 뿔로 들이받고 싶어져서… 그, 저… 부탁이 있네만. 혹시 커다란 마대자루에 짚을 한가득 넣어서 가져다 줄 수 있는가?\n이, 이게… 한 번 시작하면 멈추기가 힘들어서… 잘못하면 그대를 들이 받고 다리뼈를 부술지도 모르네. 부, 부탁함세!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=smalltalk_10313_3].dlg
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Eep?! A-apologies... Whenever my mind wandereth, I am seized with the urge to ram whatever standeth nigh... Pray, I have a favor to ask of thee. Couldst thou fetch me a sack stuffed with straw?\nTh-this habit of mine... Once I begin, 'tis nigh impossible to cease... I would fain not ram thee, lest thy shinbone be broken. P-prithee, make speed!
   PL: …Ojej?! P-przepraszam… Gdy na chwilę odpłynę, mam ochotę wziąć na rogi tego, kto stoi obok… T-to, tego… mam prośbę. Mógłbyś przynieść wielki wór wypchany słomą?\nT-to… jak raz się zacznie, trudno przestać… Jeszcze cię staranuję i połamię ci kości nóg. P-proszę cię!
81. [Kwestia głosowa [smalltalk_10313_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=smalltalk_10313_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
82. [Kwestia głosowa [smalltalk_10313_4] (Post-Uptie Chat 1)] 등 뒤가… 싸늘해… 빨리, 빨리…! 저들을 뚫고, 앞으로 나아가야 하네! 자! 충파각(衝破角) 앞으로!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=smalltalk_10313_4].dlg
   limit: do 180 znaków
   EN: A chill... creepeth up my back... Haste ye...! We must break through their ranks and press onward! Come! Forth, Battering Ram Horns(衝破角)!
   PL: Za plecami… chłód… Szybko, szybko…! Trzeba się przez nich przebić i iść naprzód! Nuże! Taranujące rogi, naprzód!
83. [Kwestia głosowa [smalltalk_10313_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=smalltalk_10313_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
84. [Kwestia głosowa [smalltalk_10313_5] (Post-Uptie Chat 2)] 하아… 전투 중에는 눈 앞이 잘 보이지 않네. 앞에서 그렇게 휘적이고 있으면, 자꾸, 자꾸 들이받고 싶어지니 주의하게!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=smalltalk_10313_5].dlg
   limit: do 210 znaków
   EN: Haah... Mine eyes oft grow dim amidst the heat of battle. Be warned and thrash not thus before me, lest I, peradventure, fail to resist the urge to ram thee!
   PL: Haa… W walce słabo widzę, co przede mną. Jak będziesz się tak przede mną szamotać, będę mieć coraz większą ochotę cię staranować, przeto uważaj!
85. [Kwestia głosowa [neglect_10313_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=neglect_10313_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
86. [Kwestia głosowa [neglect_10313_1] (Idle)] 다들… 어디 가셨는가…? 으음… 혼자, 혼자 있으면 불안한데… 로시난테…? 본인에게 재밌는 이야기라도 해주시게…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=neglect_10313_1].dlg
   limit: do 240 znaków
   EN: Ho, ye... Whither have ye gone to...? Nngh... To be alone, devoid of company, doth trouble me... Rocinante...? Prithee, spin now a tale most wondrous that mine heart may find solace...
   PL: Gdzież wszyscy się podziali…? Hmm… Samej mi niespokojnie… Rosynancie…? Opowiedz mi choć jakąś zabawną historię…
87. [Kwestia głosowa [gacksung_10313_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=gacksung_10313_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
88. [Kwestia głosowa [gacksung_10313_1] (Uptying)] 돌아갈 필요는 없네!\n자, 앞으로 달려가시게! 양 떼가 그대들을 가로막는 모든 것들을 박살 내줄 테니!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=gacksung_10313_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn back not, I say!\nThere, forward ye charge! The pack of sheep shall break and shatter all that standeth before ye!
   PL: Nie trzeba zawracać!\nNuże, biegnijcie naprzód! Stado owiec rozbije w drzazgi wszystko, co zastępuje wam drogę!
89. [Kwestia głosowa [formation_10313_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=formation_10313_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
90. [Kwestia głosowa [formation_10313_1] (Deployment)] 으음, 미의 출진이로군… 읏, 추워…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=formation_10313_1].dlg
   limit: do 120 znaków
   EN: Hmm, time for the Wei to join the fray... *groan* 'tis cold...
   PL: Hmm, Wei wyruszają do boju… Uch, zimno…
91. [Kwestia głosowa [battleentry_10313_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battleentry_10313_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
92. [Kwestia głosowa [battleentry_10313_1] (Stage Entry)] 후우… 가보실까!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battleentry_10313_1].dlg
   limit: do 120 znaków
   EN: Whew... Let us go forth!
   PL: Fuu… W drogę!
93. [Kwestia głosowa [battle_select_10313_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_select_10313_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
94. [Kwestia głosowa [battle_select_10313_1] (Viewed in Battle)] 가세!!!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_select_10313_1].dlg
   limit: do 120 znaków
   EN: Charge!!
   PL: Naprzód!!!
95. [Kwestia głosowa [battle_endcommand_10313_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_endcommand_10313_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
96. [Kwestia głosowa [battle_endcommand_10313_1] (Commencing Attack)] 초전, 박살!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_endcommand_10313_1].dlg
   limit: do 120 znaków
   EN: Topple them ere the battle is afoot!
   PL: Od razu, w drzazgi!
97. [Kwestia głosowa [battle_enemy_break_10313_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_enemy_break_10313_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
98. [Kwestia głosowa [battle_enemy_break_10313_1] (Enemy Stagger)] 골이 어질어질할테지!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_enemy_break_10313_1].dlg
   limit: do 120 znaków
   EN: Doth not thy brainpan rattle from within?
   PL: Pewnie ci się w głowie kręci!
99. [Kwestia głosowa [battle_break_10313_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_break_10313_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
100. [Kwestia głosowa [battle_break_10313_1] (Staggered)] 크윽…!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_break_10313_1].dlg
   limit: do 120 znaków
   EN: Hrrk...!
   PL: Khh…!
101. [Kwestia głosowa [battle_kill_10313_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_kill_10313_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
102. [Kwestia głosowa [battle_kill_10313_1] (Enemy Killed)] 와르르 무너지는군!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_kill_10313_1].dlg
   limit: do 120 znaków
   EN: Down they crumble!
   PL: Wali się z łoskotem!
103. [Kwestia głosowa [battle_dead_10313_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_dead_10313_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
104. [Kwestia głosowa [battle_dead_10313_1] (Death)] 헛?! 아, 아… 본인… 죽는겐가?
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_dead_10313_1].dlg
   limit: do 120 znaków
   EN: Gah?! Aah... Is... is this... mine end?
   PL: Hę?! A, a… czyżbym… umierała?
105. [Kwestia głosowa [choice_success_p_10313_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=choice_success_p_10313_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
106. [Kwestia głosowa [choice_success_p_10313_2] (Check Passed)] 어엇… 그, 잘 되었는가?
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=choice_success_p_10313_2].dlg
   limit: do 120 znaków
   EN: Oh... W-was that... a success, perchance?
   PL: Ojej… u-udało się?
107. [Kwestia głosowa [choice_fail_n_10313_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=choice_fail_n_10313_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
108. [Kwestia głosowa [choice_fail_n_10313_1] (Check Failed)] 힉?! 이, 이, 이거 미안하네…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=choice_fail_n_10313_1].dlg
   limit: do 120 znaków
   EN: Eeek?! F-f-forgive me...!
   PL: Hiii?! P-p-przepraszam…
109. [Kwestia głosowa [battle_clear_10313_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_clear_10313_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
110. [Kwestia głosowa [battle_clear_10313_1] (Victory Cry)] 후우, 후우… 이제 가만히 있어도 괜찮은 겐가? 더, 더 안 쫓아오나…? 휴, 어깨도 얼얼하고… 어디… 우왓?! 이, 이것들을 내가 쓸고 지나왔군 그래…!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_clear_10313_1].dlg
   limit: do 230 znaków
   EN: *pant* *pant* Is it safe to halt here? A-are there yet more upon my heels...? Whew, my shoulders ache grievously... Let's see... Lo! It seemeth I have swept past these wretches!
   PL: Fuu, fuu… Mogę już stać w miejscu? N-nie gonią mnie już…? Uff, ramiona mnie pieką… Zobaczmy… Ojej?! T-toż ja ich wszystkich zmiotłam po drodze…!
111. [Kwestia głosowa [battle_clear_ex_10313_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_clear_ex_10313_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
112. [Kwestia głosowa [battle_clear_ex_10313_1] (Extra Conditions Fulfilled)] 자아! 양 떼들이여! 멈추지 마시게! 멈추는 순간 물어 뜯길 것이야! 그대들의, 본인의 두꺼운 뿔을 믿고 앞으로 계속 달려나가세!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_clear_ex_10313_1].dlg
   limit: do 200 znaków
   EN: Hark, fellow herd of mine! Tarry not in your tracks, lest the jaws of our enemies close on us! Put your trust in your mighty horns, and charge forth!
   PL: Nuże! Owce, stado moje! Nie stawajcie! Kto stanie, tego rozszarpią! Zaufajcie swoim i moim grubym rogom i pędźmy dalej naprzód!
113. [Kwestia głosowa [battle_defeat_10313_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_defeat_10313_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
114. [Kwestia głosowa [battle_defeat_10313_1] (Defeat Wail)] 저기… 아직 본인의 시력이 돌아오지 않아서 그러는데, 저기 저어쪽에 쌓여있는 시체들은 적들인가, 아니면…\n아… 그런가. 그건… 슬프고 무서운 일이군, 그래…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Heishou_10313.json :: dataList[id=battle_defeat_10313_1].dlg
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Say... My sight is yet to return. Are those bodies piled yonder the dead of our foes, or...?\nAh, I see. 'Tis... a grievous and terrible thing, forsooth...
   PL: Słuchaj… wzrok jeszcze mi nie wrócił, więc pytam: te trupy, co leżą tam stosem, to wrogowie, czy…\nAch… tak. To… smutne i straszne, zaiste…

## [000] The Index Proxy - Effloresced E.G.O:: Procuration — Don Quixote — 검지 대행자 - 개화 E.G.O:: 대행
- ID Tożsamości: `10314` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 76 · szybkość: 2–5 / 2–6 / 3–6 / 3–6
- odporności: Slash ×0,5 (Endured), Penetrate ×2 (Fatal), Hit ×1 (Normal) · słowa kluczowe: Poise, Sinking

115. [Karta Tożsamości — tytuł] 검지 대행자 -\n개화 E.G.O::\n대행
   źródło: Personalities.json :: dataList[id=10314].title
   limit: do 70 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Index Proxy - \nEffloresced E.G.O::\nProcuration
   PL: Pełnomocnik Wskaziciela -\nRozkwitłe E.G.O::\nPełnomocnictwo
116. [Karta Tożsamości — nazwa] 돈키호테
   źródło: Personalities.json :: dataList[id=10314].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Karta Tożsamości — nazwa z tytułem] 돈키호테
   źródło: Personalities.json :: dataList[id=10314].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Karta Tożsamości — opis] 돈키호테의 열네번째 인격
   źródło: Personalities.json :: dataList[id=10314].desc
   limit: do 120 znaków
   EN: Don Quixote's 14th Identity
   PL:
119. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 머리 으깨기
   źródło: Skills_personality-03.json :: dataList[id=1031401].levelList[level=1].name ; dataList[id=1031401].levelList[level=2].name ; dataList[id=1031401].levelList[level=4].name
   kontekst: grzech: Lust · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Skull Crushing
   PL: Miażdżenie czaszki
120. [Umiejętność 1 (×3) (ulepszenie 1) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +10%\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031401].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetMarkToEnemy], [WhenUse], [Breath]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +10% damage\n[WhenUse] Gain +1 [Breath] Count
   PL:
121. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-03.json :: dataList[id=1031401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]
   PL:
123. [Umiejętność 1 (×3) (ulepszenie 2) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +10%\n<style="highlight">자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-03.json :: dataList[id=1031401].levelList[level=2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +10% damage\n<style="highlight">At 6+ ([Breath] on self + [Sinking] on target), Coin Power +1</style>\n[WhenUse] Gain +<style="highlight">2</style> [Breath] Count
   PL:
124. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031401].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1031401].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031401].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1031401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]<style="highlight"></style>
   PL:
126. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, <style="highlight">최종 위력 +1</style>, 피해량 <style="highlight">+15%</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-03.json :: dataList[id=1031401].levelList[level=4].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], <style="highlight">Final Power +1</style> and deal <style="highlight">+15%</style> damage\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Gain +2 [Breath] Count
   PL:
127. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] 자신의 [Breath] 횟수 1 증가</style>
   źródło: Skills_personality-03.json :: dataList[id=1031401].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Breath]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Breath] = 호흡 / Poise
   EN: <style="highlight">[CriticalOnSucceedAttack] Gain +1 [Breath] Count</style>
   PL:
128. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 조,조용히 하시게
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=1].name ; dataList[id=1031402].levelList[level=2].name ; dataList[id=1031402].levelList[level=4].name
   kontekst: grzech: Pride · typ: Hit · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: B-be Thee Silent
   PL: C-ciszej, waćpanie
129. [Umiejętność 2 (×2) (ulepszenie 1) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 합 위력 +1\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetMarkToEnemy], [WhenUse], [Breath]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], Clash Power +1\n[WhenUse] Gain 3 [Breath]
   PL:
130. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
131. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count
   PL:
132. [Umiejętność 2 (×2) (ulepszenie 2) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 합 위력 +1\n<style="highlight">자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=2].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], Clash Power +1\n<style="highlight">At 6+ ([Breath] on self + [Sinking] on target), Coin Power +1</style>\n[WhenUse] Gain 3 [Breath]
   PL:
133. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Sinking] 1 부여</style>
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [Sinking]</style>
   PL:
134. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=2].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1031402].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count<style="highlight"></style>
   PL:
136. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, <style="highlight">최종 위력 +1</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=4].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], <style="highlight">Final Power +1</style>\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Gain 3 [Breath]
   PL:
137. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] <style="highlight">2</style> 부여
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] [Sinking] 횟수 1 증가</style>
   źródło: Skills_personality-03.json :: dataList[id=1031402].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[CriticalOnSucceedAttack] Inflict +1 [Sinking] Count</style>
   PL:
140. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 빠,빨리 지령을 수행해야만…
   źródło: Skills_personality-03.json :: dataList[id=1031403].levelList[level=3].name ; dataList[id=1031403].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Hit · moc bazowa: 6 · monety: 2 (+6)
   limit: do 60 znaków
   EN: T-the Prescript Must be Fulfilled Anon...
   PL: T-trzeba czym prędzej wykonać Nakaz…
141. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 크리티컬 피해량 +20%\n자신의 [Breath]과 대상의 [Sinking]의 합 4당, 최종 위력 +1 (최대 2)\n[StartBattle] [UnlockBuff_Base] 단계가 2 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031403].levelList[level=3].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [StartBattle], [UnlockBuff_Base], [SuperCoin], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [UnlockBuff_Base] = 해금 / Unlock; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +20% damage on Critical Hit\nFinal Power +1 for every 4 ([Breath] on self + [Sinking] on target) (max 2)\n[StartBattle] At 2+ [UnlockBuff_Base] stage, convert all Coins of this Skill to [SuperCoin]s\n[WhenUse] Gain +3 [Breath] Count
   PL:
142. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031403].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL:
143. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [UnlockBuff_Base] 단계 1당 피해량 +20% (최대 60%)
   źródło: Skills_personality-03.json :: dataList[id=1031403].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnlockBuff_Base]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock
   EN: Deal +20% damage for every [UnlockBuff_Base] stage (max 60%)
   PL:
144. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031403].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking] and +1 [Sinking] Count
   PL:
145. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 3 — opis] [CriticalOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031403].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Sinking] = 침잠 / Sinking
   EN: [CriticalOnSucceedAttack] Inflict 1 [Sinking]
   PL:
146. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, <style="highlight">코인 위력 +1</style>, 크리티컬 피해량 <style="highlight">+40%</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 4당, 최종 위력 +1 (최대 <style="highlight">4</style>)\n[StartBattle] [UnlockBuff_Base] 단계가 2 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경되고 <style="highlight">[UnlockBuff_Base] 단계 1당 피해량 +20% (최대 60%)</style>\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n<style="highlight">- [UnlockBuff_Base] 단계만큼 [Breath] 추가로 얻음</style>
   źródło: Skills_personality-03.json :: dataList[id=1031403].levelList[level=4].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [StartBattle], [UnlockBuff_Base], [SuperCoin], [WhenUse]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [UnlockBuff_Base] = 해금 / Unlock; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], <style="highlight">Coin Power +1 and</style> deal +<style="highlight">40</style>% damage on Critical Hit\nFinal Power +1 for every 4 ([Breath] on self + [Sinking] on target) (max <style="highlight">4</style>)\n[StartBattle] At 2+ [UnlockBuff_Base] stage, convert all Coins of this Skill to [SuperCoin]s <style="highlight">and deal +20% damage for every [UnlockBuff_Base] stage (max 60%)</style>\n[WhenUse] Gain +3 [Breath] Count\n<style="highlight">- Gain [Breath] equal to current [UnlockBuff_Base] stage
   PL:
147. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]<style="highlight"></style>
   PL:
148. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [UnlockBuff_Base] 단계 1당 피해량 <style="highlight">+40%</style> (최대 <style="highlight">120%</style>)
   źródło: Skills_personality-03.json :: dataList[id=1031403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnlockBuff_Base]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock
   EN: Deal <style="highlight">+40%</style> damage for every [UnlockBuff_Base] stage (max <style="highlight">120%</style>)
   PL:
149. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여, [Sinking] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031403].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking] and +1 [Sinking] Count<style="highlight"></style>
   PL:
150. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 3 — opis] [CriticalOnSucceedAttack] [Sinking] 1 부여, <style="highlight">[Sinking] 횟수 1 증가</style>
   źródło: Skills_personality-03.json :: dataList[id=1031403].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Sinking] = 침잠 / Sinking
   EN: [CriticalOnSucceedAttack] Inflict 1 [Sinking] <style="highlight">and +1 [Sinking] Count</style>
   PL:
151. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — nazwa] 이 손으로 대신…
   źródło: Skills_personality-03.json :: dataList[id=1031405].levelList[level=1].name ; dataList[id=1031405].levelList[level=2].name ; dataList[id=1031405].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 4 · monety: 2 (+4)
   limit: do 60 znaków
   EN: Let These Hands be the Proxy with Which...
   PL: Te ręce w zastępstwie…
152. [Umiejętność 4 (×0) (ulepszenie 1) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +10%\n[WhenUse] 자신의 [Breath] 횟수 1 증가\n[EndSkill] 정신력 3 감소 (턴당 2회)
   źródło: Skills_personality-03.json :: dataList[id=1031405].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetMarkToEnemy], [WhenUse], [Breath], [EndSkill]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +10% damage\n[WhenUse] Gain +1 [Breath] Count\n[EndSkill] Lose 3 SP (2 times per turn)
   PL:
153. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-03.json :: dataList[id=1031405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031405].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Umiejętność 4 (×0) (ulepszenie 2) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +10%\n<style="highlight">자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 <style="highlight">2</style> 증가\n[EndSkill] 정신력 3 감소 (턴당 2회)
   źródło: Skills_personality-03.json :: dataList[id=1031405].levelList[level=2].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [EndSkill]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +10% damage\n<style="highlight">At 6+ ([Breath] on self + [Sinking] on target), Coin Power +1</style>\n[WhenUse] Gain +<style="highlight">2</style> [Breath] Count\n[EndSkill] Lose 3 SP (2 times per turn)
   PL:
156. [Umiejętność 4 (×0) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031405].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1031405].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
157. [Umiejętność 4 (×0) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031405].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1031405].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Umiejętność 4 (×0) (ulepszenie 4) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 <style="highlight">+15%</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[EndSkill] 정신력 3 감소 (턴당 2회)
   źródło: Skills_personality-03.json :: dataList[id=1031405].levelList[level=4].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [EndSkill]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +<style="highlight">15</style>% damage\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Gain +2 [Breath] Count\n[EndSkill] Lose 3 SP (2 times per turn)
   PL:
159. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] 자신의 [Breath] 횟수 1 증가</style>
   źródło: Skills_personality-03.json :: dataList[id=1031405].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
160. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — nazwa] 대행: 새기기
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=1].name ; dataList[id=1031406].levelList[level=2].name ; dataList[id=1031406].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Procuration: Engrave
   PL: Pełnomocnictwo: Wyryj
161. [Umiejętność 5 (×0) (ulepszenie 1) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +5%\n[WhenUse] [Breath] 3 얻음\n[EndSkill] 정신력 6 감소 (턴당 2회)
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetMarkToEnemy], [WhenUse], [Breath], [EndSkill]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +5% damage\n[WhenUse] Gain 3 [Breath]\n[EndSkill] Lose 6 SP (2 times per turn)
   PL:
162. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Umiejętność 5 (×0) (ulepszenie 2) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +5%\n<style="highlight">자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [Breath] 3 얻음\n[EndSkill] 정신력 6 감소 (턴당 2회)
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=2].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [EndSkill]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +5% damage\n<style="highlight">At 6+ ([Breath] on self + [Sinking] on target), Coin Power +1</style>\n[WhenUse] Gain 3 [Breath]\n[EndSkill] Lose 6 SP (2 times per turn)
   PL:
165. [Umiejętność 5 (×0) (ulepszenie 2) — moneta 1, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Sinking] 2 부여</style>
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[OnSucceedAttack] Inflict 2 [Sinking]</style>
   PL:
166. [Umiejętność 5 (×0) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=2].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Umiejętność 5 (×0) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1031406].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Umiejętność 5 (×0) (ulepszenie 4) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 <style="highlight">+10%</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] 3 얻음\n[EndSkill] 정신력 6 감소 (턴당 2회)
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=4].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [EndSkill]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +<style="highlight">10</style>% damage\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Gain 3 [Breath]\n[EndSkill] Lose 6 SP (2 times per turn)
   PL:
169. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] <style="highlight">2</style> 부여
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[CriticalOnSucceedAttack] [Sinking] 횟수 1 증가</style>
   źródło: Skills_personality-03.json :: dataList[id=1031406].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Umiejętność 6 (×0) (ulepszenia 3–4) — nazwa] 대행: 말살
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].name ; dataList[id=1031407].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Slash · moc bazowa: 5 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Procuration: Annihilate
   PL: Pełnomocnictwo: Zgładź
173. [Umiejętność 6 (×0) (ulepszenie 3) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +15%\n자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[EndSkill] 정신력 15 감소 (턴당 2회)
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [EndSkill]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +15% damage\nAt 6+ ([Breath] on self + [Sinking] on target), Coin Power +1\n[WhenUse] Gain +3 [Breath] Count\n[EndSkill] Lose 15 SP (2 times per turn)
   PL:
174. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL:
175. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
176. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
178. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 4, efekt 2 — opis] [UnlockBuff_Base] 단계 1당, 이 코인의 피해량 +20% (최대 60%)
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnlockBuff_Base]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock
   EN: This Coin deals +20% damage for every [UnlockBuff_Base] stage (max 60%)
   PL:
182. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 4, efekt 4 — opis] [CriticalOnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=3].coinlist[#3].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Sinking] = 침잠 / Sinking
   EN: [CriticalOnSucceedAttack] Inflict +1 [Sinking] Count
   PL:
184. [Umiejętność 6 (×0) (ulepszenie 4) — opis] 이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 <style="highlight">+25%</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n<style="highlight">- [UnlockBuff_Base] 단계만큼 [Breath] 추가로 얻음</style>\n[EndSkill] 정신력 15 감소 (턴당 2회)
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=4].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [UnlockBuff_Base], [EndSkill]
   znaczenie tagów: [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [UnlockBuff_Base] = 해금 / Unlock; [EndSkill] = [공격 종료시] / [Attack End]
   EN: If this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +<style="highlight">25</style>% damage\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Gain +3 [Breath] Count\n<style="highlight">- Gain [Breath] equal to current [UnlockBuff_Base] stage</style>\n[EndSkill] Lose 15 SP (2 times per turn)
   PL:
185. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL:
186. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 4, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 4, efekt 2 — opis] [UnlockBuff_Base] 단계 1당, 이 코인의 <style="highlight">위력 +1</style>, 피해량 <style="highlight">+40%</style> <style="highlight">(각각 최대 3, 최대 120%)</style>
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnlockBuff_Base]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock
   EN: This Coin gains <style="highlight">Power +1</style> and deals +<style="highlight">40</style>% damage for every [UnlockBuff_Base] stage <style="highlight">(max 3; max 120%)</style>
   PL:
193. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 4, efekt 4 — opis] [CriticalOnSucceedAttack] [Sinking] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-03.json :: dataList[id=1031407].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Sinking]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Sinking] = 침잠 / Sinking
   EN: [CriticalOnSucceedAttack] Inflict +<style="highlight">2</style> [Sinking] Count
   PL:
195. [Obrona (ulepszenia 1,4) — nazwa] 지령이 하사한 지령으로 만들어진 천
   źródło: Skills_personality-03.json :: dataList[id=1031404].levelList[level=1].name ; dataList[id=1031404].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: kontra · moc bazowa: 3 · monety: 3 (+3)
   limit: do 60 znaków
   EN: Prescript-granted, Prescript-woven Fabric
   PL: Tkanina utkana z Nakazów nadanych przez Nakaz
196. [Obrona (ulepszenie 1) — opis] [UnlockBuff_Base] 단계 1당, 최종 위력 +1 (최대 3)\n[StartBattle] 자신의 최대 체력의 10%만큼 보호막 얻음 (턴당 1회)\n- [KarmaOfIndexAlly] 5당 이 효과로 얻는 보호막 수치가 1%씩 감소하여, [KarmaOfIndexAlly] 수치가 50 이상이면 보호막 얻지 않음\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[EndBattle] [UnlockBuff_Base]이 없으면, [UnlockBuffAlly_1] 얻음 (턴당 1회)\n- [BlessingOfIndexPrescriptAlly]가 3으로 변경됨\n- 증가한 [BlessingOfIndexPrescriptAlly] 1당 다음 턴 시작 시 [KarmaOfIndexAlly] 5 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031404].levelList[level=1].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [StartBattle], [KarmaOfIndexAlly], [WhenUse], [Breath], [EndBattle], [UnlockBuffAlly_1], [BlessingOfIndexPrescriptAlly]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [StartBattle] = [전투 시작시] / [Combat Start]; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [EndBattle] = [턴 종료 시] / [Turn End]; [UnlockBuffAlly_1] = 해금 - I / Unlock - I; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript
   EN: Final Power +1 for every [UnlockBuff_Base] stage (max 3)\n[StartBattle] Gain Shield equal to 10% of max HP (once per turn)\n- Reduce Shield gained by 1% for every 5 [KarmaOfIndexAlly]; at 50+ [KarmaOfIndexAlly], does not gain Shield\n[WhenUse] Gain +2 [Breath] Count\n[EndBattle] If this unit does not have [UnlockBuff_Base], gain [UnlockBuffAlly_1] (once per turn)\n- Change [BlessingOfIndexPrescriptAlly] Stack to 3\n- Gain 5 [KarmaOfIndexAlly] at next Turn Start for every [BlessingOfIndexPrescriptAlly] gained
   PL:
197. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Obrona (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031404].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Obrona (ulepszenie 4) — opis] [UnlockBuff_Base] 단계 1당, 최종 위력 +1, <style="highlight">피해량 +15%</style> (각각 최대 3, <style="highlight">최대 45%</style>)\n[StartBattle] 자신의 최대 체력의 <style="highlight">15%</style>만큼 보호막 얻음 (턴당 1회)\n- [KarmaOfIndexAlly] 5당 이 효과로 얻는 보호막 수치가 <style="highlight">1.5%</style>씩 감소하여, [KarmaOfIndexAlly] 수치가 50 이상이면 보호막 얻지 않음\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[EndBattle] [UnlockBuff_Base]이 없으면, [UnlockBuffAlly_1] 얻음 (턴당 1회)\n- [BlessingOfIndexPrescriptAlly]가 3으로 변경됨\n- 증가한 [BlessingOfIndexPrescriptAlly] 1당 다음 턴 시작 시 [KarmaOfIndexAlly] 5 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031404].levelList[level=4].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [UnlockBuff_Base], [StartBattle], [KarmaOfIndexAlly], [WhenUse], [Breath], [EndBattle], [UnlockBuffAlly_1], [BlessingOfIndexPrescriptAlly]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [StartBattle] = [전투 시작시] / [Combat Start]; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [EndBattle] = [턴 종료 시] / [Turn End]; [UnlockBuffAlly_1] = 해금 - I / Unlock - I; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript
   EN: Final Power +1 <style="highlight">and deal +15% damage</style> for every [UnlockBuff_Base] stage (max 3; <style="highlight">max 45%</style>)\n[StartBattle] Gain Shield equal to <style="highlight">15</style>% of max HP (once per turn)\n- Reduce Shield gained by <style="highlight">1.5</style>% for every 5 [KarmaOfIndexAlly]; at 50+ [KarmaOfIndexAlly], does not gain Shield\n[WhenUse] Gain +2 [Breath] Count\n[EndBattle] If this unit does not have [UnlockBuff_Base], gain [UnlockBuffAlly_1] (once per turn)\n- Change [BlessingOfIndexPrescriptAlly] Stack to 3\n- Gain 5 [KarmaOfIndexAlly] at next Turn Start for every [BlessingOfIndexPrescriptAlly] gained
   PL:
200. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031404].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Sinking] 1 부여</style>
   źródło: Skills_personality-03.json :: dataList[id=1031404].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Obrona (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031404].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
203. [Obrona (ulepszenia 1,4) — nazwa] 강제 해금
   źródło: Skills_personality-03.json :: dataList[id=1031408].levelList[level=1].name ; dataList[id=1031408].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: kontra · moc bazowa: 4 · monety: 3 (+3)
   limit: do 40 znaków
   EN: Compulsory Unlock
   PL: Przymusowe odblokowanie
204. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] [Breath] 3 얻음\n[EndBattle] [UnlockBuff_Base]이 3 미만이면, 다음 효과 발동 (턴당 1회)\n- 자신에게 [UnlockBuff_Base]이 있으면, 단계 1 증가\n- 6/9 미만인 [BlessingOfIndexPrescriptAlly]가 6/9로 변경됨\n- 증가한 [BlessingOfIndexPrescriptAlly] 1당 다음 턴 시작 시 [KarmaOfIndexAlly] 5 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031408].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [Breath], [EndBattle], [UnlockBuff_Base], [BlessingOfIndexPrescriptAlly], [KarmaOfIndexAlly]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [EndBattle] = [턴 종료 시] / [Turn End]; [UnlockBuff_Base] = 해금 / Unlock; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence
   EN: [DuelCounter]\n[WhenUse] Gain 3 [Breath]\n[EndBattle] At lower than stage 3 [UnlockBuff_Base], activate the following (once per turn):\n- If this unit has [UnlockBuff_Base], increase it by 1 stage\n- At less than 6/9 [BlessingOfIndexPrescriptAlly], change its Stack to 6/9\n- Gain 5 [KarmaOfIndexAlly] at next Turn Start for every [BlessingOfIndexPrescriptAlly] gained
   PL:
205. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031408].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Obrona (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031408].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
207. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n<style="highlight">[UnlockBuff_Base] 단계 1당, 최종 위력 +1 (최대 3)</style>\n[WhenUse] [Breath] 3 얻음\n[EndBattle] [UnlockBuff_Base]이 3 미만이면, 다음 효과 발동 (턴당 1회)\n- 자신에게 [UnlockBuff_Base]이 있으면, 단계 1 증가\n- 6/9 미만인 [BlessingOfIndexPrescriptAlly]가 6/9로 변경됨\n- 증가한 [BlessingOfIndexPrescriptAlly] 1당 다음 턴 시작 시 [KarmaOfIndexAlly] 5 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031408].levelList[level=4].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [UnlockBuff_Base], [WhenUse], [Breath], [EndBattle], [BlessingOfIndexPrescriptAlly], [KarmaOfIndexAlly]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [UnlockBuff_Base] = 해금 / Unlock; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [EndBattle] = [턴 종료 시] / [Turn End]; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence
   EN: [DuelCounter]\n<style="highlight">Final Power +1 for every [UnlockBuff_Base] stage (max 3)</style>\n[WhenUse] Gain 3 [Breath]\n[EndBattle] At lower than stage 3 [UnlockBuff_Base], activate the following (once per turn):\n- If this unit has [UnlockBuff_Base], increase it by 1 stage\n- At less than 6/9 [BlessingOfIndexPrescriptAlly], change its Stack to 6/9\n- Gain 5 [KarmaOfIndexAlly] at next Turn Start for every [BlessingOfIndexPrescriptAlly] gained
   PL:
208. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031408].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Obrona (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031408].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Pasywka bojowa (od ulepszenia 1) — nazwa] 단말기로 전해진 지령
   źródło: Passives.json :: dataList[id=1031402].name
   limit: do 50 znaków
   EN: Prescript Delivered on a Device
   PL: Nakaz przesłany na urządzenie
211. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시\n- 자신의 [UnlockBuff_Base] 단계에 따라 [IndexPrescriptDon_0] / [IndexPrescriptDon_1] / [IndexPrescriptDon_2] / [IndexPrescriptDon_3] 얻음\n- 무작위 적 1명에게 [IndexPrescriptTargetToEnemy] 부여 (집중 전투면, 부위에 부여)\n- 조작 슬롯의 자신의 기본 공격 스킬에 [IndexPrescriptTargetMarkToEnemy] 부여 (슬롯당 1개, 최대 2개 부여)\n· [UnlockBuffAlly_2] 이상이면, 스킬 3에 우선 부여\n- 흐트러짐, 행동 불가[TabExplain], 패닉, E.G.O 침식 상태면, 위의 모든 효과와 [IndexPrescript_Base_2nd] 수행 여부가 적용되지 않음\n\n턴 시작 시 [UnlockBuffAlly_3]이면, [Blandishment_Shin] 얻음
   źródło: Passives.json :: dataList[id=1031402].desc
   limit: do 870 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [IndexPrescriptDon_0], [IndexPrescriptDon_1], [IndexPrescriptDon_2], [IndexPrescriptDon_3], [IndexPrescriptTargetToEnemy], [IndexPrescriptTargetMarkToEnemy], [UnlockBuffAlly_2], [TabExplain], [IndexPrescript_Base_2nd], [UnlockBuffAlly_3], [Blandishment_Shin]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [IndexPrescriptDon_0] = 지령[단말기] I / Prescript: [Device] I; [IndexPrescriptDon_1] = 지령[단말기] II / Prescript: [Device] II; [IndexPrescriptDon_2] = 지령[단말기] III / Prescript: [Device] III; [IndexPrescriptDon_3] = 지령[단말기] IV / Prescript: [Device] IV; [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [UnlockBuffAlly_2] = 해금 - II / Unlock - II …
   EN: Turn Start:\n- Gain [IndexPrescriptDon_0] / [IndexPrescriptDon_1] / [IndexPrescriptDon_2] / [IndexPrescriptDon_3] based on [UnlockBuff_Base] stage on self\n- Inflict [IndexPrescriptTargetToEnemy] to a random enemy (in Focused Encounters, the Part)\n- Apply [IndexPrescriptTargetMarkToEnemy] to Base Attack Skills on this unit's Dashboard (1 per Slot, max 2 Skills)\n· At [UnlockBuffAlly_2]+, the effect above prioritizes Skill 3\n- All of the effects above and [IndexPrescript_Base_2nd] execution checks do not trigger when this unit is Staggered, Immobilized[TabExplain], in Panic, or in E.G.O Corrosion[TabExplain]\n\nIf this unit has [UnlockBuffAlly_3] at Turn Start, gain [Blandishment_Shin]
   PL:
212. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 지령 얻음\n무작위 적에 지령 대상 부여\n자신의 무작위 기본 공격 스킬에 지령 표식 부여
   źródło: Passives.json :: dataList[id=1031402].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Prescript\nInflict The Prescript's Target to random target\nApply Mark of the Prescript on a Base Attack Skill
   PL:
213. [Pasywka bojowa (od ulepszenia 1) — nazwa] 지령의 뜻
   źródło: Passives.json :: dataList[id=1031403].name
   limit: do 40 znaków
   EN: Will of the Prescript
   PL: Wola Nakazu
214. [Pasywka bojowa (od ulepszenia 1) — opis] 이번 턴에 [IndexPrescript_Base_2nd]을 수행했으면,\n턴 종료 시 정신력 4 회복, [BlessingOfIndexPrescriptAlly] 1 얻음 (턴당 1회)\n- [IndexPrescript_Base_2nd] 수행 시 메인 타겟에게 [IndexPrescriptTargetToEnemy]이 있으면,\n대신 정신력 8 회복, [BlessingOfIndexPrescriptAlly] 3 얻음\n\n이번 턴에 [IndexPrescript_Base_2nd]을 수행하지 못했으면,\n 턴 종료 시 [KarmaOfIndexAlly] 5 얻음\n- [UnlockBuffAlly_3]이면, [KarmaOfIndexAlly]를 얻지 않음\n- 전투 시작 시 [IndexPrescript_Base_2nd] 수행을 시도했으나, 전투 중에 대상을 타겟할 수 없게 되었으면, 턴 종료 시 [KarmaOfIndexAlly]를 얻지 않음
   źródło: Passives.json :: dataList[id=1031403].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescript_Base_2nd], [BlessingOfIndexPrescriptAlly], [IndexPrescriptTargetToEnemy], [KarmaOfIndexAlly], [UnlockBuffAlly_3]
   znaczenie tagów: [IndexPrescript_Base_2nd] = 지령 / Prescript; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [UnlockBuffAlly_3] = 해금 - III / Unlock - III
   EN: Turn End: If [IndexPrescript_Base_2nd] was executed this turn, heal 4 SP and gain 1 [BlessingOfIndexPrescriptAlly] (once per turn)\n- When executing [IndexPrescript_Base_2nd], if the main target has [IndexPrescriptTargetToEnemy], heal 8 SP and gain 3 [BlessingOfIndexPrescriptAlly] instead\n\nTurn End: If [IndexPrescript_Base_2nd] was not executed this turn, gain 5 [KarmaOfIndexAlly]\n- At [UnlockBuffAlly_3], does not gain [KarmaOfIndexAlly]\n- If this unit attempted to execute [IndexPrescript_Base_2nd] at Combat Start, but could not target the enemy during the combat phase, does not gain [KarmaOfIndexAlly] at Turn End
   PL:
215. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 지령 수행 시, 정신력 회복하고 지령의 가호 얻음\n지령 실패 시, 카르마 얻음
   źródło: Passives.json :: dataList[id=1031403].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Upon executing Prescript, heal SP and gain Grace of the Prescript\nUpon failing Prescript, gain Karmic Consequence
   PL:
216. [Pasywka bojowa (od ulepszenia 1) — nazwa] 해금/개화 E.G.O::대행
   źródło: Passives.json :: dataList[id=1031404].name
   limit: do 60 znaków
   EN: Unlock / Effloresced E.G.O::Procuration
   PL: Odblokowanie / Rozkwitłe E.G.O::Pełnomocnictwo
217. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 종료 시 [BlessingOfIndexPrescriptAlly]가 3/6/9이면, [UnlockBuffAlly_1]/[UnlockBuffAlly_2]/[UnlockBuffAlly_3] 얻음\n\n[UnlockBuffAlly_1]을 얻으면, 정신력을 15 소모하여 <noparse>개화</noparse> E.G.O::대행 상태가 됨\n- 정신력 소모 전 정신력이 25까지 증가하고 (증가한 정신력/5)만큼 [KarmaOfIndexAlly] 얻음 (소수점 올림)\n- 이후 턴 시작 시 [UnlockBuff_Base]이 있고, 정신력이 25 이상이면,\n정신력을 15 소모하여 해당 상태가 됨\n\n<noparse>개화</noparse> E.G.O::대행 상태가 될 때,\n- 해당 턴의 흐트러짐 해제\n(해제할 수 없는 흐트러짐이면 해당 상태가 될 수 없음)\n- 해당 상태일 때, [Blandishment] 얻음\n\n턴 시작 시 정신력이 0 이하면, 해당 상태 해제
   źródło: Passives.json :: dataList[id=1031404].desc
   limit: do 1050 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [BlessingOfIndexPrescriptAlly], [UnlockBuffAlly_1], [UnlockBuffAlly_2], [UnlockBuffAlly_3], [KarmaOfIndexAlly], [UnlockBuff_Base], [Blandishment]
   znaczenie tagów: [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [UnlockBuffAlly_1] = 해금 - I / Unlock - I; [UnlockBuffAlly_2] = 해금 - II / Unlock - II; [UnlockBuffAlly_3] = 해금 - III / Unlock - III; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [UnlockBuff_Base] = 해금 / Unlock; [Blandishment] = 당연한 믿음 / Faith Beyond Question
   EN: Turn End: At 3/6/9 [BlessingOfIndexPrescriptAlly], gain [UnlockBuffAlly_1]/[UnlockBuffAlly_2]/[UnlockBuffAlly_3].\n\nIf this unit gained [UnlockBuffAlly_1], consume 15 SP to enter <noparse>Effloresced</noparse> E.G.O::Procuration state:\n- Before consuming SP to enter this state, heal SP to 25 and gain [KarmaOfIndexAlly] equal to (SP healed / 5) (rounded up)\n- At Turn Start after the above checks, if this unit has [UnlockBuff_Base] and is at 25+ SP, consume 15 SP to enter this state\n\n- If this unit gets Staggered when entering <noparse>Effloresced</noparse> E.G.O::Procuration state, recover from Stagger (if this unit's Stagger cannot be naturally recovered from, does not enter <noparse>Effloresced</noparse> E.G.O::Procuration state)\n- Gain [Blandishment] while in <noparse>Effloresced</noparse> EGO::Procuration state\n\nTurn Start: At 0 or less SP, this unit exits <noparse>Effloresced</noparse> E.G.O::Procuration state
   PL:
218. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Lust, posiadane 1× Gloom, posiadane 1× Pride) — nazwa] 역시 마법의 삐삐님은 본인이 원하는 걸 알아주시는 군!
   źródło: Passives.json :: dataList[id=1031401].name
   limit: do 60 znaków
   EN: The Great Magicked Beeper Knoweth My Desire!
   PL: Wielmożny Magiczny Pager wie, czego pragnę!
219. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Lust, posiadane 1× Gloom, posiadane 1× Pride) — opis] 자신의 [BlessingOfIndexPrescriptAlly] 1당 [IndexPrescriptTargetMarkToEnemy] 스킬 피해량 +2% (최대 16%)\n- [BlessingOfIndexPrescriptAlly]가 9면, 대신 기본 스킬의 피해량 +20%\n\n[IndexPrescriptTargetToEnemy]이 있는 대상에게 기본 스킬 공격 적중 시,\n정신력 3 회복 (스킬당 1회, 턴당 2회)\n- [UnlockBuff_Base] 단계만큼 정신력 추가 회복
   źródło: Passives.json :: dataList[id=1031401].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptAlly], [IndexPrescriptTargetMarkToEnemy], [IndexPrescriptTargetToEnemy], [UnlockBuff_Base]
   znaczenie tagów: [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target; [UnlockBuff_Base] = 해금 / Unlock
   EN: Deal +2% damage using Skills marked with [IndexPrescriptTargetMarkToEnemy] for every [BlessingOfIndexPrescriptAlly] on self (max 16%)\n- At 9 [BlessingOfIndexPrescriptAlly], deal +20% damage using Base Skills instead\n\nOn hit using Base Skill attacks against targets that have [IndexPrescriptTargetToEnemy], heal 3 SP (once per Skill; 2 times per turn)\n- Heal additional SP based on [UnlockBuff_Base] stage
   PL:
220. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Lust, posiadane 1× Gloom, posiadane 1× Pride) — podsumowanie] 지령 표식이 새겨진 스킬이면, 지령의 가호에 비례하여 피해량이 증가\n적중 시 정신력 회복
   źródło: Passives.json :: dataList[id=1031401].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skills marked with Mark of the Prescript deal more damage based on Grace of the Prescript Stack\nOn Hit, heal SP
   PL:
221. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Gloom) — nazwa] 이 또한 마법의 삐삐님의 은혜일테지
   źródło: Passives.json :: dataList[id=1031421].name
   limit: do 80 znaków
   EN: This, too, is the Grace of the Great Magicked Beeper!
   PL: I to łaska Wielmożnego Magicznego Pagera!
222. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Gloom) — opis] 전투 시작 시, 정신력이 가장 낮은 아군 1명의 정신력 15 회복\n- 더하기 코인을 사용하는 인격에게 우선으로 적용\n- 대상이 검지 소속이면 효과가 강화되어 추가로 [AttackDmgUp] 1 부여\n- 침식, 패닉 등 정신력을 회복할 수 없는 대상에게는 적용되지 않음
   źródło: Passives.json :: dataList[id=1031421].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [AttackDmgUp], [TabExplain]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Combat Start: Heal 15 SP for the ally that has the lowest SP\n- This effect prioritizes Plus Coin Identities\n- If the affected unit is in The Index faction, they gain 1 [AttackDmgUp] as well\n- This effect does not apply to units under effects that prevent SP recovery such as E.G.O Corrosion[TabExplain], Panic, etc.
   PL:
223. [Kwestia głosowa [get_10314_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=get_10314_1].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Kwestia głosowa [get_10314_1] (Identity Acquisition)] 눈을 마주친 자. 마주치지 않은 자. 72분. 살해. 찾았군.\n도망치지 마시게나. 지, 지령이 당신에게 향하고 있으니.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=get_10314_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Those whose eyes have met, and those whose eyes have not." "72 minutes." "Kill." 'Tis thou.\nFlee thee not, for the P-Prescript pointeth to thee.
   PL:
225. [Kwestia głosowa [lobby_morning_10314_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=lobby_morning_10314_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Kwestia głosowa [lobby_morning_10314_1] (Morning Greeting)] 마법의 삐삐님과 로시난테. 둘 모두 본인의 훌륭한 파트너이네만… 빗질할 때는 요, 요만큼도 도움을 받을 수가 없잖는가…\n아침마다 점점 부스스해지더니, 이, 이런 헤어스타일… 이 되어버렸다네.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=lobby_morning_10314_1].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Great Magicked Beeper and Rocinante both make for excellent partners of mine, yet... they grant me no aid in matters of styling my h-hair...\nIt ruffleth and ruffleth with greater intensity every morn, culminating in th-this... hairstyle.
   PL:
227. [Kwestia głosowa [lobby_noon_10314_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=lobby_noon_10314_1].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Kwestia głosowa [lobby_noon_10314_1] (Afternoon Greeting)] 벌써 배고플 시간이 되었군. 본인은… 밖에 나갈 일이 있다면 시, 신선한 새우와 마늘이 먹고 싶다네.\n자네는 무엇이 제일 먹고 싶은… …음. 음음… 자, 자네. 혹시 오늘 초콜릿을 먹고 싶다고 생각해본 적 있는가?
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=lobby_noon_10314_1].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The hour of hunger is nigh. I... Should I be granted an opportunity to dine out, I-I would like nothing more than to sup upon a dish of f-fresh shrimp and garlic.\nPray tell, what is it that thou cravest— ... Hm. Hmhm... P-perchance, hast thou entertained the thought of partaking in some chocolate today?
   PL:
229. [Kwestia głosowa [lobby_night_10314_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=lobby_night_10314_1].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Kwestia głosowa [lobby_night_10314_1] (Evening Greeting)] 나리 계시는가? 흐음… 그새 지령을 받고 나가셨나보군.\n나. 나리의 방은… 희고 검은 것 밖에 없어 혼자 있고 싶진 않소만… 여, 옆 방에 간들 환영받진 못할 것 같고… 으음… 어떻게 해야…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=lobby_night_10314_1].dlg
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Art thou home, Master? Hm... he must have departed to fulfill a Prescript in mine absence.\nI ill wish to be alone in m-master's room, for it is bare of aught save white and black... Yet I presume a visit to a n-neighboring room shan't be met with any welcome... Mmmh... What must be done...?
   PL:
231. [Kwestia głosowa [smalltalk_10314_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=smalltalk_10314_1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Kwestia głosowa [smalltalk_10314_1] (Chatter #1)] 다들 검을 받았는데 본인만 받지 못해, 서, 섭섭할 때가 있었네.\n무, 물론 지금은 왜 검을 받지 못했는지, 알고 있지. 보, 보이는가? 조금 불편하긴 해도 이 E.G.O가… 지령이 정해준 다, 단 하나뿐인 본인의 소중한 검이라네.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=smalltalk_10314_1].dlg
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There once was a time when I would fall into a puddle of d-dejection, for I was granted no sword, as hath been bestowed upon others.\nO-of course, now I have become enlightened as to why I was not granted a sword. B-behold! 'Tis not the wieldiest weapon indeed, yet this E.G.O... is the o-one and only <i>sword</i> of mine, chosen by the Prescript itself.
   PL:
233. [Kwestia głosowa [smalltalk_10314_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=smalltalk_10314_2].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [Kwestia głosowa [smalltalk_10314_2] (Chatter #2)] 흠… 흐으음. …정의롭지 않은. 다섯. 타박상.\n로, 로시난테여 준비됐는가? 마법의 삐삐님이 기막힌 지령을 가져왔으니… 다시 달려나갈 시간이라네!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=smalltalk_10314_2].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hm... Hmmm... "Encounter five." "Unjust ones." "Blunt trauma."\nR-Rocinante, art thou prepared? Lord Magicked Beeper hath bestowed upon us a most wonderful Prescript... 'Tis high time we galloped on!
   PL:
235. [Kwestia głosowa [smalltalk_10314_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=smalltalk_10314_3].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Kwestia głosowa [smalltalk_10314_3] (Chatter #3)] 보, 본인은… 친절한 사람들이 좋다네! 거미집의 동료들은 영 친절함과는 거리가 멀긴 하지만…\n으으… 돌아가면 혼자 또 딴 생각하다가 낙오됐다고 구박할 테지. 나, 나리. 친절한 나리가 보고 싶어지기 시작했다네.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=smalltalk_10314_3].dlg
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I-I am quite fond of those who are kind! Though compatriots of mine at the House of Spiders are hardly souls of gentle disposition...\nNngh... Upon my return, they shall bully me again, that it was mine inattentiveness that hath left me astray. M-master... I have begun to miss my kind master.
   PL:
237. [Kwestia głosowa [smalltalk_10314_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=smalltalk_10314_4].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Kwestia głosowa [smalltalk_10314_4] (Post-Uptie Chat 1)] …저, 절대로 꺾이지 않는… 선과 악에 대한 확신은 다, 단순히 지령을 맹신하는 것만으로는 얻을 수 없다네.\n나리께서 말씀하시길, 보, 본인에겐 재능이 있다더군. 지령을 믿는 것을 넘어, 그 지령을 자신의 운명이자 자아로 여기는… 재능이.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=smalltalk_10314_4].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... One requireth more than blind faith in the P-Prescripts to attain a-an unbreakable conviction... on the definitions of good and evil.\nMy master hath spoken that I-I am someone of considerable talent. Talent in regarding Prescripts not only as absolute commands, but as my destiny... as a part of my ego.
   PL:
239. [Kwestia głosowa [smalltalk_10314_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=smalltalk_10314_5].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Kwestia głosowa [smalltalk_10314_5] (Post-Uptie Chat 2)] 그림자는 위선 넓어, 미미한 그림자들이 얼떨김에 모조리 앉아버린다… 아, 삐삐님의 지령이 아니라, 나리가 본인의 E.G.O를 보며 읊조린 말이라네!\n…73시간을 고, 골몰했지만 도통 뜻을 모르겠군… 어째 나리 말이 지령보다 더 해, 해석하기 어려운 것인지…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=smalltalk_10314_5].dlg
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Vast are the shadows overall, and petty shadows are aground bewildered." ... Ah, 'tis not the Prescript revealed by the Great Magicked Beeper, but words my master did utter whilst gazing upon mine own E.G.O!\n... I did ponder them for 3 and 70 hours, yet mine understanding remaineth vexed... Wherefore are the words of my master harder to f-fathom than the Prescripts themselves?
   PL:
241. [Kwestia głosowa [neglect_10314_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=neglect_10314_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Kwestia głosowa [neglect_10314_1] (Idle)] …아. 고민거리가 생기면 이렇게 까, 까무룩 생각에 잠겨버린다네.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=neglect_10314_1].dlg
   limit: do 130 znaków
   EN: ... Ah. Verily, when worry doth seize me, m-my mind oft strayeth thus into deep contemplation.
   PL:
243. [Kwestia głosowa [gacksung_10314_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=gacksung_10314_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Kwestia głosowa [gacksung_10314_1] (Uptying)] 심장에 나선 없는 자가, 이곳을 배회하면… 나리가 좋아하지 않을 테지.\n마법의 삐삐님도, 로시난테도. 그렇게 생각하지 않는가?
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=gacksung_10314_1].dlg
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Th-they who wander hither without a spiral in their hearts... shall risk the dire displeasure of my master.\nYea, nor would the Great Magicked Beeper, nor Rocinante, shall take kindly to such souls. Wouldst thou not agree?
   PL:
245. [Kwestia głosowa [formation_10314_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=formation_10314_1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Kwestia głosowa [formation_10314_1] (Deployment)] …왔군?
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=formation_10314_1].dlg
   limit: do 120 znaków
   EN: ... 'Tis here.
   PL:
247. [Kwestia głosowa [battleentry_10314_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battleentry_10314_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Kwestia głosowa [battleentry_10314_1] (Stage Entry)] …이번에도 지령의 뜻은, 본인과 같군.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battleentry_10314_1].dlg
   limit: do 120 znaków
   EN: ... And once more, the Will of the Prescript doth align with mine own.
   PL:
249. [Kwestia głosowa [battle_select_10314_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_select_10314_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
250. [Kwestia głosowa [battle_select_10314_1] (Viewed in Battle)] 기다려주시게. 마법의 삐삐님이 전해주는 지령은 해, 해석이 조금…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_select_10314_1].dlg
   limit: do 150 znaków
   EN: Prithee, hold awhile. Prescripts delivered by the Great Magicked Beeper are, in sooth, o-obscure to decipher...
   PL:
251. [Kwestia głosowa [battle_endcommand_10314_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_endcommand_10314_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Kwestia głosowa [battle_endcommand_10314_1] (Commencing Attack)] 예측할 수 없게.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_endcommand_10314_1].dlg
   limit: do 120 znaków
   EN: Render it unforeseeable.
   PL:
253. [Kwestia głosowa [battle_enemy_break_10314_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_enemy_break_10314_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Kwestia głosowa [battle_enemy_break_10314_1] (Enemy Stagger)] 그대, 흔들렸군.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_enemy_break_10314_1].dlg
   limit: do 120 znaków
   EN: Thou art shaken.
   PL:
255. [Kwestia głosowa [battle_break_10314_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_break_10314_1].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Kwestia głosowa [battle_break_10314_1] (Staggered)] 으윽… 아, 아프잖나…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_break_10314_1].dlg
   limit: do 120 znaków
   EN: Guuh... Th-that paineth me sore...
   PL:
257. [Kwestia głosowa [battle_kill_10314_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_kill_10314_1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Kwestia głosowa [battle_kill_10314_1] (Enemy Killed)] 정해진 운명이라네.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_kill_10314_1].dlg
   limit: do 120 znaków
   EN: 'Tis a fate long prescribed.
   PL:
259. [Kwestia głosowa [battle_dead_10314_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_dead_10314_1].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Kwestia głosowa [battle_dead_10314_1] (Death)] …본인은… 최, 최선을… 다했다고… 말해주시게…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_dead_10314_1].dlg
   limit: do 120 znaków
   EN: ... Prithee... t-tell him... I have... done my utmost...
   PL:
261. [Kwestia głosowa [choice_success_p_10314_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=choice_success_p_10314_2].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Kwestia głosowa [choice_success_p_10314_2] (Check Passed)] 보, 보았는가? 지령은 절대적이라네.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=choice_success_p_10314_2].dlg
   limit: do 120 znaków
   EN: Seest thou? Verily, the Prescript is absolute!
   PL:
263. [Kwestia głosowa [choice_fail_n_10314_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=choice_fail_n_10314_1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Kwestia głosowa [choice_fail_n_10314_1] (Check Failed)] 이것 또한 마법의 삐삐님이 속삭여준 지령의 뜻.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=choice_fail_n_10314_1].dlg
   limit: do 120 znaków
   EN: 'Twas but the Will of the Prescript, whispered by the Great Magicked Beeper.
   PL:
265. [Kwestia głosowa [battle_clear_10314_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_clear_10314_1].desc
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Kwestia głosowa [battle_clear_10314_1] (Victory Cry)] 오, 오늘도 지령의 뜻을 완벽히 수행했다네. 그, 그래서 말인데 본인이 말하긴 조, 조금 쑥쓰럽네만 나리께 본인이 최선을 다하고 있다는 걸 전해줄 수 있는가?\n…삐삐님의 마법이 다했을 리는 없는데, 왜, 왜 대답이 없는 겐가…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_clear_10314_1].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: O-once again, I have fulfilled the Will of the Prescript to perfection this day. P-prithee, though I b-blush to ask this of thee, couldst thou perchance deliver to my master the news of mine earnest toil?\n... The magick of the Great Beeper is not spent... y-yet wherefore doth it withhold its reply...?
   PL:
267. [Kwestia głosowa [battle_clear_ex_10314_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_clear_ex_10314_1].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Kwestia głosowa [battle_clear_ex_10314_1] (Extra Conditions Fulfilled)] 이, 이제 다음 시련만 넘어서면… 본인 또한 감히 나리의 가, 가족이 될 수 있겠군.\n그, 그렇게 된다면 본인은 더 이상… 추울 일도, 외로울 일도 없을 테지.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_clear_ex_10314_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If... if, peradventure, I but surmount this next trial... I may then avouch myself the f-family of my master.\nSh-should this come to pass... I shall know neither cold nor loneliness more...
   PL:
269. [Kwestia głosowa [battle_defeat_10314_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_defeat_10314_1].desc
   (powtórzenie elementu 113 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Kwestia głosowa [battle_defeat_10314_1] (Defeat Wail)] …나리의 말도, 삐삐님의 지령도… 더, 많이 듣고 싶었는데…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Index_10314.json :: dataList[id=battle_defeat_10314_1].dlg
   limit: do 130 znaków
   EN: ... I did desire... to hear more of my master's words... and the Prescript of the Great Beeper...
   PL:

## [000] Haute Couture:: Le Noir Brand Manager — Don Quixote — 오트쿠튀르:: 르누아르 브랜드 매니저
- ID Tożsamości: `10315` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 8 · HP bazowe: 88 · szybkość: 3–6 / 3–7 / 4–7 / 4–7
- odporności: Slash ×1 (Normal), Penetrate ×2 (Fatal), Hit ×0,5 (Endured) · słowa kluczowe: Charge, Tremor

271. [Karta Tożsamości — tytuł] 오트쿠튀르::\n르누아르\n브랜드 매니저
   źródło: Personalities.json :: dataList[id=10315].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haute Couture::\nLe Noir\nBrand Manager
   PL: Haute Couture::\nLe Noir\nMenedżer marki
272. [Karta Tożsamości — nazwa] 돈키호테
   źródło: Personalities.json :: dataList[id=10315].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
273. [Karta Tożsamości — nazwa z tytułem] 돈키호테
   źródło: Personalities.json :: dataList[id=10315].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Karta Tożsamości — opis] 돈키호테의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=10315].desc
   limit: do 120 znaków
   EN: Don Quixote’s 15th Identity
   PL:
275. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 못 박히라
   źródło: Skills_personality-03.json :: dataList[id=1031501].levelList[level=1].name ; dataList[id=1031501].levelList[level=2].name ; dataList[id=1031501].levelList[level=4].name
   kontekst: grzech: Pride · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Cometh the Nail
   PL: Przybądź, gwoździu
276. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1\n[WhenUse] 자신과 자신을 제외한 [Charge] 횟수가 가장 적은 르누아르 소속 아군 인격 1명의 [Charge] 횟수 2 증가 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031501].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoirAlly], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [Charge] = 충전 / Charge
   EN: [WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1\n[WhenUse] Apply +2 [Charge] Count on self and 1 other "Le Noir" allied Identity that has the lowest [Charge] Count (once per turn)
   PL:
277. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-03.json :: dataList[id=1031501].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1031501].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1031501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL:
278. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 4 증가
   źródło: Skills_personality-03.json :: dataList[id=1031501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +4 [ChargeNoirAlly] Count
   PL:
279. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, <style="highlight">피해량 +20%</style>\n[WhenUse] 자신과 자신을 제외한 [Charge] 횟수가 가장 적은 르누아르 소속 아군 인격 1명의 [Charge] 횟수 <style="highlight">3</style> 증가 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031501].levelList[level=2].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Vibration], [NoirNailDonQuixote], [ChargeNoirAlly], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [ChargeNoirAlly] = 보존 / Preservation; [Charge] = 충전 / Charge
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Vibration] Potency + [NoirNailDonQuixote]) on target (max 2)</style>\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 <style="highlight">and deal +20% damage</style>\n[WhenUse] Apply +<style="highlight">3</style> [Charge] Count on self and 1 other "Le Noir" allied Identity that has the lowest [Charge] Count (once per turn)
   PL:
280. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">5</style> 증가
   źródło: Skills_personality-03.json :: dataList[id=1031501].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">5</style> [ChargeNoirAlly] Count
   PL:
281. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +<style="highlight">40%</style>\n[WhenUse] 자신과 자신을 제외한 [Charge] 횟수가 가장 적은 르누아르 소속 아군 인격 1명의 [Charge] 횟수 <style="highlight">4</style> 증가 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031501].levelList[level=4].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Vibration], [NoirNailDonQuixote], [ChargeNoirAlly], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [ChargeNoirAlly] = 보존 / Preservation; [Charge] = 충전 / Charge
   EN: [WhenUse] Final Power +1 for every 4 ([Vibration] Potency + [NoirNailDonQuixote]) on target (max <style="highlight">3</style>)\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +<style="highlight">40</style>% damage\n[WhenUse] Apply +<style="highlight">4</style> [Charge] Count on self and 1 other "Le Noir" allied Identity that has the lowest [Charge] Count (once per turn)
   PL:
282. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">6</style> 증가
   źródło: Skills_personality-03.json :: dataList[id=1031501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">6</style> [ChargeNoirAlly] Count
   PL:
283. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 못 생기라
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=1].name ; dataList[id=1031502].levelList[level=2].name ; dataList[id=1031502].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 6 · monety: 2 (+5)
   limit: do 40 znaków
   EN: Summoneth the Nail
   PL: Powstań, gwoździu
284. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [ChargeNoirAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1
   PL:
285. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [NoirNailDonQuixote] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1031502].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1031502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NoirNailDonQuixote]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NoirNailDonQuixote] = 약속된 못 / Promised Nail
   EN: [OnSucceedAttack] Inflict 1 [NoirNailDonQuixote]
   PL:
286. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL:
287. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 6 증가
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +6 [ChargeNoirAlly] Count
   PL:
288. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1031502].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1031502].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL:
289. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=1031502].levelList[level=2].coinlist[#1].coindescs[#2].desc ; dataList[id=1031502].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
290. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, <style="highlight">피해량 +20%</style>\n<style="highlight">[BeforeAttack] 최대 공명 수 1당, 마지막 코인의 최종 위력 +1 (최대 4)</style>
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=2].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Vibration], [NoirNailDonQuixote], [ChargeNoirAlly], [BeforeAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [ChargeNoirAlly] = 보존 / Preservation; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Vibration] Potency + [NoirNailDonQuixote]) on target (max 2)</style>\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 <style="highlight">and deal +20% damage</style>\n<style="highlight">[BeforeAttack] The final Coin gains Final Power +1 for every highest Reson. (max 4)</style>
   PL:
291. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">3</style> 부여
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=2].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Vibration]
   PL:
292. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">7</style> 증가
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">7</style> [ChargeNoirAlly] Count
   PL:
293. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +<style="highlight">30%</style>\n[BeforeAttack] 최대 공명 수 1당, 마지막 코인의 최종 위력 +1 (최대 4)
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=4].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Vibration], [NoirNailDonQuixote], [ChargeNoirAlly], [BeforeAttack]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [ChargeNoirAlly] = 보존 / Preservation; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [WhenUse] Final Power +1 for every 4 ([Vibration] Potency + [NoirNailDonQuixote]) on target (max <style="highlight">3</style>)\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +<style="highlight">30</style>% damage\n[BeforeAttack] The final Coin gains Final Power +1 for every highest Reson. (max 4)
   PL:
294. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">4</style> 부여
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">4</style> [Vibration]
   PL:
295. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">8</style> 증가
   źródło: Skills_personality-03.json :: dataList[id=1031502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">8</style> [ChargeNoirAlly] Count
   PL:
296. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 탄생을 끊으리라!
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=3].name ; dataList[id=1031503].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Hit · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: I Sever Thine Advent!
   PL: Przetnę twe narodziny!
297. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [StartBattle] [OathFieldDonQuixote] 3 얻음 (턴당 1회)\n[StartBattle] 자신과 자신을 제외한 속도가 가장 빠른 르누아르 소속 아군 인격 1명에게 [AttackUp] 2, [DefenseUp] 2 부여 (턴당 1회)\n[WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +20%\n[BeforeAttack] 최대 공명 수 1당, 마지막 코인의 최종 위력 +1 (최대 4)
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=3].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [OathFieldDonQuixote], [AttackUp], [DefenseUp], [WhenUse], [Vibration], [NoirNailDonQuixote], [ChargeNoirAlly], [BeforeAttack]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [OathFieldDonQuixote] = 보존 신역 / Sanctum of Conservation; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [ChargeNoirAlly] = 보존 / Preservation …
   EN: [StartBattle] Gain 3 [OathFieldDonQuixote] (once per turn)\n[StartBattle] Apply 2 [AttackUp] and 2 [DefenseUp] on self and 1 other "Le Noir" allied Identity with the fastest Speed (once per turn)\n[WhenUse] If target has 6+ ([Vibration] Potency + [NoirNailDonQuixote]), Coin Power +1\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +20% damage\n[BeforeAttack] The final Coin gains Final Power +1 for every highest Reson. (max 4)
   PL:
298. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [NoirNailDonQuixote] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1031503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL:
300. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1031503].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +3 [ChargeNoirAlly] Count
   PL:
302. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationFocusing]으로 [Switch_Vibration]
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1031503].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationFocusing], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationFocusing] = 진동 - 보존 / Tremor - Conservation; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationFocusing]
   PL:
303. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1031503].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 289 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 대상의 [NoirNailDonQuixote]이 3 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1031503].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [NoirNailDonQuixote], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If target has 3+ [NoirNailDonQuixote], trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
305. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [StartBattle] [OathFieldDonQuixote] 3 얻음 (턴당 1회)\n[StartBattle] 자신과 자신을 제외한 속도가 가장 빠른 르누아르 소속 아군 인격 1명에게 [AttackUp] 2, [DefenseUp] 2 부여 (턴당 1회)\n[WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합 <style="highlight">6당</style>, 코인 위력 +1 <style="highlight">(최대 2)</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +<style="highlight">40%</style>\n[BeforeAttack] 최대 공명 수 1당, 마지막 코인의 최종 위력 +1 (최대 4)
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=4].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [OathFieldDonQuixote], [AttackUp], [DefenseUp], [WhenUse], [Vibration], [NoirNailDonQuixote], [ChargeNoirAlly], [BeforeAttack]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [OathFieldDonQuixote] = 보존 신역 / Sanctum of Conservation; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [ChargeNoirAlly] = 보존 / Preservation …
   EN: [StartBattle] Gain 3 [OathFieldDonQuixote] (once per turn)\n[StartBattle] Apply 2 [AttackUp] and 2 [DefenseUp] on self and 1 other "Le Noir" allied Identity with the fastest Speed (once per turn)\n[WhenUse] <style="highlight">Coin Power +1 for every 6 ([Vibration] Potency + [NoirNailDonQuixote]) on target (max 2)</style>\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +<style="highlight">40</style>% damage\n[BeforeAttack] The final Coin gains Final Power +1 for every highest Reson. (max 4)
   PL:
306. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">4</style> 부여
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-03.json :: dataList[id=1031503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">4</style> [ChargeNoirAlly] Count
   PL:
308. [Umiejętność 4 (×0) (ulepszenia 1,4) — nazwa] 심판!
   źródło: Skills_personality-03.json :: dataList[id=1031505].levelList[level=1].name ; dataList[id=1031505].levelList[level=4].name
   kontekst: grzech: Pride · typ: Hit · moc bazowa: 6 · monety: 1 (+4)
   limit: do 40 znaków
   EN: Judgment!
   PL: Sąd!
309. [Umiejętność 4 (×0) (ulepszenie 1) — opis] [CantDuel]\n이 스킬은 아래 효과가 적용됨\n- 수비 스킬을 발동시키지 않음\n- 외부 효과로 재사용할 수 없음\n- 이 스킬 종료 시까지 대상의 체력이 1 미만으로 감소하지 않음\n[WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합 4당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +20%
   źródło: Skills_personality-03.json :: dataList[id=1031505].levelList[level=1].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [Vibration], [NoirNailDonQuixote], [ChargeNoirAlly]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [ChargeNoirAlly] = 보존 / Preservation
   EN: [CantDuel]\nThis Skill has the following properties:\n- Does not trigger Defense Skills\n- External effects cannot trigger this Skill to be Reused\n- Target's HP cannot be reduced below 1 until this Skill ends\n[WhenUse] Final Power +1 for every 4 ([Vibration] Potency + [NoirNailDonQuixote]) on target (max 2)\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +20% damage
   PL:
310. [Umiejętność 4 (×0) (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [NoirNailDonQuixote] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031505].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1031505].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_personality-03.json :: dataList[id=1031505].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 299 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [CantDuel]\n이 스킬은 아래 효과가 적용됨\n- 수비 스킬을 발동시키지 않음\n- 외부 효과로 재사용할 수 없음\n- 이 스킬 종료 시까지 대상의 체력이 1 미만으로 감소하지 않음\n[WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +<style="highlight">40%</style>
   źródło: Skills_personality-03.json :: dataList[id=1031505].levelList[level=4].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [WhenUse], [Vibration], [NoirNailDonQuixote], [ChargeNoirAlly]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [ChargeNoirAlly] = 보존 / Preservation
   EN: [CantDuel]\nThis Skill has the following properties:\n- Does not trigger Defense Skills\n- External effects cannot trigger this Skill to be Reused\n- Target's HP cannot be reduced below 1 until this Skill ends\n[WhenUse] Final Power +1 for every 4 ([Vibration] Potency + [NoirNailDonQuixote]) on target (max <style="highlight">3</style>)\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +<style="highlight">40</style>% damage
   PL:
313. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">4</style> 부여
   źródło: Skills_personality-03.json :: dataList[id=1031505].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [Umiejętność 5 (×0) (ulepszenia 3–4) — nazwa] 거듭 내리쳐, 탄생을 끊으리라!
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=3].name ; dataList[id=1031506].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Hit · moc bazowa: 6 · monety: 3 (+4)
   limit: do 60 znaków
   EN: With Each Smite, I Sever Thine Advent!
   PL: Z każdym ciosem przetnę twe narodziny!
315. [Umiejętność 5 (×0) (ulepszenie 3) — opis] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n[StartBattle] 모든 르누아르 소속 아군 인격에게 [AttackUp] 2, [DefenseUp] 2 부여 (턴당 1회)\n[WhenUse] 모든 공격 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +30% (집중 전투인 경우, 부위로 판정)\n[BeforeAttack] 최대 공명 수 1당, 마지막 코인의 최종 위력 +2 (최대 8)\n[EndSkill] [NoirShieldUpDonQuixote] 전부 소모
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=3].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [AttackUp], [DefenseUp], [WhenUse], [Vibration], [NoirNailDonQuixote], [ChargeNoirAlly], [BeforeAttack], [EndSkill], [NoirShieldUpDonQuixote]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [ChargeNoirAlly] = 보존 / Preservation; [BeforeAttack] = [공격 시작 전] / [Before Attack] …
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\n[StartBattle] Apply 2 [AttackUp] and 2 [DefenseUp] on all "Le Noir" allied Identities (once per turn)\n[WhenUse] At 6+ total sum of ([Vibration] Potency + [NoirNailDonQuixote]) on all targets, Coin Power +1\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1\n[WhenUse] Deal +30% damage for every excess Atk Weight beyond the # of actual targets (for Focused Encounters, Parts)\n[BeforeAttack] The final Coin gains Final Power +2 for every highest Reson. (max 8)\n[EndSkill] Consume all [NoirShieldUpDonQuixote]
   PL:
316. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [NoirNailDonQuixote] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1031506].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL:
318. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [NoirNailDonQuixote] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1031506].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 317 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1031506].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 3 증가 (코인당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +3 [ChargeNoirAlly] Count (once per Coin)
   PL:
322. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationFocusing]으로 [Switch_Vibration]
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1031506].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 302 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1031506].levelList[level=4].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 289 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 3, efekt 5 — opis] [OnSucceedAttack] 대상별로 [NoirNailDonQuixote] 수치에 따라 아래 효과 적용\n- [NoirNailDonQuixote]이 3 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- 이 코인 최종 피해량의 ([NoirNailDonQuixote] x 1.5)%만큼 나태 피해 (최대 45%)\n- 대상의 [NoirNailDonQuixote] 전부 소모
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=3].coinlist[#2].coindescs[#4].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [NoirNailDonQuixote], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Apply the following effects on target depending on its respective [NoirNailDonQuixote] Stack\n- If target has 3+ [NoirNailDonQuixote], trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- Deal Sloth damage equal to ([NoirNailDonQuixote] on target x 1.5)% of this Coin's final damage (max 45%)\n- Consume all [NoirNailDonQuixote] on target
   PL:
325. [Umiejętność 5 (×0) (ulepszenie 4) — opis] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n[StartBattle] 모든 르누아르 소속 아군 인격에게 [AttackUp] 2, [DefenseUp] 2 부여 (턴당 1회)\n[WhenUse] 모든 공격 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합 <style="highlight">6당</style>, 코인 위력 +1 <style="highlight">(최대 2)</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +<style="highlight">50%</style> (집중 전투인 경우, 부위로 판정)\n[BeforeAttack] 최대 공명 수 1당, 마지막 코인의 최종 위력 +2 (최대 8)\n[EndSkill] [NoirShieldUpDonQuixote] 전부 소모
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=4].desc
   limit: do 920 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [AttackUp], [DefenseUp], [WhenUse], [Vibration], [NoirNailDonQuixote], [ChargeNoirAlly], [BeforeAttack], [EndSkill], [NoirShieldUpDonQuixote]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [ChargeNoirAlly] = 보존 / Preservation; [BeforeAttack] = [공격 시작 전] / [Before Attack] …
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\n[StartBattle] Apply 2 [AttackUp] and 2 [DefenseUp] on all "Le Noir" allied Identities (once per turn)\n[WhenUse] <style="highlight">Coin Power +1 for every 6 total sum of ([Vibration] Potency + [NoirNailDonQuixote]) on all targets (max 2)</style>\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1\n[WhenUse] Deal +<style="highlight">50</style>% damage for every excess Atk Weight beyond the # of actual targets (for Focused Encounters, Parts)\n[BeforeAttack] The final Coin gains Final Power +2 for every highest Reson. (max 8)\n[EndSkill] Consume all [NoirShieldUpDonQuixote]
   PL:
326. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">2</style> 부여
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Vibration]
   PL:
327. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">2</style> 부여
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 326 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가 (코인당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">4</style> [ChargeNoirAlly] Count (once per Coin)
   PL:
329. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 5 — opis] [OnSucceedAttack] 대상별로 [NoirNailDonQuixote] 수치에 따라 아래 효과 적용\n- [NoirNailDonQuixote]이 3 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- 이 코인 최종 피해량의 ([NoirNailDonQuixote] x <style="highlight">3</style>)%만큼 나태 피해 (최대 <style="highlight">90%</style>)\n- 대상의 [NoirNailDonQuixote] 전부 소모
   źródło: Skills_personality-03.json :: dataList[id=1031506].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [NoirNailDonQuixote], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Apply the following effects on target depending on its respective [NoirNailDonQuixote] Stack\n- If target has 3+ [NoirNailDonQuixote], trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- Deal Sloth damage equal to ([NoirNailDonQuixote] on target x <style="highlight">3</style>)% of this Coin's final damage (max <style="highlight">90</style>%)\n- Consume all [NoirNailDonQuixote] on target
   PL:
330. [Obrona (ulepszenia 1,3,4) — nazwa] 묵시
   źródło: Skills_personality-03.json :: dataList[id=1031504].levelList[level=1].name ; dataList[id=1031504].levelList[level=3].name ; dataList[id=1031504].levelList[level=4].name
   kontekst: grzech: Sloth · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Witness Ye in Silence
   PL: Milczące świadectwo
331. [Obrona (ulepszenie 1) — opis] [StartBattle] [OathFieldDonQuixote] 3 얻음 (턴당 1회)\n[StartBattle] 자신과 자신을 제외한 정신력이 가장 낮은 르누아르 소속 아군 인격 1명의 정신력 4 회복 (턴당 1회)\n[StartBattle] 자신의 [ChargeNoirAlly] 횟수 2 증가 (턴당 1회)\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1
   źródło: Skills_personality-03.json :: dataList[id=1031504].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [OathFieldDonQuixote], [ChargeNoirAlly], [WhenUse]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [OathFieldDonQuixote] = 보존 신역 / Sanctum of Conservation; [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]
   EN: [StartBattle] Gain 3 [OathFieldDonQuixote] (once per turn)\n[StartBattle] Heal 4 SP on self and 1 other "Le Noir" allied Identity that has the lowest SP (once per turn)\n[StartBattle] Gain +2 [ChargeNoirAlly] Count (once per turn)\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1
   PL:
332. [Obrona (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [NoirNailDonQuixote] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031504].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1031504].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1031504].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Obrona (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-03.json :: dataList[id=1031504].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1031504].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1031504].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 277 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
334. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 2 증가
   źródło: Skills_personality-03.json :: dataList[id=1031504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +2 [ChargeNoirAlly] Count
   PL:
335. [Obrona (ulepszenie 3) — opis] [StartBattle] [OathFieldDonQuixote] 3 얻음 (턴당 1회)\n[StartBattle] 자신과 자신을 제외한 정신력이 가장 낮은 르누아르 소속 아군 인격 1명의 정신력 <style="highlight">5</style> 회복 (턴당 1회)\n<style="highlight">[StartBattle] 자신의 [NoirShieldUpDonQuixote]가</style>\n<style="highlight">- 100이면, 대신 ‘거듭 내리쳐, 탄생을 끊으리라!’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)</style>\n<style="highlight">- 100 미만이면, 자신의 최대 체력의 ([NoirShieldUpDonQuixote]/10)%만큼 보호막 얻음 (턴당 1회)</style>\n[StartBattle] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">3</style> 증가 (턴당 1회)\n<style="highlight">[WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, <style="highlight">피해량 +10%</style>
   źródło: Skills_personality-03.json :: dataList[id=1031504].levelList[level=3].desc
   limit: do 960 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [OathFieldDonQuixote], [NoirShieldUpDonQuixote], [ChargeNoirAlly], [WhenUse], [Vibration], [NoirNailDonQuixote]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [OathFieldDonQuixote] = 보존 신역 / Sanctum of Conservation; [NoirShieldUpDonQuixote] = 검은 신의 가호 / Blessing of the Obsidian God; [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail
   EN: [StartBattle] Gain 3 [OathFieldDonQuixote] (once per turn)\n[StartBattle] Heal <style="highlight">5</style> SP on self and 1 other "Le Noir" allied Identity that has the lowest SP (once per turn)\n<style="highlight">[StartBattle] Apply the following effects depending on [NoirShieldUpDonQuixote] on self:\n- At 100 [NoirShieldUpDonQuixote], activate "With Each Smite, I Sever Thine Advent!" instead (once per turn; can activate for Unopposed Attacks)\n- At fewer than 100 [NoirShieldUpDonQuixote], gain Shield equal to ([NoirShieldUpDonQuixote] / 10)% of this unit's max HP (once per turn)</style>\n[StartBattle] Gain +<style="highlight">3</style> [ChargeNoirAlly] Count (once per turn)\n<style="highlight">[WhenUse] If target has 6+ ([Vibration] Potency + [NoirNailDonQuixote]), Coin Power +1</style>\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 <style="highlight">and deal +10% damage</style>
   PL:
336. [Obrona (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-03.json :: dataList[id=1031504].levelList[level=3].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">3</style> [ChargeNoirAlly] Count
   PL:
337. [Obrona (ulepszenie 4) — opis] [StartBattle] [OathFieldDonQuixote] 3 얻음 (턴당 1회)\n[StartBattle] 자신과 자신을 제외한 정신력이 가장 낮은 르누아르 소속 아군 인격 1명의 정신력 <style="highlight">6</style> 회복 (턴당 1회)\n[StartBattle] 자신의 [NoirShieldUpDonQuixote]가\n- 100이면, 대신 ‘거듭 내리쳐, 탄생을 끊으리라!’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)\n- 100 미만이면, 자신의 최대 체력의 ([NoirShieldUpDonQuixote]/10)%만큼 보호막 얻음 (턴당 1회)\n[StartBattle] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가 (턴당 1회)\n[WhenUse] 대상의 [Vibration] 위력과 [NoirNailDonQuixote]의 합 <style="highlight">6당</style>, 코인 위력 +1 <style="highlight">(최대 2)</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +<style="highlight">20%</style>
   źródło: Skills_personality-03.json :: dataList[id=1031504].levelList[level=4].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [OathFieldDonQuixote], [NoirShieldUpDonQuixote], [ChargeNoirAlly], [WhenUse], [Vibration], [NoirNailDonQuixote]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [OathFieldDonQuixote] = 보존 신역 / Sanctum of Conservation; [NoirShieldUpDonQuixote] = 검은 신의 가호 / Blessing of the Obsidian God; [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [NoirNailDonQuixote] = 약속된 못 / Promised Nail
   EN: [StartBattle] Gain 3 [OathFieldDonQuixote] (once per turn)\n[StartBattle] Heal <style="highlight">6</style> SP on self and 1 other "Le Noir" allied Identity that has the lowest SP (once per turn)\n[StartBattle] Apply the following effects depending on [NoirShieldUpDonQuixote] on self:\n- At 100 [NoirShieldUpDonQuixote], activate "With Each Smite, I Sever Thine Advent!" instead (once per turn; can activate for Unopposed Attacks)\n- At fewer than 100 [NoirShieldUpDonQuixote], gain Shield equal to ([NoirShieldUpDonQuixote] / 10)% of this unit's max HP (once per turn)\n[StartBattle] Gain +<style="highlight">4</style> [ChargeNoirAlly] Count (once per turn)\n[WhenUse] <style="highlight">Coin Power +1 for every 6 ([Vibration] Potency + [NoirNailDonQuixote]) on target (max 2)</style>\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +<style="highlight">20</style>% damage
   PL:
338. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-03.json :: dataList[id=1031504].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 307 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Pasywka bojowa (od ulepszenia 1) — nazwa] 말레우스 프로미시오니스
   źródło: Passives.json :: dataList[id=1031502].name
   limit: do 40 znaków
   EN: Malleus Promissionis
   PL: Malleus Promissionis
340. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 첫 등장 시 자신의 [ChargeNoirAlly] 횟수 10 증가하고, 자신을 제외한 르누아르 소속 아군 인격의 [Charge] 횟수 2 증가\n\n스킬 효과로 [NoirNailDonQuixote] 부여 시 자신의 [ChargeNoirAlly] 횟수가\n- 12 이상이면, [NoirNailDonQuixote] 부여량 +1, 자신의 [ChargeNoirAlly] 횟수 4 소모\n- 12 미만이면, 자신의 [ChargeNoirAlly] 횟수 2 소모\n- 부족하면, 대신 [NoirNailDonQuixote]을 부여하지 않음\n- 이 효과로 인해서 [NoirNailDonQuixote]을 부여하는 스킬이 [Charge] 횟수를 소모하는 스킬로 취급됨\n\n전투 중 누적으로 자신의 [ChargeNoirAlly] 횟수를 10 소모할 때마다 [ChargeNoirAlly] 위력 1 얻음
   źródło: Passives.json :: dataList[id=1031502].desc
   limit: do 870 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoirAlly], [Charge], [NoirNailDonQuixote]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [Charge] = 충전 / Charge; [NoirNailDonQuixote] = 약속된 못 / Promised Nail
   EN: Upon entering the Encounter for the first time, gain +10 [ChargeNoirAlly] Count and apply +2 [Charge] Count on other "Le Noir" allied Identities\n\nWhen inflicting [NoirNailDonQuixote] using Skill effects:\n- At 12+ [ChargeNoirAlly] Count, inflict +1 more [NoirNailDonQuixote] and consume 4 [ChargeNoirAlly] Count\n- At fewer than 12 [ChargeNoirAlly] Count, consume 2 [ChargeNoirAlly] Count\n- At insufficient [ChargeNoirAlly] Count, does not inflict [NoirNailDonQuixote]\n- Skills that inflict [NoirNailDonQuixote] due to this effect count as Skills that consume [Charge] Count\n\nGain 1 [ChargeNoirAlly] Potency every time this unit consumes 10 cumulative [ChargeNoirAlly] Count in this Encounter
   PL:
341. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] [ChargeNoirAlly] 횟수와 르누아르 아군의 [Charge] 횟수 증가\n[NoirNailDonQuixote] 부여 시 [ChargeNoirAlly] 횟수 소모, [ChargeNoirAlly] 횟수가 일정 수치 이상이면 부여량 증가\n[ChargeNoirAlly] 횟수를 누적 소모하면 [ChargeNoirAlly] 위력 얻음
   źródło: Passives.json :: dataList[id=1031502].summary
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoirAlly], [Charge], [NoirNailDonQuixote]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [Charge] = 충전 / Charge; [NoirNailDonQuixote] = 약속된 못 / Promised Nail
   EN: Gain [ChargeNoirAlly] Count; "Le Noir" allies gain [Charge] Count\nConsume [ChargeNoirAlly] Count when inflicting [NoirNailDonQuixote]; inflict more [NoirNailDonQuixote] when at sufficient [ChargeNoirAlly] Count\nGain [ChargeNoirAlly] Potency by consuming [ChargeNoirAlly] Count
   PL:
342. [Pasywka bojowa (od ulepszenia 1) — tekst klimatyczny] 망치는 못을 박는다. 망치가 두드리는 것은 못뿐이다. 망치에 맞는 것은 못이다. 그렇게 약속되었다.
   źródło: Passives.json :: dataList[id=1031502].flavor
   limit: do 160 znaków
   EN: A hammer drives nails. This hammer strikes nothing but nails. Whatever it strikes is a nail. That is what was agreed upon.
   PL:
343. [Pasywka bojowa (od ulepszenia 1) — nazwa] 보존의 사명
   źródło: Passives.json :: dataList[id=1031503].name
   limit: do 40 znaków
   EN: Mission of Conservation
   PL: Misja zachowania
344. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 첫 등장 시 [NoirShieldUpDonQuixote] 25 얻음\n\n자신의 [ChargeNoirAlly] 횟수를 소모하거나 최대치를 초과하여 얻으면, (해당 수치 x 5)만큼 [NoirShieldUpDonQuixote] 얻음 (턴당 최대 30)\n\n보호막이 있는 아군 인격이 피격 시 자신이 [NoirShieldUpDonQuixote] 2 얻음 (턴당 최대 10)\n- 해당 아군 인격이 [PersonalityCharge]이면, 대신 [NoirShieldUpDonQuixote] 5 얻음
   źródło: Passives.json :: dataList[id=1031503].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n, [NoirShieldUpDonQuixote], [ChargeNoirAlly], [PersonalityCharge]
   znaczenie tagów: [NoirShieldUpDonQuixote] = 검은 신의 가호 / Blessing of the Obsidian God; [ChargeNoirAlly] = 보존 / Preservation; [PersonalityCharge] = 충전 인격 / Charge Identity
   EN: Upon entering the Encounter for the first time, gain 25 [NoirShieldUpDonQuixote]\n\nWhen consuming [ChargeNoirAlly] Count, or when gaining [ChargeNoirAlly] Count past its max cap, gain ([ChargeNoirAlly] Count consumed or surplus [ChargeNoirAlly] Count x 5) [NoirShieldUpDonQuixote] (max 30 per turn)\n\nWhen an allied Identity that has Shield is hit, this unit gains 2 [NoirShieldUpDonQuixote] (max 10 per turn)\n- If the said allied Identity is a [PersonalityCharge], gain 5 [NoirShieldUpDonQuixote] instead
   PL:
345. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] [NoirShieldUpDonQuixote] 얻음
   źródło: Passives.json :: dataList[id=1031503].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [NoirShieldUpDonQuixote]
   znaczenie tagów: [NoirShieldUpDonQuixote] = 검은 신의 가호 / Blessing of the Obsidian God
   EN: Gain [NoirShieldUpDonQuixote]
   PL:
346. [Pasywka bojowa (od ulepszenia 1) — nazwa] 신의 뜻과 가치가 우리와 함께하리…
   źródło: Passives.json :: dataList[id=1031504].name
   limit: do 60 znaków
   EN: The Lord's Will and Values Be With Us...
   PL: Niech wola i wartości Pana będą z nami…
347. [Pasywka bojowa (od ulepszenia 1) — opis] 자신을 제외한 르누아르 소속 아군 인격이 적에게 공격 스킬, 반격 스킬의 사용 전, 자신이 ‘심판!’으로 메인 타겟을 우선으로 일방 공격함 (턴당 1회)\n\n기본 스킬의 마지막 코인 시작 시 (자신의 [ChargeNoirAlly] 위력 + 대상의 [NoirNailDonQuixote]/2)만큼 해당 코인의 최종 위력이 증가함 (최대 5)\n\n자신에게 [OathFieldDonQuixote]이 있으면, 기본 스킬 1/2/3의 합 위력 +1/+2/+3\n\n[NoirNailDonQuixote]이 있는 대상에게 [VibrationExplosion] 발생 시 자신과 자신을 제외한 [Charge] 횟수가 가장 적은 아군 [PersonalityCharge] 1명의 [Charge] 횟수 2 증가 (턴당 2회)
   źródło: Passives.json :: dataList[id=1031504].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoirAlly], [NoirNailDonQuixote], [OathFieldDonQuixote], [VibrationExplosion], [Charge], [PersonalityCharge]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [OathFieldDonQuixote] = 보존 신역 / Sanctum of Conservation; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Charge] = 충전 / Charge; [PersonalityCharge] = 충전 인격 / Charge Identity
   EN: Before another "Le Noir" allied Identity uses Attack Skills or Counter Skills on an enemy, this unit uses "Judgment!" Skill as an Unopposed Attack against the main target (once per turn)\n\nOn the final Coin Start of a Base Skill, the said Coin gains Final Power +([ChargeNoirAlly] Potency on self + ([NoirNailDonQuixote] on target / 2)) (max 5)\n\nIf this unit has [OathFieldDonQuixote], Base Skill 1/2/3 gains Clash Power +1/+2/+3\n\nWhen [VibrationExplosion] triggers on a target that has [NoirNailDonQuixote], this unit and 1 other allied [PersonalityCharge] that has the lowest [Charge] Count gain +2 [Charge] Count (2 times per turn)
   PL:
348. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 르누아르 아군이 공격하기 전 ‘심판!’ 사용\n기본 스킬 마지막 코인 최종 위력 증가[TabExplain]\n[OathFieldDonQuixote]이 있으면 기본 스킬 합 위력 증가[TabExplain]\n[NoirNailDonQuixote]이 있는 대상에게 [VibrationExplosion] 시 [Charge] 횟수 증가
   źródło: Passives.json :: dataList[id=1031504].summary
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain], [OathFieldDonQuixote], [NoirNailDonQuixote], [VibrationExplosion], [Charge]
   znaczenie tagów: [OathFieldDonQuixote] = 보존 신역 / Sanctum of Conservation; [NoirNailDonQuixote] = 약속된 못 / Promised Nail; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Charge] = 충전 / Charge
   EN: Use "Judgment!" Skill before a "Le Noir" ally attacks\nBase Skill final Coins gain Final Power\nIf [OathFieldDonQuixote] is active, Base Skills gain Clash Power\nGain [Charge] Count when triggering [VibrationExplosion] on targets that have [NoirNailDonQuixote]
   PL:
349. [Pasywka bojowa (od ulepszenia 1) — tekst klimatyczny] 모든 것이 불확실한 이 세상에서 우리를 인도하시고 지키시는 것은 오직 단 하나, 검은 신의 말씀이니, 그 말씀이 길이 되고 빛이 되어 우리를 비추시매, 비로소 우리에게 의미가 부여되더라.
   źródło: Passives.json :: dataList[id=1031504].flavor
   limit: do 270 znaków
   EN: The Obsidian God's words be our guiding light, our armor and shield in this troubled world of uncertainties; becometh His Voice the shining beam of light upon us, thereby bestowing us with meaning so coveted.
   PL:
350. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Pride, posiadane 1× Envy, posiadane 1× Sloth) — nazwa] 검은 언약
   źródło: Passives.json :: dataList[id=1031501].name
   limit: do 40 znaków
   EN: Obsidian Covenant
   PL: Czarne przymierze
351. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Pride, posiadane 1× Envy, posiadane 1× Sloth) — opis] 전투 종료 시 자신에게 [OathFieldDonQuixote]이 있으면, 다음 턴에 [Agility] 1 얻음\n\n자신의 기본 공격 스킬로 메인 타겟에게 가하는 피해량 +(자신의 [ChargeNoirAlly] 위력 x 3)% (최대 15%)
   źródło: Passives.json :: dataList[id=1031501].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [OathFieldDonQuixote], [Agility], [ChargeNoirAlly]
   znaczenie tagów: [OathFieldDonQuixote] = 보존 신역 / Sanctum of Conservation; [Agility] = 신속 / Haste; [ChargeNoirAlly] = 보존 / Preservation
   EN: Combat End: If this unit has [OathFieldDonQuixote], gain 1 [Agility] next turn\n\nThis unit's Base Attack Skills deal +([ChargeNoirAlly] Potency on self x 3)% damage against the main target (max 15%)
   PL:
352. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Pride, posiadane 1× Envy, posiadane 1× Sloth) — podsumowanie] [OathFieldDonQuixote]이 있으면 다음 턴에 [Agility] 얻음\n기본 공격 스킬로 메인 타겟에게 가하는 피해량 증가[TabExplain]
   źródło: Passives.json :: dataList[id=1031501].summary
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [OathFieldDonQuixote], [Agility], [TabExplain]
   znaczenie tagów: [OathFieldDonQuixote] = 보존 신역 / Sanctum of Conservation; [Agility] = 신속 / Haste
   EN: If [OathFieldDonQuixote] is active, gain [Agility] next turn\nBase Attack Skills deal more damage against the main target
   PL:
353. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Pride, posiadane 1× Envy, posiadane 1× Sloth) — tekst klimatyczny] 그분의 목소리를 들었다. 그분께서 약속하시더군, 이 모든 것에는 의미가 있다고.
   źródło: Passives.json :: dataList[id=1031501].flavor
   limit: do 120 znaków
   EN: I heard His voice, His promise: "Everything that exists has meaning."
   PL:
354. [Pasywka bojowa (od ulepszenia 4, posiadane 1× Pride, posiadane 1× Envy, posiadane 1× Sloth) — nazwa] 검은 언약
   źródło: Passives.json :: dataList[id=1031511].name
   (powtórzenie elementu 350 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
355. [Pasywka bojowa (od ulepszenia 4, posiadane 1× Pride, posiadane 1× Envy, posiadane 1× Sloth) — opis] 전투 종료 시 자신에게 [OathFieldDonQuixote]이 있으면, 다음 턴에 [Agility] 2 얻음\n\n자신의 기본 공격 스킬로 메인 타겟에게 가하는 피해량 +(자신의 [ChargeNoirAlly] 위력 x 6)% (최대 30%)
   źródło: Passives.json :: dataList[id=1031511].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [OathFieldDonQuixote], [Agility], [ChargeNoirAlly]
   znaczenie tagów: [OathFieldDonQuixote] = 보존 신역 / Sanctum of Conservation; [Agility] = 신속 / Haste; [ChargeNoirAlly] = 보존 / Preservation
   EN: Combat End: If this unit has [OathFieldDonQuixote], gain 2 [Agility] next turn\n\nThis unit's Base Attack Skills deal +([ChargeNoirAlly] Potency on self x 6)% damage against the main target (max 30%)
   PL:
356. [Pasywka bojowa (od ulepszenia 4, posiadane 1× Pride, posiadane 1× Envy, posiadane 1× Sloth) — podsumowanie] [OathFieldDonQuixote]이 있으면 다음 턴에 [Agility] 얻음\n기본 공격 스킬로 메인 타겟에게 가하는 피해량 증가[TabExplain]
   źródło: Passives.json :: dataList[id=1031511].summary
   (powtórzenie elementu 352 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Pasywka bojowa (od ulepszenia 4, posiadane 1× Pride, posiadane 1× Envy, posiadane 1× Sloth) — tekst klimatyczny] 그분의 목소리를 들었다. 그분께서 약속하시더군, 이 모든 것에는 의미가 있다고.
   źródło: Passives.json :: dataList[id=1031511].flavor
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Pasywka wsparcia (od ulepszenia 3, posiadane 2× Envy, posiadane 2× Sloth) — nazwa] 진형 보존
   źródło: Passives.json :: dataList[id=1031521].name
   limit: do 40 znaków
   EN: Formation Conservation
   PL: Zachowanie szyku
359. [Pasywka wsparcia (od ulepszenia 3, posiadane 2× Envy, posiadane 2× Sloth) — opis] 전투 시작 시 전장에 있는 아군 [PersonalityCharge] 1명당, 이번 턴에 모든 아군 [PersonalityCharge]이 받는 피해량 -2% (최소 -10%)
   źródło: Passives.json :: dataList[id=1031521].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [PersonalityCharge]
   znaczenie tagów: [PersonalityCharge] = 충전 인격 / Charge Identity
   EN: All allied [PersonalityCharge] take -2% damage this turn for every allied [PersonalityCharge] on the field at Combat Start (max -10%)
   PL:
360. [Pasywka wsparcia (od ulepszenia 3, posiadane 2× Envy, posiadane 2× Sloth) — podsumowanie] 아군 [PersonalityCharge]이 받는 피해량 감소
   źródło: Passives.json :: dataList[id=1031521].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PersonalityCharge]
   znaczenie tagów: [PersonalityCharge] = 충전 인격 / Charge Identity
   EN: Allied [PersonalityCharge] take less damage
   PL:
361. [Kwestia głosowa [get_10315_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=get_10315_1].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Kwestia głosowa [get_10315_1] (Identity Acquisition)] 신께서 이르시되, 안락함은 르누아르의 것이요, 고난과 망치는 브랜드 매니저인 본인의 몫이라.\n그 합당한 책임을 쥐고 그대에게 묻지. 그대는 규율을 따르는 자인가. 아니면… 규율을 어지럽히는 자인가.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=get_10315_1].dlg
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: And thus saith the Lord: "Unto Le Noir be contentment, and unto the Brand Manager be tribulation and hammer."\nWith this sacred duty in mine hand, I call thee to answer: art thou an adherent of the rules, or... a fomenter of anarchy?
   PL:
363. [Kwestia głosowa [lobby_morning_10315_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=lobby_morning_10315_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Kwestia głosowa [lobby_morning_10315_1] (Morning Greeting)] 새로운 시즌이 시작되었군. 이번에도 정의롭고 용맹스럽게, 어떠한 역경에도 굴하지 않고 나아가세나.\n이 백화점에 있는 수억의 고객들이 르누아르의 패션을 우러러볼 수 있도록.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=lobby_morning_10315_1].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lo, a new season is upon us again. Once more shall we march forth in justice and valor. Lord, give me strength to gallop on through the trials in unfaltering adamance.\nLet Le Noir be laid upon the pedestal of fashion, which the hundreds of millions of customers at the Grand Magasin may worship and adore.
   PL:
365. [Kwestia głosowa [lobby_noon_10315_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=lobby_noon_10315_1].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Kwestia głosowa [lobby_noon_10315_1] (Afternoon Greeting)] 햇살이 강해지니, 끔찍한 르네앙들이 눈에 밟히는군.그들의 진실된 목적은 르루주와 다를 바 없지만… 한가롭게 빛을 쬐며 빈둥거리는 자들에게 너무 많은 주의를 기울이고 싶지는 않아.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=lobby_noon_10315_1].dlg
   limit: do 340 znaków
   EN: As sunlight groweth intense, those abominable Néants press upon mine eyes... Though selfsame may their ultimate purpose be to the Rouges' endeavor... I would be loath to squander my vigilance on idlers who do naught but bask under the light in torpid indolence.
   PL:
367. [Kwestia głosowa [lobby_night_10315_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=lobby_night_10315_1].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
368. [Kwestia głosowa [lobby_night_10315_1] (Evening Greeting)] …곧 시즌 마감인가. 바삐 돌아다녔더니, 그대에게 입혀준 갑옷이 벌써 다 해져버렸군.\n수선사는 바쁠 테고… 오늘 업무가 끝나면 4층에 방문할테니 너무 상심치 마시게나, 로시난테여.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=lobby_night_10315_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Thus cometh the season's end. Brutal were the toils, and in our march, the many lames of the armor bestowed upon thee have been weathered and spent.\nThe Alterationist must be quite occupied at the moment... But pray, bestill thy heart, dearest Rocinante, for when today's labors end, we shall pay a visit to the fourth floor.
   PL:
369. [Kwestia głosowa [smalltalk_10315_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=smalltalk_10315_1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [Kwestia głosowa [smalltalk_10315_1] (Chatter #1)] 명품관을 르루주에게 내어준 이후, 평판이 날이 갈 수록 내려가는군… 이런 시즌엔 브랜드를 고급화하고 희소성을 높이는 전략이 유효했지.\n…가치 보존을 위해 대대적인 리콜을 진행하겠네. 우선 르카키들에게 판매된 옷부터 순리대로 회수하도록.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=smalltalk_10315_1].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Our reputation hath taken a downward trend following our surrender of the Luxury Hall to the Rouges...\nIn seasons such as these, stratagem of premiumization and artificial scarcity have always proved to prevail.\n... To preserve the value and worth of our brand, I hereby issue a general recall. First, let us commence by recalling products sold to Le Kaki.
   PL:
371. [Kwestia głosowa [smalltalk_10315_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=smalltalk_10315_2].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Kwestia głosowa [smalltalk_10315_2] (Chatter #2)] 2층에서 자리를 잃었지만, 너무 상심치 마시게. 르누아르의 영광이 명품관에만 있는 게 아니잖는가?\n본인은 브랜드 매니저로서 고귀하지 못한 르누아르들 또한 품고, 그들이 르누아르에 걸맞은 패션을 추구할 수 있도록 돕겠네. 그대들도 할 수 있는 일을 하게나.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=smalltalk_10315_2].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Though we have lost our stronghold on the second floor, prithee, do not lose heart! 'Tis not solely the Luxury Hall wherein the glory of Le Noir lies.\nI am the Brand Manager—'tis my responsibility to embrace even the Noirs who are ignoble, and assist them to raise their prestige to a level befitting that of Le Noir's name. Do what thou canst to help.
   PL:
373. [Kwestia głosowa [smalltalk_10315_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=smalltalk_10315_3].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [Kwestia głosowa [smalltalk_10315_3] (Chatter #3)] 본인에게는 이미 섬기는 목소리가 있네. 그대의 따스한 위로는 감사하나…신의를 저버릴 생각은 없다네.\n설령 이 신앙심을 검은 신께서 알아주시지 않더라도.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=smalltalk_10315_3].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Thy warm consolation I receive with gratitude... yet my heart hath already sworn fealty unto a Voice, and I shan't fain abandon my loyalty.\n... Though unaware may the Obsidian God be... of my devotion.
   PL:
375. [Kwestia głosowa [smalltalk_10315_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=smalltalk_10315_4].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
376. [Kwestia głosowa [smalltalk_10315_4] (Post-Uptie Chat 1)] 목소리께서 '거짓 신'의 놀음에 이상하리만치 관심을 두지 않는 것은… 본인의 착각이 아닌 것 같네만.\n자꾸만 어긋나는 질서마저 운명의 편린에 불과한 것인가… 아니면 이 또한 본인의 자격을 시험하시는 것인가. 후우. 이 헝클어진 머릿속부터 정리해야겠군.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=smalltalk_10315_4].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Tis no fancy of mine that the noble Voice showeth strange indifference to the sport of the "false god"...\nIs the breaking of order, too, but compliant threads of destiny as written...? Or does He see fit to assay my worth? *sigh* I must comb these snarls from mine own thoughts.
   PL:
377. [Kwestia głosowa [smalltalk_10315_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=smalltalk_10315_5].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Kwestia głosowa [smalltalk_10315_5] (Post-Uptie Chat 2)] 플로어 매니저에게도 알리지 않고, 조용히 처리했건만… 수선사에게 맡길 황금 실타래가 기어코 르루주의 손에 넘어갔군.\n소문이 새어나간 게 아니라면, 거짓된 신 따위가 예언이라도 엿보았단 말인가?
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=smalltalk_10315_5].dlg
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I had thought I settled this matter beneath silence's cloak, outside even the Floor Managers' peering eyes... So how have the wretched Rouges intercepted the Golden Skein meant for the Alterationist's hands?\nIf none of us Noirs have tattled this tale, then... Could it be—as preposterous a thought it is to entertain—that the false god hath stolen a glimpse of the prophecy?
   PL:
379. [Kwestia głosowa [neglect_10315_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=neglect_10315_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
380. [Kwestia głosowa [neglect_10315_1] (Idle)] …오늘은 매장이 고요하군. 목소리시여… 르누아르를 두고 어디로 가셨는가.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=neglect_10315_1].dlg
   limit: do 140 znaków
   EN: ... Silence hath befallen the shop. O Voice... whither have You gone? We of the Noir await Your coming.
   PL:
381. [Kwestia głosowa [gacksung_10315_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=gacksung_10315_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [Kwestia głosowa [gacksung_10315_1] (Uptying)] 결국 예언에 따라 르루주의 꿈은 악으로 점철될 터. 본인은 그대들의 탐욕스럽고 굶주린 꿈에 못을 세우고… 힘껏, 내리치겠네.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=gacksung_10315_1].dlg
   limit: do 260 znaków
   EN: The prophecy shall have its due—the dream of the Rouges will be consumed by stains of evil. I angle these nails mine upon thy dream of avarice and gluttony... and bring this hammer down with all my might.
   PL:
383. [Kwestia głosowa [formation_10315_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=formation_10315_1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
384. [Kwestia głosowa [formation_10315_1] (Deployment)] 망치를 쥐었으니, 내려치는 것이 순리일 터.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=formation_10315_1].dlg
   limit: do 120 znaków
   EN: A hammer once gripped must be brought down—that is simply the natural law.
   PL:
385. [Kwestia głosowa [battleentry_10315_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battleentry_10315_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [Kwestia głosowa [battleentry_10315_1] (Stage Entry)] 길을 비켜라. 그리하면 그대들의 정의를 의심치 아니하겠다.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battleentry_10315_1].dlg
   limit: do 130 znaków
   EN: Thou shalt make way in anticipation of my coming. Do this, and thy justice shan't fall to doubt.
   PL:
387. [Kwestia głosowa [battle_select_10315_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_select_10315_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Kwestia głosowa [battle_select_10315_1] (Viewed in Battle)] 쉿. 묵시하시게. 곧 검은 신께서 목소리를 내리실 때이니.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_select_10315_1].dlg
   limit: do 140 znaków
   EN: Shh. Witness thou in silence, for the Obsidian God shall bestow upon us a blessing of His Voice anon.
   PL:
389. [Kwestia głosowa [battle_endcommand_10315_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_endcommand_10315_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
390. [Kwestia głosowa [battle_endcommand_10315_1] (Commencing Attack)] 내가 그대들의 앞에 서겠다.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_endcommand_10315_1].dlg
   limit: do 120 znaków
   EN: I shall be the vanguard, so that thou mayest find safety behind me.
   PL:
391. [Kwestia głosowa [battle_enemy_break_10315_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_enemy_break_10315_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Kwestia głosowa [battle_enemy_break_10315_1] (Enemy Stagger)] 묵시하라.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_enemy_break_10315_1].dlg
   limit: do 120 znaków
   EN: Witness thou in silence.
   PL:
393. [Kwestia głosowa [battle_break_10315_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_break_10315_1].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
394. [Kwestia głosowa [battle_break_10315_1] (Staggered)] …불경하군.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_break_10315_1].dlg
   limit: do 120 znaków
   EN: ... Profane.
   PL:
395. [Kwestia głosowa [battle_kill_10315_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_kill_10315_1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
396. [Kwestia głosowa [battle_kill_10315_1] (Enemy Killed)] 이는 곧 신의 징벌이니.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_kill_10315_1].dlg
   limit: do 120 znaków
   EN: God's vengeance is swift and final.
   PL:
397. [Kwestia głosowa [battle_dead_10315_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_dead_10315_1].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [Kwestia głosowa [battle_dead_10315_1] (Death)] 나 또한… 보존되리라…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_dead_10315_1].dlg
   limit: do 120 znaków
   EN: I too... shall be... eternally preserved...
   PL:
399. [Kwestia głosowa [choice_success_p_10315_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=choice_success_p_10315_2].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [Kwestia głosowa [choice_success_p_10315_2] (Check Passed)] 검은 신께서 보우하사, 망설임도 실패도 없지 않겠는가.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=choice_success_p_10315_2].dlg
   limit: do 120 znaków
   EN: There can be no hesitation nor failure, for the Obsidian God watcheth over us.
   PL:
401. [Kwestia głosowa [choice_fail_n_10315_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=choice_fail_n_10315_1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Kwestia głosowa [choice_fail_n_10315_1] (Check Failed)] 불운에 부딪혔다는 것은 곧 행운이 가까이에 있음을 의미하지.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=choice_fail_n_10315_1].dlg
   limit: do 120 znaków
   EN: Despair ye not in the face of misfortune; 'tis but a portent of imminent providence.
   PL:
403. [Kwestia głosowa [battle_clear_10315_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_clear_10315_1].desc
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [Kwestia głosowa [battle_clear_10315_1] (Victory Cry)] 비록 많은 이들이 바닥으로 떨어졌으나, 괜한 근심은 가지지 마시게. 시지프 백화점은 우리가 견뎌온 모든 고통을 기억하고 있으니…\n쓰러진 르누아르 또한 옷감이자 기둥으로서… 영원을 직조함에 이바지할 테니.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_clear_10315_1].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Though many have fallen to the ground, forsooth... Thou needst not concern thyself, for every moment of our suffering is etched into and remembered by Grand Magasin Sisyphe itself.\nThe fallen Noirs, too, are fabric and pillar... who shall with us together weave eternity.
   PL:
405. [Kwestia głosowa [battle_clear_ex_10315_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_clear_ex_10315_1].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [Kwestia głosowa [battle_clear_ex_10315_1] (Extra Conditions Fulfilled)] …질서정연하고도 운명적인 결말이군. 검은 신께서는 여기까지 안배해두셨다는 말인가.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_clear_ex_10315_1].dlg
   limit: do 140 znaków
   EN: ... An orderly conclusion, drawn exactly as foretold by fate. Verily, the Obsidian God's wisdom is vast.
   PL:
407. [Kwestia głosowa [battle_defeat_10315_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_defeat_10315_1].desc
   (powtórzenie elementu 113 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [Kwestia głosowa [battle_defeat_10315_1] (Defeat Wail)] 본인은… 어긋남 없는 질서를 따르고, 규율을 어기지 않았다… 설령 이를 지키는 것에… 목숨이… 들더라도…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Contem_10315.json :: dataList[id=battle_defeat_10315_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I... have followed the path of unerring order... and never veered off course...\nEven when... the price of that devotion... was to be my life...
   PL:

## [000] Wedge Office Fixer — Don Quixote — 쐐기 사무소 해결사
- ID Tożsamości: `10316` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: wydarzenie 9110 · HP bazowe: 72 · szybkość: 3–5 / 3–6 / 4–6 / 4–6
- odporności: Slash ×1 (Normal), Penetrate ×0,5 (Endured), Hit ×2 (Fatal) · słowa kluczowe: Poise, Tremor

409. [Karta Tożsamości — tytuł] 쐐기 사무소\n해결사
   źródło: Personalities.json :: dataList[id=10316].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Wedge Office\nFixer
   PL: Fikser\nBiura Klin
410. [Karta Tożsamości — nazwa] 돈키호테
   źródło: Personalities.json :: dataList[id=10316].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
411. [Karta Tożsamości — nazwa z tytułem] 돈키호테
   źródło: Personalities.json :: dataList[id=10316].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
412. [Karta Tożsamości — opis] 돈키호테의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=10316].desc
   limit: do 120 znaków
   EN: Don Quixote’s 16th Identity
   PL:
413. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 격돌
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=1].name ; dataList[id=1031601].levelList[level=2].name ; dataList[id=1031601].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Penetrate · moc bazowa: 6 · monety: 1 (+7)
   limit: do 40 znaków
   EN: Collision
   PL: Zderzenie
414. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] [Breath] 3 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용\n[WinDuel] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=1].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [WhenUse], [Breath], [ComboSkill], [BattleFieldKnow], [WinDuel], [PenetrateDamageUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis; [WinDuel] = [합 승리시] / [Clash Win]; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [WhenUse] Gain 3 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once\n[WinDuel] Gain 1 [PenetrateDamageUp] next turn (once per turn)
   PL:
415. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 317 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [ReUseOnSucceedAttack] [WedgeMarkGreen] 1 부여
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1031601].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1031601].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [WedgeMarkGreen]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [WedgeMarkGreen] = 쐐기 - 싱클레어 / Wedge - Sinclair
   EN: [ReUseOnSucceedAttack] Inflict 1 [WedgeMarkGreen]
   PL:
417. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] <style="highlight">4</style> 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">2</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용\n[WinDuel] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=2].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, <noparse>, </noparse>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow], [WinDuel], [PenetrateDamageUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis; [WinDuel] = [합 승리시] / [Clash Win]; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 2)</style>\n[WhenUse] Gain <style="highlight">4</style> [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">2</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once\n[WinDuel] Gain 1 [PenetrateDamageUp] next turn (once per turn)
   PL:
418. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">2</style> 부여
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=2].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 326 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
419. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] [Breath] 4 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +2\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용\n[WinDuel] 다음 턴에 [PenetrateDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=4].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, <noparse>, </noparse>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow], [WinDuel], [PenetrateDamageUp]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis; [WinDuel] = [합 승리시] / [Clash Win]; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max <style="highlight">3</style>)\n[WhenUse] Gain 4 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +2\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once\n[WinDuel] Gain 1 [PenetrateDamageUp] next turn (once per turn)
   PL:
420. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]<style="highlight"></style>
   PL:
421. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 빈틈 노리기
   źródło: Skills_personality-03.json :: dataList[id=1031602].levelList[level=1].name ; dataList[id=1031602].levelList[level=2].name ; dataList[id=1031602].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Penetrate · moc bazowa: 5 · monety: 2 (+6)
   limit: do 40 znaków
   EN: Gap Strike
   PL: Cios w lukę
422. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] [Breath] 2 얻음\n[WinDuel] 대상에게 [Vibration] 1 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031602].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [WinDuel], [Vibration], [VibrationExplosion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [WinDuel] = [합 승리시] / [Clash Win]; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [WhenUse] Gain 2 [Breath]\n[WinDuel] Inflict 1 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
423. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-03.json :: dataList[id=1031602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 277 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
425. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] <style="highlight">3</style> 얻음\n[WinDuel] 대상에게 [Vibration] 1 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031602].levelList[level=2].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Vibration], [WinDuel], [VibrationExplosion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 2)</style>\n[WhenUse] Gain <style="highlight">3</style> [Breath]\n[WinDuel] Inflict 1 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
426. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] <style="highlight">2</style> 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031602].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain <style="highlight">2</style> [Breath]
   PL:
427. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] <style="highlight">[OnStartCoin] 자신의 [BattleFieldKnow] 1당, 이 코인의 최종 위력 +1 (최대 4)</style>
   źródło: Skills_personality-03.json :: dataList[id=1031602].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [BattleFieldKnow]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: <style="highlight">[OnStartCoin] This Coin gains Final Power +1 for every [BattleFieldKnow] on self (max 4)</style>
   PL:
428. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031602].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1031602].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count<style="highlight"></style>
   PL:
429. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] [Breath] 3 얻음\n[WinDuel] 대상에게 [Vibration] 1 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031602].levelList[level=4].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Vibration], [WinDuel], [VibrationExplosion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max <style="highlight">3</style>)\n[WhenUse] Gain 3 [Breath]\n[WinDuel] Inflict 1 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
430. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
431. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnStartCoin] 자신의 [BattleFieldKnow] 1당, 이 코인의 최종 위력 +1 (최대 4)<style="highlight"></style>
   źródło: Skills_personality-03.json :: dataList[id=1031602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [BattleFieldKnow]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [OnStartCoin] This Coin gains Final Power +1 for every [BattleFieldKnow] on self (max 4)<style="highlight"></style>
   PL:
432. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 창 휩쓸기
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=3].name ; dataList[id=1031603].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 4 · monety: 3 (+5)
   limit: do 40 znaków
   EN: Speared Sweep
   PL: Zamach włócznią
433. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +20%\n[WinDuel] 대상에게 [Vibration] 2 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=3].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow], [WinDuel], [VibrationExplosion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis; [WinDuel] = [합 승리시] / [Clash Win]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +20% damage\n[WinDuel] Inflict 2 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
434. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1031603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 4 [Breath]
   PL:
435. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1031603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] 대상이 [Switch_Vibration]이나 [FusionVibration] 상태면, 피해량 +20%
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Switch_Vibration], [FusionVibration]
   znaczenie tagów: [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: If target is in either [Switch_Vibration] or [FusionVibration] states, deal +20% damage
   PL:
437. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnStartCoin] 자신의 [BattleFieldKnow] 1당, 이 코인의 최종 위력 +1 (최대 4)
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1031603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [BattleFieldKnow]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [OnStartCoin] This Coin gains Final Power +1 for every [BattleFieldKnow] on self (max 4)
   PL:
438. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 대상이 [Switch_Vibration] 상태가 아니면, [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1031603].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Switch_Vibration], [VibrationCollapse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay
   EN: [OnSucceedAttack] If target isn't in an [Switch_Vibration] state, trigger [Switch_Vibration] into [VibrationCollapse]
   PL:
439. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1031603].levelList[level=4].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 289 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">40%</style>\n[WinDuel] 대상에게 [Vibration] 2 부여하고 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=4].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <style="highlight">, </style>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow], [WinDuel], [VibrationExplosion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis; [WinDuel] = [합 승리시] / [Clash Win]; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">40</style>% damage\n[WinDuel] Inflict 2 [Vibration], then trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
441. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] 대상이 [Switch_Vibration]이나 [FusionVibration] 상태면, 피해량 +<style="highlight">30%</style>
   źródło: Skills_personality-03.json :: dataList[id=1031603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Switch_Vibration], [FusionVibration]
   znaczenie tagów: [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: If target is in either [Switch_Vibration] or [FusionVibration] states, deal +<style="highlight">30</style>% damage
   PL:
442. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 빈틈 없이 확실하게 꿰뚫어주지
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].name ; dataList[id=1031605].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 5 · monety: 3 (+5)
   limit: do 50 znaków
   EN: My Spear Shall Puncture Thee True!
   PL: Ma włócznia przebije cię na wylot!
443. [Umiejętność 4 (×0) (ulepszenie 3) — opis] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkGreen] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +30%\n[WinDuel] 대상에게 [Vibration] 4 부여하고 [VibrationExplosion]\n[EndSkill] 대상의 [WedgeMarkGreen] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [WedgeMarkGreen], [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow], [WinDuel], [VibrationExplosion], [EndSkill], [ComboWedge]
   znaczenie tagów: [WedgeMarkGreen] = 쐐기 - 싱클레어 / Wedge - Sinclair; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis; [WinDuel] = [합 승리시] / [Clash Win]; [VibrationExplosion] = 진동 폭발 / Tremor Burst …
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkGreen] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +30% damage\n[WinDuel] Inflict 4 [Vibration], then trigger [VibrationExplosion]\n[EndSkill] Remove all [WedgeMarkGreen] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL:
444. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1031605].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
445. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1031605].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 434 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1031605].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
447. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1031605].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
449. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 2 — opis] 크리티컬 피해량 +20%
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: Deal +20% damage on Critical Hit
   PL:
450. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — podsumowanie] 크리티컬 피해량이 증가
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#1].summary ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#1].summary
   limit: do 120 znaków
   EN: Deal more damage on Critical Hit
   PL:
451. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] 피해량 +(40/대상의 관통 내성)% (최대 80%, 소수점 버림)
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: Deal +(40 / target's Pierce Resist.)% damage (max 80%; rounded down)
   PL:
452. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 3 — podsumowanie] 대상의 관통 내성이 낮을수록 피해량이 증가
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#2].summary ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#2].summary
   limit: do 120 znaków
   EN: Deal more damage the lower the target's Pierce Resist. is
   PL:
453. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 4 — opis] 대상이 [Switch_Vibration]이나 [FusionVibration] 상태면, 피해량 +30%
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Switch_Vibration], [FusionVibration]
   znaczenie tagów: [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: If target is in either [Switch_Vibration] or [FusionVibration] states, deal +30% damage
   PL:
454. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 4 — podsumowanie] 피해량 +30%
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#3].summary ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#3].summary
   limit: do 120 znaków
   EN: Damage +30%
   PL:
455. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 5 — opis] [OnStartCoin] 자신의 [BattleFieldKnow] 1당, 이 코인의 최종 위력 +2 (최대 8)
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#4].desc ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [BattleFieldKnow]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [OnStartCoin] This Coin gains Final Power +2 for every [BattleFieldKnow] on self (max 8)
   PL:
456. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 5 — podsumowanie] [OnStartCoin] [BattleFieldKnow]에 비례하여 최종 위력이 증가
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#4].summary ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#4].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [BattleFieldKnow]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [OnStartCoin] Gain Final Power based on [BattleFieldKnow]
   PL:
457. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 6 — opis] [OnSucceedAttack] 대상이 [Switch_Vibration] 상태가 아니면, [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#5].desc ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#5].desc
   (powtórzenie elementu 438 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 6 — podsumowanie] [OnSucceedAttack] [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#5].summary ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#5].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationCollapse], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationCollapse]
   PL:
459. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 7 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [WedgeMarkGreen] x 7)%만큼 관통 피해 (최대 56%)
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#6].desc ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#6].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [WedgeMarkGreen]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [WedgeMarkGreen] = 쐐기 - 싱클레어 / Wedge - Sinclair
   EN: [OnSucceedAttack] Deal Pierce damage equal to ([WedgeMarkGreen] on target x 7)% of this Coin's final damage (max 56%)
   PL:
460. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 7 — podsumowanie] [OnSucceedAttack] 대상의 [WedgeMarkGreen]에 비례하여 관통 피해
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#6].summary ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#6].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [WedgeMarkGreen]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [WedgeMarkGreen] = 쐐기 - 싱클레어 / Wedge - Sinclair
   EN: [OnSucceedAttack] Deal Pierce damage based on [WedgeMarkGreen] on target
   PL:
461. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 8 — opis] [OnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#7].desc ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#7].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL:
462. [Umiejętność 4 (×0) (ulepszenie 4) — opis] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkGreen] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">50%</style>\n[WinDuel] 대상에게 [Vibration] 4 부여하고 [VibrationExplosion]\n[EndSkill] 대상의 [WedgeMarkGreen] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=4].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <style="highlight">, </style>, \n, [WedgeMarkGreen], [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow], [WinDuel], [VibrationExplosion], [EndSkill], [ComboWedge]
   znaczenie tagów: [WedgeMarkGreen] = 쐐기 - 싱클레어 / Wedge - Sinclair; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis; [WinDuel] = [합 승리시] / [Clash Win]; [VibrationExplosion] = 진동 폭발 / Tremor Burst …
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkGreen] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Sinclair's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">50</style>% damage\n[WinDuel] Inflict 4 [Vibration], then trigger [VibrationExplosion]\n[EndSkill] Remove all [WedgeMarkGreen] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL:
463. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] 크리티컬 피해량 +<style="highlight">40%</style>
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal +<style="highlight">40</style>% damage on Critical Hit
   PL:
464. [Obrona (ulepszenia 1,3,4) — nazwa] 숨 고르기
   źródło: Skills_personality-03.json :: dataList[id=1031604].levelList[level=1].name ; dataList[id=1031604].levelList[level=3].name ; dataList[id=1031604].levelList[level=4].name
   kontekst: grzech: Pride · typ: obrona: unik · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Catch Breath
   PL: Złapanie oddechu
465. [Obrona (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력이 6 이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] 1 얻음 (턴당 3회)\n[OnBattleEnd] 이번 턴에 스킬 효과로 [BattleFieldKnow]을 얻지 못했으면, [BattleFieldKnow] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031604].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [OnSucceedEvade], [OnBattleEnd], [BattleFieldKnow]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [OnBattleEnd] = [전투 종료 시] / [Combat End]; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain 1 [Breath] (3 times per turn)\n[OnBattleEnd] If this unit could not gain [BattleFieldKnow] from Skill effects this turn, gain 1 [BattleFieldKnow] (once per turn)
   PL:
466. [Obrona (ulepszenie 3) — opis] <style="highlight">[StartBattle] 대상의 [WedgeMarkGreen]가 4 이상이면, 대신 ‘빈틈 없이 확실하게 꿰뚫어주지’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)</style>\n[WhenUse] 자신의 [Breath] 위력이 6 이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] <style="highlight">2</style> 얻음 (턴당 3회)\n[OnBattleEnd] 이번 턴에 스킬 효과로 [BattleFieldKnow]을 얻지 못했으면, [BattleFieldKnow] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031604].levelList[level=3].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [WedgeMarkGreen], [WhenUse], [Breath], [OnSucceedEvade], [OnBattleEnd], [BattleFieldKnow]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WedgeMarkGreen] = 쐐기 - 싱클레어 / Wedge - Sinclair; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [OnBattleEnd] = [전투 종료 시] / [Combat End]; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: <style="highlight">[StartBattle] If target has 4+ [WedgeMarkGreen], activate "My Spear Shall Puncture Thee True!" instead (once per turn; can activate for Unopposed Attacks)</style>\n[WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain <style="highlight">2</style> [Breath] (3 times per turn)\n[OnBattleEnd] If this unit could not gain [BattleFieldKnow] from Skill effects this turn, gain 1 [BattleFieldKnow] (once per turn)
   PL:
467. [Obrona (ulepszenie 4) — opis] [StartBattle] 대상의 [WedgeMarkGreen]가 4 이상이면, 대신 ‘빈틈 없이 확실하게 꿰뚫어주지’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)\n[WhenUse] 자신의 [Breath] 위력이 6 이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] 2 얻음 (턴당 3회)\n<style="highlight">[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)</style>\n[OnBattleEnd] 이번 턴에 스킬 효과로 [BattleFieldKnow]을 얻지 못했으면, [BattleFieldKnow] 1 얻음 (턴당 1회)
   źródło: Skills_personality-03.json :: dataList[id=1031604].levelList[level=4].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [WedgeMarkGreen], [WhenUse], [Breath], [OnSucceedEvade], [Agility], [OnBattleEnd], [BattleFieldKnow]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WedgeMarkGreen] = 쐐기 - 싱클레어 / Wedge - Sinclair; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Agility] = 신속 / Haste; [OnBattleEnd] = [전투 종료 시] / [Combat End]; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [StartBattle] If target has 4+ [WedgeMarkGreen], activate "My Spear Shall Puncture Thee True!" instead (once per turn; can activate for Unopposed Attacks)\n[WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain 2 [Breath] (3 times per turn)\n<style="highlight">[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)</style>\n[OnBattleEnd] If this unit could not gain [BattleFieldKnow] from Skill effects this turn, gain 1 [BattleFieldKnow] (once per turn)
   PL:
468. [Pasywka bojowa (od ulepszenia 1) — nazwa] 싱클레어 군! 내 움직임에 맞추시게!!
   źródło: Passives.json :: dataList[id=1031602].name
   limit: do 60 znaków
   EN: Ho, Young Sinclair! Thou Must Keep Apace!!
   PL: Mości Sinclairze, dotrzymaj mi kroku!!
469. [Pasywka bojowa (od ulepszenia 1) — opis] 편성창에서\n- <noparse>쐐기 사무소</noparse> 해결사 돈키호테를 편성하면, 자동으로 싱클레어의 인격이 <noparse>쐐기 사무소</noparse> 해결사 싱클레어로 편성됨\n- <noparse>쐐기 사무소</noparse> 해결사 싱클레어가 편성 해제되면, 자동으로 돈키호테의 인격이 <noparse>쐐기 사무소</noparse> 해결사가 아닌 가장 최근 편성했던 인격으로 편성됨 (편성창 진입 시점에 이미 <noparse>쐐기 사무소</noparse> 해결사 인격으로 편성된 상태라면, 편성 해제될 때 LCB 수감자 돈키호테로 편성됨)\n\n턴 시작 시부터 전투 시작 전까지 자신의 속도가 아군 <noparse>쐐기 사무소</noparse> 해결사 싱클레어 인격의 속도보다 느리면, 속도가 같아지도록 자신의 속도가 증가함 (둘 중 하나라도 정신력이 -45이거나 속도 고정 효과가 있으면, 이 효과는 발동하지 않음)
   źródło: Passives.json :: dataList[id=1031602].desc
   limit: do 990 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n
   EN: In the Team Loadout menu:\n- Equipping <noparse>Wedge Office</noparse> Fixer Don Quixote automatically equips Sinclair's Identity as <noparse>Wedge Office</noparse> Fixer Sinclair\n- When <noparse>Wedge Office</noparse> Fixer Sinclair is unequipped, automatically equip the most recently equipped Identity that isn't <noparse>Wedge Office</noparse> Fixer Don Quixote (If <noparse>Wedge Office</noparse> Fixer Don Quixote Identity was already equipped when entering the Team Loadout menu, removing this Identity will automatically equip the LCB Sinner Don Quixote Identity instead)\n\nFrom Turn Start ~ before Combat Start: If this unit's Speed is slower than allied <noparse>Wedge Office</noparse> Fixer Sinclair Identity's Speed, become faster until their Speed values are equal (this effect does not activate if either of the two Identities is at -45 SP, or is under an effect that fixes their Speed)
   PL:
470. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 편성 시 싱클레어의 인격이 자동으로 함께 편성됨\n자신의 속도가 싱클레어보다 느리면 속도가 같아지도록 증가
   źródło: Passives.json :: dataList[id=1031602].summary
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When Deployed, automatically Deploy the counterpart Identity for Sinclair\nIf this unit's Speed is slower than Sinclair's, become faster until their Speed values are equal
   PL:
471. [Pasywka bojowa (od ulepszenia 1) — nazwa] 쐐기 박기
   źródło: Passives.json :: dataList[id=1031603].name
   limit: do 40 znaków
   EN: Wedge Drive
   PL: Wbicie klina
472. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시 [BattleFieldKnow] 1 얻음\n\n아래 조건 중 하나라도 만족 시, 메인 타겟에게 [WedgeMarkYellow] 1 부여 (턴당 1회)\n- 메인 타겟에게 공격 스킬로 마지막 코인 적중 시\n- 자신의 회피 스킬로 공격자의 스킬의 모든 코인을 회피 성공할 시
   źródło: Passives.json :: dataList[id=1031603].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [BattleFieldKnow], [WedgeMarkYellow]
   znaczenie tagów: [BattleFieldKnow] = 전장 파악 / Field Analysis; [WedgeMarkYellow] = 쐐기 - 돈키호테 / Wedge - Don Quixote
   EN: Turn Start: Gain 1 [BattleFieldKnow]\n\nIf any of the following conditions are met, inflict 1 [WedgeMarkYellow] on the main target (once per turn)\n- On final Coin Hit using an Attack Skill against the main target\n- Upon using this unit's Evade Skill to successfully evade all of the attacker's Coins
   PL:
473. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 턴 시작 시 [BattleFieldKnow] 얻음\n조건 만족 시, 메인 타겟에게 [WedgeMarkYellow] 부여
   źródło: Passives.json :: dataList[id=1031603].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [BattleFieldKnow], [WedgeMarkYellow]
   znaczenie tagów: [BattleFieldKnow] = 전장 파악 / Field Analysis; [WedgeMarkYellow] = 쐐기 - 돈키호테 / Wedge - Don Quixote
   EN: Turn Start: Gain [BattleFieldKnow]\nWhen conditions are met, inflict [WedgeMarkYellow] on the main target
   PL:
474. [Pasywka bojowa (od ulepszenia 1) — nazwa] 새벽에 등을 맞대고
   źródło: Passives.json :: dataList[id=1031604].name
   limit: do 50 znaków
   EN: Back-to-back in Dawnbreak's Light
   PL: Plecami do siebie w blasku świtu
475. [Pasywka bojowa (od ulepszenia 1) — opis] 아군 <noparse>새벽 사무소</noparse> 해결사 파우스트 인격이 ‘정오의 해체’ 스킬 사용 시, 해당 스킬의 1코인이 아래 효과 얻음 (턴당 1회)\n- [ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테\n· [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가\n· [OnSucceedAttack] [Vibration] 2 부여\n· [OnSucceedAttack] [WedgeMarkYellow] 1 부여\n· [OnSucceedAttack] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedgeDawn] 1 증가
   źródło: Passives.json :: dataList[id=1031604].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [ComboSkill], [OnSucceedAttack], [Combustion], [Vibration], [WedgeMarkYellow], [ComboWedgeDawn]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo; [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WedgeMarkYellow] = 쐐기 - 돈키호테 / Wedge - Don Quixote; [ComboWedgeDawn] = 새벽의 유대 / Dawn's Camaraderie
   EN: When the allied <noparse>Dawn Office</noparse> Fixer Faust Identity uses the "Dismemberment at High Noon" Skill, the Skill's Coin 1 gains the following effects (once per turn):\n- [ComboSkill]: <noparse>Wedge Office</noparse> Fixer Don Quixote\n  · [OnSucceedAttack] Inflict 2 [Combustion] and +2 [Combustion] Count\n  · [OnSucceedAttack] Inflict 2 [Vibration]\n  · [OnSucceedAttack] Inflict 1 [WedgeMarkYellow]\n  · [OnSucceedAttack] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 1 [ComboWedgeDawn]
   PL:
476. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 협공 시 ‘정오의 해체’ 1코인 적중 시 [Combustion], [Vibration], [WedgeMarkYellow] 부여, [Combustion] 횟수 증가, 오티스의 [ComboWedgeDawn] 증가
   źródło: Passives.json :: dataList[id=1031604].summary
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [Combustion], [Vibration], [WedgeMarkYellow], [ComboWedgeDawn]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WedgeMarkYellow] = 쐐기 - 돈키호테 / Wedge - Don Quixote; [ComboWedgeDawn] = 새벽의 유대 / Dawn's Camaraderie
   EN: On Combo Attack, On Hit using the "Dismemberment at High Noon" Skill's Coin 1, inflict [Combustion], [Vibration], [WedgeMarkYellow], and [Combustion] Count; Outis gains [ComboWedgeDawn]
   PL:
477. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Sloth, posiadane 2× Pride) — nazwa] 도시의 사냥꾼
   źródło: Passives.json :: dataList[id=1031601].name
   limit: do 40 znaków
   EN: Hunters of the City
   PL: Łowcy Miasta
478. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Sloth, posiadane 2× Pride) — opis] 전투 종료 시 자신의 [Breath] 위력이 10 이상이면, 다음 턴에 [Agility] 1 얻음\n\n자신의 [Breath] 위력이 20을 초과했으면, 기본 스킬로 가하는 크리티컬 피해량 +(초과한 수치)% (최대 15%)
   źródło: Passives.json :: dataList[id=1031601].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Agility]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste
   EN: Combat End: At 10+ [Breath] Potency, gain 1 [Agility] next turn\n\nAt more than 20 [Breath] Potency, Base Skills deal +(excess Potency)% damage on Critical Hit (max 15%)
   PL:
479. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Sloth, posiadane 2× Pride) — podsumowanie] [Breath] 위력이 일정 수치 이상이면 다음 턴에 [Agility] 얻음\n[Breath] 위력이 일정 수치를 초과하면 기본 스킬로 가하는 크리티컬 피해량 증가[TabExplain]
   źródło: Passives.json :: dataList[id=1031601].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Agility], [TabExplain]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste
   EN: At sufficient [Breath] Potency, gain [Agility] next turn\nAt excess [Breath] Potency, Base Skills deal more damage on Critical Hit
   PL:
480. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Sloth, posiadane 2× Pride) — tekst klimatyczny] 도시의 밤거리는 언제나 비열하고 야만적인 것들로 우글거린다.\n인생 역전을 노리는 쥐들부터 복수를 꿈꾸는 뒷골목 주민, 이권을 다투는 조직들과 손가락 그리고 청소부까지.\n그렇기에 밤에 이루어지는 의뢰는 대개 보수가 높음에도 인기가 없다.\n하지만 그런 심야의 의뢰를 기회로 여기는 자들도 있다.\n뛰어난 상황 판단 능력과 우환을 남기지 않는 신속하고 빈틈없는 마무리.\n그 두 가지를 무기로 쐐기 사무소는 매번 살아남아 높은 보수를 챙겨 왔다.
   źródło: Passives.json :: dataList[id=1031601].flavor
   limit: do 1020 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The streets of the City are never short of vile and savage company after dark. Rats desperate to turn their lives around, denizens of the Backstreets harboring dreams of revenge, Syndicates and Fingers embroiled in struggles over their interests... and, of course, the Sweepers.\n\nFor all the fortunes to be made from working after sundown, few Fixers are eager to accept such contracts. There are, however, those who find their greatest opportunities precisely where others dare not tread.\n\nThe discernment to read any situation with remarkable precision. The swiftness and thoroughness to bring a job to its conclusion without inviting further trouble. With these two qualities as its greatest assets, Wedge Office has weathered every contract and walked away with the handsome compensation that follows.
   PL:
481. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Sloth, posiadane 2× Pride) — nazwa] 도시의 사냥꾼
   źródło: Passives.json :: dataList[id=1031611].name
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Sloth, posiadane 2× Pride) — opis] 전투 종료 시 자신의 [Breath] 위력이 10 이상이면, 다음 턴에 [Agility] 1 얻음\n\n자신의 [Breath] 위력이 20을 초과했으면, 기본 스킬로 가하는 크리티컬 피해량 +(초과한 수치)% (최대 25%)
   źródło: Passives.json :: dataList[id=1031611].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Agility]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste
   EN: Combat End: At 10+ [Breath] Potency, gain 1 [Agility] next turn\n\nAt more than 20 [Breath] Potency, Base Skills deal +(excess Potency)% damage on Critical Hit (max 25%)
   PL:
483. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Sloth, posiadane 2× Pride) — podsumowanie] [Breath] 위력이 일정 수치 이상이면 다음 턴에 [Agility] 얻음\n[Breath] 위력이 일정 수치를 초과하면 기본 스킬로 가하는 크리티컬 피해량 증가[TabExplain]
   źródło: Passives.json :: dataList[id=1031611].summary
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Sloth, posiadane 2× Pride) — tekst klimatyczny] 도시의 밤거리는 언제나 비열하고 야만적인 것들로 우글거린다.\n인생 역전을 노리는 쥐들부터 복수를 꿈꾸는 뒷골목 주민, 이권을 다투는 조직들과 손가락 그리고 청소부까지.\n그렇기에 밤에 이루어지는 의뢰는 대개 보수가 높음에도 인기가 없다.\n하지만 그런 심야의 의뢰를 기회로 여기는 자들도 있다.\n뛰어난 상황 판단 능력과 우환을 남기지 않는 신속하고 빈틈없는 마무리.\n그 두 가지를 무기로 쐐기 사무소는 매번 살아남아 높은 보수를 챙겨 왔다.
   źródło: Passives.json :: dataList[id=1031611].flavor
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
485. [Pasywka wsparcia (od ulepszenia 3, rezonans 2× Sloth) — nazwa] 사전 정찰
   źródło: Passives.json :: dataList[id=1031621].name
   limit: do 40 znaków
   EN: Reconnaissance
   PL: Rekonesans
486. [Pasywka wsparcia (od ulepszenia 3, rezonans 2× Sloth) — opis] 속도가 가장 빠른 아군 1명이 합을 진행하는 스킬 사용 시, 합을 하는 대상에게 [Vibration] 위력 3 부여 (턴당 1회, 집중 전투면, 부위로 판정)
   źródło: Passives.json :: dataList[id=1031621].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When 1 ally with the fastest Speed uses a Skill to Clash, inflict 3 [Vibration] Potency on the target of the Clash (once per turn; for Focused Encounters, the Part)
   PL:
487. [Pasywka wsparcia (od ulepszenia 3, rezonans 2× Sloth) — podsumowanie] 속도가 가장 빠른 아군이 합을 진행하는 스킬 사용 시 대상에게 [Vibration] 위력 부여
   źródło: Passives.json :: dataList[id=1031621].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: The fastest ally inflicts [Vibration] Potency against the target it's Clashing against
   PL:
488. [Kwestia głosowa [get_10316_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=get_10316_1].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [Kwestia głosowa [get_10316_1] (Identity Acquisition)] 본인의 창이 마지막 숨통을 꿰었으니 당연히 그 마지막 녀석은 본인의 공 아니겠는가? 싱클레어 군은 두명이고. <color=#8b9c15>뭔 헛소리예요? 둘이서 같이 찔렀는데! 2.5명씩이죠. 양심이 있나요?</color>
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=get_10316_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, \n
   EN: <size=80%>'Twas my spear that skewered the foe's throat last! Surely that kill is mine to claim? That leaves thee with two, young Sinclair. Fair's fair.\n<color=#8b9c15>What kind of logic is that? We <i>both</i> ran that one through—so that's two and a half each. Seriously, how do you say that with a straight face?</color></size>
   PL:
490. [Kwestia głosowa [lobby_morning_10316_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=lobby_morning_10316_1].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [Kwestia głosowa [lobby_morning_10316_1] (Morning Greeting)] 싱클레어 군!! 찬장에…! 시리얼 좀 내려주시게…! 아니, 대체 왜 저리 높이 올려둔겐가…! <color=#8b9c15>…원래는 거기까지 팔이 닿았으니까요. 지금은 안 닿고.</color> 그, 그건… <color=#8b9c15>당신이 보험 약관만 제대로 체크했어도 이 꼬라지로 살 필요가 없었을 텐데요…</color>
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=lobby_morning_10316_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, \n
   EN: Young Sinclair!! Come thee to the cupboard...! Prithee, fetch down the cereal...! Who saw fit to place it at such a lofty height?!\n<color=#8b9c15>... I did. When I used to be able to reach it. Now I can't.</color>\nW-well, that's...\n<color=#8b9c15>You know, if you'd actually bothered to read the fine print on the insurance, I wouldn't have been stuck like this...</color>
   PL:
492. [Kwestia głosowa [lobby_noon_10316_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=lobby_noon_10316_1].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
493. [Kwestia głosowa [lobby_noon_10316_1] (Afternoon Greeting)] <color=#8b9c15>탕수육.</color> 육개장! <color=#8b9c15>장봉뵈르.</color> 르… 블로숑을 얹은 감자 그롸탕! <color=#8b9c15>하… 탕, 탕… 바오?</color> 오… 오므롸이스는 어떤가! <color=#8b9c15>…훗, 스뫼레브뢰.</color> 으에엥?! 뢰는 또 뭔가, 뢰는!!! <color=#8b9c15>샌드위치예요. 자, 그럼 오늘 점심은 사시는 거죠?</color> 우… 알았네. 오므롸이스… 포장해오리다.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=lobby_noon_10316_1].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>
   EN: <color=#8b9c15>"Tangsu<i>yuk</i>".</color> "Yukgae<i>jang</i>"! <color=#8b9c15>"Jambon-beur<i>re</i>".</color> Re... "Reblochon on potato gra<i>tin</i>"! <color=#8b9c15>Ugh... Tang... "Tangba<i>o</i>"...?</color> O... "Omuri<i>ce</i>"! What sayest thou to that? <color=#8b9c15>Heh. "Smørre<i>brød</i>".</color> Ehhhh?! "Ble"? "Bro"? What manner of food is that?! <color=#8b9c15>It's an open-faced sandwich. All right, then. Guess you're buying lunch today.</color> *groan* Very well. I shall fetch some omurice... to go.
   PL:
494. [Kwestia głosowa [lobby_night_10316_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=lobby_night_10316_1].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [Kwestia głosowa [lobby_night_10316_1] (Evening Greeting)] 으으윽…! 헉, 헉… 하, 저녁만 되면 이 모양이군… 그 자식들에게 싱클레어 군의 사지가 찢어지는 장면이 자꾸만 꿈으로… <color=#8b9c15>…? 불렀나요?</color> 아, 아니~! 아무것도 아닐세!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=lobby_night_10316_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, \n
   EN: Nnngh...! *huff* *huff* Every evening... 'tis the same nightmare—those wretches tearing young Sinclair limb from limb, again and again...\n<color=#8b9c15>...? Did you call me?</color>\nAh, n-nay! 'Tis nothing, nothing at all!
   PL:
496. [Kwestia głosowa [smalltalk_10316_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=smalltalk_10316_1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
497. [Kwestia głosowa [smalltalk_10316_1] (Chatter #1)] <color=#8b9c15>…돈키호테 씨, 이번에 보험갱신 하는 거 까먹지 않았죠? </color>으응?! 무, 물론일세…!<color=#8b9c15> …특약 부분 다시 체크하시고요. 이번에도 복제 몸에 생장주사 꽂는 거 누락되면… 진짜… 하…</color> 보, 본인이 잘못했네… 항상 말하고 있지 않은가…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=smalltalk_10316_1].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, \n
   EN: <color=#8b9c15>... Don Quixote, please tell me you haven't forgotten the upcoming insurance renewal.</color>\nHm?! N-nay, of course not...!\n<color=#8b9c15>... And go over the add-ons. I swear, if you forget to get the clone body's growth shots covered again, I'm gonna... *sigh*</color>\n'Twas my fault, forsooth... Have I not admitted my guilt often enough...?
   PL:
498. [Kwestia głosowa [smalltalk_10316_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=smalltalk_10316_2].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
499. [Kwestia głosowa [smalltalk_10316_2] (Chatter #2)] <color=#8b9c15>아… 좀 짜증나는데요. 누가 당신 보고 잘못 생각하고 있다고 말했나요?</color> 놔두게, 싱클레어 군… 극복해가는 중이잖는가. <color=#8b9c15>아니, 적당히 해야죠. 그냥 우리 사무소는 당신같은 사람하고 안 맞으니까 이번 일만 한다는 건데, 혼자 열받아선… 당신… 아니, 야. 표정 안 펴?</color>
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=smalltalk_10316_2].dlg
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, \n
   EN: <color=#8b9c15>Ugh... You know, you're getting <i>insufferable</i>. Nobody said you were wrong or anything.</color>\nVerily, we ought to give him some space, young Sinclair... He hath yet to recover...\n<color=#8b9c15>No, enough is enough. All we said was we'll work together on this one job 'cause Fixers who think like you aren't a good fit for our Office, simple as that. And you had to be a miserable ass about it out of the blue! Could you please... never mind. Look, you little—stop frowning already, would you?</color>
   PL:
500. [Kwestia głosowa [smalltalk_10316_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=smalltalk_10316_3].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
501. [Kwestia głosowa [smalltalk_10316_3] (Chatter #3)] 쐐기라는 건 말일세, 무언가를 베고 부수는 것과는 거리가 먼 물건일세. 이 예리한 창으로! 최소한의 공격을 통해 한 점을 꿰뚫어내는 것이 '쐐기'에 걸맞는 일인 것이지.\n하여! 우리 사무소에 의뢰하는 사람들은 강력한 무력을 바라고 찾지 않는다네. 높은 상황 판단 능력을 통한… 빠르고 확실한 의뢰 해결. 후후. 그것이 바로 우리 사무소일세.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=smalltalk_10316_3].dlg
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A wedge, thou seest, is a weapon most divorced from cleaving and crushing. Behold the pinpoint-keen tip of this spear mine: dost thou see?! 'Tis a weapon of unparalleled efficiency! A strike most singular and focus most fine requireth little strength to execute. Such is the work befitting a "Wedge!"\nConsequently! Those who seek our Office with a quest in their bosom expect no brute strength, nay; 'tis swiftness and precision... founded upon the bedrock of shrewd and precise situational assessment! Heh heh, <i>that</i> is what our Office is!
   PL:
502. [Kwestia głosowa [smalltalk_10316_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=smalltalk_10316_4].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
503. [Kwestia głosowa [smalltalk_10316_4] (Post-Uptie Chat 1)] <color=#8b9c15>예의를 차릴 만한 상황은 못 되어서 말이죠. 바로 꿰뚫어 드릴게요.</color> 목숨이 걸린 상황에서까지 예의 바르게 굴기는 해결사로서 애로사항이 있어서 말일세! 이해해주시게!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=smalltalk_10316_4].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, \n
   EN: <color=#8b9c15>Not exactly the kind of situation where we can afford to be polite. I'll get to skewering you right away.</color>\nAs a Fixer, I can scarce afford proper etiquette when lives stand at stake! Surely thou canst understand!
   PL:
504. [Kwestia głosowa [smalltalk_10316_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=smalltalk_10316_5].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
505. [Kwestia głosowa [smalltalk_10316_5] (Post-Uptie Chat 2)] <color=#8b9c15>우리 사무소는 '이타적'이라는 말로 포장하는 놈들을 제일 싫어해서 말이야. 특히 그러고 있는 자신이 제일 이기적인 줄 모르고 있는 놈은… 더 끔찍하지.</color>
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=smalltalk_10316_5].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>
   EN: <color=#8b9c15>Our Office has particularly low tolerance for dickheads who like to dress themselves up as "selfless." Doubly so when the most selfish of them don't seem to realize that himself.</color>
   PL:
506. [Kwestia głosowa [neglect_10316_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=neglect_10316_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
507. [Kwestia głosowa [neglect_10316_1] (Idle)] <color=#8b9c15>…저 녀석, 언제까지 이 사무소에 들러붙어 있을 셈이야?</color> 에헤이, 대표가 이번 일만 함께 한다고 했으니 좀 참으시게.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=neglect_10316_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, \n
   EN: <color=#8b9c15>... How long is that punk going to leech on our Office?</color>\nPrithee, practice patience! Thou recallest Lady Outis's reassurance, dost thou not? He shall depart anon following this contract's completion.
   PL:
508. [Kwestia głosowa [gacksung_10316_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=gacksung_10316_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
509. [Kwestia głosowa [gacksung_10316_1] (Uptying)] <color=#8b9c15>너무 그렇게 째려보진 마세요. 그냥 확인 삼아 찔러본 거니까요.</color> 후후. 그대는 상냥하다고 들었으니, 분명 우리를 이해해주겠지?
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=gacksung_10316_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, \n
   EN: <color=#8b9c15>Hey, don't glare at us now. We just poked you to make sure.</color>\nHeh heh, I had heard that thou wert supposed to be "nice"—I expect naught else but the maximum generosity from thee!
   PL:
510. [Kwestia głosowa [formation_10316_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=formation_10316_1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Kwestia głosowa [formation_10316_1] (Deployment)] 방해되진 않게 해주게, 싱클레어 군!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=formation_10316_1].dlg
   limit: do 120 znaków
   EN: Prithee, young Sinclair! Stay clear of position mine!
   PL:
512. [Kwestia głosowa [battleentry_10316_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battleentry_10316_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
513. [Kwestia głosowa [battleentry_10316_1] (Stage Entry)] 길을 열겠네!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battleentry_10316_1].dlg
   limit: do 120 znaków
   EN: I shall clear the way forth!
   PL:
514. [Kwestia głosowa [battle_select_10316_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_select_10316_1].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
515. [Kwestia głosowa [battle_select_10316_1] (Viewed in Battle)] 집중이 안 되니, 급한 건 싱클레어 군에게 말씀하시게!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_select_10316_1].dlg
   limit: do 140 znaków
   EN: I must invest my focus entirely upon this battlefield before us! If it's urgent, take it to young Sinclair!
   PL:
516. [Kwestia głosowa [battle_endcommand_10316_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_endcommand_10316_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
517. [Kwestia głosowa [battle_endcommand_10316_1] (Commencing Attack)] 꿰뚫는다!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_endcommand_10316_1].dlg
   limit: do 120 znaków
   EN: Skewer!
   PL:
518. [Kwestia głosowa [battle_enemy_break_10316_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_enemy_break_10316_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
519. [Kwestia głosowa [battle_enemy_break_10316_1] (Enemy Stagger)] 뻔한 움직임이군!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_enemy_break_10316_1].dlg
   limit: do 120 znaków
   EN: Thou'rt like a book opened!
   PL:
520. [Kwestia głosowa [battle_break_10316_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_break_10316_1].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
521. [Kwestia głosowa [battle_break_10316_1] (Staggered)] 크으… 지치는군.
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_break_10316_1].dlg
   limit: do 120 znaków
   EN: Guh... 'Tis wearing me down.
   PL:
522. [Kwestia głosowa [battle_kill_10316_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_kill_10316_1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
523. [Kwestia głosowa [battle_kill_10316_1] (Enemy Killed)] 후! 어렵진 않군!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_kill_10316_1].dlg
   limit: do 120 znaków
   EN: Hoh! 'Twas quite easily read!
   PL:
524. [Kwestia głosowa [battle_dead_10316_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_dead_10316_1].desc
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
525. [Kwestia głosowa [battle_dead_10316_1] (Death)] 이런… 실수를…
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_dead_10316_1].dlg
   limit: do 120 znaków
   EN: Such... a grave mistake...
   PL:
526. [Kwestia głosowa [choice_success_p_10316_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=choice_success_p_10316_2].desc
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
527. [Kwestia głosowa [choice_success_p_10316_2] (Check Passed)] 아앗! 중간까진 내가 도왔는데 혼자 해결한 것처럼-!!
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=choice_success_p_10316_2].dlg
   limit: do 180 znaków
   EN: Hoyday! Perchance thou hast forgotten someone to credit for thine success? I daresay the first half was made possible only thanks to my—!!
   PL:
528. [Kwestia głosowa [choice_fail_n_10316_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=choice_fail_n_10316_1].desc
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
529. [Kwestia głosowa [choice_fail_n_10316_1] (Check Failed)] 그러니까 그게 아니라고 말했-
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=choice_fail_n_10316_1].dlg
   limit: do 120 znaków
   EN: Have I not warned thee, that thine approach was misguid—
   PL:
530. [Kwestia głosowa [battle_clear_10316_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_clear_10316_1].desc
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
531. [Kwestia głosowa [battle_clear_10316_1] (Victory Cry)] 후우… 이제 하나 끝냈으니, 좀 쉬는 건 어떤가? 싱클레어 군. <color=#8b9c15>아직 골치 아픈 게 좀 남긴 했는데… 뭐, 이정도면 괜찮겠죠.</color>
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_clear_10316_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, \n
   EN: Phew... That be one quest behind us! What sayest thou, young Sinclair, to a moment's respite?\n<color=#8b9c15>We still have some headaches to deal with, but... Eh, it's whatever at this point, right?</color>
   PL:
532. [Kwestia głosowa [battle_clear_ex_10316_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_clear_ex_10316_1].desc
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
533. [Kwestia głosowa [battle_clear_ex_10316_1] (Extra Conditions Fulfilled)] <color=#8b9c15>번거로운 놈들이었지만…</color> 맡은 이상 일은 확실히 처리하는 법이지! <color=#8b9c15>이번 의뢰도…</color> 쐐기다운 해결이었다! <color=#8b9c15>아!!! 자꾸 내 말 끊어먹지 말라고요!</color>
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_clear_ex_10316_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, \n
   EN: <color=#8b9c15>They gave us some trouble, but—</color>\n—verily, once accepted, no contract is beyond us!\n<color=#8b9c15>Yeah, this contract was also—</color>\n—settled in the Wedgiest fashion!\n<color=#8b9c15>ARRRGH!!!!! Holy shit, can you stop cutting me off for one damn second?!</color>
   PL:
534. [Kwestia głosowa [battle_defeat_10316_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_defeat_10316_1].desc
   (powtórzenie elementu 113 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
535. [Kwestia głosowa [battle_defeat_10316_1] (Defeat Wail)] <color=#8b9c15>저 새끼… 결국 내뺄 줄 알았어…</color> 어차피… 알지 않았는가… <color=#8b9c15>쯧, 가만히 있어요…! 괜히 말하다가 피 빠져서 보험도 못 받지 말고…</color>
   źródło: PersonalityVoiceDlg/Voice_DonQuixote_Wedge_10316.json :: dataList[id=battle_defeat_10316_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <color=#8b9c15>, </color>, \n
   EN: <color=#8b9c15>Damn punk... I knew he'd hightail it the moment shit hit the fan...</color>\nAlas... 'twas an expected outcome, was it not...?\n<color=#8b9c15>Tsk, don't talk...! You're gonna lose more blood than insurance's willing to cover...</color>
   PL:

## [?] Early Elephants Sinnerling — Don Quixote — 코끼리반 수감생
- ID Tożsamości: `400027` (plik: `Personalities-x1p1c1.json`)

536. [Karta Tożsamości — tytuł] 코끼리반 수감생
   źródło: Personalities-x1p1c1.json :: dataList[id=400027].title
   limit: do 40 znaków
   EN: Early Elephants Sinnerling
   PL: Grzeszniczek z grupy Słoników
537. [Karta Tożsamości — nazwa] 돈키호테
   źródło: Personalities-x1p1c1.json :: dataList[id=400027].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
538. [Karta Tożsamości — nazwa z tytułem] 돈키호테
   źródło: Personalities-x1p1c1.json :: dataList[id=400027].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
539. [Karta Tożsamości — opis] 돈키호테의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400027].desc
   limit: do 120 znaków
   EN: Don Quixote's ??? Identity
   PL:

## Kwestie testów Anomalii — Don Quixote: AbDlg_DonQuixote
- plik gry: `AbDlg_DonQuixote.json`

540. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 나를 보내게! 정의를 위해 승기를 꽂고 돌아오겠어!
   źródło: AbDlg_DonQuixote.json :: dataList[id=36].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: Let me lead the charge! I shall raise the banner of victory in the name of justice!
   PL: Poślij mnie! Zatknę sztandar zwycięstwa w imię sprawiedliwości i wrócę!
541. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 걱정말게나. 이쯤이야 내가 해낼 수 있네!
   źródło: AbDlg_DonQuixote.json :: dataList[id=37].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: Fear thou not. This is easily within my capabilities!
   PL: Nie lękaj się! Wszak to dla mnie fraszka!
542. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 할 수 있소! 노력 없이는 앞설 수 없는 세상 아니겠는가!
   źródło: AbDlg_DonQuixote.json :: dataList[id=38].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: I can do this! One must be willing to put forth effort in order to take a step forward!
   PL: Zdołam! Wszak bez trudu nikt jeszcze naprzód nie poszedł!
543. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 온 힘을 다해서 노력해보겠네! 이룰 수 없는 걸 해내는 게 영웅 아닌가!
   źródło: AbDlg_DonQuixote.json :: dataList[id=39].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: I shall devote all my heart to it! A hero is she who achieves the impossible!
   PL: Dołożę wszelkich sił! Czyż bohater nie jest tym, kto dokonuje niemożliwego?!
544. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] …무모한 짓임을 알고 있음에도 걸음을 멈추지 않는 것, 그것이 영웅이지!
   źródło: AbDlg_DonQuixote.json :: dataList[id=40].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: …Marching onward despite knowing that danger lies in wait—such is the hero's way!
   PL: …Iść naprzód, choć wie się, że to szaleństwo, oto co czyni bohatera!
545. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 굳이 자만하지 않겠소! 역사엔 틀림없이 기록될테니까!
   źródło: AbDlg_DonQuixote.json :: dataList[id=41].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: I shan’t bask in glory! I know history will remember this deed, after all!
   PL: Nie będę się pysznić! Wszak historia i tak to zapisze!
546. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 역경을 이겨내야 진정한 영웅인 법. 다음에 다시 가보세!
   źródło: AbDlg_DonQuixote.json :: dataList[id=42].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 130 znaków
   EN: A true hero must needs be able to overcome hardship. We shall sally forth once more next time!
   PL: Prawdziwy bohater przezwycięża przeciwności. Następnym razem ruszymy raz jeszcze!
547. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 나를 보내게! 정의를 위해 승기를 꽂고 돌아오겠어!
   źródło: AbDlg_DonQuixote.json :: dataList[id=43].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 걱정말게나. 이쯤이야 내가 해낼 수 있네!
   źródło: AbDlg_DonQuixote.json :: dataList[id=44].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   (powtórzenie elementu 541 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 할 수 있소! 노력 없이는 앞설 수 없는 세상 아니겠는가!
   źródło: AbDlg_DonQuixote.json :: dataList[id=45].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
550. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 온 힘을 다해서 노력해보겠네! 이룰 수 없는 걸 해내는 게 영웅 아닌가!
   źródło: AbDlg_DonQuixote.json :: dataList[id=46].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
551. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] …무모한 짓임을 알고 있음에도 걸음을 멈추지 않는 것, 그것이 영웅이지!
   źródło: AbDlg_DonQuixote.json :: dataList[id=47].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   (powtórzenie elementu 544 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
552. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 굳이 자만하지 않겠소! 역사엔 틀림없이 기록될테니까!
   źródło: AbDlg_DonQuixote.json :: dataList[id=48].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   (powtórzenie elementu 545 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 역경을 이겨내야 진정한 영웅인 법. 다음에 다시 가보세!
   źródło: AbDlg_DonQuixote.json :: dataList[id=49].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
554. [Test Anomalii — 돈키호테 (Don Quixote) — kwestia] 역경을 이겨내야 진정한 영웅인 법. 다음에 다시 가보세!
   źródło: AbDlg_DonQuixote.json :: dataList[id=50].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   (powtórzenie elementu 546 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
