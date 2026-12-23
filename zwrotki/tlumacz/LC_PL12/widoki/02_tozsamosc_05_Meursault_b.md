# Grzesznik #05: Meursault — Tożsamości, umiejętności, pasywki i głos (część b) — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Meursault** (뫼르소) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [000] The Prince of La Manchaland — Meursault — 라만차랜드 왕자
- ID Tożsamości: `10513` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 6 · HP bazowe: 88 · szybkość: 2–5 / 3–6 / 4–7 / 4–7
- odporności: Slash ×0,5 (Endured), Penetrate ×1 (Normal), Hit ×2 (Fatal) · słowa kluczowe: Bleed, Rupture

1. [Karta Tożsamości — tytuł] 라만차랜드\n왕자
   źródło: Personalities.json :: dataList[id=10513].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Prince of La Manchaland
   PL: Książę\nLa Manchalandu
2. [Karta Tożsamości — nazwa] 뫼르소
   źródło: Personalities.json :: dataList[id=10513].name
   limit: do 40 znaków
   EN: Meursault
   PL: Meursault
3. [Karta Tożsamości — nazwa z tytułem] 뫼르소
   źródło: Personalities.json :: dataList[id=10513].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 뫼르소의 열세번째 인격
   źródło: Personalities.json :: dataList[id=10513].desc
   limit: do 120 znaków
   EN: Meursault’s 13th Identity
   PL: Trzynasta Tożsamość Meursaulta
5. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 행진 지휘
   źródło: Skills_personality-05.json :: dataList[id=1051301].levelList[level=1].name ; dataList[id=1051301].levelList[level=2].name ; dataList[id=1051301].levelList[level=4].name
   kontekst: grzech: Envy · typ: Slash · moc bazowa: 2 · monety: 3 (+3)
   limit: do 40 znaków
   EN: March Conductor
   PL: Dyrygowanie marszem
6. [Umiejętność 1 (×3) (ulepszenie 1) — opis] [WhenUse] 자신과 최대 체력이 가장 낮은 아군 1명에게 [BloodDinner]을 최대 10 소모하여, [BloodDinner] 5당 [BloodArmorMeursault] 1 부여 (턴당 1회, 최댓값인 대상 제외)\n- <라만차랜드>소속, <혈귀>(상위 권속)인 아군에게 우선 부여\n- 부여한 아군이 <라만차랜드>소속이면, [BloodArmorMeursault] 1 추가 부여\n- [BloodDinner]을 소모하지 못했으면, [Laceration] 10 얻음
   źródło: Skills_personality-05.json :: dataList[id=1051301].levelList[level=1].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [BloodArmorMeursault], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] On self and 1 ally that has the lowest max HP: Consume up to 10 [BloodDinner] and apply 1 [BloodArmorMeursault] for every 5 [BloodDinner] this unit consumed (once per turn; excludes allies that have max Stack)\n- Prioritizes <La Manchaland> and <Bloodfiend>(Higher Kindred) allies\n- If the affected ally is from <La Manchaland>, this unit applies 1 additional [BloodArmorMeursault]\n- If this unit failed to consume [BloodDinner], gain 10 [Laceration]
   PL: [WhenUse] Na sobie i 1 sojuszniku z najniższym maks. HP: zużywa: [BloodDinner] (maks. 10); za każde 5 pkt efektu [BloodDinner] nakłada: [BloodArmorMeursault] 1 (1 raz na turę; z wyłączeniem celów o maks. wartości)\n- Pierwszeństwo mają sojusznicy należący do <La Manchalandu> i sojusznicy <Krwiopijcy> (wyżsi krewniacy)\n- Jeśli obdarowany sojusznik należy do <La Manchalandu>, nakłada dodatkowo: [BloodArmorMeursault] 1\n- Jeśli nie uda się zużyć efektu [BloodDinner], zyskuje: [Laceration] 10
7. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
8. [Umiejętność 1 (×3) (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
9. [Umiejętność 1 (×3) (ulepszenie 2) — opis] [WhenUse] 자신과 최대 체력이 가장 낮은 아군 1명에게 [BloodDinner]을 최대 10 소모하여, [BloodDinner] 5당 [BloodArmorMeursault] 1 부여 (턴당 1회, 최댓값인 대상 제외)\n- <라만차랜드>소속, <혈귀>(상위 권속)인 아군에게 우선 부여\n- 부여한 아군이 <라만차랜드>소속이면, [BloodArmorMeursault] 1 추가 부여\n- [BloodDinner]을 소모하지 못했으면, [Laceration] 10 얻음\n<style="highlight">[WhenUse] 대상의 [Laceration]이 4 이상이면 코인 위력 +1</style>
   źródło: Skills_personality-05.json :: dataList[id=1051301].levelList[level=2].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [BloodDinner], [BloodArmorMeursault], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] On self and 1 ally that has the lowest max HP: Consume up to 10 [BloodDinner] and apply 1 [BloodArmorMeursault] for every 5 [BloodDinner] this unit consumed (once per turn; excludes allies that have max Stack)\n- Prioritizes <La Manchaland> and <Bloodfiend>(Higher Kindred) allies\n- If the affected ally is from <La Manchaland>, this unit applies 1 additional [BloodArmorMeursault]\n- If this unit failed to consume [BloodDinner], gain 10 [Laceration]\n<style="highlight">[WhenUse] If target has 4+ [Laceration], Coin Power +1</style>
   PL: [WhenUse] Na sobie i 1 sojuszniku z najniższym maks. HP: zużywa: [BloodDinner] (maks. 10); za każde 5 pkt efektu [BloodDinner] nakłada: [BloodArmorMeursault] 1 (1 raz na turę; z wyłączeniem celów o maks. wartości)\n- Pierwszeństwo mają sojusznicy należący do <La Manchalandu> i sojusznicy <Krwiopijcy> (wyżsi krewniacy)\n- Jeśli obdarowany sojusznik należy do <La Manchalandu>, nakłada dodatkowo: [BloodArmorMeursault] 1\n- Jeśli nie uda się zużyć efektu [BloodDinner], zyskuje: [Laceration] 10\n<style="highlight">[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1</style>
10. [Umiejętność 1 (×3) (ulepszenia 2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051301].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1051301].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 1<style="highlight"></style>
11. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Laceration] 횟수 1 증가</style>
   źródło: Skills_personality-05.json :: dataList[id=1051301].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Laceration] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Laceration] (licznik +1)</style>
12. [Umiejętność 1 (×3) (ulepszenie 2) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051301].levelList[level=2].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1<style="highlight"></style>
13. [Umiejętność 1 (×3) (ulepszenie 4) — opis] [WhenUse] 자신과 최대 체력이 가장 낮은 아군 1명에게 [BloodDinner]을 최대 10 소모하여, [BloodDinner] 5당 [BloodArmorMeursault] 1 부여 (턴당 1회, 최댓값인 대상 제외)\n- <라만차랜드>소속, <혈귀>(상위 권속)인 아군에게 우선 부여\n- 부여한 아군이 <라만차랜드>소속이면, [BloodArmorMeursault] 1 추가 부여\n- [BloodDinner]을 소모하지 못했으면, [Laceration] 10 얻음\n[WhenUse] 대상의 [Laceration]이 4 이상이면 코인 위력 +1\n<style="highlight">[WhenUse] 대상의 [Laceration] 횟수가 3 이상이면 최종 위력 +1</style>
   źródło: Skills_personality-05.json :: dataList[id=1051301].levelList[level=4].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [BloodDinner], [BloodArmorMeursault], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] On self and 1 ally that has the lowest max HP: Consume up to 10 [BloodDinner] and apply 1 [BloodArmorMeursault] for every 5 [BloodDinner] this unit consumed (once per turn; excludes allies that have max Stack)\n- Prioritizes <La Manchaland> and <Bloodfiend>(Higher Kindred) allies\n- If the affected ally is from <La Manchaland>, this unit applies 1 additional [BloodArmorMeursault]\n- If this unit failed to consume [BloodDinner], gain 10 [Laceration]\n[WhenUse] If target has 4+ [Laceration], Coin Power +1\n<style="highlight">[WhenUse] If target has 3+ [Laceration] Count, Final Power +1</style>
   PL: [WhenUse] Na sobie i 1 sojuszniku z najniższym maks. HP: zużywa: [BloodDinner] (maks. 10); za każde 5 pkt efektu [BloodDinner] nakłada: [BloodArmorMeursault] 1 (1 raz na turę; z wyłączeniem celów o maks. wartości)\n- Pierwszeństwo mają sojusznicy należący do <La Manchalandu> i sojusznicy <Krwiopijcy> (wyżsi krewniacy)\n- Jeśli obdarowany sojusznik należy do <La Manchalandu>, nakłada dodatkowo: [BloodArmorMeursault] 1\n- Jeśli nie uda się zużyć efektu [BloodDinner], zyskuje: [Laceration] 10\n[WhenUse] Jeśli [Laceration] celu wynosi co najmniej 4: moc monety +1\n<style="highlight">[WhenUse] Jeśli [Laceration] celu ma licznik co najmniej 3: moc końcowa +1</style>
14. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051301].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)<style="highlight"></style>
15. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">2</style> 부여
   źródło: Skills_personality-05.json :: dataList[id=1051301].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] <style="highlight">2</style>
16. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 재건의 의무
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=1].name ; dataList[id=1051302].levelList[level=2].name ; dataList[id=1051302].levelList[level=4].name
   kontekst: grzech: Pride · typ: Slash · moc bazowa: 4 · monety: 2 (+6)
   limit: do 40 znaków
   EN: Responsibility to Rebuild
   PL: Obowiązek odbudowy
17. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 자신과 최대 체력이 가장 높은 아군 1명에게 [BloodDinner]을 최대 10 소모하여, [BloodDinner] 5당 [BloodArmorMeursault] 1 부여 (턴당 1회, 최댓값인 대상 제외)\n- <라만차랜드>소속, <혈귀>(상위 권속)인 아군에게 우선 부여\n- 부여한 아군이 <라만차랜드>소속이면, [BloodArmorMeursault] 1 추가 부여\n- [BloodDinner]을 소모하지 못했으면, [Laceration] 10 얻음
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=1].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [BloodDinner], [BloodArmorMeursault], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] On self and 1 ally that has the highest max HP: Consume up to 10 [BloodDinner] and apply 1 [BloodArmorMeursault] for every 5 [BloodDinner] this unit consumed (once per turn; excludes allies that have max Stack)\n- Prioritizes <La Manchaland> and <Bloodfiend>(Higher Kindred) allies\n- If the affected ally is from <La Manchaland>, this unit applies 1 additional [BloodArmorMeursault]\n- If this unit failed to consume [BloodDinner], gain 10 [Laceration]
   PL: [WhenUse] Na sobie i 1 sojuszniku z najwyższym maks. HP: zużywa: [BloodDinner] (maks. 10); za każde 5 pkt efektu [BloodDinner] nakłada: [BloodArmorMeursault] 1 (1 raz na turę; z wyłączeniem celów o maks. wartości)\n- Pierwszeństwo mają sojusznicy należący do <La Manchalandu> i sojusznicy <Krwiopijcy> (wyżsi krewniacy)\n- Jeśli obdarowany sojusznik należy do <La Manchalandu>, nakłada dodatkowo: [BloodArmorMeursault] 1\n- Jeśli nie uda się zużyć efektu [BloodDinner], zyskuje: [Laceration] 10
18. [Umiejętność 2 (×2) (ulepszenia 1–2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1051302].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +1)
19. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
20. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
21. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [WhenUse] 자신과 최대 체력이 가장 높은 아군 1명에게 [BloodDinner]을 최대 10 소모하여, [BloodDinner] 5당 [BloodArmorMeursault] 1 부여 (턴당 1회, 최댓값인 대상 제외)\n- <라만차랜드>소속, <혈귀>(상위 권속)인 아군에게 우선 부여\n- 부여한 아군이 <라만차랜드>소속이면, [BloodArmorMeursault] 1 추가 부여\n- [BloodDinner]을 소모하지 못했으면, [Laceration] 10 얻음\n<style="highlight">[WhenUse] 대상의 [Laceration] 4당 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [Laceration] 횟수가 3 이상이면, 최종 위력 +1</style>
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=2].desc
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [BloodDinner], [BloodArmorMeursault], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] On self and 1 ally that has the highest max HP: Consume up to 10 [BloodDinner] and apply 1 [BloodArmorMeursault] for every 5 [BloodDinner] this unit consumed (once per turn; excludes allies that have max Stack)\n- Prioritizes <La Manchaland> and <Bloodfiend>(Higher Kindred) allies\n- If the affected ally is from <La Manchaland>, this unit applies 1 additional [BloodArmorMeursault]\n- If this unit failed to consume [BloodDinner], gain 10 [Laceration]\n<style="highlight">[WhenUse] Coin Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] If target has 3+ [Laceration] Count, Final Power +1</style>
   PL: [WhenUse] Na sobie i 1 sojuszniku z najwyższym maks. HP: zużywa: [BloodDinner] (maks. 10); za każde 5 pkt efektu [BloodDinner] nakłada: [BloodArmorMeursault] 1 (1 raz na turę; z wyłączeniem celów o maks. wartości)\n- Pierwszeństwo mają sojusznicy należący do <La Manchalandu> i sojusznicy <Krwiopijcy> (wyżsi krewniacy)\n- Jeśli obdarowany sojusznik należy do <La Manchalandu>, nakłada dodatkowo: [BloodArmorMeursault] 1\n- Jeśli nie uda się zużyć efektu [BloodDinner], zyskuje: [Laceration] 10\n<style="highlight">[WhenUse] Moc monety +1 za każde 4 punkty efektu [Laceration] celu (maks. 2)\n[WhenUse] Jeśli [Laceration] celu ma licznik co najmniej 3: moc końcowa +1</style>
22. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">2</style> 부여
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=2].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
23. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] <style="highlight">2</style> 부여
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=2].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] <style="highlight">2</style>
24. [Umiejętność 2 (×2) (ulepszenie 4) — opis] [WhenUse] 자신과 최대 체력이 가장 높은 아군 1명에게 [BloodDinner]을 최대 10 소모하여, [BloodDinner] 5당 [BloodArmorMeursault] 1 부여 (턴당 1회, 최댓값인 대상 제외)\n- <라만차랜드>소속, <혈귀>(상위 권속)인 아군에게 우선 부여\n- 부여한 아군이 <라만차랜드>소속이면, [BloodArmorMeursault] 1 추가 부여\n- [BloodDinner]을 소모하지 못했으면, [Laceration] 10 얻음\n[WhenUse] 대상의 [Laceration] 4당 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [Laceration] 횟수 3<style="highlight">당 최종 위력 +1 (최대 2)</style>\n<style="highlight">[WhenUse] 자신의 [BloodArmorMeursault] 1당 피해량 +10% (최대 30%)</style>
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=4].desc
   limit: do 860 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [BloodDinner], [BloodArmorMeursault], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BloodDinner] = 혈찬 / Bloodfeast; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [Laceration] = 출혈 / Bleed
   EN: [WhenUse] On self and 1 ally that has the highest max HP: Consume up to 10 [BloodDinner] and apply 1 [BloodArmorMeursault] for every 5 [BloodDinner] this unit consumed (once per turn; excludes allies that have max Stack)\n- Prioritizes <La Manchaland> and <Bloodfiend>(Higher Kindred) allies\n- If the affected ally is from <La Manchaland>, this unit applies 1 additional [BloodArmorMeursault]\n- If this unit failed to consume [BloodDinner], gain 10 [Laceration]\n[WhenUse] Coin Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] <style="highlight">Final Power +1 for every 3 [Laceration] Count on target (max 2)</style>\n<style="highlight">[WhenUse] Deal +10% damage for every [BloodArmorMeursault] on self (max 30%)</style>
   PL: [WhenUse] Na sobie i 1 sojuszniku z najwyższym maks. HP: zużywa: [BloodDinner] (maks. 10); za każde 5 pkt efektu [BloodDinner] nakłada: [BloodArmorMeursault] 1 (1 raz na turę; z wyłączeniem celów o maks. wartości)\n- Pierwszeństwo mają sojusznicy należący do <La Manchalandu> i sojusznicy <Krwiopijcy> (wyżsi krewniacy)\n- Jeśli obdarowany sojusznik należy do <La Manchalandu>, nakłada dodatkowo: [BloodArmorMeursault] 1\n- Jeśli nie uda się zużyć efektu [BloodDinner], zyskuje: [Laceration] 10\n[WhenUse] Moc monety +1 za każde 4 punkty efektu [Laceration] celu (maks. 2)\n[WhenUse] Za każde 3 punkty licznika efektu [Laceration] celu<style="highlight">: moc końcowa +1 (maks. 2)</style>\n<style="highlight">[WhenUse] Obrażenia +10% za każdy punkt efektu [BloodArmorMeursault] na sobie (maks. 30%)</style>
25. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +<style="highlight">2</style>)
26. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 1, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Burst] 횟수 1 증가</style>
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Burst] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Burst] (licznik +1)</style>
27. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2<style="highlight"></style>
28. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Burst] 2<style="highlight"></style>
29. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 3 — opis] <style="highlight">[OnSucceedAttack] 다음 턴에 [ScarletTakeDamageUp] 1 부여 (턴당 2회)</style>
   źródło: Skills_personality-05.json :: dataList[id=1051302].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ScarletTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ScarletTakeDamageUp] = 색욕 취약 / Lust Fragility
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [ScarletTakeDamageUp] next turn (2 times per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada na następną turę: [ScarletTakeDamageUp] 1 (2 razy na turę)</style>
30. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 피를 굳히고, 나와 당신에게 두른다.
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=3].name ; dataList[id=1051303].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 4 · monety: 4 (+3)
   limit: do 60 znaków
   EN: Let us wear the coagulated mantle of blood.
   PL: Krew zakrzepnie i okryje mnie i ciebie.
31. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 이 스킬에서 적중 시, 입힌 체력 피해량의 40%만큼 체력 회복 (스킬당 최대 50)\n[BeforeUse] 자신의 [BloodArmorMeursault]가 5면, ‘오베르튜레’로 발동됨\n[WhenUse] 대상의 [Laceration] 6당 코인 위력 +1 (최대 2)\n[WhenUse] 자신과 아군 (최대 공명 수)명에게 [BloodArmorMeursault] 1 부여 (턴당 2회, 아군 최대 4명, <라만차랜드>, <혈귀>(상위 권속) 순서로 우선 적용, 최댓값인 대상 제외)\n[EndSkill] 대상이 사망한 경우, [BloodDinner] 20 추가 증가 (턴당 1회)
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=3].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeUse], [BloodArmorMeursault], [WhenUse], [Laceration], [EndSkill], [BloodDinner]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [BloodDinner] = 혈찬 / Bloodfeast
   EN: On Hit with this Skill: Heal 40% of the HP damage dealt (max 50 per Skill)\n[BeforeUse] At 5 [BloodArmorMeursault], activate "Ouvertüre" instead\n[WhenUse] Coin Power +1 for every 6 [Laceration] on target (max 2)\n[WhenUse] Apply 1 [BloodArmorMeursault] to self and (highest Reson.) allies (2 times per turn; up to 4 allies; prioritizes <La Manchaland> first, and <Bloodfiend>(Higher Kindreds) second; excludes allies that have max Stack)\n[EndSkill] If the target is defeated, increase [BloodDinner] by additional 20 (once per turn)
   PL: Trafienia tą umiejętnością: odzyskuje HP równe 40% zadanych obrażeń HP (maks. 50 na umiejętność)\n[BeforeUse] Jeśli [BloodArmorMeursault] na sobie wynosi 5, aktywuje się jako ‘Ouvertüre’\n[WhenUse] Moc monety +1 za każde 6 punktów efektu [Laceration] celu (maks. 2)\n[WhenUse] Nakłada na siebie i sojuszników (liczba: najwyższy rezonans): [BloodArmorMeursault] 1 (2 razy na turę; maks. 4 sojuszników; pierwszeństwo: <La Manchaland>, potem <Krwiopijca> (wyższy krewniak); z wyłączeniem celów o maks. wartości)\n[EndSkill] Jeśli cel umiera, [BloodDinner] rośnie o dodatkowe 20 (1 raz na turę)
32. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1051303].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1051303].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)
34. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1051303].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1051303].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 2 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 2
36. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1051303].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1051303].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
38. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [ParadeConcentration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=3].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ParadeConcentration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ParadeConcentration] = 라만차 퍼레이드 / La Mancha Parade
   EN: [OnSucceedAttack] Inflict 1 [ParadeConcentration]
   PL: [OnSucceedAttack] Nakłada: [ParadeConcentration] 1
39. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [ParadeConcentration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=3].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [ParadeConcentration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ParadeConcentration] = 라만차 퍼레이드 / La Mancha Parade
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [ParadeConcentration] next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [ParadeConcentration] 1
40. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 이 스킬에서 적중 시, 입힌 체력 피해량의 40%만큼 체력 회복 (스킬당 최대 <style="highlight">80</style>)\n[BeforeUse] 자신의 [BloodArmorMeursault]가 5면, ‘오베르튜레’로 발동됨\n[WhenUse] 대상의 [Laceration] 6당 코인 위력 +1 (최대 2)\n<style="highlight">[WhenUse] 대상의 [Laceration] 횟수 2당 피해량 +10% (최대 40%)</style>\n[WhenUse] 자신과 아군 (최대 공명 수)명에게 [BloodArmorMeursault] 1 부여 (턴당 2회, 아군 최대 4명, <라만차랜드>, <혈귀>(상위 권속) 순서로 우선 적용, 최댓값인 대상 제외)\n<style="highlight">- 색욕 공명이면, 최대 체력이 가장 낮은 아군 2명에게 [BloodArmorMeursault] 2 추가 부여</style>\n[EndSkill] 대상이 사망한 경우, [BloodDinner] 20 추가 증가 (턴당 1회)
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=4].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeUse], [BloodArmorMeursault], [WhenUse], [Laceration], [EndSkill], [BloodDinner]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [BloodDinner] = 혈찬 / Bloodfeast
   EN: On Hit with this Skill: Heal 40% of the HP damage dealt (max <style="highlight">80</style> per Skill)\n[BeforeUse] At 5 [BloodArmorMeursault], activate "Ouvertüre" instead\n[WhenUse] Coin Power +1 for every 6 [Laceration] on target (max 2)\n<style="highlight">[WhenUse] Deal +10% damage for every 2 [Laceration] Count on target (max 40%)</style>\n[WhenUse] Apply 1 [BloodArmorMeursault] to self and (highest Reson.) allies (2 times per turn; up to 4 allies; prioritizes <La Manchaland> first, and <Bloodfiend>(Higher Kindreds) second; excludes allies that have max Stack)\n<style="highlight">- If it was a Lust Reson., apply 2 [BloodArmorMeursault] to 2 allies that have the lowest max HP as well</style>\n[EndSkill] If the target is defeated, increase [BloodDinner] by additional 20 (once per turn)
   PL: Trafienia tą umiejętnością: odzyskuje HP równe 40% zadanych obrażeń HP (maks. <style="highlight">80</style> na umiejętność)\n[BeforeUse] Jeśli [BloodArmorMeursault] na sobie wynosi 5, aktywuje się jako ‘Ouvertüre’\n[WhenUse] Moc monety +1 za każde 6 punktów efektu [Laceration] celu (maks. 2)\n<style="highlight">[WhenUse] Obrażenia +10% za każde 2 punkty licznika efektu [Laceration] celu (maks. 40%)</style>\n[WhenUse] Nakłada na siebie i sojuszników (liczba: najwyższy rezonans): [BloodArmorMeursault] 1 (2 razy na turę; maks. 4 sojuszników; pierwszeństwo: <La Manchaland>, potem <Krwiopijca> (wyższy krewniak); z wyłączeniem celów o maks. wartości)\n<style="highlight">- Przy rezonansie Żądzy nakłada dodatkowo na 2 sojuszników z najniższym maks. HP: [BloodArmorMeursault] 2</style>\n[EndSkill] Jeśli cel umiera, [BloodDinner] rośnie o dodatkowe 20 (1 raz na turę)
41. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Laceration] 2 부여</style>
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnSucceedAttack] Inflict 2 [Laceration]</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Laceration] 2</style>
42. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] [ParadeConcentration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [ParadeConcentration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ParadeConcentration] = 라만차 퍼레이드 / La Mancha Parade
   EN: [OnSucceedAttack] Inflict 1 [ParadeConcentration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [ParadeConcentration] 1<style="highlight"></style>
43. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] 다음 턴에 [ParadeConcentration] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051303].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [ParadeConcentration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [ParadeConcentration] = 라만차 퍼레이드 / La Mancha Parade
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [ParadeConcentration] next turn<style="highlight"></style>
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę: [ParadeConcentration] 1<style="highlight"></style>
44. [Umiejętność 4 (×0) (ulepszenia 3–4) — nazwa] 오베르튜레
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].name ; dataList[id=1051305].levelList[level=4].name
   kontekst: grzech: Lust · typ: Slash · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Ouvertüre
   PL: Ouvertüre
45. [Umiejętność 4 (×0) (ulepszenie 3) — opis] 이 스킬에서 적중 시, 입힌 체력 피해량의 50%만큼 체력 회복 (스킬당 최대 85)\n[WhenUse] 메인 대상의 [Laceration] 3당 합 위력 +2 (최대 8)\n[WhenUse] 메인 대상의 [Laceration] 횟수 2당 피해량 +5% (최대 20%)\n[WhenUse] 본인을 제외한 아군 (최대 공명 수)명에게 [BloodArmorMeursault] 2 부여 (최대 4명, <라만차랜드>, <혈귀>(상위 권속) 순서로 우선 적용, 최댓값인 대상 제외)\n[EndSkill] 자신의 [BloodArmorMeursault] 전부 소모\n[EndSkill] 이 스킬로 공격 대상이 사망한 경우, 사망 인원 1명당 혈찬 10 추가 증가 (턴당 1회)
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].desc
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [BloodArmorMeursault], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [EndSkill] = [공격 종료시] / [Attack End]
   EN: On Hit with this Skill: Heal 50% of the HP damage dealt (max 85 per Skill)\n[WhenUse] Clash Power +2 for every 3 [Laceration] on the main target (max 8)\n[WhenUse] Deal +5% damage for every 2 [Laceration] Count on the main target (max 20%)\n[WhenUse] Apply 2 [BloodArmorMeursault] to (highest Reson.) other allies (max 4 allies; prioritizes <La Manchaland> first, and <Bloodfiend>(Higher Kindreds) second; excludes allies that have max Stack)\n[EndSkill] Consume all [BloodArmorMeursault] on self\n[EndSkill] If this Skill defeated a target, additionally increase Bloodfeast by 10 for every target defeated by this Skill (once per turn)
   PL: Trafienia tą umiejętnością: odzyskuje HP równe 50% zadanych obrażeń HP (maks. 85 na umiejętność)\n[WhenUse] Siła starcia +2 za każde 3 punkty efektu [Laceration] głównego celu (maks. 8)\n[WhenUse] Za każde 2 punkty licznika efektu [Laceration] głównego celu: obrażenia +5% (maks. 20%)\n[WhenUse] Nakłada na innych sojuszników (liczba: najwyższy rezonans): [BloodArmorMeursault] 2 (maks. 4; pierwszeństwo: <La Manchaland>, potem <Krwiopijca> (wyższy krewniak); z wyłączeniem celów o maks. wartości)\n[EndSkill] Zużywa cały efekt [BloodArmorMeursault] na sobie\n[EndSkill] Jeśli cele ataku tej umiejętności umierają, Krwawa Uczta rośnie o dodatkowe 10 za każdy taki cel (1 raz na turę)
46. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1051305].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
47. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1051305].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1051305].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1051305].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1051305].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 2
51. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1051305].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 1 [Burst]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] 1
52. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1051305].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Umiejętność 4 (×0) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [ParadeConcentration] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1051305].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ParadeConcentration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ParadeConcentration] = 라만차 퍼레이드 / La Mancha Parade
   EN: [OnSucceedAttack] Inflict 2 [ParadeConcentration]
   PL: [OnSucceedAttack] Nakłada: [ParadeConcentration] 2
54. [Umiejętność 4 (×0) (ulepszenie 3) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 이 스킬 피해로 대상을 흐트러짐, 부위 파괴, 처치했다면, 대상 1명당 다음 턴에 [BloodArmorMeursault] 1 얻음 (최대 3)
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].coinlist[#3].coindescs[#2].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [BloodArmorMeursault]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor
   EN: [UnBrokenCoinOnSucceedAttack] Gain 1 [BloodArmorMeursault] next turn for every target this Skill's damage Staggered, Part Broke, or defeated (max 3)
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli obrażenia tej umiejętności przełamią cel, zniszczą część lub zabiją, za każdy taki cel zyskuje na następną turę: [BloodArmorMeursault] 1 (maks. 3)
55. [Umiejętność 4 (×0) (ulepszenie 4) — opis] 이 스킬에서 적중 시, 입힌 체력 피해량의 50%만큼 체력 회복 (스킬당 최대 <style="highlight">100</style>)\n[WhenUse] 메인 대상의 [Laceration] 3당 합 위력 +2 (최대 8)\n[WhenUse] 메인 대상의 [Laceration] 횟수 2당 피해량 <style="highlight">+10% (최대 40%)</style>\n[WhenUse] 본인을 제외한 아군 (최대 공명 수)명에게 [BloodArmorMeursault] 2 부여 (최대 4명, <라만차랜드>, <혈귀>(상위 권속) 순서로 우선 적용, 최댓값인 대상 제외)\n<style="highlight">- 색욕 공명이면, [BloodArmorMeursault] 1 추가 부여</style>\n[EndSkill] 자신의 [BloodArmorMeursault] 전부 소모\n[EndSkill] 이 스킬로 공격 대상이 사망한 경우, 사망 인원 1명당 혈찬 10 추가 증가 (턴당 1회)
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=4].desc
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Laceration], [BloodArmorMeursault], [EndSkill]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [EndSkill] = [공격 종료시] / [Attack End]
   EN: On Hit with this Skill: Heal 50% of the HP damage dealt (max <style="highlight">100</style> per Skill)\n[WhenUse] Clash Power +2 for every 3 [Laceration] on the main target (max 8)\n[WhenUse] Deal +<style="highlight">10</style>% damage for every 2 [Laceration] Count on the main target (max <style="highlight">40</style>%)\n[WhenUse] Apply 2 [BloodArmorMeursault] to (highest Reson.) other allies (max 4 allies; prioritizes <La Manchaland> first, and <Bloodfiend>(Higher Kindreds) second; excludes allies that have max Stack)\n<style="highlight">- If it was a Lust Reson., apply 1 additional [BloodArmorMeursault]</style>\n[EndSkill] Consume all [BloodArmorMeursault] on self\n[EndSkill] If this Skill defeated a target, additionally increase Bloodfeast by 10 for every target defeated by this Skill (once per turn)
   PL: Trafienia tą umiejętnością: odzyskuje HP równe 50% zadanych obrażeń HP (maks. <style="highlight">100</style> na umiejętność)\n[WhenUse] Siła starcia +2 za każde 3 punkty efektu [Laceration] głównego celu (maks. 8)\n[WhenUse] Za każde 2 punkty licznika efektu [Laceration] głównego celu: obrażenia <style="highlight">+10% (maks. 40%)</style>\n[WhenUse] Nakłada na innych sojuszników (liczba: najwyższy rezonans): [BloodArmorMeursault] 2 (maks. 4; pierwszeństwo: <La Manchaland>, potem <Krwiopijca> (wyższy krewniak); z wyłączeniem celów o maks. wartości)\n<style="highlight">- Przy rezonansie Żądzy nakłada dodatkowo: [BloodArmorMeursault] 1</style>\n[EndSkill] Zużywa cały efekt [BloodArmorMeursault] na sobie\n[EndSkill] Jeśli cele ataku tej umiejętności umierają, Krwawa Uczta rośnie o dodatkowe 10 za każdy taki cel (1 raz na turę)
56. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 4, efekt 3 — opis] <style="highlight">- 자신의 [FocusOnActing]이 2 이상이면, 공격 대상 중 1명에게 [ParadeConcentration] 2 추가 부여 (턴당 1회)</style>
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=4].coinlist[#3].coindescs[#2].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [FocusOnActing], [ParadeConcentration]
   znaczenie tagów: [FocusOnActing] = 연기 집중 / Focused Performance; [ParadeConcentration] = 라만차 퍼레이드 / La Mancha Parade
   EN: <style="highlight">- At 2+ [FocusOnActing], also inflict 2 [ParadeConcentration] to 1 of the targets (once per turn)</style>
   PL: <style="highlight">- Jeśli [FocusOnActing] na sobie wynosi co najmniej 2, nakłada dodatkowo na 1 z celów ataku: [ParadeConcentration] 2 (1 raz na turę)</style>
57. [Umiejętność 4 (×0) (ulepszenie 4) — moneta 4, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] 이 스킬 피해로 대상을 흐트러짐, 부위 파괴, 처치했다면, 대상 1명당 다음 턴에 [BloodArmorMeursault] 1 얻음 (최대 3)<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [UnBrokenCoinOnSucceedAttack], [BloodArmorMeursault]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor
   EN: [UnBrokenCoinOnSucceedAttack] Gain 1 [BloodArmorMeursault] next turn for every target this Skill's damage Staggered, Part Broke, or defeated (max 3)<style="highlight"></style>
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli obrażenia tej umiejętności przełamią cel, zniszczą część lub zabiją, za każdy taki cel zyskuje na następną turę: [BloodArmorMeursault] 1 (maks. 3)<style="highlight"></style>
58. [Obrona (ulepszenia 1,4) — nazwa] 피 굳히기
   źródło: Skills_personality-05.json :: dataList[id=1051304].levelList[level=1].name ; dataList[id=1051304].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: kontra · moc bazowa: 5 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Coagulation
   PL: Krzepnięcie krwi
59. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n[WinDuel] [BloodArmorMeursault] 1 얻음 (턴당 2회)
   źródło: Skills_personality-05.json :: dataList[id=1051304].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WinDuel], [BloodArmorMeursault]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WinDuel] = [합 승리시] / [Clash Win]; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor
   EN: [DuelCounter]\n[WinDuel] Gain 1 [BloodArmorMeursault] (2 times per turn)
   PL: [DuelCounter]\n[WinDuel] Zyskuje: [BloodArmorMeursault] 1 (2 razy na turę)
60. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051304].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1051304].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n<style="highlight">[WhenUse] 본인을 포함한 아군 2명에게 [Laceration] 5 부여하고 1회 발동, [Laceration] 횟수 1 감소. (턴당 1회, [BloodArmorMeursault]를 가장 많이 보유한 아군 우선 적용, 상위 권속 제외, 이 피해로 체력이 1 미만으로 감소하지 않음)</style>\n[WinDuel] [BloodArmorMeursault] 1 얻음 (턴당 2회)
   źródło: Skills_personality-05.json :: dataList[id=1051304].levelList[level=4].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [WhenUse], [Laceration], [BloodArmorMeursault], [WinDuel]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [DuelCounter]\n<style="highlight">[WhenUse] To 2 allies, including this unit, apply 5 [Laceration] and activate it once; then, reduce their [Laceration] Count by 1 (once per turn; prioritizes allies that have the most [BloodArmorMeursault]; does not activate for Higher Kindreds; this damage does not reduce the allies' HP below 1)</style>\n[WinDuel] Gain 1 [BloodArmorMeursault] (2 times per turn)
   PL: [DuelCounter]\n<style="highlight">[WhenUse] Nakłada na 2 sojuszników, w tym na siebie: [Laceration] 5 i wywołuje ten efekt 1 raz, po czym [Laceration]: licznik -1. (1 raz na turę; pierwszeństwo mają sojusznicy z najwyższym efektem [BloodArmorMeursault]; z wyłączeniem wyższych krewniaków; obrażenia te nie obniżają HP poniżej 1)</style>\n[WinDuel] Zyskuje: [BloodArmorMeursault] 1 (2 razy na turę)
62. [Obrona (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Laceration] 1 부여</style>
   źródło: Skills_personality-05.json :: dataList[id=1051304].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [Laceration]</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Laceration] 1</style>
63. [Pasywka bojowa (od ulepszenia 1) — nazwa] 혈찬
   źródło: Passives.json :: dataList[id=1051302].name
   limit: do 40 znaków
   EN: Bloodfeast
   PL: Krwawa uczta
64. [Pasywka bojowa (od ulepszenia 1) — opis] 이 캐릭터가 전투에 등장해 있거나, 등장할 리스트에 포함되어 있으면, 1턴부터 모든 캐릭터가 받은 [Laceration] 피해만큼 [BloodDinner]이 증가함.\n이 캐릭터가 전투에 등장할 때 전장에 흩뿌려진 잠재된 피가 더욱 드러난다.
   źródło: Passives.json :: dataList[id=1051302].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [BloodDinner]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast
   EN: If this unit is on field, or is one of the units that can appear on this Stage, increase [BloodDinner] value by the amount of [Laceration] damage collectively received by every unit. \nWhen this unit enters the field, the sleeping blood drenching the battlefield will rise above the surface.
   PL: Jeśli ta postać bierze udział w walce lub jest na liście do wystawienia, od 1. tury [BloodDinner] rośnie o obrażenia, które wszystkie postacie otrzymują od efektu [Laceration].\nGdy ta postać pojawia się w walce, utajona krew rozproszona po polu bitwy ujawnia się jeszcze wyraźniej.
65. [Pasywka bojowa (od ulepszenia 1) — nazwa] 왕자였던 자가 해야하는 일
   źródło: Passives.json :: dataList[id=1051303].name
   limit: do 50 znaków
   EN: Responsibility of a Former Prince
   PL: Obowiązek byłego księcia
66. [Pasywka bojowa (od ulepszenia 1) — opis] 턴 시작 시 [BloodArmorMeursault]가 최대인 라만차랜드 소속 인격에게 아래 효과 적용\n· [FocusOnActing] 1 얻음\n· 피해로 인한 흐트러짐 상태일 때, 흐트러짐 해제하고 [BloodArmorMeursault] 전부 소모 (스테이지 및 인격당 1회, 강제 흐트러짐 제외)\n\n전투 인원에 라만차랜드 공주 로쟈가 있다면, 라만차랜드 공주 로쟈와 라만차랜드 왕자 뫼르소의 스킬 3 피해량 +15% (강화 스킬 포함)
   źródło: Passives.json :: dataList[id=1051303].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n, [BloodArmorMeursault], [FocusOnActing]
   znaczenie tagów: [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [FocusOnActing] = 연기 집중 / Focused Performance
   EN: Turn Start: The following effects activate for La Manchaland Identities that have max [BloodArmorMeursault] Stack\n· Gain 1 [FocusOnActing]\n· When Staggered due to damage, recover from Stagger; then, consume all [BloodArmorMeursault] on self (once per Stage per Identity; excluding forced Staggers)\n\nIf The Princess of La Manchaland Rodion is on the field, she and The Prince of La Manchaland Meursault both deal +15% damage using their Skill 3 (including Empowered Skills)
   PL: Na początku tury dla Tożsamości z La Manchalandu z maksymalnym efektem [BloodArmorMeursault] działa:\n· Zyskuje: [FocusOnActing] 1\n· W stanie przełamania od obrażeń: wychodzi z przełamania i zużywa cały efekt [BloodArmorMeursault] (1 raz na etap i Tożsamość; nie dotyczy przełamania wymuszonego)\n\nJeśli w składzie walczy Rodion, Księżniczka La Manchalandu, obrażenia Umiejętności 3 Rodion, Księżniczki La Manchalandu, i Meursaulta, Księcia La Manchalandu, +15% (także umiejętności wzmocnionych)
67. [Pasywka bojowa (od ulepszenia 1) — podsumowanie] 뫼르소와 로쟈의 스킬 3 피해량 +15%
   źródło: Passives.json :: dataList[id=1051303].summary
   limit: do 120 znaków
   EN: Meursault & Rodion deal +15% damage with their Skill 3
   PL: Obrażenia Umiejętności 3 Meursaulta i Rodion +15%
68. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Lust, posiadane 3× Pride) — nazwa] ‘피를 두르고, 가면을 쓰고, 피가 명하는 대로’
   źródło: Passives.json :: dataList[id=1051301].name
   limit: do 60 znaków
   EN: 'Bloodied, Masked, and as Blood Commands'
   PL: ‘Okryci krwią, w maskach, jak krew rozkaże’
69. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Lust, posiadane 3× Pride) — opis] 전투 시작 시 자신에게 [BloodArmorMeursault]가 있으면, 수치에 따라 아래 효과를 얻음\n- 3 ~ : [AttackUp] 1, [DefenseUp] 1\n- 4 ~ : 다음 턴에 [Agility] 1\n\n[Laceration]을 보유한 적에게 공격 적중 시 자신의 체력이 30% 미만이면, 자신의 최대 체력의 30%만큼 체력 회복 (전투당 1회, 소수점 버림)
   źródło: Passives.json :: dataList[id=1051301].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [BloodArmorMeursault], [AttackUp], [DefenseUp], [Agility], [Laceration]
   znaczenie tagów: [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [Agility] = 신속 / Haste; [Laceration] = 출혈 / Bleed
   EN: Combat Start: if this unit has [BloodArmorMeursault], gain the following effects based on Stack:\n- At 3+ Stack: gain 1 [AttackUp] and 1 [DefenseUp]\n- At 4+ Stack: gain 1 [Agility] next turn\n\nOn Hit against enemies that have [Laceration]: if this unit has less than 30% HP, heal 30% HP (once per Encounter; rounded down)
   PL: Jeśli na początku walki ma efekt [BloodArmorMeursault], zależnie od jego wartości zyskuje:\n- od 3: [AttackUp] 1, [DefenseUp] 1\n- od 4: na następną turę: [Agility] 1\n\nPrzy trafieniu wroga z efektem [Laceration], jeśli własne HP wynosi poniżej 30%, odzyskuje HP równe 30% maks. HP (1 raz na walkę, z zaokrągleniem w dół)
70. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Lust, posiadane 3× Pride) — podsumowanie] 조건 만족 시, 자신의 최대 체력의 30%만큼 체력 회복
   źródło: Passives.json :: dataList[id=1051301].summary
   limit: do 120 znaków
   EN: If conditions are met, heal 30% HP
   PL: Po spełnieniu warunku odzyskuje HP równe 30% maks. HP
71. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Lust, posiadane 3× Pride) — nazwa] ‘피를 두르고, 가면을 쓰고, 피가 명하는 대로’
   źródło: Passives.json :: dataList[id=1051311].name
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Lust, posiadane 3× Pride) — opis] 전투 시작 시 자신에게 [BloodArmorMeursault]가 있으면, 수치에 따라 아래 효과를 얻음\n- 3 ~ : [AttackUp] <style="highlight">2</style>, [DefenseUp] <style="highlight">2</style>\n- 4 ~ : 다음 턴에 [Agility] <style="highlight">2</style>\n\n<style="highlight">전투 시작 시 자신에게 [FocusOnActing]이 있으면, 적에게 공격 적중 시 [ParadeConcentration] 1 부여 (턴당 2회, E.G.O 스킬 포함)</style>\n\n[Laceration]을 보유한 적에게 공격 적중 시 자신의 체력이 30% 미만이면, 자신의 최대 체력의 30%만큼 체력 회복 (전투당 1회, 소수점 버림)
   źródło: Passives.json :: dataList[id=1051311].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BloodArmorMeursault], [AttackUp], [DefenseUp], [Agility], [FocusOnActing], [ParadeConcentration], [Laceration]
   znaczenie tagów: [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [Agility] = 신속 / Haste; [FocusOnActing] = 연기 집중 / Focused Performance; [ParadeConcentration] = 라만차 퍼레이드 / La Mancha Parade; [Laceration] = 출혈 / Bleed
   EN: Combat Start: if this unit has [BloodArmorMeursault], gain the following effects based on Stack:\n- At 3+ Stack: gain <style="highlight">2</style> [AttackUp] and <style="highlight">2</style> [DefenseUp]\n- At 4+ Stack: gain <style="highlight">2</style> [Agility] next turn\n\n<style="highlight">Combat Start: if this unit has [FocusOnActing], inflict 1 [ParadeConcentration] On Hit against enemies (2 times per turn; including E.G.O Skills)</style>\n\nOn Hit against enemies that have [Laceration]: if this unit has less than 30% HP, heal 30% HP (once per Encounter; rounded down)
   PL: Jeśli na początku walki ma efekt [BloodArmorMeursault], zależnie od jego wartości zyskuje:\n- od 3: [AttackUp] <style="highlight">2</style>, [DefenseUp] <style="highlight">2</style>\n- od 4: na następną turę: [Agility] <style="highlight">2</style>\n\n<style="highlight">Jeśli na początku walki ma efekt [FocusOnActing], przy trafieniu wroga nakłada: [ParadeConcentration] 1 (2 razy na turę, także umiejętności E.G.O)</style>\n\nPrzy trafieniu wroga z efektem [Laceration], jeśli własne HP wynosi poniżej 30%, odzyskuje HP równe 30% maks. HP (1 raz na walkę, z zaokrągleniem w dół)
73. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Lust, posiadane 3× Pride) — podsumowanie] 조건 만족 시, [ParadeConcentration] 1 부여\n조건 만족 시, 자신의 최대 체력의 30%만큼 체력 회복
   źródło: Passives.json :: dataList[id=1051311].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [ParadeConcentration]
   znaczenie tagów: [ParadeConcentration] = 라만차 퍼레이드 / La Mancha Parade
   EN: If conditions are met: inflict 1 [ParadeConcentration]\nIf conditions are met: heal 30% HP
   PL: Po spełnieniu warunku nakłada: [ParadeConcentration] 1\nPo spełnieniu warunku odzyskuje HP równe 30% maks. HP
74. [Pasywka wsparcia (od ulepszenia 3, rezonans 5× Lust) — nazwa] 잔이 넘치도록
   źródło: Passives.json :: dataList[id=1051321].name
   limit: do 40 znaków
   EN: Flood the Chalice
   PL: Aż kielich się przeleje
75. [Pasywka wsparcia (od ulepszenia 3, rezonans 5× Lust) — opis] 해당 턴 동안 [BloodDinner]이 생성될 때 1.5배로 생성됨 (전투당 2회, 소수점 버림)
   źródło: Passives.json :: dataList[id=1051321].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [BloodDinner]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast
   EN: For the turn, multiply the amount of [BloodDinner] generated by 1.5 (2 times per Encounter; rounded down)
   PL: W tej turze [BloodDinner] powstaje w ilości 1,5 raza większej (2 razy na walkę, z zaokrągleniem w dół)
76. [Kwestia głosowa [get_10513_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=get_10513_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
77. [Kwestia głosowa [get_10513_1] (Identity Acquisition)] 패퇴한 왕국에 왕자가 있을 자리는 없으니. …이제는 직접 왕이 되어 나라를 이끌어야만 하겠지.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=get_10513_1].dlg
   limit: do 150 znaków
   EN: A defeated kingdom has no place for a Prince... Thus, he must rise to the occasion and crown himself its monarch.
   PL: W pokonanym królestwie nie ma miejsca dla księcia. …Teraz trzeba samemu zostać królem i poprowadzić kraj.
78. [Kwestia głosowa [lobby_morning_10513_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=lobby_morning_10513_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
79. [Kwestia głosowa [lobby_morning_10513_1] (Morning Greeting)] 좁아터진 이 궁전에도 꼬박꼬박 아침 알현을 오는건 충정을 치하할만한 일이군. 새로운 가족을 건설해나가기 위한 지속적인 협조를 부탁하지.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=lobby_morning_10513_1].dlg
   limit: do 250 znaków
   EN: Dedicating your mornings to be in the King's audience is, indeed, a most commendable demonstration of fealty. I shall trust in your continued support in this effort to build our new Family.
   PL: Że co rano stawiasz się na audiencję nawet w tym ciasnym pałacu, to wierność godna pochwały. Liczę na twoją dalszą współpracę przy budowie nowej Rodziny.
80. [Kwestia głosowa [lobby_noon_10513_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=lobby_noon_10513_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
81. [Kwestia głosowa [lobby_noon_10513_1] (Afternoon Greeting)] 정오… P사행 열차의 승객들이 탑승하는 시간인가. 도착하면… 거스를 수 없는 피의 압박을 느끼겠군. 제3권속이 되어버린 내게 주어진 가족 재건의 의무가.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=lobby_noon_10513_1].dlg
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Noon... passengers bound for P Corp. will be boarding soon. And when they do, this sanguine pressure, the responsibility to rebuild the Family will doubtless become unbearable.\nThe responsibility bestowed upon me... as the new Third Kindred.
   PL: Południe… pora, gdy wsiadają pasażerowie pociągu do P Corp. Gdy przybędą… poczuję nieodparty nacisk krwi.\nObowiązek odbudowy Rodziny, nałożony na mnie, odkąd zostałem Trzecim krewniakiem.
82. [Kwestia głosowa [lobby_night_10513_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=lobby_night_10513_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
83. [Kwestia głosowa [lobby_night_10513_1] (Evening Greeting)] 이 왕국에는 밤이 찾아오지 않는다. …하지만 본능적으로 알 수 있군. 지금이 퍼레이드가 펼쳐지던 그 시간이라는 것을.\n입꼬리가 꿈틀거린다… 나는, 웃어야만… 해.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=lobby_night_10513_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Night does not descend upon this kingdom. But... I know by instinct that now is the hour of the Parade.\nThe corners of my lips are... twitching... I have to... smile.
   PL: Do tego królestwa noc nie przychodzi. …Ale instynktownie wiem, że to ta godzina, gdy odbywała się parada.\nKąciki ust drgają… muszę… się uśmiechać.
84. [Kwestia głosowa [smalltalk_10513_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=smalltalk_10513_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
85. [Kwestia głosowa [smalltalk_10513_1] (Chatter #1)] 어머님께서는 퍼레이드가 끝나지 않을 것이라고 하셨다…\n아직 끝나지 않은 이 행진 속 배역을… 성공적으로 완수해야할 뿐.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=smalltalk_10513_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Maman... has expressed that the Parade has no end...\nAll I have to do is... complete my role within this continuing procession.
   PL: Matka mówiła, że parada się nie skończy…\nMuszę tylko z powodzeniem wypełnić swoją rolę w tym marszu, który jeszcze trwa.
86. [Kwestia głosowa [smalltalk_10513_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=smalltalk_10513_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
87. [Kwestia głosowa [smalltalk_10513_2] (Chatter #2)] 첫 한 달은 천천히 식사하도록. 피주머니도 하루에 하나 이상을 만들지 마라. 저들끼리 지쳐 기어코 싸우게 둬라.\n그 중 우수한 자가 우리의 새 가족이 될 것이다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=smalltalk_10513_2].dlg
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Bridle your hunger for the first month; create no more than a single Bloodbag a day, and let the humans fight amongst themselves.\nOnly those who rise above the rest shall be permitted to join our Family.
   PL: Przez pierwszy miesiąc jedzcie powoli. Nie róbcie więcej niż jednego Bukłaka Krwi dziennie. Niech się zmęczą i w końcu pobiją między sobą.\nNajlepsi z nich zostaną naszą nową Rodziną.
88. [Kwestia głosowa [smalltalk_10513_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=smalltalk_10513_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
89. [Kwestia głosowa [smalltalk_10513_3] (Chatter #3)] 그만. 이 정도의 숫자면 된다. 너무 많이 만들면 결국 이 왕국을 들키기 마련이니. 왕국으로 돌아와 잠에 들도록 해라. 억겁의 시간이 지나, 다음 행진이 준비될 때 까지…
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=smalltalk_10513_3].dlg
   limit: do 220 znaków
   EN: Enough. Create too many of us, and we risk the discovery of our furtive kingdom; thus, return and slumber. Sleep, until eons pass and the next procession is prepared...
   PL: Dość. Tyle wystarczy. Jeśli zrobi się ich za dużo, królestwo w końcu zostanie odkryte. Wracajcie do królestwa i zapadnijcie w sen. Aż minie wieczność i przygotuje się następny marsz…
90. [Kwestia głosowa [smalltalk_10513_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=smalltalk_10513_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
91. [Kwestia głosowa [smalltalk_10513_4] (Post-Uptie Chat 1)] 무릎을 꿇고 예를 갖춰라. 머리까지 조아릴 필요는 없다. 나를 섬기는 자의 얼굴은 기억해두고 싶군.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=smalltalk_10513_4].dlg
   limit: do 170 znaków
   EN: Kneel before me and display propriety. Do not lower your head, for I wish to remember the countenance of those in my service.
   PL: Uklęknij i okaż należny szacunek. Nie musisz chylić głowy. Chcę zapamiętać twarze tych, którzy mi służą.
92. [Kwestia głosowa [smalltalk_10513_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=smalltalk_10513_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
93. [Kwestia głosowa [smalltalk_10513_5] (Post-Uptie Chat 2)] 고개를 들고, 힘차게 걸어라. 관객들의 표정을 미소로 바꾸어 주어라.\n왕국과 함께 살아가면 이토록 즐거울 것이라는 것을, 행진으로 깨달을 수 있도록.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=smalltalk_10513_5].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Raise your heads high, march forth with gusto, and make the crowd smile.\nLet this procession demonstrate the elation of the joyful existence that awaits the kingdom's new subjects.
   PL: Głowy do góry, maszerujcie raźno. Zamieńcie miny widzów w uśmiechy.\nNiech marsz pokaże, jak radośnie jest żyć razem z królestwem.
94. [Kwestia głosowa [neglect_10513_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=neglect_10513_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
95. [Kwestia głosowa [neglect_10513_1] (Idle)] 태어나며 부여받은 역할도, 혈귀가 되어 받은 행진 속 역할도 다를 것이 없다. 나는 그저 기대를 충족시킬 뿐.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=neglect_10513_1].dlg
   limit: do 240 znaków
   EN: There are no meaningful differences between the role I was given at birth, and the role that was bestowed upon me as a Bloodfiend of the procession. I am only what is expected of me.
   PL: Rola nadana mi przy narodzinach i rola w marszu, którą otrzymałem jako Krwiopijca, niczym się nie różnią. Ja tylko spełniam oczekiwania.
96. [Kwestia głosowa [gacksung_10513_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=gacksung_10513_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
97. [Kwestia głosowa [gacksung_10513_1] (Uptying)] 퍼레이드의 시작이다. 궁전의 문을 열고 군사를 앞세워 나아가라. 영원토록 이어질, 축복의 카니발을… 즐겨라.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=gacksung_10513_1].dlg
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Parade commences. Open the palace gates and let the soldiers take the vanguard in this procession.\nThis is the endlessly, eternally blessed Carnival... So, do enjoy yourselves.
   PL: Parada się zaczyna. Otwórzcie bramy pałacu i ruszajcie z wojskiem na czele.\nWieczny karnawał błogosławieństwa… bawcie się dobrze.
98. [Kwestia głosowa [formation_10513_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=formation_10513_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
99. [Kwestia głosowa [formation_10513_1] (Deployment)] 문을 열 시간인가.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=formation_10513_1].dlg
   limit: do 120 znaków
   EN: Time to open the gates, is it?
   PL: Czas otworzyć bramy.
100. [Kwestia głosowa [battleentry_10513_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battleentry_10513_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
101. [Kwestia głosowa [battleentry_10513_1] (Stage Entry)] 왕의 행진이다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battleentry_10513_1].dlg
   limit: do 120 znaków
   EN: Witness the King's march.
   PL: Oto marsz króla.
102. [Kwestia głosowa [battle_select_10513_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_select_10513_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
103. [Kwestia głosowa [battle_select_10513_1] (Viewed in Battle)] 식사는 즐기고 있나?
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_select_10513_1].dlg
   limit: do 120 znaków
   EN: Are you enjoying the banquet?
   PL: Smakuje ci posiłek?
104. [Kwestia głosowa [battle_endcommand_10513_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_endcommand_10513_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
105. [Kwestia głosowa [battle_endcommand_10513_1] (Commencing Attack)] 퍼레이드와 피날레.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_endcommand_10513_1].dlg
   limit: do 120 znaków
   EN: The Parade and its Finale.
   PL: Parada i finał.
106. [Kwestia głosowa [battle_enemy_break_10513_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_enemy_break_10513_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
107. [Kwestia głosowa [battle_enemy_break_10513_1] (Enemy Stagger)] 그래. 눈높이를 낮춰라.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_enemy_break_10513_1].dlg
   limit: do 120 znaków
   EN: That's it. Kneel.
   PL: Tak. Zniż wzrok.
108. [Kwestia głosowa [battle_break_10513_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_break_10513_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
109. [Kwestia głosowa [battle_break_10513_1] (Staggered)] …후. 피를… 더…!
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_break_10513_1].dlg
   limit: do 120 znaków
   EN: ... Hah. Blood... more blood...!
   PL: …Hu. Krwi… więcej…!
110. [Kwestia głosowa [battle_kill_10513_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_kill_10513_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
111. [Kwestia głosowa [battle_kill_10513_1] (Enemy Killed)] 너는… 가족이 되기엔 약하군.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_kill_10513_1].dlg
   limit: do 120 znaków
   EN: You... are too feeble to join the Family.
   PL: Ty… jesteś za słaby, by zostać Rodziną.
112. [Kwestia głosowa [battle_dead_10513_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_dead_10513_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
113. [Kwestia głosowa [battle_dead_10513_1] (Death)] 결국엔… 짐의 가족도 멸망의 길에…
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_dead_10513_1].dlg
   limit: do 120 znaków
   EN: Thus, in the end... our royal Family too, marches to ruin...
   PL: W końcu… i nasza Rodzina idzie ku zagładzie…
114. [Kwestia głosowa [choice_success_p_10513_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=choice_success_p_10513_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
115. [Kwestia głosowa [choice_success_p_10513_2] (Check Passed)] 이로서 더욱 수월하게 퍼레이드를 벌이겠군.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=choice_success_p_10513_2].dlg
   limit: do 120 znaków
   EN: With this, another obstacle to the Parade is removed.
   PL: Teraz łatwiej będzie urządzić paradę.
116. [Kwestia głosowa [choice_fail_n_10513_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=choice_fail_n_10513_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
117. [Kwestia głosowa [choice_fail_n_10513_1] (Check Failed)] 실패는 더 맛보고 싶지 않지만… 이 또한 인내하지.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=choice_fail_n_10513_1].dlg
   limit: do 120 znaków
   EN: I've had my fill of failures, but... this too shall I endure.
   PL: Nie chcę więcej smakować porażki… ale i to zniosę.
118. [Kwestia głosowa [battle_clear_10513_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_clear_10513_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
119. [Kwestia głosowa [battle_clear_10513_1] (Victory Cry)] 예행연습 치고는 나쁘지 않은 행진이었다.\n나의 가족과 신민들이여, 이제 다음 퍼레이드를 준비하도록. 다음은 더욱 화려할 것이다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_clear_10513_1].dlg
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: That was an acceptable march for a dress rehearsal.\nHeed me, O Family of mine and its royal subjects—prepare the new Parade, for what comes next shall be even greater.
   PL: Jak na próbę generalną, marsz nie był zły.\nRodzino moja i poddani, szykujcie następną paradę. Następna będzie jeszcze wspanialsza.
120. [Kwestia głosowa [battle_clear_ex_10513_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_clear_ex_10513_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
121. [Kwestia głosowa [battle_clear_ex_10513_1] (Extra Conditions Fulfilled)] 행진을 멈추지 마라. 이 좁디 좁은 왕국을 넘어 멸망한 그 땅으로 돌아갈 때 까지.\n보아라. 저들이 우리의 모습을 우러러 보는 것을…
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_clear_ex_10513_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Do not cease this procession, not until we rise beyond this narrow kingdom, not until we return to that land of our ruin.\nBehold, as they gaze upon us in awe...
   PL: Nie zatrzymujcie marszu. Póki nie wyjdziemy poza to ciasne królestwo i nie wrócimy do tamtej zgładzonej ziemi.\nPatrzcie. Jak oni podziwiają nas z dołu…
122. [Kwestia głosowa [battle_defeat_10513_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_defeat_10513_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
123. [Kwestia głosowa [battle_defeat_10513_1] (Defeat Wail)] …피가 부족했나…! 크윽… 몸을 숨겨라… 다시, 처음부터 다시 시작하면 된다. 어차피… 다 똑같으니까.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Bloodfiend_10513.json :: dataList[id=battle_defeat_10513_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Was that not enough blood...?! Nngh... Return to the shadows... we need only begin anew.\nIt's... all the same, anyway.
   PL: …Za mało krwi…! Khh… Ukryjcie się… Wystarczy zacząć znowu, od początku.\nI tak… wszystko jedno.

## [000] Lobotomy E.G.O:: Hornet 【Alteration】 — Meursault — 로보토미 E.G.O:: 호넷【변조】
- ID Tożsamości: `10514` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: wydarzenie 9108 · HP bazowe: 72 · szybkość: 3–6 / 3–7 / 4–8 / 4–8
- odporności: Slash ×1 (Normal), Penetrate ×0,5 (Endured), Hit ×2 (Fatal) · słowa kluczowe: Burn, Bleed

124. [Karta Tożsamości — tytuł] 로보토미 E.G.O::\n호넷【변조】
   źródło: Personalities.json :: dataList[id=10514].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lobotomy E.G.O::\nHornet 【Alteration】
   PL: Lobotomy E.G.O::\nHornet [Modyfikacja]
125. [Karta Tożsamości — nazwa] 뫼르소
   źródło: Personalities.json :: dataList[id=10514].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [Karta Tożsamości — nazwa z tytułem] 뫼르소
   źródło: Personalities.json :: dataList[id=10514].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [Karta Tożsamości — opis] 뫼르소의 열네번째 인격
   źródło: Personalities.json :: dataList[id=10514].desc
   limit: do 120 znaków
   EN: Meursault's 14th Identity
   PL: Czternasta Tożsamość Meursaulta
128. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 위협 사격
   źródło: Skills_personality-05.json :: dataList[id=1051401].levelList[level=1].name ; dataList[id=1051401].levelList[level=2].name ; dataList[id=1051401].levelList[level=4].name
   kontekst: grzech: Lust · typ: Penetrate · moc bazowa: 4 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Warning Shot
   PL: Strzał ostrzegawczy
129. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [MeursaultSporeBulletLong] 1 소모
   źródło: Skills_personality-05.json :: dataList[id=1051401].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1051401].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1051401].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MeursaultSporeBulletLong]
   znaczenie tagów: [MeursaultSporeBulletLong] = 포자탄[기본] / Spore Round [Base]
   EN: Spend 1 [MeursaultSporeBulletLong]
   PL: Zużywa: [MeursaultSporeBulletLong] 1
130. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051401].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1051401].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1051401].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] 2
131. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [MeursaultSporeBulletLong] 1 소모
   źródło: Skills_personality-05.json :: dataList[id=1051401].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1051401].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1051401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051401].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1051401].levelList[level=2].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[BeforeUse] 자신의 [MeursaultSporeBulletLong]이 최댓값이면, 적중 시 [PenetrateTakeDamageUp] 1 부여 (턴당 1회)\n[WhenUse] 대상의 [Combustion]과 [Laceration]의 합이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-05.json :: dataList[id=1051401].levelList[level=2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeUse], [MeursaultSporeBulletLong], [PenetrateTakeDamageUp], [WhenUse], [Combustion], [Laceration]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [MeursaultSporeBulletLong] = 포자탄[기본] / Spore Round [Base]; [PenetrateTakeDamageUp] = 관통 취약 / Pierce Fragility; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">[BeforeUse] At max [MeursaultSporeBulletLong], inflict 1 [PenetrateTakeDamageUp] On Hit (once per turn)\n[WhenUse] If target has 6+ ([Combustion] + [Laceration]), Coin Power +1</style>
   PL: <style="highlight">[BeforeUse] Jeśli [MeursaultSporeBulletLong] ma maks. wartość, przy trafieniu nakłada: [PenetrateTakeDamageUp] 1 (1 raz na turę)\n[WhenUse] Jeśli suma efektów [Combustion] i [Laceration] celu wynosi co najmniej 6: moc monety +1</style>
134. [Umiejętność 1 (×3) (ulepszenie 4) — opis] <style="highlight">대상의 [MeursaultBeeSpore] 5당 피해량 +10% (최대 30%)</style>\n[BeforeUse] 자신의 [MeursaultSporeBulletLong]이 최댓값이면, 적중 시 [PenetrateTakeDamageUp] 1 부여 (턴당 1회)\n[WhenUse] 대상의 [Combustion]과 [Laceration]의 합 <style="highlight">6당 코인 위력 +1 (최대 2)</style>
   źródło: Skills_personality-05.json :: dataList[id=1051401].levelList[level=4].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [MeursaultBeeSpore], [BeforeUse], [MeursaultSporeBulletLong], [PenetrateTakeDamageUp], [WhenUse], [Combustion], [Laceration]
   znaczenie tagów: [MeursaultBeeSpore] = 포자 / Spore; [BeforeUse] = [사용전] / [Before Use]; [MeursaultSporeBulletLong] = 포자탄[기본] / Spore Round [Base]; [PenetrateTakeDamageUp] = 관통 취약 / Pierce Fragility; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: <style="highlight">Deal +10% damage for every 5 [MeursaultBeeSpore] on target (max 30%)</style>\n[BeforeUse] At max [MeursaultSporeBulletLong], inflict 1 [PenetrateTakeDamageUp] On Hit (once per turn)\n[WhenUse] <style="highlight">Coin Power +1 for every 6 ([Combustion] + [Laceration]) on target (max 2)</style>
   PL: <style="highlight">Obrażenia +10% za każde 5 pkt efektu [MeursaultBeeSpore] celu (maks. 30%)</style>\n[BeforeUse] Jeśli [MeursaultSporeBulletLong] ma maks. wartość, przy trafieniu nakłada: [PenetrateTakeDamageUp] 1 (1 raz na turę)\n[WhenUse] Za sumę efektów [Combustion] i [Laceration] celu <style="highlight">co 6: moc monety +1 (maks. 2)</style>
135. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] <style="highlight">2</style> 부여
   źródło: Skills_personality-05.json :: dataList[id=1051401].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] E.G.O 변조 - 산탄
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=1].name ; dataList[id=1051402].levelList[level=2].name ; dataList[id=1051402].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Penetrate · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: E.G.O Alteration - Buckshot
   PL: Modyfikacja E.G.O - śrut
137. [Umiejętność 2 (×2) (ulepszenie 1) — opis] 서브 타겟에게 가하는 피해량 -50%
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=1].desc
   limit: do 120 znaków
   EN: Deal -50% damage against sub-targets
   PL: Obrażenia zadawane celom pobocznym -50%
138. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [MeursaultSporeBulletShort] 1 소모
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1051402].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1051402].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MeursaultSporeBulletShort]
   znaczenie tagów: [MeursaultSporeBulletShort] = 포자탄[산탄] / Spore Round [Buckshot]
   EN: Spend 1 [MeursaultSporeBulletShort]
   PL: Zużywa: [MeursaultSporeBulletShort] 1
139. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1051402].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1051402].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1)
140. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [MeursaultSporeBulletShort] 1 소모
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1051402].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1051402].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
141. [Umiejętność 2 (×2) (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
142. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [MeursaultSporeBulletShort] 1 소모
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1051402].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1051402].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Umiejętność 2 (×2) (ulepszenie 2) — opis] 서브 타겟에게 가하는 피해량 -50%\n<style="highlight">대상의 [MeursaultBeeSpore] 5당 피해량 +7% (최대 21%)\n[WhenUse] 메인 타겟의 [Combustion]과 [Laceration]의 합이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=2].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [MeursaultBeeSpore], [WhenUse], [Combustion], [Laceration]
   znaczenie tagów: [MeursaultBeeSpore] = 포자 / Spore; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: Deal -50% damage against sub-targets\n<style="highlight">Deal +7% damage for every 5 [MeursaultBeeSpore] on target (max 21%)\n[WhenUse] If the main target has 6+ ([Combustion] + [Laceration]), Coin Power +1</style>
   PL: Obrażenia zadawane celom pobocznym -50%\n<style="highlight">Obrażenia +7% za każde 5 pkt efektu [MeursaultBeeSpore] celu (maks. 21%)\n[WhenUse] Jeśli suma efektów [Combustion] i [Laceration] głównego celu wynosi co najmniej 6: moc monety +1</style>
144. [Umiejętność 2 (×2) (ulepszenie 2) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=2].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [Umiejętność 2 (×2) (ulepszenie 4) — opis] 서브 타겟에게 가하는 피해량 -50%\n대상의 [MeursaultBeeSpore] 5당 피해량 <style="highlight">+15% (최대 45%)</style>\n[WhenUse] 메인 타겟의 [Combustion]과 [Laceration]의 합이 6 이상이면, 코인 위력 +1\n<style="highlight">[WhenUse] 자신에게 [MeursaultWorkerBee]이 있으면, 합 위력 +1\n[WhenUse] 자신의 [MeursaultWorkerBee]만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[EndSkill] 자신의 [MeursaultSporeBulletLong]이 1개 이하면, [MeursaultSporeBulletReloading]</style>
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=4].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [MeursaultBeeSpore], [WhenUse], [Combustion], [Laceration], [MeursaultWorkerBee], [SuperCoin], [EndSkill], [MeursaultSporeBulletLong], [MeursaultSporeBulletReloading]
   znaczenie tagów: [MeursaultBeeSpore] = 포자 / Spore; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [MeursaultWorkerBee] = 충성 페로몬 / Loyalty Pheromone; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [EndSkill] = [공격 종료시] / [Attack End]; [MeursaultSporeBulletLong] = 포자탄[기본] / Spore Round [Base] …
   EN: Deal -50% damage against sub-targets\nDeal +<style="highlight">15</style>% damage for every 5 [MeursaultBeeSpore] on target (max <style="highlight">45</style>%)\n[WhenUse] If the main target has 6+ ([Combustion] + [Laceration]), Coin Power +1\n<style="highlight">[WhenUse] If this unit has [MeursaultWorkerBee], Clash Power +1\n[WhenUse] Convert Coins equal to [MeursaultWorkerBee] into [SuperCoin]s, beginning with the final Coin\n[EndSkill] At 1 or fewer [MeursaultSporeBulletLong], [MeursaultSporeBulletReloading]</style>
   PL: Obrażenia zadawane celom pobocznym -50%\nObrażenia za każde 5 pkt efektu [MeursaultBeeSpore] celu: <style="highlight">+15% (maks. 45%)</style>\n[WhenUse] Jeśli suma efektów [Combustion] i [Laceration] głównego celu wynosi co najmniej 6: moc monety +1\n<style="highlight">[WhenUse] Jeśli ma efekt [MeursaultWorkerBee]: siła starcia +1\n[WhenUse] Począwszy od ostatniej, monety w liczbie równej wartości efektu [MeursaultWorkerBee] na sobie zmieniają się: [SuperCoin]\n[EndSkill] Jeśli [MeursaultSporeBulletLong] na sobie wynosi 1 lub mniej, wywołuje: [MeursaultSporeBulletReloading]</style>
146. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)<style="highlight"></style>
147. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Combustion] 횟수 1 증가</style>
   źródło: Skills_personality-05.json :: dataList[id=1051402].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Combustion] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Combustion] (licznik +1)</style>
148. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 임상 시험 - 분진 작열
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].name ; dataList[id=1051403].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Penetrate · moc bazowa: 4 · monety: 4 (+3)
   limit: do 40 znaków
   EN: Field Test - Dust Spark
   PL: Test w terenie - iskrzący pył
149. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 대상의 [MeursaultBeeSpore] 5당 피해량 +5% (최대 15%)\n[WhenUse] 메인 타겟의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 2)\n[EndSkill] [MeursaultSporeBulletReloading]
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [MeursaultBeeSpore], [WhenUse], [Combustion], [Laceration], [EndSkill], [MeursaultSporeBulletReloading]
   znaczenie tagów: [MeursaultBeeSpore] = 포자 / Spore; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [EndSkill] = [공격 종료시] / [Attack End]; [MeursaultSporeBulletReloading] = 재장전[포자보충] / Reload [Germination]
   EN: Deal +5% damage for every 5 [MeursaultBeeSpore] on target (max 15%)\n[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Laceration]) on the main target (max 2)\n[EndSkill] [MeursaultSporeBulletReloading]
   PL: Obrażenia +5% za każde 5 punktów efektu [MeursaultBeeSpore] celu (maks. 15%)\n[WhenUse] Za każde 6 punktów sumy efektów [Combustion] i [Laceration] głównego celu: moc monety +1 (maks. 2)\n[EndSkill] Wywołuje: [MeursaultSporeBulletReloading]
150. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] 이 코인은 1명의 대상에게만 적중함 (메인 타겟 우선 적용)
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1051403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: This Coin hits only a single Target (prioritizes the main target)
   PL: Ta moneta trafia tylko 1 cel (najpierw główny)
151. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [MeursaultSporeBulletLong] 1 소모
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1051403].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] 이 코인은 1명의 대상에게만 적중함 (메인 타겟 우선 적용)
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1051403].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
154. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [MeursaultSporeBulletLong] 1 소모
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1051403].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=1051403].levelList[level=4].coinlist[#1].coindescs[#2].desc
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
156. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 1 — opis] 이 코인은 1명의 대상에게만 적중함 (메인 타겟 우선 적용)
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1051403].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
157. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 3, efekt 2 — opis] [MeursaultSporeBulletLong] 1 소모
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1051403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
158. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1051403].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
160. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [MeursaultSporeBulletShort] 1 소모
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1051403].levelList[level=4].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 138 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 4, efekt 3 — opis] 서브 타겟에게 가하는 피해량 -50%
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=1051403].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
162. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [MeursaultBeeSpore]가 최댓값이면, 아래 효과 적용\n- ([Combustion] 위력 x [MeursaultBeeSpore] 수치 / 10) 만큼 분노 피해 (소수점 <noparse>버림</noparse>)\n이 효과로 분노 피해를 입혔으면, [Combustion]이 발동한 것으로 취급함\n-[Combustion] 횟수 1 감소\n-[MeursaultBeeSpore] 소멸<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#3].coindescs[#3].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, <style="highlight">, </style>, \n, [UnBrokenCoinOnSucceedAttack], [MeursaultBeeSpore], [Combustion]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [MeursaultBeeSpore] = 포자 / Spore; [Combustion] = 화상 / Burn
   EN: [UnBrokenCoinOnSucceedAttack] If target's [MeursaultBeeSpore] is at max Stack, activate the following:\n- Deal ([Combustion] Potency x [MeursaultBeeSpore] Stack / 10) Wrath damage (rounded down)\n  - Dealing Wrath damage with this effect counts as activating [Combustion]\n- Target loses 1 [Combustion] Count\n- [MeursaultBeeSpore] on target expires<style="highlight"></style>
   PL: [UnBrokenCoinOnSucceedAttack] Jeśli [MeursaultBeeSpore] celu ma maks. wartość, działa:\n- Obrażenia od Gniewu równe (moc efektu [Combustion] x wartość efektu [MeursaultBeeSpore] / 10) (z zaokrągleniem w <noparse>dół</noparse>)\nZadanie tym efektem obrażeń od Gniewu liczy się jako wywołanie efektu [Combustion]\n-[Combustion]: licznik -1\n-[MeursaultBeeSpore] znika<style="highlight"></style>
163. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 4 — podsumowanie] 분노 피해, [Combustion] 횟수 1 감소, [MeursaultBeeSpore] 소멸
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#3].coindescs[#3].summary
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Combustion], [MeursaultBeeSpore]
   znaczenie tagów: [Combustion] = 화상 / Burn; [MeursaultBeeSpore] = 포자 / Spore
   EN: Deal Wrath damage, reduce target's [Combustion] Count by 1, [MeursaultBeeSpore] on target expires
   PL: Obrażenia od Gniewu, [Combustion]: licznik -1, [MeursaultBeeSpore] znika
164. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 4, efekt 5 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가, [Laceration] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=3].coinlist[#3].coindescs[#4].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Combustion], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count and +1 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1), [Laceration] (licznik +1)
165. [Umiejętność 3 (×1) (ulepszenie 4) — opis] <style="highlight">이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +50% (집중 전투인 경우, 부위로 판정)</style>\n대상의 [MeursaultBeeSpore] 5당 피해량 <style="highlight">+10% (최대 30%)</style>\n<style="highlight">[BeforeUse] 자신의 [MeursaultSporeBulletLong]이 2 이하면, 정신력 6 소모하여 [MeursaultSporeBulletLong] 3 얻음</style>\n[WhenUse] 메인 타겟의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 <style="highlight">(최대 3)\n[WhenUse] 자신에게 [MeursaultWorkerBee]이 있으면, 합 위력 +1\n[WhenUse] 자신의 [MeursaultWorkerBee]만큼 3코인부터 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [MeursaultWorkerBee]이 3이면, 가중치 +1</style>\n[EndSkill] [MeursaultSporeBulletReloading]
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=4].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [MeursaultBeeSpore], [BeforeUse], [MeursaultSporeBulletLong], [WhenUse], [Combustion], [Laceration], [MeursaultWorkerBee], [SuperCoin], [EndSkill], [MeursaultSporeBulletReloading]
   znaczenie tagów: [MeursaultBeeSpore] = 포자 / Spore; [BeforeUse] = [사용전] / [Before Use]; [MeursaultSporeBulletLong] = 포자탄[기본] / Spore Round [Base]; [WhenUse] = [사용시] / [On Use]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [MeursaultWorkerBee] = 충성 페로몬 / Loyalty Pheromone; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin …
   EN: <style="highlight">Deal +50% damage for every excess Atk Weight beyond the # of actual targets (for Focused Encounters, the part)</style>\nDeal +<style="highlight">10</style>% damage for every 5 [MeursaultBeeSpore] on target (max <style="highlight">30</style>%)\n<style="highlight">[BeforeUse] At 2 or fewer [MeursaultSporeBulletLong], consume 6 SP to gain 3 [MeursaultSporeBulletLong]</style>\n[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Laceration]) on the main target (max <style="highlight">3)\n[WhenUse] If this unit has [MeursaultWorkerBee], Clash Power +1\n[WhenUse] Convert Coins equal to [MeursaultWorkerBee] into [SuperCoin]s, beginning with the 3rd Coin\n[WhenUse] At 3 [MeursaultWorkerBee], gain Atk Weight +1</style>\n[EndSkill] [MeursaultSporeBulletReloading]
   PL: <style="highlight">Obrażenia +50% za cel poniżej wagi ataku (w skupionej walce: wg części)</style>\nObrażenia za każde 5 pkt efektu [MeursaultBeeSpore] celu: <style="highlight">+10% (maks. 30%)</style>\n<style="highlight">[BeforeUse] Jeśli [MeursaultSporeBulletLong] na sobie wynosi 2 lub mniej, zużywa 6 pkt Poczytalności i zyskuje: [MeursaultSporeBulletLong] 3</style>\n[WhenUse] Za każde 6 pkt sumy efektów [Combustion] i [Laceration] głównego celu: moc monety +1 <style="highlight">(maks. 3)\n[WhenUse] Jeśli ma efekt [MeursaultWorkerBee]: siła starcia +1\n[WhenUse] Począwszy od 3. monety, monety w liczbie równej wartości efektu [MeursaultWorkerBee] na sobie zmieniają się: [SuperCoin]\n[WhenUse] Jeśli [MeursaultWorkerBee] na sobie wynosi 3: waga ataku +1</style>\n[EndSkill] Wywołuje: [MeursaultSporeBulletReloading]
166. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Combustion] <style="highlight">3</style> 부여
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Combustion]
   PL: [OnSucceedAttack] Nakłada: [Combustion] <style="highlight">3</style>
167. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
168. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 4 — opis] <style="highlight">자신의 [MeursaultWorkerBee] 1당 이 코인 피해량 +5% (최대 15%)</style>
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [MeursaultWorkerBee]
   znaczenie tagów: [MeursaultWorkerBee] = 충성 페로몬 / Loyalty Pheromone
   EN: <style="highlight">This Coin deals +5% damage for every [MeursaultWorkerBee] on self (max 15%)</style>
   PL: <style="highlight">Obrażenia tej monety +5% za każdy punkt efektu [MeursaultWorkerBee] na sobie (maks. 15%)</style>
169. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [MeursaultBeeSpore]가 최댓값이면, 아래 효과 적용\n- ([Combustion] 위력 x [MeursaultBeeSpore] 수치 / 10) 만큼 분노 피해 (소수점 <noparse>버림</noparse>)\n이 효과로 분노 피해를 입혔으면, [Combustion]이 발동한 것으로 취급함\n-[Combustion] 횟수 1 감소\n-[MeursaultBeeSpore] 소멸<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=4].coinlist[#3].coindescs[#4].desc
   (powtórzenie elementu 162 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 4, efekt 6 — opis] [OnSucceedAttack] [Combustion] 횟수 1 증가, [Laceration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-05.json :: dataList[id=1051403].levelList[level=4].coinlist[#3].coindescs[#5].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Combustion], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count and +<style="highlight">2</style> [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Combustion] (licznik +1), [Laceration] (licznik +<style="highlight">2</style>)
171. [Obrona (ulepszenia 1,4) — nazwa] 포자 보충
   źródło: Skills_personality-05.json :: dataList[id=1051404].levelList[level=1].name ; dataList[id=1051404].levelList[level=4].name
   kontekst: grzech: Wrath · typ: obrona: unik · moc bazowa: 4 · monety: 1 (+10)
   limit: do 40 znaków
   EN: Spore Germination
   PL: Uzupełnienie zarodników
172. [Obrona (ulepszenie 1) — opis] [StartBattle] [MeursaultSporeBulletReloading] (턴당 1회)\n[OnSucceedEvade] 자신의 체력 10 회복 (턴당 1회)
   źródło: Skills_personality-05.json :: dataList[id=1051404].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [MeursaultSporeBulletReloading], [OnSucceedEvade]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [MeursaultSporeBulletReloading] = 재장전[포자보충] / Reload [Germination]; [OnSucceedEvade] = [회피 성공시] / [On Evade]
   EN: [StartBattle][MeursaultSporeBulletReloading] (once per turn)\n[OnSucceedEvade] Heal 10 HP (once per turn)
   PL: [StartBattle] Wywołuje: [MeursaultSporeBulletReloading] (1 raz na turę)\n[OnSucceedEvade] Odzyskuje 10 pkt HP (1 raz na turę)
173. [Obrona (ulepszenie 4) — opis] [StartBattle] [MeursaultSporeBulletReloading] (턴당 1회)\n<style="highlight">[WhenUseEvade] 공격자의 [Combustion]과 [Laceration]의 합 6당 코인 위력 +1 (최대 3)</style>\n[OnSucceedEvade] 자신의 체력 10 회복 (턴당 1회)\n<style="highlight">- [MeursaultWorkerBee] 보유 중이면, 수치당 5씩 회복량 추가</style>
   źródło: Skills_personality-05.json :: dataList[id=1051404].levelList[level=4].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [MeursaultSporeBulletReloading], [WhenUseEvade], [Combustion], [Laceration], [OnSucceedEvade], [MeursaultWorkerBee]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [MeursaultSporeBulletReloading] = 재장전[포자보충] / Reload [Germination]; [WhenUseEvade] = [회피 사용시] / [On Evade Use]; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [MeursaultWorkerBee] = 충성 페로몬 / Loyalty Pheromone
   EN: [StartBattle] [MeursaultSporeBulletReloading] (once per turn)\n<style="highlight">[WhenUseEvade] Coin Power +1 for every 6 ([Combustion] + [Laceration]) on the attacker (max 3)</style>\n[OnSucceedEvade] Heal 10 HP (once per turn)\n<style="highlight">- If this unit has [MeursaultWorkerBee], heal an additional 5 HP for every Stack</style>
   PL: [StartBattle] Wywołuje: [MeursaultSporeBulletReloading] (1 raz na turę)\n<style="highlight">[WhenUseEvade] Za każde 6 pkt sumy efektów [Combustion] i [Laceration] atakującego: moc monety +1 (maks. 3)</style>\n[OnSucceedEvade] Odzyskuje 10 pkt HP (1 raz na turę)\n<style="highlight">- Z efektem [MeursaultWorkerBee], dodatkowo +5 za pkt wartości</style>
174. [Pasywka bojowa (od ulepszenia 1) — nazwa] E.G.O 변조 / 포자탄
   źródło: Passives.json :: dataList[id=1051402].name
   limit: do 50 znaków
   EN: E.G.O Alteration / Spore Round
   PL: Modyfikacja E.G.O / pocisk zarodnikowy
175. [Pasywka bojowa (od ulepszenia 1) — opis] 상시 적용: [MeursaultSporeBulletLong] 10개, [MeursaultSporeBulletShort] 6개 보유\n\n<noparse>포자</noparse>탄을 소모하는 코인 적중 시\n- [MeursaultSporeBulletLong]을 소모했으면, [MeursaultBeeSpore] 2 부여\n- [MeursaultSporeBulletShort]을 소모했으면, [MeursaultBeeSpore] 3 부여\n- 이 효과는 스킬에서 부정적인 효과를 부여하는 것으로 취급됨\n\n[MeursaultSporeBulletShort]을 소모하는 코인 사용 전 [MeursaultSporeBulletShort]이 없으면,\n정신력 2, [MeursaultSporeBulletLong] 2 소모하여, [MeursaultSporeBulletShort] 1 얻음\n\n스킬 사용 중 포자탄이 부족하면, 다음 코인을 모두 취소하고 [MeursaultSporeBulletReloading]\n\n[MeursaultBeeSpore]가 있는 대상 사망 시 [MeursaultWorkerBee] 1 얻음
   źródło: Passives.json :: dataList[id=1051402].desc
   limit: do 960 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [MeursaultSporeBulletLong], [MeursaultSporeBulletShort], [MeursaultBeeSpore], [MeursaultSporeBulletReloading], [MeursaultWorkerBee]
   znaczenie tagów: [MeursaultSporeBulletLong] = 포자탄[기본] / Spore Round [Base]; [MeursaultSporeBulletShort] = 포자탄[산탄] / Spore Round [Buckshot]; [MeursaultBeeSpore] = 포자 / Spore; [MeursaultSporeBulletReloading] = 재장전[포자보충] / Reload [Germination]; [MeursaultWorkerBee] = 충성 페로몬 / Loyalty Pheromone
   EN: Always Active: Begin Encounters with 10 [MeursaultSporeBulletLong] and 6 [MeursaultSporeBulletShort]\n\nOn Hit using Coins that spend <noparse>Spore</noparse> Round:\n- If [MeursaultSporeBulletLong] was spent, inflict 2 [MeursaultBeeSpore]\n- If [MeursaultSporeBulletShort] was spent, inflict 3 [MeursaultBeeSpore]\n- This counts as "inflicting negative effects with the Skill"\n\nBefore Coin Use of a Coin that spends [MeursaultSporeBulletShort], if this unit does not have [MeursaultSporeBulletShort], consume 2 SP and 2 [MeursaultSporeBulletLong] to gain 1 [MeursaultSporeBulletShort]\n\nIf this unit runs out of <noparse>Spore</noparse> Round mid-Skill, cancel all subsequent Coins and [MeursaultSporeBulletReloading]\n\nWhen targets that have [MeursaultBeeSpore] are killed, gain 1 [MeursaultWorkerBee]
   PL: Stale: ma: [MeursaultSporeBulletLong] 10, [MeursaultSporeBulletShort] 6\n\nPrzy trafieniu monetą zużywającą nabój z <noparse>Zarodnikami</noparse>:\n- Po zużyciu efektu [MeursaultSporeBulletLong] nakłada: [MeursaultBeeSpore] 2\n- Po zużyciu efektu [MeursaultSporeBulletShort] nakłada: [MeursaultBeeSpore] 3\n- Ten efekt liczy się jako nakładanie negatywnego efektu umiejętnością\n\nJeśli przed użyciem monety zużywającej efekt [MeursaultSporeBulletShort] brakuje efektu [MeursaultSporeBulletShort],\nzużywa 2 pkt Poczytalności oraz: [MeursaultSporeBulletLong] 2, i zyskuje: [MeursaultSporeBulletShort] 1\n\nJeśli w trakcie umiejętności zabraknie nabojów z Zarodnikami, wszystkie następne monety zostają anulowane i następuje: [MeursaultSporeBulletReloading]\n\nGdy umiera cel z efektem [MeursaultBeeSpore], zyskuje: [MeursaultWorkerBee] 1
176. [Pasywka bojowa (od ulepszenia 1) — tekst klimatyczny] ‘우리 연구팀에서 확인해 본 결과, 환상체에서 정제 추출한 안정된 장비라 해도 사용자에 따라 미묘한 변형이 일어나더군.\n불완전해서 라기 보단… 진짜 E.G.O처럼 오히려 완전해지는 과정이라고 보아야 할지.\n우선 그걸 변조라 이름 붙이도록 하지.’
   źródło: Passives.json :: dataList[id=1051402].flavor
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "The research team's—that's us—examination has confirmed that even gears that were outcomes of stable, refined extractions may undergo slight mutations depending on the user.\nNo, I wouldn't attribute that to incompleteness. Rather, such changes may even be a process of these gears reaching their own completion, like real E.G.O.\nLet us label this phenomenon "Alteration" for now."
   PL: ‘Nasz zespół badawczy sprawdził to i wychodzi na to, że nawet stabilny sprzęt, rafinowany i wyekstrahowany z Anomalii, potrafi się subtelnie zmieniać zależnie od tego, kto go nosi.\nI nie powiedziałbym, że to przez niedoskonałość… Może raczej należałoby w tym widzieć proces, w którym dopiero się dopełnia, jak prawdziwe E.G.O.\nNa razie nazwijmy to modyfikacją.’
177. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Wrath) — nazwa] 포자 확산
   źródło: Passives.json :: dataList[id=1051401].name
   limit: do 40 znaków
   EN: Spore Diffusion
   PL: Rozsiew zarodników
178. [Pasywka bojowa (od ulepszenia 2, posiadane 3× Wrath) — opis] [MeursaultBeeSpore]를 보유한 적 처치 시, 다음 턴 동안 부여하는 [MeursaultBeeSpore] 수치가 2배가 됨
   źródło: Passives.json :: dataList[id=1051401].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [MeursaultBeeSpore]
   znaczenie tagów: [MeursaultBeeSpore] = 포자 / Spore
   EN: On Kill against targets that have [MeursaultBeeSpore], inflict double the [MeursaultBeeSpore] for the next turn
   PL: Po zabiciu wroga z efektem [MeursaultBeeSpore] przez następną turę nakładana wartość efektu [MeursaultBeeSpore] jest podwojona
179. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Wrath) — nazwa] 포자 확산
   źródło: Passives.json :: dataList[id=1051411].name
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [Pasywka bojowa (od ulepszenia 4, posiadane 3× Wrath) — opis] [MeursaultBeeSpore]를 보유한 적 처치 시, 아래 효과 적용\n- 다음 턴 동안 부여하는 [MeursaultBeeSpore] 수치가 2배가 됨\n<style="highlight">- 기본 공격 스킬로 처치 시 (해당 스킬에서 소모하는 포자탄 / 2)만큼 포자탄 획득 (소수점 올림, 스킬당 1회)</style>
   źródło: Passives.json :: dataList[id=1051411].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [MeursaultBeeSpore]
   znaczenie tagów: [MeursaultBeeSpore] = 포자 / Spore
   EN: On Kill against targets that have [MeursaultBeeSpore], gain the following effects:\n- Inflict double the [MeursaultBeeSpore] for the next turn\n<style="highlight">- On Kill using a Base Attack Skill, gain (<noparse>Spore</noparse> Round the Skill spends / 2) <noparse>Spore</noparse> Round (rounded up; once per Skill)</style>
   PL: Po zabiciu wroga z efektem [MeursaultBeeSpore] działa:\n- Przez następną turę nakładana wartość efektu [MeursaultBeeSpore] jest podwojona\n<style="highlight">- Po zabiciu podstawową umiejętnością ataku zyskuje naboje z Zarodnikami w liczbie (zużywane przez nią / 2) (z zaokrągleniem w górę, 1 raz na umiejętność)</style>
181. [Pasywka wsparcia (od ulepszenia 3, rezonans 4× Wrath) — nazwa] 일벌
   źródło: Passives.json :: dataList[id=1051421].name
   limit: do 40 znaków
   EN: Worker Bee
   PL: Robotnica
182. [Pasywka wsparcia (od ulepszenia 3, rezonans 4× Wrath) — opis] 이번 턴동안 아래 효과 적용 (전투당 최대 2번 발동 가능) \n- 아군의 관통 속성 기본 공격 스킬의 공격 종료 시, 해당 공격으로 입힌 체력 피해량의 10%만큼 체력 회복\n- 스킬 슬롯에 장착한 모든 기본 공격 스킬이 관통 속성이면, 턴 종료 시 모든 아군 정신력 10 회복
   źródło: Passives.json :: dataList[id=1051421].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Apply the following effects for this turn (2 times per Encounter)\n- Attack End of Ally Pierce Base Attack Skill: The said ally heals HP equal to 10% of HP damage dealt using the attack\n- If all Base Attack Skills equipped on allied Skill Slots are Pierce Skills, all allies heal 10 SP at Turn End
   PL: W tej turze działa (maks. 2 razy na walkę)\n- Po ataku sojusznika podstawową umiejętnością ataku typu Przebicie ten sojusznik odzyskuje HP równe 10% obrażeń HP zadanych tym atakiem\n- Jeśli wszystkie podstawowe umiejętności ataku w slotach umiejętności są typu Przebicie, na koniec tury wszyscy sojusznicy odzyskują 10 pkt Poczytalności
183. [Kwestia głosowa [get_10514_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=get_10514_1].desc
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Kwestia głosowa [get_10514_1] (Identity Acquisition)] 작업 시작 시퀀스 확인… 완료. 개체 T-04-50의 38번째 통찰 작업, 진행하겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=get_10514_1].dlg
   limit: do 130 znaków
   EN: Confirming Work Initiation Sequences... complete. Initiating 38th Insight Work on Subject T-04-50.
   PL: Sekwencja rozpoczęcia pracy: sprawdzona… zakończona. Przystępuję do 38. pracy Wglądu z obiektem T-04-50.
185. [Kwestia głosowa [lobby_morning_10514_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=lobby_morning_10514_1].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
186. [Kwestia głosowa [lobby_morning_10514_1] (Morning Greeting)] 예. 저는 정규 근무 시간 15분 전에 도착해 있었습니다. 항상 근무 시작 시점에 관리자님께서 T-04-50의 관리를 명령하시기 때문에, 미래의 효율을 위하여 작업 전 사무직에게 근처에서의 업무를 지양하라는 안내를 진행 중입니다.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=lobby_morning_10514_1].dlg
   limit: do 470 znaków
   EN: Yes. I arrived 15 minutes prior to the designated business hour. I am currently instructing all Clerical personnel to steer clear of conducting businesses in this hallway, as the manager always commands me to perform Managerial Work on Subject T-04-50 immediately after the commencement of work hours. This precaution will improve our efficiency in the days to come.
   PL: Tak. Przybyłem 15 minut przed rozpoczęciem regularnych godzin pracy. Ponieważ Kierownik zawsze na początku zmiany wydaje polecenie opieki nad T-04-50, dla przyszłej wydajności informuję przed pracą personel biurowy, by unikał zajęć w pobliżu.
187. [Kwestia głosowa [lobby_noon_10514_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=lobby_noon_10514_1].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Kwestia głosowa [lobby_noon_10514_1] (Afternoon Greeting)] 복지팀의 사무직이 점심 식사를 하기 위해 모인 시간을 응용하신 것은 탁월한 발상이라고 생각합니다. 처분 탄환의 개수는 정해져 있으니 말입니다.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=lobby_noon_10514_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It was a creative stroke of genius to take advantage of the Welfare Team Clerical staff's lunch time.\nYou only have so many Execution Bullets to spend, after all.
   PL: Wykorzystanie pory, gdy personel biurowy Zespołu Socjalnego zbiera się na lunch, uważam za znakomity pomysł.\nLiczba pocisków egzekucyjnych jest bowiem ograniczona.
189. [Kwestia głosowa [lobby_night_10514_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=lobby_night_10514_1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
190. [Kwestia głosowa [lobby_night_10514_1] (Evening Greeting)] 오늘은 최대 위험으로 감지되던 시련까지 사망자 없는 관리를 수행했습니다. 새롭게 수용한 환상체 역시… 큰 위험 없이 관리할 수 있습니다.\n예, 금일 야근은 클리포트 폭주 사고가 없다면 무기한으로 진행한다고 팀 내에 전달하겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=lobby_night_10514_1].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Ordeal, which has been estimated to be today's greatest threat, has been managed without fatalities. Newly accommodated Abnormalities, too... can be managed without significant risk.\nUnderstood. I will let the rest of the team know that tonight's overtime will continue otherwise indefinitely barring an event of Qliphoth Meltdown.
   PL: Dziś aż do Próby, wykrywanej jako najwyższe zagrożenie, opieka przebiegła bez ofiar śmiertelnych. Nowo przyjętą Anomalią również… można się opiekować bez większego ryzyka.\nTak, przekażę zespołowi, że dzisiejsze nadgodziny potrwają bezterminowo, o ile nie dojdzie do Przeciążenia Qliphoth.
191. [Kwestia głosowa [smalltalk_10514_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=smalltalk_10514_1].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Kwestia głosowa [smalltalk_10514_1] (Chatter #1)] 이 환상체는 벌 군락 그 자체를 생명으로 형상화 한 모습인 것 같습니다. 부여된 식별 코드로 보아, 모종의 트라우마에서 발현하였을 것으로 생각됩니다만… 흠, 주변에서 이러한 물체는 일상적으로 확인 가능하지 않았던가 싶군요.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=smalltalk_10514_1].dlg
   limit: do 360 znaków
   EN: This Abnormality appears to have been realized as an amalgamation of an entire bee colony. Its Classification Code designation suggests that it has manifested from a trauma of some sort, but... hm. One must wonder, as objects it bears resemblance to were rather commonly observable.
   PL: Ta Anomalia wydaje się ucieleśnieniem samej kolonii pszczół jako formy życia. Sądząc po nadanym kodzie identyfikacyjnym, przypuszczam, że zrodziła się z jakiejś traumy… Hm, czy takie obiekty nie były na co dzień spotykane w otoczeniu?
193. [Kwestia głosowa [smalltalk_10514_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=smalltalk_10514_2].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Kwestia głosowa [smalltalk_10514_2] (Chatter #2)] E.G.O 웨폰의 기존 형태는 라이플로 추정됩니다만, 이곳 복지팀에 배치된 환상체와, 타 팀의 협조 요청 건수를 분석하였을 때… 해당 장비만을 운용하는 것은 효율이 높지 않습니다.\n다소의 변형을 통해 162%의 효율 향상을 기대할 수 있다는 논지의 문서를 전송드렸으니, 괜찮으실 때 확인 부탁드립니다. 관리자님.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=smalltalk_10514_2].dlg
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It is presumed that the original form of this E.G.O weapon is a rifle. However, upon cross-disciplinary analysis of Abnormalities assigned to the Welfare Team and the frequency of cooperation requests from other Teams... it can be determined that using this gear on its own will be insufficient.\nI have submitted a report detailing how certain transformations of the E.G.O weapon could result in a 162% efficiency boost—please review it at your leisure, Manager.
   PL: Pierwotną formą E.G.O Weapon jest przypuszczalnie karabin, jednak po analizie Anomalii przydzielonych do tutejszego Zespołu Socjalnego oraz liczby próśb o wsparcie od innych zespołów… posługiwanie się wyłącznie tym sprzętem nie jest wydajne.\nPrzesłałem dokument dowodzący, że dzięki pewnej modyfikacji można oczekiwać wzrostu wydajności o 162%. Proszę go przejrzeć, gdy będzie dogodna chwila. Kierowniku.
195. [Kwestia głosowa [smalltalk_10514_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=smalltalk_10514_3].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Kwestia głosowa [smalltalk_10514_3] (Chatter #3)] …스스로 움직일 생각은 없는 것 같군. 그 안에 웅크려 자신을 위해 일할 것들을 늘릴 뿐인가.\n흠… 효율을 바라는 것 같아 좀 더 효율적인 발상을 제시했다만… 역시 만족했나보군. 이 모자는 잘 쓰지.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=smalltalk_10514_3].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... It seems that you are uninterested in moving yourself, as you would much rather remain stationary in this containment unit and proliferate those who would work in your service. \nHm... I have provided more efficiency-oriented insights as that seemed to be what you were after... ... To your satisfaction, as expected. I will make good use of this hat.
   PL: …Najwyraźniej nie zamierza ruszać się sama. Kuli się w środku i tylko pomnaża tych, którzy będą dla niej pracować.\nHm… Odniosłem wrażenie, że ceni wydajność, więc przedstawiłem wydajniejszy pomysł… Jak widać, była zadowolona. Dobrze się nosi ten kapelusz.
197. [Kwestia głosowa [smalltalk_10514_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=smalltalk_10514_4].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Kwestia głosowa [smalltalk_10514_4] (Post-Uptie Chat 1)] 호박색 어스름, 현시점으로 제압 완료. 음… 기록. 역시 내부에는 일반적이지 않은 소화기관이 자리 잡고 있었다.\n육안으로 식별했던 대로 기관이 뒤집혀있었고, 액상 변화 과정이 진행 중에 있었다. 내부는 산탄을 통해 갑피를 찢고 탈출할 수 있도록 연약한 부분이 있었다. 맛은, 오렌지맛.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=smalltalk_10514_4].dlg
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Dusk of Amber suppression complete. Mm... Recording observations. As presumed, the entities' digestive system does not conform to the typical rules of anatomy.\nAs per my firsthand observation, its intestines were reversed and in process of liquefaction; I identified a vulnerability in its interior walls, which was easily torn open using a scattershot fire, allowing for my escape.\nIts flavor... Orange.
   PL: Bursztynowy Zmierzch: stłumienie zakończone na obecną chwilę. Hm… notuję. Zgodnie z przypuszczeniem w środku znajdował się nietypowy układ pokarmowy.\nTak jak zaobserwowano gołym okiem, narządy były odwrócone, a proces upłynniania był w toku. Wewnątrz znajdowały się miękkie partie, przez które śrut mógł rozerwać pancerz i wydostać się na zewnątrz. Smak: pomarańczowy.
199. [Kwestia głosowa [smalltalk_10514_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=smalltalk_10514_5].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Kwestia głosowa [smalltalk_10514_5] (Post-Uptie Chat 2)] 복지팀 전원, 부서내 복도에서 긴급히 빠져나간 후 중앙부서에서 합류할 수 있도록 한다. 클리포트 카운터 관리 실패로 인한 포자 방출이 시작…\n정지. 관리직은 다시 전투 복장과 함께 모이도록. …일벌이 부화했다.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=smalltalk_10514_5].dlg
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Alerting all Welfare Team personnel. Promptly escape the department hallways and rendezvous at Central Command. Qliphoth Counter management has failed, resulting in unmitigated propagation of spores—\nStop. Correction: All Agents, equip your combat gear and return. ... Worker Bee entities have hatched.
   PL: Cały Zespół Socjalny ma natychmiast opuścić korytarze działu i dołączyć w Centrali. Wskutek nieudanego pilnowania licznika Qliphoth rozpoczęło się uwalnianie zarodników…\nStop. Agenci mają zebrać się ponownie w strojach bojowych. …Wylęgła się robotnica.
201. [Kwestia głosowa [neglect_10514_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=neglect_10514_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Kwestia głosowa [neglect_10514_1] (Idle)] 헤세드님께서는 정해진 시간만 일하고 빠르게 퇴근하라고 독려하시지만… 관리자님의 의견이 우선되니 야근은 속행입니다.\n좋은 기회를 잡으신 것인지… 오늘 헤세드님이 제시하신 제안도 포기하고 강행하시는 군요.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=neglect_10514_1].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Mister Chesed discourages us from overtime and tells us to stay only for our designated hours and head home on time, but... As your will takes precedence, Manager, we will be clocking overtime hours tonight.\nPerhaps you have identified a certain opportunity... That may indeed be the case since you have even disregarded Mister Chesed's advice today.
   PL: Pan Chesed zachęca, by pracować tylko w wyznaczonych godzinach i szybko wychodzić… lecz zdanie Kierownika ma pierwszeństwo, więc nadgodziny trwają.\nCzyżby Kierownik upatrzył sobie dobrą okazję… Dziś odrzucił nawet propozycję pana Cheseda i forsuje swoje.
203. [Kwestia głosowa [gacksung_10514_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=gacksung_10514_1].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Kwestia głosowa [gacksung_10514_1] (Uptying)] 시련, 먹이 사슬 등장 확인. 제압 및 기존에 의뢰받은 실험에 돌입한다. 팀원들은 팀장이 먹이 사슬에 삼켜지더라도 공격행동을 하지 않을 것. 이상이다.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=gacksung_10514_1].dlg
   limit: do 270 znaków
   EN: Ordeal "Food Chain" identified. Commencing suppression and the requested field experimentation. Agents mustn't take offensive maneuvers even should the Captain be swallowed by an Ordeal. That would be all.
   PL: Potwierdzono pojawienie się Próby: Łańcuch Pokarmowy. Przystępuję do stłumienia i do zleconego wcześniej eksperymentu. Członkowie zespołu nie podejmują działań ofensywnych, nawet jeśli Łańcuch Pokarmowy połknie szefa. To wszystko.
205. [Kwestia głosowa [formation_10514_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=formation_10514_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Kwestia głosowa [formation_10514_1] (Deployment)] 투입 준비는 항상 되어있습니다.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=formation_10514_1].dlg
   limit: do 120 znaków
   EN: I am always ready for deployment.
   PL: Zawsze gotów do akcji.
207. [Kwestia głosowa [battleentry_10514_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battleentry_10514_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [Kwestia głosowa [battleentry_10514_1] (Stage Entry)] 제압 명령 지역으로 이동.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battleentry_10514_1].dlg
   limit: do 120 znaków
   EN: Mobilizing to the suppression zone.
   PL: Przemieszczam się do strefy objętej rozkazem stłumienia.
209. [Kwestia głosowa [battle_select_10514_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_select_10514_1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Kwestia głosowa [battle_select_10514_1] (Viewed in Battle)] 제 무기는 육체적 손상만을 위해 설계되었으니, 정신력 회복을 위한 직원을 찾으셨다면 다른 직원을.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_select_10514_1].dlg
   limit: do 200 znaków
   EN: My weapon was designed for the sole purpose of inflicting bodily harm. If you are in need of Sanity recuperation, please search for a different Agent.
   PL: Moją broń zaprojektowano wyłącznie do zadawania obrażeń fizycznych; jeśli szuka pan pracownika do przywracania Poczytalności, proszę wybrać kogoś innego.
211. [Kwestia głosowa [battle_endcommand_10514_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_endcommand_10514_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Kwestia głosowa [battle_endcommand_10514_1] (Commencing Attack)] 필중의 의지만 있다면.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_endcommand_10514_1].dlg
   limit: do 120 znaków
   EN: All that's needed is the will to hit bullseye.
   PL: Wystarczy wola trafienia.
213. [Kwestia głosowa [battle_enemy_break_10514_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_enemy_break_10514_1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [Kwestia głosowa [battle_enemy_break_10514_1] (Enemy Stagger)] 제압 개체의 둔화를 확인.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_enemy_break_10514_1].dlg
   limit: do 120 znaków
   EN: Suppression target is exhibiting signs of fatigue.
   PL: Potwierdzono spowolnienie obiektu do stłumienia.
215. [Kwestia głosowa [battle_break_10514_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_break_10514_1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Kwestia głosowa [battle_break_10514_1] (Staggered)] 큭… HP-N 탄 한 발을 요청합니다.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_break_10514_1].dlg
   limit: do 120 znaków
   EN: Agh... Requesting a shot of HP-N Bullet.
   PL: Kh… Proszę o jeden pocisk HP-N.
217. [Kwestia głosowa [battle_kill_10514_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_kill_10514_1].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Kwestia głosowa [battle_kill_10514_1] (Enemy Killed)] 완전 제압. 다음 제압 개체는…
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_kill_10514_1].dlg
   limit: do 120 znaków
   EN: Target neutralized. Moving on to the next suppression target...
   PL: Całkowite stłumienie. Następny obiekt do stłumienia…
219. [Kwestia głosowa [battle_dead_10514_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_dead_10514_1].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Kwestia głosowa [battle_dead_10514_1] (Death)] …처분탄에 맞거나 관리 중에 사망할 거라 생각했습니다만… 마지막까지, 희귀한 경험을…
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_dead_10514_1].dlg
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... I thought I would die by an Execution Bullet... or during Management... but...\nWhat a rare experience to cap it off...
   PL: …Sądziłem, że zginę od pocisku egzekucyjnego albo podczas opieki…\nDo samego końca, rzadkie doświadczenie…
221. [Kwestia głosowa [choice_success_p_10514_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=choice_success_p_10514_2].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Kwestia głosowa [choice_success_p_10514_2] (Check Passed)] 통찰 작업이라면 통달했습니다.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=choice_success_p_10514_2].dlg
   limit: do 120 znaków
   EN: I have become an expert in Insight Work.
   PL: Pracę Wglądu opanowałem do perfekcji.
223. [Kwestia głosowa [choice_fail_n_10514_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=choice_fail_n_10514_1].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Kwestia głosowa [choice_fail_n_10514_1] (Check Failed)] 그 작업에 저는 적절치 않습니다.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=choice_fail_n_10514_1].dlg
   limit: do 120 znaków
   EN: I am not a suitable candidate for this Work.
   PL: Nie nadaję się do tej pracy.
225. [Kwestia głosowa [battle_clear_10514_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_clear_10514_1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Kwestia głosowa [battle_clear_10514_1] (Victory Cry)] …사내에 트럼펫 경보 해제 확인. 복지팀은… 두 명 사망했습니다. 관리자님, 인재를 잃은 것은 손실이나, 수시채용을 이용한다면 인력에는 문제가 없을 것입니다.\n다행히 복지팀에서 관리하는 환상체는 심각하게 위험하…\n…료슈 팀원이 말썽인 것 같군요. 잠시 자리를 비우겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_clear_10514_1].dlg
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Trumpet alarm deactivated. The Welfare Team has suffered... two fatalities, Manager. While it is true that this loss of human resources may be detrimental to our productivity, employment via Ad Hoc recruitment will fill the vacancies without issue.\nIt is fortunate that Abnormalities under the Welfare Team's care do not pose any significant risk—\nThere seems to be some trouble involving Agent Ryōshū. If you'll excuse me.
   PL: …Potwierdzam odwołanie alarmu Trumpet w firmie. Zespół Socjalny… stracił dwie osoby. Kierowniku, utrata talentów to strata, lecz dzięki naborowi ciągłemu kadrowo nie będzie problemu.\nNa szczęście Anomalie, którymi opiekuje się Zespół Socjalny, nie są poważnie groźne…\n…Wygląda na to, że agentka Ryōshū sprawia kłopoty. Oddalę się na chwilę.
227. [Kwestia głosowa [battle_clear_ex_10514_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_clear_ex_10514_1].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Kwestia głosowa [battle_clear_ex_10514_1] (Extra Conditions Fulfilled)] 경미한 손실을 제외하면 완벽에 가까운 제압이었습니다. 이제 말씀하셨던 야근을 속행…\n<color=#cf0000>어이, 알.우.가 탈출했다. 훗. 팀장이 나설 차례로군…</color> 다음에는 료슈 팀원에게도 육체적 타격이 가능한 무기의 승인을 검토해주십시오. 관리자님.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_clear_ex_10514_1].dlg
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <color=#cf0000>, </color>, \n
   EN: That was, save for a few negligible casualties, a near-flawless suppression effort. We will now resume the overtime you have ordered—\n<color=#cf0000>Hey, A.U.'s broken containment. Heh. It's your turn to get a move on, Team Captain...</color>\n... Manager. Next time, consider authorizing for Agent Ryōshū an assignment of weapons capable of bodily harm.
   PL: Poza drobnymi stratami było to stłumienie bliskie doskonałości. Teraz kontynuujmy nadgodziny, o których Kierownik wspominał…\n<color=#cf0000>Ej, A. R. uciekła. Hm. Kolej na szefa…</color> Następnym razem proszę rozważyć zatwierdzenie dla agentki Ryōshū także broni zdolnej zadawać obrażenia fizyczne. Kierowniku.
229. [Kwestia głosowa [battle_defeat_10514_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_defeat_10514_1].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Kwestia głosowa [battle_defeat_10514_1] (Defeat Wail)] 포자 제어에 실패했습니다… 관리자님. 일벌이 십 칠… 현재 이십 한 마리까지 관측됩니다. 남은 인원으로 T-04-50-2의 제압 확률은 0.3%…\n함께해서 영광이었습니다, 관리자님.
   źródło: PersonalityVoiceDlg/Voice_Meursalut_LEGO_10514.json :: dataList[id=battle_defeat_10514_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Our attempt to control the subject's spore propagation has failed, Manager. 17... No, 21 Worker Bee entities have been identified at the present. Subject T-04-50-2 suppression feasibility at 0.3% with the remaining personnel.\nIt has been an honor to be in your service, Manager.
   PL: Nie udało się opanować zarodników… Kierowniku. Robotnic jest siedemnaś… obecnie obserwuję dwadzieścia jeden. Prawdopodobieństwo stłumienia T-04-50-2 pozostałymi siłami: 0,3%…\nTo był zaszczyt, Kierowniku.

## [000] The Ring Fauvist Student — Meursault — 약지 야수파 스튜던트
- ID Tożsamości: `10515` (plik: `Personalities.json`)
- parametry karty: rzadkość `000` · sezon: 7 · HP bazowe: 69 · szybkość: 3–6 / 3–7 / 4–7 / 4–7
- odporności: Slash ×1 (Normal), Penetrate ×2 (Fatal), Hit ×0,5 (Endured) · słowa kluczowe: Bleed, Sinking

231. [Karta Tożsamości — tytuł] 약지 야수파\n스튜던트
   źródło: Personalities.json :: dataList[id=10515].title
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Ring Fauvist\nStudent
   PL: Student fowizmu\nSerdecznego Palca
232. [Karta Tożsamości — nazwa] 뫼르소
   źródło: Personalities.json :: dataList[id=10515].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
233. [Karta Tożsamości — nazwa z tytułem] 뫼르소
   źródło: Personalities.json :: dataList[id=10515].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
234. [Karta Tożsamości — opis] 뫼르소의 열다섯번째 인격
   źródło: Personalities.json :: dataList[id=10515].desc
   limit: do 120 znaków
   EN: Meursault’s 15th Identity
   PL: Piętnasta Tożsamość Meursaulta
235. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — nazwa] 거친 묘사
   źródło: Skills_personality-05.json :: dataList[id=1051501].levelList[level=1].name ; dataList[id=1051501].levelList[level=2].name ; dataList[id=1051501].levelList[level=4].name
   kontekst: grzech: Wrath · typ: Hit · moc bazowa: 3 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Rough Portrayal
   PL: Surowe ujęcie
236. [Umiejętność 1 (×3) (ulepszenia 1–2) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051501].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1051501].levelList[level=2].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
237. [Umiejętność 1 (×3) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051501].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1051501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1051501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Umiejętność 1 (×3) (ulepszenie 2) — opis] <style="highlight">[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)</style>
   źródło: Skills_personality-05.json :: dataList[id=1051501].levelList[level=2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [WhenUse], [Laceration], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[WhenUse] Coin Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 2)</style>
   PL: <style="highlight">[WhenUse] Za każde 6 pkt sumy efektów [Laceration] i [Sinking] celu: moc monety +1 (maks. 2)</style>
239. [Umiejętność 1 (×3) (ulepszenie 4) — opis] <style="highlight">대상의 부정적인 효과 1개당, 피해량 +5% (최대 15%)</style>\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-05.json :: dataList[id=1051501].levelList[level=4].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Laceration], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">Deal +5% damage for every type of negative effect on target (max 15%)</style>\n[WhenUse] Coin Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 2)
   PL: <style="highlight">Obrażenia +5% za każdy negatywny efekt celu (maks. 15%)</style>\n[WhenUse] Za każde 6 punktów sumy efektów [Laceration] i [Sinking] celu: moc monety +1 (maks. 2)
240. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] <style="highlight">2</style> 부여
   źródło: Skills_personality-05.json :: dataList[id=1051501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
241. [Umiejętność 1 (×3) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Sinking] 횟수 1 증가</style>
   źródło: Skills_personality-05.json :: dataList[id=1051501].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Sinking] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Sinking] (licznik +1)</style>
242. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — nazwa] 본능적인 휘갈김
   źródło: Skills_personality-05.json :: dataList[id=1051502].levelList[level=1].name ; dataList[id=1051502].levelList[level=2].name ; dataList[id=1051502].levelList[level=4].name
   kontekst: grzech: Pride · typ: Hit · moc bazowa: 4 · monety: 3 (+4)
   limit: do 40 znaków
   EN: Visceral Strokes
   PL: Instynktowne pociągnięcia
243. [Umiejętność 2 (×2) (ulepszenie 1) — opis] [WhenUse] 대상에게 [BearClawWoundAlly]가 없으면 합 위력 +1
   źródło: Skills_personality-05.json :: dataList[id=1051502].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [BearClawWoundAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]
   EN: [WhenUse] If target does not have [BearClawWoundAlly], Clash Power +1
   PL: [WhenUse] Jeśli cel nie ma efektu [BearClawWoundAlly]: siła starcia +1
244. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051502].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1051502].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1051502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
245. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051502].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1051502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1051502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Umiejętność 2 (×2) (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-05.json :: dataList[id=1051502].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1051502].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1051502].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
247. [Umiejętność 2 (×2) (ulepszenie 2) — opis] [WhenUse] 대상에게 [BearClawWoundAlly]가 없으면 합 위력 +1\n<style="highlight">[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)</style>
   źródło: Skills_personality-05.json :: dataList[id=1051502].levelList[level=2].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [BearClawWoundAlly], [Laceration], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: [WhenUse] If target does not have [BearClawWoundAlly], Clash Power +1\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 2)</style>
   PL: [WhenUse] Jeśli cel nie ma efektu [BearClawWoundAlly]: siła starcia +1\n<style="highlight">[WhenUse] Za każde 6 punktów sumy efektów [Laceration] i [Sinking] celu: moc monety +1 (maks. 2)</style>
248. [Umiejętność 2 (×2) (ulepszenie 4) — opis] <style="highlight">대상의 부정적인 효과 1개당, 피해량 +5% (최대 20%)</style>\n[WhenUse] 대상에게 [BearClawWoundAlly]가 없으면 합 위력 +1\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-05.json :: dataList[id=1051502].levelList[level=4].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [BearClawWoundAlly], [Laceration], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">Deal +5% damage for every type of negative effect on target (max 20%)</style>\n[WhenUse] If target does not have [BearClawWoundAlly], Clash Power +1\n[WhenUse] Coin Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 2)
   PL: <style="highlight">Obrażenia +5% za każdy negatywny efekt celu (maks. 20%)</style>\n[WhenUse] Jeśli cel nie ma efektu [BearClawWoundAlly]: siła starcia +1\n[WhenUse] Za każde 6 punktów sumy efektów [Laceration] i [Sinking] celu: moc monety +1 (maks. 2)
249. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 2, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Sinking] 1 부여</style>
   źródło: Skills_personality-05.json :: dataList[id=1051502].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [Sinking]</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Sinking] 1</style>
250. [Umiejętność 2 (×2) (ulepszenie 4) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Sinking] 1 부여</style>
   źródło: Skills_personality-05.json :: dataList[id=1051502].levelList[level=4].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Umiejętność 3 (×1) (ulepszenia 3–4) — nazwa] 야수파 - 출품작 전개
   źródło: Skills_personality-05.json :: dataList[id=1051503].levelList[level=3].name ; dataList[id=1051503].levelList[level=4].name
   kontekst: grzech: Lust · typ: Hit · moc bazowa: 5 · monety: 3 (+4)
   limit: do 50 znaków
   EN: Le Fauvisme - Reveal Submission
   PL: Fowizm - odsłonięcie pracy konkursowej
252. [Umiejętność 3 (×1) (ulepszenie 3) — opis] 대상의 부정적인 효과 1개당, 피해량 +10% (최대 60%)\n[WhenUse] 자신의 체력이 50% 미만이거나 대상의 찢긴 색채가 5 이상이면, 스킬의 3코인이 추가되며 모든 코인이 [SuperCoin]으로 변경됨
   źródło: Skills_personality-05.json :: dataList[id=1051503].levelList[level=3].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Deal +10% damage for every type of negative effect on target (max 60%)\n[WhenUse] At less than 50% HP, or if target has 5+ Mauled Color, use Coin 3 an additional time and convert all Coins on this Skill to [SuperCoin]s
   PL: Obrażenia +10% za każdy negatywny efekt celu (maks. 60%)\n[WhenUse] Jeśli własne HP wynosi poniżej 50% lub Rozdarta Barwa celu wynosi co najmniej 5, umiejętność zyskuje 3. monetę, a wszystkie monety zmieniają się: [SuperCoin]
253. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1051503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051503].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1051503].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Umiejętność 3 (×1) (ulepszenia 3–4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051503].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1051503].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
256. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-05.json :: dataList[id=1051503].levelList[level=3].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Umiejętność 3 (×1) (ulepszenie 3) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가
   źródło: Skills_personality-05.json :: dataList[id=1051503].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)
258. [Umiejętność 3 (×1) (ulepszenie 4) — opis] 대상의 부정적인 효과 1개당, 피해량 +10% (최대 60%)\n<style="highlight">[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 4당, 최종 위력 +1 (최대 4)</style>\n[WhenUse] 자신의 체력이 50% 미만이거나 대상의 찢긴 색채가 5 이상이면, 스킬의 3코인이 1개 추가되고, 모든 코인이 [SuperCoin]으로 변경됨<style="highlight">\n- 추가된 코인의 공격 적중 시 대상의 (찢긴 색채/3)만큼 [Laceration] 또는 [Sinking] 위력을 무작위로 부여 (각각 최대 3, 소수점 버림)</style>
   źródło: Skills_personality-05.json :: dataList[id=1051503].levelList[level=4].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Laceration], [Sinking], [SuperCoin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Deal +10% damage for every type of negative effect on target (max 60%)\n<style="highlight">[WhenUse] Final Power +1 for every 4 ([Laceration] + [Sinking]) on target (max 4)</style>\n[WhenUse] At less than 50% HP, or if target has 5+ Mauled Color, use Coin 3 an additional time and convert all Coins on this Skill to [SuperCoin]s\n<style="highlight">- On Hit with the additional Coin: Randomly inflict (Mauled Color on target / 3) [Laceration] or [Sinking] Potency (max 3 each; rounded down)</style>
   PL: Obrażenia +10% za każdy negatywny efekt celu (maks. 60%)\n<style="highlight">[WhenUse] Za każde 4 punkty sumy efektów [Laceration] i [Sinking] celu: moc końcowa +1 (maks. 4)</style>\n[WhenUse] Jeśli własne HP wynosi poniżej 50% lub Rozdarta Barwa celu wynosi co najmniej 5, umiejętność zyskuje 1 dodatkową 3. monetę, a wszystkie monety zmieniają się: [SuperCoin]<style="highlight">\n- Przy trafieniu dodaną monetą losowo nakłada moc efektu [Laceration] lub [Sinking] równą (Rozdarta Barwa celu / 3) (maks. po 3, z zaokrągleniem w dół)</style>
259. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 146 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051503].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +2 [Sinking] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +2)<style="highlight"></style>
261. [Umiejętność 3 (×1) (ulepszenie 4) — moneta 3, efekt 3 — opis] <style="highlight">[OnSucceedAttack] [BearClawWoundAlly] 1 부여</style>
   źródło: Skills_personality-05.json :: dataList[id=1051503].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [BearClawWoundAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [BearClawWoundAlly]</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [BearClawWoundAlly] 1</style>
262. [Obrona (ulepszenia 1,4) — nazwa] 채색 준비
   źródło: Skills_personality-05.json :: dataList[id=1051504].levelList[level=1].name ; dataList[id=1051504].levelList[level=4].name
   kontekst: grzech: Lust · typ: obrona: kontra · moc bazowa: 4 · monety: 2 (+4)
   limit: do 40 znaków
   EN: Coloring Preparations
   PL: Przygotowania do barwienia
263. [Obrona (ulepszenie 1) — opis] [DuelCounter]\n자신에게 [FaubismMaskMeursault]이 있으면, 기본 위력 +2
   źródło: Skills_personality-05.json :: dataList[id=1051504].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [FaubismMaskMeursault]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [FaubismMaskMeursault] = 야수파 - 마스크 드 시앵 / Le Fauvisme - Masque de Chien
   EN: [DuelCounter]\nIf this unit has [FaubismMaskMeursault], Base Power +2
   PL: [DuelCounter]\nJeśli jednostka ma efekt [FaubismMaskMeursault]: moc bazowa +2
264. [Obrona (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051504].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1051504].levelList[level=4].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Obrona (ulepszenia 1,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Sinking] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051504].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1051504].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 1 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 1
266. [Obrona (ulepszenie 4) — opis] [DuelCounter]\n자신에게 [FaubismMaskMeursault]이 있으면, 기본 위력 +2\n<style="highlight">[WhenUse] 대상의 [Laceration]과 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-05.json :: dataList[id=1051504].levelList[level=4].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [FaubismMaskMeursault], [WhenUse], [Laceration], [Sinking]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [FaubismMaskMeursault] = 야수파 - 마스크 드 시앵 / Le Fauvisme - Masque de Chien; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [Sinking] = 침잠 / Sinking
   EN: [DuelCounter]\nIf this unit has [FaubismMaskMeursault], Base Power +2\n<style="highlight">[WhenUse] If target has 6+ ([Laceration] + [Sinking]), Coin Power +1</style>
   PL: [DuelCounter]\nJeśli jednostka ma efekt [FaubismMaskMeursault]: moc bazowa +2\n<style="highlight">[WhenUse] Jeśli suma efektów [Laceration] i [Sinking] celu wynosi min. 6: moc monety +1</style>
267. [Pasywka bojowa (od ulepszenia 1) — nazwa] 약지 야수파 스튜던트
   źródło: Passives.json :: dataList[id=1051502].name
   limit: do 40 znaków
   EN: The Ring Fauvist Student
   PL: Student fowizmu Serdecznego Palca
268. [Pasywka bojowa (od ulepszenia 1) — opis] 기본 스킬 적중 시 [BearClawWoundAlly] 1 부여\n- 이 효과는 스킬에서 부정적인 효과를 부여하는 것으로 취급됨\n\n턴 종료 시 이번 전투 동안 자신이 [BearClawWoundAlly]를 10 이상 부여했으면, [FaubismMaskMeursault] 얻음\n\n약지 야수파 도슨트 로쟈의 ‘크리틱’ 스킬 코인 시작 시, 약지 야수파 스튜던트 뫼르소가 [TestWaitingMeursault] 얻음
   źródło: Passives.json :: dataList[id=1051502].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [BearClawWoundAlly], [FaubismMaskMeursault], [TestWaitingMeursault]
   znaczenie tagów: [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [FaubismMaskMeursault] = 야수파 - 마스크 드 시앵 / Le Fauvisme - Masque de Chien; [TestWaitingMeursault] = 결점 보완 / Imperfections Addressed
   EN: On Hit with a Base Skill: Inflict 1 [BearClawWoundAlly]\n- This counts as "inflicting negative effects with the Skill"\n\nTurn End: If this unit has inflicted 10+ [BearClawWoundAlly] during this Encounter, gain [FaubismMaskMeursault]\n\nAt Coin Start of The Ring Fauvist Docent Rodion's "Critique" Skill, The Ring Fauvist Student Meursault gains [TestWaitingMeursault]
   PL: Przy trafieniu podstawową umiejętnością nakłada: [BearClawWoundAlly] 1\n- Ten efekt liczy się jako nakładanie negatywnego efektu umiejętnością\n\nNa koniec tury, jeśli łączna wartość efektu [BearClawWoundAlly] nałożonego przez tę jednostkę w tej walce wynosi min. 10, zyskuje: [FaubismMaskMeursault]\n\nPrzy rzucie monetą umiejętności ‘Krytyka’ Docenta fowizmu Serdecznego Palca Rodion Student fowizmu Serdecznego Palca Meursault zyskuje: [TestWaitingMeursault]
269. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Lust) — nazwa] 차오르는 영감
   źródło: Passives.json :: dataList[id=1051501].name
   limit: do 40 znaków
   EN: Welling Inspiration
   PL: Wzbierające natchnienie
270. [Pasywka bojowa (od ulepszenia 2, posiadane 4× Lust) — opis] 자신에게 [FaubismMaskMeursault]이 있으면, [BearClawWoundAlly] 부여량 +1\n\n자신이 [BearClawWoundAlly]를 4 부여 할 때마다, 정신력 5 회복 (턴당 2회)\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면, 다음 턴에 [HitDamageUp] 1 얻음 (턴당 1회)
   źródło: Passives.json :: dataList[id=1051501].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [FaubismMaskMeursault], [BearClawWoundAlly], [HitDamageUp]
   znaczenie tagów: [FaubismMaskMeursault] = 야수파 - 마스크 드 시앵 / Le Fauvisme - Masque de Chien; [BearClawWoundAlly] = 찢긴 색채 [루주] / Mauled Color [Rouge]; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: If this unit has [FaubismMaskMeursault], inflict +1 more [BearClawWoundAlly]\n\nEvery time this unit inflicts 4 [BearClawWoundAlly], heal 5 SP (2 times per turn)\n- If this unit's SP is at max, gain 1 [HitDamageUp] next turn when this unit heals SP with this effect (once per turn)
   PL: Jeśli jednostka ma efekt [FaubismMaskMeursault], nakładana wartość efektu [BearClawWoundAlly] +1\n\nZa każde 4 nałożone pkt efektu [BearClawWoundAlly] odzyskuje 5 pkt Poczytalności (2 razy na turę)\n- Jeśli przy tym odzyskiwaniu Poczytalność jednostki jest maksymalna, zyskuje na następną turę: [HitDamageUp] 1 (1 raz na turę)
271. [Pasywka wsparcia (od ulepszenia 3, posiadane 2× Lust, posiadane 1× Pride) — nazwa] 겹쳐 그린 상흔
   źródło: Passives.json :: dataList[id=1051521].name
   limit: do 40 znaków
   EN: Impastoed Scar
   PL: Blizna kładziona impastem
272. [Pasywka wsparcia (od ulepszenia 3, posiadane 2× Lust, posiadane 1× Pride) — opis] 속도가 가장 빠른 아군 1명이 공격 적중 시 대상의 부정적인 효과 2개당 [DefenseDown] 1 부여(턴당 최대 1회, 최대 3)
   źródło: Passives.json :: dataList[id=1051521].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [DefenseDown]
   znaczenie tagów: [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: 1 ally with the fastest Speed: On Hit, inflict 1 [DefenseDown] for every 2 types of negative effect on target (once per turn; max 3)
   PL: Gdy 1 sojusznik z najwyższą szybkością trafia atakiem, za każde 2 negatywne efekty celu nakłada: [DefenseDown] 1 (1 raz na turę, maks. 3)
273. [Kwestia głosowa [get_10515_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=get_10515_1].desc
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Kwestia głosowa [get_10515_1] (Identity Acquisition)] 기능보다 소재의 원본을 드러내는 방향으로. 겉면의 결착 염색 방식은 사후경련을 보다 돋보일 수 있게. 예. 피드백에 따라 결점을 보완하겠습니다. 도슨트님.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=get_10515_1].dlg
   limit: do 280 znaków
   EN: Prioritize the rawness of the medium over functionality, apply the bonding pigment in a way that accentuates the cadaveric spasms—Understood, Docent. The impressions highlighted in your feedback will all be addressed.
   PL: Eksponować oryginał materiału bardziej niż funkcję. Barwienie wiążące na powierzchni tak, by uwydatnić skurcze pośmiertne. Tak jest. Zgodnie z uwagami uzupełnię braki, pani Docent.
275. [Kwestia głosowa [lobby_morning_10515_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=lobby_morning_10515_1].desc
   (powtórzenie elementu 78 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Kwestia głosowa [lobby_morning_10515_1] (Morning Greeting)] 방혈을… 지켜보고 있었습니다. 밤에 채취한 소재를 자연스러운 방식으로 손질하기 위해선, 필히 거쳐야 할 작업이기에.\n서슬 푸른 빛을 갖춘 새벽과 아침 사이가, 이 작업에 가장 어울린다고 하시더군요. 그래서 늘 이 시간을 애용합니다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=lobby_morning_10515_1].dlg
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I was observing the... phlebotomization process. Material collected overnight necessitates this preliminary step before it can be conditioned in a more natural method.\nAccording to the lessons, the transitory span between dawn and sunrise is the most apt time to conduct this work, for the light takes on a razor-fine blue tone. That is why I make frequent use of it.
   PL: Obserwowałem… wykrwawianie. To etap, przez który trzeba przejść, by w naturalny sposób oprawić materiał pozyskany w nocy.\nPodobno do tej pracy najlepiej nadaje się czas między świtem a rankiem, gdy światło nabiera ostrego, sinego odcienia. Dlatego zawsze z niego korzystam.
277. [Kwestia głosowa [lobby_noon_10515_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=lobby_noon_10515_1].desc
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Kwestia głosowa [lobby_noon_10515_1] (Afternoon Greeting)] 익숙치 않으시다면, 식사간 저희의 작업을 지켜보는 건 권장드리지 않고 있습니다. 날 것의 느낌을 그대로 사용하기 위해, 어떠한 방부 처리나 방취 처리를 하지 않기 때문에… 아. 화장실은 바깥쪽입니다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=lobby_noon_10515_1].dlg
   limit: do 360 znaków
   EN: Observing our work process over a meal is generally not recommended to individuals unacquainted with our studio environment. To preserve the ingredients' raw purity, we refrain from processing them with antiseptics or deodorization chemicals, which means—ah. The restroom is outside.
   PL: Jeśli nie jest pan przyzwyczajony, nie zalecamy obserwowania naszej pracy podczas posiłku. Aby zachować surowość materiału, nie stosujemy żadnej konserwacji ani dezodoryzacji… Ach. Toaleta jest na zewnątrz.
279. [Kwestia głosowa [lobby_night_10515_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=lobby_night_10515_1].desc
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Kwestia głosowa [lobby_night_10515_1] (Evening Greeting)] 실례했습니다. 야작 중이었습니다만, 이렇게 늦게까지 계실 줄은. 오늘까지 마무리할 예정이었던 과제의 형태가 썩… 평가 기준에 맞지 않는 것 같아 조정중입니다.\n음. 괜찮은 것 같다, 라는 말씀은 감사하지만 그러한 주관적 평가를 기준으로 작업을 할 수는 없으므로.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=lobby_night_10515_1].dlg
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Pardon me. I was engaged in a late-night session refining my work and did not expect to see you here at this hour. This is the assignment to be completed today—I am applying some final revisions so that the outcome may be more... consistent with the evaluation criteria.\nMm. The evaluation "this looks fine" is appreciated. However, such a subjective assessment cannot serve as a standard for my work to continue.
   PL: Przepraszam. Pracowałem nocą, ale nie spodziewałem się, że zostanie pan do tak późna. Kształt zadania, które miałem ukończyć do dziś, nie wydaje się… zgodny z kryteriami oceny, więc go koryguję.\nHm. Dziękuję za słowa “chyba jest w porządku”, ale nie mogę opierać pracy na tak subiektywnej ocenie.
281. [Kwestia głosowa [smalltalk_10515_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=smalltalk_10515_1].desc
   (powtórzenie elementu 84 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Kwestia głosowa [smalltalk_10515_1] (Chatter #1)] 개인의 의견은 중요치 않습니다. 중요한 실책은 야수파의 전통에 반하는 형태의 과제를 수행했다는 것이겠죠.\n다른 동물의 소재로 보강했던 부분을 제거하고 원본의 힘줄을 여러겹 덧대어 보강해보도록 하겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=smalltalk_10515_1].dlg
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Subjectivity is not a matter of concern. The critical failing of my assignment was that it violated the traditional tenets of Fauvism.\nAny parts reinforced by materials taken from other animals will be removed and replaced with overlaid tendons from the primary ingredient.
   PL: Indywidualne zdanie nie ma znaczenia. Istotnym błędem było wykonanie zadania w formie sprzecznej z tradycją fowizmu.\nUsunę fragmenty wzmocnione materiałem z innych zwierząt i wzmocnię je kilkoma warstwami ścięgien z oryginału.
283. [Kwestia głosowa [smalltalk_10515_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=smalltalk_10515_2].desc
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Kwestia głosowa [smalltalk_10515_2] (Chatter #2)] 이론대로 잘 만들었지만, 강렬함이 부족하다. 서른일곱 번의 평가 중 스물한 번 기재된 평가입니다. 낙제를 받은 적은 없지만, 항상 모든 점수가 B-를 넘기기 어렵군요.\n이론과 평가 기준에 정확히 부합하는 작품이었습니다만, 어째서 이런 결과인지는 잘 알기 어렵습니다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=smalltalk_10515_2].dlg
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Good demonstration of art theory and practice, but lacks punch." 21 of 37 critiques of my work contained this evaluation. I haven't yet received a failing grade, but it is difficult to score above B- in all assignments.\nThis piece, too, was produced in perfect compliance with the required technique and review criteria—it is difficult to discern the reasoning behind this evaluation.
   PL: “Dobrze wykonane zgodnie z teorią, ale brak wyrazistości.” Ocena wpisana 21 razy na 37 ocen. Nigdy nie oblałem, ale niezmiennie trudno mi przekroczyć B- z jakiejkolwiek pracy.\nDzieło dokładnie spełniało teorię i kryteria oceny, więc trudno mi zrozumieć, skąd taki wynik.
285. [Kwestia głosowa [smalltalk_10515_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=smalltalk_10515_3].desc
   (powtórzenie elementu 88 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Kwestia głosowa [smalltalk_10515_3] (Chatter #3)] 유서 깊은 사조라는 것은 곧, 오랫동안 중심이 변하지 않았다는 것. 야수파가 칭송받는 이유 또한 그것에 기인할 것입니다.\n그렇다면 자연히, 여러 사조를 엮으려 시도 때도 없는 첨가를 하던 자의 사조는 훌륭하지 못한 것이 되겠군요.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=smalltalk_10515_3].dlg
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Fauvism is often described as a time-honored movement. This suggests that its foundations have remained stable for many years—this continuity likely underlies its acclaim.\nTherefore, the natural conclusion is that the movement practiced by the one who had attempted to overlay one over the other without regard for their defining principles must be deemed substandard at best.
   PL: Nurt o długiej tradycji to nurt, którego środek ciężkości długo się nie zmieniał. Z tego zapewne wynika także uznanie dla fowizmu.\nW takim razie nurt kogoś, kto bez przerwy coś dokładał, próbując splatać różne nurty, siłą rzeczy nie może być znakomity.
287. [Kwestia głosowa [smalltalk_10515_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=smalltalk_10515_4].desc
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
288. [Kwestia głosowa [smalltalk_10515_4] (Post-Uptie Chat 1)] 소재를 채취할 때는 충분히 소재의 생태를 관찰한 후에 시작하는 것이 좋습니다. 발을 딛을 때 흔들리는 가죽과 털의 유동성, 피식자를 노릴 때 드러내는 안광과 흘러내리는 타액.\n그리고, 포식자 앞에서 모든 것을 망연하게 포기한 골격의 늘어짐 따위를 말입니다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=smalltalk_10515_4].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When selecting the medium, it is paramount that its habitat is sufficiently observed prior to procurement. Subjects of interest may include the following: how its hide and fur move in accordance with ambulation, how its eyes and maw gleam and drool when stalking the prey...\nAnd how its body relaxes in surrender when faced with an inescapable predator.
   PL: Pozyskiwanie materiału najlepiej zaczynać po dostatecznej obserwacji jego zachowań. Płynność skóry i sierści, która drga przy stąpaniu, błysk oczu i ściekająca ślina, gdy upatruje ofiarę.\nA także zwiotczenie kośćca, który przed drapieżnikiem bezwolnie poddał się we wszystkim.
289. [Kwestia głosowa [smalltalk_10515_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=smalltalk_10515_5].desc
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Kwestia głosowa [smalltalk_10515_5] (Post-Uptie Chat 2)] 세상에 나쁜 개는 없습니다. 수많은 소재들을 다뤄보고, 다듬어보고, 입어본 경험에서 각인되어진 감상이죠.\n그 중 가장 아름답다고 일컬어지는 앞발의 거대하고 과감한 표현, 결심하고 도약하는 개의 아득거리는 치아를 핵심으로… 소개합니다. '가장 좋은 개.'
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=smalltalk_10515_5].dlg
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "There is no such thing as a bad dog." This is the impression I have gained over the course of working with, processing, and wearing countless iterations of the medium.\nIt is said that a canine's forepaw is the most beautiful, and its fangs the most fierce—my work invites you to observe the broad, bold strokes in the former... and the impression of a determined, decisive leap in the latter.\nI present... "Man's Best Dog."
   PL: Nie ma złych psów. To wrażenie wyryło się we mnie po doświadczeniu pracy z niezliczonymi materiałami, ich obróbki i noszenia.\nPrezentuję… dzieło, którego osią jest uważana za najpiękniejszą wielka, śmiała ekspresja przedniej łapy i błyskające zęby psa, który zdecydował się skoczyć. ‘Najlepszy pies.’
291. [Kwestia głosowa [neglect_10515_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=neglect_10515_1].desc
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
292. [Kwestia głosowa [neglect_10515_1] (Idle)] 소재의 결손 부위를 기워야겠군요. 근섬유 확장 및 유착 바늘의 물감도 재충전 해두어야 겠습니다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=neglect_10515_1].dlg
   limit: do 170 znaków
   EN: Any absent parts of the medium must be patched. Needles for myofiber expansion-and-adhesion must also be refilled with their paint.
   PL: Trzeba zszyć ubytki materiału. Należy też uzupełnić farbę w igłach do rozciągania i zrastania włókien mięśniowych.
293. [Kwestia głosowa [gacksung_10515_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=gacksung_10515_1].desc
   (powtórzenie elementu 96 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Kwestia głosowa [gacksung_10515_1] (Uptying)] 흠. 발톱 장식에 유격 없음. 먹이를 할퀴어 손아귀에 담으려는 격정… 느껴짐. 이번에 만들어낸 작품은 심사에 출품해도 좋겠군.\n…그런가. 이참에 다음 작품을 위해 새 소재를 채취하는 것이 나을지도.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=gacksung_10515_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hm. Loose claws: addressed. The excitement of the subject about to grip the prey in its claws: ... clearly communicated. This particular iteration is now worthy of submission for evaluation.\n... In that case, now would be the opportune time to collect new material for my next piece.
   PL: Hm. Zdobienie pazurów bez luzów. Gwałtowna chęć, by rozdrapać zdobycz i zamknąć ją w garści… wyczuwalna. To dzieło można zgłosić do oceny.\n…No tak. Może lepiej przy okazji pozyskać nowy materiał na następne dzieło.
295. [Kwestia głosowa [formation_10515_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=formation_10515_1].desc
   (powtórzenie elementu 98 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Kwestia głosowa [formation_10515_1] (Deployment)] 시연회의 일정이 잡혔습니까.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=formation_10515_1].dlg
   limit: do 120 znaków
   EN: I take it that we have a date for the trial exhibition.
   PL: Ustalono termin pokazu?
297. [Kwestia głosowa [battleentry_10515_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battleentry_10515_1].desc
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [Kwestia głosowa [battleentry_10515_1] (Stage Entry)] 엄중한 심사, 부탁드립니다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battleentry_10515_1].dlg
   limit: do 120 znaków
   EN: Requesting your most rigorous evaluation.
   PL: Proszę o surową ocenę.
299. [Kwestia głosowa [battle_select_10515_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_select_10515_1].desc
   (powtórzenie elementu 102 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Kwestia głosowa [battle_select_10515_1] (Viewed in Battle)] 먹잇감을 앞에 둔 개를 불러세우시면…!
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_select_10515_1].dlg
   limit: do 120 znaków
   EN: Tugging a hound's leash before its prey is—!
   PL: Odwoływać psa sprzed zdobyczy to…!
301. [Kwestia głosowa [battle_endcommand_10515_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_endcommand_10515_1].desc
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Kwestia głosowa [battle_endcommand_10515_1] (Commencing Attack)] 소바쥬(Sauvage)!
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_endcommand_10515_1].dlg
   limit: do 120 znaków
   EN: C'est sauvage!
   PL: Sauvage!
303. [Kwestia głosowa [battle_enemy_break_10515_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_enemy_break_10515_1].desc
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Kwestia głosowa [battle_enemy_break_10515_1] (Enemy Stagger)] 개라는 소재를 통달한다면,
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_enemy_break_10515_1].dlg
   limit: do 120 znaków
   EN: Once the canine material has been mastered,
   PL: Kto opanuje materiał zwany psem,
305. [Kwestia głosowa [battle_break_10515_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_break_10515_1].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Kwestia głosowa [battle_break_10515_1] (Staggered)] 윽, 과제가…
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_break_10515_1].dlg
   limit: do 120 znaków
   EN: Ngh, but the assignment—
   PL: Ugh, zadanie…
307. [Kwestia głosowa [battle_kill_10515_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_kill_10515_1].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Kwestia głosowa [battle_kill_10515_1] (Enemy Killed)] 다음엔, 당신을 소재로 써보고 싶습니다.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_kill_10515_1].dlg
   limit: do 120 znaków
   EN: I would like to work <i>with</i> you for my next project.
   PL: Następnym razem chciałbym użyć pana jako materiału.
309. [Kwestia głosowa [battle_dead_10515_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_dead_10515_1].desc
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [Kwestia głosowa [battle_dead_10515_1] (Death)] 죽음의 냄새가 난다 했더니… 제, 작품… 이었군요.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_dead_10515_1].dlg
   limit: do 120 znaków
   EN: The fetor of death... was myself as the artwork... all along.
   PL: Czułem zapach śmierci… To moje… dzieło.
311. [Kwestia głosowa [choice_success_p_10515_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=choice_success_p_10515_2].desc
   (powtórzenie elementu 114 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Kwestia głosowa [choice_success_p_10515_2] (Check Passed)] 이럴 땐, 꼬리 부분을 흔들어도 좋았겠군요.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=choice_success_p_10515_2].dlg
   limit: do 120 znaków
   EN: Perhaps the tail is to be wagged at such an occasion.
   PL: W takiej chwili można było pomachać ogonem.
313. [Kwestia głosowa [choice_fail_n_10515_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=choice_fail_n_10515_1].desc
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [Kwestia głosowa [choice_fail_n_10515_1] (Check Failed)] 죄송합니다. 제 소재와는 맞지 않군요.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=choice_fail_n_10515_1].dlg
   limit: do 120 znaków
   EN: Apologies. This does not align with my subject matter.
   PL: Przepraszam. Nie pasuje do mojego materiału.
315. [Kwestia głosowa [battle_clear_10515_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_clear_10515_1].desc
   (powtórzenie elementu 118 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
316. [Kwestia głosowa [battle_clear_10515_1] (Victory Cry)] 이번에도 합격점을 맞았습니다만, 점수가 높진 않았습니다. 거의 모든 피드백을 반영했다고 생각합니다만… 더 개선할 수 있는 방법이 떠오르지 않는 것이 문제군요.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_clear_10515_1].dlg
   limit: do 220 znaków
   EN: A passing grade, but not a good one. All of the feedback has already been applied, but the issue persists: I cannot think of additional ideas to improve this assignment.
   PL: Znów ocena pozytywna, ale niewysoka. Uważam, że uwzględniłem prawie wszystkie uwagi… Problem w tym, że nie przychodzi mi do głowy, jak jeszcze można to poprawić.
317. [Kwestia głosowa [battle_clear_ex_10515_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_clear_ex_10515_1].desc
   (powtórzenie elementu 120 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Kwestia głosowa [battle_clear_ex_10515_1] (Extra Conditions Fulfilled)] B+… 미묘하지만 분명하게, 한 발자국 나아갔군요. 어떤 요소가 평가 점수를 높였을지 분석할 시간이 필요할 것 같습니다.\n…흠. 전투 도중 잠시 이성을 잃고 몰입한 적이 있습니다만, 그 때의 기억이 온전치 않아 아쉽군요.
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_clear_ex_10515_1].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: B+... That is indeed a step forward, however small it may be. I must conduct an analysis of this performance to identify the causes of this elevated scoring.\n... Hm, I did briefly lose my reason and enter the proverbial "zone" mid-battle. It is a shame that I cannot fully recall the memories of that experience.
   PL: B+… Nieznacznie, lecz wyraźnie, krok naprzód. Potrzebuję czasu, by przeanalizować, który element podniósł ocenę.\n…Hm. W trakcie walki na chwilę straciłem rozsądek i zatraciłem się w niej, ale szkoda, że nie pamiętam tego w całości.
319. [Kwestia głosowa [battle_defeat_10515_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_defeat_10515_1].desc
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Kwestia głosowa [battle_defeat_10515_1] (Defeat Wail)] C+… 아, 도슨트님. 실례가 되지 않는다면 이번 평가에 대한 첨언을… <color=#923838>하, 자기는 틀에 딱딱 맞춘 작품이 정말… 야성을 나타낼 수 있다고 생각해?</color> 그렇게 느끼신 부분에 대해 말씀해주시면, 다음엔 그 부분을 정량적으로… <color=#923838>아. 됐어. 모르겠으면 짐승들이랑 같이 동물원에서 살아보던가.</color>
   źródło: PersonalityVoiceDlg/Voice_Meursault_Rings_10515.json :: dataList[id=battle_defeat_10515_1].dlg
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <color=#923838>, </color>
   EN: C+... Ah, Docent. If I may... Could you provide additional elaboration on your evaluation of my— <color=#923838>*sigh* Darling, lemme ask ya one thing—just <i>what</i> part of an art that so obediently conforms to the mold do ya think demonstrates the concept of <i>le Fauve</i>?</color> If you would so graciously indicate the precise aspects your evaluation addresses, then I will better them by a quantifiable measure of— <color=#923838>Ugh, forget it. If ya really, really don't get it, why don'tcha try rolling in the mud with zoo animals?</color>
   PL: C+… Ach, pani Docent. Jeśli nie byłoby to nietaktem, prosiłbym o uzupełnienie tej oceny… <color=#923838>Ha, skarbie, naprawdę myślisz, że dzieło dopasowane co do milimetra do formy może wyrazić dzikość?</color> Gdyby zechciała pani wskazać, które elementy budzą takie wrażenie, następnym razem ilościowo… <color=#923838>Ach. Daj spokój. Jak nie rozumiesz, zamieszkaj w zoo razem ze zwierzakami.</color>

## [?] A Moonlit Farewell to Home — Meursault — 고향을 떠나야 했던 어느 밤
- ID Tożsamości: `40501` (plik: `Personalities.json`)

321. [Karta Tożsamości — tytuł] 고향을 떠나야 했던 어느 밤
   źródło: Personalities.json :: dataList[id=40501].title
   limit: do 40 znaków
   EN: A Moonlit Farewell to Home
   PL: Noc, gdy trzeba było opuścić dom
322. [Karta Tożsamości — nazwa] 뫼르소
   źródło: Personalities.json :: dataList[id=40501].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Karta Tożsamości — opis] 사영 전투][투전 영사 - 경험기억 한정 보상으로 획득
   źródło: Personalities.json :: dataList[id=40501].desc
   limit: do 120 znaków
   EN: Reflectrial][lairtcelfeR - Mnestic Experience Limited Reward
   PL: Bój odbić][ićbdo jóB - nagroda limitowana z Pamięci doświadczeń
324. [Karta Tożsamości — nazwa projekcji wyglądu] [외형 투영] 고향을 떠나야 했던 어느 밤
   źródło: Personalities.json :: dataList[id=40501].skinItemTitle
   limit: do 50 znaków
   EN: [Façade] A Moonlit Farewell to Home
   PL: [Projekcja] Noc, gdy trzeba było opuścić dom
325. [Karta Tożsamości — opis projekcji wyglądu] 사영 전투][투전 영사 - 경험기억 한정 보상으로 획득
   źródło: Personalities.json :: dataList[id=40501].skinItemDesc
   (powtórzenie elementu 323 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [?] Perky Penguins Sinnerling — Meursault — 펭귄반 수감생
- ID Tożsamości: `400029` (plik: `Personalities-x1p1c1.json`)

326. [Karta Tożsamości — tytuł] 펭귄반 수감생
   źródło: Personalities-x1p1c1.json :: dataList[id=400029].title
   limit: do 40 znaków
   EN: Perky Penguins Sinnerling
   PL: Grzeszniczek z grupy Pingwinków
327. [Karta Tożsamości — nazwa] 뫼르소
   źródło: Personalities-x1p1c1.json :: dataList[id=400029].name
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [Karta Tożsamości — nazwa z tytułem] 뫼르소
   źródło: Personalities-x1p1c1.json :: dataList[id=400029].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Karta Tożsamości — opis] 뫼르소의 ??? 인격
   źródło: Personalities-x1p1c1.json :: dataList[id=400029].desc
   limit: do 120 znaków
   EN: Meursault's ??? Identity
   PL: Tożsamość nr ???: Meursault
