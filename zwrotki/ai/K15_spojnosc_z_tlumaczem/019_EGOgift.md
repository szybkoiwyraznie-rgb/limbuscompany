# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `EGOgift` · elementów: 45

1. [AI · name] 탱고 닭양념장
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9703].name
   EN: Tango Marinade
   PL: Kurza marynata tango

2. [AI · name] 슬픈 봉제인형
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9711].name
   EN: Sad Plushie
   PL: Smutna Pluszak

3. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 가하는 참격 피해량 +50%\n\n검계 소속일 경우 스킬 1의 코인 위력 +1, 해당 스킬이 단일 코인인 경우에는 코인 위력 +3.\n\n[검계 우두머리 뫼르소 전용 효과] '육참' 스킬을 장착한 턴 동안 흐트러지지 않음. '육참' 스킬 합 최종 위력 -36, '골단' 스킬의 가하는 피해량 +50%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9720].desc
   EN: Turn Start: Activates when there are 3 or more Blade Lineage Identities (only counts Identities on the field)\n\nAll allies deal +50% more Slash damage\n\nBlade Lineage Identities: Skill 1 gains Coin Power +1; Single-Coin Skill 1 gains Coin Power +3\n\n[Blade Lineage Mentor Meursault Only] Cannot be Staggered for the turn this unit equips "Yield My Flesh". "Yield My Flesh" Skill Final Clash Power -36, "To Claim Their Bones" Skill deals +50% damage
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nWszyscy sojusznicy zadają +50% obrażeń Cięcia.\n\nTożsamości Rodu Ostrza: Umiejętność 1 zyskuje Moc Monet +1; jeżeli ta Umiejętność ma jedną monetę, zyskuje Moc Monet +3.\n\n[Wyłącznie dla Przywódca Rodu Ostrza Meursault] Podczas tury, w której wyposażono Umiejętność „Oddam Ciało”, nie podlega Przełamaniu. Umiejętność „Oddam Ciało” zyskuje Moc Końcową Starcia -36, Umiejętność „Zmiażdżyć kości” zadaje +50% obrażeń.

4. [AI · simpleDesc] '육참' 스킬 합 최종 위력 -24,'골단' 스킬의 가하는 피해량 +50%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9720].simpleDesc[abilityID=97202].simpleDesc
   EN: 'Yield My Flesh' Skill Final Clash Power -24; 'To Claim Your Bones' deals +50% damage
   PL: Umiejętność „Oddam Ciało” zyskuje Moc Końcową Starcia -24, „Zmiażdżyć kości” zadaje +50% obrażeń

5. [AI · name] 기쁜 봉제인형
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9765].name
   EN: Jolly Plushie
   PL: Wesoła Pluszak

6. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태가 해제되고, 다음 턴 시작 시 모든 적에게 [Sinking] 위력 4, [Sinking] 횟수 4 부여 (전투당 1회 발동, 강제 흐트러짐 제외, 집중 전투에서는 부위로 판정)\n- 편성된 인격 중 워더링하이츠 소속과 에드가 가문 소속 인격의 합 2명당 전투당 발동 횟수가 1씩 증가 (최대 전투당 4회까지 발동 가능, 대기인원 포함)\n\n적 처치 시 [Sinking] 횟수가 가장 낮은 적 1명의 [Sinking] 횟수 2 증가 (턴당 3회 발동, 집중 전투에서는 부위로 판정)
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9432].desc
   EN: Turn End: when Staggered, recover from Stagger; then, at the next Turn Start, inflict 4 [Sinking] Potency and 4 [Sinking] Count to all enemies (once per Encounter; in Focused Encounters, on all Parts)\n- The above effect activates ((deployed "Wuthering Heights" Identities + deployed "Edgar Family" Identities) / 2) more times per Encounter (max 4 times per Encounter; including Backup Units)\n\nOn Kill, 1 enemy that has the least [Sinking] Count gains +2 [Sinking] Count (3 times per turn; in Focused Encounters, the Part)
   PL: Na koniec tury, gdy przełamie, dochodzi do siebie z Przełamania, a na początku następnej tury nakłada 4 Moc [Sinking] i 4 Licznika [Sinking] na wszystkich wrogów (1 raz na potyczkę, poza wymuszonym Przełamaniem, w potyczkach skupionych liczone per Partia)\n- Liczba aktywacji na potyczkę rośnie o 1 za każdą parę Tożsamości Wuthering Heights i Rodu Edgarów w składzie (maks. 4 na potyczkę, łącznie z rezerwą)\n\nPrzy zabiciu wroga zwiększa Licznik [Sinking] o 2 wroga z najmniejszym Licznikiem [Sinking] (3 razy na turę, w potyczkach skupionych liczone per Partia)

7. [AI · simpleDesc] 혈찬 생성
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9205].simpleDesc[abilityID=9205].simpleDesc
   EN: Increase Bloodfeast
   PL: Wytwarza Krwawą ucztę

8. [AI · simpleDesc] 혈찬 생성하고 출혈, 출혈 횟수 부여
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9842].simpleDesc[abilityID=9842].simpleDesc
   EN: Increase Bloodfeast and inflict Bleed & Bleed Count
   PL: Wytwarza Krwawą ucztę i nakłada Krwawienie oraz Licznik Krwawienia

9. [AI · name] 경혈식 글레이브
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9843].name
   EN: Hardblood Glaive
   PL: Glewia Twardej Krwi

10. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 가하는 참격 피해량 +50%\n\n검계 소속일 경우 스킬 1의 코인 위력 +1, 해당 스킬이 단일 코인인 경우에는 코인 위력 +3.\n\n[검계 우두머리 뫼르소 전용 효과] '육참' 스킬 합 최종 위력 -12, '골단' 스킬의 가하는 피해량 +50%.
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2035].desc
   EN: Turn Start: activates when there are 3 or more Blade Lineage Identities(only counts Identities on the field).\n\nAll allies deal +50% more Slash damage.\n\nBlade Lineage Identities: Skill 1 gains Coin Power +1. Single-Coin Skill 1 gains Coin Power +3.\n\n[Blade Lineage Mentor Meursault Only] 'Yield My Flesh' Skill Final Clash Power -12; 'To Claim Their Bones' Skill deals +50% damage.
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nWszyscy sojusznicy zadają +50% obrażeń Cięcia.\n\nTożsamości Rodu Ostrza: Umiejętność 1 zyskuje Moc Monet +1; jeżeli ta Umiejętność ma jedną monetę, zyskuje Moc Monet +3.\n\n[Wyłącznie dla Przywódca Rodu Ostrza Meursault] Umiejętność „Oddam Ciało” zyskuje Moc Końcową Starcia -12, Umiejętność „Zmiażdżyć kości” zadaje +50% obrażeń.

11. [AI · simpleDesc] '육참' 스킬 합 최종 위력 -12,'골단' 스킬의 가하는 피해량 +50%
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2035].simpleDesc[abilityID=20352].simpleDesc
   EN: 'Yield My Flesh' Skill Final Clash Power -12; 'To Claim Your Bones' deals +50% damage
   PL: Umiejętność „Oddam Ciało” zyskuje Moc Końcową Starcia -12, „Zmiażdżyć kości” zadaje +50% obrażeń

12. [AI · desc] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 <style="upgradeHighlight">최대 2</style>).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 1회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 <style="upgradeHighlight">4</style> 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19198].desc
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; <style="upgradeHighlight">max 2</style> per enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well. (once per turn per Identity)\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain <style="upgradeHighlight">4</style> Poise Potency On Hit (once per turn per Identity)
   PL: Przy trafieniu po wygranej Starciu Umiejętnością podstawową ataku Kłucia nakłada 1 Więź na wroga na następną turę (1 raz na turę na Tożsamość; maks. <style="upgradeHighlight">2</style> na tego samego wroga).\n- Tożsamości Stowarzyszenia Cinq: dodatkowo zyskują 1 Pośpiech na następną turę (1 raz na turę na Tożsamość)\n\nTożsamości Stowarzyszenia Cinq zyskują <style="upgradeHighlight">4</style> Moc Oddechu przy wygranej Starciu i trafieniu Umiejętnością podstawową ataku wroga (w przypadku Anomalii — Partii) posiadającego ich Wyzwanie na Pojedynek, Punkt Witalny lub Skupiony atak (1 raz na turę na Tożsamość).

13. [AI · desc] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 최대 2).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 <style="upgradeHighlight">2</style>회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 4 얻음 (인격 별로 턴 당 <style="upgradeHighlight">2</style>회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29198].desc
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; max 2 per enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well. (<style="upgradeHighlight">2</style> times per turn per Identity)\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 4 Poise Potency On Hit (<style="upgradeHighlight">2</style> times per turn per Identity)
   PL: Przy trafieniu po wygranej Starciu Umiejętnością podstawową ataku Kłucia nakłada 1 Więź na wroga na następną turę (1 raz na turę na Tożsamość; maks. 2 na tego samego wroga).\n- Tożsamości Stowarzyszenia Cinq: dodatkowo zyskują 1 Pośpiech na następną turę (<style="upgradeHighlight">2</style> razy na turę na Tożsamość)\n\nTożsamości Stowarzyszenia Cinq zyskują 4 Moc Oddechu przy wygranej Starciu i trafieniu Umiejętnością podstawową ataku wroga (w przypadku Anomalii — Partii) posiadającego ich Wyzwanie na Pojedynek, Punkt Witalny lub Skupiony atak (<style="upgradeHighlight">2</style> razy na turę na Tożsamość).

14. [AI · name] 늘어붙은 쇠말뚝
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9008].name
   EN: Grimy Iron Stake
   PL: Lepki żelazny pal

15. [AI · name] 장미 면류관
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9018].name
   EN: Crown of Roses
   PL: Korona z róż

16. [AI · name] 흰 목화
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9020].name
   EN: White Gossypium
   PL: Biała bawełna

17. [AI · name] 녹아내린 눈알
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9024].name
   EN: Melted Eyeball
   PL: Roztopiona gałka oczna

18. [AI · name] 붉게 물든 목화
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9050].name
   EN: Red-stained Gossypium
   PL: Bawełna zbroczona czerwienią

19. [AI · name] 네잎클로버
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9056].name
   EN: Four-leaf Clover
   PL: Czterolistna koniczyna

20. [AI · name] 성대한 환대
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9068].name
   EN: Grand Welcome
   PL: Wystawne powitanie

21. [AI · name] 해진 우산
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9119].name
   EN: Ragged Umbrella
   PL: Postrzępiony parasol

22. [AI · desc] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 1회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 2 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9198].desc
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; does not stack against the same enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well.\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 2 Poise Potency On Hit (once per turn per Identity)
   PL: Przy trafieniu po wygranej Starciu Umiejętnością podstawową ataku Kłucia nakłada 1 Spętanie na wroga na następną turę (1 raz na turę na Tożsamość; nie nakłada się na tego samego wroga).\n- Tożsamości Stowarzyszenia Cinq: dodatkowo zyskują 1 Pośpiech na następną turę (1 raz na turę na Tożsamość)\n\nTożsamości Stowarzyszenia Cinq zyskują 2 Moc Oddechu przy wygranej Starciu i trafieniu Umiejętnością podstawową ataku wroga (w przypadku Anomalii — Partii) posiadającego ich Wyzwanie na Pojedynek, Punkt Witalny lub Skupiony atak (1 raz na turę na Tożsamość).

23. [AI · desc] 관통 기본 공격 스킬의 합 위력 +2. 전투 시작 시, 자신을 제외하고 이번 턴에 관통 기본 공격 스킬을 사용하는 인격 수만큼 [AttackUp] 얻음 (최대 3).\n\n보유한 모든 기본 공격 스킬이 관통 유형인 아군이 턴 시작 시 [PenetrateDamageUp] 2 얻음 (강화되거나 특수 발동하는 경우 제외).\n\n회피 스킬 위력 +2. 아군 인격이 이번 턴 동안 회피를 2회 성공할 때마다 다음 턴에 [AttackDmgUp] 1 얻음 (최대 3).\n\n섕크 협회 소속 인격이 턴 시작 시 [PenetrateResultUp] 1, [PenetrateDamageUp] 2 얻음. 섕크 협회 소속 인격이 본인이 부여한 결투 선포, 점혈 또는 집중 공격을 보유한 적에게 기본 스킬로 공격 적중 시 피해를 입혔다면, 다음 턴에 [PenetrateDamageUp] 2, [Agility] 1 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].desc
   EN: Pierce Base Attack Skills gain Clash Power +2. On Combat Start, gain [AttackUp] equal to the number of Identities who are using Pierce base Attack Skills this turn. (max 3)\n\nAllies with Pierce Attack Type for all of their base Attack Skills gain 2 [PenetrateDamageUp] at Turn Start. (except for Empowered Skills or Skills that need unique conditionals)\n\nEvade Skill Power +2. Every time an allied Identity successfully Evades 2 times within a single turn, they gain 1 [AttackDmgUp] next turn (max 3)\n\nAt Turn Start, Cinq Association Identities gain 1 [PenetrateResultUp] and 2 [PenetrateDamageUp]; if a Cinq Association Identity, using Base Skills to attack, dealt damage On Hit against an enemy inflicted by their 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 2 [PenetrateDamageUp] and 1 [Agility] next turn. (once per Identity per turn)
   PL: Moc Starcia podstawowych Umiejętności ataku Kłucia +2. Na początku walki zyskuje [AttackUp] w liczbie równej liczbie Tożsamości używających podstawowych Umiejętności ataku Kłucia w tej turze (maks. 3).\n\nSojusznicy, których wszystkie podstawowe Umiejętności ataku są typu Kłucia, zyskują na początku tury 2 [PenetrateDamageUp] (z pominięciem Umiejętności wzmocnionych lub wymagających specjalnych warunków).\n\nMoc Umiejętności Uniku +2. Za każde 2 udane Uniki sojuszniczej Tożsamości w tej turze zyskuje ona 1 [AttackDmgUp] na następną turę (maks. 3).\n\nTożsamości Stowarzyszenia Cinq zyskują na początku tury 1 [PenetrateResultUp] i 2 [PenetrateDamageUp]. Przy trafieniu podstawową Umiejętnością wroga posiadającego Wyzwanie na Pojedynek, Punkt Witalny lub Skupiony atak nałożone przez tę Tożsamość, jeżeli zadano obrażenia, zyskuje ona 2 [PenetrateDamageUp] i 1 [Agility] na następną turę (1 raz na turę na Tożsamość).

24. [AI · name] 찢어진 피주머니
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9160].name
   EN: Ruptured Blood Sac
   PL: Rozdarty bukłak krwi

25. [AI · simpleDesc] 출혈 위력 감소, 혈찬 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9795].simpleDesc[abilityID=9795].simpleDesc
   EN: Reduce Bleed Potency and increase Bloodfeast
   PL: Zmniejsza Moc Krwawienia i zwiększa Krwawą ucztę

26. [AI · name] 거미줄+
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19225].name
   EN: The Spider's Thread+
   PL: Pajęczyny+

27. [AI · name] 거미줄++
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29225].name
   EN: The Spider's Thread++
   PL: Pajęczyny++

28. [AI · name] 열선 무기
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9221].name
   EN: Thermal Weapon
   PL: Broń termiczna

29. [AI · name] 거미줄
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9225].name
   EN: The Spider's Thread
   PL: Pajęczyny

30. [AI · name] 불완전한 예지안
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9256].name
   EN: Imperfect Eye of Precognition
   PL: Niedoskonałe Oko przewidywania

31. [AI · desc] 턴 시작시, <noparse>새벽 사무소</noparse> 소속 인격이 3인 이상일 때 발동 (대기 인원 포함)\n첫 턴이면, 모든 아군에게 [DawnLight] 2 부여\n<noparse>새벽 사무소</noparse> 해결사 싱클레어가 전투 시작시 정신력을 10 회복하고, '불안정한 자아의 껍질' 패시브 효과로 불안정 E.G.O 밀랍날개 상태가 되는 정신력 조건이 25로 감소\n\n[<noparse>새벽 사무소</noparse> 소속 인격 전용 효과]\n기본 스킬의 공격 적중 시 대상에게 [Combustion] 2, [Vibration] 2 부여 (스킬당 1회)\n<noparse>새벽 사무소</noparse> 소속 인격을 [Combustion], [Vibration]을 부여하는 인격으로 취급됨\n- 이 효과로 인해서 기본 스킬이 [Combustion], [Vibration]을 부여하는 스킬로 취급됨\n스테이지 시작시 <noparse>새벽 사무소</noparse> 해결사 파우스트 인격이 전투에 등장해 있으면, [Firstlight] 1 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9282].desc
   EN: Turn Start: Activates when there are 3 or more <noparse>Dawn Office</noparse> Identities (counts Backup Identities)\n\nTurn 1: Apply 2 [DawnLight] on all allies\nCombat Start: <noparse>Dawn Office</noparse> Fixer Sinclair heals 10 SP, and the said Identity may enter the "<noparse>Volatile E.G.O::Waxen Pinion</noparse>" state via the Passive effect of "Unstable Shell of Ego" at 25+ SP instead of 40+ SP\n\n[<noparse>Dawn Office</noparse> Identities Exclusive Effect]\nOn Hit using Base Skills, inflict 2 [Combustion] and 2 [Vibration] on target (once per Skill)\n<noparse>Dawn Office</noparse> Identities are considered "Identities that inflict [Combustion] and [Vibration]"\n- <noparse>Dawn Office</noparse> Identities' Base Skills count as "Skills that inflict [Combustion] and [Vibration]"\nEncounter Start: If <noparse>Dawn Office</noparse> Faust is on the field, apply 1 [Firstlight] on the said Identity
   PL: Na początku tury uruchamia się, gdy są co najmniej 3 Tożsamości <noparse>Biura Jutrzenka</noparse> (wliczając jednostki zapasowe)\nJeżeli to pierwsza tura, nakłada 2 [DawnLight] na wszystkich sojuszników\nNa początku walki Fikser Biura Jutrzenka Sinclair odzyskuje 10 Poczytalności, a próg Poczytalności wejścia w stan Niestabilne E.G.O::Woskowe Skrzydło przez efekt pasywki „Niestabilna skorupa ego” maleje do 25\n\n[Efekt wyłącznie dla Tożsamości <noparse>Biura Jutrzenka</noparse>]\nPrzy trafieniu atakiem podstawową Umiejętnością nakłada na cel 2 [Combustion] i 2 [Vibration] (1 raz na Umiejętność)\nTożsamości <noparse>Biura Jutrzenka</noparse> są traktowane jako Tożsamości nakładające [Combustion] i [Vibration]\n- Dzięki temu efektowi podstawowe Umiejętności są traktowane jako Umiejętności nakładające [Combustion] i [Vibration]\nJeżeli na początku spotkania Tożsamość Fikser Biura Jutrzenka Faust jest na polu, nakłada 1 [Firstlight]

32. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태가 해제되고, 다음 턴 시작 시 모든 적에게 [Sinking] 위력 4, [Sinking] 횟수 4 부여 (전투당 1회 발동, 집중 전투에서는 부위로 판정)\n- 편성된 인격 중 워더링하이츠 소속과 에드가 가문 소속 인격의 합 2명당 전투당 발동 횟수가 1씩 증가 (최대 전투당 4회까지 발동 가능, 대기인원 포함)\n\n적 처치 시 [Sinking] 횟수가 가장 낮은 적 1명의 [Sinking] 횟수 2 증가 (집중 전투에서는 부위로 판정)\n\n정신력을 보유한 적에게 공격 적중시, 대상의 정신력이 -45이면, 대상의 [Sinking] 위력만큼 우울 피해를 입힘\n\n집중 전투에서 [Sinking] 위력과 [Sinking] 횟수의 합이 10 이상인 적에게 공격 적중시, 대상의 ([Sinking] 위력/2) 만큼 우울 피해를 입힘 (스킬당 1회 발동)\n\n적에게 공격 적중한 스킬이 [Sinking](횟수, 특수 [Sinking] 포함)을 부여하는 스킬일 경우, ([Sinking] 위력/2) 대신 ([Sinking] 위력)만큼 우울 피해를 입힘\n(턴에서 처음으로 공격 적중한 [Sinking] 부여 스킬에만 적용)\n\n[<noparse>와일드헌트</noparse> 히스클리프 전용 효과]\n턴 시작시 자신에게 [NightPathfinding]이 없으면, [NightPathfinding]을 1 얻음\n- 자신의 [Coffin]이 5/10이면, 대신 [NightPathfinding]을 2/3 얻음\n- 워더링하이츠, 에드가 가문 소속 인격에게 [SoundOfStorm] 1 부여 (전투 중 인격당 3회)\n\n[Coffin]을 획득할 때 2배로 얻음\n- 워더링하이츠, 에드가 가문 소속 인격이 적 처치 시에도 [Coffin] 2 얻음\n\n‘비탄하고, 애탄하며, 파탄하라’의 사용시 효과로 감소하는 정신력 수치 15 증가\n- 해당 스킬 및 기프트의 효과로 정신력이 -40 미만으로 내려가지 않음\n\n‘비탄하고, 애탄하며, 파탄하라’의 마지막 코인 적중시 적의 [Sinking]이 20 이상이면, 해당 코인 최종 피해량의 100%만큼 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].desc
   EN: Turn End: when Staggered, recover from Stagger; then, at the next Turn Start, inflict 4 [Sinking] Potency and +4 [Sinking] Count to all enemies (once per Encounter; in Focused Encounters, on all Parts)\n- The above effect activates ((deployed "Wuthering Heights" Identities + deployed "Edgar Family" Identities) / 2) more times per Encounter (max 4 times per Encounter; including Backup Units)\n\nOn Kill, 1 enemy that has the least [Sinking] Count gains +2 [Sinking] Count (in Focused Encounters, the Part)\n\nOn Hit against SP Units, if target has -45 SP, deal Gloom damage equal to [Sinking] Potency on target\n\nIn Focused Encounters, On Hit against enemies that have 10+ ([Sinking] Potency + [Sinking] Count):\nDeal (([Sinking] Potency on target) / 2) Gloom damage (once per Skill)\n\nIf the Skill that hit an enemy inflicts [Sinking] (including [Sinking] Count and Unique [Sinking]), instead of dealing ([Sinking] Potency on target / 2) Gloom damage, deal ([Sinking] Potency on target) Gloom damage\n(Each turn, this applies only to the first Sinking-inflicting Skill that hits)\n\n[<noparse>Wild Hunt</noparse> Heathcliff exclusive effect]\nTurn Start: If this unit does not have [NightPathfinding], gain 1 [NightPathfinding]\n- At 5/10 [Coffin], gain 2/3 [NightPathfinding]\n- Apply 1 [SoundOfStorm] on "Wuthering Heights" and "Edgar Family" Identities (3 times per Identity per Encounter)\n\nDouble the amount of [Coffin] gained\n- Gain 2 [Coffin] when "Wuthering Heights" or "Edgar Family" Identities defeat an enemy\n\n"Lament, Mourn, and Despair" Skill effects:\n- Lose 15 more SP from the "On Use" effect\n  · The effects of the Skill or this E.G.O Gift cannot reduce this unit's SP below -40\n- On final Coin Hit, if the enemy has 20+ [Sinking] deal Gloom damage equal to 100% of this Coin's final damage
   PL: Na koniec tury, gdy jednostka ulega Przełamaniu, wychodzi z Przełamania, a na początku następnej tury nakłada na wszystkich wrogów 4 Moc [Sinking] i 4 Liczniki [Sinking] (1 wywołanie na walkę; w walkach Skupionych — na Partie)\n- Za każde 2 Tożsamości Wichrowych Wzgórz i Rodu Edgarów w składzie wywołania na walkę rosną o 1 (maks. 4 wywołania na walkę, wliczając jednostki zapasowe)\n\nPrzy zabiciu wroga Liczniki [Sinking] 1 wroga o najniższych Licznikach [Sinking] rosną o 2 (w walkach Skupionych — na Partie)\n\nPrzy trafieniu atakiem wroga posiadającego Poczytalność, jeżeli Poczytalność celu wynosi -45, zadaje obrażenia Przygnębienia równe Mocy [Sinking] celu\n\nW walkach Skupionych przy trafieniu atakiem wroga o sumie Mocy [Sinking] i Liczników [Sinking] co najmniej 10, zadaje obrażenia Przygnębienia równe (Moc [Sinking] celu/2) (1 wywołanie na Umiejętność)\n\nJeżeli Umiejętność, która trafiła wroga atakiem, nakłada [Sinking] (wliczając Liczniki i Szczególne [Sinking]), zadaje zamiast tego obrażenia Przygnębienia równe (Moc [Sinking] celu)\n(stosowane tylko dla Umiejętności nakładającej [Sinking], która pierwsza trafiła atakiem w tej turze)\n\n[Efekt wyłącznie dla Wild Hunt Heathcliff]\nNa początku tury, jeżeli nie ma [NightPathfinding], zyskuje 1 [NightPathfinding]\n- Jeżeli [Coffin] jednostki wynosi 5/10, zamiast tego zyskuje 2/3 [NightPathfinding]\n- Nakłada 1 [SoundOfStorm] na Tożsamości Wichrowych Wzgórz i Rodu Edgarów (3 razy na walkę na Tożsamość)\n\nZa każde zyskanie [Coffin] zyskuje 2 razy więcej\n- Tożsamości Wichrowych Wzgórz i Rodu Edgarów zyskują również 2 [Coffin] przy zabiciu wroga\n\nWartość Poczytalności zmniejszana efektem użycia „Lamentuj, opłakuj i rozpaczaj” rośnie o 15\n- Dzięki temu Umiejętność i Dar nie pozwalają Poczytalności spaść poniżej -40\n\nPrzy trafieniu ostatnią monetą „Lamentuj, opłakuj i rozpaczaj”, jeżeli [Sinking] wroga wynosi co najmniej 20, zadaje obrażenia Przygnębienia równe 100% końcowych obrażeń tej monety

33. [AI · simpleDesc] ‘비탄하고, 애탄하며, 파탄하라’ 사용시 감소하는 정신력 증가
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93014].simpleDesc
   EN: "Lament, Mourn, and Despair" loses more SP On Use
   PL: Użycie „Lamentuj, opłakuj i rozpaczaj” kosztuje więcej Poczytalności

34. [AI · simpleDesc] ‘비탄하고, 애탄하며, 파탄하라’ 마지막 코인 적중시 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93015].simpleDesc
   EN: "Lament, Mourn, and Despair" deals Gloom damage on final Coin Hit
   PL: „Lamentuj, opłakuj i rozpaczaj” zadaje obrażenia Przygnębienia przy trafieniu ostatnią monetą

35. [AI · name] 늘어붙은 쇠말뚝
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2058].name
   EN: Grimy Iron Stake
   PL: Lepki żelazny pal

36. [AI · name] 탱고 닭양념장
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1054].name
   EN: Tango Marinade
   PL: Kurza marynata tango

37. [AI · desc] 턴 시작시, 약지 소속 인격이 2인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n약지 신체파 소속 인격의 기본 스킬 적중시 대상에게 [SlashResistDown] 1 부여 (스킬당 1회, 턴당 2회)\n\n약지 소속 인격이 가하는 피해량 +20%\n\n턴 시작시 모든 적들의 [Laceration] 위력의 합이 99 이상이면, 약지 신체파 소속 인격이 [RingFingerPhysical] 1 얻음
   źródło: EGOgift_TwiningThreads.json :: dataList[id=9263].desc
   EN: Turn Start: Activates when there are 2 or more The Ring-faction Identities (only counts Identities on the field)\n\nThe Ring School of Corporism-faction Identities inflict 1 [SlashResistDown] On Hit with Base Skills (once per Skill; 2 times per turn)\n\nThe Ring Identities deal +20% damage\n\nTurn Start: At 99+ total sum of [Laceration] Potency on all enemies, The Ring School of Corporism-faction Identities gain 1 [RingFingerPhysical]
   PL: Wywołuje na początku tury, gdy na polu są co najmniej 2 Tożsamości frakcji Serdecznego (liczą się tylko Tożsamości na polu).\n\nTrafienie Podstawową Umiejętnością Tożsamości frakcji Serdecznego — Korporyzmu nakłada na cel 1 [SlashResistDown] (1 raz na Umiejętność, 2 razy na turę)\n\nTożsamości frakcji Serdecznego zadają +20% obrażeń\n\nNa początku tury: gdy suma Sił [Laceration] wszystkich wrogów wynosi 99+, Tożsamości frakcji Serdecznego — Korporyzmu zyskują 1 [RingFingerPhysical]

38. [AI · desc] 스테이지 내 혈찬의 생산량이 2배로 적용됨\n[Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬 공격 종료 시, 입힌 체력 피해량의 30% 만큼 체력 회복. (최대 20)\n- 위 효과로 체력을 회복했을 경우 다음 턴 시작 시 [Enhancement] 1 얻음 (최대 2)\n\n[BloodDinner_Common_Accumulation] 50당, 다음 턴 시작 시 모든 아군의 [AttackUp] 1 얻음 (최대 5)\n라만차랜드 소속의 경우 추가로 자신의 [BloodDinner_Accumulation] 30당, 다음 턴 시작 시 [AttackUp] 1 얻음 (최대 3)
   źródło: EGOgift_cultivation.json :: dataList[id=9827].desc
   EN: Double the amount of Bloodfeast generated in the Stage\nSkills that inflict [Laceration] Potency, [Laceration] Count, or 'Unique Bleed': Heal 30% of the HP damage dealt at Attack End (max 20)\n* If a unit healed using the above effect, it gains 1 [Enhancement] at the next Turn Start (max 2)\n\nFor every 50 [BloodDinner_Common_Accumulation], all allies gain 1 [AttackUp] at the next Turn Start (max 5)\nEach La Manchaland unit also gains 1 [AttackUp] for every 30 [BloodDinner_Accumulation] consumed by each unit (max 3)
   PL: Ilość wytwarzanej Krwawej uczty w walce jest dwukrotnie większa\nUmiejętności nakładające Siłę, Licznik [Laceration] lub Szczególne Krwawienie: na koniec ataku leczy HP równe 30% zadanych obrażeń HP (maks. 20)\n- Jednostka, która leczyła się tym efektem, na początku następnej tury zyskuje 1 [Enhancement] (maks. 2)\n\nZa każde 50 [BloodDinner_Common_Accumulation] wszyscy sojusznicy na początku następnej tury zyskują 1 [AttackUp] (maks. 5)\nJednostki La Manchaland dodatkowo zyskują 1 [AttackUp] za każde 30 własnego [BloodDinner_Accumulation] na początku następnej tury (maks. 3)

39. [AI · simpleDesc] 혈찬 생산량 증가
   źródło: EGOgift_cultivation.json :: dataList[id=9827].simpleDesc[abilityID=9827].simpleDesc
   EN: Generate more Bloodfeast
   PL: Generuje więcej Krwawej uczty

40. [AI · simpleDesc] 신경 손상이 있으면 소모하고 대신 수치에 비례하여 화상 얻음
   źródło: EGOgift_pilgrimage.json :: dataList[id=9835].simpleDesc[abilityID=98352].simpleDesc
   EN: If this unit has Nervous Impairment, consume it to gain a proportional amount of Burn
   PL: Jeżeli jednostka ma Uszkodzenie nerwów, zużywa je i zyskuje proporcjonalne Podpalenie

41. [AI · simpleDesc] 시간 대여를 얻을 때 추가로 얻음
   źródło: EGOgift_tktRe.json :: dataList[id=19813].simpleDesc[abilityID=198131].simpleDesc ; dataList[id=29813].simpleDesc[abilityID=298131].simpleDesc ; dataList[id=9813].simpleDesc[abilityID=98131].simpleDesc
   EN: Gain additional Borrowed Time when gaining it
   PL: Przy zdobywaniu Pożyczonego czasu zyskuje dodatkowy

42. [AI · desc] [ComboSkill] 효과를 보유한 스킬 또는 아군의 스킬, 패시브 효과로 추가 발동된 공격 스킬 피해량 +10%\n- 위 효과가 발동할 때마다 피해량 +2% 추가 (최대 10%)\n- [ComboSkill] 효과를 보유한 스킬 사용시 [AttackDmgUp] 1 얻음 (인격당 최대 2)\n- 해당 아군이 <noparse>새벽 사무소</noparse> 또는 <noparse>쐐기 사무소</noparse> 소속이면, [Enhancement] 1 얻음 (인격당 최대 2)
   źródło: EGOgift_walpu10.json :: dataList[id=9293].desc
   EN: Attack Skills additionally triggered by Skills that have the [ComboSkill] effect or triggered by allies' Skill / Passive effects deal +10% damage\n- Deal an additional +2% damage every time the above effect activates (max 10%)\n- For Skills that have the [ComboSkill] effect, gain 1 [AttackDmgUp] every time the said Skills are used (max 2 per Identity)\n- If the ally is a "<noparse>Dawn Office</noparse>" or "<noparse>Wedge Office</noparse>" Identity, the said ally gains 1 [Enhancement] (max 2 per Identity)
   PL: Umiejętności ataku dodatkowo wywołane przez Umiejętności z efektem [ComboSkill] lub przez efekty Umiejętności/Pasywek sojuszników zadają +10% obrażeń\n- Za każde wywołanie powyższego efektu +2% obrażeń dodatkowo (maks. 10%)\n- Przy użyciu Umiejętności z efektem [ComboSkill] zyskuje 1 [AttackDmgUp] (maks. 2 na Tożsamość)\n- Jeżeli sojusznik należy do frakcji <noparse>Biura Jutrzenka</noparse> lub <noparse>Biura Klin</noparse>, zyskuje 1 [Enhancement] (maks. 2 na Tożsamość)

43. [AI · name] 볼품없는 긍지
   źródło: EGOgift_walpu10.json :: dataList[id=9294].name
   EN: Hollow Pride
   PL: Marna duma

44. [AI · name] 비통이 맺힌 검
   źródło: EGOgift_walpu10.json :: dataList[id=9296].name
   EN: Sword Laced with Grief
   PL: Miecz spowity żalem

45. [AI · desc] 턴 시작 시 <noparse>쐐기 사무소</noparse> 소속 인격이 3인 이상일 때 발동 (대기 인원 포함)\n\n[<noparse>쐐기 사무소</noparse> 대표 오티스 전용 효과]\n- 위 조건을 처음 만족한 턴 시작 시 [ComboWedge] 20 얻음\n- '쐐기 대형 전개', '...전원 격돌 준비.', '새벽 뒤 꿰뚫어 오는 쐐기' 사용 시 다음 턴에 [ComboWedgeDawn] 1 얻음 (턴당 2회)\n- '쐐기 대형 전개'를 사용했으면, 다음 턴 시작 시 해당 스킬로 소모한 [ComboWedge]의 절반을 돌려받음 (턴당 1회, 소수점 버림)
   źródło: EGOgift_walpu10.json :: dataList[id=9297].desc
   EN: Turn Start: Activates when there are 3 or more "<noparse>Wedge Office</noparse>" Identities (counts Backup Identities)\n\n[<noparse>Wedge Office</noparse> Rep Outis Exclusive Effect]\n- Turn Start: If the condition above was met for the first time, gain 20 [ComboWedge]\n- Upon using "Assume Wedge Formation", "... All units, engage for collision.", "The Wedge in the Wake of Dawnbreak", gain 1 [ComboWedgeDawn] next turn (2 times per turn)\n- If "Assume Wedge Formation" was used, regain half of the consumed [ComboWedge] at the next Turn Start (once per turn, rounded down)
   PL: Wywołuje na początku tury, gdy jest co najmniej 3 Tożsamości frakcji <noparse>Biura Klin</noparse> (licząc Tożsamości w Rezerwie)\n\n[<noparse>Biuro Klin</noparse> — Efekt wyłącznie dla Rep Outis]\n- Na początku tury, gdy warunek powyżej zostanie spełniony po raz pierwszy, zyskuje 20 [ComboWedge]\n- Przy użyciu „Szyku klina”, „…Wszystkie jednostki, gotowość do zderzenia.” lub „Klin nadciągający za świtem” następna tura zyskuje 1 [ComboWedgeDawn] (2 razy na turę)\n- Jeżeli użyto „Szyku klina”, na początku następnej tury odzyskuje połowę [ComboWedge] zużytego przez tę Umiejętność (1 raz na turę, zaokrąglenie w dół)
