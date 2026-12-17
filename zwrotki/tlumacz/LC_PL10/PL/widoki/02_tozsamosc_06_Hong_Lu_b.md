# Grzesznik #06: Hong Lu — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Hong Lu** (홍루) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] The Lord of Hongyuan — Hong Lu — 홍원 군주
- ID Tożsamości: `10613` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 6 · HP bazowe: 60 · szybkość: 4–6 / 4–7 / 4–8 / 4–8
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Rupture, Poise

1. [Karta Tożsamości — tytuł] 홍원 군주
   źródło: Personalities.json :: dataList[id=10613].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Lord\nof Hongyuan
   PL: Władca\nHongyuan
2. [Karta Tożsamości — nazwa] 홍루
   źródło: Personalities.json :: dataList[id=10613].name
   limit: do 40 znaków
   EN: Hong Lu
   PL: Hong Lu
3. [Karta Tożsamości — nazwa z tytułem] 홍루
   źródło: Personalities.json :: dataList[id=10613].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 홍루의 열세번째 인격
   źródło: Personalities.json :: dataList[id=10613].desc
   limit: do 120 znaków
   EN: Hong Lu's 13th Identity
   PL: Trzynasta Tożsamość Hong Lu
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 길을 열고 싶군
   źródło: Skills_personality-06.json :: dataList[id=1061301].levelList[level=1].name ; dataList[id=1061301].levelList[level=2].name ; dataList[id=1061301].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Slash · moc bazowa: 4 · monety: 2 (+4)
   limit: do 40 znaków
   EN: I Wish to Open the Path
   PL: Pragnę otworzyć drogę
6. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [StartBattle] 본인을 제외한 아군 1 + (최대 공명 수 / 3)명에게 [Endurance] 1 부여. (턴 당 1회, 최대 3. [SupportProtect]를 보유한 대상에게 우선 부여. 특수 원호 방어[TabExplain] 포함)
   źródło: Skills_personality-06.json :: dataList[id=1061301].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: [StartBattle], [Endurance], [SupportProtect], [TabExplain]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Endurance] = 수비 위력 증가 / Defense Power Up; [SupportProtect] = 원호 방어 / Assist Defense
   EN: [StartBattle] Apply 1 [Endurance] to 1 + (highest Reson. / 3) other allies. (once per turn; max 3; prioritizes targets that have [SupportProtect]; includes Unique Assist Defenses)
   PL:
7. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +2 [Breath] Count
   PL:
8. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061301].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL:
9. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [StartBattle] 본인을 제외한 아군 1 + (최대 공명 수 / 3)명에게 [Endurance] 1 부여. (턴 당 1회, 최대 3. [SupportProtect]를 보유한 대상에게 우선 부여. 특수 원호 방어[TabExplain] 포함)\n<style="highlight">[WhenUse] 대상의 [Burst]과 자신의 [Breath] 합이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-06.json :: dataList[id=1061301].levelList[level=2].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [Endurance], [SupportProtect], [TabExplain], [WhenUse], [Burst], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Endurance] = 수비 위력 증가 / Defense Power Up; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: [StartBattle] Apply 1 [Endurance] to 1 + (highest Reson. / 3) other allies. (once per turn; max 3; prioritizes targets that have [SupportProtect]; includes Unique Assist Defenses as well)\n<style="highlight">[WhenUse] At 6+ ([Burst] on target + [Breath] on self), Coin Power +1</style>
   PL:
10. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061301].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +2 [Breath] Count<style="highlight"></style>
   PL:
11. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061301].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1061301].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count<style="highlight"></style>
   PL:
12. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [StartBattle] 본인을 제외한 아군 1 + (최대 공명 수 / 3)명에게 [Endurance] 1 부여. (턴 당 1회, 최대 3. [SupportProtect]를 보유한 대상에게 우선 부여. 특수 원호 방어[TabExplain] 포함)\n[WhenUse] 대상의 [Burst]과 자신의 [Breath] 합이 6 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 대상의 부정적인 효과가 3개 이상이면, 합 위력 +1</style>
   źródło: Skills_personality-06.json :: dataList[id=1061301].levelList[level=4].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [Endurance], [SupportProtect], [TabExplain], [WhenUse], [Burst], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Endurance] = 수비 위력 증가 / Defense Power Up; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: [StartBattle] Apply 1 [Endurance] to 1 + (highest Reson. / 3) other allies. (once per turn; max 3; prioritizes targets that have [SupportProtect]; includes Unique Assist Defenses)\n[WhenUse] At 6+ ([Burst] on target + [Breath] on self), Coin Power +1\n<style="highlight">[WhenUse] If target has 3+ types of negative effects, Clash Power +1</style>
   PL:
13. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-06.json :: dataList[id=1061301].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +<style="highlight">3</style> [Breath] Count
   PL:
14. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 오혈절지경성[汚血絕志竟成]
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=1].name ; dataList[id=1061302].levelList[level=2].name ; dataList[id=1061302].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 3 · monety: 4 (+3)
   limit: do 80 znaków
   EN: Tarnished Blood's Absolute Cleaver of Ambitions [汚血絕志竟成]
   PL: Tasak ambicji splamionej krwi
15. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] [Breath] 2 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain 2 [Breath]
   PL:
16. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL:
17. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count
   PL:
18. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL:
19. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
20. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL:
21. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Burst]과 자신의 [Breath] 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [Breath] <style="highlight">3</style> 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Burst], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: <style="highlight">[WhenUse] At 6+ ([Burst] on target + [Breath] on self), Coin Power +1</style>\n[WhenUse] Gain <style="highlight">3</style> [Breath]
   PL:
22. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1061302].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count<style="highlight"></style>
   PL:
23. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count<style="highlight"></style>
   PL:
24. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1061302].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL:
25. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Burst] 1 부여</style>
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=2].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [Burst]</style>
   PL:
26. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 4, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=2].coinlist[#3].coindescs[#0].desc ; dataList[id=1061302].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 4, efekt 2 — opis] <style="highlight">피해량 +50%</style>
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=2].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: <style="highlight">Deal +50% damage</style>
   PL:
28. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [Burst] <style="highlight">2</style> 부여
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=2].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Burst]
   PL:
29. [Umiejętność 2 (×2) (ulepszenie 4) — opis] <style="highlight">[StartBattle] 자신을 제외한 이번 턴에 탐식 스킬을 장착한 아군에게 [ShamrockDamageUp] 1 부여 (턴 당 1회)</style>\n<style="highlight">[WhenUse] 대상의 [Burst]과 자신의 [Breath] 합 6 당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=4].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [ShamrockDamageUp], [WhenUse], [Burst], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [ShamrockDamageUp] = 탐식 피해량 증가 / Gluttony DMG Up; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: <style="highlight">[StartBattle] Apply 1 [ShamrockDamageUp] to all other allies that have Gluttony Skills equipped this turn (once per turn)</style>\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Burst] on target + [Breath] on self) (max 2)</style>\n[WhenUse] Gain 3 [Breath]
   PL:
30. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL:
32. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 4, efekt 2 — opis] 피해량 +50%<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal +50% damage<style="highlight"></style>
   PL:
33. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 4, efekt 3 — opis] <style="highlight">크리티컬 피해량 +50%</style>
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: <style="highlight">+50% Damage on Critical Hit</style>
   PL:
34. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 4, efekt 4 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061302].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL:
35. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 흑수들이여 답하라
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=3].name ; dataList[id=1061303].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 10 · monety: 1 (+12)
   limit: do 40 znaków
   EN: Answer Me, Heishou Packs
   PL: Odpowiedzcie mi, Watahy Heishou
36. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 이 스킬은 수비 스킬을 발동시키지 않음\n\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 1 증가\n\n[EndSkill] 현재 행동 가능한 [HeishouComboCount]이 가장 낮은 아군 흑수에게 [HeishouComboCount] 1 부여하고, [HeishouCombo] 명령. (턴 당 1회)\n- [HeishouCombo]이 종료되면, '군주의 길을 열겠다' 사용\n- [HeishouCombo]이 발동하지 않았거나, [HeishouCombo] 종료 전 연계 중인 인격이 흐트러졌거나 사망한 경우, 대신 '혈혈단신, 사생취원' 사용
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=3].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [EndSkill], [HeishouComboCount], [HeishouCombo]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [HeishouComboCount] = 몰아침 / Unrelenting Storm; [HeishouCombo] = 존명 / Exalted Command
   EN: This Skill does not trigger Defense Skills\n\n[WhenUse] Gain 3 [Breath] and +1 [Breath] Count\n\n[EndSkill] Among ally Heishou Pack units that can act, choose 1 unit that has the least [HeishouComboCount] Stack and apply [HeishouComboCount]; then, bestow [HeishouCombo]. (once per turn)\n- After [HeishouCombo] is complete, The Lord of Hongyuan Hong Lu activates 'I Carve the Path of a Lord'\n- If [HeishouCombo] did not activate, or if the combo Identity is Staggered or defeated before [HeishouCombo] is complete, use 'Lonesome Stand: Sacrifice to Claim the Garden' instead
   PL:
37. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 보유한 부정적인 효과 2종류 당 [AttackDown] 1 부여 (최대 3)
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 1 [AttackDown] for every 2 types of negative effect on target (max 3)
   PL:
39. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상이 보유한 주살 1종류 당 [DefenseDown] 1 부여 (최대 3)
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 1 [DefenseDown] for every type of Deathrite on target (max 3)
   PL:
40. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 이 스킬은 수비 스킬을 발동시키지 않음\n\n<style="highlight">[WhenUse] 대상의 [Burst]과 자신의 [Breath] 합 4 당, 코인 위력 +1 (최대 3)</style>\n[WhenUse] [Breath] <style="highlight">5</style> 얻음, [Breath] 횟수 <style="highlight">3</style> 증가\n\n[EndSkill] 현재 행동 가능한 [HeishouComboCount]이 가장 낮은 아군 흑수에게 [HeishouComboCount] 1 부여하고, [HeishouCombo] 명령. (턴 당 1회)\n- [HeishouCombo]이 종료되면, '군주의 길을 열겠다' 사용\n- [HeishouCombo]이 발동하지 않았거나, [HeishouCombo] 종료 전 연계 중인 인격이 흐트러졌거나 사망한 경우, 대신 '혈혈단신, 사생취원' 사용
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=4].desc
   limit: do 820 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Burst], [Breath], [EndSkill], [HeishouComboCount], [HeishouCombo]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise; [EndSkill] = [공격 종료시] / [Attack End]; [HeishouComboCount] = 몰아침 / Unrelenting Storm; [HeishouCombo] = 존명 / Exalted Command
   EN: This Skill does not trigger Defense Skills\n\n<style="highlight">[WhenUse] Coin Power +1 for every 4 ([Burst] on target + [Breath] on self) (max 3)</style>\n[WhenUse] Gain <style="highlight">5</style> [Breath] and +<style="highlight">3</style> [Breath] Count\n\n[EndSkill] Among ally Heishou Pack units that can act, choose 1 unit that has the least [HeishouComboCount] Stack and apply [HeishouComboCount]; then, bestow [HeishouCombo]. (once per turn)\n- After [HeishouCombo] is complete, The Lord of Hongyuan Hong Lu activates 'I Carve the Path of a Lord'\n- If [HeishouCombo] did not activate, or if the combo Identity is Staggered or defeated before [HeishouCombo] is complete, use 'Lonesome Stand: Sacrifice to Claim the Garden' instead
   PL:
41. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상이 보유한 부정적인 효과 2종류 당 [AttackDown] 1 부여 (최대 3)<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [AttackDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: [OnSucceedAttack] Inflict 1 [AttackDown] for every 2 types of negative effect on target (max 3)<style="highlight"></style>
   PL:
43. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 대상이 보유한 주살 1종류 당 [DefenseDown] 1 부여 (최대 3)<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 1 [DefenseDown] for every type of Deathrite on target (max 3)<style="highlight"></style>
   PL:
44. [Umiejętność 4 (×0) (ulepszenia 1,4) — nazwa] 군주의 길을 열겠다
   źródło: Skills_personality-06.json :: dataList[id=1061305].levelList[level=1].name ; dataList[id=1061305].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 6 · monety: 2 (+4)
   limit: do 40 znaków
   EN: I Carve the Path of a Lord
   PL: Wytyczę drogę władcy
45. [Umiejętność 4 (×0) (ulepszenie 1) — opis] [WhenUse] 흑수 필두 인격과 연계했으면, 기본 위력 +1, 코인 위력 +1\n\n[WhenUse] 대상의 [Burst]과 자신의 호흡 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [HeishouComboCountHonglu] 1 당 피해량 +5%\n[EndSkill] [HeishouCombo]을 발동한 흑수 인격에 따라 [HeishouComboCountHonglu] 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061305].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [HeishouComboCountHonglu], [EndSkill], [HeishouCombo], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [HeishouComboCountHonglu] = 흑수환염[黑獣丸染] / Heishou Bolus Contamination [黑獣丸染]; [EndSkill] = [공격 종료시] / [Attack End]; [HeishouCombo] = 존명 / Exalted Command; [Breath] = 호흡 / Poise
   EN: [WhenUse] If this unit activated combo with a Heishou Pack Adept Identity: Base Power +1, Coin Power +1\n\n[WhenUse] At 6+ ([Burst] on target + [Breath] on self), Coin Power +1\n[WhenUse] Deal +5% damage for every [HeishouComboCountHonglu]\n[EndSkill] Gain [HeishouComboCountHonglu] depending on which Heishou Pack Identity activated [HeishouCombo]
   PL:
46. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1061305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-06.json :: dataList[id=1061305].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL:
48. [Umiejętność 4 (×0) (ulepszenie 1) — moneta 2, efekt 2 — opis] [EnemyKill] 아군 흑수 인격 중 정신력이 가장 낮은 대상 2명의 정신력 10을 회복하고, 다음 턴에 [Enhancement] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061305].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [Enhancement]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EnemyKill] For 2 ally Heishou Pack Identities that have the least SP, heal 10 SP and apply 1 [Enhancement] next turn
   PL:
49. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [WhenUse] 흑수 필두 인격과 연계했으면, 기본 위력 +1, 코인 위력 +1\n\n<style="highlight">대상과 자신의 잃은 체력 합 1% 당 피해량 +1% (최대 50%)</style>\n<style="highlight">[WhenUse] 대상의 [Burst]과 자신의 호흡 합 6 당, 코인 위력 +1 (최대 3)</style>\n<style="highlight">[WhenUse] 대상의 부정적인 효과 2개 당 피해량 +10% (최대 30%)</style>\n[WhenUse] [HeishouComboCountHonglu] 1 당 피해량 <style="highlight">+10%</style>\n[EndSkill] [HeishouCombo]을 발동한 흑수 인격에 따라 [HeishouComboCountHonglu] 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061305].levelList[level=4].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Burst], [HeishouComboCountHonglu], [EndSkill], [HeishouCombo]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [HeishouComboCountHonglu] = 흑수환염[黑獣丸染] / Heishou Bolus Contamination [黑獣丸染]; [EndSkill] = [공격 종료시] / [Attack End]; [HeishouCombo] = 존명 / Exalted Command
   EN: [WhenUse] If this unit activated combo with a Heishou Pack Adept Identity: Base Power +1, Coin Power +1\n\n<style="highlight">Deal +1% damage for every 1% (missing HP percentage on target + missing HP percentage on self) (max 50%)</style>\n[WhenUse] <style="highlight">Coin Power +1 for every 6 ([Burst] on target + Poise on self) (max 3)</style>\n<style="highlight">[WhenUse] Deal +10% damage for every 2 types of negative effects on target (max 30%)</style>\n[WhenUse] Deal <style="highlight">+10%</style> damage for every [HeishouComboCountHonglu]\n[EndSkill] Gain [HeishouComboCountHonglu] depending on which Heishou Identity activated [HeishouCombo]
   PL:
50. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061305].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">크리티컬 피해량 +50%</style>
   źródło: Skills_personality-06.json :: dataList[id=1061305].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: <style="highlight">Deal +50% Damage on Critical Hit</style>
   PL:
52. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061305].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [SlashResistDown] 1 부여 (턴 당 1회)</style>
   źródło: Skills_personality-06.json :: dataList[id=1061305].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SlashResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [SlashResistDown] next turn (once per turn)</style>
   PL:
54. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 4 — opis] [EnemyKill] 아군 흑수 인격 중 정신력이 가장 낮은 대상 2명의 정신력 10을 회복하고, 다음 턴에 [Enhancement] 1 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061305].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EnemyKill], [Enhancement]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EnemyKill] For 2 ally Heishou Pack Identities that have the least SP, heal 10 SP and apply 1 [Enhancement] next turn<style="highlight"></style>
   PL:
55. [Umiejętność 5 (×0) (ulepszenia 1,4) — nazwa] 혈혈단신, 사생취원[孑孑單身, 捨生取园]
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=1].name ; dataList[id=1061306].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 6 · monety: 3 (+4)
   limit: do 80 znaków
   EN: Lonesome Stand: Sacrifice to Claim The Garden [孑孑單身, 捨生取园]
   PL: Samotny bój: ofiara, by zdobyć Ogród
56. [Umiejętność 5 (×0) (ulepszenie 1) — opis] 자신의 [HeishouDeathCount] 당 피해량 +10%\n대상과 자신의 잃은 체력 합 1% 당 피해량 +1% (최대 50%)\n[WhenUse] [HeishouDeathCount]이 3 이상이면, 이 스킬 가중치 +1\n[WhenUse] 대상의 [Burst]과 자신의 호흡 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [HeishouComboCountHonglu] 1 당 피해량 +5%
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [HeishouDeathCount], [WhenUse], [Burst], [HeishouComboCountHonglu], [Breath]
   znaczenie tagów: [HeishouDeathCount] = 사중구활[死中求活] / Life from Death [死中求活]; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [HeishouComboCountHonglu] = 흑수환염[黑獣丸染] / Heishou Bolus Contamination [黑獣丸染]; [Breath] = 호흡 / Poise
   EN: Deal +10% damage for every [HeishouDeathCount] on self\nDeal +1% damage for every 1% (missing HP percentage on target + missing HP percentage on self) (max 50%)\n[WhenUse] At 3+ [HeishouDeathCount], gain +1 Atk Weight\n[WhenUse] At 6+ ([Burst] on target + [Breath] on self), Coin Power +1\n[WhenUse] Deal +5% damage for every [HeishouComboCountHonglu]
   PL:
57. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 3, efekt 1 — opis] 대상이 보유한 부정적인 효과 1개 당 피해량 +10% (최대 50%)
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +10% damage for every type of negative effect on target (max 50%)
   PL:
60. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [SlashResistDown] 1 부여 (턴 당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [OnSucceedAttack] Inflict 1 [SlashResistDown] next turn (once per turn)
   PL:
62. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 3, efekt 4 — opis] [EnemyKill] 다음 턴에 [Enhancement] 1 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EnemyKill], [Enhancement]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EnemyKill] Gain 1 [Enhancement] next turn
   PL:
63. [Umiejętność 5 (×0) (ulepszenie 4) — opis] 자신의 [HeishouDeathCount] 당 피해량 +10%\n대상과 자신의 잃은 체력 합 1% 당 피해량 +1% (최대 50%)\n[WhenUse] [HeishouDeathCount]이 3 이상이면, 이 스킬 가중치 +1\n<style="highlight">[WhenUse] 대상의 [Burst]과 자신의 호흡 합 6 당, 코인 위력 +1 (최대 3)</style>\n<style="highlight">[WhenUse] 대상의 부정적인 효과 2개 당 피해량 +10% (최대 30%)</style>\n[WhenUse] [HeishouComboCountHonglu] 1 당 피해량 <style="highlight">+10%</style>
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=4].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [HeishouDeathCount], [WhenUse], [Burst], [HeishouComboCountHonglu], [Breath]
   znaczenie tagów: [HeishouDeathCount] = 사중구활[死中求活] / Life from Death [死中求活]; [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [HeishouComboCountHonglu] = 흑수환염[黑獣丸染] / Heishou Bolus Contamination [黑獣丸染]; [Breath] = 호흡 / Poise
   EN: Deal +10% damage for every [HeishouDeathCount] on self\nDeal +1% damage for every 1% (missing HP percentage on target + missing HP percentage on self) (max 50%)\n[WhenUse] At 3+ [HeishouDeathCount], gain +1 Atk Weight\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Burst] on target + [Breath] on self) (max 3)</style>\n<style="highlight">[WhenUse] Deal +10% damage for every 2 types of negative effects on target (max 30%)</style>\n[WhenUse] Deal <style="highlight">+10%</style> damage for every [HeishouComboCountHonglu]
   PL:
64. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 1 — opis] 대상이 보유한 부정적인 효과 1개 당 피해량 +10% (최대 50%)<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal +10% damage for every type of negative effect on target (max 50%)<style="highlight"></style>
   PL:
67. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [SlashResistDown] 1 부여 (턴 당 1회)<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [SlashResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [OnSucceedAttack] Inflict 1 [SlashResistDown] next turn (once per turn)<style="highlight"></style>
   PL:
69. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 4 — opis] [EnemyKill] 다음 턴에 [Enhancement] <style="highlight">2</style> 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061306].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EnemyKill], [Enhancement]
   znaczenie tagów: [EnemyKill] = [적 처치 시] / [On Kill]; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [EnemyKill] Gain <style="highlight">2</style> [Enhancement] next turn
   PL:
70. [Obrona (ulepszenia 1,4) — nazwa] 흑수이조[黑獣利爪]
   źródło: Skills_personality-06.json :: dataList[id=1061304].levelList[level=1].name ; dataList[id=1061304].levelList[level=4].name
   kontekst: grzech: Glut. · typ: obrona: kontra · moc bazowa: 6 · monety: 1 (+7)
   limit: do 40 znaków
   EN: Heishou Keenclaw [黑獣利爪]
   PL: Ostry szpon Heishou
71. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[StartBattle] 아군 흑수 인격 (최대 공명 수)명에게 [SlashResultUp] 1 부여 (턴 당 1회)\n\n[StartBattle] 대기 인원이 있으면 현재 체력 비율이 가장 낮은 아군 흑수 1명을 지정.\n- 이 스킬 사용 시 지정한 대상에게 [HeishouAttack] 부여, 턴 종료시 [RetreatForCommon]을 명령하고, 퇴각 시 최대 체력의 10%를 회복시킴 (턴 당 1회)\n- 이 효과로 퇴각한 흑수 인격은, 복귀할 인격 중 흑수가 아닌 인격보다 복귀 순서가 빠르게 배치됨\n[StartBattle] 대기 인원이 없으면, 현재 체력 비율이 가장 낮은 아군 흑수 1명에게 [Enhancement] 2 부여 (턴 당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061304].levelList[level=1].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [StartBattle], [SlashResultUp], [HeishouAttack], [RetreatForCommon], [Enhancement]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [SlashResultUp] = 참격 위력 증가 / Slash Power Up; [HeishouAttack] = 뜻에 따라, 베겠습니다. / Your Will Guides My Blade.; [RetreatForCommon] = 전장 퇴각 / Battlefield Retreat; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [DuelCounter]\n[StartBattle] Apply 1 [SlashResultUp] to (highest Reson.) Heishou Pack Identity allies (once per turn)\n\n[StartBattle] If there are Backup Units, select 1 ally Heishou that has the least HP percentage.\n- Upon using this Skill, apply [HeishouAttack] to the selected ally, command [RetreatForCommon], and heal 10% of their HP upon Retreating (once per turn)\n- The Heishou Pack Identity who Retreated due to this effect will be placed earlier in the Return line than non-Heishou Identities\n[StartBattle] If there are no Backup Units, apply 2 [Enhancement] to 1 ally Heishou that has the least HP percentage (once per turn)
   PL:
72. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[StartBattle] 아군 흑수 인격 (최대 공명 수)명에게 [SlashResultUp] 1 부여 (턴 당 1회)\n\n[StartBattle] 대기 인원이 있으면 현재 체력 비율이 가장 낮은 아군 흑수 1명을 지정.\n- 이 스킬 사용 시 지정한 대상에게 [HeishouAttack] 부여, 턴 종료시 [RetreatForCommon]을 명령하고, 퇴각 시 최대 체력의 10%를 회복시킴 (턴 당 1회)\n- 이 효과로 퇴각한 흑수 인격은, 복귀할 인격 중 흑수가 아닌 인격보다 복귀 순서가 빠르게 배치됨\n[StartBattle] 대기 인원이 없으면, 현재 체력 비율이 가장 낮은 아군 흑수 1명에게 [Enhancement] 2 부여 (턴 당 1회)<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061304].levelList[level=4].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [SlashResultUp], [HeishouAttack], [RetreatForCommon], [Enhancement]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [SlashResultUp] = 참격 위력 증가 / Slash Power Up; [HeishouAttack] = 뜻에 따라, 베겠습니다. / Your Will Guides My Blade.; [RetreatForCommon] = 전장 퇴각 / Battlefield Retreat; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: [DuelCounter]\n[StartBattle] Apply 1 [SlashResultUp] to (highest Reson.) Heishou Pack Identity allies (once per turn)\n\n[StartBattle] If there are Backup Units, select 1 ally Heishou that has the least HP percentage.\n- Upon using this Skill, apply [HeishouAttack] to the selected ally, command [RetreatForCommon], and heal 10% of their HP upon Retreating (once per turn)\n- The Heishou Pack Identity who Retreated due to this effect will be placed earlier in the Return line than non-Heishou Identities\n[StartBattle] If there are no Backup Units, apply 2 [Enhancement] to 1 ally Heishou that has the least HP percentage (once per turn)<style="highlight"></style>
   PL:
74. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061304].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [Obrona (ulepszenie 1) — nazwa] 호위
   źródło: Skills_personality-06.json :: dataList[id=1061307].levelList[level=1].name
   kontekst: grzech: Glut. · typ: obrona: blok · moc bazowa: 2 · monety: 1 (+8)
   limit: do 40 znaków
   EN: Lordsguard
   PL: Straż
76. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n이 스킬은 해당 스킬을 사용하는 캐릭터의 원호 방어로만 취급되며,\n[SupportProtect] 효과 발동을 체크하는 다른 캐릭터의 효과를 발동시키지 않음.\n[WhenUse] 대상의 부정적인 효과가 3개 이상이면, 합 위력 +1
   źródło: Skills_personality-06.json :: dataList[id=1061307].levelList[level=1].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [SupportProtect], [WhenUse], [TabExplain]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]
   EN: [CanDuelGuard]\nThis Skill counts as Assist Defense[TabExplain] only for the unit that uses the Skill, and does not trigger the effects of other characters that have conditionals that check for [SupportProtect] activation.\n[WhenUse] If target has 3+ types of negative effects, Clash Power +1
   PL:
77. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061307].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Pasywka bojowa (od ulepszenia 1) — nazwa] 흑수군주
   źródło: Passives.json :: dataList[id=1061302].name
   limit: do 40 znaków
   EN: The Heishou Lord
   PL: Władca Heishou
79. [Pasywka bojowa (od ulepszenia 1) — opis] 자신을 제외한 아군 인격이 대기해제 또는 복귀했으면, 정신력을 10 회복하고, 전투 시작시 스킬 1로 무작위 대상에게 일방공격 명령\n- 해당 아군이 흑수 또는 가씨 가문 소속이면 대신 정신력을 20 회복하고, 전투 시작시 기본 스킬 3으로 무작위 대상에게 일방공격 명령 (인격 당 전투 당 2회)\n\n스테이지 시작 시, 대기 인원을 포함하여 편성된 흑수 인격 1명 당 [HeishouSynergy] 1 얻음\n\n전투에서 흑수 인격이 사망 시, 정신력을 20 회복하고, [HeishouDeathCount] 버프 1 얻음\n(자신이 퇴각 상태여도 적용)\n[HeishouComboCountHonglu] 1 당 피해량 +5% (최대 55%)
   źródło: Passives.json :: dataList[id=1061302].desc
   limit: do 930 znaków
   tokeny: zachowaj dokładnie: \n, [HeishouSynergy], [HeishouDeathCount], [HeishouComboCountHonglu]
   znaczenie tagów: [HeishouSynergy] = 모든 흑수의 주인 / Leash-holder of All Heishou; [HeishouDeathCount] = 사중구활[死中求活] / Life from Death [死中求活]; [HeishouComboCountHonglu] = 흑수환염[黑獣丸染] / Heishou Bolus Contamination [黑獣丸染]
   EN: When other ally units Substitute in or Return to the battlefield, they heal 10 SP; then, at Combat Start, command them to use Skill 1 as an Unopposed Attack against a random enemy\n- If the said ally is a Heishou Pack or a Jia Family unit, activate the following instead: heal 20 SP; then, at Combat Start, command them to use their base Skill 3 as an Unopposed Attack against a random enemy (2 times per Encounter per Identity)\n\nEncounter Start: gain 1 [HeishouSynergy] for every Heishou Pack Identity in the Team, including Backup Units\n\nWhen Heishou Units are killed in an Encounter, heal 20 SP and gain 1 [HeishouDeathCount] (activates even when this unit has Retreated)\n\nDeal +5% damage for every 1 [HeishouComboCountHonglu] (max 55%)
   PL:
80. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] [HeishouComboCountHonglu] 비례 피해량이 증가
   źródło: Passives.json :: dataList[id=1061302].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [HeishouComboCountHonglu]
   znaczenie tagów: [HeishouComboCountHonglu] = 흑수환염[黑獣丸染] / Heishou Bolus Contamination [黑獣丸染]
   EN: Deal more damage based on [HeishouComboCountHonglu]
   PL:
81. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Glut.) — nazwa] 더러운 피마저 받아들이고, 누군가의 피를 묻혀가며 뜻을 이룬다.
   źródło: Passives.json :: dataList[id=1061301].name
   limit: do 90 znaków
   EN: Embrace the Tarnished Blood and Exsanguinate Others For the Cause.
   PL: Przyjmij nawet splamioną krew i osiągnij cel, brocząc cudzą krwią.
82. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Glut.) — opis] 전투 시작시 자신이 수비스킬을 장착하지 않고 일방공격 당할 예정이면, [SupportProtect] 수치가 가장 낮은 무작위 흑수 아군 (최대 공명 수 / 3)명에게 [HeishouSupportProtect] 1 부여. (최대 2명, 인격 당 1회. [SupportProtect]를 획득하는 스킬 보유 인격 제외)\n\n이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고 해당 턴 동안 체력이 1로 유지되며, [CondensedBlood] 1 얻음 (전투 당 1회)\n\n자신의 [CondensedBlood] 1 당 스킬 피해량 +3%\n\nE.G.O 스킬 ‘오혈읍루 - 종’ 발동 시, 공격 종료시 사망 효과가 발동하지 않고 최대 체력의 60% 회복. 다음 턴부터 매 턴 시작시마다 [AttackDmgUp] 1 얻음 (전투 당 1회)
   źródło: Passives.json :: dataList[id=1061301].desc
   limit: do 1080 znaków
   tokeny: zachowaj dokładnie: \n, [SupportProtect], [HeishouSupportProtect], [CondensedBlood], [AttackDmgUp], [TabExplain]
   znaczenie tagów: [SupportProtect] = 원호 방어 / Assist Defense; [HeishouSupportProtect] = 호위 / Lordsguard; [CondensedBlood] = 오혈 / Tarnished Blood; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Combat Start: If this unit did not equip a Defense Skill and is about to take an Unopposed Attack, apply 1 [HeishouSupportProtect] to (highest Reson. / 3) random Heishou Pack allies that have the least [SupportProtect] Stacks (max 2 allies; once per Identity; excludes Identities that have Skills that gain [SupportProtect])\n\nIn this Encounter, when this unit takes damage that brings their HP down to 0, nullify that damage; then, this unit's HP cannot drop below 1 for the turn, and it gains 1 [CondensedBlood] (once per Encounter)\n\nThis unit's Skills deal +3% damage for every [CondensedBlood] on self\n\nWhen activating the E.G.O Skill 'Tears[TabExplain] of the Tarnished Blood[TabExplain] - The End', nullify the death effect in its Attack End effects; instead, heal 60% HP. Starting next turn, gain 1 [AttackDmgUp] at every Turn Start (once per Encounter)
   PL:
83. [Pasywka bojowa (od ulepszenia 2, posiadane 5× Glut.) — podsumowanie] 체력이 0이 되는 피해를 받으면 사망하지 않고 [CondensedBlood] 얻음\n'오혈읍루-종' 발동 시 사망 효과를 무시하고 체력 회복, [AttackDmgUp] 얻음
   źródło: Passives.json :: dataList[id=1061301].summary
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [CondensedBlood], [AttackDmgUp], [TabExplain]
   znaczenie tagów: [CondensedBlood] = 오혈 / Tarnished Blood; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: When taking damage that brings this unit's HP to 0, nullify death, and gain [CondensedBlood]\nWhen activating 'Tears[TabExplain] of the Tarnished Blood[TabExplain]', nullify death, heal HP, and gain [AttackDmgUp]
   PL:
84. [Pasywka wsparcia (od ulepszenia 3, posiadane 6× Glut.) — nazwa] 꼬리는 밟히지 말고 처리해주세요.
   źródło: Passives.json :: dataList[id=1061321].name
   limit: do 50 znaków
   EN: Please be traceless in your deeds.
   PL: Proszę nie zostawiać śladów.
85. [Pasywka wsparcia (od ulepszenia 3, posiadane 6× Glut.) — opis] 현재 체력 비율이 가장 낮은 인격이 적에게 가하는 피해량 +(대상이 보유한 주살 종류 x 3)% (최대 15%)
   źródło: Passives.json :: dataList[id=1061321].desc
   limit: do 170 znaków
   EN: Identity that has the least current HP percentage: Deal +(types of Deathrites on target x 3)% damage against the enemy (max 15%)
   PL:
86. [Kwestia głosowa [get_10613_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=get_10613_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
87. [Kwestia głosowa [get_10613_1] (Identity Acquisition)] 홍원의 가장 높은 곳에선… 대관원이 이렇게 보이는군요? 후후, 이제… 겉치레는 그만두도록 하지.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=get_10613_1].dlg
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: So this is what Daguanyuan looks like from the zenith of Hongyuan, huh? Fuhu, then I suppose...\n... I have need of this pretense no longer.
   PL: Więc tak wygląda Daguanyuan z najwyższego miejsca w Hongyuan? Hm, hm.\nA teraz… dość już pozorów.
88. [Kwestia głosowa [lobby_morning_10613_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=lobby_morning_10613_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
89. [Kwestia głosowa [lobby_morning_10613_1] (Morning Greeting)] 지나치게 긴 시간이었죠. 매일 아침 할머니께 문안 인사를 올리고, 말라 비틀어진 어르신들에게 방긋방긋 웃으며 재롱을…. 하. 부리고. 더 이상, 그럴 일 없을 터.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=lobby_morning_10613_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It was too long. Every morning, I'd go greet my grandmother, pay my respects to those desiccated elders with a false, insouciant smile and... hah. Entertain them.\nBut no more.
   PL: To trwało zdecydowanie za długo. Co rano składać babci wyrazy szacunku, uśmiechać się słodko do wyschniętych starców i zabawiać ich… Ha. Zabawiać.\nWięcej tego nie będzie.
90. [Kwestia głosowa [lobby_noon_10613_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=lobby_noon_10613_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
91. [Kwestia głosowa [lobby_noon_10613_1] (Afternoon Greeting)] 기뻤던 일도, 즐거웠던 일도, 그날 보았던 끔찍한 것을 잊고자 모두 묻었지.\n이제 와서 그걸 파낸다 한들 무엇도 남지 않아 텅 비어있을 뿐이다. 썩어 곪아 빛을 잃은 내 왼쪽 눈구멍처럼.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=lobby_noon_10613_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All that has ever brought me happiness and joy... I buried them beyond the veil of oblivion, beside the horrid memories of that day.\nWhy exhume it now, when I will find only a hollow grave there—an empty chasm, like my rotting, festering left eye socket?
   PL: Wszystko, co mnie cieszyło i co sprawiało mi radość, zakopałem, żeby zapomnieć o tym, co widziałem tamtego dnia.\nJeśli teraz to odkopię, nic tam nie zostało, tylko pustka. Jak mój zgniły, ropiejący lewy oczodół, z którego uszło światło.
92. [Kwestia głosowa [lobby_night_10613_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=lobby_night_10613_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
93. [Kwestia głosowa [lobby_night_10613_1] (Evening Greeting)] 밤이 되면 눈이 지끈거리니 신경을 거스르지 말라 명령했을 텐데.\n…나가라. 이런 실수로 목을 베기엔 이미 홍원에 쌓인 시체의 산이 천장에 닿고도 남더군.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=lobby_night_10613_1].dlg
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Have I not commanded that you do not disturb me at night, when this lingering pain haunts my eye?\nLeave. Hongyuan has already seen too much death for me to execute you for this failing. The bodies I felled could form a mountain to reach the iron sky.
   PL: Rozkazałem chyba, by nocą, kiedy łupie mnie w oku, nie działać mi na nerwy.\n…Wynoś się. Gdybym ścinał za każdy taki błąd… góra trupów w Hongyuan i tak już sięga sufitu z nawiązką.
94. [Kwestia głosowa [smalltalk_10613_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=smalltalk_10613_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
95. [Kwestia głosowa [smalltalk_10613_1] (Chatter #1)] 이제 더는 대관원에 어르신이라는 것들이 돌보는 가주는 없다. 홍원을 쥐고 흔들던 4대 가문의 명판도 모두 바닥에 떨어질 것이다. 지금부터는… 내가 홍원을 다스리는 유일한 군주다.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=smalltalk_10613_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The seat of Daguanyuan's Hierarch, beholden to the cretins they revered as elders, is no more. I will wrest the banners of the four great houses that once manipulated Hongyuan to their whims and cast them in the dirt.\nHenceforth... I shall be the sole, absolute lord of Hongyuan.
   PL: W Daguanyuan nie ma już głowy rodu, którą niańczą tak zwani Starsi. Tablice czterech wielkich rodów, które trzęsły Hongyuan, też spadną na ziemię.\nOd teraz… jestem jedynym Władcą, który rządzi Hongyuan.
96. [Kwestia głosowa [smalltalk_10613_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=smalltalk_10613_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
97. [Kwestia głosowa [smalltalk_10613_2] (Chatter #2)] 이 붕대가 그렇게… 궁금하신가 보군요. 훗. 있잖아요, 원래부터 이렇게 붉지는 않았어요. 그저 평범한 붕대를 두르고 있었거든요.\n근데… 자꾸만 눈구멍에서 검고 냄새나는 더러운 피가 나오는 거야. 멎지도 않고, 틀어막혀지지도 않고. 그래서 늘… 붉어.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=smalltalk_10613_2].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You're that curious about these bandages...? Heh, okay. They weren't always this red, you know? These used to be just bandages.\nBut... this hollow where the eye used to be never stops weeping this black, putrid blood, and try as I might... I could never stanch it. So they're always... drenched in this shade of red.
   PL: Aż tak… ciekawi pana ten bandaż? Hm. Wie pan, wcale nie był od początku taki czerwony. Nosiłem zwykły bandaż.\nTylko że… z oczodołu ciągle sączy się czarna, cuchnąca, plugawa krew. Nie ustaje i nie da się jej zatamować. Dlatego zawsze jest… czerwony.
98. [Kwestia głosowa [smalltalk_10613_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=smalltalk_10613_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
99. [Kwestia głosowa [smalltalk_10613_3] (Chatter #3)] 그래… 당신들까지 하면 십이흑수가 전부 모인거겠지. 처음부터 반항하지 말고 내 말을 들었으면 좋았잖아. 괜히 흑수 숫자만 줄었군…\n내일은 직접 흑수 선인들을 만나봐야겠다. 너희 필두라는 것들하고는 진짜 '이야기'가 안되니까.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=smalltalk_10613_3].dlg
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ah... with you in my hands, the twelve branches of the Heishou are now mine. Why did you resist, hm? You've cost me the precious Heishou...\nI shall visit the Heishou-Xianren tomorrow myself. I can't seem to have any real 'dialogue' with you Adepts.
   PL: No proszę… z wami mam już wszystkie dwanaście Gałęzi Heishou. Lepiej było od początku nie stawiać oporu i słuchać. Na próżno tylko ubyło Heishou…\nJutro sam pójdę do Niebiańskich Starszych Heishou. Z wami, tak zwanymi Przodownikami, naprawdę nie da się ‘porozmawiać’.
100. [Kwestia głosowa [smalltalk_10613_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=smalltalk_10613_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
101. [Kwestia głosowa [smalltalk_10613_4] (Post-Uptie Chat 1)] 그날, 공가가 멸하던 날. 가증스러운 옥을 내 손으로 쑤셔 뽑아내고 나니, 옥빛 천이 붉게 물들었더군.\n가씨 가문의 보옥을 들어낸 자리에는 붉은 눈물만 하염없이 흘렀지. …홍루(紅露). 그렇기에 홍루인 거다.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=smalltalk_10613_4].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On the day ruin came to the Kong Family, I plucked this abominable jade out of my eye, tainting this once jade-hued cloth red.\nThe hollow where the precious jade of the Jia family once lay wept bloody tears like... crimson dewdrops(紅露 - Hóng Lù). Thus, Hong Lu it is.
   PL: Tamtego dnia, gdy ginął ród Kong, własną ręką wydłubałem ten obmierzły nefryt, a nefrytowa tkanina zabarwiła się na czerwono.\nTam, skąd wyjęto nefryt rodu Jia, płynęły tylko bez końca czerwone łzy. …Czerwona rosa. Dlatego Hong Lu.
102. [Kwestia głosowa [smalltalk_10613_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=smalltalk_10613_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
103. [Kwestia głosowa [smalltalk_10613_5] (Post-Uptie Chat 2)] 홍원에 이전과 같은 4대 가문은 존재하지 않는다. 너희는 무수한 군중의 일원일 뿐, 군주가 아닌 자는 그 누구의 위에도 설 수 없다.\n선택해라. 가문의 이름 아래 몰락할 것인지. 홍원의 뜻 아래 번영할 것인지.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=smalltalk_10613_5].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The four great houses are no more—you are now nothing more than insignificant nobodies, to disappear amongst the teeming masses, for the Lord of Hongyuan rules alone.\nThus, choose now: fall, swathed in the banners of your families, or prosper, beneath Hongyuan's will.
   PL: W Hongyuan nie ma już czterech wielkich rodów takich jak dawniej. Jesteście jedynie cząstką niezliczonego tłumu, a kto nie jest Władcą, ten nie stanie ponad nikim.\nWybierajcie. Upaść pod imieniem swego rodu. Czy rozkwitnąć pod wolą Hongyuan.
104. [Kwestia głosowa [neglect_10613_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=neglect_10613_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
105. [Kwestia głosowa [neglect_10613_1] (Idle)] …그림자에 숨어있으면 내가 모를 줄 알았나 보군. 후… 이 짓도 신물 나.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=neglect_10613_1].dlg
   limit: do 120 znaków
   EN: ... Did you expect shadows to hide you from my sight? Hmmh... I grow tired of this.
   PL: …Myślałeś, że jak schowasz się w cieniu, to cię nie zauważę? Ech… Mam już tego dość.
106. [Kwestia głosowa [gacksung_10613_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=gacksung_10613_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
107. [Kwestia głosowa [gacksung_10613_1] (Uptying)] 각 필두는 들어라. 너희의 주군은 지금, 몹시도… 불쾌함을 참을 수 없다.\n이들에게 가르쳐라. 군주에게 역성의 검을 드는 자, 어떤 결말을 맞이하는지.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=gacksung_10613_1].dlg
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Adepts of each Branch shall heed me: your Lord finds this present circumstance... utterly vexing.\nEducate them. Teach them what conclusion awaits those who dare wield the blade of rebellion to recalcitrate against their Lord.
   PL: Słuchajcie, Przodownicy wszystkich Gałęzi. Wasz pan nie może teraz znieść… tej przykrości.\nNauczcie ich. Jaki koniec czeka tych, którzy podnoszą miecz buntu na Władcę.
108. [Kwestia głosowa [formation_10613_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=formation_10613_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
109. [Kwestia głosowa [formation_10613_1] (Deployment)] 군주가 나선다.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=formation_10613_1].dlg
   limit: do 120 znaków
   EN: The Lord of Hongyuan marches to war.
   PL: Władca rusza.
110. [Kwestia głosowa [battleentry_10613_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battleentry_10613_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
111. [Kwestia głosowa [battleentry_10613_1] (Stage Entry)] 내 명을 들은 십이수(十二獸), 결집이다.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battleentry_10613_1].dlg
   limit: do 120 znaków
   EN: Heed my command, twelve beasts(十二獸)—assemble.
   PL: Dwanaście Bestii, które słyszycie mój rozkaz: zbiórka.
112. [Kwestia głosowa [battle_select_10613_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_select_10613_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
113. [Kwestia głosowa [battle_select_10613_1] (Viewed in Battle)] 피로 다스리지.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_select_10613_1].dlg
   limit: do 120 znaków
   EN: I rule with blood.
   PL: Rządzę krwią.
114. [Kwestia głosowa [battle_endcommand_10613_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_endcommand_10613_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
115. [Kwestia głosowa [battle_endcommand_10613_1] (Commencing Attack)] 짐승들의 재갈을 풀겠다.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_endcommand_10613_1].dlg
   limit: do 120 znaków
   EN: Unleash the beasts.
   PL: Zdejmę bestiom wędzidła.
116. [Kwestia głosowa [battle_enemy_break_10613_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_enemy_break_10613_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
117. [Kwestia głosowa [battle_enemy_break_10613_1] (Enemy Stagger)] 고작 이 정도 탁류에 허덕이나…
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_enemy_break_10613_1].dlg
   limit: do 120 znaków
   EN: To let oneself be shaken by this siltcurrent...
   PL: Tak niewielki mętny nurt, a ty już się dławisz…
118. [Kwestia głosowa [battle_break_10613_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_break_10613_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
119. [Kwestia głosowa [battle_break_10613_1] (Staggered)] …무엄하군.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_break_10613_1].dlg
   limit: do 120 znaków
   EN: ... Such insolence.
   PL: …Co za zuchwałość.
120. [Kwestia głosowa [battle_kill_10613_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_kill_10613_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
121. [Kwestia głosowa [battle_kill_10613_1] (Enemy Killed)] 넌, 푸름을 틔울 수도 없겠구나.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_kill_10613_1].dlg
   limit: do 120 znaków
   EN: Never shall the green within you wake.
   PL: W tobie już nic się nie zazieleni.
122. [Kwestia głosowa [battle_dead_10613_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_dead_10613_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
123. [Kwestia głosowa [battle_dead_10613_1] (Death)] 지나온 길을 생각하면… 이 또한… 내가 걸어야만 하는 길… 이겠지.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_dead_10613_1].dlg
   limit: do 120 znaków
   EN: Reflecting back on the road that’s led me here, this is… but another path that I must take…
   PL: Kiedy pomyślę o drodze, którą przeszedłem… to też… droga, którą muszę przejść… pewnie.
124. [Kwestia głosowa [choice_success_p_10613_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=choice_success_p_10613_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
125. [Kwestia głosowa [choice_success_p_10613_2] (Check Passed)] 아는 것을 모른체 할 수는 없으니.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=choice_success_p_10613_2].dlg
   limit: do 120 znaków
   EN: I will not pretend ignorance before understanding.
   PL: Nie mogę udawać, że nie wiem tego, co wiem.
126. [Kwestia głosowa [choice_fail_n_10613_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=choice_fail_n_10613_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
127. [Kwestia głosowa [choice_fail_n_10613_1] (Check Failed)] 모르는 걸 안다고 해선 안됐나.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=choice_fail_n_10613_1].dlg
   limit: do 120 znaków
   EN: Pretense of understanding may not have been a wise decision.
   PL: Nie trzeba było udawać, że wiem to, czego nie wiem?
128. [Kwestia głosowa [battle_clear_10613_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_clear_10613_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
129. [Kwestia głosowa [battle_clear_10613_1] (Victory Cry)] 흑수는 그 세를 물러라. 대관원의 해충들은 여기까지다. 그저 목숨을 부지하려 벌벌 기는 가증스러운 것들. 그대로… 홍원의 밑거름이나 되어라.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_clear_10613_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Withdraw now, Heishou of mine. The infestation from Daguanyuan shall reign no more.\nI hold you in odium, you hateful vermin whose sole pursuit in life is to cling to it; die, and become manure for Hongyuan's growth.
   PL: Heishou, cofnąć siły. Na tym koniec ze szkodnikami Daguanyuan. Obmierzłe stworzenia, co pełzają w drżeniu, by ocalić skórę.\nNiech staną się… nawozem dla Hongyuan.
130. [Kwestia głosowa [battle_clear_ex_10613_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_clear_ex_10613_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
131. [Kwestia głosowa [battle_clear_ex_10613_1] (Extra Conditions Fulfilled)] 또 한 줄, 길을 남겼군. 핏물진 길일 뿐이지만… 세월이 지나면 홍원은 그제야 알게 되겠지. 이 홍루가 무얼 바꾸었는지를.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_clear_ex_10613_1].dlg
   limit: do 210 znaków
   EN: Yet another line is drawn: the stroke opens a path anew, blood as its ink... but with time, Hongyuan shall learn how I, Hong Lu, have reshaped this land's destiny.
   PL: Znów kreska, znów kawałek drogi. Drogi zbroczonej krwią, ale… z czasem Hongyuan wreszcie zrozumie, co zmienił ten oto Hong Lu.
132. [Kwestia głosowa [battle_defeat_10613_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_defeat_10613_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
133. [Kwestia głosowa [battle_defeat_10613_1] (Defeat Wail)] 예전부터 한 번에 되는 일이 없었지. 대관원을 나선 이후부터 언제나, 줄곧. 그러니 될 때 까지 피를 흘리고 치고 박으면 그만이다. 나의 독기는 차고 넘치니까.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Monarch_10613.json :: dataList[id=battle_defeat_10613_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When has the first attempt ever perfected anything?\nNever, not once since I departed Daguanyuan. I need only bleed and struggle until it is over.\n... I have more than enough venom to see it through, after all.
   PL: Od dawna nic nie udawało się za pierwszym razem.\nZawsze, odkąd opuściłem Daguanyuan. Więc trzeba krwawić i bić się, aż się uda. Zawziętości mam aż nadto.

## [000] The House of Spiders: The Ring Nursefather — Hong Lu — 거미집 약지 아비
- ID Tożsamości: `10614` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 66 · szybkość: 4–5 / 4–6 / 4–7 / 4–7
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Bleed, Charge

134. [Karta Tożsamości — tytuł] 거미집\n약지 아비
   źródło: Personalities.json :: dataList[id=10614].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The House of Spiders:\nThe Ring Nursefather
   PL: Dom Pająków:\nOjciec Serdecznego Palca
135. [Karta Tożsamości — nazwa] 홍루
   źródło: Personalities.json :: dataList[id=10614].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Karta Tożsamości — nazwa z tytułem] 홍루
   źródło: Personalities.json :: dataList[id=10614].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Karta Tożsamości — opis] 홍루의 열네번째 인격
   źródło: Personalities.json :: dataList[id=10614].desc
   limit: do 120 znaków
   EN: Hong Lu's 14th Identity
   PL:
138. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 해체
   źródło: Skills_personality-06.json :: dataList[id=1061401].levelList[level=1].name ; dataList[id=1061401].levelList[level=2].name ; dataList[id=1061401].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Anatomize
   PL: Rozbiór
139. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-06.json :: dataList[id=1061401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL:
140. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [DefenseDown] 2 부여 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061401].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1061401].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1061401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 2 [DefenseDown] next turn (once per turn)
   PL:
141. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [DefenseUp] 2 얻음 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061401].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1061401].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1061401].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: [OnSucceedAttack] Gain 2 [DefenseUp] next turn (once per turn)
   PL:
142. [Umiejętność 1 (×3) (ulepszenie 2) — opis] 대상의 부정적인 효과 1개당, 피해량 +5% (최대 20%)\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)
   źródło: Skills_personality-06.json :: dataList[id=1061401].levelList[level=2].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: Deal +5% damage for every type of negative effect on target (max 20%)\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)
   PL:
143. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-06.json :: dataList[id=1061401].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL:
144. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 대상의 부정적인 효과 1개당, 피해량 +<style="highlight">10</style>% (최대 <style="highlight">30</style>%)\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)
   źródło: Skills_personality-06.json :: dataList[id=1061401].levelList[level=4].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: Deal +<style="highlight">10</style>% damage for every type of negative effect on target (max <style="highlight">30</style>%)\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max <style="highlight">3</style>)
   PL:
145. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_personality-06.json :: dataList[id=1061401].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL:
146. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 재료획득 - 피로 목욕하는 오브제
   źródło: Skills_personality-06.json :: dataList[id=1061402].levelList[level=1].name ; dataList[id=1061402].levelList[level=2].name ; dataList[id=1061402].levelList[level=4].name
   kontekst: grzech: Envy · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 60 znaków
   EN: Gather Ingredient - Blood-bathed Objet
   PL: Pozyskanie materiału - objet skąpany we krwi
147. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-06.json :: dataList[id=1061402].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL:
148. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1061402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL:
149. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061402].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1061402].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1061402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn (once per turn)
   PL:
150. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061402].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1061402].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1061402].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Gain 1 [Agility] next turn (once per turn)
   PL:
151. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeBodyArt] 횟수 4 증가
   źródło: Skills_personality-06.json :: dataList[id=1061402].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1061402].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1061402].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeBodyArt]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient
   EN: [OnSucceedAttack] Gain +4 [ChargeBodyArt] Count
   PL:
152. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상의 부정적인 효과가 5개 이상이면, 대상에게 ‘설치 미술 제 3호 ‘간이늑골’’ 사용 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061402].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1061402].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1061402].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] If target has 5+ types of negative effects, use "Installation Art no. 3: Improvised Ribcage" Skill against the target (once per turn)
   PL:
153. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">대상의 부정적인 효과 1개당, 피해량 +5% (최대 20%)</style>\n<style="highlight">[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-06.json :: dataList[id=1061402].levelList[level=2].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: <style="highlight">Deal +5% damage for every type of negative effect on target (max 20%)</style>\n<style="highlight">[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)</style>\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL:
154. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061402].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1061402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL:
155. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 대상의 부정적인 효과 1개당, 피해량 +<style="highlight">10</style>% (최대 <style="highlight">30</style>%)\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 <style="highlight">4</style>)\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-06.json :: dataList[id=1061402].levelList[level=4].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Deal +<style="highlight">10</style>% damage for every type of negative effect on target (max <style="highlight">30</style>%)\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max <style="highlight">4</style>)\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL:
156. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 티비아의 멜로디 - 해체된 것이 해체되지 않은 것을 해체하는 것
   źródło: Skills_personality-06.json :: dataList[id=1061403].levelList[level=3].name ; dataList[id=1061403].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 4 · monety: 4 (+3)
   limit: do 90 znaków
   EN: Tibia's Melody - Anatomization of the Unanatomized by the Anatomized
   PL: Melodia Tibii - rozebrane rozbiera nierozebrane
157. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +30% (집중 전투인 경우, 부위로 판정)\n[WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 최대 20까지 소모하고 아래 효과 적용\n- 최종 위력 +2\n- 소모한 수치 1당, 피해량 +1%\n- [ChargeBodyArt]가 3/5 이상이면, 공격 가중치 +1/+2\n- 모든 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-06.json :: dataList[id=1061403].levelList[level=3].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n[WhenUse] Final Power +1 for every 4 [Laceration] on the main target (max 2)\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume up to 20 [ChargeBodyArt] Count and gain the following effects:\n- Final Power +2\n- Deal +1% damage for every [ChargeBodyArt] Count consumed\n- At 3+/5+ [ChargeBodyArt], gain +1/+2 Atk Weight\n- Convert all Coins on this Skill to [SuperCoin]s
   PL:
158. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-06.json :: dataList[id=1061403].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061403].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1061403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
160. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061403].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1061403].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061403].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1061403].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AttackDmgDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AttackDmgDown] = 피해량 감소 / Damage Down
   EN: [OnSucceedAttack] Inflict 1 [AttackDmgDown] next turn (once per turn)
   PL:
162. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [SlashDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061403].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1061403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: [OnSucceedAttack] Gain 1 [SlashDamageUp] next turn (once per turn)
   PL:
163. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] 대상의 부정적인 효과 1개당, 피해량 +5% (최대 30%)
   źródło: Skills_personality-06.json :: dataList[id=1061403].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1061403].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +5% damage for every type of negative effect on target (max 30%)
   PL:
164. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1061403].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1061403].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +30% (집중 전투인 경우, 부위로 판정)\n[WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 최대 20까지 소모하고 아래 효과 적용\n- 최종 위력 +2\n- 소모한 수치 1당, 피해량 +1%\n- [ChargeBodyArt]가 3/5 이상이면, 공격 가중치 +1/+2\n- 모든 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-06.json :: dataList[id=1061403].levelList[level=4].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n[WhenUse] Final Power +1 for every 4 [Laceration] on the main target (max <style="highlight">3</style>)\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume up to 20 [ChargeBodyArt] Count and gain the following effects:\n- Final Power +2\n- Deal +1% damage for every [ChargeBodyArt] Count consumed\n- At 3+/5+ [ChargeBodyArt], gain +1/+2 Atk Weight\n- Convert all Coins on this Skill to [SuperCoin]s
   PL:
166. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_personality-06.json :: dataList[id=1061403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Umiejętność 4 (×0) (ulepszenia 2,4) — nazwa] 우린 피와 살을 사랑한답니다
   źródło: Skills_personality-06.json :: dataList[id=1061405].levelList[level=2].name ; dataList[id=1061405].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 4 · monety: 1 (+4)
   limit: do 60 znaków
   EN: My, How We Love the Flesh and the Blood
   PL: Ach, jakże kochamy krew i ciało
168. [Umiejętność 4 (×0) (ulepszenie 2) — opis] [CantIdentify]\n[CantDuel]\n이 스킬은 아래 효과가 적용됨\n- 수비 스킬을 발동시키지 않음\n- 외부 효과로 재사용 할 수 없음\n- 공격이 적중하지 않음\n[WhenUse] 대상에게 [AttackUp] 4 부여
   źródło: Skills_personality-06.json :: dataList[id=1061405].levelList[level=2].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [CantDuel], [WhenUse], [AttackUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [CantIdentify]\n[CantDuel]\nThis Skill has the following properties:\n- Does not trigger Defense Skills\n- External effects cannot trigger this Skill to be Reused\n- Its attack does not hit\n[WhenUse] Apply 4 [AttackUp] on target
   PL:
169. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [CantIdentify]\n[CantDuel]\n이 스킬은 아래 효과가 적용됨\n- 수비 스킬을 발동시키지 않음\n- 외부 효과로 재사용 할 수 없음\n- 공격이 적중하지 않음\n[WhenUse] 대상에게 [AttackUp] 6 부여
   źródło: Skills_personality-06.json :: dataList[id=1061405].levelList[level=4].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [CantDuel], [WhenUse], [AttackUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [CantIdentify]\n[CantDuel]\nThis Skill has the following properties:\n- Does not trigger Defense Skills\n- External effects cannot trigger this Skill to be Reused\n- Its attack does not hit\n[WhenUse] Apply 6 [AttackUp] on target
   PL:
170. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — nazwa] 설치 미술 제 3호 ‘간이늑골’
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=1].name ; dataList[id=1061408].levelList[level=2].name ; dataList[id=1061408].levelList[level=4].name
   kontekst: grzech: Envy · typ: Penetrate · moc bazowa: 5 · monety: 2 (+4)
   limit: do 60 znaków
   EN: Installation Art no. 3: Improvised Ribcage
   PL: Instalacja nr 3: “Prowizoryczna klatka żeber”
171. [Umiejętność 5 (×0) (ulepszenia 1,2,4) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음\n[WhenUse] 자신의 [ChargeBodyArt] 횟수 4 소모
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=1].desc ; dataList[id=1061408].levelList[level=2].desc ; dataList[id=1061408].levelList[level=4].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [ChargeBodyArt]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills\n[WhenUse] Consume 4 [ChargeBodyArt] Count
   PL:
172. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 정신력 피해 5
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 SP damage
   PL:
173. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 정신력 5 회복
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 5 SP on self
   PL:
174. [Umiejętność 5 (×0) (ulepszenie 1) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [LivingSpecimenPersonality] 부여
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [LivingSpecimenPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [LivingSpecimenPersonality] = 신체관극 / Corpus Theater
   EN: [OnSucceedAttack] Inflict [LivingSpecimenPersonality]
   PL:
175. [Umiejętność 5 (×0) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL:
176. [Umiejętność 5 (×0) (ulepszenie 2) — moneta 2, efekt 1 — opis] 대상의 부정적인 효과 1개당, 피해량 +5% (최대 20%)
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +5% damage for every type of negative effect on target (max 20%)
   PL:
177. [Umiejętność 5 (×0) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 정신력 피해 5<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1061408].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal 5 SP damage<style="highlight"></style>
   PL:
178. [Umiejętność 5 (×0) (ulepszenia 2,4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신의 정신력 5 회복<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=2].coinlist[#1].coindescs[#2].desc ; dataList[id=1061408].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Heal 5 SP on self<style="highlight"></style>
   PL:
179. [Umiejętność 5 (×0) (ulepszenia 2,4) — moneta 2, efekt 4 — opis] [OnSucceedAttack] [LivingSpecimenPersonality] 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=2].coinlist[#1].coindescs[#3].desc ; dataList[id=1061408].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [LivingSpecimenPersonality]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [LivingSpecimenPersonality] = 신체관극 / Corpus Theater
   EN: [OnSucceedAttack] Inflict [LivingSpecimenPersonality]<style="highlight"></style>
   PL:
180. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] 대상의 부정적인 효과 1개당, 피해량 +<style="highlight">10</style>% (최대 <style="highlight">50</style>%)
   źródło: Skills_personality-06.json :: dataList[id=1061408].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal +<style="highlight">10</style>% damage for every type of negative effect on target (max <style="highlight">50</style>%)
   PL:
182. [Umiejętność 6 (×0) (ulepszenia 3–4) — nazwa] 폐장 - 설치미술 제 1호 ‘여러분이 흩뿌린 살과 뼈가 객석이 되어’
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].name ; dataList[id=1061406].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 3 · monety: 5 (+4)
   limit: do 110 znaków
   EN: Closing Time - Installation Art no. 1: Your Flesh and Bones as the Gallery's Seats
   PL: Zamknięcie - Instalacja nr 1: “Wasze rozsiane ciało i kości jako widownia”
183. [Umiejętność 6 (×0) (ulepszenia 3–4) — opis] [WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +30% (집중 전투인 경우, 부위로 판정)\n- 공격 대상이 1이면, 추가로 피해량 +100%\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 최대 20까지 소모하고 아래 효과 적용\n- 최종 위력 +2\n- 소모한 수치 1당, 피해량 +1%\n- [ChargeBodyArt]가 3/5 이상이면, 공격 가중치 +1/+2\n[EndSkill] 약지 소속 인격의 정신력을 10 회복하고, 해당 아군에게 [MelodyBodyArt] 부여
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].desc ; dataList[id=1061406].levelList[level=4].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeBodyArt], [EndSkill], [MelodyBodyArt]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [EndSkill] = [공격 종료시] / [Attack End]; [MelodyBodyArt] = 신체가 울리는 선율 / Somatic Frisson-inspiring Melody
   EN: [WhenUse] Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n- When attacking just 1 target, deal +100% additional damage\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume up to 20 [ChargeBodyArt] Count and gain the following effects:\n- Final Power +2\n- Deal +1% damage for every [ChargeBodyArt] Count consumed\n- At 3+/5+ [ChargeBodyArt], gain +1/+2 Atk Weight\n[EndSkill] For all Identities in The Ring faction, heal 10 SP and apply [MelodyBodyArt]
   PL:
184. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1061406].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
185. [Umiejętność 6 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
186. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1061406].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1061406].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 149 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=1061406].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1061406].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 다음 턴에 [AttackDmgDown] 1 부여 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1061406].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [SlashDamageUp] 1 얻음 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1061406].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1061406].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1061406].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#4].coindescs[#0].desc ; dataList[id=1061406].levelList[level=4].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 5, efekt 2 — opis] 대상의 부정적인 효과 1개당, 피해량 +5% (최대 30%)
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#4].coindescs[#1].desc ; dataList[id=1061406].levelList[level=4].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 163 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 5, efekt 3 — opis] [OnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#4].coindescs[#2].desc ; dataList[id=1061406].levelList[level=4].coinlist[#4].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion]
   PL:
197. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 5, efekt 4 — opis] [OnSucceedAttack] [LivingSpecimenPersonality] 부여
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=3].coinlist[#4].coindescs[#3].desc ; dataList[id=1061406].levelList[level=4].coinlist[#4].coindescs[#3].desc
   (powtórzenie elementu 174 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Umiejętność 6 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-06.json :: dataList[id=1061406].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Obrona (ulepszenia 1,4) — nazwa] 전시회 주최
   źródło: Skills_personality-06.json :: dataList[id=1061404].levelList[level=1].name ; dataList[id=1061404].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: unik · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Curating the Exhibition
   PL: Kuratorowanie wystawy
200. [Obrona (ulepszenie 1) — opis] [StartBattle] [SupportProtect] 1 얻음 (턴당 1회)\n[OnSucceedEvade] 공격자에게 다음 턴에 [Binding] 1 부여 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061404].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SupportProtect], [OnSucceedEvade], [Binding]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Binding] = 속박 / Bind
   EN: [StartBattle] Gain 1 [SupportProtect] (once per turn)\n[OnSucceedEvade] Inflict 1 [Binding] next turn against the attacker (once per turn)
   PL:
201. [Obrona (ulepszenie 4) — opis] [StartBattle] [SupportProtect] 1 얻음 (턴당 1회)\n[OnSucceedEvade] 공격자에게 다음 턴에 [Binding] 1 부여 (턴당 1회)\n[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061404].levelList[level=4].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [SupportProtect], [OnSucceedEvade], [Binding], [Agility]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Binding] = 속박 / Bind; [Agility] = 신속 / Haste
   EN: [StartBattle] Gain 1 [SupportProtect] (once per turn)\n[OnSucceedEvade] Inflict 1 [Binding] next turn against the attacker (once per turn)\n[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)
   PL:
202. [Obrona (ulepszenia 1,4) — nazwa] 반달리즘은 사절이랍니다
   źródło: Skills_personality-06.json :: dataList[id=1061407].levelList[level=1].name ; dataList[id=1061407].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: kontra · moc bazowa: 4 · monety: 2 (+4)
   limit: do 50 znaków
   EN: Please. Vandalism is Prohibited.
   PL: Wandalizmu prosimy nie uprawiać
203. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[SupportProtect] 전용 스킬\n대상의 부정적인 효과 1개당, 피해량 +5% (최대 20%)\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-06.json :: dataList[id=1061407].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [SupportProtect], [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [DuelCounter]\n[SupportProtect] exclusive Skill\nDeal +5% damage for every type of negative effect on target (max 20%)\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL:
204. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1061407].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1061407].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[SupportProtect] 전용 스킬\n대상의 부정적인 효과 1개당, 피해량 +<style="highlight">10</style>% (최대 <style="highlight">30</style>%)\n[WhenUse] 대상의 [Laceration] 6<style="highlight">당</style>, 코인 위력 +1 <style="highlight">(최대 2)</style>\n[WhenUse] 자신의 [ChargeBodyArt] 횟수가 10 이상이면, [ChargeBodyArt] 횟수를 5 소모하고 아래 효과 적용\n- 합 위력 +1\n- 마지막 코인이 [SuperCoin]이 됨
   źródło: Skills_personality-06.json :: dataList[id=1061407].levelList[level=4].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [SupportProtect], [WhenUse], [Laceration], [ChargeBodyArt], [SuperCoin]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [DuelCounter]\n[SupportProtect] exclusive Skill\nDeal +<style="highlight">10</style>% damage for every type of negative effect on target (max <style="highlight">30</style>%)\n[WhenUse] <style="highlight">Coin Power +1 for every 6 [Laceration] on target (max 2)</style>\n[WhenUse] At 10+ [ChargeBodyArt] Count, consume 5 [ChargeBodyArt] Count to gain the following effects:\n- Clash Power +1\n- Convert the final Coin on this Skill to [SuperCoin]
   PL:
206. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-06.json :: dataList[id=1061407].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
207. [Pasywka bojowa (od ulepszenia 1) — nazwa] 일생의 작품 티비아
   źródło: Passives.json :: dataList[id=1061404].name
   limit: do 40 znaków
   EN: Magnum Opus: Tibia
   PL: Dzieło życia: Tibia
208. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 첫 등장 시 자신의 [ChargeBodyArt] 횟수가 (전장에 있는 약지 소속 아군 수 x 2)만큼 증가 (최대 10)\n\n스킬 종료 시 해당 스킬로 체력 또는 보호막 피해를 입혔으면, 자신의 [ChargeBodyArt] 횟수 5 증가\n- 대상이 사망했으면, 추가로 횟수 3 증가\n\n전투 중 누적으로 자신의 [ChargeBodyArt] 횟수 10을 소모할 때마다 [ChargeBodyArt]를 1 얻음\n- 위 효과로 [ChargeBodyArt] 위력이 2 이상이 되면, [TibiaPersonality] 얻음\n\n기본 공격 스킬과 합 가능 반격 스킬이 [Charge] 횟수를 얻는 스킬로 취급됨
   źródło: Passives.json :: dataList[id=1061404].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeBodyArt], [TibiaPersonality], [Charge]
   znaczenie tagów: [ChargeBodyArt] = 생체 재료 / Corpus Ingredient; [TibiaPersonality] = 작품명: 티비아 / Artwork: Tibia; [Charge] = 충전 / Charge
   EN: Upon entering the Encounter for the first time, gain +(# of The Ring allies on the field x 2) [ChargeBodyArt] Count (max 10)\n\nSkill End: If the Skill dealt HP or Shield damage, gain +5 [ChargeBodyArt] Count\n- If target is killed, gain +3 additional [ChargeBodyArt] Count\n\nGain 1 [ChargeBodyArt] every time this unit consumes 10 cumulative [ChargeBodyArt] Count in this Encounter\n- If the above effect brings this unit's [ChargeBodyArt] Potency to 2 or higher, gain [TibiaPersonality]\n\nBase Attack Skills and Clashable Counter Skill count as Skills that gain [Charge] Count
   PL:
209. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] [ChargeBodyArt] 얻음
   źródło: Passives.json :: dataList[id=1061404].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeBodyArt]
   znaczenie tagów: [ChargeBodyArt] = 생체 재료 / Corpus Ingredient
   EN: Gain [ChargeBodyArt]
   PL:
210. [Pasywka bojowa (od ulepszenia 1) — nazwa] 신체극복
   źródło: Passives.json :: dataList[id=1061405].name
   limit: do 40 znaków
   EN: Transcend the Corpus
   PL: Przekroczyć ciało
211. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지에 첫 등장 시 [GoldenOpportunity] 21 얻음\n\n약지 소속 아군 인격이 스킬 사용 시 [GoldenOpportunity] 1 감소 (인격별 턴당 1회)\n\n턴 종료 시 자신에게 [GoldenOpportunity]이 없으면, 다음 턴 시작 시 기본 스킬 하나를 ‘폐장 - 설치미술 제 1호 ‘여러분이 흩뿌린 살과 뼈가 객석이 되어’’로 변경 (전투당 1회, 가장 왼쪽 슬롯의 아래 스킬 우선 적용)\n- 변경된 스킬이 다른 스킬로 변경되어 사용할 수 없게 되면, 위 효과를 다시 발동함\n\n턴 종료 시 이번 전투에서 처음으로 흐트러졌으면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1061405].desc
   limit: do 910 znaków
   tokeny: zachowaj dokładnie: \n, [GoldenOpportunity]
   znaczenie tagów: [GoldenOpportunity] = 조망 / Viewing the Tableau
   EN: Upon entering the Encounter for the first time, gain 21 [GoldenOpportunity]\n\nWhen The Ring-faction allied Identities use a Skill, lose 1 [GoldenOpportunity] (once per turn per Identity)\n\nTurn End: If this unit does not have [GoldenOpportunity], replace one of its Base Skills with "Closing Time - Installation Art no. 1: Your Flesh and Bones as the Gallery's Seats" at next Turn Start (once per Encounter; Prioritizes the Skill on the leftmost Slot's bottom row on the Dashboard)\n- If the replaced Skill becomes inaccessible due to being replaced by a different Skill, activate the above effect again\n\nTurn End: If this unit was Staggered for the first time in this Encounter, recover from Stagger (excluding forced Stagger)
   PL:
212. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 흐트러짐 해제
   źródło: Passives.json :: dataList[id=1061405].summary
   limit: do 120 znaków
   EN: Recover from Stagger
   PL:
213. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Lust) — nazwa] 마에스트로의 크리틱
   źródło: Passives.json :: dataList[id=1061401].name
   limit: do 40 znaków
   EN: A Maestro's Critique
   PL: Krytyka maestra
214. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Lust) — opis] 거미집 약지 제자 파우스트가 스킬 3(E.G.O 스킬 제외)을 사용하기 전 거미집 약지 아비 홍루가 ‘우린 피와 살을 사랑한답니다’를 파우스트에게 사용함 (턴당 1회)\n\n공격 적중 시 해당 공격 스킬로 부정적인 효과를 부여했으면, 공격 종료 시 자신의 정신력 4 회복 (턴당 3회)
   źródło: Passives.json :: dataList[id=1061401].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Before The House of Spiders: The Ring Apprentice Faust uses its Skill 3(except E.G.O Skills), The House of Spiders: The Ring Nursefather Hong Lu uses "My, How We Love the Flesh and the Blood" on Faust (once per turn)\n\nOn Hit, if the Attack Skill inflicted a negative effect, heal 4 SP at Attack End (3 times per turn)
   PL:
215. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Lust) — podsumowanie] 자신의 정신력 회복
   źródło: Passives.json :: dataList[id=1061401].summary
   limit: do 120 znaków
   EN: Heal SP on self
   PL:
216. [Pasywka bojowa (od ulepszenia 4, posiadane 4× Lust) — nazwa] 마에스트로의 크리틱
   źródło: Passives.json :: dataList[id=1061411].name
   (powtórzenie elementu 213 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Pasywka bojowa (od ulepszenia 4, posiadane 4× Lust) — opis] 거미집 약지 제자 파우스트가 스킬 3(E.G.O 스킬 제외)을 사용하기 전 거미집 약지 아비 홍루가 ‘우린 피와 살을 사랑한답니다’를 파우스트에게 사용함 (턴당 1회)\n\n공격 적중 시 해당 공격 스킬로 부정적인 효과를 부여했으면, 공격 종료 시 자신의 정신력 4 회복 (턴당 3회)\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면, 다음 턴에 [SlashDamageUp] 1 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1061411].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [SlashDamageUp]
   znaczenie tagów: [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: Before The House of Spiders: The Ring Apprentice Faust uses its Skill 3(except E.G.O Skills), The House of Spiders: The Ring Nursefather Hong Lu uses "My, How We Love the Flesh and the Blood" on Faust (once per turn)\n\nOn Hit, if the Attack Skill inflicted a negative effect, heal 4 SP at Attack End (3 times per turn)\n- If this unit's SP is at max, gain 1 [SlashDamageUp] next turn when this unit heals SP with this effect (once per turn)
   PL:
218. [Pasywka bojowa (od ulepszenia 4, posiadane 4× Lust) — podsumowanie] 자신의 정신력 회복\n조건 만족 시 다음 턴에 [SlashDamageUp] 얻음
   źródło: Passives.json :: dataList[id=1061411].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [SlashDamageUp]
   znaczenie tagów: [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up
   EN: Heal SP on self\nGain [SlashDamageUp] next turn if conditions are met
   PL:
219. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Lust) — nazwa] 뛰어다니는 관객은 의자에 앉아 감상하시죠
   źródło: Passives.json :: dataList[id=1061421].name
   limit: do 60 znaków
   EN: Please, Do Stop Running and Be Seated
   PL: Biegających widzów prosimy o zajęcie miejsc
220. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Lust) — opis] 턴 종료 시 속도가 가장 빠른 적 1명에게 다음 턴에 [AttackDown] 2 부여하고 [Laceration] 횟수 1 증가 (집중 전투일 경우, 부위로 판정)
   źródło: Passives.json :: dataList[id=1061421].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [AttackDown], [Laceration]
   znaczenie tagów: [AttackDown] = 공격 레벨 감소 / Offense Level Down; [Laceration] = 출혈 / Bleed
   EN: Turn End: Inflict 2 [AttackDown] and +1 [Laceration] Count next turn on 1 enemy with the fastest Speed (in Focused Encounters, the Part)
   PL:
221. [Kwestia głosowa [get_10614_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=get_10614_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Kwestia głosowa [get_10614_1] (Identity Acquisition)] 함께 파헤쳐볼까요? 당신에게 남은 생명의 맥동을.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=get_10614_1].dlg
   limit: do 120 znaków
   EN: Let us explore together—the pulsations of your remaining life.
   PL:
223. [Kwestia głosowa [lobby_morning_10614_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=lobby_morning_10614_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Kwestia głosowa [lobby_morning_10614_1] (Morning Greeting)] 예술가로 살아가려면, 좀 더 일찍 일어나는 편이 좋답니다. 이른 아침은 전시 준비를 하면서, 마지막으로 작품을 손보기 좋은 시간이니까요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=lobby_morning_10614_1].dlg
   limit: do 230 znaków
   EN: Those who lead an artist's life ought to cultivate the habit of rising early. Generous morning hours provide ample time for exhibition preparation and last-minute touch-ups.
   PL:
225. [Kwestia głosowa [lobby_noon_10614_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=lobby_noon_10614_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Kwestia głosowa [lobby_noon_10614_1] (Afternoon Greeting)] 미안해요, 파우스트. 갤러리 운영에 대한 자문 요청이 들어와서 잠시 다른 마에스트로의 갤러리에 다녀와야 한답니다. 오늘 예정되어 있던 작품 크리틱은 내일로 미뤄야겠어요.\n다녀올 동안 갤러리를 잘 부탁드려요. 특히 로지온, 그 주정뱅이는 한 발자국도 들어오지 못하게… 아시죠?
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=lobby_noon_10614_1].dlg
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I'm sorry, Faust—we'll have to postpone our scheduled critique from today to tomorrow. A fellow Maestro has sought my counsel on gallery management, so I will be visiting theirs for a spell.\nI entrust my gallery to your hands in my absence. This shouldn't need mentioning, but please make sure not to let Rodion, that drunkard, take a single step into my gallery.
   PL:
227. [Kwestia głosowa [lobby_night_10614_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=lobby_night_10614_1].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Kwestia głosowa [lobby_night_10614_1] (Evening Greeting)] 늦은 밤과 새벽이야말로 예술가에겐 황금 같은 시간이죠. 마치 신의 계시처럼, 이 시간만 되면 영감이 끊이질 않는답니다.\n굵다란 혈관은 도시 어딘가에 흐르는 물결의 맥동처럼 느껴지고, 뻗어진 모세혈관과 그것들을 지지하는 구조물들은 무수한 별 같이 느껴지기도 하죠. 아… 조그마한 물건에서 이렇게나 거시적인 시선을 갖게 된다니!\n물론 이 마법 같은 시간이 끝나면… 그다지 좋은 작품이 아니었다는 진실과 마주해야 하지만요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=lobby_night_10614_1].dlg
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the small hours of the night, and the subsequent hours in anticipation of dawn's incipience... the incessant whispers of inspiration find me like divine revelation. For us artists, that is the proverbial "golden hour."\nThe aorta pulses like the rivers that flow in the City's elsewheres, while the capillaries' stems and extremities spread like a sheet of star-studded firmament. Oh... How fascinating, that such macroscopic gaze can be drawn from such minusculus!\nYet, once the enchanted hours pass... I am confronted by the realization that my creation is middling at best.
   PL:
229. [Kwestia głosowa [smalltalk_10614_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=smalltalk_10614_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Kwestia głosowa [smalltalk_10614_1] (Chatter #1)] 이 한적한 복도에 찾아오는 사람은 그리 많지 않을 거예요. 하지만… 제 옥색의 눈을 통해 지켜봐주시는 수많은 관람객 분들을 위해서라도, 작품 관리를 게을리할 수는 없죠.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=smalltalk_10614_1].dlg
   limit: do 280 znaków
   EN: I venture to say my corner of the Corridors is hardly ever graced by visitors. Still, with such a large audience peering through my jade eye as my witness, I must remain vigilant in keeping my exhibits well-cared for.
   PL:
231. [Kwestia głosowa [smalltalk_10614_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=smalltalk_10614_2].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Kwestia głosowa [smalltalk_10614_2] (Chatter #2)] '맥마다 푸름이 뚝뚝 떨어지니, 줄기마다 따스한 붉음 배어나리라.' 정맥과 동맥의 대비를 표현한 시랍니다.\n신체를 조각하는 것만큼은 아니지만, 시를 짓는 것을 좋아해서 취미로 두고 있어요. 마음에 드는 작품이 있다면, 이렇게 시 한 구절을 적어두곤 하죠.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=smalltalk_10614_2].dlg
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Each pulsation of the venous blue, currents to where the bloodroot red withdrew."\nA line from a poem of mine, visualizing the contrast between veins and arteries.\nI don't enjoy it as much as I do sculpture of the corpus, but I do find composing poetry an enjoyable pastime. I often write a short verse when I come across a piece of art I enjoy.
   PL:
233. [Kwestia głosowa [smalltalk_10614_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=smalltalk_10614_3].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [Kwestia głosowa [smalltalk_10614_3] (Chatter #3)] 한때 우매한 지식으로 제 머릿속을 파헤치려 한 적이 있었답니다. 뇌를 깎아, 양감을 조절하려 시도했죠. 결과는 실패였어요. 오직 손의 감각만으로 뇌를 건드리는 게 얼마나 어려운 건지 알았다면… 이렇게 모자로 신체를 가리지 않아도 되었을 테죠.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=smalltalk_10614_3].dlg
   limit: do 460 znaków
   EN: I had once tried, despite my insufficient knowledge, to "pick my brain." It was a failed attempt to adjust the volume of my brain by carving and trimming it. Had I known the sheer difficulty of molding one's own brain when limited to relying only on the tactile senses of the hands... Well, I wouldn't have had to cover a part of my corpus with this headpiece.
   PL:
235. [Kwestia głosowa [smalltalk_10614_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=smalltalk_10614_4].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Kwestia głosowa [smalltalk_10614_4] (Post-Uptie Chat 1)] 새로운 것을 배움에 있어 망설임 같은 건 없답니다. 야수파의 포악. 입체파의 냉혈. 점묘파의 강박. 절대파의 순혈. 그 모든 것을 연구하고, 덧칠하다 보면… 제게 다시 한 번 역사에 남을 명작을 만들어낼 영감이 찾아올지도 모르잖아요?
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=smalltalk_10614_4].dlg
   limit: do 470 znaków
   EN: I have no misgivings about learning what is alien to me. I will study and layer without hesitation the Fauvists' brutality, the Cubists' cold-bloodedness, the Pointillists' compulsion, the Suprematists' pure-bloodedness, and eventually... Well, who knows? Perhaps inspiration will find me once more and conceive a new masterpiece that will leave its mark in history.
   PL:
237. [Kwestia głosowa [smalltalk_10614_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=smalltalk_10614_5].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Kwestia głosowa [smalltalk_10614_5] (Post-Uptie Chat 2)] 이곳은 제 모든 기술과 영감이 집적된 갤러리. 모든 작품은 근섬유의 수축과 이완을 기반으로, 신경 반사 경로를 섬세하게 재구성했죠.\n그렇기에 이 힘줄을 가볍게 잡아당기는 것만으로… 이토록 화려한 컬래버가 만들어진답니다.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=smalltalk_10614_5].dlg
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In this gallery, we stand atop the strata of my techniques and inspirations. Every piece in this exhibition is a result of a painstaking process that involves the deconstruction of reflexive neural pathways, which is then followed by the restructuring thereof—the foundation of which lies in the contraction and elongation of myofibers.\nThat is why even the slightest tug of this string of sinew... results in such a wonderful cross-disciplinary "collaboration."
   PL:
239. [Kwestia głosowa [neglect_10614_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=neglect_10614_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Kwestia głosowa [neglect_10614_1] (Idle)] 이 작품… 어떻게 보이시나요? 당신의 감상도 궁금하네요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=neglect_10614_1].dlg
   limit: do 120 znaków
   EN: What do you see... in this piece? I am curious to hear your impressions.
   PL:
241. [Kwestia głosowa [gacksung_10614_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=gacksung_10614_1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Kwestia głosowa [gacksung_10614_1] (Uptying)] 키치부터 아방가르드까지. 무엇 하나 빠짐이 없도록, 제가 직접 큐레이팅 해드리죠.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=gacksung_10614_1].dlg
   limit: do 160 znaków
   EN: Allow me to play the curator for our guests—from kitsch to avant-garde, delving deep into each trend of art movement.
   PL:
243. [Kwestia głosowa [formation_10614_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=formation_10614_1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
244. [Kwestia głosowa [formation_10614_1] (Deployment)] 전시 준비는 완벽하답니다.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=formation_10614_1].dlg
   limit: do 120 znaków
   EN: Preparations for the exhibition have covered all corners.
   PL:
245. [Kwestia głosowa [battleentry_10614_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battleentry_10614_1].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Kwestia głosowa [battleentry_10614_1] (Stage Entry)] 서두르지 말고, 느긋하고 여유롭게.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battleentry_10614_1].dlg
   limit: do 120 znaków
   EN: There's no rush. Andante, andante.
   PL:
247. [Kwestia głosowa [battle_select_10614_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_select_10614_1].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
248. [Kwestia głosowa [battle_select_10614_1] (Viewed in Battle)] 쉿. 관람 중에는 정숙.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_select_10614_1].dlg
   limit: do 120 znaków
   EN: Shh. Please be silent while viewing an exhibition.
   PL:
249. [Kwestia głosowa [battle_endcommand_10614_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_endcommand_10614_1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
250. [Kwestia głosowa [battle_endcommand_10614_1] (Commencing Attack)] 감상은 어떤가요!
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_endcommand_10614_1].dlg
   limit: do 120 znaków
   EN: Please, do share your impressions!
   PL:
251. [Kwestia głosowa [battle_enemy_break_10614_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_enemy_break_10614_1].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Kwestia głosowa [battle_enemy_break_10614_1] (Enemy Stagger)] 마지막으로 남길 말은…?
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_enemy_break_10614_1].dlg
   limit: do 120 znaków
   EN: Have you any last words to impart to the world...?
   PL:
253. [Kwestia głosowa [battle_break_10614_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_break_10614_1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Kwestia głosowa [battle_break_10614_1] (Staggered)] 제가… 보는 눈이 부족했는지…
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_break_10614_1].dlg
   limit: do 120 znaków
   EN: Perhaps my... eye for sublimity was lacking...
   PL:
255. [Kwestia głosowa [battle_kill_10614_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_kill_10614_1].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Kwestia głosowa [battle_kill_10614_1] (Enemy Killed)] 아아… 훌륭한 단말마네요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_kill_10614_1].dlg
   limit: do 120 znaków
   EN: Ah... What a wonderful cry of death.
   PL:
257. [Kwestia głosowa [battle_dead_10614_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_dead_10614_1].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Kwestia głosowa [battle_dead_10614_1] (Death)] 당신이었군요. 저를 묻어줄 이가…
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_dead_10614_1].dlg
   limit: do 120 znaków
   EN: It's you... My undertaker...
   PL:
259. [Kwestia głosowa [choice_success_p_10614_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=choice_success_p_10614_2].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Kwestia głosowa [choice_success_p_10614_2] (Check Passed)] 아름다운 색이네요. 이 작품은 갤러리에 전시해도 되겠어요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=choice_success_p_10614_2].dlg
   limit: do 120 znaków
   EN: What a beautiful hue it has. A piece worthy of its own pedestal.
   PL:
261. [Kwestia głosowa [choice_fail_n_10614_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=choice_fail_n_10614_1].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Kwestia głosowa [choice_fail_n_10614_1] (Check Failed)] 폐기. 이런 건 부끄러워서 어디 전시할 수도 없겠네요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=choice_fail_n_10614_1].dlg
   limit: do 130 znaków
   EN: Rejected. Presenting this failure at an exhibition would be nothing short of an embarrassment.
   PL:
263. [Kwestia głosowa [battle_clear_10614_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_clear_10614_1].desc
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Kwestia głosowa [battle_clear_10614_1] (Victory Cry)] 시연 준비가 완벽하지 않았다는 건 불만스럽지만… 만족하신 관객이 하나라도 있었으니 다행이라고 해야겠네요.\n좀 더 새로운 시도를 추구해보는 것도 좋겠죠. 마침 신선한 재료가 이만큼이나 늘었으니.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_clear_10614_1].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It is indeed a shame that certain imperfections marred this exhibition, but... I am relieved that at least one of the audience has found it to be acceptable.\nPerhaps I need pursue a fresher approach—which makes the recent influx of "raw" materials quite opportune.
   PL:
265. [Kwestia głosowa [battle_clear_ex_10614_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_clear_ex_10614_1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Kwestia głosowa [battle_clear_ex_10614_1] (Extra Conditions Fulfilled)] 약지에 감긴 세 바퀴의 반지는 마에스트로가 되기 위해 인정받은 세 가지 작품을 뜻하죠. 비록 지금 제 작품이 만인의 심금을 울리지는 못하더라도…\n여전히 반지에 부끄럽지 않은 작품을 선보이고 있는 것 같네요. 후후.
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_clear_ex_10614_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Each loop of the triple-coiled ring on a Maestro's fourth finger represents an art piece that established the Maestro's claim to the title. Though it may be true that my more recent output has not been as resonant with the wider audience as my past oeuvre used to be... \n... they hardly pale before my rings in my eyes. Fuhu.
   PL:
267. [Kwestia głosowa [battle_defeat_10614_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_defeat_10614_1].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Kwestia głosowa [battle_defeat_10614_1] (Defeat Wail)] …숨이 멎기 전에 하나만 말해주세요. 당신의 눈에는 저의 갤러리가 어떻게 보이셨죠?\n무엇이 부족했던 건지. 왜 그때의 걸작을… 저는 다시 만들 수 없는 건지… 당신은… 알 것 같나요?
   źródło: PersonalityVoiceDlg/Voice_Honglu_KumoRings_10614.json :: dataList[id=battle_defeat_10614_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... I have but one final request. How did my gallery appear... reflected in your eyes?\nDo you know... what was wanting...? Why could I not recreate... the magnum opus from so long ago...?
   PL:

## [000] S Corp. Ch'unokkun — Hong Lu — S사 추노꾼
- ID Tożsamości: `10615` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 84 · szybkość: 3–5 / 4–5 / 4–6 / 4–6
- odporności: Slash ×0,5 (Endured), Penetrate ×2 (Fatal), Hit ×1 (Normal) · słowa kluczowe: Bleed, Poise

269. [Karta Tożsamości — tytuł] S사 추노꾼
   źródło: Personalities.json :: dataList[id=10615].title
   limit: do 40 znaków
   EN: S Corp. Ch'unokkun
   PL: Łowca zbiegów S Corp.
270. [Karta Tożsamości — nazwa] 홍루
   źródło: Personalities.json :: dataList[id=10615].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Karta Tożsamości — nazwa z tytułem] 홍루
   źródło: Personalities.json :: dataList[id=10615].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Karta Tożsamości — opis] 홍루의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=10615].desc
   limit: do 120 znaków
   EN: Hong Lu's 15th Identity
   PL:
273. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 오랏줄 죄기
   źródło: Skills_personality-06.json :: dataList[id=1061501].levelList[level=1].name ; dataList[id=1061501].levelList[level=2].name ; dataList[id=1061501].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 2 · monety: 3 (+3)
   limit: do 40 znaków
   EN: Constricting Ohra Bonds
   PL: Zaciskanie powrozu
274. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1061501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +3 [Breath] Count
   PL:
275. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath]
   PL:
276. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061501].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1061501].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1061501].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-06.json :: dataList[id=1061501].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1061501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1061501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061501].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1061501].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1061501].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 1 [Binding] next turn
   PL:
279. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상에게 [TiedRopeHonglu]가 있으면, [TiedRopeHonglu] 수치 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1061501].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1061501].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1061501].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TiedRopeHonglu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TiedRopeHonglu] = 포박 [홍루] / Trussed [Hong Lu]
   EN: [OnSucceedAttack] If target has [TiedRopeHonglu], inflict 1 [TiedRopeHonglu]
   PL:
280. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1061501].levelList[level=2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] At 6+ ([Breath] on self + [Laceration] on target), Coin Power +1\n[WhenUse] Gain +3 [Breath] Count
   PL:
281. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061501].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1061501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 4 [Breath]
   PL:
282. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상에게 [TiedRopeHonglu]가 있으면, 최종 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1061501].levelList[level=4].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration], [TiedRopeHonglu]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [TiedRopeHonglu] = 포박 [홍루] / Trussed [Hong Lu]
   EN: [WhenUse] Coin Power +1 for every 6 ([Breath] on self + [Laceration] on target) (max 2)\n[WhenUse] If target has [TiedRopeHonglu], Final Power +1\n[WhenUse] Gain +3 [Breath] Count
   PL:
283. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 찢어베기
   źródło: Skills_personality-06.json :: dataList[id=1061502].levelList[level=1].name ; dataList[id=1061502].levelList[level=2].name ; dataList[id=1061502].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 4 · monety: 2 (+6)
   limit: do 40 znaków
   EN: Avulsion Slash
   PL: Cięcie rozrywające
284. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +2 [Breath] Count
   PL:
285. [Umiejętność 2 (×2) (ulepszenia 1–2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061502].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1061502].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL:
286. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-06.json :: dataList[id=1061502].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1061502].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1061502].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [TiedRopeHonglu]가 2 이상이면, [TiedRopeHonglu]를 1 소모하여 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061502].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1061502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1061502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TiedRopeHonglu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TiedRopeHonglu] = 포박 [홍루] / Trussed [Hong Lu]
   EN: [OnSucceedAttack] If target has 2+ [TiedRopeHonglu], consume 1 [TiedRopeHonglu] on target to Reuse this Coin (once per Skill)
   PL:
288. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [CriticalOnSucceedAttack] [ScratchesHurtID] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061502].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1061502].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1061502].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [ScratchesHurtID]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [ScratchesHurtID] = 찢긴 상처 / Avulsion Wound
   EN: [CriticalOnSucceedAttack] Inflict 1 [ScratchesHurtID]
   PL:
289. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 3 — opis] [ReUseOnSucceedAttack] 다음 턴에 [Agility] 2 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061502].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=1061502].levelList[level=2].coinlist[#1].coindescs[#2].desc ; dataList[id=1061502].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [Agility]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [Agility] = 신속 / Haste
   EN: [ReUseOnSucceedAttack] Gain 2 [Agility] next turn
   PL:
290. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 4 — opis] [ReUseOnSucceedAttack] 대상의 [Laceration] 발동, [Laceration] 횟수 1 감소
   źródło: Skills_personality-06.json :: dataList[id=1061502].levelList[level=1].coinlist[#1].coindescs[#3].desc ; dataList[id=1061502].levelList[level=2].coinlist[#1].coindescs[#3].desc ; dataList[id=1061502].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [Laceration]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [Laceration] = 출혈 / Bleed
   EN: [ReUseOnSucceedAttack] Activate [Laceration] on target. Target loses 1 [Laceration] Count
   PL:
291. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061502].levelList[level=2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] At 6+ ([Breath] on self + [Laceration] on target), Coin Power +1\n[WhenUse] Gain +2 [Breath] Count
   PL:
292. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상에게 [TiedRopeHonglu]가 있으면, 최종 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061502].levelList[level=4].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration], [TiedRopeHonglu]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [TiedRopeHonglu] = 포박 [홍루] / Trussed [Hong Lu]
   EN: [WhenUse] Coin Power +1 for every 6 ([Breath] on self + [Laceration] on target) (max 2)\n[WhenUse] If target has [TiedRopeHonglu], Final Power +1\n[WhenUse] Gain +2 [Breath] Count
   PL:
293. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 추쇄집행
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=3].name ; dataList[id=1061503].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Hunter's Scouring
   PL: Obława łowcy
295. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 대상에게 [TiedRopeHonglu]가 있으면,\n이 스킬의 모든 코인이 [SuperCoin]으로 변경되고 최종 위력 +1, 마지막 코인 적중시 아래 효과 적용\n- [Laceration] 횟수 2 증가\n- 다음 턴에 [Reduction] 1 부여\n[WhenUse] [Breath] 5 얻음\n[WhenUse] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=3].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration], [TiedRopeHonglu], [SuperCoin], [Reduction]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [TiedRopeHonglu] = 포박 [홍루] / Trussed [Hong Lu]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [WhenUse] At 6+ ([Breath] on self + [Laceration] on target), Coin Power +1\n[WhenUse] If target has [TiedRopeHonglu], convert all Coins in this Skill to [SuperCoin]s, gain Final Power +1, and the final Coin applies the following On Hit:\n- Inflict +2 [Laceration] Count\n- Inflict 1 [Reduction] next turn\n[WhenUse] Gain 5 [Breath]\n[WhenUse] Gain +3 [Breath] Count
   PL:
296. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1061503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 278 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
297. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상에게 [TiedRopeHonglu]가 없으면, [TiedRopeHonglu] 부여
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1061503].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TiedRopeHonglu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TiedRopeHonglu] = 포박 [홍루] / Trussed [Hong Lu]
   EN: [OnSucceedAttack] If target does not have [TiedRopeHonglu], inflict [TiedRopeHonglu]
   PL:
298. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1061503].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 154 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1061503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=3].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [ScratchesHurtID] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ScratchesHurtID]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScratchesHurtID] = 찢긴 상처 / Avulsion Wound
   EN: [OnSucceedAttack] Inflict 1 [ScratchesHurtID]
   PL:
302. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 3 — opis] [CriticalOnSucceedAttack] [ScratchesHurtID] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=3].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상에게 [ScratchesHurtID]가 있으면, 피해량 +20%\n[WhenUse] 대상에게 [TiedRopeHonglu]가 있으면,\n이 스킬의 모든 코인이 [SuperCoin]으로 변경되고 최종 위력 +1, 마지막 코인 적중시 아래 효과 적용\n- [Laceration] 횟수 2 증가\n- 다음 턴에 [Reduction] 1 부여\n[WhenUse] [Breath] 5 얻음\n[WhenUse] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=4].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Laceration], [ScratchesHurtID], [TiedRopeHonglu], [SuperCoin], [Reduction]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [ScratchesHurtID] = 찢긴 상처 / Avulsion Wound; [TiedRopeHonglu] = 포박 [홍루] / Trussed [Hong Lu]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Reduction] = 공격 위력 감소 / Attack Power Down
   EN: [WhenUse] Coin Power +1 for every 6 ([Breath] on self + [Laceration] on target) (max 2)\n[WhenUse] If target has [ScratchesHurtID], deal +20% damage\n[WhenUse] If target has [TiedRopeHonglu], convert all Coins in this Skill to [SuperCoin]s, gain Final Power +1, and the final Coin applies the following On Hit:\n- Inflict +2 [Laceration] Count\n- Inflict 1 [Reduction] next turn\n[WhenUse] Gain 5 [Breath]\n[WhenUse] Gain +3 [Breath] Count
   PL:
304. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 1 — opis] 크리티컬 피해량 +50%
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +50% damage on Critical Hit
   PL:
305. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [ScratchesHurtID] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 301 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 4 — opis] [CriticalOnSucceedAttack] [ScratchesHurtID] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=4].coinlist[#3].coindescs[#3].desc
   (powtórzenie elementu 288 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 5 — opis] [CriticalOnSucceedAttack] 다음 턴에 [IndigoTakeDamageUp] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061503].levelList[level=4].coinlist[#3].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [IndigoTakeDamageUp]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [IndigoTakeDamageUp] = 오만 취약 / Pride Fragility
   EN: [CriticalOnSucceedAttack] Inflict 1 [IndigoTakeDamageUp] next turn
   PL:
309. [Obrona (ulepszenia 1,4) — nazwa] 오랏줄 걸기
   źródło: Skills_personality-06.json :: dataList[id=1061504].levelList[level=1].name ; dataList[id=1061504].levelList[level=4].name
   kontekst: grzech: Pride · typ: obrona: kontra · moc bazowa: 5 · monety: 1 (+8)
   limit: do 40 znaków
   EN: Throwing the Ohra Bond
   PL: Zarzucenie powrozu
310. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합이 6 이상이면, 합 위력 +2\n[WhenUse] [Breath] 5 얻음
   źródło: Skills_personality-06.json :: dataList[id=1061504].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [Breath], [Laceration]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed
   EN: [DuelCounter]\n[WhenUse] At 6+ ([Breath] on self + [Laceration] on target), Clash Power +2\n[WhenUse] Gain 5 [Breath]
   PL:
311. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061504].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1061504].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Obrona (ulepszenia 1,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [TiedRopeHonglu] 부여
   źródło: Skills_personality-06.json :: dataList[id=1061504].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1061504].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [TiedRopeHonglu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [TiedRopeHonglu] = 포박 [홍루] / Trussed [Hong Lu]
   EN: [OnSucceedAttack] Inflict [TiedRopeHonglu]
   PL:
313. [Obrona (ulepszenia 1,4) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061504].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=1061504].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Laceration]
   PL:
314. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[WhenUse] 자신의 [Breath]과 대상의 [Laceration]의 합이 6 이상이면, 합 위력 +2\n[WhenUse] [Breath] 5 얻음\n[WinDuel] [Breath] 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1061504].levelList[level=4].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [Breath], [Laceration], [WinDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [DuelCounter]\n[WhenUse] At 6+ ([Breath] on self + [Laceration] on target), Clash Power +2\n[WhenUse] Gain 5 [Breath]\n[WinDuel] Gain +3 [Breath] Count
   PL:
315. [Pasywka bojowa (od ulepszenia 1) — nazwa] 추노꾼
   źródło: Passives.json :: dataList[id=1061502].name
   limit: do 40 znaków
   EN: Ch'unokkun
   PL: Łowca zbiegów
316. [Pasywka bojowa (od ulepszenia 1) — opis] [TiedRopeHonglu]가 부여된 대상이 있으면, [TiedWithRopeID] 얻음\n자신이 [TiedRopeHonglu]를 부여한 적에게 스킬 지정 시 속도에 관계 없이 공격 스킬의 공격 대상을 자신으로 변경할 수 있음 (집중 전투 전용)
   źródło: Passives.json :: dataList[id=1061502].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [TiedRopeHonglu], [TiedWithRopeID]
   znaczenie tagów: [TiedRopeHonglu] = 포박 [홍루] / Trussed [Hong Lu]; [TiedWithRopeID] = 압송 채비 / Prisoner Transport Arrangements
   EN: If a target has [TiedRopeHonglu], gain [TiedWithRopeID]\nWhen chaining Skills, if there is an enemy this unit has inflicted [TiedRopeHonglu] on, then this unit can redirect that enemy's Attack Skill's targeting to itself regardless of Speed (Focused Encounters only)
   PL:
317. [Pasywka bojowa (od ulepszenia 2, rezonans 3× Pride) — nazwa] 추쇄건[推刷巾]
   źródło: Passives.json :: dataList[id=1061501].name
   limit: do 40 znaków
   EN: Scouring Hunterband [推刷巾]
   PL: Opaska obławy
318. [Pasywka bojowa (od ulepszenia 2, rezonans 3× Pride) — opis] 자신의 속도가 대상보다 빠르면, (대상과의 속도 차이 x 2)%만큼 피해량이 증가 (최대 10%)\n- 대상이 [TiedRopeHonglu] 상태면, 피해량이 증가하는 효과가 2배로 적용됨 (최대 20%)\n\n전투 시작시 이번 턴에 참격 속성이고, 오만 속성인 스킬을 장착한 아군당 피해량 +5% (최대 30%)
   źródło: Passives.json :: dataList[id=1061501].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [TiedRopeHonglu]
   znaczenie tagów: [TiedRopeHonglu] = 포박 [홍루] / Trussed [Hong Lu]
   EN: If this unit's Speed is faster than the target's, deal +(Speed difference x 2)% damage (max 10%)\n- If target is [TiedRopeHonglu], double the above damage increase effect (max 20%)\n\nCombat Start: Deal +5% damage for every ally that has a Slash Pride Skill equipped this turn (max 30%)
   PL:
319. [Pasywka wsparcia (od ulepszenia 3, posiadane 5× Pride) — nazwa] 악에 받친 추격
   źródło: Passives.json :: dataList[id=1061521].name
   limit: do 40 znaków
   EN: Spiteful Pursuit
   PL: Zawzięty pościg
320. [Pasywka wsparcia (od ulepszenia 3, posiadane 5× Pride) — opis] 편성 순서가 가장 빠른 아군 1명이 [Binding]이 부여된 적을 공격할 때, 피해량 +10%
   źródło: Passives.json :: dataList[id=1061521].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: When 1 ally with the earliest Deployment order attacks an enemy that has [Binding], deal +10% damage
   PL:
321. [Kwestia głosowa [get_10615_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=get_10615_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Kwestia głosowa [get_10615_1] (Identity Acquisition)] 하핫. 제가 분명 말했죠? 뛰어봤자 벼룩이라니까요~
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=get_10615_1].dlg
   limit: do 130 znaków
   EN: Hehe, haven't I warned you already? Jump as it might, a flea can't escape the hand closing over it~
   PL:
323. [Kwestia głosowa [lobby_morning_10615_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=lobby_morning_10615_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Kwestia głosowa [lobby_morning_10615_1] (Morning Greeting)] 잡아야 할 노비가 명단에 잔뜩 남았는데… 으음. 아, 안 되겠어요. 밤새 쫓아다녔더니 너무 피곤하답니다…\n해가 중천에 뜰 때쯤… 흐아암… 다시 잡으러 가죠.
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=lobby_morning_10615_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I still have a whole list of runaway Nobis to catch... Mmh. Ah, I can't do this anymore. I'm too sleepy after hunting them all night.\nWhy don't we resume the hunt around... *yawn* ... around noon?
   PL:
325. [Kwestia głosowa [lobby_noon_10615_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=lobby_noon_10615_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Kwestia głosowa [lobby_noon_10615_1] (Afternoon Greeting)] 시간도 애매하고… 주막에서 밥이나 먹고 갈까요? 나가면 또 하루종일 뛰어다닐 텐데, 든든하게 먹어둬야죠~\n주모님~! 여기 국밥 두 그릇 부탁드려요~
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=lobby_noon_10615_1].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I don't know... We still have some time before we have to leave. How about we stop by a jumak for a quick meal? We'll be running ourselves ragged till sundown once we head out, best we do that on a full belly~\nExcuse me, good ma'am~! Two bowls of hot gukbap over here, please~
   PL:
327. [Kwestia głosowa [lobby_night_10615_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=lobby_night_10615_1].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [Kwestia głosowa [lobby_night_10615_1] (Evening Greeting)] 이리도 달이 휘영청 밝은데, 골목이라 한들 그늘진 곳이 얼마나 남았겠어요?\n숨어도~ 도망쳐도~ 다 잡아들일 수 있답니다.
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=lobby_night_10615_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Look how the moon hangs so bright in the sky, its light leaving no corner covered by shadows in these alleyways. Hide if you want~ run if you must~ But I'll still find you and drag you back.
   PL:
329. [Kwestia głosowa [smalltalk_10615_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=smalltalk_10615_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Kwestia głosowa [smalltalk_10615_1] (Chatter #1)] 피골이 상접하니, 피눈물만 흐른다… 괜찮은 표현 아닌가요? 살과 뼈가 붙어먹으니, 피가 아주 철철 흘러내리잖아요~\n덕분에 저희 추노꾼들은 살판 났죠. 잡아와도 도망가고, 또 도망가고… 아주 일이 끊이질 않는답니다?
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=smalltalk_10615_1].dlg
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "When bone cleaves to flesh as flesh to bone, tears of blood shall flood the streets." Quite an apt turn of phrase, isn't it?\nWith the Court Circles of Sal and Ppyeo colluding, poor Pi's always bleeding like a stuck pig~\nThat makes it a good hunting season for us Ch'unokkuns. You run away, we catch you, you run away again, we catch you again... Why, I suppose we have you to thank for fattening our bottom line!
   PL:
331. [Kwestia głosowa [smalltalk_10615_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=smalltalk_10615_2].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
332. [Kwestia głosowa [smalltalk_10615_2] (Chatter #2)] 당파 중 '피'에 속해있던 기술자들이 T사로 도망치고 있다는 소식 들으셨나요?\n후훗. 어디든 살아가기 녹록치 않은 건 비슷할 텐데, 왜 그렇게까지 필사적으로 도망치는 건지 모르겠다니까요? 어디든 여기보단 낫겠지… 그런 기대만큼 허망한 것도 없는데 말이죠.
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=smalltalk_10615_2].dlg
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Did you hear? The word on the street is that some scientists in the "Pi (Blood)" faction have been slipping away one after another to T Corp.\nFuhu, I wonder why they're so intent on leaving when life'll be just as grueling there as it is here? "Anywhere's better than here," they must've told themselves... Few hopes are more hollow than that, wouldn't you agree?
   PL:
333. [Kwestia głosowa [smalltalk_10615_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=smalltalk_10615_3].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
334. [Kwestia głosowa [smalltalk_10615_3] (Chatter #3)] 추노꾼으로 일하고 싶다면 이마의 띠… 추쇄건만큼은 꼭 구매하는 걸 추천한답니다. 이걸 밑으로 내리기만 하면, 밤에도 훤히 볼 수 있고, 길을 안내받을 수도 있고… 허가만 받으면 S사 주민들의 신분을 확인하는 것도 가능하거든요~
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=smalltalk_10615_3].dlg
   limit: do 420 znaków
   EN: If you want to find work as a Ch'unokkun, this Scouring Hunterband is a must-have. Just draw it down over your eyes, and you can see clear as day even at night. You can even get directions along the road, too... and, with the proper authorization, you get to take a little peek at the S Corp. residents' identifications, too~
   PL:
335. [Kwestia głosowa [smalltalk_10615_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=smalltalk_10615_4].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
336. [Kwestia głosowa [smalltalk_10615_4] (Post-Uptie Chat 1)] 살갗이랑 힘줄이 뜯겨 나가서 움직이기 힘들고 아프신 건 이해하지만… 제가 안 죽일 거라고 열 번은 말씀드리지 않았던가요?\n죽일 속셈이었다면, 윗날로 단번에 목을 쳤겠죠~ 으음~ 어차피 그렇겐 안 해드릴거니까, 얌전히 가자구요. 네?
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=smalltalk_10615_4].dlg
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I understand—it's a bit of a hassle to move around after having your flesh and tendons ripped out with a sawblade... but for the tenth time, I'm not going to kill you.\nI would've used the other side of the blade to chop your head clean off if I wanted to~ But, hmm~ I'm not about to grant you such an easy way out. So why don't we hurry along nice and easy, hm?
   PL:
337. [Kwestia głosowa [smalltalk_10615_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=smalltalk_10615_5].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
338. [Kwestia głosowa [smalltalk_10615_5] (Post-Uptie Chat 2)] 어느 붕당에 몸담으셨던 분인지는 모르겠지만, 낙인이 찍힌 걸 보니 대단하신 분인가봐요?\n죄 짓는다고 아무나 찍히는 건 아니니까요. 그쪽이 S사에 꼭 필요한 사람이었거나, 대역죄를 저질렀거나. 아니면… 힘을 눌러둬야 할 만큼 뛰어난 무관이셨으려나?
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=smalltalk_10615_5].dlg
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I don't know which Court Circle you were a part of, but if they felt it was necessary to Brand you, you must've been a big deal!\nThey don't burn Brands into just anyone for committing a crime, after all. Either you're indispensable to S Corp., or committed high treason, or perhaps... Hm, maybe you're an excellent Mugwan whose strength had to be pressed down and kept in check?
   PL:
339. [Kwestia głosowa [neglect_10615_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=neglect_10615_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [Kwestia głosowa [neglect_10615_1] (Idle)] …도망치려던 건 아니죠?
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=neglect_10615_1].dlg
   limit: do 120 znaków
   EN: ... You weren't thinking of running away, were you?
   PL:
341. [Kwestia głosowa [gacksung_10615_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=gacksung_10615_1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
342. [Kwestia głosowa [gacksung_10615_1] (Uptying)] 이리 나오시죠! 노비면 노비답게, 죄인이면 죄인답게, 이 오랏줄에 묶이시길.
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=gacksung_10615_1].dlg
   limit: do 180 znaków
   EN: All right, be a nice Nobi and come on out, so I can tie you up like the convict that you are! Let's not keep my Scarlet Bonds waiting, okay?
   PL:
343. [Kwestia głosowa [formation_10615_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=formation_10615_1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
344. [Kwestia głosowa [formation_10615_1] (Deployment)] 저를 부르셨다는 건… 아하, 노비가 도망쳤군요?
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=formation_10615_1].dlg
   limit: do 120 znaków
   EN: If you've called for me... Aha. A runaway Nobi to hunt, yes?
   PL:
345. [Kwestia głosowa [battleentry_10615_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battleentry_10615_1].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
346. [Kwestia głosowa [battleentry_10615_1] (Stage Entry)] 추쇄, 개시할게요~
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battleentry_10615_1].dlg
   limit: do 120 znaków
   EN: Time to hunt down the goods for their masters~
   PL:
347. [Kwestia głosowa [battle_select_10615_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_select_10615_1].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
348. [Kwestia głosowa [battle_select_10615_1] (Viewed in Battle)] 어엇. 조심하세요! 노비인 줄 알고 묶어둘 뻔했잖아요~
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_select_10615_1].dlg
   limit: do 120 znaków
   EN: Oops. Careful, please! I almost mistook you for a Nobi and tied you up on the spot~
   PL:
349. [Kwestia głosowa [battle_endcommand_10615_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_endcommand_10615_1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Kwestia głosowa [battle_endcommand_10615_1] (Commencing Attack)] 전부 잡아들이죠!
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_endcommand_10615_1].dlg
   limit: do 120 znaków
   EN: Round them up by the ropeful!
   PL:
351. [Kwestia głosowa [battle_enemy_break_10615_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_enemy_break_10615_1].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [Kwestia głosowa [battle_enemy_break_10615_1] (Enemy Stagger)] 돌아가기 싫다면…
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_enemy_break_10615_1].dlg
   limit: do 120 znaków
   EN: If you so dread being taken back...
   PL:
353. [Kwestia głosowa [battle_break_10615_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_break_10615_1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [Kwestia głosowa [battle_break_10615_1] (Staggered)] 윽…
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_break_10615_1].dlg
   limit: do 120 znaków
   EN: Khh...
   PL:
355. [Kwestia głosowa [battle_kill_10615_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_kill_10615_1].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Kwestia głosowa [battle_kill_10615_1] (Enemy Killed)] 목을 내놓으시죠!
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_kill_10615_1].dlg
   limit: do 120 znaków
   EN: ... Let me bring back your head, at least!
   PL:
357. [Kwestia głosowa [battle_dead_10615_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_dead_10615_1].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Kwestia głosowa [battle_dead_10615_1] (Death)] …제가, 도리어 잡힐 줄이야… 커헉…
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_dead_10615_1].dlg
   limit: do 120 znaków
   EN: ... To think that the hunter... would be hunted instead... Gah...!
   PL:
359. [Kwestia głosowa [choice_success_p_10615_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=choice_success_p_10615_2].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Kwestia głosowa [choice_success_p_10615_2] (Check Passed)] 사람 쫓는 일을 하다보니, 이것저것 할 줄 아는 게 많답니다~
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=choice_success_p_10615_2].dlg
   limit: do 130 znaków
   EN: You're bound to pick up all sorts of useful little tricks when you chase people for a living~
   PL:
361. [Kwestia głosowa [choice_fail_n_10615_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=choice_fail_n_10615_1].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Kwestia głosowa [choice_fail_n_10615_1] (Check Failed)] 뭐… 노비 쫓는 일은 아니잖아요?
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=choice_fail_n_10615_1].dlg
   limit: do 120 znaków
   EN: Well... It's fine! This wasn't a Nobi hunt anyway.
   PL:
363. [Kwestia głosowa [battle_clear_10615_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_clear_10615_1].desc
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Kwestia głosowa [battle_clear_10615_1] (Victory Cry)] 몇 놈 놓치긴 했지만… 어차피 잡아들일 노비는 차고 넘치잖아요? 지금 이 순간에도 담을 넘고 다른 구역으로 떠나려는 민초들은 한가득이고요.\n이번 추쇄에 일희일비하지 말고, 다음에 잘 잡아보죠.
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_clear_10615_1].dlg
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A few managed to wriggle loose, yes... But there's no shortage of Nobis to chase and catch, is there? There are foolish commonfolk scaling the walls to flee into the other Districts even as we speak.\nLet's not get too high or low over this one chase. We'll cast the Bonds better next time!
   PL:
365. [Kwestia głosowa [battle_clear_ex_10615_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_clear_ex_10615_1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Kwestia głosowa [battle_clear_ex_10615_1] (Extra Conditions Fulfilled)] 의뢰 받은 노비들은 전부 잡아들였고… 개중에는 낙인이 찍혀있는 노비도 있었으니… 하핫. 내일은 술과 고기를 사서 조촐하게 잔치 한 번 해도 되겠는걸요?
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_clear_ex_10615_1].dlg
   limit: do 260 znaków
   EN: We've rounded up the last of the Nobi on the wanted writ... Picked up a few Branded ones, too, so that's a bonus... Haha, perhaps we should treat ourselves to a modest little feast of meat and wine?
   PL:
367. [Kwestia głosowa [battle_defeat_10615_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_defeat_10615_1].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
368. [Kwestia głosowa [battle_defeat_10615_1] (Defeat Wail)] 아이쿠, 또 놓쳐버렸네요. 으음… 다른 날개의 구역에서 너무 오래 시간을 버릴 순 없고… 더 손해보기 전에 이만 철수할까요?\n여기 있으신 노비 분들은… 뭐, 정말 필요한 노비라면 다른 추노꾼들이 잡으러 오겠죠.
   źródło: PersonalityVoiceDlg/Voice_Honglu_SCorp_10615.json :: dataList[id=battle_defeat_10615_1].dlg
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Oh, my... There they go, scattering like beans again. Hmm... We can't afford to waste too much time in a District controlled by another Wing. Shall we withdraw before the venture turns sour?\nAs for the Nobis who have escaped here... Well, other Ch'unokkuns should come hunting for them if they're slaves worth their rope.
   PL:

## [000] Cinq Assoc. East Section 3 — Hong Lu — 동부 섕크 협회 3과
- ID Tożsamości: `10616` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 0 · HP bazowe: 82 · szybkość: 3–6 / 3–7 / 4–7 / 4–7
- odporności: Slash ×1 (Normal), Penetrate ×0,5 (Endured), Hit ×2 (Fatal) · słowa kluczowe: Poise, Burn

369. [Karta Tożsamości — tytuł] 동부 섕크 협회\n3과
   źródło: Personalities.json :: dataList[id=10616].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Cinq Assoc.\nEast Section 3
   PL: Wschodnia Sekcja 3\nStowarzyszenia Cinq
370. [Karta Tożsamości — nazwa] 홍루
   źródło: Personalities.json :: dataList[id=10616].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
371. [Karta Tożsamości — nazwa z tytułem] 홍루
   źródło: Personalities.json :: dataList[id=10616].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Karta Tożsamości — opis] 홍루의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=10616].desc
   limit: do 120 znaków
   EN: Hong Lu's 16th Identity
   PL:
373. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 발경
   źródło: Skills_personality-06.json :: dataList[id=1061601].levelList[level=1].name ; dataList[id=1061601].levelList[level=2].name ; dataList[id=1061601].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Penetrate · moc bazowa: 6 · monety: 1 (+7)
   limit: do 40 znaków
   EN: Fa Jin
   PL: Fa Jin
374. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 대상에게 [DianxueHongLu]가 없으면, 합 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1061601].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DianxueHongLu], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu; [Breath] = 호흡 / Poise
   EN: [WhenUse] If target does not have [DianxueHongLu], Clash Power +1\n[WhenUse] Gain +3 [Breath] Count
   PL:
375. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1061601].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]
   PL:
376. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [DianxueHongLu]가 3 이상이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061601].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1061601].levelList[level=2].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DianxueHongLu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: [OnSucceedAttack] If target has 3+ [DianxueHongLu], Reuse this Coin (once per Skill)
   PL:
377. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1</style>\n[WhenUse] 대상에게 [DianxueHongLu]가 없으면, 합 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1061601].levelList[level=2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [DianxueHongLu], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu; [Breath] = 호흡 / Poise
   EN: <style="highlight">If this unit's Speed is faster than the target's by 2 or more, Coin Power +1</style>\n[WhenUse] If target does not have [DianxueHongLu], Clash Power +1\n[WhenUse] Gain +3 [Breath] Count
   PL:
378. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 3 — opis] <style="highlight">[ReUseOnSucceedAttack] [Combustion] 1 부여</style>
   źródło: Skills_personality-06.json :: dataList[id=1061601].levelList[level=2].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack], [Combustion]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [Combustion] = 화상 / Burn
   EN: <style="highlight">[ReUseOnSucceedAttack] Inflict 1 [Combustion]</style>
   PL:
379. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n<style="highlight">[WhenUse] 자신의 [Breath]과 대상의 [Combustion]의 합 6당, 합 위력 +1 (최대 2)</style>\n[WhenUse] 대상에게 [DianxueHongLu]가 없으면, 합 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1061601].levelList[level=4].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Combustion], [DianxueHongLu]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: If this unit's Speed is faster than the target's by 2 or more, Coin Power +1\n<style="highlight">[WhenUse] Clash Power +1 for every 6 ([Breath] on self + [Combustion] on target) (max 2)</style>\n[WhenUse] If target does not have [DianxueHongLu], Clash Power +1\n[WhenUse] Gain +3 [Breath] Count
   PL:
380. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]<style="highlight"></style>
   PL:
381. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 [DianxueHongLu]가 3 이상이면, 이 코인 재사용 (스킬당 1회)<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061601].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [DianxueHongLu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: [OnSucceedAttack] If target has 3+ [DianxueHongLu], Reuse this Coin (once per Skill)<style="highlight"></style>
   PL:
382. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 3 — opis] [ReUseOnSucceedAttack] [Combustion] 1 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061601].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack], [Combustion]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [Combustion] = 화상 / Burn
   EN: [ReUseOnSucceedAttack] Inflict 1 [Combustion]<style="highlight"></style>
   PL:
383. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 초염장
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=1].name ; dataList[id=1061602].levelList[level=2].name ; dataList[id=1061602].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Penetrate · moc bazowa: 6 · monety: 0 (—)
   limit: do 40 znaków
   EN: Virescent Flame Palm
   PL: Dłoń zielonego płomienia
384. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WinDuel] [Breath] 3 얻음\n- 대상의 [DianxueHongLu]만큼 추가로 자신의 [Breath] 횟수 증가
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [Breath], [DianxueHongLu]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: [WinDuel] Gain 3 [Breath]\n- Gain [Breath] Count equal to [DianxueHongLu] on target
   PL:
385. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 375 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
387. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [DianxueHongLu]가 2 이상이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DianxueHongLu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: [OnSucceedAttack] If target has 2+ [DianxueHongLu], Reuse this Coin (once per Skill)
   PL:
388. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">자신의 속도가 대상보다 높을수록 코인 위력 +1 (속도 차이 2당 코인 위력 +1. 최대 2)</style>\n[WinDuel] [Breath] 3 얻음\n- 대상의 [DianxueHongLu]만큼 추가로 자신의 [Breath] 횟수 증가
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=2].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WinDuel], [Breath], [DianxueHongLu]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: <style="highlight">If this unit's Speed is faster than the target's, gain Coin Power based on Speed difference (Coin Power +1 for every 2 Speed difference; max 2)</style>\n[WinDuel] Gain 3 [Breath]\n- Gain [Breath] Count equal to [DianxueHongLu] on target
   PL:
389. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +<style="highlight">2</style> [Breath] Count
   PL:
390. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] <style="highlight">2</style> 부여
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=2].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Combustion]
   PL:
391. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Combustion] 횟수 1 증가</style>
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Combustion] Count</style>
   PL:
392. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [DianxueHongLu]가 2 이상이면, 이 코인 재사용 (스킬당 1회)<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1061602].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [DianxueHongLu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: [OnSucceedAttack] If target has 2+ [DianxueHongLu], Reuse this Coin (once per Skill)<style="highlight"></style>
   PL:
393. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 3 — opis] <style="highlight">[ReUseOnSucceedAttack] [DianxueHongLu]만큼 [DefenseDown] 부여 (턴당 1회)</style>
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=2].coinlist[#1].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack], [DianxueHongLu], [DefenseDown]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: <style="highlight">[ReUseOnSucceedAttack] Inflict [DefenseDown] equal to [DianxueHongLu] on target (once per turn)</style>
   PL:
394. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 자신의 속도가 대상보다 높을수록 코인 위력 +1 (속도 차이 2당 코인 위력 +1. 최대 2)\n<style="highlight">[WhenUse] 자신의 [Breath]과 대상의 [Combustion]의 합이 6 이상이면, 최종 위력 +1</style>\n[WinDuel] [Breath] 3 얻음\n- 대상의 [DianxueHongLu]만큼 추가로 자신의 [Breath] 횟수 증가
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=4].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Combustion], [WinDuel], [DianxueHongLu]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [WinDuel] = [합 승리시] / [Clash Win]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: If this unit's Speed is faster than the target's, gain Coin Power based on Speed difference (Coin Power +1 for every 2 Speed difference; max 2)\n<style="highlight">[WhenUse] At 6+ ([Breath] on self + [Combustion] on target), Final Power +1</style>\n[WinDuel] Gain 3 [Breath]\n- Gain [Breath] Count equal to [DianxueHongLu] on target
   PL:
395. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
396. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]<style="highlight"></style>
   PL:
397. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count<style="highlight"></style>
   PL:
398. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 3 — opis] [ReUseOnSucceedAttack] [DianxueHongLu]만큼 [DefenseDown] 부여 (턴당 1회)<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061602].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack], [DianxueHongLu], [DefenseDown]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [ReUseOnSucceedAttack] Inflict [DefenseDown] equal to [DianxueHongLu] on target (once per turn)<style="highlight"></style>
   PL:
399. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 마지막 수까지 받아주시겠어요?
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=3].name ; dataList[id=1061603].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 5 · monety: 3 (+4)
   limit: do 60 znaków
   EN: Take the Hit to the Last Blow, Please?
   PL: Zechcesz przyjąć wszystkie ciosy, do ostatniego?
400. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n[WinDuel] [Breath] 3 얻음\n- 대상의 [DianxueHongLu]만큼 추가로 자신의 [Breath] 횟수 증가
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=3].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [WinDuel], [Breath], [DianxueHongLu]
   znaczenie tagów: [WinDuel] = [합 승리시] / [Clash Win]; [Breath] = 호흡 / Poise; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: If this unit's Speed is faster than the target's by 2 or more, Coin Power +1\n[WinDuel] Gain 3 [Breath]\n- Gain [Breath] Count equal to [DianxueHongLu] on target
   PL:
401. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 375 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 375 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
403. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] 크리티컬 피해량 +(자신의 [Breath] + 대상의 [Combustion])% (최대 20%)
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath], [Combustion]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn
   EN: Deal +([Breath] on self + [Combustion] on target)% damage on Critical Hit (max 20%)
   PL:
404. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count
   PL:
405. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 3 — opis] [CriticalOnSucceedAttack] [DefenseDown] 2 부여 (턴당 2회)
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack], [DefenseDown]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [CriticalOnSucceedAttack] Inflict 2 [DefenseDown] (2 times per turn)
   PL:
406. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 대상에게 [DianxueHongLu]가 있으면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=3].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DianxueHongLu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: [OnSucceedAttack] If target has [DianxueHongLu], Reuse this Coin (once per Skill)
   PL:
407. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 5 — opis] [ReUseOnSucceedAttack] 이 코인 최종 피해량의 (대상의 [Combustion] x 2)%만큼 분노 피해 (최대 40%)
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=3].coinlist[#2].coindescs[#4].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [Combustion]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [Combustion] = 화상 / Burn
   EN: [ReUseOnSucceedAttack] Deal Wrath damage equal to ([Combustion] on target x 2)% of this Coin's final damage (max 40%)
   PL:
408. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n<style="highlight">[WhenUse] 자신의 [Breath]과 대상의 [Combustion]의 합이 6 이상이면, 코인 위력 +1</style>\n[WinDuel] [Breath] <style="highlight">5</style> 얻음\n- 대상의 [DianxueHongLu]만큼 추가로 자신의 [Breath] 횟수 증가
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=4].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Combustion], [WinDuel], [DianxueHongLu]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn; [WinDuel] = [합 승리시] / [Clash Win]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: If this unit's Speed is faster than the target's by 2 or more, Coin Power +1\n<style="highlight">[WhenUse] At 6+ ([Breath] on self + [Combustion] on target), Coin Power +1</style>\n[WinDuel] Gain <style="highlight">5</style> [Breath]\n- Gain [Breath] Count equal to [DianxueHongLu] on target
   PL:
409. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">2</style> 부여
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 390 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
410. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] <style="highlight">2</style> 부여
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 390 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
411. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] 크리티컬 피해량 +(자신의 [Breath] + 대상의 [Combustion])% (최대 <style="highlight">30</style>%)
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Breath], [Combustion]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Combustion] = 화상 / Burn
   EN: Deal +([Breath] on self + [Combustion] on target)% damage on Critical Hit (max <style="highlight">30</style>%)
   PL:
412. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 397 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] [CriticalOnSucceedAttack] [DefenseDown] 2 부여 (턴당 2회)<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttack], [DefenseDown]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [CriticalOnSucceedAttack] Inflict 2 [DefenseDown] (2 times per turn)<style="highlight"></style>
   PL:
414. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 대상에게 [DianxueHongLu]가 있으면, 이 코인 재사용 (스킬당 1회)<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [DianxueHongLu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: [OnSucceedAttack] If target has [DianxueHongLu], Reuse this Coin (once per Skill)<style="highlight"></style>
   PL:
415. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 5 — opis] [ReUseOnSucceedAttack] 이 코인 최종 피해량의 (대상의 [Combustion] x 2)%만큼 분노 피해 (최대 40%)<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061603].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack], [Combustion]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [Combustion] = 화상 / Burn
   EN: [ReUseOnSucceedAttack] Deal Wrath damage equal to ([Combustion] on target x 2)% of this Coin's final damage (max 40%)<style="highlight"></style>
   PL:
416. [Obrona (ulepszenia 1,4) — nazwa] 구름처럼 가벼이
   źródło: Skills_personality-06.json :: dataList[id=1061604].levelList[level=1].name ; dataList[id=1061604].levelList[level=4].name
   kontekst: grzech: Wrath · typ: obrona: unik · moc bazowa: 4 · monety: 0 (—)
   limit: do 40 znaków
   EN: Light as a Tuft of Cloud
   PL: Lekko jak obłok
417. [Obrona (ulepszenie 1) — opis] 자신의 속도가 공격자보다 2 이상 높으면, 코인 위력 +1\n[StartBattle] 자신의 [Breath] 횟수 2 증가 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061604].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Breath] = 호흡 / Poise
   EN: If this unit's Speed is faster than the attacker's by 2 or more, Coin Power +1\n[StartBattle] Gain +2 [Breath] Count (once per turn)
   PL:
418. [Obrona (ulepszenie 4) — opis] 자신의 속도가 공격자보다 2 이상 높으면, 코인 위력 +1\n[StartBattle] 자신의 [Breath] 횟수 <style="highlight">3</style> 증가 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061604].levelList[level=4].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Breath] = 호흡 / Poise
   EN: If this unit's Speed is faster than the attacker's by 2 or more, Coin Power +1\n[StartBattle] Gain +<style="highlight">3</style> [Breath] Count (once per turn)
   PL:
419. [Pasywka bojowa (od ulepszenia 1) — nazwa] 입회하의 결투
   źródło: Passives.json :: dataList[id=1061602].name
   limit: do 40 znaków
   EN: A Duel Witnessed
   PL: Pojedynek przy świadkach
420. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 첫 등장 시 대기 인원 또는 서포트 인원으로 편성된 섕크 협회 소속 아군 인격 수만큼 [DuelSousTemoinsEast] 얻음 (최대 3, 사망자 포함)\n\n기본 공격 스킬로 마지막에 적중한 대상에게 다음 턴에 [DianxueHongLu] 1 부여 (턴당 1회, 집중 전투면, 부위에 부여)
   źródło: Passives.json :: dataList[id=1061602].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [DuelSousTemoinsEast], [DianxueHongLu]
   znaczenie tagów: [DuelSousTemoinsEast] = 입회 - 동부 섕크 / Witnessed - Eastern Cinq; [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu
   EN: Upon entering the Encounter for the first time, gain [DuelSousTemoinsEast] equal to the number of "Cinq Association" Identities set as Backup or Support Units (max 3, including defeated units)\n\nAgainst the target a Base Attack Skill hit last, inflict 1 [DianxueHongLu] next turn (once per turn; in Focused Encounters, the Part)
   PL:
421. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Wrath, posiadane 2× Pride) — nazwa] 초염옥구
   źródło: Passives.json :: dataList[id=1061601].name
   limit: do 40 znaków
   EN: Virescent Pyrojade
   PL: Zielonopłomienny nefryt
422. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Wrath, posiadane 2× Pride) — opis] 합 승리 시 대상에게 점혈이 있으면, [DianxueHongLu] 1 부여 (턴당 1회)\n\n턴 종료 시 자신의 [Breath] 위력 5당, 다음 턴에 [Agility] 1 얻음 (최대 2)\n\n크리티컬 피해량 +(대상의 [Combustion] 위력)% (최대 15%)
   źródło: Passives.json :: dataList[id=1061601].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [DianxueHongLu], [Breath], [Agility], [Combustion]
   znaczenie tagów: [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu; [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste; [Combustion] = 화상 / Burn
   EN: On Clash Win, if target has Nerve Strike, inflict 1 [DianxueHongLu] (once per turn)\n\nTurn End: Gain 1 [Agility] next turn for every 5 [Breath] Potency on self (max 2)\n\nDeal +([Combustion] Potency on target)% damage on Critical Hit (max 15%)
   PL:
423. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Wrath, posiadane 2× Pride) — nazwa] 초염옥구
   źródło: Passives.json :: dataList[id=1061611].name
   (powtórzenie elementu 421 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Wrath, posiadane 2× Pride) — opis] 합 승리 시 대상에게 점혈이 있으면, [DianxueHongLu] 1 부여 (턴당 1회)\n\n턴 종료 시 자신의 [Breath] 위력 <style="highlight">3</style>당, 다음 턴에 [Agility] 1 얻음 (최대 2)\n\n크리티컬 피해량 +(대상의 [Combustion] 위력)% (최대 15%)\n<style="highlight">- 대상의 [DianxueHongLu] 1당, 최댓값 5% 증가</style>
   źródło: Passives.json :: dataList[id=1061611].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DianxueHongLu], [Breath], [Agility], [Combustion]
   znaczenie tagów: [DianxueHongLu] = 점혈 - 홍루 / Nerve Strike - Hong Lu; [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste; [Combustion] = 화상 / Burn
   EN: On Clash Win, if target has Nerve Strike, inflict 1 [DianxueHongLu] (once per turn)\n\nTurn End: Gain 1 [Agility] next turn for every <style="highlight">3</style> [Breath] Potency on self (max 2)\n\nDeal +([Combustion] Potency on target)% damage on Critical Hit (max 15%)\n<style="highlight">- Increase max cap by 5% for every 1 [DianxueHongLu] on the target</style>
   PL:
425. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Wrath) — nazwa] 퇴로를 녹여둘게요
   źródło: Passives.json :: dataList[id=1061621].name
   limit: do 40 znaków
   EN: I'll Melt Open the Way Out
   PL: Wytopię wam drogę odwrotu
426. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Wrath) — opis] 속도가 가장 빠른 아군이 [Combustion] 또는 특수 화상을 보유한 적에게 합 승리 시, 다음 턴에 [Binding] 1 부여 (턴당 1회)\n- 대상의 [Combustion] 횟수가 4 이하면, 추가로 이번 턴에 대상의 [Combustion] 횟수 1 증가\n- 대상의 [Combustion] 횟수가 5 이상이면, 추가로 이번 턴에 [Combustion] 3 부여
   źródło: Passives.json :: dataList[id=1061621].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Binding]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Binding] = 속박 / Bind
   EN: 1 ally with the fastest Speed: On Clash Win against enemies that have [Combustion] or "Unique Burn", inflict 1 [Binding] next turn (once per turn)\n- If target has 4- [Combustion] Count, also inflict +1 [Combustion] Count to the said target this turn\n- If target has 5+ [Combustion] Count, also inflict 3 [Combustion] to the said target this turn
   PL:
427. [Kwestia głosowa [get_10616_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=get_10616_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Kwestia głosowa [get_10616_1] (Identity Acquisition)] 엇차, 좀 지나갈게요~ 아, 대리결투로 온 건 아니니까 하시던 거 계속 하셔도 된답니다? 여기, 유포면 하나요!
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=get_10616_1].dlg
   limit: do 220 znaków
   EN: Whoops, just squeezing through~ Oh, please don't let me interrupt you—I'm not here to stand in as proxy for anyone's duel. A bowl of biangbiang noodles over here, please!
   PL:
429. [Kwestia głosowa [lobby_morning_10616_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=lobby_morning_10616_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
430. [Kwestia głosowa [lobby_morning_10616_1] (Morning Greeting)] 이곳의 아침은 시끌벅적한 게 활기차서 마음에 든답니다. 뭐~ 대부분은 무언가 부서지거나 날아다니는 소리긴 하지만요. 그래도 집중해서 듣고 있는 게 아니라면… 여러 소리가 섞여서, 나름대로 운치가 있답니다?
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=lobby_morning_10616_1].dlg
   limit: do 400 znaków
   EN: I do enjoy how lively this place becomes in the morning. The noise makes everything feel so full of life! Though, mm~ most of that bustle does seem to come from furniture shattering and people being thrown about. Still... If you admire them from a distance, the sounds blur together into a certain rustic charm.
   PL:
431. [Kwestia głosowa [lobby_noon_10616_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=lobby_noon_10616_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
432. [Kwestia głosowa [lobby_noon_10616_1] (Afternoon Greeting)] 음, 이거로군요? 같은 협회의 동료분이 어찌나 입이 닳도록 칭찬을 하시는지~ '아직 안 먹어봤다'고 또 다시 대답했다간 제게 결투를 걸어버리겠다고 으름장을 놓으시는데… 대체 어느 정도일까요?
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=lobby_noon_10616_1].dlg
   limit: do 320 znaków
   EN: Mm~ So this is the must-try dish my colleague kept raving about. Can't wait to see whether it can live up to such a glowing recommendation as "If you <i>still</i> haven't tried it by the time I ask you again, we're going to have to settle this with a duel!"
   PL:
433. [Kwestia głosowa [lobby_night_10616_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=lobby_night_10616_1].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
434. [Kwestia głosowa [lobby_night_10616_1] (Evening Greeting)] 초염옥구의 활용도가 단지 녹이는 데만 있는 건 아니랍니다. 자, 여기… 날이 어두워지니 아무래도 좀 쌀쌀하죠? 제 주변으로 오세요. 따스해질 거예요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=lobby_night_10616_1].dlg
   limit: do 210 znaków
   EN: The Virescent Pyrojade is useful for much more than simply melting things, you know. Here, come closer. It'll warm you right up in this brisk air after sundown.
   PL:
435. [Kwestia głosowa [smalltalk_10616_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=smalltalk_10616_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Kwestia głosowa [smalltalk_10616_1] (Chatter #1)] 음… 네, 아무래도 그렇죠? 저희 지부가 근처에 있어서 그런건지, 아니면 원래 자주 이러는 곳이라 저희 지부가 세워지게 된 건지… 주변 객잔에는 툭하면 싸우시는 분들이 많다니까요.\n물론~ 저희는 의뢰가 늘어나서 좋지만요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=smalltalk_10616_1].dlg
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hmm... I suppose so? But it's a bit of a chicken-and-egg problem, isn't it? Do people choose these parts for brawls because our branch is nearby, or did we build the branch here because we saw the business opportunity ripe for the picking? Whichever is the case, believe me, scarcely a day passes here without a fight breaking out at one of the nearby kezhans.\nNot that we mind, of course~ It only means more commissions for us.
   PL:
437. [Kwestia głosowa [smalltalk_10616_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=smalltalk_10616_2].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
438. [Kwestia głosowa [smalltalk_10616_2] (Chatter #2)] 왜 저를 보고 그렇게 눈을 피하시는… 아, 지난 결투 때 제 상대셨던 분이였군요! 상처는 괜찮으신가요?\n그렇게 피하시지 않으셔도 된답니다. 그건 그냥 일이었고, 사적인 감정은 없는걸요? 몸이 따뜻해지시게 샤오룽바오라도 사드릴까요? 덕분에 그날은 꽤 벌어들였으니까요!
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=smalltalk_10616_2].dlg
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Excuse me, I noticed you were actively avoiding eye contact with me, and I was wondering if—Oh, I remember now! You were my opponent in that last duel! How are your wounds?\nYou don't have to avoid me—that was just work, you know? No hard feelings at all. Ah, would you like some hot xiaolongbao to warm you up? My treat! Thanks to you, I've made quite a bit of coin. It's the least I can do!
   PL:
439. [Kwestia głosowa [smalltalk_10616_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=smalltalk_10616_3].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Kwestia głosowa [smalltalk_10616_3] (Chatter #3)] 결투라는 것, 참 좋지 않나요? 규칙 없이 그저 싸우기만 한다면 누군가를 상처입히기만 할 뿐일 무술이… 예를 갖춰 인사하고, 모든 것을 끝낸 후에는 다시 악수와 함께 뒤끝없는 일상으로 돌아간다는 점 말이예요.\n에이, 3단계 결투는 자주 일어나는 일은 아니잖아요?
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=smalltalk_10616_3].dlg
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's a certain elegance to duels as a concept, don't you think? It is, in essence, a simple, no-holds-barred contest of martial arts meant to hurt each other... But we start it off with a polite bow, shake hands once we're done, and everything goes back to the way they used to be with no lingering ill will.\nWhat about Level 3 Duels, you ask? Well, those don't get called all that often anyway.
   PL:
441. [Kwestia głosowa [smalltalk_10616_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=smalltalk_10616_4].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [Kwestia głosowa [smalltalk_10616_4] (Post-Uptie Chat 1)] 원하시는 무기를 고르세요. 가능한 익숙한 걸 선택하시는 것이 좋답니다. 아, 여기 없는 것이라도 필요한 걸 말씀해주시면 지부에서 금방 가져다 주실 거예요.\n아쉽지만 말도 안 되는 무기를 말씀하셔서 결투를 무르는 건 하실 수 없을 거예요. 저희는 어떤 무기든 가져다 드릴 테니까요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=smalltalk_10616_4].dlg
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Please choose whichever weapon you prefer! I recommend going with something you're most familiar with. Ah, don't worry if you don't see your weapon of choice—just let us know what it is, and our Association will have one brought over in no time.\nJust be aware that requesting a weapon you think is impossible to procure is not a way out of the duel. Whichever type of weapon you choose, we'll be sure to get it for you.
   PL:
443. [Kwestia głosowa [smalltalk_10616_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=smalltalk_10616_5].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [Kwestia głosowa [smalltalk_10616_5] (Post-Uptie Chat 2)] 후후, 2단계 결투일 뿐인데 너무 열 올리시지 않는게 좋아요. 목숨을 걸 필요가 전혀 없는 규칙이잖아요? 순순히 항복하시고…\n바로 복수 대결의 대리로 저를 지명해주신다면 5할 정도 저렴한 금액으로 도와드릴게요, 훗.
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=smalltalk_10616_5].dlg
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Fuhu, there's no need to get so heated about losing a Level 2 Duel. Nowhere in its rules does it say that it has to be a fight to the death, does it? So why not just yield and make this easy for the both of us, and...\n... <size=75%>By the way, there's nothing stopping you from electing me as your revenge duel proxy right away—how's that for a plan? I'll even throw in a 50% discount on the contract fee, hehe.</size>
   PL:
445. [Kwestia głosowa [neglect_10616_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=neglect_10616_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Kwestia głosowa [neglect_10616_1] (Idle)] 어이쿠, 이쪽으로 던지시면… 결투 신청이라고 받아들여도 될까요? 아하하, 농담이예요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=neglect_10616_1].dlg
   limit: do 140 znaków
   EN: Whoa, you <i>do</i> know that tossing that thing at me means a declaration of duel, don't you? Ahaha, just kidding.
   PL:
447. [Kwestia głosowa [gacksung_10616_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=gacksung_10616_1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [Kwestia głosowa [gacksung_10616_1] (Uptying)] 자. 지금부터는 섕크가 이 결투를 담당한답니다. 음… 이대로 가면 당신 멱살부터 녹아내릴텐데, 항복하시겠나요?
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=gacksung_10616_1].dlg
   limit: do 220 znaków
   EN: Okay. Now, the Cinq will be taking over this duel. Hm... Why don't you yield? You might want to decide soon, because you're <i>this</i> close to catching fire, from the collar up.
   PL:
449. [Kwestia głosowa [formation_10616_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=formation_10616_1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
450. [Kwestia głosowa [formation_10616_1] (Deployment)] 네, 그럼요. 맡겨주세요~
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=formation_10616_1].dlg
   limit: do 120 znaków
   EN: Why, of course. You can count on me~
   PL:
451. [Kwestia głosowa [battleentry_10616_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battleentry_10616_1].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [Kwestia głosowa [battleentry_10616_1] (Stage Entry)] 동부 섕크 3과, 홍루입니다.
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battleentry_10616_1].dlg
   limit: do 120 znaków
   EN: Cinq Association East Section 3—Hong Lu.
   PL:
453. [Kwestia głosowa [battle_select_10616_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_select_10616_1].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [Kwestia głosowa [battle_select_10616_1] (Viewed in Battle)] 의뢰의 초과 예약은 금지되어 있어서요~
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_select_10616_1].dlg
   limit: do 120 znaków
   EN: Oh, sorry. We're prohibited from overbooking commissions~
   PL:
455. [Kwestia głosowa [battle_endcommand_10616_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_endcommand_10616_1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [Kwestia głosowa [battle_endcommand_10616_1] (Commencing Attack)] 한 수, 부탁드릴게요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_endcommand_10616_1].dlg
   limit: do 120 znaków
   EN: I do hope you'll teach me a thing or two in this bout.
   PL:
457. [Kwestia głosowa [battle_enemy_break_10616_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_enemy_break_10616_1].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Kwestia głosowa [battle_enemy_break_10616_1] (Enemy Stagger)] 어때요? 항복하시는 게…
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_enemy_break_10616_1].dlg
   limit: do 120 znaków
   EN: How about it? I think it's better you yield now...
   PL:
459. [Kwestia głosowa [battle_break_10616_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_break_10616_1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
460. [Kwestia głosowa [battle_break_10616_1] (Staggered)] 아하.
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_break_10616_1].dlg
   limit: do 120 znaków
   EN: Aha~
   PL:
461. [Kwestia głosowa [battle_kill_10616_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_kill_10616_1].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
462. [Kwestia głosowa [battle_kill_10616_1] (Enemy Killed)] 아… 저는 경고했는데 말이죠.
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_kill_10616_1].dlg
   limit: do 120 znaków
   EN: Oh... and after I went to the trouble of warning you.
   PL:
463. [Kwestia głosowa [battle_dead_10616_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_dead_10616_1].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Kwestia głosowa [battle_dead_10616_1] (Death)] 고수는 예상치 못한 순간에 나타난다더니… 정말, 이군요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_dead_10616_1].dlg
   limit: do 120 znaków
   EN: "A true master seldom makes their arrival known," they say... How very true... that is...
   PL:
465. [Kwestia głosowa [choice_success_p_10616_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=choice_success_p_10616_2].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Kwestia głosowa [choice_success_p_10616_2] (Check Passed)] 봐요, 열렸죠?
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=choice_success_p_10616_2].dlg
   limit: do 120 znaków
   EN: There we are. It's open~
   PL:
467. [Kwestia głosowa [choice_fail_n_10616_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=choice_fail_n_10616_1].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
468. [Kwestia głosowa [choice_fail_n_10616_1] (Check Failed)] 아이고, 녹은 게 굳어버렸네요…?
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=choice_fail_n_10616_1].dlg
   limit: do 120 znaków
   EN: Oh dear... I might've accidentally welded it shut...
   PL:
469. [Kwestia głosowa [battle_clear_10616_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_clear_10616_1].desc
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Kwestia głosowa [battle_clear_10616_1] (Victory Cry)] 다음에는 정식 의뢰 절차를 밟아서 대리를 맡겨주시는게 좋겠어요. 저도 어떤 분이랑 결투를 하게 될지 알아보고 오는 편이 좋으니까요…\n힘조절을 잘못했더니 항복을 받기도 전에 다들 절명해버리셔서…
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_clear_10616_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Next time, please go through the official commissioning process if you wanna hire me as your proxy duelist. I prefer having a chance to look into my prospective opponents before a fight, you see...\nI didn't know how much restraint was needed today, and the opponents all perished before I could even persuade them to yield...
   PL:
471. [Kwestia głosowa [battle_clear_ex_10616_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_clear_ex_10616_1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Kwestia głosowa [battle_clear_ex_10616_1] (Extra Conditions Fulfilled)] 네! 의뢰하신 대로 잘 해결되었죠? 여기 영수증… 어라, 왜 표정이 안 좋으시죠?\n급행의뢰할증, 결투중가담행위할증, 개인정비중의뢰할증… 모두 제대로 적용되어 있는걸요?
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_clear_ex_10616_1].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Done and done, resolved exactly as you requested! Here's your bill... Huh? You don't seem pleased... Is something the matter?\nLet's see... Rush fee, active duel intervention fee, off-duty commission fee... Yes, every surcharge has been billed appropriately, at a reasonable cap, too. There's nothing extra!
   PL:
473. [Kwestia głosowa [battle_defeat_10616_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_defeat_10616_1].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Kwestia głosowa [battle_defeat_10616_1] (Defeat Wail)] 미안해요, 의뢰를 실패할 줄은 몰랐는데… 네, 물론 의뢰 실패 비용은 제가 보상해드리죠. 다만, 단지… 왜 이 정도의 사람이 고작 여기… 아, 이 말은 신경쓰지 마셔요!
   źródło: PersonalityVoiceDlg/Voice_Honglu_EastCinq_10616.json :: dataList[id=battle_defeat_10616_1].dlg
   limit: do 330 znaków
   EN: I'm sorry. I hadn't imagined the request could fail... Yes, of course. I'll cover the failure compensation in full. It's just that... I simply can't understand what a person of such skill is doing in a place like this... Oh, I... never mind what I said!
   PL:

## [000] Haute Couture:: Le Noir 3F Public Address Room — Hong Lu — 오트쿠튀르:: 르누아르 3F 방송실
- ID Tożsamości: `10617` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 8 · HP bazowe: 95 · szybkość: 3–5 / 3–6 / 4–6 / 4–6
- odporności: Slash ×1 (Normal), Penetrate ×2 (Fatal), Hit ×0,5 (Endured) · słowa kluczowe: Charge, Tremor

475. [Karta Tożsamości — tytuł] 오트쿠튀르::\n르누아르 3F 방송실
   źródło: Personalities.json :: dataList[id=10617].title
   limit: do 70 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haute Couture::\nLe Noir\n3F Public\nAddress Room
   PL: Haute Couture::\nRadiowęzeł Le Noir, 3. piętro
476. [Karta Tożsamości — nazwa] 홍루
   źródło: Personalities.json :: dataList[id=10617].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Karta Tożsamości — nazwa z tytułem] 홍루
   źródło: Personalities.json :: dataList[id=10617].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
478. [Karta Tożsamości — opis] 홍루의 열일곱번째 인격
   źródło: Personalities.json :: dataList[id=10617].desc
   limit: do 120 znaków
   EN: Hong Lu's 17th Identity
   PL:
479. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 귀를 기울여주세요
   źródło: Skills_personality-06.json :: dataList[id=1061701].levelList[level=1].name ; dataList[id=1061701].levelList[level=2].name ; dataList[id=1061701].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Please Listen to Me
   PL: Proszę mnie wysłuchać
480. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +2 [ChargeNoirAlly] Count
   PL:
481. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-06.json :: dataList[id=1061701].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1061701].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL:
482. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 코인 위력 +1 (최대 2)</style>
   źródło: Skills_personality-06.json :: dataList[id=1061701].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WhenUse], [ChargeNoirAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation
   EN: <style="highlight">[WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Coin Power +1 (max 2 times)</style>
   PL:
483. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-06.json :: dataList[id=1061701].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">3</style> [ChargeNoirAlly] Count
   PL:
484. [Umiejętność 1 (×3) (ulepszenie 4) — opis] <style="highlight">자신의 [ChargeNoirAlly] 위력 2당 피해량 +5% (최대 10%)</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 코인 위력 +1 (최대 2)\n<style="highlight">[EndSkillAll] 자신의 [ChargeNoirAlly] 횟수가 10 미만이면, 자신의 [ChargeNoirAlly] 횟수 3 증가</style>
   źródło: Skills_personality-06.json :: dataList[id=1061701].levelList[level=4].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeNoirAlly], [WhenUse], [EndSkillAll]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [EndSkillAll] = [스킬 종료시] / [Skill End]
   EN: <style="highlight">Deal +5% damage for every 2 [ChargeNoirAlly] Potency on self (max 10%)</style>\n[WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Coin Power +1 (max 2 times)\n<style="highlight">[EndSkillAll] At fewer than 10 [ChargeNoirAlly] Count, gain +3 [ChargeNoirAlly] Count</style>
   PL:
485. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-06.json :: dataList[id=1061701].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">4</style> [ChargeNoirAlly] Count
   PL:
486. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">3</style> 부여
   źródło: Skills_personality-06.json :: dataList[id=1061701].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Vibration]
   PL:
487. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 반복 재생 반복
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=1].name ; dataList[id=1061702].levelList[level=2].name ; dataList[id=1061702].levelList[level=4].name
   kontekst: grzech: Envy · typ: Hit · moc bazowa: 4 · monety: 2 (+6)
   limit: do 40 znaków
   EN: Repeat on Repeat
   PL: Powtórka w pętli
488. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL:
489. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +3 [ChargeNoirAlly] Count
   PL:
490. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] 자신에게 [TimeToListenHonglu]이 있으면, 이 코인 1회 재사용 (스킬당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1061702].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1061702].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TimeToListenHonglu]
   znaczenie tagów: [TimeToListenHonglu] = 경청의 시간 / Time to Listen
   EN: If this unit has [TimeToListenHonglu], Reuse this Coin once (once per Skill)
   PL:
491. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [WarinessHonglu] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1061702].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1061702].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [WarinessHonglu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [WarinessHonglu] = 경청 형벌 / Auditive Punishment
   EN: [OnSucceedAttack] Inflict 1 [WarinessHonglu]
   PL:
492. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 3 — opis] [ReUseOnSucceedAttack] 정신력 피해 3
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=1061702].levelList[level=2].coinlist[#1].coindescs[#2].desc ; dataList[id=1061702].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]
   EN: [ReUseOnSucceedAttack] Deal 3 SP damage
   PL:
493. [Umiejętność 2 (×2) (ulepszenia 1–2) — moneta 2, efekt 4 — opis] [ReUseOnSucceedAttack] 다음 턴에 [AmberResistDown] 1 부여 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=1].coinlist[#1].coindescs[#3].desc ; dataList[id=1061702].levelList[level=2].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [AmberResistDown]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [AmberResistDown] = 나태 내성 약화 / Sloth Resist Down
   EN: [ReUseOnSucceedAttack] Inflict 1 [AmberResistDown] next turn (once per turn)
   PL:
494. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 코인 위력 +1 (최대 2)</style>
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=2].desc
   (powtórzenie elementu 482 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">+3</style> [Vibration] Count
   PL:
496. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=2].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
497. [Umiejętność 2 (×2) (ulepszenie 4) — opis] <style="highlight">자신의 [ChargeNoirAlly] 위력 2당 피해량 +10% (최대 20%)</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=4].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeNoirAlly], [WhenUse]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]
   EN: <style="highlight">Deal +10% damage for every 2 [ChargeNoirAlly] Potency on self (max 20%)</style>\n[WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Coin Power +1 (max 2 times)
   PL:
498. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count<style="highlight"></style>
   PL:
499. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">5</style> 증가
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +<style="highlight">5</style> [ChargeNoirAlly] Count
   PL:
500. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 4 — opis] [ReUseOnSucceedAttack] <style="highlight">이번 턴과</style> 다음 턴에 [AmberResistDown] 1 부여 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061702].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack], [AmberResistDown]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [AmberResistDown] = 나태 내성 약화 / Sloth Resist Down
   EN: [ReUseOnSucceedAttack] Inflict 1 [AmberResistDown] <style="highlight">this turn and</style> next turn (once per turn)
   PL:
501. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 끔찍한 반복 재생
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=3].name ; dataList[id=1061703].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Hit · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Horribly Infinite Replay
   PL: Straszliwa nieskończona powtórka
502. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 자신의 [ChargeNoirAlly] 위력 2당 피해량 +10% (최대 30%)\n[WhenUse] (자신의 [ChargeNoirAlly] 위력 x 2)만큼 [NoirBindArmorAlly] 얻음 (스킬당 최대 10)\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 5 소모하여, 코인 위력 +1 (최대 3)\n[EndSkill] 자신에게 [TimeToListenHonglu]이 없으면, [ReadyToListenHonglu] 1 얻음 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=3].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoirAlly], [WhenUse], [NoirBindArmorAlly], [EndSkill], [TimeToListenHonglu], [ReadyToListenHonglu]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [NoirBindArmorAlly] = 르누아르 우스티드 원단 코트 / Le Noir: Worsted Overcoat; [EndSkill] = [공격 종료시] / [Attack End]; [TimeToListenHonglu] = 경청의 시간 / Time to Listen; [ReadyToListenHonglu] = 낭독 준비 / Ready to Narrate
   EN: Deal +10% damage for every 2 [ChargeNoirAlly] Potency on self (max 30%)\n[WhenUse] Gain ([ChargeNoirAlly] Potency on self x 2) [NoirBindArmorAlly] (max 10 per Skill)\n[WhenUse] Consume 5 [ChargeNoirAlly] Count to gain Coin Power +1 (max 3 times)\n[EndSkill] If this unit does not have [TimeToListenHonglu], gain 1 [ReadyToListenHonglu] (once per turn)
   PL:
503. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1061703].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL:
504. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1061703].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL:
505. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion], 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1061703].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
506. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] 자신에게 [TimeToListenHonglu]이 있으면, 이 코인 1회 재사용 (스킬당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1061703].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 490 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
507. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [WarinessHonglu] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 491 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 3 — opis] [ReUseOnSucceedAttack] 정신력 피해 5
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]
   EN: [ReUseOnSucceedAttack] Deal 5 SP damage
   PL:
509. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 4 — opis] [ReUseOnSucceedAttack] 이 코인 최종 피해량의 20%만큼 나태 피해
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=3].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]
   EN: [ReUseOnSucceedAttack] Deal Sloth Damage equal to 20% of this Coin's final damage
   PL:
510. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 자신의 [ChargeNoirAlly] 위력 2당 피해량 +10% (최대 30%)\n[WhenUse] (자신의 [ChargeNoirAlly] 위력 x <style="highlight">3</style>)만큼 [NoirBindArmorAlly] 얻음 (스킬당 최대 <style="highlight">15</style>)\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 5 소모하여, 코인 위력 +1 (최대 3)\n[EndSkill] 자신에게 [TimeToListenHonglu]이 없으면, [ReadyToListenHonglu] 1 얻음 (턴당 1회)
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeNoirAlly], [WhenUse], [NoirBindArmorAlly], [EndSkill], [TimeToListenHonglu], [ReadyToListenHonglu]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [NoirBindArmorAlly] = 르누아르 우스티드 원단 코트 / Le Noir: Worsted Overcoat; [EndSkill] = [공격 종료시] / [Attack End]; [TimeToListenHonglu] = 경청의 시간 / Time to Listen; [ReadyToListenHonglu] = 낭독 준비 / Ready to Narrate
   EN: Deal +10% damage for every 2 [ChargeNoirAlly] Potency on self (max 30%)\n[WhenUse] Gain ([ChargeNoirAlly] Potency on self x <style="highlight">3</style>) [NoirBindArmorAlly] (max <style="highlight">15</style> per Skill)\n[WhenUse] Consume 5 [ChargeNoirAlly] Count to gain Coin Power +1 (max 3 times)\n[EndSkill] If this unit does not have [TimeToListenHonglu], gain 1 [ReadyToListenHonglu] (once per turn)
   PL:
511. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 [ChargeNoirAlly] 위력이 2 이상이면, [VibrationExplosion], 대상의 [Vibration] 횟수 1 감소</style>
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ChargeNoirAlly], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[OnSucceedAttack] At 2+ [ChargeNoirAlly] Potency, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1</style>
   PL:
512. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [WarinessHonglu] 1 부여<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [WarinessHonglu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [WarinessHonglu] = 경청 형벌 / Auditive Punishment
   EN: [OnSucceedAttack] Inflict 1 [WarinessHonglu]<style="highlight"></style>
   PL:
513. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 4 — opis] [ReUseOnSucceedAttack] 정신력 피해 5<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]
   EN: [ReUseOnSucceedAttack] Deal 5 SP damage<style="highlight"></style>
   PL:
514. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 5 — opis] [ReUseOnSucceedAttack] 이 코인 최종 피해량의 <style="highlight">30%</style>만큼 나태 피해
   źródło: Skills_personality-06.json :: dataList[id=1061703].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttack]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]
   EN: [ReUseOnSucceedAttack] Deal Sloth Damage equal to <style="highlight">30</style>% of this Coin's final damage
   PL:
515. [Obrona (ulepszenia 1,4) — nazwa] 안내방송
   źródło: Skills_personality-06.json :: dataList[id=1061704].levelList[level=1].name ; dataList[id=1061704].levelList[level=4].name
   kontekst: grzech: Sloth · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Customer Announcement
   PL: Komunikat
516. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[StartBattle] 자신에게 [SupportProtect]가 없으면, [SupportProtect] 1 얻음\n[WhenUse] 자신의 [ChargeNoirAlly] 위력만큼 [NoirBindArmorAlly] 얻음 (스킬당 최대 5)\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1061704].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [StartBattle], [SupportProtect], [WhenUse], [ChargeNoirAlly], [NoirBindArmorAlly]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [NoirBindArmorAlly] = 르누아르 우스티드 원단 코트 / Le Noir: Worsted Overcoat
   EN: [DuelCounter]\n[StartBattle] If this unit does not have [SupportProtect], gain 1 [SupportProtect]\n[WhenUse] Gain [NoirBindArmorAlly] equal to [ChargeNoirAlly] Potency on self (max 5 per Skill)\n[WhenUse] Gain +2 [ChargeNoirAlly] Count
   PL:
517. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL:
518. [Obrona (ulepszenia 1,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-06.json :: dataList[id=1061704].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1061704].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 517 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
519. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n<style="highlight">자신의 [ChargeNoirAlly] 위력 2당 피해량 +25% (최대 75%)</style>\n[StartBattle] 자신에게 [SupportProtect]가 없으면, [SupportProtect] 1 얻음\n<style="highlight">[BeforeUse] 자신에게 [TimeToListenHonglu]이 있으면, ‘끔찍한 반복 재생’으로 발동됨 (전투당 1회)\n[WhenUse] 자신의 [ChargeNoirAlly] 위력 3당 코인 위력 +1 (최대 2)</style>\n[WhenUse] <style="highlight">(자신의 [ChargeNoirAlly] 위력 x 3)</style>만큼 [NoirBindArmorAlly] 얻음 (스킬당 최대 <style="highlight">15</style>)\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-06.json :: dataList[id=1061704].levelList[level=4].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [ChargeNoirAlly], [StartBattle], [SupportProtect], [BeforeUse], [TimeToListenHonglu], [WhenUse], [NoirBindArmorAlly]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [ChargeNoirAlly] = 보존 / Preservation; [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [BeforeUse] = [사용전] / [Before Use]; [TimeToListenHonglu] = 경청의 시간 / Time to Listen; [WhenUse] = [사용시] / [On Use]; [NoirBindArmorAlly] = 르누아르 우스티드 원단 코트 / Le Noir: Worsted Overcoat
   EN: [DuelCounter]\n<style="highlight">Deal +25% damage for every 2 [ChargeNoirAlly] Potency on self (max 75%)</style>\n[StartBattle] If this unit does not have [SupportProtect], gain 1 [SupportProtect]\n<style="highlight">[BeforeUse] If this unit has [TimeToListenHonglu], activate "Horribly Infinite Replay" instead (once per Encounter)\n[WhenUse] Coin Power +1 for every 3 [ChargeNoirAlly] Potency on self (max 2)</style>\n[WhenUse] <style="highlight">Gain ([ChargeNoirAlly] Potency on self x 3) [NoirBindArmorAlly]</style> (max <style="highlight">15</style> per Skill)\n[WhenUse] Gain +<style="highlight">4</style> [ChargeNoirAlly] Count
   PL:
520. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">2</style> 부여
   źródło: Skills_personality-06.json :: dataList[id=1061704].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Vibration]
   PL:
521. [Obrona (ulepszenia 1,4) — nazwa] 경고방송
   źródło: Skills_personality-06.json :: dataList[id=1061705].levelList[level=1].name ; dataList[id=1061705].levelList[level=4].name
   kontekst: grzech: Sloth · typ: obrona: blok · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Warning Announcement
   PL: Komunikat ostrzegawczy
522. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n[SupportProtect] 전용 스킬\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 6 소모하여 다음 턴에 [SupportProtect] 1 얻음 (턴당 1회)\n[WhenUse] 자신에게 [TimeToListenHonglu]이 없으면, [ReadyToListenHonglu] 1 얻음 (턴당 1회)\n[WinDuel] 자신의 [ChargeNoirAlly] 횟수 2 증가\n[WinDuel] [VibrationExplosion], 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-06.json :: dataList[id=1061705].levelList[level=1].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [SupportProtect], [WhenUse], [ChargeNoirAlly], [TimeToListenHonglu], [ReadyToListenHonglu], [WinDuel], [VibrationExplosion], [Vibration]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [TimeToListenHonglu] = 경청의 시간 / Time to Listen; [ReadyToListenHonglu] = 낭독 준비 / Ready to Narrate; [WinDuel] = [합 승리시] / [Clash Win]; [VibrationExplosion] = 진동 폭발 / Tremor Burst …
   EN: [CanDuelGuard]\n[SupportProtect] exclusive Skill\n[WhenUse] Consume 6 [ChargeNoirAlly] Count to gain 1 [SupportProtect] next turn (once per turn)\n[WhenUse] If this unit does not have [TimeToListenHonglu], gain 1 [ReadyToListenHonglu] (once per turn)\n[WinDuel] Gain +2 [ChargeNoirAlly] Count\n[WinDuel] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
523. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-06.json :: dataList[id=1061705].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1061705].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
524. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n[SupportProtect] 전용 스킬\n<style="highlight">자신의 [ChargeNoirAlly] 위력 2당 최종 위력 +1 (최대 3)</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 6 소모하여 다음 턴에 [SupportProtect] 1 얻음 (턴당 1회)\n[WhenUse] 자신에게 [TimeToListenHonglu]이 없으면, [ReadyToListenHonglu] 1 얻음 (턴당 1회)\n[WinDuel] 자신의 [ChargeNoirAlly] 횟수 <style="highlight">4</style> 증가\n[WinDuel] [VibrationExplosion], 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-06.json :: dataList[id=1061705].levelList[level=4].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [SupportProtect], [ChargeNoirAlly], [WhenUse], [TimeToListenHonglu], [ReadyToListenHonglu], [WinDuel], [VibrationExplosion], [Vibration]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [SupportProtect] = 원호 방어 / Assist Defense; [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [TimeToListenHonglu] = 경청의 시간 / Time to Listen; [ReadyToListenHonglu] = 낭독 준비 / Ready to Narrate; [WinDuel] = [합 승리시] / [Clash Win]; [VibrationExplosion] = 진동 폭발 / Tremor Burst …
   EN: [CanDuelGuard]\n[SupportProtect] exclusive Skill\n<style="highlight">Final Power +1 for every 2 [ChargeNoirAlly] Potency on self (max 3)</style>\n[WhenUse] Consume 6 [ChargeNoirAlly] Count to gain 1 [SupportProtect] next turn (once per turn)\n[WhenUse] If this unit does not have [TimeToListenHonglu], gain 1 [ReadyToListenHonglu] (once per turn)\n[WinDuel] Gain +<style="highlight">4</style> [ChargeNoirAlly] Count\n[WinDuel] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL:
525. [Pasywka bojowa (od ulepszenia 1) — nazwa] 경청하셔야죠?
   źródło: Passives.json :: dataList[id=1061702].name
   limit: do 40 znaków
   EN: You Should Listen, You Know?
   PL: Trzeba słuchać, prawda?
526. [Pasywka bojowa (od ulepszenia 1) — opis] 전투 중 누적으로 자신의 [ChargeNoirAlly] 횟수 10을 소모할 때마다 [ChargeNoirAlly] 위력을 1 얻음\n\n[ReadyToListenHonglu]는 턴당 1만 얻을 수 있음\n- [TimeToListenHonglu]이 있으면, [ReadyToListenHonglu]는 얻을 수 없음\n\n자신의 [ReadyToListenHonglu]가 2이면, 턴 종료시 전부 소모하여 다음 턴에 아래 효과 적용\n- [TimeToListenHonglu] 2 얻음\n- 모든 전장에 있는 적에게 [WarinessHonglu] 2 부여 (턴당 1회, 집중 전투면, 부위로 판정)
   źródło: Passives.json :: dataList[id=1061702].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoirAlly], [ReadyToListenHonglu], [TimeToListenHonglu], [WarinessHonglu]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [ReadyToListenHonglu] = 낭독 준비 / Ready to Narrate; [TimeToListenHonglu] = 경청의 시간 / Time to Listen; [WarinessHonglu] = 경청 형벌 / Auditive Punishment
   EN: Gain 1 [ChargeNoirAlly] Potency every time this unit consumes 10 cumulative [ChargeNoirAlly] Count in this Encounter\n\nCan gain up to 1 [ReadyToListenHonglu] per turn\n- If this unit has [TimeToListenHonglu], this unit cannot gain [ReadyToListenHonglu]\n\nTurn End: At 2 [ReadyToListenHonglu], consume all Stacks and apply the following effects next turn:\n- Gain 2 [TimeToListenHonglu]\n- Inflict 2 [WarinessHonglu] on all enemies on the field (once per turn; in Focused Encounters, all Parts)
   PL:
527. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Envy) — nazwa] 르누아르 우스티드 원단
   źródło: Passives.json :: dataList[id=1061701].name
   limit: do 40 znaków
   EN: Le Noir: Worsted
   PL: Le Noir: wełna czesankowa
528. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Envy) — opis] 자신의 [ChargeNoirAlly] 위력만큼 수비 스킬 합 위력 +1 (최대 5)\n\n[NoirBindArmorAlly]가 8 이상이면, ‘경고방송’으로 [ChargeNoirAlly] 횟수를 소모한 후 해당 스킬 종료 시 소모한 [ChargeNoirAlly] 횟수만큼 자신의 [ChargeNoirAlly] 횟수 증가 (턴당 1회)
   źródło: Passives.json :: dataList[id=1061701].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoirAlly], [NoirBindArmorAlly]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [NoirBindArmorAlly] = 르누아르 우스티드 원단 코트 / Le Noir: Worsted Overcoat
   EN: Defense Skill Clash Power +1 for every [ChargeNoirAlly] Potency on self (max 5)\n\nAt 8+ [NoirBindArmorAlly], after this unit consumes [ChargeNoirAlly] Count using the "Warning Announcement" Skill, gain +([ChargeNoirAlly] Count consumed by said Skill) [ChargeNoirAlly] Count at Skill End (once per turn)
   PL:
529. [Pasywka bojowa (od ulepszenia 4) — nazwa] 경청하셔야죠?
   źródło: Passives.json :: dataList[id=1061712].name
   (powtórzenie elementu 525 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
530. [Pasywka bojowa (od ulepszenia 4) — opis] 전투 중 누적으로 자신의 [ChargeNoirAlly] 횟수 10을 소모할 때마다 [ChargeNoirAlly] 위력을 1 얻음\n\n[ReadyToListenHonglu]는 턴당 1만 얻을 수 있음\n- [TimeToListenHonglu]이 있으면, [ReadyToListenHonglu]는 얻을 수 없음\n\n자신의 [ReadyToListenHonglu]가 2이면, 턴 종료시 전부 소모하여 다음 턴에 아래 효과 적용\n- [TimeToListenHonglu] 2 얻음\n- 모든 전장에 있는 적에게 [WarinessHonglu] 2 부여 (턴당 1회, 집중 전투면, 부위로 판정)\n<style="highlight">- ‘안내방송’의 사용전 효과의 사용 횟수 초기화</style>
   źródło: Passives.json :: dataList[id=1061712].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeNoirAlly], [ReadyToListenHonglu], [TimeToListenHonglu], [WarinessHonglu]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [ReadyToListenHonglu] = 낭독 준비 / Ready to Narrate; [TimeToListenHonglu] = 경청의 시간 / Time to Listen; [WarinessHonglu] = 경청 형벌 / Auditive Punishment
   EN: Gain 1 [ChargeNoirAlly] Potency every time this unit consumes 10 cumulative [ChargeNoirAlly] Count in this Encounter\n\nCan gain up to 1 [ReadyToListenHonglu] per turn\n- If this unit has [TimeToListenHonglu], this unit cannot gain [ReadyToListenHonglu]\n\nTurn End: At 2 [ReadyToListenHonglu], consume all Stacks and apply the following effects next turn:\n- Gain 2 [TimeToListenHonglu]\n- Inflict 2 [WarinessHonglu] on all enemies on the field (once per turn; in Focused Encounters, all Parts)\n<style="highlight">- Reset the activation limit on the "Before Use" effect on the "Customer Announcement" Skill</style>
   PL:
531. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Sloth) — nazwa] 담요 덮어주기
   źródło: Passives.json :: dataList[id=1061721].name
   limit: do 40 znaków
   EN: Tuck Them Under a Blanket
   PL: Otulanie kocem
532. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Sloth) — opis] 이번 턴 중 [SupportProtect] 전용 스킬을 가장 먼저 사용한 인격이 해당 스킬 사용 시 [Protection] 1 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1061721].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [SupportProtect], [Protection]
   znaczenie tagów: [SupportProtect] = 원호 방어 / Assist Defense; [Protection] = 보호 / Protection
   EN: The first Identity to use an [SupportProtect] exclusive Skill in a turn gains 1 [Protection] on said Skill Use (once per turn)
   PL:
533. [Kwestia głosowa [get_10617_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=get_10617_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
534. [Kwestia głosowa [get_10617_1] (Identity Acquisition)] 욕망하라, 욕망하… 흠… 아끼던 목소리였는데 너무 늘어져버렸네요. 뭐, 이제는 이 목소리가 다시 방송될 일은 없겠지만.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=get_10617_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <i>Desire. And to the meaassuuuurrrreeee...</i>\nHm... A shame the tape's stretched so thin. That's too bad, it was one of my favorites. Well, not that I'll ever need to broadcast this derelict Voice again.
   PL:
535. [Kwestia głosowa [lobby_morning_10617_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=lobby_morning_10617_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
536. [Kwestia głosowa [lobby_morning_10617_1] (Morning Greeting)] 이 테이프는 유독 윤기나고 통통해보이지 않나요? 이러다 목소리 내는 법을 잊어버리지는 않을까 걱정될 정도랍니다. 개장을 알리고 유행을 안내하는 목소리는 늦는 일이 없거든요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=lobby_morning_10617_1].dlg
   limit: do 380 znaków
   EN: Doesn't this tape look especially shiny and plump? That's because it hasn't had much work to do—the Voice that announces the opening time and keeps the customers up to date on the latest fashions is always so punctual, you see. At this rate, I'm almost worried it'll forget how to let its voice out.
   PL:
537. [Kwestia głosowa [lobby_noon_10617_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=lobby_noon_10617_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
538. [Kwestia głosowa [lobby_noon_10617_1] (Afternoon Greeting)] 테이프는 길지도, 짧지도 않은 적당한 시간 동안 햇살을 쬐게 한 뒤 그늘에 보관해야 해요. 적당한 햇살은 테이프의 목소리를 아주 생동감 있게 만들어주거든요. 아, 그렇다고 너무 오래 쬐면 내야 할 목소리가 아닌 내고 싶은 목소리를 내버리니 조심해야 한답니다.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=lobby_noon_10617_1].dlg
   limit: do 570 znaków
   EN: First, we let the tapes bask under the sunshine for just the right amount of time—not too long, not too brief—then tuck them away safely in the shade. A little sunlight exposure really spruces up the recorded Voice's vividness. Ah, in case you're curious what happens when a tape gets overexposed... It starts speaking the Voice it wants to, instead of the Voice it's supposed to. I've always got to keep a close eye on them during this process!
   PL:
539. [Kwestia głosowa [lobby_night_10617_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=lobby_night_10617_1].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
540. [Kwestia głosowa [lobby_night_10617_1] (Evening Greeting)] 잠깐, 잠시 정숙해 주세요. …흠, 시즌 마지막에 늘 내려주시던 말씀과 토씨 하나 다르지 않네요… 문장뿐만 아니라 호흡과 사이마저도. 과연 어디까지가 그분의 안배일지.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=lobby_night_10617_1].dlg
   limit: do 450 znaków
   EN: Shh. Would you mind? ... Huh, that message is the same as the one He always bestows on us at the end of each season. Not so much as a syllable out of place—the cadence, the inflections, the pauses and brief inhales between each word are completely identical. He sure does work in mysterious ways, but I wonder just how much of this is by His design.
   PL:
541. [Kwestia głosowa [smalltalk_10617_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=smalltalk_10617_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
542. [Kwestia głosowa [smalltalk_10617_1] (Chatter #1)] 아무도 제 방송을 듣지 않는다는 생각이 밀려올 때면 햇살과 이야기를 나누곤 해요. 햇살은 이 백화점의 그 누구보다도 제 말에 귀 기울여주거든요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=smalltalk_10617_1].dlg
   limit: do 270 znaków
   EN: I like to have a little chat with the sunshine whenever I begin to wonder if anyone's listening to my broadcasts at all. No one else in this department store listens to me quite as closely as she does, you see.
   PL:
543. [Kwestia głosowa [smalltalk_10617_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=smalltalk_10617_2].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
544. [Kwestia głosowa [smalltalk_10617_2] (Chatter #2)] '채울 수 있음에도 채우지 아니하고, 누릴 수 있음에도…' 다음에 와야할 문장은… 뭘까요? …방송에 조금만 귀기울였다면 맞출 수 있을텐데… 설마 듣지 않으신 건 아니겠죠?
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=smalltalk_10617_2].dlg
   limit: do 310 znaków
   EN: "Though thou canst sate thyself, thou shalt not. Though thou canst indulge, thou shalt..." Do you know what comes next? ... If you've been paying attention to the broadcasts, you should be able to guess it... You've been listening, <i>right?</i>
   PL:
545. [Kwestia głosowa [smalltalk_10617_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=smalltalk_10617_3].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Kwestia głosowa [smalltalk_10617_3] (Chatter #3)] 옛 붉은 신의 목소리가 울려퍼지던 시절에는 미아보호소의 아이들을 위한 동요나 명품관에 어울리는 가곡을 틀어주기도 했답니다. 지금은 왜 안 틀어주냐고요? 그야 이제는 그 음악을 아무도 찾지 않으니까요. 그 시절 듣기 좋은 음악들은 모두 저기 구석에 죽어있답니다.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=smalltalk_10617_3].dlg
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Back when the previous Crimson God's Voice still echoed through the halls, I'd play nursery rhymes for the children in the Lost Child Center, or classical pieces that suit the Luxury Hall's highbrow atmosphere.\nWhy don't I play them anymore? Well, because no one wants to hear that kind of music anymore. All the lovely tunes are dead and piled up over there now.
   PL:
547. [Kwestia głosowa [smalltalk_10617_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=smalltalk_10617_4].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [Kwestia głosowa [smalltalk_10617_4] (Post-Uptie Chat 1)] 이제 늘어진 목소리는 그 누구에게도 닿지 않는군요. 역시 새로 탄생한 그 거짓 신의 목소리가 필요하겠어요.\n음… 소속과 유행에 구애받지 않는 그자라면… 거짓 신의 목소리를 녹음하는 게 가능할지도 모르겠네요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=smalltalk_10617_4].dlg
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It seems that nobody cares about the worn-out Voice anymore. I'm going to need the newborn false god's Voice, as expected.\nHmm... There's that one who isn't bound by affiliation or trends... Perhaps he could get me a recording of the false god's Voice.
   PL:
549. [Kwestia głosowa [smalltalk_10617_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=smalltalk_10617_5].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
550. [Kwestia głosowa [smalltalk_10617_5] (Post-Uptie Chat 2)] 붉은 분들을 홀리는 방법은 두 가지가 있답니다. 하나는 목소리를 들려주다 마는 것이고, 또 하나는… 후후.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=smalltalk_10617_5].dlg
   limit: do 210 znaków
   EN: There are two ways to put the crimson ones under a spell. One's to let them hear the Voice, stopping just short of the full sentence. The other is... fuhu...
   PL:
551. [Kwestia głosowa [neglect_10617_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=neglect_10617_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
552. [Kwestia głosowa [neglect_10617_1] (Idle)] 음, 조정 중이니 잠시 기다려주시겠어요?
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=neglect_10617_1].dlg
   limit: do 120 znaków
   EN: Ah, I'm still fiddling with the modulation—would you mind waiting a bit?
   PL:
553. [Kwestia głosowa [gacksung_10617_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=gacksung_10617_1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
554. [Kwestia głosowa [gacksung_10617_1] (Uptying)] 거짓된 목소리에 미혹되셨으니, 담요로 덮어 더러워진 귀를 씻겨드릴 수 밖에.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=gacksung_10617_1].dlg
   limit: do 180 znaków
   EN: That false Voice has led you astray—I'm afraid I'll have to tuck you under a blanket and give those profaned ears a good cleansing wash.
   PL:
555. [Kwestia głosowa [formation_10617_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=formation_10617_1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
556. [Kwestia głosowa [formation_10617_1] (Deployment)] 배회하는 목소리를 따라가다보면, 길을 잃기 마련이죠.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=formation_10617_1].dlg
   limit: do 120 znaków
   EN: Follow a wandering voice for long enough, and you're bound to lose your way.
   PL:
557. [Kwestia głosowa [battleentry_10617_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battleentry_10617_1].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
558. [Kwestia głosowa [battleentry_10617_1] (Stage Entry)] 욕망하라. 그리하면… 그대가 되리니.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battleentry_10617_1].dlg
   limit: do 120 znaków
   EN: Desire. Then... the more shall your self become.
   PL:
559. [Kwestia głosowa [battle_select_10617_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_select_10617_1].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
560. [Kwestia głosowa [battle_select_10617_1] (Viewed in Battle)] 쉿, 붉은 분들 앞에서는 너무 목소리를 높이지 마세요. 경계하거든요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_select_10617_1].dlg
   limit: do 120 znaków
   EN: Shh. Keep your voice down, please. You'll alarm the red ones otherwise.
   PL:
561. [Kwestia głosowa [battle_endcommand_10617_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_endcommand_10617_1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
562. [Kwestia głosowa [battle_endcommand_10617_1] (Commencing Attack)] 들을 준비는 되셨나요?
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_endcommand_10617_1].dlg
   limit: do 120 znaków
   EN: Are you ready to lend your ears?
   PL:
563. [Kwestia głosowa [battle_enemy_break_10617_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_enemy_break_10617_1].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [Kwestia głosowa [battle_enemy_break_10617_1] (Enemy Stagger)] 경청하셔야죠?
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_enemy_break_10617_1].dlg
   limit: do 120 znaków
   EN: You should listen, you know?
   PL:
565. [Kwestia głosowa [battle_break_10617_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_break_10617_1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Kwestia głosowa [battle_break_10617_1] (Staggered)] …이명이…
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_break_10617_1].dlg
   limit: do 120 znaków
   EN: ... The tinny ringing...
   PL:
567. [Kwestia głosowa [battle_kill_10617_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_kill_10617_1].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
568. [Kwestia głosowa [battle_kill_10617_1] (Enemy Killed)] 정숙하시길.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_kill_10617_1].dlg
   limit: do 120 znaków
   EN: A little quiet, please.
   PL:
569. [Kwestia głosowa [battle_dead_10617_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_dead_10617_1].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
570. [Kwestia głosowa [battle_dead_10617_1] (Death)] 낭독은… 여기까지…
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_dead_10617_1].dlg
   limit: do 120 znaków
   EN: The narration... ends here...
   PL:
571. [Kwestia głosowa [choice_success_p_10617_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=choice_success_p_10617_2].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
572. [Kwestia głosowa [choice_success_p_10617_2] (Check Passed)] 후후, 잘 듣는다면 어려울 게 없답니다~
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=choice_success_p_10617_2].dlg
   limit: do 120 znaków
   EN: Fuhu, it's easy-peasy as long as you cared to listen~
   PL:
573. [Kwestia głosowa [choice_fail_n_10617_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=choice_fail_n_10617_1].desc
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
574. [Kwestia głosowa [choice_fail_n_10617_1] (Check Failed)] 이런, 잡음이 좀 섞였네요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=choice_fail_n_10617_1].dlg
   limit: do 120 znaków
   EN: Oh dear... some background noise crept in.
   PL:
575. [Kwestia głosowa [battle_clear_10617_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_clear_10617_1].desc
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
576. [Kwestia głosowa [battle_clear_10617_1] (Victory Cry)] 테이프가 늘어져버린 탓에 조금 결과가 아쉽지만, 이 정도면 브랜드 매니저 씨도 만족하시겠죠. 이참에 담요에 기름칠하고, 새 테이프도 녹음해봐야겠어요.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_clear_10617_1].dlg
   limit: do 270 znaków
   EN: Shame, it's not as good as it could've been—the tape's all worn out. But it should be good enough for the Brand Manager. I should take this opportunity to grease up my blanket and make some new recordings.
   PL:
577. [Kwestia głosowa [battle_clear_ex_10617_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_clear_ex_10617_1].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
578. [Kwestia głosowa [battle_clear_ex_10617_1] (Extra Conditions Fulfilled)] 검은 신께서 가라사대, 사특한 것이 무너지고 황금송진은 온전하리니 이로써 시지프는 영원히 보존되리라.
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_clear_ex_10617_1].dlg
   limit: do 160 znaków
   EN: Thus spake the Obsidian God: The profane shall fall, the Golden Resin untouched; Sisyphe shall be eternally preserved.
   PL:
579. [Kwestia głosowa [battle_defeat_10617_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_defeat_10617_1].desc
   (powtórzenie elementu 132 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
580. [Kwestia głosowa [battle_defeat_10617_1] (Defeat Wail)] 담요에 싸인 목소리로 흉내냈을 뿐이니 진짜 목소리를 대신할 순 없었을테죠…
   źródło: PersonalityVoiceDlg/Voice_Honglu_Contem_10617.json :: dataList[id=battle_defeat_10617_1].dlg
   limit: do 120 znaków
   EN: A blanketed imitation of a Voice could never have replaced the real thing...
   PL:

## [?] Early Elephants Sinnerling — Hong Lu — 코끼리반 수감생
- ID Tożsamości: `400030` (plik: `Personalities-x1p1c1.json`)

581. [Karta Tożsamości — tytuł] 코끼리반 수감생
   źródło: Personalities-x1p1c1.json :: dataList[id=400030].title
   limit: do 40 znaków
   EN: Early Elephants Sinnerling
   PL: Grzeszniczek z grupy Słoników
582. [Karta Tożsamości — nazwa] 홍루
   źródło: Personalities-x1p1c1.json :: dataList[id=400030].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Karta Tożsamości — nazwa z tytułem] 홍루
   źródło: Personalities-x1p1c1.json :: dataList[id=400030].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
584. [Karta Tożsamości — opis] 홍루의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400030].desc
   limit: do 120 znaków
   EN: Hong Lu's ??? Identity
   PL:

## Kwestie testów Anomalii — Hong Lu: AbDlg_HongLu
- plik gry: `AbDlg_HongLu.json`

585. [Test Anomalii — 홍루 (Hong Lu) — kwestia] 시중들이 떡 먹여주는 것 만큼 쉽네요.
   źródło: AbDlg_HongLu.json :: dataList[id=1].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: This is as easy as eating the rice cakes my servants brought to my mouth.
   PL: Proste jak zjedzenie ryżowego ciastka, które służba podaje mi do ust.
586. [Test Anomalii — 홍루 (Hong Lu) — kwestia] 제가 하면 좋겠네요!
   źródło: AbDlg_HongLu.json :: dataList[id=2].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: I think I shall handle this one!
   PL: Chętnie się tym zajmę!
587. [Test Anomalii — 홍루 (Hong Lu) — kwestia] 음, 뭐. 하죠. 좋아요.
   źródło: AbDlg_HongLu.json :: dataList[id=3].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: Hmm, well. Alright. I’ll do it.
   PL: Hm, no cóż. Zrobię to. Dobrze.
588. [Test Anomalii — 홍루 (Hong Lu) — kwestia] 저 보다는... 다른 사람이 할 만한 일인걸요?
   źródło: AbDlg_HongLu.json :: dataList[id=4].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: I think… this is someone else’s job, wouldn’t you agree?
   PL: To chyba… raczej zadanie dla kogoś innego, prawda?
589. [Test Anomalii — 홍루 (Hong Lu) — kwestia] 아, 저는 갑자기 급한 일이 생각나서...
   źródło: AbDlg_HongLu.json :: dataList[id=5].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: Ah, I’ve just remembered that I had urgent business to take care of…
   PL: Ach, właśnie przypomniałem sobie o pilnej sprawie…
590. [Test Anomalii — 홍루 (Hong Lu) — kwestia] 아하하, 너무 칭찬하진 말아주세요.
   źródło: AbDlg_HongLu.json :: dataList[id=6].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: Ahaha, there’s no need to shower me with praise.
   PL: Ha, ha, proszę mnie tak nie chwalić.
591. [Test Anomalii — 홍루 (Hong Lu) — kwestia] 아~ 너무 자책하진 마세요. 그럴 수 있는거죠.
   źródło: AbDlg_HongLu.json :: dataList[id=7].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 120 znaków
   EN: Oh dear~ Don’t blame yourself too much. It just wasn’t your day.
   PL: Ach~ Proszę się nie obwiniać. Zdarza się.
