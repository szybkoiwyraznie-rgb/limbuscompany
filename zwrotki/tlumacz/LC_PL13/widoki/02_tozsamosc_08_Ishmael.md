# Grzesznik #08: Ishmael — Tożsamości, umiejętności, pasywki i głos — Limbus Company

Kompletny zestaw kart Tożsamości postaci **Ishmael** (이스마엘) wraz z umiejętnościami na ulepszeniach 1–4, efektami monet, pasywkami i kwestiami głosowymi.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [?] Haute Couture:: Le Noir B2F Dyehouse — Ishmael — 오트쿠튀르:: 르누아르 B2F 염색실
- ID Tożsamości: `10817` (plik: `Personalities.json`)

1. [Karta Tożsamości — tytuł] 오트쿠튀르::\n르누아르 B2F 염색실
   źródło: Personalities.json :: dataList[id=10817].title
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haute Couture::\nLe Noir\nB2F Dyehouse
   PL: Haute Couture::\nFarbiarnia Le Noir, poziom -2
2. [Karta Tożsamości — nazwa] 이스마엘
   źródło: Personalities.json :: dataList[id=10817].name
   limit: do 40 znaków
   EN: Ishmael
   PL: Ishmael
3. [Karta Tożsamości — nazwa z tytułem] 이스마엘
   źródło: Personalities.json :: dataList[id=10817].nameWithTitle
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
4. [Karta Tożsamości — opis] 이스마엘의 열일곱번째 인격
   źródło: Personalities.json :: dataList[id=10817].desc
   limit: do 120 znaków
   EN: Ishmael’s 17th Identity
   PL: Siedemnasta Tożsamość Ishmael
5. [Umiejętność powiązana 1081701 (ulepszenia 1,2,4) — nazwa] 실 걸기
   źródło: Skills_personality-08.json :: dataList[id=1081701].levelList[level=1].name ; dataList[id=1081701].levelList[level=2].name ; dataList[id=1081701].levelList[level=4].name
   limit: do 40 znaków
   EN: Threading
   PL: Nawlekanie
6. [Umiejętność powiązana 1081701 (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 6 증가 (턴당 2회)
   źródło: Skills_personality-08.json :: dataList[id=1081701].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoirAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1\n[WhenUse] Gain +6 [ChargeNoirAlly] Count (2 times per turn)
   PL: [WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1\n[WhenUse] Zyskuje: [ChargeNoirAlly] (licznik +6) (2 razy na turę)
7. [Umiejętność powiązana 1081701 (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081701].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
8. [Umiejętność powiązana 1081701 (ulepszenia 1,2,4) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [ThreadDyeAlly] 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1081701].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1081701].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1081701].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ThreadDyeAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ThreadDyeAlly] = 염색실 / Dyed Thread
   EN: [OnSucceedAttack] Inflict 1 [ThreadDyeAlly]
   PL: [OnSucceedAttack] Nakłada: [ThreadDyeAlly] 1
9. [Umiejętność powiązana 1081701 (ulepszenia 1,2,4) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 자신의 [Agility]을 4 소모하여, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081701].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=1081701].levelList[level=2].coinlist[#1].coindescs[#2].desc ; dataList[id=1081701].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste
   EN: [OnSucceedAttack] Consume 4 [Agility] on self to Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] Zużywa: [Agility] 4, by użyć tej monety ponownie (1 raz na umiejętność)
10. [Umiejętność powiązana 1081701 (ulepszenie 2) — opis] <style="highlight">자신의 속도가 대상보다 높으면, 합 위력 +(속도 차이/2) (최대 3, 소수점 버림)</style>\n\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 6 증가 (턴당 2회)
   źródło: Skills_personality-08.json :: dataList[id=1081701].levelList[level=2].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [ChargeNoirAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation
   EN: <style="highlight">If this unit's Speed is faster than the target's, Clash Power +(Speed difference / 2) (max 3, rounded down)</style>\n\n[WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1\n[WhenUse] Gain +6 [ChargeNoirAlly] Count (2 times per turn)
   PL: <style="highlight">Jeśli jest szybsza od celu: siła starcia +(różnica szybkości/2) (maks. 3, z zaokrągleniem w dół)</style>\n\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1\n[WhenUse] Zyskuje: [ChargeNoirAlly] (licznik +6) (2 razy na turę)
11. [Umiejętność powiązana 1081701 (ulepszenie 2) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] <style="highlight">2</style> 부여
   źródło: Skills_personality-08.json :: dataList[id=1081701].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict <style="highlight">2</style> [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] <style="highlight">2</style>
12. [Umiejętność powiązana 1081701 (ulepszenie 4) — opis] 자신의 속도가 대상보다 높으면, 합 위력 +<style="highlight">(속도 차이)</style> (최대 3)\n\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1\n<style="highlight">[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 최종 위력 +1, 피해량 +20%</style>\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수 6 증가 (턴당 2회)
   źródło: Skills_personality-08.json :: dataList[id=1081701].levelList[level=4].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [ChargeNoirAlly]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation
   EN: If this unit's Speed is faster than the target's, Clash Power +<style="highlight">(Speed difference)</style> (max 3)\n\n[WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1\n<style="highlight">[WhenUse] At 3+ [ChargeNoirAlly] Potency, Final Power +1 and deal +20% damage</style>\n[WhenUse] Gain +6 [ChargeNoirAlly] Count (2 times per turn)
   PL: Jeśli jest szybsza od celu: siła starcia +<style="highlight">(różnica szybkości)</style> (maks. 3)\n\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1\n<style="highlight">[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc końcowa +1, obrażenia +20%</style>\n[WhenUse] Zyskuje: [ChargeNoirAlly] (licznik +6) (2 razy na turę)
13. [Umiejętność powiązana 1081701 (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081701].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2<style="highlight"></style>
14. [Umiejętność powiązana 1081702 (ulepszenia 1,2,4) — nazwa] 환봉과 본봉
   źródło: Skills_personality-08.json :: dataList[id=1081702].levelList[level=1].name ; dataList[id=1081702].levelList[level=2].name ; dataList[id=1081702].levelList[level=4].name
   limit: do 40 znaków
   EN: Chainstitch and Lockstitch
   PL: Ścieg łańcuszkowy i stębnowy
15. [Umiejętność powiązana 1081702 (ulepszenie 1) — opis] [WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1\n\n[WinDuel] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081702].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [ChargeNoirAlly], [WinDuel], [Agility]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [WinDuel] = [합 승리시] / [Clash Win]; [Agility] = 신속 / Haste
   EN: [WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1\n\n[WinDuel] Gain 1 [Agility] next turn
   PL: [WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1\n\n[WinDuel] Zyskuje na następną turę: [Agility] 1
16. [Umiejętność powiązana 1081702 (ulepszenia 1,2,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 8 증가
   źródło: Skills_personality-08.json :: dataList[id=1081702].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1081702].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1081702].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +8 [ChargeNoirAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +8)
17. [Umiejętność powiązana 1081702 (ulepszenia 1,2,4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] 자신의 [Agility]이 2 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-08.json :: dataList[id=1081702].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1081702].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1081702].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Agility], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Agility] = 신속 / Haste; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] At 2+ [Agility], trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Jeśli [Agility] na sobie wynosi co najmniej 2: [VibrationExplosion]. Licznik [Vibration] celu -1
18. [Umiejętność powiązana 1081702 (ulepszenie 2) — opis] <style="highlight">자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1</style>\n\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1\n\n[WinDuel] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081702].levelList[level=2].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [ChargeNoirAlly], [WinDuel], [Agility]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [WinDuel] = [합 승리시] / [Clash Win]; [Agility] = 신속 / Haste
   EN: <style="highlight">If this unit's Speed is faster than the target's by 2 or more, Coin Power +1</style>\n\n[WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1\n\n[WinDuel] Gain 1 [Agility] next turn
   PL: <style="highlight">Jeśli własna szybkość jest o co najmniej 2 większa niż szybkość celu: moc monety +1</style>\n\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1\n\n[WinDuel] Zyskuje na następną turę: [Agility] 1
19. [Umiejętność powiązana 1081702 (ulepszenie 2) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Vibration] 횟수 1 증가</style>
   źródło: Skills_personality-08.json :: dataList[id=1081702].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Vibration] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada: [Vibration] (licznik +1)</style>
20. [Umiejętność powiązana 1081702 (ulepszenie 4) — opis] 자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 3 소모하여, 최종 위력 +1\n<style="highlight">[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1, 피해량 +40%</style>\n\n[WinDuel] 다음 턴에 [Agility] 1 얻음
   źródło: Skills_personality-08.json :: dataList[id=1081702].levelList[level=4].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WhenUse], [ChargeNoirAlly], [WinDuel], [Agility]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [WinDuel] = [합 승리시] / [Clash Win]; [Agility] = 신속 / Haste
   EN: If this unit's Speed is faster than the target's by 2 or more, Coin Power +1\n\n[WhenUse] Consume 3 [ChargeNoirAlly] Count to gain Final Power +1\n<style="highlight">[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +40% damage</style>\n\n[WinDuel] Gain 1 [Agility] next turn
   PL: Jeśli własna szybkość jest co najmniej o 2 wyższa niż u celu: moc monety +1\n\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 3), by zyskać moc końcową +1\n<style="highlight">[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc monety +1, obrażenia +40%</style>\n\n[WinDuel] Zyskuje na następną turę: [Agility] 1
21. [Umiejętność powiązana 1081702 (ulepszenie 4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-08.json :: dataList[id=1081702].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +<style="highlight">2</style> [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +<style="highlight">2</style>)
22. [Umiejętność powiązana 1081703 (ulepszenia 3–4) — nazwa] 삼봉 레인보우 오버로크
   źródło: Skills_personality-08.json :: dataList[id=1081703].levelList[level=3].name ; dataList[id=1081703].levelList[level=4].name
   limit: do 60 znaków
   EN: 2-needle Bottom Coverstitch Rainbow Overlock
   PL: Trzyigłowy Rainbow Overlock
23. [Umiejętność powiązana 1081703 (ulepszenie 3) — opis] [WideAreaRampage]\n\n[StartBattle] [SpreadingDyeAlly] 3 얻음 (턴당 1회)\n\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 5 소모하여, 코인 위력 +1\n[WhenUse] 자신의 [ChargeNoirAlly] 위력이 2 이상이면, 코인 위력 +1, 피해량 +10%\n[WhenUse] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n[WhenUse] 자신의 [CompressedCylinderIgnition]이 12 이상이면, 아래 효과 적용 (턴당 1회)\n- 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +30% (집중 전투면, 부위로 판정)\n- 최종 위력 +1\n- 모든 코인이 [SuperCoin]이 됨\n- 마지막 코인의 최종 위력 +4\n- 마지막 코인이 모든 공격 대상을 공격함\n- [EndSkill] [CompressedCylinderIgnition] 12 소모
   źródło: Skills_personality-08.json :: dataList[id=1081703].levelList[level=3].desc
   limit: do 840 znaków
   tokeny: zachowaj dokładnie: \n, [WideAreaRampage], [StartBattle], [SpreadingDyeAlly], [WhenUse], [ChargeNoirAlly], [Agility], [CompressedCylinderIgnition], [SuperCoin], [EndSkill]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [StartBattle] = [전투 시작시] / [Combat Start]; [SpreadingDyeAlly] = 글로스 미디엄 / Gloss Medium; [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [Agility] = 신속 / Haste; [CompressedCylinderIgnition] = 땀수조절장치 가속 / Stitch Count Regulator Acceleration; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin …
   EN: [WideAreaRampage]\n\n[StartBattle] Gain 3 [SpreadingDyeAlly] (once per turn)\n\n[WhenUse] Consume 5 [ChargeNoirAlly] Count to gain Coin Power +1\n[WhenUse] At 2+ [ChargeNoirAlly] Potency, Coin Power +1 and deal +10% damage\n[WhenUse] Gain 1 [Agility] next turn (once per turn)\n[WhenUse] At 12+ [CompressedCylinderIgnition], apply the following effects (once per turn):\n- Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)\n- Final Power +1\n- Convert all Coins into [SuperCoin]\n- The final Coin gains Final Power +4\n- The final Coin attacks all targets of the attack\n- [EndSkill] Consume 12 [CompressedCylinderIgnition]
   PL: [WideAreaRampage]\n\n[StartBattle] Zyskuje: [SpreadingDyeAlly] 3 (1 raz na turę)\n\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 5), by zyskać: moc monety +1\n[WhenUse] Jeśli moc efektu [ChargeNoirAlly] na sobie wynosi co najmniej 2: moc monety +1, obrażenia +10%\n[WhenUse] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)\n[WhenUse] Jeśli [CompressedCylinderIgnition] na sobie wynosi co najmniej 12, działają poniższe efekty (1 raz na turę)\n- Obrażenia +30% za każdy cel brakujący do wagi ataku tej umiejętności (w Walce skupionej liczone części)\n- Moc końcowa +1\n- Wszystkie monety zmieniają się: [SuperCoin]\n- Moc końcowa ostatniej monety +4\n- Ostatnia moneta atakuje wszystkie cele ataku\n- [EndSkill] Zużywa: [CompressedCylinderIgnition] 12
24. [Umiejętność powiązana 1081703 (ulepszenia 3–4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 4 증가
   źródło: Skills_personality-08.json :: dataList[id=1081703].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1081703].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +4 [ChargeNoirAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +4)
25. [Umiejętność powiązana 1081703 (ulepszenia 3–4) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-08.json :: dataList[id=1081703].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1081703].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
26. [Umiejętność powiązana 1081703 (ulepszenia 3–4) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_personality-08.json :: dataList[id=1081703].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1081703].levelList[level=4].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Umiejętność powiązana 1081703 (ulepszenie 3) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_personality-08.json :: dataList[id=1081703].levelList[level=3].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
28. [Umiejętność powiązana 1081703 (ulepszenia 3–4) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-08.json :: dataList[id=1081703].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1081703].levelList[level=4].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
29. [Umiejętność powiązana 1081703 (ulepszenia 3–4) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 자신의 [Agility]이 2 이상이면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_personality-08.json :: dataList[id=1081703].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=1081703].levelList[level=4].coinlist[#3].coindescs[#2].desc
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Umiejętność powiązana 1081703 (ulepszenie 4) — opis] [WideAreaRampage]\n\n[StartBattle] [SpreadingDyeAlly] 3 얻음 (턴당 1회)\n\n[WhenUse] 자신의 [ChargeNoirAlly] 횟수를 5 소모하여, 코인 위력 +1\n[WhenUse] 자신의 [ChargeNoirAlly] 위력 <style="highlight">2당</style>, 코인 위력 +1, 피해량 +10% <style="highlight">(각각 최대 2, 최대 20%)</style>\n[WhenUse] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n[WhenUse] 자신의 [CompressedCylinderIgnition]이 12 이상이면, 아래 효과 적용 (턴당 1회)\n- 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 피해량 +30% (집중 전투면, 부위로 판정)\n- 최종 위력 +1\n- 모든 코인이 [SuperCoin]이 됨\n- 마지막 코인의 최종 위력 +4\n- 마지막 코인이 모든 공격 대상을 공격함\n- [EndSkill] [CompressedCylinderIgnition] 12 소모
   źródło: Skills_personality-08.json :: dataList[id=1081703].levelList[level=4].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [WideAreaRampage], [StartBattle], [SpreadingDyeAlly], [WhenUse], [ChargeNoirAlly], [Agility], [CompressedCylinderIgnition], [SuperCoin], [EndSkill]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [StartBattle] = [전투 시작시] / [Combat Start]; [SpreadingDyeAlly] = 글로스 미디엄 / Gloss Medium; [WhenUse] = [사용시] / [On Use]; [ChargeNoirAlly] = 보존 / Preservation; [Agility] = 신속 / Haste; [CompressedCylinderIgnition] = 땀수조절장치 가속 / Stitch Count Regulator Acceleration; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin …
   EN: [WideAreaRampage]\n\n[StartBattle] Gain 3 [SpreadingDyeAlly] (once per turn)\n\n[WhenUse] Consume 5 [ChargeNoirAlly] Count to gain Coin Power +1\n[WhenUse] Coin Power +1 and deal +10% damage <style="highlight">for every 2 [ChargeNoirAlly] Potency on self (max 2 and 20%, respectively)</style>\n[WhenUse] Gain 1 [Agility] next turn (once per turn)\n[WhenUse] At 12+ [CompressedCylinderIgnition], apply the following effects (once per turn):\n- Deal +30% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)\n- Final Power +1\n- Convert all Coins into [SuperCoin]\n- The final Coin gains Final Power +4\n- The final Coin attacks all targets of the attack\n- [EndSkill] Consume 12 [CompressedCylinderIgnition]
   PL: [WideAreaRampage]\n\n[StartBattle] Zyskuje: [SpreadingDyeAlly] 3 (1 raz na turę)\n\n[WhenUse] Zużywa: [ChargeNoirAlly] (licznik 5), by zyskać: moc monety +1\n[WhenUse] Za <style="highlight">każde 2</style> punkty mocy [ChargeNoirAlly] na sobie: moc monety +1, obrażenia +10% <style="highlight">(maks. odpowiednio 2 i 20%)</style>\n[WhenUse] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)\n[WhenUse] Jeśli [CompressedCylinderIgnition] na sobie wynosi co najmniej 12, działają poniższe efekty (1 raz na turę)\n- Obrażenia +30% za każdy cel brakujący do wagi ataku tej umiejętności (w Walce skupionej liczone części)\n- Moc końcowa +1\n- Wszystkie monety zmieniają się: [SuperCoin]\n- Moc końcowa ostatniej monety +4\n- Ostatnia moneta atakuje wszystkie cele ataku\n- [EndSkill] Zużywa: [CompressedCylinderIgnition] 12
31. [Umiejętność powiązana 1081703 (ulepszenie 4) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-08.json :: dataList[id=1081703].levelList[level=4].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [Umiejętność powiązana 1081704 (ulepszenia 1,3,4) — nazwa] 시동
   źródło: Skills_personality-08.json :: dataList[id=1081704].levelList[level=1].name ; dataList[id=1081704].levelList[level=3].name ; dataList[id=1081704].levelList[level=4].name
   limit: do 40 znaków
   EN: Revving Up
   PL: Rozruch
33. [Umiejętność powiązana 1081704 (ulepszenie 1) — opis] [DuelCounter]\n\n[StartBattle] [SpreadingDyeAlly] 3 얻음 (턴당 1회)\n[StartBattle] 자신의 [ChargeNoirAlly] 횟수 4 증가 (턴당 1회)\n[StartBattle] 다음 턴에 [Agility] 1 얻음 (턴당 1회)
   źródło: Skills_personality-08.json :: dataList[id=1081704].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [StartBattle], [SpreadingDyeAlly], [ChargeNoirAlly], [Agility]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [SpreadingDyeAlly] = 글로스 미디엄 / Gloss Medium; [ChargeNoirAlly] = 보존 / Preservation; [Agility] = 신속 / Haste
   EN: [DuelCounter]\n\n[StartBattle] Gain 3 [SpreadingDyeAlly] (once per turn)\n[StartBattle] Gain +4 [ChargeNoirAlly] Count (once per turn)\n[StartBattle] Gain 1 [Agility] next turn (once per turn)
   PL: [DuelCounter]\n\n[StartBattle] Zyskuje: [SpreadingDyeAlly] 3 (1 raz na turę)\n[StartBattle] Zyskuje: [ChargeNoirAlly] (licznik +4) (1 raz na turę)\n[StartBattle] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)
34. [Umiejętność powiązana 1081704 (ulepszenia 1,3,4) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 자신의 [ChargeNoirAlly] 횟수 2 증가
   źródło: Skills_personality-08.json :: dataList[id=1081704].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1081704].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1081704].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [ChargeNoirAlly]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [ChargeNoirAlly] = 보존 / Preservation
   EN: [OnSucceedAttack] Gain +2 [ChargeNoirAlly] Count
   PL: [OnSucceedAttack] Zyskuje: [ChargeNoirAlly] (licznik +2)
35. [Umiejętność powiązana 1081704 (ulepszenie 3) — opis] [DuelCounter]\n<style="highlight">자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1</style>\n\n[StartBattle] [SpreadingDyeAlly] 3 얻음 (턴당 1회)\n[StartBattle] 자신의 [ChargeNoirAlly] 횟수 4 증가 (턴당 1회)\n[StartBattle] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n<style="highlight">[BeforeUse] 자신의 [CompressedCylinderIgnition]이 12 이상이면, 대신 ‘삼봉 레인보우 오버로크’로 발동됨 (턴당 1회)</style>
   źródło: Skills_personality-08.json :: dataList[id=1081704].levelList[level=3].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [SpreadingDyeAlly], [ChargeNoirAlly], [Agility], [BeforeUse], [CompressedCylinderIgnition]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [SpreadingDyeAlly] = 글로스 미디엄 / Gloss Medium; [ChargeNoirAlly] = 보존 / Preservation; [Agility] = 신속 / Haste; [BeforeUse] = [사용전] / [Before Use]; [CompressedCylinderIgnition] = 땀수조절장치 가속 / Stitch Count Regulator Acceleration
   EN: [DuelCounter]\n<style="highlight">If this unit's Speed is faster than the target's by 2 or more, Coin Power +1</style>\n\n[StartBattle] Gain 3 [SpreadingDyeAlly] (once per turn)\n[StartBattle] Gain +4 [ChargeNoirAlly] Count (once per turn)\n[StartBattle] Gain 1 [Agility] next turn (once per turn)\n<style="highlight">[BeforeUse] At 12+ [CompressedCylinderIgnition], use "2-needle Bottom Coverstitch Rainbow Overlock" instead (once per turn)</style>
   PL: [DuelCounter]\n<style="highlight">Jeśli własna szybkość jest o co najmniej 2 większa niż szybkość celu: moc monety +1</style>\n\n[StartBattle] Zyskuje: [SpreadingDyeAlly] 3 (1 raz na turę)\n[StartBattle] Zyskuje: [ChargeNoirAlly] (licznik +4) (1 raz na turę)\n[StartBattle] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)\n<style="highlight">[BeforeUse] Jeśli [CompressedCylinderIgnition] na sobie to min. 12, zamiast niej działa ‘Trzyigłowy Rainbow Overlock’ (1 raz na turę)</style>
36. [Umiejętność powiązana 1081704 (ulepszenie 4) — opis] [DuelCounter]\n자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n\n[StartBattle] [SpreadingDyeAlly] 3 얻음 (턴당 1회)\n[StartBattle] 자신의 [ChargeNoirAlly] 횟수 4 증가 (턴당 1회)\n[StartBattle] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n[BeforeUse] 자신의 [CompressedCylinderIgnition]이 12 이상이면, 대신 ‘삼봉 레인보우 오버로크’로 발동됨 (턴당 1회)\n\n<style="highlight">[WhenUse] 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-08.json :: dataList[id=1081704].levelList[level=4].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [DuelCounter], [StartBattle], [SpreadingDyeAlly], [ChargeNoirAlly], [Agility], [BeforeUse], [CompressedCylinderIgnition], [WhenUse]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [StartBattle] = [전투 시작시] / [Combat Start]; [SpreadingDyeAlly] = 글로스 미디엄 / Gloss Medium; [ChargeNoirAlly] = 보존 / Preservation; [Agility] = 신속 / Haste; [BeforeUse] = [사용전] / [Before Use]; [CompressedCylinderIgnition] = 땀수조절장치 가속 / Stitch Count Regulator Acceleration; [WhenUse] = [사용시] / [On Use]
   EN: [DuelCounter]\nIf this unit's Speed is faster than the target's by 2 or more, Coin Power +1\n\n[StartBattle] Gain 3 [SpreadingDyeAlly] (once per turn)\n[StartBattle] Gain +4 [ChargeNoirAlly] Count (once per turn)\n[StartBattle] Gain 1 [Agility] next turn (once per turn)\n[BeforeUse] At 12+ [CompressedCylinderIgnition], use "2-needle Bottom Coverstitch Rainbow Overlock" instead (once per turn)\n\n<style="highlight">[WhenUse] At 3+ [ChargeNoirAlly] Potency, Coin Power +1</style>
   PL: [DuelCounter]\nJeśli własna szybkość jest co najmniej o 2 wyższa niż u celu: moc monety +1\n\n[StartBattle] Zyskuje: [SpreadingDyeAlly] 3 (1 raz na turę)\n[StartBattle] Zyskuje: [ChargeNoirAlly] (licznik +4) (1 raz na turę)\n[StartBattle] Zyskuje na następną turę: [Agility] 1 (1 raz na turę)\n[BeforeUse] Jeśli [CompressedCylinderIgnition] na sobie to min. 12, zamiast niej działa ‘Trzyigłowy Rainbow Overlock’ (1 raz na turę)\n\n<style="highlight">[WhenUse] Jeśli [ChargeNoirAlly] na sobie ma moc co najmniej 3: moc monety +1</style>
37. [Umiejętność powiązana 1081704 (ulepszenie 4) — moneta 2, efekt 1 — opis] <style="highlight">[OnSucceedAttack] [Vibration] 횟수 1 증가</style>
   źródło: Skills_personality-08.json :: dataList[id=1081704].levelList[level=4].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Pasywka bojowa [1081701] — nazwa] 자동 보호 모드
   źródło: Passives.json :: dataList[id=1081701].name
   limit: do 40 znaków
   EN: Automatic Safestitch Mode
   PL: Tryb auto-ochrony
39. [Pasywka bojowa [1081701] — opis] 전투 시작 시 자신의 최대 체력의 ([ChargeNoirAlly] 위력 + [Agility] x 2)%만큼 보호막 얻음 (최대 8%)\n\n자신을 포함한 <르누아르> 소속 아군 인격이 적에게 피격 후 해당 스킬 공격 종료 시 공격자를 ‘실 걸기’로 일방 공격함 (턴당 1회)
   źródło: Passives.json :: dataList[id=1081701].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoirAlly], [Agility]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [Agility] = 신속 / Haste
   EN: Combat Start: Gain Shield equal to ([ChargeNoirAlly] Potency + [Agility] x 2)% of this unit's max HP (max 8%)\n\nIf an enemy's Skill hit allied <Le Noir> Identities including this unit, at Attack End of the said Skill, use "Threading" against the attacker as an Unopposed Attack (once per turn)
   PL: Na początku walki zyskuje Tarczę równą (moc [ChargeNoirAlly] + [Agility] x 2)% maks. HP (maks. 8%)\n\nGdy wróg trafi sojuszniczą Tożsamość <Le Noir> (także tę), po tej umiejętności atakuje napastnika jednostronnie: ‘Nawlekanie’ (1 raz na turę)
40. [Pasywka bojowa [1081702] — nazwa] 초고속 SPM
   źródło: Passives.json :: dataList[id=1081702].name
   limit: do 40 znaków
   EN: Ultra-High-Speed SPM
   PL: Ultraszybkie SPM
41. [Pasywka bojowa [1081702] — opis] 전투 중 누적으로 자신의 [ChargeNoirAlly] 횟수를 10 소모할 때마다 [ChargeNoirAlly] 위력 1 얻음\n\n전투 종료 시 자신의 [ChargeNoirAlly] 횟수를 2 소모하여, 다음 턴에 [Agility] 1 얻음 (최대 2)\n\n[Agility]을 얻을 때, 해당 수치만큼 이번 턴에 [CompressedCylinderIgnition] 얻음
   źródło: Passives.json :: dataList[id=1081702].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeNoirAlly], [Agility], [CompressedCylinderIgnition]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [Agility] = 신속 / Haste; [CompressedCylinderIgnition] = 땀수조절장치 가속 / Stitch Count Regulator Acceleration
   EN: Gain 1 [ChargeNoirAlly] Potency for every 10 cumulative [ChargeNoirAlly] Count this unit consumes in this Encounter\n\nCombat End: Consume 2 [ChargeNoirAlly] Count to gain 1 [Agility] next turn (max 2)\n\nWhen gaining [Agility], gain [CompressedCylinderIgnition] this turn equal to the amount gained
   PL: Za każde łącznie 10 punktów licznika [ChargeNoirAlly] zużytych w walce zyskuje: [ChargeNoirAlly] (moc 1)\n\nNa koniec walki zużywa: [ChargeNoirAlly] (licznik 2), by zyskać na następną turę: [Agility] 1 (maks. 2)\n\nPrzy zyskaniu [Agility] zyskuje w tej turze tyle samo: [CompressedCylinderIgnition]
42. [Pasywka bojowa [1081703] — nazwa] 컬러 스티치
   źródło: Passives.json :: dataList[id=1081703].name
   limit: do 40 znaków
   EN: Color Stitch
   PL: Color Stitch
43. [Pasywka bojowa [1081703] — opis] 기본 스킬의 공격 적중 시 대상에게 [ThreadDyeAlly] 1 부여 (스킬당 1회, 집중 전투면, 부위로 판정)\n- 자신에게 [SpreadingDyeAlly]이 있으면, 적중한 대상을 제외한 무작위 적 2명에게 추가로 [ThreadDyeAlly] 1 부여
   źródło: Passives.json :: dataList[id=1081703].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [ThreadDyeAlly], [SpreadingDyeAlly]
   znaczenie tagów: [ThreadDyeAlly] = 염색실 / Dyed Thread; [SpreadingDyeAlly] = 글로스 미디엄 / Gloss Medium
   EN: On Base Skill Hit, inflict 1 [ThreadDyeAlly] on target (once per Skill; in Focused Encounters, the Part)\n- If this unit has [SpreadingDyeAlly], inflict 1 [ThreadDyeAlly] on 2 more random enemies in addition to the target hit
   PL: Przy trafieniu bazową umiejętnością nakłada na cel: [ThreadDyeAlly] 1 (1 raz na umiejętność; w Walce skupionej liczone części)\n- Jeśli ma efekt [SpreadingDyeAlly], nakłada też na 2 losowych wrogów poza trafionym: [ThreadDyeAlly] 1
44. [Pasywka bojowa [1081711] — nazwa] 자동 보호 모드
   źródło: Passives.json :: dataList[id=1081711].name
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Pasywka bojowa [1081711] — opis] 전투 시작 시 자신의 최대 체력의 ([ChargeNoirAlly] 위력 <style="highlight">x 2</style> + [Agility] x <style="highlight">4</style>)%만큼 보호막 얻음 (최대 <style="highlight">16%</style>)\n\n자신을 포함한 <르누아르> 소속 아군 인격이 적에게 피격 후 해당 스킬 공격 종료 시 공격자를 ‘실 걸기’로 일방 공격함 (턴당 1회)
   źródło: Passives.json :: dataList[id=1081711].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="highlight">, </style>, \n, [ChargeNoirAlly], [Agility]
   znaczenie tagów: [ChargeNoirAlly] = 보존 / Preservation; [Agility] = 신속 / Haste
   EN: Combat Start: Gain Shield equal to ([ChargeNoirAlly] Potency <style="highlight">x 2</style> + [Agility] x <style="highlight">4</style>)% of this unit's max HP (max <style="highlight">16%</style>)\n\nIf an enemy's Skill hit allied <Le Noir> Identities including this unit, at Attack End of the said Skill, use "Threading" against the attacker as an Unopposed Attack (once per turn)
   PL: Na początku walki zyskuje Tarczę równą (moc [ChargeNoirAlly] <style="highlight">x 2</style> + [Agility] x <style="highlight">4</style>)% maks. HP (maks. <style="highlight">16%</style>)\n\nGdy wróg trafi sojuszniczą Tożsamość <Le Noir> (także tę), po tej umiejętności atakuje napastnika jednostronnie: ‘Nawlekanie’ (1 raz na turę)
46. [Pasywka wsparcia [1081721] — nazwa] 네일드 스티치
   źródło: Passives.json :: dataList[id=1081721].name
   limit: do 40 znaków
   EN: Nailed Stitch
   PL: Nailed Stitch
47. [Pasywka wsparcia [1081721] — opis] 전투 종료 시 부정적인 효과가 6개 이상 있는 적 중 최대 체력이 가장 높은 적 1명에게 다음 턴에 [Binding] 1 부여 (집중 전투면, 부위로 판정)\n- 전장에 <르누아르> 소속 아군 인격이 3명 이상 있으면, 6개 대신 4개 이상 있는 적에게 부여
   źródło: Passives.json :: dataList[id=1081721].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Combat End: Inflict 1 [Binding] next turn on 1 enemy with the highest max HP, among enemies that have 6 or more types of negative effect (in Focused Encounters, the Part)\n- If there are 3 or more allied <Le Noir> Identities on the field, select among enemies that have 4 or more types of negative effect instead
   PL: Na koniec walki 1 wróg z najwyższym maks. HP spośród mających co najmniej 6 negatywnych efektów otrzymuje na następną turę: [Binding] 1 (w Walce skupionej liczone części)\n- Jeśli na polu walki są co najmniej 3 sojusznicze Tożsamości <Le Noir>, wystarczą 4 efekty zamiast 6
48. [Kwestia głosowa [get_10817_1] — sytuacja] 인격 획득
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=get_10817_1].desc
   limit: do 120 znaków
   EN: Identity Acquisition
   PL: Pozyskanie Tożsamości
49. [Kwestia głosowa [get_10817_1] (Identity Acquisition)] 염료를 사러 오셨다고요? 뭐, 아슬아슬하지만 못 팔 등급은 아니고… 자, 순번표요.\n…아, 다리는 신경 쓰지 마요. 낯선 분이 다가오면 멋대로 봉제선을 노리게 되어있거든요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=get_10817_1].dlg
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Here to buy some dye? Right, let's see... It's close, but your Prestige Tier is just above the cutoff line, so... here's your ticket.\n... Oh, ignore the leg. It goes straight for the seams when someone it doesn't recognize gets too close. Automatically.
   PL: Po barwnik pan przyszedł? No, ledwo, ledwo, ale ranga wystarcza, żeby sprzedać… Proszę, numerek.\n…A, na nogę proszę nie zważać. Kiedy podchodzi ktoś obcy, sama zaczyna celować w szwy.
50. [Kwestia głosowa [lobby_morning_10817_1] — sytuacja] 아침 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=lobby_morning_10817_1].desc
   limit: do 120 znaków
   EN: Morning Greeting
   PL: Poranne powitanie
51. [Kwestia głosowa [lobby_morning_10817_1] (Morning Greeting)] 매번 줄이 이렇게까지 늘어질 필요가 있는지 생각하게 되네요… 제 염료를 찾아 주는 건 좋기는 한데… 잠깐 있는 시즌 오프 시간에도 쉴 새가 없으니… 하.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=lobby_morning_10817_1].dlg
   limit: do 400 znaków
   EN: Look how far back the line goes. I don't get why it has to be that long every single time. I understand why everyone's here, and I do appreciate that it's my dyes they've come to buy... But I've been running full steam for a while now, without even a moment to catch my breath during the off-seasons... *sigh*
   PL: Zastanawiam się, czy ta kolejka za każdym razem musi być aż taka długa… To miłe, że przychodzą po moje barwniki… ale nawet w krótkiej przerwie między sezonami nie mam chwili wytchnienia… Ech.
52. [Kwestia głosowa [lobby_noon_10817_1] — sytuacja] 점심 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=lobby_noon_10817_1].desc
   limit: do 120 znaków
   EN: Afternoon Greeting
   PL: Popołudniowe powitanie
53. [Kwestia głosowa [lobby_noon_10817_1] (Afternoon Greeting)] 이번 시즌은 노을빛호숫물염료를 찾는 분이 엄청 많네요. 시즌의 딱 중간쯤 온 것 같은데, 아직도 순번표가 1200번대라니… 뭐, 유행이 마구 바뀌는 것도 싫은 일이죠. 뭐니 뭐니 해도 지금을 유지하는 게 좋은 편이니까.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=lobby_noon_10817_1].dlg
   limit: do 380 znaków
   EN: If I had to name this season's most popular, it'd be Sunset Lakewater Dye. We're about halfway through the season, and I'm still calling numbers in the 1200 something... Then again, I'd hate for the trend to change every time I turned around. I like being able to count on a color staying in fashion.
   PL: W tym sezonie strasznie dużo osób chce barwnik z wody jeziora o zachodzie słońca. To chyba już środek sezonu, a numerki wciąż po 1200… No, moda zmieniająca się jak szalona też jest nieznośna. Grunt, żeby utrzymać to, co jest teraz.
54. [Kwestia głosowa [lobby_night_10817_1] — sytuacja] 저녁 인사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=lobby_night_10817_1].desc
   limit: do 120 znaków
   EN: Evening Greeting
   PL: Wieczorne powitanie
55. [Kwestia głosowa [lobby_night_10817_1] (Evening Greeting)] 아, 이번 시즌은 여기까지거든요. 죄송하지만 이번 염료 순번표는 이제 더 못 드려요…\n어, 지금 화내시는 건가요? 음… 별로 추천 안 드리는데.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=lobby_night_10817_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Sorry, but we're done for the season. I've given out the last number ticket for this dye...\nHang on. Are you actually flipping out on me? Hmm... I don't really recommend that kind of attitude when you're here.
   PL: A, na ten sezon to już koniec. Przykro mi, ale numerków na ten barwnik więcej nie wydaję…\nOjej, pan się złości? Hmm… Raczej bym nie radziła.
56. [Kwestia głosowa [smalltalk_10817_1] — sytuacja] 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=smalltalk_10817_1].desc
   limit: do 120 znaków
   EN: Chatter #1
   PL: Rozmowa 1
57. [Kwestia głosowa [smalltalk_10817_1] (Chatter #1)] …아, 괜히 주변에 있는 염료 만질 생각은 하지 마세요. 당신은 닿으면 엄청 아플 테니까. 저요? 저는… 이제 안 아파서 괜찮아요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=smalltalk_10817_1].dlg
   limit: do 240 znaków
   EN: ... Oh, don't even think about touching those dyes. You'd be in for a world of pain if any of that gets on you. How do I deal with it? Well, I'm... fine. It doesn't hurt me anymore.
   PL: …A, i proszę nie dotykać sobie ot tak barwników, które tu stoją. Pana okropnie by zabolało. Ja? Mnie… już nie boli, więc nic mi nie jest.
58. [Kwestia głosowa [smalltalk_10817_2] — sytuacja] 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=smalltalk_10817_2].desc
   limit: do 120 znaków
   EN: Chatter #2
   PL: Rozmowa 2
59. [Kwestia głosowa [smalltalk_10817_2] (Chatter #2)] 눈물은 제때제때 터트려줘야죠. 참고 있으면 상태만 안 좋아질 뿐이니까. …아니, 제 얘기가 아니고 저 원료 얘기라고요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=smalltalk_10817_2].dlg
   limit: do 300 znaków
   EN: If the tears are ready to burst, let them. Holding them back doesn't do a thing except make things worse. ... What? You thought I was dropping hints about how I'm feeling? No, I was talking about the raw material. That one over there.
   PL: Łzy trzeba przekłuwać na czas. Jak się je tłumi, tylko psuje się ich stan. …Nie, to nie o mnie. Mówię o surowcu.
60. [Kwestia głosowa [smalltalk_10817_3] — sytuacja] 대화 3
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=smalltalk_10817_3].desc
   limit: do 120 znaków
   EN: Chatter #3
   PL: Rozmowa 3
61. [Kwestia głosowa [smalltalk_10817_3] (Chatter #3)] 오, 랭콜로르… 랭콜로르… 깊은바다염료 말씀하시는 건가? 그걸 아직도 찾는 사람이 있네요?\n뭐… 대기는 없어요. 값도 좀 싸게 해드리죠. …저는 그 색, 좋아하는 편이었거든요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=smalltalk_10817_3].dlg
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Uh, L'Incolore... L'Incolore... You mean the Deep-sea Dye? I thought customers had stopped coming in for that one.\nWell, one advantage to liking a color nobody's asking for: no line. I'll even cut you a deal on the price. ... I used to have a soft spot for that color.
   PL: O, L’Incolore… L’Incolore… Chodzi panu o barwnik głębinowy? Ktoś go jeszcze szuka?\nNo… kolejki na niego nie ma. Policzę też trochę taniej. …Ja akurat ten kolor lubiłam.
62. [Kwestia głosowa [smalltalk_10817_4] — sytuacja] 동기화 후 대화 1
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=smalltalk_10817_4].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 1
   PL: Rozmowa po synchronizacji 1
63. [Kwestia głosowa [smalltalk_10817_4] (Post-Uptie Chat 1)] 손님? 괜히 제 팔다리가 오해할 법한 행동은 안 해주셨으면 하는데요. 갑자기 손을 번쩍 든다던가, 이리저리 뛴다던가… 예측하기 어려운 행동을 하시면 이 다리가 보호 모드로 들어가 버린다고요. 아니면 그냥 새로 시작하고 싶으신 건가?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=smalltalk_10817_4].dlg
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Excuse me, dear customer. I'd appreciate it if you didn't give my arms and legs the wrong idea. One hand goes up out of nowhere, then you dart from one side to the other... Just letting you know that my limbs switch to protection mode if you move in ways they can't predict.\nUnless you wanted to start over from the beginning again...?
   PL: Proszę pana? Wolałabym, żeby nie robił pan nic, co moje ręce i nogi mogłyby źle zrozumieć. Nagle podniesiona ręka, skakanie na boki… Przy nieprzewidywalnych ruchach ta noga przechodzi w tryb ochrony.\\nA może chce pan zacząć wszystko od nowa?
64. [Kwestia głosowa [smalltalk_10817_5] — sytuacja] 동기화 후 대화 2
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=smalltalk_10817_5].desc
   limit: do 120 znaków
   EN: Post-Uptie Chat 2
   PL: Rozmowa po synchronizacji 2
65. [Kwestia głosowa [smalltalk_10817_5] (Post-Uptie Chat 2)] 여섯 시즌 전에 받아 가놓고 클레임을 걸겠다고요? 오… 그래요? 그럴 수 있죠. 제가 바빠서 대화로 진행하기는 어렵고요.\n음… 괜찮은 색이네요. 알고 계셨어요? 본인 몸에서도 선명한 염료가 나온다는 사실을. 색상 수정은 이걸로 도와드릴게요?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=smalltalk_10817_5].dlg
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Six seasons ago, was it? That's when you picked up that dye, and you're back with a complaint only <i>now</i>? Oh, I see... Sure, guess I can fit you in—just a bit too busy right now to talk through it.\nHmm. That's quite a nice shade. Did you know your body could produce a dye this vivid? Anyway, how about I use this for the "color correction" you wanted?
   PL: Odebrał pan barwnik sześć sezonów temu i teraz składa reklamację? Och… Tak? Bywa. Jestem zajęta, więc trudno będzie to załatwić rozmową.\nHmm… ładny kolor. Wiedział pan? Z pana ciała też wychodzi bardzo żywy barwnik. Może tym poprawimy panu kolor?
66. [Kwestia głosowa [gacksung_10817_1] — sytuacja] 동기화 진행
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=gacksung_10817_1].desc
   limit: do 120 znaków
   EN: Uptying
   PL: Synchronizacja
67. [Kwestia głosowa [gacksung_10817_1] (Uptying)] 제가 제일 싫어하는 걸 다 가져오셨네요? 순번표 무시, 공격적인 언성, 거짓 신 언급.\n제 머리를 아프게 하셨으니… 저도 그렇게 해드릴 수밖에 없겠네요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=gacksung_10817_1].dlg
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You didn't miss a single thing I've no patience for. Cut the line, yelled at me, and even brought up the false god.\nYou've given me quite a headache, so... I suppose I should return the favor to your head.
   PL: Przyniósł pan wszystko, czego najbardziej nie znoszę. Ignorowanie numerków, podniesiony głos i wzmianka o fałszywym bogu.\nBoli mnie przez pana głowa… więc nie mam wyjścia, muszę się odwdzięczyć tym samym.
68. [Kwestia głosowa [neglect_10817_1] — sytuacja] 방치
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=neglect_10817_1].desc
   limit: do 120 znaków
   EN: Idle
   PL: Bezczynność
69. [Kwestia głosowa [neglect_10817_1] (Idle)] 요새는 하늘색도 괜찮은 것 같단 말이지…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=neglect_10817_1].dlg
   limit: do 120 znaków
   EN: You know, sky blue's been growing on me lately...
   PL: Ostatnio błękit nieba też mi się całkiem podoba…
70. [Kwestia głosowa [formation_10817_1] — sytuacja] 인격 편성
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=formation_10817_1].desc
   limit: do 120 znaków
   EN: Deployment
   PL: Wybór do składu
71. [Kwestia głosowa [formation_10817_1] (Deployment)] 바쁘니까 빨리 좀 골라요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=formation_10817_1].dlg
   limit: do 120 znaków
   EN: Can you make your pick already? I have orders waiting.
   PL: Jestem zajęta, proszę szybko wybierać.
72. [Kwestia głosowa [battleentry_10817_1] — sytuacja] 입장
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battleentry_10817_1].desc
   limit: do 120 znaków
   EN: Stage Entry
   PL: Wejście na etap
73. [Kwestia głosowa [battleentry_10817_1] (Stage Entry)] 늦으면 변색되니까…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battleentry_10817_1].dlg
   limit: do 120 znaków
   EN: Need to deliver it fast before the color changes...
   PL: Jak się spóźnię, zmieni kolor…
74. [Kwestia głosowa [battle_select_10817_1] — sytuacja] 전투 중 인격 선택
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_select_10817_1].desc
   limit: do 120 znaków
   EN: Viewed in Battle
   PL: Wybór w walce
75. [Kwestia głosowa [battle_select_10817_1] (Viewed in Battle)] 혹시라도 염료 훔칠 생각하지 마요. 다 보여요.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_select_10817_1].dlg
   limit: do 120 znaków
   EN: If you're thinking of pocketing a dye, don't. Yes, I can see you.
   PL: Proszę nawet nie myśleć o kradzieży barwnika. Wszystko widzę.
76. [Kwestia głosowa [battle_endcommand_10817_1] — sytuacja] 공격시작
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_endcommand_10817_1].desc
   limit: do 120 znaków
   EN: Commencing Attack
   PL: Rozpoczęcie ataku
77. [Kwestia głosowa [battle_endcommand_10817_1] (Commencing Attack)] 스며들게.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_endcommand_10817_1].dlg
   limit: do 120 znaków
   EN: Let it soak in.
   PL: Niech wsiąknie.
78. [Kwestia głosowa [battle_enemy_break_10817_1] — sytuacja] 적 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_enemy_break_10817_1].desc
   limit: do 120 znaków
   EN: Enemy Stagger
   PL: Przełamanie wroga
79. [Kwestia głosowa [battle_enemy_break_10817_1] (Enemy Stagger)] …그렁그렁 맺혔네.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_enemy_break_10817_1].dlg
   limit: do 120 znaków
   EN: ... Ready to be popped, those blubber-bubbles.
   PL: …Aż się zaszkliło.
80. [Kwestia głosowa [battle_break_10817_1] — sytuacja] 흐트러질 시 대사
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_break_10817_1].desc
   limit: do 120 znaków
   EN: Staggered
   PL: Przełamanie
81. [Kwestia głosowa [battle_break_10817_1] (Staggered)] …흐음.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_break_10817_1].dlg
   limit: do 120 znaków
   EN: ... Hmm.
   PL: …Hmm.
82. [Kwestia głosowa [battle_kill_10817_1] — sytuacja] 적 처치
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_kill_10817_1].desc
   limit: do 120 znaków
   EN: Enemy Killed
   PL: Pokonanie wroga
83. [Kwestia głosowa [battle_kill_10817_1] (Enemy Killed)] 으, 색이 별로야.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_kill_10817_1].dlg
   limit: do 120 znaków
   EN: Oh, yuck. Not this color.
   PL: Fuj, brzydki kolor.
84. [Kwestia głosowa [battle_dead_10817_1] — sytuacja] 본인 사망
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_dead_10817_1].desc
   limit: do 120 znaków
   EN: Death
   PL: Własna śmierć
85. [Kwestia głosowa [battle_dead_10817_1] (Death)] 아… 나도 옷 한 번 지어보고 싶었는데…
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_dead_10817_1].dlg
   limit: do 120 znaków
   EN: Ah... Never got to make an outfit of my own...
   PL: Ach… a tak chciałam kiedyś uszyć ubranie…
86. [Kwestia głosowa [choice_success_p_10817_2] — sytuacja] 선택지 성공
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=choice_success_p_10817_2].desc
   limit: do 120 znaków
   EN: Check Passed
   PL: Udana próba
87. [Kwestia głosowa [choice_success_p_10817_2] (Check Passed)] 자, 이 색하고 이 색. 베스트 매치지?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=choice_success_p_10817_2].dlg
   limit: do 120 znaków
   EN: There, these two colors. Tell me that isn't a perfect match.
   PL: Proszę, ten kolor i ten. Idealne połączenie, co?
88. [Kwestia głosowa [choice_fail_n_10817_1] — sytuacja] 선택지 실패
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=choice_fail_n_10817_1].desc
   limit: do 120 znaków
   EN: Check Failed
   PL: Nieudana próba
89. [Kwestia głosowa [choice_fail_n_10817_1] (Check Failed)] …이게 무슨 해괴망측한 색이야?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=choice_fail_n_10817_1].dlg
   limit: do 120 znaków
   EN: ... Awful color. I don't even know what I'd call that.
   PL: …Co to za dziwaczny, potworny kolor?
90. [Kwestia głosowa [battle_clear_10817_1] — sytuacja] 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_clear_10817_1].desc
   limit: do 120 znaków
   EN: Victory Cry
   PL: Zwycięstwo
91. [Kwestia głosowa [battle_clear_10817_1] (Victory Cry)] 하아… 바쁜데 진상 손님까지 몰려서 진짜 골치 아프네요… 아, 기다렸죠? 미안해요. 무슨 염료가 필요하다고 하셨죠?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_clear_10817_1].dlg
   limit: do 220 znaków
   EN: *sigh* As if I didn't have enough to do. Trust the worst customers to all come in together... Oh, were you next? Sorry for the wait. Which dye did you say you needed?
   PL: Haa… Urwanie głowy, a jeszcze zwalili się uciążliwi klienci, naprawdę można oszaleć… A, czekał pan? Przepraszam. Jaki to barwnik miał być?
92. [Kwestia głosowa [battle_clear_ex_10817_1] — sytuacja] EX CLEAR 전투 승리
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_clear_ex_10817_1].desc
   limit: do 120 znaków
   EN: Extra Conditions Fulfilled
   PL: Zwycięstwo EX CLEAR
93. [Kwestia głosowa [battle_clear_ex_10817_1] (Extra Conditions Fulfilled)] 이건 근막… 이건 대동맥인가? 잘 꼬면 실타래로 쓸 수 있겠어. 이제 조금만 더 모으면… 내 옷도 하나 지을 수 있겠네. 훗.
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_clear_ex_10817_1].dlg
   limit: do 300 znaków
   EN: This one's the fascial structure... and is that the aorta? Get a good, even twist on it, and I'd get a skein I could actually work with. Just a little more to collect—until I have enough materials to make something I can wear. Heh.
   PL: To powięź… a to aorta? Jak się dobrze skręci, nada się na motek. Jeszcze tylko trochę uzbieram… i będę mogła uszyć ubranie także dla siebie. Hm.
94. [Kwestia głosowa [battle_defeat_10817_1] — sytuacja] 전투 패배
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_defeat_10817_1].desc
   limit: do 120 znaków
   EN: Defeat Wail
   PL: Porażka
95. [Kwestia głosowa [battle_defeat_10817_1] (Defeat Wail)] 이방인들 때문에… 염료도 엉망이 됐고, 대기 순번은 하나도 쳐내질 못했네… 이참에 그냥 저놈들하고 계약 끊어버릴까…?
   źródło: PersonalityVoiceDlg/Voice_Ishmael_Contem2_10817.json :: dataList[id=battle_defeat_10817_1].dlg
   limit: do 210 znaków
   EN: Thanks to those strangers... the dye's completely ruined, and the queue's getting ever longer... Maybe it's time I just... called off the deal with that bunch...?
   PL: Przez tych obcych… barwniki do niczego, a z kolejki nikogo nie udało się obsłużyć… Może przy okazji zerwać z nimi umowę…?
