# Grzesznik #12: Gregor — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Gregor** (그레고르) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] Lobotomy E.G.O::Lamp — Gregor — 로보토미 E.G.O:: 램프
- ID Tożsamości: `11214` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 86 · szybkość: 1–6 / 1–5 / 1–4 / 1–4
- odporności: Slash ×1 (Normal), Penetrate ×0,5 (Endured), Hit ×2 (Fatal) · słowa kluczowe: Sinking, Burn

1. [Karta Tożsamości — tytuł] 로보토미 E.G.O::\n램프
   źródło: Personalities.json :: dataList[id=11214].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lobotomy E.G.O::Lamp
   PL: Lobotomy E.G.O::\nLamp
2. [Karta Tożsamości — nazwa] 그레고르
   źródło: Personalities.json :: dataList[id=11214].name
   limit: do 40 znaków
   EN: Gregor
   PL: Gregor
3. [Karta Tożsamości — nazwa z tytułem] 그레고르
   źródło: Personalities.json :: dataList[id=11214].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 그레고르의 열네번째 인격
   źródło: Personalities.json :: dataList[id=11214].desc
   limit: do 120 znaków
   EN: Gregor’s 14th Identity
   PL: Czternasta Tożsamość Gregora
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 영거리 주시
   źródło: Skills_personality-12.json :: dataList[id=1121401].levelList[level=1].name ; dataList[id=1121401].levelList[level=2].name ; dataList[id=1121401].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Penetrate · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Intense Stare: Zero-Range
   PL: Intensywne spojrzenie: zero dystansu
6. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 다음 턴에 [Binding] 1 얻음
   źródło: Skills_personality-12.json :: dataList[id=1121401].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Binding]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Binding] = 속박 / Bind
   EN: [WhenUse] Gain 1 [Binding] next turn
   PL: [WhenUse] Zyskuje na następną turę: [Binding] 1
7. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121401].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1121401].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 1 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 1
8. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-12.json :: dataList[id=1121401].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1121401].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
9. [Umiejętność 1 (×3) (ulepszenie 2) — opis] 아래 조건 중 하나라도 만족 시, 코인 위력 +1\n- 자신의 속도가 1 이하인 경우\n- 대상에게 [DelusionGregBigBird]이 있는 경우\n[WhenUse] 다음 턴에 [Binding] 1 얻음
   źródło: Skills_personality-12.json :: dataList[id=1121401].levelList[level=2].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [DelusionGregBigBird], [WhenUse], [Binding]
   znaczenie tagów: [DelusionGregBigBird] = 현혹 / Dazzle; [WhenUse] = [사용시] / [On Use]; [Binding] = 속박 / Bind
   EN: If any of the following conditions are met, Coin Power +1\n- If this unit's Speed is 1 or slower\n- If target has [DelusionGregBigBird]\n[WhenUse] Gain 1 [Binding] next turn
   PL: Po spełnieniu choć jednego z warunków: moc monety +1\n- Własna szybkość wynosi 1 lub mniej\n- Cel ma efekt [DelusionGregBigBird]\n[WhenUse] Zyskuje na następną turę: [Binding] 1
10. [Umiejętność 1 (×3) (ulepszenie 4) — opis] 아래 조건 중 하나라도 만족 시, 코인 위력 +1\n<style="highlight">- 대상의 속도가 자신보다 3 이상 높은 경우</style>\n- 자신의 속도가 1 이하인 경우\n- 대상에게 [DelusionGregBigBird]이 있는 경우\n<style="highlight">[WhenUse] 대상의 [Sinking]과 [Combustion]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 다음 턴에 [Binding] 1 얻음
   źródło: Skills_personality-12.json :: dataList[id=1121401].levelList[level=4].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DelusionGregBigBird], [WhenUse], [Sinking], [Combustion], [Binding]
   znaczenie tagów: [DelusionGregBigBird] = 현혹 / Dazzle; [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [Combustion] = 화상 / Burn; [Binding] = 속박 / Bind
   EN: If any of the following conditions are met, Coin Power +1\n<style="highlight">- If target's Speed is faster than this unit's by 3 or more</style>\n- If this unit's Speed is 1 or slower\n- If target has [DelusionGregBigBird]\n<style="highlight">[WhenUse] If target has 6+ ([Sinking] + [Combustion]), Coin Power +1</style>\n[WhenUse] Gain 1 [Binding] next turn
   PL: Po spełnieniu choć jednego z warunków: moc monety +1\n<style="highlight">- Cel jest szybszy od tej jednostki o co najmniej 3</style>\n- Własna szybkość wynosi 1 lub mniej\n- Cel ma efekt [DelusionGregBigBird]\n<style="highlight">[WhenUse] Jeśli suma efektów [Sinking] i [Combustion] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Zyskuje na następną turę: [Binding] 1
11. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-12.json :: dataList[id=1121401].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
12. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 3 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 3
13. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 보이지 않는 것으로 보이는 것을 부수고
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=1].name ; dataList[id=1121402].levelList[level=2].name ; dataList[id=1121402].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Penetrate · moc bazowa: 3 · monety: 4 (+3)
   limit: do 60 znaków
   EN: Destroy the Visible with the Invisible
   PL: Niewidzialnym zniszczyć widzialne
14. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 1 증가
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +1 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +1)
15. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 30%만큼 타격 피해
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1121402].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1121402].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal (30% of this Coin's final damage) Blunt damage
   PL: [OnSucceedAttack] Obrażenia od Uderzenia równe 30% końcowych obrażeń tej monety
16. [Umiejętność 2 (×2) (ulepszenia 1–2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1121402].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
17. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 30%만큼 타격 피해
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1121402].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1121402].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1121402].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1121402].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
19. [Umiejętność 2 (×2) (ulepszenie 2) — opis] 아래 조건 중 하나라도 만족 시, 합 위력 +2\n- 자신의 속도가 1 이하인 경우\n- 대상에게 [DelusionGregBigBird]이 있는 경우
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=2].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [DelusionGregBigBird]
   znaczenie tagów: [DelusionGregBigBird] = 현혹 / Dazzle
   EN: If any of the following conditions are met, Clash Power +2\n- If this unit's Speed is 1 or slower\n- If target has [DelusionGregBigBird]
   PL: Po spełnieniu choć jednego z warunków: siła starcia +2\n- Własna szybkość wynosi 1 lub mniej\n- Cel ma efekt [DelusionGregBigBird]
20. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
21. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=2].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1)
22. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 아래 조건 중 하나라도 만족 시, 합 위력 +2\n<style="highlight">- 대상의 속도가 자신보다 3 이상 높은 경우</style>\n- 자신의 속도가 1 이하인 경우\n- 대상에게 [DelusionGregBigBird]이 있는 경우\n<style="highlight">[WhenUse] 대상의 [Sinking]과 [Combustion]의 합이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=4].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DelusionGregBigBird], [WhenUse], [Sinking], [Combustion]
   znaczenie tagów: [DelusionGregBigBird] = 현혹 / Dazzle; [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [Combustion] = 화상 / Burn
   EN: If any of the following conditions are met, Clash Power +2\n<style="highlight">- If target's Speed is faster than this unit's by 3 or more</style>\n- If this unit's Speed is 1 or slower\n- If target has [DelusionGregBigBird]\n<style="highlight">[WhenUse] If target has 6+ ([Sinking] + [Combustion]), Coin Power +1</style>
   PL: Po spełnieniu choć jednego z warunków: siła starcia +2\n<style="highlight">- Cel jest szybszy od tej jednostki o co najmniej 3</style>\n- Własna szybkość wynosi 1 lub mniej\n- Cel ma efekt [DelusionGregBigBird]\n<style="highlight">[WhenUse] Jeśli suma efektów [Sinking] i [Combustion] celu wynosi co najmniej 6: moc monety +1</style>
23. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
24. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121402].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +2)
26. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 등불에 현혹된 것에는 구원을
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=3].name ; dataList[id=1121403].levelList[level=4].name
   kontekst: grzech: Pride · typ: Penetrate · moc bazowa: 5 · monety: 3 (+4)
   limit: do 60 znaków
   EN: Salvation for those Enchanted by the Lamp
   PL: Zbawienie dla oczarowanych lampą
27. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 아래 조건 중 하나라도 만족 시, 코인 위력 +1, 피해량 +20%\n- 자신의 속도가 1 이하인 경우\n- 대상에게 [DelusionGregBigBird]이 있는 경우\n[WhenUse] 대상에게 [DelusionGregBigBird]이 있으면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경되고 합 위력 +3
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=3].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [DelusionGregBigBird], [WhenUse], [SuperCoin]
   znaczenie tagów: [DelusionGregBigBird] = 현혹 / Dazzle; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: If any of the following conditions are met, Coin Power +1 and deal +20% damage\n- If this unit's Speed is 1 or slower\n- If target has [DelusionGregBigBird]\n[WhenUse] If target has [DelusionGregBigBird], convert all Coins on this Skill to [SuperCoin]s and gain Clash Power +3
   PL: Po spełnieniu choć jednego z warunków: moc monety +1, obrażenia +20%\n- Własna szybkość wynosi 1 lub mniej\n- Cel ma efekt [DelusionGregBigBird]\n[WhenUse] Jeśli cel ma efekt [DelusionGregBigBird], wszystkie monety tej umiejętności zmieniają się w: [SuperCoin], a siła starcia +3
28. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1121403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 3 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 3
30. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1121403].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] 대상(본체)의 체력이 25% 이하거나 대상에게 [DelusionGregBigBird]이 있으면, 피해량 +60%
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1121403].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [DelusionGregBigBird]
   znaczenie tagów: [DelusionGregBigBird] = 현혹 / Dazzle
   EN: If the target(Core) has 25% or less HP, or if target has [DelusionGregBigBird], deal +60% damage
   PL: Jeśli HP celu (Korpus) wynosi 25% lub mniej albo cel ma efekt [DelusionGregBigBird]: obrażenia +60%
32. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — podsumowanie] 피해량 +60%
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=3].coinlist[#2].coindescs[#0].summary ; dataList[id=1121403].levelList[level=4].coinlist[#2].coindescs[#0].summary
   limit: do 120 znaków
   EN: Deal +60% damage
   PL: Obrażenia +60%
33. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상에게 [DelusionGregBigBird]이 있으면, 이 코인 최종 피해량의 60%만큼 우울 피해
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DelusionGregBigBird]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DelusionGregBigBird] = 현혹 / Dazzle
   EN: [OnSucceedAttack] If target has [DelusionGregBigBird], deal Gloom damage equal to 60% of this Coin's final damage
   PL: [OnSucceedAttack] Jeśli cel ma efekt [DelusionGregBigBird]: obrażenia od Przygnębienia równe 60% końcowych obrażeń tej monety
34. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — podsumowanie] [OnSucceedAttack] 이 코인 최종 피해량의 60%만큼 우울 피해
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=3].coinlist[#2].coindescs[#1].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal (60% of this Coin's final damage) Gloom damage
   PL: [OnSucceedAttack] Obrażenia od Przygnębienia równe 60% końcowych obrażeń tej monety
35. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 아래 조건 중 하나라도 만족 시, 코인 위력 +1, 피해량 +40%\n<style="highlight">- 대상의 속도가 자신보다 3 이상 높은 경우</style>\n- 자신의 속도가 1 이하인 경우\n- 대상에게 [DelusionGregBigBird]이 있는 경우\n<style="highlight">[WhenUse] 대상의 [Sinking]과 [Combustion]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 대상에게 [DelusionGregBigBird]이 있으면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경되고 합 위력 +3\n<style="highlight">[EndSkill] 대상이 사망했거나 대상의 [DelusionGregBigBird]이 3이면, 다음 턴에 [PlusCoinValueUp] 1 얻음 (턴당 1회)</style>
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=4].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DelusionGregBigBird], [WhenUse], [Sinking], [Combustion], [SuperCoin], [EndSkill], [PlusCoinValueUp]
   znaczenie tagów: [DelusionGregBigBird] = 현혹 / Dazzle; [WhenUse] = [사용시] / [On Use]; [Sinking] = 침잠 / Sinking; [Combustion] = 화상 / Burn; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [EndSkill] = [공격 종료시] / [Attack End]; [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost
   EN: If any of the following conditions are met, Coin Power +1 and deal +40% damage\n<style="highlight">- If target's Speed is faster than this unit's by 3 or more</style>\n- If this unit's Speed is 1 or slower\n- If target has [DelusionGregBigBird]\n<style="highlight">[WhenUse] If target has 6+ ([Sinking] + [Combustion]), Coin Power +1</style>\n[WhenUse] If target has [DelusionGregBigBird], convert all Coins on this Skill to [SuperCoin]s and gain Clash Power +3\n<style="highlight">[EndSkill] If target is defeated, or if it has 3 [DelusionGregBigBird], gain 1 [PlusCoinValueUp] next turn (once per turn)</style>
   PL: Po spełnieniu choć jednego z warunków: moc monety +1, obrażenia +40%\n<style="highlight">- Cel jest szybszy od tej jednostki o co najmniej 3</style>\n- Własna szybkość wynosi 1 lub mniej\n- Cel ma efekt [DelusionGregBigBird]\n<style="highlight">[WhenUse] Jeśli suma efektów [Sinking] i [Combustion] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Jeśli cel ma efekt [DelusionGregBigBird], wszystkie monety tej umiejętności zmieniają się w: [SuperCoin], a siła starcia +3\n<style="highlight">[EndSkill] Jeśli cel zginął lub [DelusionGregBigBird] celu wynosi 3, zyskuje na następną turę: [PlusCoinValueUp] 1 (1 raz na turę)</style>
36. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Combustion] 횟수 1 증가</style>
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Combustion] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Combustion] (licznik +1)</style>
37. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 <style="highlight">3</style> 증가
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +<style="highlight">3</style> [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +<style="highlight">3</style>)
38. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 대상에게 [DelusionGregBigBird]이 있으면, 이 코인 최종 피해량의 80%만큼 우울 피해
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DelusionGregBigBird]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DelusionGregBigBird] = 현혹 / Dazzle
   EN: [OnSucceedAttack] If target has [DelusionGregBigBird], deal Gloom damage equal to 80% of this Coin's final damage
   PL: [OnSucceedAttack] Jeśli cel ma efekt [DelusionGregBigBird]: obrażenia od Przygnębienia równe 80% końcowych obrażeń tej monety
39. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — podsumowanie] [OnSucceedAttack] 이 코인 최종 피해량의 80%만큼 우울 피해
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=4].coinlist[#2].coindescs[#1].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal (80% of this Coin's final damage) Gloom damage
   PL: [OnSucceedAttack] Obrażenia od Przygnębienia równe 80% końcowych obrażeń tej monety
40. [Obrona (ulepszenia 1,4) — nazwa] 깃털을 태워 만든 심지
   źródło: Skills_personality-12.json :: dataList[id=1121404].levelList[level=1].name ; dataList[id=1121404].levelList[level=4].name
   kontekst: grzech: Gloom · typ: obrona: blok · moc bazowa: 3 · monety: 1 (+10)
   limit: do 40 znaków
   EN: The Wick of Burned Feathers
   PL: Knot z palonych piór
41. [Obrona (ulepszenie 1) — opis] [CanDuelGuard]\n[StartBattle] [LanternGregBigBird]를 8이 되도록 얻고, 얻은 수치 1당 최대 체력의 1%만큼 체력 피해 입음 (이 효과로 체력이 1 미만이 되지 않음)\n[EndBattle] 자신을 제외한 속도가 가장 낮은 아군 (자신의 [Binding] / 3)명에게 다음 턴에 [Agility] 1 부여 (턴당 1회. 소수점 버림)
   źródło: Skills_personality-12.json :: dataList[id=1121404].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [LanternGregBigBird], [EndBattle], [Binding], [Agility]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [LanternGregBigBird] = 램프 / Lamp; [EndBattle] = [턴 종료 시] / [Turn End]; [Binding] = 속박 / Bind; [Agility] = 신속 / Haste
   EN: [CanDuelGuard]\n[StartBattle] Gain [LanternGregBigBird] up to 8 Stack; for every Stack gained, take HP damage equal to 1% of max HP (this effect does not reduce this unit's HP below 1)\n[EndBattle] Apply 1 [Agility] next turn to ([Binding] on self / 3) other allies with the slowest Speed (once per turn; rounded down)
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje: [LanternGregBigBird], aż będzie 8, i otrzymuje obrażenia HP równe 1% maks. HP za każdy zyskany punkt (ten efekt nie obniża HP poniżej 1)\n[EndBattle] Nakłada na następną turę: [Agility] 1 na najwolniejszych sojuszników poza sobą (liczba: [Binding] na sobie / 3) (1 raz na turę, z zaokrągleniem w dół)
42. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-12.json :: dataList[id=1121404].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1121404].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
43. [Obrona (ulepszenie 4) — opis] [CanDuelGuard]\n[StartBattle] [LanternGregBigBird]를 8이 되도록 얻고, 얻은 수치 1당 최대 체력의 1%만큼 체력 피해 입음 (이 효과로 체력이 1 미만이 되지 않음)\n[EndBattle] 자신을 제외한 속도가 가장 낮은 아군 (자신의 [Binding] / 2)명에게 다음 턴에 [Agility] 1 부여 (턴당 1회. 소수점 버림)
   źródło: Skills_personality-12.json :: dataList[id=1121404].levelList[level=4].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [LanternGregBigBird], [EndBattle], [Binding], [Agility]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [LanternGregBigBird] = 램프 / Lamp; [EndBattle] = [턴 종료 시] / [Turn End]; [Binding] = 속박 / Bind; [Agility] = 신속 / Haste
   EN: [CanDuelGuard]\n[StartBattle] Gain [LanternGregBigBird] up to 8 Stack; for every Stack gained, take HP damage equal to 1% of max HP (this effect does not reduce this unit's HP below 1)\n[EndBattle] Apply 1 [Agility] next turn to ([Binding] on self / 2) other allies with the slowest Speed (once per turn; rounded down)
   PL: [CanDuelGuard]\n[StartBattle] Zyskuje: [LanternGregBigBird], aż będzie 8, i otrzymuje obrażenia HP równe 1% maks. HP za każdy zyskany punkt (ten efekt nie obniża HP poniżej 1)\n[EndBattle] Nakłada na następną turę: [Agility] 1 na najwolniejszych sojuszników poza sobą (liczba: [Binding] na sobie / 2) (1 raz na turę, z zaokrągleniem w dół)
44. [Pasywka bojowa (od ulepszenia 1) — nazwa] 현혹의 램프
   źródło: Passives.json :: dataList[id=1121402].name
   limit: do 40 znaków
   EN: Dazzling Lamp
   PL: Lamp oczarowania
45. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시 [LanternGregBigBird] 1 얻음\n\n속도의 최솟값과 최댓값이 외부 효과의 영향으로 변동되지 않음\n\n스킬 지정 시 속도에 관계 없이 공격 스킬의 공격 대상을 자신으로 변경할 수 있음 (집중 전투 전용)\n\n[Agility]을 얻을 때, 대신 [ParryingResultUp] 1 얻음 (턴당 1회)\n- 이후 이번 턴에 [Agility]을 얻을 수 없음
   źródło: Passives.json :: dataList[id=1121402].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n, [LanternGregBigBird], [Agility], [ParryingResultUp]
   znaczenie tagów: [LanternGregBigBird] = 램프 / Lamp; [Agility] = 신속 / Haste; [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: Turn Start: Gain 1 [LanternGregBigBird]\n\nExternal effects cannot change this unit's Min. and Max. Speeds\n\nWhen chaining Skills, this unit can redirect the Attack Skills' targeting to itself regardless of Speed (Focused Encounters only)\n\nWhen gaining [Agility], gain 1 [ParryingResultUp] instead (once per turn)\n- Once the above effect activates, cannot gain [Agility] for the rest of the turn
   PL: Na początku tury zyskuje: [LanternGregBigBird] 1\n\nMinimalna i maksymalna szybkość nie zmieniają się pod wpływem efektów zewnętrznych\n\nPrzy wyznaczaniu umiejętności może niezależnie od szybkości przekierować na siebie atak wroga (tylko w skupionej walce)\n\nZamiast zyskać efekt [Agility] zyskuje: [ParryingResultUp] 1 (1 raz na turę)\n- Potem w tej turze nie może zyskać efektu [Agility]
46. [Pasywka bojowa (od ulepszenia 1) — nazwa] E.G.O 장비 숙련 매뉴얼
   źródło: Passives.json :: dataList[id=1121403].name
   limit: do 50 znaków
   EN: E.G.O Gear Proficiency Manual
   PL: Instrukcja biegłości w sprzęcie E.G.O
47. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시 E.G.O 장비를 착용한 아군 1명당, [DefenseUp] 1 얻음 (최대 3)\n\n아군 사망 시 다음 턴에 [PenetrateDamageUp] 2 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1121403].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [DefenseUp], [PenetrateDamageUp]
   znaczenie tagów: [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: Turn Start: Gain 1 [DefenseUp] for every ally wearing E.G.O Gears (max 3)\n\nWhen an ally dies, gain 2 [PenetrateDamageUp] next turn (once per turn)
   PL: Na początku tury za każdego sojusznika noszącego sprzęt E.G.O zyskuje: [DefenseUp] 1 (maks. 3)\n\nGdy zginie sojusznik, zyskuje na następną turę: [PenetrateDamageUp] 2 (1 raz na turę)
48. [Pasywka bojowa (od ulepszenia 2, rezonans 2× Gloom) — nazwa] 등불과 같은 눈
   źródło: Passives.json :: dataList[id=1121401].name
   limit: do 40 znaków
   EN: Eyes Bright Like Lamps
   PL: Oczy jasne jak lampy
49. [Pasywka bojowa (od ulepszenia 2, rezonans 2× Gloom) — opis] 전투 시작 시 [LanternGregBigBird] 1 얻음\n\n전투 시작 시 [DelusionGregBigBird]이 부여된 적이 있으면, 정신력 3 회복\n\n턴 종료 시 아래 조건에 포함되지 않은 아군 중 편성 순서가 가장 빠른 아군에게 다음 턴에 [ObedienceGregBigBird] 부여\n- 자기 자신\n- [ObedienceGregBigBird]을 보유한 아군\n- 패닉/침식 등의 정신력 회복이 불가능한 아군
   źródło: Passives.json :: dataList[id=1121401].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n, [LanternGregBigBird], [DelusionGregBigBird], [ObedienceGregBigBird]
   znaczenie tagów: [LanternGregBigBird] = 램프 / Lamp; [DelusionGregBigBird] = 현혹 / Dazzle; [ObedienceGregBigBird] = 숲의 파수꾼 / Guardians of the Forest
   EN: Combat Start: Gain 1 [LanternGregBigBird]\n\nCombat Start: If an enemy has [DelusionGregBigBird], heal 3 SP\n\nTurn End: Apply [ObedienceGregBigBird] next turn to the ally with the earliest Deployment order among those that do not fit the following conditions:\n- Is this unit\n- Is an ally that has [ObedienceGregBigBird]\n- Is an ally that cannot heal SP due to conditions such as Panic or Corrosion
   PL: Na początku walki zyskuje: [LanternGregBigBird] 1\n\nJeśli na początku walki któryś wróg ma efekt [DelusionGregBigBird], odzyskuje 3 pkt Poczytalności\n\nNa koniec tury nakłada na następną turę: [ObedienceGregBigBird] na sojusznika o najwcześniejszej pozycji w składzie, który nie spełnia poniższych warunków\n- Ta jednostka\n- Sojusznik mający efekt [ObedienceGregBigBird]\n- Sojusznik niezdolny odzyskać Poczytalności (Panika, Korozja itp.)
50. [Pasywka bojowa (od ulepszenia 4, rezonans 2× Gloom) — nazwa] 등불과 같은 눈
   źródło: Passives.json :: dataList[id=1121411].name
   (powtórzenie elementu 48 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [Pasywka bojowa (od ulepszenia 4, rezonans 2× Gloom) — opis] 전투 시작 시 <style="highlight">우울 공명 2당,</style> [LanternGregBigBird] 1 얻음 <style="highlight">(최대 3)</style>\n\n전투 시작 시 [DelusionGregBigBird]이 부여된 적이 있으면, 정신력 <style="highlight">5</style> 회복\n\n턴 종료 시 아래 조건에 포함되지 않은 아군 중 편성 순서가 가장 빠른 아군에게 다음 턴에 [ObedienceGregBigBird] 부여\n- 자기 자신\n- [ObedienceGregBigBird]을 보유한 아군\n- 패닉/침식 등의 정신력 회복이 불가능한 아군
   źródło: Passives.json :: dataList[id=1121411].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [LanternGregBigBird], [DelusionGregBigBird], [ObedienceGregBigBird]
   znaczenie tagów: [LanternGregBigBird] = 램프 / Lamp; [DelusionGregBigBird] = 현혹 / Dazzle; [ObedienceGregBigBird] = 숲의 파수꾼 / Guardians of the Forest
   EN: Combat Start: Gain 1 [LanternGregBigBird] <style="highlight">for every 2 Gloom Reson. (max 3)</style>\n\nCombat Start: If an enemy has [DelusionGregBigBird], heal <style="highlight">5</style> SP\n\nTurn End: Apply [ObedienceGregBigBird] next turn to the ally with the earliest Deployment order among those that do not fit the following conditions:\n- Is this unit\n- Is an ally that has [ObedienceGregBigBird]\n- Is an ally that cannot heal SP due to conditions such as Panic or Corrosion
   PL: Na początku walki <style="highlight">co 2 rezonansu Przygnębienia</style> zyskuje: [LanternGregBigBird] 1 <style="highlight">(maks. 3)</style>\n\nJeśli na początku walki któryś wróg ma efekt [DelusionGregBigBird], odzyskuje <style="highlight">5</style> pkt Poczytalności\n\nNa koniec tury nakłada na następną turę: [ObedienceGregBigBird] na sojusznika o najwcześniejszej pozycji w składzie, który nie spełnia poniższych warunków\n- Ta jednostka\n- Sojusznik mający efekt [ObedienceGregBigBird]\n- Sojusznik niezdolny odzyskać Poczytalności (Panika, Korozja itp.)
52. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Wrath) — nazwa] 아직 구해야 할 생명이 더 남아있었나
   źródło: Passives.json :: dataList[id=1121421].name
   limit: do 50 znaków
   EN: Were There More Lives to be Saved?
   PL: Czy zostały jeszcze życia do ocalenia?
53. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Wrath) — opis] 턴 종료 시 부정적인 효과를 보유한 아군 중 편성 순서가 가장 빠른 아군에게 아래 효과 적용\n- 다음 턴에 가장 왼쪽 슬롯이 [Aggro] 4 얻음\n- 다음 턴에 [HitDamageUp] 1 얻음
   źródło: Passives.json :: dataList[id=1121421].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Aggro], [HitDamageUp]
   znaczenie tagów: [Aggro] = 도발치 / Aggro; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Turn End: Apply the following to the ally with the earliest Deployment order among those that have negative effects\n- Gain +4 [Aggro] to the leftmost Slot next turn\n- Gain 1 [HitDamageUp] next turn
   PL: Na koniec tury sojusznik o najwcześniejszej pozycji w składzie spośród tych z negatywnym efektem zyskuje poniższe efekty\n- W następnej turze skrajnie lewy slot zyskuje: [Aggro] 4\n- W następnej turze zyskuje: [HitDamageUp] 1
54. [Kwestia głosowa [get_11214_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=get_11214_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
55. [Kwestia głosowa [get_11214_1] (Identity Acquisition)] 세간의 인식과 달리, 다음 기회라는 건 보통 찾아오지 않더군.\n그래서 이번엔 뭐라도 해볼 생각이야. 뒤늦은 후회는, 추한 감정만 남길 뿐이더라고.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=get_11214_1].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Despite the popular sentiment, "next time, some other time" rarely do come around.\nSo this time, I'm going to do something about it. Overdue regrets leave behind only that... hideous emotion, after all.
   PL: Wbrew powszechnemu przekonaniu ‘następny raz’ zwykle nie nadchodzi.\nDlatego tym razem zamierzam coś zrobić. Spóźniony żal zostawia po sobie tylko paskudne uczucie.
56. [Kwestia głosowa [lobby_morning_11214_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=lobby_morning_11214_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
57. [Kwestia głosowa [lobby_morning_11214_1] (Morning Greeting)] 오전 시간의 연구소 순찰은 내가 맡지.\n그 침입자들이 모두 빠져나간 게 맞는지, 혹시라도 어딘가에 숨어있지 않은지. 직접 확인해야겠어.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=lobby_morning_11214_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I'll be taking charge of the Research Facility's morning patrol today.\nI have to confirm with my own eyes that every intruder has left the premises... and ensure that none of them are still lurking somewhere in here.
   PL: Poranny obchód laboratorium biorę na siebie.\nMuszę osobiście sprawdzić, czy wszyscy intruzi na pewno się wynieśli i czy któryś gdzieś się nie ukrywa.
58. [Kwestia głosowa [lobby_noon_11214_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=lobby_noon_11214_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
59. [Kwestia głosowa [lobby_noon_11214_1] (Afternoon Greeting)] 과한 탄수화물은 식후 졸음을 유발한다고, 매번 말하지 않았나. 내 연구팀한텐 저쪽 책상에 커피 세 잔만 가져다주면…\n…허. 아니 됐어. 알아서 먹을 테니, 못 들은 걸로 부탁하지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=lobby_noon_11214_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haven't I always warned you that overindulgence in carbohydrates is what causes postprandial somnolence? Please bring three cups of coffee for my team as well, if you don't mi—\n... Huh. No, don't worry about it. Forget what I said, I'll get my own coffee.
   PL: Ile razy mam powtarzać, że nadmiar węglowodanów wywołuje senność poposiłkową? Dla mojego zespołu wystarczą trzy kawy na tamto biurko…\n…Ha. Nie, nieważne. Sami sobie weźmiemy, więc proszę puścić to mimo uszu.
60. [Kwestia głosowa [lobby_night_11214_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=lobby_night_11214_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
61. [Kwestia głosowa [lobby_night_11214_1] (Evening Greeting)] 그래, 작전 계획서 대신 사직서가 반려되었나.\n저녁까지 기다리게 만든 것치곤, 특별할 것 없는 답변이군. 예상과 조금도 다르지 않아.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=lobby_night_11214_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I see. So they chose to deny my letter of resignation in return for accepting the mission plan.\nThey made me wait until evening for so plain an answer? How predictable.
   PL: No tak, zamiast planu operacji odrzucili wypowiedzenie.\nJak na to, że kazali mi czekać do wieczora, nic szczególnego. Ani trochę nie odbiega od przewidywań.
62. [Kwestia głosowa [smalltalk_11214_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=smalltalk_11214_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
63. [Kwestia głosowa [smalltalk_11214_1] (Chatter #1)] 시설 복구는 완료되었지만, 당장 연구를 재개할 수는 없을 거야. 안정화에도 시간이 걸릴 테고, 빈 자리도 다시 채워야 할 테지.\n…이번 작전만 끝나면 시설을 새로 설계해야겠어. …거미줄이라, 그래. 배운 건, 써먹어야지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=smalltalk_11214_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: While the facility has been fully restored, research activities can't be immediately resumed. We need time to get things back on track, fill the new vacancies...\n... I'll have much to do once we complete this operation—I'll redesign the facility from the ground up. ... Spiderweb, huh? Right, I'd best put to use what I learned.
   PL: Instalacje odbudowano, ale badań nie da się od razu wznowić. Stabilizacja potrwa, a wolne etaty trzeba obsadzić na nowo.\n…Po tej operacji zaprojektuję obiekt od nowa. …Pajęczyna, tak. Czego się człowiek nauczył, to trzeba wykorzystać.
64. [Kwestia głosowa [smalltalk_11214_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=smalltalk_11214_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
65. [Kwestia głosowa [smalltalk_11214_2] (Chatter #2)] 어제부터였나. 다른 부서에서 내가 본사에서 탈출한 고등급 직원이라는 기막힌 소문이 돌더군.\n이 본사 장비의 출처에 대해 설명할 수 없는 것과는 별개로, 그게 말이 된다고 생각하는 건가? 후우… 그런 생산성 없는 헛소리는 자제하라고 누가 말 좀 해주면 좋겠군.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=smalltalk_11214_2].dlg
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I heard a ridiculous rumor, originating from some other department, that I am actually a high-Level Agent who somehow managed to escape the Headquarters when it fell. It must've started making the rounds sometime around yesterday, I believe.\nI understand that many are curious as to where I might've got my hands on this Headquarters gear, but do any of you really think that conjecture makes any sense? *puff* ... Please, shoot down those unproductive rumors whenever you hear them.
   PL: Od wczoraj, zdaje się, w innym dziale krąży kapitalna plotka, że jestem pracownikiem wysokiej rangi, który uciekł z siedziby głównej.\nAbstrahując od tego, że nie umiem wyjaśnić, skąd mam ten sprzęt z siedziby głównej, czy ktoś naprawdę uważa, że to ma sens? Fuu… Niech im ktoś powie, żeby darowali sobie te bezproduktywne bzdury.
66. [Kwestia głosowa [smalltalk_11214_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=smalltalk_11214_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
67. [Kwestia głosowa [smalltalk_11214_3] (Chatter #3)] 일평생 연구에 매진하며, 그 결과물에 자부심을 가진 건 사실이지만… 단언컨대 그것이 눈부시다 생각해본 적은 없어.\n…그래서 그런지 궁금하더군. 이 E.G.O 장비에 묻어있다는 눈부신 자부심이 무엇일지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=smalltalk_11214_3].dlg
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I am indeed proud of every scholastic success I have achieved in my life dedicated to research, but not once did I think them to be radiant.\n... Perhaps that is what made me curious to know what the so-called "radiant pride" of this E.G.O Gear is.
   PL: Przez całe życie oddawałem się badaniom i to prawda, że jestem dumny z ich wyników… ale ręczę, że nigdy nie uważałem ich za olśniewające.\n…Może dlatego jestem ciekaw, czym jest ta olśniewająca duma, która podobno przylgnęła do tego sprzętu E.G.O.
68. [Kwestia głosowa [smalltalk_11214_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=smalltalk_11214_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
69. [Kwestia głosowa [smalltalk_11214_4] (Post-Uptie Chat 1)] 윗선에서 수상쩍은 일을 벌이고 있다는 걸 내가 모를 거 같나? 그냥… 그걸 굳이굳이 말한다고 변하는 게 없으니까 입 닥치고 있는 것뿐이야.\n그러니까 잊지 말라고. 누군가 너희들의 그 수상쩍은 행동을 모두 지켜보고 있다는 걸.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=smalltalk_11214_4].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Do you truly believe me to be in the dark about the higher-ups' machinations? I'm just keeping my mouth shut because... Because what good would I do by pointing that out?\nBut I hope they won't forget that <i>somebody</i> is always watching, scrutinizing as they scheme.
   PL: Myślicie, że nie wiem, że góra kombinuje coś podejrzanego? Po prostu… gadanie o tym niczego nie zmieni, więc trzymam gębę na kłódkę.\nAle nie zapominajcie. Ktoś obserwuje każdy wasz podejrzany ruch.
70. [Kwestia głosowa [smalltalk_11214_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=smalltalk_11214_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
71. [Kwestia głosowa [smalltalk_11214_5] (Post-Uptie Chat 2)] 알아. 내가 약지 아비라는 자를 죽인다 해서 아무것도 달라지지 않는다는 것쯤은.\n그러니 이건 자기만족일 거야. 그게 아니라면 내 마음이 편해지기 위해, 죽은 자들을 핑계 삼고 있을 뿐인… 추악한 도피일 테지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=smalltalk_11214_5].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I know that killing the so-called "Ring Nursefather" won't change a thing.\nThat's why my participation amounts to nothing but a blind chase for self-satisfaction, a hideous act of cowardice with avenging the dead as a convenient excuse to soothe my conscience.
   PL: Wiem. Wiem, że jeśli zabiję tak zwanego Ojca Serdecznego Palca, nic się nie zmieni.\nWięc to pewnie tylko samozadowolenie. A jeśli nie, to zwyczajnie… paskudna ucieczka, w której zasłaniam się zmarłymi, żeby ulżyć własnemu sumieniu.
72. [Kwestia głosowa [neglect_11214_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=neglect_11214_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
73. [Kwestia głosowa [neglect_11214_1] (Idle)] 환상체가 걸어오는 말에 현혹되지 않으려면, 계속 이렇게 생각을 입밖으로 내는 게 좋아.\n생각과 달리 익숙치 않은 말엔 기시감이 따르거든.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=neglect_11214_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: One mustn't stop vocalizing their thoughts like this, lest they are dazzled by the Abnormality's whispers. The strangeness of unusual thoughts becomes more obvious when spoken aloud, and it will help you realize that déjà vu is only an illusion of the mind.
   PL: Żeby nie dać się omamić słowom Anomalii, najlepiej wypowiadać myśli na głos, o tak.\nW przeciwieństwie do myśli, obce słowa powiedziane na głos niosą ze sobą déjà vu.
74. [Kwestia głosowa [gacksung_11214_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=gacksung_11214_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
75. [Kwestia głosowa [gacksung_11214_1] (Uptying)] 먼 곳까지도 아주 선명하게 보여. 이때껏 볼 수 없었던 것도, 어두워 보이지 않았던 것도 전부.\n…테스트는 이대로 종료하자고. 이 E.G.O와 기프트를 동시에 사용할 만큼의 적성은 내게 있는 것 같으니까.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=gacksung_11214_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I can see everything with utter clarity, no matter the distance—things I couldn't see before, things that were shrouded in shadows.\n... That's enough testing. It's obvious that I have enough aptitude to wield both this E.G.O and the Gift at the same time.
   PL: Widzę wszystko wyraźnie, nawet w oddali. Także to, czego dotąd nie mogłem dostrzec, i to, czego nie widziałem przez ciemność.\n…Na tym zakończmy test. Wygląda na to, że mam dość predyspozycji, by używać jednocześnie tego E.G.O i E.G.O Gift.
76. [Kwestia głosowa [formation_11214_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=formation_11214_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
77. [Kwestia głosowa [formation_11214_1] (Deployment)] 곧 작전 시작이군. 그러니 다들… 내 시야에서 벗어나지 마.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=formation_11214_1].dlg
   limit: do 120 znaków
   EN: The mission'll be starting soon. Everyone— ... Don't let me lose sight of you.
   PL: Zaraz zaczyna się operacja. Więc wszyscy… nie znikajcie mi z oczu.
78. [Kwestia głosowa [battleentry_11214_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battleentry_11214_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
79. [Kwestia głosowa [battleentry_11214_1] (Stage Entry)] 당신이… 이 숲의 괴수로군.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battleentry_11214_1].dlg
   limit: do 120 znaków
   EN: It's you... You are the beast of this forest.
   PL: To ty… jesteś potworem z tego lasu.
80. [Kwestia głosowa [battle_select_11214_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_select_11214_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
81. [Kwestia głosowa [battle_select_11214_1] (Viewed in Battle)] 안타깝게도, 내 숲에 있는 이들은 이미 모두 죽었어. 할 수 있는 건, 괴수를 죽이는 것 뿐이지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_select_11214_1].dlg
   limit: do 120 znaków
   EN: Sadly, only the dead live in my forest. Now, the only thing I can do... is kill the beast.
   PL: Niestety wszyscy w moim lesie już nie żyją. Mogę tylko zabić potwora.
82. [Kwestia głosowa [battle_endcommand_11214_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_endcommand_11214_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
83. [Kwestia głosowa [battle_endcommand_11214_1] (Commencing Attack)] E.G.O 감응도 증폭…
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_endcommand_11214_1].dlg
   limit: do 120 znaków
   EN: Boosting E.G.O Attunement...
   PL: Wzmocnienie dostrojenia E.G.O…
84. [Kwestia głosowa [battle_enemy_break_11214_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_enemy_break_11214_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
85. [Kwestia głosowa [battle_enemy_break_11214_1] (Enemy Stagger)] 가만히 있어.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_enemy_break_11214_1].dlg
   limit: do 120 znaków
   EN: Sit still.
   PL: Nie ruszaj się.
86. [Kwestia głosowa [battle_break_11214_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_break_11214_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
87. [Kwestia głosowa [battle_break_11214_1] (Staggered)] 이런…
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_break_11214_1].dlg
   limit: do 120 znaków
   EN: Oh...
   PL: Niedobrze…
88. [Kwestia głosowa [battle_kill_11214_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_kill_11214_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
89. [Kwestia głosowa [battle_kill_11214_1] (Enemy Killed)] 지금 구해줄 테니.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_kill_11214_1].dlg
   limit: do 120 znaków
   EN: I'm here to save you.
   PL: Zaraz cię uratuję.
90. [Kwestia głosowa [battle_dead_11214_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_dead_11214_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
91. [Kwestia głosowa [battle_dead_11214_1] (Death)] 여기까지… 인가 보군…
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_dead_11214_1].dlg
   limit: do 120 znaków
   EN: So... this is how it ends, huh...
   PL: Więc to… koniec…
92. [Kwestia głosowa [choice_success_p_11214_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=choice_success_p_11214_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
93. [Kwestia głosowa [choice_success_p_11214_2] (Check Passed)] …이걸로 작전 성공률을 높일 수 있다면, 못할 것도 없지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=choice_success_p_11214_2].dlg
   limit: do 120 znaków
   EN: If this should help raise the chance of our success, then why not.
   PL: …Jeśli to podniesie szanse powodzenia operacji, czemu nie.
94. [Kwestia głosowa [choice_fail_n_11214_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=choice_fail_n_11214_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
95. [Kwestia głosowa [choice_fail_n_11214_1] (Check Failed)] 위로까지 필요하진 않아. 이 정도 실패는 연구원에겐 유머에 불과하거든.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=choice_fail_n_11214_1].dlg
   limit: do 140 znaków
   EN: No need to comfort me over this. We researchers consider such failure nothing more than a harmless goof.
   PL: Pocieszanie zbędne. Dla badacza taka porażka to tylko żart.
96. [Kwestia głosowa [battle_clear_11214_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_clear_11214_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
97. [Kwestia głosowa [battle_clear_11214_1] (Victory Cry)] 지금 내게 가장 비참한 게 뭔지 알아? 회사로 돌아가 작성할 보고서에, 임무 성공이라는 단어를 내 손으로 써야 한다는 거야. 후… 지워야 할 이름이 늘었어. 연구 계획서는, 그냥 폐기해야겠군.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_clear_11214_1].dlg
   limit: do 310 znaków
   EN: You know what's really devastating? That it's going to be my own hands that scribble "Mission Accomplished" on the post-mortem report. *sigh* There are more names to be erased. Actually, I think I'll discard that research proposal entirely.
   PL: Wiesz, co jest dla mnie teraz najżałośniejsze? Że w raporcie, który napiszę po powrocie do firmy, będę musiał własną ręką wpisać słowa ‘misja zakończona sukcesem’. Fuu… Przybyło nazwisk do wykreślenia. Plan badań chyba po prostu wyrzucę.
98. [Kwestia głosowa [battle_clear_ex_11214_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_clear_ex_11214_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
99. [Kwestia głosowa [battle_clear_ex_11214_1] (Extra Conditions Fulfilled)] 눈에 보이는 게 전부가 아니라든가, 중요한 것은 눈에 보이지 않는다든가. 뭐, 그런 교훈을 의도한 건 아니야.\n그냥 누구에게도 보이지 않을 나만의 한방을 날려주고 싶었을 뿐이지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_clear_ex_11214_1].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I wasn't actually trying to teach you life lessons like "there's always more to reality than what meets the eye" or "the really important things are invisible to the eye."\nI just wanted to try slamming this invisible weapon over your head.
   PL: Że nie wszystko jest takie, jakim się wydaje, albo że najważniejsze jest niewidoczne dla oczu. Nie, nie chodziło mi o taki morał.\nChciałem ci po prostu przyłożyć własnym ciosem, którego nikt nie zobaczy.
100. [Kwestia głosowa [battle_defeat_11214_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_defeat_11214_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
101. [Kwestia głosowa [battle_defeat_11214_1] (Defeat Wail)] 하… 그런가. 이 숲에 괴수 같은 건… 없었던 거군…
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCELamp_11214.json :: dataList[id=battle_defeat_11214_1].dlg
   limit: do 120 znaków
   EN: Hah... I see. There never was any beast... in this forest...
   PL: Ha… rozumiem. W tym lesie nie było… żadnego potwora…

## [000] LCE E.G.O:: AEDD — Gregor
- ID Tożsamości: `11215` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 86 · szybkość: 4–6 / 5–6 / 5–7 / 5–7
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Charge, Rupture

102. [Karta Tożsamości — tytuł] LCE E.G.O::\nAEDD
   źródło: Personalities.json :: dataList[id=11215].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: LCE E.G.O::\nAEDD
   PL: LCE E.G.O::\nAEDD
103. [Karta Tożsamości — nazwa] 그레고르
   źródło: Personalities.json :: dataList[id=11215].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
104. [Karta Tożsamości — nazwa z tytułem] 그레고르
   źródło: Personalities.json :: dataList[id=11215].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Karta Tożsamości — opis] 그레고르의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=11215].desc
   limit: do 120 znaków
   EN: Gregor's 15th Identity
   PL: Piętnasta Tożsamość Gregora
106. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 전기 방류
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=1].name ; dataList[id=1121501].levelList[level=2].name ; dataList[id=1121501].levelList[level=4].name
   kontekst: grzech: Glut. · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Electric Release
   PL: Uwolnienie prądu
107. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge]이 3 이상이면, 코인 위력 +1
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] At 3+ [Charge], Coin Power +1
   PL: [WhenUse] Jeśli [Charge] na sobie wynosi co najmniej 3: moc monety +1
108. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1 증가
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +1 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +1)
109. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
110. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +2 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +2)
111. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 109 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [WhenUse] 자신의 [Charge]이 3 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 자신의 [Charge] 횟수가 5 이상이면, 합 위력 +1</style>
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] At 3+ [Charge], Coin Power +1\n<style="highlight">[WhenUse] At 5+ [Charge] Count, Clash Power +1</style>
   PL: [WhenUse] Jeśli [Charge] na sobie to min. 3: moc monety +1\n<style="highlight">[WhenUse] Jeśli [Charge] na sobie ma licznik min. 5: siła starcia +1</style>
113. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +<style="highlight">2</style> [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +<style="highlight">2</style>)
114. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1121501].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 1<style="highlight"></style>
115. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1121501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +2 [Charge] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +2)<style="highlight"></style>
116. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1121501].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Umiejętność 1 (×3) (ulepszenie 4) — opis] <style="highlight">[WhenUse] 자신의 [Charge]당 피해량 +6% (최대 30%)</style>\n[WhenUse] 자신의 [Charge]이 3<style="highlight">/5</style> 이상이면, 코인 위력 +1<style="highlight">/+2</style>\n[WhenUse] 자신의 [Charge] 횟수 <style="highlight">5당, 합 위력 +1 (최대 2)</style>\n<style="highlight">[WhenUse] 자신의 [Charge] 횟수가 10 미만이면, 자신의 [Charge] 횟수 2 증가</style>
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=4].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: <style="highlight">[WhenUse] Deal +6% damage for every [Charge] on self (max 30%)</style>\n[WhenUse] At 3+<style="highlight">/5+</style> [Charge], Coin Power +1<style="highlight">/+2</style>\n<style="highlight">[WhenUse] Clash Power +1 for every 5 [Charge] Count on self (max 2)</style>\n<style="highlight">[WhenUse] At less than 10 [Charge] Count, gain +2 [Charge] Count</style>
   PL: <style="highlight">[WhenUse] Obrażenia +6% za każdy pkt efektu [Charge] na sobie (maks. 30%)</style>\n[WhenUse] Jeśli [Charge] na sobie to min. 3<style="highlight">/5</style>: moc monety +1<style="highlight">/+2</style>\n[WhenUse] Co <style="highlight">5 licznika efektu [Charge] na sobie: siła starcia +1 (maks. 2)</style>\n<style="highlight">[WhenUse] Jeśli [Charge] na sobie ma licznik poniżej 10: [Charge] (licznik +2)</style>
118. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 직류 인버팅
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=1].name ; dataList[id=1121502].levelList[level=2].name ; dataList[id=1121502].levelList[level=4].name
   kontekst: grzech: Gloom · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: DC Inversion
   PL: Odwrócenie prądu stałego
120. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 자신의 [Charge]이 3 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [Charge] 횟수가 10 이상이면, [Charge] 횟수를 5 소모하여 기본 위력 +1
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] At 3+ [Charge], Coin Power +1\n[WhenUse] At 10+ [Charge] Count, consume 5 [Charge] Count to gain Base Power +1
   PL: [WhenUse] Jeśli [Charge] na sobie to min. 3: moc monety +1\n[WhenUse] Jeśli [Charge] na sobie ma licznik min. 10, zużywa: [Charge] (licznik 5), by zyskać moc bazową +1
121. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 3 증가
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +3 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +3)
122. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)
123. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Charge]만큼 자신의 [Charge] 횟수 증가 (최대 3)
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +([Charge]) [Charge] Count (max 3)
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +[Charge], maks. 3)
124. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
125. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [PhotoElectricity] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PhotoElectricity]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhotoElectricity] = 광전 / Photoelectricity
   EN: [OnSucceedAttack] Inflict 1 [PhotoElectricity]
   PL: [OnSucceedAttack] Nakłada: [PhotoElectricity] 1
126. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [WhenUse] 자신의 [Charge]이 3 이상이면, 코인 위력 +1\n<style="highlight">- [Charge]이 3 이상이면 마지막 코인이 [SuperCoin]으로 변경됨</style>\n[WhenUse] 자신의 [Charge] 횟수가 10 이상이면, [Charge] 횟수를 5 소모하여 기본 위력 +1
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Charge], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] At 3+ [Charge], Coin Power +1\n<style="highlight">- At 3+ [Charge], convert the final Coin into [SuperCoin]</style>\n[WhenUse] At 10+ [Charge] Count, consume 5 [Charge] Count to gain Base Power +1
   PL: [WhenUse] Jeśli [Charge] na sobie to min. 3: moc monety +1\n<style="highlight">- Jeśli [Charge] to min. 3, ostatnia moneta zmienia się w: [SuperCoin]</style>\n[WhenUse] Jeśli [Charge] na sobie ma licznik min. 10, zużywa: [Charge] (licznik 5), by zyskać moc bazową +1
127. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +<style="highlight">4</style> [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +<style="highlight">4</style>)
128. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=2].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)<style="highlight"></style>
129. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] <style="highlight">([Charge]+1)</style>만큼 자신의 [Charge] 횟수 증가 (최대 <style="highlight">4</style>)
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +<style="highlight">([Charge] + 1)</style> [Charge] Count (max <style="highlight">4</style>)
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +<style="highlight">([Charge]+1)</style>, maks. <style="highlight">4</style>)
130. [Umiejętność 2 (×2) (ulepszenia 2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1121502].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 2<style="highlight"></style>
131. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [PhotoElectricity] <style="highlight">2</style> 부여
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=2].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [PhotoElectricity]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhotoElectricity] = 광전 / Photoelectricity
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [PhotoElectricity]
   PL: [OnSucceedAttack] Nakłada: [PhotoElectricity] <style="highlight">2</style>
132. [Umiejętność 2 (×2) (ulepszenie 4) — opis] <style="highlight">[WhenUse] 자신의 [Charge]당 피해량 +3% (최대 15%)</style>\n[WhenUse] 자신의 [Charge]이 3<style="highlight">/5</style> 이상이면, 코인 위력 +1<style="highlight">/+2</style>\n- [Charge]이 3 이상이면 마지막 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Charge] 횟수가 10 이상이면, [Charge] 횟수를 5 소모하여 기본 위력 +1
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=4].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Charge], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: <style="highlight">[WhenUse] Deal +3% damage for every [Charge] on self (max 15%)</style>\n[WhenUse] At 3+<style="highlight">/5+</style> [Charge], Coin Power +1<style="highlight">/+2</style>\n- At 3+ [Charge], convert the final Coin into [SuperCoin]\n[WhenUse] At 10+ [Charge] Count, consume 5 [Charge] Count to gain Base Power +1
   PL: <style="highlight">[WhenUse] Obrażenia +3% za każdy pkt efektu [Charge] na sobie (maks. 15%)</style>\n[WhenUse] Jeśli [Charge] na sobie to min. 3<style="highlight">/5</style>: moc monety +1<style="highlight">/+2</style>\n- Jeśli [Charge] to min. 3, ostatnia moneta zmienia się w: [SuperCoin]\n[WhenUse] Jeśli [Charge] na sobie ma licznik min. 10, zużywa: [Charge] (licznik 5), by zyskać moc bazową +1
133. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 <style="highlight">5</style> 증가
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +<style="highlight">5</style> [Charge] Count
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +<style="highlight">5</style>)
134. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">+2</style> [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +<style="highlight">2</style>)
135. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] <style="highlight">([Charge]+2)</style>만큼 자신의 [Charge] 횟수 증가 (최대 <style="highlight">5</style>)
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +<style="highlight">([Charge] + 2)</style> [Charge] Count (max <style="highlight">5</style>)
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +<style="highlight">([Charge]+2)</style>, maks. <style="highlight">5</style>)
136. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [PhotoElectricity] 2 부여\n<style="highlight">- [Charge]이 3 이상이면, 대신 [PhotoElectricity] 3 부여</style>
   źródło: Skills_personality-12.json :: dataList[id=1121502].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [PhotoElectricity], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhotoElectricity] = 광전 / Photoelectricity; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Inflict 2 [PhotoElectricity]\n<style="highlight">- At 3+ [Charge], inflict 3 [PhotoElectricity] instead</style>
   PL: [OnSucceedAttack] Nakłada: [PhotoElectricity] 2\n<style="highlight">- Jeśli [Charge] to min. 3, zamiast tego nakłada: [PhotoElectricity] 3</style>
137. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 고압 전류 방전
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=3].name ; dataList[id=1121503].levelList[level=4].name
   kontekst: grzech: Envy · typ: Slash · moc bazowa: 5 · monety: 3 (+4)
   limit: do 50 znaków
   EN: High-voltage Current Discharge
   PL: Rozładowanie prądu wysokiego napięcia
138. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [StartBattle] [HighVoltageExoshell]를 [Charge]만큼 얻음 (최대 3, 턴당 1회)\n[BeforeUse] 자신의 [Charge]이 3 이상이면, ‘출력 최대 - 초고압 전류 방전’으로 발동됨 (턴당 1회)\n[WhenUse] 자신의 [Charge]이 3 이상이면, 코인 위력 +1\n- [Charge]이 3 이상이면 마지막 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Charge] 횟수가 10 이상이면, [Charge] 횟수를 10 소모하여 코인 위력 +2
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=3].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [HighVoltageExoshell], [Charge], [BeforeUse], [WhenUse], [SuperCoin]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [HighVoltageExoshell] = 고전압 외피 / High-voltage Exoskeleton; [Charge] = 충전 / Charge; [BeforeUse] = [사용전] / [Before Use]; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [StartBattle] Gain [HighVoltageExoshell] equal to [Charge] (max 3, once per turn)\n[BeforeUse] At 3+ [Charge], activate as 'Maximum Output - Ultra High-voltage Current Discharge' (once per turn)\n[WhenUse] At 3+ [Charge], Coin Power +1\n- At 3+ [Charge], convert the final Coin into [SuperCoin]\n[WhenUse] At 10+ [Charge] Count, consume 10 [Charge] Count to gain Coin Power +2
   PL: [StartBattle] Zyskuje: [HighVoltageExoshell] o wartości równej [Charge] (maks. 3, 1 raz na turę)\n[BeforeUse] Jeśli [Charge] na sobie to min. 3, aktywuje się jako ‘Maksymalna moc - rozładowanie prądu ultrawysokiego napięcia’ (1 raz na turę)\n[WhenUse] Jeśli [Charge] na sobie to min. 3: moc monety +1\n- Jeśli [Charge] to min. 3, ostatnia moneta zmienia się w: [SuperCoin]\n[WhenUse] Jeśli [Charge] na sobie ma licznik min. 10, zużywa: [Charge] (licznik 10), by zyskać moc monety +2
139. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1 증가
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여, [Burst] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst] and +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 2, [Burst] (licznik +2)
141. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [PhotoElectricity] 2 부여\n- [Charge]이 3 이상이면, 대신 [PhotoElectricity] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [PhotoElectricity], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhotoElectricity] = 광전 / Photoelectricity; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Inflict 2 [PhotoElectricity]\n- At 3+ [Charge], inflict 3 [PhotoElectricity] instead
   PL: [OnSucceedAttack] Nakłada: [PhotoElectricity] 2\n- Jeśli [Charge] wynosi co najmniej 3, zamiast tego nakłada: [PhotoElectricity] 3
142. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [Charge]만큼 다음 턴에 [ChargedSting] 부여 (최대 3)\n- [Charge]이 5 이상이면, 대신 이번 턴과 다음 턴에 [ChargedSting] 3 부여 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [OnSucceedAttack], [Charge], [ChargedSting]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [ChargedSting] = 전하침 / Charged Sting
   EN: [OnSucceedAttack] Inflict [ChargedSting] equal to [Charge] next turn (max 3)\n- At 5+ [Charge], inflict 3 [ChargedSting] this turn and next turn instead (once per turn)
   PL: [OnSucceedAttack] Nakłada na następną turę: [ChargedSting] o wartości [Charge] na sobie (maks. 3)\n- Jeśli [Charge] wynosi co najmniej 5, zamiast tego nakłada na tę i następną turę: [ChargedSting] 3 (1 raz na turę)
143. [Umiejętność 3 (×1) (ulepszenie 4) — opis] [StartBattle] [HighVoltageExoshell]를 [Charge]만큼 얻음 (최대 <style="highlight">5</style>, 턴당 1회)\n[BeforeUse] 자신의 [Charge]이 3 이상이면, ‘출력 최대 - 초고압 전류 방전’으로 발동됨 (턴당 1회)\n[WhenUse] 자신의 [Charge]이 3<style="highlight">/5</style> 이상이면, 코인 위력 +1<style="highlight">/+2</style>\n- [Charge]이 3 이상이면 마지막 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Charge] 횟수가 10 이상이면, [Charge] 횟수를 10 소모하여 코인 위력 +2
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=4].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [HighVoltageExoshell], [Charge], [BeforeUse], [WhenUse], [SuperCoin]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [HighVoltageExoshell] = 고전압 외피 / High-voltage Exoskeleton; [Charge] = 충전 / Charge; [BeforeUse] = [사용전] / [Before Use]; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [StartBattle] Gain [HighVoltageExoshell] equal to [Charge] (max <style="highlight">5</style>, once per turn)\n[BeforeUse] At 3+ [Charge], activate as 'Maximum Output - Ultra High-voltage Current Discharge' (once per turn)\n[WhenUse] At 3+<style="highlight">/5+</style> [Charge], Coin Power +1<style="highlight">/+2</style>\n- At 3+ [Charge], convert the final Coin into [SuperCoin]\n[WhenUse] At 10+ [Charge] Count, consume 10 [Charge] Count to gain Coin Power +2
   PL: [StartBattle] Zyskuje: [HighVoltageExoshell] o wartości równej [Charge] (maks. <style="highlight">5</style>, 1 raz na turę)\n[BeforeUse] Jeśli [Charge] na sobie to min. 3, aktywuje się jako ‘Maksymalna moc - rozładowanie prądu ultrawysokiego napięcia’ (1 raz na turę)\n[WhenUse] Jeśli [Charge] na sobie to min. 3<style="highlight">/5</style>: moc monety +1<style="highlight">/+2</style>\n- Jeśli [Charge] to min. 3, ostatnia moneta zmienia się w: [SuperCoin]\n[WhenUse] Jeśli [Charge] na sobie ma licznik min. 10, zużywa: [Charge] (licznik 10), by zyskać moc monety +2
144. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [Charge] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Gain +1 [Charge] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje: [Charge] (licznik +1)<style="highlight"></style>
145. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] 자신의 [Charge] 횟수 2 증가</style>
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge
   EN: <style="highlight">[OnSucceedAttack] Gain +2 [Charge] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Zyskuje: [Charge] (licznik +2)</style>
146. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] <style="highlight">3</style> 부여, [Burst] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Burst] and +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] <style="highlight">3</style>, [Burst] (licznik +2)
147. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [PhotoElectricity] 2 부여\n- [Charge]이 3 이상이면, 대신 [PhotoElectricity] 3 부여<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [PhotoElectricity], [Charge]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhotoElectricity] = 광전 / Photoelectricity; [Charge] = 충전 / Charge
   EN: [OnSucceedAttack] Inflict 2 [PhotoElectricity]\n- At 3+ [Charge], inflict 3 [PhotoElectricity] instead<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [PhotoElectricity] 2\n- Jeśli [Charge] to min. 3, zamiast tego nakłada: [PhotoElectricity] 3<style="highlight"></style>
148. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [Charge]만큼 다음 턴에 [ChargedSting] 부여 (최대 <style="highlight">5</style>)\n- [Charge]이 5 이상이면, 대신 이번 턴과 다음 턴에 [ChargedSting] <style="highlight">5</style> 부여 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121503].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [OnSucceedAttack], [Charge], [ChargedSting]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Charge] = 충전 / Charge; [ChargedSting] = 전하침 / Charged Sting
   EN: [OnSucceedAttack] Inflict [ChargedSting] equal to [Charge] next turn (max <style="highlight">5</style>)\n- At 5+ [Charge], inflict <style="highlight">5</style> [ChargedSting] this turn and next turn instead (once per turn)
   PL: [OnSucceedAttack] Nakłada na następną turę: [ChargedSting] o wartości [Charge] na sobie (maks. <style="highlight">5</style>)\n- Jeśli [Charge] to min. 5, zamiast tego nakłada na tę i następną turę: [ChargedSting] <style="highlight">5</style> (1 raz na turę)
149. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 출력 최대 - 초고압 전류 방전
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=3].name ; dataList[id=1121505].levelList[level=4].name
   kontekst: grzech: Envy · typ: Slash · moc bazowa: 5 · monety: 3 (+5)
   limit: do 80 znaków
   EN: Maximum Output - Ultra High-voltage Current Discharge
   PL: Maksymalna moc - rozładowanie prądu ultrawysokiego napięcia
150. [Umiejętność 4 (×0) (ulepszenie 3) — opis] [WhenUse] 자신의 [Charge] 횟수가 10 이상이면, [Charge] 횟수를 10 소모하여 기본 위력 +1, 코인 위력 +2
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: [WhenUse] At 10+ [Charge] Count, consume 10 [Charge] Count to gain Base Power +1 and Coin Power +2
   PL: [WhenUse] Jeśli [Charge] na sobie ma licznik co najmniej 10, zużywa: [Charge] (licznik 10), by zyskać moc bazową +1, moc monety +2
151. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=3].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
153. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=3].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [PhotoElectricity] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1121505].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [PhotoElectricity]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [PhotoElectricity] = 광전 / Photoelectricity
   EN: [OnSucceedAttack] Inflict 3 [PhotoElectricity]
   PL: [OnSucceedAttack] Nakłada: [PhotoElectricity] 3
157. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [Charge]만큼 다음 턴에 [ChargedSting] 부여 (최대 3)\n- [Charge]이 5 이상이면, 대신 이번 턴과 다음 턴에 [ChargedSting] 3 부여 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 142 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Umiejętność 4 (×0) (ulepszenie 4) — opis] <style="highlight">이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +50% (집중 전투인 경우, 부위로 판정)</style>\n<style="highlight">[WhenUse] 자신의 [Charge]이 5 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Charge] 횟수가 10 이상이면, [Charge] 횟수를 10 소모하여 기본 위력 +1, 코인 위력 +2\n<style="highlight">- 남은 [Charge] 횟수가 있으면, [Charge] 횟수를 최대 10까지 소모하여, 피해량 +(이 효과로 추가 소모한 [Charge] 횟수 x 1.5)% (최대 15%)</style>
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=4].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Charge]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge
   EN: <style="highlight">Deal +50% damage for every excess Atk Weight beyond the number of actual targets (in Focused Encounters, the Part)</style>\n<style="highlight">[WhenUse] At 5+ [Charge], Coin Power +1</style>\n[WhenUse] At 10+ [Charge] Count, consume 10 [Charge] Count to gain Base Power +1 and Coin Power +2\n<style="highlight">- If there are any remaining [Charge] Count, consume up to 10 [Charge] Count to deal +([Charge] Count additionally consumed due to this effect x 1.5)% damage (max 15%)</style>
   PL: <style="highlight">Za każdy cel ataku poniżej wagi ataku tej umiejętności: obrażenia +50% (w skupionej walce liczone wg części)</style>\n<style="highlight">[WhenUse] Jeśli [Charge] na sobie to min. 5: moc monety +1</style>\n[WhenUse] Jeśli [Charge] na sobie ma licznik min. 10, zużywa: [Charge] (licznik 10), by zyskać moc bazową +1, moc monety +2\n<style="highlight">- Jeśli zostaje licznik efektu [Charge], zużywa: [Charge] (licznik maks. 10) i obrażenia +(licznik efektu [Charge] dodatkowo zużyty w ten sposób x 1,5)% (maks. 15%)</style>
159. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>
160. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)<style="highlight"></style>
161. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 159 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
162. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] <style="highlight">3</style> 부여
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] <style="highlight">3</style>
163. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 3, efekt 1 — opis] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 159 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
164. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] 자신의 [Charge]만큼 다음 턴에 [ChargedSting] 부여 (최대 <style="highlight">5</style>)\n- [Charge]이 5 이상이면, 대신 이번 턴과 다음 턴에 [ChargedSting] <style="highlight">5</style> 부여 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121505].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 148 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Obrona (ulepszenia 1,4) — nazwa] 이 E.G.O 장비의 방어적인 능력은 독특할 정도로 우수한 편이지
   źródło: Skills_personality-12.json :: dataList[id=1121504].levelList[level=1].name ; dataList[id=1121504].levelList[level=4].name
   kontekst: grzech: Envy · typ: obrona: blok · moc bazowa: 5 · monety: 1 (+10)
   limit: do 80 znaków
   EN: This E.G.O Gift's Defensive Capability is Uniquely Superior
   PL: Możliwości obronne tego sprzętu E.G.O są wyjątkowo dobre
166. [Obrona (ulepszenie 1) — opis] [StartBattle] [HighVoltageExoshell] 1 얻음 (턴당 1회)\n[WhenUse] 자신의 [Charge] 횟수 2 증가 (턴당 2회)\n[WhenUse] 다음 턴에 이 스킬 슬롯의 [Aggro] 5 증가
   źródło: Skills_personality-12.json :: dataList[id=1121504].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [HighVoltageExoshell], [WhenUse], [Charge], [Aggro]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [HighVoltageExoshell] = 고전압 외피 / High-voltage Exoskeleton; [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [Aggro] = 도발치 / Aggro
   EN: [StartBattle] Gain 1 [HighVoltageExoshell] (once per turn)\n[WhenUse] Gain +2 [Charge] Count (2 times per turn)\n[WhenUse] Gain +5 [Aggro] to this Skill Slot next turn
   PL: [StartBattle] Zyskuje: [HighVoltageExoshell] 1 (1 raz na turę)\n[WhenUse] Zyskuje: [Charge] (licznik +2) (2 razy na turę)\n[WhenUse] W następnej turze [Aggro] tego slotu umiejętności +5
167. [Obrona (ulepszenie 4) — opis] [StartBattle] [HighVoltageExoshell] <style="highlight">2</style> 얻음 (턴당 1회)\n<style="highlight">[WhenUse] 자신의 [Charge]만큼 코인 위력이 증가 (최대 5)</style>\n[WhenUse] 자신의 [Charge] 횟수 2 증가 (턴당 2회)\n[WhenUse] 다음 턴에 이 스킬 슬롯의 [Aggro] 5 증가
   źródło: Skills_personality-12.json :: dataList[id=1121504].levelList[level=4].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [HighVoltageExoshell], [WhenUse], [Charge], [Aggro]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [HighVoltageExoshell] = 고전압 외피 / High-voltage Exoskeleton; [WhenUse] = [사용시] / [On Use]; [Charge] = 충전 / Charge; [Aggro] = 도발치 / Aggro
   EN: [StartBattle] Gain <style="highlight">2</style> [HighVoltageExoshell] (once per turn)\n<style="highlight">[WhenUse] Gain Coin Power equal to [Charge] on self (max 5)</style>\n[WhenUse] Gain +2 [Charge] Count (2 times per turn)\n[WhenUse] Gain +5 [Aggro] to this Skill Slot next turn
   PL: [StartBattle] Zyskuje: [HighVoltageExoshell] <style="highlight">2</style> (1 raz na turę)\n<style="highlight">[WhenUse] Moc monety rośnie o wartość efektu [Charge] na sobie (maks. 5)</style>\n[WhenUse] Zyskuje: [Charge] (licznik +2) (2 razy na turę)\n[WhenUse] W następnej turze [Aggro] tego slotu umiejętności +5
168. [Pasywka bojowa (od ulepszenia 1) — nazwa] 끈질긴 생명력
   źródło: Passives.json :: dataList[id=1121502].name
   limit: do 40 znaków
   EN: Undying Persistence
   PL: Niezłomna żywotność
169. [Pasywka bojowa (od ulepszenia 1) — opis] 전투 중 누적으로 자신의 [Charge] 횟수 10을 소모할 때마다 [Charge] 1 얻음\n[ChargeForceField]을 얻을 때, [HighVoltageExoshell]로 전환되어 얻음\n\n자신의 [Charge]이 3 이상이면, 속도 최솟값, 최댓값 +1\n\n이번 전투에서 체력이 0이 되는 피해를 받았을 때,\n(5 + 자신의 [Charge]x3)만큼 [SelfChargeAlly] 얻음 (최대 20, 전투당 1회)
   źródło: Passives.json :: dataList[id=1121502].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [ChargeForceField], [HighVoltageExoshell], [SelfChargeAlly]
   znaczenie tagów: [Charge] = 충전 / Charge; [ChargeForceField] = 충전 역장 / Charge Barrier; [HighVoltageExoshell] = 고전압 외피 / High-voltage Exoskeleton; [SelfChargeAlly] = 자가 충전 / Self-charge
   EN: Gain 1 [Charge] every time this unit consumes 10 cumulative [Charge] Count in this Encounter\nAny [ChargeForceField] this unit gains is converted to [HighVoltageExoshell]\n\nAt 3+ [Charge] on self, Min & Max Speed +1\n\nIn this Encounter, when this unit takes damage that brings its HP down to 0, gain [SelfChargeAlly] equal to (5 + [Charge] on self x 3) (max 20, once per Encounter)
   PL: Za każde 10 licznika efektu [Charge] zużytego łącznie w walce zyskuje: [Charge] 1\nZyskiwany efekt [ChargeForceField] zmienia się w: [HighVoltageExoshell]\n\nJeśli [Charge] na sobie wynosi co najmniej 3: minimalna i maksymalna szybkość +1\n\nPo otrzymaniu w tej walce obrażeń, które sprowadziłyby HP do 0,\nzyskuje: [SelfChargeAlly] (wartość: 5 + [Charge] na sobie x3; maks. 20, 1 raz na walkę)
170. [Pasywka bojowa (od ulepszenia 1) — nazwa] 교류 방출 지원
   źródło: Passives.json :: dataList[id=1121503].name
   limit: do 50 znaków
   EN: Alternating Discharge Support
   PL: Wsparcie wyładowaniem przemiennym
171. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시 E.G.O 장비를 착용한 아군이 자신 포함 셋 이상이면,\n자신과 해당 아군 전부 [AttackUp] 1 얻음\n\n그레고르의 E.G.O인 AEDD의 패시브 효과로 [Charge] 횟수를 소모할 때 자신의 [Charge] 횟수가 12 이하면, 앞면 적중 시 자신의 [Charge] 횟수 2를 소모하는 대신, 보호막 또는 체력을 4씩 감소하여 효과 발동\n- 체력이 25% 이상인 경우에만 발동
   źródło: Passives.json :: dataList[id=1121503].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [Charge]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Charge] = 충전 / Charge
   EN: Turn Start: If there are 3+ allies wearing E.G.O Gear including this unit, all relevant allies gain 1 [AttackUp]\n\nIf this unit has 12 or less [Charge] Count when consuming [Charge] Count due to AEDD Gregor's E.G.O Passive effect:\nOn Heads Hit, instead of consuming 2 [Charge] Count, this unit consumes 4 Shield or HP to activate the E.G.O Passive effect\n- This effect triggers only when this unit is at 25%+ HP
   PL: Jeśli na początku tury co najmniej trzech sojuszników (wliczając tę jednostkę) nosi sprzęt E.G.O,\nta jednostka i wszyscy ci sojusznicy zyskują: [AttackUp] 1\n\nGdy pasywka AEDD, E.G.O Gregora, zużywa licznik efektu [Charge], a licznik efektu [Charge] na sobie wynosi 12 lub mniej: zamiast zużyć 2 licznika efektu [Charge] przy trafieniu orłem, aktywuje efekt kosztem 4 pkt Tarczy lub HP\n- Działa tylko przy HP co najmniej 25%
172. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Gloom, posiadane 2× Envy) — nazwa] 앞으로 나서게. 지원하도록 하지.
   źródło: Passives.json :: dataList[id=1121501].name
   limit: do 60 znaków
   EN: Take the Lead. I'll Provide You Support.
   PL: Prowadź. Zapewnię wsparcie.
173. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Gloom, posiadane 2× Envy) — opis] 전투 시작 시, 자신의 [Charge] 횟수 5 증가 (전투당 1회)\n\n전투 종료 시 자신의 [Charge] 횟수가 12를 초과하면,\n초과한 [Charge] 횟수를 최대 8까지 소모하고 이 효과로 소모한 수치의 절반만큼 아군 1명의 [Charge] 횟수 증가 (아군 [Charge] 횟수 최소 1 증가, 소수점 버림)\n- 자신보다 편성 순서가 빠른 아군 중 [Charge] 횟수가 낮은 아군에게 우선 적용\n- 전장에 자신보다 편성 순서가 빠른 아군이 없거나 자신의 [Charge]이 3 이상이면, 이 효과가 비활성화\n\n우울 또는 질투 공명이 3 이상이면,\n다음 턴에 자신보다 편성 순서가 빠른 아군의 [Charge] 횟수 2 증가\n- 편성 순으로 (우울, 질투 중 높은 공명 수-2)명에게 효과 적용 (최대 3명)\n- 자신의 [Charge]이 3 이상이면, 대신 아군의 [Charge] 횟수 4 증가\n- 전장에 자신보다 편성 순서가 빠른 아군이 없으면, 대신 자신의 [Charge] 횟수 4 증가
   źródło: Passives.json :: dataList[id=1121501].desc
   limit: do 1160 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Combat Start: Gain +5 [Charge] Count (once per Encounter)\n\nCombat End: At more than 12 [Charge] Count, consume excess [Charge] Count up to 8 and apply +(half of [Charge] Count consumed due to this effect) [Charge] Count on an ally (min 1, rounded down)\n- This effect prioritizes the ally that has the lowest [Charge] Count among allies with earlier Deployment order than this unit\n- If there are no allies with earlier Deployment order than this unit on the battlefield, or if this unit has 3+ [Charge], deactivate this effect\n\nAt 3+ Gloom or Envy Reson., apply +2 [Charge] Count next turn on allies with earlier Deployment order than this unit\n- Applies on (Higher Reson. between Gloom and Envy - 2) allies, in Deployment order (max 3 allies)\n- At 3+ [Charge], apply +4 [Charge] Count on allies instead\n- If there are no allies with earlier Deployment order than this unit on the battlefield, gain +4 [Charge] Count instead
   PL: Na początku walki: [Charge] (licznik +5) (1 raz na walkę)\n\nJeśli na koniec walki licznik efektu [Charge] na sobie przekracza 12,\nzużywa nadwyżkę licznika efektu [Charge] (maks. 8), a u 1 sojusznika licznik efektu [Charge] rośnie o połowę zużytej w ten sposób wartości (licznik efektu [Charge] sojusznika rośnie co najmniej o 1, z zaokrągleniem w dół)\n- Pierwszeństwo mają sojusznicy z niskim licznikiem efektu [Charge] spośród wcześniejszych w składzie\n- Efekt jest nieaktywny, jeśli na polu walki nie ma sojusznika o wcześniejszej pozycji w składzie lub [Charge] na sobie wynosi co najmniej 3\n\nPrzy rezonansie Przygnębienia lub Zazdrości 3 lub wyższym\nw następnej turze u sojuszników o wcześniejszej pozycji w składzie: [Charge] (licznik +2)\n- Działa w kolejności składu na tylu sojuszników: wyższy z rezonansów Przygnębienia i Zazdrości - 2 (maks. 3)\n- Jeśli [Charge] na sobie wynosi co najmniej 3, zamiast tego u sojuszników: [Charge] (licznik +4)\n- Jeśli na polu walki nie ma sojusznika o wcześniejszej pozycji w składzie, zamiast tego na sobie: [Charge] (licznik +4)
174. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Gloom, posiadane 2× Envy) — nazwa] 앞으로 나서게. 지원하도록 하지.
   źródło: Passives.json :: dataList[id=1121511].name
   (powtórzenie elementu 172 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
175. [Pasywka bojowa (od ulepszenia 4, posiadane 2× Gloom, posiadane 2× Envy) — opis] 전투 시작 시, 자신의 [Charge] 횟수 <style="highlight">10</style> 증가 (전투당 1회)\n\n전투 종료 시 자신의 [Charge] 횟수가 12를 초과하면,\n초과한 [Charge] 횟수를 최대 8까지 소모하고 이 효과로 소모한 수치의 절반만큼 아군 1명의 [Charge] 횟수 증가 <style="highlight">(소수점 올림)</style>\n- 자신보다 편성 순서가 빠른 아군 중 [Charge] 횟수가 낮은 아군에게 우선 적용\n- 전장에 자신보다 편성 순서가 빠른 아군이 없거나 자신의 [Charge]이 3 이상이면, 이 효과가 비활성화\n\n우울 또는 질투 공명이 <style="highlight">2</style> 이상이면,\n다음 턴에 자신보다 편성 순서가 빠른 아군의 [Charge] 횟수 2 증가\n- 편성 순으로 (우울, 질투 중 높은 공명 수-<style="highlight">1</style>)명에게 효과 적용 (최대 3명)\n- 자신의 [Charge]이 3 이상이면, 대신 아군의 [Charge] 횟수 4 증가\n- 전장에 자신보다 편성 순서가 빠른 아군이 없으면, 대신 자신의 [Charge] 횟수 4 증가
   źródło: Passives.json :: dataList[id=1121511].desc
   limit: do 1150 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Combat Start: Gain +<style="highlight">10</style> [Charge] Count (once per Encounter)\n\nCombat End: At more than 12 [Charge] Count, consume excess [Charge] Count up to 8 and apply +(half of [Charge] Count consumed due to this effect) [Charge] Count on an ally <style="highlight">(rounded up)</style>\n- This effect prioritizes the ally that has the lowest [Charge] Count among allies with earlier Deployment order than this unit\n- If there are no allies with earlier Deployment order than this unit on the battlefield, or if this unit has 3+ [Charge], deactivate this effect\n\nAt <style="highlight">2</style>+ Gloom or Envy Reson., apply +2 [Charge] Count next turn on allies with earlier Deployment order than this unit\n- Applies on (Higher Reson. between Gloom and Envy - <style="highlight">1</style>) allies, in Deployment order (max 3 allies)\n- At 3+ [Charge], apply +4 [Charge] Count on allies instead\n- If there are no allies with earlier Deployment order than this unit on the battlefield, gain +4 [Charge] Count instead
   PL: Na początku walki: [Charge] (licznik +<style="highlight">10</style>) (1 raz na walkę)\n\nJeśli na koniec walki licznik efektu [Charge] na sobie przekracza 12,\nzużywa nadwyżkę licznika efektu [Charge] (maks. 8), a u 1 sojusznika licznik efektu [Charge] rośnie o połowę zużytej w ten sposób wartości <style="highlight">(z zaokrągleniem w górę)</style>\n- Pierwszeństwo mają sojusznicy z niskim licznikiem efektu [Charge] spośród wcześniejszych w składzie\n- Efekt jest nieaktywny, jeśli na polu walki nie ma sojusznika o wcześniejszej pozycji w składzie lub [Charge] na sobie wynosi co najmniej 3\n\nPrzy rezonansie Przygnębienia lub Zazdrości <style="highlight">2</style> lub wyższym\nw następnej turze u sojuszników o wcześniejszej pozycji w składzie: [Charge] (licznik +2)\n- Działa w kolejności składu na tylu sojuszników: wyższy z rezonansów Przygnębienia i Zazdrości - <style="highlight">1</style> (maks. 3)\n- Jeśli [Charge] na sobie wynosi co najmniej 3, zamiast tego u sojuszników: [Charge] (licznik +4)\n- Jeśli na polu walki nie ma sojusznika o wcześniejszej pozycji w składzie, zamiast tego na sobie: [Charge] (licznik +4)
176. [Pasywka wsparcia (od ulepszenia 3, rezonans 4× Envy) — nazwa] 제세동
   źródło: Passives.json :: dataList[id=1121521].name
   limit: do 40 znaków
   EN: Defibrillation
   PL: Defibrylacja
177. [Pasywka wsparcia (od ulepszenia 3, rezonans 4× Envy) — opis] 편성 순서가 제일 빠른 아군 둘이 턴 종료 시 이번 턴에 각자의 공격 스킬을 사용하여 소모한 [Charge] 횟수와 소모한 특수 충전의 합만큼 각자의 체력을 회복 (최대 10)
   źródło: Passives.json :: dataList[id=1121521].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Turn End: 2 allies with the earliest Deployment order each heal HP equal to (the sum of [Charge] Count and 'Unique Charge' consumed by each of their own Attack Skills this turn, respectively) (max 10)
   PL: Na koniec tury 2 sojuszników o najwcześniejszej pozycji w składzie odzyskuje HP równe sumie licznika efektu [Charge] i specjalnego Ładunku zużytych w tej turze przez ich własne umiejętności ataku (maks. 10)
178. [Pasywka wsparcia (od ulepszenia 4, rezonans 4× Envy) — nazwa] 제세동
   źródło: Passives.json :: dataList[id=1121531].name
   (powtórzenie elementu 176 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Pasywka wsparcia (od ulepszenia 4, rezonans 4× Envy) — opis] 편성 순서가 제일 빠른 아군 <style="highlight">셋</style>이 턴 종료 시 이번 턴에 각자의 공격 스킬을 사용하여 소모한 [Charge] 횟수와 소모한 특수 충전의 합만큼 각자의 체력을 회복 (최대 10)
   źródło: Passives.json :: dataList[id=1121531].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Turn End: <style="highlight">3</style> allies with the earliest Deployment order each heal HP equal to (the sum of [Charge] Count and 'Unique Charge' consumed by each of their own Attack Skills this turn, respectively) (max 10)
   PL: Na koniec tury <style="highlight">3</style> sojuszników o najwcześniejszej pozycji w składzie odzyskuje HP równe sumie licznika efektu [Charge] i specjalnego Ładunku zużytych w tej turze przez ich własne umiejętności ataku (maks. 10)
180. [Kwestia głosowa [get_11215_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=get_11215_1].desc
   (powtórzenie elementu 54 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Kwestia głosowa [get_11215_1] (Identity Acquisition)] 그래, 우선 연구팀에 합류한 걸 환영한다고 해두지. 이 잔 받아. 오늘 내기는 내가 져서 모두에게 커피를 사야 하거든.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=get_11215_1].dlg
   limit: do 170 znaków
   EN: Alright, let me welcome you to our humble research team. Take this—I lost a bet today, so I've got to buy everyone a cup of joe.
   PL: No dobrze, na początek powiedzmy, że witam w zespole badawczym. Bierz ten kubek. Przegrałem dzisiejszy zakład, więc stawiam wszystkim kawę.
182. [Kwestia głosowa [lobby_morning_11215_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=lobby_morning_11215_1].desc
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Kwestia głosowa [lobby_morning_11215_1] (Morning Greeting)] 아… 연구소 순회점검? 미안하지만 오후에 내가 한번 할 테니, 오전은 좀 부탁하지. 지금 이 순간조차 수면을 생략해버리면… 죽을 수도 있을 것 같아서.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=lobby_morning_11215_1].dlg
   limit: do 320 znaków
   EN: Ah... Is it time for my lab rounds? I'm sorry, but do you mind filling in for me for the morning rounds? I'll do another this afternoon. I might be at a point where I must seriously consider my mortality if I were to deny my body's appeal for sleep.
   PL: Ach… obchód kontrolny instytutu? Przykro mi, ale zrobię go po południu, więc rano zajmij się tym, proszę. Jeśli teraz też odpuszczę sen… chyba mogę umrzeć.
184. [Kwestia głosowa [lobby_noon_11215_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=lobby_noon_11215_1].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
185. [Kwestia głosowa [lobby_noon_11215_1] (Afternoon Greeting)] 알겠나? 지금 이 시간이 커피를 사 마실 가장 좋은 타이밍이라고. 탄수화물 공급으로 금방 졸려지기 좋을 시간대지. 그 외에 좋은 타이밍은… 1시간 후, 2시간 30분 후, 4시간 후, 6시간 후, 6시간 30분 후가 있지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=lobby_noon_11215_1].dlg
   limit: do 380 znaków
   EN: See? Our bodies are presently overwhelmed with postprandial somnolence caused by overindulgence in carbohydrates—now is the prime time for caffeination. My recommended coffee recharge times are as follows: in 1 hour, in 2 hours and 30 minutes, in 4 hours, in 6 hours, and in 6 hours and 30 minutes.
   PL: Rozumiesz? Teraz jest najlepszy moment, żeby kupić sobie kawę. Pora, kiedy po dawce węglowodanów szybko robi się sennie. Inne dobre momenty… za godzinę, za dwie i pół godziny, za cztery, za sześć i za sześć i pół.
186. [Kwestia głosowa [lobby_night_11215_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=lobby_night_11215_1].desc
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Kwestia głosowa [lobby_night_11215_1] (Evening Greeting)] 역시 아직 퇴근하지 않았군. 집에 돌아가긴 그른 것 같으니, 이리 잠깐 오지 않겠나. 대신이라기엔 뭣하지만 재미있는 걸 보여주지.\n이번에 다른 부서에서 정기검진을 온다는데 말이지…
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=lobby_night_11215_1].dlg
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Still haven't clocked out? I had a hunch I would find you here. Well, as it seems to be a foregone conclusion that we'll both be spending the night here at work, why don't you come over here for a minute? Let me show you something interesting—though hardly an apt compensation for overtime, of course.\nAnother department will soon pay us a visit to undergo a regular check-up...
   PL: Jednak jeszcze nie wyszedłeś. Z powrotem do domu chyba nici, więc może podejdziesz na chwilę? Żadna to rekompensata, ale pokażę ci coś ciekawego.\nPodobno ma do nas przyjść inny dział na badania okresowe…
188. [Kwestia głosowa [smalltalk_11215_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=smalltalk_11215_1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Kwestia głosowa [smalltalk_11215_1] (Chatter #1)] 누군가를 이끈다는 건 고통스러운 일이야… 손발도 안 맞는 자들과 함께 일하는 건 그럴 수 있다고 생각하지만, 원치도 않을 때 모두의 앞에 떠밀려지는 건… 불쾌해서 말이지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=smalltalk_11215_1].dlg
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Indeed, to lead others is to suffer... though I don't mind the incongruence that may exist between my coworkers and me.\nBut being pushed against my will to take the lead before everyone else... that, I can't stand.
   PL: Przewodzenie innym to męka…\nRozumiem, że trzeba pracować z ludźmi, z którymi trudno się zgrać, ale być wypchniętym przed wszystkich, kiedy się tego nie chce… to nieprzyjemne.
190. [Kwestia głosowa [smalltalk_11215_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=smalltalk_11215_2].desc
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [Kwestia głosowa [smalltalk_11215_2] (Chatter #2)] 가능성은 잔혹한 단어지. 좋은 결과로 이어질 거라는 기대가 늘 머릿 속을 따라다니게 만드니까. 저주나 망령 같이…\n하지만, 뭐. 마법이나 귀신 따위가 있다고 믿는 편이 더 흥미롭긴 하지. 안 그렇나.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=smalltalk_11215_2].dlg
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Potentialities... a cruel word. It gives rise to that delusion of optimism, like a curse... or a wraith.\nWell, to be fair... Life <i>would</i> become more fascinating if we were to believe that sorcery and spirits are real, wouldn't it?
   PL: Możliwości to okrutne słowo. Sprawiają, że w głowie wciąż chodzi za człowiekiem nadzieja na dobry wynik. Jak klątwa albo upiór…\nAle cóż. Wiara, że istnieje magia czy duchy, jest jednak ciekawsza. Nie sądzisz?
192. [Kwestia głosowa [smalltalk_11215_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=smalltalk_11215_3].desc
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Kwestia głosowa [smalltalk_11215_3] (Chatter #3)] 잠깐, 이 보고서, 당신이 정리했나? 내가 피곤해서 잘못 보고 있는 건지, 수치가 말이 안 되게 적혀있던데… 실험 설계도 논리가 결여되어 있어.\n…그래. 뭐, 애썼네. 가서 좀 쉬어. 이런 건 오래 깨어있는다고 해결되는 것들이 아니거든. 좀 더 지성을 요구하는 일이지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=smalltalk_11215_3].dlg
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hold on. This report—are you the one who filed this? Either sleep deprivation's finally gotten the better of me, or the figures you've recorded here are ridiculously off-target... And don't get me started on the slipshod design of the experiment itself which is, I might add, devoid of any logical thought.\n... Ah. Still, I can see you've put in some effort. Go get some rest, why don't you? Staying up all night won't magically produce a good report. These things require a clearer, more intellectual mind.
   PL: Chwileczkę, ten raport to ty przygotowałeś? Albo jestem zmęczony i źle widzę, albo liczby są wpisane bez sensu… A projekt eksperymentu nie ma w sobie logiki.\n…No. Cóż, starałeś się. Idź odpocznij. Takich rzeczy nie rozwiązuje się długim czuwaniem. To praca, która wymaga trochę więcej intelektu.
194. [Kwestia głosowa [smalltalk_11215_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=smalltalk_11215_4].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [Kwestia głosowa [smalltalk_11215_4] (Post-Uptie Chat 1)] 죄종 탈출이 하루 이틀은 아니지만… 후우, 3형 격리실이 뚫리니 제법 힘겹군… 이상, 파우스트. 잠깐 전투는 맡기지.\n이 환경에서 E.G.O를 이용해 다중전투를 한 피해 기록은 꼭 수집해야겠거든.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=smalltalk_11215_4].dlg
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This isn't the first Peccatula containment breach we've had to deal with, but... *puff* Class 3 Peccatula breach is... a tough challenge. Yi Sang, Faust—I'll leave the battle to the two of you for now.\nI would be remiss to waste an opportunity to compile a damage report on E.G.O engagements against multiple opponents.
   PL: Ucieczki Peccatula to nie pierwszyzna, ale… fuu, kiedy pada izolatka typu 3, robi się ciężko… Yi Sang, Faust. Przejmijcie na chwilę walkę.\nKoniecznie muszę zebrać dane o obrażeniach z walki z wieloma przeciwnikami przy użyciu E.G.O w takich warunkach.
196. [Kwestia głosowa [smalltalk_11215_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=smalltalk_11215_5].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
197. [Kwestia głosowa [smalltalk_11215_5] (Post-Uptie Chat 2)] …돌멩이가 구르고 굴러 이렇게까지 쌓아올려졌나. 뒤틀림조차 되지 못한… 부산물들의 말로. 가능성이 부정적인 방향으로 움직였나보군. 그러곤 관성적으로 그쪽을 향해 계속해서 굴렀을 테고… 후우.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=smalltalk_11215_5].dlg
   limit: do 310 znaków
   EN: ... So the pebbles rolled and rolled, eventually amassing into this mountainous pile—the terminus of dregs that could not even become Distortions. Their potentialities must have manifested as an unstoppable, downhill inertia, and... *exhale*
   PL: …Toczący się kamyk aż tak urósł? Kres odpadów, które nie zdołały stać się nawet Zniekształceniem. Najwyraźniej możliwości potoczyły się w złą stronę. A potem siłą bezwładności toczyły się dalej w tym kierunku… fuu.
198. [Kwestia głosowa [neglect_11215_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=neglect_11215_1].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
199. [Kwestia głosowa [neglect_11215_1] (Idle)] 꿈을 꿨나. 하아… 여전히… 기억하고 있군, 그래.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=neglect_11215_1].dlg
   limit: do 120 znaków
   EN: I must've dreamed. *sigh* I still remember... everything.
   PL: Śniło mi się coś? Haa… Wciąż… pamiętam, tak.
200. [Kwestia głosowa [gacksung_11215_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=gacksung_11215_1].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
201. [Kwestia głosowa [gacksung_11215_1] (Uptying)] 구조 분석기 가동… 음. 작동 확인. 이 구조를 잘 기억해 두라고. 모노리스 룰렛에서 꽝에 걸리면… 내가 이렇게 바뀔 수도 있으니까.\n취약점은 잘 체크해뒀다가, 한 번에 처리해줘. 알겠지?
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=gacksung_11215_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Activating structural analyzer... Mm. It's operational. Alright, drill that shape into your heads, because if I flip a tail with the Monolith... this may very well be what I become.\nTake a good look at the vulnerabilities now, so you can take me out in one fell swoop later. Got it?
   PL: Uruchamiam analizator struktury… Hm. Działa. Zapamiętajcie dobrze tę strukturę. Jeśli w ruletce Monolithu trafię pusty los… mogę się w coś takiego zmienić.\nZaznaczcie sobie słabe punkty i załatwcie mnie za jednym zamachem. Jasne?
202. [Kwestia głosowa [formation_11215_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=formation_11215_1].desc
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
203. [Kwestia głosowa [formation_11215_1] (Deployment)] 연구자에게 자꾸 물리력을 취급하게 하는 건 좋지 않다만.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=formation_11215_1].dlg
   limit: do 150 znaków
   EN: Entrusting the exertion of physical force to a researcher, I must say, is a rather ill-considered arrangement.
   PL: Kiepsko, że badacza ciągle zmusza się do używania siły.
204. [Kwestia głosowa [battleentry_11215_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battleentry_11215_1].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Kwestia głosowa [battleentry_11215_1] (Stage Entry)] 우등한 자가 없다면… 내가 해결해야겠지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battleentry_11215_1].dlg
   limit: do 120 znaków
   EN: If there is no one equal to the task... then it's up to me to resolve this predicament.
   PL: Skoro nie ma nikogo lepszego… sam muszę się tym zająć.
206. [Kwestia głosowa [battle_select_11215_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_select_11215_1].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
207. [Kwestia głosowa [battle_select_11215_1] (Viewed in Battle)] 실험 중이니, 변인 통제에는 주의하게.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_select_11215_1].dlg
   limit: do 120 znaków
   EN: Experiment is underway. Do practice caution when controlling the variables.
   PL: Trwa eksperyment, więc pilnuj kontroli zmiennych.
208. [Kwestia głosowa [battle_endcommand_11215_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_endcommand_11215_1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
209. [Kwestia głosowa [battle_endcommand_11215_1] (Commencing Attack)] 어디, 시험해보지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_endcommand_11215_1].dlg
   limit: do 120 znaków
   EN: Let us run a test and trial.
   PL: No, sprawdźmy.
210. [Kwestia głosowa [battle_enemy_break_11215_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_enemy_break_11215_1].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [Kwestia głosowa [battle_enemy_break_11215_1] (Enemy Stagger)] 노력은 가상하지만.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_enemy_break_11215_1].dlg
   limit: do 120 znaków
   EN: Admirable effort. However...
   PL: Wysiłek godny pochwały, ale…
212. [Kwestia głosowa [battle_break_11215_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_break_11215_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [Kwestia głosowa [battle_break_11215_1] (Staggered)] 큭… 핫.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_break_11215_1].dlg
   limit: do 120 znaków
   EN: Ngh... Hah.
   PL: Kh… ha.
214. [Kwestia głosowa [battle_kill_11215_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_kill_11215_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
215. [Kwestia głosowa [battle_kill_11215_1] (Enemy Killed)] …고만고만하군.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_kill_11215_1].dlg
   limit: do 120 znaków
   EN: ... Nothing too remarkable.
   PL: …Przeciętniak.
216. [Kwestia głosowa [battle_dead_11215_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_dead_11215_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
217. [Kwestia głosowa [battle_dead_11215_1] (Death)] 뭐… 나도 그다지 뛰어나지 않았던 것이지…
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_dead_11215_1].dlg
   limit: do 120 znaków
   EN: Well... I don't suppose I was all that exceptional either...
   PL: Cóż… widać ja też nie byłem aż tak wybitny…
218. [Kwestia głosowa [choice_success_p_11215_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=choice_success_p_11215_2].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Kwestia głosowa [choice_success_p_11215_2] (Check Passed)] 작업 결과 좋음. 흠, 역시 반응속도가 상승하는군.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=choice_success_p_11215_2].dlg
   limit: do 120 znaków
   EN: Work Result: Good. Hm. Faster reaction speed, as expected.
   PL: Wynik pracy: Dobry. Hm, zgodnie z przewidywaniem rośnie szybkość reakcji.
220. [Kwestia głosowa [choice_fail_n_11215_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=choice_fail_n_11215_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [Kwestia głosowa [choice_fail_n_11215_1] (Check Failed)] 작업 결과 나쁨. 뭐, 이것도 좋지. 생산량이 증가했어.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=choice_fail_n_11215_1].dlg
   limit: do 120 znaków
   EN: Work Result: Bad. Well, I'll take it. Production rate has increased.
   PL: Wynik pracy: Zły. Cóż, to też dobrze. Wzrosła produkcja.
222. [Kwestia głosowa [battle_clear_11215_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_clear_11215_1].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Kwestia głosowa [battle_clear_11215_1] (Victory Cry)] 실험 결과에 잡음이 조금 낀 모양이군. 괜찮네. 범인의 실패는 당연한 거고, 실패를 딛고 노력하는 것이 이상적인 연구자의 표상이니까.\n대단하다고 생각해. 나는 해본 적이 없는 것이라서.
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_clear_11215_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It would seem there is a bit of questionable irregularity in the test results. That's fine. Failure is expected of ordinary minds; making the effort to overcome it is what defines the ideal researcher.\nI must admit, I find such an effort rather impressive. Amending failure is something I have never done—never had to do myself.
   PL: W wynikach eksperymentu chyba trochę szumu. Nic nie szkodzi. Porażki przeciętnych to rzecz naturalna, a wytrwała praca mimo porażek to wzór idealnego badacza.\nUważam, że to imponujące. Sam nigdy tego nie robiłem.
224. [Kwestia głosowa [battle_clear_ex_11215_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_clear_ex_11215_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Kwestia głosowa [battle_clear_ex_11215_1] (Extra Conditions Fulfilled)] 흠… 좋아. 이 보고서는 바로 상부로 옮기겠어. 수치가 좋군. 아. 당신, 휴식은 전부 취했나? 그럼 이 보고서 좀 부탁하지.\n이것도 가져가게. 자네 실험 보고서야. 내가 조금 만졌어. 재실험 해 보도록.\n음…? 내가 우등하니까 도운 것 뿐. 감사를 표할 필요가 있나?
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_clear_ex_11215_1].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hm... Very well. I'll forward this report directly to the higher-ups. The figures look promising. Ah, you there, are you well-rested now? Then deliver this report for me... and take this, too. It's a report on your experiment. I made a few adjustments—run the test again.\nHmm...? Why thank me? I lent you my aid simply by virtue of my superior mind.
   PL: Hm… dobrze. Ten raport od razu przekażę wyżej. Liczby są dobre. Ach. Ty, odpocząłeś już? To zajmij się tym raportem, proszę.\nTo też weź. Twój raport z eksperymentu. Trochę go poprawiłem. Powtórz eksperyment.\nHm…? Pomogłem, bo jestem lepszy, i tyle. Po co dziękować?
226. [Kwestia głosowa [battle_defeat_11215_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_defeat_11215_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
227. [Kwestia głosowa [battle_defeat_11215_1] (Defeat Wail)] 화는 추한 감정일 뿐이지만… 이렇게 과거를 반복하는건 감정의 요동을 유발하는군… 후우…
   źródło: PersonalityVoiceDlg/Voice_Gregor_LCE_11215.json :: dataList[id=battle_defeat_11215_1].dlg
   limit: do 180 znaków
   EN: Wrath is but a hideous emotion, nothing more. Still... emotional fluctuations may inevitably occur in such recreations of the past. *puff*
   PL: Gniew to tylko szpetne uczucie, ale… takie powtarzanie przeszłości wywołuje wzburzenie emocji… fuu…

## [000] Dawn Office Rep — Gregor — 새벽 사무소 대표
- ID Tożsamości: `11216` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: wydarzenie 9109 · HP bazowe: 85 · szybkość: 3–5 / 4–5 / 4–6 / 4–6
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Burn, Tremor

228. [Karta Tożsamości — tytuł] 새벽 사무소\n대표
   źródło: Personalities.json :: dataList[id=11216].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Dawn Office Rep
   PL: Szef\nBiura Jutrzenka
229. [Karta Tożsamości — nazwa] 그레고르
   źródło: Personalities.json :: dataList[id=11216].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Karta Tożsamości — nazwa z tytułem] 그레고르
   źródło: Personalities.json :: dataList[id=11216].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Karta Tożsamości — opis] 그레고르의 열여섯번째 인격
   źródło: Personalities.json :: dataList[id=11216].desc
   limit: do 120 znaków
   EN: Gregor's 16th Identity
   PL: Szesnasta Tożsamość Gregora
232. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 여명의 섬광
   źródło: Skills_personality-12.json :: dataList[id=1121601].levelList[level=1].name ; dataList[id=1121601].levelList[level=2].name ; dataList[id=1121601].levelList[level=4].name
   kontekst: grzech: Sloth · typ: Slash · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Flash of Sunup
   PL: Błysk świtu
233. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] [StigmaWorkshopHandStep1]이 30 이상이면, 스킬의 2코인이 [SuperCoin]으로 1개 추가됨
   źródło: Skills_personality-12.json :: dataList[id=1121601].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [StigmaWorkshopHandStep1], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] At 30+ [StigmaWorkshopHandStep1], this Skill gains an extra Coin 2 as an [SuperCoin]
   PL: [WhenUse] Jeśli [StigmaWorkshopHandStep1] wynosi co najmniej 30: dodatkowa moneta 2 jako [SuperCoin]
234. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1121601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1121601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121601].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1121601].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1121601].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
236. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121601].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1121601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1121601].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
237. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 3)</style>\n[WhenUse] [StigmaWorkshopHandStep1]이 30 이상이면, 스킬의 2코인이 [SuperCoin]으로 1개 추가됨
   źródło: Skills_personality-12.json :: dataList[id=1121601].levelList[level=2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Vibration], [StigmaWorkshopHandStep1], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 3)</style>\n[WhenUse] At 30+ [StigmaWorkshopHandStep1], this Skill gains an extra Coin 2 as an [SuperCoin]
   PL: <style="highlight">[WhenUse] Moc końcowa +1 za każde 4 pkt sumy [Combustion] i [Vibration] celu (maks. 3)</style>\n[WhenUse] Jeśli [StigmaWorkshopHandStep1] wynosi co najmniej 30: dodatkowa moneta 2 jako [SuperCoin]
238. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 3)\n[WhenUse] [StigmaWorkshopHandStep1]이 <style="highlight">20</style> 이상이면, 스킬의 2코인이 [SuperCoin]으로 1개 추가됨
   źródło: Skills_personality-12.json :: dataList[id=1121601].levelList[level=4].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Vibration], [StigmaWorkshopHandStep1], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 3)\n[WhenUse] At <style="highlight">20</style>+ [StigmaWorkshopHandStep1], this Skill gains an extra Coin 2 as an [SuperCoin]
   PL: [WhenUse] Moc końcowa +1 za każde 4 pkt sumy [Combustion] i [Vibration] celu (maks. 3)\n[WhenUse] Jeśli [StigmaWorkshopHandStep1] wynosi co najmniej <style="highlight">20</style>: dodatkowa moneta 2 jako [SuperCoin]
239. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 노을빛 검
   źródło: Skills_personality-12.json :: dataList[id=1121602].levelList[level=1].name ; dataList[id=1121602].levelList[level=2].name ; dataList[id=1121602].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Sunset Blade
   PL: Ostrze barwy zachodu
240. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] [StigmaWorkshopHandStep1]이 20 이상이면, 스킬의 3코인이 [SuperCoin]으로 1개 추가됨
   źródło: Skills_personality-12.json :: dataList[id=1121602].levelList[level=1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [StigmaWorkshopHandStep1], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [WhenUse] At 20+ [StigmaWorkshopHandStep1], this Skill gains an extra Coin 3 as an [SuperCoin]
   PL: [WhenUse] Jeśli [StigmaWorkshopHandStep1] wynosi co najmniej 20: dodatkowa moneta 3 jako [SuperCoin]
241. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-12.json :: dataList[id=1121602].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1121602].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1121602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121602].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1121602].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1121602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
243. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121602].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1121602].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1121602].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
244. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-12.json :: dataList[id=1121602].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1121602].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1121602].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
245. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-12.json :: dataList[id=1121602].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1121602].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1121602].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
246. [Umiejętność 2 (×2) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 4)</style>\n[WhenUse] [StigmaWorkshopHandStep1]이 20 이상이면, 스킬의 3코인이 [SuperCoin]으로 1개 추가됨
   źródło: Skills_personality-12.json :: dataList[id=1121602].levelList[level=2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Vibration], [StigmaWorkshopHandStep1], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 4)</style>\n[WhenUse] At 20+ [StigmaWorkshopHandStep1], this Skill gains an extra Coin 3 as an [SuperCoin]
   PL: <style="highlight">[WhenUse] Moc końcowa +1 za każde 4 pkt sumy [Combustion] i [Vibration] celu (maks. 4)</style>\n[WhenUse] Jeśli [StigmaWorkshopHandStep1] wynosi co najmniej 20: dodatkowa moneta 3 jako [SuperCoin]
247. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 4)\n[WhenUse] [StigmaWorkshopHandStep1]이 20 이상이면, 다음 효과가 적용됨\n- 스킬의 3코인이 [SuperCoin]으로 1개 추가됨\n- <style="highlight">추가된 코인의 적중 시 [VibrationExplosion]. [Vibration] 횟수 1 감소</style>
   źródło: Skills_personality-12.json :: dataList[id=1121602].levelList[level=4].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Combustion], [Vibration], [StigmaWorkshopHandStep1], [SuperCoin], [VibrationExplosion]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: [WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 4)\n[WhenUse] At 20+ [StigmaWorkshopHandStep1], gain the following effects:\n- This Skill gains an extra Coin 3 as an [SuperCoin]\n- <style="highlight">On Hit using the extra Coin, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1</style>
   PL: [WhenUse] Moc końcowa +1 za każde 4 punkty sumy efektów [Combustion] i [Vibration] celu (maks. 4)\n[WhenUse] Jeśli [StigmaWorkshopHandStep1] wynosi co najmniej 20, działają poniższe efekty\n- Umiejętność zyskuje 1 dodatkową monetę 3 jako [SuperCoin]\n- <style="highlight">Przy trafieniu dodaną monetą wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1</style>
248. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 새벽을 가르는 검
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=3].name ; dataList[id=1121603].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Dawnsplitter
   PL: Ostrze rozcinające świt
249. [Umiejętność 3 (×1) (ulepszenie 3) — opis] [StartBattle] 자신을 제외한 무작위 아군 2명에게 [Protection] 2 부여\n([Protection]가 없는 아군 중 새벽 사무소[TabExplain] 소속 아군에게 우선 부여. 턴당 1회)\n[BeforeUse] [StigmaWorkshopHandStep1]이 30이면, ‘새벽녘’으로 발동됨 (턴당 1회)\n[WhenUse] [StigmaWorkshopHandStep1]이 20 이상이면, 다음 효과가 적용됨\n- 최종 위력 +1\n- 이 스킬의 모든 코인이 [SuperCoin]이 됨\n[EndSkill] 다음 턴에 모든 아군에게 [DawnLight] 1 부여\n- [StigmaWorkshopHandStep1]이 20 이상이면, [DawnLight] 1 추가 부여
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=3].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [Protection], [TabExplain], [BeforeUse], [StigmaWorkshopHandStep1], [WhenUse], [SuperCoin], [EndSkill], [DawnLight]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection; [BeforeUse] = [사용전] / [Before Use]; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [EndSkill] = [공격 종료시] / [Attack End]; [DawnLight] = 새벽맞이 / Dawnherald
   EN: [StartBattle] Apply 2 [Protection] on 2 random other allies\n(prioritize allies that do not have [Protection]; among them, prioritize Dawn Office[TabExplain] allies)\n[BeforeUse] At 30 [StigmaWorkshopHandStep1], activate "Crack of Dawn" instead (once per turn)\n[WhenUse] At 20+ [StigmaWorkshopHandStep1], activate the following effects:\n- Final Power +1\n- Convert all Coins in this Skill into [SuperCoin]s\n[EndSkill] Apply 1 [DawnLight] next turn on all allies\n- At 20+ [StigmaWorkshopHandStep1], apply 1 additional [DawnLight]
   PL: [StartBattle] Nakłada na 2 losowych innych sojuszników: [Protection] 2\n(najpierw na sojuszników bez efektu [Protection], a wśród nich na sojuszników z Biura Jutrzenka[TabExplain]; 1 raz na turę)\n[BeforeUse] Jeśli [StigmaWorkshopHandStep1] wynosi 30, uruchamia się jako ‘Brzask’ (1 raz na turę)\n[WhenUse] Jeśli [StigmaWorkshopHandStep1] wynosi co najmniej 20, działają poniższe efekty\n- Moc końcowa +1\n- Wszystkie monety tej umiejętności to teraz [SuperCoin]\n[EndSkill] Nakłada na wszystkich sojuszników na następną turę: [DawnLight] 1\n- Jeśli [StigmaWorkshopHandStep1] wynosi co najmniej 20, nakłada dodatkowo: [DawnLight] 1
250. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1121603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1121603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
252. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1121603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1121603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 235 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1121603].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationIgnition], [Switch_Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion
   EN: [OnSucceedAttack] Trigger [Switch_Vibration] into [VibrationIgnition]
   PL: [OnSucceedAttack] Wywołuje: [Switch_Vibration] (nowy rodzaj: [VibrationIgnition])
255. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1121603].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
256. [Umiejętność 3 (×1) (ulepszenie 4) — opis] <style="highlight">피해량 +(자신과 대상이 보유한 [Combustion] 위력)% (최대 30%)</style>\n[StartBattle] 자신을 제외한 무작위 아군 2명에게 [Protection] 2 부여\n([Protection]가 없는 아군 중 새벽 사무소[TabExplain] 소속 아군에게 우선 부여. 턴당 1회)\n[BeforeUse] [StigmaWorkshopHandStep1]이 30이면, ‘새벽녘’으로 발동됨 (턴당 1회)\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] [StigmaWorkshopHandStep1]이 20 이상이면, 다음 효과가 적용됨\n- 최종 위력 +1\n- 이 스킬의 모든 코인이 [SuperCoin]이 됨\n<style="highlight">- 마지막 코인 적중 시, 대상의 화상 발동. 대상의 화상 횟수 1 감소</style>\n[EndSkill] 다음 턴에 모든 아군에게 [DawnLight] 1 부여\n- [StigmaWorkshopHandStep1]이 20 이상이면, [DawnLight] 1 추가 부여
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=4].desc
   limit: do 990 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [Combustion], [StartBattle], [Protection], [TabExplain], [BeforeUse], [StigmaWorkshopHandStep1], [WhenUse], [Vibration], [SuperCoin], [EndSkill], [DawnLight]
   znaczenie tagów: [Combustion] = 화상 / Burn; [StartBattle] = [전투 시작시] / [Combat Start]; [Protection] = 보호 / Protection; [BeforeUse] = [사용전] / [Before Use]; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin …
   EN: <style="highlight"> Deal +([Combustion] on self + [Combustion] on target)% damage (max 30%)</style>\n[StartBattle] Apply 2 [Protection] on 2 random other allies\n(prioritize allies that do not have [Protection]; among them, prioritize Dawn Office[TabExplain] allies)\n[BeforeUse] At 30 [StigmaWorkshopHandStep1], activate "Crack of Dawn" instead (once per turn)\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WhenUse] At 20+ [StigmaWorkshopHandStep1], activate the following effects:\n- Final Power +1\n- Convert all Coins in this Skill into [SuperCoin]s\n<style="highlight">- On final Coin Hit, activate [Combustion] on target; then, reduce target's [Combustion] Count by 1</style>\n[EndSkill] Apply 1 [DawnLight] next turn on all allies\n- At 20+ [StigmaWorkshopHandStep1], apply 1 additional [DawnLight]
   PL: <style="highlight">Obrażenia +(suma mocy efektu [Combustion] na sobie i u celu)% (maks. 30%)</style>\n[StartBattle] Nakłada na 2 losowych innych sojuszników: [Protection] 2\n(najpierw na sojuszników bez efektu [Protection], a wśród nich na sojuszników z Biura Jutrzenka[TabExplain]; 1 raz na turę)\n[BeforeUse] Jeśli [StigmaWorkshopHandStep1] wynosi 30, uruchamia się jako ‘Brzask’ (1 raz na turę)\n<style="highlight">[WhenUse] Moc monety +1 za każde 6 punktów sumy efektów [Combustion] i [Vibration] celu (maks. 2)</style>\n[WhenUse] Jeśli [StigmaWorkshopHandStep1] wynosi co najmniej 20, działają poniższe efekty\n- Moc końcowa +1\n- Wszystkie monety tej umiejętności to teraz [SuperCoin]\n<style="highlight">- Przy trafieniu ostatnią monetą wywołuje efekt Oparzenia celu. Licznik Oparzenia celu -1</style>\n[EndSkill] Nakłada na wszystkich sojuszników na następną turę: [DawnLight] 1\n- Jeśli [StigmaWorkshopHandStep1] wynosi co najmniej 20, nakłada dodatkowo: [DawnLight] 1
257. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 새벽녘
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].name ; dataList[id=1121605].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Slash · moc bazowa: 5 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Crack of Dawn
   PL: Brzask
258. [Umiejętność 4 (×0) (ulepszenie 3) — opis] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +50% (집중 전투인 경우, 부위로 판정)\n[WhenUse] 자신을 제외한 무작위 아군 2명에게 다음 턴에 [Protection] 2 부여\n([Protection]가 없는 아군 중 새벽 사무소[TabExplain] 소속 아군에게 우선 부여. 턴당 1회)\n[WhenUse] 자신의 [Combustion] 위력이 15 이상이면, 코인 위력 +1\n[EndSkill] 다음 효과 발동\n- 다음 턴에 모든 아군에게 [DawnLight] 3 부여\n- 자신의 [Combustion] 위력을 최대 15 소모하여 최대 체력의 (15 + 소모한 [Combustion] 위력)% 만큼 체력 회복\n- [StigmaWorkshopHandStep1] 전부 소모
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Protection], [TabExplain], [Combustion], [EndSkill], [DawnLight], [StigmaWorkshopHandStep1]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection; [Combustion] = 화상 / Burn; [EndSkill] = [공격 종료시] / [Attack End]; [DawnLight] = 새벽맞이 / Dawnherald; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak
   EN: Deal +50% damage for every excess Atk Weight beyond the # of actual targets (for Focused Encounters, Parts)\n[WhenUse] Apply 2 [Protection] next turn on 2 random other allies\n(prioritize allies that do not have [Protection]; among them, prioritize Dawn Office[TabExplain] allies)\n[WhenUse] At 15+ [Combustion], Coin Power +1\n[EndSkill] Activate the following effects:\n- Apply 3 [DawnLight] next turn on all allies\n- Consume up to 15 [Combustion] on self and heal (15 + [Combustion] consumed)% HP\n- Consume all [StigmaWorkshopHandStep1] on self
   PL: Obrażenia +50% za każdy brakujący cel względem wagi ataku tej umiejętności (w skupionej walce liczą się części)\n[WhenUse] Nakłada na 2 losowych innych sojuszników na następną turę: [Protection] 2\n(najpierw na sojuszników bez efektu [Protection], a wśród nich na sojuszników z Biura Jutrzenka[TabExplain]; 1 raz na turę)\n[WhenUse] Jeśli moc efektu [Combustion] na sobie wynosi co najmniej 15: moc monety +1\n[EndSkill] Działają poniższe efekty\n- Nakłada na wszystkich sojuszników na następną turę: [DawnLight] 3\n- Zużywa do 15 mocy efektu [Combustion] na sobie, by odzyskać HP równe (15 + zużyta moc efektu [Combustion])% maks. HP\n- Zużywa w całości: [StigmaWorkshopHandStep1]
259. [Umiejętność 4 (×0) (ulepszenia 3–4) — tekst klimatyczny] 연기전쟁의 치열했던 여러 전장 중 한 곳. 그곳에서 어느 결전 병기의 남은 날개 한 쌍을 공간과 함께 녹여 자르며 새벽의 끝을 알리던 기술.\n\n“하… 죽을 뻔했네…”\n“이봐. 저 괴물을… 해치워 줄 수… 있겠나?”
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].flavor ; dataList[id=1121605].levelList[level=4].flavor
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At one of the countless raging battlefields of the Smoke War, this very technique melted down and cleaved through a certain decisive weapon's last pair of wings and the space it inhabited, heralding the dawn's end.\n\n"Hah... That almost killed me...!"\n"Lady, do you think… you can finish that monster off?"
   PL: Jedno z wielu pól zażartych bitew Wojny Dymnej. To tam ta technika, stapiając i tnąc ostatnią parę skrzydeł pewnej broni ostatecznej wraz z otaczającą ją przestrzenią, obwieściła koniec brzasku.\n\n“Ech… mało brakowało, a byłoby po mnie…”\n“Hej. Dasz radę… wykończyć… tego potwora?”
260. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1121605].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 3 증가
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1121605].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +3 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +3)
262. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1121605].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
263. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1121605].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1121605].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1121605].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationIgnition]로 [Switch_Vibration]
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1121605].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 254 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
269. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. [Vibration] 횟수 1 감소
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=1121605].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 255 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 4 — opis] [OnSucceedAttack] 대상의 [Combustion] 발동. [Combustion] 횟수 1 감소
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=3].coinlist[#3].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Activate [Combustion] on target; then, reduce target's [Combustion] Count by 1
   PL: [OnSucceedAttack] Wywołuje efekt [Combustion] celu. [Combustion] celu: licznik -1
271. [Umiejętność 4 (×0) (ulepszenie 4) — opis] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 <style="highlight">+75%</style> (집중 전투인 경우, 부위로 판정)\n[WhenUse] 자신을 제외한 무작위 아군 2명에게 다음 턴에 [Protection] 2 부여\n([Protection]가 없는 아군 중 새벽 사무소[TabExplain] 소속 아군에게 우선 부여. 턴당 1회)\n[WhenUse] 자신의 [Combustion] 위력이 15 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 메인 타겟의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)</style>\n[EndSkill] 다음 효과 발동\n- 다음 턴에 모든 아군에게 [DawnLight] 3 부여\n- 자신의 [Combustion] 위력을 최대 15 소모하여 최대 체력의 (15 + 소모한 [Combustion] 위력)% 만큼 체력 회복\n- [StigmaWorkshopHandStep1] 전부 소모
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=4].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Protection], [TabExplain], [Combustion], [Vibration], [EndSkill], [DawnLight], [StigmaWorkshopHandStep1]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Protection] = 보호 / Protection; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [EndSkill] = [공격 종료시] / [Attack End]; [DawnLight] = 새벽맞이 / Dawnherald; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak
   EN: Deal +<style="highlight">75</style>% damage for every excess Atk Weight beyond the # of actual targets (for Focused Encounters, Parts)\n[WhenUse] Apply 2 [Protection] next turn on 2 random other allies\n(prioritize allies that do not have [Protection]; among them, prioritize Dawn Office[TabExplain] allies)\n[WhenUse] At 15+ [Combustion], Coin Power +1\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on the main target (max 2)</style>\n[EndSkill] Activate the following effects:\n- Apply 3 [DawnLight] next turn on all allies\n- Consume up to 15 [Combustion] on self and heal (15 + [Combustion] consumed)% HP\n- Consume all [StigmaWorkshopHandStep1] on self
   PL: Obrażenia +<style="highlight">75%</style> za każdy brakujący cel względem wagi ataku tej umiejętności (w skupionej walce: części)\n[WhenUse] Nakłada na 2 losowych innych sojuszników na następną turę: [Protection] 2\n(najpierw na sojuszników bez efektu [Protection], wśród nich na tych z Biura Jutrzenka[TabExplain]; 1 raz na turę)\n[WhenUse] Jeśli moc efektu [Combustion] na sobie wynosi co najmniej 15: moc monety +1\n<style="highlight">[WhenUse] Moc monety +1 za każde 6 pkt sumy [Combustion] i [Vibration] głównego celu (maks. 2)</style>\n[EndSkill] Działają poniższe efekty\n- Nakłada na wszystkich sojuszników na następną turę: [DawnLight] 3\n- Zużywa do 15 mocy [Combustion] na sobie, by odzyskać HP równe (15 + zużyta moc [Combustion])% maks. HP\n- Zużywa w całości: [StigmaWorkshopHandStep1]
272. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5
273. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Combustion] 5 부여
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 5 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 5
274. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 4, efekt 4 — opis] [OnSucceedAttack] 대상의 [Combustion] 발동. [Combustion] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-12.json :: dataList[id=1121605].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Activate [Combustion] on target; then, reduce target's [Combustion] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje efekt [Combustion] celu. [Combustion] celu: licznik -1<style="highlight"></style>
275. [Obrona (ulepszenia 1,3,4) — nazwa] 수호자
   źródło: Skills_personality-12.json :: dataList[id=1121604].levelList[level=1].name ; dataList[id=1121604].levelList[level=3].name ; dataList[id=1121604].levelList[level=4].name
   kontekst: grzech: Wrath · typ: obrona: kontra · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Guardian
   PL: Obrońca
276. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[StartBattle] [SupportProtect] 1 얻음 (턴당 1회)\n[WhenUse] [StigmaWorkshopHandStep1] 5 얻음 (턴당 1회)\n[WinDuel] 자신의 [Combustion] 횟수 2 감소 (턴당 1회)\n[EndSkillAll] 자신의 [Combustion] 위력 5 감소 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121604].levelList[level=1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [StartBattle], [SupportProtect], [WhenUse], [StigmaWorkshopHandStep1], [WinDuel], [Combustion], [EndSkillAll]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [WinDuel] = [합 승리시] / [Clash Win]; [Combustion] = 화상 / Burn; [EndSkillAll] = [스킬 종료시] / [Skill End]
   EN: [DuelCounter]\n[StartBattle] Gain 1 [SupportProtect] (once per turn)\n[WhenUse] Gain 5 [StigmaWorkshopHandStep1] (once per turn)\n[WinDuel] Lose 2 [Combustion] Count (once per turn)\n[EndSkillAll] Lose 5 [Combustion] Potency (once per turn)
   PL: [DuelCounter]\n[StartBattle] Zyskuje: [SupportProtect] 1 (1 raz na turę)\n[WhenUse] Zyskuje: [StigmaWorkshopHandStep1] 5 (1 raz na turę)\n[WinDuel] [Combustion] na sobie: licznik -2 (1 raz na turę)\n[EndSkillAll] [Combustion] na sobie: moc -5 (1 raz na turę)
277. [Obrona (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121604].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1121604].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1121604].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Obrona (ulepszenia 1,3,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121604].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1121604].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1121604].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Obrona (ulepszenia 1,3,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-12.json :: dataList[id=1121604].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1121604].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1121604].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Obrona (ulepszenie 3) — opis] [DuelCounter]\n[StartBattle] [SupportProtect] 1 얻음 (턴당 1회)\n<style="highlight">[BeforeUse] [StigmaWorkshopHandStep1]이 30이면, ‘새벽녘’으로 발동됨 (턴당 1회)</style>\n[WhenUse] [StigmaWorkshopHandStep1] 5 얻음 (턴당 1회)\n[WinDuel] 자신의 [Combustion] 횟수 2 감소 (턴당 1회)\n[EndSkillAll] 자신의 [Combustion] 위력 5 감소 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121604].levelList[level=3].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [SupportProtect], [BeforeUse], [StigmaWorkshopHandStep1], [WhenUse], [WinDuel], [Combustion], [EndSkillAll]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [BeforeUse] = [사용전] / [Before Use]; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [WhenUse] = [사용시] / [On Use]; [WinDuel] = [합 승리시] / [Clash Win]; [Combustion] = 화상 / Burn …
   EN: [DuelCounter]\n[StartBattle] Gain 1 [SupportProtect] (once per turn)\n<style="highlight">[BeforeUse] At 30 [StigmaWorkshopHandStep1], activate "Crack of Dawn" instead (once per turn)</style>\n[WhenUse] Gain 5 [StigmaWorkshopHandStep1] (once per turn)\n[WinDuel] Lose 2 [Combustion] Count (once per turn)\n[EndSkillAll] Lose 5 [Combustion] Potency (once per turn)
   PL: [DuelCounter]\n[StartBattle] Zyskuje: [SupportProtect] 1 (1 raz na turę)\n<style="highlight">[BeforeUse] Jeśli [StigmaWorkshopHandStep1] wynosi 30, uruchamia się jako ‘Brzask’ (1 raz na turę)</style>\n[WhenUse] Zyskuje: [StigmaWorkshopHandStep1] 5 (1 raz na turę)\n[WinDuel] [Combustion] na sobie: licznik -2 (1 raz na turę)\n[EndSkillAll] [Combustion] na sobie: moc -5 (1 raz na turę)
281. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[StartBattle] [SupportProtect] 1 얻음 (턴당 1회)\n[BeforeUse] [StigmaWorkshopHandStep1]이 30이면, ‘새벽녘’으로 발동됨 (턴당 1회)\n[WhenUse] [StigmaWorkshopHandStep1] 5 얻음 (턴당 1회)\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당, 최종 위력 +1 (최대 2)</style>\n[WinDuel] 자신의 [Combustion] 횟수 2 감소 (턴당 1회)\n[EndSkillAll] 자신의 [Combustion] 위력 5 감소 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121604].levelList[level=4].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [SupportProtect], [BeforeUse], [StigmaWorkshopHandStep1], [WhenUse], [Combustion], [Vibration], [WinDuel], [EndSkillAll]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [SupportProtect] = 원호 방어 / Assist Defense; [BeforeUse] = [사용전] / [Before Use]; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor …
   EN: [DuelCounter]\n[StartBattle] Gain 1 [SupportProtect] (once per turn)\n[BeforeUse] At 30 [StigmaWorkshopHandStep1], activate "Crack of Dawn" instead (once per turn)\n[WhenUse] Gain 5 [StigmaWorkshopHandStep1] (once per turn)\n<style="highlight">[WhenUse] Final Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WinDuel] Lose 2 [Combustion] Count (once per turn)\n[EndSkillAll] Lose 5 [Combustion] Potency (once per turn)
   PL: [DuelCounter]\n[StartBattle] Zyskuje: [SupportProtect] 1 (1 raz na turę)\n[BeforeUse] Jeśli [StigmaWorkshopHandStep1] wynosi 30, uruchamia się jako ‘Brzask’ (1 raz na turę)\n[WhenUse] Zyskuje: [StigmaWorkshopHandStep1] 5 (1 raz na turę)\n<style="highlight">[WhenUse] Moc końcowa +1 za każde 4 punkty sumy efektów [Combustion] i [Vibration] celu (maks. 2)</style>\n[WinDuel] [Combustion] na sobie: licznik -2 (1 raz na turę)\n[EndSkillAll] [Combustion] na sobie: moc -5 (1 raz na turę)
282. [Obrona (ulepszenia 1,4) — nazwa] 아지랑이
   źródło: Skills_personality-12.json :: dataList[id=1121606].levelList[level=1].name ; dataList[id=1121606].levelList[level=4].name
   kontekst: grzech: Wrath · typ: obrona: kontra · moc bazowa: 4 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Heat Haze
   PL: Drżenie powietrza
283. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[SupportProtect] 전용 스킬\n[WhenUse] [StigmaWorkshopHandStep1] 5 얻음 (턴당 1회)\n[WhenUse] [Protection] 2 얻음 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121606].levelList[level=1].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [SupportProtect], [WhenUse], [StigmaWorkshopHandStep1], [Protection]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [Protection] = 보호 / Protection
   EN: [DuelCounter]\n[SupportProtect] exclusive Skill\n[WhenUse] Gain 5 [StigmaWorkshopHandStep1] (once per turn)\n[WhenUse] Gain 2 [Protection] (once per turn)
   PL: [DuelCounter]\nUmiejętność tylko dla efektu [SupportProtect]\n[WhenUse] Zyskuje: [StigmaWorkshopHandStep1] 5 (1 raz na turę)\n[WhenUse] Zyskuje: [Protection] 2 (1 raz na turę)
284. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Combustion] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121606].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1121606].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
285. [Obrona (ulepszenia 1,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121606].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1121606].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n[SupportProtect] 전용 스킬\n[WhenUse] [StigmaWorkshopHandStep1] 5 얻음 (턴당 1회)\n[WhenUse] [Protection] 2 얻음 (턴당 1회)\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] [StigmaWorkshopHandStep1]이 20 이상이거나, 이번 턴에 ‘새벽녘’ 스킬을 사용했다면, 이 스킬의 모든 코인이 [SuperCoin]이 됨</style>
   źródło: Skills_personality-12.json :: dataList[id=1121606].levelList[level=4].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [SupportProtect], [WhenUse], [StigmaWorkshopHandStep1], [Protection], [Combustion], [Vibration], [SuperCoin]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [SupportProtect] = 원호 방어 / Assist Defense; [WhenUse] = [사용시] / [On Use]; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [Protection] = 보호 / Protection; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [DuelCounter]\n[SupportProtect] exclusive Skill\n[WhenUse] Gain 5 [StigmaWorkshopHandStep1] (once per turn)\n[WhenUse] Gain 2 [Protection] (once per turn)\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)\n[WhenUse] At 20+ [StigmaWorkshopHandStep1], or if this unit used "Crack of Dawn" Skill this turn, convert all Coins in this Skill into [SuperCoin]s</style>
   PL: [DuelCounter]\nUmiejętność tylko dla efektu [SupportProtect]\n[WhenUse] Zyskuje: [StigmaWorkshopHandStep1] 5 (1 raz na turę)\n[WhenUse] Zyskuje: [Protection] 2 (1 raz na turę)\n<style="highlight">[WhenUse] Moc monety +1 za każde 6 punktów sumy efektów [Combustion] i [Vibration] celu (maks. 2)\n[WhenUse] Jeśli [StigmaWorkshopHandStep1] wynosi co najmniej 20 lub w tej turze padła umiejętność ‘Brzask’, wszystkie monety tej umiejętności to teraz [SuperCoin]</style>
287. [Pasywka bojowa (od ulepszenia 1) — nazwa] 새벽녘의 해결사
   źródło: Passives.json :: dataList[id=1121602].name
   limit: do 50 znaków
   EN: The Fixer at the Crack of Dawn
   PL: Fikser o brzasku
288. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 첫 등장 시 [StigmaWorkshopHandStep1] 0 얻음\n\n[Combustion] 피해로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음\n[Combustion] 효과로 받는 피해량 -50% (소수점 버림)\n- 체력이 50% 미만이면 효과가 강화되어, [Combustion] 효과로 받는 피해량 -75% (소수점 버림)
   źródło: Passives.json :: dataList[id=1121602].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [StigmaWorkshopHandStep1], [Combustion]
   znaczenie tagów: [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [Combustion] = 화상 / Burn
   EN: Upon entering the Encounter for the first time, gain 0 [StigmaWorkshopHandStep1]\n\nCannot be Staggered or fall below 1 HP due to [Combustion] damage\nTake -50% damage from [Combustion] effects (rounded down)\n- At less than 50% HP, take -75% damage from [Combustion] effects instead (rounded down)
   PL: Przy pierwszym pojawieniu się na etapie zyskuje: [StigmaWorkshopHandStep1] 0\n\nObrażenia od efektu [Combustion] nie powodują przełamania ani nie obniżają HP poniżej 1\nObrażenia otrzymywane od efektu [Combustion] -50% (z zaokrągleniem w dół)\n- Jeśli HP wynosi poniżej 50%, efekt się wzmacnia: obrażenia otrzymywane od efektu [Combustion] -75% (z zaokrągleniem w dół)
289. [Pasywka bojowa (od ulepszenia 1) — nazwa] 새벽 사무소
   źródło: Passives.json :: dataList[id=1121603].name
   limit: do 40 znaków
   EN: Dawn Office
   PL: Biuro Jutrzenka
290. [Pasywka bojowa (od ulepszenia 1) — opis] 스테이지 첫 등장 시, 자신을 포함한 전장에 있는 새벽 사무소[TabExplain] 소속 인격이 2명 이상이면, 모든 새벽 사무소[TabExplain] 소속 인격에게 해당 인원 수만큼 [DawnTeam] 부여\n\n새벽 사무소[TabExplain] 해결사 싱클레어가 전장에 있으면, 다음 효과 발동\n- 새벽 사무소[TabExplain] 해결사 싱클레어가 [DawnGregor] 얻음\n- 새벽 사무소[TabExplain] 대표 그레고르가 사망한 상태면, 턴 시작 시 새벽 사무소[TabExplain] 해결사 싱클레어가 보유한 [DawnGregor]가 [DawnGregorDying]로 변경됨\n- 턴 시작 시 새벽 사무소[TabExplain] 해결사 싱클레어의 체력이 50% 미만이면, [RunSinclair] 부여 (전투당 1회)
   źródło: Passives.json :: dataList[id=1121603].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain], [DawnTeam], [DawnGregor], [DawnGregorDying], [RunSinclair]
   znaczenie tagów: [DawnTeam] = 새벽 사무소 / Dawn Office; [DawnGregor] = 새벽에서 노을로 / From Dawnbreak to Sunset; [DawnGregorDying] = 타오르는 노을 / Blazing Sunset; [RunSinclair] = 도주 장치 / Escape Apparatus
   EN: Upon entering the Encounter for the first time, if there are 2+ allied Dawn Office[TabExplain] Identities (including this unit) on the field, apply [DawnTeam] Stack on all Dawn Office[TabExplain] Identities equal to the number of Dawn Office[TabExplain] Identities on the field\n\nIf Dawn Office[TabExplain] Fixer Sinclair is on the field, activate the following effects:\n- Dawn Office[TabExplain] Fixer Sinclair gains [DawnGregor]\n- Turn Start: If Dawn Office[TabExplain] Rep Gregor is defeated, convert [DawnGregor] on Dawn Office[TabExplain] Fixer Sinclair into [DawnGregorDying]\n- Turn Start: If Dawn Office[TabExplain] Fixer Sinclair has less than 50% HP, apply [RunSinclair] on that unit (once per Encounter)
   PL: Przy pierwszym pojawieniu się na etapie, jeśli na polu walki są co najmniej 2 Tożsamości Biura Jutrzenka[TabExplain] (wliczając tę), nakłada na wszystkie Tożsamości Biura Jutrzenka[TabExplain]: [DawnTeam] w liczbie równej ich liczbie\n\nJeśli Sinclair, Fikser Biura Jutrzenka[TabExplain], jest na polu walki, działa, co następuje\n- Sinclair, Fikser Biura Jutrzenka[TabExplain], zyskuje: [DawnGregor]\n- Jeśli Gregor, szef Biura Jutrzenka[TabExplain], nie żyje, na początku tury [DawnGregor] u Sinclaira, Fiksera Biura Jutrzenka[TabExplain], przechodzi w nowy efekt: [DawnGregorDying]\n- Jeśli na początku tury HP Sinclaira, Fiksera Biura Jutrzenka[TabExplain], wynosi poniżej 50%, nakłada: [RunSinclair] (1 raz na walkę)
291. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Wrath, posiadane 2× Sloth) — nazwa] 모르겐포이어[스티그마 공방]
   źródło: Passives.json :: dataList[id=1121601].name
   limit: do 50 znaków
   EN: Morgenfeuer [Stigma Workshop]
   PL: Morgenfeuer [Warsztat Stigma]
292. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Wrath, posiadane 2× Sloth) — opis] 자신 이외의 새벽 사무소[TabExplain] 소속 인격이 다음 조건 만족 시, 새벽 사무소[TabExplain] 대표 그레고르가 대상 적에게 ‘여명의 섬광’ 사용 (인격별 턴당 1회)\n- 기본 스킬 공격 종료 시 적중한 적이 흐트러졌을 때, 대상에게 사용\n(해당 스킬 공격 시작 전 이미 흐트러짐 상태였으면 발동하지 않음)\n- 새벽 사무소[TabExplain] 해결사 파우스트의 ‘사출’, ‘사출-정오’, ‘정오의 해체’ 또는 새벽 사무소[TabExplain] 해결사 싱클레어의 ‘낙인’, ‘타오르는 일격’ 공격 종료 시, 적중한 적에게 사용 (흐트러진 대상 우선)\n\n새벽 사무소[TabExplain] 해결사 싱클레어가 전장에 있으면, 새벽 사무소[TabExplain] 대표 그레고르가 사용하는 기본 스킬의 추가된 코인 적중 시 대상 적의 [Combustion] 위력만큼 분노 피해를 추가로 입힘 (최대 10, 턴당 최대 20)\n- [Combustion]이 발동한 것으로 취급
   źródło: Passives.json :: dataList[id=1121601].desc
   limit: do 1270 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain], [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: When other Dawn Office[TabExplain] Identities meet the following conditions, Dawn Office[TabExplain] Rep Gregor uses the "Flash of Sunup" Skill against the targeted enemy (once per turn per Identity)\n- At Base Skill Attack End: If the enemy that was hit is Staggered, use "Flash of Sunup" against said enemy\n(Does not activate if the said enemy was already Staggered Before Attack of the said Skill)\n- At Attack End of the following Skills, use "Flash of Sunup" on the enemy they hit (prioritizes Staggered targets):\n  · Dawn Office[TabExplain] Fixer Faust's "Eject", "Eject - High Noon[TabExplain]", and "Dismemberment at High Noon[TabExplain]"\n  · Dawn Office[TabExplain] Fixer Sinclair's "Stigmatize" and "Blazing[TabExplain] Strike"\n\nIf Dawn Office[TabExplain] Fixer Sinclair is on the field: On Hit using Coins added to Dawn Office[TabExplain] Rep Gregor's Base Skills, deal additional Wrath damage equal to [Combustion] on targeted enemy (max 10; max 20 per turn)\n- Counts as activating [Combustion]
   PL: Gdy inna Tożsamość Biura Jutrzenka[TabExplain] spełni poniższy warunek, Gregor, szef Biura Jutrzenka[TabExplain], używa umiejętności ‘Błysk świtu’ na wrogim celu (1 raz na turę na Tożsamość)\n- Jeśli po ataku umiejętnością podstawową trafiony wróg zostaje przełamany, używa jej na ten cel\n(nie aktywuje się, jeśli cel był przełamany jeszcze przed atakiem)\n- Po ataku umiejętnością ‘Wyrzut’, ‘Wyrzut - samo południe’ lub ‘Rozczłonkowanie w samo południe’ Faust, Fikserki Biura Jutrzenka[TabExplain], albo ‘Piętno’ lub ‘Płonący cios’ Sinclaira, Fiksera Biura Jutrzenka[TabExplain], używa jej na trafionego wroga (najpierw przełamane cele)\n\nJeśli Sinclair, Fikser Biura Jutrzenka[TabExplain], jest na polu walki, trafienie dodaną monetą umiejętności podstawowej Gregora, szefa Biura Jutrzenka[TabExplain], zadaje dodatkowe obrażenia typu Gniew równe mocy efektu [Combustion] celu (maks. 10, maks. 20 na turę)\n- Liczy się to jako wywołanie efektu [Combustion]
293. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Wrath, posiadane 2× Sloth) — podsumowanie] 조건 만족 시 화상 위력에 비례하여 분노 피해 입힘
   źródło: Passives.json :: dataList[id=1121601].summary
   limit: do 120 znaków
   EN: If conditions are met, deal Wrath damage based on Burn Potency
   PL: Po spełnieniu warunków zadaje obrażenia typu Gniew proporcjonalne do mocy Oparzenia
294. [Pasywka bojowa (od ulepszenia 2, posiadane 2× Wrath, posiadane 2× Sloth) — tekst klimatyczny] A+급의 공방 무기. 해결사로서 처음 일을 시작했을 때부터 연기전쟁과 그 이후까지. 새벽녘의 해결사의 손에서 휘둘러진 검. 새벽녘의 해결사가 실적을 쌓을 때마다 스티그마 공방의 유명세는 높아졌고, 그에 대한 보답으로 스티그마 공방에서 몇 번이고 그를 위해 이 검을 개량해 주었다. 쌓여온 관록과도 같이, 이 검 또한 단조되고 개선되어 왔다. 그렇게 한때 S급이라는 평가를 받았던 무기였지만, 새벽녘의 해결사가 일선에서 물러나 다음 세대를 가르치는 사이, 필연적으로 모르겐포이어의 열기는 식어가고, 날 끝은 무뎌져 갔다.
   źródło: Passives.json :: dataList[id=1121601].flavor
   limit: do 920 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An A+ class Workshop weapon that has remained a constant companion of its wielder, <i>the Fixer at the Crack of Dawn</i>, since his first days as a Fixer through the Smoke War and its fallout. Every contract successfully carried out by the Fixer added to Stigma Workshop's fame, and as a show of gratitude, they repeatedly upgraded and expanded the weapon's capabilities. Just as the Fixer's seasoned renown was built up over time, this blade, too, was forged, remade, and sharpened by the years. \nMorgenfeuer, once regarded as an S-class weapon, inevitably lost its fervor and edge in the twilight years of the Fixer at the Crack of Dawn as he withdrew from the front lines of the Fixer business in favor of teaching the next generation.
   PL: Broń warsztatowa klasy A+. Od pierwszych dni w fachu Fiksera, przez Wojnę Dymną i to, co po niej nastało. Miecz, którym władała ręka Fiksera o brzasku. Z każdym jego dokonaniem rosła sława Warsztatu Stigma, a ten w podzięce raz po raz udoskonalał dla niego to ostrze. Tak jak narastało doświadczenie, tak i miecz był przekuwany i ulepszany. Kiedyś uchodził za oręż klasy S, lecz gdy Fikser o brzasku zszedł z pierwszej linii, by uczyć następne pokolenie, żar Morgenfeuera nieuchronnie stygł, a jego ostrze tępiało.
295. [Pasywka bojowa (od ulepszenia 3, posiadane 2× Wrath, posiadane 2× Sloth) — nazwa] 모르겐포이어[스티그마 공방]
   źródło: Passives.json :: dataList[id=1121611].name
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Pasywka bojowa (od ulepszenia 3, posiadane 2× Wrath, posiadane 2× Sloth) — opis] 자신에게 [DawnLight]가 있을 때, 기본 공격 스킬 적중시 [StigmaWorkshopHandStep1] 2 얻음\n\n자신 이외의 새벽 사무소[TabExplain] 소속 인격이 다음 조건 만족 시, 새벽 사무소[TabExplain] 대표 그레고르가 대상 적에게 ‘여명의 섬광’ 사용 (인격별 턴당 1회)\n- 기본 스킬 공격 종료 시 적중한 적이 흐트러졌을 때, 대상에게 사용\n(해당 스킬 공격 시작 전 이미 흐트러짐 상태였으면 발동하지 않음)\n- 새벽 사무소[TabExplain] 해결사 파우스트의 ‘사출’, ‘사출-정오’, ‘정오의 해체’ 또는 새벽 사무소[TabExplain] 해결사 싱클레어의 ‘낙인’, ‘타오르는 일격’ 공격 종료 시, 적중한 적에게 사용 (흐트러진 대상 우선)\n\n새벽 사무소[TabExplain] 해결사 싱클레어가 전장에 있으면, 새벽 사무소[TabExplain] 대표 그레고르가 사용하는 기본 스킬의 추가된 코인 적중 시 대상 적의 [Combustion] 위력만큼 분노 피해를 추가로 입힘 (최대 10, 턴당 최대 20)\n- [Combustion]이 발동한 것으로 취급
   źródło: Passives.json :: dataList[id=1121611].desc
   limit: do 1390 znaków
   tokeny: zachowaj dokładnie: \n, [DawnLight], [StigmaWorkshopHandStep1], [TabExplain], [Combustion]
   znaczenie tagów: [DawnLight] = 새벽맞이 / Dawnherald; [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak; [Combustion] = 화상 / Burn
   EN: When this unit has [DawnLight], gain 2 [StigmaWorkshopHandStep1] On Hit using Base Attack Skills\n\nWhen other Dawn Office[TabExplain] Identities meet the following conditions, Dawn Office[TabExplain] Rep Gregor uses the "Flash of Sunup" Skill against the targeted enemy (once per turn per Identity)\n- At Base Skill Attack End: If the enemy that was hit is Staggered, use "Flash of Sunup" against said enemy\n(Does not activate if the said enemy was already Staggered Before Attack of the said Skill)\n- At Attack End of the following Skills, use "Flash of Sunup" on the enemy they hit (prioritizes Staggered targets):\n  · Dawn Office[TabExplain] Fixer Faust's "Eject", "Eject - High Noon[TabExplain]", and "Dismemberment at High Noon[TabExplain]"\n  · Dawn Office[TabExplain] Fixer Sinclair's "Stigmatize" and "Blazing[TabExplain] Strike"\n\nIf Dawn Office[TabExplain] Fixer Sinclair is on the field: On Hit using Coins added to Dawn Office[TabExplain] Rep Gregor's Base Skills, deal additional Wrath damage equal to [Combustion] on the targeted enemy (max 10; max 20 per turn)\n- Counts as activating [Combustion]
   PL: Mając efekt [DawnLight], przy trafieniu podstawową umiejętnością ataku zyskuje: [StigmaWorkshopHandStep1] 2\n\nGdy inna Tożsamość Biura Jutrzenka[TabExplain] spełni poniższy warunek, Gregor, szef Biura Jutrzenka[TabExplain], używa umiejętności ‘Błysk świtu’ na wrogim celu (1 raz na turę na Tożsamość)\n- Jeśli po ataku umiejętnością podstawową trafiony wróg zostaje przełamany, używa jej na ten cel\n(nie aktywuje się, jeśli cel był przełamany jeszcze przed atakiem)\n- Po ataku umiejętnością ‘Wyrzut’, ‘Wyrzut - samo południe’ lub ‘Rozczłonkowanie w samo południe’ Faust, Fikserki Biura Jutrzenka[TabExplain], albo ‘Piętno’ lub ‘Płonący cios’ Sinclaira, Fiksera Biura Jutrzenka[TabExplain], używa jej na trafionego wroga (najpierw przełamane cele)\n\nJeśli Sinclair, Fikser Biura Jutrzenka[TabExplain], jest na polu walki, trafienie dodaną monetą umiejętności podstawowej Gregora, szefa Biura Jutrzenka[TabExplain], zadaje dodatkowe obrażenia typu Gniew równe mocy efektu [Combustion] celu (maks. 10, maks. 20 na turę)\n- Liczy się to jako wywołanie efektu [Combustion]
297. [Pasywka bojowa (od ulepszenia 3, posiadane 2× Wrath, posiadane 2× Sloth) — podsumowanie] [StigmaWorkshopHandStep1] 얻음\n조건 만족 시 화상 위력에 비례하여 분노 피해 입힘
   źródło: Passives.json :: dataList[id=1121611].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n, [StigmaWorkshopHandStep1]
   znaczenie tagów: [StigmaWorkshopHandStep1] = 새벽불 / Light of Daybreak
   EN: Gain [StigmaWorkshopHandStep1]\nIf conditions are met, deal Wrath damage based on Burn Potency
   PL: Zyskuje: [StigmaWorkshopHandStep1]\nPo spełnieniu warunków zadaje obrażenia typu Gniew proporcjonalne do mocy Oparzenia
298. [Pasywka bojowa (od ulepszenia 3, posiadane 2× Wrath, posiadane 2× Sloth) — tekst klimatyczny] A+급의 공방 무기. 해결사로서 처음 일을 시작했을 때부터 연기전쟁과 그 이후까지. 새벽녘의 해결사의 손에서 휘둘러진 검. 새벽녘의 해결사가 실적을 쌓을 때마다 스티그마 공방의 유명세는 높아졌고, 그에 대한 보답으로 스티그마 공방에서 몇 번이고 그를 위해 이 검을 개량해 주었다. 쌓여온 관록과도 같이, 이 검 또한 단조되고 개선되어 왔다. 그렇게 한때 S급이라는 평가를 받았던 무기였지만, 새벽녘의 해결사가 일선에서 물러나 다음 세대를 가르치는 사이, 필연적으로 모르겐포이어의 열기는 식어가고, 날 끝은 무뎌져 갔다.
   źródło: Passives.json :: dataList[id=1121611].flavor
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
299. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Wrath) — nazwa] 스티그마 공방 의체
   źródło: Passives.json :: dataList[id=1121621].name
   limit: do 40 znaków
   EN: Stigma Workshop Prosthesis
   PL: Proteza Warsztatu Stigma
300. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Wrath) — opis] 현재 체력이 가장 많은 아군 1명이 [Combustion]이 있는 적에게 공격 적중 시, [Vibration] 2 부여 (턴당 1회)\n- 대상의 [Combustion]이 10 이상이면, 마지막 코인 적중 시 [VibrationExplosion]. [Vibration] 횟수 1 감소 (턴당 1회)
   źródło: Passives.json :: dataList[id=1121621].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Vibration], [VibrationExplosion]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: The ally who has the highest current HP inflicts 2 [Vibration] On Hit against enemies that have [Combustion] (once per turn)\n- If said enemy has 10+ [Combustion], trigger [VibrationExplosion] On final Coin Hit; then, reduce target's [Vibration] Count by 1 (once per turn)
   PL: Gdy 1 sojusznik o najwyższym aktualnym HP trafia atakiem wroga z efektem [Combustion], nakłada: [Vibration] 2 (1 raz na turę)\n- Jeśli [Combustion] celu wynosi co najmniej 10, przy trafieniu ostatnią monetą wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1 (1 raz na turę)
301. [Pasywka wsparcia (od ulepszenia 3, rezonans 3× Wrath) — tekst klimatyczny] 본래 날붙이만을 만드는 스티그마 공방에서 새벽녘의 해결사를 위해 특별히 제작해 준 의체. 스티그마 공방의 특성을 이해하지 못한 자가 사용한다면, 이 열기를 뿜는 팔은 착용자의 신체까지 녹일 것이다.
   źródło: Passives.json :: dataList[id=1121621].flavor
   limit: do 450 znaków
   EN: A prosthetic gear produced by Stigma Workshop—a Workshop normally specializing in bladed weaponry—designed specifically for the Fixer at the Crack of Dawn to use. Attempting to use this fiery equipment without understanding Stigma Workshop's precise quirks will be met with swift consequences: painful, flesh-melting burn marks seared into the user's body.
   PL: Proteza wykonana specjalnie dla Fiksera o brzasku przez Warsztat Stigma, który z reguły robi tylko broń białą. W rękach kogoś, kto nie rozumie specyfiki tego warsztatu, to ziejące żarem ramię stopi nawet ciało nosiciela.
302. [Kwestia głosowa [get_11216_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=get_11216_1].desc
   (powtórzenie elementu 54 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Kwestia głosowa [get_11216_1] (Identity Acquisition)] 오… 쌍화차인가? 오늘따라 차의 맛과 향이 진해서 좋구만. 이번에도 노른자는 한가운데에 잘 띄워놓았군, 그래?
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=get_11216_1].dlg
   limit: do 210 znaków
   EN: Ooh... Is that Ssanghwa-cha I smell? It's got a strong aroma and taste today, I like it. Look at that, the egg yolk's sitting right in the center again—very nice.
   PL: Och… ziołowa herbata? Dziś ma wyjątkowo mocny smak i aromat, to lubię. I żółtko znowu ładnie pływa na samym środku, co?
304. [Kwestia głosowa [lobby_morning_11216_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=lobby_morning_11216_1].desc
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Kwestia głosowa [lobby_morning_11216_1] (Morning Greeting)] 싱클레어 군, 아침부터 수고가 많아. 어제 의뢰가 좀 늦게 끝나서 늦게들 와도 된다고 했건만. 오, 파우스트 양. 천의 바늘 의뢰는… 마무리 잘 했나?
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=lobby_morning_11216_1].dlg
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Clocked in early this morning, eh, Sinclair? I thought I announced a late start today, what with yesterday's contract going late into the night and all.\nMorning, Frau Faust. Did the Thousand Needles contract wrap up all right?
   PL: Sinclair, chłopcze, od rana się napracujesz. Wczoraj zlecenie skończyło się późno, mówiłem, że możecie przyjść później.\nO, panno Faust. Zlecenie Tysiąc Igieł… dobrze poszło?
306. [Kwestia głosowa [lobby_noon_11216_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=lobby_noon_11216_1].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Kwestia głosowa [lobby_noon_11216_1] (Afternoon Greeting)] 자네들은 나가서 먹어. 나는 사무실에서 적당히 처리해도 되니까. 어. 다음 의뢰는 어떻게 할지 고민해봐야 하거든. 알지? 요새 이야기가 많잖아. 이 초대장.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=lobby_noon_11216_1].dlg
   limit: do 280 znaków
   EN: Feel free to grab lunch outside—I'll just scrounge something up here at the office. Hm? Yeah, I just need to go over the logistics of our next contract. Know what I'm talking about, right? It's about this invitation.
   PL: Idźcie zjeść na mieście. Ja coś przekąszę w biurze. No. Muszę się zastanowić, co z następnym zleceniem. Wiecie, prawda? Ostatnio dużo się o nim mówi. O tym zaproszeniu.
308. [Kwestia głosowa [lobby_night_11216_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=lobby_night_11216_1].desc
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Kwestia głosowa [lobby_night_11216_1] (Evening Greeting)] 아구… 이젠 의자에 오래 앉아있는 것도 힘들어 죽겄네. 나이를 먹어 놓으니 초저녁까지 일하면 허리가 터질 것 같단 말이지.\n파우스트 양, 자네도 적당히 해두고 가. 그 공명기 출처는 나도 알아볼 테니까. <color=#ffb1b4>저를 걱정하실 필요는 없습니다, 그레고르.</color> 아니… 자네가 가야 사무소 문을 잠그지…
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=lobby_night_11216_1].dlg
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: <color=#ffb1b4>, </color>, \n
   EN: <i>Ooooooof</i>... I can't even stay seated for long at my age. Days like this, stuck behind a desk, my back feels like it's about to give out by the time dinner rolls around.\nHow about you call it here and head home too, Frau Faust? I'll help you track down where that resonator came from.\n<color=#ffb1b4>You need not be concerned about me, Herr Gregor.</color>\n- No, I mean... I can't just lock the place up and head home with you still sitting here, can I?
   PL: Ojej… Już nawet długo usiedzieć na krześle to dla mnie męka. Na starość, jak popracuję do wieczora, to krzyż mi pęka.\nPanno Faust, ty też nie przesadzaj i wracaj do domu. Pochodzenie tego rezonatora sam sprawdzę. <color=#ffb1b4>Nie musi się pan o mnie martwić, Gregor.</color> Nie… po prostu jak nie wyjdziesz, to nie zamknę biura…
310. [Kwestia głosowa [smalltalk_11216_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=smalltalk_11216_1].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
311. [Kwestia głosowa [smalltalk_11216_1] (Chatter #1)] 음? 이 부고장? 아, 신경 쓸 것 없어. 그 녀석은 예전부터 늘 아니꼬왔으니까. 못난 친구지… 생각하는 방식이 항상 그렇게 단편적이어서야.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=smalltalk_11216_1].dlg
   limit: do 190 znaków
   EN: Hm? Oh, this obituary? Pay it no mind. I was never that fond of this "friend," anyway. Foolish old pal... Always saw things so one-dimensionally.
   PL: Hm? Ten nekrolog? Ach, nie przejmuj się. Ten typ zawsze działał mi na nerwy. Marny był z niego kolega… Zawsze myślał tak płytko.
312. [Kwestia głosowa [smalltalk_11216_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=smalltalk_11216_2].desc
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Kwestia głosowa [smalltalk_11216_2] (Chatter #2)] 나 때는… 이렇게 향긋한 쌍화차 냄새는 꿈도 꾸질 못했지. 모락모락 피어오르는 김 대신에 매캐한 연기만 가득했고, 나쁜 의미로만 사람 냄새가 한가득이었으니까.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=smalltalk_11216_2].dlg
   limit: do 300 znaków
   EN: During those days... The luxury of Ssanghwa-cha this fragrant, or steam this gentle, was beyond anything I could imagine. I only remember the stench of smoke that burned my eyes and throat... and the smell of <i>humans</i>—in a bad way.
   PL: Za moich czasów… o takim aromacie ziołowej herbaty można było tylko pomarzyć. Zamiast unoszącej się pary był tylko gryzący dym, a ludźmi pachniało, ale wyłącznie w złym sensie.
314. [Kwestia głosowa [smalltalk_11216_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=smalltalk_11216_3].desc
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Kwestia głosowa [smalltalk_11216_3] (Chatter #3)] 명예, 신분상승… 그런 것들만 너무 쫓진 않는게 좋아. 자네들. 잘 설명하지는 못하겠지만… 그렇게 점점 풍족해져가는 것들에 대한 생각을 하고 있자면, 불현듯 역겨운 기분이 들거든.\n아마 내가 기억하지 못해도… 몸이 경험적으로 떠올리고 있는 거겠지. 그런 것들이 차마 긍정적이지 못했음을.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=smalltalk_11216_3].dlg
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Honor, status... You two better not get too hung up on stuff like that. I can't quite put it into words, but the more I wonder about what keeps the City prosperous, a strange sense of dreadful nausea settles in. \nI don't remember every detail of what happened, or what I saw, but the body remembers what it experienced. Whatever I can't verbalize can't be linked to anything good, no sir.
   PL: Nie gońcie za bardzo za samą sławą i awansem, dzieciaki. Nie umiem tego dobrze wytłumaczyć… ale kiedy pomyślę o tym, czego mam coraz więcej, nagle robi mi się niedobrze.\nPewnie choć ja nie pamiętam… to ciało przypomina sobie z doświadczenia. Że to wszystko nie było niczym dobrym.
316. [Kwestia głosowa [smalltalk_11216_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=smalltalk_11216_4].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Kwestia głosowa [smalltalk_11216_4] (Post-Uptie Chat 1)] 네가 죽인 목숨들의 숫자를 헤아려 봐라… 그리고 자문해 봐. 정말 네 목숨이, 그 목숨들을 합한 값보다 값어치 있는지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=smalltalk_11216_4].dlg
   limit: do 180 znaków
   EN: Say, why don't you think about how many people you have killed so far... and ask yourself whether your life is worth more than theirs?
   PL: Policz życia, które odebrałeś… I zadaj sobie pytanie. Czy twoje życie naprawdę jest warte więcej niż one wszystkie razem?
318. [Kwestia głosowa [smalltalk_11216_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=smalltalk_11216_5].desc
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Kwestia głosowa [smalltalk_11216_5] (Post-Uptie Chat 2)] 나이를 주워 먹은 만큼… 경험은 몸 곳곳에 새겨져 있는 법이지. 흔히들 말하지 않나? 도시에선, 살아남아 있는 쪽이 강하다는 걸.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=smalltalk_11216_5].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An old body holds as much experience as it has aged. You know what they say, don't you?\n"It's not the strong who survive... it's the survivors who are strong."
   PL: Ile lat człowiek nazbierał… tyle doświadczeń wyryło mu się na całym ciele. Przecież się mówi, nie?\nŻe w Mieście silny jest ten, kto przeżył.
320. [Kwestia głosowa [neglect_11216_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=neglect_11216_1].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
321. [Kwestia głosowa [neglect_11216_1] (Idle)] 후우… 거 참, 이건 정말 특색급인데…
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=neglect_11216_1].dlg
   limit: do 120 znaków
   EN: *sip* *sigh* ... Man, that boy's a Color Fixer-level when it comes to brewing tea...
   PL: Uff… No, to już naprawdę klasa Barwnego Fiksera…
322. [Kwestia głosowa [gacksung_11216_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=gacksung_11216_1].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Kwestia głosowa [gacksung_11216_1] (Uptying)] …후. 그럼, 그렇게나 많은 죽음을 머금고 편하게 마무리 지을 수 있을 거라고 생각했나?\n이번엔 정말, 각오하는 게 좋을 거다. 애송이.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=gacksung_11216_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... *puff* Well, I hope you weren't looking forward to a peaceful end after imbruing your hands in so much blood.\nGird your loins, rookie. It's about to get real.
   PL: …Uff. No i co, myślałeś, że nałykawszy się tyle śmierci, spokojnie to sobie zakończysz?\nTym razem lepiej się przygotuj. Żółtodziobie.
324. [Kwestia głosowa [formation_11216_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=formation_11216_1].desc
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Kwestia głosowa [formation_11216_1] (Deployment)] 준비들 다 됐나?
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=formation_11216_1].dlg
   limit: do 120 znaków
   EN: Ready, team?
   PL: Wszyscy gotowi?
326. [Kwestia głosowa [battleentry_11216_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battleentry_11216_1].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [Kwestia głosowa [battleentry_11216_1] (Stage Entry)] 그럼, 입장해보지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battleentry_11216_1].dlg
   limit: do 120 znaków
   EN: Then let's enter.
   PL: No to wchodzimy.
328. [Kwestia głosowa [battle_select_11216_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_select_11216_1].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Kwestia głosowa [battle_select_11216_1] (Viewed in Battle)] 날 신경쓰는 것보단 자네 생각하는 게 좋을 걸. 제일 중요한 걸 놓쳐, 그러다.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_select_11216_1].dlg
   limit: do 140 znaków
   EN: Don't waste time worrying about me—focus inward. You wouldn't want to miss the things that really matter.
   PL: Zamiast przejmować się mną, lepiej pomyśl o sobie. Bo przegapisz to, co najważniejsze.
330. [Kwestia głosowa [battle_endcommand_11216_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_endcommand_11216_1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Kwestia głosowa [battle_endcommand_11216_1] (Commencing Attack)] 여명의 빛과 같이.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_endcommand_11216_1].dlg
   limit: do 120 znaków
   EN: Like the first light...
   PL: Jak światło brzasku.
332. [Kwestia głosowa [battle_enemy_break_11216_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_enemy_break_11216_1].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Kwestia głosowa [battle_enemy_break_11216_1] (Enemy Stagger)] 자네, 많이 지쳤군.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_enemy_break_11216_1].dlg
   limit: do 120 znaków
   EN: Hm, you must've gotten tired.
   PL: Bardzo się zmęczyłeś, co?
334. [Kwestia głosowa [battle_break_11216_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_break_11216_1].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [Kwestia głosowa [battle_break_11216_1] (Staggered)] 이런 건… 기합으로 버텨야지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_break_11216_1].dlg
   limit: do 120 znaków
   EN: Just gotta... power through it with a good <i>oomph</i>.
   PL: Takie coś… trzeba przetrzymać siłą ducha.
336. [Kwestia głosowa [battle_kill_11216_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_kill_11216_1].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Kwestia głosowa [battle_kill_11216_1] (Enemy Killed)] 이렇게들 허약해서야.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_kill_11216_1].dlg
   limit: do 120 znaków
   EN: What a feeble bunch.
   PL: Co za cherlaki.
338. [Kwestia głosowa [battle_dead_11216_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_dead_11216_1].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Kwestia głosowa [battle_dead_11216_1] (Death)] 모두와… 운명을 함께 할 필요는 없으… 니까.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_dead_11216_1].dlg
   limit: do 120 znaków
   EN: There's... no need for all of us... to share the same fate.
   PL: Nie trzeba… dzielić losu… ze wszystkimi.
340. [Kwestia głosowa [choice_success_p_11216_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=choice_success_p_11216_2].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Kwestia głosowa [choice_success_p_11216_2] (Check Passed)] 허, 젊은 친구가 이런 것도 못 해서야.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=choice_success_p_11216_2].dlg
   limit: do 120 znaków
   EN: Did you really need an old guy like me to do this for you, Kid?
   PL: Ha, młody człowiek, a nawet tego nie umie.
342. [Kwestia głosowa [choice_fail_n_11216_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=choice_fail_n_11216_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Kwestia głosowa [choice_fail_n_11216_1] (Check Failed)] 으음… 요새 물건은 왜 이렇게 어려운 거야?
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=choice_fail_n_11216_1].dlg
   limit: do 120 znaków
   EN: Uhm... Boy, I can never get the hang of all this new tech stuff.
   PL: Hmm… Czemu te dzisiejsze rzeczy są takie skomplikowane?
344. [Kwestia głosowa [battle_clear_11216_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_clear_11216_1].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Kwestia głosowa [battle_clear_11216_1] (Victory Cry)] 자네들의 용기에는 심심한 경의를 표하지. 검을 몇 번 맞부딪혀 봤으면 알았을 텐데… 그럼에도 끝까지 물러나지 않았으니.\n덕분에 우리 식구들도 상처와 함께 교훈을 얻었어.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_clear_11216_1].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I pay much respect to your courage—takes a lot to keep on fighting, especially after those first few clashes must've taught you how outclassed you were.\nThe wounds you've left on this little Office family have taught us a valuable lesson.
   PL: Wyrazy szacunku dla waszej odwagi. Po kilku starciach ostrzy powinniście byli zrozumieć… a mimo to nie cofnęliście się do końca.\nDzięki wam moi też dostali nauczkę razem z ranami.
346. [Kwestia głosowa [battle_clear_ex_11216_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_clear_ex_11216_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
347. [Kwestia głosowa [battle_clear_ex_11216_1] (Extra Conditions Fulfilled)] 오늘따라 상태들이 많이 안 좋았나…? 이 정도 의뢰일 줄 알았으면 고민할 필요도 없었겠군. <color=#ffb1b4>다른 이들의 책도 찾아둘까요?</color> 그래, 그래. 하는 김에 부수입도 챙기자고. 아, 츠바이 건 확실히 챙겨줘. 쏠쏠할 거거든.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_clear_ex_11216_1].dlg
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <color=#ffb1b4>, </color>, \n
   EN: Must've been a bad day for these fellas or something... I wouldn't have hesitated to take on this contract had I known it would be this easy.\n<color=#ffb1b4>Shall we secure the Books of other individuals while the opportunity permits?</color>\nSure, why not. Might as well make some extra cash while we're here. Ah, and do make sure to collect every last Zwei book. Those'll fetch a pretty penny.
   PL: Coś dziś byli nie w formie…? Gdybym wiedział, że to takie zlecenie, nie musiałbym się nawet zastanawiać.\n<color=#ffb1b4>Poszukać też ksiąg innych?</color> Tak, tak. Przy okazji zgarnijmy dodatkowy zarobek. Ach, tę od Zwei koniecznie weź. Sporo za nią dostaniemy.
348. [Kwestia głosowa [battle_defeat_11216_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_defeat_11216_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
349. [Kwestia głosowa [battle_defeat_11216_1] (Defeat Wail)] 언젠가… 끝에 가서 닿을 거라곤 생각했어. 여생에 미련은 없지. 걱정되는 건… 단지 저 젊은 것의 미래일 뿐…
   źródło: PersonalityVoiceDlg/Voice_Gregor_Dawn_11216.json :: dataList[id=battle_defeat_11216_1].dlg
   limit: do 160 znaków
   EN: I always knew... it would end this way. I've no attachment to life, but... I'm simply worried about the kid's future...
   PL: Myślałem… że kiedyś do tego końca dotrę. Nie żal mi tego, co zostało z życia. Martwi mnie tylko… przyszłość tego młodzika…

## [?] Perky Penguins Sinnerling — Gregor — 펭귄반 수감생
- ID Tożsamości: `400036` (plik: `Personalities-x1p1c1.json`)

350. [Karta Tożsamości — tytuł] 펭귄반 수감생
   źródło: Personalities-x1p1c1.json :: dataList[id=400036].title
   limit: do 40 znaków
   EN: Perky Penguins Sinnerling
   PL: Grzeszniczek z grupy Pingwinków
351. [Karta Tożsamości — nazwa] 그레고르
   źródło: Personalities-x1p1c1.json :: dataList[id=400036].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [Karta Tożsamości — nazwa z tytułem] 그레고르
   źródło: Personalities-x1p1c1.json :: dataList[id=400036].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Karta Tożsamości — opis] 그레고르의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400036].desc
   limit: do 120 znaków
   EN: Gregor's ??? Identity
   PL: Tożsamość nr ???: Gregor

## Kwestie testów Anomalii — Gregor: AbDlg_Gregor
- plik gry: `AbDlg_Gregor.json`

354. [Test Anomalii — 그레고르 (Gregor) — kwestia] 오, 이정도면 쉽게 끝내버릴 수 있겠는걸?
   źródło: AbDlg_Gregor.json :: dataList[id=1].dialog
   kontekst: warunek użycia w grze: (800101, VERY_HIGH), (800102, VERY_HIGH), (800104, VERY_HIGH), (800105, VERY_HIGH)
   limit: do 120 znaków
   EN: Oh, this shouldn’t be a big deal at all, huh?
   PL: O, to się da szybko załatwić, co?
355. [Test Anomalii — 그레고르 (Gregor) — kwestia] 살짝 귀찮아 보이기는 하는데... 할만은 해.
   źródło: AbDlg_Gregor.json :: dataList[id=2].dialog
   kontekst: warunek użycia w grze: (800101, HIGH), (800102, HIGH), (800104, HIGH), (800105, HIGH) 
   limit: do 120 znaków
   EN: Looks like a bit of a bother, but, eh… probably doable.
   PL: Trochę z tym zachodu… ale da się zrobić.
356. [Test Anomalii — 그레고르 (Gregor) — kwestia] 뭐... 귀찮긴 한데, 시키면 해야지.
   źródło: AbDlg_Gregor.json :: dataList[id=3].dialog
   kontekst: warunek użycia w grze: (800101, NORMAL), (800102, NORMAL), (800104, NORMAL), (800105, NORMAL)
   limit: do 120 znaków
   EN: Welp… Not really feeling it, but if you say so.
   PL: No… nie chce mi się, ale jak każesz, to trzeba.
357. [Test Anomalii — 그레고르 (Gregor) — kwestia] 명령이야? 부탁이라면, 다른 놈한테 하자고.
   źródło: AbDlg_Gregor.json :: dataList[id=4].dialog
   kontekst: warunek użycia w grze: (800101, LOW), (800102, LOW), (800104, LOW), (800105, LOW)
   limit: do 120 znaków
   EN: Is that an order? If you’re just asking, then I suggest someone else.
   PL: To rozkaz? Jeśli prośba, to poproś kogoś innego.
358. [Test Anomalii — 그레고르 (Gregor) — kwestia] ...너 같은 상관이 뒤통수에 총알이 박히곤 했지.
   źródło: AbDlg_Gregor.json :: dataList[id=5].dialog
   kontekst: warunek użycia w grze: (800101, VERY_LOW), (800102, VERY_LOW), (800104, VERY_LOW), (800105, VERY_LOW) 
   limit: do 120 znaków
   EN: …So you were the kind of boss to get fragged by their own men.
   PL: …Tacy przełożeni jak ty dostawali kulkę w potylicę.
359. [Test Anomalii — 그레고르 (Gregor) — kwestia] 흠, 운이 좋았네.
   źródło: AbDlg_Gregor.json :: dataList[id=6].dialog
   kontekst: warunek użycia w grze: (800101, SUCCESS), (800102, SUCCESS), (800104, SUCCESS), (800105, SUCCESS)
   limit: do 120 znaków
   EN: Hm, got lucky.
   PL: Hm, fart.
360. [Test Anomalii — 그레고르 (Gregor) — kwestia] 이럴 때도 있는거지. 한 대 필래?
   źródło: AbDlg_Gregor.json :: dataList[id=7].dialog
   kontekst: warunek użycia w grze: (800101, FAILURE), (800102, FAILURE), (800104, FAILURE), (800105, FAILURE)
   limit: do 120 znaków
   EN: Dumm gelaufen. Want a cig?
   PL: Bywa i tak. Zapalisz?
