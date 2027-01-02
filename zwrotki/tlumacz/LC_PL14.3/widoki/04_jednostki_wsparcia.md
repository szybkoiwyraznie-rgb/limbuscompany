# Sojusznicze jednostki wsparcia w bitwach (Assist) — Limbus Company

Postacie niezależne walczące po stronie gracza wraz z ich umiejętnościami i pasywkami.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Jednostka wsparcia: Passives_Assist-Cultivation
- plik gry: `Passives_Assist-Cultivation.json`

1. [Jednostka wsparcia [940000511] — opis] 턴 시작 시 싱클레어 수감자가 전투에 참여 중이면, 자신과 싱클레어가 [AttackUp] 3 , [DefenseUp] 3 얻음 (대기 인원 제외)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000511].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: [AttackUp], [DefenseUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up
   EN: Turn Start: if Sinner Sinclair is participating in this battle, this unit and Sinclair both gain 3 [AttackUp] and 3 [DefenseUp] (does not count if he is a Backup Unit)
   PL: Jeśli na początku tury Grzesznik Sinclair bierze udział w walce, ta jednostka i Sinclair zyskują: [AttackUp] 3, [DefenseUp] 3 (bez rezerwy)

## Jednostka wsparcia: Passives_Assist
- plik gry: `Passives_Assist.json`

2. [Jednostka wsparcia [40000101] — opis] 자신의 공격 스킬로 대상 처치 시 대상이 가지고 있던, [Burst]만큼 [Breath]을 얻음 (최대 5) (턴당 2회)
   źródło: Passives_Assist.json :: dataList[id=40000101].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: [Burst], [Breath]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: On Kill with this unit's Attack Skill, gain [Breath] equal to [Burst] on the target (max 5; 2 times per turn)
   PL: Po zabiciu celu własną umiejętnością ataku zyskuje [Breath] o wartości posiadanego przez niego efektu [Burst] (maks. 5) (2 razy na turę)
3. [Jednostka wsparcia [40000102] — opis] 부여하는 [Burst] 위력과 [Burst] 횟수 +1 (턴 당 2 회)\n공격 대상보다 공격 레벨이 높을 경우, 합 위력 +1
   źródło: Passives_Assist.json :: dataList[id=40000102].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Inflict +1 more [Burst] Potency and [Burst] Count (2 times per turn)\nIf this unit's Offense Level is higher than the target's, Clash Power +1
   PL: Nakładana moc i licznik [Burst] +1 (2 razy na turę)\nJeśli Poziom Ataku jest wyższy niż celu ataku: siła starcia +1

## Umiejętności jednostek wsparcia — Skills_Assist-Cultivation
- plik gry: `Skills_Assist-Cultivation.json`

4. [Umiejętność sojusznika [40000502] (ulepszenie 1) — opis] 속도에 상관없이 공격 대상을 자신으로 변경할 수 있음\n[WhenUse] [Breath] 3당, 코인 위력 +1 (최대 3)\n[WhenUse] 대상의 부정적인 효과 1개당, 기본 위력 +3 (최대 9)\n[WhenUse] 다음 턴에 [Agility] 5 얻음 (턴 당 1회)\n[WhenUse] [Breath] 10 얻음,[Breath] 횟수 2 증가
   źródło: Skills_Assist-Cultivation.json :: dataList[id=40000502].levelList[level=1].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Agility]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Agility] = 신속 / Haste
   EN: Can draw any attack to this unit regardless of Speed\n[WhenUse] Coin Power +1 for every 3 [Breath] (max 3)\n[WhenUse] Base Power +3 for every type of negative effect on target (max 9)\n[WhenUse] Gain 5 [Agility] next turn (once per turn)\n[WhenUse] Gain 10 [Breath] and +2 [Breath] Count
   PL: Może zmienić cel ataku na siebie niezależnie od szybkości\n[WhenUse] Moc monety +1 za każde 3 punkty efektu [Breath] (maks. 3)\n[WhenUse] Moc bazowa +3 za każdy negatywny efekt celu (maks. 9)\n[WhenUse] Zyskuje na następną turę: [Agility] 5 (1 raz na turę)\n[WhenUse] Zyskuje: [Breath] 10 (licznik +2)

## Umiejętności jednostek wsparcia — Skills_Assist
- plik gry: `Skills_Assist.json`

5. [Umiejętność sojusznika [40000101] (ulepszenia 4–5) — moneta 2, efekt 3 — opis] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Assist.json :: dataList[id=40000101].levelList[level=4].coinlist[#1].coindescs[#2].desc ; dataList[id=40000101].levelList[level=5].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Binding]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Binding] = 속박 / Bind
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Binding] 3
