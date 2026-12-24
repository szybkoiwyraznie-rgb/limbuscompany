# Grzesznik #10: Sinclair — Tożsamości, umiejętności, pasywki i głos — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Sinclair** (싱클레어) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] Heishou Pack - You Branch — Sinclair — 흑수 - 유
- ID Tożsamości: `11014` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 6 · HP bazowe: 75 · szybkość: 3–5 / 3–6 / 4–6 / 4–6
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Rupture, Burn

1. [Pasywka bojowa (od ulepszenia 1) — nazwa] 투계[鬪鷄]
   źródło: Passives.json :: dataList[id=1101402].name
   limit: do 40 znaków
   EN: Gamefowl [鬪鷄]
   PL: Kogut Bojowy

## [?] Night Drifter of the Drunken Palm — Sinclair — 취수야객
- ID Tożsamości: `11018` (plik: `Personalities.json`)

2. [Karta Tożsamości — tytuł] 취수야객
   źródło: Personalities.json :: dataList[id=11018].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Night Drifter\nof the Drunken Palm
   PL: Nocny Wędrowiec\nPijanej Dłoni
3. [Karta Tożsamości — nazwa] 싱클레어
   źródło: Personalities.json :: dataList[id=11018].name
   limit: do 40 znaków
   EN: Sinclair
   PL: Sinclair
4. [Karta Tożsamości — nazwa z tytułem] 싱클레어
   źródło: Personalities.json :: dataList[id=11018].nameWithTitle
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
5. [Karta Tożsamości — opis] 싱클레어의 열여덟번째 인격
   źródło: Personalities.json :: dataList[id=11018].desc
   limit: do 120 znaków
   EN: Sinclair’s 18th Identity
   PL: Osiemnasta Tożsamość Sinclaira
6. [Umiejętność powiązana 1101801 (ulepszenia 1,2,4) — nazwa] 전선참[前旋斬]
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=1].name ; dataList[id=1101801].levelList[level=2].name ; dataList[id=1101801].levelList[level=4].name
   limit: do 40 znaków
   EN: Frontal Swirl [前旋斬]
   PL: Cięcie z Obrotu
7. [Umiejętność powiązana 1101801 (ulepszenie 1) — opis] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [Breath] 2, [SipOfAlcoholAlly] 3 얻음 (턴당 1회)\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [SipOfAlcoholAlly], [WhenUse], [Discard]
   znaczenie tagów: [Breath] = 호흡 / Poise; [SipOfAlcoholAlly] = 한 모금(眞) / Swig (眞); [WhenUse] = [사용시] / [On Use]; [Discard] = 버림 / Discard
   EN: When this Skill is Discarded from the leftmost Slot, gain 2 [Breath] and 3 [SipOfAlcoholAlly] (once per turn)\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n[WhenUse] Gain +1 [Breath] Count
   PL: Po odrzuceniu tej umiejętności ze skrajnie lewego slotu zyskuje: [Breath] 2, [SipOfAlcoholAlly] 3 (1 raz na turę)\n\n[WhenUse] [Discard] nieużytej umiejętności z tego slotu umiejętności\n[WhenUse] Zyskuje: [Breath] (licznik +1)
8. [Umiejętność powiązana 1101801 (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2
9. [Umiejętność powiązana 1101801 (ulepszenie 2) — opis] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [Breath] 2, [SipOfAlcoholAlly] 3 얻음 (턴당 1회)\n<style="highlight">자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1</style>\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=2].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Breath], [SipOfAlcoholAlly], [WhenUse], [Discard]
   znaczenie tagów: [Breath] = 호흡 / Poise; [SipOfAlcoholAlly] = 한 모금(眞) / Swig (眞); [WhenUse] = [사용시] / [On Use]; [Discard] = 버림 / Discard
   EN: When this Skill is Discarded from the leftmost Slot, gain 2 [Breath] and 3 [SipOfAlcoholAlly] (once per turn)\n<style="highlight">If this unit's Speed is faster than the target's by 2 or more, Coin Power +1</style>\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n[WhenUse] Gain +1 [Breath] Count
   PL: Po odrzuceniu tej umiejętności ze skrajnie lewego slotu zyskuje: [Breath] 2, [SipOfAlcoholAlly] 3 (1 raz na turę)\n<style="highlight">Jeśli własna szybkość jest o co najmniej 2 wyższa niż celu: moc monety +1</style>\n\n[WhenUse] [Discard] nieużytej umiejętności z tego slotu umiejętności\n[WhenUse] Zyskuje: [Breath] (licznik +1)
10. [Umiejętność powiązana 1101801 (ulepszenie 2) — moneta 1, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Burst] 횟수 1 증가</style>
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Burst] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Burst] (licznik +1)</style>
11. [Umiejętność powiązana 1101801 (ulepszenie 2) — moneta 2, efekt 1 — opis] <style="highlight">[OnStartCoin] 피해량 +(자신의 [Breath] 위력 x 자신의 [Breath] 횟수)% (최대 10%)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Breath]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Breath] = 호흡 / Poise
   EN: <style="highlight">[OnStartCoin] Deal +([Breath] Potency on self x [Breath] Count on self)% damage (max 10%)</style>
   PL: <style="highlight">[OnStartCoin] Obrażenia +(moc [Breath] x licznik [Breath] na sobie)% (maks. 10%)</style>
12. [Umiejętność powiązana 1101801 (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1101801].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 2 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Breath] 2<style="highlight"></style>
13. [Umiejętność powiązana 1101801 (ulepszenie 4) — opis] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [Breath] 2, [SipOfAlcoholAlly] 3 얻음 (턴당 1회)\n자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n<style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 4당, 최종 위력 +1 (최대 3)</style>\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=4].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Breath], [SipOfAlcoholAlly], [WhenUse], [Discard], [Burst]
   znaczenie tagów: [Breath] = 호흡 / Poise; [SipOfAlcoholAlly] = 한 모금(眞) / Swig (眞); [WhenUse] = [사용시] / [On Use]; [Discard] = 버림 / Discard; [Burst] = 파열 / Rupture
   EN: When this Skill is Discarded from the leftmost Slot, gain 2 [Breath] and 3 [SipOfAlcoholAlly] (once per turn)\nIf this unit's Speed is faster than the target's by 2 or more, Coin Power +1\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n<style="highlight">[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Burst] Potency on target) (max 3)</style>\n[WhenUse] Gain +1 [Breath] Count
   PL: Po odrzuceniu tej umiejętności ze skrajnie lewego slotu zyskuje: [Breath] 2, [SipOfAlcoholAlly] 3 (1 raz na turę)\nJeśli własna szybkość jest o co najmniej 2 wyższa niż celu: moc monety +1\n\n[WhenUse] [Discard] nieużytej umiejętności z tego slotu umiejętności\n<style="highlight">[WhenUse] Moc końcowa +1 za każde 4 punkty sumy mocy [Breath] na sobie i mocy [Burst] celu (maks. 3)</style>\n[WhenUse] Zyskuje: [Breath] (licznik +1)
14. [Umiejętność powiązana 1101801 (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">+2</style> [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +<style="highlight">2</style>)
15. [Umiejętność powiązana 1101801 (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnStartCoin] 피해량 +(자신의 [Breath] 위력 x 자신의 [Breath] 횟수)% (최대 <style="highlight">20%</style>)
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Breath]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Breath] = 호흡 / Poise
   EN: [OnStartCoin] Deal +([Breath] Potency on self x [Breath] Count on self)% damage (max <style="highlight">20%</style>)
   PL: [OnStartCoin] Obrażenia +(moc [Breath] x licznik [Breath] na sobie)% (maks. <style="highlight">20%</style>)
16. [Umiejętność powiązana 1101802 (ulepszenia 1,2,4) — nazwa] 취[取]
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].name ; dataList[id=1101802].levelList[level=2].name ; dataList[id=1101802].levelList[level=4].name
   limit: do 40 znaków
   EN: Drunklaim [取]
   PL: Pochwycenie
17. [Umiejętność powiązana 1101802 (ulepszenie 1) — opis] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [SipOfAlcoholAlly] 4 얻고, 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [SipOfAlcoholAlly], [Agility], [WhenUse], [Discard], [Breath]
   znaczenie tagów: [SipOfAlcoholAlly] = 한 모금(眞) / Swig (眞); [Agility] = 신속 / Haste; [WhenUse] = [사용시] / [On Use]; [Discard] = 버림 / Discard; [Breath] = 호흡 / Poise
   EN: When this Skill is Discarded from the leftmost Slot, gain 4 [SipOfAlcoholAlly]; and gain 1 [Agility] next turn (once per turn)\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n[WhenUse] Gain 2 [Breath]
   PL: Po odrzuceniu tej umiejętności ze skrajnie lewego slotu zyskuje: [SipOfAlcoholAlly] 4, a na następną turę: [Agility] 1 (1 raz na turę)\n\n[WhenUse] [Discard] nieużytej umiejętności z tego slotu umiejętności\n[WhenUse] Zyskuje: [Breath] 2
18. [Umiejętność powiązana 1101802 (ulepszenia 1–2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1101802].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)
19. [Umiejętność powiązana 1101802 (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain 1 [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] 1
20. [Umiejętność powiązana 1101802 (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1101802].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1101802].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
21. [Umiejętność powiązana 1101802 (ulepszenia 1,2,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [SipOfAlcoholAlly]이 4 이상이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1101802].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1101802].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SipOfAlcoholAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SipOfAlcoholAlly] = 한 모금(眞) / Swig (眞)
   EN: [OnSucceedAttack] At 4+ [SipOfAlcoholAlly], Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Jeśli [SipOfAlcoholAlly] na sobie wynosi co najmniej 4, używa tej monety ponownie (1 raz na umiejętność)
22. [Umiejętność powiązana 1101802 (ulepszenie 2) — opis] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [SipOfAlcoholAlly] 4 얻고, 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n<style="highlight">자신의 속도가 대상보다 높으면, 합 위력 +(속도 차이) (최대 4)</style>\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=2].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [SipOfAlcoholAlly], [Agility], [WhenUse], [Discard], [Breath]
   znaczenie tagów: [SipOfAlcoholAlly] = 한 모금(眞) / Swig (眞); [Agility] = 신속 / Haste; [WhenUse] = [사용시] / [On Use]; [Discard] = 버림 / Discard; [Breath] = 호흡 / Poise
   EN: When this Skill is Discarded from the leftmost Slot, gain 4 [SipOfAlcoholAlly]; and gain 1 [Agility] next turn (once per turn)\n<style="highlight">If this unit's Speed is higher than the target's, Clash Power +(Speed difference) (max 4)</style>\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n[WhenUse] Gain 2 [Breath]
   PL: Po odrzuceniu tej umiejętności ze skrajnie lewego slotu zyskuje: [SipOfAlcoholAlly] 4, a na następną turę: [Agility] 1 (1 raz na turę)\n<style="highlight">Jeśli własna szybkość jest wyższa niż celu: siła starcia +(różnica szybkości) (maks. 4)</style>\n\n[WhenUse] [Discard] nieużytej umiejętności z tego slotu umiejętności\n[WhenUse] Zyskuje: [Breath] 2
23. [Umiejętność powiązana 1101802 (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] <style="highlight">2</style> 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Breath]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Breath] = 호흡 / Poise
   EN: [OnSucceedAttack] Gain <style="highlight">2</style> [Breath]
   PL: [OnSucceedAttack] Zyskuje: [Breath] <style="highlight">2</style>
24. [Umiejętność powiązana 1101802 (ulepszenie 4) — opis] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [SipOfAlcoholAlly] 4 얻고, 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n자신의 속도가 대상보다 높으면, 합 위력 +(속도 차이) (최대 4)\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n<style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=4].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [SipOfAlcoholAlly], [Agility], [WhenUse], [Discard], [Breath], [Burst]
   znaczenie tagów: [SipOfAlcoholAlly] = 한 모금(眞) / Swig (眞); [Agility] = 신속 / Haste; [WhenUse] = [사용시] / [On Use]; [Discard] = 버림 / Discard; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture
   EN: When this Skill is Discarded from the leftmost Slot, gain 4 [SipOfAlcoholAlly]; and gain 1 [Agility] next turn (once per turn)\nIf this unit's Speed is higher than the target's, Clash Power +(Speed difference) (max 4)\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n<style="highlight">[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1</style>\n[WhenUse] Gain 2 [Breath]
   PL: Po odrzuceniu tej umiejętności ze skrajnie lewego slotu zyskuje: [SipOfAlcoholAlly] 4, a na następną turę: [Agility] 1 (1 raz na turę)\nJeśli własna szybkość jest wyższa niż celu: siła starcia +(różnica szybkości) (maks. 4)\n\n[WhenUse] [Discard] nieużytej umiejętności z tego slotu umiejętności\n<style="highlight">[WhenUse] Jeśli suma mocy [Breath] na sobie i mocy [Burst] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Zyskuje: [Breath] 2
25. [Umiejętność powiązana 1101802 (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Umiejętność powiązana 1101802 (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Umiejętność powiązana 1101803 (ulepszenia 3–4) — nazwa] 진진종참[眞鎭終斬]
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].name ; dataList[id=1101803].levelList[level=4].name
   limit: do 50 znaków
   EN: True Decapitation Deathblow [眞鎭終斬]
   PL: Ostateczne Ścięcie
28. [Umiejętność powiązana 1101803 (ulepszenie 3) — opis] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [ResultEnhancement] 2, [SipOfAlcoholAlly] 6 얻음 (턴당 1회)\n자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n\n[TurnStartBattle] 모든 스킬 슬롯에서 ‘취수낭랑’이 없고, [Hoegwangbanjo]과 [DrunkAwakeningAlly]가 있으면, ‘취수낭랑’으로 변경됨 (턴당 1회, 가장 왼쪽 슬롯의 아래 스킬 우선 변경)\n[BeforeUse] [DrunkAwakeningAlly]가 있으면, ‘진 - 진진종참’으로 발동됨 (턴당 1회)\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신에게 [SamjaeGeombeop]이 있으면, 최종 위력 +1, 모든 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].desc
   limit: do 1120 znaków
   tokeny: zachowaj dokładnie: \n, [ResultEnhancement], [SipOfAlcoholAlly], [TurnStartBattle], [Hoegwangbanjo], [DrunkAwakeningAlly], [BeforeUse], [WhenUse], [Discard], [Breath], [Burst], [SamjaeGeombeop], [SuperCoin]
   znaczenie tagów: [ResultEnhancement] = 위력 증가 / Power Up; [SipOfAlcoholAlly] = 한 모금(眞) / Swig (眞); [TurnStartBattle] = [턴 시작 시] / [Turn Start]; [Hoegwangbanjo] = 낭랑[浪浪] / Unrestrained Ripples [浪浪]; [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]; [BeforeUse] = [사용전] / [Before Use]; [WhenUse] = [사용시] / [On Use]; [Discard] = 버림 / Discard …
   EN: When this Skill is Discarded from the leftmost Slot, gain 2 [ResultEnhancement] and 6 [SipOfAlcoholAlly] (once per turn)\nIf this unit's Speed is higher than the target's by 2 or more, Coin Power +1\n\n[TurnStartBattle] If no Skill Slot has "Plastered Sleep, Unrestrained Ripples" and this unit has both [Hoegwangbanjo] and [DrunkAwakeningAlly], replace this Skill with "Plastered Sleep, Unrestrained Ripples" (once per turn; prioritizes the Skill on the leftmost Slot's bottom row on the Dashboard)\n[BeforeUse] If this unit has [DrunkAwakeningAlly], use "Ultimate True Decapitation Deathblow" instead (once per turn)\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1\n[WhenUse] If this unit has [SamjaeGeombeop], Final Power +1 and convert all Coins into [SuperCoin]s\n[WhenUse] Gain 3 [Breath]
   PL: Po odrzuceniu tej umiejętności ze skrajnie lewego slotu zyskuje: [ResultEnhancement] 2, [SipOfAlcoholAlly] 6 (1 raz na turę)\nJeśli własna szybkość jest o co najmniej 2 wyższa niż celu: moc monety +1\n\n[TurnStartBattle] Jeśli w żadnym slocie nie ma ‘Pijanego Snu na Falach’, a są efekty [Hoegwangbanjo] i [DrunkAwakeningAlly], zmienia umiejętność w ‘Pijacki sen, rozkołysane fale’ (1 raz na turę, najpierw dolną umiejętność skrajnie lewego slotu)\n[BeforeUse] Z efektem [DrunkAwakeningAlly] aktywuje się jako ‘Prawda - Ostateczne Ścięcie’ (1 raz na turę)\n\n[WhenUse] [Discard] nieużytej umiejętności z tego slotu umiejętności\n[WhenUse] Jeśli suma mocy [Breath] na sobie i mocy [Burst] celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Jeśli ma efekt [SamjaeGeombeop]: moc końcowa +1, wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 3
29. [Umiejętność powiązana 1101803 (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Umiejętność powiązana 1101803 (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101803].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność powiązana 1101803 (ulepszenie 3) — moneta 3, efekt 1 — opis] 피해량 +30%
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +30% damage
   PL: Obrażenia +30%
32. [Umiejętność powiązana 1101803 (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnStartCoin] 피해량 +(자신의 [Breath] 위력 x 자신의 [Breath] 횟수)% (최대 60%)
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [Breath]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Breath] = 호흡 / Poise
   EN: [OnStartCoin] Deal +([Breath] Potency on self x [Breath] Count on self)% damage (max 60%)
   PL: [OnStartCoin] Obrażenia +(moc [Breath] x licznik [Breath] na sobie)% (maks. 60%)
33. [Umiejętność powiązana 1101803 (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1101803].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Umiejętność powiązana 1101803 (ulepszenie 3) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 10%만큼 오만 피해
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pride damage equal to 10% of this Coin's final damage
   PL: [OnSucceedAttack] Obrażenia od Pychy równe 10% końcowych obrażeń tej monety
35. [Umiejętność powiązana 1101803 (ulepszenie 4) — opis] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [ResultEnhancement] 2, [SipOfAlcoholAlly] 6 얻음 (턴당 1회)\n자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n\n[TurnStartBattle] 모든 스킬 슬롯에서 ‘취수낭랑’이 없고, [Hoegwangbanjo]과 [DrunkAwakeningAlly]가 있으면, ‘취수낭랑’으로 변경됨 (턴당 1회, 가장 왼쪽 슬롯의 아래 스킬 우선 변경)\n[BeforeUse] [DrunkAwakeningAlly]가 있으면, ‘진 - 진진종참’으로 발동됨 (턴당 1회)\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 <style="highlight">6당</style>, 코인 위력 +1 <style="highlight">(최대 2)</style>\n[WhenUse] 자신에게 [SamjaeGeombeop]이 있으면, 최종 위력 +1, 모든 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=4].desc
   limit: do 1130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ResultEnhancement], [SipOfAlcoholAlly], [TurnStartBattle], [Hoegwangbanjo], [DrunkAwakeningAlly], [BeforeUse], [WhenUse], [Discard], [Breath], [Burst], [SamjaeGeombeop], [SuperCoin]
   znaczenie tagów: [ResultEnhancement] = 위력 증가 / Power Up; [SipOfAlcoholAlly] = 한 모금(眞) / Swig (眞); [TurnStartBattle] = [턴 시작 시] / [Turn Start]; [Hoegwangbanjo] = 낭랑[浪浪] / Unrestrained Ripples [浪浪]; [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]; [BeforeUse] = [사용전] / [Before Use]; [WhenUse] = [사용시] / [On Use]; [Discard] = 버림 / Discard …
   EN: When this Skill is Discarded from the leftmost Slot, gain 2 [ResultEnhancement] and 6 [SipOfAlcoholAlly] (once per turn)\nIf this unit's Speed is higher than the target's by 2 or more, Coin Power +1\n\n[TurnStartBattle] If no Skill Slot has "Plastered Sleep, Unrestrained Ripples" and this unit has both [Hoegwangbanjo] and [DrunkAwakeningAlly], replace this Skill with "Plastered Sleep, Unrestrained Ripples" (once per turn; prioritizes the Skill on the leftmost Slot's bottom row on the Dashboard)\n[BeforeUse] If this unit has [DrunkAwakeningAlly], use "Ultimate True Decapitation Deathblow" instead (once per turn)\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 2)</style>\n[WhenUse] If this unit has [SamjaeGeombeop], Final Power +1 and convert all Coins into [SuperCoin]s\n[WhenUse] Gain 3 [Breath]
   PL: Po odrzuceniu tej umiejętności ze skrajnie lewego slotu zyskuje: [ResultEnhancement] 2, [SipOfAlcoholAlly] 6 (1 raz na turę)\nJeśli własna szybkość jest o co najmniej 2 wyższa niż celu: moc monety +1\n\n[TurnStartBattle] Jeśli w żadnym slocie nie ma ‘Pijanego Snu na Falach’, a są efekty [Hoegwangbanjo] i [DrunkAwakeningAlly], zmienia umiejętność w ‘Pijacki sen, rozkołysane fale’ (1 raz na turę, najpierw dolną umiejętność skrajnie lewego slotu)\n[BeforeUse] Z efektem [DrunkAwakeningAlly] aktywuje się jako ‘Prawda - Ostateczne Ścięcie’ (1 raz na turę)\n\n[WhenUse] [Discard] nieużytej umiejętności z tego slotu umiejętności\n[WhenUse] Moc monety +1 <style="highlight">za każde 6 punktów</style> sumy mocy [Breath] na sobie i mocy [Burst] celu <style="highlight">(maks. 2)</style>\n[WhenUse] Jeśli ma efekt [SamjaeGeombeop]: moc końcowa +1, wszystkie monety zmieniają się w: [SuperCoin]\n[WhenUse] Zyskuje: [Breath] 3
36. [Umiejętność powiązana 1101803 (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Umiejętność powiązana 1101803 (ulepszenie 4) — moneta 3, efekt 1 — opis] 피해량 +<style="highlight">40%</style>
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal +<style="highlight">40</style>% damage
   PL: Obrażenia +<style="highlight">40%</style>
38. [Umiejętność powiązana 1101803 (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnStartCoin] 피해량 +(자신의 [Breath] 위력 x 자신의 [Breath] 횟수)% (최대 <style="highlight">100%</style>)
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnStartCoin], [Breath]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Breath] = 호흡 / Poise
   EN: [OnStartCoin] Deal +([Breath] Potency on self x [Breath] Count on self)% damage (max <style="highlight">100%</style>)
   PL: [OnStartCoin] Obrażenia +(moc [Breath] x licznik [Breath] na sobie)% (maks. <style="highlight">100%</style>)
39. [Umiejętność powiązana 1101803 (ulepszenie 4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 <style="highlight">20%</style>만큼 오만 피해
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal Pride damage equal to <style="highlight">20</style>% of this Coin's final damage
   PL: [OnSucceedAttack] Obrażenia od Pychy równe <style="highlight">20%</style> końcowych obrażeń tej monety
40. [Umiejętność powiązana 1101804 (ulepszenia 1,4) — nazwa] 취영보[醉影步]
   źródło: Skills_personality-10.json :: dataList[id=1101804].levelList[level=1].name ; dataList[id=1101804].levelList[level=4].name
   limit: do 40 znaków
   EN: Drunken Shadowwalking [醉影步]
   PL: Pijacki Krok Cienia
41. [Umiejętność powiązana 1101804 (ulepszenie 1) — opis] [StartBattle] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n\n[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n\n[OnBattleEnd] 자신의 [SamjaeGeombeop]을 소모하여, 자신의 정신력 8 회복 (턴당 1회)\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면, 다음 턴에 [SlashResultUp] 1 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101804].levelList[level=1].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Discard], [OnSucceedEvade], [Agility], [OnBattleEnd], [SamjaeGeombeop], [SlashResultUp]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Discard] = 버림 / Discard; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Agility] = 신속 / Haste; [OnBattleEnd] = [전투 종료 시] / [Combat End]; [SamjaeGeombeop] = 낭랑검법 / Blade Art of Unrestrained Ripples; [SlashResultUp] = 참격 위력 증가 / Slash Power Up
   EN: [StartBattle] [Discard] the other Skill in the same Skill Slot\n\n[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)\n\n[OnBattleEnd] Consume [SamjaeGeombeop] to heal 8 SP (once per turn)\n- If this unit was already at max SP when healing SP due to this effect, gain 1 [SlashResultUp] next turn
   PL: [StartBattle] [Discard] nieużytej umiejętności z tego slotu umiejętności\n\n[OnSucceedEvade] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)\n\n[OnBattleEnd] Zużywa: [SamjaeGeombeop] i odzyskuje 8 pkt Poczytalności (1 raz na turę)\n- Jeśli Poczytalność po tym leczeniu jest maksymalna, zyskuje na następną turę: [SlashResultUp] 1
42. [Umiejętność powiązana 1101804 (ulepszenie 4) — opis] <style="highlight">자신의 속도가 공격자보다 2 이상 높으면, 코인 위력 +1</style>\n[StartBattle] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n\n[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n\n[OnBattleEnd] 자신의 [SamjaeGeombeop]을 소모하여, 자신의 정신력 8 회복 (턴당 1회)\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면, 다음 턴에 [SlashResultUp] 1 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101804].levelList[level=4].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [Discard], [OnSucceedEvade], [Agility], [OnBattleEnd], [SamjaeGeombeop], [SlashResultUp]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Discard] = 버림 / Discard; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Agility] = 신속 / Haste; [OnBattleEnd] = [전투 종료 시] / [Combat End]; [SamjaeGeombeop] = 낭랑검법 / Blade Art of Unrestrained Ripples; [SlashResultUp] = 참격 위력 증가 / Slash Power Up
   EN: <style="highlight">If this unit's Speed is faster than the attacker's by 2 or more, Coin Power +1</style>\n[StartBattle] [Discard] the other Skill in the same Skill Slot\n\n[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)\n\n[OnBattleEnd] Consume [SamjaeGeombeop] to heal 8 SP (once per turn)\n- If this unit was already at max SP when healing SP due to this effect, gain 1 [SlashResultUp] next turn
   PL: <style="highlight">Jeśli własna szybkość jest o co najmniej 2 wyższa niż atakującego: moc monety +1</style>\n[StartBattle] [Discard] nieużytej umiejętności z tego slotu umiejętności\n\n[OnSucceedEvade] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)\n\n[OnBattleEnd] Zużywa: [SamjaeGeombeop] i odzyskuje 8 pkt Poczytalności (1 raz na turę)\n- Jeśli Poczytalność po tym leczeniu jest maksymalna, zyskuje na następną turę: [SlashResultUp] 1
43. [Umiejętność powiązana 1101805 (ulepszenia 3–4) — nazwa] 진 - 진진종참[眞-眞鎭終斬]
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].name ; dataList[id=1101805].levelList[level=4].name
   limit: do 70 znaków
   EN: Ultimate True Decapitation Deathblow [眞-眞鎭終斬]
   PL: Prawda - Ostateczne Ścięcie
44. [Umiejętność powiązana 1101805 (ulepszenie 3) — opis] 이 스킬은 외부 효과로 재사용할 수 없음\n\n[WhenUse] 자신의 [Breath] 위력과 모든 공격 대상의 [Burst] 위력의 합 6당, 최종 위력 +1 (최대 2)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 메인 타겟에게 가하는 피해량 +50% (집중 전투면, 부위로 판정)\n[WhenUse] [Breath] 4 얻음\n\n[EndSkill] [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly] 전부 소모\n[EndSkill] [Hoegwangbanjo] 얻음 (전투당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Burst], [EndSkill], [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly], [Hoegwangbanjo]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [EndSkill] = [공격 종료시] / [Attack End]; [Agility] = 신속 / Haste; [SamjaeGeombeop] = 낭랑검법 / Blade Art of Unrestrained Ripples; [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]; [Hoegwangbanjo] = 낭랑[浪浪] / Unrestrained Ripples [浪浪]
   EN: External effects cannot trigger this Skill to be Reused\n\n[WhenUse] Final Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on all targets of this attack) (max 2)\n[WhenUse] Deal +50% damage to the main target for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[WhenUse] Gain 4 [Breath]\n\n[EndSkill] Consume all [Agility], [SamjaeGeombeop], and [DrunkAwakeningAlly]\n[EndSkill] Gain [Hoegwangbanjo] (once per Encounter)
   PL: Tej umiejętności nie można użyć ponownie efektem zewnętrznym\n\n[WhenUse] Moc końcowa +1 za każde 6 punktów sumy mocy [Breath] na sobie i mocy [Burst] wszystkich celów ataku (maks. 2)\n[WhenUse] Obrażenia zadawane głównemu celowi +50% za każdy cel ataku poniżej wagi ataku tej umiejętności (w walce skupionej liczone wg części)\n[WhenUse] Zyskuje: [Breath] 4\n\n[EndSkill] Zużywa w całości: [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly]\n[EndSkill] Zyskuje: [Hoegwangbanjo] (1 raz na walkę)
45. [Umiejętność powiązana 1101805 (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101805].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
46. [Umiejętność powiązana 1101805 (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnStartCoin] 자신에게\n- [Agility]이 있으면, 메인 타겟에게 가하는 피해량 +(자신의 [Agility] x 20)% (최대 60%)\n- [SamjaeGeombeop]이 있으면, 이 코인 최종 위력 +3\n- [DrunkAwakeningAlly]가 있으면, 공격 종료 시까지 메인 타겟의 참격 내성 +0.3
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [OnStartCoin], [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Agility] = 신속 / Haste; [SamjaeGeombeop] = 낭랑검법 / Blade Art of Unrestrained Ripples; [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]
   EN: [OnStartCoin] If this unit has:\n- [Agility]: Deal +([Agility] on self x 20)% damage to the main target (max 60%)\n- [SamjaeGeombeop]: This Coin gains Final Power +3\n- [DrunkAwakeningAlly]: +0.3 to the main target's Slash Resist. until Attack End
   PL: [OnStartCoin] Na sobie:\n- Z efektem [Agility]: obrażenia zadawane głównemu celowi +(wartość [Agility] x 20)% (maks. 60%)\n- Z efektem [SamjaeGeombeop]: moc końcowa tej monety +3\n- Z efektem [DrunkAwakeningAlly]: do końca ataku odporność głównego celu na Cięcie +0,3
47. [Umiejętność powiązana 1101805 (ulepszenia 3–4) — moneta 1, efekt 2 — podsumowanie] [OnStartCoin] [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly]가 있으면, 피해량, 최종 위력, 메인 타겟의 참격 내성 증가
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].coinlist[#0].coindescs[#1].summary ; dataList[id=1101805].levelList[level=4].coinlist[#0].coindescs[#1].summary
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: [OnStartCoin], [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Agility] = 신속 / Haste; [SamjaeGeombeop] = 낭랑검법 / Blade Art of Unrestrained Ripples; [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]
   EN: [OnStartCoin] If this unit has [Agility], [SamjaeGeombeop], and [DrunkAwakeningAlly], deal more damage, gain Final Power, and weaken the main target against Slash, respectively
   PL: [OnStartCoin] Z efektami [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly]: rosną obrażenia, moc końcowa i odporność głównego celu na Cięcie
48. [Umiejętność powiązana 1101805 (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Burst] 5 부여, [Burst] 횟수 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1101805].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst] and +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 5 (licznik +3)
49. [Umiejętność powiązana 1101805 (ulepszenie 3) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 10%만큼 오만 피해
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Umiejętność powiązana 1101805 (ulepszenie 4) — opis] 이 스킬은 외부 효과로 재사용할 수 없음\n\n[WhenUse] 자신의 [Breath] 위력과 모든 공격 대상의 [Burst] 위력의 합 6당, 최종 위력 +1 (최대 <style="highlight">4</style>)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 메인 타겟에게 가하는 피해량 +50% (집중 전투면, 부위로 판정)\n[WhenUse] [Breath] 4 얻음\n\n[EndSkill] [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly] 전부 소모\n[EndSkill] [Hoegwangbanjo] 얻음 (전투당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=4].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Breath], [Burst], [EndSkill], [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly], [Hoegwangbanjo]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [EndSkill] = [공격 종료시] / [Attack End]; [Agility] = 신속 / Haste; [SamjaeGeombeop] = 낭랑검법 / Blade Art of Unrestrained Ripples; [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]; [Hoegwangbanjo] = 낭랑[浪浪] / Unrestrained Ripples [浪浪]
   EN: External effects cannot trigger this Skill to be Reused\n\n[WhenUse] Final Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on all targets of this attack) (max <style="highlight">4</style>)\n[WhenUse] Deal +50% damage to the main target for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[WhenUse] Gain 4 [Breath]\n\n[EndSkill] Consume all [Agility], [SamjaeGeombeop], and [DrunkAwakeningAlly]\n[EndSkill] Gain [Hoegwangbanjo] (once per Encounter)
   PL: Tej umiejętności nie można użyć ponownie efektem zewnętrznym\n\n[WhenUse] Moc końcowa +1 za każde 6 punktów sumy mocy [Breath] na sobie i mocy [Burst] wszystkich celów ataku (maks. <style="highlight">4</style>)\n[WhenUse] Obrażenia zadawane głównemu celowi +50% za każdy cel ataku poniżej wagi ataku tej umiejętności (w walce skupionej liczone wg części)\n[WhenUse] Zyskuje: [Breath] 4\n\n[EndSkill] Zużywa w całości: [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly]\n[EndSkill] Zyskuje: [Hoegwangbanjo] (1 raz na walkę)
51. [Umiejętność powiązana 1101805 (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnStartCoin] 자신에게\n- [Agility]이 있으면, 메인 타겟에게 가하는 피해량 +(자신의 [Agility] x <style="highlight">30</style>)% (최대 60%)\n- [SamjaeGeombeop]이 있으면, 이 코인 최종 위력 +<style="highlight">4</style>\n- [DrunkAwakeningAlly]가 있으면, 공격 종료 시까지 메인 타겟의 참격 내성 +<style="highlight">0.5</style>
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnStartCoin], [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]; [Agility] = 신속 / Haste; [SamjaeGeombeop] = 낭랑검법 / Blade Art of Unrestrained Ripples; [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]
   EN: [OnStartCoin] If this unit has:\n- [Agility]: Deal +([Agility] on self x <style="highlight">30</style>)% damage to the main target (max 60%)\n- [SamjaeGeombeop]: This Coin gains Final Power +<style="highlight">4</style>\n- [DrunkAwakeningAlly]: +<style="highlight">0.5</style> to the main target's Slash Resist. until Attack End
   PL: [OnStartCoin] Na sobie:\n- Z efektem [Agility]: obrażenia zadawane głównemu celowi +(wartość [Agility] x <style="highlight">30</style>)% (maks. 60%)\n- Z efektem [SamjaeGeombeop]: moc końcowa tej monety +<style="highlight">4</style>\n- Z efektem [DrunkAwakeningAlly]: do końca ataku odporność głównego celu na Cięcie +<style="highlight">0,5</style>
52. [Umiejętność powiązana 1101805 (ulepszenie 4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 <style="highlight">20%</style>만큼 오만 피해
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=4].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Umiejętność powiązana 1101806 (ulepszenia 3–4) — nazwa] 취수낭랑[醉睡浪浪]
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].name ; dataList[id=1101806].levelList[level=4].name
   limit: do 60 znaków
   EN: Plastered Sleep, Unrestrained Ripples [醉睡浪浪]
   PL: Pijacki sen, rozkołysane fale
54. [Umiejętność powiązana 1101806 (ulepszenie 3) — opis] 이 스킬은 [Discard] 효과의 대상이 되지 않음\n\n[BeforeUse] [DrunkAwakeningAlly]가 없으면, 대신 ‘진진종참’으로 변경됨\n\n[WhenUse] 합 위력 +(메인 타겟의 부정적인 효과 수/2) (최대 2)\n[WhenUse] 자신의 [Breath] 위력과 모든 공격 대상의 [Burst] 위력의 합 6당, 코인 위력 +1 (최대 3)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 메인 타겟에게 가하는 피해량 +20% (집중 전투면, 부위로 판정)\n[WhenUse] [Breath] 6 얻음\n[WhenUse] 다음 턴에 [Agility] 1 얻음\n\n[EndSkill] [Hoegwangbanjo], [DrunkAwakeningAlly] 전부 소모
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: \n, [Discard], [BeforeUse], [DrunkAwakeningAlly], [WhenUse], [Breath], [Burst], [Agility], [EndSkill], [Hoegwangbanjo]
   znaczenie tagów: [Discard] = 버림 / Discard; [BeforeUse] = [사용전] / [Before Use]; [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [Agility] = 신속 / Haste; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: This Skill cannot be affected by [Discard]\n\n[BeforeUse] If this unit does not have [DrunkAwakeningAlly], replace this Skill with "True Decapitation Deathblow"\n\n[WhenUse] Clash Power +(# of types of negative effects on the main target / 2) (max 2)\n[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on all targets of this attack) (max 3)\n[WhenUse] Deal +20% damage to the main target for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[WhenUse] Gain 6 [Breath]\n[WhenUse] Gain 1 [Agility] next turn\n\n[EndSkill] Consume all [Hoegwangbanjo] and [DrunkAwakeningAlly]
   PL: Na tę umiejętność nie działa efekt [Discard]\n\n[BeforeUse] Bez efektu [DrunkAwakeningAlly] zmienia się zamiast tego w ‘Ostateczne Ścięcie’\n\n[WhenUse] Siła starcia +(liczba negatywnych efektów głównego celu/2) (maks. 2)\n[WhenUse] Moc monety +1 za każde 6 punktów sumy mocy [Breath] na sobie i mocy [Burst] wszystkich celów ataku (maks. 3)\n[WhenUse] Obrażenia zadawane głównemu celowi +20% za każdy cel ataku poniżej wagi ataku tej umiejętności (w walce skupionej liczone wg części)\n[WhenUse] Zyskuje: [Breath] 6\n[WhenUse] Zyskuje na następną turę: [Agility] 1\n\n[EndSkill] Zużywa w całości: [Hoegwangbanjo], [DrunkAwakeningAlly]
55. [Umiejętność powiązana 1101806 (ulepszenia 3–4) — tekst klimatyczny] 취수의 비기이자 절기. 이 기술을 계승받은 자는 도시에 단 2명뿐이라고 알려져 있다.
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].flavor ; dataList[id=1101806].levelList[level=4].flavor
   limit: do 150 znaków
   EN: The Drunken Palm's secret art and crowning technique. Only two souls in the City are said to have inherited it.
   PL: Sekretna i szczytowa technika Pijanej Dłoni. Podobno w całym Mieście tylko 2 ludzi ją odziedziczyło.
56. [Umiejętność powiązana 1101806 (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101806].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Umiejętność powiązana 1101806 (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
58. [Umiejętność powiązana 1101806 (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101806].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [Umiejętność powiązana 1101806 (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1101806].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 5
60. [Umiejętność powiązana 1101806 (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1101806].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Umiejętność powiązana 1101806 (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnStartCoin]\n- 메인 타겟에게 가하는 피해량 +40%\n- 이 코인 최종 위력 +3\n- 공격 종료 시까지 메인 타겟의 참격 내성 +0.3
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [OnStartCoin]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]
   EN: [OnStartCoin]\n- Deal +40% damage to the main target\n- This Coin gains Final Power +3\n- +0.3 to the main target's Slash Resist. until Attack End
   PL: [OnStartCoin]\n- Obrażenia zadawane głównemu celowi +40%\n- Moc końcowa tej monety +3\n- Do końca ataku odporność głównego celu na Cięcie +0,3
62. [Umiejętność powiązana 1101806 (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 10%만큼 오만 피해
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [Umiejętność powiązana 1101806 (ulepszenia 3–4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1101806].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
64. [Umiejętność powiązana 1101806 (ulepszenie 4) — opis] 이 스킬은 [Discard] 효과의 대상이 되지 않음\n\n[BeforeUse] [DrunkAwakeningAlly]가 없으면, 대신 ‘진진종참’으로 변경됨\n\n[WhenUse] 합 위력 +(<style="highlight">메인 타겟의 부정적인 효과 수</style>) (최대 2)\n[WhenUse] 자신의 [Breath] 위력과 모든 공격 대상의 [Burst] 위력의 합 6당, 코인 위력 +1 (최대 <style="highlight">4</style>)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 메인 타겟에게 가하는 피해량 +<style="highlight">40%</style> (집중 전투면, 부위로 판정)\n[WhenUse] [Breath] 6 얻음\n[WhenUse] 다음 턴에 [Agility] <style="highlight">2</style> 얻음\n\n[EndSkill] [Hoegwangbanjo], [DrunkAwakeningAlly] 전부 소모
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=4].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Discard], [BeforeUse], [DrunkAwakeningAlly], [WhenUse], [Breath], [Burst], [Agility], [EndSkill], [Hoegwangbanjo]
   znaczenie tagów: [Discard] = 버림 / Discard; [BeforeUse] = [사용전] / [Before Use]; [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]; [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [Agility] = 신속 / Haste; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: This Skill cannot be affected by [Discard]\n\n[BeforeUse] If this unit does not have [DrunkAwakeningAlly], replace this Skill with "True Decapitation Deathblow"\n\n[WhenUse] Clash Power +(<style="highlight"># of types of negative effects on the main target</style>) (max 2)\n[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on all targets of this attack) (max <style="highlight">4</style>)\n[WhenUse] Deal +<style="highlight">40%</style> damage to the main target for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[WhenUse] Gain 6 [Breath]\n[WhenUse] Gain <style="highlight">2</style> [Agility] next turn\n\n[EndSkill] Consume all [Hoegwangbanjo] and [DrunkAwakeningAlly]
   PL: Na tę umiejętność nie działa efekt [Discard]\n\n[BeforeUse] Bez efektu [DrunkAwakeningAlly] zmienia się zamiast tego w ‘Ostateczne Ścięcie’\n\n[WhenUse] Siła starcia +(<style="highlight">liczba negatywnych efektów głównego celu</style>) (maks. 2)\n[WhenUse] Moc monety +1 za każde 6 punktów sumy mocy [Breath] na sobie i mocy [Burst] wszystkich celów ataku (maks. <style="highlight">4</style>)\n[WhenUse] Obrażenia zadawane głównemu celowi +<style="highlight">40%</style> za każdy cel ataku poniżej wagi ataku tej umiejętności (w walce skupionej liczone wg części)\n[WhenUse] Zyskuje: [Breath] 6\n[WhenUse] Zyskuje na następną turę: [Agility] <style="highlight">2</style>\n\n[EndSkill] Zużywa w całości: [Hoegwangbanjo], [DrunkAwakeningAlly]
65. [Umiejętność powiązana 1101806 (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">+4</style> [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +<style="highlight">4</style>)
66. [Umiejętność powiązana 1101806 (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnStartCoin]\n- 메인 타겟에게 가하는 피해량 +<style="highlight">60%</style>\n- 이 코인 최종 위력 +<style="highlight">4</style>\n- 공격 종료 시까지 메인 타겟의 참격 내성 +<style="highlight">0.5</style>
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnStartCoin]
   znaczenie tagów: [OnStartCoin] = [코인 시작 시] / [Coin Start]
   EN: [OnStartCoin]\n- Deal +<style="highlight">60%</style> damage to the main target\n- This Coin gains Final Power +<style="highlight">4</style>\n- +<style="highlight">0.5</style> to the main target's Slash Resist. until Attack End
   PL: [OnStartCoin]\n- Obrażenia zadawane głównemu celowi +<style="highlight">60%</style>\n- Moc końcowa tej monety +<style="highlight">4</style>\n- Do końca ataku odporność głównego celu na Cięcie +<style="highlight">0,5</style>
67. [Umiejętność powiązana 1101806 (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 <style="highlight">20%</style>만큼 오만 피해
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Pasywka bojowa [1101801] — nazwa] 취수의 가르침
   źródło: Passives.json :: dataList[id=1101801].name
   limit: do 50 znaków
   EN: Teachings of the Drunken Palm
   PL: Nauki Pijanej Dłoni
69. [Pasywka bojowa [1101801] — opis] 전투 시작 시 자신과 자신을 제외한 편성 순서가 가장 빠른 <H사> 소속 아군 인격 (최대 공명 수)명에게 [SamjaeGeombeop] 부여 (최대 8명)\n\n전투 시작 시 모든 적에게 [Paju] 부여 (집중 전투면, 부위로 판정)
   źródło: Passives.json :: dataList[id=1101801].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [SamjaeGeombeop], [Paju]
   znaczenie tagów: [SamjaeGeombeop] = 낭랑검법 / Blade Art of Unrestrained Ripples; [Paju] = 파주 / Ruinpour
   EN: Combat Start: Apply [SamjaeGeombeop] to this unit and (highest Reson.) other <H Corp.> allies with the earliest Deployment order (max 8 units)\n\nCombat Start: Inflict [Paju] on all enemies (in Focused Encounters, the Parts)
   PL: Na początku walki nakłada: [SamjaeGeombeop] na siebie i (najwyższy rezonans) sojuszniczych Tożsamości <H Corp.> (poza tą) najwcześniejszych w składzie (maks. 8)\n\nNa początku walki nakłada: [Paju] na wszystkich wrogów (w walce skupionej liczone wg części)
70. [Pasywka bojowa [1101802] — nazwa] 오래되어 독한 탁주에… 맑은 정수가 떠오를 터.
   źródło: Passives.json :: dataList[id=1101802].name
   limit: do 140 znaków
   EN: The unsieved dregs of old, cloudy wine will settle... and the clear, crisp waters shall spring forth.
   PL: Ze starego, mocnego mętnego wina… wypłynie czysta woda.
71. [Pasywka bojowa [1101802] — opis] 턴 시작 시 자신에게 [DrunkAwakeningAlly]가 없고, 자신의 [SipOfAlcoholAlly]이 8 이상이면, [SipOfAlcoholAlly]을 8 소모하고 [DrunkAwakeningAlly] 얻음\n\n대기 해제 또는 복귀로 등장한 턴에 [SipOfAlcoholAlly] 4 얻음\n\n홍원 군주 홍루의 ‘흑수군주’ 패시브로 일방공격 명령 받을 때 <흑수> 또는 <가씨 가문> 소속으로 간주함
   źródło: Passives.json :: dataList[id=1101802].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n, [DrunkAwakeningAlly], [SipOfAlcoholAlly]
   znaczenie tagów: [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]; [SipOfAlcoholAlly] = 한 모금(眞) / Swig (眞)
   EN: Turn Start: At 8+ [SipOfAlcoholAlly], if this unit does not have [DrunkAwakeningAlly], consume 8 [SipOfAlcoholAlly] to gain [DrunkAwakeningAlly]\n\nOn the turn this unit Substitutes in or Returns to the battlefield, gain 4 [SipOfAlcoholAlly]\n\nWhen this unit activates an Unopposed Attack due to The Lord of Hongyuan Hong Lu's "The Heishou Lord" Passive, treat this unit as a <Heishou Pack> or <Jia Family> Identity
   PL: Jeśli na początku tury nie ma efektu [DrunkAwakeningAlly], a [SipOfAlcoholAlly] na sobie wynosi co najmniej 8, zużywa: [SipOfAlcoholAlly] 8 i zyskuje: [DrunkAwakeningAlly]\n\nW turze wejścia z rezerwy lub powrotu zyskuje: [SipOfAlcoholAlly] 4\n\nPrzy rozkazie ataku jednostronnego z pasywki ‘Władca Heishou’ Hong Lu (Władca Hongyuan) liczy się jako członek <Heishou> lub <Rodu Jia>
72. [Pasywka bojowa [1101811] — nazwa] 취수의 가르침
   źródło: Passives.json :: dataList[id=1101811].name
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [Pasywka bojowa [1101811] — opis] 전투 시작 시 자신과 자신을 제외한 편성 순서가 가장 빠른 <H사> 소속 아군 인격 (1 + 최대 공명 수)명에게 [SamjaeGeombeop] 부여 (최대 8명)\n\n전투 시작 시 모든 적에게 [Paju] 부여 (집중 전투면, 부위로 판정)
   źródło: Passives.json :: dataList[id=1101811].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [SamjaeGeombeop], [Paju]
   znaczenie tagów: [SamjaeGeombeop] = 낭랑검법 / Blade Art of Unrestrained Ripples; [Paju] = 파주 / Ruinpour
   EN: Combat Start: Apply [SamjaeGeombeop] to this unit and (highest Reson. + 1) other allied <H Corp.> Identities with the earliest Deployment order (max 8 units)\n\nCombat Start: Inflict [Paju] on all enemies (in Focused Encounters, the Parts)
   PL: Na początku walki nakłada: [SamjaeGeombeop] na siebie i (1 + najwyższy rezonans) sojuszniczych Tożsamości <H Corp.> (poza tą) najwcześniejszych w składzie (maks. 8)\n\nNa początku walki nakłada: [Paju] na wszystkich wrogów (w walce skupionej liczone wg części)
74. [Pasywka wsparcia [1101821] — nazwa] 만취 수행
   źródło: Passives.json :: dataList[id=1101821].name
   limit: do 40 znaków
   EN: Plastered Training
   PL: Pijacki trening
75. [Pasywka wsparcia [1101821] — opis] 편성 순서가 가장 빠른 아군 인격 1명이 [Burst] 위력 또는 [Burst] 횟수를 부여하는 기본 공격 스킬로 가하는 피해량 +(해당 아군의 잃은 체력 비율/2)% (최대 20%, 소수점 버림)
   źródło: Passives.json :: dataList[id=1101821].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: The ally with the earliest Deployment Order deals +(missing HP percentage on self / 2)% damage using Base Attack Skills that inflict [Burst] Potency or [Burst] Count (max 20%, rounded down)
   PL: 1 sojusznicza Tożsamość najwcześniejsza w składzie: obrażenia zadawane podstawowymi umiejętnościami ataku, które nakładają moc lub licznik [Burst], +(utracony procent HP tego sojusznika/2)% (maks. 20%, z zaokrągleniem w dół)
76. [Kwestia głosowa [get_11018_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=get_11018_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
77. [Kwestia głosowa [get_11018_1] (Identity Acquisition)] 너무 아니꼽게 보진 마쇼. 잔치판에 술 한잔 얻어먹으러 온 누추한 걸뱅이가 어디 이 늙은이 뿐이랴?
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=get_11018_1].dlg
   limit: do 180 znaków
   EN: Easy, friend, no need for the sour face. Surely this old soul isn't the only poor, ragged drifter come to leech some liquor at this party.
   PL: Nie patrz tak krzywo. Czyż tylko ten stary obdartus przyszedł na ucztę wyżebrać łyczek?
78. [Kwestia głosowa [lobby_morning_11018_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=lobby_morning_11018_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
79. [Kwestia głosowa [lobby_morning_11018_1] (Morning Greeting)] 어허. 불청객이라 내쫓기 전에 내 손에 들린 것 좀 봐주지 않겠는가? 푸하… 사씨 가문에서 받은 귀한 독초. 달아둔 외상값으론 충분할 테지.\n셈이 끝나면 술상 하나 내어주게. 밤새 악덕한 고용주 밑에서 일했더니 삭신이 쑤시는군.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=lobby_morning_11018_1].dlg
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ah-ah. You're a little too quick to show an uninvited guest the door. Have a look at what's in my hand, hm? Phoo-ie... A rare little poison herb, courtesy of the Shi family. That ought to kill off my bar tab, eh?\nGo on and settle up—if we're square, set me a spread and a jar of wine. The one who hired me had no mercy on these old bones with all the overnight work.
   PL: Ejże. Zanim wyrzucisz nieproszonego gościa, może spojrzysz, co trzymam w ręku? Puha… Cenne trujące ziele od rodu Shi. Starczy na mój rachunek w karczmie.\nJak się rozliczymy, postaw mi stół z winem. Całą noc harowałem dla bezwzględnego pracodawcy, aż mnie łamie w kościach.
80. [Kwestia głosowa [lobby_noon_11018_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=lobby_noon_11018_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
81. [Kwestia głosowa [lobby_noon_11018_1] (Afternoon Greeting)] 백주대낮부터 인사불성 바닥을 뒹군다고 비웃지들 마시게. 술에 취하든 안 취하든 홍원이 돌아버린 것은 매한가지 아니던가?\n흐하핫. 이리 돌아버린 것을 보니 홍원의 영광도 명줄이 길진 않겠구나. 곧 이 주정뱅이와 같은 꼴을 면치 못할 테지.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=lobby_noon_11018_1].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: No sport to be had in mocking a useless drunk sprawled senseless in broad daylight, folks. Drink or no drink, it's all the same with Hongyuan, going round the bend in the head, ain't it?\nHoo, hah hah! Round and round it reels. Hongyuan's grand old glory is one tipsy stumble away from rolling in the dirt, right beside this old drunkard.
   PL: Nie śmiejcie się, że od białego dnia tarzam się po ziemi bez czucia. Pijany czy trzeźwy, Hongyuan i tak oszalało, czyż nie?\nHhahah. Skoro tak oszalało, to i chwała Hongyuan długo nie pociągnie. Wkrótce skończy jak ten pijak.
82. [Kwestia głosowa [lobby_night_11018_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=lobby_night_11018_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
83. [Kwestia głosowa [lobby_night_11018_1] (Evening Greeting)] 주정꾼 처음 보시는가? 괜시리 핀잔 주진 말고 갈길 가시게.\n밤중에 일하러 나온 것도 서러운데, 술이라도 진창 마셔야 속이 풀리지.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=lobby_night_11018_1].dlg
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Never seen a rambling drunkard well and truly in the gourd? Well, now you have. The road goes on that way—save the lecture for another soul.\nThere's no better balm than a bellyful of wine for the misery of an overnight gig.
   PL: Pijaka nigdy nie widziałeś? Nie gderaj na darmo, tylko idź swoją drogą.\nI tak przykro, że trzeba w nocy iść do roboty, to choć wina trzeba się nażłopać, żeby ulżyło.
84. [Kwestia głosowa [smalltalk_11018_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=smalltalk_11018_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
85. [Kwestia głosowa [smalltalk_11018_1] (Chatter #1)] 동부십검이라. 그 시절에는 검으로 누굴 베었는지, 무엇을 베었는지가 인생의 전부였다네.\n…어리석었지. 눈앞에 보이는 것들에 급급해 지켜야 할 것을 지키지 못하고, 남겨야 할 것을 남기지 못했으니… 지나가는 아무개가 바보 천치라 손가락질해도 할 말이 없어.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=smalltalk_11018_1].dlg
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ah, the Ten Blades of the East... There's a name I haven't worn in a while. To hear me tell it in those days, all that measured my life was who and what I cut down with my blade.\n... Fool that I was. Poor use I made of my eyes, fixing them only on what was within reach of my sword and failing to protect what had to be kept safe. And what should've lived on after me... well. Any stranger in the street could point at me, call me a damned dizzard, and wouldn't get an argument out of me.
   PL: Dziesięć Ostrzy Wschodu, powiadasz. W tamtych czasach całym moim życiem było to, kogo i co ciąłem mieczem.\n…Głupi byłem. Goniłem za tym, co miałem przed oczami, i nie ochroniłem tego, co trzeba było chronić, nie zostawiłem tego, co trzeba było zostawić… Gdyby byle przechodzień pokazał mnie palcem i nazwał skończonym durniem, nie miałbym nic na swoją obronę.
86. [Kwestia głosowa [smalltalk_11018_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=smalltalk_11018_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
87. [Kwestia głosowa [smalltalk_11018_2] (Chatter #2)] 또… 사람비가 내리는구나. 독심도 악심도 드러내지 못할 이빨과 같아 모두 비워냈건만, 어찌 이 후회는 버려도 버려도 다시 차오르는지.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=smalltalk_11018_2].dlg
   limit: do 360 znaków
   EN: Another downpour... Another shower of people falling. Venom dripping within, malice devouring... Fangs I could never show anyone, the pair of them. I've emptied my heart of both, yet this cupful of regret... I empty it again and again, but it always fills right back to the brim.
   PL: Znowu… pada deszcz ludzi. Truciznę i złość w sercu, jak kły, których nie wolno pokazać, wymiotłem do cna, a mimo to czemu ten żal, choć wylewam go i wylewam, wciąż napływa?
88. [Kwestia głosowa [smalltalk_11018_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=smalltalk_11018_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
89. [Kwestia głosowa [smalltalk_11018_3] (Chatter #3)] 본래 진정한 비기는 필부들의 입에 오르내리지 않는 법이거늘. 손짓 하나, 발짓 하나에 왜들 그리 거창한 이름을 붙이고 그러나… 싶군.\n내 걸음은 그저 술과 꿈에 취한 채, 정처 없이 돌아다닌 발자국일 뿐이라네.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=smalltalk_11018_3].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A truly secret technique doesn't get passed from mouth to mouth among laymen. Why give unnecessary, flashy names to a little turn of the hand or a step to the side?\nAs for my steps—ah, well, with wine going to my head and dreamy stupor doing the rest, all I've got to show for it is a trail of footprints wandering heaven-knows-where.
   PL: Prawdziwa tajna technika z natury nie trafia na języki prostaczków. Czemu każdemu ruchowi ręki, każdemu ruchowi nogi nadajecie takie górnolotne nazwy… nie pojmuję.\nMoje kroki to tylko ślady włóczęgi, który snuje się bez celu, pijany winem i snem.
90. [Kwestia głosowa [smalltalk_11018_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=smalltalk_11018_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
91. [Kwestia głosowa [smalltalk_11018_4] (Post-Uptie Chat 1)] 알을 깨고 나오면 무엇하나. 고개를 들어도 지붕 삼을 하늘이 없고, 하늘 삼은 웬 지붕만 덩그러니 있는 이 홍원에선…\n크으… 바닥에 몸 뉘어 마시는 술 한 모금이 전부인 것을.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=smalltalk_11018_4].dlg
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A bird pecks its way out of the shell only to find... what? It lifts its head to the firmament, only to find some roof this land calls the sky. Here in Hongyuan, a land want of heavens...\nMmmh... There's nothing more to life than a ground to rest my back and a gourd to swig wine from.
   PL: Na co komu rozbić skorupę? Podniesiesz głowę, a nie ma nieba za dach, jest tylko jakiś dach udający niebo, tu, w Hongyuan…\nKhh… Wszystko, co jest, to łyk wina wypity na leżąco.
92. [Kwestia głosowa [smalltalk_11018_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=smalltalk_11018_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
93. [Kwestia głosowa [smalltalk_11018_5] (Post-Uptie Chat 2)] 소리가 사라지니 필부는 첫수에 나가 떨어졌고… 형태가 사라지니 감히 정면에서 맞서는 이가 없었지.\n대단치도 않은 재간이거늘. 요즘 것들은 기술을 다룰 궁리는 하지 않고, 써먹을 궁리만 하니… 덕분에 이 늙은이가 여즉 벌어 먹고 사는군.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=smalltalk_11018_5].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: With the sound emptied, down went the common run of peasants at the very first stroke. Next emptied was the form, and no soul dared meet my blade head-on.\nHardly a knack to boast of, but whippersnappers these days... they'd rather make a tool out of art than hone it for its own sake... Well, their laziness buys this old man his supper.
   PL: Gdy znika dźwięk, prostak pada przy pierwszym ruchu… gdy znika forma, nikt nie śmie stanąć twarzą w twarz.\nNic wielkiego, ot, sztuczka. A dzisiejsza młodzież nie myśli, jak technikę opanować, tylko jak jej użyć… dzięki temu ten stary wciąż jakoś zarabia na chleb.
94. [Kwestia głosowa [neglect_11018_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=neglect_11018_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
95. [Kwestia głosowa [neglect_11018_1] (Idle)] 연배에 비해 어려보인다라. 흐핫! 그런 건 청운을 품은 젊은이들에게나 해야지… 어찌 이 늙은이에게 그런 터무니 없는 농을 던지시는가?
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=neglect_11018_1].dlg
   limit: do 280 znaków
   EN: You'd have put me down for younger, eh? *tzzt* Ha ha! Go tell that sort of thing to some youngster with his heart set on the clouds, not an old soak like me. What an absurd joke to make at the expense of an elder!
   PL: Że wyglądam młodo jak na swoje lata? Hhah! Takie rzeczy mów młodzikom z głową w obłokach… czemu rzucasz staremu takie niedorzeczne żarty?
96. [Kwestia głosowa [gacksung_11018_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=gacksung_11018_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
97. [Kwestia głosowa [gacksung_11018_1] (Uptying)] 술병 하나 손에 쥐고 나타나, 야음 속으로 사라지니… 세간에서 이름 붙이길 취수야객이라 하더이다.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=gacksung_11018_1].dlg
   limit: do 210 znaków
   EN: He emerges with a sole liquor bottle in hand, only to fade into the nightly shadow... And so the world has seen fit to name him Night Drifter of the Drunken Palm.
   PL: Zjawia się z butelką w dłoni i znika w mroku nocy… Ludzie nazwali go Nocnym Wędrowcem Pijanej Dłoni.
98. [Kwestia głosowa [formation_11018_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=formation_11018_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
99. [Kwestia głosowa [formation_11018_1] (Deployment)] 달아둔 외상값만 갚아주시게. 술값까지 쥐여주면 더할 나위없이 좋고.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=formation_11018_1].dlg
   limit: do 210 znaków
   EN: Settle what I've got chalked up at the kezhan, and you've got yourself a deal. If you're feeling generous, a little something for the next bottle would be grand.
   PL: Spłać tylko mój rachunek w karczmie. A jak jeszcze dorzucisz na wino, będzie jak najlepiej.
100. [Kwestia głosowa [battleentry_11018_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battleentry_11018_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
101. [Kwestia głosowa [battleentry_11018_1] (Stage Entry)] 자네들 알아서 하시게나. 나도 알아서 할 테니.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battleentry_11018_1].dlg
   limit: do 120 znaków
   EN: You folks do what you do. This old fellow's got his own.
   PL: Wy róbcie swoje. Ja zrobię swoje.
102. [Kwestia głosowa [battle_select_11018_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_select_11018_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
103. [Kwestia głosowa [battle_select_11018_1] (Viewed in Battle)] 불안할수록 타인을 보려 하지 말고 스스로를 돌아보시게.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_select_11018_1].dlg
   limit: do 140 znaków
   EN: Don't go searching other folks' faces when your own heart's uneasy. That's the time to have a look inside.
   PL: Im większy niepokój, tym mniej patrz na innych, a bardziej zajrzyj w siebie.
104. [Kwestia głosowa [battle_endcommand_11018_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_endcommand_11018_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
105. [Kwestia głosowa [battle_endcommand_11018_1] (Commencing Attack)] 탁주 한잔이면 뭣이 두려우랴.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_endcommand_11018_1].dlg
   limit: do 120 znaków
   EN: No place for fear with a good cup of cloudy wine.
   PL: Z kubkiem mętnego wina czegóż się bać?
106. [Kwestia głosowa [battle_enemy_break_11018_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_enemy_break_11018_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
107. [Kwestia głosowa [battle_enemy_break_11018_1] (Enemy Stagger)] 품이 훤히 열렸군.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_enemy_break_11018_1].dlg
   limit: do 120 znaków
   EN: Left yourself open there.
   PL: Odsłoniłeś się na całego.
108. [Kwestia głosowa [battle_break_11018_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_break_11018_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
109. [Kwestia głosowa [battle_break_11018_1] (Staggered)] 어이쿠… 노인 좀 공경하시게.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_break_11018_1].dlg
   limit: do 120 znaków
   EN: Oof... You're one ill-bred whippersnapper!
   PL: Ojej… Okaż trochę szacunku starszym.
110. [Kwestia głosowa [battle_kill_11018_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_kill_11018_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
111. [Kwestia głosowa [battle_kill_11018_1] (Enemy Killed)] 잘 가시게나.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_kill_11018_1].dlg
   limit: do 120 znaków
   EN: Safe travels, eh?
   PL: Bywaj.
112. [Kwestia głosowa [battle_dead_11018_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_dead_11018_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
113. [Kwestia głosowa [battle_dead_11018_1] (Death)] 이제야… 몸 좀 뉘이고…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_dead_11018_1].dlg
   limit: do 120 znaków
   EN: About time... for a lie-down...
   PL: Wreszcie… można się położyć…
114. [Kwestia głosowa [choice_success_p_11018_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=choice_success_p_11018_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
115. [Kwestia głosowa [choice_success_p_11018_2] (Check Passed)] 마음을 비우면 이리도 쉬운 것을.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=choice_success_p_11018_2].dlg
   limit: do 120 znaków
   EN: Empty your mind, and nothing's too hard.
   PL: Opróżnij umysł, a wszystko idzie tak łatwo.
116. [Kwestia głosowa [choice_fail_n_11018_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=choice_fail_n_11018_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
117. [Kwestia głosowa [choice_fail_n_11018_1] (Check Failed)] 입이 댓발 나오셨군. 거 내가 뭐랬는가? 욕심이 과하면 일을 그르치는 법이지.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=choice_fail_n_11018_1].dlg
   limit: do 160 znaków
   EN: A long face, a pout... Heh. What'd I tell you? Trouble starts right about when you decide that enough isn't quite enough.
   PL: Ale się nadąsałeś. A co mówiłem? Przesadna chciwość psuje robotę.
118. [Kwestia głosowa [battle_clear_11018_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_clear_11018_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
119. [Kwestia głosowa [battle_clear_11018_1] (Victory Cry)] 나는 그저 텅 비어 거센 바람에 쓸려가는 늙은이일 뿐이라네. 풍향을 멋대로 비틀고 만드는 높으신 분들과는 마땅찮은 인연조차 없지. 그러니 하루 벌어 하루 먹고 사는 이 불쌍한 삯일꾼에 대해선 잊으시게.
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_clear_11018_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I'm just a poor, old gig worker living hand to mouth, spent like an emptied gourd a strong gust sends tumbling down the road. I've no ties worth mentioning to the high and mighty who make and bend the very currents.\nYou'd best forget about me and move on.
   PL: Jestem tylko pustym starcem, którego niesie silny wiatr. Z wielmożami, którzy po swojemu wykręcają wiatry, nie łączą mnie nawet marne związki.\nZapomnij więc o tym biednym wyrobniku, który żyje z dnia na dzień.
120. [Kwestia głosowa [battle_clear_ex_11018_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_clear_ex_11018_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
121. [Kwestia głosowa [battle_clear_ex_11018_1] (Extra Conditions Fulfilled)] 몸보다 마음이 앞서니 그 의도가 유리구슬보다 투명하고… 칼끝에 허실을 섞으려 하지 않으니 뭉툭한 나뭇가지와 다를 바가 없구나.\n푸흐… 애송아. 그런 속 빈 무예로 당최 무엇을 베려했더냐?
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_clear_ex_11018_1].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Your mind outpaces your body, your intent more transparent than a glass globe... and the edge of your blade is dull as a blunt twig, for it has very little heart for feints.\nPhoo-ie... little pup, you've learned how to make it look like swordplay, but what were you hoping to cut with a move so hollow?
   PL: Umysł wyprzedza ciało, więc zamiar przejrzystszy niż szklana kulka… a w czubek ostrza nie chcesz wmieszać pozoru i prawdy, więc nie różni się od tępego patyka.\nPuhh… Żółtodziobie. Cóż ty chciałeś przeciąć taką pustą sztuką?
122. [Kwestia głosowa [battle_defeat_11018_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_defeat_11018_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
123. [Kwestia głosowa [battle_defeat_11018_1] (Defeat Wail)] 무엇 하나 건진 것도 남긴 것도 없이 무상하게 살아온 인생. 비루하게나마 살만큼 살았으니… 이리 떠나는 것 또한 순리… 아니겠나…
   źródło: PersonalityVoiceDlg/Voice_Sinclair_Nightdrift_11018.json :: dataList[id=battle_defeat_11018_1].dlg
   limit: do 290 znaków
   EN: A meaningless life of having gained nor left behind nothing... A pathetic way to live, and I've had my share of it.  If this is how this old man should take his leave... well, that's just the way things are... isn't it...?
   PL: Marne życie, z którego nic nie wyłowiłem i po którym nic nie zostawiłem. Choć nędznie, przeżyłem swoje… więc i takie odejście to porządek rzeczy… czyż nie…
