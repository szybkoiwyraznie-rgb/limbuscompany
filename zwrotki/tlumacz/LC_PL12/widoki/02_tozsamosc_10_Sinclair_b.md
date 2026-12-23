# Grzesznik #10: Sinclair — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Sinclair** (싱클레어) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] Heishou Pack - You Branch — Sinclair — 흑수 - 유
- ID Tożsamości: `11014` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 6 · HP bazowe: 75 · szybkość: 3–5 / 3–6 / 4–6 / 4–6
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Rupture, Burn

1. [Karta Tożsamości — tytuł] 흑수 - 유
   źródło: Personalities.json :: dataList[id=11014].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heishou Pack -\nYou Branch
   PL: Wataha Heishou -\nGałąź You
2. [Karta Tożsamości — nazwa] 싱클레어
   źródło: Personalities.json :: dataList[id=11014].name
   limit: do 40 znaków
   EN: Sinclair
   PL: Sinclair
3. [Karta Tożsamości — nazwa z tytułem] 싱클레어
   źródło: Personalities.json :: dataList[id=11014].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 싱클레어의 열네번째 인격
   źródło: Personalities.json :: dataList[id=11014].desc
   limit: do 120 znaków
   EN: Sinclair’s 14th Identity
   PL: Czternasta Tożsamość Sinclaira
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 타오르는 피 냄새에…
   źródło: Skills_personality-10.json :: dataList[id=1101401].levelList[level=1].name ; dataList[id=1101401].levelList[level=2].name ; dataList[id=1101401].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 2 · monety: 3 (+3)
   limit: do 60 znaków
   EN: Oh, Let the Smell of Burning Blood...
   PL: Och, niech zapach płonącej krwi…
6. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
7. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101401].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1)
8. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Combustion]과 [Burst]의 합이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-10.json :: dataList[id=1101401].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WhenUse], [Combustion], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture
   EN: <style="highlight">[WhenUse] If target has 6+ ([Combustion] + [Burst]), Coin Power +1</style>
   PL: <style="highlight">[WhenUse] Jeśli suma efektów [Combustion] i [Burst] celu wynosi co najmniej 6: moc monety +1</style>
9. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101401].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1101401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 1<style="highlight"></style>
10. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101401].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1101401].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1)<style="highlight"></style>
11. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 대상의 [Combustion]과 [Burst]의 합이 6 이상이면, 코인 위력 +1<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101401].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WhenUse], [Combustion], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 6+ ([Combustion] + [Burst]), Coin Power +1<style="highlight"></style>
   PL: [WhenUse] Jeśli suma efektów [Combustion] i [Burst] celu wynosi co najmniej 6: moc monety +1<style="highlight"></style>
12. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttackHead] [Combustion] 1 부여</style>
   źródło: Skills_personality-10.json :: dataList[id=1101401].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [Combustion]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Combustion] = 화상 / Burn
   EN: <style="highlight">[OnSucceedAttackHead] Inflict 1 [Combustion]</style>
   PL: <style="highlight">[OnSucceedAttackHead] Nakłada: [Combustion] 1</style>
13. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttackHead] [Burst] 횟수 1 증가</style>
   źródło: Skills_personality-10.json :: dataList[id=1101401].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [Burst]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [Burst] = 파열 / Rupture
   EN: <style="highlight">[OnSucceedAttackHead] Inflict +1 [Burst] Count</style>
   PL: <style="highlight">[OnSucceedAttackHead] Nakłada: [Burst] (licznik +1)</style>
14. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 취해서 날뛰어 보도록 하죠.
   źródło: Skills_personality-10.json :: dataList[id=1101402].levelList[level=1].name ; dataList[id=1101402].levelList[level=2].name ; dataList[id=1101402].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: ... Fuel My Rampage.
   PL: …rozpali mój szał.
15. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
16. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1
17. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttackHead] 자신에게 [ChickenStance]이 있거나, 자신의 현재 체력이 최대 체력의 50% 미만이면 이 코인 재사용 (스킬 당 1회)<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101402].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1101402].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1101402].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead], [ChickenStance]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]
   EN: [OnSucceedAttackHead] If this unit has [ChickenStance], or if this unit has less than 50% HP, Reuse this Coin (once per Skill)<style="highlight"></style>
   PL: [OnSucceedAttackHead] Jeśli ma efekt [ChickenStance] lub aktualne HP jest poniżej 50% maks. HP: ponowne użycie tej monety (1 raz na umiejętność)<style="highlight"></style>
18. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Combustion]과 [Burst]의 합이 6 이상이면 코인 위력 +1</style>
   źródło: Skills_personality-10.json :: dataList[id=1101402].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WhenUse], [Combustion], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture
   EN: <style="highlight">[WhenUse] If target has 6+ ([Combustion] + [Burst]), Coin Power +1</style>
   PL: <style="highlight">[WhenUse] Jeśli suma efektów [Combustion] i [Burst] celu wynosi co najmniej 6: moc monety +1</style>
19. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101402].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1101402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
20. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101402].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1101402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1<style="highlight"></style>
21. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 대상의 [Combustion]과 [Burst]의 합이 6 이상이면 코인 위력 +1<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101402].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WhenUse], [Combustion], [Burst]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture
   EN: [WhenUse] If target has 6+ ([Combustion] + [Burst]), Coin Power +1<style="highlight"></style>
   PL: [WhenUse] Jeśli suma efektów [Combustion] i [Burst] celu wynosi co najmniej 6: moc monety +1<style="highlight"></style>
22. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttackHead] [Burst] 횟수 1 증가</style>
   źródło: Skills_personality-10.json :: dataList[id=1101402].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttackHead] [Burst] 횟수 1 증가</style>
   źródło: Skills_personality-10.json :: dataList[id=1101402].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttackHead] 이 코인 최종 피해량의 10%만큼 추가 분노 피해</style>
   źródło: Skills_personality-10.json :: dataList[id=1101402].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: <style="highlight">[OnSucceedAttackHead] Deal (10% of this Coin's final damage) bonus Wrath damage</style>
   PL: <style="highlight">[OnSucceedAttackHead] Dodatkowe obrażenia od Gniewu: 10% końcowych obrażeń tej monety</style>
25. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 혈염난무[血炎亂舞]
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=3].name ; dataList[id=1101403].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Bloodflame Massacre [血炎亂舞]
   PL: Rzeź krwawego płomienia
26. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WideAreaRampage]\n[StartBattle] 자신에게 [ChickenStance]이 있거나, 자신의 현재 체력이 최대 체력의 50% 미만이면 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] [ChickenStance] 1 얻음\n[WhenUse] 대상의 [Combustion]과 [Burst]의 합이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 대상과 자신에게 [Combustion] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=3].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [StartBattle], [ChickenStance], [SuperCoin], [WhenUse], [Combustion], [Burst], [DefeatDuel]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [StartBattle] = [전투 시작시] / [Combat Start]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WideAreaRampage]\n[StartBattle] If this unit has [ChickenStance], or if this unit has less than 50% HP, convert all Coins to [SuperCoin]\n[WhenUse] Gain 1 [ChickenStance]\n[WhenUse] If target has 6+ ([Combustion] + [Burst]), Coin Power +1\n[DefeatDuel] Apply 2 [Combustion] to target and self
   PL: [WideAreaRampage]\n[StartBattle] Jeśli ma efekt [ChickenStance] lub aktualne HP jest poniżej 50% maks. HP, wszystkie monety zmieniają się: [SuperCoin]\n[WhenUse] Zyskuje: [ChickenStance] 1\n[WhenUse] Jeśli suma efektów [Combustion] i [Burst] celu wynosi co najmniej 6: moc monety +1\n[DefeatDuel] Nakłada na cel i na siebie: [Combustion] 2
27. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
28. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)
29. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=3].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
32. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
33. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [WideAreaRampage]\n<style="highlight">대상과 자신의 잃은 체력 합 2% 당 피해량 +1% (최대 50%)</style>\n[StartBattle] 자신에게 [ChickenStance]이 있거나, 자신의 현재 체력이 최대 체력의 50% 미만이면 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] [ChickenStance] 1 얻음\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Burst]의 합 6 당 코인 위력 +1 (최대 2)</style>\n<style="highlight">[WhenUse] 자신의 잃은 체력 20% 당 합 위력 +1 (최대 2)</style>\n[DefeatDuel] 대상과 자신에게 [Combustion] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=4].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WideAreaRampage], [StartBattle], [ChickenStance], [SuperCoin], [WhenUse], [Combustion], [Burst], [DefeatDuel]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [StartBattle] = [전투 시작시] / [Combat Start]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WideAreaRampage]\n<style="highlight">Deal +1% damage for every 2% (missing HP percentage on target + missing HP percentage on self) (max 50%)</style>\n[StartBattle] If this unit has [ChickenStance], or if this unit has less than 50% HP, convert all Coins to [SuperCoin]\n[WhenUse] Gain 1 [ChickenStance]\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Burst]) on target (max 2)</style>\n<style="highlight">[WhenUse] Clash Power +1 for every 20% missing HP on self (max 2)</style>\n[DefeatDuel] Apply 2 [Combustion] to target and self
   PL: [WideAreaRampage]\n<style="highlight">Obrażenia +1% za każde 2% sumy utraconego HP celu i własnego (maks. 50%)</style>\n[StartBattle] Jeśli ma efekt [ChickenStance] lub aktualne HP jest poniżej 50% maks. HP, wszystkie monety zmieniają się: [SuperCoin]\n[WhenUse] Zyskuje: [ChickenStance] 1\n<style="highlight">[WhenUse] Za każde 6 pkt sumy efektów [Combustion] i [Burst] celu: moc monety +1 (maks. 2)</style>\n<style="highlight">[WhenUse] Za każde 20% utraconego HP: siła starcia +1 (maks. 2)</style>\n[DefeatDuel] Nakłada na cel i na siebie: [Combustion] 2
34. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)<style="highlight"></style>
36. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] <style="highlight">[OnSucceedAttackHead] 이 코인 최종 피해량의 10%만큼 추가 탐식 피해</style>
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: <style="highlight">[OnSucceedAttackHead] Deal (10% of this Coin's final damage) bonus Gluttony damage</style>
   PL: <style="highlight">[OnSucceedAttackHead] Dodatkowe obrażenia od Obżarstwa: 10% końcowych obrażeń tej monety</style>
39. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2<style="highlight"></style>
40. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 2<style="highlight"></style>
41. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 3 — opis] <style="highlight">[OnSucceedAttackHead] 이 코인 최종 피해량의 20%만큼 모든 대상에게 추가 탐식 피해</style>
   źródło: Skills_personality-10.json :: dataList[id=1101403].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttackHead]
   znaczenie tagów: [OnSucceedAttackHead] = [앞면 적중시] / [Heads Hit]
   EN: <style="highlight">[OnSucceedAttackHead] Deal (20% of this Coin's final damage) bonus Gluttony damage against all targets</style>
   PL: <style="highlight">[OnSucceedAttackHead] Zadaje wszystkim celom dodatkowe obrażenia od Obżarstwa równe 20% końcowych obrażeń tej monety</style>
42. [Obrona (ulepszenia 1,4) — nazwa] 계궁즉살[鷄窮則殺]
   źródło: Skills_personality-10.json :: dataList[id=1101404].levelList[level=1].name ; dataList[id=1101404].levelList[level=4].name
   kontekst: grzech: Glut. · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Rooster's Deathstrike [鷄窮則殺]
   PL: Śmiertelny cios osaczonego koguta
43. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 다음 턴에 [ChickenStance] 3 얻음\n[WhenUse] 자신에게 [ChickenStance]이 있다면, 코인 위력 +1\n[DefeatDuel] 대상과 자신에게 [Combustion] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101404].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [ChickenStance], [DefeatDuel], [Combustion]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Combustion] = 화상 / Burn
   EN: [DuelCounter]\n[WhenUse] Gain 3 [ChickenStance] next turn\n[WhenUse] If this unit has [ChickenStance], Coin Power +1\n[DefeatDuel] Apply 2 [Combustion] to target and self
   PL: [DuelCounter]\n[WhenUse] Zyskuje na następną turę: [ChickenStance] 3\n[WhenUse] Jeśli ma efekt [ChickenStance]: moc monety +1\n[DefeatDuel] Nakłada na cel i na siebie: [Combustion] 2
44. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Obrona (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101404].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[WhenUse] 다음 턴에 [ChickenStance] 3 얻음\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Burst]의 합이 10 이상이면, 기본 위력 +1</style>\n[WhenUse] 자신에게 [ChickenStance]이 있다면, 코인 위력 +1\n<style="highlight">[WhenUse] 자신이 이번 전투에서 잃은 체력 누적 3% 당, 이 스킬 피해량 +1% (최대 30%)</style>\n[DefeatDuel] 대상과 자신에게 [Combustion] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101404].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [WhenUse], [ChickenStance], [Combustion], [Burst], [DefeatDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]; [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [DuelCounter]\n[WhenUse] Gain 3 [ChickenStance] next turn\n<style="highlight">[WhenUse] If target has 10+ ([Combustion] + [Burst]), Base Power +1</style>\n[WhenUse] If this unit has [ChickenStance], Coin Power +1\n<style="highlight">[WhenUse] This Skill deals +1% damage for every 3% HP this unit cumulatively lost in this Encounter (max 30%)</style>\n[DefeatDuel] Apply 2 [Combustion] to target and self
   PL: [DuelCounter]\n[WhenUse] Zyskuje na następną turę: [ChickenStance] 3\n<style="highlight">[WhenUse] Jeśli suma efektów [Combustion] i [Burst] celu wynosi co najmniej 10: moc bazowa +1</style>\n[WhenUse] Jeśli ma efekt [ChickenStance]: moc monety +1\n<style="highlight">[WhenUse] Za każde 3% HP utraconego łącznie w tej walce: obrażenia tej umiejętności +1% (maks. 30%)</style>\n[DefeatDuel] Nakłada na cel i na siebie: [Combustion] 2
47. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101404].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101404].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Pasywka bojowa (od ulepszenia 1) — nazwa] 투계
   źródło: Passives.json :: dataList[id=1101402].name
   limit: do 40 znaków
   EN: Gamefowl
   PL: Kogut bojowy
50. [Pasywka bojowa (od ulepszenia 1) — opis] 홍원 군주 홍루와 [HeishouCombo] 발동 시, 홍원 군주 홍루가 [HeishouComboCountHonglu]으로 아래 효과 얻음\n- 스킬로 [Burst] 위력 또는 횟수 부여 시, [Combustion] 1 부여 (턴 당 3회)\n\n[Combustion] 피해로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음.\n\n대기 해제 또는 복귀로 등장한 턴에 [ChickenStance] 3 얻음
   źródło: Passives.json :: dataList[id=1101402].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [HeishouCombo], [HeishouComboCountHonglu], [Burst], [Combustion], [ChickenStance]
   znaczenie tagów: [HeishouCombo] = 존명 / Exalted Command; [HeishouComboCountHonglu] = 흑수환염[黑獣丸染] / Heishou Bolus Contamination [黑獣丸染]; [Burst] = 파열 / Rupture; [Combustion] = 화상 / Burn; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]
   EN: When activating [HeishouCombo], The Lord of Hongyuan Hong Lu gains the following effect as the [HeishouComboCountHonglu] effect:\n- When using a Skill to inflict [Burst] Potency or Count, inflict 1 [Combustion] (3 times per turn)\n\nCannot be Staggered or fall below 1 HP due to [Combustion] damage.\n\nGain 3 [ChickenStance] in the same turn it Substitutes or Returns in.
   PL: Gdy z Władcą Hongyuan, Hong Lu, aktywuje się [HeishouCombo], Władca Hongyuan Hong Lu zyskuje przez [HeishouComboCountHonglu] poniższy efekt\n- Przy nakładaniu umiejętnością mocy lub licznika efektu [Burst] nakłada: [Combustion] 1 (3 razy na turę)\n\nObrażenia od efektu [Combustion] nie przełamują i nie obniżają HP poniżej 1.\n\nW turze wejścia z rezerwy lub powrotu zyskuje: [ChickenStance] 3
51. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Wrath, posiadane 3× Glut.) — nazwa] 싸움에 취해보죠
   źródło: Passives.json :: dataList[id=1101401].name
   limit: do 40 znaków
   EN: Let's Get Battle-drunk
   PL: Upijmy się walką
52. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Wrath, posiadane 3× Glut.) — opis] [Burst]이 7 이상 부여된 대상에게 적중 시 (최대 공명 수)x15% 확률로 [Combustion] 1 부여 (턴 당 4회)\n\n전투 종료시 자신에게 [Combustion]이 있으면, 다음 턴 시작시 [ChickenStance] 1, [CrimsonDamageUp] 1, [ShamrockDamageUp] 1 얻음\n\n전투 시작시 자신의 잃은 체력 20%당 [AttackUp], [DefenseUp] 1 얻음 (최대 3)
   źródło: Passives.json :: dataList[id=1101401].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [Combustion], [ChickenStance], [CrimsonDamageUp], [ShamrockDamageUp], [AttackUp], [DefenseUp]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Combustion] = 화상 / Burn; [ChickenStance] = 혈염 [血炎] / Bloodflame [血炎]; [CrimsonDamageUp] = 분노 피해량 증가 / Wrath DMG Up; [ShamrockDamageUp] = 탐식 피해량 증가 / Gluttony DMG Up; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: On Hit against targets that have 7+ [Burst], (highest Reson. x 15)% chance to inflict 1 [Combustion] (4 times per turn)\n\nCombat End: If this unit has [Combustion], gain 1 [ChickenStance], 1 [CrimsonDamageUp], and 1 [ShamrockDamageUp] at the next Turn Start\n\nCombat Start: Gain 1 [AttackUp] and [DefenseUp] for every 20% missing HP on self (max 3)
   PL: Przy trafieniu celu z efektem [Burst] 7+ z szansą (najwyższy rezonans) x 15% nakłada: [Combustion] 1 (4 razy na turę)\n\nJeśli na koniec walki ma efekt [Combustion], na początku następnej tury zyskuje: [ChickenStance] 1, [CrimsonDamageUp] 1, [ShamrockDamageUp] 1\n\nNa początku walki za każde 20% utraconego HP zyskuje: [AttackUp] 1, [DefenseUp] 1 (maks. 3)
53. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Wrath, posiadane 3× Glut.) — nazwa] 혈염도 [血炎刀]
   źródło: Passives.json :: dataList[id=1101421].name
   limit: do 40 znaków
   EN: Bloodflame Blade [血炎刀]
   PL: Ostrze krwawego płomienia
54. [Pasywka wsparcia (od ulepszenia 3, posiadane 3× Wrath, posiadane 3× Glut.) — opis] 속도가 가장 빠른 아군이 자신의 스킬로 적에게 [Combustion] 또는 [Burst] 위력을 부여할 때, [Combustion], [Burst] 위력 1 부여 (턴 당 1회)
   źródło: Passives.json :: dataList[id=1101421].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [Combustion], [Burst]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture
   EN: When an ally with the fastest Speed inflicts [Combustion] or [Burst] Potency with their Skills, inflict 1 [Combustion] and [Burst] Potency (once per turn)
   PL: Gdy sojusznik o najwyższej szybkości swoją umiejętnością nakłada na wroga moc efektu [Combustion] lub [Burst], nakłada: [Combustion], [Burst] (moc 1) (1 raz na turę)
55. [Kwestia głosowa [get_11014_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=get_11014_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
56. [Kwestia głosowa [get_11014_1] (Identity Acquisition)] 주군께서 계명을 허락하셨어요. 마침내… 홍원에 드글거리는 해충을 꿰찌르고, 후벼팔 시간이 찾아온 거죠.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=get_11014_1].dlg
   limit: do 160 znaków
   EN: The lord has finally permitted the roosters to crow. The time to exterminate the vermin infesting Hongyuan... has come.
   PL: Nasz pan pozwolił kogutom zapiać. Wreszcie… nadszedł czas, by nadziewać i wydłubywać robactwo, które roi się w Hongyuan.
57. [Kwestia głosowa [lobby_morning_11014_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=lobby_morning_11014_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
58. [Kwestia głosowa [lobby_morning_11014_1] (Morning Greeting)] 횃대에 앉아 꾸벅꾸벅 조는 건… 너무 지루해요. 새 주군께서 하루라도 빨리 저희 투계를 불러주셔야할 텐데…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=lobby_morning_11014_1].dlg
   limit: do 140 znaków
   EN: It's so boring to just sit on a perch and doze off... I hope the new lord calls upon us roosters soon.
   PL: Drzemać na grzędzie… to takie nudne. Oby nasz nowy pan jak najprędzej wezwał nas, koguty…
59. [Kwestia głosowa [lobby_noon_11014_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=lobby_noon_11014_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
60. [Kwestia głosowa [lobby_noon_11014_1] (Afternoon Greeting)] 배고픔보다는… 이 들끓는 투지부터 가라앉혀야겠어요. 임무가 없다면 다른 투계와 쌈박질… 아니, 대련을 해서라도…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=lobby_noon_11014_1].dlg
   limit: do 210 znaków
   EN: Lunch...? I've got to let off some of this steam first. If I'm not getting sent on a mission today, I'm gonna have to go beat up—I mean, spar with a fellow rooster.
   PL: Zanim zajmę się głodem… muszę ostudzić tę kipiącą wolę walki. Jeśli nie ma zadania, to choćby się pobić z innym kogutem… to znaczy, posparingować…
61. [Kwestia głosowa [lobby_night_11014_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=lobby_night_11014_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
62. [Kwestia głosowa [lobby_night_11014_1] (Evening Greeting)] 사계사야(使鷄司夜). 밤이 되었다 해도, 이를 세간에 숨길 필요 없다면… 그 밤은 저희 투계에게 맡기시죠. 뱀이나 토끼보단.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=lobby_night_11014_1].dlg
   limit: do 250 znaków
   EN: Leave it to roosters to count the night(使鷄司夜). The sun's set, but if you don't mind the whole world finding out about the deed, why don't you leave it to us roosters instead of snakes or rabbits?
   PL: Kogut niech strzeże nocy. Jeśli nawet nocą nie trzeba niczego ukrywać przed światem… to proszę powierzyć tę noc nam, kogutom. Nie wężom ani zającom.
63. [Kwestia głosowa [smalltalk_11014_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=smalltalk_11014_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
64. [Kwestia głosowa [smalltalk_11014_1] (Chatter #1)] 유환이 몸에 스며든 순간부터, 저희 투계는 싸움을 찾아 헤맬 수밖에 없어요. 피가 튀고 불꽃이 흩날리는 전장, 그곳에서 홰를 치는 것만이! …삶의 유일한 즐거움이 되죠.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=smalltalk_11014_1].dlg
   limit: do 320 znaków
   EN: From the moment we were infused with the You Boluses, the roosters are cursed with an endless hunger for battle. To find a field of war where blood rains and embers rise, to spread and thrash our wings there! ... And that became our only joy in life.
   PL: Od chwili, gdy w ciało wsiąkła pigułka You, my, koguty, musimy szukać walki. Pole bitwy, gdzie bryzga krew i sypią się iskry, i bicie tam skrzydłami! …Tylko to staje się jedyną radością życia.
65. [Kwestia głosowa [smalltalk_11014_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=smalltalk_11014_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
66. [Kwestia głosowa [smalltalk_11014_2] (Chatter #2)] 열두 흑수는 각기 다른 이유로 두려움의 대상이지만, 그중 권력과 동떨어진, 평범한 홍원의 주민들에게 가장 불길한 존재는 저희 투계일 거예요.\n저희가 줄지어 대로를 걷는다는 건, 곧 홍원 어딘가에서 전면전이 시작되었다는 신호거든요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=smalltalk_11014_2].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Each one of the twelve branches of the Heishou inspire fear in people for different reasons, but most of the average citizenry that're not involved with Hongyuan's politics fear us roosters the most.\nThat's because the sight of our branch walking down the main street in serried ranks usually implies that... an all-out war's about to break out somewhere.
   PL: Każda z dwunastu Gałęzi Heishou budzi strach z innego powodu, ale dla zwykłych mieszkańców Hongyuan, dalekich od władzy, najbardziej złowróżbni jesteśmy chyba my, koguty.\nBo jeśli idziemy szeregiem główną ulicą, to znak, że gdzieś w Hongyuan zaczęła się otwarta wojna.
67. [Kwestia głosowa [smalltalk_11014_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=smalltalk_11014_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
68. [Kwestia głosowa [smalltalk_11014_3] (Chatter #3)] 임무가 시작되면, 저희는 작은 소리 하나 스산한 그림자 하나. 무엇하나 놓치지 않고 달려들 거예요. 그러니… 알아서 떨어져 있으세요. 전장의 열기 속에서 같은 투계가 아닌 이상 하나하나 구분할 시간 없으니까.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=smalltalk_11014_3].dlg
   limit: do 300 znaków
   EN: Once the mission begins, we'll jump and peck at every little thing, every brief passing shadow. So... keep your distance, huh? Unless you're one of us, I won't have the wherewithal to tell whether I'm ripping up an enemy or a friend.
   PL: Gdy zaczyna się zadanie, rzucamy się na każdy cichy dźwięk, na każdy złowrogi cień. Niczego nie przepuścimy. Więc… proszę trzymać się z dala. W żarze bitwy nie ma czasu rozróżniać, kto jest kim, chyba że to inny kogut.
69. [Kwestia głosowa [smalltalk_11014_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=smalltalk_11014_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
70. [Kwestia głosowa [smalltalk_11014_4] (Post-Uptie Chat 1)] 제 움직임이 경망스럽게 보이시나요? 한 번이라도 더 베고, 하나라도 더 목을 취할 수 있다면… 어떻게 보이는지는 중요하지 않아요.\n그저 빠르게 베고, 베고, 또 베기 위해 팔을 휘두를 뿐.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=smalltalk_11014_4].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You think jumping around all over the place makes me look clownish? I don't care. I don't care as long as I get to cut more of 'em down, as long as I get to enjoy the slaughter a little more...\nI cut, I cut, I cut, and I cut... that's all there is to it.
   PL: Moje ruchy wydają się panu lekkomyślne? Jeśli mogę ciąć choć raz więcej, zdobyć choć jedną głowę więcej… nieważne, jak to wygląda.\nPo prostu wymachuję ręką, żeby szybko ciąć, ciąć i ciąć.
71. [Kwestia głosowa [smalltalk_11014_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=smalltalk_11014_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
72. [Kwestia głosowa [smalltalk_11014_5] (Post-Uptie Chat 2)] 혈염도에는 검신이 없는 대신, H사의 특수한 기름이 흐르고 있어요. 그렇기에 피와 무기가 맞닿아 그 마찰로 불길이 피어오를 때, 혈염도는 비로소 형체를 갖추죠.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=smalltalk_11014_5].dlg
   limit: do 280 znaków
   EN: Xueyan(Bloodflame) Blade, ironically enough, doesn't have a long blade. Instead, there's a special H Corp. oil flowing inside—the kind of oil that sparks into flames from the friction of this weapon hitting blood.
   PL: Ostrze Krwawego Płomienia nie ma głowni; płynie w nim za to specjalny olej H Corp. Dopiero gdy krew zetknie się z bronią i od tarcia buchnie ogień, Ostrze Krwawego Płomienia nabiera kształtu.
73. [Kwestia głosowa [neglect_11014_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=neglect_11014_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
74. [Kwestia głosowa [neglect_11014_1] (Idle)] …저희는 자는 중에도 경계를 늦추지 않으니, 편히 쉬세요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=neglect_11014_1].dlg
   limit: do 120 znaków
   EN: ... We're alert even in sleep, so rest easy.
   PL: …Nawet we śnie nie tracimy czujności, więc proszę spokojnie odpocząć.
75. [Kwestia głosowa [gacksung_11014_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=gacksung_11014_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
76. [Kwestia głosowa [gacksung_11014_1] (Uptying)] 억울할 것 없어요. 당신이 여기서 죽는 건, 운이 나빠서도 주군의 눈밖에 나서도 아니니까.\n그저 네가 터무니 없이 약했을 뿐.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=gacksung_11014_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There's nothing unfair about the way you're going out. It's not bad luck or the lord's disfavor that killed you here today.\nIt's your weakness.
   PL: Nie ma pan czego żałować. Nie ginie pan tu przez pecha ani przez niełaskę naszego pana.\nPo prostu byłeś beznadziejnie słaby.
77. [Kwestia głosowa [formation_11014_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=formation_11014_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
78. [Kwestia głosowa [formation_11014_1] (Deployment)] 주군께서… 모이를 뿌리셨으니.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=formation_11014_1].dlg
   limit: do 120 znaków
   EN: The lord has given us feed...
   PL: Nasz pan… sypnął ziarnem.
79. [Kwestia głosowa [battleentry_11014_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battleentry_11014_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
80. [Kwestia głosowa [battleentry_11014_1] (Stage Entry)] 횃대에서 내려, 전장으로.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battleentry_11014_1].dlg
   limit: do 120 znaków
   EN: From the perch to the battlefield.
   PL: Z grzędy na pole bitwy.
81. [Kwestia głosowa [battle_select_11014_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_select_11014_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
82. [Kwestia głosowa [battle_select_11014_1] (Viewed in Battle)] …조심하시죠. 전장에서 촌닭처럼 두리번거리고 있다간, 피가 끓어오른 투계에게 쪼아먹힐테니까.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_select_11014_1].dlg
   limit: do 170 znaków
   EN: ... Stop gawking around like a chicken in a battlefield. A rooster with a particularly violent streak might just peck you to death.
   PL: …Proszę uważać. Kto na polu bitwy rozgląda się jak wiejski kurak, tego zadziobie kogut, któremu zawrzała krew.
83. [Kwestia głosowa [battle_endcommand_11014_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_endcommand_11014_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
84. [Kwestia głosowa [battle_endcommand_11014_1] (Commencing Attack)] 날개를 펼치고, 발톱을 걸어.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_endcommand_11014_1].dlg
   limit: do 120 znaków
   EN: Spread my wings, and bore them with my talons.
   PL: Rozłożyć skrzydła, wbić szpony.
85. [Kwestia głosowa [battle_enemy_break_11014_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_enemy_break_11014_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
86. [Kwestia głosowa [battle_enemy_break_11014_1] (Enemy Stagger)] 몰아넣었으니, 더는 못 달아나.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_enemy_break_11014_1].dlg
   limit: do 120 znaków
   EN: You're cornered. Nowhere to go.
   PL: Zapędziłem cię w kąt, dalej nie uciekniesz.
87. [Kwestia głosowa [battle_break_11014_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_break_11014_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
88. [Kwestia głosowa [battle_break_11014_1] (Staggered)] …퉤.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_break_11014_1].dlg
   limit: do 120 znaków
   EN: ... <i>*spits*</i>
   PL: …Tfu.
89. [Kwestia głosowa [battle_kill_11014_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_kill_11014_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
90. [Kwestia głosowa [battle_kill_11014_1] (Enemy Killed)] …죽었네. 다음은 어디로…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_kill_11014_1].dlg
   limit: do 120 znaków
   EN: ... Dead. Where to next...
   PL: …Nie żyje. Dokąd teraz…
91. [Kwestia głosowa [battle_dead_11014_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_dead_11014_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
92. [Kwestia głosowa [battle_dead_11014_1] (Death)] 동이 틀 때까진… 이 전장에 남고 싶었는데…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_dead_11014_1].dlg
   limit: do 120 znaków
   EN: I wanted to see the sun rise... over this battlefield...
   PL: Chciałem zostać na tym polu bitwy… aż do świtu…
93. [Kwestia głosowa [choice_success_p_11014_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=choice_success_p_11014_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
94. [Kwestia głosowa [choice_success_p_11014_2] (Check Passed)] …달아오를 틈도 없이 끝났네요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=choice_success_p_11014_2].dlg
   limit: do 120 znaków
   EN: ... That ended even before I had the chance to heat up.
   PL: …Skończyło się, zanim zdążyłem się rozgrzać.
95. [Kwestia głosowa [choice_fail_n_11014_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=choice_fail_n_11014_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
96. [Kwestia głosowa [choice_fail_n_11014_1] (Check Failed)] 전장의 열기에 너무 취했을지도…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=choice_fail_n_11014_1].dlg
   limit: do 120 znaków
   EN: I must've been too drunk on the heat of battle...
   PL: Może za bardzo upił mnie żar bitwy…
97. [Kwestia głosowa [battle_clear_11014_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_clear_11014_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
98. [Kwestia głosowa [battle_clear_11014_1] (Victory Cry)] 이 정도로는 주군이 원하는 바를 다할 수 없어요. 더 몰아치고, 더 타올라서, 깃을 펼쳐야해.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_clear_11014_1].dlg
   limit: do 150 znaków
   EN: This isn't enough. This isn't enough to achieve my lord's goals. I gotta be wilder, hotter, and puff my feathers up.
   PL: Tyle nie wystarczy, by spełnić wolę naszego pana. Trzeba nacierać mocniej, płonąć goręcej, rozpostrzeć pióra.
99. [Kwestia głosowa [battle_clear_ex_11014_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_clear_ex_11014_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
100. [Kwestia głosowa [battle_clear_ex_11014_1] (Extra Conditions Fulfilled)] 가문일소(家門一消).  모이만 뿌려주신다면… 저희 투계는 주군께서 혐오하시는 그 어떤 벌레도 모래판에 남기지 않아요.\n투계의 쓸모는 증명했어요. 그러니 주군. 부디 저희가 홰 칠 다음 전장을…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_clear_ex_11014_1].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A family has been reduced to ash(家門一消). Just give us roosters feed... and we'll make sure the sand circle's picked clean of any vermin.\nNow that you've seen how useful the roosters can be, my lord, command us to our next battlefield, so that we may spread our wings there.
   PL: Jeden ród - wymieciony. Byle nasz pan sypnął ziarnem… my, koguty, nie zostawimy na arenie żadnego robactwa, którym się brzydzi.\nDowiedliśmy, na co przydają się koguty. Więc, mój panie… proszę wskazać nam następne pole bitwy, na którym zatrzepoczemy skrzydłami…
101. [Kwestia głosowa [battle_defeat_11014_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_defeat_11014_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
102. [Kwestia głosowa [battle_defeat_11014_1] (Defeat Wail)] 발톱이 깨지고… 날개가 그을리고… 살점이 뜯겨도… 남은 숨 한 올 까지… 더… 더… 싸워서…! 커억…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Blackwater_11014.json :: dataList[id=battle_defeat_11014_1].dlg
   limit: do 160 znaków
   EN: My talons may break... my wings may burn... and my flesh may tear, but... I need to fight... more...! More...! Nngh...
   PL: Pazury pękają… skrzydła się osmalają… mięso się drze… ale do ostatniego tchu… jeszcze… jeszcze… walczyć…! Khh…

## [000] The House of Spiders: The Pinky Apprentice — Sinclair — 거미집 소지 제자
- ID Tożsamości: `11015` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 66 · szybkość: 3–5 / 3–6 / 4–6 / 4–6
- odporności: Slash ×0,5 (Endured), Penetrate ×2 (Fatal), Hit ×1 (Normal) · słowa kluczowe: Poise, Bleed

103. [Karta Tożsamości — tytuł] 거미집\n소지 제자
   źródło: Personalities.json :: dataList[id=11015].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The House of Spiders:\nThe Pinky Apprentice
   PL: Dom Pająków:\nUczeń Małego Palca
104. [Karta Tożsamości — nazwa] 싱클레어
   źródło: Personalities.json :: dataList[id=11015].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Karta Tożsamości — nazwa z tytułem] 싱클레어
   źródło: Personalities.json :: dataList[id=11015].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Karta Tożsamości — opis] 싱클레어의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=11015].desc
   limit: do 120 znaków
   EN: Sinclair’s 15th Identity
   PL: Piętnasta Tożsamość Sinclaira
107. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 연격[連擊]
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=1].name ; dataList[id=1101501].levelList[level=2].name ; dataList[id=1101501].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Chainstrike [連擊]
   PL: Seria ciosów
108. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +2 [Breath] Count
   PL: [WhenUse] Zyskuje: [Breath] (licznik +2)
109. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1
110. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2
111. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
112. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [WhenUse] 자신의 [Breath] 횟수 <style="highlight">3</style> 증가\n<style="highlight">[WhenUse] 자신의 [Breath]이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain <style="highlight">+3</style> [Breath] Count\n<style="highlight">[WhenUse] At 6+ [Breath], Coin Power +1</style>
   PL: [WhenUse] Zyskuje: [Breath] (licznik +<style="highlight">3</style>)\n<style="highlight">[WhenUse] Przy [Breath] 6+: moc monety +1</style>
113. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] <style="highlight">2</style> 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain <style="highlight">2</style> [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] <style="highlight">2</style>
114. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1101501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2<style="highlight"></style>
115. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=2].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)<style="highlight"></style>
116. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [Agility] 1 얻음 (턴당 1회)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=2].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: <style="highlight">[OnSucceedAttack] Gain 1 [Agility] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)</style>
117. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath] 횟수 3 증가\n<style="highlight">[WhenUse] 자신의 [Breath] 6당, 코인 위력 +1 (최대 2)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=4].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain +3 [Breath] Count\n<style="highlight">[WhenUse] Coin Power +1 for every 6 [Breath] on self (max 2)</style>
   PL: [WhenUse] Zyskuje: [Breath] (licznik +3)\n<style="highlight">[WhenUse] Za każde 6 pkt efektu [Breath] na sobie: moc monety +1 (maks. 2)</style>
118. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)<style="highlight"></style>
120. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Agility] 1 얻음 (턴당 1회)<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Gain 1 [Agility] next turn (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)<style="highlight"></style>
121. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 4 — opis] <style="highlight">[CriticalOnSucceedAttackHead] 다음 턴에 [Agility] 1 얻음 (턴당 1회)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101501].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttackHead], [Agility]
   znaczenie tagów: [CriticalOnSucceedAttackHead] = [크리티컬 앞면 적중 시] / [On Crit - Heads Hit]; [Agility] = 신속 / Haste
   EN: <style="highlight">[CriticalOnSucceedAttackHead] Gain 1 [Agility] next turn (once per turn)</style>
   PL: <style="highlight">[CriticalOnSucceedAttackHead] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)</style>
122. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 무명참[無名斬]
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=1].name ; dataList[id=1101502].levelList[level=2].name ; dataList[id=1101502].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 6 · monety: 2 (+5)
   limit: do 40 znaków
   EN: Nameless Slash [無名斬]
   PL: Bezimienne cięcie
123. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WideAreaRampage]
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WideAreaRampage]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley
   EN: [WideAreaRampage]
   PL: [WideAreaRampage]
124. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 3
125. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +1)
126. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] 크리티컬 피해량 +10%
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +10% damage on Critical Hit
   PL: Obrażenia krytyczne +10%
127. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
128. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [WideAreaRampage]\n<style="highlight">[WhenUse] 자신의 [Breath]이 6 이상이면, 기본 위력 +1</style>
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WideAreaRampage], [WhenUse], [Breath]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WideAreaRampage]\n<style="highlight">[WhenUse] At 6+ [Breath], Base Power +1</style>
   PL: [WideAreaRampage]\n<style="highlight">[WhenUse] Jeśli [Breath] na sobie wynosi co najmniej 6: moc bazowa +1</style>
129. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 3 얻음<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1101502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 3 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] 3<style="highlight"></style>
130. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [Breath] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1101502].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain +1 [Breath] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] (licznik +1)<style="highlight"></style>
131. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] 크리티컬 피해량 +10%<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1101502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal +10% damage on Critical Hit<style="highlight"></style>
   PL: Obrażenia krytyczne +10%<style="highlight"></style>
132. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=2].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1<style="highlight"></style>
133. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 3 — opis] <style="highlight">[CriticalOnSucceedAttackHead] 이 코인 재사용 (스킬당 1회)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=2].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttackHead]
   znaczenie tagów: [CriticalOnSucceedAttackHead] = [크리티컬 앞면 적중 시] / [On Crit - Heads Hit]
   EN: <style="highlight">[CriticalOnSucceedAttackHead] Reuse this Coin (once per Skill)</style>
   PL: <style="highlight">[CriticalOnSucceedAttackHead] Ponowne użycie tej monety (1 raz na umiejętność)</style>
134. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WideAreaRampage]\n<style="highlight">[WhenUse] 자신의 [Breath] 6당, 기본 위력 +1 (최대 2)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WideAreaRampage], [WhenUse], [Breath]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WideAreaRampage]\n<style="highlight">[WhenUse] Base Power +1 for every 6 [Breath] on self (max 2)</style>
   PL: [WideAreaRampage]\n<style="highlight">[WhenUse] Za każde 6 pkt efektu [Breath] na sobie: moc bazowa +1 (maks. 2)</style>
135. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] 자신의 [Breath] 횟수 1 증가</style>
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: <style="highlight">[OnSucceedAttack] Gain +1 [Breath] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje: [Breath] (licznik +1)</style>
136. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Laceration] <style="highlight">2 부여</style>
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] <style="highlight">2</style>
137. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 4 — opis] [CriticalOnSucceedAttackHead] 이 코인 재사용 (스킬당 1회)<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttackHead]
   znaczenie tagów: [CriticalOnSucceedAttackHead] = [크리티컬 앞면 적중 시] / [On Crit - Heads Hit]
   EN: [CriticalOnSucceedAttackHead] Reuse this Coin (once per Skill)<style="highlight"></style>
   PL: [CriticalOnSucceedAttackHead] Ponowne użycie tej monety (1 raz na umiejętność)<style="highlight"></style>
138. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 5 — opis] <style="highlight">[ReUseOnSucceedAttackHead] 자신의 [LittleFingerID]가 10 이상이면, 이 코인 재사용 (스킬당 1회)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101502].levelList[level=4].coinlist[#1].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [ReUseOnSucceedAttackHead], [LittleFingerID]
   znaczenie tagów: [ReUseOnSucceedAttackHead] = [재사용 앞면 적중 시] / [Reuse - Heads Hit]; [LittleFingerID] = 월하청도 / Moonlit Azure Blade
   EN: <style="highlight">[ReUseOnSucceedAttackHead] At 10+ [LittleFingerID], Reuse this Coin (once per Skill)</style>
   PL: <style="highlight">[ReUseOnSucceedAttackHead] Przy [LittleFingerID] 10+: ponowne użycie tej monety (1 raz na umiejętność)</style>
139. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 낙성일살[落星一殺]
   źródło: Skills_personality-10.json :: dataList[id=1101503].levelList[level=3].name ; dataList[id=1101503].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 8 · monety: 1 (+14)
   limit: do 40 znaków
   EN: Fallstar Slayer [落星一殺]
   PL: Cios spadającej gwiazdy
140. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +30% (집중 전투의 경우, 부위로 판정)\n[WhenUse] 자신의 [LittleFingerID]가 20이면, 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 4당 코인 위력 +1 (최대 3)\n[WhenUse] 자신의 [LittleFingerID] 4당 기본 위력 +1 (최대 3)\n[WhenUse] [Breath] 5 얻음\n\n[BeforeAttack] 자신의 [LittleFingerID] 10 당 가중치 +1 (최대 2)\n[EndSkill] 이 스킬 효과로 증가한 가중치 1당 [LittleFingerID] 7 소모
   źródło: Skills_personality-10.json :: dataList[id=1101503].levelList[level=3].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [LittleFingerID], [SuperCoin], [Breath], [BeforeAttack], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [LittleFingerID] = 월하청도 / Moonlit Azure Blade; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n[WhenUse] At 20 [LittleFingerID], convert all Coins of this Skill into [SuperCoin]s\n[WhenUse] Coin Power +1 for every 4 [Breath] on self (max 3)\n[WhenUse] Base Power +1 for every 4 [LittleFingerID] on self (max 3)\n[WhenUse] Gain 5 [Breath]\n\n[BeforeAttack] Atk Weight +1 for every 10 [LittleFingerID] on self (max 2)\n[EndSkill] Consume 7 [LittleFingerID] for every Atk Weight gained due to this Skill's effect
   PL: Obrażenia +30% za każdy cel ataku poniżej wagi ataku tej umiejętności (w skupionej walce liczone wg części)\n[WhenUse] Jeśli [LittleFingerID] na sobie wynosi 20, wszystkie monety zmieniają się: [SuperCoin]\n[WhenUse] Za każde 4 pkt efektu [Breath] na sobie: moc monety +1 (maks. 3)\n[WhenUse] Za każde 4 pkt efektu [LittleFingerID] na sobie: moc bazowa +1 (maks. 3)\n[WhenUse] Zyskuje: [Breath] 5\n\n[BeforeAttack] Za każde 10 pkt efektu [LittleFingerID] na sobie: waga ataku +1 (maks. 2)\n[EndSkill] Za każdy punkt wagi ataku dodanej przez tę umiejętność zużywa: [LittleFingerID] 7
141. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] 크리티컬 피해량 +50%
   źródło: Skills_personality-10.json :: dataList[id=1101503].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +50% damage on Critical Hit
   PL: Obrażenia krytyczne +50%
142. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-10.json :: dataList[id=1101503].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
143. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 3 — opis] [CriticalOnSucceedAttackHead] 이 코인 최종 피해량의 25%만큼 참격 피해
   źródło: Skills_personality-10.json :: dataList[id=1101503].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttackHead]
   znaczenie tagów: [CriticalOnSucceedAttackHead] = [크리티컬 앞면 적중 시] / [On Crit - Heads Hit]
   EN: [CriticalOnSucceedAttackHead] Deal (25% of this Coin's final damage) Slash damage
   PL: [CriticalOnSucceedAttackHead] Obrażenia od Cięcia równe 25% końcowych obrażeń tej monety
144. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 <style="highlight">+50%</style> (집중 전투의 경우, 부위로 판정)\n[WhenUse] 자신의 [LittleFingerID]가 20이면, 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 4당 코인 위력 +1 (최대 <style="highlight">5</style>)\n[WhenUse] 자신의 [LittleFingerID] 4당 기본 위력 +1 (최대 <style="highlight">5</style>)\n[WhenUse] [Breath] <style="highlight">7</style> 얻음\n\n[BeforeAttack] 자신의 [LittleFingerID] 10 당 가중치 +1 (최대 2)\n[EndSkill] 이 스킬 효과로 증가한 가중치 1당 [LittleFingerID] <style="highlight">5</style> 소모
   źródło: Skills_personality-10.json :: dataList[id=1101503].levelList[level=4].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [LittleFingerID], [SuperCoin], [Breath], [BeforeAttack], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [LittleFingerID] = 월하청도 / Moonlit Azure Blade; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [Breath] = 호흡 / Poise; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [EndSkill] = [공격 종료시] / [Attack End]
   EN: Deal <style="highlight">+50%</style> damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Part)\n[WhenUse] At 20 [LittleFingerID], convert all Coins of this Skill into [SuperCoin]s\n[WhenUse] Coin Power +1 for every 4 [Breath] on self (max <style="highlight">5</style>)\n[WhenUse] Base Power +1 for every 4 [LittleFingerID] on self (max <style="highlight">5</style>)\n[WhenUse] Gain <style="highlight">7</style> [Breath]\n\n[BeforeAttack] Atk Weight +1 for every 10 [LittleFingerID] on self (max 2)\n[EndSkill] Consume <style="highlight">5</style> [LittleFingerID] for every Atk Weight gained due to this Skill's effect
   PL: Obrażenia <style="highlight">+50%</style> za każdy cel ataku poniżej wagi ataku tej umiejętności (w skupionej walce liczone wg części)\n[WhenUse] Jeśli [LittleFingerID] na sobie wynosi 20, wszystkie monety zmieniają się: [SuperCoin]\n[WhenUse] Za każde 4 pkt efektu [Breath] na sobie: moc monety +1 (maks. <style="highlight">5</style>)\n[WhenUse] Za każde 4 pkt efektu [LittleFingerID] na sobie: moc bazowa +1 (maks. <style="highlight">5</style>)\n[WhenUse] Zyskuje: [Breath] <style="highlight">7</style>\n\n[BeforeAttack] Za każde 10 pkt efektu [LittleFingerID] na sobie: waga ataku +1 (maks. 2)\n[EndSkill] Za każdy punkt wagi ataku dodanej przez tę umiejętność zużywa: [LittleFingerID] <style="highlight">5</style>
145. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] 크리티컬 피해량 <style="highlight">+70%</style>
   źródło: Skills_personality-10.json :: dataList[id=1101503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal <style="highlight">+70%</style> damage on Critical Hit
   PL: Obrażenia krytyczne <style="highlight">+70%</style>
146. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] <style="highlight">5</style> 부여
   źródło: Skills_personality-10.json :: dataList[id=1101503].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">5</style> [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] <style="highlight">5</style>
147. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 3 — opis] [CriticalOnSucceedAttackHead] 이 코인 최종 피해량의 25%만큼 참격 피해<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101503].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [CriticalOnSucceedAttackHead]
   znaczenie tagów: [CriticalOnSucceedAttackHead] = [크리티컬 앞면 적중 시] / [On Crit - Heads Hit]
   EN: [CriticalOnSucceedAttackHead] Deal (25% of this Coin's final damage) Slash damage<style="highlight"></style>
   PL: [CriticalOnSucceedAttackHead] Obrażenia od Cięcia równe 25% końcowych obrażeń tej monety<style="highlight"></style>
148. [Obrona (ulepszenia 1,4) — nazwa] 수[守]
   źródło: Skills_personality-10.json :: dataList[id=1101504].levelList[level=1].name ; dataList[id=1101504].levelList[level=4].name
   kontekst: grzech: Pride · typ: obrona: blok · moc bazowa: 3 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Defend [守]
   PL: Obrona [Strzeż]
149. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n턴 시작시 자신의 [Breath] 위력이 25 이상이면 ‘회’로 변경됨\n\n[StartBattle] [Breath] 6 얻음 (턴당 1회)\n[StartBattle] 자신의 [Breath] 횟수 1 증가 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101504].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [Breath], [StartBattle]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [Breath] = 호흡 / Poise; [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [CanDuelGuard]\nTurn Start: At 25+ [Breath], change this Skill to 'Swerve'\n\n[StartBattle] Gain 6 [Breath] (once per turn)\n[StartBattle] Gain +1 [Breath] Count (once per turn)
   PL: [CanDuelGuard]\nJeśli na początku tury moc efektu [Breath] na sobie wynosi co najmniej 25, zmienia się w ‘Zwrot’\n\n[StartBattle] Zyskuje: [Breath] 6 (1 raz na turę)\n[StartBattle] Zyskuje: [Breath] (licznik +1) (1 raz na turę)
150. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
151. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n턴 시작시 자신의 [Breath] 위력이 25 이상이면 ‘회’로 변경됨\n\n[StartBattle] [Breath] 8 얻음 (턴당 1회)\n[StartBattle] 자신의 [Breath] 횟수 <style="highlight">2</style> 증가 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101504].levelList[level=4].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [Breath], [StartBattle]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [Breath] = 호흡 / Poise; [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [CanDuelGuard]\nTurn Start: At 25+ [Breath], change this Skill to 'Swerve'\n\n[StartBattle] Gain 8 [Breath] (once per turn)\n[StartBattle] Gain <style="highlight">+2</style> [Breath] Count (once per turn)
   PL: [CanDuelGuard]\nJeśli na początku tury moc efektu [Breath] na sobie wynosi co najmniej 25, zmienia się w ‘Zwrot’\n\n[StartBattle] Zyskuje: [Breath] 8 (1 raz na turę)\n[StartBattle] Zyskuje: [Breath] (licznik +<style="highlight">2</style>) (1 raz na turę)
152. [Obrona (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101504].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>
153. [Obrona (ulepszenia 1,4) — nazwa] 회[回]
   źródło: Skills_personality-10.json :: dataList[id=1101505].levelList[level=1].name ; dataList[id=1101505].levelList[level=4].name
   kontekst: grzech: Pride · typ: obrona: unik · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Swerve [回]
   PL: Zwrot
154. [Obrona (ulepszenie 1) — opis] [StartBattle] 자신의 [LittleFingerID] 수치만큼 보호막 얻음 (턴당 1회)\n[StartBattle] 자신의 [Breath] 횟수 4 증가 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101505].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [LittleFingerID], [Breath]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [LittleFingerID] = 월하청도 / Moonlit Azure Blade; [Breath] = 호흡 / Poise
   EN: [StartBattle] Gain Shield equal to [LittleFingerID] Stack (once per turn)\n[StartBattle] Gain +4 [Breath] Count (once per turn)
   PL: [StartBattle] Zyskuje Tarczę równą wartości efektu [LittleFingerID] na sobie (1 raz na turę)\n[StartBattle] Zyskuje: [Breath] (licznik +4) (1 raz na turę)
155. [Obrona (ulepszenie 4) — opis] [StartBattle] 자신의 [LittleFingerID] 수치만큼 보호막 얻음 (턴당 1회)\n[StartBattle] 자신의 [Breath] 횟수 4 증가 (턴당 1회)\n<style="highlight">[OnSucceedEvade] 다음 턴에 [CriticalDamageUp] 1 얻음 (턴당 최대 2회)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101505].levelList[level=4].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [LittleFingerID], [Breath], [OnSucceedEvade], [CriticalDamageUp]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [LittleFingerID] = 월하청도 / Moonlit Azure Blade; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up
   EN: [StartBattle] Gain Shield equal to [LittleFingerID] Stack (once per turn)\n[StartBattle] Gain +4 [Breath] Count (once per turn)\n<style="highlight">[OnSucceedEvade] Gain 1 [CriticalDamageUp] next turn (max 2 times per turn)</style>
   PL: [StartBattle] Zyskuje Tarczę równą wartości efektu [LittleFingerID] na sobie (1 raz na turę)\n[StartBattle] Zyskuje: [Breath] (licznik +4) (1 raz na turę)\n<style="highlight">[OnSucceedEvade] Zyskuje na następną turę: [CriticalDamageUp] 1 (maks. 2 razy na turę)</style>
156. [Pasywka bojowa (od ulepszenia 1) — nazwa] 정신일도
   źródło: Passives.json :: dataList[id=1101502].name
   limit: do 40 znaków
   EN: Singular Focus of the Mind
   PL: Umysł skupiony w jednym
157. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 종료시 25를 초과하는 [Breath] 위력을 최대 15까지 [LittleFingerID]로 전환\n\n전투 시작시 자신이 이번 턴에 (E.G.O 스킬 포함) 공격 스킬을 장착하지 않았으면, 정신력을 5 회복하고 다음 턴에 [SlashResultUp] 1 얻음
   źródło: Passives.json :: dataList[id=1101502].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [LittleFingerID], [SlashResultUp]
   znaczenie tagów: [Breath] = 호흡 / Poise; [LittleFingerID] = 월하청도 / Moonlit Azure Blade; [SlashResultUp] = 참격 위력 증가 / Slash Power Up
   EN: Turn End: Any excess [Breath] Potency gained past 25 will be converted to [LittleFingerID] (max 15)\n\nCombat Start: If this unit did not equip Attack Skills (including E.G.O Skills) this turn, heal 5 SP and gain 1 [SlashResultUp] next turn
   PL: Na koniec tury moc efektu [Breath] powyżej 25 (maks. 15) zamienia w: [LittleFingerID]\n\nJeśli na początku walki w tej turze nie ma w slotach umiejętności ataku (w tym E.G.O), odzyskuje 5 pkt Poczytalności i zyskuje na następną turę: [SlashResultUp] 1
158. [Pasywka bojowa (od ulepszenia 2, rezonans 2× Pride) — nazwa] 정검[整劍]
   źródło: Passives.json :: dataList[id=1101501].name
   limit: do 40 znaków
   EN: The Orthodox Blade [整劍]
   PL: Ortodoksyjne ostrze
159. [Pasywka bojowa (od ulepszenia 2, rezonans 2× Pride) — opis] 전투 시작시, (오만 공명 수 / 2) +1만큼 [Breath] 얻음 (최대 4. 소수점 버림)\n\n전투 종료시 자신의 [Breath] 위력이 20 이상이면, 자신의 [Breath] 횟수 1 증가
   źródło: Passives.json :: dataList[id=1101501].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Combat Start: Gain ((Pride Reson. / 2) + 1) [Breath] (max 4, rounded down)\n\nCombat End: At 20+ [Breath], gain +1 [Breath] Count
   PL: Na początku walki zyskuje: [Breath] (rezonans Pychy / 2) +1 (maks. 4, w dół)\n\nJeśli na koniec walki moc [Breath] na sobie to 20+: [Breath] (licznik +1)
160. [Pasywka wsparcia (od ulepszenia 3, rezonans 2× Pride) — nazwa] 정념[靜念]
   źródło: Passives.json :: dataList[id=1101521].name
   limit: do 40 znaków
   EN: Tranquility [靜念]
   PL: Spokój ducha
161. [Pasywka wsparcia (od ulepszenia 3, rezonans 2× Pride) — opis] 속도가 가장 빠른 아군 1명이 수비 스킬을 장착하고 전투 시작시 정신력 5 회복, 보호막 5 얻음
   źródło: Passives.json :: dataList[id=1101521].desc
   limit: do 150 znaków
   EN: The ally with the fastest Speed heals 5 SP and gains 5 Shield when starting combat with a Defense Skill equipped
   PL: 1 sojusznik o najwyższej szybkości z umiejętnością obronną w slocie na początku walki odzyskuje 5 pkt Poczytalności i zyskuje 5 pkt Tarczy
162. [Kwestia głosowa [get_11015_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=get_11015_1].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
163. [Kwestia głosowa [get_11015_1] (Identity Acquisition)] 소생은 아직 별의 이름을 잇기에 부족한 몸. 언젠가의 날을 위해, 주인님을 보필하며 제 스스로를 계속해서 벼려낼 뿐이지요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=get_11015_1].dlg
   limit: do 250 znaków
   EN: This lowly self of mine is yet to deserve the name of a Star. Until such a time arrives that I might inherit the title, I shall continue to be of service to my master and hone myself without end.
   PL: Ja, nędzny, wciąż nie jestem godzien przejąć imienia Gwiazdy. Na ów dzień mogę tylko służyć mojej pani i nieustannie hartować samego siebie.
164. [Kwestia głosowa [lobby_morning_11015_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=lobby_morning_11015_1].desc
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Kwestia głosowa [lobby_morning_11015_1] (Morning Greeting)] 주인께 아침 문안을 올려야겠습니다. 환영받지는 못하지만, 매일을 신음하며 잠조차 평안히 잘 수 없는 그 모습을 보면… 네, 인(仁)에 따라 행동해야겠지요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=lobby_morning_11015_1].dlg
   limit: do 340 znaków
   EN: The day has dawned—I must pay my morning respects to master. Though I may find no welcome there, to hear my master groan so in constant torment, doomed to never know the reprieve of peaceful sleep, is... Yes, I must act as Ren (仁)—the Virtue of Humanity—dictates.
   PL: Muszę złożyć mojej pani poranne uszanowanie. Nie jestem tam mile widziany, ale gdy widzę, jak co dzień jęczy i nawet sen nie przynosi jej ukojenia… tak, trzeba postępować zgodnie z cnotą człowieczeństwa.
166. [Kwestia głosowa [lobby_noon_11015_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=lobby_noon_11015_1].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Kwestia głosowa [lobby_noon_11015_1] (Afternoon Greeting)] 하루가 또 절반이 넘게 지나갔군요. 이리 시간들을 무위하게 보내버리면, 다가올 소생의 끝이 떠올라 초조해지기도 하지만…\n…저 치들이 일으키는 소란을 보고있자면, 차라리 이것이 나은가 싶기도 합니다.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=lobby_noon_11015_1].dlg
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Once again, half the day has already slipped away. My humble self grows restless with such squandering of time, for it calls to mind the impending end of my existence. And yet...\nWhenever I witness the disorder and havoc those others raise, I find myself musing upon the merits of idleness.
   PL: Znów minęła ponad połowa dnia. Gdy tak bezczynnie trwonię czas, przychodzi mi na myśl mój nadchodzący kres i ogarnia mnie niepokój, ale…\n…kiedy patrzę na zamieszanie, jakie wywołują tamci, myślę, że może jednak tak jest lepiej.
168. [Kwestia głosowa [lobby_night_11015_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=lobby_night_11015_1].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [Kwestia głosowa [lobby_night_11015_1] (Evening Greeting)] 주인께선 이 비천한 자에게 따로 바람이 없으시니… 모든 나날을 권태로이 보내지 않으려면, 이 밤동안 검을 녹슬지 않게 돌보고 몸이 녹슬지 않게 수련해야겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=lobby_night_11015_1].dlg
   limit: do 290 znaków
   EN: As my master expects naught from my insignificant self... I must polish my blade through the dark of the night and persistently sharpen the form of my body so I may endure the dullness of todays and the emptiness of morrows.
   PL: Moja pani niczego ode mnie, marnego, nie oczekuje… Żeby nie przetrwonić wszystkich dni w gnuśności, muszę tej nocy zadbać, by miecz nie zardzewiał, i ćwiczyć, by nie zardzewiało ciało.
170. [Kwestia głosowa [smalltalk_11015_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=smalltalk_11015_1].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Kwestia głosowa [smalltalk_11015_1] (Chatter #1)] 엄지의 자식은… 또 제 아비에게 험한 꼴을 당한 모양이군요. 잘못을 엄히 꾸짖는 것은 중요할테지만, 정도가 과하면… 그것이 과연 예(禮)일지.\n저런, 밖에 내팽개쳐졌는데도 다시 술 시중을 가는군요…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=smalltalk_11015_1].dlg
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The child of the Thumb... appears to have been brutally manhandled by the Nursefather yet again. While it is indeed of great import to instruct one's apprentice with a stern hand, this lack of restraint hardly conforms to Li (禮)—the Virtue of Propriety.\nI see the child, though thrashed and beaten down into the dust, dutifully bring the Nursefather a fresh round of liquor...
   PL: Dziecko Kciuka… znów chyba ucierpiało od swojego Ojca. Surowe karcenie za błędy jest ważne, ale gdy przekracza miarę… czy to jeszcze cnota obyczajności?\nOch, choć wyrzucono go na dwór, znów idzie dolewać Ojcu trunku…
172. [Kwestia głosowa [smalltalk_11015_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=smalltalk_11015_2].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
173. [Kwestia głosowa [smalltalk_11015_2] (Chatter #2)] 잠시… 조용히. 소생이 바깥 일이 없는 날엔 경계 해야하는 인물이 있어, 여기선 기척을… <color=#ff9500>어? 오늘은 어디 안 가고 거미집에 있었네. 그래서 내가 전에 말한 빗줄기 속 검객 봤어?</color>\n<color=#ff9500>아니, 도망치지 말고…!</color>
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=smalltalk_11015_2].dlg
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <color=#ff9500>, </color>, \n
   EN: Keep silent for a moment, if you would. On a day such as this, with no duty calling my humble self beyond the House, there is a certain someone I must be wary of. Let us tread lightly here... <color=#ff9500>Huh? You stayed put at the House of Spiders all day? Okay, then didya check out <i>The Cloudburst Blade</i> I told ya about?</color>\n<color=#ff9500>Hey, wait! Where are you going?!</color>
   PL: Chwileczkę… cicho. W dni, gdy nie mam zleceń na zewnątrz, jest tu ktoś, na kogo muszę uważać, więc trzeba się nie zdradzać… <color=#ff9500>O? Dziś nigdzie nie poszedłeś, siedzisz w Domu Pająków. To co, obejrzałeś tego “Szermierza w ulewie”, o którym ci mówiłam?</color>\n<color=#ff9500>Ej, nie uciekaj…!</color>
174. [Kwestia głosowa [smalltalk_11015_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=smalltalk_11015_3].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
175. [Kwestia głosowa [smalltalk_11015_3] (Chatter #3)] 사람의 속이란 정말 한길 속도 알 수가 없는 것 같네요. 지금 자기 자식을 쓰다듬는 저 손은 과연 진정한 마음이 우러나온 것일지, 지령이 시키는 것을 수행할 뿐인 것인지…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=smalltalk_11015_3].dlg
   limit: do 270 znaków
   EN: The depths of man's heart is indeed beyond fathoming. The hand that now pats the head of his apprentice—is it a gesture given out of sincere affection, or merely an act performed at the behest of the Prescript?
   PL: Ludzkie serce to doprawdy otchłań nie do zgłębienia. Czy ta dłoń, która teraz gładzi własne dziecko, porusza się z prawdziwego uczucia, czy tylko wykonuje to, co każe Nakaz…
176. [Kwestia głosowa [smalltalk_11015_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=smalltalk_11015_4].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Kwestia głosowa [smalltalk_11015_4] (Post-Uptie Chat 1)] 소생의 검이 비록 한없이 닮아있다고는 하지만… 그 원본이 되는 자는 이것과 비교할 수도 없는 검술을 보였다고 하더군요.\n과연 어떠한 사람이었을지… 상상밖에 할 수 없는 소생은, 그저 더욱 닮으려 검을 놀려볼 뿐이지요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=smalltalk_11015_4].dlg
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Though this blade of mine may impeccably mimic that of the one who came before me... they say the one true apprentice of the House had a prowess that my humble self cannot ever hope to match.\nWhat kind of warrior that one was, I have but my imagination to rely upon. And so my lowly self brandishes this blade in training, forever simulating, approaching the height to which I aspire.
   PL: Choć mój miecz podobno upodabnia się bez końca… ten, kto był jego oryginałem, ponoć władał nim w sposób nieporównywalny.\nJaka to była osoba… Mnie, nędznemu, pozostaje tylko wyobraźnia, więc po prostu ćwiczę miecz, by upodobnić się jeszcze bardziej.
178. [Kwestia głosowa [smalltalk_11015_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=smalltalk_11015_5].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Kwestia głosowa [smalltalk_11015_5] (Post-Uptie Chat 2)] 거미집의 아비들은 위로부터 저마다의 과제를 부여받고, 그 제자들도 그것을 거들거나 다른 과제를 부여받습니다.\n헌데… 이전의 사람은 아비들의 그 과제를 전부 혼자 완수했다더군요.\n각 아비들의 전투 미학을 담은 교육과 과제들을 한몸으로 받아낸다니, 상상하기 어려운 가혹한 경지로 보이는군요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=smalltalk_11015_5].dlg
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Nursefathers of the House of Spiders each receive a task of their own from the upper echelons of the Fingers, and their apprentices, in turn, either assist them with it or are given separate charges.\nYet... they say the one who came before me used to complete all of those tasks single-handedly.\nTo house within one's self the teachings and trials that embody each Nursefather's art of battle—the road toward such a realm seems unimaginably taxing.
   PL: Ojcowie Domu Pająków otrzymują z góry każdy swoje zadania, a ich uczniowie w nich pomagają albo dostają inne.\nTymczasem… ponoć osoba przede mną wykonała wszystkie zadania Ojców sama.\nPrzyjąć w jednym ciele nauki i zadania, w których zawiera się bitewna estetyka każdego z Ojców… to zda się okrutny stopień wtajemniczenia, trudny do wyobrażenia.
180. [Kwestia głosowa [neglect_11015_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=neglect_11015_1].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Kwestia głosowa [neglect_11015_1] (Idle)] 저 치의 아비들은, 잘 이해되지 않지만… 간혹, 부럽다는 생각이 들기도… 하는군요. 미우나 고우나… 모종의 관심일 터니.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=neglect_11015_1].dlg
   limit: do 270 znaków
   EN: I do not well understand these other Nursefathers... But at times, I find myself stricken... with envy. Whether it be affection or resentment, such attentiveness to one's apprentice evinces a degree of care.
   PL: Ojców tamtych dzieci… nie bardzo rozumiem, ale… czasem łapię się na tym, że… zazdroszczę. Czy z miłości, czy z niechęci… to jednak jakaś uwaga.
182. [Kwestia głosowa [gacksung_11015_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=gacksung_11015_1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Kwestia głosowa [gacksung_11015_1] (Uptying)] 주인께서 내리신 간만의 일거리입니다. 사사받은 월하청도(月下靑刀)가 부끄럽지 않을 수 있도록, 이 기회를 소중히…!
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=gacksung_11015_1].dlg
   limit: do 220 znaków
   EN: A rare assignment my master has bestowed upon me. I shall treasure this chance, so as not to cast shame upon the Moonlit Azure Blade (月下靑刀) my master has imparted unto me.
   PL: To pierwsze od dawna zlecenie od mojej pani. By nie przynieść wstydu Lazurowemu Ostrzu w Blasku Księżyca, którego mnie nauczyła, będę cenił tę szansę…!
184. [Kwestia głosowa [formation_11015_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=formation_11015_1].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
185. [Kwestia głosowa [formation_11015_1] (Deployment)] 부름이라면 기쁘게 나서지요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=formation_11015_1].dlg
   limit: do 120 znaków
   EN: A summons? Then I shall gladly answer it.
   PL: Jeśli to wezwanie, stawię się z radością.
186. [Kwestia głosowa [battleentry_11015_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battleentry_11015_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Kwestia głosowa [battleentry_11015_1] (Stage Entry)] …마침내.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battleentry_11015_1].dlg
   limit: do 120 znaków
   EN: ... At long last.
   PL: …Nareszcie.
188. [Kwestia głosowa [battle_select_11015_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_select_11015_1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Kwestia głosowa [battle_select_11015_1] (Viewed in Battle)] 한번의 선으로 여럿을…!
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_select_11015_1].dlg
   limit: do 120 znaków
   EN: A single straight stroke to fell them all...!
   PL: Jednym cięciem wielu…!
190. [Kwestia głosowa [battle_endcommand_11015_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_endcommand_11015_1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [Kwestia głosowa [battle_endcommand_11015_1] (Commencing Attack)] 시연합니다.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_endcommand_11015_1].dlg
   limit: do 120 znaków
   EN: Permit me to demonstrate.
   PL: Oto pokaz.
192. [Kwestia głosowa [battle_enemy_break_11015_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_enemy_break_11015_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Kwestia głosowa [battle_enemy_break_11015_1] (Enemy Stagger)] 간단히 포기하진 마시길.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_enemy_break_11015_1].dlg
   limit: do 120 znaków
   EN: One mustn't submit so easily.
   PL: Proszę się tak łatwo nie poddawać.
194. [Kwestia głosowa [battle_break_11015_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_break_11015_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [Kwestia głosowa [battle_break_11015_1] (Staggered)] 흐음…!
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_break_11015_1].dlg
   limit: do 120 znaków
   EN: Hngh...!
   PL: Hhh…!
196. [Kwestia głosowa [battle_kill_11015_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_kill_11015_1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
197. [Kwestia głosowa [battle_kill_11015_1] (Enemy Killed)] 오롯한 검의 길에, 한 걸음 더 가까이.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_kill_11015_1].dlg
   limit: do 120 znaków
   EN: Another step closer to that singular Way of the Blade.
   PL: O krok bliżej czystej drogi miecza.
198. [Kwestia głosowa [battle_dead_11015_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_dead_11015_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Kwestia głosowa [battle_dead_11015_1] (Death)] 덧없는 삶… 예정된 죽음이라지만… 별을 잇지 못함이 서글플… 따름.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_dead_11015_1].dlg
   limit: do 150 znaków
   EN: A life so fleeting, a death meant to be... But this failure to inherit the name of a Star... is my woeful regret.
   PL: Ulotne życie… śmierć zapisana z góry… a jednak smutno mi jedynie… że nie przejmę imienia Gwiazdy.
200. [Kwestia głosowa [choice_success_p_11015_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=choice_success_p_11015_2].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [Kwestia głosowa [choice_success_p_11015_2] (Check Passed)] 주인께선 아직도 소생을 이런 허접한 일에나…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=choice_success_p_11015_2].dlg
   limit: do 120 znaków
   EN: Such trifling matters does my master entrust me with...
   PL: Moja pani wciąż powierza mi tylko takie błahostki…
202. [Kwestia głosowa [choice_fail_n_11015_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=choice_fail_n_11015_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
203. [Kwestia głosowa [choice_fail_n_11015_1] (Check Failed)] 아직 소지의 자격을 얻지 못함에는… 이유가 있는 법이겠지요…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=choice_fail_n_11015_1].dlg
   limit: do 130 znaków
   EN: No outcome is without reason... This must be why I am yet unworthy of standing as one of The Pinky.
   PL: Skoro wciąż nie zasłużyłem na miano Małego Palca… musi być ku temu powód…
204. [Kwestia głosowa [battle_clear_11015_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_clear_11015_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Kwestia głosowa [battle_clear_11015_1] (Victory Cry)] 조금… 모자랐군요. 괜찮습니다. 결국 이번 생에 별의 이름을 얻진 못하더라도, 이리 주인님의 자취를 따라가는 것만으로 스스로를 단조할 수 있을테니.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_clear_11015_1].dlg
   limit: do 280 znaków
   EN: My endeavors were rather... wanting, but I shall not be dismayed. Though I may fail to inherit the name of a Star in this life, following in my master's footsteps shall sharpen and temper this insignificant self of mine.
   PL: Zabrakło… odrobiny. Nic nie szkodzi. Nawet jeśli w tym życiu nie zdobędę imienia Gwiazdy, samo podążanie śladami mojej pani pozwoli mi wykuć samego siebie.
206. [Kwestia głosowa [battle_clear_ex_11015_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_clear_ex_11015_1].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
207. [Kwestia głosowa [battle_clear_ex_11015_1] (Extra Conditions Fulfilled)] 시연은, 어떠셨나요. 소생은 나름의 소득을 얻었다고 생각합니다만. 이들의 수급을 들고 돌아가, 주인님을 뵌다면… 어쩌면 이번에야말로 지혜성의 이름을 입에 올리실지도… 모르겠군요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_clear_ex_11015_1].dlg
   limit: do 360 znaków
   EN: How did you find the demonstration? My humble self is inclined to believe that I have gained something of value. Should I return bearing the heads of these fallen foes... Then perhaps, this time, my master might speak of the name Dihui Star... and how I am growing to deserve it.
   PL: Jak się podobał pokaz? Ja, nędzny, sądzę, że coś na nim zyskałem. Jeśli wrócę z ich głowami i stanę przed moją panią… może tym razem wymówi imię Gwiazdy Mądrości Ziemi… kto wie.
208. [Kwestia głosowa [battle_defeat_11015_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_defeat_11015_1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Kwestia głosowa [battle_defeat_11015_1] (Defeat Wail)] 소생의 쓸모는… 여기까지였나 봅니다. 여전히 무르고 무딘 검… 여린 그분을 보필하는 것도, 검의 극한에 닿는 것도 전부 이도저도 아니게 되었을 뿐…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_KumoPinky_11015.json :: dataList[id=battle_defeat_11015_1].dlg
   limit: do 340 znaków
   EN: It seems my lowly self's usefulness... has run its course here. This sword of mine is still soft and dull—unable to safeguard the fragile, delicate master I serve, nor attain the uttermost height of the Way of the Blade. In the end, I have achieved nothing of worth...
   PL: Moja przydatność… najwyraźniej skończyła się tutaj. Wciąż miękki i tępy miecz… ni służba mojej wątłej pani, ni szczyt sztuki miecza… wszystko zostało w pół drogi…

## [000] Haute Couture:: The Crimson God of Le Rouge — Sinclair — 오트쿠튀르:: 르루주 붉은 신
- ID Tożsamości: `11016` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 8 · HP bazowe: 77 · szybkość: 3–6 / 4–6 / 4–7 / 4–7
- odporności: Slash ×1 (Normal), Penetrate ×0,5 (Endured), Hit ×2 (Fatal) · słowa kluczowe: Charge, Bleed

210. [Karta Tożsamości — tytuł] 오트쿠튀르::\n르루주 붉은 신
   źródło: Personalities.json :: dataList[id=11016].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haute Couture::\nThe Crimson\nGod of Le Rouge
   PL: Haute Couture::\nSzkarłatny Bóg Le Rouge
211. [Karta Tożsamości — nazwa] 싱클레어
   źródło: Personalities.json :: dataList[id=11016].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Karta Tożsamości — nazwa z tytułem] 싱클레어
   źródło: Personalities.json :: dataList[id=11016].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [Karta Tożsamości — opis] 싱클레어의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=11016].desc
   limit: do 120 znaków
   EN: Sinclair’s 16th Identity
   PL: Szesnasta Tożsamość Sinclaira
214. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 라 퓔시옹(la pulsion)
   źródło: Skills_personality-10.json :: dataList[id=1101601].levelList[level=1].name ; dataList[id=1101601].levelList[level=2].name ; dataList[id=1101601].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Penetrate · moc bazowa: 5 · monety: 1 (+6)
   limit: do 40 znaków
   EN: La Pulsion
   PL: La Pulsion
215. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [CantChangeTarget]\n[SupportAlly]\n\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수 5 증가\n- 대상이 아군이면, 자신의 [ChargeRougeAlly] 횟수 5 추가 증가
   źródło: Skills_personality-10.json :: dataList[id=1101601].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [SupportAlly], [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [CantChangeTarget]\n[SupportAlly]\n\n[WhenUse] Gain +5 [ChargeRougeAlly] Count\n- If target is an ally, gain an additional +5 [ChargeRougeAlly] Count
   PL: [CantChangeTarget]\n[SupportAlly]\n\n[WhenUse] Zyskuje: [ChargeRougeAlly] (licznik +5)\n- Jeśli cel to sojusznik, dodatkowo zyskuje: [ChargeRougeAlly] (licznik +5)
216. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 1, efekt 1 — opis] [EndCoin] 대상이 아군이면, 아래 효과 발동 (턴당 2회)\n- 대상의 최대 체력의 10%만큼 체력 회복\n· 대상이 르루주 소속이면, 대신 대상의 최대 체력의 20%만큼 체력을 소모하고 [ResultEnhancement] 2 부여\n- 대상의 정신력을 10만큼 회복\n· 정신력이 최대면, 대신 대상의 [Charge] 횟수 4 증가
   źródło: Skills_personality-10.json :: dataList[id=1101601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1101601].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [EndCoin], [ResultEnhancement], [Charge]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [ResultEnhancement] = 위력 증가 / Power Up; [Charge] = 충전 / Charge
   EN: [EndCoin] If target is an ally, apply the following effects (2 times per turn):\n- Target heals 10% HP\n  · If target is a "Le Rouge" ally, consume 20% of its max HP and apply 2 [ResultEnhancement] instead\n- Target heals 10 SP\n  · If target is at max SP, apply +4 [Charge] Count instead
   PL: [EndCoin] Jeśli cel to sojusznik, działają poniższe efekty (2 razy na turę)\n- Cel odzyskuje HP równe 10% swoich maks. HP\n· Jeśli cel należy do Le Rouge, zamiast tego zabiera mu HP równe 20% jego maks. HP i nakłada: [ResultEnhancement] 2\n- Cel odzyskuje 10 pkt Poczytalności\n· Przy maks. Poczytalności zamiast tego [Charge] celu: licznik +4
217. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] 대상의 [Laceration] 4당, 합 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수 5 증가\n- 대상이 아군이면, 자신의 [ChargeRougeAlly] 횟수 5 추가 증가
   źródło: Skills_personality-10.json :: dataList[id=1101601].levelList[level=2].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantChangeTarget], [SupportAlly], [WhenUse], [Laceration], [ChargeRougeAlly]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] Clash Power +1 for every 4 [Laceration] on target (max 2)</style>\n[WhenUse] Gain +5 [ChargeRougeAlly] Count\n- If target is an ally, gain an additional +5 [ChargeRougeAlly] Count
   PL: [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] Za każde 4 pkt efektu [Laceration] celu: siła starcia +1 (maks. 2)</style>\n[WhenUse] Zyskuje: [ChargeRougeAlly] (licznik +5)\n- Jeśli cel to sojusznik, dodatkowo zyskuje: [ChargeRougeAlly] (licznik +5)
218. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] (자신의 [ChargeRougeAlly] 위력 - 1)만큼 가중치 증가 (최대 2)\n- 서브 타겟은 르루주 소속 아군 우선, 체력 비율이 낮은 순으로 지정</style>\n\n[WhenUse] 대상의 [Laceration] 4당, 합 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수 5 증가\n- 대상이 아군이면, 자신의 [ChargeRougeAlly] 횟수 5 추가 증가
   źródło: Skills_personality-10.json :: dataList[id=1101601].levelList[level=4].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantChangeTarget], [SupportAlly], [WhenUse], [ChargeRougeAlly], [Laceration]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation; [Laceration] = 출혈 / Bleed
   EN: [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] Gain +([ChargeRougeAlly] Potency on self - 1) Atk Weight (max 2)\n- Prioritize "Le Rouge" allies as sub-targets; selected in ascending order of HP percentage</style>\n\n[WhenUse] Clash Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] Gain +5 [ChargeRougeAlly] Count\n- If target is an ally, gain an additional +5 [ChargeRougeAlly] Count
   PL: [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] Waga ataku rośnie o (moc efektu [ChargeRougeAlly] na sobie - 1) (maks. 2)\n- Cele poboczne: najpierw sojusznicy z Le Rouge, według najniższego procentu HP</style>\n\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: siła starcia +1 (maks. 2)\n[WhenUse] Zyskuje: [ChargeRougeAlly] (licznik +5)\n- Jeśli cel to sojusznik, dodatkowo zyskuje: [ChargeRougeAlly] (licznik +5)
219. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [EndCoin] 대상이 아군이면, 아래 효과 발동 (턴당 2회)\n<style="highlight">- 대상의 최대 체력의 (10 + 자신의 [ChargeRougeAlly] 위력)%만큼 체력 회복 (최대 15%)</style>\n· 대상이 르루주 소속이면, 대신 대상의 최대 체력의 20%만큼 체력을 소모하고 [ResultEnhancement] 2 부여\n<style="highlight">- 대상의 정신력을 (10 + 자신의 [ChargeRougeAlly] 위력)만큼 회복 (최대 15)</style>\n· 정신력이 최대면, 대신 대상의 [Charge] 횟수 4 증가
   źródło: Skills_personality-10.json :: dataList[id=1101601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [EndCoin], [ChargeRougeAlly], [ResultEnhancement], [Charge]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [ChargeRougeAlly] = 맥동 / Pulsation; [ResultEnhancement] = 위력 증가 / Power Up; [Charge] = 충전 / Charge
   EN: [EndCoin] If target is an ally, apply the following effects (2 times per turn):\n- Target heals <style="highlight">(10 + [ChargeRougeAlly] Potency on self)% HP (max 15%)</style>\n  · If target is a "Le Rouge" ally, consume 20% of its max HP and apply 2 [ResultEnhancement] instead\n- Target heals <style="highlight">(10 + [ChargeRougeAlly] Potency on self) SP (max 15)</style>\n  · If target is at max SP, apply +4 [Charge] Count instead
   PL: [EndCoin] Jeśli cel to sojusznik, działają poniższe efekty (2 razy na turę)\n<style="highlight">- Cel odzyskuje HP równe (10 + moc efektu [ChargeRougeAlly] na sobie)% swoich maks. HP (maks. 15%)</style>\n· Jeśli cel należy do Le Rouge, zamiast tego zabiera mu HP równe 20% jego maks. HP i nakłada: [ResultEnhancement] 2\n<style="highlight">- Cel odzyskuje pkt Poczytalności w liczbie (10 + moc efektu [ChargeRougeAlly] na sobie) (maks. 15)</style>\n· Przy maks. Poczytalności zamiast tego [Charge] celu: licznik +4
220. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 라페티(l'appétit)
   źródło: Skills_personality-10.json :: dataList[id=1101602].levelList[level=1].name ; dataList[id=1101602].levelList[level=2].name ; dataList[id=1101602].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Penetrate · moc bazowa: 4 · monety: 2 (+5)
   limit: do 40 znaków
   EN: L'Appétit
   PL: L'Appétit
221. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [CantChangeTarget]\n[SupportAlly]\n\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수 3 증가\n[WhenUse] 대상이 아군이면, 1코인 효과만 발동한 뒤 스킬 종료
   źródło: Skills_personality-10.json :: dataList[id=1101602].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [SupportAlly], [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [CantChangeTarget]\n[SupportAlly]\n\n[WhenUse] Gain +3 [ChargeRougeAlly] Count\n[WhenUse] If target is an ally, end Skill after activating Coin 1 effects
   PL: [CantChangeTarget]\n[SupportAlly]\n\n[WhenUse] Zyskuje: [ChargeRougeAlly] (licznik +3)\n[WhenUse] Jeśli cel to sojusznik, działa tylko efekt 1. monety i umiejętność się kończy
222. [Umiejętność 2 (×2) (ulepszenia 1–2) — moneta 1, efekt 1 — opis] [EndCoin] 대상이 아군이면, 아래 효과 발동\n- [BuffetThirst] 1 부여\n- 대상이 [PersonalityCharge]이면, [Charge] 횟수 4 부여\n- 대상이 르루주 소속이면, 대상의 최대 체력의 10%만큼 체력을 소모하고 [AttackUp] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101602].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1101602].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [EndCoin], [BuffetThirst], [PersonalityCharge], [Charge], [AttackUp]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [BuffetThirst] = 절박한 허기 / Desperate Hunger; [PersonalityCharge] = 충전 인격 / Charge Identity; [Charge] = 충전 / Charge; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [EndCoin] If target is an ally, apply the following effects:\n- Apply 1 [BuffetThirst]\n- If target is a [PersonalityCharge], apply +4 [Charge] Count\n- If target is a "Le Rouge" ally, consume 10% of its max HP and apply 2 [AttackUp]
   PL: [EndCoin] Jeśli cel to sojusznik, działają poniższe efekty\n- Nakłada: [BuffetThirst] 1\n- Jeśli cel to [PersonalityCharge], nakłada: [Charge] (licznik +4)\n- Jeśli cel należy do Le Rouge, zabiera mu HP równe 10% jego maks. HP i nakłada: [AttackUp] 2
223. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-10.json :: dataList[id=1101602].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1101602].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1101602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] 자신의 [ChargeRougeAlly] 횟수 3당, 합 위력 +1 (최대 3)</style>\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수 3 증가\n[WhenUse] 대상이 아군이면, 1코인 효과만 발동한 뒤 스킬 종료
   źródło: Skills_personality-10.json :: dataList[id=1101602].levelList[level=2].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantChangeTarget], [SupportAlly], [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] Clash Power +1 for every 3 [ChargeRougeAlly] Count on self (max 3)</style>\n[WhenUse] Gain +3 [ChargeRougeAlly] Count\n[WhenUse] If target is an ally, end Skill after activating Coin 1 effects
   PL: [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] Za każde 3 pkt licznika efektu [ChargeRougeAlly] na sobie: siła starcia +1 (maks. 3)</style>\n[WhenUse] Zyskuje: [ChargeRougeAlly] (licznik +3)\n[WhenUse] Jeśli cel to sojusznik, działa tylko efekt 1. monety i umiejętność się kończy
225. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] 자신의 [ChargeRougeAlly] 위력 2당, 가중치 +1 (최대 2)\n- 서브 타겟은 르루주 소속 아군 우선, 체력 비율이 높은 순으로 지정</style>\n\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수 3당, 합 위력 +1 (최대 3)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수 3 증가\n[WhenUse] 대상이 아군이면, 1코인 효과만 발동한 뒤 스킬 종료
   źródło: Skills_personality-10.json :: dataList[id=1101602].levelList[level=4].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantChangeTarget], [SupportAlly], [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] Gain +1 Atk Weight for every 2 [ChargeRougeAlly] Potency on self (max 2)\n- Prioritize "Le Rouge" allies as sub-targets; selected in descending order of HP percentage</style>\n\n[WhenUse] Clash Power +1 for every 3 [ChargeRougeAlly] Count on self (max 3)\n[WhenUse] Gain +3 [ChargeRougeAlly] Count\n[WhenUse] If target is an ally, end Skill after activating Coin 1 effects
   PL: [CantChangeTarget]\n[SupportAlly]\n\n<style="highlight">[WhenUse] Za każde 2 pkt mocy efektu [ChargeRougeAlly] na sobie: waga ataku +1 (maks. 2)\n- Cele poboczne: najpierw sojusznicy z Le Rouge, według najwyższego procentu HP</style>\n\n[WhenUse] Za każde 3 pkt licznika efektu [ChargeRougeAlly] na sobie: siła starcia +1 (maks. 3)\n[WhenUse] Zyskuje: [ChargeRougeAlly] (licznik +3)\n[WhenUse] Jeśli cel to sojusznik, działa tylko efekt 1. monety i umiejętność się kończy
226. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [EndCoin] 대상이 아군이면, 아래 효과 발동\n<style="highlight">- [ParryingResultUp] 1, [BuffetThirst] 1 부여</style>\n- 대상이 [PersonalityCharge]이면, [Charge] 횟수 4 부여\n- 대상이 르루주 소속이면, 대상의 최대 체력의 10%만큼 체력을 소모하고 [AttackUp] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [EndCoin], [ParryingResultUp], [BuffetThirst], [PersonalityCharge], [Charge], [AttackUp]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [BuffetThirst] = 절박한 허기 / Desperate Hunger; [PersonalityCharge] = 충전 인격 / Charge Identity; [Charge] = 충전 / Charge; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: [EndCoin] If target is an ally, apply the following effects:\n- Apply <style="highlight">1 [ParryingResultUp] and</style> 1 [BuffetThirst]\n- If target is a [PersonalityCharge], apply +4 [Charge] Count\n- If target is a "Le Rouge" ally, consume 10% of its max HP and apply 2 [AttackUp]
   PL: [EndCoin] Jeśli cel to sojusznik, działają poniższe efekty\n<style="highlight">- Nakłada: [ParryingResultUp] 1, [BuffetThirst] 1</style>\n- Jeśli cel to [PersonalityCharge], nakłada: [Charge] (licznik +4)\n- Jeśli cel należy do Le Rouge, zabiera mu HP równe 10% jego maks. HP i nakłada: [AttackUp] 2
227. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 르 바템 루주(le baptême rouge)
   źródło: Skills_personality-10.json :: dataList[id=1101603].levelList[level=3].name ; dataList[id=1101603].levelList[level=4].name
   kontekst: grzech: Lust · typ: Penetrate · moc bazowa: 5 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Le Baptême rouge
   PL: Le Baptême rouge
228. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [StartBattle] 자신을 제외한 아군 2명의 체력을 각 대상의 최대 체력의 15%만큼 소모하고 [AttackUp] 3 부여\n- 체력이 50% 이상인 아군 중 현재 체력이 높은 순으로 지정\n- 르루주 소속 아군은 현재 체력이 2 이상이면, 체력에 관계 없이 우선 지정. 대신 최대 체력의 25%만큼 체력을 소모하고 [Enhancement] 1 추가 부여\n\n[WhenUse] 자신의 [ChargeRougeAlly] 위력이 3 이상이면, 코인 위력 +1\n\n[WhenUse] 자신이 [BuffetSinclair] 상태면, 모든 코인이 [SuperCoin]으로 변경됨\n- 자신의 [ChargeRougeAlly] 횟수가 10 이상이면, 최대 10 소모하고 가중치 +2, 코인 위력 +1
   źródło: Skills_personality-10.json :: dataList[id=1101603].levelList[level=3].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [AttackUp], [Enhancement], [WhenUse], [ChargeRougeAlly], [BuffetSinclair], [SuperCoin]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Enhancement] = 공격 위력 증가 / Attack Power Up; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [StartBattle] Consume 15% of their max HP on 2 other allies and apply 3 [AttackUp]\n- Selected in descending order of current HP among allies that have 50%+ HP\n- "Le Rouge" allies:\n  · Prioritized regardless of their HP as long as they have 2+ HP\n  · Consume 25% HP instead of 15%; additionally apply 1 [Enhancement]\n\n[WhenUse] At 3+ [ChargeRougeAlly] Potency, Coin Power +1\n\n[WhenUse] When in [BuffetSinclair] state, convert all Coins to [SuperCoin]s\n- At 10+ [ChargeRougeAlly] Count, consume up to 10 [ChargeRougeAlly] Count to gain +2 Atk Weight and Coin Power +1
   PL: [StartBattle] Zabiera 2 innym sojusznikom HP równe 15% maks. HP każdego z nich i nakłada: [AttackUp] 3\n- Wybiera sojuszników z co najmniej 50% HP, według najwyższego aktualnego HP\n- Sojusznicy z Le Rouge z co najmniej 2 pkt HP mają pierwszeństwo bez względu na HP; zamiast tego zabiera im HP równe 25% maks. HP i dodatkowo nakłada: [Enhancement] 1\n\n[WhenUse] Jeśli moc efektu [ChargeRougeAlly] na sobie wynosi co najmniej 3: moc monety +1\n\n[WhenUse] Jeśli ma efekt [BuffetSinclair], wszystkie monety zmieniają się: [SuperCoin]\n- Jeśli [ChargeRougeAlly] na sobie ma licznik co najmniej 10: zużywa do 10 pkt tego licznika, waga ataku +2, moc monety +1
229. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-10.json :: dataList[id=1101603].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-10.json :: dataList[id=1101603].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101603].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1101603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +3)
232. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [StartBattle] 자신을 제외한 아군 2명의 체력을 각 대상의 최대 체력의 15%만큼 소모하고 [AttackUp] 3 부여\n- 체력이 50% 이상인 아군 중 현재 체력이 높은 순으로 지정\n- 르루주 소속 아군은 현재 체력이 2 이상이면, 체력에 관계 없이 우선 지정. 대신 최대 체력의 25%만큼 체력을 소모하고 [Enhancement] 1 추가 부여\n\n<style="highlight">[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeRougeAlly] 위력이 3 이상이면, 코인 위력 +1\n\n[WhenUse] 자신이 [BuffetSinclair] 상태면, 모든 코인이 [SuperCoin]으로 변경됨\n- 자신의 [ChargeRougeAlly] 횟수가 10 이상이면, 최대 10 소모하고 가중치 +2, 코인 위력 +1\n<style="highlight">[WhenUse] 이 스킬의 공격 가중치보다 낮은 공격 대상 1당 피해량 +50% (집중 전투의 경우, 부위로 판정)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101603].levelList[level=4].desc
   limit: do 950 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [AttackUp], [Enhancement], [WhenUse], [Laceration], [ChargeRougeAlly], [BuffetSinclair], [SuperCoin]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Enhancement] = 공격 위력 증가 / Attack Power Up; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRougeAlly] = 맥동 / Pulsation; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [StartBattle] Consume 15% of their max HP on 2 other allies and apply 3 [AttackUp]\n- Selected in descending order of current HP among allies that have 50%+ HP\n- "Le Rouge" allies:\n  · Prioritized regardless of their HP as long as they have 2+ HP\n  · Consume 25% HP instead of 15%; additionally apply 1 [Enhancement]\n\n<style="highlight">[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)</style>\n[WhenUse] At 3+ [ChargeRougeAlly] Potency, Coin Power +1\n\n[WhenUse] When in [BuffetSinclair] state, convert all Coins to [SuperCoin]s\n- At 10+ [ChargeRougeAlly] Count, consume up to 10 [ChargeRougeAlly] Count to gain +2 Atk Weight and Coin Power +1\n<style="highlight">[WhenUse] Deal +50% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)</style>
   PL: [StartBattle] Zabiera 2 innym sojusznikom HP równe 15% maks. HP każdego z nich i nakłada: [AttackUp] 3\n- Wybiera sojuszników z co najmniej 50% HP, według najwyższego aktualnego HP\n- Sojusznicy z Le Rouge z co najmniej 2 pkt HP mają pierwszeństwo bez względu na HP; zamiast tego zabiera im HP równe 25% maks. HP i dodatkowo nakłada: [Enhancement] 1\n\n<style="highlight">[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)</style>\n[WhenUse] Jeśli moc efektu [ChargeRougeAlly] na sobie wynosi co najmniej 3: moc monety +1\n\n[WhenUse] Jeśli ma efekt [BuffetSinclair], wszystkie monety zmieniają się: [SuperCoin]\n- Jeśli [ChargeRougeAlly] na sobie ma licznik co najmniej 10: zużywa do 10 pkt tego licznika, waga ataku +2, moc monety +1\n<style="highlight">[WhenUse] Obrażenia +50% za każdy cel ataku poniżej wagi ataku tej umiejętności (w skupionej walce liczone wg części)</style>
233. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [HungrySinclair] 3 얻음</style>
   źródło: Skills_personality-10.json :: dataList[id=1101603].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [HungrySinclair]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [HungrySinclair] = 끊임없는 허기 / Relentless Hunger
   EN: <style="highlight">[OnSucceedAttack] Gain 3 [HungrySinclair]</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje: [HungrySinclair] 3</style>
234. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [HungrySinclair] 3 얻음</style>
   źródło: Skills_personality-10.json :: dataList[id=1101603].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [HungrySinclair] 3 얻음</style>
   źródło: Skills_personality-10.json :: dataList[id=1101603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — nazwa] 주 부제드(je vous aide)
   źródło: Skills_personality-10.json :: dataList[id=1101605].levelList[level=1].name ; dataList[id=1101605].levelList[level=2].name ; dataList[id=1101605].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 5 · monety: 1 (+6)
   limit: do 40 znaków
   EN: Je vous aide
   PL: Je vous aide
237. [Umiejętność 4 (×0) (ulepszenie 1) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음\n\n자신이 [BuffetSinclair] 상태이면, 피해량 +50%\n[WhenUse] [HungrySinclair] 5 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101605].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [BuffetSinclair], [WhenUse], [HungrySinclair]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [WhenUse] = [사용시] / [On Use]; [HungrySinclair] = 끊임없는 허기 / Relentless Hunger
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills\n\nWhen in [BuffetSinclair] state, deal +50% damage\n[WhenUse] Gain 5 [HungrySinclair]
   PL: [CantDuel]\nTa umiejętność nie aktywuje umiejętności obronnych\n\nJeśli ma efekt [BuffetSinclair]: obrażenia +50%\n[WhenUse] Zyskuje: [HungrySinclair] 5
238. [Umiejętność 4 (×0) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-10.json :: dataList[id=1101605].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1101605].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1101605].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
239. [Umiejętność 4 (×0) (ulepszenie 2) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음\n\n자신이 [BuffetSinclair] 상태이면, 피해량 +50%\n<style="highlight">[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 4)</style>\n[WhenUse] [HungrySinclair] 5 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101605].levelList[level=2].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [BuffetSinclair], [WhenUse], [Laceration], [HungrySinclair]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [HungrySinclair] = 끊임없는 허기 / Relentless Hunger
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills\n\nWhen in [BuffetSinclair] state, deal +50% damage\n<style="highlight">[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 4)</style>\n[WhenUse] Gain 5 [HungrySinclair]
   PL: [CantDuel]\nTa umiejętność nie aktywuje umiejętności obronnych\n\nJeśli ma efekt [BuffetSinclair]: obrażenia +50%\n<style="highlight">[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 4)</style>\n[WhenUse] Zyskuje: [HungrySinclair] 5
240. [Umiejętność 4 (×0) (ulepszenie 4) — opis] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음\n\n자신이 [BuffetSinclair] 상태이면, 피해량 +50%\n<style="highlight">대상의 잃은 체력 1%당 피해량 +5% (최대 100%)</style>\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 4)\n[WhenUse] [HungrySinclair] 5 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101605].levelList[level=4].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [BuffetSinclair], [WhenUse], [Laceration], [HungrySinclair]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [HungrySinclair] = 끊임없는 허기 / Relentless Hunger
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills\n\nWhen in [BuffetSinclair] state, deal +50% damage\n<style="highlight">Deal +5% damage for every 1% missing HP on target (max 100%)</style>\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 4)\n[WhenUse] Gain 5 [HungrySinclair]
   PL: [CantDuel]\nTa umiejętność nie aktywuje umiejętności obronnych\n\nJeśli ma efekt [BuffetSinclair]: obrażenia +50%\n<style="highlight">Obrażenia +5% za każdy 1% utraconego HP celu (maks. 100%)</style>\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 4)\n[WhenUse] Zyskuje: [HungrySinclair] 5
241. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [ScarletTakeDamageUp] 1 부여 (턴당 1회)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101605].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [ScarletTakeDamageUp] (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [ScarletTakeDamageUp] 1 (1 raz na turę)</style>
242. [Umiejętność 5 (×0) (ulepszenia 3–4) — nazwa] 주 멕스퓔스(je m'expulse)
   źródło: Skills_personality-10.json :: dataList[id=1101606].levelList[level=3].name ; dataList[id=1101606].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Penetrate · moc bazowa: 3 · monety: 3 (+3)
   limit: do 40 znaków
   EN: Je m'expulse
   PL: Je m'expulse
243. [Umiejętność 5 (×0) (ulepszenie 3) — opis] [TransformSinclair] 전용 스킬\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101606].levelList[level=3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [TransformSinclair], [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [TransformSinclair] = 고귀한 품격 / Noble Dignity; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [TransformSinclair] exclusive Skill\n[WhenUse] Gain +3 [ChargeRougeAlly] Count
   PL: Umiejętność tylko dla efektu [TransformSinclair]\n[WhenUse] Zyskuje: [ChargeRougeAlly] (licznik +3)
244. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-10.json :: dataList[id=1101606].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101606].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 238 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
245. [Umiejętność 5 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101606].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101606].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
246. [Umiejętność 5 (×0) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [BoneNailSinclair] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101606].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNailSinclair]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNailSinclair] = 라브젝트(l'abject) / L'Abject
   EN: [OnSucceedAttack] Inflict 1 [BoneNailSinclair]
   PL: [OnSucceedAttack] Nakłada: [BoneNailSinclair] 1
247. [Umiejętność 5 (×0) (ulepszenie 4) — opis] [TransformSinclair] 전용 스킬\n<style="highlight">[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101606].levelList[level=4].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [TransformSinclair], [WhenUse], [Laceration], [ChargeRougeAlly]
   znaczenie tagów: [TransformSinclair] = 고귀한 품격 / Noble Dignity; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [TransformSinclair] exclusive Skill\n<style="highlight">[WhenUse] If target has 6+ [Laceration], Coin Power +1</style>\n[WhenUse] Gain +3 [ChargeRougeAlly] Count
   PL: Umiejętność tylko dla efektu [TransformSinclair]\n<style="highlight">[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Zyskuje: [ChargeRougeAlly] (licznik +3)
248. [Umiejętność 5 (×0) (ulepszenie 4) — moneta 3, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [BoneNailSinclair] 2 부여</style>
   źródło: Skills_personality-10.json :: dataList[id=1101606].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BoneNailSinclair]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNailSinclair] = 라브젝트(l'abject) / L'Abject
   EN: <style="highlight">[OnSucceedAttack] Inflict 2 [BoneNailSinclair]</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [BoneNailSinclair] 2</style>
249. [Umiejętność 6 (×0) (ulepszenia 3–4) — nazwa] 주 마브젝트(je m'abjecte)
   źródło: Skills_personality-10.json :: dataList[id=1101607].levelList[level=3].name ; dataList[id=1101607].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Penetrate · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Je m'abjecte
   PL: Je m'abjecte
250. [Umiejętność 6 (×0) (ulepszenie 3) — opis] [TransformSinclair] 전용 스킬\n[WhenUse] 자신의 [ChargeRougeAlly] 위력이 3 이상이면, 코인 위력 +1\n\n[BeforeAttack] 자신을 제외한 아군 2명의 체력을 각 대상의 최대 체력의 15%만큼 소모\n- 르루주 소속 아군 우선, 현재 체력이 높은 순으로 지정\n- 체력을 소모한 아군 1명당 가하는 피해량 +15%
   źródło: Skills_personality-10.json :: dataList[id=1101607].levelList[level=3].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [TransformSinclair], [WhenUse], [ChargeRougeAlly], [BeforeAttack]
   znaczenie tagów: [TransformSinclair] = 고귀한 품격 / Noble Dignity; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [TransformSinclair] exclusive Skill\n[WhenUse] At 3+ [ChargeRougeAlly] Potency, Coin Power +1\n\n[BeforeAttack] Consume 15% of their max HP on 2 other allies\n- Prioritize "Le Rouge" allies; selected in descending order of current HP\n- Deal +15% damage for every ally whose HP was consumed
   PL: Umiejętność tylko dla efektu [TransformSinclair]\n[WhenUse] Jeśli moc efektu [ChargeRougeAlly] na sobie wynosi co najmniej 3: moc monety +1\n\n[BeforeAttack] Zabiera 2 innym sojusznikom HP równe 15% maks. HP każdego z nich\n- Najpierw sojusznicy z Le Rouge, według najwyższego aktualnego HP\n- Za każdego sojusznika, któremu zabrano HP: zadawane obrażenia +15%
251. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-10.json :: dataList[id=1101607].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101607].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 238 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BoneNailSinclair] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101607].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1101607].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNailSinclair]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNailSinclair] = 라브젝트(l'abject) / L'Abject
   EN: [OnSucceedAttack] Inflict 2 [BoneNailSinclair]
   PL: [OnSucceedAttack] Nakłada: [BoneNailSinclair] 2
253. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101607].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101607].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [BoneNailSinclair] 1 부여\n- 자신이 [BuffetSinclair] 상태이면, 대신 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101607].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1101607].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [BoneNailSinclair], [BuffetSinclair]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNailSinclair] = 라브젝트(l'abject) / L'Abject; [BuffetSinclair] = 폭주 / Uncontrollable Rampage
   EN: [OnSucceedAttack] Inflict 1 [BoneNailSinclair]\n- When in [BuffetSinclair] state, inflict 2 [BoneNailSinclair] instead
   PL: [OnSucceedAttack] Nakłada: [BoneNailSinclair] 1\n- Jeśli ma efekt [BuffetSinclair], zamiast tego nakłada 2
255. [Umiejętność 6 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [ScarletTakeDamageUp] 1 부여 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101607].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1101607].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: [OnSucceedAttack] Inflict 1 [ScarletTakeDamageUp] (once per turn)
   PL: [OnSucceedAttack] Nakłada: [ScarletTakeDamageUp] 1 (1 raz na turę)
256. [Umiejętność 6 (×0) (ulepszenie 4) — opis] [TransformSinclair] 전용 스킬\n<style="highlight">[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [ChargeRougeAlly] 위력이 3 이상이면, 코인 위력 +1\n\n[BeforeAttack] 자신을 제외한 아군 2명의 체력을 각 대상의 최대 체력의 15%만큼 소모\n- 르루주 소속 아군 우선, 현재 체력이 높은 순으로 지정\n- 체력을 소모한 아군 1명당 가하는 피해량 +15%
   źródło: Skills_personality-10.json :: dataList[id=1101607].levelList[level=4].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [TransformSinclair], [WhenUse], [Laceration], [ChargeRougeAlly], [BeforeAttack]
   znaczenie tagów: [TransformSinclair] = 고귀한 품격 / Noble Dignity; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRougeAlly] = 맥동 / Pulsation; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [TransformSinclair] exclusive Skill\n<style="highlight">[WhenUse] If target has 6+ [Laceration], Coin Power +1</style>\n[WhenUse] At 3+ [ChargeRougeAlly] Potency, Coin Power +1\n\n[BeforeAttack] Consume 15% of their max HP on 2 other allies\n- Prioritize "Le Rouge" allies; selected in descending order of current HP\n- Deal +15% damage for every ally whose HP was consumed
   PL: Umiejętność tylko dla efektu [TransformSinclair]\n<style="highlight">[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Jeśli moc efektu [ChargeRougeAlly] na sobie wynosi co najmniej 3: moc monety +1\n\n[BeforeAttack] Zabiera 2 innym sojusznikom HP równe 15% maks. HP każdego z nich\n- Najpierw sojusznicy z Le Rouge, według najwyższego aktualnego HP\n- Za każdego sojusznika, któremu zabrano HP: zadawane obrażenia +15%
257. [Umiejętność 7 (×0) (ulepszenia 3–4) — nazwa] 라 드망드(la demande)
   źródło: Skills_personality-10.json :: dataList[id=1101608].levelList[level=3].name ; dataList[id=1101608].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 5 · monety: 2 (+5)
   limit: do 40 znaków
   EN: La Demande
   PL: La Demande
258. [Umiejętność 7 (×0) (ulepszenie 3) — opis] [CantDuel]\n[TransformSinclair] 전용 스킬\n이 스킬은 수비 스킬을 발동시키지 않음\n\n대상의 [Laceration] 3당, 피해량 +5% (최대 30%)
   źródło: Skills_personality-10.json :: dataList[id=1101608].levelList[level=3].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [TransformSinclair], [Laceration]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [TransformSinclair] = 고귀한 품격 / Noble Dignity; [Laceration] = 출혈 / Bleed
   EN: [CantDuel]\n[TransformSinclair] exclusive Skill\nThis Skill does not trigger Defense Skills\n\nDeal +5% damage for every 3 [Laceration] on target (max 30%)
   PL: [CantDuel]\nUmiejętność tylko dla efektu [TransformSinclair]\nTa umiejętność nie aktywuje umiejętności obronnych\n\nZa każde 3 pkt efektu [Laceration] celu: obrażenia +5% (maks. 30%)
259. [Umiejętność 7 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-10.json :: dataList[id=1101608].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101608].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Umiejętność 7 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-10.json :: dataList[id=1101608].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101608].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność 7 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [BoneNailSinclair]를 모두 제거하고, 다음 턴에 [ScarletTakeDamageUp] 1 부여 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101608].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNailSinclair], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNailSinclair] = 라브젝트(l'abject) / L'Abject; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: [OnSucceedAttack] Remove all [BoneNailSinclair] on target and inflict 1 [ScarletTakeDamageUp] next turn (once per turn)
   PL: [OnSucceedAttack] Usuwa cały efekt [BoneNailSinclair] celu i nakłada na następną turę: [ScarletTakeDamageUp] 1 (1 raz na turę)
262. [Umiejętność 7 (×0) (ulepszenie 4) — opis] [CantDuel]\n[TransformSinclair] 전용 스킬\n이 스킬은 수비 스킬을 발동시키지 않음\n\n대상의 [Laceration] 3당, 피해량 +5% (최대 30%)\n<style="highlight">[WhenUse] 자신의 [ChargeRougeAlly] 위력이 3 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-10.json :: dataList[id=1101608].levelList[level=4].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [TransformSinclair], [Laceration], [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [TransformSinclair] = 고귀한 품격 / Noble Dignity; [Laceration] = 출혈 / Bleed; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [CantDuel]\n[TransformSinclair] exclusive Skill\nThis Skill does not trigger Defense Skills\n\nDeal +5% damage for every 3 [Laceration] on target (max 30%)\n<style="highlight">[WhenUse] At 3+ [ChargeRougeAlly] Potency, Coin Power +1</style>
   PL: [CantDuel]\nUmiejętność tylko dla efektu [TransformSinclair]\nTa umiejętność nie aktywuje umiejętności obronnych\n\nZa każde 3 pkt efektu [Laceration] celu: obrażenia +5% (maks. 30%)\n<style="highlight">[WhenUse] Jeśli moc efektu [ChargeRougeAlly] na sobie wynosi co najmniej 3: moc monety +1</style>
263. [Umiejętność 7 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [BoneNailSinclair]를 모두 제거하고, 다음 턴에 [ScarletTakeDamageUp] <style="highlight">2</style> 부여 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101608].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BoneNailSinclair], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNailSinclair] = 라브젝트(l'abject) / L'Abject; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: [OnSucceedAttack] Remove all [BoneNailSinclair] on target and inflict <style="highlight">2</style> [ScarletTakeDamageUp] next turn (once per turn)
   PL: [OnSucceedAttack] Usuwa cały efekt [BoneNailSinclair] celu i nakłada na następną turę: [ScarletTakeDamageUp] <style="highlight">2</style> (1 raz na turę)
264. [Umiejętność 8 (×0) (ulepszenia 3–4) — nazwa] 르 망카에트르(le manque-à-être)
   źródło: Skills_personality-10.json :: dataList[id=1101609].levelList[level=3].name ; dataList[id=1101609].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Penetrate · moc bazowa: 7 · monety: 1 (+8)
   limit: do 40 znaków
   EN: Le Manque-à-être
   PL: Le Manque-à-être
265. [Umiejętność 8 (×0) (ulepszenie 3) — opis] [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n이 스킬은 외부 효과로 재사용이 불가능함\n\n[WhenUse] 다음 턴에 [Binding] 5 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101609].levelList[level=3].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [SupportAlly], [WhenUse], [Binding]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality; [WhenUse] = [사용시] / [On Use]; [Binding] = 속박 / Bind
   EN: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\nExternal effects cannot trigger this Skill to be Reused\n\n[WhenUse] Gain 5 [Binding] next turn
   PL: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\nTej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów\n\n[WhenUse] Zyskuje na następną turę: [Binding] 5
266. [Umiejętność 8 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [EndCoin] 대상의 흐트러짐 상태 해제
   źródło: Skills_personality-10.json :: dataList[id=1101609].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101609].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [EndCoin]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]
   EN: [EndCoin] Recover target from Stagger
   PL: [EndCoin] Cel wychodzi z przełamania
267. [Umiejętność 8 (×0) (ulepszenie 4) — opis] [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\n이 스킬은 외부 효과로 재사용이 불가능함
   źródło: Skills_personality-10.json :: dataList[id=1101609].levelList[level=4].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget], [SupportAlly]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [SupportAlly] = 양극성 / Duality
   EN: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\nExternal effects cannot trigger this Skill to be Reused
   PL: [CantDuel]\n[CantChangeTarget]\n[SupportAlly]\nTej umiejętności nie da się ponownie użyć za sprawą zewnętrznych efektów
268. [Umiejętność 8 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">[EndCoin] 대상의 최대 체력의 15%만큼 대상의 체력 회복</style>
   źródło: Skills_personality-10.json :: dataList[id=1101609].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [EndCoin]
   znaczenie tagów: [EndCoin] = [이 코인 공격 종료 시] / [Current Coin Attack End]
   EN: <style="highlight">[EndCoin] Heal target equal to 15% of target's max HP</style>
   PL: <style="highlight">[EndCoin] Cel odzyskuje HP równe 15% swoich maks. HP</style>
269. [Umiejętność 9 (×0) (ulepszenia 3–4) — nazwa] 라 보라시테(la voracité)
   źródło: Skills_personality-10.json :: dataList[id=1101610].levelList[level=3].name ; dataList[id=1101610].levelList[level=4].name
   kontekst: grzech: Lust · typ: Penetrate · moc bazowa: 5 · monety: 4 (+3)
   limit: do 40 znaków
   EN: La Voracité
   PL: La Voracité
270. [Umiejętność 9 (×0) (ulepszenie 3) — opis] [TransformSinclair] 전용 스킬\n턴 시작 시 [HungrySinclair]가 150이면, ‘라 카스트라시옹(la castration)’으로 변경됨 (턴당 1회)\n\n[WhenUse] 자신이 [BuffetSinclair] 상태면, 모든 코인이 [SuperCoin]으로 변경됨\n- 자신의 [ChargeRougeAlly] 횟수가 10 이상이면, 최대 10 소모하고 가중치 +2, 코인 위력 +1\n\n[BeforeAttack] 자신을 제외한 아군 3명의 체력을 각 대상의 최대 체력의 15%만큼 소모\n- 르루주 소속 아군 우선, 현재 체력이 높은 순으로 지정\n- 체력을 소모한 아군 1명당 가하는 피해량 +10%
   źródło: Skills_personality-10.json :: dataList[id=1101610].levelList[level=3].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n, [TransformSinclair], [HungrySinclair], [WhenUse], [BuffetSinclair], [SuperCoin], [ChargeRougeAlly], [BeforeAttack]
   znaczenie tagów: [TransformSinclair] = 고귀한 품격 / Noble Dignity; [HungrySinclair] = 끊임없는 허기 / Relentless Hunger; [WhenUse] = [사용시] / [On Use]; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [ChargeRougeAlly] = 맥동 / Pulsation; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [TransformSinclair] exclusive Skill\nTurn Start: At 150 [HungrySinclair], replace this Skill with "La Castration" (once per turn)\n\n[WhenUse] When in [BuffetSinclair] state, convert all Coins to [SuperCoin]s\n- At 10+ [ChargeRougeAlly] Count, consume up to 10 [ChargeRougeAlly] Count to gain +2 Atk Weight and Coin Power +1\n\n[BeforeAttack] Consume 15% of their max HP on 3 other allies\n- Prioritize "Le Rouge" allies; selected in descending order of current HP\n- Deal +10% damage for every ally whose HP was consumed
   PL: Umiejętność tylko dla efektu [TransformSinclair]\nJeśli na początku tury [HungrySinclair] wynosi 150, zmienia się w ‘La Castration’ (1 raz na turę)\n\n[WhenUse] Jeśli ma efekt [BuffetSinclair], wszystkie monety zmieniają się: [SuperCoin]\n- Jeśli [ChargeRougeAlly] na sobie ma licznik co najmniej 10: zużywa do 10 pkt tego licznika, waga ataku +2, moc monety +1\n\n[BeforeAttack] Zabiera 3 innym sojusznikom HP równe 15% maks. HP każdego z nich\n- Najpierw sojusznicy z Le Rouge, według najwyższego aktualnego HP\n- Za każdego sojusznika, któremu zabrano HP: zadawane obrażenia +10%
271. [Umiejętność 9 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-10.json :: dataList[id=1101610].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101610].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 238 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Umiejętność 9 (×0) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BoneNailSinclair] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101610].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1101610].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
273. [Umiejętność 9 (×0) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] 메인 타겟이면, 이 스킬의 공격 가중치보다 낮은 공격 대상만큼 [BoneNailSinclair] 추가 부여
   źródło: Skills_personality-10.json :: dataList[id=1101610].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1101610].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNailSinclair]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNailSinclair] = 라브젝트(l'abject) / L'Abject
   EN: [OnSucceedAttack] If it is the main target, inflict 1 additional [BoneNailSinclair] for every excess Atk Weight beyond the # of actual targets
   PL: [OnSucceedAttack] Na głównym celu nakłada dodatkowo efekt [BoneNailSinclair] o wartości równej liczbie celów brakujących do wagi ataku tej umiejętności
274. [Umiejętność 9 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101610].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101610].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Umiejętność 9 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101610].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1101610].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Umiejętność 9 (×0) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_personality-10.json :: dataList[id=1101610].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1101610].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Activate [Laceration] on target once. Target loses 1 [Laceration] Count
   PL: [OnSucceedAttack] Wywołuje efekt [Laceration] celu (1 raz). [Laceration] celu: licznik -1
277. [Umiejętność 9 (×0) (ulepszenie 4) — opis] [TransformSinclair] 전용 스킬\n턴 시작 시 [HungrySinclair]가 150이면, ‘라 카스트라시옹(la castration)’으로 변경됨 (턴당 1회)\n\n<style="highlight">[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRougeAlly] 위력이 3 이상이면, 코인 위력 +1</style>\n\n[WhenUse] 자신이 [BuffetSinclair] 상태면, 모든 코인이 [SuperCoin]으로 변경됨\n- 자신의 [ChargeRougeAlly] 횟수가 10 이상이면, 최대 10 소모하고 가중치 +2, 코인 위력 +1\n<style="highlight">[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +50% (집중 전투의 경우, 부위로 판정)</style>\n\n[BeforeAttack] 자신을 제외한 아군 3명의 체력을 각 대상의 최대 체력의 15%만큼 소모\n- 르루주 소속 아군 우선, 현재 체력이 높은 순으로 지정\n- 체력을 소모한 아군 1명당 가하는 피해량 +10%
   źródło: Skills_personality-10.json :: dataList[id=1101610].levelList[level=4].desc
   limit: do 950 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [TransformSinclair], [HungrySinclair], [WhenUse], [Laceration], [ChargeRougeAlly], [BuffetSinclair], [SuperCoin], [BeforeAttack]
   znaczenie tagów: [TransformSinclair] = 고귀한 품격 / Noble Dignity; [HungrySinclair] = 끊임없는 허기 / Relentless Hunger; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRougeAlly] = 맥동 / Pulsation; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [BeforeAttack] = [공격 시작 전] / [Before Attack]
   EN: [TransformSinclair] exclusive Skill\nTurn Start: At 150 [HungrySinclair], replace this Skill with "La Castration" (once per turn)\n\n<style="highlight">[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] At 3+ [ChargeRougeAlly] Potency, Coin Power +1</style>\n\n[WhenUse] When in [BuffetSinclair] state, convert all Coins to [SuperCoin]s\n- At 10+ [ChargeRougeAlly] Count, consume up to 10 [ChargeRougeAlly] Count to gain +2 Atk Weight and Coin Power +1\n<style="highlight">[WhenUse] Deal +50% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)</style>\n\n[BeforeAttack] Consume 15% of their max HP on 3 other allies\n- Prioritize "Le Rouge" allies; selected in descending order of current HP\n- Deal +10% damage for every ally whose HP was consumed
   PL: Umiejętność tylko dla efektu [TransformSinclair]\nJeśli na początku tury [HungrySinclair] wynosi 150, zmienia się w ‘La Castration’ (1 raz na turę)\n\n<style="highlight">[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli moc efektu [ChargeRougeAlly] na sobie wynosi co najmniej 3: moc monety +1</style>\n\n[WhenUse] Jeśli ma efekt [BuffetSinclair], wszystkie monety zmieniają się: [SuperCoin]\n- Jeśli [ChargeRougeAlly] na sobie ma licznik co najmniej 10: zużywa do 10 pkt tego licznika, waga ataku +2, moc monety +1\n<style="highlight">[WhenUse] Obrażenia +50% za każdy cel ataku poniżej wagi ataku tej umiejętności (w skupionej walce liczone wg części)</style>\n\n[BeforeAttack] Zabiera 3 innym sojusznikom HP równe 15% maks. HP każdego z nich\n- Najpierw sojusznicy z Le Rouge, według najwyższego aktualnego HP\n- Za każdego sojusznika, któremu zabrano HP: zadawane obrażenia +10%
278. [Umiejętność 10 (×0) (ulepszenia 3–4) — nazwa] 라 카스트라시옹(la castration)
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].name ; dataList[id=1101611].levelList[level=4].name
   kontekst: grzech: Lust · typ: Penetrate · moc bazowa: 4 · monety: 5 (+3)
   limit: do 40 znaków
   EN: La Castration
   PL: La Castration
279. [Umiejętność 10 (×0) (ulepszenie 3) — opis] [TransformSinclair] 전용 스킬\n[BeforeUse] [HungrySinclair]가 150 미만이면, ‘라 보라시테(la voracité)’로 변경\n\n[StartBattle] 자신을 제외한 르루주 소속 아군 인격의 현재 체력의 50%를 소모하고 [BuffetSinclair] 3 부여\n\n[WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRougeAlly] 위력이 3 이상이면, 코인 위력 +1\n[EndSkill] [HungrySinclair] 모두 소모
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n, [TransformSinclair], [BeforeUse], [HungrySinclair], [StartBattle], [BuffetSinclair], [WhenUse], [Laceration], [ChargeRougeAlly], [EndSkill]
   znaczenie tagów: [TransformSinclair] = 고귀한 품격 / Noble Dignity; [BeforeUse] = [사용전] / [Before Use]; [HungrySinclair] = 끊임없는 허기 / Relentless Hunger; [StartBattle] = [전투 시작시] / [Combat Start]; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRougeAlly] = 맥동 / Pulsation …
   EN: [TransformSinclair] exclusive Skill\n[BeforeUse] At fewer than 150 [HungrySinclair], replace this Skill with "La Voracité"\n\n[StartBattle] Consume HP on all other "Le Rouge" allies equal to 50% of their respective current HP to apply 3 [BuffetSinclair] on them\n\n[WhenUse] Final Power +1 for every 4 [Laceration] on the main target (max 2)\n[WhenUse] At 3+ [ChargeRougeAlly] Potency, Coin Power +1\n[EndSkill] Consume all [HungrySinclair]
   PL: Umiejętność tylko dla efektu [TransformSinclair]\n[BeforeUse] Jeśli [HungrySinclair] wynosi mniej niż 150, zmienia się w ‘La Voracité’\n\n[StartBattle] Zabiera pozostałym sojuszniczym Tożsamościom z Le Rouge po 50% aktualnego HP i nakłada: [BuffetSinclair] 3\n\n[WhenUse] Za każde 4 pkt efektu [Laceration] głównego celu: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli moc efektu [ChargeRougeAlly] na sobie wynosi co najmniej 3: moc monety +1\n[EndSkill] Zużywa w całości: [HungrySinclair]
280. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101611].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
281. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1101611].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 238 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [BoneNailSinclair] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1101611].levelList[level=4].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 메인 타겟이면, 이 스킬의 공격 가중치보다 낮은 공격 대상만큼 [BoneNailSinclair] 추가 부여
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=1101611].levelList[level=4].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101611].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1101611].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1101611].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1101611].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
288. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1101611].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
289. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1101611].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 대상의 [BoneNailSinclair]를 모두 제거하고, 제거한 수치만큼 다음 턴에 [ScarletTakeDamageUp] 부여 (최대 3)
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=1101611].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BoneNailSinclair], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BoneNailSinclair] = 라브젝트(l'abject) / L'Abject; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: [OnSucceedAttack] Remove all [BoneNailSinclair] on target and inflict ([BoneNailSinclair] removed) [ScarletTakeDamageUp] next turn (max 3)
   PL: [OnSucceedAttack] Usuwa cały efekt [BoneNailSinclair] celu i nakłada na następną turę efekt [ScarletTakeDamageUp] o usuniętej wartości (maks. 3)
291. [Umiejętność 10 (×0) (ulepszenia 3–4) — moneta 5, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#4].coindescs[#0].desc ; dataList[id=1101611].levelList[level=4].coinlist[#4].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
292. [Umiejętność 10 (×0) (ulepszenie 3) — moneta 5, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. 대상의 [Laceration] 횟수 1 감소
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=3].coinlist[#4].coindescs[#1].desc
   (powtórzenie elementu 276 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Umiejętność 10 (×0) (ulepszenie 4) — opis] [TransformSinclair] 전용 스킬\n[BeforeUse] [HungrySinclair]가 150 미만이면, ‘라 보라시테(la voracité)’로 변경\n\n[StartBattle] 자신을 제외한 르루주 소속 아군 인격의 현재 체력의 50%를 소모하고 [BuffetSinclair] 3 부여\n\n[WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRougeAlly] 위력이 3 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 자신이 [BuffetSinclair] 상태면, 코인 위력 +1\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +50% (집중 전투의 경우, 부위로 판정)</style>\n\n[EndSkill] [HungrySinclair] 모두 소모
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=4].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [TransformSinclair], [BeforeUse], [HungrySinclair], [StartBattle], [BuffetSinclair], [WhenUse], [Laceration], [ChargeRougeAlly], [EndSkill]
   znaczenie tagów: [TransformSinclair] = 고귀한 품격 / Noble Dignity; [BeforeUse] = [사용전] / [Before Use]; [HungrySinclair] = 끊임없는 허기 / Relentless Hunger; [StartBattle] = [전투 시작시] / [Combat Start]; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRougeAlly] = 맥동 / Pulsation …
   EN: [TransformSinclair] exclusive Skill\n[BeforeUse] At fewer than 150 [HungrySinclair], replace this Skill with "La Voracité"\n\n[StartBattle] Consume HP on all other "Le Rouge" allies equal to 50% of their respective current HP to apply 3 [BuffetSinclair] on them\n\n[WhenUse] Final Power +1 for every 4 [Laceration] on the main target (max 2)\n[WhenUse] At 3+ [ChargeRougeAlly] Potency, Coin Power +1\n<style="highlight">[WhenUse] When in [BuffetSinclair] state, Coin Power +1\n[WhenUse] Deal +50% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)</style>\n\n[EndSkill] Consume all [HungrySinclair]
   PL: Umiejętność tylko dla efektu [TransformSinclair]\n[BeforeUse] Jeśli [HungrySinclair] wynosi mniej niż 150, zmienia się w ‘La Voracité’\n\n[StartBattle] Zabiera pozostałym sojuszniczym Tożsamościom z Le Rouge po 50% aktualnego HP i nakłada: [BuffetSinclair] 3\n\n[WhenUse] Za każde 4 pkt efektu [Laceration] głównego celu: moc końcowa +1 (maks. 2)\n[WhenUse] Jeśli moc efektu [ChargeRougeAlly] na sobie wynosi co najmniej 3: moc monety +1\n<style="highlight">[WhenUse] Jeśli ma efekt [BuffetSinclair]: moc monety +1\n[WhenUse] Obrażenia +50% za każdy cel ataku poniżej wagi ataku tej umiejętności (w skupionej walce liczone wg części)</style>\n\n[EndSkill] Zużywa w całości: [HungrySinclair]
294. [Umiejętność 10 (×0) (ulepszenie 4) — moneta 5, efekt 2 — opis] <style="highlight">[OnStartCoin] 자신의 [ChargeRougeAlly] 횟수를 최대 15 소모하고 가하는 피해량 +(소모한 [ChargeRougeAlly] 횟수 x 3)%</style>
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=4].coinlist[#4].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [ChargeRougeAlly]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: <style="highlight">[OnStartCoin] Consume up to 15 [ChargeRougeAlly] Count on self and deal +([ChargeRougeAlly] Count consumed x 3)% damage</style>
   PL: <style="highlight">[OnStartCoin] Zużywa: [ChargeRougeAlly] (licznik maks. 15), zadawane obrażenia +(zużyty licznik efektu [ChargeRougeAlly] x 3)%</style>
295. [Umiejętność 10 (×0) (ulepszenie 4) — moneta 5, efekt 3 — opis] [OnSucceedAttack] 대상의 [Laceration] 1회 발동. 대상의 [Laceration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101611].levelList[level=4].coinlist[#4].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Activate [Laceration] on target once. Target loses 1 [Laceration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje efekt [Laceration] celu (1 raz). [Laceration] celu: licznik -1<style="highlight"></style>
296. [Obrona (ulepszenia 1,4) — nazwa] 라 퓌트(la fuite)
   źródło: Skills_personality-10.json :: dataList[id=1101604].levelList[level=1].name ; dataList[id=1101604].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: unik · moc bazowa: 3 · monety: 1 (+10)
   limit: do 40 znaków
   EN: La Fuite
   PL: La Fuite
297. [Obrona (ulepszenia 1,4) — opis] [StartBattle] 자신에게 [BuffetSinclair]가 없고 자신의 [ChargeRougeAlly] 횟수가 15 미만이면, 최대 체력의 (15 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 자신의 [ChargeRougeAlly] 횟수를 15로 증가 (턴당 1회)\n\n[OnSucceedEvade] 자신의 [ChargeRougeAlly] 횟수 2 증가 (턴당 2회)
   źródło: Skills_personality-10.json :: dataList[id=1101604].levelList[level=1].desc ; dataList[id=1101604].levelList[level=4].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [BuffetSinclair], [ChargeRougeAlly], [OnSucceedEvade]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [ChargeRougeAlly] = 맥동 / Pulsation; [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [StartBattle] If this unit does not have [BuffetSinclair], and is at fewer than 15 [ChargeRougeAlly] Count, consume (15 - current [ChargeRougeAlly] Count)% HP to raise [ChargeRougeAlly] Count to 15 (once per turn)\n\n[OnSucceedEvade] Gain +2 [ChargeRougeAlly] Count (2 times per turn)
   PL: [StartBattle] Jeśli nie ma efektu [BuffetSinclair], a [ChargeRougeAlly] na sobie ma licznik poniżej 15, traci HP równe (15 - obecny licznik efektu [ChargeRougeAlly])% maks. HP i podnosi licznik efektu [ChargeRougeAlly] do 15 (1 raz na turę)\n\n[OnSucceedEvade] Zyskuje: [ChargeRougeAlly] (licznik +2) (2 razy na turę)
298. [Obrona (ulepszenie 1) — nazwa] 라 가르드(la garde)
   źródło: Skills_personality-10.json :: dataList[id=1101612].levelList[level=1].name
   kontekst: grzech: Glut. · typ: obrona: blok · moc bazowa: 2 · monety: 1 (+7)
   limit: do 40 znaków
   EN: La Garde
   PL: La Garde
299. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n이 스킬은 사용자 자신의 원호 방어로만 취급됨\n이 스킬을 사용하는 동안 피격 시, 오트쿠튀르::르루주 붉은 신 싱클레어의 [HungrySinclair] 2 증가\n\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 3)
   źródło: Skills_personality-10.json :: dataList[id=1101612].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [HungrySinclair], [WhenUse], [Laceration]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [HungrySinclair] = 끊임없는 허기 / Relentless Hunger; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [CanDuelGuard]\nThis Skill counts as <noparse>Assist Defense</noparse> only for the unit that uses the Skill\nWhen the user is hit while using this Skill, Haute Couture::The Crimson God of Le Rouge Sinclair gains 2 [HungrySinclair]\n\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)
   PL: [CanDuelGuard]\nTa umiejętność liczy się tylko jako Osłanianie samego użytkownika\nPo przyjęciu ciosu podczas używania tej umiejętności [HungrySinclair] u Sinclaira (Haute Couture:: Szkarłatny Bóg Le Rouge) rośnie o 2\n\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 3)
300. [Obrona (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101612].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
301. [Obrona (ulepszenia 3–4) — nazwa] 르 트레튀네르(le trait unaire)
   źródło: Skills_personality-10.json :: dataList[id=1101613].levelList[level=3].name ; dataList[id=1101613].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Le Trait unaire
   PL: Le Trait unaire
302. [Obrona (ulepszenie 3) — opis] [DuelCounter]\n[TransformSinclair] 전용 스킬\n[StartBattle] 자신에게 [BuffetSinclair]가 없고 자신의 [ChargeRougeAlly] 횟수가 15 미만이면, 최대 체력의 (15 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 자신의 [ChargeRougeAlly] 횟수를 15로 증가 (턴당 1회)\n\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)
   źródło: Skills_personality-10.json :: dataList[id=1101613].levelList[level=3].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [TransformSinclair], [StartBattle], [BuffetSinclair], [ChargeRougeAlly], [WhenUse], [Laceration]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [TransformSinclair] = 고귀한 품격 / Noble Dignity; [StartBattle] = [전투 시작시] / [Combat Start]; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [DuelCounter]\n[TransformSinclair] exclusive Skill\n[StartBattle] If this unit does not have [BuffetSinclair], and is at fewer than 15 [ChargeRougeAlly] Count, consume (15 - current [ChargeRougeAlly] Count)% HP to raise [ChargeRougeAlly] Count to 15 (once per turn)\n\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)
   PL: [DuelCounter]\nUmiejętność tylko dla efektu [TransformSinclair]\n[StartBattle] Jeśli nie ma efektu [BuffetSinclair], a [ChargeRougeAlly] na sobie ma licznik poniżej 15, traci HP równe (15 - obecny licznik efektu [ChargeRougeAlly])% maks. HP i podnosi licznik efektu [ChargeRougeAlly] do 15 (1 raz na turę)\n\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)
303. [Obrona (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101613].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101613].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Obrona (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BoneNailSinclair] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101613].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1101613].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Obrona (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101613].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101613].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Obrona (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [BoneNailSinclair] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101613].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1101613].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[TransformSinclair] 전용 스킬\n[StartBattle] 자신에게 [BuffetSinclair]가 없고 자신의 [ChargeRougeAlly] 횟수가 15 미만이면, 최대 체력의 (15 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 자신의 [ChargeRougeAlly] 횟수를 15로 증가 (턴당 1회)\n\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)\n<style="highlight">[WhenUse] 자신의 [ChargeRougeAlly] 위력이 3/5 이상이면, 코인 위력 +1/+2</style>
   źródło: Skills_personality-10.json :: dataList[id=1101613].levelList[level=4].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [TransformSinclair], [StartBattle], [BuffetSinclair], [ChargeRougeAlly], [WhenUse], [Laceration]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [TransformSinclair] = 고귀한 품격 / Noble Dignity; [StartBattle] = [전투 시작시] / [Combat Start]; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [ChargeRougeAlly] = 맥동 / Pulsation; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed
   EN: [DuelCounter]\n[TransformSinclair] exclusive Skill\n[StartBattle] If this unit does not have [BuffetSinclair], and is at fewer than 15 [ChargeRougeAlly] Count, consume (15 - current [ChargeRougeAlly] Count)% HP to raise [ChargeRougeAlly] Count to 15 (once per turn)\n\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n<style="highlight">[WhenUse] At 3+/5+ [ChargeRougeAlly] Potency, Coin Power +1/+2</style>
   PL: [DuelCounter]\nUmiejętność tylko dla efektu [TransformSinclair]\n[StartBattle] Jeśli nie ma efektu [BuffetSinclair], a [ChargeRougeAlly] na sobie ma licznik poniżej 15, traci HP równe (15 - obecny licznik efektu [ChargeRougeAlly])% maks. HP i podnosi licznik efektu [ChargeRougeAlly] do 15 (1 raz na turę)\n\n[WhenUse] Za każde 4 pkt efektu [Laceration] celu: moc końcowa +1 (maks. 2)\n<style="highlight">[WhenUse] Jeśli moc efektu [ChargeRougeAlly] na sobie wynosi co najmniej 3/5: moc monety +1/+2</style>
308. [Obrona (ulepszenie 4) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 자신이 [BuffetSinclair] 상태이면, [BoneNailSinclair] 1 부여</style>
   źródło: Skills_personality-10.json :: dataList[id=1101613].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BuffetSinclair], [BoneNailSinclair]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [BoneNailSinclair] = 라브젝트(l'abject) / L'Abject
   EN: <style="highlight">[OnSucceedAttack] When in [BuffetSinclair] state, inflict 1 [BoneNailSinclair]</style>
   PL: <style="highlight">[OnSucceedAttack] Jeśli ma efekt [BuffetSinclair], nakłada: [BoneNailSinclair] 1</style>
309. [Pasywka bojowa (od ulepszenia 1) — nazwa] 라 무아송(la moisson)
   źródło: Passives.json :: dataList[id=1101604].name
   limit: do 40 znaków
   EN: La Moisson
   PL: La Moisson
310. [Pasywka bojowa (od ulepszenia 1) — opis] 자신의 기본 스킬 효과로 아군의 체력 소모 시, 해당 효과로 대상이 흐트러지거나 체력이 1 미만으로 감소하지 않음\n\n색욕 공명이 3 이상이면, 전투 종료 시 자신을 제외한 아군 (색욕 공명 / 3)명에게 다음 턴에 [BuffetThirst] 부여 (소수점 올림)\n- 르루주 소속 아군 우선. 편성 순서 순으로 부여\n\n아군에게 [SupportAlly] 스킬 사용 시 행동 가능한 르루주 소속 아군 중 현재 체력이 가장 높은 1명에게 [BuffetFriendShield] 1 부여 (턴당 1회)\n자신을 제외한 아군 [PersonalityCharge]의 기본 공격 종료 시 메인 타겟이 사망하지 않았으면 해당 적에게 ‘주 부제드(je vous aide)’ 사용 (턴당 1회)
   źródło: Passives.json :: dataList[id=1101604].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: \n, [BuffetThirst], [SupportAlly], [BuffetFriendShield], [PersonalityCharge]
   znaczenie tagów: [BuffetThirst] = 절박한 허기 / Desperate Hunger; [SupportAlly] = 양극성 / Duality; [BuffetFriendShield] = 보좌 / Attending the Divine; [PersonalityCharge] = 충전 인격 / Charge Identity
   EN: When this unit's Base Skill effects consume an ally's HP, the ally cannot become Staggered by the said effects, and its HP does not drop below 1.\n\nCombat End: At 3+ Lust Reson., apply [BuffetThirst] next turn on (Lust Reson. / 3) other allies (rounded up)\n- Prioritizes "Le Rouge" allies, in Deployment order\n\nWhen using a [SupportAlly] Skill on an ally, apply 1 [BuffetFriendShield] to the non-immobilized "Le Rouge" ally with the highest current HP (once per turn)\nAt Base Attack End by another allied [PersonalityCharge], if the said Skill did not defeat its main target, use "Je vous aide" against that enemy (once per turn)
   PL: Gdy efekt podstawowej umiejętności tej jednostki zabiera sojusznikowi HP, nie może go to przełamać ani obniżyć jego HP poniżej 1\n\nPrzy rezonansie Żądzy 3+ na koniec walki nakłada na następną turę efekt [BuffetThirst] na innych sojuszników w liczbie (rezonans Żądzy / 3) (z zaokrągleniem w górę)\n- Najpierw sojusznicy z Le Rouge, według kolejności w składzie\n\nGdy używa na sojuszniku umiejętności z efektem [SupportAlly], nakłada: [BuffetFriendShield] 1 na zdolnego do działania sojusznika z Le Rouge z najwyższym aktualnym HP (1 raz na turę)\nPo podstawowym ataku innego sojusznika z cechą [PersonalityCharge], jeśli główny cel przeżyje, używa na tym wrogu ‘Je vous aide’ (1 raz na turę)
311. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 아군에게 [SupportAlly] 스킬 사용 시 아군에게 [BuffetFriendShield] 부여\n색욕 공명에 따라 아군에게 다음 턴에 [BuffetThirst] 부여
   źródło: Passives.json :: dataList[id=1101604].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [SupportAlly], [BuffetFriendShield], [BuffetThirst]
   znaczenie tagów: [SupportAlly] = 양극성 / Duality; [BuffetFriendShield] = 보좌 / Attending the Divine; [BuffetThirst] = 절박한 허기 / Desperate Hunger
   EN: When using a [SupportAlly] Skill on an ally, apply [BuffetFriendShield]\nApply [BuffetThirst] on ally next turn based on Lust Reson.
   PL: Gdy używa na sojuszniku umiejętności z efektem [SupportAlly], nakłada: [BuffetFriendShield]\nZależnie od rezonansu Żądzy nakłada na sojuszników na następną turę: [BuffetThirst]
312. [Pasywka bojowa (od ulepszenia 1) — nazwa] 라 주이상스 팔리크(la jouissance phallique)
   źródło: Passives.json :: dataList[id=1101602].name
   limit: do 50 znaków
   EN: La Jouissance phallique
   PL: La Jouissance phallique
313. [Pasywka bojowa (od ulepszenia 1) — opis] [Laceration] 발동 시 자신의 [ChargeRougeAlly] 횟수 1 증가 (턴당 최대 10회)\n\n전투 종료 시 [BuffetSinclair] 상태가 아니고, 자신의 [ChargeRougeAlly] 횟수가 15 이상이면,\n[ChargeRougeAlly] 횟수를 모두 소모하고 다음 턴에 [BuffetSinclair] 3 얻음\n- 15를 초과하여 (소모한 횟수 x 3) 만큼 정신력 회복 (최대 15)\n\n[BuffetSinclair] 소멸 시 자신의 [ChargeRougeAlly] 횟수를 모두 소모하여 (소모한 횟수 x 2)만큼 체력 회복\n\n전투 중 소모한 자신의 [ChargeRougeAlly] 횟수 누적 10당 [ChargeRougeAlly] 위력 1 얻음\n\n기본 공격 스킬과 합 가능 반격 스킬이 [Charge] 횟수를 얻는 스킬로 취급됨
   źródło: Passives.json :: dataList[id=1101602].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [ChargeRougeAlly], [BuffetSinclair], [Charge]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [ChargeRougeAlly] = 맥동 / Pulsation; [BuffetSinclair] = 폭주 / Uncontrollable Rampage; [Charge] = 충전 / Charge
   EN: Gain 1 [ChargeRougeAlly] Count every time [Laceration] is activated in this Encounter (10 times per turn)\n\nCombat End: At 15+ [ChargeRougeAlly] Count, if this unit is not in [BuffetSinclair] state, consume all [ChargeRougeAlly] Count to gain 3 [BuffetSinclair] next turn\n- Heal SP equal to (3 x [ChargeRougeAlly] Count consumed beyond 15) (max 15)\n\nWhen [BuffetSinclair] expires, consume all [ChargeRougeAlly] Count on self to heal HP equal to ([ChargeRougeAlly] Count consumed x 2)\n\nGain 1 [ChargeRougeAlly] Potency for every 10 cumulative [ChargeRougeAlly] Count this unit consumes in this Encounter\n\nThis unit's Base Attack Skills and Clashable Counter Skills are considered as Skills that gain [Charge] Count
   PL: Przy aktywacji efektu [Laceration] zyskuje: [ChargeRougeAlly] (licznik +1) (maks. 10 razy na turę)\n\nJeśli na koniec walki nie ma efektu [BuffetSinclair], a [ChargeRougeAlly] na sobie ma licznik co najmniej 15,\nzużywa cały licznik efektu [ChargeRougeAlly] i zyskuje na następną turę: [BuffetSinclair] 3\n- Odzyskuje Poczytalność równą (zużyty licznik ponad 15 x 3) (maks. 15)\n\nGdy znika [BuffetSinclair], zużywa cały licznik efektu [ChargeRougeAlly] i odzyskuje HP równe (zużyty licznik x 2)\n\nZa każde 10 pkt licznika efektu [ChargeRougeAlly] zużytych łącznie w walce zyskuje: [ChargeRougeAlly] (moc 1)\n\nPodstawowe umiejętności ataku i kontry podejmujące starcie liczą się jako umiejętności dające licznik efektu [Charge]
314. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] [Laceration] 발동 시 자신의 [ChargeRougeAlly] 횟수 증가
   źródło: Passives.json :: dataList[id=1101602].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration], [ChargeRougeAlly]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: Gain [ChargeRougeAlly] Count every time [Laceration] is activated
   PL: Przy aktywacji efektu [Laceration] rośnie licznik efektu [ChargeRougeAlly] na sobie
315. [Pasywka bojowa (od ulepszenia 3) — nazwa] 유년기의 끝(la Fin de l'enfance)
   źródło: Passives.json :: dataList[id=1101603].name
   limit: do 40 znaków
   EN: La Fin de l'Enfance
   PL: Koniec dzieciństwa (la Fin de l'enfance)
316. [Pasywka bojowa (od ulepszenia 3) — opis] 다음 조건에 따라 [HungrySinclair] 얻음 (턴당 최대 50)\n- 자신의 [ChargeRougeAlly] 횟수 소모 시 소모한 횟수만큼 얻음\n- 자신의 기본 스킬로 자신을 제외한 아군의 체력 회복 시 실제 회복량만큼 얻음\n- 아군의 체력 감소량 누적 10당 1 얻음\n- 자신을 제외한 르루주 소속 아군 인격의 기본 공격 적중 시 2 얻음\n- 턴 종료 시 자신을 제외한 르루주 소속 아군 인격 1명당 5 얻음\n\n턴 종료 시 [TransformSinclair]이 없고 [HungrySinclair]가 100 이상이면,\n다음 턴 시작 시 가장 왼쪽 슬롯의 아래 스킬을 ‘라 보라시테(la voracité)’로 변경\n\n이번 전투에서 ‘라 보라시테(la voracité)’ 또는 ‘라 카스트라시옹(la castration)’을 처음 장착한 전투 시작 시, [BuffetThirst]와 [TransformSinclair]을 얻고 자신의 흐트러짐 구간 제거\n- 장착했던 기본 스킬을 고귀한 품격 전용 스킬로 변경\n- 아군을 지정했던 기본 스킬은 무작위 적에게 일방 공격\n- 해당 효과로 발동한 스킬 공격 종료 시 [HungrySinclair] 모두 소모\n\n턴 종료 시 [TransformSinclair]이 있고, [HungrySinclair]가 150이면,\n다음 턴 시작 시 조작 슬롯에 ‘라 보라시테(la voracité)’가 없을 경우, 기본 스킬 1개를 ‘라 보라시테(la voracité)’로 변경 (가장 왼쪽 슬롯의 아래 스킬 우선)
   źródło: Passives.json :: dataList[id=1101603].desc
   limit: do 1720 znaków
   tokeny: zachowaj dokładnie: \n, [HungrySinclair], [ChargeRougeAlly], [TransformSinclair], [BuffetThirst]
   znaczenie tagów: [HungrySinclair] = 끊임없는 허기 / Relentless Hunger; [ChargeRougeAlly] = 맥동 / Pulsation; [TransformSinclair] = 고귀한 품격 / Noble Dignity; [BuffetThirst] = 절박한 허기 / Desperate Hunger
   EN: Gain [HungrySinclair] based on the following conditions (50 per turn):\n- When this unit consumes [ChargeRougeAlly] Count, gain Stack equal to [ChargeRougeAlly] Count consumed\n- When this unit's Base Skills heal other allies' HP, gain Stack equal to actual amount healed\n- Gain 1 Stack for every 10 cumulative HP allies lost\n- On Base Attack Hit by another "Le Rouge" allied Identity, gain 2 Stacks\n- Turn End: Gain 5 Stacks for every other "Le Rouge" allied Identity on the field\n\nTurn End: At 100+ [HungrySinclair], and if this unit does not have [TransformSinclair], replace the Skill on the leftmost Skill Slot's bottom row with "La Voracité" at the next Turn Start\n\nCombat Start: If this unit equipped "La Voracité" or "La Castration" for the first time in this Encounter, gain [BuffetThirst] and [TransformSinclair]; then, remove this unit's Stagger Threshold\n- Replace equipped Base Skills with [TransformSinclair] exclusive Skills\n- Base Skills that targeted allies activate Unopposed Attack against random enemies\n- At Attack End of the Skill activated by the said effect, consume all [HungrySinclair]\n\nTurn End: At 150 [HungrySinclair], if this unit has [TransformSinclair], and if this unit does not have "La Voracité" on its Dashboard at the next Turn Start, replace a Base Skill with "La Voracité" (prioritizes the Skill on the leftmost Slot's bottom row)
   PL: Zyskuje efekt [HungrySinclair] według poniższych warunków (maks. 50 na turę)\n- Przy zużyciu licznika efektu [ChargeRougeAlly]: tyle, ile zużyto\n- Przy leczeniu innego sojusznika własną podstawową umiejętnością: tyle, ile HP faktycznie odzyskał\n- Za każde 10 pkt HP utraconych łącznie przez sojuszników: 1\n- Przy trafieniu podstawowym atakiem innej sojuszniczej Tożsamości z Le Rouge: 2\n- Na koniec tury: 5 za każdą inną sojuszniczą Tożsamość z Le Rouge\n\nJeśli na koniec tury nie ma efektu [TransformSinclair], a [HungrySinclair] wynosi co najmniej 100,\nna początku następnej tury dolna umiejętność w skrajnym lewym slocie zmienia się w ‘La Voracité’\n\nGdy w tej walce po raz pierwszy w slocie znajdzie się ‘La Voracité’ lub ‘La Castration’, na początku walki zyskuje: [BuffetThirst] i [TransformSinclair] oraz usuwa swoje progi przełamania\n- Wstawione podstawowe umiejętności zmieniają się w umiejętności tylko dla Szlachetnej Godności\n- Podstawowe umiejętności wymierzone w sojusznika stają się atakiem jednostronnym na losowego wroga\n- Po ataku umiejętnością wywołaną tym efektem zużywa w całości: [HungrySinclair]\n\nJeśli na koniec tury ma efekt [TransformSinclair], a [HungrySinclair] wynosi 150,\nto gdy na początku następnej tury w slotach nie ma ‘La Voracité’, zmienia 1 podstawową umiejętność w ‘La Voracité’ (najpierw dolną w skrajnym lewym slocie)
317. [Pasywka bojowa (od ulepszenia 3) — podsumowanie] 조건에 따라 [HungrySinclair] 얻음
   źródło: Passives.json :: dataList[id=1101603].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [HungrySinclair]
   znaczenie tagów: [HungrySinclair] = 끊임없는 허기 / Relentless Hunger
   EN: Gain [HungrySinclair] based on conditions
   PL: Zależnie od warunków zyskuje efekt [HungrySinclair]
318. [Pasywka bojowa (od ulepszenia 3) — tekst klimatyczny] 유년기의 끝은 누가 정하는가?\n\n붉은 아이는 홀로 여정에 올랐다. 기억을 더듬고 그리워하며 혼자 걸어갔고, 외로이 유년기를 떠나보낸다.
   źródło: Passives.json :: dataList[id=1101603].flavor
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Who decides where childhood ends?\n\nThe crimson child set out on an adventure all on his lonesome.\nTracing memories, longing for what was lost, the child walked on with friendless steps... and in loneliness, bade farewell to childhood.
   PL: Kto wyznacza koniec dzieciństwa?\n\nSzkarłatne dziecko samo wyruszyło w drogę. Szło samotnie, błądząc po wspomnieniach i tęskniąc za nimi, i w samotności żegna swe dzieciństwo.
319. [Pasywka bojowa (od ulepszenia 3) — nazwa] 라 무아송(la moisson)
   źródło: Passives.json :: dataList[id=1101614].name
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Pasywka bojowa (od ulepszenia 3) — opis] 자신의 기본 스킬 효과로 아군의 체력 소모 시, 해당 효과로 대상이 흐트러지거나 체력이 1 미만으로 감소하지 않음\n\n색욕 공명이 3 이상이면, 전투 종료 시 자신을 제외한 아군 (색욕 공명 / 3)명에게 다음 턴에 [BuffetThirst] 부여 (소수점 올림)\n- 르루주 소속 아군 우선. 편성 순서 순으로 부여\n- 자신에게 [TransformSinclair]이 있으면 부여 대상 아군 수 +1 (최대 4명)\n\n자신에게 [TransformSinclair]이 없으면,\n- 아군에게 [SupportAlly] 스킬 사용 시 행동 가능한 르루주 소속 아군 중 현재 체력이 가장 높은 1명에게 [BuffetFriendShield] 1 부여 (턴당 1회)\n- 자신을 제외한 아군 [PersonalityCharge]의 기본 공격 종료 시 메인 타겟이 사망하지 않았으면 해당 적에게 ‘주 부제드(je vous aide)’ 사용 (턴당 1회)\n\n자신에게 [TransformSinclair]이 있으면,\n- [RougeFamilySinclair] 얻음\n- 현재 전투 장소에 [DinnerField] 활성화\n- 턴 종료 시 다음 턴에 [BuffetThirst] 얻음\n- 전투 시작 시 행동 가능한 르루주 소속 아군 중 현재 체력이 가장 높은 1명에게 [BuffetFriendShield] 부여\n- 적에게 기본 공격 스킬 공격 종료 시, 메인 타겟의 [BoneNailSinclair] 수치가 5이면 ‘라 드망드(la demande)’ 사용 (턴당 1회)
   źródło: Passives.json :: dataList[id=1101614].desc
   limit: do 1480 znaków
   tokeny: zachowaj dokładnie: \n, [BuffetThirst], [TransformSinclair], [SupportAlly], [BuffetFriendShield], [PersonalityCharge], [RougeFamilySinclair], [DinnerField], [BoneNailSinclair]
   znaczenie tagów: [BuffetThirst] = 절박한 허기 / Desperate Hunger; [TransformSinclair] = 고귀한 품격 / Noble Dignity; [SupportAlly] = 양극성 / Duality; [BuffetFriendShield] = 보좌 / Attending the Divine; [PersonalityCharge] = 충전 인격 / Charge Identity; [RougeFamilySinclair] = 붉은 요람 / Crimson Cradle; [DinnerField] = 뷔페【Buffet】 / Buffet; [BoneNailSinclair] = 라브젝트(l'abject) / L'Abject
   EN: When this unit's Base Skill effects consume an ally's HP, the ally cannot become Staggered by the said effects, and its HP does not drop below 1.\n\nCombat End: At 3+ Lust Reson., apply [BuffetThirst] next turn on (Lust Reson. / 3) other allies (rounded up)\n- Prioritizes "Le Rouge" allies, in Deployment order\n- If this unit has [TransformSinclair], apply this effect to +1 more ally (max 4 allies)\n\nIf this unit does not have [TransformSinclair],\n- When using a [SupportAlly] Skill on an ally, apply 1 [BuffetFriendShield] to the non-immobilized "Le Rouge" ally with the highest current HP (once per turn)\n- At Base Attack End by another allied [PersonalityCharge], if the said Skill did not defeat its main target, use "Je vous aide" against that enemy (once per turn)\n\nIf this unit has [TransformSinclair],\n- Gain [RougeFamilySinclair]\n- Activate [DinnerField] on the current battlefield\n- Turn End: Gain [BuffetThirst] next turn\n- Combat Start: Apply 1 [BuffetFriendShield] to the non-immobilized "Le Rouge" ally with the highest current HP\n- At Attack End of a Base Attack Skill against enemies, if the main target has 5 [BoneNailSinclair], use "La Demande" (once per turn)
   PL: Gdy efekt podstawowej umiejętności tej jednostki zabiera sojusznikowi HP, nie może go to przełamać ani obniżyć jego HP poniżej 1\n\nPrzy rezonansie Żądzy 3+ na koniec walki nakłada na następną turę efekt [BuffetThirst] na innych sojuszników w liczbie (rezonans Żądzy / 3) (z zaokrągleniem w górę)\n- Najpierw sojusznicy z Le Rouge, według kolejności w składzie\n- Jeśli ma efekt [TransformSinclair]: o 1 sojusznika więcej (maks. 4)\n\nJeśli nie ma efektu [TransformSinclair]:\n- Gdy używa na sojuszniku umiejętności z efektem [SupportAlly], nakłada: [BuffetFriendShield] 1 na zdolnego do działania sojusznika z Le Rouge z najwyższym aktualnym HP (1 raz na turę)\n- Po podstawowym ataku innego sojusznika z cechą [PersonalityCharge], jeśli główny cel przeżyje, używa na tym wrogu ‘Je vous aide’ (1 raz na turę)\n\nJeśli ma efekt [TransformSinclair]:\n- Zyskuje: [RougeFamilySinclair]\n- Na obecnym polu walki aktywuje: [DinnerField]\n- Na koniec tury zyskuje na następną turę: [BuffetThirst]\n- Na początku walki nakłada: [BuffetFriendShield] na zdolnego do działania sojusznika z Le Rouge z najwyższym aktualnym HP\n- Po ataku podstawową umiejętnością ataku na wroga, jeśli [BoneNailSinclair] głównego celu wynosi 5, używa ‘La Demande’ (1 raz na turę)
321. [Pasywka bojowa (od ulepszenia 3) — podsumowanie] 아군에게 [SupportAlly] 스킬 사용 시 아군에게 [BuffetFriendShield] 부여\n색욕 공명에 따라 아군에게 다음 턴에 [BuffetThirst] 부여
   źródło: Passives.json :: dataList[id=1101614].summary
   (powtórzenie elementu 311 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Pasywka bojowa (od ulepszenia 3, posiadane 2× Lust, posiadane 2× Glut.) — nazwa] 레 푸부아르 드 라 비(les pouvoirs de la vie)
   źródło: Passives.json :: dataList[id=1101611].name
   limit: do 50 znaków
   EN: Les Pouvoirs de la vie
   PL: Les Pouvoirs de la vie
323. [Pasywka bojowa (od ulepszenia 3, posiadane 2× Lust, posiadane 2× Glut.) — opis] 르루주 소속 아군이 피해로 흐트러지면, 해당 아군에게 ‘르 망카에트르(le manque-à-être)’ 사용 (턴당 1회, 강제 흐트러짐 제외)\n\n자신에게 [TransformSinclair]이 없으면,\n- 르루주 소속이 아닌 아군이 피해로 흐트러지면, 해당 아군에게 ‘르 망카에트르(le manque-à-être)’ 사용 (전투당 1회, 강제 흐트러짐 제외)\n\n자신에게 [TransformSinclair]이 있으면,\n- 자신을 제외한 르루주 소속 아군 인격이 체력이 0이 되는 피해를 받았을 때, 체력이 1 미만으로 감소하지 않고 최대 체력의 50%만큼 체력 회복 (소수점 올림, 인격별 전투당 1회)
   źródło: Passives.json :: dataList[id=1101611].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: \n, [TransformSinclair]
   znaczenie tagów: [TransformSinclair] = 고귀한 품격 / Noble Dignity
   EN: When a "Le Rouge" ally becomes Staggered due to damage, use "Le Manque-à-être" on the said ally (once per turn, excluding forced Stagger)\n\nIf this unit does not have [TransformSinclair],\n- When a non-"Le Rouge" ally becomes Staggered due to damage, use "Le Manque-à-être" on the said ally (once per Encounter, excluding forced Stagger)\n\nIf this unit has [TransformSinclair],\n- When another "Le Rouge" ally takes damage that brings its HP down to 0, HP does not drop below 1, and the said ally heals 50% HP (rounded up, once per Encounter per Identity)
   PL: Gdy obrażenia przełamią sojusznika z Le Rouge, używa na nim ‘Le Manque-à-être’ (1 raz na turę, z wyjątkiem wymuszonego przełamania)\n\nJeśli nie ma efektu [TransformSinclair]:\n- Gdy obrażenia przełamią sojusznika spoza Le Rouge, używa na nim ‘Le Manque-à-être’ (1 raz na walkę, z wyjątkiem wymuszonego przełamania)\n\nJeśli ma efekt [TransformSinclair]:\n- Gdy inna sojusznicza Tożsamość z Le Rouge otrzyma obrażenia sprowadzające HP do 0, jej HP nie spada poniżej 1 i odzyskuje ona HP równe 50% maks. HP (z zaokrągleniem w górę, 1 raz na walkę na Tożsamość)
324. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Lust) — nazwa] 폭식
   źródło: Passives.json :: dataList[id=1101621].name
   limit: do 40 znaków
   EN: Voracious Overindulgence
   PL: Pożeranie bez umiaru
325. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Lust) — opis] 전투 시작 시 체력이 가장 낮은 아군 1명에게 [AttackUp] 2 부여\n해당 아군이 공격 스킬 종료 시 자신의 최대 체력의 5%만큼 체력 회복 (최소 1, 턴당 1회)
   źródło: Passives.json :: dataList[id=1101621].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Combat Start: Apply 2 [AttackUp] to the ally with the lowest HP\nThe said ally heals 5% HP at Attack Skill End (min 1, once per turn)
   PL: Na początku walki nakłada na 1 sojusznika z najniższym HP: [AttackUp] 2\nPo ataku umiejętnością ten sojusznik odzyskuje HP równe 5% swoich maks. HP (min. 1, 1 raz na turę)
326. [Kwestia głosowa [get_11016_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=get_11016_1].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [Kwestia głosowa [get_11016_1] (Identity Acquisition)] 기억과 경험. 저는 그중에서 무엇으로 증명될 수 있을까요?\n 누구도 말해주지 않는 그 답을 찾기 위해 저는 다시 올라왔어요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=get_11016_1].dlg
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Memories. Experiences. What could be the proof of "me," I wonder?\nI've made the climb again to find the answer no one's been able to give me.
   PL: Pamięć i doświadczenie. Czym z nich mogę dowieść siebie?\n Wróciłem na górę, żeby znaleźć odpowiedź, której nikt mi nie daje.
328. [Kwestia głosowa [lobby_morning_11016_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=lobby_morning_11016_1].desc
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Kwestia głosowa [lobby_morning_11016_1] (Morning Greeting)] 시즌이 다시 시작하면, 곧 시즌이 끝나고. 시즌이 끝나면, 새 시즌이 다시 시작해요. 그 안에 일어나는 일들은 같아도, 실은 모두 반복되고 있는 거죠. …목소리, 아니 거인들에 의해서요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=lobby_morning_11016_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A season begins again, and before long, it comes to an end. Then when one season ends, another begins.\nSeason after season, the events within remain the same; but they are, in truth, trapped in a greater cycle: the cycle of the Voices—or, rather, the "Giants."
   PL: Kiedy sezon znów się zaczyna, wkrótce się kończy. A kiedy się kończy, znów zaczyna się nowy.\nChoć dzieje się w nich to samo, tak naprawdę wszystko się powtarza. …Przez Głosy, nie, przez Olbrzymów.
330. [Kwestia głosowa [lobby_noon_11016_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=lobby_noon_11016_1].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Kwestia głosowa [lobby_noon_11016_1] (Afternoon Greeting)] 바깥의 목소리… 햇빛이라면, 제 의문에 답을 줄 수 있을 거라고 생각했어요. 하지만… 햇빛은 저를 응원할 뿐, 어떠한 답도 해주지 않았어요. 제게는 아직… 진심으로 바라는 게 없는 걸지도…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=lobby_noon_11016_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I thought the sunlight, the alien Voice... held the answer to my question. But... the sunlight gave me no answers, instead offering only encouragement...\nMaybe I don't yet have anything that I... truly desire...
   PL: Myślałem, że głos z zewnątrz… światło słoneczne odpowie na moje pytanie. Ale… światło słoneczne tylko mi kibicowało, nie dało żadnej odpowiedzi.\nMoże ja wciąż… niczego naprawdę nie pragnę…
332. [Kwestia głosowa [lobby_night_11016_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=lobby_night_11016_1].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Kwestia głosowa [lobby_night_11016_1] (Evening Greeting)] 시즌 오프… 세일…? 모르겠어요. 왜, 아껴두는 거예요?\n팔리지 않는다면, 전부 먹어야죠. 가까이 있는 것부터 멀리 있는 것까지, 남김없이.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=lobby_night_11016_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Off-season... sale...? But why keep these piled here? I don't get it.\nIf they don't sell, just eat them up. Start with the nearest dish, then move on to the next one until there's none left.
   PL: Koniec sezonu… wyprzedaż…? Nie rozumiem. Dlaczego to odkładacie?\nJeśli się nie sprzeda, trzeba wszystko zjeść. Od tego, co blisko, po to, co daleko, bez reszty.
334. [Kwestia głosowa [smalltalk_11016_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=smalltalk_11016_1].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [Kwestia głosowa [smalltalk_11016_1] (Chatter #1)] 알고 있는 것이 알고 있는 대로 움직이는 건, 정말 무서운 일이에요. 그런데 어째서 검은 신은… 자꾸만 모든 끝을 정해두려는 걸까요? 그 헛도는 반복에… 무슨 가치가 있기에…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=smalltalk_11016_1].dlg
   limit: do 300 znaków
   EN: Watching everything unfold exactly as I'd known it would is... such a scary feeling. So why does the Obsidian God keep trying to decide how everything must end? What worth could there be in a hollow cycle... that only spins in place...?
   PL: To naprawdę straszne, kiedy to, co się wie, dzieje się dokładnie tak, jak się wie. Ale dlaczego Czarny Bóg… wciąż chce z góry ustalić każdy koniec? Jaką wartość ma to powtarzanie… które kręci się w miejscu…
336. [Kwestia głosowa [smalltalk_11016_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=smalltalk_11016_2].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Kwestia głosowa [smalltalk_11016_2] (Chatter #2)] …여정이 길어질수록, 남에게 전할 수 없는 말이, 남에게 말해도 이해받을 수 없는 문장이 점점 늘어나요.\n그러다 보니 혼잣말이 늘었어요. 무언가를 곱씹고 있을 때는, 허기가 덜하거든요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=smalltalk_11016_2].dlg
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... The longer the adventure gets, the more I find words and expressions that I can't share with others. And even when I do, they don't seem to understand me.\nMaybe that's why I've begun talking to myself more and more frequently. At least the hunger subsides a little when I'm chewing on something.
   PL: …Im dłuższa wędrówka, tym więcej słów, których nie mogę nikomu przekazać, i zdań, których nikt nie zrozumie, nawet gdy je powiem.\nDlatego coraz częściej mówię do siebie. Kiedy coś przeżuwam, głód trochę słabnie.
338. [Kwestia głosowa [smalltalk_11016_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=smalltalk_11016_3].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Kwestia głosowa [smalltalk_11016_3] (Chatter #3)] 왜 죽으면 모든 것이 끝날까요? 어째서 죽으면 다시 시작할 수 없을까요? 저는… 모르겠어요. 마음에 들지 않아요.\n죽어도 다시 순환하면 안 되는 걸까요? 선택을 망설이지 않도록… 계속 경험할 수 있도록…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=smalltalk_11016_3].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Why does everything have to end with death? Why can't we just start from the beginning again? I... don't get it. I don't like it.\nWhy can't we just start over after we die? That way, we wouldn't ever have to hesitate before making a choice... That way, we could keep experiencing...
   PL: Dlaczego po śmierci wszystko się kończy? Dlaczego po śmierci nie można zacząć od nowa? Ja… nie rozumiem. Nie podoba mi się to.\nCzy po śmierci wszystko nie mogłoby znów zatoczyć koła? Żeby nie wahać się przy wyborze… żeby móc ciągle doświadczać…
340. [Kwestia głosowa [smalltalk_11016_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=smalltalk_11016_4].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Kwestia głosowa [smalltalk_11016_4] (Post-Uptie Chat 1)] 모르는 것을 알아가는 동안에는 춥지 않았어. 비어있는 마음에 무언가 차오르는 사이, 허기는 머릿속에서 까맣게 지워졌지.\n하지만 모든 걸 알게 된 지금은… 춥고, 외롭군.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=smalltalk_11016_4].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As I uncovered more and more of the unknown world, the cold retreated to an unseen corner of my mind; the hunger beneath my notice as the hollow of my heart filled.\nBut now that I have learned all there is to be learned... I feel only the cold... and the loneliness.
   PL: Kiedy poznawałem to, czego nie znałem, nie było mi zimno. Gdy pusta dusza czymś się wypełniała, głód zupełnie znikał mi z głowy.\nAle teraz, gdy wiem już wszystko… jest mi zimno i samotnie.
342. [Kwestia głosowa [smalltalk_11016_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=smalltalk_11016_5].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Kwestia głosowa [smalltalk_11016_5] (Post-Uptie Chat 2)] 나의 것이 아니지만, 나의 것이라고 밖에 생각되지 않는 이 허기… 갈증… 채워도 채워도, 결국 채워지지 않아.\n나를 이룬 올 하나하나가 전부… 누군가의 굶주림으로 못 박힌 소망이다. 참을 수 없는 허기가, 본능이 곧 나의 운명이겠지.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=smalltalk_11016_5].dlg
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This insatiable emptiness... this unquenchable thirst... Neither of these is mine, yet I cannot help but think they are.\nEvery thread that comprises my being is... a wish of another, nailed into the sense of hunger. Then, this instinctive, unbearable voracity has to be... my nature, my fate to bear.
   PL: Ten głód, nie mój, a jednak nie umiem myśleć o nim inaczej niż jak o swoim… to łaknienie… napełniam i napełniam, a i tak nie mogę go napełnić.\nKażda nitka, z której jestem utkany… to czyjeś życzenie przybite gwoździem głodu. Nieznośny głód, instynkt, to zapewne mój los.
344. [Kwestia głosowa [neglect_11016_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=neglect_11016_1].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Kwestia głosowa [neglect_11016_1] (Idle)] 고운 올만 풀고 풀어… 무럭무럭… 자라나서…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=neglect_11016_1].dlg
   limit: do 120 znaków
   EN: Undo only the silkiest threads... Grow tall and strong...
   PL: Pruj tylko piękne nitki… rośnij zdrowo… rośnij…
346. [Kwestia głosowa [gacksung_11016_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=gacksung_11016_1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Kwestia głosowa [gacksung_11016_1] (Uptying)] 마침내 뷔페가 완성되었으니… 우리는, 나는, 백화점의 모든 것을 먹어치울 거다. 더 이상 그 누구도 굶주리지 않도록.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=gacksung_11016_1].dlg
   limit: do 210 znaków
   EN: At long last, the Buffet is served. We—I—shall devour this department store from foundation to apex, so that none among you shall ever scrape an empty plate again.
   PL: Wreszcie Buffet jest gotowy… My, ja, pożremy wszystko w domu towarowym. Żeby nikt już nigdy nie głodował.
348. [Kwestia głosowa [formation_11016_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=formation_11016_1].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Kwestia głosowa [formation_11016_1] (Deployment)] 바라는 걸 위해선, 멈출 수 없어요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=formation_11016_1].dlg
   limit: do 120 znaków
   EN: I can't stop if I'm going to reach what I desire.
   PL: Żeby dosięgnąć tego, czego pragnę, nie mogę się zatrzymać.
350. [Kwestia głosowa [battleentry_11016_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battleentry_11016_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
351. [Kwestia głosowa [battleentry_11016_1] (Stage Entry)] 미덕을 걸치고, 더 위로.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battleentry_11016_1].dlg
   limit: do 120 znaków
   EN: I don the virtues and ascend.
   PL: Odziany w cnotę, coraz wyżej.
352. [Kwestia głosowa [battle_select_11016_1] — sytuacja] 전투 중 인격 선택 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_select_11016_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle 1
   PL: Wybór w walce 1
353. [Kwestia głosowa [battle_select_11016_1] (Viewed in Battle 1)] …왜, 저를 부른 건가요?
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_select_11016_1].dlg
   limit: do 120 znaków
   EN: ... Why did you call me?
   PL: …Dlaczego mnie pan wezwał?
354. [Kwestia głosowa [battle_select_11016_2] — sytuacja] 전투 중 인격 선택 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_select_11016_2].desc
   limit: do 120 znaków
   EN: Viewed in Battle 2
   PL: Wybór w walce 2
355. [Kwestia głosowa [battle_select_11016_2] (Viewed in Battle 2)] …묻고 싶은 게 있다면, 손을 들고 기다려. 하나씩 답해줄 테니.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_select_11016_2].dlg
   limit: do 130 znaków
   EN: ... If you have questions to ask, raise your hand and wait. I will answer them one at a time.
   PL: …Jeśli chcesz o coś zapytać, podnieś rękę i czekaj. Odpowiem na wszystko po kolei.
356. [Kwestia głosowa [battle_endcommand_11016_1] — sytuacja] 공격 시작 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_endcommand_11016_1].desc
   limit: do 120 znaków
   EN: Commencing Attack 1
   PL: Rozpoczęcie ataku 1
357. [Kwestia głosowa [battle_endcommand_11016_1] (Commencing Attack 1)] 이젠 멈출 수 없어요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_endcommand_11016_1].dlg
   limit: do 120 znaków
   EN: I can't stop myself anymore.
   PL: Już nie mogę się zatrzymać.
358. [Kwestia głosowa [battle_endcommand_11016_2] — sytuacja] 공격 시작 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_endcommand_11016_2].desc
   limit: do 120 znaków
   EN: Commencing Attack 2
   PL: Rozpoczęcie ataku 2
359. [Kwestia głosowa [battle_endcommand_11016_2] (Commencing Attack 2)] 쏟아져라.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_endcommand_11016_2].dlg
   limit: do 120 znaków
   EN: Pour forth.
   PL: Niech się leje.
360. [Kwestia głosowa [battle_enemy_break_11016_1] — sytuacja] 적 흐트러질 시 대사 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_enemy_break_11016_1].desc
   limit: do 120 znaków
   EN: Enemy Staggered 1
   PL: Przełamanie wroga 1
361. [Kwestia głosowa [battle_enemy_break_11016_1] (Enemy Staggered 1)] 비키세요…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_enemy_break_11016_1].dlg
   limit: do 120 znaków
   EN: Move...
   PL: Proszę się odsunąć…
362. [Kwestia głosowa [battle_enemy_break_11016_2] — sytuacja] 적 흐트러질 시 대사 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_enemy_break_11016_2].desc
   limit: do 120 znaków
   EN: Enemy Staggered 2
   PL: Przełamanie wroga 2
363. [Kwestia głosowa [battle_enemy_break_11016_2] (Enemy Staggered 2)] 목 마른대로 마시고.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_enemy_break_11016_2].dlg
   limit: do 120 znaków
   EN: I drink when my throat burns with thirst.
   PL: Piję, ile każe pragnienie.
364. [Kwestia głosowa [battle_break_11016_1] — sytuacja] 흐트러질 시 대사 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_break_11016_1].desc
   limit: do 120 znaków
   EN: Staggered 1
   PL: Przełamanie 1
365. [Kwestia głosowa [battle_break_11016_1] (Staggered 1)] 아파…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_break_11016_1].dlg
   limit: do 120 znaków
   EN: It hurts...
   PL: Boli…
366. [Kwestia głosowa [battle_break_11016_2] — sytuacja] 흐트러질 시 대사 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_break_11016_2].desc
   limit: do 120 znaków
   EN: Staggered 2
   PL: Przełamanie 2
367. [Kwestia głosowa [battle_break_11016_2] (Staggered 2)] 아파…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_break_11016_2].dlg
   (powtórzenie elementu 365 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
368. [Kwestia głosowa [battle_kill_11016_1] — sytuacja] 적 처치 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_kill_11016_1].desc
   limit: do 120 znaków
   EN: On Kill 1
   PL: Pokonanie wroga 1
369. [Kwestia głosowa [battle_kill_11016_1] (On Kill 1)] …떨어지시길.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_kill_11016_1].dlg
   limit: do 120 znaków
   EN: ... To the rock bottom you fall.
   PL: …Proszę spadać na dno.
370. [Kwestia głosowa [battle_kill_11016_2] — sytuacja] 적 처치 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_kill_11016_2].desc
   limit: do 120 znaków
   EN: On Kill 2
   PL: Pokonanie wroga 2
371. [Kwestia głosowa [battle_kill_11016_2] (On Kill 2)] 허기진 대로 먹어치울 뿐.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_kill_11016_2].dlg
   limit: do 120 znaków
   EN: I eat when I'm hungry, no more, no less.
   PL: Pożeram, ile każe głód, nic więcej.
372. [Kwestia głosowa [battle_dead_11016_1] — sytuacja] 본인 사망 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_dead_11016_1].desc
   limit: do 120 znaków
   EN: Death #1
   PL: Własna śmierć 1
373. [Kwestia głosowa [battle_dead_11016_1] (Death #1)] 다음에는… 더 멀리…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_dead_11016_1].dlg
   limit: do 120 znaków
   EN: Next time... I'll... climb higher...
   PL: Następnym razem… dalej…
374. [Kwestia głosowa [battle_dead_11016_2] — sytuacja] 본인 사망 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_dead_11016_2].desc
   limit: do 120 znaków
   EN: Death #2
   PL: Własna śmierć 2
375. [Kwestia głosowa [battle_dead_11016_2] (Death #2)] …더는, 아프고 싶지 않았는데…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_dead_11016_2].dlg
   limit: do 120 znaków
   EN: ... I didn't want to... hurt anymore...
   PL: …Nie chciałem, żeby już bolało…
376. [Kwestia głosowa [choice_success_p_11016_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=choice_success_p_11016_2].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
377. [Kwestia głosowa [choice_success_p_11016_2] (Check Passed)] 이미 알고 있었을 뿐이에요. 신의 예언… 은 아니지만요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=choice_success_p_11016_2].dlg
   limit: do 130 znaków
   EN: I just happened to know the answer ahead of time. It wasn't... a divine prophecy or anything.
   PL: Po prostu już to wiedziałem. To nie… boska przepowiednia.
378. [Kwestia głosowa [choice_fail_n_11016_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=choice_fail_n_11016_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [Kwestia głosowa [choice_fail_n_11016_1] (Check Failed)] 운명에서 벗어나기 위해선 이게 최선이에요.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=choice_fail_n_11016_1].dlg
   limit: do 120 znaków
   EN: There is no better way to escape our fate.
   PL: To najlepszy sposób, żeby wyrwać się przeznaczeniu.
380. [Kwestia głosowa [battle_clear_11016_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_clear_11016_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
381. [Kwestia głosowa [battle_clear_11016_1] (Victory Cry)] 나는 바닥없는 허기로 지어졌기에… 이 정도의 만찬으로는 나를 채울 수 없다.\n그러니 더 가져와라. 검은 신이 숨겨놓은 진미를 모두 내 앞으로 대령하라. 보이는 모든 것을 남김 없이 먹어치울 수 있도록.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_clear_11016_1].dlg
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I am a being woven from threads of fathomless hunger... This paltry "feast" cannot fill me.\nBring me more. Scour for the Obsidian God's delicacies and present them before me—I should like to devour all that comes within my sight.
   PL: Utkano mnie z głodu bez dna… taka uczta mnie nie nasyci.\nPrzynieś więcej. Postaw przede mną wszystkie przysmaki, które ukrył Czarny Bóg. Żebym mógł pożreć bez reszty wszystko, co widzę.
382. [Kwestia głosowa [battle_clear_ex_11016_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_clear_ex_11016_1].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
383. [Kwestia głosowa [battle_clear_ex_11016_1] (Extra Conditions Fulfilled)] 검은 신이여. 나는 이 여정의 끝에서 반드시… 네가 바라보는 운명에서 벗어날 거다.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_clear_ex_11016_1].dlg
   limit: do 150 znaków
   EN: Mark my words, Obsidian God. At the end of this adventure... I <i>will</i> wrest free of my fate as you have gazed it.
   PL: Czarny Boże. U kresu tej wędrówki na pewno… wyrwę się z losu, na który patrzysz.
384. [Kwestia głosowa [battle_defeat_11016_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_defeat_11016_1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
385. [Kwestia głosowa [battle_defeat_11016_1] (Defeat Wail)] …이번에도 경험이었어. 나는 여전히 게걸스럽게 먹어치울 뿐인, 한낱 경험일 뿐…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Contem_11016.json :: dataList[id=battle_defeat_11016_1].dlg
   limit: do 150 znaków
   EN: ... I am once again reduced to an experience. I am still nothing more than an experience that ravenously devours...
   PL: …I tym razem byłem doświadczeniem. Wciąż jestem tylko doświadczeniem, które łapczywie wszystko pożera…

## [000] Wedge Office Fixer — Sinclair — 쐐기 사무소 해결사
- ID Tożsamości: `11017` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: wydarzenie 9110 · HP bazowe: 72 · szybkość: 3–5 / 3–6 / 4–6 / 4–6
- odporności: Slash ×1 (Normal), Penetrate ×0,5 (Endured), Hit ×2 (Fatal) · słowa kluczowe: Poise, Tremor

386. [Karta Tożsamości — tytuł] 쐐기 사무소\n해결사
   źródło: Personalities.json :: dataList[id=11017].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Wedge Office\nFixer
   PL: Fikser\nBiura Klin
387. [Karta Tożsamości — nazwa] 싱클레어
   źródło: Personalities.json :: dataList[id=11017].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Karta Tożsamości — nazwa z tytułem] 싱클레어
   źródło: Personalities.json :: dataList[id=11017].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
389. [Karta Tożsamości — opis] 싱클레어의 열일곱번째 인격
   źródło: Personalities.json :: dataList[id=11017].desc
   limit: do 120 znaków
   EN: Sinclair’s 17th Identity
   PL: Siedemnasta Tożsamość Sinclaira
390. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 격돌
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=1].name ; dataList[id=1101701].levelList[level=2].name ; dataList[id=1101701].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Penetrate · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Collision
   PL: Zderzenie
391. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] [Breath] 1 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [WhenUse], [Breath], [ComboSkill], [BattleFieldKnow]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [WhenUse] Gain 1 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once
   PL: [WhenUse] Zyskuje: [Breath] 1\n[ComboSkill]: Przy rezonansie z umiejętnością Don Quixote, Fikserki <noparse>Biura Klin</noparse>, działa, co następuje (1 raz na turę)\n- [WhenUse] Siła starcia +1\n- [WhenUse] Zyskuje: [BattleFieldKnow] 1\n- [WhenUse] 1 ponowne użycie ostatniej monety
392. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
393. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1101701].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1101701].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
394. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [ReUseOnSucceedAttack] [WedgeMarkYellow] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1101701].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1101701].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [WedgeMarkYellow]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [WedgeMarkYellow] = 쐐기 - 돈키호테 / Wedge - Don Quixote
   EN: [ReUseOnSucceedAttack] Inflict 1 [WedgeMarkYellow]
   PL: [ReUseOnSucceedAttack] Nakłada: [WedgeMarkYellow] 1
395. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WhenUse] [Breath] <style="highlight">2</style> 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">2</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=2].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, <noparse>, </noparse>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max 2)</style>\n[WhenUse] Gain <style="highlight">2</style> [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">2</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once
   PL: <style="highlight">[WhenUse] Za każde 4 pkt sumy mocy [Breath] na sobie i mocy [Vibration] celu: moc końcowa +1 (maks. 2)</style>\n[WhenUse] Zyskuje: [Breath] <style="highlight">2</style>\n[ComboSkill]: Przy rezonansie z umiejętnością Don Quixote, Fikserki <noparse>Biura Klin</noparse>, działa, co następuje (1 raz na turę)\n- [WhenUse] Siła starcia +<style="highlight">2</style>\n- [WhenUse] Zyskuje: [BattleFieldKnow] 1\n- [WhenUse] 1 ponowne użycie ostatniej monety
396. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] <style="highlight">2</style> 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=2].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 113 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +2\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 마지막 코인 1회 재사용
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, <noparse>, </noparse>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Vibration] Potency on target) (max <style="highlight">3</style>)\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +2\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Reuse the final Coin once
   PL: [WhenUse] Za każde 4 pkt sumy mocy [Breath] na sobie i mocy [Vibration] celu: moc końcowa +1 (maks. <style="highlight">3</style>)\n[WhenUse] Zyskuje: [Breath] 2\n[ComboSkill]: Przy rezonansie z umiejętnością Don Quixote, Fikserki <noparse>Biura Klin</noparse>, działa, co następuje (1 raz na turę)\n- [WhenUse] Siła starcia +2\n- [WhenUse] Zyskuje: [BattleFieldKnow] 1\n- [WhenUse] 1 ponowne użycie ostatniej monety
398. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101701].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
399. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 여세를 몰아
   źródło: Skills_personality-10.json :: dataList[id=1101702].levelList[level=1].name ; dataList[id=1101702].levelList[level=2].name ; dataList[id=1101702].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Penetrate · moc bazowa: 4 · monety: 3 (+4)
   limit: do 50 znaków
   EN: Riding the Tide of the Offensive
   PL: Na fali natarcia
400. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] [Breath] 2 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101702].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Gain 2 [Breath]
   PL: [WhenUse] Zyskuje: [Breath] 2
401. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-10.json :: dataList[id=1101702].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1101702].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1101702].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
403. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [Breath] <style="highlight">3</style> 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101702].levelList[level=2].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1</style>\n[WhenUse] Gain <style="highlight">3</style> [Breath]
   PL: <style="highlight">[WhenUse] Przy sumie mocy [Breath] na sobie i [Vibration] celu 6+: moc monety +1</style>\n[WhenUse] Zyskuje: [Breath] <style="highlight">3</style>
404. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] <style="highlight">2</style> 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101702].levelList[level=2].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 113 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
405. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 1 — opis] <style="highlight">자신의 [BattleFieldKnow] 1당, 피해량 +5% (최대 15%)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101702].levelList[level=2].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [BattleFieldKnow]
   znaczenie tagów: [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: <style="highlight">Deal +5% damage for every [BattleFieldKnow] on self (max 15%)</style>
   PL: <style="highlight">Za każdy punkt efektu [BattleFieldKnow] na sobie: obrażenia +5% (maks. 15%)</style>
406. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 3 얻음<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101702].levelList[level=4].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 3 [Breath] <style="highlight"></style>
   PL: [WhenUse] Przy sumie mocy [Breath] na sobie i [Vibration] celu 6+: moc monety +1\n[WhenUse] Zyskuje: [Breath] 3<style="highlight"></style>
407. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101702].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
408. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 1 — opis] 자신의 [BattleFieldKnow] 1당, 피해량 +5% (최대 <style="highlight">20%</style>)
   źródło: Skills_personality-10.json :: dataList[id=1101702].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [BattleFieldKnow]
   znaczenie tagów: [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: Deal +5% damage for every [BattleFieldKnow] on self (max <style="highlight">20</style>%)
   PL: Za każdy punkt efektu [BattleFieldKnow] na sobie: obrażenia +5% (maks. <style="highlight">20%</style>)
409. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 창 휩쓸기
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=3].name ; dataList[id=1101703].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Speared Sweep
   PL: Zamach włócznią
410. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +20%
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=3].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +20% damage
   PL: [WhenUse] Przy sumie mocy [Breath] na sobie i [Vibration] celu 6+: moc monety +1\n[WhenUse] Zyskuje: [Breath] 2\n[ComboSkill]: Przy rezonansie z umiejętnością Don Quixote, Fikserki <noparse>Biura Klin</noparse>, działa, co następuje (1 raz na turę)\n- [WhenUse] Siła starcia +1\n- [WhenUse] Zyskuje: [BattleFieldKnow] 1\n- [WhenUse] Obrażenia +20%
411. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101703].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 4 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 4
412. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1101703].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
413. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] 자신의 [BattleFieldKnow] 1당, 피해량 +10% (최대 40%)
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1101703].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BattleFieldKnow]
   znaczenie tagów: [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: Deal +10% damage for every [BattleFieldKnow] on self (max 40%)
   PL: Za każdy punkt efektu [BattleFieldKnow] na sobie: obrażenia +10% (maks. 40%)
414. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 2 — opis] 대상이 [Switch_Vibration]이나 [FusionVibration] 상태면, 피해량 +20%
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Switch_Vibration], [FusionVibration]
   znaczenie tagów: [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: If target is in either [Switch_Vibration] or [FusionVibration] states, deal +20% damage
   PL: Jeśli cel ma efekt [Switch_Vibration] lub [FusionVibration]: obrażenia +20%
415. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 대상이 [Switch_Vibration] 상태가 아니면, [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=1101703].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Switch_Vibration], [VibrationCollapse]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay
   EN: [OnSucceedAttack] If target isn't in an [Switch_Vibration] state, trigger [Switch_Vibration] into [VibrationCollapse]
   PL: [OnSucceedAttack] Jeśli cel nie ma efektu [Switch_Vibration], wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationCollapse])
416. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=3].coinlist[#3].coindescs[#3].desc ; dataList[id=1101703].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
417. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">30%</style>
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=4].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <style="highlight">, </style>, \n, [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">30</style>% damage
   PL: [WhenUse] Przy sumie mocy [Breath] na sobie i [Vibration] celu 6+: moc monety +1\n[WhenUse] Zyskuje: [Breath] 2\n[ComboSkill]: Przy rezonansie z umiejętnością Don Quixote, Fikserki <noparse>Biura Klin</noparse>, działa, co następuje (1 raz na turę)\n- [WhenUse] Siła starcia +<style="highlight">3</style>\n- [WhenUse] Zyskuje: [BattleFieldKnow] 1\n- [WhenUse] Obrażenia +<style="highlight">30%</style>
418. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] 대상이 [Switch_Vibration]이나 [FusionVibration] 상태면, 피해량 +<style="highlight">30%</style>
   źródło: Skills_personality-10.json :: dataList[id=1101703].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Switch_Vibration], [FusionVibration]
   znaczenie tagów: [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: If target is in either [Switch_Vibration] or [FusionVibration] states, deal +<style="highlight">30</style>% damage
   PL: Jeśli cel ma efekt [Switch_Vibration] lub [FusionVibration]: obrażenia +<style="highlight">30%</style>
419. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 빠르고 확실하게 꿰뚫어주마
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].name ; dataList[id=1101705].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 5 · monety: 3 (+5)
   limit: do 50 znaków
   EN: I'll Run You Through Quick & True
   PL: Przebiję cię szybko i pewnie
420. [Umiejętność 4 (×0) (ulepszenie 3) — opis] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkYellow] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +1\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +20%\n[EndSkill] 대상의 [WedgeMarkYellow] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [WedgeMarkYellow], [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow], [EndSkill], [ComboWedge]
   znaczenie tagów: [WedgeMarkYellow] = 쐐기 - 돈키호테 / Wedge - Don Quixote; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis; [EndSkill] = [공격 종료시] / [Attack End]; [ComboWedge] = 승기 / Momentum
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkYellow] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +1\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +20% damage\n[EndSkill] Remove all [WedgeMarkYellow] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL: Także aktywowana zamiast umiejętności obronnej liczy się jako umiejętność ataku: nie obejmują jej zmiany mocy obrony, obejmują zmiany mocy ataku\nZa każde 2 pkt efektu [WedgeMarkYellow] celu: siła starcia +1 (maks. 4)\n[WhenUse] Jeśli suma mocy [Breath] na sobie i mocy [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zyskuje: [Breath] 2\n[ComboSkill]: Przy rezonansie z umiejętnością Don Quixote, Fikserki <noparse>Biura Klin</noparse>, działa, co następuje (1 raz na turę)\n- [WhenUse] Siła starcia +1\n- [WhenUse] Zyskuje: [BattleFieldKnow] 1\n- [WhenUse] Obrażenia +20%\n[EndSkill] [WedgeMarkYellow] celu całkowicie znika\n[EndSkill] Sojusznicza Tożsamość Outis, szefa <noparse>Biura Klin</noparse>: [ComboWedge] +3
421. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101705].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Breath] 4 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1101705].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 411 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
423. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101705].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1101705].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 412 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
425. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1101705].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] 자신의 [BattleFieldKnow] 1당, 피해량 +10% (최대 40%)
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1101705].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 413 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
427. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — podsumowanie] [BattleFieldKnow]에 비례하여 피해량이 증가
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#2].coindescs[#1].summary ; dataList[id=1101705].levelList[level=4].coinlist[#2].coindescs[#1].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BattleFieldKnow]
   znaczenie tagów: [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: Deal more damage based on [BattleFieldKnow]
   PL: Obrażenia rosną proporcjonalnie do efektu [BattleFieldKnow]
428. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] 대상이 [Switch_Vibration]이나 [FusionVibration] 상태면, 피해량 +30%
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1101705].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Switch_Vibration], [FusionVibration]
   znaczenie tagów: [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: If target is in either [Switch_Vibration] or [FusionVibration] states, deal +30% damage
   PL: Jeśli cel ma efekt [Switch_Vibration] lub [FusionVibration]: obrażenia +30%
429. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 3 — podsumowanie] 피해량 +30%
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#2].coindescs[#2].summary ; dataList[id=1101705].levelList[level=4].coinlist[#2].coindescs[#2].summary
   limit: do 120 znaków
   EN: Damage +30%
   PL: Obrażenia +30%
430. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1101705].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Ponowne użycie tej monety (1 raz na umiejętność)
431. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 5 — opis] [ReUseOnSucceedAttack] 대상이 [Switch_Vibration] 상태가 아니면, [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#2].coindescs[#4].desc ; dataList[id=1101705].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [Switch_Vibration], [VibrationCollapse]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay
   EN: [ReUseOnSucceedAttack] If target isn't in an [Switch_Vibration] state, trigger [Switch_Vibration] into [VibrationCollapse]
   PL: [ReUseOnSucceedAttack] Jeśli cel nie ma efektu [Switch_Vibration], wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationCollapse])
432. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 5 — podsumowanie] [ReUseOnSucceedAttack] [VibrationCollapse]로 [Switch_Vibration]
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#2].coindescs[#4].summary ; dataList[id=1101705].levelList[level=4].coinlist[#2].coindescs[#4].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [VibrationCollapse], [Switch_Vibration]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [ReUseOnSucceedAttack] Trigger [Switch_Vibration] into [VibrationCollapse]
   PL: [ReUseOnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationCollapse])
433. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 6 — opis] [ReUseOnSucceedAttack] 이 코인 최종 피해량의 (대상의 [WedgeMarkYellow] x 6)%만큼 관통 피해 (최대 48%)
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#2].coindescs[#5].desc ; dataList[id=1101705].levelList[level=4].coinlist[#2].coindescs[#5].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [WedgeMarkYellow]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [WedgeMarkYellow] = 쐐기 - 돈키호테 / Wedge - Don Quixote
   EN: [ReUseOnSucceedAttack] Deal Pierce damage equal to ([WedgeMarkYellow] on target x 6)% of this Coin's final damage (max 48%)
   PL: [ReUseOnSucceedAttack] Obrażenia od Przebicia równe ([WedgeMarkYellow] celu x 6)% końcowych obrażeń tej monety (maks. 48%)
434. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 6 — podsumowanie] [ReUseOnSucceedAttack] 대상의 [WedgeMarkYellow]에 비례하여 관통 피해
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#2].coindescs[#5].summary ; dataList[id=1101705].levelList[level=4].coinlist[#2].coindescs[#5].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [WedgeMarkYellow]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [WedgeMarkYellow] = 쐐기 - 돈키호테 / Wedge - Don Quixote
   EN: [ReUseOnSucceedAttack] Deal Pierce damage based on [WedgeMarkYellow] on target
   PL: [ReUseOnSucceedAttack] Obrażenia od Przebicia proporcjonalne do efektu [WedgeMarkYellow] celu
435. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 7 — opis] [ReUseOnSucceedAttack] [VibrationExplosion] 2회. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=3].coinlist[#2].coindescs[#6].desc ; dataList[id=1101705].levelList[level=4].coinlist[#2].coindescs[#6].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [ReUseOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [ReUseOnSucceedAttack] = [재사용 적중시] / [Reuse - On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [ReUseOnSucceedAttack] Trigger [VibrationExplosion] 2 times; then, reduce target's [Vibration] Count by 2
   PL: [ReUseOnSucceedAttack] Wywołuje: [VibrationExplosion] (2 razy). [Vibration] celu: licznik -2
436. [Umiejętność 4 (×0) (ulepszenie 4) — opis] 이 스킬은 수비 스킬 대신 발동해도 공격 스킬로 취급되어, 수비 위력 변경 효과를 받지 않고, 공격 위력 변경 효과가 적용됨\n대상의 [WedgeMarkYellow] 2당, 합 위력 +1 (최대 4)\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Vibration] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] [Breath] 2 얻음\n[ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테의 스킬과 공명 시 아래 효과 발동 (턴당 1회)\n- [WhenUse] 합 위력 +<style="highlight">3</style>\n- [WhenUse] [BattleFieldKnow] 1 얻음\n- [WhenUse] 피해량 +<style="highlight">30%</style>\n[EndSkill] 대상의 [WedgeMarkYellow] 전부 소멸\n[EndSkill] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedge] 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101705].levelList[level=4].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <style="highlight">, </style>, \n, [WedgeMarkYellow], [WhenUse], [Breath], [Vibration], [ComboSkill], [BattleFieldKnow], [EndSkill], [ComboWedge]
   znaczenie tagów: [WedgeMarkYellow] = 쐐기 - 돈키호테 / Wedge - Don Quixote; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor; [ComboSkill] = 연 / Joint Combo; [BattleFieldKnow] = 전장 파악 / Field Analysis; [EndSkill] = [공격 종료시] / [Attack End]; [ComboWedge] = 승기 / Momentum
   EN: This Skill counts as an Attack Skill even when it activates instead of a Defense Skill; this Skill is unaffected by Defense Power-changing effects, and is instead affected by Attack Power-changing effects\nClash Power +1 for every 2 [WedgeMarkYellow] on target (max 4)\n[WhenUse] At 6+ ([Breath] Potency on self + [Vibration] Potency on target), Coin Power +1\n[WhenUse] Gain 2 [Breath]\n[ComboSkill]: Upon Reson. with <noparse>Wedge Office</noparse> Fixer Don Quixote's Skills, gain the following effects (once per turn):\n- [WhenUse] Clash Power +<style="highlight">3</style>\n- [WhenUse] Gain 1 [BattleFieldKnow]\n- [WhenUse] Deal +<style="highlight">30</style>% damage\n[EndSkill] Remove all [WedgeMarkYellow] on target\n[EndSkill] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 3 [ComboWedge]
   PL: Także aktywowana zamiast umiejętności obronnej liczy się jako umiejętność ataku: nie obejmują jej zmiany mocy obrony, obejmują zmiany mocy ataku\nZa każde 2 pkt efektu [WedgeMarkYellow] celu: siła starcia +1 (maks. 4)\n[WhenUse] Jeśli suma mocy [Breath] na sobie i mocy [Vibration] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zyskuje: [Breath] 2\n[ComboSkill]: Przy rezonansie z umiejętnością Don Quixote, Fikserki <noparse>Biura Klin</noparse>, działa, co następuje (1 raz na turę)\n- [WhenUse] Siła starcia +<style="highlight">3</style>\n- [WhenUse] Zyskuje: [BattleFieldKnow] 1\n- [WhenUse] Obrażenia +<style="highlight">30%</style>\n[EndSkill] [WedgeMarkYellow] celu całkowicie znika\n[EndSkill] Sojusznicza Tożsamość Outis, szefa <noparse>Biura Klin</noparse>: [ComboWedge] +3
437. [Obrona (ulepszenia 1,3,4) — nazwa] 숨 고르기
   źródło: Skills_personality-10.json :: dataList[id=1101704].levelList[level=1].name ; dataList[id=1101704].levelList[level=3].name ; dataList[id=1101704].levelList[level=4].name
   kontekst: grzech: Pride · typ: obrona: unik · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Catch Breath
   PL: Złapanie oddechu
438. [Obrona (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력이 6 이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] 1 얻음 (턴당 3회)\n[OnBattleEnd] 이번 턴에 스킬 효과로 [BattleFieldKnow]을 얻지 못했으면, [BattleFieldKnow] 1 얻음 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101704].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [OnSucceedEvade], [OnBattleEnd], [BattleFieldKnow]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [OnBattleEnd] = [전투 종료 시] / [Combat End]; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain 1 [Breath] (3 times per turn)\n[OnBattleEnd] If this unit could not gain [BattleFieldKnow] from Skill effects this turn, gain 1 [BattleFieldKnow] (once per turn)
   PL: [WhenUse] Jeśli moc [Breath] na sobie wynosi co najmniej 6: moc monety +1\n[OnSucceedEvade] Zyskuje: [Breath] 1 (3 razy na turę)\n[OnBattleEnd] Bez [BattleFieldKnow] z efektów umiejętności w tej turze zyskuje: [BattleFieldKnow] 1 (1 raz na turę)
439. [Obrona (ulepszenie 3) — opis] <style="highlight">[StartBattle] 대상의 [WedgeMarkYellow]가 4 이상이면, 대신 ‘빠르고 확실하게 꿰뚫어주마’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)</style>\n[WhenUse] 자신의 [Breath] 위력이 6 이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] <style="highlight">2</style> 얻음 (턴당 3회)\n[OnBattleEnd] 이번 턴에 스킬 효과로 [BattleFieldKnow]을 얻지 못했으면, [BattleFieldKnow] 1 얻음 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101704].levelList[level=3].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [WedgeMarkYellow], [WhenUse], [Breath], [OnSucceedEvade], [OnBattleEnd], [BattleFieldKnow]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WedgeMarkYellow] = 쐐기 - 돈키호테 / Wedge - Don Quixote; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [OnBattleEnd] = [전투 종료 시] / [Combat End]; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: <style="highlight">[StartBattle] If target has 4+ [WedgeMarkYellow], activate "I'll Run You Through Quick & True" instead (once per turn; can activate for Unopposed Attacks)</style>\n[WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain <style="highlight">2</style> [Breath] (3 times per turn)\n[OnBattleEnd] If this unit could not gain [BattleFieldKnow] from Skill effects this turn, gain 1 [BattleFieldKnow] (once per turn)
   PL: <style="highlight">[StartBattle] Jeśli [WedgeMarkYellow] celu wynosi co najmniej 4, zamiast tego aktywuje się jako ‘Przebiję cię szybko i pewnie’ (1 raz na turę, działa też przy ataku jednostronnym)</style>\n[WhenUse] Jeśli moc [Breath] na sobie wynosi co najmniej 6: moc monety +1\n[OnSucceedEvade] Zyskuje: [Breath] <style="highlight">2</style> (3 razy na turę)\n[OnBattleEnd] Bez [BattleFieldKnow] z efektów umiejętności w tej turze zyskuje: [BattleFieldKnow] 1 (1 raz na turę)
440. [Obrona (ulepszenie 4) — opis] [StartBattle] 대상의 [WedgeMarkYellow]가 4 이상이면, 대신 ‘빠르고 확실하게 꿰뚫어주마’로 발동됨 (턴당 1회, 이 효과는 일방 공격에도 발동함)\n[WhenUse] 자신의 [Breath] 위력이 6 이상이면, 코인 위력 +1\n[OnSucceedEvade] [Breath] 2 얻음 (턴당 3회)\n<style="highlight">[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)</style>\n[OnBattleEnd] 이번 턴에 스킬 효과로 [BattleFieldKnow]을 얻지 못했으면, [BattleFieldKnow] 1 얻음 (턴당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101704].levelList[level=4].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [WedgeMarkYellow], [WhenUse], [Breath], [OnSucceedEvade], [Agility], [OnBattleEnd], [BattleFieldKnow]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [WedgeMarkYellow] = 쐐기 - 돈키호테 / Wedge - Don Quixote; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Agility] = 신속 / Haste; [OnBattleEnd] = [전투 종료 시] / [Combat End]; [BattleFieldKnow] = 전장 파악 / Field Analysis
   EN: [StartBattle] If target has 4+ [WedgeMarkYellow], activate "I'll Run You Through Quick & True" instead (once per turn; can activate for Unopposed Attacks)\n[WhenUse] At 6+ [Breath] Potency, Coin Power +1\n[OnSucceedEvade] Gain 2 [Breath] (3 times per turn)\n<style="highlight">[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)</style>\n[OnBattleEnd] If this unit could not gain [BattleFieldKnow] from Skill effects this turn, gain 1 [BattleFieldKnow] (once per turn)
   PL: [StartBattle] Jeśli [WedgeMarkYellow] celu wynosi co najmniej 4, zamiast tego aktywuje się jako ‘Przebiję cię szybko i pewnie’ (1 raz na turę, działa też przy ataku jednostronnym)\n[WhenUse] Jeśli moc [Breath] na sobie wynosi co najmniej 6: moc monety +1\n[OnSucceedEvade] Zyskuje: [Breath] 2 (3 razy na turę)\n<style="highlight">[OnSucceedEvade] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)</style>\n[OnBattleEnd] Bez [BattleFieldKnow] z efektów umiejętności w tej turze zyskuje: [BattleFieldKnow] 1 (1 raz na turę)
441. [Pasywka bojowa (od ulepszenia 1) — nazwa] 돈키호테 씨… 집중 좀 해요.
   źródło: Passives.json :: dataList[id=1101702].name
   limit: do 70 znaków
   EN: Don Quixote... Please focus on the task at hand.
   PL: Don Quixote… proszę się skupić.
442. [Pasywka bojowa (od ulepszenia 1) — opis] 편성창에서\n- <noparse>쐐기 사무소</noparse> 해결사 싱클레어를 편성하면, 자동으로 돈키호테의 인격이 <noparse>쐐기 사무소</noparse> 해결사 돈키호테로 편성됨\n- <noparse>쐐기 사무소</noparse> 해결사 돈키호테가 편성 해제되면, 자동으로 싱클레어의 인격이 <noparse>쐐기 사무소</noparse> 해결사가 아닌 가장 최근 편성했던 인격으로 편성됨 (편성창 진입 시점에 이미 <noparse>쐐기 사무소</noparse> 해결사 인격으로 편성된 상태라면, 편성 해제될 때 LCB 수감자 싱클레어로 편성됨)\n\n턴 시작 시부터 전투 시작 전까지 자신의 속도가 아군 <noparse>쐐기 사무소</noparse> 해결사 돈키호테 인격의 속도보다 느리면, 속도가 같아지도록 자신의 속도가 증가함 (둘 중 하나라도 정신력이 -45이거나 속도 고정 효과가 있으면, 이 효과는 발동하지 않음)
   źródło: Passives.json :: dataList[id=1101702].desc
   limit: do 990 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n
   EN: In the Team Loadout menu:\n- Equipping <noparse>Wedge Office</noparse> Fixer Sinclair automatically equips Don Quixote's Identity as <noparse>Wedge Office</noparse> Fixer Don Quixote\n- When <noparse>Wedge Office</noparse> Fixer Don Quixote is unequipped, automatically equip the most recently equipped Identity that isn't <noparse>Wedge Office</noparse> Fixer Sinclair (If <noparse>Wedge Office</noparse> Fixer Sinclair Identity was already equipped when entering the Team Loadout menu, removing this Identity will automatically equip the LCB Sinner Sinclair Identity instead)\n\nFrom Turn Start ~ before Combat Start: If this unit's Speed is slower than allied <noparse>Wedge Office</noparse> Fixer Don Quixote Identity's Speed, become faster until their Speed values are equal (this effect does not activate if either of the two Identities is at -45 SP, or is under an effect that fixes their Speed)
   PL: W oknie składu\n- Wystawienie Sinclaira, Fiksera <noparse>Biura Klin</noparse>, automatycznie wystawia Don Quixote w Tożsamości Fiksera <noparse>Biura Klin</noparse>\n- Po wycofaniu Don Quixote, Fikserki <noparse>Biura Klin</noparse>, ze składu automatycznie wystawia Sinclaira w ostatnio wystawionej Tożsamości innej niż Fikser <noparse>Biura Klin</noparse> (jeśli przy otwarciu okna składu Tożsamość Fiksera <noparse>Biura Klin</noparse> była już wystawiona, po wycofaniu wystawia Sinclaira, Grzesznika LCB)\n\nOd początku tury do początku walki: jeśli własna szybkość jest niższa niż szybkość sojuszniczej Tożsamości Don Quixote, Fikserki <noparse>Biura Klin</noparse>, rośnie tak, by się z nią zrównać (efekt nie działa, gdy któreś z dwojga ma -45 pkt Poczytalności lub efekt blokujący szybkość)
443. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 편성 시 돈키호테의 인격이 자동으로 함께 편성됨\n자신의 속도가 돈키호테보다 느리면 속도가 같아지도록 증가
   źródło: Passives.json :: dataList[id=1101702].summary
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When Deployed, automatically Deploy the counterpart Identity for Don Quixote\nIf this unit's Speed is slower than Don Quixote's, become faster until their Speed values are equal
   PL: Przy wystawieniu automatycznie wystawia też Tożsamość Don Quixote\nJeśli własna szybkość jest niższa niż Don Quixote, rośnie, by się z nią zrównać
444. [Pasywka bojowa (od ulepszenia 1) — nazwa] 쐐기 박기
   źródło: Passives.json :: dataList[id=1101703].name
   limit: do 40 znaków
   EN: Wedge Drive
   PL: Wbicie klina
445. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시 [BattleFieldKnow] 1 얻음\n\n아래 조건 중 하나라도 만족 시, 메인 타겟에게 [WedgeMarkGreen] 1 부여 (턴당 1회)\n- 메인 타겟에게 공격 스킬로 마지막 코인 적중 시\n- 자신의 회피 스킬로 공격자의 스킬의 모든 코인을 회피 성공할 시
   źródło: Passives.json :: dataList[id=1101703].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [BattleFieldKnow], [WedgeMarkGreen]
   znaczenie tagów: [BattleFieldKnow] = 전장 파악 / Field Analysis; [WedgeMarkGreen] = 쐐기 - 싱클레어 / Wedge - Sinclair
   EN: Turn Start: Gain 1 [BattleFieldKnow]\n\nIf any of the following conditions are met, inflict 1 [WedgeMarkGreen] on the main target (once per turn)\n- On final Coin Hit using an Attack Skill against the main target\n- Upon using this unit's Evade Skill to successfully evade all of the attacker's Coins
   PL: Na początku tury zyskuje: [BattleFieldKnow] 1\n\nPo spełnieniu choć jednego z warunków nakłada na główny cel: [WedgeMarkGreen] 1 (1 raz na turę)\n- Trafienie głównego celu ostatnią monetą umiejętności ataku\n- Udany unik własną umiejętnością przed wszystkimi monetami umiejętności atakującego
446. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 턴 시작 시 [BattleFieldKnow] 얻음\n조건 만족 시, 메인 타겟에게 [WedgeMarkGreen] 부여
   źródło: Passives.json :: dataList[id=1101703].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [BattleFieldKnow], [WedgeMarkGreen]
   znaczenie tagów: [BattleFieldKnow] = 전장 파악 / Field Analysis; [WedgeMarkGreen] = 쐐기 - 싱클레어 / Wedge - Sinclair
   EN: Turn Start: Gain [BattleFieldKnow]\nWhen conditions are met, inflict [WedgeMarkGreen] on the main target
   PL: Na początku tury zyskuje: [BattleFieldKnow]\nPo spełnieniu warunku nakłada na główny cel: [WedgeMarkGreen]
447. [Pasywka bojowa (od ulepszenia 1) — nazwa] 새벽에 등을 맞대고
   źródło: Passives.json :: dataList[id=1101704].name
   limit: do 50 znaków
   EN: Back-to-back in Dawnbreak's Light
   PL: Plecami do siebie w blasku świtu
448. [Pasywka bojowa (od ulepszenia 1) — opis] 아군 <noparse>새벽 사무소</noparse> 해결사 파우스트 인격이 ‘정오의 해체’ 스킬 사용 시, 해당 스킬의 2코인이 아래 효과 얻음 (턴당 1회)\n- [ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어\n· [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가\n· [OnSucceedAttack] [Vibration] 2 부여\n· [OnSucceedAttack] [WedgeMarkGreen] 1 부여\n· [OnSucceedAttack] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedgeDawn] 1 증가
   źródło: Passives.json :: dataList[id=1101704].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [ComboSkill], [OnSucceedAttack], [Combustion], [Vibration], [WedgeMarkGreen], [ComboWedgeDawn]
   znaczenie tagów: [ComboSkill] = 연 / Joint Combo; [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WedgeMarkGreen] = 쐐기 - 싱클레어 / Wedge - Sinclair; [ComboWedgeDawn] = 새벽의 유대 / Dawn's Camaraderie
   EN: When the allied <noparse>Dawn Office</noparse> Fixer Faust Identity uses the "Dismemberment at High Noon" Skill, the Skill's Coin 2 gains the following effects (once per turn):\n- [ComboSkill]: <noparse>Wedge Office</noparse> Fixer Sinclair\n  · [OnSucceedAttack] Inflict 2 [Combustion] and +2 [Combustion] Count\n  · [OnSucceedAttack] Inflict 2 [Vibration]\n  · [OnSucceedAttack] Inflict 1 [WedgeMarkGreen]\n  · [OnSucceedAttack] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 1 [ComboWedgeDawn]
   PL: Gdy sojusznicza Tożsamość Faust, Fikserki <noparse>Biura Jutrzenka</noparse>, używa umiejętności ‘Rozczłonkowanie w samo południe’, jej 2. moneta zyskuje poniższe efekty (1 raz na turę)\n- [ComboSkill]: Sinclair, Fikser <noparse>Biura Klin</noparse>\n· [OnSucceedAttack] Nakłada: [Combustion] 2 (licznik +2)\n· [OnSucceedAttack] Nakłada: [Vibration] 2\n· [OnSucceedAttack] Nakłada: [WedgeMarkGreen] 1\n· [OnSucceedAttack] U sojuszniczej Tożsamości Szefa <noparse>Biura Klin</noparse> Outis: [ComboWedgeDawn] +1
449. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 협공 시 ‘정오의 해체’ 2코인 적중 시 [Combustion], [Vibration], [WedgeMarkGreen] 부여, [Combustion] 횟수 증가, 오티스의 [ComboWedgeDawn] 증가
   źródło: Passives.json :: dataList[id=1101704].summary
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: [Combustion], [Vibration], [WedgeMarkGreen], [ComboWedgeDawn]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [WedgeMarkGreen] = 쐐기 - 싱클레어 / Wedge - Sinclair; [ComboWedgeDawn] = 새벽의 유대 / Dawn's Camaraderie
   EN: On Combo Attack, On Hit using the "Dismemberment at High Noon" Skill's Coin 2, inflict [Combustion], [Vibration], [WedgeMarkGreen], and [Combustion] Count; Outis gains [ComboWedgeDawn]
   PL: We wspólnym ataku trafienie 2. monetą ‘Rozczłonkowania w samo południe’ nakłada: [Combustion], [Vibration], [WedgeMarkGreen], zwiększa licznik efektu [Combustion]; u Outis rośnie [ComboWedgeDawn]
450. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Sloth, posiadane 2× Pride) — nazwa] 도시의 사냥꾼
   źródło: Passives.json :: dataList[id=1101701].name
   limit: do 40 znaków
   EN: Hunters of the City
   PL: Łowcy Miasta
451. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Sloth, posiadane 2× Pride) — opis] 전투 종료 시 자신의 [Breath] 위력이 10 이상이면, 다음 턴에 [Agility] 1 얻음\n\n자신의 [Breath] 위력이 20을 초과했으면, 기본 스킬로 가하는 크리티컬 피해량 +(초과한 수치)% (최대 15%)
   źródło: Passives.json :: dataList[id=1101701].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Agility]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste
   EN: Combat End: At 10+ [Breath] Potency, gain 1 [Agility] next turn\n\nAt more than 20 [Breath] Potency, Base Skills deal +(excess Potency)% damage on Critical Hit (max 15%)
   PL: Jeśli na koniec walki moc [Breath] na sobie wynosi co najmniej 10, zyskuje na następną turę: [Agility] 1\n\nJeśli moc [Breath] na sobie przekracza 20, obrażenia krytyczne umiejętności bazowych +(nadwyżka)% (maks. 15%)
452. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Sloth, posiadane 2× Pride) — podsumowanie] [Breath] 위력이 일정 수치 이상이면 다음 턴에 [Agility] 얻음\n[Breath] 위력이 일정 수치를 초과하면 기본 스킬로 가하는 크리티컬 피해량 증가[TabExplain]
   źródło: Passives.json :: dataList[id=1101701].summary
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Agility], [TabExplain]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste
   EN: At sufficient [Breath] Potency, gain [Agility] next turn\nAt excess [Breath] Potency, Base Skills deal more damage on Critical Hit
   PL: Gdy moc [Breath] osiągnie określony próg, zyskuje na następną turę: [Agility]\nGdy moc [Breath] przekroczy określony próg, rosną obrażenia krytyczne umiejętności bazowych[TabExplain]
453. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Sloth, posiadane 2× Pride) — tekst klimatyczny] 도시의 밤거리는 언제나 비열하고 야만적인 것들로 우글거린다.\n인생 역전을 노리는 쥐들부터 복수를 꿈꾸는 뒷골목 주민, 이권을 다투는 조직들과 손가락 그리고 청소부까지.\n그렇기에 밤에 이루어지는 의뢰는 대개 보수가 높음에도 인기가 없다.\n하지만 그런 심야의 의뢰를 기회로 여기는 자들도 있다.\n뛰어난 상황 판단 능력과 우환을 남기지 않는 신속하고 빈틈없는 마무리.\n그 두 가지를 무기로 쐐기 사무소는 매번 살아남아 높은 보수를 챙겨 왔다.
   źródło: Passives.json :: dataList[id=1101701].flavor
   limit: do 1020 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The streets of the City are never short of vile and savage company after dark. Rats desperate to turn their lives around, denizens of the Backstreets harboring dreams of revenge, Syndicates and Fingers embroiled in struggles over their interests... and, of course, the Sweepers.\n\nFor all the fortunes to be made from working after sundown, few Fixers are eager to accept such contracts. There are, however, those who find their greatest opportunities precisely where others dare not tread.\n\nThe discernment to read any situation with remarkable precision. The swiftness and thoroughness to bring a job to its conclusion without inviting further trouble. With these two qualities as its greatest assets, Wedge Office has weathered every contract and walked away with the handsome compensation that follows.
   PL: Nocne ulice Miasta zawsze roją się od tego, co podłe i dzikie.\nSzczury marzące o odmianie losu, mieszkańcy Zaułków śniący o zemście, Syndykaty i Palce szarpiące się o zyski, a do tego jeszcze Zamiatacze.\nDlatego zlecenia wykonywane nocą, choć zwykle sowicie płatne, nie cieszą się wzięciem.\nSą jednak tacy, którzy w owych północnych zleceniach widzą swoją szansę.\nZnakomity zmysł oceny sytuacji i szybkie, szczelne domknięcie sprawy, po którym nie zostaje żadne zmartwienie.\nUzbrojone w te dwie rzeczy Biuro Klin za każdym razem wychodziło cało i zgarniało sowitą zapłatę.
454. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Sloth, posiadane 2× Pride) — nazwa] 도시의 사냥꾼
   źródło: Passives.json :: dataList[id=1101711].name
   (powtórzenie elementu 450 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
455. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Sloth, posiadane 2× Pride) — opis] 전투 종료 시 자신의 [Breath] 위력이 10 이상이면, 다음 턴에 [Agility] 1 얻음\n\n자신의 [Breath] 위력이 20을 초과했으면, 기본 스킬로 가하는 크리티컬 피해량 +(초과한 수치)% (최대 25%)
   źródło: Passives.json :: dataList[id=1101711].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Agility]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste
   EN: Combat End: At 10+ [Breath] Potency, gain 1 [Agility] next turn\n\nAt more than 20 [Breath] Potency, Base Skills deal +(excess Potency)% damage on Critical Hit (max 25%)
   PL: Jeśli na koniec walki moc [Breath] na sobie wynosi co najmniej 10, zyskuje na następną turę: [Agility] 1\n\nJeśli moc [Breath] na sobie przekracza 20, obrażenia krytyczne umiejętności bazowych +(nadwyżka)% (maks. 25%)
456. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Sloth, posiadane 2× Pride) — podsumowanie] [Breath] 위력이 일정 수치 이상이면 다음 턴에 [Agility] 얻음\n[Breath] 위력이 일정 수치를 초과하면 기본 스킬로 가하는 크리티컬 피해량 증가[TabExplain]
   źródło: Passives.json :: dataList[id=1101711].summary
   (powtórzenie elementu 452 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
457. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Sloth, posiadane 2× Pride) — tekst klimatyczny] 도시의 밤거리는 언제나 비열하고 야만적인 것들로 우글거린다.\n인생 역전을 노리는 쥐들부터 복수를 꿈꾸는 뒷골목 주민, 이권을 다투는 조직들과 손가락 그리고 청소부까지.\n그렇기에 밤에 이루어지는 의뢰는 대개 보수가 높음에도 인기가 없다.\n하지만 그런 심야의 의뢰를 기회로 여기는 자들도 있다.\n뛰어난 상황 판단 능력과 우환을 남기지 않는 신속하고 빈틈없는 마무리.\n그 두 가지를 무기로 쐐기 사무소는 매번 살아남아 높은 보수를 챙겨 왔다.
   źródło: Passives.json :: dataList[id=1101711].flavor
   (powtórzenie elementu 453 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Pride) — nazwa] 보조 맞추기
   źródło: Passives.json :: dataList[id=1101721].name
   limit: do 40 znaków
   EN: Keeping Pace
   PL: Dotrzymywanie kroku
459. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Pride) — opis] 턴 종료 시 속도가 가장 느린 아군 인격 1명에게 다음 턴에 [Agility] 1 부여 (해결사 우선 부여)\n- 해당 아군 인격이 해결사면, 대신 다음 턴에 [Agility] 1, [AttackUp] 1 부여
   źródło: Passives.json :: dataList[id=1101721].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Agility], [AttackUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Turn End: Apply 1 [Agility] next turn on the allied Identity with the slowest Speed (prioritize "Fixer" Identities)\n- If the said Identity is a "Fixer", apply 1 [AttackUp] and 1 [Agility] next turn instead
   PL: Na koniec tury nakłada na następną turę na 1 najwolniejszą sojuszniczą Tożsamość: [Agility] 1 (Fikserzy mają pierwszeństwo)\n- Jeśli ta Tożsamość to Fikser, zamiast tego nakłada na następną turę: [Agility] 1, [AttackUp] 1
460. [Pasywka wsparcia (od ulepszenia 3, posiadane 4× Pride) — podsumowanie] 속도가 가장 느린 아군에게 다음 턴에 [Agility] 부여\n해당 아군이 해결사면 대신 다음 턴에 [Agility], [AttackUp] 부여
   źródło: Passives.json :: dataList[id=1101721].summary
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Agility], [AttackUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Apply [Agility] next turn for the slowest ally\nIf the said ally is a "Fixer", apply [Agility] and [AttackUp] next turn
   PL: Nakłada na następną turę na najwolniejszego sojusznika: [Agility]\nJeśli ten sojusznik to Fikser, zamiast tego nakłada na następną turę: [Agility], [AttackUp]
461. [Kwestia głosowa [get_11017_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=get_11017_1].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
462. [Kwestia głosowa [get_11017_1] (Identity Acquisition)] <color=#ffef23>본인의 창이 마지막 숨통을 꿰었으니 당연히 그 마지막 녀석은 본인의 공 아니겠는가? 싱클레어 군은 두명이고.</color> 뭔 헛소리예요? 둘이서 같이 찔렀는데! 2.5명씩이죠. 양심이 있나요?
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=get_11017_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: <size=80%><color=#ffef23>'Twas my spear that skewered the foe's throat last! Surely that kill is mine to claim? That leaves thee with two, young Sinclair. Fair's fair.</color>\nWhat kind of logic is that? We <i>both</i> ran that one through—so that's two and a half each. Seriously, how do you say that with a straight face?</size>
   PL: <color=#ffef23>Wszak to moja włócznia przebiła ostatni dech, przeto i ostatni łotr to moja zasługa, czyż nie? Mości Sinclair ma dwóch.</color> Co to za bzdury? Przebiliśmy go razem! Po dwa i pół. Ma pani w ogóle sumienie?
463. [Kwestia głosowa [lobby_morning_11017_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=lobby_morning_11017_1].desc
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Kwestia głosowa [lobby_morning_11017_1] (Morning Greeting)] <color=#ffef23>싱클레어 군!! 찬장에…! 시리얼 좀 내려주시게…! 아니, 대체 왜 저리 높이 올려둔겐가…!</color> …원래는 거기까지 팔이 닿았으니까요. 지금은 안 닿고. <color=#ffef23>그, 그건…</color> 당신이 보험 약관만 제대로 체크했어도 이 꼬라지로 살 필요가 없었을 텐데요…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=lobby_morning_11017_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: <color=#ffef23>Young Sinclair!! Come thee to the cupboard...! Prithee, fetch down the cereal...! Who saw fit to place it at such a lofty height?!</color>\n... I did. When I used to be able to reach it. Now I can't.\n<color=#ffef23>W-well, that's...</color>\nYou know, if you'd actually bothered to read the fine print on the insurance, I wouldn't have been stuck like this...
   PL: <color=#ffef23>Mości Sinclairze!! Z kredensu…! Zdejmij no płatki…! Któż je postawił tak wysoko…!</color> …Kiedyś tam sięgałem. Teraz nie sięgam. <color=#ffef23>T-to…</color> Gdyby pani porządnie sprawdziła warunki ubezpieczenia, nie musiałbym żyć w takim stanie…
465. [Kwestia głosowa [lobby_noon_11017_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=lobby_noon_11017_1].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Kwestia głosowa [lobby_noon_11017_1] (Afternoon Greeting)] 탕수육. <color=#ffef23>육개장!</color> 장봉뵈르. <color=#ffef23>르… 블로숑을 얹은 감자 그롸탕!</color> 하… 탕, 탕… 바오? <color=#ffef23>오… 오므롸이스는 어떤가!</color> …훗, 스뫼레브뢰. <color=#ffef23>으에엥?! 뢰는 또 뭔가, 뢰는!!!</color> 샌드위치예요. 자, 그럼 오늘 점심은 사시는 거죠? <color=#ffef23>우… 알았네. 오므롸이스… 포장해오리다.</color>
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=lobby_noon_11017_1].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>
   EN: "Tangsu<i>yuk</i>". <color=#ffef23>"Yukgae<i>jang</i>"!</color> "Jambon-beur<i>re</i>". <color=#ffef23>Re... "Reblochon on potato gra<i>tin</i>"!</color> Ugh... Tang... "Tangba<i>o</i>"...? <color=#ffef23>O... "Omuri<i>ce</i>"! What sayest thou to that?</color> Heh. "Smørre<i>brød</i>". <color=#ffef23>Ehhhh?! "Ble"? "Bro"? What manner of food is that?!</color> It's an open-faced sandwich. All right, then. Guess you're buying lunch today. <color=#ffef23>*groan* Very well. I shall fetch some omurice... to go.</color>
   PL: Kebab. <color=#ffef23>Barszcz!</color> Zabaione. <color=#ffef23>E… E-ska-lop-ki!</color> Ech… i… i… Imbir? <color=#ffef23>R… Rrrisotto! Co ty na to?</color> …Hm, orzechy. <color=#ffef23>Hę?! A cóż się zaczyna na ‘y’?!</color> Yakitori. Takie szaszłyki. No to dziś pani stawia obiad, tak? <color=#ffef23>Uch… niech ci będzie. Rrrisotto… przyniosę na wynos.</color>
467. [Kwestia głosowa [lobby_night_11017_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=lobby_night_11017_1].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
468. [Kwestia głosowa [lobby_night_11017_1] (Evening Greeting)] <color=#ffef23>으으윽…! 헉, 헉… 하, 저녁만 되면 이 모양이군… 그 자식들에게 싱클레어 군의 사지가 찢어지는 장면이 자꾸만 꿈으로…</color> …? 불렀나요? <color=#ffef23>아, 아니~! 아무것도 아닐세!</color>
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=lobby_night_11017_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: <color=#ffef23>Nnngh...! *huff* *huff* Every evening... 'tis the same nightmare—those wretches tearing young Sinclair limb from limb, again and again...</color>\n...? Did you call me?\n<color=#ffef23>Ah, n-nay! 'Tis nothing, nothing at all!</color>
   PL: <color=#ffef23>Uuugh…! Hah, hah… Ha, co wieczór to samo… ciągle mi się śni, jak tamci dranie rozrywają mości Sinclaira na strzępy…</color> …? Wołała mnie pani? <color=#ffef23>N-nie~! Nic, zupełnie nic!</color>
469. [Kwestia głosowa [smalltalk_11017_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=smalltalk_11017_1].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Kwestia głosowa [smalltalk_11017_1] (Chatter #1)] …돈키호테 씨, 이번에 보험갱신 하는 거 까먹지 않았죠? <color=#ffef23>으응?! 무, 물론일세…!</color> …특약 부분 다시 체크하시고요. 이번에도 복제 몸에 생장주사 꽂는 거 누락되면… 진짜… 하… <color=#ffef23>보, 본인이 잘못했네… 항상 말하고 있지 않은가…</color>
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=smalltalk_11017_1].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: ... Don Quixote, please tell me you haven't forgotten the upcoming insurance renewal.\n<color=#ffef23>Hm?! N-nay, of course not...!</color>\n... And go over the add-ons. I swear, if you forget to get the clone body's growth shots covered again, I'm gonna... *sigh*\n<color=#ffef23>'Twas my fault, forsooth... Have I not admitted my guilt often enough...?</color>
   PL: …Pani Don Quixote, nie zapomniała pani chyba przedłużyć ubezpieczenia? <color=#ffef23>Hę?! O-oczywiście…!</color> …I proszę jeszcze raz sprawdzić klauzule dodatkowe. Jak pani znowu pominie zastrzyki wzrostowe dla sklonowanego ciała… to naprawdę… ech… <color=#ffef23>To m-moja wina… wszak powtarzam to bez ustanku…</color>
471. [Kwestia głosowa [smalltalk_11017_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=smalltalk_11017_2].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Kwestia głosowa [smalltalk_11017_2] (Chatter #2)] 아… 좀 짜증나는데요. 누가 당신 보고 잘못 생각하고 있다고 말했나요? <color=#ffef23>놔두게, 싱클레어 군… 극복해가는 중이잖는가.</color> 아니, 적당히 해야죠. 그냥 우리 사무소는 당신같은 사람하고 안 맞으니까 이번 일만 한다는 건데, 혼자 열받아선… 당신… 아니, 야. 표정 안 펴?
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=smalltalk_11017_2].dlg
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: Ugh... You know, you're getting <i>insufferable</i>. Nobody said you were wrong or anything.\n<color=#ffef23>Verily, we ought to give him some space, young Sinclair... He hath yet to recover...</color>\nNo, enough is enough. All we said was we'll work together on this one job 'cause Fixers who think like you aren't a good fit for our Office, simple as that. And you had to be a miserable ass about it out of the blue! Could you please... never mind. Look, you little—stop frowning already, would you?
   PL: Ach… to już zaczyna wkurzać. Ktoś panu powiedział, że źle myśli? <color=#ffef23>Daj mu spokój, mości Sinclairze… wszak dopiero się z tego otrząsa.</color> Nie, wszystko ma swoje granice. Powiedzieliśmy tylko, że nasze biuro nie pasuje do ludzi takich jak pan, więc to tylko jedno wspólne zlecenie, a ten się sam wścieka… Pan… nie, ej, ty. Nie rozchmurzysz się?
473. [Kwestia głosowa [smalltalk_11017_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=smalltalk_11017_3].desc
   (powtórzenie elementu 67 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Kwestia głosowa [smalltalk_11017_3] (Chatter #3)] <color=#ffef23>쐐기라는 건 말일세, 무언가를 베고 부수는 것과는 거리가 먼 물건일세. 이 예리한 창으로! 최소한의 공격을 통해 한 점을 꿰뚫어내는 것이 '쐐기'에 걸맞는 일인 것이지.\n하여! 우리 사무소에 의뢰하는 사람들은 강력한 무력을 바라고 찾지 않는다네. 높은 상황 판단 능력을 통한… 빠르고 확실한 의뢰 해결. 후후. 그것이 바로 우리 사무소일세.</color>
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=smalltalk_11017_3].dlg
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: <color=#ffef23>A wedge, thou seest, is a weapon most divorced from cleaving and crushing. Behold the pinpoint-keen tip of this spear mine: dost thou see?! 'Tis a weapon of unparalleled efficiency! A strike most singular and focus most fine requireth little strength to execute. Such is the work befitting a "Wedge!"\nConsequently! Those who seek our Office with a quest in their bosom expect no brute strength, nay; 'tis swiftness and precision... founded upon the bedrock of shrewd and precise situational assessment! Heh heh, <i>that</i> is what our Office is!</color>
   PL: <color=#ffef23>Klin, widzisz, to rzecz daleka od cięcia i kruszenia. Tą oto ostrą włócznią! Przeszyć jeden punkt najoszczędniejszym ciosem, oto robota godna ‘Klina’.\nPrzeto! Ci, co nam zlecają sprawy, nie szukają wielkiej siły. Szybkie i pewne wykonanie zlecenia… dzięki trafnej ocenie sytuacji. He, he. Oto, czym jest nasze biuro.</color>
475. [Kwestia głosowa [smalltalk_11017_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=smalltalk_11017_4].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Kwestia głosowa [smalltalk_11017_4] (Post-Uptie Chat 1)] 예의를 차릴 만한 상황은 못 되어서 말이죠. 바로 꿰뚫어 드릴게요. <color=#ffef23>목숨이 걸린 상황에서까지 예의 바르게 굴기는 해결사로서 애로사항이 있어서 말일세! 이해해주시게!</color>
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=smalltalk_11017_4].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: Not exactly the kind of situation where we can afford to be polite. I'll get to skewering you right away.\n<color=#ffef23>As a Fixer, I can scarce afford proper etiquette when lives stand at stake! Surely thou canst understand!</color>
   PL: Sytuacja nie bardzo pozwala na grzeczności. Przeszyję od razu, bez ceregieli. <color=#ffef23>Gdy na szali leży życie, grzeczność Fiksera bardzo uwiera! Zrozum to, proszę!</color>
477. [Kwestia głosowa [smalltalk_11017_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=smalltalk_11017_5].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
478. [Kwestia głosowa [smalltalk_11017_5] (Post-Uptie Chat 2)] 우리 사무소는 '이타적'이라는 말로 포장하는 놈들을 제일 싫어해서 말이야. 특히 그러고 있는 자신이 제일 이기적인 줄 모르고 있는 놈은… 더 끔찍하지.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=smalltalk_11017_5].dlg
   limit: do 230 znaków
   EN: Our Office has particularly low tolerance for dickheads who like to dress themselves up as "selfless." Doubly so when the most selfish of them don't seem to realize that himself.
   PL: Nasze biuro najbardziej nie znosi gości, którzy owijają wszystko w słówko ‘altruizm’. A zwłaszcza takich, co nie wiedzą, że sami są najbardziej samolubni… to jeszcze gorsze.
479. [Kwestia głosowa [neglect_11017_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=neglect_11017_1].desc
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Kwestia głosowa [neglect_11017_1] (Idle)] …저 녀석, 언제까지 이 사무소에 들러붙어 있을 셈이야? <color=#ffef23>에헤이, 대표가 이번 일만 함께 한다고 했으니 좀 참으시게.</color>
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=neglect_11017_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: ... How long is that punk going to leech on our Office?\n<color=#ffef23>Prithee, practice patience! Thou recallest Lady Outis's reassurance, dost thou not? He shall depart anon following this contract's completion.</color>
   PL: …Długo jeszcze ten typ będzie się czepiał naszego biura? <color=#ffef23>Ejże, szef mówił, że to tylko na to jedno zlecenie, przeto wytrzymaj trochę.</color>
481. [Kwestia głosowa [gacksung_11017_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=gacksung_11017_1].desc
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
482. [Kwestia głosowa [gacksung_11017_1] (Uptying)] 너무 그렇게 째려보진 마세요. 그냥 확인 삼아 찔러본 거니까요. <color=#ffef23>후후. 그대는 상냥하다고 들었으니, 분명 우리를 이해해주겠지?</color>
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=gacksung_11017_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: Hey, don't glare at us now. We just poked you to make sure.\n<color=#ffef23>Heh heh, I had heard that thou wert supposed to be "nice"—I expect naught else but the maximum generosity from thee!</color>
   PL: Niech pan tak nie łypie. Tylko szturchnęliśmy na próbę. <color=#ffef23>He, he. Słyszałam, żeś łagodny, przeto z pewnością nas zrozumiesz, czyż nie?</color>
483. [Kwestia głosowa [formation_11017_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=formation_11017_1].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
484. [Kwestia głosowa [formation_11017_1] (Deployment)] …지금 시비 거나요?
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=formation_11017_1].dlg
   limit: do 120 znaków
   EN: ... Are you trying to pick a fight with me?
   PL: …Szuka pan zaczepki?
485. [Kwestia głosowa [battleentry_11017_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battleentry_11017_1].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
486. [Kwestia głosowa [battleentry_11017_1] (Stage Entry)] 전부 다 꿰뚫어주겠어.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battleentry_11017_1].dlg
   limit: do 120 znaków
   EN: I'll skewer you all.
   PL: Przeszyję was wszystkich.
487. [Kwestia głosowa [battle_select_11017_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_select_11017_1].desc
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
488. [Kwestia głosowa [battle_select_11017_1] (Viewed in Battle)] …돈키호테 씨가 보냈죠? 저도 말할 정신 아니거든요?
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_select_11017_1].dlg
   limit: do 130 znaków
   EN: ... Don Quixote told you to talk to me, didn't she? Tell her I don't have time for chit-chat either!
   PL: …Pani Don Quixote pana przysłała, tak? Ja też nie mam głowy do gadania.
489. [Kwestia głosowa [battle_endcommand_11017_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_endcommand_11017_1].desc
   (powtórzenie elementu 83 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [Kwestia głosowa [battle_endcommand_11017_1] (Commencing Attack)] 꿰뚫는다!
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_endcommand_11017_1].dlg
   limit: do 120 znaków
   EN: Skewer!
   PL: Przeszywam!
491. [Kwestia głosowa [battle_enemy_break_11017_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_enemy_break_11017_1].desc
   (powtórzenie elementu 85 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [Kwestia głosowa [battle_enemy_break_11017_1] (Enemy Stagger)] 번거롭긴.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_enemy_break_11017_1].dlg
   limit: do 120 znaków
   EN: Let's make this quick.
   PL: Co za zawracanie głowy.
493. [Kwestia głosowa [battle_break_11017_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_break_11017_1].desc
   (powtórzenie elementu 87 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Kwestia głosowa [battle_break_11017_1] (Staggered)] 쳇, 도움이 안 되네…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_break_11017_1].dlg
   limit: do 120 znaków
   EN: Tsk, no help at all...
   PL: Tsk, żadnego pożytku…
495. [Kwestia głosowa [battle_kill_11017_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_kill_11017_1].desc
   (powtórzenie elementu 89 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Kwestia głosowa [battle_kill_11017_1] (Enemy Killed)] 다 꿰뚫릴 거면서.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_kill_11017_1].dlg
   limit: do 120 znaków
   EN: You guys always end up on a skewer, anyway.
   PL: I tak wszyscy skończycie przeszyci.
497. [Kwestia głosowa [battle_dead_11017_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_dead_11017_1].desc
   (powtórzenie elementu 91 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [Kwestia głosowa [battle_dead_11017_1] (Death)] 멍청하게… 움직였어…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_dead_11017_1].dlg
   limit: do 120 znaków
   EN: What an... idiotic move...
   PL: Głupio… się ruszyłem…
499. [Kwestia głosowa [choice_success_p_11017_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=choice_success_p_11017_2].desc
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [Kwestia głosowa [choice_success_p_11017_2] (Check Passed)] …뭐, 간단하죠.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=choice_success_p_11017_2].dlg
   limit: do 120 znaków
   EN: ... All in a day's work.
   PL: …No, proste.
501. [Kwestia głosowa [choice_fail_n_11017_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=choice_fail_n_11017_1].desc
   (powtórzenie elementu 95 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
502. [Kwestia głosowa [choice_fail_n_11017_1] (Check Failed)] …아, 시끄러워요! 이게 분명히 맞는데…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=choice_fail_n_11017_1].dlg
   limit: do 120 znaków
   EN: ... Heard you the first time! C'mon, this <i>has</i> to be right...
   PL: …Ach, cicho! Przecież to na pewno tak…
503. [Kwestia głosowa [battle_clear_11017_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_clear_11017_1].desc
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Kwestia głosowa [battle_clear_11017_1] (Victory Cry)] <color=#ffef23>후우… 이제 하나 끝냈으니, 좀 쉬는 건 어떤가? 싱클레어 군.</color> 아직 골치 아픈 게 좀 남긴 했는데… 뭐, 이정도면 괜찮겠죠.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_clear_11017_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: <color=#ffef23>Phew... That be one quest behind us! What sayest thou, young Sinclair, to a moment's respite?</color>\nWe still have some headaches to deal with, but... Eh, it's whatever at this point, right?
   PL: <color=#ffef23>Uff… jedno z głowy, może odpoczniemy? Mości Sinclairze.</color> Zostało jeszcze parę kłopotów… ale cóż, tyle wystarczy.
505. [Kwestia głosowa [battle_clear_ex_11017_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_clear_ex_11017_1].desc
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
506. [Kwestia głosowa [battle_clear_ex_11017_1] (Extra Conditions Fulfilled)] 번거로운 놈들이었지만… <color=#ffef23>맡은 이상 일은 확실히 처리하는 법이지!</color> 이번 의뢰도… <color=#ffef23>쐐기다운 해결이었다!</color> 아!!! 자꾸 내 말 끊어먹지 말라고요!
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_clear_ex_11017_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: They gave us some trouble, but—\n<color=#ffef23>—verily, once accepted, no contract is beyond us!</color>\nYeah, this contract was also—\n<color=#ffef23>—settled in the Wedgiest fashion!</color>\nARRRGH!!!!! Holy shit, can you stop cutting me off for one damn second?!
   PL: Upierdliwi byli, ale… <color=#ffef23>…podjęte zlecenie wykonuje się należycie!</color> To zlecenie też… <color=#ffef23>…załatwione, jak przystało na Klin!</color> Aaa!!! Niech pani przestanie mi przerywać!
507. [Kwestia głosowa [battle_defeat_11017_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_defeat_11017_1].desc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Kwestia głosowa [battle_defeat_11017_1] (Defeat Wail)] 저 새끼… 결국 내뺄 줄 알았어… <color=#ffef23>어차피… 알지 않았는가…</color> 쯧, 가만히 있어요…! 괜히 말하다가 피 빠져서 보험도 못 받지 말고…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Wedge_11017.json :: dataList[id=battle_defeat_11017_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <color=#ffef23>, </color>, \n
   EN: Damn punk... I knew he'd hightail it the moment shit hit the fan...\n<color=#ffef23>Alas... 'twas an expected outcome, was it not...?</color>\nTsk, don't talk...! You're gonna lose more blood than insurance's willing to cover...
   PL: Ten gnój… wiedziałem, że w końcu zwieje… <color=#ffef23>I tak… wszak wiedzieliśmy…</color> Tsk, proszę leżeć spokojnie…! Jak się pani wykrwawi od gadania, to nawet ubezpieczenia nie dostanie…

## [?] Cheery Chickies Sinnerling — Sinclair — 병아리반 수감생
- ID Tożsamości: `400034` (plik: `Personalities-x1p1c1.json`)

509. [Karta Tożsamości — tytuł] 병아리반 수감생
   źródło: Personalities-x1p1c1.json :: dataList[id=400034].title
   limit: do 40 znaków
   EN: Cheery Chickies Sinnerling
   PL: Grzeszniczek z grupy Kurczaczków
510. [Karta Tożsamości — nazwa] 싱클레어
   źródło: Personalities-x1p1c1.json :: dataList[id=400034].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Karta Tożsamości — nazwa z tytułem] 싱클레어
   źródło: Personalities-x1p1c1.json :: dataList[id=400034].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
512. [Karta Tożsamości — opis] 싱클레어의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400034].desc
   limit: do 120 znaków
   EN: Sinclair's ??? Identity
   PL: Tożsamość nr ???: Sinclair

## Kwestie testów Anomalii — Sinclair: AbDlg_Sinclair
- plik gry: `AbDlg_Sinclair.json`

513. [Test Anomalii — 싱클레어 (Sinclair) — kwestia] 이 정도는 저라도 해낼 수 있겠어요.
   źródło: AbDlg_Sinclair.json :: dataList[id=1].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: I think even I could handle this one.
   PL: Z tym nawet ja chyba sobie poradzę.
514. [Test Anomalii — 싱클레어 (Sinclair) — kwestia] ...네, 해볼게요.
   źródło: AbDlg_Sinclair.json :: dataList[id=2].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: …Okay, I’ll try.
   PL: …Dobrze, spróbuję.
515. [Test Anomalii — 싱클레어 (Sinclair) — kwestia] 필요하시다면... 해볼게요.
   źródło: AbDlg_Sinclair.json :: dataList[id=3].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: If you need me to… I’ll give it a go.
   PL: Jeśli trzeba… spróbuję.
516. [Test Anomalii — 싱클레어 (Sinclair) — kwestia] 꼭 저여야만 할까요?
   źródło: AbDlg_Sinclair.json :: dataList[id=4].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: Does it have to be me?
   PL: Czy to musi być akurat ja?
517. [Test Anomalii — 싱클레어 (Sinclair) — kwestia] 저요? 진짜로요? 분명히 실패할 거예요. 망쳐놓을 거라고요.
   źródło: AbDlg_Sinclair.json :: dataList[id=5].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: Me? Seriously? I’ll definitely fail. I’ll end up ruining it all.
   PL: Ja? Naprawdę? Na pewno mi się nie uda. Wszystko zepsuję.
518. [Test Anomalii — 싱클레어 (Sinclair) — kwestia] 해, 해냈어요... 하지만 다음에도 성공할지는 모르겠어요.
   źródło: AbDlg_Sinclair.json :: dataList[id=6].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: I—I did it… I doubt I could make it work again, though.
   PL: U-udało się… Ale nie wiem, czy następnym razem też się uda.
519. [Test Anomalii — 싱클레어 (Sinclair) — kwestia] ...이렇게 될 줄 알았어.
   źródło: AbDlg_Sinclair.json :: dataList[id=7].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 120 znaków
   EN: …I knew this would happen.
   PL: …Wiedziałem, że tak będzie.
