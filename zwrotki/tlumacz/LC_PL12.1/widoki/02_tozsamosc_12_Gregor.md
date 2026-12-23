# Grzesznik #12: Gregor — Tożsamości, umiejętności, pasywki i głos — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Gregor** (그레고르) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [?] Haute Couture:: Le Rouge B2F Skein Nest — Gregor — 오트쿠튀르:: 르루주 B2F 타래둥지
- ID Tożsamości: `11217` (plik: `Personalities.json`)

1. [Karta Tożsamości — tytuł] 오트쿠튀르::\n르루주 B2F 타래둥지
   źródło: Personalities.json :: dataList[id=11217].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haute Couture::\nLe Rouge\nB2F\nSkein Nest
   PL: Haute Couture::\nGniazdo Kłębków Le Rouge, poziom -2
2. [Karta Tożsamości — nazwa] 그레고르
   źródło: Personalities.json :: dataList[id=11217].name
   limit: do 40 znaków
   EN: Gregor
   PL: Gregor
3. [Karta Tożsamości — nazwa z tytułem] 그레고르
   źródło: Personalities.json :: dataList[id=11217].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 그레고르의 열일곱번째 인격
   źródło: Personalities.json :: dataList[id=11217].desc
   limit: do 120 znaków
   EN: Gregor's 17th Identity
   PL: Siedemnasta Tożsamość Gregora
5. [Umiejętność powiązana 1121701 (ulepszenia 1,2,4) — nazwa] 맥동하는 실
   źródło: Skills_personality-12.json :: dataList[id=1121701].levelList[level=1].name ; dataList[id=1121701].levelList[level=2].name ; dataList[id=1121701].levelList[level=4].name
   limit: do 40 znaków
   EN: Pulsating Thread
   PL: Pulsująca nić
6. [Umiejętność powiązana 1121701 (ulepszenie 1) — opis] [StartBattle] [RougeGregLink]을 보유한 아군의 체력을 해당 아군의 최대 체력의 10%만큼 회복시킴 (턴당 1회)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수가 5 미만이면, 최대 체력의 2 x (5 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 5로 증가
   źródło: Skills_personality-12.json :: dataList[id=1121701].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [RougeGregLink], [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [RougeGregLink] = 이어진 실 / Thread Tether; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [StartBattle] Heal 10% HP for the ally that has [RougeGregLink] (once per turn)\n[WhenUse] At fewer than 5 [ChargeRougeAlly] Count, consume (2 x (5 - current [ChargeRougeAlly] Count))% HP to raise [ChargeRougeAlly] Count to 5
   PL: [StartBattle] Sojusznik z efektem [RougeGregLink] odzyskuje HP równe 10% swoich maks. HP (1 raz na turę)\n[WhenUse] Jeśli [ChargeRougeAlly] na sobie ma licznik poniżej 5, zużywa HP równe 2 x (5 - obecny licznik [ChargeRougeAlly])% maks. HP i podnosi licznik [ChargeRougeAlly] do 5
7. [Umiejętność powiązana 1121701 (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121701].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1121701].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1121701].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +2 [ChargeRougeAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +2)
8. [Umiejętność powiązana 1121701 (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121701].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1121701].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1121701].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
9. [Umiejętność powiązana 1121701 (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121701].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1121701].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1121701].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
10. [Umiejętność powiązana 1121701 (ulepszenie 2) — opis] [StartBattle] [RougeGregLink]을 보유한 아군의 체력을 해당 아군의 최대 체력의 10%만큼 회복시킴 (턴당 1회)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수가 5 미만이면, 최대 체력의 2 x (5 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 5로 증가\n<style="highlight">[WhenUse] 대상의 [Laceration] 위력이 6 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-12.json :: dataList[id=1121701].levelList[level=2].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [RougeGregLink], [WhenUse], [ChargeRougeAlly], [Laceration]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [RougeGregLink] = 이어진 실 / Thread Tether; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation; [Laceration] = 출혈 / Bleed
   EN: [StartBattle] Heal 10% HP for the ally that has [RougeGregLink] (once per turn)\n[WhenUse] At fewer than 5 [ChargeRougeAlly] Count, consume (2 x (5 - current [ChargeRougeAlly] Count))% HP to raise [ChargeRougeAlly] Count to 5\n<style="highlight">[WhenUse] If target has 6+ [Laceration] Potency, Coin Power +1</style>
   PL: [StartBattle] Sojusznik z efektem [RougeGregLink] odzyskuje HP równe 10% swoich maks. HP (1 raz na turę)\n[WhenUse] Jeśli [ChargeRougeAlly] na sobie ma licznik poniżej 5, zużywa HP równe 2 x (5 - obecny licznik [ChargeRougeAlly])% maks. HP i podnosi licznik [ChargeRougeAlly] do 5\n<style="highlight">[WhenUse] Jeśli [Laceration] celu ma moc co najmniej 6: moc monety +1</style>
11. [Umiejętność powiązana 1121701 (ulepszenie 4) — opis] [StartBattle] [RougeGregLink]을 보유한 아군의 체력을 해당 아군의 최대 체력의 10%만큼 회복시킴 (턴당 1회)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수가 5 미만이면, 최대 체력의 2 x (5 - 현재 [ChargeRougeAlly] 횟수)%만큼 체력을 소모하여 [ChargeRougeAlly] 횟수가 5로 증가\n<style="highlight">[WhenUse] 자신의 [ChargeRougeAlly] 위력 2당 최종 위력 +1 (최대 2)</style>\n[WhenUse] 대상의 [Laceration] 위력이 6 이상이면, 코인 위력 +1
   źródło: Skills_personality-12.json :: dataList[id=1121701].levelList[level=4].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [RougeGregLink], [WhenUse], [ChargeRougeAlly], [Laceration]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [RougeGregLink] = 이어진 실 / Thread Tether; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation; [Laceration] = 출혈 / Bleed
   EN: [StartBattle] Heal 10% HP for the ally that has [RougeGregLink] (once per turn)\n[WhenUse] At fewer than 5 [ChargeRougeAlly] Count, consume (2 x (5 - current [ChargeRougeAlly] Count))% HP to raise [ChargeRougeAlly] Count to 5\n<style="highlight">[WhenUse] Final Power +1 for every 2 [ChargeRougeAlly] Potency on self (max 2)</style>\n[WhenUse] If target has 6+ [Laceration] Potency, Coin Power +1
   PL: [StartBattle] Sojusznik z efektem [RougeGregLink] odzyskuje HP równe 10% swoich maks. HP (1 raz na turę)\n[WhenUse] Jeśli [ChargeRougeAlly] na sobie ma licznik poniżej 5, zużywa HP równe 2 x (5 - obecny licznik [ChargeRougeAlly])% maks. HP i podnosi licznik [ChargeRougeAlly] do 5\n<style="highlight">[WhenUse] Moc końcowa +1 za każde 2 punkty mocy [ChargeRougeAlly] na sobie (maks. 2)</style>\n[WhenUse] Jeśli [Laceration] celu ma moc co najmniej 6: moc monety +1
12. [Umiejętność powiązana 1121702 (ulepszenia 1,2,4) — nazwa] 원망과 욕망을 한 가닥에
   źródło: Skills_personality-12.json :: dataList[id=1121702].levelList[level=1].name ; dataList[id=1121702].levelList[level=2].name ; dataList[id=1121702].levelList[level=4].name
   limit: do 60 znaków
   EN: Yearning and Desire into a Single Strand
   PL: Pragnienie i żądza w jednym włóknie
13. [Umiejętność powiązana 1121702 (ulepszenie 1) — opis] [StartBattle] [RougeGregLink]을 보유한 아군의 [Charge] 횟수 4 증가 (턴당 1회)\n[StartBattle] 자신을 포함한 르루주 소속 또는 색욕 스킬을 장착한 모든 아군 인격에게 [AttackUp] 1 부여 (턴당 1회)\n\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 4 소모하여 최종 위력 +1
   źródło: Skills_personality-12.json :: dataList[id=1121702].levelList[level=1].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [RougeGregLink], [Charge], [AttackUp], [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [RougeGregLink] = 이어진 실 / Thread Tether; [Charge] = 충전 / Charge; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [StartBattle] Apply +4 [Charge] Count on allies that have [RougeGregLink] (once per turn)\n[StartBattle] Apply 1 [AttackUp] on all "Le Rouge" allied Identities or allied Identities that have equipped Lust Skills (including this unit; once per turn)\n\n[WhenUse] Consume 4 [ChargeRougeAlly] Count to gain Final Power +1
   PL: [StartBattle] Sojusznik z efektem [RougeGregLink]: [Charge] (licznik +4) (1 raz na turę)\n[StartBattle] Nakłada: [AttackUp] 1 na wszystkie sojusznicze Tożsamości Le Rouge lub z umiejętnością Żądzy, wliczając tę jednostkę (1 raz na turę)\n\n[WhenUse] Zużywa: [ChargeRougeAlly] (licznik 4), by zyskać moc końcową +1
14. [Umiejętność powiązana 1121702 (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 3 증가
   źródło: Skills_personality-12.json :: dataList[id=1121702].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1121702].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1121702].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +3 [ChargeRougeAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +3)
15. [Umiejętność powiązana 1121702 (ulepszenia 1,2,4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121702].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1121702].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1121702].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
16. [Umiejętność powiązana 1121702 (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 3 증가
   źródło: Skills_personality-12.json :: dataList[id=1121702].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1121702].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1121702].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
17. [Umiejętność powiązana 1121702 (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121702].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1121702].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1121702].levelList[level=4].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Umiejętność powiązana 1121702 (ulepszenie 2) — opis] [StartBattle] [RougeGregLink]을 보유한 아군의 [Charge] 횟수 4 증가 (턴당 1회)\n[StartBattle] 자신을 포함한 르루주 소속 또는 색욕 스킬을 장착한 모든 아군 인격에게 [AttackUp] 1 부여 (턴당 1회)\n\n<style="highlight">[WhenUse] 대상의 [Laceration] 위력 6당 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 4 소모하여 최종 위력 +1
   źródło: Skills_personality-12.json :: dataList[id=1121702].levelList[level=2].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [RougeGregLink], [Charge], [AttackUp], [WhenUse], [Laceration], [ChargeRougeAlly]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [RougeGregLink] = 이어진 실 / Thread Tether; [Charge] = 충전 / Charge; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [StartBattle] Apply +4 [Charge] Count on allies that have [RougeGregLink] (once per turn)\n[StartBattle] Apply 1 [AttackUp] on all "Le Rouge" allied Identities or allied Identities that have equipped Lust Skills (including this unit; once per turn)\n\n<style="highlight">[WhenUse] Coin Power +1 for every 6 [Laceration] Potency on target (max 2)</style>\n[WhenUse] Consume 4 [ChargeRougeAlly] Count to gain Final Power +1
   PL: [StartBattle] Sojusznik z efektem [RougeGregLink]: [Charge] (licznik +4) (1 raz na turę)\n[StartBattle] Nakłada: [AttackUp] 1 na wszystkie sojusznicze Tożsamości Le Rouge lub z umiejętnością Żądzy, wliczając tę jednostkę (1 raz na turę)\n\n<style="highlight">[WhenUse] Moc monety +1 za każde 6 punktów mocy [Laceration] celu (maks. 2)</style>\n[WhenUse] Zużywa: [ChargeRougeAlly] (licznik 4), by zyskać moc końcową +1
19. [Umiejętność powiązana 1121702 (ulepszenie 4) — opis] [StartBattle] [RougeGregLink]을 보유한 아군의 [Charge] 횟수 4 증가 (턴당 1회)\n[StartBattle] 자신을 포함한 르루주 소속 또는 색욕 스킬을 장착한 모든 아군 인격에게 [AttackUp] 1 부여 (턴당 1회)\n\n<style="highlight">[WhenUse] 자신의 [ChargeRougeAlly] 위력 2당 최종 위력 +1 (최대 2)</style>\n[WhenUse] 대상의 [Laceration] 위력 6당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수를 4 소모하여 최종 위력 +1
   źródło: Skills_personality-12.json :: dataList[id=1121702].levelList[level=4].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [StartBattle], [RougeGregLink], [Charge], [AttackUp], [WhenUse], [ChargeRougeAlly], [Laceration]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [RougeGregLink] = 이어진 실 / Thread Tether; [Charge] = 충전 / Charge; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation; [Laceration] = 출혈 / Bleed
   EN: [StartBattle] Apply +4 [Charge] Count on allies that have [RougeGregLink] (once per turn)\n[StartBattle] Apply 1 [AttackUp] on all "Le Rouge" allied Identities or allied Identities that have equipped Lust Skills (including this unit; once per turn)\n\n<style="highlight">[WhenUse] Final Power +1 for every 2 [ChargeRougeAlly] Potency on self (max 2)</style>\n[WhenUse] Coin Power +1 for every 6 [Laceration] Potency on target (max 2)\n[WhenUse] Consume 4 [ChargeRougeAlly] Count to gain Final Power +1
   PL: [StartBattle] Sojusznik z efektem [RougeGregLink]: [Charge] (licznik +4) (1 raz na turę)\n[StartBattle] Nakłada: [AttackUp] 1 na wszystkie sojusznicze Tożsamości Le Rouge lub z umiejętnością Żądzy, wliczając tę jednostkę (1 raz na turę)\n\n<style="highlight">[WhenUse] Moc końcowa +1 za każde 2 punkty mocy [ChargeRougeAlly] na sobie (maks. 2)</style>\n[WhenUse] Moc monety +1 za każde 6 punktów mocy [Laceration] celu (maks. 2)\n[WhenUse] Zużywa: [ChargeRougeAlly] (licznik 4), by zyskać moc końcową +1
20. [Umiejętność powiązana 1121703 (ulepszenia 3–4) — nazwa] 찬란하게 엉킨 실
   źródło: Skills_personality-12.json :: dataList[id=1121703].levelList[level=3].name ; dataList[id=1121703].levelList[level=4].name
   limit: do 40 znaków
   EN: A Radiant Tangle of Thread
   PL: Olśniewająco splątana nić
21. [Umiejętność powiązana 1121703 (ulepszenie 3) — opis] [StartBattle] 자신과 [RougeGregLink]을 보유한 아군에게 [AttackUp] 2 부여\n[StartBattle] [RougeGregLink]을 보유한 아군에게 [Enhancement] 2, [RougeGregAutoHeal] 3 부여 (턴당 2회)\n- 르루주 소속이면, [AttackDmgUp] 2 추가 부여\n\n[WhenUse] 자신의 [ChargeRougeAlly] 위력이 2 이상이면, 최종 위력 +1\n[WhenUse] 대상의 [Laceration] 위력이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [RougeGregWarmUp] 1당 피해량 +30%\n\n[EndSkill] 자신의 [ChargeRougeAlly] 횟수를 최대 15까지 소모하여 [RougeGregLink]을 보유한 아군에게 소모값만큼 [Charge] 횟수 부여\n- 이 효과로 대상의 최대 [Charge] 횟수를 초과했으면, 대상의 최대 체력의 (초과값)%만큼 대상의 체력 회복
   źródło: Skills_personality-12.json :: dataList[id=1121703].levelList[level=3].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [RougeGregLink], [AttackUp], [Enhancement], [RougeGregAutoHeal], [AttackDmgUp], [WhenUse], [ChargeRougeAlly], [Laceration], [RougeGregWarmUp], [EndSkill], [Charge]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [RougeGregLink] = 이어진 실 / Thread Tether; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Enhancement] = 공격 위력 증가 / Attack Power Up; [RougeGregAutoHeal] = 스티치 / Stitched; [AttackDmgUp] = 피해량 증가 / Damage Up; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation …
   EN: [StartBattle] Apply 2 [AttackUp] on self and the ally that has [RougeGregLink]\n[StartBattle] Apply 2 [Enhancement] and 3 [RougeGregAutoHeal] on the ally that has [RougeGregLink] (2 times per turn)\n- If the said ally is "Le Rouge", apply 2 [AttackDmgUp] additionally\n\n[WhenUse] At 2+ [ChargeRougeAlly] Potency, Final Power +1\n[WhenUse] If target has 6+ [Laceration] Potency, Coin Power +1\n[WhenUse] Deal +30% damage for every [RougeGregWarmUp] on self\n\n[EndSkill] Consume up to 15 [ChargeRougeAlly] Count on self to apply +([ChargeRougeAlly] Count consumed) [Charge] Count on the ally that has [RougeGregLink]\n- If target gained [Charge] Count beyond its max cap via this effect, heal (surplus Count)% HP on target
   PL: [StartBattle] Nakłada: [AttackUp] 2 na siebie i sojusznika z efektem [RougeGregLink]\n[StartBattle] Nakłada na sojusznika z efektem [RougeGregLink]: [Enhancement] 2, [RougeGregAutoHeal] 3 (2 razy na turę)\n- Sojusznik z Le Rouge dodatkowo: [AttackDmgUp] 2\n\n[WhenUse] Jeśli [ChargeRougeAlly] na sobie ma moc co najmniej 2: moc końcowa +1\n[WhenUse] Jeśli [Laceration] celu ma moc co najmniej 6: moc monety +1\n[WhenUse] Obrażenia +30% za każdy punkt efektu [RougeGregWarmUp] na sobie\n\n[EndSkill] Zużywa: [ChargeRougeAlly] (licznik do 15) i nakłada na sojusznika z efektem [RougeGregLink]: [Charge] (licznik + zużyta wartość)\n- Jeśli przekroczy to maks. licznik [Charge] celu, cel odzyskuje HP równe (nadwyżka)% swoich maks. HP
22. [Umiejętność powiązana 1121703 (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수 8 증가
   źródło: Skills_personality-12.json :: dataList[id=1121703].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1121703].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Gain +8 [ChargeRougeAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeRougeAlly] (licznik +8)
23. [Umiejętność powiązana 1121703 (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [DefenseDown] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121703].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1121703].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DefenseDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [OnSucceedAttack] Inflict 1 [DefenseDown]
   PL: [OnSucceedAttack] Nakłada: [DefenseDown] 1
24. [Umiejętność powiązana 1121703 (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_personality-12.json :: dataList[id=1121703].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1121703].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Umiejętność powiązana 1121703 (ulepszenie 4) — opis] [StartBattle] 자신과 [RougeGregLink]을 보유한 아군에게 [AttackUp] 2 부여\n[StartBattle] [RougeGregLink]을 보유한 아군에게 [Enhancement] 2, [RougeGregAutoHeal] 3 부여 (턴당 2회)\n- 르루주 소속이면, [AttackDmgUp] 2 추가 부여\n\n[WhenUse] 자신의 [ChargeRougeAlly] 위력 2당 최종 위력 +1 (최대 3)\n[WhenUse] 대상의 [Laceration] 위력 6당 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [RougeGregWarmUp] 1당 피해량 +30%\n\n[EndSkill] 자신의 [ChargeRougeAlly] 횟수를 최대 15까지 소모하여 [RougeGregLink]을 보유한 아군에게 소모값만큼 [Charge] 횟수 부여\n- 이 효과로 대상의 최대 [Charge] 횟수를 초과했으면, 대상의 최대 체력의 (초과값)%만큼 대상의 체력 회복
   źródło: Skills_personality-12.json :: dataList[id=1121703].levelList[level=4].desc
   limit: do 940 znaków
   tokeny: zachowaj dokładnie: \n, [StartBattle], [RougeGregLink], [AttackUp], [Enhancement], [RougeGregAutoHeal], [AttackDmgUp], [WhenUse], [ChargeRougeAlly], [Laceration], [RougeGregWarmUp], [EndSkill], [Charge]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]; [RougeGregLink] = 이어진 실 / Thread Tether; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Enhancement] = 공격 위력 증가 / Attack Power Up; [RougeGregAutoHeal] = 스티치 / Stitched; [AttackDmgUp] = 피해량 증가 / Damage Up; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation …
   EN: [StartBattle] Apply 2 [AttackUp] on self and the ally that has [RougeGregLink]\n[StartBattle] Apply 2 [Enhancement] and 3 [RougeGregAutoHeal] on the ally that has [RougeGregLink] (2 times per turn)\n- If the said ally is "Le Rouge", apply 2 [AttackDmgUp] additionally\n\n[WhenUse] Final Power +1 for every 2 [ChargeRougeAlly] Potency on self (max 3)\n[WhenUse] Coin Power +1 for every 6 [Laceration] Potency on target (max 2)\n[WhenUse] Deal +30% damage for every [RougeGregWarmUp] on self\n\n[EndSkill] Consume up to 15 [ChargeRougeAlly] Count on self to apply +([ChargeRougeAlly] Count consumed) [Charge] Count on the ally that has [RougeGregLink]\n- If target gained [Charge] Count beyond its max cap via this effect, heal (surplus Count)% HP on target
   PL: [StartBattle] Nakłada: [AttackUp] 2 na siebie i sojusznika z efektem [RougeGregLink]\n[StartBattle] Nakłada na sojusznika z efektem [RougeGregLink]: [Enhancement] 2, [RougeGregAutoHeal] 3 (2 razy na turę)\n- Sojusznik z Le Rouge dodatkowo: [AttackDmgUp] 2\n\n[WhenUse] Moc końcowa +1 za każde 2 punkty mocy [ChargeRougeAlly] na sobie (maks. 3)\n[WhenUse] Moc monety +1 za każde 6 punktów mocy [Laceration] celu (maks. 2)\n[WhenUse] Obrażenia +30% za każdy punkt efektu [RougeGregWarmUp] na sobie\n\n[EndSkill] Zużywa: [ChargeRougeAlly] (licznik do 15) i nakłada na sojusznika z efektem [RougeGregLink]: [Charge] (licznik + zużyta wartość)\n- Jeśli przekroczy to maks. licznik [Charge] celu, cel odzyskuje HP równe (nadwyżka)% swoich maks. HP
26. [Umiejętność powiązana 1121704 (ulepszenia 1,4) — nazwa] 실 엮기
   źródło: Skills_personality-12.json :: dataList[id=1121704].levelList[level=1].name ; dataList[id=1121704].levelList[level=4].name
   limit: do 40 znaków
   EN: Where the Thread Entwines
   PL: Splatanie nici
27. [Umiejętność powiązana 1121704 (ulepszenie 1) — opis] [CanDuelGuard]\n[SupportAlly]\n아군을 지정했으면, 이 스킬로 [CantDuel]\n\n[StartBattle] [RougeGregAutoHeal] 2 얻음 (턴당 1회)\n[StartBattle] 자신의 [ChargeRougeAlly] 횟수 4 증가 (턴당 2회)\n[StartBattle] 아군을 지정했으면, 대상 아군에게 ‘매듭 짓기’ 사용 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121704].levelList[level=1].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [SupportAlly], [CantDuel], [StartBattle], [RougeGregAutoHeal], [ChargeRougeAlly]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [SupportAlly] = 양극성 / Duality; [CantDuel] = [합 불가능] / [Unclashable]; [StartBattle] = [전투 시작시] / [Combat Start]; [RougeGregAutoHeal] = 스티치 / Stitched; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [CanDuelGuard]\n[SupportAlly]\nIf this Skill targeted an ally, this Skill becomes [CantDuel]\n\n[StartBattle] Gain 2 [RougeGregAutoHeal] (once per turn)\n[StartBattle] Gain +4 [ChargeRougeAlly] Count (2 times per turn)\n[StartBattle] If this Skill targeted an ally, use the "Tying Up Loose Ends" Skill on the targeted ally (once per turn)
   PL: [CanDuelGuard]\n[SupportAlly]\nPo wskazaniu sojusznika tą umiejętnością: [CantDuel]\n\n[StartBattle] Zyskuje: [RougeGregAutoHeal] 2 (1 raz na turę)\n[StartBattle] Zyskuje: [ChargeRougeAlly] (licznik +4) (2 razy na turę)\n[StartBattle] Po wskazaniu sojusznika używa na nim ‘Wiązania węzła’ (1 raz na turę)
28. [Umiejętność powiązana 1121704 (ulepszenia 1,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-12.json :: dataList[id=1121704].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1121704].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
29. [Umiejętność powiązana 1121704 (ulepszenie 4) — opis] [CanDuelGuard]\n[SupportAlly]\n아군을 지정했으면, 이 스킬로 [CantDuel]\n\n[StartBattle] [RougeGregAutoHeal] 2 얻음 (턴당 1회)\n<style="highlight">[StartBattle] 자신을 포함한 색욕 스킬을 장착한 모든 아군 인격에게 [Charge] 횟수 2 부여 (턴당 1회)</style>\n[StartBattle] 자신의 [ChargeRougeAlly] 횟수 4 증가 (턴당 2회)\n[StartBattle] 아군을 지정했으면, 대상 아군에게 ‘매듭 짓기’ 사용 (턴당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121704].levelList[level=4].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [SupportAlly], [CantDuel], [StartBattle], [RougeGregAutoHeal], [Charge], [ChargeRougeAlly]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [SupportAlly] = 양극성 / Duality; [CantDuel] = [합 불가능] / [Unclashable]; [StartBattle] = [전투 시작시] / [Combat Start]; [RougeGregAutoHeal] = 스티치 / Stitched; [Charge] = 충전 / Charge; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [CanDuelGuard]\n[SupportAlly]\nIf this Skill targeted an ally, this Skill becomes [CantDuel]\n\n[StartBattle] Gain 2 [RougeGregAutoHeal] (once per turn)\n<style="highlight">[StartBattle] Apply +2 [Charge] Count on all allied Identities that have equipped Lust Skills (including this unit; once per turn)</style>\n[StartBattle] Gain +4 [ChargeRougeAlly] Count (2 times per turn)\n[StartBattle] If this Skill targeted an ally, use the "Tying Up Loose Ends" Skill on the targeted ally (once per turn)
   PL: [CanDuelGuard]\n[SupportAlly]\nPo wskazaniu sojusznika tą umiejętnością: [CantDuel]\n\n[StartBattle] Zyskuje: [RougeGregAutoHeal] 2 (1 raz na turę)\n<style="highlight">[StartBattle] Nakłada: [Charge] (licznik +2) na wszystkie sojusznicze Tożsamości z umiejętnością Żądzy, wliczając tę jednostkę (1 raz na turę)</style>\n[StartBattle] Zyskuje: [ChargeRougeAlly] (licznik +4) (2 razy na turę)\n[StartBattle] Po wskazaniu sojusznika używa na nim ‘Wiązania węzła’ (1 raz na turę)
30. [Umiejętność powiązana 1121705 (ulepszenie 1) — nazwa] 매듭 짓기
   źródło: Skills_personality-12.json :: dataList[id=1121705].levelList[level=1].name
   limit: do 40 znaków
   EN: Tying Up Loose Ends
   PL: Wiązanie węzła
31. [Umiejętność powiązana 1121705 (ulepszenie 1) — opis] [CantIdentify]\n[CantDuel]\n이 스킬은 아래 효과가 적용됨\n- 수비 스킬을 발동시키지 않음\n- 외부 효과로 재사용할 수 없음\n- 공격이 적중하지 않음\n\n[BeforeUse] 대상이 아군이면, 자신의 '실'을 변경함\n- [RougeGregRed] -> [RougeGregYellow]\n- [RougeGregYellow] -> [RougeGregBlue]\n- [RougeGregBlue] -> [RougeGregRed]\n\n[WhenUse] 자신이 보유한 실이 없으면, [RougeGregRed] 얻음\n\n[EndSkill] 대상이 아군이면, [RougeGregLink]을 부여하고 자신이 현재 보유한 효과에 따라 아래 효과 발동\n- [RougeGregRed] : 대상의 [Charge] 횟수 6 증가\n- [RougeGregYellow] : [Enhancement] 1, [AttackDmgUp] 1 부여\n- [RougeGregBlue] : 자신과 대상의 각 최대 체력의 15% 회복
   źródło: Skills_personality-12.json :: dataList[id=1121705].levelList[level=1].desc
   limit: do 930 znaków
   tokeny: zachowaj dokładnie: \n, [CantIdentify], [CantDuel], [BeforeUse], [RougeGregRed], [RougeGregYellow], [RougeGregBlue], [WhenUse], [EndSkill], [RougeGregLink], [Charge], [Enhancement], [AttackDmgUp]
   znaczenie tagów: [CantIdentify] = [피아식별불가] / [Indiscriminate]; [CantDuel] = [합 불가능] / [Unclashable]; [BeforeUse] = [사용전] / [Before Use]; [RougeGregRed] = 욕망의 붉은 실 / Ruby Thread of Desire; [RougeGregYellow] = 원망의 황금 실 / Golden Thread of Yearning; [RougeGregBlue] = 안락의 푸른 실 / Sapphire Thread of Comfort; [WhenUse] = [사용시] / [On Use]; [EndSkill] = [공격 종료시] / [Attack End] …
   EN: [CantIdentify]\n[CantDuel]\nThis Skill has the following properties:\n- Does not trigger Defense Skills\n- External effects cannot trigger this Skill to be Reused\n- Its attack does not hit\n\n[BeforeUse] If target is an ally, change the Thread type on self\n- [RougeGregRed] -> [RougeGregYellow]\n- [RougeGregYellow] -> [RougeGregBlue]\n- [RougeGregBlue] -> [RougeGregRed]\n\n[WhenUse] If this unit does not have Thread, gain [RougeGregRed]\n\n[EndSkill] If target is an ally, apply [RougeGregLink] on target and activate the following effects based on Thread on self\n- [RougeGregRed]: Apply +6 [Charge] Count on target\n- [RougeGregYellow]: Apply 1 [Enhancement] and 1 [AttackDmgUp] on target\n- [RougeGregBlue]: Heal 15% HP each on self and target
   PL: [CantIdentify]\n[CantDuel]\nDla tej umiejętności obowiązuje:\n- Nie wywołuje umiejętności obronnych\n- Nie można jej użyć ponownie efektem zewnętrznym\n- Ataki nie trafiają\n\n[BeforeUse] Jeśli cel to sojusznik, zmienia własną ‘nić’\n- [RougeGregRed] -> [RougeGregYellow]\n- [RougeGregYellow] -> [RougeGregBlue]\n- [RougeGregBlue] -> [RougeGregRed]\n\n[WhenUse] Bez żadnej nici zyskuje: [RougeGregRed]\n\n[EndSkill] Jeśli cel to sojusznik, nakłada: [RougeGregLink] i wywołuje efekt zależny od posiadanej nici\n- [RougeGregRed] : [Charge] celu: licznik +6\n- [RougeGregYellow] : nakłada: [Enhancement] 1, [AttackDmgUp] 1\n- [RougeGregBlue] : ta jednostka i cel odzyskują po 15% swoich maks. HP
32. [Umiejętność powiązana 1121706 (ulepszenie 1) — nazwa] 자아내기
   źródło: Skills_personality-12.json :: dataList[id=1121706].levelList[level=1].name
   limit: do 40 znaków
   EN: Draw Forth the Thread
   PL: Przędzenie
33. [Umiejętność powiązana 1121706 (ulepszenie 1) — opis] [CantDuel]\n\n이 스킬에서 적중시, 자신의 최대 체력의 8% 회복 (코인당 1회)\n\n[WhenUse] 자신의 [ChargeRougeAlly] 횟수 3 증가
   źródło: Skills_personality-12.json :: dataList[id=1121706].levelList[level=1].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [ChargeRougeAlly]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [CantDuel]\n\nOn Hit using this Skill, heal 8% HP on self (once per Coin)\n\n[WhenUse] Gain +3 [ChargeRougeAlly] Count
   PL: [CantDuel]\n\nPo trafieniu tą umiejętnością odzyskuje 8% maks. HP (1 raz na monetę)\n\n[WhenUse] Zyskuje: [ChargeRougeAlly] (licznik +3)
34. [Umiejętność powiązana 1121706 (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_personality-12.json :: dataList[id=1121706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność powiązana 1121706 (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 1 부여
   źródło: Skills_personality-12.json :: dataList[id=1121706].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 1 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 1
36. [Umiejętność powiązana 1121706 (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeRougeAlly] 횟수를 5 소모하여 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-12.json :: dataList[id=1121706].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeRougeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: [OnSucceedAttack] Consume 5 [ChargeRougeAlly] Count to Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Zużywa: [ChargeRougeAlly] (licznik 5) i używa tej monety ponownie (1 raz na umiejętność)
37. [Pasywka bojowa [1121701] — nazwa] 물레를 돌려주도록 할까
   źródło: Passives.json :: dataList[id=1121701].name
   limit: do 70 znaków
   EN: All right, suppose I'll get wheeling then, huh?
   PL: Może zakręcę kołowrotkiem
38. [Pasywka bojowa [1121701] — opis] 전투 시작시, [RougeGregAutoHeal] 1 얻음\n전투 시작시, 색욕 공명 수만큼 자신의 [ChargeRougeAlly] 횟수 증가 (최대 7)
   źródło: Passives.json :: dataList[id=1121701].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [RougeGregAutoHeal], [ChargeRougeAlly]
   znaczenie tagów: [RougeGregAutoHeal] = 스티치 / Stitched; [ChargeRougeAlly] = 맥동 / Pulsation
   EN: Combat Start: Gain 1 [RougeGregAutoHeal]\nCombat Start: Gain +(Lust Reson.) [ChargeRougeAlly] Count (max 7)
   PL: Na początku walki zyskuje: [RougeGregAutoHeal] 1\nNa początku walki: [ChargeRougeAlly] (licznik + rezonans Żądzy) (maks. 7)
39. [Pasywka bojowa [1121702] — nazwa] 새롭게 들려오는 붉은 목소리
   źródło: Passives.json :: dataList[id=1121702].name
   limit: do 50 znaków
   EN: A new Voice... A new, <i>Crimson</i> Voice
   PL: Nowo słyszany Szkarłatny Głos
40. [Pasywka bojowa [1121702] — opis] 전투 중 누적으로 자신의 [ChargeRougeAlly] 횟수 10을 소모할 때마다 [ChargeRougeAlly] 위력 1 얻음\n\n전투에 오트쿠튀르::르루주 붉은 신 싱클레어가 있으면, [GoldBuffet] 1 부여\n\n턴 시작시 자신의 [RougeGregWarmUp]이 최댓값이면, 아군 오트쿠튀르::르루주 붉은 신 싱클레어 인격이 [TransformSinclair]을 보유한 동안 아래 효과 얻음 (전투당 1회)\n\n- [RougeFamilySinclair] 1 얻음\n- [ChargeRougeAlly] 횟수 최대치 +5\n- ‘라 보라시테(la voracité)’, ‘라 카스트라시옹(la castration)’ 스킬 사용 전 [ChargeRougeAlly] 횟수 5 얻음
   źródło: Passives.json :: dataList[id=1121702].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeRougeAlly], [GoldBuffet], [RougeGregWarmUp], [TransformSinclair], [RougeFamilySinclair]
   znaczenie tagów: [ChargeRougeAlly] = 맥동 / Pulsation; [GoldBuffet] = 황금 수의 / Golden Shroud; [RougeGregWarmUp] = 붉은 결속 / Bound in Crimson; [TransformSinclair] = 고귀한 품격 / Noble Dignity; [RougeFamilySinclair] = 붉은 요람 / Crimson Cradle
   EN: Gain 1 [ChargeRougeAlly] Potency for every 10 cumulative [ChargeRougeAlly] Count this unit consumes in this Encounter\n\nIf Haute Couture::The Crimson God of Le Rouge Sinclair is on the field, apply 1 [GoldBuffet]\n\nTurn Start: At max [RougeGregWarmUp], allied Haute Couture::The Crimson God of Le Rouge Sinclair Identity gains the following effects while under the [TransformSinclair] state (once per Encounter):\n- Gain 1 [RougeFamilySinclair]\n- [ChargeRougeAlly] Count max cap +5\n- Gain +5 [ChargeRougeAlly] Count before using the "La Voracité" and "La Castration" Skills
   PL: Za każde łącznie 10 punktów licznika [ChargeRougeAlly] zużytych w walce zyskuje: [ChargeRougeAlly] (moc 1)\n\nJeśli w walce jest Sinclair (Haute Couture:: Szkarłatny Bóg Le Rouge), nakłada: [GoldBuffet] 1\n\nGdy na początku tury [RougeGregWarmUp] na sobie ma maks. wartość, to dopóki sojuszniczy Sinclair (Haute Couture:: Szkarłatny Bóg Le Rouge) ma efekt [TransformSinclair], zyskuje poniższe efekty (1 raz na walkę)\n\n- Zyskuje: [RougeFamilySinclair] 1\n- Maks. licznik [ChargeRougeAlly] +5\n- Przed użyciem umiejętności ‘La voracité’ i ‘La castration’ zyskuje: [ChargeRougeAlly] (licznik +5)
41. [Pasywka bojowa [1121703] — nazwa] 번잡하게 얽힌 타래
   źródło: Passives.json :: dataList[id=1121703].name
   limit: do 40 znaków
   EN: Skein in a Snarl
   PL: Zawile splątany motek
42. [Pasywka bojowa [1121703] — opis] 자신의 기본 스킬의 체력 감소 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음 (체력이 1인 경우, 기본 스킬 효과중 체력 소모로 발동되는 효과를 적용 받을 수 있음)\n\n[RougeGregLink]을 보유한 아군이 적에게 사용한 색욕 속성 스킬의 공격 종료 시, 해당 공격의 메인 타겟에게 ‘자아내기’ 스킬 사용 (턴당 1회)\n- 메인 타겟이 사망했으면, 무작위 적에게 사용\n- 이 효과로 ‘자아내기’ 스킬 사용 시, [RougeGregWarmUp] 1 얻음
   źródło: Passives.json :: dataList[id=1121703].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: \n, [RougeGregLink], [RougeGregWarmUp]
   znaczenie tagów: [RougeGregLink] = 이어진 실 / Thread Tether; [RougeGregWarmUp] = 붉은 결속 / Bound in Crimson
   EN: HP consumption effects from this unit's Base Skills do not Stagger or reduce this unit's HP below 1 (At 1 HP, Base Skill effects that consume HP will be activated for free)\n\nAt Attack End of Lust Skill used against an enemy by the ally that has [RougeGregLink], this unit uses the "Draw Forth the Thread" Skill against the main target of the said attack (once per turn)\n- If the main target is already defeated, the "Draw Forth the Thread" Skill is used against a random enemy\n- When using the "Draw Forth the Thread" Skill due to this effect, gain 1 [RougeGregWarmUp]
   PL: Utrata HP z efektów własnych umiejętności bazowych nie wprawia w przełamanie i nie obniża HP poniżej 1 (przy HP równym 1 działają też efekty umiejętności bazowych wywoływane zużyciem HP)\n\nPo ataku umiejętnością typu Żądza użytą na wroga przez sojusznika z efektem [RougeGregLink] używa na głównym celu tego ataku umiejętności ‘Przędzenie’ (1 raz na turę)\n- Jeśli główny cel zginął, używa jej na losowym wrogu\n- Po użyciu ‘Przędzenia’ z tego efektu zyskuje: [RougeGregWarmUp] 1
43. [Pasywka wsparcia [1121721] — nazwa] 덧바느질
   źródło: Passives.json :: dataList[id=1121721].name
   limit: do 40 znaków
   EN: Darning
   PL: Przeszycie
44. [Pasywka wsparcia [1121721] — opis] 전투 시작시 현재 체력 비율이 가장 낮은 아군 1명에게 [RougeGregAutoHeal] 1 부여
   źródło: Passives.json :: dataList[id=1121721].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [RougeGregAutoHeal]
   znaczenie tagów: [RougeGregAutoHeal] = 스티치 / Stitched
   EN: Combat Start: Apply 1 [RougeGregAutoHeal] on 1 ally that has the lowest current HP percentage
   PL: Na początku walki nakłada: [RougeGregAutoHeal] 1 na 1 sojusznika z najniższym procentem obecnego HP
45. [Kwestia głosowa [get_11217_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=get_11217_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
46. [Kwestia głosowa [get_11217_1] (Identity Acquisition)] 실을 얻으러 찾아왔나? 그래, 원하는 걸 말해봐. 네 욕망과 원망이 가진 색이 아름답다면… 내어줄 수도 있고.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=get_11217_1].dlg
   limit: do 250 znaków
   EN: Here for some thread? All right, then tell me what you're here for—let's see what color your desires and longings have. If it's a shade I can admire, well... I might just let you have some.
   PL: Przyszedłeś po nić? Dobra, mów, czego chcesz. Jeśli kolory twojego pożądania i pragnienia są piękne… to może ci ją dam.
47. [Kwestia głosowa [lobby_morning_11217_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=lobby_morning_11217_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
48. [Kwestia głosowa [lobby_morning_11217_1] (Morning Greeting)] 시즌 초부터 열심이군 그래. 그만큼의 원함이 있다면 아무래도 좋은 실이 나올 수밖에 없겠어.\n어디… 들려주겠나? 다행히 내 시간은 충분히 많아서 말이야.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=lobby_morning_11217_1].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The season's barely begun, and you're already making the most of it. With that much want to draw on, I'd say we can look forward to spinning some fine thread.\nSo, come on... let me hear it, won't you? Lucky for you, I've got all the time in the world to listen.
   PL: No proszę, od początku sezonu taki zapał. Przy takim chceniu nie ma rady, musi wyjść dobra nić.\nNo… opowiesz? Na szczęście czasu mam aż nadto.
49. [Kwestia głosowa [lobby_noon_11217_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=lobby_noon_11217_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
50. [Kwestia głosowa [lobby_noon_11217_1] (Afternoon Greeting)] 물레를 잠깐 멈출까… 어으으, 이젠 운명의 목소리도 들리지 않으니 쉼 없이 자아낼 필요도 없으니까… 아아, 당신도 한 끼 하겠어? 새롭게 들려오는 붉은 목소리께서 섭취하려는 충동을 막지 말라 하시거든.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=lobby_noon_11217_1].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Think I'll take a little weight off the wheel... *groan* With the Voice of Fate gone quiet, no sense wearing myself down, spinning without a break...\nAh, join me for a bite? This new Voice—the <i>Crimson</i> Voice—has deigned to speak to us. And He says when the urge to consume comes calling, we're to let it have its way.
   PL: A może na chwilę zatrzymać kołowrotek… uuch, głosu przeznaczenia już nie słychać, więc nie ma po co prząść bez przerwy… ach, zjesz coś ze mną? Nowo słyszany Szkarłatny Głos każe nie tłumić zrywu, by się najeść.
51. [Kwestia głosowa [lobby_night_11217_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=lobby_night_11217_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
52. [Kwestia głosowa [lobby_night_11217_1] (Evening Greeting)] 괜찮겠어? 시즌은 거의 끝나가는데, 이제 와서 실을 뽑는다고… 후우… 그렇군, 네 원망은 시즌 단위로 바뀌어 버리는 가벼운 게 아닌가 봐. 마음에 드니, 물레를 돌려주도록 할까.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=lobby_night_11217_1].dlg
   limit: do 390 znaków
   EN: Waiting 'til the last minute, aren't you? Coming to me for thread now, when the next season's about to roll in... *puff* ... Oh, I see. So this yearning of yours isn't some passing whim that just frays away with the change of the season—sure, I like that. All right, suppose I'll get wheeling then, huh?
   PL: Na pewno? Sezon prawie się kończy, a ty dopiero teraz chcesz wyciągać nić… Uff… rozumiem, to twoje pragnienie nie jest taką błahostką, co zmienia się z sezonu na sezon. Podoba mi się, może zakręcę kołowrotkiem.
53. [Kwestia głosowa [smalltalk_11217_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=smalltalk_11217_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
54. [Kwestia głosowa [smalltalk_11217_1] (Chatter #1)] 흠… 여전히 햇살을 듬뿍 받은 찬란한 색이야. 예전이라면 내가 갖고 싶다는 욕심이 좀 생겼을 것 같긴 한데… 이젠 아냐, 아름다운 실보단, 그 실에 꿰어낼 가죽이 더 눈에 들어오게 되었으니까.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=smalltalk_11217_1].dlg
   limit: do 330 znaków
   EN: Hmm... A radiant color, still steeped in sunlight. Back in the day, I'd have had a hard time letting thread like that go... But you know, things change. Nowadays, I find myself looking past the thread's beauty, instead admiring the hides I'll sew with it.
   PL: Hm… wciąż olśniewający kolor, nasiąknięty słońcem. Dawniej pewnie trochę bym chciał ją mieć… a teraz nie, bardziej niż piękna nić przyciąga mój wzrok skóra, którą się na niej przeszyje.
55. [Kwestia głosowa [smalltalk_11217_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=smalltalk_11217_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
56. [Kwestia głosowa [smalltalk_11217_2] (Chatter #2)] …염색 염료가 없으면 곤란한데 말이지. 염색실에 들렀다 오는 게 어때. 인기 많은 염료는 순번표가 밀려서 오래 기다리긴 해야겠지만…\n아, 염색실의 그 친구 심기만 안 건드려도 꽤 당길 수 있을지도… 모르겠군. 핫, 담배 태운다면 거기선 꼭 금연하고 말이야.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=smalltalk_11217_2].dlg
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ... Let's say you'll just be spinning your wheels if there's no dye to work with. Best you stop by the Dyehouse for a bit. You'll have to take a number and get in the queue for the popular stuff...\nAh, though you could get through a fair bit quicker if you don't rub that fella in the Dyehouse the wrong way... <i>Could</i>. Hah, and if you're a smoker, make sure to let the cigarette wait its turn outside.
   PL: …Bez barwników będzie kłopot. Może wstąpisz po drodze do farbiarni? Na te popularne numerki się ciągną, więc poczekasz długo…\nAch, gdybyś tylko nie zdenerwował tamtego z farbiarni, może udałoby się sporo przyspieszyć… a może nie. Ha, jeśli palisz, to tam koniecznie odpuść.
57. [Kwestia głosowa [smalltalk_11217_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=smalltalk_11217_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
58. [Kwestia głosowa [smalltalk_11217_3] (Chatter #3)] 내가… 한쪽 팔이 이래서 말이야. 사실 그다지 섬세하게 움직이기가 힘들단 말이지. 대신에… 이것저것 붙여놓으니까 기능적으로는, 후우… 제법 쓸만해졌지. 자, 여기로 바늘을 통과시키고 이 부분을 이렇게 이으면… 어때, 원래는 세 명은 있어야 되는 일이라구?
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=smalltalk_11217_3].dlg
   limit: do 530 znaków
   EN: I've got... well, <i>this</i> for an arm, you see. Hard to do anything that needs a delicate touch when one side of you's built like this. But... see this? Attach a doodad here, another thingamajig there—and as far as useful goes... *puff* it can pull its weight, I suppose. Look, I can run the needle through this part and thread it with the other... And there you go. Usually takes at least three people to pull that off.
   PL: Ja… mam jedną rękę taką. Prawdę mówiąc, trudno mi nią robić coś delikatnego. Za to… poprzyczepiałem to i owo, więc jeśli chodzi o funkcję, uff… stała się całkiem przydatna. No, przeciągasz tędy igłę, łączysz ten kawałek tak i… no i jak? Zwykle do tego trzeba trzech.
59. [Kwestia głosowa [smalltalk_11217_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=smalltalk_11217_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
60. [Kwestia głosowa [smalltalk_11217_4] (Post-Uptie Chat 1)] 그 고치를 움켜쥐고 쥐어짜면… 온갖 욕망들이 넘쳐나겠지. 그리고 그 욕망은 액체가 되고, 이윽고 한 가닥의 실이 되어… 한 번 꼬고, 두 번 꼬아내면… 후, 참기 어렵군. 이렇게 된 거 교섭을 하지 그래? 내가 반절을 갖고 당신이 반절을 사가기로. 어때, 여기서 새로운 실의 원료가 되는 것보다는 나은 제안 아니야?
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=smalltalk_11217_4].dlg
   limit: do 640 znaków
   EN: Get a good grip on that cocoon, wring it dry... and all kinds of desire will ooze and spill from it. Liquid desires that will draw out into a single fine thread... Twist it once, give it another turn... *puff* Hard not to reach for it when it's just there for the taking. Say, why don't we settle on a little deal? I take half for myself, and you buy the half that's left. Come on, it's a fair enough arrangement, isn't it? You get to leave with the thread you want instead of joining my spools yourself.
   PL: Gdyby chwycić ten kokon i wycisnąć… wylałyby się wszelkie pragnienia. I te pragnienia zmieniłyby się w ciecz, a potem w jedno pasmo nici… skręcisz raz, skręcisz drugi… uff, trudno się powstrzymać. Skoro tak, to może potargujmy się? Biorę połowę, a połowę ty ode mnie kupujesz. No jak, to chyba lepsza propozycja niż zostać tu surowcem na nową nić?
61. [Kwestia głosowa [smalltalk_11217_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=smalltalk_11217_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
62. [Kwestia głosowa [smalltalk_11217_5] (Post-Uptie Chat 2)] 오랫동안 내가 자아냈던 실은 전부 다른 녀석들이 깁고 덮을 실일 뿐이었지. 그게 운명의 목소리가 바라는 방향이었으니까.\n 후우… 어차피 나는 목소리의 뜻대로 움직일 뿐이야. 붉은 목소리께선 이제 나를 덮을 실을 자아내라고 하니, 충실히 따를 뿐이지. 딱히 내 잇속을 채우는 건… 아냐.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=smalltalk_11217_5].dlg
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All that time at the wheel, and every last thread went to patch and cover someone else's back—because that was what the Voice of Fate wanted.\n*puff* And I'm following wherever the Voice leads, same as ever. This time, the Crimson Voice says that the thread I spin's gonna warm my own back, and I live to obey His instructions. Oh, but that shouldn't mean I'm... feathering my own nest.
   PL: Przez długi czas wszystko, co uprzędłem, było tylko nicią, którą inni mieli się zszywać i okrywać. Bo tego chciał Głos przeznaczenia.\n Uff… i tak ruszam się tylko wedle woli głosu. Szkarłatny Głos każe mi teraz prząść nić, która okryje mnie, więc wiernie słucham. Nie żebym specjalnie… dbał o własny interes.
63. [Kwestia głosowa [neglect_11217_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=neglect_11217_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
64. [Kwestia głosowa [neglect_11217_1] (Idle)] …심심하면 한 대 태우지 그래? 내 둥지는 흡연석이거든.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=neglect_11217_1].dlg
   limit: do 120 znaków
   EN: ... Getting bored? Why don't you light one up, then? My Skein Nest here's a smoking area.
   PL: …Jak się nudzisz, to zapal. U mnie w gnieździe wolno palić.
65. [Kwestia głosowa [gacksung_11217_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=gacksung_11217_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
66. [Kwestia głosowa [gacksung_11217_1] (Uptying)] 그래, 내 원망과 너의 원망이 충돌했네. 하나로 맞추려면… 방법은 하나밖에 없겠지. 누군가의 원망이 삼켜지는 수밖에.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=gacksung_11217_1].dlg
   limit: do 190 znaków
   EN: Right, our wants have crossed threads, eh? And there's only one way... to align them. One desire must be swallowed to make room for the other.
   PL: No, moje pragnienie starło się z twoim. Żeby zrobić z nich jedno… sposób jest chyba tylko jeden. Czyjeś pragnienie musi zostać pożarte.
67. [Kwestia głosowa [formation_11217_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=formation_11217_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
68. [Kwestia głosowa [formation_11217_1] (Deployment)] 그래, 실을 잣고 싶나?
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=formation_11217_1].dlg
   limit: do 120 znaków
   EN: So, got some thread you want spun?
   PL: No, chcesz prząść nić?
69. [Kwestia głosowa [battleentry_11217_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battleentry_11217_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
70. [Kwestia głosowa [battleentry_11217_1] (Stage Entry)] 내 일을 방해받긴 싫거든. 그러니 직접 치우지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battleentry_11217_1].dlg
   limit: do 120 znaków
   EN: I like to work without hindrance. Guess I'll have to get rid of these myself.
   PL: Nie lubię, jak mi ktoś przeszkadza w robocie. Więc sam to sprzątnę.
71. [Kwestia głosowa [battle_select_11217_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_select_11217_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
72. [Kwestia głosowa [battle_select_11217_1] (Viewed in Battle)] 흠… 염료는 갖고 왔나?
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_select_11217_1].dlg
   limit: do 120 znaków
   EN: Hmm... Did you bring the dye you need?
   PL: Hm… przyniosłeś barwnik?
73. [Kwestia głosowa [battle_endcommand_11217_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_endcommand_11217_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
74. [Kwestia głosowa [battle_endcommand_11217_1] (Commencing Attack)] 옛것들일 뿐.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_endcommand_11217_1].dlg
   limit: do 120 znaków
   EN: Bygone things of eld. That's all they are.
   PL: To tylko stare rzeczy.
75. [Kwestia głosowa [battle_enemy_break_11217_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_enemy_break_11217_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
76. [Kwestia głosowa [battle_enemy_break_11217_1] (Enemy Stagger)] 어쩔 수 없어.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_enemy_break_11217_1].dlg
   limit: do 120 znaków
   EN: That's just the way it goes.
   PL: Nic na to nie poradzę.
77. [Kwestia głosowa [battle_break_11217_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_break_11217_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
78. [Kwestia głosowa [battle_break_11217_1] (Staggered)] 실이 엉켰나…!
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_break_11217_1].dlg
   limit: do 120 znaków
   EN: The thread's all tangled up...!
   PL: Nić się splątała…!
79. [Kwestia głosowa [battle_kill_11217_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_kill_11217_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
80. [Kwestia głosowa [battle_kill_11217_1] (Enemy Killed)] 내 원망이 더 솔직했을 뿐이니까.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_kill_11217_1].dlg
   limit: do 120 znaków
   EN: My yearning was simply more honest than yours. No dressing it up.
   PL: Po prostu moje pragnienie było szczersze.
81. [Kwestia głosowa [battle_dead_11217_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_dead_11217_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
82. [Kwestia głosowa [battle_dead_11217_1] (Death)] 감아둘 곳을… 못 찾았군…
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_dead_11217_1].dlg
   limit: do 120 znaków
   EN: Couldn't find... a spool for it...
   PL: Nie znalazłem… na czym ją nawinąć…
83. [Kwestia głosowa [choice_success_p_11217_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=choice_success_p_11217_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
84. [Kwestia głosowa [choice_success_p_11217_2] (Check Passed)] 뭐, 원료가 좋았어.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=choice_success_p_11217_2].dlg
   limit: do 120 znaków
   EN: Well, I had nice material to spin from.
   PL: Cóż, surowiec był dobry.
85. [Kwestia głosowa [choice_fail_n_11217_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=choice_fail_n_11217_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
86. [Kwestia głosowa [choice_fail_n_11217_1] (Check Failed)] 이게 방해받은 실이야… 빛깔이 형편없지.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=choice_fail_n_11217_1].dlg
   limit: do 120 znaków
   EN: Thread spun under hindrance—that's what this is. You can't expect any beautiful colors.
   PL: Tak wygląda nić, przy której ktoś przeszkadzał… barwa do niczego.
87. [Kwestia głosowa [battle_clear_11217_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_clear_11217_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
88. [Kwestia głosowa [battle_clear_11217_1] (Victory Cry)] 이걸로 모두… 뽑아냈네. 옛것들을 상대하느라 빛은 좀 잃었어도 훌륭한 가죽과 함께하면 쓸만할걸.\n후우… 뭐, 틀린 말은 아니야. 예전처럼 좋은 실에 그렇게 집착하지 않게 된 것 같네. 나도.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_clear_11217_1].dlg
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: With this... every last strand's been drawn. A bit less radiant after that business with those things of eld, but give it some decent hide to hold it together, and it'll serve nicely enough.\n*puff* What was that? Well, can't argue with that. These days, fine thread's no longer the be-all end-all like it used to be for me.
   PL: I tak… wszystko wyciągnąłem. Użeranie się ze starymi rzeczami trochę odebrało jej blask, ale z wyborną skórą się przyda.\nUff… cóż, nie mylisz się. Chyba i ja nie czepiam się już tak dobrej nici jak dawniej.
89. [Kwestia głosowa [battle_clear_ex_11217_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_clear_ex_11217_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
90. [Kwestia głosowa [battle_clear_ex_11217_1] (Extra Conditions Fulfilled)] 이건… 좀 탐이 나는걸. 보석처럼 투명하고 새빨간 찬란한 실이 뽑혀 나왔어. 후우… 어디, 감아둘 데는 있나? 아, 없어? 그, 그러면… 그래. 엉킨 채로 가져가. 둥글게. 그게 제일 안정적이니까.
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_clear_ex_11217_1].dlg
   limit: do 350 znaków
   EN: Now that's... almost making me covet it in earnest. Spun clear as a gemstone, a vivid crimson with a shine to match. *puff* Have you got a spool for it? No? Th-that's, uh... fine. Make it into a nice and round tangle of yarn. Round, all right? That's the most stable shape.
   PL: To… aż kusi. Wyciągnęła się lśniąca nić, przejrzysta jak klejnot i szkarłatna. Uff… no, masz na co ją nawinąć? Ach, nie masz? T-to… dobra. Weź ją splątaną. W kłąb. Tak będzie najstabilniejsza.
91. [Kwestia głosowa [battle_defeat_11217_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_defeat_11217_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
92. [Kwestia głosowa [battle_defeat_11217_1] (Defeat Wail)] 별로… 대단할 일은 아니야. 그만큼 내 원망이 약했다는 거겠지. 한쪽이 크면 다른 쪽이 삼켜지는 건 당연한…\n…아니, 아닌가? 내 원망이… 그렇게 약했다고? 내 수백, 수천의 시즌을 겹쳐둔 원망이?!
   źródło: PersonalityVoiceDlg/Voice_Gregor_Contem_11217.json :: dataList[id=battle_defeat_11217_1].dlg
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: No need to... make a big deal out of it. I suppose my yearning just didn't measure up. When one desire's greater, the other gets swallowed to make room. It's always been—\n... Has it? My yearning... wasn't strong enough? Hundreds, <i>thousands</i> of seasons, each one layered into the next... and it still wasn't enough?!
   PL: To nic… takiego wielkiego. Widać moje pragnienie było na tyle słabe. Gdy jedna strona jest większa, druga zostaje pożarta, to oczywiste…\n…Nie, a może nie? Moje pragnienie… aż tak słabe? Pragnienie, na które nałożyły się setki, tysiące moich sezonów?!
