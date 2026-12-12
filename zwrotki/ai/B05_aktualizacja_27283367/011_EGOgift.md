# Zwrotka AI B05 — Aktualizacja 27283367: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `EGOgift` · elementów: 65

1. [AI · desc] [편성 순서 1번 인격 전용 효과]\n스테이지 첫 시작시, [YesDragonGift] 1 얻음\n\n해당 인격의 잃은 체력 비율만큼 가하는 <noparse>피해량 증가</noparse>\n(잃은 체력 비율 1%당 피해량 1%)\n\n해당 인격이 이번 턴에 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제하고 최대 체력의 50%만큼 보호막을 얻음 (전투당 1회, 강제 흐트러짐 제외)\n- 해당 효과로 얻은 보호막은 턴 종료시에도 사라지지 않음\n- 해당 효과 발동시 [YesDragonGift] 소멸\n\n대상이 홍원 군주 홍루이면, 턴 시작 시 해당 대상에게 [YesDragonHostility] 1 부여 (턴당 1회)\n\n[YesDragonHostility]을 보유한 인격이 적에게 피격 시, [YesDragonHostility] 소멸 후 해당 턴 동안 모든 아군 스킬의 최종 위력 +2, 가하는 피해량 +20%
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].desc
   limit: do 1010 znaków
   EN: [Effects apply only to #1 Deployed Identity]\nEncounter Start: Gain 1 [YesDragonGift]\n\nDeal +1% damage for every 1% missing HP on self\n\nWhen this Identity takes damage that brings its HP down to 0, the damage does not reduce its HP below 1 for the turn, it recovers from Staggers due to damage, and gains Shield equal to 50% of its max HP (once per Encounter; excluding forced Staggers)\n- Shield gained from this effect does not expire at Turn End\n- When this effect activates, [YesDragonGift] expires\n\nTurn Start: If the affected Identity is The Lord of Hongyuan Hong Lu, apply 1 [YesDragonHostility] (once per turn)\n\nWhen an Identity that has [YesDragonHostility] is hit by an enemy, [YesDragonHostility] expires; then, all ally Skills gain Final Power +2 and deal +20% damage for the rest of the turn
   PL: [Efekt tylko dla Tożsamości nr 1 w kolejności rozstawienia]\nNa początku etapu zyskuje 1 [YesDragonGift]\n\nTa Tożsamość zyskuje <noparse>Wzrost Obrażeń</noparse> równy odsetkowi utraconego HP\n(1% obrażeń za każdy 1% utraconego HP)\n\nGdy ta Tożsamość otrzyma w tej turze obrażenia, które zredukowałyby HP do 0, do końca tej tury HP nie spada poniżej 1, wychodzi z Przełamania spowodowanego obrażeniami i zyskuje Tarczę równą 50% Maks. HP (raz na walkę; nie dotyczy wymuszonego Przełamania)\n- Tarcza zyskana dzięki temu efektowi nie znika na koniec tury\n- Po aktywacji tego efektu [YesDragonGift] znika\n\nJeżeli celem jest Władca Hongyuan Hong Lu, na początku tury nakłada na niego 1 [YesDragonHostility] (raz na turę)\n\nGdy Tożsamość z [YesDragonHostility] zostanie trafiona przez wroga, [YesDragonHostility] znika, a do końca tury wszystkie Umiejętności sojuszników zyskują Moc Końcową +2 i zadają +20% obrażeń


2. [AI · name] 역린: 매화첨
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].name
   limit: do 50 znaków
   EN: Inverted Scale: Flower-burying Wedge
   PL: Odwrócona Łuska: Klin Grzebiący Kwiaty


3. [AI · simpleDesc] 잃은 체력 비율만큼 <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].simpleDesc[abilityID=93031].simpleDesc
   limit: do 120 znaków
   EN: Deal more damage based on missing HP on self
   PL: <noparse>Wzrost Obrażeń</noparse> zależny od utraconego HP


4. [AI · simpleDesc] 체력이 1 미만으로 감소하지 않고 보호막 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].simpleDesc[abilityID=93032].simpleDesc
   limit: do 120 znaków
   EN: HP does not drop below 1; gain Shield
   PL: HP nie spada poniżej 1; zyskuje Tarczę


5. [AI · simpleDesc] 홍원 군주 홍루에게 [YesDragonHostility] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].simpleDesc[abilityID=93033].simpleDesc
   limit: do 120 znaków
   EN: The Lord of Hongyuan Hong Lu gains [YesDragonHostility]
   PL: Władca Hongyuan Hong Lu zyskuje [YesDragonHostility]


6. [AI · simpleDesc] 모든 아군 스킬의 최종 위력, <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].simpleDesc[abilityID=93034].simpleDesc
   limit: do 120 znaków
   EN: All allied Skills gain Final Power and deal more damage
   PL: Wszystkie Umiejętności sojuszników zyskują Moc Końcową i <noparse>Wzrost Obrażeń</noparse>


7. [AI · simpleDesc] [YesDragonGift] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9303].simpleDesc[abilityID=9303].simpleDesc
   limit: do 120 znaków
   EN: Gain [YesDragonGift]
   PL: Zyskuje [YesDragonGift]


8. [AI · desc] 턴 시작시 편성 순서가 가장 빠른 아군이 합 진행 중 코인이 파괴되면, 파괴된 코인 1개당 해당 스킬의 합 위력 +2 (최대 10)\n\n턴 시작시 편성 순서가 가장 빠른 아군의 파괴된 파괴 불가 코인 공격 시작시 최종 위력 +2, 피해량 +50%
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9304].desc
   limit: do 370 znaków
   EN: When the ally with the earliest Deployment Order at Turn Start cracks its Coin in a Clash, the Skill gains Clash Power +2 for every broken Coin (max 10)\n\nThe ally with the earliest Deployment Order at Turn Start: At Cracked Unbreakable Coin Attack Start, Final Power +2 and deal +50% damage
   PL: Gdy sojusznik rozstawiony najwcześniej na początku tury straci Monetę w Starciu, ta Umiejętność zyskuje Moc Starcia +2 za każdą zniszczoną Monetę (maks. 10)\n\nSojusznik rozstawiony najwcześniej na początku tury: na początku ataku zniszczoną Niezniszczalną Monetą Moc Końcowa +2 i zadaje +50% obrażeń


9. [AI · name] 아동용 가위
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9304].name
   limit: do 40 znaków
   EN: Safety Scissors
   PL: Nożyczki dla Dzieci


10. [AI · simpleDesc] 파괴된 파괴 불가 코인 최종 위력, <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9304].simpleDesc[abilityID=93041].simpleDesc
   limit: do 120 znaków
   EN: Cracked Unbreakable Coins gain Final Power and deal more damage
   PL: Zniszczone Niezniszczalne Monety zyskują Moc Końcową i <noparse>Wzrost Obrażeń</noparse>


11. [AI · simpleDesc] 파괴된 코인 수만큼 <noparse>합 위력 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9304].simpleDesc[abilityID=9304].simpleDesc
   limit: do 120 znaków
   EN: Gain Clash Power based on broken Coins
   PL: <noparse>Wzrost Mocy Starcia</noparse> zależny od liczby zniszczonych Monet


12. [AI · desc] 턴 시작시, 거미집 소속 인격이 5인 이상일 때 발동 (편성 인원을 기준으로 함).\n\n아군이 가하는 참격 피해량 +20%\n\n거미집 소속일 경우\n- 스킬 1의 합 위력 +1\n- 스킬 2의 기본 위력 +1\n- 스킬 3의 코인 위력 +(3/코인수) (최소 1, 소수점 버림)\n\n[거미집 제자 전용 효과]\n자신과 같은 손가락의 아비가 편성 되어 있을 경우, 스킬 3의 최종 위력 +2, 피해량 +20% (사망한 인원 포함, E.G.O 스킬 제외)\n\n[거미집 아비 전용 효과]\n자신과 같은 손가락의 제자가 편성 되어 있을 경우, 스킬 3의 피해량 +40% (사망한 인원 포함, E.G.O 스킬 제외)\n\n[거미집의 검 료슈 전용 효과]\n생존한 아군이 없으면, 스킬 피해량 +40%\n‘공간참 - 잔 [空間斬 - 殘]’의 마지막 코인 적중 시, 최종 피해량의 40%만큼 참격 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].desc
   limit: do 1200 znaków
   EN: Turn Start: Activates when there are 5 or more "The House of Spiders" Identities (counts all Identities in the Team)\n\nAllies deal +20% Slash damage\n\n"The House of Spiders" units:\n- Skill 1 Clash Power +1\n- Skill 2 Base Power +1\n- Skill 3 Coin Power +(3 / # of Coins) (min 1, rounded down)\n\n[The House of Spiders: Apprentice exclusive effects]\nWhen an Apprentice's Nursefather is in the Team: Skill 3 gains Final Power +2 and deals +20% damage (activates even when the Nursefather is defeated; excluding E.G.O Skills)\n\n[The House of Spiders: Nursefather exclusive effects]\nWhen a Nursefather's Apprentice is in the Team: Skill 3 deals +40% damage (activates even when the Apprentice is defeated; excluding E.G.O Skills)\n\n[Blade of the House of Spiders Ryōshū exclusive effects]\nIf there are no surviving allies, Skills deal +40% damage\nOn final Coin Hit using Rend Space - Echoshear [空間斬 - 殘], deal Slash damage equal to 40% of the Coin's final damage
   PL: Na początku tury: aktywuje się, gdy w składzie jest co najmniej 5 Tożsamości z Domu Pająków (liczy się cały skład).\n\nSojusznicy zadają +20% obrażeń Cięcia\n\nJednostki z Domu Pająków:\n- Moc Starcia Umiejętności 1 +1\n- Moc Bazowa Umiejętności 2 +1\n- Moc Monet Umiejętności 3 +(3/liczba Monet) (min. 1, zaokrąglone w dół)\n\n[Efekt tylko dla Ucznia Domu Pająków]\nJeżeli w składzie jest Ojciec tego samego Palca: Umiejętność 3 zyskuje Moc Końcową +2 i zadaje +20% obrażeń (liczą się też polegli; nie dotyczy Umiejętności E.G.O)\n\n[Efekt tylko dla Ojca Domu Pająków]\nJeżeli w składzie jest Uczeń tego samego Palca: Umiejętność 3 zadaje +40% obrażeń (liczą się też polegli; nie dotyczy Umiejętności E.G.O)\n\n[Efekt tylko dla Ostrza Domu Pająków Ryōshū]\nJeżeli nie ma żywych sojuszników, Umiejętności zadają +40% obrażeń\nPrzy trafieniu ostatnią Monetą „Cięcia przestrzeni - Echo [空間斬 - 殘]” zadaje obrażenia Cięcia równe 40% obrażeń końcowych


13. [AI · name] 비어있는 검좌대
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].name
   limit: do 40 znaków
   EN: Unladen Katanakake
   PL: Pusty Stojak na Miecz


14. [AI · simpleDesc] 스킬 1, 2, 3의 <noparse>위력 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=93051].simpleDesc
   limit: do 120 znaków
   EN: Skills 1, 2, and 3 gain Power
   PL: <noparse>Wzrost Mocy</noparse> Umiejętności 1, 2 i 3


15. [AI · simpleDesc] 스킬 3 <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=93052].simpleDesc
   limit: do 120 znaków
   EN: Skill 3 deals more damage
   PL: Umiejętność 3: <noparse>Wzrost Obrażeń</noparse>


16. [AI · simpleDesc] 스킬 <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=93053].simpleDesc
   limit: do 120 znaków
   EN: Skills deal more damage
   PL: Umiejętności: <noparse>Wzrost Obrażeń</noparse>


17. [AI · simpleDesc] 최종 피해량에 비례해 참격 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=93054].simpleDesc
   limit: do 120 znaków
   EN: Deal Slash damage based on final damage
   PL: Obrażenia Cięcia proporcjonalne do obrażeń końcowych


18. [AI · simpleDesc] 스킬 3 최종 위력, <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=93055].simpleDesc
   limit: do 120 znaków
   EN: Skill 3 gains Final Power and deals more damage
   PL: Umiejętność 3 zyskuje Moc Końcową i <noparse>Wzrost Obrażeń</noparse>


19. [AI · simpleDesc] 아군 <noparse>참격 피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9305].simpleDesc[abilityID=9305].simpleDesc
   limit: do 120 znaków
   EN: Allies deal more Slash damage
   PL: Sojusznicy: <noparse>Wzrost Obrażeń od Cięcia</noparse>


20. [AI · desc] 턴 시작시 (현재 턴 수 + 현재 층 수)만큼 [RailWayTwoGift]을 얻고, [RailWayTwoGift] 효과에 아래 효과 중 랜덤 1종 적용 (최대 15회)\n- 가하는 분노 피해량 +10%\n- 가하는 색욕 피해량 +10%\n- 가하는 나태 피해량 +10%\n- 가하는 탐식 피해량 +10%\n- 가하는 우울 피해량 +10%\n- 가하는 오만 피해량 +10%\n- 가하는 질투 피해량 +10%
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9306].desc
   limit: do 430 znaków
   EN: Turn Start: Gain (Current Turn Count + Floor Count) [RailWayTwoGift]\n- [RailWayTwoGift] randomly gives one of the following effects (max 15 times):\n  · Deal +10% Wrath damage\n  · Deal +10% Lust damage\n  · Deal +10% Sloth damage\n  · Deal +10% Gluttony damage\n  · Deal +10% Gloom damage\n  · Deal +10% Pride damage\n  · Deal +10% Envy damage
   PL: Na początku tury zyskuje [RailWayTwoGift] w liczbie (obecna tura + obecne piętro), a efekt [RailWayTwoGift] stosuje losowo jeden z poniższych (maks. 15 razy)\n- Zadawane obrażenia Gniewu +10%\n- Zadawane obrażenia Żądzy +10%\n- Zadawane obrażenia Lenistwa +10%\n- Zadawane obrażenia Obżarstwa +10%\n- Zadawane obrażenia Przygnębienia +10%\n- Zadawane obrażenia Pychy +10%\n- Zadawane obrażenia Zazdrości +10%


21. [AI · name] 순환식무작위보상장치
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9306].name
   limit: do 50 znaków
   EN: RandomizedCyclicalRewardApparatus
   PL: CyklicznyLosowyAutomatNagród


22. [AI · simpleDesc] [RailWayTwoGift] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9306].simpleDesc[abilityID=9306].simpleDesc
   limit: do 120 znaków
   EN: Gain [RailWayTwoGift]
   PL: Zyskuje [RailWayTwoGift]


23. [AI · desc] 편성 순서가 가장 빠른 아군의 공격 적중 시 [AlriuneGift]을 가진 대상이 없으면, 해당 대상에게 [AlriuneGift] 부여 (턴당 1회, 집중 전투면, 부위로 판정)\n- [AlriuneGift]이 부여된 대상에게 사용하는 해당 아군의 기본 공격 스킬 최종 위력 +1, 가하는 피해량 +10%\n- [AlriuneGift]이 부여된 대상 사망 시 [AlriuneGift] 제거 후 무작위 적 1명에게 1~500의 탐식 피해 3회 (턴당 1회, 집중 전투면, 부위 파괴 및 적출 시에도 발동)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9307].desc
   limit: do 680 znaków
   EN: When the ally with the earliest Deployment Order hits an enemy, if no target has [AlriuneGift], inflict [AlriuneGift] on the target of the said attack (once per turn; in Focused Encounters, the Part)\n- The said ally's Base Attack Skills gain Final Power +1 and deal +10% damage against targets that have [AlriuneGift]\n- When a target that has [AlriuneGift] is defeated, remove [AlriuneGift] and deal 1~500 Gluttony damage 3 times to 1 random enemy (once per turn; in Focused Encounters, also activates when the Part is destroyed or severed)
   PL: Gdy sojusznik rozstawiony najwcześniej trafi wroga, a żaden cel nie ma [AlriuneGift], nakłada na ten cel [AlriuneGift] (raz na turę; w walce skupionej: część)\n- Podstawowe Umiejętności ataku tego sojusznika użyte na cel z [AlriuneGift] zyskują Moc Końcową +1 i zadają +10% obrażeń\n- Gdy cel z [AlriuneGift] zginie, [AlriuneGift] zostaje usunięty, a 1 losowy wróg otrzymuje 3 razy 1–500 obrażeń Obżarstwa (raz na turę; w walce skupionej aktywuje się też przy zniszczeniu lub odcięciu części)


24. [AI · name] 분홍 꽃잎을 휘날리던 환상체의 알
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9307].name
   limit: do 70 znaków
   EN: The Egg of an Abnormality that Scattered Pink Petals
   PL: Jajo Anomalii Rozsiejącej Różowe Płatki


25. [AI · simpleDesc] 최종 위력, <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9307].simpleDesc[abilityID=93071].simpleDesc
   limit: do 120 znaków
   EN: Gain Final Power and deal more damage
   PL: Moc Końcowa i <noparse>Wzrost Obrażeń</noparse>


26. [AI · simpleDesc] 무작위 적에게 탐식 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9307].simpleDesc[abilityID=93072].simpleDesc
   limit: do 120 znaków
   EN: Deal Gluttony damage to a random enemy
   PL: Obrażenia Obżarstwa losowemu wrogowi


27. [AI · simpleDesc] [AlriuneGift] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9307].simpleDesc[abilityID=9307].simpleDesc
   limit: do 120 znaków
   EN: Inflict [AlriuneGift]
   PL: Nakłada [AlriuneGift]


28. [AI · desc] 자신의 속도가 스킬 메인 타겟보다 높으면, 속도 차이 1당 해당 스킬의 피해량 +10% (최대 30%)\n\n[H사 소속 인격 전용 효과]\nH사 소속 인격이 5인 이상이면, 이번 전투 동안 발동 (대기 인원 제외)\n\n스킬 3 피해량 +(50/코인 수)% (강화 스킬 포함)\n- 오만 속성일 경우 추가로 피해량 +20%\n\n[흑수 소속 인격 전용 효과]\n필두 소속 인격 기본 스킬의 코인 위력 +1\n\n자신의 [HeishouComboCount]만큼 기본 스킬의 <noparse>기본 위력 증가</noparse>\n- 탐식 속성이거나, 스킬 3인 경우, 대신 [HeishouComboCount] 당 기본 위력 +2로 적용
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9308].desc
   limit: do 830 znaków
   EN: If this unit is faster than the Skill's main target, the said Skill deals +10% damage for every speed difference (max 30%)\n\n[H Corp. Identity Exclusive Effect]\nIf there are 5+ "H Corp." Identities, activate the following effect for this Encounter (excluding Backup Identities)\n\nSkill 3 deals +(50 / # of Coins)% damage (including empowered Skills)\n- Pride Skills deal an additional +20% damage\n\n[Heishou Pack Identity Exclusive Effect]\n"Heishou Pack Adept" Identities' Base Skills gain Coin Power +1\n\nBase Skills gain Base Power equal to [HeishouComboCount] on this unit\n- Gluttony Skills and Skill 3 gain Base Power +2 for every [HeishouComboCount] instead
   PL: Jeżeli Szybkość tej jednostki przewyższa głównego celu Umiejętności, ta Umiejętność zadaje +10% obrażeń za każdy punkt różnicy Szybkości (maks. 30%)\n\n[Efekt tylko dla Tożsamości z H Corp.]\nJeżeli jest co najmniej 5 Tożsamości z H Corp., aktywuje się na czas tej walki (bez rezerwy)\n\nUmiejętność 3 zadaje +(50/liczba Monet)% obrażeń (także wzmocnione Umiejętności)\n- Umiejętności Pychy zadają dodatkowo +20% obrażeń\n\n[Efekt tylko dla Tożsamości z Watahy Heishou]\nPodstawowe Umiejętności Tożsamości-Przodowników zyskują Moc Monet +1\n\nPodstawowe Umiejętności zyskują <noparse>Wzrost Mocy Bazowej</noparse> równy [HeishouComboCount] tej jednostki\n- Umiejętności Obżarstwa i Umiejętność 3 zamiast tego zyskują Moc Bazową +2 za każdy [HeishouComboCount]


29. [AI · name] 용 문양 놀이패
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9308].name
   limit: do 40 znaków
   EN: Dragon-Motif Playing Tiles
   PL: Żeton ze Smokiem


30. [AI · simpleDesc] 스킬 3 피해량, 기본 스킬 <noparse>위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9308].simpleDesc[abilityID=93081].simpleDesc
   limit: do 120 znaków
   EN: Skill 3 deals more damage and gains Base Power
   PL: Umiejętność 3: więcej obrażeń; Podstawowe Umiejętności: <noparse>Wzrost Mocy</noparse>


31. [AI · simpleDesc] [HeishouComboCount]만큼 <noparse>기본 위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9308].simpleDesc[abilityID=93082].simpleDesc
   limit: do 120 znaków
   EN: Gain Base Power equal to [HeishouComboCount]
   PL: <noparse>Wzrost Mocy Bazowej</noparse> równy [HeishouComboCount]


32. [AI · simpleDesc] 속도 차이만큼 <noparse>피해량 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9308].simpleDesc[abilityID=9308].simpleDesc
   limit: do 120 znaków
   EN: Deal more damage equal to Speed difference
   PL: <noparse>Wzrost Obrażeń</noparse> zależny od różnicy Szybkości


33. [AI · desc] 부정적인 효과를 6개 이상 보유한 적에게 사용하는 스킬 피해량 +20% (집중 전투면, 부위로 판정)\n\n[가주 후보 이스마엘 전용 효과]\n부정적인 효과를 6개 이상 보유한 적에게 사용하는 기본 스킬 최종 위력 +(8/코인 수) (최소 1, 소수점 <noparse>버림</noparse>, 집중 전투면, 부위로 판정)\n\n‘적춘’ 스킬의 공격 시작 전 메인 타겟의 [Burst]이 20 이상이면, 마지막 코인 적중 시 최종 피해량의 100%만큼 메인 타겟에게 질투 피해\n\n[StartXichun] 효과로 얻는 [StartXichun]을 2배로 얻음\n\n다른 아군 인격의 스킬이 일방 공격으로 적에게 적중 시 [WaitingXichun] 1 얻음 (스킬당 1회)\n\n전투 시작시 [WaitingXichun]이 3이면, 스킬 순서상 가장 먼저 ‘적격 - 시[始]’를 무작위 대상에게 사용함 (자신이 대기해제 또는 복귀한 턴에는 발동하지 않음)\n\n턴 종료시 자신이 흐트러짐 상태면, 흐트러짐 상태를 해제하고 다음 턴 시작시, 모든 아군에게 [AttackUp] 1 부여 (전투당 1회, 강제 흐트러짐 제외)
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].desc
   limit: do 1320 znaków
   EN: Deal +20% damage using Skills against enemies that have 6+ negative effects (checked per Part in Focused Encounters)\n\n[Family Hierarch Candidate Ishmael Exclusive Effect]\nBase Skills used against enemies that have 6+ negative effects gain +(8 / # of Coins) Final Power (min 1, rounded down; in Focused Encounters, the Part)\n\nBefore using "Crimson Spring", if the main target has 20+ [Burst], the final Coin deals additional Envy damage to the main target equal to 100% final damage On Hit\n\nDouble the amount of [StartXichun] gained via the [StartXichun] effect\n\nWhen another allied Identity hits an enemy using an Unopposed Attack, gain 1 [WaitingXichun] (once per Skill)\n\nCombat Start: If this unit has 3 [WaitingXichun], use "Crimson Strike - Launcher [始]" against a random target before any other Skills (does not activate on the turn this unit Substitutes in or Returns to the field)\n\nTurn End: When Staggered, recover from Stagger, then apply 1 [AttackUp] to all allies at the start of the next turn (once per Encounter; excluding forced Stagger)
   PL: Umiejętności użyte na wroga z co najmniej 6 negatywnymi efektami zadają +20% obrażeń (w walce skupionej: część)\n\n[Efekt tylko dla Kandydata na głowę rodu Ishmael]\nPodstawowe Umiejętności użyte na wroga z co najmniej 6 negatywnymi efektami zyskują Moc Końcową +(8/liczba Monet) (min. 1, zaokrąglone <noparse>w dół</noparse>; w walce skupionej: część)\n\nJeżeli przed rozpoczęciem ataku Umiejętnością „Szkarłatna wiosna” główny cel ma co najmniej 20 [Burst], przy trafieniu ostatnią Monetą zadaje głównemu celowi obrażenia Zazdrości równe 100% obrażeń końcowych\n\nZyskuje podwójną ilość [StartXichun] z efektu [StartXichun]\n\nGdy Umiejętność innej sojuszniczej Tożsamości trafi wroga atakiem nieopartym, zyskuje 1 [WaitingXichun] (raz na Umiejętność)\n\nNa początku walki, jeżeli [WaitingXichun] wynosi 3, jako pierwsza w kolejce używa „Szkarłatny cios - Inicjacja” na losowym celu (nie aktywuje się w turze Wejścia Rezerwy lub Powrotu tej jednostki)\n\nNa koniec tury, jeżeli jest Przełamana, wychodzi z Przełamania, a na początku następnej tury nakłada 1 [AttackUp] na wszystkich sojuszników (raz na walkę; nie dotyczy wymuszonego Przełamania)


34. [AI · name] 붉은 부채
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].name
   limit: do 40 znaków
   EN: Crimson Fan
   PL: Szkarłatny Wachlarz


35. [AI · simpleDesc] 기본 스킬 최종 <noparse>위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=93091].simpleDesc ; dataList[id=9312].simpleDesc[abilityID=93123].simpleDesc
   limit: do 120 znaków
   EN: Base Skills gain Final Power
   PL: Podstawowe Umiejętności: <noparse>Wzrost Mocy Końcowej</noparse>


36. [AI · simpleDesc] ‘적춘’ 적중 시 질투 피해
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=93092].simpleDesc
   limit: do 120 znaków
   EN: Deal Envy damage On Hit using "Crimson Spring"
   PL: Obrażenia Zazdrości przy trafieniu „Szkarłatną wiosną”


37. [AI · simpleDesc] [StartXichun] 2배로 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=93093].simpleDesc
   limit: do 120 znaków
   EN: Gain twice as much [StartXichun]
   PL: Zyskuje podwójną ilość [StartXichun]


38. [AI · simpleDesc] [WaitingXichun] 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=93094].simpleDesc
   limit: do 120 znaków
   EN: Gain [WaitingXichun]
   PL: Zyskuje [WaitingXichun]


39. [AI · simpleDesc] 흐트러짐 해제, 모든 아군에게 [AttackUp] 부여
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=93095].simpleDesc
   limit: do 120 znaków
   EN: Recover from Stagger and apply [AttackUp] to all allies
   PL: Wychodzi z Przełamania; nakłada [AttackUp] na wszystkich sojuszników


40. [AI · simpleDesc] 부정적인 효과가 많은 적에게 <noparse>피해량 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9309].simpleDesc[abilityID=9309].simpleDesc
   limit: do 120 znaków
   EN: Deal more damage against enemies that have multiple negative effects
   PL: <noparse>Wzrost Obrażeń</noparse> przeciw wrogom z wieloma negatywnymi efektami


41. [AI · desc] 수감자가 흐트러졌을 때, 흐트러짐 상태인 동안 물리 내성이 0.5로 적용됨 (전투당 1회, 강제 흐트러짐 제외)\n- H사 인격이면, 최대 체력의 50%만큼 회복\n- 흐트러짐 상태를 즉시 해제하는 경우, 이 효과의 발동 횟수를 차감하지 않음\n\n[흑수 - 오 필두 이상 전용 효과]\n턴 시작시 [BreakthroughHorse] 3 얻음\n\n자신의 속도가 스킬로 지정한 대상보다 높으면, ‘선봉주파’와 ‘흑풍마각월참’의 코인 위력 +2
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9310].desc
   limit: do 700 znaków
   EN: When a Sinner becomes Staggered, their Attack Type Resist. is fixed to 0.5 while Staggered (once per Encounter; excluding forced Staggers)\n- If the said Sinner is an "H Corp." Identity, heal 50% HP\n- Immediately recovering from Stagger does not count toward the limit of this effect's activation\n\n[Heishou Pack - Wu Branch Adept Yi Sang Exclusive Effect]\nTurn Start: Gain 3 [BreakthroughHorse]\n\nIf this unit's Speed is faster than the Skill's targeted unit, "Cavalry's Vanguard Charge" and "Obsidian Stormrider's Crescent Decapitator" gain +2 Coin Power
   PL: Gdy Grzesznik zostanie Przełamany, do końca Przełamania jego odporność fizyczna wynosi 0,5 (raz na walkę; nie dotyczy wymuszonego Przełamania)\n- Jeżeli to Tożsamość z H Corp., odzyskuje 50% Maks. HP\n- Natychmiastowe wyjście z Przełamania nie zużywa aktywacji tego efektu\n\n[Efekt tylko dla Watahy Heishou - Przodownika Gałęzi Wu i wyższych]\nNa początku tury zyskuje 3 [BreakthroughHorse]\n\nJeżeli Szybkość tej jednostki przewyższa cel wskazany Umiejętnością, „Szarża awangardy” i „Półksiężycowe ścięcie Czarnego Wichru” zyskują Moc Monet +2


42. [AI · name] 검은 면갑
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9310].name
   limit: do 40 znaków
   EN: Black Faceguard
   PL: Czarna Przyłbica


43. [AI · simpleDesc] [BreakthroughHorse] 얻음, 코인 <noparse>위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9310].simpleDesc[abilityID=93101].simpleDesc
   limit: do 120 znaków
   EN: Gain [BreakthroughHorse] and Coin Power
   PL: Zyskuje [BreakthroughHorse] i <noparse>Wzrost Mocy</noparse> Monet


44. [AI · simpleDesc] 흐트러짐 상태인 동안 물리 내성 0.5로 적용
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9310].simpleDesc[abilityID=9310].simpleDesc
   limit: do 120 znaków
   EN: Fix Attack Type Resist. to 0.5 while Staggered
   PL: Odporność fizyczna 0,5 podczas Przełamania


45. [AI · desc] 공격 종료 시 적에게 주살 종류가 부여되어 있으면 아래 효과 적용 (턴당 2회)\n- 대상의 [Burst] 횟수 3 증가\n- 자신의 [Breath] 위력 5 얻음, [Breath] 횟수 2 증가\n\n[BurstPoison]으로 인해 적에게 [Burst] 피해 발동 시, 해당 피해만큼 질투 피해를 추가로 줌\n\n[흑수 - 사 소속 전용 효과]\n턴 시작시, 자신의 [SnakeStance]당 [CriticalDamageUp] 1 얻음\n\n흑수 - 사 로쟈의 ‘절명사난’, 흑수 - 사 그레고르의 ‘절사완철’, 흑수 - 사 필두 뫼르소의 ‘절사교살’ 또는 ‘패사절명사난’ 사용시, 메인 타겟에게 [BurstPoison] 부여\n\n[BurstPoison]이 있는 대상에게 스킬 3 사용시, 최종 위력 +(5/코인 수) (최소 1, 소수점 <noparse>버림</noparse>, 강화 스킬 포함)
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].desc
   limit: do 1060 znaków
   EN: Attack End: If the enemy has any type of Deathrite, activate the following effects (2 times per turn)\n- Inflict +3 [Burst] Count on target\n- Gain 5 [Breath] Potency and +2 [Breath] Count\n\nWhen [BurstPoison] triggers [Burst] damage on an enemy, deal additional Envy damage equal to that damage\n\n[Heishou Pack - Si Branch Identity Exclusive Effect]\nTurn Start: Gain 1 [CriticalDamageUp] for every [SnakeStance] on self\n\nWhen Heishou Pack - Si Branch Rodion uses "Serpent's Mortal Flurry", Heishou Pack - Si Branch Gregor uses "Serpentshear Puncturing Arm", or Heishou Pack - Si Branch Adept Meursault uses "Garroting Serpentcoil" or "Headserpent's Mortal Flurry", inflict [BurstPoison] on the main target\n\nWhen using Skill 3 against a target that has [BurstPoison], Final Power +(5 / # of Coins) (min 1, rounded down; including empowered Skills)
   PL: Na koniec ataku, jeżeli wróg ma nałożony dowolny rodzaj Obrzędu Śmierci, stosuje poniższe efekty (2 razy na turę)\n- Licznik [Burst] celu rośnie o 3\n- Zyskuje 5 Siły [Breath], a Licznik [Breath] rośnie o 2\n\nGdy [BurstPoison] wywoła na wrogu obrażenia [Burst], zadaje dodatkowo obrażenia Zazdrości równe tym obrażeniom\n\n[Efekt tylko dla Watahy Heishou - Gałęzi Si]\nNa początku tury zyskuje 1 [CriticalDamageUp] za każdy [SnakeStance] na tej jednostce\n\nGdy Wataha Heishou - Gałąź Si Rodion użyje „Śmiertelnej nawały węża”, Wataha Heishou - Gałąź Si Gregor użyje „Przebijającego ramienia wężowych nożyc”, a Wataha Heishou - Przodownik Gałęzi Si Meursault użyje „Duszącego splotu węża” lub „Śmiertelnej nawały Głowy Węży”, nakłada [BurstPoison] na głównego celu\n\nPrzy użyciu Umiejętności 3 na cel z [BurstPoison] Moc Końcowa +(5/liczba Monet) (min. 1, zaokrąglone <noparse>w dół</noparse>; także wzmocnione Umiejętności)


46. [AI · name] 뱀 비늘 목도리
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].name
   limit: do 40 znaków
   EN: Snakeskin Scarf
   PL: Szal z Wężowej Łuski


47. [AI · simpleDesc] [BurstPoison] 피해만큼 질투 피해
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].simpleDesc[abilityID=93111].simpleDesc
   limit: do 120 znaków
   EN: Deal Envy damage equal to [BurstPoison] damage
   PL: Obrażenia Zazdrości równe obrażeniom [BurstPoison]


48. [AI · simpleDesc] [CriticalDamageUp] 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].simpleDesc[abilityID=93112].simpleDesc
   limit: do 120 znaków
   EN: Gain [CriticalDamageUp]
   PL: Zyskuje [CriticalDamageUp]


49. [AI · simpleDesc] [BurstPoison] 부여
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].simpleDesc[abilityID=93113].simpleDesc
   limit: do 120 znaków
   EN: Inflict [BurstPoison]
   PL: Nakłada [BurstPoison]


50. [AI · simpleDesc] 스킬 3 최종 <noparse>위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].simpleDesc[abilityID=93114].simpleDesc
   limit: do 120 znaków
   EN: Skill 3 gains Final Power
   PL: Umiejętność 3: <noparse>Wzrost Mocy Końcowej</noparse>


51. [AI · simpleDesc] 대상의 [Burst] 횟수 증가, [Breath] 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9311].simpleDesc[abilityID=9311].simpleDesc
   limit: do 120 znaków
   EN: Inflict [Burst] Count on target; gain [Breath]
   PL: Licznik [Burst] celu rośnie; zyskuje [Breath]


52. [AI · desc] [Breath] 위력 또는 [Breath] 횟수를 부여 또는 획득하는 공격 스킬을 보유한 인격이 크리티컬 적중 시, 다음 턴에 [CriticalDamageUp] 1 얻음 (턴당 인격당 1회)\n- [Burst] 위력 또는 [Burst] 횟수를 부여하는 스킬이면, 대신 2 얻음\n\n[<noparse>취수야객</noparse> 싱클레어 전용 효과]\n스테이지 첫 등장시, [DrunkAwakeningAlly] 1 얻음 (전투당 1회)\n\n[SipOfAlcoholAlly]이 4 이상이면, 받는 피해량 -20%\n\n[Burst] 위력을 15 이상 보유한 적에게 사용하는 기본 공격 스킬 최종 위력 +(8/코인 수) (최소 1, 소수점 버림)
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9312].desc
   limit: do 780 znaków
   EN: When an Identity with an Attack Skill that applies or gains [Breath] Potency or [Breath] Count hits Critically, gain 1 [CriticalDamageUp] next turn (once per turn per Identity)\n- If the Skill inflicts [Burst] Potency or [Burst] Count, gain 2 [CriticalDamageUp] instead\n\n[<noparse>Night Drifter of the Drunken Palm</noparse> Sinclair Exclusive Effect]\nUpon entering the Encounter for the first time, gain 1 [DrunkAwakeningAlly] (once per Encounter)\n\nIf this unit has 4+ [SipOfAlcoholAlly], take -20% damage\n\nBase Attack Skills used against enemies that have 15+ [Burst] Potency gain +(8 / # of Coints) Final Power (min 1, rounded down)
   PL: Gdy Tożsamość z Umiejętnością ataku nakładającą lub zyskującą Siłę [Breath] lub Licznik [Breath] trafi krytycznie, w następnej turze zyskuje 1 [CriticalDamageUp] (raz na turę na Tożsamość)\n- Jeżeli Umiejętność nakłada Siłę lub Licznik [Burst], zamiast tego zyskuje 2\n\n[Efekt tylko dla <noparse>Nocnego Wędrowca Pijanej Dłoni</noparse> Sinclaira]\nPrzy pierwszym pojawieniu się w etapie zyskuje 1 [DrunkAwakeningAlly] (raz na walkę)\n\nPrzy co najmniej 4 [SipOfAlcoholAlly] otrzymywane obrażenia -20%\n\nPodstawowe Umiejętności ataku użyte na wroga z co najmniej 15 Siły [Burst] zyskują Moc Końcową +(8/liczba Monet) (min. 1, zaokrąglone w dół)


53. [AI · name] 맑은 술병
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9312].name
   limit: do 40 znaków
   EN: Bottle of Clear Wine
   PL: Butelka Czystego Wina


54. [AI · simpleDesc] [DrunkAwakeningAlly] 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9312].simpleDesc[abilityID=93121].simpleDesc
   limit: do 120 znaków
   EN: Gain [DrunkAwakeningAlly]
   PL: Zyskuje [DrunkAwakeningAlly]


55. [AI · simpleDesc] 받는 <noparse>피해량 감소</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9312].simpleDesc[abilityID=93122].simpleDesc
   limit: do 120 znaków
   EN: Take less damage
   PL: <noparse>Spadek otrzymywanych obrażeń</noparse>


56. [AI · simpleDesc] 다음 턴에 [CriticalDamageUp] 얻음
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9312].simpleDesc[abilityID=9312].simpleDesc
   limit: do 120 znaków
   EN: Gain [CriticalDamageUp] next turn
   PL: W następnej turze zyskuje [CriticalDamageUp]


57. [AI · desc] 합 시작 시 적의 [Burst] 위력이 40/60/80 이상일 경우 해당 적의 합 위력이 1/2/3만큼 감소 (집중 전투인 경우, 부위를 기준으로 판정)\n\n[세븐 협회 소속 인격 전용 효과]\n위 효과 대신 아래 효과 적용\n- 합 시작 시 적의 [Burst] 위력이 20/30/40 이상일 경우 해당 적의 합 위력이 3/4/5만큼 감소 (집중 전투인 경우, 부위를 기준으로 판정)\n\n세븐 협회 소속 인격 편성 2/3/4인 이상이면, 이번 전투 동안 세븐 협회 소속 인격의 기본 공격 스킬에 아래 효과 발동 (대기 인원 제외)\n- 2인 이상: 물리 내성 또는 죄악 내성이 취약인 적에게 가하는 피해량 +70%\n- 3인 이상: 공격 시작 전 메인 타겟의 [Burst] 위력이 7 이상이면, 해당 스킬의 최종 위력 +2\n- 4인 이상: 공격 시작 전 메인 타겟의 [Burst] 횟수가 7 이상이면, 해당 스킬의 코인 위력 +2
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9313].desc
   limit: do 990 znaków
   EN: Clash Start: If the enemy has 40+/60+/80+ [Burst] Potency, the said enemy loses 1/2/3 Clash Power (in Focused Encounters, the Part)\n\n[Seven Association Identity Exclusive Effect]\nReplace the above effect with the following:\n- Clash Start: If the enemy has 20+/30+/40+ [Burst] Potency, the said enemy loses 3/4/5 Clash Power (in Focused Encounters, the Part)\n\nIf there are 2+/3+/4+ Seven Association Identities, their Base Attack Skills gain the following effects for this Encounter (excluding Backup Units):\n- 2+: Deal +70% damage to enemies with a Fatal Attack Type or Affinity Resist.\n- 3+: Before Attack: If the main target has 7+ [Burst] Potency, the said Skill gains Final Power +2\n- 4+: Before Attack: If the main target has 7+ [Burst] Count, the said Skill gains Coin Power +2
   PL: Na początku Starcia, jeżeli wróg ma co najmniej 40/60/80 Siły [Burst], jego Moc Starcia maleje o 1/2/3 (w walce skupionej: część)\n\n[Efekt tylko dla Tożsamości ze Stowarzyszenia Seven]\nZamiast powyższego efektu stosuje się poniższy\n- Na początku Starcia, jeżeli wróg ma co najmniej 20/30/40 Siły [Burst], jego Moc Starcia maleje o 3/4/5 (w walce skupionej: część)\n\nJeżeli w składzie są co najmniej 2/3/4 Tożsamości ze Stowarzyszenia Seven, na czas tej walki ich Podstawowe Umiejętności ataku zyskują poniższe efekty (bez rezerwy)\n- Co najmniej 2: +70% obrażeń przeciw wrogom z odpornością fizyczną lub na grzech na poziomie Krytycznym\n- Co najmniej 3: jeżeli przed rozpoczęciem ataku główny cel ma co najmniej 7 Siły [Burst], ta Umiejętność zyskuje Moc Końcową +2\n- Co najmniej 4: jeżeli przed rozpoczęciem ataku główny cel ma co najmniej 7 Licznika [Burst], ta Umiejętność zyskuje Moc Monet +2


58. [AI · name] 세븐 협회 뱃지
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9313].name
   limit: do 40 znaków
   EN: Seven Association Badge
   PL: Odznaka Stowarzyszenia Seven


59. [AI · simpleDesc] 내성이 취약인 적에게 <noparse>피해량 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9313].simpleDesc[abilityID=93131].simpleDesc
   limit: do 120 znaków
   EN: Deal more damage to enemies with Fatal Resist.
   PL: <noparse>Wzrost Obrażeń</noparse> przeciw wrogom z Krytyczną odpornością


60. [AI · simpleDesc] 최종 위력, 코인 <noparse>위력 증가</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9313].simpleDesc[abilityID=93132].simpleDesc
   limit: do 120 znaków
   EN: Gain Final Power and Coin Power
   PL: Moc Końcowa i <noparse>Wzrost Mocy</noparse> Monet


61. [AI · simpleDesc] 적의 <noparse>합 위력 감소</noparse>
   źródło: EGOgift_cultivation-BokGak.json :: dataList[id=9313].simpleDesc[abilityID=9313].simpleDesc
   limit: do 120 znaków
   EN: Enemy loses Clash Power
   PL: <noparse>Spadek Mocy Starcia</noparse> wroga


62. [AI · desc] [편성 1번 인격 전용 효과]\n\n다른 아군이 일방공격으로 적에게 적중 시, 다음 턴에 [AttackUp] 1 얻음 (턴 당, 인격 당 1회, 턴 당 최대 6회)\n\n다른 아군이 [RetreatForCommon] 했다면, 다음 턴에 [SlashResultUp] 1, [SlashDamageUp] 1 얻음 (턴 당 최대 1회)\n\n조건을 모두 만족했다면, 다음 턴에 [ResultEnhancement] 1 얻음 (턴 당 최대 1회)\n\n[홍원 군주 홍루 전용 효과]\n기본 스킬의 코인 위력 +1, 기본 위력 +2\n\n[HeishouSynergy] 수치 3당 기본 스킬의 최종 위력 +1 (최대 3)\n\n이번 턴 동안 흑수 소속 인격이 사용한 스킬 갯수 만큼 다음 턴 시작 시 <noparse>공격 레벨 증가</noparse> (최대 7)
   źródło: EGOgift_cultivation.json :: dataList[id=9821].desc
   limit: do 910 znaków
   EN: [Effects apply only to #1 Deployed Identity]\n\nWhen other allies use an Unopposed Attack to hit an enemy, gain 1 [AttackUp] next turn (they can activate this only once per turn per Identity; effect itself activates up to 6 times per turn)\n\nWhen other allies [RetreatForCommon], gain 1 [SlashResultUp] and 1 [SlashDamageUp] next turn (once per turn)\n\nWhen all above conditions are met, gain 1 [ResultEnhancement] next turn (once per turn)\n\n[The Lord of Hongyuan Hong Lu Exclusive Effect]\nBase Skills gain Coin Power +1 and Base Power +2\n\nBase Skills gain Final Power +1 for every 3 [HeishouSynergy] (max 3)\n\nGain Offense Level at the next Turn Start equal to the number of Skills used by "Heishou Pack" Identities this turn
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #1]\n\nGdy inni sojusznicy trafią wroga Atakiem Jednostronnym, następna tura zyskuje 1 [AttackUp] (każda Tożsamość wywołuje to 1 raz na turę; efekt działa maks. 6 razy na turę)\n\nGdy inni sojusznicy wykonają [RetreatForCommon], następna tura zyskuje 1 [SlashResultUp] i 1 [SlashDamageUp] (maks. 1 raz na turę)\n\nJeżeli wszystkie powyższe warunki są spełnione, następna tura zyskuje 1 [ResultEnhancement] (maks. 1 raz na turę)\n\n[Efekt tylko dla Władcy Hongyuan Hong Lu]\nPodstawowe Umiejętności zyskują Moc Monet +1 i Moc Bazową +2\n\nPodstawowe Umiejętności zyskują Moc Końcową +1 za każde 3 [HeishouSynergy] (maks. 3)\n\nNa początku następnej tury zyskuje <noparse>Wzrost Poziomu Ataku</noparse> równy liczbie Umiejętności użytych w tej turze przez Tożsamości z Watahy Heishou (maks. 7)


63. [AI · desc] [편성 6번 인격 전용 효과]\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬(E.G.O 스킬 포함)을 사용하여 합 승리 시, 체력 20 회복하고 다음 턴에 [AttackUp] 3, [DefenseUp] 3 얻음 (턴 당 최대 1회)\n- 가주 후보 소속이면 추가 효과로 자신을 포함한 모든 아군에게 다음 턴에 [Agility] 1, [Protection] 1, [AttackUp] 3 부여\n\n[가주 후보 이스마엘 인격 전용 효과]\n기본 스킬 코인 적중 시 [Combustion], [Laceration], [Vibration], [Sinking] 중 랜덤 1종의 횟수 2 증가 (턴당 스킬 2회 적용)\n\n적에게 ‘적격 - 시[始]’ 사용시, [HitResistDown] 1, [SlashResistDown] 2 부여
   źródło: EGOgift_cultivation.json :: dataList[id=9825].desc
   limit: do 870 znaków
   EN: [Effects apply only to #6 Deployed Identity]\n\nWhen using an Attack Skill(including E.G.O Skills) that inflicts [Burst] Potency or [Burst] Count to win a clash, heal 20 HP, gain 3 [AttackUp], and gain 3 [DefenseUp] next turn (once per turn)\n- If this unit is a Family Hierarch Candidate: apply 1 [Agility], 1 [Protection], and 3 [AttackUp] to all allies, including this unit\n\n[Family Hierarch Candidate Ishmael Exclusive Effect]\nOn Base Skill Coin Hit, inflict +2 Count among [Combustion], [Laceration], [Vibration], and [Sinking] (selected randomly; 2 times per Skill per turn)\n\nUpon using "Crimson Strike - Launcher [始]" against the enemy, inflict 1 [HitResistDown] and 2 [SlashResistDown]
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #6]\n\nGdy wygra Starcie Umiejętnością ataku (łącznie z Umiejętnościami E.G.O) nakładającą Siłę lub Licznik [Burst], leczy 20 HP, a następna tura zyskuje 3 [AttackUp] i 3 [DefenseUp] (maks. 1 raz na turę)\n- Frakcja Kandydata na głowę rodu dodatkowo nakłada na wszystkich sojuszników, łącznie z tą jednostką, 1 [Agility], 1 [Protection] i 3 [AttackUp] następnej tury\n\n[Efekt tylko dla Tożsamości Kandydat na głowę rodu Ishmael]\nPrzy trafieniu Monetą Podstawowej Umiejętności zwiększa o 2 Licznik losowego statusu spośród [Combustion], [Laceration], [Vibration] i [Sinking] (2 razy na Umiejętność na turę)\n\nPrzy użyciu „Szkarłatny cios - Inicjacja” na wroga nakłada 1 [HitResistDown] i 2 [SlashResistDown]


64. [AI · simpleDesc] [Combustion], [Laceration], [Vibration], [Sinking] 중 랜덤 1종 횟수 증가
   źródło: EGOgift_cultivation.json :: dataList[id=9825].simpleDesc[abilityID=98251].simpleDesc
   limit: do 130 znaków
   EN: Inflict Count among [Combustion], [Laceration], [Vibration], and [Sinking] (selected randomly)
   PL: Zwiększa Licznik losowego statusu spośród [Combustion], [Laceration], [Vibration] i [Sinking]


65. [AI · simpleDesc] [HitResistDown], [SlashResistDown] 부여
   źródło: EGOgift_cultivation.json :: dataList[id=9825].simpleDesc[abilityID=98252].simpleDesc
   limit: do 120 znaków
   EN: Inflict [HitResistDown] and [SlashResistDown]
   PL: Nakłada [HitResistDown] i [SlashResistDown]
