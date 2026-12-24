# Dary E.G.O (E.G.O Gifts) — Lochy Fabularne i Lochy Lustra (część c) — Limbus Company

Nazwy, pełne opisy i skrócone opisy wszystkich Darów E.G.O oraz kategorii i warunków ich odblokowania.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Dar E.G.O: EGOgift_MirrorDungeon (część 2/2)
- plik gry: `EGOgift_MirrorDungeon.json`

1. [Dar E.G.O [19097] — nazwa] 장식된 편자+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19097].name
   limit: do 40 znaków
   EN: Ornamental Horseshoe+
   PL: Zdobna podkowa+
2. [Dar E.G.O [19097] — opis] 턴 시작 시, [Breath] 위력을 보유하지 않은 무작위 아군 하나에게 <style="upgradeHighlight">[Breath] 위력 3 부여.</style>\n\n모든 아군이 [Breath] 상태일 경우, 효과가 변경되어 모든 아군에게 <style="upgradeHighlight">[Breath] 횟수 2 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19097].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Turn Start: <style="upgradeHighlight">apply 3 [Breath] Potency</style> to a random ally without [Breath] Potency.\n\nWhen all allies have [Breath], <style="upgradeHighlight">apply 2 [Breath]</style> Count to all allies instead.
   PL: Początek tury: 1 losowy sojusznik bez mocy efektu [Breath] zyskuje: <style="upgradeHighlight">[Breath] (moc 3).</style>\n\nGdy wszyscy mają efekt [Breath], wszyscy zyskują: <style="upgradeHighlight">[Breath] (licznik +2).</style>
3. [Dar E.G.O [19097] — opis skrócony] [Breath] 위력 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19097].simpleDesc[abilityID=19097].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Apply 3 [Breath] Potency
   PL: Nakłada: [Breath] (moc 3).
4. [Dar E.G.O [19097] — opis skrócony] [Breath] 횟수 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19097].simpleDesc[abilityID=190971].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Apply 2 [Breath]
   PL: Nakłada: [Breath] (licznik +2).
5. [Dar E.G.O [29097] — nazwa] 장식된 편자++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29097].name
   limit: do 40 znaków
   EN: Ornamental Horseshoe++
   PL: Zdobna podkowa++
6. [Dar E.G.O [29097] — opis] 턴 시작 시, [Breath] 위력을 보유하지 않은 <style="upgradeHighlight">무작위 아군 둘</style>에게 [Breath] 위력 3 부여.\n\n모든 아군이 [Breath] 상태일 경우, 효과가 변경되어 모든 아군에게 <style="upgradeHighlight">[Breath] 횟수 3 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29097].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Turn Start: apply 3 [Breath] Potency to <style="upgradeHighlight">2 random allies</style> without [Breath] Potency.\n\nWhen all allies have [Breath], <style="upgradeHighlight">apply 3 [Breath]</style> Count to all allies instead.
   PL: Początek tury: <style="upgradeHighlight">2 losowych</style> bez mocy efektu [Breath] dostaje [Breath] (moc 3).\n\nGdy wszyscy mają efekt [Breath], wszyscy zyskują: <style="upgradeHighlight">[Breath] (licznik +3).</style>
7. [Dar E.G.O [29097] — opis skrócony] [Breath] 위력 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29097].simpleDesc[abilityID=29097].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Apply 3 [Breath] Potency
   PL: Nakłada: [Breath] (moc 3)
8. [Dar E.G.O [29097] — opis skrócony] [Breath] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29097].simpleDesc[abilityID=290971].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Apply 3 [Breath]
   PL: Nakłada: [Breath] (licznik +3)
9. [Dar E.G.O [9098] — nazwa] 복주머니
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].name
   limit: do 40 znaków
   EN: Lucky Pouch
   PL: Woreczek na szczęście
10. [Dar E.G.O [9098] — opis] 턴 시작 시, [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n전투 시작 단계에서 [Breath] 상태인 무작위 아군이 스킬을 사용하여 적에게 치명타 피해를 입힐 경우, 다음 턴 시작 시 모든 아군이 [Breath] 위력 7 얻고 [Breath] 횟수 7 증가 (턴 당 1회 발동).\n\n스킬을 사용(E.G.O 스킬 제외)하여 [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 인격이 사용하는 스킬 3의 최종 위력 +3, 더하기 코인 위력 +(12/코인 수), 피해량 +(50/코인 수)%.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 최종 위력 +(12/코인수) (최소 1, 소수점 버림)\n\n전투 시작 시, 무작위 아군 하나가 [Breath] 위력 3 얻음 (공격 스킬을 사용하여 [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 인격을 우선으로 지정). 우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [Breath] 위력 3 얻고 [Breath] 횟수 2 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].desc
   limit: do 1180 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply or gain [Breath] Potency or Count. (except E.G.O Skills; except Backup Units)\n\nCombat Start: If a random ally with [Breath] Critical Hits on an enemy with a Skill, all allies gain 7 [Breath] Potency and +7 [Breath] Count at the next Turn Start. (Once per turn)\n\nSkill 3 of Identities with Skills that apply or gain [Breath] Potency or Count(not counting E.G.O Skills): Final Power +3, Plus Coin Power +(12 / # of Coins), damage dealt +(50 / # of Coins)%.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Final Power +(12 / # of Coins) (min 1; rounded down)\n\nCombat Start: a random ally gains 3 [Breath] Potency. (prioritizes Identities that apply or gain [Breath] Potency or Count with their Attack Skills) Prioritizes allies with Gloom Affinity Attack Skills; they gain 3 [Breath] Potency and +2 [Breath] Count.
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające lub dające moc albo licznik efektu [Breath], działa przez całą walkę (bez umiejętności E.G.O i rezerwowych)\n\nW fazie początku walki: gdy losowy sojusznik z efektem [Breath] zada umiejętnością obrażenia krytyczne, na początku następnej tury wszyscy sojusznicy zyskują: [Breath] (moc 7), [Breath] (licznik +7) (1 raz na turę).\n\nUmiejętność 3 Tożsamości, które umiejętnościami (poza E.G.O) nakładają lub zyskują moc albo licznik efektu [Breath]: moc końcowa +3, moc monet dodatnich +(12/liczba monet), obrażenia +(50/liczba monet)%.\n- Dla monet ujemnych zamiast mocy monet dodatnich: moc końcowa +(12/liczba monet) (min. 1, z zaokrągleniem w dół)\n\nNa początku walki 1 losowy sojusznik zyskuje: [Breath] (moc 3) (najpierw Tożsamości nakładające lub zyskujące atakiem moc albo licznik efektu [Breath]). Pierwszeństwo mają sojusznicy z umiejętnością ataku typu Przygnębienie, którzy zyskują: [Breath] (moc 3), [Breath] (licznik +2).
11. [Dar E.G.O [9098] — opis skrócony] [Breath] 위력 7 얻음, [Breath] 횟수 7 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].simpleDesc[abilityID=9098].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Gain 7 [Breath] Potency and +7 [Breath] Count
   PL: Zyskuje: [Breath] (moc 7), [Breath] (licznik +7)
12. [Dar E.G.O [9098] — opis skrócony] 최종 위력 +3, 코인/최종 위력 증가, 피해량 +(50/코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].simpleDesc[abilityID=90981].simpleDesc
   limit: do 120 znaków
   EN: Final Power +3, gain Coin/Final Power, and deal +(50 / # of Coins)% damage
   PL: Moc końcowa +3, większa moc monet/końcowa, obrażenia +(50/liczba monet)%
13. [Dar E.G.O [9098] — opis skrócony] [Breath] 위력 3 얻음. 우울 속성 공격 스킬 보유 시, [Breath] 횟수 2 추가로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].simpleDesc[abilityID=90982].simpleDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Gain 3 [Breath] Potency. Allies with Gloom Affinity Attack Skills gain an additional +2 [Breath] Count
   PL: Zyskuje: [Breath] (moc 3). Przy ataku typu Przygnębienie dodatkowo [Breath] (licznik +2)
14. [Dar E.G.O [9099] — nazwa] 물리 간섭 보호장
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9099].name
   limit: do 50 znaków
   EN: Material Interference Force Field
   PL: Osłona przed Ingerencją Fizyczną
15. [Dar E.G.O [9099] — opis] 웨이브 첫 턴 시작 시, 모든 아군이 [ChargeForceField] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9099].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: First Turn Start of a wave: all allies gain 3 [ChargeForceField].
   PL: Na początku pierwszej tury fali wszyscy sojusznicy zyskują: [ChargeForceField] 3.
16. [Dar E.G.O [9099] — opis skrócony] [ChargeForceField] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9099].simpleDesc[abilityID=9099].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: Gain 3 [ChargeForceField].
   PL: Zyskuje: [ChargeForceField] 3.
17. [Dar E.G.O [19099] — nazwa] 물리 간섭 보호장+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19099].name
   limit: do 50 znaków
   EN: Material Interference Force Field+
   PL: Osłona przed Ingerencją Fizyczną+
18. [Dar E.G.O [19099] — opis] 웨이브 첫 턴 시작 시, 모든 아군이 <style="upgradeHighlight">[ChargeForceField] 5 얻음.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19099].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: First Turn Start of a wave: all allies gain <style="upgradeHighlight">5 [ChargeForceField].</style>
   PL: Na początku pierwszej tury fali wszyscy sojusznicy zyskują: <style="upgradeHighlight">[ChargeForceField] 5</style>.
19. [Dar E.G.O [19099] — opis skrócony] [ChargeForceField] 5 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19099].simpleDesc[abilityID=19099].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: Gain 5 [ChargeForceField].
   PL: Zyskuje: [ChargeForceField] 5.
20. [Dar E.G.O [29099] — nazwa] 물리 간섭 보호장++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29099].name
   limit: do 50 znaków
   EN: Material Interference Force Field++
   PL: Osłona przed Ingerencją Fizyczną++
21. [Dar E.G.O [29099] — opis] 웨이브 첫 턴 시작 시, 모든 아군이 <style="upgradeHighlight">[ChargeForceField] 7 얻음.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29099].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: First Turn Start of a wave: all allies gain <style="upgradeHighlight">7 [ChargeForceField].</style>
   PL: Na początku pierwszej tury fali wszyscy sojusznicy zyskują: <style="upgradeHighlight">[ChargeForceField] 7</style>.
22. [Dar E.G.O [29099] — opis skrócony] [ChargeForceField] 7 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29099].simpleDesc[abilityID=29099].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: Gain 7 [ChargeForceField].
   PL: Zyskuje: [ChargeForceField] 7.
23. [Dar E.G.O [9100] — nazwa] 제 1종 영구기관
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].name
   limit: do 40 znaków
   EN: T-1 Perpetual Motion Machine
   PL: Perpetuum mobile pierwszego rodzaju
24. [Dar E.G.O [9100] — opis] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, 모든 아군이 [ChargeForceField] 7 얻음. (웨이브 당 최대 1회)\n\n턴 시작 시, 아군이 ([Charge] 횟수/5+1)만큼 [AttackDmgUp]를 얻음. (최대 9. 올림하여 처리. 특수 충전을 포함)\n\n각 인격마다 (이번 전투 동안 공격 스킬을 사용하여 누적 소모한 [Charge] 횟수/4)만큼 턴 시작 시, 공격 레벨 증가 얻음. ([Charge] 횟수 40 소모 시, 효과 최대)\n\n각 인격마다 [Charge] 횟수를 10 소모할 때마다 [Charge] 1 얻음. (전투당 인격별로 5회, 위력 고정인 특수 충전 제외)\n\n턴 시작시, 모든 아군이 자신의 [Charge] 위력 2 당 [Enhancement] 1 얻음 (최대 3)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].desc
   limit: do 1050 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [ChargeForceField], [AttackDmgUp], [Enhancement]
   znaczenie tagów: [Charge] = 충전 / Charge; [ChargeForceField] = 충전 역장 / Charge Barrier; [AttackDmgUp] = 피해량 증가 / Damage Up; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: all allies gain 7 [ChargeForceField]. (once per wave)\n\nTurn Start: all allies gain (([Charge] Count)/5 +1) [AttackDmgUp]. (max 9, rounded up; including 'Unique Charge')\n\nEach Identity gains (total [Charge] Count consumed by using Attack Skills during this Encounter / 4) Offense Level Up at Turn Start. (maxes out after consuming 40 [Charge] Count)\n\nEach Identity gains 1 [Charge] every time they consume 10 [Charge] Count. (5 times per Identity per Encounter; does not interact with 'Unique Charge' with fixed Potency)\n\nTurn Start: all allies gain 1 [Enhancement] for every 2 [Charge] Potency on their respective selves (max 3)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku dające licznik efektu [Charge] lub specjalny Ładunek, działa przez całą walkę (bez umiejętności E.G.O i rezerwowych)\n\nNa początku tury wszyscy sojusznicy zyskują: [ChargeForceField] 7. (maks. 1 raz na falę)\n\nNa początku tury sojusznicy zyskują: [AttackDmgUp] w liczbie (licznik efektu [Charge]/5 + 1). (maks. 9. Z zaokrągleniem w górę. Wliczając specjalny Ładunek)\n\nKażda Tożsamość na początku tury zyskuje Wzrost Poziomu Ataku o wartości (licznik efektu [Charge] zużyty atakami w tej walce/4). (maks. przy 40 zużytego licznika)\n\nKażda Tożsamość zyskuje: [Charge] 1 za każde 10 zużytego licznika efektu [Charge]. (5 razy na walkę na Tożsamość, bez specjalnego Ładunku o stałej mocy)\n\nNa początku tury sojusznicy zyskują: [Enhancement] 1 za każde 2 pkt mocy efektu [Charge] na sobie (maks. 3)
25. [Dar E.G.O [9100] — opis skrócony] [ChargeForceField] 7 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].simpleDesc[abilityID=9100].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: Gain 7 [ChargeForceField]
   PL: Zyskuje: [ChargeForceField] 7
26. [Dar E.G.O [9100] — opis skrócony] [ChargeForceField] 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].simpleDesc[abilityID=91001].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: Gain 3 [ChargeForceField]
   PL: Zyskuje: [ChargeForceField] 3
27. [Dar E.G.O [9100] — opis skrócony] [AttackDmgUp] 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].simpleDesc[abilityID=91002].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Gain [AttackDmgUp]
   PL: Zyskuje: [AttackDmgUp]
28. [Dar E.G.O [9100] — opis skrócony] [Charge] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].simpleDesc[abilityID=91003].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Gain 1 [Charge]
   PL: Zyskuje: [Charge] 1
29. [Dar E.G.O [9100] — opis skrócony] ([Charge]-1)만큼 [DefenseDown] 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].simpleDesc[abilityID=91004].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge], [DefenseDown]
   znaczenie tagów: [Charge] = 충전 / Charge; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Inflict ([Charge] - 1) [DefenseDown]
   PL: Nakłada: [DefenseDown] o wartości ([Charge] - 1)
30. [Dar E.G.O [9101] — nazwa] 융해된 파라핀
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9101].name
   limit: do 40 znaków
   EN: Melted Paraffin
   PL: Stopiona Parafina
31. [Dar E.G.O [9101] — opis] [Combustion] 위력, [Combustion] 횟수, 특수 화상을 부여하는 스킬을 사용하여 합 승리 시, (남은 코인 수/2)만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9101].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: When winning a Clash with a Skill that inflicts [Combustion] Potency, Count, or 'Unique Burn', inflict (# of remaining Coins/2) [Combustion] Potency on the target.
   PL: Po wygraniu starcia umiejętnością nakładającą moc efektu [Combustion], licznik efektu [Combustion] lub specjalne Oparzenie nakłada na cel moc efektu [Combustion] równą (pozostałe monety/2).
32. [Dar E.G.O [9101] — opis skrócony] 합 승리 시, (남은 코인 수/2)만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9101].simpleDesc[abilityID=9101].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Clash Win: Inflict (# of remaining Coins/2) [Combustion] Potency on the target
   PL: Po wygranym starciu nakłada moc efektu [Combustion] (pozostałe monety/2)
33. [Dar E.G.O [19101] — nazwa] 융해된 파라핀+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19101].name
   limit: do 40 znaków
   EN: Melted Paraffin+
   PL: Stopiona Parafina+
34. [Dar E.G.O [19101] — opis] [Combustion] 위력, [Combustion] 횟수, 특수 화상을 부여하는 스킬을 사용하여 합 승리 시, <style="upgradeHighlight">(남은 코인 수/2+1)</style>만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19101].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: When winning a Clash with a Skill that inflicts [Combustion] Potency, Count, or 'Unique Burn', inflict <style="upgradeHighlight">(# of remaining Coins/2 + 1)</style> [Combustion] Potency on the target.
   PL: Po wygraniu starcia umiejętnością dającą moc efektu [Combustion], licznik efektu [Combustion] lub specjalne Oparzenie nakłada na cel moc efektu [Combustion] równą <style="upgradeHighlight">(pozostałe monety/2 + 1)</style>.
35. [Dar E.G.O [19101] — opis skrócony] 합 승리 시, (남은 코인 수/2+1)만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19101].simpleDesc[abilityID=19101].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Clash Win: Inflict (# of remaining Coins/2 + 1) [Combustion] Potency on the target
   PL: Po wygranym starciu nakłada moc efektu [Combustion] (pozostałe monety/2 + 1)
36. [Dar E.G.O [29101] — nazwa] 융해된 파라핀++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29101].name
   limit: do 40 znaków
   EN: Melted Paraffin++
   PL: Stopiona Parafina++
37. [Dar E.G.O [29101] — opis] [Combustion] 위력, [Combustion] 횟수, 특수 화상을 부여하는 스킬을 사용하여 합 승리 시, <style="upgradeHighlight">(남은 코인 수+1)</style>만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29101].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: When winning a Clash with a Skill that inflicts [Combustion] Potency, Count, or 'Unique Burn', inflict <style="upgradeHighlight">(# of remaining Coins + 1)</style> [Combustion] Potency on the target.
   PL: Po wygraniu starcia umiejętnością dającą moc efektu [Combustion], licznik efektu [Combustion] lub specjalne Oparzenie nakłada na cel moc efektu [Combustion] równą <style="upgradeHighlight">(pozostałe monety + 1)</style>.
38. [Dar E.G.O [29101] — opis skrócony] 합 승리 시, (남은 코인 수+1)만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29101].simpleDesc[abilityID=29101].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Clash Win: Inflict (# of remaining Coins + 1) [Combustion] Potency on the target
   PL: Po wygranym starciu nakłada moc efektu [Combustion] (pozostałe monety + 1)
39. [Dar E.G.O [9102] — nazwa] 편광
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9102].name
   limit: do 40 znaków
   EN: Polarization
   PL: Polaryzacja
40. [Dar E.G.O [9102] — opis] 아군이 대상보다 정신력이 30 이상 높을 경우, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬로 입히는 피해량 +7.5% (정신력이 없는 적의 경우에는 0으로 계산)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9102].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: If the ally has 30 or more SP than the target, deal +7.5% damage with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'. (for enemies that are Non-SP Units, their 'SP' counts as 0)
   PL: Gdy Poczytalność sojusznika jest o co najmniej 30 wyższa niż celu, obrażenia umiejętności nakładających moc lub licznik efektu [Combustion] albo specjalne Oparzenie +7,5% (u wroga bez Poczytalności liczy się ona jako 0)
41. [Dar E.G.O [9102] — opis skrócony] [Combustion] 부여하는 스킬로 입히는 피해량 +7.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9102].simpleDesc[abilityID=9102].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Deal +7.5% damage with Skills that inflict [Combustion]
   PL: Obrażenia umiejętności nakładających [Combustion] +7,5%
42. [Dar E.G.O [19102] — nazwa] 편광+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19102].name
   limit: do 40 znaków
   EN: Polarization+
   PL: Polaryzacja+
43. [Dar E.G.O [19102] — opis] 아군이 대상보다 정신력이 <style="upgradeHighlight">25</style> 이상 높을 경우, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬로 입히는 피해량 <style="upgradeHighlight">+12.5%</style> (정신력이 없는 적의 경우에는 0으로 계산)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19102].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: If the ally has <style="upgradeHighlight">25</style> or more SP than the target, deal <style="upgradeHighlight">+12.5%</style> damage with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'. (for enemies that are Non-SP Units, their 'SP' counts as 0)
   PL: Przy Poczytalności wyższej od celu o min. <style="upgradeHighlight">25</style> obrażenia umiejętności nakładających [Combustion] (moc/licznik) lub spec. Oparzenie <style="upgradeHighlight">+12,5%</style> (wróg bez Poczytalności: 0)
44. [Dar E.G.O [19102] — opis skrócony] [Combustion] 부여하는 스킬로 입히는 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19102].simpleDesc[abilityID=19102].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Deal +12.5% damage with Skills that inflict [Combustion]
   PL: Obrażenia umiejętności nakładających [Combustion] +12,5%
45. [Dar E.G.O [29102] — nazwa] 편광++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29102].name
   limit: do 40 znaków
   EN: Polarization++
   PL: Polaryzacja++
46. [Dar E.G.O [29102] — opis] 아군이 대상보다 정신력이 <style="upgradeHighlight">15</style> 이상 높을 경우, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬로 입히는 피해량 <style="upgradeHighlight">+20%</style> (정신력이 없는 적의 경우에는 0으로 계산)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29102].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: If the ally has <style="upgradeHighlight">15</style> or more SP than the target, deal <style="upgradeHighlight">+20%</style> damage with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'. (for enemies that are Non-SP Units, their 'SP' counts as 0)
   PL: Przy Poczytalności wyższej od celu o min. <style="upgradeHighlight">15</style> obrażenia umiejętności nakładających [Combustion] (moc/licznik) lub spec. Oparzenie <style="upgradeHighlight">+20%</style> (wróg bez Poczytalności: 0)
47. [Dar E.G.O [29102] — opis skrócony] [Combustion] 부여하는 스킬로 입히는 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29102].simpleDesc[abilityID=29102].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Deal +20% damage with Skills that inflict [Combustion]
   PL: Obrażenia umiejętności nakładających [Combustion] +20%
48. [Dar E.G.O [9103] — nazwa] 울화통
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9103].name
   limit: do 40 znaków
   EN: Pain of Stifled Rage
   PL: Zduszona Złość
49. [Dar E.G.O [9103] — opis] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음. (스킬 당 1회, 턴 당 최대 2회)\n\n[Agility]을 이미 보유한 경우, 효과가 강화되어 [Agility] 1, [AttackUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9103].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Agility], [AttackUp]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Agility] = 신속 / Haste; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn. (once per Skill, 2 times per turn)\n\nIf the affected unit already has [Agility], gain 1 [Agility] and 2 [AttackUp] instead.
   PL: Gdy efekt umiejętności nakłada wrogowi z efektem [Combustion] lub specjalnym Oparzeniem moc lub licznik efektu [Combustion] albo specjalne Oparzenie, zyskuje na następną turę: [Agility] 1. (1 raz na umiejętność, maks. 2 razy na turę)\n\nJeśli ma już efekt [Agility], efekt jest wzmocniony: zyskuje: [Agility] 1, [AttackUp] 2.
50. [Dar E.G.O [9103] — opis skrócony] 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9103].simpleDesc[abilityID=9103].simpleDesc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Combustion], [Agility]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Agility] = 신속 / Haste
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect, gain 1 [Agility] next turn.
   PL: Gdy efekt umiejętności nakłada moc lub licznik efektu [Combustion] albo specjalne Oparzenie, zyskuje na następną turę: [Agility] 1.
51. [Dar E.G.O [19103] — nazwa] 울화통+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19103].name
   limit: do 40 znaków
   EN: Pain of Stifled Rage+
   PL: Zduszona Złość+
52. [Dar E.G.O [19103] — opis] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음. (스킬 당 1회, 턴 당 최대 3회)\n\n[Agility]을 이미 보유한 경우, 효과가 강화되어 <style="upgradeHighlight">[Agility] 2</style>, [AttackUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19103].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Combustion], [Agility], [AttackUp]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Agility] = 신속 / Haste; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn. (once per Skill, <style="upgradeHighlight">3 times per turn</style>)\n\nIf the affected unit already has [Agility], gain <style="upgradeHighlight">2 [Agility]</style> and 2 [AttackUp] instead.
   PL: Gdy efekt umiejętności nakłada wrogowi z efektem [Combustion] lub specjalnym Oparzeniem moc lub licznik efektu [Combustion] albo specjalne Oparzenie, zyskuje na następną turę: [Agility] 1. (1 raz na umiejętność, maks. 3 razy na turę)\n\nJeśli ma już efekt [Agility], efekt jest wzmocniony: zyskuje: <style="upgradeHighlight">[Agility] 2</style>, [AttackUp] 2.
53. [Dar E.G.O [19103] — opis skrócony] 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19103].simpleDesc[abilityID=19103].simpleDesc
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Dar E.G.O [29103] — nazwa] 울화통++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29103].name
   limit: do 40 znaków
   EN: Pain of Stifled Rage++
   PL: Zduszona Złość++
55. [Dar E.G.O [29103] — opis] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음. (스킬 당 1회, 턴 당 최대 3회)\n\n[Agility]을 이미 보유한 경우, 효과가 강화되어 [Agility] 2, [AttackUp] 2, <style="upgradeHighlight">[AttackDmgUp] 2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29103].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Combustion], [Agility], [AttackUp], [AttackDmgUp]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Agility] = 신속 / Haste; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn. (once per Skill, 3 times per turn)\n\nIf the affected unit already has [Agility], gain 2 [Agility], 2 [AttackUp], and <style="upgradeHighlight">2 [AttackDmgUp]</style> instead.
   PL: Gdy efekt umiejętności nakłada wrogowi z efektem [Combustion] lub specjalnym Oparzeniem moc lub licznik efektu [Combustion] albo specjalne Oparzenie, zyskuje na następną turę: [Agility] 1. (1 raz na umiejętność, maks. 3 razy na turę)\n\nJeśli ma już efekt [Agility], efekt jest wzmocniony: zyskuje: [Agility] 2, [AttackUp] 2, <style="upgradeHighlight">[AttackDmgUp] 2</style>.
56. [Dar E.G.O [29103] — opis skrócony] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29103].simpleDesc[abilityID=29103].simpleDesc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [Combustion], [Agility]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Agility] = 신속 / Haste
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn.
   PL: Gdy efekt umiejętności nakłada wrogowi z efektem [Combustion] lub spec. Oparzeniem moc lub licznik efektu [Combustion] albo spec. Oparzenie, zyskuje na następną turę: [Agility] 1.
57. [Dar E.G.O [9104] — nazwa] 불빛꽃
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9104].name
   limit: do 40 znaków
   EN: Ardent Flower
   PL: Kwiat blasku
58. [Dar E.G.O [9104] — opis] 분노 공명이 3 이상이면 [Combustion] 위력, 횟수 또는 특수 화상을 부여하는 스킬의 합 위력 +1\n- 분노 완전 공명 3 이상이거나 분노 공명이 6 이상이면, 대신 합 위력 +2\n\n[편성 1번, 2번 인격 전용 효과]\n\n아군이 적을 공격할 때 대상의 남은 체력이 최대 체력의 (보유한 [Combustion] 위력)% 이하일 경우 (환상체일 경우, 본체 체력으로 계산), [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬로 입히는 피해량 +50%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9104].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: At 3+ Wrath Reson., Skills that inflict [Combustion] Potency, Count, or Unique 'Burn' gain Clash Power +1\n- At 3+ Wrath A-Reson., or at 6+ Wrath Reson., gain +2 Clash Power instead\n\n[Effect applies only to #1, #2 Deployed Identities]\n\nWhen an ally attacks an enemy, if the target has ([Combustion] Potency on self)% or less HP(for Abnormalities, Core HP), deal +50% damage with Attack Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'.
   PL: Przy rezonansie Gniewu 3 lub wyższym siła starcia umiejętności nakładających moc lub licznik efektu [Combustion] albo specjalne Oparzenie +1\n- Przy pełnym rezonansie Gniewu 3 lub wyższym albo rezonansie Gniewu co najmniej 6 zamiast tego siła starcia +2\n\n[Efekt tylko dla Tożsamości z 1. i 2. miejsca składu]\n\nPrzy ataku na wroga, którego pozostałe HP to najwyżej (posiadana moc efektu [Combustion])% maks. HP (u Anomalii liczy się HP Korpusu), obrażenia umiejętności ataku nakładających moc lub licznik efektu [Combustion] albo specjalne Oparzenie +50%
59. [Dar E.G.O [9104] — opis skrócony] 조건 만족시, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬로 입히는 피해량 +50%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9104].simpleDesc[abilityID=9104].simpleDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: If conditions are met: deal +50% damage with Attack Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'
   PL: Gdy warunek spełniony: obrażenia ataków nakładających moc lub licznik efektu [Combustion] albo specjalne Oparzenie +50%
60. [Dar E.G.O [9105] — nazwa] 업화 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9105].name
   limit: do 40 znaków
   EN: Fragment of Hellfire
   PL: Odłamek ognia piekielnego
61. [Dar E.G.O [9105] — opis] [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (분노 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n분노 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Combustion] 횟수를 추가로 부여(E.G.O 등급에 비례하며 ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(공격 가중치/공격 대상 수x20)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9105].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Activates when using E.G.O Skills that apply [Combustion] Potency, Count, or 'Unique Burn'.\n\nGain Final Power equal to (Wrath E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nWrath E.G.O Skills: Inflict additional [Combustion] Count based on E.G.O grades Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on) and deal +(Atk Weight/# of attack targets x 20)% damage.
   PL: Aktywuje się przy użyciu umiejętności E.G.O nakładającej moc efektu [Combustion], licznik efektu [Combustion] lub specjalne Oparzenie\n\nMoc końcowa rośnie o (zużywane zasoby E.G.O typu Gniew + suma pozostałych zasobów E.G.O/3), obrażenia +50%\n\nDla umiejętności E.G.O typu Gniew efekt jest wzmocniony: przed atakiem nakłada dodatkowo licznik efektu [Combustion] (zależnie od rangi E.G.O: dla ZAYIN 2, +1 za każdą wyższą rangę), a obrażenia +(waga ataku/liczba celów x 20)%
62. [Dar E.G.O [9105] — opis skrócony] 소모하는 (분노 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9105].simpleDesc[abilityID=9105].simpleDesc
   limit: do 150 znaków
   EN: Gain Final Power equal to (Wrath E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Moc końcowa rośnie o (zasoby E.G.O Gniewu + pozostałe/3), większe obrażenia
63. [Dar E.G.O [9105] — opis skrócony] 공격 시작 전에 [Combustion] 횟수를 추가로 부여 및 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9105].simpleDesc[abilityID=91051].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Before Attack, inflict additional [Combustion] Count and deal more damage
   PL: Przed atakiem nakłada dodatkowy licznik efektu [Combustion]; większe obrażenia
64. [Dar E.G.O [9106] — nazwa] 억류된 찬송
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9106].name
   limit: do 40 znaków
   EN: Arrested Hymn
   PL: Uwięziony hymn
65. [Dar E.G.O [9106] — opis] 전투 시작 시 모든 적(환상체일 경우, 모든 부위)이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9106].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Laceration], [Agility]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Agility] = 신속 / Haste
   EN: Combat Start: if all enemies (or all Abnormality parts) have [Laceration], all allies gain 1 [Agility] next turn.
   PL: Na początku walki, jeśli wszyscy wrogowie (u Anomalii: wszystkie części) mają efekt [Laceration], wszyscy sojusznicy zyskują na następną turę: [Agility] 1.
66. [Dar E.G.O [9106] — opis skrócony] 모든 적이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9106].simpleDesc[abilityID=9106].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration], [Agility]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Agility] = 신속 / Haste
   EN: If all enemies have [Laceration], all allies gain 1 [Agility] next turn.
   PL: Jeśli wszyscy wrogowie mają efekt [Laceration], wszyscy sojusznicy zyskują na następną turę: [Agility] 1.
67. [Dar E.G.O [19106] — nazwa] 억류된 찬송+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19106].name
   limit: do 40 znaków
   EN: Arrested Hymn+
   PL: Uwięziony hymn+
68. [Dar E.G.O [19106] — opis] 전투 시작 시 모든 적(환상체일 경우, 모든 부위)이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] 1, <style="upgradeHighlight">[AttackDmgUp] 1</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19106].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Laceration], [Agility], [AttackDmgUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Agility] = 신속 / Haste; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Combat Start: if all enemies (or all Abnormality parts) have [Laceration], all allies gain 1 [Agility] and <style="upgradeHighlight">1 [AttackDmgUp]</style> next turn.
   PL: Początek walki: jeśli wszyscy wrogowie (Anomalie: części) mają efekt [Laceration], sojusznicy zyskują na następną turę [Agility] 1, <style="upgradeHighlight">[AttackDmgUp] 1</style>.
69. [Dar E.G.O [19106] — opis skrócony] 모든 적이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] 1, [AttackDmgUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19106].simpleDesc[abilityID=19106].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration], [Agility], [AttackDmgUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Agility] = 신속 / Haste; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: If all enemies have [Laceration], all allies gain 1 [Agility] and 1 [AttackDmgUp] next turn.
   PL: Jeśli wszyscy wrogowie mają efekt [Laceration], wszyscy sojusznicy zyskują na następną turę: [Agility] 1, [AttackDmgUp] 1.
70. [Dar E.G.O [29106] — nazwa] 억류된 찬송++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29106].name
   limit: do 40 znaków
   EN: Arrested Hymn++
   PL: Uwięziony hymn++
71. [Dar E.G.O [29106] — opis] 전투 시작 시 모든 적(환상체일 경우, 모든 부위)이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] <style="upgradeHighlight">2</style>, [AttackDmgUp] 1, <style="upgradeHighlight">[AttackUp] 2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29106].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Laceration], [Agility], [AttackDmgUp], [AttackUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Agility] = 신속 / Haste; [AttackDmgUp] = 피해량 증가 / Damage Up; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Combat Start: if all enemies (or all Abnormality parts) have [Laceration], all allies gain <style="upgradeHighlight">2 [Agility]</style>, 1 [AttackDmgUp], and <style="upgradeHighlight">2 [AttackUp]</style> next turn.
   PL: Początek walki: jeśli wszyscy wrogowie (Anomalie: części) mają efekt [Laceration], sojusznicy zyskują na następną turę [Agility] <style="upgradeHighlight">2</style>, [AttackDmgUp] 1, <style="upgradeHighlight">[AttackUp] 2</style>.
72. [Dar E.G.O [29106] — opis skrócony] 모든 적이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] 2, [AttackDmgUp] 1, [AttackUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29106].simpleDesc[abilityID=29106].simpleDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Laceration], [Agility], [AttackDmgUp], [AttackUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Agility] = 신속 / Haste; [AttackDmgUp] = 피해량 증가 / Damage Up; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: If all enemies have [Laceration], all allies gain 2 [Agility], 1 [AttackDmgUp], and 2 [AttackUp] next turn.
   PL: Jeśli wszyscy wrogowie mają efekt [Laceration], wszyscy sojusznicy zyskują na następną turę: [Agility] 2, [AttackDmgUp] 1, [AttackUp] 2.
73. [Dar E.G.O [9107] — nazwa] 옭아맨 타래
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9107].name
   limit: do 40 znaków
   EN: Tangled Bundle
   PL: Splątany Motek
74. [Dar E.G.O [9107] — opis] 속도가 제일 빠른 아군이 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +12.5%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9107].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: When the ally with the fastest Speed deals damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal +12.5% damage.
   PL: Gdy najszybszy sojusznik, trafiając umiejętnością nakładającą moc lub licznik efektu [Laceration] albo specjalne Krwawienie, zada wrogowi obrażenia, obrażenia +12,5%.
75. [Dar E.G.O [9107] — opis skrócony] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9107].simpleDesc[abilityID=9107].simpleDesc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: When dealing damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal +12.5% damage
   PL: Obrażenia zadawane umiejętnością nakładającą moc lub licznik efektu [Laceration] albo specjalne Krwawienie +12,5%
76. [Dar E.G.O [19107] — nazwa] 옭아맨 타래+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19107].name
   limit: do 40 znaków
   EN: Tangled Bundle+
   PL: Splątany Motek+
77. [Dar E.G.O [19107] — opis] 속도가 제일 빠른 아군 <style="upgradeHighlight">둘</style>이 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +<style="upgradeHighlight">15</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19107].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: When <style="upgradeHighlight">2</style> allies with the fastest Speed deals damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal <style="upgradeHighlight">+15%</style> damage.
   PL: <style="upgradeHighlight">2</style> najszybszych sojuszników, raniąc umiejętnością nakładającą moc/licznik efektu [Laceration] lub spec. Krwawienie, mają obrażenia +<style="upgradeHighlight">15</style>%.
78. [Dar E.G.O [19107] — opis skrócony] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19107].simpleDesc[abilityID=19107].simpleDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: When dealing damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal +15% damage
   PL: Obrażenia zadawane umiejętnością nakładającą moc lub licznik efektu [Laceration] albo specjalne Krwawienie +15%
79. [Dar E.G.O [29107] — nazwa] 옭아맨 타래++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29107].name
   limit: do 40 znaków
   EN: Tangled Bundle++
   PL: Splątany Motek++
80. [Dar E.G.O [29107] — opis] 속도가 제일 빠른 아군 <style="upgradeHighlight">셋</style>이 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +<style="upgradeHighlight">20</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29107].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: When <style="upgradeHighlight">3</style> allies with the fastest Speed deals damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal <style="upgradeHighlight">+20%</style> damage.
   PL: <style="upgradeHighlight">3</style> najszybszych sojuszników, raniąc umiejętnością nakładającą moc/licznik efektu [Laceration] lub spec. Krwawienie, mają obrażenia +<style="upgradeHighlight">20</style>%.
81. [Dar E.G.O [29107] — opis skrócony] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29107].simpleDesc[abilityID=29107].simpleDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: When dealing damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal +20% damage
   PL: Obrażenia zadawane umiejętnością nakładającą moc lub licznik efektu [Laceration] albo specjalne Krwawienie +20%
82. [Dar E.G.O [9108] — nazwa] 경외심
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9108].name
   limit: do 40 znaków
   EN: Awe
   PL: Bojaźń
83. [Dar E.G.O [9108] — opis] [편성 1번, 2번 인격 전용 효과]\n\n[Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬 사용 시, 메인 공격 대상의 [Laceration] 횟수가 7 이상이면 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9108].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nWhen using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', and if the main target has 7+ [Laceration] Count, deal +10% damage
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nPrzy użyciu umiejętności nakładającej moc lub licznik efektu [Laceration] albo specjalne Krwawienie, jeśli [Laceration] głównego celu ma licznik co najmniej 7: obrażenia +10%
84. [Dar E.G.O [9108] — opis skrócony] 조건 만족시, 메인 공격 대상의 [Laceration] 횟수가 7 이상이면 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9108].simpleDesc[abilityID=9108].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If conditions are met: deal +10% damage if the main target has 7+ [Laceration] Count
   PL: Gdy warunek spełniony i [Laceration] głównego celu ma licznik co najmniej 7: obrażenia +10%
85. [Dar E.G.O [19108] — nazwa] 경외심+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19108].name
   limit: do 40 znaków
   EN: Awe+
   PL: Bojaźń+
86. [Dar E.G.O [19108] — opis] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n[Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬 사용 시, 메인 공격 대상의 [Laceration] 횟수가 5 이상이면 피해량 <style="upgradeHighlight">+15</style>%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19108].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: [Effects apply only to #1, #2, and <style="upgradeHighlight">#3</style> Deployed Identities]\n\nWhen using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', and if the main target has 5+ [Laceration] Count, deal <style="upgradeHighlight">+15%</style> damage
   PL: [Efekt tylko dla Tożsamości z 1., 2. i <style="upgradeHighlight">3.</style> miejsca]\n\nUmiejętność nakładająca moc/licznik efektu [Laceration] lub spec. Krwawienie: gdy licznik efektu [Laceration] gł. celu to min. 5, obrażenia <style="upgradeHighlight">+15</style>%
87. [Dar E.G.O [19108] — opis skrócony] 조건 만족시, 메인 공격 대상의 [Laceration] 횟수가 5 이상이면 피해량 +15
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19108].simpleDesc[abilityID=19108].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If conditions are met: deal +15% damage if the main target has 5+ [Laceration] Count
   PL: Gdy warunek spełniony i [Laceration] głównego celu ma licznik co najmniej 5: obrażenia +15
88. [Dar E.G.O [29108] — nazwa] 경외심++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29108].name
   limit: do 40 znaków
   EN: Awe++
   PL: Bojaźń++
89. [Dar E.G.O [29108] — opis] [편성 1번, 2번, 3번 인격 전용 효과]\n\n[Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬 사용 시, 메인 공격 대상의 [Laceration] 횟수가 3 이상이면 피해량 <style="upgradeHighlight">+20</style>%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29108].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nWhen using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', and if the main target has 3+ [Laceration] Count, deal <style="upgradeHighlight">+20%</style> damage
   PL: [Efekt tylko dla Tożsamości z 1., 2. i 3. miejsca]\n\nPrzy użyciu umiejętności nakładającej moc lub licznik efektu [Laceration] albo specjalne Krwawienie, jeśli [Laceration] głównego celu ma licznik co najmniej 3: obrażenia <style="upgradeHighlight">+20</style>%
90. [Dar E.G.O [29108] — opis skrócony] 조건 만족시, 메인 공격 대상의 [Laceration] 횟수가 3 이상이면 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29108].simpleDesc[abilityID=29108].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If conditions are met: deal +20% damage if the main target has 3+ [Laceration] Count
   PL: Gdy warunek spełniony i [Laceration] głównego celu ma licznik co najmniej 3: obrażenia +20%
91. [Dar E.G.O [9109] — nazwa] 안식처
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9109].name
   limit: do 40 znaków
   EN: Respite
   PL: Ostoja
92. [Dar E.G.O [9109] — opis] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 합 승리 시 발동\n\n(남은 코인 수/2)만큼 대상에게 [Laceration] 횟수를 부여하고 다음 턴에 그 수치만큼 [AttackUp] 얻음\n\n코인 수가 2 이하인 스킬의 경우, 효과가 강화되어 그 수치가 (남은 코인 수+3)로 적용됨
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9109].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [AttackUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Activates upon Clash Win using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed'\n\nInflict +(# of remaining Coins/2) [Laceration] Count to the target, and gain [AttackUp] equal to that value next turn\n\nFor Skills with 2- Coins, use (# of remaining Coins+3) to calculate instead
   PL: Aktywuje się po wygraniu starcia umiejętnością nakładającą moc lub licznik efektu [Laceration] albo specjalne Krwawienie\n\nNakłada na cel licznik efektu [Laceration] równy (pozostałe monety/2) i na następną turę zyskuje: [AttackUp] o tej wartości\n\nDla umiejętności mających najwyżej 2 monety efekt jest wzmocniony: wartość wynosi (pozostałe monety + 3)
93. [Dar E.G.O [9109] — opis skrócony] (남은 코인 수/2)만큼 대상에게 [Laceration] 횟수를 부여하고 다음 턴에 그 수치만큼 [AttackUp] 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9109].simpleDesc[abilityID=9109].simpleDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [Laceration], [AttackUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Inflict +(# of remaining Coins/2) [Laceration] Count to the target, and gain [AttackUp] equal to that value next turn
   PL: Nakłada licznik efektu [Laceration] (pozostałe monety/2), a potem zyskuje: [AttackUp] o tej wartości
94. [Dar E.G.O [9109] — opis skrócony] 코인 수가 2 이하인 스킬의 경우, 효과가 강화되어 그 수치가 (남은 코인 수+3)로 적용됨.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9109].simpleDesc[abilityID=91091].simpleDesc
   limit: do 120 znaków
   EN: For Skills with 2- Coins, use (# of remaining Coins+3) to calculate instead
   PL: Dla umiejętności z najwyżej 2 monetami wartość wynosi (pozostałe monety + 3).
95. [Dar E.G.O [9110] — nazwa] 매혹 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9110].name
   limit: do 40 znaków
   EN: Fragment of Allurement
   PL: Okruch urzeczenia
96. [Dar E.G.O [9110] — opis] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (색욕 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n색욕 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Laceration] 횟수를 추가로 부여(E.G.O 등급에 비례하며 ZAYIN의 경우 2, 등급이 오를수록 +1)하고 대상이 보유한 [Laceration] 위력만큼 색욕 피해 추가로 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9110].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Activates when using E.G.O Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed'.\n\nGain Final Power equal to (Lust E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nLust E.G.O Skills: Inflict additional [Laceration] Count based on E.G.O grades Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on) and deal additional Lust damage equal to [Laceration] Potency on target
   PL: Aktywuje się przy użyciu umiejętności E.G.O nakładającej moc efektu [Laceration], licznik efektu [Laceration] lub specjalne Krwawienie\n\nMoc końcowa rośnie o (zużywane zasoby E.G.O typu Żądza + suma pozostałych zasobów E.G.O/3), obrażenia +50%\n\nDla umiejętności E.G.O typu Żądza efekt jest wzmocniony: przed atakiem nakłada dodatkowo licznik efektu [Laceration] (zależnie od rangi E.G.O: dla ZAYIN 2, +1 za każdą wyższą rangę) i zadaje dodatkowe obrażenia od Żądzy równe mocy efektu [Laceration] celu
97. [Dar E.G.O [9110] — opis skrócony] 소모하는 (색욕 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9110].simpleDesc[abilityID=9110].simpleDesc
   limit: do 150 znaków
   EN: Gain Final Power equal to (Sloth E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Moc końcowa rośnie o (zasoby E.G.O Żądzy + pozostałe/3), większe obrażenia
98. [Dar E.G.O [9110] — opis skrócony] 조건 만족시, [Laceration] 횟수를 추가로 부여하고 대상이 보유한 [Laceration] 위력만큼 색욕 피해 추가로 입힘.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9110].simpleDesc[abilityID=91101].simpleDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: If conditions are met: inflict additional [Laceration] Count and deal Lust damage equal to [Laceration] Potency on target.
   PL: Dodatkowy licznik efektu [Laceration] i obrażenia od Żądzy równe mocy efektu [Laceration] celu.
99. [Dar E.G.O [9111] — nazwa] 생체 맹독 바이알
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9111].name
   limit: do 40 znaków
   EN: Bio-venom Vial
   PL: Fiolka Biotoksyny
100. [Dar E.G.O [9111] — opis] [Vibration] 위력을 보유한 적이 사망할 경우, 대상이 보유한 ([Vibration] 위력과 [Vibration] 횟수의 합x0.5)만큼 다음 턴에 무작위 적 하나(환상체일 경우, 무작위 부위 하나)에게 나태 피해를 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9111].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If a target with [Vibration] Potency is defeated, inflict 0.5([Vibration] Potency + Count on target) Sloth damage to a random enemy(or a random Abnormality part) next turn
   PL: Gdy zginie wróg z mocą efektu [Vibration], w następnej turze zadaje 1 losowemu wrogowi (u Anomalii: 1 losowej części) obrażenia od Lenistwa równe ((suma mocy i licznika efektu [Vibration] zmarłego) x 0,5).
101. [Dar E.G.O [9111] — opis skrócony] 조건 만족시, 다음 턴에 무작위 적 하나에게 나태 피해를 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9111].simpleDesc[abilityID=9110].simpleDesc
   limit: do 120 znaków
   EN: If conditions are met: inflict Sloth damage to a random enemy next turn
   PL: W następnej turze zadaje losowemu wrogowi obrażenia od Lenistwa
102. [Dar E.G.O [19111] — nazwa] 생체 맹독 바이알+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19111].name
   limit: do 40 znaków
   EN: Bio-venom Vial+
   PL: Fiolka Biotoksyny+
103. [Dar E.G.O [19111] — opis] [Vibration] 위력을 보유한 적이 사망할 경우, 대상이 보유한 ([Vibration] 위력과 [Vibration] 횟수의 합x<style="upgradeHighlight">0.75</style>)만큼 다음 턴에 무작위 적 하나(환상체일 경우, 무작위 부위 하나)에게 나태 피해를 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19111].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If a target with [Vibration] Potency is defeated, inflict <style="upgradeHighlight">0.75</style>([Vibration] Potency + Count on target) Sloth damage to a random enemy(or a random Abnormality part) next turn
   PL: Gdy zginie wróg z mocą efektu [Vibration], w następnej turze losowy wróg (Anomalie: część) otrzymuje obrażenia od Lenistwa: (moc + licznik efektu [Vibration] zmarłego) x <style="upgradeHighlight">0,75</style>.
104. [Dar E.G.O [19111] — opis skrócony] 조건 만족시, 다음 턴에 무작위 적 하나에게 나태 피해를 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19111].simpleDesc[abilityID=19110].simpleDesc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Dar E.G.O [29111] — nazwa] 생체 맹독 바이알++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29111].name
   limit: do 40 znaków
   EN: Bio-venom Vial++
   PL: Fiolka Biotoksyny++
106. [Dar E.G.O [29111] — opis] [Vibration] 위력을 보유한 적이 사망할 경우, 대상이 보유한 ([Vibration] 위력과 [Vibration] 횟수의 합x<style="upgradeHighlight">1.25</style>)만큼 다음 턴에 무작위 적 하나(환상체일 경우, 무작위 부위 하나)에게 나태 피해를 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29111].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If a target with [Vibration] Potency is defeated, inflict <style="upgradeHighlight">1.25</style>([Vibration] Potency + Count on target) Sloth damage to a random enemy(or a random Abnormality part) next turn
   PL: Gdy zginie wróg z mocą efektu [Vibration], w następnej turze losowy wróg (Anomalie: część) otrzymuje obrażenia od Lenistwa: (moc + licznik efektu [Vibration] zmarłego) x <style="upgradeHighlight">1,25</style>.
107. [Dar E.G.O [29111] — opis skrócony] 조건 만족시, 다음 턴에 무작위 적 하나에게 나태 피해를 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29111].simpleDesc[abilityID=29110].simpleDesc
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
108. [Dar E.G.O [9112] — nazwa] 극독성 외피
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9112].name
   limit: do 40 znaków
   EN: Venomous Skin
   PL: Jadowita skóra
109. [Dar E.G.O [9112] — opis] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)을 사용하여 합 승리 시, (남은 코인 수/2)만큼 대상 적에게 [Vibration] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9112].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When winning a Clash with a Skill that applies(including on self) [Vibration] Potency or Count, inflict (# of remaining Coins/2) [Vibration] Potency on the target.
   PL: Po wygraniu starcia umiejętnością nakładającą moc lub licznik efektu [Vibration] (także na siebie lub sojuszników) nakłada na cel moc efektu [Vibration] (pozostałe monety/2)
110. [Dar E.G.O [9112] — opis skrócony] 합 승리 시, (남은 코인 수/2)만큼 [Vibration] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9112].simpleDesc[abilityID=9110].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Clash Win: Inflict (# of remaining Coins/2) [Vibration] Potency on the target
   PL: Po wygranym starciu nakłada moc efektu [Vibration] (pozostałe monety/2)
111. [Dar E.G.O [19112] — nazwa] 극독성 외피+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19112].name
   limit: do 40 znaków
   EN: Venomous Skin+
   PL: Jadowita skóra+
112. [Dar E.G.O [19112] — opis] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)을 사용하여 합 승리 시, <style="upgradeHighlight">남은 코인 수</style>만큼 대상 적에게 [Vibration] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19112].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When winning a Clash with a Skill that applies(including on self) [Vibration] Potency or Count, inflict <style="upgradeHighlight">(# of remaining Coins)</style> [Vibration] Potency on the target.
   PL: Po wygraniu starcia umiejętnością nakładającą moc lub licznik efektu [Vibration] (także na siebie lub sojuszników) nakłada na cel moc efektu [Vibration]: <style="upgradeHighlight">pozostałe monety</style>
113. [Dar E.G.O [19112] — opis skrócony] 합 승리 시, 남은 코인 수만큼 [Vibration] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19112].simpleDesc[abilityID=19110].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Clash Win: Inflict (# of remaining Coins) [Vibration] Potency on the target
   PL: Po wygranym starciu nakłada moc efektu [Vibration]: pozostałe monety
114. [Dar E.G.O [29112] — nazwa] 극독성 외피++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29112].name
   limit: do 40 znaków
   EN: Venomous Skin++
   PL: Jadowita skóra++
115. [Dar E.G.O [29112] — opis] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)을 사용하여 합 승리 시, 남은 코인 수만큼 대상 적에게 [Vibration] 위력과 <style="upgradeHighlight">(남은 코인 수/2)만큼 [Vibration] 횟수</style> 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29112].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When winning a Clash with a Skill that applies(including on self) [Vibration] Potency or Count, inflict (# of remaining Coins) [Vibration] Potency and <style="upgradeHighlight">(# of remaining Coins/2) [Vibration] Count</style> on the target.
   PL: Po wygraniu starcia umiejętnością nakładającą moc/licznik efektu [Vibration] (także na siebie/sojuszników): na cel moc efektu [Vibration] (pozostałe monety) i <style="upgradeHighlight">licznik efektu [Vibration] (pozostałe monety/2)</style>
116. [Dar E.G.O [29112] — opis skrócony] 합 승리 시, 남은 코인 수만큼 [Vibration] 위력과 (남은 코인 수/2)만큼 [Vibration] 횟수 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29112].simpleDesc[abilityID=29110].simpleDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Clash Win: Inflict (# of remaining Coins) [Vibration] Potency and (# of remaining Coins/2) [Vibration] Count on the target.
   PL: Po wygranym starciu nakłada moc efektu [Vibration] (pozostałe monety) i licznik efektu [Vibration] (pozostałe monety/2)
117. [Dar E.G.O [9113] — nazwa] 시큼한 주향
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].name
   limit: do 40 znaków
   EN: Sour Liquor Aroma
   PL: Kwaśna woń trunku
118. [Dar E.G.O [9113] — opis] [편성 1번, 2번 인격 전용 효과]\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)의 공격 레벨 +2\n\n메인 공격 대상이 [Vibration] 상태이고 흐트러진 경우, 스킬로 가하는 피해량 +(흐트러짐 단계x7.5)%\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬로 적을 공격할 경우, 효과가 강화되어 피해량 +(흐트러짐 단계x15)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nSkills that apply(including on self) [Vibration] Potency or Count gain 'Offense Level' +2\n\nIf the main target has [Vibration] and is Staggered, deal +(Stagger Level x 7.5)% damage with the Skill\n\nWhen attacking an enemy with a Skill that applies [Vibration] Potency or Count, deal +(Stagger Level x 15)% damage with the Skill instead
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nUmiejętności nakładające moc lub licznik efektu [Vibration] (także na siebie lub sojuszników): Poziom Ataku +2\n\nJeśli główny cel ma efekt [Vibration] i jest przełamany, obrażenia umiejętności +(stopień przełamania x 7,5)%\n\nPrzy ataku umiejętnością nakładającą moc lub licznik efektu [Vibration] efekt jest wzmocniony: obrażenia +(stopień przełamania x 15)%
119. [Dar E.G.O [9113] — opis skrócony] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬의 공격 레벨 +2.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].simpleDesc[abilityID=9113].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Skills that apply [Vibration] Potency or Count gains Offense Level +2
   PL: Umiejętności nakładające moc lub licznik efektu [Vibration]: Poziom Ataku +2.
120. [Dar E.G.O [9113] — opis skrócony] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x7.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].simpleDesc[abilityID=91131].simpleDesc
   limit: do 120 znaków
   EN: If conditions are met: deal +(Stagger Level x 7.5)% damage with the Skill
   PL: Gdy warunek spełniony: obrażenia umiejętności +(stopień przełamania x 7,5)%
121. [Dar E.G.O [9113] — opis skrócony] 조건 만족시, 효과가 강화되어 피해량 +(흐트러짐 단계x15)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].simpleDesc[abilityID=91132].simpleDesc
   limit: do 120 znaków
   EN: If conditions are met: deal +(Stagger Level x 15)% damage with the Skill instead
   PL: Gdy warunek spełniony: wzmocnienie, obrażenia +(stopień przełamania x 15)%
122. [Dar E.G.O [19113] — nazwa] 시큼한 주향+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].name
   limit: do 40 znaków
   EN: Sour Liquor Aroma+
   PL: Kwaśna woń trunku+
123. [Dar E.G.O [19113] — opis] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)의 공격 레벨 +2\n\n메인 공격 대상이 [Vibration] 상태이고 흐트러진 경우, 스킬로 가하는 피해량 +(흐트러짐 단계x<style="upgradeHighlight">10</style>)%\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬로 적을 공격할 경우, 효과가 강화되어 피해량 +(흐트러짐 단계x<style="upgradeHighlight">20</style>)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: [Effects apply only to #1, #2, <style="upgradeHighlight">and #3</style> Deployed Identities]\n\nSkills that apply(including on self) [Vibration] Potency or Count gain 'Offense Level' +2\n\nIf the main target has [Vibration] and is Staggered, deal +(Stagger Level x <style="upgradeHighlight">10</style>)% damage with the Skill\n\nWhen attacking an enemy with a Skill that applies [Vibration] Potency or Count, deal +(Stagger Level x <style="upgradeHighlight">20</style>)% damage with the Skill instead
   PL: [Efekt tylko dla Tożsamości z 1., 2. i <style="upgradeHighlight">3.</style> miejsca]\n\nUmiejętności nakładające moc/licznik efektu [Vibration] (też na siebie/sojuszników): Poziom Ataku +2\n\nGł. cel z efektem [Vibration] i przełamany: obrażenia +(stopień przełamania x <style="upgradeHighlight">10</style>)%\n\nPrzy ataku taką umiejętnością efekt jest wzmocniony: obrażenia +(stopień przełamania x <style="upgradeHighlight">20</style>)%
124. [Dar E.G.O [19113] — opis skrócony] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬의 공격 레벨 +2.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].simpleDesc[abilityID=19113].simpleDesc
   (powtórzenie elementu 119 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Dar E.G.O [19113] — opis skrócony] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x10)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].simpleDesc[abilityID=191131].simpleDesc
   limit: do 120 znaków
   EN: If conditions are met: deal +(Stagger Level x 10)% damage with the Skill
   PL: Gdy warunek spełniony: obrażenia umiejętności +(stopień przełamania x 10)%
126. [Dar E.G.O [19113] — opis skrócony] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x20)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].simpleDesc[abilityID=191132].simpleDesc
   limit: do 120 znaków
   EN: If conditions are met: deal +(Stagger Level x 20)% damage with the Skill
   PL: Gdy warunek spełniony: obrażenia umiejętności +(stopień przełamania x 20)%
127. [Dar E.G.O [29113] — nazwa] 시큼한 주향++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].name
   limit: do 40 znaków
   EN: Sour Liquor Aroma++
   PL: Kwaśna woń trunku++
128. [Dar E.G.O [29113] — opis] [편성 1번, 2번, 3번 인격 전용 효과]\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)의 공격 레벨 +<style="upgradeHighlight">3</style>\n\n메인 공격 대상이 [Vibration] 상태이고 흐트러진 경우, 스킬로 가하는 피해량 +(흐트러짐 단계x<style="upgradeHighlight">12.5</style>)%\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬로 적을 공격할 경우, 효과가 강화되어 피해량 +(흐트러짐 단계x<style="upgradeHighlight">25</style>)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nSkills that apply(including on self) [Vibration] Potency or Count gain Offense Level <style="upgradeHighlight">+3</style>\n\nIf the main target has [Vibration] and is Staggered, deal +(Stagger Level x <style="upgradeHighlight">12.5</style>)% damage with the Skill\n\nWhen attacking an enemy with a Skill that applies [Vibration] Potency or Count, deal +(Stagger Level x <style="upgradeHighlight">25</style>)% damage with the Skill instead
   PL: [Efekt tylko dla Tożsamości z 1., 2. i 3. miejsca]\n\nUmiejętności nakładające moc/licznik efektu [Vibration] (też na siebie/sojuszników): Poziom Ataku +<style="upgradeHighlight">3</style>\n\nGł. cel z efektem [Vibration] i przełamany: obrażenia +(stopień przełamania x <style="upgradeHighlight">12,5</style>)%\n\nPrzy ataku taką umiejętnością efekt jest wzmocniony: obrażenia +(stopień przełamania x <style="upgradeHighlight">25</style>)%
129. [Dar E.G.O [29113] — opis skrócony] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬의 공격 레벨 +3.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].simpleDesc[abilityID=29113].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Skills that apply [Vibration] Potency or Count gain Offense Level +3
   PL: Umiejętności nakładające moc lub licznik efektu [Vibration]: Poziom Ataku +3.
130. [Dar E.G.O [29113] — opis skrócony] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x12.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].simpleDesc[abilityID=291131].simpleDesc
   limit: do 120 znaków
   EN: If conditions are met: deal +(Stagger Level x 12.5)% damage with the Skill
   PL: Gdy warunek spełniony: obrażenia umiejętności +(stopień przełamania x 12,5)%
131. [Dar E.G.O [29113] — opis skrócony] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x25)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].simpleDesc[abilityID=291132].simpleDesc
   limit: do 120 znaków
   EN: If conditions are met: deal +(Stagger Level x 25)% damage with the Skill
   PL: Gdy warunek spełniony: obrażenia umiejętności +(stopień przełamania x 25)%
132. [Dar E.G.O [9114] — nazwa] 거울 촉각 공감각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9114].name
   limit: do 40 znaków
   EN: Mirror Tactile Synaesthesia
   PL: Lustrzana synestezja dotyku
133. [Dar E.G.O [9114] — opis] 아군이 [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 공격 스킬(본인 또는 아군을 대상으로 하는 경우 포함)로 적을 흐트러뜨릴 경우 (E.G.O 스킬 제외), 다음 턴에 대상이 보유한 [Vibration] 위력의 1/3만큼을 다른 무작위 적들(환상체일 경우, 무작위 부위)에게 [Vibration] 위력을 나누어 부여함\n\n 해당 효과를 부여할 다른 적들이 없는 경우, 효과가 변경되어 다음 턴에 대상이 보유한 [Vibration] 위력이 1.5배로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9114].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When an ally Staggers an enemy with an Attack Skill(except E.G.O Skills) that applies(including on self) [Vibration] Potency or Count, randomly apply 1/3 of the [Vibration] Potency on target between other enemies(or a random Abnormality Part) next turn.\n\nIf there are no other enemies to apply the above effect to, multiply [Vibration] Potency on target by 1.5 next turn.
   PL: Gdy sojusznik przełamie wroga umiejętnością ataku nakładającą moc lub licznik efektu [Vibration] (także na siebie lub sojuszników; bez E.G.O), w następnej turze 1/3 mocy efektu [Vibration] celu zostaje rozdzielona jako moc efektu [Vibration] między innych losowych wrogów (u Anomalii: losowe części)\n\n Jeśli nie ma na kogo jej rozdzielić, zamiast tego w następnej turze moc efektu [Vibration] celu rośnie 1,5 raza
134. [Dar E.G.O [9114] — opis skrócony] 조건 만족시, 다음 턴에 대상이 보유한 [Vibration] 위력의 1/3만큼을 다른 무작위 적들에게 [Vibration] 위력을 나누어 부여함
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9114].simpleDesc[abilityID=9114].simpleDesc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If conditions are met: randomly apply 1/3 of the [Vibration] Potency on target between other enemies next turn.
   PL: Gdy warunek spełniony: w następnej turze 1/3 mocy efektu [Vibration] celu rozdziela między losowych innych wrogów
135. [Dar E.G.O [9114] — opis skrócony] 해당 효과를 부여할 다른 적들이 없는 경우, 효과가 변경되어 다음 턴에 대상이 보유한 [Vibration] 위력이 1.5배로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9114].simpleDesc[abilityID=91141].simpleDesc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If there are no other enemies to apply the above effect to, multiply [Vibration] Potency on target by 1.5 next turn.
   PL: Gdy nie ma innych wrogów: zamiast tego w następnej turze moc efektu [Vibration] celu x1,5
136. [Dar E.G.O [9115] — nazwa] 톱니바퀴 태엽
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9115].name
   limit: do 40 znaków
   EN: Clockwork Spring
   PL: Sprężyna z zębatką
137. [Dar E.G.O [9115] — opis] [편성 1번, 2번 인격 전용 효과]\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)의 합 위력 +1.\n\n[Vibration] 상태인 적에게 [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 공격 스킬로 피해를 입힐 경우, 피해량 +(적이 보유한 [Vibration] 위력+5)% (E.G.O 스킬 제외).\n\n오만 속성 스킬일 경우, 효과가 강화되어 피해량 +(적이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합+5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9115].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nSkills that apply(including on self) [Vibration] Potency or Count gain Clash Power +1\n\nWhen dealing damage to an enemy that has [Vibration] with Attack Skills(except E.G.O Skills) that inflict [Vibration] Potency or Count, deal +([Vibration] Potency on target + 5)% damage.\n\nFor Pride Skills: deal +(sum of [Vibration] Potency and Count on target +5)% damage
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nUmiejętności nakładające moc lub licznik efektu [Vibration] (także na siebie lub sojuszników): siła starcia +1.\n\nPrzy zadawaniu obrażeń wrogowi z efektem [Vibration] umiejętnością ataku nakładającą moc lub licznik efektu [Vibration]: obrażenia +(moc efektu [Vibration] wroga + 5)% (bez E.G.O).\n\nDla umiejętności typu Pycha efekt jest wzmocniony: obrażenia +(suma mocy i licznika efektu [Vibration] wroga + 5)%
138. [Dar E.G.O [9115] — opis skrócony] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬의 합 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9115].simpleDesc[abilityID=9115].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Skills that apply(including on self) [Vibration] Potency or Count gain Clash Power +1
   PL: Umiejętności nakładające moc lub licznik efektu [Vibration]: siła starcia +1
139. [Dar E.G.O [9115] — opis skrócony] 조건 만족시, 피해량 +(적이 보유한 [Vibration] 위력+5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9115].simpleDesc[abilityID=91151].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If conditions are met: deal +([Vibration] Potency on target + 5)% damage
   PL: Gdy warunek spełniony: obrażenia +(moc efektu [Vibration] wroga + 5)%
140. [Dar E.G.O [9115] — opis skrócony] 조건 만족시, 효과가 강화되어 피해량 +(적이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합+5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9115].simpleDesc[abilityID=91152].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If conditions are met: deal +(sum of [Vibration] Potency and Count on target +5)% damage
   PL: Gdy warunek spełniony: obrażenia +(moc i licznik efektu [Vibration] wroga + 5)%
141. [Dar E.G.O [9116] — nazwa] 타성 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9116].name
   limit: do 40 znaków
   EN: Fragment of Inertia
   PL: Okruch inercji
142. [Dar E.G.O [9116] — opis] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (나태 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n나태 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Vibration] 횟수를 추가로 부여(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(대상이 보유한 [Vibration] 위력 x1.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9116].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Activates when using E.G.O Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'.\n\nGain Final Power equal to (Sloth E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nSloth E.G.O Skills: Inflict additional [Vibration] Count Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +([Vibration] Potency on target x 1.5)% damage
   PL: Aktywuje się przy użyciu umiejętności E.G.O nakładającej moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie\n\nMoc końcowa rośnie o (zużywane zasoby E.G.O typu Lenistwo + suma pozostałych zasobów E.G.O/3), obrażenia +50%\n\nDla umiejętności E.G.O typu Lenistwo efekt jest wzmocniony: przed atakiem nakłada dodatkowo licznik efektu [Vibration] (dla ZAYIN 2, +1 za każdą wyższą rangę), a obrażenia +(moc efektu [Vibration] celu x 1,5)%
143. [Dar E.G.O [9116] — opis skrócony] 소모하는 (나태 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9116].simpleDesc[abilityID=9116].simpleDesc
   limit: do 150 znaków
   EN: Gain Final Power equal to (Sloth E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Moc końcowa rośnie o (zasoby E.G.O Lenistwa + pozostałe/3), większe obrażenia
144. [Dar E.G.O [9116] — opis skrócony] 조건 만족시, 효과가 강화되어 공격 시작 전에 [Vibration] 횟수를 추가로 부여(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(대상이 보유한 [Vibration] 위력 x1.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9116].simpleDesc[abilityID=91161].simpleDesc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: If conditions are met: Inflict additional [Vibration] Count Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +([Vibration] Potency on target x 1.5)% damage
   PL: Gdy warunek spełniony: przed atakiem nakłada dodatkowy licznik efektu [Vibration] (ZAYIN 2, +1 za wyższą rangę) i obrażenia +(moc efektu [Vibration] celu x 1,5)%
145. [Dar E.G.O [9117] — nazwa] 유연 화약
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9117].name
   limit: do 40 znaków
   EN: Smoking Gunpowder
   PL: Dymny proch
146. [Dar E.G.O [9117] — opis] [편성 1번, 2번 인격 전용 효과]\n\n턴 종료 시 이번 턴에 [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 한 번이라도 사용하였다면, 다음 턴에 [Agility] 1 얻음.\n\n자신의 속도가 6 이상이면, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬의 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9117].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [Agility]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Agility] = 신속 / Haste
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nTurn End: If an Attack Skill inflicting [Burst] Potency or Count has been used at least once this turn, gain 1 [Agility] next turn.\n\nIf this unit's Speed is at 6+, Attack Skills inflicting [Burst] Potency or Count deal +12.5% damage.
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nNa koniec tury: jeśli w tej turze choć raz użyto umiejętności ataku nakładającej moc lub licznik efektu [Burst], zyskuje na następną turę: [Agility] 1.\n\nPrzy własnej szybkości 6 lub wyższej obrażenia umiejętności ataku nakładających moc lub licznik efektu [Burst] +12,5%
147. [Dar E.G.O [9117] — opis skrócony] 조건 만족시, 다음 턴에 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9117].simpleDesc[abilityID=9117].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: If conditions are met: gain 1 [Agility] next turn.
   PL: Gdy warunek spełniony, zyskuje na następną turę: [Agility] 1.
148. [Dar E.G.O [9117] — opis skrócony] 조건 만족시, 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9117].simpleDesc[abilityID=91171].simpleDesc
   limit: do 120 znaków
   EN: If conditions are met: deal +12.5% damage
   PL: Gdy warunek spełniony: obrażenia +12,5%
149. [Dar E.G.O [9118] — nazwa] 뼈 말뚝
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9118].name
   limit: do 40 znaków
   EN: Bone Stake
   PL: Kościany pal
150. [Dar E.G.O [9118] — opis] [Burst] 효과가 적이 보유한 보호막에 입히는 피해량 +100%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9118].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: [Burst] effects deal +100% damage against enemy Shields
   PL: Obrażenia zadawane Tarczy wroga przez efekt [Burst] +100%
151. [Dar E.G.O [9118] — opis skrócony] [Burst] 효과가 적이 보유한 보호막에 입히는 피해량 +100%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9118].simpleDesc[abilityID=9118].simpleDesc
   (powtórzenie elementu 150 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
152. [Dar E.G.O [9119] — nazwa] 해진 우산
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9119].name
   limit: do 40 znaków
   EN: Ragged Umbrella
   PL: Postrzępiony parasol
153. [Dar E.G.O [9119] — opis] [편성 1번, 2번 인격 전용 효과]\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 사용하여 합 승리 시, 대상 적에게 [Burst] 횟수 2 부여 (인격 별로 턴 당 1회).\n\n대상이 [Burst] 상태가 아닐 경우, 효과가 강화되어 [Burst] 위력 3, [Burst] 횟수 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9119].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nWhen winning a Clash using a Skill that inflicts [Burst] Potency or Count, inflict +2 [Burst] Count against the target (once per turn per Identity)\n\nIf the target doesn't have [Burst], inflict 3 [Burst] Potency and +2 [Burst] Count instead.
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nPo wygranym starciu umiejętnością ataku nakładającą moc/licznik efektu [Burst] nakłada: [Burst] (licznik +2) (1 raz na turę na Tożsamość).\n\nCel bez efektu [Burst]: zamiast tego nakłada: [Burst] (moc 3), [Burst] (licznik +2).
154. [Dar E.G.O [9119] — opis skrócony] 대상 적에게 [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9119].simpleDesc[abilityID=9119].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict 2 [Burst] on the target
   PL: Nakłada na cel: [Burst] (licznik +2)
155. [Dar E.G.O [9119] — opis skrócony] [Burst] 위력 3, [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9119].simpleDesc[abilityID=91191].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict 3 [Burst] Potency and +2 [Burst] Count
   PL: Nakłada: [Burst] (moc 3), [Burst] (licznik +2)
156. [Dar E.G.O [19119] — nazwa] 해진 우산+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19119].name
   limit: do 40 znaków
   EN: Ragged Umbrella+
   PL: Postrzępiony parasol+
157. [Dar E.G.O [19119] — opis] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 사용하여 합 승리 시, 대상 적에게 <style="upgradeHighlight">[Burst] 위력 2</style>, [Burst] 횟수 2 부여 (인격 별로 턴 당 1회).\n\n대상이 [Burst] 상태가 아닐 경우, 효과가 강화되어 [Burst] 위력 <style="upgradeHighlight">4</style>, [Burst] 횟수 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19119].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: [Effects apply only to #1, #2, and <style="upgradeHighlight">#3</style> Deployed Identities]\n\nWhen winning a Clash using a Skill that inflicts [Burst] Potency or Count, inflict <style="upgradeHighlight">2 [Burst] Potency</style> and +2 [Burst] Count against the target (once per turn per Identity)\n\nIf the target doesn't have [Burst], inflict <style="upgradeHighlight">4</style> [Burst] Potency and +2 [Burst] Count instead.
   PL: [Efekt tylko dla Tożsamości z 1., 2. i <style="upgradeHighlight">3.</style> miejsca]\n\nPo wygranym starciu umiejętnością ataku nakładającą moc/licznik efektu [Burst] nakłada: <style="upgradeHighlight">[Burst] (moc 2)</style>, [Burst] (licznik +2) (1 raz na turę na Tożsamość).\n\nCel bez efektu [Burst]: zamiast tego nakłada: [Burst] (moc <style="upgradeHighlight">4</style>), [Burst] (licznik +2).
158. [Dar E.G.O [19119] — opis skrócony] 대상 적에게 [Burst] 위력 2, [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19119].simpleDesc[abilityID=19119].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict 2 [Burst] Potency and +2 [Burst] Count on the target
   PL: Nakłada na cel: [Burst] (moc 2), [Burst] (licznik +2)
159. [Dar E.G.O [19119] — opis skrócony] [Burst] 위력 4, [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19119].simpleDesc[abilityID=191191].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict 4 [Burst] Potency and +2 [Burst] Count
   PL: Nakłada: [Burst] (moc 4), [Burst] (licznik +2)
160. [Dar E.G.O [29119] — nazwa] 해진 우산++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29119].name
   limit: do 40 znaków
   EN: Ragged Umbrella++
   PL: Postrzępiony parasol++
161. [Dar E.G.O [29119] — opis] [편성 1번, 2번, 3번 인격 전용 효과]\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 사용하여 합 승리 시, 대상 적에게 [Burst] 위력 <style="upgradeHighlight">4</style>, [Burst] 횟수 2 부여 (인격 별로 턴 당 1회).\n\n대상이 [Burst] 상태가 아닐 경우, 효과가 강화되어 [Burst] 위력 <style="upgradeHighlight">6</style>, [Burst] 횟수 <style="upgradeHighlight">3</style>부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29119].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nWhen winning a Clash using a Skill that inflicts [Burst] Potency or Count, inflict <style="upgradeHighlight">4</style> [Burst] Potency and +2 [Burst] Count against the target (once per turn per Identity)\n\nIf the target doesn't have [Burst], inflict <style="upgradeHighlight">6</style> [Burst] Potency and +<style="upgradeHighlight">3</style> [Burst] Count instead.
   PL: [Efekt tylko dla Tożsamości z 1., 2. i 3. miejsca]\n\nPo wygranym starciu umiejętnością ataku nakładającą moc/licznik efektu [Burst] nakłada: [Burst] (moc <style="upgradeHighlight">4</style>), [Burst] (licznik +2) (1 raz na turę na Tożsamość).\n\nCel bez efektu [Burst]: zamiast tego nakłada: [Burst] (moc <style="upgradeHighlight">6</style>), [Burst] (licznik +<style="upgradeHighlight">3</style>).
162. [Dar E.G.O [29119] — opis skrócony] 대상 적에게 [Burst] 위력 4, [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29119].simpleDesc[abilityID=29119].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict 4 [Burst] Potency and +2 [Burst] Count on the target
   PL: Nakłada na cel: [Burst] (moc 4), [Burst] (licznik +2)
163. [Dar E.G.O [29119] — opis skrócony] [Burst] 위력 6, [Burst] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29119].simpleDesc[abilityID=291191].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict 6 [Burst] Potency and +3 [Burst] Count
   PL: Nakłada: [Burst] (moc 6), [Burst] (licznik +3)
164. [Dar E.G.O [9120] — nazwa] 죽음바라기
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9120].name
   limit: do 40 znaków
   EN: Deathseeker
   PL: Tęsknota za śmiercią
165. [Dar E.G.O [9120] — opis] [편성 1번, 2번 인격 전용 효과]\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬의 합 위력 +1, 공격 레벨 +2, 피해량 +15% (E.G.O 스킬 제외).\n\n단일 코인 스킬일 경우, 효과가 강화되어 합 위력 +2, 공격 레벨 +2, 피해량 +40%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9120].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nAttack Skills(except E.G.O Skills) that inflict [Burst] Potency or Count gain Clash Power +1, 'Offense Level' +2, and deal +15% damage.\n\n\nSingle-Coin Skills gain Clash Power +2, 'Offense Level' +2, and deal +40% damage instead.
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nUmiejętności ataku nakładające moc lub licznik efektu [Burst]: siła starcia +1, Poziom Ataku +2, obrażenia +15% (bez E.G.O).\n\nDla umiejętności z 1 monetą efekt jest wzmocniony: siła starcia +2, Poziom Ataku +2, obrażenia +40%.
166. [Dar E.G.O [9120] — opis skrócony] 합 위력 +1, 공격 레벨 +2, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9120].simpleDesc[abilityID=9120].simpleDesc
   limit: do 120 znaków
   EN: Clash Power +1, Offense Level +2, and deal +15% damage
   PL: Siła starcia +1, Poziom Ataku +2, obrażenia +15%
167. [Dar E.G.O [9120] — opis skrócony] 합 위력 +2, 공격 레벨 +2, 피해량 +40%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9120].simpleDesc[abilityID=91201].simpleDesc
   limit: do 120 znaków
   EN: Clash Power +2, Offense Level +2, and deal +40% damage
   PL: Siła starcia +2, Poziom Ataku +2, obrażenia +40%
168. [Dar E.G.O [9121] — nazwa] 욕망 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9121].name
   limit: do 40 znaków
   EN: Fragment of Desire
   PL: Okruch pożądania
169. [Dar E.G.O [9121] — opis] [Burst] 위력 또는 [Burst] 횟수를 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (탐식 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n탐식 속성 E.G.O 스킬을 사용할 경우, E.G.O 등급에 비례하여 [Burst] 횟수를 추가로 부여하고 피해량 +(사용한 E.G.O 자원 종류의 수x15)% (ZAYIN의 경우 2, 등급이 오를수록 +1).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9121].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Activates when using E.G.O Skills that inflict [Burst] Potency or Count.\n\nGain Final Power equal to (Gluttony E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nGluttony E.G.O Skills: Inflict additional [Burst] Count based on E.G.O grades (ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +(# of different E.G.O resource used x 15)% damage
   PL: Aktywuje się przy użyciu umiejętności E.G.O nakładającej moc lub licznik efektu [Burst]\n\nMoc końcowa rośnie o (zużywane zasoby E.G.O typu Obżarstwo + suma pozostałych zasobów E.G.O/3), obrażenia +50%\n\nPrzy użyciu umiejętności E.G.O typu Obżarstwo nakłada dodatkowo licznik efektu [Burst] zależnie od rangi E.G.O, a obrażenia +(liczba rodzajów zużytych zasobów E.G.O x 15)% (dla ZAYIN 2, +1 za każdą wyższą rangę).
170. [Dar E.G.O [9121] — opis skrócony] 소모하는 (탐식 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9121].simpleDesc[abilityID=9121].simpleDesc
   limit: do 150 znaków
   EN: Gain Final Power equal to (Gluttony E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Moc końcowa rośnie o (zasoby E.G.O Obżarstwa + pozostałe/3), większe obrażenia
171. [Dar E.G.O [9121] — opis skrócony] E.G.O 등급에 비례하여 [Burst] 횟수를 추가로 부여하고 피해량 +(사용한 E.G.O 자원 종류의 수x15)% (ZAYIN의 경우 2, 등급이 오를수록 +1)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9121].simpleDesc[abilityID=91211].simpleDesc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict additional [Burst] Count based on E.G.O grades (ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +(# of different E.G.O resource used x 15)% damage
   PL: Dodatkowy licznik efektu [Burst] wg rangi E.G.O i obrażenia +(rodzaje zużytych zasobów x 15)% (ZAYIN 2, +1 za wyższą rangę)
172. [Dar E.G.O [9122] — nazwa] 고목 함정
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9122].name
   limit: do 40 znaków
   EN: Eldtree Snare
   PL: Pułapka starego drzewa
173. [Dar E.G.O [9122] — opis] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬의 피해량 +5% (E.G.O 스킬 제외).\n\n코인 수가 2개 이하인 경우, 효과가 강화되어 합 위력 +1, 피해량 +10%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9122].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Attack Skills(except E.G.O Skills) that inflict [Sinking] Potency, Count, or 'Unique Sinking' deal +5% damage.\n\nFor Skills with 2- Coins, gain Clash Power +1 and deal +10% damage instead.
   PL: Obrażenia umiejętności ataku nakładających moc efektu [Sinking], licznik efektu [Sinking] lub specjalne Zatonięcie +5% (bez E.G.O).\n\nPrzy najwyżej 2 monetach efekt jest wzmocniony: siła starcia +1, obrażenia +10%.
174. [Dar E.G.O [9122] — opis skrócony] 공격 스킬의 피해량 +5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9122].simpleDesc[abilityID=9122].simpleDesc
   limit: do 120 znaków
   EN: Attack Skills deal +5% damage
   PL: Obrażenia umiejętności ataku +5%
175. [Dar E.G.O [9122] — opis skrócony] 효과가 강화되어 합 위력 +1, 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9122].simpleDesc[abilityID=91221].simpleDesc
   limit: do 120 znaków
   EN: Gain Clash Power +1 and deal +10% damage instead
   PL: Wzmocniony efekt: siła starcia +1, obrażenia +10%
176. [Dar E.G.O [19122] — nazwa] 고목 함정+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19122].name
   limit: do 40 znaków
   EN: Eldtree Snare+
   PL: Pułapka starego drzewa+
177. [Dar E.G.O [19122] — opis] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬의 피해량 +<style="upgradeHighlight">7.5</style>% (E.G.O 스킬 제외).\n\n코인 수가 2개 이하인 경우, 효과가 강화되어 합 위력 +1, 피해량 +<style="upgradeHighlight">12.5</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19122].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Attack Skills(except E.G.O Skills) that inflict [Sinking] Potency, Count, or 'Unique Sinking' deal +<style="upgradeHighlight">7.5</style>% damage.\n\nFor Skills with 2- Coins, gain Clash Power +1 and deal +<style="upgradeHighlight">12.5</style>% damage instead.
   PL: Obrażenia ataków nakładających moc/licznik efektu [Sinking] lub spec. Zatonięcie +<style="upgradeHighlight">7,5</style>% (bez E.G.O).\n\nPrzy maks. 2 monetach: siła starcia +1, obrażenia +<style="upgradeHighlight">12,5</style>%.
178. [Dar E.G.O [19122] — opis skrócony] 공격 스킬의 피해량 +7.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19122].simpleDesc[abilityID=19122].simpleDesc
   limit: do 120 znaków
   EN: Attack Skills deal +7.5% damage
   PL: Obrażenia umiejętności ataku +7,5%
179. [Dar E.G.O [19122] — opis skrócony] 효과가 강화되어 합 위력 +1, 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19122].simpleDesc[abilityID=191221].simpleDesc
   limit: do 120 znaków
   EN: Gain Clash Power +1 and deal +12.5% damage instead
   PL: Wzmocniony efekt: siła starcia +1, obrażenia +12,5%
180. [Dar E.G.O [29122] — nazwa] 고목 함정++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29122].name
   limit: do 40 znaków
   EN: Eldtree Snare++
   PL: Pułapka starego drzewa++
181. [Dar E.G.O [29122] — opis] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬의 피해량 +<style="upgradeHighlight">10</style>% (E.G.O 스킬 제외).\n\n코인 수가 2개 이하인 경우, 효과가 강화되어 합 위력 +1, 피해량 +<style="upgradeHighlight">15</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29122].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Attack Skills(except E.G.O Skills) that inflict [Sinking] Potency, Count, or 'Unique Sinking' deal +<style="upgradeHighlight">10</style>% damage.\n\nFor Skills with 2- Coins, gain Clash Power +1 and deal +<style="upgradeHighlight">15</style>% damage instead.
   PL: Obrażenia ataków nakładających moc/licznik efektu [Sinking] lub spec. Zatonięcie +<style="upgradeHighlight">10</style>% (bez E.G.O).\n\nPrzy maks. 2 monetach: siła starcia +1, obrażenia +<style="upgradeHighlight">15</style>%.
182. [Dar E.G.O [29122] — opis skrócony] 공격 스킬의 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29122].simpleDesc[abilityID=29122].simpleDesc
   limit: do 120 znaków
   EN: Attack Skills deal +10% damage
   PL: Obrażenia umiejętności ataku +10%
183. [Dar E.G.O [29122] — opis skrócony] 효과가 강화되어 합 위력 +1, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29122].simpleDesc[abilityID=291221].simpleDesc
   limit: do 120 znaków
   EN: Gain Clash Power +1 and deal +15% damage instead
   PL: Wzmocniony efekt: siła starcia +1, obrażenia +15%
184. [Dar E.G.O [9123] — nazwa] 넝마
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9123].name
   limit: do 40 znaków
   EN: Rags
   PL: Łachmany
185. [Dar E.G.O [9123] — opis] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 합 승리 시 정신력 5를 추가로 회복(턴 당 1회)하고, 정신력이 최대일 경우에는 피해량 +7.5%.\n\n해당 인격이 빼기 코인 스킬(E.G.O 스킬 제외)을 사용할 경우, 효과가 변경되어 스킬 사용 시 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치)%, 정신력이 -15 미만일 경우에는 피해량 +15%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9123].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Allies with Attack Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking' heal 5 additional SP(once per turn) upon Clash Win; if at max SP, deal +7.5% damage.\n\nWhen the said allies use a minus Coin Skill(except E.G.O Skills): at -15 or higher SP, reduce SP to -15 and deal +(amount of lost SP)% damage; if already at less than -15 SP, deal +15% damage.
   PL: Tożsamość z umiejętnością ataku nakładającą moc efektu [Sinking], licznik efektu [Sinking] lub specjalne Zatonięcie po wygranym starciu odzyskuje dodatkowo 5 pkt Poczytalności (1 raz na turę); przy maks. Poczytalności obrażenia +7,5%.\n\nPrzy użyciu umiejętności z monetami ujemnymi (bez E.G.O) efekt się zmienia: jeśli przy użyciu Poczytalność wynosi co najmniej -15, spada do -15, a obrażenia +(utracona Poczytalność)%; poniżej -15 obrażenia +15%.
186. [Dar E.G.O [9123] — opis skrócony] 정신력이 최대일 경우에는 피해량 +7.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9123].simpleDesc[abilityID=9123].simpleDesc
   limit: do 120 znaków
   EN: At max SP, deal +7.5% damage
   PL: Przy maks. Poczytalności obrażenia +7,5%
187. [Dar E.G.O [9123] — opis skrócony] 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치)%, 정신력이 -15 미만일 경우에는 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9123].simpleDesc[abilityID=91231].simpleDesc
   limit: do 170 znaków
   EN: At -15 or higher SP, reduce SP to -15 and deal +(amount of lost SP)% damage; if already at less than -15 SP, deal +15% damage
   PL: Poczytalność min. -15: spada do -15, obrażenia +(utracone)%; poniżej -15: obrażenia +15%
188. [Dar E.G.O [19123] — nazwa] 넝마+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19123].name
   limit: do 40 znaków
   EN: Rags+
   PL: Łachmany+
189. [Dar E.G.O [19123] — opis] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 합 승리 시 정신력 <style="upgradeHighlight">6</style>을 추가로 회복(턴 당 1회)하고, 정신력이 최대일 경우에는 피해량 +<style="upgradeHighlight">10</style>%.\n\n해당 인격이 빼기 코인 스킬(E.G.O 스킬 제외)을 사용할 경우, 효과가 변경되어 스킬 사용 시 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치<style="upgradeHighlight">+5</style>)%, 정신력이 -15 미만일 경우에는 피해량 +<style="upgradeHighlight">20</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19123].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Allies with Attack Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking' heal <style="upgradeHighlight">6</style> additional SP(once per turn) upon Clash Win; if at max SP, deal +<style="upgradeHighlight">10</style>% damage.\n\nWhen the said allies use a minus Coin Skill(except E.G.O Skills): at -15 or higher SP, reduce SP to -15 and deal +(amount of lost SP <style="upgradeHighlight">+ 5</style>)% damage; if already at less than -15 SP, deal +<style="upgradeHighlight">20</style>% damage.
   PL: Tożsamość z atakiem nakładającym [Sinking] (moc/licznik/spec.): po wygranym starciu odzyskuje dodatkowo <style="upgradeHighlight">6</style> pkt Poczytalności (1 raz na turę); przy maks. Poczytalności obrażenia +<style="upgradeHighlight">10</style>%.\n\nMonety ujemne (bez E.G.O): zamiast tego przy użyciu Poczytalność min. -15 spada do -15, obrażenia +(utracona Poczytalność<style="upgradeHighlight">+5</style>)%; poniżej -15: obrażenia +<style="upgradeHighlight">20</style>%.
190. [Dar E.G.O [19123] — opis skrócony] 정신력이 최대일 경우에는 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19123].simpleDesc[abilityID=19123].simpleDesc
   limit: do 120 znaków
   EN: At max SP, deal +10% damage
   PL: Przy maks. Poczytalności obrażenia +10%
191. [Dar E.G.O [19123] — opis skrócony] 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치+5)%, 정신력이 -15 미만일 경우에는 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19123].simpleDesc[abilityID=191231].simpleDesc
   limit: do 170 znaków
   EN: At -15 or higher SP, reduce SP to -15 and deal +(amount of lost SP + 5)% damage; if already at less than -15 SP, deal +20% damage
   PL: Poczytalność min. -15: spada do -15, obrażenia +(utracone+5)%; poniżej -15: obrażenia +20%
192. [Dar E.G.O [29123] — nazwa] 넝마++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29123].name
   limit: do 40 znaków
   EN: Rags++
   PL: Łachmany++
193. [Dar E.G.O [29123] — opis] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 합 승리 시 정신력 <style="upgradeHighlight">7</style>을 추가로 회복(턴 당 1회)하고, 정신력이 최대일 경우에는 피해량 +<style="upgradeHighlight">12.5</style>%.\n\n해당 인격이 빼기 코인 스킬(E.G.O 스킬 제외)을 사용할 경우, 효과가 변경되어 스킬 사용 시 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치+<style="upgradeHighlight">10</style>)%, 정신력이 -15 미만일 경우에는 피해량 +<style="upgradeHighlight">25</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29123].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Allies with Attack Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking' heal <style="upgradeHighlight">7</style> additional SP(once per turn) upon Clash Win; if at max SP, deal +<style="upgradeHighlight">12.5</style>% damage.\n\nWhen the said allies use a minus Coin Skill(except E.G.O Skills): at -15 or higher SP, reduce SP to -15 and deal +(SP lost <style="upgradeHighlight">+ 10</style>)% damage; if already at less than -15 SP, deal +<style="upgradeHighlight">25</style>% damage.
   PL: Tożsamość z atakiem nakładającym [Sinking] (moc/licznik/spec.): po wygranym starciu odzyskuje dodatkowo <style="upgradeHighlight">7</style> pkt Poczytalności (1 raz na turę); przy maks. Poczytalności obrażenia +<style="upgradeHighlight">12,5</style>%.\n\nMonety ujemne (bez E.G.O): zamiast tego przy użyciu Poczytalność min. -15 spada do -15, obrażenia +(utracona Poczytalność+<style="upgradeHighlight">10</style>)%; poniżej -15: obrażenia +<style="upgradeHighlight">25</style>%.
194. [Dar E.G.O [29123] — opis skrócony] 정신력이 최대일 경우에는 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29123].simpleDesc[abilityID=29123].simpleDesc
   limit: do 120 znaków
   EN: At max SP, deal +12.5% damage
   PL: Przy maks. Poczytalności obrażenia +12,5%
195. [Dar E.G.O [29123] — opis skrócony] 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치+10)%, 정신력이 -15 미만일 경우에는 피해량 +25%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29123].simpleDesc[abilityID=291231].simpleDesc
   limit: do 170 znaków
   EN: At -15 or higher SP, reduce SP to -15 and deal +(amount of lost SP + 10)% damage; if already at less than -15 SP, deal +25% damage
   PL: Poczytalność min. -15: spada do -15, obrażenia +(utracone+10)%; poniżej -15: obrażenia +25%
196. [Dar E.G.O [9124] — nazwa] 장엄
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9124].name
   limit: do 40 znaków
   EN: Grandeur
   PL: Majestat
197. [Dar E.G.O [9124] — opis] [편성 1번, 2번 인격 전용 효과]\n\n[Sinking] 위력과 [Sinking] 횟수의 합이 10 이상인 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬로 피해를 입힐 경우, 공격 종료 시 [Sinking] 위력 2, [Sinking] 횟수 2 부여 (인격별 턴 당 2회)\n집중 전투 방식의 전투 스테이지에서는 효과가 변경되어 [Sinking] 4, [Sinking] 횟수 2 부여 (인격별 턴 당 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9124].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nWhen dealing damage with an Attack Skill that inflicts [Sinking] Potency, Count, or 'Unique Sinking' against targets with 10+ ([Sinking] Potency + Count), inflict 2 [Sinking] Potency and +2 [Sinking] Count at Attack End (2 times per turn per Identity)\nIn Focused Encounters: inflict 4 [Sinking] Potency and +2 [Sinking] Count instead (once per turn per Identity)
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nGdy atak nakładający moc/licznik efektu [Sinking] lub spec. Zatonięcie zrani wroga z sumą mocy i licznika efektu [Sinking] min. 10, po ataku nakłada: [Sinking] (moc 2), [Sinking] (licznik +2) (2 razy na turę na Tożsamość)\nW etapach typu Skupiona walka zamiast tego: [Sinking] 4, [Sinking] (licznik +2) (1 raz na turę na Tożsamość)
198. [Dar E.G.O [9124] — opis skrócony] 정신력이 제일 낮은 무작위 적 하나에게 [Sinking] 2, [Sinking] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9124].simpleDesc[abilityID=9124].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Inflict 2 [Sinking] Potency and +2 [Sinking] Count against 1 random enemy with the least SP
   PL: Nakłada na losowego wroga z najniższą Poczytalnością: [Sinking] 2, [Sinking] (licznik +2)
199. [Dar E.G.O [19124] — nazwa] 장엄+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19124].name
   limit: do 40 znaków
   EN: Grandeur+
   PL: Majestat+
200. [Dar E.G.O [19124] — opis] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n[Sinking] 위력과 [Sinking] 횟수의 합이 <style="upgradeHighlight">8</style> 이상인 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬로 피해를 입힐 경우, 공격 종료 시 [Sinking] 위력 <style="upgradeHighlight">3</style>, [Sinking] 횟수 2 부여 (인격별 턴 당 2회)\n집중 전투 방식의 전투 스테이지에서는 효과가 변경되어 [Sinking] <style="upgradeHighlight">5</style>, [Sinking] 횟수 2 부여 (인격별 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19124].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: [Effects apply only to #1, #2, and <style="upgradeHighlight">#3</style> Deployed Identities]\n\nWhen dealing damage with an Attack Skill that inflicts [Sinking] Potency, Count, or 'Unique Sinking' against targets with <style="upgradeHighlight">8</style>+ ([Sinking] Potency + Count), inflict <style="upgradeHighlight">3</style> [Sinking] Potency and +2 [Sinking] Count at Attack End (2 times per turn per Identity)\nIn Focused Encounters: inflict <style="upgradeHighlight">5</style> [Sinking] Potency and +2 [Sinking] Count instead (once per turn per Identity)
   PL: [Efekt tylko dla Tożsamości z 1., 2. i <style="upgradeHighlight">3.</style> miejsca]\n\nGdy atak nakładający moc/licznik efektu [Sinking] lub spec. Zatonięcie zrani wroga z sumą mocy i licznika efektu [Sinking] min. <style="upgradeHighlight">8</style>, po ataku nakłada: [Sinking] (moc <style="upgradeHighlight">3</style>), [Sinking] (licznik +2) (2 razy na turę na Tożsamość)\nW etapach typu Skupiona walka zamiast tego: [Sinking] <style="upgradeHighlight">5</style>, [Sinking] (licznik +2) (1 raz na turę na Tożsamość).
201. [Dar E.G.O [19124] — opis skrócony] 정신력이 제일 낮은 무작위 적 하나에게 [Sinking] 3, [Sinking] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19124].simpleDesc[abilityID=19124].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Inflict 3 [Sinking] Potency and +2 [Sinking] Count against 1 random enemy with the least SP
   PL: Nakłada na losowego wroga z najniższą Poczytalnością: [Sinking] 3, [Sinking] (licznik +2)
202. [Dar E.G.O [29124] — nazwa] 장엄++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29124].name
   limit: do 40 znaków
   EN: Grandeur++
   PL: Majestat++
203. [Dar E.G.O [29124] — opis] [편성 1번, 2번, 3번 인격 전용 효과]\n\n[Sinking] 위력과 [Sinking] 횟수의 합이 <style="upgradeHighlight">5</style> 이상인 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬로 피해를 입힐 경우, 공격 종료 시 [Sinking] 위력 3, [Sinking] 횟수 <style="upgradeHighlight">3</style> 부여 (인격별 턴 당 2회)\n집중 전투 방식의 전투 스테이지에서는 효과가 변경되어 [Sinking] 5, [Sinking] 횟수 <style="upgradeHighlight">3</style> 부여 (인격별 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29124].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nWhen dealing damage with an Attack Skill that inflicts [Sinking] Potency, Count, or 'Unique Sinking' against targets with <style="upgradeHighlight">5</style>+ ([Sinking] Potency + Count), inflict 3 [Sinking] Potency and <style="upgradeHighlight">+3</style> [Sinking] Count at Attack End (2 times per turn per Identity)\nIn Focused Encounters: inflict 5 [Sinking] Potency and <style="upgradeHighlight">+3</style> [Sinking] Count instead (once per turn per Identity)
   PL: [Efekt tylko dla Tożsamości z 1., 2. i 3. miejsca]\n\nGdy atak nakładający moc/licznik efektu [Sinking] lub spec. Zatonięcie zrani wroga z sumą mocy i licznika efektu [Sinking] min. <style="upgradeHighlight">5</style>, po ataku nakłada: [Sinking] (moc 3), [Sinking] (licznik +<style="upgradeHighlight">3</style>) (2 razy na turę na Tożsamość)\nW etapach typu Skupiona walka zamiast tego: [Sinking] 5, [Sinking] (licznik +<style="upgradeHighlight">3</style>) (1 raz na turę na Tożsamość).
204. [Dar E.G.O [29124] — opis skrócony] 정신력이 제일 낮은 무작위 적 하나에게 [Sinking] 4, [Sinking] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29124].simpleDesc[abilityID=29124].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Inflict 4 [Sinking] Potency and +3 [Sinking] Count against 1 random enemy with the least SP
   PL: Nakłada na losowego wroga z najniższą Poczytalnością: [Sinking] 4, [Sinking] (licznik +3)
205. [Dar E.G.O [9125] — nazwa] 머나먼 별
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9125].name
   limit: do 40 znaków
   EN: Distant Star
   PL: Daleka gwiazda
206. [Dar E.G.O [9125] — opis] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하거나 획득하는 기본 공격 스킬을 사용하여 적에게 적중 시, 대상이 보유한 [Sinking] 효과(특수 침잠을 포함)를 발동시킬 때마다 턴 종료 시 자신의 정신력 3 회복 (인격 별로 턴 당 2회).\n\n턴 시작 시 정신력이 45일 경우 효과가 변경되어, 기본 공격 스킬을 사용하여 적중 시 대상이 보유한 [Sinking] 효과(특수 침잠을 포함)를 발동시킬 때마다 대상 적에게 [Sinking] 횟수 2 부여 (인격 별로 턴 당 2회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9125].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: When activating the [Sinking] effect(including 'Unique Sinking') on the target with an On Hit effect from a Base Attack Skill that inflicts or gains [Sinking] Potency, [Sinking] Count, or 'Unique Sinking', heal 3 SP at Turn End (2 times per turn per Identity)\n\nIf the said unit was at 45 SP at Turn Start, the effect changes to the following: when activating the [Sinking] effect(including 'Unique Sinking') on the target with an On Hit effect with a Base Attack Skill, inflict +2 [Sinking] Count on the target (2 times per turn per Identity)
   PL: Gdy bazowa umiejętność ataku nakładająca lub dająca moc/licznik efektu [Sinking] albo spec. Zatonięcie trafi wroga, za każde wywołanie efektu [Sinking] celu (też spec. Zatonięcia) na koniec tury odzyskuje 3 pkt Poczytalności (2 razy na turę na Tożsamość).\n\nPrzy Poczytalności 45 na początku tury efekt się zmienia: za każde takie wywołanie bazową umiejętnością nakłada na cel: [Sinking] (licznik +2) (2 razy na turę na Tożsamość)
207. [Dar E.G.O [9125] — opis skrócony] 침잠 횟수 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9125].simpleDesc[abilityID=9124].simpleDesc
   limit: do 120 znaków
   EN: Inflict Sinking Count
   PL: Wzrost licznika Zatonięcia
208. [Dar E.G.O [9126] — nazwa] 잠식 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9126].name
   limit: do 40 znaków
   EN: Fragment of Decay
   PL: Okruch pochłonięcia
209. [Dar E.G.O [9126] — opis] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (우울 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n우울 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Sinking] 횟수를 추가로 부여(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(E.G.O 스킬 사용 시 소모한 정신력x2.5)%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9126].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Activates when using E.G.O Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking'.\n\nGain Final Power equal to (Gloom E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nGloom E.G.O Skills: Inflict additional [Sinking] Count Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +(SP consumed to activate E.G.O Skill x 2.5)% damage.
   PL: Aktywuje się przy użyciu umiejętności E.G.O nakładającej moc efektu [Sinking], licznik efektu [Sinking] lub specjalne Zatonięcie\n\nMoc końcowa rośnie o (zużywane zasoby E.G.O typu Przygnębienie + suma pozostałych zasobów E.G.O/3), obrażenia +50%\n\nDla umiejętności E.G.O typu Przygnębienie efekt jest wzmocniony: przed atakiem nakłada dodatkowo licznik efektu [Sinking] (dla ZAYIN 2, +1 za każdą wyższą rangę), a obrażenia +(Poczytalność zużyta na tę umiejętność E.G.O x 2,5)%.
210. [Dar E.G.O [9126] — opis skrócony] 소모하는 (우울 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9126].simpleDesc[abilityID=9126].simpleDesc
   limit: do 150 znaków
   EN: Gain Final Power equal to (Gloom E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Moc końcowa rośnie o (zasoby E.G.O Przygnębienia + pozostałe/3), większe obrażenia
211. [Dar E.G.O [9126] — opis skrócony] 조건 만족시, 공격 시작 전에 [Sinking] 횟수를 추가로 부여(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(E.G.O 스킬 사용 시 소모한 정신력x2.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9126].simpleDesc[abilityID=91261].simpleDesc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: If conditions are met: Inflict additional [Sinking] Count based on E.G.O grades Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +(SP consumed to activate E.G.O Skill x 2.5)% damage
   PL: Gdy warunek spełniony: dodatkowy licznik efektu [Sinking] (ZAYIN 2, +1 za wyższą rangę) i obrażenia +(zużyta Poczytalność x 2,5)%
212. [Dar E.G.O [9127] — nazwa] 데블스 셰어
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9127].name
   limit: do 40 znaków
   EN: Devil's Share
   PL: Devil’s Share
213. [Dar E.G.O [9127] — opis] 턴 종료 시, [Breath] 위력이 제일 높은 아군 하나와 [Breath] 횟수가 제일 높은 아군 하나에게 다음 턴에 [Agility] 1 부여. (같은 인격일 경우 중복 가능)\n\n색욕 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Agility] 2 부여 (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9127].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Agility]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste
   EN: Turn End: apply 1 [Agility] next turn to 1 ally with the highest [Breath] Potency and 1 ally with the highest [Breath] Count. (both effects can apply on the same Identity)\n\nIf the ally has Lust Affinity Attack Skills, apply 2 [Agility] instead. (except E.G.O Skills)
   PL: Na koniec tury nakłada na sojusznika z najwyższą mocą efektu [Breath] i sojusznika z najwyższym licznikiem efektu [Breath] na następną turę: [Agility] 1. (ta sama Tożsamość może dostać oba)\n\nSojusznicy z umiejętnością ataku typu Żądza dostają wzmocniony efekt: [Agility] 2 (bez E.G.O).
214. [Dar E.G.O [9127] — opis skrócony] 다음 턴에 [Agility] 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9127].simpleDesc[abilityID=9127].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: Apply 1 [Agility] next turn.
   PL: Nakłada na następną turę: [Agility] 1.
215. [Dar E.G.O [19127] — nazwa] 데블스 셰어+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19127].name
   limit: do 40 znaków
   EN: Devil's Share+
   PL: Devil’s Share+
216. [Dar E.G.O [19127] — opis] 턴 종료 시, [Breath] 위력이 제일 높은 아군 하나와 [Breath] 횟수가 제일 높은 아군 하나에게 다음 턴에 [Agility] 1, <style="upgradeHighlight">[AttackUp] 1</style> 부여. (같은 인격일 경우 중복 가능)\n\n색욕 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Agility] 2, <style="upgradeHighlight">[AttackUp] 2</style> 부여 (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19127].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Breath], [Agility], [AttackUp]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Turn End: apply 1 [Agility] <style="upgradeHighlight">and 1 [AttackUp]</style> next turn to 1 ally with the highest [Breath] Potency and 1 ally with the highest [Breath] Count. (both effects can apply on the same Identity)\n\nIf the ally has Lust Affinity Attack Skills, apply 2 [Agility] <style="upgradeHighlight">and 2 [AttackUp]</style> instead. (except E.G.O Skills)
   PL: Koniec tury: sojusznik z najwyższą mocą i sojusznik z najwyższym licznikiem efektu [Breath] dostają na następną turę: [Agility] 1, <style="upgradeHighlight">[AttackUp] 1</style> (może być ten sam).\n\nPrzy ataku typu Żądza zamiast tego: [Agility] 2, <style="upgradeHighlight">[AttackUp] 2</style> (bez E.G.O).
217. [Dar E.G.O [19127] — opis skrócony] 다음 턴에 [Agility] 1, [AttackDmgUp] 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19127].simpleDesc[abilityID=19127].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility], [AttackDmgUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Apply 1 [Agility] and 1 [AttackDmgUp] next turn.
   PL: Nakłada na następną turę: [Agility] 1, [AttackDmgUp] 1.
218. [Dar E.G.O [29127] — nazwa] 데블스 셰어++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29127].name
   limit: do 40 znaków
   EN: Devil's Share++
   PL: Devil’s Share++
219. [Dar E.G.O [29127] — opis] 턴 종료 시, [Breath] 위력이 제일 높은 아군 하나와 [Breath] 횟수가 제일 높은 아군 하나에게 다음 턴에 [Agility] 1, [AttackUp] 1, <style="upgradeHighlight">[AttackDmgUp] 1</style> 부여. (같은 인격일 경우 중복 가능)\n\n색욕 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Agility] 2, [AttackUp] 2, [AttackDmgUp] <style="upgradeHighlight">2</style> 부여 (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29127].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Breath], [Agility], [AttackUp], [AttackDmgUp]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn End: apply 1 [Agility], 1 [AttackUp], <style="upgradeHighlight">and 1 [AttackDmgUp]</style> next turn to 1 ally with the highest [Breath] Potency and 1 ally with the highest [Breath] Count. (both effects can apply on the same Identity)\n\nIf the ally has Lust Affinity Attack Skills, apply 2 [Agility], 2 [AttackUp], <style="upgradeHighlight">and 2 [AttackDmgUp]</style> instead. (except E.G.O Skills)
   PL: Na koniec tury nakłada na sojusznika z najwyższą mocą efektu [Breath] i sojusznika z najwyższym licznikiem efektu [Breath] na następną turę: [Agility] 1, [AttackUp] 1, <style="upgradeHighlight">[AttackDmgUp] 1</style>. (ta sama Tożsamość może dostać oba)\n\nSojusznicy z umiejętnością ataku typu Żądza dostają wzmocniony efekt: [Agility] 2, [AttackUp] 2, [AttackDmgUp] <style="upgradeHighlight">2</style> (bez E.G.O).
220. [Dar E.G.O [29127] — opis skrócony] 다음 턴에 [Agility] 2, [AttackDmgUp] 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29127].simpleDesc[abilityID=29127].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility], [AttackDmgUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Apply 2 [Agility] and 1 [AttackDmgUp] next turn
   PL: Nakłada na następną turę: [Agility] 2, [AttackDmgUp] 1
221. [Dar E.G.O [9128] — nazwa] 녹빛 겉날개
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9128].name
   limit: do 40 znaków
   EN: Emerald Elytra
   PL: Zielonkawe pokrywy
222. [Dar E.G.O [9128] — opis] 웨이브 첫 턴 시작 시, 속도가 제일 빠른 아군 하나가 [Breath] 위력 3, [Breath] 횟수 2 얻음.\n\n질투 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Breath] 위력 4, [Breath] 횟수 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9128].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: First Turn Start of a wave: 1 fastest ally gains 3 [Breath] Potency and 2 [Breath] Count.\n\nIf the ally has Envy Affinity Attack Skills, gain 4 [Breath] Potency and 3 [Breath] Count instead.
   PL: Na początku pierwszej tury fali, najszybszy sojusznik zyskuje: [Breath] (moc 3), [Breath] (licznik +2).\n\nSojusznik z umiejętnością ataku typu Zazdrość dostaje wzmocniony efekt: [Breath] (moc 4), [Breath] (licznik +3).
223. [Dar E.G.O [9128] — opis skrócony] 속도가 제일 빠른 아군 하나가 [Breath] 위력 3, [Breath] 횟수 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9128].simpleDesc[abilityID=9128].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: 1 fastest ally gains 3 [Breath] Potency and 2 [Breath] Count.
   PL: Najszybszy sojusznik zyskuje: [Breath] (moc 3), [Breath] (licznik +2)
224. [Dar E.G.O [19128] — nazwa] 녹빛 겉날개+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19128].name
   limit: do 40 znaków
   EN: Emerald Elytra+
   PL: Zielonkawe pokrywy+
225. [Dar E.G.O [19128] — opis] 웨이브 첫 턴 시작 시, 속도가 제일 빠른 아군 하나가 [Breath] 위력 <style="upgradeHighlight">4</style>, [Breath] 횟수 <style="upgradeHighlight">4</style> 얻음.\n\n질투 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Breath] 위력 <style="upgradeHighlight">5</style>, [Breath] 횟수 <style="upgradeHighlight">5</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19128].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: First Turn Start of a wave: 1 fastest ally gains <style="upgradeHighlight">4</style> [Breath] Potency and <style="upgradeHighlight">4</style> [Breath] Count.\n\nIf the ally has Envy Affinity Attack Skills, gain <style="upgradeHighlight">5</style> [Breath] Potency and <style="upgradeHighlight">5</style> [Breath] Count instead.
   PL: Początek 1. tury fali: najszybszy sojusznik zyskuje [Breath] (moc <style="upgradeHighlight">4</style>, licznik +<style="upgradeHighlight">4</style>).\n\nPrzy ataku typu Zazdrość zamiast tego: [Breath] (moc <style="upgradeHighlight">5</style>, licznik +<style="upgradeHighlight">5</style>).
226. [Dar E.G.O [19128] — opis skrócony] 속도가 제일 빠른 아군 하나가 [Breath] 위력 4, [Breath] 횟수 4 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19128].simpleDesc[abilityID=19128].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: 1 fastest ally gains 4 [Breath] Potency and 4 [Breath] Count.
   PL: Najszybszy sojusznik zyskuje: [Breath] (moc 4), [Breath] (licznik +4)
227. [Dar E.G.O [29128] — nazwa] 녹빛 겉날개++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29128].name
   limit: do 40 znaków
   EN: Emerald Elytra++
   PL: Zielonkawe pokrywy++
228. [Dar E.G.O [29128] — opis] <style="upgradeHighlight">턴 시작 시</style>, 속도가 제일 빠른 아군 하나가 [Breath] 위력 4, [Breath] 횟수 4 얻음.\n\n질투 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Breath] 위력 5, [Breath] 횟수 5 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29128].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: <style="upgradeHighlight">Turn Start:</style> 1 fastest ally gains 4 [Breath] Potency and 4 [Breath] Count.\n\nIf the ally has Envy Affinity Attack Skills, gain 5 [Breath] Potency and 5 [Breath] Count instead.
   PL: <style="upgradeHighlight">Początek tury</style>: najszybszy sojusznik zyskuje [Breath] (moc 4, licznik +4).\n\nPrzy ataku typu Zazdrość zamiast tego: [Breath] (moc 5, licznik +5).
229. [Dar E.G.O [29128] — opis skrócony] 속도가 제일 빠른 아군 하나가 [Breath] 위력 4, [Breath] 횟수 4 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29128].simpleDesc[abilityID=29128].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: 1 fastest ally gains 4 [Breath] Potency and 4 [Breath] Count
   PL: Najszybszy sojusznik zyskuje: [Breath] (moc 4), [Breath] (licznik +4)
230. [Dar E.G.O [9129] — nazwa] 낡은 목각 인형
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9129].name
   limit: do 40 znaków
   EN: Old Wooden Doll
   PL: Stara drewniana lalka
231. [Dar E.G.O [9129] — opis] [편성 1번, 2번 인격 전용 효과]\n\n적에게 치명타 피해를 입힐 때마다 다음 턴에 [DefenseDown] 1 부여 (인격 별로 턴 당 3회까지 부여 가능).\n[중첩 발동 불가] 홍적 돈키호테 E.G.O의 패시브 발동 시, 이 효과가 발동하지 않음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9129].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [DefenseDown]
   znaczenie tagów: [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nOn Crit, inflict 1 [DefenseDown] next turn. (3 times per turn per Identity)\n[Cannot Stack] When Red Sheet Don Quixote's E.G.O Passive activates, this effect does not activate.
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nZa każde obrażenia krytyczne zadane wrogowi nakłada na następną turę: [DefenseDown] 1 (do 3 razy na turę na Tożsamość).\n[Nie kumuluje się] Gdy działa pasywka E.G.O Czerwony Arkusz Don Quixote, ten efekt się nie aktywuje.
232. [Dar E.G.O [9129] — opis skrócony] 다음 턴에 [DefenseDown] 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9129].simpleDesc[abilityID=9129].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DefenseDown]
   znaczenie tagów: [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Inflict 1 [DefenseDown] next turn
   PL: Nakłada na następną turę: [DefenseDown] 1
233. [Dar E.G.O [19129] — nazwa] 낡은 목각 인형+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19129].name
   limit: do 40 znaków
   EN: Old Wooden Doll+
   PL: Stara drewniana lalka+
234. [Dar E.G.O [19129] — opis] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n적에게 치명타 피해를 입힐 때마다 다음 턴에 [DefenseDown] 1 부여 (인격 별로 턴 당 <style="upgradeHighlight">4</style>회까지 부여 가능).\n[중첩 발동 불가] 홍적 돈키호테 E.G.O의 패시브 발동 시, 이 효과가 발동하지 않음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19129].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [DefenseDown]
   znaczenie tagów: [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [Effects apply only to #1, #2, and <style="upgradeHighlight">#3</style> Deployed Identities]\n\nOn Crit, inflict 1 [DefenseDown] next turn. (<style="upgradeHighlight">4</style> times per turn per Identity)\n[Cannot Stack] When Red Sheet Don Quixote's E.G.O Passive activates, this effect does not activate.
   PL: [Tylko Tożsamości z 1., 2. i <style="upgradeHighlight">3.</style> miejsca]\n\nObrażenia krytyczne zadane wrogowi: nakłada na następną turę [DefenseDown] 1 (do <style="upgradeHighlight">4</style> razy na turę na Tożsamość).\n[Nie kumuluje się] Przy aktywnej pasywce E.G.O Czerwony Arkusz Don Quixote nie działa.
235. [Dar E.G.O [19129] — opis skrócony] 다음 턴에 [DefenseDown] 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19129].simpleDesc[abilityID=19129].simpleDesc
   (powtórzenie elementu 232 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Dar E.G.O [29129] — nazwa] 낡은 목각 인형++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29129].name
   limit: do 40 znaków
   EN: Old Wooden Doll++
   PL: Stara drewniana lalka++
237. [Dar E.G.O [29129] — opis] [편성 1번, 2번, 3번 인격 전용 효과]\n\n적에게 치명타 피해를 입힐 때마다 다음 턴에 [DefenseDown] 1 부여 (인격 별로 턴 당 <style="upgradeHighlight">6</style>회까지 부여 가능).\n[중첩 발동 불가] 홍적 돈키호테 E.G.O의 패시브 발동 시, 이 효과가 발동하지 않음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29129].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [DefenseDown]
   znaczenie tagów: [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nOn Crit, inflict 1 [DefenseDown] next turn. (<style="upgradeHighlight">6</style> times per turn per Identity)\n[Cannot Stack] When Red Sheet Don Quixote's E.G.O Passive activates, this effect does not activate.
   PL: [Tylko Tożsamości z 1., 2. i 3. miejsca]\n\nObrażenia krytyczne zadane wrogowi: nakłada na następną turę [DefenseDown] 1 (do <style="upgradeHighlight">6</style> razy na turę na Tożsamość).\n[Nie kumuluje się] Przy aktywnej pasywce E.G.O Czerwony Arkusz Don Quixote nie działa.
238. [Dar E.G.O [29129] — opis skrócony] 다음 턴에 방어 레벨 감소 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29129].simpleDesc[abilityID=29129].simpleDesc
   limit: do 120 znaków
   EN: Inflict 1 Defense Level Down next turn
   PL: Nakłada na następną turę: Spadek Poziomu Obrony 1
239. [Dar E.G.O [9130] — nazwa] 미련
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9130].name
   limit: do 40 znaków
   EN: Finifugality
   PL: Tęskny żal
240. [Dar E.G.O [9130] — opis] [편성 1번, 2번 인격 전용 효과]\n\n턴 시작 시, [Breath] 위력과 [Breath] 횟수의 합이 10 이상인 아군이 합 위력 +1, [AttackDmgUp] 1 얻음.\n\n수치의 합이 20 이상인 경우, 효과가 강화되어 합 위력 +1, [AttackDmgUp] 3 얻음.\n\n수치의 합이 40 이상인 경우, 효과가 최대로 강화되어 합 위력 +2, [AttackDmgUp] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9130].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [AttackDmgUp]
   znaczenie tagów: [Breath] = 호흡 / Poise; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nTurn Start: allies with 10+ (sum of [Breath] Potency and Count) gain Clash Power +1 and 1 [AttackDmgUp].\n\nAt 20+ sum, gain Clash Power +1 and 3 [AttackDmgUp] instead.\n\nAt 40+ sum, gain Clash Power +2 and 3 [AttackDmgUp] instead.
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nNa początku tury sojusznicy z sumą mocy i licznika efektu [Breath] co najmniej 10 zyskują: siła starcia +1, [AttackDmgUp] 1.\n\nPrzy sumie co najmniej 20 efekt jest wzmocniony: siła starcia +1, [AttackDmgUp] 3.\n\nPrzy sumie co najmniej 40 efekt jest maksymalny: siła starcia +2, [AttackDmgUp] 3.
241. [Dar E.G.O [9130] — opis skrócony] 아군이 합 위력 +1, [AttackDmgUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9130].simpleDesc[abilityID=9130].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Ally gains Clash Power +1 and 1 [AttackDmgUp].
   PL: Sojusznicy zyskują: siła starcia +1, [AttackDmgUp] 1.
242. [Dar E.G.O [9130] — opis skrócony] 합 위력 +1, [AttackDmgUp] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9130].simpleDesc[abilityID=91301].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Gain Clash Power +1 and 3 [AttackDmgUp].
   PL: Zyskuje: siła starcia +1, [AttackDmgUp] 3.
243. [Dar E.G.O [9130] — opis skrócony] 합 위력 +2, [AttackDmgUp] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9130].simpleDesc[abilityID=91302].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Gain Clash Power +2 and 3 [AttackDmgUp].
   PL: Zyskuje: siła starcia +2, [AttackDmgUp] 3.
244. [Dar E.G.O [9131] — nazwa] 교만 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9131].name
   limit: do 40 znaków
   EN: Fragment of Conceit
   PL: Okruch pychy
245. [Dar E.G.O [9131] — opis] [Breath] 위력 또는 [Breath] 횟수를 부여 또는 획득하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (오만 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n오만 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Breath] 횟수를 추가로 획득(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(소모한 E.G.O 자원의 합x8)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9131].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Activates when using E.G.O Skills that apply or gain [Breath] Potency or Count.\n\nGain Final Power equal to (Pride E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nPride E.G.O Skills: gain additional [Breath] Count Before Attack(ZAYIN gains +2 Count, TETH gains +3 Count, HE gains +4 Count, and so on), and deal +(sum of all E.G.O resources consumed x 8)% damage.
   PL: Aktywuje się przy użyciu umiejętności E.G.O nakładającej lub dającej moc albo licznik efektu [Breath]\n\nMoc końcowa rośnie o (zużywane zasoby E.G.O typu Pycha + suma pozostałych zasobów E.G.O/3), obrażenia +50%\n\nDla umiejętności E.G.O typu Pycha efekt jest wzmocniony: przed atakiem zyskuje dodatkowo licznik efektu [Breath] (dla ZAYIN 2, +1 za każdą wyższą rangę), a obrażenia +(suma zużytych zasobów E.G.O x 8)%
246. [Dar E.G.O [9131] — opis skrócony] 소모하는 (오만 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9131].simpleDesc[abilityID=9131].simpleDesc
   limit: do 150 znaków
   EN: Gain Final Power equal to (Pride E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Moc końcowa rośnie o (zasoby E.G.O Pychy + pozostałe/3), większe obrażenia
247. [Dar E.G.O [9131] — opis skrócony] 오만 속성 E.G.O 각성 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Breath] 횟수를 추가로 획득(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(소모한 E.G.O 자원의 합x8)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9131].simpleDesc[abilityID=91311].simpleDesc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Pride E.G.O Awakening Skills: gain additional [Breath] Count Before Attack(ZAYIN gains +2 Count, TETH gains +3 Count, HE gains +4 Count, and so on), and deal +(sum of all E.G.O resources consumed x 8)% damage.
   PL: Przebudzone E.G.O Pychy: przed atakiem dodatkowy licznik efektu [Breath] (ZAYIN 2, +1 za wyższą rangę), obrażenia +(zużyte zasoby x 8)%
248. [Dar E.G.O [9132] — nazwa] 무정전 전원장치
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9132].name
   limit: do 40 znaków
   EN: UPS System
   PL: Zasilacz awaryjny
249. [Dar E.G.O [9132] — opis] 턴 종료 시 [Charge] 횟수가 3 미만인 경우에는 다음 턴 시작 시 [Charge] 횟수 3 증가. (특수 충전을 포함)\n\n턴 종료 시 [Charge] 횟수가 3 이상인 경우에는 다음 턴 시작 시 [AttackDmgUp] 1 얻음. (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9132].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [AttackDmgUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn End: If at less than 3 [Charge] Count, gain +3 [Charge] Count next Turn Start. (including 'Unique Charge')\n\nTurn End: If at 3+ [Charge] Count, gain 1 [AttackDmgUp] next Turn Start. (including 'Unique Charge')
   PL: Koniec tury: licznik efektu [Charge] poniżej 3: na początku następnej [Charge] (licznik +3) (też spec. Ładunek)\n\nLicznik efektu [Charge] min. 3: na początku następnej [AttackDmgUp] 1 (też spec. Ładunek)
250. [Dar E.G.O [9132] — opis skrócony] 다음 턴 시작 시 [Charge] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9132].simpleDesc[abilityID=9132].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Gain +3 [Charge] Count next Turn Start
   PL: Na początku następnej tury: [Charge] (licznik +3)
251. [Dar E.G.O [9132] — opis skrócony] 다음 턴 시작 시 [AttackDmgUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9132].simpleDesc[abilityID=91321].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Gain 1 [AttackDmgUp] next Turn Start
   PL: Na początku następnej tury zyskuje: [AttackDmgUp] 1
252. [Dar E.G.O [19132] — nazwa] 무정전 전원장치+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19132].name
   limit: do 40 znaków
   EN: UPS System+
   PL: Zasilacz awaryjny+
253. [Dar E.G.O [19132] — opis] 턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">4</style> 미만인 경우에는 다음 턴 시작 시 [Charge] 횟수 3 증가. (특수 충전을 포함)\n\n턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">4</style> 이상인 경우에는 다음 턴 시작 시 [AttackDmgUp] 1 얻음. (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19132].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Charge], [AttackDmgUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn End: If at less than <style="upgradeHighlight">4</style> [Charge] Count, gain +3 [Charge] Count next Turn Start. (including 'Unique Charge')\n\nTurn End: If at <style="upgradeHighlight">4+</style> [Charge] Count, gain 1 [AttackDmgUp] next Turn Start. (including 'Unique Charge')
   PL: Koniec tury: licznik efektu [Charge] poniżej <style="upgradeHighlight">4</style>: na początku następnej [Charge] (licznik +3) (też spec. Ładunek)\n\nLicznik efektu [Charge] min. <style="upgradeHighlight">4</style>: na początku następnej [AttackDmgUp] 1 (też spec. Ładunek)
254. [Dar E.G.O [19132] — opis skrócony] 다음 턴 시작 시 [Charge] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19132].simpleDesc[abilityID=19132].simpleDesc
   (powtórzenie elementu 250 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Dar E.G.O [19132] — opis skrócony] 다음 턴 시작 시 [AttackDmgUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19132].simpleDesc[abilityID=191321].simpleDesc
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Dar E.G.O [29132] — nazwa] 무정전 전원장치++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29132].name
   limit: do 40 znaków
   EN: UPS System++
   PL: Zasilacz awaryjny++
257. [Dar E.G.O [29132] — opis] 턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">5</style> 미만인 경우에는 다음 턴 시작 시 [Charge] 횟수 <style="upgradeHighlight">4</style> 증가. (특수 충전을 포함)\n\n턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">5</style> 이상인 경우에는 다음 턴 시작 시 [AttackDmgUp] <style="upgradeHighlight">2</style> 얻음. (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29132].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Charge], [AttackDmgUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn End: If at less than <style="upgradeHighlight">5</style> [Charge] Count, gain <style="upgradeHighlight">+4</style> [Charge] Count next Turn Start. (including 'Unique Charge')\n\nTurn End: If at <style="upgradeHighlight">5+</style> [Charge] Count, gain <style="upgradeHighlight">2</style> [AttackDmgUp] next Turn Start. (including 'Unique Charge')
   PL: Koniec tury: licznik efektu [Charge] poniżej <style="upgradeHighlight">5</style>: na początku następnej [Charge] (licznik +<style="upgradeHighlight">4</style>) (też spec. Ładunek)\n\nLicznik efektu [Charge] min. <style="upgradeHighlight">5</style>: na początku następnej [AttackDmgUp] <style="upgradeHighlight">2</style> (też spec. Ładunek)
258. [Dar E.G.O [29132] — opis skrócony] 다음 턴 시작 시 [Charge] 횟수 4 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29132].simpleDesc[abilityID=29132].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Gain +4 [Charge] Count next Turn Start
   PL: Na początku następnej tury: [Charge] (licznik +4)
259. [Dar E.G.O [29132] — opis skrócony] 다음 턴 시작 시 [AttackDmgUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29132].simpleDesc[abilityID=291321].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Gain 2 [AttackDmgUp] next Turn Start
   PL: Na początku następnej tury zyskuje: [AttackDmgUp] 2
260. [Dar E.G.O [9133] — nazwa] 제한 풀린 제세동기
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9133].name
   limit: do 40 znaków
   EN: Uncapped Defibrilator
   PL: Defibrylator bez Ograniczników
261. [Dar E.G.O [9133] — opis] 턴 종료 시, 이번 턴에 공격 스킬을 사용하여 소모한 [Charge] 횟수와 특수 충전의 합만큼 체력과 정신력을 회복.\n\n남은 체력이 최대 체력의 절반 이하일 경우, 회복되는 수치가 1.5배로 적용.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9133].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Turn End: heal HP and SP equal to the sum of [Charge] Count and 'Unique Charge' consumed by Attack Skills this turn.\n\nIf this unit has 50%- remaining HP, boost the heal amount by x1.5.
   PL: Na koniec tury odzyskuje HP i Poczytalność w wysokości sumy zużytego atakami w tej turze licznika efektu [Charge] i specjalnego Ładunku.\n\nJeśli pozostałe HP wynosi najwyżej połowę maks. HP, leczenie jest 1,5 raza większe.
262. [Dar E.G.O [9133] — opis skrócony] 소모한 [Charge] 횟수만큼 체력과 정신력을 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9133].simpleDesc[abilityID=9133].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Heal HP and SP equal to the amount of [Charge] Count consumed
   PL: Odzyskuje HP i Poczytalność równe zużytemu licznikowi efektu [Charge]
263. [Dar E.G.O [19133] — nazwa] 제한 풀린 제세동기+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19133].name
   limit: do 40 znaków
   EN: Uncapped Defibrilator+
   PL: Defibrylator bez Ograniczników+
264. [Dar E.G.O [19133] — opis] 턴 종료 시, 이번 턴에 공격 스킬을 사용하여 소모한 ([Charge] 횟수와 특수 충전의 합<style="upgradeHighlight">+1</style>)만큼 체력과 정신력을 회복.\n\n남은 체력이 최대 체력의 절반 이하일 경우, 회복되는 수치가 <style="upgradeHighlight">2</style>배로 적용.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19133].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Turn End: heal HP and SP equal to <style="upgradeHighlight">(the sum of [Charge] Count and 'Unique Charge' consumed by Attack Skills this turn + 1)</style>.\n\nIf this unit has 50%- remaining HP, boost the heal amount by <style="upgradeHighlight">x2</style>.
   PL: Na koniec tury odzyskuje HP i Poczytalność: (licznik efektu [Charge] i spec. Ładunek zużyte atakami w turze<style="upgradeHighlight">+1</style>).\n\nPrzy HP do połowy maks. HP leczenie x<style="upgradeHighlight">2</style>.
265. [Dar E.G.O [19133] — opis skrócony] 소모한 ([Charge] 횟수+1)만큼 체력과 정신력을 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19133].simpleDesc[abilityID=19133].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Heal HP and SP equal to (the amount of [Charge] Count consumed + 1)
   PL: Odzyskuje HP i Poczytalność: (zużyty licznik efektu [Charge] + 1)
266. [Dar E.G.O [29133] — nazwa] 제한 풀린 제세동기++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29133].name
   limit: do 40 znaków
   EN: Uncapped Defibrilator++
   PL: Defibrylator bez Ograniczników++
267. [Dar E.G.O [29133] — opis] 턴 종료 시, 이번 턴에 공격 스킬을 사용하여 소모한 ([Charge] 횟수와 특수 충전의 합<style="upgradeHighlight">+2</style>)만큼 체력과 정신력을 회복.\n\n남은 체력이 최대 체력의 <style="upgradeHighlight">75</style>% 이하일 경우, 회복되는 수치가 2배로 적용.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29133].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Turn End: heal HP and SP equal to (the sum of [Charge] Count and 'Unique Charge' consumed by Attack Skills this turn <style="upgradeHighlight">+ 2</style>).\n\nIf this unit has <style="upgradeHighlight">75</style>%- remaining HP, boost the heal amount by x2.
   PL: Na koniec tury odzyskuje HP i Poczytalność: (licznik efektu [Charge] i spec. Ładunek zużyte atakami w turze<style="upgradeHighlight">+2</style>).\n\nPrzy HP do <style="upgradeHighlight">75</style>% maks. HP leczenie x2.
268. [Dar E.G.O [29133] — opis skrócony] 소모한 ([Charge] 횟수+2)만큼 체력과 정신력을 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29133].simpleDesc[abilityID=29133].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Heal HP and SP equal to (the amount of [Charge] Count consumed + 2)
   PL: Odzyskuje HP i Poczytalność: (zużyty licznik efektu [Charge] + 2)
269. [Dar E.G.O [9134] — nazwa] 순찰용 손전등
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9134].name
   limit: do 40 znaków
   EN: Patrolling Flashlight
   PL: Latarka patrolowa
270. [Dar E.G.O [9134] — opis] [편성 1번, 2번 인격 전용 효과]\n\n턴 시작 시 효과 대상 인격이 [ChargeForceField] 2 얻음\n\n효과 적용 대상 인격이 [Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬을 보유하였다면, [ChargeForceField] 상태일 때 대상의 스킬 1 합 위력 +1, 피해량 +10%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9134].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [ChargeForceField], [Charge]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier; [Charge] = 충전 / Charge
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nTurn Start: The affected Identity gains 2 [ChargeForceField]\n\nIf the affected Identity has a Skill that gains or consumes [Charge] Count or 'Unique Charge', the Identity's Skill 1 gains Clash Power +1 and deals +10% damage while that unit has [ChargeForceField]
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nNa początku tury objęte Tożsamości zyskują: [ChargeForceField] 2\n\nJeśli objęta Tożsamość ma umiejętność zyskującą lub zużywającą licznik efektu [Charge] albo specjalny Ładunek, to pod efektem [ChargeForceField] siła starcia Umiejętności 1 +1, obrażenia +10%.
271. [Dar E.G.O [9134] — opis skrócony] 스킬 1 합 위력 +1, 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9134].simpleDesc[abilityID=9134].simpleDesc
   limit: do 120 znaków
   EN: Skill 1 gains Clash Power +1 and deals +10% damage
   PL: Siła starcia Umiejętności 1 +1, obrażenia +10%
272. [Dar E.G.O [9134] — opis skrócony] 다음 턴에 [ChargeForceField] 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9134].simpleDesc[abilityID=91341].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: Apply 2 [ChargeForceField] next turn
   PL: Nakłada na następną turę: [ChargeForceField] 2
273. [Dar E.G.O [19134] — nazwa] 순찰용 손전등+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19134].name
   limit: do 40 znaków
   EN: Patrolling Flashlight+
   PL: Latarka patrolowa+
274. [Dar E.G.O [19134] — opis] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n턴 시작 시 효과 대상 인격이 [ChargeForceField] <style="upgradeHighlight">3</style> 얻음\n\n효과 적용 대상 인격이 [Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬을 보유하였다면, [ChargeForceField] 상태일 때, 아군의 스킬 1 합 위력 +1, 피해량 +<style="upgradeHighlight">15</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19134].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [ChargeForceField], [Charge]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier; [Charge] = 충전 / Charge
   EN: [Effects apply only to #1, #2, <style="upgradeHighlight">and #3</style> Deployed Identities]\n\nTurn Start: The affected Identity gains <style="upgradeHighlight">3</style> [ChargeForceField]\n\nIf the affected Identity has a Skill that gains or consumes [Charge] Count or 'Unique Charge', the Identity's Skill 1 gains Clash Power +1 and deals +<style="upgradeHighlight">15</style>% damage while that unit has [ChargeForceField]
   PL: [Efekt tylko dla Tożsamości z 1., 2. i <style="upgradeHighlight">3.</style> miejsca]\n\nNa początku tury objęte Tożsamości zyskują: [ChargeForceField] <style="upgradeHighlight">3</style>\n\nJeśli objęta Tożsamość ma umiejętność zyskującą lub zużywającą licznik efektu [Charge] albo specjalny Ładunek, to pod efektem [ChargeForceField] u sojuszników siła starcia Umiejętności 1 +1, obrażenia +<style="upgradeHighlight">15</style>%.
275. [Dar E.G.O [19134] — opis skrócony] 스킬 1 합 위력 +1, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19134].simpleDesc[abilityID=19134].simpleDesc
   limit: do 120 znaków
   EN: Skill 1 gains Clash Power +1 and deals +15% damage
   PL: Siła starcia Umiejętności 1 +1, obrażenia +15%
276. [Dar E.G.O [19134] — opis skrócony] 다음 턴에 [ChargeForceField] 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19134].simpleDesc[abilityID=191341].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: Apply 3 [ChargeForceField] next turn
   PL: Nakłada na następną turę: [ChargeForceField] 3
277. [Dar E.G.O [29134] — nazwa] 순찰용 손전등++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29134].name
   limit: do 40 znaków
   EN: Patrolling Flashlight++
   PL: Latarka patrolowa++
278. [Dar E.G.O [29134] — opis] [편성 1번, 2번, 3번 인격 전용 효과]\n\n턴 시작 시 효과 대상 인격이 [ChargeForceField] <style="upgradeHighlight">4</style> 얻음\n\n효과 적용 대상 인격이 [Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬을 보유하였다면, [ChargeForceField] 상태일 때, 아군의 스킬 1 합 위력 +1, 피해량 +<style="upgradeHighlight">25</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29134].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [ChargeForceField], [Charge]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier; [Charge] = 충전 / Charge
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nTurn Start: The affected Identity gains <style="upgradeHighlight">4</style> [ChargeForceField]\n\nIf the affected Identity has a Skill that gains or consumes [Charge] Count or 'Unique Charge', the Identity's Skill 1 gains Clash Power +1 and deals +<style="upgradeHighlight">25</style>% damage while that unit has [ChargeForceField]
   PL: [Efekt tylko dla Tożsamości z 1., 2. i 3. miejsca]\n\nNa początku tury objęte Tożsamości zyskują: [ChargeForceField] <style="upgradeHighlight">4</style>\n\nJeśli objęta Tożsamość ma umiejętność zyskującą lub zużywającą licznik efektu [Charge] albo specjalny Ładunek, to pod efektem [ChargeForceField] u sojuszników siła starcia Umiejętności 1 +1, obrażenia +<style="upgradeHighlight">25</style>%.
279. [Dar E.G.O [29134] — opis skrócony] 스킬 1 합 위력 +1, 피해량 +25%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29134].simpleDesc[abilityID=29134].simpleDesc
   limit: do 120 znaków
   EN: Skill 1 gains Clash Power +1 and deals +25% damage
   PL: Siła starcia Umiejętności 1 +1, obrażenia +25%
280. [Dar E.G.O [29134] — opis skrócony] 다음 턴에 [ChargeForceField] 4 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29134].simpleDesc[abilityID=291341].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: Apply 4 [ChargeForceField] next turn
   PL: Nakłada na następną turę: [ChargeForceField] 4
281. [Dar E.G.O [9135] — nazwa] 모조발전기
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9135].name
   limit: do 40 znaków
   EN: Imitative Generator
   PL: Imitacja prądnicy
282. [Dar E.G.O [9135] — opis] [편성 1번, 2번 인격 전용 효과]\n\n턴 시작 시 [Charge] 횟수와 특수 충전(위력 고정)의 합이 10 이상인 경우 발동. \n\n[Charge] 횟수 또는 특수 충전(위력 고정)을 획득하거나 소모하는 스킬 3의 더하기 코인 위력 +1.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(4/코인 수). (최소 1, 소수점 버림)\n\n해당 스킬의 기본 위력이 5 미만일 경우 피해량 +25%, 기본 위력이 5 이상일 경우 더하기 코인 위력 추가로 +1.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(4/코인 수). (최소 1, 소수점 버림)\n\n※ 위력과 횟수를 함께 보유한 특수 충전은 충전 횟수로 계산됨
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9135].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nActivates when the unit has 10+ ([Charge] Count + 'Unique Charge'(fixed Potency)) at Turn Start.\n\nPlus Coin Power +1 to Skill 3 that gains or consumes [Charge] Count or 'Unique Charge'(fixed Potency).\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nIf the said Skill has less than 5 Base Power, deal +25% damage; if it has 5+ Base Power, gain an additional Plus Coin Power +1.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\n※ For 'Unique Charge' that has both Potency and Count, its Count will be used for above calculations
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nDziała, gdy na początku tury suma licznika efektu [Charge] i specjalnego Ładunku (o stałej mocy) to min. 10.\n\nUmiejętność 3 zyskująca lub zużywająca licznik efektu [Charge] albo specjalny Ładunek (o stałej mocy): moc monet dodatnich +1.\n- Dla monet ujemnych zamiast tego moc bazowa +(4/liczba monet). (min. 1, z zaokrągleniem w dół)\n\nJeśli moc bazowa tej umiejętności jest niższa niż 5, obrażenia +25%, a jeśli wynosi 5 lub więcej, moc monet dodatnich rośnie o dodatkowe 1.\n- Dla monet ujemnych zamiast tego moc bazowa +(4/liczba monet). (min. 1, z zaokrągleniem w dół)\n\n※ Specjalny Ładunek z mocą i licznikiem liczy się wg licznika
283. [Dar E.G.O [9135] — opis skrócony] [Charge] 횟수 또는 특수 충전을 소모하는 스킬 3의 코인/기본 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9135].simpleDesc[abilityID=9135].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Skill 3 that consumes [Charge] Count or 'Unique Charge' gain Coin/Base Power
   PL: Większa moc monet/bazowa Umiejętności 3 zużywającej licznik efektu [Charge] lub spec. Ładunek
284. [Dar E.G.O [9135] — opis skrócony] 피해량 +25% 혹은 코인/기본 위력 추가로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9135].simpleDesc[abilityID=91351].simpleDesc
   limit: do 120 znaków
   EN: Deal +25% damage or gain additional Coin/Base Power
   PL: Obrażenia +25% albo dodatkowy wzrost mocy monet/bazowej
285. [Dar E.G.O [9136] — nazwa] 마찰 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9136].name
   limit: do 40 znaków
   EN: Fragment of Friction
   PL: Okruch tarcia
286. [Dar E.G.O [9136] — opis] [Charge] 횟수 또는 특수 충전(위력 고정)을 획득하거나 소모하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (질투 E.G.O 자원 +나머지 E.G.O 자원/3)만큼 최종 위력이 증가, 피해량 +50%\n\n질투 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Charge] 횟수를 추가로 획득(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(보유한 [Charge] 횟수와 특수 충전(위력 고정)의 합x5)% (최대 200%).※ 위력과 횟수를 함께 보유한 특수 충전은 충전 횟수로 계산됨
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9136].desc
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n, [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Activates when using E.G.O Awakening Skills that gain or consume [Charge] Count or 'Unique Charge'(fixed Potency).\n\nGain Final Power equal to (Envy E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nEnvy E.G.O Skills: gain additional [Charge] Count Before Attack(ZAYIN gains +2 Count, TETH gains +3 Count, HE gains +4 Count, and so on), and deal +(([Charge] Count on self + 'Unique Charge'(fixed Potency)) x 5)% damage. (200% max)\n\n※ For 'Unique Charge' that has both Potency and Count, its Count will be used for above calculations
   PL: Aktywuje się przy użyciu umiejętności E.G.O zyskującej lub zużywającej licznik efektu [Charge] albo specjalny Ładunek (o stałej mocy)\n\nMoc końcowa rośnie o (zużywane zasoby E.G.O typu Zazdrość + pozostałe zasoby E.G.O/3), obrażenia +50%\n\nDla umiejętności E.G.O typu Zazdrość efekt jest wzmocniony: przed atakiem zyskuje dodatkowo licznik efektu [Charge] (dla ZAYIN 2, +1 za każdą wyższą rangę), a obrażenia +(suma licznika efektu [Charge] i spec. Ładunku (o stałej mocy) x 5)% (maks. 200%).※ Specjalny Ładunek z mocą i licznikiem liczy się wg licznika
287. [Dar E.G.O [9136] — opis skrócony] 소모하는 (질투 E.G.O 자원 +나머지 E.G.O 자원/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9136].simpleDesc[abilityID=9136].simpleDesc
   limit: do 150 znaków
   EN: Gain Final Power equal to (Envy E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Moc końcowa rośnie o (zasoby E.G.O Zazdrości + pozostałe/3), większe obrażenia
288. [Dar E.G.O [9136] — opis skrócony] [Charge] 횟수를 추가로 획득(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(보유한 [Charge] 횟수x5)%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9136].simpleDesc[abilityID=91361].simpleDesc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Gain additional [Charge] Count (ZAYIN gains +2 Count, TETH gains +3 Count, HE gains +4 Count, and so on), and deal +([Charge] Count on self x 5)% damage.
   PL: Dodatkowy licznik efektu [Charge] (ZAYIN 2, +1 za wyższą rangę) i obrażenia +(licznik efektu [Charge] x 5)%.
289. [Dar E.G.O [9137] — nazwa] 수술용 메스
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9137].name
   limit: do 40 znaków
   EN: Scalpel
   PL: Skalpel chirurgiczny
290. [Dar E.G.O [9137] — opis] [편성 4번 인격 전용 효과]\n\n턴 종료 시, 참격 공격 스킬을 보유한 인격이 보유한 참격 공격 스킬의 수만큼 (동일한 스킬은 하나로 계산되며, E.G.O 스킬과 반격은 제외) 다음 턴에 [Agility]을 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9137].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: [Effects apply only to the #4 Deployed Identity]\n\nTurn End: Identity with Slash Attack Skills gain (# of Slash Attack Skills they have) [Agility] next turn. (e.g. An Identity with S1 Slash, S2 Slash, and S3 Slash would gain 3 [Agility] next turn. E.G.O Skills and Counters don't count)
   PL: [Efekt tylko dla Tożsamości z 4. miejsca]\n\nNa koniec tury Tożsamości z umiejętnością ataku typu Cięcie zyskują na następną turę efekt [Agility] o wartości równej liczbie ich umiejętności ataku typu Cięcie (identyczne umiejętności liczą się jako jedna; bez E.G.O i Kontr).
291. [Dar E.G.O [9137] — opis skrócony] 다음 턴에 [Agility]을 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9137].simpleDesc[abilityID=9137].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: Gain [Agility] next turn
   PL: Zyskuje na następną turę: [Agility]
292. [Dar E.G.O [19137] — nazwa] 수술용 메스+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19137].name
   limit: do 40 znaków
   EN: Scalpel+
   PL: Skalpel chirurgiczny+
293. [Dar E.G.O [19137] — opis] [편성 4번 인격 전용 효과]\n\n턴 종료 시, 참격 공격 스킬을 보유한 인격이 (보유한 참격 공격 스킬의 수<style="upgradeHighlight">+1</style>)만큼 (동일한 스킬은 하나로 계산되며, E.G.O 스킬과 반격은 제외) 다음 턴에 [Agility]을 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19137].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: [Effects apply only to the #4 Deployed Identity]\n\nTurn End: Identity with Slash Attack Skills gain (<style="upgradeHighlight">1 +</style> # of Slash Attack Skills they have) [Agility] next turn. (e.g. An Identity with S1 Slash, S2 Slash, and S3 Slash would gain 4 [Agility] next turn. E.G.O Skills and Counters don't count)
   PL: [Efekt tylko dla Tożsamości z 4. miejsca]\n\nNa koniec tury Tożsamości z umiejętnością ataku typu Cięcie zyskują na następną turę efekt [Agility] o wartości równej (liczba ich umiejętności ataku typu Cięcie<style="upgradeHighlight">+1</style>) (identyczne umiejętności liczą się jako jedna; bez E.G.O i Kontr).
294. [Dar E.G.O [19137] — opis skrócony] 다음 턴에 [Agility]을 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19137].simpleDesc[abilityID=19137].simpleDesc
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Dar E.G.O [29137] — nazwa] 수술용 메스++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29137].name
   limit: do 40 znaków
   EN: Scalpel++
   PL: Skalpel chirurgiczny++
296. [Dar E.G.O [29137] — opis] [편성 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n턴 종료 시, 참격 공격 스킬을 보유한 인격이 (보유한 참격 공격 스킬의 수+1)만큼 (동일한 스킬은 하나로 계산되며, E.G.O 스킬과 반격은 제외) 다음 턴에 [Agility]을 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29137].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: [Effects apply only to the #4<style="upgradeHighlight">, #5</style> Deployed Identities]\n\nTurn End: Identity with Slash Attack Skills gain (1 + # of Slash Attack Skills they have) [Agility] next turn. (e.g. An Identity with S1 Slash, S2 Slash, and S3 Slash would gain 4 [Agility] next turn. E.G.O Skills and Counters don't count)
   PL: [Efekt tylko dla Tożsamości z 4. i <style="upgradeHighlight">5.</style> miejsca]\n\nNa koniec tury Tożsamości z umiejętnością ataku typu Cięcie zyskują na następną turę efekt [Agility] o wartości równej (liczba ich umiejętności ataku typu Cięcie+1) (identyczne umiejętności liczą się jako jedna; bez E.G.O i Kontr).
297. [Dar E.G.O [29137] — opis skrócony] 다음 턴에 [Agility]을 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29137].simpleDesc[abilityID=29137].simpleDesc
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [Dar E.G.O [9138] — nazwa] 위장된 화평
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9138].name
   limit: do 40 znaków
   EN: Deceptive Accord
   PL: Pozorny pokój
299. [Dar E.G.O [9138] — opis] [편성 5번 인격 전용 효과]\n\n공격 대상인 적과의 속도 차이가 3 이상인 경우, 참격 스킬 피해량 +15%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9138].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Effects apply only to #5 Deployed Identity]\n\nIf there is a 3+ Speed difference between this unit and the enemy targeted by this unit, deal +15% damage with Slash Skills.
   PL: [Efekt tylko dla Tożsamości z 5. miejsca]\n\nJeśli różnica szybkości z atakowanym wrogiem wynosi co najmniej 3, obrażenia umiejętności typu Cięcie +15%.
300. [Dar E.G.O [9138] — opis skrócony] 참격 스킬 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9138].simpleDesc[abilityID=9138].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills deal +15% damage
   PL: Obrażenia umiejętności typu Cięcie +15%
301. [Dar E.G.O [19138] — nazwa] 위장된 화평+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19138].name
   limit: do 40 znaków
   EN: Deceptive Accord+
   PL: Pozorny pokój+
302. [Dar E.G.O [19138] — opis] [편성 5번 인격 전용 효과]\n\n공격 대상인 적과의 속도 차이가 3 이상인 경우, 참격 스킬 피해량 +<style="upgradeHighlight">20</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19138].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to #5 Deployed Identity]\n\nIf there is a 3+ Speed difference between this unit and the enemy targeted by this unit, deal <style="upgradeHighlight">+20%</style> damage with Slash Skills.
   PL: [Efekt tylko dla Tożsamości z 5. miejsca]\n\nJeśli różnica szybkości z atakowanym wrogiem wynosi co najmniej 3, obrażenia umiejętności typu Cięcie +<style="upgradeHighlight">20</style>%.
303. [Dar E.G.O [19138] — opis skrócony] 참격 스킬 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19138].simpleDesc[abilityID=19138].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills deal +20% damage
   PL: Obrażenia umiejętności typu Cięcie +20%
304. [Dar E.G.O [29138] — nazwa] 위장된 화평++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29138].name
   limit: do 40 znaków
   EN: Deceptive Accord++
   PL: Pozorny pokój++
305. [Dar E.G.O [29138] — opis] [편성 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n공격 대상인 적과의 속도 차이가 <style="upgradeHighlight">2</style> 이상인 경우, 참격 스킬 피해량 +20%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29138].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to #5 <style="upgradeHighlight">and #6</style> Deployed Identities]\n\nIf there is a <style="upgradeHighlight">2+</style> Speed difference between this unit and the enemy targeted by this unit, deal +20% damage with Slash Skills.
   PL: [Efekt tylko dla Tożsamości z 5. i <style="upgradeHighlight">6.</style> miejsca]\n\nJeśli różnica szybkości z atakowanym wrogiem wynosi co najmniej <style="upgradeHighlight">2</style>, obrażenia umiejętności typu Cięcie +20%.
306. [Dar E.G.O [29138] — opis skrócony] 참격 스킬 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29138].simpleDesc[abilityID=29138].simpleDesc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Dar E.G.O [9139] — nazwa] 재단용 가위
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9139].name
   limit: do 40 znaków
   EN: Tailor's Scissors
   PL: Nożyce krawieckie
308. [Dar E.G.O [9139] — opis] [편성 6번 인격 전용 효과]\n\n코인 수가 2 이하인 참격 스킬(E.G.O 스킬 제외)의 합 위력 +1, 피해량 +10%.\n\n단일 코인 스킬인 경우, 효과가 강화되어 합 위력 +1, 피해량 +20%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9139].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Effects apply only to #6 Deployed Identity]\n\nSlash Skills(except E.G.O Skills) with 2- Coins gain Clash Power +1 and deal +10% damage.\n\nSingle-Coin Skills gain Clash Power +1 and deal +20% damage instead.
   PL: [Efekt tylko dla Tożsamości z 6. miejsca]\n\nUmiejętności typu Cięcie z najwyżej 2 monetami (bez E.G.O): siła starcia +1, obrażenia +10%.\n\nPrzy 1 monecie efekt jest wzmocniony: siła starcia +1, obrażenia +20%.
309. [Dar E.G.O [9139] — opis skrócony] 참격 스킬의 합 위력 +1, 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9139].simpleDesc[abilityID=9139].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills gain Clash Power +1 and deal +10% damage
   PL: Siła starcia umiejętności typu Cięcie +1, obrażenia +10%
310. [Dar E.G.O [9139] — opis skrócony] 참격 스킬의 합 위력 +1, 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9139].simpleDesc[abilityID=91391].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills gain Clash Power +1 and deal +20% damage
   PL: Siła starcia umiejętności typu Cięcie +1, obrażenia +20%
311. [Dar E.G.O [19139] — nazwa] 재단용 가위+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19139].name
   limit: do 40 znaków
   EN: Tailor's Scissors+
   PL: Nożyce krawieckie+
312. [Dar E.G.O [19139] — opis] [편성 <style="upgradeHighlight">4번,</style> 6번 인격 전용 효과]\n\n코인 수가 2 이하인 참격 스킬(E.G.O 스킬 제외)의 합 위력 +1, 피해량 +<style="upgradeHighlight">15</style>%.\n\n단일 코인 스킬인 경우, 효과가 강화되어 합 위력 +1, 피해량 +<style="upgradeHighlight">25</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19139].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to <style="upgradeHighlight">#4</style>, #6 Deployed Identities]\n\nSlash Skills(except E.G.O Skills) with 2- Coins gain Clash Power +1 <style="upgradeHighlight">and deal +15% damage</style>.\n\nSingle-Coin Skills gain Clash Power +1 and deal <style="upgradeHighlight">+25%</style> damage instead.
   PL: [Tylko Tożsamości z <style="upgradeHighlight">4.</style> i 6. miejsca]\n\nAtaki typu Cięcie z maks. 2 monetami (bez E.G.O): siła starcia +1, obrażenia +<style="upgradeHighlight">15</style>%.\n\nPrzy 1 monecie: siła starcia +1, obrażenia +<style="upgradeHighlight">25</style>%.
313. [Dar E.G.O [19139] — opis skrócony] 참격 스킬의 합 위력 +1, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19139].simpleDesc[abilityID=19139].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills gain Clash Power +1 and deal +15% damage
   PL: Siła starcia umiejętności typu Cięcie +1, obrażenia +15%
314. [Dar E.G.O [19139] — opis skrócony] 참격 스킬의 합 위력 +1, 피해량 +25%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19139].simpleDesc[abilityID=191391].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills gain Clash Power +1 and deal +25% damage
   PL: Siła starcia umiejętności typu Cięcie +1, obrażenia +25%
315. [Dar E.G.O [29139] — nazwa] 재단용 가위++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29139].name
   limit: do 40 znaków
   EN: Tailor's Scissors++
   PL: Nożyce krawieckie++
316. [Dar E.G.O [29139] — opis] [편성 4번, 6번 인격 전용 효과]\n\n코인 수가 2 이하인 참격 스킬(E.G.O 스킬 제외)의 합 위력 +1, 피해량 +<style="upgradeHighlight">20</style>%.\n\n단일 코인 스킬인 경우, 효과가 강화되어 합 위력 +1, 피해량 +<style="upgradeHighlight">30</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29139].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to #4, #6 Deployed Identities]\n\nSlash Skills(except E.G.O Skills) with 2- Coins gain Clash Power +1 <style="upgradeHighlight">and deal +20% damage</style>.\n\nSingle-Coin Skills gain Clash Power +1 and deal <style="upgradeHighlight">+30%</style> damage instead.
   PL: [Tylko Tożsamości z 4. i 6. miejsca]\n\nAtaki typu Cięcie z maks. 2 monetami (bez E.G.O): siła starcia +1, obrażenia +<style="upgradeHighlight">20</style>%.\n\nPrzy 1 monecie: siła starcia +1, obrażenia +<style="upgradeHighlight">30</style>%.
317. [Dar E.G.O [29139] — opis skrócony] 참격 스킬의 합 위력 +1, 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29139].simpleDesc[abilityID=29139].simpleDesc
   (powtórzenie elementu 310 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Dar E.G.O [29139] — opis skrócony] 참격 스킬의 합 위력 +1, 피해량 +30%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29139].simpleDesc[abilityID=29139#2].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills gain Clash Power +1 and deal +30% damage
   PL: Siła starcia umiejętności typu Cięcie +1, obrażenia +30%
319. [Dar E.G.O [9140] — nazwa] 결의
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9140].name
   limit: do 40 znaków
   EN: Resolution
   PL: Determinacja
320. [Dar E.G.O [9140] — opis] 참격 스킬을 2개 이상 보유한 모든 아군이 이번 전투 동안 첫 턴에는 합 위력 +2, 두 번째 턴부터는 [Agility] 1 얻고 합 위력 +2.\n\n시 협회 소속 인격이 유지 또는 회복 가능한 최대 체력의 상한선이 75%로 고정되는 대신 받는 피해량과 자신이 받는 회복량이 50% 감소 (전투 진입 시 발동, E.G.O 기프트로 인한 회복 제외).\n\n시 협회 소속 인격이라면 매 턴 시작시마다 참격 위력 증가 1, 참격 피해량 증가 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9140].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: All allies with 2 or more Slash Skills: for this Encounter, gain Clash Power +2 on the first turn, and gain 1 [Agility] & Clash Power +2 starting from the second turn.\n\nShi Assoc. Identities' HP gets capped to 75% of Max HP. In return, take 50% less damage and receive 50% reduced heal. (activates immediately upon entering an Encounter; except healing from E.G.O Gifts)\n\nShi Assoc. Identities gain 1 Slash Power Up and 1 Slash DMG Up at every Turn Start.
   PL: Sojusznicy z co najmniej 2 umiejętnościami typu Cięcie w tej walce: w 1. turze siła starcia +2, od 2. tury zyskują [Agility] 1 i siłę starcia +2.\n\nTożsamości Stowarzyszenia Shi: limit maks. HP, które mogą utrzymać lub odzyskać, to 75%, za to otrzymywane obrażenia i leczenie są mniejsze o 50% (aktywuje się na wejściu w walkę; bez leczenia z E.G.O Giftów).\n\nTożsamości Stowarzyszenia Shi na początku każdej tury zyskują: Wzrost Mocy Cięcia 1, Wzrost Obrażeń od Cięcia 1.
321. [Dar E.G.O [9140] — opis skrócony] 참격 스킬을 2개 이상 보유한 모든 아군 합 위력 상승
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9140].simpleDesc[abilityID=9140].simpleDesc
   limit: do 120 znaków
   EN: All allies with 2 or more Slash Skills gain Clash Power
   PL: Większa siła starcia sojuszników z min. 2 umiejętnościami typu Cięcie
322. [Dar E.G.O [9140] — opis skrócony] 최대 체력의 상한선이 75%로 고정되는 대신 받는 피해량과 회복량 50% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9140].simpleDesc[abilityID=91401].simpleDesc
   limit: do 130 znaków
   EN: HP gets capped to 75% of Max HP. In return, take 50% less damage and receive 50% reduced heal.
   PL: Limit maks. HP 75%, za to otrzymywane obrażenia i leczenie -50%
323. [Dar E.G.O [19140] — nazwa] 결의+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19140].name
   limit: do 40 znaków
   EN: Resolution+
   PL: Determinacja+
324. [Dar E.G.O [19140] — opis] 참격 스킬을 2개 이상 보유한 모든 아군이 이번 전투 동안 첫 턴에는 합 위력 +2, 두 번째 턴부터는 [Agility] <style="upgradeHighlight">2</style> 얻고 합 위력 +2.\n\n시 협회 소속 인격이 유지 또는 회복 가능한 최대 체력의 상한선이 <style="upgradeHighlight">50%</style>로 고정되는 대신 받는 피해량과 자신이 받는 회복량이 <style="upgradeHighlight">75%</style> 감소 (전투 진입 시 발동, E.G.O 기프트로 인한 회복 제외).\n\n시 협회 소속 인격이라면 매 턴 시작시마다 참격 위력 증가 1, 참격 피해량 증가 <style="upgradeHighlight">2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19140].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: All allies with 2 or more Slash Skills: for this Encounter, gain Clash Power +2 on the first turn, and gain <style="upgradeHighlight">2</style> [Agility] & Clash Power +2 starting from the second turn.\n\nShi Assoc. Identities' HP gets capped to <style="upgradeHighlight">50</style>% of Max HP. In return, take <style="upgradeHighlight">75</style>% less damage and receive <style="upgradeHighlight">75</style>% reduced heal. (activates immediately upon entering an Encounter; except healing from E.G.O Gifts)\n\nShi Assoc. Identities gain 1 Slash Power Up and <style="upgradeHighlight">2</style> Slash DMG Up at every Turn Start.
   PL: Sojusznicy z min. 2 umiejętnościami typu Cięcie w tej walce: w 1. turze siła starcia +2, od 2. tury zyskują [Agility] <style="upgradeHighlight">2</style> i siłę starcia +2.\n\nTożsamości Stow. Shi: limit utrzymywanego/odzyskiwanego HP to <style="upgradeHighlight">50%</style>, za to otrzymywane obrażenia i leczenie są mniejsze o <style="upgradeHighlight">75%</style> (od wejścia w walkę; nie dotyczy leczenia z E.G.O Giftów).\n\nTożsamości Stow. Shi na początku każdej tury zyskują: Wzrost Mocy Cięcia 1, Wzrost Obrażeń od Cięcia <style="upgradeHighlight">2</style>.
325. [Dar E.G.O [19140] — opis skrócony] 참격 스킬을 2개 이상 보유한 모든 아군 합 위력 상승
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19140].simpleDesc[abilityID=19140].simpleDesc
   (powtórzenie elementu 321 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Dar E.G.O [19140] — opis skrócony] 최대 체력의 상한선이 50%로 고정되는 대신 받는 피해량과 회복량 75% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19140].simpleDesc[abilityID=191401].simpleDesc
   limit: do 130 znaków
   EN: HP gets capped to 50% of Max HP. In return, take 75% less damage and receive 75% reduced heal.
   PL: Limit maks. HP 50%, za to otrzymywane obrażenia i leczenie -75%
327. [Dar E.G.O [29140] — nazwa] 결의++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29140].name
   limit: do 40 znaków
   EN: Resolution++
   PL: Determinacja++
328. [Dar E.G.O [29140] — opis] 참격 스킬을 2개 이상 보유한 모든 아군이 이번 전투 동안 첫 턴에는 합 위력 +2, 두 번째 턴부터는 [Agility] 2 얻고 <style="upgradeHighlight">최종 위력 +1\n- 해당 인격의 속도가 7 이상이면, 해당 인격의 참격 스킬의 피해량 +10%</style>.\n\n시 협회 소속 인격이 유지 또는 회복 가능한 최대 체력의 상한선이 <style="upgradeHighlight">49%</style>로 고정되는 대신 받는 피해량과 자신이 받는 회복량이 75% 감소 (전투 진입 시 발동, E.G.O 기프트로 인한 회복 제외).\n\n시 협회 소속 인격이라면 매 턴 시작시마다 참격 위력 증가 1, 참격 피해량 증가 <style="upgradeHighlight">3</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29140].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: All allies with 2 or more Slash Skills: for this Encounter, gain Clash Power +2 on the first turn, and gain 2 [Agility] <style="upgradeHighlight">and Final Power +1</style> starting from the second turn.\n<style="upgradeHighlight">- If the affected Identity is at 7+ Speed, the said Identity's Slash Skills deal +10% damage</style>\n\nShi Assoc. Identities' HP gets capped to <style="upgradeHighlight">49</style>% of Max HP. In return, take <style="upgradeHighlight">75</style>% less damage and receive <style="upgradeHighlight">75</style>% reduced heal. (activates immediately upon entering an Encounter; except healing from E.G.O Gifts)\n\nShi Assoc. Identities gain 1 Slash Power Up and <style="upgradeHighlight">3</style> Slash DMG Up at every Turn Start.
   PL: Sojusznicy z co najmniej 2 umiejętnościami typu Cięcie w tej walce: w 1. turze siła starcia +2, od 2. tury zyskują [Agility] 2 oraz <style="upgradeHighlight">moc końcowa +1\n- Przy szybkości 7 lub wyższej obrażenia ich umiejętności typu Cięcie +10%</style>.\n\nTożsamości Stowarzyszenia Shi: limit maks. HP, które mogą utrzymać lub odzyskać, to <style="upgradeHighlight">49%</style>, za to otrzymywane obrażenia i leczenie są mniejsze o 75% (aktywuje się na wejściu w walkę; bez leczenia z E.G.O Giftów).\n\nTożsamości Stowarzyszenia Shi na początku każdej tury zyskują: Wzrost Mocy Cięcia 1, Wzrost Obrażeń od Cięcia <style="upgradeHighlight">3</style>.
329. [Dar E.G.O [29140] — opis skrócony] 참격 스킬을 2개 이상 보유한 모든 아군 합 위력 상승
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29140].simpleDesc[abilityID=29140].simpleDesc
   (powtórzenie elementu 321 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Dar E.G.O [29140] — opis skrócony] 최대 체력의 상한선이 49%로 고정되는 대신 받는 피해량과 회복량 75% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29140].simpleDesc[abilityID=291401].simpleDesc
   limit: do 130 znaków
   EN: HP gets capped to 49% of Max HP. In return, take 75% less damage and receive 75% reduced heal.
   PL: Limit maks. HP 49%, za to otrzymywane obrażenia i leczenie -75%
331. [Dar E.G.O [9141] — nazwa] 선고의 순간
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9141].name
   limit: do 40 znaków
   EN: Moment of Sentencing
   PL: Chwila wyroku
332. [Dar E.G.O [9141] — opis] [편성 3번, 4번 인격 전용 효과]\n\n일방 공격 시, 참격 스킬의 피해량 +10%\n\n합 승리 시, 참격 스킬의 피해량 +(40/남은 코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9141].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Effects apply only to #3, #4 Deployed Identities]\n\nUnopposed Slash Skills deal +10% damage\n\nClash Win: Slash Skills deal +(40/# of remaining Coins)% damage
   PL: [Efekt tylko dla Tożsamości z 3. i 4. miejsca]\n\nPrzy ataku jednostronnym obrażenia umiejętności typu Cięcie +10%\n\nPo wygranym starciu obrażenia umiejętności typu Cięcie +(40/pozostałe monety)%
333. [Dar E.G.O [9141] — opis skrócony] 참격 스킬의 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9141].simpleDesc[abilityID=9141].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills deal +10% damage
   PL: Obrażenia umiejętności typu Cięcie +10%
334. [Dar E.G.O [9141] — opis skrócony] 참격 스킬의 피해량 +(40/남은 코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9141].simpleDesc[abilityID=91411].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills deal +(40/# of remaining Coins)% damage
   PL: Obrażenia umiejętności typu Cięcie +(40/pozostałe monety)%
335. [Dar E.G.O [19141] — nazwa] 선고의 순간+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19141].name
   limit: do 40 znaków
   EN: Moment of Sentencing+
   PL: Chwila wyroku+
336. [Dar E.G.O [19141] — opis] [편성 3번, 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n일방 공격 시, 참격 스킬의 피해량 +10%\n\n합 승리 시, 참격 스킬의 피해량 +(40/남은 코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19141].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to #3, #4, and <style="upgradeHighlight">#5</style> Deployed Identities]\n\nUnopposed Slash Skills deal +10% damage\n\nClash Win: Slash Skills deal +(40/# of remaining Coins)% damage
   PL: [Tylko Tożsamości z 3., 4. i <style="upgradeHighlight">5.</style> miejsca]\n\nAtak jednostronny: obrażenia typu Cięcie +10%\n\nWygrane starcie: obrażenia typu Cięcie +(40/pozostałe monety)%
337. [Dar E.G.O [19141] — opis skrócony] 참격 스킬의 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19141].simpleDesc[abilityID=19141].simpleDesc
   (powtórzenie elementu 333 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
338. [Dar E.G.O [19141] — opis skrócony] 참격 스킬의 피해량 +(40/남은 코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19141].simpleDesc[abilityID=191411].simpleDesc
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Dar E.G.O [29141] — nazwa] 선고의 순간++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29141].name
   limit: do 40 znaków
   EN: Moment of Sentencing++
   PL: Chwila wyroku++
340. [Dar E.G.O [29141] — opis] [편성 3번, 4번, 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n일방 공격 시, 참격 스킬의 피해량 +<style="upgradeHighlight">12.5</style>%\n\n합 승리 시, 참격 스킬의 피해량 +(<style="upgradeHighlight">50</style>/남은 코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29141].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to #3, #4, #5, and <style="upgradeHighlight">#6</style> Deployed Identities]\n\nUnopposed Slash Skills deal <style="upgradeHighlight">+12.5%</style> damage\n\nClash Win: Slash Skills deal +(<style="upgradeHighlight">50</style>/# of remaining Coins)% damage
   PL: [Tylko Tożs. 3., 4., 5. i <style="upgradeHighlight">6.</style>]\n\nAtak jednostronny: obrażenia typu Cięcie +<style="upgradeHighlight">12,5</style>%\n\nWygrane starcie: obrażenia typu Cięcie +(<style="upgradeHighlight">50</style>/pozostałe monety)%
341. [Dar E.G.O [29141] — opis skrócony] 참격 스킬의 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29141].simpleDesc[abilityID=29141].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills deal +12.5% damage
   PL: Obrażenia umiejętności typu Cięcie +12,5%
342. [Dar E.G.O [29141] — opis skrócony] 참격 스킬의 피해량 +(50/남은 코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29141].simpleDesc[abilityID=291411].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills deal +(50/# of remaining Coins)% damage
   PL: Obrażenia umiejętności typu Cięcie +(50/pozostałe monety)%
343. [Dar E.G.O [9142] — nazwa] 잘려나간 기억
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9142].name
   limit: do 40 znaków
   EN: Sundered Memory
   PL: Odcięte wspomnienie
344. [Dar E.G.O [9142] — opis] [편성 1번, 2번 인격 전용 효과]\n\n참격 공격 스킬의 기본 위력 +2, 더하기 코인 위력 +1, 빼기 코인 위력 -1 (E.G.O 스킬 포함).\n\n참격 공격 스킬을 사용하여 합 승리 시 피해량 +30%. 해당 스킬로 적중 시 자신의 잃은 체력 5%당 피해량 +5% (최대 20%) (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9142].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Effects apply only to #1 and #2 Deployed Identities]\n\nSlash Attack Skills(including E.G.O Skills) gain Base Power +2, Plus Coin Power +1, and Minus Coin Power -1\n\nOn Clash Win with a Slash Attack Skill(except E.G.O Skills), deal +30% damage with that Skill; On Hit with that Skill, deal +5% damage for every 5% missing HP on self (max 20%)
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nUmiejętności ataku typu Cięcie: moc bazowa +2, moc monet dodatnich +1, moc monet ujemnych -1 (także E.G.O).\n\nPo wygraniu starcia umiejętnością ataku typu Cięcie obrażenia +30%. Przy trafieniu nią obrażenia +5% za każde 5% utraconego własnego HP (maks. 20%) (bez E.G.O).
345. [Dar E.G.O [9142] — opis skrócony] 참격 스킬 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9142].simpleDesc[abilityID=9142].simpleDesc
   limit: do 120 znaków
   EN: Slash Skill Power Up
   PL: Większa moc umiejętności typu Cięcie
346. [Dar E.G.O [9142] — opis skrócony] 참격 스킬 피해량 증가, 잃은 체력 비례 피해량 추가 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9142].simpleDesc[abilityID=91421].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills deal more damage; deal more damage based on missing HP
   PL: Większe obrażenia typu Cięcie, dodatkowo za utracone HP
347. [Dar E.G.O [9143] — nazwa] 목공용 대못
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9143].name
   limit: do 40 znaków
   EN: Carpenter's Nail
   PL: Ciesielski gwóźdź
348. [Dar E.G.O [9143] — opis] [편성 4번 인격 전용 효과]\n\n관통 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [PenetrateDamageUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9143].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [PenetrateDamageUp]
   znaczenie tagów: [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [Effects apply only to #4 Deployed Identity]\n\nIf this unit has 2+ Pierce Attack Skills, gain 1 [PenetrateDamageUp] at Turn Start.
   PL: [Efekt tylko dla Tożsamości z 4. miejsca]\n\nPrzy co najmniej 2 umiejętnościach ataku typu Przebicie na początku tury zyskuje: [PenetrateDamageUp] 1.
349. [Dar E.G.O [9143] — opis skrócony] [PenetrateDamageUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9143].simpleDesc[abilityID=9143].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PenetrateDamageUp]
   znaczenie tagów: [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: Gain 1 [PenetrateDamageUp]
   PL: Zyskuje: [PenetrateDamageUp] 1
350. [Dar E.G.O [19143] — nazwa] 목공용 대못+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19143].name
   limit: do 40 znaków
   EN: Carpenter's Nail+
   PL: Ciesielski gwóźdź+
351. [Dar E.G.O [19143] — opis] [편성 4번 인격 전용 효과]\n\n관통 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [PenetrateDamageUp] <style="upgradeHighlight">2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19143].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [PenetrateDamageUp]
   znaczenie tagów: [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [Effects apply only to the #4 Deployed Identity]\n\nIf this unit has 2+ Pierce Attack Skills, gain <style="upgradeHighlight">2</style> [PenetrateDamageUp] at Turn Start.
   PL: [Efekt tylko dla Tożsamości z 4. miejsca]\n\nPrzy co najmniej 2 umiejętnościach ataku typu Przebicie na początku tury zyskuje: [PenetrateDamageUp] <style="upgradeHighlight">2</style>.
352. [Dar E.G.O [19143] — opis skrócony] [PenetrateDamageUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19143].simpleDesc[abilityID=19143].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PenetrateDamageUp]
   znaczenie tagów: [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: Gain 2 [PenetrateDamageUp]
   PL: Zyskuje: [PenetrateDamageUp] 2
353. [Dar E.G.O [29143] — nazwa] 목공용 대못++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29143].name
   limit: do 40 znaków
   EN: Carpenter's Nail++
   PL: Ciesielski gwóźdź++
354. [Dar E.G.O [29143] — opis] [편성 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n관통 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [PenetrateDamageUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29143].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [PenetrateDamageUp]
   znaczenie tagów: [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [Effects apply only to #4, <style="upgradeHighlight">#5</style> Deployed Identities]\n\nIf this unit has 2+ Pierce Attack Skills, gain 2 [PenetrateDamageUp] at Turn Start.
   PL: [Efekt tylko dla Tożsamości z 4. i <style="upgradeHighlight">5.</style> miejsca]\n\nPrzy co najmniej 2 umiejętnościach ataku typu Przebicie na początku tury zyskuje: [PenetrateDamageUp] 2.
355. [Dar E.G.O [29143] — opis skrócony] [PenetrateDamageUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29143].simpleDesc[abilityID=29143].simpleDesc
   (powtórzenie elementu 352 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Dar E.G.O [9144] — nazwa] 축복이었던
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9144].name
   limit: do 40 znaków
   EN: Once, A Blessing
   PL: Niegdysiejsze błogosławieństwo
357. [Dar E.G.O [9144] — opis] [편성 6번 인격 전용 효과]\n\n관통 스킬을 사용하여 적에게 적중 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] 1 얻음 (턴 당 1회).\n\n해당 스킬로 적 처치 시, 다음 턴에 [Agility] 1 추가로 얻음 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9144].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n, [Agility], [PenetrateDamageUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [Effects apply only to #6 Deployed Identity]\n\nWhen hitting an enemy with a Pierce Skill, gain 1 [Agility] and 1 [PenetrateDamageUp] next turn. (once per turn)\n\nWhen defeating an enemy with the said Skill, gain 1 additional [Agility] next turn. (once per turn)
   PL: [Efekt tylko dla Tożsamości z 6. miejsca]\n\nPo trafieniu wroga umiejętnością typu Przebicie zyskuje na następną turę: [Agility] 1, [PenetrateDamageUp] 1 (1 raz na turę).\n\nPo zabiciu wroga tą umiejętnością zyskuje na następną turę dodatkowo: [Agility] 1 (1 raz na turę).
358. [Dar E.G.O [9144] — opis skrócony] 다음 턴에 [Agility] , [PenetrateDamageUp] 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9144].simpleDesc[abilityID=9144].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility], [PenetrateDamageUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: Gain [Agility] and [PenetrateDamageUp] next turn
   PL: Zyskuje na następną turę: [Agility], [PenetrateDamageUp]
359. [Dar E.G.O [19144] — nazwa] 축복이었던+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19144].name
   limit: do 40 znaków
   EN: Once, A Blessing+
   PL: Niegdysiejsze błogosławieństwo+
360. [Dar E.G.O [19144] — opis] [편성 <style="upgradeHighlight">5번</style>, 6번 인격 전용 효과]\n\n관통 스킬을 사용하여 적에게 적중 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] 1 얻음 (인격 별로 턴 당 1회).\n\n해당 스킬로 적 처치 시, 다음 턴에 [Agility] 1, <style="upgradeHighlight">[PenetrateDamageUp] 1</style> 추가로 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19144].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Agility], [PenetrateDamageUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [Effects apply only to <style="upgradeHighlight">#5</style>, #6 Deployed Identities]\n\nWhen hitting an enemy with a Pierce Skill, gain 1 [Agility] and 1 [PenetrateDamageUp] next turn (once per turn for each Identity).\n\nWhen defeating an enemy with the said Skill, gain 1 additional [Agility] and <style="upgradeHighlight">1 additional [PenetrateDamageUp]</style> next turn (once per turn for each Identity).
   PL: [Efekt tylko dla Tożsamości z <style="upgradeHighlight">5.</style> i 6. miejsca]\n\nPo trafieniu wroga umiejętnością typu Przebicie zyskuje na następną turę: [Agility] 1, [PenetrateDamageUp] 1 (1 raz na turę na Tożsamość).\n\nPo zabiciu wroga tą umiejętnością zyskuje na następną turę dodatkowo: [Agility] 1, <style="upgradeHighlight">[PenetrateDamageUp] 1</style> (1 raz na turę na Tożsamość).
361. [Dar E.G.O [19144] — opis skrócony] 다음 턴에 [Agility] , [PenetrateDamageUp] 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19144].simpleDesc[abilityID=19144].simpleDesc
   (powtórzenie elementu 358 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Dar E.G.O [29144] — nazwa] 축복이었던++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29144].name
   limit: do 40 znaków
   EN: Once, A Blessing++
   PL: Niegdysiejsze błogosławieństwo++
363. [Dar E.G.O [29144] — opis] [편성 5번, 6번 인격 전용 효과]\n\n관통 스킬을 사용하여 적에게 적중 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] 1 얻음 (인격 별로 턴 당 <style="upgradeHighlight">2</style>회).\n\n해당 스킬로 적 처치 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] <style="upgradeHighlight">2</style> 추가로 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29144].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Agility], [PenetrateDamageUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up
   EN: [Effects apply only to #5, #6 Deployed Identities]\n\nWhen hitting an enemy with a Pierce Skill, gain 1 [Agility] and 1 [PenetrateDamageUp] next turn (<style="upgradeHighlight">2</style> times per turn for each Identity).\n\nWhen defeating an enemy with the said Skill, gain 1 additional [Agility] and <style="upgradeHighlight">2</style> additional [PenetrateDamageUp] next turn (once per turn for each Identity).
   PL: [Efekt tylko dla Tożsamości z 5. i 6. miejsca]\n\nPo trafieniu wroga umiejętnością typu Przebicie zyskuje na następną turę: [Agility] 1, [PenetrateDamageUp] 1 (<style="upgradeHighlight">2</style> razy na turę na Tożsamość).\n\nPo zabiciu wroga tą umiejętnością zyskuje na następną turę dodatkowo: [Agility] 1, [PenetrateDamageUp] <style="upgradeHighlight">2</style> (1 raz na turę na Tożsamość).
364. [Dar E.G.O [29144] — opis skrócony] 다음 턴에 [Agility] , [PenetrateDamageUp] 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29144].simpleDesc[abilityID=29144].simpleDesc
   (powtórzenie elementu 358 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Dar E.G.O [9145] — nazwa] 찢어진 밴돌리어
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9145].name
   limit: do 40 znaków
   EN: Torn Bandolier
   PL: Rozdarty bandolier
366. [Dar E.G.O [9145] — opis] 관통 공격 스킬의 합 위력 +1\n\n[Bullet]을 소모하는 스킬의 피해량 +(40/코인 수)%\n\n[Bullet]을 전부 소모하였다면 다음 턴 시작 시, [Bullet] 2 얻음 (인격 별로 전투당 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9145].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Bullet]
   znaczenie tagów: [Bullet] = 탄환 / Ammo
   EN: Pierce Skills gain Clash Power +1\n\nSkills that consume [Bullet] deal +(40/# of Coins)% damage\n\nIf the unit is out of [Bullet], gain 2 [Bullet] at the next Turn Start (once per Encounter per Identity)
   PL: Umiejętności ataku typu Przebicie: siła starcia +1\n\nObrażenia umiejętności z kosztem: [Bullet] +(40/liczba monet)%\n\nPo wyczerpaniu efektu [Bullet] na początku następnej tury zyskuje: [Bullet] 2 (1 raz na walkę na Tożsamość)
367. [Dar E.G.O [9145] — opis skrócony] 관통 공격 스킬의 합 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9145].simpleDesc[abilityID=9145].simpleDesc
   limit: do 120 znaków
   EN: Pierce Skills gain Clash Power +1
   PL: Siła starcia umiejętności typu Przebicie +1
368. [Dar E.G.O [9145] — opis skrócony] 스킬의 피해량 +(40/코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9145].simpleDesc[abilityID=91451].simpleDesc
   limit: do 120 znaków
   EN: Skills deal +(40/# of Coins)% damage
   PL: Obrażenia umiejętności +(40/liczba monet)%
369. [Dar E.G.O [9145] — opis skrócony] 다음 턴 시작 시, [Bullet] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9145].simpleDesc[abilityID=91452].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Bullet]
   znaczenie tagów: [Bullet] = 탄환 / Ammo
   EN: Next Turn Start: gain 2 [Bullet]
   PL: Na początku następnej tury zyskuje: [Bullet] 2
370. [Dar E.G.O [19145] — nazwa] 찢어진 밴돌리어+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].name
   limit: do 40 znaków
   EN: Torn Bandolier+
   PL: Rozdarty bandolier+
371. [Dar E.G.O [19145] — opis] 관통 공격 스킬의 합 위력 +1, <style="upgradeHighlight">피해량 +5%</style>\n\n[Bullet]을 소모하는 스킬의 피해량 +(<style="upgradeHighlight">50</style>/코인 수)%\n\n[Bullet]을 전부 소모하였다면 다음 턴 시작 시, [Bullet] 2 얻음 (인격 별로 전투당 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Bullet]
   znaczenie tagów: [Bullet] = 탄환 / Ammo
   EN: Pierce Skills gain Clash Power +1 <style="upgradeHighlight">and deal +5% damage</style>\n\nSkills that consume [Bullet] deal +(<style="upgradeHighlight">50</style>/# of Coins)% damage\n\nIf the unit is out of [Bullet], gain 2 [Bullet] at the next Turn Start (once per Encounter per Identity)
   PL: Ataki typu Przebicie: siła starcia +1, <style="upgradeHighlight">obrażenia +5%</style>\n\nUmiejętności kosztujące [Bullet]: obrażenia +(<style="upgradeHighlight">50</style>/liczba monet)%\n\nPo wyczerpaniu efektu [Bullet]: na początku następnej tury [Bullet] 2 (1 raz na walkę na Tożsamość)
372. [Dar E.G.O [19145] — opis skrócony] 관통 스킬의 합 위력 +1, 피해량 +5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].simpleDesc[abilityID=19145].simpleDesc
   limit: do 120 znaków
   EN: Pierce Skills gain Clash Power +1 and deal +5% damage
   PL: Umiejętności typu Przebicie: siła starcia +1, obrażenia +5%
373. [Dar E.G.O [19145] — opis skrócony] 스킬의 피해량 +(40/코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].simpleDesc[abilityID=191451].simpleDesc
   (powtórzenie elementu 368 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
374. [Dar E.G.O [19145] — opis skrócony] 다음 턴 시작 시, [Bullet] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].simpleDesc[abilityID=191452].simpleDesc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
375. [Dar E.G.O [29145] — nazwa] 찢어진 밴돌리어++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29145].name
   limit: do 40 znaków
   EN: Torn Bandolier++
   PL: Rozdarty bandolier++
376. [Dar E.G.O [29145] — opis] 관통 공격 스킬의 합 위력 +1, 피해량 +<style="upgradeHighlight">10</style>%\n\n[Bullet]을 소모하는 스킬의 피해량 +(<style="upgradeHighlight">60</style>/코인 수)%\n\n[Bullet]을 전부 소모하였다면 다음 턴 시작 시, [Bullet] 2 얻음 (인격 별로 전투당 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29145].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Bullet]
   znaczenie tagów: [Bullet] = 탄환 / Ammo
   EN: Pierce Skills gain Clash Power +1 and deal <style="upgradeHighlight">+10%</style> damage\n\nSkills that consume [Bullet] deal +(<style="upgradeHighlight">60</style>/# of Coins)% damage\n\nIf the unit is out of [Bullet], gain 2 [Bullet] at the next Turn Start (once per Encounter per Identity)
   PL: Ataki typu Przebicie: siła starcia +1, obrażenia +<style="upgradeHighlight">10</style>%\n\nUmiejętności kosztujące [Bullet]: obrażenia +(<style="upgradeHighlight">60</style>/liczba monet)%\n\nPo wyczerpaniu efektu [Bullet]: na początku następnej tury [Bullet] 2 (1 raz na walkę na Tożsamość)
377. [Dar E.G.O [29145] — opis skrócony] 관통 스킬의 합 위력 +1, 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29145].simpleDesc[abilityID=29145].simpleDesc
   limit: do 120 znaków
   EN: Pierce Skills gain Clash Power +1 and deal +10% damage
   PL: Umiejętności typu Przebicie: siła starcia +1, obrażenia +10%
378. [Dar E.G.O [29145] — opis skrócony] 스킬의 피해량 +(40/코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29145].simpleDesc[abilityID=291451].simpleDesc
   (powtórzenie elementu 368 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [Dar E.G.O [29145] — opis skrócony] 다음 턴 시작 시, [Bullet] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29145].simpleDesc[abilityID=291452].simpleDesc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
380. [Dar E.G.O [9146] — nazwa] 벼려진 가지
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9146].name
   limit: do 40 znaków
   EN: Keenbranch
   PL: Wyostrzona gałąź
381. [Dar E.G.O [9146] — opis] [편성 3번, 4번 인격 전용 효과]\n\n합 진행 시 합 위력 +1, 관통 스킬의 피해량 +20%.\n\n일방 공격 진행 시 관통 스킬의 피해량 +10%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9146].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Effects apply only to #3, #4 Deployed Identities]\n\nIn a Clash, Clash Power +1; Pierce Skills deal +20% damage.\n\nIn an unopposed attack, Pierce Skills deal +10% damage.
   PL: [Efekt tylko dla Tożsamości z 3. i 4. miejsca]\n\nW starciu: siła starcia +1, obrażenia umiejętności typu Przebicie +20%.\n\nPrzy ataku jednostronnym obrażenia umiejętności typu Przebicie +10%.
382. [Dar E.G.O [9146] — opis skrócony] 합 진행 시 합 위력 +1, 관통 스킬의 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9146].simpleDesc[abilityID=9146].simpleDesc
   limit: do 120 znaków
   EN: In a Clash, Clash Power +1; Pierce Skills deal +20% damage
   PL: W starciu: siła starcia +1, obrażenia typu Przebicie +20%
383. [Dar E.G.O [9146] — opis skrócony] 일방 공격 진행 시 관통 스킬의 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9146].simpleDesc[abilityID=91461].simpleDesc
   limit: do 120 znaków
   EN: In an unopposed attack, Pierce Skills deal +10% damage.
   PL: Atak jednostronny: obrażenia typu Przebicie +10%
384. [Dar E.G.O [19146] — nazwa] 벼려진 가지+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19146].name
   limit: do 40 znaków
   EN: Keenbranch+
   PL: Wyostrzona gałąź+
385. [Dar E.G.O [19146] — opis] [편성 3번, 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n합 진행 시 합 위력 +1, 관통 스킬의 피해량 +20%.\n\n일방 공격 진행 시 관통 스킬의 피해량 +10%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19146].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to #3, #4, <style="upgradeHighlight">and #5</style> Deployed Identities]\n\nIn a Clash, Clash Power +1; Pierce Skills deal +20% damage.\n\nIn an unopposed attack, Pierce Skills deal +10% damage.
   PL: [Tylko Tożsamości z 3., 4. i <style="upgradeHighlight">5.</style> miejsca]\n\nStarcie: siła +1, obrażenia typu Przebicie +20%.\n\nAtak jednostronny: obrażenia typu Przebicie +10%.
386. [Dar E.G.O [19146] — opis skrócony] 합 진행 시 합 위력 +1, 관통 스킬의 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19146].simpleDesc[abilityID=19146].simpleDesc
   (powtórzenie elementu 382 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
387. [Dar E.G.O [19146] — opis skrócony] 일방 공격 진행 시 관통 스킬의 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19146].simpleDesc[abilityID=191461].simpleDesc
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Dar E.G.O [29146] — nazwa] 벼려진 가지++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29146].name
   limit: do 40 znaków
   EN: Keenbranch++
   PL: Wyostrzona gałąź++
389. [Dar E.G.O [29146] — opis] [편성 3번, 4번, 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n합 진행 시 합 위력 +1, 관통 스킬의 피해량 +<style="upgradeHighlight">25</style>%.\n\n일방 공격 진행 시 관통 스킬의 피해량 +<style="upgradeHighlight">12.5</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29146].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to #3, #4, #5, <style="upgradeHighlight">and #6</style> Deployed Identities]\n\nIn a Clash, Clash Power +1; Pierce Skills deal <style="upgradeHighlight">+25%</style> damage.\n\nIn an unopposed attack, Pierce Skills deal <style="upgradeHighlight">+12.5%</style> damage.
   PL: [Tylko Tożs. 3., 4., 5. i <style="upgradeHighlight">6.</style>]\n\nStarcie: siła +1, obrażenia typu Przebicie +<style="upgradeHighlight">25</style>%.\n\nAtak jednostronny: obrażenia typu Przebicie +<style="upgradeHighlight">12,5</style>%.
390. [Dar E.G.O [29146] — opis skrócony] 합 진행 시 합 위력 +1, 관통 스킬의 피해량 +25%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29146].simpleDesc[abilityID=29146].simpleDesc
   limit: do 120 znaków
   EN: In a Clash, Clash Power +1; Pierce Skills deal +25% damage
   PL: W starciu: siła starcia +1, obrażenia typu Przebicie +25%
391. [Dar E.G.O [29146] — opis skrócony] 일방 공격 진행 시 관통 스킬의 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29146].simpleDesc[abilityID=291461].simpleDesc
   limit: do 120 znaków
   EN: In an unopposed attack, Pierce Skills deal +12.5% damage.
   PL: Atak jednostronny: obrażenia typu Przebicie +12,5%
392. [Dar E.G.O [9147] — nazwa] 구멍난 기억
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9147].name
   limit: do 40 znaków
   EN: Punctured Memory
   PL: Dziurawe wspomnienie
393. [Dar E.G.O [9147] — opis] [편성 1번, 2번 인격 전용 효과]\n\n관통 공격 스킬의 기본 위력 +2, 더하기 코인 위력 +1, 빼기 코인 위력 -1 (E.G.O 스킬 포함).\n\n관통 공격 스킬을 사용하여 합 승리 시 피해량 +15%, 해당 스킬로 적중 시 메인 공격 대상보다 속도가 빠르다면 피해량 +(메인 공격 대상과의 속도 차이x 2.5, 최대 35)% (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9147].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Effects apply only to #1 and #2 Deployed Identities]\n\nPierce Attack Skills(including E.G.O Skills) gain Base Power +2, Plus Coin Power +1, and Minus Coin Power -1\n\nOn Clash Win with a Pierce Attack Skill(except E.G.O Skills), deal +15% damage with that Skill; On Hit with that Skill, if faster than the main target, deal +(Speed difference with the main target x 2.5)% damage(35% max)
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nUmiejętności ataku typu Przebicie: moc bazowa +2, moc monet dodatnich +1, moc monet ujemnych -1 (także E.G.O).\n\nPo wygraniu starcia umiejętnością ataku typu Przebicie obrażenia +15%. Przy trafieniu nią, jeśli szybkość jest wyższa niż głównego celu, obrażenia +(różnica szybkości z głównym celem x 2,5, maks. 35)% (bez E.G.O).
394. [Dar E.G.O [9147] — opis skrócony] 관통 공격 스킬 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9147].simpleDesc[abilityID=9147].simpleDesc
   limit: do 120 znaków
   EN: Pierce Attack Skill Power Up
   PL: Większa moc umiejętności typu Przebicie
395. [Dar E.G.O [9147] — opis skrócony] 관통 공격 스킬 피해량 증가, 속도 차이에 비례하여 피해량 추가 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9147].simpleDesc[abilityID=91471].simpleDesc
   limit: do 120 znaków
   EN: Pierce Attack Skills deal more damage; deal more damage based on the Speed difference
   PL: Większe obrażenia typu Przebicie, dodatkowo za różnicę szybkości
396. [Dar E.G.O [9148] — nazwa] 동티
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9148].name
   limit: do 40 znaków
   EN: Burial Curse
   PL: Zemsta ziemi
397. [Dar E.G.O [9148] — opis] [편성 6번 인격 전용 효과]\n\n타격 스킬 합 승리 시, 다음 턴에 [Agility] 1 얻음 (최대 2회).\n\n턴 종료 시, 이번 턴에 적에게 피해를 주지 못했다면 효과가 강화되어 다음 턴에 [Agility] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9148].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: [Effects apply only to #6 Deployed Identity]\n\nWhen winning a Clash with a Blunt Skill, gain 1 [Agility] next turn (2 times max)\n\nTurn End: If this unit failed to deal any damage to the enemies this turn, gain 3 [Agility] next turn instead.
   PL: [Efekt tylko dla Tożsamości z 6. miejsca]\n\nPo wygranym starciu umiejętności typu Uderzenie zyskuje na następną turę: [Agility] 1 (maks. 2 razy).\n\nJeśli na koniec tury nie zadano w niej obrażeń wrogowi, efekt jest wzmocniony: zyskuje na następną turę: [Agility] 3.
398. [Dar E.G.O [9148] — opis skrócony] 다음 턴에 [Agility] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9148].simpleDesc[abilityID=9148].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: Gain 1 [Agility] next turn
   PL: Zyskuje na następną turę: [Agility] 1
399. [Dar E.G.O [9148] — opis skrócony] 다음 턴에 [Agility] 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9148].simpleDesc[abilityID=91481].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: Gain 3 [Agility] next turn
   PL: Zyskuje na następną turę: [Agility] 3
400. [Dar E.G.O [19148] — nazwa] 동티+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19148].name
   limit: do 40 znaków
   EN: Burial Curse+
   PL: Zemsta ziemi+
401. [Dar E.G.O [19148] — opis] [편성 6번 인격 전용 효과]\n\n타격 스킬 <style="upgradeHighlight">사용 시</style>, 다음 턴에 [Agility] 1 얻음 (최대 2회).\n\n턴 종료 시, 이번 턴에 적에게 피해를 주지 못했다면 효과가 강화되어 다음 턴에 [Agility] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19148].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: [Effects apply only to #6 Deployed Identity]\n\nWhen <style="upgradeHighlight">using</style> a Blunt Skill, gain 1 [Agility] next turn (2 times max)\n\nTurn End: If this unit failed to deal any damage to the enemies this turn, gain 3 [Agility] next turn instead.
   PL: [Efekt tylko dla Tożsamości z 6. miejsca]\n\n<style="upgradeHighlight">Przy użyciu</style> umiejętności typu Uderzenie zyskuje na następną turę: [Agility] 1 (maks. 2 razy).\n\nJeśli na koniec tury nie zadano w niej obrażeń wrogowi, efekt jest wzmocniony: zyskuje na następną turę: [Agility] 3.
402. [Dar E.G.O [19148] — opis skrócony] 다음 턴에 [Agility] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19148].simpleDesc[abilityID=19148].simpleDesc
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
403. [Dar E.G.O [19148] — opis skrócony] 다음 턴에 [Agility] 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19148].simpleDesc[abilityID=191481].simpleDesc
   (powtórzenie elementu 399 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [Dar E.G.O [29148] — nazwa] 동티++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29148].name
   limit: do 40 znaków
   EN: Burial Curse++
   PL: Zemsta ziemi++
405. [Dar E.G.O [29148] — opis] [편성 <style="upgradeHighlight">4번</style>, 6번 인격 전용 효과]\n\n타격 스킬 사용 시, 다음 턴에 [Agility] 1, <style="upgradeHighlight">[HitDamageUp] 1</style> 얻음 (최대 2회).\n\n턴 종료 시, 이번 턴에 적에게 피해를 주지 못했다면 효과가 강화되어 다음 턴에 [Agility] 3, <style="upgradeHighlight">[HitDamageUp] 2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29148].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Agility], [HitDamageUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: [Effects apply only to <style="upgradeHighlight">#4</style>, #6 Deployed Identities]\n\nWhen using a Blunt Skill, gain 1 [Agility] and <style="upgradeHighlight">1 [HitDamageUp]</style> next turn (2 times max)\n\nTurn End: If this unit failed to deal any damage to the enemies this turn, gain 3 [Agility] and <style="upgradeHighlight">2 [HitDamageUp]</style> next turn instead.
   PL: [Efekt tylko dla Tożsamości z <style="upgradeHighlight">4.</style> i 6. miejsca]\n\nPrzy użyciu umiejętności typu Uderzenie zyskuje na następną turę: [Agility] 1, <style="upgradeHighlight">[HitDamageUp] 1</style> (maks. 2 razy).\n\nJeśli na koniec tury nie zadano w niej obrażeń wrogowi, efekt jest wzmocniony: zyskuje na następną turę: [Agility] 3, <style="upgradeHighlight">[HitDamageUp] 2</style>.
406. [Dar E.G.O [29148] — opis skrócony] 다음 턴에 [Agility] 1, [HitDamageUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29148].simpleDesc[abilityID=29148].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility], [HitDamageUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Gain 1 [Agility] and 1 [HitDamageUp] next turn
   PL: Zyskuje na następną turę: [Agility] 1, [HitDamageUp] 1
407. [Dar E.G.O [29148] — opis skrócony] 다음 턴에 [Agility] 3, [HitDamageUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29148].simpleDesc[abilityID=291481].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility], [HitDamageUp]
   znaczenie tagów: [Agility] = 신속 / Haste; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Gain 3 [Agility] and 2 [HitDamageUp] next turn
   PL: Zyskuje na następną turę: [Agility] 3, [HitDamageUp] 2
408. [Dar E.G.O [9149] — nazwa] 압박 붕대
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9149].name
   limit: do 40 znaków
   EN: Compression Bandage
   PL: Bandaż uciskowy
409. [Dar E.G.O [9149] — opis] [편성 5번 인격 전용 효과]\n\n타격 스킬을 사용하여 적에게 적중 시, 3만큼 타격 피해를 추가로 입힘.\n\n우울 속성 공격 스킬일 경우, 효과가 강화되어 추가로 3만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9149].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Effects apply only to #5 Deployed Identity]\n\nWhen hitting an enemy with a Blunt Skill, deal 3 bonus Blunt damage.\n\nGloom Affinity Attack Skill: heal an additional 3 HP as well.
   PL: [Efekt tylko dla Tożsamości z 5. miejsca]\n\nTrafienie umiejętnością typu Uderzenie: dodatkowe obrażenia od Uderzenia: 3.\n\nPrzy ataku typu Przygnębienie dodatkowo odzyskuje 3 pkt HP.
410. [Dar E.G.O [9149] — opis skrócony] 3만큼 타격 피해를 추가로 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9149].simpleDesc[abilityID=9149].simpleDesc
   limit: do 120 znaków
   EN: Inflict 3 bonus Blunt damage
   PL: Zadaje 3 pkt dodatkowych obrażeń od Uderzenia
411. [Dar E.G.O [9149] — opis skrócony] 추가로 3만큼 체력을 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9149].simpleDesc[abilityID=91491].simpleDesc
   limit: do 120 znaków
   EN: Heal additional 3 HP
   PL: Dodatkowo odzyskuje 3 pkt HP
412. [Dar E.G.O [19149] — nazwa] 압박 붕대+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19149].name
   limit: do 40 znaków
   EN: Compression Bandage+
   PL: Bandaż uciskowy+
413. [Dar E.G.O [19149] — opis] [편성 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n타격 스킬을 사용하여 적에게 적중 시, <style="upgradeHighlight">3 ~ 5</style>만큼 타격 피해를 추가로 입힘.\n\n우울 속성 공격 스킬일 경우, 효과가 강화되어 추가로 <style="upgradeHighlight">4</style>만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19149].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to #5, <style="upgradeHighlight">#6</style> Deployed Identities]\n\nWhen hitting an enemy with a Blunt Skill, deal <style="upgradeHighlight">3~5</style> Blunt bonus Damage.\n\nGloom Affinity Attack Skill: heal an additional <style="upgradeHighlight">4</style> HP as well.
   PL: [Tylko Tożsamości z 5. i <style="upgradeHighlight">6.</style> miejsca]\n\nTrafienie umiejętnością typu Uderzenie: dodatkowe obrażenia od Uderzenia: <style="upgradeHighlight">3 ~ 5</style>.\n\nPrzy ataku typu Przygnębienie dodatkowo odzyskuje <style="upgradeHighlight">4</style> pkt HP.
414. [Dar E.G.O [19149] — opis skrócony] 3 ~ 5만큼 타격 피해를 추가로 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19149].simpleDesc[abilityID=19149].simpleDesc
   limit: do 120 znaków
   EN: Inflict 3~5 bonus Blunt damage
   PL: Zadaje 3 ~ 5 pkt dodatkowych obrażeń od Uderzenia
415. [Dar E.G.O [19149] — opis skrócony] 추가로 4만큼 체력을 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19149].simpleDesc[abilityID=191491].simpleDesc
   limit: do 120 znaków
   EN: Heal additional 4 HP
   PL: Dodatkowo odzyskuje 4 pkt HP
416. [Dar E.G.O [29149] — nazwa] 압박 붕대++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29149].name
   limit: do 40 znaków
   EN: Compression Bandage++
   PL: Bandaż uciskowy++
417. [Dar E.G.O [29149] — opis] [편성 5번, 6번 인격 전용 효과]\n\n타격 스킬을 사용하여 적에게 적중 시, <style="upgradeHighlight">5 ~ 7</style>만큼 타격 피해를 추가로 입힘.\n\n우울 속성 공격 스킬일 경우, 효과가 강화되어 추가로 <style="upgradeHighlight">6</style>만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29149].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to #5, #6 Deployed Identities]\n\nWhen hitting an enemy with a Blunt Skill, deal <style="upgradeHighlight">5~7</style> Blunt bonus Damage\n\nGloom Attack Skills: Heal <style="upgradeHighlight">6</style> HP as well
   PL: [Tylko Tożsamości z 5. i 6. miejsca]\n\nTrafienie umiejętnością typu Uderzenie: dodatkowe obrażenia od Uderzenia: <style="upgradeHighlight">5 ~ 7</style>.\n\nPrzy ataku typu Przygnębienie dodatkowo odzyskuje <style="upgradeHighlight">6</style> pkt HP.
418. [Dar E.G.O [29149] — opis skrócony] 5 ~ 7만큼 타격 피해를 추가로 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29149].simpleDesc[abilityID=29149].simpleDesc
   limit: do 120 znaków
   EN: Inflict 5~7 bonus Blunt damage
   PL: Zadaje 5 ~ 7 pkt dodatkowych obrażeń od Uderzenia
419. [Dar E.G.O [29149] — opis skrócony] 6만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29149].simpleDesc[abilityID=291491].simpleDesc
   limit: do 120 znaków
   EN: Heal additional 6 HP.
   PL: Odzyskuje 6 pkt HP.
420. [Dar E.G.O [9150] — nazwa] 시간 굴레
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9150].name
   limit: do 40 znaków
   EN: Temporal Bridle
   PL: Jarzmo czasu
421. [Dar E.G.O [9150] — opis] 턴 시작 시 타격 공격 스킬을 보유한 경우, [AttackUp] 1 얻음 (E.G.O 스킬 제외).\n\n타격 공격 스킬을 2개 이상 보유한 경우, 효과가 강화되어 [AttackUp] 1, [HitDamageUp] 1 얻음.\n\n빼기 코인을 사용하는 타격 공격 스킬을 2개 이상 보유한 경우, 효과가 더욱 강화되어 [AttackUp] 2, [HitDamageUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9150].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [HitDamageUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Turn Start: units with a Blunt Attack Skill(except E.G.O Skills) gain 1 [AttackUp].\n\nUnits with 2+ Blunt Attack Skills gain 1 [AttackUp] and 1 [HitDamageUp] instead.\n\nUnits with 2+ Blunt Attack Skills that use Minus Coins gain 2 [AttackUp] and 2 [HitDamageUp] instead.
   PL: Na początku tury, przy umiejętności ataku typu Uderzenie, zyskuje: [AttackUp] 1 (bez E.G.O).\n\nPrzy co najmniej 2 takich umiejętnościach efekt jest wzmocniony i zyskuje: [AttackUp] 1, [HitDamageUp] 1.\n\nPrzy co najmniej 2 takich umiejętnościach z monetami ujemnymi efekt jest jeszcze silniejszy i zyskuje: [AttackUp] 2, [HitDamageUp] 2.
422. [Dar E.G.O [9150] — opis skrócony] [AttackUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9150].simpleDesc[abilityID=9150].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Gain 1 [AttackUp]
   PL: Zyskuje: [AttackUp] 1
423. [Dar E.G.O [9150] — opis skrócony] [AttackUp] 1, [HitDamageUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9150].simpleDesc[abilityID=91501].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp], [HitDamageUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Gain 1 [AttackUp] and 1 [HitDamageUp]
   PL: Zyskuje: [AttackUp] 1, [HitDamageUp] 1
424. [Dar E.G.O [9150] — opis skrócony] [AttackUp] 2, [HitDamageUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9150].simpleDesc[abilityID=91502].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp], [HitDamageUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Gain 2 [AttackUp] and 2 [HitDamageUp]
   PL: Zyskuje: [AttackUp] 2, [HitDamageUp] 2
425. [Dar E.G.O [19150] — nazwa] 시간 굴레+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19150].name
   limit: do 40 znaków
   EN: Temporal Bridle+
   PL: Jarzmo czasu+
426. [Dar E.G.O [19150] — opis] 턴 시작 시 타격 공격 스킬을 보유한 경우, [AttackUp] <style="upgradeHighlight">2</style> 얻음 (E.G.O 스킬 제외).\n\n타격 공격 스킬을 2개 이상 보유한 경우, 효과가 강화되어 [AttackUp] <style="upgradeHighlight">2</style>, [HitDamageUp] 1 얻음.\n\n빼기 코인을 사용하는 타격 공격 스킬을 2개 이상 보유한 경우, 효과가 더욱 강화되어 [AttackUp] <style="upgradeHighlight">3</style>, [HitDamageUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19150].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [AttackUp], [HitDamageUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Turn Start: Units with Blunt Attack Skills(except E.G.O Skills) gain <style="upgradeHighlight">2</style> [AttackUp] at Turn Start.\n\nUnits with 2+ Blunt Attack Skills gain <style="upgradeHighlight">2</style> [AttackUp] and 1 [HitDamageUp] instead.\n\nUnits with 2+ Blunt Attack Skills that use Minus Coins gain <style="upgradeHighlight">3</style> [AttackUp] and 2 [HitDamageUp] instead.
   PL: Początek tury, z atakiem typu Uderzenie: [AttackUp] <style="upgradeHighlight">2</style> (bez E.G.O).\n\nMin. 2 takie ataki: zamiast tego [AttackUp] <style="upgradeHighlight">2</style>, [HitDamageUp] 1.\n\nMin. 2 takie z monetami ujemnymi: zamiast tego [AttackUp] <style="upgradeHighlight">3</style>, [HitDamageUp] 2.
427. [Dar E.G.O [19150] — opis skrócony] [AttackUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19150].simpleDesc[abilityID=19150].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Gain 2 [AttackUp]
   PL: Zyskuje: [AttackUp] 2
428. [Dar E.G.O [19150] — opis skrócony] [AttackUp] 2, [HitDamageUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19150].simpleDesc[abilityID=191501].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp], [HitDamageUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Gain 2 [AttackUp] and 1 [HitDamageUp]
   PL: Zyskuje: [AttackUp] 2, [HitDamageUp] 1
429. [Dar E.G.O [19150] — opis skrócony] [AttackUp] 3, [HitDamageUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19150].simpleDesc[abilityID=191502].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp], [HitDamageUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Gain 3 [AttackUp] and 2 [HitDamageUp]
   PL: Zyskuje: [AttackUp] 3, [HitDamageUp] 2
430. [Dar E.G.O [29150] — nazwa] 시간 굴레++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29150].name
   limit: do 40 znaków
   EN: Temporal Bridle++
   PL: Jarzmo czasu++
431. [Dar E.G.O [29150] — opis] 턴 시작 시 타격 공격 스킬을 보유한 경우, [AttackUp] 2, <style="upgradeHighlight">[HitDamageUp] 1</style> 얻음 (E.G.O 스킬 제외).\n\n타격 공격 스킬을 2개 이상 보유한 경우, 효과가 강화되어 [AttackUp] 2, [HitDamageUp] <style="upgradeHighlight">2</style> 얻음.\n\n빼기 코인을 사용하는 타격 공격 스킬을 2개 이상 보유한 경우, 효과가 더욱 강화되어 [AttackUp] 3, [HitDamageUp] <style="upgradeHighlight">3</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29150].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [AttackUp], [HitDamageUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Turn Start: Units with Blunt Attack Skills(except E.G.O Skills) gain 2 [AttackUp] and <style="upgradeHighlight">1 [HitDamageUp]</style> at Turn Start.\n\nUnits with 2+ Blunt Attack Skills gain 2 [AttackUp] and <style="upgradeHighlight">2</style> [HitDamageUp] instead.\n\nUnits with 2+ Blunt Attack Skills that use Minus Coins gain 3 [AttackUp] and <style="upgradeHighlight">3</style> [HitDamageUp] instead.
   PL: Początek tury, z atakiem typu Uderzenie: [AttackUp] 2, <style="upgradeHighlight">[HitDamageUp] 1</style> (bez E.G.O).\n\nMin. 2 takie ataki: zamiast tego [AttackUp] 2, [HitDamageUp] <style="upgradeHighlight">2</style>.\n\nMin. 2 takie z monetami ujemnymi: zamiast tego [AttackUp] 3, [HitDamageUp] <style="upgradeHighlight">3</style>.
432. [Dar E.G.O [29150] — opis skrócony] [AttackUp] 2, [HitDamageUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29150].simpleDesc[abilityID=29150].simpleDesc
   (powtórzenie elementu 428 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
433. [Dar E.G.O [29150] — opis skrócony] [AttackUp] 2, [HitDamageUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29150].simpleDesc[abilityID=291501].simpleDesc
   (powtórzenie elementu 424 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
434. [Dar E.G.O [29150] — opis skrócony] [AttackUp] 3, [HitDamageUp] 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29150].simpleDesc[abilityID=291502].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp], [HitDamageUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Gain 3 [AttackUp] and 3 [HitDamageUp]
   PL: Zyskuje: [AttackUp] 3, [HitDamageUp] 3
435. [Dar E.G.O [9151] — nazwa] 굳게 쥔 상
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9151].name
   limit: do 40 znaków
   EN: Clasped Sculpture
   PL: Kurczowo ściśnięty posążek
436. [Dar E.G.O [9151] — opis] [편성 3번, 4번 인격 전용 효과]\n\n타격 스킬의 합 종료 후에 코인이 2개 이상 남아있는 경우 피해량 +10%, 3개 이상 남아있을 경우 피해량 +20%, 4개 이상 남아있을 경우 피해량 +40%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9151].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Effects apply only to #3, #4 Deployed Identities]\n\nIf there are 2+ remaining Coins after a Clash using a Blunt Skill, deal +10% damage; if there are 3+ remaining Coins, deal +20% damage; if there are 4+ remaining Coins, deal +40% damage.
   PL: [Efekt tylko dla Tożsamości z 3. i 4. miejsca]\n\nJeśli po starciu umiejętności typu Uderzenie zostały co najmniej 2 monety, obrażenia +10%, przy co najmniej 3 obrażenia +20%, przy co najmniej 4 obrażenia +40%.
437. [Dar E.G.O [9151] — opis skrócony] 조건에 따라 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9151].simpleDesc[abilityID=9151].simpleDesc
   limit: do 120 znaków
   EN: Conditional damage increase
   PL: Większe obrażenia zależnie od warunku
438. [Dar E.G.O [19151] — nazwa] 굳게 쥔 상+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19151].name
   limit: do 40 znaków
   EN: Clasped Sculpture+
   PL: Kurczowo ściśnięty posążek+
439. [Dar E.G.O [19151] — opis] [편성 3번, 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n타격 스킬의 합 종료 후에 코인이 2개 이상 남아있는 경우 피해량 +10%, 3개 이상 남아있을 경우 피해량 +20%, 4개 이상 남아있을 경우 피해량 +40%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19151].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to #3, #4, and <style="upgradeHighlight">#5</style> Deployed Identities]\n\nIf there are 2+ remaining Coins after a Clash using a Blunt Skill, deal +10% damage; if there are 3+ remaining Coins, deal +20% damage; if there are 4+ remaining Coins, deal +40% damage.
   PL: [Efekt tylko dla Tożsamości z 3., 4. i <style="upgradeHighlight">5.</style> miejsca]\n\nJeśli po starciu umiejętności typu Uderzenie zostały co najmniej 2 monety, obrażenia +10%, przy co najmniej 3 obrażenia +20%, przy co najmniej 4 obrażenia +40%.
440. [Dar E.G.O [19151] — opis skrócony] 조건에 따라 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19151].simpleDesc[abilityID=19151].simpleDesc
   (powtórzenie elementu 437 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
441. [Dar E.G.O [29151] — nazwa] 굳게 쥔 상++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29151].name
   limit: do 40 znaków
   EN: Clasped Sculpture++
   PL: Kurczowo ściśnięty posążek++
442. [Dar E.G.O [29151] — opis] [편성 3번, 4번, 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n타격 스킬의 합 종료 후에 코인이 2개 이상 남아있는 경우 피해량 +<style="upgradeHighlight">12.5</style>%, 3개 이상 남아있을 경우 피해량 +<style="upgradeHighlight">25</style>%, 4개 이상 남아있을 경우 피해량 +<style="upgradeHighlight">50</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29151].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: [Effects apply only to #3, #4, #5, and <style="upgradeHighlight">#6</style> Deployed Identities]\n\nIf there are 2+ remaining Coins after a Clash using a Blunt Skill, deal <style="upgradeHighlight">+12.5%</style> damage; if there are 3+ remaining Coins, deal <style="upgradeHighlight">+25%</style> damage; if there are 4+ remaining Coins, deal <style="upgradeHighlight">+50%</style> damage.
   PL: [Tylko Tożsamości z 3., 4., 5. i <style="upgradeHighlight">6.</style> miejsca]\n\nPo starciu umiejętności typu Uderzenie: przy min. 2/3/4 pozostałych monetach obrażenia +<style="upgradeHighlight">12,5</style>%/+<style="upgradeHighlight">25</style>%/+<style="upgradeHighlight">50</style>%.
443. [Dar E.G.O [29151] — opis skrócony] 조건에 따라 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29151].simpleDesc[abilityID=29151].simpleDesc
   (powtórzenie elementu 437 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [Dar E.G.O [9152] — nazwa] 바스라진 기억
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9152].name
   limit: do 40 znaków
   EN: Crushed Memory
   PL: Skruszone wspomnienie
445. [Dar E.G.O [9152] — opis] [편성 1번, 2번 인격 전용 효과]\n\n타격 공격 스킬의 기본 위력 +2, 더하기 코인 위력 +1, 빼기 코인 위력 -1 (E.G.O 스킬 포함).\n\n타격 공격 스킬을 사용하여 합 승리 시 피해량 +20%. 해당 스킬로 적중 시 피해량 +(30/코인 수, 최소 10)% (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9152].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Effects apply only to #1 and #2 Deployed Identities]\n\nBlunt Attack Skills(including E.G.O Skills) gain Base Power +2, Plus Coin Power +1, and Minus Coin Power -1\n\nOn Clash Win with a Blunt Attack Skill(except E.G.O Skills), deal +20% damage with that Skill; On Hit with that Skill, deal +(30 / # of Coins)% damage (min 10%)
   PL: [Efekt tylko dla Tożsamości z 1. i 2. miejsca]\n\nUmiejętności ataku typu Uderzenie: moc bazowa +2, moc monet dodatnich +1, moc monet ujemnych -1 (także E.G.O).\n\nPo wygraniu starcia umiejętnością ataku typu Uderzenie obrażenia +20%. Przy trafieniu nią obrażenia +(30/liczba monet, min. 10)% (bez E.G.O).
446. [Dar E.G.O [9152] — opis skrócony] 타격 스킬 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9152].simpleDesc[abilityID=9152].simpleDesc
   limit: do 120 znaków
   EN: Blunt Skill Power Up
   PL: Większa moc umiejętności typu Uderzenie
447. [Dar E.G.O [9152] — opis skrócony] 타격 스킬 피해량 증가, 코인 수가 적을수록 피해량 추가 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9152].simpleDesc[abilityID=91521].simpleDesc
   limit: do 120 znaków
   EN: Blunt Skills deal more damage; the fewer coins they have, the more damage they deal
   PL: Większe obrażenia typu Uderzenie, tym większe, im mniej monet
448. [Dar E.G.O [9153] — nazwa] 오라클
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9153].name
   limit: do 40 znaków
   EN: Oracle
   PL: Oracle
449. [Dar E.G.O [9153] — opis] 턴 종료 시, 제일 많이 보유한 무작위 E.G.O 자원 하나를 제일 적게 보유한 무작위 E.G.O 자원 하나로 변경.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9153].desc
   limit: do 130 znaków
   EN: Turn End: convert 1 most-owned random E.G.O resource into 1 least-owned random E.G.O resource.
   PL: Na koniec tury zamienia 1 losowy zasób E.G.O, którego jest najwięcej, na 1 losowy zasób, którego jest najmniej.
450. [Dar E.G.O [9153] — opis skrócony] 무작위 E.G.O 자원 하나로 변경
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9153].simpleDesc[abilityID=9153].simpleDesc
   limit: do 120 znaków
   EN: Convert to 1 random E.G.O resource
   PL: Zamienia w 1 losowy zasób E.G.O
451. [Dar E.G.O [9154] — nazwa] 강요된 무게
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9154].name
   limit: do 40 znaków
   EN: Imposed Weight
   PL: Narzucony ciężar
452. [Dar E.G.O [9154] — opis] 턴 종료 시, 본인 외에 다른 아군이 없으면 다음 턴에 남은 체력의 5%를 소모하여 [Enhancement] 2 얻음 (체력이 25% 이하일 때 발동하지 않음).\n\n남은 체력이 50% 이하일 경우, 효과가 강화되어 [Enhancement] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9154].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: If there are no other allies remaining at Turn End, consume 5% of the remaining HP next turn to gain 2 [Enhancement]. (does not activate at 25%- HP)\n\nIf this unit has 50%- HP, gain 3 [Enhancement] instead.
   PL: Na koniec tury, bez innych sojuszników, zużywa 5% pozostałego HP i zyskuje na następną turę: [Enhancement] 2 (nie działa przy HP 25% lub mniej).\n\nPrzy pozostałym HP 50% lub mniej efekt jest wzmocniony i zyskuje: [Enhancement] 3.
453. [Dar E.G.O [9154] — opis skrócony] 남은 체력의 5%를 소모하여 [Enhancement] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9154].simpleDesc[abilityID=9154].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Consume 5% of the remaining HP next turn to gain 2 [Enhancement]
   PL: Zużywa 5% pozostałego HP i zyskuje: [Enhancement] 2
454. [Dar E.G.O [19086] — nazwa] 잔향+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19086].name
   limit: do 40 znaków
   EN: Reverberation+
   PL: Ulotna Woń+
455. [Dar E.G.O [19086] — opis] 턴 종료 시, [Vibration] 위력을 <style="upgradeHighlight">8</style> 이상 보유한 적(환상체일 경우, 해당 부위)에게 다음 턴에 [Binding] 2, <style="upgradeHighlight">[DefenseDown] 2</style> 부여. 대상이 [Vibration] 위력을 <style="upgradeHighlight">15</style> 이상 보유한 경우, 효과가 강화되어 [Binding] 2, [Paralysis] 1, <style="upgradeHighlight">[DefenseDown] 2</style> 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19086].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Vibration], [Binding], [DefenseDown], [Paralysis]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [Binding] = 속박 / Bind; [DefenseDown] = 방어 레벨 감소 / Defense Level Down; [Paralysis] = 마비 / Paralyze
   EN: Turn End: Inflict 2 [Binding] and <style="upgradeHighlight">2 [DefenseDown]</style> to enemies (for Abnormalities, their Parts) with <style="upgradeHighlight">8</style>+ [Vibration] Potency.\n\nIf the target has <style="upgradeHighlight">15</style>+ [Vibration] Potency, apply 2 [Binding], 1 [Paralysis], <style="upgradeHighlight">and 2 [DefenseDown]</style> instead.
   PL: Koniec tury: wrogowie (Anomalie: części) z mocą efektu [Vibration] min. <style="upgradeHighlight">8</style> dostają na następną turę: [Binding] 2, <style="upgradeHighlight">[DefenseDown] 2</style>. Przy mocy min. <style="upgradeHighlight">15</style> zamiast tego: [Binding] 2, [Paralysis] 1, <style="upgradeHighlight">[DefenseDown] 2</style>.
456. [Dar E.G.O [19086] — opis skrócony] [Binding] 2, [DefenseDown] 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19086].simpleDesc[abilityID=19086].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding], [DefenseDown]
   znaczenie tagów: [Binding] = 속박 / Bind; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Inflict 2 [Binding] and 2 [DefenseDown].
   PL: Nakłada: [Binding] 2, [DefenseDown] 2.
457. [Dar E.G.O [19086] — opis skrócony] [Binding] 2, [Paralysis] 1. [DefenseDown] 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19086].simpleDesc[abilityID=190861].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding], [Paralysis], [DefenseDown]
   znaczenie tagów: [Binding] = 속박 / Bind; [Paralysis] = 마비 / Paralyze; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Inflict 2 [Binding], 1 [Paralysis], and 2 [DefenseDown].
   PL: Nakłada: [Binding] 2, [Paralysis] 1. Nakłada: [DefenseDown].
458. [Dar E.G.O [29086] — nazwa] 잔향++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29086].name
   limit: do 40 znaków
   EN: Reverberation++
   PL: Ulotna Woń++
459. [Dar E.G.O [29086] — opis] 턴 종료 시, [Vibration] 위력을 <style="upgradeHighlight">5</style> 이상 보유한 적(환상체일 경우, 해당 부위)에게 다음 턴에 [Binding] 2, [DefenseDown] <style="upgradeHighlight">3</style> 부여. 대상이 [Vibration] 위력을 <style="upgradeHighlight">10</style> 이상 보유한 경우, 효과가 강화되어 [Binding] 2, [Paralysis] 1, [DefenseDown] <style="upgradeHighlight">4</style> 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29086].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Vibration], [Binding], [DefenseDown], [Paralysis]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [Binding] = 속박 / Bind; [DefenseDown] = 방어 레벨 감소 / Defense Level Down; [Paralysis] = 마비 / Paralyze
   EN: Turn End: Inflict 2 [Binding] and <style="upgradeHighlight">3</style> [DefenseDown] to enemies (for Abnormalities, their Parts) with <style="upgradeHighlight">5</style>+ [Vibration] Potency.\n\nIf the target has <style="upgradeHighlight">10</style>+ [Vibration] Potency, apply 2 [Binding], 1 [Paralysis], and <style="upgradeHighlight">4</style> [DefenseDown] instead.
   PL: Koniec tury: wrogowie (Anomalie: części) z mocą efektu [Vibration] min. <style="upgradeHighlight">5</style> dostają na następną turę: [Binding] 2, [DefenseDown] <style="upgradeHighlight">3</style>. Przy mocy min. <style="upgradeHighlight">10</style> zamiast tego: [Binding] 2, [Paralysis] 1, [DefenseDown] <style="upgradeHighlight">4</style>.
460. [Dar E.G.O [29086] — opis skrócony] [Binding] 2, [DefenseDown] 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29086].simpleDesc[abilityID=29086].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding], [DefenseDown]
   znaczenie tagów: [Binding] = 속박 / Bind; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Inflict 2 [Binding] and 3 [DefenseDown].
   PL: Nakłada: [Binding] 2, [DefenseDown] 3.
461. [Dar E.G.O [29086] — opis skrócony] [Binding] 2, [Paralysis] 1, [DefenseDown] 4 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29086].simpleDesc[abilityID=290861].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding], [Paralysis], [DefenseDown]
   znaczenie tagów: [Binding] = 속박 / Bind; [Paralysis] = 마비 / Paralyze; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Inflict 2 [Binding], 1 [Paralysis], and 4 [DefenseDown].
   PL: Nakłada: [Binding] 2, [Paralysis] 1, [DefenseDown] 4.
462. [Dar E.G.O [19117] — nazwa] 유연 화약+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19117].name
   limit: do 40 znaków
   EN: Smoking Gunpowder+
   PL: Dymny proch+
463. [Dar E.G.O [19117] — opis] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n턴 종료 시 이번 턴에 [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 한 번이라도 사용하였다면, 다음 턴에 [Agility] 1 얻음.\n\n자신의 속도가 <style="upgradeHighlight">5</style> 이상이면, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬의 피해량 +<style="upgradeHighlight">15</style>%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19117].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Burst], [Agility]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Agility] = 신속 / Haste
   EN: [Effects apply only to #1, #2, and <style="upgradeHighlight">#3</style> Deployed Identities]\n\nTurn End: If an Attack Skill inflicting [Burst] Potency or Count has been used at least once this turn, gain 1 [Agility] next turn.\n\nIf this unit's Speed is at <style="upgradeHighlight">5</style>+, Attack Skills inflicting [Burst] Potency or Count deal <style="upgradeHighlight">+15%</style> damage.
   PL: [Tylko Tożsamości z 1., 2. i <style="upgradeHighlight">3.</style> miejsca]\n\nKoniec tury: po użyciu w tej turze ataku nakładającego moc/licznik efektu [Burst] zyskuje na następną: [Agility] 1.\n\nPrzy szybkości min. <style="upgradeHighlight">5</style> obrażenia takich ataków +<style="upgradeHighlight">15</style>%
464. [Dar E.G.O [19117] — opis skrócony] 조건 만족시, 다음 턴에 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19117].simpleDesc[abilityID=19117].simpleDesc
   (powtórzenie elementu 147 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
465. [Dar E.G.O [19117] — opis skrócony] 조건 만족시, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19117].simpleDesc[abilityID=191171].simpleDesc
   limit: do 120 znaków
   EN: If conditions are met: deal +15% damage
   PL: Gdy warunek spełniony: obrażenia +15%
466. [Dar E.G.O [29117] — nazwa] 유연 화약++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29117].name
   limit: do 40 znaków
   EN: Smoking Gunpowder++
   PL: Dymny proch++
467. [Dar E.G.O [29117] — opis] [편성 1번, 2번, 3번 인격 전용 효과]\n\n턴 종료 시 이번 턴에 [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 한 번이라도 사용하였다면, 다음 턴에 [Agility] <style="upgradeHighlight">1 ~ 2</style> 얻음.\n\n자신의 속도가 <style="upgradeHighlight">4</style> 이상이면, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬의 피해량 +<style="upgradeHighlight">20</style>%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29117].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [Burst], [Agility]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Agility] = 신속 / Haste
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nTurn End: If an Attack Skill inflicting [Burst] Potency or Count has been used at least once this turn, gain <style="upgradeHighlight">1~2</style> [Agility] next turn.\n\nIf this unit's Speed is at <style="upgradeHighlight">4</style>+, Attack Skills inflicting [Burst] Potency or Count deal <style="upgradeHighlight">+20%</style> damage.
   PL: [Tylko Tożsamości z 1., 2. i 3. miejsca]\n\nKoniec tury: po użyciu w tej turze ataku nakładającego moc/licznik efektu [Burst] zyskuje na następną: [Agility] <style="upgradeHighlight">1 ~ 2</style>.\n\nPrzy szybkości min. <style="upgradeHighlight">4</style> obrażenia takich ataków +<style="upgradeHighlight">20</style>%
468. [Dar E.G.O [29117] — opis skrócony] 조건 만족시, 다음 턴에 [Agility] 1 ~ 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29117].simpleDesc[abilityID=29117].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: If conditions are met: gain 1~2 [Agility] next turn.
   PL: Gdy warunek spełniony, zyskuje na następną turę: [Agility] 1 ~ 2.
469. [Dar E.G.O [29117] — opis skrócony] 조건 만족시, 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29117].simpleDesc[abilityID=291171].simpleDesc
   limit: do 120 znaków
   EN: If conditions are met: deal +20% damage
   PL: Gdy warunek spełniony: obrażenia +20%
470. [Dar E.G.O [9155] — nazwa] 만 년 동안 끓는 솥
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9155].name
   limit: do 40 znaków
   EN: Decamillennial Stewpot
   PL: Kocioł wrzący dziesięć tysięcy lat
471. [Dar E.G.O [9155] — opis] [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 스킬의 합 위력 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9155].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Skills that inflict [Combustion] Potency, Count, or 'Unique Burn' gain Clash Power +1.
   PL: Umiejętności nakładające moc efektu [Combustion], licznik efektu [Combustion] lub specjalne Oparzenie: siła starcia +1.
472. [Dar E.G.O [9155] — opis skrócony] 합 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9155].simpleDesc[abilityID=9155].simpleDesc
   limit: do 120 znaków
   EN: Clash Power +1
   PL: Siła starcia +1
473. [Dar E.G.O [9157] — nazwa] 요리 비법 전서
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9157].name
   limit: do 40 znaków
   EN: Secret Cookbook
   PL: Księga sekretnych przepisów
474. [Dar E.G.O [9157] — opis] 턴 시작 시, [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 스킬의 최종 위력 +1\n\n[Combustion] 위력, 횟수, 특수 화상을 부여하는 스킬로 합 승리 시, (남은 코인 수/2+1)만큼 대상 적에게 [Combustion] 위력을 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9157].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Combustion] Potency, Count, or 'Unique Burn'. (except E.G.O Skills; except Backup Units)\n\nSkills that inflict [Combustion] Potency, Count, or 'Unique Burn': Final Power +1\n\nOn Clash Win with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn': inflict ((# of remaining Coins / 2) +1) [Combustion] Potency on the target
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc efektu [Combustion], licznik efektu [Combustion] lub specjalne Oparzenie, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nUmiejętności nakładające moc efektu [Combustion], licznik efektu [Combustion] lub specjalne Oparzenie: moc końcowa +1\n\nPo wygraniu starcia umiejętnością nakładającą moc, licznik efektu [Combustion] lub specjalne Oparzenie nakłada na cel moc efektu [Combustion] (pozostałe monety/2+1)
475. [Dar E.G.O [9157] — opis skrócony] 스킬 최종 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9157].simpleDesc[abilityID=9157].simpleDesc
   limit: do 120 znaków
   EN: Skill Final Power +1
   PL: Moc końcowa umiejętności +1
476. [Dar E.G.O [9157] — opis skrócony] (남은 코인 수/2+1)만큼 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9157].simpleDesc[abilityID=91571].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Inflict ((# of remaining Coins / 2) +1) [Combustion] Potency
   PL: Nakłada moc efektu [Combustion] (pozostałe monety/2+1)
477. [Dar E.G.O [9159] — nazwa] 밀라르카
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9159].name
   limit: do 40 znaków
   EN: Millarca
   PL: Millarca
478. [Dar E.G.O [9159] — opis] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬의 합 위력 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9159].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed' gain Clash Power +1.
   PL: Umiejętności nakładające moc efektu [Laceration], licznik efektu [Laceration] lub specjalne Krwawienie: siła starcia +1.
479. [Dar E.G.O [9159] — opis skrócony] 합 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9159].simpleDesc[abilityID=9159].simpleDesc
   (powtórzenie elementu 472 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
480. [Dar E.G.O [9161] — nazwa] 치성
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9161].name
   limit: do 40 znaków
   EN: Devotion
   PL: Żarliwe modły
481. [Dar E.G.O [9161] — opis] 턴 시작 시, [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n속도가 가장 빠른 아군 1명의 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 더하기 코인 스킬의 코인 위력 +1, 피해량 +50%\n- 빼기 코인 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n[Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬의 최종 위력 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9161].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Laceration] Potency, Count, or 'Unique Bleed'. (except E.G.O Skills; except Backup Units)\n\n1 ally with the fastest Speed) Plus Coin Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed': Coin Power +1, damage dealt +50%\n- Minus Coin Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nFinal Power +1 to all Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed'.
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc efektu [Laceration], licznik efektu [Laceration] lub specjalne Krwawienie, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nU 1 najszybszego sojusznika umiejętności z monetami dodatnimi nakładające moc, licznik efektu [Laceration] lub spec. Krwawienie: moc monety +1, obrażenia +50%\n- Dla monet ujemnych zamiast mocy monety moc bazowa +(4/liczba monet) (min. 1, z zaokrągleniem w dół)\n\nUmiejętności nakładające moc, licznik efektu [Laceration] lub specjalne Krwawienie: moc końcowa +1.
482. [Dar E.G.O [9161] — opis skrócony] 코인/기본 위력 증가, 피해량 +50%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9161].simpleDesc[abilityID=9161].simpleDesc
   limit: do 120 znaków
   EN: Gain Coin/Base Power and deals +50% damage
   PL: Większa moc monet/bazowa, obrażenia +50%
483. [Dar E.G.O [9161] — opis skrócony] [Laceration] 위력, 횟수 또는 특수 출혈을 부여하는 스킬의 최종 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9161].simpleDesc[abilityID=91611].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed' gain Final Power +1.
   PL: Umiejętności nakładające moc, licznik efektu [Laceration] lub spec. Krwawienie: moc końcowa +1
484. [Dar E.G.O [9165] — nazwa] 감합된 톱니바퀴
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9165].name
   limit: do 40 znaków
   EN: Interlocked Cogs
   PL: Zazębione koła
485. [Dar E.G.O [9165] — opis] 턴 시작 시, [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n이번 턴에 대상에게 [VibrationExplosion]을 6회 부여하였을 경우, 대상의 현재 체력 기준 0%에 새로운 흐트러짐 구간 추가 (전투 당 1회 발동).\n\n[Switch_Vibration], [FusionVibration] 시 [Vulnerable] 1 부여 (턴 당 최대 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9165].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration], [VibrationExplosion], [Switch_Vibration], [FusionVibration], [Vulnerable]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement; [Vulnerable] = 취약 / Fragile
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nWhen [VibrationExplosion] triggers on a target for the 6th time this turn, add an additional Stagger Threshold at 0% mark of their current HP (once per Encounter)\n\nInflict 1 [Vulnerable] when triggering [Switch_Vibration] or [FusionVibration] (once per turn)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nJeśli w tej turze nałożono na cel 6 razy [VibrationExplosion], przy 0% jego obecnego HP dodaje nowy próg przełamania (1 raz na walkę).\n\nPrzy efektach [Switch_Vibration], [FusionVibration] nakłada: [Vulnerable] 1 (maks. 1 raz na turę)
486. [Dar E.G.O [9165] — opis skrócony] 흐트러짐 구간 추가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9165].simpleDesc[abilityID=9165].simpleDesc
   limit: do 120 znaków
   EN: Add a new Stagger Threshold
   PL: Dodaje próg przełamania
487. [Dar E.G.O [9165] — opis skrócony] [Vulnerable] 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9165].simpleDesc[abilityID=91651].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: Inflict 1 [Vulnerable]
   PL: Nakłada: [Vulnerable] 1
488. [Dar E.G.O [9169] — nazwa] 가시오랏줄
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9169].name
   limit: do 40 znaków
   EN: Thorny Rope Cuffs
   PL: Cierniste pęta
489. [Dar E.G.O [9169] — opis] 턴 시작 시, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n전투 중 적의 [Burst] 횟수가 1 아래로 떨어질 때, [Burst] 횟수 대신 [Burst] 위력 20을 소모 ([Burst]이 20 미만이 될 경우, 효과 종료)\n\n전투 중 적중 시 적의 [Burst] 횟수가 1인 경우, [Burst] 횟수를 부여할 때 부여량 +1 (전투 당 2회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9169].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Burst] Potency or Count. (except E.G.O Skills; except Backup Units)\n\nWhen an enemy's [Burst] Count drops below 1 in combat, consume 20 [Burst] Potency instead of [Burst] Count (at less than 20 [Burst] Potency, however, the effect ends)\n\nOn Hit, when the target has 1 [Burst] Count in combat, inflict +1 more [Burst] Count (2 times per Encounter)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc lub licznik efektu [Burst], działa przez całą walkę (bez E.G.O i rezerwowych)\n\nGdy w walce licznik efektu [Burst] wroga spadłby poniżej 1, zamiast licznika zużywa moc efektu [Burst] 20 (gdy [Burst] spada poniżej 20, efekt się kończy)\n\nGdy przy trafieniu licznik efektu [Burst] wroga wynosi 1, nakładany licznik efektu [Burst] +1 (2 razy na walkę)
490. [Dar E.G.O [9169] — opis skrócony] 파열 횟수 대신 파열 위력 소모
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9169].simpleDesc[abilityID=9169].simpleDesc
   limit: do 120 znaków
   EN: Consume Rupture Potency in place of Count
   PL: Zamiast licznika Rozerwania zużywa moc Rozerwania
491. [Dar E.G.O [9169] — opis skrócony] 파열 횟수 부여량 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9169].simpleDesc[abilityID=91691].simpleDesc
   limit: do 120 znaków
   EN: Inflict +1 more Rupture Count
   PL: Nakładany licznik Rozerwania +1
492. [Dar E.G.O [9174] — nazwa] 뒤엉킨 뼛조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9174].name
   limit: do 40 znaków
   EN: Tangled Bones
   PL: Splątane odłamki kości
493. [Dar E.G.O [9174] — opis] 턴 시작 시, [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, [Sinking]을 보유한 적(환상체일 경우, 모든 부위)들이 (직전 턴에 피격을 받아 소모한 [Sinking] 횟수/3)만큼 [Sinking] 횟수를 다시 얻음.\n\n기본 스킬 적중 대상의 정신력이 0 미만일 경우(정신력이 없을 경우 우울 내성이 1.5 이상일 때), ([Sinking] 위력/10)만큼 우울 속성 피해를 입힘 (최소 피해 1, 해당 효과는 턴 당 10회 발동 가능)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9174].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Sinking] Potency, Count, or 'Unique Sinking'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: enemies with [Sinking](for Abnormalities, all Parts) regain ([Sinking] Count lost on hit last turn / 3) [Sinking] Count.\n\nIf the Base Attack Skill hits against a target with less than 0 SP(for enemies that are Non-SP units, if they have 1.5+ Gloom Resist.), inflict ([Sinking] Potency / 10) Gloom Affinity damage (min 1, 10 times per turn for this effect)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc lub licznik efektu [Sinking] albo specjalne Zatonięcie, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nNa początku tury wrogowie z efektem [Sinking] (u Anomalii: wszystkie części) odzyskują licznik efektu [Sinking] równy (licznik zużyty przez przyjęte ciosy w poprzedniej turze/3).\n\nJeśli Poczytalność celu trafionego bazową umiejętnością jest poniżej 0 (bez Poczytalności: odporność na Przygnębienie 1,5 lub wyższa), zadaje obrażenia od Przygnębienia równe ([Sinking]/10) (min. 1, do 10 razy na turę)
494. [Dar E.G.O [9174] — opis skrócony] [Sinking] 횟수 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9174].simpleDesc[abilityID=9174].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Inflict [Sinking] Count
   PL: Wzrost licznika efektu [Sinking]
495. [Dar E.G.O [9174] — opis skrócony] 우울 속성 피해 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9174].simpleDesc[abilityID=91741].simpleDesc
   limit: do 120 znaków
   EN: Inflict Gloom Affinity damage
   PL: Zadaje obrażenia od Przygnębienia
496. [Dar E.G.O [9177] — nazwa] 어느 날의 기억
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9177].name
   limit: do 50 znaków
   EN: Recollection of a Certain Day
   PL: Wspomnienie pewnego dnia
497. [Dar E.G.O [9177] — opis] 스킬을 사용(E.G.O 스킬 제외)하여 [Breath] 위력 또는 [Breath] 횟수를 획득하는 인격이 사용하는 스킬 3의 최종 위력 +2
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9177].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Skill 3 for Identities that can gain [Breath] Potency or Count through Skills(except E.G.O Skills): Final Power +2
   PL: Tożsamości, które umiejętnościami (bez E.G.O) zyskują moc lub licznik efektu [Breath]: moc końcowa Umiejętności 3 +2
498. [Dar E.G.O [9177] — opis skrócony] 최종 위력 +2
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9177].simpleDesc[abilityID=9177].simpleDesc
   limit: do 120 znaków
   EN: Final Power +2
   PL: Moc końcowa +2
499. [Dar E.G.O [9179] — nazwa] 추억
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9179].name
   limit: do 40 znaków
   EN: Reminiscence
   PL: Reminiscencja
500. [Dar E.G.O [9179] — opis] 턴 시작 시, [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n스킬을 사용(E.G.O 스킬 제외)하여 [Breath] 위력 또는 [Breath] 횟수를 획득하는 인격이 사용하는 스킬 3의 더하기 코인 위력 +1.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n전투 시작 시, 무작위 아군 하나가 [Breath] 위력 3 얻음 (공격 스킬을 사용하여 [Breath] 횟수를 획득하는 인격을 우선으로 지정). 우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [Breath] 위력 3 얻고 [Breath] 횟수 2 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9179].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply or gain [Breath] Potency or Count. (except E.G.O Skills; except Backup Units)\n\nSkill 3 of Identities with Skills(except E.G.O Skills) that gain [Breath] Potency or Count: Plus Coin Power +1\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nCombat Start: a random ally gains 3 [Breath] Potency. (prioritizes Identities that gain [Breath] Count with their Attack Skills) Prioritizes allies with Gloom Affinity Attack Skills; they gain 3 [Breath] Potency and +2 [Breath] Count instead.
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające lub dające moc albo licznik efektu [Breath], działa przez całą walkę (bez E.G.O i rezerwowych)\n\nTożsamości, które umiejętnościami (bez E.G.O) zyskują moc lub licznik efektu [Breath]: moc monet dodatnich Umiejętności 3 +1.\n- Dla monet ujemnych zamiast tego moc bazowa +(4/liczba monet) (min. 1, z zaokrągleniem w dół)\n\nNa początku walki 1 losowy sojusznik zyskuje: [Breath] (moc 3) (najpierw Tożsamości zyskujące atakiem licznik efektu [Breath]). Pierwszeństwo mają sojusznicy z atakiem typu Przygnębienie, którzy zyskują: [Breath] (moc 3, licznik +2).
501. [Dar E.G.O [9179] — opis skrócony] 코인/기본 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9179].simpleDesc[abilityID=9179].simpleDesc
   limit: do 120 znaków
   EN: Gain Coin/Base Power
   PL: Większa moc monet/bazowa
502. [Dar E.G.O [9179] — opis skrócony] [Breath] 위력 3 얻음. 우울 속성 공격 스킬 보유 시, [Breath] 횟수 2 추가로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9179].simpleDesc[abilityID=91791].simpleDesc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
503. [Dar E.G.O [9182] — nazwa] 1B 타입 팔각 볼트
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9182].name
   limit: do 40 znaków
   EN: T-1B Octagonal Bolt
   PL: Śruba ośmiokątna typu 1B
504. [Dar E.G.O [9182] — opis] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, 아군이 ([Charge] 횟수/10)만큼 [AttackDmgUp]를 얻음 (최대 2, 올림하여 처리. 특수 충전을 포함)\n\n턴 종료 시 [ChargeForceField]이 없으면, [ChargeForceField] 1 얻음.\n\n각 인격마다 [Charge] 횟수를 20 소모할 때 [Charge] 위력 1 얻음. (전투당 인격별로 2회, 특수 충전은 적용되지 않음)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9182].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [AttackDmgUp], [ChargeForceField]
   znaczenie tagów: [Charge] = 충전 / Charge; [AttackDmgUp] = 피해량 증가 / Damage Up; [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: all allies gain ([Charge] Count/ 10) [AttackDmgUp]. (max 2, rounded up; including 'Unique Charge')\n\nTurn End: allies without [ChargeForceField] gain 1 [ChargeForceField].\n\nEach Identity gains 1 [Charge] Potency every time they consume 20 [Charge] Count. (2 times per Identity per Encounter; Unique Charge does not interact with this effect)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku dające licznik efektu [Charge] lub specjalny Ładunek, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nNa początku tury sojusznicy zyskują: [AttackDmgUp] w liczbie (licznik efektu [Charge]/10) (maks. 2, z zaokrągleniem w górę, wliczając specjalny Ładunek)\n\nJeśli na koniec tury brak [ChargeForceField], zyskuje: [ChargeForceField] 1.\n\nKażda Tożsamość za każde 20 zużytego licznika efektu [Charge] zyskuje: [Charge] 1. (2 razy na walkę na Tożsamość, bez specjalnego Ładunku)
505. [Dar E.G.O [9182] — opis skrócony] ([Charge] 횟수/10)만큼 [AttackDmgUp]를 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9182].simpleDesc[abilityID=9182].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge], [AttackDmgUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Gain ([Charge] Count / 10) [AttackDmgUp]
   PL: Zyskuje: [AttackDmgUp] (licznik efektu [Charge]/10)
506. [Dar E.G.O [9182] — opis skrócony] [ChargeForceField] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9182].simpleDesc[abilityID=91821].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ChargeForceField]
   znaczenie tagów: [ChargeForceField] = 충전 역장 / Charge Barrier
   EN: Gain 1 [ChargeForceField]
   PL: Zyskuje: [ChargeForceField] 1
507. [Dar E.G.O [9182] — opis skrócony] [Charge] 위력 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9182].simpleDesc[abilityID=91822].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Gain 1 [Charge] Potency
   PL: Zyskuje: [Charge] 1
508. [Dar E.G.O [9185] — nazwa] 리베이트 토큰
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9185].name
   limit: do 40 znaków
   EN: Rebate Token
   PL: Żeton rabatowy
509. [Dar E.G.O [9185] — opis] 상점에서 강화 진행 시, 20% 확률로 소모한 비용을 돌려받음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9185].desc
   limit: do 120 znaków
   EN: 20% chance to get the Cost refunded when Enhancing in a Shop.
   PL: Przy ulepszaniu w sklepie 20% szans na zwrot kosztu.
510. [Dar E.G.O [9186] — nazwa] 신상품 팜플렛
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9186].name
   limit: do 40 znaków
   EN: New Release Pamphlet
   PL: Broszura nowości
511. [Dar E.G.O [9186] — opis] 상점에서 새로고침 진행 시, 20% 확률로 소모한 비용을 돌려받음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9186].desc
   limit: do 120 znaków
   EN: 20% chance to get the Cost refunded when Refreshing in a Shop.
   PL: Przy odświeżaniu sklepu 20% szans na zwrot kosztu.
512. [Dar E.G.O [9187] — nazwa] 특별 카탈로그
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9187].name
   limit: do 40 znaków
   EN: Special Catalogue
   PL: Katalog specjalny
513. [Dar E.G.O [9187] — opis] 전투 보상 카드 등장 수 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9187].desc
   limit: do 120 znaków
   EN: Number of Encounter Reward Card Choices +1
   PL: Liczba kart nagród po walce +1
514. [Dar E.G.O [9188] — nazwa] 사전 예약 할인권
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9188].name
   limit: do 40 znaków
   EN: Pre-order Discount
   PL: Zniżka z przedsprzedaży
515. [Dar E.G.O [9188] — opis] 상점에서 일반 새로 고침 비용 30% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9188].desc
   limit: do 120 znaków
   EN: Shop Regular Refresh Cost -30%
   PL: Koszt zwykłego odświeżenia w sklepie -30%
516. [Dar E.G.O [9189] — nazwa] 리뉴얼 굿즈
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9189].name
   limit: do 40 znaków
   EN: Renewed Merch
   PL: Gadżety w nowej odsłonie
517. [Dar E.G.O [9189] — opis] 상점에서 E.G.O 기프트 강화 비용 30% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9189].desc
   limit: do 120 znaków
   EN: Shop E.G.O Gift Enhance Cost -30%
   PL: Koszt ulepszania E.G.O Giftów w sklepie -30%
518. [Dar E.G.O [9190] — nazwa] 체험형 플랜 가이드
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9190].name
   limit: do 40 znaków
   EN: Trial Plan Guide
   PL: Przewodnik po planie próbnym
519. [Dar E.G.O [9190] — opis] 상점에서 스킬 교체 비용 30% 감소 (스킬 관측 비용 제외)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9190].desc
   limit: do 120 znaków
   EN: Shop Skill Replacement Cost -30% (excluding Skill Search fee)
   PL: Koszt wymiany umiejętności w sklepie -30% (bez kosztu Obserwacji Umiejętności)
520. [Dar E.G.O [9191] — nazwa] 프레스티지 카드
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9191].name
   limit: do 40 znaków
   EN: Prestige Card
   PL: Karta prestiżowa
521. [Dar E.G.O [9191] — opis] 상점에서 E.G.O 기프트 구매 비용 30% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9191].desc
   limit: do 120 znaków
   EN: Shop E.G.O Gift Purchase Cost -30%
   PL: Koszt zakupu E.G.O Giftów w sklepie -30%
522. [Dar E.G.O [9991] — nazwa] 어두운 잔영
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9991].name
   limit: do 40 znaków
   EN: Dark Vestige
   PL: Mroczny powidok
523. [Dar E.G.O [9991] — opis] 1등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9991].desc
   limit: do 120 znaków
   EN: Counts as a Tier 1 E.G.O Gift. Can be sold at a Shop or be used as an ingredient for Fusion.
   PL: Liczy się jako E.G.O Gift rangi 1; można go sprzedać w sklepie lub użyć jako składnika w syntezie.
524. [Dar E.G.O [9992] — nazwa] 아스라한 잔영
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9992].name
   limit: do 40 znaków
   EN: Faint Vestige
   PL: Nikły powidok
525. [Dar E.G.O [9992] — opis] 2등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9992].desc
   limit: do 120 znaków
   EN: Counts as a Tier 2 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako E.G.O Gift rangi 2; można go sprzedać w sklepie lub użyć jako składnika w syntezie.
526. [Dar E.G.O [9993] — nazwa] 빛나는 잔영
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9993].name
   limit: do 40 znaków
   EN: Twinkling Vestige
   PL: Jasny powidok
527. [Dar E.G.O [9993] — opis] 3등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9993].desc
   limit: do 120 znaków
   EN: Counts as a Tier 3 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako E.G.O Gift rangi 3; można go sprzedać w sklepie lub użyć jako składnika w syntezie.
528. [Dar E.G.O [9994] — nazwa] 찬란한 잔영
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9994].name
   limit: do 40 znaków
   EN: Brilliant Vestige
   PL: Olśniewający powidok
529. [Dar E.G.O [9994] — opis] 4등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9994].desc
   limit: do 120 znaków
   EN: Counts as a Tier 4 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako E.G.O Gift rangi 4; można go sprzedać w sklepie lub użyć jako składnika w syntezie.
530. [Dar E.G.O [9995] — nazwa] 달의 잔영
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9995].name
   limit: do 40 znaków
   EN: Lunar Vestige
   PL: Księżycowy powidok
531. [Dar E.G.O [9995] — opis] 5등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9995].desc
   limit: do 120 znaków
   EN: Counts as a Tier 5 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako E.G.O Gift rangi 5; można go sprzedać w sklepie lub użyć jako składnika w syntezie.
532. [Dar E.G.O [9192] — nazwa] 덧붙인 반창고
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9192].name
   limit: do 40 znaków
   EN: Layered Bandages
   PL: Naklejony plaster
533. [Dar E.G.O [9192] — opis] 턴 종료 시, 출혈을 보유한 아군 중 가장 체력이 적은 인격이 자신의 최대 체력의 5%만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9192].desc
   limit: do 120 znaków
   EN: Turn End: among allies with Bleed, the Identity with the least HP heals 5% of their max HP.
   PL: Na koniec tury Tożsamość z efektem Krwawienia z najniższym HP odzyskuje 5% swojego maks. HP.
534. [Dar E.G.O [9192] — opis skrócony] 출혈 보유 아군 체력 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9192].simpleDesc[abilityID=9192].simpleDesc
   limit: do 120 znaków
   EN: Heal 1 ally with Bleed
   PL: Sojusznik z Krwawieniem odzyskuje HP
535. [Dar E.G.O [19192] — nazwa] 덧붙인 반창고+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19192].name
   limit: do 40 znaków
   EN: Layered Bandages+
   PL: Naklejony plaster+
536. [Dar E.G.O [19192] — opis] 턴 종료 시, 출혈을 보유한 아군 중 가장 체력이 적은 인격 <style="upgradeHighlight">2명</style>이 자신의 최대 체력의 5%만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19192].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>
   EN: Turn End: among allies with Bleed, <style="upgradeHighlight">two</style> Identities with the least HP heal 5% of their max HP.
   PL: Koniec tury: <style="upgradeHighlight">2</style> Tożsamości z Krwawieniem o najniższym HP odzyskują po 5% maks. HP.
537. [Dar E.G.O [19192] — opis skrócony] 출혈 보유 아군 2명 체력 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19192].simpleDesc[abilityID=19192].simpleDesc
   limit: do 120 znaków
   EN: Heal 2 allies with Bleed
   PL: 2 sojuszników z Krwawieniem odzyskuje HP
538. [Dar E.G.O [9193] — nazwa] 닳고 닳은 숫돌
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9193].name
   limit: do 40 znaków
   EN: Overused Whetstone
   PL: Starta do cna osełka
539. [Dar E.G.O [9193] — opis] [편성 3번 인격 전용 효과]\n\n참격 스킬 공격 레벨 +(보유한 참격 기본 공격 스킬 수) (동일한 스킬은 하나로 계산, 최대 3).\n\n참격 내성이 약점(내성 1.0 초과, 흐트러짐 제외)인 적 공격 시, 참격 피해량 +(5+대상의 참격 내성 x10)% (최대 25%).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9193].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Effects apply only to the #3 Deployed Identity]\n\nSlash Skills gain +(# of Slash Base Attack Skills) Offense Level. (same Skills don't count twice; max 3)\n\nWhen attacking enemies Weak(greater than 1.0 Resist.; Staggered states don't count), to Slash, deal +(5 + (target's Slash Resist. x 10))% damage. (max 25%)
   PL: [Efekt tylko dla Tożsamości z 3. miejsca]\n\nPoziom Ataku umiejętności typu Cięcie +(liczba posiadanych bazowych ataków typu Cięcie) (identyczne liczą się raz, maks. 3).\n\nPrzy ataku na wroga słabego na Cięcie (odporność powyżej 1,0, poza przełamaniem) obrażenia od Cięcia +(5 + odporność celu na Cięcie x 10)% (maks. 25%).
540. [Dar E.G.O [9193] — opis skrócony] 참격 스킬 공격 레벨 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9193].simpleDesc[abilityID=9193].simpleDesc
   limit: do 120 znaków
   EN: Slash Skills gain Offense Level
   PL: Wzrost Poziomu Ataku typu Cięcie
541. [Dar E.G.O [9193] — opis skrócony] 참격 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9193].simpleDesc[abilityID=91931].simpleDesc
   limit: do 120 znaków
   EN: Deal more Slash damage
   PL: Wzrost Obrażeń od Cięcia
542. [Dar E.G.O [9194] — nazwa] 짧은 케인 소드
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9194].name
   limit: do 40 znaków
   EN: Short Cane Sword
   PL: Krótki miecz w lasce
543. [Dar E.G.O [9194] — opis] 참격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 세븐 협회 소속 인격은 관통, 타격 기본 공격 스킬에도 효과 적용\n\n스테이지 시작 시, 세븐 협회 소속 인격이 (자신을 제외한 다른 세븐 협회 소속 인격 수/2)만큼 합 위력 증가 얻음 (버림하여 처리, 최대 2).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9194].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When winning a Clash with a Slash Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Seven Association Identities: above effect applies to Pierce and Blunt Base Attack Skills as well\n\nEncounter Start: Seven Association Identities gain (# of other Seven Association Identities / 2) Clash Power Up (rounded down; max 2)
   PL: Po wygraniu starcia bazową umiejętnością ataku typu Cięcie nakłada na cel na następną turę: Spadek Poziomu Obrony 2 (1 raz na turę na Tożsamość, nie kumuluje się na tym samym wrogu).\n- U Tożsamości Stowarzyszenia Seven działa też dla bazowych ataków typu Przebicie i Uderzenie.\n\nNa początku etapu Tożsamości Stowarzyszenia Seven zyskują Wzrost Siły Starcia o (liczba innych Tożsamości Seven/2) (z zaokrągleniem w dół, maks. 2).
544. [Dar E.G.O [9194] — opis skrócony] 적에게 방어 레벨 감소 부여. 세븐 협회 인격은 자신의 합 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9194].simpleDesc[abilityID=9193].simpleDesc
   limit: do 120 znaków
   EN: Inflict Defense Level Down. Seven Association Identities gain Clash Power
   PL: Nakłada Spadek Poziomu Obrony. Seven zyskują Wzrost Siły Starcia
545. [Dar E.G.O [9194] — opis skrócony] 합 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9194].simpleDesc[abilityID=91931].simpleDesc
   limit: do 120 znaków
   EN: Clash Power Up
   PL: Wzrost Siły Starcia
546. [Dar E.G.O [19194] — nazwa] 짧은 케인 소드+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19194].name
   limit: do 40 znaków
   EN: Short Cane Sword+
   PL: Krótki miecz w lasce+
547. [Dar E.G.O [19194] — opis] 참격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 세븐 협회 소속 인격은 관통, 타격 기본 공격 스킬에도 효과가 적용<style="upgradeHighlight">되고 약점 분석 추가로 부여</style>\n\n<style="upgradeHighlight">홀수 번째 턴 시작 시</style>, 세븐 협회 소속 인격이 (자신을 제외한 다른 세븐 협회 소속 인격 수/2)만큼 합 위력 증가 얻음 (버림하여 처리, 최대 2).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19194].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: When winning a Clash with a Slash Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Seven Association Identities: above effect applies to Pierce and Blunt Base Attack Skills as well, <style="upgradeHighlight">and inflict Weakness Analyzed as well</style>\n\n<style="upgradeHighlight">Odd-numbered Turn Start</style>: Seven Association Identities gain (# of other Seven Association Identities / 2) Clash Power Up (rounded down; max 2)
   PL: Po wygraniu starcia bazową umiejętnością ataku typu Cięcie nakłada na cel na następną turę: Spadek Poziomu Obrony 2 (1 raz na turę na Tożsamość, nie kumuluje się na tym samym wrogu).\n- U Tożsamości Stowarzyszenia Seven działa też dla bazowych ataków typu Przebicie i Uderzenie <style="upgradeHighlight">i dodatkowo nakłada Analizę Słabości</style>\n\n<style="upgradeHighlight">Na początku każdej nieparzystej tury</style> Tożsamości Stowarzyszenia Seven zyskują Wzrost Siły Starcia o (liczba innych Tożsamości Seven/2) (z zaokrągleniem w dół, maks. 2).
548. [Dar E.G.O [19194] — opis skrócony] 적에게 방어 레벨 감소 부여. 세븐 협회 인격은 자신의 합 위력 증가, 약점 분석 추가로 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19194].simpleDesc[abilityID=19193].simpleDesc
   limit: do 150 znaków
   EN: Inflict Defense Level Down. Seven Association Identities gain Clash Power and inflict Weakness Analyzed as well
   PL: Nakłada Spadek Poziomu Obrony. Seven: Wzrost Siły Starcia i Analiza Słabości
549. [Dar E.G.O [19194] — opis skrócony] 합 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19194].simpleDesc[abilityID=191931].simpleDesc
   (powtórzenie elementu 545 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
550. [Dar E.G.O [29194] — nazwa] 짧은 케인 소드++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29194].name
   limit: do 40 znaków
   EN: Short Cane Sword++
   PL: Krótki miecz w lasce++
551. [Dar E.G.O [29194] — opis] 참격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 세븐 협회 소속 인격은 관통, 타격 기본 공격 스킬에도 효과가 적용되고 약점 분석, <style="upgradeHighlight">합 위력 감소 1</style> 추가로 부여\n\n<style="upgradeHighlight">턴 시작 시</style>, 세븐 협회 소속 인격이 (자신을 제외한 다른 세븐 협회 소속 인격 수/2)만큼 합 위력 증가 얻음 (버림하여 처리, 최대 2). <style="upgradeHighlight">합 승리 시 해당 스킬의 피해량 +20%.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29194].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: When winning a Clash with a Slash Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Seven Association Identities: above effect applies to Pierce and Blunt Base Attack Skills as well, and inflict Weakness Analyzed and 1<style="upgradeHighlight"> Clash Power Down</style> as well\n\n<style="upgradeHighlight">Turn Start</style>: Seven Association Identities gain (# of other Seven Association Identities / 2) Clash Power Up. (rounded down; max 2) <style="upgradeHighlight">On Clash Win, deal +20% damage with the Skill.</style>
   PL: Po wygraniu starcia bazową umiejętnością ataku typu Cięcie nakłada na cel na następną turę: Spadek Poziomu Obrony 2 (1 raz na turę na Tożsamość, nie kumuluje się na tym samym wrogu).\n- U Tożsamości Stowarzyszenia Seven działa też dla bazowych ataków typu Przebicie i Uderzenie i dodatkowo nakłada Analizę Słabości, <style="upgradeHighlight">Spadek Siły Starcia 1</style>\n\n<style="upgradeHighlight">Na początku tury</style> Tożsamości Stowarzyszenia Seven zyskują Wzrost Siły Starcia o (liczba innych Tożsamości Seven/2) (z zaokrągleniem w dół, maks. 2). <style="upgradeHighlight">Po wygranym starciu obrażenia tej umiejętności +20%.</style>
552. [Dar E.G.O [29194] — opis skrócony] 적에게 방어 레벨 감소 부여. 세븐 협회 인격은 자신의 합 위력 증가, 약점 분석 추가로 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29194].simpleDesc[abilityID=29193].simpleDesc
   (powtórzenie elementu 548 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [Dar E.G.O [29194] — opis skrócony] 합 위력 증가, 스킬 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29194].simpleDesc[abilityID=291931].simpleDesc
   limit: do 120 znaków
   EN: Clash Power Up, deal +20% damage
   PL: Wzrost Siły Starcia, obrażenia umiejętności +20%
554. [Dar E.G.O [9195] — nazwa] 구름무늬 호리병
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9195].name
   limit: do 40 znaków
   EN: Cloudpattern Gourd Bottle
   PL: Tykwa w chmurne wzory
555. [Dar E.G.O [9195] — opis] 참격 유형인 스킬 1의 합 위력 +1, 적중 시 공격 레벨 감소 2 부여.\n- 흑운회 소속 인격은 효과가 변경되어, 참격 유형인 모든 기본 공격 스킬에 효과 적용\n\n흑운회 소속 인격이 턴 시작 시 위력 증가 1을 얻음. 기본 공격 스킬을 사용하여 적중 시 출혈 위력, 출혈 횟수를 부여할 때마다 호흡 위력 1 얻음 (인격 별로 턴 당 최대 4).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9195].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Slash Attack Type Skill 1: Clash Power +1, inflict 2 Offense Level Down On Hit.\n- For Kurokumo Clan Identities: the above effects apply to all Slash Attack Type Base Attack Skills instead\n\nTurn Start: Kurokumo Clan Identities gain 1 Power Up; when inflicting Bleed Potency or Count On Hit with a Base Attack Skill, gain 1 Poise Potency (4 times per turn per Identity)
   PL: Umiejętność 1 typu Cięcie: siła starcia +1, przy trafieniu nakłada Spadek Poziomu Ataku 2.\n- U Tożsamości Klanu Kurokumo efekt się zmienia: działa na wszystkie bazowe ataki typu Cięcie\n\nTożsamości Klanu Kurokumo na początku tury zyskują Wzrost Mocy 1. Za każde nałożenie mocy lub licznika Krwawienia przy trafieniu bazową umiejętnością zyskują moc Oddechu 1 (maks. 4 na turę na Tożsamość).
556. [Dar E.G.O [9195] — opis skrócony] 합 위력 +1, 적중시 공격 레벨 감소 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9195].simpleDesc[abilityID=9195].simpleDesc
   limit: do 120 znaków
   EN: Clash Power +1, inflict Offense Level Down On Hit
   PL: Siła starcia +1, przy trafieniu Spadek Poziomu Ataku
557. [Dar E.G.O [9195] — opis skrócony] 위력 증가 1 얻음, 출혈을 부여할 때마다 호흡 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9195].simpleDesc[abilityID=91951].simpleDesc
   limit: do 120 znaków
   EN: Gain 1 Power Up; gain Poise when inflicting Bleed
   PL: Zyskuje Wzrost Mocy 1, za nakładanie Krwawienia zyskuje Oddech
558. [Dar E.G.O [19195] — nazwa] 구름무늬 호리병+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19195].name
   limit: do 40 znaków
   EN: Cloudpattern Gourd Bottle+
   PL: Tykwa w chmurne wzory+
559. [Dar E.G.O [19195] — opis] 참격 유형인 스킬 1의 합 위력 +1, 적중 시 공격 레벨 감소 2 부여.\n- 흑운회 소속 인격은 효과가 변경되어, 참격 유형 <style="upgradeHighlight">또는 색욕 속성</style>인 모든 기본 공격 스킬에 효과 적용\n\n흑운회 소속 인격이 턴 시작 시 위력 증가 1을 얻음. 기본 공격 스킬을 사용하여 적중 시 출혈 위력, 출혈 횟수를 부여할 때마다 호흡 위력 1 얻음 (인격 별로 턴 당 최대 <style="upgradeHighlight">6</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19195].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: Slash Attack Type Skill 1: Clash Power +1, inflict 2 Offense Level Down On Hit.\n- For Kurokumo Clan Identities: the above effects apply to all Slash Attack Type <style="upgradeHighlight">or Lust Affinity</style> Base Attack Skills instead\n\nTurn Start: Kurokumo Clan Identities gain 1 Power Up; when inflicting Bleed Potency or Count On Hit with a Base Attack Skill, gain 1 Poise Potency (<style="upgradeHighlight">6</style> times per turn per Identity)
   PL: Umiejętność 1 typu Cięcie: siła starcia +1, przy trafieniu nakłada Spadek Poziomu Ataku 2.\n- U Tożsamości Klanu Kurokumo efekt się zmienia: działa na wszystkie bazowe ataki typu Cięcie <style="upgradeHighlight">lub typu Żądza</style>\n\nTożsamości Klanu Kurokumo na początku tury zyskują Wzrost Mocy 1. Za każde nałożenie mocy lub licznika Krwawienia przy trafieniu bazową umiejętnością zyskują moc Oddechu 1 (maks. <style="upgradeHighlight">6</style> na turę na Tożsamość).
560. [Dar E.G.O [19195] — opis skrócony] 합 위력 +1, 적중시 공격 레벨 감소 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19195].simpleDesc[abilityID=19195].simpleDesc
   (powtórzenie elementu 556 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
561. [Dar E.G.O [19195] — opis skrócony] 위력 증가 1 얻음, 출혈을 부여할 때마다 호흡 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19195].simpleDesc[abilityID=191951].simpleDesc
   (powtórzenie elementu 557 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
562. [Dar E.G.O [29195] — nazwa] 구름무늬 호리병++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29195].name
   limit: do 40 znaków
   EN: Cloudpattern Gourd Bottle++
   PL: Tykwa w chmurne wzory++
563. [Dar E.G.O [29195] — opis] 참격 유형인 스킬 1의 합 위력 +1, 적중 시 공격 레벨 감소 2 부여.\n- 흑운회 소속 인격은 효과가 변경되어, <style="upgradeHighlight">모든</style> 기본 공격 스킬에 효과 적용\n\n흑운회 소속 인격이 턴 시작 시 위력 증가 1을 얻음. 기본 공격 스킬을 사용하여 적중 시 출혈 위력, 출혈 횟수를 부여할 때마다 호흡 위력 <style="upgradeHighlight">1~2</style> 얻음 (인격 별로 턴 당 최대 <style="upgradeHighlight">8</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29195].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: Slash Attack Type Skill 1: Clash Power +1, inflict 2 Offense Level Down On Hit.\n- For Kurokumo Clan Identities: the above effects apply to <style="upgradeHighlight">all</style> Base Attack Skills instead\n\nTurn Start: Kurokumo Clan Identities gain 1 Power Up; when inflicting Bleed Potency or Count On Hit with a Base Attack Skill, gain <style="upgradeHighlight">1~2</style> Poise Potency (<style="upgradeHighlight">8</style> times per turn per Identity)
   PL: Umiejętność 1 typu Cięcie: siła starcia +1, przy trafieniu nakłada Spadek Poziomu Ataku 2.\n- Tożsamości Klanu Kurokumo efekt działa na <style="upgradeHighlight">wszystkie</style> bazowe ataki\n\nTożsamości Klanu na początku tury zyskują Wzrost Mocy 1. Za każde nałożenie mocy lub licznika Krwawienia przy trafieniu bazową umiejętnością zyskują moc Oddechu <style="upgradeHighlight">1~2</style> (maks. <style="upgradeHighlight">8</style> na turę na Tożsamość).
564. [Dar E.G.O [29195] — opis skrócony] 합 위력 +1, 적중시 공격 레벨 감소 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29195].simpleDesc[abilityID=29195].simpleDesc
   (powtórzenie elementu 556 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
565. [Dar E.G.O [29195] — opis skrócony] 위력 증가 1 얻음, 출혈을 부여할 때마다 호흡 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29195].simpleDesc[abilityID=291951].simpleDesc
   (powtórzenie elementu 557 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Dar E.G.O [9196] — nazwa] 깨어진 대검
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9196].name
   limit: do 40 znaków
   EN: Broken Greatsword
   PL: Wyszczerbiony wielki miecz
567. [Dar E.G.O [9196] — opis] 참격 기본 공격 스킬의 합 위력 +2. 전투 시작 시, 자신을 제외하고 이번 턴에 참격 기본 공격 스킬을 사용하는 인격 수만큼 [AttackUp] 얻음 (최대 3).\n\n보유한 모든 기본 공격 스킬이 참격 유형인 아군이 턴 시작 시 [SlashDamageUp] 2 얻음 (강화되거나 특수 발동하는 경우 제외).\n\n가드 스킬 사용 시 (강화 방어 제외), [Protection] 1, [DefenseUp] 3 얻음 (인격 별로 턴 당 1회). 아군 인격이 이번 턴 동안 적에게 단일 대상 공격 스킬로 적중당하여 체력 또는 보호막 피해를 2회 받을 때마다 다음 턴에 [DefenseUp] 1 얻음 (최대 3)\n\n츠바이 협회 소속 인격이 턴 시작 시 [Enhancement] 2, [SlashResultUp] 1 얻고 자신을 제외한 다른 츠바이 협회 소속 인격 수만큼 [DefenseUp] 2 얻음 (최대 8)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9196].desc
   limit: do 1010 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [SlashDamageUp], [Protection], [DefenseUp], [Enhancement], [SlashResultUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [Protection] = 보호 / Protection; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [Enhancement] = 공격 위력 증가 / Attack Power Up; [SlashResultUp] = 참격 위력 증가 / Slash Power Up
   EN: Slash Base Attack Skills gain Clash Power +2. On Combat Start, gain [AttackUp] equal to the number of Identities who are using Slash base Attack Skills this turn. (max 3)\n\nAllies with Slash Attack Type for all of their base Attack Skills gain 2 [SlashDamageUp] at Turn Start. (except for Empowered Skills or Skills that need unique conditionals)\n\nWhen using Guard(except Power Guard), gain 1 [Protection] and 3 [DefenseUp] (once per Identity per turn). When, in a single turn, an allied Identity takes 2 instances of HP or Shield HP damage by getting attacked by enemy's single-target Attack Skill, gain 1 [DefenseUp] next turn (max 3)\n\nAt Turn Start, Zwei Association Identities gain 2 [Enhancement] and 1 [SlashResultUp]; then, gain 2 [DefenseUp] for every other Zwei Association Identity (max 8)
   PL: Bazowe ataki typu Cięcie: siła starcia +2. Na początku walki zyskuje: [AttackUp] równy liczbie innych Tożsamości używających w tej turze bazowego ataku typu Cięcie (maks. 3).\n\nSojusznicy, których wszystkie bazowe ataki są typu Cięcie, na początku tury zyskują: [SlashDamageUp] 2 (bez wzmocnień i specjalnych aktywacji).\n\nPrzy użyciu Gardy (bez wzmocnionej obrony) zyskuje: [Protection] 1, [DefenseUp] 3 (1 raz na turę na Tożsamość). Za każde 2 otrzymane w tej turze obrażenia HP lub Tarczy od pojedynczych ataków wroga na następną turę zyskuje: [DefenseUp] 1 (maks. 3)\n\nTożsamości Stowarzyszenia Zwei na początku tury zyskują: [Enhancement] 2, [SlashResultUp] 1 oraz [DefenseUp] 2 za każdą inną Tożsamość Zwei (maks. 8)
568. [Dar E.G.O [9196] — opis skrócony] 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9196].simpleDesc[abilityID=9196].simpleDesc
   limit: do 120 znaków
   EN: Gain Offense Level Up
   PL: Zyskuje większy poziom ataku
569. [Dar E.G.O [9196] — opis skrócony] 방어 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9196].simpleDesc[abilityID=91961].simpleDesc
   limit: do 120 znaków
   EN: Gain Defense Level Up
   PL: Zyskuje Wzrost Poziomu Obrony
570. [Dar E.G.O [9196] — opis skrócony] 공격 위력 증가, 방어 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9196].simpleDesc[abilityID=91962].simpleDesc
   limit: do 120 znaków
   EN: Gain Attack Power Up & Defense Level Up
   PL: Zyskuje Wzrost Mocy Ataku i Wzrost Poziomu Obrony
571. [Dar E.G.O [9197] — nazwa] 고탄성강 신발
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9197].name
   limit: do 40 znaków
   EN: High-tensility Shoes
   PL: Buty ze stali sprężystej
572. [Dar E.G.O [9197] — opis] [편성 3번 인격 전용 효과]\n\n관통 스킬 공격 레벨 +(보유한 관통 기본 공격 스킬 수) (동일한 스킬은 하나로 계산, 최대 3).\n\n[Agility]을 3 이상 보유한 상태에서 적 공격 시, 관통 피해량 +(10+보유한 [Agility] 값 x 3)% (최대 25%).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9197].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: [Effects apply only to the #3 Deployed Identity]\n\nPierce Skills gain +(# of Pierce Base Attack Skills) Offense Level. (same Skills don't count twice; max 3)\n\nAt 3+ [Agility]: when attacking an enemy, deal +(10 + ([Agility] on self x 3))% more Pierce damage (max 25%).
   PL: [Efekt tylko dla Tożsamości z 3. miejsca]\n\nPoziom Ataku umiejętności typu Przebicie +(liczba posiadanych bazowych ataków typu Przebicie) (identyczne liczą się raz, maks. 3).\n\nPrzy ataku z efektem [Agility] o wartości co najmniej 3 obrażenia od Przebicia +(10 + wartość efektu [Agility] x 3)% (maks. 25%).
573. [Dar E.G.O [9197] — opis skrócony] 관통 스킬 공격 레벨 +(보유한 관통 기본 공격 스킬 수) (동일한 스킬은 하나로 계산, 최대 3).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9197].simpleDesc[abilityID=9197].simpleDesc
   limit: do 140 znaków
   EN: Pierce Skills gain +(# of Pierce Base Attack Skills) Offense Level. (same Skills don't count twice; max 3)
   PL: Poziom Ataku typu Przebicie +(liczba bazowych ataków typu Przebicie) (identyczne liczą się raz, maks. 3).
574. [Dar E.G.O [9197] — opis skrócony] 신속을 3 이상 보유한 상태에서 적 공격 시, 관통 피해량 +(10+보유한 신속 값 x 3)% (최대 25%)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9197].simpleDesc[abilityID=91971].simpleDesc
   limit: do 140 znaków
   EN: At 3+ Haste: when attacking an enemy, deal +(10 + (Haste on self x 3))% more Pierce damage (max 25%).
   PL: Przy ataku z Przyspieszeniem min. 3 obrażenia od Przebicia +(10 + Przyspieszenie x 3)% (maks. 25%)
575. [Dar E.G.O [9198] — nazwa] 증명의 깃털
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9198].name
   limit: do 40 znaków
   EN: Plume of Proof
   PL: Pióro dowodu
576. [Dar E.G.O [9198] — opis] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 1회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 2 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9198].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; does not stack against the same enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well.\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 2 Poise Potency On Hit (once per turn per Identity)
   PL: Po trafieniu po wygranym starciu bazową umiejętnością ataku typu Przebicie nakłada na cel na następną turę Spętanie 1 (1 raz na turę na Tożsamość, nie kumuluje się na tym samym wrogu).\n- Tożsamości Stowarzyszenia Cinq dodatkowo zyskują na następną turę Przyspieszenie 1 (1 raz na turę na Tożsamość)\n\nGdy Tożsamość Cinq po wygranym starciu trafi bazową umiejętnością wroga (u Anomalii: część) z własnym Wyzwaniem na Pojedynek, Ciosem w Punkt Witalny lub Skupionym atakiem, zyskuje moc Oddechu 2 (1 raz na turę na Tożsamość).
577. [Dar E.G.O [9198] — opis skrócony] 속박 부여, 섕크 인격은 추가로 신속 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9198].simpleDesc[abilityID=9198].simpleDesc
   limit: do 120 znaków
   EN: Inflict Bind; Cinq Assoc. Identities gain Haste as well
   PL: Nakłada Spętanie; Cinq zyskują też Przyspieszenie
578. [Dar E.G.O [9198] — opis skrócony] 호흡 위력 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9198].simpleDesc[abilityID=91981].simpleDesc
   limit: do 120 znaków
   EN: Gain Poise Potency
   PL: Zyskuje moc Oddechu
579. [Dar E.G.O [19198] — nazwa] 증명의 깃털+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19198].name
   limit: do 40 znaków
   EN: Plume of Proof+
   PL: Pióro dowodu+
580. [Dar E.G.O [19198] — opis] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 <style="upgradeHighlight">최대 2</style>).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 1회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 <style="upgradeHighlight">4</style> 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19198].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; <style="upgradeHighlight">max 2</style> per enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well. (once per turn per Identity)\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain <style="upgradeHighlight">4</style> Poise Potency On Hit (once per turn per Identity)
   PL: Po trafieniu po wygranym starciu bazową umiejętnością ataku typu Przebicie nakłada na cel na następną turę Spętanie 1 (1 raz na turę na Tożsamość, na tym samym wrogu <style="upgradeHighlight">maks. 2</style>).\n- Tożsamości Stowarzyszenia Cinq dodatkowo zyskują na następną turę Przyspieszenie 1 (1 raz na turę na Tożsamość)\n\nGdy Tożsamość Cinq po wygranym starciu trafi bazową umiejętnością wroga (u Anomalii: część) z własnym Wyzwaniem na Pojedynek, Ciosem w Punkt Witalny lub Skupionym atakiem, zyskuje moc Oddechu <style="upgradeHighlight">4</style> (1 raz na turę na Tożsamość).
581. [Dar E.G.O [19198] — opis skrócony] 속박 부여, 섕크 인격은 추가로 신속 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19198].simpleDesc[abilityID=19198].simpleDesc
   (powtórzenie elementu 577 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Dar E.G.O [19198] — opis skrócony] 호흡 위력 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19198].simpleDesc[abilityID=191981].simpleDesc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Dar E.G.O [29198] — nazwa] 증명의 깃털++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29198].name
   limit: do 40 znaków
   EN: Plume of Proof++
   PL: Pióro dowodu++
584. [Dar E.G.O [29198] — opis] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 최대 2).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 <style="upgradeHighlight">2</style>회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 4 얻음 (인격 별로 턴 당 <style="upgradeHighlight">2</style>회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29198].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; max 2 per enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well. (<style="upgradeHighlight">2</style> times per turn per Identity)\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 4 Poise Potency On Hit (<style="upgradeHighlight">2</style> times per turn per Identity)
   PL: Po trafieniu po wygranym starciu bazową umiejętnością ataku typu Przebicie nakłada na cel na następną turę Spętanie 1 (1 raz na turę na Tożsamość, na tym samym wrogu maks. 2).\n- Tożsamości Stowarzyszenia Cinq dodatkowo zyskują na następną turę Przyspieszenie 1 (<style="upgradeHighlight">2</style> razy na turę na Tożsamość)\n\nGdy Tożsamość Cinq po wygranym starciu trafi bazową umiejętnością wroga (u Anomalii: część) z własnym Wyzwaniem na Pojedynek, Ciosem w Punkt Witalny lub Skupionym atakiem, zyskuje moc Oddechu 4 (<style="upgradeHighlight">2</style> razy na turę na Tożsamość).
585. [Dar E.G.O [29198] — opis skrócony] 속박 부여, 섕크 인격은 추가로 신속 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29198].simpleDesc[abilityID=29198].simpleDesc
   (powtórzenie elementu 577 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
586. [Dar E.G.O [29198] — opis skrócony] 호흡 위력 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29198].simpleDesc[abilityID=291981].simpleDesc
   (powtórzenie elementu 578 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [Dar E.G.O [9199] — nazwa] 튿어진 소매
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9199].name
   limit: do 40 znaków
   EN: Torn Hems
   PL: Rozpruty rękaw
588. [Dar E.G.O [9199] — opis] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, 관통 유형인 모든 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 자신이 보유한 부정적인 효과 수만큼 [AttackUp]를 얻음 (최대 3).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9199].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to all Pierce Attack Type Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain (# of negative effects on self) [AttackUp]. (max 3)
   PL: Umiejętność 2 typu Przebicie: Poziom Ataku +2; przy najwyżej 2 monetach efekt jest wzmocniony: Poziom Ataku +2, siła starcia +(2/liczba monet).\n- U Tożsamości Sojuszu Wyzwolenia Techniki efekt się zmienia: działa na wszystkie bazowe ataki typu Przebicie\n\nTożsamości Sojuszu Wyzwolenia Techniki na początku tury zyskują: [AttackUp] o wartości równej liczbie negatywnych efektów na sobie (maks. 3).
589. [Dar E.G.O [9199] — opis skrócony] 공격 레벨 증가, 코인 수 2개 이하의 스킬은 추가로 합 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9199].simpleDesc[abilityID=9199].simpleDesc
   limit: do 120 znaków
   EN: Offense Level Up; Skills with 2 Coins or fewer gain Clash Power
   PL: Wzrost Poziomu Ataku; umiejętności z maks. 2 monetami: też siła starcia
590. [Dar E.G.O [9199] — opis skrócony] 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9199].simpleDesc[abilityID=91991].simpleDesc
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [Dar E.G.O [19199] — nazwa] 튿어진 소매+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19199].name
   limit: do 40 znaków
   EN: Torn Hems+
   PL: Rozpruty rękaw+
592. [Dar E.G.O [19199] — opis] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, 관통 유형 <style="upgradeHighlight">또는 탐식 속성</style>인 모든 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 <style="upgradeHighlight">(자신이 보유한 부정적인 효과 수 + 1)</style>만큼 [AttackUp]를 얻음 (최대 <style="upgradeHighlight">4</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19199].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to all Pierce Attack Type <style="upgradeHighlight">or Gluttony Affinity</style> Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain <style="upgradeHighlight">(# of negative effects on self + 1)</style> [AttackUp]. (max <style="upgradeHighlight">4</style>)
   PL: Umiejętność 2 typu Przebicie: Poziom Ataku +2; przy najwyżej 2 monetach efekt jest wzmocniony: Poziom Ataku +2, siła starcia +(2/liczba monet).\n- Tożsamości Sojuszu Wyzwolenia Techniki efekt działa na wszystkie bazowe ataki typu Przebicie <style="upgradeHighlight">lub typu Obżarstwo</style>\n\nTożsamości Sojuszu na początku tury zyskują: [AttackUp] o wartości <style="upgradeHighlight">(liczba negatywnych efektów na sobie + 1)</style> (maks. <style="upgradeHighlight">4</style>).
593. [Dar E.G.O [19199] — opis skrócony] 공격 레벨 증가, 코인 수 2개 이하의 스킬은 추가로 합 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19199].simpleDesc[abilityID=19199].simpleDesc
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
594. [Dar E.G.O [19199] — opis skrócony] 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19199].simpleDesc[abilityID=191991].simpleDesc
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
595. [Dar E.G.O [29199] — nazwa] 튿어진 소매++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29199].name
   limit: do 40 znaków
   EN: Torn Hems++
   PL: Rozpruty rękaw++
596. [Dar E.G.O [29199] — opis] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, <style="upgradeHighlight">모든</style> 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 <style="upgradeHighlight">합 위력 증가 1</style>,(자신이 보유한 부정적인 효과 중 가장 높은 수치의 값 +1)만큼 [AttackUp]를 얻음 (최대 <style="upgradeHighlight">5</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29199].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to <style="upgradeHighlight">all</style> Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain <style="upgradeHighlight">1 Clash Power Up</style> and (value of highest Stack among negative effects on self + 1) [AttackUp]. (max <style="upgradeHighlight">5</style>)
   PL: Umiejętność 2 typu Przebicie: Poziom Ataku +2; przy najwyżej 2 monetach efekt jest wzmocniony: Poziom Ataku +2, siła starcia +(2/liczba monet).\n- Tożsamości Sojuszu Wyzwolenia Techniki efekt działa na <style="upgradeHighlight">wszystkie</style> bazowe ataki\n\nTożsamości Sojuszu na początku tury zyskują: <style="upgradeHighlight">Wzrost Siły Starcia 1</style>, [AttackUp] o wartości (najwyższa wartość wśród negatywnych efektów na sobie +1) (maks. <style="upgradeHighlight">5</style>).
597. [Dar E.G.O [29199] — opis skrócony] 공격 레벨 증가, 코인 수 2개 이하의 스킬은 추가로 합 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29199].simpleDesc[abilityID=29199].simpleDesc
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [Dar E.G.O [29199] — opis skrócony] 합 위력 증가, 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29199].simpleDesc[abilityID=291991].simpleDesc
   limit: do 120 znaków
   EN: Gain Clash Power and Offense Level Up
   PL: Większa siła starcia; zyskuje Wzrost Poziomu Ataku
599. [Dar E.G.O [9200] — nazwa] 듀엘교본 3권
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].name
   limit: do 40 znaków
   EN: Dueling Manual Book 3
   PL: Podręcznik pojedynków, tom 3
600. [Dar E.G.O [9200] — opis] 관통 기본 공격 스킬의 합 위력 +2. 전투 시작 시, 자신을 제외하고 이번 턴에 관통 기본 공격 스킬을 사용하는 인격 수만큼 [AttackUp] 얻음 (최대 3).\n\n보유한 모든 기본 공격 스킬이 관통 유형인 아군이 턴 시작 시 [PenetrateDamageUp] 2 얻음 (강화되거나 특수 발동하는 경우 제외).\n\n회피 스킬 위력 +2. 아군 인격이 이번 턴 동안 회피를 2회 성공할 때마다 다음 턴에 [AttackDmgUp] 1 얻음 (최대 3).\n\n섕크 협회 소속 인격이 턴 시작 시 [PenetrateResultUp] 1, [PenetrateDamageUp] 2 얻음. 섕크 협회 소속 인격이 본인이 부여한 결투 선포, 점혈 또는 집중 공격을 보유한 적에게 기본 스킬로 공격 적중 시 피해를 입혔다면, 다음 턴에 [PenetrateDamageUp] 2, [Agility] 1 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].desc
   limit: do 1070 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [PenetrateDamageUp], [AttackDmgUp], [PenetrateResultUp], [Agility]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [PenetrateDamageUp] = 관통 피해량 증가 / Pierce DMG Up; [AttackDmgUp] = 피해량 증가 / Damage Up; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up; [Agility] = 신속 / Haste
   EN: Pierce Base Attack Skills gain Clash Power +2. On Combat Start, gain [AttackUp] equal to the number of Identities who are using Pierce base Attack Skills this turn. (max 3)\n\nAllies with Pierce Attack Type for all of their base Attack Skills gain 2 [PenetrateDamageUp] at Turn Start. (except for Empowered Skills or Skills that need unique conditionals)\n\nEvade Skill Power +2. Every time an allied Identity successfully Evades 2 times within a single turn, they gain 1 [AttackDmgUp] next turn (max 3)\n\nAt Turn Start, Cinq Association Identities gain 1 [PenetrateResultUp] and 2 [PenetrateDamageUp]; if a Cinq Association Identity, using Base Skills to attack, dealt damage On Hit against an enemy inflicted by their 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 2 [PenetrateDamageUp] and 1 [Agility] next turn. (once per Identity per turn)
   PL: Bazowe ataki typu Przebicie: siła starcia +2. Na początku walki zyskuje: [AttackUp] równy liczbie innych Tożsamości używających w tej turze bazowego ataku typu Przebicie (maks. 3).\n\nSojusznicy, których wszystkie bazowe ataki są typu Przebicie, na początku tury zyskują: [PenetrateDamageUp] 2 (bez wzmocnień i specjalnych aktywacji).\n\nUniki: moc +2. Za każde 2 udane w tej turze Uniki na następną turę zyskuje: [AttackDmgUp] 1 (maks. 3).\n\nTożsamości Stowarzyszenia Cinq na początku tury zyskują: [PenetrateResultUp] 1, [PenetrateDamageUp] 2. Gdy zadadzą bazową umiejętnością obrażenia wrogowi z własnym Wyzwaniem na Pojedynek, Ciosem w Punkt Witalny lub Skupionym atakiem, na następną turę zyskują: [PenetrateDamageUp] 2, [Agility] 1 (1 raz na turę na Tożsamość).
601. [Dar E.G.O [9200] — opis skrócony] 합 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].simpleDesc[abilityID=9200].simpleDesc
   (powtórzenie elementu 545 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [Dar E.G.O [9200] — opis skrócony] 관통 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].simpleDesc[abilityID=92001].simpleDesc
   limit: do 120 znaków
   EN: Pierce DMG Up
   PL: Wzrost Obrażeń od Przebicia
603. [Dar E.G.O [9200] — opis skrócony] 회피 스킬 위력 증가. 회피 3회 성공시마다 관통 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].simpleDesc[abilityID=92002].simpleDesc
   limit: do 120 znaków
   EN: Gain Evade Skill Power. Gain Pierce DMG Up after every 3 successful Evade
   PL: Większa moc Uników. Za każde 3 udane Uniki większe obrażenia od Przebicia
604. [Dar E.G.O [9200] — opis skrócony] 관통 위력 증가, 관통 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].simpleDesc[abilityID=92003].simpleDesc
   limit: do 120 znaków
   EN: Gain Pierce Power Up and deal more Pierce damage
   PL: Wzrost Mocy Przebicia i obrażeń od Przebicia
605. [Dar E.G.O [9201] — nazwa] 차원분리수거함
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9201].name
   limit: do 40 znaków
   EN: Dimensional Recycle Bin
   PL: Kosz na odpady międzywymiarowe
606. [Dar E.G.O [9201] — opis] [편성 3번 인격 전용 효과]\n\n타격 스킬 공격 레벨 +(보유한 타격 기본 공격 스킬 수) (동일한 스킬은 하나로 계산, 최대 3).\n\n스킬을 사용하여 적 공격 시 다른 스킬을 [Discard]하였다면, 타격 피해량 +(10+버린 스킬의 등급 x5)% (가장 높은 등급으로 계산, 최대 25%).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9201].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [Discard]
   znaczenie tagów: [Discard] = 버림 / Discard
   EN: [Effects apply only to the #3 Deployed Identity]\n\nBlunt Skills gain (# of Blunt Base Attack Skills) Offense Level. (same Skills don't count twice; max 3)\n\nWhen using a Skill to attack an enemy, if a different Skill was [Discard]ed, deal +(10 + (rank of the Discarded Skill x 5))% more Blunt damage. (if multiple were discarded, take the highest value; max 25%)
   PL: [Efekt tylko dla Tożsamości z 3. miejsca]\n\nPoziom Ataku umiejętności typu Uderzenie +(liczba posiadanych bazowych ataków typu Uderzenie) (identyczne liczą się raz, maks. 3).\n\nJeśli przy ataku umiejętnością wywołano [Discard] innej umiejętności, obrażenia od Uderzenia +(10 + ranga odrzuconej x 5)% (liczy się najwyższa ranga, maks. 25%).
607. [Dar E.G.O [9201] — opis skrócony] 타격 스킬의 공격 레벨 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9201].simpleDesc[abilityID=9201].simpleDesc
   limit: do 120 znaków
   EN: Blunt Skills gain Offense Level
   PL: Wzrost Poziomu Ataku typu Uderzenie
608. [Dar E.G.O [9201] — opis skrócony] 타격 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9201].simpleDesc[abilityID=92011].simpleDesc
   limit: do 120 znaków
   EN: Deal more Blunt damage
   PL: Wzrost Obrażeń od Uderzenia
609. [Dar E.G.O [9202] — nazwa] 포켓 암기 노트
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9202].name
   limit: do 40 znaków
   EN: Pocket Flashcards
   PL: Kieszonkowy notes do wkuwania
610. [Dar E.G.O [9202] — opis] 타격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 디에치 협회 소속 인격은 참격, 관통 기본 공격 스킬에도 효과가 적용되고 방어 레벨 감소 1 추가로 부여\n\n디에치 협회 소속 인격이 버림 스킬을 사용하여 자신의 스킬을 버렸다면, 다음 턴 시작 시 버린 스킬의 등급만큼 공격 레벨 증가 얻음 (가장 높은 등급으로 계산, 최대 3).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9202].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When winning a Clash with a Blunt Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Dieci Association Identities: above effect applies to Slash and Pierce Base Attack Skills as well; inflict 1 additional Defense Level Down\n\nIf a Dieci Association Identity Discarded their own Skill using a Discard Skill, gain (rank of the Discarded Skill) Offense Level Up at the next Turn Start. (if multiple are discarded, take the highest value; max 3)
   PL: Po wygraniu starcia bazową umiejętnością ataku typu Uderzenie nakłada na cel na następną turę: Spadek Poziomu Obrony 2 (1 raz na turę na Tożsamość, nie kumuluje się na tym samym wrogu).\n- U Tożsamości Stowarzyszenia Dieci działa też dla bazowych ataków typu Cięcie i Przebicie i dodatkowo nakłada Spadek Poziomu Obrony 1\n\nGdy Tożsamość Dieci odrzuci własną umiejętność umiejętnością z Odrzuceniem, na początku następnej tury zyskuje Wzrost Poziomu Ataku równy randze odrzuconej umiejętności (liczy się najwyższa ranga, maks. 3).
611. [Dar E.G.O [9202] — opis skrócony] 다음 턴에 방어 레벨 감소 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9202].simpleDesc[abilityID=9202].simpleDesc
   limit: do 120 znaków
   EN: Inflict Defense Level Down next turn
   PL: Nakłada na następną turę Spadek Poziomu Obrony
612. [Dar E.G.O [9202] — opis skrócony] 다음 턴에 버린 스킬의 등급만큼 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9202].simpleDesc[abilityID=92021].simpleDesc
   limit: do 120 znaków
   EN: Gain (rank of the Discarded Skill) Offense Level Up
   PL: Na następną turę Wzrost Poziomu Ataku równy randze odrzuconej umiejętności
613. [Dar E.G.O [19202] — nazwa] 포켓 암기 노트+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19202].name
   limit: do 40 znaków
   EN: Pocket Flashcards+
   PL: Kieszonkowy notes do wkuwania+
614. [Dar E.G.O [19202] — opis] 타격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 디에치 협회 소속 인격은 참격, 관통 기본 공격 스킬에도 효과가 적용되고 방어 레벨 감소 1 추가로 부여\n\n디에치 협회 소속 인격이 버림 스킬을 사용하여 자신의 스킬을 버렸다면, 다음 턴 시작 시 <style="upgradeHighlight">(버린 스킬의 등급 + 1)</style>만큼 공격 레벨 증가 얻음 (가장 높은 등급으로 계산, 최대 <style="upgradeHighlight">4</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19202].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: When winning a Clash with a Blunt Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Dieci Association Identities: above effect applies to Slash and Pierce Base Attack Skills as well; inflict 1 additional Defense Level Down\n\nIf a Dieci Association Identity Discarded their own Skill using a Discard Skill, gain <style="upgradeHighlight">(rank of the Discarded Skill + 1)</style> Offense Level Up at the next Turn Start. (if multiple are discarded, take the highest value; max <style="upgradeHighlight">4</style>)
   PL: Po wygraniu starcia bazową umiejętnością ataku typu Uderzenie nakłada na cel na następną turę: Spadek Poziomu Obrony 2 (1 raz na turę na Tożsamość, nie kumuluje się na tym samym wrogu).\n- U Tożsamości Stowarzyszenia Dieci działa też dla bazowych ataków typu Cięcie i Przebicie i dodatkowo nakłada Spadek Poziomu Obrony 1\n\nGdy Tożsamość Dieci odrzuci własną umiejętność umiejętnością z Odrzuceniem, na początku następnej tury zyskuje Wzrost Poziomu Ataku równy <style="upgradeHighlight">(ranga odrzuconej + 1)</style> (liczy się najwyższa ranga, maks. <style="upgradeHighlight">4</style>).
615. [Dar E.G.O [19202] — opis skrócony] 다음 턴에 방어 레벨 감소 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19202].simpleDesc[abilityID=19202].simpleDesc
   (powtórzenie elementu 611 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
616. [Dar E.G.O [19202] — opis skrócony] 다음 턴에 버린 스킬의 등급만큼 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19202].simpleDesc[abilityID=192021].simpleDesc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
617. [Dar E.G.O [29202] — nazwa] 포켓 암기 노트++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29202].name
   limit: do 40 znaków
   EN: Pocket Flashcards++
   PL: Kieszonkowy notes do wkuwania++
618. [Dar E.G.O [29202] — opis] 타격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 디에치 협회 소속 인격은 참격, 관통 기본 공격 스킬에도 효과가 적용되고 방어 레벨 감소 1 추가로 부여\n\n디에치 협회 소속 인격이 버림 스킬을 사용하여 자신의 스킬을 버렸다면, 다음 턴 시작 시 <style="upgradeHighlight">(버린 스킬의 등급+2)</style>만큼 공격 레벨 증가 얻음 (가장 높은 등급으로 계산, 최대 <style="upgradeHighlight">5</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29202].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n
   EN: When winning a Clash with a Blunt Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Dieci Association Identities: above effect applies to Slash and Pierce Base Attack Skills as well; inflict 1 additional Defense Level Down\n\nIf a Dieci Association Identity Discarded their own Skill using a Discard Skill, gain <style="upgradeHighlight">(rank of the Discarded Skill + 2)</style> Offense Level Up at the next Turn Start. (if multiple are discarded, take the highest value; max <style="upgradeHighlight">5</style>)
   PL: Po wygraniu starcia bazową umiejętnością ataku typu Uderzenie nakłada na cel na następną turę: Spadek Poziomu Obrony 2 (1 raz na turę na Tożsamość, nie kumuluje się na tym samym wrogu).\n- U Tożsamości Stowarzyszenia Dieci działa też dla bazowych ataków typu Cięcie i Przebicie i dodatkowo nakłada Spadek Poziomu Obrony 1\n\nGdy Tożsamość Dieci odrzuci własną umiejętność umiejętnością z Odrzuceniem, na początku następnej tury zyskuje Wzrost Poziomu Ataku równy <style="upgradeHighlight">(ranga odrzuconej+2)</style> (liczy się najwyższa ranga, maks. <style="upgradeHighlight">5</style>).
619. [Dar E.G.O [29202] — opis skrócony] 다음 턴에 방어 레벨 감소 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29202].simpleDesc[abilityID=29202].simpleDesc
   (powtórzenie elementu 611 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
620. [Dar E.G.O [29202] — opis skrócony] 다음 턴에 버린 스킬의 등급만큼 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29202].simpleDesc[abilityID=292021].simpleDesc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [Dar E.G.O [9203] — nazwa] 차원지각변환체
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9203].name
   limit: do 50 znaków
   EN: Dimensional Perception Modifier
   PL: Przetwornik percepcji wymiarowej
622. [Dar E.G.O [9203] — opis] 타격 유형인 스킬 1, 스킬 2의 공격 레벨 +(코인 수-1) (최대 2)\n- 버림 효과가 있는 스킬일 경우 효과가 강화되어, 공격 레벨 +(코인 수) (최대 4)\n\n버림 스킬을 사용하여 자신의 스킬을 버렸다면, 다음 턴 시작 시 피해량 증가 1, 버린 스킬의 등급만큼 공격 레벨 증가 얻음 (인격 별로 턴 당 1회 적용되며 가장 높은 등급으로 계산, 최대 3).\n- 타격 유형 스킬을 버렸다면 효과가 강화되어, 타격 피해량 증가 1 추가로 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9203].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Blunt Attack Type Skill 1 & 2: Offense Level +(# of Coins - 1) (max 2)\n- Skills with Discard effects gain Offense Level +(# of Coins) instead (max 4)\n\nIf a unit used a Discard Skill to discard their Skill, gain 1 Damage Up and (rank of the Discarded Skill) Offense Level Up. (once per turn per Identity; if multiple were discarded, take the highest value; max 3)\n- If a Blunt Attack Type Skill was Discarded, gain 1 Blunt DMG Up as well
   PL: Umiejętności 1 i 2 typu Uderzenie: Poziom Ataku +(liczba monet-1) (maks. 2)\n- Umiejętność z efektem odrzucania: efekt wzmocniony, Poziom Ataku +(liczba monet) (maks. 4)\n\nPo odrzuceniu własnej umiejętności na początku następnej tury zyskuje Wzrost Obrażeń 1 i Wzrost Poziomu Ataku równy randze odrzuconej (1 raz na turę na Tożsamość, liczy się najwyższa ranga, maks. 3).\n- Odrzucona umiejętność typu Uderzenie: efekt wzmocniony, dodatkowo Wzrost Obrażeń od Uderzenia 1
623. [Dar E.G.O [9203] — opis skrócony] 공격 레벨 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9203].simpleDesc[abilityID=9203].simpleDesc
   limit: do 120 znaków
   EN: Gain Offense Level
   PL: Wzrost Poziomu Ataku
624. [Dar E.G.O [9203] — opis skrócony] 피해량 증가, 공격 레벨 증가 얻음. 타격 스킬을 버렸다면 타격 피해량 증가 추가로 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9203].simpleDesc[abilityID=92031].simpleDesc
   limit: do 130 znaków
   EN: Gain Damage Up and Offense Level Up. If a Blunt Skill was Discarded, gain Blunt DMG Up as well
   PL: Wzrost Obrażeń i Poziomu Ataku. Po odrzuceniu ataku Uderzeniem też Wzrost Obrażeń od Uderzenia
625. [Dar E.G.O [9204] — nazwa] 앙갚음 장부
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].name
   limit: do 40 znaków
   EN: The Book of Vengeance
   PL: Księga Zemsty
626. [Dar E.G.O [9204] — opis] 타격 기본 공격 스킬의 합 위력 +2. 전투 시작 시, 자신을 제외하고 이번 턴에 타격 기본 공격 스킬을 사용하는 인격 수만큼 [AttackUp] 얻음 (최대 3).\n\n보유한 모든 기본 공격 스킬이 타격 유형인 아군이 턴 시작 시 [HitDamageUp] 2 얻음 (강화되거나 특수 발동하는 경우 제외).\n\n반격 스킬 사용 시 (강화 반격 제외), 최대 체력의 7.5%만큼 보호막을 얻고 피해량 +20%. 반격 스킬 사용 중 피격 시 피해로 흐트러지지 않음 (인격 별로 전투당 1회).\n\n중지 소속 인격이 턴 시작 시 [HitResultUp] 1, [Endurance] 2 얻음. 중지 소속 인격이 반격 스킬 사용 시, 위의 반격 스킬 강화 효과가 전투당 2회 발동하고 반격 스킬의 피해량이 +40%로 강화됨.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [HitDamageUp], [HitResultUp], [Endurance]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up; [HitResultUp] = 타격 위력 증가 / Blunt Power Up; [Endurance] = 수비 위력 증가 / Defense Power Up
   EN: Blunt Base Attack Skills gain Clash Power +2. On Combat Start, gain [AttackUp] equal to the number of Identities who are using Blunt base Attack Skills this turn. (max 3)\n\nAllies with Blunt Attack Type for all of their base Attack Skills gain 2 [HitDamageUp] at Turn Start. (except for Empowered Skills or Skills that need unique conditionals)\n\nWhen using a Counter Skill(except Power Counters), gain 7.5% of this unit's max HP as Shield HP and deal +20% damage. Cannot be Staggered by damage when using a Counter Skill (once per Identity per Encounter)\n\nAt Turn Start, The Middle Identities gain 1 [HitResultUp] and 2 [Endurance]; when The Middle Identity uses a Counter Skill, the above Counter Skill enhancement activates twice per Encounter and deals +40% damage instead.
   PL: Bazowe ataki typu Uderzenie: siła starcia +2. Na początku walki zyskuje: [AttackUp] równy liczbie innych Tożsamości używających w tej turze bazowego ataku typu Uderzenie (maks. 3).\n\nSojusznicy, których wszystkie bazowe ataki są typu Uderzenie, na początku tury zyskują: [HitDamageUp] 2 (bez wzmocnień i specjalnych aktywacji).\n\nPrzy użyciu Kontry (bez wzmocnionej) zyskuje Tarczę równą 7,5% maks. HP, obrażenia +20%. Obrażenia przyjęte podczas Kontry nie przełamują (1 raz na walkę na Tożsamość).\n\nTożsamości Środkowego Palca na początku tury zyskują: [HitResultUp] 1, [Endurance] 2. Ich Kontra korzysta z powyższego wzmocnienia 2 razy na walkę, a jej obrażenia +40%.
627. [Dar E.G.O [9204] — opis skrócony] 합 위력, 공격 레벨 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].simpleDesc[abilityID=9204].simpleDesc
   limit: do 120 znaków
   EN: Gain Clash Power and Offense Level Up
   PL: Większa siła starcia i Poziom Ataku
628. [Dar E.G.O [9204] — opis skrócony] 타격 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].simpleDesc[abilityID=92041].simpleDesc
   limit: do 120 znaków
   EN: Gain Blunt DMG Up
   PL: Wzrost Obrażeń od Uderzenia
629. [Dar E.G.O [9204] — opis skrócony] 반격 스킬 사용시 피해로 흐트러지지 않음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].simpleDesc[abilityID=92042].simpleDesc
   limit: do 120 znaków
   EN: Cannot be Staggered from damage when counterattacking
   PL: Obrażenia przyjęte podczas Kontry nie przełamują
630. [Dar E.G.O [9204] — opis skrócony] 타격 위력 증가, 수비 위력 증가, 반격 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].simpleDesc[abilityID=92042#2].simpleDesc
   limit: do 120 znaków
   EN: Gain Blunt DMG Up, Defense Power Up, and deal more damage with Counterattacks
   PL: Wzrost Mocy Uderzenia i Obrony, większe obrażenia Kontry

## Dar E.G.O: EGOgift_MirrorDungeon_2
- plik gry: `EGOgift_MirrorDungeon_2.json`

631. [Dar E.G.O [9156] — nazwa] 만년 화롯불
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9156].name
   limit: do 40 znaków
   EN: Decamillennial Hearthflame
   PL: Wieczny żar paleniska
632. [Dar E.G.O [9156] — opis] 턴 종료시, [Combustion] 횟수를 3 이상 보유한 적이 [Combustion]을 1회 더 발동함 ([Combustion] 횟수 1 감소)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9156].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Turn End: enemies with 3+ [Combustion] Count activates [Combustion] one more time (reduce [Combustion] Count by 1)
   PL: Na koniec tury wrogowie z licznikiem efektu [Combustion] min. 3 wywołują [Combustion] jeszcze raz (licznik efektu [Combustion] -1)
633. [Dar E.G.O [9158] — nazwa] 훔쳐온 불꽃
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].name
   limit: do 40 znaków
   EN: Purloined Flame
   PL: Skradziony płomień
634. [Dar E.G.O [9158] — opis] 턴 시작 시, [Combustion] 및 특수 화상을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n스킬(E.G.O 스킬 포함) 적중 시 대상의 [Combustion] 횟수가 3 이상이면, 대상의 [Combustion]을 1회 발동함. ([Combustion] 횟수 1 감소, 스킬당 1회 발동)\n\n턴 종료시, [Combustion] 횟수를 3 이상 보유한 적이 [Combustion]을 1회 더 발동함 ([Combustion] 횟수 1 감소)\n\n[Combustion] 상태인 적이 사망하였을 경우(환상체일 경우, 본체 사망 시), 남은 [Combustion] 위력 수치만큼을 다음 턴 시작 시 [Combustion] 위력 수치가 제일 적은 적 중 하나에게 부여.\n\n턴 시작 시 [Combustion] 상태인 적에게 이번 턴 동안 [AttackDown] 4 부여\n\n[Combustion]을 보유한 적이 사망하였을 경우, 다음 턴 시작시, [Combustion] 부여 스킬을 보유한 아군 (사망한 적의 [Combustion] 위력/15)명이 [AttackDmgUp] 2 얻음. (턴 당 1회 발동)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].desc
   limit: do 1240 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [AttackDown], [AttackDmgUp]
   znaczenie tagów: [Combustion] = 화상 / Burn; [AttackDown] = 공격 레벨 감소 / Offense Level Down; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Combustion] or 'Unique Burn'. (except E.G.O Skills; except Backup Units)\n\nOn Hit with a Skill(including E.G.O Skills): if the target has 3+ [Combustion] Count, activate [Combustion] once on the target. (target loses 1 [Combustion] Count; activates once per Skill)\n\nTurn End: targets with 3+ [Combustion] Count activates [Combustion] one more time (target loses 1 [Combustion] Count)\n\nIf a target with [Combustion] is defeated(for Abnormalities, when the Core is defeated), inflict its remaining [Combustion] Potency to one of the enemies with the least [Combustion] Potency at the next Turn Start.\n\nTurn Start: for this turn, inflict 4 [AttackDown] to enemies with [Combustion]\n\nIf a target with [Combustion] is defeated, at the next Turn Start, (defeated enemy's [Combustion] Potency / 15) allies with Skills that inflict [Combustion] gain 2 [AttackDmgUp]. (once per turn)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające [Combustion] i specjalne Oparzenie, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nPrzy trafieniu umiejętnością (też E.G.O), jeśli licznik efektu [Combustion] celu wynosi min. 3, wywołuje [Combustion] celu 1 raz. (licznik efektu [Combustion] -1, 1 raz na umiejętność)\n\nNa koniec tury wrogowie z licznikiem efektu [Combustion] min. 3 wywołują [Combustion] jeszcze raz (licznik efektu [Combustion] -1)\n\nGdy zginie wróg z efektem [Combustion] (u Anomalii: Korpus), na początku następnej tury pozostała moc efektu [Combustion] przechodzi na wroga z najniższą mocą efektu [Combustion].\n\nNa początku tury na wrogów z efektem [Combustion] nakłada na tę turę: [AttackDown] 4\n\nGdy zginie wróg z efektem [Combustion], na początku następnej tury (moc efektu [Combustion] zmarłego/15) sojuszników z umiejętnościami nakładającymi [Combustion] zyskuje: [AttackDmgUp] 2. (1 raz na turę)
635. [Dar E.G.O [9158] — opis skrócony] [Combustion] 1회 발동
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].simpleDesc[abilityID=9158].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Activate [Combustion] once
   PL: Wywołuje [Combustion] 1 raz
636. [Dar E.G.O [9158] — opis skrócony] [Combustion] 1회 추가 발동
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].simpleDesc[abilityID=91581].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Activate [Combustion] 1 more time
   PL: Wywołuje [Combustion] dodatkowo 1 raz
637. [Dar E.G.O [9158] — opis skrócony] 사망한 적의 남은 화상 위력 수치만큼 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].simpleDesc[abilityID=91582].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Inflict [Combustion] Potency equal to (remaining [Combustion] Stack on defeated enemy)
   PL: Nakłada moc efektu [Combustion] równą Oparzeniu pozostałemu po zmarłym
638. [Dar E.G.O [9158] — opis skrócony] [AttackDown] 4 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].simpleDesc[abilityID=91583].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDown]
   znaczenie tagów: [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: Inflict 4 [AttackDown]
   PL: Nakłada: [AttackDown] 4
639. [Dar E.G.O [9158] — opis skrócony] [AttackDmgUp] 2 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].simpleDesc[abilityID=91583#2].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Gain 2 [AttackDmgUp]
   PL: Zyskuje: [AttackDmgUp] 2
640. [Dar E.G.O [9160] — nazwa] 찢어진 피주머니
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9160].name
   limit: do 40 znaków
   EN: Ruptured Blood Sac
   PL: Rozdarty bukłak krwi
641. [Dar E.G.O [9160] — opis] 아군이 합 승리 시, 적의 [Laceration]을 1회 발동시키고, [Laceration] 횟수 1 감소 (턴 당 3회 발동)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9160].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: On ally Clash Win: activate the enemy's [Laceration] once and reduce [Laceration] Count by 1 (3 times per turn)
   PL: Gdy sojusznik wygra starcie, wywołuje [Laceration] wroga 1 raz i zmniejsza licznik efektu [Laceration] o 1 (3 razy na turę)
642. [Dar E.G.O [9160] — opis skrócony] 출혈 1회 발동 (출혈 횟수 1 감소)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9160].simpleDesc[abilityID=9160].simpleDesc
   limit: do 120 znaków
   EN: Activate Bleed once (reduce Bleed Count by 1)
   PL: Wywołuje Krwawienie 1 raz (licznik -1)
643. [Dar E.G.O [9162] — nazwa] 출혈성 쇼크
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].name
   limit: do 40 znaków
   EN: Hemorrhagic Shock
   PL: Wstrząs krwotoczny
644. [Dar E.G.O [9162] — opis] 턴 시작 시, [Laceration] 및 특수 출혈을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n아군이 합 승리 시, 적의 [Laceration]을 1회 발동시키고, [Laceration] 횟수 1 감소 (아군 1명당 턴 당 1회)\n\n적이 [Laceration] 피해로 흐트러질 수 있으며, 적이 합 진행 중 [Laceration] 피해로 흐트러지면, 적의 남은 코인 수만큼 [Laceration]을 발동시키고, 발동한 횟수만큼 [Laceration] 횟수 감소 \n\n모든 적이 [Laceration]이 부여되어 있으면 방어 레벨 2 감소. 턴 종료 시 ([Laceration]이 발동한 횟수 X 2)만큼 다음 턴에 [DefenseDown]를 얻음 (최대 20)\n\n스킬 효과로 [Laceration] 위력 또는 특수 출혈을 부여할 때마다 대상에게 [Laceration] 위력 3, [Laceration] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].desc
   limit: do 1070 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [DefenseDown]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Laceration] or 'Unique Bleed'. (except E.G.O Skills; except Backup Units)\n\nOn ally Clash Win: activate the enemy's [Laceration] once and reduce [Laceration] Count by 1 (once per turn for each ally)\n\nEnemies become Staggerable by [Laceration] Damage; if an enemy gets Staggered due to [Laceration] damage mid-Clash, activate [Laceration] (# of remaining enemy Coins) times and reduce [Laceration] Count by (# of [Laceration] activations)\n\nIf all enemies have [Laceration], they lose 2 Defense Levels. At Turn End, inflict (# of [Laceration] activations x 2) [DefenseDown] next turn (max 20)\n\nWhen inflicting [Laceration] Potency or 'Unique Bleed' with Skill effects, inflict 3 [Laceration] Potency and +1 [Laceration] Count on the target
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające [Laceration] lub specjalne Krwawienie, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nPo wygranym starciu sojusznika wywołuje [Laceration] wroga 1 raz, licznik efektu [Laceration] -1 (1 raz na turę na sojusznika)\n\nObrażenia od efektu [Laceration] mogą przełamać wroga; jeśli przełamią go w trakcie starcia, wywołuje [Laceration] tyle razy, ile zostało mu monet, i tyle odejmuje od licznika efektu [Laceration]\n\nGdy wszyscy wrogowie mają efekt [Laceration], Poziom Obrony -2. Na koniec tury zyskują na następną: [DefenseDown] o wartości (liczba wywołań [Laceration] x 2) (maks. 20)\n\nZa każde nałożenie mocy efektu [Laceration] lub specjalnego Krwawienia umiejętnością nakłada na cel: [Laceration] (moc 3, licznik 1)
645. [Dar E.G.O [9162] — opis skrócony] 합 승리 시, 적의 출혈 1회 발동 (출혈 횟수 1 감소)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].simpleDesc[abilityID=9162].simpleDesc
   limit: do 120 znaków
   EN: On Clash Win, activate Bleed on the target once (reduce Bleed Count by 1)
   PL: Po wygranym starciu wywołuje Krwawienie wroga 1 raz (licznik -1)
646. [Dar E.G.O [9162] — opis skrócony] 합 종료 후 남은 코인 수만큼 적의 출혈 발동 (발동한 횟수 만큼 출혈 횟수 감소)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].simpleDesc[abilityID=91621].simpleDesc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: After Clashing, activate the enemy's [Laceration] (# of remaining Coins on self) times and reduce [Laceration] Count by (# of [Laceration] activations)
   PL: Po starciu wywołuje efekt Krwawienie wroga za każdą pozostałą monetę
647. [Dar E.G.O [9162] — opis skrócony] (출혈이 발동한 횟수 X 2)만큼 방어 레벨 감소 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].simpleDesc[abilityID=91622].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration], [DefenseDown]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Inflict (# of [Laceration] activations x 2) [DefenseDown] (max 20)
   PL: Zyskuje: Spadek Poziomu Obrony (wywołania efektu Krwawienie x 2)
648. [Dar E.G.O [9162] — opis skrócony] 출혈 위력 3, 출혈 횟수 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].simpleDesc[abilityID=91623].simpleDesc
   limit: do 120 znaków
   EN: Inflict 3 Bleed Potency and +1 Bleed Count
   PL: Nakłada Krwawienie (moc 3, licznik 1)
649. [Dar E.G.O [9163] — nazwa] 보석 진동자
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9163].name
   limit: do 40 znaków
   EN: Gemstone Oscillator
   PL: Klejnotowy rezonator
650. [Dar E.G.O [9163] — opis] [Vibration] 횟수를 소모한 스킬로 합 승리시, 대상에게 [Vibration]이 없다면 대상의 [Vibration] 횟수 2 증가.\n\n해당 공격 스킬을 포함하여 나태 공명 3 이상이면, 대신 대상의 [Vibration] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9163].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When winning a Clash with a Skill that consumed [Vibration] Count: if the target does not have [Vibration], inflict +2 [Vibration] Count\n\nAt 3+ Sloth Reson. including this Skill, inflict +3 [Vibration] Count instead
   PL: Po wygraniu starcia umiejętnością zużywającą licznik efektu [Vibration], jeśli cel nie ma [Vibration], licznik efektu [Vibration] celu +2.\n\nPrzy rezonansie Lenistwa 3 lub wyższym (z tą umiejętnością) zamiast tego licznik efektu [Vibration] celu +3
651. [Dar E.G.O [9163] — opis skrócony] 진동 횟수를 소모하는 스킬로 합 승리 시, 대상의 [Vibration] 횟수 2 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9163].simpleDesc[abilityID=9163].simpleDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When winning a Clash with a Skill that consumed [Vibration] Count, inflict +2 [Vibration] Count
   PL: Po wygranym starciu umiejętnością zużywającą licznik efektu [Vibration]: licznik efektu Drżenie celu +2
652. [Dar E.G.O [9163] — opis skrócony] 진동 횟수를 소모하는 스킬 포함 나태 공명 3 이상으로 합 승리 시, 대상의 [Vibration] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9163].simpleDesc[abilityID=91631].simpleDesc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When winning a Clash with a Skill that consumed [Vibration] Count and is a part of a 3+ Sloth Reson.: inflict +3 [Vibration] Count
   PL: Jak wyżej przy rezonansie Lenistwa 3+: licznik efektu [Vibration] celu +3
653. [Dar E.G.O [9164] — nazwa] 흔들리는 술통
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].name
   limit: do 40 znaków
   EN: Wobbling Keg
   PL: Chwiejąca się beczka
654. [Dar E.G.O [9164] — opis] 턴 시작 시, 자신의 [Vibration] 횟수가 8 이상이면 합 위력 +1\n\n자신의 [Vibration] 횟수를 소모하는 스킬로 적을 처치하거나 흐트러짐 상태로 만들었으면, (소모한 [Vibration] 횟수 / 4)만큼 자신의 [Vibration] 횟수 증가 (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Turn Start: at 8+ [Vibration] Count, Clash Power +1\n\nWhen defeating or Staggering an enemy with a Skill that consumes [Vibration] Count on self: gain +([Vibration] Count consumed / 4) [Vibration] Count (once per Skill)
   PL: Na początku tury, jeśli własny licznik efektu [Vibration] wynosi min. 8, siła starcia +1\n\nPo zabiciu lub przełamaniu wroga umiejętnością zużywającą własny licznik efektu [Vibration] własny licznik efektu [Vibration] +(zużyty licznik / 4) (1 raz na umiejętność)
655. [Dar E.G.O [9164] — opis skrócony] 자신의 진동 횟수가 8 이상이면, 합 위력 +1
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].simpleDesc[abilityID=9164].simpleDesc
   limit: do 120 znaków
   EN: At 8+ Tremor Count, Clash Power +1
   PL: Przy własnym liczniku Drżenia min. 8 siła starcia +1
656. [Dar E.G.O [9164] — opis skrócony] 진동 횟수를 소모하는 스킬로 적을 처치하거나 흐트러트리면, 자신의 진동 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].simpleDesc[abilityID=91641].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When winning a Clash with a Skill that consumes [Vibration] Count: gain [Vibration] Count
   PL: Po zabiciu/przełamaniu umiejętnością zużywającą licznik efektu Drżenie licznik rośnie
657. [Dar E.G.O [9166] — nazwa] 진원점
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9166].name
   limit: do 40 znaków
   EN: Epicenter
   PL: Epicentrum
658. [Dar E.G.O [9166] — opis] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외. 인격이 스스로 [Vibration] 횟수를 얻는 경우에는 발동 x)\n\n자신의 [Vibration] 횟수를 소모한 스킬로 합 승리시, 대상에게 [Vibration] 이 없다면 대상의 [Vibration] 횟수 3 증가\n\n턴 시작 시 합 위력이 (자신의 [Vibration] 횟수/5)만큼 증가. (최대 3)\n\n자신의 [Vibration] 횟수를 소모하는 스킬을 사용했을 때, 적 처치 혹은 흐트러짐 상태로 만들경우 (소모한 [Vibration] 횟수 / 2)만큼 자신의 [Vibration] 횟수 증가  (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9166].desc
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency or Count. (except E.G.O Skills; except Backup Units)\n(If an Identity only has Attack Skills that gain [Vibration] Count on self, this E.G.O Gift does not activate for them)\n\nWhen winning a Clash with a Skill that consumed [Vibration] Count on self: if the target does not have [Vibration], inflict +3 [Vibration] Count\n\nTurn Start: gain Clash Power +([Vibration] Count on self / 5) (max 3)\n\nWhen using a Skill that consumes [Vibration] Count on self: if the target is defeated or Staggered, gain +([Vibration] Count consumed / 2) [Vibration] Count (once per Skill)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc lub licznik efektu [Vibration], działa przez całą walkę (bez E.G.O i rezerwowych; nie liczy się samo zyskiwanie licznika efektu [Vibration] przez Tożsamość)\n\nPo wygraniu starcia umiejętnością zużywającą własny licznik efektu [Vibration], jeśli cel nie ma [Vibration], licznik efektu [Vibration] celu +3\n\nNa początku tury siła starcia +(własny licznik efektu [Vibration]/5) (maks. 3)\n\nPo zabiciu lub przełamaniu wroga umiejętnością zużywającą własny licznik efektu [Vibration] własny licznik efektu [Vibration] +(zużyty licznik / 2) (1 raz na umiejętność)
659. [Dar E.G.O [9166] — opis skrócony] 자신의 [Vibration] 횟수를 소모한 스킬로 합 승리시, 대상에게 [Vibration] 이 없다면 대상의 [Vibration] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9166].simpleDesc[abilityID=9166].simpleDesc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When winning a Clash with a Skill that consumed [Vibration] Count on self: if the target does not have [Vibration], inflict +3 [Vibration] Count
   PL: Po wygraniu starcia umiejętnością zużywającą własny licznik efektu [Vibration]: cel bez [Vibration] dostaje licznik efektu [Vibration] +3
660. [Dar E.G.O [9166] — opis skrócony] 턴 시작 시 합 위력이 (자신의 [Vibration] 횟수/5)만큼 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9166].simpleDesc[abilityID=91661].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Turn Start: gain ([Vibration] Count on self / 5) Clash Power
   PL: Na początku tury siła starcia +(własny licznik efektu [Vibration]/5)
661. [Dar E.G.O [9166] — opis skrócony] 진동 횟수를 소모하는 스킬로 적을 처치하거나 흐트러트리면, 자신의 진동 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9166].simpleDesc[abilityID=91662].simpleDesc
   (powtórzenie elementu 656 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
662. [Dar E.G.O [9167] — nazwa] 무진팔방종
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].name
   limit: do 40 znaków
   EN: Omnivibro-octovecti-bell
   PL: Dzwon ośmiu stron bez kresu
663. [Dar E.G.O [9167] — opis] 턴 시작 시, [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외. 인격이 스스로 [Vibration] 횟수를 얻는 경우에는 발동 x)\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하거나 자신의 [Vibration] 횟수를 소모하는 스킬로 합 승리 시 남은 코인만큼 대상에게 [Vibration] 위력 부여. 자신의 진동 횟수 증가 (스킬당 자신의 진동 횟수 최대 3 증가). 대상에게 [Vibration]이 없으면, 대상의 [Vibration] 횟수 3 증가.\n\n턴 시작 시 [ParryingResultUp]를 1 + (자신의 [Vibration] 횟수/5)만큼 얻음. (최대 3)\n\n자신의 [Vibration] 횟수를 소모하는 스킬을 사용했을 때, 적 처치 혹은 흐트러짐 상태로 만들경우 (소모한 [Vibration] 횟수 / 2)만큼 자신의 [Vibration] 횟수 증가 (스킬당 1회)\n\n스킬의 피해량 +(자신이 소모한 [Vibration] 횟수 + 적이 보유한 [Vibration] 위력 + 5)% (E.G.O 스킬 제외, 최대 50%)\n대상에게 [VibrationNesting]이 있을 때, 그 대상에게 중첩되지 않은 유형의 [Vibration]으로 [Switch_Vibration], [FusionVibration]을 사용하면, 턴 종료 시 대상이 보유한 [VibrationNesting]을 다음 턴까지 연장함
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].desc
   limit: do 1640 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration], [ParryingResultUp], [VibrationNesting], [Switch_Vibration], [FusionVibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [ParryingResultUp] = 합 위력 증가 / Clash Power Up; [VibrationNesting] = 진동 - 중첩 / Tremor - Superposition; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n(If an Identity only has Attack Skills that gain [Vibration] Count on self, this E.G.O Gift does not activate for them)\n\nWhen winning a Clash with a Skill that inflicts [Vibration] Potency or Count, or consumes [Vibration] Count on self: inflict (# of remaining Coins) [Vibration] Potency against the target and gain (# of remaining Coins) Tremor Count (max +3 Tremor Count gained per Skill). If the target does not have [Vibration], inflict +3 [Vibration] Count\n\nTurn Start: gain (1 + ([Vibration] Count on self / 5)) [ParryingResultUp]. (max 3)\n\nWhen using a Skill that consumes [Vibration] Count on self: when defeating or Staggering a target, gain ([Vibration] Count consumed / 2) [Vibration] Count (once per Skill)\n\nSkills deal +([Vibration] consumed on self + [Vibration] Potency on the enemy + 5)% damage (except E.G.O Skills; max 50%)\nWhen the target has [VibrationNesting], when triggering either [Switch_Vibration] or [FusionVibration] against the enemy with a type of [Vibration] they don't have in their [VibrationNesting], extend the [VibrationNesting] on target at Turn End to the next turn
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc lub licznik efektu [Vibration] albo specjalne Drżenie, działa przez całą walkę (bez E.G.O i rezerwowych; nie liczy się samo zyskiwanie licznika efektu [Vibration] przez Tożsamość)\n\nPo wygraniu starcia umiejętnością nakładającą moc/licznik efektu [Vibration] lub zużywającą własny licznik nakłada na cel moc efektu [Vibration] równą liczbie pozostałych monet. Własny licznik Drżenia rośnie (maks. o 3 na umiejętność). Cel bez [Vibration]: licznik efektu [Vibration] celu +3.\n\nNa początku tury zyskuje: [ParryingResultUp] 1 + (własny licznik efektu [Vibration]/5). (maks. 3)\n\nPo zabiciu lub przełamaniu wroga umiejętnością zużywającą własny licznik efektu [Vibration] własny licznik efektu [Vibration] +(zużyty licznik / 2) (1 raz na umiejętność)\n\nObrażenia umiejętności +(zużyty własny licznik efektu [Vibration] + moc efektu [Vibration] wroga + 5)% (bez E.G.O, maks. 50%)\nGdy cel ma efekt [VibrationNesting] i użyto na nim [Switch_Vibration] lub [FusionVibration] z rodzajem [Vibration], który się na nim nie nakłada, na koniec tury [VibrationNesting] celu przedłuża się na następną turę
664. [Dar E.G.O [9167] — opis skrócony] 합 승리 시, 남은 코인만큼 진동 부여. 대상에게 [Vibration]이 없으면, 진동 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=9167].simpleDesc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: On Clash Win, inflict Tremor equal to the # of remaining Coins. If the target does not have [Vibration], inflict Tremor Count
   PL: Po wygranym starciu nakłada Drżenie za pozostałe monety. Cel bez [Vibration]: licznik rośnie
665. [Dar E.G.O [9167] — opis skrócony] 턴 시작 시 합 위력 증가를 자신의 진동 횟수에 비례하여 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=91671].simpleDesc
   limit: do 120 znaków
   EN: Turm Start: gain Clash Power Up based on Tremor Count on self
   PL: Na początku tury Wzrost Siły Starcia zależnie od własnego licznika Drżenia
666. [Dar E.G.O [9167] — opis skrócony] 진동 횟수를 소모하는 스킬로 적을 처치하거나 흐트러트리면, 자신의 진동 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=91672].simpleDesc
   (powtórzenie elementu 656 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [Dar E.G.O [9167] — opis skrócony] 자신의 진동 횟수를 소모하는 스킬의 피해량 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=91673].simpleDesc
   limit: do 120 znaków
   EN: Skills that consume [Tremor] Count deal more damage
   PL: Większe obrażenia umiejętności zużywających własny licznik Drżenia
668. [Dar E.G.O [9167] — opis skrócony] 턴 종료 시 대상이 보유한 진동 - 중첩을 다음 턴까지 연장함
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=91674].simpleDesc
   limit: do 120 znaków
   EN: Extends the Tremor - Superposition on target at Turn End until next turn
   PL: Na koniec tury przedłuża Drżenie - Nakładanie celu na następną turę
669. [Dar E.G.O [9168] — nazwa] 종말의 파편
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9168].name
   limit: do 40 znaków
   EN: Shard of Apocalypse
   PL: Odłamek kresu
670. [Dar E.G.O [9168] — opis] 대상의 [Burst] 위력이 15 미만이면, [Burst] 위력 부여 시 추가 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9168].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: If the target has less than 15 [Burst] Potency, inflict 1 additional Potency when inflicting [Burst] Potency
   PL: Jeśli moc efektu [Burst] celu jest mniejsza niż 15, przy nakładaniu mocy efektu [Burst] nakłada o 1 więcej
671. [Dar E.G.O [9168] — opis skrócony] [Burst] 위력 부여 시 추가 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9168].simpleDesc[abilityID=9168].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict 1 additional [Burst] Potency
   PL: Przy nakładaniu mocy efektu [Burst] nakłada o 1 więcej
672. [Dar E.G.O [9170] — nazwa] 기괴한 석상
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9170].name
   limit: do 40 znaków
   EN: Eerie Effigy
   PL: Dziwaczny posąg
673. [Dar E.G.O [9170] — opis] 턴 시작 시, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Burst] 효과가 적이 보유한 보호막에 입히는 피해량+100%\n대상의 [Burst] 위력이 15 미만이면, [Burst] 위력 부여 시 추가 2 부여\n\n스킬 효과로 인해 [Burst]을 부여하지 못하는 경우 더하기 코인 위력 + 1\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9170].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Burst] Potency or Count. (except E.G.O Skills; except Backup Units)\n\n[Burst] effects deal +100% damage against enemy Shields\nIf the target has less than 15 [Burst] Potency, inflict 2 more Potency when inflicting [Burst] Potency\n\nIf [Burst] cannot be applied due to Skill effects, gain Plus Coin Power +1 instead\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc lub licznik efektu [Burst], działa przez całą walkę (bez E.G.O i rezerwowych)\n\nObrażenia zadawane Tarczy wroga przez efekt [Burst] +100%\nJeśli moc efektu [Burst] celu jest mniejsza niż 15, przy nakładaniu mocy efektu [Burst] nakłada o 2 więcej\n\nGdy efekt umiejętności nie może nałożyć [Burst], moc monet dodatnich +1\n- Dla monet ujemnych zamiast tego moc bazowa +(4/liczba monet) (min. 1, z zaokrągleniem w dół)
674. [Dar E.G.O [9170] — opis skrócony] 파열 효과가 보호막에 입히는 피해량 +100%
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9170].simpleDesc[abilityID=9170].simpleDesc
   limit: do 120 znaków
   EN: Rupture effects deal +100% damage against Shields
   PL: Obrażenia Tarczy od Rozerwania +100%
675. [Dar E.G.O [9170] — opis skrócony] [Burst] 위력 부여 시 추가 2 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9170].simpleDesc[abilityID=91701].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict 2 additional [Burst] Potency
   PL: Przy nakładaniu mocy efektu [Burst] nakłada o 2 więcej
676. [Dar E.G.O [9170] — opis skrócony] 스킬 효과로 인해 [Burst]을 부여하지 못하는 경우 코인/기본 위력 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9170].simpleDesc[abilityID=91702].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: If [Burst] cannot be applied due to Skill effects, gain Coin/Base Power instead
   PL: Gdy nie można nałożyć [Burst], większa moc monet/bazowa
677. [Dar E.G.O [9171] — nazwa] 파탄
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].name
   limit: do 40 znaków
   EN: Ruin
   PL: Ruina
678. [Dar E.G.O [9171] — opis] 턴 시작 시, [Burst] 위력, [Burst] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Burst] 효과가 적이 보유한 보호막에 입히는 피해량 +150%\n\n턴 시작 시, [Burst] 상태인 적 또는 부위의 공격 레벨과 방어 레벨이 (3 + [Burst] 위력/2) 만큼 감소. (최대 6)\n\n스킬 효과로 [Burst] 위력, [Burst] 횟수를 부여할 때마다 대상에게 [Burst] 위력 2, [Burst] 횟수 1 부여. 대상의 [Burst] 위력이 15 미만이면, [Burst] 위력 부여 시 추가 2 부여.\n\n[Burst] 위력, 횟수 또는 특수 파열을 부여하는 더하기 코인 스킬의 코인 위력 +1\n[Burst] 위력, 횟수 또는 특수 파열을 부여하는 빼기 코인 스킬의 기본 위력 + (4/코인 수) (최소 1. 소수점 버림)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].desc
   limit: do 1000 znaków
   tokeny: zachowaj dokładnie: \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Burst] Potency or Count. (except E.G.O Skills; except Backup Units)\n\n[Burst] effects deal +150% damage against enemy Shield\n\nTurn Start: enemies or Parts with [Burst] lose (3 + ([Burst] Potency / 2)) Offense Level and Defense Level. (max 6)\n\nWhen inflicting [Burst] Potency or Count with Skill effects, inflict 2 [Burst] Potency and +1 [Burst] Count against the target. If the target has less than 15 [Burst] Potency, inflict 2 additional [Burst] Potency.\n\nCoin Power +1 for Plus Coin Skills that inflict [Burst] Potency, Count, or 'Unique Rupture'\nBase Power +(4 / # of Coins) (min. 1; rounded down) for Minus Coin Skills that inflict [Burst] Potency, Count, or 'Unique Rupture'
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc lub licznik efektu [Burst], działa przez całą walkę (bez E.G.O i rezerwowych)\n\nObrażenia zadawane Tarczy wroga przez efekt [Burst] +150%\n\nNa początku tury wrogowie lub części z efektem [Burst] tracą Poziom Ataku i Obrony: (3 + moc efektu [Burst]/2) (maks. 6)\n\nZa każde nałożenie mocy lub licznika efektu [Burst] umiejętnością nakłada na cel: [Burst] (moc 2, licznik 1). Jeśli moc efektu [Burst] celu jest mniejsza niż 15, nakłada o 2 mocy więcej.\n\nUmiejętności z monetami dodatnimi nakładające moc, licznik efektu [Burst] lub specjalne Rozerwanie: moc monety +1\nZ monetami ujemnymi: moc bazowa +(4/liczba monet) (min. 1, z zaokrągleniem w dół)
679. [Dar E.G.O [9171] — opis skrócony] [Burst] 효과가 보호막에 입히는 피해량 +150%
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].simpleDesc[abilityID=9171].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: [Burst] effects deal +150% damage against Shields
   PL: Obrażenia Tarczy od [Burst] +150%
680. [Dar E.G.O [9171] — opis skrócony] [Burst]이 부여된 적의 공격 레벨과 방어 레벨 감소
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].simpleDesc[abilityID=91711].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Enemies with [Burst] lose Offense and Defense Levels
   PL: Spadek Poziomu Ataku i Obrony wrogów z [Burst]
681. [Dar E.G.O [9171] — opis skrócony] 스킬 효과로 [Burst] 위력을 부여할 때마다 대상에게 [Burst] 위력 2, [Burst] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].simpleDesc[abilityID=91712].simpleDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: When inflicting [Burst] Potency with Skill effects, Inflict 2 [Burst] Potency and +1 [Burst] Count on target
   PL: Przy nakładaniu mocy [Burst] dodatkowo nakłada [Burst] (moc 2, licznik 1)
682. [Dar E.G.O [9171] — opis skrócony] 코인 위력 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].simpleDesc[abilityID=91713].simpleDesc
   limit: do 120 znaków
   EN: Gain Coin Power
   PL: Wzrost mocy monety
683. [Dar E.G.O [9172] — nazwa] 칸타빌레
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9172].name
   limit: do 40 znaków
   EN: Cantabile
   PL: Cantabile
684. [Dar E.G.O [9172] — opis] 기본 공격 스킬 사용시, 적이 [Sinking] 위력이 5 이상이면, 대상의 ([Sinking] 위력 / 10)만큼 자신의 정신력 회복 (최대 3)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9172].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: When using base Attack Skills, if the target has 5+ [Sinking] Potency, heal ([Sinking] Potency on the target / 10) SP on self (max 3)
   PL: Przy użyciu bazowego ataku, jeśli moc efektu [Sinking] wroga wynosi min. 5, odzyskuje Poczytalność: (moc efektu [Sinking] celu / 10) (maks. 3)
685. [Dar E.G.O [9172] — opis skrócony] 대상의 침잠에 비례하여 정신력 회복
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9172].simpleDesc[abilityID=9172].simpleDesc
   limit: do 120 znaków
   EN: Heal SP based on Sinking on the target
   PL: Odzyskuje Poczytalność zależnie od Zatonięcia celu
686. [Dar E.G.O [9173] — nazwa] 빛바랜 외투
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9173].name
   limit: do 40 znaków
   EN: Faded Overcoat
   PL: Wyblakły płaszcz
687. [Dar E.G.O [9173] — opis] 턴 종료 시 정신력이 -45인 적이 3명 이상이면, 다음 턴에 모든 아군이 [AttackUp] 2 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9173].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Turn End: if there are 3+ enemies with -45 SP, all allies gain 2 [AttackUp] next turn
   PL: Jeśli na koniec tury min. 3 wrogów ma Poczytalność -45, wszyscy sojusznicy zyskują na następną turę: [AttackUp] 2
688. [Dar E.G.O [9173] — opis skrócony] 모든 아군이 [AttackUp] 2 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9173].simpleDesc[abilityID=9173].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: All allies gain 2 [AttackUp]
   PL: Wszyscy sojusznicy zyskują: [AttackUp] 2
689. [Dar E.G.O [9175] — nazwa] 서지 글로브
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9175].name
   limit: do 40 znaków
   EN: Surging Globe
   PL: Surge Globe
690. [Dar E.G.O [9175] — opis] 턴 시작 시, [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n기본 공격 스킬 사용시, 적이 [Sinking] 위력이 5 이상이면, 대상의 ([Sinking] 위력 / 10)만큼 자신의 정신력 회복 (최대 5)\n\n턴 종료 시 정신력이 -45인 적의 수만큼 다음 턴에 모든 아군이 [AttackUp] 얻음 (최대 3)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9175].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [AttackUp]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Sinking] Potency, Count, or 'Unique Sinking'. (except E.G.O Skills; except Backup Units)\n\nWhen using a base Attack Skill, if the enemy has 5+ [Sinking] Potency, heal ([Sinking] Potency on the target / 10) SP on self (max 5)\n\nTurn End: next turn, all allies gain [AttackUp] equal to the number of enemies with -45 SP (max 3)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc lub licznik efektu [Sinking] albo specjalne Zatonięcie, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nPrzy użyciu bazowego ataku, jeśli moc efektu [Sinking] wroga wynosi min. 5, odzyskuje Poczytalność: (moc efektu [Sinking] celu / 10) (maks. 5)\n\nNa koniec tury wszyscy sojusznicy zyskują na następną: [AttackUp] w liczbie wrogów z Poczytalnością -45 (maks. 3)
691. [Dar E.G.O [9175] — opis skrócony] 대상의 침잠에 비례하여 정신력 회복
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9175].simpleDesc[abilityID=9175].simpleDesc
   (powtórzenie elementu 685 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
692. [Dar E.G.O [9175] — opis skrócony] 정신력이 -45인 적의 수만큼 모든 아군이 [AttackUp] 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9175].simpleDesc[abilityID=91751].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: All allies gain [AttackUp] equal to the number of enemies with -45 SP (max 3)
   PL: Sojusznicy zyskują [AttackUp] za każdego wroga z Poczytalnością -45
693. [Dar E.G.O [9176] — nazwa] 덮칠 파도
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].name
   limit: do 40 znaków
   EN: Impending Wave
   PL: Nadciągająca fala
694. [Dar E.G.O [9176] — opis] 턴 시작 시, [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작시, 무작위 적 하나에게 [WaveSinking] 1 부여\n\n[WaveSinking]를 보유한 적 사망 시, 대상의 [WaveSinking] 수치만큼 [WaveSinking] 수치가 최대치가 아닌 가장 높은 적에게 다음 턴 시작 시 [WaveSinking] 부여.\n\n[Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 스킬을 사용하여 적에게 적중 시 체력 피해를 입혔다면, 턴 종료 시 대상에게 [Sinking] 위력 4, [Sinking] 횟수 3 부여 (적 1명 당 턴 당 1회 발동)\n우울 또는 색욕 완전 공명을 발동하였다면, 전투 시작 시, 모든 적 (환상체일 경우, 무작위 부위 하나)에게 [Sinking] 위력 3, [Sinking] 횟수 3 부여.\n\n기본 공격 스킬 공격 종료 시, 적이 [Sinking] 위력이 10 이상이면, 대상의 ([Sinking] 위력 / 10)만큼 자신의 정신력 회복 (최대 5), 대상에게 [DefenseDown] 부여 (최대 5, 적 1명당 턴 당 1회 발동)\n\n턴 종료 시 정신력이 -45거나, 정신력이 없는 적의 수만큼 다음 턴에 모든 아군이 [AttackUp] 얻음 (최대 6)\n\n[Sinking] 위력, 횟수 또는 특수 침잠을 부여하는 더하기 코인 스킬의 코인 위력 +1\n[Sinking] 위력, 횟수 또는 특수 침잠을 부여하는 빼기 코인 스킬의 기본 위력 + (4/코인 수) (최소 1. 소수점 버림)\n\n[Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하거나 획득하는 기본 공격 스킬을 사용하여 적에게 적중 시, 대상이 보유한 [Sinking] 효과(특수 침잠을 포함)를 발동시킬 때마다 턴 종료 시 자신의 정신력 5 회복 (인격 별로 턴 당 2회).\n턴 시작 시 정신력이 45일 경우 효과가 변경되어, 기본 공격 스킬을 사용하여 적중 시 대상이 보유한 [Sinking] 효과(특수 침잠을 포함)를 발동시킬 때마다 대상 적에게 [Sinking] 횟수 3 부여 (인격 별로 턴 당 2회)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].desc
   limit: do 2430 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [WaveSinking], [DefenseDown], [AttackUp]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [WaveSinking] = 역류 / Reflux; [DefenseDown] = 방어 레벨 감소 / Defense Level Down; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Sinking] Potency, Count, or 'Unique Sinking'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: inflict 1 [WaveSinking] against a random enemy\n\nWhen an enemy with [WaveSinking] is killed, at the next Turn Start, transfer the [WaveSinking] Stack from the said enemy to an enemy with the highest, but not maxed, [WaveSinking] Stack\n\nWhen hitting and dealing HP damage to an enemy with a Skill that inflicts [Sinking] Potency, Count, or 'Unique Sinking', inflict 4 [Sinking] Potency and +3 [Sinking] Count at Turn End (once per turn for each enemy)\nCombat Start: when activating Gloom or Lust A-Reson., inflict 3 [Sinking] and +3 [Sinking] on all enemies (for Abnormalities, a random Part)\n\nAfter using a base Attack Skill, if the target has 10+ [Sinking] Potency, heal ([Sinking] Potency on the target / 10) SP on self (max 5) and inflict the same amount as [DefenseDown] against the target (max 5; once per turn for each enemy)\n\nTurn End: all allies gain [AttackUp] equal to the number of enemies that have -45 SP or are Non-SP Units next turn (max 6)\n\nCoin Power +1 for Plus Coin Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking'\nBase Power +(4 / # of Coins) (min. 1; rounded down) for Minus Coin Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking'\n\nWhen activating the [Sinking] effect(including 'Unique Sinking') on the target with an On Hit effect from a Base Attack Skill that inflicts or gains [Sinking] Potency, [Sinking] Count, or 'Unique Sinking', heal 5 SP at Turn End (2 times per turn per Identity)\nIf the unit was at 45 SP at Turn Start, the effect changes to the following: when hitting and activating the [Sinking] effect(including 'Unique Sinking') on the target with a base Attack Skill, inflict +3 [Sinking] Count against the targeted enemy (2 times per turn per Identity)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc lub licznik efektu [Sinking] albo specjalne Zatonięcie, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nNa początku tury nakłada na 1 losowego wroga: [WaveSinking] 1\n\nGdy zginie wróg z efektem [WaveSinking], na początku następnej tury nakłada [WaveSinking] o tej wartości na wroga z najwyższą, ale niemaksymalną wartością [WaveSinking].\n\nPo zadaniu obrażeń umiejętnością nakładającą moc lub licznik efektu [Sinking] albo spec. Zatonięcie na koniec tury nakłada na cel: [Sinking] (moc 4, licznik 3) (1 raz na turę na wroga)\nPrzy pełnym rezonansie Przygnębienia lub Żądzy na początku walki nakłada na wszystkich wrogów (u Anomalii: 1 losową część): [Sinking] (moc 3, licznik 3).\n\nPo ataku bazowym, jeśli moc efektu [Sinking] wroga wynosi min. 10, odzyskuje Poczytalność: (moc [Sinking] / 10) (maks. 5) i nakłada: [DefenseDown] (maks. 5, 1 raz na turę na wroga)\n\nNa koniec tury sojusznicy zyskują na następną: [AttackUp] w liczbie wrogów z Poczytalnością -45 lub bez Poczytalności (maks. 6)\n\nUmiejętności nakładające [Sinking] lub spec. Zatonięcie: monety dodatnie: moc monety +1, ujemne: moc bazowa +(4/liczba monet) (min. 1, w dół)\n\nGdy bazowy atak nakładający lub dający [Sinking] trafi wroga, za każde wywołanie efektu [Sinking] celu (też spec.) na koniec tury odzyskuje 5 pkt Poczytalności (2 razy na turę na Tożsamość).\nPrzy Poczytalności 45 na początku tury zamiast tego za każde takie wywołanie nakłada na cel: [Sinking] (licznik +3) (2 razy na turę na Tożsamość)
695. [Dar E.G.O [9176] — opis skrócony] 침잠 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=9176].simpleDesc
   limit: do 120 znaków
   EN: Inflict Sinking
   PL: Nakłada Zatonięcie
696. [Dar E.G.O [9176] — opis skrócony] 방어 레벨 감소 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91761].simpleDesc
   limit: do 120 znaków
   EN: Inflict Defense Level Down
   PL: Nakłada Spadek Poziomu Obrony
697. [Dar E.G.O [9176] — opis skrócony] 공격 레벨 증가 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91762].simpleDesc
   limit: do 120 znaków
   EN: Apply Offense Level Up
   PL: Daje Wzrost Poziomu Ataku
698. [Dar E.G.O [9176] — opis skrócony] 정신력 회복
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91763].simpleDesc
   limit: do 120 znaków
   EN: Heal SP
   PL: Odzyskuje Poczytalność
699. [Dar E.G.O [9176] — opis skrócony] 침잠 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91764].simpleDesc
   (powtórzenie elementu 695 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [Dar E.G.O [9176] — opis skrócony] 코인 위력 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91765].simpleDesc
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
701. [Dar E.G.O [9176] — opis skrócony] 기본 위력 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91766].simpleDesc
   limit: do 120 znaków
   EN: Gain Base Power
   PL: Wzrost Mocy Bazowej
702. [Dar E.G.O [9176] — opis skrócony] 역류 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91767].simpleDesc
   limit: do 120 znaków
   EN: Inflict Reflux
   PL: Nakłada Cofkę
703. [Dar E.G.O [9176] — opis skrócony] 역류 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91768].simpleDesc
   (powtórzenie elementu 702 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
704. [Dar E.G.O [9178] — nazwa] 엔젤스 컷
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9178].name
   limit: do 40 znaków
   EN: Angel's Cut
   PL: Angel’s Cut
705. [Dar E.G.O [9178] — opis] 턴 종료시, 각 아군이 자신의 호흡 위력이 20을 초과했으면, 호흡 위력을 1 소모하여 호흡 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9178].desc
   limit: do 150 znaków
   EN: Turn End: when an ally has more than 20 Poise Potency, the said unit consumes 1 Poise Potency to gain +1 Poise Count
   PL: Na koniec tury każdy sojusznik z mocą Oddechu powyżej 20 zużywa 1 mocy Oddechu i zyskuje licznik Oddechu +1
706. [Dar E.G.O [9178] — opis skrócony] 호흡 위력 1 소모, 호흡 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9178].simpleDesc[abilityID=9178].simpleDesc
   limit: do 120 znaków
   EN: Consume 1 Poise Potency to gain 1 Poise Count
   PL: Zużywa 1 mocy Oddechu, licznik Oddechu +1
707. [Dar E.G.O [9180] — nazwa] 캐스크 스피리츠
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].name
   limit: do 40 znaków
   EN: Cask Spirits
   PL: Cask Spirits
708. [Dar E.G.O [9180] — opis] 턴 시작 시, [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 종료시, 각 아군이 자신의 [Breath] 위력이 20을 초과했으면, [Breath] 위력을 1 소모하여 [Breath] 횟수 1 증가\n\n턴 종료 시, [Breath] 위력이 제일 높은 아군 하나와 [Breath] 횟수가 제일 높은 아군 하나에게 다음 턴에 [Agility] 2, [AttackUp] 1, [AttackDmgUp] 1 부여 (같은 인격일 경우 중복 가능)\n\n스킬 효과로 [Breath]위력을 획득할 때마다 해당 캐릭터가 [Breath] 위력 2, [Breath] 횟수 2 얻음. 보유한 [Breath] 위력과 횟수의 합이 20 미만이면, 대신 [Breath] 위력 3, [Breath] 횟수 3 얻음.\n\n전투 종료 시, 자신의 [Breath] 위력이 40을 초과하면, [Breath] 위력을 15 소모하여 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 [Discard] (캐릭터 당, 턴 당 1회)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].desc
   limit: do 1160 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [Agility], [AttackUp], [AttackDmgUp], [Discard]
   znaczenie tagów: [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [AttackDmgUp] = 피해량 증가 / Damage Up; [Discard] = 버림 / Discard
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply or gain [Breath] Potency or Count. (except E.G.O Skills; except Backup Units)\n\nTurn End: If an ally has more than 20 [Breath] Potency on self, the ally consumes 1 [Breath] Potency to gain 1 [Breath] Count\n\nTurn End: 1 ally with the highest [Breath] Potency and 1 ally with the highest [Breath] Count gain 2 [Agility], 1 [AttackUp], and 1 [AttackDmgUp] next turn (can activate on the same Identity)\n\nWhen gaining [Breath] Potency from Skill effects, gain additional 2 [Breath] Potency and +2 [Breath] Count. If the sum of [Breath] Potency and Count on self is less than 20, gain 3 [Breath] Potency and +3 [Breath] Count instead.\n\nCombat End: at more than 40 [Breath] Potency, consume 15 [Breath] Potency to [Discard] 1 Skill of the lowest rank in all of that unit's Skill Slots (once per turn for each character)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające lub dające moc albo licznik efektu [Breath], działa przez całą walkę (bez E.G.O i rezerwowych)\n\nNa koniec tury sojusznik z mocą efektu [Breath] powyżej 20 zużywa moc efektu [Breath] 1, by zyskać licznik efektu [Breath] +1\n\nNa koniec tury sojusznik z najwyższą mocą i sojusznik z najwyższym licznikiem efektu [Breath] dostają na następną turę: [Agility] 2, [AttackUp] 1, [AttackDmgUp] 1 (może być ten sam)\n\nPrzy każdym zyskaniu mocy efektu [Breath] z umiejętności zyskuje: [Breath] (moc 2, licznik +2). Gdy suma mocy i licznika [Breath] jest poniżej 20, zamiast tego: [Breath] (moc 3, licznik +3).\n\nNa koniec walki przy mocy efektu [Breath] powyżej 40 zużywa moc efektu [Breath] 15, by nałożyć [Discard] na 1 umiejętność najniższej rangi we wszystkich swoich slotach (1 raz na turę na postać)
709. [Dar E.G.O [9180] — opis skrócony] 호흡 횟수 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].simpleDesc[abilityID=9180].simpleDesc
   limit: do 120 znaków
   EN: Gain Poise Count
   PL: Zyskuje licznik Oddechu
710. [Dar E.G.O [9180] — opis skrócony] 신속 2, 공격 레벨 증가 1, 피해량 증가 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].simpleDesc[abilityID=91801].simpleDesc
   limit: do 120 znaków
   EN: Apply 2 Haste, 1 Offense Level Up, and 1 Damage Up
   PL: Nakłada Przyspieszenie 2, Wzrost Poziomu Ataku 1, Wzrost Obrażeń 1
711. [Dar E.G.O [9180] — opis skrócony] 스킬 효과로 호흡 위력을 획득할 때마다 위력, 횟수를 추가로 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].simpleDesc[abilityID=91802].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: When gaining [Breath] Potency with Skill effects, gain additional Potency and Count
   PL: Zyskując moc efektu Oddech z umiejętności, zyskuje dodatkowo moc i licznik
712. [Dar E.G.O [9180] — opis skrócony] 자신의 스킬 슬롯에서 등급이 가장 낮은 스킬 버림
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].simpleDesc[abilityID=91803].simpleDesc
   limit: do 120 znaków
   EN: Discard a Skill of the lowest rank in this unit's Skill Slot
   PL: Odrzuca ze swoich slotów umiejętność najniższej rangi
713. [Dar E.G.O [9181] — nazwa] 미니어처 전봇대
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9181].name
   limit: do 40 znaków
   EN: Miniature Telepole
   PL: Miniaturowy słup telegraficzny
714. [Dar E.G.O [9181] — opis] 자신의 [Charge] 횟수를 7 이상 소모한 스킬 공격 종료 시 대상이 사망한 경우, (해당 스킬로 소모한 [Charge] 횟수/4)만큼 자신의 [Charge] 횟수 증가 (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9181].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Attack End with a Skill Attack that consumed 7+ [Charge] Count on self: if the target is defeated, gain ([Charge] Count consumed by the Skill / 4) [Charge] Count (including 'Unique Charge')
   PL: Gdy po ataku umiejętnością, która zużyła min. 7 własnego licznika efektu [Charge], cel zginął, własny licznik efektu [Charge] +(zużyty licznik/4) (także specjalny Ładunek)
715. [Dar E.G.O [9181] — opis skrócony] 소모한 [Charge] 횟수에 비례해서 자신의 [Charge] 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9181].simpleDesc[abilityID=9181].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Gain [Charge] Count based on [Charge] Count consumed
   PL: Licznik efektu [Charge] rośnie proporcjonalnie do zużytego
716. [Dar E.G.O [9183] — nazwa] 인슐레이터
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9183].name
   limit: do 40 znaków
   EN: Insulator
   PL: Izolator
717. [Dar E.G.O [9183] — opis] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n자신의 [Charge] 횟수를 소모한 스킬 공격 종료 시 대상이 사망한 경우, (해당 스킬로 소모한 [Charge] 횟수/3)만큼 자신의 [Charge] 횟수 증가\n\n턴 시작 시 [Charge] 횟수가 3 미만인 경우, [Charge] 횟수 3 증가. 턴 시작 시 충전 횟수가 3 이상인 경우, [AttackDmgUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9183].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [AttackDmgUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nAttack End with a Skill Attack that consumes [Charge] Count on self: If the target is defeated, gain ([Charge] Count consumed by the Skill / 3) [Charge] Count\n\nTurn Start: At less than 3 [Charge] Count, gain +3 [Charge] Count\nTurn Start: At 3+ [Charge] Count, gain 1 [AttackDmgUp]
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku dające licznik efektu [Charge] lub specjalny Ładunek, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nGdy po ataku zużywającym własny licznik efektu [Charge] cel zginął, własny licznik efektu [Charge] +(zużyty licznik/3)\n\nNa początku tury przy liczniku efektu [Charge] poniżej 3: licznik efektu [Charge] +3. Przy liczniku min. 3 zyskuje: [AttackDmgUp] 1.
718. [Dar E.G.O [9183] — opis skrócony] 소모한 [Charge] 횟수에 비례해서 자신의 [Charge] 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9183].simpleDesc[abilityID=9183].simpleDesc
   (powtórzenie elementu 715 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
719. [Dar E.G.O [9183] — opis skrócony] [Charge] 횟수에 따라 [Charge] 횟수 또는 [AttackDmgUp] 1 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9183].simpleDesc[abilityID=91831].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge], [AttackDmgUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [AttackDmgUp] = 피해량 증가 / Damage Up
   EN: Gain 1 [AttackDmgUp] or [Charge] Count based on [Charge] Count
   PL: Zależnie od licznika efektu [Charge] zyskuje licznik lub [AttackDmgUp] 1
720. [Dar E.G.O [9184] — nazwa] 제 5종 영구기관
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9184].name
   limit: do 40 znaków
   EN: T-5 Perpetual Motion Machine
   PL: Perpetuum mobile piątego rodzaju
721. [Dar E.G.O [9184] — opis] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시 [Charge] 횟수가 3 미만인 경우, [Charge] 횟수 5 증가. 턴 시작 시 충전 횟수가 5 이상인 경우, 속도 최솟값, 속도 최댓값 +2, [Enhancement] 1, [AttackDmgUp] 2 얻음. (특수 충전을 포함)\n\n모든 아군이 전투 참여 턴 시작 시 [ShareCharge]를 얻음.\n\n자신의 [Charge] 횟수를 소모하거나 얻는 스킬 3 공격 종료 시 대상이 사망하였거나 [Charge]이 3 이상이면, 스킬 3 1개를 다음 턴에 사용할 스킬 목록에 추가함. (아군 당 턴 당 1회 발동. 특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9184].desc
   limit: do 910 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [Enhancement], [AttackDmgUp], [ShareCharge]
   znaczenie tagów: [Charge] = 충전 / Charge; [Enhancement] = 공격 위력 증가 / Attack Power Up; [AttackDmgUp] = 피해량 증가 / Damage Up; [ShareCharge] = 자가 공진 회로 / Self Resonance Circuitry
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: At less than 3 [Charge] Count, gain +5 [Charge] Count.\nTurn Start: At 5+ [Charge] Count, gain +2 min/max Speed, 1 [Enhancement], and 2 [AttackDmgUp]. (including 'Unique Charge')\n\nAll allies on the field gain [ShareCharge] at Turn Start.\n\nAttack End with a Skill 3 that consumes or gains [Charge] Count on self: If the target is defeated, or if the ally who used the Skill is at 3+ [Charge], they add 1 Skill 3 to the list of Skills for the next upcoming turn. (once per turn for each ally; including 'Unique Charge')
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku dające licznik efektu [Charge] lub specjalny Ładunek, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nNa początku tury przy liczniku efektu [Charge] poniżej 3: licznik +5. Przy liczniku min. 5: min. i maks. szybkość +2, [Enhancement] 1, [AttackDmgUp] 2 (wliczając specjalny Ładunek)\n\nWszyscy sojusznicy na początku tury udziału w walce zyskują: [ShareCharge].\n\nGdy po ataku Umiejętnością 3 zużywającą lub dającą licznik efektu [Charge] cel zginął albo [Charge] wynosi min. 3, dodaje 1 Umiejętność 3 do listy umiejętności na następną turę. (1 raz na turę na sojusznika; też spec. Ładunek)
722. [Dar E.G.O [9184] — opis skrócony] [Charge] 횟수에 따라 [Charge] 횟수 또는 [AttackDmgUp] 1 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9184].simpleDesc[abilityID=9184].simpleDesc
   (powtórzenie elementu 719 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
723. [Dar E.G.O [9184] — opis skrócony] 소모한 [Charge] 횟수에 비례해서 자신의 [Charge] 횟수 증가. 다음 턴에 [PlusCoinValueUp] 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9184].simpleDesc[abilityID=91841].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge], [PlusCoinValueUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost
   EN: Gain [Charge] Count based on [Charge] Count consumed. Next turn, gain [PlusCoinValueUp]
   PL: Licznik efektu [Charge] rośnie wg zużytego. W następnej turze: [PlusCoinValueUp]
724. [Dar E.G.O [9184] — opis skrócony] [Charge] 횟수를 소모한 스킬 3 공격 종료 시 스킬 3 1개를 스킬 목록에 추가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9184].simpleDesc[abilityID=91842].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Charge]
   znaczenie tagów: [Charge] = 충전 / Charge
   EN: Attack End with a Skill 3 that consumed [Charge] Count: Add 1 Skill 3 to the Skill list
   PL: Po Umiejętności 3 zużywającej licznik [Charge] dodaje 1 Umiejętność 3 do listy

## Dar E.G.O: EGOgift_MirrorDungeon_6
- plik gry: `EGOgift_MirrorDungeon_6.json`

725. [Dar E.G.O [9799] — nazwa] 어떤 철학
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9799].name
   limit: do 40 znaków
   EN: A Certain Philosophy
   PL: Pewna filozofia
726. [Dar E.G.O [9799] — opis] 기프트 합성 확률이 항상 100%로 적용됨
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9799].desc
   limit: do 120 znaków
   EN: Fix Fusion Probability forecast to 100%
   PL: Szansa syntezy Darów zawsze wynosi 100%
727. [Dar E.G.O [9800] — nazwa] 부
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9800].name
   limit: do 40 znaków
   EN: Wealth
   PL: Bogactwo
728. [Dar E.G.O [9800] — opis] 모든 기프트 구매 및 강화 비용이 1로 고정됨.\n\n보유한 코스트 500 당 모든 아군이 [AttackUp] 1 얻음 (최대 20)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9800].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Fix all E.G.O Gift Purchase & Enhancement Cost to 1.\n\nAllies gain 1 [AttackUp] for every 500 Cost on self (max 20)
   PL: Koszt zakupu i ulepszania wszystkich Darów wynosi 1.\n\nZa każde 500 posiadanego Kosztu wszyscy sojusznicy zyskują: [AttackUp] 1 (maks. 20)
729. [Dar E.G.O [9800] — opis skrócony] 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9800].simpleDesc[abilityID=980001].simpleDesc
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [Dar E.G.O [9801] — nazwa] 강인환
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9801].name
   limit: do 40 znaków
   EN: Tenacity Bolus
   PL: Pigułka hartu
731. [Dar E.G.O [9801] — opis] 턴 시작 시 최대 체력이 가장 높은 아군 1명이 (이번 전투 동안 적에게 스킬 공격으로 피해를 받은 횟수)만큼 [DefenseUp] 얻음 (최대 6).
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9801].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [DefenseUp]
   znaczenie tagów: [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: Turn Start: 1 ally with the highest max HP gains [DefenseUp] equal to the number of times that unit was hit by the enemies' Skill Attacks (max 6)
   PL: Na początku tury 1 sojusznik z najwyższym maks. HP zyskuje: [DefenseUp] równy liczbie przyjętych w tej walce obrażeń od umiejętności ataku wroga (maks. 6).
732. [Dar E.G.O [9801] — opis skrócony] 방어 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9801].simpleDesc[abilityID=9801].simpleDesc
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
733. [Dar E.G.O [9802] — nazwa] 전격부
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].name
   limit: do 40 znaków
   EN: Lightning Axe
   PL: Talizman błyskawicy
734. [Dar E.G.O [9802] — opis] [Charge] 횟수를 소모하는 스킬 적중 시 [Burst] 1 부여 (스킬 당 3회 발동. 특수 충전을 포함)\n\n[Burst], [Charge]을 부여하거나 획득하는 공격 스킬을 보유한 인격이 편성된 수에 따라 기프트 효과 강화 (E.G.O 스킬 제외, 편성 인원 포함).\n\n- 6인 이상\n적에게 [Burst] 피해를 입히면, [Charge] 횟수 1 증가 (스킬 당 3회)\n\n- 8인 이상\n[Charge] 횟수를 소모하는 스킬 적중 시 [Burst] 횟수 1 증가 (스킬 당 3회. 특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [Burst]
   znaczenie tagów: [Charge] = 충전 / Charge; [Burst] = 파열 / Rupture
   EN: On Hit with Skills that consume [Charge] Count: inflict 1 [Burst] (3 times per Skill; including 'Unique Charge')\n\nThis E.G.O Gift's effects are enhanced based on the number of Identities in the Team loadout with Attack Skills that apply [Burst] or gain [Charge]. (except E.G.O Skills; counts all units in the Team)\n\n- At 6+...\nWhen dealing [Burst] damage to enemies, gain +1 [Charge] Count (3 times per Skill)\n\n- At 8+...\nOn Hit with Skills that consume [Charge] Count, inflict +1 [Burst] Count (3 times per Skill; including 'Unique Charge')
   PL: Trafienie umiejętnością zużywającą licznik efektu [Charge] nakłada: [Burst] 1 (3 razy na umiejętność; też spec. Ładunek)\n\nEfekt rośnie z liczbą wystawionych Tożsamości z atakami nakładającymi lub dającymi [Burst], [Charge] (bez E.G.O, z rezerwą).\n\n- min. 6\nObrażenia od efektu [Burst] na wrogu: licznik efektu [Charge] +1 (3 razy na umiejętność)\n\n- min. 8\nTrafienie umiejętnością zużywającą licznik efektu [Charge]: licznik efektu [Burst] +1 (3 razy na umiejętność; też spec. Ładunek)
735. [Dar E.G.O [9802] — opis skrócony] 파열 1 부여
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].simpleDesc[abilityID=9802].simpleDesc
   limit: do 120 znaków
   EN: Inflict 1 Rupture
   PL: Nakłada: Rozerwanie 1
736. [Dar E.G.O [9802] — opis skrócony] 충전 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].simpleDesc[abilityID=980202].simpleDesc
   limit: do 120 znaków
   EN: Gain +1 Charge Count
   PL: Licznik Ładunku +1
737. [Dar E.G.O [9802] — opis skrócony] 파열 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].simpleDesc[abilityID=980203].simpleDesc
   limit: do 120 znaków
   EN: Inflict +1 Rupture Count
   PL: Licznik Rozerwania +1
738. [Dar E.G.O [9803] — nazwa] 거울 속의 꽃
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9803].name
   limit: do 40 znaków
   EN: Flower in the Mirror
   PL: Kwiat w lustrze
739. [Dar E.G.O [9803] — opis] 매 턴 시작 시 모든 적에게 [Burst] 위력 3 부여, [Burst] 횟수 1 증가 (집중 전투일 경우, 모든 부위에 적용).\n\n[Burst], [Breath]을 부여하거나 획득하는 공격 스킬을 보유한 인격이 편성된 수에 따라 기프트 효과 강화 (E.G.O 스킬 제외, 편성 인원 포함).\n\n- 6인 이상\n스킬 적중 시 [Burst] 피해가 발생했다면, [Breath] 횟수 1 얻음 (스킬 당 3회)\n\n- 10인 이상\n스킬 적중 시 크리티컬이 발생했다면, [Burst] 횟수 1 증가 (스킬 당 3회)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9803].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [Breath]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: Every Turn Start: inflict 3 [Burst] Potency and +1 [Burst] Count against all enemies (for Focused Encounters, all Parts)\n\nThis E.G.O Gift's effects are enhanced based on the number of Identities in the Team loadout with Attack Skills that apply [Burst] or gain [Breath]. (except E.G.O Skills; counts all units in the Team)\n\n- At 6+...\nWhen [Burst] damage occurs On Hit with a Skill, gain +1 [Breath] Count (3 times per Skill)\n\n- At 10+...\nOn Crit with a Skill, inflict +1 [Burst] Count (3 times per Skill)
   PL: Na początku każdej tury nakłada na wszystkich wrogów: [Burst] (moc 3, licznik +1) (w Skupionej walce: na wszystkie części).\n\nEfekt rośnie z liczbą wystawionych Tożsamości z atakami nakładającymi lub dającymi [Burst], [Breath] (bez E.G.O, z rezerwą).\n\n- min. 6\nJeśli trafienie wywołało obrażenia od [Burst], zyskuje: [Breath] (licznik +1) (3 razy na umiejętność)\n\n- min. 10\nPrzy krytycznym trafieniu: licznik efektu [Burst] +1 (3 razy na umiejętność)
740. [Dar E.G.O [9803] — opis skrócony] 파열 위력 3 부여, 파열 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9803].simpleDesc[abilityID=9803].simpleDesc
   limit: do 120 znaków
   EN: Inflict 3 Rupture Potency and +1 Rupture Count
   PL: Nakłada: Rozerwanie (moc 3, licznik +1)
741. [Dar E.G.O [9803] — opis skrócony] 호흡 횟수 1 얻음
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9803].simpleDesc[abilityID=980302].simpleDesc
   limit: do 120 znaków
   EN: Gain +1 Poise Count
   PL: Zyskuje licznik Oddechu +1
742. [Dar E.G.O [9803] — opis skrócony] 파열 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9803].simpleDesc[abilityID=980303].simpleDesc
   (powtórzenie elementu 737 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
743. [Dar E.G.O [9804] — nazwa] 물 속의 달
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9804].name
   limit: do 40 znaków
   EN: Moon in the Water
   PL: Księżyc w wodzie
744. [Dar E.G.O [9804] — opis] [Burst] 위력이 5 이상 부여된 적에게 공격 적중 시 [Breath] 위력 1을 얻고, 자신의 [Breath] 횟수 1 증가 (스킬당 최대 3회).\n\n[Burst], [Breath]을 부여하거나 획득하는 공격 스킬을 보유한 인격이 편성된 수에 따라 기프트 효과 강화 (E.G.O 스킬 제외, 편성 인원 포함).\n\n스킬 적중 시 대상의 [Burst]이 20 이상이면, 크리티컬 피해량 +10% (편성 인원 수 1명당 크리티컬 피해량 3% 추가로 증가)\n\n- 12인 이상\n스킬 적중 시 크리티컬이 발생했다면, 자신에게 부여된 해제 가능한 부정적인 효과 중 무작위 1개 제거 (턴 당, 인격 당 1회)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9804].desc
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [Breath]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: On Hit against enemies with 5+ [Burst] Potency: gain 1 [Breath] Potency and +1 [Breath] Count (3 times per Skill)\n\nThis E.G.O Gift's effects are enhanced based on the number of Identities in the Team loadout with Attack Skills that apply [Burst] or gain [Breath]. (except E.G.O Skills; counts all units in the Team)\n\nOn Hit with a Skill: if target has 20+ [Burst], deal +10% damage on Critical Hit (additional +3% damage on Critical Hit for every 1 Deployed Identity that fit the above condition)\n\n- At 12+...\nOn Hit with a Skill: if it hit Critically, remove 1 random removable negative effect applied to self (once per turn, per Identity)
   PL: Trafienie wroga z mocą efektu [Burst] min. 5 daje: [Breath] (moc 1, licznik +1) (maks. 3 razy na umiejętność).\n\nEfekt rośnie z liczbą wystawionych Tożsamości z atakami nakładającymi lub dającymi [Burst], [Breath] (bez E.G.O, z rezerwą).\n\nJeśli przy trafieniu [Burst] celu wynosi min. 20, obrażenia krytyczne +10% (+3% za każdą wystawioną Tożsamość)\n\n- min. 12\nPrzy krytycznym trafieniu usuwa z siebie 1 losowy usuwalny negatywny efekt (1 raz na turę na Tożsamość)
745. [Dar E.G.O [9804] — opis skrócony] 호흡 위력, 횟수 얻음
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9804].simpleDesc[abilityID=9804].simpleDesc
   limit: do 120 znaków
   EN: Gain Poise Potency and Count
   PL: Zyskuje moc i licznik Oddechu
746. [Dar E.G.O [9804] — opis skrócony] 크리티컬 피해량 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9804].simpleDesc[abilityID=980402].simpleDesc
   limit: do 120 znaków
   EN: Deal more Damage on Critical Hit
   PL: Wzrost Obrażeń Krytycznych
747. [Dar E.G.O [9804] — opis skrócony] 부정적인 효과 무작위 제거
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9804].simpleDesc[abilityID=980403].simpleDesc
   limit: do 120 znaków
   EN: Remove a random negative effect
   PL: Losowo usuwa negatywny efekt
748. [Dar E.G.O [9795] — nazwa] 떨어진 한 방울
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9795].name
   limit: do 40 znaków
   EN: A Drop
   PL: Jedna upadła kropla
749. [Dar E.G.O [9795] — opis] 턴 시작 시, [BloodDinner]을 소모하는 스킬을 보유한 인격이 3인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n전투 시작 시 [BloodDinner]을 소모하는 인격이 공격하는 대상의 [Laceration] 위력이 30 이상일 때, 대상의 [Laceration] 위력을 15로 감소시키고, 감소한 [Laceration] 위력만큼 [BloodDinner]을 생성함. (턴 당 적 전체에서 1회 발동, 광역 스킬의 경우 메인 타겟에게만 적용됨)\n\n해당 효과로 생성된 [BloodDinner] 10 당, [BloodDinner]을 소모하는 스킬을 보유한 인격에게 다음 턴에 위력 증가 1, 피해량 증가 1 부여 (최대 4)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9795].desc
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner], [Laceration]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed
   EN: Turn Start: This Gift activates for the whole Encounter when 3 or more Identities have Skills that consume [BloodDinner]. (except E.G.O Skills; except Backup Units)\n\nCombat Start: if the target getting attacked by an Identity that consumes [BloodDinner] has 30+ [Laceration] Potency, reduce their [Laceration] Potency to 15. Then, increase [BloodDinner] equal to the amount of [Laceration] Potency reduced. (once per turn for the enemy group as a whole; only activates against the main target when using multi-Atk Weight Skills)\n\nFor Identities with Skills that consume [BloodDinner], apply 1 Power Up and 1 Damage Up next turn for every 10 [BloodDinner] generated with the above effect (max 4)
   PL: Na początku tury: jeśli co najmniej 3 Tożsamości ma umiejętności zużywające [BloodDinner], działa przez całą walkę (bez E.G.O i rezerwowych)\n\nNa początku walki, gdy Tożsamość zużywająca [BloodDinner] atakuje cel z mocą efektu [Laceration] min. 30, moc efektu [Laceration] celu spada do 15, a różnica tworzy [BloodDinner]. (1 raz na turę na wszystkich wrogów; obszarowe: tylko główny cel)\n\nZa każde 10 tak stworzonej [BloodDinner] Tożsamości zużywające [BloodDinner] zyskują na następną turę: Wzrost Mocy 1, Wzrost Obrażeń 1 (maks. 4)
750. [Dar E.G.O [9795] — opis skrócony] 출혈 위력 감소, 혈찬 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9795].simpleDesc[abilityID=9795].simpleDesc
   limit: do 120 znaków
   EN: Reduce Bleed Potency and increase Bloodfeast
   PL: Spada moc Krwawienia, rośnie Krwawa Uczta
751. [Dar E.G.O [9795] — opis skrócony] 위력 증가, 피해량 증가 부여
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9795].simpleDesc[abilityID=979501].simpleDesc
   limit: do 120 znaków
   EN: Apply Power Up and Damage Up
   PL: Nakłada Wzrost Mocy i Obrażeń
752. [Dar E.G.O [9796] — nazwa] 애달픈 날숨
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9796].name
   limit: do 40 znaków
   EN: Sorrowful Exhale
   PL: Tęskny wydech
753. [Dar E.G.O [9796] — opis] 편성 순서 5번 아군의 [Breath] 위력과 [Breath] 횟수의 합이 50 이상일 경우, 합 승리 또는 일방 공격시 사용하는 스킬 코인이 반드시 앞면(마이너스 코인일 경우 뒷면)으로 결정되고, 치명타로 가하는 피해량 +80% (전투 당 1회, E.G.O 스킬 제외)\n\n편성된 인원 중 [Breath] 위력 또는 [Breath] 횟수를 부여 또는 획득하는 공격 스킬을 보유한 인격이 5인 이상 일 때, 편성 순서 5번 아군의 크리티컬 피해량 +60% (조건 초과 편성 인원 수 1명당 크리티컬 피해량 20% 추가로 증가, 편성 인원 포함)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9796].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: If the #5 Deployed ally has 50+ (sum of [Breath] Potency and [Breath] Count): their Skill Coins, when attacking after Clash Win or when using Unopposed Attacks, always flip Heads(for Minus Coins, Tails), and deal +80% damage on Critical Hit. (once per Encounter, except E.G.O Skills)\n\nIf there are 5 or more allies in the Team loadout with Attack Skills that apply or gain [Breath] Potency or [Breath] Count, #5 Deployed ally deals +60% damage on Critical Hit (additional +20% damage on Critical Hit for every 1 Deployed Identity beyond the conditional, including Backup Units)
   PL: Gdy suma mocy i licznika efektu [Breath] sojusznika z 5. miejsca wynosi min. 50, przy wygranym starciu lub ataku jednostronnym monety jego umiejętności to zawsze orzeł (ujemne: reszka), a obrażenia krytyczne +80% (1 raz na walkę, bez E.G.O)\n\nGdy min. 5 wystawionych Tożsamości ma ataki nakładające lub dające [Breath], obrażenia krytyczne sojusznika z 5. miejsca +60% (+20% za każdą nadmiarową; z rezerwą)
754. [Dar E.G.O [9796] — opis skrócony] 크리티컬 피해량 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9796].simpleDesc[abilityID=9796].simpleDesc
   (powtórzenie elementu 746 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
755. [Dar E.G.O [9796] — opis skrócony] 크리티컬 피해량 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9796].simpleDesc[abilityID=979601].simpleDesc
   (powtórzenie elementu 746 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
756. [Dar E.G.O [9797] — nazwa] 깨어질 화포
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9797].name
   limit: do 40 znaków
   EN: Shatterbound Cannon
   PL: Armata, która pęknie
757. [Dar E.G.O [9797] — opis] 턴 시작 시, 매 턴마다 [GiftCannon] 2, [GiftGlass] 2 얻음\n2번째 턴부터, 매 턴마다 획득하는 값이 각각 1씩 증가함 (최대 8회 증가)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9797].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n, [GiftCannon], [GiftGlass]
   znaczenie tagów: [GiftCannon] = 화력 / Firepower; [GiftGlass] = 연약 / Delicateness
   EN: Turn Start: Gain 2 [GiftCannon] and 2 [GiftGlass] every turn\n\nStarting from the 2nd turn, Stacks of [GiftCannon] and [GiftGlass] gained from the above effect increase by 1 each (up to 8 times)
   PL: Na początku każdej tury zyskuje: [GiftCannon] 2, [GiftGlass] 2\nOd 2. tury obie wartości rosną co turę o 1 (maks. 8 razy)
758. [Dar E.G.O [9797] — opis skrócony] 화력, 연약 얻음
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9797].simpleDesc[abilityID=9797].simpleDesc
   limit: do 120 znaków
   EN: Gain Firepower and Delicateness
   PL: Zyskuje: Siła ognia, Kruchość
759. [Dar E.G.O [9798] — nazwa] 탐하는 가시
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9798].name
   limit: do 40 znaków
   EN: Coveting Thorn
   PL: Łakomy cierń
760. [Dar E.G.O [9798] — opis] 스테이지 시작시, [BloodDinner]을 100 생성\n턴 시작 시, [Laceration]이 있는 적 (부위)에 [RoseThorn]을 2 부여함.\n모든 적 (부위)에 [Laceration]이 있으면, [RoseThorn]을 4 부여함.
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9798].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner], [Laceration], [RoseThorn]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed; [RoseThorn] = 탐식극(貪食棘) / Gluttonous Thorn (貪食棘)
   EN: Encounter Start: Increase [BloodDinner] by 100\nTurn Start: Inflict 2 [RoseThorn] against enemies (or Parts) with [Laceration].\nIf all enemies (or all Parts) have [Laceration], inflict 4 [RoseThorn].
   PL: Na początku etapu tworzy [BloodDinner] 100\nNa początku tury nakłada na wrogów (części) z efektem [Laceration]: [RoseThorn] 2.\nGdy wszyscy wrogowie (części) mają [Laceration], nakłada: [RoseThorn] 4.
761. [Dar E.G.O [9798] — opis skrócony] 탐식극(貪食棘) 부여
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9798].simpleDesc[abilityID=9798].simpleDesc
   limit: do 120 znaków
   EN: Inflict Gluttonous Thorn (貪食棘)
   PL: Nakłada Żarłoczny Cierń
762. [Dar E.G.O [9798] — opis skrócony] 탐식극(貪食棘) 부여
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9798].simpleDesc[abilityID=979801].simpleDesc
   (powtórzenie elementu 761 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Dar E.G.O: EGOgift_MirrorDungeon_7
- plik gry: `EGOgift_MirrorDungeon_7.json`

763. [Dar E.G.O [9209] — nazwa] 도시를 사랑하는 당신을 위한
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9209].name
   limit: do 40 znaków
   EN: For You Who Love the City
   PL: Dla kochających Miasto
764. [Dar E.G.O [9209] — opis] 피격된 아군의 체력이 30% 미만이면, 다음 턴에 해당 아군이 최대 체력의 80% 만큼 체력을 회복하고, 나머지 아군이 최대 체력의 40% 만큼 체력을 회복 (전투당 1회)\n- 최대 체력 이상의 초과 회복량은 보호막으로 부여\n- 해당 효과로 체력을 50 이상 회복 했으면, [AttackUp] 3, [DefenseDown] 3 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9209].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [DefenseDown]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: If an ally is at less than 30% HP when hit, said ally heals 80% HP and other allies heal 40% HP next turn (once per Encounter)\n- Excess healing beyond max HP is applied as Shield\n- If an ally healed 50+ HP due to the above effect, gain 3 [AttackUp] and 3 [DefenseDown]
   PL: Gdy HP trafionego sojusznika spadnie poniżej 30%, w następnej turze odzyskuje on HP równe 80% maks. HP, a pozostali 40% maks. HP (1 raz na walkę)\n- Nadwyżka leczenia ponad maks. HP staje się Tarczą\n- Po odzyskaniu min. 50 HP tym efektem zyskuje: [AttackUp] 3, [DefenseDown] 3
765. [Dar E.G.O [9209] — opis skrócony] 체력 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9209].simpleDesc[abilityID=9209].simpleDesc
   limit: do 120 znaków
   EN: Heal HP
   PL: Leczenie HP
766. [Dar E.G.O [9210] — nazwa] 연육 망치
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9210].name
   limit: do 40 znaków
   EN: Meat Tenderizer
   PL: Tłuczek do mięsa
767. [Dar E.G.O [9210] — opis] [편성 4번 인격 전용 효과]\n\n타격 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [ParryingResultUp] 1 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9210].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [ParryingResultUp]
   znaczenie tagów: [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: [Effects apply only to #4 Deployed Identity]\n\nIf this unit has 2+ Blunt Attack Skills, gain 1 [ParryingResultUp] at Turn Start
   PL: [Efekt tylko dla Tożsamości z 4. miejsca]\n\nPrzy co najmniej 2 umiejętnościach ataku typu Uderzenie na początku tury zyskuje: [ParryingResultUp] 1
768. [Dar E.G.O [9210] — opis skrócony] [ParryingResultUp] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9210].simpleDesc[abilityID=9210].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ParryingResultUp]
   znaczenie tagów: [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: Gain [ParryingResultUp]
   PL: Zyskuje: [ParryingResultUp]
769. [Dar E.G.O [19210] — nazwa] 연육 망치+
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19210].name
   limit: do 40 znaków
   EN: Meat Tenderizer+
   PL: Tłuczek do mięsa+
770. [Dar E.G.O [19210] — opis] [편성 4번 인격 전용 효과]\n\n타격 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [ParryingResultUp] <style="upgradeHighlight">2</style> 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19210].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [ParryingResultUp]
   znaczenie tagów: [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: [Effects apply only to #4 Deployed Identity]\n\nIf this unit has 2+ Blunt Attack Skills, gain <style="upgradeHighlight">2</style> [ParryingResultUp] at Turn Start
   PL: [Efekt tylko dla Tożsamości z 4. miejsca]\n\nPrzy min. 2 atakach typu Uderzenie na początku tury:: [ParryingResultUp] <style="upgradeHighlight">2</style>
771. [Dar E.G.O [19210] — opis skrócony] [ParryingResultUp] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19210].simpleDesc[abilityID=19210].simpleDesc
   (powtórzenie elementu 768 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
772. [Dar E.G.O [29210] — nazwa] 연육 망치++
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29210].name
   limit: do 40 znaków
   EN: Meat Tenderizer++
   PL: Tłuczek do mięsa++
773. [Dar E.G.O [29210] — opis] [편성 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n타격 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [ParryingResultUp] 2 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29210].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [ParryingResultUp]
   znaczenie tagów: [ParryingResultUp] = 합 위력 증가 / Clash Power Up
   EN: [Effects apply only to #4, <style="upgradeHighlight">#5</style> Deployed Identities]\n\nIf this unit has 2+ Blunt Attack Skills, gain 2 [ParryingResultUp] at Turn Start
   PL: [Efekt tylko dla Tożsamości z 4. i <style="upgradeHighlight">5.</style> miejsca]\n\nPrzy min. 2 atakach typu Uderzenie na początku tury:: [ParryingResultUp] 2
774. [Dar E.G.O [29210] — opis skrócony] [ParryingResultUp] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29210].simpleDesc[abilityID=29210].simpleDesc
   (powtórzenie elementu 768 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
775. [Dar E.G.O [9207] — nazwa] 확률과 선택
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9207].name
   limit: do 40 znaków
   EN: Chance & Choice
   PL: Prawdopodobieństwo i wybór
776. [Dar E.G.O [9207] — opis] 가장 왼쪽 슬롯에 등록한 E.G.O 스킬의 피해량이 -50%나 +150% 중 랜덤하게 적용 (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9207].desc
   limit: do 140 znaków
   EN: Random chance for the leftmost Slot's E.G.O Skill to deal -50% damage or +150% damage (once per turn)
   PL: Obrażenia umiejętności E.G.O z pierwszego slotu od lewej: losowo -50% albo +150% (1 raz na turę)
777. [Dar E.G.O [9207] — opis skrócony] E.G.O 스킬의 피해량 증가 또는 감소
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9207].simpleDesc[abilityID=9207].simpleDesc
   limit: do 120 znaków
   EN: E.G.O Skills deal more(or less) damage
   PL: Wzrost lub spadek obrażeń umiejętności E.G.O
778. [Dar E.G.O [9208] — nazwa] 인연 얽힘
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9208].name
   limit: do 40 znaków
   EN: Entangled Fate
   PL: Splątane więzi
779. [Dar E.G.O [9208] — opis] 전투 시작 시 완전 공명이 7 이상이면, 모든 아군이 이번 턴 동안 최종 위력 +5 (전투당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9208].desc
   limit: do 130 znaków
   EN: Combat Start: At 7+ A-Reson., all allies gain Final Power +5 for this turn (once per Encounter)
   PL: Jeśli na początku walki pełny rezonans wynosi min. 7, wszyscy sojusznicy w tej turze: moc końcowa +5 (1 raz na walkę)
780. [Dar E.G.O [9208] — opis skrócony] 최종 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9208].simpleDesc[abilityID=9208].simpleDesc
   limit: do 120 znaków
   EN: Gain Final Power
   PL: Wzrost mocy końcowej
781. [Dar E.G.O [9211] — nazwa] 먹장구름
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9211].name
   limit: do 40 znaków
   EN: Raincloud
   PL: Ołowiana chmura
782. [Dar E.G.O [9211] — opis] 턴 시작시, 적 전체의 [Sinking] 위력과 [Sinking] 횟수의 합이 30 이상이면, 아래 효과 적용\n\n- [Sinking] 위력, 횟수를 부여하는 스킬의 최종 위력 +1 (특수 침잠 포함, E.G.O 스킬 제외)\n\n- [Sinking] 위력 또는 [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 6인 이상이면, 추가로 [Sinking] 위력, 횟수를 부여하는 스킬의 피해량 +20% (특수 침잠 포함, E.G.O 스킬 제외, 대기 인원 포함)\n · 공격 대상이 정신력이 -45이면, 추가 피해량 +10%\n\n- [Sinking] 위력 또는 [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 10인 이상이면, 추가로 [Sinking] 위력, 횟수를 부여하는 더하기 코인 스킬의 코인 위력 +1 (특수 침잠 포함, E.G.O 스킬 제외, 대기 인원 포함)\n · 빼기 코인 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9211].desc
   limit: do 1140 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Turn Start: At 30+ total sum of [Sinking] Potency and [Sinking] Count on all enemies, apply the following effects:\n\n- Skills that inflict [Sinking] Potency or Count: Final Power +1 (including 'Unique Sinking'; excluding E.G.O Skills)\n\n- When 6 or more Identities have Attack Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking', Skills that inflict [Sinking] Potency or Count also deal +20% damage (including 'Unique Sinking' and Backup Units; excluding E.G.O Skills)\n · If the target is at -45 SP, deal additional +10% damage\n\n- When 10 or more Identities have Attack Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking', Plus Coin Skills that inflict [Sinking] Potency or Count also gain Coin Power +1 (including 'Unique Sinking' and Backup Units; excluding E.G.O Skills)\n · Minus Coin Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)
   PL: Na początku tury, gdy suma mocy i licznika efektu [Sinking] wszystkich wrogów wynosi min. 30:\n\n- Moc końcowa umiejętności nakładających [Sinking] +1 (też spec. Zatonięcie, bez E.G.O)\n\n- Przy min. 6 Tożsamościach z atakami nakładającymi [Sinking] lub spec. Zatonięcie dodatkowo obrażenia umiejętności nakładających [Sinking] +20% (też spec., bez E.G.O, z rezerwą)\n · Cel z Poczytalnością -45: dodatkowo +10%\n\n- Przy min. 10 takich Tożsamościach dodatkowo moc monety dodatnich umiejętności nakładających [Sinking] +1 (też spec., bez E.G.O, z rezerwą)\n · Monety ujemne: zamiast tego moc bazowa +(4/liczba monet) (min. 1, z zaokrągleniem w dół)
783. [Dar E.G.O [9211] — opis skrócony] 침잠 스킬의 최종 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9211].simpleDesc[abilityID=9211].simpleDesc
   limit: do 120 znaków
   EN: Sinking Skills gain Final Power
   PL: Wzrost mocy końcowej umiejętności Zatonięcia
784. [Dar E.G.O [9211] — opis skrócony] 침잠 스킬의 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9211].simpleDesc[abilityID=92111].simpleDesc
   limit: do 120 znaków
   EN: Sinking Skills deal more damage
   PL: Wzrost obrażeń umiejętności Zatonięcia
785. [Dar E.G.O [9211] — opis skrócony] 침잠 스킬의 코인/기본 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9211].simpleDesc[abilityID=92112].simpleDesc
   limit: do 120 znaków
   EN: Sinking Skills gain Coin/Base Power
   PL: Wzrost mocy monet/bazowej umiejętności Zatonięcia
786. [Dar E.G.O [9212] — nazwa] 모든 악의 끝
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9212].name
   limit: do 40 znaków
   EN: The End of all Evil
   PL: Kres wszelkiego zła
787. [Dar E.G.O [9212] — opis] 편성된 피쿼드호 소속 인격이 3인 이상일 때 발동 (대기 인원 포함)\n\n[Laceration] 또는 특수 출혈이 부여된 적에게 공격 스킬 적중 시 [Breath] 횟수 2 증가 또는 [Breath] 3 얻음 (인격별 턴당 3회 발동)\n\n스킬 적중 시 크리티컬이 발생했다면, 80% 확률로 다음 턴에 [PenetrateResultUp] 1 얻음 (인격별 턴당 2회 발동, E.G.O 스킬 포함, 반격 포함)\n- 피쿼드호 소속 인격이면, 추가로 다음 턴에 [PlusCoinValueUp] 1 얻음 (인격별 턴당 1회 발동)\n\n기본 스킬로 크리티컬 앞면 적중 시 해당 코인으로 부여하는 부정적인 효과의 수치가 1 증가함 (인격별 턴당 1회 발동, E.G.O 스킬 제외, 반격 포함)\n\n적 또는 아군 사망 시 이번 전투동안 피쿼드호 소속 인격이 매턴 [PenetrateResultUp] 1, [Protection] 1, [CriticalDamageUp] 1 얻음 (전투당 최대 3회 발동)\n\n피쿼드호 소속의 인원이 공격을 적중했으면, 편성 순서가 가장 빠른 피쿼드호 소속 인격의 정신력 7 회복 (스킬당 1회)\n\n아군이 적 처치 시 편성 순서가 가장 빠른 피쿼드호 소속 인격의 정신력이 감소했으면, 정신력 15 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9212].desc
   limit: do 1430 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Breath], [PenetrateResultUp], [PlusCoinValueUp], [Protection], [CriticalDamageUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Breath] = 호흡 / Poise; [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up; [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost; [Protection] = 보호 / Protection; [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up
   EN: Activates when there are 3 or more The Pequod-faction Identities (counting Backup units)\n\nOn Hit with an Attack Skill against enemies with [Laceration] or 'Unique Bleed': Gain 3 [Breath] or +2 [Breath] Count (3 times per turn per Identity)\n\nOn Crit: 80% chance to gain 1 [PenetrateResultUp] next turn (2 times per turn per Identity; including E.G.O Skills and Counter Skills)\n- The Pequod-faction Identities gain 1 [PlusCoinValueUp] next turn as well (once per turn per Identity)\n\nOn Crit Heads Hit with a Base Skill: Inflict +1 more of the negative effect with that Coin (once per turn per Identity; including Counter Skills and excluding E.G.O Skills)\n\nOn enemy or ally death, The Pequod-faction Identities gain 1 [PenetrateResultUp], 1 [Protection], and 1 [CriticalDamageUp] each turn for the rest of this Encounter (3 times per Encounter)\n\nIf one of The Pequod-faction Identities attacks and hits an enemy, heal 7 SP for The Pequod-faction Identity with the earliest Deployment order (once per Skill)\n\nWhen an ally kills an enemy, heal 15 SP for The Pequod-faction Identity with the earliest Deployment order if said Identity lost SP
   PL: Działa przy min. 3 wystawionych Tożsamościach z Pequoda (z rezerwą)\n\nTrafienie atakiem wroga z [Laceration] lub spec. Krwawieniem: licznik efektu [Breath] +2 albo zyskuje [Breath] 3 (3 razy na turę na Tożsamość)\n\nPrzy krytycznym trafieniu 80% szans na [PenetrateResultUp] 1 na następną turę (2 razy na turę na Tożsamość; też E.G.O i Kontry)\n- Tożsamości z Pequoda dodatkowo na następną turę: [PlusCoinValueUp] 1 (1 raz)\n\nKrytyczne trafienie orłem bazową umiejętnością: nakładane nią negatywne efekty +1 (1 raz na turę; bez E.G.O, też Kontry)\n\nPo śmierci wroga lub sojusznika Tożsamości z Pequoda do końca walki co turę zyskują: [PenetrateResultUp] 1, [Protection] 1, [CriticalDamageUp] 1 (maks. 3 razy)\n\nGdy ktoś z Pequoda trafi atakiem, pierwsza w składzie Tożsamość z Pequoda odzyskuje 7 pkt Poczytalności (1 raz na umiejętność)\n\nGdy sojusznik zabije wroga, a ta Tożsamość straciła Poczytalność, odzyskuje ona 15 pkt
788. [Dar E.G.O [9212] — opis skrócony] 호흡 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9212].simpleDesc[abilityID=9212].simpleDesc
   limit: do 120 znaków
   EN: Gain Poise
   PL: Zyskuje Oddech
789. [Dar E.G.O [9212] — opis skrócony] 크리티컬 적중시 일정 확률로 다음 턴에 [PenetrateResultUp] 얻음, 조건 만족 시 다음 턴에 [PlusCoinValueUp] 얻음, 부정적인 효과 부여량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9212].simpleDesc[abilityID=92121].simpleDesc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [PenetrateResultUp], [PlusCoinValueUp]
   znaczenie tagów: [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up; [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost
   EN: On Crit: Chance to gain [PenetrateResultUp] next turn; gain [PlusCoinValueUp] and increase the amount of negative effect inflicted when conditions are met
   PL: Krytyki: szansa na [PenetrateResultUp], warunkowo [PlusCoinValueUp], więcej negatywnych efektów
790. [Dar E.G.O [9212] — opis skrócony] [PenetrateResultUp], [Protection], [CriticalDamageUp] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9212].simpleDesc[abilityID=92122].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PenetrateResultUp], [Protection], [CriticalDamageUp]
   znaczenie tagów: [PenetrateResultUp] = 관통 위력 증가 / Pierce Power Up; [Protection] = 보호 / Protection; [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up
   EN: Gain [PenetrateResultUp], [Protection], and [CriticalDamageUp]
   PL: Zyskuje: [PenetrateResultUp], [Protection], [CriticalDamageUp]
791. [Dar E.G.O [9212] — opis skrócony] 정신력 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9212].simpleDesc[abilityID=92123].simpleDesc
   (powtórzenie elementu 698 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
792. [Dar E.G.O [9213] — nazwa] 미니어처 대관람차
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].name
   limit: do 40 znaków
   EN: Miniature Ferris Wheel
   PL: Miniaturowy diabelski młyn
793. [Dar E.G.O [9213] — opis] 혈귀인 모든 아군의 기본 스킬 코인 위력 +1, 자신의 ([BloodDinner_Accumulation] / 10)%만큼 스킬 <noparse>피해량 증가</noparse>\n\n턴 종료 시, [Laceration]을 보유한 아군 중 가장 체력이 적은 인격 2명이 자신의 최대 체력의 5%만큼 체력을 회복하고 다음 턴 시작시 [SwirlingBloodPersonality] 10 얻음\n\n적 처치시, 해당 적의 (본체 최대 체력/10)만큼 [BloodDinner] 생성 (최대 50)\n\n턴 종료시 이번 턴에 사망한 아군이 있으면, 다음 턴에 모든 아군이 [Enhancement] 2 얻음\n\n적이 증원되는 전투에서 새로운 적이 등장하면, 전투 시작 시 해당 적에게 [Laceration] 5, [Laceration] 횟수 3 부여.\n아군에 <혈귀>가 있다면, 적이 증원될 때 모든 적의 [Laceration]을 2회 발동시키고, 모든 적의 [Laceration] 횟수 2 감소
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].desc
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [BloodDinner_Accumulation], [Laceration], [SwirlingBloodPersonality], [BloodDinner], [Enhancement]
   znaczenie tagów: [BloodDinner_Accumulation] = 누적 소모 혈찬 / Bloodfeast Consumed; [Laceration] = 출혈 / Bleed; [SwirlingBloodPersonality] = 일렁임【혈귀】 / Shimmering【Bloodfiend】; [BloodDinner] = 혈찬 / Bloodfeast; [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: All Bloodfiend allies: Base Skill Coin Power +1, deal +([BloodDinner_Accumulation] / 10)% Skill damage\n\nTurn End: Among allies with [Laceration], 2 allies with the least HP heal 5% HP and gain 10 [SwirlingBloodPersonality] at next Turn Start\n\nOn enemy Kill, increase [BloodDinner] by (enemy Core max HP / 10) (max 50)\n\nTurn End: If an ally died this turn, all allies gain 2 [Enhancement] next turn\n\nIn Encounters where backup enemies appear: When new enemies appear, inflict 5 [Laceration] and +3 [Laceration] Count against them at Combat Start.\nIf there is a <Bloodfiend> among allies: When new enemies enter the battle, activate [Laceration] on all enemies twice and reduce their [Laceration] Count by 2
   PL: Bazowe umiejętności Krwiopijców: moc monety +1, obrażenia umiejętności <noparse>większe</noparse> o ([BloodDinner_Accumulation] / 10)%\n\nNa koniec tury 2 Tożsamości z efektem [Laceration] z najniższym HP odzyskują 5% maks. HP i na początku następnej tury zyskują: [SwirlingBloodPersonality] 10\n\nPo zabiciu wroga tworzy [BloodDinner] (maks. HP jego Korpusu/10) (maks. 50)\n\nJeśli w tej turze zginął sojusznik, w następnej wszyscy sojusznicy zyskują: [Enhancement] 2\n\nGdy w walce z posiłkami pojawi się nowy wróg, na początku walki nakłada na niego: [Laceration] 5 (licznik 3).\nJeśli wśród sojuszników jest <Krwiopijca>, przy nadejściu posiłków wywołuje [Laceration] wszystkich wrogów 2 razy i zmniejsza ich licznik efektu [Laceration] o 2
794. [Dar E.G.O [9213] — opis skrócony] 기본 스킬 코인 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].simpleDesc[abilityID=9213].simpleDesc
   limit: do 120 znaków
   EN: Gain Base Skill Coin Power
   PL: Większa moc monet bazowych umiejętności
795. [Dar E.G.O [9213] — opis skrócony] 체력을 회복하고, [SwirlingBloodPersonality] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].simpleDesc[abilityID=92131].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SwirlingBloodPersonality]
   znaczenie tagów: [SwirlingBloodPersonality] = 일렁임【혈귀】 / Shimmering【Bloodfiend】
   EN: Heal HP and gain [SwirlingBloodPersonality]
   PL: Odzyskuje HP i zyskuje: [SwirlingBloodPersonality]
796. [Dar E.G.O [9213] — opis skrócony] 공격 위력 증가 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].simpleDesc[abilityID=92132].simpleDesc
   limit: do 120 znaków
   EN: Gain Attack Power Up
   PL: Zyskuje Wzrost Mocy Ataku
797. [Dar E.G.O [9213] — opis skrócony] 출혈 위력, 횟수 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].simpleDesc[abilityID=92133].simpleDesc
   limit: do 120 znaków
   EN: Inflict Bleed Potency and Count
   PL: Nakłada moc i licznik Krwawienia
798. [Dar E.G.O [9214] — nazwa] 달궈진 망치
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].name
   limit: do 40 znaków
   EN: Searing Hammer
   PL: Rozgrzany młot
799. [Dar E.G.O [9214] — opis] 적에게 [VibrationIgnition]이 있을 경우 다음 효과 적용\n- 기본 스킬 적중 시 [Combustion] 위력 1 부여 (스킬당 최대 3회)\n- 기본 스킬 적중 시 [VibrationIgnition]이 15 이상이면, [Combustion] 횟수 1 증가 (스킬당 최대 2회)\n- [Combustion] 3당, [VibrationExplosion]로 인한 흐트러짐 손상 +1% (최대 15%)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [VibrationIgnition], [Combustion], [VibrationExplosion]
   znaczenie tagów: [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Combustion] = 화상 / Burn; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: If the enemy has [VibrationIgnition], apply the following effects:\n- On Base Skill Hit, inflict 1 [Combustion] (3 times per Skill)\n- On Base Skill Hit, if the enemy has 15+ [VibrationIgnition], inflict +1 [Combustion] Count (2 times per Skill)\n- For every 3 [Combustion], +1% to Stagger Threshold raised by [VibrationExplosion] (max 15%)
   PL: Gdy wróg ma efekt [VibrationIgnition]:\n- Trafienie bazową umiejętnością nakłada: [Combustion] 1 (maks. 3 razy na umiejętność)\n- Gdy [VibrationIgnition] wynosi min. 15, trafienie bazową: licznik efektu [Combustion] +1 (maks. 2 razy na umiejętność)\n- Za każde 3 [Combustion] obrażenia przełamania od [VibrationExplosion] +1% (maks. 15%)
800. [Dar E.G.O [9214] — opis skrócony] 화상 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].simpleDesc[abilityID=9214].simpleDesc
   limit: do 120 znaków
   EN: Inflict Burn
   PL: Nakłada Oparzenie
801. [Dar E.G.O [9214] — opis skrócony] 진동 폭발 피해 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].simpleDesc[abilityID=92141].simpleDesc
   limit: do 120 znaków
   EN: Tremor Burst increases Stagger threshold further
   PL: Większe obrażenia od Wybuchu Drżenia
802. [Dar E.G.O [9215] — nazwa] 붉은색 넥타이
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9215].name
   limit: do 40 znaków
   EN: Red Necktie
   PL: Czerwony krawat
803. [Dar E.G.O [9215] — opis] [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬 3의 합 위력 +2, 피해량 +30%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9215].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Skill 3 that inflicts [Combustion] Potency, Count, or 'Unique Burn': Clash Power +2 and deal +30% damage
   PL: Umiejętność 3 nakładająca moc lub licznik efektu [Combustion] albo specjalne Oparzenie: siła starcia +2, obrażenia +30%
804. [Dar E.G.O [9215] — opis skrócony] 합 위력, 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9215].simpleDesc[abilityID=9215].simpleDesc
   limit: do 120 znaków
   EN: Gain Clash Power and deal more damage
   PL: Większa siła starcia i obrażenia
805. [Dar E.G.O [9216] — nazwa] 제식 복장 - 리우 협회
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9216].name
   limit: do 40 znaków
   EN: Uniform - Liu Assoc.
   PL: Strój regulaminowy - Stowarzyszenie Liu
806. [Dar E.G.O [9216] — opis] 턴 시작 시, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n리우 협회 소속 인격의 기본 공격 스킬의 더하기 코인 위력 +2 (빼기 코인 스킬일 경우, 기본 위력 +(8/코인 수) (최소 1, 소수점 버림))\n\n[Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬 3이 아닌 스킬의 피해량 +20%. (E.G.O 스킬 포함)\n\n[Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬 3의 더하기 코인 위력 +1 (빼기 코인 스킬일 경우, 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)), 피해량 +30%.\n- 동일한 소속 인격을 편성한 수당 해당 소속 인격의 해당 스킬 피해량 5% 증가 (최대 20%, 대기 인원 포함)\n\n턴 종료 시 정신력이 가장 낮은 아군 2명의 정신력 8 회복\n- 대상의 정신력이 0 이하면, 추가로 5 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9216].desc
   limit: do 1120 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Combustion] Potency, Count, or 'Unique Burn'. (except E.G.O Skills; except Backup Units)\n\nLiu Association Identities: Base Attack Skills gain Plus Coin Power +2 (Minus Coin Skills gain Base Power +(8 / # of Coins) (min 1; rounded down))\n\nNon-Skill 3 Skills (including E.G.O Skills) that inflict [Combustion] Potency, Count or 'Unique Burn' deal +20% damage\n\nSkill 3 that inflicts [Combustion] Potency, Count, or 'Unique Burn' gain Plus Coin Power +1 (Minus Coin Skills gain Base Power +(4 / # of Coins) (min 1; rounded down)) and deal +30% damage \n- Identities in a faction deal +5% damage for every same-faction Identity in the Team (max 20%; including Backup Units)\n\nTurn End: 2 allies with the least SP heal 8 SP\n- If affected allies are at 0 SP or lower, heal 5 additional SP
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc lub licznik efektu [Combustion] albo specjalne Oparzenie, działa przez całą walkę (bez E.G.O i rezerwowych)\n\nBazowe ataki Tożsamości Stowarzyszenia Liu: moc monet dodatnich +2 (ujemne: moc bazowa +(8/liczba monet) (min. 1, z zaokrągleniem w dół))\n\nObrażenia umiejętności innych niż Umiejętność 3 nakładających [Combustion] (moc/licznik) lub spec. Oparzenie +20%. (też E.G.O)\n\nUmiejętność 3 nakładająca [Combustion] lub spec. Oparzenie: moc monet dodatnich +1 (ujemne: moc bazowa +(4/liczba monet) (min. 1, w dół)), obrażenia +30%.\n- Za każdą wystawioną Tożsamość tej samej organizacji obrażenia tej umiejętności u jej członków +5% (maks. 20%, z rezerwą)\n\nNa koniec tury 2 sojuszników z najniższą Poczytalnością odzyskuje 8 pkt Poczytalności\n- Przy Poczytalności 0 lub mniej dodatkowo 5
807. [Dar E.G.O [9216] — opis skrócony] 스킬 위력, 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9216].simpleDesc[abilityID=9216].simpleDesc
   limit: do 120 znaków
   EN: Gain Skill Power and deal more damage
   PL: Większa moc i obrażenia umiejętności
808. [Dar E.G.O [9217] — nazwa] 누군가의 단말기
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9217].name
   limit: do 40 znaków
   EN: Someone's Device
   PL: Czyjś terminal
809. [Dar E.G.O [9217] — opis] 공격 종료 시 [IndexPrescriptTargetToEnemy]이 사망했으면, [IndexPrescriptTargetToEnemy]을 처치한 아군이 다음 턴에 [AzureResultUp] 1 얻고 생존한 무작위 적 1명의 [Sinking] 횟수 3 증가 (턴당 1회)\n- [IndexPrescriptTargetToEnemy]을 처치한 아군이 검지 소속 인격이면, [AzureResultUp] 대신 다음 턴에 [Enhancement] 1 얻음. (턴당 1회)\n\n턴 종료 시 검지 소속이면, 최대 체력의 (보유한 [KarmaOfIndexAlly] 수치)%만큼 피해를 입음.\n(이 효과로 흐트러짐 상태가 되지 않으며, 최대 체력의 20% 미만으로 체력이 감소하지 않음)\n이후 해당 효과로 피해를 입은 인격이 다음 턴에 (보유한 [KarmaOfIndexAlly] 수치/5) 만큼 [ResultEnhancement] 얻음 (최대 2)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9217].desc
   limit: do 900 znaków
   tokeny: zachowaj dokładnie: \n, [IndexPrescriptTargetToEnemy], [AzureResultUp], [Sinking], [Enhancement], [KarmaOfIndexAlly], [ResultEnhancement]
   znaczenie tagów: [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target; [AzureResultUp] = 우울 위력 증가 / Gloom Power Up; [Sinking] = 침잠 / Sinking; [Enhancement] = 공격 위력 증가 / Attack Power Up; [KarmaOfIndexAlly] = 카르마 / Karmic Consequence; [ResultEnhancement] = 위력 증가 / Power Up
   EN: Attack End: If [IndexPrescriptTargetToEnemy] is killed, the Identity who attacked and killed [IndexPrescriptTargetToEnemy] gains 1 [AzureResultUp] next turn; inflict +3 [Sinking] Count to 1 random surviving enemy (once per turn)\n- If the unit that killed [IndexPrescriptTargetToEnemy] is in The Index faction, gain 1 [Enhancement] instead of [AzureResultUp] next turn (once per turn)\n\nTurn End: The Index faction units take ([KarmaOfIndexAlly] Stack on self)% HP damage.\n(Does not get Staggered due to this effect; this damage does not reduce the allies' HP below 20% HP)\nThen, Identities who took damage due to the above effect gain ([KarmaOfIndexAlly] Stack on self / 5) [ResultEnhancement] next turn (max 2)
   PL: Jeśli po ataku [IndexPrescriptTargetToEnemy] nie żyje, zabójca (sojusznik) w następnej turze zyskuje: [AzureResultUp] 1, a licznik efektu [Sinking] 1 losowego żywego wroga +3 (1 raz na turę)\n- Tożsamość Wskaziciela zamiast [AzureResultUp] zyskuje: [Enhancement] 1. (1 raz na turę)\n\nNa koniec tury Tożsamości Wskaziciela otrzymują obrażenia równe (wartość [KarmaOfIndexAlly])% maks. HP.\n(Nie przełamuje; HP nie spada poniżej 20% maks.)\nZranione tak Tożsamości w następnej turze zyskują: [ResultEnhancement] (wartość [KarmaOfIndexAlly]/5) (maks. 2)
810. [Dar E.G.O [9217] — opis skrócony] 우울 위력 증가 얻음. 검지 소속이면 공격 위력 증가 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9217].simpleDesc[abilityID=9217].simpleDesc
   limit: do 120 znaków
   EN: Gain Gloom Power Up. The Index Identities gain Attack Power Up instead
   PL: Zyskuje Wzrost Mocy Przygnębienia. Wskaziciel: Wzrost Mocy Ataku
811. [Dar E.G.O [9217] — opis skrócony] 검지 소속이면 피해를 입고, 다음 턴에 위력 증가 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9217].simpleDesc[abilityID=92171].simpleDesc
   limit: do 120 znaków
   EN: The Index Identities take damage and gain Power Up next turn
   PL: Wskaziciel otrzymuje obrażenia i w następnej turze Wzrost Mocy
812. [Dar E.G.O [9218] — nazwa] 지령의 보살핌
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9218].name
   limit: do 40 znaków
   EN: Providence of the Prescript
   PL: Opieka Nakazu
813. [Dar E.G.O [9218] — opis] 전 턴에 스킬 효과로 [Sinking], [Sinking] 횟수 또는 특수 침잠을 부여했으면, 턴 시작 시 [Breath] 위력 3 또는 [Breath] 횟수 2 얻음 (인격 별로 턴당 1회)\n\n이번 전투 동안 해당 효과로 [Breath]을 누적 3회 이상 얻었으면, 다음 턴 부터 해당 수감자의 크리티컬 피해량 +30%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9218].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [Sinking], [Breath]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Breath] = 호흡 / Poise
   EN: Identities that inflicted [Sinking], [Sinking] Count, or 'Unique Sinking', gain 3 [Breath] or +2 [Breath] Count at Turn Start (once per turn per Identity)\n\nDuring the Encounter, if an Identity has gained [Breath] 3 times due to the above effect, starting from the next turn, the said Sinner deals +30% damage on Critical Hit
   PL: Jeśli w poprzedniej turze umiejętnością nałożono [Sinking], licznik [Sinking] lub spec. Zatonięcie, na początku tury zyskuje: [Breath] 3 albo [Breath] (licznik +2) (1 raz na turę na Tożsamość)\n\nPo 3 takich zyskach [Breath] w walce od następnej tury obrażenia krytyczne tego Grzesznika +30%
814. [Dar E.G.O [9218] — opis skrócony] 호흡 위력, 횟수 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9218].simpleDesc[abilityID=9218].simpleDesc
   (powtórzenie elementu 745 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
815. [Dar E.G.O [9218] — opis skrócony] 크리티컬 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9218].simpleDesc[abilityID=92181].simpleDesc
   (powtórzenie elementu 746 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
816. [Dar E.G.O [9219] — nazwa] 만능 도구
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9219].name
   limit: do 40 znaków
   EN: Omni-tool
   PL: Uniwersalne narzędzie
817. [Dar E.G.O [9219] — opis] 적에게 동일한 공격 유형의 스킬이 12번 적중 할 시 해당 공격 유형의 물리 내성 +0.1 (환상체일 경우 모든 부위, 적 별로 전투당 3회 적용, 이 효과로 내성은 2.0 초과가 될 수 없음)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9219].desc
   limit: do 280 znaków
   EN: When Skills of the same Attack Type hit an enemy 12 times, the enemy gains +0.1 Resistance against that Attack Type (3 times per Encounter per enemy/Abnormality Parts; this effect cannot raise Resistance value over 2.0)
   PL: Gdy wróg zostanie 12 razy trafiony umiejętnościami tego samego typu ataku, jego fizyczna odporność na ten typ +0,1 (u Anomalii: wszystkie części; 3 razy na walkę na wroga; nie ponad 2,0)
818. [Dar E.G.O [9219] — opis skrócony] 물리 내성 약화
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9219].simpleDesc[abilityID=9219].simpleDesc
   limit: do 120 znaków
   EN: Target becomes more vulnerable to an Attack Type
   PL: Osłabienie odporności fizycznej
819. [Dar E.G.O [19219] — nazwa] 만능 도구+
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19219].name
   limit: do 40 znaków
   EN: Omni-tool+
   PL: Uniwersalne narzędzie+
820. [Dar E.G.O [19219] — opis] 적에게 동일한 공격 유형의 스킬이 <style="upgradeHighlight">9번</style> 적중 할 시 해당 공격 유형의 물리 내성 +0.1 (환상체일 경우 모든 부위, 적 별로 전투당 3회 적용, 이 효과로 내성은 2.0 초과가 될 수 없음)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19219].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>
   EN: When Skills of the same Attack Type hit an enemy <style="upgradeHighlight">9 times</style>, the enemy gains +0.1 Resistance against that Attack Type (3 times per Encounter per enemy/Abnormality Parts; this effect cannot raise Resistance value over 2.0)
   PL: Gdy wróg zostanie <style="upgradeHighlight">9</style> razy trafiony umiejętnościami tego samego typu ataku, jego fizyczna odporność na ten typ +0,1 (u Anomalii: wszystkie części; 3 razy na walkę na wroga; nie ponad 2,0)
821. [Dar E.G.O [19219] — opis skrócony] 물리 내성 약화
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19219].simpleDesc[abilityID=19219].simpleDesc
   (powtórzenie elementu 818 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
822. [Dar E.G.O [29219] — nazwa] 만능 도구++
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29219].name
   limit: do 40 znaków
   EN: Omni-tool++
   PL: Uniwersalne narzędzie++
823. [Dar E.G.O [29219] — opis] 적에게 동일한 공격 유형의 스킬이 <style="upgradeHighlight">6번</style> 적중 할 시 해당 공격 유형의 물리 내성 +0.1 (환상체일 경우 모든 부위, 적 별로 전투당 3회 적용, 이 효과로 내성은 2.0 초과가 될 수 없음)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29219].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>
   EN: When Skills of the same Attack Type hit an enemy <style="upgradeHighlight">6 times</style>, the enemy gains +0.1 Resistance against that Attack Type (3 times per Encounter per enemy/Abnormality Parts; this effect cannot raise Resistance value over 2.0)
   PL: Gdy wróg zostanie <style="upgradeHighlight">6</style> razy trafiony umiejętnościami tego samego typu ataku, jego fizyczna odporność na ten typ +0,1 (u Anomalii: wszystkie części; 3 razy na walkę na wroga; nie ponad 2,0)
824. [Dar E.G.O [29219] — opis skrócony] 물리 내성 약화
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29219].simpleDesc[abilityID=29219].simpleDesc
   (powtórzenie elementu 818 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
825. [Dar E.G.O [9220] — nazwa] 도둑맞은 해결사 잡지
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9220].name
   limit: do 40 znaków
   EN: Stolen Fixer Magazine
   PL: Skradziony magazyn dla Fikserów
826. [Dar E.G.O [9220] — opis] 턴 시작 시, [HitResultUp] 1 얻음\n\n질투 완전 공명을 발동하였다면, 전투 시작 시 [HitDamageUp] 1 얻음\n\n중지 소속 인격이 4인 이상 있다면, 스테이지 시작 시 무작위 적 1명에게 [RetaliationBook] 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9220].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [HitResultUp], [HitDamageUp], [RetaliationBook]
   znaczenie tagów: [HitResultUp] = 타격 위력 증가 / Blunt Power Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up; [RetaliationBook] = 앙갚음 대상 / Vengeance Mark
   EN: Turn Start: Gain 1 [HitResultUp]\n\nCombat Start: Gain 1 [HitDamageUp] if Envy A-Reson. is activated\n\nEncounter Start: If there are 4 or more The Middle-faction Identities on the battlefield, apply [RetaliationBook] to a random enemy
   PL: Na początku tury zyskuje: [HitResultUp] 1\n\nPrzy pełnym rezonansie Zazdrości na początku walki zyskuje: [HitDamageUp] 1\n\nPrzy min. 4 Tożsamościach Środkowego Palca na początku etapu nakłada na 1 losowego wroga: [RetaliationBook]
827. [Dar E.G.O [9221] — nazwa] 열선 무기
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9221].name
   limit: do 40 znaków
   EN: Thermal Weapon
   PL: Broń termiczna
828. [Dar E.G.O [9221] — opis] 질투 속성 스킬 또는 반격 스킬 적중 시 [Laceration] 횟수 또는 [Combustion] 횟수 1 증가 (턴당 3회)\n\n전투 중 적의 [Laceration] 횟수가 1 아래로 떨어질 때, 해당 적이 보유한 [Combustion] 횟수가 2 이상이면, [Laceration] 횟수 대신 [Combustion] 횟수 감소 (턴당 3회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9221].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Combustion]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Combustion] = 화상 / Burn
   EN: On Hit with Envy Skill or Counter Skill, inflict +1 [Laceration] Count or +1 [Combustion] Count (3 times per turn)\n\nWhen [Laceration] Count on an enemy drops below 1 during combat, reduce [Combustion] Count instead if said enemy has 2+ [Combustion] Count (3 times per turn)
   PL: Trafienie umiejętnością typu Zazdrość lub Kontrą: licznik efektu [Laceration] lub [Combustion] +1 (3 razy na turę)\n\nGdy w walce licznik efektu [Laceration] wroga spadłby poniżej 1, a ma licznik [Combustion] min. 2, zamiast licznika [Laceration] spada licznik [Combustion] (3 razy na turę)
829. [Dar E.G.O [9221] — opis skrócony] 출혈, 화상 횟수 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9221].simpleDesc[abilityID=9221].simpleDesc
   limit: do 120 znaków
   EN: Inflict Bleed Count and Burn Count
   PL: Wzrost licznika Krwawienia i Oparzenia
830. [Dar E.G.O [9221] — opis skrócony] 화상 횟수 감소
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9221].simpleDesc[abilityID=92211].simpleDesc
   limit: do 120 znaków
   EN: Reduce Burn Count
   PL: Spada licznik Oparzenia
831. [Dar E.G.O [9222] — nazwa] 새하얀 캔버스
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9222].name
   limit: do 40 znaków
   EN: Pure-white Canvas
   PL: Śnieżnobiałe płótno
832. [Dar E.G.O [9222] — opis] [Laceration]이 15이상 있는 적에게 더하기 코인 공격 스킬 적중 시 정신력 3 회복 (인격 별로 턴당 1회)\n- 자신 혹은 대상이 부정적인 효과가 3개 이상이면, 대신 정신력 6 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9222].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: On Hit with Plus Coin Attack Skills against an enemy that has 15+ [Laceration], heal 3 SP (once per turn for each Identity)\n- If said Identity or target has 3+ types of negative effects, heal 6 SP instead
   PL: Trafienie atakiem z monetami dodatnimi wroga z [Laceration] min. 15 przywraca 3 pkt Poczytalności (1 raz na turę na Tożsamość)\n- Przy 3 lub więcej negatywnych efektach na sobie lub celu zamiast tego 6 pkt
833. [Dar E.G.O [9222] — opis skrócony] 정신력 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9222].simpleDesc[abilityID=9222].simpleDesc
   (powtórzenie elementu 698 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
834. [Dar E.G.O [9223] — nazwa] 범작
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9223].name
   limit: do 40 znaków
   EN: Average Artwork
   PL: Przeciętne dzieło
835. [Dar E.G.O [9223] — opis] 약지 소속 인격이 [Inspire]을 얻음\n\n[Inspire]을 보유한 약지 소속 인격의 색욕 속성 또는 참격 속성 스킬이 적중한 적에게 다음 턴에 [ObjectOfExploration] 부여\n- 적이 [ObjectOfExploration]를 이미 보유했을 시, [ObjectOfExploration]이 [PaintingMaterial]로 교체됨\n\n[PaintingMaterial]가 있는 대상을 [Inspire]을 보유한 약지 소속 인격이 처치했으면, 다음 턴에 [PlusCoinValueUp] 1 얻음 (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9223].desc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n, [Inspire], [ObjectOfExploration], [PaintingMaterial], [PlusCoinValueUp]
   znaczenie tagów: [Inspire] = 영감 / Spark of Inspiration; [ObjectOfExploration] = 탐구 대상 / Curio; [PaintingMaterial] = 그림 재료 / Art Medium; [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost
   EN: The Ring-faction Identities gain [Inspire]\n\nIf The Ring-faction Identity with [Inspire] hits an enemy with Lust or Slash Skills, inflict [ObjectOfExploration] on said enemy next turn\n- If the enemy already has [ObjectOfExploration], replace [ObjectOfExploration] with [PaintingMaterial]\n\nIf The Ring-faction Identity with [Inspire] kills an enemy that has [PaintingMaterial], said Identity gains 1 [PlusCoinValueUp] next turn (once per turn)
   PL: Tożsamości Małego Palca zyskują: [Inspire]\n\nWróg trafiony ich umiejętnością typu Żądza lub Cięcie (przy [Inspire]) dostaje na następną turę: [ObjectOfExploration]\n- Jeśli już ma [ObjectOfExploration], zmienia się w [PaintingMaterial]\n\nGdy Tożsamość Małego Palca z [Inspire] zabije cel z [PaintingMaterial], w następnej turze zyskuje: [PlusCoinValueUp] 1 (1 raz na turę)
836. [Dar E.G.O [9223] — opis skrócony] [ObjectOfExploration] 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9223].simpleDesc[abilityID=9223].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ObjectOfExploration]
   znaczenie tagów: [ObjectOfExploration] = 탐구 대상 / Curio
   EN: Inflict [ObjectOfExploration]
   PL: Nakłada: [ObjectOfExploration]
837. [Dar E.G.O [9223] — opis skrócony] [PlusCoinValueUp] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9223].simpleDesc[abilityID=92231].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PlusCoinValueUp]
   znaczenie tagów: [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost
   EN: Gain [PlusCoinValueUp]
   PL: Zyskuje: [PlusCoinValueUp]
838. [Dar E.G.O [9224] — nazwa] 수작
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9224].name
   limit: do 40 znaków
   EN: Exquisite Artwork
   PL: Znakomite dzieło
839. [Dar E.G.O [9224] — opis] 약지 소속 인격이 [Inspire]을 얻음\n\n[Inspire]을 보유한 약지 소속 인격의 공격 스킬이 적중한 적에게 [ObjectOfExploration] 부여\n- 적이 [ObjectOfExploration]를 이미 보유했을 시, [ObjectOfExploration]이 [PaintingMaterial]로 교체됨\n\n[PaintingMaterial]가 있는 대상을 [Inspire]을 보유한 약지 소속 인격이 처치했으면,\n해당 약지 소속 인격이 [Inspire]을 잃고 [GreatAesthetics]을 얻음\n\n[Laceration]이 15이상 있는 적에게 더하기 코인 공격 스킬 적중 시 정신력 3 회복 (인격 별로 턴당 1회)\n- 자신 혹은 대상이 부정적인 효과가 3개 이상이면, 대신 정신력 6 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9224].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: \n, [Inspire], [ObjectOfExploration], [PaintingMaterial], [GreatAesthetics], [Laceration]
   znaczenie tagów: [Inspire] = 영감 / Spark of Inspiration; [ObjectOfExploration] = 탐구 대상 / Curio; [PaintingMaterial] = 그림 재료 / Art Medium; [GreatAesthetics] = 훌륭한 미감 / Exquisite Aesthetics; [Laceration] = 출혈 / Bleed
   EN: The Ring-faction Identities gain [Inspire]\n\nIf The Ring-faction Identity with [Inspire] hits an enemy, inflict [ObjectOfExploration] on said enemy\n- If the enemy already has [ObjectOfExploration], replace [ObjectOfExploration] with [PaintingMaterial]\n\nIf The Ring-faction Identity with [Inspire] kills an enemy that has [PaintingMaterial], said Identity loses [Inspire] and gains [GreatAesthetics]\n\nOn Hit with Plus Coin Attack Skills against an enemy that has 15+ [Laceration], heal 3 SP (once per turn for each Identity)\n- If said Identity or target has 3+ types of negative effects, heal 6 SP instead
   PL: Tożsamości Małego Palca zyskują: [Inspire]\n\nWróg trafiony ich atakiem (przy [Inspire]) dostaje: [ObjectOfExploration]\n- Jeśli już ma [ObjectOfExploration], zmienia się w [PaintingMaterial]\n\nGdy Tożsamość Małego Palca z [Inspire] zabije cel z [PaintingMaterial],\ntraci [Inspire] i zyskuje: [GreatAesthetics]\n\nTrafienie atakiem z monetami dodatnimi wroga z [Laceration] min. 15 przywraca 3 pkt Poczytalności (1 raz na turę na Tożsamość)\n- Przy 3 lub więcej negatywnych efektach na sobie lub celu zamiast tego 6 pkt
840. [Dar E.G.O [9224] — opis skrócony] [Inspire] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9224].simpleDesc[abilityID=9224].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Inspire]
   znaczenie tagów: [Inspire] = 영감 / Spark of Inspiration
   EN: Gain [Inspire]
   PL: Zyskuje: [Inspire]
841. [Dar E.G.O [9224] — opis skrócony] [ObjectOfExploration] 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9224].simpleDesc[abilityID=92241].simpleDesc
   (powtórzenie elementu 836 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
842. [Dar E.G.O [9224] — opis skrócony] [GreatAesthetics] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9224].simpleDesc[abilityID=92242].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [GreatAesthetics]
   znaczenie tagów: [GreatAesthetics] = 훌륭한 미감 / Exquisite Aesthetics
   EN: Gain [GreatAesthetics]
   PL: Zyskuje: [GreatAesthetics]
843. [Dar E.G.O [9225] — nazwa] 거미줄
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9225].name
   limit: do 40 znaków
   EN: The Spider's Thread
   PL: Pajęczyny
844. [Dar E.G.O [9225] — opis] 수비 스킬 사용 시 다음 턴에 스킬 3 피해량 +10% (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9225].desc
   limit: do 120 znaków
   EN: Allies who use Defense Skill deal +10% damage with Skill 3 next turn (once per turn)
   PL: Po użyciu umiejętności obronnej w następnej turze obrażenia Umiejętności 3 +10% (1 raz na turę)
845. [Dar E.G.O [9225] — opis skrócony] 스킬 3 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9225].simpleDesc[abilityID=9225].simpleDesc
   limit: do 120 znaków
   EN: Skill 3 deals more damage
   PL: Wzrost obrażeń Umiejętności 3
846. [Dar E.G.O [19225] — nazwa] 거미줄+
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19225].name
   limit: do 40 znaków
   EN: The Spider's Thread+
   PL: Pajęczyny+
847. [Dar E.G.O [19225] — opis] 수비 스킬 사용 시 다음 턴에 스킬 3 피해량 <style="upgradeHighlight">+15%</style> (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19225].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>
   EN: Allies who use Defense Skill deal <style="upgradeHighlight">+15%</style> damage with Skill 3 next turn (once per turn)
   PL: Po użyciu obrony w następnej turze obrażenia Umiejętności 3 <style="upgradeHighlight">+15%</style> (1 raz na turę)
848. [Dar E.G.O [19225] — opis skrócony] 스킬 3 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19225].simpleDesc[abilityID=19225].simpleDesc
   (powtórzenie elementu 845 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
849. [Dar E.G.O [29225] — nazwa] 거미줄++
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29225].name
   limit: do 40 znaków
   EN: The Spider's Thread++
   PL: Pajęczyny++
850. [Dar E.G.O [29225] — opis] 수비 스킬 사용 시 다음 턴에 스킬 3 피해량 <style="upgradeHighlight">+20%</style> (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29225].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>
   EN: Allies who use Defense Skill deal <style="upgradeHighlight">+20%</style> damage with Skill 3 next turn (once per turn)
   PL: Po użyciu obrony w następnej turze obrażenia Umiejętności 3 <style="upgradeHighlight">+20%</style> (1 raz na turę)
851. [Dar E.G.O [29225] — opis skrócony] 스킬 3 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29225].simpleDesc[abilityID=29225].simpleDesc
   (powtórzenie elementu 845 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
852. [Dar E.G.O [9226] — nazwa] 누군가의 푸른 검
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9226].name
   limit: do 40 znaków
   EN: Someone's Azure Blade
   PL: Czyjś błękitny miecz
853. [Dar E.G.O [9226] — opis] 전투 시작 시 보호막이 있으면, [CriticalDamageUp] 1 얻음\n아군의 스킬이 크리티컬 적중 시, 다음 턴에 해당 아군이 ([Breath] 수치/5)만큼 보호막을 얻음 (최대 15)\n\n[거미집 소지 제자 싱클레어 전용 효과]\n전투 종료 시, 자신의 [Breath] 횟수가 30을 초과하면, [Breath] 횟수를 10 소모하여 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림 (턴당 1회)\nE.G.O 기프트 ‘캐스크 스피리츠’의 효과 중 전투 종료 시, 자신의 [Breath] 위력이 40을 초과하면, [Breath] 위력을 15 소모하여 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림 효과를 적용 받지 않음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9226].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: \n, [CriticalDamageUp], [Breath]
   znaczenie tagów: [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up; [Breath] = 호흡 / Poise
   EN: Combat Start: Allies with Shield gain 1 [CriticalDamageUp]\nOn Crit with ally Skill, said ally gains Shield equal to ([Breath] / 5) for the next turn (max 15)\n\n[The House of Spiders: The Pinky Apprentice Sinclair exclusive effect]\nCombat End: At more than 30 [Breath] Count, consume 10 [Breath] Count to Discard 1 Skill of the lowest Rank in all of this unit's Skill Slots (once per turn)\n\nAmong the E.G.O Gift "Cask Spirits" effects, the following does not apply to this unit:\n"Combat End: at more than 40 [Breath] Potency, consume 15 [Breath] Potency to Discard 1 Skill of the lowest rank in all of that unit's Skill Slots (once per turn for each character)"
   PL: Jeśli na początku walki ma Tarczę, zyskuje: [CriticalDamageUp] 1\nPo krytycznym trafieniu sojusznik w następnej turze zyskuje Tarczę równą ([Breath]/5) (maks. 15)\n\n[Efekt tylko dla Tożsamości Sinclair (Dom Pająków: Uczeń Małego Palca)]\nNa koniec walki przy liczniku efektu [Breath] powyżej 30 zużywa licznik 10, by odrzucić 1 umiejętność najniższej rangi we wszystkich swoich slotach (1 raz na turę)\nNie działa na niego efekt E.G.O Giftu ‘Cask Spirits’: odrzucanie po zużyciu mocy [Breath] na koniec walki
854. [Dar E.G.O [9226] — opis skrócony] [CriticalDamageUp] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9226].simpleDesc[abilityID=9226].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalDamageUp]
   znaczenie tagów: [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up
   EN: Gain [CriticalDamageUp]
   PL: Zyskuje: [CriticalDamageUp]
855. [Dar E.G.O [9226] — opis skrócony] 보호막 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9226].simpleDesc[abilityID=92261].simpleDesc
   limit: do 120 znaków
   EN: Gain Shield
   PL: Zyskuje Tarczę
856. [Dar E.G.O [9226] — opis skrócony] 거미집 소지 제자 싱클레어 전용 효과
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9226].simpleDesc[abilityID=92262].simpleDesc
   limit: do 120 znaków
   EN: The House of Spiders: The Pinky Apprentice Sinclair exclusive effect
   PL: Efekt tylko dla: Sinclair (Uczeń Małego Palca)
857. [Dar E.G.O [9227] — nazwa] 귀기 서린 환도
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9227].name
   limit: do 40 znaków
   EN: Baleful Hwando
   PL: Upiorna szabla
858. [Dar E.G.O [9227] — opis] 전투를 6회 승리할 시 해당 E.G.O 기프트가 변경됨\n{0}\n\n모든 아군이 받는 피해 20% 증가, 합위력 -1
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9227].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: This E.G.O Gift changes after 6 Encounter wins\n{0}\n\nFor all allies: Take +20% damage, Clash Power -1
   PL: Po 6 wygranych walkach ten E.G.O Gift ulega przemianie\n{0}\n\nWszyscy sojusznicy: otrzymywane obrażenia +20%, siła starcia -1
859. [Dar E.G.O [9227] — opis skrócony] 받는 피해 증가, 합위력 감소
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9227].simpleDesc[abilityID=9227].simpleDesc
   limit: do 120 znaków
   EN: Take more damage and lose Clash Power
   PL: Większe otrzymywane obrażenia, mniejsza siła starcia
860. [Dar E.G.O [9228] — nazwa] 신검합일
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9228].name
   limit: do 40 znaków
   EN: One with the Blade
   PL: Jedność ciała i miecza
861. [Dar E.G.O [9228] — opis] 모든 아군이 가하는 피해 25% 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9228].desc
   limit: do 120 znaków
   EN: All allies deal +25% damage
   PL: Obrażenia zadawane przez wszystkich sojuszników +25%
862. [Dar E.G.O [9228] — opis skrócony] 가하는 피해 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9228].simpleDesc[abilityID=9228].simpleDesc
   limit: do 120 znaków
   EN: Deal more damage
   PL: Większe zadawane obrażenia
863. [Dar E.G.O [9229] — nazwa] 빛바랜 건틀릿
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9229].name
   limit: do 40 znaków
   EN: Tarnished Gauntlet
   PL: Wyblakła rękawica
864. [Dar E.G.O [9229] — opis] 전투를 6회 승리할 시 해당 E.G.O 기프트가 변경됨\n{0}\n\n모든 아군의 속도 최소, 최댓값 5 감소 (1미만으로 내려가지 않음)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9229].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: This E.G.O Gift changes after 6 Encounter wins\n{0}\n\nMin & Max Speed -5 for all allies (this effect cannot reduce Speed below 1)
   PL: Po 6 wygranych walkach ten E.G.O Gift ulega przemianie\n{0}\n\nMin. i maks. szybkość wszystkich sojuszników -5 (nie spada poniżej 1)
865. [Dar E.G.O [9229] — opis skrócony] 속도 감소
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9229].simpleDesc[abilityID=9229].simpleDesc
   limit: do 120 znaków
   EN: Reduce Speed
   PL: Spadek szybkości
866. [Dar E.G.O [9230] — nazwa] 황금빛 시간
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9230].name
   limit: do 40 znaków
   EN: Golden Hour
   PL: Złocisty czas
867. [Dar E.G.O [9230] — opis] 모든 아군의 속도 최소, 최댓값 3 증가\n자신보다 속도가 4 이상 느린 대상에게 스킬의 최종 위력 +2\n적에게 공격 적중 시 다음 턴에 속박 1 부여 (턴당 4회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9230].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Min & Max Speed +3 for all allies\nFinal Power +2 when using Skills against slower targets with 4+ Speed difference\nOn Hit against an enemy, inflict 1 Bind next turn (4 times per turn)
   PL: Min. i maks. szybkość wszystkich sojuszników +3\nMoc końcowa umiejętności na cel o min. 4 wolniejszy +2\nTrafienie wroga nakłada na następną turę: Spętanie 1 (4 razy na turę)
868. [Dar E.G.O [9230] — opis skrócony] 속도 증가, 최종 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9230].simpleDesc[abilityID=9230].simpleDesc
   limit: do 120 znaków
   EN: Gain Speed and Final Power
   PL: Wzrost szybkości i mocy końcowej
869. [Dar E.G.O [9231] — nazwa] 그날의 기록
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9231].name
   limit: do 40 znaków
   EN: Record Logs of That Day
   PL: Zapis tamtego dnia
870. [Dar E.G.O [9231] — opis] 전투를 6회 승리할 시 해당 E.G.O 기프트가 변경됨\n{0}\n\n턴 시작 시 흐트러짐 상태가 아닌 무작위 아군 1명 강제 흐트러짐 발생
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9231].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: This E.G.O Gift changes after 6 Encounter wins\n{0}\n\nTurn Start: A random ally who is not Staggered enters a forced Stagger state
   PL: Po 6 wygranych walkach ten E.G.O Gift ulega przemianie\n{0}\n\nNa początku tury 1 losowy sojusznik bez przełamania zostaje przymusowo przełamany
871. [Dar E.G.O [9231] — opis skrócony] 흐트러짐
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9231].simpleDesc[abilityID=9231].simpleDesc
   limit: do 120 znaków
   EN: Gets Staggered
   PL: Przełamanie
872. [Dar E.G.O [9232] — nazwa] 가능성
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9232].name
   limit: do 40 znaków
   EN: Potentialities
   PL: Możliwości
873. [Dar E.G.O [9232] — opis] 피해로 인한 흐트러짐 상태가 되었을 때 흐트러짐 상태를 해제. 최대 체력의 50%만큼 보호막을 얻고, 자신에게 부여된 해제 가능한 부정적인 효과 중 무작위 1개 제거\n(강제 흐트러짐 제외, 전투당 2회 발동)\n위 효과 발동 후 다음 턴 시작 시 호흡 위력 20 얻음 (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9232].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When Staggered due to damage, recover from Stagger; then gain Shield equal to 50% of Max HP and remove 1 random removable negative effect on self (excluding forced Staggers, 2 times per Encounter)\n\nGain 20 Poise at the start of the next turn after activating the above effect (once per turn)
   PL: Gdy obrażenia przełamią sojusznika, usuwa przełamanie. Zyskuje Tarczę równą 50% maks. HP i usuwa 1 losowy usuwalny negatywny efekt\n(bez wymuszonego przełamania, 2 razy na walkę)\nPo tym na początku następnej tury zyskuje moc Oddechu 20 (1 raz na turę)
874. [Dar E.G.O [9232] — opis skrócony] 흐트러짐 상태 해제, 부정적인 효과 제거
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9232].simpleDesc[abilityID=9232].simpleDesc
   limit: do 120 znaków
   EN: Recover from Stagger; remove negative effect
   PL: Usuwa przełamanie i negatywny efekt
875. [Dar E.G.O [9242] — nazwa] 봉이 인형
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9242].name
   limit: do 40 znaków
   EN: Bongy Plush
   PL: Pluszowy Bongi
876. [Dar E.G.O [9242] — opis] 층 클리어 시 보유한 코스트가 1.5배씩 늘어남\n\n- 보유한 기프트 개수 1개당, 피해량 0.5% 증가 (현재 {0}%. 최대 100%)\n- 보유한 기프트 개수 20개당, 턴 시작 시 [Enhancement] 1 얻음 (현재 {1} 얻음. 최대 10)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9242].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n, [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Multiply Cost owned by 1.5 upon clearing a Floor\n\n- Deal +0.5% damage for every E.G.O Gift owned (Current: +{0}%; max 100%)\n- Turn Start: Gain 1 [Enhancement] for every 20 E.G.O Gift owned (Current Stack: {1}; max 10)
   PL: Po ukończeniu piętra posiadany Koszt rośnie 1,5 raza\n\n- Za każdy posiadany Dar obrażenia +0,5% (teraz {0}%, maks. 100%)\n- Za każde 20 Darów na początku tury zyskuje: [Enhancement] 1 (teraz {1}, maks. 10)
877. [Dar E.G.O [9242] — opis skrócony] 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9242].simpleDesc[abilityID=9242].simpleDesc
   limit: do 120 znaków
   EN: Deal more damage
   PL: Wzrost Obrażeń
878. [Dar E.G.O [9242] — opis skrócony] [Enhancement] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9242].simpleDesc[abilityID=92421].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: Gain [Enhancement]
   PL: Zyskuje: [Enhancement]
879. [Dar E.G.O [9256] — nazwa] 불완전한 예지안
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9256].name
   limit: do 50 znaków
   EN: Imperfect Eye of Precognition
   PL: Niedoskonałe oko przewidywania
880. [Dar E.G.O [9256] — opis] 아군이 사용하는 스킬의 코인 위력 +(8/ 코인 수) (더하기 코인 적용), 최종 위력 +(8 / 코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n[편성 1번 인격 전용 효과]\n- 합 진행 시 매 합마다 자신이 [LookingFutureMirror] 1 얻음. 대상에게 [Vibration]과 [Combustion] 2 부여 (스킬당 최대 10회)\n- 합 승리 시 메인 타겟에게 [VibrationIgnition]로 [Switch_Vibration]하고, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- 스킬 적중 시 대상이 흐트러짐 상태라면, 가하는 피해량 +30%\n- 크리티컬 적중 시 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (스킬당 2회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9256].desc
   limit: do 940 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [LookingFutureMirror], [Vibration], [Combustion], [VibrationIgnition], [Switch_Vibration], [VibrationExplosion]
   znaczenie tagów: [LookingFutureMirror] = 순간의 예지 / Glimpse of Precognition; [Vibration] = 진동 / Tremor; [Combustion] = 화상 / Burn; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\n[Effects apply only to #1 Deployed Identity]\n- In a Clash, gain 1 [LookingFutureMirror] with every Clash. Inflict 2 [Vibration] and [Combustion] on target (10 times per Skill)\n- On Clash Win, trigger [Switch_Vibration] into [VibrationIgnition] and trigger [VibrationExplosion] on the main target. Target loses 1 [Vibration] Count\n- On Hit with a Skill, if target is Staggered, deal +30% damage\n- On Crit, trigger [VibrationExplosion]. Target loses 1 [Vibration] Count (2 times per Skill)
   PL: Umiejętności sojuszników: moc monety +(8 / liczba monet) (przy monetach dodatnich), moc końcowa +(8 / liczba monet) (przy monetach ujemnych) (min. +1, z zaokrągleniem <noparse>w dół</noparse>, także umiejętności E.G.O)\n\n[Efekt tylko dla Tożsamości z 1. miejsca]\n- Przy każdym starciu zyskuje: [LookingFutureMirror] 1. Nakłada na cel po 2 efekty: [Vibration], [Combustion] (maks. 10 razy na umiejętność)\n- Po wygranym starciu wywołuje na głównym celu [Switch_Vibration] (nowy rodzaj: [VibrationIgnition]) oraz [VibrationExplosion]. [Vibration] celu: licznik -1\n- Jeśli przy trafieniu umiejętnością cel jest przełamany, zadawane obrażenia +30%\n- Przy trafieniu krytycznym wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1 (2 razy na umiejętność)
881. [Dar E.G.O [9257] — nazwa] 남겨진 신탁
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].name
   limit: do 40 znaków
   EN: The Abandoned Oracle
   PL: Pozostawiona wyrocznia
882. [Dar E.G.O [9257] — opis] 아군이 사용하는 스킬의 코인 위력 +(8/ 코인 수) (더하기 코인 적용), 최종 위력 +(8 / 코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n합 진행 시, 대상의 [Sinking]과 자신의 [Breath]의 합 30당, 합 위력 +1 (최대 5)\n\n[SuperCoin]의 피해량 +25%\n[SuperCoin]으로 피해를 받을 때, 피해량 -25%,\n\n[검지 소속 인격 전용 효과]\n- 전장에 처음으로 등장할 때, [BlessingOfIndexPrescriptAlly] 6 얻음\n· [UnlockBuff_Base]을 획득 가능한 인격일 경우, 추가로 [UnlockBuffAlly_2] 얻음\n- [IndexPrescriptTargetToEnemy]을 보유한 적에게 입히는 피해량 +50%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].desc
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Sinking], [Breath], [SuperCoin], [BlessingOfIndexPrescriptAlly], [UnlockBuff_Base], [UnlockBuffAlly_2], [IndexPrescriptTargetToEnemy]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [Breath] = 호흡 / Poise; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [BlessingOfIndexPrescriptAlly] = 지령의 가호 / Grace of the Prescript; [UnlockBuff_Base] = 해금 / Unlock; [UnlockBuffAlly_2] = 해금 - II / Unlock - II; [IndexPrescriptTargetToEnemy] = 지령 대상 / The Prescript's Target
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\nIn a Clash, gain Clash Power +1 for every 30 ([Sinking] on target + [Breath] on self) (max 5)\n\nDeal +25% damage with [SuperCoin]s\nTake -25% damage from [SuperCoin]s\n\n[The Index-faction Exclusive Effect]\n- Upon entering the Encounter for the first time, gain 6 [BlessingOfIndexPrescriptAlly]\n· If the unit is an Identity that can gain [UnlockBuff_Base], gain [UnlockBuffAlly_2] as well\n- Deal +50% damage against [IndexPrescriptTargetToEnemy]
   PL: Umiejętności sojuszników: moc monety +(8 / liczba monet) (przy monetach dodatnich), moc końcowa +(8 / liczba monet) (przy monetach ujemnych) (min. +1, z zaokrągleniem <noparse>w dół</noparse>, także umiejętności E.G.O)\n\nW starciu za każde 30 sumy efektu [Sinking] celu i efektu [Breath] na sobie: siła starcia +1 (maks. 5)\n\n[SuperCoin]: obrażenia +25%\nObrażenia otrzymywane od efektu [SuperCoin] -25%,\n\n[Efekt tylko dla Tożsamości Wskaziciela]\n- Po pierwszym wejściu na pole bitwy zyskuje: [BlessingOfIndexPrescriptAlly] 6\n· Jeśli Tożsamość może zyskać [UnlockBuff_Base], dodatkowo zyskuje: [UnlockBuffAlly_2]\n- Obrażenia zadawane wrogom z efektem [IndexPrescriptTargetToEnemy] +50%
883. [Dar E.G.O [9257] — opis skrócony] 아군의 코인 위력 또는 최종 위력이 크게 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].simpleDesc[abilityID=98270].simpleDesc
   limit: do 120 znaków
   EN: Allies gain a significant amount of Coin Power or Final Power
   PL: Znacznie zwiększa moc monety lub moc końcową sojuszników
884. [Dar E.G.O [9257] — opis skrócony] 대상의 침잠과 자신의 호흡의 합에 비례하여 합 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].simpleDesc[abilityID=9257].simpleDesc
   limit: do 120 znaków
   EN: Gain Clash Power based on the sum of Sinking on target and Poise on self
   PL: Siła starcia rośnie wraz z sumą Zatonięcia celu i własnego Oddechu
885. [Dar E.G.O [9257] — opis skrócony] 파괴 불가 코인의 피해량 +25%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].simpleDesc[abilityID=92571].simpleDesc
   limit: do 120 znaków
   EN: Deal +25% damage with Unbreakable Coins
   PL: Niezniszczalne Monety: obrażenia +25%
886. [Dar E.G.O [9257] — opis skrócony] 지령 대상을 보유한 적에게 가하는 피해량 +50%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].simpleDesc[abilityID=92572].simpleDesc
   limit: do 120 znaków
   EN: Deal +50% damage against The Prescript's Target
   PL: Obrażenia zadawane wrogom z efektem Cel Nakazu +50%
887. [Dar E.G.O [9258] — nazwa] 앙갚음 장부 : 번외
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9258].name
   limit: do 40 znaków
   EN: The Book of Vengeance: Annex
   PL: Księga zemsty: aneks
888. [Dar E.G.O [9258] — opis] 아군이 사용하는 스킬의 코인 위력 +(8/ 코인 수) (더하기 코인 적용), 최종 위력 +(8 / 코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n스테이지 시작시 전장에 있는 중지 소속 아군 1명당 모든 아군이 보호막 50씩 얻음 (대기 인원 미포함, 이 효과로 획득한 보호막은 턴 종료시에도 사라지지 않음)\n\n 중지 소속 아군이 질투 속성이나 타격 속성 기본 스킬 공격 종료 시 입힌 스킬 피해량의 10%만큼 체력 회복\n- 반격 스킬로 발동했을 경우, 대신 입힌 스킬 피해량의 20%만큼 체력 회복\n- 초과된 체력 회복량은 보호막으로 획득함 (이 효과로 획득한 보호막은 턴 종료시에도 사라지지 않음)\n\n전투 시작시, 장착한 수비 스킬 수만큼 해당 턴 동안 중지 소속 아군의 공격 레벨이 증가 (최대 12)\n- 장착한 수비 스킬 수가 6 이상이면, 질투 속성 기본 스킬 피해량 +30%, 초과한 수비 스킬 수만큼 추가로 +10% (최대 추가 증가량 60%)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9258].desc
   limit: do 1320 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\nEncounter Start: All allies gain 50 Shield for every The Middle-faction allied unit on the field (excluding Backup units; Shield gained via this effect does not expire at Turn End)\n\nAttack End with The Middle-faction allied units' Envy or Blunt Base Skills: Heal 10% of Skill damage dealt\n- If this effect is triggered by a Counter Skill, heal 20% of Skill damage dealt instead\n- Excess HP healed is converted into Shield (Shield gained via this effect does not expire at Turn End)\n\nCombat Start: The Middle-faction allied units gain Offense Level for the turn based on the number of Defense Skills equipped (max 12 Offense Level)\n- If 6+ Defense Skills are equipped, deal +30% damage with Envy Base Skills\n- Deal an additional +10% damage for every Defense Skill equipped beyond 6 (max 60%)
   PL: Umiejętności sojuszników: moc monety +(8 / liczba monet) (przy monetach dodatnich), moc końcowa +(8 / liczba monet) (przy monetach ujemnych) (min. +1, z zaokrągleniem <noparse>w dół</noparse>, także umiejętności E.G.O)\n\nNa początku etapu za każdego sojusznika ze Środkowego Palca na polu bitwy wszyscy sojusznicy zyskują po 50 pkt Tarczy (bez rezerwowych; ta Tarcza nie znika na koniec tury)\n\n Po ataku bazową umiejętnością typu Zazdrość lub Uderzenie sojusznik ze Środkowego Palca odzyskuje HP równe 10% obrażeń zadanych umiejętnością\n- Jeśli była to Kontra, odzyskuje zamiast tego 20%\n- Nadmiar leczenia staje się Tarczą (ta Tarcza nie znika na koniec tury)\n\nNa początku walki poziom ataku sojuszników ze Środkowego Palca rośnie w tej turze o liczbę wystawionych umiejętności obronnych (maks. 12)\n- Przy co najmniej 6 umiejętnościach obronnych: obrażenia bazowych umiejętności Zazdrości +30%, i dodatkowo +10% za każdą umiejętność obronną ponad 6 (maks. +60%)
889. [Dar E.G.O [9259] — nazwa] 작품이 된 마에스트로 링
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9259].name
   limit: do 50 znaków
   EN: A Maestro's Ring-Turned-Artwork
   PL: Pierścień Maestra przemieniony w dzieło
890. [Dar E.G.O [9259] — opis] 아군이 사용하는 스킬의 코인 위력 +(8/ 코인 수) (더하기 코인 적용), 최종 위력 +(8 / 코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n약지 소속 인격이 기본 공격 스킬 사용 시, 대상에게 부여된 부정적인 효과의 개수에 따라 해당 스킬에 아래 효과 적용\n- 2 ~ : 합 위력 +2\n- 4 ~ : 피해량 +15%\n- 6 ~ : 코인 효과로 부여하는 부정적인 효과의 위력, 횟수 부여값 +1\n- 7 ~ : 기본 위력 +2\n- 8 ~ : 피해량 +35%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9259].desc
   limit: do 720 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\nWhen The Ring-faction Identities use Base Attack Skills, apply the following effects based on the number of negative effect types on the target:\n- 2+: Clash Power +2\n- 4+: Deal +15% damage\n- 6+: Inflict +1 more Potency and Count of negative effects via Coin effects\n- 7+: Base Power +2\n- 8+: Deal +35% damage
   PL: Umiejętności sojuszników: moc monety +(8 / liczba monet) (przy monetach dodatnich), moc końcowa +(8 / liczba monet) (przy monetach ujemnych) (min. +1, z zaokrągleniem <noparse>w dół</noparse>, także umiejętności E.G.O)\n\nGdy Tożsamość Serdecznego Palca używa bazowej umiejętności ataku, umiejętność zyskuje efekty zależnie od liczby negatywnych efektów na celu:\n- od 2: siła starcia +2\n- od 4: obrażenia +15%\n- od 6: moc i licznik negatywnych efektów nakładanych monetami +1\n- od 7: moc bazowa +2\n- od 8: obrażenia +35%
891. [Dar E.G.O [9250] — nazwa] 보급형 K사 앰플
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9250].name
   limit: do 40 znaków
   EN: Mid-range K Corp. Ampule
   PL: Popularna ampułka K Corp.
892. [Dar E.G.O [9250] — opis] [편성 순서 1번 인격 전용 효과]\n스테이지 시작시, [KAmpouleMirror] 1 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9250].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [KAmpouleMirror]
   znaczenie tagów: [KAmpouleMirror] = 비상용 K사 앰플 / K Corp. Emergency Ampule
   EN: [Effects apply only to #1 Deployed Identity]\nEncounter Start: Gain 1 [KAmpouleMirror]
   PL: [Efekt tylko dla Tożsamości z 1. miejsca]\nNa początku etapu zyskuje: [KAmpouleMirror] 1
893. [Dar E.G.O [9251] — nazwa] 불타는 운명
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9251].name
   limit: do 40 znaków
   EN: Burning Fate
   PL: Płonące przeznaczenie
894. [Dar E.G.O [9251] — opis] [Combustion] 위력 최댓값 +30\n\n[Combustion]을 보유한 대상과 합 승리시, 대상의 [Combustion] 1회 발동, 대상의 [Combustion] 횟수 1 감소 (인격당 1회)\n\n[Combustion]을 보유한 적에게 스킬 사용시, 메인 타겟의 ([Combustion] 위력 / 10) 만큼 해당 스킬의 공격 레벨이 증가 (최대 8)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9251].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Max [Combustion] Potency +30\n \nOn Clash Win against targets that have [Combustion], activate [Combustion] on target once and reduce the target's [Combustion] Count by 1 (once per Identity)\n\nOn Skill Use against enemies that have [Combustion], the said Skill gains Offense Level equal to ([Combustion] Potency on the main target / 10) (max 8)
   PL: Maks. moc efektu [Combustion] +30\n\nPo wygranym starciu z celem z efektem [Combustion] wywołuje efekt [Combustion] celu (1 raz), a [Combustion] celu: licznik -1 (1 raz na Tożsamość)\n\nPrzy użyciu umiejętności na wrogu z efektem [Combustion] poziom ataku tej umiejętności rośnie o (moc efektu [Combustion] głównego celu / 10) (maks. 8)
895. [Dar E.G.O [9252] — nazwa] 못과 망치
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9252].name
   limit: do 40 znaków
   EN: Nail and Hammer
   PL: Nagel und Hammer
896. [Dar E.G.O [9252] — opis] N사 광신도 소속이면, 기본 스킬의 기본 위력 +3\n\nN사 광신도 소속 인격이 [AssemblePersonality]을 얻을 때, 모든 N사 광신도 소속 인격도 해당 수치만큼 [AssemblePersonality] 얻음 (턴당 1회, 본인 포함)\n- 색욕 완전 공명이 있으면, 부여량 3배로 적용\n\n스테이지 시작시 모든 적에게 [NailPersonality] 2 부여\n\nN사 광신도 소속 인격이 [NailPersonality]이 있는 대상과 기본 스킬로 합 진행 시 [Laceration] 3 부여 (스킬당 1회)\n\nN사 광신도 소속 인격이 [NailPersonality]이 있는 대상에게 기본 스킬로 가하는 피해량 +100%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9252].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n, [AssemblePersonality], [NailPersonality], [Laceration]
   znaczenie tagów: [AssemblePersonality] = 광신 / Fanatic; [NailPersonality] = 못 / Nails; [Laceration] = 출혈 / Bleed
   EN: <noparse>N Corp. Fanatic</noparse> Identities: Base Skills gain Base Power +3\n\nWhen an <noparse>N Corp. Fanatic</noparse> Identity gains [AssemblePersonality], all <noparse>N Corp. Fanatic</noparse> Identities gain the same Stack of [AssemblePersonality] (once per turn including the first unit)\n- If there is a Lust A-Reson., triple the Stack gained\n\nEncounter Start: Inflict 2 [NailPersonality] on all enemies\n\nWhen an <noparse>N Corp. Fanatic</noparse> Identity uses a Base Skill to Clash against a target that has [NailPersonality], inflict 3 [Laceration] (once per Skill)\n\n<noparse>N Corp. Fanatic</noparse> Identities deal +100% damage using Base Skills against targets that have [NailPersonality]
   PL: U Fanatyków N Corp.: moc bazowa bazowych umiejętności +3\n\nGdy Fanatyk N Corp. zyskuje: [AssemblePersonality], wszyscy Fanatycy N Corp. zyskują tę samą wartość efektu [AssemblePersonality] (1 raz na turę, wliczając tę jednostkę)\n- Przy pełnym rezonansie Żądzy wartość jest potrojona\n\nNa początku etapu nakłada na wszystkich wrogów: [NailPersonality] 2\n\nGdy Fanatyk N Corp. toczy bazową umiejętnością starcie z celem z efektem [NailPersonality], nakłada: [Laceration] 3 (1 raz na umiejętność)\n\nObrażenia zadawane bazowymi umiejętnościami Fanatyków N Corp. celom z efektem [NailPersonality] +100%
897. [Dar E.G.O [9253] — nazwa] 회전 목마 모형
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9253].name
   limit: do 40 znaków
   EN: Carousel Figurine
   PL: Model karuzeli
898. [Dar E.G.O [9253] — opis] 첫 턴 시작시, [BloodDinner] 300 얻음\n[BloodDinner]이 [Laceration] 효과로 생성될 때 2배로 생성됨\n[BloodDinner]을 소모하는 스킬 사용시 해당 스킬에서 소모한 값만큼 공격 종료 시에 [BloodDinner]을 추가 소모함\n\n[라만차랜드 인격 전용 효과]\n라만차랜드 소속 인격 전투 참여 시, 인격에 따라 아래 효과 적용\n- 라만차랜드 실장 돈키호테: [BloodArmorPersonalityFirst] 15 얻음\n- 라만차랜드 공주 로쟈: [BloomingThornsRodionFirst] 15 얻음\n- 라만차랜드 신부 그레고르: [BloodyHandGregFirst] 15 얻음\n- 라만차랜드 이발사 오티스: [BloodScissorPersonalityFirst] 15 얻음\n- 라만차랜드 왕자 뫼르소: [BloodArmorMeursault] 3 얻음\n\n[라만차랜드 실장 돈키호테 전용 효과]\n- 자신을 제외한 라만차랜드 소속 인격 1명당 라만차랜드 실장 돈키호테 기본 스킬의 최종 위력 +1, 가하는 피해량 +30% (최대 4, 120%, 대기 인원 포함, 사망 인원 포함, 미 편성 인원 제외)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9253].desc
   limit: do 1290 znaków
   tokeny: zachowaj dokładnie: \n, [BloodDinner], [Laceration], [BloodArmorPersonalityFirst], [BloomingThornsRodionFirst], [BloodyHandGregFirst], [BloodScissorPersonalityFirst], [BloodArmorMeursault]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast; [Laceration] = 출혈 / Bleed; [BloodArmorPersonalityFirst] = 경혈 / Hardblood; [BloomingThornsRodionFirst] = 피어나는 가시 / Blooming Thorn; [BloodyHandGregFirst] = 피로 물든 손 / Bloodied Hand; [BloodScissorPersonalityFirst] = 핏빛 가위날 / Blood-tinged Scissorblades; [BloodArmorMeursault] = 경혈 갑주 / Hardblood Armor
   EN: First Turn Start: Increase [BloodDinner] by 300\nDouble the amount of [BloodDinner] increased by [Laceration]\nOn Use of a Skill that consumes [BloodDinner], at Attack End, consume additional [BloodDinner] equal to the amount consumed by the Skill\n\n[La Manchaland Identities Only]\nWhen a La Manchaland Identity enters the field, the Identity gains their respective effect:\n- The Manager of La Manchaland Don Quixote: Gain 15 [BloodArmorPersonalityFirst]\n- The Princess of La Manchaland Rodion: Gain 15 [BloomingThornsRodionFirst]\n- The Priest of La Manchaland Gregor: Gain 15 [BloodyHandGregFirst]\n- The Barber of La Manchaland Outis: Gain 15 [BloodScissorPersonalityFirst]\n- The Prince of La Manchaland Meursault: Gain 3 [BloodArmorMeursault]\n\n[The Manager of La Manchaland Don Quixote Only]\nThe Manager of La Manchaland Don Quixote's Base Skills gain Final Power +1 and deal +30% damage for every La Manchaland Identity in the Team (max 4; max 120%; including Backup Units; including defeated units; excluding undeployed units)
   PL: Na początku pierwszej tury zyskuje: [BloodDinner] 300\nGdy [BloodDinner] powstaje przez efekt [Laceration], powstaje w podwójnej ilości\nPrzy użyciu umiejętności zużywającej [BloodDinner] po ataku zużywa dodatkowo [BloodDinner] w tej samej ilości\n\n[Efekt tylko dla Tożsamości z La Manchalandu]\nGdy Tożsamość z La Manchalandu bierze udział w walce, działa zależnie od Tożsamości:\n- Don Quixote (Zarządca La Manchalandu): [BloodArmorPersonalityFirst] 15\n- Rodion (Księżniczka La Manchalandu): [BloomingThornsRodionFirst] 15\n- Gregor (Proboszcz La Manchalandu): [BloodyHandGregFirst] 15\n- Outis (Balwierz La Manchalandu): [BloodScissorPersonalityFirst] 15\n- Meursault (Książę La Manchalandu): [BloodArmorMeursault] 3\n\n[Efekt tylko dla Don Quixote (Zarządca La Manchalandu)]\n- Za każdą inną Tożsamość z La Manchalandu jej bazowe umiejętności: moc końcowa +1, zadawane obrażenia +30% (maks. 4 i 120%; liczą się rezerwowi i polegli, bez niewystawionych)
899. [Dar E.G.O [9254] — nazwa] 한 잔 더!
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9254].name
   limit: do 40 znaków
   EN: Another Round!
   PL: Jeszcze jedna kolejka!
900. [Dar E.G.O [9254] — opis] [Vibration] 횟수나 [Charge] 횟수를 소모하는 기본 스킬의 피해량 +20% (특수 <noparse>충전</noparse> 포함, 위력 고정 특수 <noparse>충전</noparse> 제외)\n\n기본 스킬로 [Vibration] 횟수나 [Charge] 횟수를 소모했으면, 스킬 종료 시 소모한 횟수의 절반 돌려받음 (최소 1, 소수점 <noparse>버림</noparse>, 특수 <noparse>충전</noparse> 포함, 위력 고정 특수 <noparse>충전</noparse> 제외)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9254].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Vibration], [Charge]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [Charge] = 충전 / Charge
   EN: Base Skills that consume [Vibration] Count or [Charge] Count deal +20% damage (including 'Unique Charge'; excluding 'Unique Charge'(fixed Potency))\n\nWhen consuming [Vibration] Count or [Charge] Count by using Base Skills, regain the half of consumed Count at Skill End (min 1, rounded down; including 'Unique Charge', excluding 'Unique Charge'(fixed Potency))
   PL: Bazowe umiejętności zużywające licznik efektu [Vibration] lub [Charge]: obrażenia +20% (także specjalne <noparse>Ładowanie</noparse>, bez specjalnego <noparse>Ładowania</noparse> o stałej mocy)\n\nJeśli bazowa umiejętność zużyła licznik efektu [Vibration] lub [Charge], po umiejętności zwraca połowę zużycia (min. 1, z zaokrągleniem <noparse>w dół</noparse>; także specjalne <noparse>Ładowanie</noparse>, bez specjalnego <noparse>Ładowania</noparse> o stałej mocy)
901. [Dar E.G.O [9255] — nazwa] 박수 짝짝!
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9255].name
   limit: do 40 znaków
   EN: Clappity Clap!
   PL: Klap, klap!
902. [Dar E.G.O [9255] — opis] 적에게 [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 기본 스킬로 합 승리시 아래 특수 <noparse>진동</noparse> 중 무작위 특수 <noparse>진동</noparse>으로 [FusionVibration] (턴당 최대 1회)\n- [VibrationIgnition]\n- [VibrationBleeding]\n- [VibrationEcho]\n- [VibrationCollapse]\n- [VibrationChainPersonality]
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9255].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Vibration], [FusionVibration], [VibrationIgnition], [VibrationBleeding], [VibrationEcho], [VibrationCollapse], [VibrationChainPersonality]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [FusionVibration] = 진폭 얽힘 / Amplitude Entanglement; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [VibrationBleeding] = 진동 - 과다출혈 / Tremor - Hemorrhage; [VibrationEcho] = 진동 - 반향 / Tremor - Reverb; [VibrationCollapse] = 진동 - 붕괴 / Tremor - Decay; [VibrationChainPersonality] = 진동 - 사슬 / Tremor - Chain
   EN: On Clash Win using a Base Skill that inflicts [Vibration] Potency, Count, or 'Unique Tremor' against an enemy, trigger [FusionVibration] into a random 'Unique Tremor' from the following (once per turn):\n- [VibrationIgnition]\n- [VibrationBleeding]\n- [VibrationEcho]\n- [VibrationCollapse]\n- [VibrationChainPersonality]
   PL: Po wygraniu starcia bazową umiejętnością, która nakłada na wrogów moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie, wywołuje: [FusionVibration] z losowym specjalnym <noparse>Drżeniem</noparse> z poniższych <noparse>Drżeń</noparse> (maks. 1 raz na turę)\n- [VibrationIgnition]\n- [VibrationBleeding]\n- [VibrationEcho]\n- [VibrationCollapse]\n- [VibrationChainPersonality]
903. [Dar E.G.O [9273] — nazwa] 붉게 얽힌 거미집
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].name
   limit: do 40 znaków
   EN: Spiderweb Entangled in Red
   PL: Szkarłatnie splątana pajęczyna
904. [Dar E.G.O [9273] — opis] 사망한 아군 인격 1명당, 모든 아군의 공격 레벨 1, 방어 레벨 1 증가 (최대 10)\n\n거미집의 검 료슈가 덱에 편성되어 있으면, 거미집의 검 료슈 이외의 인격이 사망할 시 전투 종료 후 부활이 발동하지 않음 (보스층, 히든 노드 클리어)\n\n[편성 1번 인격 전용 효과]\n\n턴 시작 시 자신을 제외한 모든 아군이 사망했을 경우, [RedButterfly] 얻음\n\n[거미집의 검 료슈 전용 효과]\n\n스테이지에 첫 등장 시 사망한 거미집 소속 아군 인격 1명당, [PhantomIncisionTotalID] 5 얻음\n사망한 거미집 소속 아군 인격 2명당, 최종 위력 +1, 코인 위력 +1, 가하는 피해량 10% (각각 최대 3, 30%)\n거미집의 검 료슈 외에 생존한 아군이 없으면, 모든 선택지 보정 +12
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].desc
   limit: do 1160 znaków
   tokeny: zachowaj dokładnie: \n, [RedButterfly], [PhantomIncisionTotalID]
   znaczenie tagów: [RedButterfly] = 찢겨나온나비 / Torn-out Butterfly; [PhantomIncisionTotalID] = 지혜성도 / Dihui Star's Blade
   EN: All allies gain 1 Offense Level and 1 Defense Level for every defeated ally (max 10)\n\nIf Blade of the House of Spiders Ryōshū is in the Team loadout, any defeated Identities excluding Blade of the House of Spiders Ryōshū will not be revived after clearing an Encounter (Floor final boss nodes and Hidden nodes)\n\n[Effects apply only to #1 Deployed Identity]\n\nTurn Start: If there are no surviving allies apart from this unit, gain [RedButterfly]\n\n[Effects apply only to Blade of the House of Spiders Ryōshū]\n\nUpon entering the Encounter for the first time, for every The House of Spiders allied Identity that is defeated, gain 5 [PhantomIncisionTotalID]\nFor every 2 defeated The House of Spiders allies, Final Power +1, Coin Power +1, and deal +10% damage (max 3 and 30%, respectively)\nIf there are no surviving allies apart from Blade of the House of Spiders Ryōshū, gain +12 modifier for all Choice Event Skill checks
   PL: Za każdą poległą Tożsamość sojusznika poziom ataku i poziom obrony wszystkich sojuszników +1 (maks. 10)\n\nJeśli w składzie jest Ryōshū (Ostrze Domu Pająków), polegli spoza tej Tożsamości nie są wskrzeszani po walce (po pokonaniu etapów bossów pięter i węzłów ukrytych)\n\n[Efekt tylko dla Tożsamości z 1. miejsca]\n\nJeśli na początku tury wszyscy inni sojusznicy nie żyją, zyskuje: [RedButterfly]\n\n[Efekt tylko dla Ryōshū (Ostrze Domu Pająków)]\n\nPo pierwszym wejściu na etap za każdą poległą Tożsamość z Domu Pająków zyskuje: [PhantomIncisionTotalID] 5\nZa każde 2 poległe Tożsamości z Domu Pająków: moc końcowa +1, moc monety +1, zadawane obrażenia +10% (maks. odpowiednio 3 i 30%)\nJeśli nie żyje nikt z sojuszników poza nią, premia do wszystkich testów wyboru +12
905. [Dar E.G.O [9273] — opis skrócony] 공격 레벨, 방어 레벨 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].simpleDesc[abilityID=9273].simpleDesc
   limit: do 120 znaków
   EN: Gain Offense Level and Defense Level
   PL: Zwiększa poziom ataku i poziom obrony
906. [Dar E.G.O [9273] — opis skrócony] [RedButterfly] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].simpleDesc[abilityID=92731].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RedButterfly]
   znaczenie tagów: [RedButterfly] = 찢겨나온나비 / Torn-out Butterfly
   EN: Gain [RedButterfly]
   PL: Zyskuje: [RedButterfly]
907. [Dar E.G.O [9273] — opis skrócony] [PhantomIncisionTotalID] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].simpleDesc[abilityID=92732].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [PhantomIncisionTotalID]
   znaczenie tagów: [PhantomIncisionTotalID] = 지혜성도 / Dihui Star's Blade
   EN: Gain [PhantomIncisionTotalID]
   PL: Zyskuje: [PhantomIncisionTotalID]
908. [Dar E.G.O [9273] — opis skrócony] 최종 위력, 코인 위력, 가하는 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].simpleDesc[abilityID=92733].simpleDesc
   limit: do 120 znaków
   EN: Gain Final Power, Coin Power, deal more damage
   PL: Zwiększa moc końcową, moc monety i zadawane obrażenia
909. [Dar E.G.O [9274] — nazwa] 오랏줄
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9274].name
   limit: do 40 znaków
   EN: Ohra Bond
   PL: Powróz
910. [Dar E.G.O [9274] — opis] 적에게 크리티컬 적중시 다음 턴에 [Binding] 1 부여 (턴당 2회)\n[Binding]을 보유한 적에게 스킬 적중시, [Breath] 1 얻음. (인격당 턴당 2회)\n\n턴 시작 시 [Laceration]을 보유한 모든 적이 자신의 [Binding] 수치만큼 [AttackDown] 얻음 (최대 5)\n\n턴 시작 시 모든 적(집중 전투면 부위로 판정)에게 [Binding]이 부여되어있다면, 모든 아군이 [Breath] 3 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9274].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n, [Binding], [Breath], [Laceration], [AttackDown]
   znaczenie tagów: [Binding] = 속박 / Bind; [Breath] = 호흡 / Poise; [Laceration] = 출혈 / Bleed; [AttackDown] = 공격 레벨 감소 / Offense Level Down
   EN: On Crit against an enemy, inflict 1 [Binding] next turn (2 times per turn)\nOn Hit using a Skill against an enemy that has [Binding], gain 1 [Breath] (2 times per turn per Identity)\n\nTurn Start: All enemies that have [Laceration] gain [AttackDown] equal to [Binding] on themselves (max 5)\n\nTurn Start: If all enemies(for Focused Encounters, all Parts) have [Binding], all allies gain 3 [Breath]
   PL: Przy krytycznym trafieniu wroga nakłada na następną turę: [Binding] 1 (2 razy na turę)\nPrzy trafieniu umiejętnością wroga z efektem [Binding] zyskuje: [Breath] 1. (2 razy na turę na Tożsamość)\n\nNa początku tury wszyscy wrogowie z efektem [Laceration] zyskują: [AttackDown] o wartości równej efektowi [Binding] na sobie (maks. 5)\n\nJeśli na początku tury wszyscy wrogowie (w walce skupionej liczone są części) mają efekt [Binding], wszyscy sojusznicy zyskują: [Breath] 3
911. [Dar E.G.O [9275] — nazwa] N사 고정팀 가방
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9275].name
   limit: do 50 znaków
   EN: N Corp. Service des Clous Briefcase
   PL: Torba zespołu mocującego N Corp.
912. [Dar E.G.O [9275] — opis] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬로 적에게 적중 시 [NailPersonality] 1 부여 (스킬당 1회)\n[NailPersonality]을 보유한 적에게 [VibrationExplosion]을 적용했으면 다음 턴에 [Binding] 1 부여 (턴당 3회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9275].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [NailPersonality], [VibrationExplosion], [Binding]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [NailPersonality] = 못 / Nails; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Binding] = 속박 / Bind
   EN: When hitting an enemy using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', inflict 1 [NailPersonality] (once per Skill)\nWhen triggering [VibrationExplosion] on an enemy that has [NailPersonality], inflict 1 [Binding] next turn (3 times per turn)
   PL: Przy trafieniu wroga umiejętnością nakładającą moc efektu [Laceration], licznik efektu [Laceration] lub specjalne Krwawienie nakłada: [NailPersonality] 1 (1 raz na umiejętność)\nPo wywołaniu [VibrationExplosion] na wrogu z efektem [NailPersonality] nakłada na następną turę: [Binding] 1 (3 razy na turę)
913. [Dar E.G.O [9276] — nazwa] 백자연적
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9276].name
   limit: do 40 znaków
   EN: Baekja Water Dropper
   PL: Kropelnica z białej porcelany
914. [Dar E.G.O [9276] — opis] 아군 인격이 [SupportProtect]를 얻을 때 [AttackDmgUp] 2, [Protection] 2 얻음\n\n[편성 1번 전용 효과]\n턴 종료시 다음 턴에 [Agility] 2 얻음\n인격의 속도가 적보다 빠르면, 속도 차이당 피해량 +3% (최대 30%)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9276].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [SupportProtect], [AttackDmgUp], [Protection], [Agility]
   znaczenie tagów: [SupportProtect] = 원호 방어 / Assist Defense; [AttackDmgUp] = 피해량 증가 / Damage Up; [Protection] = 보호 / Protection; [Agility] = 신속 / Haste
   EN: When an allied Identity gains [SupportProtect], the said ally gains 2 [AttackDmgUp] and 2 [Protection]\n\n[Effects apply only to #1 Deployed Identity]\nTurn End: Gain 2 [Agility] next turn\nWhen an Identity's Speed is faster than the enemy's, deal +3% damage for every Speed difference (max 30%)
   PL: Gdy Tożsamość sojusznika zyskuje: [SupportProtect], zyskuje też: [AttackDmgUp] 2, [Protection] 2\n\n[Efekt tylko dla 1. miejsca]\nNa koniec tury zyskuje na następną turę: [Agility] 2\nJeśli Tożsamość jest szybsza od wroga, obrażenia +3% za każdy punkt różnicy szybkości (maks. 30%)
915. [Dar E.G.O [9277] — nazwa] 창포검
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9277].name
   limit: do 40 znaków
   EN: Flagroot Cane Sword
   PL: Miecz tatarakowy
916. [Dar E.G.O [9277] — opis] 아군이 이번 턴에 적에게 피격당하지 않았으면, 다음 턴에 [SlashDamageUp] 1 얻음\n아군이 적에게 피격 시, [Breath]을 4 얻고 이번 턴과 다음 턴에 [CriticalDamageUp] 1 얻음 (인격당 턴당 1회)\n- 검계 소속 인격이면, 이 기프트의 효과를 2배로 받음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9277].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [SlashDamageUp], [Breath], [CriticalDamageUp]
   znaczenie tagów: [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [Breath] = 호흡 / Poise; [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up
   EN: If an ally was not hit by an enemy this turn, the said ally gains 1 [SlashDamageUp] next turn\nWhen an ally is hit by an enemy, the said ally gains 4 [Breath], and gains 1 [CriticalDamageUp] this turn and next turn (once per turn per Identity)\n- If the affected ally is a Blade Lineage Identity, gain double the effects of this E.G.O Gift
   PL: Jeśli sojusznik w tej turze nie przyjął ciosu od wroga, zyskuje na następną turę: [SlashDamageUp] 1\nPo przyjęciu ciosu sojusznik zyskuje: [Breath] 4 oraz w tej i następnej turze [CriticalDamageUp] 1 (1 raz na turę na Tożsamość)\n- Tożsamości Rodu Ostrza otrzymują efekty tego Daru podwójnie
917. [Dar E.G.O [9278] — nazwa] 바스라진 목제 형구
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9278].name
   limit: do 40 znaków
   EN: Crushed Wooden Manacle
   PL: Skruszone drewniane dyby
918. [Dar E.G.O [9278] — opis] 참격 스킬을 사용하여 적에게 적중 시 다음 턴에 [DefenseDown] 1 부여 (스킬당 2회)\n아군이 공격하는 적보다 속도가 빠르면, 속도 차이 1당 기본 공격 스킬 피해량 +3% (최대 12%)\n- 적이 [Binding] 상태면, 피해량 증가량과 최대치가 2배로 적용됨
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9278].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [DefenseDown], [Binding]
   znaczenie tagów: [DefenseDown] = 방어 레벨 감소 / Defense Level Down; [Binding] = 속박 / Bind
   EN: On Hit against an enemy using a Slash Skill, inflict 1 [DefenseDown] next turn (2 times per Skill)\nIf an ally is faster than the enemy, the said ally deals +3% damage using Base Attack Skills for every 1 Speed Difference (max 12%)\n- If the enemy has [Binding], double the above damage boost and its maximum cap
   PL: Przy trafieniu wroga umiejętnością Cięcia nakłada na następną turę: [DefenseDown] 1 (2 razy na umiejętność)\nJeśli sojusznik jest szybszy od atakowanego wroga, obrażenia bazowych umiejętności ataku +3% za każdy punkt różnicy szybkości (maks. 12%)\n- Jeśli wróg ma efekt [Binding], premia do obrażeń i jej maksimum są podwojone
919. [Dar E.G.O [9279] — nazwa] 민무늬 코등이
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9279].name
   limit: do 40 znaków
   EN: Unadorned Sword-guard
   PL: Gładka garda
920. [Dar E.G.O [9279] — opis] [Breath] 1당, 참격 스킬의 피해량 +1% (최대 15%)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9279].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: Slash Skills deal +1% damage for every [Breath] (max 15%)
   PL: Za każdy punkt efektu [Breath]: obrażenia umiejętności Cięcia +1% (maks. 15%)
921. [Dar E.G.O [9280] — nazwa] 본국검보[本國劍譜]
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9280].name
   limit: do 60 znaków
   EN: The Book of the Homeland Swordplay [本國劍譜]
   PL: Traktat o ojczystej szermierce
922. [Dar E.G.O [9280] — opis] 적의 참격 내성이 1.5 이하인 경우, 참격 내성 +0.3\n참격 스킬 공격 레벨 +2\n참격 내성이 약점(내성 1.0 초과, 흐트러짐 제외)인 적 공격 시, 참격 피해량 +(5+대상의 참격 내성 x10)% (최대 25%).\n\n[Breath] 1당, 참격 스킬의 피해량 +1.5% (최대 30%)\n\n검계 소속 인격을 제외한 편성 순서가 가장 빠른 S사 소속 인격 1인을 검계 소속으로 취급하고, 매 턴 [BongukGiftEnhance] 부여\n\n턴 시작시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함)\n- 전투 시작 시 분노, 오만 스킬을 장착한 검계 소속 아군 인격에게 [BongukGiftEnhance] 1 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9280].desc
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [BongukGiftEnhance]
   znaczenie tagów: [Breath] = 호흡 / Poise; [BongukGiftEnhance] = 본국검 - 격법 전수 / Sword of the Homeland - Striking
   EN: If an enemy has 1.5 or lower Slash Resist., Slash Resist. +0.3\nSlash Skills gain Offense Level +2\nWhen attacking enemies that are Weak (greater than 1.0 Resist.; Staggered states do not count) to Slash, deal +(5 + (target's Slash Resist. x 10))% damage (max 25%)\n\nSlash Skills deal +1.5% damage for every [Breath] (max 30%)\n\nCount 1 non-Blade Lineage S Corp. Identity with the earliest Deployment order as a Blade Lineage Identity and apply [BongukGiftEnhance] on it every turn\n\nTurn Start: Activates when there are 3 or more Blade Lineage Identities (only counts Identities on the field)\n- Combat Start: Apply 1 [BongukGiftEnhance] on allied Blade Lineage Identities that have equipped Wrath or Pride Skills
   PL: Jeśli odporność wroga na Cięcie wynosi 1,5 lub mniej, odporność na Cięcie +0,3\nPoziom ataku umiejętności Cięcia +2\nPrzy ataku na wroga słabego na Cięcie (odporność powyżej 1,0, bez przełamania): obrażenia od Cięcia +(5 + odporność celu na Cięcie x10)% (maks. 25%).\n\nZa każdy punkt efektu [Breath]: obrażenia umiejętności Cięcia +1,5% (maks. 30%)\n\n1 Tożsamość z S Corp. o najwcześniejszej pozycji w składzie (poza Rodem Ostrza) liczy się jako Ród Ostrza i co turę dostaje: [BongukGiftEnhance]\n\nAktywuje się na początku tury, jeśli w składzie są co najmniej 3 Tożsamości Rodu Ostrza (liczy się skład wystawiony do walki)\n- Na początku walki nakłada na sojuszników z Rodu Ostrza z umiejętnością Gniewu i Pychy: [BongukGiftEnhance] 1
923. [Dar E.G.O [9282] — nazwa] 날개 모양 양초
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9282].name
   limit: do 40 znaków
   EN: Wing-shaped Waxen Candle
   PL: Świeca w kształcie skrzydła
924. [Dar E.G.O [9282] — opis] 턴 시작시, <noparse>새벽 사무소</noparse> 소속 인격이 3인 이상일 때 발동 (대기 인원 포함)\n첫 턴이면, 모든 아군에게 [DawnLight] 2 부여\n<noparse>새벽 사무소</noparse> 해결사 싱클레어가 전투 시작시 정신력을 10 회복하고, '불안정한 자아의 껍질' 패시브 효과로 불안정 E.G.O 밀랍날개 상태가 되는 정신력 조건이 25로 감소\n\n[<noparse>새벽 사무소</noparse> 소속 인격 전용 효과]\n기본 스킬의 공격 적중 시 대상에게 [Combustion] 2, [Vibration] 2 부여 (스킬당 1회)\n<noparse>새벽 사무소</noparse> 소속 인격을 [Combustion], [Vibration]을 부여하는 인격으로 취급됨\n- 이 효과로 인해서 기본 스킬이 [Combustion], [Vibration]을 부여하는 스킬로 취급됨\n스테이지 시작시 <noparse>새벽 사무소</noparse> 해결사 파우스트 인격이 전투에 등장해 있으면, [Firstlight] 1 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9282].desc
   limit: do 970 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [DawnLight], [Combustion], [Vibration], [Firstlight]
   znaczenie tagów: [DawnLight] = 새벽맞이 / Dawnherald; [Combustion] = 화상 / Burn; [Vibration] = 진동 / Tremor; [Firstlight] = 전투 감각 / Battle Instinct
   EN: Turn Start: Activates when there are 3 or more <noparse>Dawn Office</noparse> Identities (counts Backup Identities)\n\nTurn 1: Apply 2 [DawnLight] on all allies\nCombat Start: <noparse>Dawn Office</noparse> Fixer Sinclair heals 10 SP, and the said Identity may enter the "<noparse>Volatile E.G.O::Waxen Pinion</noparse>" state via the Passive effect of "Unstable Shell of Ego" at 25+ SP instead of 40+ SP\n\n[<noparse>Dawn Office</noparse> Identities Exclusive Effect]\nOn Hit using Base Skills, inflict 2 [Combustion] and 2 [Vibration] on target (once per Skill)\n<noparse>Dawn Office</noparse> Identities are considered "Identities that inflict [Combustion] and [Vibration]"\n- <noparse>Dawn Office</noparse> Identities' Base Skills count as "Skills that inflict [Combustion] and [Vibration]"\nEncounter Start: If <noparse>Dawn Office</noparse> Faust is on the field, apply 1 [Firstlight] on the said Identity
   PL: Aktywuje się na początku tury, jeśli w drużynie są co najmniej 3 Tożsamości <noparse>Biura Jutrzenka</noparse> (z rezerwowymi)\nW pierwszej turze nakłada na wszystkich sojuszników: [DawnLight] 2\nSinclair (Fikser <noparse>Biura Jutrzenka</noparse>) na początku walki odzyskuje 10 pkt Poczytalności, a próg Poczytalności dla stanu niestabilnego E.G.O Woskowe Skrzydła z pasywki ‘Niestabilna Skorupa Ego’ spada do 25\n\n[Efekt tylko dla Tożsamości <noparse>Biura Jutrzenka</noparse>]\nPrzy trafieniu bazową umiejętnością nakłada na cel po 2 efekty: [Combustion], [Vibration] (1 raz na umiejętność)\nTożsamości <noparse>Biura Jutrzenka</noparse> liczą się jako nakładające efekty [Combustion], [Vibration]\n- Dzięki temu ich bazowe umiejętności liczą się jako nakładające [Combustion], [Vibration]\nJeśli na początku etapu w walce jest Faust (Fikser <noparse>Biura Jutrzenka</noparse>), nakłada: [Firstlight] 1
925. [Dar E.G.O [9283] — nazwa] 상납된 시가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9283].name
   limit: do 40 znaków
   EN: Tributary Cigar
   PL: Cygara w daninie
926. [Dar E.G.O [9283] — opis] 턴 시작시, 엄지 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함)\n엄지 소속 인격이 턴 시작 시 [PlusCoinValueUp] 1, [AttackDmgUp] 2 얻음\n엄지 소속 인격 1명당 엄지 소속 인격이 [AttackUp] 1 얻음 (최대 4)\n대상이 보유한 [VibrationIgnition] 1당 피해량 +1% (최대 20%)\n- [Bullet]을 소모하는 스킬이면, 추가로 +1% (최대 20%)\n- 엄지 소속이면, 추가로 +1% (최대 20%)\n\n자신의 스킬 효과로 [VibrationExplosion]이 발동되었다면, 다음 턴에 [AttackUp] 2 얻음 (턴당 3회)\n\n거미집 엄지 아비 로쟈의 스킬 3 공격 종료시 거미집 엄지 제자 히스클리프에게 [EvolvingManual] 1 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9283].desc
   limit: do 960 znaków
   tokeny: zachowaj dokładnie: \n, [PlusCoinValueUp], [AttackDmgUp], [AttackUp], [VibrationIgnition], [Bullet], [VibrationExplosion], [EvolvingManual]
   znaczenie tagów: [PlusCoinValueUp] = 더하기 코인 강화 / Plus Coin Boost; [AttackDmgUp] = 피해량 증가 / Damage Up; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [VibrationIgnition] = 진동 - 작열 / Tremor - Scorch; [Bullet] = 탄환 / Ammo; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [EvolvingManual] = 완성되어가는 교본 / Maturing Textbook
   EN: Turn Start: Activates when there are 3 or more "The Thumb" Identities (only counts Identities on the field)\nTurn Start: "The Thumb" Identities gain 1 [PlusCoinValueUp] and 2 [AttackDmgUp]\n"The Thumb" Identities gain 1 [AttackUp] for every "The Thumb" Identity on the field (max 4)\nDeal +1% damage for every [VibrationIgnition] on target (max 20%)\n- Skills that spend [Bullet] deal an additional +1% damage (max 20%)\n- "The Thumb" Identities deal an additional +1% damage (max 20%)\n\nUnits that triggered [VibrationExplosion] with their Skill effects gain 2 [AttackUp] next turn (3 times per turn)\n\nAt Attack End of The House of Spiders: The Thumb Nursefather Rodion's Skill 3, apply 1 [EvolvingManual] on The House of Spiders: The Thumb Apprentice Heathcliff
   PL: Aktywuje się na początku tury, jeśli w składzie są co najmniej 3 Tożsamości Kciuka (liczy się skład wystawiony do walki)\nNa początku tury Tożsamości Kciuka zyskują: [PlusCoinValueUp] 1, [AttackDmgUp] 2\nZa każdą Tożsamość Kciuka zyskują one: [AttackUp] 1 (maks. 4)\nZa każdy punkt efektu [VibrationIgnition] celu: obrażenia +1% (maks. 20%)\n- Przy umiejętności zużywającej [Bullet] dodatkowo +1% (maks. 20%)\n- Dla Kciuka dodatkowo +1% (maks. 20%)\n\nJeśli własna umiejętność wywołała [VibrationExplosion], zyskuje na następną turę: [AttackUp] 2 (3 razy na turę)\n\nPo ataku Umiejętnością 3 Rodion (Dom Pająków: Ojciec Kciuka) Heathcliff (Dom Pająków: Uczeń Kciuka) zyskuje: [EvolvingManual] 1

## Dar E.G.O: EGOgift_MirrorDungeon_8
- plik gry: `EGOgift_MirrorDungeon_8.json`

927. [Dar E.G.O [9284] — nazwa] 철 지난 르루주 옷
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9284].name
   limit: do 40 znaków
   EN: Out-of-style Rouge Clothing
   PL: Niemodne ubranie Le Rouge
928. [Dar E.G.O [9284] — opis] 아군이 기본 공격 스킬의 스킬 효과, 코인 효과로 체력 회복 시 50%만큼 추가 회복함 (턴당 3회, 소수점 <noparse>버림</noparse>)\n\n[오트쿠튀르::르루주 부티크 이스마엘 전용 효과]\n오트쿠튀르::르루주 붉은 신 싱클레어가 자신과 함께 전장에 있으면, 턴 시작시 [RougeIshmaelCocoon]을 1 얻고 [RougeIshmaelCocoon] 상태가 됨 (전투당 1회)\n- '<noparse>탈의실</noparse> 속으로...' 패시브 효과 중 '이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고, 즉시 [RougeIshmaelCocoon] 2를 얻고 [RougeIshmaelCocoon] 상태가 됨 (전투당 1회)' 효과가 발동했으면, 전용 효과는 발동 하지 않음\n- 전용 효과 발동 시 '<noparse>탈의실</noparse> 속으로...' 패시브 효과 중 '이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고, 즉시 [RougeIshmaelCocoon] 2를 얻고 [RougeIshmaelCocoon] 상태가 됨 (전투당 1회)' 효과가 발동하지 않음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9284].desc
   limit: do 1250 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [RougeIshmaelCocoon]
   znaczenie tagów: [RougeIshmaelCocoon] = 탈의실 / Changing Room
   EN: When allies heal HP through Base Attack Skills' Skill or Coin effects, heal +50% HP (3 times per turn; rounded down)\n\n[Haute Couture::Boutique du Rouge Ishmael Exclusive Effect]\nIf Haute Couture::The Crimson God of Le Rouge Sinclair is with this unit on the field, gain 1 [RougeIshmaelCocoon] at Turn Start and enter [RougeIshmaelCocoon] state (once per Encounter)\n- If "In this Encounter, when this unit takes damage that brings its HP down to 0, nullify that damage; then, immediately gain 2 [RougeIshmaelCocoon] and enter the [RougeIshmaelCocoon] state (once per Encounter)" from the Passive "Into the <noparse>Changing Room</noparse>…" activated, the exclusive effect does not activate\n- When the exclusive effect activates, the effect "In this Encounter, when this unit takes damage that brings its HP down to 0, nullify that damage; then, immediately gain 2 [RougeIshmaelCocoon] and enter the [RougeIshmaelCocoon] state (once per Encounter)" from the Passive "Into the <noparse>Changing Room</noparse>…" does not activate
   PL: Gdy sojusznik odzyskuje HP efektem umiejętności lub monety bazowej umiejętności ataku, odzyskuje dodatkowo 50% tej ilości (3 razy na turę, z zaokrągleniem <noparse>w dół</noparse>)\n\n[Efekt tylko dla Ishmael (Haute Couture:: Boutique du Rouge)]\nJeśli Sinclair (Haute Couture:: Szkarłatny Bóg Le Rouge) jest z nią na polu bitwy, na początku tury zyskuje: [RougeIshmaelCocoon] 1 i przechodzi w stan [RougeIshmaelCocoon] (1 raz na walkę)\n- Efekt Daru nie działa, jeśli w pasywce ‘Do <noparse>przymierzalni</noparse>…’ zadziałał już efekt: ‘przy obrażeniach sprowadzających HP do 0 w tej walce nie otrzymuje ich, od razu zyskuje: [RougeIshmaelCocoon] 2 i przechodzi w stan [RougeIshmaelCocoon] (1 raz na walkę)’\n- Po zadziałaniu efektu Daru ten efekt pasywki ‘Do <noparse>przymierzalni</noparse>…’: ‘przy obrażeniach sprowadzających HP do 0 w tej walce nie otrzymuje ich, od razu zyskuje: [RougeIshmaelCocoon] 2 i przechodzi w stan [RougeIshmaelCocoon] (1 raz na walkę)’ już nie działa
929. [Dar E.G.O [9284] — opis skrócony] 즉시 [RougeIshmaelCocoon] 상태가 됨
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9284].simpleDesc[abilityID=9284].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RougeIshmaelCocoon]
   znaczenie tagów: [RougeIshmaelCocoon] = 탈의실 / Changing Room
   EN: Immediately enter [RougeIshmaelCocoon]
   PL: Od razu przechodzi w stan [RougeIshmaelCocoon]
930. [Dar E.G.O [9284] — opis skrócony] 체력 추가 회복
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9284].simpleDesc[abilityID=92841].simpleDesc
   limit: do 120 znaków
   EN: Heal more HP
   PL: Dodatkowe leczenie HP
931. [Dar E.G.O [9285] — nazwa] 탄산 음료
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9285].name
   limit: do 40 znaków
   EN: Soda Pop
   PL: Napój gazowany
932. [Dar E.G.O [9285] — opis] 이번 턴에 자신의 스킬 및 코인 효과로 체력 회복을 한 번 이상 시도한 수감자가 다음 턴에 스킬로 가하는 피해량 +10%, (해당 턴 시도된 회복 수치의 합 / 10)만큼 [AttackUp] 얻음 (최대 6, 소수점 <noparse>버림</noparse>)\n\n전장에 같은 소속 인격이 있으면, 자신을 제외한 같은 소속 인격이 위 효과로 얻은 [AttackUp]의 절반만큼 [AttackUp] 얻음 (최소 1, 턴당 최대 3까지 얻음, 소수점 <noparse>버림</noparse>)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9285].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Sinners who attempt to heal HP on self this turn using Skill or Coin effects gain the following effects next turn:\n- Skills deal +10% damage\n- Gain [AttackUp] equal to (sum of HP healed during the turn (including excess healing) / 10) (max 6; rounded down)\n\nIf there are other Identities on the field that are in the same faction as the units that activated the above effect, they gain half of the [AttackUp] the above units gained (min 1, max 3 per turn; rounded down)
   PL: Grzesznik, który w tej turze co najmniej raz próbował odzyskać HP efektem własnej umiejętności lub monety, w następnej turze zadaje umiejętnościami obrażenia +10% i zyskuje: [AttackUp] równy (suma prób leczenia w tej turze / 10) (maks. 6, z zaokrągleniem <noparse>w dół</noparse>)\n\nJeśli na polu bitwy są Tożsamości tej samej przynależności, poza nim zyskują: [AttackUp] w połowie tej wartości (min. 1, maks. 3 na turę, z zaokrągleniem <noparse>w dół</noparse>)
933. [Dar E.G.O [9285] — opis skrócony] 피해량 증가[TabExplain], [AttackUp] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9285].simpleDesc[abilityID=9285].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain], [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Deal more damage and gain [AttackUp]
   PL: Większe obrażenia[TabExplain], zyskuje: [AttackUp]
934. [Dar E.G.O [9286] — nazwa] 르누아르 메종 슬랙스
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9286].name
   limit: do 40 znaków
   EN: Maison du Noir Slacks
   PL: Spodnie Maison du Noir
935. [Dar E.G.O [9286] — opis] [Charge] 위력이 2 이상인 아군이 [VibrationExplosion] 시 아래 효과 적용\n- (자신의 [Charge] 위력 x 횟수)만큼 질투 피해를 줌 (스킬당 2회, 1회당 최대 100)\n- 위 효과로 질투 피해를 2번 주었으면, 다음 턴에 대상에게 [Binding] 3 부여\n\n아군이 스킬로 [VibrationExplosion] 시 [VibrationExplosion]마다 (자신의 [Charge] 위력 / 3)만큼 다음 턴에 [AttackUp] 얻음 (턴당 최대 5, 소수점 <noparse>버림</noparse>)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9286].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Charge], [VibrationExplosion], [Binding], [AttackUp]
   znaczenie tagów: [Charge] = 충전 / Charge; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Binding] = 속박 / Bind; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: When allies that have 2+ [Charge] Potency trigger [VibrationExplosion], apply the following effects:\n- Deal ([Charge] Potency on self x [Charge] Count) Envy Damage (2 times per skill, max 100 damage per tick)\n- Every 2 times the above effect deals Envy Damage, inflict 3 [Binding] next turn on target\n\nEvery time an ally triggers [VibrationExplosion] using a Skill, gain ([Charge] Potency on self / 3) [AttackUp] next turn (max 5 per turn; rounded down)
   PL: Gdy sojusznik z mocą efektu [Charge] co najmniej 2 wywołuje: [VibrationExplosion], działa:\n- Zadaje obrażenia od Zazdrości równe (moc efektu [Charge] na sobie x liczba) (2 razy na umiejętność, maks. 100 za raz)\n- Po 2 takich obrażeniach od Zazdrości nakłada na cel na następną turę: [Binding] 3\n\nGdy sojusznik umiejętnością wywołuje: [VibrationExplosion], przy każdym takim wywołaniu zyskuje na następną turę: [AttackUp] o wartości (moc efektu [Charge] na sobie / 3) (maks. 5 na turę, z zaokrągleniem <noparse>w dół</noparse>)
936. [Dar E.G.O [9286] — opis skrócony] 질투 피해를 주고 [Binding] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9286].simpleDesc[abilityID=9286].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Deal Envy Damage and inflict [Binding]
   PL: Zadaje obrażenia od Zazdrości i nakłada: [Binding]
937. [Dar E.G.O [9286] — opis skrócony] [AttackUp] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9286].simpleDesc[abilityID=92861].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Gain [AttackUp]
   PL: Zyskuje: [AttackUp]
938. [Dar E.G.O [9287] — nazwa] 르누아르 메리 제인
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9287].name
   limit: do 40 znaków
   EN: Le Noir Mary Janes
   PL: Pantofelki Mary Jane Le Noir
939. [Dar E.G.O [9287] — opis] 전투 시작 시 가장 보호막을 많이 보유한 인격의 공격 적중 시 현재 보호막의 50%만큼 나태 피해를 줌 (스킬당 2회, 1회당 최대 100, 소수점 <noparse>버림</noparse>)\n- 보호막 수치가 동일한 인격이 2명 이상이면, 편성 순서 순으로 적용\n\n[PersonalityCharge]이면, 대신 보호막의 100%만큼 나태 피해를 줌 (스킬당 3회, 1회당 최대 100, 소수점 <noparse>버림</noparse>)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9287].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [PersonalityCharge]
   znaczenie tagów: [PersonalityCharge] = 충전 인격 / Charge Identity
   EN: Combat Start: On Hit from an Identity that has the highest Shield, deal (current Shield / 2) Sloth Damage (2 times per Skill, max 100 damage per tick; rounded down)\n- If 2+ Identities have the same Shield HP, applies to the Identity with the earlier Deployment Order\n\nIf the affected Identity is a [PersonalityCharge], deal Sloth Damage equal to current Shield instead (3 times per skill, max 100 per tick; rounded down)
   PL: Na początku walki, przy trafieniu atakiem, Tożsamość z największą Tarczą zadaje obrażenia od Lenistwa równe 50% obecnej Tarczy (2 razy na umiejętność, maks. 100 za raz, z zaokrągleniem <noparse>w dół</noparse>)\n- Jeśli kilka Tożsamości ma taką samą Tarczę, decyduje kolejność w składzie\n\nU [PersonalityCharge] zamiast tego obrażenia od Lenistwa równe 100% Tarczy (3 razy na umiejętność, maks. 100 za raz, z zaokrągleniem <noparse>w dół</noparse>)
940. [Dar E.G.O [9287] — opis skrócony] 보호막에 비례해 나태 피해를 줌
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9287].simpleDesc[abilityID=9287].simpleDesc
   limit: do 120 znaków
   EN: Deal Sloth Damage based on Shield
   PL: Zadaje obrażenia od Lenistwa zależne od Tarczy
941. [Dar E.G.O [9288] — nazwa] 바느질의 왕의 시침핀
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9288].name
   limit: do 60 znaków
   EN: Straight Pin of the King of Needleworks
   PL: Szpilka Króla Szycia
942. [Dar E.G.O [9288] — opis] 턴 시작 시 [SewingKingMark]이 있는 적이 없으면, 무작위 적에게 [SewingKingMark] 부여 (집중 전투인 경우, 부위로 판정)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9288].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [SewingKingMark]
   znaczenie tagów: [SewingKingMark] = 바느질의 왕 표식 / Mark of the King of Needleworks
   EN: Turn Start: If no enemies have [SewingKingMark], inflict [SewingKingMark] on a random enemy (in Focused Encounters, a Part)
   PL: Jeśli na początku tury żaden wróg nie ma efektu [SewingKingMark], nakłada na losowego wroga: [SewingKingMark] (w walce skupionej liczone są części)
943. [Dar E.G.O [9288] — opis skrócony] [SewingKingMark] 부여, 사망 시 고정 피해를 줌
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9288].simpleDesc[abilityID=9288].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SewingKingMark]
   znaczenie tagów: [SewingKingMark] = 바느질의 왕 표식 / Mark of the King of Needleworks
   EN: Inflict [SewingKingMark]; deal fixed damage on death
   PL: Nakłada: [SewingKingMark], po śmierci zadaje stałe obrażenia
944. [Dar E.G.O [9289] — nazwa] 연골
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9289].name
   limit: do 40 znaków
   EN: Cartilage
   PL: Chrząstka
945. [Dar E.G.O [9289] — opis] [Charge] 횟수 또는 특수 [Charge]을 소모하는 스킬의 피해량 +(자신의 [Charge] 위력 x 2)% (최대 10%)\n\n턴 종료 시 이번 턴에 [Charge] 횟수 또는 특수 [Charge]을 소모했으면, 다음 턴에 [Agility] 1 얻음\n\n대상의 속도가 자신보다 낮으면, 합 위력 +1\n- 자신이 시지프 소속이면, 대신 최종 위력 +1
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9289].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [Charge], [Agility]
   znaczenie tagów: [Charge] = 충전 / Charge; [Agility] = 신속 / Haste
   EN: Skills that consume [Charge] Count or Unique [Charge] deal +([Charge] Potency on self x 2)% damage (max 10%)\n\nTurn End: Units that consumed [Charge] Count or Unique [Charge] this turn gain 1 [Agility] next turn\n\nIf a unit's Speed is faster than the target's, Clash Power +1\n- If the said unit is a "Sisyphe" Identity, gain Final Power +1 instead
   PL: Umiejętności zużywające licznik efektu [Charge] lub specjalny [Charge]: obrażenia +(moc efektu [Charge] na sobie x 2)% (maks. 10%)\n\nJeśli w tej turze zużyto licznik efektu [Charge] lub specjalny [Charge], na koniec tury zyskuje na następną turę: [Agility] 1\n\nJeśli cel jest wolniejszy od tej jednostki: siła starcia +1\n- U Tożsamości z Sisyphe zamiast tego moc końcowa +1
946. [Dar E.G.O [9289] — opis skrócony] 피해량, 합 위력 또는 최종 위력 증가[TabExplain], [Agility] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9289].simpleDesc[abilityID=9289].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain], [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: Deal more damage, gain [Agility], and gain Clash/Final Power
   PL: Większe obrażenia, siła starcia lub moc końcowa[TabExplain], zyskuje: [Agility]
947. [Dar E.G.O [9290] — nazwa] 담요
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9290].name
   limit: do 40 znaków
   EN: Blanket
   PL: Koc
948. [Dar E.G.O [9290] — opis] 이번 턴에 수비 스킬을 장착한 인격이 적의 공격으로 받는 피해량 -20%\n- 전투 종료 시 자신이 [PersonalityCharge]이면, 다음 턴에 [AttackUp] 2 얻음\n- 전투 종료 시 자신이 시지프 소속이면, 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9290].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [PersonalityCharge], [AttackUp], [ResultEnhancement]
   znaczenie tagów: [PersonalityCharge] = 충전 인격 / Charge Identity; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [ResultEnhancement] = 위력 증가 / Power Up
   EN: Identities that equipped Defense Skills this turn take -20% damage from enemy attacks\n- Combat End: If the affected Identity is a [PersonalityCharge], gain 2 [AttackUp] next turn\n- Combat End: If the affected Identity is a "Sisyphe" Identity, gain 1 [ResultEnhancement] next turn
   PL: Tożsamości z wystawioną w tej turze umiejętnością obronną: obrażenia otrzymywane od ataków wroga -20%\n- Jeśli na koniec walki to [PersonalityCharge], zyskuje na następną turę: [AttackUp] 2\n- Jeśli na koniec walki to Tożsamość z Sisyphe, zyskuje na następną turę: [ResultEnhancement] 1
949. [Dar E.G.O [9290] — opis skrócony] 받는 피해량 감소[TabExplain], [AttackUp] 또는 [ResultEnhancement] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9290].simpleDesc[abilityID=9290].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain], [AttackUp], [ResultEnhancement]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [ResultEnhancement] = 위력 증가 / Power Up
   EN: Take less damage and gain [AttackUp]/[ResultEnhancement]
   PL: Mniejsze otrzymywane obrażenia[TabExplain], zyskuje: [AttackUp] lub [ResultEnhancement]
950. [Dar E.G.O [9291] — nazwa] 꽃가위
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9291].name
   limit: do 40 znaków
   EN: Blossom Scissors
   PL: Nożyce do Kwiatów
951. [Dar E.G.O [9291] — opis] [편성 순서 1번 인격 전용 효과]\n\n시지프 소속 인격 또는 [PersonalityCharge]의 기본 스킬의 마지막 코인 적중 시 메인 타겟에게 해당 코인 최종 피해량의 5%만큼 참격 피해를 줌 (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9291].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [PersonalityCharge]
   znaczenie tagów: [PersonalityCharge] = 충전 인격 / Charge Identity
   EN: [Effects apply only to #1 Deployed Identity]\n\n"Sisyphe" Identity or [PersonalityCharge]: On Base Skill final Coin Hit, deal Slash Damage equal to 5% of the said Coin's final damage on the main target (once per Skill)
   PL: [Efekt tylko dla Tożsamości z 1. miejsca]\n\nTrafienie ostatnią monetą bazowej umiejętności Tożsamości z Sisyphe lub [PersonalityCharge] zadaje głównemu celowi obrażenia od Cięcia równe 5% ostatecznych obrażeń tej monety (1 raz na umiejętność)
952. [Dar E.G.O [9291] — opis skrócony] 메인 타겟에게 참격 피해[TabExplain]
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9291].simpleDesc[abilityID=9291].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [TabExplain]
   EN: Deal Slash Damage on the main target
   PL: Obrażenia od Cięcia w główny cel[TabExplain]
953. [Dar E.G.O [19291] — nazwa] 꽃가위+
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=19291].name
   limit: do 40 znaków
   EN: Blossom Scissors+
   PL: Nożyce do kwiatów+
954. [Dar E.G.O [19291] — opis] [편성 순서 1번 인격 전용 효과]\n\n시지프 소속 인격 또는 [PersonalityCharge]의 기본 스킬의 마지막 코인 적중 시 메인 타겟에게 해당 코인 최종 피해량의 <style="upgradeHighlight">10%</style>만큼 참격 피해를 줌 (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=19291].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [PersonalityCharge]
   znaczenie tagów: [PersonalityCharge] = 충전 인격 / Charge Identity
   EN: [Effects apply only to #1 Deployed Identity]\n\n"Sisyphe" Identity or [PersonalityCharge]: On Base Skill final Coin Hit, deal Slash Damage equal to <style="upgradeHighlight">10%</style> of the said Coin's final damage on the main target (once per Skill)
   PL: [Efekt tylko dla Tożsamości z 1. miejsca]\n\nTrafienie ostatnią monetą bazowej umiejętności Tożsamości z Sisyphe lub [PersonalityCharge] zadaje głównemu celowi obrażenia od Cięcia równe <style="upgradeHighlight">10%</style> ostatecznych obrażeń tej monety (1 raz na umiejętność)
955. [Dar E.G.O [19291] — opis skrócony] 메인 타겟에게 참격 피해[TabExplain]
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=19291].simpleDesc[abilityID=19291].simpleDesc
   (powtórzenie elementu 952 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
956. [Dar E.G.O [29291] — nazwa] 꽃가위++
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=29291].name
   limit: do 40 znaków
   EN: Blossom Scissors++
   PL: Nożyce do kwiatów++
957. [Dar E.G.O [29291] — opis] [편성 순서 1번 인격 전용 효과]\n\n시지프 소속 인격 또는 [PersonalityCharge]의 기본 스킬의 마지막 코인 적중 시 메인 타겟에게 해당 코인 최종 피해량의 <style="upgradeHighlight">15%</style>만큼 참격 피해를 줌 (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=29291].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <style="upgradeHighlight">, </style>, \n, [PersonalityCharge]
   znaczenie tagów: [PersonalityCharge] = 충전 인격 / Charge Identity
   EN: [Effects apply only to #1 Deployed Identity]\n\n"Sisyphe" Identity or [PersonalityCharge]: On Base Skill final Coin Hit, deal Slash Damage equal to <style="upgradeHighlight">15%</style> of the said Coin's final damage on the main target (once per Skill)
   PL: [Efekt tylko dla Tożsamości z 1. miejsca]\n\nTrafienie ostatnią monetą bazowej umiejętności Tożsamości z Sisyphe lub [PersonalityCharge] zadaje głównemu celowi obrażenia od Cięcia równe <style="upgradeHighlight">15%</style> ostatecznych obrażeń tej monety (1 raz na umiejętność)
958. [Dar E.G.O [29291] — opis skrócony] 메인 타겟에게 참격 피해[TabExplain]
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=29291].simpleDesc[abilityID=29291].simpleDesc
   (powtórzenie elementu 952 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
959. [Dar E.G.O [9301] — nazwa] 폭풍이 치는 언덕
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].name
   limit: do 40 znaków
   EN: Wuthering Heights
   PL: Wzgórze smagane burzą
960. [Dar E.G.O [9301] — opis] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태가 해제되고, 다음 턴 시작 시 모든 적에게 [Sinking] 위력 4, [Sinking] 횟수 4 부여 (전투당 1회 발동, 집중 전투에서는 부위로 판정)\n- 편성된 인격 중 워더링하이츠 소속과 에드가 가문 소속 인격의 합 2명당 전투당 발동 횟수가 1씩 증가 (최대 전투당 4회까지 발동 가능, 대기인원 포함)\n\n적 처치 시 [Sinking] 횟수가 가장 낮은 적 1명의 [Sinking] 횟수 2 증가 (집중 전투에서는 부위로 판정)\n\n정신력을 보유한 적에게 공격 적중시, 대상의 정신력이 -45이면, 대상의 [Sinking] 위력만큼 우울 피해를 입힘\n\n집중 전투에서 [Sinking] 위력과 [Sinking] 횟수의 합이 10 이상인 적에게 공격 적중시, 대상의 ([Sinking] 위력/2) 만큼 우울 피해를 입힘 (스킬당 1회 발동)\n\n적에게 공격 적중한 스킬이 [Sinking](횟수, 특수 [Sinking] 포함)을 부여하는 스킬일 경우, ([Sinking] 위력/2) 대신 ([Sinking] 위력)만큼 우울 피해를 입힘\n(턴에서 처음으로 공격 적중한 [Sinking] 부여 스킬에만 적용)\n\n[<noparse>와일드헌트</noparse> 히스클리프 전용 효과]\n턴 시작시 자신에게 [NightPathfinding]이 없으면, [NightPathfinding]을 1 얻음\n- 자신의 [Coffin]이 5/10이면, 대신 [NightPathfinding]을 2/3 얻음\n- 워더링하이츠, 에드가 가문 소속 인격에게 [SoundOfStorm] 1 부여 (전투 중 인격당 3회)\n\n[Coffin]을 획득할 때 2배로 얻음\n- 워더링하이츠, 에드가 가문 소속 인격이 적 처치 시에도 [Coffin] 2 얻음\n\n‘비탄하고, 애탄하며, 파탄하라’의 사용시 효과로 감소하는 정신력 수치 15 증가\n- 해당 스킬 및 기프트의 효과로 정신력이 -40 미만으로 내려가지 않음\n\n‘비탄하고, 애탄하며, 파탄하라’의 마지막 코인 적중시 적의 [Sinking]이 20 이상이면, 해당 코인 최종 피해량의 100%만큼 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].desc
   limit: do 2230 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Sinking], [NightPathfinding], [Coffin], [SoundOfStorm]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [NightPathfinding] = 듀라한 / Dullahan; [Coffin] = 관 / Coffin; [SoundOfStorm] = 우레 / Thundercrack
   EN: Turn End: when Staggered, recover from Stagger; then, at the next Turn Start, inflict 4 [Sinking] Potency and +4 [Sinking] Count to all enemies (once per Encounter; in Focused Encounters, on all Parts)\n- The above effect activates ((deployed "Wuthering Heights" Identities + deployed "Edgar Family" Identities) / 2) more times per Encounter (max 4 times per Encounter; including Backup Units)\n\nOn Kill, 1 enemy that has the least [Sinking] Count gains +2 [Sinking] Count (in Focused Encounters, the Part)\n\nOn Hit against SP Units, if target has -45 SP, deal Gloom damage equal to [Sinking] Potency on target\n\nIn Focused Encounters, On Hit against enemies that have 10+ ([Sinking] Potency + [Sinking] Count):\nDeal (([Sinking] Potency on target) / 2) Gloom damage (once per Skill)\n\nIf the Skill that hit an enemy inflicts [Sinking] (including [Sinking] Count and Unique [Sinking]), instead of dealing ([Sinking] Potency on target / 2) Gloom damage, deal ([Sinking] Potency on target) Gloom damage\n(Each turn, this applies only to the first Sinking-inflicting Skill that hits)\n\n[<noparse>Wild Hunt</noparse> Heathcliff exclusive effect]\nTurn Start: If this unit does not have [NightPathfinding], gain 1 [NightPathfinding]\n- At 5/10 [Coffin], gain 2/3 [NightPathfinding]\n- Apply 1 [SoundOfStorm] on "Wuthering Heights" and "Edgar Family" Identities (3 times per Identity per Encounter)\n\nDouble the amount of [Coffin] gained\n- Gain 2 [Coffin] when "Wuthering Heights" or "Edgar Family" Identities defeat an enemy\n\n"Lament, Mourn, and Despair" Skill effects:\n- Lose 15 more SP from the "On Use" effect\n  · The effects of the Skill or this E.G.O Gift cannot reduce this unit's SP below -40\n- On final Coin Hit, if the enemy has 20+ [Sinking] deal Gloom damage equal to 100% of this Coin's final damage
   PL: Jeśli na koniec tury jest przełamana, wychodzi z przełamania, a na początku następnej tury nakłada na wszystkich wrogów: [Sinking] (moc 4, licznik 4) (1 raz na walkę; w walce skupionej liczone są części)\n- Za każde 2 Tożsamości łącznie z Wuthering Heights i Rodu Edgarów w składzie liczba aktywacji na walkę +1 (maks. 4 na walkę, z rezerwowymi)\n\nPo zabiciu wroga [Sinking] 1 wroga z najniższym licznikiem: licznik +2 (w walce skupionej liczone są części)\n\nPrzy trafieniu wroga mającego Poczytalność, jeśli wynosi ona -45, zadaje obrażenia od Przygnębienia równe mocy efektu [Sinking] celu\n\nW walce skupionej przy trafieniu wroga z sumą mocy i licznika efektu [Sinking] co najmniej 10 zadaje obrażenia od Przygnębienia równe (moc efektu [Sinking] celu / 2) (1 raz na umiejętność)\n\nJeśli trafiająca umiejętność nakłada efekt [Sinking] (także licznik i specjalny [Sinking]), zadaje obrażenia od Przygnębienia równe (moc efektu [Sinking]) zamiast (moc efektu [Sinking] / 2)\n(tylko pierwsza w turze trafiająca umiejętność nakładająca ten efekt)\n\n[Efekt tylko dla Heathcliffa <noparse>Wild Hunt</noparse>]\nJeśli na początku tury nie ma efektu [NightPathfinding], zyskuje: [NightPathfinding] 1\n- Gdy [Coffin] na sobie wynosi 5/10, zamiast tego zyskuje: [NightPathfinding] 2/3\n- Nakłada na Tożsamości z Wuthering Heights i Rodu Edgarów: [SoundOfStorm] 1 (3 razy na walkę na Tożsamość)\n\n[Coffin] zyskiwany jest w podwójnej ilości\n- Gdy Tożsamość z Wuthering Heights lub Rodu Edgarów zabija wroga, też zyskuje: [Coffin] 2\n\nUtrata Poczytalności od efektu użycia ‘Lamentuj, opłakuj i rozpaczaj’ większa o 15\n- Efekty tej umiejętności i Daru nie obniżają Poczytalności poniżej -40\n\nPrzy trafieniu ostatnią monetą ‘Lamentuj, opłakuj i rozpaczaj’, jeśli [Sinking] wroga wynosi co najmniej 20: obrażenia od Przygnębienia równe 100% ostatecznych obrażeń tej monety
961. [Dar E.G.O [9301] — opis skrócony] 다음 턴에 모든 적에게 [Sinking] 위력, 횟수 4 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=9432].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Inflict 4 [Sinking] Potency and Count against all enemies next turn
   PL: Nakłada na następną turę na wszystkich wrogów: [Sinking] (moc 4, licznik 4)
962. [Dar E.G.O [9301] — opis skrócony] [Sinking] 횟수가 가장 낮은 적 [Sinking] 횟수 2 증가
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=94321].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: The enemy with the least [Sinking] Count gains +2 [Sinking] Count
   PL: [Sinking] wroga z najniższym licznikiem: licznik +2
963. [Dar E.G.O [9301] — opis skrócony] 대상의 [Sinking]에 비례해 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=9436].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: Deal Gloom damage based on [Sinking] on target
   PL: Obrażenia od Przygnębienia zależne od efektu [Sinking] celu
964. [Dar E.G.O [9301] — opis skrócony] 대상의 [Sinking]에 비례해 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=94361].simpleDesc
   (powtórzenie elementu 963 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
965. [Dar E.G.O [9301] — opis skrócony] [NightPathfinding] 얻음, 특정 소속 인격에게 [SoundOfStorm] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93011].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [NightPathfinding], [SoundOfStorm]
   znaczenie tagów: [NightPathfinding] = 듀라한 / Dullahan; [SoundOfStorm] = 우레 / Thundercrack
   EN: Gain [NightPathfinding]; apply [SoundOfStorm] to Identities of certain trait keywords
   PL: Zyskuje: [NightPathfinding]; nakłada na wybrane Tożsamości: [SoundOfStorm]
966. [Dar E.G.O [9301] — opis skrócony] [Coffin]을 획득할 때 2배로 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93012].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Coffin]
   znaczenie tagów: [Coffin] = 관 / Coffin
   EN: Double the amount of [Coffin] gained
   PL: [Coffin] zyskiwany w podwójnej ilości
967. [Dar E.G.O [9301] — opis skrócony] 특정 소속 인격이 적 처치 시 [Coffin] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93013].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Coffin]
   znaczenie tagów: [Coffin] = 관 / Coffin
   EN: Gain [Coffin] when Identities of certain trait keywords defeat an enemy
   PL: Wybrane Tożsamości po zabiciu wroga zyskują: [Coffin]
968. [Dar E.G.O [9301] — opis skrócony] ‘비탄하고, 애탄하며, 파탄하라’ 사용시 감소하는 정신력 증가
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93014].simpleDesc
   limit: do 120 znaków
   EN: "Lament, Mourn, and Despair" loses more SP On Use
   PL: Większa utrata Poczytalności po ‘Lamentuj, opłakuj i rozpaczaj’
969. [Dar E.G.O [9301] — opis skrócony] ‘비탄하고, 애탄하며, 파탄하라’ 마지막 코인 적중시 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93015].simpleDesc
   limit: do 120 znaków
   EN: "Lament, Mourn, and Despair" deals Gloom damage on final Coin Hit
   PL: Ostatnia moneta ‘Lamentuj, opłakuj i rozpaczaj’ zadaje obrażenia od Przygnębienia
970. [Dar E.G.O [9302] — nazwa] 서리 온도
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].name
   limit: do 40 znaków
   EN: The Measure of Frost
   PL: Temperatura szronu
971. [Dar E.G.O [9302] — opis] 턴 시작시 정신력이 40 이상이거나 -40 이하이면, [GainSinStockAdder] 1 얻음\n\n[빼기 코인 스킬을 2개 이상 보유한 인격 전용 효과]\n턴 시작시 정신력 15 감소 (해당 효과로 정신력이 -40 미만으로 내려가지 않음)\n\n이번 전투에서 정신력이 -45가 되는 피해를 받았을 때, 해당 턴 동안 정신력이 -44로 유지됨 (전투당 1회)\n(※ 정신력 피해에만 적용되며, 정신력이 변경되거나 E.G.O 스킬 사용과 같이 정신력을 소모하는 경우에는 적용되지 않음)\n\n스킬 3 또는 E.G.O 스킬 공격 시작 전, 스킬 속성과 동일 속성의 E.G.O 자원을 최대 5개 소모하여, (소모한 값 x 10)%만큼 <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].desc
   limit: do 840 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [GainSinStockAdder]
   znaczenie tagów: [GainSinStockAdder] = E.G.O 자원 획득량 + / E.G.O Resource Amp
   EN: Turn Start: At 40+ SP, or at -40 SP or lower, gain 1 [GainSinStockAdder]\n\n[Effect exclusive to Identities that have 2 or more Minus Coin Skills]\nTurn Start: Lose 15 SP (this unit's SP does not drop below -40 from this effect)\n\nIn this Encounter, when taking SP damage that would reduce this unit's SP to -45, this unit's SP cannot drop below -44 for the turn (once per Encounter)\n(※ Applies only to SP damage; does not apply to SP-changing effects, or SP-consuming effects such as using E.G.O Skills)\n\nBefore Attack using Skill 3 or an E.G.O Skill, consume up to 5 E.G.O Resources of the same Affinity as the said Skill to deal +(E.G.O Resources consumed x 10)% damage
   PL: Jeśli na początku tury Poczytalność wynosi co najmniej 40 lub najwyżej -40, zyskuje: [GainSinStockAdder] 1\n\n[Efekt tylko dla Tożsamości z co najmniej 2 umiejętnościami z monetami ujemnymi]\nNa początku tury Poczytalność -15 (nie spada przez to poniżej -40)\n\nGdy w tej walce obrażenia sprowadziłyby Poczytalność do -45, przez tę turę utrzymuje się na -44 (1 raz na walkę)\n(※ Dotyczy tylko obrażeń Poczytalności, nie jej zmian ani zużycia, np. na umiejętność E.G.O)\n\nPrzed atakiem Umiejętnością 3 lub E.G.O zużywa do 5 zasobów E.G.O typu umiejętności, <noparse>obrażenia większe</noparse> o (zużyta wartość x 10)%
972. [Dar E.G.O [9302] — opis skrócony] 정신력 조건 만족 시 [GainSinStockAdder] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].simpleDesc[abilityID=9302].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [GainSinStockAdder]
   znaczenie tagów: [GainSinStockAdder] = E.G.O 자원 획득량 + / E.G.O Resource Amp
   EN: Gain [GainSinStockAdder] when SP conditions are met
   PL: Po spełnieniu warunku Poczytalności zyskuje: [GainSinStockAdder]
973. [Dar E.G.O [9302] — opis skrócony] 턴 시작시 정신력 감소
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].simpleDesc[abilityID=93021].simpleDesc
   limit: do 120 znaków
   EN: Turn Start: Lose SP
   PL: Poczytalność spada na początku tury
974. [Dar E.G.O [9302] — opis skrócony] 정신력이 -45 되는 피해를 받으면 1회 버팀
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].simpleDesc[abilityID=93022].simpleDesc
   limit: do 120 znaków
   EN: Maintain SP at -44 once when taking SP damage that would reduce SP to -45
   PL: Raz wytrzymuje obrażenia sprowadzające Poczytalność do -45
975. [Dar E.G.O [9302] — opis skrócony] E.G.O 자원을 소모해 스킬 3, E.G.O 스킬 <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].simpleDesc[abilityID=93023].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Consume E.G.O Resources to deal more damage using Skill 3 and E.G.O Skills
   PL: Zużywa zasoby E.G.O: <noparse>większe obrażenia</noparse> Umiejętności 3 i E.G.O

## Dar E.G.O: EGOgift_StoryDungeon-a1c5p3
- plik gry: `EGOgift_StoryDungeon-a1c5p3.json`

976. [Dar E.G.O [2017] — nazwa] 목 조르는 밧줄
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2017].name
   limit: do 40 znaków
   EN: Noose
   PL: Sznur dławiący gardło
977. [Dar E.G.O [2017] — opis] 이스마엘의 레벨이 40레벨로 상승\n이스마엘 인격의 동기화 단계, 에고의 환상해석 단계가 4단계로 상승\n이스마엘은 매 전투마다 [AaCePaBa]을 얻음.
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2017].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [AaCePaBa]
   znaczenie tagów: [AaCePaBa] = 강박 / Compulsion
   EN: Ishmael's level rises to 40.\nIshmael's Uptie and Threadspin Tiers rise to Tier 4.\nIshmael gains [AaCePaBa] at the start of every encounter.
   PL: Poziom Ishmael rośnie do 40\nStopień synchronizacji Tożsamości Ishmael i stopień interpretacji Anomalii rosną do 4\nIshmael w każdej walce zyskuje: [AaCePaBa].
978. [Dar E.G.O [2018] — nazwa] 역방향 매듭
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2018].name
   limit: do 40 znaków
   EN: Reverse Knot
   PL: Odwrotny węzeł
979. [Dar E.G.O [2018] — opis] 우울 속성 스킬로 합 승리 시 정신력이 가장 낮은 아군 1명의 정신력 5 회복
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2018].desc
   limit: do 120 znaków
   EN: When winning a clash using a Gloom affinity Skill, 1 ally with the lowest SP heals 5 SP
   PL: Wygrane starcie umiejętnością typu Przygnębienie: 1 sojusznik z najniższą Poczytalnością odzyskuje 5 pkt Poczytalności
980. [Dar E.G.O [2019] — nazwa] 녹아내린 LCCB 사원증
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2019].name
   limit: do 40 znaków
   EN: Melted LCCB Employee Badge
   PL: Stopiona legitymacja LCCB
981. [Dar E.G.O [2019] — opis] 오만 속성 스킬로 받는 피해 -10%
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2019].desc
   limit: do 120 znaków
   EN: Pride damage taken -10%
   PL: Obrażenia otrzymywane od umiejętności typu Pycha -10%
982. [Dar E.G.O [2020] — nazwa] 절박 매듭
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2020].name
   limit: do 40 znaków
   EN: Desperate's Knot
   PL: Węzeł Rozpaczy
983. [Dar E.G.O [2020] — opis] 질투, 분노, 우울 속성 스킬의 피해량 +10%\n해당 속성 스킬의 공명 수가 6 이상이면 해당 속성의 스킬의 피해량 10% 추가 증가
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2020].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Deal +10% damage with Envy, Wrath, and Gloom affinity Skills\nDeal additional +10% corresponding affinity damage when activating 6+ Reson. with one of these affinities
   PL: Obrażenia umiejętności typu Zazdrość, Gniew, Przygnębienie +10%\nPrzy rezonansie danego typu co najmniej 6 obrażenia jego umiejętności dodatkowo +10%
984. [Dar E.G.O [2021] — nazwa] 인어 기름
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2021].name
   limit: do 40 znaków
   EN: Mermaid Oil
   PL: Syreni olej
985. [Dar E.G.O [2021] — opis] [Vibration]을 부여하는 스킬의 진동 부여 값 +1
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2021].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Inflict 1 additional [Vibration] with a Skill that inflicts Tremor
   PL: Umiejętności nakładające [Vibration]: nakładana wartość +1
986. [Dar E.G.O [2022] — nazwa] 교차 매듭
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2022].name
   limit: do 40 znaków
   EN: Crossed Knot
   PL: Węzeł krzyżowy
987. [Dar E.G.O [2022] — opis] 턴 종료 시 이번 턴에 체력이 최대 체력의 15% 이상 감소하였을 때, 다음 턴에 공격 위력 증가 2를 얻음
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2022].desc
   limit: do 130 znaków
   EN: Turn End: if more than 15% of the Max HP was lost this turn, gain 2 Attack Power Up next turn
   PL: Jeśli w tej turze HP spadło o co najmniej 15% maks. HP, na koniec tury zyskuje na następną turę Wzrost Mocy Ataku 2
988. [Dar E.G.O [2023] — nazwa] 강박 매듭
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2023].name
   limit: do 40 znaków
   EN: Compulsive's Knot
   PL: Węzeł przymusu
989. [Dar E.G.O [2023] — opis] 정신력이 0 미만일 때 질투, 분노, 우울 속성의 최종 위력 +1
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2023].desc
   limit: do 120 znaków
   EN: When at less than 0 SP, Final Power +1 to Envy, Wrath, and Gloom affinities
   PL: Gdy Poczytalność jest poniżej 0: moc końcowa typów Zazdrość, Gniew, Przygnębienie +1
990. [Dar E.G.O [2024] — nazwa] 녹슨 갈고리
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2024].name
   limit: do 40 znaków
   EN: Rusted Hook
   PL: Zardzewiały hak
991. [Dar E.G.O [2024] — opis] [Laceration]이 부여된 적에게 스킬의 첫번째 코인 앞면 적중 시 호흡 1을 얻음
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2024].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Gain 1 Poise when a Skill's first coin Heads Hits against an enemy with [Laceration]
   PL: Przy trafieniu pierwszą monetą umiejętności (orzeł) wroga z efektem [Laceration] zyskuje Oddech 1
992. [Dar E.G.O [2025] — nazwa] 보급 탄창
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2025].name
   limit: do 40 znaków
   EN: Standard Issue Mag
   PL: Zapasowy magazynek
993. [Dar E.G.O [2025] — opis] [Bullet]을 보유한 캐릭터의 탄환 최대 값 +3
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2025].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Bullet]
   znaczenie tagów: [Bullet] = 탄환 / Ammo
   EN: Identities with [Bullet] start encounters with +3 max Ammo
   PL: Postacie z efektem [Bullet]: maks. Amunicja +3
994. [Dar E.G.O [2026] — nazwa] 풀리지 않는 매듭
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2026].name
   limit: do 40 znaków
   EN: Unbreakable Knot
   PL: Węzeł nie do rozwiązania
995. [Dar E.G.O [2026] — opis] 이스마엘의 모든 스킬의 최종 위력 +2\n아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 신속, 공격 위력 증가 1을 얻음 (턴 당 1회)
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2026].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ishmael's Skills gain +2 Final Power\nWhen an ally dies, remaining allies gain 1 Haste and 1 Attack Power Up next turn (Once per turn)
   PL: Moc końcowa wszystkich umiejętności Ishmael +2\nJeśli zginął sojusznik, na koniec tury pozostali zyskują na następną turę Przyspieszenie i Wzrost Mocy Ataku 1 (1 raz na turę)

## Dar E.G.O: EGOgift_StoryDungeon-a1c7p3
- plik gry: `EGOgift_StoryDungeon-a1c7p3.json`

996. [Dar E.G.O [2047] — nazwa] 깨어진 꿈
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].name
   limit: do 40 znaków
   EN: A Broken Dream
   PL: Roztrzaskany sen
997. [Dar E.G.O [2047] — opis] 에고 기프트 획득 시 던전 내에서 아래의 효과 적용\n• 돈키호테의 레벨이 50레벨로 상승\n• 돈키호테 인격의 동기화 단계, E.G.O의 환상해석 단계가 4단계로 상승\n(레벨, 동기화, 환상해석 단계가 더 높은 경우 유지함.)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Upon obtaining this E.G.O Gift, gain the following effects:\n• Don Quixote's level rises to 50\n• Don Quixote's Uptie and Threadspin Tiers rise to Tier 4\n(If the Level, Uptie Tier, or Threadspin Tier are higher than the above values, then maintain those values.)
   PL: Po zdobyciu E.G.O Giftu w lochu działa:\n· Poziom Don Quixote rośnie do 50\n· Stopień synchronizacji Tożsamości Don Quixote i stopień interpretacji Anomalii rosną do 4\n(Jeśli poziom, synchronizacja lub Fantasmagoria są wyższe, zostają.)
998. [Dar E.G.O [2047] — opis skrócony] 돈키호테의 레벨이 50레벨로 상승
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].simpleDesc[abilityID=2047].simpleDesc
   limit: do 120 znaków
   EN: Don Quixote's level rises to 50
   PL: Poziom Don Quixote rośnie do 50
999. [Dar E.G.O [2047] — opis skrócony] 돈키호테 인격의 동기화 단계, E.G.O의 환상해석 단계가 4단계로 상승
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].simpleDesc[abilityID=204701].simpleDesc
   limit: do 120 znaków
   EN: Don Quixote's Uptie and Threadspin Tiers rise to Tier 4
   PL: Synchronizacja Tożsamości Don Quixote i interpretacja Anomalii rosną do stopnia 4
1000. [Dar E.G.O [2048] — nazwa] 라만차랜드 자유이용권
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2048].name
   limit: do 40 znaków
   EN: La Manchaland All-day Pass
   PL: Całodzienny karnet La Manchalandu
1001. [Dar E.G.O [2048] — opis] [Laceration], 특수 출혈과 [Burst]의 합이 10 이상 부여된 적에게 공격 적중 시 [Breath] 위력 1을 얻고, 자신의 [Breath] 횟수 1 증가 (스킬당 최대 3회 발동)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2048].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [Laceration], [Burst], [Breath]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: On Hit against targets with 10+ (sum of [Laceration], 'Unique Bleed', and [Burst]): gain 1 [Breath] Potency and Count (3 times per Skill)
   PL: Przy trafieniu wroga z sumą efektów [Laceration], specjalnego Krwawienia i [Burst] co najmniej 10 zyskuje: [Breath] (moc 1, licznik +1) (maks. 3 razy na umiejętność)
1002. [Dar E.G.O [2048] — opis skrócony] [Laceration], 특수 출혈과 [Burst]의 합이 10 이상 부여된 적에게 공격 적중 시, [Breath] 위력 1을 얻고, 자신의 [Breath] 횟수 1 증가
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2048].simpleDesc[abilityID=2048].simpleDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [Laceration], [Burst], [Breath]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: On Hit against targets with 10+ (sum of [Laceration], 'Unique Bleed', and [Burst]): gain 1 [Breath] Potency and Count
   PL: Przy trafieniu wroga z sumą efektów [Laceration], spec. Krwawienia i [Burst] co najmniej 10 zyskuje: [Breath] (moc 1, licznik +1)
1003. [Dar E.G.O [2049] — nazwa] 라만차랜드 일반이용권
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2049].name
   limit: do 40 znaków
   EN: La Manchaland Standard Pass
   PL: Zwykły bilet do La Manchalandu
1004. [Dar E.G.O [2049] — opis] 스테이지 1턴 시작 시 모든 캐릭터가 [Laceration] 위력 4, [Laceration] 횟수 4를 얻음.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2049].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: First Turn Start of an Encounter: all units gain 4 [Laceration] Potency and Count.
   PL: Na początku 1. tury etapu wszystkie postacie zyskują: [Laceration] (moc 4, licznik 4).
1005. [Dar E.G.O [2049] — opis skrócony] 스테이지 1턴 시작 시 모든 캐릭터가 [Laceration] 위력 4, [Laceration] 횟수 4를 얻음.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2049].simpleDesc[abilityID=2049].simpleDesc
   (powtórzenie elementu 1004 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1006. [Dar E.G.O [2050] — nazwa] 승리의 증표
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2050].name
   limit: do 40 znaków
   EN: Token of Victory
   PL: Dowód zwycięstwa
1007. [Dar E.G.O [2050] — opis] 스킬 피해로 적 처치 시 현재 정신력이 가장 낮은 아군 1명의 정신력 8 회복.\n공격 종료 시 [Laceration], 특수 출혈과 [Burst]의 합이 10 이상 부여된 적이 사망한 경우, 다음 턴에 처치한 캐릭터가 [AttackUp] 2 얻음. (턴 당 3회 발동)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2050].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Burst], [AttackUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: On Kill with a Skill damage: 1 ally with the least SP heals 8 SP.\nAttack End: If an enemy with 10+ (sum of [Laceration], 'Unique Bleed', and [Burst]) is defeated, the unit who killed that enemy gains 2 [AttackUp] next turn. (3 times per turn)
   PL: Po zabiciu wroga obrażeniami umiejętności 1 sojusznik z najniższą Poczytalnością odzyskuje 8 pkt Poczytalności.\nJeśli po ataku wróg z sumą efektów [Laceration], specjalnego Krwawienia i [Burst] co najmniej 10 nie żyje, zabójca zyskuje na następną turę: [AttackUp] 2. (3 razy na turę)
1008. [Dar E.G.O [2050] — opis skrócony] 적 처치 시 현재 정신력이 가장 낮은 아군 1명의 정신력 8 회복.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2050].simpleDesc[abilityID=2050].simpleDesc
   limit: do 120 znaków
   EN: On Kill, 1 ally with the least SP heals 8 SP.
   PL: Po zabiciu wroga sojusznik z najniższą Poczytalnością odzyskuje 8 pkt
1009. [Dar E.G.O [2050] — opis skrócony] 공격 종료 시 [Laceration], 특수 출혈과 [Burst]의 총합이 10 이상 부여된 적이 사망한 경우, 다음 턴에 처치한 캐릭터가 [AttackUp] 2 얻음.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2050].simpleDesc[abilityID=205001].simpleDesc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [Laceration], [Burst], [AttackUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Attack End: If an enemy with 10+ (sum of [Laceration], 'Unique Bleed', and [Burst]) is defeated, the unit who killed that enemy gains 2 [AttackUp] next turn.
   PL: Jeśli po ataku wróg z sumą efektów [Laceration], specjalnego Krwawienia i [Burst] co najmniej 10 nie żyje, zabójca zyskuje na następną turę: [AttackUp] 2.
1010. [Dar E.G.O [2051] — nazwa] 고해 채찍
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2051].name
   limit: do 40 znaków
   EN: Self-flagellation Whip
   PL: Bicz pokuty
1011. [Dar E.G.O [2051] — opis] 현재 체력 비율이 가장 높은 아군 1명이 공격 스킬 사용 시 [Laceration]을 10 얻고, [AttackUp] 3, [DefenseUp] 3 얻음.(턴 당 최대 1회)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2051].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [Laceration], [AttackUp], [DefenseUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: When 1 ally with currently the highest HP percentage uses an Attack Skill, gain 10 [Laceration], 3 [AttackUp], and 3 [DefenseUp]. (once per turn)
   PL: Gdy 1 sojusznik z najwyższym procentem HP używa umiejętności ataku, zyskuje: [Laceration] 10, [AttackUp] 3, [DefenseUp] 3. (maks. 1 raz na turę)
1012. [Dar E.G.O [2051] — opis skrócony] 현재 체력 비율이 가장 높은 아군 1명이 공격 스킬 사용 시 [Laceration]을 10 얻고, [AttackUp] 3, [DefenseUp] 3 얻음.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2051].simpleDesc[abilityID=2051].simpleDesc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: [Laceration], [AttackUp], [DefenseUp]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: When 1 ally with currently the highest HP percentage uses an Attack Skill, gain 10 [Laceration], 3 [AttackUp], and 3 [DefenseUp].
   PL: Gdy 1 sojusznik z najwyższym procentem HP używa umiejętności ataku, zyskuje: [Laceration] 10, [AttackUp] 3, [DefenseUp] 3.
1013. [Dar E.G.O [2052] — nazwa] 퍼레이드의 가면
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2052].name
   limit: do 40 znaków
   EN: Mask of the Parade
   PL: Maska parady
1014. [Dar E.G.O [2052] — opis] 연속 전투에서 새로운 적이 등장하면, 전투 시작 시 해당 적에게 [Laceration] 5, [Laceration] 횟수 3 부여.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2052].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Chain Battles: when a new enemy enters the battle, inflict 5 [Laceration] and +3 [Laceration] Count against that enemy at Combat Start.
   PL: Gdy w walce ciągłej pojawia się nowy wróg, na początku walki nakłada na niego: [Laceration] 5 (licznik +3).
1015. [Dar E.G.O [2052] — opis skrócony] 연속 전투에서 새로운 적이 등장하면, 전투 시작 시 해당 적에게 [Laceration] 5, [Laceration] 횟수 3 부여.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2052].simpleDesc[abilityID=2052].simpleDesc
   (powtórzenie elementu 1014 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1016. [Dar E.G.O [2053] — nazwa] 먹어치우는 큐브
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2053].name
   limit: do 40 znaków
   EN: Devouring Cube
   PL: Pożerająca Kostka
1017. [Dar E.G.O [2053] — opis] 아군 사망 시 해당 아군의 1,2,3스킬 속성의 E.G.O 자원 1개씩과 무작위 E.G.O 자원 1개 획득\n공격 종료 시 적이 사망했다면, 무작위 E.G.O 자원 1개 획득 (스킬당 최대 1회)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2053].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When an ally dies, gain 1 E.G.O resource for each of that ally's Skills 1, 2, and 3 and 1 random E.G.O resource\nAttack End: If the enemy is killed, gain 1 random E.G.O resource (once per Skill)
   PL: Po śmierci sojusznika zyskuje po 1 zasobie E.G.O typów jego Umiejętności 1, 2 i 3 oraz 1 losowy zasób E.G.O\nJeśli po ataku wróg nie żyje, zyskuje 1 losowy zasób E.G.O (maks. 1 raz na umiejętność)
1018. [Dar E.G.O [2053] — opis skrócony] 아군 사망 시 해당 아군의 1,2,3스킬 속성의 E.G.O 자원 1개씩과 무작위 E.G.O 자원 1개 획득
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2053].simpleDesc[abilityID=2053].simpleDesc
   limit: do 150 znaków
   EN: When an ally dies, gain 1 E.G.O resource for each of that ally's Skills 1, 2, and 3 and 1 random E.G.O resource
   PL: Po śmierci sojusznika: po 1 zasobie E.G.O typów jego Umiejętności 1-3 i 1 losowy
1019. [Dar E.G.O [2053] — opis skrócony] 공격 종료 시 적이 사망했다면, 무작위 E.G.O 자원 1개 획득
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2053].simpleDesc[abilityID=205301].simpleDesc
   limit: do 120 znaków
   EN: Attack End: If the enemy is killed, gain 1 random E.G.O resource (once per Skill)
   PL: Jeśli po ataku wróg nie żyje, zyskuje 1 losowy zasób E.G.O
1020. [Dar E.G.O [2054] — nazwa] 끝없는 허기
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2054].name
   limit: do 40 znaków
   EN: Endless Hunger
   PL: Głód bez końca
1021. [Dar E.G.O [2054] — opis] 스테이지 1턴 시작 시 전투에 배치된 인격의 정신력이 5 감소하고, 해당 인격이 3턴동안 [Enhancement] 1 얻음.\n혈귀 인격인 경우, 정신력 10 감소. 3턴동안 [Enhancement] 2를 얻고, 스킬, 코인의 효과로 [Laceration] 위력, 횟수를 부여할 때 부여량 +1
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2054].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement], [Laceration]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up; [Laceration] = 출혈 / Bleed
   EN: First Turn Start of an Encounter: every Identity on the field loses 5 SP and gains 1 [Enhancement] for 3 turns.\nIf the said Identity is a Bloodfiend, lose 10 SP, gain 2 [Enhancement] for 3 turns, and inflict +1 more [Laceration] Potency and Count with its Skill & Coin effects
   PL: Na początku 1. tury etapu Poczytalność wystawionych Tożsamości spada o 5, a przez 3 tury zyskują: [Enhancement] 1.\nU Tożsamości Krwiopijcy: Poczytalność -10, przez 3 tury [Enhancement] 2, a nakładane umiejętnościami i monetami moc i licznik efektu [Laceration] +1
1022. [Dar E.G.O [2054] — opis skrócony] 스테이지 1턴 시작 시 전투에 배치된 인격의 정신력이 5 감소하고, 해당 인격이 3턴동안 [Enhancement] 1 얻음.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2054].simpleDesc[abilityID=2054].simpleDesc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: First Turn Start of an Encounter: every Identity on the field loses 5 SP and gains 1 [Enhancement] for 3 turns.
   PL: Na początku 1. tury etapu Poczytalność -5, przez 3 tury zyskuje: [Enhancement] 1.
1023. [Dar E.G.O [2054] — opis skrócony] 혈귀 인격인 경우, 정신력 10 감소하고, 3턴동안 [Enhancement] 2를 얻고, 스킬, 코인의 효과로 부여하는 [Laceration] 위력, 횟수 +1
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2054].simpleDesc[abilityID=205401].simpleDesc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: [Enhancement], [Laceration]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up; [Laceration] = 출혈 / Bleed
   EN: If the said Identity is a Bloodfiend, lose 10 SP, gain 2 [Enhancement] for 3 turns, and inflict +1 more [Laceration] Potency and Count with its Skill & Coin effects
   PL: Krwiopijcy: Poczytalność -10, przez 3 tury [Enhancement] 2, a nakładane umiejętnościami i monetami moc i licznik efektu [Laceration] +1
1024. [Dar E.G.O [2055] — nazwa] 작은 꿈
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2055].name
   limit: do 40 znaków
   EN: A Little Dream
   PL: Mały sen
1025. [Dar E.G.O [2055] — opis] 오만 속성의 스킬로 합 승리 시 정신력 5 회복.\n해당 스킬로 합 승리 후 적중 시 대상의 [Laceration] 횟수, [Burst] 횟수 1 증가 (스킬 당 최대 4회)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2055].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [Burst]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: On Clash Win with a Pride Skill: heal 5 SP.\nOn Hit after Clash Win with the said Skill: inflict +1 [Laceration] Count and +1 [Burst] Count (4 times per Skill)
   PL: Po wygraniu starcia umiejętnością typu Pycha odzyskuje 5 pkt Poczytalności.\nPrzy trafieniu po wygranym starciu tą umiejętnością [Laceration] i [Burst] celu: licznik +1 (maks. 4 razy na umiejętność)
1026. [Dar E.G.O [2055] — opis skrócony] 오만 속성의 스킬로 합 승리 시 정신력 5 회복하고, 합 승리 후 적중시 대상의 [Laceration] 횟수, [Burst] 횟수 1 증가
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2055].simpleDesc[abilityID=2055].simpleDesc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: [Laceration], [Burst]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [Burst] = 파열 / Rupture
   EN: On Clash Win with a Pride Skill: heal 5 SP, and On Hit after Clash Win with the said Skill, inflict +1 [Laceration] Count and +1 [Burst] Count
   PL: Wygrana Pychą: +5 Poczytalności; przy trafieniu [Laceration] i [Burst] celu: licznik +1
1027. [Dar E.G.O [2056] — nazwa] 허황된 꿈
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2056].name
   limit: do 40 znaków
   EN: A Hollow Dream
   PL: Czczy sen
1028. [Dar E.G.O [2056] — opis] [Laceration] 또는 특수 출혈이 부여된 대상에게 공격 적중 시 체력 2-5 회복.\n[BloodDinner]을 소모하는 스킬의 코인 위력 +1
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2056].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [BloodDinner]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [BloodDinner] = 혈찬 / Bloodfeast
   EN: On Hit against targets with [Laceration] or 'Unique Bleed': heal 2~5 HP.\nSkills that consume [BloodDinner]: Coin Power +1
   PL: Przy trafieniu celu z efektem [Laceration] lub specjalnym Krwawieniem odzyskuje 2-5 pkt HP.\nMoc monety umiejętności zużywających efekt [BloodDinner] +1
1029. [Dar E.G.O [2056] — opis skrócony] [Laceration] 또는 특수 출혈이 부여된 대상에게 공격 적중 시 체력 회복.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2056].simpleDesc[abilityID=2056].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Heal HP On Hit against targets with [Laceration] or 'Unique Bleed'.
   PL: Trafienie celu z efektem [Laceration] lub spec. Krwawieniem przywraca HP.
1030. [Dar E.G.O [2056] — opis skrócony] [BloodDinner]을 소모하는 스킬의 코인 위력 +1
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2056].simpleDesc[abilityID=205601].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BloodDinner]
   znaczenie tagów: [BloodDinner] = 혈찬 / Bloodfeast
   EN: Skills that consume [BloodDinner]: Coin Power +1
   PL: Umiejętności zużywające efekt [BloodDinner]: moc monety +1
1031. [Dar E.G.O [2057] — nazwa] 다시 꾸는 꿈
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2057].name
   limit: do 40 znaków
   EN: The Dream Begins Anew
   PL: Sen śniony na nowo
1032. [Dar E.G.O [2057] — opis] 돈키호테의 모든 스킬의 최종 위력 +2\n아군이 사망한 경우, 남은 아군이 정신력을 15 회복하고, 턴 종료 시 다음 턴에 [Enhancement] 1을 얻음 (최대 [Enhancement] 획득량 : 3)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2057].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: All of Don Quixote's Skills gain Final Power +2\nWhen an ally dies, the remaining allies heal 15 SP, and at Turn End, gain 1 [Enhancement] next turn (max [Enhancement]: 3)
   PL: Moc końcowa wszystkich umiejętności Don Quixote +2\nJeśli zginął sojusznik, pozostali odzyskują 15 pkt Poczytalności, a na koniec tury zyskują na następną turę: [Enhancement] 1 (maks. zysk [Enhancement]: 3)
1033. [Dar E.G.O [2057] — opis skrócony] 돈키호테의 모든 스킬의 최종 위력 +2
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2057].simpleDesc[abilityID=2057].simpleDesc
   limit: do 120 znaków
   EN: Don Quixote's Skill Final Power +2
   PL: Moc końcowa wszystkich umiejętności Don Quixote +2
1034. [Dar E.G.O [2057] — opis skrócony] 아군이 사망한 경우, 남은 아군이 정신력을 15 회복하고, 턴 종료 시 다음 턴에 [Enhancement] 1을 얻음
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2057].simpleDesc[abilityID=205701].simpleDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Enhancement]
   znaczenie tagów: [Enhancement] = 공격 위력 증가 / Attack Power Up
   EN: When an ally dies, the remaining allies heal 15 SP, and at Turn End, gain 1 [Enhancement] next turn
   PL: Po śmierci sojusznika reszta odzyskuje 15 Poczytalności i zyskuje: [Enhancement] 1
1035. [Dar E.G.O [2058] — nazwa] 늘어붙은 쇠말뚝
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2058].name
   limit: do 40 znaków
   EN: Grimy Iron Stake
   PL: Lepki żelazny pal
1036. [Dar E.G.O [2058] — opis] 단일 코인 스킬을 사용하여 적에게 적중 시, 대상에게 [Laceration] 위력 1 부여하고 다음 턴까지 [DefenseDown] 2 부여.\n\n대상이 [Laceration]또는 특수 출혈에 걸린 상태일 경우, 효과가 강화되어 [Laceration] 위력 3 부여.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2058].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [DefenseDown]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: When hitting an enemy using a single-Coin Skill, inflict 1 [Laceration] Potency. Inflict 2 [DefenseDown] until the end of the next turn.\nIf the target already has [Laceration] or 'Unique Bleed', inflict 3 [Laceration] Potency instead.
   PL: Przy trafieniu wroga umiejętnością z jedną monetą nakłada na cel: [Laceration] (moc 1) i, do następnej tury, [DefenseDown] 2.\n\nJeśli cel ma efekt [Laceration] lub specjalne Krwawienie, efekt jest wzmocniony: nakłada: [Laceration] (moc 3).
1037. [Dar E.G.O [2058] — opis skrócony] [Laceration] 위력 1 부여. 다음 턴까지 [DefenseDown] 2 부여
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2058].simpleDesc[abilityID=2058].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration], [DefenseDown]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Inflict 1 [Laceration] Potency. Inflict 2 [DefenseDown] until the end of the next turn
   PL: Nakłada: [Laceration] (moc 1) i do następnej tury [DefenseDown] 2
1038. [Dar E.G.O [2058] — opis skrócony] [Laceration] 위력 3 부여
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2058].simpleDesc[abilityID=205801].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Inflict 3 [Laceration] Potency
   PL: Nakłada: [Laceration] (moc 3)
1039. [Dar E.G.O [2059] — nazwa] 가시 올가미
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2059].name
   limit: do 40 znaków
   EN: Barbed Lasso
   PL: Kolczasta Pętla
1040. [Dar E.G.O [2059] — opis] 턴 종료 시, 모든 적에게 현재 속도만큼 [Burst] 위력을 부여.\n\n색욕 완전 공명을 발동하였다면 전투 시작 시, 무작위 적 하나에게 [Burst] 위력 3, [Burst] 횟수 3 부여.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2059].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Turn End: Inflict [Burst] Potency on all enemies equal to their current Speed values.\n\nWhen activating Lust Absolute Resonance, apply 3 [Burst] Potency and +3 [Burst] Count to a random enemy at Combat Start.
   PL: Na koniec tury nakłada na wszystkich wrogów moc efektu [Burst] równą obecnej szybkości.\n\nPrzy pełnym rezonansie Żądzy: na początku walki nakłada na 1 losowego wroga: [Burst] (moc 3), [Burst] (licznik +3).
1041. [Dar E.G.O [2059] — opis skrócony] 현재 속도만큼 [Burst] 위력 부여
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2059].simpleDesc[abilityID=2059].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict [Burst] Potency by Speed
   PL: Nakłada moc efektu [Burst] równą obecnej szybkości
1042. [Dar E.G.O [2059] — opis skrócony] [Burst] 위력 3, [Burst] 횟수 3 부여
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2059].simpleDesc[abilityID=205901].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict 3 [Burst] Potency and +3 [Burst] Count
   PL: Nakłada: [Burst] (moc 3), [Burst] (licznik +3)
1043. [Dar E.G.O [2060] — nazwa] 카르밀라
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2060].name
   limit: do 40 znaków
   EN: Carmilla
   PL: Carmilla
1044. [Dar E.G.O [2060] — opis] 집중 전투 방식이 아닌 전투 스테이지 입장 시, 모든 적에게 최대 체력 20%만큼 고정 피해를 입힘.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2060].desc
   limit: do 130 znaków
   EN: At the start of a non-Focused Encounter, all enemies take fixed damage equal to 20% of their Max HP.
   PL: Po wejściu na etap walki innej niż skupiona zadaje wszystkim wrogom stałe obrażenia równe 20% maks. HP.
1045. [Dar E.G.O [2060] — opis skrócony] 최대 체력 20%만큼 고정 피해
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2060].simpleDesc[abilityID=2060].simpleDesc
   limit: do 120 znaków
   EN: Deal 20% of Max HP as fixed damage
   PL: Stałe obrażenia równe 20% maks. HP

## Dar E.G.O: EGOgift_StoryDungeon-tkt
- plik gry: `EGOgift_StoryDungeon-tkt.json`

1046. [Dar E.G.O [2036] — nazwa] 은빛 시계 케이스
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2036].name
   limit: do 40 znaków
   EN: Silver Watch Case
   PL: Srebrna Koperta Zegarka
1047. [Dar E.G.O [2036] — opis] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬(E.G.O 스킬 제외)로 적에게 피해를 입힐 때, 가하는 피해량 +10%.\n\n해당 스킬로 적에게 이번 턴 동안 처음으로 [VibrationExplosion]을 적용하였다면, 다음 턴에 [Vibration] 횟수 2 부여 (턴 당 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2036].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration], [VibrationExplosion]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst
   EN: When dealing damage to an enemy with Attack Skills(Not counting E.G.O Skills) that inflict [Vibration] Potency, Count, or Unique Tremor, deal +10% damage.\n\nIf the Skill triggered [VibrationExplosion] on the enemy for the first time this turn, inflict +2 [Vibration] Count next turn (once per turn)
   PL: Gdy umiejętność ataku (poza umiejętnościami E.G.O) nakładająca moc lub licznik efektu [Vibration] albo specjalne Drżenie zadaje obrażenia wrogowi: zadawane obrażenia +10%.\n\nJeśli ta umiejętność po raz pierwszy w tej turze zastosowała na wrogu [VibrationExplosion], nakłada na następną turę: [Vibration] (licznik +2) (1 raz na turę).
1048. [Dar E.G.O [2036] — opis skrócony] 가하는 피해량 +10%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2036].simpleDesc[abilityID=2036].simpleDesc
   limit: do 120 znaków
   EN: Deal +10% damage
   PL: Zadawane obrażenia +10%
1049. [Dar E.G.O [2036] — opis skrócony] 다음 턴에 [Vibration] 횟수 2 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2036].simpleDesc[abilityID=20361].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Inflict +2 [Vibration] Count next turn
   PL: Nakłada na następną turę: [Vibration] (licznik +2)
1050. [Dar E.G.O [2037] — nazwa] 빛바랜 시계 케이스
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2037].name
   limit: do 40 znaków
   EN: Faded Watch Case
   PL: Wyblakła Koperta Zegarka
1051. [Dar E.G.O [2037] — opis] 자신보다 속도가 높은 적과 합을 진행할 때, 합 위력 +1.\n\n자신보다 속도가 높은 적에게 피해를 가할 때, 다음 턴에 대상에게 [Vibration] 위력 3, [Vibration] 횟수 2 부여 (턴 당 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2037].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When Clashing with a faster enemy, Clash Power +1.\n\nWhen dealing damage to a faster enemy, inflict 3 [Vibration] Potency and +2 [Vibration] Count next turn. (once per turn)
   PL: W starciu z wrogiem o wyższej szybkości: siła starcia +1.\n\nPrzy zadaniu obrażeń wrogowi o wyższej szybkości nakłada na następną turę na cel: [Vibration] (moc 3, licznik 2) (1 raz na turę).
1052. [Dar E.G.O [2037] — opis skrócony] 합 위력 +1
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2037].simpleDesc[abilityID=2037].simpleDesc
   (powtórzenie elementu 472 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1053. [Dar E.G.O [2037] — opis skrócony] 다음 턴에 [Vibration] 위력 3, [Vibration] 횟수 2 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2037].simpleDesc[abilityID=20371].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Inflict 3 [Vibration] Potency and +2 [Vibration] Count next turn
   PL: Nakłada na następną turę: [Vibration] (moc 3, licznik 2)
1054. [Dar E.G.O [2038] — nazwa] 경고장
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2038].name
   limit: do 40 znaków
   EN: Warning Notice
   PL: List Ostrzegawczy
1055. [Dar E.G.O [2038] — opis] 턴 종료 시, 속도가 제일 빠른 적 1명에게 다음 턴에 [Binding] 1 부여 (환상체일 경우, 부위 하나).\n\n대상이 [Vibration] 또는 특수 진동을 보유한 경우, 효과가 강화되어 [Binding] 2 부여.\n\n아군이 [Binding]을 보유한 대상을 공격할 때, 가하는 피해량 +(5 + [[Binding] 수치x2.5])% (최대 15%).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2038].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [Binding], [Vibration]
   znaczenie tagów: [Binding] = 속박 / Bind; [Vibration] = 진동 / Tremor
   EN: Turn End: Inflict 1 [Binding] to the fastest enemy next turn. (for Abnormalities, a Part)\n\nIf the target has [Vibration] or 'Unique Tremor', inflict 2 [Binding] instead.\n\nWhen an ally attacks targets with [Binding], deal +(5 + (2.5 x [Binding] value)) more damage. (max 15%)
   PL: Na koniec tury nakłada na następną turę na 1 najszybszego wroga: [Binding] 1 (u Anomalii: na 1 część).\n\nJeśli cel ma efekt [Vibration] lub specjalne Drżenie, efekt jest wzmocniony: [Binding] 2.\n\nGdy sojusznik atakuje cel z efektem [Binding], zadawane obrażenia +(5 + [wartość efektu [Binding] x 2,5])% (maks. 15%).
1056. [Dar E.G.O [2038] — opis skrócony] 다음 턴에 [Binding] 1 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2038].simpleDesc[abilityID=2038].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Apply 1 [Binding] next turn
   PL: Nakłada na następną turę: [Binding] 1
1057. [Dar E.G.O [2038] — opis skrócony] 가하는 피해량 +(5 + [[Binding] 수치x2.5])%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2038].simpleDesc[abilityID=20381].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding]
   znaczenie tagów: [Binding] = 속박 / Bind
   EN: Deal +(5 + (2.5 x [Binding] value)) more damage
   PL: Zadawane obrażenia +(5 + [wartość efektu [Binding] x 2,5])%
1058. [Dar E.G.O [2039] — nazwa] 에칭 시계침
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2039].name
   limit: do 40 znaków
   EN: Etched Clock Hands
   PL: Grawerowana Wskazówka
1059. [Dar E.G.O [2039] — opis] 웨이브 첫 턴 시작 시, 속도가 제일 낮은 적 3명에게 (9-현재 속도)만큼 [Vibration] 위력 부여 (최소 3).\n\n턴 시작 시 [Vibration] 또는 특수 진동을 12 이상 보유한 적을 대상으로 가하는 피해량 +10%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2039].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: First Turn Start of a wave: inflict (9 - current Speed) [Vibration] Potency to 3 enemies with the slowest Speed. (min. 3)\n\nDeal +10% damage against targets with 12+ [Vibration] or 'Unique Tremor' at Turn Start.
   PL: Na początku pierwszej tury fali nakłada na 3 najwolniejszych wrogów moc efektu [Vibration] równą (9 - ich obecna szybkość) (min. 3).\n\nNa początku tury: obrażenia zadawane wrogom mającym co najmniej 12 efektu [Vibration] lub specjalnego Drżenia +10%.
1060. [Dar E.G.O [2039] — opis skrócony] (9-현재 속도)만큼 [Vibration] 위력 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2039].simpleDesc[abilityID=2039].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Inflict (9 - current Speed) [Vibration] Potency
   PL: Nakłada moc efektu [Vibration] równą (9 - obecna szybkość)
1061. [Dar E.G.O [2039] — opis skrócony] 가하는 피해량 +10%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2039].simpleDesc[abilityID=20391].simpleDesc
   limit: do 120 znaków
   EN: Deal +10% damage
   PL: Zadawane obrażenia +10%.
1062. [Dar E.G.O [2040] — nazwa] 녹슨 시계침
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2040].name
   limit: do 40 znaków
   EN: Rusted Clock Hands
   PL: Zardzewiała Wskazówka
1063. [Dar E.G.O [2040] — opis] 웨이브 첫 턴 시작 시, 속도가 제일 높은 적 1명에게 (9-현재 속도)만큼 [Vibration] 위력(최소 3)과 그 수치의 절반만큼 [Vibration] 횟수를 부여(올림하여 처리, 환상체일 경우 부위 하나).\n\n턴 시작 시 [Vibration] 또는 특수 진동을 12 이상 보유한 적에게 받는 피해량 -10%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2040].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: First Turn Start of a wave: inflict (9 - current Speed) [Vibration] Potency (min. 3) and (9 - current Speed)/2 [Vibration] Count to 1 enemy with the fastest Speed. (rounded up; for Abnormalities, a Part)\n\nTake -10% damage from targets with 12+ [Vibration] or 'Unique Tremor' at Turn Start.
   PL: Na początku pierwszej tury fali nakłada na 1 najszybszego wroga moc efektu [Vibration] równą (9 - jego obecna szybkość) (min. 3) oraz [Vibration] z licznikiem równym połowie tej wartości (z zaokrągleniem w górę; u Anomalii: na 1 część).\n\nNa początku tury: obrażenia otrzymywane od wrogów mających co najmniej 12 efektu [Vibration] lub specjalnego Drżenia -10%.
1064. [Dar E.G.O [2040] — opis skrócony] (9-현재 속도)만큼 [Vibration] 위력과 그 수치의 절반만큼 [Vibration] 횟수 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2040].simpleDesc[abilityID=2040].simpleDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Inflict (9 - current Speed) [Vibration] Potency (min. 3) and (9 - current Speed)/2 [Vibration] Count
   PL: Nakłada moc efektu [Vibration] równą (9 - obecna szybkość) i licznik efektu [Vibration] równy połowie tej wartości
1065. [Dar E.G.O [2040] — opis skrócony] 받는 피해량 -10%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2040].simpleDesc[abilityID=20401].simpleDesc
   limit: do 120 znaków
   EN: Damage Taken -10%.
   PL: Otrzymywane obrażenia -10%.
1066. [Dar E.G.O [2041] — nazwa] 낙수의 잔
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2041].name
   limit: do 40 znaków
   EN: Chalice of Trickle-down
   PL: Kielich Skapywania
1067. [Dar E.G.O [2041] — opis] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬(E.G.O 스킬 제외)을 보유한 아군이 적과 합하여 승리 시, [Vibration] 위력 2, [Vibration] 횟수 2 부여 (턴 당 2회).\n\n유로지비 소속 인격일 경우 효과가 강화되어, [Vibration] 위력 3, [Vibration] 횟수 3 부여 (턴 당 3회)\n\n해당 인격이 자신보다 공격 레벨이 높은 적과 합 진행 시 합 위력 +2, 합하여 승리 시 가하는 피해량 +20%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2041].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: When an ally with Attack Skills(Not E.G.O Skills) that inflict [Vibration] Potency, Count, or 'Unique Tremor' wins a Clash, inflict 2 [Vibration] Potency and +2 [Vibration] Count. (2 times per turn)\n\nYurodivy Identities: inflict 3 [Vibration] Potency and +3 [Vibration] Count instead (3 times per turn)\n\nIf the affected Identity Clashes against targets with higher Offense Levels, Clash Power +2; deal +20% damage when attacking after winning the Clash.
   PL: Gdy sojusznik z umiejętnością ataku (poza umiejętnościami E.G.O) nakładającą moc lub licznik efektu [Vibration] albo specjalne Drżenie wygrywa starcie z wrogiem, nakłada: [Vibration] (moc 2, licznik 2) (2 razy na turę).\n\nDla Tożsamości należących do Jurodiwych efekt jest wzmocniony: [Vibration] (moc 3, licznik 3) (3 razy na turę)\n\nW starciu z wrogiem o wyższym poziomie ataku ta Tożsamość zyskuje siłę starcia +2, a po wygranym starciu zadawane obrażenia +20%.
1068. [Dar E.G.O [2041] — opis skrócony] [Vibration] 위력 2, [Vibration] 횟수 2 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2041].simpleDesc[abilityID=2041].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Inflict 2 [Vibration] Potency and +2 [Vibration] Count
   PL: Nakłada: [Vibration] (moc 2, licznik 2)
1069. [Dar E.G.O [2041] — opis skrócony] [Vibration] 위력 3, [Vibration] 횟수 3 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2041].simpleDesc[abilityID=20411].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Inflict 3 [Vibration] Potency and +3 [Vibration] Count
   PL: Nakłada: [Vibration] (moc 3, licznik 3)
1070. [Dar E.G.O [2041] — opis skrócony] 합 위력+2, 가하는 피해량 +20%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2041].simpleDesc[abilityID=20412].simpleDesc
   limit: do 120 znaków
   EN: Clash Power +2, deal +20% damage
   PL: Siła starcia +2, zadawane obrażenia +20%
1071. [Dar E.G.O [2042] — nazwa] 선불 시간 영수증
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2042].name
   limit: do 40 znaków
   EN: Prepaid Time Receipt
   PL: Kwit za przedpłacony czas
1072. [Dar E.G.O [2042] — opis] 자신보다 속도가 2 이상 높은 적에게 가하는 피해량 +(5 + 속도 차이x2.5)% (최대 15%).\n\n턴 종료 시 이번 턴 동안 자신보다 속도가 2 이상 높은 적에게 공격 스킬(E.G.O 스킬 제외)을 사용하여 한 번이라도 피해를 입혔다면, 다음 턴에 대상에게 [Binding] 2, [ResultReduction] 1을 부여 (턴 당 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2042].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [Binding], [ResultReduction]
   znaczenie tagów: [Binding] = 속박 / Bind; [ResultReduction] = 위력 감소 / Power Down
   EN: Deal +(5 + (2.5 x Speed difference))% damage against faster enemies with 2+ Speed difference. (max 15%)\n\nTurn End: If an ally dealt damage with an Attack Skill (Not counting E.G.O Skills) this turn against faster enemies with 2+ Speed difference, inflict 2 [Binding] and 1 [ResultReduction] to the enemy next turn. (once per turn)
   PL: Obrażenia zadawane wrogom o szybkości wyższej o co najmniej 2: +(5 + różnica szybkości x 2,5)% (maks. 15%).\n\nNa koniec tury, jeśli w tej turze umiejętność ataku (poza umiejętnościami E.G.O) choć raz zadała obrażenia wrogowi o szybkości wyższej o co najmniej 2, nakłada na cel na następną turę: [Binding] 2, [ResultReduction] 1 (1 raz na turę).
1073. [Dar E.G.O [2042] — opis skrócony] 가하는 피해량 +(5 + 속도 차이x2.5)%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2042].simpleDesc[abilityID=2042].simpleDesc
   limit: do 120 znaków
   EN: Deal +(5 + (2.5 x Speed difference))% damage against
   PL: Zadawane obrażenia +(5 + różnica szybkości x 2,5)%
1074. [Dar E.G.O [2042] — opis skrócony] 다음 턴에 [Binding] 2, [ResultReduction] 1을 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2042].simpleDesc[abilityID=20421].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Binding], [ResultReduction]
   znaczenie tagów: [Binding] = 속박 / Bind; [ResultReduction] = 위력 감소 / Power Down
   EN: Inflict 2 [Binding] and 1 [ResultReduction] to the enemy next turn
   PL: Nakłada na następną turę: [Binding] 2, [ResultReduction] 1
1075. [Dar E.G.O [2043] — nazwa] 회중시계 : 타입 L
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2043].name
   limit: do 40 znaków
   EN: Pocket Watch : Type L
   PL: Zegarek kieszonkowy: typ L
1076. [Dar E.G.O [2043] — opis] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 공격 스킬(E.G.O 스킬 포함)을 사용하여 적을 [Switch_Vibration]할 경우, 변환되는 [Vibration] 위력과 [Vibration] 횟수 값이 1.5배로 적용(다른 유형으로 변환되는 경우에만 적용)되고 다음 턴에 [DefenseDown] 5를 부여 (턴 당 1회).\n\n턴 시작 시, 속도가 제일 낮은 적 3명에게 (12-현재 속도)만큼 [Vibration] 위력 부여 (최소 6, 웨이브 당 최대 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2043].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration], [Switch_Vibration], [DefenseDown]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [Switch_Vibration] = 진폭 변환 / Amplitude Conversion; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' triggers [Switch_Vibration] on an enemy with Attack Skills(Including E.G.O Skills): multiply the [Vibration] Potency and Count by 1.5(only when actually Converting them into different 'Tremor' types) and inflict 5 [DefenseDown] next turn. (once per turn)\n\nTurn Start: inflict (12 - current Speed) [Vibration] Potency (min. 6) to 3 enemies with the slowest Speed. (once per wave)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie, działa przez całą walkę (bez umiejętności E.G.O i rezerwowych)\n\nUmiejętność 3 sojuszników nakładających moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie: moc monety +2, obrażenia +25%.\n\nGdy sojusznik nakładających moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie umiejętnością ataku (także E.G.O) wywołuje na wrogu: [Switch_Vibration], przekształcane moc i licznik efektu [Vibration] są mnożone razy 1,5 (tylko przy zmianie na inny rodzaj) i nakłada na następną turę: [DefenseDown] 5 (1 raz na turę).\n\nNa początku tury nakłada na 3 najwolniejszych wrogów moc efektu [Vibration] równą (12 - obecna szybkość) (min. 6, maks. 1 raz na falę).
1077. [Dar E.G.O [2043] — opis skrócony] 스킬 3의 코인 위력 +2, 피해량 +25%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2043].simpleDesc[abilityID=2043].simpleDesc
   limit: do 120 znaków
   EN: Skill 3 gains Coin Power +2 and deals +25% damage
   PL: Umiejętność 3: moc monety +2, obrażenia +25%
1078. [Dar E.G.O [2043] — opis skrócony] 변환되는 [Vibration] 위력과 [Vibration] 횟수 값이 1.5배로 적용
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2043].simpleDesc[abilityID=20431].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Multiply [Vibration] Potency and Count by 1.5 when triggering Amplitude Conversion
   PL: Przenoszone wartości mocy i licznika efektu [Vibration] są mnożone razy 1,5
1079. [Dar E.G.O [2043] — opis skrócony] (12-현재 속도)만큼 [Vibration] 위력 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2043].simpleDesc[abilityID=20432].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Inflict (12 - current Speed) [Vibration] Potency
   PL: Nakłada moc efektu [Vibration] równą (12 - obecna szybkość)
1080. [Dar E.G.O [2044] — nazwa] 회중시계 : 타입 E
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2044].name
   limit: do 40 znaków
   EN: Pocket Watch : Type E
   PL: Zegarek kieszonkowy: typ E
1081. [Dar E.G.O [2044] — opis] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 자신보다 속도가 2 이상 느린 적에게 피해를 입힐 때 가하는 피해량 +(대상이 보유한 [Vibration] 위력, 최대 25)%, 피해를 입힐 때마다 [DefenseDown] 2 부여 (최대 6).\n\n턴 시작 시, 속도가 제일 높은 적 1명에게 (12-현재 속도)만큼 [Vibration] 위력(최소 6)과 그 수치의 절반만큼 [Vibration] 횟수를 부여(올림하여 처리, 환상체일 경우 부위 하나, 웨이브 당 최대 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2044].desc
   limit: do 1010 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration], [DefenseDown]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' deals damage to a slower enemy with 2+ Speed difference between them: deal +([Vibration] Potency on target, max 25)% damage and inflict 2 [DefenseDown] every time the ally deals damage (max 6)\n\nTurn Start: inflict (12 - current Speed) [Vibration] Potency (min. 6) and (12 - current Speed)/2 [Vibration] Count to 1 enemy with the fastest Speed. (rounded up; for Abnormalities, a Part; once per wave)
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie, działa przez całą walkę (bez umiejętności E.G.O i rezerwowych)\n\nUmiejętność 3 sojuszników nakładających moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie: moc monety +2, obrażenia +25%.\n\nGdy sojusznik nakładających moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie zadaje obrażenia wrogowi wolniejszemu o co najmniej 2, zadawane obrażenia +(moc efektu [Vibration] celu, maks. 25)%, a przy każdym zadaniu obrażeń nakłada: [DefenseDown] 2 (maks. 6).\n\nNa początku tury nakłada na 1 najszybszego wroga moc efektu [Vibration] równą (12 - obecna szybkość) (min. 6) oraz [Vibration] z licznikiem równym połowie tej wartości (z zaokrągleniem w górę; u Anomalii: na 1 część, maks. 1 raz na falę).
1082. [Dar E.G.O [2044] — opis skrócony] 스킬 3의 코인 위력 +2, 피해량 +25%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2044].simpleDesc[abilityID=2044].simpleDesc
   (powtórzenie elementu 1077 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1083. [Dar E.G.O [2044] — opis skrócony] 가하는 피해량 +(대상이 보유한 [Vibration] 위력)%, 피해를 입힐 때마다 [DefenseDown] 2 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2044].simpleDesc[abilityID=20441].simpleDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Vibration], [DefenseDown]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Deal +([Vibration] Potency on target)% damage; inflict 2 [DefenseDown] every time the ally deals damage
   PL: Zadawane obrażenia +(moc efektu [Vibration] celu)%, przy każdym zadaniu obrażeń nakłada: [DefenseDown] 2
1084. [Dar E.G.O [2044] — opis skrócony] (12-현재 속도)만큼 [Vibration] 위력과 그 수치의 절반만큼 [Vibration] 횟수 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2044].simpleDesc[abilityID=20442].simpleDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Inflict (12 - current Speed) [Vibration] Potency (min. 3) and (9 - current Speed)/2 [Vibration] Count
   PL: Nakłada moc efektu [Vibration] równą (12 - obecna szybkość) i licznik efektu [Vibration] równy połowie tej wartości
1085. [Dar E.G.O [2045] — nazwa] 회중시계 : 타입 Y
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2045].name
   limit: do 40 znaków
   EN: Pocket Watch : Type Y
   PL: Zegarek kieszonkowy: typ Y
1086. [Dar E.G.O [2045] — opis] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n유로지비 소속 인격일 경우 효과가 강화되어 스킬 3의 코인 위력 +2, 피해량 +(25 + 대상이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합, 최대 100)%.\n\n유로지비 소속 인격이 턴 시작 시, 자신의 [Vibration] 횟수 3 증가.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2045].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nYurodivy Identities: Skill 3 gains Coin Power +2 and deal +(25 + (sum of [Vibration] Potency and Count on target))% damage. (max 100%)\n\nYurodivy Identities: gain +3 [Vibration] Count at Turn Start.
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie, działa przez całą walkę (bez umiejętności E.G.O i rezerwowych)\n\nUmiejętność 3 sojuszników nakładających moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie: moc monety +2, obrażenia +25%.\n\nU Tożsamości Jurodiwych efekt jest wzmocniony: Umiejętność 3: moc monety +2, obrażenia +(25 + suma mocy i licznika efektu [Vibration] celu, maks. 100)%.\n\nNa początku tury [Vibration] Tożsamości Jurodiwych: licznik +3.
1087. [Dar E.G.O [2045] — opis skrócony] 스킬 3의 코인 위력 +2, 피해량 +25%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2045].simpleDesc[abilityID=2045].simpleDesc
   (powtórzenie elementu 1077 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1088. [Dar E.G.O [2045] — opis skrócony] 스킬 3의 코인 위력 +2, 피해량 +(25 + 대상이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합)%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2045].simpleDesc[abilityID=20451].simpleDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Skill 3 gains Coin Power +2 and deal +(25 + (sum of [Vibration] Potency and Count on target))% damage.
   PL: Moc monety Umiejętności 3 +2, obrażenia +(25 + suma mocy i licznika efektu [Vibration] celu)%
1089. [Dar E.G.O [2045] — opis skrócony] [Vibration] 횟수 3 증가
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2045].simpleDesc[abilityID=20452].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Gain +3 [Vibration] Count
   PL: [Vibration] (licznik +3)
1090. [Dar E.G.O [2046] — nazwa] 회중시계 : 타입 P
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2046].name
   limit: do 40 znaków
   EN: Pocket Watch : Type P
   PL: Zegarek kieszonkowy: typ P
1091. [Dar E.G.O [2046] — opis] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 합을 진행할 때, 자신보다 속도가 2 이상 높은 적과 진행할 경우 합 위력 +2, 가하는 피해량 +(대상이 보유한 [Vibration] 위력, 최대 50)%.\n\n 턴 시작 시, 속도가 제일 느린 아군 셋이 속도가 느린 순으로 [AttackUp] 5, [AttackUp] 3, [AttackUp] 2를 얻음.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2046].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration], [AttackUp]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' Clashes against a faster enemy with 2+ Speed difference: Clash Power +2 and deal +([Vibration] Potency on target)% damage. (max 50%)\n\nTurn Start: from slowest to fastest, the 3 slowest allies gain 5 [AttackUp], 3 [AttackUp], and 2 [AttackUp] respectively.
   PL: Na początku tury: jeśli co najmniej 5 Tożsamości ma umiejętności ataku nakładające moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie, działa przez całą walkę (bez umiejętności E.G.O i rezerwowych)\n\nUmiejętność 3 sojuszników nakładających moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie: moc monety +2, obrażenia +25%.\n\nGdy sojusznik nakładających moc efektu [Vibration], licznik efektu [Vibration] lub specjalne Drżenie toczy starcie z wrogiem szybszym o co najmniej 2: siła starcia +2, zadawane obrażenia +(moc efektu [Vibration] celu, maks. 50)%.\n\n Na początku tury 3 najwolniejszych sojuszników, od najwolniejszego, zyskuje: [AttackUp] 5, [AttackUp] 3, [AttackUp] 2.
1092. [Dar E.G.O [2046] — opis skrócony] 스킬 3의 코인 위력 +2, 피해량 +25%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2046].simpleDesc[abilityID=2046].simpleDesc
   (powtórzenie elementu 1077 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1093. [Dar E.G.O [2046] — opis skrócony] 합 위력 +2, 가하는 피해량 +(대상이 보유한 [Vibration] 위력)%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2046].simpleDesc[abilityID=20461].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vibration]
   znaczenie tagów: [Vibration] = 진동 / Tremor
   EN: Clash Power +2 and deal +([Vibration] Potency on target)% damage
   PL: Siła starcia +2, zadawane obrażenia +(moc efektu [Vibration] celu)%
1094. [Dar E.G.O [2046] — opis skrócony] [AttackUp] 얻음
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2046].simpleDesc[abilityID=20462].simpleDesc
   (powtórzenie elementu 937 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
