# Grzesznik #01: Yi Sang — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Yi Sang** (이상) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] Heishou Pack - Wu Branch Adept — Yi Sang — 흑수 - 오 필두
- ID Tożsamości: `10114` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 6 · HP bazowe: 66 · szybkość: 3–5 / 3–6 / 4–7 / 4–7
- odporności: Slash ×0,5 (Endured), Penetrate ×2 (Fatal), Hit ×1 (Normal) · słowa kluczowe: Rupture, Tremor

1. [Karta Tożsamości — tytuł] 흑수 - 오 필두
   źródło: Personalities.json :: dataList[id=10114].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heishou Pack -\nWu Branch Adept
   PL: Wataha Heishou -\nPrzodownik Gałęzi Wu
2. [Karta Tożsamości — nazwa] 이상
   źródło: Personalities.json :: dataList[id=10114].name
   limit: do 40 znaków
   EN: Yi Sang
   PL: Yi Sang
3. [Karta Tożsamości — nazwa z tytułem] 이상
   źródło: Personalities.json :: dataList[id=10114].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 이상의 열네번째 인격
   źródło: Personalities.json :: dataList[id=10114].desc
   limit: do 120 znaków
   EN: Yi Sang's 14th Identity
   PL: Czternasta Tożsamość Yi Sanga
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 베어 무너뜨리리
   źródło: Skills_personality-01.json :: dataList[id=1011401].levelList[level=1].name ; dataList[id=1011401].levelList[level=2].name ; dataList[id=1011401].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Cut Down and Trample
   PL: Zetnę i Stratuję
6. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Vibration]의 합이 5 이상이면, 코인 위력 + 1
   źródło: Skills_personality-01.json :: dataList[id=1011401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor
   EN: [WhenUse] If target has 5+ ([Burst] + [Vibration]), Coin Power +1
   PL: [WhenUse] Jeśli suma efektów [Burst] i [Vibration] celu wynosi co najmniej 5: moc monety +1
7. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011401].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1011401].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
8. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
9. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">자신의 속도가 대상보다 높으면, 코인 위력 +1</style>\n[WhenUse] 대상의 [Burst]과 [Vibration]의 합이 5 이상이면, 코인 위력 + 1
   źródło: Skills_personality-01.json :: dataList[id=1011401].levelList[level=2].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Burst], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor
   EN: <style="highlight">If this unit's Speed is faster than the target's, Coin Power +1</style>\n[WhenUse] If target has 5+ ([Burst] + [Vibration]), Coin Power +1
   PL: <style="highlight">Jeśli własna szybkość jest wyższa niż szybkość celu: moc monety +1</style>\n[WhenUse] Jeśli suma efektów [Burst] i [Vibration] celu wynosi co najmniej 5: moc monety +1
10. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Burst] 횟수 1 증가</style>
   źródło: Skills_personality-01.json :: dataList[id=1011401].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Burst] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Burst] (licznik +1)</style>
11. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011401].levelList[level=2].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1<style="highlight"></style>
12. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 자신의 속도가 대상보다 높으면, 코인 위력 +1\n[WhenUse] 대상의 [Burst]과 [Vibration]의 합이 5 이상이면, 코인 위력 + 1\n<style="highlight">[WinDuel] 다음 턴에 [Binding] 1 부여 (턴 당 2회)</style>
   źródło: Skills_personality-01.json :: dataList[id=1011401].levelList[level=4].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Burst], [Vibration], [WinDuel], [Binding]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]; [Binding] = 속박 / Bind
   EN: If this unit's Speed is faster than the target's, Coin Power +1\n[WhenUse] If target has 5+ ([Burst] + [Vibration]), Coin Power +1\n<style="highlight">[WinDuel] Inflict 1 [Binding] next turn (2 times per turn)</style>
   PL: Jeśli własna szybkość jest wyższa niż szybkość celu: moc monety +1\n[WhenUse] Jeśli suma efektów [Burst] i [Vibration] celu wynosi co najmniej 5: moc monety +1\n<style="highlight">[WinDuel] Nakłada na następną turę: [Binding] 1 (2 razy na turę)</style>
13. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011401].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
14. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)<style="highlight"></style>
15. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">2</style> 부여
   źródło: Skills_personality-01.json :: dataList[id=1011401].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">2</style>
16. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 월도격 [月刀擊]
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=1].name ; dataList[id=1011402].levelList[level=2].name ; dataList[id=1011402].levelList[level=4].name
   kontekst: grzech: Envy · typ: Slash · moc bazowa: 4 · monety: 2 (+5)
   limit: do 40 znaków
   EN: Crescent Blade Strike [月刀擊]
   PL: Cios Półksiężycowym Ostrzem
17. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Vibration]의 합 5당, 코인 위력 + 1 (최대 2)\n[WhenUse] 다음 턴에 [Agility]을 1 얻음 (턴 당 1회)
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Vibration], [Agility]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [Agility] = 신속 / Haste
   EN: [WhenUse] Coin Power +1 for every 5 ([Burst] + [Vibration]) on target (max 2)\n[WhenUse] Gain 1 [Agility] next turn (once per turn)
   PL: [WhenUse] Moc monety +1 za każde 5 sumy efektów [Burst] i [Vibration] celu (maks. 2)\n[WhenUse] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)
18. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1011402].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1011402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
19. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
20. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1011402].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1011402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1.
21. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">자신의 속도가 대상보다 높으면, 코인 위력 +1</style>\n[WhenUse] 대상의 [Burst]과 [Vibration]의 합 5당, 코인 위력 + 1 (최대 2)\n[WhenUse] 다음 턴에 [Agility]을 <style="highlight">2</style> 얻음 (턴 당 1회)
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=2].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Burst], [Vibration], [Agility]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [Agility] = 신속 / Haste
   EN: <style="highlight">If this unit's Speed is faster than the target's, Coin Power +1</style>\n[WhenUse] Coin Power +1 for every 5 ([Burst] + [Vibration]) on target (max 2)\n[WhenUse] Gain <style="highlight">2</style> [Agility] next turn (once per turn)
   PL: <style="highlight">Jeśli własna szybkość jest wyższa niż szybkość celu: moc monety +1</style>\n[WhenUse] Moc monety +1 za każde 5 sumy efektów [Burst] i [Vibration] celu (maks. 2)\n[WhenUse] Zyskuje na następną turę: [Agility] <style="highlight">2</style> (1 raz na turę)
22. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] <style="highlight">3</style> 부여
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=2].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">3</style>
23. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 대상에게 주살이 없으면, [ConcussionYisang] 1 부여</style>
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=2].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ConcussionYisang]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ConcussionYisang] = 뇌진탕 / Concussion
   EN: <style="highlight">[OnSucceedAttack] If target does not have Deathrite, inflict 1 [ConcussionYisang]</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli cel nie ma Wyroku, nakłada: [ConcussionYisang] 1</style>
24. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 자신의 속도가 대상보다 높으면,\n- 코인 위력 +1\n<style="highlight">- 대상보다 2 이상 높으면, (자신의 [BreakthroughHorse] x 20)%만큼 피해량이 증가 (최대 100%)</style>\n\n[WhenUse] 대상의 [Burst]과 [Vibration]의 합 5당, 코인 위력 + 1 (최대 2)\n[WhenUse] 다음 턴에 [Agility]을 2 얻음 (턴 당 1회)
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=4].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BreakthroughHorse], [WhenUse], [Burst], [Vibration], [Agility]
   znaczenie tagów: [BreakthroughHorse] = 적진 주파 / Linebreaker; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [Agility] = 신속 / Haste
   EN: If this unit's Speed is faster than the target's:\n- Coin Power +1\n<style="highlight">- If this unit's Speed is faster than the target's by 2 or more, deal +([BreakthroughHorse] on self x 20)% damage (max 100%)</style>\n\n[WhenUse] Coin Power +1 for every 5 ([Burst] + [Vibration]) on target (max 2)\n[WhenUse] Gain 2 [Agility] next turn (once per turn)
   PL: Jeśli własna szybkość jest wyższa niż szybkość celu:\n- moc monety +1\n<style="highlight">- jeśli jest wyższa o co najmniej 2, obrażenia rosną o (wartość efektu [BreakthroughHorse] x 20)% (maks. 100%)</style>\n\n[WhenUse] Moc monety +1 za każde 5 sumy efektów [Burst] i [Vibration] celu (maks. 2)\n[WhenUse] Zyskuje na następną turę: [Agility] 2 (1 raz na turę)
25. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3<style="highlight"></style>
26. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상에게 주살이 없으면, [ConcussionYisang] 1 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ConcussionYisang]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ConcussionYisang] = 뇌진탕 / Concussion
   EN: [OnSucceedAttack] If target doesn't have Deathrite, inflict 1 [ConcussionYisang]<style="highlight"></style>
   PL: [OnSucceedAttack] Jeśli cel nie ma Wyroku, nakłada: [ConcussionYisang] 1<style="highlight"></style>
27. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 대상에게 주살이 있으면, [Burst] 3 부여</style>
   źródło: Skills_personality-01.json :: dataList[id=1011402].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: <style="highlight">[OnSucceedAttack] If target has Deathrite, inflict 3 [Burst]</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli cel ma Wyrok, nakłada: [Burst] 3</style>
28. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 선봉주파
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=3].name ; dataList[id=1011403].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Cavalry's Vanguard Charge
   PL: Szarża Awangardy
29. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 자신의 속도가 대상보다 높으면,\n- 최종 위력 +1\n- (자신의 [BreakthroughHorse] x 10)%만큼 피해량이 증가 (최대 40%)\n\n자신의 (보호막 수치 x 2)% 만큼 피해량이 증가 (최대 50%)\n\n[BeforeUse] 자신의 [BreakthroughHorse]가 5면, 전부 소모하여 ‘흑풍마각월참’으로 발동됨\n[WhenUse] [LegStrengthHorseYisang] 3 얻음\n[WhenUse] 대상의 [Burst]과 [Vibration]의 합 5당, 코인 위력 + 1 (최대 2)
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=3].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n, [BreakthroughHorse], [BeforeUse], [WhenUse], [LegStrengthHorseYisang], [Burst], [Vibration]
   znaczenie tagów: [BreakthroughHorse] = 적진 주파 / Linebreaker; [BeforeUse] = [사용전] / [Before Use]; [WhenUse] = [사용시] / [On Use]; [LegStrengthHorseYisang] = 각력【오】 / Strider【Wu】; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor
   EN: If this unit's Speed is faster than the target's:\n- Final Power +1\n- Deal +([BreakthroughHorse] on self x 10)% damage (max 40%)\n\nDeal +(Shield HP on self x 2)% damage (max 50%)\n\n[BeforeUse] At 5 [BreakthroughHorse], consume all of it to activate "Obsidian Stormrider's Crescent Decapitator" instead\n[WhenUse] Gain 3 [LegStrengthHorseYisang]\n[WhenUse] Coin Power +1 for every 5 ([Burst] + [Vibration]) on target (max 2)
   PL: Jeśli własna szybkość jest wyższa niż szybkość celu:\n- moc końcowa +1\n- obrażenia rosną o (wartość efektu [BreakthroughHorse] x 10)% (maks. 40%)\n\nObrażenia rosną o (wartość Tarczy x 2)% (maks. 50%)\n\n[BeforeUse] Jeśli [BreakthroughHorse] na sobie wynosi 5, zużywa całość i aktywuje się jako ‘Półksiężycowe Ścięcie Czarnego Wichru’\n[WhenUse] Zyskuje: [LegStrengthHorseYisang] 3\n[WhenUse] Moc monety +1 za każde 5 sumy efektów [Burst] i [Vibration] celu (maks. 2)
30. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1011403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1011403].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1011403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 1
33. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
34. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1011403].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [LegStrengthHorseYisang]가 2 이상이면, [ConcussionYisang] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [LegStrengthHorseYisang], [ConcussionYisang]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [LegStrengthHorseYisang] = 각력【오】 / Strider【Wu】; [ConcussionYisang] = 뇌진탕 / Concussion
   EN: [OnSucceedAttack] At 2+ [LegStrengthHorseYisang], inflict 1 [ConcussionYisang]
   PL: [OnSucceedAttack] Jeśli [LegStrengthHorseYisang] na sobie wynosi co najmniej 2, nakłada: [ConcussionYisang] 1
36. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 자신의 속도가 대상보다 높으면,\n- 최종 위력 +1\n- (자신의 [BreakthroughHorse] x <style="highlight">20</style>)%만큼 피해량이 증가 (최대 <style="highlight">80</style>%)\n\n자신의 (보호막 수치 x 2)% 만큼 피해량이 증가 (최대 50%)\n\n[BeforeUse] 자신의 [BreakthroughHorse]가 5면, 전부 소모하여 ‘흑풍마각월참’으로 발동됨\n[WhenUse] [LegStrengthHorseYisang] 3 얻음\n[WhenUse] 대상의 [Burst]과 [Vibration]의 합 5당, 코인 위력 + 1 (최대 2)\n<style="highlight">[WhenUse] 자신의 [BreakthroughHorse]가 3 이상이면, 모든 코인이 [SuperCoin]으로 변경됨</style>
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=4].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BreakthroughHorse], [BeforeUse], [WhenUse], [LegStrengthHorseYisang], [Burst], [Vibration], [SuperCoin]
   znaczenie tagów: [BreakthroughHorse] = 적진 주파 / Linebreaker; [BeforeUse] = [사용전] / [Before Use]; [WhenUse] = [사용시] / [On Use]; [LegStrengthHorseYisang] = 각력【오】 / Strider【Wu】; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: If this unit's Speed is faster than the target's:\n- Final Power +1\n- Deal +([BreakthroughHorse] on self x <style="highlight">20</style>)% damage (max <style="highlight">80</style>%)\n\nDeal +(Shield HP on self x 2)% damage (max 50%)\n\n[BeforeUse] At 5 [BreakthroughHorse], consume all of it to activate "Obsidian Stormrider's Crescent Decapitator" instead\n[WhenUse] Gain 3 [LegStrengthHorseYisang]\n[WhenUse] Coin Power +1 for every 5 ([Burst] + [Vibration]) on target (max 2)\n<style="highlight">[WhenUse] At 3+ [BreakthroughHorse], convert all Coins to [SuperCoin]s</style>
   PL: Jeśli własna szybkość jest wyższa niż szybkość celu:\n- moc końcowa +1\n- obrażenia rosną o (wartość efektu [BreakthroughHorse] x <style="highlight">20</style>)% (maks. <style="highlight">80</style>%)\n\nObrażenia rosną o (wartość Tarczy x 2)% (maks. 50%)\n\n[BeforeUse] Jeśli [BreakthroughHorse] na sobie wynosi 5, zużywa całość i aktywuje się jako ‘Półksiężycowe Ścięcie Czarnego Wichru’\n[WhenUse] Zyskuje: [LegStrengthHorseYisang] 3\n[WhenUse] Moc monety +1 za każde 5 sumy efektów [Burst] i [Vibration] celu (maks. 2)\n<style="highlight">[WhenUse] Jeśli [BreakthroughHorse] na sobie wynosi co najmniej 3, wszystkie monety zmieniają się: [SuperCoin]</style>
37. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">- 자신의 [BreakthroughHorse]가 3 이상이면, [Binding] 1 추가 부여</style>
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [BreakthroughHorse], [Binding]
   znaczenie tagów: [BreakthroughHorse] = 적진 주파 / Linebreaker; [Binding] = 속박 / Bind
   EN: <style="highlight">- At 3+ [BreakthroughHorse], inflict 1 additional [Binding]</style>
   PL: <style="highlight">- Jeśli [BreakthroughHorse] na sobie wynosi co najmniej 3, nakłada dodatkowo: [Binding] 1</style>
38. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)<style="highlight"></style>
39. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [LegStrengthHorseYisang]가 2 이상이면, [ConcussionYisang] <style="highlight">2</style> 부여
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [LegStrengthHorseYisang], [ConcussionYisang]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [LegStrengthHorseYisang] = 각력【오】 / Strider【Wu】; [ConcussionYisang] = 뇌진탕 / Concussion
   EN: [OnSucceedAttack] At 2+ [LegStrengthHorseYisang], inflict <style="highlight">2</style> [ConcussionYisang]
   PL: [OnSucceedAttack] Jeśli [LegStrengthHorseYisang] na sobie wynosi co najmniej 2, nakłada: [ConcussionYisang] <style="highlight">2</style>
40. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 흑풍마각월참 [黑風馬脚月斬]
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].name ; dataList[id=1011405].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 5 · monety: 4 (+3)
   limit: do 70 znaków
   EN: Obsidian Stormrider's Crescent Decapitator [黑風馬脚月斬]
   PL: Półksiężycowe Ścięcie Czarnego Wichru
41. [Umiejętność 4 (×0) (ulepszenie 3) — opis] 자신의 속도가 대상보다 높으면, 최종 위력 +1\n[WhenUse] 다음 턴에 자신을 제외한 모든 아군에게 [BattlefieldHorse] 1 부여 (턴 당 1회)\n[WhenUse] [LegStrengthHorseYisang] 3 얻음\n[WhenUse] 대상의 [Burst]과 [Vibration]의 합 5당, 코인 위력 + 1 (최대 2)\n[WinDuel] 자신의 속도가 대상보다 높으면, 피해량 +50%
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BattlefieldHorse], [LegStrengthHorseYisang], [Burst], [Vibration], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BattlefieldHorse] = 호령 / Commanding Cry; [LegStrengthHorseYisang] = 각력【오】 / Strider【Wu】; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]
   EN: If this unit's Speed is faster than the target's, Final Power +1\n[WhenUse] Apply 1 [BattlefieldHorse] on all other allies next turn (once per turn)\n[WhenUse] Gain 3 [LegStrengthHorseYisang]\n[WhenUse] Coin Power +1 for every 5 ([Burst] + [Vibration]) on target (max 2)\n[WinDuel] If this unit's Speed is faster than the target's, deal +50% damage
   PL: Jeśli własna szybkość jest wyższa niż szybkość celu: moc końcowa +1\n[WhenUse] Nakłada na następną turę na wszystkich sojuszników poza sobą: [BattlefieldHorse] 1 (1 raz na turę)\n[WhenUse] Zyskuje: [LegStrengthHorseYisang] 3\n[WhenUse] Moc monety +1 za każde 5 sumy efektów [Burst] i [Vibration] celu (maks. 2)\n[WinDuel] Jeśli własna szybkość jest wyższa niż szybkość celu: obrażenia +50%
42. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1011405].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
43. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 3 부여
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1011405].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 3
44. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1011405].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 4
45. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1011405].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1011405].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=1011405].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
48. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1011405].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [ConcussionYisang] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1011405].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ConcussionYisang]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ConcussionYisang] = 뇌진탕 / Concussion
   EN: [OnSucceedAttack] Inflict 1 [ConcussionYisang]
   PL: [OnSucceedAttack] Nakłada: [ConcussionYisang] 1
50. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1011405].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1011405].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=1011405].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Umiejętność 4 (×0) (ulepszenie 4) — opis] 자신의 속도가 대상보다 높으면, 최종 위력 +1\n[WhenUse] 다음 턴에 자신을 제외한 모든 아군에게 [BattlefieldHorse] 1 부여 (턴 당 1회)\n[WhenUse] [LegStrengthHorseYisang] 3 얻음\n[WhenUse] 대상의 [Burst]과 [Vibration]의 합 5당, 코인 위력 + 1 (최대 2)\n[WinDuel] 자신의 속도가 대상보다 높으면, 피해량 +50%\n<style="highlight">[WinDuel] 메인 타겟에게 [ConcussionYisang] 1 부여</style>
   źródło: Skills_personality-01.json :: dataList[id=1011405].levelList[level=4].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [BattlefieldHorse], [LegStrengthHorseYisang], [Burst], [Vibration], [WinDuel], [ConcussionYisang]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BattlefieldHorse] = 호령 / Commanding Cry; [LegStrengthHorseYisang] = 각력【오】 / Strider【Wu】; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [WinDuel] = [합 승리시] / [Clash Win]; [ConcussionYisang] = 뇌진탕 / Concussion
   EN: If this unit's Speed is faster than the target's, Final Power +1\n[WhenUse] Apply 1 [BattlefieldHorse] on all other allies next turn (once per turn)\n[WhenUse] Gain 3 [LegStrengthHorseYisang]\n[WhenUse] Coin Power +1 for every 5 ([Burst] + [Vibration]) on target (max 2)\n[WinDuel] If this unit's Speed is faster than the target's, deal +50% damage\n<style="highlight">[WinDuel] Inflict 1 [ConcussionYisang] against the main target</style>
   PL: Jeśli własna szybkość jest wyższa niż szybkość celu: moc końcowa +1\n[WhenUse] Nakłada na następną turę na wszystkich sojuszników poza sobą: [BattlefieldHorse] 1 (1 raz na turę)\n[WhenUse] Zyskuje: [LegStrengthHorseYisang] 3\n[WhenUse] Moc monety +1 za każde 5 sumy efektów [Burst] i [Vibration] celu (maks. 2)\n[WinDuel] Jeśli własna szybkość jest wyższa niż szybkość celu: obrażenia +50%\n<style="highlight">[WinDuel] Nakłada na główny cel: [ConcussionYisang] 1</style>
54. [Obrona (ulepszenia 1,4) — nazwa] 돌진 전, 가다듬겠소.
   źródło: Skills_personality-01.json :: dataList[id=1011404].levelList[level=1].name ; dataList[id=1011404].levelList[level=4].name
   kontekst: grzech: Glut. · typ: obrona: blok · moc bazowa: 3 · monety: 1 (+10)
   limit: do 50 znaków
   EN: Preparation Afore the Charge.
   PL: Nim ruszę do szarży, zbiorę się w sobie.
55. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] 다음 턴에 [LegStrengthHorseYisang] 3 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011404].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [LegStrengthHorseYisang]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [LegStrengthHorseYisang] = 각력【오】 / Strider【Wu】
   EN: [CanDuelGuard] \n[StartBattle] Gain 3 [LegStrengthHorseYisang] next turn
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje na następną turę: [LegStrengthHorseYisang] 3
56. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-01.json :: dataList[id=1011404].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1011404].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n[StartBattle] 다음 턴에 [LegStrengthHorseYisang] 3 얻음\n<style="highlight">[EndBattle] 자신에게 부여된 해제 가능한 부정적인 효과 중 무작위 1개 제거 (턴 당 1회)</style>
   źródło: Skills_personality-01.json :: dataList[id=1011404].levelList[level=4].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [StartBattle], [LegStrengthHorseYisang], [EndBattle]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [LegStrengthHorseYisang] = 각력【오】 / Strider【Wu】; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [CanDuelGuard]\n[StartBattle] Gain 3 [LegStrengthHorseYisang] next turn\n<style="highlight">[EndBattle] Remove 1 random removable negative effect applied to self (once per turn)</style>
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje na następną turę: [LegStrengthHorseYisang] 3\n<style="highlight">[EndBattle] Usuwa 1 losowy, możliwy do usunięcia negatywny efekt nałożony na siebie (1 raz na turę)</style>
58. [Pasywka bojowa (od ulepszenia 1) — nazwa] 구마지심 [狗馬之心]
   źródło: Passives.json :: dataList[id=1011402].name
   limit: do 50 znaków
   EN: The Steed's Houndlike Loyalty [狗馬之心]
   PL: Psia Wierność Rumaka
59. [Pasywka bojowa (od ulepszenia 1) — opis] 홍원 군주 홍루와 [HeishouCombo] 발동 시, 홍원 군주 홍루가 [HeishouComboCountHonglu]으로 아래 효과 얻음\n- 기본 스킬의 마지막 코인 적중 시, [VibrationExplosion] 1회 (턴 당 1회)\n\n전투 인원에 가주 후보 이스마엘이 있다면, 아래 효과 적용\n- 가주 후보 이스마엘이 스킬 효과로 [Burst] 또는 [Burst] 횟수 부여 시 [Breath] 위력 3 얻음 (턴 당 2회, E.G.O 스킬에는 적용되지 않음)\n- 턴 시작 시 가주 후보 이스마엘에게 [Enhancement] 1 부여. 이스마엘의 [Breath] 위력이 10 이상이면, [Enhancement] 1 추가 부여\n- ‘흑풍마각월참’ 사용 후 가주 후보 이스마엘이 적춘 스킬로 원호 공격함 (턴 당 1회)
   źródło: Passives.json :: dataList[id=1011402].desc
   limit: do 1000 znaków
   tokeny: zachowaj dokładnie: \n, [HeishouCombo], [HeishouComboCountHonglu], [VibrationExplosion], [Burst], [Breath], [Enhancement], [TabExplain]
   znaczenie tagów: [HeishouCombo] = 존명 / Exalted Command; [HeishouComboCountHonglu] = 흑수환염[黑獣丸染] / Heishou Bolus Contamination [黑獣丸染]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: When activating [HeishouCombo], The Lord of Hongyuan Hong Lu gains the following effect as the [HeishouComboCountHonglu] effect:\n- On Hit using a Base Skill's Final Coin, trigger [VibrationExplosion] once (once per turn)\n\nIf Family Hierarch Candidate Ishmael is on the field, activate the following:\n- When Family Hierarch Candidate Ishmael inflicts [Burst] or [Burst] Count using its Skill effects, that unit gains 3 [Breath] Potency (2 times per turn; excluding E.G.O Skills)\n- Turn Start: Apply 1 [Enhancement] on Family Hierarch Candidate Ishmael. If Ishmael has 10+ [Breath] Potency, apply 1 more [Enhancement]\n- After this unit uses the Skill "Obsidian Stormrider's Crescent Decapitator", Family Hierarch Candidate Ishmael uses "Crimson Spring" as Assist Attack[TabExplain] (once per turn)
   PL: Gdy [HeishouCombo] aktywuje się z Władcą Hongyuan Hong Lu, ten zyskuje poniższy efekt jako [HeishouComboCountHonglu]\n- Przy trafieniu ostatnią monetą umiejętności podstawowej wywołuje: [VibrationExplosion] (1 raz) (1 raz na turę)\n\nJeśli w składzie walczy Ishmael (Kandydat na głowę rodu), działają poniższe efekty\n- Gdy ta Ishmael efektem umiejętności nakłada [Burst] lub licznik Rozerwania, zyskuje moc [Breath] 3 (2 razy na turę, nie dotyczy umiejętności E.G.O)\n- Na początku tury nakłada na tę Ishmael: [Enhancement] 1. Jeśli moc [Breath] Ishmael wynosi co najmniej 10, nakłada dodatkowo: [Enhancement] 1\n- Po użyciu ‘Półksiężycowe Ścięcie Czarnego Wichru’ ta Ishmael wykonuje Atak Wspierający umiejętnością ‘Szkarłatna Wiosna’ (1 raz na turę)
60. [Pasywka bojowa (od ulepszenia 1) — nazwa] 필두선봉
   źródło: Passives.json :: dataList[id=1011403].name
   limit: do 40 znaków
   EN: Adept Vanguard
   PL: Przodownik w Awangardzie
61. [Pasywka bojowa (od ulepszenia 1) — opis] [BattlefieldHorse] 부여 시 이번 턴과 다음 턴에 [AttackUp] 3 얻음\n(해당 패시브로 이미 [AttackUp]를 얻었으면, 다음 턴에만 얻음)
   źródło: Passives.json :: dataList[id=1011403].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [BattlefieldHorse], [AttackUp]
   znaczenie tagów: [BattlefieldHorse] = 호령 / Commanding Cry; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: When applying [BattlefieldHorse], gain 3 [AttackUp] this turn and next turn\n(If this unit has already gained [AttackUp] from this passive, gain it only for the next turn)
   PL: Przy nakładaniu efektu [BattlefieldHorse] zyskuje w tej i następnej turze: [AttackUp] 3\n(jeśli ta pasywka dała już [AttackUp], zyskuje tylko na następną turę)
62. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Glut.) — nazwa] 흑풍마각 [黑風馬脚]
   źródło: Passives.json :: dataList[id=1011401].name
   limit: do 40 znaków
   EN: Obsidian Stormrider [黑風馬脚]
   PL: Jeździec Czarnego Wichru
63. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Glut.) — opis] 아래의 조건 만족 시 [BreakthroughHorse] 1 얻음\n- 공격 시작 시 대상보다 속도가 2 이상 높을 때\n- 자신의 스킬로 [VibrationExplosion] 효과 2회 발동시 (E.G.O 스킬 포함)\n- [LegStrengthHorseYisang]를 보유 중인 상태로 합 승리 시\n※ [BreakthroughHorse]는 턴 당 최대 3까지 얻을 수 있으며, ‘흑풍마각월참’ 스킬로는 얻을 수 없음
   źródło: Passives.json :: dataList[id=1011401].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n, [BreakthroughHorse], [VibrationExplosion], [LegStrengthHorseYisang]
   znaczenie tagów: [BreakthroughHorse] = 적진 주파 / Linebreaker; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [LegStrengthHorseYisang] = 각력【오】 / Strider【Wu】
   EN: Gain 1 [BreakthroughHorse] when meeting one of the following conditions:\n- Attack Start: When this unit's Speed is faster than the target's by 2 or more\n- When this unit triggers [VibrationExplosion] twice using its Skills (including E.G.O Skills)\n- When this unit wins a Clash while having [LegStrengthHorseYisang]\n※ Only 3 [BreakthroughHorse] can be gained per turn; cannot gain [BreakthroughHorse] using the Skill "Obsidian Stormrider's Crescent Decapitator"
   PL: Po spełnieniu poniższych warunków zyskuje: [BreakthroughHorse] 1\n- Na początku ataku szybkość wyższa od celu o co najmniej 2\n- Gdy [VibrationExplosion] z własnych umiejętności (w tym E.G.O) aktywuje się 2 razy\n- Po wygranym starciu przy posiadaniu efektu [LegStrengthHorseYisang]\n※ Na turę można zyskać najwyżej: [BreakthroughHorse] 3; umiejętność ‘Półksiężycowe Ścięcie Czarnego Wichru’ go nie daje
64. [Pasywka bojowa (od ulepszenia 4, posiadane 5× Glut.) — nazwa] 흑풍마각 [黑風馬脚]
   źródło: Passives.json :: dataList[id=1011411].name
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Pasywka bojowa (od ulepszenia 4, posiadane 5× Glut.) — opis] 아래의 조건 만족 시 [BreakthroughHorse] 1 얻음\n- 공격 시작 시 대상보다 속도가 2 이상 높을 때\n- 자신의 스킬로 [VibrationExplosion] 효과 2회 발동시 (E.G.O 스킬 포함)\n- [LegStrengthHorseYisang]를 보유 중인 상태로 합 승리 시\n※ [BreakthroughHorse]는 턴 당 최대 3까지 얻을 수 있으며, ‘흑풍마각월참’ 스킬로는 얻을 수 없음\n\n<style="highlight">자신에게 보호막이 있을 때, 방어 레벨이 (보호막 수치 / 10)만큼 증가 (최대 5, 소수점 버림)</style>
   źródło: Passives.json :: dataList[id=1011411].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BreakthroughHorse], [VibrationExplosion], [LegStrengthHorseYisang]
   znaczenie tagów: [BreakthroughHorse] = 적진 주파 / Linebreaker; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [LegStrengthHorseYisang] = 각력【오】 / Strider【Wu】
   EN: Gain 1 [BreakthroughHorse] when meeting one of the following conditions:\n- Attack Start: When this unit's Speed is faster than the target's by 2 or more\n- When this unit triggers [VibrationExplosion] twice using its Skills (including E.G.O Skills)\n- When this unit wins a Clash while having [LegStrengthHorseYisang]\n※ Only 3 [BreakthroughHorse] can be gained per turn; cannot gain [BreakthroughHorse] using the Skill "Obsidian Stormrider's Crescent Decapitator"\n\n<style="highlight">When this unit has Shield, gain (Shield HP / 10) Defense Level (max 5; rounded down)</style>
   PL: Po spełnieniu poniższych warunków zyskuje: [BreakthroughHorse] 1\n- Na początku ataku szybkość wyższa od celu o co najmniej 2\n- Gdy [VibrationExplosion] z własnych umiejętności (w tym E.G.O) aktywuje się 2 razy\n- Po wygranym starciu przy posiadaniu efektu [LegStrengthHorseYisang]\n※ Na turę można zyskać najwyżej: [BreakthroughHorse] 3; umiejętność ‘Półksiężycowe Ścięcie Czarnego Wichru’ go nie daje\n\n<style="highlight">Dopóki ma Tarczę, poziom obrony rośnie o (wartość Tarczy / 10) (maks. 5, z zaokrągleniem w dół)</style>
66. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Glut.) — nazwa] 검은 갑각이 살을 째고 돋아 날 지키리
   źródło: Passives.json :: dataList[id=1011421].name
   limit: do 70 znaków
   EN: Obsidian Exoskeleton Shall Rend and Protect My Flesh
   PL: Czarny Pancerz Wyrośnie z Ciała i Mnie Ochroni
67. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Glut.) — opis] 최대 체력이 가장 높은 아군 1명에게 아래 효과 적용\n- 전투 시작 시 방어 레벨이 (해당 캐릭터의 이전 턴과 이번 턴 속도 차이 x 2) 만큼 증가 (최대 5. 이전 턴에 전투 인원이 아니었다면, 해당 캐릭터의 기본 속도 최솟값으로 계산)\n- 전투 시작 시 현재 체력이 최대 체력의 50% 미만이고, 이전 턴과 이번 턴 속도 차이가 3 이상이면, 체력 50 회복 (전투 당 1회)
   źródło: Passives.json :: dataList[id=1011421].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Apply the following effect to 1 ally that has the highest max HP\n- Combat Start: Gain (affected unit's Speed difference between this turn and last turn x 2) Defense Level (max 5; if the affected unit was not an Active participant last turn, use its minimum base Speed value to calculate)\n- Combat Start: If the affected unit is at less than 50% HP, and if the Speed difference between this turn and last turn is 3 or higher, heal 50 HP (once per Encounter)
   PL: 1 sojusznik z najwyższym maks. HP zyskuje poniższe efekty\n- Na początku walki poziom obrony rośnie o (różnica jego szybkości między poprzednią a bieżącą turą x 2) (maks. 5. Jeśli w poprzedniej turze nie walczył, liczy się minimum jego szybkości bazowej)\n- Jeśli na początku walki ma poniżej 50% maks. HP, a różnica szybkości między poprzednią a bieżącą turą wynosi co najmniej 3, odzyskuje 50 pkt HP (1 raz na walkę)
68. [Kwestia głosowa [get_10114_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=get_10114_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
69. [Kwestia głosowa [get_10114_1] (Identity Acquisition)] 군주가 바라는 홍원은, 아씨가 바라는 홍원과 그 끝에서나마 닿아있더구료.\n그 길이 피로 점철되어 있더라도… 나는 미처 피어나지 못한 아씨의 꿈을 대신 이루려 하오. 그러니 아씨… 이 못난 호위를… 부디 용서치 마시게.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=get_10114_1].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: His Majesty's Hongyuan converges with your vision for Hongyuan at its culmination, young Miss.\nI intend to realize your dream that has failed to bloom, though his path be riddled with bloodshed. Thus, young Miss... please... never forgive this wretched guard of yours.
   PL: Hongyuan, którego pragnie Władca, i Hongyuan, którego pragnęła panienka, stykają się, choćby na samym końcu.\nNawet jeśli ta droga usiana jest krwią… spełnię za panienkę marzenie, które nie zdążyło rozkwitnąć. Dlatego, panienko… temu nędznemu strażnikowi… proszę nigdy nie wybaczać.
70. [Kwestia głosowa [lobby_morning_10114_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=lobby_morning_10114_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
71. [Kwestia głosowa [lobby_morning_10114_1] (Morning Greeting)] 동이 트면, 난향오의 주홍 대문 너머로 빛이 일렁거리오. 그 빛결이 아씨와 똑닮아있어, 날마다 아침마다 눈길 거두기 어렵구료.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=lobby_morning_10114_1].dlg
   limit: do 230 znaków
   EN: Dawn breaks, and beyond the scarlet gates of Nuanxiangwu does the light shimmer. I can hardly avert my eyes from it every morn, for its radiance is too much like the young Miss.
   PL: O świcie za szkarłatną bramą Nuanxiangwu faluje światło. Tak bardzo przypomina panienkę, że co rano trudno mi oderwać od niego wzrok.
72. [Kwestia głosowa [lobby_noon_10114_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=lobby_noon_10114_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
73. [Kwestia głosowa [lobby_noon_10114_1] (Afternoon Greeting)] 아씨가 늘 주시던 흑수의 힘을 억제해줄 누름환을 먹던 시각이 다가왔소. 주인을 여의고, 필두로 복귀한 뒤엔 입에도 댄 적 없었을 터인데… 아직도 이 시각만 되면, 목에 무언가라도 걸린 듯 숨이 멈추곤 하더구료.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=lobby_noon_10114_1].dlg
   limit: do 360 znaków
   EN: Now is the time when young Miss would give me a repression Bolus to suppress the powers of a Heishou. Not once did I ingest it since I returned as an Adept following the loss of my master... yet something arrests my suspiration, as though to suggest a congestion of my trachea.
   PL: Zbliża się godzina, o której zażywałem pigułkę tłumiącą moc Heishou, zawsze podawaną przez panienkę. Odkąd straciłem panią i wróciłem jako Przodownik, nie wziąłem jej do ust… a jednak o tej porze wciąż zamiera mi oddech, jakby coś utkwiło w gardle.
74. [Kwestia głosowa [lobby_night_10114_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=lobby_night_10114_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
75. [Kwestia głosowa [lobby_night_10114_1] (Evening Greeting)] 군주가 지배하는 대관원의 밤에는 소리가 없소. 그 평안은 반가우나, 이다지도 조용한 세상은 이상하기에 마음이 심란하오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=lobby_night_10114_1].dlg
   limit: do 190 znaków
   EN: Silent are the nights of Daguanyuan under His Majesty's rule. Welcome do I the peace, yet the oddity of such a muted world troubles my heart deeply.
   PL: Noce w Daguanyuan pod rządami Władcy są bezgłośne. Rad jestem temu spokojowi, lecz tak cichy świat jest dziwny i niepokoi mi serce.
76. [Kwestia głosowa [smalltalk_10114_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=smalltalk_10114_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
77. [Kwestia głosowa [smalltalk_10114_1] (Chatter #1)] 홍루, 그분에 대한 원망을 철회한 것은 결코 아니오. 단지… 선황충. 그 악독한 모략을 나도 아씨도 몰랐소. 그것을 알려주지 않았다한들 적이었던 사내에게 무슨 책임을 묻겠는가.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=smalltalk_10114_1].dlg
   limit: do 350 znaków
   EN: My resentment for Lord Hong Lu simmers still. Yet... neither myself nor young Miss knew of the horrid truth that revealed itself as the Xianhuang Worm. Though he deigned not to inform us of that in advance, what blame can I impart on a man who was once an enemy of ours?
   PL: Nie wycofałem bynajmniej żalu do pana Hong Lu. Tyle że… Nieśmiertelny Robak. O tym podłym spisku nie wiedziałem ani ja, ani panienka. Choćby nam o nim nie powiedział, czyż można winić za to mężczyznę, który był naszym wrogiem?
78. [Kwestia głosowa [smalltalk_10114_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=smalltalk_10114_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
79. [Kwestia głosowa [smalltalk_10114_2] (Chatter #2)] 내 무엇을 했어야 아씨를 살릴 수 있었을지, 사고의 파편을 반추하는 중이오.\n물론 무용한 일임은 알고 있다오. 과거로 달아나 후회한들 사자는 돌아오지 않기에. 그럼에도… 도통 연상을 죽일 수 없소.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=smalltalk_10114_2].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I ruminate and ruminate upon the fragments of the incident to learn of what I could have done that the young Miss might have lived.\nA fruitless effort, indeed. Regrets and fleeing to the past cannot bring back the dead. Even still... this contemplation refuses to die.
   PL: Przeżuwam odłamki myśli: co powinienem był uczynić, by panienka żyła.\nWiem, rzecz jasna, że to daremne. Choćby uciec w przeszłość i żałować, umarli nie wracają. A jednak… nie umiem zdusić tych skojarzeń.
80. [Kwestia głosowa [smalltalk_10114_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=smalltalk_10114_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
81. [Kwestia głosowa [smalltalk_10114_3] (Chatter #3)] 이 갑옷은… 따로 챙겨 입은 것이 아니오. 이는 흑수환 중 오환에 의해 변모한 나의 살갗일 뿐… 갑각과 같은 외피가 돋아나 둘러졌다 말함이 바르오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=smalltalk_10114_3].dlg
   limit: do 180 znaków
   EN: I am not... <i>wearing</i> armor. The Wu Bolus has mutated my flesh... an exoskeleton of some kind has grown over me like a layer of barding.
   PL: Tej zbroi… nie wkładam. To tylko moja skóra, przemieniona przez pigułkę Wu… Słuszniej rzec, że wyrosła na mnie twarda okrywa, niczym pancerz.
82. [Kwestia głosowa [smalltalk_10114_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=smalltalk_10114_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
83. [Kwestia głosowa [smalltalk_10114_4] (Post-Uptie Chat 1)] 쇠뿔이 강한 것이야 알고 있소만, 뚫린 길에서의 길고도 오랜 전투는 준마에게 맡기는 것이 옳을 것이오.\n 달음박질할 공간만 충분하다면, 전장의 판도는 필경 속도가 붙은 말 발굽의 아래일 테지.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=smalltalk_10114_4].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Well-known are the mighty bovine horns; yet, in protracted battles on open plains, one must learn to put their faith in steeds.\nGive us enough distance to gallop on, and the acceleration of our hoofbeats shall change the very outcome of war.
   PL: Wiem, że bycze rogi są mocne, lecz długą bitwę na otwartym szlaku słuszniej powierzyć rączym koniom.\nByle starczyło miejsca na galop, a losy bitwy rozstrzygną się niechybnie pod kopytami rozpędzonych koni.
84. [Kwestia głosowa [smalltalk_10114_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=smalltalk_10114_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
85. [Kwestia głosowa [smalltalk_10114_5] (Post-Uptie Chat 2)] 기어코 홍원에 전화(戰火)가 일어나는 구료. 썩고 곯은 것을 잊고, 선한 이상을 버렸던 까닭일 테지. \n 군주는 홍원을 바로 잡겠다 천명하나, 사람을 신용치 않고 그 본성이 악하다 말하는 자를… 나는 신용해도 되는 것일지.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=smalltalk_10114_5].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Thus, the flame of war burns in Hongyuan. To let slip the lessons of the rotten and the festering, to forget the kindness of his ideality, is what has started the fire.\nHis Majesty promises Hongyuan's rectification, yet... hard do I find to harbor trust in one bereft of faith in humanity, one who sees naught but evil in the nature of men.
   PL: Wojenna pożoga wreszcie ogarnia Hongyuan. Zapewne dlatego, że zapomniano o zgniliźnie i ropie, a porzucono dobry ideał.\nWładca ogłasza, że naprawi Hongyuan, lecz czy mogę ufać komuś, kto nie ufa ludziom i twierdzi, że ich natura jest zła?
86. [Kwestia głosowa [neglect_10114_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=neglect_10114_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
87. [Kwestia głosowa [neglect_10114_1] (Idle)] …오늘 영영 쉴 것이라면, 나는 난향오에서 대기하겠소. 용무가 있다면 그리로 걸음하시오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=neglect_10114_1].dlg
   limit: do 160 znaków
   EN: ... If today is to be respite in its entirety, I will remain in Nuanxiangwu. Come thither, if you have any need of me.
   PL: …Jeśli dziś ma być dzień odpoczynku, będę czekał w Nuanxiangwu. Gdyby Kierownik miał sprawę, niech się tam pofatyguje.
88. [Kwestia głosowa [gacksung_10114_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=gacksung_10114_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
89. [Kwestia głosowa [gacksung_10114_1] (Uptying)] 발굽소리 나거라. 모래는 일거라. 함성은 메아리치거라. 도망칠 곳 없는 길목이거라.\n군주의 말대로 악심 품은 역적, 베어냈으니. 부디 홍원은… 두려워말고 나아가거라.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=gacksung_10114_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ride, beating of hooves. Rise, grains of sand. Ring, cries of war. Rest, for your flight shall meet a dead end.\nThus I felled the rogue rebel as His Majesty has commanded—then, Hongyuan, march on... without fear.
   PL: Niech dudnią kopyta. Niech wzbija się piach. Niech niesie się echo okrzyków. Niech to będzie przesmyk bez ucieczki.\nWedle słowa Władcy ściąłem buntownika o złym sercu. Niechże więc Hongyuan… idzie naprzód bez strachu.
90. [Kwestia głosowa [formation_10114_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=formation_10114_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
91. [Kwestia głosowa [formation_10114_1] (Deployment)] 흑수 - 오 필두. 이상이오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=formation_10114_1].dlg
   limit: do 120 znaków
   EN: Adept of Wu, Heishou Yi Sang. That is all.
   PL: Wataha Heishou - Przodownik Gałęzi Wu. To cały Yi Sang.
92. [Kwestia głosowa [battleentry_10114_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battleentry_10114_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
93. [Kwestia głosowa [battleentry_10114_1] (Stage Entry)] 만곡된직선을직선으로질주하겠소.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battleentry_10114_1].dlg
   limit: do 120 znaków
   EN: Ichargethroughtheparabolicstraightline.
   PL: Pognamprostopozakrzywionejprostej.
94. [Kwestia głosowa [battle_select_10114_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_select_10114_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
95. [Kwestia głosowa [battle_select_10114_1] (Viewed in Battle)] 한화휴제(閑話休題). 개인에 골몰치 마시오. 전장에 전념하시오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_select_10114_1].dlg
   limit: do 150 znaków
   EN: Let us return to the task at hand(閑話休題). Obsess not over the individual; avert your focus toward the battlefield.
   PL: Dość czczej gadaniny. Nie zaprzątajcie sobie głowy jednostką. Skupcie się na polu bitwy.
96. [Kwestia głosowa [battle_endcommand_10114_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_endcommand_10114_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
97. [Kwestia głosowa [battle_endcommand_10114_1] (Commencing Attack)] 일기당천(一騎當千)…!
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_endcommand_10114_1].dlg
   limit: do 120 znaków
   EN: A single cavalry carries the might of a thousand men...! (一騎當千)
   PL: Jeden jeździec za tysiąc…!
98. [Kwestia głosowa [battle_enemy_break_10114_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_enemy_break_10114_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
99. [Kwestia głosowa [battle_enemy_break_10114_1] (Enemy Stagger)] 마음놓고 열어 젖히고…
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_enemy_break_10114_1].dlg
   limit: do 120 znaków
   EN: Open wide with the heart unburdened...
   PL: Śmiało, na oścież…
100. [Kwestia głosowa [battle_break_10114_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_break_10114_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
101. [Kwestia głosowa [battle_break_10114_1] (Staggered)] …접질렀나.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_break_10114_1].dlg
   limit: do 120 znaków
   EN: ... Twisted.
   PL: …Zwichnąłem?
102. [Kwestia głosowa [battle_kill_10114_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_kill_10114_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
103. [Kwestia głosowa [battle_kill_10114_1] (Enemy Killed)] …바람 불어오는 대로 짓밟아라.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_kill_10114_1].dlg
   limit: do 120 znaków
   EN: ... and let the gale guide your trampling.
   PL: …Tratuj, dokąd wiatr poniesie.
104. [Kwestia głosowa [battle_dead_10114_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_dead_10114_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
105. [Kwestia głosowa [battle_dead_10114_1] (Death)] 내 걸음이 빨라… 일찍… 도착했소…
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_dead_10114_1].dlg
   limit: do 120 znaków
   EN: Swift were my hooves... They brought me to you before my time, young Miss...
   PL: Zbyt rączy… był mój krok… przybyłem… za wcześnie…
106. [Kwestia głosowa [choice_success_p_10114_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=choice_success_p_10114_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
107. [Kwestia głosowa [choice_success_p_10114_2] (Check Passed)] 이것이 말의 행진이요.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=choice_success_p_10114_2].dlg
   limit: do 120 znaków
   EN: The steed marches forth.
   PL: Oto marsz konia.
108. [Kwestia głosowa [choice_fail_n_10114_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=choice_fail_n_10114_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
109. [Kwestia głosowa [choice_fail_n_10114_1] (Check Failed)] …걸음이 내키지 않았소. 그뿐이오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=choice_fail_n_10114_1].dlg
   limit: do 120 znaków
   EN: ... I simply did not wish to trot. That is all.
   PL: …Nie chciało mi się iść. Ot, i wszystko.
110. [Kwestia głosowa [battle_clear_10114_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_clear_10114_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
111. [Kwestia głosowa [battle_clear_10114_1] (Victory Cry)] 승전보가 울렸소. 그럼에도 말들은 즐거움을 건망하시오. 기쁨을 절약하시오.\n우리는 군주가 가리키는 곳으로 곧장 다른 전장에 투입되어야 할테니.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_clear_10114_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Cometh the victorious news, yet the elation is not for steeds; calibrate your happiness.\nFor we shall be deployed to another battlefield ere long.
   PL: Rozbrzmiała wieść o zwycięstwie. Mimo to, konie, zapomnijcie o radości. Oszczędzajcie uciechę.\nWładca zaraz wskaże nam kolejne pole bitwy.
112. [Kwestia głosowa [battle_clear_ex_10114_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_clear_ex_10114_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
113. [Kwestia głosowa [battle_clear_ex_10114_1] (Extra Conditions Fulfilled)] 마침내 굴레 하나를 끊었소. 두려움 없이 나아갈 수 있는, 아씨가 그리던 홍원이 한걸음 더 가까워진 것이오.\n그러니… 언젠가 재회할 날, 꼭 내게도 은자를 풀어주시오. 내 그것만을 바라고 온 몸에 피를 묻혀가며 쉼없이 달리고 있으니.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_clear_ex_10114_1].dlg
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: One of many cycles is now broken. The Hongyuan you had dreamed of, young Miss... a land where its inhabitants may thrive without fear is a step nearer to fruition.\nSo, upon the day of our reunion, do exercise generosity and hold a banquet for me. I gallop on endlessly through bloodsplattered fields for that singular goal.
   PL: Wreszcie zerwałem jedną z uprzęży. Hongyuan, w którym można iść naprzód bez strachu, to wymarzone przez panienkę, jest o krok bliżej.\nTak więc… w dniu, gdy się znów spotkamy, niechaj panienka hojnie sypnie srebrem i dla mnie. Tylko dla tego pędzę bez wytchnienia, cały zbroczony krwią.
114. [Kwestia głosowa [battle_defeat_10114_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_defeat_10114_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
115. [Kwestia głosowa [battle_defeat_10114_1] (Defeat Wail)] …성과를 내지 못했는가. 이래서야 아씨의 이상에 다다르기 위해 몇 해가 필요할지 가늠이 서질 않는군. \n 군주의 수를 기다려야겠소. 당장은 이 앞을 달릴 엄두가 나지 않는구료.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Blackwater_10114.json :: dataList[id=battle_defeat_10114_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... The efforts have failed to bear fruit. It will take far too many years to reach the young Miss's ideal.\nI shall hold until His Majesty makes the next move. There lies too much fear in my heart to gallop on alone.
   PL: …Nie przyniosło to owoców? Przy takim obrocie nie sposób zgadnąć, ile lat trzeba, by sięgnąć ideału panienki.\nPoczekam na ruch Władcy. Na razie nie mam śmiałości pędzić dalej.

## [000] The House of Spiders: The Index Nursefather — Yi Sang — 거미집 검지 아비
- ID Tożsamości: `10115` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 66 · szybkość: 3–6 / 3–7 / 3–8 / 3–8
- odporności: Slash ×0,5 (Endured), Penetrate ×2 (Fatal), Hit ×1 (Normal) · słowa kluczowe: Sinking, Poise

116. [Karta Tożsamości — tytuł] 거미집\n검지 아비
   źródło: Personalities.json :: dataList[id=10115].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The House of Spiders:\nThe Index Nursefather
   PL: Dom Pająków:\nOjciec Wskaziciela
117. [Karta Tożsamości — nazwa] 이상
   źródło: Personalities.json :: dataList[id=10115].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Karta Tożsamości — nazwa z tytułem] 이상
   źródło: Personalities.json :: dataList[id=10115].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [Karta Tożsamości — opis] 이상의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=10115].desc
   limit: do 120 znaków
   EN: Yi Sang's 15th Identity
   PL: Piętnasta Tożsamość Yi Sanga
120. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 얼어붙은 피를 삼백삼십 휘감아
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=1].name ; dataList[id=1011501].levelList[level=2].name ; dataList[id=1011501].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 70 znaków
   EN: "Enwrap 330 Times in Long Swaths of Frozen Blood"
   PL: “Owiń trzysta trzydzieści razy zamarzniętą krwią”
121. [Umiejętność 1 (×3) (ulepszenie 1) — opis] (75-[KarmaOfIndexAlly]/2)% 확률로 타격 무기가 등장\n- 타격 무기 코인 피해량 +10%\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +15%\n[WhenUse] ([UnlockBuff_Base] 단계-1)만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=1].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [KarmaOfIndexAlly], [IndexPrescriptTargetMarkToEnemy], [WhenUse], [UnlockBuff_Base], [SuperCoin], [Breath]
   znaczenie tagów: [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [WhenUse] = [사용시] / [On Use]; [UnlockBuff_Base] = 해금 / Unlock; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Breath] = 호흡 / Poise
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Blunt weapon\n- Coins using Blunt weapons deal +10% damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +15% damage\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage - 1) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain +1 [Breath] Count
   PL: Szansa na broń typu Uderzenie: (75-[KarmaOfIndexAlly]/2)%\n- Obrażenia monety z bronią typu Uderzenie +10%\nJeśli na tej umiejętności wyryto efekt [IndexPrescriptTargetMarkToEnemy]: obrażenia +15%\n[WhenUse] Liczone od ostatniej, monety w liczbie (stadium efektu [UnlockBuff_Base] - 1) zmieniają się: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] (licznik +1)
122. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2
123. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 1
124. [Umiejętność 1 (×3) (ulepszenie 2) — opis] (75-[KarmaOfIndexAlly]/2)% 확률로 타격 무기가 등장\n- 타격 무기 코인 피해량 +10%\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +15%\n<style="highlight">자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] ([UnlockBuff_Base] 단계-1)만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=2].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [KarmaOfIndexAlly], [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [UnlockBuff_Base], [SuperCoin]
   znaczenie tagów: [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [UnlockBuff_Base] = 해금 / Unlock; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Blunt weapon\n- Coins using Blunt weapons deal +10% damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +15% damage\n<style="highlight">At 6+ ([Breath] on self + [Sinking] on target), Coin Power +1</style>\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage - 1) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain +<style="highlight">2</style> [Breath] Count
   PL: Szansa na broń typu Uderzenie: (75-[KarmaOfIndexAlly]/2)%\n- Obrażenia monety z bronią typu Uderzenie +10%\nJeśli na tej umiejętności wyryto efekt [IndexPrescriptTargetMarkToEnemy]: obrażenia +15%\n<style="highlight">Jeśli suma własnego efektu [Breath] i efektu [Sinking] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Liczone od ostatniej, monety w liczbie (stadium efektu [UnlockBuff_Base] - 1) zmieniają się: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] (licznik +<style="highlight">2</style>)
125. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1011501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2<style="highlight"></style>
126. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 1 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=2].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Sinking]<style="highlight"></style>
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] 1<style="highlight"></style>
127. [Umiejętność 1 (×3) (ulepszenie 4) — opis] (75-[KarmaOfIndexAlly]/2)% 확률로 타격 무기가 등장\n- 타격 무기 코인 피해량 <style="highlight">+15%</style>\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, <style="highlight">합 위력 +1</style>, 피해량 <style="highlight">+20%</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] ([UnlockBuff_Base] 단계-1)만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=4].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [KarmaOfIndexAlly], [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [UnlockBuff_Base], [SuperCoin]
   znaczenie tagów: [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [UnlockBuff_Base] = 해금 / Unlock; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Blunt weapon\n- Coins using Blunt weapons deal <style="highlight">+15%</style> damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], <style="highlight">Clash Power +1</style> and deal <style="highlight">+20%</style> damage\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage - 1) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain + 2 [Breath] Count
   PL: Szansa na broń typu Uderzenie: (75-[KarmaOfIndexAlly]/2)%\n- Obrażenia monety z bronią typu Uderzenie <style="highlight">+15%</style>\nJeśli na tej umiejętności wyryto efekt [IndexPrescriptTargetMarkToEnemy]: <style="highlight">siła starcia +1</style>, obrażenia <style="highlight">+20%</style>\nMoc monety +1 <style="highlight">za każde 6 sumy własnego efektu [Breath] i efektu [Sinking] celu (maks. 2)</style>\n[WhenUse] Liczone od ostatniej, monety w liczbie (stadium efektu [UnlockBuff_Base] - 1) zmieniają się: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] (licznik +2)
128. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] <style="highlight">2</style> 부여
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict <style="highlight">2</style> [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] <style="highlight">2</style>
129. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 소리 없이 손뼉 쳐 즐기고, 목소리 없이 슬피 꿰뚫어
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=1].name ; dataList[id=1011502].levelList[level=2].name ; dataList[id=1011502].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 4 · monety: 3 (+4)
   limit: do 80 znaków
   EN: "Revel with Soundless Applause, Impale in Voiceless Sorrow"
   PL: “Raduj się niemym oklaskiem, przebij w bezgłośnym żalu”
130. [Umiejętność 2 (×2) (ulepszenie 1) — opis] (75-[KarmaOfIndexAlly]/2)% 확률로 관통 무기가 등장\n- 관통 무기 코인 피해량 +10%\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 합 위력 +1\n[WhenUse] [UnlockBuff_Base] 단계만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=1].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [KarmaOfIndexAlly], [IndexPrescriptTargetMarkToEnemy], [WhenUse], [UnlockBuff_Base], [SuperCoin], [Breath]
   znaczenie tagów: [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [WhenUse] = [사용시] / [On Use]; [UnlockBuff_Base] = 해금 / Unlock; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Breath] = 호흡 / Poise
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Pierce weapon\n- Coins using Pierce weapons deal +10% damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], Clash Power +1\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain 3 [Breath]
   PL: Szansa na broń typu Przebicie: (75-[KarmaOfIndexAlly]/2)%\n- Obrażenia monety z bronią typu Przebicie +10%\nJeśli na tej umiejętności wyryto efekt [IndexPrescriptTargetMarkToEnemy]: siła starcia +1\n[WhenUse] Liczone od ostatniej, monety w liczbie (stadium efektu [UnlockBuff_Base]) zmieniają się: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 3
131. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
132. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +1)
133. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +1 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +1)
134. [Umiejętność 2 (×2) (ulepszenie 2) — opis] (75-[KarmaOfIndexAlly]/2)% 확률로 관통 무기가 등장\n- 관통 무기 코인 피해량 +10%\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 합 위력 +1\n<style="highlight">자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [UnlockBuff_Base] 단계만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=2].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [KarmaOfIndexAlly], [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [UnlockBuff_Base], [SuperCoin]
   znaczenie tagów: [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [UnlockBuff_Base] = 해금 / Unlock; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Pierce weapon\n- Coins using Pierce weapons deal +10% damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], Clash Power +1\n<style="highlight">At 6+ ([Breath] on self + [Sinking] on target), Coin Power +1</style>\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain 3 [Breath]
   PL: Szansa na broń typu Przebicie: (75-[KarmaOfIndexAlly]/2)%\n- Obrażenia monety z bronią typu Przebicie +10%\nJeśli na tej umiejętności wyryto efekt [IndexPrescriptTargetMarkToEnemy]: siła starcia +1\n<style="highlight">Jeśli suma własnego efektu [Breath] i efektu [Sinking] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Liczone od ostatniej, monety w liczbie (stadium efektu [UnlockBuff_Base]) zmieniają się: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 3
135. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2<style="highlight"></style>
136. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=2].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +1)<style="highlight"></style>
137. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1011502].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +1 [Sinking] Count<style="highlight"></style>
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +1)<style="highlight"></style>
138. [Umiejętność 2 (×2) (ulepszenie 4) — opis] (75-[KarmaOfIndexAlly]/2)% 확률로 관통 무기가 등장\n- 관통 무기 코인 피해량 <style="highlight">+15%</style>\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, <style="highlight">최종 위력 +1</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] [UnlockBuff_Base] 단계만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=4].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [KarmaOfIndexAlly], [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [UnlockBuff_Base], [SuperCoin]
   znaczenie tagów: [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [UnlockBuff_Base] = 해금 / Unlock; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Pierce weapon\n- Coins using Pierce weapons deal <style="highlight">+15%</style> damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], <style="highlight">Final Power +1</style>\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain 3 [Breath]
   PL: Szansa na broń typu Przebicie: (75-[KarmaOfIndexAlly]/2)%\n- Obrażenia monety z bronią typu Przebicie <style="highlight">+15%</style>\nJeśli na tej umiejętności wyryto efekt [IndexPrescriptTargetMarkToEnemy]: <style="highlight">moc końcowa +1</style>\nMoc monety +1 <style="highlight">za każde 6 sumy własnego efektu [Breath] i efektu [Sinking] celu (maks. 2)</style>\n[WhenUse] Liczone od ostatniej, monety w liczbie (stadium efektu [UnlockBuff_Base]) zmieniają się: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 3
139. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] <style="highlight">3</style> 부여
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] <style="highlight">3</style>
140. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +<style="highlight">2</style> [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +<style="highlight">2</style>)
141. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 날 세워 칼을 웃거라, 낙엽 향 나듯 폭포를 울거라
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=3].name ; dataList[id=1011503].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Slash · moc bazowa: 4 · monety: 4 (+3)
   limit: do 110 znaków
   EN: "Raise and Laugh the Blade, Cry the Waterfall Like the Scent of Fallen Leaves"
   PL: “Wznieś i wyśmiej ostrze, wypłacz wodospad jak woń opadłych liści”
142. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 턴 시작 시 [StackYisangSpecialSkill]가 9면, ‘Furioso-Replica’로 변경됨 (턴당 1회)\n- 가장 왼쪽 슬롯의 아래 스킬 우선 변경\n- [BeforeUse] [StackYisangSpecialSkill]가 9 미만이면 스킬 3으로 발동됨\n(75-[KarmaOfIndexAlly]/2)% 확률로 참격 무기가 등장\n- 참격 무기 코인 피해량 +12.5%\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +10%\n자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [UnlockBuff_Base] 단계만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=3].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: \n, [StackYisangSpecialSkill], [BeforeUse], [KarmaOfIndexAlly], [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [UnlockBuff_Base], [SuperCoin]
   znaczenie tagów: [StackYisangSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes]; [BeforeUse] = [사용전] / [Before Use]; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [UnlockBuff_Base] = 해금 / Unlock …
   EN: Turn Start: At 9 [StackYisangSpecialSkill], replace this Skill with "Furioso-Replica" (once per turn)\n- Prioritizes the Skill on the leftmost Slot's bottom row on the Dashboard\n- [BeforeUse] At less than 9 [StackYisangSpecialSkill], use as Skill 3\n(75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Slash weapon\n- Coins using Slash weapons deal +12.5% damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +10% damage\nAt 6+ ([Breath] on self + [Sinking] on target), Coin Power +1\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain +3 [Breath] Count
   PL: Jeśli na początku tury [StackYisangSpecialSkill] wynosi 9, umiejętność zmienia się w ‘Furioso-Replica’ (1 raz na turę)\n- Najpierw zmienia się dolna umiejętność w slocie najbardziej po lewej\n- [BeforeUse] Jeśli [StackYisangSpecialSkill] wynosi mniej niż 9, działa jako Umiejętność 3\nSzansa na broń typu Cięcie: (75-[KarmaOfIndexAlly]/2)%\n- Obrażenia monety z bronią typu Cięcie +12,5%\nJeśli na tej umiejętności wyryto efekt [IndexPrescriptTargetMarkToEnemy]: obrażenia +10%\nJeśli suma własnego efektu [Breath] i efektu [Sinking] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Liczone od ostatniej, monety w liczbie (stadium efektu [UnlockBuff_Base]) zmieniają się: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] (licznik +3)
143. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
144. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 1 — opis] [UnlockBuff_Base] 단계 1당 피해량 +10% (최대 30%)
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=3].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnlockBuff_Base]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock
   EN: Deal +10% damage for every [UnlockBuff_Base] stage (max 30%)
   PL: Obrażenia +10% za stadium efektu [UnlockBuff_Base] (maks. 30%)
146. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 2 — opis] [CriticalOnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [Breath]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Breath] = 호흡 / Poise
   EN: [CriticalOnSucceedAttack] Gain +1 [Breath] Count
   PL: [CriticalOnSucceedAttack] Zyskuje: [Breath] (licznik +1)
147. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=3].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +2)
148. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 턴 시작 시 [StackYisangSpecialSkill]가 9면, ‘Furioso-Replica’로 변경됨 (턴당 1회)\n- 가장 왼쪽 슬롯의 아래 스킬 우선 변경\n- [BeforeUse] [StackYisangSpecialSkill]가 9 미만이면 스킬 3으로 발동됨\n(75-[KarmaOfIndexAlly]/2)% 확률로 참격 무기가 등장\n- 참격 무기 코인 피해량 <style="highlight">+25%</style>\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 <style="highlight">+20%</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] ([UnlockBuff_Base] 단계<style="highlight">+1</style>)만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n<style="highlight">- [UnlockBuff_Base] 단계만큼 [Breath] 추가로 얻음</style>
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=4].desc
   limit: do 910 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StackYisangSpecialSkill], [BeforeUse], [KarmaOfIndexAlly], [IndexPrescriptTargetMarkToEnemy], [Breath], [Sinking], [WhenUse], [UnlockBuff_Base], [SuperCoin]
   znaczenie tagów: [StackYisangSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes]; [BeforeUse] = [사용전] / [Before Use]; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [WhenUse] = [사용시] / [On Use]; [UnlockBuff_Base] = 해금 / Unlock …
   EN: Turn Start: At 9 [StackYisangSpecialSkill], replace this Skill with "Furioso-Replica" (once per turn)\n- Prioritizes the Skill on the leftmost Slot's bottom row on the Dashboard\n- [BeforeUse] At less than 9 [StackYisangSpecialSkill], use as Skill 3\n(75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Slash weapon\n- Coins using Slash weapons deal <style="highlight">+25%</style> damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal <style="highlight">+20%</style> damage\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage <style="highlight">+ 1</style>) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain +3 [Breath] Count\n<style="highlight">- Gain additional [Breath] equal to ([UnlockBuff_Base] stage)</style>
   PL: Jeśli na początku tury [StackYisangSpecialSkill] wynosi 9, umiejętność zmienia się w ‘Furioso-Replica’ (1 raz na turę)\n- Pierwszeństwo: dolna umiejętność w skrajnie lewym slocie\n- [BeforeUse] Jeśli [StackYisangSpecialSkill] wynosi mniej niż 9, działa jako Umiejętność 3\nSzansa na broń typu Cięcie: (75-[KarmaOfIndexAlly]/2)%\n- Obrażenia monety z bronią typu Cięcie <style="highlight">+25%</style>\nJeśli na tej umiejętności wyryto efekt [IndexPrescriptTargetMarkToEnemy]: obrażenia <style="highlight">+20%</style>\nMoc monety +1 <style="highlight">za każde 6 sumy własnego efektu [Breath] i efektu [Sinking] celu (maks. 2)</style>\n[WhenUse] Liczone od ostatniej, monety w liczbie (stadium efektu [UnlockBuff_Base] <style="highlight">+1</style>) zmieniają się: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] (licznik +3)\n<style="highlight">- Zyskuje dodatkowo: [Breath] (wartość: stadium [UnlockBuff_Base])</style>
149. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] <style="highlight">3</style> 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain <style="highlight">3</style> [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] <style="highlight">3</style>
150. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Sinking] <style="highlight">3</style> 부여
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
151. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 1 — opis] [UnlockBuff_Base] 단계 1당 피해량 <style="highlight">+20%</style> (최대 <style="highlight">60%</style>)
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnlockBuff_Base]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock
   EN: Deal <style="highlight">+20%</style> damage for every [UnlockBuff_Base] stage (max <style="highlight">60%</style>)
   PL: Obrażenia <style="highlight">+20%</style> za stadium efektu [UnlockBuff_Base] (maks. <style="highlight">60%</style>)
152. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] [CriticalOnSucceedAttack] 자신의 [Breath] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [Breath]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [Breath] = 호흡 / Poise
   EN: [CriticalOnSucceedAttack] Gain +1 [Breath] Count<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Zyskuje: [Breath] (licznik +1)<style="highlight"></style>
153. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Sinking] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-01.json :: dataList[id=1011503].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict <style="highlight">+3</style> [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Sinking] (licznik +<style="highlight">3</style>)
154. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] Furioso-Replica
   źródło: Skills_personality-01.json :: dataList[id=1011505].levelList[level=3].name ; dataList[id=1011505].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 3 · monety: 9 (+3)
   limit: do 40 znaków
   EN: Furioso-Replica
   PL: Furioso-Replica
155. [Umiejętność 4 (×0) (ulepszenie 3) — opis] [WideAreaRampage]\n조작 슬롯에 1개만 배치 가능\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +10%\n코인 위력이 변하지 않는 대신, 코인 위력이 최종적으로 증가할 때 수치 1당 최종 위력 +5 (이 스킬은 [Paralysis]의 영향을 받지 않음)\n자신의 [Breath]과 메인 타겟의 [Sinking]의 합이 6 이상이면, 최종 위력 +1\n[StartBattle]\n- 모든 코인이 [SuperCoin]으로 변경됨\n- 이 스킬 적중 시마다 [Sinking] 1 부여 또는 [Breath] 1 얻음\n- 이번 턴 동안 [StackYisangSpecialSkill]를 얻지 않음\n[WhenUse]\n- 합 위력 +3\n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n[EndSkill]\n- 적중한 모든 대상에게 다음 턴에 [Combustion] 5, [Binding] 3, [Vulnerable] 3 부여\n- [StackYisangSpecialSkill] 전부 소모
   źródło: Skills_personality-01.json :: dataList[id=1011505].levelList[level=3].desc
   limit: do 970 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [IndexPrescriptTargetMarkToEnemy], [Paralysis], [Breath], [Sinking], [StartBattle], [SuperCoin], [StackYisangSpecialSkill], [WhenUse], [EndSkill], [Combustion], [Binding], [Vulnerable]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Paralysis] = 마비 / Paralyze; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [StackYisangSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes] …
   EN: [WideAreaRampage]\nOnly 1 copy of this Skill can exist on the Dashboard\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +10% damage\nThis Skill's Coin Power does not change; instead, for every net Coin Power increase, Final Power +5 (this Skill is not affected by [Paralysis])\nAt 6+ ([Breath] on self + [Sinking] on main target), Final Power +1\n[StartBattle]\n- Convert all Coins on this Skill to [SuperCoin]s\n- Inflict 1 [Sinking] or gain 1 [Breath] with every hit of this Skill\n- Does not gain [StackYisangSpecialSkill] for this turn\n[WhenUse]\n- Clash Power +3\n- Gain 3 [Breath] and +3 [Breath] Count\n[EndSkill]\n- Inflict 5 [Combustion], 3 [Binding], and 3 [Vulnerable] next turn to all targets this unit hit\n- Consume all [StackYisangSpecialSkill]
   PL: [WideAreaRampage]\nW panelu sterowania może być tylko 1 taka umiejętność\nJeśli na tej umiejętności wyryto efekt [IndexPrescriptTargetMarkToEnemy]: obrażenia +10%\nMoc monet się nie zmienia; zamiast tego za każdy punkt, o który moc monety ostatecznie by wzrosła: moc końcowa +5 ([Paralysis] nie działa na tę umiejętność)\nJeśli suma własnego efektu [Breath] i efektu [Sinking] głównego celu wynosi co najmniej 6: moc końcowa +1\n[StartBattle]\n- Wszystkie monety zmieniają się: [SuperCoin]\n- Przy każdym trafieniu tą umiejętnością nakłada: [Sinking] 1 lub zyskuje: [Breath] 1\n- W tej turze bez zyskiwania efektu [StackYisangSpecialSkill]\n[WhenUse]\n- Siła starcia +3\n- Zyskuje: [Breath] 3, [Breath] (licznik +3)\n[EndSkill]\n- Nakłada na każdy cel, w który trafia ta umiejętność, na następną turę: [Combustion] 5, [Binding] 3, [Vulnerable] 3\n- Zużywa cały efekt [StackYisangSpecialSkill]
156. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 9, efekt 1 — opis] 이 코인의 무기는 낫으로 확정
   źródło: Skills_personality-01.json :: dataList[id=1011505].levelList[level=3].coinlist[#8].coindescs[#0].desc
   limit: do 120 znaków
   EN: Weapon assigned to this Coin is fixed as Scythe
   PL: Broń tej monety to zawsze kosa
157. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 9, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 침잠 횟수 3 증가
   źródło: Skills_personality-01.json :: dataList[id=1011505].levelList[level=3].coinlist[#8].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: Zatonięcie (licznik +3)
158. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [WideAreaRampage]\n조작 슬롯에 1개만 배치 가능\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +10%\n코인 위력이 변하지 않는 대신, 코인 위력이 최종적으로 증가할 때 수치 1당 최종 위력 +5, <style="highlight">피해량 +25%</style> (이 스킬은 [Paralysis]의 영향을 받지 않음)\n자신의 [Breath]과 메인 타겟의 [Sinking]의 합 <style="highlight">6당, 최종 위력 +1 (최대 2)</style>\n[StartBattle]\n- 모든 코인이 [SuperCoin]으로 변경됨\n- 이 스킬 적중 시마다 [Sinking] 1 부여 또는 [Breath] 1 얻음\n- 이번 턴 동안 [StackYisangSpecialSkill]를 얻지 않음\n[WhenUse]\n- 합 위력 +3\n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n[EndSkill]\n- 적중한 모든 대상에게 다음 턴에 [Combustion] 5, [Binding] 3, [Vulnerable] 3 부여\n- [StackYisangSpecialSkill] 전부 소모
   źródło: Skills_personality-01.json :: dataList[id=1011505].levelList[level=4].desc
   limit: do 1010 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WideAreaRampage], [IndexPrescriptTargetMarkToEnemy], [Paralysis], [Breath], [Sinking], [StartBattle], [SuperCoin], [StackYisangSpecialSkill], [WhenUse], [EndSkill], [Combustion], [Binding], [Vulnerable]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [Paralysis] = 마비 / Paralyze; [Breath] = 호흡 / Poise; [Sinking] = 침잠 / Sinking; [StartBattle] = [전투 시작시] / [Combat Start]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [StackYisangSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes] …
   EN: [WideAreaRampage]\nOnly 1 copy of this Skill can exist on the Dashboard\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +10% damage\nThis Skill's Coin Power does not change; instead, for every net Coin Power increase, Final Power +5 <style="highlight">and deal +25% damage</style> (this Skill is not affected by [Paralysis])\n<style="highlight">Final Power +1 for every 6 ([Breath] on self + [Sinking] on main target) (max 2)</style>\n[StartBattle]\n- Convert all Coins on this Skill to [SuperCoin]s\n- Inflict 1 [Sinking] or gain 1 [Breath] with every hit of this Skill\n- Does not gain [StackYisangSpecialSkill] for this turn\n[WhenUse]\n- Clash Power +3\n- Gain 3 [Breath] and +3 [Breath] Count\n[EndSkill]\n- Inflict 5 [Combustion], 3 [Binding], and 3 [Vulnerable] next turn to all targets this unit hit\n- Consume all [StackYisangSpecialSkill]
   PL: [WideAreaRampage]\nW panelu sterowania może być tylko 1 taka umiejętność\nJeśli na tej umiejętności wyryto efekt [IndexPrescriptTargetMarkToEnemy]: obrażenia +10%\nMoc monet się nie zmienia; zamiast tego za każdy punkt, o który moc monety ostatecznie by wzrosła: moc końcowa +5, <style="highlight">obrażenia +25%</style> ([Paralysis] nie działa na tę umiejętność)\nMoc końcowa +1 <style="highlight">za każde 6 sumy własnego efektu [Breath] i efektu [Sinking] głównego celu (maks. 2)</style>\n[StartBattle]\n- Wszystkie monety zmieniają się: [SuperCoin]\n- Przy każdym trafieniu tą umiejętnością nakłada: [Sinking] 1 lub zyskuje: [Breath] 1\n- W tej turze bez zyskiwania efektu [StackYisangSpecialSkill]\n[WhenUse]\n- Siła starcia +3\n- Zyskuje: [Breath] 3, [Breath] (licznik +3)\n[EndSkill]\n- Nakłada na każdy cel, w który trafia ta umiejętność, na następną turę: [Combustion] 5, [Binding] 3, [Vulnerable] 3\n- Zużywa cały efekt [StackYisangSpecialSkill]
159. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 9, efekt 1 — opis] 이 코인의 무기는 낫으로 확정<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011505].levelList[level=4].coinlist[#8].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Weapon assigned to this Coin is fixed as Scythe<style="highlight"></style>
   PL: Broń tej monety to zawsze kosa<style="highlight"></style>
160. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 9, efekt 2 — opis] <style="highlight">크리티컬 피해량 +90%</style>
   źródło: Skills_personality-01.json :: dataList[id=1011505].levelList[level=4].coinlist[#8].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: <style="highlight">Deal +90% Damage on Critical Hit</style>
   PL: <style="highlight">Obrażenia krytyczne +90%</style>
161. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 9, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 침잠 횟수 3 증가<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011505].levelList[level=4].coinlist[#8].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Sinking] Count<style="highlight"></style>
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: Zatonięcie (licznik +3)<style="highlight"></style>
162. [Obrona (ulepszenia 1,4) — nazwa] 예측할 수 없는 변덕으로
   źródło: Skills_personality-01.json :: dataList[id=1011504].levelList[level=1].name ; dataList[id=1011504].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: unik · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: By Unpredictable Whim
   PL: Z nieprzewidywalnego kaprysu
163. [Obrona (ulepszenie 1) — opis] [StartBattle] 자신의 [Breath] 횟수 2 증가 (턴당 1회)\n[OnSucceedEvade] [Breath] 1 얻음 (턴당 2회)\n[EndBattle] [UnlockBuffAlly_2] 미만이면, 다음 효과 발동 (전투당 1회)\n- [UnlockBuffAlly_2] 얻음\n- 6 미만인 [BlessingOfIndexPrescriptAlly]가 6으로 변경됨\n- 증가한 [BlessingOfIndexPrescriptAlly] 1당 다음 턴 시작 시 [KarmaOfIndexAlly] 5 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011504].levelList[level=1].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Breath], [OnSucceedEvade], [EndBattle], [UnlockBuffAlly_2], [BlessingOfIndexPrescriptAlly], [KarmaOfIndexAlly]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [EndBattle] = [턴 종료 시] / [Turn End]; [UnlockBuffAlly_2] = 해금 - II / Unlock - II; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence
   EN: [StartBattle] Gain +2 [Breath] Count (once per turn)\n[OnSucceedEvade] Gain 1 [Breath] (2 times per turn)\n[EndBattle] At below [UnlockBuffAlly_2], activate the following effects (once per Encounter):\n- Gain [UnlockBuffAlly_2]\n- If [BlessingOfIndexPrescriptAlly] Stack is less than 6, raise the Stack to 6\n- Gain 5 [KarmaOfIndexAlly] at the start of the next turn for every [BlessingOfIndexPrescriptAlly] gained via the effect above
   PL: [StartBattle] Zyskuje: [Breath] (licznik +2) (1 raz na turę)\n[OnSucceedEvade] Zyskuje: [Breath] 1 (2 razy na turę)\n[EndBattle] Jeśli odblokowanie jest niższe niż [UnlockBuffAlly_2], następujący efekt (1 raz na walkę):\n- Zyskuje: [UnlockBuffAlly_2]\n- [BlessingOfIndexPrescriptAlly] poniżej 6 zmienia się na 6\n- Za każdy punkt przyrostu efektu [BlessingOfIndexPrescriptAlly] na początku następnej tury zyskuje: [KarmaOfIndexAlly] 5
164. [Obrona (ulepszenie 4) — opis] <style="highlight">[UnlockBuffAlly_3]이면, 코인 위력 +2</style>\n[StartBattle] 자신의 [Breath] 횟수 2 증가 (턴당 1회)\n[OnSucceedEvade] [Breath] <style="highlight">2</style> 얻음 (턴당 2회)\n[EndBattle] [UnlockBuffAlly_2] 미만이면, 다음 효과 발동 (전투당 1회)\n- [UnlockBuffAlly_2] 얻음\n- 6 미만인 [BlessingOfIndexPrescriptAlly]가 6으로 변경됨\n- 증가한 [BlessingOfIndexPrescriptAlly] 1당 다음 턴 시작 시 [KarmaOfIndexAlly] 5 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011504].levelList[level=4].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [UnlockBuffAlly_3], [StartBattle], [Breath], [OnSucceedEvade], [EndBattle], [UnlockBuffAlly_2], [BlessingOfIndexPrescriptAlly], [KarmaOfIndexAlly]
   znaczenie tagów: [UnlockBuffAlly_3] = 해금 - III / Unlock - III; [StartBattle] = [전투 시작시] / [Combat Start]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [EndBattle] = [턴 종료 시] / [Turn End]; [UnlockBuffAlly_2] = 해금 - II / Unlock - II; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence
   EN: <style="highlight">At [UnlockBuffAlly_3], Coin Power +2</style>\n[StartBattle] Gain +2 [Breath] Count (once per turn)\n[OnSucceedEvade] Gain <style="highlight">2</style> [Breath] (2 times per turn)\n[EndBattle] At below [UnlockBuffAlly_2], activate the following effects (once per Encounter):\n- Gain [UnlockBuffAlly_2]\n- If [BlessingOfIndexPrescriptAlly] Stack is less than 6, raise the Stack to 6\n- Gain 5 [KarmaOfIndexAlly] at the start of the next turn for every [BlessingOfIndexPrescriptAlly] gained via the effect above
   PL: <style="highlight">Jeśli ma efekt [UnlockBuffAlly_3]: moc monety +2</style>\n[StartBattle] Zyskuje: [Breath] (licznik +2) (1 raz na turę)\n[OnSucceedEvade] Zyskuje: [Breath] <style="highlight">2</style> (2 razy na turę)\n[EndBattle] Jeśli odblokowanie jest niższe niż [UnlockBuffAlly_2], następujący efekt (1 raz na walkę):\n- Zyskuje: [UnlockBuffAlly_2]\n- [BlessingOfIndexPrescriptAlly] poniżej 6 zmienia się na 6\n- Za każdy punkt przyrostu efektu [BlessingOfIndexPrescriptAlly] na początku następnej tury zyskuje: [KarmaOfIndexAlly] 5
165. [Pasywka bojowa (od ulepszenia 1) — nazwa] 단말기로 전해진 지령
   źródło: Passives.json :: dataList[id=1011502].name
   limit: do 50 znaków
   EN: Prescript Delivered on a Device
   PL: Nakaz Przesłany na Urządzenie
166. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시,\n- 자신의 [UnlockBuff_Base] 단계에 따라 [IndexPrescriptYi_0]/[IndexPrescriptYi_1]/[IndexPrescriptYi_2]/[IndexPrescriptYi_3] 얻음\n- 무작위 적 1명에게 [IndexPrescriptTargetToEnemy] 부여 (집중 전투면, 부위에 부여)\n- 조작 슬롯의 자신의 기본 공격 스킬에 [IndexPrescriptTargetMarkToEnemy] 부여 (슬롯당 1개, 최대 2개 부여)\n· [UnlockBuffAlly_2] 이상이면, 스킬 3에 우선 부여 (강화된 스킬 우선)\n- 흐트러짐, 행동 불가[TabExplain], 패닉, E.G.O 침식 상태면, 위의 모든 효과와 [IndexPrescript_Base_2nd] 수행 여부가 적용되지 않음
   źródło: Passives.json :: dataList[id=1011502].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuff_Base], [IndexPrescriptYi_0], [IndexPrescriptYi_1], [IndexPrescriptYi_2], [IndexPrescriptYi_3], [IndexPrescriptTargetToEnemy], [IndexPrescriptTargetMarkToEnemy], [UnlockBuffAlly_2], [TabExplain], [IndexPrescript_Base_2nd]
   znaczenie tagów: [UnlockBuff_Base] = 해금 / Unlock; [IndexPrescriptYi_0] = 지령[단말기] I / Prescript: [Device] I; [IndexPrescriptYi_1] = 지령[단말기] II / Prescript: [Device] II; [IndexPrescriptYi_2] = 지령[단말기] III / Prescript: [Device] III; [IndexPrescriptYi_3] = 지령[단말기] IV / Prescript: [Device] IV; [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [UnlockBuffAlly_2] = 해금 - II / Unlock - II …
   EN: Turn Start:\n- Gain [IndexPrescriptYi_0] / [IndexPrescriptYi_1] / [IndexPrescriptYi_2] / [IndexPrescriptYi_3] based on [UnlockBuff_Base] stage on self\n- Inflict [IndexPrescriptTargetToEnemy] to a random enemy (in Focused Encounters, a Part)\n- Apply [IndexPrescriptTargetMarkToEnemy] to Base Attack Skills on this unit's Dashboard (1 per Slot, max 2 Skills)\n· At [UnlockBuffAlly_2]+, the effect above prioritizes Skill 3 (prioritizes empowered Skill)\n- All of the effects above and [IndexPrescript_Base_2nd] execution checks do not trigger when this unit is Staggered, Immobilized[TabExplain], in Panic, or in E.G.O Corrosion[TabExplain]
   PL: Na początku tury:\n- Zależnie od stadium efektu [UnlockBuff_Base] na sobie zyskuje: [IndexPrescriptYi_0]/[IndexPrescriptYi_1]/[IndexPrescriptYi_2]/[IndexPrescriptYi_3]\n- Nakłada na 1 losowego wroga: [IndexPrescriptTargetToEnemy] (w skupionej walce: na część)\n- Nakłada na własne podstawowe umiejętności ataku w panelu sterowania: [IndexPrescriptTargetMarkToEnemy] (1 na slot, maks. 2)\n· Od efektu [UnlockBuffAlly_2] wzwyż: najpierw na Umiejętność 3 (pierwszeństwo ma umiejętność wzmocniona)\n- W stanie przełamania, unieruchomienia[TabExplain], paniki lub Korozji E.G.O powyższe efekty i wykonanie efektu [IndexPrescript_Base_2nd] nie mają zastosowania
167. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 지령 수행 시, 정신력 회복하고 지령의 가호 얻음\n지령 실패 시, 카르마 얻음
   źródło: Passives.json :: dataList[id=1011502].summary
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Upon executing Prescript, heal SP and gain Grace of the Prescript\nUpon failing Prescript, gain Karmic Consequence
   PL: Po wykonaniu Nakazu odzyskuje Poczytalność i zyskuje Błogosławieństwo Nakazu\nPo niewykonaniu Nakazu zyskuje Karmę
168. [Pasywka bojowa (od ulepszenia 1) — nazwa] 신탁 대행자 / 해금
   źródło: Passives.json :: dataList[id=1011503].name
   limit: do 40 znaków
   EN: The Oracle's Proxy / Unlock
   PL: Pełnomocnik Wyroczni / Odblokowanie
169. [Pasywka bojowa (od ulepszenia 1) — opis] [UnlockBuffAlly_2] 미만일 때 이번 턴에 [IndexPrescript_Base_2nd]을 수행했으면,\n턴 종료 시 정신력 4 회복, [BlessingOfIndexPrescriptAlly] 1 얻음 (턴당 1회)\n- [IndexPrescript_Base_2nd] 수행 시 메인 타겟에게 [IndexPrescriptTargetToEnemy]이 있으면,\n대신 정신력 8 회복, [BlessingOfIndexPrescriptAlly] 3 얻음\n\n[UnlockBuffAlly_2]일 때 이번 턴에 [IndexPrescriptYi_2]을 수행했으면,\n턴 종료 시 정신력 4 회복 (턴당 1회)\n- [IndexPrescript_Base_2nd] 수행 시 [StackYisangSpecialSkill]가 9가 되었으면,\n대신 정신력 8 회복, [BlessingOfIndexPrescriptAlly] 3 얻음\n\n이번 턴에 [IndexPrescript_Base_2nd]을 수행하지 못했으면,\n턴 종료 시 [KarmaOfIndexAlly] 5 얻음\n- [UnlockBuffAlly_3]이면, [KarmaOfIndexAlly]를 얻지 않음\n- 전투 시작 시 [IndexPrescript_Base_2nd] 수행을 시도했으나, 전투 중에 대상을 타겟할 수 없게 되었으면, 턴 종료 시 [KarmaOfIndexAlly]를 얻지 않음 ([UnlockBuffAlly_2] 미만일 때 적용)\n\n턴 종료 시 [BlessingOfIndexPrescriptAlly]가 3/6/9이면, [UnlockBuffAlly_1]/[UnlockBuffAlly_2]/[UnlockBuffAlly_3] 얻음\n턴 시작 시 [UnlockBuffAlly_3]이면, [Shin_IndexFingerYisang] 얻음
   źródło: Passives.json :: dataList[id=1011503].desc
   limit: do 1440 znaków
   tokeny: zachowaj dokładnie: \n, [UnlockBuffAlly_2], [IndexPrescript_Base_2nd], [BlessingOfIndexPrescriptAlly], [IndexPrescriptTargetToEnemy], [IndexPrescriptYi_2], [StackYisangSpecialSkill], [KarmaOfIndexAlly], [UnlockBuffAlly_3], [UnlockBuffAlly_1], [Shin_IndexFingerYisang]
   znaczenie tagów: [UnlockBuffAlly_2] = 해금 - II / Unlock - II; [IndexPrescript_Base_2nd] = 지령 / Prescript; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target; [IndexPrescriptYi_2] = 지령[단말기] III / Prescript: [Device] III; [StackYisangSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes]; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [UnlockBuffAlly_3] = 해금 - III / Unlock - III …
   EN: Turn End: If [IndexPrescript_Base_2nd] was executed this turn at below [UnlockBuffAlly_2], heal 4 SP and gain 1 [BlessingOfIndexPrescriptAlly] (once per turn)\n- When executing [IndexPrescript_Base_2nd], if the main target has [IndexPrescriptTargetToEnemy], heal 8 SP and gain 3 [BlessingOfIndexPrescriptAlly] instead\n\nTurn End: If this unit is at [UnlockBuffAlly_2] and [IndexPrescriptYi_2] was executed this turn, heal 4 SP (once per turn)\n- When executing [IndexPrescript_Base_2nd], if [StackYisangSpecialSkill] has reached 9 Stacks, heal 8 SP and gain 3 [BlessingOfIndexPrescriptAlly] instead\n\nTurn End: If [IndexPrescript_Base_2nd] was not executed this turn, gain 5 [KarmaOfIndexAlly]\n- At [UnlockBuffAlly_3], does not gain [KarmaOfIndexAlly]\n- If this unit attempted to execute [IndexPrescript_Base_2nd] at Combat Start, but could not target the enemy during the combat phase, does not gain [KarmaOfIndexAlly] at Turn End (applies at below [UnlockBuffAlly_2])\n\nTurn End: At 3/6/9 [BlessingOfIndexPrescriptAlly], gain [UnlockBuffAlly_1]/[UnlockBuffAlly_2]/[UnlockBuffAlly_3]\nTurn Start: At [UnlockBuffAlly_3], gain [Shin_IndexFingerYisang]
   PL: Poniżej efektu [UnlockBuffAlly_2], jeśli w tej turze nastąpiło wykonanie efektu [IndexPrescript_Base_2nd]:\nna koniec tury odzyskuje 4 pkt Poczytalności i zyskuje: [BlessingOfIndexPrescriptAlly] 1 (1 raz na turę)\n- Jeśli przy wykonywaniu efektu [IndexPrescript_Base_2nd] główny cel ma efekt [IndexPrescriptTargetToEnemy]:\nzamiast tego odzyskuje 8 pkt Poczytalności i zyskuje: [BlessingOfIndexPrescriptAlly] 3\n\nPrzy efekcie [UnlockBuffAlly_2], jeśli w tej turze nastąpiło wykonanie efektu [IndexPrescriptYi_2]:\nna koniec tury odzyskuje 4 pkt Poczytalności (1 raz na turę)\n- Jeśli przy wykonywaniu efektu [IndexPrescript_Base_2nd] [StackYisangSpecialSkill] osiąga 9:\nzamiast tego odzyskuje 8 pkt Poczytalności i zyskuje: [BlessingOfIndexPrescriptAlly] 3\n\nJeśli w tej turze bez wykonania efektu [IndexPrescript_Base_2nd]:\nna koniec tury zyskuje: [KarmaOfIndexAlly] 5\n- Jeśli ma efekt [UnlockBuffAlly_3], nie zyskuje: [KarmaOfIndexAlly]\n- Jeśli na początku walki nastąpiła próba wykonania efektu [IndexPrescript_Base_2nd], lecz w trakcie walki cel przestał być możliwy do namierzenia, na koniec tury nie zyskuje: [KarmaOfIndexAlly] (dotyczy stanu poniżej [UnlockBuffAlly_2])\n\nJeśli na koniec tury [BlessingOfIndexPrescriptAlly] wynosi 3/6/9, zyskuje: [UnlockBuffAlly_1]/[UnlockBuffAlly_2]/[UnlockBuffAlly_3]\nJeśli na początku tury ma efekt [UnlockBuffAlly_3], zyskuje: [Shin_IndexFingerYisang]
170. [Pasywka bojowa (od ulepszenia 1) — nazwa] 검지 아비
   źródło: Passives.json :: dataList[id=1011504].name
   limit: do 40 znaków
   EN: The Index Nursefather
   PL: Ojciec Wskaziciela
171. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지에 첫 등장 시, [BurningWoundYisangMask] 얻음\n- 이 효과를 보유 중일 때 이번 전투에서 처음으로 흐트러지면,\n턴 종료 시 흐트러짐을 해제(강제 흐트러짐 제외)하고\n[BurningWoundYisangMask]이 [BurningWoundYisang]로 변경됨\n\n검지 대행자 - <noparse>개화</noparse> E.G.O::대행 돈키호테가 자신과 함께 전장에 있으면, 돈키호테에게 [SatisfyingEsteemNeeds] 부여
   źródło: Passives.json :: dataList[id=1011504].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [BurningWoundYisangMask], [BurningWoundYisang], [SatisfyingEsteemNeeds]
   znaczenie tagów: [BurningWoundYisangMask] = 상처를 가린 가면 / Wound-casing Mask; [BurningWoundYisang] = 이글거리는 상처 / Sizzling Wound; [SatisfyingEsteemNeeds] = 인정 욕구 충족 / Desire for Acknowledgement Sated
   EN: Upon entering the Encounter for the first time, gain [BurningWoundYisangMask]\n- Turn End: If this unit was Staggered for the first time in this Encounter while under this effect, recover from Stagger (excluding forced Stagger) and convert [BurningWoundYisangMask] to [BurningWoundYisang]\n\nApply [SatisfyingEsteemNeeds] to The Index Proxy - Effloresced E.G.O::Procuration Don Quixote when both units are on the field
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [BurningWoundYisangMask]\n- Gdy z tym efektem po raz pierwszy w tej walce nastąpi przełamanie,\nna koniec tury przełamanie znika (poza wymuszonym),\na [BurningWoundYisangMask] przechodzi w nowy efekt: [BurningWoundYisang]\n\nJeśli na polu walki razem z tą jednostką jest Don Quixote (Pełnomocnik Wskaziciela - <noparse>Rozkwitłe</noparse> E.G.O::Pełnomocnictwo), nakłada na Don Quixote: [SatisfyingEsteemNeeds]
172. [Pasywka bojowa (od ulepszenia 1) — nazwa] 신탁 단말기 [카두세우스]
   źródło: Passives.json :: dataList[id=1011505].name
   limit: do 40 znaków
   EN: Oracle Device [Caduceus]
   PL: Urządzenie wyroczni [Kaduceusz]
173. [Pasywka bojowa (od ulepszenia 1) — opis] 기본 공격 스킬의 코인마다 무기가 무작위로 정해져 특수한 효과가 적용됨\n- [YisangWeapon01Hatchet]\n- [YisangWeapon02Stiletto]\n- [YisangWeapon03Greatsword]\n- [YisangWeapon04Rapier]\n- [YisangWeapon05Sledgehammer]\n- [YisangWeapon06Ultragreatsword]\n- [YisangWeapon07Lance]\n- [YisangWeapon08Chain]\n- [YisangWeapon09Scythe]\n\n[IndexPrescriptTargetMarkToEnemy] 스킬 사용 시, [StackYisangSpecialSkill] 1 얻음
   źródło: Passives.json :: dataList[id=1011505].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n, [YisangWeapon01Hatchet], [YisangWeapon02Stiletto], [YisangWeapon03Greatsword], [YisangWeapon04Rapier], [YisangWeapon05Sledgehammer], [YisangWeapon06Ultragreatsword], [YisangWeapon07Lance], [YisangWeapon08Chain], [YisangWeapon09Scythe], [IndexPrescriptTargetMarkToEnemy], [StackYisangSpecialSkill]
   znaczenie tagów: [YisangWeapon01Hatchet] = 손도끼로 갈비뼈를 찍어 내릴 때는… / When hacking through the ribs with a hatchet...; [YisangWeapon02Stiletto] = 스틸레토로 허파를 꿰뚫을 때는… / When penetrating the lungs with a stiletto...; [YisangWeapon03Greatsword] = 바스타드 소드로 어깨와 머리를 짓이길 때는… / When cleaving through the shoulder and the skull with a bastard sword...; [YisangWeapon04Rapier] = 레이피어로 몸에 10개 이상의 구멍을 내야할 때는… / When punching 10 or more holes in the torso with a rapier...; [YisangWeapon05Sledgehammer] = 망치로 뒤통수를 으깨야 할 때는… / When caving in the back of the skull with a hammer...; [YisangWeapon06Ultragreatsword] = 커다란 검으로 몸통을 갈라야 할 때는… / When rending the body with a great sword...; [YisangWeapon07Lance] = 랜스로 20인치의 구멍을 내야 할 때는… / When boring a 20-inch hole with a lance...; [YisangWeapon08Chain] = 채찍으로 살점을 만 갈래 떼어내야 할 때는… / When ripping the flesh to ten thousand strips with a whip... …
   EN: A random weapon is assigned to every Coin for Base Attack Skills. Each weapon has a unique effect.\n- [YisangWeapon01Hatchet]\n- [YisangWeapon02Stiletto]\n- [YisangWeapon03Greatsword]\n- [YisangWeapon04Rapier]\n- [YisangWeapon05Sledgehammer]\n- [YisangWeapon06Ultragreatsword]\n- [YisangWeapon07Lance]\n- [YisangWeapon08Chain]\n- [YisangWeapon09Scythe]\n\nGain 1 [StackYisangSpecialSkill] when using Skills with [IndexPrescriptTargetMarkToEnemy]
   PL: Każda moneta podstawowych umiejętności ataku dostaje losową broń ze specjalnym efektem\n- [YisangWeapon01Hatchet]\n- [YisangWeapon02Stiletto]\n- [YisangWeapon03Greatsword]\n- [YisangWeapon04Rapier]\n- [YisangWeapon05Sledgehammer]\n- [YisangWeapon06Ultragreatsword]\n- [YisangWeapon07Lance]\n- [YisangWeapon08Chain]\n- [YisangWeapon09Scythe]\n\nPrzy użyciu umiejętności z efektem [IndexPrescriptTargetMarkToEnemy] zyskuje: [StackYisangSpecialSkill] 1
174. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 무기가 무작위로 정해짐\n‘Furioso-Replica’ 사용 시 특수 효과 얻음
   źródło: Passives.json :: dataList[id=1011505].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A random weapon is assigned\nGain special effect when using "Furioso-Replica"
   PL: Broń jest losowa\nPo użyciu ‘Furioso-Replica’ zyskuje efekt specjalny
175. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Glut., posiadane 1× Gloom, posiadane 1× Pride) — nazwa] 모조된 삶
   źródło: Passives.json :: dataList[id=1011501].name
   limit: do 40 znaków
   EN: Imitation of a Life
   PL: Imitacja Życia
176. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Glut., posiadane 1× Gloom, posiadane 1× Pride) — opis] 자신의 [BlessingOfIndexPrescriptAlly] 1당 [IndexPrescriptTargetMarkToEnemy] 스킬 피해량 +2% (최대 16%)\n - [BlessingOfIndexPrescriptAlly]가 9일 경우, 대신 기본 스킬의 피해량 +20%\n\n기본 공격 스킬의 [SuperCoin] 적중 시, [StackYisangSpecialSkill] 1 얻음\n- 공격 종료 시, 남은 [SuperCoin] 수만큼 [StackYisangSpecialSkill] 얻음
   źródło: Passives.json :: dataList[id=1011501].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [BlessingOfIndexPrescriptAlly], [IndexPrescriptTargetMarkToEnemy], [SuperCoin], [StackYisangSpecialSkill]
   znaczenie tagów: [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [StackYisangSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes]
   EN: Deal +2% damage with Skills marked with [IndexPrescriptTargetMarkToEnemy] for every [BlessingOfIndexPrescriptAlly] on self (max 16%)\n- At 9 [BlessingOfIndexPrescriptAlly], deal +20% damage with Base Skills instead\n\nOn Hit with Base Attack Skill's [SuperCoin]s, gain 1 [StackYisangSpecialSkill]\n- Attack End: Gain [StackYisangSpecialSkill] equal to (# of remaining [SuperCoin]s)
   PL: Obrażenia umiejętności z efektem [IndexPrescriptTargetMarkToEnemy] +2% za każdy punkt własnego efektu [BlessingOfIndexPrescriptAlly] (maks. 16%)\n - Jeśli [BlessingOfIndexPrescriptAlly] wynosi 9: zamiast tego obrażenia umiejętności podstawowych +20%\n\nGdy [SuperCoin] podstawowej umiejętności ataku trafia, zyskuje: [StackYisangSpecialSkill] 1\n- Po ataku zyskuje: [StackYisangSpecialSkill] (wartość: liczba pozostałych monet z efektem [SuperCoin])
177. [Pasywka bojowa (od ulepszenia 2, posiadane 1× Glut., posiadane 1× Gloom, posiadane 1× Pride) — podsumowanie] 지령 표식이 새겨진 스킬이면,\n지령의 가호에 비례하여 피해량이 증가\n적중 시 정신력 회복\n조건 만족 시, [StackYisangSpecialSkill] 얻음
   źródło: Passives.json :: dataList[id=1011501].summary
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [StackYisangSpecialSkill]
   znaczenie tagów: [StackYisangSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes]
   EN: Deal more damage with Skills marked with Mark of the Prescript based on Grace of the Prescript on self\nOn Hit: Heal SP\nGain [StackYisangSpecialSkill] when certain conditions are met
   PL: Umiejętność ze Znakiem Nakazu:\nobrażenia rosną wraz z Błogosławieństwem Nakazu\nPrzy trafieniu odzyskuje Poczytalność\nPo spełnieniu warunku zyskuje: [StackYisangSpecialSkill]
178. [Pasywka bojowa (od ulepszenia 3) — nazwa] 신탁 단말기 [카두세우스]
   źródło: Passives.json :: dataList[id=1011506].name
   (powtórzenie elementu 172 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Pasywka bojowa (od ulepszenia 3) — opis] 기본 공격 스킬의 코인마다 무기가 무작위로 정해져 특수한 효과가 적용됨\n- [YisangWeapon01Hatchet]\n- [YisangWeapon02Stiletto]\n- [YisangWeapon03Greatsword]\n- [YisangWeapon04Rapier]\n- [YisangWeapon05Sledgehammer]\n- [YisangWeapon06Ultragreatsword]\n- [YisangWeapon07Lance]\n- [YisangWeapon08Chain]\n- [YisangWeapon09Scythe]\n\n[IndexPrescriptTargetMarkToEnemy] 스킬 사용 시, [StackYisangSpecialSkill] 1 얻음\n\n<style="highlight">이번 전투에서 ‘Furioso-Replica’를 처음 사용하였다면,\n해당 턴 종료 시 [BurningWoundYisangMask]이 [BurningWoundYisang]로 변경됨\n\n턴 시작 시 [BurningWoundYisang]를 보유 중일 때,\n조작 슬롯에 ‘Furioso-Replica’가 있으면 [BlackNightmareYisang] 얻음</style>
   źródło: Passives.json :: dataList[id=1011506].desc
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [YisangWeapon01Hatchet], [YisangWeapon02Stiletto], [YisangWeapon03Greatsword], [YisangWeapon04Rapier], [YisangWeapon05Sledgehammer], [YisangWeapon06Ultragreatsword], [YisangWeapon07Lance], [YisangWeapon08Chain], [YisangWeapon09Scythe], [IndexPrescriptTargetMarkToEnemy], [StackYisangSpecialSkill], [BurningWoundYisangMask], [BurningWoundYisang], [BlackNightmareYisang]
   znaczenie tagów: [YisangWeapon01Hatchet] = 손도끼로 갈비뼈를 찍어 내릴 때는… / When hacking through the ribs with a hatchet...; [YisangWeapon02Stiletto] = 스틸레토로 허파를 꿰뚫을 때는… / When penetrating the lungs with a stiletto...; [YisangWeapon03Greatsword] = 바스타드 소드로 어깨와 머리를 짓이길 때는… / When cleaving through the shoulder and the skull with a bastard sword...; [YisangWeapon04Rapier] = 레이피어로 몸에 10개 이상의 구멍을 내야할 때는… / When punching 10 or more holes in the torso with a rapier...; [YisangWeapon05Sledgehammer] = 망치로 뒤통수를 으깨야 할 때는… / When caving in the back of the skull with a hammer...; [YisangWeapon06Ultragreatsword] = 커다란 검으로 몸통을 갈라야 할 때는… / When rending the body with a great sword...; [YisangWeapon07Lance] = 랜스로 20인치의 구멍을 내야 할 때는… / When boring a 20-inch hole with a lance...; [YisangWeapon08Chain] = 채찍으로 살점을 만 갈래 떼어내야 할 때는… / When ripping the flesh to ten thousand strips with a whip... …
   EN: A random weapon is assigned to every Coin for Base Attack Skills. Each weapon has a unique effect.\n- [YisangWeapon01Hatchet]\n- [YisangWeapon02Stiletto]\n- [YisangWeapon03Greatsword]\n- [YisangWeapon04Rapier]\n- [YisangWeapon05Sledgehammer]\n- [YisangWeapon06Ultragreatsword]\n- [YisangWeapon07Lance]\n- [YisangWeapon08Chain]\n- [YisangWeapon09Scythe]\n\nGain 1 [StackYisangSpecialSkill] when using Skills with [IndexPrescriptTargetMarkToEnemy]\n\n<style="highlight">Convert [BurningWoundYisangMask] to [BurningWoundYisang] at the end of the turn this unit used "Furioso-Replica" for the first time in this Encounter\n\nTurn Start: If this unit has [BurningWoundYisang] and has "Furioso-Replica" on the Dashboard, gain [BlackNightmareYisang]</style>
   PL: Każda moneta podstawowych umiejętności ataku dostaje losową broń ze specjalnym efektem\n- [YisangWeapon01Hatchet]\n- [YisangWeapon02Stiletto]\n- [YisangWeapon03Greatsword]\n- [YisangWeapon04Rapier]\n- [YisangWeapon05Sledgehammer]\n- [YisangWeapon06Ultragreatsword]\n- [YisangWeapon07Lance]\n- [YisangWeapon08Chain]\n- [YisangWeapon09Scythe]\n\nPrzy użyciu umiejętności z efektem [IndexPrescriptTargetMarkToEnemy] zyskuje: [StackYisangSpecialSkill] 1\n\n<style="highlight">Jeśli w tej walce po raz pierwszy następuje użycie ‘Furioso-Replica’,\nna koniec tej tury [BurningWoundYisangMask] przechodzi w nowy efekt: [BurningWoundYisang]\n\nJeśli na początku tury ma efekt [BurningWoundYisang],\na w panelu sterowania jest ‘Furioso-Replica’, zyskuje: [BlackNightmareYisang]</style>
180. [Pasywka bojowa (od ulepszenia 3) — podsumowanie] 무기가 무작위로 정해짐\n‘Furioso-Replica’ 사용 시 특수 효과 얻음
   źródło: Passives.json :: dataList[id=1011506].summary
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Pasywka bojowa (od ulepszenia 3, posiadane 1× Glut., posiadane 1× Gloom, posiadane 1× Pride) — nazwa] 모조된 삶
   źródło: Passives.json :: dataList[id=1011511].name
   (powtórzenie elementu 175 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
182. [Pasywka bojowa (od ulepszenia 3, posiadane 1× Glut., posiadane 1× Gloom, posiadane 1× Pride) — opis] 자신의 [BlessingOfIndexPrescriptAlly] 1당 [IndexPrescriptTargetMarkToEnemy] 스킬 피해량 +2% (최대 16%)\n - [BlessingOfIndexPrescriptAlly]가 9일 경우, 대신 기본 스킬의 피해량 +20%\n\n기본 공격 스킬의 [SuperCoin] 적중 시, [StackYisangSpecialSkill] 1 얻음\n- 공격 종료 시, 남은 [SuperCoin] 수만큼 [StackYisangSpecialSkill] 얻음\n<style="highlight">- ‘Furioso-Replica’ 공격 종료 시, 해당 스킬의 (남은 [SuperCoin] 수/2)만큼 다음 턴에 [StackYisangSpecialSkill] 얻음 (소수점 버림)</style>\n\n<style="highlight">턴 종료 시 이번 턴에 [StackYisangSpecialSkill]가 증가하여 9가 되었을 때,\n다음 턴 시작 시 조작 슬롯에 스킬 3이 없으면, 기본 스킬 하나를 스킬 3으로 변경 (가장 왼쪽 슬롯의 아래 스킬 우선)</style>
   źródło: Passives.json :: dataList[id=1011511].desc
   limit: do 970 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BlessingOfIndexPrescriptAlly], [IndexPrescriptTargetMarkToEnemy], [SuperCoin], [StackYisangSpecialSkill]
   znaczenie tagów: [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [IndexPrescriptTargetMarkToEnemy] = 지령 표식 / Mark of the Prescript; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [StackYisangSpecialSkill] = 대행 [헤르메스] / Procuration [Hermes]
   EN: Deal +2% damage with Skills marked with [IndexPrescriptTargetMarkToEnemy] for every [BlessingOfIndexPrescriptAlly] on self (max 16%)\n- At 9 [BlessingOfIndexPrescriptAlly], deal +20% damage with Base Skills instead\n\nOn Hit with Base Attack Skill's [SuperCoin]s, gain 1 [StackYisangSpecialSkill]\n- Attack End: Gain [StackYisangSpecialSkill] equal to (# of remaining [SuperCoin]s)\n<style="highlight">- "Furioso-Replica" Attack End: Gain [StackYisangSpecialSkill] next turn equal to (# of this Skill's remaining [SuperCoin]s / 2) (rounded down)</style>\n\n<style="highlight">If [StackYisangSpecialSkill] reached 9 Stacks this turn at Turn End, and if this unit does not have a Skill 3 on the Dashboard at the start of the next turn, convert a Base Skill to Skill 3 (prioritizes the Skill on the leftmost Slot's bottom row)</style>
   PL: Obrażenia umiejętności z efektem [IndexPrescriptTargetMarkToEnemy] +2% za każdy punkt własnego efektu [BlessingOfIndexPrescriptAlly] (maks. 16%)\n - Jeśli [BlessingOfIndexPrescriptAlly] wynosi 9: zamiast tego obrażenia umiejętności podstawowych +20%\n\nGdy [SuperCoin] podstawowej umiejętności ataku trafia, zyskuje: [StackYisangSpecialSkill] 1\n- Po ataku zyskuje: [StackYisangSpecialSkill] (wartość: liczba pozostałych monet z efektem [SuperCoin])\n<style="highlight">- Po ataku ‘Furioso-Replica’ zyskuje na następną turę: [StackYisangSpecialSkill] (wartość: liczba pozostałych monet z efektem [SuperCoin] tej umiejętności / 2) (z zaokrągleniem w dół)</style>\n\n<style="highlight">Jeśli na koniec tury [StackYisangSpecialSkill] rośnie w tej turze do 9,\na na początku następnej tury w panelu sterowania nie ma Umiejętności 3: 1 umiejętność podstawowa zmienia się w Umiejętność 3 (najpierw dolna w slocie najbardziej po lewej)</style>
183. [Pasywka bojowa (od ulepszenia 3, posiadane 1× Glut., posiadane 1× Gloom, posiadane 1× Pride) — podsumowanie] 지령 표식이 새겨진 스킬이면,\n지령의 가호에 비례하여 피해량이 증가\n적중 시 정신력 회복\n조건 만족 시, [StackYisangSpecialSkill] 얻음
   źródło: Passives.json :: dataList[id=1011511].summary
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Pasywka wsparcia (od ulepszenia 3, posiadane 1× Glut., posiadane 1× Gloom, posiadane 1× Pride) — nazwa] 신의 가호
   źródło: Passives.json :: dataList[id=1011521].name
   limit: do 40 znaków
   EN: Grace of God
   PL: Boska Łaska
185. [Pasywka wsparcia (od ulepszenia 3, posiadane 1× Glut., posiadane 1× Gloom, posiadane 1× Pride) — opis] 이번 턴에 아군이 적에게 처음으로 사용한 참격, 관통, 타격 기본 공격 스킬의 피해량이 각각 +5%\n- 효과가 적용된 스킬이 검지 소속 인격의 스킬이면, 대신 +10%\n- 공격 시작 전 기준으로 적용됨
   źródło: Passives.json :: dataList[id=1011521].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Deal +5% damage with Slash, Pierce, and Blunt Base Attack Skills that are used for the first time by any ally each turn (once per type across all allies)\n- The Index Identities deal +10% damage instead\n- This effect's application is determined Before Attack
   PL: Obrażenia pierwszej w tej turze podstawowej umiejętności ataku typu Cięcie, Przebicie i Uderzenie użytej przez sojuszników na wrogu: po +5%\n- Jeśli to umiejętność Tożsamości Wskaziciela: zamiast tego +10%\n- Liczone przed atakiem
186. [Pasywka wsparcia (od ulepszenia 3, posiadane 1× Glut., posiadane 1× Gloom, posiadane 1× Pride) — podsumowanie] 이번 턴에 처음 사용한, 참격, 관통, 타격 스킬 피해량 증가
   źródło: Passives.json :: dataList[id=1011521].summary
   limit: do 120 znaków
   EN: Deal more damage with Slash, Pierce, and Blunt Skills used for the first time this turn
   PL: Więcej obrażeń od pierwszych w turze umiejętności typu Cięcie, Przebicie, Uderzenie
187. [Kwestia głosowa [get_10115_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=get_10115_1].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Kwestia głosowa [get_10115_1] (Identity Acquisition)] 선택하는 삶보다는 선택받는 삶… <color=#50acff><size=60%><i>(비프음)</i></size></color> 후. 딸도… 이 삶의 유쾌함을 느낄 수 있었으면 좋겠소만.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=get_10115_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>
   EN: A life wherein one is granted not choices to make, but instead, choices made... <color=#50acff><size=60%><i>*beep*</i></size></color> Hah. Would that my darling daughter, too, could have felt the mirth that colors such a life.
   PL: Życie, w którym nie wybiera się, lecz jest się wybieranym… <color=#50acff><size=60%><i>(pik)</i></size></color> Hm. Oby i córeczka mogła poczuć, jak radosne jest takie życie.
189. [Kwestia głosowa [lobby_morning_10115_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=lobby_morning_10115_1].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Kwestia głosowa [lobby_morning_10115_1] (Morning Greeting)] 새벽 공기가 흩어지기 시작하는 시간. 나는 이런 때야말로 책자를 펼치고 싶어지오. 딸아이가 돌아오면 읽어줄 갈래 하나 하나에 책갈피를 꽂고, 넘어가지 않을 결말 앞에 가름끈을 놓으며.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=lobby_morning_10115_1].dlg
   limit: do 410 znaków
   EN: When the dawn's cold exhale begins, my predilection compels me to reach for a volume and trace its paper paths. I plant bookmarks between pages that I might read their passages to my darling daughter once she comes home. The lone ribbon marker fastened on the spine—that, I let rest as our roadblock to the tale's end.
   PL: Pora, gdy rozwiewa się świtowe powietrze. Właśnie wtedy mam ochotę otworzyć książkę. Wkładam zakładki przy każdym rozgałęzieniu, które przeczytam córeczce, gdy wróci, a przed zakończeniem, do którego nie przejdziemy, kładę wstążkę.
191. [Kwestia głosowa [lobby_noon_10115_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=lobby_noon_10115_1].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Kwestia głosowa [lobby_noon_10115_1] (Afternoon Greeting)] 거울이 책장같으면 한장 넘겨서 맞섰던 계절을 만나련만, 지져진 이 얼굴은 따스한 볕 아래서도 아려오지 않는 날이 없으니.\n아니… 오히려 좋소. 오롯이 그 책장 앞에 서서 나와 딸아이의 흔적을 반추할 수 있으니.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=lobby_noon_10115_1].dlg
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Were mirrors to resemble the pages of a book, I would need but turn a single page to find the season that I had once resisted. Yet my visage, seared and scorched, permits me not a day of reprieve from pain—oh, how it aches even under the gentlest sun.\nNo... perhaps it is better thus, for I may peer into the reflection cast upon that page and retrace the faint footprints of daughter of mine and me.
   PL: Gdyby lustro było jak karta książki, przewróciłbym jedną i spotkał porę roku, której stawiałem czoło, lecz ta przypalona twarz nie ma dnia, by nie piekła, nawet w ciepłym słońcu.\nNie… tak nawet lepiej. Mogę stanąć przed tą kartą i w spokoju rozpamiętywać ślady moje i córeczki.
193. [Kwestia głosowa [lobby_night_10115_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=lobby_night_10115_1].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Kwestia głosowa [lobby_night_10115_1] (Evening Greeting)] 이 깊은 밤에 무슨 일이시오, 돈… <color=#50acff><size=60%><i>(비프음)</i></size></color> 음… 핫. 그대. 이 아비된 사람과, 밤산책이 하고 싶었던 모양이로구료.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=lobby_night_10115_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>
   EN: What circumstance could have bidden you to come here at so profound an hour of night, Don...? <color=#50acff><size=60%><i>*beep*</i></size></color> Hmm... Ah. I see. You were seeking to stroll beneath the night sky alongside your Nursefather.
   PL: Cóż cię sprowadza o tak głębokiej nocy, Don… <color=#50acff><size=60%><i>(pik)</i></size></color> Hm… Ha. Ty. Zda się, że chciałaś przejść się nocą z tym, który jest ci ojcem.
195. [Kwestia głosowa [smalltalk_10115_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=smalltalk_10115_1].desc
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Kwestia głosowa [smalltalk_10115_1] (Chatter #1)] 이곳은… 거미들이 사는 집이오. 그러니 필연… <color=#50acff><size=60%><i>(비프음)</i></size></color> 먹이들이 몰려들기 마련이지. 집 밖을 나설 필요도 없고, 하루를 굶주릴 필요도 없소.\n이런 편리한 삶의 바깥으로 나가야 할 이유가… 내게 있을지.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=smalltalk_10115_1].dlg
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>, \n
   EN: This place... is a nest woven for Spiders. Thus, by the geometry of inevitability... <color=#50acff><size=60%><i>*beep*</i></size></color> it is only natural that the prey will flock here into its invisible webs to nourish it. Here in this den, Spiders need not depart to hunt, nor endure the days unfed.\nWhat reason do I have... to ascertain whether I am in any need to leave behind a life so convenient?
   PL: To miejsce… to dom, w którym żyją pająki. Toteż nieuchronnie… <color=#50acff><size=60%><i>(pik)</i></size></color> zlatuje się tu zdobycz. Nie trzeba wychodzić z domu ani głodować choćby dzień.\nCzyż mam jakikolwiek powód… by wychodzić poza tak wygodne życie?
197. [Kwestia głosowa [smalltalk_10115_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=smalltalk_10115_2].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Kwestia głosowa [smalltalk_10115_2] (Chatter #2)] 그 아이는 말이오. 흠… 굉장히 뛰어난 자질을 가졌었소. 특히나 시간에 대한 감각과 적성이 탁월했지. 우리들이 시간금고에 나선이 박힌 사루를 넣어두었다가, 숙제를 전부 마치고 왔을 때… 다시 꺼낸 사루의 나선을 뽑을 때 보였던 눈빛이 기억에 남구료. 그러고선 어느 아비도 모르게 시간금고에 드나들며 써먹다니… 퍽 영특했다 생각하지 않는가. 안타깝게도 영특한 '아이'였을 뿐이었지만…
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=smalltalk_10115_2].dlg
   limit: do 820 znaków
   tokeny: zachowaj dokładnie: \n
   EN: That child, you see... Hm. She was possessed of a most extraordinary remarkability. Her aptitude, her ability to sense the currents of time stood apart above all.\nUpon returning from her "homework," she observed us removing a spiral-impaled Saru from the Time Vault—and I spied a most curious glint in her gaze. And indeed, the glint was the spark of wit, the realization that she may slink in and out of the Time Vault in the narrow interstices of the Nursefathers' vigilance. You would concede that such shrewdness is nothing short of a testament to her brilliance.\nAlas, to her detriment... a child's brilliant wit is still that of a mere "child."
   PL: To dziecko, rzec trzeba… hm, miało wyjątkowe przymioty. Zwłaszcza poczucie czasu i talent do niego były niezwykłe. Pamiętam jej spojrzenie, gdy wróciła z odrobionymi lekcjami, a my wyciągaliśmy spiralę z Saru, którego trzymaliśmy przebitego w sejfie czasowym. A potem bez wiedzy któregokolwiek z Ojców korzystała z sejfu czasowego… Czyż to nie było bystre? Szkoda tylko, że było to zaledwie bystre ‘dziecko’…
199. [Kwestia głosowa [smalltalk_10115_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=smalltalk_10115_3].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Kwestia głosowa [smalltalk_10115_3] (Chatter #3)] 나의 삶은… 나선과도 같소. 끝을 향해 언제고 꿰뚫어 나아가지만, 점점 그 속도는 느려져서 결국엔 기필코 끝에 도달하지 못하는… 딸아이도 같소. 분쇄기, 혹은 소각기… 혹은 구렁텅이 속의 거미줄. 그러한 것들을 만들어 내기 위해 딸아이를 나선 위에, 그리고 또 나의 삶을 나선 위에 세웠지. 멀찍이 보면… 나열되고 엉킨 그 모습들이 나선과 다를 바가 없으니, 이만한 증거가 또 없겠구료. <color=#50acff><size=60%><i>(비프음)</i></size></color> …자, 들었는가. 이 '유쾌'가 내내 끝낼 줄을 모르는 모습을.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=smalltalk_10115_3].dlg
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>
   EN: This life of mine... may be likened to a spiral in motion. Ever pressing toward its conclusion, yet ever slowing its pace—and thus condemned to never meet its endpoint. So it is with my darling daughter. A grinding machine, an incinerator... or a spiderweb within a pit—for the creation of these things have I placed both my daughter and this life of mine on the spiral. Observed from afar, the cavalcade and entanglement of us are no different in form from the very spiral we stand upon... a veritable proof of the metaphor's veracity. <color=#50acff><size=60%><i>*beep*</i></size></color> There. You heard it too, I trust—how this "mirth" declines the ending.
   PL: Moje życie… jest jak spirala. Wciąż przebija się naprzód, ku końcowi, lecz coraz wolniej, aż w końcu nigdy go nie osiąga… Z córeczką jest tak samo. Młynek, piec… albo pajęczyna w otchłani. Aby to wszystko stworzyć, postawiłem córeczkę na spirali, a i swoje życie na spirali. Z daleka… te ustawione rzędem i splątane postaci nie różnią się od spirali, lepszego dowodu nie trzeba. <color=#50acff><size=60%><i>(pik)</i></size></color> …No proszę, słyszałeś? Jak ta ‘radość’ wcale nie chce się skończyć.
201. [Kwestia głosowa [smalltalk_10115_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=smalltalk_10115_4].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Kwestia głosowa [smalltalk_10115_4] (Post-Uptie Chat 1)] 어디, 이번에는. <color=#50acff><size=60%><i>(비프음)</i></size></color> 바스타드 소드인가. 음, 그리고 이어지는 건… <color=#50acff><size=60%><i>(비프음)</i></size></color> 대낫. 오늘도 지령다운… 고결한 무기 선구안이구료.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=smalltalk_10115_4].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>
   EN: This time, it would appear to be... <color=#50acff><size=60%><i>*beep*</i></size></color> a bastard sword. Mm, and following thereafter... <color=#50acff><size=60%><i>*beep*</i></size></color> a scythe. Today, as ever, the Prescript demonstrates... a most noble taste in its choice of weaponry.
   PL: Zobaczmy, tym razem. <color=#50acff><size=60%><i>(pik)</i></size></color> Miecz półtoraręczny. Hm, a dalej… <color=#50acff><size=60%><i>(pik)</i></size></color> wielka kosa. I dziś Nakaz wykazuje się… szlachetnym gustem w doborze broni.
203. [Kwestia głosowa [smalltalk_10115_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=smalltalk_10115_5].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Kwestia głosowa [smalltalk_10115_5] (Post-Uptie Chat 2)] 이 도시는 낮이든, 밤이든… 언제 바라보아도 비에 젖은듯 보얗게 흐리기만 하오. 그러니 내겐, 우산이 필요하지 않소. 반대로 화창할 때에도 양산은 필요가 없겠소.\n지령이 내어주는 것을 내가 잡아 휘두르면 될 뿐이니… 나는 내내 눈 앞이 보얗더라도 문제가 없을 것이오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=smalltalk_10115_5].dlg
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: By day as by night, this City... shows itself only as a pale blur, as though the rain has washed its silhouette white. And so I am spared the need for an umbrella; nor would a parasol serve me come the sunshine of fine weather.\nI have only to wield that which the Prescript has graced me and brandish it... Even if the world as my sight beholds it should be ever drowned in white, I shall not be troubled.
   PL: To Miasto, za dnia czy nocą… kiedy tylko na nie spojrzeć, jest blade i zamglone, jakby przemokło od deszczu. Toteż nie potrzebuję parasola. I nie trzeba mi parasolki, gdy świeci słońce.\nWystarczy, że chwycę i będę wywijał tym, co da mi Nakaz… Choćby przed oczami wciąż wisiała biała mgła, nie sprawi mi to kłopotu.
205. [Kwestia głosowa [neglect_10115_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=neglect_10115_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Kwestia głosowa [neglect_10115_1] (Idle)] …그러자 나비는 훨훨 날아가며 말했지. '기어이 절망해, 하늘을 봐도 더 이상 동하지 않는 마음을 가지는 것. 그것이 자유로워지는… 유일한 방법이야.' 라고.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=neglect_10115_1].dlg
   limit: do 310 znaków
   EN: ... Flying off into the distance, the butterfly answered thus: "Let despair take hold at long last, and close your heart to the beautiful sky above until it ceases to stir any feelings. That is the only way... to be truly free of the web."
   PL: …A wtedy motyl odleciał, mówiąc: ‘Wpaść wreszcie w rozpacz i mieć serce, którego nie poruszy już widok nieba. To jedyny sposób… by stać się wolnym.’
207. [Kwestia głosowa [gacksung_10115_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=gacksung_10115_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [Kwestia głosowa [gacksung_10115_1] (Uptying)] <color=#50acff><size=60%><i>(비프음)</i></size></color> 심장으로 창을 찔러, 거꾸로 매달고. <color=#50acff><size=60%><i>(비프음)</i></size></color> 검으로 마구 쪼아, 뜯어 먹어라…\n<color=#50acff><size=60%><i>(비프음)</i></size></color> …원망할 필요는 없소. 금방의 죽음 또한… 지령에게 선택받은 것일테니.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=gacksung_10115_1].dlg
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>, \n
   EN: <color=#50acff><size=60%><i>*beep*</i></size></color> "Lance the heart and hang upside-down."\n<color=#50acff><size=60%><i>*beep*</i></size></color> "Peck away with a sword and gnaw."\n<color=#50acff><size=60%><i>*beep*</i></size></color> ... There is no cause for you to harbor resentment. Your death... must itself have been ordained by the Prescript's pleasure.
   PL: <color=#50acff><size=60%><i>(pik)</i></size></color> Przebij serce włócznią, powieś głową w dół. <color=#50acff><size=60%><i>(pik)</i></size></color> Dziob mieczem, obgryzaj…\n<color=#50acff><size=60%><i>(pik)</i></size></color> …Nie żal się. I ta rychła śmierć… to wybór Nakazu.
209. [Kwestia głosowa [formation_10115_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=formation_10115_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Kwestia głosowa [formation_10115_1] (Deployment)] <color=#50acff><size=60%><i>(비프음)</i></size></color> 대상 확인했소, 시작하지.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=formation_10115_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>
   EN: <color=#50acff><size=60%><i>*beep*</i></size></color> I have confirmed the target. Let us get started.
   PL: <color=#50acff><size=60%><i>(pik)</i></size></color> Cel potwierdzony, zaczynajmy.
211. [Kwestia głosowa [battleentry_10115_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battleentry_10115_1].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Kwestia głosowa [battleentry_10115_1] (Stage Entry)] <color=#50acff><size=60%><i>(비프음)</i></size></color> …이번에 읽어줄 동화책은 이것으로.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battleentry_10115_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>
   EN: <color=#50acff><size=60%><i>*beep*</i></size></color> ... Thus it is decided, the storybook for today's reading.
   PL: <color=#50acff><size=60%><i>(pik)</i></size></color> …Dziś czytamy tę bajkę.
213. [Kwestia głosowa [battle_select_10115_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_select_10115_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [Kwestia głosowa [battle_select_10115_1] (Viewed in Battle)] 아직… '얼음'일 뿐인가 보구료.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_select_10115_1].dlg
   limit: do 120 znaków
   EN: It would seem... that I am "frozen" still.
   PL: Zda się, że wciąż jestem… ‘zamrożony’.
215. [Kwestia głosowa [battle_endcommand_10115_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_endcommand_10115_1].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Kwestia głosowa [battle_endcommand_10115_1] (Commencing Attack)] 그대는 어디까지 각오했을지.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_endcommand_10115_1].dlg
   limit: do 120 znaków
   EN: How far, I wonder, are you resolved to go?
   PL: Na ile jesteś gotów?
217. [Kwestia głosowa [battle_enemy_break_10115_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_enemy_break_10115_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Kwestia głosowa [battle_enemy_break_10115_1] (Enemy Stagger)] 그 슬픈 눈빛, 퍽 좋구료.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_enemy_break_10115_1].dlg
   limit: do 120 znaków
   EN: That glimmer of sorrow in your eyes... makes quite a fine sight.
   PL: Ten smutny wzrok bardzo mi się podoba.
219. [Kwestia głosowa [battle_break_10115_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_break_10115_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Kwestia głosowa [battle_break_10115_1] (Staggered)] 하핫.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_break_10115_1].dlg
   limit: do 120 znaków
   EN: Haha.
   PL: Ha, ha.
221. [Kwestia głosowa [battle_kill_10115_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_kill_10115_1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Kwestia głosowa [battle_kill_10115_1] (Enemy Killed)] 여기, 심장이… 잠깐 저릿했기에.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_kill_10115_1].dlg
   limit: do 120 znaków
   EN: Because a brief sting... paid a visit to my heart.
   PL: Bo tu, w sercu… na chwilę zakłuło.
223. [Kwestia głosowa [battle_dead_10115_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_dead_10115_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Kwestia głosowa [battle_dead_10115_1] (Death)] …쓸쓸… 하군.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_dead_10115_1].dlg
   limit: do 120 znaków
   EN: ... How... lonely.
   PL: …Jak… samotnie.
225. [Kwestia głosowa [choice_success_p_10115_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=choice_success_p_10115_2].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Kwestia głosowa [choice_success_p_10115_2] (Check Passed)] <color=#50acff><size=60%><i>(비프음)</i></size></color> 특별할 것이라곤 없었소.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=choice_success_p_10115_2].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>
   EN: <color=#50acff><size=60%><i>*beep*</i></size></color> There was nothing particularly worthy of note.
   PL: <color=#50acff><size=60%><i>(pik)</i></size></color> Nie było w tym nic szczególnego.
227. [Kwestia głosowa [choice_fail_n_10115_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=choice_fail_n_10115_1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Kwestia głosowa [choice_fail_n_10115_1] (Check Failed)] <color=#50acff><size=60%><i>(비프음)</i></size></color> 단지 그렇게 되었을 뿐.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=choice_fail_n_10115_1].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>
   EN: <color=#50acff><size=60%><i>*beep*</i></size></color> It simply came to pass. That is all there is to it.
   PL: <color=#50acff><size=60%><i>(pik)</i></size></color> Po prostu tak wyszło.
229. [Kwestia głosowa [battle_clear_10115_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_clear_10115_1].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Kwestia głosowa [battle_clear_10115_1] (Victory Cry)] 불완전하더라도 지령을 끝마쳤다면… 괜찮소. 내게 단 하나 완전히 마쳐야 할 지령은… 아직 오지 않았으니까.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_clear_10115_1].dlg
   limit: do 330 znaków
   EN: Though the execution may have fallen short of brushing the hem of flawlessness... it is enough so long as this Prescript is brought to fulfillment. There is yet another singular Prescript, for which I am waiting still... and must escort to its terminus.
   PL: Jeśli Nakaz wypełniony, choćby niedoskonale… to dobrze. Jedyny Nakaz, który muszę wypełnić w całości… jeszcze nie nadszedł.
231. [Kwestia głosowa [battle_clear_ex_10115_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_clear_ex_10115_1].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Kwestia głosowa [battle_clear_ex_10115_1] (Extra Conditions Fulfilled)] 완벽하게 수행되었지 않은가. 하지만… <color=#50acff><size=60%><i>(비프음)</i></size></color> 아직 기약은 없구료. 그렇다면 여전히 난… '아무것도', 인가?
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_clear_ex_10115_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>
   EN: Immaculate in its completion, so it would seem. However... <color=#50acff><size=60%><i>*beep*</i></size></color> that which I await yet remains suspended, lingering beyond any promise of arrival. Does this inertia then bid me to persist as "nothing" still?
   PL: Czyż nie wykonano go doskonale? A jednak… <color=#50acff><size=60%><i>(pik)</i></size></color> wciąż żadnej obietnicy. Czyli nadal jestem… ‘niczym’?
233. [Kwestia głosowa [battle_defeat_10115_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_defeat_10115_1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [Kwestia głosowa [battle_defeat_10115_1] (Defeat Wail)] 가끔… 이만, 땡을 쳐줬으면 하는데. 아무래도 딸아이는 그걸 잊은 것만도 같소. <color=#50acff><size=60%><i>(비프음)</i></size></color> 하. 퍽 고되지만… 아직 단말기의 울림은 멈추지 않았으니 나선을 만듦에 있어, 멈춤은 없는 것이겠지.
   źródło: PersonalityVoiceDlg/Voice_Yisang_KumoIndex_10115.json :: dataList[id=battle_defeat_10115_1].dlg
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <color=#50acff>, <size=60%>, <i>, </i>, </size>, </color>
   EN: There come moments wherein I find myself longing to be tagged unfrozen; alas, my darling daughter appears to have mislaid the memory to do so. <color=#50acff><size=60%><i>*beep*</i></size></color> Hah... how draining this is. Yet I persist, for the device is yet to quiet, and respite from the engenderment of this spiraling motion is a luxury well without my reach.
   PL: Czasem… chciałbym, żeby ktoś mnie już odmroził. Ale córeczka chyba o tym zapomniała. <color=#50acff><size=60%><i>(pik)</i></size></color> Ha. Męczące to, lecz… urządzenie wciąż nie przestaje dzwonić, więc w tworzeniu spirali nie ma przerwy.

## [000] LCE E.G.O:: Dimension Shredder — Yi Sang — LCE E.G.O:: 차원찢개
- ID Tożsamości: `10116` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 60 · szybkość: 3–5 / 3–6 / 3–7 / 3–7
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Charge, Rupture

235. [Karta Tożsamości — tytuł] LCE E.G.O::\n차원찢개
   źródło: Personalities.json :: dataList[id=10116].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: LCE E.G.O::\nDimension Shredder
   PL: LCE E.G.O::\nRozdzieracz Wymiarów
236. [Karta Tożsamości — nazwa] 이상
   źródło: Personalities.json :: dataList[id=10116].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
237. [Karta Tożsamości — nazwa z tytułem] 이상
   źródło: Personalities.json :: dataList[id=10116].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Karta Tożsamości — opis] 이상의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=10116].desc
   limit: do 120 znaków
   EN: Yi Sang's 16th Identity
   PL: Szesnasta Tożsamość Yi Sanga
239. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 차원 베기
   źródło: Skills_personality-01.json :: dataList[id=1011601].levelList[level=1].name ; dataList[id=1011601].levelList[level=2].name ; dataList[id=1011601].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 6 · monety: 1 (+7)
   limit: do 40 znaków
   EN: Dimensional Slice
   PL: Przecięcie Wymiaru
240. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수를 2 소모하여, 코인 위력 +1
   źródło: Skills_personality-01.json :: dataList[id=1011601].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Consume 2 [Charge] Count to gain Coin Power +1
   PL: [WhenUse] Zużywa: [Charge] (licznik 2): moc monety +1
241. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 6 증가 (스킬당 1회)
   źródło: Skills_personality-01.json :: dataList[id=1011601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +6 [Charge] Count (once per Skill)
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +6) (1 raz na umiejętność)
242. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011601].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
243. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [DriftingDimensionYisang]를 1 소모하여 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-01.json :: dataList[id=1011601].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DriftingDimensionYisang]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DriftingDimensionYisang] = 차원 표류 / Dimensional Castaway
   EN: [OnSucceedAttack] Consume 1 [DriftingDimensionYisang] to Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Zużywa: [DriftingDimensionYisang] 1: ponowne użycie monety (1 raz na umiejętność)
244. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [WhenUse] 자신의 [Charge] 횟수를 2 소모하여, 코인 위력 +1<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011601].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Consume 2 [Charge] Count to gain Coin Power +1<style="highlight"></style>
   PL: [WhenUse] Zużywa: [Charge] (licznik 2): moc monety +1<style="highlight"></style>
245. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 6 증가 (스킬당 1회)<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1011601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +6 [Charge] Count (once per Skill)<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +6) (1 raz na umiejętność)<style="highlight"></style>
246. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] <style="highlight">2</style> 부여
   źródło: Skills_personality-01.json :: dataList[id=1011601].levelList[level=2].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] <style="highlight">2</style>
247. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [DriftingDimensionYisang]를 1 소모하여 이 코인 재사용 (스킬당 1회)<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011601].levelList[level=2].coinlist[#0].coindescs[#2].desc ; dataList[id=1011601].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [DriftingDimensionYisang]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DriftingDimensionYisang] = 차원 표류 / Dimensional Castaway
   EN: [OnSucceedAttack] Consume 1 [DriftingDimensionYisang] to Reuse this Coin (once per Skill)<style="highlight"></style>
   PL: [OnSucceedAttack] Zużywa: [DriftingDimensionYisang] 1: ponowne użycie monety (1 raz na umiejętność)<style="highlight"></style>
248. [Umiejętność 1 (×3) (ulepszenie 4) — opis] <style="highlight">[WhenUse] 자신의 [Charge] 횟수와 대상의 [Burst], [DimensionRift]의 합 6당 최종 위력 +1 (최대 3)</style>\n[WhenUse] 자신의 [Charge] 횟수를 2 소모하여, 코인 위력 +1
   źródło: Skills_personality-01.json :: dataList[id=1011601].levelList[level=4].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Charge], [Burst], [DimensionRift]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [Burst] = 파열 / Rupture; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: <style="highlight">[WhenUse] Final Power +1 for every 6 ([Charge] Count on self + [Burst] and [DimensionRift] on target) (max 3)</style>\n[WhenUse] Consume 2 [Charge] Count to gain Coin Power +1
   PL: <style="highlight">[WhenUse] Moc końcowa +1 za każde 6 sumy licznika efektu [Charge] na sobie oraz efektów [Burst] i [DimensionRift] celu (maks. 3)</style>\n[WhenUse] Zużywa: [Charge] (licznik 2): moc monety +1
249. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011601].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 2<style="highlight"></style>
250. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 연속 차원 베기
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=1].name ; dataList[id=1011602].levelList[level=2].name ; dataList[id=1011602].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 4 · monety: 2 (+6)
   limit: do 50 znaków
   EN: Consecutive Dimensional Slice
   PL: Seria Przecięć Wymiaru
251. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge] 횟수를 5 소모하여, 최종 위력 +2
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Consume 5 [Charge] Count to gain Final Power +2
   PL: [WhenUse] Zużywa: [Charge] (licznik 5): moc końcowa +2
252. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 6 증가
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +6 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +6)
253. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [DimensionRift] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict 1 [DimensionRift]
   PL: [OnSucceedAttack] Nakłada: [DimensionRift] 1
256. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (자신의 [Charge] 위력 x 4)%만큼 참격 피해 (최대 20%)
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Deal Slash damage equal to ([Charge] Potency on self x 4)% of this Coin's final damage (max 20%)
   PL: [OnSucceedAttack] Obrażenia od Cięcia równe (moc efektu [Charge] na sobie x 4)% końcowych obrażeń tej monety (maks. 20%)
257. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [WhenUse] 자신의 [Charge] 횟수를 5 소모하여, 최종 위력 +2\n<style="highlight">[WhenUse] 자신의 [Charge]이 3 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] Consume 5 [Charge] Count to gain Final Power +2\n<style="highlight">[WhenUse] At 3+ [Charge] Potency, Coin Power +1</style>
   PL: [WhenUse] Zużywa: [Charge] (licznik 5): moc końcowa +2\n<style="highlight">[WhenUse] Jeśli [Charge] wynosi co najmniej 3: moc monety +1</style>
258. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 6 증가<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1011602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +6 [Charge] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +6)<style="highlight"></style>
259. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1011602].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 1<style="highlight"></style>
260. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1011602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [DimensionRift] 1 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1011602].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict 1 [DimensionRift]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [DimensionRift] 1<style="highlight"></style>
262. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (자신의 [Charge] 위력 x 4)%만큼 참격 피해 (최대 20%)<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=2].coinlist[#1].coindescs[#2].desc ; dataList[id=1011602].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Deal Slash damage equal to ([Charge] Potency on self x 4)% of this Coin's final damage (max 20%)<style="highlight"></style>
   PL: [OnSucceedAttack] Obrażenia od Cięcia równe (moc efektu [Charge] na sobie x 4)% końcowych obrażeń tej monety (maks. 20%)<style="highlight"></style>
263. [Umiejętność 2 (×2) (ulepszenie 4) — opis] <style="highlight">[WhenUse] 대상의 [Burst], [DimensionRift]의 합 6당 최종 위력 +1 (최대 3)</style>\n[WhenUse] 자신의 [Charge] 횟수를 5 소모하여, 최종 위력 +2\n[WhenUse] 자신의 [Charge] 위력이 3 이상이면, 코인 위력 +1
   źródło: Skills_personality-01.json :: dataList[id=1011602].levelList[level=4].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Burst], [DimensionRift], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [DimensionRift] = 차원 균열 / Dimensional Rift; [Charge] = 충전 / Charge
   EN: <style="highlight">[WhenUse] Final Power +1 for every 6 ([Burst] + [DimensionRift]) on target (max 3)</style>\n[WhenUse] Consume 5 [Charge] Count to gain Final Power +2\n[WhenUse] At 3+ [Charge] Potency, Coin Power +1
   PL: <style="highlight">[WhenUse] Moc końcowa +1 za każde 6 sumy [Burst] i [DimensionRift] celu (maks. 3)</style>\n[WhenUse] Zużywa: [Charge] (licznik 5): moc końcowa +2\n[WhenUse] Jeśli moc [Charge] wynosi co najmniej 3: moc monety +1
264. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 공간 절단
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=3].name ; dataList[id=1011603].levelList[level=4].name
   kontekst: grzech: Envy · typ: Slash · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Rip Space
   PL: Rozdarcie Przestrzeni
265. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [BeforeUse] 자신의 [Charge] 횟수가 15 이상이면, ‘사차각 왜곡 시계열 절단’으로 발동\n[WhenUse] 자신의 [Charge] 횟수가 7 이상, 15 미만이면,\n- [Charge] 횟수를 전부 소모하고, 소모한 [Charge] 횟수 7당 코인 위력 +1 (최대 2)\n\n[WhenUse] [DriftingDimensionYisang] 1, [FourDimensionYisang] 1 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=3].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeUse], [Charge], [WhenUse], [DriftingDimensionYisang], [FourDimensionYisang]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [Charge] = 충전 / Charge; [WhenUse] = [사용시] / [On Use]; [DriftingDimensionYisang] = 차원 표류 / Dimensional Castaway; [FourDimensionYisang] = 사색 차원 / Quadricolor Dimensions
   EN: [BeforeUse] At 15+ [Charge] Count, activate "Four-dimensional Refraction Time Series Severance" instead\n[WhenUse] At 7~14 [Charge] Count:\n - Consume all [Charge] Count and gain Coin Power +1 for every 7 [Charge] Count consumed (max 2)\n\n[WhenUse] Gain 1 [DriftingDimensionYisang] and 1 [FourDimensionYisang]
   PL: [BeforeUse] Jeśli [Charge] na sobie ma licznik co najmniej 15: aktywuje się jako ‘Cięcie Szeregu Czasowego w Czterowymiarowym Zniekształceniu’\n[WhenUse] Jeśli [Charge] na sobie ma licznik co najmniej 7 i poniżej 15:\n- Zużywa cały licznik efektu [Charge]; moc monety +1 za każde 7 zużytego licznika efektu [Charge] (maks. 2)\n\n[WhenUse] Zyskuje: [DriftingDimensionYisang] 1, [FourDimensionYisang] 1
266. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1 증가
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +1 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +1)
267. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1 증가
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [DimensionRift] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict 2 [DimensionRift]
   PL: [OnSucceedAttack] Nakłada: [DimensionRift] 2
272. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (자신의 [Charge] 위력 x 4)%만큼 참격 피해 (최대 20%)
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 256 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
273. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [BeforeUse] 자신의 [Charge] 횟수가 15 이상이면, ‘사차각 왜곡 시계열 절단’으로 발동\n[WhenUse] 자신의 [Charge] 횟수가 7 이상, 15 미만이면,\n- [Charge] 횟수를 전부 소모하고, 소모한 [Charge] 횟수 7당 코인 위력 +1 (최대 2)\n\n<style="highlight">[WhenUse] 대상의 [Burst], [DimensionRift]의 합 6당 최종 위력 +1 (최대 4)</style>\n[WhenUse] [DriftingDimensionYisang] 1, [FourDimensionYisang] 1 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=4].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeUse], [Charge], [WhenUse], [Burst], [DimensionRift], [DriftingDimensionYisang], [FourDimensionYisang]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [Charge] = 충전 / Charge; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [DimensionRift] = 차원 균열 / Dimensional Rift; [DriftingDimensionYisang] = 차원 표류 / Dimensional Castaway; [FourDimensionYisang] = 사색 차원 / Quadricolor Dimensions
   EN: [BeforeUse] At 15+ [Charge] Count, activate "Four-dimensional Refraction Time Series Severance" instead\n[WhenUse] At 7~14 [Charge] Count:\n - Consume all [Charge] Count and gain Coin Power +1 for every 7 [Charge] Count consumed (max 2)\n\n<style="highlight">[WhenUse] Final Power +1 for every 6 ([Burst] + [DimensionRift]) on target (max 4)</style>\n[WhenUse] Gain 1 [DriftingDimensionYisang] and 1 [FourDimensionYisang]
   PL: [BeforeUse] Jeśli [Charge] na sobie ma licznik co najmniej 15: aktywuje się jako ‘Cięcie Szeregu Czasowego w Czterowymiarowym Zniekształceniu’\n[WhenUse] Jeśli [Charge] na sobie ma licznik co najmniej 7 i poniżej 15:\n- Zużywa cały licznik efektu [Charge]; moc monety +1 za każde 7 zużytego licznika efektu [Charge] (maks. 2)\n\n<style="highlight">[WhenUse] Moc końcowa +1 za każde 6 sumy efektów [Burst] i [DimensionRift] celu (maks. 4)</style>\n[WhenUse] Zyskuje: [DriftingDimensionYisang] 1, [FourDimensionYisang] 1
274. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +1 [Charge] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +1)<style="highlight"></style>
275. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 274 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 259 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [DimensionRift] 2 부여<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [DimensionRift]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DimensionRift] = 차원 균열 / Dimensional Rift
   EN: [OnSucceedAttack] Inflict 2 [DimensionRift]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [DimensionRift] 2<style="highlight"></style>
280. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (자신의 [Charge] 위력 x 4)%만큼 참격 피해 (최대 20%)<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011603].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 262 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Umiejętność 4 (×0) (ulepszenie 3) — nazwa] 사차각 왜곡 시계열 절단
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].name
   kontekst: grzech: Envy · typ: Slash · moc bazowa: 5 · monety: 4 (+3)
   limit: do 70 znaków
   EN: Four-dimensional Refraction Time Series Severance
   PL: Cięcie Szeregu Czasowego w Czterowymiarowym Zniekształceniu
282. [Umiejętność 4 (×0) (ulepszenie 3) — opis] [WideAreaRampage]\n[WhenUse] 메인 타겟의 [Burst], [DimensionRift]의 합 6당 최종 위력 +1 (최대 3)\n[WhenUse] [DriftingDimensionYisang] 1, [FourDimensionYisang] 1 얻음\n[WhenUse] 자신의 [Charge] 횟수를 15 소모하여, 최종 위력 +1, 코인 위력 +2
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [WhenUse], [Burst], [DimensionRift], [DriftingDimensionYisang], [FourDimensionYisang], [Charge]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [DimensionRift] = 차원 균열 / Dimensional Rift; [DriftingDimensionYisang] = 차원 표류 / Dimensional Castaway; [FourDimensionYisang] = 사색 차원 / Quadricolor Dimensions; [Charge] = 충전 / Charge
   EN: [WideAreaRampage]\n[WhenUse] Final Power +1 for every 6 ([Burst] + [DimensionRift]) on the main target (max 3)\n[WhenUse] Gain 1 [DriftingDimensionYisang] and 1 [FourDimensionYisang]\n[WhenUse] Consume 15 [Charge] Count to gain Final Power +1 and Coin Power +2
   PL: [WideAreaRampage]\n[WhenUse] Moc końcowa +1 za każde 6 sumy efektów [Burst] i [DimensionRift] głównego celu (maks. 3)\n[WhenUse] Zyskuje: [DriftingDimensionYisang] 1, [FourDimensionYisang] 1\n[WhenUse] Zużywa: [Charge] (licznik 15): moc końcowa +1, moc monety +2
283. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [FourDimensionYisang] 1 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [FourDimensionYisang]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [FourDimensionYisang] = 사색 차원 / Quadricolor Dimensions
   EN: [OnSucceedAttack] Gain 1 [FourDimensionYisang]
   PL: [OnSucceedAttack] Zyskuje: [FourDimensionYisang] 1
284. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 5%만큼 모든 공격 대상에게 참격 피해
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Slash damage equal to 5% of this Coin's final damage to all targets
   PL: [OnSucceedAttack] Zadaje wszystkim celom ataku obrażenia od Cięcia równe 5% końcowych obrażeń tej monety
286. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [FourDimensionYisang] 1 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
288. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 5%만큼 모든 공격 대상에게 참격 피해
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [FourDimensionYisang] 1 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 5%만큼 모든 공격 대상에게 참격 피해
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
292. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1 증가
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [DimensionRift] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 4 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 5%만큼 모든 공격 대상에게 참격 피해
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#3].coindescs[#3].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 5 — opis] [OnSucceedAttack] 자신의 [Charge] 위력이 5 이상이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-01.json :: dataList[id=1011605].levelList[level=3].coinlist[#3].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] At 5+ [Charge] Potency, Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Jeśli moc efektu [Charge] wynosi co najmniej 5: ta moneta ponownie (1 raz na umiejętność)
297. [Obrona (ulepszenia 1,4) — nazwa] 회피
   źródło: Skills_personality-01.json :: dataList[id=1011604].levelList[level=1].name ; dataList[id=1011604].levelList[level=4].name
   kontekst: grzech: Envy · typ: obrona: unik · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Sidestep
   PL: Unik
298. [Obrona (ulepszenie 1) — opis] [StartBattle] [DriftingDimensionYisang] 1, [FourDimensionYisang] 1 얻음 (턴당 1회)\n- 자신의 [Charge] 위력이 3 이상이면 추가로 1 얻음\n\n[StartBattle] 자신의 [Charge] 횟수가 7 미만이면, 최대 체력의 (부족한 [Charge] 횟수)%만큼 체력을 소모하여 [Charge] 횟수를 7까지 얻음. (이 피해로 체력이 0이 되지 않음, 소수점 버림)\n\n[StartBattle] 자신의 [Charge] 횟수가 15를 초과하면, 초과하는 [Charge] 횟수를 최대 10 소모하고, 아래 효과 적용\n- (소모값)%만큼 체력 회복\n- (소모값 / 3)만큼 다음 턴에 [Agility] 얻음 (소수점 버림)
   źródło: Skills_personality-01.json :: dataList[id=1011604].levelList[level=1].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [DriftingDimensionYisang], [FourDimensionYisang], [Charge], [Agility]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [DriftingDimensionYisang] = 차원 표류 / Dimensional Castaway; [FourDimensionYisang] = 사색 차원 / Quadricolor Dimensions; [Charge] = 충전 / Charge; [Agility] = 신속 / Haste
   EN: [StartBattle] Gain 1 [DriftingDimensionYisang] and 1 [FourDimensionYisang] (once per turn)\n - At 3+ [Charge] Potency, gain 1 additional Stack of the above effects\n\n[StartBattle] At fewer than 7 [Charge] Count, consume (7 - [Charge] Count on self)% HP to gain up to 7 [Charge] Count (this unit's HP cannot drop to 0 due to this effect; rounded down)\n\n[StartBattle] At more than 15 [Charge] Count, consume up to 10 surplus [Charge] Count and apply the following effects:\n - Heal ([Charge] Count consumed)% HP\n - Gain ([Charge] Count consumed / 3) [Agility] next turn (rounded down)
   PL: [StartBattle] Zyskuje: [DriftingDimensionYisang] 1, [FourDimensionYisang] 1 (1 raz na turę)\n- Jeśli moc efektu [Charge] na sobie wynosi co najmniej 3: dodatkowo po 1\n\n[StartBattle] Jeśli [Charge] na sobie ma licznik poniżej 7: zużywa HP równe (brakujący licznik efektu [Charge])% maks. HP i uzupełnia licznik efektu [Charge] do 7. (HP nie spada przez to do 0, z zaokrągleniem w dół)\n\n[StartBattle] Jeśli [Charge] na sobie ma licznik powyżej 15: zużywa maks. 10 z nadwyżki licznika efektu [Charge] i stosuje:\n- Odzyskuje HP równe (zużyta wartość)%\n- Zyskuje na następną turę: [Agility] (wartość: zużyta wartość / 3) (z zaokrągleniem w dół)
299. [Obrona (ulepszenie 4) — opis] <style="highlight">[StartBattle] 자신의 [Charge] 위력만큼 [ChargeForceField] 얻음 (턴당 1회. 최대 5)</style>\n[StartBattle] [DriftingDimensionYisang] 1, [FourDimensionYisang] 1 얻음 (턴당 1회)\n- 자신의 [Charge] 위력이 3 이상이면 추가로 1 얻음\n\n[StartBattle] 자신의 [Charge] 횟수가 7 미만이면, 최대 체력의 (부족한 [Charge] 횟수)%만큼 체력을 소모하여 [Charge] 횟수를 7까지 얻음. (이 피해로 체력이 0이 되지 않음, 소수점 버림)\n\n[StartBattle] 자신의 [Charge] 횟수가 15를 초과하면, 초과하는 [Charge] 횟수를 최대 10 소모하고, 아래 효과 적용\n- (소모값)%만큼 체력 회복\n- (소모값 / 3)만큼 다음 턴에 [Agility] 얻음 (소수점 버림)
   źródło: Skills_personality-01.json :: dataList[id=1011604].levelList[level=4].desc
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [Charge], [ChargeForceField], [DriftingDimensionYisang], [FourDimensionYisang], [Agility]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Charge] = 충전 / Charge; [ChargeForceField] = 충전 역장 / Charge Barrier; [DriftingDimensionYisang] = 차원 표류 / Dimensional Castaway; [FourDimensionYisang] = 사색 차원 / Quadricolor Dimensions; [Agility] = 신속 / Haste
   EN: <style="highlight">[StartBattle] Gain [ChargeForceField] equal to [Charge] Potency on self (once per turn; max 5)</style>\n[StartBattle] Gain 1 [DriftingDimensionYisang] and 1 [FourDimensionYisang] (once per turn)\n - At 3+ [Charge] Potency, gain 1 additional Stack of the above effects\n\n[StartBattle] At fewer than 7 [Charge] Count, consume (7 - [Charge] Count on self)% HP to gain up to 7 [Charge] Count (this unit's HP cannot drop to 0 due to this effect; rounded down)\n\n[StartBattle] At more than 15 [Charge] Count, consume up to 10 surplus [Charge] Count and apply the following effects:\n - Heal ([Charge] Count consumed)% HP\n - Gain ([Charge] Count consumed / 3) [Agility] next turn (rounded down)
   PL: <style="highlight">[StartBattle] Zyskuje: [ChargeForceField] (wartość: moc efektu [Charge] na sobie) (1 raz na turę, maks. 5)</style>\n[StartBattle] Zyskuje: [DriftingDimensionYisang] 1, [FourDimensionYisang] 1 (1 raz na turę)\n- Jeśli moc efektu [Charge] na sobie wynosi co najmniej 3: dodatkowo po 1\n\n[StartBattle] Jeśli [Charge] na sobie ma licznik poniżej 7: zużywa HP równe (brakujący licznik efektu [Charge])% maks. HP i uzupełnia licznik efektu [Charge] do 7. (HP nie spada przez to do 0, z zaokrągleniem w dół)\n\n[StartBattle] Jeśli [Charge] na sobie ma licznik powyżej 15: zużywa maks. 10 z nadwyżki licznika efektu [Charge] i stosuje:\n- Odzyskuje HP równe (zużyta wartość)%\n- Zyskuje na następną turę: [Agility] (wartość: zużyta wartość / 3) (z zaokrągleniem w dół)
300. [Pasywka bojowa (od ulepszenia 1) — nazwa] 뚫린 골목
   źródło: Passives.json :: dataList[id=1011602].name
   limit: do 40 znaków
   EN: Open Alley
   PL: Otwarty Zaułek
301. [Pasywka bojowa (od ulepszenia 1) — opis] 전투 중 누적으로 자신의 [Charge] 횟수 10을 소모할 때마다 [Charge] 위력 1 얻음\n\n자신을 제외한 아군의 스킬이 적에게 적중하면, 해당 공격 종료시 [DriftingDimensionYisang]을 1 소모하여 대상에게 '차원 베기'를 발동한 후, [FourDimensionYisang] 1 얻음
   źródło: Passives.json :: dataList[id=1011602].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [DriftingDimensionYisang], [FourDimensionYisang]
   znaczenie tagów: [Charge] = 충전 / Charge; [DriftingDimensionYisang] = 차원 표류 / Dimensional Castaway; [FourDimensionYisang] = 사색 차원 / Quadricolor Dimensions
   EN: Gain 1 [Charge] Potency every time this unit consumes 10 cumulative [Charge] Count in this Encounter\n\nWhen another ally's Skill hits an enemy: At Attack End, consume 1 [DriftingDimensionYisang] to activate "Dimensional Slice" against the said target; then, gain 1 [FourDimensionYisang]
   PL: Za każde łącznie zużyte w walce 10 licznika efektu [Charge] zyskuje: [Charge] (moc 1)\n\nGdy umiejętność innego sojusznika trafia wroga, po tym ataku zużywa: [DriftingDimensionYisang] 1, wykonuje na celu ‘Przecięcie Wymiaru’, a potem zyskuje: [FourDimensionYisang] 1
302. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Envy) — nazwa] 속도와좌표와속도
   źródło: Passives.json :: dataList[id=1011601].name
   limit: do 50 znaków
   EN: VelocityAndCoordinatesAndVelocity
   PL: PrędkośćIWspółrzędneIPrędkość
303. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Envy) — opis] 자신의 속도가 대상보다 빠르면, (대상과의 속도 차이 x 자신의 [Charge] 위력)%만큼 피해량이 증가 (최대 20%)\n\n턴 종료시, (자신의 [Charge] 위력/2)만큼 다음 턴에 [Agility] 얻음 (최대 2. 소수점 버림)
   źródło: Passives.json :: dataList[id=1011601].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [Agility]
   znaczenie tagów: [Charge] = 충전 / Charge; [Agility] = 신속 / Haste
   EN: If this unit's Speed is faster than the target's, deal +(Speed difference x [Charge] Potency on self)% damage (max 20%)\n\nTurn End: Gain ([Charge] Potency on self / 2) [Agility] next turn (max 2; rounded down)
   PL: Jeśli własna szybkość jest większa niż szybkość celu: obrażenia +(różnica szybkości x moc efektu [Charge] na sobie)% (maks. 20%)\n\nNa koniec tury zyskuje na następną turę: [Agility] (wartość: moc efektu [Charge] na sobie / 2) (maks. 2, z zaokrągleniem w dół)
304. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Envy) — nazwa] 사람은광선보다도빠르게달아나라
   źródło: Passives.json :: dataList[id=1011621].name
   limit: do 50 znaków
   EN: LetManOutrunEvenTheRayOfLight
   PL: NiechCzłowiekUciekniePrędzejNiżPromieńŚwiatła
305. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Envy) — opis] 속도가 가장 빠른 아군 1명이 [Charge] 횟수를 얻거나 소모하는 스킬 사용시, 다음 턴에 [Agility] 1 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1011621].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [Charge], [Agility]
   znaczenie tagów: [Charge] = 충전 / Charge; [Agility] = 신속 / Haste
   EN: When 1 ally with the fastest Speed uses a Skill that gains or consumes [Charge] Count, gain 1 [Agility] next turn (once per turn)
   PL: Gdy 1 sojusznik o największej szybkości używa umiejętności, która daje lub zużywa licznik efektu [Charge], zyskuje na następną turę: [Agility] 1 (1 raz na turę)
306. [Kwestia głosowa [get_10116_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=get_10116_1].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Kwestia głosowa [get_10116_1] (Identity Acquisition)] 아… 고맙소. 잘 먹으리다.\n…혹 일전에 낯간지럽다며 거절하였던 부서회식… 염치 불고하고 함께 해도… 되겠소?
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=get_10116_1].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ah... your generosity is most appreciated—my taste buds shall find much delight in this morsel.\n... Should I convey unto you that I have shamelessly reconsidered my attendance for this "team dinner" I had so abashedly refused, might you... tolerate my presence thither?
   PL: Ach… dziękuję. Zjem ze smakiem.\n…A czy na kolację działową, której niegdyś odmówiłem, bo mnie krępowała… mógłbym, wyzbywszy się wstydu… jednak się przyłączyć?
308. [Kwestia głosowa [lobby_morning_10116_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=lobby_morning_10116_1].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Kwestia głosowa [lobby_morning_10116_1] (Morning Greeting)] 미안하지만 오전 일정을 미룰 수 있겠소? 여기, 나흘간 네 개의 차원을 네 번씩 4회 통과한 결과값을 기록하는 실험인데… 아, 과중하진 않소. 단지… 붉은 차원의 혈향이 사우들을 식전에 역하게 할까… 노파심이 드는구료.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=lobby_morning_10116_1].dlg
   limit: do 560 znaków
   EN: Apologies, but would you accept a slight delay to our morning arrangements? Here lies an experiment in eager waiting for my attention—a quadridaily experiment consisting of quadruplicity of quadruplicate traversal through quadruple dimensions, its outputs to be extrapolated and recorded. Oh, it shan't take overlong. I am merely concerned that the bloodied effluvium of the crimson dimension may not be the most... ideal whiff afore a meal.
   PL: Przykro mi, ale czy można by przełożyć poranne zajęcia? Oto eksperyment: przez cztery dni rejestruję wyniki przejść przez cztery wymiary, po cztery razy, w czterech seriach… Ach, nie jest zbyt uciążliwy. Tyle że… obawiam się, czy woń krwi z czerwonego wymiaru nie przyprawi kolegów o mdłości przed posiłkiem.
310. [Kwestia głosowa [lobby_noon_10116_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=lobby_noon_10116_1].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Kwestia głosowa [lobby_noon_10116_1] (Afternoon Greeting)] 끼니는 구내식당에서 해결하곤 하네. 찬이 썩 잘나오는 편은 아니지만 자주 나오는 요-구루트는 탁월하오. 아, 그렇다고 단박에 5개 이상 먹는건 삼가시게. …나도 알고 싶지 않았소. 어찌 되는지는…
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=lobby_noon_10116_1].dlg
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Oft do I lunch at the company cafeteria. Though its selection of side dishes doubtless has room for diversification, the frequent catering of sweet fermented dairy is a choice I find most pleasing. Ah, however, I would be remiss not to impart this dietary counsel: one mustn't consume more than five servings of it in a single sitting.\n... For the subsequent experience following my ingestion has... unfortunately taught me the consequences of such gluttony...
   PL: Posiłki jadam zwykle w stołówce. Dania nie są nadzwyczajne, za to jo-gurt pitny, który często podają, jest znakomity. Ach, lecz nie radzę wypijać naraz więcej niż pięciu.\n…Ja też wolałbym nie wiedzieć. Czym to się kończy…
312. [Kwestia głosowa [lobby_night_10116_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=lobby_night_10116_1].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Kwestia głosowa [lobby_night_10116_1] (Evening Greeting)] 조금… 거리를 벌리는 편이 어떻소…? 아… 저, 오해는 마시게… 그대가 부담스런 것이 아니라… 종일 녹빛 차원에 체류했던 탓에, 추가 차원제독절차가 좀 필요할 터. 끝나는 대로 사무실 뒷정리는 내가 할테니, 먼저들 들어가는 것이…
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=lobby_night_10116_1].dlg
   limit: do 540 znaków
   EN: Perhaps... it may be wise of you to keep your distance. Ah, uhm... Pray, do not mistake this caution for reservation or aversion to your person... Though I wish not to impose such distance betwixt us, the long hours I have spent imbrued in the elements of the green dimension necessitate that I undergo additional dimensional decontamination procedures. I shall see to the end-of-day office cleaning—hie you home, hmm...?
   PL: Może… zachowajmy nieco dystansu…? Ach… proszę nie brać tego źle… nie chodzi o to, że mi pan ciąży… Cały dzień przebywałem w zielonym wymiarze, więc potrzebna będzie dodatkowa procedura odkażania międzywymiarowego. Gdy skończę, sam posprzątam biuro, więc może państwo pójdą do domu pierwsi…
314. [Kwestia głosowa [smalltalk_10116_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=smalltalk_10116_1].desc
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Kwestia głosowa [smalltalk_10116_1] (Chatter #1)] 혹… 요-구루트는 선호하시오? 내 몫은 따로 있으니 걱정 마시게. 언젠가 여분의 것을 두 개 받아온 뒤로 친… 아니… 사우들이 자신의 몫을 주곤 하오. 본디 단 음료를 즐겨 마시는 편은 아니지만… 기껏 생각해 준 물건, 받지 아니할 이유가 없었기에.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=smalltalk_10116_1].dlg
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Have you, perchance... a predilection for the sweetness of fermented dairy beverages? Worry you not, I have apportioned aplenty for my own enjoyment; ever since my dear fel—um... colleagues witnessed me claiming two extra portions for myself, they have been ceding their own for my consumption.\nThough I have never been particularly inclined to drinking such sweetness... I can conceive of no reason to refuse such offers of caring kindness.
   PL: Czy… gustuje pan w jo-gurcie? Proszę się nie martwić, moja porcja jest osobno. Odkąd raz przyniosłem dwa zapasowe, przyja… nie… koledzy oddają mi swoje.\nZ natury nie przepadam za słodkimi napojami… ale skoro ktoś tak o mnie pomyślał, nie było powodu odmawiać.
316. [Kwestia głosowa [smalltalk_10116_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=smalltalk_10116_2].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Kwestia głosowa [smalltalk_10116_2] (Chatter #2)] 음, 검날에 축전된 에너지로 공간의 굴절율을 높여 한계치까지 왜곡시킨 뒤 베어내는 것이오. 이 탓에 찢어진 형상을 하는 것이고. 이 원리를 발견하고 "사차각 왜곡 시계열 절단"으로 몇 번이고 정정신청을 했건만… 상부에서는 어쩐 일인지 인가해주지 않는구료.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=smalltalk_10116_2].dlg
   limit: do 710 znaków
   EN: Mm. To explicate in plainer language, the rending occurs following the attainment of the maximum space refraction rate, which is achieved by harnessing the energy accumulated on the blade. The space appears torn apart rather than cleanly cut, hence its colloquial reference as "ripped space." Subsequent to the discovery of this principle, I submitted multiple petitions for the widespread adoption of the more correct denomination "Four-dimensional Refraction Time Series Severance," yet for reasons unknown, the upper management has refused to grant approval.
   PL: Hm, energią zgromadzoną w ostrzu podnoszę współczynnik załamania przestrzeni, zniekształcam ją do granic, a potem przecinam. Stąd ten rozdarty kształt. Odkrywszy tę zasadę, nieraz wnioskowałem o zmianę nazwy na “Cięcie szeregu czasowego w czterowymiarowym zniekształceniu”… lecz góra z jakiegoś powodu nie chce go zatwierdzić.
318. [Kwestia głosowa [smalltalk_10116_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=smalltalk_10116_3].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Kwestia głosowa [smalltalk_10116_3] (Chatter #3)] 차원을 드나드는 날마다 사유하는 것이 하나 있소. 나는 매 순간 변모하고 있을 터. 틈새에 들어간 나와, 틈새에서 빠져나온 나는 나로서 일치하는가. 비집고 나오는 순간을 무수히 쪼개고 쪼개어, 틈새 밖에 머리를, 틈새 사이에 허리를, 틈새 안에 다리를 둔다면 그 중 무엇을 나라고 부를 수 있을지… 흠. 퍽 유쾌한 담론이지 않소?
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=smalltalk_10116_3].dlg
   limit: do 700 znaków
   EN: There is a subject of contemplation upon which I reflect on days I must pass through dimensions. I would say I am changing and transforming with every passing moment. Might one say that the "I" who had entered the rift and the "I" who exited the rift are one and the same? If the myriad splits of seconds that bleed through the cracks are again split endlessly for my head to be placed without the rift, my waist betwixt rifts, and my legs within the rift... which among them could be named as "I"...? Hmm. A subject for a mirthful debate, isn't it?
   PL: Każdego dnia, gdy przechodzę między wymiarami, rozważam jedno. Zapewne zmieniam się w każdej chwili. Czy ja, który wszedłem w szczelinę, i ja, który z niej wyszedłem, to wciąż ten sam ja? Gdyby chwilę przeciskania się dzielić i dzielić bez końca, tak by głowa była przed szczeliną, tułów w szczelinie, a nogi za nią, którą z tych części mógłbym nazwać sobą… Hm. Czyż to nie przezabawny dyskurs?
320. [Kwestia głosowa [smalltalk_10116_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=smalltalk_10116_4].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Kwestia głosowa [smalltalk_10116_4] (Post-Uptie Chat 1)] 저 치는 어찌 매번 달아나는 것을 유보하고 현상을 답습하는가. 차라리 그 안에서 영원히 유실되었으면 좋으련만. 아니, 무의미하구료. 무수히 나를 경청해주던 과거는 다시 돌아오지 않을테니.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=smalltalk_10116_4].dlg
   limit: do 320 znaków
   EN: Wherefore does that one defer flight only to relive the present at every turn? Would that I had been lost within that space forevermore. Nay, all of this is pointless. Never again shall my past, surrounded by the attentive ears of fellowship, return.
   PL: Czemuż tamten za każdym razem zwleka z ucieczką i trwa w tym, co jest? Wolałbym, by przepadł tam na wieki. Nie, to bez sensu. Przeszłość, która tylekroć mnie wysłuchiwała, już nie wróci.
322. [Kwestia głosowa [smalltalk_10116_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=smalltalk_10116_5].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Kwestia głosowa [smalltalk_10116_5] (Post-Uptie Chat 2)] 사방이 뚫린 골목이니 어디서나 색색이 황홀해 보이는구료… 발길 닿는 곳이 행선지이고, 나를 맞이할 이도 남아있지 않으니. 이제… 사색에 잠길 시간이오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=smalltalk_10116_5].dlg
   limit: do 340 znaków
   EN: This alley is open on all sides, and from every angle, the colors are enchanting... Whithersoever my feet take me is my destination, and no one remains to welcome and receive me. And so... it is now time to take the gentle plunge into the quadricolor reflections.
   PL: Uliczka otwarta na wszystkie strony, więc gdziekolwiek spojrzeć, mieni się zachwycająco barwami… Dokąd poniosą mnie nogi, tam cel, a i nikt już na mnie nie czeka. Teraz… czas oddać się rozmyślaniom.
324. [Kwestia głosowa [neglect_10116_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=neglect_10116_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Kwestia głosowa [neglect_10116_1] (Idle)] 오늘의 메-뉴우… 호오, 가지볶음에 미역줄기 찬인가. 허나 사우들은 손사래 치며 외식을 권유할테니… 흠… 후식… 멜론!\n…멜… 론! 용서하시게. 이것은 중대한 사안이군. 혼자서라도 필히 먹어야…
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=neglect_10116_1].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Today's me-nu... Ah. Stir-fried eggplant and a dish of seaweed stems. Though I find this an agreeable fare, my colleagues will for sure shake their heads and insist on eating elsewhere. Hmm... As for the dessert... Melon?!\nMel... on it shall be! Forgive me, but this is a matter of great import. I am determined to have one even if I must do so alone...
   PL: Dzisiejsze me-nu… Oho, smażony bakłażan i łodyżki wodorostów. Lecz koledzy machną ręką i namówią mnie na obiad na mieście… hm… deser… melon!\n…Me… lon! Wybaczcie. To sprawa najwyższej wagi. Muszę go zjeść, choćby i w pojedynkę…
326. [Kwestia głosowa [gacksung_10116_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=gacksung_10116_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [Kwestia głosowa [gacksung_10116_1] (Uptying)] 무수히 많은 차원을 파헤쳐, 마침내 돌아왔건만…
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=gacksung_10116_1].dlg
   limit: do 120 znaków
   EN: I have delved into a multitude of dimensions to return, and yet...
   PL: Przekopałem się przez niezliczone wymiary i wreszcie wróciłem, a jednak…
328. [Kwestia głosowa [formation_10116_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=formation_10116_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Kwestia głosowa [formation_10116_1] (Deployment)] …돌아갈 순 있소?
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=formation_10116_1].dlg
   limit: do 120 znaków
   EN: ... Is the route of return within means?
   PL: …Czy da się wrócić?
330. [Kwestia głosowa [battleentry_10116_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battleentry_10116_1].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Kwestia głosowa [battleentry_10116_1] (Stage Entry)] 이름의 통로를 설치하여, 내도(來到)하지 못할 곳으로.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battleentry_10116_1].dlg
   limit: do 120 znaków
   EN: Pave the pathway of a name... toward a place at which arrival is impossible.
   PL: Wytyczyć przejście imienia, tam, dokąd dotrzeć nie sposób.
332. [Kwestia głosowa [battle_select_10116_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_select_10116_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Kwestia głosowa [battle_select_10116_1] (Viewed in Battle)] 갈길이 멀구료.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_select_10116_1].dlg
   limit: do 120 znaków
   EN: Long is the path to be traversed.
   PL: Daleka droga przede mną.
334. [Kwestia głosowa [battle_endcommand_10116_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_endcommand_10116_1].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [Kwestia głosowa [battle_endcommand_10116_1] (Commencing Attack)] 행선지는 정해졌소.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_endcommand_10116_1].dlg
   limit: do 120 znaków
   EN: The destination has been determined.
   PL: Cel obrany.
336. [Kwestia głosowa [battle_enemy_break_10116_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_enemy_break_10116_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Kwestia głosowa [battle_enemy_break_10116_1] (Enemy Stagger)] 기억조차 못하게.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_enemy_break_10116_1].dlg
   limit: do 120 znaków
   EN: Thwarting all attempts at memorizing you.
   PL: Byś nawet nie pamiętał.
338. [Kwestia głosowa [battle_break_10116_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_break_10116_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Kwestia głosowa [battle_break_10116_1] (Staggered)] 읏…
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_break_10116_1].dlg
   limit: do 120 znaków
   EN: Ngh...
   PL: Ugh…
340. [Kwestia głosowa [battle_kill_10116_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_kill_10116_1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Kwestia głosowa [battle_kill_10116_1] (Enemy Killed)] 건망할 이름.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_kill_10116_1].dlg
   limit: do 120 znaków
   EN: Another name consigned to oblivion.
   PL: Imię do zapomnienia.
342. [Kwestia głosowa [battle_dead_10116_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_dead_10116_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Kwestia głosowa [battle_dead_10116_1] (Death)] 결국… 이 결론에 수렴하는가.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_dead_10116_1].dlg
   limit: do 120 znaków
   EN: So this is the conclusion... whither all lines converge.
   PL: Więc w końcu… wszystko zbiega się w tym wniosku?
344. [Kwestia głosowa [choice_success_p_10116_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=choice_success_p_10116_2].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Kwestia głosowa [choice_success_p_10116_2] (Check Passed)] 예상한 기착지구료.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=choice_success_p_10116_2].dlg
   limit: do 120 znaków
   EN: A waystation along the anticipated route.
   PL: Przystanek, jak przewidywałem.
346. [Kwestia głosowa [choice_fail_n_10116_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=choice_fail_n_10116_1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Kwestia głosowa [choice_fail_n_10116_1] (Check Failed)] 으음…? 이곳으로 연결될 줄은…
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=choice_fail_n_10116_1].dlg
   limit: do 120 znaków
   EN: Hmm...? I had not expected the path to lead to this place...
   PL: Hmm…? Nie sądziłem, że to prowadzi tutaj…
348. [Kwestia głosowa [battle_clear_10116_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_clear_10116_1].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Kwestia głosowa [battle_clear_10116_1] (Victory Cry)] 적잖이 헤매었지만, 목적지에 도달하였소. 헌데, 마중나온 건 참담한 고요뿐… 과연 이 마지막을 내 목적지라 말할 수 있을지 모르겠구료. 어쩌면… 길을 잃은 것일지도…
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_clear_10116_1].dlg
   limit: do 300 znaków
   EN: Though the wandering was overlong, I have at last reached the destination. Yet naught but this abject quiet welcomes my arrival... I have no certainty that this truly is the terminus I was bound for. Perhaps... I am indeed lost...
   PL: Błądziłem niemało, lecz dotarłem do celu. Tyle że wyszła mi na spotkanie tylko żałosna cisza… Nie wiem, czy ten koniec mogę nazwać swoim celem. Może… zabłądziłem…
350. [Kwestia głosowa [battle_clear_ex_10116_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_clear_ex_10116_1].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [Kwestia głosowa [battle_clear_ex_10116_1] (Extra Conditions Fulfilled)] 길을 잃지도, 늦지도 않았소. 다행히도… 하아, 정말 다행히도.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_clear_ex_10116_1].dlg
   limit: do 120 znaków
   EN: I have neither become lost nor been delayed. A great relief... *sigh* a relief indeed.
   PL: Nie zabłądziłem ani się nie spóźniłem. Na szczęście… ach, doprawdy na szczęście.
352. [Kwestia głosowa [battle_defeat_10116_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_defeat_10116_1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Kwestia głosowa [battle_defeat_10116_1] (Defeat Wail)] 기실… 막다른 골목이오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_LCEJigen_10116.json :: dataList[id=battle_defeat_10116_1].dlg
   limit: do 120 znaków
   EN: As a matter of fact, the alley is a dead end.
   PL: W istocie… ślepa uliczka.

## [?] Cheery Chickies Class Captain — Yi Sang — 병아리반 반장
- ID Tożsamości: `400025` (plik: `Personalities-x1p1c1.json`)

354. [Karta Tożsamości — tytuł] 병아리반 반장
   źródło: Personalities-x1p1c1.json :: dataList[id=400025].title
   limit: do 50 znaków
   EN: Cheery Chickies Class Captain
   PL: Starosta grupy Kurczaczków
355. [Karta Tożsamości — nazwa] 이상
   źródło: Personalities-x1p1c1.json :: dataList[id=400025].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Karta Tożsamości — nazwa z tytułem] 이상
   źródło: Personalities-x1p1c1.json :: dataList[id=400025].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Karta Tożsamości — opis] 이상의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400025].desc
   limit: do 120 znaków
   EN: Yi Sang's ??? Identity
   PL: Tożsamość nr ???: Yi Sang

## Kwestie testów Anomalii — Yi Sang: AbDlg_YiSang
- plik gry: `AbDlg_YiSang.json`

358. [Test Anomalii — 세븐 이상 (Seven Yi Sang) — kwestia] 해내지 못한다면 도리어 이상할 듯 하오.
   źródło: AbDlg_YiSang.json :: dataList[id=1].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: Failure would be a vagary at this rate.
   PL: Porażka byłaby tu wręcz dziwna, rzekłbym.
359. [Test Anomalii — 세븐 이상 (Seven Yi Sang) — kwestia] 차라리 해볼만 한 것 같소.
   źródło: AbDlg_YiSang.json :: dataList[id=2].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: I believe I am with a fair chance of success.
   PL: Zda się, że warto spróbować.
360. [Test Anomalii — 세븐 이상 (Seven Yi Sang) — kwestia] 할 수 있을 것이라고 생각한다면 할 수 있을 것이오.
   źródło: AbDlg_YiSang.json :: dataList[id=3].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: If you reckon that one will make it, perhaps one might make it.
   PL: Kto wierzy, że zdoła, ten i zdoła.
361. [Test Anomalii — 세븐 이상 (Seven Yi Sang) — kwestia] 섭섭한 결과가 되어도 괜찮을 것 같소?
   źródło: AbDlg_YiSang.json :: dataList[id=4].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: Would you acquiesce to an unsatisfactory outcome?
   PL: Czy Kierownik zniesie wynik rozczarowujący?
362. [Test Anomalii — 세븐 이상 (Seven Yi Sang) — kwestia] 무의미한 일이 될 것 같소.
   źródło: AbDlg_YiSang.json :: dataList[id=5].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: I feel this will be an idle affair.
   PL: Zda się, że to trud daremny.
363. [Test Anomalii — 세븐 이상 (Seven Yi Sang) — kwestia] 유쾌를 맞이했오.
   źródło: AbDlg_YiSang.json :: dataList[id=6].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: I was met with mirth.
   PL: Nawiedziła mnie wesołość.
364. [Test Anomalii — 세븐 이상 (Seven Yi Sang) — kwestia] 사람은 절망하라.
   źródło: AbDlg_YiSang.json :: dataList[id=7].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 120 znaków
   EN: Man will despair.
   PL: Człowiecze, rozpaczaj.
365. [Test Anomalii — 이상 (Yi Sang) — kwestia] 해내지 못한다면 도리어 이상할 듯 하오.
   źródło: AbDlg_YiSang.json :: dataList[id=8].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   (powtórzenie elementu 358 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Test Anomalii — 이상 (Yi Sang) — kwestia] 차라리 해볼만 한 것 같소.
   źródło: AbDlg_YiSang.json :: dataList[id=9].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   (powtórzenie elementu 359 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
367. [Test Anomalii — 이상 (Yi Sang) — kwestia] 할 수 있을 것이라고 생각한다면 할 수 있을 것이오.
   źródło: AbDlg_YiSang.json :: dataList[id=10].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   (powtórzenie elementu 360 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
368. [Test Anomalii — 이상 (Yi Sang) — kwestia] 섭섭한 결과가 되어도 괜찮을 것 같소?
   źródło: AbDlg_YiSang.json :: dataList[id=11].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Test Anomalii — 이상 (Yi Sang) — kwestia] 무의미한 일이 될 것 같소.
   źródło: AbDlg_YiSang.json :: dataList[id=12].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   (powtórzenie elementu 362 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [Test Anomalii — 이상 (Yi Sang) — kwestia] 유쾌를 맞이했오.
   źródło: AbDlg_YiSang.json :: dataList[id=13].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   (powtórzenie elementu 363 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Test Anomalii — 이상 (Yi Sang) — kwestia] 사람은 절망하라.
   źródło: AbDlg_YiSang.json :: dataList[id=14].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   (powtórzenie elementu 364 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
