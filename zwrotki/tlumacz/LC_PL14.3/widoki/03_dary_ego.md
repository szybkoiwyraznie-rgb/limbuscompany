# Dary E.G.O (E.G.O Gifts) — Lochy Fabularne i Lochy Lustra — Limbus Company

Nazwy, pełne opisy i skrócone opisy wszystkich Darów E.G.O oraz kategorii i warunków ich odblokowania.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Dar E.G.O: EGOgift_MirrorDungeon_8
- plik gry: `EGOgift_MirrorDungeon_8.json`

1. [Dar E.G.O [9303] — nazwa] 역린: 매화첨
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].name
   limit: do 50 znaków
   EN: Inverted Scale: Flower-burying Wedge
   PL: Odwrócona Łuska: Klin Grzebiący Kwiaty
2. [Dar E.G.O [9303] — opis] [편성 순서 1번 인격 전용 효과]\n스테이지 첫 시작시, [YesDragonGift] 1 얻음\n\n해당 인격의 잃은 체력 비율만큼 가하는 <noparse>피해량 증가</noparse>\n(잃은 체력 비율 1%당 피해량 1%)\n\n해당 인격이 이번 턴에 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제하고 최대 체력의 50%만큼 보호막을 얻음 (전투당 1회, 강제 흐트러짐 제외)\n- 해당 효과로 얻은 보호막은 턴 종료시에도 사라지지 않음\n- 해당 효과 발동시 [YesDragonGift] 소멸\n\n대상이 홍원 군주 홍루이면, 턴 시작 시 해당 대상에게 [YesDragonHostility] 1 부여 (턴당 1회)\n\n[YesDragonHostility]을 보유한 인격이 적에게 피격 시, [YesDragonHostility] 소멸 후 해당 턴 동안 모든 아군 스킬의 최종 위력 +2, 가하는 피해량 +20%
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].desc
   limit: do 1010 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [YesDragonGift], [YesDragonHostility]
   znaczenie tagów: [YesDragonGift] = 매화첨 / Flower-burying Wedge; [YesDragonHostility] = 역린 / Inverted Scale
   EN: [Effects apply only to #1 Deployed Identity]\nEncounter Start: Gain 1 [YesDragonGift]\n\nDeal +1% damage for every 1% missing HP on self\n\nWhen this Identity takes damage that brings its HP down to 0, the damage does not reduce its HP below 1 for the turn, it recovers from Staggers due to damage, and gains Shield equal to 50% of its max HP (once per Encounter; excluding forced Staggers)\n- Shield gained from this effect does not expire at Turn End\n- When this effect activates, [YesDragonGift] expires\n\nTurn Start: If the affected Identity is The Lord of Hongyuan Hong Lu, apply 1 [YesDragonHostility] (once per turn)\n\nWhen an Identity that has [YesDragonHostility] is hit by an enemy, [YesDragonHostility] expires; then, all ally Skills gain Final Power +2 and deal +20% damage for the rest of the turn
   PL: [Efekt tylko dla Tożsamości z 1. pozycji składu]\nNa pierwszym początku etapu zyskuje: [YesDragonGift] 1\n\n<noparse>Wzrost obrażeń</noparse> zadawanych przez tę Tożsamość o utracony procent HP\n(1% obrażeń za każdy 1% utraconego HP)\n\nGdy ta Tożsamość otrzyma w tej turze obrażenia sprowadzające HP do 0, przez tę turę jej HP nie spada poniżej 1, znosi przełamanie od obrażeń i zyskuje Tarczę równą 50% maks. HP (1 raz na walkę, z wyłączeniem wymuszonego przełamania)\n- Tarcza z tego efektu nie znika na koniec tury\n- Po zadziałaniu efektu [YesDragonGift] znika\n\nJeśli to Hong Lu (Władca Hongyuan), na początku tury nakłada na niego: [YesDragonHostility] 1 (1 raz na turę)\n\nGdy Tożsamość z efektem [YesDragonHostility] przyjmie cios od wroga, [YesDragonHostility] znika, a przez tę turę moc końcowa wszystkich umiejętności sojuszników +2, a zadawane obrażenia +20%
3. [Dar E.G.O [9303] — opis skrócony] [YesDragonGift] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].simpleDesc[abilityID=9303].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [YesDragonGift]
   znaczenie tagów: [YesDragonGift] = 매화첨 / Flower-burying Wedge
   EN: Gain [YesDragonGift]
   PL: Zyskuje: [YesDragonGift]
4. [Dar E.G.O [9303] — opis skrócony] 잃은 체력 비율만큼 <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].simpleDesc[abilityID=93031].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Deal more damage based on missing HP on self
   PL: <noparse>Wzrost obrażeń</noparse> o utracony procent HP
5. [Dar E.G.O [9303] — opis skrócony] 체력이 1 미만으로 감소하지 않고 보호막 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].simpleDesc[abilityID=93032].simpleDesc
   limit: do 120 znaków
   EN: HP does not drop below 1; gain Shield
   PL: HP nie spada poniżej 1, zyskuje Tarczę
6. [Dar E.G.O [9303] — opis skrócony] 홍원 군주 홍루에게 [YesDragonHostility] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].simpleDesc[abilityID=93033].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [YesDragonHostility]
   znaczenie tagów: [YesDragonHostility] = 역린 / Inverted Scale
   EN: The Lord of Hongyuan Hong Lu gains [YesDragonHostility]
   PL: Nakłada na Władcę Hongyuan Hong Lu: [YesDragonHostility]
7. [Dar E.G.O [9303] — opis skrócony] 모든 아군 스킬의 최종 위력, <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].simpleDesc[abilityID=93034].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: All allied Skills gain Final Power and deal more damage
   PL: Rośnie moc końcowa i <noparse>obrażenia</noparse> umiejętności wszystkich sojuszników
8. [Dar E.G.O [9304] — nazwa] 아동용 가위
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9304].name
   limit: do 40 znaków
   EN: Safety Scissors
   PL: Nożyczki dla dzieci
9. [Dar E.G.O [9304] — opis] 턴 시작시 편성 순서가 가장 빠른 아군이 합 진행 중 코인이 파괴되면, 파괴된 코인 1개당 해당 스킬의 합 위력 +2 (최대 10)\n\n턴 시작시 편성 순서가 가장 빠른 아군의 파괴된 파괴 불가 코인 공격 시작시 최종 위력 +2, 피해량 +50%
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9304].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When the ally with the earliest Deployment Order at Turn Start cracks its Coin in a Clash, the Skill gains Clash Power +2 for every broken Coin (max 10)\n\nThe ally with the earliest Deployment Order at Turn Start: At Cracked Unbreakable Coin Attack Start, Final Power +2 and deal +50% damage
   PL: Gdy sojusznikowi najwcześniejszemu w składzie na początku tury niszczone są monety w starciu, siła starcia tej umiejętności +2 za każdą zniszczoną monetę (maks. 10)\n\nNa początku ataku zniszczoną Niezniszczalną Monetą sojusznika najwcześniejszego w składzie na początku tury moc końcowa +2, obrażenia +50%
10. [Dar E.G.O [9304] — opis skrócony] 파괴된 코인 수만큼 <noparse>합 위력 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9304].simpleDesc[abilityID=9304].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Gain Clash Power based on broken Coins
   PL: <noparse>Wzrost siły starcia</noparse> o liczbę zniszczonych monet
11. [Dar E.G.O [9304] — opis skrócony] 파괴된 파괴 불가 코인 최종 위력, <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9304].simpleDesc[abilityID=93041].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Cracked Unbreakable Coins gain Final Power and deal more damage
   PL: Zniszczona Niezniszczalna Moneta: rośnie moc końcowa i <noparse>obrażenia</noparse>
12. [Dar E.G.O [9305] — nazwa] 비어있는 검좌대
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].name
   limit: do 40 znaków
   EN: Unladen Katanakake
   PL: Pusty stojak na miecz
13. [Dar E.G.O [9305] — opis] 턴 시작시, 거미집 소속 인격이 5인 이상일 때 발동 (편성 인원을 기준으로 함).\n\n아군이 가하는 참격 피해량 +20%\n\n거미집 소속일 경우\n- 스킬 1의 합 위력 +1\n- 스킬 2의 기본 위력 +1\n- 스킬 3의 코인 위력 +(3/코인수) (최소 1, 소수점 버림)\n\n[거미집 제자 전용 효과]\n자신과 같은 손가락의 아비가 편성 되어 있을 경우, 스킬 3의 최종 위력 +2, 피해량 +20% (사망한 인원 포함, E.G.O 스킬 제외)\n\n[거미집 아비 전용 효과]\n자신과 같은 손가락의 제자가 편성 되어 있을 경우, 스킬 3의 피해량 +40% (사망한 인원 포함, E.G.O 스킬 제외)\n\n[거미집의 검 료슈 전용 효과]\n생존한 아군이 없으면, 스킬 피해량 +40%\n‘공간참 - 잔 [空間斬 - 殘]’의 마지막 코인 적중 시, 최종 피해량의 40%만큼 참격 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].desc
   limit: do 1200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Activates when there are 5 or more "The House of Spiders" Identities (counts all Identities in the Team)\n\nAllies deal +20% Slash damage\n\n"The House of Spiders" units:\n- Skill 1 Clash Power +1\n- Skill 2 Base Power +1\n- Skill 3 Coin Power +(3 / # of Coins) (min 1, rounded down)\n\n[The House of Spiders: Apprentice exclusive effects]\nWhen an Apprentice's Nursefather is in the Team: Skill 3 gains Final Power +2 and deals +20% damage (activates even when the Nursefather is defeated; excluding E.G.O Skills)\n\n[The House of Spiders: Nursefather exclusive effects]\nWhen a Nursefather's Apprentice is in the Team: Skill 3 deals +40% damage (activates even when the Apprentice is defeated; excluding E.G.O Skills)\n\n[Blade of the House of Spiders Ryōshū exclusive effects]\nIf there are no surviving allies, Skills deal +40% damage\nOn final Coin Hit using Rend Space - Echoshear [空間斬 - 殘], deal Slash damage equal to 40% of the Coin's final damage
   PL: Aktywuje się na początku tury, gdy jest co najmniej 5 Tożsamości Domu Pająków (liczy się skład).\n\nObrażenia od Cięcia zadawane przez sojuszników +20%\n\nTożsamości Domu Pająków:\n- Siła starcia umiejętności 1 +1\n- Moc bazowa umiejętności 2 +1\n- Moc monety umiejętności 3 +(3/liczba monet) (min. 1, z zaokrągleniem w dół)\n\n[Efekt tylko dla uczniów Domu Pająków]\nJeśli w składzie jest Ojciec tego samego Palca: moc końcowa umiejętności 3 +2, obrażenia +20% (liczą się też polegli, bez umiejętności E.G.O)\n\n[Efekt tylko dla Ojców Domu Pająków]\nJeśli w składzie jest uczeń tego samego Palca: obrażenia umiejętności 3 +40% (liczą się też polegli, bez umiejętności E.G.O)\n\n[Efekt tylko dla Ryōshū (Ostrze Domu Pająków)]\nBez żyjących sojuszników: obrażenia umiejętności +40%\nPo trafieniu ostatnią monetą ‘Cięcia przestrzeni - Echo’ zadaje obrażenia od Cięcia równe 40% końcowych obrażeń
14. [Dar E.G.O [9305] — opis skrócony] 아군 <noparse>참격 피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=9305].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Allies deal more Slash damage
   PL: <noparse>Wzrost obrażeń od Cięcia</noparse> sojuszników
15. [Dar E.G.O [9305] — opis skrócony] 스킬 1, 2, 3의 <noparse>위력 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=93051].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Skills 1, 2, and 3 gain Power
   PL: <noparse>Wzrost mocy</noparse> umiejętności 1, 2, 3
16. [Dar E.G.O [9305] — opis skrócony] 스킬 3 최종 위력, <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=93055].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Skill 3 gains Final Power and deals more damage
   PL: Umiejętność 3: rośnie moc końcowa i <noparse>obrażenia</noparse>
17. [Dar E.G.O [9305] — opis skrócony] 스킬 3 <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=93052].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Skill 3 deals more damage
   PL: <noparse>Wzrost obrażeń</noparse> umiejętności 3
18. [Dar E.G.O [9305] — opis skrócony] 스킬 <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=93053].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Skills deal more damage
   PL: <noparse>Wzrost obrażeń</noparse> umiejętności
19. [Dar E.G.O [9305] — opis skrócony] 최종 피해량에 비례해 참격 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=93054].simpleDesc
   limit: do 120 znaków
   EN: Deal Slash damage based on final damage
   PL: Obrażenia od Cięcia zależne od końcowych obrażeń
20. [Dar E.G.O [9306] — nazwa] 순환식무작위보상장치
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9306].name
   limit: do 50 znaków
   EN: RandomizedCyclicalRewardApparatus
   PL: Cykliczny mechanizm losowych nagród
21. [Dar E.G.O [9306] — opis] 턴 시작시 (현재 턴 수 + 현재 층 수)만큼 [RailWayTwoGift]을 얻고, [RailWayTwoGift] 효과에 아래 효과 중 랜덤 1종 적용 (최대 15회)\n- 가하는 분노 피해량 +10%\n- 가하는 색욕 피해량 +10%\n- 가하는 나태 피해량 +10%\n- 가하는 탐식 피해량 +10%\n- 가하는 우울 피해량 +10%\n- 가하는 오만 피해량 +10%\n- 가하는 질투 피해량 +10%
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9306].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n, [RailWayTwoGift]
   znaczenie tagów: [RailWayTwoGift] = 순환 / Cycle
   EN: Turn Start: Gain (Current Turn Count + Floor Count) [RailWayTwoGift]\n- [RailWayTwoGift] randomly gives one of the following effects (max 15 times):\n  · Deal +10% Wrath damage\n  · Deal +10% Lust damage\n  · Deal +10% Sloth damage\n  · Deal +10% Gluttony damage\n  · Deal +10% Gloom damage\n  · Deal +10% Pride damage\n  · Deal +10% Envy damage
   PL: Na początku tury zyskuje [RailWayTwoGift] o wartości (numer tury + numer piętra), a efekt [RailWayTwoGift] zyskuje 1 losowy z poniższych (maks. 15 razy)\n- Zadawane obrażenia od Gniewu +10%\n- Zadawane obrażenia od Żądzy +10%\n- Zadawane obrażenia od Lenistwa +10%\n- Zadawane obrażenia od Obżarstwa +10%\n- Zadawane obrażenia od Przygnębienia +10%\n- Zadawane obrażenia od Pychy +10%\n- Zadawane obrażenia od Zazdrości +10%
22. [Dar E.G.O [9306] — opis skrócony] [RailWayTwoGift] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9306].simpleDesc[abilityID=9306].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [RailWayTwoGift]
   znaczenie tagów: [RailWayTwoGift] = 순환 / Cycle
   EN: Gain [RailWayTwoGift]
   PL: Zyskuje: [RailWayTwoGift]
23. [Dar E.G.O [9307] — nazwa] 분홍 꽃잎을 휘날리던 환상체의 알
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9307].name
   limit: do 70 znaków
   EN: The Egg of an Abnormality that Scattered Pink Petals
   PL: Jajo Anomalii, która rozsiewała różowe płatki
24. [Dar E.G.O [9307] — opis] 편성 순서가 가장 빠른 아군의 공격 적중 시 [AlriuneGift]을 가진 대상이 없으면, 해당 대상에게 [AlriuneGift] 부여 (턴당 1회, 집중 전투면, 부위로 판정)\n- [AlriuneGift]이 부여된 대상에게 사용하는 해당 아군의 기본 공격 스킬 최종 위력 +1, 가하는 피해량 +10%\n- [AlriuneGift]이 부여된 대상 사망 시 [AlriuneGift] 제거 후 무작위 적 1명에게 1~500의 탐식 피해 3회 (턴당 1회, 집중 전투면, 부위 파괴 및 적출 시에도 발동)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9307].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n, [AlriuneGift]
   znaczenie tagów: [AlriuneGift] = 분홍빛 꽃의 잔향 / Faint Aroma of the Pink Bouquet
   EN: When the ally with the earliest Deployment Order hits an enemy, if no target has [AlriuneGift], inflict [AlriuneGift] on the target of the said attack (once per turn; in Focused Encounters, the Part)\n- The said ally's Base Attack Skills gain Final Power +1 and deal +10% damage against targets that have [AlriuneGift]\n- When a target that has [AlriuneGift] is defeated, remove [AlriuneGift] and deal 1~500 Gluttony damage 3 times to 1 random enemy (once per turn; in Focused Encounters, also activates when the Part is destroyed or severed)
   PL: Po trafieniu atakiem sojusznika najwcześniejszego w składzie, jeśli żaden cel nie ma efektu [AlriuneGift], nakłada na trafionego: [AlriuneGift] (1 raz na turę, w walce skupionej liczone wg części)\n- Podstawowe umiejętności ataku tego sojusznika przeciw celowi z efektem [AlriuneGift]: moc końcowa +1, obrażenia +10%\n- Po śmierci celu z efektem [AlriuneGift] usuwa [AlriuneGift] i zadaje 1 losowemu wrogowi 3 razy po 1~500 obrażeń od Obżarstwa (1 raz na turę, w walce skupionej także po zniszczeniu i wydobyciu części)
25. [Dar E.G.O [9307] — opis skrócony] [AlriuneGift] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9307].simpleDesc[abilityID=9307].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AlriuneGift]
   znaczenie tagów: [AlriuneGift] = 분홍빛 꽃의 잔향 / Faint Aroma of the Pink Bouquet
   EN: Inflict [AlriuneGift]
   PL: Nakłada: [AlriuneGift]
26. [Dar E.G.O [9307] — opis skrócony] 최종 위력, <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9307].simpleDesc[abilityID=93071].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Gain Final Power and deal more damage
   PL: Rośnie moc końcowa i <noparse>obrażenia</noparse>
27. [Dar E.G.O [9307] — opis skrócony] 무작위 적에게 탐식 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9307].simpleDesc[abilityID=93072].simpleDesc
   limit: do 120 znaków
   EN: Deal Gluttony damage to a random enemy
   PL: Obrażenia od Obżarstwa losowemu wrogowi

## Dar E.G.O: EGOgift_cultivation-BokGak
- plik gry: `EGOgift_cultivation-BokGak.json`

28. [Dar E.G.O [9308] — nazwa] 용 문양 놀이패
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9308].name
   limit: do 40 znaków
   EN: Dragon-Motif Playing Tiles
   PL: Żeton ze smoczym wzorem
29. [Dar E.G.O [9308] — opis] 자신의 속도가 스킬 메인 타겟보다 높으면, 속도 차이 1당 해당 스킬의 피해량 +10% (최대 30%)\n\n[H사 소속 인격 전용 효과]\nH사 소속 인격이 5인 이상이면, 이번 전투 동안 발동 (대기 인원 제외)\n\n스킬 3 피해량 +(50/코인 수)% (강화 스킬 포함)\n- 오만 속성일 경우 추가로 피해량 +20%\n\n[흑수 소속 인격 전용 효과]\n필두 소속 인격 기본 스킬의 코인 위력 +1\n\n자신의 [HeishouComboCount]만큼 기본 스킬의 <noparse>기본 위력 증가</noparse>\n- 탐식 속성이거나, 스킬 3인 경우, 대신 [HeishouComboCount] 당 기본 위력 +2로 적용
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9308].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [HeishouComboCount]
   znaczenie tagów: [HeishouComboCount] = 몰아침 / Unrelenting Storm
   EN: If this unit is faster than the Skill's main target, the said Skill deals +10% damage for every speed difference (max 30%)\n\n[H Corp. Identity Exclusive Effect]\nIf there are 5+ "H Corp." Identities, activate the following effect for this Encounter (excluding Backup Identities)\n\nSkill 3 deals +(50 / # of Coins)% damage (including empowered Skills)\n- Pride Skills deal an additional +20% damage\n\n[Heishou Pack Identity Exclusive Effect]\n"Heishou Pack Adept" Identities' Base Skills gain Coin Power +1\n\nBase Skills gain Base Power equal to [HeishouComboCount] on this unit\n- Gluttony Skills and Skill 3 gain Base Power +2 for every [HeishouComboCount] instead
   PL: Jeśli własna szybkość jest wyższa niż głównego celu umiejętności, obrażenia tej umiejętności +10% za każdy punkt różnicy (maks. 30%)\n\n[Efekt tylko dla Tożsamości H Corp.]\nPrzy co najmniej 5 Tożsamościach H Corp. działa przez tę walkę (bez rezerwy)\n\nObrażenia umiejętności 3 +(50/liczba monet)% (także wzmocnionych)\n- Typ Pycha: dodatkowo obrażenia +20%\n\n[Efekt tylko dla Tożsamości Heishou]\nMoc monety podstawowych umiejętności Przodowników +1\n\n<noparse>Wzrost mocy bazowej</noparse> podstawowych umiejętności o wartość [HeishouComboCount] na sobie\n- Dla typu Obżarstwo lub umiejętności 3 zamiast tego moc bazowa +2 za każdy punkt [HeishouComboCount]
30. [Dar E.G.O [9308] — opis skrócony] 속도 차이만큼 <noparse>피해량 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9308].simpleDesc[abilityID=9308].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Deal more damage equal to Speed difference
   PL: <noparse>Wzrost obrażeń</noparse> o różnicę szybkości
31. [Dar E.G.O [9308] — opis skrócony] 스킬 3 피해량, 기본 스킬 <noparse>위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9308].simpleDesc[abilityID=93081].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Skill 3 deals more damage and gains Base Power
   PL: Rosną obrażenia umiejętności 3 i <noparse>moc</noparse> podstawowych
32. [Dar E.G.O [9308] — opis skrócony] [HeishouComboCount]만큼 <noparse>기본 위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9308].simpleDesc[abilityID=93082].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, [HeishouComboCount]
   znaczenie tagów: [HeishouComboCount] = 몰아침 / Unrelenting Storm
   EN: Gain Base Power equal to [HeishouComboCount]
   PL: <noparse>Wzrost mocy bazowej</noparse> o [HeishouComboCount]
33. [Dar E.G.O [9309] — nazwa] 붉은 부채
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].name
   limit: do 40 znaków
   EN: Crimson Fan
   PL: Czerwony wachlarz
34. [Dar E.G.O [9309] — opis] 부정적인 효과를 6개 이상 보유한 적에게 사용하는 스킬 피해량 +20% (집중 전투면, 부위로 판정)\n\n[가주 후보 이스마엘 전용 효과]\n부정적인 효과를 6개 이상 보유한 적에게 사용하는 기본 스킬 최종 위력 +(8/코인 수) (최소 1, 소수점 <noparse>버림</noparse>, 집중 전투면, 부위로 판정)\n\n‘적춘’ 스킬의 공격 시작 전 메인 타겟의 [Burst]이 20 이상이면, 마지막 코인 적중 시 최종 피해량의 100%만큼 메인 타겟에게 질투 피해\n\n[StartXichun] 효과로 얻는 [StartXichun]을 2배로 얻음\n\n다른 아군 인격의 스킬이 일방 공격으로 적에게 적중 시 [WaitingXichun] 1 얻음 (스킬당 1회)\n\n전투 시작시 [WaitingXichun]이 3이면, 스킬 순서상 가장 먼저 ‘적격 - 시[始]’를 무작위 대상에게 사용함 (자신이 대기해제 또는 복귀한 턴에는 발동하지 않음)\n\n턴 종료시 자신이 흐트러짐 상태면, 흐트러짐 상태를 해제하고 다음 턴 시작시, 모든 아군에게 [AttackUp] 1 부여 (전투당 1회, 강제 흐트러짐 제외)
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].desc
   limit: do 1320 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Burst], [StartXichun], [WaitingXichun], [AttackUp]
   znaczenie tagów: [Burst] = 파열 / Rupture; [StartXichun] = 시[始] / Launcher [始]; [WaitingXichun] = 대[待] / Ready [待]; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Deal +20% damage using Skills against enemies that have 6+ negative effects (checked per Part in Focused Encounters)\n\n[Family Hierarch Candidate Ishmael Exclusive Effect]\nBase Skills used against enemies that have 6+ negative effects gain +(8 / # of Coins) Final Power (min 1, rounded down; in Focused Encounters, the Part)\n\nBefore using "Crimson Spring", if the main target has 20+ [Burst], the final Coin deals additional Envy damage to the main target equal to 100% final damage On Hit\n\nDouble the amount of [StartXichun] gained via the [StartXichun] effect\n\nWhen another allied Identity hits an enemy using an Unopposed Attack, gain 1 [WaitingXichun] (once per Skill)\n\nCombat Start: If this unit has 3 [WaitingXichun], use "Crimson Strike - Launcher [始]" against a random target before any other Skills (does not activate on the turn this unit Substitutes in or Returns to the field)\n\nTurn End: When Staggered, recover from Stagger, then apply 1 [AttackUp] to all allies at the start of the next turn (once per Encounter; excluding forced Stagger)
   PL: Obrażenia umiejętności używanych na wrogach z co najmniej 6 negatywnymi efektami +20% (w walce skupionej liczone wg części)\n\n[Efekt tylko dla Ishmael - kandydatki na głowę rodu]\nMoc końcowa podstawowych umiejętności przeciw wrogom z co najmniej 6 negatywnymi efektami +(8/liczba monet) (min. 1, z zaokrągleniem <noparse>w dół</noparse>, w walce skupionej wg części)\n\nJeśli przed atakiem umiejętnością ‘Szkarłatna Wiosna’ [Burst] głównego celu wynosi co najmniej 20, po trafieniu ostatnią monetą zadaje mu obrażenia od Zazdrości równe 100% końcowych obrażeń\n\n[StartXichun] zyskiwany efektem [StartXichun] jest podwojony\n\nPo trafieniu wroga atakiem jednostronnym innej sojuszniczej Tożsamości zyskuje: [WaitingXichun] 1 (1 raz na umiejętność)\n\nJeśli na początku walki [WaitingXichun] wynosi 3, jako pierwszej w kolejności umiejętności używa ‘Szkarłatnego ciosu - Inicjacji’ na losowym celu (nie w turze wejścia z rezerwy lub powrotu)\n\nJeśli na koniec tury jest przełamana, znosi przełamanie, a na początku następnej tury nakłada na wszystkich sojuszników: [AttackUp] 1 (1 raz na walkę, z wyłączeniem wymuszonego przełamania)
35. [Dar E.G.O [9309] — opis skrócony] 부정적인 효과가 많은 적에게 <noparse>피해량 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=9309].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Deal more damage against enemies that have multiple negative effects
   PL: <noparse>Wzrost obrażeń</noparse> wobec wrogów z wieloma negatywnymi efektami
36. [Dar E.G.O [9309] — opis skrócony] 기본 스킬 최종 <noparse>위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=93091].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Base Skills gain Final Power
   PL: <noparse>Wzrost mocy</noparse> końcowej podstawowych umiejętności
37. [Dar E.G.O [9309] — opis skrócony] ‘적춘’ 적중 시 질투 피해
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=93092].simpleDesc
   limit: do 120 znaków
   EN: Deal Envy damage On Hit using "Crimson Spring"
   PL: Po trafieniu ‘Szkarłatną wiosną’ obrażenia od Zazdrości
38. [Dar E.G.O [9309] — opis skrócony] [StartXichun] 2배로 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=93093].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartXichun]
   znaczenie tagów: [StartXichun] = 시[始] / Launcher [始]
   EN: Gain twice as much [StartXichun]
   PL: Zyskuje podwójnie: [StartXichun]
39. [Dar E.G.O [9309] — opis skrócony] [WaitingXichun] 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=93094].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WaitingXichun]
   znaczenie tagów: [WaitingXichun] = 대[待] / Ready [待]
   EN: Gain [WaitingXichun]
   PL: Zyskuje: [WaitingXichun]
40. [Dar E.G.O [9309] — opis skrócony] 흐트러짐 해제, 모든 아군에게 [AttackUp] 부여
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=93095].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: Recover from Stagger and apply [AttackUp] to all allies
   PL: Znosi przełamanie, nakłada na wszystkich sojuszników: [AttackUp]
41. [Dar E.G.O [9310] — nazwa] 검은 면갑
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9310].name
   limit: do 40 znaków
   EN: Black Faceguard
   PL: Czarna przyłbica
42. [Dar E.G.O [9310] — opis] 수감자가 흐트러졌을 때, 흐트러짐 상태인 동안 물리 내성이 0.5로 적용됨 (전투당 1회, 강제 흐트러짐 제외)\n- H사 인격이면, 최대 체력의 50%만큼 회복\n- 흐트러짐 상태를 즉시 해제하는 경우, 이 효과의 발동 횟수를 차감하지 않음\n\n[흑수 - 오 필두 이상 전용 효과]\n턴 시작시 [BreakthroughHorse] 3 얻음\n\n자신의 속도가 스킬로 지정한 대상보다 높으면, ‘선봉주파’와 ‘흑풍마각월참’의 코인 위력 +2
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9310].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: \n, [BreakthroughHorse]
   znaczenie tagów: [BreakthroughHorse] = 적진 주파 / Linebreaker
   EN: When a Sinner becomes Staggered, their Attack Type Resist. is fixed to 0.5 while Staggered (once per Encounter; excluding forced Staggers)\n- If the said Sinner is an "H Corp." Identity, heal 50% HP\n- Immediately recovering from Stagger does not count toward the limit of this effect's activation\n\n[Heishou Pack - Wu Branch Adept Yi Sang Exclusive Effect]\nTurn Start: Gain 3 [BreakthroughHorse]\n\nIf this unit's Speed is faster than the Skill's targeted unit, "Cavalry's Vanguard Charge" and "Obsidian Stormrider's Crescent Decapitator" gain +2 Coin Power
   PL: Gdy Grzesznik zostaje przełamany, w czasie przełamania jego odporności fizyczne wynoszą 0,5 (1 raz na walkę, z wyłączeniem wymuszonego przełamania)\n- Tożsamość H Corp. odzyskuje HP równe 50% maks. HP\n- Natychmiastowe zniesienie przełamania nie zużywa użycia tego efektu\n\n[Efekt tylko dla Yi Sang (Wataha Heishou - Przodownik Gałęzi Wu)]\nNa początku tury zyskuje: [BreakthroughHorse] 3\n\nJeśli własna szybkość jest wyższa niż celu wskazanego umiejętnością, moc monety ‘Szarży awangardy’ i ‘Półksiężycowego ścięcia Czarnego Wichru’ +2
43. [Dar E.G.O [9310] — opis skrócony] 흐트러짐 상태인 동안 물리 내성 0.5로 적용
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9310].simpleDesc[abilityID=9310].simpleDesc
   limit: do 120 znaków
   EN: Fix Attack Type Resist. to 0.5 while Staggered
   PL: W czasie przełamania odporności fizyczne wynoszą 0,5
44. [Dar E.G.O [9310] — opis skrócony] [BreakthroughHorse] 얻음, 코인 <noparse>위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9310].simpleDesc[abilityID=93101].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, [BreakthroughHorse]
   znaczenie tagów: [BreakthroughHorse] = 적진 주파 / Linebreaker
   EN: Gain [BreakthroughHorse] and Coin Power
   PL: Zyskuje: [BreakthroughHorse], <noparse>moc</noparse> monety rośnie
45. [Dar E.G.O [9311] — nazwa] 뱀 비늘 목도리
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].name
   limit: do 40 znaków
   EN: Snakeskin Scarf
   PL: Szalik z wężowych łusek
46. [Dar E.G.O [9311] — opis] 공격 종료 시 적에게 주살 종류가 부여되어 있으면 아래 효과 적용 (턴당 2회)\n- 대상의 [Burst] 횟수 3 증가\n- 자신의 [Breath] 위력 5 얻음, [Breath] 횟수 2 증가\n\n[BurstPoison]으로 인해 적에게 [Burst] 피해 발동 시, 해당 피해만큼 질투 피해를 추가로 줌\n\n[흑수 - 사 소속 전용 효과]\n턴 시작시, 자신의 [SnakeStance]당 [CriticalDamageUp] 1 얻음\n\n흑수 - 사 로쟈의 ‘절명사난’, 흑수 - 사 그레고르의 ‘절사완철’, 흑수 - 사 필두 뫼르소의 ‘절사교살’ 또는 ‘패사절명사난’ 사용시, 메인 타겟에게 [BurstPoison] 부여\n\n[BurstPoison]이 있는 대상에게 스킬 3 사용시, 최종 위력 +(5/코인 수) (최소 1, 소수점 <noparse>버림</noparse>, 강화 스킬 포함)
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].desc
   limit: do 1060 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Burst], [Breath], [BurstPoison], [SnakeStance], [CriticalDamageUp]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [SnakeStance] = 사완 / Serpent Arm; [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up
   EN: Attack End: If the enemy has any type of Deathrite, activate the following effects (2 times per turn)\n- Inflict +3 [Burst] Count on target\n- Gain 5 [Breath] Potency and +2 [Breath] Count\n\nWhen [BurstPoison] triggers [Burst] damage on an enemy, deal additional Envy damage equal to that damage\n\n[Heishou Pack - Si Branch Identity Exclusive Effect]\nTurn Start: Gain 1 [CriticalDamageUp] for every [SnakeStance] on self\n\nWhen Heishou Pack - Si Branch Rodion uses "Serpent's Mortal Flurry", Heishou Pack - Si Branch Gregor uses "Serpentshear Puncturing Arm", or Heishou Pack - Si Branch Adept Meursault uses "Garroting Serpentcoil" or "Headserpent's Mortal Flurry", inflict [BurstPoison] on the main target\n\nWhen using Skill 3 against a target that has [BurstPoison], Final Power +(5 / # of Coins) (min 1, rounded down; including empowered Skills)
   PL: Jeśli po ataku wróg ma rodzaj Wyroku, działa poniższy efekt (2 razy na turę)\n- [Burst] celu: licznik +3\n- Zyskuje: [Breath] 5 (licznik +2)\n\nGdy [BurstPoison] wywołuje obrażenia [Burst] u wroga, zadaje dodatkowo tyle samo obrażeń od Zazdrości\n\n[Efekt tylko dla Heishou - Si]\nNa początku tury zyskuje: [CriticalDamageUp] 1 za każdy punkt efektu [SnakeStance] na sobie\n\nPrzy użyciu ‘Śmiertelnej nawały węża’ Rodion (Heishou - Si), ‘Przebijającego ramienia wężowych nożyc’ Gregora (Heishou - Si) oraz ‘Duszącego splotu węża’ lub ‘Śmiertelnej nawałnicy Pierwszego Węża’ Meursaulta (Przodownik Gałęzi Si) nakłada na główny cel: [BurstPoison]\n\nPrzy użyciu umiejętności 3 na celu z efektem [BurstPoison] moc końcowa +(5/liczba monet) (min. 1, z zaokrągleniem <noparse>w dół</noparse>, także wzmocnionych)
47. [Dar E.G.O [9311] — opis skrócony] 대상의 [Burst] 횟수 증가, [Breath] 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].simpleDesc[abilityID=9311].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Burst], [Breath]
   znaczenie tagów: [Burst] = 파열 / Rupture; [Breath] = 호흡 / Poise
   EN: Inflict [Burst] Count on target; gain [Breath]
   PL: [Burst] celu: licznik rośnie; zyskuje: [Breath]
48. [Dar E.G.O [9311] — opis skrócony] [BurstPoison] 피해만큼 질투 피해
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].simpleDesc[abilityID=93111].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BurstPoison]
   znaczenie tagów: [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: Deal Envy damage equal to [BurstPoison] damage
   PL: Obrażenia od Zazdrości równe obrażeniom od efektu [BurstPoison]
49. [Dar E.G.O [9311] — opis skrócony] [CriticalDamageUp] 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].simpleDesc[abilityID=93112].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalDamageUp]
   znaczenie tagów: [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up
   EN: Gain [CriticalDamageUp]
   PL: Zyskuje: [CriticalDamageUp]
50. [Dar E.G.O [9311] — opis skrócony] [BurstPoison] 부여
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].simpleDesc[abilityID=93113].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [BurstPoison]
   znaczenie tagów: [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: Inflict [BurstPoison]
   PL: Nakłada: [BurstPoison]
51. [Dar E.G.O [9311] — opis skrócony] 스킬 3 최종 <noparse>위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].simpleDesc[abilityID=93114].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Skill 3 gains Final Power
   PL: <noparse>Wzrost mocy</noparse> końcowej umiejętności 3
52. [Dar E.G.O [9312] — nazwa] 맑은 술병
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9312].name
   limit: do 40 znaków
   EN: Bottle of Clear Wine
   PL: Czysta flasza
53. [Dar E.G.O [9312] — opis] [Breath] 위력 또는 [Breath] 횟수를 부여 또는 획득하는 공격 스킬을 보유한 인격이 크리티컬 적중 시, 다음 턴에 [CriticalDamageUp] 1 얻음 (턴당 인격당 1회)\n- [Burst] 위력 또는 [Burst] 횟수를 부여하는 스킬이면, 대신 2 얻음\n\n[<noparse>취수야객</noparse> 싱클레어 전용 효과]\n스테이지 첫 등장시, [DrunkAwakeningAlly] 1 얻음 (전투당 1회)\n\n[SipOfAlcoholAlly]이 4 이상이면, 받는 피해량 -20%\n\n[Burst] 위력을 15 이상 보유한 적에게 사용하는 기본 공격 스킬 최종 위력 +(8/코인 수) (최소 1, 소수점 버림)
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9312].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [Breath], [CriticalDamageUp], [Burst], [DrunkAwakeningAlly], [SipOfAlcoholAlly]
   znaczenie tagów: [Breath] = 호흡 / Poise; [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up; [Burst] = 파열 / Rupture; [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]; [SipOfAlcoholAlly] = 한 모금(眞) / Swig (眞)
   EN: When an Identity with an Attack Skill that applies or gains [Breath] Potency or [Breath] Count hits Critically, gain 1 [CriticalDamageUp] next turn (once per turn per Identity)\n- If the Skill inflicts [Burst] Potency or [Burst] Count, gain 2 [CriticalDamageUp] instead\n\n[<noparse>Night Drifter of the Drunken Palm</noparse> Sinclair Exclusive Effect]\nUpon entering the Encounter for the first time, gain 1 [DrunkAwakeningAlly] (once per Encounter)\n\nIf this unit has 4+ [SipOfAlcoholAlly], take -20% damage\n\nBase Attack Skills used against enemies that have 15+ [Burst] Potency gain +(8 / # of Coints) Final Power (min 1, rounded down)
   PL: Gdy Tożsamość z umiejętnością ataku nakładającą lub zyskującą moc albo licznik [Breath] trafi krytycznie, zyskuje na następną turę: [CriticalDamageUp] 1 (1 raz na turę na Tożsamość)\n- Jeśli umiejętność nakłada moc lub licznik [Burst], zamiast tego 2\n\n[Efekt tylko dla Sinclaira (<noparse>Nocny Wędrowiec</noparse>)]\nPrzy pierwszym pojawieniu się na etapie zyskuje: [DrunkAwakeningAlly] 1 (1 raz na walkę)\n\nJeśli [SipOfAlcoholAlly] wynosi co najmniej 4, otrzymywane obrażenia -20%\n\nMoc końcowa podstawowych umiejętności ataku przeciw wrogom z mocą [Burst] co najmniej 15 +(8/liczba monet) (min. 1, z zaokrągleniem w dół)
54. [Dar E.G.O [9312] — opis skrócony] 다음 턴에 [CriticalDamageUp] 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9312].simpleDesc[abilityID=9312].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalDamageUp]
   znaczenie tagów: [CriticalDamageUp] = 크리티컬 피해량 증가 / Crit DMG Up
   EN: Gain [CriticalDamageUp] next turn
   PL: Zyskuje na następną turę: [CriticalDamageUp]
55. [Dar E.G.O [9312] — opis skrócony] [DrunkAwakeningAlly] 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9312].simpleDesc[abilityID=93121].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DrunkAwakeningAlly]
   znaczenie tagów: [DrunkAwakeningAlly] = 정신 각성[취기] / Mental Awakening [Drunken Haze]
   EN: Gain [DrunkAwakeningAlly]
   PL: Zyskuje: [DrunkAwakeningAlly]
56. [Dar E.G.O [9312] — opis skrócony] 받는 <noparse>피해량 감소</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9312].simpleDesc[abilityID=93122].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Take less damage
   PL: <noparse>Spadek obrażeń</noparse> otrzymywanych
57. [Dar E.G.O [9312] — opis skrócony] 기본 스킬 최종 <noparse>위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9312].simpleDesc[abilityID=93123].simpleDesc
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Dar E.G.O [9313] — nazwa] 세븐 협회 뱃지
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9313].name
   limit: do 40 znaków
   EN: Seven Association Badge
   PL: Odznaka Stowarzyszenia Seven
59. [Dar E.G.O [9313] — opis] 합 시작 시 적의 [Burst] 위력이 40/60/80 이상일 경우 해당 적의 합 위력이 1/2/3만큼 감소 (집중 전투인 경우, 부위를 기준으로 판정)\n\n[세븐 협회 소속 인격 전용 효과]\n위 효과 대신 아래 효과 적용\n- 합 시작 시 적의 [Burst] 위력이 20/30/40 이상일 경우 해당 적의 합 위력이 3/4/5만큼 감소 (집중 전투인 경우, 부위를 기준으로 판정)\n\n세븐 협회 소속 인격 편성 2/3/4인 이상이면, 이번 전투 동안 세븐 협회 소속 인격의 기본 공격 스킬에 아래 효과 발동 (대기 인원 제외)\n- 2인 이상: 물리 내성 또는 죄악 내성이 취약인 적에게 가하는 피해량 +70%\n- 3인 이상: 공격 시작 전 메인 타겟의 [Burst] 위력이 7 이상이면, 해당 스킬의 최종 위력 +2\n- 4인 이상: 공격 시작 전 메인 타겟의 [Burst] 횟수가 7 이상이면, 해당 스킬의 코인 위력 +2
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9313].desc
   limit: do 990 znaków
   tokeny: zachowaj dokładnie: \n, [Burst]
   znaczenie tagów: [Burst] = 파열 / Rupture
   EN: Clash Start: If the enemy has 40+/60+/80+ [Burst] Potency, the said enemy loses 1/2/3 Clash Power (in Focused Encounters, the Part)\n\n[Seven Association Identity Exclusive Effect]\nReplace the above effect with the following:\n- Clash Start: If the enemy has 20+/30+/40+ [Burst] Potency, the said enemy loses 3/4/5 Clash Power (in Focused Encounters, the Part)\n\nIf there are 2+/3+/4+ Seven Association Identities, their Base Attack Skills gain the following effects for this Encounter (excluding Backup Units):\n- 2+: Deal +70% damage to enemies with a Fatal Attack Type or Affinity Resist.\n- 3+: Before Attack: If the main target has 7+ [Burst] Potency, the said Skill gains Final Power +2\n- 4+: Before Attack: If the main target has 7+ [Burst] Count, the said Skill gains Coin Power +2
   PL: Jeśli na początku starcia moc [Burst] wroga wynosi co najmniej 40/60/80, siła starcia tego wroga maleje o 1/2/3 (w walce skupionej liczone wg części)\n\n[Efekt tylko dla Tożsamości Stowarzyszenia Seven]\nZamiast powyższego:\n- Jeśli na początku starcia moc [Burst] wroga wynosi co najmniej 20/30/40, siła starcia tego wroga maleje o 3/4/5 (w walce skupionej liczone wg części)\n\nPrzy co najmniej 2/3/4 Tożsamościach Stowarzyszenia Seven w składzie ich podstawowe umiejętności ataku zyskują przez tę walkę poniższe efekty (bez rezerwy)\n- co najmniej 2: obrażenia przeciw wrogom z Podatnością w odporności fizycznej lub grzechu +70%\n- co najmniej 3: jeśli przed atakiem moc [Burst] głównego celu wynosi co najmniej 7, moc końcowa umiejętności +2\n- co najmniej 4: jeśli przed atakiem licznik [Burst] głównego celu wynosi co najmniej 7, moc monety umiejętności +2
60. [Dar E.G.O [9313] — opis skrócony] 적의 <noparse>합 위력 감소</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9313].simpleDesc[abilityID=9313].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Enemy loses Clash Power
   PL: <noparse>Spadek siły starcia</noparse> wroga
61. [Dar E.G.O [9313] — opis skrócony] 내성이 취약인 적에게 <noparse>피해량 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9313].simpleDesc[abilityID=93131].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Deal more damage to enemies with Fatal Resist.
   PL: <noparse>Wzrost obrażeń</noparse> wobec wrogów z Podatnością w odporności
62. [Dar E.G.O [9313] — opis skrócony] 최종 위력, 코인 <noparse>위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9313].simpleDesc[abilityID=93132].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Gain Final Power and Coin Power
   PL: Rośnie moc końcowa i <noparse>moc</noparse> monety

## Dar E.G.O: EGOgift_cultivation
- plik gry: `EGOgift_cultivation.json`

63. [Dar E.G.O [9821] — opis] [편성 1번 인격 전용 효과]\n\n다른 아군이 일방공격으로 적에게 적중 시, 다음 턴에 [AttackUp] 1 얻음 (턴 당, 인격 당 1회, 턴 당 최대 6회)\n\n다른 아군이 [RetreatForCommon] 했다면, 다음 턴에 [SlashResultUp] 1, [SlashDamageUp] 1 얻음 (턴 당 최대 1회)\n\n조건을 모두 만족했다면, 다음 턴에 [ResultEnhancement] 1 얻음 (턴 당 최대 1회)\n\n[홍원 군주 홍루 전용 효과]\n기본 스킬의 코인 위력 +1, 기본 위력 +2\n\n[HeishouSynergy] 수치 3당 기본 스킬의 최종 위력 +1 (최대 3)\n\n이번 턴 동안 흑수 소속 인격이 사용한 스킬 갯수 만큼 다음 턴 시작 시 <noparse>공격 레벨 증가</noparse> (최대 7)
   źródło: EGOgift_cultivation.json :: dataList[id=9821].desc
   limit: do 910 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n, [AttackUp], [RetreatForCommon], [SlashResultUp], [SlashDamageUp], [ResultEnhancement], [HeishouSynergy]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [RetreatForCommon] = 전장 퇴각 / Battlefield Retreat; [SlashResultUp] = 참격 위력 증가 / Slash Power Up; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [ResultEnhancement] = 위력 증가 / Power Up; [HeishouSynergy] = 모든 흑수의 주인 / Leash-holder of All Heishou
   EN: [Effects apply only to #1 Deployed Identity]\n\nWhen other allies use an Unopposed Attack to hit an enemy, gain 1 [AttackUp] next turn (they can activate this only once per turn per Identity; effect itself activates up to 6 times per turn)\n\nWhen other allies [RetreatForCommon], gain 1 [SlashResultUp] and 1 [SlashDamageUp] next turn (once per turn)\n\nWhen all above conditions are met, gain 1 [ResultEnhancement] next turn (once per turn)\n\n[The Lord of Hongyuan Hong Lu Exclusive Effect]\nBase Skills gain Coin Power +1 and Base Power +2\n\nBase Skills gain Final Power +1 for every 3 [HeishouSynergy] (max 3)\n\nGain Offense Level at the next Turn Start equal to the number of Skills used by "Heishou Pack" Identities this turn
   PL: [Efekt tylko dla Tożsamości z 1. pozycji składu]\n\nPo trafieniu wroga atakiem jednostronnym innego sojusznika zyskuje na następną turę: [AttackUp] 1 (1 raz na turę na Tożsamość, maks. 6 razy na turę)\n\nJeśli inny sojusznik wykonał [RetreatForCommon], zyskuje na następną turę: [SlashResultUp] 1, [SlashDamageUp] 1 (maks. 1 raz na turę)\n\nPo spełnieniu wszystkich warunków zyskuje na następną turę: [ResultEnhancement] 1 (maks. 1 raz na turę)\n\n[Efekt tylko dla Hong Lu (Władca Hongyuan)]\nMoc monety podstawowych umiejętności +1, moc bazowa +2\n\nMoc końcowa podstawowych umiejętności +1 za każde 3 punkty efektu [HeishouSynergy] (maks. 3)\n\nNa początku następnej tury <noparse>Wzrost Poziomu Ataku</noparse> o liczbę umiejętności użytych w tej turze przez Tożsamości Heishou (maks. 7)
64. [Dar E.G.O [9825] — opis] [편성 6번 인격 전용 효과]\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬(E.G.O 스킬 포함)을 사용하여 합 승리 시, 체력 20 회복하고 다음 턴에 [AttackUp] 3, [DefenseUp] 3 얻음 (턴 당 최대 1회)\n- 가주 후보 소속이면 추가 효과로 자신을 포함한 모든 아군에게 다음 턴에 [Agility] 1, [Protection] 1, [AttackUp] 3 부여\n\n[가주 후보 이스마엘 인격 전용 효과]\n기본 스킬 코인 적중 시 [Combustion], [Laceration], [Vibration], [Sinking] 중 랜덤 1종의 횟수 2 증가 (턴당 스킬 2회 적용)\n\n적에게 ‘적격 - 시[始]’ 사용시, [HitResistDown] 1, [SlashResistDown] 2 부여
   źródło: EGOgift_cultivation.json :: dataList[id=9825].desc
   limit: do 870 znaków
   tokeny: zachowaj dokładnie: \n, [Burst], [AttackUp], [DefenseUp], [Agility], [Protection], [Combustion], [Laceration], [Vibration], [Sinking], [HitResistDown], [SlashResistDown]
   znaczenie tagów: [Burst] = 파열 / Rupture; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseUp] = 방어 레벨 증가 / Defense Level Up; [Agility] = 신속 / Haste; [Protection] = 보호 / Protection; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor …
   EN: [Effects apply only to #6 Deployed Identity]\n\nWhen using an Attack Skill(including E.G.O Skills) that inflicts [Burst] Potency or [Burst] Count to win a clash, heal 20 HP, gain 3 [AttackUp], and gain 3 [DefenseUp] next turn (once per turn)\n- If this unit is a Family Hierarch Candidate: apply 1 [Agility], 1 [Protection], and 3 [AttackUp] to all allies, including this unit\n\n[Family Hierarch Candidate Ishmael Exclusive Effect]\nOn Base Skill Coin Hit, inflict +2 Count among [Combustion], [Laceration], [Vibration], and [Sinking] (selected randomly; 2 times per Skill per turn)\n\nUpon using "Crimson Strike - Launcher [始]" against the enemy, inflict 1 [HitResistDown] and 2 [SlashResistDown]
   PL: [Efekt tylko dla Tożsamości z 6. pozycji składu]\n\nPo wygraniu starcia umiejętnością ataku (także E.G.O), która nakłada moc lub licznik [Burst], odzyskuje 20 pkt HP i zyskuje na następną turę: [AttackUp] 3, [DefenseUp] 3 (maks. 1 raz na turę)\n- Kandydat na głowę rodu dodatkowo nakłada na następną turę na wszystkich sojuszników (wliczając siebie): [Agility] 1, [Protection] 1, [AttackUp] 3\n\n[Efekt tylko dla Ishmael - kandydatki na głowę rodu]\nPo trafieniu monetą podstawowej umiejętności licznik 1 losowego z efektów [Combustion], [Laceration], [Vibration], [Sinking] +2 (2 umiejętności na turę)\n\nPrzy użyciu ‘Szkarłatnego ciosu - Inicjacji’ na wrogu nakłada: [HitResistDown] 1, [SlashResistDown] 2
65. [Dar E.G.O [9825] — opis skrócony] [Combustion], [Laceration], [Vibration], [Sinking] 중 랜덤 1종 횟수 증가
   źródło: EGOgift_cultivation.json :: dataList[id=9825].simpleDesc[abilityID=98251].simpleDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [Combustion], [Laceration], [Vibration], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking
   EN: Inflict Count among [Combustion], [Laceration], [Vibration], and [Sinking] (selected randomly)
   PL: Rośnie licznik 1 losowego: [Combustion], [Laceration], [Vibration], [Sinking]
66. [Dar E.G.O [9825] — opis skrócony] [HitResistDown], [SlashResistDown] 부여
   źródło: EGOgift_cultivation.json :: dataList[id=9825].simpleDesc[abilityID=98252].simpleDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [HitResistDown], [SlashResistDown]
   znaczenie tagów: [HitResistDown] = 타격 내성 약화 / Blunt Resist Down; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: Inflict [HitResistDown] and [SlashResistDown]
   PL: Nakłada: [HitResistDown], [SlashResistDown]
