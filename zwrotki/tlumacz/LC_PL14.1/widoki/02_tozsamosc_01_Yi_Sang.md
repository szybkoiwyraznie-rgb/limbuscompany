# Grzesznik #01: Yi Sang — Tożsamości, umiejętności, pasywki i głos — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Yi Sang** (이상) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [?] Haute Couture:: Le Noir B3F Drying Room — Yi Sang — 오트쿠튀르:: 르누아르 B3F 건조장
- ID Tożsamości: `10117` (plik: `Personalities.json`)

1. [Karta Tożsamości — tytuł] 오트쿠튀르::\n르누아르 B3F 건조장
   źródło: Personalities.json :: dataList[id=10117].title
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haute Couture::\nLe Noir\nB3F\nDrying Room
   PL: Haute Couture::\nSuszarnia Le Noir, poziom -3
2. [Karta Tożsamości — nazwa] 이상
   źródło: Personalities.json :: dataList[id=10117].name
   limit: do 40 znaków
   EN: Yi Sang
   PL: Yi Sang
3. [Karta Tożsamości — nazwa z tytułem] 이상
   źródło: Personalities.json :: dataList[id=10117].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 이상의 열일곱번째 인격
   źródło: Personalities.json :: dataList[id=10117].desc
   limit: do 120 znaków
   EN: Yi Sang's 17th Identity
   PL: Siedemnasta Tożsamość Yi Sanga
5. [Umiejętność powiązana 1011701 (ulepszenia 1,2,4) — nazwa] 가죽 뜯기
   źródło: Skills_personality-01.json :: dataList[id=1011701].levelList[level=1].name ; dataList[id=1011701].levelList[level=2].name ; dataList[id=1011701].levelList[level=4].name
   limit: do 40 znaków
   EN: Flaying
   PL: Zdzieranie Skóry
6. [Umiejętność powiązana 1011701 (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1\n[DefeatDuel] 자신의 최대 체력의 5%만큼 보호막을 얻고, 자신의 [ChargeNoirAlly] 횟수 4 증가 (턴당 1회)
   źródło: Skills_personality-01.json :: dataList[id=1011701].levelList[level=1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoirAlly], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1\n[DefeatDuel] Gain Shield equal to 5% of this unit's max HP and gain +4 [ChargeNoirAlly] Count (once per turn)
   PL: [WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1\n[DefeatDuel] Zyskuje Tarczę równą 5% maks. HP i: [ChargeNoirAlly] (licznik +4) (1 raz na turę)
7. [Umiejętność powiązana 1011701 (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 6 증가
   źródło: Skills_personality-01.json :: dataList[id=1011701].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1011701].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1011701].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +6 [ChargeNoirAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +6)
8. [Umiejętność powiązana 1011701 (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1011701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
9. [Umiejętność powiązana 1011701 (ulepszenie 2) — opis] [WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1\n<style="highlight">[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +10%</style>\n[DefeatDuel] 자신의 최대 체력의 5%만큼 보호막을 얻고, 자신의 [ChargeNoirAlly] 횟수 4 증가 (턴당 1회)
   źródło: Skills_personality-01.json :: dataList[id=1011701].levelList[level=2].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [ChargeNoirAlly], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1\n<style="highlight">[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +10% damage</style>\n[DefeatDuel] Gain Shield equal to 5% of this unit's max HP and gain +4 [ChargeNoirAlly] Count (once per turn)
   PL: [WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1\n<style="highlight">[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc monety +1, obrażenia +10%</style>\n[DefeatDuel] Zyskuje Tarczę równą 5% maks. HP i: [ChargeNoirAlly] (licznik +4) (1 raz na turę)
10. [Umiejętność powiązana 1011701 (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">2</style> 부여
   źródło: Skills_personality-01.json :: dataList[id=1011701].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">2</style>
11. [Umiejętność powiązana 1011701 (ulepszenie 4) — opis] <style="highlight">[WhenUse] 대상의 [Vibration] 위력과 [MoodooJoesu]의 합 4당, 최종 위력 +1 (최대 3)</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +<style="highlight">20%</style>\n[DefeatDuel] 자신의 최대 체력의 5%만큼 보호막을 얻고, 자신의 [ChargeNoirAlly] 횟수 4 증가 (턴당 1회)
   źródło: Skills_personality-01.json :: dataList[id=1011701].levelList[level=4].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Vibration], [MoodooJoesu], [ChargeNoirAlly], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [MoodooJoesu] = 무두질된 죄수 / Tanned Prisoner; [ChargeNoirAlly] = 보존 / Preservation; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: <style="highlight">[WhenUse] Final Power +1 for every 4 ([Vibration] Potency + [MoodooJoesu]) on target (max 3)</style>\n[WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +<style="highlight">20</style>% damage\n[DefeatDuel] Gain Shield equal to 5% of this unit's max HP and gain +4 [ChargeNoirAlly] Count (once per turn)
   PL: <style="highlight">[WhenUse] Moc końcowa +1 za każde 4 punkty sumy mocy [Vibration] i efektu [MoodooJoesu] celu (maks. 3)</style>\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1\n[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc monety +1, obrażenia +<style="highlight">20%</style>\n[DefeatDuel] Zyskuje Tarczę równą 5% maks. HP i: [ChargeNoirAlly] (licznik +4) (1 raz na turę)
12. [Umiejętność powiązana 1011701 (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">3</style> 부여
   źródło: Skills_personality-01.json :: dataList[id=1011701].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">3</style> [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">3</style>
13. [Umiejętność powiązana 1011702 (ulepszenia 1,2,4) — nazwa] 스플리팅
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=1].name ; dataList[id=1011702].levelList[level=2].name ; dataList[id=1011702].levelList[level=4].name
   limit: do 40 znaków
   EN: Splitting
   PL: Splitting
14. [Umiejętność powiązana 1011702 (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [ChargeNoirAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1
   PL: [WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1
15. [Umiejętność powiązana 1011702 (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 8 증가
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1011702].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1011702].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +8 [ChargeNoirAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +8)
16. [Umiejętność powiązana 1011702 (ulepszenia 1,2,4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1011702].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1011702].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
17. [Umiejętność powiązana 1011702 (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 자신의 [BulletJoesu]가 3 이상이면, [HitTakeDamageUp] 1 부여 (턴당 1회)
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1011702].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1011702].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BulletJoesu], [HitTakeDamageUp]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BulletJoesu] = 탄환 - 죄수 / Ammo - Prisoner; [HitTakeDamageUp] = 타격 취약 / Blunt Fragility
   EN: [OnSucceedAttack] At 3+ [BulletJoesu], inflict 1 [HitTakeDamageUp] (once per turn)
   PL: [OnSucceedAttack] Jeśli [BulletJoesu] na sobie wynosi co najmniej 3, nakłada: [HitTakeDamageUp] 1 (1 raz na turę)
18. [Umiejętność powiązana 1011702 (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [BulletJoesu] 3 소모
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1011702].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1011702].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BulletJoesu]
   znaczenie tagów: [BulletJoesu] = 탄환 - 죄수 / Ammo - Prisoner
   EN: Spend 3 [BulletJoesu]
   PL: Zużywa: [BulletJoesu] 3
19. [Umiejętność powiązana 1011702 (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
20. [Umiejętność powiązana 1011702 (ulepszenie 2) — opis] [WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1\n<style="highlight">[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +10%</style>
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=2].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [ChargeNoirAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1\n<style="highlight">[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +10% damage</style>
   PL: [WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1\n<style="highlight">[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc monety +1, obrażenia +10%</style>
21. [Umiejętność powiązana 1011702 (ulepszenie 2) — moneta 3, efekt 2 — opis] <style="highlight">[OnSucceedAttack] [Vibration] 횟수 1 증가</style>
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=2].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Vibration] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Vibration] (licznik +1)</style>
22. [Umiejętność powiązana 1011702 (ulepszenia 2,4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=2].coinlist[#2].coindescs[#2].desc ; dataList[id=1011702].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1<style="highlight"></style>
23. [Umiejętność powiązana 1011702 (ulepszenie 4) — opis] <style="highlight">[WhenUse] 대상의 [Vibration] 위력과 [MoodooJoesu]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +<style="highlight">20%</style>
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=4].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [Vibration], [MoodooJoesu], [ChargeNoirAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [MoodooJoesu] = 무두질된 죄수 / Tanned Prisoner; [ChargeNoirAlly] = 보존 / Preservation
   EN: <style="highlight">[WhenUse] If target has 6+ ([Vibration] Potency + [MoodooJoesu]), Coin Power +1</style>\n[WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +<style="highlight">20</style>% damage
   PL: <style="highlight">[WhenUse] Jeśli suma mocy [Vibration] i efektu [MoodooJoesu] celu wynosi co najmniej 6: moc monety +1</style>\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1\n[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc monety +1, obrażenia +<style="highlight">20%</style>
24. [Umiejętność powiązana 1011702 (ulepszenie 4) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-01.json :: dataList[id=1011702].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +<style="highlight">2</style>)
25. [Umiejętność powiązana 1011703 (ulepszenia 3–4) — nazwa] 원죄적 뇌유 텀블링
   źródło: Skills_personality-01.json :: dataList[id=1011703].levelList[level=3].name ; dataList[id=1011703].levelList[level=4].name
   limit: do 70 znaków
   EN: Leather Tumbling in Brain Fat: Original Sin Style
   PL: Tumbling w Tłuszczu Mózgowym: Grzech Pierworodny
26. [Umiejętność powiązana 1011703 (ulepszenie 3) — opis] [BeforeUse] [BulletJoesu]가 6이면, [WideAreaRampage], 공격 가중치 +2 (턴당 1회)\n\n[WhenUse] 메인 타겟의 [Vibration] 위력과 [MoodooJoesu]의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 5 소모하여, 최종 위력 +2\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +10%\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +20% (집중 전투면, 부위로 판정)
   źródło: Skills_personality-01.json :: dataList[id=1011703].levelList[level=3].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeUse], [BulletJoesu], [WideAreaRampage], [WhenUse], [Vibration], [MoodooJoesu], [ChargeNoirAlly]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [BulletJoesu] = 탄환 - 죄수 / Ammo - Prisoner; [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [MoodooJoesu] = 무두질된 죄수 / Tanned Prisoner; [ChargeNoirAlly] = 보존 / Preservation
   EN: [BeforeUse] At 6 [BulletJoesu], activate as [WideAreaRampage] and gain +2 Atk Weight (once per turn)\n\n[WhenUse] If the main target has 6+ ([Vibration] Potency + [MoodooJoesu]), Coin Power +1\n[WhenUse] Consume 5 [ChargeNoirAlly] Count to gain Final Power +2\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +10% damage\n[WhenUse] Deal +20% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)
   PL: [BeforeUse] Jeśli [BulletJoesu] na sobie wynosi 6: [WideAreaRampage], waga ataku +2 (1 raz na turę)\n\n[WhenUse] Jeśli suma mocy [Vibration] i efektu [MoodooJoesu] głównego celu wynosi co najmniej 6: moc monety +1\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 5), by zyskać moc końcową +2\n[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc monety +1, obrażenia +10%\n[WhenUse] Obrażenia +20% za każdy cel poniżej wagi ataku tej umiejętności (w walce skupionej liczone wg części)
27. [Umiejętność powiązana 1011703 (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 4 증가
   źródło: Skills_personality-01.json :: dataList[id=1011703].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1011703].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +4 [ChargeNoirAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +4)
28. [Umiejętność powiązana 1011703 (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_personality-01.json :: dataList[id=1011703].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1011703].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 4
29. [Umiejętność powiązana 1011703 (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [BulletJoesu] 6 소모
   źródło: Skills_personality-01.json :: dataList[id=1011703].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1011703].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BulletJoesu]
   znaczenie tagów: [BulletJoesu] = 탄환 - 죄수 / Ammo - Prisoner
   EN: Spend 6 [BulletJoesu]
   PL: Zużywa: [BulletJoesu] 6
30. [Umiejętność powiązana 1011703 (ulepszenia 3–4) — moneta 3, efekt 2 — opis] 이 코인은 모든 공격 대상에게 적중함
   źródło: Skills_personality-01.json :: dataList[id=1011703].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1011703].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin hits all targets of the attack
   PL: Ta moneta trafia wszystkie cele ataku
31. [Umiejętność powiązana 1011703 (ulepszenie 3) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-01.json :: dataList[id=1011703].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
32. [Umiejętność powiązana 1011703 (ulepszenia 3–4) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-01.json :: dataList[id=1011703].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1011703].levelList[level=4].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Umiejętność powiązana 1011703 (ulepszenie 4) — opis] [BeforeUse] [BulletJoesu]가 6이면, [WideAreaRampage], 공격 가중치 +2 (턴당 1회)\n\n<style="highlight">[WhenUse] 메인 타겟의 [Vibration] 위력과 [MoodooJoesu]의 합 6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 5 소모하여, 최종 위력 +2\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +<style="highlight">20%</style>\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +<style="highlight">30%</style> (집중 전투면, 부위로 판정)
   źródło: Skills_personality-01.json :: dataList[id=1011703].levelList[level=4].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [BeforeUse], [BulletJoesu], [WideAreaRampage], [WhenUse], [Vibration], [MoodooJoesu], [ChargeNoirAlly]
   znaczenie tagów: [BeforeUse] = [사용전] / [Before Use]; [BulletJoesu] = 탄환 - 죄수 / Ammo - Prisoner; [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [MoodooJoesu] = 무두질된 죄수 / Tanned Prisoner; [ChargeNoirAlly] = 보존 / Preservation
   EN: [BeforeUse] At 6 [BulletJoesu], activate as [WideAreaRampage] and gain +2 Atk Weight (once per turn)\n\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Vibration] Potency + [MoodooJoesu]) on the main target (max 2)</style>\n[WhenUse] Consume 5 [ChargeNoirAlly] Count to gain Final Power +2\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +<style="highlight">20</style>% damage\n[WhenUse] Deal +<style="highlight">30</style>% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)
   PL: [BeforeUse] Jeśli [BulletJoesu] na sobie wynosi 6: [WideAreaRampage], waga ataku +2 (1 raz na turę)\n\n<style="highlight">[WhenUse] Moc monety +1 za każde 6 punktów sumy mocy [Vibration] i efektu [MoodooJoesu] głównego celu (maks. 2)</style>\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 5), by zyskać moc końcową +2\n[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc monety +1, obrażenia +<style="highlight">20%</style>\n[WhenUse] Obrażenia +<style="highlight">30%</style> za każdy cel poniżej wagi ataku tej umiejętności (w walce skupionej liczone wg części)
34. [Umiejętność powiązana 1011703 (ulepszenie 4) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-01.json :: dataList[id=1011703].levelList[level=4].coinlist[#2].coindescs[#2].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Umiejętność powiązana 1011704 (ulepszenia 1,3,4) — nazwa] 통제를위한통제
   źródło: Skills_personality-01.json :: dataList[id=1011704].levelList[level=1].name ; dataList[id=1011704].levelList[level=3].name ; dataList[id=1011704].levelList[level=4].name
   limit: do 50 znaków
   EN: <size=120%>C</size>ONTROLLING<size=120%>O</size>VERSIGHT<size=120%>F</size>OR<size=120%>C</size>ONTROL
   PL: NadzórDlaNadzoru
36. [Umiejętność powiązana 1011704 (ulepszenie 1) — opis] [CanDuelGuard]\n\n[StartBattle] 자신의 [ChargeNoirAlly] 횟수 4 증가 (턴당 1회)\n\n[WhenUse] 대상의 [MoodooJoesu] 2당, 코인 위력 +1 (최대 3)
   źródło: Skills_personality-01.json :: dataList[id=1011704].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [CanDuelGuard], [StartBattle], [ChargeNoirAlly], [WhenUse], [MoodooJoesu]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [MoodooJoesu] = 무두질된 죄수 / Tanned Prisoner
   EN: [CanDuelGuard]\n\n[StartBattle] Gain +4 [ChargeNoirAlly] Count (once per turn)\n\n[WhenUse] Coin Power +1 for every 2 [MoodooJoesu] on target (max 3)
   PL: [CanDuelGuard]\n\n[StartBattle] Zyskuje: [ChargeNoirAlly] (licznik +4) (1 raz na turę)\n\n[WhenUse] Moc monety +1 za każde 2 punkty efektu [MoodooJoesu] celu (maks. 3)
37. [Umiejętność powiązana 1011704 (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_personality-01.json :: dataList[id=1011704].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1011704].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1011704].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
38. [Umiejętność powiązana 1011704 (ulepszenie 3) — opis] [CanDuelGuard]\n\n[StartBattle] 자신의 [ChargeNoirAlly] 횟수 4 증가 (턴당 1회)\n\n[WhenUse] 대상의 [MoodooJoesu] 2당, 코인 위력 +1 (최대 3)\n\n<style="highlight">[StartDuel] [RuleSanction] 1 얻음 (턴당 1회)</style>\n<style="highlight">[WinDuel] 대상에게 [RuleViolation] 1 부여 (턴당 1회)</style>
   źródło: Skills_personality-01.json :: dataList[id=1011704].levelList[level=3].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [StartBattle], [ChargeNoirAlly], [WhenUse], [MoodooJoesu], [StartDuel], [RuleSanction], [WinDuel], [RuleViolation]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [MoodooJoesu] = 무두질된 죄수 / Tanned Prisoner; [StartDuel] = [합 시작 시] / [Clash Start]; [RuleSanction] = 규칙위반에의하는벌칙 / VIOLENCEFORRULESVIOLATED; [WinDuel] = [합 승리시] / [Clash Win] …
   EN: [CanDuelGuard]\n\n[StartBattle] Gain +4 [ChargeNoirAlly] Count (once per turn)\n\n[WhenUse] Coin Power +1 for every 2 [MoodooJoesu] on target (max 3)\n\n<style="highlight">[StartDuel] Gain 1 [RuleSanction] (once per turn)</style>\n<style="highlight">[WinDuel] Inflict 1 [RuleViolation] (once per turn)</style>
   PL: [CanDuelGuard]\n\n[StartBattle] Zyskuje: [ChargeNoirAlly] (licznik +4) (1 raz na turę)\n\n[WhenUse] Moc monety +1 za każde 2 punkty efektu [MoodooJoesu] celu (maks. 3)\n\n<style="highlight">[StartDuel] Zyskuje: [RuleSanction] 1 (1 raz na turę)</style>\n<style="highlight">[WinDuel] Nakłada: [RuleViolation] 1 (1 raz na turę)</style>
39. [Umiejętność powiązana 1011704 (ulepszenie 4) — opis] [CanDuelGuard]\n\n[StartBattle] 자신의 [ChargeNoirAlly] 횟수 4 증가 (턴당 1회)\n\n<style="highlight">[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 최종 위력 +1</style>\n[WhenUse] 대상의 [MoodooJoesu] 2당, 코인 위력 +1 (최대 3)\n\n[StartDuel] [RuleSanction] 1 얻음 (턴당 1회)\n[WinDuel] 대상에게 [RuleViolation] 1 부여 (턴당 1회)
   źródło: Skills_personality-01.json :: dataList[id=1011704].levelList[level=4].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CanDuelGuard], [StartBattle], [ChargeNoirAlly], [WhenUse], [MoodooJoesu], [StartDuel], [RuleSanction], [WinDuel], [RuleViolation]
   znaczenie tagów: [CanDuelGuard] = 합 가능 가드 / Clashable Guard; [StartBattle] = [전투 시작시] / [Combat Start]; [ChargeNoirAlly] = 보존 / Preservation; [WhenUse] = [사용시] / [On Use]; [MoodooJoesu] = 무두질된 죄수 / Tanned Prisoner; [StartDuel] = [합 시작 시] / [Clash Start]; [RuleSanction] = 규칙위반에의하는벌칙 / VIOLENCEFORRULESVIOLATED; [WinDuel] = [합 승리시] / [Clash Win] …
   EN: [CanDuelGuard]\n\n[StartBattle] Gain +4 [ChargeNoirAlly] Count (once per turn)\n\n<style="highlight">[WhenUse] At 3+ [ChargeNoirAlly] Potency, Final Power +1</style>\n[WhenUse] Coin Power +1 for every 2 [MoodooJoesu] on target (max 3)\n\n[StartDuel] Gain 1 [RuleSanction] (once per turn)\n[WinDuel] Inflict 1 [RuleViolation] (once per turn)
   PL: [CanDuelGuard]\n\n[StartBattle] Zyskuje: [ChargeNoirAlly] (licznik +4) (1 raz na turę)\n\n<style="highlight">[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc końcowa +1</style>\n[WhenUse] Moc monety +1 za każde 2 punkty efektu [MoodooJoesu] celu (maks. 3)\n\n[StartDuel] Zyskuje: [RuleSanction] 1 (1 raz na turę)\n[WinDuel] Nakłada: [RuleViolation] 1 (1 raz na turę)
40. [Umiejętność powiązana 1011705 (ulepszenia 3–4) — nazwa] 퍼니싱 버니싱 피니싱
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=3].name ; dataList[id=1011705].levelList[level=4].name
   limit: do 50 znaków
   EN: Punishing Burnishing Finishing
   PL: Punishing Burnishing Finishing
41. [Umiejętność powiązana 1011705 (ulepszenie 3) — opis] [CantDuel]\n[WhenUse] 대상의 [Vibration] 위력과 [MoodooJoesu]의 합 4당, 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +2, 피해량 +20%\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 최종 위력 +1, 피해량 +30%\n\n[EndSkill] [RuleSanction] 3 감소
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=3].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [WhenUse], [Vibration], [MoodooJoesu], [ChargeNoirAlly], [EndSkill], [RuleSanction]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [MoodooJoesu] = 무두질된 죄수 / Tanned Prisoner; [ChargeNoirAlly] = 보존 / Preservation; [EndSkill] = [공격 종료시] / [Attack End]; [RuleSanction] = 규칙위반에의하는벌칙 / VIOLENCEFORRULESVIOLATED
   EN: [CantDuel]\n[WhenUse] Final Power +1 for every 4 ([Vibration] Potency + [MoodooJoesu]) on target (max 2)\n[WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +2 and deal +20% damage\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Final Power +1 and deal +30% damage\n\n[EndSkill] Lose 3 [RuleSanction]
   PL: [CantDuel]\n[WhenUse] Moc końcowa +1 za każde 4 punkty sumy mocy [Vibration] i efektu [MoodooJoesu] celu (maks. 2)\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +2, obrażenia +20%\n[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc końcowa +1, obrażenia +30%\n\n[EndSkill] [RuleSanction] na sobie: -3
42. [Umiejętność powiązana 1011705 (ulepszenie 3) — moneta 1, efekt 1 — opis] 피해량 +100%
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=3].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +100% damage
   PL: Obrażenia +100%
43. [Umiejętność powiązana 1011705 (ulepszenia 3–4) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 4 증가
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1011705].levelList[level=4].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [Umiejętność powiązana 1011705 (ulepszenie 3) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=3].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Umiejętność powiązana 1011705 (ulepszenia 3–4) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=1011705].levelList[level=4].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Umiejętność powiązana 1011705 (ulepszenie 3) — moneta 1, efekt 5 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 ([MoodooJoesu] x 4)%만큼 타격 피해 (최대 16%, 소수점 버림)
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=3].coinlist[#0].coindescs[#4].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [MoodooJoesu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MoodooJoesu] = 무두질된 죄수 / Tanned Prisoner
   EN: [OnSucceedAttack] Deal Blunt damage equal to ([MoodooJoesu] x 4)% of this Coin's final damage (max 16%; rounded down)
   PL: [OnSucceedAttack] Obrażenia od Uderzenia równe ([MoodooJoesu] x 4)% końcowych obrażeń tej monety (maks. 16%, z zaokrągleniem w dół)
47. [Umiejętność powiązana 1011705 (ulepszenie 4) — opis] [CantDuel]\n[WhenUse] 대상의 [Vibration] 위력과 [MoodooJoesu]의 합 4당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +2, 피해량 +<style="highlight">40%</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 최종 위력 +<style="highlight">2</style>, 피해량 +<style="highlight">60%</style>\n\n[EndSkill] [RuleSanction] 3 감소
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=4].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [CantDuel], [WhenUse], [Vibration], [MoodooJoesu], [ChargeNoirAlly], [EndSkill], [RuleSanction]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [MoodooJoesu] = 무두질된 죄수 / Tanned Prisoner; [ChargeNoirAlly] = 보존 / Preservation; [EndSkill] = [공격 종료시] / [Attack End]; [RuleSanction] = 규칙위반에의하는벌칙 / VIOLENCEFORRULESVIOLATED
   EN: [CantDuel]\n[WhenUse] Final Power +1 for every 4 ([Vibration] Potency + [MoodooJoesu]) on target (max <style="highlight">3</style>)\n[WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +2 and deal +<style="highlight">40</style>% damage\n[WhenUse] At 3+ [ChargeNoirAlly] Potency, Final Power +<style="highlight">2</style> and deal +<style="highlight">60</style>% damage\n\n[EndSkill] Lose 3 [RuleSanction]
   PL: [CantDuel]\n[WhenUse] Moc końcowa +1 za każde 4 punkty sumy mocy [Vibration] i efektu [MoodooJoesu] celu (maks. <style="highlight">3</style>)\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +2, obrażenia +<style="highlight">40%</style>\n[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc końcowa +<style="highlight">2</style>, obrażenia +<style="highlight">60%</style>\n\n[EndSkill] [RuleSanction] na sobie: -3
48. [Umiejętność powiązana 1011705 (ulepszenie 4) — moneta 1, efekt 1 — opis] 피해량 +<style="highlight">120%</style>
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>
   EN: Deal +<style="highlight">120</style>% damage
   PL: Obrażenia +<style="highlight">120%</style>
49. [Umiejętność powiązana 1011705 (ulepszenie 4) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [Vibration] <style="highlight">4</style> 부여
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">4</style> [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">4</style>
50. [Umiejętność powiązana 1011705 (ulepszenie 4) — moneta 1, efekt 5 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 ([MoodooJoesu] x <style="highlight">5</style>)%만큼 타격 피해 (최대 <style="highlight">20%</style>, 소수점 버림)
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=4].coinlist[#0].coindescs[#4].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [MoodooJoesu]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [MoodooJoesu] = 무두질된 죄수 / Tanned Prisoner
   EN: [OnSucceedAttack] Deal Blunt damage equal to ([MoodooJoesu] x <style="highlight">5</style>)% of this Coin's final damage (max <style="highlight">20%</style>; rounded down)
   PL: [OnSucceedAttack] Obrażenia od Uderzenia równe ([MoodooJoesu] x <style="highlight">5</style>)% końcowych obrażeń tej monety (maks. <style="highlight">20%</style>, z zaokrągleniem w dół)
51. [Pasywka bojowa [1011701] — nazwa] 속죄적 엠보싱
   źródło: Passives.json :: dataList[id=1011701].name
   limit: do 40 znaków
   EN: Expiatory Embossing
   PL: Pokutny embossing
52. [Pasywka bojowa [1011701] — opis] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 기본 공격 스킬 사용 시 마지막 코인이 [SuperCoin]으로 변경됨\n\n[MoreJoesu]으로 얻은 [BulletJoesu] 1당, 자신의 체력을 최대 체력의 2%만큼 회복 (턴당 최대 10%)\n- 이 효과로 체력을 초과해서 회복했으면, 초과된 수치만큼 다음 턴에 보호막 얻음
   źródło: Passives.json :: dataList[id=1011701].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoirAlly], [SuperCoin], [MoreJoesu], [BulletJoesu]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [MoreJoesu] = 인력 충원 / Replenish Personnel; [BulletJoesu] = 탄환 - 죄수 / Ammo - Prisoner
   EN: At 3+ [ChargeNoirAlly] Potency, On Base Attack Skill Use, convert the final Coin to [SuperCoin]\n\nWhen gaining [BulletJoesu] from [MoreJoesu], heal 2% HP for every [BulletJoesu] gained (10% per turn)\n- If this effect healed beyond max HP, gain excess healing as Shield next turn
   PL: Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3, przy użyciu podstawowej umiejętności ataku ostatnia moneta zmienia się w: [SuperCoin]\n\nZa każdy punkt efektu [BulletJoesu] zyskany dzięki efektowi [MoreJoesu] odzyskuje HP równe 2% maks. HP (maks. 10% na turę)\n- Jeśli leczenie przekroczy maks. HP, nadwyżka daje Tarczę na następną turę
53. [Pasywka bojowa [1011702] — nazwa] 원죄적 원피수급
   źródło: Passives.json :: dataList[id=1011702].name
   limit: do 50 znaków
   EN: Reaping Raw Hide: Original Sin Style
   PL: Pozyskiwanie surowej skóry: grzech pierworodny
54. [Pasywka bojowa [1011702] — opis] 상시 적용: [BulletJoesu] 6개 보유\n\n턴 종료 시 [BulletJoesu]가 6개 미만이면, [MoreJoesu]\n\n[BulletJoesu]를 소모하는 코인 시작 시 [BulletJoesu]가 부족하면, 자신의 최대 체력의 (부족한 수치 x 3)%만큼 체력 피해(보호막 피해 포함)를 받고, 부족한 수치만큼 [BulletJoesu] 얻음\n- 이 효과로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음\n\n전투 중 누적으로 자신의 [ChargeNoirAlly] 횟수를 10 소모할 때마다 [ChargeNoirAlly] 위력 1 얻음
   źródło: Passives.json :: dataList[id=1011702].desc
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n, [BulletJoesu], [MoreJoesu], [ChargeNoirAlly]
   znaczenie tagów: [BulletJoesu] = 탄환 - 죄수 / Ammo - Prisoner; [MoreJoesu] = 인력 충원 / Replenish Personnel; [ChargeNoirAlly] = 보존 / Preservation
   EN: Always Active: Begin Encounters with 6 [BulletJoesu]\n\nTurn End: At fewer than 6 [BulletJoesu], [MoreJoesu]\n\nAt Coin Start of a Coin that spends [BulletJoesu], if this unit does not have enough [BulletJoesu], take (missing [BulletJoesu] x 3)% HP damage (including Shield damage) and gain necessary amount of [BulletJoesu] for the Coin\n- This damage does not Stagger or reduce this unit's HP below 1\n\nGain 1 [ChargeNoirAlly] Potency every time this unit consumes 10 cumulative [ChargeNoirAlly] Count in this Encounter
   PL: Zawsze aktywne: posiada [BulletJoesu] 6\n\nNa koniec tury, jeśli [BulletJoesu] na sobie jest poniżej 6: [MoreJoesu]\n\nJeśli na początku monety zużywającej efekt [BulletJoesu] brakuje go, otrzymuje obrażenia HP (liczą się też obrażenia Tarczy) równe (brakująca wartość x 3)% maks. HP i zyskuje brakującą wartość efektu [BulletJoesu]\n- Ten efekt nie wprawia w przełamanie i nie obniża HP poniżej 1\n\nZa każde łącznie 10 punktów licznika [ChargeNoirAlly] zużytych w walce zyskuje: [ChargeNoirAlly] (moc 1)
55. [Pasywka bojowa [1011703] — nazwa] 태너리 규칙
   źródło: Passives.json :: dataList[id=1011703].name
   limit: do 40 znaków
   EN: Rules of the Tannery
   PL: Zasady garbarni
56. [Pasywka bojowa [1011703] — opis] 턴 시작 시 [RuleViolation]이 3인 적이 없으면, 공격 스킬을 장착한 적 1명에게 아래 규칙 중 하나를 무작위로 부여함 (집중 전투면, 무작위 부위에 부여)\n- [RuleDontA]\n- [RuleDontB]\n- [RuleDontC]\n\n규칙은 자신이 가장 최근에 공격한 메인 타겟 적에게 우선 부여하고, 해당 적이 없거나 사망했으면, 본체 최대 체력이 가장 높은 적에게 우선 부여함 (대상 지정 불가능한 적은 제외)\n\n아래 조건 중 하나라도 만족 시 [RuleSanction] 1 얻고, 자신의 [ChargeNoirAlly] 횟수 4 증가\n- 자신이 부여한 규칙을 대상이 어겼을 경우\n- 턴 시작 시 [RuleViolation]이 3인 적이 있는 경우\n\n자신의 [RuleSanction]이 3 이상이면, 자신의 기본 공격 스킬 종료 시 ‘퍼니싱 버니싱 피니싱’으로 전장에 [RuleViolation]이 가장 많은 대상에게 일방 공격함 (턴당 1회, 집중 전투면, 부위로 판정)
   źródło: Passives.json :: dataList[id=1011703].desc
   limit: do 1150 znaków
   tokeny: zachowaj dokładnie: \n, [RuleViolation], [RuleDontA], [RuleDontB], [RuleDontC], [RuleSanction], [ChargeNoirAlly]
   znaczenie tagów: [RuleViolation] = 태너리 규칙 위반 / Tannery Rule Violation; [RuleDontA] = 규칙: 르누아르 지정 금지 / Rule: Targeting Le Noir Prohibited; [RuleDontB] = 규칙: 공격 스킬 지정 금지 / Rule: Targeting Attack Skills Prohibited; [RuleDontC] = 규칙: 수비 스킬 지정 금지 / Rule: Targeting Defense Skills Prohibited; [RuleSanction] = 규칙위반에의하는벌칙 / VIOLENCEFORRULESVIOLATED; [ChargeNoirAlly] = 보존 / Preservation
   EN: Turn Start: If no enemies have 3 [RuleViolation], randomly impose one of the following Rules on 1 enemy that has an Attack Skill equipped (in Focused Encounters, a random Part)\n- [RuleDontA]\n- [RuleDontB]\n- [RuleDontC]\n\nRule imposition prioritizes the enemy this unit most recently attacked as the main target. If no enemies meet that criteria, or if the enemy that does is defeated, prioritizes the enemy that has the highest Core HP (excluding untargetable enemies)\n\nIf any of the following conditions are met, gain 1 [RuleSanction] and +4 [ChargeNoirAlly] Count\n- When the target violates a Rule this unit imposed\n- When there is an enemy that has 3 [RuleViolation] at Turn Start\n\nAt 3+ [RuleSanction], at Base Attack Skill End, use "Punishing Burnishing Finishing" as an Unopposed Attack against the target that has the highest [RuleViolation] on the field (once per turn; in Focused Encounters, the Part)
   PL: Na początku tury, jeśli żaden wróg nie ma efektu [RuleViolation] o wartości 3, nakłada na 1 wroga z umiejętnością ataku jedną z losowo wybranych zasad (w walce skupionej na losową część):\n- [RuleDontA]\n- [RuleDontB]\n- [RuleDontC]\n\nZasada trafia najpierw na wroga, który był ostatnio głównym celem ataku tej jednostki, a jeśli go nie ma lub nie żyje, na wroga z najwyższym maks. HP korpusu (z wyłączeniem niecelowalnych)\n\nPo spełnieniu jednego z warunków zyskuje: [RuleSanction] 1 oraz [ChargeNoirAlly] (licznik +4)\n- Cel łamie nałożoną przez tę jednostkę zasadę\n- Na początku tury jakiś wróg ma efekt [RuleViolation] o wartości 3\n\nJeśli [RuleSanction] na sobie wynosi co najmniej 3, po zakończeniu podstawowej umiejętności ataku atakuje jednostronnie umiejętnością ‘Punishing Burnishing Finishing’ cel z najwyższą wartością efektu [RuleViolation] na polu walki (1 raz na turę, w walce skupionej liczone wg części)
57. [Pasywka bojowa [1011711] — nazwa] 속죄적 엠보싱
   źródło: Passives.json :: dataList[id=1011711].name
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Pasywka bojowa [1011711] — opis] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 기본 공격 스킬 사용 시 마지막 코인이 [SuperCoin]으로 변경됨\n\n[MoreJoesu]으로 얻은 [BulletJoesu] 1당, 자신의 체력을 최대 체력의 <style="highlight">4%</style>만큼 회복 (턴당 최대 <style="highlight">20%</style>)\n- 이 효과로 체력을 초과해서 회복했으면, 초과된 수치만큼 다음 턴에 보호막 얻음
   źródło: Passives.json :: dataList[id=1011711].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeNoirAlly], [SuperCoin], [MoreJoesu], [BulletJoesu]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [MoreJoesu] = 인력 충원 / Replenish Personnel; [BulletJoesu] = 탄환 - 죄수 / Ammo - Prisoner
   EN: At 3+ [ChargeNoirAlly] Potency, On Base Attack Skill Use, convert the final Coin to [SuperCoin]\n\nWhen gaining [BulletJoesu] from [MoreJoesu], heal <style="highlight">4</style>% HP for every [BulletJoesu] gained (<style="highlight">20</style>% per turn)\n- If this effect healed beyond max HP, gain excess healing as Shield next turn
   PL: Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3, przy użyciu podstawowej umiejętności ataku ostatnia moneta zmienia się w: [SuperCoin]\n\nZa każdy punkt efektu [BulletJoesu] zyskany dzięki efektowi [MoreJoesu] odzyskuje HP równe <style="highlight">4%</style> maks. HP (maks. <style="highlight">20%</style> na turę)\n- Jeśli leczenie przekroczy maks. HP, nadwyżka daje Tarczę na następną turę
59. [Pasywka wsparcia [1011721] — nazwa] 규칙과 법칙의 차이
   źródło: Passives.json :: dataList[id=1011721].name
   limit: do 60 znaków
   EN: The Difference Between a Rule and a Law
   PL: Różnica między zasadą a prawem
60. [Pasywka wsparcia [1011721] — opis] 전투 종료 시 [Charge] 횟수가 가장 적은 아군 [PersonalityCharge] 1명의 [Charge] 횟수 1 증가 (해당 아군 인격이 시지프 소속이면, 대신 [Charge] 횟수 2 증가)\n- 위력이 고정된 특수 [Charge]은 대상에서 제외
   źródło: Passives.json :: dataList[id=1011721].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [PersonalityCharge]
   znaczenie tagów: [Charge] = 충전 / Charge; [PersonalityCharge] = 충전 인격 / Charge ID
   EN: Combat End: 1 allied [PersonalityCharge] that has the lowest [Charge] Count gains +1 [Charge] Count (if the said ally is a "Sisyphe" Identity, it gains +2 [Charge] Count instead)\n- Does not interact with Unique [Charge] that has fixed Potency
   PL: Na koniec walki 1 sojusznik [PersonalityCharge] z najniższym licznikiem [Charge]: licznik +1 (jeśli to Tożsamość Syzyfa: zamiast tego licznik +2)\n- Nie dotyczy specjalnego Ładunku o stałej mocy
61. [Kwestia głosowa [get_10117_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=get_10117_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
62. [Kwestia głosowa [get_10117_1] (Identity Acquisition)] 우산으로 햇빛을 가리는 것은 엄중히 제한되었을 터.\n이는 양산의 소임이지, 우산의 소임이 아니오. 외로된노릇의자제요망.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=get_10117_1].dlg
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Forbidden are we to take refuge from the sun 'neath the membrane of an umbrella, lest one mistake the duties of the rainshade for those of a sunshade.\n<size=150%>I</size>NSTRUCTING<size=150%>R</size>EFRAINMENT<size=150%>F</size>ROM<size=150%>I</size>NDEPENDENT<size=150%>T</size>OILS.
   PL: Osłanianie się parasolem od słońca jest surowo ograniczone.\nTo powinność parasolki, nie parasola. ZalecaSięPowstrzymanieOdSamotniczychTrudów.
63. [Kwestia głosowa [lobby_morning_10117_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=lobby_morning_10117_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
64. [Kwestia głosowa [lobby_morning_10117_1] (Morning Greeting)] 이상하구료. 본디 이곳에 굴러떨어지는 것들은 에스컬레이터를 사용치 아니하오.\n그대는… 이상의 이방에서라도 온 것인가? 이상존재의공간적경향성파악.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=lobby_morning_10117_1].dlg
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In comes a being so odd and anomalous, for those who tumble down to this place do not avail themselves of the escalator.\nCould it be that whence you came, too, is a land of stranger oddities?\n<size=150%>C</size>ONDUCTING<size=150%>S</size>PATIAL<size=150%>S</size>HADOWTRACE<size=150%>A</size>NALYSIS<size=150%>O</size>F<size=150%>T</size>HE<size=150%>O</size>DDITY<size=150%>E</size>NTITY.
   PL: Osobliwe. Kto się tu stacza, ten z zasady nie korzysta ze schodów ruchomych.\nCzyżby pan… przybył z jeszcze osobliwszej krainy osobliwości? RozpoznanieSkłonnościPrzestrzennychBytuOsobliwego.
65. [Kwestia głosowa [lobby_noon_10117_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=lobby_noon_10117_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
66. [Kwestia głosowa [lobby_noon_10117_1] (Afternoon Greeting)] 그저 채광 좋은 바닥에서 건조했을 뿐임에도, 참으로 이상적인 파티나가 되었구료.\n처음 새어든 후로, 햇살은 영원히 비켜서는 수가 없었으니, 백화점이 보존되는 한… 가죽은 이상적일 것이오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=lobby_noon_10117_1].dlg
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Taking in this ideal leather, one wonders: how did this beauty tinged in sundry hues of sun-dried patina come to be, for so idle a process it seems when the leather lounges lazily upon the pinch of a well-lit patch?\nAlas, never once did the sunshine submit to elusiveness since its first infiltration; thus the hide shall know no departure from the ideal, for as long as the Grand Magasin remains under preservation.
   PL: Suszyła się zaledwie na dobrze nasłonecznionej podłodze, a jaką idealną patynę przybrała.\nOdkąd słońce przesączyło się tu po raz pierwszy, nigdy już nie zdołało ustąpić z drogi, przeto póki dom towarowy trwa zachowany… skóra będzie idealna.
67. [Kwestia głosowa [lobby_night_10117_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=lobby_night_10117_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
68. [Kwestia głosowa [lobby_night_10117_1] (Evening Greeting)] 물음을 위해 걸음 한 것이라면 침묵을 지키고 돌아가시는 게 어떠한가. 안타까우나 영업이 끝난 뒤의 재촉은 규칙상 금지된 사안이오. 일회의경고누적.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=lobby_night_10117_1].dlg
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If you have come before me bearing queries, I urge you to wear only silence upon your lips and return to whence you came. Though it be a tragedy to leave curiosity unanswered, such insistence on communicating past business hours shall be subject to proscription.\n<size=150%>F</size>IRST<size=150%>S</size>TRIKE<size=150%>R</size>ECORDED.
   PL: Jeśli przychodzi pan z pytaniami, to może lepiej zachować milczenie i zawrócić? Przykro mi, lecz naleganie po godzinach zamknięcia jest regulaminowo zakazane. UpomnieniePierwsze.
69. [Kwestia głosowa [smalltalk_10117_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=smalltalk_10117_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
70. [Kwestia głosowa [smalltalk_10117_1] (Chatter #1)] 생각이 생각을 잉태하는 것은, 햇살과 문답하여 이를 상호 이해한 자의 특권이오. 자연히 다수의 마네킹에겐 사유의 인과를 잇는 재간이 없소.\n이는 무두질을 앞둔 죄수들 또한 동일하니, 샘솟는 물음은 내게 전하시게. 질문주체에대한파악청구.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=smalltalk_10117_1].dlg
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n
   EN: To have a mind whose thoughts beget thoughts begetting thoughts is the privilege afforded only to those whose dialogues with the sunshine have reached mutual understanding; the natural flow of reality is that a great majority of Mannequins lack such talent by which the causal line tethers thought and thought into reasoned contemplation.\nThe prisoners who are lined up for tanning, too, are of the same lot; thus I encourage you—redirect that fount of curiosity to me.\n<size=150%>S</size>UBMITTING<size=150%>R</size>EQUEST<size=150%>F</size>OR<size=150%>Q</size>UERY<size=150%>S</size>UBJECT<size=150%>I</size>DENTIFICATION.
   PL: Myśl poczynająca kolejną myśl to przywilej tych, którzy rozmawiali ze słońcem i osiągnęli z nim wzajemne zrozumienie. Większość manekinów nie umie przeto wiązać przyczyn i skutków rozumowania.\nTak samo więźniowie czekający na garbowanie, więc tryskające w panu pytania proszę kierować do mnie. WniosekOUstalenieOsobyPytającej.
71. [Kwestia głosowa [smalltalk_10117_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=smalltalk_10117_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
72. [Kwestia głosowa [smalltalk_10117_2] (Chatter #2)] 순서에는 수순이 있고, 수순에는 순서가 있소. 더해, 순서를 그르친 자가 그르침의 수순을 밟는 것 또한 이 바닥에선 마땅한 절차가 아니던가.\n그러니 아무리 우등한 고객이어도 내가 세운 계획에서. 규칙에서 벗어날 순 없소.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=smalltalk_10117_2].dlg
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There are orders to sequences as there are sequences to orders; then, would not the sequent consequence be that those who have wronged the order become wronged themselves?\nConsequently, no matter the prestige of a customer, they are forbidden to deviate from the rules of my design, my outline.
   PL: Kolejność ma swój tryb, a tryb swoją kolejność. Czyż nie jest tu przy tym należytą procedurą, by ten, kto zakłócił kolejność, sam przeszedł tryb zakłócenia?\nPrzeto nawet najbardziej uprzywilejowany klient nie może wykroczyć poza mój plan. Poza moje zasady.
73. [Kwestia głosowa [smalltalk_10117_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=smalltalk_10117_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
74. [Kwestia głosowa [smalltalk_10117_3] (Chatter #3)] 가죽은 보기보다 델리케이트한 소재이오. 조삼모사의가공내흔적.\n무두질을 서두르면, 서두른 만큼 그 생명이 일찍 마모되고… 인고의 시간을 거쳐 무두질을 마치면, 뒤늦은 만큼 그 생명의 끝 또한 한없이 유예되지.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=smalltalk_10117_3].dlg
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The material we call leather, contrary to its appearance, must be treated quite delicately. <size=150%>E</size>VIDENCE<size=150%>O</size>F<size=150%>T</size>REATMENT<size=150%>P</size>ROCESS<size=150%>C</size>ONSISTENT<size=150%>W</size>ITH<size=150%>T</size>HE<size=150%>W</size>ISDOM<size=150%>O</size>F<size=150%>T</size>HREE<size=150%>I</size>N<size=150%>T</size>HE<size=150%>F</size>ORENOON<size=150%>F</size>IRST,<size=150%>T</size>HEN<size=150%>F</size>OUR<size=150%>I</size>N<size=150%>T</size>HE<size=150%>A</size>FTERNOON<size=150%>N</size>EXT.\nThe life that has undergone tanning in a hurry will meet an end that is just as hurried, and the life that has endured tannage of perseverant suffering shall find that its end lies far beyond the horizon, if it exists at all.
   PL: Skóra to tworzywo delikatniejsze, niż się zdaje. ŚladyObróbkiTrzyZRanaCzteryWieczorem.\nGdy garbowanie się ponagla, życie skóry zużywa się o tyle wcześniej… a gdy dobiegnie końca po czasie cierpliwej męki, to o ile się spóźniło, o tyle w nieskończoność odwleka się jej kres.
75. [Kwestia głosowa [smalltalk_10117_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=smalltalk_10117_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
76. [Kwestia głosowa [smalltalk_10117_4] (Post-Uptie Chat 1)] 그대는 규칙과 법칙의 차이를 아시오? 규칙은 고객이 사각에 부과한 질서이나, 법칙은 사각이 고객에게 부과한 질서.\n규칙을 어긴 유죄자는 통제할 수 있소. 허나 법칙을 어긴 유죄자… 붉은 신과 같은 자들은 통제할 수 없소. 그들은 어길 수 없는 것을 어겼기에.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=smalltalk_10117_4].dlg
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Are you aware of the distinctions that exist betwixt a rule and a law? Rules are an order bestowed upon the square by customers, and conversely, laws are an order commanded upon the customers by the square.\nThe sinners who have disobeyed the rules can be subject to oversight, indeed... Alas, the sinners who have violated the laws, like the Crimson God, are uncontrollable and beyond such plain measures.\nFor they have violated the inviolable.
   PL: Czy zna pan różnicę między zasadą a prawem? Zasada to porządek nałożony na kwadrat przez klienta, prawo zaś to porządek nałożony na klienta przez kwadrat.\nWinowajcę, który złamał zasadę, można wziąć pod nadzór. Lecz winowajców, którzy złamali prawo… takich jak Szkarłatny Bóg, nadzorować się nie da. Złamali bowiem to, czego złamać nie można.
77. [Kwestia głosowa [smalltalk_10117_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=smalltalk_10117_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
78. [Kwestia głosowa [smalltalk_10117_5] (Post-Uptie Chat 2)] 추락한 가죽은 모두 내게 길들여진 것들이오. 헌데 왜 그것을 르루주의 신에게 어떠한 대가도 없이 바쳐야 하는가?\n 통속사고에의한결정. 나는 이제 욕망을 짓밟는 허망한 노역은 그만두겠소.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=smalltalk_10117_5].dlg
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Every hide that has fallen here has since become leather, having learned to yield to my hand. Why, then, must I relinquish them to the God of Le Rouge without yield in return?\n<size=150%>D</size>ECISION<size=150%>D</size>RAWN<size=150%>B</size>Y<size=150%>C</size>ONCEPTION<size=150%>O</size>F<size=150%>C</size>ONVENTION. I shall today abandon this futile labor that tramples upon desires mine.
   PL: Wszystkie spadłe skóry to te, które ja oswoiłem. Czemuż więc mam je bez żadnej zapłaty składać w ofierze bogu Le Rouge?\n DecyzjaPoMyśleniuPospolitym. Porzucam tę daremną katorgę, która depcze pragnienia.
79. [Kwestia głosowa [neglect_10117_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=neglect_10117_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
80. [Kwestia głosowa [neglect_10117_1] (Idle)] 반추 중… 반추 실패… 반추 중… 반추 실패… 반추 중… 실패에의한새반추의시작…
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=neglect_10117_1].dlg
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ruminating... Failed to ruminate... Ruminating... Failed to ruminate... Ruminating...\n<size=150%>F</size>AILURE-<size=150%>T</size>RIGGERED<size=150%>N</size>EW<size=150%>R</size>UMINATION<size=150%>I</size>NSTANCE...
   PL: Przeżuwanie… porażka przeżuwania… przeżuwanie… porażka przeżuwania… przeżuwanie… początekNowegoPrzeżuwaniaZPorażki…
81. [Kwestia głosowa [gacksung_10117_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=gacksung_10117_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
82. [Kwestia głosowa [gacksung_10117_1] (Uptying)] 세번하강하는지하의사각.\n이는 모형으로 만들어진 사각의 모형으로 만들어진 사각이니, 그대는 필히 주인인 나의 통제에 따라야 할 것이오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=gacksung_10117_1].dlg
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <size=150%>T</size>HRICE<size=150%>D</size>ESCENDED<size=150%>S</size>UBTERRANEAN<size=150%>T</size>ETRAGON.\nWe are within a square made from the model of a square made as a model; thus, you are subject to oversight and control mine.
   PL: KwadratPodziemiaPoTrzykrotnymZejściu.\nTo kwadrat zrobiony z modelu kwadratu zrobionego jako model, przeto musi pan poddać się nadzorowi mnie, jego pana.
83. [Kwestia głosowa [formation_10117_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=formation_10117_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
84. [Kwestia głosowa [formation_10117_1] (Deployment)] 보이는구료. 내 손아귀를 떠나 흩어진 황금의 가죽들이… 유실된퍼즐파편의최종합치.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=formation_10117_1].dlg
   limit: do 210 znaków
   EN: Captured in my vision are the hides of Gold, once within my grasp and now gone in scattering departure... <size=150%>C</size>OMPLETELY<size=150%>C</size>ONCLUSIVE<size=150%>C</size>ONJUNCTION<size=150%>O</size>F<size=150%>M</size>ISPLACED<size=150%>P</size>UZZLE<size=150%>P</size>IECES.
   PL: Widzę je. Złote skóry, które wymknęły się z mych rąk i rozproszyły… OstateczneZłożenieZagubionychKawałkówUkładanki.
85. [Kwestia głosowa [battleentry_10117_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battleentry_10117_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
86. [Kwestia głosowa [battleentry_10117_1] (Stage Entry)] 질려버렸소. 내내 욕망을 감추는 것엔…
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battleentry_10117_1].dlg
   limit: do 120 znaków
   EN: To conceal desire, and conceal it still... I have grown weary of it.
   PL: Sprzykrzyło mi się. To wieczne skrywanie pragnień…
87. [Kwestia głosowa [battle_select_10117_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_select_10117_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
88. [Kwestia głosowa [battle_select_10117_1] (Viewed in Battle)] 격전 중의 잡담은 금지라 일러두었소. 혹시 까무룩 잊은 것이오? 지성에대한미지수의의심.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_select_10117_1].dlg
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I recall making it known that idle chatter amidst battle is prohibited. Has that warning slipped through the haze of your mind?\n<size=150%>P</size>OSSIBLE<size=150%>M</size>ISCALCULATION<size=150%>O</size>F<size=150%>T</size>HE<size=150%>Q</size>UERYMAKER'S<size=150%>I</size>NTELLIGENCE<size=150%>U</size>NKNOWN.
   PL: Wszak uprzedzałem, że pogaduszki w ferworze walki są zakazane. Czyżby uleciało to panu z pamięci? PodejrzenieNiewiadomejWielkościIntelektu.
89. [Kwestia głosowa [battle_endcommand_10117_1] — sytuacja] 공격 시작
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_endcommand_10117_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
90. [Kwestia głosowa [battle_endcommand_10117_1] (Commencing Attack)] 가속한작업의가속.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_endcommand_10117_1].dlg
   limit: do 120 znaków
   EN: <size=150%>A</size>CCELERATING<size=150%>A</size>CCELERATED<size=150%>A</size>SSIGNMENT.
   PL: PrzyspieszenieRobotyJużPrzyspieszonej.
91. [Kwestia głosowa [battle_enemy_break_10117_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_enemy_break_10117_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
92. [Kwestia głosowa [battle_enemy_break_10117_1] (Enemy Stagger)] 욕망에 골몰중이오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_enemy_break_10117_1].dlg
   limit: do 120 znaków
   EN: Desire has completely occupied my interest.
   PL: Pochłaniają mnie pragnienia.
93. [Kwestia głosowa [battle_break_10117_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_break_10117_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
94. [Kwestia głosowa [battle_break_10117_1] (Staggered)] 뇌유의동요감지.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_break_10117_1].dlg
   limit: do 120 znaków
   EN: <size=150%>B</size>RAIN<size=150%>F</size>AT<size=150%>C</size>ONTENT<size=150%>A</size>GITATION<size=150%>D</size>ETECTED.
   PL: WykrytoWzburzenieTłuszczuMózgowego.
95. [Kwestia głosowa [battle_kill_10117_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_kill_10117_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
96. [Kwestia głosowa [battle_kill_10117_1] (Enemy Killed)] 개인의사유이전.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_kill_10117_1].dlg
   limit: do 120 znaków
   EN: <size=150%>I</size>NDIVIDUAL<size=150%>C</size>ONTEMPLATION<size=150%>C</size>ONVEYANCE.
   PL: PrzekazanieRozmyślańJednostki.
97. [Kwestia głosowa [battle_dead_10117_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_dead_10117_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
98. [Kwestia głosowa [battle_dead_10117_1] (Death)] 사각의 바닥에선… 죽음조차 층계를 오르는가…
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_dead_10117_1].dlg
   limit: do 120 znaków
   EN: Down here at the square nadir... Death itself is but an ascent through the staircase...
   PL: Na dnie kwadratu… nawet śmierć wspina się po schodach…
99. [Kwestia głosowa [choice_success_p_10117_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=choice_success_p_10117_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
100. [Kwestia głosowa [choice_success_p_10117_2] (Check Passed)] 공정 과정에 이상은 없었소. 이는 내내 이상적일 이 황금 가죽이 증명하오.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=choice_success_p_10117_2].dlg
   limit: do 160 znaków
   EN: Naught was at odds with the processing process. Witness the end product as proof: this Golden Hide of eternal ideality.
   PL: W procesie obróbki nie doszło do żadnych anomalii. Dowodzi tego ta Złota Skóra, która na wieki pozostanie idealna.
101. [Kwestia głosowa [choice_fail_n_10117_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=choice_fail_n_10117_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
102. [Kwestia głosowa [choice_fail_n_10117_1] (Check Failed)] 봉제 상태가 썩 좋지 않구료. 근심에의한폐기결정.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=choice_fail_n_10117_1].dlg
   limit: do 120 znaków
   EN: The needlework leaves much to be desired. <size=150%>D</size>IAGNOSTIC<size=150%>D</size>ISTURBANCE<size=150%>D</size>ERIVES<size=150%>D</size>ECISION<size=150%>T</size>O<size=150%>D</size>ISCARD.
   PL: Stan szwów pozostawia wiele do życzenia. TroskaRodzącaDecyzjęOUtylizacji.
103. [Kwestia głosowa [battle_clear_10117_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_clear_10117_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
104. [Kwestia głosowa [battle_clear_10117_1] (Victory Cry)] 길들여진 가죽들이 무수히 자취를 감추었소. 켜켜이 쌓아 올린 시대의 가죽마저 순환에 휘말려 시시각각 시각을 잃을 터…\n당분간은 르누아르에게 받은 천을 한 땀씩 꿰매며, 오랜 기다림을 가져야겠구료. 생경한소재로의적응과정.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_clear_10117_1].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Innumerable broken-in leathers have gone astray from my ranks. The cycle subsumes even the aged layers of leathers of ages, each revolution taking away the perspectives that time once instilled...\nFor a little while, it seems I must endure an overlong wait and patch their absence with Le Noir fabric. <size=150%>A</size>CCLIMATIZATION<size=150%>W</size>ITH<size=150%>U</size>NFAMILIAR<size=150%>M</size>ATERIAL.
   PL: Niezliczone oswojone skóry przepadły bez śladu. Nawet skóry epok, piętrzone warstwa po warstwie, porwane przez obieg co chwila tracą spojrzenie na czas…\nPrzyjdzie mi przez czas jakiś zszywać ścieg po ściegu tkaniny otrzymane od Le Noir i długo czekać. ProcesOswajaniaZObcymTworzywem.
105. [Kwestia głosowa [battle_clear_ex_10117_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_clear_ex_10117_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
106. [Kwestia głosowa [battle_clear_ex_10117_1] (Extra Conditions Fulfilled)] 마침내 규칙은 위배되지 않았는가. 흐음… 이들의 속죄는 가죽으로서 이루어질 것이니, 괜스레 주름지게 다루지 마시오. 일단락된통제의종결.
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_clear_ex_10117_1].dlg
   limit: do 270 znaków
   EN: Thus it has come to an end with nary a rule violated. Hm... Treat them with gentleness, for their penance shall take the form of leathers; I would not have them wrinkled. <size=150%>O</size>VERSIGHT<size=150%>C</size>ONTROL<size=150%>C</size>ONCLUSIVELY<size=150%>C</size>OMPLETED.
   PL: Czyż zasady wreszcie nie pozostały nienaruszone? Hmm… Ich pokuta dokona się w postaci skór, proszę więc ich niepotrzebnie nie miąć. ZamknięcieJednegoEtapuNadzoru.
107. [Kwestia głosowa [battle_defeat_10117_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_defeat_10117_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
108. [Kwestia głosowa [battle_defeat_10117_1] (Defeat Wail)] 르루주에 등을 돌리고 르누아르에 붙었음에도 한 번을 내게 걸음 하지 않더니… 붉은 신, 그대는 내가 끝내 규칙보다 욕망을 따르리란 것을 이미 알고 있었소…? 허어… 시작과 끝이 허방 빠져있는 함정이었구료… 멎어가는박동의… 생명활동정지…
   źródło: PersonalityVoiceDlg/Voice_Yisang_Contem_10117.json :: dataList[id=battle_defeat_10117_1].dlg
   limit: do 470 znaków
   EN: Though I have turned my back on Le Rouge in favor of Le Noir, you have not once graced me... Have you always known, Crimson God, that I would eventually turn from the rules and submit to desire? Ah, a gaping maw of treachery, then—its incipience and terminus both hollow pits inviting descent unawares to the hapless... <size=150%>C</size>EASING<size=150%>L</size>IFE<size=150%>A</size>CTIVITY... <size=150%>O</size>F<size=150%>H</size>ALTING<size=150%>P</size>ULSATIONS...
   PL: Odwróciłem się od Le Rouge i przystałem do Le Noir, a pan ani razu do mnie nie zstąpił… Czyżby pan, Szkarłatny Boże, od dawna wiedział, że w końcu pójdę za pragnieniem, nie za zasadą…? Ha… pułapka, której i początek, i koniec to ziejąca pustka… Zamierające tętnienie… ustanie funkcji życiowych…
