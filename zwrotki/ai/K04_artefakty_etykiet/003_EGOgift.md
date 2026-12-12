# Zwrotka AI K04 — usunięcie przecieków etykiet pakietu z tekstów AI

Korekta: z tekstów AI usunięto przecieki etykiet elementów pakietu (`— nazwa] `, `— opis] `, `(ulepszenie N) — moneta N, efekt N — opis] `), które trafiały do gry. Pozostała treść bez zmian. Wygenerowano `tools/korekta_ai.py artefakty`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `EGOgift` · elementów: 1281

1. [AI · desc] 스킬로 적에게 [Combustion] 부여 시 [Combustion] 횟수 3 증가 (턴 당 최대 3회)
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9701].desc
   EN: When inflicting [Combustion] with Skills against enemies, inflict +3 [Combustion] Count (3 times per turn)
   PL: Przy nakładaniu [Combustion] Umiejętnościami na wrogów, nakłada +3 Licznika [Combustion] (do 3 razy na turę)

2. [AI · name] 뜨거운 육즙 다리살
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9701].name
   EN: Hot ‘n Juicy Drumstick
   PL: Gorący i Soczysty Udek

3. [AI · desc] 스킬로 적에게 [Burst] 부여 시 [Burst] 횟수 3 증가 (턴 당 최대 3회)
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9702].desc
   EN: When inflicting [Burst] with Skills against enemies, inflict +3 [Burst] Count (3 times per turn)
   PL: Przy nakładaniu [Burst] Umiejętnościami na wrogów, nakłada +3 Licznika [Burst] (do 3 razy na turę)

4. [AI · name] 목이 뻑뻑 가슴살
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9702].name
   EN: Dry-to-the-Bone Breast
   PL: Sucha Do Kości Pierś

5. [AI · desc] 대상보다 속도가 높다면, 합 위력 (속도/3)만큼 증가 (최대 3).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9703].desc
   EN: If the unit's Speed is faster than the target's, gain +(Speed/3) Clash Power. (max 3)
   PL: Jeżeli Szybkość jest wyższa niż celu, zyskuje Moc Starcia +(Szybkość/3). (maks. 3)

6. [AI · name] 탱고 닭양념장
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9703].name
   EN: Tango Marinade
   PL: Marynata Tango

7. [AI · desc] 매 턴마다 처음으로 적에게 피해를 입힌 스킬에 적용.\n\n(피해량/3)만큼 [Laceration] 위력을 부여.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9704].desc
   EN: The following effect applies to the first Skill to deal damage to an enemy.\n\nInflict (damage dealt/3) [Laceration] Potency.
   PL: Efekt dotyczy pierwszej Umiejętności, która zada w tej turze obrażenia wrogowi.\n\nNakłada Moc [Laceration] równą (zadanych obrażeń/3).

8. [AI · name] 오염된 실과 바늘
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9704].name
   EN: Contaminated Needle & Thread
   PL: Zanieczyszczona Igła i Nitka

9. [AI · desc] 매 턴마다 처음으로 적에게 피해를 입힌 스킬의 (피해량/2)만큼 추가 고정 피해를 입힘.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9705].desc
   EN: Each turn, the first skill to deal damage to an enemy deals bonus fixed damage by half of the damage dealt.
   PL: Za każdą turę pierwsza Umiejętność, która zada wrogowi obrażenia, zadaje dodatkowe obrażenia stałe równe (zadanych obrażeń/2).

10. [AI · name] 날카로운 실과 바늘
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9705].name
   EN: Sharp Needle & Thread
   PL: Ostra Igła i Nitka

11. [AI · desc] 타격 스킬의 피해량 +10%\n\n타격 스킬 마지막 코인 적중 시, 적에게 [Vibration] 위력 2 부여. (턴 당 1회)
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9706].desc
   EN: Blunt Skills deal +10% damage\n\nFinal Coin of Blunt Skills inflict 2 [Vibration] Potency On Hit. (once per turn)
   PL: Umiejętności Obuchowe zadają +10% obrażeń\n\nOstatnia moneta Umiejętności Obuchowej nakłada na wroga Moc [Vibration] 2. (1 raz na turę)

12. [AI · name] 기름때 찌든 스패너
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9706].name
   EN: Oil-gunked Spanner
   PL: Klucz Pokryty Olejowym Brudem

13. [AI · desc] 보호막을 보유한 아군이 적에게 피격 시, 고정 피해 3을 반사하여 입힘. (보호막 피해를 입지 않은 경우에는 반사하지 않음)
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9707].desc
   EN: When an ally with Shield is hit by an enemy, reflect 3 fixed damage. (does not reflect damage when the ally did not take any Shield damage)
   PL: Gdy sojusznik z Tarczą zostanie trafiony przez wroga, odbija 3 obrażeń stałych. (Nie odbija, jeżeli sojusznik nie otrzymał obrażeń Tarczy)

14. [AI · name] 반짝이는 폐품
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9707].name
   EN: Twinkling Scrap
   PL: Migoczące Złomy

15. [AI · desc] 아군이 [Burst] 위력 또는 [Burst] 횟수를 부여하는 스킬로 [Burst] 상태인 적을 공격할 때, 대상의 [Burst] 횟수에 비례하여 입히는 피해량 +(대상의 [Burst] 횟수x1.25, 최대 50)%.\n\n아군이 흐트러짐 상태에서 풀려날 때 최대 체력의 20%만큼 체력을 회복 (전투당 2회).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9708].desc
   EN: When an ally attacks an enemy that has [Burst] with a Skill that inflicts [Burst] Potency or Count, deal +([Burst] Count x 1.25)% damage. (max 50%)\n\nWhen an ally recovers from Stagger, heal 20% of max HP. (2 times per Encounter)
   PL: Gdy sojusznik atakuje Umiejętnością nakładającą Moc [Burst] lub Licznik [Burst] wroga w stanie [Burst], zadaje +(Licznik [Burst] celu x 1.25)% obrażeń. (maks. 50%)\n\nGdy sojusznik dochodzi do siebie z Oszołomienia, odzyskuje 20% Maks. HP. (2 razy na potyczkę)

16. [AI · name] 크랲게 뇌수 담금주
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9708].name
   EN: Trash Crab Brain Wine
   PL: Wino z Mózgu Śmietnikokraba

17. [AI · desc] 아군이 턴 종료 시 피해를 입힌 공격 스킬 수에 비례하여 다음 턴에 [Breath] 위력 1 획득.\n\n집중 전투 방식의 전투 스테이지에서는 효과가 강화되어 [Breath] 위력 3 획득.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9709].desc
   EN: Turn End: gain 1 [Breath] Potency next turn for every Attack Skill that dealt damage before Turn End.\n\nIn Focused Encounters: gain 3 [Breath] Potency for every Attack Skill that dealt damage before Turn End instead.
   PL: Na koniec tury sojusznik zyskuje w następnej turze 1 Moc [Breath] za każdą Umiejętność ataku, która zadała obrażenia do końca tury.\n\nW walkach skupionych efekt jest wzmocniony i zyskuje 3 Moc [Breath] za każdą Umiejętność ataku, która zadała obrażenia do końca tury.

18. [AI · name] 털방울 모자
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9709].name
   EN: Pom-pom Hat
   PL: Czapka z Pomponem

19. [AI · desc] 턴 시작 시, 체력이 가장 낮은 아군에게 [Breath] 2, [Breath] 횟수 2, [Protection] 2 부여.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9710].desc
   EN: Turn Start: apply 2 [Breath], 2 [Breath] Count, and 2 [Protection] to the ally with the least HP.
   PL: Na początku tury nakłada na sojusznika z najmniejszym HP 2 [Breath], 2 Licznika [Breath] i 2 [Protection].

20. [AI · name] 거대한 선물 보따리
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9710].name
   EN: Huge Gift Sack
   PL: Wielki Worek Prezentów

21. [AI · desc] 아군이 본인의 정신력에 비례하여 적에게 입히는 피해량 +(정신력 절댓값/1.5, 최소 0)%\n\n더하기 코인 스킬을 보유한 아군이 흐트러짐 상태에서 풀려날 때 정신력 최대로 회복 (침식 상태일 경우에는 발동하지 않음).\n\n모든 스킬이 빼기 코인 스킬인 아군의 경우에는 턴 시작 시 [Paralysis] 3 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9711].desc
   EN: Deal +(absolute value of SP/1.5)% damage. (min 0%)\n\nWhen an ally with Plus Coin Skills recovers from Stagger, fully heal SP. (does not activate when Corroded)\n\nFor an ally with all Minus Coin Skills: gain 3 [Paralysis] at Turn Start.
   PL: Sojusznik zadaje +(wartość bezwzględna Poczytalności/1.5, min. 0)% obrażeń wrogom\n\nGdy sojusznik z monetami Plus dochodzi do siebie z Oszołomienia, odzyskuje całą Poczytalność (nie działa przy Korozji E.G.O).\n\nSojusznik z samymi monetami Minus zyskuje na początku tury 3 [Paralysis].

22. [AI · name] 슬픈 봉제인형
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9711].name
   EN: Sad Plushie
   PL: Smutna Pluszowa Zabawka

23. [AI · desc] 스테이지 첫 턴 시작 시, 등장한 적의 수만큼 무작위 E.G.O 자원을 획득.\n\n전투에 참여한 인격 중 검계 또는 흑운회 소속이 4인 이상일 경우 (출격 인원을 기준으로 함) 효과가 강화되어, 무작위가 아닌 제일 적게 보유한 E.G.O 자원을 획득.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9712].desc
   EN: First Turn Start of an Encounter: gain random E.G.O resources equal to the number of enemies.\n\nIf there are 4 or more Blade Lineage or Kurokumo Clan Identities participating in this Encounter(only counts Identities on the field at Encounter Start), gain E.G.O resources for the least-owned E.G.O Affinity instead.
   PL: Na pierwszym początku tury spotkania zyskuje losowe zasoby E.G.O w liczbie równej liczbie wrogów.\n\nJeżeli w potyczce bierze udział co najmniej 4 Tożsamości Rodu Ostrza lub Klanu Kurokumo (liczone wyłącznie na polu przy jej początku), zamiast tego zyskuje zasoby E.G.O atrybutu, którego najmniej posiada.

24. [AI · name] 검은 장부
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9712].name
   EN: Black Ledger
   PL: Czarna Księga

25. [AI · desc] 아군이 턴 시작 시 참격 위력 증가 1 얻음.\n\n검계 또는 흑운회 소속일 경우 효과가 강화되어 참격 위력 증가 2 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9713].desc
   EN: Turn Start: all allies gain 1 Slash Power Up.\n\nBlade Lineage or Kurokumo Clan Identities gain 2 Slash Power Up instead.
   PL: Na początku tury wszyscy sojusznicy zyskują 1 Wzrost Mocy Cięcia.\n\nTożsamości Rodu Ostrza lub Klanu Kurokumo zamiast tego zyskują 2 Wzrost Mocy Cięcia.

26. [AI · name] 녹슨 칼자루
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9713].name
   EN: Rusted Hilt
   PL: Zardzewiała Rękojeść

27. [AI · desc] 이번 전투 동안 공격 스킬 효과로 적에게 [Laceration] 위력 또는 특수 출혈을 처음으로 부여할 경우, [Laceration] 횟수 2 추가로 부여 (전투 당 1회).\n\n흑운회 소속일 경우 효과가 강화되어 적에게 처음으로 피해를 주었을 경우, [Laceration] 위력 4, [Laceration] 횟수 4 추가로 부여.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9714].desc
   EN: During this Encounter: when inflicting [Laceration] Potency or 'Unique Bleed' for the first time against an enemy with an Attack Skill effect, inflict an additional +2 [Laceration] Count. (Once per Encounter)\n\nKurokumo Clan Identities, when inflicting damage against an enemy for the first time, inflict an additional 4 [Laceration] Potency and +4 [Laceration] Count instead.
   PL: Podczas tej potyczki, gdy Umiejętność ataku po raz pierwszy nakłada na wroga Moc [Laceration] lub 'Szczególne Krwawienie', nakłada dodatkowo +2 Licznika [Laceration]. (1 raz na potyczkę)\n\nTożsamości Klanu Kurokumo: gdy po raz pierwszy zadają wrogowi obrażenia, nakładają zamiast tego dodatkowo 4 Moc [Laceration] i +4 Licznika [Laceration].

28. [AI · name] 조각난 칼날
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9714].name
   EN: Fractured Blade
   PL: Pęknięte Ostrze

29. [AI · desc] 아군이 적에게 치명타 피해를 입힐 때, 보유한 ([Breath] 위력/3)만큼 추가 오만 피해를 입힘.\n\n검계 소속일 경우 효과가 강화되어, 보유한 ([Breath] 위력/2)만큼 추가 오만 피해를 입힘.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9715].desc
   EN: When an ally Critically Hits an enemy, deal an additional ([Breath] Potency/3) Pride damage.\n\nBlade Lineage Identities, when they Critically Hit an enemy, deal an additional ([Breath] Potency/2) Pride damage instead.
   PL: Gdy sojusznik zadaje wrogowi Krytykę, zadaje dodatkowe obrażenia Pychy równe (Moc [Breath]/3).\n\nTożsamości Rodu Ostrza: gdy zadają wrogowi Krytykę, zamiast tego zadają dodatkowe obrażenia Pychy równe (Moc [Breath]/2).

30. [AI · name] 부서진 칼날
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9715].name
   EN: Broken Blade
   PL: Połamane Ostrze

31. [AI · desc] 적의 참격 내성이 1.5 이하인 경우, 참격 내성 +0.3.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9716].desc
   EN: If the target has 1.5 or lower Slash Resistance, Slash Resistance +0.3.
   PL: Jeżeli odporność celu na Cięcie wynosi 1.5 lub mniej, Odporność na Cięcie +0.3.

32. [AI · name] 붉은 색술
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9716].name
   EN: Red Tassel
   PL: Czerwona Kita

33. [AI · desc] 턴 시작 시, 흑운회 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 턴 시작 시 참격 위력 증가 2 얻음, 가하는 참격 피해량 +35%.\n\n흑운회 소속 인격이 턴 시작 시 대상에게 처음으로 피해를 주었을 경우, [Laceration] 위력 4, [Laceration] 횟수 4 추가로 부여 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9717].desc
   EN: Turn Start: activates when there are 3 or more Kurokumo Clan Identities(only counts Identities on the field).\n\nTurn Start: all allies gain 2 Slash Power Up, and deal +35% more Slash damage.\n\nTurn Start: when a Kurokumo Clan Identity deals damage for the first time, inflict an additional 4 [Laceration] Potency and +4 [Laceration] Count. (Once per turn)
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Klanu Kurokumo (liczone na polu).\n\nNa początku tury wszyscy sojusznicy zyskują 2 Wzrost Mocy Cięcia i zadają +35% obrażeń Cięcia.\n\nNa początku tury, gdy Tożsamość Klanu Kurokumo po raz pierwszy zada celowi obrażenia, nakłada dodatkowo 4 Moc [Laceration] i +4 Licznika [Laceration]. (1 raz na turę)

34. [AI · name] 장관
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9717].name
   EN: Sublimity
   PL: Wzniosłość

35. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 턴 시작 시 참격 위력 증가 2 얻음, 가하는 참격 피해량 +35%.\n\n검계 소속 인격이 적에게 치명타 피해를 입힐 때, 보유한 [Breath] 위력만큼 추가 오만 피해를 입힘.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9718].desc
   EN: Turn Start: activates when there are 3 or more Blade Lineage Identities(only counts Identities on the field).\n\nTurn Start: all allies gain 2 Slash Power Up, and deal +35% more Slash damage.\n\nTurn Start: when a Blade Lineage Identity hits critically, deal additional Pride damage equal to [Breath] Potency on self.
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nNa początku tury wszyscy sojusznicy zyskują 2 Wzrost Mocy Cięcia i zadają +35% obrażeń Cięcia.\n\nNa początku tury, gdy Tożsamość Rodu Ostrza zadaje wrogowi Krytykę, zadaje dodatkowe obrażenia Pychy w wysokości posiadanej Mocy [Breath].

36. [AI · name] 부동
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9718].name
   EN: Unbending
   PL: Nieugięty

37. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 가하는 참격 피해량 +50%\n\n검계 소속일 경우, [Breath] 상태일 때 치명타 발동 확률이 100%로 고정됨.\n\n검계 소속일 경우 효과가 강화되어 치명타로 가하는 피해량이 1.5배 증가
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9719].desc
   EN: Turn Start: activates when there are 3 or more Blade Lineage Identities(only counts Identities on the field).\n\nAll allies deal +50% more Slash damage\n\nBlade Lineage Identities: if the ally has [Breath], Critical rate is fixed to 100%.\n\nBlade Lineage Identities: inflict x1.5 more damage on Crit
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nWszyscy sojusznicy zadają +50% obrażeń Cięcia.\n\nTożsamości Rodu Ostrza: gdy sojusznik ma stan [Breath], szansa na Krytykę wynosi 100%.\n\nTożsamości Rodu Ostrza: efekt jest wzmocniony i zadają 1.5 razy więcej obrażeń przy Krytyce.

38. [AI · name] 해진 삿갓
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9719].name
   EN: Ragged Bamboo Hat
   PL: Postrzępiony Kapelusz Bambusowy

39. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 가하는 참격 피해량 +50%\n\n검계 소속일 경우 스킬 1의 코인 위력 +1, 해당 스킬이 단일 코인인 경우에는 코인 위력 +3.\n\n[검계 우두머리 뫼르소 전용 효과] '육참' 스킬을 장착한 턴 동안 흐트러지지 않음. '육참' 스킬 합 최종 위력 -36, '골단' 스킬의 가하는 피해량 +50%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9720].desc
   EN: Turn Start: Activates when there are 3 or more Blade Lineage Identities (only counts Identities on the field)\n\nAll allies deal +50% more Slash damage\n\nBlade Lineage Identities: Skill 1 gains Coin Power +1; Single-Coin Skill 1 gains Coin Power +3\n\n[Blade Lineage Mentor Meursault Only] Cannot be Staggered for the turn this unit equips "Yield My Flesh". "Yield My Flesh" Skill Final Clash Power -36, "To Claim Their Bones" Skill deals +50% damage
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nWszyscy sojusznicy zadają +50% obrażeń Cięcia.\n\nTożsamości Rodu Ostrza: Umiejętność 1 zyskuje Moc Monet +1; jeżeli ta Umiejętność ma jedną monetę, zyskuje Moc Monet +3.\n\n[Wyłącznie dla Mentor Rodu Ostrza Meursault] Podczas tury, w której wyposażono Umiejętność „Oddam Ciało”, nie podlega Oszołomieniu. Umiejętność „Oddam Ciało” zyskuje Moc Końcową Starcia -36, Umiejętność „Łamanie Kości” zadaje +50% obrażeń.

40. [AI · name] 낡은 도포
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9720].name
   EN: Old Dopo Robe
   PL: Stara Szata Dopo

41. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬(E.G.O 스킬 제외)로 적에게 피해를 입힐 때, 가하는 피해량 +10%.\n\n해당 스킬로 적에게 이번 턴 동안 처음으로 [VibrationExplosion]을 적용하였다면, 다음 턴에 [Vibration] 횟수 2 부여 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9721].desc
   EN: When dealing damage to an enemy with Attack Skills(except E.G.O Skills) that inflict [Vibration] Potency, Count, or Unique Tremor, deal +10% damage.\n\nIf the Skill triggered [VibrationExplosion] on the enemy for the first time this turn, inflict +2 [Vibration] Count next turn (once per turn)
   PL: Gdy Umiejętność ataku (poza Umiejętnościami E.G.O) nakładająca Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' zadaje wrogowi obrażenia, zadaje +10% obrażeń.\n\nJeżeli ta Umiejętność po raz pierwszy w tej turze wywoła [VibrationExplosion] na wrogu, nakłada w następnej turze +2 Licznika [Vibration] (1 raz na turę).

42. [AI · name] 은빛 시계 케이스
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9721].name
   EN: Silver Watch Case
   PL: Srebrne Etui na Zegarek

43. [AI · desc] 자신보다 속도가 높은 적과 합을 진행할 때, 합 위력 +1.\n\n자신보다 속도가 높은 적에게 피해를 가할 때, 다음 턴에 대상에게 [Vibration] 위력 3, [Vibration] 횟수 2 부여 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9722].desc
   EN: When Clashing with a faster enemy, Clash Power +1.\n\nWhen dealing damage to a faster enemy, inflict 3 [Vibration] Potency and +2 [Vibration] Count next turn. (once per turn)
   PL: Podczas starcia z wrogiem szybszym niż jednostka, Moc Starcia +1.\n\nGdy zadaje obrażenia wrogowi szybszemu, nakłada w następnej turze 3 Moc [Vibration] i +2 Licznika [Vibration] na cel (1 raz na turę).

44. [AI · name] 빛바랜 시계 케이스
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9722].name
   EN: Faded Watch Case
   PL: Wyblakłe Etui na Zegarek

45. [AI · desc] 턴 종료 시, 속도가 제일 빠른 적 1명에게 다음 턴에 [Binding] 1 부여 (환상체일 경우, 부위 하나).\n\n대상이 [Vibration] 또는 특수 진동을 보유한 경우, 효과가 강화되어 [Binding] 2 부여.\n\n아군이 [Binding]을 보유한 대상을 공격할 때, 가하는 피해량 +(5 + [[Binding] 수치x2.5])% (최대 15%).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9723].desc
   EN: Turn End: Inflict 1 [Binding] to the fastest enemy next turn. (for Abnormalities, a Part)\n\nIf the target has [Vibration] or 'Unique Tremor', inflict 2 [Binding] instead.\n\nWhen an ally attacks targets with [Binding], deal +(5 + (2.5 x [Binding] value)) more damage. (max 15%)
   PL: Na koniec tury nakłada w następnej turze 1 [Binding] na najszybszego wroga (w przypadku Anomalii — jedna Partia).\n\nJeżeli cel ma [Vibration] lub 'Szczególny Wstrząs', zamiast tego nakłada 2 [Binding].\n\nGdy sojusznik atakuje cel z [Binding], zadaje +(5 + (2.5 x wartość [Binding]))% obrażeń (maks. 15%).

46. [AI · name] 경고장
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9723].name
   EN: Warning Notice
   PL: Ostrzeżenie

47. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 낮은 적 3명에게 (9-현재 속도)만큼 [Vibration] 위력 부여 (최소 3).\n\n턴 시작 시 [Vibration] 또는 특수 진동을 12 이상 보유한 적을 대상으로 가하는 피해량 +10%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9724].desc
   EN: First Turn Start of a wave: inflict (9 - current Speed) [Vibration] Potency to 3 enemies with the slowest Speed. (min. 3)\n\nDeal +10% damage against targets with 12+ [Vibration] or 'Unique Tremor' at Turn Start.
   PL: Na pierwszym początku tury fali nakłada Moc [Vibration] równą (9-bieżąca Szybkość) na 3 wrogów z najniższą Szybkością (min. 3).\n\nZadaje +10% obrażeń celom z 12+ Moc [Vibration] lub 'Szczególny Wstrząs' na początku tury.

48. [AI · name] 에칭 시계침
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9724].name
   EN: Etched Clock Hands
   PL: Grawerowane Wskazówki Zegara

49. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 높은 적 1명에게 (9-현재 속도)만큼 [Vibration] 위력(최소 3)과 그 수치의 절반만큼 [Vibration] 횟수를 부여(올림하여 처리, 환상체일 경우 부위 하나).\n\n턴 시작 시 [Vibration] 또는 특수 진동을 12 이상 보유한 적에게 받는 피해량 -10%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9725].desc
   EN: First Turn Start of a wave: inflict (9 - current Speed) [Vibration] Potency (min. 3) and (9 - current Speed)/2 [Vibration] Count to 1 enemy with the fastest Speed. (rounded up; for Abnormalities, a Part)\n\nTake -10% damage from targets with 12+ [Vibration] or 'Unique Tremor' at Turn Start.
   PL: Na pierwszym początku tury fali nakłada (9-bieżąca Szybkość) Moc [Vibration] (min. 3) i tyle samo Licznika [Vibration], ile wynosi połowa tej wartości (zaokrąglone w górę; w przypadku Anomalii — jedna Partia) na 1 wroga z najwyższą Szybkością.\n\nOtrzymuje -10% obrażeń od celów z 12+ Moc [Vibration] lub 'Szczególny Wstrząs' na początku tury.

50. [AI · name] 녹슨 시계침
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9725].name
   EN: Rusted Clock Hands
   PL: Zardzewiałe Wskazówki Zegara

51. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬(E.G.O 스킬 제외)을 보유한 아군이 적과 합하여 승리 시, [Vibration] 위력 2, [Vibration] 횟수 2 부여 (턴 당 2회).\n\n유로지비 소속 인격일 경우 효과가 강화되어, [Vibration] 위력 3, [Vibration] 횟수 3 부여 (턴 당 3회)\n\n해당 인격이 자신보다 공격 레벨이 높은 적과 합 진행 시 합 위력 +2, 합하여 승리 시 가하는 피해량 +20%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9726].desc
   EN: When an ally with Attack Skills(except E.G.O Skills) that inflict [Vibration] Potency, Count, or 'Unique Tremor' wins a Clash, inflict 2 [Vibration] Potency and +2 [Vibration] Count. (2 times per turn)\n\nYurodivy Identities: inflict 3 [Vibration] Potency and +3 [Vibration] Count instead (3 times per turn)\n\nIf the affected Identity Clashes against targets with higher Offense Levels, Clash Power +2; deal +20% damage when attacking after winning the Clash.
   PL: Gdy sojusznik z Umiejętnością ataku (poza Umiejętnościami E.G.O) nakładającą Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' wygrywa starcie z wrogiem, nakłada 2 Moc [Vibration] i +2 Licznika [Vibration] (2 razy na turę).\n\nTożsamości Yurodivy: efekt jest wzmocniony i nakładają 3 Moc [Vibration] i +3 Licznika [Vibration] (3 razy na turę).\n\nGdy ta Tożsamość prowadzi starcie z wrogiem o wyższym Poziomie Ataku, zyskuje Moc Starcia +2, a gdy atakuje po wygranej w starciu, zadaje +20% obrażeń.

52. [AI · name] 낙수의 잔
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9726].name
   EN: Chalice of Trickle-down
   PL: Kielich Kapnących Kropli

53. [AI · desc] 자신보다 속도가 2 이상 높은 적에게 가하는 피해량 +(5 + 속도 차이x2.5)% (최대 15%).\n\n턴 종료 시 이번 턴 동안 자신보다 속도가 2 이상 높은 적에게 공격 스킬(E.G.O 스킬 제외)을 사용하여 한 번이라도 피해를 입혔다면, 다음 턴에 대상에게 [Binding] 2, [ResultReduction] 1을 부여 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9727].desc
   EN: Deal +(5 + (2.5 x Speed difference))% damage against faster enemies with 2+ Speed difference. (max 15%)\n\nTurn End: If an ally dealt damage with an Attack Skill (except E.G.O Skills) this turn against faster enemies with 2+ Speed difference, inflict 2 [Binding] and 1 [ResultReduction] to the enemy next turn. (once per turn)
   PL: Zadaje +(5 + różnica Szybkości x 2.5)% obrażeń wrogom szybszym o co najmniej 2 Szybkości (maks. 15%).\n\nNa koniec tury, jeżeli w tej turze zadano wrogom szybszym o co najmniej 2 Szybkości obrażenia Umiejętnością ataku (poza Umiejętnościami E.G.O) chociaż raz, nakłada w następnej turze na wroga 2 [Binding] i 1 [ResultReduction] (1 raz na turę).

54. [AI · name] 선불 시간 영수증
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9727].name
   EN: Prepaid Time Receipt
   PL: Rachunek za Przedpłacony Czas

55. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 더하기 코인 위력 +2, 피해량 +25%.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(8/코인 수) (최소 1, 소수점 버림)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 공격 스킬(E.G.O 스킬 포함)을 사용하여 적을 [Switch_Vibration] 또는 [FusionVibration] 상태로 만들 경우, 변환되는 [Vibration] 위력과 [Vibration] 횟수 값이 1.5배로 적용(다른 유형으로 변환되는 경우에만 적용)되고 다음 턴에 [DefenseDown] 5를 부여 (턴 당 1회).\n\n턴 시작 시, 속도가 제일 낮은 적 3명에게 (12-현재 속도)만큼 [Vibration] 위력 부여 (최소 6, 웨이브 당 최대 1회).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9728].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Plus Coin Power +2 and deal +25% damage.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(8/# of Coins) (min 1; rounded down)\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' triggers [Switch_Vibration] or [FusionVibration] on an enemy with Attack Skills(Including E.G.O Skills): multiply the [Vibration] Potency and Count by 1.5(only when actually Converting them into different 'Tremor' types) and inflict 5 [DefenseDown] next turn. (once per turn)\n\nTurn Start: inflict (12 - current Speed) [Vibration] Potency (min. 6) to 3 enemies with the slowest Speed. (once per wave)
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie).\n\nUmiejętność 3 sojuszników nakładających Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' zyskuje Moc Monet Plus +2 i zadaje +25% obrażeń.\n- Umiejętności z monetą Minus: zamiast Mocy Monet Plus zyskują Moc Bazową +(8/liczba monet) (min. 1; zaokrąglone w dół).\n\nGdy sojusznik nakładający Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' wywoła Umiejętnością ataku (łącznie z Umiejętnościami E.G.O) [Switch_Vibration] lub [FusionVibration] na wrogu, przekształcane wartości Moc [Vibration] i Licznik [Vibration] są mnożone x 1.5 (działa wyłącznie przy przekształceniu w inny typ „Wstrząsu”) i nakłada w następnej turze 5 [DefenseDown] (1 raz na turę).\n\nNa początku tury nakłada (12-bieżąca Szybkość) Moc [Vibration] (min. 6) na 3 wrogów z najniższą Szybkością (do 1 razy na falę).

56. [AI · name] 회중시계 : 타입 L
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9728].name
   EN: Pocket Watch : Type L
   PL: Zegarek Kieszonkowy : Typ L

57. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 더하기 코인 위력 +2, 피해량 +25%.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(8/코인 수) (최소 1, 소수점 버림)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 자신보다 속도가 2 이상 느린 적에게 피해를 입힐 때 가하는 피해량 +(대상이 보유한 [Vibration] 위력, 최대 25)%, 피해를 입힐 때마다 [DefenseDown] 2 부여 (최대 6).\n\n턴 시작 시, 속도가 제일 높은 적 1명에게 (12-현재 속도)만큼 [Vibration] 위력(최소 6)과 그 수치의 절반만큼 [Vibration] 횟수를 부여(올림하여 처리, 환상체일 경우 부위 하나, 웨이브 당 최대 1회).
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9729].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Plus Coin Power +2 and deal +25% damage.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(8/# of Coins) (min 1; rounded down)\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' deals damage to a slower enemy with 2+ Speed difference between them: deal +([Vibration] Potency on target, max 25)% damage and inflict 2 [DefenseDown] every time the ally deals damage (max 6)\n\nTurn Start: inflict (12 - current Speed) [Vibration] Potency (min. 6) and (12 - current Speed)/2 [Vibration] Count to 1 enemy with the fastest Speed. (rounded up; for Abnormalities, a Part; once per wave)
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie).\n\nUmiejętność 3 sojuszników nakładających Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' zyskuje Moc Monet Plus +2 i zadaje +25% obrażeń.\n- Umiejętności z monetą Minus: zamiast Mocy Monet Plus zyskują Moc Bazową +(8/liczba monet) (min. 1; zaokrąglone w dół).\n\nGdy sojusznik nakładający Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' zadaje obrażenia wrogowi o co najmniej 2 Szybkości wolniejszemu od siebie, zadaje +(Moc [Vibration] celu, maks. 25)% obrażeń i nakłada 2 [DefenseDown] za każdym razem, gdy zadaje obrażenia (maks. 6).\n\nNa początku tury nakłada (12-bieżąca Szybkość) Moc [Vibration] (min. 6) i połowę tej wartości Licznika [Vibration] (zaokrąglone w górę; w przypadku Anomalii — jedna Partia; do 1 razy na falę) na 1 wroga z najwyższą Szybkością.

58. [AI · name] 회중시계 : 타입 E
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9729].name
   EN: Pocket Watch : Type E
   PL: Zegarek Kieszonkowy : Typ E

59. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 더하기 코인 위력 +2, 피해량 +25%.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(8/코인 수) (최소 1, 소수점 버림)\n\n유로지비 소속 인격일 경우 효과가 강화되어 스킬 3의 코인 위력 +2, 피해량 +(25 + 대상이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합, 최대 100)%.\n\n유로지비 소속 인격이 턴 시작 시, 자신의 [Vibration] 횟수 3 증가.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9730].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Plus Coin Power +2 and deal +25% damage.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(8/# of Coins) (min 1; rounded down)\n\nYurodivy Identities: Skill 3 gains Coin Power +2 and deal +(25 + (sum of [Vibration] Potency and Count on target))% damage. (max 100%)\n\nYurodivy Identities: gain +3 [Vibration] Count at Turn Start.
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie).\n\nUmiejętność 3 sojuszników nakładających Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' zyskuje Moc Monet Plus +2 i zadaje +25% obrażeń.\n- Umiejętności z monetą Minus: zamiast Mocy Monet Plus zyskują Moc Bazową +(8/liczba monet) (min. 1; zaokrąglone w dół).\n\nTożsamości Yurodivy: efekt jest wzmocniony i Umiejętność 3 zyskuje Moc Monet +2, zadając +(25 + suma Mocy [Vibration] i Licznika [Vibration] celu, maks. 100)% obrażeń.\n\nTożsamości Yurodivy: na początku tury zyskują +3 Licznika [Vibration].

60. [AI · name] 회중시계 : 타입 Y
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9730].name
   EN: Pocket Watch : Type Y
   PL: Zegarek Kieszonkowy : Typ Y

61. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 더하기 코인 위력 +2, 피해량 +25%.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(8/코인 수) (최소 1, 소수점 버림)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 합을 진행할 때, 자신보다 속도가 2 이상 높은 적과 진행할 경우 합 위력 +2, 가하는 피해량 +(대상이 보유한 [Vibration] 위력, 최대 50)%.\n\n 턴 시작 시, 속도가 제일 느린 아군 셋이 속도가 느린 순으로 [AttackUp] 5, [AttackUp] 3, [AttackUp] 2를 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9731].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Plus Coin Power +2 and deal +25% damage.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(8/# of Coins) (min 1; rounded down)\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' Clashes against a faster enemy with 2+ Speed difference: Clash Power +2 and deal +([Vibration] Potency on target)% damage. (max 50%)\n\nTurn Start: from slowest to fastest, the 3 slowest allies gain 5 [AttackUp], 3 [AttackUp], and 2 [AttackUp] respectively.
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie).\n\nUmiejętność 3 sojuszników nakładających Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' zyskuje Moc Monet Plus +2 i zadaje +25% obrażeń.\n- Umiejętności z monetą Minus: zamiast Mocy Monet Plus zyskują Moc Bazową +(8/liczba monet) (min. 1; zaokrąglone w dół).\n\nGdy sojusznik nakładający Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' prowadzi starcie z wrogiem szybszym o co najmniej 2 Szybkości, zyskuje Moc Starcia +2 i zadaje +(Moc [Vibration] celu, maks. 50)% obrażeń.\n\nNa początku tury trzej najwolniejsi sojusznicy, od najwolniejszego do najszybszego, zyskują kolejno 5 [AttackUp], 3 [AttackUp] i 2 [AttackUp].

62. [AI · name] 회중시계 : 타입 P
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9731].name
   EN: Pocket Watch : Type P
   PL: Zegarek Kieszonkowy : Typ P

63. [AI · desc] 턴 시작시, 모든 아군이 [DefenseUp] <style="upgradeHighlight">4</style> 얻음.\n각 아군이 (자신의 [DefenseUp]/<style="upgradeHighlight">3</style>)만큼 공격 레벨이 증가함. (최대 10)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19751].desc
   EN: Turn Start: all allies gain <style="upgradeHighlight">4</style> [DefenseUp].\nEach ally gains ([DefenseUp] on self / <style="upgradeHighlight">3</style>) Offense Level. (max 10)
   PL: Na początku tury wszyscy sojusznicy zyskują [DefenseUp] <style="upgradeHighlight">4</style>.\nKażdy zyskuje Poziom Ataku równy (swoje [DefenseUp]/<style="upgradeHighlight">3</style>) (maks. 10)

64. [AI · name] 뱀 허물+
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19751].name
   EN: Snake Slough+
   PL: Zrzuta Węża+

65. [AI · desc] 공격 적중시마다 [Zazen] 1 얻음. (스킬 당 <style="upgradeHighlight">3</style>회)\n자신이 이번 턴에 적에게 스킬로 피격 당한 상태면, 얻는 [Zazen] +1.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19752].desc
   EN: On Hit, gain 1 [Zazen]. (<style="upgradeHighlight">3</style> times per Skill)\nIf this unit was hit by an enemy Skill this turn, gain +1 more [Zazen] each time.
   PL: Zyskuje 1 [Zazen] przy każdym trafieniu. (<style="upgradeHighlight">3</style> razy na Umiejętność)\nJeżeli jednostka została w turze trafiona Umiejętnością wroga, zyskuje dodatkowo +1 [Zazen].

66. [AI · name] 거짓 광배+
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19752].name
   EN: False Halo+
   PL: Fałszywa Aureola+

67. [AI · desc] 홀수 턴이면, 모든 아군이 [AttackDmgUp] 1 얻음. 짝수 턴이면, 모든 아군이 [Protection] 1, <style="upgradeHighlight">[DefenseUp] 1</style> 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19753].desc
   EN: In odd-numbered turns, all allies gain 1 [AttackDmgUp]. In even-numbered turns, all allies gain 1 [Protection] <style="upgradeHighlight">and 1 [DefenseUp]</style>.
   PL: W turach nieparzystych wszyscy sojusznicy zyskują 1 [AttackDmgUp]. W turach parzystych wszyscy sojusznicy zyskują 1 [Protection], <style="upgradeHighlight">1 [DefenseUp]</style>.

68. [AI · name] 메트로놈+
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19753].name
   EN: Metronome+
   PL: Metronom+

69. [AI · desc] 스테이지 시작 시 (현재 층 x <style="upgradeHighlight">3</style>)%만큼 모든 아군의 최대 체력이 증가 (최대 <style="upgradeHighlight">30</style>%)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19754].desc
   EN: Encounter Start: all allies gain (current Floor x <style="upgradeHighlight">3</style>)% max HP (max <style="upgradeHighlight">30</style>%)
   PL: Na początku spotkania maks. HP wszystkich sojuszników rośnie o (bieżące piętro x <style="upgradeHighlight">3</style>)% (maks. <style="upgradeHighlight">30</style>%)

70. [AI · name] 굴레+
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19754].name
   EN: Bridle+
   PL: Uzda+

71. [AI · desc] [편성 6번 인격 전용 효과]\n\n전투 시작 시, 자신을 타겟팅한 적의 공격 스킬당 가하는 피해량 +10% (최대 20%)\n\n전투 시작 시 2개 이상의 공격 스킬의 타겟이 되었으면, 자신을 타겟팅한 적에게 <style="upgradeHighlight">(2 x 타겟팅한 스킬 수)</style>만큼 체력 고정 피해와 정신력 피해를 줌. (최대 <style="upgradeHighlight">5</style>. 아군에게는 피해를 주지 않음)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19755].desc
   EN: [Effects apply only to #6 Deployed Identity]\n\nCombat Start: deal +10% damage for every enemy Attack Skill targeting this unit (max 20%)\n\nCombat Start: when targeted by 2+ Attack Skills, deal <style="upgradeHighlight">(# of Skills targeting this unit x 2)</style> fixed HP & SP damage against all enemies targeting this unit. (max <style="upgradeHighlight">5</style>; this effect does not hurt allies)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #6]\n\nNa początku walki zadaje +10% obrażeń za każdą Umiejętność ataku wroga namierzoną na tę jednostkę (maks. 20%)\n\nNa początku walki, jeżeli jest celem co najmniej 2 Umiejętności ataku, zadaje wrogom namierzającym tę jednostkę stałe obrażenia HP i Poczytalności równe <style="upgradeHighlight">(2 x liczba namierzających Umiejętności)</style>. (maks. <style="upgradeHighlight">5</style>; nie rani sojuszników)

72. [AI · name] 경멸의 시선의 경멸+
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19755].name
   EN: Contempt of the Gaze of Contempt+
   PL: Pogarda Pogardliwego Spojrzenia+

73. [AI · desc] 사망할 정도의 피해를 입었다면, 해당 공격동안 체력이 1로 유지되고 해당 공격 종료시 전체 체력의 20%만큼 회복함. (전투당 1회 발동)\n\n<style="upgradeHighlight">자신에게 [Combustion]이 있으면, 대신 해당 공격동안 체력이 1로 유지되고 해당 공격 종료시 전체 체력의 30%만큼 회복함.(위 효과와 합쳐 전투 당 1회 발동)</style>
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19756].desc
   EN: When taking mortal damage, fix HP to 1 for the attack; Attack End: Heal 20% of max HP. (once per Encounter)\n\n<style="upgradeHighlight">If the affected unit has [Combustion]: fix HP to 1 for the attack; Attack End: Heal 30% of max HP instead. (once per Encounter for both this and the above effect)</style>
   PL: Gdy otrzymuje obrażenia śmiertelne, utrzymuje 1 HP przez czas trwania ataku, a po zakończeniu tego ataku odzyskuje 20% Maks. HP. (1 raz na potyczkę)\n\n<style="upgradeHighlight">Jeżeli jednostka ma [Combustion], zamiast tego utrzymuje 1 HP przez czas trwania ataku, a po zakończeniu tego ataku odzyskuje 30% Maks. HP. (1 raz na potyczkę, łącznie z powyższym efektem)</style>

74. [AI · name] 부화하지 않은 불씨+
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19756].name
   EN: Unhatched Embers+
   PL: Niewyklułe Żar+

75. [AI · desc] 전투 중 피격당했다면, 공격자에게 다음 턴에 [Paralysis] 1 부여. (캐릭터 1명당 턴 당 1 회)\n\n<style="upgradeHighlight">전투 시작 시 질투 완전 공명 5 이상이면, 모든 적에게 [Paralysis] 1 부여.</style>
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19757].desc
   EN: When hit during the combat phase, inflict 1 [Paralysis] against the attacker next turn. (Once per turn for each character)\n\n<style="upgradeHighlight">At 5+ Envy A-Reson., at Combat Start: inflict 1 [Paralysis] against all enemies.</style>
   PL: Gdy zostanie trafiona podczas walki, nakłada w następnej turze 1 [Paralysis] na atakującego. (1 raz na turę na postać)\n\n<style="upgradeHighlight">Na początku walki przy co najmniej 5 Pełnym Rezonansie Żądzy, nakłada 1 [Paralysis] na wszystkich wrogów.</style>

76. [AI · name] 대양전 접지 플러그+
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19757].name
   EN: Anti-Ovine Grounding Plug+
   PL: Wtyczka Uziem. Przeciw Owcom+

77. [AI · desc] 아군이 턴 시작 시 [ScarletResultUp] 1 얻음.\n\n검계 또는 흑운회 소속일 경우 효과가 강화되어 [ScarletResultUp] 2, [SlashResultUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2080].desc ; dataList[id=9782].desc
   EN: Turn Start: all allies gain 1 [ScarletResultUp].\n\nBlade Lineage or Kurokumo Clan Identities gain 2 [ScarletResultUp] and 1 [SlashResultUp] instead.
   PL: Na początku tury wszyscy sojusznicy zyskują 1 [ScarletResultUp].\n\nTożsamości Rodu Ostrza lub Klanu Kurokumo zamiast tego zyskują 2 [ScarletResultUp] i 1 [SlashResultUp].

78. [AI · name] 낡은 칼자루
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2080].name ; dataList[id=9782].name
   EN: Worn Hilt
   PL: Zużyta Rękojeść

79. [AI · desc] 턴 시작 시, 흑운회 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 턴 시작 시 [ScarletResultUp] 2, [SlashResultUp] 1 얻음.\n\n흑운회 소속 인격이 사용하는 기본 공격 스킬의 코인 위력 +(4/코인 수, 최소 1), [Laceration] 위력 부여량 +1, [Laceration] 횟수 부여량 +1, 피해량 +(80/코인 수)%.\n\n흑운회 소속 인격의 첫 흐트러짐 구간을 무효로 하고, 체력이 최대 체력의 50% 미만이면 턴 시작 시 [Protection] 2 얻음. 이번 턴에 적에게 피해를 받은 흑운회 소속 인격이 다음 턴에 [Agility] 2 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2081].desc ; dataList[id=9783].desc
   EN: Turn Start: activates when there are 3 or more Kurokumo Clan Identities. (only counts Identities on the field)\n\nAll allies gain 2 [ScarletResultUp] and 1 [SlashResultUp] at Turn Start.\n\nKurokumo Clan Identities' Base Attack Skills: gain Coin Power +(4 / # of Coins; min. 1), inflict an additional 1 [Laceration], +1 [Laceration] Count, and deal +(80/# of Coins)% damage\n\nNullify Kurokumo Clan Identities' first Stagger Threshold; at less than 50% HP, gain 2 [Protection] at Turn Start. Identities that took damage from enemies this turn gain 2 [Agility] next turn.
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Klanu Kurokumo (liczone na polu).\n\nNa początku tury wszyscy sojusznicy zyskują 2 [ScarletResultUp] i 1 [SlashResultUp].\n\nPodstawowe Umiejętności ataku Tożsamości Klanu Kurokumo zyskują Moc Monet +(4/liczba monet, min. 1), nakładają dodatkowo +1 Moc [Laceration], +1 Licznika [Laceration] i zadają +(80/liczba monet)% obrażeń.\n\nUnieważnia pierwszy Próg Oszołomienia Tożsamości Klanu Kurokumo, a jeżeli HP jest poniżej 50% Maks. HP, na początku tury zyskuje 2 [Protection]. Tożsamości Klanu Kurokumo, które otrzymały w tej turze obrażenia od wroga, zyskują w następnej turze 2 [Agility].

80. [AI · name] 절경
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2081].name ; dataList[id=9783].name
   EN: Resplendence
   PL: Olśnienie

81. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 턴 시작 시 [SlashResultUp] 2 얻음, 가하는 피해량 +35%.\n\n검계 소속 인격이 적에게 치명타 피해를 입힐 때, 보유한 ([Breath] 위력/2)만큼 추가 오만 피해를 입힘.\n\n검계 소속 인격이 턴 종료 시 [Breath] 위력을 30 이상 보유하였다면, [Breath] 위력을 10 소모하여 다음 턴에 [SlashDamageUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2082].desc ; dataList[id=9784].desc
   EN: Turn Start: activates when there are 3 or more Blade Lineage Identities. (only counts Identities on the field)\n\nTurn Start: all allies gain 2 [SlashResultUp], and deal +35% damage.\n\nTurn Start: when a Blade Lineage Identity hits critically, deal additional Pride damage equal to ([Breath] Potency / 2) on self.\n\nIf a Blade Lineage Identity has 30+ [Breath] Potency at Turn End, consume 10 [Breath] Potency and gain 2 [SlashDamageUp] next turn
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nNa początku tury wszyscy sojusznicy zyskują 2 [SlashResultUp] i zadają +35% obrażeń.\n\nNa początku tury, gdy Tożsamość Rodu Ostrza zadaje wrogowi Krytykę, zadaje dodatkowe obrażenia Pychy równe (Moc [Breath]/2).\n\nJeżeli Tożsamość Rodu Ostrza ma co najmniej 30 Moc [Breath] na koniec tury, zużywa 10 Moc [Breath] i zyskuje w następnej turze 2 [SlashDamageUp].

82. [AI · name] 탁마
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2082].name ; dataList[id=9784].name
   EN: Cultivation
   PL: Doszlifowanie

83. [AI · desc] 턴 시작시, 모든 아군이 [DefenseUp] 4 얻음.\n각 아군이 (자신의 [DefenseUp]/<style="upgradeHighlight">2</style>)만큼 공격 레벨이 증가함. (최대 10)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29751].desc
   EN: Turn Start: all allies gain 4 [DefenseUp].\nEach ally gains ([DefenseUp] on self / <style="upgradeHighlight">2</style>) Offense Level. (max 10)
   PL: Na początku tury wszyscy sojusznicy zyskują 4 [DefenseUp].\nKażdy zyskuje Poziom Ataku równy (swoje [DefenseUp]/<style="upgradeHighlight">2</style>) (maks. 10)

84. [AI · name] 뱀 허물++
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29751].name
   EN: Snake Slough++
   PL: Zrzuta Węża++

85. [AI · desc] 공격 적중시마다 [Zazen] <style="upgradeHighlight">2</style> 얻음. (스킬 당 3회)\n자신이 이번 턴에 적에게 스킬로 피격 당한 상태면, 얻는 [Zazen] +1.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29752].desc
   EN: On Hit, gain <style="upgradeHighlight">2</style> [Zazen]. (3 times per Skill)\nIf this unit was hit by an enemy Skill this turn, gain +1 more [Zazen] each time.
   PL: Zyskuje <style="upgradeHighlight">2</style> [Zazen] przy każdym trafieniu. (3 razy na Umiejętność)\nJeżeli jednostka została w turze trafiona Umiejętnością wroga, zyskuje dodatkowo +1 [Zazen].

86. [AI · name] 거짓 광배++
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29752].name
   EN: False Halo++
   PL: Fałszywa Aureola++

87. [AI · desc] 홀수 턴이면, 모든 아군이 [AttackDmgUp] 1, <style="upgradeHighlight">[AttackUp] 1</style> 얻음. 짝수 턴이면, 모든 아군이 [Protection] 1, [DefenseUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29753].desc
   EN: In odd-numbered turns, all allies gain 1 [AttackDmgUp] <style="upgradeHighlight">and 1 [AttackUp]</style>. In even-numbered turns, all allies gain 1 [Protection] and 1 [DefenseUp].
   PL: W turach nieparzystych wszyscy sojusznicy zyskują 1 [AttackDmgUp], <style="upgradeHighlight">1 [AttackUp]</style>. W turach parzystych wszyscy sojusznicy zyskują 1 [Protection], 1 [DefenseUp].

88. [AI · name] 메트로놈++
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29753].name
   EN: Metronome++
   PL: Metronom++

89. [AI · desc] 스테이지 시작 시 (현재 층 x <style="upgradeHighlight">5</style>)%만큼 모든 아군의 최대 체력이 증가 (최대 <style="upgradeHighlight">50</style>%)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29754].desc
   EN: Encounter Start: all allies gain (current Floor x <style="upgradeHighlight">5</style>)% max HP (max <style="upgradeHighlight">50</style>%)
   PL: Na początku spotkania maks. HP wszystkich sojuszników rośnie o (bieżące piętro x <style="upgradeHighlight">5</style>)% (maks. <style="upgradeHighlight">50</style>%)

90. [AI · name] 굴레++
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29754].name
   EN: Bridle++
   PL: Uzda++

91. [AI · desc] [편성 <style="upgradeHighlight">1번,</style> 6번 인격 전용 효과]\n\n전투 시작 시, 자신을 타겟팅한 적의 공격 스킬당 가하는 피해량 +10% (최대 <style="upgradeHighlight">30</style>%)\n\n전투 시작 시 2개 이상의 공격 스킬의 타겟이 되었으면, 자신을 타겟팅한 적에게 (2 x 타겟팅한 스킬 수)만큼 체력 고정 피해와 정신력 피해를 줌. (최대 <style="upgradeHighlight">10</style>. 아군에게는 피해를 주지 않음)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29755].desc
   EN: [Effects apply only to <style="upgradeHighlight">#1</style> and #6 Deployed Identities]\n\nCombat Start: deal +10% damage for every enemy Attack Skill targeting this unit (max <style="upgradeHighlight">30</style>%)\n\nCombat Start: when targeted by 2+ Attack Skills, deal (# of Skills targeting this unit x 2) fixed HP & SP damage against all enemies targeting this unit. (max <style="upgradeHighlight">10</style>; this effect does not hurt allies)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale <style="upgradeHighlight">#1,</style> #6]\n\nNa początku walki zadaje +10% obrażeń za każdą Umiejętność ataku wroga namierzoną na tę jednostkę (maks. <style="upgradeHighlight">30</style>%)\n\nNa początku walki, jeżeli jest celem co najmniej 2 Umiejętności ataku, zadaje wrogom namierzającym tę jednostkę stałe obrażenia HP i Poczytalności równe (2 x liczba namierzających Umiejętności). (maks. <style="upgradeHighlight">10</style>. Nie rani sojuszników)

92. [AI · name] 경멸의 시선의 경멸++
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29755].name
   EN: Contempt of the Gaze of Contempt++
   PL: Pogarda Pogardliwego Spojrzenia++

93. [AI · desc] 사망할 정도의 피해를 입었다면, 해당 공격동안 체력이 1로 유지되고 해당 공격 종료시 전체 체력의 20%만큼 회복함. (전투당 1회 발동)\n\n자신에게 [Combustion]이 있으면, 대신 해당 공격동안 체력이 1로 유지되고 해당 공격 종료시 전체 체력의 <style="upgradeHighlight">40</style>%만큼 회복함.(위 효과와 합쳐 전투 당 1회 발동)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29756].desc
   EN: When taking mortal damage, fix HP to 1 for the attack; Attack End: Heal 20% of max HP. (once per Encounter)\n\nIf the affected unit has [Combustion]: fix HP to 1 for the attack; Attack End: Heal <style="upgradeHighlight">40</style>% of max HP instead. (once per Encounter for both this and the above effect)
   PL: Gdy otrzymuje obrażenia śmiertelne, utrzymuje 1 HP przez czas trwania ataku, a po zakończeniu tego ataku odzyskuje 20% Maks. HP. (1 raz na potyczkę)\n\nJeżeli jednostka ma [Combustion], zamiast tego utrzymuje 1 HP przez czas trwania ataku, a po zakończeniu tego ataku odzyskuje <style="upgradeHighlight">40</style>% Maks. HP. (1 raz na potyczkę, łącznie z powyższym efektem)

94. [AI · name] 부화하지 않은 불씨++
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29756].name
   EN: Unhatched Embers++
   PL: Niewyklułe Żar++

95. [AI · desc] 턴 시작시, 모든 아군이 [DefenseUp] 2 얻음.\n각 아군이 (자신의 [DefenseUp]/4)만큼 공격 레벨이 증가함. (최대 10)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9751].desc
   EN: Turn Start: all allies gain 2 [DefenseUp].\nEach ally gains ([DefenseUp] on self / 4) Offense Level. (max 10)
   PL: Na początku tury wszyscy sojusznicy zyskują 2 [DefenseUp].\nKażdy zyskuje Poziom Ataku równy (swoje [DefenseUp]/4) (maks. 10)

96. [AI · name] 뱀 허물
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9751].name
   EN: Snake Slough
   PL: Zrzuta Węża

97. [AI · desc] 공격 적중시마다 [Zazen] 1 얻음. (스킬 당 2회)\n자신이 이번 턴에 적에게 스킬로 피격 당한 상태면, 얻는 [Zazen] +1.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9752].desc
   EN: On Hit, gain 1 [Zazen]. (2 times per Skill)\nIf this unit was hit by an enemy Skill this turn, gain +1 more [Zazen] each time.
   PL: Zyskuje 1 [Zazen] przy każdym trafieniu. (2 razy na Umiejętność)\nJeżeli jednostka została w turze trafiona Umiejętnością wroga, zyskuje dodatkowo +1 [Zazen].

98. [AI · name] 거짓 광배
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9752].name
   EN: False Halo
   PL: Fałszywa Aureola

99. [AI · desc] 홀수 턴이면, 모든 아군이 [AttackDmgUp] 1 얻음. 짝수 턴이면, 모든 아군이 [Protection] 1 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9753].desc
   EN: In odd-numbered turns, all allies gain 1 [AttackDmgUp]. In even-numbered turns, all allies gain 1 [Protection].
   PL: W turach nieparzystych wszyscy sojusznicy zyskują 1 [AttackDmgUp]. W turach parzystych wszyscy sojusznicy zyskują 1 [Protection].

100. [AI · name] 메트로놈
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9753].name
   EN: Metronome
   PL: Metronom

101. [AI · desc] 스테이지 시작 시 (현재 층 x 2)%만큼 모든 아군의 최대 체력이 증가 (최대 20%)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9754].desc
   EN: Encounter Start: all allies gain (current Floor x 2)% max HP (max 20%)
   PL: Na początku spotkania maks. HP wszystkich sojuszników rośnie o (bieżące piętro x 2)% (maks. 20%)

102. [AI · desc] [편성 6번 인격 전용 효과]\n\n전투 시작 시, 자신을 타겟팅한 적의 공격 스킬당 가하는 피해량 +10% (최대 20%)\n\n전투 시작 시 2개 이상의 공격 스킬의 타겟이 되었으면, 자신을 타겟팅한 적에게 타겟팅한 스킬 수만큼 체력 고정 피해와 정신력 피해를 줌. (최대 3. 아군에게는 피해를 주지 않음)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9755].desc
   EN: [Effects apply only to #6 Deployed Identity]\n\nCombat Start: deal +10% damage for every enemy Attack Skill targeting this unit (max 20%)\n\nCombat Start: when targeted by 2+ Attack Skills, deal (# of Skills targeting this unit) fixed HP & SP damage against all enemies targeting this unit. (max 3; this effect does not hurt allies)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #6]\n\nNa początku walki zadaje +10% obrażeń za każdą Umiejętność ataku wroga namierzoną na tę jednostkę (maks. 20%)\n\nNa początku walki, jeżeli jest celem co najmniej 2 Umiejętności ataku, zadaje wrogom namierzającym tę jednostkę stałe obrażenia HP i Poczytalności w liczbie namierzających Umiejętności. (maks. 3; nie rani sojuszników)

103. [AI · name] 경멸의 시선의 경멸
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9755].name
   EN: Contempt of the Gaze of Contempt
   PL: Pogarda Pogardliwego Spojrzenia

104. [AI · desc] 사망할 정도의 피해를 입었다면, 해당 공격동안 체력이 1로 유지되고 해당 공격 종료시 전체 체력의 20%만큼 회복함. (전투당 1회 발동)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9756].desc
   EN: When taking mortal damage, fix HP to 1 for the attack; Attack End: Heal 20% of max HP. (once per Encounter)
   PL: Gdy otrzymuje obrażenia śmiertelne, utrzymuje 1 HP podczas ataku, a po jego zakończeniu odzyskuje 20% Maks. HP. (1 raz na potyczkę)

105. [AI · name] 부화하지 않은 불씨
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9756].name
   EN: Unhatched Embers
   PL: Niewyklułe Żar

106. [AI · desc] 전투 중 피격당했다면, 공격자에게 다음 턴에 [Paralysis] 1 부여. (캐릭터 1명당 턴 당 1 회)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9757].desc
   EN: When hit during the combat phase, inflict 1 [Paralysis] against the attacker next turn. (Once per turn for each character)
   PL: Gdy zostanie trafiona podczas walki, nakłada w następnej turze 1 [Paralysis] na atakującego. (1 raz na turę na postać)

107. [AI · desc] 턴 시작 시 대기 해제된 인격이 있으면, 해당 인격이 정신력 10 회복, [Enhancement] 2, [ParryingResultUp] 2 얻음, 자신의 스킬 1, 2, 3 속성의 E.G.O 자원을 1개씩 얻음.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9758].desc
   EN: Turn Start: If an Identity has Substituted in, the said Identity heals 10 SP and gains 2 [Enhancement], 2 [ParryingResultUp], and gains 1 E.G.O resource for each one of their Skills 1, 2, and 3
   PL: Na początku tury, jeżeli któraś Tożsamość Weszła z rezerwy, ta Tożsamość odzyskuje 10 Poczytalności, zyskuje 2 [Enhancement] i 2 [ParryingResultUp] oraz po 1 zasobie E.G.O atrybutu swoich Umiejętności 1, 2 i 3.

108. [AI · name] 왕의 잔재
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9758].name
   EN: Vestiges of the King
   PL: Resztki Króla

109. [AI · desc] [편성 7번 인격 전용 효과]\n\n스킬, 코인 효과로 얻는 [Vibration] 횟수의 값 +1\n\n- 공격 대상이 흐트러짐, 사기저하, 패닉 상태면 대신 +2
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9759].desc
   EN: [Effects apply only to #7 Deployed Identity]\n\nGain +1 more [Vibration] Count from Skill or Coin effects\n\n- If the target is in Staggered, Low Morale, or Panic states, gain +2 more instead
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #7]\n\nZyskuje +1 wartości Licznika [Vibration] z efektów Umiejętności i monet\n\n- Jeżeli cel jest w stanie Oszołomienia, Niskiego Moralu lub Paniki, zamiast tego zyskuje +2

110. [AI · name] 불 꺼진 랜턴
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9759].name
   EN: Snuffed Lantern
   PL: Zgaszona Lampa

111. [AI · desc] [편성 1번 인격 전용 효과]\n\n턴 시작시 흐트러짐, 사기저하, 패닉 상태인 적이 있으면, 모든 적에게 [AttackDown] 1 또는 [DefenseDown] 1 부여. (턴 당 최대 3회)\n\n흐트러짐, 사기저하, 패닉 상태인 적에게 공격 적중시, [AttackDown] 1 또는 [DefenseDown] 1 부여 (턴 당 최대 3회)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9760].desc
   EN: [Effects apply only to #1 Deployed Identity]\n\nIf there are enemies in Staggered, Low Morale, or Panic states at Turn Start, inflict 1 [AttackDown] or 1 [DefenseDown] against all enemies. (3 times per turn)\n\nOn Hit against enemies in Staggered, Low Morale, or Panic states: inflict 1 [AttackDown] or 1 [DefenseDown] (3 times per turn)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #1]\n\nNa początku tury, jeżeli jest wrogów w stanie Oszołomienia, Niskiego Moralu lub Paniki, nakłada 1 [AttackDown] lub 1 [DefenseDown] na wszystkich wrogów. (do 3 razy na turę)\n\nPrzy trafieniu atakiem wroga w stanie Oszołomienia, Niskiego Moralu lub Paniki, nakłada 1 [AttackDown] lub 1 [DefenseDown] (do 3 razy na turę)

112. [AI · name] 불 꺼진 촛대
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9760].name
   EN: Snuffed Candlestick
   PL: Zgaszony Świecznik

113. [AI · desc] [편성 1, 2, 7, 8번 인격 전용 효과]\n\n스킬, 코인 효과로 얻는 [Vibration] 횟수의 값 +1\n  - 공격 대상이 흐트러짐, 사기저하, 패닉 상태면 대신 +2\n\n턴 시작시 흐트러짐, 사기저하, 패닉 상태인 적이 있으면, 모든 적에게 [AttackDown] 2 또는 [DefenseDown] 2 부여 (턴 당 최대 3회)\n\n흐트러짐, 사기저하, 패닉 상태인 적에게 공격 적중시, [AttackDown] 1 또는 [DefenseDown] 1 부여 (턴 당 최대 3회. 다른 인격과 횟수 공유)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9761].desc
   EN: [Effects apply only to #1, #2, #7, and #8 Deployed Identities]\n\nGain +1 more [Vibration] Count from Skill & Coin effects\n  - If the target is in Staggered, Low Morale, or Panic states, gain +2 more instead\n\nIf there are enemies in Staggered, Low Morale, or Panic states at Turn Start, inflict 2 [AttackDown] or 2 [DefenseDown] against all enemies. (3 times per turn)\n\nOn Hit against enemies in Staggered, Low Morale, or Panic states: inflict 1 [AttackDown] or 1 [DefenseDown] (3 times per turn between all Identities)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #1, #2, #7 i #8]\n\nZyskuje +1 wartości Licznika [Vibration] z efektów Umiejętności i monet\n  - Jeżeli cel jest w stanie Oszołomienia, Niskiego Moralu lub Paniki, zamiast tego zyskuje +2\n\nNa początku tury, jeżeli jest wrogów w stanie Oszołomienia, Niskiego Moralu lub Paniki, nakłada 2 [AttackDown] lub 2 [DefenseDown] na wszystkich wrogów (do 3 razy na turę)\n\nPrzy trafieniu atakiem wroga w stanie Oszołomienia, Niskiego Moralu lub Paniki, nakłada 1 [AttackDown] lub 1 [DefenseDown] (do 3 razy na turę łącznie dla wszystkich Tożsamości)

114. [AI · name] 그림자 괴물
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9761].name
   EN: Shadow Monster
   PL: Potwór Cieni

115. [AI · desc] 아군의 스킬 적중 시마다, [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과의 위력 1 부여 (턴 당 3회)\n\n아군이 적 처치 시 무작위 아군에게 다음 턴에 [Breath] 횟수, [Charge] 횟수, [Agility], [AttackUp], [DefenseUp] 중 무작위 1개 효과 1 부여 (턴 당 3회)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9762].desc
   EN: On Hit from ally Skills) randomly select one of the following effects: [Combustion], [Laceration], [Vibration], [Burst], and [Sinking], then inflict 1 Potency of the selected effect (3 times per turn)\n\nOn Kill from allies) randomly select one of the following effects: [Breath] Count, [Charge] Count, [Agility], [AttackUp], and [DefenseUp], then inflict 1 of the selected effect to a random ally (3 times per turn)
   PL: Przy każdym trafieniu Umiejętnością sojusznika, nakłada Moc 1 jednego losowego efektu spośród [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] (3 razy na turę)\n\nPrzy zabiciu wroga przez sojusznika, nakłada 1 jednego losowego efektu spośród Licznika [Breath], Licznika [Charge], [Agility], [AttackUp] i [DefenseUp] na losowego sojusznika w następnej turze (3 razy na turę)

116. [AI · name] 포장용 상자
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9762].name
   EN: Packaging Box
   PL: Kartonowe Opakowanie

117. [AI · desc] 턴 시작시, 모든 아군이 '분노 ~ 질투 피해량 증가' 중 무작위 효과 1 얻음\n\n턴 시작시, 모든 적에게 '분노 ~ 질투 취약' 중 무작위 효과 1 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9763].desc
   EN: Turn Start: randomly select 1 out of 'Wrath ~ Envy DMG Up' effects and apply 1 Stack to all allies\n\nTurn Start: randomly select 1 out of 'Wrath ~ Envy Fragility' effects and inflict 1 Stack to all enemies
   PL: Na początku tury wszyscy sojusznicy zyskują 1 losowego efektu spośród 'Wzrost Obrażeń Gniewu ~ Żądzy'\n\nNa początku tury nakłada 1 losowego efektu spośród 'Wrażliwości Gniewu ~ Żądzy' na wszystkich wrogów

118. [AI · name] 포장용 끈
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9763].name
   EN: Packaging Ribbon
   PL: Wstążka Opakowaniowa

119. [AI · desc] 아군의 스킬 적중 시마다, [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 2개 효과의 위력 1 부여 (턴 당 3회)\n\n아군의 스킬 적중 시마다, 무작위 아군 두 명에게 다음 턴에 [Breath] 횟수, [Charge] 횟수, [Agility], [AttackUp], [DefenseUp] 중 무작위 1개 효과 1 부여 (턴 당 3회)\n\n턴 시작시, 모든 아군이 '분노 ~ 질투 피해량 증가' 중 무작위 효과 2가지를 1씩 얻음\n\n턴 시작시, 모든 적에게 '분노 ~ 질투 취약' 중 무작위 효과 2가지를 1씩 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9764].desc
   EN: When an ally hits with a Skill, randomly select 2 of the following effects: [Combustion], [Laceration], [Vibration], [Burst], and [Sinking], then inflict 1 Potency of the selected effect (3 times per turn)\n\nWhen an ally hits with a Skill, randomly select one of the following effects: [Breath] Count, [Charge] Count, [Agility], [AttackUp], and [DefenseUp], then inflict 1 of the selected effect to 2 random allies (3 times per turn)\n\nTurn Start: randomly select 2 out of 'Wrath ~ Envy DMG Up' effects and apply 1 Stack to all allies\n\nTurn Start: randomly select 2 out of 'Wrath ~ Envy Fragility' effects and inflict 1 Stack to all enemies
   PL: Przy każdym trafieniu Umiejętnością sojusznika, nakłada Moc 1 dla 2 losowych efektów spośród [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] (3 razy na turę)\n\nPrzy każdym trafieniu Umiejętnością sojusznika, nakłada 1 jednego losowego efektu spośród Licznika [Breath], Licznika [Charge], [Agility], [AttackUp] i [DefenseUp] na dwóch losowych sojuszników w następnej turze (3 razy na turę)\n\nNa początku tury wszyscy sojusznicy zyskują po 1 dla 2 losowych efektów spośród 'Wzrost Obrażeń Gniewu ~ Żądzy'\n\nNa początku tury nakłada po 1 dla 2 losowych efektów spośród 'Wrażliwości Gniewu ~ Żądzy' na wszystkich wrogów

120. [AI · desc] 아군이 턴 종료 시 피해를 입힌 공격 스킬 수에 비례하여 다음 턴에 [Breath] 위력 2 획득.\n- 집중 전투 방식의 스테이지에서는 효과가 강화되어 [Breath] 위력 4 획득.\n\n턴 시작 시, 체력이 가장 낮은 아군에게 호흡 2, [Breath] 횟수 2, [Protection] 2 부여.\n\n아군이 본인의 정신력에 비례하여 적에게 입히는 피해량 +(정신력 절댓값. 최소 0)%\n\n더하기 코인 스킬을 보유한 아군이 흐트러짐 상태에서 풀려날 때 정신력 최대로 회복 (침식 상태일 경우에는 발동하지 않음).\n\n모든 스킬이 빼기 코인인 아군의 경우에는 턴 시작 시 [Paralysis] 5 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9765].desc
   EN: Gain 2 [Breath] Potency next turn based on the number of allied Attack Skills that dealt damage by Turn End\n- In Focused Encounters, gain 4 [Breath] Potency instead.\n\nTurn Start: apply 2 [Breath], +2 [Breath] Count, and 2 [Protection] on the ally with the least HP.\n\nDeal +(absolute value of SP)% damage. (min 0%)\n\nWhen an ally with Plus Coin Skills recovers from Stagger, fully heal SP. (does not activate when Corroded)\n\nFor an ally with all Minus Coin Skills: gain 5 [Paralysis] at Turn Start.
   PL: Na koniec tury sojusznik zyskuje w następnej turze 2 Moc [Breath] za każdą Umiejętność ataku, która zadała obrażenia do końca tury.\n- W walkach skupionych zyskuje 4 Moc [Breath].\n\nNa początku tury nakłada na sojusznika z najmniejszym HP 2 Oddechu, 2 Licznika [Breath] i 2 [Protection].\n\nSojusznik zadaje +(wartość bezwzględna Poczytalności. min. 0)% obrażeń wrogom\n\nGdy sojusznik z Umiejętnościami z monetami Plus dochodzi do siebie z Oszołomienia, odzyskuje całą Poczytalność (nie uruchamia się w stanie Korozji E.G.O).\n\nSojusznik z samymi monetami Minus zyskuje na początku tury 5 [Paralysis]

121. [AI · name] 기쁜 봉제인형
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9765].name
   EN: Jolly Plushie
   PL: Wesoła Pluszowa Zabawka

122. [AI · desc] 생존한 [RequestedTarget]이 없을 경우, 아군이 처음 공격하는 적에게 [RequestedTarget] 효과를 부여함. (턴 당 1회)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9766].desc
   EN: If there are no surviving [RequestedTarget], inflict the [RequestedTarget] effect against the first enemy to be attacked by an ally. (once per turn)
   PL: Jeżeli nie ma żywych [RequestedTarget], nakłada efekt [RequestedTarget] na pierwszego wroga zaatakowanego przez sojusznika. (1 raz na turę)

123. [AI · name] 묵시적 계약 갱신
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9766].name
   EN: Implicit Contract Renewal
   PL: Domniemane Odnowienie Umowy

124. [AI · desc] [1번 편성 전용 효과]\n\n매 턴마다 [Enhancement] 2, [Vulnerable] 1 얻음\n\n메인 공격 대상의 방어 레벨이 감소한 상태면, 공격 전에 [Breath] 5 얻음\n\n오만 관통 스킬의 피해량 +(50/코인 수)%. (E.G.O 포함)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9767].desc
   EN: [Effect applies only to #1 Deployed Identity]\n\nGain 2 [Enhancement] and 1 [Vulnerable] every turn\n\nIf the main target currently has a reduced Defense Level, gain 5 [Breath] before attack\n\nPride Pierce Skills deal +(50 / # of Coins)% damage (including E.G.O)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #1]\n\nW każdej turze zyskuje 2 [Enhancement] i 1 [Vulnerable]\n\nJeżeli główny cel ma obniżony Poziom Obrony, zyskuje 5 [Breath] przed atakiem\n\nUmiejętności Kłucia Pychy zadają +(50/liczba monet)% obrażeń. (łącznie z E.G.O)

125. [AI · name] 흑염 파이프
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9767].name
   EN: Darkflame Smoking Pipe
   PL: Fajka Czarnego Płomienia

126. [AI · desc] 적의 관통 내성이 1.5 이하인 경우, 관통 내성 +0.3
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9768].desc
   EN: If the target has 1.5 or lower Pierce Resistance, Pierce Resistance +0.3
   PL: Jeżeli odporność celu na Kłucie wynosi 1.5 lub mniej, Odporność na Kłucie +0.3

127. [AI · name] 평등
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9768].name
   EN: Equalizer
   PL: Równość

128. [AI · desc] 턴 종료시 이번 턴에 퇴각한 아군이 있으면, 다음 턴 시작시 속도가 가장 빠른 아군 1명이 [Enhancement] 2, [AttackDmgUp] 1 얻음\n\n전투 시작시 이번 턴에 대기해제된 아군이 있으면, 대기해제된 아군이 [Enhancement] 2, [Endurance] 2 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9769].desc
   EN: Turn End: if any allies Retreated this turn, 1 ally with the fastest Speed gains 2 [Enhancement] and 1 [AttackDmgUp] at the next Turn Start\n\nCombat Start: if any allies were Substituted in this turn, allies that were Substituted in gain 2 [Enhancement] and 2 [Endurance]
   PL: Na koniec tury, jeżeli jakiś sojusznik wycofał się w tej turze, 1 sojusznik z najwyższą Szybkością zyskuje 2 [Enhancement] i 1 [AttackDmgUp] na początku następnej tury\n\nNa początku walki, jeżeli któryś sojusznik wszedł z rezerwy w tej turze, sojusznicy, którzy weszli z rezerwy, zyskują 2 [Enhancement] i 2 [Endurance]

129. [AI · name] 신속한 지휘
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9769].name
   EN: Swift Command
   PL: Szybkie Dowodzenie

130. [AI · desc] 턴 시작시 자신에게 [Breath]이 있으면, [DefenseUp] 2, [Endurance] 1 얻음\n\n[Breath]이 있으면 처음으로 적중하는 코인의 피해량 +10%\n\n해당 코인이 크리티컬 적중시, 크리티컬 피해량 +20%
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9770].desc
   EN: Turn Start: if this unit has [Breath], gain 2 [DefenseUp] and 1 [Endurance]\n\nIf this unit has [Breath], the first Coin to hit deals +10% damage\n\nIf the said Coin hits critically, +20% Damage on Critical Hit
   PL: Na początku tury, jeżeli jednostka ma [Breath], zyskuje 2 [DefenseUp] i 1 [Endurance]\n\nJeżeli jednostka ma [Breath], pierwsza trafiająca moneta zadaje +10% obrażeń\n\nJeżeli ta moneta trafi Krytyką, zadaje +20% obrażeń Krytyką

131. [AI · name] 톱니 파편
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9770].name
   EN: Gear Shrapnel
   PL: Odłamki Zębatki

132. [AI · desc] [Bullet]을 소모할 수 있는 스킬에서 소모하지 않을 경우, 이번 턴과 다음 턴에 [Enhancement] 1 얻음 (턴 당 1회)\n\n[Bullet]을 얻으면, 이번 턴과 다음 턴에 사용하는 스킬 3의 피해량 +50%\n\n[Bullet]을 소모하는 스킬 사용 시, [Breath] 3 [Breath] 횟수 1 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9771].desc
   EN: If a Skill that can spend [Bullet] does not spend [Bullet], gain 1 [Enhancement] this turn and next turn (once per turn)\n\nWhen gaining [Bullet], Skill 3 deals +50% damage this turn and next turn when used\n\nWhen using a Skill that spends [Bullet], gain 3 [Breath] and +1 [Breath] Count
   PL: Jeżeli Umiejętność mogąca zużyć [Bullet] nie zużyje [Bullet], zyskuje 1 [Enhancement] w tej i następnej turze (1 raz na turę)\n\nPrzy zdobyciu [Bullet], Umiejętność 3 użyta w tej i następnej turze zadaje +50% obrażeń\n\nPrzy użyciu Umiejętności zużywającej [Bullet], zyskuje 3 [Breath] i +1 Licznika [Breath]

133. [AI · name] 근접 전술 교본
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9771].name
   EN: CQC Manual
   PL: Podręcznik Walki Wręcz

134. [AI · desc] [Combustion] 위력 또는 특수 화상을 부여하는 기본 공격 스킬로 적과 합 승리 시, [Combustion] 위력 2 부여 (인격 별로 턴 당 2회).\n\n[Combustion] 횟수를 부여하는 기본 공격 스킬로 적과 합 승리 시, 대상의 [Combustion] 횟수 2 증가. (적 별로 턴 당 3회)\n\n[Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 기본 공격 스킬이 각 스킬의 보유량만큼 공격 레벨이 증가 (최대 3).\n- 해당 스킬의 보유량이 3개 이상인 경우, 공격 레벨이 2만큼 추가로 증가.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9772].desc
   EN: On Clash Win with a Base Attack Skill that inflicts [Combustion] Potency or 'Unique Burn', inflict 2 [Combustion] Potency (2 times per turn per Identity)\n\nOn Clash Win with a Base Attack Skill that inflicts [Combustion] Count, inflict +2 [Combustion] Count (3 times per turn per enemy)\n\nBase Attack Skills that inflict [Combustion] Potency, Count, or 'Unique Burn': each Skill gains Offense Level equal to the number of copies of each Skill(max 3).\n- If a Skill has 3+ copies, gain 2 additional Offense Level.
   PL: Gdy Podstawowa Umiejętność ataku nakładająca Moc [Combustion] lub 'Szczególne Podpalenie' wygra starcie z wrogiem, nakłada 2 Moc [Combustion] (2 razy na turę na Tożsamość).\n\nGdy Podstawowa Umiejętność ataku nakładająca Licznik [Combustion] wygra starcie z wrogiem, zwiększa Licznik [Combustion] celu o 2. (3 razy na turę na wroga)\n\nPodstawowe Umiejętności ataku nakładające Moc [Combustion], Licznik [Combustion] lub 'Szczególne Podpalenie' zyskują Poziom Ataku równy liczbie posiadanych Umiejętności (maks. 3).\n- Jeżeli dana Umiejętność ma 3 lub więcej, Poziom Ataku rośnie dodatkowo o 2.

135. [AI · name] 점화 장갑
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9772].name
   EN: Combustion Gloves
   PL: Zapalające Rękawice

136. [AI · desc] [Burst] 횟수를 부여하는 기본 공격 스킬로 적과 합 승리 시, 대상의 [Burst] 횟수 3 증가. (적 별로 턴 당 2회)\n\n적중 시 대상 적에게 [Burst]이 없으면, [Burst] 위력을 부여하는 코인 효과가 [Burst] 위력을 부여하는 대신 [Burst] 횟수를 부여 (최대 4, 적 별로 턴 당 2회, 환상체일 경우 부위 별로 계산)\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 기본 공격 스킬이 각 스킬의 보유량만큼 공격 레벨이 증가 (최대 3).\n- 해당 스킬의 보유량이 3개 이상인 경우, 공격 레벨이 2만큼 추가로 증가.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9773].desc
   EN: On Clash Win with a Base Attack Skill that inflicts [Burst] Potency or Count against an enemy, inflict +3 [Burst] Count (2 times per turn per enemy)\n\nOn Hit: if the enemy does not have [Burst], Coin effects that inflict [Burst] Potency inflict [Burst] Count instead (max 4; 2 times per turn per enemy; for Abnormalities, for each Part)\n\nBase Attack Skills that inflict [Burst] Potency or Count: each Skill gains Offense Level equal to the number of copies of each Skill(max 3).\n- If a Skill has 3+ copies, gain 2 additional Offense Level.
   PL: Gdy Podstawowa Umiejętność ataku nakładająca Licznik [Burst] wygra starcie z wrogiem, zwiększa Licznik [Burst] celu o 3. (2 razy na turę na wroga)\n\nPrzy trafieniu, jeżeli cel nie ma [Burst], efekty monet nakładających Moc [Burst] nakładają zamiast tego Licznik [Burst] (maks. 4, 2 razy na turę na wroga, w przypadku Anomalii liczone per Partia)\n\nPodstawowe Umiejętności ataku nakładające Moc [Burst] lub Licznik [Burst] zyskują Poziom Ataku równy liczbie posiadanych Umiejętności (maks. 3).\n- Jeżeli dana Umiejętność ma 3 lub więcej, Poziom Ataku rośnie dodatkowo o 2.

137. [AI · name] 가시 전투화
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9773].name
   EN: Spiked Combat Boots
   PL: Bojówki z Kolcami

138. [AI · desc] [Combustion] 횟수를 부여하는 기본 공격 스킬의 피해량 +20%, [Combustion] 횟수 부여량 +1. 해당 스킬을 사용하여 [Combustion] 또는 특수 화상을 보유한 적에게 적중 시, [DefenseDown] 1 부여 (인격 별로 턴 당 2회)\n\n모든 기본 공격 스킬이 [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 인격이 턴 시작 시, 생존한 턴만큼 [AttackUp]를 얻음 (등장 턴 제외, 최대 5)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9774].desc
   EN: Base Attack Skills that inflict [Combustion] Count: deal +20% damage and inflict +1 more [Combustion] Count. On Hit with these Skills against enemies with [Combustion] or 'Unique Burn': inflict 1 [DefenseDown] (2 times per turn per Identity)\n\nIdentities whose all Base Attack Skills inflict [Combustion] Potency, Count, or 'Unique Burn': at Turn Start, gain [AttackUp] equal to the number of surviving turns (except for the turn they join the Encounter; max 5)
   PL: Podstawowe Umiejętności ataku nakładające Licznik [Combustion] zadają +20% obrażeń i nakładają +1 Licznika [Combustion]. Gdy ta Umiejętność trafi wroga z [Combustion] lub 'Szczególnym Podpaleniem', nakłada 1 [DefenseDown] (2 razy na turę na Tożsamość)\n\nTożsamości, których wszystkie Podstawowe Umiejętności ataku nakładają Moc [Combustion], Licznik [Combustion] lub 'Szczególne Podpalenie', zyskują na początku tury [AttackUp] równy liczbie przeżytych tur (z pominięciem tury wejścia, maks. 5)

139. [AI · name] 재점화 플러그
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9774].name
   EN: Re-ignition Plug
   PL: Wtyczka Ponownego Zapłonu

140. [AI · desc] [Burst] 위력 또는 [Burst] 횟수를 부여하는 기본 공격 스킬을 사용하여 [Burst] 위력을 15 이하로 보유한 적에게 마지막 코인 적중 시, 대상의 [Burst] 횟수 3 증가 (인격 별로 턴 당 1회).\n\n[Burst] 횟수를 부여하는 기본 공격 스킬의 합 위력 +1, 피해량 +20%.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9775].desc
   EN: On Hit with the final Coin against enemies with 15- [Burst] Potency when using a Base Attack Skill that inflicts [Burst] Potency or Count: inflict +3 [Burst] Count (once per turn per Identity)\n\nBase Attack Skills that inflict [Burst] Count: Clash Power +1, deal +20% damage
   PL: Przy trafieniu ostatnią monetą Podstawowej Umiejętności ataku nakładającej Moc [Burst] lub Licznik [Burst] we wroga z 15 lub mniej Mocy [Burst], zwiększa Licznik [Burst] celu o 3 (1 raz na turę na Tożsamość).\n\nPodstawowe Umiejętności ataku nakładające Licznik [Burst] zyskują Moc Starcia +1 i zadają +20% obrażeń.

141. [AI · name] 강화제 Mk.4
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9775].name
   EN: Enhancer Mk.4
   PL: Wzmacniacz Mk.4

142. [AI · desc] 턴 시작 시, 모든 적(환상체일 경우, 모든 부위)의 [Combustion] 횟수 1~2 증가\n\n[Combustion]을 보유한 적이 아군으로부터 [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬(E.G.O 스킬 포함)로 5회 적중받을 경우, [Combustion]이 1회 발동하고 [Combustion] 횟수 1 감소 (적 별로 턴 당 2회, 환상체일 경우 부위 별로 계산)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9776].desc
   EN: Turn Start: All enemies (for Abnormalities, all Parts) gain +1~2 [Combustion] Count\n\nWhen enemies take 5 hits from ally Attack Skills(including E.G.O Skills) that inflict [Combustion] Potency, Count, or 'Unique Burn': Trigger [Combustion] once, then reduce [Combustion] Count by 1 (2 times per turn per enemy; for Abnormalities, for each Part)
   PL: Na początku tury zwiększa Licznik [Combustion] o 1~2 wszystkich wrogów (w przypadku Anomalii — wszystkich Partii)\n\nGdy wrogowie z [Combustion] zostaną trafieni 5 razy Umiejętnościami ataku sojuszników (łącznie z E.G.O) nakładającymi Moc [Combustion], Licznik [Combustion] lub 'Szczególne Podpalenie', [Combustion] wywołuje się raz, a Licznik [Combustion] maleje o 1 (2 razy na turę na wroga; Anomalie liczone per Partia)

143. [AI · desc] [Burst]을 보유한 적이 아군으로부터 [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬(E.G.O 스킬 포함)로 적중받아 [Burst]이 3회 발동할 때마다 다음 턴에 [AttackDown] 2 얻음 (적 별로 턴 당 3회, 환상체일 경우 부위별로 계산)\n\n[Burst] 횟수를 부여하는 기본 공격 스킬로 적 처치 시, 사망한 대상이 보유한 남은 [Burst] 횟수를 다음 턴에 무작위 적에게 부여 (턴 당 2회).
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9777].desc
   EN: Every time [Burst] activates 3 times on enemies with [Burst] due to getting hit by allies' Attack Skills(including E.G.O Skills) that inflict [Burst] Potency or Count, inflict 2 [AttackDown] on the said enemy next turn (3 times per turn per enemy; for Abnormalities, for each Part)\n\nOn Kill with a Base Attack Skill that inflicts [Burst] Count: inflict the remaining [Burst] Count on the defeated enemy on a random enemy next turn (2 times per turn)
   PL: Za każde 3 wywołania [Burst] na wrogach z [Burst], trafionych Umiejętnościami ataku sojuszników (łącznie z Umiejętnościami E.G.O) nakładającymi Moc [Burst] lub Licznik [Burst], zyskują w następnej turze 2 [AttackDown] (3 razy na turę na wroga, w przypadku Anomalii liczone per Partia)\n\nPrzy zabiciu wroga Podstawową Umiejętnością ataku nakładającą Licznik [Burst], nakłada w następnej turze pozostały Licznik [Burst] zabitego celu na losowego wroga (2 razy na turę).

144. [AI · name] 잔가지
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9777].name
   EN: Twigs
   PL: Gałązki

145. [AI · desc] 림버스 컴퍼니 소속 인격이 사용하는 스킬 2의 공격 레벨 +1, 피해량 +15%, 스킬 3의 공격 레벨 +2, 피해량 +30%\n\n대기 인원에 림버스 컴퍼니 소속 인격이 4명 이상이면, 턴 시작 시 무작위 아군 둘이 [AttackUp] 2를 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9778].desc
   EN: Limbus Company Identities: Skill 2 gains Offense Level +1 and deals +15% damage; Skill 3 gains Offense Level +2 and deals +30% damage\n\nIf there are 4+ Limbus Company Identities among the Backup Units, 2 random allies gain 2 [AttackUp] at Turn Start
   PL: Umiejętność 2 Tożsamości Limbus Company zyskuje Poziom Ataku +1 i zadaje +15% obrażeń; Umiejętność 3 zyskuje Poziom Ataku +2 i zadaje +30% obrażeń\n\nJeżeli w rezerwie jest co najmniej 4 Tożsamości Limbus Company, 2 losowi sojusznicy zyskują 2 [AttackUp] na początku tury

146. [AI · name] 통상 작전용 장비
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9778].name
   EN: Regular Operational Gear
   PL: Sprzęt Operacji Standardowych

147. [AI · desc] 전투 중 아군이 사망하거나 퇴각하면, 다음 턴 시작 시 모든 인격이 [AttackUp] 3을 무작위로 나누어 얻음. (턴 당 2회)\n- 아군이 전투 동안 셋 이상 사망하거나 퇴각하였다면 효과가 강화되어, [AttackUp] 6을 무작위로 나누어 얻음. (턴 당 2회)\n\n턴 시작 시, 정신력이 가장 낮은 아군 셋이 각각 정신력을 15, 10, 5만큼 회복 (중첩되지 않음, 정신력이 낮은 순으로 적용, 패닉 또는 침식 상태일 때는 적용되지 않음)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9779].desc
   EN: During the Encounter, when an ally retreats or is defeated, randomly apply 3 [AttackUp] between all Identities at next Turn Start. (2 times per turn)\n- When 3+ allies retreat or are defeated, randomly apply 6 [AttackUp] between all Identities at next Turn Start instead. (2 times per turn)\n\nTurn Start: 3 allies with the lowest SP heals 15, 10, and 5 SP each (does not stack; the numbers apply in the ascending order; does not activate if the affected units are Panicked or Corroded)
   PL: Gdy podczas walki sojusznik ginie lub się wycofuje, na początku następnej tury wszystkie Tożsamości losowo dzielą między siebie 3 [AttackUp]. (2 razy na turę)\n- Jeżeli w trakcie walki zginęło lub się wycofało co najmniej 3 sojuszników, efekt jest wzmocniony i Tożsamości losowo dzielą 6 [AttackUp]. (2 razy na turę)\n\nNa początku tury trzej sojusznicy z najniższą Poczytalnością odzyskują odpowiednio 15, 10 i 5 Poczytalności (nie kumuluje się; wartości przydzielane od najniższej Poczytalności; nie działa przy Panice lub Korozji E.G.O)

148. [AI · name] 작전 승인 카드
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9779].name
   EN: Operation Authorization Card
   PL: Karta Autoryzacji Operacji

149. [AI · desc] 림버스 컴퍼니 소속 인격이 사용하는 스킬 2의 공격 레벨 +2, 피해량 +20%, 스킬 3의 공격 레벨 +3, 피해량 +40%.\n\n턴 시작 시 사망하였거나 대기 인원에 포함된 림버스 컴퍼니 소속 인격의 수만큼, 무작위 아군이 [AttackUp] 2를 얻음.\n\n전투 중 아군이 사망하거나 퇴각하면, 다음 턴 시작 시 모든 인격이 [AttackUp] 3을 무작위로 나누어 얻음 (균등하게 부여, 턴 당 2회)\n- 아군이 전투 동안 셋 이상 사망하거나 퇴각하였다면, 효과가 강화되어 [AttackUp] 6을 무작위로 나누어 얻음\n- 림버스 컴퍼니 소속 인격이 전투 동안 셋 이상 사망하거나 퇴각하였다면, 효과가 강화되어 [AttackUp] 8을 무작위로 나누어 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9780].desc
   EN: Limbus Company Identities: Skill 2 gains Offense Level +2 and deals +20% damage; Skill 3 gains Offense Level +3 and deals +40% damage\n\nTurn Start: a random ally gains 2 [AttackUp] for every Backup or defeated Limbus Company Identities.\n\nDuring the Encounter, when an ally retreats or is defeated, randomly apply 3 [AttackUp] between all Identities at next Turn Start. (distributed equally, 2 times per turn)\n- When 3+ allies retreat or are defeated, randomly apply 6 [AttackUp] between all Identities at next Turn Start instead. (2 times per turn)\n- When 3+ Limbus Company Identities retreat or are defeated, randomly apply 8 [AttackUp] between all Identities instead.
   PL: Umiejętność 2 Tożsamości Limbus Company zyskuje Poziom Ataku +2 i zadaje +20% obrażeń; Umiejętność 3 zyskuje Poziom Ataku +3 i zadaje +40% obrażeń.\n\nNa początku tury losowy sojusznik zyskuje 2 [AttackUp] za każdą Tożsamość Limbus Company, która zginęła lub jest w rezerwie.\n\nGdy podczas walki sojusznik ginie lub się wycofuje, na początku następnej tury wszystkie Tożsamości losowo dzielą między siebie 3 [AttackUp] (przydzielane równomiernie, 2 razy na turę)\n- Jeżeli w trakcie walki zginęło lub się wycofało co najmniej 3 sojuszników, efekt jest wzmocniony i Tożsamości losowo dzielą 6 [AttackUp]\n- Jeżeli w trakcie walki zginęło lub się wycofało co najmniej 3 Tożsamości Limbus Company, efekt jest wzmocniony i Tożsamości losowo dzielą 8 [AttackUp]

150. [AI · name] 고위험 작전용 장비
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9780].name
   EN: High-risk Operational Gear
   PL: Sprzęt Operacji Ryzykownych

151. [AI · desc] 합 패배 시, [Protection] 1 얻고 정신력 3~6만큼 회복 (인격 별로 턴 당 1회).\n\n합에서 패배한 스킬의 [SuperCoin] 효과(E.G.O 스킬 제외)로 적 공격 시, 더하기 코인 스킬이면 더하기 코인 위력 +(3/코인 수), 피해량 +20% (더하기 코인 위력 증가값 최소 1), 빼기 코인이면, 피해량 +40%.
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9781].desc
   EN: On Clash Lose, gain 1 [Protection] and heal 3~6 SP (once per turn per Identity)\n\nWhen attacking an enemy with the [SuperCoin]'s effect of the Skill(except E.G.O Skills) that lost the Clash: \n- Plus Coin Skills receive Plus Coin Power +(3 / # of Coins) and deal +20% damage (min. Plus Coin Power gain 1)\n- Minus Coin Skills deal +40% damage
   PL: Po przegranej w starciu zyskuje 1 [Protection] i odzyskuje 3~6 Poczytalności (1 raz na turę na Tożsamość).\n\nGdy atakuje wroga efektem [SuperCoin] Umiejętności (poza Umiejętnościami E.G.O), która przegrała starcie: Umiejętności z monetą Plus zyskują Moc Monet Plus +(3/liczba monet) i zadają +20% obrażeń (min. 1 Mocy Monet Plus), a Umiejętności z monetą Minus zadają +40% obrażeń.

152. [AI · name] 원목 술잔
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9781].name
   EN: Hardwood Liquor Cup
   PL: Drewniany Kielich

153. [AI · desc] 턴 시작 시, 흑운회 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n기본 공격 스킬의 [SuperCoin]으로 적중 시 피해량 +(40/코인 수)% (E.G.O 스킬 제외). 흑운회 소속 인격일 경우 효과가 강화되어 피해량 +(80/코인 수)%.\n\n참격 기본 공격 스킬을 보유한 흑운회 소속 인격이 턴 시작 시 [SlashDamageUp] 2 얻음. 턴 종료 시 흑운회 소속 인격이 자신의 잃은 체력 10%당 다음 턴에 [AttackUp] 1, [DefenseUp] 1 얻음 (각각 최대 5).\n\n흑운회 소속 인격 사망 시, 다음 턴에 흑운회 소속 모든 인격이 [AttackDmgUp] 2 얻음 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9785].desc
   EN: Turn Start: activates when there are 3 or more Kurokumo Clan Identities. (only counts Identities on the field)\n\nOn Hit with Base Attack Skill(except E.G.O Skills)'s [SuperCoin]: deal +(40/# of Coins)% damage\nKurokumo Clan Identities: deal +(80/# of Coins)% damage instead\n\nKurokumo Clan Identities with Slash Base Attack Skills: gain 2 [SlashDamageUp] at Turn Start. Kurokumo Clan Identities gain 1 [AttackUp] and 1 [DefenseUp] next turn for every 10% missing HP on self at Turn End. (max 5 each)\n\nWhen a Kurokumo Clan Identity dies, all Kurokumo Clan Identities gain 2 [AttackDmgUp] next turn (once per turn)
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Klanu Kurokumo (liczone na polu).\n\nPrzy trafieniu [SuperCoin]em Podstawowej Umiejętności ataku (poza Umiejętnościami E.G.O) zadaje +(40/liczba monet)% obrażeń. Tożsamości Klanu Kurokumo: efekt jest wzmocniony i zadają +(80/liczba monet)% obrażeń.\n\nTożsamości Klanu Kurokumo z Podstawową Umiejętnością ataku Cięcia zyskują na początku tury 2 [SlashDamageUp]. Na koniec tury Tożsamości Klanu Kurokumo zyskują w następnej turze 1 [AttackUp] i 1 [DefenseUp] za każde 10% brakującego HP (każdy maks. 5).\n\nPrzy śmierci Tożsamości Klanu Kurokumo wszystkie Tożsamości Klanu Kurokumo zyskują w następnej turze 2 [AttackDmgUp] (1 raz na turę).

154. [AI · name] 떼구름
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9785].name
   EN: Swarmcloud
   PL: Rój Chmur

155. [AI · desc] 타격 스킬의 합 위력 +1\n- 중지 소속 인격일 경우 효과를 대신하여, 합 위력 +1, 코인 위력 +1\n- 중지 소속 인격일 경우 메인 대상이 [RetaliationBook]이면 효과를 대신하여, 합 위력 +1, 코인 위력 +1, 피해량 +10%
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9786].desc
   EN: Blunt Skills: Clash Power +1\n- The Middle Identities: gain Clash Power +1 and Coin Power +1 instead\n- The Middle Identities: if the main target has [RetaliationBook], gain Clash Power +1, Coin Power +1, and deal +10% damage instead
   PL: Umiejętności Obuchowe zyskują Moc Starcia +1\n- Tożsamości Środkowego: zamiast tego zyskują Moc Starcia +1 i Moc Monet +1\n- Tożsamości Środkowego: jeżeli główny cel ma [RetaliationBook], zamiast tego zyskują Moc Starcia +1, Moc Monet +1 i zadają +10% obrażeń

156. [AI · name] 강화 문신 - 중지
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9786].name
   EN: Enh. Tattoos - The Middle
   PL: Wzmocnione Tatuaże - Środkowy

157. [AI · desc] 자신의 공격 스킬로 [Burst]을 가진 대상을 처치할 시 (집중 전투의 경우 부위 파괴), 대상의 [Burst] 위력을 나누어 모든 적 (집중 전투일 경우 부위)에게 부여함 (최대 2씩, 소수점 버림)\n\n자신의 공격 스킬로 [BurstAgility]을 가진 대상을 처치할 시 (집중 전투의 경우 부위 파괴), 위 효과를 대신하여 대상의 [Burst] 위력과 횟수를 나누어 모든 적 (집중 전투일 경우 부위)에게 부여함 (최대 2씩, 소수점 버림)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9787].desc
   EN: When defeating a target with [Burst](for Focused Encounters, a Part) with an Attack Skill, inflict the [Burst] Potency on the target between all enemies(for Focused Encounters, all Parts) (max 2 per enemy, rounded down)\n\nWhen defeating a target with [BurstAgility](for Focused Encounters, a Part) with an Attack Skill, inflict the [Burst] Potency and Count on the target between all enemies(for Focused Encounters, all Parts) (max 2 per enemy, rounded down)
   PL: Przy pokonaniu Umiejętnością ataku celu z [Burst] (w potyczkach skupionych — zniszczeniu Partii), dzieli Moc [Burst] celu między wszystkich wrogów (w potyczkach skupionych — wszystkie Partie) (po maks. 2, zaokrąglone w dół)\n\nPrzy pokonaniu Umiejętnością ataku celu z [BurstAgility] (w potyczkach skupionych — zniszczeniu Partii), zamiast tego dzieli Moc [Burst] i Licznik [Burst] celu między wszystkich wrogów (w potyczkach skupionych — wszystkie Partie) (po maks. 2, zaokrąglone w dół)

158. [AI · name] 괴문자 부적
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9787].name
   EN: Strange Glyph Talisman
   PL: Talizman Dziwnych Glifów

159. [AI · desc] 자신의 속도가 대상보다 빠를 때, 스킬로 부여하는 파열 혹은 파열 횟수를 대상에게 (속도 차 / 3)만큼 추가 부여 (최대 3)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9788].desc
   EN: If an ally's Speed is faster than the target's, the ally inflicts (Speed difference / 3) additional [Burst] or [Burst] Count when inflicting them with Skills (max 3)
   PL: Gdy Szybkość jest wyższa niż celu, nakłada dodatkowo (różnica Szybkości/3) Mocy Rozdarcia lub Licznika Rozdarcia na cel Umiejętnościami je nakładającymi (maks. 3)

160. [AI · name] 묘각
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9788].name
   EN: Harestride
   PL: Zajączy Krok

161. [AI · desc] 같은 소속의 인격이 피격 시, 같은 소속의 인원들 타격 피해량 +5% (턴 당 최대 15%)\n\n중지 소속 인격일 경우, 효과를 대신하여 [AttackUp] 1 얻음, 타격 피해량 +10% (턴 당 최대 3, 턴 당 최대 30%)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9789].desc
   EN: When hit, all allies in the same faction deal +5% more Blunt damage (15% per turn)\n\nFor The Middle Identities, gain 1 [AttackUp] and deal +10% more Blunt damage instead (3 per turn, 30% per turn)
   PL: Gdy Tożsamość tej samej frakcji zostanie trafiona, wszyscy z tej samej frakcji zadają +5% obrażeń Uderzenia (do 15% na turę)\n\nTożsamości Środkowego: zamiast tego zyskują 1 [AttackUp] i zadają +10% obrażeń Uderzenia (do 3 na turę, maks. 30%)

162. [AI · desc] [Burst]을 가진 대상과 합을 할 때, (대상의 [Burst] / 20)만큼 합 위력이 증가 (최대 2)\n- [BurstAgility]을 가진 대상과 합을 할 때, 위 효과를 대신하여 (대상의 [Burst] / 15)만큼 합 위력이 증가 (최대 3)\n\n[BurstAgility] 효과로 피해를 줄 때, ([BurstAgility] 피해 / 3)만큼 고정 피해 입힘
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9790].desc
   EN: When clashing against targets with [Burst], gain ([Burst] on the target / 20) Clash Power (max 2)\n- When clashing against targets with [BurstAgility], gain ([Burst] on the target / 15) Clash Power instead (max 3)\n\nWhen dealing damage with [BurstAgility] effect, deal fixed damage by ([BurstAgility] damage / 3)
   PL: Podczas starcia z celem z [Burst], zyskuje Moc Starcia równą (Moc [Burst] celu/20) (maks. 2)\n- Podczas starcia z celem z [BurstAgility], zamiast tego zyskuje Moc Starcia równą (Moc [Burst] celu/15) (maks. 3)\n\nZadając obrażenia efektem [BurstAgility], zadaje obrażenia stałe równe (obrażenia [BurstAgility]/3)

163. [AI · name] 새겨넣어진 괴문자
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9790].name
   EN: Strange Glyph Inscriptions
   PL: Wyryte Dziwne Glify

164. [AI · desc] 턴 종료 시 흑수 - 묘 소속이면, 다음 턴에 [Agility] 2 얻음\n\n자신의 속도가 대상보다 빠르거나 일방 공격을 할 경우, (속도 차 / 3)만큼 참격 피해량 +10% (최대 30%)\n\n자신의 속도가 대상보다 빠르면, (속도 차 / 3)당 받는 피해량 -10% (최대 30%)
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9791].desc
   EN: Turn End: Heishou Pack - Mao Branch Identities gain 2 [Agility] next turn\n\nIf an ally's Speed is faster than the target's, or when activating Unopposed Attacks, deal +10% more Slash damage for every (Speed difference / 3) (max 30%)\n\nIf an ally's Speed is faster than the target's, take -10% damage for every (Speed difference / 3) (max 30%)
   PL: Na koniec tury Tożsamości Sfory Heishou - Odgałęzienie Mao zyskują w następnej turze 2 [Agility]\n\nJeżeli Szybkość jest wyższa niż celu lub podczas ataków nieopartych, zadaje +10% obrażeń Cięcia za każde (różnica Szybkości/3) (maks. 30%)\n\nJeżeli Szybkość jest wyższa niż celu, otrzymuje -10% obrażeń za każde (różnica Szybkości/3) (maks. 30%)

165. [AI · name] 그림자 삿갓
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9791].name
   EN: Shadow Bamboo Hat
   PL: Cienisty Kapelusz Bambusowy

166. [AI · desc] 턴 시작 시, 중지 소속 인격이 2인 이상일 때 발동 (출격 인원을 기준으로 함)\n\n같은 소속의 인격이 피격 시, 같은 소속의 인원들 타격 피해량 +5% (턴 당 최대 15%)\n중지 소속 인격일 경우, 효과를 대신하여 공격 레벨 증가 1 얻음, 타격 피해량 +10% (턴 당 최대 3, 턴 당 최대 30%)\n\n타격 스킬의 기본 위력 +1\n- 중지 소속 인격일 경우 효과를 대신하여, 기본 위력 +1, 코인 위력 +1\n- 중지 소속 인격일 경우 대상이 [RetaliationBook]이면 효과를 대신하여, 기본 위력 +1, 코인 위력 +1, 피해량 +30%\n\n중지 인격의 경우, 전투 동안 속도 최솟값 +1, 속도 최댓값 +1
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9792].desc
   EN: Turn Start: activates when there are 2 or more The Middle Identities (only counts Identities on the field)\n\nWhen hit, all allies in the same faction deal +5% more Blunt damage (15% per turn)\nThe Middle Identities gain 1 [AttackUp] and deal +10% more Blunt damage instead (3 per turn, 30% per turn)\n\nBlunt Skills gain Base Power +1\n- The Middle Identities gain Base Power +1 and Coin Power +1 instead\n- If the target has [RetaliationBook], The Middle Identities gain Base Power +1, Coin Power +1, and deal +30% damage instead\n\nThe Middle Identities gain Min Speed +1 and Max Speed +1 for the Encounter
   PL: Na początku tury uruchamia się, gdy jest co najmniej 2 Tożsamości Środkowego (liczone na polu).\n\nGdy Tożsamość tej samej frakcji zostanie trafiona, wszyscy z tej samej frakcji zadają +5% obrażeń Uderzenia (do 15% na turę)\nTożsamości Środkowego: zamiast tego zyskują Wzrost Poziomu Ataku 1 i zadają +10% obrażeń Uderzenia (do 3 na turę, maks. 30%)\n\nUmiejętności Obuchowe zyskują Moc Bazową +1\n- Tożsamości Środkowego: zamiast tego zyskują Moc Bazową +1 i Moc Monet +1\n- Tożsamości Środkowego: jeżeli cel ma [RetaliationBook], zamiast tego zyskują Moc Bazową +1, Moc Monet +1 i zadają +30% obrażeń\n\nTożsamości Środkowego: podczas walki minimalna Szybkość +1 i Maks. Szybkość +1

167. [AI · name] 영속하는 인연 사슬
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9792].name
   EN: Everlasting Chains of Bond
   PL: Nieskończony Łańcuch Więzi

168. [AI · desc] 턴 시작 시, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n자신의 공격 스킬로 [Burst]을 가진 대상을 처치할 시 (집중 전투의 경우 부위 파괴), 대상의 [Burst] 위력을 나누어 모든 적 (집중 전투일 경우 부위)에게 부여함 (최대 3씩)\n\n자신의 공격 스킬로 [BurstAgility]을 가진 대상을 처치할 시 (집중 전투의 경우 부위 파괴), 위 효과를 대신하여 대상의 [Burst] 위력과 횟수를 나누어 모든 적 (집중 전투일 경우 부위)에게 부여함 (최대 6씩)\n\n[Burst]을 가진 대상과 합을 할 때, (대상의 [Burst] / 20)만큼 합 위력이 증가 (최대 2)\n- [BurstAgility]을 가진 대상과 합을 할 때, 위 효과를 대신하여 (대상의 [Burst] / 10)만큼 코인 위력이 증가 (최대 2)\n\n[BurstAgility] 효과로 피해를 줄 때, ([BurstAgility] 피해 / 2)만큼 고정 피해 입힘
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9793].desc
   EN: Turn Start: This Gift activates for the whole Encounter when there are 5 or more Identities that inflict [Burst] Potency or [Burst] Count (except E.G.O Skills; except Backup Units)\n\nWhen defeating a target with [Burst](for Focused Encounters, a Part) with an Attack Skill, inflict the [Burst] Potency on the target between all enemies(for Focused Encounters, all Parts) (max 3 per enemy)\n\nWhen defeating a target with [BurstAgility](for Focused Encounters, a Part) with an Attack Skill, inflict the [Burst] Potency and Count on the target between all enemies(for Focused Encounters, all Parts) (max 6 per enemy)\n\nWhen clashing against targets with [Burst], gain ([Burst] on the target / 20) Clash Power (max 2)\n- When clashing against targets with [BurstAgility], gain ([Burst] on the target / 10) Coin Power instead (max 2)\n\nWhen dealing damage with [BurstAgility] effect, deal fixed damage by ([BurstAgility] damage / 2)
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Burst] lub Licznik [Burst] (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie)\n\nPrzy pokonaniu Umiejętnością ataku celu z [Burst] (w potyczkach skupionych — zniszczeniu Partii), dzieli Moc [Burst] celu między wszystkich wrogów (w potyczkach skupionych — wszystkie Partie) (po maks. 3)\n\nPrzy pokonaniu Umiejętnością ataku celu z [BurstAgility] (w potyczkach skupionych — zniszczeniu Partii), zamiast tego dzieli Moc [Burst] i Licznik [Burst] celu między wszystkich wrogów (w potyczkach skupionych — wszystkie Partie) (po maks. 6)\n\nPodczas starcia z celem z [Burst], zyskuje Moc Starcia równą (Moc [Burst] celu/20) (maks. 2)\n- Podczas starcia z celem z [BurstAgility], zamiast tego zyskuje Moc Monet równą (Moc [Burst] celu/10) (maks. 2)\n\nZadając obrażenia efektem [BurstAgility], zadaje obrażenia stałe równe (obrażenia [BurstAgility]/2)

169. [AI · name] 이전칠자
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9793].name
   EN: Glyph of Glass Shards
   PL: Glif Szklanych Odłamków

170. [AI · desc] [편성 순서 2, 4번 인격 전용 효과]\n\n체력이 0이 되는 피해를 받으면, 60% 확률로 해당 피해를 받지 않고, 체력을 30 회복함. (전투마다 인격당 1회 발동)\n아래 상황에서는 사망 방지 및 회복 효과가 발동하지 않음\n- 피격 시 스킬 피해량이 자신의 최대 체력을 초과\n- 체력 회복 감소 효과를 보유
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9794].desc
   EN: [Effects apply only to #2, #4 Deployed Identities]\n\nWhen taking lethal damage, 60% chance to not take that damage and heal 30 HP. (once per Identity per Encounter)\nThe above effect does not activate under the following conditions:\n- When the Skill damage taken exceeds the unit's max HP\n- When the unit has the HP Healing Down effect
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #2 i #4]\n\nGdy otrzymuje obrażenia redukujące HP do 0, z 60% szansą nie otrzymuje tych obrażeń i odzyskuje 30 HP. (1 raz na Tożsamość na potyczkę)\nPoniższe sytuacje wyłączają efekt zapobiegania śmierci i odzyskiwania HP:\n- Gdy obrażenia Umiejętności przekraczają Maks. HP jednostki\n- Gdy jednostka ma efekt Spadku Leczenia HP

171. [AI · name] 찰랑이는 연료통
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9794].name
   EN: Swishing Fuel Tank
   PL: Chlupoczący Zbiornik Paliwa

172. [AI · desc] 스테이지 첫 턴 시작 시, 모든 적에게 [Burst] 위력 2, [Burst] 횟수 2 부여.\n\n3턴 동안 턴 종료 시, 모든 적에게 다음 턴에 [Binding] 2 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9403].desc
   EN: First Turn Start of an Encounter: Inflict 2 [Burst] Potency and Count to all enemies.\n\nInflict 2 [Binding] next turn at Turn End to all enemies for 3 turns.
   PL: Na pierwszym początku tury spotkania nakłada 2 Moc [Burst] i 2 Licznika [Burst] na wszystkich wrogów.\n\nPrzez 3 tury na koniec każdej z nich nakłada 2 [Binding] na wszystkich wrogów

173. [AI · name] 흑단 브로치
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9403].name
   EN: Ebony Brooch
   PL: Hebanowa Broszka

174. [AI · desc] 적에게 색욕 또는 탐식 속성 공격 스킬 적중시, 대상에게 [Muckworm] 2 부여 (E.G.O 스킬 제외).\n\n[Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬일 경우에는 효과가 강화되어 [Muckworm] 3 부여.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9404].desc
   EN: On Hit with a Lust or Gluttony Attack Skill(except E.G.O Skills) against an enemy, inflict 2 [Muckworm] on target.\n\nIf the said Skill applies [Laceration] Potency, Count, or 'Unique Bleed', inflict 3 [Muckworm] instead.
   PL: Przy trafieniu wroga Umiejętnością ataku atrybutu Żądzy lub Obżarstwa (poza Umiejętnościami E.G.O), nakłada 2 [Muckworm] na cel.\n\nJeżeli Umiejętność nakłada Moc [Laceration], Licznik [Laceration] lub 'Szczególne Krwawienie', zamiast tego nakłada 3 [Muckworm].

175. [AI · name] 갇힌 구더기
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9404].name
   EN: Contained Maggots
   PL: Uwięzione Czerwie

176. [AI · desc] [편성 3번 인격 전용 효과]\n\n스테이지 시작 시, [Vibration] 횟수 3을 획득.\n\n턴 시작 시, [Protection] 1, [AttackDmgUp] 1, [ResultEnhancement] 1 얻음.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9407].desc
   EN: [Effects apply only to #3 Deployed Identity]\n\nEncounter Start: gain +3 [Vibration] Count.\n\nTurn Start: gain 1 [Protection], 1 [AttackDmgUp], and 1 [ResultEnhancement].
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #3]\n\nNa początku spotkania zyskuje 3 Licznika [Vibration].\n\nNa początku tury zyskuje 1 [Protection], 1 [AttackDmgUp] i 1 [ResultEnhancement].

177. [AI · name] 오더메이드
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9407].name
   EN: Made-to-Order
   PL: Na Zamówienie

178. [AI · desc] [편성 2번 인격 전용 효과]\n\n스테이지 시작 시, [Sinking] 횟수 3을 획득.\n\n턴 시작 시, [Protection] 1, [AttackDmgUp] 1, [ResultEnhancement] 1 얻음.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9408].desc
   EN: [Effects apply only to #2 Deployed Identity]\n\nEncounter Start: gain +3 [Sinking] Count.\n\nTurn Start: gain 1 [Protection], 1 [AttackDmgUp], and 1 [ResultEnhancement].
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #2]\n\nNa początku spotkania zyskuje 3 Licznika [Sinking].\n\nNa początku tury zyskuje 1 [Protection], 1 [AttackDmgUp] i 1 [ResultEnhancement].

179. [AI · name] 귀신 들린 신발
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9408].name
   EN: Haunted Shoes
   PL: Nawiedzone Buty

180. [AI · desc] 턴 시작 시 속도가 제일 낮은 인격 하나에게 효과 적용.\n\n해당 아군이 합에서 승리하거나 적에게 피격 시, 적에게 [Sinking] 위력 3 부여.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9409].desc
   EN: Applies only to 1 Identity with the slowest Speed at Turn Start.\n\nIf the said ally wins a Clash or is hit by an enemy, inflict 3 [Sinking] against the enemy.
   PL: Na początku tury efekt dotyczy jednej Tożsamości z najniższą Szybkością.\n\nGdy ten sojusznik wygra starcie lub zostanie trafiony przez wroga, nakłada 3 Moc [Sinking] na wroga.

181. [AI · name] 얼어붙은 아우성
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9409].name
   EN: Frozen Cries
   PL: Zamrożone Krzyki

182. [AI · desc] 웨이브 첫 턴 시작 시 아군 전체가 [Sinking] 횟수 3을 획득하고 적 전체(환상체일 경우, 모든 부위)에게 [Sinking] 위력 4, [Sinking] 횟수 8 부여.\n\n[Sinking] 상태인 적의 합 위력이 2만큼 감소하고 효과를 받은 대상이 아군 인격에게 합 패배 시 [Sinking] 위력 2, 아군 인격에게 피해를 입힐 경우 [Sinking] 위력 3 부여.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9410].desc
   EN: First Turn Start of a wave: all allies gain +3 [Sinking] Count, and inflict all enemies(or all Abnormality parts) 4 [Sinking] Potency and +8 [Sinking] Count.\n\nEnemies with [Sinking] lose 2 Clash Power; when an allied Identity wins a Clash against an affected enemy, inflict 2 [Sinking] Potency; when an allied Identity is hit by an affected enemy, inflict 3 [Sinking] Potency.
   PL: Na pierwszym początku tury fali wszyscy sojusznicy zyskują 3 Licznika [Sinking], a wszyscy wrogowie (w przypadku Anomalii — wszystkie Partie) otrzymują 4 Moc [Sinking] i 8 Licznika [Sinking].\n\nWrogowie w stanie [Sinking] tracą 2 Moc Starcia; gdy dotknięty tym wrog przegrywa starcie z Tożsamością sojusznika, nakłada 2 Moc [Sinking], a gdy zadaje obrażenia Tożsamości sojusznika, nakłada 3 Moc [Sinking].

183. [AI · name] 서릿발 발자국
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9410].name
   EN: Hoarfrost Footprint
   PL: Ślad Szronu

184. [AI · desc] 아군이 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬로 적과 합하여 승리 시, [NailPersonality] 1 ~ 2 부여.\n\nN사 광신도 소속일 경우, 턴 시작 시 광신 1 얻음.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9413].desc
   EN: When an ally wins a Clash using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', inflict 1~2 [NailPersonality].\n\nIf the said ally is an 'N Corp. Fanatic', gain 1 Fanatic at Turn Start.
   PL: Gdy sojusznik wygra starcie Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub 'Szczególne Krwawienie', nakłada 1~2 [NailPersonality].\n\nTożsamości Fanatyka Korporacji N: na początku tury zyskują 1 Fanatyzmu.

185. [AI · name] 못과 망치의 책
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9413].name
   EN: Nagel und Hammer Scriptures
   PL: Pisma Gwóźdź i Młot

186. [AI · desc] 분노 또는 색욕 속성 공격 스킬을 보유한 모든 인격에게 효과 적용.\n\n턴 종료 시 이번 턴에 공격 스킬로 적에게 피해를 받지 않았다면, 다음 턴에 [Agility] 2, [Endurance] 2 얻음.\n\n턴 종료 시 이번 턴에 공격 스킬로 적에게 피해를 받았다면, 다음 턴에 [Binding] 2 얻고 합 위력 + 2.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9414].desc
   EN: Effects apply to all Identities with Wrath or Lust Attack Skills.\n\nTurn End: if this unit did not take any damage from enemy Attack Skills this turn, gain 2 [Agility] and 2 [Endurance].\n\nTurn End: if this unit did take damage from enemy Attack Skills this turn, gain 2 [Binding] and Clash Power +2 next turn.
   PL: Efekt dotyczy Tożsamości z Umiejętnościami ataku atrybutu Gniewu lub Żądzy.\n\nNa koniec tury, jeżeli jednostka nie otrzymała w tej turze obrażeń od Umiejętności ataku wroga, zyskuje w następnej turze 2 [Agility] i 2 [Endurance].\n\nNa koniec tury, jeżeli jednostka otrzymała w tej turze obrażenia od Umiejętności ataku wroga, zyskuje w następnej turze 2 [Binding] i Moc Starcia +2.

187. [AI · name] 핏빛 갈기
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9414].name
   EN: Blood-red Mane
   PL: Krwistoczerwona Grzywa

188. [AI · desc] 아군이 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬로 [Laceration] 상태인 적을 공격할 경우, 대상에게 입히는 피해량 +15%.\n\n적의 체력이 최대 체력의 33% 이하인 경우, 효과가 강화되어 입히는 피해량 +25%.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9415].desc
   EN: When an ally attacks an enemy that has [Laceration] with a Skill that inflicts [Laceration] Potency, Count or 'Unique Bleed', deal +15% damage against the target.\n\nIf the target has 33%- HP, inflict +25% damage against the target instead.
   PL: Gdy sojusznik atakuje Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub 'Szczególne Krwawienie' wroga w stanie [Laceration], zadaje +15% obrażeń celowi.\n\nJeżeli HP wroga wynosi 33% lub mniej, efekt jest wzmocniony i zadaje +25% obrażeń celowi.

189. [AI · name] 불결함
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9415].name
   EN: Squalidity
   PL: Plugawość

190. [AI · desc] 아군이 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬로 적과 합하여 승리 시, [NailPersonality] 2 ~ 3 부여.\n\nN사 광신도 소속 인격이 적을 공격할 때 피해량 +25%, 턴 시작 시 광신 1 얻음. 해당 소속 인격의 정신력이 최대이거나 이전 턴에 색욕 공명을 3 이상 했으면, 해당 인격이 [AttackDmgUp] 3을 추가로 얻음.\n\nN사 광신도 소속 인격의 최종 위력 +2, 더하기 코인 위력 +1, 빼기 코인 위력 -1, 공격 스킬의 [NailPersonality] 부여량 +1.\n\nN사 광신도 소속 인격이 <기계 융화 생명체>인 적에게 가하는 기본 스킬 피해량 +50%
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9416].desc
   EN: If the ally wins a Clash using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', inflict 2~3 [NailPersonality].\n\n'N Corp. Fanatic' Identities deal +25% damage against enemies and gain 1 Fanatic at Turn Start. If the said ally's SP is maxed, or if a 3+ Lust Reson. was formed last turn, the said ally additionally gains 3 [AttackDmgUp].\n\n'N Corp. Fanatic' Identities gain Final Power +2, Plus Coin Power +1, Minus Coin Power -1, and their Attack Skills inflict +1 more [NailPersonality].\n\n'N Corp. Fanatic' Identities deal +50% damage against <Mechanical Amalgam> enemies with Base Skills
   PL: Gdy sojusznik wygra starcie Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub 'Szczególne Krwawienie', nakłada 2~3 [NailPersonality].\n\nTożsamości Fanatyka Korporacji N: zadają +25% obrażeń wrogom i zyskują na początku tury 1 Fanatyzmu. Jeżeli Poczytalność tej Tożsamości jest maksymalna lub w poprzedniej turze osiągnięto Rezonans Żądzy 3+, ta Tożsamość dodatkowo zyskuje 3 [AttackDmgUp].\n\nTożsamości Fanatyka Korporacji N: zyskują Moc Końcową +2, Moc Monet Plus +1, Moc Monet Minus -1, a Umiejętności ataku nakładają +1 [NailPersonality].\n\nTożsamości Fanatyka Korporacji N: zadają +50% obrażeń Podstawowymi Umiejętnościami wrogom <Mechaniczny Amalgamat>

191. [AI · name] 완전함
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9416].name
   EN: Wholeness
   PL: Pełnia

192. [AI · desc] 이번 전투 동안 스킬 1, 스킬 2, 스킬 3을 전부 한 번씩 사용할 때마다 다음 턴에 효과 발동.\n\n턴 시작 시, [Agility] 1, [SkillPowerUp] 1 얻음 (최대 3회까지 누적).
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9419].desc
   EN: For this Encounter, the following effect activates every time Skill 1, Skill 2, and Skill 3 are all used at least once.\n\nTurn Start: gain 1 [Agility] and 1 [SkillPowerUp]. (can stack up to 3 times)
   PL: Podczas tej potyczki efekt uruchamia się w następnej turze za każdym razem, gdy użyto zarówno Umiejętności 1, Umiejętności 2 i Umiejętności 3.\n\nNa początku tury zyskuje 1 [Agility] i 1 [SkillPowerUp] (kumuluje się do 3 razy).

193. [AI · name] 생강꽃 가지
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9419].name
   EN: Spicebush Branch
   PL: Gałązka Krzewu Pieprzowego

194. [AI · desc] 턴 시작 시 자신과 동일한 소속 인격이 존재할 경우, 자신을 제외한 동일한 소속 인격 수만큼 [AttackUp]를 얻음 (최대 4).\n\n기술해방연합 소속의 인격의 합 위력 +1.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9420].desc
   EN: Turn Start: units accompanied by other Identities from the same faction as themselves gain [AttackUp] equal to the number of other Identities from the same faction. (max 4)\n\nIdentities from Technology Liberation Alliance gain Clash Power +1.
   PL: Na początku tury, jeżeli istnieją inne Tożsamości tej samej frakcji, zyskuje [AttackUp] równy liczbie pozostałych Tożsamości tej samej frakcji (maks. 4).\n\nTożsamości Sojuszu Wyzwolenia Technologii zyskują Moc Starcia +1.

195. [AI · name] 만화경
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9420].name
   EN: Kaleidoscope
   PL: Kalejdoskop

196. [AI · desc] 아군이 자신보다 속도가 높은 적과 합을 진행할 때, 합 위력 +1.\n\n아군이 자신보다 속도가 높은 적과 합을 진행하여 합 승리 시, 다음 턴에 [AttackUp] 2 얻음 (최대 4).
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9423].desc
   EN: When an ally Clashes against an enemy with a faster Speed, gain Clash Power +1.\n\nWhen an ally wins a Clash against an enemy with a faster Speed, gain 2 [AttackUp] next turn (max 4.)
   PL: Gdy sojusznik prowadzi starcie z wrogiem szybszym niż on, zyskuje Moc Starcia +1.\n\nGdy sojusznik wygra starcie z wrogiem szybszym niż on, zyskuje w następnej turze 2 [AttackUp] (maks. 4).

197. [AI · name] 깨진 안경
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9423].name
   EN: Broken Glasses
   PL: Zbite Okulary

198. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 사용하여 합 승리 시, 대상 적에게 [Burst] 위력 5, [Burst] 횟수 3 부여 (인격 별로 턴 당 1회).\n\n자신보다 속도가 낮은 적과 합을 진행할 때, 최종 위력 +1, 피해량 +25%.\n\n[AttackUp] 버프를 보유한 적과 합하여 승리 시, 다음 턴 동안 자신은 [AttackUp] 3을 얻고 합에서 패배한 적에게는 [AttackDown] 3 부여 (인격별 턴당 최대 3회)
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9424].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nWhen winning a Clash with an Attack Skill that inflicts [Burst] Potency or Count, inflict 5 [Burst] Potency and +3 [Burst] Count against the target (once per turn per Identity)\n\nWhen Clashing against an enemy with a slower Speed, gain Final Power +1 and deal +25% damage.\n\nWhen winning a Clash against an enemy with [AttackUp] buff, gain 3 [AttackUp] for the next turn, and inflict 3 [AttackDown] on the enemy that lost the Clash (3 times per turn per Identity)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #1 i #2]\n\nGdy wygra starcie Umiejętnością ataku nakładającą Moc [Burst] lub Licznik [Burst], nakłada 5 Moc [Burst] i 3 Licznika [Burst] na wroga (1 raz na turę na Tożsamość).\n\nGdy prowadzi starcie z wrogiem wolniejszym od siebie, zyskuje Moc Końcową +1 i zadaje +25% obrażeń.\n\nGdy wygra starcie z wrogiem mającym buff [AttackUp], zyskuje 3 [AttackUp] na następną turę, a wrogowi, który przegrał starcie, nakłada 3 [AttackDown] (do 3 razy na turę na Tożsamość)

199. [AI · name] 부치지 못한 편지
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9424].name
   EN: Unmailed Letter
   PL: Niewysłany List

200. [AI · desc] 턴 종료 시 [Breath] 위력과 [Breath] 횟수의 합이 가장 높은 아군 하나에게 다음 턴에 [Agility] 2, [AttackUp] 2, [AttackDmgUp] 2 부여.\n\n피쿼드호 소속 인격의 최대 속도값 +1.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9429].desc
   EN: Turn End: apply 2 [Agility], 2 [AttackUp] and 2 [AttackDmgUp] next turn to the ally with the highest sum of [Breath] Potency and Count.\n\nThe Pequod Identities gain Max Speed +1.
   PL: Na koniec tury nakłada w następnej turze 2 [Agility], 2 [AttackUp] i 2 [AttackDmgUp] na sojusznika z najwyższą sumą Mocy [Breath] i Licznika [Breath].\n\nTożsamości Pequodu zyskują Maks. Szybkość +1.

201. [AI · name] 작살 의족
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9429].name
   EN: Harpoon Prosthetic Leg
   PL: Harpunowa Proteza Nogi

202. [AI · desc] 웨이브 첫 턴 시작 시, 모든 아군이 [Breath] 5 얻고 [Breath] 횟수 5 증가.\n\n턴 종료 시 [Breath] 위력과 [Breath] 횟수의 합이 가장 높은 아군 하나에게 다음 턴에 [Agility] 2, [AttackUp] 3, [AttackDmgUp] 3 부여.\n\n피쿼드호 소속 인격의 스킬 위력 +2, 최대 속도값 +2.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9430].desc
   EN: First Turn Start of a wave: all allies gain 5 [Breath] and +5 [Breath] Count.\n\nTurn End: 1 ally with the highest sum of [Breath] Potency and Count gains 2 [Agility], 3 [AttackUp], and 3 [AttackDmgUp] next turn.\n\nThe Pequod Identities gain Skill Power +2 and Max Speed +2.
   PL: Na pierwszym początku tury fali wszyscy sojusznicy zyskują 5 [Breath] i +5 Licznika [Breath].\n\nNa koniec tury 1 sojusznik z najwyższą sumą Mocy [Breath] i Licznika [Breath] zyskuje w następnej turze 2 [Agility], 3 [AttackUp] i 3 [AttackDmgUp].\n\nTożsamości Pequodu zyskują Moc Umiejętności +2 i Maks. Szybkość +2.

203. [AI · name] 앞을 비추는 가스등
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9430].name
   EN: Guiding Gas Lamp
   PL: Lampa Gazowa Wskazująca Drogę

204. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 낮은 적 하나(환상체일 경우, 무작위 부위 하나)를 선택하여 다음 턴부터 5턴 동안 [Binding] 5를 부여.\n\n합 승리 시 대상보다 속도가 높을 경우, 대상과의 속도 차이만큼 정신력을 회복하고 그 수치의 절반만큼 공격 레벨이 증가 (해당 스킬에만 적용되며, 공격 레벨 증가량 최대 3).
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9433].desc
   EN: First Turn Start of a wave: select 1 enemy with the slowest Speed(or a random Abnormality part), and inflict 5 [Binding] for 5 turns starting next turn.\n\nClash Win: If this unit's Speed is faster than the target's, heal SP equal to the Speed difference, and gain 'Offense Level' equal to the half of that Speed difference. (only applies to the Skill used to win the Clash. Max 'Offense Level' gain: 3)
   PL: Na pierwszym początku tury fali wybiera 1 wroga z najniższą Szybkością (w przypadku Anomalii — jedną losową Partię) i nakłada na niego 5 [Binding] przez 5 tur od następnej tury.\n\nPrzy wygranej w starciu, jeżeli Szybkość jest wyższa niż celu, odzyskuje Poczytalność równą różnicy Szybkości i zyskuje Poziom Ataku równy połowie tej różnicy (dotyczy tylko tej Umiejętności, Wzrost Poziomu Ataku maks. 3).

205. [AI · name] 치프 버틀러의 비급서
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9433].name
   EN: Chief Butler's Secret Arts
   PL: Sekrety Kwatermistrza

206. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 낮은 적 둘(환상체일 경우 무작위 부위 둘, 적이 단일 대상일 경우 효과가 중첩되지 않음)를 선택하여 다음 턴부터 턴 시작 시 [Binding] 5, [DefenseDown] 3을 부여.\n\n적이 흐트러짐에서 풀려날 때, 보유한 흐트러짐 구간이 없다면 대상의 현재 체력 기준 66%에 새로운 흐트러짐 구간 추가 (전투 당 3회).아군이 [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 공격 스킬(본인 또는 아군을 대상으로 하는 경우 포함)로 적을 흐트러뜨릴 경우 (E.G.O 스킬 제외), 다음 턴에 대상이 보유한 [Vibration] 위력의 절반만큼 다른 무작위 적들(환상체일 경우, 부위)에게 [Vibration] 위력을 나누어 부여하고 흐트러진 대상은 보유한 [Vibration] 위력이 2배로 증가.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9434].desc
   EN: First Turn Start of a wave: select 2 enemies with the slowest Speed(or 2 random Abnormality parts. The effect does not stack if the enemy is singular) and inflict 5 [Binding] and 3 [DefenseDown] at Turn Start starting next turn.\n\nWhen the enemy recovers from Stagger, and if they don't have any remaining Stagger Thresholds, create a new Stagger Threshold at 66% mark of the target's current HP (3 times per Encounter). If an ally Staggers an enemy with an Attack Skill(except E.G.O Skills) that applies [Vibration] Potency or [Vibration] Count(including on self or on ally), randomly inflict [Vibration] Potency equal to half of the [Vibration] Potency on target between other enemies(or other Abnormality parts), and increase [Vibration] Potency on the Staggered target by x2.
   PL: Na pierwszym początku tury fali wybiera 2 wrogów z najniższą Szybkością (w przypadku Anomalii — dwie losowe Partie; nie kumuluje się dla wrogów z jedną Partią) i od następnej tury nakłada na nich na początku tury 5 [Binding] i 3 [DefenseDown].\n\nGdy wróg dochodzi do siebie z Oszołomienia i nie ma już innych progów, dodaje nowy Próg Oszołomienia przy 66% bieżącego HP celu (3 razy na potyczkę). Gdy sojusznik oszołomi wroga Umiejętnością ataku nakładającą Moc [Vibration] lub Licznik [Vibration] (łącznie z celami skierowanymi na siebie lub sojuszników) (poza Umiejętnościami E.G.O), nakłada w następnej turze połowę Mocy [Vibration] celu, dzieląc ją między innych losowych wrogów (w przypadku Anomalii — Partie), a Moc [Vibration] oszołomionego celu rośnie 2 razy.

207. [AI · name] 손거울
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9434].name
   EN: Handheld Mirror
   PL: Lusterko Kieszonkowe

208. [AI · desc] [편성 6번 인격 전용 효과]\n턴 종료 시, 현재 체력이 최대 체력의 40% 미만이면, 다음 턴에 [Enhancement] 1 얻음\n\n턴 종료 시, 아군 중 흐트러진 대상이 있다면, 다음 턴에 [Aggro] 6 증가. [DefenseUp] 4 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19427].desc
   EN: [Effects apply only to #6 Deployed Identity]\nTurn End: at less than 40% HP, gain 1 [Enhancement] next turn\n\nTurn End: if there is a Staggered ally, gain +6 [Aggro] next turn and gain 4 [DefenseUp] next turn
   PL: [Efekt wyłącznie na Przydziale #6]\nNa koniec tury, jeżeli HP jest poniżej 40% Maks. HP, zyskuje w następnej turze 1 [Enhancement]\n\nNa koniec tury przy oszołomionym sojuszniku zyskuje w następnej turze [Aggro] +6 i 4 [DefenseUp]

209. [AI · name] 마을을 지킬 작살+
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19427].name
   EN: Town-protecting Harpoon+
   PL: Harpun Chroniący Miasto+

210. [AI · desc] [편성  5번, 6번 인격 전용 효과]\n\n자신의 체력이 <style="upgradeHighlight">65%</style> 이하가 되면, 합 승리 시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음 (캐릭터당 턴 당 2회)\n\n자신의 체력이 <style="upgradeHighlight">40%</style> 이하가 되면, 효과를 대신하여 스킬 사용시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음 (캐릭터당 턴 당 2회)\n\n<style="upgradeHighlight">5합 이상의 합에서 승리한 경우, 합에서 승리한 스킬로 가하는 피해량 +(합 횟수 X2)% (최대 20%)</style>
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19431].desc
   EN: [Effects apply only to #5 and #6 Deployed Identities]\n\nAt <style="upgradeHighlight">65%-</style> HP, gain 1 [AttackUp] and 1 [TakeHpHealIncrease] on Clash Win (2 times per turn for each character)\n\nAt <style="upgradeHighlight">40%-</style> HP, gain 1 [AttackUp] and 1 [TakeHpHealIncrease] on Skill Use instead (2 times per turn for each character)\n\n<style="upgradeHighlight">When winning a Clash after 5+ Clashes, the Skill that won the Clash deals +(# of Clashes x 2)% damage (max 20%)</style>
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5 i #6]\n\nGdy HP spadnie do <style="upgradeHighlight">65%</style> lub mniej, przy wygranej w starciu zyskuje 1 [AttackUp] i 1 [TakeHpHealIncrease] (2 razy na turę na postać)\n\nGdy HP spadnie do <style="upgradeHighlight">40%</style> lub mniej, zamiast tego zyskuje 1 [AttackUp] i 1 [TakeHpHealIncrease] przy użyciu Umiejętności (2 razy na turę na postać)\n\n<style="upgradeHighlight">Przy wygranej w starciu po co najmniej 5 starciach Umiejętność, która wygrała, zadaje +(liczba Starcí x 2)% obrażeń (maks. 20%)</style>

211. [AI · name] 부서진 바이올린+
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19431].name
   EN: Broken Violin+
   PL: Zniszczone Skrzypce+

212. [AI · desc] 턴 시작 시, 이전 턴에 흐트러짐 상태에서 회복한 적에게 [Binding] <style="upgradeHighlight">2</style> 부여\n\n체력 비율이 가장 높은 아군이 공격 적중 시, 대상이 흐트러짐 상태라면, 흐트러짐 단계에 따라 피해량 +<style="upgradeHighlight">10%</style>
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19435].desc
   EN: Turn Start: inflict <style="upgradeHighlight">2</style> [Binding] against the enemy who recovered from Stagger last turn\n\nOn Hit from an ally with the highest HP percentage: if the target is Staggered, deal +<style="upgradeHighlight">10%</style> damage for every Stagger Level.
   PL: Na początku tury nakłada <style="upgradeHighlight">2</style> [Binding] na wroga, który doszedł do siebie z Oszołomienia w poprzedniej turze\n\nGdy sojusznik z najwyższym procentem HP trafi atakiem, a cel jest oszołomiony, zadaje +<style="upgradeHighlight">10%</style> obrażeń za każdy poziom Oszołomienia.

213. [AI · name] 버틀러식 포박술+
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19435].name
   EN: Butler Style Binding Arts+
   PL: Sztuka Wiązania Kamerdynera+

214. [AI · desc] 혈귀인 모든 아군의 기본 스킬 코인 위력 +1\n\n적이 증원되는 전투에서 새로운 적이 등장하면, 전투 시작 시 해당 적에게 [Laceration] <style="upgradeHighlight">5</style>, [Laceration] 횟수 3 부여.\n\n아군에 <혈귀>가 있다면, 적이 증원될 때 모든 적의 [Laceration]을 1회 발동시키고, 모든 적의 [Laceration] 횟수 1 감소
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19440].desc
   EN: Base Skills of all Bloodfiend allies gain Coin Power +1\n\nIn Encounters where backup enemies appear: When new enemies enter the battle, inflict <style="upgradeHighlight">5</style> [Laceration] and +3 [Laceration] Count against them.\n\nIf there is a <Bloodfiend> among allies: When new enemies enter the battle, activate [Laceration] on all enemies and reduce their [Laceration] Count by 1
   PL: Podstawowe Umiejętności wszystkich sojuszników Krwiożerców zyskują Moc Monet +1\n\nW potyczkach, w których wrogowie mają posiłki: gdy pojawi się nowy wróg, nakłada na niego na początku walki <style="upgradeHighlight">5</style> [Laceration] i 3 Licznika [Laceration].\n\nJeżeli wśród sojuszników jest <Krwiożerca>: gdy pojawia się nowy wróg, wywołuje [Laceration] na wszystkich wrogach raz i zmniejsza Licznik [Laceration] wszystkich wrogów o 1

215. [AI · name] 퍼레이드의 가면+
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19440].name
   EN: Mask of the Parade+
   PL: Maska Parady+

216. [AI · desc] [편성 6번 인격 전용 효과]\n턴 종료 시, 현재 체력이 최대 체력의 50% 미만이면, 다음 턴에 [Enhancement] 1 얻음\n\n턴 종료 시, 아군 중 흐트러진 대상이 있다면, 다음 턴에 [Aggro] 6 증가. [DefenseUp] 4 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=29427].desc
   EN: [Effects apply only to #6 Deployed Identity]\nTurn End: at less than 50% HP, gain 1 [Enhancement] next turn\n\nTurn End: if there is a Staggered ally, gain +6 [Aggro] next turn and gain 4 [DefenseUp] next turn
   PL: [Efekt wyłącznie na Przydziale #6]\nNa koniec tury, jeżeli HP jest poniżej 50% Maks. HP, zyskuje w następnej turze 1 [Enhancement]\n\nNa koniec tury przy oszołomionym sojuszniku zyskuje w następnej turze [Aggro] +6 i 4 [DefenseUp]

217. [AI · name] 마을을 지킬 작살++
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=29427].name
   EN: Town-protecting Harpoon++
   PL: Harpun Chroniący Miasto++

218. [AI · desc] [편성 5번, 6번 인격 전용 효과]\n\n자신의 체력이 65% 이하가 되면, 합 승리 시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음 (캐릭터당 턴 당 2회)\n\n자신의 체력이 40% 이하가 되면, 효과를 대신하여 스킬 사용시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음 (캐릭터당 턴 당 2회)\n\n5합 이상의 합에서 승리한 경우, 합에서 승리한 스킬로 가하는 피해량 <style="upgradeHighlight">+(합 횟수 X3)% (최대 30%)</style>
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=29431].desc
   EN: [Effects apply only to #5 and #6 Deployed Identities]\n\nAt 65%- HP, gain 1 [AttackUp] and 1 [TakeHpHealIncrease] on Clash Win (2 times per turn for each character)\n\nAt 40%- HP, gain 1 [AttackUp] and 1 [TakeHpHealIncrease] on Skill Use instead (2 times per turn for each character)\n\nWhen winning a Clash after 5+ Clashes, the Skill that won the Clash deals <style="upgradeHighlight">+(# of Clashes x 3)% damage (max 30%)</style>
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5 i #6]\n\nGdy HP spadnie do 65% lub mniej, przy wygranej w starciu zyskuje 1 [AttackUp] i 1 [TakeHpHealIncrease] (2 razy na turę na postać)\n\nGdy HP spadnie do 40% lub mniej, zamiast tego zyskuje 1 [AttackUp] i 1 [TakeHpHealIncrease] przy użyciu Umiejętności (2 razy na turę na postać)\n\nPrzy wygranej w starciu po co najmniej 5 starciach Umiejętność, która wygrała, zadaje <style="upgradeHighlight">+(liczba Starcí x 3)% obrażeń (maks. 30%)</style>

219. [AI · name] 부서진 바이올린++
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=29431].name
   EN: Broken Violin++
   PL: Zniszczone Skrzypce++

220. [AI · desc] 턴 시작 시, 이전 턴에 흐트러짐 상태에서 회복한 적에게 [Binding] <style="upgradeHighlight">3</style> 부여\n\n체력 비율이 가장 높은 아군이 공격 적중 시, 대상이 흐트러짐 상태라면, 흐트러짐 단계에 따라 피해량 +<style="upgradeHighlight">12.5%</style>
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=29435].desc
   EN: Turn Start: inflict <style="upgradeHighlight">3</style> [Binding] against the enemy who recovered from Stagger last turn\n\nOn Hit from an ally with the highest HP percentage: if the target is Staggered, deal +<style="upgradeHighlight">12.5%</style> damage for every Stagger Level.
   PL: Na początku tury nakłada <style="upgradeHighlight">3</style> [Binding] na wroga, który doszedł do siebie z Oszołomienia w poprzedniej turze\n\nGdy sojusznik z najwyższym procentem HP trafi atakiem, a cel jest oszołomiony, zadaje +<style="upgradeHighlight">12.5%</style> obrażeń za każdy poziom Oszołomienia.

221. [AI · name] 버틀러식 포박술++
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=29435].name
   EN: Butler Style Binding Arts++
   PL: Sztuka Wiązania Kamerdynera++

222. [AI · desc] [편성 6번 인격 전용 효과]\n턴 종료 시, 현재 체력이 최대 체력의 30% 미만이면, 다음 턴에 [Enhancement] 1 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9427].desc
   EN: [Effects apply only to #6 Deployed Identity]\n\nTurn End: At less than 30% HP, gain 1 [Enhancement] next turn
   PL: [Efekt wyłącznie na Przydziale #6]\nNa koniec tury, jeżeli HP jest poniżej 30% Maks. HP, zyskuje w następnej turze 1 [Enhancement]

223. [AI · name] 마을을 지킬 작살
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9427].name
   EN: Town-protecting Harpoon
   PL: Harpun Chroniący Miasto

224. [AI · desc] [Laceration] 또는 특수 출혈이 부여된 적에게 공격 스킬 적중 시 [Breath] 1을 얻음 (인격별 턴당 3회 발동)\n\n스킬 적중 시 크리티컬이 발생했다면, 50% 확률로 다음 턴에 [PenetrateResultUp] 1 얻음 (인격별 턴당 2회 발동, E.G.O 스킬 포함, 반격 포함)\n\n기본 스킬로 크리티컬 앞면 적중 시 해당 코인으로 부여하는 부정적인 효과의 수치가 1 증가함 (인격별 턴당 1회 발동, E.G.O 스킬 제외, 반격 포함)
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9428].desc
   EN: On Hit against enemies with [Laceration] or 'Unique Bleed' with an Attack Skill: Gain 1 [Breath] (3 times per turn per Identity)\n\nOn Crit: 50% chance to gain 1 [PenetrateResultUp] next turn (2 times per turn per Identity; including E.G.O Skills and Counter Skills)\n\nOn Crit Heads Hit with a Base Skill: Inflict +1 more of the negative effect with that Coin (once per turn per Identity; including Counter Skills and excluding E.G.O Skills)
   PL: Przy trafieniu Umiejętnością ataku wroga z [Laceration] lub 'Szczególnym Krwawieniem' zyskuje 1 [Breath] (3 razy na turę na Tożsamość)\n\nPrzy Krytyce przy trafieniu Umiejętnością, z 50% szansą zyskuje w następnej turze 1 [PenetrateResultUp] (2 razy na turę na Tożsamość, łącznie z Umiejętnościami E.G.O i Kontrami)\n\nPrzy trafieniu awersem Krytyką Podstawową Umiejętnością, wartość negatywnego efektu nakładanego tą monetą rośnie o 1 (1 raz na turę na Tożsamość, łącznie z Kontrami, poza Umiejętnościami E.G.O)

225. [AI · name] 고래의 심장
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9428].name
   EN: Cetacean Heart
   PL: Serce Wieloryba

226. [AI · desc] [편성  5번, 6번 인격 전용 효과]\n\n자신의 체력이 45% 이하가 되면, 합 승리 시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음 (캐릭터당 턴 당 2회)\n\n자신의 체력이 20% 이하가 되면, 효과를 대신하여 스킬 사용시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음 (캐릭터당 턴 당 2회)
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9431].desc
   EN: [Effects apply only to #5 and #6 Deployed Identities]\n\nAt 45%- HP, gain 1 [AttackUp] and 1 [TakeHpHealIncrease] on Clash Win (2 times per turn for each character)\n\nAt 20%- HP, gain 1 [AttackUp] and 1 [TakeHpHealIncrease] on Skill Use instead (2 times per turn for each character)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5 i #6]\n\nGdy HP spadnie do 45% lub mniej, przy wygranej w starciu zyskuje 1 [AttackUp] i 1 [TakeHpHealIncrease] (2 razy na turę na postać)\n\nGdy HP spadnie do 20% lub mniej, zamiast tego zyskuje 1 [AttackUp] i 1 [TakeHpHealIncrease] przy użyciu Umiejętności (2 razy na turę na postać)

227. [AI · name] 부서진 바이올린
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9431].name
   EN: Broken Violin
   PL: Zniszczone Skrzypce

228. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태가 해제되고, 다음 턴 시작 시 모든 적에게 [Sinking] 위력 4, [Sinking] 횟수 4 부여 (전투당 1회 발동, 강제 흐트러짐 제외, 집중 전투에서는 부위로 판정)\n- 편성된 인격 중 워더링하이츠 소속과 에드가 가문 소속 인격의 합 2명당 전투당 발동 횟수가 1씩 증가 (최대 전투당 4회까지 발동 가능, 대기인원 포함)\n\n적 처치 시 [Sinking] 횟수가 가장 낮은 적 1명의 [Sinking] 횟수 2 증가 (턴당 3회 발동, 집중 전투에서는 부위로 판정)
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9432].desc
   EN: Turn End: when Staggered, recover from Stagger; then, at the next Turn Start, inflict 4 [Sinking] Potency and 4 [Sinking] Count to all enemies (once per Encounter; in Focused Encounters, on all Parts)\n- The above effect activates ((deployed "Wuthering Heights" Identities + deployed "Edgar Family" Identities) / 2) more times per Encounter (max 4 times per Encounter; including Backup Units)\n\nOn Kill, 1 enemy that has the least [Sinking] Count gains +2 [Sinking] Count (3 times per turn; in Focused Encounters, the Part)
   PL: Na koniec tury, gdy oszołomi, dochodzi do siebie z Oszołomienia, a na początku następnej tury nakłada 4 Moc [Sinking] i 4 Licznika [Sinking] na wszystkich wrogów (1 raz na potyczkę, poza wymuszonym Oszołomieniem, w potyczkach skupionych liczone per Partia)\n- Liczba aktywacji na potyczkę rośnie o 1 za każdą parę Tożsamości Wuthering Heights i Rodziny Edgar w składzie (maks. 4 na potyczkę, łącznie z rezerwą)\n\nPrzy zabiciu wroga zwiększa Licznik [Sinking] o 2 wroga z najmniejszym Licznikiem [Sinking] (3 razy na turę, w potyczkach skupionych liczone per Partia)

229. [AI · name] 모형 저택 오르골
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9432].name
   EN: Manor-shaped Music Box
   PL: Organka w Kształcie Rezydencji

230. [AI · desc] 턴 시작 시, 이전 턴에 흐트러짐 상태에서 회복한 적에게 [Binding] 1 부여\n\n체력 비율이 가장 높은 아군이 공격 적중 시, 대상이 흐트러짐 상태라면, 흐트러짐 단계에 따라 피해량 +7.5%
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9435].desc
   EN: Turn Start: inflict 1 [Binding] against the enemy who recovered from Stagger last turn\n\nOn Hit from an ally with the highest HP percentage: if the target is Staggered, deal +7.5% damage for every Stagger Level.
   PL: Na początku tury nakłada 1 [Binding] na wroga, który doszedł do siebie z Oszołomienia w poprzedniej turze\n\nGdy sojusznik z najwyższym procentem HP trafi atakiem, a cel jest oszołomiony, zadaje +7.5% obrażeń za każdy poziom Oszołomienia.

231. [AI · name] 버틀러식 포박술
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9435].name
   EN: Butler Style Binding Arts
   PL: Sztuka Wiązania Kamerdynera

232. [AI · desc] 정신력을 보유한 적에게 공격 적중시, 대상의 정신력이 -45이면, 대상의 [Sinking] 위력만큼 우울 피해를 입힘\n\n집중 전투에서 [Sinking] 위력과 [Sinking] 횟수의 합이 10 이상인 적에게 공격 적중시,\n대상의 ([Sinking] 위력 / 2)만큼 우울 피해를 입힘 (스킬당 1회 발동)\n\n적에게 공격 적중한 스킬이 [Sinking](횟수, 특수 <noparse>침잠</noparse> 포함)을 부여하는 스킬일 경우, ([Sinking] 위력/2) 대신 ([Sinking] 위력)만큼 우울 피해를 입힘 \n(턴에서 처음으로 공격 적중한 [Sinking] 부여 스킬에만 적용)
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9436].desc
   EN: On Hit against SP Units, if target has -45 SP, deal Gloom damage equal to [Sinking] Potency on target\n\nIn Focused Encounters, On Hit against enemies that have 10+ ([Sinking] Potency + [Sinking] Count):\nDeal (([Sinking] Potency on target) / 2) Gloom damage (once per Skill)\n\nIf the Skill that hit an enemy inflicts [Sinking](including [Sinking] Count and Unique <noparse>Sinking</noparse>), instead of dealing ([Sinking] Potency on target / 2) Gloom damage, deal ([Sinking] Potency on target) Gloom damage\n(Each turn, this applies only to the first Sinking-inflicting Skill that hits)
   PL: Przy trafieniu atakiem wroga z Poczytalnością, jeżeli Poczytalność celu wynosi -45, zadaje obrażenia Posępności równe Moc [Sinking] celu\n\nW potyczkach skupionych, przy trafieniu atakiem wrogów z sumą Mocy [Sinking] i Licznika [Sinking] co najmniej 10,\nzadaje obrażenia Posępności równe (Moc [Sinking] celu/2) (1 raz na Umiejętność)\n\nJeżeli Umiejętność, która trafiła wroga, nakłada [Sinking] (łącznie z Licznikiem i 'Szczególnym <noparse>Zatonięciem</noparse>'), zamiast (Moc [Sinking]/2) zadaje obrażenia Posępności równe (Moc [Sinking])\n(dotyczy tylko Umiejętności nakładającej [Sinking], która jako pierwsza trafiła atakiem w turze)

233. [AI · name] 굴절 유리관
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9436].name
   EN: Refraction Glass Pod
   PL: Refrakcyjna Rura Szklana

234. [AI · desc] [Laceration], 특수 출혈과 [Burst]의 합이 10 이상 부여된 적에게 공격 적중 시 [Breath] 위력 1을 얻음, 자신의 [Breath] 횟수 1 증가 (스킬당 최대 2회 발동)
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9437].desc
   EN: On Hit against targets with 10+ (sum of [Laceration], 'Unique Bleed', and [Burst]): gain 1 [Breath] Potency and Count (2 times per Skill)
   PL: Przy trafieniu celów z sumą [Laceration], 'Szczególnego Krwawienia' i [Burst] co najmniej 10, zyskuje 1 Moc [Breath] i +1 Licznika [Breath] (do 2 razy na Umiejętność)

235. [AI · name] 라만차랜드 자유이용권
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9437].name
   EN: La Manchaland All-day Pass
   PL: Bilet Całodniowy La Manchaland

236. [AI · desc] 적 처치 시 현재 정신력이 가장 낮은 아군 1명의 정신력 3 회복.\n\n공격 종료 시 [Laceration], 특수 출혈과 [Burst]의 합이 10 이상 부여된 적이 사망한 경우, 다음 턴에 아군 중 1명이 [AttackUp] 2 얻음 (대상을 처치한 아군에게 우선으로 부여)
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9438].desc
   EN: On Kill, 1 ally with the least SP heals 3 SP.\n\nAttack End: If an enemy with 10+ (sum of [Laceration], 'Unique Bleed', and [Burst]) is defeated, 1 ally gains 2 [AttackUp] next turn (prioritizes the ally who killed that enemy)
   PL: Przy zabiciu wroga 1 sojusznik z najniższą Poczytalnością odzyskuje 3 Poczytalności.\n\nNa koniec ataku, jeżeli ginie wróg z sumą [Laceration], 'Szczególnego Krwawienia' i [Burst] ≥ 10, 1 sojusznik zyskuje w następnej turze 2 [AttackUp] (pierwszeństwo ma sojusznik, który go zabił)

237. [AI · name] 승리의 증표
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9438].name
   EN: Token of Victory
   PL: Znak Zwycięstwa

238. [AI · desc] 아군 사망 시 해당 아군의 1,2 스킬 속성의 E.G.O 자원 1개씩 얻음.\n\n공격 종료 시 적이 사망했다면, 무작위 E.G.O 자원 1개 획득 (스킬당 최대 1회)
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9439].desc
   EN: When an ally dies, gain 1 E.G.O resource for each of that ally's Skills 1 and 2.\n\nAttack End: If the enemy is killed, gain 1 random E.G.O resource (once per Skill)
   PL: Przy śmierci sojusznika zyskuje po 1 zasobie E.G.O atrybutu jego Umiejętności 1 i 2.\n\nNa koniec ataku, jeżeli ginie wróg, zyskuje 1 losowy zasób E.G.O (do 1 razy na Umiejętność)

239. [AI · name] 먹어치우는 큐브
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9439].name
   EN: Devouring Cube
   PL: Żarłoczny Sześcian

240. [AI · desc] 혈귀인 모든 아군의 기본 스킬 코인 위력 +1\n\n적이 증원되는 전투에서 새로운 적이 등장하면, 전투 시작 시 해당 적에게 [Laceration] 3, [Laceration] 횟수 3 부여.\n\n아군에 <혈귀>가 있다면, 적이 증원될 때 모든 적의 [Laceration]을 1회 발동시키고, 모든 적의 [Laceration] 횟수 1 감소
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9440].desc
   EN: Base Skills of all Bloodfiend allies gain Coin Power +1\n\nIn Encounters where backup enemies appear: When new enemies enter the battle, inflict 3 [Laceration] and +3 [Laceration] Count against them.\n\nIf there is a <Bloodfiend> among allies: When new enemies enter the battle, activate [Laceration] on all enemies and reduce their [Laceration] Count by 1
   PL: Podstawowe Umiejętności wszystkich sojuszników Krwiożerców zyskują Moc Monet +1\n\nW potyczkach, w których wrogowie mają posiłki: gdy pojawi się nowy wróg, nakłada na niego na początku walki 3 [Laceration] i 3 Licznika [Laceration].\n\nJeżeli wśród sojuszników jest <Krwiożerca>: gdy pojawia się nowy wróg, wywołuje [Laceration] na wszystkich wrogach raz i zmniejsza Licznik [Laceration] wszystkich wrogów o 1

241. [AI · name] 퍼레이드의 가면
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9440].name
   EN: Mask of the Parade
   PL: Maska Parady

242. [AI · desc] 사기저하 또는 패닉 상태인 적의 스킬 최종 위력 <style="upgradeHighlight">-2</style> (정신력이 없는 적은 [Sinking] 위력이 <style="upgradeHighlight">15</style> 이상일 때 발동)\n- 해당 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 스킬로 피해를 입힐 경우, 다음 턴에 [DefenseDown] <style="upgradeHighlight">3</style> 부여 (턴당 최대 2회)
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=19817].desc
   EN: Enemies in Low Morale or Panic states lose <style="upgradeHighlight">2</style> Final Power (against targets that are Non-SP Units, when they have <style="upgradeHighlight">15</style>+ [Sinking])\n- When dealing damage against the affected enemies with Skills that apply [Sinking], [Sinking] Count, or <noparse>Unique Sinking</noparse>, inflict <style="upgradeHighlight">3</style> [DefenseDown] next turn (2 times per turn)
   PL: Umiejętności wrogów w stanie Niskiego Moralu lub Paniki zyskują Moc Końcową <style="upgradeHighlight">-2</style> (dla wrogów bez Poczytalności uruchamia się przy <style="upgradeHighlight">15</style>+ Moc [Sinking])\n- Gdy zadaje obrażenia tym wrogom Umiejętnością nakładającą Moc [Sinking], Licznik [Sinking] lub 'Szczególne Zatonięcie', nakłada w następnej turze <style="upgradeHighlight">3</style> [DefenseDown] (do 2 razy na turę)

243. [AI · name] 파란 별조각+
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=19817].name
   EN: Blue Starshard+
   PL: Niebieski Odłamek Gwiazdy+

244. [AI · desc] [Charge] 횟수 또는 특수 충전을 소모하는 스킬로 적에게 피해를 입히면, 이번 턴 동안 해당 적의 물리 내성 중 가장 낮은 값 +0.1 (턴당 1회)\n<style="upgradeHighlight">- 추가로 [VioletResistDown] 1 부여</style>
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=19818].desc
   EN: When dealing damage against enemies with Skills that consume [Charge] Count or <noparse>Unique Charge</noparse>, +0.1 to the lowest Attack Type Resist. for the turn (once per turn)\n<style="upgradeHighlight">- Also, inflict 1 [VioletResistDown]</style>
   PL: Gdy zadaje wrogowi obrażenia Umiejętnością zużywającą Licznik [Charge] lub 'Szczególne Ładowanie', najniższa Odporność na Typy Ataku wroga rośnie o 0.1 w tej turze (1 raz na turę)\n<style="upgradeHighlight">- Dodatkowo nakłada 1 [VioletResistDown]</style>

245. [AI · name] 남겨진 차원 건틀릿+
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=19818].name
   EN: Discarded Dimensional Gauntlet+
   PL: Odrzucona Wymiarowa Rękawica+

246. [AI · desc] 사기저하 또는 패닉 상태인 적의 스킬 최종 위력 <style="upgradeHighlight">-3</style> (정신력이 없는 적은 [Sinking] 위력이 <style="upgradeHighlight">10</style> 이상일 때 발동)\n- 해당 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 스킬로 피해를 입힐 경우, 다음 턴에 [DefenseDown] 3 부여 (턴당 최대 <style="upgradeHighlight">3</style>회)
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=29817].desc
   EN: Enemies in Low Morale or Panic states lose <style="upgradeHighlight">3</style> Final Power (against targets that are Non-SP Units, when they have <style="upgradeHighlight">10</style>+ [Sinking])\n- When dealing damage against the affected enemies with Skills that apply [Sinking], [Sinking] Count, or <noparse>Unique Sinking</noparse>, inflict 3 [DefenseDown] next turn (<style="upgradeHighlight">3</style> times per turn)
   PL: Umiejętności wrogów w stanie Niskiego Moralu lub Paniki zyskują Moc Końcową <style="upgradeHighlight">-3</style> (dla wrogów bez Poczytalności uruchamia się przy <style="upgradeHighlight">10</style>+ Moc [Sinking])\n- Gdy zadaje obrażenia tym wrogom Umiejętnością nakładającą Moc [Sinking], Licznik [Sinking] lub 'Szczególne Zatonięcie', nakłada w następnej turze 3 [DefenseDown] (do <style="upgradeHighlight">3</style> razy na turę)

247. [AI · name] 파란 별조각++
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=29817].name
   EN: Blue Starshard++
   PL: Niebieski Odłamek Gwiazdy++

248. [AI · desc] [Charge] 횟수 또는 특수 충전을 소모하는 스킬로 적에게 피해를 입히면, 이번 턴 동안 해당 적의 물리 내성 중 가장 낮은 값 +0.1 (턴당 <style="upgradeHighlight">2</style>회)\n- 추가로 [VioletResistDown] 1 부여, <style="upgradeHighlight">[AzureResistDown] 1 부여</style>
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=29818].desc
   EN: When dealing damage against enemies with Skills that consume [Charge] Count or <noparse>Unique Charge</noparse>, +0.1 to the lowest Attack Type Resist. for the turn (<style="upgradeHighlight">2</style> times per turn)\n- Also, inflict 1 [VioletResistDown] <style="upgradeHighlight">and 1 [AzureResistDown]</style>
   PL: Gdy zadaje wrogowi obrażenia Umiejętnością zużywającą Licznik [Charge] lub 'Szczególne Ładowanie', najniższa Odporność na Typy Ataku wroga rośnie o 0.1 w tej turze (<style="upgradeHighlight">2</style> razy na turę)\n- Dodatkowo nakłada 1 [VioletResistDown], <style="upgradeHighlight">1 [AzureResistDown]</style>

249. [AI · name] 남겨진 차원 건틀릿++
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=29818].name
   EN: Discarded Dimensional Gauntlet++
   PL: Odrzucona Wymiarowa Rękawica++

250. [AI · desc] 적 처치시, 해당 적의 (최대 체력/10)만큼 [BloodDinner] 생성 (최대 50)\n턴 종료 시 이번턴에 사망한 아군이 있으면, 다음 턴에 모든 아군이 [Enhancement] 2 얻음
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9205].desc
   EN: On enemy kill, increase [BloodDinner] by the killed enemy's (max HP / 10) (max 50)\nTurn End: If an ally has been defeated this turn, all allies gain 2 [Enhancement] next turn
   PL: Przy zabiciu wroga wytwarza [BloodDinner] równy (Maks. HP wroga/10) (maks. 50)\nNa koniec tury, jeżeli w tej turze zginął sojusznik, wszyscy sojusznicy zyskują w następnej turze 2 [Enhancement]

251. [AI · name] 전혈 플라스크
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9205].name
   EN: WB Flask
   PL: Kolba Pełnej Krwi

252. [AI · desc] 전투 시작 전 체력이 가장 낮은 아군이 [Laceration] 또는 특수 출혈을 부여하는 공격 스킬 적중 시, 최대 체력 3%만큼 체력 회복 (턴당 2회)\n\n[Laceration] 또는 특수 출혈을 부여하는 스킬로 [Laceration] 또는 특수 출혈을 보유한 적과 합을 진행할 때, 합 위력 +1\n- [Laceration] 또는 특수 출혈을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 대신 합 위력 +1, 피해량 +10% (편성 인원 포함)\n- 10인 이상이면, 대신 합 위력 +2, 피해량 +15%
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9206].desc
   EN: The ally with the least HP before Combat Start heals 3% HP On Hit with Attack Skills that apply [Laceration] or <noparse>Unique Bleed</noparse> (2 times per turn)\n\nIn a Clash using Skills that apply [Laceration] or <noparse>Unique Bleed</noparse> against enemies with [Laceration] or <noparse>Unique Bleed</noparse>, Clash Power +1\n- If 5 or more Identities have Attack Skills that apply [Laceration] or <noparse>Unique Bleed</noparse>, Clash Power +1 and deal +10% damage instead (counts all units in the Team)\n- If there are 10 or more Identities that fit the above description, Clash Power +2 and deal +15% damage instead
   PL: Przy trafieniu Umiejętnością ataku nakładającą [Laceration] lub 'Szczególne Krwawienie', sojusznik z najmniejszym HP przed początkiem walki odzyskuje 3% Maks. HP (2 razy na turę)\n\nPodczas starcia Umiejętnością nakładającą [Laceration] lub 'Szczególne Krwawienie' z wrogiem posiadającym [Laceration] lub 'Szczególne Krwawienie', zyskuje Moc Starcia +1\n- Jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające [Laceration] lub 'Szczególne Krwawienie', zamiast tego zyskuje Moc Starcia +1 i zadaje +10% obrażeń (łącznie z rezerwą)\n- Jeżeli jest ich co najmniej 10, zamiast tego zyskuje Moc Starcia +2 i zadaje +15% obrażeń

253. [AI · name] 혈향도래
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9206].name
   EN: Sanguine Fragrance Descends
   PL: Zstępuje Krwisty Zapach

254. [AI · desc] 사기저하 또는 패닉 상태인 적의 스킬 최종 위력 -1 (정신력이 없는 적은 [Sinking] 위력이 25 이상일 때 발동)\n- 해당 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 스킬로 피해를 입힐 경우, 다음 턴에 [DefenseDown] 2 부여 (턴당 최대 2회)
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9817].desc
   EN: Enemies in Low Morale or Panic states lose 1 Final Power (against targets that are Non-SP Units, when they have 25+ [Sinking])\n- When dealing damage against the affected enemies with Skills that apply [Sinking], [Sinking] Count, or <noparse>Unique Sinking</noparse>, inflict 2 [DefenseDown] next turn (2 times per turn)
   PL: Umiejętności wrogów w stanie Niskiego Moralu lub Paniki zyskują Moc Końcową -1 (dla wrogów bez Poczytalności uruchamia się przy 25+ Moc [Sinking])\n- Gdy zadaje obrażenia tym wrogom Umiejętnością nakładającą Moc [Sinking], Licznik [Sinking] lub 'Szczególne Zatonięcie', nakłada w następnej turze 2 [DefenseDown] (do 2 razy na turę)

255. [AI · name] 파란 별조각
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9817].name
   EN: Blue Starshard
   PL: Niebieski Odłamek Gwiazdy

256. [AI · desc] [Charge] 횟수 또는 특수 충전을 소모하는 스킬로 적에게 피해를 입히면, 이번 턴 동안 해당 적의 물리 내성 중 가장 낮은 값 +0.1 (턴당 1회)
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9818].desc
   EN: When dealing damage against enemies with Skills that consume [Charge] Count or <noparse>Unique Charge</noparse>, +0.1 to the lowest Attack Type Resist. for the turn (once per turn)
   PL: Gdy zadaje wrogowi obrażenia Umiejętnością zużywającą Licznik [Charge] lub 'Szczególne Ładowanie', najniższa Odporność na Typy Ataku wroga rośnie o 0.1 w tej turze (1 raz na turę)

257. [AI · name] 남겨진 차원 건틀릿
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9818].name
   EN: Discarded Dimensional Gauntlet
   PL: Odrzucona Wymiarowa Rękawica

258. [AI · desc] [Charge] 횟수 또는 특수 충전을 획득하는 스킬 사용 종료 시, 획득한 수치만큼 [EmergencyChargeForceField] 얻음 (인격당 최대 7)
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9840].desc
   EN: After using a Skill that gains [Charge] Count or <noparse>Unique Charge</noparse>, gain [EmergencyChargeForceField] equal to the Count gained (max 7 per Identity)
   PL: Po użyciu Umiejętności zyskującej Licznik [Charge] lub 'Szczególne Ładowanie', zyskuje [EmergencyChargeForceField] równy zdobytej wartości (maks. 7 na Tożsamość)

259. [AI · name] W사 보급 모자
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9840].name
   EN: W Corp. Standard Issue Cap
   PL: Czapka Wyposażenia Korp. W

260. [AI · desc] [Charge] 횟수 또는 특수 충전을 획득하는 스킬 사용 종료 시, 획득한 수치만큼 [EmergencyChargeForceField] 얻음 (인격당 최대 7)\n\n[Charge] 횟수 또는 특수 충전을 소모하는 스킬의 피해량 +([Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬을 보유한 인격이 편성된 수)% (편성 인원 포함)\n\n[Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬 1의 합 위력 +3, 피해량 +15%\n- 해당 스킬 사용 시, [Charge] 횟수 4, [ChargeForceField] 1 얻음 (인격당 턴당 1회)\n\nW사 소속 인격이면, 아래의 효과 적용\n- 스킬(E.G.O 스킬 포함)로 적에게 피해를 입혔다면, [TakeHpHealReduce] 2 부여 (중첩 불가)\n- 전투 중 스킬의 직접적인 피해를 제외한 효과에 의해 체력 피해를 입었다면, [ChargeForceField] 5 얻음 (인격당 턴당 1회)\n- 스킬 2의 합 위력 +3, 피해량 +15%\n- 턴 시작 시, 이번 턴 동안 스킬 3의 피해량 +(전투에 참여한 W사 소속 인격 수 x 6.25)%\n- 턴 시작 시, W사 2등급 직원에게 [PlusCoinValueUp] 1 부여\n- 턴 시작 시, [ChargeLoad]를 (전투에 참여한 W사 소속 인격 수/3)만큼 얻음 (최대 2. 소수점 내림)\n편성 순서가 가장 빠른 자신의 기본 스킬로 [DimensionRift]을 부여하는 인격 중 W사 소속이 아닌 인격 1인을 W사 소속으로 취급함
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].desc
   EN: After using a Skill that gains [Charge] Count or <noparse>Unique Charge</noparse>, gain [EmergencyChargeForceField] equal to Count gained (max 7 per Identity)\n\nSkills that consume [Charge] Count or <noparse>Unique Charge</noparse> deal +(number of Identities in the Team with Skills that gain or consume [Charge] Count or <noparse>Unique Charge</noparse>)% damage (counts all units in the Team)\n\nSkills that consume [Charge] Count or <noparse>Unique Charge</noparse> gain Clash Power +3 and deal +15% damage\n- When using said Skills, the unit gains +4 [Charge] Count and 1 [ChargeForceField] (once per Identity per turn)\n\nW Corp. Identities gain the following effects:\n- When dealing damage with a Skill(including E.G.O Skills), inflict 2 [TakeHpHealReduce] (cannot Stack)\n- During the combat phase, when this unit takes HP damage from sources other than direct Skill damage, gain 5 [ChargeForceField] (once per turn per Identity)\n- Skill 2 gains Clash Power +3 and deals +15% damage\n- Turn Start: for this turn, Skill 3 deals +(number of W Corp. Identities on the field x 6.25)% damage\n- Turn Start: W Corp. L2 Agents gain 1 [PlusCoinValueUp]\n- Turn Start: gain (number of W Corp. Identities on the field / 3) [ChargeLoad] (max 2; rounded down)\n\nAmong Identities that inflict [DimensionRift] using Base Skills, count 1 non-W Corp. Identity with the earliest Deployment order as a W Corp. Identity
   PL: Po użyciu Umiejętności zyskującej Licznik [Charge] lub 'Szczególne Ładowanie', zyskuje [EmergencyChargeForceField] równy zdobytej wartości (maks. 7 na Tożsamość)\n\nUmiejętności zużywające Licznik [Charge] lub 'Szczególne Ładowanie' zadają +(liczba Tożsamości w składzie z Umiejętnościami zyskującymi lub zużywającymi Licznik [Charge] lub 'Szczególne Ładowanie')% obrażeń (łącznie z rezerwą)\n\nUmiejętność 1 zużywająca Licznik [Charge] lub 'Szczególne Ładowanie' zyskuje Moc Starcia +3 i zadaje +15% obrażeń\n- Przy użyciu tej Umiejętności zyskuje 4 Licznika [Charge] i 1 [ChargeForceField] (1 raz na turę na Tożsamość)\n\nTożsamości Korp. W zyskują poniższe efekty:\n- Gdy zadają wrogowi obrażenia Umiejętnością (łącznie z Umiejętnościami E.G.O), nakładają 2 [TakeHpHealReduce] (bez kumulowania)\n- Gdy podczas fazy walki otrzyma obrażenia HP od źródeł innych niż bezpośrednie obrażenia Umiejętności, zyskuje 5 [ChargeForceField] (1 raz na turę na Tożsamość)\n- Umiejętność 2 zyskuje Moc Starcia +3 i zadaje +15% obrażeń\n- Na początku tury Umiejętność 3 zadaje +(liczba Tożsamości Korp. W na polu x 6.25)% obrażeń w tej turze\n- Na początku tury nakłada 1 [PlusCoinValueUp] na Agenta 2. Klasy Korp. W\n- Na początku tury zyskuje (liczba Tożsamości Korp. W na polu/3) [ChargeLoad] (maks. 2; zaokrąglone w dół)\n\nSpośród Tożsamości nakładających [DimensionRift] Podstawowymi Umiejętnościami 1 Tożsamość spoza Korp. W o najwcześniejszej kolejności Przydziału liczy się jako Tożsamość Korp. W

261. [AI · name] C형 정리 요원 장비 세트
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].name
   EN: Cleanup Agent Gear Set C
   PL: Zestaw Agenta Porządkowego C

262. [AI · desc] [BloodDinner]을 소모하는 공격 스킬을 보유한 인격이 편성된 수에 따라 기프트 효과 강화 (E.G.O 스킬 제외. 편성 인원 포함)\n\n웨이브 첫 턴 시작 시, [BloodDinner]을 (편성된 수 x 20)만큼 생성하고, 모든 대상에게 [Laceration], [Laceration] 횟수를 3만큼 부여 (웨이브 첫 턴당 [BloodDinner] 생산량 최대 100)\n\n아군이 받는 [Laceration] 피해량이 (편성된 수 x 10)% 감소 ([Laceration] 최소 피해량 1. 최대 40%)\n- 감소된 피해량은 [BloodDinner]의 저장량에 영향을 주지 않음\n\n적이 받는 [Laceration] 피해량이 (편성된 수 x 5)% 증가 (최대 20%)
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9842].desc
   EN: This E.G.O Gift's effects are enhanced based on the number of Identities in the Team loadout with Attack Skills that consume [BloodDinner] (number of Identities that meet the condition represented by "N" below; except E.G.O Skills; counts all units in the Team)\n\nFirst Turn Start of a wave: increase [BloodDinner] by (N x 20); then, apply 3 [Laceration] and +3 [Laceration] Count to all targets ([BloodDinner] increased by this effect is capped to 100 per activation)\n\nAllies take -(N x 10%) [Laceration] damage (min 1 [Laceration] damage; max 40%)\n- Reduced damage does not affect the amount of [BloodDinner] increased\n\nEnemies take +(N x 5)% [Laceration] damage (max 20%)
   PL: Efekt Daru jest wzmocniony w zależności od liczby Tożsamości w składzie z Umiejętnościami ataku zużywającymi [BloodDinner] (poza Umiejętnościami E.G.O; łącznie z rezerwą)\n\nNa pierwszym początku tury fali wytwarza (N x 20) [BloodDinner], a następnie nakłada po 3 Moc [Laceration] i Licznika [Laceration] na wszystkie cele (wytwarzanie [BloodDinner] ograniczone do maks. 100 na pierwszy początek tury fali)\n\nSojusznicy otrzymują -(N x 10%) obrażeń [Laceration] (min. 1 obrażeń [Laceration]; maks. 40%)\n- Zredukowane obrażenia nie wpływają na ilość wytworzonego [BloodDinner]\n\nWrogowie otrzymują +(N x 5)% obrażeń [Laceration] (maks. 20%)

263. [AI · name] 피로 된 살점, 살점으로 된 피
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9842].name
   EN: Bloody Flesh, Fleshy Blood
   PL: Krwawa Miazga, Mięsista Krew

264. [AI · desc] [BloodDinner]을 소모하는 공격 스킬을 보유한 인격이 편성된 수에 따라 기프트 효과 강화 (E.G.O 스킬 제외. 편성 인원 포함)\n\n스테이지 시작 시, 모든 아군이 [BloodArmorCasting]을 (편성된 수 - 2)만큼 얻음 (최대 3)
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9843].desc
   EN: This E.G.O Gift's effects are enhanced based on the number of Identities in the Team loadout with Attack Skills that consume [BloodDinner] (number of Identities that meet the condition represented by "N" below; except E.G.O Skills; counts all units in the Team)\n\nEncounter Start: all allies gain (N - 2)[BloodArmorCasting] (max 3)
   PL: Efekt Daru jest wzmocniony w zależności od liczby Tożsamości w składzie z Umiejętnościami ataku zużywającymi [BloodDinner] (poza Umiejętnościami E.G.O; łącznie z rezerwą)\n\nNa początku spotkania wszyscy sojusznicy zyskują (N-2) [BloodArmorCasting] (maks. 3)

265. [AI · name] 경혈식 글레이브
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9843].name
   EN: Hardblood Glaive
   PL: Glaiva z Twardej Krwi

266. [AI · desc] 턴 종료 시, 속도가 5 이하인 가장 느린 인격이 다음 턴에 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9732].desc
   EN: Turn End: among Identities with 5- Speed, the one with the slowest Speed gains 1 [Agility] next turn.
   PL: Na koniec tury najwolniejsza Tożsamość z Szybkością 5 lub mniej zyskuje w następnej turze 1 [Agility].

267. [AI · name] 일반석 할인 바우처
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9732].name
   EN: Economy Class Discount Voucher
   PL: Kupon Rabatowy na Klasę Ekonomiczną

268. [AI · desc] 아군이 자신의 공격 스킬 효과로 체력을 잃었다면, 다음 턴 시작 시 해당 스킬 효과로 잃은 체력 수치의 절반만큼 회복 (버림하여 처리).\n\n아군이 E.G.O 스킬 효과로 체력을 회복할 때, 체력 회복 효과가 12.5%만큼 증가 (버림하여 처리).
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9733].desc
   EN: When an ally loses HP due to their own Attack Skill effect, heal half of the HP lost due to the Skill effect at the next Turn Start. (rounded down)\n\nWhen an ally heals HP due to an E.G.O Skill effect, heal +12.5% more HP. (rounded down)
   PL: Gdy sojusznik straci HP przez efekt własnej Umiejętności ataku, na początku następnej tury odzyskuje połowę HP straconego przez ten efekt (zaokrąglone w dół).\n\nGdy sojusznik odzyskuje HP przez efekt Umiejętności E.G.O, efekt Leczenia HP rośnie o 12.5% (zaokrąglone w dół).

269. [AI · name] 아이스크림 통조림
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9733].name
   EN: Canned Ice Cream
   PL: Lody w Puszce

270. [AI · desc] [Charge] 횟수 또는 특수 충전을 증가시키는 스킬 1의 합 위력 +1, 피해량 +5%.\n\n해당 스킬이 단일 코인인 경우에는 효과가 강화되어, 합 위력 +1, 피해량 +12.5%.\n\nW사 소속 인격이 질투 속성 스킬(E.G.O 스킬 포함)로 적에게 피해를 입혔다면, 체력 회복 감소 2 부여 (중첩 불가).
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9734].desc
   EN: Skill 1s that gain [Charge] Count or 'Unique Charge' gain Clash Power +1 and deal +5% damage.\n\nIf that Skill 1 was a Single-coin Skill, gain Clash Power +1 and deal +12.5% damage instead.\n\nIf a W Corp. Identity dealt damage to an enemy with an Envy Skill(including E.G.O Skills), inflict 2 HP Healing Down. (does not stack)
   PL: Umiejętność 1 zwiększająca Licznik [Charge] lub 'Szczególne Ładowanie' zyskuje Moc Starcia +1 i zadaje +5% obrażeń.\n\nJeżeli ta Umiejętność 1 ma jedną monetę, efekt jest wzmocniony i zyskuje Moc Starcia +1 oraz zadaje +12.5% obrażeń.\n\nGdy Tożsamość Korp. W zada wrogowi obrażenia Umiejętnością atrybutu Żądzy (łącznie z Umiejętnościami E.G.O), nakłada 2 Spadku Leczenia HP (bez kumulowania).

271. [AI · name] E식 차원 단검
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9734].name
   EN: E-Type Dimensional Dagger
   PL: Wymiarowy Sztylet Typu E

272. [AI · desc] [Charge] 횟수 또는 특수 충전을 증가시키는 스킬 1의 합 위력 +2.\n\n해당 스킬 사용 시, [Charge] 횟수 2, [ChargeForceField] 1 얻음 (턴 당 1회).\n\nW사 소속 인격이 전투 중 스킬의 직접적인 피해를 제외한 효과에 의해 체력 피해를 입었다면, [ChargeForceField] 5 얻음 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9735].desc
   EN: Skill 1s that gain [Charge] Count or 'Unique Charge' gain Clash Power +2.\n\nWhen using a Skill 1 that gains [Charge] Count, gain +2 [Charge] Count and 1 [ChargeForceField]. (once per turn)\n\nIf a W Corp. Identity takes HP damage due to any effect other than a direct damage, gain 5 [ChargeForceField]. (once per turn)
   PL: Umiejętność 1 zwiększająca Licznik [Charge] lub 'Szczególne Ładowanie' zyskuje Moc Starcia +2.\n\nPrzy użyciu tej Umiejętności zyskuje 2 Licznika [Charge] i 1 [ChargeForceField] (1 raz na turę).\n\nGdy Tożsamość Korp. W otrzyma obrażenia HP od efektu innego niż bezpośrednie obrażenia Umiejętności podczas fazy walki, zyskuje 5 [ChargeForceField] (1 raz na turę).

273. [AI · name] 휴대용 역장 배터리
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9735].name
   EN: Portable Barrier Battery
   PL: Przenośna Bateria Bariery

274. [AI · desc] [Charge] 횟수 또는 특수 충전을 보유한 아군이 합을 진행한 횟수만큼 공격 레벨이 증가 (최대 6, 공격 종료 시 초기화).\n\n턴 종료 시 [Charge] 횟수와 특수 충전(위력 고정)의 합이 10 이상인 인격이 다음 턴에 [Agility] 1 얻음. [Charge] 횟수와 특수 충전(위력 고정)의 합이 18 이상이면, [AttackUp] 3을 추가로 얻음.\n\n※ 위력과 횟수를 함께 보유한 특수 충전은 충전 횟수로 계산됨
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9736].desc
   EN: Allies with [Charge] Count or 'Unique Charge' gain 1 Offense Level with every Clash. (max 6. Resets at Attack End)\n\nTurn End: Identities with 10+ ([Charge] Count + 'Unique Charge'(fixed Potency)) gain 1 [Agility] next turn. At 18+ ([Charge] Count + 'Unique Charge'(fixed Potency)), gain 3 [AttackUp] as well.\n\n※ For 'Unique Charge' that has both Potency and Count, its Count will be used for above calculations
   PL: Sojusznicy z Licznikiem [Charge] lub 'Szczególnym Ładowaniem' zyskują Poziom Ataku za każde przeprowadzone starcie (maks. 6, resetuje się na koniec ataku).\n\nNa koniec tury Tożsamości z sumą Licznika [Charge] i 'Szczególnego Ładowania' (z ustaloną Mocą) co najmniej 10 zyskują w następnej turze 1 [Agility]. Jeżeli suma wynosi co najmniej 18, zyskują dodatkowo 3 [AttackUp].\n\n※ 'Szczególne Ładowanie' posiadające zarówno Moc, jak i Licznik liczone jest jako Licznik Ładowania

275. [AI · name] 생체 발전형 배터리
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9736].name
   EN: Biogenerative Battery
   PL: Bateria Biogeneracyjna

276. [AI · desc] [Charge] 횟수 또는 특수 충전을 보유한 아군이 합 패배 시, [Charge] 횟수와 특수 충전의 합만큼 보호막을 얻음 (턴 당 1회).\n\n체력이 절반 이하인 경우 효과가 강화되어, (충전 횟수와 특수 충전의 합 x 2)만큼 보호막을 얻음 (턴 당 1회)\n\n멀티크랙 사무소 소속 인격이 이번 전투 동안 체력 피해를 입었다면, 다음 턴에 이전 턴 동안 잃은 체력의 33%만큼 회복 (버림하여 처리)
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9737].desc
   EN: When an ally with [Charge] Count or 'Unique Charge' loses a Clash, gain Shield equal to ([Charge] Count + 'Unique Charge'). (once per turn)\n\nWhen at 50%- HP, gain (([Charge] Count + 'Unique Charge') x 2) Shield instead. (once per turn)\n\nIf a MultiCrack Office Identity received HP damage during this Encounter: next turn, they heal 33% of the HP lost last turn. (rounded down)
   PL: Gdy sojusznik z Licznikiem [Charge] lub 'Szczególnym Ładowaniem' przegra starcie, zyskuje Tarczę równą sumie Licznika [Charge] i 'Szczególnego Ładowania' (1 raz na turę).\n\nPrzy HP ≤ połowy efekt jest wzmocniony i zyskuje Tarczę równą (suma Licznika Ładowania i 'Szczególnego Ładowania' x 2) (1 raz na turę)\n\nGdy Tożsamość Biura MultiCrack otrzymała obrażenia HP w tej potyczce, w następnej turze odzyskuje 33% HP straconego w poprzedniej turze (zaokrąglone w dół)

277. [AI · name] 심장 리액트 모듈
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9737].name
   EN: Cardiovascular Reactive Module
   PL: Moduł Reaktywny Serca

278. [AI · desc] 아군이 [Charge] 횟수 또는 특수 충전을 획득하는 기본 공격 스킬을 사용한 횟수만큼 다음 턴에 [Agility]과 [Charge] 횟수를 얻음 (최대 2).\n\n멀티크랙 사무소 소속 인격이 기본 공격 스킬로 [Charge] 횟수를 획득하거나 소모할 때마다 [Charge] 횟수 1 추가로 얻음 (최대 2).
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9738].desc
   EN: Next turn: allies gain [Agility] and [Charge] Count equal to the number of [Charge] Count or 'Unique Charge' gaining base Attack Skills they used this turn. (max 2)\n\nWhen a MultiCrack Office Identity gains or consumes [Charge] Count with a base Attack Skill, they gain +1 additional [Charge] Count. (max 2)
   PL: W następnej turze sojusznicy zyskują [Agility] i Licznik [Charge] równy liczbie użytych Podstawowych Umiejętności ataku zyskujących Licznik [Charge] lub 'Szczególne Ładowanie' (maks. 2).\n\nZa każde zdobycie lub zużycie Licznika [Charge] Podstawową Umiejętnością ataku, Tożsamość Biura MultiCrack zyskuje dodatkowo 1 Licznika [Charge] (maks. 2).

279. [AI · name] 의체관절 서보모터
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9738].name
   EN: Prosthetic Joint Servos
   PL: Serwomotory Stawów Protezy

280. [AI · desc] 턴 종료 시 자신이 [Laceration] 상태일 경우, 자신이 보유한 [Laceration] 위력이 절반으로 감소하고 (감소한 [Laceration] 위력 x 자신이 보유한 [Laceration] 횟수)만큼 체력 회복 (버림으로 처리, 해당 기프트 효과로 한 번에 최대 체력의 10%까지 회복).
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9739].desc
   EN: Turn End: If this unit has [Laceration], halve the [Laceration] Potency on self and heal ([Laceration] Potency reduced x [Laceration] Count on self) HP. (rounded down. Can heal up to 10% of max HP at once)
   PL: Na koniec tury, jeżeli jednostka jest w stanie [Laceration], Moc [Laceration] jednostki maleje o połowę, a odzyskuje HP równy (zmniejszona Moc [Laceration] x Licznik [Laceration]) (zaokrąglone w dół; ten efekt Daru odzyskuje naraz do 10% Maks. HP).

281. [AI · name] 결정화된 혈액
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9739].name
   EN: Crystallized Blood
   PL: Skrystalizowana Krew

282. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Charge] 횟수 또는 특수 충전을 소모하는 더하기 코인 기본 공격 스킬의 코인 위력 +1, 피해량 +(해당 스킬로 소모한 [Charge] 횟수와 특수 충전의 합 x 4)% (최대 40%).\n- 빼기 코인 기본 공격 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n턴 종료 시 [Charge] 횟수 또는 특수 충전을 보유한 아군이 이번 전투 동안 [Charge] 횟수와 특수 충전을 소모하는 기본 공격 스킬을 사용한 횟수만큼 다음 턴에 [Agility] 1 (최대 2), [AttackDmgUp] 1 (최대 3) 얻음.\n\n멀티크랙 사무소 소속 인격이 보유한 [Charge]이 5 이상이면, 기본 공격 스킬의 코인 위력 +1.
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9740].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge' effects. (except E.G.O Skills; except Backup Units)\n\nPlus Coin Base Attack Skills that consume [Charge] Count or 'Unique Charge': gain Coin Power +1 and deal +(sum of [Charge] Count and 'Unique Charge' consumed by that Skill x 4)% damage (max 40%)\nMinus Coin Base Attack Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nTurn End: allies with [Charge] Count or 'Unique Charge' gain 1 [Agility] (max 2) and 1 [AttackDmgUp] (max 3) next turn for every instance they used a Base Attack Skill that consumes [Charge] Count or 'Unique Charge' in this Encounter.\n\nIf a MultiCrack Office Identity has 5+ [Charge], they gain Coin Power +1 to base Attack Skills.
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub 'Szczególne Ładowanie' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie)\n\nPodstawowe Umiejętności ataku z monetą Plus zużywające Licznik [Charge] lub 'Szczególne Ładowanie' zyskują Moc Monet +1 i zadają +(suma Licznika [Charge] i 'Szczególnego Ładowania' zużytego przez tę Umiejętność x 4)% obrażeń (maks. 40%).\n- Podstawowe Umiejętności ataku z monetą Minus: zamiast Mocy Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglone w dół)\n\nNa koniec tury sojusznicy z Licznikiem [Charge] lub 'Szczególnym Ładowaniem' zyskują w następnej turze 1 [Agility] (maks. 2) i 1 [AttackDmgUp] (maks. 3) za każde użycie Podstawowej Umiejętności ataku zużywającej Licznik [Charge] i 'Szczególne Ładowanie' podczas tej potyczki.\n\nJeżeli Tożsamość Biura MultiCrack ma co najmniej 5 [Charge], Podstawowe Umiejętności ataku zyskują Moc Monet +1.

283. [AI · name] 자율 작동식 관절
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9740].name
   EN: Automated Joints
   PL: Automatyczne Stawy

284. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Charge] 횟수 또는 특수 충전을 소모하는 더하기 코인 기본 공격 스킬의 코인 위력 +1, 피해량 +(해당 스킬로 소모한 [Charge] 횟수와 특수 충전의 합 x 4)% (최대 40%).\n- 빼기 코인 기본 공격 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n[Charge] 횟수 또는 특수 충전을 보유한 아군이 기본 공격 스킬로 합 진행 시 합 위력 +2, 합 승리 시 [Charge] 횟수가 3 증가하고 합 패배 시 [Charge] 횟수 6 감소.\n\n질투 속성 기본 공격 스킬로 합 승리 시, [VioletTakeDamageUp] 1 부여 (최대 3회까지 중첩).
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9741].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge' effects. (except E.G.O Skills; except Backup Units)\n\nPlus Coin Base Attack Skills that consume [Charge] Count or 'Unique Charge': gain Coin Power +1 and deal +(sum of [Charge] Count and 'Unique Charge' consumed by that Skill x 4)% damage (max 40%)\nMinus Coin Base Attack Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nWhen allies with [Charge] Count or 'Unique Charge' engage in Clashes with base Attack Skills: Clash Power +2; gain +3 [Charge] Count upon Clash Win, and lose 6 [Charge] Count upon Clash Lose.\n\nWhen winning a Clash with an Envy Base Attack Skill, inflict 1 [VioletTakeDamageUp]. (stacks 3 times)
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub 'Szczególne Ładowanie' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie)\n\nPodstawowe Umiejętności ataku z monetą Plus zużywające Licznik [Charge] lub 'Szczególne Ładowanie' zyskują Moc Monet +1 i zadają +(suma Licznika [Charge] i 'Szczególnego Ładowania' zużytego przez tę Umiejętność x 4)% obrażeń (maks. 40%).\n- Podstawowe Umiejętności ataku z monetą Minus: zamiast Mocy Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglone w dół)\n\nGdy sojusznik z Licznikiem [Charge] lub 'Szczególnym Ładowaniem' prowadzi starcie Podstawową Umiejętnością ataku, zyskuje Moc Starcia +2; przy wygranej w starciu Licznik [Charge] rośnie o 3, a przy przegranej maleje o 6.\n\nPrzy wygranej w starciu Podstawową Umiejętnością ataku atrybutu Żądzy, nakłada 1 [VioletTakeDamageUp] (kumuluje się do 3 razy).

285. [AI · name] 과충전된 배터리
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9741].name
   EN: Overcharged Battery
   PL: Nadładowana Bateria

286. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Charge] 횟수 또는특수 충전(위력 고정)을 소모하는 더하기 코인 기본 공격 스킬의 코인 위력 +1, 피해량 +(해당 스킬로 소모한 [Charge] 횟수와 특수 충전(위력 고정)의 합 x 4)% (최대 40%).\n- 빼기 코인 기본 공격 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n[Charge] 횟수 또는 특수 충전을 보유한 아군이 기본 공격 스킬로 합 진행 시 합 위력 +1, 턴 시작 시 이번 전투 동안 해당 합에서 승리한 횟수만큼 [AttackUp] 2 얻음 (최대 6).\n\n전투 중 사망에 이르는 피해를 받을 때, 보유한 [Charge] 횟수와 특수 충전(위력 고정)을 전부 소모하고 최대 체력의 (10 + 소모한 충전 횟수와 특수 충전(위력 고정)의 합)%만큼 즉시 회복 (전투당 1회), 사망 전까지 [Protection] 3 얻음.\n\n※ 위력과 횟수를 함께 보유한 특수 충전은 충전 횟수로 계산됨
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9742].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge' effects. (except E.G.O Skills; except Backup Units)\n\nPlus Coin Base Attack Skills that consume [Charge] Count or 'Unique Charge'(fixed Potency): gain Coin Power +1 and deal +(sum of [Charge] Count and 'Unique Charge'(fixed Potency) consumed by that Skill x 4)% damage (max 40%)\n- Minus Coin Base Attack Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nWhen allies with [Charge] Count or 'Unique Charge' engage in a Clash with Base Attack Skills: Clash Power +1; gain 2 [AttackUp] at Turn Start for every instance of Clash Win in that Clash during this Encounter. (max 6)\n\nIn this Encounter, when an ally takes damage that would kill them, consume all [Charge] Count and 'Unique Charge'(fixed Potency) on self; then, immediately heal (10 + sum of [Charge] Count and 'Unique Charge'(fixed Potency) consumed)% HP (once per Encounter); then, gain 3 [Protection] until the ally is defeated.\n\n※ For 'Unique Charge' that has both Potency and Count, its Count will be used for above calculations
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub 'Szczególne Ładowanie' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie)\n\nPodstawowe Umiejętności ataku z monetą Plus zużywające Licznik [Charge] lub 'Szczególne Ładowanie' (z ustaloną Mocą) zyskują Moc Monet +1 i zadają +(suma Licznika [Charge] i 'Szczególnego Ładowania' (z ustaloną Mocą) zużytego przez tę Umiejętność x 4)% obrażeń (maks. 40%).\n- Podstawowe Umiejętności ataku z monetą Minus: zamiast Mocy Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglone w dół)\n\nGdy sojusznik z Licznikiem [Charge] lub 'Szczególnym Ładowaniem' prowadzi starcie Podstawową Umiejętnością ataku, zyskuje Moc Starcia +1, a na początku tury zyskuje 2 [AttackUp] za każdą wygraną w starciu podczas tej potyczki (maks. 6).\n\nGdy podczas walki otrzymuje obrażenia śmiertelne, zużywa cały posiadany Licznik [Charge] i 'Szczególne Ładowanie' (z ustaloną Mocą) i natychmiast odzyskuje (10 + suma zużytego Licznika Ładowania i 'Szczególnego Ładowania' (z ustaloną Mocą))% Maks. HP (1 raz na potyczkę), zyskując przed śmiercią 3 [Protection].\n\n※ 'Szczególne Ładowanie' posiadające zarówno Moc, jak i Licznik liczone jest jako Licznik Ładowania

287. [AI · name] 영구동력 서보모터
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9742].name
   EN: Perpetual Generator Servos
   PL: Serwomotory Silnika Wieczystego

288. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Charge] 횟수 또는 특수 충전을 소모하는 더하기 코인 기본 공격 스킬의 코인 위력 +1, 피해량 +(해당 스킬로 소모한 [Charge] 횟수와 특수 충전의 합 x 4)% (최대 40%).\n- 빼기 코인 기본 공격 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n보유한 [Charge] 횟수와 특수 충전의 합이 15 이상인 상태에서 [Charge] 횟수 또는 특수 충전을 소모하는 스킬 3을 사용할 경우, 공격 종료 시에 [Charge] 횟수 또는 특수 충전이 남아있다면 이를 전부 소모하여 입힌 피해의 (소모한 [Charge] 횟수와 특수 충전의 합 x 7.5)%만큼 추가 고정 피해를 입힘 (최대 75%).\n\n[Charge] 횟수 최대치 +5.
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9743].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge' effects. (except E.G.O Skills; except Backup Units)\n\nPlus Coin Base Attack Skills that consume [Charge] Count or 'Unique Charge': gain Coin Power +1 and deal +(sum of [Charge] Count and 'Unique Charge' consumed by that Skill x 4)% damage (max 40%)\n- Minus Coin Base Attack Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nWhen allies have 15+ ([Charge] Count + 'Unique Charge'): when they use a Skill 3 that consumes [Charge] Count or 'Unique Charge', and if there are remaining [Charge] Count or 'Unique Charge' at Attack End, consume all remaining [Charge] Count and 'Unique Charge' to deal (sum of [Charge] Count and 'Unique Charge' consumed x 7.5)% fixed bonus damage. (max 75%)\n\nMax [Charge] Count +5.
   PL: Na początku tury uruchamia się przez całą potyczkę, gdy co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub 'Szczególne Ładowanie' (poza Umiejętnościami E.G.O; z pominięciem Tożsamości w rezerwie)\n\nPodstawowe Umiejętności ataku z monetą Plus zużywające Licznik [Charge] lub 'Szczególne Ładowanie' zyskują Moc Monet +1 i zadają +(suma Licznika [Charge] i 'Szczególnego Ładowania' zużytego przez tę Umiejętność x 4)% obrażeń (maks. 40%).\n- Podstawowe Umiejętności ataku z monetą Minus: zamiast Mocy Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglone w dół)\n\nJeżeli suma posiadanych Licznika [Charge] i 'Szczególnego Ładowania' wynosi co najmniej 15 i użyto Umiejętności 3 zużywającej Licznik [Charge] lub 'Szczególne Ładowanie', na koniec ataku, jeżeli pozostał Licznik [Charge] lub 'Szczególne Ładowanie', zużywa go w całości i zadaje dodatkowe obrażenia stałe równe (suma zużytego Licznika [Charge] i 'Szczególnego Ładowania' x 7.5)% zadanych obrażeń (maks. 75%).\n\nMaks. Licznik Ładowania +5.

289. [AI · name] 하츠 파워드 쥬얼
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9743].name
   EN: Hearts-powered Jewel
   PL: Klejnot Napędzany Sercami

290. [AI · desc] 스테이지 첫 턴 시작 시, 등장한 적의 수만큼 무작위 E.G.O 자원을 획득.\n\n전투에 참여한 인격 중 검계 또는 흑운회 소속이 4인 이상일 경우 (출격 인원을 기준으로 함) 효과가 강화되어, 무작위가 아닌 제일 적게 보유한 E.G.O 자원을 획득.
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2027].desc
   EN: First Turn Start of an Encounter: gain random E.G.O resources equal to the number of enemies.\n\nIf there are 4 or more Blade Lineage or Kurokumo Clan Identities participating in this Encounter, gain E.G.O resources for the least-owned E.G.O Affinity instead.
   PL: Na pierwszym początku tury spotkania zyskuje losowe zasoby E.G.O w liczbie równej liczbie wrogów.\n\nJeżeli w potyczce bierze udział co najmniej 4 Tożsamości Rodu Ostrza lub Klanu Kurokumo (liczone wyłącznie na polu przy jej początku), zamiast tego zyskuje zasoby E.G.O atrybutu, którego najmniej posiada.

291. [AI · name] 검은 장부
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2027].name
   EN: Black Ledger
   PL: Czarna Księga

292. [AI · desc] 아군이 턴 시작 시 참격 위력 증가 1 얻음.\n\n검계 또는 흑운회 소속일 경우 효과가 강화되어 참격 위력 증가 2 얻음.
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2028].desc
   EN: Turn Start: all allies gain 1 Slash Power Up.\n\nBlade Lineage or Kurokumo Clan Identities gain 2 Slash Power Up instead.
   PL: Na początku tury wszyscy sojusznicy zyskują 1 Wzrost Mocy Cięcia.\n\nTożsamości Rodu Ostrza lub Klanu Kurokumo zamiast tego zyskują 2 Wzrost Mocy Cięcia.

293. [AI · name] 녹슨 칼자루
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2028].name
   EN: Rusted Hilt
   PL: Zardzewiała Rękojeść

294. [AI · desc] 이번 전투 동안 공격 스킬 효과로 적에게 [Laceration] 위력 또는 특수 출혈을 처음으로 부여할 경우, [Laceration] 횟수 2 추가로 부여 (전투 당 1회).\n\n흑운회 소속일 경우 효과가 강화되어 적에게 처음으로 피해를 주었을 경우, [Laceration] 위력 4, [Laceration] 횟수 4 추가로 부여.
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2029].desc
   EN: During this Encounter: when inflicting [Laceration] Potency or Unique Bleed for the first time against an enemy with an Attack Skill effect, inflict an additional +2 [Laceration] Count. (Once per Encounter)\n\nKurokumo Clan Identities, when inflicting damage against an enemy for the first time, inflict an additional 4 [Laceration] Potency and +4 [Laceration] Count instead.
   PL: Podczas tej potyczki, gdy Umiejętność ataku po raz pierwszy nakłada na wroga Moc [Laceration] lub Szczególne Krwawienie, nakłada dodatkowo +2 Licznika [Laceration]. (1 raz na potyczkę)\n\nTożsamości Klanu Kurokumo: gdy po raz pierwszy zadają wrogowi obrażenia, nakładają zamiast tego dodatkowo 4 Moc [Laceration] i +4 Licznika [Laceration].

295. [AI · name] 조각난 칼날
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2029].name
   EN: Fractured Blade
   PL: Pęknięte Ostrze

296. [AI · desc] 아군이 적에게 치명타 피해를 입힐 때, 보유한 ([Breath] 위력/3)만큼 추가 오만 피해를 입힘.\n\n검계 소속일 경우 효과가 강화되어, 보유한 ([Breath] 위력/2)만큼 추가 오만 피해를 입힘.
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2030].desc
   EN: When an ally Critically Hits an enemy, deal an additional ([Breath] Potency/3) Pride damage.\n\nBlade Lineage Identities, when they Critically Hit an enemy, deal an additional ([Breath] Potency/2) Pride damage instead.
   PL: Gdy sojusznik zadaje wrogowi Krytykę, zadaje dodatkowe obrażenia Pychy równe (Moc [Breath]/3).\n\nTożsamości Rodu Ostrza: gdy zadają wrogowi Krytykę, zamiast tego zadają dodatkowe obrażenia Pychy równe (Moc [Breath]/2).

297. [AI · name] 부서진 칼날
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2030].name
   EN: Broken Blade
   PL: Połamane Ostrze

298. [AI · desc] 적의 참격 내성이 1.5 이하인 경우, 참격 내성 +0.3.
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2031].desc
   EN: If the target has 1.5 or lower Slash Resistance, Slash Resistance +0.3.
   PL: Jeżeli odporność celu na Cięcie wynosi 1.5 lub mniej, Odporność na Cięcie +0.3.

299. [AI · name] 붉은 색술
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2031].name
   EN: Red Tassel
   PL: Czerwona Kita

300. [AI · desc] 턴 시작 시, 흑운회 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 턴 시작 시 참격 위력 증가 2 얻음, 가하는 참격 피해량 +35%.\n\n흑운회 소속 인격이 턴 시작 시 대상에게 처음으로 피해를 주었을 경우, [Laceration] 위력 4, [Laceration] 횟수 4 추가로 부여 (턴당 1회).
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2032].desc
   EN: Turn Start: activates when there are 3 or more Kurokumo Clan Identities(only counts Identities on the field).\n\nTurn Start: all allies gain 2 Slash Power Up, and deal +35% more Slash damage.\n\nTurn Start: when a Kurokumo Clan Identity deals damage for the first time, inflict an additional 4 [Laceration] Potency and +4 [Laceration] Count. (Once per turn)
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Klanu Kurokumo (liczone na polu).\n\nNa początku tury wszyscy sojusznicy zyskują 2 Wzrost Mocy Cięcia i zadają +35% obrażeń Cięcia.\n\nNa początku tury, gdy Tożsamość Klanu Kurokumo po raz pierwszy zada celowi obrażenia, nakłada dodatkowo 4 Moc [Laceration] i +4 Licznika [Laceration]. (1 raz na turę)

301. [AI · name] 장관
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2032].name
   EN: Sublimity
   PL: Wzniosłość

302. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 턴 시작 시 참격 위력 증가 2 얻음, 가하는 참격 피해량 +35%.\n\n검계 소속 인격이 적에게 치명타 피해를 입힐 때, 보유한 [Breath] 위력만큼 추가 오만 피해를 입힘.
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2033].desc
   EN: Turn Start: activates when there are 3 or more Blade Lineage Identities(only counts Identities on the field).\n\nTurn Start: all allies gain 2 Slash Power Up, and deal +35% more Slash damage.\n\nTurn Start: when a Blade Lineage Identity hits critically, deal additional Pride damage equal to [Breath] Potency on self.
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nNa początku tury wszyscy sojusznicy zyskują 2 Wzrost Mocy Cięcia i zadają +35% obrażeń Cięcia.\n\nNa początku tury, gdy Tożsamość Rodu Ostrza zadaje wrogowi Krytykę, zadaje dodatkowe obrażenia Pychy w wysokości posiadanej Mocy [Breath].

303. [AI · name] 부동
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2033].name
   EN: Unbending
   PL: Nieugięty

304. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 가하는 참격 피해량 +50%\n\n검계 소속일 경우, [Breath] 상태일 때 치명타 발동 확률이 100%로 고정됨.\n\n검계 소속일 경우 효과가 강화되어 치명타로 가하는 피해량이 1.5배 증가
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2034].desc
   EN: Turn Start: activates when there are 3 or more Blade Lineage Identities(only counts Identities on the field).\n\nAll allies deal +50% more Slash damage.\n\nBlade Lineage Identities: if the ally has [Breath], Critical rate is fixed to 100%.\n\nBlade Lineage Identities: inflict x1.5 more damage on Crit
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nWszyscy sojusznicy zadają +50% obrażeń Cięcia.\n\nTożsamości Rodu Ostrza: gdy sojusznik ma stan [Breath], szansa na Krytykę wynosi 100%.\n\nTożsamości Rodu Ostrza: efekt jest wzmocniony i zadają 1.5 razy więcej obrażeń przy Krytyce.

305. [AI · name] 해진 삿갓
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2034].name
   EN: Ragged Bamboo Hat
   PL: Postrzępiony Kapelusz Bambusowy

306. [AI · desc] 턴 시작 시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함).\n\n아군이 가하는 참격 피해량 +50%\n\n검계 소속일 경우 스킬 1의 코인 위력 +1, 해당 스킬이 단일 코인인 경우에는 코인 위력 +3.\n\n[검계 우두머리 뫼르소 전용 효과] '육참' 스킬 합 최종 위력 -12, '골단' 스킬의 가하는 피해량 +50%.
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2035].desc
   EN: Turn Start: activates when there are 3 or more Blade Lineage Identities(only counts Identities on the field).\n\nAll allies deal +50% more Slash damage.\n\nBlade Lineage Identities: Skill 1 gains Coin Power +1. Single-Coin Skill 1 gains Coin Power +3.\n\n[Blade Lineage Mentor Meursault Only] 'Yield My Flesh' Skill Final Clash Power -12; 'To Claim Their Bones' Skill deals +50% damage.
   PL: Na początku tury uruchamia się, gdy jest co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu).\n\nWszyscy sojusznicy zadają +50% obrażeń Cięcia.\n\nTożsamości Rodu Ostrza: Umiejętność 1 zyskuje Moc Monet +1; jeżeli ta Umiejętność ma jedną monetę, zyskuje Moc Monet +3.\n\n[Wyłącznie dla Mentor Rodu Ostrza Meursault] Umiejętność „Oddam Ciało” zyskuje Moc Końcową Starcia -12, Umiejętność „Łamanie Kości” zadaje +50% obrażeń.

307. [AI · name] 낡은 도포
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2035].name
   EN: Old Dopo Robe
   PL: Stara Szata Dopo

308. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력 또는 특수 화상을 부여할 경우, 모든 적에게 <style="upgradeHighlight">[Combustion] 위력 4</style> 무작위로 나누어 부여.\n\n분노 완전 공명을 발동하였다면 전투 시작 시, 모든 적에게 <style="upgradeHighlight">[Combustion] 위력 6</style> 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19001].desc
   EN: When applying [Combustion] Potency or 'Unique Burn' to an enemy with [Combustion] or 'Unique Burn', randomly inflict a total of <style="upgradeHighlight">4 [Combustion] Potency</style> between all enemies.\n\nWhen activating Wrath Absolute Resonance, randomly inflict a total of <style="upgradeHighlight">6 [Combustion] Potency</style> between all enemies at Combat Start.
   PL: Gdy Umiejętność nakłada Moc [Combustion] lub Szczególne Podpalenie wroga w stanie [Combustion] lub 'Szczególnego Podpalenia', losowo dzieli <style="upgradeHighlight">4 Moc [Combustion]</style> między wszystkich wrogów.\n\nPrzy wywołaniu Pełnego Rezonansu Gniewu, na początku walki losowo dzieli <style="upgradeHighlight">6 Moc [Combustion]</style> między wszystkich wrogów.

309. [AI · name] 지옥나비의 꿈+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19001].name
   EN: Hellterfly’s Dream+
   PL: Sen Piekielnego Motyla+

310. [AI · desc] 전투 시작 시 <style="upgradeHighlight">[Combustion] 또는 특수 화상에 걸린 적 전체(환상체일 경우, 모든 부위)에게</style> [Combustion] 위력 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19003].desc
   EN: Combat Start: <style="upgradeHighlight">inflict 2 [Combustion] Potency on all enemies (or all Abnormality parts) with [Combustion] or 'Unique Burn'</style>.
   PL: Na początku walki <style="upgradeHighlight">nakłada 2 Moc [Combustion] na wszystkich wrogów (Anomalie — wszystkie Partie) w stanie [Combustion] lub 'Szczególnego Podpalenia'</style>.

311. [AI · name] 재에서 재로+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19003].name
   EN: Ashes to Ashes+
   PL: Z Popiołu w Popiół+

312. [AI · desc] <style="upgradeHighlight">[Laceration] 위력 또는 특수 출혈을 부여하는 스킬 또는 분노 속성의 스킬</style>을 사용하여 적에게 적중 시, 대상에게 <style="upgradeHighlight">[Laceration] 위력 5</style> 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19005].desc
   EN: When <style="upgradeHighlight">hitting an enemy with a Skill that inflicts [Laceration] Potency or 'Unique Bleed', or with a Wrath Affinity Skill</style>, <style="upgradeHighlight">inflict 5 [Laceration] Potency</style>.
   PL: Przy trafieniu wroga <style="upgradeHighlight">Umiejętnością nakładającą Moc [Laceration] lub Szczególne Krwawienie albo Umiejętnością atrybutu Gniewu</style>, nakłada <style="upgradeHighlight">5 Moc [Laceration]</style> na cel.

313. [AI · name] 상처붙이+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19005].name
   EN: Wound Clerid+
   PL: Wtapiacz Ran+

314. [AI · desc] [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 색욕 속성의 스킬을 사용하여 적에게 적중 시, 대상에게 <style="upgradeHighlight">[Combustion] 위력 4</style> 부여.\n\n턴 시작 시 [Combustion] 위력 20 이상을 보유한 적의 경우, [Combustion] 위력이 2배로 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19009].desc
   EN: When hitting an enemy with a Lust Affinity Skill or a Skill that inflicts [Combustion] Potency or 'Unique Burn', <style="upgradeHighlight">inflict 4 [Combustion] Potency</style>.\n\nTurn Start: If the enemy has 20+ [Combustion] Potency, (Current [Combustion] Potency on enemy) x2
   PL: Przy trafieniu wroga Umiejętnością nakładającą Moc [Combustion] lub Szczególne Podpalenie albo Umiejętnością atrybutu Żądzy, nakłada <style="upgradeHighlight">4 Moc [Combustion]</style> na cel.\n\nNa początku tury, jeżeli wróg ma 20+ Moc [Combustion], Moc [Combustion] rośnie 2 razy.

315. [AI · name] 작열우모+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19009].name
   EN: Fiery Down+
   PL: Żarzące Pióro+

316. [AI · desc] 턴 시작 시, 무작위 아군 하나가 [AttackDmgUp] 2 얻음.\n\n색욕 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 <style="upgradeHighlight">[AttackDmgUp] 2</style> 추가로 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19010].desc
   EN: Turn Start: apply 2 [AttackDmgUp] to a random ally.\n\nPrioritizes allies with Lust Affinity Attack Skills; <style="upgradeHighlight">apply 2 additional [AttackDmgUp]</style> to the said ally.
   PL: Na początku tury 1 losowy sojusznik zyskuje 2 [AttackDmgUp].\n\nPierwszeństwo mają sojusznicy z Umiejętnościami ataku atrybutu Żądzy; ta Tożsamość zyskuje dodatkowo <style="upgradeHighlight">2 [AttackDmgUp]</style>.

317. [AI · name] 블러디 가젯+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19010].name
   EN: Bloody Gadget+
   PL: Krwawy Gadżet+

318. [AI · desc] 스킬을 사용하여 적에게 적중 시 12 이상의 체력 피해를 입혔다면, 대상에게 <style="upgradeHighlight">[Burst] 위력 3</style> 부여.\n\n참격 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">[Burst] 위력 5</style> 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19013].desc
   EN: Whenever an ally deals 12+ HP damage to an enemy with a Skill, inflict <style="upgradeHighlight">3 [Burst] Potency</style> on target.\n\nWhen using a Slash Skill, inflict <style="upgradeHighlight">5 [Burst] Potency</style> instead.
   PL: Gdy Umiejętność zada wrogowi co najmniej 12 obrażeń HP, nakłada <style="upgradeHighlight">3 Moc [Burst]</style> na cel.\n\nUmiejętność Cięcia: efekt jest wzmocniony i nakłada <style="upgradeHighlight">5 Moc [Burst]</style>.

319. [AI · name] 부적 묶음+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19013].name
   EN: Talisman Bundle+
   PL: Plik Talizmanów+

320. [AI · desc] 흐트러짐 상태의 적에게 스킬을 사용하여 <style="upgradeHighlight">가하는 피해량 +12.5%.</style>\n\n진동 위력, 진동 횟수를 부여하거나, 진폭 변환, 진동 폭발, 진폭 얽힘 효과를 보유한 스킬 또는 나태 속성 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">피해량 +25%.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19015].desc
   EN: Skills deal <style="upgradeHighlight">+12.5% damage</style> to Staggered enemies.\n\nIf the Skill inflicts Tremor Potency, Tremor Count, triggers Amplitude Conversion, Tremor Burst, or Amplitude Entanglement, or if the Skill's Affinity was Sloth, deal <style="upgradeHighlight">+25% damage</style> instead.
   PL: Umiejętności zadają wrogom w stanie Oszołomienia <style="upgradeHighlight">+12.5% obrażeń</style>.\n\nJeżeli Umiejętność nakłada Moc Wstrząsu lub Licznik Wstrząsu, wywołuje Konwersję Amplitudy, Wybuch Wstrząsu lub Splątanie Amplitudy albo atrybut Lenistwa, zamiast tego zadaje <style="upgradeHighlight">+25% obrażeń</style>.

321. [AI · name] 고혈+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19015].name
   EN: Blood, Sweat, and Tears+
   PL: Krew, Pot i Łzy+

322. [AI · desc] 흐트러짐 상태가 아닌 적에게 탐식 속성 스킬을 사용하여 적중하였거나 또는 스킬 효과로 [Vibration] 위력을 부여할 경우, 모든 적(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Vibration] 위력 6</style> 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19016].desc
   EN: After hitting a non-Staggered enemy by using a Gluttony Affinity Skill, or inflicting [Vibration] Potency using Skill effects, randomly inflict a total of <style="upgradeHighlight">6 [Vibration] Potency</style> between all enemies(or all Abnormality parts).
   PL: Po trafieniu wroga niebędącego w stanie Oszołomienia Umiejętnością atrybutu Obżarstwa albo nakładaniu Moc [Vibration] efektem Umiejętności, losowo dzieli <style="upgradeHighlight">6 Moc [Vibration]</style> między wszystkich wrogów (w przypadku Anomalii — wszystkie Partie).

323. [AI · name] 초록빛 결실+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19016].name
   EN: Green Spirit+
   PL: Zielony Owoc+

324. [AI · desc] 턴 시작 시, <style="upgradeHighlight">무작위 적 둘</style>(환상체일 경우, 모든 부위)에게 [Burst] 위력 4 부여.\n\n탐식 완전 공명을 발동하였다면 전투 시작 시, 모든 적에게 <style="upgradeHighlight">[Burst] 위력 3</style> 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19018].desc
   EN: Turn Start: inflict 4 [Burst] Potency on <style="upgradeHighlight">2 random enemies</style>(or all Abnormality parts).\n\nWhen activating Gluttony Absolute Resonance, inflict <style="upgradeHighlight">3 [Burst] Potency</style> on all enemies at Combat Start.
   PL: Na początku tury nakłada 4 Moc [Burst] na <style="upgradeHighlight">dwóch losowych wrogów</style> (w przypadku Anomalii — wszystkie Partie).\n\nPrzy wywołaniu Pełnego Rezonansu Obżarstwa, na początku walki nakłada <style="upgradeHighlight">3 Moc [Burst]</style> na wszystkich wrogów.

325. [AI · name] 장미 면류관+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19018].name
   EN: Crown of Roses+
   PL: Korona z Róż+

326. [AI · desc] 턴 시작 시 흐트러짐 상태인 적들이 있을 경우, 대상은 흐트러짐 상태에서 풀려나는 대신 <style="upgradeHighlight">(10+흐트러짐 단계x5)만큼</style> <style="upgradeHighlight">[Laceration] 위력을 얻고 그 수치만큼 </style>이번 턴과 다음 턴 동안 대상에게 [AttackDown] 부여(동일한 적에게는 전투 당 1회 발동하며, 흐트러짐 상태에서 풀려나지 않는 특정 적에게는 발동하지 않음).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19020].desc
   EN: Turn Start: If there are Staggered enemies, un-Stagger enemies. Then, inflict <style="upgradeHighlight">(10 + Stagger LV x 5) [Laceration] Potency</style> and <style="upgradeHighlight">(10 + Stagger LV x 5)</style> [AttackDown] on them this turn and next turn. (Activates once per enemy per Encounter. Does not activate against certain enemies that do not recover from Stagger)
   PL: Na początku tury, jeżeli są wrogowie w stanie Oszołomienia, zamiast dochodzić do siebie z Oszołomienia otrzymują <style="upgradeHighlight">(10+poziom Oszołomienia x 5)</style> Moc [Laceration] oraz [AttackDown] równy tej wartości w tej i następnej turze (uruchamia się 1 raz na potyczkę na tego samego wroga; nie uruchamia się na szczególnych wrogach nie dochodzących do siebie z Oszołomienia).

327. [AI · name] 흰 목화+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19020].name
   EN: White Gossypium+
   PL: Białe Gossypium+

328. [AI · desc] 스킬 효과로 [Burst] 위력을 부여할 때마다 대상에게 <style="upgradeHighlight">[Burst] 위력 2</style>, [Burst] 횟수 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19023].desc
   EN: When inflicting [Burst] Potency with Skill effects, Inflict <style="upgradeHighlight">2 [Burst] Potency</style> and +1 [Burst] Count on target.
   PL: Za każdym razem, gdy Umiejętność nakłada Moc [Burst], nakłada <style="upgradeHighlight">2 Moc [Burst]</style> i 1 Licznika [Burst] na cel.

329. [AI · name] 벼락가지+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19023].name
   EN: Thunderbranch+
   PL: Gałąź Gromu+

330. [AI · desc] 타격 스킬 또는 오만 속성 스킬을 사용하여 적에게 적중 시, 대상에게 <style="upgradeHighlight">3만큼의 정신력 고정 피해를 입힘.</style>\n\n정신력이 0 미만인 아군이 <style="upgradeHighlight">가하는 피해량 +15%</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19027].desc
   EN: When hitting an enemy with a Blunt Skill or a Pride Affinity Skill, inflict <style="upgradeHighlight">3 fixed SP damage on target</style>.\n\nAllies with less than 0 SP deal <style="upgradeHighlight">+15% damage</style>.
   PL: Przy trafieniu wroga Umiejętnością Obuchową lub atrybutu Pychy, zadaje celowi <style="upgradeHighlight">3 obrażeń stałych Poczytalności</style>.\n\nSojusznicy z Poczytalnością poniżej 0 zadają <style="upgradeHighlight">+15% obrażeń</style>.

331. [AI · name] 가장 낮은 별+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19027].name
   EN: Lowest Star+
   PL: Najniższa Gwiazda+

332. [AI · desc] <style="upgradeHighlight">웨이브 첫 턴 시작 시</style>, 적 전체(환상체일 경우, 모든 부위)에게 [Vibration] 위력 4, [Vibration] 횟수 4 부여.\n\n질투 속성 스킬을 사용하여 적에게 적중 시, 대상에게 [Vibration] 위력 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19031].desc
   EN: <style="upgradeHighlight">First Turn Start of a wave:</style> inflict 4 [Vibration] Potency and 4 [Vibration] Count to all enemies (or all Abnormality parts)\n\nWhen hitting an enemy with an Envy Affinity Skill, inflict 2 [Vibration] Potency on target.
   PL: <style="upgradeHighlight">Na pierwszym początku tury fali</style> nakłada 4 Moc [Vibration] i 4 Liczniki [Vibration] na wszystkich wrogów (w przypadku Anomalii — wszystkie Partie).\n\nPrzy trafieniu wroga Umiejętnością atrybutu Zazdrości, nakłada 2 Moc [Vibration] na cel.

333. [AI · name] 닉시 다이버전스+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19031].name
   EN: Nixie Divergence+
   PL: Dywergencja Nixie+

334. [AI · desc] 턴 시작 시, 적 전체에게 <style="upgradeHighlight">4만큼 질투 피해</style>를 입힘.\n\n대상의 <style="upgradeHighlight">체력이 50% 미만이면</style> [ResultReduction] 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19035].desc
   EN: Turn Start: deal <style="upgradeHighlight">4 fixed Envy Affinity damage</style> to all enemies.\n\nInflict 1 [ResultReduction] to enemies with <style="upgradeHighlight">50% or less HP</style>.
   PL: Na początku tury zadaje <style="upgradeHighlight">4 obrażeń stałych atrybutu Zazdrości</style> wszystkim wrogom.\n\nNakłada 1 [ResultReduction] na celów z <style="upgradeHighlight">HP 50% lub mniejszym</style>.

335. [AI · name] 저주 인형+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19035].name
   EN: Voodoo Doll+
   PL: Laleczka Voodoo+

336. [AI · desc] 집중 전투 방식이 아닌 전투 스테이지 입장 시, 모든 적에게 <style="upgradeHighlight">최대 체력 25%만큼</style> 고정 피해를 입힘.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19036].desc
   EN: At the start of a non-Focused Encounter, all enemies <style="upgradeHighlight">take fixed damage equal to 25% of their Max HP</style>.
   PL: Na początku spotkania innego niż potyczki skupione zadaje wszystkim wrogom obrażenia stałe równe <style="upgradeHighlight">25% Maks. HP</style>.

337. [AI · name] 카르밀라+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19036].name
   EN: Carmilla+
   PL: Carmilla+

338. [AI · desc] 아군이 스킬 효과로 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여할 때마다 해당 인격이 다음 턴에 공격 레벨이 1 증가 <style="upgradeHighlight">(최대 4)</style>.\n\n우울 또는 분노 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [Sinking] 위력 또는 [Sinking] 횟수를 부여할 때마다 다음 턴에 공격 레벨이 2 증가 <style="upgradeHighlight">(최대 5)</style>.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19041].desc
   EN: Whenever an ally inflicts [Sinking] Potency, Count, or 'Unique Sinking' on enemies with Skill Effects, the ally gains 1 'Offense Level' next turn. <style="upgradeHighlight">(Max 4)</style>\n\nAllies with Gloom or Wrath Affinity Attack Skills, upon inflicting [Sinking] Potency or Count on enemies with Skill Effects, gain 2 'Offense Level' next turn instead. <style="upgradeHighlight">(Max 5)</style>
   PL: Za każdym razem, gdy sojusznik nakłada na wroga Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie efektem Umiejętności, ta Tożsamość zyskuje Poziom Ataku +1 na następną turę <style="upgradeHighlight">(maks. 4)</style>.\n\nSojusznicy z Umiejętnościami ataku atrybutu Posępności lub Gniewu: przy każdym nałożeniu Moc [Sinking] lub Licznika [Sinking] zyskują zamiast tego Poziom Ataku +2 na następną turę <style="upgradeHighlight">(maks. 5)</style>.

339. [AI · name] 적색 지령+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19041].name
   EN: Red Order+
   PL: Czerwony Rozkaz+

340. [AI · desc] 아군이 스킬 효과로 적에게 부여하는 [Laceration] 위력 수치가 2배로 적용.\n\n턴 종료 시 [Laceration] 또는 특수 출혈에 걸린 적들이 다음 턴에 <style="upgradeHighlight">속도가 3만큼 감소.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19042].desc
   EN: Against enemies, allies inflict x2 [Laceration] Potency with Skill effects.\n\nTurn End: enemies with [Laceration] or 'Unique Bleed' lose <style="upgradeHighlight">3</style> Speed next turn.
   PL: Sojusznicy nakładają na wrogów 2 razy mocniej Moc [Laceration] efektami Umiejętności.\n\nNa koniec tury wrogowie z [Laceration] lub 'Szczególnym Krwawieniem' tracą <style="upgradeHighlight">3</style> Szybkości na następną turę.

341. [AI · name] 연기와 철조망+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19042].name
   EN: Smokes and Wires+
   PL: Dym i Druty+

342. [AI · desc] <style="upgradeHighlight">분노 공명을 발동하였거나</style> [Charge] 횟수 또는 특수 충전을 획득하거나 부여하는 스킬을 사용할 경우, 다음 턴 시작 시 모든 아군이 [Charge] 횟수 3 증가 (턴 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19043].desc
   EN: When activating <style="upgradeHighlight">Wrath Resonance</style> or using a Skill that gains or applies [Charge] Count or 'Unique Charge', all allies gain +3 [Charge] Count at the next Turn Start. (Once per turn)
   PL: Przy <style="upgradeHighlight">Rezonansie Gniewu</style> albo użyciu Umiejętności zyskującej lub nakładającej Licznik [Charge] lub Szczególne Ładowanie, wszyscy sojusznicy zyskują +3 Liczniki [Charge] na początku następnej tury (1 raz na turę).

343. [AI · name] 사원증+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19043].name
   EN: Employee Card+
   PL: Karta Pracownika+

344. [AI · desc] 스킬을 사용하여 적에게 적중 시, 다음 턴에 대상에게 [Vibration] 위력 1 부여.\n\n분노 속성 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">[Vibration] 위력 3 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19044].desc
   EN: When hitting an enemy with a Skill, inflict 1 [Vibration] Potency next turn.\n\nIf the Skill's Affinity was Wrath, inflict <style="upgradeHighlight">3 [Vibration] Potency instead</style>.
   PL: Przy trafieniu wroga Umiejętnością, nakłada 1 Moc [Vibration] na cel na następną turę.\n\nUmiejętność atrybutu Gniewu: zamiast tego nakłada <style="upgradeHighlight">3 Moc [Vibration]</style>.

345. [AI · name] 진동형 팔찌+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19044].name
   EN: Oscillating Bracelet+
   PL: Oscylująca Bransoletka+

346. [AI · desc] 턴 종료 시, [Combustion] 상태인 적에게 대상이 보유한 [Combustion] 횟수의 절반 만큼을 소모하여 ([Combustion] 위력 x 소모한 [Combustion] 횟수)만큼 추가 분노 피해를 입힘. <style="upgradeHighlight">(화상 횟수 최대 7 소모)</style>\n\n불꽃의 편린 효과로 소모한 [Combustion] 횟수만큼, 다음 턴 동안 대상의 방어 레벨이 감소 <style="upgradeHighlight">(최대 5).</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19045].desc
   EN: Turn End: consume half of [Combustion] Count on enemies with [Combustion] to deal ([Combustion] Potency x consumed [Combustion] Count) bonus Wrath damage. <style="upgradeHighlight">(can consume up to 7 [Combustion] Count)</style>\n\nTargets lose ([Combustion] Count consumed by Glimpse of Flames) Defense Levels for the next turn. <style="upgradeHighlight">(max 5)</style>
   PL: Na koniec tury, wrogom w stanie [Combustion] zużywa połowę ich Liczników [Combustion], zadając dodatkowe obrażenia Gniewu (Moc [Combustion] x zużyte Liczniki [Combustion]). <style="upgradeHighlight">(zużywa maks. 7 Liczników [Combustion])</style>\n\nNa następną turę cel traci Poziom Obrony równy Licznikom [Combustion] zużytym przez Ułamek Płomienia <style="upgradeHighlight">(maks. 5)</style>.

347. [AI · name] 불꽃의 편린+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19045].name
   EN: Glimpse of Flames+
   PL: Ułamek Płomienia+

348. [AI · desc] 턴 종료 시, 모든 적에게 <style="upgradeHighlight">(현재 속도 +1)만큼</style> [Burst] 위력을 부여.\n\n색욕 완전 공명을 발동하였다면 전투 시작 시, 무작위 적 하나에게 <style="upgradeHighlight">[Burst] 위력 4</style>, [Burst] 횟수 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19047].desc
   EN: Turn End: Inflict [Burst] Potency on all enemies equal to <style="upgradeHighlight">(their current Speed values + 1)</style>.\n\nWhen activating Lust Absolute Resonance, apply <style="upgradeHighlight">4 [Burst] Potency</style> and +3 [Burst] Count to a random enemy at Combat Start.
   PL: Na koniec tury nakłada Moc [Burst] równą <style="upgradeHighlight">(ich bieżącej Szybkości + 1)</style> wszystkim wrogom.\n\nPrzy wywołaniu Pełnego Rezonansu Żądzy, na początku walki nakłada <style="upgradeHighlight">4 Moc [Burst]</style> i 3 Liczniki [Burst] na losowego wroga.

349. [AI · name] 가시 올가미+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19047].name
   EN: Barbed Lasso+
   PL: Kolczaste Lasso+

350. [AI · desc] 스킬 효과로 [Laceration] 위력 또는 특수 출혈을 부여할 때마다 대상에게 <style="upgradeHighlight">[Laceration] 위력 2</style>, [Laceration] 횟수 1 부여.\n\n색욕 속성 스킬을 사용할 경우, 효과가 강화되어 [Laceration] 위력 3, [Laceration] 횟수 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19048].desc
   EN: When inflicting [Laceration] Potency or 'Unique Bleed' with Skill effects, inflict <style="upgradeHighlight">2 [Laceration] Potency</style> and +1 [Laceration] Count.\n\nIf the Skill's Affinity was Lust, inflict 3 [Laceration] Potency and +1 [Laceration] Count instead.
   PL: Za każdym razem, gdy Umiejętność nakłada Moc [Laceration] lub Szczególne Krwawienie, nakłada <style="upgradeHighlight">2 Moc [Laceration]</style> i 1 Licznika [Laceration] na cel.\n\nUmiejętność atrybutu Żądzy: zamiast tego nakłada 3 Moc [Laceration] i 1 Licznika [Laceration].

351. [AI · name] 녹슨 커터 나이프+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19048].name
   EN: Rusted Cutting Knife+
   PL: Zardzewiały Nóż+

352. [AI · desc] [Sinking] 위력 또는 특수 침잠을 부여하는 스킬을 사용하여 적에게 적중 시 체력 피해를 입혔다면, 턴 종료 시 대상에게 [Sinking] 위력 3, [Sinking] 횟수 2 부여 (동일한 적에게는 턴 당 1회 발동).\n\n<style="upgradeHighlight">우울 또는 색욕 공명을 발동하였다면</style> 전투 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 [Sinking] 위력 2, [Sinking] 횟수 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19049].desc
   EN: When hitting and dealing HP damage to an enemy with a Skill that inflicts [Sinking] Potency or 'Unique Sinking', inflict 3 [Sinking] Potency and +2 [Sinking] Count at Turn End. (Once per enemy per turn)\n\nWhen <style="upgradeHighlight">activating Gloom or Lust Resonance</style>, inflict 2 [Sinking] Potency and +3 [Sinking] Count to all enemies(for Abnormalities, a random Part) at Combat Start.
   PL: Przy zadaniu obrażeń HP trafieniu wroga Umiejętnością nakładającą Moc [Sinking] lub Szczególne Zatonięcie, na koniec tury nakłada 3 Moc [Sinking] i 2 Liczniki [Sinking] na cel (uruchamia się 1 raz na turę na tego samego wroga).\n\nPrzy wywołaniu <style="upgradeHighlight">Rezonansu Posępności lub Żądzy</style>, na początku walki nakłada 2 Moc [Sinking] i 3 Liczniki [Sinking] wszystkim wrogom (w przypadku Anomalii — losowa Partia).

353. [AI · name] 가시밭길+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19049].name
   EN: Thorny Path+
   PL: Kolczasta Ścieżka+

354. [AI · desc] <style="upgradeHighlight">웨이브 첫 턴 시작 시</style>, 모든 적(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Laceration] 위력 2</style>, [Laceration] 횟수 15 부여.\n\n턴 시작 시 [Laceration] 상태인 적의 공격 레벨과 방어 레벨이 이번 턴 동안 ([Laceration] 위력 / 3)만큼 감소 ([Laceration] 위력 30 스택 시, 효과 최대).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19050].desc
   EN: <style="upgradeHighlight">First Turn Start of a wave</style>: inflict <style="upgradeHighlight">2 [Laceration] Potency</style> and +15 [Laceration] Count to all enemies (or all Abnormality parts).\n\nTurn Start: enemies with [Laceration] lose ([Laceration] Potency/3) 'Offense Level' and 'Defense Level' for the turn. (Maxes out at 30 [Laceration] Potency stack)
   PL: <style="upgradeHighlight">Na pierwszym początku tury fali</style> nakłada <style="upgradeHighlight">2 Moc [Laceration]</style> i 15 Liczników [Laceration] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa początku tury wrogowie w stanie [Laceration] tracą Poziom Ataku i Poziom Obrony równy (Moc [Laceration]/3) w tej turze (efekt osiąga maksimum przy 30 Mocy [Laceration]).

355. [AI · name] 붉게 물든 목화+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19050].name
   EN: Red-stained Gossypium+
   PL: Poplamione Krwią Gossypium+

356. [AI · desc] 아군이 스킬 효과로 획득하는 [Breath] 위력 수치가 1.5배로 적용.\n\n<style="upgradeHighlight">아군이 적을 처치하였다면</style>, 다음 턴 시작 시 <style="upgradeHighlight">[Breath] 위력 3</style>, [Breath] 횟수 2 얻음 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19051].desc
   EN: Allies gain 1.5x [Breath] Potency from Skill effects.\n\n<style="upgradeHighlight">When an ally defeats an enemy</style>, they gain <style="upgradeHighlight">3 [Breath] Potency</style> and +2 [Breath] Count at the next Turn Start. (Once per turn)
   PL: Moc [Breath] zyskiwana przez sojuszników efektami Umiejętności działa 1.5 razy mocniej.\n\n<style="upgradeHighlight">Gdy sojusznik pokona wroga</style>, na początku następnej tury zyskuje <style="upgradeHighlight">3 Moc [Breath]</style> i 2 Liczniki [Breath] (1 raz na turę).

357. [AI · name] 돌무덤+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19051].name
   EN: Stone Tomb+
   PL: Kamienny Grób+

358. [AI · desc] 턴 시작 시, 무작위 아군 둘이 <style="upgradeHighlight">[Charge] 횟수 3 증가 </style>(스킬을 사용하여 [Charge] 횟수 또는 특수 충전을 획득하는 인격을 우선으로 지정).\n\n<style="upgradeHighlight">나태 공명을 발동하였다면</style> 전투 시작 시, 무작위 아군 중 한 명이 [Charge] 횟수 3 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19052].desc
   EN: Turn Start: two random allies gain <style="upgradeHighlight">+3 [Charge] Count</style>. (Prioritizes Identities with Skills that gain [Charge] Count or 'Unique Charge')\n\nWhen <style="upgradeHighlight">activating Sloth Resonance</style>, one random ally gains +3 [Charge] Count at Combat Start.
   PL: Na początku tury dwóch losowych sojuszników zyskuje <style="upgradeHighlight">+3 Liczniki [Charge]</style> (pierwszeństwo mają Tożsamości z Umiejętnościami zyskującymi Licznik [Charge] lub Szczególne Ładowanie).\n\nPrzy wywołaniu <style="upgradeHighlight">Rezonansu Lenistwa</style>, na początku walki 1 losowy sojusznik zyskuje +3 Liczniki [Charge].

359. [AI · name] 휴대용 전지 소켓+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19052].name
   EN: Portable Battery Socket+
   PL: Przenośne Gniazdo Baterii+

360. [AI · desc] 웨이브 첫 턴 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 <style="upgradeHighlight">[Combustion] 위력 6, [Combustion] 횟수 3 부여.</style>\n\n나태 완전 공명을 발동하였다면 전투 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 <style="upgradeHighlight">[Combustion] 위력 4</style>, [Combustion] 횟수 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19053].desc
   EN: First Turn Start of a wave: inflict <style="upgradeHighlight">6 [Combustion] Potency and +3 [Combustion] Count</style> to all enemies. (for Abnormalities, one Part)\n\nWhen activating Sloth Absolute Resonance, inflict <style="upgradeHighlight">4 [Combustion] Potency</style> and +2 [Combustion] Count to all enemies (for Abnormalities, one Part) at Combat Start.
   PL: Na pierwszym początku tury fali nakłada <style="upgradeHighlight">6 Moc [Combustion] i 3 Liczniki [Combustion]</style> wszystkim wrogom (w przypadku Anomalii — losowa Partia).\n\nPrzy wywołaniu Pełnego Rezonansu Lenistwa, na początku walki nakłada <style="upgradeHighlight">4 Moc [Combustion]</style> i 2 Liczniki [Combustion] wszystkim wrogom (w przypadku Anomalii — losowa Partia).

361. [AI · name] 먼지에서 먼지로+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19053].name
   EN: Dust to Dust+
   PL: Z Pyłu w Pył+

362. [AI · desc] 턴 시작 시, 모든 적(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Vibration] 위력을 (3 + 현재 턴 x 2) 부여, [Vibration] 횟수 3 부여.</style>\n\n턴 종료 시, 모든 적(환상체일 경우, 모든 부위)에게 [VibrationExplosion] 효과 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19055].desc
   EN: Turn Start: inflict <style="upgradeHighlight">(3 + Current Turn Count x 2) [Vibration] Potency and +3 [Vibration] Count</style> on all enemies (or all Abnormality parts).\n\nTurn End: trigger [VibrationExplosion] on all enemies (or all Abnormality parts).
   PL: Na początku tury nakłada <style="upgradeHighlight">(3 + bieżąca tura x 2) Moc [Vibration] i 3 Liczniki [Vibration]</style> wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa koniec tury wywołuje [VibrationExplosion] na wszystkich wrogach (w przypadku Anomalii — wszystkie Partie).

363. [AI · name] 폭우+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19055].name
   EN: Downpour+
   PL: Ulewa+

364. [AI · desc] 턴 시작 시, 적 전체(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Burst] 위력 4</style>, [Burst] 횟수 3 부여.\n\n턴 종료 시, 모든 적(환상체일 경우, 모든 부위)이 (파열 위력 x 파열 횟수)만큼 탐식 피해를 입음. <style="upgradeHighlight">(파열 횟수 최대 7까지 적용)</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19060].desc
   EN: Turn Start: inflict <style="upgradeHighlight">4 [Burst] Potency</style> and +3 [Burst] Count on all enemies. (or all Abnormality Parts)\n\nTurn End: Inflict ([Burst] Potency x [Burst] Count) Gluttony damage to all enemies. (for Abnormalities, all Parts) <style="upgradeHighlight">(counts up to 7 Rupture Count)</style>
   PL: Na początku tury nakłada <style="upgradeHighlight">4 Moc [Burst]</style> i 3 Liczniki [Burst] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa koniec tury wszyscy wrogowie (w przypadku Anomalii — wszystkie Partie) otrzymują obrażenia Obżarstwa równe (Moc Rozdarcia x Liczniki Rozdarcia) <style="upgradeHighlight">(liczy do 7 Liczników Rozdarcia)</style>.

365. [AI · name] 쾌감+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19060].name
   EN: Thrill+
   PL: Ekscytacja+

366. [AI · desc] 턴 종료 시, [Charge] 횟수와 특수 충전을 합하여 7 이상 보유한 아군이 다음 턴에 <style="upgradeHighlight">[Agility] 2 얻음.</style>\n\n우울 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 다음 턴에 <style="upgradeHighlight">[Agility] 3</style>, [ResultEnhancement] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19062].desc
   EN: Turn End: allies with 7+ ([Charge] Count + 'Unique Charge') gain <style="upgradeHighlight">2 [Agility] next turn.</style>\n\nIf the ally has Gloom Affinity Skills, gain <style="upgradeHighlight">3 [Agility]</style> and 1 [ResultEnhancement] next turn instead.
   PL: Koniec tury: sojusznicy z łącznie 7+ Liczników [Charge] i Szczególnego Ładowania zyskują <style="upgradeHighlight">2 [Agility] na następną turę.</style>\n\nSojusznicy z Umiejętnościami ataku Posępności: zamiast tego zyskują <style="upgradeHighlight">3 [Agility]</style> i 1 [ResultEnhancement] na następną turę.

367. [AI · name] 이력서+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19062].name
   EN: Curriculum Vitae+
   PL: Życiorys+

368. [AI · desc] 전투 시작 시, 무작위 아군 하나가 <style="upgradeHighlight">[Breath] 위력 4 얻음</style> (공격 스킬을 사용하여 [Breath] 횟수를 획득하는 인격을 우선으로 지정).\n\n우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 <style="upgradeHighlight">[Breath] 위력 4 얻고 [Breath] 횟수 3 증가.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19063].desc
   EN: Combat Start: a random ally gains <style="upgradeHighlight">4 [Breath] Potency</style>. (Prioritizes Identities with Attack Skills that gain [Breath] Counts)\n\nPrioritizes allies with Gloom Affinity Attack Skills; those allies gain <style="upgradeHighlight">4 [Breath] Potency and +3 [Breath] Count.</style>
   PL: Na początku walki 1 losowy sojusznik zyskuje <style="upgradeHighlight">4 Moc [Breath]</style> (pierwszeństwo mają Tożsamości z Umiejętnościami ataku zyskującymi Liczniki [Breath]).\n\nPierwszeństwo mają sojusznicy z Umiejętnościami ataku atrybutu Posępności; ci sojusznicy zyskują <style="upgradeHighlight">4 Moc [Breath] i +3 Liczniki [Breath].</style>

369. [AI · name] 추억의 펜던트+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19063].name
   EN: Pendant of Nostalgia+
   PL: Wisiorek Nostalgii+

370. [AI · desc] <style="upgradeHighlight">정신력이 0 미만인 적에게 입히는 피해량 40% 증가.</style>\n\n[Sinking] 위력을 부여하거나 횟수를 증가시키는 스킬일 경우, 추가로 피해량 10% 증가 (특수 <noparse>침잠</noparse> 포함)\n\n정신력이 없는 적에게 [Sinking] 효과가 적용될 경우, 우울 속성 피해를 입히는 대신 이를 포함한 죄악 속성 중 가장 효과적인 속성 피해로 변경.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19065].desc
   EN: <style="upgradeHighlight">Deal +40% damage against enemies with less than 0 SP.</style>\n\nIf the Skill inflicts [Sinking] Potency or Count(including 'Unique Sinking'), deal +10% damage in addition to the above.\n\nWhen [Sinking]'s effect applies to enemies that are Non-SP Units, the Affinity of the damage inflicted changes to whatever is the most effective.
   PL: <style="upgradeHighlight">Zadaje +40% obrażeń wrogom z Poczytalnością poniżej 0.</style>\n\nJeżeli Umiejętność nakłada Moc [Sinking] lub zwiększa Licznik [Sinking] (wliczając Szczególne <noparse>Zatonięcie</noparse>), zadaje dodatkowo +10% obrażeń.\n\nGdy efekt [Sinking] aplikuje się na wrogów bez Poczytalności, zamiast obrażeń Posępności zadaje obrażenia najbardziej efektywnego atrybutu z atrybutów Grzechów zawierających Posępność.

371. [AI · name] 미적 감각+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19065].name
   EN: Artistic Sense+
   PL: Wyczucie Sztuki+

372. [AI · desc] <style="upgradeHighlight">웨이브 첫 턴 시작 시</style>, 모든 아군이 <style="upgradeHighlight">[Breath] 위력 5</style> 얻고 [Breath] 횟수 4 증가.\n\n오만 완전 공명을 발동하였다면 전투 시작 시, 모든 아군이 <style="upgradeHighlight">[Breath] 위력 3 얻고</style> [Breath] 횟수 2 증가.\n- [중첩 발동 불가] 흉통 료슈 E.G.O의 패시브 「숨」 발동 시, 이 효과가 발동하지 않음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19066].desc
   EN: <style="upgradeHighlight">First Turn Start of a wave</style>: All allies gain <style="upgradeHighlight">5 [Breath] Potency</style> and +4 [Breath] Count.\n\nWhen activating Pride Absolute Resonance, all allies gain <style="upgradeHighlight">3 [Breath] Potency</style> and +2 [Breath] Count.\n- [Cannot Stack] When Thoracalgia Ryōshū E.G.O Passive 「Breath」 activates, this effect does not activate
   PL: <style="upgradeHighlight">Na pierwszym początku tury fali</style> wszyscy sojusznicy zyskują <style="upgradeHighlight">5 Moc [Breath]</style> i +4 Liczniki [Breath].\n\nPrzy wywołaniu Pełnego Rezonansu Pychy, na początku walki wszyscy sojusznicy zyskują <style="upgradeHighlight">3 Moc [Breath]</style> i +2 Liczniki [Breath].\n- [Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O 「Oddech」 Tożsamości Torakalgia Ryōshū

373. [AI · name] 네뷸라이저+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19066].name
   EN: Nebulizer+
   PL: Nebulizator+

374. [AI · desc] 턴 시작 시, <style="upgradeHighlight">[Charge] 횟수와 특수 충전을 합하여 3 이상</style> 보유한 아군이 [AttackDmgUp] 1 얻음.\n\n오만 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [AttackDmgUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19069].desc
   EN: Turn Start: allies with <style="upgradeHighlight">3+ ([Charge] Count + 'Unique Charge')</style> gain 1 [AttackDmgUp].\n\nIf the ally has Pride Affinity Attack Skills, gain 2 [AttackDmgUp] instead.
   PL: Na początku tury sojusznicy z łącznie <style="upgradeHighlight">3+ Liczników [Charge] i Szczególnego Ładowania</style> zyskują 1 [AttackDmgUp].\n\nSojusznicy z Umiejętnościami Pychy: zamiast tego zyskują 2 [AttackDmgUp].

375. [AI · name] 손목 보호대+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19069].name
   EN: Wrist Guards+
   PL: Ochraniacze Nadgarstków+

376. [AI · desc] 아군이 치명타로 가하는 피해량이 1.2배에서 <style="upgradeHighlight">2배로 증가.</style>\n\n치명타가 발생하여 [Breath] 횟수를 소모하였을 경우, 해당 인격이 다음 턴에 <style="upgradeHighlight">[AttackUp] 12 얻음</style> (인격 별로 턴 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19070].desc
   EN: Increase the allies' Critical Hit damage multiplier from x1.2 to <style="upgradeHighlight">x2.</style>\n\nIf a Critical Hit consumed [Breath] Count, the ally gains <style="upgradeHighlight">12 [AttackUp]</style> next turn. (activates once per Identity, per turn)
   PL: Mnożnik obrażeń Krytyki sojuszników rośnie z 1.2 do <style="upgradeHighlight">2.</style>\n\nJeżeli Krytyka zużyła Liczniki [Breath], ta Tożsamość zyskuje <style="upgradeHighlight">12 [AttackUp]</style> na następną turę (uruchamia się 1 raz na turę na Tożsamość).

377. [AI · name] 명경지수+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19070].name
   EN: Clear Mirror, Calm Water+
   PL: Czyste Lustro, Cicha Woda+

378. [AI · desc] 스테이지 시작 시, 모든 아군의 <style="upgradeHighlight">[Charge] 횟수 4 증가.</style>\n\n질투 속성 공격 스킬을 보유하고 있는 아군이 전투에 둘 이상 참여한 경우, 효과가 강화되어 모든 아군의 <style="upgradeHighlight">[Charge] 횟수 6 증가.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19072].desc
   EN: Encounter Start: all allies gain <style="upgradeHighlight">+4 [Charge] Count.</style>\n\nIf two or more participating allies have Envy Affinity Attack Skills, all allies gain <style="upgradeHighlight">+6 [Charge] Count</style> instead.
   PL: Na początku spotkania wszyscy sojusznicy zyskują <style="upgradeHighlight">+4 Liczniki [Charge].</style>\n\nPrzy 2+ sojusznikach z Umiejętnościami ataku Zazdrości w potyczce, zamiast tego wszyscy zyskują <style="upgradeHighlight">+6 Liczniki [Charge].</style>

379. [AI · name] 피뢰침+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19072].name
   EN: Lightning Rod+
   PL: Piorunochron+

380. [AI · desc] 스킬 효과로 [Breath] 위력을 획득할 때마다 대상이 <style="upgradeHighlight">[Breath] 위력 2, [Breath] 횟수 2 얻음.</style>\n\n질투 속성 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">[Breath] 위력 3, [Breath] 횟수 3 얻음.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19073].desc
   EN: When gaining [Breath] Potency from Skill effects, gain <style="upgradeHighlight">2 [Breath] Potency and +2 [Breath] Count</style>.\n\nIf the Skill's Affinity was Envy, the ally <style="upgradeHighlight">gains 3 [Breath] Potency and +3 [Breath] Count</style> instead.
   PL: Za każdym razem, gdy cel zyskuje Moc [Breath] efektem Umiejętności, zyskuje <style="upgradeHighlight">2 Moc [Breath] i 2 Liczniki [Breath].</style>\n\nUmiejętność atrybutu Zazdrości: zamiast tego zyskuje <style="upgradeHighlight">3 Moc [Breath] i 3 Liczniki [Breath].</style>

381. [AI · name] 엔도르핀 키트+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19073].name
   EN: Endorphin Kit+
   PL: Zestaw Endorfin+

382. [AI · desc] 전투 시작 시, 정신력이 0 미만인 모든 적(환상체일 경우, 무작위 부위 하나)에게 <style="upgradeHighlight">[Sinking] 위력 3 부여.</style>\n\n질투 속성 스킬을 사용할 때마다 다음 턴에 모든 적(환상체일 경우, 무작위 부위 하나)에게 <style="upgradeHighlight">[Sinking] 위력 2</style> 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19074].desc
   EN: Combat Start: Inflict <style="upgradeHighlight">3 [Sinking] Potency</style> on all enemies with less than 0 SP. (for Abnormalities, one random part)\n\nFor each Envy Affinity Skill used, randomly inflict <style="upgradeHighlight">2 [Sinking] Potency</style> between all enemies next turn. (for Abnormalities, one random part)
   PL: Na początku walki nakłada <style="upgradeHighlight">3 Moc [Sinking]</style> wszystkich wrogów z Poczytalnością poniżej 0 (w przypadku Anomalii — losowa Partia).\n\nZa każdą używaną Umiejętność atrybutu Zazdrości, na następną turę losowo dzieli <style="upgradeHighlight">2 Moc [Sinking]</style> między wszystkich wrogów (w przypadku Anomalii — losowa Partia).

383. [AI · name] 머리 없는 초상화+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19074].name
   EN: Headless Portrait+
   PL: Portret Bez Głowy+

384. [AI · desc] [Charge] 횟수 최대치 +10.\n\n스테이지 시작 시, 모든 아군의 <style="upgradeHighlight">[Charge] 횟수 6 증가.</style>\n\n턴 시작 시, 모든 아군의 [Charge] 횟수 <style="upgradeHighlight">3</style> 증가.\n\n[1번 편성 전용 효과] 스테이지 시작시, [ChoSuperCharge] <style="upgradeHighlight">10</style> 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19075].desc
   EN: Max [Charge] Count +10.\n\nEncounter Start: All allies gain <style="upgradeHighlight">+6 [Charge] Count.</style>\n\nTurn Start: All allies gain +<style="upgradeHighlight">3</style> [Charge] Count.\n\n[#1 Deployed Identity Exclusive Effect] Encounter Start: gain <style="upgradeHighlight">10</style> [ChoSuperCharge]
   PL: Maksymalne Liczniki [Charge] +10.\nNa początku spotkania wszyscy sojusznicy zyskują <style="upgradeHighlight">+6 Liczniki [Charge].</style>\nNa początku tury wszyscy sojusznicy zyskują +<style="upgradeHighlight">3</style> Liczniki [Charge].\n[Efekt wyłącznie na Przydziale #1] Na początku spotkania zyskuje <style="upgradeHighlight">10</style> [ChoSuperCharge]

385. [AI · name] 충전식 장갑+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19075].name
   EN: Charge-type Gloves+
   PL: Rękawice Ładunkowe+

386. [AI · desc] 획득 시, 편성 인격의 <style="upgradeHighlight">레벨 7 증가.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19082].desc
   EN: Upon Acquisition: All Deployed Identities <style="upgradeHighlight">gain 7 Levels</style>
   PL: Przy zdobyciu: Poziom Tożsamości w Przydziale <style="upgradeHighlight">zwiększa się o 7.</style>

387. [AI · name] 인연 조각+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19082].name
   EN: Piece of Relationship+
   PL: Fragment Więzi+

388. [AI · desc] 턴 종료 시, [Vibration] 위력을 <style="upgradeHighlight">8</style> 이상 보유한 적(환상체일 경우, 해당 부위)에게 다음 턴에 [Binding] 2, <style="upgradeHighlight">[DefenseDown] 2</style> 부여. 대상이 [Vibration] 위력을 <style="upgradeHighlight">15</style> 이상 보유한 경우, 효과가 강화되어 [Binding] 2, [Paralysis] 1, <style="upgradeHighlight">[DefenseDown] 2</style> 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19086].desc
   EN: Turn End: Inflict 2 [Binding] and <style="upgradeHighlight">2 [DefenseDown]</style> to enemies (for Abnormalities, their Parts) with <style="upgradeHighlight">8</style>+ [Vibration] Potency.\n\nIf the target has <style="upgradeHighlight">15</style>+ [Vibration] Potency, apply 2 [Binding], 1 [Paralysis], <style="upgradeHighlight">and 2 [DefenseDown]</style> instead.
   PL: Na koniec tury nakłada 2 [Binding] i <style="upgradeHighlight">2 [DefenseDown]</style> na następną turę wrogom (w przypadku Anomalii — ich Partie) z Mocą [Vibration] co najmniej <style="upgradeHighlight">8</style>. Jeżeli cel ma Moc [Vibration] co najmniej <style="upgradeHighlight">15</style>, zamiast tego nakłada 2 [Binding], 1 [Paralysis] i <style="upgradeHighlight">2 [DefenseDown]</style>.

389. [AI · name] 잔향+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19086].name
   EN: Reverberation+
   PL: Pogłos+

390. [AI · desc] [Combustion] 효과로 적을 처치하였다면 다음 턴 시작 시, [Combustion] 위력을 부여하는 스킬을 보유한 아군 인격 둘이 <style="upgradeHighlight">[AttackDmgUp] 2 얻음.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19087].desc
   EN: After defeating an enemy with a [Combustion] effect, 2 allies with Skills that inflict [Combustion] Potency gains <style="upgradeHighlight">2 [AttackDmgUp]</style> at the next Turn Start.
   PL: Gdy efekt [Combustion] pokona wroga, na początku następnej tury 2 Tożsamości sojuszników z Umiejętnościami nakładającymi Moc [Combustion] zyskują <style="upgradeHighlight">2 [AttackDmgUp].</style>

391. [AI · name] 타오르는 지성+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19087].name
   EN: Burning Intellect+
   PL: Płonący Intelekt+

392. [AI · desc] 스킬을 사용하여 적에게 적중 시 12 이상의 체력 피해를 입혔다면, 대상에게 <style="upgradeHighlight">[Laceration] 위력 3 부여.</style>\n\n참격 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">[Laceration] 위력 5 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19089].desc
   EN: When hitting and dealing 12+ HP damage to an enemy with a Skill, inflict <style="upgradeHighlight">3 [Laceration] Potency</style> on target.\n\nWhen using a Slash Skill, inflict <style="upgradeHighlight">5 [Laceration] Potency</style> instead.
   PL: Przy zadaniu co najmniej 12 obrażeń HP trafieniu wroga Umiejętnością, nakłada <style="upgradeHighlight">3 Moc [Laceration]</style> na cel.\n\nUmiejętność Cięcia: zamiast tego nakłada <style="upgradeHighlight">5 Moc [Laceration]</style>.

393. [AI · name] 녹슨 입마개+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19089].name
   EN: Rusted Muzzle+
   PL: Zardzewiały Kaganiec+

394. [AI · desc] [VibrationExplosion]이 적용된 적에게 <style="upgradeHighlight">이번 턴과 다음 턴에</style> [Vulnerable] 1 부여 (공격 스킬을 사용하여 진동 폭발 부여 시, 스킬 당 최대 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19091].desc
   EN: Inflict 1 [Vulnerable] <style="upgradeHighlight">this turn and next turn</style> to enemies affected by [VibrationExplosion]. (Activates once per Attack Skill that triggers [VibrationExplosion])
   PL: Nakłała 1 [Vulnerable] <style="upgradeHighlight">w tej i następnej turze</style> wrogom pod wpływem [VibrationExplosion] (uruchamia się do 1 razu na Umiejętność ataku wywołującą Wybuch Wstrząsu).

395. [AI · name] 진실의 종+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19091].name
   EN: Bell of Truth+
   PL: Dzwon Prawdy+

396. [AI · desc] 턴 종료 시 [Burst] 상태인 <style="upgradeHighlight">적의 수(환상체일 경우, 모든 부위)+3만큼</style>, 다음 턴에 무작위 아군 하나에게 [AttackDmgUp] 1, [Agility] 1 효과 중 하나를 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19093].desc
   EN: Turn End: If there are enemies or Abnormality parts with [Burst], apply 1 [AttackDmgUp] or 1 [Agility] to a random ally next turn. Repeat <style="upgradeHighlight">(# of enemies(or # of Abnormality Parts) with [Burst] + 3)</style> times.
   PL: Na koniec tury, tyle razy ile <style="upgradeHighlight">(liczba wrogów (w przypadku Anomalii — wszystkie Partie) w stanie [Burst] + 3)</style>, nakłada 1 [AttackDmgUp] albo 1 [Agility] na losowego sojusznika na następną turę.

397. [AI · name] 형광색 램프+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19093].name
   EN: Fluorescent Lamp+
   PL: Lampa Fluorescencyjna+

398. [AI · desc] 웨이브 첫 턴 시작 시, 모든 적(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Sinking] 횟수 (10+등장한 적의 수x3)만큼</style> 무작위로 나누어 부여 (환상체일 경우, 적 숫자는 본체 하나로 계산).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19095].desc
   EN: First Turn Start of a wave: randomly inflict <style="upgradeHighlight">(10 + (# of enemies x 3)) [Sinking] Count</style> between all enemies (or all Abnormality parts).\n(For Abnormalities, only the Core counts as an enemy).
   PL: Na pierwszym początku tury fali losowo dzieli <style="upgradeHighlight">(10+liczba wrogów x 3) Liczniki [Sinking]</style> między wszystkich wrogów (w przypadku Anomalii — wszystkie Partie) (liczba wrogów: korpus Anomalii jako 1).

399. [AI · name] 고장난 나침반+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19095].name
   EN: Broken Compass+
   PL: Zepsuty Kompas+

400. [AI · desc] 턴 시작 시, [Breath] 위력을 보유하지 않은 무작위 아군 하나에게 <style="upgradeHighlight">[Breath] 위력 3 부여.</style>\n\n모든 아군이 [Breath] 상태일 경우, 효과가 변경되어 모든 아군에게 <style="upgradeHighlight">[Breath] 횟수 2 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19097].desc
   EN: Turn Start: <style="upgradeHighlight">apply 3 [Breath] Potency</style> to a random ally without [Breath] Potency.\n\nWhen all allies have [Breath], <style="upgradeHighlight">apply 2 [Breath]</style> Count to all allies instead.
   PL: Na początku tury nakłada <style="upgradeHighlight">3 Moc [Breath]</style> na 1 losowego sojusznika bez Mocy [Breath].\n\nGdy wszyscy sojusznicy są w stanie [Breath], zamiast tego nakłada <style="upgradeHighlight">2 Liczniki [Breath]</style> wszystkim sojusznikom.

401. [AI · name] 장식된 편자+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19097].name
   EN: Ornamental Horseshoe+
   PL: Ozdobna Podkowa+

402. [AI · desc] 웨이브 첫 턴 시작 시, 모든 아군이 <style="upgradeHighlight">[ChargeForceField] 5 얻음.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19099].desc
   EN: First Turn Start of a wave: all allies gain <style="upgradeHighlight">5 [ChargeForceField].</style>
   PL: Na pierwszym początku tury fali wszyscy sojusznicy zyskują <style="upgradeHighlight">5 [ChargeForceField].</style>

403. [AI · name] 물리 간섭 보호장+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19099].name
   EN: Material Interference Force Field+
   PL: Pole Siłowe Interferencji Materii+

404. [AI · desc] [Combustion] 위력, [Combustion] 횟수, 특수 화상을 부여하는 스킬을 사용하여 합 승리 시, <style="upgradeHighlight">(남은 코인 수/2+1)</style>만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19101].desc
   EN: When winning a Clash with a Skill that inflicts [Combustion] Potency, Count, or 'Unique Burn', inflict <style="upgradeHighlight">(# of remaining Coins/2 + 1)</style> [Combustion] Potency on the target.
   PL: Przy wygranej Starciu Umiejętnością nakładającą Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie, nakłada <style="upgradeHighlight">(pozostałe monety/2+1)</style> Moc [Combustion] na wroga.

405. [AI · name] 융해된 파라핀+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19101].name
   EN: Melted Paraffin+
   PL: Roztopiony Parafin+

406. [AI · desc] 아군이 대상보다 정신력이 <style="upgradeHighlight">25</style> 이상 높을 경우, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬로 입히는 피해량 <style="upgradeHighlight">+12.5%</style> (정신력이 없는 적의 경우에는 0으로 계산)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19102].desc
   EN: If the ally has <style="upgradeHighlight">25</style> or more SP than the target, deal <style="upgradeHighlight">+12.5%</style> damage with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'. (for enemies that are Non-SP Units, their 'SP' counts as 0)
   PL: Jeżeli sojusznik ma Poczytalność o <style="upgradeHighlight">25</style> lub więcej wyższą niż cel, zadaje <style="upgradeHighlight">+12.5%</style> obrażeń Umiejętnościami nakładającymi Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie (Poczytalność wrogów bez niej liczona jako 0)

407. [AI · name] 편광+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19102].name
   EN: Polarization+
   PL: Polaryzacja+

408. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음. (스킬 당 1회, 턴 당 최대 3회)\n\n[Agility]을 이미 보유한 경우, 효과가 강화되어 <style="upgradeHighlight">[Agility] 2</style>, [AttackUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19103].desc
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn. (once per Skill, <style="upgradeHighlight">3 times per turn</style>)\n\nIf the affected unit already has [Agility], gain <style="upgradeHighlight">2 [Agility]</style> and 2 [AttackUp] instead.
   PL: Przy nakładaniu Moc/Licznika [Combustion] lub Szczególnego Podpalenia Umiejętnością wrogowi w stanie [Combustion] lub Szczególnego Podpalenia, zyskuje 1 [Agility] na następną turę (1 raz na Umiejętność, maks. 3 na turę).\n\nJeżeli ma już [Agility], zamiast tego zyskuje <style="upgradeHighlight">2 [Agility]</style> i 2 [AttackUp].

409. [AI · name] 울화통+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19103].name
   EN: Pain of Stifled Rage+
   PL: Przytłumiona Wściekłość+

410. [AI · desc] 전투 시작 시 모든 적(환상체일 경우, 모든 부위)이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] 1, <style="upgradeHighlight">[AttackDmgUp] 1</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19106].desc
   EN: Combat Start: if all enemies (or all Abnormality parts) have [Laceration], all allies gain 1 [Agility] and <style="upgradeHighlight">1 [AttackDmgUp]</style> next turn.
   PL: Na początku walki jeżeli wszyscy wrogowie (lub Partie Anomalii) są w stanie [Laceration], sojusznicy zyskują 1 [Agility] i <style="upgradeHighlight">1 [AttackDmgUp]</style> na następną turę.

411. [AI · name] 억류된 찬송+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19106].name
   EN: Arrested Hymn+
   PL: Zatrzymany Hymn+

412. [AI · desc] 속도가 제일 빠른 아군 <style="upgradeHighlight">둘</style>이 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +<style="upgradeHighlight">15</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19107].desc
   EN: When <style="upgradeHighlight">2</style> allies with the fastest Speed deals damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal <style="upgradeHighlight">+15%</style> damage.
   PL: Gdy <style="upgradeHighlight">dwaj</style> sojusznicy z największą Szybkością zadadzą wrogowi obrażenia Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie, zadają +<style="upgradeHighlight">15</style>% obrażeń.

413. [AI · name] 옭아맨 타래+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19107].name
   EN: Tangled Bundle+
   PL: Spowity Klębek+

414. [AI · desc] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n[Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬 사용 시, 메인 공격 대상의 [Laceration] 횟수가 5 이상이면 피해량 <style="upgradeHighlight">+15</style>%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19108].desc
   EN: [Effects apply only to #1, #2, and <style="upgradeHighlight">#3</style> Deployed Identities]\n\nWhen using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', and if the main target has 5+ [Laceration] Count, deal <style="upgradeHighlight">+15%</style> damage
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, <style="upgradeHighlight">#3</style>]\n\nPrzy użyciu Umiejętności nakładającej Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie, jeżeli główny cel ma co najmniej 5 Liczników [Laceration], zadaje <style="upgradeHighlight">+15</style>% obrażeń

415. [AI · name] 경외심+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19108].name
   EN: Awe+
   PL: Groza+

416. [AI · desc] [Vibration] 위력을 보유한 적이 사망할 경우, 대상이 보유한 ([Vibration] 위력과 [Vibration] 횟수의 합x<style="upgradeHighlight">0.75</style>)만큼 다음 턴에 무작위 적 하나(환상체일 경우, 무작위 부위 하나)에게 나태 피해를 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19111].desc
   EN: If a target with [Vibration] Potency is defeated, inflict <style="upgradeHighlight">0.75</style>([Vibration] Potency + Count on target) Sloth damage to a random enemy(or a random Abnormality part) next turn
   PL: Gdy ginie wróg z Mocą [Vibration], zadaje na następną turę obrażenia Lenistwa równe (suma Mocy [Vibration] i Liczników [Vibration] celu x <style="upgradeHighlight">0.75</style>) losowemu wrogowi (w przypadku Anomalii — losowa Partia)

417. [AI · name] 생체 맹독 바이알+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19111].name
   EN: Bio-venom Vial+
   PL: Fiolka Biojadu+

418. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)을 사용하여 합 승리 시, <style="upgradeHighlight">남은 코인 수</style>만큼 대상 적에게 [Vibration] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19112].desc
   EN: When winning a Clash with a Skill that applies(including on self) [Vibration] Potency or Count, inflict <style="upgradeHighlight">(# of remaining Coins)</style> [Vibration] Potency on the target.
   PL: Przy wygranej Starciu Umiejętnością nakładającą Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika), nakłada <style="upgradeHighlight">pozostałe monety</style> Moc [Vibration] na wroga.

419. [AI · name] 극독성 외피+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19112].name
   EN: Venomous Skin+
   PL: Trująca Skóra+

420. [AI · desc] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)의 공격 레벨 +2\n\n메인 공격 대상이 [Vibration] 상태이고 흐트러진 경우, 스킬로 가하는 피해량 +(흐트러짐 단계x<style="upgradeHighlight">10</style>)%\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬로 적을 공격할 경우, 효과가 강화되어 피해량 +(흐트러짐 단계x<style="upgradeHighlight">20</style>)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].desc
   EN: [Effects apply only to #1, #2, <style="upgradeHighlight">and #3</style> Deployed Identities]\n\nSkills that apply(including on self) [Vibration] Potency or Count gain 'Offense Level' +2\n\nIf the main target has [Vibration] and is Staggered, deal +(Stagger Level x <style="upgradeHighlight">10</style>)% damage with the Skill\n\nWhen attacking an enemy with a Skill that applies [Vibration] Potency or Count, deal +(Stagger Level x <style="upgradeHighlight">20</style>)% damage with the Skill instead
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, <style="upgradeHighlight">#3</style>]\n\nUmiejętności nakładające Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika) zyskują Poziom Ataku +2\n\nJeżeli główny cel jest w stanie [Vibration] i Oszołomiony, Umiejętność zadaje +(poziom Oszołomienia x <style="upgradeHighlight">10</style>)% obrażeń\n\nPrzy atakowaniu wroga Umiejętnością nakładającą Moc [Vibration] lub Licznik [Vibration], zamiast tego zadaje +(poziom Oszołomienia x <style="upgradeHighlight">20</style>)% obrażeń

421. [AI · name] 시큼한 주향+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].name
   EN: Sour Liquor Aroma+
   PL: Kwaśny Zapach Alkoholu+

422. [AI · desc] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n턴 종료 시 이번 턴에 [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 한 번이라도 사용하였다면, 다음 턴에 [Agility] 1 얻음.\n\n자신의 속도가 <style="upgradeHighlight">5</style> 이상이면, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬의 피해량 +<style="upgradeHighlight">15</style>%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19117].desc
   EN: [Effects apply only to #1, #2, and <style="upgradeHighlight">#3</style> Deployed Identities]\n\nTurn End: If an Attack Skill inflicting [Burst] Potency or Count has been used at least once this turn, gain 1 [Agility] next turn.\n\nIf this unit's Speed is at <style="upgradeHighlight">5</style>+, Attack Skills inflicting [Burst] Potency or Count deal <style="upgradeHighlight">+15%</style> damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, <style="upgradeHighlight">#3</style>]\n\nNa koniec tury, jeżeli w tej turze użyto choć raz Umiejętności ataku nakładającej Moc [Burst] lub Licznik [Burst], zyskuje 1 [Agility] na następną turę.\n\nPrzy Szybkości <style="upgradeHighlight">5</style> lub wyższej Umiejętności ataku nakładające Moc [Burst] lub Licznik [Burst] zadają +<style="upgradeHighlight">15</style>% obrażeń

423. [AI · name] 유연 화약+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19117].name
   EN: Smoking Gunpowder+
   PL: Dymiący Proch+

424. [AI · desc] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 사용하여 합 승리 시, 대상 적에게 <style="upgradeHighlight">[Burst] 위력 2</style>, [Burst] 횟수 2 부여 (인격 별로 턴 당 1회).\n\n대상이 [Burst] 상태가 아닐 경우, 효과가 강화되어 [Burst] 위력 <style="upgradeHighlight">4</style>, [Burst] 횟수 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19119].desc
   EN: [Effects apply only to #1, #2, and <style="upgradeHighlight">#3</style> Deployed Identities]\n\nWhen winning a Clash using a Skill that inflicts [Burst] Potency or Count, inflict <style="upgradeHighlight">2 [Burst] Potency</style> and +2 [Burst] Count against the target (once per turn per Identity)\n\nIf the target doesn't have [Burst], inflict <style="upgradeHighlight">4</style> [Burst] Potency and +2 [Burst] Count instead.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, <style="upgradeHighlight">#3</style>]\n\nPrzy wygranej Starciu Umiejętnością ataku nakładającą Moc [Burst] lub Licznik [Burst], nakłada <style="upgradeHighlight">2 Moc [Burst]</style> i 2 Liczniki [Burst] na wroga (1 raz na turę na Tożsamość).\n\nJeżeli cel nie jest w stanie [Burst], efekt jest wzmocniony i nakłada <style="upgradeHighlight">4</style> Moc [Burst] i 2 Liczniki [Burst].

425. [AI · name] 해진 우산+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19119].name
   EN: Ragged Umbrella+
   PL: Zniszczona Parasolka+

426. [AI · desc] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬의 피해량 +<style="upgradeHighlight">7.5</style>% (E.G.O 스킬 제외).\n\n코인 수가 2개 이하인 경우, 효과가 강화되어 합 위력 +1, 피해량 +<style="upgradeHighlight">12.5</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19122].desc
   EN: Attack Skills(except E.G.O Skills) that inflict [Sinking] Potency, Count, or 'Unique Sinking' deal +<style="upgradeHighlight">7.5</style>% damage.\n\nFor Skills with 2- Coins, gain Clash Power +1 and deal +<style="upgradeHighlight">12.5</style>% damage instead.
   PL: Umiejętności ataku nakładające Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie zadają +<style="upgradeHighlight">7.5</style>% obrażeń (poza Umiejętnościami E.G.O).\n\nUmiejętności z maksymalnie 2 monetami: zamiast tego zyskują Moc Starcia +1 i zadają +<style="upgradeHighlight">12.5</style>% obrażeń.

427. [AI · name] 고목 함정+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19122].name
   EN: Eldtree Snare+
   PL: Wnyki Prastarego Drzewa+

428. [AI · desc] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 합 승리 시 정신력 <style="upgradeHighlight">6</style>을 추가로 회복(턴 당 1회)하고, 정신력이 최대일 경우에는 피해량 +<style="upgradeHighlight">10</style>%.\n\n해당 인격이 빼기 코인 스킬(E.G.O 스킬 제외)을 사용할 경우, 효과가 변경되어 스킬 사용 시 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치<style="upgradeHighlight">+5</style>)%, 정신력이 -15 미만일 경우에는 피해량 +<style="upgradeHighlight">20</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19123].desc
   EN: Allies with Attack Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking' heal <style="upgradeHighlight">6</style> additional SP(once per turn) upon Clash Win; if at max SP, deal +<style="upgradeHighlight">10</style>% damage.\n\nWhen the said allies use a minus Coin Skill(except E.G.O Skills): at -15 or higher SP, reduce SP to -15 and deal +(amount of lost SP <style="upgradeHighlight">+ 5</style>)% damage; if already at less than -15 SP, deal +<style="upgradeHighlight">20</style>% damage.
   PL: Sojusznicy z Umiejętnościami ataku nakładającymi Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie odzyskują dodatkowo <style="upgradeHighlight">6</style> Poczytalności przy wygranej Starciu (1 raz na turę); przy maksymalnej Poczytalności zadają +<style="upgradeHighlight">10</style>% obrażeń.\n\nGdy ta Tożsamość użyje Umiejętności z monetą Minus (poza Umiejętnościami E.G.O), przy Poczytalności -15 lub wyższej spada ona do -15 i zadaje +(utrata Poczytalności<style="upgradeHighlight">+5</style>)% obrażeń; poniżej -15 zadaje +<style="upgradeHighlight">20</style>% obrażeń.

429. [AI · name] 넝마+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19123].name
   EN: Rags+
   PL: Łachmany+

430. [AI · desc] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n[Sinking] 위력과 [Sinking] 횟수의 합이 <style="upgradeHighlight">8</style> 이상인 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬로 피해를 입힐 경우, 공격 종료 시 [Sinking] 위력 <style="upgradeHighlight">3</style>, [Sinking] 횟수 2 부여 (인격별 턴 당 2회)\n집중 전투 방식의 전투 스테이지에서는 효과가 변경되어 [Sinking] <style="upgradeHighlight">5</style>, [Sinking] 횟수 2 부여 (인격별 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19124].desc
   EN: [Effects apply only to #1, #2, and <style="upgradeHighlight">#3</style> Deployed Identities]\n\nWhen dealing damage with an Attack Skill that inflicts [Sinking] Potency, Count, or 'Unique Sinking' against targets with <style="upgradeHighlight">8</style>+ ([Sinking] Potency + Count), inflict <style="upgradeHighlight">3</style> [Sinking] Potency and +2 [Sinking] Count at Attack End (2 times per turn per Identity)\nIn Focused Encounters: inflict <style="upgradeHighlight">5</style> [Sinking] Potency and +2 [Sinking] Count instead (once per turn per Identity)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, <style="upgradeHighlight">#3</style>]\n\nZadając obrażenia Umiejętnością ataku nakładającą Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie celom z sumą Mocy [Sinking] i Liczników [Sinking] co najmniej <style="upgradeHighlight">8</style>, na koniec ataku nakłada <style="upgradeHighlight">3</style> Moc [Sinking] i 2 Liczniki [Sinking] (2 razy na turę na Tożsamość)\nW potyczkach skupionych zamiast tego nakłada <style="upgradeHighlight">5</style> Moc [Sinking] i 2 Liczniki [Sinking] (1 raz na turę na Tożsamość).

431. [AI · name] 장엄+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19124].name
   EN: Grandeur+
   PL: Wielkość+

432. [AI · desc] 턴 종료 시, [Breath] 위력이 제일 높은 아군 하나와 [Breath] 횟수가 제일 높은 아군 하나에게 다음 턴에 [Agility] 1, <style="upgradeHighlight">[AttackUp] 1</style> 부여. (같은 인격일 경우 중복 가능)\n\n색욕 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Agility] 2, <style="upgradeHighlight">[AttackUp] 2</style> 부여 (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19127].desc
   EN: Turn End: apply 1 [Agility] <style="upgradeHighlight">and 1 [AttackUp]</style> next turn to 1 ally with the highest [Breath] Potency and 1 ally with the highest [Breath] Count. (both effects can apply on the same Identity)\n\nIf the ally has Lust Affinity Attack Skills, apply 2 [Agility] <style="upgradeHighlight">and 2 [AttackUp]</style> instead. (except E.G.O Skills)
   PL: Na koniec tury nakłada 1 [Agility] i <style="upgradeHighlight">1 [AttackUp]</style> na następną turę 1 sojusznikowi z najwyższą Mocą [Breath] i 1 sojusznikowi z najwyższymi Licznikami [Breath] (może się nakładać na tę samą Tożsamość).\n\nSojusznicy z Umiejętnościami ataku atrybutu Żądzy: zamiast tego zyskują 2 [Agility] i <style="upgradeHighlight">2 [AttackUp]</style> (poza Umiejętnościami E.G.O).

433. [AI · name] 데블스 셰어+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19127].name
   EN: Devil's Share+
   PL: Diabelski Udział+

434. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 빠른 아군 하나가 [Breath] 위력 <style="upgradeHighlight">4</style>, [Breath] 횟수 <style="upgradeHighlight">4</style> 얻음.\n\n질투 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Breath] 위력 <style="upgradeHighlight">5</style>, [Breath] 횟수 <style="upgradeHighlight">5</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19128].desc
   EN: First Turn Start of a wave: 1 fastest ally gains <style="upgradeHighlight">4</style> [Breath] Potency and <style="upgradeHighlight">4</style> [Breath] Count.\n\nIf the ally has Envy Affinity Attack Skills, gain <style="upgradeHighlight">5</style> [Breath] Potency and <style="upgradeHighlight">5</style> [Breath] Count instead.
   PL: Na pierwszym początku tury fali 1 sojusznik z największą Szybkością zyskuje <style="upgradeHighlight">4</style> Moc [Breath] i <style="upgradeHighlight">4</style> Liczniki [Breath].\n\nSojusznicy z Umiejętnościami ataku atrybutu Zazdrości: zamiast tego zyskują <style="upgradeHighlight">5</style> Moc [Breath] i <style="upgradeHighlight">5</style> Liczniki [Breath].

435. [AI · name] 녹빛 겉날개+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19128].name
   EN: Emerald Elytra+
   PL: Smaragdowe Pokrywy+

436. [AI · desc] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n적에게 치명타 피해를 입힐 때마다 다음 턴에 [DefenseDown] 1 부여 (인격 별로 턴 당 <style="upgradeHighlight">4</style>회까지 부여 가능).\n[중첩 발동 불가] 홍적 돈키호테 E.G.O의 패시브 발동 시, 이 효과가 발동하지 않음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19129].desc
   EN: [Effects apply only to #1, #2, and <style="upgradeHighlight">#3</style> Deployed Identities]\n\nOn Crit, inflict 1 [DefenseDown] next turn. (<style="upgradeHighlight">4</style> times per turn per Identity)\n[Cannot Stack] When Red Sheet Don Quixote's E.G.O Passive activates, this effect does not activate.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, <style="upgradeHighlight">#3</style>]\n\nZa każde zadanie wrogowi obrażeń Krytyką, nakłada 1 [DefenseDown] na następną turę (do <style="upgradeHighlight">4</style> razy na turę na Tożsamość).\n[Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O Don Kichota Czerwonej Karty.

437. [AI · name] 낡은 목각 인형+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19129].name
   EN: Old Wooden Doll+
   PL: Stara Drewniana Lalka+

438. [AI · desc] 턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">4</style> 미만인 경우에는 다음 턴 시작 시 [Charge] 횟수 3 증가. (특수 충전을 포함)\n\n턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">4</style> 이상인 경우에는 다음 턴 시작 시 [AttackDmgUp] 1 얻음. (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19132].desc
   EN: Turn End: If at less than <style="upgradeHighlight">4</style> [Charge] Count, gain +3 [Charge] Count next Turn Start. (including 'Unique Charge')\n\nTurn End: If at <style="upgradeHighlight">4+</style> [Charge] Count, gain 1 [AttackDmgUp] next Turn Start. (including 'Unique Charge')
   PL: Na koniec tury, jeżeli Liczniki [Charge] są niższe niż <style="upgradeHighlight">4</style>, zyskuje +3 Liczniki [Charge] na początku następnej tury (wliczając Szczególne Ładowanie).\n\nPrzy <style="upgradeHighlight">4</style> lub więcej: zyskuje 1 [AttackDmgUp] na początku następnej tury (wliczając Szczególne Ładowanie).

439. [AI · name] 무정전 전원장치+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19132].name
   EN: UPS System+
   PL: Zasilacz Bezprzerwowy+

440. [AI · desc] 턴 종료 시, 이번 턴에 공격 스킬을 사용하여 소모한 ([Charge] 횟수와 특수 충전의 합<style="upgradeHighlight">+1</style>)만큼 체력과 정신력을 회복.\n\n남은 체력이 최대 체력의 절반 이하일 경우, 회복되는 수치가 <style="upgradeHighlight">2</style>배로 적용.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19133].desc
   EN: Turn End: heal HP and SP equal to <style="upgradeHighlight">(the sum of [Charge] Count and 'Unique Charge' consumed by Attack Skills this turn + 1)</style>.\n\nIf this unit has 50%- remaining HP, boost the heal amount by <style="upgradeHighlight">x2</style>.
   PL: Na koniec tury odzyskuje HP i Poczytalność równe (suma Liczników [Charge] i Szczególnego Ładowania zużytych przez Umiejętności ataku w tej turze<style="upgradeHighlight">+1</style>).\n\nPrzy HP ≤ połowy odzyskiwana wartość działa <style="upgradeHighlight">2</style> razy mocniej.

441. [AI · name] 제한 풀린 제세동기+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19133].name
   EN: Uncapped Defibrilator+
   PL: Bezlimitowy Defibrylator+

442. [AI · desc] [편성 1번, 2번, <style="upgradeHighlight">3번</style> 인격 전용 효과]\n\n턴 시작 시 효과 대상 인격이 [ChargeForceField] <style="upgradeHighlight">3</style> 얻음\n\n효과 적용 대상 인격이 [Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬을 보유하였다면, [ChargeForceField] 상태일 때, 아군의 스킬 1 합 위력 +1, 피해량 +<style="upgradeHighlight">15</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19134].desc
   EN: [Effects apply only to #1, #2, <style="upgradeHighlight">and #3</style> Deployed Identities]\n\nTurn Start: The affected Identity gains <style="upgradeHighlight">3</style> [ChargeForceField]\n\nIf the affected Identity has a Skill that gains or consumes [Charge] Count or 'Unique Charge', the Identity's Skill 1 gains Clash Power +1 and deals +<style="upgradeHighlight">15</style>% damage while that unit has [ChargeForceField]
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, <style="upgradeHighlight">#3</style>]\n\nNa początku tury objęta efektem Tożsamość zyskuje <style="upgradeHighlight">3</style> [ChargeForceField]\n\nJeżeli objęta efektem Tożsamość ma Umiejętności zyskujące lub zużywające Licznik [Charge] lub Szczególne Ładowanie, w stanie [ChargeForceField] jej Umiejętność 1 zyskuje Moc Starcia +1 i zadaje +<style="upgradeHighlight">15</style>% obrażeń.

443. [AI · name] 순찰용 손전등+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19134].name
   EN: Patrolling Flashlight+
   PL: Latarka Patrolowa+

444. [AI · desc] [편성 4번 인격 전용 효과]\n\n턴 종료 시, 참격 공격 스킬을 보유한 인격이 (보유한 참격 공격 스킬의 수<style="upgradeHighlight">+1</style>)만큼 (동일한 스킬은 하나로 계산되며, E.G.O 스킬과 반격은 제외) 다음 턴에 [Agility]을 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19137].desc
   EN: [Effects apply only to the #4 Deployed Identity]\n\nTurn End: Identity with Slash Attack Skills gain (<style="upgradeHighlight">1 +</style> # of Slash Attack Skills they have) [Agility] next turn. (e.g. An Identity with S1 Slash, S2 Slash, and S3 Slash would gain 4 [Agility] next turn. E.G.O Skills and Counters don't count)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #4]\n\nNa koniec tury Tożsamości z Umiejętnościami ataku Cięcia zyskują [Agility] w liczbie równej (posiadana liczba Umiejętności ataku Cięcia<style="upgradeHighlight">+1</style>) (identyczne Umiejętności liczone jako jedna; z pominięciem Umiejętności E.G.O i Kontr).

445. [AI · name] 수술용 메스+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19137].name
   EN: Scalpel+
   PL: Skalpel+

446. [AI · desc] [편성 5번 인격 전용 효과]\n\n공격 대상인 적과의 속도 차이가 3 이상인 경우, 참격 스킬 피해량 +<style="upgradeHighlight">20</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19138].desc
   EN: [Effects apply only to #5 Deployed Identity]\n\nIf there is a 3+ Speed difference between this unit and the enemy targeted by this unit, deal <style="upgradeHighlight">+20%</style> damage with Slash Skills.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5]\n\nJeżeli różnica Szybkości między tą jednostką a atakowanym wrogiem wynosi co najmniej 3, Umiejętności Cięcia zadają +<style="upgradeHighlight">20</style>% obrażeń.

447. [AI · name] 위장된 화평+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19138].name
   EN: Deceptive Accord+
   PL: Pozorne Porozumienie+

448. [AI · desc] [편성 <style="upgradeHighlight">4번,</style> 6번 인격 전용 효과]\n\n코인 수가 2 이하인 참격 스킬(E.G.O 스킬 제외)의 합 위력 +1, 피해량 +<style="upgradeHighlight">15</style>%.\n\n단일 코인 스킬인 경우, 효과가 강화되어 합 위력 +1, 피해량 +<style="upgradeHighlight">25</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19139].desc
   EN: [Effects apply only to <style="upgradeHighlight">#4</style>, #6 Deployed Identities]\n\nSlash Skills(except E.G.O Skills) with 2- Coins gain Clash Power +1 <style="upgradeHighlight">and deal +15% damage</style>.\n\nSingle-Coin Skills gain Clash Power +1 and deal <style="upgradeHighlight">+25%</style> damage instead.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale <style="upgradeHighlight">#4,</style> #6]\n\nUmiejętności Cięcia z maksymalnie 2 monetami (bez Umiejętności E.G.O) zyskują Moc Starcia +1 i zadają +<style="upgradeHighlight">15</style>% obrażeń.\n\nUmiejętności z jedną monetą: zamiast tego zyskują Moc Starcia +1 i zadają +<style="upgradeHighlight">25</style>% obrażeń.

449. [AI · name] 재단용 가위+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19139].name
   EN: Tailor's Scissors+
   PL: Nożyce Krawieckie+

450. [AI · desc] 참격 스킬을 2개 이상 보유한 모든 아군이 이번 전투 동안 첫 턴에는 합 위력 +2, 두 번째 턴부터는 [Agility] <style="upgradeHighlight">2</style> 얻고 합 위력 +2.\n\n시 협회 소속 인격이 유지 또는 회복 가능한 최대 체력의 상한선이 <style="upgradeHighlight">50%</style>로 고정되는 대신 받는 피해량과 자신이 받는 회복량이 <style="upgradeHighlight">75%</style> 감소 (전투 진입 시 발동, E.G.O 기프트로 인한 회복 제외).\n\n시 협회 소속 인격이라면 매 턴 시작시마다 참격 위력 증가 1, 참격 피해량 증가 <style="upgradeHighlight">2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19140].desc
   EN: All allies with 2 or more Slash Skills: for this Encounter, gain Clash Power +2 on the first turn, and gain <style="upgradeHighlight">2</style> [Agility] & Clash Power +2 starting from the second turn.\n\nShi Assoc. Identities' HP gets capped to <style="upgradeHighlight">50</style>% of Max HP. In return, take <style="upgradeHighlight">75</style>% less damage and receive <style="upgradeHighlight">75</style>% reduced heal. (activates immediately upon entering an Encounter; except healing from E.G.O Gifts)\n\nShi Assoc. Identities gain 1 Slash Power Up and <style="upgradeHighlight">2</style> Slash DMG Up at every Turn Start.
   PL: Wszyscy sojusznicy z co najmniej 2 Umiejętnościami Cięcia: w pierwszej turze tej walki zyskują Moc Starcia +2, a od drugiej tury zyskują <style="upgradeHighlight">2</style> [Agility] i Moc Starcia +2.\n\nTożsamości Stowarzyszenia Shi mają Maks. HP ograniczone do <style="upgradeHighlight">50</style>% (utrzymywane lub odzyskiwane); w zamian otrzymują <style="upgradeHighlight">75</style>% mniej obrażeń i <style="upgradeHighlight">75</style>% mniej leczenia (uruchamia się przy wejściu do walki; z pominięciem leczenia z Darów E.G.O).\n\nTożsamości Stowarzyszenia Shi zyskują na każdym początku tury Wzrost Mocy Cięcia 1 i Wzrost Obrażeń Cięcia <style="upgradeHighlight">2</style>.

451. [AI · name] 결의+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19140].name
   EN: Resolution+
   PL: Postanowienie+

452. [AI · desc] [편성 3번, 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n일방 공격 시, 참격 스킬의 피해량 +10%\n\n합 승리 시, 참격 스킬의 피해량 +(40/남은 코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19141].desc
   EN: [Effects apply only to #3, #4, and <style="upgradeHighlight">#5</style> Deployed Identities]\n\nUnopposed Slash Skills deal +10% damage\n\nClash Win: Slash Skills deal +(40/# of remaining Coins)% damage
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4, <style="upgradeHighlight">#5</style>]\n\nBez sprzeciwu: Umiejętności Cięcia zadają +10% obrażeń\n\nPrzy wygranej Starciu: +(40/pozostałe monety)% obrażeń

453. [AI · name] 선고의 순간+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19141].name
   EN: Moment of Sentencing+
   PL: Chwyla Wyrokowania+

454. [AI · desc] [편성 4번 인격 전용 효과]\n\n관통 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [PenetrateDamageUp] <style="upgradeHighlight">2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19143].desc
   EN: [Effects apply only to the #4 Deployed Identity]\n\nIf this unit has 2+ Pierce Attack Skills, gain <style="upgradeHighlight">2</style> [PenetrateDamageUp] at Turn Start.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #4]\n\nJeżeli ta Tożsamość ma co najmniej 2 Umiejętności ataku Cięcia, na początku tury zyskuje <style="upgradeHighlight">2</style> [PenetrateDamageUp].

455. [AI · name] 목공용 대못+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19143].name
   EN: Carpenter's Nail+
   PL: Gwóźdź Stolarski+

456. [AI · desc] [편성 <style="upgradeHighlight">5번</style>, 6번 인격 전용 효과]\n\n관통 스킬을 사용하여 적에게 적중 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] 1 얻음 (인격 별로 턴 당 1회).\n\n해당 스킬로 적 처치 시, 다음 턴에 [Agility] 1, <style="upgradeHighlight">[PenetrateDamageUp] 1</style> 추가로 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19144].desc
   EN: [Effects apply only to <style="upgradeHighlight">#5</style>, #6 Deployed Identities]\n\nWhen hitting an enemy with a Pierce Skill, gain 1 [Agility] and 1 [PenetrateDamageUp] next turn (once per turn for each Identity).\n\nWhen defeating an enemy with the said Skill, gain 1 additional [Agility] and <style="upgradeHighlight">1 additional [PenetrateDamageUp]</style> next turn (once per turn for each Identity).
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale <style="upgradeHighlight">#5</style>, #6]\n\nPrzy trafieniu wroga Umiejętnością Kłucia zyskuje 1 [Agility] i 1 [PenetrateDamageUp] na następną turę (1 raz na turę na Tożsamość).\n\nPrzy pokonaniu wroga tą Umiejętnością dodatkowo zyskuje 1 [Agility] i <style="upgradeHighlight">1 [PenetrateDamageUp]</style> na następną turę (1 raz na turę na Tożsamość).

457. [AI · name] 축복이었던+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19144].name
   EN: Once, A Blessing+
   PL: Niegdyś Błogosławieństwo+

458. [AI · desc] 관통 공격 스킬의 합 위력 +1, <style="upgradeHighlight">피해량 +5%</style>\n\n[Bullet]을 소모하는 스킬의 피해량 +(<style="upgradeHighlight">50</style>/코인 수)%\n\n[Bullet]을 전부 소모하였다면 다음 턴 시작 시, [Bullet] 2 얻음 (인격 별로 전투당 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].desc
   EN: Pierce Skills gain Clash Power +1 <style="upgradeHighlight">and deal +5% damage</style>\n\nSkills that consume [Bullet] deal +(<style="upgradeHighlight">50</style>/# of Coins)% damage\n\nIf the unit is out of [Bullet], gain 2 [Bullet] at the next Turn Start (once per Encounter per Identity)
   PL: Umiejętności ataku Kłucia zyskują Moc Starcia +1 i <style="upgradeHighlight">zadają +5% obrażeń</style>\n\nUmiejętności zużywające [Bullet] zadają +(<style="upgradeHighlight">50</style>/liczba monet)% obrażeń\n\nJeżeli zużyto całą amunicję [Bullet], na początku następnej tury zyskuje 2 [Bullet] (1 raz na walkę na Tożsamość)

459. [AI · name] 찢어진 밴돌리어+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].name
   EN: Torn Bandolier+
   PL: Rozdarta Pas Amunicyjny+

460. [AI · desc] [편성 3번, 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n합 진행 시 합 위력 +1, 관통 스킬의 피해량 +20%.\n\n일방 공격 진행 시 관통 스킬의 피해량 +10%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19146].desc
   EN: [Effects apply only to #3, #4, <style="upgradeHighlight">and #5</style> Deployed Identities]\n\nIn a Clash, Clash Power +1; Pierce Skills deal +20% damage.\n\nIn an unopposed attack, Pierce Skills deal +10% damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4, <style="upgradeHighlight">#5</style>]\n\nPodczas Starcia Moc Starcia +1; Umiejętności Kłucia zadają +20% obrażeń.\n\nPrzy ataku bez sprzeciwu Umiejętności Kłucia zadają +10% obrażeń.

461. [AI · name] 벼려진 가지+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19146].name
   EN: Keenbranch+
   PL: Ostra Gałąź+

462. [AI · desc] [편성 6번 인격 전용 효과]\n\n타격 스킬 <style="upgradeHighlight">사용 시</style>, 다음 턴에 [Agility] 1 얻음 (최대 2회).\n\n턴 종료 시, 이번 턴에 적에게 피해를 주지 못했다면 효과가 강화되어 다음 턴에 [Agility] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19148].desc
   EN: [Effects apply only to #6 Deployed Identity]\n\nWhen <style="upgradeHighlight">using</style> a Blunt Skill, gain 1 [Agility] next turn (2 times max)\n\nTurn End: If this unit failed to deal any damage to the enemies this turn, gain 3 [Agility] next turn instead.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #6]\n\nPrzy użyciu Umiejętności Uderzenia zyskuje 1 [Agility] na następną turę (maks. 2 razy).\n\nNa koniec tury, jeżeli w tej turze nie zadała żadnych obrażeń wrogom, zamiast tego zyskuje 3 [Agility] na następną turę.

463. [AI · name] 동티+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19148].name
   EN: Burial Curse+
   PL: Klątwa Pogrzebowa+

464. [AI · desc] [편성 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n타격 스킬을 사용하여 적에게 적중 시, <style="upgradeHighlight">3 ~ 5</style>만큼 타격 피해를 추가로 입힘.\n\n우울 속성 공격 스킬일 경우, 효과가 강화되어 추가로 <style="upgradeHighlight">4</style>만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19149].desc
   EN: [Effects apply only to #5, <style="upgradeHighlight">#6</style> Deployed Identities]\n\nWhen hitting an enemy with a Blunt Skill, deal <style="upgradeHighlight">3~5</style> Blunt bonus Damage.\n\nGloom Affinity Attack Skill: heal an additional <style="upgradeHighlight">4</style> HP as well.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5, <style="upgradeHighlight">#6</style>]\n\nPrzy trafieniu wroga Umiejętnością Uderzenia zadaje dodatkowo <style="upgradeHighlight">3 ~ 5</style> obrażeń Uderzenia.\n\nUmiejętność ataku atrybutu Posępności: dodatkowo odzyskuje <style="upgradeHighlight">4</style> HP.

465. [AI · name] 압박 붕대+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19149].name
   EN: Compression Bandage+
   PL: Bandaż Uciskowy+

466. [AI · desc] 턴 시작 시 타격 공격 스킬을 보유한 경우, [AttackUp] <style="upgradeHighlight">2</style> 얻음 (E.G.O 스킬 제외).\n\n타격 공격 스킬을 2개 이상 보유한 경우, 효과가 강화되어 [AttackUp] <style="upgradeHighlight">2</style>, [HitDamageUp] 1 얻음.\n\n빼기 코인을 사용하는 타격 공격 스킬을 2개 이상 보유한 경우, 효과가 더욱 강화되어 [AttackUp] <style="upgradeHighlight">3</style>, [HitDamageUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19150].desc
   EN: Turn Start: Units with Blunt Attack Skills(except E.G.O Skills) gain <style="upgradeHighlight">2</style> [AttackUp] at Turn Start.\n\nUnits with 2+ Blunt Attack Skills gain <style="upgradeHighlight">2</style> [AttackUp] and 1 [HitDamageUp] instead.\n\nUnits with 2+ Blunt Attack Skills that use Minus Coins gain <style="upgradeHighlight">3</style> [AttackUp] and 2 [HitDamageUp] instead.
   PL: Na początku tury jednostki z Umiejętnością ataku Uderzenia zyskują <style="upgradeHighlight">2</style> [AttackUp] (poza Umiejętnościami E.G.O).\n\nJednostki z co najmniej 2 Umiejętnościami ataku Uderzenia zamiast tego zyskują <style="upgradeHighlight">2</style> [AttackUp] i 1 [HitDamageUp].\n\nJednostki z co najmniej 2 Umiejętnościami ataku Uderzenia z monetą Minus zamiast tego zyskują <style="upgradeHighlight">3</style> [AttackUp] i 2 [HitDamageUp].

467. [AI · name] 시간 굴레+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19150].name
   EN: Temporal Bridle+
   PL: Uździosek Czasu+

468. [AI · desc] [편성 3번, 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n타격 스킬의 합 종료 후에 코인이 2개 이상 남아있는 경우 피해량 +10%, 3개 이상 남아있을 경우 피해량 +20%, 4개 이상 남아있을 경우 피해량 +40%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19151].desc
   EN: [Effects apply only to #3, #4, and <style="upgradeHighlight">#5</style> Deployed Identities]\n\nIf there are 2+ remaining Coins after a Clash using a Blunt Skill, deal +10% damage; if there are 3+ remaining Coins, deal +20% damage; if there are 4+ remaining Coins, deal +40% damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4, <style="upgradeHighlight">#5</style>]\n\nJeżeli po zakończeniu Starcia Umiejętnością Uderzenia zostały co najmniej 2 monety, zadaje +10% obrażeń; przy co najmniej 3 monetach zadaje +20% obrażeń; przy co najmniej 4 monetach zadaje +40% obrażeń.

469. [AI · name] 굳게 쥔 상+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19151].name
   EN: Clasped Sculpture+
   PL: Zaciśnięta Rzeźba+

470. [AI · desc] 턴 종료 시, 출혈을 보유한 아군 중 가장 체력이 적은 인격 <style="upgradeHighlight">2명</style>이 자신의 최대 체력의 5%만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19192].desc
   EN: Turn End: among allies with Bleed, <style="upgradeHighlight">two</style> Identities with the least HP heal 5% of their max HP.
   PL: Na koniec tury <style="upgradeHighlight">2</style> sojuszników z Krwawieniem o najniższym HP odzyskuje po 5% własnego Maks. HP.

471. [AI · name] 덧붙인 반창고+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19192].name
   EN: Layered Bandages+
   PL: Warstwowo Naklejone Plastry+

472. [AI · desc] 참격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 세븐 협회 소속 인격은 관통, 타격 기본 공격 스킬에도 효과가 적용<style="upgradeHighlight">되고 약점 분석 추가로 부여</style>\n\n<style="upgradeHighlight">홀수 번째 턴 시작 시</style>, 세븐 협회 소속 인격이 (자신을 제외한 다른 세븐 협회 소속 인격 수/2)만큼 합 위력 증가 얻음 (버림하여 처리, 최대 2).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19194].desc
   EN: When winning a Clash with a Slash Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Seven Association Identities: above effect applies to Pierce and Blunt Base Attack Skills as well, <style="upgradeHighlight">and inflict Weakness Analyzed as well</style>\n\n<style="upgradeHighlight">Odd-numbered Turn Start</style>: Seven Association Identities gain (# of other Seven Association Identities / 2) Clash Power Up (rounded down; max 2)
   PL: Przy wygranej Starciu Umiejętnością podstawową ataku Cięcia nakłada 2 Spadek Poziomu Obrony na wroga na następną turę (1 raz na turę na Tożsamość; nie nakłada się na tego samego wroga).\n- Tożsamości Stowarzyszenia Seven: efekt stosuje się również przy Umiejętnościach podstawowych ataku Kłucia i Uderzenia<style="upgradeHighlight">, a także dodatkowo nakłada Analizę Słabości</style>\n\n<style="upgradeHighlight">Na początku nieparzystej tury</style> Tożsamości Stowarzyszenia Seven zyskują Wzrost Mocy Starcia w wysokości (liczba innych Tożsamości Stowarzyszenia Seven/2) (w dół; maks. 2).

473. [AI · name] 짧은 케인 소드+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19194].name
   EN: Short Cane Sword+
   PL: Krótka Laska-Miecz+

474. [AI · desc] 참격 유형인 스킬 1의 합 위력 +1, 적중 시 공격 레벨 감소 2 부여.\n- 흑운회 소속 인격은 효과가 변경되어, 참격 유형 <style="upgradeHighlight">또는 색욕 속성</style>인 모든 기본 공격 스킬에 효과 적용\n\n흑운회 소속 인격이 턴 시작 시 위력 증가 1을 얻음. 기본 공격 스킬을 사용하여 적중 시 출혈 위력, 출혈 횟수를 부여할 때마다 호흡 위력 1 얻음 (인격 별로 턴 당 최대 <style="upgradeHighlight">6</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19195].desc
   EN: Slash Attack Type Skill 1: Clash Power +1, inflict 2 Offense Level Down On Hit.\n- For Kurokumo Clan Identities: the above effects apply to all Slash Attack Type <style="upgradeHighlight">or Lust Affinity</style> Base Attack Skills instead\n\nTurn Start: Kurokumo Clan Identities gain 1 Power Up; when inflicting Bleed Potency or Count On Hit with a Base Attack Skill, gain 1 Poise Potency (<style="upgradeHighlight">6</style> times per turn per Identity)
   PL: Umiejętność 1 typu Cięcia zyskuje Moc Starcia +1 i nakłada przy trafieniu 2 Spadek Poziomu Ataku.\n- Tożsamości Klanu Kurokumo: efekt stosuje się zamiast tego przy wszystkich Umiejętnościach podstawowych ataku typu Cięcia <style="upgradeHighlight">lub atrybutu Żądzy</style>\n\nNa początku tury Tożsamości Klanu Kurokumo zyskują Wzrost Mocy 1; za każde nałożenie Krwawienia przy trafieniu Umiejętnością podstawową ataku zyskuje 1 Moc Oddechu (maks. <style="upgradeHighlight">6</style> na turę na Tożsamość).

475. [AI · name] 구름무늬 호리병+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19195].name
   EN: Cloudpattern Gourd Bottle+
   PL: Kolba z Wzorem Obłoków+

476. [AI · desc] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 <style="upgradeHighlight">최대 2</style>).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 1회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 <style="upgradeHighlight">4</style> 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19198].desc
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; <style="upgradeHighlight">max 2</style> per enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well. (once per turn per Identity)\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain <style="upgradeHighlight">4</style> Poise Potency On Hit (once per turn per Identity)
   PL: Przy trafieniu po wygranej Starciu Umiejętnością podstawową ataku Kłucia nakłada 1 Więź na wroga na następną turę (1 raz na turę na Tożsamość; maks. <style="upgradeHighlight">2</style> na tego samego wroga).\n- Tożsamości Stowarzyszenia Cinq: dodatkowo zyskują 1 Pośpiech na następną turę (1 raz na turę na Tożsamość)\n\nTożsamości Stowarzyszenia Cinq zyskują <style="upgradeHighlight">4</style> Moc Oddechu przy wygranej Starciu i trafieniu Umiejętnością podstawową ataku wroga (w przypadku Anomalii — Partii) posiadającego ich Wyzwanie na Pojedynek, Punkt Witalny lub Atak Skupiony (1 raz na turę na Tożsamość).

477. [AI · name] 증명의 깃털+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19198].name
   EN: Plume of Proof+
   PL: Pióro Dowodu+

478. [AI · desc] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, 관통 유형 <style="upgradeHighlight">또는 탐식 속성</style>인 모든 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 <style="upgradeHighlight">(자신이 보유한 부정적인 효과 수 + 1)</style>만큼 [AttackUp]를 얻음 (최대 <style="upgradeHighlight">4</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19199].desc
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to all Pierce Attack Type <style="upgradeHighlight">or Gluttony Affinity</style> Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain <style="upgradeHighlight">(# of negative effects on self + 1)</style> [AttackUp]. (max <style="upgradeHighlight">4</style>)
   PL: Umiejętność 2 typu Kłucia zyskuje Poziom Ataku +2; przy 2 monetach lub mniej efekt jest wzmocniony: Poziom Ataku +2 i Moc Starcia +(2/liczba monet).\n- Tożsamości Sojuszu Wyzwolenia Technologii: efekt zmienia się i stosuje do wszystkich podstawowych Umiejętności ataku typu Kłucia <style="upgradeHighlight">lub Grzechu Obżarstwa</style>\n\nNa początku tury Tożsamości Sojuszu Wyzwolenia Technologii zyskują <style="upgradeHighlight">(liczba posiadanych ujemnych efektów + 1)</style> [AttackUp] (maks. <style="upgradeHighlight">4</style>).

479. [AI · name] 튿어진 소매+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19199].name
   EN: Torn Hems+
   PL: Podarte Rękawy+

480. [AI · desc] 타격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 디에치 협회 소속 인격은 참격, 관통 기본 공격 스킬에도 효과가 적용되고 방어 레벨 감소 1 추가로 부여\n\n디에치 협회 소속 인격이 버림 스킬을 사용하여 자신의 스킬을 버렸다면, 다음 턴 시작 시 <style="upgradeHighlight">(버린 스킬의 등급 + 1)</style>만큼 공격 레벨 증가 얻음 (가장 높은 등급으로 계산, 최대 <style="upgradeHighlight">4</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19202].desc
   EN: When winning a Clash with a Blunt Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Dieci Association Identities: above effect applies to Slash and Pierce Base Attack Skills as well; inflict 1 additional Defense Level Down\n\nIf a Dieci Association Identity Discarded their own Skill using a Discard Skill, gain <style="upgradeHighlight">(rank of the Discarded Skill + 1)</style> Offense Level Up at the next Turn Start. (if multiple are discarded, take the highest value; max <style="upgradeHighlight">4</style>)
   PL: Przy wygranej Starciu podstawową Umiejętnością ataku Uderzenia nakłada na cel 2 Spadku Poziomu Obrony na następną turę (1 raz na turę na Tożsamość; nie kumuluje się na tym samym wrogu).\n- Tożsamości Stowarzyszenia Dieci: efekt stosuje się również do podstawowych Umiejętności ataku Cięcia i Kłucia oraz nakłada dodatkowo 1 Spadek Poziomu Obrony\n\nJeżeli Tożsamość Stowarzyszenia Dieci odrzuciła własną Umiejętność Umiejętnością Odrzucenia, na początku następnej tury zyskuje Wzrost Poziomu Ataku równy (Ranga odrzuconej Umiejętności<style="upgradeHighlight"> + 1</style>) (liczone wg najwyższej rangi; maks. <style="upgradeHighlight">4</style>).

481. [AI · name] 포켓 암기 노트+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19202].name
   EN: Pocket Flashcards+
   PL: Kieszonkowe Fiszki+

482. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력 또는 특수 화상을 부여할 경우, 모든 적에게 <style="upgradeHighlight">[Combustion] 5</style> 무작위로 나누어 부여.\n\n<style="upgradeHighlight">분노 공명</style>을 발동하였다면 전투 시작 시, 모든 적에게 <style="upgradeHighlight">[Combustion] 위력 8</style> 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29001].desc
   EN: When applying [Combustion] Potency or 'Unique Burn' to an enemy with [Combustion] or 'Unique Burn', randomly inflict a total of <style="upgradeHighlight">5 [Combustion]</style> between all enemies.\n\nWhen activating <style="upgradeHighlight">Wrath Resonance</style>, randomly inflict a total of <style="upgradeHighlight">8 [Combustion] Potency</style> between all enemies at Combat Start.
   PL: Gdy Umiejętność nakłada Moc [Combustion] lub Szczególne Podpalenie wroga w stanie [Combustion] lub 'Szczególnego Podpalenia', losowo dzieli <style="upgradeHighlight">5 [Combustion]</style> między wszystkich wrogów.\n\nPrzy wywołaniu <style="upgradeHighlight">Rezonansu Gniewu</style>, na początku walki losowo dzieli <style="upgradeHighlight">8 Moc [Combustion]</style> między wszystkich wrogów.

483. [AI · name] 지옥나비의 꿈++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29001].name
   EN: Hellterfly’s Dream++
   PL: Sen Piekielnego Motyla++

484. [AI · desc] 전투 시작 시 적 <style="upgradeHighlight">전체(환상체일 경우, 모든 부위)에게 [Combustion] 위력 3</style> 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29003].desc
   EN: Combat Start: <style="upgradeHighlight">inflict 3 [Combustion] Potency on all enemies (or all Abnormality parts)</style>.
   PL: Na początku walki nakłada <style="upgradeHighlight">3 Moc [Combustion] na wszystkich wrogów (w przypadku Anomalii — wszystkie Partie)</style>.

485. [AI · name] 재에서 재로++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29003].name
   EN: Ashes to Ashes++
   PL: Z Popiołu w Popiół++

486. [AI · desc] [Laceration] 위력 또는 특수 출혈을 부여하는 스킬 또는 분노 속성의 스킬을 사용하여 적에게 적중 시, 대상에게 [Laceration] 위력 5, <style="upgradeHighlight">[Laceration] 횟수 1 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29005].desc
   EN: When hitting an enemy with a Skill that inflicts [Laceration] Potency or 'Unique Bleed', or with a Wrath Affinity Skill, <style="upgradeHighlight">inflict 5 [Laceration] Potency and +1 [Laceration] Count</style>.
   PL: Przy trafieniu wroga Umiejętnością nakładającą Moc [Laceration] lub Szczególne Krwawienie albo Umiejętnością atrybutu Gniewu, nakłada 5 Moc [Laceration] i <style="upgradeHighlight">+1 Licznika [Laceration]</style> na cel.

487. [AI · name] 상처붙이++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29005].name
   EN: Wound Clerid++
   PL: Wtapiacz Ran++

488. [AI · desc] [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 색욕 속성의 스킬을 사용하여 적에게 적중 시, 대상에게 [Combustion] 위력 4 부여.\n\n턴 시작 시 [Combustion] 위력 20 이상을 보유한 적의 경우, <style="upgradeHighlight">[Combustion] 위력이 2.5배</style>로 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29009].desc
   EN: When hitting an enemy with a Lust Affinity Skill or a Skill that inflicts [Combustion] Potency or 'Unique Burn', inflict 4 [Combustion] Potency.\n\nTurn Start: If the enemy has 20+ [Combustion] Potency, <style="upgradeHighlight">(Current [Combustion] Potency on enemy) x2.5</style>
   PL: Przy trafieniu wroga Umiejętnością nakładającą Moc [Combustion] lub Szczególne Podpalenie albo Umiejętnością atrybutu Żądzy, nakłada 4 Moc [Combustion] na cel.\n\nNa początku tury, jeżeli wróg ma 20+ Moc [Combustion], <style="upgradeHighlight">Moc [Combustion] rośnie 2.5 razy</style>.

489. [AI · name] 작열우모++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29009].name
   EN: Fiery Down++
   PL: Żarzące Pióro++

490. [AI · desc] 턴 시작 시, <style="upgradeHighlight">무작위 아군 둘</style>이 [AttackDmgUp] 2 얻음.\n\n색욕 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [AttackDmgUp] 2 추가로 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29010].desc
   EN: Turn Start: apply 2 [AttackDmgUp] to <style="upgradeHighlight">2 random allies</style>.\n\nPrioritizes allies with Lust Affinity Attack Skills; apply 2 additional [AttackDmgUp] to the said allies.
   PL: Na początku tury <style="upgradeHighlight">dwóch losowych sojuszników</style> zyskuje 2 [AttackDmgUp].\n\nPierwszeństwo mają sojusznicy z Umiejętnościami ataku atrybutu Żądzy; ci sojusznicy zyskują dodatkowo 2 [AttackDmgUp].

491. [AI · name] 블러디 가젯++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29010].name
   EN: Bloody Gadget++
   PL: Krwawy Gadżet++

492. [AI · desc] 스킬을 사용하여 <style="upgradeHighlight">적에게 적중 시 1 이상의 체력 피해를 입혔다면</style>, 대상에게 [Burst] 위력 3 부여.\n\n참격 스킬을 사용할 경우, 효과가 강화되어 [Burst] 위력 5 부여, <style="upgradeHighlight">[Burst] 횟수 1 증가.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29013].desc
   EN: Whenever an ally deals <style="upgradeHighlight">1+ HP damage to an enemy with a Skill</style>, inflict 3 [Burst] Potency on target.\n\nWhen using a Slash Skill, inflict 5 [Burst] Potency and <style="upgradeHighlight">+1 [Burst] Count</style> instead.
   PL: Gdy Umiejętność zada wrogowi <style="upgradeHighlight">co najmniej 1 obrażeń HP</style>, nakłada 3 Moc [Burst] na cel.\n\nUmiejętność Cięcia: efekt jest wzmocniony i nakłada 5 Moc [Burst] oraz <style="upgradeHighlight">+1 Licznika [Burst]</style>.

493. [AI · name] 부적 묶음++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29013].name
   EN: Talisman Bundle++
   PL: Plik Talizmanów++

494. [AI · desc] 흐트러짐 상태의 적에게 스킬을 사용하여 <style="upgradeHighlight">가하는 피해량 +15%.</style>\n\n진동 위력, 진동 횟수를 부여하거나, 진폭 변환, 진동 폭발, 진폭 얽힘 효과를 보유한 스킬 또는 나태 속성 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">피해량 +30%.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29015].desc
   EN: Skills deal <style="upgradeHighlight">+15% damage</style> to Staggered enemies.\n\nIf the Skill inflicts Tremor Potency, Tremor Count, triggers Amplitude Conversion, Tremor Burst, or Amplitude Entanglement, or if the Skill's Affinity was Sloth, deal <style="upgradeHighlight">+30% damage</style> instead.
   PL: Umiejętności zadają wrogom w stanie Oszołomienia <style="upgradeHighlight">+15% obrażeń</style>.\n\nJeżeli Umiejętność nakłada Moc Wstrząsu lub Licznik Wstrząsu, wywołuje Konwersję Amplitudy, Wybuch Wstrząsu lub Splątanie Amplitudy albo atrybut Lenistwa, zamiast tego zadaje <style="upgradeHighlight">+30% obrażeń</style>.

495. [AI · name] 고혈++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29015].name
   EN: Blood, Sweat, and Tears++
   PL: Krew, Pot i Łzy++

496. [AI · desc] 흐트러짐 상태가 아닌 적에게 탐식 속성 스킬을 사용하여 적중하였거나 또는 스킬 효과로 [Vibration] 위력을 부여할 경우, 모든 적(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Vibration] 위력 8</style> 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29016].desc
   EN: After hitting a non-Staggered enemy by using a Gluttony Affinity Skill, or inflicting [Vibration] Potency using Skill effects, randomly inflict a total of <style="upgradeHighlight">8 [Vibration] Potency</style> between all enemies(or all Abnormality parts).
   PL: Po trafieniu wroga niebędącego w stanie Oszołomienia Umiejętnością atrybutu Obżarstwa albo nakładaniu Moc [Vibration] efektem Umiejętności, losowo dzieli <style="upgradeHighlight">8 Moc [Vibration]</style> między wszystkich wrogów (w przypadku Anomalii — wszystkie Partie).

497. [AI · name] 초록빛 결실++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29016].name
   EN: Green Spirit++
   PL: Zielony Owoc++

498. [AI · desc] 턴 시작 시, <style="upgradeHighlight">무작위 적 셋</style>(환상체일 경우, 모든 부위)에게 [Burst] 위력 4 부여.\n\n탐식 완전 공명을 발동하였다면 전투 시작 시, 모든 적에게 <style="upgradeHighlight">[Burst] 위력 4</style> 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29018].desc
   EN: Turn Start: inflict 4 [Burst] Potency on <style="upgradeHighlight">3 random enemies</style>(or all Abnormality parts).\n\nWhen activating Gluttony Absolute Resonance, inflict <style="upgradeHighlight">4 [Burst] Potency</style> on all enemies at Combat Start.
   PL: Na początku tury nakłada 4 Moc [Burst] na <style="upgradeHighlight">trzech losowych wrogów</style> (w przypadku Anomalii — wszystkie Partie).\n\nPrzy wywołaniu Pełnego Rezonansu Obżarstwa, na początku walki nakłada <style="upgradeHighlight">4 Moc [Burst]</style> na wszystkich wrogów.

499. [AI · name] 장미 면류관++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29018].name
   EN: Crown of Roses++
   PL: Korona z Róż++

500. [AI · desc] 턴 시작 시 흐트러짐 상태인 적들이 있을 경우, 대상은 흐트러짐 상태에서 풀려나는 대신 <style="upgradeHighlight">(12+흐트러짐 단계x6)만큼</style> [Laceration] 위력을 얻고 그 수치만큼 이번 턴과 다음 턴 동안 대상에게 [AttackDown]와 <style="upgradeHighlight">[DefenseDown]</style> 부여(동일한 적에게는 전투 당 1회 발동하며, 흐트러짐 상태에서 풀려나지 않는 특정 적에게는 발동하지 않음).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29020].desc
   EN: Turn Start: If there are Staggered enemies, un-Stagger enemies. Then, inflict <style="upgradeHighlight">(12 + Stagger LV x 6) [Laceration] Potency</style> and <style="upgradeHighlight">(12 + Stagger LV x 6)</style> [AttackDown] and <style="upgradeHighlight">[DefenseDown]</style> on them this turn and next turn. (Activates once per enemy per Encounter. Does not activate against certain enemies that do not recover from Stagger)
   PL: Na początku tury, jeżeli są wrogowie w stanie Oszołomienia, zamiast dochodzić do siebie z Oszołomienia otrzymują <style="upgradeHighlight">(12+poziom Oszołomienia x 6)</style> Moc [Laceration] oraz [AttackDown] równy tej wartości i <style="upgradeHighlight">[DefenseDown]</style> w tej i następnej turze (uruchamia się 1 raz na potyczkę na tego samego wroga; nie uruchamia się na szczególnych wrogach nie dochodzących do siebie z Oszołomienia).

501. [AI · name] 흰 목화++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29020].name
   EN: White Gossypium++
   PL: Białe Gossypium++

502. [AI · desc] 스킬 효과로 [Burst] 위력을 부여할 때마다 대상에게 <style="upgradeHighlight">[Burst] 위력 3</style>, [Burst] 횟수 1 부여.\n\n<style="upgradeHighlight">우울 속성 스킬을 사용할 경우, 효과가 강화되어 [Burst] 위력 3, [Burst] 횟수 2 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29023].desc
   EN: When inflicting [Burst] Potency with Skill effects, Inflict <style="upgradeHighlight">3 [Burst] Potency</style> and +1 [Burst] Count on target.\n\n<style="upgradeHighlight">If the Skill's Affinity was Gloom, inflict 3 [Burst] Potency and +2 [Burst] Count instead.</style>
   PL: Za każdym razem, gdy Umiejętność nakłada Moc [Burst], nakłada <style="upgradeHighlight">3 Moc [Burst]</style> i 1 Licznika [Burst] na cel.\n\n<style="upgradeHighlight">Umiejętność atrybutu Posępności: efekt jest wzmocniony i nakłada 3 Moc [Burst] oraz 2 Liczniki [Burst].</style>

503. [AI · name] 벼락가지++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29023].name
   EN: Thunderbranch++
   PL: Gałąź Gromu++

504. [AI · desc] 타격 스킬 또는 오만 속성 스킬을 사용하여 적에게 적중 시, 대상에게 <style="upgradeHighlight">5만큼의 정신력 고정 피해를 입힘.</style>\n\n정신력이 0 미만인 아군이 <style="upgradeHighlight">가하는 피해량 +25%</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29027].desc
   EN: When hitting an enemy with a Blunt Skill or a Pride Affinity Skill, inflict <style="upgradeHighlight">5 fixed SP damage on target</style>.\n\nAllies with less than 0 SP deal +<style="upgradeHighlight">25% damage</style>.
   PL: Przy trafieniu wroga Umiejętnością Obuchową lub atrybutu Pychy, zadaje celowi <style="upgradeHighlight">5 obrażeń stałych Poczytalności</style>.\n\nSojusznicy z Poczytalnością poniżej 0 zadają <style="upgradeHighlight">+25% obrażeń</style>.

505. [AI · name] 가장 낮은 별++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29027].name
   EN: Lowest Star++
   PL: Najniższa Gwiazda++

506. [AI · desc] 웨이브 첫 턴 시작 시, 적 전체(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Vibration] 위력 5, [Vibration] 횟수 5 부여.</style>\n\n질투 속성 스킬을 사용하여 적에게 적중 시, 대상에게 <style="upgradeHighlight">[Vibration] 위력 3 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29031].desc
   EN: First Turn Start of a wave: inflict <style="upgradeHighlight">5 [Vibration] Potency and 5 [Vibration] Count to all enemies</style> (or all Abnormality parts)\n\nWhen hitting an enemy with an Envy Affinity Skill, inflict <style="upgradeHighlight">3 [Vibration] Potency</style> on target.
   PL: Na pierwszym początku tury fali nakłada <style="upgradeHighlight">5 Moc [Vibration] i 5 Liczniki [Vibration]</style> na wszystkich wrogów (w przypadku Anomalii — wszystkie Partie).\n\nPrzy trafieniu wroga Umiejętnością atrybutu Zazdrości, nakłada <style="upgradeHighlight">3 Moc [Vibration]</style> na cel.

507. [AI · name] 닉시 다이버전스++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29031].name
   EN: Nixie Divergence++
   PL: Dywergencja Nixie++

508. [AI · desc] 턴 시작 시, 적 전체에게 <style="upgradeHighlight">5만큼 질투 피해</style>를 입힘.\n\n대상의 체력이 50% 미만이면 <style="upgradeHighlight">[ResultReduction] 2 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29035].desc
   EN: Turn Start: deal <style="upgradeHighlight">5 fixed Envy Affinity damage</style> to all enemies.\n\n<style="upgradeHighlight">Inflict 2 [ResultReduction]</style> to enemies with 50% or less HP.
   PL: Na początku tury zadaje <style="upgradeHighlight">5 obrażeń stałych atrybutu Zazdrości</style> wszystkim wrogom.\n\nNakłada <style="upgradeHighlight">2 [ResultReduction]</style> na celów z HP 50% lub mniejszym.

509. [AI · name] 저주 인형++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29035].name
   EN: Voodoo Doll++
   PL: Laleczka Voodoo++

510. [AI · desc] 집중 전투 방식이 아닌 전투 스테이지 입장 시, 모든 적에게 <style="upgradeHighlight">최대 체력 30%만큼</style> 고정 피해를 입힘.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29036].desc
   EN: At the start of a non-Focused Encounter, all enemies <style="upgradeHighlight">take fixed damage equal to 30% of their Max HP</style>.
   PL: Na początku spotkania innego niż potyczki skupione zadaje wszystkim wrogom obrażenia stałe równe <style="upgradeHighlight">30% Maks. HP</style>.

511. [AI · name] 카르밀라++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29036].name
   EN: Carmilla++
   PL: Carmilla++

512. [AI · desc] 아군이 스킬 효과로 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여할 때마다 해당 인격이 다음 턴에 <style="upgradeHighlight">공격 레벨이 2 증가</style> (최대 4).\n\n우울 또는 분노 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [Sinking] 위력 또는 [Sinking] 횟수를 부여할 때마다 다음 턴에 <style="upgradeHighlight">공격 레벨이 3 증가 (최대 6)</style>.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29041].desc
   EN: Whenever an ally inflicts [Sinking] Potency, Count, or 'Unique Sinking' on enemies with Skill Effects, the ally <style="upgradeHighlight">gains 2 'Offense Level' next turn</style>. (Max 4)\n\nAllies with Gloom or Wrath Affinity Attack Skills, upon inflicting [Sinking] Potency or Count on enemies with Skill Effects, <style="upgradeHighlight">gain 3 'Offense Level' next turn instead. (Max 6)</style>
   PL: Za każdym razem, gdy sojusznik nakłada na wroga Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie efektem Umiejętności, ta Tożsamość zyskuje <style="upgradeHighlight">Poziom Ataku +2</style> na następną turę (maks. 4).\n\nSojusznicy z Umiejętnościami ataku atrybutu Posępności lub Gniewu: przy każdym nałożeniu Moc [Sinking] lub Licznika [Sinking] zyskują zamiast tego <style="upgradeHighlight">Poziom Ataku +3 na następną turę (maks. 6)</style>.

513. [AI · name] 적색 지령++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29041].name
   EN: Red Order++
   PL: Czerwony Rozkaz++

514. [AI · desc] 아군이 스킬 효과로 적에게 부여하는 <style="upgradeHighlight">[Laceration] 위력 수치가 2.5배로 적용.</style>\n\n턴 종료 시 [Laceration] 또는 특수 출혈에 걸린 적들이 다음 턴에 속도가 3만큼 감소.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29042].desc
   EN: Against enemies, allies inflict <style="upgradeHighlight">x2.5 [Laceration] Potency</style> with Skill effects.\n\nTurn End: enemies with [Laceration] or 'Unique Bleed' lose 3 Speed next turn.
   PL: Sojusznicy nakładają wrogom <style="upgradeHighlight">2.5 razy mocniej Moc [Laceration]</style> efektami Umiejętności.\n\nNa koniec tury wrogowie z [Laceration] lub 'Szczególnym Krwawieniem' tracą 3 Szybkości na następną turę.

515. [AI · name] 연기와 철조망++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29042].name
   EN: Smokes and Wires++
   PL: Dym i Druty++

516. [AI · desc] 분노 공명을 발동하였거나 [Charge] 횟수 또는 특수 충전을 획득하거나 부여하는 스킬을 사용할 경우, 다음 턴 시작 시 모든 아군이 <style="upgradeHighlight">[Charge] 횟수 4 증가</style> (턴 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29043].desc
   EN: When activating Wrath Resonance or using a Skill that gains or applies [Charge] Count or 'Unique Charge', all allies <style="upgradeHighlight">gain +4 [Charge] Count</style> at the next Turn Start. (Once per turn)
   PL: Przy Rezonansie Gniewu albo użyciu Umiejętności zyskującej lub nakładającej Licznik [Charge] lub Szczególne Ładowanie, wszyscy sojusznicy zyskują <style="upgradeHighlight">+4 Liczniki [Charge]</style> na początku następnej tury (1 raz na turę).

517. [AI · name] 사원증++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29043].name
   EN: Employee Card++
   PL: Karta Pracownika++

518. [AI · desc] 스킬을 사용하여 적에게 적중 시, 다음 턴에 대상에게 <style="upgradeHighlight">[Vibration] 위력 2 부여.</style>\n\n분노 속성 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">[Vibration] 위력 4 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29044].desc
   EN: When hitting an enemy with a Skill, inflict <style="upgradeHighlight">2 [Vibration] Potency</style> next turn.\n\nIf the Skill's Affinity was Wrath, inflict <style="upgradeHighlight">4 [Vibration] Potency instead</style>.
   PL: Przy trafieniu wroga Umiejętnością, nakłada <style="upgradeHighlight">2 Moc [Vibration]</style> na cel na następną turę.\n\nUmiejętność atrybutu Gniewu: zamiast tego nakłada <style="upgradeHighlight">4 Moc [Vibration]</style>.

519. [AI · name] 진동형 팔찌++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29044].name
   EN: Oscillating Bracelet++
   PL: Oscylująca Bransoletka++

520. [AI · desc] 턴 종료 시, [Combustion] 상태인 적에게 대상이 보유한 [Combustion] 횟수의 절반 만큼을 소모하여 ([Combustion] 위력 x 소모한 [Combustion] 횟수)만큼 추가 분노 피해를 입힘. <style="upgradeHighlight">(화상 횟수 최대 10 소모)</style>\n\n불꽃의 편린 효과로 소모한 [Combustion] 횟수만큼, 다음 턴 동안 대상의 방어 레벨이 감소 <style="upgradeHighlight">(최대 8).</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29045].desc
   EN: Turn End: consume half of [Combustion] Count on enemies with [Combustion] to deal ([Combustion] Potency x consumed [Combustion] Count) bonus Wrath damage. <style="upgradeHighlight">(can consume up to 10 [Combustion] Count)</style>\n\nTargets lose ([Combustion] Count consumed by Glimpse of Flames) Defense Levels for the next turn. <style="upgradeHighlight">(max 8)</style>
   PL: Na koniec tury, wrogom w stanie [Combustion] zużywa połowę ich Liczników [Combustion], zadając dodatkowe obrażenia Gniewu (Moc [Combustion] x zużyte Liczniki [Combustion]). <style="upgradeHighlight">(zużywa maks. 10 Liczników [Combustion])</style>\n\nNa następną turę cel traci Poziom Obrony równy Licznikom [Combustion] zużytym przez Ułamek Płomienia <style="upgradeHighlight">(maks. 8)</style>.

521. [AI · name] 불꽃의 편린++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29045].name
   EN: Glimpse of Flames++
   PL: Ułamek Płomienia++

522. [AI · desc] 턴 종료 시, 모든 적에게 <style="upgradeHighlight">(현재 속도 +2)만큼</style> [Burst] 위력을 부여.\n\n색욕 완전 공명을 발동하였다면 전투 시작 시, 무작위 적 하나에게 <style="upgradeHighlight">[Burst] 위력 5, [Burst] 횟수 4 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29047].desc
   EN: Turn End: Inflict [Burst] Potency on all enemies equal to <style="upgradeHighlight">(their current Speed values + 2)</style>.\n\nWhen activating Lust Absolute Resonance, apply <style="upgradeHighlight">5 [Burst] Potency and +4 [Burst] Count</style> to a random enemy at Combat Start.
   PL: Na koniec tury nakłada Moc [Burst] równą <style="upgradeHighlight">(ich bieżącej Szybkości + 2)</style> wszystkim wrogom.\n\nPrzy wywołaniu Pełnego Rezonansu Żądzy, na początku walki nakłada <style="upgradeHighlight">5 Moc [Burst] i 4 Liczniki [Burst]</style> na losowego wroga.

523. [AI · name] 가시 올가미++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29047].name
   EN: Barbed Lasso++
   PL: Kolczaste Lasso++

524. [AI · desc] 스킬 효과로 [Laceration] 위력 또는 특수 출혈을 부여할 때마다 대상에게 <style="upgradeHighlight">[Laceration] 위력 3</style>, [Laceration] 횟수 1 부여.\n\n색욕 속성 스킬을 사용할 경우, 효과가 강화되어 [Laceration] 위력 3, <style="upgradeHighlight">[Laceration] 횟수 2 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29048].desc
   EN: When inflicting [Laceration] Potency or 'Unique Bleed' with Skill effects, inflict <style="upgradeHighlight">3 [Laceration] Potency</style> and +1 [Laceration] Count.\n\nIf the Skill's Affinity was Lust, inflict 3 [Laceration] Potency and <style="upgradeHighlight">+2 [Laceration] Count</style> instead.
   PL: Za każdym razem, gdy Umiejętność nakłada Moc [Laceration] lub Szczególne Krwawienie, nakłada <style="upgradeHighlight">3 Moc [Laceration]</style> i 1 Licznika [Laceration] na cel.\n\nUmiejętność atrybutu Żądzy: zamiast tego nakłada 3 Moc [Laceration] i <style="upgradeHighlight">2 Liczniki [Laceration]</style>.

525. [AI · name] 녹슨 커터 나이프++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29048].name
   EN: Rusted Cutting Knife++
   PL: Zardzewiały Nóż++

526. [AI · desc] [Sinking] 위력 또는 특수 침잠을 부여하는 스킬을 사용하여 적에게 적중 시 체력 피해를 입혔다면, 턴 종료 시 대상에게 <style="upgradeHighlight">[Sinking] 위력 4, [Sinking] 횟수 3 부여</style> (동일한 적에게는 턴 당 1회 발동).\n\n우울 또는 색욕 공명을 발동하였다면 전투 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 [Sinking] 위력 3, [Sinking] 횟수 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29049].desc
   EN: When hitting and dealing HP damage to an enemy with a Skill that inflicts [Sinking] Potency or 'Unique Sinking', inflict <style="upgradeHighlight">4 [Sinking] Potency and +3 [Sinking] Count</style> at Turn End. (Once per enemy per turn)\n\nWhen activating Gloom or Lust Resonance, inflict 3 [Sinking] Potency and +3 [Sinking] Count to all enemies(for Abnormalities, a random Part) at Combat Start.
   PL: Przy zadaniu obrażeń HP trafieniu wroga Umiejętnością nakładającą Moc [Sinking] lub Szczególne Zatonięcie, na koniec tury nakłada <style="upgradeHighlight">4 Moc [Sinking] i 3 Liczniki [Sinking]</style> na cel (uruchamia się 1 raz na turę na tego samego wroga).\n\nPrzy wywołaniu Rezonansu Posępności lub Żądzy, na początku walki nakłada 3 Moc [Sinking] i 3 Liczniki [Sinking] wszystkim wrogom (w przypadku Anomalii — losowa Partia).

527. [AI · name] 가시밭길++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29049].name
   EN: Thorny Path++
   PL: Kolczasta Ścieżka++

528. [AI · desc] 웨이브 첫 턴 시작 시, 모든 적(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Laceration] 위력 4, [Laceration] 횟수 20 부여.</style>\n\n턴 시작 시 [Laceration] 상태인 적의 공격 레벨과 방어 레벨이 이번 턴 동안 <style="upgradeHighlight">([Laceration] 위력 / 2)만큼 감소</style> ([Laceration] 위력 30 스택 시, 효과 최대).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29050].desc
   EN: First Turn Start of a wave: inflict <style="upgradeHighlight">4 [Laceration] Potency and +20 [Laceration] Count</style> to all enemies (or all Abnormality parts).\n\nTurn Start: enemies with [Laceration] lose <style="upgradeHighlight">([Laceration] Potency/2)</style> 'Offense Level' and 'Defense Level' for the turn. (Maxes out at 30 [Laceration] Potency stack)
   PL: Na pierwszym początku tury fali nakłada <style="upgradeHighlight">4 Moc [Laceration] i 20 Liczników [Laceration]</style> wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa początku tury wrogowie w stanie [Laceration] tracą Poziom Ataku i Poziom Obrony równy <style="upgradeHighlight">(Moc [Laceration]/2)</style> w tej turze (efekt osiąga maksimum przy 30 Mocy [Laceration]).

529. [AI · name] 붉게 물든 목화++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29050].name
   EN: Red-stained Gossypium++
   PL: Poplamione Krwią Gossypium++

530. [AI · desc] 아군이 스킬 효과로 획득하는 <style="upgradeHighlight">[Breath] 위력 수치가 2배</style>로 적용.\n\n아군이 적을 처치하였다면, 다음 턴 시작 시 <style="upgradeHighlight">[Breath] 위력 4</style>, [Breath] 횟수 2 얻음 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29051].desc
   EN: Allies gain <style="upgradeHighlight">2x [Breath] Potency</style> from Skill effects.\n\nWhen an ally defeats an enemy, they gain <style="upgradeHighlight">4 [Breath] Potency</style> and +2 [Breath] Count at the next Turn Start. (Once per turn)
   PL: Moc [Breath] zyskiwana przez sojuszników efektami Umiejętności <style="upgradeHighlight">działa 2 razy mocniej</style>.\n\nGdy sojusznik pokona wroga, na początku następnej tury zyskuje <style="upgradeHighlight">4 Moc [Breath]</style> i 2 Liczniki [Breath] (1 raz na turę).

531. [AI · name] 돌무덤++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29051].name
   EN: Stone Tomb++
   PL: Kamienny Grób++

532. [AI · desc] 턴 시작 시, <style="upgradeHighlight">무작위 아군 셋</style>이 [Charge] 횟수 3 증가 (스킬을 사용하여 [Charge] 횟수 또는 특수 충전을 획득하는 인격을 우선으로 지정).\n\n나태 공명을 발동하였다면 전투 시작 시, 무작위 아군 중 한 명이 <style="upgradeHighlight">[Charge] 횟수 5 증가.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29052].desc
   EN: Turn Start: <style="upgradeHighlight">three random allies</style> gain +3 [Charge] Count. (Prioritizes Identities with Skills that gain [Charge] Count or 'Unique Charge')\n\nWhen activating Sloth Resonance, one random ally <style="upgradeHighlight">gains +5 [Charge] Count</style> at Combat Start.
   PL: Na początku tury <style="upgradeHighlight">trzech losowych sojuszników</style> zyskuje +3 Liczniki [Charge] (pierwszeństwo mają Tożsamości z Umiejętnościami zyskującymi Licznik [Charge] lub Szczególne Ładowanie).\n\nPrzy wywołaniu Rezonansu Lenistwa, na początku walki 1 losowy sojusznik zyskuje <style="upgradeHighlight">+5 Liczniki [Charge]</style>.

533. [AI · name] 휴대용 전지 소켓++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29052].name
   EN: Portable Battery Socket++
   PL: Przenośne Gniazdo Baterii++

534. [AI · desc] 웨이브 첫 턴 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 <style="upgradeHighlight">[Combustion] 위력 8, [Combustion] 횟수 3 부여.</style>\n\n<style="upgradeHighlight">나태 공명을 발동하였다면</style> 전투 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 [Combustion] 위력 4, <style="upgradeHighlight">[Combustion] 횟수 3 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29053].desc
   EN: First Turn Start of a wave: inflict <style="upgradeHighlight">8 [Combustion] Potency and +3 [Combustion] Count</style> to all enemies (for Abnormalities, one random Part)\n\nWhen activating <style="upgradeHighlight">Sloth Resonance</style>, inflict 4 [Combustion] Potency and <style="upgradeHighlight">+3 [Combustion] Count</style> to all enemies (for Abnormalities, one random Part) at Combat Start.
   PL: Na pierwszym początku tury fali nakłada <style="upgradeHighlight">8 Moc [Combustion] i 3 Liczniki [Combustion]</style> wszystkim wrogom (w przypadku Anomalii — losowa Partia).\n\n<style="upgradeHighlight">Przy wywołaniu Rezonansu Lenistwa</style>, na początku walki nakłada 4 Moc [Combustion] i <style="upgradeHighlight">3 Liczniki [Combustion]</style> wszystkim wrogom (w przypadku Anomalii — losowa Partia).

535. [AI · name] 먼지에서 먼지로++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29053].name
   EN: Dust to Dust++
   PL: Z Pyłu w Pył++

536. [AI · desc] 턴 시작 시, 모든 적(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Vibration] 위력을 (5 + 현재 턴 x 2) 부여</style>, [Vibration] 횟수 3 부여.\n\n턴 종료 시, 모든 적(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[VibrationExplosion] 효과 2회 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29055].desc
   EN: Turn Start: inflict <style="upgradeHighlight">(5 + Current Turn Count x 2) [Vibration] Potency</style> and +3 [Vibration] Count on all enemies (or all Abnormality parts).\n\nTurn End: trigger <style="upgradeHighlight"> 2 [VibrationExplosion]</style> on all enemies (or all Abnormality parts).
   PL: Na początku tury nakłada <style="upgradeHighlight">(5 + bieżąca tura x 2) Moc [Vibration]</style> i 3 Liczniki [Vibration] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa koniec tury wywołuje <style="upgradeHighlight">[VibrationExplosion] 2 razy</style> na wszystkich wrogach (w przypadku Anomalii — wszystkie Partie).

537. [AI · name] 폭우++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29055].name
   EN: Downpour++
   PL: Ulewa++

538. [AI · desc] 턴 시작 시, 적 전체(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Burst] 위력 6</style>, [Burst] 횟수 3 부여.\n\n턴 종료 시, 모든 적(환상체일 경우, 모든 부위)이 (파열 위력 x 파열 횟수)만큼 탐식 피해를 입음. <style="upgradeHighlight">(파열 횟수 최대 10까지 적용)</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29060].desc
   EN: Turn Start: inflict <style="upgradeHighlight">6 [Burst] Potency</style> and +3 [Burst] Count on all enemies. (or all Abnormality Parts)\n\nTurn End: Inflict ([Burst] Potency x [Burst] Count) Gluttony damage to all enemies. (for Abnormalities, all Parts) <style="upgradeHighlight">(counts up to 10 Rupture Count)</style>
   PL: Na początku tury nakłada <style="upgradeHighlight">6 Moc [Burst]</style> i 3 Liczniki [Burst] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa koniec tury wszyscy wrogowie (w przypadku Anomalii — wszystkie Partie) otrzymują obrażenia Obżarstwa równe (Moc Rozdarcia x Liczniki Rozdarcia) <style="upgradeHighlight">(liczy do 10 Liczników Rozdarcia)</style>.

539. [AI · name] 쾌감++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29060].name
   EN: Thrill++
   PL: Ekscytacja++

540. [AI · desc] 턴 종료 시, [Charge] 횟수와 특수 충전을 합하여 7 이상 보유한 아군이 다음 턴에 <style="upgradeHighlight">[Agility] 3 얻음.</style>\n\n우울 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 다음 턴에 <style="upgradeHighlight">[Agility] 4</style>, [ResultEnhancement] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29062].desc
   EN: Turn End: allies with 7+ ([Charge] Count + 'Unique Charge') gain <style="upgradeHighlight">3 [Agility] next turn.</style>\n\nIf the ally has Gloom Affinity Skills, gain <style="upgradeHighlight">4 [Agility]</style> and 1 [ResultEnhancement] next turn instead.
   PL: Koniec tury: sojusznicy z łącznie 7+ Liczników [Charge] i Szczególnego Ładowania zyskują <style="upgradeHighlight">3 [Agility] na następną turę.</style>\n\nSojusznicy z Umiejętnościami ataku Posępności: zamiast tego zyskują <style="upgradeHighlight">4 [Agility]</style> i 1 [ResultEnhancement] na następną turę.

541. [AI · name] 이력서++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29062].name
   EN: Curriculum Vitae++
   PL: Życiorys++

542. [AI · desc] 전투 시작 시, <style="upgradeHighlight">무작위 아군 둘</style>이 [Breath] 위력 4 얻음 (공격 스킬을 사용하여 [Breath] 횟수를 획득하는 인격을 우선으로 지정).\n\n우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [Breath] 위력 4 얻고 [Breath] 횟수 3 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29063].desc
   EN: Combat Start: <style="upgradeHighlight">two random allies</style> gain 4 [Breath] Potency. (Prioritizes Identities with Attack Skills that gain [Breath] Counts)\n\nPrioritizes allies with Gloom Affinity Attack Skills; those allies gain 4 [Breath] Potency and +3 [Breath] Count.
   PL: Na początku walki <style="upgradeHighlight">dwóch losowych sojuszników</style> zyskuje 4 Moc [Breath] (pierwszeństwo mają Tożsamości z Umiejętnościami ataku zyskującymi Liczniki [Breath]).\n\nPierwszeństwo mają sojusznicy z Umiejętnościami ataku atrybutu Posępności; ci sojusznicy zyskują 4 Moc [Breath] i +3 Liczniki [Breath].

543. [AI · name] 추억의 펜던트++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29063].name
   EN: Pendant of Nostalgia++
   PL: Wisiorek Nostalgii++

544. [AI · desc] <style="upgradeHighlight">정신력이 없거나 0 미만인 적에게 입히는 피해량 50% 증가.</style>\n\n[Sinking] 위력을 부여하거나 횟수를 증가시키는 스킬일 경우, 추가로 피해량 10% 증가 (특수 <noparse>침잠</noparse> 포함)\n\n정신력이 없는 적에게 [Sinking] 효과가 적용될 경우, 우울 속성 피해를 입히는 대신 이를 포함한 죄악 속성 중 가장 효과적인 속성 피해로 변경.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29065].desc
   EN: <style="upgradeHighlight">Deal +50% damage against enemies that are non-SP units or have less than 0 SP.</style>\n\nIf the Skill inflicts [Sinking] Potency or Count(including 'Unique Sinking'), deal +10% damage in addition to the above.\n\nWhen [Sinking]'s effect applies to enemies that are Non-SP Units, the Affinity of the damage inflicted changes to whatever is the most effective.
   PL: <style="upgradeHighlight">Zadaje +50% obrażeń wrogom bez Poczytalności lub z Poczytalnością poniżej 0.</style>\n\nJeżeli Umiejętność nakłada Moc [Sinking] lub zwiększa Licznik [Sinking] (wliczając Szczególne <noparse>Zatonięcie</noparse>), zadaje dodatkowo +10% obrażeń.\n\nGdy efekt [Sinking] aplikuje się na wrogów bez Poczytalności, zamiast obrażeń Posępności zadaje obrażenia najbardziej efektywnego atrybutu z atrybutów Grzechów zawierających Posępność.

545. [AI · name] 미적 감각++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29065].name
   EN: Artistic Sense++
   PL: Wyczucie Sztuki++

546. [AI · desc] 웨이브 첫 턴 시작 시, 모든 아군이 [Breath] 위력 5 얻고 <style="upgradeHighlight">[Breath] 횟수 5 증가.</style>\n\n<style="upgradeHighlight">오만 공명을 발동하였다면</style> 전투 시작 시, 모든 아군이 [Breath] 위력 3 얻고 <style="upgradeHighlight">[Breath] 횟수 3 증가.</style>\n- [중첩 발동 불가] 흉통 료슈 E.G.O의 패시브 「숨」 발동 시, 이 효과가 발동하지 않음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29066].desc
   EN: First Turn Start of a wave: all allies gain 5 [Breath] Potency and <style="upgradeHighlight">+5 [Breath] Count</style>.\n\nWhen activating <style="upgradeHighlight">Pride Resonance</style>, all allies gain 3 [Breath] Potency and <style="upgradeHighlight">+3 [Breath] Count</style> at Combat Start.\n- [Cannot Stack] When Thoracalgia Ryōshū E.G.O Passive 「Breath」 activates, this effect does not activate
   PL: Na pierwszym początku tury fali wszyscy sojusznicy zyskują 5 Moc [Breath] i <style="upgradeHighlight">+5 Liczniki [Breath].</style>\n\n<style="upgradeHighlight">Przy wywołaniu Rezonansu Pychy</style>, na początku walki wszyscy sojusznicy zyskują 3 Moc [Breath] i <style="upgradeHighlight">+3 Liczniki [Breath].</style>\n- [Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O 「Oddech」 Tożsamości Torakalgia Ryōshū

547. [AI · name] 네뷸라이저++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29066].name
   EN: Nebulizer++
   PL: Nebulizator++

548. [AI · desc] 턴 시작 시, <style="upgradeHighlight">[Charge] 횟수 또는 특수 충전을 보유한 아군이 [AttackDmgUp] 2 얻음.</style>\n\n오만 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 <style="upgradeHighlight">[AttackDmgUp] 3 얻음.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29069].desc
   EN: Turn Start: allies with <style="upgradeHighlight">([Charge] Count + 'Unique Charge') gain 2 [AttackDmgUp]</style>.\n\nIf the ally has Pride Affinity Attack Skills, gain <style="upgradeHighlight">3 [AttackDmgUp] instead.</style>
   PL: Na początku tury <style="upgradeHighlight">sojusznicy z jakimkolwiek Licznikiem [Charge] lub Szczególnym Ładowaniem zyskują 2 [AttackDmgUp].</style>\n\nSojusznicy z Umiejętnościami Pychy: zamiast tego <style="upgradeHighlight">zyskują 3 [AttackDmgUp].</style>

549. [AI · name] 손목 보호대++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29069].name
   EN: Wrist Guards++
   PL: Ochraniacze Nadgarstków++

550. [AI · desc] 아군이 치명타로 가하는 피해량이 1.2배에서 <style="upgradeHighlight">2.5배로 증가.</style>\n\n치명타가 발생하여 [Breath] 횟수를 소모하였을 경우, 해당 인격이 다음 턴에 <style="upgradeHighlight">[AttackUp] 15 얻음</style> (인격 별로 턴 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29070].desc
   EN: Increase the allies' Critical Hit damage multiplier from x1.2 to <style="upgradeHighlight">x2.5.</style>\n\nIf a Critical Hit consumed [Breath] Count, the ally gains <style="upgradeHighlight">15 [AttackUp]</style> next turn. (activates once per Identity, per turn)
   PL: Mnożnik obrażeń Krytyki sojuszników rośnie z 1.2 do <style="upgradeHighlight">2.5.</style>\n\nJeżeli Krytyka zużyła Liczniki [Breath], ta Tożsamość zyskuje <style="upgradeHighlight">15 [AttackUp]</style> na następną turę (uruchamia się 1 raz na turę na Tożsamość).

551. [AI · name] 명경지수++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29070].name
   EN: Clear Mirror, Calm Water++
   PL: Czyste Lustro, Cicha Woda++

552. [AI · desc] 스테이지 시작 시, 모든 아군의 <style="upgradeHighlight">[Charge] 횟수 5 증가.</style>\n\n질투 속성 공격 스킬을 보유하고 있는 아군이 전투에 둘 이상 참여한 경우, 효과가 강화되어 모든 아군의 <style="upgradeHighlight">[Charge] 횟수 7 증가.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29072].desc
   EN: Encounter Start: all allies gain <style="upgradeHighlight">+5 [Charge] Count.</style>\n\nIf two or more participating allies have Envy Affinity Attack Skills, all allies gain <style="upgradeHighlight">+7 [Charge] Count</style> instead.
   PL: Na początku spotkania wszyscy sojusznicy zyskują <style="upgradeHighlight">+5 Liczniki [Charge].</style>\n\nPrzy 2+ sojusznikach z Umiejętnościami ataku Zazdrości w potyczce, zamiast tego wszyscy zyskują <style="upgradeHighlight">+7 Liczniki [Charge].</style>

553. [AI · name] 피뢰침++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29072].name
   EN: Lightning Rod++
   PL: Piorunochron++

554. [AI · desc] 스킬 효과로 [Breath] 위력을 획득할 때마다 대상이 <style="upgradeHighlight">[Breath] 위력 3, [Breath] 횟수 3 얻음.</style>\n\n질투 속성 스킬을 사용할 경우, 효과가 강화되어 <style="upgradeHighlight">[Breath] 위력 4, [Breath] 횟수 4 얻음.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29073].desc
   EN: When gaining [Breath] Potency from Skill effects, gain <style="upgradeHighlight">3 [Breath] Potency and +3 [Breath] Count</style>.\n\nIf the Skill's Affinity was Envy, the ally <style="upgradeHighlight">gains 4 [Breath] Potency and +4 [Breath] Count</style> instead.
   PL: Za każdym razem, gdy cel zyskuje Moc [Breath] efektem Umiejętności, zyskuje <style="upgradeHighlight">3 Moc [Breath] i 3 Liczniki [Breath].</style>\n\nUmiejętność atrybutu Zazdrości: zamiast tego zyskuje <style="upgradeHighlight">4 Moc [Breath] i 4 Liczniki [Breath].</style>

555. [AI · name] 엔도르핀 키트++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29073].name
   EN: Endorphin Kit++
   PL: Zestaw Endorfin++

556. [AI · desc] 전투 시작 시, 정신력이 0 미만인 모든 적(환상체일 경우, 무작위 부위 하나)에게 <style="upgradeHighlight">[Sinking] 위력 4, [Sinking] 횟수 1 부여.</style>\n\n질투 속성 스킬을 사용할 때마다 다음 턴에 모든 적(환상체일 경우, 무작위 부위 하나)에게 <style="upgradeHighlight">[Sinking] 위력 3</style> 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29074].desc
   EN: Combat Start: Inflict <style="upgradeHighlight">4 [Sinking] Potency and +1 [Sinking] Count</style> on all enemies with less than 0 SP. (for Abnormalities, one random part)\n\nFor each Envy Affinity Skill used, randomly inflict <style="upgradeHighlight">3 [Sinking] Potency</style> between all enemies next turn. (for Abnormalities, one random part)
   PL: Na początku walki nakłada <style="upgradeHighlight">4 Moc [Sinking] i 1 Licznika [Sinking].</style> wszystkich wrogów z Poczytalnością poniżej 0 (w przypadku Anomalii — losowa Partia).\n\nZa każdą używaną Umiejętność atrybutu Zazdrości, na następną turę losowo dzieli <style="upgradeHighlight">3 Moc [Sinking]</style> między wszystkich wrogów (w przypadku Anomalii — losowa Partia).

557. [AI · name] 머리 없는 초상화++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29074].name
   EN: Headless Portrait++
   PL: Portret Bez Głowy++

558. [AI · desc] [Charge] 횟수 최대치 +10.\n\n스테이지 시작 시, 모든 아군의 <style="upgradeHighlight">[Charge] 횟수 8 증가.</style>\n\n턴 시작 시, 모든 아군의 [Charge] 횟수 <style="upgradeHighlight">4</style> 증가.\n\n[1번 편성 전용 효과] 스테이지 시작시, [ChoSuperCharge] <style="upgradeHighlight">20</style> 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29075].desc
   EN: Max [Charge] Count +10.\n\nEncounter Start: All allies gain <style="upgradeHighlight">+8 [Charge] Count.</style>\n\nTurn Start: All allies gain +<style="upgradeHighlight">4</style> [Charge] Count.\n\n[#1 Deployed Identity Exclusive Effect] Encounter Start: gain <style="upgradeHighlight">20</style> [ChoSuperCharge]
   PL: Maksymalne Liczniki [Charge] +10.\nNa początku spotkania wszyscy sojusznicy zyskują <style="upgradeHighlight">+8 Liczniki [Charge].</style>\nNa początku tury wszyscy sojusznicy zyskują +<style="upgradeHighlight">4</style> Liczniki [Charge].\n[Efekt wyłącznie na Przydziale #1] Na początku spotkania zyskuje <style="upgradeHighlight">20</style> [ChoSuperCharge]

559. [AI · name] 충전식 장갑++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29075].name
   EN: Charge-type Gloves++
   PL: Rękawice Ładunkowe++

560. [AI · desc] 획득 시, 편성 인격의 <style="upgradeHighlight">레벨 10 증가.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29082].desc
   EN: Upon Acquisition: All Deployed Identities <style="upgradeHighlight">gain 10 Levels</style>
   PL: Przy zdobyciu: Poziom Tożsamości w Przydziale <style="upgradeHighlight">zwiększa się o 10.</style>

561. [AI · name] 인연 조각++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29082].name
   EN: Piece of Relationship++
   PL: Fragment Więzi++

562. [AI · desc] 턴 종료 시, [Vibration] 위력을 <style="upgradeHighlight">5</style> 이상 보유한 적(환상체일 경우, 해당 부위)에게 다음 턴에 [Binding] 2, [DefenseDown] <style="upgradeHighlight">3</style> 부여. 대상이 [Vibration] 위력을 <style="upgradeHighlight">10</style> 이상 보유한 경우, 효과가 강화되어 [Binding] 2, [Paralysis] 1, [DefenseDown] <style="upgradeHighlight">4</style> 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29086].desc
   EN: Turn End: Inflict 2 [Binding] and <style="upgradeHighlight">3</style> [DefenseDown] to enemies (for Abnormalities, their Parts) with <style="upgradeHighlight">5</style>+ [Vibration] Potency.\n\nIf the target has <style="upgradeHighlight">10</style>+ [Vibration] Potency, apply 2 [Binding], 1 [Paralysis], and <style="upgradeHighlight">4</style> [DefenseDown] instead.
   PL: Na koniec tury nakłada 2 [Binding] i <style="upgradeHighlight">3</style> [DefenseDown] na następną turę wrogom (w przypadku Anomalii — ich Partie) z Mocą [Vibration] co najmniej <style="upgradeHighlight">5</style>. Jeżeli cel ma Moc [Vibration] co najmniej <style="upgradeHighlight">10</style>, zamiast tego nakłada 2 [Binding], 1 [Paralysis] i <style="upgradeHighlight">4</style> [DefenseDown].

563. [AI · name] 잔향++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29086].name
   EN: Reverberation++
   PL: Pogłos++

564. [AI · desc] [Combustion] 효과로 적을 처치하였다면 다음 턴 시작 시, [Combustion] 위력을 부여하는 스킬을 보유한 <style="upgradeHighlight">아군 인격 셋</style>이 [AttackDmgUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29087].desc
   EN: After defeating an enemy with a [Combustion] effect, <style="upgradeHighlight">3 allies</style> with Skills that inflict [Combustion] Potency gains 2 [AttackDmgUp] at the next Turn Start.
   PL: Gdy efekt [Combustion] pokona wroga, na początku następnej tury <style="upgradeHighlight">3 Tożsamości</style> sojuszników z Umiejętnościami nakładającymi Moc [Combustion] zyskują 2 [AttackDmgUp].

565. [AI · name] 타오르는 지성++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29087].name
   EN: Burning Intellect++
   PL: Płonący Intelekt++

566. [AI · desc] 스킬을 사용하여 적에게 <style="upgradeHighlight">적중 시 1 이상의 체력 피해를 입혔다면</style>, 대상에게 [Laceration] 위력 3 부여.\n\n참격 스킬을 사용할 경우, 효과가 강화되어 [Laceration] 위력 5, <style="upgradeHighlight">[Laceration] 횟수 1 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29089].desc
   EN: Whenever an ally deals <style="upgradeHighlight">1+ HP damage to an enemy with a Skill</style>, inflict 3 [Laceration] Potency on target.\n\nWhen using a Slash Skill, inflict 5 [Laceration] Potency and <style="upgradeHighlight">+1 [Laceration] Count</style> instead.
   PL: Przy zadaniu <style="upgradeHighlight">co najmniej 1 obrażeń HP</style> trafieniu wroga Umiejętnością, nakłada 3 Moc [Laceration] na cel.\n\nUmiejętność Cięcia: zamiast tego nakłada 5 Moc [Laceration] i <style="upgradeHighlight">1 Licznika [Laceration].</style>

567. [AI · name] 녹슨 입마개++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29089].name
   EN: Rusted Muzzle++
   PL: Zardzewiały Kaganiec++

568. [AI · desc] [VibrationExplosion]이 적용된 적에게 이번 턴과 다음 턴에 <style="upgradeHighlight">[Vulnerable] 2 부여</style> (공격 스킬을 사용하여 진동 폭발 부여 시, 스킬 당 최대 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29091].desc
   EN: <style="upgradeHighlight">Inflict 2 [Vulnerable]</style> this turn and next turn to enemies affected by [VibrationExplosion]. (Activates once per Attack Skill that triggers [VibrationExplosion])
   PL: Nakłała <style="upgradeHighlight">2 [Vulnerable]</style> w tej i następnej turze wrogom pod wpływem [VibrationExplosion] (uruchamia się do 1 razu na Umiejętność ataku wywołującą Wybuch Wstrząsu).

569. [AI · name] 진실의 종++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29091].name
   EN: Bell of Truth++
   PL: Dzwon Prawdy++

570. [AI · desc] 턴 종료 시 [Burst] 상태인 적의 수(환상체일 경우, 모든 부위)+3만큼, 다음 턴에 무작위 아군 하나에게 <style="upgradeHighlight">[AttackDmgUp] 1, [Agility] 1 효과를 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29093].desc
   EN: Turn End: If there are enemies or Abnormality parts with [Burst], apply <style="upgradeHighlight">1 [AttackDmgUp] and 1 [Agility]</style> to a random ally next turn. Repeat (# of enemies(or # of Abnormality Parts) with [Burst] + 3) times.
   PL: Na koniec tury, tyle razy ile (liczba wrogów (w przypadku Anomalii — wszystkie Partie) w stanie [Burst] + 3), nakłada <style="upgradeHighlight">1 [AttackDmgUp] i 1 [Agility]</style> na losowego sojusznika na następną turę.

571. [AI · name] 형광색 램프++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29093].name
   EN: Fluorescent Lamp++
   PL: Lampa Fluorescencyjna++

572. [AI · desc] 웨이브 첫 턴 시작 시, 모든 적(환상체일 경우, 모든 부위)에게 <style="upgradeHighlight">[Sinking] 횟수 (10+등장한 적의 수x4)만큼</style> 무작위로 나누어 부여 (환상체일 경우, 적 숫자는 본체 하나로 계산).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29095].desc
   EN: First Turn Start of a wave: randomly inflict <style="upgradeHighlight">(10 + (# of enemies x 4)) [Sinking] Count</style> between all enemies (or all Abnormality parts).\n(For Abnormalities, only the Core counts as an enemy).
   PL: Na pierwszym początku tury fali losowo dzieli <style="upgradeHighlight">(10+liczba wrogów x 4) Liczniki [Sinking]</style> między wszystkich wrogów (w przypadku Anomalii — wszystkie Partie) (liczba wrogów: korpus Anomalii jako 1).

573. [AI · name] 고장난 나침반++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29095].name
   EN: Broken Compass++
   PL: Zepsuty Kompas++

574. [AI · desc] 턴 시작 시, [Breath] 위력을 보유하지 않은 <style="upgradeHighlight">무작위 아군 둘</style>에게 [Breath] 위력 3 부여.\n\n모든 아군이 [Breath] 상태일 경우, 효과가 변경되어 모든 아군에게 <style="upgradeHighlight">[Breath] 횟수 3 부여.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29097].desc
   EN: Turn Start: apply 3 [Breath] Potency to <style="upgradeHighlight">2 random allies</style> without [Breath] Potency.\n\nWhen all allies have [Breath], <style="upgradeHighlight">apply 3 [Breath]</style> Count to all allies instead.
   PL: Na początku tury nakłada 3 Moc [Breath] na <style="upgradeHighlight">dwóch losowych sojuszników</style> bez Mocy [Breath].\n\nGdy wszyscy sojusznicy są w stanie [Breath], zamiast tego nakłada <style="upgradeHighlight">3 Liczniki [Breath]</style> wszystkim sojusznikom.

575. [AI · name] 장식된 편자++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29097].name
   EN: Ornamental Horseshoe++
   PL: Ozdobna Podkowa++

576. [AI · desc] 웨이브 첫 턴 시작 시, 모든 아군이 <style="upgradeHighlight">[ChargeForceField] 7 얻음.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29099].desc
   EN: First Turn Start of a wave: all allies gain <style="upgradeHighlight">7 [ChargeForceField].</style>
   PL: Na pierwszym początku tury fali wszyscy sojusznicy zyskują <style="upgradeHighlight">7 [ChargeForceField].</style>

577. [AI · name] 물리 간섭 보호장++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29099].name
   EN: Material Interference Force Field++
   PL: Pole Siłowe Interferencji Materii++

578. [AI · desc] [Combustion] 위력, [Combustion] 횟수, 특수 화상을 부여하는 스킬을 사용하여 합 승리 시, <style="upgradeHighlight">(남은 코인 수+1)</style>만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29101].desc
   EN: When winning a Clash with a Skill that inflicts [Combustion] Potency, Count, or 'Unique Burn', inflict <style="upgradeHighlight">(# of remaining Coins + 1)</style> [Combustion] Potency on the target.
   PL: Przy wygranej Starciu Umiejętnością nakładającą Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie, nakłada <style="upgradeHighlight">(pozostałe monety+1)</style> Moc [Combustion] na wroga.

579. [AI · name] 융해된 파라핀++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29101].name
   EN: Melted Paraffin++
   PL: Roztopiony Parafin++

580. [AI · desc] 아군이 대상보다 정신력이 <style="upgradeHighlight">15</style> 이상 높을 경우, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬로 입히는 피해량 <style="upgradeHighlight">+20%</style> (정신력이 없는 적의 경우에는 0으로 계산)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29102].desc
   EN: If the ally has <style="upgradeHighlight">15</style> or more SP than the target, deal <style="upgradeHighlight">+20%</style> damage with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'. (for enemies that are Non-SP Units, their 'SP' counts as 0)
   PL: Jeżeli sojusznik ma Poczytalność o <style="upgradeHighlight">15</style> lub więcej wyższą niż cel, zadaje <style="upgradeHighlight">+20%</style> obrażeń Umiejętnościami nakładającymi Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie (Poczytalność wrogów bez niej liczona jako 0)

581. [AI · name] 편광++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29102].name
   EN: Polarization++
   PL: Polaryzacja++

582. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음. (스킬 당 1회, 턴 당 최대 3회)\n\n[Agility]을 이미 보유한 경우, 효과가 강화되어 [Agility] 2, [AttackUp] 2, <style="upgradeHighlight">[AttackDmgUp] 2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29103].desc
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn. (once per Skill, 3 times per turn)\n\nIf the affected unit already has [Agility], gain 2 [Agility], 2 [AttackUp], and <style="upgradeHighlight">2 [AttackDmgUp]</style> instead.
   PL: Przy nakładaniu Moc [Combustion], Licznika [Combustion] lub Szczególnego Podpalenia efektem Umiejętności wrogowi w stanie [Combustion] lub 'Szczególnego Podpalenia', zyskuje 1 [Agility] na następną turę (1 raz na Umiejętność, do 3 razy na turę).\n\nJeżeli jednostka ma już [Agility], efekt jest wzmocniony i zamiast tego zyskuje 2 [Agility], 2 [AttackUp] i <style="upgradeHighlight">2 [AttackDmgUp]</style>.

583. [AI · name] 울화통++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29103].name
   EN: Pain of Stifled Rage++
   PL: Przytłumiona Wściekłość++

584. [AI · desc] 전투 시작 시 모든 적(환상체일 경우, 모든 부위)이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] <style="upgradeHighlight">2</style>, [AttackDmgUp] 1, <style="upgradeHighlight">[AttackUp] 2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29106].desc
   EN: Combat Start: if all enemies (or all Abnormality parts) have [Laceration], all allies gain <style="upgradeHighlight">2 [Agility]</style>, 1 [AttackDmgUp], and <style="upgradeHighlight">2 [AttackUp]</style> next turn.
   PL: Na początku walki jeżeli wszyscy wrogowie (lub Partie Anomalii) są w stanie [Laceration], sojusznicy zyskują <style="upgradeHighlight">2</style> [Agility], 1 [AttackDmgUp] i <style="upgradeHighlight">2 [AttackUp]</style> na następną turę.

585. [AI · name] 억류된 찬송++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29106].name
   EN: Arrested Hymn++
   PL: Zatrzymany Hymn++

586. [AI · desc] 속도가 제일 빠른 아군 <style="upgradeHighlight">셋</style>이 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +<style="upgradeHighlight">20</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29107].desc
   EN: When <style="upgradeHighlight">3</style> allies with the fastest Speed deals damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal <style="upgradeHighlight">+20%</style> damage.
   PL: Gdy <style="upgradeHighlight">trzej</style> sojusznicy z największą Szybkością zadadzą wrogowi obrażenia Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie, zadają +<style="upgradeHighlight">20</style>% obrażeń.

587. [AI · name] 옭아맨 타래++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29107].name
   EN: Tangled Bundle++
   PL: Spowity Klębek++

588. [AI · desc] [편성 1번, 2번, 3번 인격 전용 효과]\n\n[Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬 사용 시, 메인 공격 대상의 [Laceration] 횟수가 3 이상이면 피해량 <style="upgradeHighlight">+20</style>%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29108].desc
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nWhen using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', and if the main target has 3+ [Laceration] Count, deal <style="upgradeHighlight">+20%</style> damage
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, #3]\n\nPrzy użyciu Umiejętności nakładającej Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie, jeżeli główny cel ma co najmniej 3 Liczników [Laceration], zadaje <style="upgradeHighlight">+20</style>% obrażeń

589. [AI · name] 경외심++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29108].name
   EN: Awe++
   PL: Groza++

590. [AI · desc] [Vibration] 위력을 보유한 적이 사망할 경우, 대상이 보유한 ([Vibration] 위력과 [Vibration] 횟수의 합x<style="upgradeHighlight">1.25</style>)만큼 다음 턴에 무작위 적 하나(환상체일 경우, 무작위 부위 하나)에게 나태 피해를 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29111].desc
   EN: If a target with [Vibration] Potency is defeated, inflict <style="upgradeHighlight">1.25</style>([Vibration] Potency + Count on target) Sloth damage to a random enemy(or a random Abnormality part) next turn
   PL: Gdy ginie wróg z Mocą [Vibration], zadaje na następną turę obrażenia Lenistwa równe (suma Mocy [Vibration] i Liczników [Vibration] celu x <style="upgradeHighlight">1.25</style>) losowemu wrogowi (w przypadku Anomalii — losowa Partia)

591. [AI · name] 생체 맹독 바이알++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29111].name
   EN: Bio-venom Vial++
   PL: Fiolka Biojadu++

592. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)을 사용하여 합 승리 시, 남은 코인 수만큼 대상 적에게 [Vibration] 위력과 <style="upgradeHighlight">(남은 코인 수/2)만큼 [Vibration] 횟수</style> 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29112].desc
   EN: When winning a Clash with a Skill that applies(including on self) [Vibration] Potency or Count, inflict (# of remaining Coins) [Vibration] Potency and <style="upgradeHighlight">(# of remaining Coins/2) [Vibration] Count</style> on the target.
   PL: Przy wygranej Starciu Umiejętnością nakładającą Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika), nakłada pozostałe monety Moc [Vibration] i <style="upgradeHighlight">(pozostałe monety/2) Liczniki [Vibration]</style> na wroga.

593. [AI · name] 극독성 외피++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29112].name
   EN: Venomous Skin++
   PL: Trująca Skóra++

594. [AI · desc] [편성 1번, 2번, 3번 인격 전용 효과]\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)의 공격 레벨 +<style="upgradeHighlight">3</style>\n\n메인 공격 대상이 [Vibration] 상태이고 흐트러진 경우, 스킬로 가하는 피해량 +(흐트러짐 단계x<style="upgradeHighlight">12.5</style>)%\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬로 적을 공격할 경우, 효과가 강화되어 피해량 +(흐트러짐 단계x<style="upgradeHighlight">25</style>)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].desc
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nSkills that apply(including on self) [Vibration] Potency or Count gain Offense Level <style="upgradeHighlight">+3</style>\n\nIf the main target has [Vibration] and is Staggered, deal +(Stagger Level x <style="upgradeHighlight">12.5</style>)% damage with the Skill\n\nWhen attacking an enemy with a Skill that applies [Vibration] Potency or Count, deal +(Stagger Level x <style="upgradeHighlight">25</style>)% damage with the Skill instead
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, #3]\n\nUmiejętności nakładające Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika) zyskują Poziom Ataku <style="upgradeHighlight">+3</style>\n\nJeżeli główny cel jest w stanie [Vibration] i Oszołomiony, Umiejętność zadaje +(poziom Oszołomienia x <style="upgradeHighlight">12.5</style>)% obrażeń\n\nPrzy atakowaniu wroga Umiejętnością nakładającą Moc [Vibration] lub Licznik [Vibration], zamiast tego zadaje +(poziom Oszołomienia x <style="upgradeHighlight">25</style>)% obrażeń

595. [AI · name] 시큼한 주향++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].name
   EN: Sour Liquor Aroma++
   PL: Kwaśny Zapach Alkoholu++

596. [AI · desc] [편성 1번, 2번, 3번 인격 전용 효과]\n\n턴 종료 시 이번 턴에 [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 한 번이라도 사용하였다면, 다음 턴에 [Agility] <style="upgradeHighlight">1 ~ 2</style> 얻음.\n\n자신의 속도가 <style="upgradeHighlight">4</style> 이상이면, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬의 피해량 +<style="upgradeHighlight">20</style>%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29117].desc
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nTurn End: If an Attack Skill inflicting [Burst] Potency or Count has been used at least once this turn, gain <style="upgradeHighlight">1~2</style> [Agility] next turn.\n\nIf this unit's Speed is at <style="upgradeHighlight">4</style>+, Attack Skills inflicting [Burst] Potency or Count deal <style="upgradeHighlight">+20%</style> damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, #3]\n\nNa koniec tury, jeżeli w tej turze użyto choć raz Umiejętności ataku nakładającej Moc [Burst] lub Licznik [Burst], zyskuje <style="upgradeHighlight">1 ~ 2</style> [Agility] na następną turę.\n\nPrzy Szybkości <style="upgradeHighlight">4</style> lub wyższej Umiejętności ataku nakładające Moc [Burst] lub Licznik [Burst] zadają +<style="upgradeHighlight">20</style>% obrażeń

597. [AI · name] 유연 화약++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29117].name
   EN: Smoking Gunpowder++
   PL: Dymiący Proch++

598. [AI · desc] [편성 1번, 2번, 3번 인격 전용 효과]\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 사용하여 합 승리 시, 대상 적에게 [Burst] 위력 <style="upgradeHighlight">4</style>, [Burst] 횟수 2 부여 (인격 별로 턴 당 1회).\n\n대상이 [Burst] 상태가 아닐 경우, 효과가 강화되어 [Burst] 위력 <style="upgradeHighlight">6</style>, [Burst] 횟수 <style="upgradeHighlight">3</style>부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29119].desc
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nWhen winning a Clash using a Skill that inflicts [Burst] Potency or Count, inflict <style="upgradeHighlight">4</style> [Burst] Potency and +2 [Burst] Count against the target (once per turn per Identity)\n\nIf the target doesn't have [Burst], inflict <style="upgradeHighlight">6</style> [Burst] Potency and +<style="upgradeHighlight">3</style> [Burst] Count instead.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, #3]\n\nPrzy wygranej Starciu Umiejętnością ataku nakładającą Moc [Burst] lub Licznik [Burst], nakłada <style="upgradeHighlight">4</style> Moc [Burst] i 2 Liczniki [Burst] na wroga (1 raz na turę na Tożsamość).\n\nJeżeli cel nie jest w stanie [Burst], efekt jest wzmocniony i nakłada <style="upgradeHighlight">6</style> Moc [Burst] i <style="upgradeHighlight">3</style> Liczniki [Burst].

599. [AI · name] 해진 우산++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29119].name
   EN: Ragged Umbrella++
   PL: Zniszczona Parasolka++

600. [AI · desc] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬의 피해량 +<style="upgradeHighlight">10</style>% (E.G.O 스킬 제외).\n\n코인 수가 2개 이하인 경우, 효과가 강화되어 합 위력 +1, 피해량 +<style="upgradeHighlight">15</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29122].desc
   EN: Attack Skills(except E.G.O Skills) that inflict [Sinking] Potency, Count, or 'Unique Sinking' deal +<style="upgradeHighlight">10</style>% damage.\n\nFor Skills with 2- Coins, gain Clash Power +1 and deal +<style="upgradeHighlight">15</style>% damage instead.
   PL: Umiejętności ataku nakładające Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie zadają +<style="upgradeHighlight">10</style>% obrażeń (poza Umiejętnościami E.G.O).\n\nUmiejętności z maksymalnie 2 monetami: zyskują Moc Starcia +1 i zadają +<style="upgradeHighlight">15</style>% obrażeń.

601. [AI · name] 고목 함정++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29122].name
   EN: Eldtree Snare++
   PL: Wnyki Prastarego Drzewa++

602. [AI · desc] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 합 승리 시 정신력 <style="upgradeHighlight">7</style>을 추가로 회복(턴 당 1회)하고, 정신력이 최대일 경우에는 피해량 +<style="upgradeHighlight">12.5</style>%.\n\n해당 인격이 빼기 코인 스킬(E.G.O 스킬 제외)을 사용할 경우, 효과가 변경되어 스킬 사용 시 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치+<style="upgradeHighlight">10</style>)%, 정신력이 -15 미만일 경우에는 피해량 +<style="upgradeHighlight">25</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29123].desc
   EN: Allies with Attack Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking' heal <style="upgradeHighlight">7</style> additional SP(once per turn) upon Clash Win; if at max SP, deal +<style="upgradeHighlight">12.5</style>% damage.\n\nWhen the said allies use a minus Coin Skill(except E.G.O Skills): at -15 or higher SP, reduce SP to -15 and deal +(SP lost <style="upgradeHighlight">+ 10</style>)% damage; if already at less than -15 SP, deal +<style="upgradeHighlight">25</style>% damage.
   PL: Sojusznicy z Umiejętnościami ataku nakładającymi Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie odzyskują dodatkowo <style="upgradeHighlight">7</style> Poczytalności przy wygranej Starciu (1 raz na turę); przy maksymalnej Poczytalności zadają +<style="upgradeHighlight">12.5</style>% obrażeń.\n\nGdy ta Tożsamość użyje Umiejętności z monetą Minus (poza Umiejętnościami E.G.O), przy Poczytalności -15 lub wyższej spada ona do -15 i zadaje +(utrata Poczytalności+<style="upgradeHighlight">10</style>)% obrażeń; poniżej -15 zadaje +<style="upgradeHighlight">25</style>% obrażeń.

603. [AI · name] 넝마++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29123].name
   EN: Rags++
   PL: Łachmany++

604. [AI · desc] [편성 1번, 2번, 3번 인격 전용 효과]\n\n[Sinking] 위력과 [Sinking] 횟수의 합이 <style="upgradeHighlight">5</style> 이상인 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬로 피해를 입힐 경우, 공격 종료 시 [Sinking] 위력 3, [Sinking] 횟수 <style="upgradeHighlight">3</style> 부여 (인격별 턴 당 2회)\n집중 전투 방식의 전투 스테이지에서는 효과가 변경되어 [Sinking] 5, [Sinking] 횟수 <style="upgradeHighlight">3</style> 부여 (인격별 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29124].desc
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nWhen dealing damage with an Attack Skill that inflicts [Sinking] Potency, Count, or 'Unique Sinking' against targets with <style="upgradeHighlight">5</style>+ ([Sinking] Potency + Count), inflict 3 [Sinking] Potency and <style="upgradeHighlight">+3</style> [Sinking] Count at Attack End (2 times per turn per Identity)\nIn Focused Encounters: inflict 5 [Sinking] Potency and <style="upgradeHighlight">+3</style> [Sinking] Count instead (once per turn per Identity)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, #3]\n\nZadając obrażenia Umiejętnością ataku nakładającą Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie celom z sumą Mocy [Sinking] i Liczników [Sinking] co najmniej <style="upgradeHighlight">5</style>, na koniec ataku nakłada 3 Moc [Sinking] i <style="upgradeHighlight">3</style> Liczniki [Sinking] (2 razy na turę na Tożsamość)\nW potyczkach skupionych zamiast tego nakłada 5 Moc [Sinking] i <style="upgradeHighlight">3</style> Liczniki [Sinking] (1 raz na turę na Tożsamość).

605. [AI · name] 장엄++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29124].name
   EN: Grandeur++
   PL: Wielkość++

606. [AI · desc] 턴 종료 시, [Breath] 위력이 제일 높은 아군 하나와 [Breath] 횟수가 제일 높은 아군 하나에게 다음 턴에 [Agility] 1, [AttackUp] 1, <style="upgradeHighlight">[AttackDmgUp] 1</style> 부여. (같은 인격일 경우 중복 가능)\n\n색욕 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Agility] 2, [AttackUp] 2, [AttackDmgUp] <style="upgradeHighlight">2</style> 부여 (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29127].desc
   EN: Turn End: apply 1 [Agility], 1 [AttackUp], <style="upgradeHighlight">and 1 [AttackDmgUp]</style> next turn to 1 ally with the highest [Breath] Potency and 1 ally with the highest [Breath] Count. (both effects can apply on the same Identity)\n\nIf the ally has Lust Affinity Attack Skills, apply 2 [Agility], 2 [AttackUp], <style="upgradeHighlight">and 2 [AttackDmgUp]</style> instead. (except E.G.O Skills)
   PL: Na koniec tury nakłada 1 [Agility], 1 [AttackUp] i <style="upgradeHighlight">1 [AttackDmgUp]</style> na następną turę 1 sojusznikowi z najwyższą Mocą [Breath] i 1 sojusznikowi z najwyższymi Licznikami [Breath] (może się nakładać na tę samą Tożsamość).\n\nSojusznicy z Umiejętnościami ataku atrybutu Żądzy: zamiast tego zyskują 2 [Agility], 2 [AttackUp] i [AttackDmgUp] <style="upgradeHighlight">2</style> (poza Umiejętnościami E.G.O).

607. [AI · name] 데블스 셰어++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29127].name
   EN: Devil's Share++
   PL: Diabelski Udział++

608. [AI · desc] <style="upgradeHighlight">턴 시작 시</style>, 속도가 제일 빠른 아군 하나가 [Breath] 위력 4, [Breath] 횟수 4 얻음.\n\n질투 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Breath] 위력 5, [Breath] 횟수 5 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29128].desc
   EN: <style="upgradeHighlight">Turn Start:</style> 1 fastest ally gains 4 [Breath] Potency and 4 [Breath] Count.\n\nIf the ally has Envy Affinity Attack Skills, gain 5 [Breath] Potency and 5 [Breath] Count instead.
   PL: <style="upgradeHighlight">Na początku tury</style> 1 sojusznik z największą Szybkością zyskuje 4 Moc [Breath] i 4 Liczniki [Breath].\n\nSojusznicy z Umiejętnościami ataku atrybutu Zazdrości: zamiast tego zyskują 5 Moc [Breath] i 5 Liczniki [Breath].

609. [AI · name] 녹빛 겉날개++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29128].name
   EN: Emerald Elytra++
   PL: Smaragdowe Pokrywy++

610. [AI · desc] [편성 1번, 2번, 3번 인격 전용 효과]\n\n적에게 치명타 피해를 입힐 때마다 다음 턴에 [DefenseDown] 1 부여 (인격 별로 턴 당 <style="upgradeHighlight">6</style>회까지 부여 가능).\n[중첩 발동 불가] 홍적 돈키호테 E.G.O의 패시브 발동 시, 이 효과가 발동하지 않음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29129].desc
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nOn Crit, inflict 1 [DefenseDown] next turn. (<style="upgradeHighlight">6</style> times per turn per Identity)\n[Cannot Stack] When Red Sheet Don Quixote's E.G.O Passive activates, this effect does not activate.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, #3]\n\nZa każde zadanie wrogowi obrażeń Krytyką, nakłada 1 [DefenseDown] na następną turę (do <style="upgradeHighlight">6</style> razy na turę na Tożsamość).\n[Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O Don Kichota Czerwonej Karty.

611. [AI · name] 낡은 목각 인형++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29129].name
   EN: Old Wooden Doll++
   PL: Stara Drewniana Lalka++

612. [AI · desc] 턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">5</style> 미만인 경우에는 다음 턴 시작 시 [Charge] 횟수 <style="upgradeHighlight">4</style> 증가. (특수 충전을 포함)\n\n턴 종료 시 [Charge] 횟수가 <style="upgradeHighlight">5</style> 이상인 경우에는 다음 턴 시작 시 [AttackDmgUp] <style="upgradeHighlight">2</style> 얻음. (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29132].desc
   EN: Turn End: If at less than <style="upgradeHighlight">5</style> [Charge] Count, gain <style="upgradeHighlight">+4</style> [Charge] Count next Turn Start. (including 'Unique Charge')\n\nTurn End: If at <style="upgradeHighlight">5+</style> [Charge] Count, gain <style="upgradeHighlight">2</style> [AttackDmgUp] next Turn Start. (including 'Unique Charge')
   PL: Na koniec tury, jeżeli Liczniki [Charge] są niższe niż <style="upgradeHighlight">5</style>, zyskuje <style="upgradeHighlight">+4</style> Liczniki [Charge] na początku następnej tury (wliczając Szczególne Ładowanie).\n\nPrzy <style="upgradeHighlight">5</style> lub więcej: zyskuje <style="upgradeHighlight">2</style> [AttackDmgUp] na początku następnej tury (wliczając Szczególne Ładowanie).

613. [AI · name] 무정전 전원장치++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29132].name
   EN: UPS System++
   PL: Zasilacz Bezprzerwowy++

614. [AI · desc] 턴 종료 시, 이번 턴에 공격 스킬을 사용하여 소모한 ([Charge] 횟수와 특수 충전의 합<style="upgradeHighlight">+2</style>)만큼 체력과 정신력을 회복.\n\n남은 체력이 최대 체력의 <style="upgradeHighlight">75</style>% 이하일 경우, 회복되는 수치가 2배로 적용.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29133].desc
   EN: Turn End: heal HP and SP equal to (the sum of [Charge] Count and 'Unique Charge' consumed by Attack Skills this turn <style="upgradeHighlight">+ 2</style>).\n\nIf this unit has <style="upgradeHighlight">75</style>%- remaining HP, boost the heal amount by x2.
   PL: Na koniec tury odzyskuje HP i Poczytalność równe (suma Liczników [Charge] i Szczególnego Ładowania zużytych przez Umiejętności ataku w tej turze<style="upgradeHighlight">+2</style>).\n\nPrzy HP ≤ <style="upgradeHighlight">75</style>% odzyskiwana wartość działa 2 razy mocniej.

615. [AI · name] 제한 풀린 제세동기++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29133].name
   EN: Uncapped Defibrilator++
   PL: Bezlimitowy Defibrylator++

616. [AI · desc] [편성 1번, 2번, 3번 인격 전용 효과]\n\n턴 시작 시 효과 대상 인격이 [ChargeForceField] <style="upgradeHighlight">4</style> 얻음\n\n효과 적용 대상 인격이 [Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬을 보유하였다면, [ChargeForceField] 상태일 때, 아군의 스킬 1 합 위력 +1, 피해량 +<style="upgradeHighlight">25</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29134].desc
   EN: [Effects apply only to #1, #2, and #3 Deployed Identities]\n\nTurn Start: The affected Identity gains <style="upgradeHighlight">4</style> [ChargeForceField]\n\nIf the affected Identity has a Skill that gains or consumes [Charge] Count or 'Unique Charge', the Identity's Skill 1 gains Clash Power +1 and deals +<style="upgradeHighlight">25</style>% damage while that unit has [ChargeForceField]
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2, #3]\n\nNa początku tury objęta efektem Tożsamość zyskuje <style="upgradeHighlight">4</style> [ChargeForceField]\n\nJeżeli objęta efektem Tożsamość ma Umiejętności zyskujące lub zużywające Licznik [Charge] lub Szczególne Ładowanie, w stanie [ChargeForceField] jej Umiejętność 1 zyskuje Moc Starcia +1 i zadaje +<style="upgradeHighlight">25</style>% obrażeń.

617. [AI · name] 순찰용 손전등++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29134].name
   EN: Patrolling Flashlight++
   PL: Latarka Patrolowa++

618. [AI · desc] [편성 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n턴 종료 시, 참격 공격 스킬을 보유한 인격이 (보유한 참격 공격 스킬의 수+1)만큼 (동일한 스킬은 하나로 계산되며, E.G.O 스킬과 반격은 제외) 다음 턴에 [Agility]을 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29137].desc
   EN: [Effects apply only to the #4<style="upgradeHighlight">, #5</style> Deployed Identities]\n\nTurn End: Identity with Slash Attack Skills gain (1 + # of Slash Attack Skills they have) [Agility] next turn. (e.g. An Identity with S1 Slash, S2 Slash, and S3 Slash would gain 4 [Agility] next turn. E.G.O Skills and Counters don't count)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #4, <style="upgradeHighlight">#5</style>]\n\nNa koniec tury Tożsamości z Umiejętnościami ataku Cięcia zyskują [Agility] w liczbie równej (posiadana liczba Umiejętności ataku Cięcia+1) (identyczne Umiejętności liczone jako jedna; z pominięciem Umiejętności E.G.O i Kontr).

619. [AI · name] 수술용 메스++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29137].name
   EN: Scalpel++
   PL: Skalpel++

620. [AI · desc] [편성 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n공격 대상인 적과의 속도 차이가 <style="upgradeHighlight">2</style> 이상인 경우, 참격 스킬 피해량 +20%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29138].desc
   EN: [Effects apply only to #5 <style="upgradeHighlight">and #6</style> Deployed Identities]\n\nIf there is a <style="upgradeHighlight">2+</style> Speed difference between this unit and the enemy targeted by this unit, deal +20% damage with Slash Skills.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5, <style="upgradeHighlight">#6</style>]\n\nJeżeli różnica Szybkości między tą jednostką a atakowanym wrogiem wynosi co najmniej <style="upgradeHighlight">2</style>, Umiejętności Cięcia zadają +20% obrażeń.

621. [AI · name] 위장된 화평++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29138].name
   EN: Deceptive Accord++
   PL: Pozorne Porozumienie++

622. [AI · desc] [편성 4번, 6번 인격 전용 효과]\n\n코인 수가 2 이하인 참격 스킬(E.G.O 스킬 제외)의 합 위력 +1, 피해량 +<style="upgradeHighlight">20</style>%.\n\n단일 코인 스킬인 경우, 효과가 강화되어 합 위력 +1, 피해량 +<style="upgradeHighlight">30</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29139].desc
   EN: [Effects apply only to #4, #6 Deployed Identities]\n\nSlash Skills(except E.G.O Skills) with 2- Coins gain Clash Power +1 <style="upgradeHighlight">and deal +20% damage</style>.\n\nSingle-Coin Skills gain Clash Power +1 and deal <style="upgradeHighlight">+30%</style> damage instead.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #4, #6]\n\nUmiejętności Cięcia z maks. 2 monetami (bez E.G.O): Moc Starcia +1 i +<style="upgradeHighlight">20</style>% obrażeń.\n\nZ 1 monetą: Moc Starcia +1 i +<style="upgradeHighlight">30</style>% obrażeń.

623. [AI · name] 재단용 가위++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29139].name
   EN: Tailor's Scissors++
   PL: Nożyce Krawieckie++

624. [AI · desc] 참격 스킬을 2개 이상 보유한 모든 아군이 이번 전투 동안 첫 턴에는 합 위력 +2, 두 번째 턴부터는 [Agility] 2 얻고 <style="upgradeHighlight">최종 위력 +1\n- 해당 인격의 속도가 7 이상이면, 해당 인격의 참격 스킬의 피해량 +10%</style>.\n\n시 협회 소속 인격이 유지 또는 회복 가능한 최대 체력의 상한선이 <style="upgradeHighlight">49%</style>로 고정되는 대신 받는 피해량과 자신이 받는 회복량이 75% 감소 (전투 진입 시 발동, E.G.O 기프트로 인한 회복 제외).\n\n시 협회 소속 인격이라면 매 턴 시작시마다 참격 위력 증가 1, 참격 피해량 증가 <style="upgradeHighlight">3</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29140].desc
   EN: All allies with 2 or more Slash Skills: for this Encounter, gain Clash Power +2 on the first turn, and gain 2 [Agility] <style="upgradeHighlight">and Final Power +1</style> starting from the second turn.\n<style="upgradeHighlight">- If the affected Identity is at 7+ Speed, the said Identity's Slash Skills deal +10% damage</style>\n\nShi Assoc. Identities' HP gets capped to <style="upgradeHighlight">49</style>% of Max HP. In return, take <style="upgradeHighlight">75</style>% less damage and receive <style="upgradeHighlight">75</style>% reduced heal. (activates immediately upon entering an Encounter; except healing from E.G.O Gifts)\n\nShi Assoc. Identities gain 1 Slash Power Up and <style="upgradeHighlight">3</style> Slash DMG Up at every Turn Start.
   PL: Wszyscy sojusznicy z co najmniej 2 Umiejętnościami Cięcia: w pierwszej turze tej walki zyskują Moc Starcia +2, a od drugiej tury zyskują 2 [Agility] i <style="upgradeHighlight">Moc Końcową +1\n- Jeżeli Szybkość tej Tożsamości wynosi 7 lub więcej, Umiejętności Cięcia tej Tożsamości zadają +10% obrażeń</style>.\n\nTożsamości Stowarzyszenia Shi mają Maks. HP ograniczone do <style="upgradeHighlight">49</style>% (utrzymywane lub odzyskiwane); w zamian otrzymują 75% mniej obrażeń i 75% mniej leczenia (uruchamia się przy wejściu do walki; z pominięciem leczenia z Darów E.G.O).\n\nTożsamości Stowarzyszenia Shi zyskują na każdym początku tury Wzrost Mocy Cięcia 1 i Wzrost Obrażeń Cięcia <style="upgradeHighlight">3</style>.

625. [AI · name] 결의++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29140].name
   EN: Resolution++
   PL: Postanowienie++

626. [AI · desc] [편성 3번, 4번, 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n일방 공격 시, 참격 스킬의 피해량 +<style="upgradeHighlight">12.5</style>%\n\n합 승리 시, 참격 스킬의 피해량 +(<style="upgradeHighlight">50</style>/남은 코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29141].desc
   EN: [Effects apply only to #3, #4, #5, and <style="upgradeHighlight">#6</style> Deployed Identities]\n\nUnopposed Slash Skills deal <style="upgradeHighlight">+12.5%</style> damage\n\nClash Win: Slash Skills deal +(<style="upgradeHighlight">50</style>/# of remaining Coins)% damage
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4, #5, <style="upgradeHighlight">#6</style>]\n\nPrzy ataku bez sprzeciwu Umiejętności Cięcia zadają +<style="upgradeHighlight">12.5</style>% obrażeń\n\nPrzy wygranej Starciu: +(<style="upgradeHighlight">50</style>/pozostałe monety)% obrażeń

627. [AI · name] 선고의 순간++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29141].name
   EN: Moment of Sentencing++
   PL: Chwyla Wyrokowania++

628. [AI · desc] [편성 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n관통 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [PenetrateDamageUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29143].desc
   EN: [Effects apply only to #4, <style="upgradeHighlight">#5</style> Deployed Identities]\n\nIf this unit has 2+ Pierce Attack Skills, gain 2 [PenetrateDamageUp] at Turn Start.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #4, <style="upgradeHighlight">#5</style>]\n\nJeżeli ta Tożsamość ma co najmniej 2 Umiejętności ataku Cięcia, na początku tury zyskuje 2 [PenetrateDamageUp].

629. [AI · name] 목공용 대못++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29143].name
   EN: Carpenter's Nail++
   PL: Gwóźdź Stolarski++

630. [AI · desc] [편성 5번, 6번 인격 전용 효과]\n\n관통 스킬을 사용하여 적에게 적중 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] 1 얻음 (인격 별로 턴 당 <style="upgradeHighlight">2</style>회).\n\n해당 스킬로 적 처치 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] <style="upgradeHighlight">2</style> 추가로 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29144].desc
   EN: [Effects apply only to #5, #6 Deployed Identities]\n\nWhen hitting an enemy with a Pierce Skill, gain 1 [Agility] and 1 [PenetrateDamageUp] next turn (<style="upgradeHighlight">2</style> times per turn for each Identity).\n\nWhen defeating an enemy with the said Skill, gain 1 additional [Agility] and <style="upgradeHighlight">2</style> additional [PenetrateDamageUp] next turn (once per turn for each Identity).
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5, #6]\n\nPrzy trafieniu wroga Umiejętnością Kłucia zyskuje 1 [Agility] i 1 [PenetrateDamageUp] na następną turę (<style="upgradeHighlight">2</style> razy na turę na Tożsamość).\n\nPrzy pokonaniu wroga tą Umiejętnością dodatkowo zyskuje 1 [Agility] i <style="upgradeHighlight">2</style> [PenetrateDamageUp] na następną turę (1 raz na turę na Tożsamość).

631. [AI · name] 축복이었던++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29144].name
   EN: Once, A Blessing++
   PL: Niegdyś Błogosławieństwo++

632. [AI · desc] 관통 공격 스킬의 합 위력 +1, 피해량 +<style="upgradeHighlight">10</style>%\n\n[Bullet]을 소모하는 스킬의 피해량 +(<style="upgradeHighlight">60</style>/코인 수)%\n\n[Bullet]을 전부 소모하였다면 다음 턴 시작 시, [Bullet] 2 얻음 (인격 별로 전투당 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29145].desc
   EN: Pierce Skills gain Clash Power +1 and deal <style="upgradeHighlight">+10%</style> damage\n\nSkills that consume [Bullet] deal +(<style="upgradeHighlight">60</style>/# of Coins)% damage\n\nIf the unit is out of [Bullet], gain 2 [Bullet] at the next Turn Start (once per Encounter per Identity)
   PL: Umiejętności ataku Kłucia zyskują Moc Starcia +1 i zadają +<style="upgradeHighlight">10</style>% obrażeń\n\nUmiejętności zużywające [Bullet] zadają +(<style="upgradeHighlight">60</style>/liczba monet)% obrażeń\n\nJeżeli zużyto całą amunicję [Bullet], na początku następnej tury zyskuje 2 [Bullet] (1 raz na walkę na Tożsamość)

633. [AI · name] 찢어진 밴돌리어++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29145].name
   EN: Torn Bandolier++
   PL: Rozdarta Pas Amunicyjny++

634. [AI · desc] [편성 3번, 4번, 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n합 진행 시 합 위력 +1, 관통 스킬의 피해량 +<style="upgradeHighlight">25</style>%.\n\n일방 공격 진행 시 관통 스킬의 피해량 +<style="upgradeHighlight">12.5</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29146].desc
   EN: [Effects apply only to #3, #4, #5, <style="upgradeHighlight">and #6</style> Deployed Identities]\n\nIn a Clash, Clash Power +1; Pierce Skills deal <style="upgradeHighlight">+25%</style> damage.\n\nIn an unopposed attack, Pierce Skills deal <style="upgradeHighlight">+12.5%</style> damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4, #5, <style="upgradeHighlight">#6</style>]\n\nPodczas Starcia Moc Starcia +1; Umiejętności Kłucia zadają +<style="upgradeHighlight">25</style>% obrażeń.\n\nPrzy ataku bez sprzeciwu Umiejętności Kłucia zadają +<style="upgradeHighlight">12.5</style>% obrażeń.

635. [AI · name] 벼려진 가지++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29146].name
   EN: Keenbranch++
   PL: Ostra Gałąź++

636. [AI · desc] [편성 <style="upgradeHighlight">4번</style>, 6번 인격 전용 효과]\n\n타격 스킬 사용 시, 다음 턴에 [Agility] 1, <style="upgradeHighlight">[HitDamageUp] 1</style> 얻음 (최대 2회).\n\n턴 종료 시, 이번 턴에 적에게 피해를 주지 못했다면 효과가 강화되어 다음 턴에 [Agility] 3, <style="upgradeHighlight">[HitDamageUp] 2</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29148].desc
   EN: [Effects apply only to <style="upgradeHighlight">#4</style>, #6 Deployed Identities]\n\nWhen using a Blunt Skill, gain 1 [Agility] and <style="upgradeHighlight">1 [HitDamageUp]</style> next turn (2 times max)\n\nTurn End: If this unit failed to deal any damage to the enemies this turn, gain 3 [Agility] and <style="upgradeHighlight">2 [HitDamageUp]</style> next turn instead.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale <style="upgradeHighlight">#4</style>, #6]\n\nPrzy użyciu Umiejętności Uderzenia zyskuje 1 [Agility] i <style="upgradeHighlight">1 [HitDamageUp]</style> na następną turę (maks. 2 razy).\n\nNa koniec tury, jeżeli w tej turze nie zadała żadnych obrażeń wrogom, zamiast tego zyskuje 3 [Agility] i <style="upgradeHighlight">2 [HitDamageUp]</style> na następną turę.

637. [AI · name] 동티++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29148].name
   EN: Burial Curse++
   PL: Klątwa Pogrzebowa++

638. [AI · desc] [편성 5번, 6번 인격 전용 효과]\n\n타격 스킬을 사용하여 적에게 적중 시, <style="upgradeHighlight">5 ~ 7</style>만큼 타격 피해를 추가로 입힘.\n\n우울 속성 공격 스킬일 경우, 효과가 강화되어 추가로 <style="upgradeHighlight">6</style>만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29149].desc
   EN: [Effects apply only to #5, #6 Deployed Identities]\n\nWhen hitting an enemy with a Blunt Skill, deal <style="upgradeHighlight">5~7</style> Blunt bonus Damage\n\nGloom Attack Skills: Heal <style="upgradeHighlight">6</style> HP as well
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5, #6]\n\nPrzy trafieniu wroga Umiejętnością Uderzenia zadaje dodatkowo <style="upgradeHighlight">5 ~ 7</style> obrażeń Uderzenia.\n\nUmiejętność ataku atrybutu Posępności: odzyskuje <style="upgradeHighlight">6</style> HP.

639. [AI · name] 압박 붕대++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29149].name
   EN: Compression Bandage++
   PL: Bandaż Uciskowy++

640. [AI · desc] 턴 시작 시 타격 공격 스킬을 보유한 경우, [AttackUp] 2, <style="upgradeHighlight">[HitDamageUp] 1</style> 얻음 (E.G.O 스킬 제외).\n\n타격 공격 스킬을 2개 이상 보유한 경우, 효과가 강화되어 [AttackUp] 2, [HitDamageUp] <style="upgradeHighlight">2</style> 얻음.\n\n빼기 코인을 사용하는 타격 공격 스킬을 2개 이상 보유한 경우, 효과가 더욱 강화되어 [AttackUp] 3, [HitDamageUp] <style="upgradeHighlight">3</style> 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29150].desc
   EN: Turn Start: Units with Blunt Attack Skills(except E.G.O Skills) gain 2 [AttackUp] and <style="upgradeHighlight">1 [HitDamageUp]</style> at Turn Start.\n\nUnits with 2+ Blunt Attack Skills gain 2 [AttackUp] and <style="upgradeHighlight">2</style> [HitDamageUp] instead.\n\nUnits with 2+ Blunt Attack Skills that use Minus Coins gain 3 [AttackUp] and <style="upgradeHighlight">3</style> [HitDamageUp] instead.
   PL: Na początku tury jednostki z Umiejętnością ataku Uderzenia zyskują 2 [AttackUp] i <style="upgradeHighlight">1 [HitDamageUp]</style> (poza Umiejętnościami E.G.O).\n\nJednostki z co najmniej 2 Umiejętnościami ataku Uderzenia zamiast tego zyskują 2 [AttackUp] i <style="upgradeHighlight">2</style> [HitDamageUp].\n\nJednostki z co najmniej 2 Umiejętnościami ataku Uderzenia z monetą Minus zamiast tego zyskują 3 [AttackUp] i <style="upgradeHighlight">3</style> [HitDamageUp].

641. [AI · name] 시간 굴레++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29150].name
   EN: Temporal Bridle++
   PL: Uździosek Czasu++

642. [AI · desc] [편성 3번, 4번, 5번, <style="upgradeHighlight">6번</style> 인격 전용 효과]\n\n타격 스킬의 합 종료 후에 코인이 2개 이상 남아있는 경우 피해량 +<style="upgradeHighlight">12.5</style>%, 3개 이상 남아있을 경우 피해량 +<style="upgradeHighlight">25</style>%, 4개 이상 남아있을 경우 피해량 +<style="upgradeHighlight">50</style>%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29151].desc
   EN: [Effects apply only to #3, #4, #5, and <style="upgradeHighlight">#6</style> Deployed Identities]\n\nIf there are 2+ remaining Coins after a Clash using a Blunt Skill, deal <style="upgradeHighlight">+12.5%</style> damage; if there are 3+ remaining Coins, deal <style="upgradeHighlight">+25%</style> damage; if there are 4+ remaining Coins, deal <style="upgradeHighlight">+50%</style> damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4, #5, <style="upgradeHighlight">#6</style>]\n\nJeżeli po zakończeniu Starcia Umiejętnością Uderzenia zostały co najmniej 2 monety, zadaje +<style="upgradeHighlight">12.5</style>% obrażeń; przy co najmniej 3 monetach zadaje +<style="upgradeHighlight">25</style>% obrażeń; przy co najmniej 4 monetach zadaje +<style="upgradeHighlight">50</style>% obrażeń.

643. [AI · name] 굳게 쥔 상++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29151].name
   EN: Clasped Sculpture++
   PL: Zaciśnięta Rzeźba++

644. [AI · desc] 참격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 세븐 협회 소속 인격은 관통, 타격 기본 공격 스킬에도 효과가 적용되고 약점 분석, <style="upgradeHighlight">합 위력 감소 1</style> 추가로 부여\n\n<style="upgradeHighlight">턴 시작 시</style>, 세븐 협회 소속 인격이 (자신을 제외한 다른 세븐 협회 소속 인격 수/2)만큼 합 위력 증가 얻음 (버림하여 처리, 최대 2). <style="upgradeHighlight">합 승리 시 해당 스킬의 피해량 +20%.</style>
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29194].desc
   EN: When winning a Clash with a Slash Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Seven Association Identities: above effect applies to Pierce and Blunt Base Attack Skills as well, and inflict Weakness Analyzed and 1<style="upgradeHighlight"> Clash Power Down</style> as well\n\n<style="upgradeHighlight">Turn Start</style>: Seven Association Identities gain (# of other Seven Association Identities / 2) Clash Power Up. (rounded down; max 2) <style="upgradeHighlight">On Clash Win, deal +20% damage with the Skill.</style>
   PL: Przy wygranej Starciu Umiejętnością podstawową ataku Cięcia nakłada 2 Spadek Poziomu Obrony na wroga na następną turę (1 raz na turę na Tożsamość; nie nakłada się na tego samego wroga).\n- Tożsamości Stowarzyszenia Seven: efekt stosuje się również przy Umiejętnościach podstawowych ataku Kłucia i Uderzenia, a także dodatkowo nakłada Analizę Słabości i <style="upgradeHighlight">1 Spadek Mocy Starcia</style>\n\n<style="upgradeHighlight">Na początku tury</style> Tożsamości Stowarzyszenia Seven zyskują Wzrost Mocy Starcia w wysokości (liczba innych Tożsamości Stowarzyszenia Seven/2) (w dół; maks. 2). <style="upgradeHighlight">Przy wygranej Starciu Umiejętności zadają +20% obrażeń.</style>

645. [AI · name] 짧은 케인 소드++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29194].name
   EN: Short Cane Sword++
   PL: Krótka Laska-Miecz++

646. [AI · desc] 참격 유형인 스킬 1의 합 위력 +1, 적중 시 공격 레벨 감소 2 부여.\n- 흑운회 소속 인격은 효과가 변경되어, <style="upgradeHighlight">모든</style> 기본 공격 스킬에 효과 적용\n\n흑운회 소속 인격이 턴 시작 시 위력 증가 1을 얻음. 기본 공격 스킬을 사용하여 적중 시 출혈 위력, 출혈 횟수를 부여할 때마다 호흡 위력 <style="upgradeHighlight">1~2</style> 얻음 (인격 별로 턴 당 최대 <style="upgradeHighlight">8</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29195].desc
   EN: Slash Attack Type Skill 1: Clash Power +1, inflict 2 Offense Level Down On Hit.\n- For Kurokumo Clan Identities: the above effects apply to <style="upgradeHighlight">all</style> Base Attack Skills instead\n\nTurn Start: Kurokumo Clan Identities gain 1 Power Up; when inflicting Bleed Potency or Count On Hit with a Base Attack Skill, gain <style="upgradeHighlight">1~2</style> Poise Potency (<style="upgradeHighlight">8</style> times per turn per Identity)
   PL: Umiejętność 1 typu Cięcia zyskuje Moc Starcia +1 i nakłada przy trafieniu 2 Spadek Poziomu Ataku.\n- Tożsamości Klanu Kurokumo: efekt stosuje się zamiast tego przy <style="upgradeHighlight">wszystkich</style> Umiejętnościach podstawowych ataku\n\nNa początku tury Tożsamości Klanu Kurokumo zyskują Wzrost Mocy 1; za każde nałożenie Krwawienia przy trafieniu Umiejętnością podstawową ataku zyskuje <style="upgradeHighlight">1 ~ 2</style> Moc Oddechu (maks. <style="upgradeHighlight">8</style> na turę na Tożsamość).

647. [AI · name] 구름무늬 호리병++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29195].name
   EN: Cloudpattern Gourd Bottle++
   PL: Kolba z Wzorem Obłoków++

648. [AI · desc] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 최대 2).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 <style="upgradeHighlight">2</style>회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 4 얻음 (인격 별로 턴 당 <style="upgradeHighlight">2</style>회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29198].desc
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; max 2 per enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well. (<style="upgradeHighlight">2</style> times per turn per Identity)\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 4 Poise Potency On Hit (<style="upgradeHighlight">2</style> times per turn per Identity)
   PL: Przy trafieniu po wygranej Starciu Umiejętnością podstawową ataku Kłucia nakłada 1 Więź na wroga na następną turę (1 raz na turę na Tożsamość; maks. 2 na tego samego wroga).\n- Tożsamości Stowarzyszenia Cinq: dodatkowo zyskują 1 Pośpiech na następną turę (<style="upgradeHighlight">2</style> razy na turę na Tożsamość)\n\nTożsamości Stowarzyszenia Cinq zyskują 4 Moc Oddechu przy wygranej Starciu i trafieniu Umiejętnością podstawową ataku wroga (w przypadku Anomalii — Partii) posiadającego ich Wyzwanie na Pojedynek, Punkt Witalny lub Atak Skupiony (<style="upgradeHighlight">2</style> razy na turę na Tożsamość).

649. [AI · name] 증명의 깃털++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29198].name
   EN: Plume of Proof++
   PL: Pióro Dowodu++

650. [AI · desc] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, <style="upgradeHighlight">모든</style> 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 <style="upgradeHighlight">합 위력 증가 1</style>,(자신이 보유한 부정적인 효과 중 가장 높은 수치의 값 +1)만큼 [AttackUp]를 얻음 (최대 <style="upgradeHighlight">5</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29199].desc
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to <style="upgradeHighlight">all</style> Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain <style="upgradeHighlight">1 Clash Power Up</style> and (value of highest Stack among negative effects on self + 1) [AttackUp]. (max <style="upgradeHighlight">5</style>)
   PL: Umiejętność 2 typu Kłucia zyskuje Poziom Ataku +2; przy 2 monetach lub mniej efekt jest wzmocniony: Poziom Ataku +2 i Moc Starcia +(2/liczba monet).\n- Tożsamości Sojuszu Wyzwolenia Technologii: efekt zmienia się i stosuje do <style="upgradeHighlight">wszystkich</style> podstawowych Umiejętności ataku\n\nNa początku tury Tożsamości Sojuszu Wyzwolenia Technologii zyskują <style="upgradeHighlight">1 Wzrost Mocy Starcia</style> oraz [AttackUp] w liczbie równej (najwyższa wartość posiadanych ujemnych efektów +1) (maks. <style="upgradeHighlight">5</style>).

651. [AI · name] 튿어진 소매++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29199].name
   EN: Torn Hems++
   PL: Podarte Rękawy++

652. [AI · desc] 타격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 디에치 협회 소속 인격은 참격, 관통 기본 공격 스킬에도 효과가 적용되고 방어 레벨 감소 1 추가로 부여\n\n디에치 협회 소속 인격이 버림 스킬을 사용하여 자신의 스킬을 버렸다면, 다음 턴 시작 시 <style="upgradeHighlight">(버린 스킬의 등급+2)</style>만큼 공격 레벨 증가 얻음 (가장 높은 등급으로 계산, 최대 <style="upgradeHighlight">5</style>).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29202].desc
   EN: When winning a Clash with a Blunt Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Dieci Association Identities: above effect applies to Slash and Pierce Base Attack Skills as well; inflict 1 additional Defense Level Down\n\nIf a Dieci Association Identity Discarded their own Skill using a Discard Skill, gain <style="upgradeHighlight">(rank of the Discarded Skill + 2)</style> Offense Level Up at the next Turn Start. (if multiple are discarded, take the highest value; max <style="upgradeHighlight">5</style>)
   PL: Przy wygranej Starciu podstawową Umiejętnością ataku Uderzenia nakłada na cel 2 Spadku Poziomu Obrony na następną turę (1 raz na turę na Tożsamość; nie kumuluje się na tym samym wrogu).\n- Tożsamości Stowarzyszenia Dieci: efekt stosuje się również do podstawowych Umiejętności ataku Cięcia i Kłucia oraz nakłada dodatkowo 1 Spadek Poziomu Obrony\n\nJeżeli Tożsamość Stowarzyszenia Dieci odrzuciła własną Umiejętność Umiejętnością Odrzucenia, na początku następnej tury zyskuje Wzrost Poziomu Ataku równy (Ranga odrzuconej Umiejętności<style="upgradeHighlight">+2</style>) (liczone wg najwyższej rangi; maks. <style="upgradeHighlight">5</style>).

653. [AI · name] 포켓 암기 노트++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29202].name
   EN: Pocket Flashcards++
   PL: Kieszonkowe Fiszki++

654. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력 또는 특수 화상을 부여할 경우, 모든 적에게 [Combustion] 위력 3 무작위로 나누어 부여.\n\n분노 완전 공명을 발동하였다면 전투 시작 시, 모든 적에게 [Combustion] 위력 5 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9001].desc
   EN: When applying [Combustion] Potency or 'Unique Burn' to an enemy with [Combustion] or 'Unique Burn', randomly inflict a total of 3 [Combustion] Potency between all enemies.\n\nWhen activating Wrath Absolute Resonance, randomly inflict a total of 5 [Combustion] Potency between all enemies at Combat Start.
   PL: Gdy Umiejętność nakłada Moc [Combustion] lub Szczególne Podpalenie wroga w stanie [Combustion] lub 'Szczególnego Podpalenia', losowo dzieli 3 Moc [Combustion] między wszystkich wrogów.\n\nPrzy wywołaniu Pełnego Rezonansu Gniewu, na początku walki losowo dzieli 5 Moc [Combustion] między wszystkich wrogów.

655. [AI · desc] 공격 스킬을 사용하여 적을 하나 이상 처치하였다면 해당 스킬 속성의 E.G.O 자원을 다음 턴 시작 시 얻음.\n\n분노 속성 공격 스킬을 사용할 경우, 효과가 강화되어 해당 아군이 보유한 모든 공격 스킬 속성의 E.G.O 자원을 다음 턴 시작 시 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9002].desc
   EN: After defeating 1 or more enemy using an Attack Skill, gain +1 E.G.O resource of that Attack Skill's Affinity at the next Turn Start.\n\nIf the Attack Skill's Affinity was Wrath, gain +1 E.G.O resource of all affinities the ally has at the next Turn Start instead.
   PL: Po pokonaniu co najmniej jednego wroga Umiejętnością ataku, zyskuje na początku następnej tury zasób E.G.O atrybutu tej Umiejętności.\n\nGdy użyto Umiejętności ataku atrybutu Gniewu, efekt jest wzmocniony i zyskuje na początku następnej tury zasoby E.G.O wszystkich atrybutów Umiejętności ataku tego sojusznika.

656. [AI · desc] 전투 시작 시 모든 적(환상체일 경우, 모든 부위)이 [Combustion] 또는 특수 화상에 걸린 경우, 적 전체(환상체일 경우, 모든 부위)에게 [Combustion] 위력 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9003].desc
   EN: Combat Start: if all enemies (or all Abnormality parts) have [Combustion] or 'Unique Burn', inflict 2 [Combustion] Potency on all enemies (or all Abnormality parts).
   PL: Na początku walki, jeżeli wszyscy wrogowie (Anomalie — wszystkie Partie) są w stanie [Combustion] lub 'Szczególnego Podpalenia', nakłada 2 Moc [Combustion] na wszystkich wrogów (Anomalie — wszystkie Partie).

657. [AI · desc] 스킬을 사용하여 적에게 적중 시, 해당 아군이 잃은 체력의 12.5%만큼 체력을 회복(인격마다 턴 당 1회 발동).\n\n분노 속성 스킬을 사용할 경우, 효과가 강화되어 잃은 체력의 25%만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9004].desc
   EN: When hitting an enemy with a Skill, heal 12.5% of the character’s missing HP. (Once per character per turn.)\n\nIf the Skill’s Affinity was Wrath, heal 25% of missing HP instead.
   PL: Przy trafieniu wroga Umiejętnością, odzyskuje HP równy 12.5% brakującego HP tej Tożsamości (1 raz na postać na turę).\n\nGdy użyto Umiejętności atrybutu Gniewu, efekt jest wzmocniony i odzyskuje HP równy 25% brakującego HP.

658. [AI · desc] [Laceration] 위력 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 적중 시, 대상에게 [Laceration] 위력 4 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9005].desc
   EN: When hitting an enemy with a Skill that inflicts [Laceration] Potency or 'Unique Bleed', inflict 4 [Laceration] Potency.
   PL: Przy trafieniu wroga Umiejętnością nakładającą Moc [Laceration] lub Szczególne Krwawienie, nakłada 4 Moc [Laceration] na cel.

659. [AI · desc] 턴 시작 시, 직전 턴에 사용한 공격 스킬 속성에 해당하지 않는 나머지 모든 속성의 E.G.O 자원 중 무작위 하나 +1.\n\n사용한 공격 스킬 속성 중 색욕이 존재할 경우, 효과가 강화되어 이전 턴에 사용한 공격 스킬 속성에 해당하지 않는 나머지 모든 속성의 E.G.O 자원 전부 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9006].desc
   EN: Turn Start: Gain +1 E.G.O resource of a random Affinity that does not correspond to any Attack Skill Affinity used last turn.\n\nIf a Lust Affinity Attack Skill was used last turn: Gain 1 of every Affinity E.G.O resource that does not correspond to any Attack Skill Affinity used last turn instead.
   PL: Na początku tury zyskuje +1 losowego zasobu E.G.O atrybutu nieodpowiadającego żadnemu atrybutowi Umiejętności ataku użytych w poprzedniej turze.\n\nJeżeli wśród użytych atrybutów Umiejętności ataku była Żądza, efekt jest wzmocniony i zyskuje +1 wszystkich zasobów E.G.O atrybutów nieodpowiadających żadnemu atrybutowi Umiejętności ataku użytych w poprzedniej turze.

660. [AI · desc] 턴 시작 시, 처음으로 적에게 피해를 입힌 공격 스킬의 피해량 절반만큼 무작위 대상 하나에게 고정 피해를 입힘.\n\n색욕 속성의 공격 스킬을 사용할 경우, 효과가 강화되어 무작위 대상 둘에게 고정 피해를 입힘.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9007].desc
   EN: Turn Start: When dealing damage with an Attack Skill for the first time, deal half its damage as fixed damage to a random enemy.\n\nIf the Attack Skill's Affinity was Lust, deal said damage to two random enemies instead.
   PL: Na początku tury zadaje obrażenia stałe losowemu celowi równe połowie obrażeń pierwszej Umiejętności ataku, która zadała wrogowi obrażenia.\n\nJeżeli użyto Umiejętności ataku atrybutu Żądzy, efekt jest wzmocniony i zadaje obrażenia stałe dwóm losowym celom.

661. [AI · desc] 단일 코인 스킬을 사용하여 적에게 적중 시, 대상에게 [Laceration] 위력 1 부여하고 다음 턴까지 [DefenseDown] 2 부여.\n\n대상이 [Laceration]또는 특수 출혈에 걸린 상태일 경우, 효과가 강화되어 [Laceration] 위력 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9008].desc
   EN: When hitting an enemy using a single-Coin Skill, inflict 1 [Laceration] Potency. Inflict 2 [DefenseDown] until the end of the next turn.\nIf the target already has [Laceration] or 'Unique Bleed', inflict 3 [Laceration] Potency instead.
   PL: Przy trafieniu wroga Umiejętnością z jedną monetą, nakłada 1 Moc [Laceration] i 2 [DefenseDown] do końca następnej tury.\n\nJeżeli cel jest w stanie [Laceration] lub 'Szczególnego Krwawienia', efekt jest wzmocniony i nakłada 3 Moc [Laceration].

662. [AI · desc] [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 색욕 속성의 스킬을 사용하여 적에게 적중 시, 대상에게 [Combustion] 위력 3 부여.\n\n턴 시작 시 [Combustion] 위력 20 이상을 보유한 적의 경우, [Combustion] 위력이 2배로 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9009].desc
   EN: When hitting an enemy with a Lust Affinity Skill or a Skill that inflicts [Combustion] Potency or 'Unique Burn', inflict 3 [Combustion] Potency.\n\nTurn Start: If the enemy has 20+ [Combustion] Potency, (Current [Combustion] Potency on enemy) x2
   PL: Przy trafieniu wroga Umiejętnością nakładającą Moc [Combustion] lub Szczególne Podpalenie albo Umiejętnością atrybutu Żądzy, nakłada 3 Moc [Combustion] na cel.\n\nNa początku tury, jeżeli wróg ma 20+ Moc [Combustion], Moc [Combustion] rośnie 2 razy.

663. [AI · desc] 턴 시작 시, 무작위 아군 하나가 [AttackDmgUp] 2 얻음.\n\n색욕 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [AttackDmgUp] 1 추가로 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9010].desc
   EN: Turn Start: apply 2 [AttackDmgUp] to a random ally.\n\nPrioritizes allies with Lust Affinity Attack Skills; apply 1 additional [AttackDmgUp] to the said ally.
   PL: Na początku tury 1 losowy sojusznik zyskuje 2 [AttackDmgUp].\n\nPierwszeństwo mają sojusznicy z Umiejętnościami ataku atrybutu Żądzy; ta Tożsamość zyskuje dodatkowo 1 [AttackDmgUp].

664. [AI · name] 블러디 가젯
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9010].name
   EN: Bloody Gadget
   PL: Krwawy Gadżet

665. [AI · desc] 나태 완전 공명을 발동하였거나 공격 가중치가 2 이상인 스킬을 사용하는 경우 발동.\n\n전투 시작 시, 아군 전체의 스킬 위력 +2.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9011].desc
   EN: When activating Sloth Absolute Resonance or using a Skill with 2+ Atk Weight:\n\nAll allies gain +2 Skill Power at Combat Start.
   PL: Uruchamia się przy Pełnym Rezonansie Lenistwa lub użyciu Umiejętności z Wagą ataku 2+.\n\nNa początku walki wszyscy sojusznicy zyskują +2 Mocy Umiejętności.

666. [AI · desc] 타격 스킬 또는 나태 속성 스킬로 공격 종료시 적이 사망했으면, 해당 아군이 이번 턴을 제외한 다음 턴부터 2턴 동안 타격 스킬 위력 +2.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9012].desc
   EN: If an enemy is killed by Attack End of a Blunt Skill or a Sloth Skill: For 2 turns, starting next turn, raise the Blunt Skill Power by 2 for the unit who used the Skill
   PL: Jeżeli na koniec ataku Umiejętność Obuchowa lub atrybutu Lenistwa zabije wroga, Tożsamość, która jej użyła, zyskuje od następnej tury (z pominięciem bieżącej) przez 2 tury Moc Umiejętności Obuchowych +2.

667. [AI · desc] 스킬을 사용하여 적에게 적중 시 12 이상의 체력 피해를 입혔다면, 대상에게 [Burst] 위력 2 부여.\n\n참격 스킬을 사용할 경우, 효과가 강화되어 [Burst] 위력 4 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9013].desc
   EN: Whenever an ally deals 12+ HP damage to an enemy with a Skill, inflict 2 [Burst] Potency on target.\n\nWhen using a Slash Skill, inflict 4 [Burst] Potency instead.
   PL: Gdy Umiejętność zada wrogowi co najmniej 12 obrażeń HP, nakłada 2 Moc [Burst] na cel.\n\nUmiejętność Cięcia: efekt jest wzmocniony i nakłada 4 Moc [Burst].

668. [AI · desc] 전투 시작 시 처음으로 사용된 아군의 단일 코인 공격 스킬로 대상이 되는 적이 아무도 사망하지 않았다면, 해당 스킬을 한 번 더 사용함.\n\n단일 코인 공격 스킬 또는 나태 속성의 스킬로 적을 처치한 경우, 다음 턴 동안 해당 아군의 스킬 위력 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9014].desc
   EN: If the first single-Coin Attack Skill that an ally uses during the combat phase doesn’t defeat any enemies, use the Skill one more time.\n\nAfter defeating an enemy by using a Sloth or single-Coin Skill, the ally gains +1 Skill Power for the next turn.
   PL: Jeżeli pierwsza Umiejętność ataku z jedną monetą użyta przez sojusznika podczas fazy walki nie pokona żadnego wroga, używa tej Umiejętności jeszcze raz.\n\nPo pokonaniu wroga Umiejętnością atrybutu Lenistwa lub z jedną monetą, ten sojusznik zyskuje Moc Umiejętności +1 na następną turę.

669. [AI · desc] 흐트러짐 상태의 적에게 스킬을 사용하여 가하는 피해량 +10%.\n\n진동 위력, 진동 횟수를 부여하거나, 진폭 변환, 진동 폭발, 진폭 얽힘 효과를 보유한 스킬 또는 나태 속성 스킬을 사용할 경우, 효과가 강화되어 피해량 +20%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9015].desc
   EN: Skills deal +10% damage to Staggered enemies.\n\nIf the Skill inflicts Tremor Potency, Tremor Count, triggers Amplitude Conversion, Tremor Burst, or Amplitude Entanglement, or if the Skill's Affinity was Sloth, deal +20% damage instead.
   PL: Umiejętności zadają +10% obrażeń wrogom w stanie Oszołomienia.\n\nJeżeli Umiejętność nakłada Moc Wstrząsu lub Licznik Wstrząsu, wywołuje Konwersję Amplitudy, Wybuch Wstrząsu lub Splątanie Amplitudy albo atrybut Lenistwa, zamiast tego zadaje +20% obrażeń.

670. [AI · desc] 흐트러짐 상태가 아닌 적에게 탐식 속성 스킬을 사용하여 적중하였거나 또는 스킬 효과로 [Vibration] 위력을 부여할 경우, 모든 적(환상체일 경우, 모든 부위)에게 [Vibration] 위력 4 무작위로 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9016].desc
   EN: After hitting a non-Staggered enemy by using a Gluttony Affinity Skill, or inflicting [Vibration] Potency using Skill effects, randomly inflict a total of 4 [Vibration] Potency between all enemies(or all Abnormality parts).
   PL: Po trafieniu wroga niebędącego w stanie Oszołomienia Umiejętnością atrybutu Obżarstwa albo nakładaniu Moc [Vibration] efektem Umiejętności, losowo dzieli 4 Moc [Vibration] między wszystkich wrogów (w przypadku Anomalii — wszystkie Partie).

671. [AI · desc] 적이 흐트러짐 상태에 빠질 때마다 아군 중 가장 체력이 적은 인격이 최대 체력의 5%만큼 체력을 회복.\n\n회복 효과를 받는 인격이 탐식 속성 공격 스킬을 보유한 경우, 효과가 강화되어 최대 체력의 10%만큼을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9017].desc
   EN: Whenever an enemy is Staggered, the ally with the least HP heals 5% of their Max HP.\n\nIf said ally has Gluttony Affinity Attack Skills, heal 10% of Max HP instead.
   PL: Za każdym razem, gdy wróg ulega Oszołomieniu, sojusznik z najmniejszym HP odzyskuje 5% Maks. HP.\n\nJeżeli ta Tożsamość ma Umiejętności ataku Obżarstwa, zamiast tego odzyskuje 10% Maks. HP.

672. [AI · desc] 턴 시작 시, 무작위 적 하나(환상체일 경우, 모든 부위)에게 [Burst] 위력 4 부여.\n\n탐식 완전 공명을 발동하였다면 전투 시작 시, 모든 적에게 [Burst] 위력 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9018].desc
   EN: Turn Start: inflict 4 [Burst] Potency on a random enemy(or all Abnormality parts).\n\nWhen activating Gluttony Absolute Resonance, inflict 2 [Burst] Potency on all enemies at Combat Start.
   PL: Na początku tury nakłada 4 Moc [Burst] na losowego wroga (w przypadku Anomalii — wszystkie Partie).\n\nPrzy wywołaniu Pełnego Rezonansu Obżarstwa, na początku walki nakłada 2 Moc [Burst] na wszystkich wrogów.

673. [AI · desc] 관통 스킬 또는 탐식 속성의 스킬을 사용하여 적에게 적중 시, 대상에게 [DefenseDown] 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9019].desc
   EN: When hitting an enemy with a Pierce Skill or a Gluttony Affinity Skill, inflict 2 [DefenseDown].
   PL: Przy trafieniu wroga Umiejętnością Kłucia lub atrybutu Obżarstwa, nakłada 2 [DefenseDown] na cel.

674. [AI · desc] 턴 시작 시 흐트러짐 상태인 적들이 있을 경우, 대상은 흐트러짐 상태에서 풀려나는 대신 (8+흐트러짐 단계x4)만큼 [Laceration] 위력을 얻고 그 수치의 절반만큼 이번 턴과 다음 턴 동안 대상에게 [AttackDown] 부여(동일한 적에게는 전투 당 1회 발동하며, 흐트러짐 상태에서 풀려나지 않는 특정 적에게는 발동하지 않음).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9020].desc
   EN: Turn Start: If there are Staggered enemies, un-Stagger enemies. Then, inflict (8 + Stagger LV x 4) [Laceration] Potency and (8 + Stagger LV x4)/2 [AttackDown] on them this turn and next turn. (Activates once per enemy per Encounter. Does not activate against certain enemies that do not recover from Stagger)
   PL: Na początku tury, jeżeli są wrogowie w stanie Oszołomienia, zamiast dochodzić do siebie z Oszołomienia otrzymują (8+poziom Oszołomienia x 4) Moc [Laceration] oraz [AttackDown] równy połowie tej wartości w tej i następnej turze (uruchamia się 1 raz na potyczkę na tego samego wroga; nie uruchamia się na szczególnych wrogach nie dochodzących do siebie z Oszołomienia).

675. [AI · name] 흰 목화
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9020].name
   EN: White Gossypium
   PL: Białe Gossypium

676. [AI · desc] 턴 시작 시, 우울 속성 E.G.O 자원 +1, 나머지 속성의 E.G.O 자원 중 무작위 2종 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9021].desc
   EN: Turn Start: gain +1 Gloom E.G.O resource and +1 E.G.O resource of 2 other random Affinities.
   PL: Na początku tury zyskuje +1 zasobu E.G.O atrybutu Posępności oraz +1 zasobów E.G.O 2 innych losowych atrybutów.

677. [AI · desc] 공격 가중치가 1인 스킬을 사용할 경우, 가하는 피해량 +15%.\n\n우울 완전 공명을 발동하였다면 전투 시작 시, 모든 아군이 [AttackUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9022].desc
   EN: Skills with 1 Atk Weight deal +15% damage.\n\nWhen activating Gloom Absolute Resonance, apply 2 [AttackUp] to all allies at Combat Start.
   PL: Umiejętności z Wagą ataku 1 zadają +15% obrażeń.\n\nPrzy wywołaniu Pełnego Rezonansu Posępności, na początku walki wszyscy sojusznicy zyskują 2 [AttackUp].

678. [AI · desc] 스킬 효과로 [Burst] 위력을 부여할 때마다 대상에게 [Burst] 위력 1, [Burst] 횟수 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9023].desc
   EN: When inflicting [Burst] Potency with Skill effects, Inflict 1 [Burst] Potency and +1 [Burst] Count on target.
   PL: Za każdym razem, gdy Umiejętność nakłada Moc [Burst], nakłada 1 Moc [Burst] i 1 Licznika [Burst] na cel.

679. [AI · name] 벼락가지
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9023].name
   EN: Thunderbranch
   PL: Gałąź Gromu

680. [AI · desc] [VibrationExplosion]된 적에게 다음 턴에 [AttackDown] 5와 [DefenseDown] 5 부여. (턴 당 최대 3회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9024].desc
   EN: Inflict 5 [AttackDown] and 5 [DefenseDown] next turn against enemies affected by [VibrationExplosion]. (3 times per turn)
   PL: Nakłada 5 [AttackDown] i 5 [DefenseDown] na następną turę wrogom pod wpływem [VibrationExplosion]. (do 3 razy na turę)

681. [AI · desc] 공격 가중치가 2 이상인 스킬을 사용하여 적에게 적중 시, 가하는 피해량 +20%.\n\n공격 가중치가 2 이상인 스킬 또는 우울 속성 스킬을 사용하여 적에게 적중 시, 입힌 피해량의 20%만큼 해당 아군이 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9025].desc
   EN: When using a Skill with 2+ Atk Weight, increase its damage by 20%.\n\nWhen hitting an enemy with a Skill with 2+ Atk Weight or a Gloom Affinity Skill, heal by 20% of the damage dealt.
   PL: Umiejętności z Wagą ataku 2 lub wyższą zadają +20% obrażeń przy trafieniu wroga.\n\nPrzy trafieniu wroga Umiejętnością z Wagą ataku 2 lub wyższą albo atrybutu Posępności, ten sojusznik odzyskuje HP równe 20% zadanych obrażeń.

682. [AI · desc] 단일 코인 스킬 또는 오만 속성의 스킬을 사용하여 적에게 적중 시, 다음 턴에 해당 아군이 [AttackUp] 2, [DefenseUp] 2 얻음(최대 5).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9026].desc
   EN: When hitting an enemy with a single-Coin Skill or a Pride Affinity Skill, gain 2 [AttackUp] and 2 [DefenseUp] next turn. (Max 5)
   PL: Przy trafieniu wroga Umiejętnością z jedną monetą lub atrybutu Pychy, ten sojusznik zyskuje 2 [AttackUp] i 2 [DefenseUp] na następną turę (maks. 5).

683. [AI · desc] 타격 스킬 또는 오만 속성 스킬을 사용하여 적에게 적중 시, 대상에게 2만큼의 정신력 고정 피해를 입힘.\n\n정신력이 0 미만인 아군이 가하는 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9027].desc
   EN: When hitting an enemy with a Blunt Skill or a Pride Affinity Skill, inflict 2 fixed SP damage on target.\n\nAllies with less than 0 SP deal +10% damage.
   PL: Przy trafieniu wroga Umiejętnością Obuchową lub atrybutu Pychy, zadaje celowi 2 obrażeń stałych Poczytalności.\n\nSojusznicy z Poczytalnością poniżej 0 zadają +10% obrażeń.

684. [AI · desc] 스테이지 첫 턴 시작 시, 가장 체력이 적은 아군이 최대 체력의 15%만큼 체력을 회복.\n\n오만 완전 공명을 발동하였다면 전투 시작 시, 가장 체력이 적은 아군이 잃은 체력의 12.5%만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9028].desc
   EN: First Turn Start of an Encounter: the ally with the least HP heals 15% of their Max HP.\n\nWhen activating Pride Absolute Resonance, the ally with the least HP heals 12.5% of their missing HP at Combat Start.
   PL: Na pierwszym początku tury spotkania sojusznik z najmniejszym HP odzyskuje 15% Maks. HP.\n\nPrzy wywołaniu Pełnego Rezonansu Pychy, na początku walki sojusznik z najmniejszym HP odzyskuje 12.5% brakującego HP.

685. [AI · desc] 전투 시작 단계에서 [Laceration] 또는 특수 출혈에 걸린 적에게 가하는 피해량 +10%\n\n전투 시작 단계에서 [Laceration] 또는 특수 출혈에 걸린 적에게 대상에게 받는 피해량 -20%\n\n오만 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [Laceration] 또는 특수 출혈에 걸린 적에게 가하는 피해량 +20%\n\n오만 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [Laceration] 또는 특수 출혈에 걸린 적에게 받는 피해량 -30%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9029].desc
   EN: Deal +10% damage against enemies with [Laceration] or 'Unique Bleed' at Combat Start\n\nTake -20% damage from enemies with [Laceration] or 'Unique Bleed' at Combat Start\n\nAllies with Pride Affinity Attack Skills deal +20% damage against enemies with [Laceration] or 'Unique Bleed' instead.\n\nAllies with Pride Affinity Attack Skills take -30% damage from enemies with [Laceration] or 'Unique Bleed' instead.
   PL: Na początku walki zadaje +10% obrażeń wrogom w stanie [Laceration] lub 'Szczególnego Krwawienia'\n\nNa początku walki otrzymuje -20% obrażeń od wrogów w stanie [Laceration] lub 'Szczególnego Krwawienia'\n\nSojusznicy z Umiejętnościami ataku atrybutu Pychy: zamiast tego zadają +20% obrażeń wrogom w stanie [Laceration] lub 'Szczególnego Krwawienia'\n\nSojusznicy z Umiejętnościami ataku atrybutu Pychy: zamiast tego otrzymują -30% obrażeń od wrogów w stanie [Laceration] lub 'Szczególnego Krwawienia'

686. [AI · desc] 관통 스킬 또는 오만 속성 스킬로 공격 종료시 적이 사망했으면, 해당 아군이 이번 턴을 제외한 다음 턴부터 2턴 동안 관통 스킬 위력 +2.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9030].desc
   EN: If an enemy is killed by Attack End of a Pierce Skill or a Pride Skill: For 2 turns, starting next turn, raise the Pierce Skill Power by 2 for the unit who used the Skill
   PL: Jeżeli na koniec ataku Umiejętność Kłucia lub atrybutu Pychy zabije wroga, Tożsamość, która jej użyła, zyskuje od następnej tury (z pominięciem bieżącej) przez 2 tury Moc Umiejętności Kłucia +2.

687. [AI · desc] 스테이지 첫 턴 시작 시, 적 전체(환상체일 경우, 모든 부위)에게 [Vibration] 위력 4, [Vibration] 횟수 4 부여.\n\n질투 속성 스킬을 사용하여 적에게 적중 시, 대상에게 [Vibration] 위력 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9031].desc
   EN: First Turn Start of an Encounter: inflict 4 [Vibration] Potency and 4 [Vibration] Count to all enemies. (Or all Abnormality parts)\n\nWhen hitting an enemy with an Envy Affinity Skill, inflict 2 [Vibration] Potency on target.
   PL: Na pierwszym początku tury spotkania nakłada 4 Moc [Vibration] i 4 Liczniki [Vibration] na wszystkich wrogów (w przypadku Anomalii — wszystkie Partie).\n\nPrzy trafieniu wroga Umiejętnością atrybutu Zazdrości, nakłada 2 Moc [Vibration] na cel.

688. [AI · desc] 참격 스킬 또는 질투 속성 스킬로 공격 종료시 적이 사망했으면, 해당 아군이 이번 턴을 제외한 다음 턴부터 2턴 동안 참격 스킬 위력 +2.\n\n질투 완전 공명을 발동하였다면, 전투 시작 시 모든 아군이 [AttackUp] 2, [DefenseUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9032].desc
   EN: If an enemy is killed by Attack End of a Slash Skill or an Envy Skill: For 2 turns, starting next turn, raise the Slash Skill Power by 2 for the unit who used the Skill\n\nWhen activating Envy A-Reson., all allies gain 2 [AttackUp] and 2 [DefenseUp] at Combat Start
   PL: Jeżeli na koniec ataku Umiejętność Cięcia lub atrybutu Zazdrości zabije wroga, Tożsamość, która jej użyła, zyskuje od następnej tury (z pominięciem bieżącej) przez 2 tury Moc Umiejętności Cięcia +2.\n\nPrzy wywołaniu Rezonansu Zazdrości (A), na początku walki wszyscy sojusznicy zyskują 2 [AttackUp] i 2 [DefenseUp].

689. [AI · desc] 스킬을 사용하여 적에게 적중 시, 대상에게 [Burst] 위력 3 부여.\n\n질투 속성 스킬을 사용할 경우, 효과가 강화되어 대상에게 [Burst] 위력 5 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9033].desc
   EN: When hitting an enemy with a Skill, inflict 3 [Burst] Potency on target.\n\nIf the Skill's Affinity was Envy, inflict 5 [Burst] Potency on target instead.
   PL: Przy trafieniu wroga Umiejętnością, nakłada 3 Moc [Burst] na cel.\n\nUmiejętność atrybutu Zazdrości: zamiast tego nakłada 5 Moc [Burst] na cel.

690. [AI · desc] [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 질투 속성 스킬을 사용하여 적에게 적중 시, 대상에게 해당 스킬의 코인 수 절반만큼 추가로 [Combustion] 위력 부여(소수는 올림하여 계산).\n- [중첩 발동 불가] 입주 신고 히스클리프 E.G.O의 패시브 「회로 연결」 발동 시, 이 효과가 발동하지 않음\n\n적중시 대상의 [Combustion] 위력이 99면, [IDMicroChip] 1 부여 (적당 1회, 턴당 3회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9034].desc
   EN: When hitting an enemy with an Envy Affinity Skill or a Skill that inflicts [Combustion] Potency or 'Unique Burn', inflict additional [Combustion] Potency by half the Skill's total Coins. (rounded up)\n- [Cannot Stack] When Move-in Reg. Heathcliff E.G.O Passive 「Circuit Wiring」 activates, this effect does not activate)\n\nOn Hit, if target has 99 [Combustion] Potency, inflict 1 [IDMicroChip] (once per enemy, 3 times per turn)
   PL: Przy trafieniu wroga Umiejętnością atrybutu Zazdrości albo nakładającą Moc [Combustion] lub Szczególne Podpalenie, nakłada dodatkowo Moc [Combustion] równą połowie liczby monet tej Umiejętności (zaokrąglając w górę).\n- [Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O 「Podłączenie Obwodu」 Tożsamości Kartą Zameldowania Heathcliff\n\nPrzy trafieniu, jeżeli cel ma 99 Moc [Combustion], nakłada 1 [IDMicroChip] (1 raz na wroga, do 3 razy na turę)

691. [AI · desc] 턴 시작 시, 적 전체에게 3만큼 질투 피해를 입힘.\n\n대상의 체력이 33% 미만이면 [ResultReduction] 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9035].desc
   EN: Turn Start: deal 3 fixed Envy Affinity damage to all enemies.\n\nInflict 1 [ResultReduction] to enemies with 33% or less HP.
   PL: Na początku tury zadaje 3 obrażeń stałych atrybutu Zazdrości wszystkim wrogom.\n\nNakłada 1 [ResultReduction] na celów z HP 33% lub mniejszym.

692. [AI · desc] 집중 전투 방식이 아닌 전투 스테이지 입장 시, 모든 적에게 최대 체력 20%만큼 고정 피해를 입힘.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9036].desc
   EN: At the start of a non-Focused Encounter, all enemies take fixed damage equal to 20% of their Max HP.
   PL: Na początku spotkania innego niż potyczki skupione zadaje obrażenia stałe równe 20% Maks. HP wszystkim wrogom.

693. [AI · desc] 스테이지 시작 시, 모든 속성의 E.G.O 자원 +1\n전투 승리시 가장 적게 보유한 E.G.O 자원 2종을 2개씩 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9037].desc
   EN: Encounter Start: Gain +1 E.G.O resource for every Sin Affinity\n\nUpon winning an Encounter, gain 2 E.G.O resource for the 2 least-owned Affinities
   PL: Na początku spotkania zyskuje +1 zasobów E.G.O wszystkich atrybutów\nPo wygranej potyczce zyskuje po 2 zasobów E.G.O 2 atrybutów o najmniejszym stanie

694. [AI · desc] 집중 전투 방식의 전투 스테이지 입장 시, 아군 전체에게 [AttackDmgUp] 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9038].desc
   EN: Focused Encounter Start: Apply 2 [AttackDmgUp] to all allies.
   PL: Na początku spotkania w trybie potyczek skupionych nakłada 2 [AttackDmgUp] wszystkim sojusznikom.

695. [AI · desc] 전투 스테이지 입장 시, 전투에 참여한 모든 아군이 최대 체력의 12%만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9039].desc
   EN: Encounter Start: all participating allies heal 12% of their Max HP.
   PL: Na początku spotkania wszyscy biorący udział sojusznicy odzyskują 12% Maks. HP.

696. [AI · desc] 전투 보상 카드의 첫 번째 카드가 등장할 수 있는 가장 높은 등급으로 변경됨.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9040].desc
   EN: Upgrade the first Encounter Reward Card to the highest tier it could spawn as.
   PL: Pierwsza karta nagrody potyczki zmienia się na najwyższy możliwy dla niej poziom.

697. [AI · desc] 아군이 스킬 효과로 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여할 때마다 해당 인격이 다음 턴에 공격 레벨이 1 증가 (최대 3).\n\n우울 또는 분노 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [Sinking] 위력 또는 [Sinking] 횟수를 부여할 때마다 다음 턴에 공격 레벨이 2 증가 (최대 4).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9041].desc
   EN: Whenever an ally inflicts [Sinking] Potency, Count, or 'Unique Sinking' on enemies with Skill Effects, the ally gains 1 'Offense Level' next turn. (Max 3)\n\nAllies with Gloom or Wrath Affinity Attack Skills, upon inflicting [Sinking] Potency or Count on enemies with Skill Effects, gain 2 'Offense Level' next turn instead. (Max 4)
   PL: Za każdym razem, gdy sojusznik nakłada na wroga Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie efektem Umiejętności, ta Tożsamość zyskuje Poziom Ataku +1 na następną turę (maks. 3).\n\nSojusznicy z Umiejętnościami ataku atrybutu Posępności lub Gniewu: przy każdym nałożeniu Moc [Sinking] lub Licznika [Sinking] zyskują zamiast tego Poziom Ataku +2 na następną turę (maks. 4).

698. [AI · name] 적색 지령
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9041].name
   EN: Red Order
   PL: Czerwony Rozkaz

699. [AI · desc] 아군이 스킬 효과로 적에게 부여하는 [Laceration] 위력 수치가 2배로 적용.\n\n턴 종료 시 [Laceration] 또는 특수 출혈에 걸린 적들이 다음 턴에 속도가 2만큼 감소.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9042].desc
   EN: Against enemies, allies inflict x2 [Laceration] Potency with Skill effects.\n\nTurn End: enemies with [Laceration] or 'Unique Bleed' lose 2 Speed next turn.
   PL: Sojusznicy nakładają na wrogów 2 razy mocniej Moc [Laceration] efektami Umiejętności.\n\nNa koniec tury wrogowie z [Laceration] lub 'Szczególnym Krwawieniem' tracą 2 Szybkości na następną turę.

700. [AI · name] 연기와 철조망
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9042].name
   EN: Smokes and Wires
   PL: Dym i Druty

701. [AI · desc] 분노 완전 공명을 발동하였거나 [Charge] 횟수 또는 특수 충전을 획득하거나 부여하는 스킬을 사용할 경우, 다음 턴 시작 시 모든 아군이 [Charge] 횟수 3 증가 (턴 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9043].desc
   EN: When activating Wrath Absolute Resonance or using a Skill that gains or applies [Charge] Count or 'Unique Charge', all allies gain +3 [Charge] Count at the next Turn Start. (Once per turn)
   PL: Przy Pełnym Rezonansie Gniewu albo użyciu Umiejętności zyskującej lub nakładającej Licznik [Charge] lub Szczególne Ładowanie, wszyscy sojusznicy zyskują +3 Liczniki [Charge] na początku następnej tury (1 raz na turę).

702. [AI · name] 사원증
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9043].name
   EN: Employee Card
   PL: Karta Pracownika

703. [AI · desc] 스킬을 사용하여 적에게 적중 시, 다음 턴에 대상에게 [Vibration] 위력 1 부여.\n\n분노 속성 스킬을 사용할 경우, 효과가 강화되어 [Vibration] 위력 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9044].desc
   EN: When hitting an enemy with a Skill, inflict 1 [Vibration] Potency next turn.\n\nIf the Skill's Affinity was Wrath, inflict 2 [Vibration] Potency instead.
   PL: Przy trafieniu wroga Umiejętnością, nakłada 1 Moc [Vibration] na cel na następną turę.\n\nUmiejętność atrybutu Gniewu: zamiast tego nakłada 2 Moc [Vibration].

704. [AI · name] 진동형 팔찌
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9044].name
   EN: Oscillating Bracelet
   PL: Oscylująca Bransoletka

705. [AI · desc] 턴 종료 시, [Combustion] 상태인 적에게 대상이 보유한 [Combustion] 횟수의 절반 만큼을 소모하여 ([Combustion] 위력 x 소모한 [Combustion] 횟수)만큼 추가 분노 피해를 입힘.(화상 횟수 최대 5 소모)\n\n불꽃의 편린 효과로 소모한 [Combustion] 횟수만큼, 다음 턴 동안 대상의 방어 레벨이 감소 (최대 3).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9045].desc
   EN: Turn End: consume half of [Combustion] Count on enemies with [Combustion] to deal ([Combustion] Potency x consumed [Combustion] Count) bonus Wrath damage. (can consume up to 5 [Combustion] Count)\n\nTargets lose ([Combustion] Count consumed by Glimpse of Flames) Defense Levels for the next turn. (max 3)
   PL: Na koniec tury, wrogom w stanie [Combustion] zużywa połowę ich Liczników [Combustion], zadając dodatkowe obrażenia Gniewu (Moc [Combustion] x zużyte Liczniki [Combustion]) (zużywa maks. 5 Liczników [Combustion]).\n\nNa następną turę cel traci Poziom Obrony równy Licznikom [Combustion] zużytym przez Ułamek Płomienia (maks. 3).

706. [AI · name] 불꽃의 편린
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9045].name
   EN: Glimpse of Flames
   PL: Ułamek Płomienia

707. [AI · desc] 턴 시작 시, [Breath] 상태인 아군이 [ResultEnhancement] 1 얻음.\n\n[Breath] 횟수를 5 이상 보유한 아군의 경우, 효과가 강화되어 [ResultEnhancement] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9046].desc
   EN: Turn Start: allies with [Breath] gain 1 [ResultEnhancement].\n\nAllies with 5+ [Breath] Count gain 2 [ResultEnhancement] instead.
   PL: Na początku tury sojusznicy w stanie [Breath] zyskują 1 [ResultEnhancement].\n\nSojusznicy z 5+ Licznikami [Breath] zamiast tego zyskują 2 [ResultEnhancement].

708. [AI · name] 물부리
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9046].name
   EN: Cigarette Holder
   PL: Uchwyt na Papierosy

709. [AI · desc] 턴 종료 시, 모든 적에게 현재 속도만큼 [Burst] 위력을 부여.\n\n색욕 완전 공명을 발동하였다면 전투 시작 시, 무작위 적 하나에게 [Burst] 위력 3, [Burst] 횟수 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9047].desc
   EN: Turn End: Inflict [Burst] Potency on all enemies equal to their current Speed values.\n\nWhen activating Lust Absolute Resonance, apply 3 [Burst] Potency and +3 [Burst] Count to a random enemy at Combat Start.
   PL: Na koniec tury nakłada Moc [Burst] równą ich bieżącej Szybkości wszystkim wrogom.\n\nPrzy wywołaniu Pełnego Rezonansu Żądzy, na początku walki nakłada 3 Moc [Burst] i 3 Liczniki [Burst] na losowego wroga.

710. [AI · desc] 흐트러짐 상태가 아닌 적에게 스킬 효과로 [Laceration] 위력 또는 특수 출혈을 부여할 때마다 대상에게 [Laceration] 위력 1, [Laceration] 횟수 1 부여.\n\n색욕 속성 스킬을 사용할 경우, 효과가 강화되어 [Laceration] 위력 3, [Laceration] 횟수 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9048].desc
   EN: When inflicting [Laceration] Potency or 'Unique Bleed' with Skill effects against non-Staggered enemies, inflict 1 [Laceration] Potency and +1 [Laceration] Count.\n\nIf the Skill's Affinity was Lust, inflict 3 [Laceration] Potency and +1 [Laceration] Count instead.
   PL: Za każdym razem, gdy Umiejętność nakłada Moc [Laceration] lub Szczególne Krwawienie na wroga niebędącego w stanie Oszołomienia, nakłada 1 Moc [Laceration] i 1 Licznika [Laceration] na cel.\n\nUmiejętność atrybutu Żądzy: zamiast tego nakłada 3 Moc [Laceration] i 1 Licznika [Laceration].

711. [AI · name] 녹슨 커터 나이프
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9048].name
   EN: Rusted Cutting Knife
   PL: Zardzewiały Nóż

712. [AI · desc] [Sinking] 위력 또는 특수 침잠을 부여하는 스킬을 사용하여 적에게 적중 시 체력 피해를 입혔다면, 턴 종료 시 대상에게 [Sinking] 위력 3, [Sinking] 횟수 2 부여 (동일한 적에게는 턴 당 1회 발동).\n\n우울 또는 색욕 완전 공명을 발동하였다면 전투 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 [Sinking] 위력 2, [Sinking] 횟수 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9049].desc
   EN: When hitting and dealing HP damage to an enemy with a Skill that inflicts [Sinking] Potency or 'Unique Sinking', inflict 3 [Sinking] Potency and +2 [Sinking] Count at Turn End. (Once per enemy per turn)\n\nWhen activating Gloom or Lust Absolute Resonance, inflict 2 [Sinking] Potency and +3 [Sinking] Count to all enemies(for Abnormalities, a random Part) at Combat Start.
   PL: Przy zadaniu obrażeń HP trafieniu wroga Umiejętnością nakładającą Moc [Sinking] lub Szczególne Zatonięcie, na koniec tury nakłada 3 Moc [Sinking] i 2 Liczniki [Sinking] na cel (uruchamia się 1 raz na turę na tego samego wroga).\n\nPrzy wywołaniu Pełnego Rezonansu Posępności lub Żądzy, na początku walki nakłada 2 Moc [Sinking] i 3 Liczniki [Sinking] wszystkim wrogom (w przypadku Anomalii — losowa Partia).

713. [AI · name] 가시밭길
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9049].name
   EN: Thorny Path
   PL: Kolczasta Ścieżka

714. [AI · desc] 스테이지 첫 턴 시작 시, 모든 적(환상체일 경우, 모든 부위)에게 [Laceration] 위력 1, [Laceration] 횟수 15 부여.\n\n턴 시작 시 [Laceration] 상태인 적의 공격 레벨과 방어 레벨이 이번 턴 동안 ([Laceration] 위력 / 3)만큼 감소 ([Laceration] 위력 30 스택 시, 효과 최대).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9050].desc
   EN: First Turn Start of an Encounter: inflict 1 [Laceration] Potency and +15 [Laceration] Count to all enemies (or all Abnormality parts).\n\nTurn Start: enemies with [Laceration] Potency lose ([Laceration] Potency/3) 'Offense Level' and 'Defense Level' for the turn. (Maxes out at 30 [Laceration] Potency stack)
   PL: Na pierwszym początku tury spotkania nakłada 1 Moc [Laceration] i 15 Liczników [Laceration] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa początku tury wrogowie w stanie [Laceration] tracą Poziom Ataku i Poziom Obrony równy (Moc [Laceration]/3) w tej turze (efekt osiąga maksimum przy 30 Mocy [Laceration]).

715. [AI · desc] 아군이 스킬 효과로 획득하는 [Breath] 위력 수치가 1.5배로 적용.\n\n아군이 나태 속성 스킬을 사용하여 적을 처치하였다면, 다음 턴 시작 시 [Breath] 위력 2, [Breath] 횟수 2 얻음 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9051].desc
   EN: Allies gain 1.5x [Breath] Potency from Skill effects.\n\nWhen an ally defeats an enemy with a Sloth Affinity Skill, they gain 2 [Breath] Potency and +2 [Breath] Count at the next Turn Start. (Once per turn)
   PL: Moc [Breath] zyskiwana przez sojuszników efektami Umiejętności działa 1.5 razy mocniej.\n\nGdy sojusznik pokona wroga Umiejętnością atrybutu Lenistwa, na początku następnej tury zyskuje 2 Moc [Breath] i 2 Liczniki [Breath] (1 raz na turę).

716. [AI · name] 돌무덤
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9051].name
   EN: Stone Tomb
   PL: Kamienny Grób

717. [AI · desc] 턴 시작 시, 무작위 아군 둘이 [Charge] 횟수 2 증가 (스킬을 사용하여 [Charge] 횟수 또는 특수 충전을 획득하는 인격을 우선으로 지정).\n\n나태 완전 공명을 발동하였다면 전투 시작 시, 무작위 아군 중 한 명이 [Charge] 횟수 3 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9052].desc
   EN: Turn Start: Two random allies gain +2 [Charge] Count. (Prioritizes Identities with Skills that gain [Charge] Count or 'Unique Charge')\n\nWhen activating Sloth Absolute Resonance, one random ally gains +3 [Charge] Count at Combat Start.
   PL: Na początku tury dwóch losowych sojuszników zyskuje +2 Liczniki [Charge] (pierwszeństwo mają Tożsamości z Umiejętnościami zyskującymi Licznik [Charge] lub Szczególne Ładowanie).\n\nPrzy wywołaniu Pełnego Rezonansu Lenistwa, na początku walki 1 losowy sojusznik zyskuje +3 Liczniki [Charge].

718. [AI · name] 휴대용 전지 소켓
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9052].name
   EN: Portable Battery Socket
   PL: Przenośne Gniazdo Baterii

719. [AI · desc] 웨이브 첫 턴 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 [Combustion] 위력 5, [Combustion] 횟수 3 부여.\n\n나태 완전 공명을 발동하였다면 전투 시작 시, 모든 적(환상체일 경우, 무작위 부위 하나)에게 [Combustion] 위력 3, [Combustion] 횟수 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9053].desc
   EN: First Turn Start of a wave: inflict 5 [Combustion] Potency and +3 [Combustion] Count to all enemies. (for Abnormalities, one random Part)\n\nWhen activating Sloth Absolute Resonance, inflict 3 [Combustion] Potency and +2 [Combustion] Count to all enemies (for Abnormalities, one random Part) at Combat Start.
   PL: Na pierwszym początku tury fali nakłada 5 Moc [Combustion] i 3 Liczniki [Combustion] wszystkim wrogom (w przypadku Anomalii — losowa Partia).\n\nPrzy wywołaniu Pełnego Rezonansu Lenistwa, na początku walki nakłada 3 Moc [Combustion] i 2 Liczniki [Combustion] wszystkim wrogom (w przypadku Anomalii — losowa Partia).

720. [AI · name] 먼지에서 먼지로
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9053].name
   EN: Dust to Dust
   PL: Z Pyłu w Pył

721. [AI · desc] 턴 시작 시 [Sinking] 상태인 적의 공격 레벨과 방어 레벨이 이번 턴 동안 3만큼 감소.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9054].desc
   EN: Turn Start: enemies with [Sinking] lose 3 'Offense Level' and 'Defense Level' for the turn.
   PL: Na początku tury wrogowie w stanie [Sinking] tracą 3 Poziomu Ataku i Poziomu Obrony w tej turze.

722. [AI · name] 녹아내린 시계태엽
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9054].name
   EN: Melted Spring
   PL: Roztopiona Sprężyna

723. [AI · desc] 턴 시작 시, 모든 적(환상체일 경우, 모든 부위)에게 [Vibration] 위력을 (현재 턴 x 2) 부여, [Vibration] 횟수 2 부여.\n\n턴 종료 시, 모든 적(환상체일 경우, 모든 부위)에게 [VibrationExplosion] 효과 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9055].desc
   EN: Turn Start: Inflict (Current Turn Count x 2) [Vibration] Potency and +2 [Vibration] Count on all enemies (or all Abnormality parts).\n\nTurn End: Trigger [VibrationExplosion] on all enemies (or all Abnormality parts).
   PL: Na początku tury nakłada (bieżąca tura x 2) Moc [Vibration] i 2 Liczniki [Vibration] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa koniec tury wywołuje [VibrationExplosion] na wszystkich wrogach (w przypadku Anomalii — wszystkie Partie).

724. [AI · name] 폭우
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9055].name
   EN: Downpour
   PL: Ulewa

725. [AI · desc] 전투 시작 단계에서 [Breath] 상태인 아군이 적에게 치명타 공격 적중 시, 다음 턴 시작 시 [Breath] 위력 5 얻고 [Breath] 횟수 2 증가 (턴 당 1회 발동).\n\n탐식 속성 스킬을 사용할 경우, 효과가 강화되어 다음 턴 시작 시 [Breath] 위력 7 얻고 [Breath] 횟수 3 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9056].desc
   EN: When an ally with [Breath] at Combat Start Critical Hits an enemy, gain 5 [Breath] Potency and +2 [Breath] Count at the next Turn Start. (Once per turn)\n\nIf the Skill's Affinity was Gluttony, gain 7 [Breath] Potency and +3 [Breath] Count instead at the next Turn Start.
   PL: Gdy sojusznik z [Breath] od początku walki trafi we wroga Krytyką, na początku następnej tury zyskuje 5 Moc [Breath] i +2 Liczniki [Breath] (uruchamia się 1 raz na turę).\n\nUmiejętność atrybutu Obżarstwa: zamiast tego zyskuje 7 Moc [Breath] i 3 Liczniki [Breath] na początku następnej tury.

726. [AI · name] 네잎클로버
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9056].name
   EN: Four-leaf Clover
   PL: Czterolistna Koniczyna

727. [AI · desc] 턴 시작 시, [Charge] 횟수가 15 이상인 인격이 있을 경우 발동. (특수 충전을 포함)\n\n전투 시작 시, 해당 인격이 [Charge] 횟수를 3 소모하고 이번 턴 동안 공격 레벨이 5 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9057].desc
   EN: This Gift activates when an ally has 15+ [Charge] Count at Turn Start. (including 'Unique Charge')\n\nCombat Start: the ally with 15+ [Charge] Count loses 3 [Charge] Count and gains 5 'Offense Level' for the turn.
   PL: Uruchamia się, gdy na początku tury jakaś Tożsamość ma co najmniej 15 Liczników [Charge] (wliczając Szczególne Ładowanie).\n\nNa początku walki ta Tożsamość zużywa 3 Liczniki [Charge] i zyskuje Poziom Ataku +5 w tej turze.

728. [AI · name] 야간투시경
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9057].name
   EN: Nightvision Goggles
   PL: Gogle Noktowizyjne

729. [AI · desc] 턴 시작 시, 이전 턴에 사용한 탐식 속성 이외의 E.G.O 스킬 횟수 만큼 무작위 E.G.O 자원 +1.\n\n탐식 속성 E.G.O 스킬을 사용할 경우, 효과가 강화되어 사용한 탐식 속성 E.G.O 스킬 횟수 만큼 무작위 E.G.O 자원 +3.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9058].desc
   EN: Turn Start: gain +1 E.G.O resource of a random Affinity for each non-Gluttony E.G.O skill used last turn.\n\nIf a Gluttony Affinity E.G.O Skill was used, gain +3 E.G.O resources of a random Affinity for each Gluttony E.G.O Skill used last turn instead.
   PL: Na początku tury zyskuje +1 losowego zasobu E.G.O za każdą Umiejętność E.G.O atrybutu innego niż Obżarstwo użyte w poprzedniej turze.\n\nUżycie Umiejętności E.G.O atrybutu Obżarstwa: zamiast tego zyskuje +3 losowych zasobów E.G.O za każdą użytą Umiejętność E.G.O atrybutu Obżarstwa.

730. [AI · name] 디스크 파편
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9058].name
   EN: Disk Fragment
   PL: Fragment Dysku

731. [AI · desc] 스킬을 사용하여 적에게 적중 시 체력 피해를 입혔다면, 대상에게 [Sinking] 위력 3 부여.\n\n탐식 속성 스킬을 사용할 경우, 효과가 강화되어 대상에게 [Sinking] 위력 5 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9059].desc
   EN: When hitting and dealing HP damage to an enemy with a Skill, inflict 3 [Sinking] Potency.\n\nIf the Skill's Affinity was Gluttony, inflict 5 [Sinking] Potency instead.
   PL: Przy zadaniu obrażeń HP trafieniu wroga Umiejętnością, nakłada 3 Moc [Sinking] na cel.\n\nUmiejętność atrybutu Obżarstwa: zamiast tego nakłada 5 Moc [Sinking].

732. [AI · name] 한겨울 밤의 악몽
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9059].name
   EN: Midwinter Nightmare
   PL: Koszmara Środka Zimy

733. [AI · desc] 턴 시작 시, 적 전체(환상체일 경우, 모든 부위)에게 [Burst] 위력 3, [Burst] 횟수 3 부여.\n\n턴 종료 시, 모든 적(환상체일 경우, 모든 부위)이 (파열 위력 x 파열 횟수)만큼 탐식 피해를 입음. (파열 횟수 최대 5까지 적용)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9060].desc
   EN: Turn Start: inflict 3 [Burst] Potency and +3 [Burst] Count on all enemies. (or all Abnormality Parts)\n\nTurn End: Inflict ([Burst] Potency x [Burst] Count) Gluttony damage to all enemies. (for Abnormalities, all Parts) (counts up to 5 Rupture Count)
   PL: Na początku tury nakłada 3 Moc [Burst] i 3 Liczniki [Burst] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie).\n\nNa koniec tury wszyscy wrogowie (w przypadku Anomalii — wszystkie Partie) otrzymują obrażenia Obżarstwa równe (Moc Rozdarcia x Liczniki Rozdarcia) (liczy do 5 Liczników Rozdarcia).

734. [AI · name] 쾌감
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9060].name
   EN: Thrill
   PL: Ekscytacja

735. [AI · desc] 전투 시작 단계에서 [Sinking] 상태인 적에게 가하는 피해량 +12.5%, 대상에게 받는 피해량 -12.5%.\n\n우울 속성 공격 스킬을 보유한 아군은 효과가 강화되어, [Sinking] 상태인 적에게 가하는 피해량 +20%, 대상에게 받는 피해량 -20%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9061].desc
   EN: Deal +12.5% damage and take -12.5% damage against enemies that had [Sinking] at Combat Start.\n\nAllies with Gloom Affinity Attack Skills deal +20% damage and take -20% damage instead.
   PL: Na początku walki zadaje +12.5% obrażeń i otrzymuje -12.5% obrażeń od wrogów w stanie [Sinking].\n\nSojusznicy z Umiejętnościami ataku Posępności: zamiast tego zadają +20% i otrzymują -20% obrażeń od wrogów w stanie [Sinking].

736. [AI · name] 유골 부스러기
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9061].name
   EN: Skeletal Crumbs
   PL: Okruchy Kości

737. [AI · desc] 턴 종료 시, [Charge] 횟수와 특수 충전을 합하여 7 이상 보유한 아군이 다음 턴에 [Agility] 1 얻음.\n\n우울 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 다음 턴에 [Agility] 2, [ResultEnhancement] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9062].desc
   EN: Turn End: allies with 7+ ([Charge] Count + 'Unique Charge') gain 1 [Agility] next turn.\n\nIf the ally has Gloom Affinity Skills, gain 2 [Agility] and 1 [ResultEnhancement] next turn instead.
   PL: Koniec tury: sojusznicy z łącznie 7+ Liczników [Charge] i Szczególnego Ładowania zyskują 1 [Agility] na następną turę.\n\nSojusznicy z Umiejętnościami ataku Posępności: zamiast tego zyskują 2 [Agility] i 1 [ResultEnhancement] na następną turę.

738. [AI · name] 이력서
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9062].name
   EN: Curriculum Vitae
   PL: Życiorys

739. [AI · desc] 전투 시작 시, 무작위 아군 하나가 [Breath] 위력 3 얻음 (공격 스킬을 사용하여 [Breath] 횟수를 획득하는 인격을 우선으로 지정).\n\n우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [Breath] 위력 3 얻고 [Breath] 횟수 2 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9063].desc
   EN: Combat Start: a random ally gains 3 [Breath] Potency. (Prioritizes Identities with Attack Skills that gain [Breath] Counts)\n\nPrioritizes allies with Gloom Affinity Attack Skills; those allies gain 3 [Breath] Potency and +2 [Breath] Count.
   PL: Na początku walki 1 losowy sojusznik zyskuje 3 Moc [Breath] (pierwszeństwo mają Tożsamości z Umiejętnościami ataku zyskującymi Liczniki [Breath]).\n\nPierwszeństwo mają sojusznicy z Umiejętnościami ataku atrybutu Posępności; ci sojusznicy zyskują 3 Moc [Breath] i +2 Liczniki [Breath].

740. [AI · desc] 턴 시작 시, [Burst] 상태인 적(환상체일 경우, 부위)의 공격 레벨과 방어 레벨이 이번 턴 동안 2만큼 감소.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9064].desc
   EN: Turn Start: enemies(or Abnormality parts) with [Burst] have their 'Offense Level' and 'Defense Level' reduced by 2 for the turn.
   PL: Na początku tury wrogowie (w przypadku Anomalii — Partie) w stanie [Burst] tracą 2 Poziomu Ataku i Poziomu Obrony w tej turze.

741. [AI · name] 부서진 리볼버
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9064].name
   EN: Broken Revolver
   PL: Zepsuty Rewolwer

742. [AI · desc] 정신력 감소로 인하여 부정적 효과(사기저하, 패닉)를 얻은 적에게 입히는 피해량 35% 증가.\n\n[Sinking] 위력을 부여하거나 횟수를 증가시키는 스킬일 경우, 추가로 피해량 10% 증가 (특수 <noparse>침잠</noparse> 포함)\n\n정신력이 없는 적에게 [Sinking] 효과가 적용될 경우, 우울 속성 피해를 입히는 대신 이를 포함한 죄악 속성 중 가장 효과적인 속성 피해로 변경.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9065].desc
   EN: Deal +35% damage against enemies suffering negative effects (Low Morale, Panic) from SP loss.\n\nIf the Skill inflicts [Sinking] Potency or Count(including 'Unique Sinking'), deal +10% damage in addition to the above.\n\nWhen [Sinking]'s effect applies to enemies that are Non-SP Units, the Affinity of the damage inflicted changes to whatever is the most effective.
   PL: Zadaje +35% obrażeń wrogom dotkniętym negatywnymi efektami (Niskie Morale, Panika) spowodowanymi utratą Poczytalności.\n\nJeżeli Umiejętność nakłada Moc [Sinking] lub zwiększa Licznik [Sinking] (wliczając Szczególne <noparse>Zatonięcie</noparse>), zadaje dodatkowo +10% obrażeń.\n\nGdy efekt [Sinking] aplikuje się na wrogów bez Poczytalności, zamiast obrażeń Posępności zadaje obrażenia najbardziej efektywnego atrybutu z atrybutów Grzechów zawierających Posępność.

743. [AI · name] 미적 감각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9065].name
   EN: Artistic Sense
   PL: Wyczucie Sztuki

744. [AI · desc] 스테이지 첫 턴 시작 시, 모든 아군이 [Breath] 위력 4 얻고 [Breath] 횟수 4 증가.\n\n오만 완전 공명을 발동하였다면 전투 시작 시, 모든 아군이 [Breath] 위력 2 얻고 [Breath] 횟수 2 증가.\n- [중첩 발동 불가] 흉통 료슈 E.G.O의 패시브 「숨」 발동 시, 이 효과가 발동하지 않음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9066].desc
   EN: First Turn Start of an Encounter: all allies gain 4 [Breath] Potency and +4 [Breath] Count.\n\nWhen activating Pride Absolute Resonance, all allies gain 2 [Breath] Potency and +2 [Breath] Count at Combat Start.\n- [Cannot Stack] When Thoracalgia Ryōshū E.G.O Passive 「Breath」 activates, this effect does not activate
   PL: Na pierwszym początku tury spotkania wszyscy sojusznicy zyskują 4 Moc [Breath] i +4 Liczniki [Breath].\n\nPrzy wywołaniu Pełnego Rezonansu Pychy, na początku walki wszyscy sojusznicy zyskują 2 Moc [Breath] i +2 Liczniki [Breath].\n- [Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O 「Oddech」 Tożsamości Torakalgia Ryōshū

745. [AI · desc] 전투 중 스킬을 사용하여 피해를 입힐 때 적이 흐트러질 경우, 대상의 최대 체력 33%만큼 (환상체일 경우, 해당 부위) 고정 체력 피해를 입히고 다음 턴에 [Vulnerable] 2 부여 (전투 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9067].desc
   EN: Enemies Staggered by taking Skill damage also receive fixed damage by 33% of their Max HP (for Abnormalities, the Part's HP), and are inflicted with 2 [Vulnerable] next turn. (Once per Encounter)
   PL: Podczas walki, gdy wróg ulega Oszołomieniu od obrażeń Umiejętności, zadaje obrażenia stałe HP równe 33% Maks. HP celu (w przypadku Anomalii — danej Partii) i nakłada 2 [Vulnerable] na następną turę (1 raz na potyczkę).

746. [AI · name] 특별 계약
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9067].name
   EN: Special Contract
   PL: Szczególny Kontrakt

747. [AI · desc] 스테이지 시작 시, 오만 속성 E.G.O 자원 +5.\n\n적 사망 시, 오만 속성 E.G.O 자원 +2, 나머지 속성의 E.G.O 자원 중 무작위 2종 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9068].desc
   EN: Encounter Start: gain +5 Pride E.G.O resources.\n\nWhenever an enemy dies, gain +2 Pride E.G.O resources and +1 E.G.O resource for 2 other random Affinities.
   PL: Na początku spotkania zyskuje +5 zasobów E.G.O atrybutu Pychy.\n\nZa każdym razem, gdy ginie wróg, zyskuje +2 zasobów E.G.O atrybutu Pychy oraz +1 zasobów E.G.O 2 innych losowych atrybutów.

748. [AI · desc] 턴 시작 시, [Charge] 횟수와 특수 충전을 합하여 5 이상 보유한 아군이 [AttackDmgUp] 1 얻음.\n\n오만 속성 공격 스킬을 보유한 아군의 경우, 효과가 강화되어 [AttackDmgUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9069].desc
   EN: Turn Start: allies with 5+ ([Charge] Count + 'Unique Charge') gain 1 [AttackDmgUp].\n\nIf the ally has Pride Affinity Attack Skills, gain 2 [AttackDmgUp] instead.
   PL: Na początku tury sojusznicy z łącznie 5+ Liczników [Charge] i Szczególnego Ładowania zyskują 1 [AttackDmgUp].\n\nSojusznicy z Umiejętnościami Pychy: zamiast tego zyskują 2 [AttackDmgUp].

749. [AI · name] 손목 보호대
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9069].name
   EN: Wrist Guards
   PL: Ochraniacze Nadgarstków

750. [AI · desc] 아군이 치명타로 가하는 피해량이 1.2배에서 1.7배로 증가.\n\n치명타가 발생하여 [Breath] 횟수를 소모하였을 경우, 해당 인격이 다음 턴에 [AttackUp] 10 얻음 (인격 별로 턴 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9070].desc
   EN: Increase the allies' Critical Hit damage multiplier from x1.2 to x1.7.\n\nIf a Critical Hit consumed [Breath] Count, the ally gains 10 [AttackUp] next turn. (activates once per Identity, per turn)
   PL: Mnożnik obrażeń Krytyki sojuszników rośnie z 1.2 do 1.7.\n\nJeżeli Krytyka zużyła Liczniki [Breath], ta Tożsamość zyskuje 10 [AttackUp] na następną turę (uruchamia się 1 raz na turę na Tożsamość).

751. [AI · name] 명경지수
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9070].name
   EN: Clear Mirror, Calm Water
   PL: Czyste Lustro, Cicha Woda

752. [AI · desc] [Combustion] 상태인 적이 사망하였을 경우(환상체일 경우, 본체 사망 시), 남은 [Combustion] 위력 수치의 절반만큼을 다음 턴 시작 시 [Combustion] 위력 수치가 제일 적은 적 중 하나에게 부여.\n\n턴 시작 시 [Combustion] 상태인 적에게 이번 턴 동안 공격 레벨 감소 4 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9071].desc
   EN: When an enemy with [Combustion] is defeated (for Abnormalities, when the Core is defeated), inflict half of the [Combustion] Potency on the defeated enemy to an enemy with the least [Combustion] Potency at the next Turn Start.\n\nTurn Start: inflict 4 Offense Level Down to enemies with [Combustion] for the turn.
   PL: Gdy ginie wróg w stanie [Combustion] (w przypadku Anomalii — gdy ginie korpus), na początku następnej tury nakłada połowę pozostałej Mocy [Combustion] pokonanego wroga na wroga z najmniejszą Mocą [Combustion].\n\nNa początku tury nakłada wrogom w stanie [Combustion] Spadek Poziomu Ataku 4 w tej turze.

753. [AI · name] 그을린 원반
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9071].name
   EN: Charred Disk
   PL: Zwęglony Dysk

754. [AI · desc] 스테이지 시작 시, 모든 아군의 [Charge] 횟수 3 증가.\n\n질투 속성 공격 스킬을 보유하고 있는 아군이 전투에 둘 이상 참여한 경우, 효과가 강화되어 모든 아군의 [Charge] 횟수 5 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9072].desc
   EN: Encounter Start: all allies gain +3 [Charge] Count.\n\nIf two or more participating allies have Envy Affinity Attack Skills, all allies gain +5 [Charge] Count instead.
   PL: Na początku spotkania wszyscy sojusznicy zyskują +3 Liczniki [Charge].\n\nPrzy 2+ sojusznikach z Umiejętnościami ataku Zazdrości w potyczce, zamiast tego wszyscy zyskują +5 Liczniki [Charge].

755. [AI · desc] 스킬 효과로 [Breath] 위력을 획득할 때마다 대상이 [Breath] 위력 1, [Breath] 횟수 1 얻음.\n\n질투 속성 스킬을 사용할 경우, 효과가 강화되어 [Breath] 위력 2, [Breath] 횟수 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9073].desc
   EN: When gaining [Breath] Potency from Skill effects, gain 1 [Breath] Potency and +1 [Breath] Count.\n\nIf the Skill's Affinity was Envy, the ally gains 2 [Breath] Potency and +2 [Breath] Count instead.
   PL: Za każdym razem, gdy cel zyskuje Moc [Breath] efektem Umiejętności, zyskuje 1 Moc [Breath] i 1 Licznika [Breath].\n\nUmiejętność atrybutu Zazdrości: zamiast tego zyskuje 2 Moc [Breath] i 2 Liczniki [Breath].

756. [AI · name] 엔도르핀 키트
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9073].name
   EN: Endorphin Kit
   PL: Zestaw Endorfin

757. [AI · desc] 전투 시작 시, 정신력이 0 미만인 모든 적(환상체일 경우, 무작위 부위 하나)에게 [Sinking] 위력 2 부여.\n\n질투 속성 스킬을 사용할 때마다 다음 턴에 모든 적(환상체일 경우, 무작위 부위 하나)에게 [Sinking] 위력 1 나누어 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9074].desc
   EN: Combat Start: Inflict 2 [Sinking] Potency on all enemies with less than 0 SP. (for Abnormalities, one random part)\n\nFor each Envy Affinity Skill used, randomly inflict 1 [Sinking] Potency between all enemies next turn. (for Abnormalities, one random part)
   PL: Na początku walki nakłada 2 Moc [Sinking] wszystkich wrogów z Poczytalnością poniżej 0 (w przypadku Anomalii — losowa Partia).\n\nZa każdą używaną Umiejętność atrybutu Zazdrości, na następną turę losowo dzieli 1 Moc [Sinking] między wszystkich wrogów (w przypadku Anomalii — losowa Partia).

758. [AI · name] 머리 없는 초상화
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9074].name
   EN: Headless Portrait
   PL: Portret Bez Głowy

759. [AI · desc] [Charge] 횟수 최대치 +10.\n\n스테이지 시작 시, 모든 아군의 [Charge] 횟수 5 증가.\n\n턴 시작 시, 모든 아군의 [Charge] 횟수 2 증가.\n\n[1번 편성 전용 효과] 스테이지 시작시, [ChoSuperCharge] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9075].desc
   EN: Max [Charge] Count +10.\n\nEncounter Start: All allies gain +5 [Charge] Count.\n\nTurn Start: All allies gain +2 [Charge] Count.\n\n[#1 Deployed Identity Exclusive Effect] Encounter Start: gain 1 [ChoSuperCharge]
   PL: Maksymalne Liczniki [Charge] +10.\nNa początku spotkania wszyscy sojusznicy zyskują +5 Liczniki [Charge].\nNa początku tury wszyscy sojusznicy zyskują +2 Liczniki [Charge].\n[Efekt wyłącznie na Przydziale #1] Na początku spotkania zyskuje 1 [ChoSuperCharge]

760. [AI · name] 충전식 장갑
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9075].name
   EN: Charge-type Gloves
   PL: Rękawice Ładunkowe

761. [AI · desc] 턴 시작 시, 체력이 50% 이하인 아군 한 명의 체력을 최대 체력의 25%만큼 회복 (단, 사망 시에는 발동하지 않으며 전투 당 1회 발동).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9076].desc
   EN: Turn Start: one ally under 50% HP heals 25% of Max HP. (Once per Encounter; does not activate if the ally is dead)
   PL: Na początku tury 1 sojusznik z HP ≤ 50% odzyskuje 25% Maks. HP (nie uruchamia się na martwego sojusznika; 1 raz na potyczkę).

762. [AI · name] 휴대용 구급상자
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9076].name
   EN: First-aid Kit
   PL: Apteczka

763. [AI · desc] 턴 시작 시 흐트러짐 상태인 아군이 있을 경우, 최대 체력의 12.5%만큼 회복하고 이번 턴 동안 [Protection] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9077].desc
   EN: Turn Start: Staggered allies heal by 12.5% of Max HP and gain 3 [Protection] for this turn.
   PL: Na początku tury oszołomieni sojusznicy odzyskują 12.5% Maks. HP i zyskują 3 [Protection] w tej turze.

764. [AI · name] 진통제
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9077].name
   EN: Painkiller
   PL: Lek Przeciwbólowy

765. [AI · desc] 전투 승리 시, (사망한 적의 수 x 3)만큼 코스트 획득.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9078].desc
   EN: After winning a combat Encounter, gain 3 Cost for each enemy defeated.
   PL: Po wygranej potyczce zyskuje (liczba pokonanych wrogów x 3) Punktu.

766. [AI · name] 게걸스러운 망치
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9078].name
   EN: Voracious Hammer
   PL: Żarłoczny Młot

767. [AI · desc] 전투 승리 시 획득하는 코스트 20% 증가 (시작 버프, 다른 E.G.O 기프트의 영향을 받지 않음).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9079].desc
   EN: Gain +20% Cost after winning a combat Encounter. (Not affected by Starter Buffs or other E.G.O Gifts)
   PL: Punkty zdobywane po wygranej potyczce zwiększone o 20% (nie podlega wpływowi buffów startowych ani innych Darów E.G.O).

768. [AI · name] 황금색 항아리
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9079].name
   EN: Golden Urn
   PL: Złota Urna

769. [AI · desc] 층 보스 클리어 시, (80 + 해당 전투에 참여한 인격 수 x 5)만큼 코스트 추가로 획득 (전투 클리어 시 코스트 증가 효과는 적용되지 않음).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9080].desc
   EN: Upon clearing Floor Boss: gain (80 + # of Identities participating in the Encounter x 5) additional Cost (unaffected by effects that raise Cost after clearing an Encounter)
   PL: Po pokonaniu Bossa Piętra zyskuje dodatkowo (80 + liczba Tożsamości uczestniczących w potyczce x 5) Punktu (nie podlega wpływowi efektów zwiększających Punkty po pokonaniu potyczki).

770. [AI · name] 생존의 이정표
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9080].name
   EN: Milepost of Survival
   PL: Kamień Milowy Przetrwania

771. [AI · desc] 더하기 코인을 굴리는 스킬을 사용할 경우, 다음 턴 시작 시 해당 아군의 정신력이 최댓값으로 적용 (침식된 대상은 적용되지 않음).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9081].desc
   EN: After using a Plus Coin Skill, fully heal the ally's SP at the next Turn Start. (Unless corroded)
   PL: Po użyciu Umiejętności z monetą Plus Poczytalność ustawia się na maksimum na początku następnej tury (nie w Korozji).

772. [AI · desc] 획득 시, 편성 인격의 레벨 5 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9082].desc
   EN: Upon Acquisition: All Deployed Identities gain 5 Levels.
   PL: Przy zdobyciu: Poziom Tożsamości w Przydziale zwiększa się o 5.

773. [AI · name] 인연 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9082].name
   EN: Piece of Relationship
   PL: Fragment Więzi

774. [AI · desc] 모든 적(환상체일 경우, 모든 부위)의 물리 내성과 속성 내성이 취약으로 변경됨.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9083].desc
   EN: All type and Affinity resistances of enemies (for Abnormalities, all Parts) change to 'Fatal'.
   PL: Odporność na Typy Ataku i atrybuty wszystkich wrogów (w przypadku Anomalii — wszystkie Partie) zmienia się na Wrażliwość.

775. [AI · name] 달의 기억
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9083].name
   EN: Lunar Memory
   PL: Pamięć Księżyca

776. [AI · desc] 턴 시작 시, 속도가 제일 빠른 아군 중 하나를 지정하고 다음 턴에 대상에게 [Agility] 5 부여\n\n다음 턴 시작 시, 오래된 조각상 효과를 받는 아군을 제외한 나머지 아군 중 속도가 제일 빠른 아군 하나를 지정하여 기프트 효과를 다시 적용 (대상으로 지정할 다른 아군이 없을 경우, 효과 소멸)\n\n자신의 속도가 10 이상이면, 대상과의 (속도 차이/2)만큼 <noparse>공격 레벨 증가</noparse> (최대 5, 소수점 버림)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9084].desc
   EN: Turn Start: select one of the fastest allies and apply 5 [Agility] to them next turn.\n\nNext Turn Start: select one of the other fastest allies (allies without the Ancient Effigy effect) and re-apply the Gift effect to them. (effect expires if no other allies can be selected)\n\nAt 10+ Speed, the ally gains (Speed difference with the target / 2) Offense Level (max 5; rounded down)
   PL: Na początku tury wybiera jednego z najszybszych sojuszników i nakłada 5 [Agility] na następną turę\n\nNa początku następnej tury wybiera jednego z pozostałych najszybszych sojuszników (z wyjątkiem sojuszników pod wpływem efektu Prastarej Figury) i nakłada efekt daru ponownie (jeżeli nie ma innych sojuszników do wybrania, efekt wygasa)\n\nPrzy Szybkości 10 lub wyższej zyskuje <noparse>Wzrost Poziomu Ataku</noparse> równy (różnicy Szybkości z celem/2) (maks. 5, zaokrąglając w dół)

777. [AI · name] 오래된 조각상
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9084].name
   EN: Ancient Effigy
   PL: Prastara Figura

778. [AI · desc] 턴 시작 시, 무작위 아군 하나의 가하는 피해량이 10% 증가, 최대 체력의 49%만큼의 보호막 부여 (비밀 유지 서약서 효과 해제 전까지 유지)\n\n해당 아군이 스킬을 사용하여 적에게 적중 시 체력 피해를 줄 때마다 가하는 피해량이 10%씩 증가하여 최대 40%까지 증가\n\n대상이 체력 피해를 받을 경우 해당 기프트의 효과가 해제되고 다음 턴 시작 시, 다시 무작위 다른 아군 하나에게 기프트 효과를 다시 적용 (증가한 피해량 효과만큼 적용, 대상으로 지정할 다른 아군이 없을 경우, 효과 소멸)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9085].desc
   EN: Turn Start: A random ally deals +10% damage and gains Shield equal to 49% of max HP (effective until Non-disclosure Agreement effect expires)\n\nThe ally deals additional +10% damage every time it hits with a Skill and deals HP damage to an enemy (max +40% damage)\n\nIf the ally takes HP damage, the Gift's effect expires. At the next Turn Start, apply the same Gift effect to another random ally. (accumulated damage boost carries over; effect expires if no other allies can be selected)
   PL: Na początku tury 1 losowy sojusznik zadaje +10% obrażeń i zyskuje Tarczę równą 49% Maks. HP (utrzymywana do wygaśnięcia efektu Umowy o Zachowaniu Poufności)\n\nZa każde trafienie wroga Umiejętnością zadające obrażenia HP ten sojusznik zadaje dodatkowo +10% obrażeń, do maksymalnie +40%\n\nJeżeli ten sojusznik otrzyma obrażenia HP, efekt daru wygasa; na początku następnej tury dar nakłada ten sam efekt na innego losowego sojusznika (z zachowaniem zgromadzonego zwiększenia obrażeń; jeżeli nie ma innych sojuszników do wybrania, efekt wygasa)

779. [AI · name] 비밀 유지 서약서
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9085].name
   EN: Non-disclosure Agreement
   PL: Umowa o Zachowaniu Poufności

780. [AI · desc] 턴 종료 시, [Vibration] 위력을 10 이상 보유한 적(환상체일 경우, 해당 부위)에게 다음 턴에 [Binding] 2 부여. 대상이 [Vibration] 위력을 20 이상 보유한 경우, 효과가 강화되어 [Binding] 2, [Paralysis] 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9086].desc
   EN: Turn End: Inflict 2 [Binding] to enemies (for Abnormalities, their Parts) with 10+ [Vibration] Potency.\n\nIf the target has 20+ [Vibration] Potency, apply 2 [Binding] and 1 [Paralysis] instead.
   PL: Na koniec tury nakłada 2 [Binding] na następną turę wrogom (w przypadku Anomalii — ich Partie) z co najmniej 10 Mocą [Vibration]. Jeżeli cel ma 20+ Moc [Vibration], zamiast tego nakłada 2 [Binding] i 1 [Paralysis].

781. [AI · desc] [Combustion] 효과로 적을 처치하였다면 다음 턴 시작 시, [Combustion] 위력을 부여하는 스킬을 보유한 아군 인격 둘이 [AttackDmgUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9087].desc
   EN: After defeating an enemy with a [Combustion] effect, 2 allies with Skills that inflict [Combustion] Potency gains 1 [AttackDmgUp] at the next Turn Start.
   PL: Gdy efekt [Combustion] pokona wroga, na początku następnej tury 2 Tożsamości sojuszników z Umiejętnościami nakładającymi Moc [Combustion] zyskują 1 [AttackDmgUp].

782. [AI · name] 타오르는 지성
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9087].name
   EN: Burning Intellect
   PL: Płonący Intelekt

783. [AI · desc] 턴 시작 시, [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, 모든 적(환상체일 경우, 모든 부위)의 [Combustion] 횟수가 6 증가하고 [Combustion] 위력 15를 무작위로 나누어 부여. (웨이브 당 최대 1회)\n\n[Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 더하기 코인 스킬의 최종 위력 +1, 코인 위력 +1, [Combustion] 위력 부여 값 +1, [Combustion] 횟수 부여 값 +1.\n- 빼기 코인 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n[Combustion] 위력, 횟수, 특수 화상을 부여하는 스킬로 합 승리 시, (남은 코인 수 + 1)만큼 대상 적에게 [Combustion] 위력을 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9088].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Combustion] Potency, Count, or 'Unique Burn' (except E.G.O Skills; except Backup Units)\n\nTurn Start: Inflict +6 [Combustion] Count to all enemies and randomly inflict a total of 15 [Combustion] Potency between all enemies (or all Abnormality Parts; once per wave)\n\nPlus Coin Skills that inflict [Combustion] Potency, Count, or 'Unique Burn': Final Power +1, Coin Power +1, inflicted [Combustion] Potency +1, inflicted [Combustion] Count +1\n- Minus Coin Base Attack Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nWhen winning a Clash with a Skill that inflicts [Combustion] Potency, Count, or 'Unique Burn', inflict (# of remaining Coins + 1) [Combustion] Potency to the target enemy.
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie, uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nNa początku tury zwiększa Liczniki [Combustion] wszystkich wrogów o 6 i losowo dzieli 15 Moc [Combustion] między wszystkich wrogów (w przypadku Anomalii — wszystkie Partie) (do 1 raz na falę).\n\nUmiejętności z monetą Plus nakładające Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie: Moc Końcowa +1, Moc Monet +1, nakładana Moc [Combustion] +1, nakładany Licznik [Combustion] +1.\n- Umiejętności podstawowe z monetą Minus: zamiast Moc Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)\n\nPrzy wygranej Starciu Umiejętnością nakładającą Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie, nakłada (liczba pozostałych monet + 1) Moc [Combustion] na wroga.

784. [AI · name] 진혼
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9088].name
   EN: Soothe the Dead
   PL: Uspokojenie Zmarłych

785. [AI · desc] 스킬을 사용하여 적에게 적중 시 12 이상의 체력 피해를 입혔다면, 대상에게 [Laceration] 위력 2 부여.\n\n참격 스킬을 사용할 경우, 효과가 강화되어 [Laceration] 위력 4 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9089].desc
   EN: When hitting and dealing 12+ HP damage to an enemy with a Skill, inflict 2 [Laceration] Potency.\n\nWhen using a Slash Skill, inflict 4 [Laceration] Potency instead.
   PL: Przy zadaniu co najmniej 12 obrażeń HP trafieniu wroga Umiejętnością, nakłada 2 Moc [Laceration] na cel.\n\nUmiejętność Cięcia: zamiast tego nakłada 4 Moc [Laceration].

786. [AI · name] 녹슨 입마개
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9089].name
   EN: Rusted Muzzle
   PL: Zardzewiały Kaganiec

787. [AI · desc] 턴 시작 시, [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n아군이 스킬 효과로 적에게 부여하는 [Laceration] 위력과 [Laceration] 횟수가 2배로 적용.\n\n턴 시작 시 편성 순서가 제일 빠른 인격의 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 더하기 코인 스킬의 코인 위력 +2, 피해량 +100%.\n- 빼기 코인 스킬일 경우, 코인 위력 대신 기본 위력 +(8/코인 수) (최소 1, 소수점 버림)\n해당 캐릭터가 공격하거나, 합을 진행한 적이 사망했으면, 사망한 적의 남은 [Laceration] 위력을 모든 적에게 무작위로 나눠서 부여. (집중 전투인 경우, 부위로 판정)\n\n[Laceration] 위력, 횟수 또는 특수 출혈을 부여하는 더하기 코인 스킬의 코인 위력 +1, 피해량 +30%\n- 빼기 코인 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9090].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Laceration] Potency, Count, or 'Unique Bleed'. (except E.G.O Skills; except Backup Units)\n\nAllies inflict double the amount of [Laceration] Potency and Count with Skill effects against enemies.\n\nThe ally with the earliest Deployment order: Plus Coin Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed': Coin Power +2 and deal +100% damage.\n- Minus Coin Skills: Instead of gaining Coin Power, gain Base Power +(8 / # of Coins) (min 1; rounded down)\nIf the enemy attacked by or Clashed with the said ally dies, inflict the defeated enemy's remaining [Laceration] Potency randomly between all enemies. (for Focused Encounters, Parts)\n\nPlus Coin Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed': Coin Power +1, deal +30% damage\n- Minus Coin Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie, uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nMoc [Laceration] i Licznik [Laceration] nakładane na wrogów efektami Umiejętności przez sojuszników działają 2 razy mocniej.\n\nNa początku tury Umiejętności z monetą Plus Tożsamości pierwszej w kolejności Przydziału, nakładające Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie: Moc Monet +2, obrażenia +100%.\n- Umiejętności z monetą Minus: zamiast Moc Monet zyskują Moc Bazową +(8/liczba monet) (min. 1, zaokrąglając w dół)\nJeżeli wróg zaatakowany przez lub prowadzący Starcie z tą Tożsamością ginie, losowo dzieli pozostałą Moc [Laceration] pokonanego wroga między wszystkich wrogów (w potyczkach skupionych — wg Partii).\n\nUmiejętności z monetą Plus nakładające Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie: Moc Monet +1, obrażenia +30%\n- Umiejętności z monetą Minus: zamiast Moc Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)

788. [AI · name] 피안개
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9090].name
   EN: Bloody Mist
   PL: Krwawa Mgła

789. [AI · desc] [VibrationExplosion]이 적용된 적에게 이번 턴에 [Vulnerable] 1 부여  (공격 스킬을 사용하여 진동 폭발 부여 시, 스킬 당 최대 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9091].desc
   EN: Inflict 1 [Vulnerable] this turn to enemies affected by [VibrationExplosion]. (Activates once per Attack Skill that triggers [VibrationExplosion])
   PL: Nakłała 1 [Vulnerable] w tej turze wrogom pod wpływem [VibrationExplosion] (uruchamia się do 1 razu na Umiejętność ataku wywołującą Wybuch Wstrząsu).

790. [AI · name] 진실의 종
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9091].name
   EN: Bell of Truth
   PL: Dzwon Prawdy

791. [AI · desc] 턴 시작 시, [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, 적 전체(환상체일 경우, 모든 부위)에게 [Vibration] 위력 5, [Vibration] 횟수 5 부여. (웨이브 당 최대 1회)\n\n[VibrationExplosion]이 적용된 적에게 이번 턴과 다음 턴에 [Vibration] 위력 5, [Vulnerable] 2 부여 (공격 스킬을 사용하여 [VibrationExplosion] 부여 시, 스킬 당 최대 1회).\n\n이번 턴에 대상에게 [VibrationExplosion]을 3회 부여하였을 경우, 다음 턴 시작 시 대상을 흐트러뜨리고 현재 체력 기준 66%, 33%에 새로운 흐트러짐 구간 추가 (전투 당 1회 발동).\n\n[Switch_Vibration], [FusionVibration] 시 [Vulnerable] 1 부여 (턴 당 최대 3회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9092].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nInflict 5 [Vibration] and +5 [Vibration] Count to all enemies. (or all Abnormality parts; once per wave)\n\nApply 5 [Vibration] Potency and 2 [Vulnerable] this turn and next turn to enemies affected by [VibrationExplosion]. (activates once per Attack Skill that triggers [VibrationExplosion])\n\nAfter triggering 3 [VibrationExplosion] to a target this turn, Stagger the target at the next Turn Start and add a new Stagger Threshold at 66% and 33% marks of the target's current HP. (once per Encounter)\n\nWhen triggering [Switch_Vibration] or [FusionVibration], inflict 1 [Vulnerable] (3 times per turn)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub Szczególny Wstrząs, uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nNa początku tury nakłada 5 Moc [Vibration] i 5 Liczniki [Vibration] wszystkim wrogom (w przypadku Anomalii — wszystkie Partie) (do 1 raz na falę).\n\nNakłada 5 Moc [Vibration] i 2 [Vulnerable] w tej i następnej turze wrogom pod wpływem [VibrationExplosion] (uruchamia się do 1 razu na Umiejętność ataku wywołującą [VibrationExplosion]).\n\nPo wywołaniu 3 [VibrationExplosion] na celu w tej turze, oszołomiona go na początku następnej tury i dodaje nowy Próg Oszołomienia przy 66% i 33% bieżącego HP celu (uruchamia się 1 raz na potyczkę).\n\nPrzy [Switch_Vibration] lub [FusionVibration] nakłada 1 [Vulnerable] (do 3 razy na turę)

792. [AI · name] 연성진동
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9092].name
   EN: Coupled Oscillation
   PL: Sprzężone Oscylacje

793. [AI · desc] 턴 종료 시 [Burst] 상태인 적의 수(환상체일 경우, 모든 부위)+1만큼, 다음 턴에 무작위 아군 하나에게 [AttackDmgUp] 1, [Agility] 1 효과 중 하나를 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9093].desc
   EN: Turn End: If there are enemies or Abnormality parts with [Burst], apply 1 [AttackDmgUp] or 1 [Agility] to a random ally next turn. Repeat (# of enemies(or # of Abnormality Parts) with [Burst] + 1) times.
   PL: Na koniec tury, tyle razy ile (liczba wrogów (w przypadku Anomalii — wszystkie Partie) w stanie [Burst] + 1), nakłada 1 [AttackDmgUp] albo 1 [Agility] na losowego sojusznika na następną turę.

794. [AI · name] 형광색 램프
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9093].name
   EN: Fluorescent Lamp
   PL: Lampa Fluorescencyjna

795. [AI · desc] 턴 시작 시, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n스킬을 사용하여 적에게 적중 시, 대상에게 [Burst] 위력 5 부여\n- [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬이면, 추가로 [Burst] 위력 3 부여, [Burst] 횟수 1 증가 (스킬당 1회)\n\n전투 중 적의 [Burst] 횟수가 1 아래로 떨어질 때, [Burst] 횟수 대신 [Burst] 위력 10을 소모 ([Burst] 위력이 10 미만이 될 경우, 효과 종료)\n\n대상의 [Burst] 횟수가 3 미만이면, [Burst] 횟수를 부여할 때 부여량 +1 (전투 당 3회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9094].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Burst] Potency or Count. (except E.G.O Skills; except Backup Units)\n\nWhen hitting an enemy with a Skill, inflict 5 [Burst] Potency\n- Skills that inflict [Burst] Potency or Count: Inflict an additional 3 [Burst] Potency and +1 [Burst] Count (once per Skill)\n\nWhen [Burst] Count on an enemy drops below 1, consume 10 [Burst] Potency instead of [Burst] Count. (This effect ends when [Burst] Potency drops below 10)\n\nIf the target has less than 3 [Burst] Count, inflict +1 more Count when inflicting [Burst] Count. (3 times per Encounter)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Burst] lub Licznik [Burst], uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nPrzy trafieniu wroga Umiejętnością, nakłada 5 Moc [Burst] na cel\n- Umiejętności ataku nakładające Moc [Burst] lub Licznik [Burst]: nakłada dodatkowo 3 Moc [Burst] i +1 Licznika [Burst] (1 raz na Umiejętność)\n\nGdy Liczniki [Burst] wroga spadną poniżej 1, zużywa zamiast nich 10 Moc [Burst] (efekt kończy się, gdy Moc [Burst] spadnie poniżej 10)\n\nJeżeli cel ma mniej niż 3 Liczniki [Burst], przy nakładaniu Liczników [Burst] nakłada +1 więcej (3 razy na potyczkę)

796. [AI · name] 황홀경
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9094].name
   EN: Enrapturing Trance
   PL: Ekstaza

797. [AI · desc] 웨이브 첫 턴 시작 시, 모든 적(환상체일 경우, 모든 부위)에게 [Sinking] 횟수 (5+등장한 적의 수x3)만큼 무작위로 나누어 부여 (환상체일 경우, 적 숫자는 본체 하나로 계산).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9095].desc
   EN: First Turn Start of a wave: randomly inflict (5 + (# of enemies x 3)) [Sinking] Count between all enemies (or all Abnormality parts).\n(For Abnormalities, only the Core counts as an enemy)
   PL: Na pierwszym początku tury fali losowo dzieli (5+liczba wrogów x 3) Liczniki [Sinking] między wszystkich wrogów (w przypadku Anomalii — wszystkie Partie) (liczba wrogów: korpus Anomalii jako 1).

798. [AI · name] 고장난 나침반
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9095].name
   EN: Broken Compass
   PL: Zepsuty Kompas

799. [AI · desc] 턴 시작 시, [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n스킬을 사용하여 적에게 적중 시, 대상에게 [Sinking] 위력 5 부여.\n\n턴 시작 시, 모든 적 또는 부위가 각자 직전 턴에 피격을 받아 소모한 [Sinking] 횟수의 절반만큼 [Sinking] 횟수를 다시 얻음.\n\n기본 공격 스킬 적중시, (대상의 [Sinking] 위력/10)만큼 우울 속성 피해 (최소 피해 1)\n\n공격 스킬 적중 시, 대상의 0 미만의 정신력 1 당 스킬 피해량 +1%.\n- 대상이 패닉 상태면, 대신 스킬 피해량 +50%\n- 정신력이 없는 대상이면, 대상이 보유한 [Sinking] 위력 2 당 스킬 피해량 +1%. 침잠 위력이 90 이상이면, 대신 스킬 피해량 +50%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9096].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Sinking] Potency, Count, or 'Unique Sinking'. (except E.G.O Skills; except Backup Units)\n\nOn Hit against an enemy with a Skill: inflict 5 [Sinking] Potency.\n\nTurn Start: enemies or Parts with [Sinking] regain ([Sinking] Count each enemy lost On Hit last turn / 2) [Sinking] Count.\n\nOn Hit with a Base Attack Skill: deal ([Sinking] Potency on target / 10) Gloom damage (min 1 damage)\n\nOn Hit with an Attack Skill: if the target's SP is below 0, Skill deals more damage the further the target's SP is from 0 (+1% damage per SP)\n- If the target is Panicked, deal +50% damage instead\n- For targets that are Non-SP Units: Deal +1% damage for every 2 [Sinking] Potency on target. If target has 90+ [Sinking] Potency, deal +50% damage instead
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie, uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nPrzy trafieniu wroga Umiejętnością, nakłada 5 Moc [Sinking] na cel.\n\nNa początku tury wszyscy wrogowie lub Partie w stanie [Sinking] odzyskują połowę Liczników [Sinking] zużytych przez trafienie w poprzedniej turze.\n\nPrzy trafieniu Umiejętnością podstawową, zadaje obrażenia Posępności równe (Moc [Sinking] celu/10) (min. 1 obrażeń)\n\nPrzy trafieniu Umiejętnością ataku, jeżeli Poczytalność celu jest poniżej 0, Umiejętność zadaje więcej obrażeń im dalej Poczytalność celu od 0 (+1% obrażeń za każdy punkt Poczytalności).\n- Jeżeli cel jest w Panice, zamiast tego zadaje +50% obrażeń\n- Dla celów bez Poczytalności: zadaje +1% obrażeń za każde 2 Moc [Sinking] celu. Jeżeli cel ma 90+ Moc [Sinking], zamiast tego zadaje +50% obrażeń

800. [AI · name] 검은 악보
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9096].name
   EN: Black Sheet Music
   PL: Czarny Zapis Nutowy

801. [AI · desc] 턴 시작 시, [Breath] 위력을 보유하지 않은 무작위 아군 하나에게 [Breath] 위력 2 부여.\n\n모든 아군이 [Breath] 상태일 경우, 효과가 변경되어 모든 아군에게 [Breath] 횟수 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9097].desc
   EN: Turn Start: apply 2 [Breath] Potency to 1 random ally without [Breath].\n\nWhen all allies have [Breath] Potency, apply 1 [Breath] Count to all allies instead.
   PL: Na początku tury nakłada 2 Moc [Breath] na 1 losowego sojusznika bez Mocy [Breath].\n\nGdy wszyscy sojusznicy są w stanie [Breath], zamiast tego nakłada 1 Licznika [Breath] wszystkim sojusznikom.

802. [AI · name] 장식된 편자
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9097].name
   EN: Ornamental Horseshoe
   PL: Ozdobna Podkowa

803. [AI · desc] 턴 시작 시, [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n전투 시작 단계에서 [Breath] 상태인 무작위 아군이 스킬을 사용하여 적에게 치명타 피해를 입힐 경우, 다음 턴 시작 시 모든 아군이 [Breath] 위력 7 얻고 [Breath] 횟수 7 증가 (턴 당 1회 발동).\n\n스킬을 사용(E.G.O 스킬 제외)하여 [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 인격이 사용하는 스킬 3의 최종 위력 +3, 더하기 코인 위력 +(12/코인 수), 피해량 +(50/코인 수)%.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 최종 위력 +(12/코인수) (최소 1, 소수점 버림)\n\n전투 시작 시, 무작위 아군 하나가 [Breath] 위력 3 얻음 (공격 스킬을 사용하여 [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 인격을 우선으로 지정). 우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [Breath] 위력 3 얻고 [Breath] 횟수 2 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply or gain [Breath] Potency or Count. (except E.G.O Skills; except Backup Units)\n\nCombat Start: If a random ally with [Breath] Critical Hits on an enemy with a Skill, all allies gain 7 [Breath] Potency and +7 [Breath] Count at the next Turn Start. (Once per turn)\n\nSkill 3 of Identities with Skills that apply or gain [Breath] Potency or Count(not counting E.G.O Skills): Final Power +3, Plus Coin Power +(12 / # of Coins), damage dealt +(50 / # of Coins)%.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Final Power +(12 / # of Coins) (min 1; rounded down)\n\nCombat Start: a random ally gains 3 [Breath] Potency. (prioritizes Identities that apply or gain [Breath] Potency or Count with their Attack Skills) Prioritizes allies with Gloom Affinity Attack Skills; they gain 3 [Breath] Potency and +2 [Breath] Count.
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające lub zyskujące Moc [Breath] lub Licznik [Breath], uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nPodczas fazy walki, gdy losowy sojusznik w stanie [Breath] zada wrogowi Krytykę Umiejętnością, na początku następnej tury wszyscy sojusznicy zyskują 7 Moc [Breath] i 7 Liczniki [Breath] (uruchamia się 1 raz na turę).\n\nUmiejętność 3 Tożsamości z Umiejętnościami nakładającymi lub zyskującymi Moc [Breath] lub Licznik [Breath] (poza Umiejętnościami E.G.O): Moc Końcowa +3, Moc Monety Plus +(12/liczba monet), obrażenia +(50/liczba monet)%.\n- Umiejętności z monetą Minus: zamiast Mocy Monety Plus zyskują Moc Końcową +(12/liczba monet) (min. 1, zaokrąglając w dół)\n\nNa początku walki 1 losowy sojusznik zyskuje 3 Moc [Breath] (pierwszeństwo mają Tożsamości z Umiejętnościami ataku nakładającymi lub zyskującymi Moc [Breath] lub Licznik [Breath]). Pierwszeństwo mają sojusznicy z Umiejętnościami ataku atrybutu Posępności; ci sojusznicy zyskują 3 Moc [Breath] i 2 Liczniki [Breath].

804. [AI · name] 복주머니
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].name
   EN: Lucky Pouch
   PL: Sakiewka Szczęścia

805. [AI · desc] 웨이브 첫 턴 시작 시, 모든 아군이 [ChargeForceField] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9099].desc
   EN: First Turn Start of a wave: all allies gain 3 [ChargeForceField].
   PL: Na pierwszym początku tury fali wszyscy sojusznicy zyskują 3 [ChargeForceField].

806. [AI · name] 물리 간섭 보호장
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9099].name
   EN: Material Interference Force Field
   PL: Pole Siłowe Interferencji Materii

807. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, 모든 아군이 [ChargeForceField] 7 얻음. (웨이브 당 최대 1회)\n\n턴 시작 시, 아군이 ([Charge] 횟수/5+1)만큼 [AttackDmgUp]를 얻음. (최대 9. 올림하여 처리. 특수 충전을 포함)\n\n각 인격마다 (이번 전투 동안 공격 스킬을 사용하여 누적 소모한 [Charge] 횟수/4)만큼 턴 시작 시, 공격 레벨 증가 얻음. ([Charge] 횟수 40 소모 시, 효과 최대)\n\n각 인격마다 [Charge] 횟수를 10 소모할 때마다 [Charge] 1 얻음. (전투당 인격별로 5회, 위력 고정인 특수 충전 제외)\n\n턴 시작시, 모든 아군이 자신의 [Charge] 위력 2 당 [Enhancement] 1 얻음 (최대 3)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: all allies gain 7 [ChargeForceField]. (once per wave)\n\nTurn Start: all allies gain (([Charge] Count)/5 +1) [AttackDmgUp]. (max 9, rounded up; including 'Unique Charge')\n\nEach Identity gains (total [Charge] Count consumed by using Attack Skills during this Encounter / 4) Offense Level Up at Turn Start. (maxes out after consuming 40 [Charge] Count)\n\nEach Identity gains 1 [Charge] every time they consume 10 [Charge] Count. (5 times per Identity per Encounter; does not interact with 'Unique Charge' with fixed Potency)\n\nTurn Start: all allies gain 1 [Enhancement] for every 2 [Charge] Potency on their respective selves (max 3)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub Szczególne Ładowanie, uruchamia się na czas tej potyczki (z pominięciem Umiejętności E.G.O i jednostek w rezerwie).\n\nNa początku tury wszyscy sojusznicy zyskują 7 [ChargeForceField] (do 1 raz na falę).\n\nNa początku tury sojusznicy zyskują ((Liczniki [Charge])/5+1) [AttackDmgUp] (maks. 9, zaokrąglając w górę; wliczając Szczególne Ładowanie).\n\nKażda Tożsamość na początku tury zyskuje Wzrost Poziomu Ataku równy (łącznie zużyte Liczniki [Charge] przez Umiejętności ataku podczas tej potyczki/4) (efekt osiąga maksimum po zużyciu 40 Liczników [Charge]).\n\nKażda Tożsamość zyskuje 1 [Charge] za każde zużyte 10 Liczników [Charge] (5 razy na potyczkę na Tożsamość; bez Szczególnego Ładowania z ustaloną Mocą).\n\nNa początku tury wszyscy sojusznicy zyskują 1 [Enhancement] za każde 2 Moc [Charge] (maks. 3)

808. [AI · name] 제 1종 영구기관
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].name
   EN: T-1 Perpetual Motion Machine
   PL: Silnik Wieczny Typu T-1

809. [AI · desc] [Combustion] 위력, [Combustion] 횟수, 특수 화상을 부여하는 스킬을 사용하여 합 승리 시, (남은 코인 수/2)만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9101].desc
   EN: When winning a Clash with a Skill that inflicts [Combustion] Potency, Count, or 'Unique Burn', inflict (# of remaining Coins/2) [Combustion] Potency on the target.
   PL: Przy wygranej Starciu Umiejętnością nakładającą Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie, nakłada (pozostałe monety/2) Moc [Combustion] na wroga.

810. [AI · name] 융해된 파라핀
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9101].name
   EN: Melted Paraffin
   PL: Roztopiony Parafin

811. [AI · desc] 아군이 대상보다 정신력이 30 이상 높을 경우, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬로 입히는 피해량 +7.5% (정신력이 없는 적의 경우에는 0으로 계산)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9102].desc
   EN: If the ally has 30 or more SP than the target, deal +7.5% damage with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'. (for enemies that are Non-SP Units, their 'SP' counts as 0)
   PL: Jeżeli sojusznik ma Poczytalność o 30 lub więcej wyższą niż cel, zadaje +7.5% obrażeń Umiejętnościami nakładającymi Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie (Poczytalność wrogów bez niej liczona jako 0)

812. [AI · name] 편광
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9102].name
   EN: Polarization
   PL: Polaryzacja

813. [AI · desc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음. (스킬 당 1회, 턴 당 최대 2회)\n\n[Agility]을 이미 보유한 경우, 효과가 강화되어 [Agility] 1, [AttackUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9103].desc
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn. (once per Skill, 2 times per turn)\n\nIf the affected unit already has [Agility], gain 1 [Agility] and 2 [AttackUp] instead.
   PL: Przy nakładaniu Moc [Combustion], Licznika [Combustion] lub Szczególnego Podpalenia Umiejętnością wrogowi w stanie [Combustion] lub 'Szczególnego Podpalenia', zyskuje 1 [Agility] na następną turę (1 raz na Umiejętność, do 2 razy na turę).\n\nJeżeli jednostka ma już [Agility], efekt jest wzmocniony i zamiast tego zyskuje 1 [Agility] i 2 [AttackUp].

814. [AI · name] 울화통
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9103].name
   EN: Pain of Stifled Rage
   PL: Przytłumiona Wściekłość

815. [AI · desc] 분노 공명이 3 이상이면 [Combustion] 위력, 횟수 또는 특수 화상을 부여하는 스킬의 합 위력 +1\n- 분노 완전 공명 3 이상이거나 분노 공명이 6 이상이면, 대신 합 위력 +2\n\n[편성 1번, 2번 인격 전용 효과]\n\n아군이 적을 공격할 때 대상의 남은 체력이 최대 체력의 (보유한 [Combustion] 위력)% 이하일 경우 (환상체일 경우, 본체 체력으로 계산), [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬로 입히는 피해량 +50%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9104].desc
   EN: At 3+ Wrath Reson., Skills that inflict [Combustion] Potency, Count, or Unique 'Burn' gain Clash Power +1\n- At 3+ Wrath A-Reson., or at 6+ Wrath Reson., gain +2 Clash Power instead\n\n[Effect applies only to #1, #2 Deployed Identities]\n\nWhen an ally attacks an enemy, if the target has ([Combustion] Potency on self)% or less HP(for Abnormalities, Core HP), deal +50% damage with Attack Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'.
   PL: Przy Rezonansie Gniewu 3 lub wyższym Umiejętności nakładające Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie zyskują Moc Starcia +1\n- Przy Pełnym Rezonansie Gniewu 3 lub wyższym albo Rezonansie Gniewu 6 lub wyższym, zamiast tego Moc Starcia +2\n\n[Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nGdy sojusznik atakuje wroga, jeżeli pozostałe HP celu wynosi (posiadana Moc [Combustion])% Maks. HP lub mniej (w przypadku Anomalii — HP korpusu), zadaje +50% obrażeń Umiejętnościami ataku nakładającymi [Combustion]

816. [AI · name] 불빛꽃
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9104].name
   EN: Ardent Flower
   PL: Płonący Kwiat

817. [AI · desc] [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (분노 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n분노 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Combustion] 횟수를 추가로 부여(E.G.O 등급에 비례하며 ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(공격 가중치/공격 대상 수x20)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9105].desc
   EN: Activates when using E.G.O Skills that apply [Combustion] Potency, Count, or 'Unique Burn'.\n\nGain Final Power equal to (Wrath E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nWrath E.G.O Skills: Inflict additional [Combustion] Count based on E.G.O grades Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on) and deal +(Atk Weight/# of attack targets x 20)% damage.
   PL: Uruchamia się przy użyciu Umiejętności E.G.O nakładających Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie.\n\nZyskuje Moc Końcową równą zużytym (zasoby E.G.O Gniewu + suma pozostałych zasobów E.G.O/3) i zadaje +50% obrażeń.\n\nUmiejętności E.G.O atrybutu Gniewu: efekt jest wzmocniony i przed atakiem nakłada dodatkowe Liczniki [Combustion] (zależnie od rangi E.G.O: ZAYIN 2, każda wyższa ranga +1) i zadaje +(Waga ataku/liczba celów x 20)% obrażeń

818. [AI · name] 업화 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9105].name
   EN: Fragment of Hellfire
   PL: Odłamek Piekielnego Ognia

819. [AI · desc] 전투 시작 시 모든 적(환상체일 경우, 모든 부위)이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9106].desc
   EN: Combat Start: if all enemies (or all Abnormality parts) have [Laceration], all allies gain 1 [Agility] next turn.
   PL: Na początku walki jeżeli wszyscy wrogowie (lub Partie Anomalii) są w stanie [Laceration], sojusznicy zyskują 1 [Agility] na następną turę.

820. [AI · name] 억류된 찬송
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9106].name
   EN: Arrested Hymn
   PL: Zatrzymany Hymn

821. [AI · desc] 속도가 제일 빠른 아군이 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +12.5%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9107].desc
   EN: When the ally with the fastest Speed deals damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal +12.5% damage.
   PL: Gdy sojusznik z największą Szybkością zada wrogowi obrażenia Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie, zadaje +12.5% obrażeń.

822. [AI · name] 옭아맨 타래
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9107].name
   EN: Tangled Bundle
   PL: Spowity Klębek

823. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n[Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬 사용 시, 메인 공격 대상의 [Laceration] 횟수가 7 이상이면 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9108].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nWhen using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', and if the main target has 7+ [Laceration] Count, deal +10% damage
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nPrzy użyciu Umiejętności nakładającej Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie, jeżeli główny cel ma co najmniej 7 Liczników [Laceration], zadaje +10% obrażeń

824. [AI · name] 경외심
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9108].name
   EN: Awe
   PL: Groza

825. [AI · desc] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 합 승리 시 발동\n\n(남은 코인 수/2)만큼 대상에게 [Laceration] 횟수를 부여하고 다음 턴에 그 수치만큼 [AttackUp] 얻음\n\n코인 수가 2 이하인 스킬의 경우, 효과가 강화되어 그 수치가 (남은 코인 수+3)로 적용됨
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9109].desc
   EN: Activates upon Clash Win using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed'\n\nInflict +(# of remaining Coins/2) [Laceration] Count to the target, and gain [AttackUp] equal to that value next turn\n\nFor Skills with 2- Coins, use (# of remaining Coins+3) to calculate instead
   PL: Uruchamia się przy wygranej Starciu Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie.\n\nNakłała (pozostałe monety/2) Liczniki [Laceration] na cel i zyskuje tyle samo [AttackUp] na następną turę.\n\nUmiejętności z maksymalnie 2 monetami: efekt jest wzmocniony i wartość wynosi (pozostałe monety+3)

826. [AI · name] 안식처
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9109].name
   EN: Respite
   PL: Azyl

827. [AI · desc] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (색욕 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n색욕 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Laceration] 횟수를 추가로 부여(E.G.O 등급에 비례하며 ZAYIN의 경우 2, 등급이 오를수록 +1)하고 대상이 보유한 [Laceration] 위력만큼 색욕 피해 추가로 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9110].desc
   EN: Activates when using E.G.O Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed'.\n\nGain Final Power equal to (Lust E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nLust E.G.O Skills: Inflict additional [Laceration] Count based on E.G.O grades Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on) and deal additional Lust damage equal to [Laceration] Potency on target
   PL: Uruchamia się przy użyciu Umiejętności E.G.O nakładających Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie.\n\nZyskuje Moc Końcową równą zużytym (zasoby E.G.O Żądzy + suma pozostałych zasobów E.G.O/3) i zadaje +50% obrażeń.\n\nUmiejętności E.G.O atrybutu Żądzy: efekt jest wzmocniony i przed atakiem nakłada dodatkowe Liczniki [Laceration] (zależnie od rangi E.G.O: ZAYIN 2, każda wyższa ranga +1) i zadaje dodatkowo obrażenia Żądzy równe posiadanej Mocy [Laceration] celu

828. [AI · name] 매혹 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9110].name
   EN: Fragment of Allurement
   PL: Odłamek Uwodzenia

829. [AI · desc] [Vibration] 위력을 보유한 적이 사망할 경우, 대상이 보유한 ([Vibration] 위력과 [Vibration] 횟수의 합x0.5)만큼 다음 턴에 무작위 적 하나(환상체일 경우, 무작위 부위 하나)에게 나태 피해를 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9111].desc
   EN: If a target with [Vibration] Potency is defeated, inflict 0.5([Vibration] Potency + Count on target) Sloth damage to a random enemy(or a random Abnormality part) next turn
   PL: Gdy ginie wróg z Mocą [Vibration], zadaje na następną turę obrażenia Lenistwa równe (suma Mocy [Vibration] i Liczników [Vibration] celu x 0.5) losowemu wrogowi (w przypadku Anomalii — losowa Partia)

830. [AI · name] 생체 맹독 바이알
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9111].name
   EN: Bio-venom Vial
   PL: Fiolka Biojadu

831. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)을 사용하여 합 승리 시, (남은 코인 수/2)만큼 대상 적에게 [Vibration] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9112].desc
   EN: When winning a Clash with a Skill that applies(including on self) [Vibration] Potency or Count, inflict (# of remaining Coins/2) [Vibration] Potency on the target.
   PL: Przy wygranej Starciu Umiejętnością nakładającą Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika), nakłada (pozostałe monety/2) Moc [Vibration] na wroga.

832. [AI · name] 극독성 외피
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9112].name
   EN: Venomous Skin
   PL: Trująca Skóra

833. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)의 공격 레벨 +2\n\n메인 공격 대상이 [Vibration] 상태이고 흐트러진 경우, 스킬로 가하는 피해량 +(흐트러짐 단계x7.5)%\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬로 적을 공격할 경우, 효과가 강화되어 피해량 +(흐트러짐 단계x15)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nSkills that apply(including on self) [Vibration] Potency or Count gain 'Offense Level' +2\n\nIf the main target has [Vibration] and is Staggered, deal +(Stagger Level x 7.5)% damage with the Skill\n\nWhen attacking an enemy with a Skill that applies [Vibration] Potency or Count, deal +(Stagger Level x 15)% damage with the Skill instead
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nUmiejętności nakładające Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika) zyskują Poziom Ataku +2\n\nJeżeli główny cel jest w stanie [Vibration] i Oszołomiony, Umiejętność zadaje +(poziom Oszołomienia x 7.5)% obrażeń\n\nPrzy atakowaniu wroga Umiejętnością nakładającą Moc [Vibration] lub Licznik [Vibration], zamiast tego zadaje +(poziom Oszołomienia x 15)% obrażeń

834. [AI · name] 시큼한 주향
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].name
   EN: Sour Liquor Aroma
   PL: Kwaśny Zapach Alkoholu

835. [AI · desc] 아군이 [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 공격 스킬(본인 또는 아군을 대상으로 하는 경우 포함)로 적을 흐트러뜨릴 경우 (E.G.O 스킬 제외), 다음 턴에 대상이 보유한 [Vibration] 위력의 1/3만큼을 다른 무작위 적들(환상체일 경우, 무작위 부위)에게 [Vibration] 위력을 나누어 부여함\n\n 해당 효과를 부여할 다른 적들이 없는 경우, 효과가 변경되어 다음 턴에 대상이 보유한 [Vibration] 위력이 1.5배로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9114].desc
   EN: When an ally Staggers an enemy with an Attack Skill(except E.G.O Skills) that applies(including on self) [Vibration] Potency or Count, randomly apply 1/3 of the [Vibration] Potency on target between other enemies(or a random Abnormality Part) next turn.\n\nIf there are no other enemies to apply the above effect to, multiply [Vibration] Potency on target by 1.5 next turn.
   PL: Gdy sojusznik oszołomi wroga Umiejętnością ataku nakładającą Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika; poza Umiejętnościami E.G.O), na następną turę dzieli 1/3 Mocy [Vibration] celu między innych losowych wrogów (w przypadku Anomalii — losowe Partie).\n\nJeżeli nie ma innych wrogów do nałożenia tego efektu, zamiast tego na następną turę Moc [Vibration] celu rośnie 1.5 razy

836. [AI · name] 거울 촉각 공감각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9114].name
   EN: Mirror Tactile Synaesthesia
   PL: Lustrzana Synestezja Dotykowa

837. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬(본인 또는 아군을 대상으로 하는 경우 포함)의 합 위력 +1.\n\n[Vibration] 상태인 적에게 [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 공격 스킬로 피해를 입힐 경우, 피해량 +(적이 보유한 [Vibration] 위력+5)% (E.G.O 스킬 제외).\n\n오만 속성 스킬일 경우, 효과가 강화되어 피해량 +(적이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합+5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9115].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nSkills that apply(including on self) [Vibration] Potency or Count gain Clash Power +1\n\nWhen dealing damage to an enemy that has [Vibration] with Attack Skills(except E.G.O Skills) that inflict [Vibration] Potency or Count, deal +([Vibration] Potency on target + 5)% damage.\n\nFor Pride Skills: deal +(sum of [Vibration] Potency and Count on target +5)% damage
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nUmiejętności nakładające Moc [Vibration] lub Licznik [Vibration] (w tym na siebie lub sojusznika) zyskują Moc Starcia +1.\n\nZadając obrażenia wrogowi w stanie [Vibration] Umiejętnością ataku nakładającą Moc [Vibration] lub Licznik [Vibration] (poza Umiejętnościami E.G.O), zadaje +(Moc [Vibration] wroga+5)% obrażeń.\n\nUmiejętność atrybutu Pychy: zamiast tego zadaje +(suma Mocy [Vibration] i Liczników [Vibration] wroga+5)% obrażeń

838. [AI · name] 톱니바퀴 태엽
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9115].name
   EN: Clockwork Spring
   PL: Sprężyna Zegarowa

839. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (나태 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n나태 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Vibration] 횟수를 추가로 부여(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(대상이 보유한 [Vibration] 위력 x1.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9116].desc
   EN: Activates when using E.G.O Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'.\n\nGain Final Power equal to (Sloth E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nSloth E.G.O Skills: Inflict additional [Vibration] Count Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +([Vibration] Potency on target x 1.5)% damage
   PL: Uruchamia się przy użyciu Umiejętności E.G.O nakładających Moc [Vibration], Licznik [Vibration] lub Szczególny Wstrząs.\n\nZyskuje Moc Końcową równą zużytym (zasoby E.G.O Lenistwa + suma pozostałych zasobów E.G.O/3) i zadaje +50% obrażeń.\n\nUmiejętności E.G.O atrybutu Lenistwa: efekt jest wzmocniony i przed atakiem nakłada dodatkowe Liczniki [Vibration] (ZAYIN 2, każda wyższa ranga +1) i zadaje +(Moc [Vibration] celu x 1.5)% obrażeń

840. [AI · name] 타성 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9116].name
   EN: Fragment of Inertia
   PL: Odłamek Bezruchu

841. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n턴 종료 시 이번 턴에 [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 한 번이라도 사용하였다면, 다음 턴에 [Agility] 1 얻음.\n\n자신의 속도가 6 이상이면, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬의 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9117].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nTurn End: If an Attack Skill inflicting [Burst] Potency or Count has been used at least once this turn, gain 1 [Agility] next turn.\n\nIf this unit's Speed is at 6+, Attack Skills inflicting [Burst] Potency or Count deal +12.5% damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nNa koniec tury, jeżeli w tej turze użyto choć raz Umiejętności ataku nakładającej Moc [Burst] lub Licznik [Burst], zyskuje 1 [Agility] na następną turę.\n\nPrzy Szybkości 6 lub wyższej Umiejętności ataku nakładające Moc [Burst] lub Licznik [Burst] zadają +12.5% obrażeń.

842. [AI · name] 유연 화약
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9117].name
   EN: Smoking Gunpowder
   PL: Dymiący Proch

843. [AI · desc] [Burst] 효과가 적이 보유한 보호막에 입히는 피해량 +100%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9118].desc ; dataList[id=9118].simpleDesc[abilityID=9118].simpleDesc
   EN: [Burst] effects deal +100% damage against enemy Shields
   PL: Efekty [Burst] zadają +100% obrażeń Tarczom wroga

844. [AI · name] 뼈 말뚝
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9118].name
   EN: Bone Stake
   PL: Kościany Pal

845. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 사용하여 합 승리 시, 대상 적에게 [Burst] 횟수 2 부여 (인격 별로 턴 당 1회).\n\n대상이 [Burst] 상태가 아닐 경우, 효과가 강화되어 [Burst] 위력 3, [Burst] 횟수 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9119].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nWhen winning a Clash using a Skill that inflicts [Burst] Potency or Count, inflict +2 [Burst] Count against the target (once per turn per Identity)\n\nIf the target doesn't have [Burst], inflict 3 [Burst] Potency and +2 [Burst] Count instead.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nPrzy wygranej Starciu Umiejętnością ataku nakładającą Moc [Burst] lub Licznik [Burst], nakłada 2 Liczniki [Burst] na wroga (1 raz na turę na Tożsamość).\n\nJeżeli cel nie jest w stanie [Burst], efekt jest wzmocniony i nakłada 3 Moc [Burst] i 2 Liczniki [Burst].

846. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬의 합 위력 +1, 공격 레벨 +2, 피해량 +15% (E.G.O 스킬 제외).\n\n단일 코인 스킬일 경우, 효과가 강화되어 합 위력 +2, 공격 레벨 +2, 피해량 +40%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9120].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nAttack Skills(except E.G.O Skills) that inflict [Burst] Potency or Count gain Clash Power +1, 'Offense Level' +2, and deal +15% damage.\n\n\nSingle-Coin Skills gain Clash Power +2, 'Offense Level' +2, and deal +40% damage instead.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nUmiejętności ataku nakładające Moc [Burst] lub Licznik [Burst] zyskują Moc Starcia +1, Poziom Ataku +2 i zadają +15% obrażeń (poza Umiejętnościami E.G.O).\n\nUmiejętności z jedną monetą: zamiast tego zyskują Moc Starcia +2, Poziom Ataku +2 i zadają +40% obrażeń.

847. [AI · name] 죽음바라기
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9120].name
   EN: Deathseeker
   PL: Poszukiwacz Śmierci

848. [AI · desc] [Burst] 위력 또는 [Burst] 횟수를 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (탐식 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n탐식 속성 E.G.O 스킬을 사용할 경우, E.G.O 등급에 비례하여 [Burst] 횟수를 추가로 부여하고 피해량 +(사용한 E.G.O 자원 종류의 수x15)% (ZAYIN의 경우 2, 등급이 오를수록 +1).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9121].desc
   EN: Activates when using E.G.O Skills that inflict [Burst] Potency or Count.\n\nGain Final Power equal to (Gluttony E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nGluttony E.G.O Skills: Inflict additional [Burst] Count based on E.G.O grades (ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +(# of different E.G.O resource used x 15)% damage
   PL: Uruchamia się przy użyciu Umiejętności E.G.O nakładających Moc [Burst] lub Licznik [Burst].\n\nZyskuje Moc Końcową równą zużytym (zasoby E.G.O Obżarstwa + suma pozostałych zasobów E.G.O/3) i zadaje +50% obrażeń.\n\nUmiejętności E.G.O atrybutu Obżarstwa: nakłada dodatkowe Liczniki [Burst] zależnie od rangi E.G.O (ZAYIN 2, każda wyższa ranga +1) i zadaje +(liczba rodzajów zużytych zasobów E.G.O x 15)% obrażeń.

849. [AI · name] 욕망 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9121].name
   EN: Fragment of Desire
   PL: Odłamek Pożądania

850. [AI · desc] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬의 피해량 +5% (E.G.O 스킬 제외).\n\n코인 수가 2개 이하인 경우, 효과가 강화되어 합 위력 +1, 피해량 +10%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9122].desc
   EN: Attack Skills(except E.G.O Skills) that inflict [Sinking] Potency, Count, or 'Unique Sinking' deal +5% damage.\n\nFor Skills with 2- Coins, gain Clash Power +1 and deal +10% damage instead.
   PL: Umiejętności ataku nakładające Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie zadają +5% obrażeń (poza Umiejętnościami E.G.O).\n\nUmiejętności z maksymalnie 2 monetami: zyskują Moc Starcia +1 i zadają +10% obrażeń.

851. [AI · name] 고목 함정
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9122].name
   EN: Eldtree Snare
   PL: Wnyki Prastarego Drzewa

852. [AI · desc] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 합 승리 시 정신력 5를 추가로 회복(턴 당 1회)하고, 정신력이 최대일 경우에는 피해량 +7.5%.\n\n해당 인격이 빼기 코인 스킬(E.G.O 스킬 제외)을 사용할 경우, 효과가 변경되어 스킬 사용 시 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치)%, 정신력이 -15 미만일 경우에는 피해량 +15%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9123].desc
   EN: Allies with Attack Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking' heal 5 additional SP(once per turn) upon Clash Win; if at max SP, deal +7.5% damage.\n\nWhen the said allies use a minus Coin Skill(except E.G.O Skills): at -15 or higher SP, reduce SP to -15 and deal +(amount of lost SP)% damage; if already at less than -15 SP, deal +15% damage.
   PL: Sojusznicy z Umiejętnościami ataku nakładającymi Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie odzyskują dodatkowo 5 Poczytalności przy wygranej Starciu (1 raz na turę); przy maksymalnej Poczytalności zadają +7.5% obrażeń.\n\nGdy ta Tożsamość użyje Umiejętności z monetą Minus (poza Umiejętnościami E.G.O), przy Poczytalności -15 lub wyższej spada ona do -15 i zadaje +(utrata Poczytalności)% obrażeń; poniżej -15 zadaje +15% obrażeń.

853. [AI · name] 넝마
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9123].name
   EN: Rags
   PL: Łachmany

854. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n[Sinking] 위력과 [Sinking] 횟수의 합이 10 이상인 적에게 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬로 피해를 입힐 경우, 공격 종료 시 [Sinking] 위력 2, [Sinking] 횟수 2 부여 (인격별 턴 당 2회)\n집중 전투 방식의 전투 스테이지에서는 효과가 변경되어 [Sinking] 4, [Sinking] 횟수 2 부여 (인격별 턴 당 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9124].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nWhen dealing damage with an Attack Skill that inflicts [Sinking] Potency, Count, or 'Unique Sinking' against targets with 10+ ([Sinking] Potency + Count), inflict 2 [Sinking] Potency and +2 [Sinking] Count at Attack End (2 times per turn per Identity)\nIn Focused Encounters: inflict 4 [Sinking] Potency and +2 [Sinking] Count instead (once per turn per Identity)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nZadając obrażenia Umiejętnością ataku nakładającą Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie celom z sumą Mocy [Sinking] i Liczników [Sinking] co najmniej 10, na koniec ataku nakłada 2 Moc [Sinking] i 2 Liczniki [Sinking] (2 razy na turę na Tożsamość)\nW potyczkach skupionych zamiast tego nakłada 4 Moc [Sinking] i 2 Liczniki [Sinking] (1 raz na turę na Tożsamość)

855. [AI · name] 장엄
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9124].name
   EN: Grandeur
   PL: Wielkość

856. [AI · desc] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하거나 획득하는 기본 공격 스킬을 사용하여 적에게 적중 시, 대상이 보유한 [Sinking] 효과(특수 침잠을 포함)를 발동시킬 때마다 턴 종료 시 자신의 정신력 3 회복 (인격 별로 턴 당 2회).\n\n턴 시작 시 정신력이 45일 경우 효과가 변경되어, 기본 공격 스킬을 사용하여 적중 시 대상이 보유한 [Sinking] 효과(특수 침잠을 포함)를 발동시킬 때마다 대상 적에게 [Sinking] 횟수 2 부여 (인격 별로 턴 당 2회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9125].desc
   EN: When activating the [Sinking] effect(including 'Unique Sinking') on the target with an On Hit effect from a Base Attack Skill that inflicts or gains [Sinking] Potency, [Sinking] Count, or 'Unique Sinking', heal 3 SP at Turn End (2 times per turn per Identity)\n\nIf the said unit was at 45 SP at Turn Start, the effect changes to the following: when activating the [Sinking] effect(including 'Unique Sinking') on the target with an On Hit effect with a Base Attack Skill, inflict +2 [Sinking] Count on the target (2 times per turn per Identity)
   PL: Przy trafieniu wroga Umiejętnością podstawową ataku nakładającą lub zyskującą Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie, za każde wywołanie efektu [Sinking] celu (wliczając Szczególne Zatonięcie) odzyskuje na koniec tury 3 Poczytalności (2 razy na turę na Tożsamość).\n\nNa początku tury przy Poczytalności 45 efekt się zmienia: przy trafieniu wroga Umiejętnością podstawową, za każde wywołanie efektu [Sinking] celu (wliczając Szczególne Zatonięcie) nakłada 2 Liczniki [Sinking] na wroga (2 razy na turę na Tożsamość)

857. [AI · name] 머나먼 별
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9125].name
   EN: Distant Star
   PL: Odległa Gwiazda

858. [AI · desc] [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (우울 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n우울 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Sinking] 횟수를 추가로 부여(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(E.G.O 스킬 사용 시 소모한 정신력x2.5)%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9126].desc
   EN: Activates when using E.G.O Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking'.\n\nGain Final Power equal to (Gloom E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nGloom E.G.O Skills: Inflict additional [Sinking] Count Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +(SP consumed to activate E.G.O Skill x 2.5)% damage.
   PL: Uruchamia się przy użyciu Umiejętności E.G.O nakładających Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie.\n\nZyskuje Moc Końcową równą zużytym (zasoby E.G.O Posępności + suma pozostałych zasobów E.G.O/3) i zadaje +50% obrażeń.\n\nUmiejętności E.G.O atrybutu Posępności: efekt jest wzmocniony i przed atakiem nakłada dodatkowe Liczniki [Sinking] (ZAYIN 2, każda wyższa ranga +1) i zadaje +(Poczytalność zużyta przy użyciu Umiejętności E.G.O x 2.5)% obrażeń.

859. [AI · name] 잠식 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9126].name
   EN: Fragment of Decay
   PL: Odłamek Rozkładu

860. [AI · desc] 턴 종료 시, [Breath] 위력이 제일 높은 아군 하나와 [Breath] 횟수가 제일 높은 아군 하나에게 다음 턴에 [Agility] 1 부여. (같은 인격일 경우 중복 가능)\n\n색욕 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Agility] 2 부여 (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9127].desc
   EN: Turn End: apply 1 [Agility] next turn to 1 ally with the highest [Breath] Potency and 1 ally with the highest [Breath] Count. (both effects can apply on the same Identity)\n\nIf the ally has Lust Affinity Attack Skills, apply 2 [Agility] instead. (except E.G.O Skills)
   PL: Na koniec tury nakłada 1 [Agility] na następną turę 1 sojusznikowi z najwyższą Mocą [Breath] i 1 sojusznikowi z najwyższymi Licznikami [Breath] (może się nakładać na tę samą Tożsamość).\n\nSojusznicy z Umiejętnościami ataku atrybutu Żądzy: zamiast tego zyskują 2 [Agility] (poza Umiejętnościami E.G.O).

861. [AI · name] 데블스 셰어
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9127].name
   EN: Devil's Share
   PL: Diabelski Udział

862. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 빠른 아군 하나가 [Breath] 위력 3, [Breath] 횟수 2 얻음.\n\n질투 속성 공격 스킬을 보유한 아군일 경우, 효과가 강화되어 [Breath] 위력 4, [Breath] 횟수 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9128].desc
   EN: First Turn Start of a wave: 1 fastest ally gains 3 [Breath] Potency and 2 [Breath] Count.\n\nIf the ally has Envy Affinity Attack Skills, gain 4 [Breath] Potency and 3 [Breath] Count instead.
   PL: Na pierwszym początku tury fali 1 sojusznik z największą Szybkością zyskuje 3 Moc [Breath] i 2 Liczniki [Breath].\n\nSojusznicy z Umiejętnościami ataku atrybutu Zazdrości: zamiast tego zyskują 4 Moc [Breath] i 3 Liczniki [Breath].

863. [AI · name] 녹빛 겉날개
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9128].name
   EN: Emerald Elytra
   PL: Smaragdowe Pokrywy

864. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n적에게 치명타 피해를 입힐 때마다 다음 턴에 [DefenseDown] 1 부여 (인격 별로 턴 당 3회까지 부여 가능).\n[중첩 발동 불가] 홍적 돈키호테 E.G.O의 패시브 발동 시, 이 효과가 발동하지 않음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9129].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nOn Crit, inflict 1 [DefenseDown] next turn. (3 times per turn per Identity)\n[Cannot Stack] When Red Sheet Don Quixote's E.G.O Passive activates, this effect does not activate.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nZa każde zadanie wrogowi obrażeń Krytyką, nakłada 1 [DefenseDown] na następną turę (do 3 razy na turę na Tożsamość).\n[Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O Don Kichota Czerwonej Karty.

865. [AI · name] 낡은 목각 인형
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9129].name
   EN: Old Wooden Doll
   PL: Stara Drewniana Lalka

866. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n턴 시작 시, [Breath] 위력과 [Breath] 횟수의 합이 10 이상인 아군이 합 위력 +1, [AttackDmgUp] 1 얻음.\n\n수치의 합이 20 이상인 경우, 효과가 강화되어 합 위력 +1, [AttackDmgUp] 3 얻음.\n\n수치의 합이 40 이상인 경우, 효과가 최대로 강화되어 합 위력 +2, [AttackDmgUp] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9130].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nTurn Start: allies with 10+ (sum of [Breath] Potency and Count) gain Clash Power +1 and 1 [AttackDmgUp].\n\nAt 20+ sum, gain Clash Power +1 and 3 [AttackDmgUp] instead.\n\nAt 40+ sum, gain Clash Power +2 and 3 [AttackDmgUp] instead.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nNa początku tury sojusznicy z sumą Mocy [Breath] i Liczników [Breath] co najmniej 10 zyskują Moc Starcia +1 i 1 [AttackDmgUp].\n\nPrzy sumie co najmniej 20: zyskują Moc Starcia +1 i 3 [AttackDmgUp].\n\nPrzy sumie co najmniej 40: maksymalne wzmocnienie — zyskują Moc Starcia +2 i 3 [AttackDmgUp].

867. [AI · desc] [Breath] 위력 또는 [Breath] 횟수를 부여 또는 획득하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (오만 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 +50%\n\n오만 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Breath] 횟수를 추가로 획득(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(소모한 E.G.O 자원의 합x8)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9131].desc
   EN: Activates when using E.G.O Skills that apply or gain [Breath] Potency or Count.\n\nGain Final Power equal to (Pride E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nPride E.G.O Skills: gain additional [Breath] Count Before Attack(ZAYIN gains +2 Count, TETH gains +3 Count, HE gains +4 Count, and so on), and deal +(sum of all E.G.O resources consumed x 8)% damage.
   PL: Uruchamia się przy użyciu Umiejętności E.G.O nakładających lub zyskujących Moc [Breath] lub Licznik [Breath].\n\nZyskuje Moc Końcową równą zużytym (zasoby E.G.O Pychy + suma pozostałych zasobów E.G.O/3) i zadaje +50% obrażeń.\n\nUmiejętności E.G.O atrybutu Pychy: efekt jest wzmocniony i przed atakiem zyskuje dodatkowe Liczniki [Breath] (ZAYIN 2, każda wyższa ranga +1) i zadaje +(suma zużytych zasobów E.G.O x 8)% obrażeń

868. [AI · name] 교만 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9131].name
   EN: Fragment of Conceit
   PL: Odłamek Zarozumiałości

869. [AI · desc] 턴 종료 시 [Charge] 횟수가 3 미만인 경우에는 다음 턴 시작 시 [Charge] 횟수 3 증가. (특수 충전을 포함)\n\n턴 종료 시 [Charge] 횟수가 3 이상인 경우에는 다음 턴 시작 시 [AttackDmgUp] 1 얻음. (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9132].desc
   EN: Turn End: If at less than 3 [Charge] Count, gain +3 [Charge] Count next Turn Start. (including 'Unique Charge')\n\nTurn End: If at 3+ [Charge] Count, gain 1 [AttackDmgUp] next Turn Start. (including 'Unique Charge')
   PL: Na koniec tury, jeżeli Liczniki [Charge] są niższe niż 3, zyskuje +3 Liczniki [Charge] na początku następnej tury (wliczając Szczególne Ładowanie).\n\nPrzy 3 lub więcej: zyskuje 1 [AttackDmgUp] na początku następnej tury (wliczając Szczególne Ładowanie).

870. [AI · name] 무정전 전원장치
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9132].name
   EN: UPS System
   PL: Zasilacz Bezprzerwowy

871. [AI · desc] 턴 종료 시, 이번 턴에 공격 스킬을 사용하여 소모한 [Charge] 횟수와 특수 충전의 합만큼 체력과 정신력을 회복.\n\n남은 체력이 최대 체력의 절반 이하일 경우, 회복되는 수치가 1.5배로 적용.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9133].desc
   EN: Turn End: heal HP and SP equal to the sum of [Charge] Count and 'Unique Charge' consumed by Attack Skills this turn.\n\nIf this unit has 50%- remaining HP, boost the heal amount by x1.5.
   PL: Na koniec tury odzyskuje HP i Poczytalność równe sumie Liczników [Charge] i Szczególnego Ładowania zużytych przez Umiejętności ataku w tej turze.\n\nPrzy HP ≤ połowy odzyskiwana wartość działa 1.5 razy mocniej.

872. [AI · name] 제한 풀린 제세동기
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9133].name
   EN: Uncapped Defibrilator
   PL: Bezlimitowy Defibrylator

873. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n턴 시작 시 효과 대상 인격이 [ChargeForceField] 2 얻음\n\n효과 적용 대상 인격이 [Charge] 횟수 또는 특수 충전을 획득하거나 소모하는 스킬을 보유하였다면, [ChargeForceField] 상태일 때 대상의 스킬 1 합 위력 +1, 피해량 +10%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9134].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nTurn Start: The affected Identity gains 2 [ChargeForceField]\n\nIf the affected Identity has a Skill that gains or consumes [Charge] Count or 'Unique Charge', the Identity's Skill 1 gains Clash Power +1 and deals +10% damage while that unit has [ChargeForceField]
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nNa początku tury objęta efektem Tożsamość zyskuje 2 [ChargeForceField]\n\nJeżeli objęta efektem Tożsamość ma Umiejętności zyskujące lub zużywające Licznik [Charge] lub Szczególne Ładowanie, w stanie [ChargeForceField] jej Umiejętność 1 zyskuje Moc Starcia +1 i zadaje +10% obrażeń.

874. [AI · name] 순찰용 손전등
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9134].name
   EN: Patrolling Flashlight
   PL: Latarka Patrolowa

875. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n턴 시작 시 [Charge] 횟수와 특수 충전(위력 고정)의 합이 10 이상인 경우 발동. \n\n[Charge] 횟수 또는 특수 충전(위력 고정)을 획득하거나 소모하는 스킬 3의 더하기 코인 위력 +1.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(4/코인 수). (최소 1, 소수점 버림)\n\n해당 스킬의 기본 위력이 5 미만일 경우 피해량 +25%, 기본 위력이 5 이상일 경우 더하기 코인 위력 추가로 +1.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(4/코인 수). (최소 1, 소수점 버림)\n\n※ 위력과 횟수를 함께 보유한 특수 충전은 충전 횟수로 계산됨
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9135].desc
   EN: [Effects apply only to #1, #2 Deployed Identities]\n\nActivates when the unit has 10+ ([Charge] Count + 'Unique Charge'(fixed Potency)) at Turn Start.\n\nPlus Coin Power +1 to Skill 3 that gains or consumes [Charge] Count or 'Unique Charge'(fixed Potency).\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nIf the said Skill has less than 5 Base Power, deal +25% damage; if it has 5+ Base Power, gain an additional Plus Coin Power +1.\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\n※ For 'Unique Charge' that has both Potency and Count, its Count will be used for above calculations
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nUruchamia się na początku tury, jeżeli suma Liczników [Charge] i Szczególnego Ładowania (z ustaloną Mocą) wynosi co najmniej 10.\n\nUmiejętność 3 zyskująca lub zużywająca Licznik [Charge] lub Szczególne Ładowanie (z ustaloną Mocą) zyskuje Moc Monety Plus +1.\n- Umiejętności z monetą Minus: zamiast Mocy Monety Plus zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)\n\nJeżeli Moc Bazowa tej Umiejętności jest niższa niż 5, zadaje +25% obrażeń; jeżeli wynosi co najmniej 5, dodatkowo zyskuje Moc Monety Plus +1.\n- Umiejętności z monetą Minus: zamiast Mocy Monety Plus zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)\n\n※ Szczególne Ładowanie posiadające jednocześnie Moc i Licznik liczone jako Liczniki Ładowania

876. [AI · name] 모조발전기
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9135].name
   EN: Imitative Generator
   PL: Imitowany Generator

877. [AI · desc] [Charge] 횟수 또는 특수 충전(위력 고정)을 획득하거나 소모하는 E.G.O 스킬 사용 시 발동\n\n소모하는 (질투 E.G.O 자원 +나머지 E.G.O 자원/3)만큼 최종 위력이 증가, 피해량 +50%\n\n질투 속성 E.G.O 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Charge] 횟수를 추가로 획득(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(보유한 [Charge] 횟수와 특수 충전(위력 고정)의 합x5)% (최대 200%).※ 위력과 횟수를 함께 보유한 특수 충전은 충전 횟수로 계산됨
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9136].desc
   EN: Activates when using E.G.O Awakening Skills that gain or consume [Charge] Count or 'Unique Charge'(fixed Potency).\n\nGain Final Power equal to (Envy E.G.O resource + sum of other E.G.O resources/3) consumed and deal +50% damage\n\nEnvy E.G.O Skills: gain additional [Charge] Count Before Attack(ZAYIN gains +2 Count, TETH gains +3 Count, HE gains +4 Count, and so on), and deal +(([Charge] Count on self + 'Unique Charge'(fixed Potency)) x 5)% damage. (200% max)\n\n※ For 'Unique Charge' that has both Potency and Count, its Count will be used for above calculations
   PL: Uruchamia się przy użyciu Umiejętności Przebudzenia E.G.O zyskujących lub zużywających Licznik [Charge] lub Szczególne Ładowanie (z ustaloną Mocą).\n\nZyskuje Moc Końcową równą zużytym (zasoby E.G.O Zazdrości + suma pozostałych zasobów E.G.O/3) i zadaje +50% obrażeń.\n\nUmiejętności E.G.O atrybutu Zazdrości: efekt jest wzmocniony i przed atakiem zyskuje dodatkowe Liczniki [Charge] (ZAYIN 2, każda wyższa ranga +1) i zadaje +(suma posiadanych Liczników [Charge] i Szczególnego Ładowania (z ustaloną Mocą) x 5)% obrażeń (maks. 200%).※ Szczególne Ładowanie posiadające jednocześnie Moc i Licznik liczone jako Liczniki Ładowania

878. [AI · name] 마찰 조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9136].name
   EN: Fragment of Friction
   PL: Odłamek Tarcia

879. [AI · desc] [편성 4번 인격 전용 효과]\n\n턴 종료 시, 참격 공격 스킬을 보유한 인격이 보유한 참격 공격 스킬의 수만큼 (동일한 스킬은 하나로 계산되며, E.G.O 스킬과 반격은 제외) 다음 턴에 [Agility]을 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9137].desc
   EN: [Effects apply only to the #4 Deployed Identity]\n\nTurn End: Identity with Slash Attack Skills gain (# of Slash Attack Skills they have) [Agility] next turn. (e.g. An Identity with S1 Slash, S2 Slash, and S3 Slash would gain 3 [Agility] next turn. E.G.O Skills and Counters don't count)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #4]\n\nNa koniec tury Tożsamości z Umiejętnościami ataku Cięcia zyskują [Agility] w liczbie równej posiadanej liczbie Umiejętności ataku Cięcia (identyczne Umiejętności liczone jako jedna; z pominięciem Umiejętności E.G.O i Kontr).

880. [AI · name] 수술용 메스
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9137].name
   EN: Scalpel
   PL: Skalpel

881. [AI · desc] [편성 5번 인격 전용 효과]\n\n공격 대상인 적과의 속도 차이가 3 이상인 경우, 참격 스킬 피해량 +15%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9138].desc
   EN: [Effects apply only to #5 Deployed Identity]\n\nIf there is a 3+ Speed difference between this unit and the enemy targeted by this unit, deal +15% damage with Slash Skills.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5]\n\nJeżeli różnica Szybkości między tą jednostką a atakowanym wrogiem wynosi co najmniej 3, Umiejętności Cięcia zadają +15% obrażeń.

882. [AI · name] 위장된 화평
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9138].name
   EN: Deceptive Accord
   PL: Pozorne Porozumienie

883. [AI · desc] [편성 6번 인격 전용 효과]\n\n코인 수가 2 이하인 참격 스킬(E.G.O 스킬 제외)의 합 위력 +1, 피해량 +10%.\n\n단일 코인 스킬인 경우, 효과가 강화되어 합 위력 +1, 피해량 +20%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9139].desc
   EN: [Effects apply only to #6 Deployed Identity]\n\nSlash Skills(except E.G.O Skills) with 2- Coins gain Clash Power +1 and deal +10% damage.\n\nSingle-Coin Skills gain Clash Power +1 and deal +20% damage instead.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #6]\n\nUmiejętności Cięcia z maksymalnie 2 monetami (poza Umiejętnościami E.G.O) zyskują Moc Starcia +1 i zadają +10% obrażeń.\n\nUmiejętności z jedną monetą: zamiast tego zyskują Moc Starcia +1 i zadają +20% obrażeń.

884. [AI · name] 재단용 가위
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9139].name
   EN: Tailor's Scissors
   PL: Nożyce Krawieckie

885. [AI · desc] 참격 스킬을 2개 이상 보유한 모든 아군이 이번 전투 동안 첫 턴에는 합 위력 +2, 두 번째 턴부터는 [Agility] 1 얻고 합 위력 +2.\n\n시 협회 소속 인격이 유지 또는 회복 가능한 최대 체력의 상한선이 75%로 고정되는 대신 받는 피해량과 자신이 받는 회복량이 50% 감소 (전투 진입 시 발동, E.G.O 기프트로 인한 회복 제외).\n\n시 협회 소속 인격이라면 매 턴 시작시마다 참격 위력 증가 1, 참격 피해량 증가 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9140].desc
   EN: All allies with 2 or more Slash Skills: for this Encounter, gain Clash Power +2 on the first turn, and gain 1 [Agility] & Clash Power +2 starting from the second turn.\n\nShi Assoc. Identities' HP gets capped to 75% of Max HP. In return, take 50% less damage and receive 50% reduced heal. (activates immediately upon entering an Encounter; except healing from E.G.O Gifts)\n\nShi Assoc. Identities gain 1 Slash Power Up and 1 Slash DMG Up at every Turn Start.
   PL: Wszyscy sojusznicy z co najmniej 2 Umiejętnościami Cięcia: w pierwszej turze tej walki zyskują Moc Starcia +2, a od drugiej tury zyskują 1 [Agility] i Moc Starcia +2.\n\nTożsamości Stowarzyszenia Shi mają Maks. HP ograniczone do 75% (utrzymywane lub odzyskiwane); w zamian otrzymują 50% mniej obrażeń i 50% mniej leczenia (uruchamia się przy wejściu do walki; z pominięciem leczenia z Darów E.G.O).\n\nTożsamości Stowarzyszenia Shi zyskują na każdym początku tury Wzrost Mocy Cięcia 1 i Wzrost Obrażeń Cięcia 1.

886. [AI · name] 결의
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9140].name
   EN: Resolution
   PL: Postanowienie

887. [AI · desc] [편성 3번, 4번 인격 전용 효과]\n\n일방 공격 시, 참격 스킬의 피해량 +10%\n\n합 승리 시, 참격 스킬의 피해량 +(40/남은 코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9141].desc
   EN: [Effects apply only to #3, #4 Deployed Identities]\n\nUnopposed Slash Skills deal +10% damage\n\nClash Win: Slash Skills deal +(40/# of remaining Coins)% damage
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4]\n\nPrzy ataku bez sprzeciwu Umiejętności Cięcia zadają +10% obrażeń\n\nPrzy wygranej Starciu: +(40/pozostałe monety)% obrażeń

888. [AI · name] 선고의 순간
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9141].name
   EN: Moment of Sentencing
   PL: Chwyla Wyrokowania

889. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n참격 공격 스킬의 기본 위력 +2, 더하기 코인 위력 +1, 빼기 코인 위력 -1 (E.G.O 스킬 포함).\n\n참격 공격 스킬을 사용하여 합 승리 시 피해량 +30%. 해당 스킬로 적중 시 자신의 잃은 체력 5%당 피해량 +5% (최대 20%) (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9142].desc
   EN: [Effects apply only to #1 and #2 Deployed Identities]\n\nSlash Attack Skills(including E.G.O Skills) gain Base Power +2, Plus Coin Power +1, and Minus Coin Power -1\n\nOn Clash Win with a Slash Attack Skill(except E.G.O Skills), deal +30% damage with that Skill; On Hit with that Skill, deal +5% damage for every 5% missing HP on self (max 20%)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nUmiejętności ataku Cięcia (z wliczeniem Umiejętności E.G.O) zyskują Moc Bazową +2, Moc Monety Plus +1 i Moc Monety Minus -1.\n\nPrzy wygranej Starciu Umiejętnością ataku Cięcia zadaje +30% obrażeń; przy trafieniu tą Umiejętnością zadaje +5% obrażeń za każde 5% brakującego HP (maks. +20%) (poza Umiejętnościami E.G.O).

890. [AI · name] 잘려나간 기억
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9142].name
   EN: Sundered Memory
   PL: Rozdarta Pamięć

891. [AI · desc] [편성 4번 인격 전용 효과]\n\n관통 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [PenetrateDamageUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9143].desc
   EN: [Effects apply only to #4 Deployed Identity]\n\nIf this unit has 2+ Pierce Attack Skills, gain 1 [PenetrateDamageUp] at Turn Start.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #4]\n\nJeżeli ta Tożsamość ma co najmniej 2 Umiejętności ataku Cięcia, na początku tury zyskuje 1 [PenetrateDamageUp].

892. [AI · name] 목공용 대못
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9143].name
   EN: Carpenter's Nail
   PL: Gwóźdź Stolarski

893. [AI · desc] [편성 6번 인격 전용 효과]\n\n관통 스킬을 사용하여 적에게 적중 시, 다음 턴에 [Agility] 1, [PenetrateDamageUp] 1 얻음 (턴 당 1회).\n\n해당 스킬로 적 처치 시, 다음 턴에 [Agility] 1 추가로 얻음 (턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9144].desc
   EN: [Effects apply only to #6 Deployed Identity]\n\nWhen hitting an enemy with a Pierce Skill, gain 1 [Agility] and 1 [PenetrateDamageUp] next turn. (once per turn)\n\nWhen defeating an enemy with the said Skill, gain 1 additional [Agility] next turn. (once per turn)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #6]\n\nPrzy trafieniu wroga Umiejętnością Kłucia zyskuje 1 [Agility] i 1 [PenetrateDamageUp] na następną turę (1 raz na turę).\n\nPrzy pokonaniu wroga tą Umiejętnością dodatkowo zyskuje 1 [Agility] na następną turę (1 raz na turę).

894. [AI · name] 축복이었던
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9144].name
   EN: Once, A Blessing
   PL: Niegdyś Błogosławieństwo

895. [AI · desc] 관통 공격 스킬의 합 위력 +1\n\n[Bullet]을 소모하는 스킬의 피해량 +(40/코인 수)%\n\n[Bullet]을 전부 소모하였다면 다음 턴 시작 시, [Bullet] 2 얻음 (인격 별로 전투당 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9145].desc
   EN: Pierce Skills gain Clash Power +1\n\nSkills that consume [Bullet] deal +(40/# of Coins)% damage\n\nIf the unit is out of [Bullet], gain 2 [Bullet] at the next Turn Start (once per Encounter per Identity)
   PL: Umiejętności ataku Kłucia zyskują Moc Starcia +1\n\nUmiejętności zużywające [Bullet] zadają +(40/liczba monet)% obrażeń\n\nJeżeli zużyto całą amunicję [Bullet], na początku następnej tury zyskuje 2 [Bullet] (1 raz na walkę na Tożsamość)

896. [AI · name] 찢어진 밴돌리어
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9145].name
   EN: Torn Bandolier
   PL: Rozdarta Pas Amunicyjny

897. [AI · desc] [편성 3번, 4번 인격 전용 효과]\n\n합 진행 시 합 위력 +1, 관통 스킬의 피해량 +20%.\n\n일방 공격 진행 시 관통 스킬의 피해량 +10%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9146].desc
   EN: [Effects apply only to #3, #4 Deployed Identities]\n\nIn a Clash, Clash Power +1; Pierce Skills deal +20% damage.\n\nIn an unopposed attack, Pierce Skills deal +10% damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4]\n\nPodczas Starcia Moc Starcia +1; Umiejętności Kłucia zadają +20% obrażeń.\n\nPrzy ataku bez sprzeciwu Umiejętności Kłucia zadają +10% obrażeń.

898. [AI · name] 벼려진 가지
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9146].name
   EN: Keenbranch
   PL: Ostra Gałąź

899. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n관통 공격 스킬의 기본 위력 +2, 더하기 코인 위력 +1, 빼기 코인 위력 -1 (E.G.O 스킬 포함).\n\n관통 공격 스킬을 사용하여 합 승리 시 피해량 +15%, 해당 스킬로 적중 시 메인 공격 대상보다 속도가 빠르다면 피해량 +(메인 공격 대상과의 속도 차이x 2.5, 최대 35)% (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9147].desc
   EN: [Effects apply only to #1 and #2 Deployed Identities]\n\nPierce Attack Skills(including E.G.O Skills) gain Base Power +2, Plus Coin Power +1, and Minus Coin Power -1\n\nOn Clash Win with a Pierce Attack Skill(except E.G.O Skills), deal +15% damage with that Skill; On Hit with that Skill, if faster than the main target, deal +(Speed difference with the main target x 2.5)% damage(35% max)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nUmiejętności ataku Kłucia (z wliczeniem Umiejętności E.G.O) zyskują Moc Bazową +2, Moc Monety Plus +1 i Moc Monety Minus -1.\n\nPrzy wygranej Starciu Umiejętnością ataku Kłucia zadaje +15% obrażeń; przy trafieniu tą Umiejętnością, jeżeli jest szybsza niż główny cel, zadaje +(różnica Szybkości z głównym celem x 2.5, maks. 35)% obrażeń (poza Umiejętnościami E.G.O).

900. [AI · name] 구멍난 기억
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9147].name
   EN: Punctured Memory
   PL: Dziurawa Pamięć

901. [AI · desc] [편성 6번 인격 전용 효과]\n\n타격 스킬 합 승리 시, 다음 턴에 [Agility] 1 얻음 (최대 2회).\n\n턴 종료 시, 이번 턴에 적에게 피해를 주지 못했다면 효과가 강화되어 다음 턴에 [Agility] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9148].desc
   EN: [Effects apply only to #6 Deployed Identity]\n\nWhen winning a Clash with a Blunt Skill, gain 1 [Agility] next turn (2 times max)\n\nTurn End: If this unit failed to deal any damage to the enemies this turn, gain 3 [Agility] next turn instead.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #6]\n\nPrzy wygranej Starciu Umiejętnością Uderzenia zyskuje 1 [Agility] na następną turę (maks. 2 razy).\n\nNa koniec tury, jeżeli w tej turze nie zadała żadnych obrażeń wrogom, zamiast tego zyskuje 3 [Agility] na następną turę.

902. [AI · name] 동티
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9148].name
   EN: Burial Curse
   PL: Klątwa Pogrzebowa

903. [AI · desc] [편성 5번 인격 전용 효과]\n\n타격 스킬을 사용하여 적에게 적중 시, 3만큼 타격 피해를 추가로 입힘.\n\n우울 속성 공격 스킬일 경우, 효과가 강화되어 추가로 3만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9149].desc
   EN: [Effects apply only to #5 Deployed Identity]\n\nWhen hitting an enemy with a Blunt Skill, deal 3 bonus Blunt damage.\n\nGloom Affinity Attack Skill: heal an additional 3 HP as well.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #5]\n\nPrzy trafieniu wroga Umiejętnością Uderzenia zadaje dodatkowo 3 obrażeń Uderzenia.\n\nUmiejętność ataku atrybutu Posępności: dodatkowo odzyskuje 3 HP.

904. [AI · name] 압박 붕대
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9149].name
   EN: Compression Bandage
   PL: Bandaż Uciskowy

905. [AI · desc] 턴 시작 시 타격 공격 스킬을 보유한 경우, [AttackUp] 1 얻음 (E.G.O 스킬 제외).\n\n타격 공격 스킬을 2개 이상 보유한 경우, 효과가 강화되어 [AttackUp] 1, [HitDamageUp] 1 얻음.\n\n빼기 코인을 사용하는 타격 공격 스킬을 2개 이상 보유한 경우, 효과가 더욱 강화되어 [AttackUp] 2, [HitDamageUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9150].desc
   EN: Turn Start: units with a Blunt Attack Skill(except E.G.O Skills) gain 1 [AttackUp].\n\nUnits with 2+ Blunt Attack Skills gain 1 [AttackUp] and 1 [HitDamageUp] instead.\n\nUnits with 2+ Blunt Attack Skills that use Minus Coins gain 2 [AttackUp] and 2 [HitDamageUp] instead.
   PL: Na początku tury jednostki z Umiejętnością ataku Uderzenia zyskują 1 [AttackUp] (poza Umiejętnościami E.G.O).\n\nJednostki z co najmniej 2 Umiejętnościami ataku Uderzenia zyskują 1 [AttackUp] i 1 [HitDamageUp].\n\nJednostki z co najmniej 2 Umiejętnościami ataku Uderzenia z monetą Minus zyskują 2 [AttackUp] i 2 [HitDamageUp].

906. [AI · name] 시간 굴레
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9150].name
   EN: Temporal Bridle
   PL: Uździosek Czasu

907. [AI · desc] [편성 3번, 4번 인격 전용 효과]\n\n타격 스킬의 합 종료 후에 코인이 2개 이상 남아있는 경우 피해량 +10%, 3개 이상 남아있을 경우 피해량 +20%, 4개 이상 남아있을 경우 피해량 +40%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9151].desc
   EN: [Effects apply only to #3, #4 Deployed Identities]\n\nIf there are 2+ remaining Coins after a Clash using a Blunt Skill, deal +10% damage; if there are 3+ remaining Coins, deal +20% damage; if there are 4+ remaining Coins, deal +40% damage.
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #3, #4]\n\nJeżeli po zakończeniu Starcia Umiejętnością Uderzenia zostały co najmniej 2 monety, zadaje +10% obrażeń; przy co najmniej 3 monetach zadaje +20% obrażeń; przy co najmniej 4 monetach zadaje +40% obrażeń.

908. [AI · name] 굳게 쥔 상
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9151].name
   EN: Clasped Sculpture
   PL: Zaciśnięta Rzeźba

909. [AI · desc] [편성 1번, 2번 인격 전용 효과]\n\n타격 공격 스킬의 기본 위력 +2, 더하기 코인 위력 +1, 빼기 코인 위력 -1 (E.G.O 스킬 포함).\n\n타격 공격 스킬을 사용하여 합 승리 시 피해량 +20%. 해당 스킬로 적중 시 피해량 +(30/코인 수, 최소 10)% (E.G.O 스킬 제외).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9152].desc
   EN: [Effects apply only to #1 and #2 Deployed Identities]\n\nBlunt Attack Skills(including E.G.O Skills) gain Base Power +2, Plus Coin Power +1, and Minus Coin Power -1\n\nOn Clash Win with a Blunt Attack Skill(except E.G.O Skills), deal +20% damage with that Skill; On Hit with that Skill, deal +(30 / # of Coins)% damage (min 10%)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziałach #1, #2]\n\nUmiejętności ataku Uderzenia (z wliczeniem Umiejętności E.G.O) zyskują Moc Bazową +2, Moc Monety Plus +1 i Moc Monety Minus -1.\n\nPrzy wygranej Starciu Umiejętnością ataku Uderzenia zadaje +20% obrażeń; przy trafieniu tą Umiejętnością zadaje +(30/liczba monet, min. 10)% obrażeń (poza Umiejętnościami E.G.O).

910. [AI · name] 바스라진 기억
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9152].name
   EN: Crushed Memory
   PL: Rozbita Pamięć

911. [AI · desc] 턴 종료 시, 제일 많이 보유한 무작위 E.G.O 자원 하나를 제일 적게 보유한 무작위 E.G.O 자원 하나로 변경.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9153].desc
   EN: Turn End: convert 1 most-owned random E.G.O resource into 1 least-owned random E.G.O resource.
   PL: Na koniec tury zamienia 1 losowy najbardziej posiadany zasób E.G.O na 1 losowy najmniej posiadany zasób E.G.O.

912. [AI · name] 오라클
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9153].name
   EN: Oracle
   PL: Wyrocznia

913. [AI · desc] 턴 종료 시, 본인 외에 다른 아군이 없으면 다음 턴에 남은 체력의 5%를 소모하여 [Enhancement] 2 얻음 (체력이 25% 이하일 때 발동하지 않음).\n\n남은 체력이 50% 이하일 경우, 효과가 강화되어 [Enhancement] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9154].desc
   EN: If there are no other allies remaining at Turn End, consume 5% of the remaining HP next turn to gain 2 [Enhancement]. (does not activate at 25%- HP)\n\nIf this unit has 50%- HP, gain 3 [Enhancement] instead.
   PL: Na koniec tury, jeżeli nie ma innych sojuszników poza tą jednostką, na następną turę zużywa 5% aktualnego HP i zyskuje 2 [Enhancement] (nie uruchamia się przy HP ≤ 25%).\n\nPrzy HP ≤ 50% zamiast tego zyskuje 3 [Enhancement].

914. [AI · name] 강요된 무게
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9154].name
   EN: Imposed Weight
   PL: Narzucony Ciężar

915. [AI · desc] [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 스킬의 합 위력 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9155].desc
   EN: Skills that inflict [Combustion] Potency, Count, or 'Unique Burn' gain Clash Power +1.
   PL: Umiejętności nakładające Moc/Licznik [Combustion] lub Szczególne Podpalenie zyskują Moc Starcia +1.

916. [AI · name] 만 년 동안 끓는 솥
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9155].name
   EN: Decamillennial Stewpot
   PL: Garnek Gotujący 10 000 Lat

917. [AI · desc] 턴 시작 시, [Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Combustion] 위력, [Combustion] 횟수 또는 특수 화상을 부여하는 스킬의 최종 위력 +1\n\n[Combustion] 위력, 횟수, 특수 화상을 부여하는 스킬로 합 승리 시, (남은 코인 수/2+1)만큼 대상 적에게 [Combustion] 위력을 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9157].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Combustion] Potency, Count, or 'Unique Burn'. (except E.G.O Skills; except Backup Units)\n\nSkills that inflict [Combustion] Potency, Count, or 'Unique Burn': Final Power +1\n\nOn Clash Win with Skills that inflict [Combustion] Potency, Count, or 'Unique Burn': inflict ((# of remaining Coins / 2) +1) [Combustion] Potency on the target
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętności nakładające Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie: Moc Końcowa +1\n\nPrzy wygranej Starciu Umiejętnościami nakładającymi Moc [Combustion], Licznik [Combustion] lub Szczególne Podpalenie nakłada (pozostałe monety/2+1) Moc [Combustion] na wroga

918. [AI · name] 요리 비법 전서
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9157].name
   EN: Secret Cookbook
   PL: Tajna Księga Kucharska

919. [AI · desc] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬의 합 위력 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9159].desc
   EN: Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed' gain Clash Power +1.
   PL: Umiejętności nakładające Moc/Licznik [Laceration] lub Szczególne Krwawienie zyskują Moc Starcia +1.

920. [AI · name] 밀라르카
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9159].name
   EN: Millarca
   PL: Millarca

921. [AI · desc] 턴 시작 시, [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n속도가 가장 빠른 아군 1명의 [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 더하기 코인 스킬의 코인 위력 +1, 피해량 +50%\n- 빼기 코인 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n[Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬의 최종 위력 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9161].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Laceration] Potency, Count, or 'Unique Bleed'. (except E.G.O Skills; except Backup Units)\n\n1 ally with the fastest Speed) Plus Coin Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed': Coin Power +1, damage dealt +50%\n- Minus Coin Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nFinal Power +1 to all Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed'.
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętności monety Plus nakładające Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie u 1 sojusznika z największą Szybkością: Moc Monety +1, zadają +50% obrażeń\n- Umiejętności z monetą Minus: zamiast Mocy Monety zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)\n\nUmiejętności nakładające Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie: Moc Końcowa +1.

922. [AI · name] 치성
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9161].name
   EN: Devotion
   PL: Nabożność

923. [AI · desc] 턴 시작 시, [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n이번 턴에 대상에게 [VibrationExplosion]을 6회 부여하였을 경우, 대상의 현재 체력 기준 0%에 새로운 흐트러짐 구간 추가 (전투 당 1회 발동).\n\n[Switch_Vibration], [FusionVibration] 시 [Vulnerable] 1 부여 (턴 당 최대 1회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9165].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nWhen [VibrationExplosion] triggers on a target for the 6th time this turn, add an additional Stagger Threshold at 0% mark of their current HP (once per Encounter)\n\nInflict 1 [Vulnerable] when triggering [Switch_Vibration] or [FusionVibration] (once per turn)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Licznik [Vibration] lub Szczególny Wstrząs, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nPo 6. nałożeniu [VibrationExplosion] na cel w tej turze dodaje nowy próg Oszołomienia przy 0% aktualnego HP celu (1 raz na walkę)\n\nPrzy [Switch_Vibration] lub [FusionVibration] nakłada 1 [Vulnerable] (maks. 1 raz na turę)

924. [AI · name] 감합된 톱니바퀴
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9165].name
   EN: Interlocked Cogs
   PL: Ze sobą Zazębiające się Zębatki

925. [AI · desc] 턴 시작 시, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n전투 중 적의 [Burst] 횟수가 1 아래로 떨어질 때, [Burst] 횟수 대신 [Burst] 위력 20을 소모 ([Burst]이 20 미만이 될 경우, 효과 종료)\n\n전투 중 적중 시 적의 [Burst] 횟수가 1인 경우, [Burst] 횟수를 부여할 때 부여량 +1 (전투 당 2회)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9169].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Burst] Potency or Count. (except E.G.O Skills; except Backup Units)\n\nWhen an enemy's [Burst] Count drops below 1 in combat, consume 20 [Burst] Potency instead of [Burst] Count (at less than 20 [Burst] Potency, however, the effect ends)\n\nOn Hit, when the target has 1 [Burst] Count in combat, inflict +1 more [Burst] Count (2 times per Encounter)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Burst] lub Licznik [Burst], Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nGdy Liczniki [Burst] wroga w walce spadną poniżej 1, zużywa zamiast nich 20 Mocy [Burst] (efekt kończy się przy Mocy [Burst] niższej niż 20)\n\nPrzy trafieniu, jeżeli Liczniki [Burst] wroga wynoszą 1, przy nakładaniu Liczników [Burst] nałożona wartość +1 (2 razy na walkę)

926. [AI · name] 가시오랏줄
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9169].name
   EN: Thorny Rope Cuffs
   PL: Kolczaste Mankiety z Linki

927. [AI · desc] 턴 시작 시, [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, [Sinking]을 보유한 적(환상체일 경우, 모든 부위)들이 (직전 턴에 피격을 받아 소모한 [Sinking] 횟수/3)만큼 [Sinking] 횟수를 다시 얻음.\n\n기본 스킬 적중 대상의 정신력이 0 미만일 경우(정신력이 없을 경우 우울 내성이 1.5 이상일 때), ([Sinking] 위력/10)만큼 우울 속성 피해를 입힘 (최소 피해 1, 해당 효과는 턴 당 10회 발동 가능)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9174].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Sinking] Potency, Count, or 'Unique Sinking'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: enemies with [Sinking](for Abnormalities, all Parts) regain ([Sinking] Count lost on hit last turn / 3) [Sinking] Count.\n\nIf the Base Attack Skill hits against a target with less than 0 SP(for enemies that are Non-SP units, if they have 1.5+ Gloom Resist.), inflict ([Sinking] Potency / 10) Gloom Affinity damage (min 1, 10 times per turn for this effect)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa początku tury wrogowie w stanie [Sinking] (w przypadku Anomalii — wszystkie Partie) odzyskują (Liczniki [Sinking] zużyte przez trafienie w poprzedniej turze/3) Liczników [Sinking].\n\nJeżeli trafiony Umiejętnością podstawową cel ma Poczytalność poniżej 0 (gdy cel nie ma Poczytalności — odporność na Posępności co najmniej 1.5), zadaje (Moc [Sinking]/10) obrażeń Posępności (minimalne obrażenia 1, efekt może uruchomić się 10 razy na turę)

928. [AI · name] 뒤엉킨 뼛조각
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9174].name
   EN: Tangled Bones
   PL: Poplątane Kości

929. [AI · desc] 스킬을 사용(E.G.O 스킬 제외)하여 [Breath] 위력 또는 [Breath] 횟수를 획득하는 인격이 사용하는 스킬 3의 최종 위력 +2
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9177].desc
   EN: Skill 3 for Identities that can gain [Breath] Potency or Count through Skills(except E.G.O Skills): Final Power +2
   PL: Umiejętność 3 Tożsamości zyskujących Moc [Breath] lub Licznik [Breath] poprzez Umiejętności (poza Umiejętnościami E.G.O): Moc Końcowa +2

930. [AI · name] 어느 날의 기억
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9177].name
   EN: Recollection of a Certain Day
   PL: Wspomnienie Pewnego Dnia

931. [AI · desc] 턴 시작 시, [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n스킬을 사용(E.G.O 스킬 제외)하여 [Breath] 위력 또는 [Breath] 횟수를 획득하는 인격이 사용하는 스킬 3의 더하기 코인 위력 +1.\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)\n\n전투 시작 시, 무작위 아군 하나가 [Breath] 위력 3 얻음 (공격 스킬을 사용하여 [Breath] 횟수를 획득하는 인격을 우선으로 지정). 우울 속성 공격 스킬을 보유한 아군에게 우선으로 적용되며, 이 경우에는 [Breath] 위력 3 얻고 [Breath] 횟수 2 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9179].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply or gain [Breath] Potency or Count. (except E.G.O Skills; except Backup Units)\n\nSkill 3 of Identities with Skills(except E.G.O Skills) that gain [Breath] Potency or Count: Plus Coin Power +1\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)\n\nCombat Start: a random ally gains 3 [Breath] Potency. (prioritizes Identities that gain [Breath] Count with their Attack Skills) Prioritizes allies with Gloom Affinity Attack Skills; they gain 3 [Breath] Potency and +2 [Breath] Count instead.
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające lub zyskujące Moc [Breath] lub Licznik [Breath], Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętność 3 Tożsamości zyskujących Moc [Breath] lub Licznik [Breath] poprzez Umiejętności (poza Umiejętnościami E.G.O): Moc Monety Plus +1.\n- Umiejętności z monetą Minus: zamiast Mocy Monety Plus zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)\n\nNa początku walki 1 losowy sojusznik zyskuje 3 Moc [Breath] (z priorytetem dla Tożsamości zyskujących Liczniki [Breath] Umiejętnościami ataku). Priorytetowo stosuje się u sojuszników z Umiejętnościami ataku atrybutu Posępności; w takim przypadku zyskuje 3 Moc [Breath] i 2 Liczniki [Breath]

932. [AI · name] 추억
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9179].name
   EN: Reminiscence
   PL: Wspominanie

933. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시, 아군이 ([Charge] 횟수/10)만큼 [AttackDmgUp]를 얻음 (최대 2, 올림하여 처리. 특수 충전을 포함)\n\n턴 종료 시 [ChargeForceField]이 없으면, [ChargeForceField] 1 얻음.\n\n각 인격마다 [Charge] 횟수를 20 소모할 때 [Charge] 위력 1 얻음. (전투당 인격별로 2회, 특수 충전은 적용되지 않음)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9182].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: all allies gain ([Charge] Count/ 10) [AttackDmgUp]. (max 2, rounded up; including 'Unique Charge')\n\nTurn End: allies without [ChargeForceField] gain 1 [ChargeForceField].\n\nEach Identity gains 1 [Charge] Potency every time they consume 20 [Charge] Count. (2 times per Identity per Encounter; Unique Charge does not interact with this effect)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub Szczególne Ładowanie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa początku tury sojusznicy zyskują (Liczniki [Charge]/10) [AttackDmgUp] (maks. 2, w górę; wliczając Szczególne Ładowanie)\n\nNa koniec tury, jeżeli jednostka nie ma [ChargeForceField], zyskuje 1 [ChargeForceField].\n\nZa każde zużycie 20 Liczników [Charge] Tożsamość zyskuje 1 Moc [Charge] (2 razy na walkę na Tożsamość; Szczególne Ładowanie się nie liczy)

934. [AI · name] 1B 타입 팔각 볼트
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9182].name
   EN: T-1B Octagonal Bolt
   PL: Śruba Ośmiokątna Typu T-1B

935. [AI · desc] 상점에서 강화 진행 시, 20% 확률로 소모한 비용을 돌려받음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9185].desc
   EN: 20% chance to get the Cost refunded when Enhancing in a Shop.
   PL: 20% szans na zwrot kosztów przy ulepszaniu w Sklepie.

936. [AI · name] 리베이트 토큰
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9185].name
   EN: Rebate Token
   PL: Żeton Rabatowy

937. [AI · desc] 상점에서 새로고침 진행 시, 20% 확률로 소모한 비용을 돌려받음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9186].desc
   EN: 20% chance to get the Cost refunded when Refreshing in a Shop.
   PL: 20% szans na zwrot kosztów przy odświeżaniu w Sklepie.

938. [AI · name] 신상품 팜플렛
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9186].name
   EN: New Release Pamphlet
   PL: Ulotka Nowości

939. [AI · desc] 전투 보상 카드 등장 수 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9187].desc
   EN: Number of Encounter Reward Card Choices +1
   PL: Liczba wyborów Kart Nagród za Walkę +1

940. [AI · name] 특별 카탈로그
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9187].name
   EN: Special Catalogue
   PL: Katalog Specjalny

941. [AI · desc] 상점에서 일반 새로 고침 비용 30% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9188].desc
   EN: Shop Regular Refresh Cost -30%
   PL: Koszt zwykłego odświeżania w Sklepie -30%

942. [AI · name] 사전 예약 할인권
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9188].name
   EN: Pre-order Discount
   PL: Zniżka Przedpremierowa

943. [AI · desc] 상점에서 E.G.O 기프트 강화 비용 30% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9189].desc
   EN: Shop E.G.O Gift Enhance Cost -30%
   PL: Koszt ulepszania Darów E.G.O w Sklepie -30%

944. [AI · name] 리뉴얼 굿즈
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9189].name
   EN: Renewed Merch
   PL: Odświeżone Gadżety

945. [AI · desc] 상점에서 스킬 교체 비용 30% 감소 (스킬 관측 비용 제외)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9190].desc
   EN: Shop Skill Replacement Cost -30% (excluding Skill Search fee)
   PL: Koszt zamiany Umiejętności w Sklepie -30% (z pominięciem opłaty za wyszukiwanie Umiejętności)

946. [AI · name] 체험형 플랜 가이드
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9190].name
   EN: Trial Plan Guide
   PL: Przewodnik Planu Próbnego

947. [AI · desc] 상점에서 E.G.O 기프트 구매 비용 30% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9191].desc
   EN: Shop E.G.O Gift Purchase Cost -30%
   PL: Koszt kupowania Darów E.G.O w Sklepie -30%

948. [AI · name] 프레스티지 카드
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9191].name
   EN: Prestige Card
   PL: Karta Prestiżowa

949. [AI · desc] 턴 종료 시, 출혈을 보유한 아군 중 가장 체력이 적은 인격이 자신의 최대 체력의 5%만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9192].desc
   EN: Turn End: among allies with Bleed, the Identity with the least HP heals 5% of their max HP.
   PL: Na koniec tury sojusznik z Krwawieniem o najniższym HP odzyskuje 5% własnego Maks. HP.

950. [AI · name] 덧붙인 반창고
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9192].name
   EN: Layered Bandages
   PL: Warstwowo Naklejone Plastry

951. [AI · desc] [편성 3번 인격 전용 효과]\n\n참격 스킬 공격 레벨 +(보유한 참격 기본 공격 스킬 수) (동일한 스킬은 하나로 계산, 최대 3).\n\n참격 내성이 약점(내성 1.0 초과, 흐트러짐 제외)인 적 공격 시, 참격 피해량 +(5+대상의 참격 내성 x10)% (최대 25%).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9193].desc
   EN: [Effects apply only to the #3 Deployed Identity]\n\nSlash Skills gain +(# of Slash Base Attack Skills) Offense Level. (same Skills don't count twice; max 3)\n\nWhen attacking enemies Weak(greater than 1.0 Resist.; Staggered states don't count), to Slash, deal +(5 + (target's Slash Resist. x 10))% damage. (max 25%)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #3]\n\nUmiejętności Cięcia zyskują Poziom Ataku +(posiadana liczba Umiejętności podstawowych ataku Cięcia) (identyczne Umiejętności liczone jako jedna; maks. 3).\n\nPrzy atakowaniu wrogów ze słabością do Cięcia (odporność przekracza 1.0; z pominięciem stanów Oszołomienia) zadaje +(5+odporność celu na Cięcie x 10)% obrażeń (maks. 25%).

952. [AI · name] 닳고 닳은 숫돌
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9193].name
   EN: Overused Whetstone
   PL: Wytarty Kamień do Ostrzenia

953. [AI · desc] 참격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 세븐 협회 소속 인격은 관통, 타격 기본 공격 스킬에도 효과 적용\n\n스테이지 시작 시, 세븐 협회 소속 인격이 (자신을 제외한 다른 세븐 협회 소속 인격 수/2)만큼 합 위력 증가 얻음 (버림하여 처리, 최대 2).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9194].desc
   EN: When winning a Clash with a Slash Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Seven Association Identities: above effect applies to Pierce and Blunt Base Attack Skills as well\n\nEncounter Start: Seven Association Identities gain (# of other Seven Association Identities / 2) Clash Power Up (rounded down; max 2)
   PL: Przy wygranej Starciu Umiejętnością podstawową ataku Cięcia nakłada 2 Spadek Poziomu Obrony na wroga na następną turę (1 raz na turę na Tożsamość; nie nakłada się na tego samego wroga).\n- Tożsamości Stowarzyszenia Seven: efekt stosuje się również przy Umiejętnościach podstawowych ataku Kłucia i Uderzenia\n\nNa początku walki Tożsamości Stowarzyszenia Seven zyskują Wzrost Mocy Starcia w wysokości (liczba innych Tożsamości Stowarzyszenia Seven/2) (w dół; maks. 2).

954. [AI · name] 짧은 케인 소드
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9194].name
   EN: Short Cane Sword
   PL: Krótka Laska-Miecz

955. [AI · desc] 참격 유형인 스킬 1의 합 위력 +1, 적중 시 공격 레벨 감소 2 부여.\n- 흑운회 소속 인격은 효과가 변경되어, 참격 유형인 모든 기본 공격 스킬에 효과 적용\n\n흑운회 소속 인격이 턴 시작 시 위력 증가 1을 얻음. 기본 공격 스킬을 사용하여 적중 시 출혈 위력, 출혈 횟수를 부여할 때마다 호흡 위력 1 얻음 (인격 별로 턴 당 최대 4).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9195].desc
   EN: Slash Attack Type Skill 1: Clash Power +1, inflict 2 Offense Level Down On Hit.\n- For Kurokumo Clan Identities: the above effects apply to all Slash Attack Type Base Attack Skills instead\n\nTurn Start: Kurokumo Clan Identities gain 1 Power Up; when inflicting Bleed Potency or Count On Hit with a Base Attack Skill, gain 1 Poise Potency (4 times per turn per Identity)
   PL: Umiejętność 1 typu Cięcia zyskuje Moc Starcia +1 i nakłada przy trafieniu 2 Spadek Poziomu Ataku.\n- Tożsamości Klanu Kurokumo: efekt stosuje się zamiast tego przy wszystkich Umiejętnościach podstawowych ataku typu Cięcia\n\nNa początku tury Tożsamości Klanu Kurokumo zyskują Wzrost Mocy 1; za każde nałożenie Krwawienia przy trafieniu Umiejętnością podstawową ataku zyskuje 1 Moc Oddechu (maks. 4 na turę na Tożsamość).

956. [AI · name] 구름무늬 호리병
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9195].name
   EN: Cloudpattern Gourd Bottle
   PL: Kolba z Wzorem Obłoków

957. [AI · desc] 참격 기본 공격 스킬의 합 위력 +2. 전투 시작 시, 자신을 제외하고 이번 턴에 참격 기본 공격 스킬을 사용하는 인격 수만큼 [AttackUp] 얻음 (최대 3).\n\n보유한 모든 기본 공격 스킬이 참격 유형인 아군이 턴 시작 시 [SlashDamageUp] 2 얻음 (강화되거나 특수 발동하는 경우 제외).\n\n가드 스킬 사용 시 (강화 방어 제외), [Protection] 1, [DefenseUp] 3 얻음 (인격 별로 턴 당 1회). 아군 인격이 이번 턴 동안 적에게 단일 대상 공격 스킬로 적중당하여 체력 또는 보호막 피해를 2회 받을 때마다 다음 턴에 [DefenseUp] 1 얻음 (최대 3)\n\n츠바이 협회 소속 인격이 턴 시작 시 [Enhancement] 2, [SlashResultUp] 1 얻고 자신을 제외한 다른 츠바이 협회 소속 인격 수만큼 [DefenseUp] 2 얻음 (최대 8)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9196].desc
   EN: Slash Base Attack Skills gain Clash Power +2. On Combat Start, gain [AttackUp] equal to the number of Identities who are using Slash base Attack Skills this turn. (max 3)\n\nAllies with Slash Attack Type for all of their base Attack Skills gain 2 [SlashDamageUp] at Turn Start. (except for Empowered Skills or Skills that need unique conditionals)\n\nWhen using Guard(except Power Guard), gain 1 [Protection] and 3 [DefenseUp] (once per Identity per turn). When, in a single turn, an allied Identity takes 2 instances of HP or Shield HP damage by getting attacked by enemy's single-target Attack Skill, gain 1 [DefenseUp] next turn (max 3)\n\nAt Turn Start, Zwei Association Identities gain 2 [Enhancement] and 1 [SlashResultUp]; then, gain 2 [DefenseUp] for every other Zwei Association Identity (max 8)
   PL: Umiejętności podstawowe ataku Cięcia zyskują Moc Starcia +2. Na początku walki zyskuje [AttackUp] w liczbie równej liczbie Tożsamości używających Umiejętności podstawowych ataku Cięcia w tej turze (maks. 3).\n\nSojusznicy, których wszystkie Umiejętności podstawowe ataku są typu Cięcia, zyskują na początku tury 2 [SlashDamageUp] (z pominięciem Umiejętności wzmocnionych lub wymagających specjalnych warunków).\n\nPrzy użyciu Gardy (z pominięciem Wzmocnionej Gardy) zyskuje 1 [Protection] i 3 [DefenseUp] (1 raz na turę na Tożsamość). Za każde 2 razy otrzymane od wroga obrażenia HP lub Tarczy Umiejętnością ataku w pojedynczy cel przez sojusznika w tej turze zyskuje 1 [DefenseUp] na następną turę (maks. 3)\n\nTożsamości Stowarzyszenia Zwei zyskują na początku tury 2 [Enhancement], 1 [SlashResultUp] oraz 2 [DefenseUp] za każdą inną Tożsamość Stowarzyszenia Zwei (maks. 8)

958. [AI · name] 깨어진 대검
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9196].name
   EN: Broken Greatsword
   PL: Złamany Wielki Miecz

959. [AI · desc] [편성 3번 인격 전용 효과]\n\n관통 스킬 공격 레벨 +(보유한 관통 기본 공격 스킬 수) (동일한 스킬은 하나로 계산, 최대 3).\n\n[Agility]을 3 이상 보유한 상태에서 적 공격 시, 관통 피해량 +(10+보유한 [Agility] 값 x 3)% (최대 25%).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9197].desc
   EN: [Effects apply only to the #3 Deployed Identity]\n\nPierce Skills gain +(# of Pierce Base Attack Skills) Offense Level. (same Skills don't count twice; max 3)\n\nAt 3+ [Agility]: when attacking an enemy, deal +(10 + ([Agility] on self x 3))% more Pierce damage (max 25%).
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #3]\n\nUmiejętności Kłucia zyskują Poziom Ataku +(liczba Umiejętności podstawowych ataku Kłucia) (identyczne Umiejętności liczone jako jedna; maks. 3).\n\nPrzy [Agility] co najmniej 3 przy atakowaniu wroga zadaje +(10+wartość [Agility] x 3)% więcej obrażeń Kłucia (maks. 25%).

960. [AI · name] 고탄성강 신발
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9197].name
   EN: High-tensility Shoes
   PL: Buty o Dużej Wytrzymałości

961. [AI · desc] 관통 기본 공격 스킬로 합 승리 후 적중 시, 대상 적에게 다음 턴에 속박 1 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 섕크 협회 소속 인격은 효과가 추가되어 다음 턴에 신속 1 얻음 (인격 별로 턴 당 1회)\n\n섕크 협회 소속 인격이 각 자신이 부여하는 결투 선포, 점혈 또는 집중 공격을 보유한 적(환상체일 경우, 부위)에게 기본 공격 스킬을 사용하여 합 승리 후 적중 시, 호흡 위력 2 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9198].desc
   EN: On Hit after winning a Clash with a Pierce Base Attack Skill, inflict 1 Bind against the target next turn. (once per turn per Identity; does not stack against the same enemy)\n- For Cinq Association Identities: gain 1 Haste next turn as well.\n\nWhen a Cinq Association Identity uses a Base Attack Skill to win a Clash against targets(for Abnormalities, Parts) with 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 2 Poise Potency On Hit (once per turn per Identity)
   PL: Przy trafieniu po wygranej Starciu Umiejętnością podstawową ataku Kłucia nakłada 1 Spętanie na wroga na następną turę (1 raz na turę na Tożsamość; nie nakłada się na tego samego wroga).\n- Tożsamości Stowarzyszenia Cinq: dodatkowo zyskują 1 Pośpiech na następną turę (1 raz na turę na Tożsamość)\n\nTożsamości Stowarzyszenia Cinq zyskują 2 Moc Oddechu przy wygranej Starciu i trafieniu Umiejętnością podstawową ataku wroga (w przypadku Anomalii — Partii) posiadającego ich Wyzwanie na Pojedynek, Punkt Witalny lub Atak Skupiony (1 raz na turę na Tożsamość).

962. [AI · name] 증명의 깃털
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9198].name
   EN: Plume of Proof
   PL: Pióro Dowodu

963. [AI · desc] 관통 유형인 스킬 2의 공격 레벨 +2, 코인 수가 2개 이하인 경우에는 효과가 강화되어 공격 레벨 +2, 합 위력 +(2/코인 수).\n- 기술해방연합 소속 인격은 효과가 변경되어, 관통 유형인 모든 기본 공격 스킬에 효과 적용\n\n기술해방연합 소속 인격이 턴 시작 시 자신이 보유한 부정적인 효과 수만큼 [AttackUp]를 얻음 (최대 3).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9199].desc
   EN: Pierce Attack Type Skill 2: Offense Level +2; if the Skill has 2 Coins or fewer, Offense Level +2 and Clash Power (2/# of Coins) instead.\n- For Technology Liberation Alliance Identities: above effect applies to all Pierce Attack Type Base Attack Skills\n\nTurn Start: Technology Liberation Alliance Identities gain (# of negative effects on self) [AttackUp]. (max 3)
   PL: Umiejętność 2 typu Kłucia zyskuje Poziom Ataku +2; przy 2 monetach lub mniej efekt jest wzmocniony: Poziom Ataku +2 i Moc Starcia +(2/liczba monet).\n- Tożsamości Sojuszu Wyzwolenia Technologii: efekt zmienia się i stosuje do wszystkich podstawowych Umiejętności ataku typu Kłucia\n\nNa początku tury Tożsamości Sojuszu Wyzwolenia Technologii zyskują [AttackUp] w liczbie równej liczbie posiadanych ujemnych efektów (maks. 3).

964. [AI · name] 튿어진 소매
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9199].name
   EN: Torn Hems
   PL: Podarte Rękawy

965. [AI · desc] 관통 기본 공격 스킬의 합 위력 +2. 전투 시작 시, 자신을 제외하고 이번 턴에 관통 기본 공격 스킬을 사용하는 인격 수만큼 [AttackUp] 얻음 (최대 3).\n\n보유한 모든 기본 공격 스킬이 관통 유형인 아군이 턴 시작 시 [PenetrateDamageUp] 2 얻음 (강화되거나 특수 발동하는 경우 제외).\n\n회피 스킬 위력 +2. 아군 인격이 이번 턴 동안 회피를 2회 성공할 때마다 다음 턴에 [AttackDmgUp] 1 얻음 (최대 3).\n\n섕크 협회 소속 인격이 턴 시작 시 [PenetrateResultUp] 1, [PenetrateDamageUp] 2 얻음. 섕크 협회 소속 인격이 본인이 부여한 결투 선포, 점혈 또는 집중 공격을 보유한 적에게 기본 스킬로 공격 적중 시 피해를 입혔다면, 다음 턴에 [PenetrateDamageUp] 2, [Agility] 1 얻음 (인격 별로 턴 당 1회).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].desc
   EN: Pierce Base Attack Skills gain Clash Power +2. On Combat Start, gain [AttackUp] equal to the number of Identities who are using Pierce base Attack Skills this turn. (max 3)\n\nAllies with Pierce Attack Type for all of their base Attack Skills gain 2 [PenetrateDamageUp] at Turn Start. (except for Empowered Skills or Skills that need unique conditionals)\n\nEvade Skill Power +2. Every time an allied Identity successfully Evades 2 times within a single turn, they gain 1 [AttackDmgUp] next turn (max 3)\n\nAt Turn Start, Cinq Association Identities gain 1 [PenetrateResultUp] and 2 [PenetrateDamageUp]; if a Cinq Association Identity, using Base Skills to attack, dealt damage On Hit against an enemy inflicted by their 'Declared Duel', 'Nerve Strike', or 'Focused Attack', gain 2 [PenetrateDamageUp] and 1 [Agility] next turn. (once per Identity per turn)
   PL: Moc Starcia podstawowych Umiejętności ataku Kłucia +2. Na początku walki zyskuje [AttackUp] w liczbie równej liczbie Tożsamości używających podstawowych Umiejętności ataku Kłucia w tej turze (maks. 3).\n\nSojusznicy, których wszystkie podstawowe Umiejętności ataku są typu Kłucia, zyskują na początku tury 2 [PenetrateDamageUp] (z pominięciem Umiejętności wzmocnionych lub wymagających specjalnych warunków).\n\nMoc Umiejętności Uniku +2. Za każde 2 udane Uniki sojuszniczej Tożsamości w tej turze zyskuje ona 1 [AttackDmgUp] na następną turę (maks. 3).\n\nTożsamości Stowarzyszenia Cinq zyskują na początku tury 1 [PenetrateResultUp] i 2 [PenetrateDamageUp]. Przy trafieniu podstawową Umiejętnością wroga posiadającego Wyzwanie na Pojedynek, Punkt Witalny lub Atak Skupiony nałożone przez tę Tożsamość, jeżeli zadano obrażenia, zyskuje ona 2 [PenetrateDamageUp] i 1 [Agility] na następną turę (1 raz na turę na Tożsamość).

966. [AI · name] 듀엘교본 3권
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].name
   EN: Dueling Manual Book 3
   PL: Podręcznik Pojedynków Tom 3

967. [AI · desc] [편성 3번 인격 전용 효과]\n\n타격 스킬 공격 레벨 +(보유한 타격 기본 공격 스킬 수) (동일한 스킬은 하나로 계산, 최대 3).\n\n스킬을 사용하여 적 공격 시 다른 스킬을 [Discard]하였다면, 타격 피해량 +(10+버린 스킬의 등급 x5)% (가장 높은 등급으로 계산, 최대 25%).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9201].desc
   EN: [Effects apply only to the #3 Deployed Identity]\n\nBlunt Skills gain (# of Blunt Base Attack Skills) Offense Level. (same Skills don't count twice; max 3)\n\nWhen using a Skill to attack an enemy, if a different Skill was [Discard]ed, deal +(10 + (rank of the Discarded Skill x 5))% more Blunt damage. (if multiple were discarded, take the highest value; max 25%)
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #3]\n\nUmiejętności Uderzenia zyskują Poziom Ataku równy liczbie posiadanych podstawowych Umiejętności ataku Uderzenia (te same Umiejętności liczone raz; maks. 3).\n\nGdy przy ataku na wroga Umiejętnością odrzucono inną Umiejętność [Discard], zadaje +(10+Ranga odrzuconej Umiejętności x 5)% obrażeń Uderzenia (liczone wg najwyższej rangi; maks. 25%).

968. [AI · name] 차원분리수거함
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9201].name
   EN: Dimensional Recycle Bin
   PL: Wymiarowy Kosz Segregacyjny

969. [AI · desc] 타격 기본 공격 스킬로 합 승리 시, 대상 적에게 다음 턴에 방어 레벨 감소 2 부여 (인격 별로 턴 당 1회, 동일한 적에게 중첩 불가).\n- 디에치 협회 소속 인격은 참격, 관통 기본 공격 스킬에도 효과가 적용되고 방어 레벨 감소 1 추가로 부여\n\n디에치 협회 소속 인격이 버림 스킬을 사용하여 자신의 스킬을 버렸다면, 다음 턴 시작 시 버린 스킬의 등급만큼 공격 레벨 증가 얻음 (가장 높은 등급으로 계산, 최대 3).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9202].desc
   EN: When winning a Clash with a Blunt Base Attack Skill, inflict 2 Defense Level Down next turn against the target. (once per turn per Identity; effect cannot stack against the same enemy)\n- For Dieci Association Identities: above effect applies to Slash and Pierce Base Attack Skills as well; inflict 1 additional Defense Level Down\n\nIf a Dieci Association Identity Discarded their own Skill using a Discard Skill, gain (rank of the Discarded Skill) Offense Level Up at the next Turn Start. (if multiple are discarded, take the highest value; max 3)
   PL: Przy wygranej Starciu podstawową Umiejętnością ataku Uderzenia nakłada na cel 2 Spadku Poziomu Obrony na następną turę (1 raz na turę na Tożsamość; nie kumuluje się na tym samym wrogu).\n- Tożsamości Stowarzyszenia Dieci: efekt stosuje się również do podstawowych Umiejętności ataku Cięcia i Kłucia oraz nakłada dodatkowo 1 Spadek Poziomu Obrony\n\nJeżeli Tożsamość Stowarzyszenia Dieci odrzuciła własną Umiejętność Umiejętnością Odrzucenia, na początku następnej tury zyskuje Wzrost Poziomu Ataku równy Rangi odrzuconej Umiejętności (liczone wg najwyższej rangi; maks. 3).

970. [AI · name] 포켓 암기 노트
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9202].name
   EN: Pocket Flashcards
   PL: Kieszonkowe Fiszki

971. [AI · desc] 타격 유형인 스킬 1, 스킬 2의 공격 레벨 +(코인 수-1) (최대 2)\n- 버림 효과가 있는 스킬일 경우 효과가 강화되어, 공격 레벨 +(코인 수) (최대 4)\n\n버림 스킬을 사용하여 자신의 스킬을 버렸다면, 다음 턴 시작 시 피해량 증가 1, 버린 스킬의 등급만큼 공격 레벨 증가 얻음 (인격 별로 턴 당 1회 적용되며 가장 높은 등급으로 계산, 최대 3).\n- 타격 유형 스킬을 버렸다면 효과가 강화되어, 타격 피해량 증가 1 추가로 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9203].desc
   EN: Blunt Attack Type Skill 1 & 2: Offense Level +(# of Coins - 1) (max 2)\n- Skills with Discard effects gain Offense Level +(# of Coins) instead (max 4)\n\nIf a unit used a Discard Skill to discard their Skill, gain 1 Damage Up and (rank of the Discarded Skill) Offense Level Up. (once per turn per Identity; if multiple were discarded, take the highest value; max 3)\n- If a Blunt Attack Type Skill was Discarded, gain 1 Blunt DMG Up as well
   PL: Umiejętności 1 i 2 typu Uderzenia: Poziom Ataku +(liczba monet-1) (maks. 2)\n- Umiejętności z efektem Odrzucenia: zamiast tego Poziom Ataku +(liczba monet) (maks. 4)\n\nGdy jednostka odrzuci własną Umiejętność Umiejętnością Odrzucenia, na początku następnej tury zyskuje 1 Wzrost Obrażeń i Wzrost Poziomu Ataku równy Rangi odrzuconej Umiejętności (1 raz na turę na Tożsamość; liczone wg najwyższej rangi; maks. 3).\n- Jeżeli odrzucono Umiejętność typu Uderzenia, dodatkowo zyskuje 1 Wzrost Obrażeń Uderzenia

972. [AI · name] 차원지각변환체
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9203].name
   EN: Dimensional Perception Modifier
   PL: Wymiarowy Modyfikator Percepcji

973. [AI · desc] 타격 기본 공격 스킬의 합 위력 +2. 전투 시작 시, 자신을 제외하고 이번 턴에 타격 기본 공격 스킬을 사용하는 인격 수만큼 [AttackUp] 얻음 (최대 3).\n\n보유한 모든 기본 공격 스킬이 타격 유형인 아군이 턴 시작 시 [HitDamageUp] 2 얻음 (강화되거나 특수 발동하는 경우 제외).\n\n반격 스킬 사용 시 (강화 반격 제외), 최대 체력의 7.5%만큼 보호막을 얻고 피해량 +20%. 반격 스킬 사용 중 피격 시 피해로 흐트러지지 않음 (인격 별로 전투당 1회).\n\n중지 소속 인격이 턴 시작 시 [HitResultUp] 1, [Endurance] 2 얻음. 중지 소속 인격이 반격 스킬 사용 시, 위의 반격 스킬 강화 효과가 전투당 2회 발동하고 반격 스킬의 피해량이 +40%로 강화됨.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].desc
   EN: Blunt Base Attack Skills gain Clash Power +2. On Combat Start, gain [AttackUp] equal to the number of Identities who are using Blunt base Attack Skills this turn. (max 3)\n\nAllies with Blunt Attack Type for all of their base Attack Skills gain 2 [HitDamageUp] at Turn Start. (except for Empowered Skills or Skills that need unique conditionals)\n\nWhen using a Counter Skill(except Power Counters), gain 7.5% of this unit's max HP as Shield HP and deal +20% damage. Cannot be Staggered by damage when using a Counter Skill (once per Identity per Encounter)\n\nAt Turn Start, The Middle Identities gain 1 [HitResultUp] and 2 [Endurance]; when The Middle Identity uses a Counter Skill, the above Counter Skill enhancement activates twice per Encounter and deals +40% damage instead.
   PL: Umiejętności podstawowe ataku Uderzenia zyskują Moc Starcia +2. Na początku walki zyskuje [AttackUp] w liczbie równej liczbie Tożsamości używających Umiejętności podstawowych ataku Uderzenia w tej turze (maks. 3).\n\nSojusznicy, których wszystkie Umiejętności podstawowe ataku są typu Uderzenia, zyskują na początku tury 2 [HitDamageUp] (z pominięciem Umiejętności wzmocnionych lub wymagających specjalnych warunków).\n\nPrzy użyciu Umiejętności Kontry (z pominięciem Wzmocnionej Kontry) zyskuje Tarczę równą 7.5% Maks. HP i zadaje +20% obrażeń. Przy otrzymaniu obrażeń podczas używania Umiejętności Kontry nie ulega Oszołomieniu (1 raz na walkę na Tożsamość).\n\nTożsamości frakcji Środkowego zyskują na początku tury 1 [HitResultUp] i 2 [Endurance]. Przy użyciu Umiejętności Kontry przez Tożsamości frakcji Środkowego powyższy efekt wzmocnienia Kontry uruchamia się 2 razy na walkę, a obrażenia Kontry są wzmocnione do +40%.

974. [AI · desc] 1등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9991].desc
   EN: Counts as a Tier 1 E.G.O Gift. Can be sold at a Shop or be used as an ingredient for Fusion.
   PL: Liczy się jako Dar E.G.O 1. stopnia; można ją sprzedać w Sklepie lub użyć jako składnika Fuzji.

975. [AI · name] 어두운 잔영
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9991].name
   EN: Dark Vestige
   PL: Ciemna Pozostałość

976. [AI · desc] 2등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9992].desc
   EN: Counts as a Tier 2 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako Dar E.G.O 2. stopnia; można ją sprzedać w Sklepie lub użyć jako składników Fuzji.

977. [AI · name] 아스라한 잔영
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9992].name
   EN: Faint Vestige
   PL: Znikoma Pozostałość

978. [AI · desc] 3등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9993].desc
   EN: Counts as a Tier 3 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako Dar E.G.O 3. stopnia; można ją sprzedać w Sklepie lub użyć jako składników Fuzji.

979. [AI · name] 빛나는 잔영
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9993].name
   EN: Twinkling Vestige
   PL: Migocząca Pozostałość

980. [AI · desc] 4등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9994].desc
   EN: Counts as a Tier 4 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako Dar E.G.O 4. stopnia; można ją sprzedać w Sklepie lub użyć jako składników Fuzji.

981. [AI · name] 찬란한 잔영
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9994].name
   EN: Brilliant Vestige
   PL: Olśniewająca Pozostałość

982. [AI · desc] 5등급 E.G.O 기프트로 취급되며, 상점에서 판매하거나 합성에서 재료로 사용할 수 있다.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9995].desc
   EN: Counts as a Tier 5 E.G.O Gift. Can be sold at a Shop or be used as ingredients for Fusion.
   PL: Liczy się jako Dar E.G.O 5. stopnia; można ją sprzedać w Sklepie lub użyć jako składników Fuzji.

983. [AI · name] 달의 잔영
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9995].name
   EN: Lunar Vestige
   PL: Księżycowa Pozostałość

984. [AI · desc] 턴 종료시, [Combustion] 횟수를 3 이상 보유한 적이 [Combustion]을 1회 더 발동함 ([Combustion] 횟수 1 감소)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9156].desc
   EN: Turn End: enemies with 3+ [Combustion] Count activates [Combustion] one more time (reduce [Combustion] Count by 1)
   PL: Na koniec tury wrogowie z co najmniej 3 Licznikami [Combustion] wywołują [Combustion] 1 dodatkowy raz (Liczniki [Combustion] maleją o 1)

985. [AI · name] 만년 화롯불
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9156].name
   EN: Decamillennial Hearthflame
   PL: Ognisko 10 000 Lat

986. [AI · desc] 턴 시작 시, [Combustion] 및 특수 화상을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n스킬(E.G.O 스킬 포함) 적중 시 대상의 [Combustion] 횟수가 3 이상이면, 대상의 [Combustion]을 1회 발동함. ([Combustion] 횟수 1 감소, 스킬당 1회 발동)\n\n턴 종료시, [Combustion] 횟수를 3 이상 보유한 적이 [Combustion]을 1회 더 발동함 ([Combustion] 횟수 1 감소)\n\n[Combustion] 상태인 적이 사망하였을 경우(환상체일 경우, 본체 사망 시), 남은 [Combustion] 위력 수치만큼을 다음 턴 시작 시 [Combustion] 위력 수치가 제일 적은 적 중 하나에게 부여.\n\n턴 시작 시 [Combustion] 상태인 적에게 이번 턴 동안 [AttackDown] 4 부여\n\n[Combustion]을 보유한 적이 사망하였을 경우, 다음 턴 시작시, [Combustion] 부여 스킬을 보유한 아군 (사망한 적의 [Combustion] 위력/15)명이 [AttackDmgUp] 2 얻음. (턴 당 1회 발동)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Combustion] or 'Unique Burn'. (except E.G.O Skills; except Backup Units)\n\nOn Hit with a Skill(including E.G.O Skills): if the target has 3+ [Combustion] Count, activate [Combustion] once on the target. (target loses 1 [Combustion] Count; activates once per Skill)\n\nTurn End: targets with 3+ [Combustion] Count activates [Combustion] one more time (target loses 1 [Combustion] Count)\n\nIf a target with [Combustion] is defeated(for Abnormalities, when the Core is defeated), inflict its remaining [Combustion] Potency to one of the enemies with the least [Combustion] Potency at the next Turn Start.\n\nTurn Start: for this turn, inflict 4 [AttackDown] to enemies with [Combustion]\n\nIf a target with [Combustion] is defeated, at the next Turn Start, (defeated enemy's [Combustion] Potency / 15) allies with Skills that inflict [Combustion] gain 2 [AttackDmgUp]. (once per turn)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające [Combustion] lub Szczególne Podpalenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nPrzy trafieniu Umiejętnością (z wliczeniem Umiejętności E.G.O), jeżeli cel ma co najmniej 3 Liczniki [Combustion], wywołuje [Combustion] na celu 1 raz (Liczniki [Combustion] maleją o 1; wywoływane 1 raz na Umiejętność)\n\nNa koniec tury wrogowie z co najmniej 3 Licznikami [Combustion] wywołują [Combustion] 1 dodatkowy raz (Liczniki [Combustion] maleją o 1)\n\nGdy ginie wróg w stanie [Combustion] (w przypadku Anomalii — śmierć korpusu), na początku następnej tury nakłada Moc [Combustion] równą pozostałej Mocy [Combustion] na 1 wroga z najniższą Mocą [Combustion]\n\nNa początku tury nakłada 4 [AttackDown] na wrogów w stanie [Combustion] na czas tej tury\n\nGdy ginie wróg z [Combustion], na początku następnej tury (liczba pozostałej Mocy [Combustion] pokonanego wroga/15) sojuszników z Umiejętnościami nakładającymi [Combustion] zyskuje 2 [AttackDmgUp] (1 wywołanie na turę)

987. [AI · name] 훔쳐온 불꽃
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].name
   EN: Purloined Flame
   PL: Ukradziony Płomień

988. [AI · desc] 아군이 합 승리 시, 적의 [Laceration]을 1회 발동시키고, [Laceration] 횟수 1 감소 (턴 당 3회 발동)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9160].desc
   EN: On ally Clash Win: activate the enemy's [Laceration] once and reduce [Laceration] Count by 1 (3 times per turn)
   PL: Przy wygranej Starciu sojusznika wywołuje [Laceration] wroga 1 raz, a Liczniki [Laceration] maleją o 1 (3 razy na turę)

989. [AI · name] 찢어진 피주머니
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9160].name
   EN: Ruptured Blood Sac
   PL: Rozdarty Worek Krwi

990. [AI · desc] 턴 시작 시, [Laceration] 및 특수 출혈을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n아군이 합 승리 시, 적의 [Laceration]을 1회 발동시키고, [Laceration] 횟수 1 감소 (아군 1명당 턴 당 1회)\n\n적이 [Laceration] 피해로 흐트러질 수 있으며, 적이 합 진행 중 [Laceration] 피해로 흐트러지면, 적의 남은 코인 수만큼 [Laceration]을 발동시키고, 발동한 횟수만큼 [Laceration] 횟수 감소 \n\n모든 적이 [Laceration]이 부여되어 있으면 방어 레벨 2 감소. 턴 종료 시 ([Laceration]이 발동한 횟수 X 2)만큼 다음 턴에 [DefenseDown]를 얻음 (최대 20)\n\n스킬 효과로 [Laceration] 위력 또는 특수 출혈을 부여할 때마다 대상에게 [Laceration] 위력 3, [Laceration] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Laceration] or 'Unique Bleed'. (except E.G.O Skills; except Backup Units)\n\nOn ally Clash Win: activate the enemy's [Laceration] once and reduce [Laceration] Count by 1 (once per turn for each ally)\n\nEnemies become Staggerable by [Laceration] Damage; if an enemy gets Staggered due to [Laceration] damage mid-Clash, activate [Laceration] (# of remaining enemy Coins) times and reduce [Laceration] Count by (# of [Laceration] activations)\n\nIf all enemies have [Laceration], they lose 2 Defense Levels. At Turn End, inflict (# of [Laceration] activations x 2) [DefenseDown] next turn (max 20)\n\nWhen inflicting [Laceration] Potency or 'Unique Bleed' with Skill effects, inflict 3 [Laceration] Potency and +1 [Laceration] Count on the target
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające [Laceration] lub Szczególne Krwawienie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nPrzy wygranej Starciu sojusznika wywołuje [Laceration] wroga 1 raz, a Liczniki [Laceration] maleją o 1 (1 raz na turę na sojusznika)\n\nWrogowie mogą ulegać Oszołomieniu od obrażeń [Laceration]; jeżeli wróg ulega Oszołomieniu od obrażeń [Laceration] w trakcie Starcia, wywołuje [Laceration] tyle razy, ile wynosi liczba pozostałych monet wroga, a Liczniki [Laceration] maleją o liczbę wywołań\n\nJeżeli wszyscy wrogowie mają nałożone [Laceration], ich Poziom Obrony maleje o 2. Na koniec tury zyskują (liczba wywołanych [Laceration] x 2) [DefenseDown] na następną turę (maks. 20)\n\nZa każde nałożenie Mocy [Laceration] lub Szczególnego Krwawienia efektem Umiejętności nakłada na cel 3 Moc [Laceration] i 1 Licznik [Laceration]

991. [AI · name] 출혈성 쇼크
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].name
   EN: Hemorrhagic Shock
   PL: Wstrząs Krwotoczny

992. [AI · desc] [Vibration] 횟수를 소모한 스킬로 합 승리시, 대상에게 [Vibration]이 없다면 대상의 [Vibration] 횟수 2 증가.\n\n해당 공격 스킬을 포함하여 나태 공명 3 이상이면, 대신 대상의 [Vibration] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9163].desc
   EN: When winning a Clash with a Skill that consumed [Vibration] Count: if the target does not have [Vibration], inflict +2 [Vibration] Count\n\nAt 3+ Sloth Reson. including this Skill, inflict +3 [Vibration] Count instead
   PL: Przy wygranej Starciu Umiejętnością zużywającą Liczniki [Vibration], jeżeli cel nie ma [Vibration], zwiększa Liczniki [Vibration] celu o 2.\n\nPrzy Rezonansie Lenistwa 3 lub wyższym (z wliczeniem tej Umiejętności), zamiast tego zwiększa Liczniki [Vibration] celu o 3

993. [AI · name] 보석 진동자
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9163].name
   EN: Gemstone Oscillator
   PL: Oscylator z Klejnotu

994. [AI · desc] 턴 시작 시, 자신의 [Vibration] 횟수가 8 이상이면 합 위력 +1\n\n자신의 [Vibration] 횟수를 소모하는 스킬로 적을 처치하거나 흐트러짐 상태로 만들었으면, (소모한 [Vibration] 횟수 / 4)만큼 자신의 [Vibration] 횟수 증가 (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].desc
   EN: Turn Start: at 8+ [Vibration] Count, Clash Power +1\n\nWhen defeating or Staggering an enemy with a Skill that consumes [Vibration] Count on self: gain +([Vibration] Count consumed / 4) [Vibration] Count (once per Skill)
   PL: Na początku tury przy co najmniej 8 Licznikach [Vibration] Moc Starcia +1\n\nGdy pokona wroga lub oszołomi go Umiejętnością zużywającą własne Liczniki [Vibration], zwiększa własne Liczniki [Vibration] o (zużyte Liczniki [Vibration]/4) (1 raz na Umiejętność)

995. [AI · name] 흔들리는 술통
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].name
   EN: Wobbling Keg
   PL: Chwiejna Beczka

996. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외. 인격이 스스로 [Vibration] 횟수를 얻는 경우에는 발동 x)\n\n자신의 [Vibration] 횟수를 소모한 스킬로 합 승리시, 대상에게 [Vibration] 이 없다면 대상의 [Vibration] 횟수 3 증가\n\n턴 시작 시 합 위력이 (자신의 [Vibration] 횟수/5)만큼 증가. (최대 3)\n\n자신의 [Vibration] 횟수를 소모하는 스킬을 사용했을 때, 적 처치 혹은 흐트러짐 상태로 만들경우 (소모한 [Vibration] 횟수 / 2)만큼 자신의 [Vibration] 횟수 증가  (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9166].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency or Count. (except E.G.O Skills; except Backup Units)\n(If an Identity only has Attack Skills that gain [Vibration] Count on self, this E.G.O Gift does not activate for them)\n\nWhen winning a Clash with a Skill that consumed [Vibration] Count on self: if the target does not have [Vibration], inflict +3 [Vibration] Count\n\nTurn Start: gain Clash Power +([Vibration] Count on self / 5) (max 3)\n\nWhen using a Skill that consumes [Vibration] Count on self: if the target is defeated or Staggered, gain +([Vibration] Count consumed / 2) [Vibration] Count (once per Skill)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration] lub Liczniki [Vibration], Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych; nie uruchamia się dla Tożsamości zyskujących same Liczniki [Vibration])\n\nPrzy wygranej Starciu Umiejętnością zużywającą własne Liczniki [Vibration], jeżeli cel nie ma [Vibration], zwiększa Liczniki [Vibration] celu o 3\n\nNa początku tury Moc Starcia rośnie o (własne Liczniki [Vibration]/5) (maks. 3)\n\nPrzy użyciu Umiejętności zużywającej własne Liczniki [Vibration], gdy pokona wroga lub oszołomi go, zwiększa własne Liczniki [Vibration] o (zużyte Liczniki [Vibration]/2) (1 raz na Umiejętność)

997. [AI · name] 진원점
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9166].name
   EN: Epicenter
   PL: Epicentrum

998. [AI · desc] 턴 시작 시, [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외. 인격이 스스로 [Vibration] 횟수를 얻는 경우에는 발동 x)\n\n[Vibration] 위력 또는 [Vibration] 횟수를 부여하거나 자신의 [Vibration] 횟수를 소모하는 스킬로 합 승리 시 남은 코인만큼 대상에게 [Vibration] 위력 부여. 자신의 진동 횟수 증가 (스킬당 자신의 진동 횟수 최대 3 증가). 대상에게 [Vibration]이 없으면, 대상의 [Vibration] 횟수 3 증가.\n\n턴 시작 시 [ParryingResultUp]를 1 + (자신의 [Vibration] 횟수/5)만큼 얻음. (최대 3)\n\n자신의 [Vibration] 횟수를 소모하는 스킬을 사용했을 때, 적 처치 혹은 흐트러짐 상태로 만들경우 (소모한 [Vibration] 횟수 / 2)만큼 자신의 [Vibration] 횟수 증가 (스킬당 1회)\n\n스킬의 피해량 +(자신이 소모한 [Vibration] 횟수 + 적이 보유한 [Vibration] 위력 + 5)% (E.G.O 스킬 제외, 최대 50%)\n대상에게 [VibrationNesting]이 있을 때, 그 대상에게 중첩되지 않은 유형의 [Vibration]으로 [Switch_Vibration], [FusionVibration]을 사용하면, 턴 종료 시 대상이 보유한 [VibrationNesting]을 다음 턴까지 연장함
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n(If an Identity only has Attack Skills that gain [Vibration] Count on self, this E.G.O Gift does not activate for them)\n\nWhen winning a Clash with a Skill that inflicts [Vibration] Potency or Count, or consumes [Vibration] Count on self: inflict (# of remaining Coins) [Vibration] Potency against the target and gain (# of remaining Coins) Tremor Count (max +3 Tremor Count gained per Skill). If the target does not have [Vibration], inflict +3 [Vibration] Count\n\nTurn Start: gain (1 + ([Vibration] Count on self / 5)) [ParryingResultUp]. (max 3)\n\nWhen using a Skill that consumes [Vibration] Count on self: when defeating or Staggering a target, gain ([Vibration] Count consumed / 2) [Vibration] Count (once per Skill)\n\nSkills deal +([Vibration] consumed on self + [Vibration] Potency on the enemy + 5)% damage (except E.G.O Skills; max 50%)\nWhen the target has [VibrationNesting], when triggering either [Switch_Vibration] or [FusionVibration] against the enemy with a type of [Vibration] they don't have in their [VibrationNesting], extend the [VibrationNesting] on target at Turn End to the next turn
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych; nie uruchamia się dla Tożsamości zyskujących same Liczniki [Vibration])\n\nPrzy wygranej Starciu Umiejętnością nakładającą Moc [Vibration] lub Liczniki [Vibration] albo zużywającą własne Liczniki [Vibration] nakłada na cel Moc [Vibration] równą pozostałym monetom; zwiększa własne Liczniki Wstrząsu (maks. +3 Liczników Wstrząsu na Umiejętność). Jeżeli cel nie ma [Vibration], zwiększa Liczniki [Vibration] celu o 3.\n\nNa początku tury zyskuje 1 [ParryingResultUp] + (własne Liczniki [Vibration]/5) (maks. 3)\n\nPrzy użyciu Umiejętności zużywającej własne Liczniki [Vibration], gdy pokona wroga lub oszołomi go, zwiększa własne Liczniki [Vibration] o (zużyte Liczniki [Vibration]/2) (1 raz na Umiejętność)\n\nUmiejętność zadaje +(zużyte własne Liczniki [Vibration] + Moc [Vibration] wroga + 5)% obrażeń (poza Umiejętnościami E.G.O; maks. 50%)\nGdy cel ma [VibrationNesting] i użyto [Switch_Vibration] lub [FusionVibration] typu [Vibration] nienakładającego się z typem celu, na koniec tury przedłuża [VibrationNesting] celu na następną turę

999. [AI · name] 무진팔방종
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].name
   EN: Omnivibro-octovecti-bell
   PL: Dzwon Ośmiu Kierunków

1000. [AI · desc] 대상의 [Burst] 위력이 15 미만이면, [Burst] 위력 부여 시 추가 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9168].desc
   EN: If the target has less than 15 [Burst] Potency, inflict 1 additional Potency when inflicting [Burst] Potency
   PL: Jeżeli cel ma Moc [Burst] niższą niż 15, przy nakładaniu Mocy [Burst] nakłada dodatkowo 1 Moc [Burst]

1001. [AI · name] 종말의 파편
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9168].name
   EN: Shard of Apocalypse
   PL: Odłamek Apokalipsy

1002. [AI · desc] 턴 시작 시, [Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Burst] 효과가 적이 보유한 보호막에 입히는 피해량+100%\n대상의 [Burst] 위력이 15 미만이면, [Burst] 위력 부여 시 추가 2 부여\n\n스킬 효과로 인해 [Burst]을 부여하지 못하는 경우 더하기 코인 위력 + 1\n- 빼기 코인 스킬일 경우, 더하기 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9170].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Burst] Potency or Count. (except E.G.O Skills; except Backup Units)\n\n[Burst] effects deal +100% damage against enemy Shields\nIf the target has less than 15 [Burst] Potency, inflict 2 more Potency when inflicting [Burst] Potency\n\nIf [Burst] cannot be applied due to Skill effects, gain Plus Coin Power +1 instead\n- Minus Coin Skills: Instead of gaining Plus Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Burst] lub Liczniki [Burst], Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nEfekty [Burst] zadają +100% obrażeń Tarczom wroga\nJeżeli cel ma Moc [Burst] niższą niż 15, przy nakładaniu Mocy [Burst] nakłada dodatkowo 2 Moc [Burst]\n\nGdy Umiejętność nie może nałożyć [Burst] z powodu efektów Umiejętności, zamiast tego zyskuje Moc Monety Plus +1\n- Umiejętności z monetą Minus: zamiast Mocy Monety Plus zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)

1003. [AI · name] 기괴한 석상
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9170].name
   EN: Eerie Effigy
   PL: Dziwaczny Posąg

1004. [AI · desc] 턴 시작 시, [Burst] 위력, [Burst] 횟수를 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Burst] 효과가 적이 보유한 보호막에 입히는 피해량 +150%\n\n턴 시작 시, [Burst] 상태인 적 또는 부위의 공격 레벨과 방어 레벨이 (3 + [Burst] 위력/2) 만큼 감소. (최대 6)\n\n스킬 효과로 [Burst] 위력, [Burst] 횟수를 부여할 때마다 대상에게 [Burst] 위력 2, [Burst] 횟수 1 부여. 대상의 [Burst] 위력이 15 미만이면, [Burst] 위력 부여 시 추가 2 부여.\n\n[Burst] 위력, 횟수 또는 특수 파열을 부여하는 더하기 코인 스킬의 코인 위력 +1\n[Burst] 위력, 횟수 또는 특수 파열을 부여하는 빼기 코인 스킬의 기본 위력 + (4/코인 수) (최소 1. 소수점 버림)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Burst] Potency or Count. (except E.G.O Skills; except Backup Units)\n\n[Burst] effects deal +150% damage against enemy Shield\n\nTurn Start: enemies or Parts with [Burst] lose (3 + ([Burst] Potency / 2)) Offense Level and Defense Level. (max 6)\n\nWhen inflicting [Burst] Potency or Count with Skill effects, inflict 2 [Burst] Potency and +1 [Burst] Count against the target. If the target has less than 15 [Burst] Potency, inflict 2 additional [Burst] Potency.\n\nCoin Power +1 for Plus Coin Skills that inflict [Burst] Potency, Count, or 'Unique Rupture'\nBase Power +(4 / # of Coins) (min. 1; rounded down) for Minus Coin Skills that inflict [Burst] Potency, Count, or 'Unique Rupture'
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Burst] lub Liczniki [Burst], Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nEfekty [Burst] zadają +150% obrażeń Tarczom wroga\n\nNa początku tury Poziom Ataku i Poziom Obrony wrogów lub Partii w stanie [Burst] maleje o (3 + Moc [Burst]/2) (maks. 6)\n\nZa każde nałożenie Mocy [Burst] lub Liczników [Burst] efektem Umiejętności nakłada na cel 2 Moc [Burst] i 1 Licznik [Burst]. Jeżeli cel ma Moc [Burst] niższą niż 15, przy nakładaniu Mocy [Burst] nakłada dodatkowo 2 Moc [Burst].\n\nUmiejętności monety Plus nakładające Moc [Burst], Liczniki [Burst] lub Szczególne Rozdarcie zyskują Moc Monet +1\nUmiejętności monety Minus nakładające Moc [Burst], Liczniki [Burst] lub Szczególne Rozdarcie zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)

1005. [AI · desc] 기본 공격 스킬 사용시, 적이 [Sinking] 위력이 5 이상이면, 대상의 ([Sinking] 위력 / 10)만큼 자신의 정신력 회복 (최대 3)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9172].desc
   EN: When using base Attack Skills, if the target has 5+ [Sinking] Potency, heal ([Sinking] Potency on the target / 10) SP on self (max 3)
   PL: Przy użyciu Umiejętności podstawowej ataku, jeżeli wróg ma co najmniej 5 Mocy [Sinking], odzyskuje Poczytalność równą (Moc [Sinking] celu/10) (maks. 3)

1006. [AI · name] 칸타빌레
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9172].name
   EN: Cantabile
   PL: Cantabile

1007. [AI · desc] 턴 종료 시 정신력이 -45인 적이 3명 이상이면, 다음 턴에 모든 아군이 [AttackUp] 2 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9173].desc
   EN: Turn End: if there are 3+ enemies with -45 SP, all allies gain 2 [AttackUp] next turn
   PL: Na koniec tury przy 3+ wrogach z Poczytalnością -45 sojusznicy zyskują 2 [AttackUp] na następną turę

1008. [AI · name] 빛바랜 외투
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9173].name
   EN: Faded Overcoat
   PL: Wyblakły Płaszcz

1009. [AI · desc] 턴 시작 시, [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n기본 공격 스킬 사용시, 적이 [Sinking] 위력이 5 이상이면, 대상의 ([Sinking] 위력 / 10)만큼 자신의 정신력 회복 (최대 5)\n\n턴 종료 시 정신력이 -45인 적의 수만큼 다음 턴에 모든 아군이 [AttackUp] 얻음 (최대 3)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9175].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Sinking] Potency, Count, or 'Unique Sinking'. (except E.G.O Skills; except Backup Units)\n\nWhen using a base Attack Skill, if the enemy has 5+ [Sinking] Potency, heal ([Sinking] Potency on the target / 10) SP on self (max 5)\n\nTurn End: next turn, all allies gain [AttackUp] equal to the number of enemies with -45 SP (max 3)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nPrzy użyciu Umiejętności podstawowej ataku, jeżeli wróg ma co najmniej 5 Mocy [Sinking], odzyskuje Poczytalność równą (Moc [Sinking] celu/10) (maks. 5)\n\nNa koniec tury wszyscy sojusznicy zyskują [AttackUp] w liczbie równej liczbie wrogów z Poczytalnością -45 (maks. 3)

1010. [AI · name] 서지 글로브
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9175].name
   EN: Surging Globe
   PL: Falująca Kula

1011. [AI · desc] 턴 시작 시, [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작시, 무작위 적 하나에게 [WaveSinking] 1 부여\n\n[WaveSinking]를 보유한 적 사망 시, 대상의 [WaveSinking] 수치만큼 [WaveSinking] 수치가 최대치가 아닌 가장 높은 적에게 다음 턴 시작 시 [WaveSinking] 부여.\n\n[Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하는 스킬을 사용하여 적에게 적중 시 체력 피해를 입혔다면, 턴 종료 시 대상에게 [Sinking] 위력 4, [Sinking] 횟수 3 부여 (적 1명 당 턴 당 1회 발동)\n우울 또는 색욕 완전 공명을 발동하였다면, 전투 시작 시, 모든 적 (환상체일 경우, 무작위 부위 하나)에게 [Sinking] 위력 3, [Sinking] 횟수 3 부여.\n\n기본 공격 스킬 공격 종료 시, 적이 [Sinking] 위력이 10 이상이면, 대상의 ([Sinking] 위력 / 10)만큼 자신의 정신력 회복 (최대 5), 대상에게 [DefenseDown] 부여 (최대 5, 적 1명당 턴 당 1회 발동)\n\n턴 종료 시 정신력이 -45거나, 정신력이 없는 적의 수만큼 다음 턴에 모든 아군이 [AttackUp] 얻음 (최대 6)\n\n[Sinking] 위력, 횟수 또는 특수 침잠을 부여하는 더하기 코인 스킬의 코인 위력 +1\n[Sinking] 위력, 횟수 또는 특수 침잠을 부여하는 빼기 코인 스킬의 기본 위력 + (4/코인 수) (최소 1. 소수점 버림)\n\n[Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여하거나 획득하는 기본 공격 스킬을 사용하여 적에게 적중 시, 대상이 보유한 [Sinking] 효과(특수 침잠을 포함)를 발동시킬 때마다 턴 종료 시 자신의 정신력 5 회복 (인격 별로 턴 당 2회).\n턴 시작 시 정신력이 45일 경우 효과가 변경되어, 기본 공격 스킬을 사용하여 적중 시 대상이 보유한 [Sinking] 효과(특수 침잠을 포함)를 발동시킬 때마다 대상 적에게 [Sinking] 횟수 3 부여 (인격 별로 턴 당 2회)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Sinking] Potency, Count, or 'Unique Sinking'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: inflict 1 [WaveSinking] against a random enemy\n\nWhen an enemy with [WaveSinking] is killed, at the next Turn Start, transfer the [WaveSinking] Stack from the said enemy to an enemy with the highest, but not maxed, [WaveSinking] Stack\n\nWhen hitting and dealing HP damage to an enemy with a Skill that inflicts [Sinking] Potency, Count, or 'Unique Sinking', inflict 4 [Sinking] Potency and +3 [Sinking] Count at Turn End (once per turn for each enemy)\nCombat Start: when activating Gloom or Lust A-Reson., inflict 3 [Sinking] and +3 [Sinking] on all enemies (for Abnormalities, a random Part)\n\nAfter using a base Attack Skill, if the target has 10+ [Sinking] Potency, heal ([Sinking] Potency on the target / 10) SP on self (max 5) and inflict the same amount as [DefenseDown] against the target (max 5; once per turn for each enemy)\n\nTurn End: all allies gain [AttackUp] equal to the number of enemies that have -45 SP or are Non-SP Units next turn (max 6)\n\nCoin Power +1 for Plus Coin Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking'\nBase Power +(4 / # of Coins) (min. 1; rounded down) for Minus Coin Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking'\n\nWhen activating the [Sinking] effect(including 'Unique Sinking') on the target with an On Hit effect from a Base Attack Skill that inflicts or gains [Sinking] Potency, [Sinking] Count, or 'Unique Sinking', heal 5 SP at Turn End (2 times per turn per Identity)\nIf the unit was at 45 SP at Turn Start, the effect changes to the following: when hitting and activating the [Sinking] effect(including 'Unique Sinking') on the target with a base Attack Skill, inflict +3 [Sinking] Count against the targeted enemy (2 times per turn per Identity)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa początku tury nakłada 1 [WaveSinking] na 1 losowego wroga\n\nGdy ginie wróg posiadający [WaveSinking], na początku następnej tury nakłada na wroga z najwyższą wartością [WaveSinking] poniżej maksimum tyle [WaveSinking], ile wynosiła wartość [WaveSinking] pokonanego wroga.\n\nPrzy trafieniu wroga Umiejętnością nakładającą Moc [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie, jeżeli zadano obrażenia HP, na koniec tury nakłada na cel 4 Moc [Sinking] i 3 Liczniki [Sinking] (1 wywołanie na turę na wroga)\nPrzy wywołaniu Pełnego Rezonansu Posępności lub Żądzy, na początku walki nakłada na wszystkich wrogów (w przypadku Anomalii — 1 losową Partię) 3 Moc [Sinking] i 3 Liczniki [Sinking].\n\nNa koniec ataku Umiejętnością podstawową, jeżeli wróg ma co najmniej 10 Mocy [Sinking], odzyskuje Poczytalność równą (Moc [Sinking] celu/10) (maks. 5) i nakłada na cel [DefenseDown] (do maks. 5; 1 wywołanie na turę na wroga)\n\nNa koniec tury wszyscy sojusznicy zyskują [AttackUp] w liczbie równej liczbie wrogów z Poczytalnością -45 lub bez Poczytalności (maks. 6)\n\nUmiejętności monety Plus nakładające Moc [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie zyskują Moc Monet +1\nUmiejętności monety Minus nakładające Moc [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)\n\nPrzy trafieniu wroga Umiejętnością podstawową ataku nakładającą lub zyskującą Moc [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie, za każde wywołanie efektu [Sinking] celu (wliczając Szczególne Zatonięcie) odzyskuje na koniec tury 5 Poczytalności (2 razy na turę na Tożsamość).\nNa początku tury przy Poczytalności 45 efekt się zmienia: przy trafieniu wroga Umiejętnością podstawową, za każde wywołanie efektu [Sinking] celu (wliczając Szczególne Zatonięcie) nakłada 3 Liczniki [Sinking] na wroga (2 razy na turę na Tożsamość)

1012. [AI · name] 덮칠 파도
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].name
   EN: Impending Wave
   PL: Nadchodząca Fala

1013. [AI · desc] 턴 종료시, 각 아군이 자신의 호흡 위력이 20을 초과했으면, 호흡 위력을 1 소모하여 호흡 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9178].desc
   EN: Turn End: when an ally has more than 20 Poise Potency, the said unit consumes 1 Poise Potency to gain +1 Poise Count
   PL: Na koniec tury, jeżeli sojusznik przekroczył 20 Mocy Oddechu, zużywa 1 Moc Oddechu, by zwiększyć Liczniki Oddechu o 1

1014. [AI · name] 엔젤스 컷
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9178].name
   EN: Angel's Cut
   PL: Cięcie Anioła

1015. [AI · desc] 턴 시작 시, [Breath] 위력 또는 [Breath] 횟수를 부여하거나 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 종료시, 각 아군이 자신의 [Breath] 위력이 20을 초과했으면, [Breath] 위력을 1 소모하여 [Breath] 횟수 1 증가\n\n턴 종료 시, [Breath] 위력이 제일 높은 아군 하나와 [Breath] 횟수가 제일 높은 아군 하나에게 다음 턴에 [Agility] 2, [AttackUp] 1, [AttackDmgUp] 1 부여 (같은 인격일 경우 중복 가능)\n\n스킬 효과로 [Breath]위력을 획득할 때마다 해당 캐릭터가 [Breath] 위력 2, [Breath] 횟수 2 얻음. 보유한 [Breath] 위력과 횟수의 합이 20 미만이면, 대신 [Breath] 위력 3, [Breath] 횟수 3 얻음.\n\n전투 종료 시, 자신의 [Breath] 위력이 40을 초과하면, [Breath] 위력을 15 소모하여 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 [Discard] (캐릭터 당, 턴 당 1회)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply or gain [Breath] Potency or Count. (except E.G.O Skills; except Backup Units)\n\nTurn End: If an ally has more than 20 [Breath] Potency on self, the ally consumes 1 [Breath] Potency to gain 1 [Breath] Count\n\nTurn End: 1 ally with the highest [Breath] Potency and 1 ally with the highest [Breath] Count gain 2 [Agility], 1 [AttackUp], and 1 [AttackDmgUp] next turn (can activate on the same Identity)\n\nWhen gaining [Breath] Potency from Skill effects, gain additional 2 [Breath] Potency and +2 [Breath] Count. If the sum of [Breath] Potency and Count on self is less than 20, gain 3 [Breath] Potency and +3 [Breath] Count instead.\n\nCombat End: at more than 40 [Breath] Potency, consume 15 [Breath] Potency to [Discard] 1 Skill of the lowest rank in all of that unit's Skill Slots (once per turn for each character)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające lub zyskujące Moc [Breath] lub Liczniki [Breath], Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa koniec tury, jeżeli sojusznik przekroczył 20 Mocy [Breath], zużywa 1 Moc [Breath], by zwiększyć Liczniki [Breath] o 1\n\nNa koniec tury nakłada 2 [Agility], 1 [AttackUp] i 1 [AttackDmgUp] na następną turę 1 sojusznikowi z najwyższą Mocą [Breath] i 1 sojusznikowi z najwyższymi Licznikami [Breath] (może się nakładać na tę samą Tożsamość)\n\nZa każde zyskanie Mocy [Breath] efektem Umiejętności ta Tożsamość zyskuje 2 Moc [Breath] i 2 Liczniki [Breath]. Jeżeli suma posiadanej Mocy [Breath] i Liczników [Breath] jest niższa niż 20, zamiast tego zyskuje 3 Moc [Breath] i 3 Liczniki [Breath].\n\nNa koniec walki, jeżeli Moc [Breath] przekracza 40, zużywa 15 Mocy [Breath], by [Discard] 1 Umiejętność o najniższej Randze ze swoich slotów Umiejętności (1 raz na turę na Postać)

1016. [AI · name] 캐스크 스피리츠
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].name
   EN: Cask Spirits
   PL: Trunek z Beczki

1017. [AI · desc] 자신의 [Charge] 횟수를 7 이상 소모한 스킬 공격 종료 시 대상이 사망한 경우, (해당 스킬로 소모한 [Charge] 횟수/4)만큼 자신의 [Charge] 횟수 증가 (특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9181].desc
   EN: Attack End with a Skill Attack that consumed 7+ [Charge] Count on self: if the target is defeated, gain ([Charge] Count consumed by the Skill / 4) [Charge] Count (including 'Unique Charge')
   PL: Na koniec ataku Umiejętnością zużywającą co najmniej 7 własnych Liczników [Charge], jeżeli cel ginie, zwiększa własne Liczniki [Charge] o (zużyte przez tę Umiejętność Liczniki [Charge]/4) (wliczając Szczególne Ładowanie)

1018. [AI · name] 미니어처 전봇대
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9181].name
   EN: Miniature Telepole
   PL: Miniatura Telepole

1019. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n자신의 [Charge] 횟수를 소모한 스킬 공격 종료 시 대상이 사망한 경우, (해당 스킬로 소모한 [Charge] 횟수/3)만큼 자신의 [Charge] 횟수 증가\n\n턴 시작 시 [Charge] 횟수가 3 미만인 경우, [Charge] 횟수 3 증가. 턴 시작 시 충전 횟수가 3 이상인 경우, [AttackDmgUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9183].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nAttack End with a Skill Attack that consumes [Charge] Count on self: If the target is defeated, gain ([Charge] Count consumed by the Skill / 3) [Charge] Count\n\nTurn Start: At less than 3 [Charge] Count, gain +3 [Charge] Count\nTurn Start: At 3+ [Charge] Count, gain 1 [AttackDmgUp]
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub Szczególne Ładowanie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa koniec ataku Umiejętnością zużywającą własne Liczniki [Charge], jeżeli cel ginie, zwiększa własne Liczniki [Charge] o (zużyte przez tę Umiejętność Liczniki [Charge]/3)\n\nNa początku tury przy Licznikach [Charge] niższych niż 3, zyskuje +3 Liczniki [Charge]. Na początku tury przy Licznikach Ładowania co najmniej 3, zyskuje 1 [AttackDmgUp].

1020. [AI · name] 인슐레이터
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9183].name
   EN: Insulator
   PL: Izolator

1021. [AI · desc] 턴 시작 시, [Charge] 횟수 또는 특수 충전을 획득하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n턴 시작 시 [Charge] 횟수가 3 미만인 경우, [Charge] 횟수 5 증가. 턴 시작 시 충전 횟수가 5 이상인 경우, 속도 최솟값, 속도 최댓값 +2, [Enhancement] 1, [AttackDmgUp] 2 얻음. (특수 충전을 포함)\n\n모든 아군이 전투 참여 턴 시작 시 [ShareCharge]를 얻음.\n\n자신의 [Charge] 횟수를 소모하거나 얻는 스킬 3 공격 종료 시 대상이 사망하였거나 [Charge]이 3 이상이면, 스킬 3 1개를 다음 턴에 사용할 스킬 목록에 추가함. (아군 당 턴 당 1회 발동. 특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9184].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that gain [Charge] Count or 'Unique Charge'. (except E.G.O Skills; except Backup Units)\n\nTurn Start: At less than 3 [Charge] Count, gain +5 [Charge] Count.\nTurn Start: At 5+ [Charge] Count, gain +2 min/max Speed, 1 [Enhancement], and 2 [AttackDmgUp]. (including 'Unique Charge')\n\nAll allies on the field gain [ShareCharge] at Turn Start.\n\nAttack End with a Skill 3 that consumes or gains [Charge] Count on self: If the target is defeated, or if the ally who used the Skill is at 3+ [Charge], they add 1 Skill 3 to the list of Skills for the next upcoming turn. (once per turn for each ally; including 'Unique Charge')
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku zyskujące Licznik [Charge] lub Szczególne Ładowanie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa początku tury przy Licznikach [Charge] niższych niż 3, zyskuje +5 Liczniki [Charge]. Na początku tury przy Licznikach Ładowania co najmniej 5, zyskuje minimalną i maksymalną Szybkość +2, 1 [Enhancement] i 2 [AttackDmgUp] (wliczając Szczególne Ładowanie).\n\nWszyscy sojusznicy na polu zyskują [ShareCharge] na początku tury.\n\nNa koniec ataku Umiejętnością 3 zużywającą lub zyskującą Liczniki [Charge], jeżeli cel ginie lub Liczniki [Charge] wynoszą co najmniej 3, dodaje 1 Umiejętność 3 do listy Umiejętności na następną turę (1 wywołanie na turę na sojusznika; wliczając Szczególne Ładowanie)

1022. [AI · name] 제 5종 영구기관
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9184].name
   EN: T-5 Perpetual Motion Machine
   PL: Silnik Wieczny Typu T-5

1023. [AI · desc] 턴 시작 시, [BloodDinner]을 소모하는 스킬을 보유한 인격이 3인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n전투 시작 시 [BloodDinner]을 소모하는 인격이 공격하는 대상의 [Laceration] 위력이 30 이상일 때, 대상의 [Laceration] 위력을 15로 감소시키고, 감소한 [Laceration] 위력만큼 [BloodDinner]을 생성함. (턴 당 적 전체에서 1회 발동, 광역 스킬의 경우 메인 타겟에게만 적용됨)\n\n해당 효과로 생성된 [BloodDinner] 10 당, [BloodDinner]을 소모하는 스킬을 보유한 인격에게 다음 턴에 위력 증가 1, 피해량 증가 1 부여 (최대 4)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9795].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 3 or more Identities have Skills that consume [BloodDinner]. (except E.G.O Skills; except Backup Units)\n\nCombat Start: if the target getting attacked by an Identity that consumes [BloodDinner] has 30+ [Laceration] Potency, reduce their [Laceration] Potency to 15. Then, increase [BloodDinner] equal to the amount of [Laceration] Potency reduced. (once per turn for the enemy group as a whole; only activates against the main target when using multi-Atk Weight Skills)\n\nFor Identities with Skills that consume [BloodDinner], apply 1 Power Up and 1 Damage Up next turn for every 10 [BloodDinner] generated with the above effect (max 4)
   PL: Na początku tury, jeżeli co najmniej 3 Tożsamości ma Umiejętności zużywające [BloodDinner], Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nNa początku walki, jeżeli [Laceration] celu atakowanego przez Tożsamość zużywającą [BloodDinner] wynosi co najmniej 30, zmniejsza Moc [Laceration] celu do 15 i generuje [BloodDinner] równy zredukowanej Mocy [Laceration] (1 wywołanie na turę na wszystkich wrogów; w przypadku Umiejętności obszarowych stosowane tylko do głównego celu).\n\nZa każde 10 [BloodDinner] wygenerowanych tym efektem nakłada na Tożsamości z Umiejętnościami zużywającymi [BloodDinner] 1 Wzrost Mocy i 1 Wzrost Obrażeń na następną turę (maks. 4)

1024. [AI · name] 떨어진 한 방울
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9795].name
   EN: A Drop
   PL: Kropla

1025. [AI · desc] 편성 순서 5번 아군의 [Breath] 위력과 [Breath] 횟수의 합이 50 이상일 경우, 합 승리 또는 일방 공격시 사용하는 스킬 코인이 반드시 앞면(마이너스 코인일 경우 뒷면)으로 결정되고, 치명타로 가하는 피해량 +80% (전투 당 1회, E.G.O 스킬 제외)\n\n편성된 인원 중 [Breath] 위력 또는 [Breath] 횟수를 부여 또는 획득하는 공격 스킬을 보유한 인격이 5인 이상 일 때, 편성 순서 5번 아군의 크리티컬 피해량 +60% (조건 초과 편성 인원 수 1명당 크리티컬 피해량 20% 추가로 증가, 편성 인원 포함)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9796].desc
   EN: If the #5 Deployed ally has 50+ (sum of [Breath] Potency and [Breath] Count): their Skill Coins, when attacking after Clash Win or when using Unopposed Attacks, always flip Heads(for Minus Coins, Tails), and deal +80% damage on Critical Hit. (once per Encounter, except E.G.O Skills)\n\nIf there are 5 or more allies in the Team loadout with Attack Skills that apply or gain [Breath] Potency or [Breath] Count, #5 Deployed ally deals +60% damage on Critical Hit (additional +20% damage on Critical Hit for every 1 Deployed Identity beyond the conditional, including Backup Units)
   PL: Jeżeli suma Mocy [Breath] i Liczników [Breath] sojusznika przydzielonego na 5. pozycji wynosi co najmniej 50, Monety Umiejętności używanych przy wygranej Starciu lub ataku jednostronnym wypadają zawsze jako Awers (w przypadku monet Minus — Rewers), a zadawane Obrażenia Krytyczne +80% (1 raz na walkę; poza Umiejętnościami E.G.O)\n\nJeżeli co najmniej 5 Tożsamości w zespole ma Umiejętności ataku nakładające lub zyskujące Moc [Breath] lub Liczniki [Breath], sojusznik przydzielony na 5. pozycji zadaje Obrażenia Krytyczne +60% (dodatkowo +20% Obrażeń Krytycznych na każdą Tożsamość w zespole ponad warunek, wliczając w zespół)

1026. [AI · name] 애달픈 날숨
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9796].name
   EN: Sorrowful Exhale
   PL: Smutny Wydech

1027. [AI · desc] 턴 시작 시, 매 턴마다 [GiftCannon] 2, [GiftGlass] 2 얻음\n2번째 턴부터, 매 턴마다 획득하는 값이 각각 1씩 증가함 (최대 8회 증가)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9797].desc
   EN: Turn Start: Gain 2 [GiftCannon] and 2 [GiftGlass] every turn\n\nStarting from the 2nd turn, Stacks of [GiftCannon] and [GiftGlass] gained from the above effect increase by 1 each (up to 8 times)
   PL: Na początku tury zyskuje co turę 2 [GiftCannon] i 2 [GiftGlass]\nOd 2. tury wartości zyskiwane co turę rosną o 1 każda (maks. 8 zwiększeń)

1028. [AI · name] 깨어질 화포
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9797].name
   EN: Shatterbound Cannon
   PL: Działo Roztrzaskania

1029. [AI · desc] 스테이지 시작시, [BloodDinner]을 100 생성\n턴 시작 시, [Laceration]이 있는 적 (부위)에 [RoseThorn]을 2 부여함.\n모든 적 (부위)에 [Laceration]이 있으면, [RoseThorn]을 4 부여함.
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9798].desc
   EN: Encounter Start: Increase [BloodDinner] by 100\nTurn Start: Inflict 2 [RoseThorn] against enemies (or Parts) with [Laceration].\nIf all enemies (or all Parts) have [Laceration], inflict 4 [RoseThorn].
   PL: Na początku spotkania generuje 100 [BloodDinner]\nNa początku tury nakłada 2 [RoseThorn] na wrogów (Partie) z [Laceration].\nJeżeli wszyscy wrogowie (wszystkie Partie) mają [Laceration], nakłada 4 [RoseThorn].

1030. [AI · name] 탐하는 가시
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9798].name
   EN: Coveting Thorn
   PL: Pożądający Cierń

1031. [AI · desc] 기프트 합성 확률이 항상 100%로 적용됨
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9799].desc
   EN: Fix Fusion Probability forecast to 100%
   PL: Prognoza prawdopodobieństwa syntezy Darów zawsze wynosi 100%

1032. [AI · name] 어떤 철학
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9799].name
   EN: A Certain Philosophy
   PL: Pewna Filozofia

1033. [AI · desc] 모든 기프트 구매 및 강화 비용이 1로 고정됨.\n\n보유한 코스트 500 당 모든 아군이 [AttackUp] 1 얻음 (최대 20)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9800].desc
   EN: Fix all E.G.O Gift Purchase & Enhancement Cost to 1.\n\nAllies gain 1 [AttackUp] for every 500 Cost on self (max 20)
   PL: Koszt zakupu i ulepszania wszystkich Darów E.G.O jest ustalony na 1.\n\nWszyscy sojusznicy zyskują 1 [AttackUp] za każde 500 Kosztu (maks. 20)

1034. [AI · name] 부
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9800].name
   EN: Wealth
   PL: Bogactwo

1035. [AI · desc] 턴 시작 시 최대 체력이 가장 높은 아군 1명이 (이번 전투 동안 적에게 스킬 공격으로 피해를 받은 횟수)만큼 [DefenseUp] 얻음 (최대 6).
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9801].desc
   EN: Turn Start: 1 ally with the highest max HP gains [DefenseUp] equal to the number of times that unit was hit by the enemies' Skill Attacks (max 6)
   PL: Na początku tury 1 sojusznik z najwyższym Maks. HP zyskuje [DefenseUp] w liczbie równej liczbie otrzymanych obrażeń od Umiejętności ataku wrogów w tej walce (maks. 6).

1036. [AI · name] 강인환
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9801].name
   EN: Tenacity Bolus
   PL: Bolus Wytrwałości

1037. [AI · desc] [Charge] 횟수를 소모하는 스킬 적중 시 [Burst] 1 부여 (스킬 당 3회 발동. 특수 충전을 포함)\n\n[Burst], [Charge]을 부여하거나 획득하는 공격 스킬을 보유한 인격이 편성된 수에 따라 기프트 효과 강화 (E.G.O 스킬 제외, 편성 인원 포함).\n\n- 6인 이상\n적에게 [Burst] 피해를 입히면, [Charge] 횟수 1 증가 (스킬 당 3회)\n\n- 8인 이상\n[Charge] 횟수를 소모하는 스킬 적중 시 [Burst] 횟수 1 증가 (스킬 당 3회. 특수 충전을 포함)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].desc
   EN: On Hit with Skills that consume [Charge] Count: inflict 1 [Burst] (3 times per Skill; including 'Unique Charge')\n\nThis E.G.O Gift's effects are enhanced based on the number of Identities in the Team loadout with Attack Skills that apply [Burst] or gain [Charge]. (except E.G.O Skills; counts all units in the Team)\n\n- At 6+...\nWhen dealing [Burst] damage to enemies, gain +1 [Charge] Count (3 times per Skill)\n\n- At 8+...\nOn Hit with Skills that consume [Charge] Count, inflict +1 [Burst] Count (3 times per Skill; including 'Unique Charge')
   PL: Przy trafieniu Umiejętnością zużywającą Liczniki [Charge], nakłada 1 [Burst] (3 wywołania na Umiejętność; wliczając Szczególne Ładowanie)\n\nEfekty tego Daru są wzmocnione w zależności od liczby Tożsamości w zespole z Umiejętnościami ataku nakładającymi [Burst] lub zyskującymi [Charge] (poza Umiejętnościami E.G.O; wlicza wszystkie jednostki zespołu).\n\n- Przy co najmniej 6 Tożsamościach\nPrzy zadaniu obrażeń [Burst] wrogowi, zwiększa Liczniki [Charge] o 1 (3 razy na Umiejętność)\n\n- Przy co najmniej 8 Tożsamościach\nPrzy trafieniu Umiejętnością zużywającą Liczniki [Charge], zwiększa Liczniki [Burst] o 1 (3 razy na Umiejętność; wliczając Szczególne Ładowanie)

1038. [AI · name] 전격부
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].name
   EN: Lightning Axe
   PL: Topór Piorunowy

1039. [AI · desc] 매 턴 시작 시 모든 적에게 [Burst] 위력 3 부여, [Burst] 횟수 1 증가 (집중 전투일 경우, 모든 부위에 적용).\n\n[Burst], [Breath]을 부여하거나 획득하는 공격 스킬을 보유한 인격이 편성된 수에 따라 기프트 효과 강화 (E.G.O 스킬 제외, 편성 인원 포함).\n\n- 6인 이상\n스킬 적중 시 [Burst] 피해가 발생했다면, [Breath] 횟수 1 얻음 (스킬 당 3회)\n\n- 10인 이상\n스킬 적중 시 크리티컬이 발생했다면, [Burst] 횟수 1 증가 (스킬 당 3회)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9803].desc
   EN: Every Turn Start: inflict 3 [Burst] Potency and +1 [Burst] Count against all enemies (for Focused Encounters, all Parts)\n\nThis E.G.O Gift's effects are enhanced based on the number of Identities in the Team loadout with Attack Skills that apply [Burst] or gain [Breath]. (except E.G.O Skills; counts all units in the Team)\n\n- At 6+...\nWhen [Burst] damage occurs On Hit with a Skill, gain +1 [Breath] Count (3 times per Skill)\n\n- At 10+...\nOn Crit with a Skill, inflict +1 [Burst] Count (3 times per Skill)
   PL: Przy każdym początku tury nakłada 3 Moc [Burst] na wszystkich wrogach i zwiększa Liczniki [Burst] o 1 (walki Skupione — wszystkie Partie).\n\nEfekty Daru są wzmocnione w zależności od liczby Tożsamości w zespole z Umiejętnościami ataku nakładającymi lub zyskującymi [Burst] lub [Breath] (poza Umiejętnościami E.G.O; wlicza cały zespół).\n\n- Przy co najmniej 6 Tożsamościach\nPrzy trafieniu z obrażeniami [Burst], zyskuje 1 Licznik [Breath] (3 razy na Umiejętność)\n\n- Przy co najmniej 10 Tożsamościach\nPrzy Trafieniu Krytycznym Umiejętnością, zwiększa Liczniki [Burst] o 1 (3 razy na Umiejętność)

1040. [AI · name] 거울 속의 꽃
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9803].name
   EN: Flower in the Mirror
   PL: Kwiat w Lustrze

1041. [AI · desc] [Burst] 위력이 5 이상 부여된 적에게 공격 적중 시 [Breath] 위력 1을 얻고, 자신의 [Breath] 횟수 1 증가 (스킬당 최대 3회).\n\n[Burst], [Breath]을 부여하거나 획득하는 공격 스킬을 보유한 인격이 편성된 수에 따라 기프트 효과 강화 (E.G.O 스킬 제외, 편성 인원 포함).\n\n스킬 적중 시 대상의 [Burst]이 20 이상이면, 크리티컬 피해량 +10% (편성 인원 수 1명당 크리티컬 피해량 3% 추가로 증가)\n\n- 12인 이상\n스킬 적중 시 크리티컬이 발생했다면, 자신에게 부여된 해제 가능한 부정적인 효과 중 무작위 1개 제거 (턴 당, 인격 당 1회)
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9804].desc
   EN: On Hit against enemies with 5+ [Burst] Potency: gain 1 [Breath] Potency and +1 [Breath] Count (3 times per Skill)\n\nThis E.G.O Gift's effects are enhanced based on the number of Identities in the Team loadout with Attack Skills that apply [Burst] or gain [Breath]. (except E.G.O Skills; counts all units in the Team)\n\nOn Hit with a Skill: if target has 20+ [Burst], deal +10% damage on Critical Hit (additional +3% damage on Critical Hit for every 1 Deployed Identity that fit the above condition)\n\n- At 12+...\nOn Hit with a Skill: if it hit Critically, remove 1 random removable negative effect applied to self (once per turn, per Identity)
   PL: Przy trafieniu atakiem wroga z nałożoną Mocą [Burst] co najmniej 5, zyskuje 1 Moc [Breath] i zwiększa własne Liczniki [Breath] o 1 (maks. 3 razy na Umiejętność).\n\nEfekty tego Daru są wzmocnione w zależności od liczby Tożsamości w zespole z Umiejętnościami ataku nakładającymi lub zyskującymi [Burst] lub [Breath] (poza Umiejętnościami E.G.O; wlicza wszystkie jednostki zespołu).\n\nPrzy trafieniu Umiejętnością, jeżeli [Burst] celu wynosi co najmniej 20, Obrażenia Krytyczne +10% (Obrażenia Krytyczne dodatkowo +3% na każdą Tożsamość w zespole)\n\n- Przy co najmniej 12 Tożsamościach\nPrzy trafieniu Umiejętnością, jeżeli wystąpiło Trafienie Krytyczne, usuwa 1 losowy ujemny efekt z odwracalnych nałożonych na siebie (1 raz na turę na Tożsamość)

1042. [AI · name] 물 속의 달
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9804].name
   EN: Moon in the Water
   PL: Księżyc na Wodzie

1043. [AI · desc] [편성 4번 인격 전용 효과]\n\n타격 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [ParryingResultUp] <style="upgradeHighlight">2</style> 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19210].desc
   EN: [Effects apply only to #4 Deployed Identity]\n\nIf this unit has 2+ Blunt Attack Skills, gain <style="upgradeHighlight">2</style> [ParryingResultUp] at Turn Start
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #4]\n\nJeżeli posiada co najmniej 2 Umiejętności ataku typu Uderzenia, na początku tury zyskuje [ParryingResultUp] <style="upgradeHighlight">2</style>

1044. [AI · name] 연육 망치+
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19210].name
   EN: Meat Tenderizer+
   PL: Tłuczek do Mięsa+

1045. [AI · desc] 적에게 동일한 공격 유형의 스킬이 <style="upgradeHighlight">9번</style> 적중 할 시 해당 공격 유형의 물리 내성 +0.1 (환상체일 경우 모든 부위, 적 별로 전투당 3회 적용, 이 효과로 내성은 2.0 초과가 될 수 없음)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19219].desc
   EN: When Skills of the same Attack Type hit an enemy <style="upgradeHighlight">9 times</style>, the enemy gains +0.1 Resistance against that Attack Type (3 times per Encounter per enemy/Abnormality Parts; this effect cannot raise Resistance value over 2.0)
   PL: Gdy wroga trafią <style="upgradeHighlight">9 razy</style> Umiejętności tego samego typu ataku, jego odporność fizyczna na ten typ ataku +0,1 (w przypadku Anomalii — wszystkie Partie; 3 razy na walkę na wroga; dzięki temu efektowi odporność nie może przekroczyć 2.0)

1046. [AI · name] 만능 도구+
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19219].name
   EN: Omni-tool+
   PL: Uniwersalne Narzędzie+

1047. [AI · desc] 수비 스킬 사용 시 다음 턴에 스킬 3 피해량 <style="upgradeHighlight">+15%</style> (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19225].desc
   EN: Allies who use Defense Skill deal <style="upgradeHighlight">+15%</style> damage with Skill 3 next turn (once per turn)
   PL: Przy użyciu Umiejętności obronnej zyskuje <style="upgradeHighlight">+15%</style> obrażeń Umiejętności 3 na następną turę (1 raz na turę)

1048. [AI · name] 거미줄+
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19225].name
   EN: The Spider's Thread+
   PL: Pajęcza Nić+

1049. [AI · desc] [편성 4번, <style="upgradeHighlight">5번</style> 인격 전용 효과]\n\n타격 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [ParryingResultUp] 2 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29210].desc
   EN: [Effects apply only to #4, <style="upgradeHighlight">#5</style> Deployed Identities]\n\nIf this unit has 2+ Blunt Attack Skills, gain 2 [ParryingResultUp] at Turn Start
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #4, <style="upgradeHighlight">#5</style>]\n\nJeżeli ma co najmniej 2 Umiejętności ataku typu Uderzenia, na początku tury zyskuje 2 [ParryingResultUp]

1050. [AI · name] 연육 망치++
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29210].name
   EN: Meat Tenderizer++
   PL: Tłuczek do Mięsa++

1051. [AI · desc] 적에게 동일한 공격 유형의 스킬이 <style="upgradeHighlight">6번</style> 적중 할 시 해당 공격 유형의 물리 내성 +0.1 (환상체일 경우 모든 부위, 적 별로 전투당 3회 적용, 이 효과로 내성은 2.0 초과가 될 수 없음)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29219].desc
   EN: When Skills of the same Attack Type hit an enemy <style="upgradeHighlight">6 times</style>, the enemy gains +0.1 Resistance against that Attack Type (3 times per Encounter per enemy/Abnormality Parts; this effect cannot raise Resistance value over 2.0)
   PL: Gdy wroga trafią <style="upgradeHighlight">6 razy</style> Umiejętności tego samego typu ataku, jego odporność fizyczna na ten typ ataku +0,1 (w przypadku Anomalii — wszystkie Partie; 3 razy na walkę na wroga; dzięki temu efektowi odporność nie może przekroczyć 2.0)

1052. [AI · name] 만능 도구++
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29219].name
   EN: Omni-tool++
   PL: Uniwersalne Narzędzie++

1053. [AI · desc] 수비 스킬 사용 시 다음 턴에 스킬 3 피해량 <style="upgradeHighlight">+20%</style> (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29225].desc
   EN: Allies who use Defense Skill deal <style="upgradeHighlight">+20%</style> damage with Skill 3 next turn (once per turn)
   PL: Przy użyciu Umiejętności obronnej zyskuje <style="upgradeHighlight">+20%</style> obrażeń Umiejętności 3 na następną turę (1 raz na turę)

1054. [AI · name] 거미줄++
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=29225].name
   EN: The Spider's Thread++
   PL: Pajęcza Nić++

1055. [AI · desc] 가장 왼쪽 슬롯에 등록한 E.G.O 스킬의 피해량이 -50%나 +150% 중 랜덤하게 적용 (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9207].desc
   EN: Random chance for the leftmost Slot's E.G.O Skill to deal -50% damage or +150% damage (once per turn)
   PL: Obrażenia Umiejętności E.G.O zapisanej w skrajnie lewym slocie losowo otrzymują -50% lub +150% (1 raz na turę)

1056. [AI · name] 확률과 선택
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9207].name
   EN: Chance & Choice
   PL: Szansa i Wybór

1057. [AI · desc] 전투 시작 시 완전 공명이 7 이상이면, 모든 아군이 이번 턴 동안 최종 위력 +5 (전투당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9208].desc
   EN: Combat Start: At 7+ A-Reson., all allies gain Final Power +5 for this turn (once per Encounter)
   PL: Na początku walki przy Pełnym Rezonansie co najmniej 7, sojusznicy zyskują Moc Końcową +5 w tej turze (1 raz na walkę)

1058. [AI · desc] 피격된 아군의 체력이 30% 미만이면, 다음 턴에 해당 아군이 최대 체력의 80% 만큼 체력을 회복하고, 나머지 아군이 최대 체력의 40% 만큼 체력을 회복 (전투당 1회)\n- 최대 체력 이상의 초과 회복량은 보호막으로 부여\n- 해당 효과로 체력을 50 이상 회복 했으면, [AttackUp] 3, [DefenseDown] 3 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9209].desc
   EN: If an ally is at less than 30% HP when hit, said ally heals 80% HP and other allies heal 40% HP next turn (once per Encounter)\n- Excess healing beyond max HP is applied as Shield\n- If an ally healed 50+ HP due to the above effect, gain 3 [AttackUp] and 3 [DefenseDown]
   PL: Jeżeli trafiony sojusznik ma mniej niż 30% HP, na następną turę odzyskuje HP równe 80% Maks. HP, a pozostali sojusznicy odzyskują 40% Maks. HP (1 raz na walkę)\n- Nadwyżka odzyskanego HP ponad Maks. HP jest nakładana jako Tarcza\n- Jeżeli dzięki temu efektowi odzyskano co najmniej 50 HP, zyskuje 3 [AttackUp] i 3 [DefenseDown]

1059. [AI · name] 도시를 사랑하는 당신을 위한
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9209].name
   EN: For You Who Love the City
   PL: Dla miłujących Miasto

1060. [AI · desc] [편성 4번 인격 전용 효과]\n\n타격 공격 스킬을 2개 이상 보유한 경우, 턴 시작 시 [ParryingResultUp] 1 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9210].desc
   EN: [Effects apply only to #4 Deployed Identity]\n\nIf this unit has 2+ Blunt Attack Skills, gain 1 [ParryingResultUp] at Turn Start
   PL: [Efekt wyłącznie dla Tożsamości na Przydziale #4]\n\nJeżeli posiada co najmniej 2 Umiejętności ataku typu Uderzenia, na początku tury zyskuje 1 [ParryingResultUp]

1061. [AI · name] 연육 망치
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9210].name
   EN: Meat Tenderizer
   PL: Tłuczek do Mięsa

1062. [AI · desc] 턴 시작시, 적 전체의 [Sinking] 위력과 [Sinking] 횟수의 합이 30 이상이면, 아래 효과 적용\n\n- [Sinking] 위력, 횟수를 부여하는 스킬의 최종 위력 +1 (특수 침잠 포함, E.G.O 스킬 제외)\n\n- [Sinking] 위력 또는 [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 6인 이상이면, 추가로 [Sinking] 위력, 횟수를 부여하는 스킬의 피해량 +20% (특수 침잠 포함, E.G.O 스킬 제외, 대기 인원 포함)\n · 공격 대상이 정신력이 -45이면, 추가 피해량 +10%\n\n- [Sinking] 위력 또는 [Sinking] 횟수 또는 특수 침잠을 부여하는 공격 스킬을 보유한 인격이 10인 이상이면, 추가로 [Sinking] 위력, 횟수를 부여하는 더하기 코인 스킬의 코인 위력 +1 (특수 침잠 포함, E.G.O 스킬 제외, 대기 인원 포함)\n · 빼기 코인 스킬일 경우, 코인 위력 대신 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9211].desc
   EN: Turn Start: At 30+ total sum of [Sinking] Potency and [Sinking] Count on all enemies, apply the following effects:\n\n- Skills that inflict [Sinking] Potency or Count: Final Power +1 (including 'Unique Sinking'; excluding E.G.O Skills)\n\n- When 6 or more Identities have Attack Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking', Skills that inflict [Sinking] Potency or Count also deal +20% damage (including 'Unique Sinking' and Backup Units; excluding E.G.O Skills)\n · If the target is at -45 SP, deal additional +10% damage\n\n- When 10 or more Identities have Attack Skills that inflict [Sinking] Potency, Count, or 'Unique Sinking', Plus Coin Skills that inflict [Sinking] Potency or Count also gain Coin Power +1 (including 'Unique Sinking' and Backup Units; excluding E.G.O Skills)\n · Minus Coin Skills: Instead of gaining Coin Power, gain Base Power +(4 / # of Coins) (min 1; rounded down)
   PL: Na początku tury, jeżeli suma Mocy [Sinking] i Liczników [Sinking] wszystkich wrogów wynosi co najmniej 30, stosuje poniższe efekty\n\n- Umiejętności nakładające Moc [Sinking] lub Liczniki [Sinking] zyskują Moc Końcową +1 (wliczając Szczególne Zatonięcie; poza Umiejętnościami E.G.O)\n\n- Jeżeli co najmniej 6 Tożsamości ma Umiejętności ataku nakładające Moc [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie, Umiejętności nakładające Moc [Sinking] lub Liczniki [Sinking] zadają dodatkowo +20% obrażeń (wliczając Szczególne Zatonięcie; poza Umiejętnościami E.G.O; wliczając jednostki zapasowe)\n · Jeżeli Poczytalność atakowanego celu wynosi -45, dodatkowe obrażenia +10%\n\n- Jeżeli co najmniej 10 Tożsamości ma Umiejętności ataku nakładające Moc [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie, Umiejętności monety Plus nakładające Moc [Sinking] lub Liczniki [Sinking] zyskują dodatkowo Moc Monet +1 (wliczając Szczególne Zatonięcie; poza Umiejętnościami E.G.O; wliczając jednostki zapasowe)\n · Umiejętności monety Minus zamiast Mocy Monet zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)

1063. [AI · name] 먹장구름
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9211].name
   EN: Raincloud
   PL: Deszczowa Chmura

1064. [AI · desc] 편성된 피쿼드호 소속 인격이 3인 이상일 때 발동 (대기 인원 포함)\n\n[Laceration] 또는 특수 출혈이 부여된 적에게 공격 스킬 적중 시 [Breath] 횟수 2 증가 또는 [Breath] 3 얻음 (인격별 턴당 3회 발동)\n\n스킬 적중 시 크리티컬이 발생했다면, 80% 확률로 다음 턴에 [PenetrateResultUp] 1 얻음 (인격별 턴당 2회 발동, E.G.O 스킬 포함, 반격 포함)\n- 피쿼드호 소속 인격이면, 추가로 다음 턴에 [PlusCoinValueUp] 1 얻음 (인격별 턴당 1회 발동)\n\n기본 스킬로 크리티컬 앞면 적중 시 해당 코인으로 부여하는 부정적인 효과의 수치가 1 증가함 (인격별 턴당 1회 발동, E.G.O 스킬 제외, 반격 포함)\n\n적 또는 아군 사망 시 이번 전투동안 피쿼드호 소속 인격이 매턴 [PenetrateResultUp] 1, [Protection] 1, [CriticalDamageUp] 1 얻음 (전투당 최대 3회 발동)\n\n피쿼드호 소속의 인원이 공격을 적중했으면, 편성 순서가 가장 빠른 피쿼드호 소속 인격의 정신력 7 회복 (스킬당 1회)\n\n아군이 적 처치 시 편성 순서가 가장 빠른 피쿼드호 소속 인격의 정신력이 감소했으면, 정신력 15 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9212].desc
   EN: Activates when there are 3 or more The Pequod-faction Identities (counting Backup units)\n\nOn Hit with an Attack Skill against enemies with [Laceration] or 'Unique Bleed': Gain 3 [Breath] or +2 [Breath] Count (3 times per turn per Identity)\n\nOn Crit: 80% chance to gain 1 [PenetrateResultUp] next turn (2 times per turn per Identity; including E.G.O Skills and Counter Skills)\n- The Pequod-faction Identities gain 1 [PlusCoinValueUp] next turn as well (once per turn per Identity)\n\nOn Crit Heads Hit with a Base Skill: Inflict +1 more of the negative effect with that Coin (once per turn per Identity; including Counter Skills and excluding E.G.O Skills)\n\nOn enemy or ally death, The Pequod-faction Identities gain 1 [PenetrateResultUp], 1 [Protection], and 1 [CriticalDamageUp] each turn for the rest of this Encounter (3 times per Encounter)\n\nIf one of The Pequod-faction Identities attacks and hits an enemy, heal 7 SP for The Pequod-faction Identity with the earliest Deployment order (once per Skill)\n\nWhen an ally kills an enemy, heal 15 SP for The Pequod-faction Identity with the earliest Deployment order if said Identity lost SP
   PL: Uruchamia się, gdy w zespole są co najmniej 3 Tożsamości załogi Pequod (wliczając jednostki zapasowe)\n\nPrzy trafieniu Umiejętnością ataku wroga z nałożonym [Laceration] lub Szczególnym Krwawieniem, zwiększa Liczniki [Breath] o 2 lub zyskuje 3 [Breath] (3 razy na turę na Tożsamość)\n\nPrzy trafieniu Umiejętnością z Trafieniem Krytycznym, z 80% szansą zyskuje 1 [PenetrateResultUp] na następną turę (2 razy na turę na Tożsamość; wliczając Umiejętności E.G.O i Kontry)\n- Jeżeli Tożsamość należy do załogi Pequod, dodatkowo zyskuje 1 [PlusCoinValueUp] na następną turę (1 raz na turę na Tożsamość)\n\nPrzy trafieniu Awersu z Trafieniem Krytycznym Umiejętnością podstawową, wartość ujemnych efektów nakładanych tą monetą rośnie o 1 (1 raz na turę na Tożsamość; poza Umiejętnościami E.G.O; wliczając Kontry)\n\nGdy ginie wróg lub sojusznik, przez resztę tej walki Tożsamości załogi Pequod zyskują co turę 1 [PenetrateResultUp], 1 [Protection] i 1 [CriticalDamageUp] (maks. 3 razy na walkę)\n\nJeżeli Tożsamość załogi Pequod trafiła wroga atakiem, Tożsamość załogi Pequod przydzielona najwcześniej w kolejności odzyskuje 7 Poczytalności (1 raz na Umiejętność)\n\nGdy sojusznik pokona wroga, jeżeli Poczytalność Tożsamości załogi Pequod przydzielonej najwcześniej w kolejności jest obniżona, odzyskuje ona 15 Poczytalności

1065. [AI · name] 모든 악의 끝
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9212].name
   EN: The End of all Evil
   PL: Koniec wszelkiego Zła

1066. [AI · desc] 혈귀인 모든 아군의 기본 스킬 코인 위력 +1, 자신의 ([BloodDinner_Accumulation] / 10)%만큼 스킬 <noparse>피해량 증가</noparse>\n\n턴 종료 시, [Laceration]을 보유한 아군 중 가장 체력이 적은 인격 2명이 자신의 최대 체력의 5%만큼 체력을 회복하고 다음 턴 시작시 [SwirlingBloodPersonality] 10 얻음\n\n적 처치시, 해당 적의 (본체 최대 체력/10)만큼 [BloodDinner] 생성 (최대 50)\n\n턴 종료시 이번 턴에 사망한 아군이 있으면, 다음 턴에 모든 아군이 [Enhancement] 2 얻음\n\n적이 증원되는 전투에서 새로운 적이 등장하면, 전투 시작 시 해당 적에게 [Laceration] 5, [Laceration] 횟수 3 부여.\n아군에 <혈귀>가 있다면, 적이 증원될 때 모든 적의 [Laceration]을 2회 발동시키고, 모든 적의 [Laceration] 횟수 2 감소
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].desc
   EN: All Bloodfiend allies: Base Skill Coin Power +1, deal +([BloodDinner_Accumulation] / 10)% Skill damage\n\nTurn End: Among allies with [Laceration], 2 allies with the least HP heal 5% HP and gain 10 [SwirlingBloodPersonality] at next Turn Start\n\nOn enemy Kill, increase [BloodDinner] by (enemy Core max HP / 10) (max 50)\n\nTurn End: If an ally died this turn, all allies gain 2 [Enhancement] next turn\n\nIn Encounters where backup enemies appear: When new enemies appear, inflict 5 [Laceration] and +3 [Laceration] Count against them at Combat Start.\nIf there is a <Bloodfiend> among allies: When new enemies enter the battle, activate [Laceration] on all enemies twice and reduce their [Laceration] Count by 2
   PL: Podstawowe Umiejętności wszystkich sojuszników Krwiożerców zyskują Moc Monet +1, a Umiejętności zadają obrażenia <noparse>+([BloodDinner_Accumulation] / 10)%</noparse>\n\nNa koniec tury 2 Tożsamości z najmniej HP spośród sojuszników z [Laceration] odzyskują HP równe 5% własnego Maks. HP i zyskują 10 [SwirlingBloodPersonality] na początku następnej tury\n\nPrzy zabiciu wroga generuje [BloodDinner] w wysokości (Maks. HP korpusu wroga/10) (maks. 50)\n\nNa koniec tury, jeżeli w tej turze zginął sojusznik, wszyscy sojusznicy zyskują 2 [Enhancement] na następną turę\n\nW potyczkach, w których wrogowie mają posiłki: gdy pojawi się nowy wróg, nakłada na niego na początku walki 5 [Laceration] i 3 Licznika [Laceration].\nJeżeli wśród sojuszników jest <Krwiożerca>: gdy pojawia się nowy wróg, wywołuje [Laceration] na wszystkich wrogach 2 razy i zmniejsza Liczniki [Laceration] wszystkich wrogów o 2

1067. [AI · name] 미니어처 대관람차
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].name
   EN: Miniature Ferris Wheel
   PL: Miniatura Kolejki Górskiej

1068. [AI · desc] 적에게 [VibrationIgnition]이 있을 경우 다음 효과 적용\n- 기본 스킬 적중 시 [Combustion] 위력 1 부여 (스킬당 최대 3회)\n- 기본 스킬 적중 시 [VibrationIgnition]이 15 이상이면, [Combustion] 횟수 1 증가 (스킬당 최대 2회)\n- [Combustion] 3당, [VibrationExplosion]로 인한 흐트러짐 손상 +1% (최대 15%)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].desc
   EN: If the enemy has [VibrationIgnition], apply the following effects:\n- On Base Skill Hit, inflict 1 [Combustion] (3 times per Skill)\n- On Base Skill Hit, if the enemy has 15+ [VibrationIgnition], inflict +1 [Combustion] Count (2 times per Skill)\n- For every 3 [Combustion], +1% to Stagger Threshold raised by [VibrationExplosion] (max 15%)
   PL: Jeżeli wróg ma [VibrationIgnition], stosuje efekty:\n- Przy trafieniu Umiejętnością podstawową nakłada 1 Moc [Combustion] (maks. 3 razy na Umiejętność)\n- Przy trafieniu Umiejętnością podstawową, jeżeli wróg ma [VibrationIgnition] co najmniej 15, zwiększa Liczniki [Combustion] o 1 (maks. 2 razy na Umiejętność)\n- Za każde 3 [Combustion] Oszołomienie wywołane przez [VibrationExplosion] podnosi Próg +1% (maks. 15%)

1069. [AI · name] 달궈진 망치
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].name
   EN: Searing Hammer
   PL: Żarzący się Młot

1070. [AI · desc] [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬 3의 합 위력 +2, 피해량 +30%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9215].desc
   EN: Skill 3 that inflicts [Combustion] Potency, Count, or 'Unique Burn': Clash Power +2 and deal +30% damage
   PL: Umiejętności 3 nakładające Moc [Combustion], Liczniki [Combustion] lub Szczególne Podpalenie zyskują Moc Starcia +2 i +30% obrażeń

1071. [AI · name] 붉은색 넥타이
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9215].name
   EN: Red Necktie
   PL: Czerwony Krawat

1072. [AI · desc] 턴 시작 시, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n리우 협회 소속 인격의 기본 공격 스킬의 더하기 코인 위력 +2 (빼기 코인 스킬일 경우, 기본 위력 +(8/코인 수) (최소 1, 소수점 버림))\n\n[Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬 3이 아닌 스킬의 피해량 +20%. (E.G.O 스킬 포함)\n\n[Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 스킬 3의 더하기 코인 위력 +1 (빼기 코인 스킬일 경우, 기본 위력 +(4/코인 수) (최소 1, 소수점 버림)), 피해량 +30%.\n- 동일한 소속 인격을 편성한 수당 해당 소속 인격의 해당 스킬 피해량 5% 증가 (최대 20%, 대기 인원 포함)\n\n턴 종료 시 정신력이 가장 낮은 아군 2명의 정신력 8 회복\n- 대상의 정신력이 0 이하면, 추가로 5 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9216].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Combustion] Potency, Count, or 'Unique Burn'. (except E.G.O Skills; except Backup Units)\n\nLiu Association Identities: Base Attack Skills gain Plus Coin Power +2 (Minus Coin Skills gain Base Power +(8 / # of Coins) (min 1; rounded down))\n\nNon-Skill 3 Skills (including E.G.O Skills) that inflict [Combustion] Potency, Count or 'Unique Burn' deal +20% damage\n\nSkill 3 that inflicts [Combustion] Potency, Count, or 'Unique Burn' gain Plus Coin Power +1 (Minus Coin Skills gain Base Power +(4 / # of Coins) (min 1; rounded down)) and deal +30% damage \n- Identities in a faction deal +5% damage for every same-faction Identity in the Team (max 20%; including Backup Units)\n\nTurn End: 2 allies with the least SP heal 8 SP\n- If affected allies are at 0 SP or lower, heal 5 additional SP
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Combustion], Liczniki [Combustion] lub Szczególne Podpalenie, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; bez jednostek zapasowych)\n\nPodstawowe Umiejętności ataku Tożsamości Stowarzyszenia Liu zyskują Moc Monety Plus +2 (Umiejętności monety Minus zyskują Moc Bazową +(8/liczba monet) (min. 1, zaokrąglając w dół))\n\nUmiejętności inne niż Umiejętność 3 nakładające Moc [Combustion], Liczniki [Combustion] lub Szczególne Podpalenie zadają +20% obrażeń (wliczając Umiejętności E.G.O).\n\nUmiejętności 3 nakładające Moc [Combustion], Liczniki [Combustion] lub Szczególne Podpalenie zyskują Moc Monety Plus +1 (Umiejętności monety Minus zyskują Moc Bazową +(4/liczba monet) (min. 1, zaokrąglając w dół)) i zadają +30% obrażeń.\n- Za każdą Tożsamość tego samego Stowarzyszenia w zespole Umiejętności te zadają +5% obrażeń (maks. 20%, z jednostkami zapasowymi)\n\nNa koniec tury 2 sojuszników o najniższej Poczytalności odzyskuje 8 Poczytalności\n- Jeżeli Poczytalność celu wynosi 0 lub mniej, odzyskuje dodatkowo 5

1073. [AI · name] 제식 복장 - 리우 협회
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9216].name
   EN: Uniform - Liu Assoc.
   PL: Mundur - Stowarzyszenie Liu

1074. [AI · desc] 공격 종료 시 [IndexPrescriptTargetToEnemy]이 사망했으면, [IndexPrescriptTargetToEnemy]을 처치한 아군이 다음 턴에 [AzureResultUp] 1 얻고 생존한 무작위 적 1명의 [Sinking] 횟수 3 증가 (턴당 1회)\n- [IndexPrescriptTargetToEnemy]을 처치한 아군이 검지 소속 인격이면, [AzureResultUp] 대신 다음 턴에 [Enhancement] 1 얻음. (턴당 1회)\n\n턴 종료 시 검지 소속이면, 최대 체력의 (보유한 [KarmaOfIndexAlly] 수치)%만큼 피해를 입음.\n(이 효과로 흐트러짐 상태가 되지 않으며, 최대 체력의 20% 미만으로 체력이 감소하지 않음)\n이후 해당 효과로 피해를 입은 인격이 다음 턴에 (보유한 [KarmaOfIndexAlly] 수치/5) 만큼 [ResultEnhancement] 얻음 (최대 2)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9217].desc
   EN: Attack End: If [IndexPrescriptTargetToEnemy] is killed, the Identity who attacked and killed [IndexPrescriptTargetToEnemy] gains 1 [AzureResultUp] next turn; inflict +3 [Sinking] Count to 1 random surviving enemy (once per turn)\n- If the unit that killed [IndexPrescriptTargetToEnemy] is in The Index faction, gain 1 [Enhancement] instead of [AzureResultUp] next turn (once per turn)\n\nTurn End: The Index faction units take ([KarmaOfIndexAlly] Stack on self)% HP damage.\n(Does not get Staggered due to this effect; this damage does not reduce the allies' HP below 20% HP)\nThen, Identities who took damage due to the above effect gain ([KarmaOfIndexAlly] Stack on self / 5) [ResultEnhancement] next turn (max 2)
   PL: Na koniec ataku, jeżeli [IndexPrescriptTargetToEnemy] ginie, sojusznik, który pokonał [IndexPrescriptTargetToEnemy], zyskuje 1 [AzureResultUp] na następną turę, a Liczniki [Sinking] 1 losowego przeżyłego wroga rosną o 3 (1 raz na turę)\n- Jeżeli sojusznikiem, który pokonał [IndexPrescriptTargetToEnemy], jest Tożsamość Wskazującego, zamiast [AzureResultUp] zyskuje 1 [Enhancement] na następną turę (1 raz na turę)\n\nNa koniec tury jednostki Wskazującego otrzymują obrażenia równe (posiadana wartość [KarmaOfIndexAlly])% Maks. HP.\n(Z powodu tego efektu nie ulega Oszołomieniu, a HP nie maleje poniżej 20% Maks. HP)\nNastępnie Tożsamość, która otrzymała obrażenia od tego efektu, zyskuje (posiadana wartość [KarmaOfIndexAlly]/5) [ResultEnhancement] na następną turę (maks. 2)

1075. [AI · name] 누군가의 단말기
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9217].name
   EN: Someone's Device
   PL: Czyjeś Urządzenie

1076. [AI · desc] 전 턴에 스킬 효과로 [Sinking], [Sinking] 횟수 또는 특수 침잠을 부여했으면, 턴 시작 시 [Breath] 위력 3 또는 [Breath] 횟수 2 얻음 (인격 별로 턴당 1회)\n\n이번 전투 동안 해당 효과로 [Breath]을 누적 3회 이상 얻었으면, 다음 턴 부터 해당 수감자의 크리티컬 피해량 +30%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9218].desc
   EN: Identities that inflicted [Sinking], [Sinking] Count, or 'Unique Sinking', gain 3 [Breath] or +2 [Breath] Count at Turn Start (once per turn per Identity)\n\nDuring the Encounter, if an Identity has gained [Breath] 3 times due to the above effect, starting from the next turn, the said Sinner deals +30% damage on Critical Hit
   PL: Tożsamości, które w poprzedniej turze nałożyły [Sinking], Liczniki [Sinking] lub Szczególne Zatonięcie efektem Umiejętności, na początku tury zyskują 3 Moc [Breath] lub 2 Liczniki [Breath] (1 raz na turę na Tożsamość)\n\nJeżeli w tej walce Tożsamość zyskała dzięki temu efektowi [Breath] łącznie 3 razy lub więcej, począwszy od następnej tury ten Grzesznik zadaje +30% obrażeń Trafieniami Krytycznymi

1077. [AI · name] 지령의 보살핌
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9218].name
   EN: Providence of the Prescript
   PL: Opatrzność Nakazu

1078. [AI · desc] 적에게 동일한 공격 유형의 스킬이 12번 적중 할 시 해당 공격 유형의 물리 내성 +0.1 (환상체일 경우 모든 부위, 적 별로 전투당 3회 적용, 이 효과로 내성은 2.0 초과가 될 수 없음)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9219].desc
   EN: When Skills of the same Attack Type hit an enemy 12 times, the enemy gains +0.1 Resistance against that Attack Type (3 times per Encounter per enemy/Abnormality Parts; this effect cannot raise Resistance value over 2.0)
   PL: Gdy wroga trafią 12 razy Umiejętności tego samego typu ataku, jego odporność fizyczna na ten typ ataku +0,1 (w przypadku Anomalii — wszystkie Partie; 3 razy na walkę na wroga; dzięki temu efektowi odporność nie może przekroczyć 2.0)

1079. [AI · name] 만능 도구
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9219].name
   EN: Omni-tool
   PL: Uniwersalne Narzędzie

1080. [AI · desc] 턴 시작 시, [HitResultUp] 1 얻음\n\n질투 완전 공명을 발동하였다면, 전투 시작 시 [HitDamageUp] 1 얻음\n\n중지 소속 인격이 4인 이상 있다면, 스테이지 시작 시 무작위 적 1명에게 [RetaliationBook] 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9220].desc
   EN: Turn Start: Gain 1 [HitResultUp]\n\nCombat Start: Gain 1 [HitDamageUp] if Envy A-Reson. is activated\n\nEncounter Start: If there are 4 or more The Middle-faction Identities on the battlefield, apply [RetaliationBook] to a random enemy
   PL: Na początku tury zyskuje 1 [HitResultUp]\n\nPrzy wywołaniu Pełnego Rezonansu Zazdrości, zyskuje na początku walki 1 [HitDamageUp]\n\nJeżeli na polu są co najmniej 4 Tożsamości Środkowego, na początku spotkania nakłada [RetaliationBook] na 1 losowego wroga

1081. [AI · name] 도둑맞은 해결사 잡지
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9220].name
   EN: Stolen Fixer Magazine
   PL: Skradzione Czasopismo Fixerów

1082. [AI · desc] 질투 속성 스킬 또는 반격 스킬 적중 시 [Laceration] 횟수 또는 [Combustion] 횟수 1 증가 (턴당 3회)\n\n전투 중 적의 [Laceration] 횟수가 1 아래로 떨어질 때, 해당 적이 보유한 [Combustion] 횟수가 2 이상이면, [Laceration] 횟수 대신 [Combustion] 횟수 감소 (턴당 3회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9221].desc
   EN: On Hit with Envy Skill or Counter Skill, inflict +1 [Laceration] Count or +1 [Combustion] Count (3 times per turn)\n\nWhen [Laceration] Count on an enemy drops below 1 during combat, reduce [Combustion] Count instead if said enemy has 2+ [Combustion] Count (3 times per turn)
   PL: Przy trafieniu Umiejętnością Grzechu Zazdrości lub Umiejętnością Kontry, zwiększa Liczniki [Laceration] lub Liczniki [Combustion] o 1 (3 razy na turę)\n\nGdy w trakcie walki Liczniki [Laceration] wroga spadną poniżej 1, jeżeli ten wróg ma co najmniej 2 Liczniki [Combustion], zmniejsza zamiast tego Liczniki [Combustion] (3 razy na turę)

1083. [AI · desc] [Laceration]이 15이상 있는 적에게 더하기 코인 공격 스킬 적중 시 정신력 3 회복 (인격 별로 턴당 1회)\n- 자신 혹은 대상이 부정적인 효과가 3개 이상이면, 대신 정신력 6 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9222].desc
   EN: On Hit with Plus Coin Attack Skills against an enemy that has 15+ [Laceration], heal 3 SP (once per turn for each Identity)\n- If said Identity or target has 3+ types of negative effects, heal 6 SP instead
   PL: Przy trafieniu Umiejętnością ataku z monetą Plus wroga z co najmniej 15 [Laceration], odzyskuje 3 Poczytalności (1 raz na turę na Tożsamość)\n- Jeżeli ta Tożsamość lub cel ma co najmniej 3 ujemne efekty, zamiast tego odzyskuje 6 Poczytalności

1084. [AI · name] 새하얀 캔버스
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9222].name
   EN: Pure-white Canvas
   PL: Śnieżnobiałe Płótno

1085. [AI · desc] 약지 소속 인격이 [Inspire]을 얻음\n\n[Inspire]을 보유한 약지 소속 인격의 색욕 속성 또는 참격 속성 스킬이 적중한 적에게 다음 턴에 [ObjectOfExploration] 부여\n- 적이 [ObjectOfExploration]를 이미 보유했을 시, [ObjectOfExploration]이 [PaintingMaterial]로 교체됨\n\n[PaintingMaterial]가 있는 대상을 [Inspire]을 보유한 약지 소속 인격이 처치했으면, 다음 턴에 [PlusCoinValueUp] 1 얻음 (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9223].desc
   EN: The Ring-faction Identities gain [Inspire]\n\nIf The Ring-faction Identity with [Inspire] hits an enemy with Lust or Slash Skills, inflict [ObjectOfExploration] on said enemy next turn\n- If the enemy already has [ObjectOfExploration], replace [ObjectOfExploration] with [PaintingMaterial]\n\nIf The Ring-faction Identity with [Inspire] kills an enemy that has [PaintingMaterial], said Identity gains 1 [PlusCoinValueUp] next turn (once per turn)
   PL: Tożsamości Serdecznego zyskują [Inspire]\n\nWrogowie trafieni Umiejętnościami Grzechu Żądzy lub Cięcia Tożsamości Serdecznego z [Inspire] otrzymują [ObjectOfExploration] na następną turę\n- Jeżeli wróg już posiada [ObjectOfExploration], [ObjectOfExploration] zostaje zastąpiony [PaintingMaterial]\n\nJeżeli Tożsamość Serdecznego z [Inspire] pokona cel z [PaintingMaterial], zyskuje 1 [PlusCoinValueUp] na następną turę (1 raz na turę)

1086. [AI · name] 범작
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9223].name
   EN: Average Artwork
   PL: Przeciętne Dzieło

1087. [AI · desc] 약지 소속 인격이 [Inspire]을 얻음\n\n[Inspire]을 보유한 약지 소속 인격의 공격 스킬이 적중한 적에게 [ObjectOfExploration] 부여\n- 적이 [ObjectOfExploration]를 이미 보유했을 시, [ObjectOfExploration]이 [PaintingMaterial]로 교체됨\n\n[PaintingMaterial]가 있는 대상을 [Inspire]을 보유한 약지 소속 인격이 처치했으면,\n해당 약지 소속 인격이 [Inspire]을 잃고 [GreatAesthetics]을 얻음\n\n[Laceration]이 15이상 있는 적에게 더하기 코인 공격 스킬 적중 시 정신력 3 회복 (인격 별로 턴당 1회)\n- 자신 혹은 대상이 부정적인 효과가 3개 이상이면, 대신 정신력 6 회복
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9224].desc
   EN: The Ring-faction Identities gain [Inspire]\n\nIf The Ring-faction Identity with [Inspire] hits an enemy, inflict [ObjectOfExploration] on said enemy\n- If the enemy already has [ObjectOfExploration], replace [ObjectOfExploration] with [PaintingMaterial]\n\nIf The Ring-faction Identity with [Inspire] kills an enemy that has [PaintingMaterial], said Identity loses [Inspire] and gains [GreatAesthetics]\n\nOn Hit with Plus Coin Attack Skills against an enemy that has 15+ [Laceration], heal 3 SP (once per turn for each Identity)\n- If said Identity or target has 3+ types of negative effects, heal 6 SP instead
   PL: Tożsamości Serdecznego zyskują [Inspire]\n\nWrogowie trafieni Umiejętnościami ataku Tożsamości Serdecznego z [Inspire] otrzymują [ObjectOfExploration]\n- Jeżeli wróg już posiada [ObjectOfExploration], [ObjectOfExploration] zostaje zastąpiony [PaintingMaterial]\n\nJeżeli Tożsamość Serdecznego z [Inspire] pokona cel z [PaintingMaterial],\nta Tożsamość Serdecznego traci [Inspire] i zyskuje [GreatAesthetics]\n\nPrzy trafieniu Umiejętnością ataku z monetą Plus wroga z co najmniej 15 [Laceration], odzyskuje 3 Poczytalności (1 raz na turę na Tożsamość)\n- Jeżeli ta Tożsamość lub cel ma co najmniej 3 ujemne efekty, zamiast tego odzyskuje 6 Poczytalności

1088. [AI · name] 수작
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9224].name
   EN: Exquisite Artwork
   PL: Mistrzowskie Dzieło

1089. [AI · desc] 수비 스킬 사용 시 다음 턴에 스킬 3 피해량 +10% (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9225].desc
   EN: Allies who use Defense Skill deal +10% damage with Skill 3 next turn (once per turn)
   PL: Przy użyciu Umiejętności obronnej zyskuje +10% obrażeń Umiejętności 3 na następną turę (1 raz na turę)

1090. [AI · desc] 전투 시작 시 보호막이 있으면, [CriticalDamageUp] 1 얻음\n아군의 스킬이 크리티컬 적중 시, 다음 턴에 해당 아군이 ([Breath] 수치/5)만큼 보호막을 얻음 (최대 15)\n\n[거미집 소지 제자 싱클레어 전용 효과]\n전투 종료 시, 자신의 [Breath] 횟수가 30을 초과하면, [Breath] 횟수를 10 소모하여 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림 (턴당 1회)\nE.G.O 기프트 ‘캐스크 스피리츠’의 효과 중 전투 종료 시, 자신의 [Breath] 위력이 40을 초과하면, [Breath] 위력을 15 소모하여 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림 효과를 적용 받지 않음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9226].desc
   EN: Combat Start: Allies with Shield gain 1 [CriticalDamageUp]\nOn Crit with ally Skill, said ally gains Shield equal to ([Breath] / 5) for the next turn (max 15)\n\n[The House of Spiders: The Pinky Apprentice Sinclair exclusive effect]\nCombat End: At more than 30 [Breath] Count, consume 10 [Breath] Count to Discard 1 Skill of the lowest Rank in all of this unit's Skill Slots (once per turn)\n\nAmong the E.G.O Gift "Cask Spirits" effects, the following does not apply to this unit:\n"Combat End: at more than 40 [Breath] Potency, consume 15 [Breath] Potency to Discard 1 Skill of the lowest rank in all of that unit's Skill Slots (once per turn for each character)"
   PL: Na początku walki sojusznicy z Tarczą zyskują 1 [CriticalDamageUp]\nPrzy trafieniu Umiejętnością sojusznika z Trafieniem Krytycznym, ta Tożsamość zyskuje Tarczę równą (wartość [Breath]/5) na następną turę (maks. 15)\n\n[Efekt wyłącznie dla Domu Pajęczyn: Ucznia Małego Palca Sinclaira]\nNa koniec walki, jeżeli Liczniki [Breath] przekraczają 30, zużywa 10 Liczników [Breath], by odrzucić 1 Umiejętność o najniższej Randze ze wszystkich swoich slotów Umiejętności (1 raz na turę)\nNie stosuje efektu Daru E.G.O „Trunek z Beczki”: na koniec walki, jeżeli Moc [Breath] przekracza 40, zużycia 15 Mocy [Breath], by odrzucić 1 Umiejętność o najniższej Randze ze wszystkich swoich slotów Umiejętności

1091. [AI · name] 누군가의 푸른 검
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9226].name
   EN: Someone's Azure Blade
   PL: Czyjś Błękitny Miecz

1092. [AI · desc] 전투를 6회 승리할 시 해당 E.G.O 기프트가 변경됨\n{0}\n\n모든 아군이 받는 피해 20% 증가, 합위력 -1
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9227].desc
   EN: This E.G.O Gift changes after 6 Encounter wins\n{0}\n\nFor all allies: Take +20% damage, Clash Power -1
   PL: Po 6 wygranych walkach ten Dar E.G.O się zmienia\n{0}\n\nWszyscy sojusznicy otrzymują +20% obrażeń, Moc Starcia maleje o 1

1093. [AI · name] 귀기 서린 환도
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9227].name
   EN: Baleful Hwando
   PL: Hwando Przesiąknięte Złem

1094. [AI · desc] 모든 아군이 가하는 피해 25% 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9228].desc
   EN: All allies deal +25% damage
   PL: Wszyscy sojusznicy zadają +25% obrażeń

1095. [AI · name] 신검합일
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9228].name
   EN: One with the Blade
   PL: Jedność z Ostrzem

1096. [AI · desc] 전투를 6회 승리할 시 해당 E.G.O 기프트가 변경됨\n{0}\n\n모든 아군의 속도 최소, 최댓값 5 감소 (1미만으로 내려가지 않음)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9229].desc
   EN: This E.G.O Gift changes after 6 Encounter wins\n{0}\n\nMin & Max Speed -5 for all allies (this effect cannot reduce Speed below 1)
   PL: Po 6 wygranych walkach ten Dar E.G.O się zmienia\n{0}\n\nMin. i Maks. Szybkość wszystkich sojuszników maleje o 5 (nie maleje poniżej 1)

1097. [AI · name] 빛바랜 건틀릿
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9229].name
   EN: Tarnished Gauntlet
   PL: Wyblakły Gauntlet

1098. [AI · desc] 모든 아군의 속도 최소, 최댓값 3 증가\n자신보다 속도가 4 이상 느린 대상에게 스킬의 최종 위력 +2\n적에게 공격 적중 시 다음 턴에 속박 1 부여 (턴당 4회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9230].desc
   EN: Min & Max Speed +3 for all allies\nFinal Power +2 when using Skills against slower targets with 4+ Speed difference\nOn Hit against an enemy, inflict 1 Bind next turn (4 times per turn)
   PL: Min. i Maks. Szybkość wszystkich sojuszników rośnie o 3\nUmiejętności zyskują Moc Końcową +2 na celach wolniejszych o co najmniej 4 Szybkości\nPrzy trafieniu atakiem wroga, nakłada 1 Spętania na następną turę (4 razy na turę)

1099. [AI · name] 황금빛 시간
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9230].name
   EN: Golden Hour
   PL: Złota Godzina

1100. [AI · desc] 전투를 6회 승리할 시 해당 E.G.O 기프트가 변경됨\n{0}\n\n턴 시작 시 흐트러짐 상태가 아닌 무작위 아군 1명 강제 흐트러짐 발생
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9231].desc
   EN: This E.G.O Gift changes after 6 Encounter wins\n{0}\n\nTurn Start: A random ally who is not Staggered enters a forced Stagger state
   PL: Po 6 wygranych walkach ten Dar E.G.O się zmienia\n{0}\n\nNa początku tury 1 losowy sojusznik nieoszołomiony doznaje wymuszonego Oszołomienia

1101. [AI · name] 그날의 기록
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9231].name
   EN: Record Logs of That Day
   PL: Zapisy Tamtego Dnia

1102. [AI · desc] 피해로 인한 흐트러짐 상태가 되었을 때 흐트러짐 상태를 해제. 최대 체력의 50%만큼 보호막을 얻고, 자신에게 부여된 해제 가능한 부정적인 효과 중 무작위 1개 제거\n(강제 흐트러짐 제외, 전투당 2회 발동)\n위 효과 발동 후 다음 턴 시작 시 호흡 위력 20 얻음 (턴당 1회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9232].desc
   EN: When Staggered due to damage, recover from Stagger; then gain Shield equal to 50% of Max HP and remove 1 random removable negative effect on self (excluding forced Staggers, 2 times per Encounter)\n\nGain 20 Poise at the start of the next turn after activating the above effect (once per turn)
   PL: Gdy jednostka ulega Oszołomieniu od obrażeń, wychodzi z Oszołomienia; zyskuje Tarczę równą 50% Maks. HP i usuwa 1 losowy ujemny efekt z odwracalnych nałożonych na siebie\n(poza wymuszonym Oszołomieniem; 2 razy na walkę)\nNa początku tury następującej po wywołaniu powyższego efektu zyskuje 20 Mocy Oddechu (1 raz na turę)

1103. [AI · desc] 층 클리어 시 보유한 코스트가 1.5배씩 늘어남\n\n- 보유한 기프트 개수 1개당, 피해량 0.5% 증가 (현재 {0}%. 최대 100%)\n- 보유한 기프트 개수 20개당, 턴 시작 시 [Enhancement] 1 얻음 (현재 {1} 얻음. 최대 10)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9242].desc
   EN: Multiply Cost owned by 1.5 upon clearing a Floor\n\n- Deal +0.5% damage for every E.G.O Gift owned (Current: +{0}%; max 100%)\n- Turn Start: Gain 1 [Enhancement] for every 20 E.G.O Gift owned (Current Stack: {1}; max 10)
   PL: Po ukończeniu piętra posiadany Koszt rośnie 1,5 razy\n\n- Za każdy posiadany Dar E.G.O obrażenia +0,5% (obecnie {0}%. maks. 100%)\n- Za każde 20 posiadanych Darów E.G.O na początku tury zyskuje 1 [Enhancement] (obecnie zyskuje {1}. maks. 10)

1104. [AI · desc] [편성 순서 1번 인격 전용 효과]\n스테이지 시작시, [KAmpouleMirror] 1 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9250].desc
   EN: [Effects apply only to #1 Deployed Identity]\nEncounter Start: Gain 1 [KAmpouleMirror]
   PL: [Efekt wyłącznie dla Tożsamości przydzielonej na 1. pozycji]\nNa początku spotkania zyskuje 1 [KAmpouleMirror]

1105. [AI · name] 보급형 K사 앰플
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9250].name
   EN: Mid-range K Corp. Ampule
   PL: Ampułka Seryjna Korporacji K

1106. [AI · desc] [Combustion] 위력 최댓값 +30\n\n[Combustion]을 보유한 대상과 합 승리시, 대상의 [Combustion] 1회 발동, 대상의 [Combustion] 횟수 1 감소 (인격당 1회)\n\n[Combustion]을 보유한 적에게 스킬 사용시, 메인 타겟의 ([Combustion] 위력 / 10) 만큼 해당 스킬의 공격 레벨이 증가 (최대 8)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9251].desc
   EN: Max [Combustion] Potency +30\n \nOn Clash Win against targets that have [Combustion], activate [Combustion] on target once and reduce the target's [Combustion] Count by 1 (once per Identity)\n\nOn Skill Use against enemies that have [Combustion], the said Skill gains Offense Level equal to ([Combustion] Potency on the main target / 10) (max 8)
   PL: Maks. Mocy [Combustion] +30\n\nPrzy wygranej Starciu z celem posiadającym [Combustion], wywołuje [Combustion] celu 1 raz, a Liczniki [Combustion] celu maleją o 1 (1 raz na Tożsamość)\n\nPrzy użyciu Umiejętności na wrogu posiadającym [Combustion], Poziom Ataku tej Umiejętności rośnie o (Moc [Combustion] głównego celu/10) (maks. 8)

1107. [AI · name] 불타는 운명
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9251].name
   EN: Burning Fate
   PL: Płonący Los

1108. [AI · desc] N사 광신도 소속이면, 기본 스킬의 기본 위력 +3\n\nN사 광신도 소속 인격이 [AssemblePersonality]을 얻을 때, 모든 N사 광신도 소속 인격도 해당 수치만큼 [AssemblePersonality] 얻음 (턴당 1회, 본인 포함)\n- 색욕 완전 공명이 있으면, 부여량 3배로 적용\n\n스테이지 시작시 모든 적에게 [NailPersonality] 2 부여\n\nN사 광신도 소속 인격이 [NailPersonality]이 있는 대상과 기본 스킬로 합 진행 시 [Laceration] 3 부여 (스킬당 1회)\n\nN사 광신도 소속 인격이 [NailPersonality]이 있는 대상에게 기본 스킬로 가하는 피해량 +100%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9252].desc
   EN: <noparse>N Corp. Fanatic</noparse> Identities: Base Skills gain Base Power +3\n\nWhen an <noparse>N Corp. Fanatic</noparse> Identity gains [AssemblePersonality], all <noparse>N Corp. Fanatic</noparse> Identities gain the same Stack of [AssemblePersonality] (once per turn including the first unit)\n- If there is a Lust A-Reson., triple the Stack gained\n\nEncounter Start: Inflict 2 [NailPersonality] on all enemies\n\nWhen an <noparse>N Corp. Fanatic</noparse> Identity uses a Base Skill to Clash against a target that has [NailPersonality], inflict 3 [Laceration] (once per Skill)\n\n<noparse>N Corp. Fanatic</noparse> Identities deal +100% damage using Base Skills against targets that have [NailPersonality]
   PL: Jeżeli Tożsamość jest Fanatykiem Korporacji N, podstawowe Umiejętności zyskują Moc Bazową +3\n\nGdy Tożsamość Fanatyka Korporacji N zyskuje [AssemblePersonality], wszystkie Tożsamości Fanatyków Korporacji N zyskują tę samą liczbę [AssemblePersonality] (1 raz na turę, wliczając jednostkę)\n- Przy Pełnym Rezonansie Żądzy wartość nakładana jest 3 razy większa\n\nNa początku spotkania nakłada 2 [NailPersonality] na wszystkich wrogów\n\nGdy Tożsamość Fanatyka Korporacji N prowadzi Starcie podstawową Umiejętnością z celem mającym [NailPersonality], nakłada 3 [Laceration] (1 raz na Umiejętność)\n\nTożsamości Fanatyków Korporacji N zadają +100% obrażeń podstawową Umiejętnością celom posiadającym [NailPersonality]

1109. [AI · desc] 첫 턴 시작시, [BloodDinner] 300 얻음\n[BloodDinner]이 [Laceration] 효과로 생성될 때 2배로 생성됨\n[BloodDinner]을 소모하는 스킬 사용시 해당 스킬에서 소모한 값만큼 공격 종료 시에 [BloodDinner]을 추가 소모함\n\n[라만차랜드 인격 전용 효과]\n라만차랜드 소속 인격 전투 참여 시, 인격에 따라 아래 효과 적용\n- 라만차랜드 실장 돈키호테: [BloodArmorPersonalityFirst] 15 얻음\n- 라만차랜드 공주 로쟈: [BloomingThornsRodionFirst] 15 얻음\n- 라만차랜드 신부 그레고르: [BloodyHandGregFirst] 15 얻음\n- 라만차랜드 이발사 오티스: [BloodScissorPersonalityFirst] 15 얻음\n- 라만차랜드 왕자 뫼르소: [BloodArmorMeursault] 3 얻음\n\n[라만차랜드 실장 돈키호테 전용 효과]\n- 자신을 제외한 라만차랜드 소속 인격 1명당 라만차랜드 실장 돈키호테 기본 스킬의 최종 위력 +1, 가하는 피해량 +30% (최대 4, 120%, 대기 인원 포함, 사망 인원 포함, 미 편성 인원 제외)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9253].desc
   EN: First Turn Start: Increase [BloodDinner] by 300\nDouble the amount of [BloodDinner] increased by [Laceration]\nOn Use of a Skill that consumes [BloodDinner], at Attack End, consume additional [BloodDinner] equal to the amount consumed by the Skill\n\n[La Manchaland Identities Only]\nWhen a La Manchaland Identity enters the field, the Identity gains their respective effect:\n- The Manager of La Manchaland Don Quixote: Gain 15 [BloodArmorPersonalityFirst]\n- The Princess of La Manchaland Rodion: Gain 15 [BloomingThornsRodionFirst]\n- The Priest of La Manchaland Gregor: Gain 15 [BloodyHandGregFirst]\n- The Barber of La Manchaland Outis: Gain 15 [BloodScissorPersonalityFirst]\n- The Prince of La Manchaland Meursault: Gain 3 [BloodArmorMeursault]\n\n[The Manager of La Manchaland Don Quixote Only]\nThe Manager of La Manchaland Don Quixote's Base Skills gain Final Power +1 and deal +30% damage for every La Manchaland Identity in the Team (max 4; max 120%; including Backup Units; including defeated units; excluding undeployed units)
   PL: Na początku pierwszej tury zyskuje 300 [BloodDinner]\n[BloodDinner] jest generowany 2 razy więcej, gdy powstaje przez efekt [Laceration]\nPrzy użyciu Umiejętności zużywającej [BloodDinner], na koniec ataku dodatkowo zużywa [BloodDinner] w wysokości zużytej przez tę Umiejętność wartości\n\n[Efekt wyłącznie dla Tożsamości La Manchaland]\nGdy Tożsamość La Manchaland wchodzi na pole walki, stosuje następujące efekty w zależności od Tożsamości:\n- Zarządczyni La Manchalandu Don Quixote: zyskuje 15 [BloodArmorPersonalityFirst]\n- Księżniczka La Manchalandu Rodion: zyskuje 15 [BloomingThornsRodionFirst]\n- Kapelan La Manchalandu Gregor: zyskuje 15 [BloodyHandGregFirst]\n- Cyruliczka La Manchalandu Outis: zyskuje 15 [BloodScissorPersonalityFirst]\n- Książę La Manchalandu Meursault: zyskuje 3 [BloodArmorMeursault]\n\n[Efekt wyłącznie dla Zarządczyni La Manchalandu Don Quixote]\n- Za każdą Tożsamość La Manchaland poza sobą podstawowe Umiejętności Zarządczyni La Manchalandu Don Quixote zyskują Moc Końcową +1 i zadają +30% obrażeń (maks. 4, 120%; wliczając jednostki zapasowe i pokonane; z pominięciem nieprzydzielonych)

1110. [AI · name] 회전 목마 모형
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9253].name
   EN: Carousel Figurine
   PL: Figurka Karuzeli

1111. [AI · desc] [Vibration] 횟수나 [Charge] 횟수를 소모하는 기본 스킬의 피해량 +20% (특수 <noparse>충전</noparse> 포함, 위력 고정 특수 <noparse>충전</noparse> 제외)\n\n기본 스킬로 [Vibration] 횟수나 [Charge] 횟수를 소모했으면, 스킬 종료 시 소모한 횟수의 절반 돌려받음 (최소 1, 소수점 <noparse>버림</noparse>, 특수 <noparse>충전</noparse> 포함, 위력 고정 특수 <noparse>충전</noparse> 제외)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9254].desc
   EN: Base Skills that consume [Vibration] Count or [Charge] Count deal +20% damage (including 'Unique Charge'; excluding 'Unique Charge'(fixed Potency))\n\nWhen consuming [Vibration] Count or [Charge] Count by using Base Skills, regain the half of consumed Count at Skill End (min 1, rounded down; including 'Unique Charge', excluding 'Unique Charge'(fixed Potency))
   PL: Podstawowe Umiejętności zużywające Liczniki [Vibration] lub Liczniki [Charge] zadają +20% obrażeń (wliczając Szczególne Ładowanie; z pominięciem Szczególnego Ładowania o zablokowanej Mocy)\n\nJeżeli podstawowa Umiejętność zużyła Liczniki [Vibration] lub Liczniki [Charge], na koniec Umiejętności odzyskuje połowę zużytych Liczników (min. 1, zaokrąglając w dół; wliczając Szczególne Ładowanie; z pominięciem Szczególnego Ładowania o zablokowanej Mocy)

1112. [AI · name] 한 잔 더!
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9254].name
   EN: Another Round!
   PL: Jeszcze Jedno!

1113. [AI · desc] 적에게 [Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 기본 스킬로 합 승리시 아래 특수 <noparse>진동</noparse> 중 무작위 특수 <noparse>진동</noparse>으로 [FusionVibration] (턴당 최대 1회)\n- [VibrationIgnition]\n- [VibrationBleeding]\n- [VibrationEcho]\n- [VibrationCollapse]\n- [VibrationChainPersonality]
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9255].desc
   EN: On Clash Win using a Base Skill that inflicts [Vibration] Potency, Count, or 'Unique Tremor' against an enemy, trigger [FusionVibration] into a random 'Unique Tremor' from the following (once per turn):\n- [VibrationIgnition]\n- [VibrationBleeding]\n- [VibrationEcho]\n- [VibrationCollapse]\n- [VibrationChainPersonality]
   PL: Przy wygranej Starciu podstawową Umiejętnością nakładającą Moc [Vibration], Liczniki [Vibration] lub Szczególny <noparse>Wstrząs</noparse> na wroga, wywołuje [FusionVibration] w losowy Szczególny <noparse>Wstrząs</noparse> spośród poniższych (maks. 1 raz na turę)\n- [VibrationIgnition]\n- [VibrationBleeding]\n- [VibrationEcho]\n- [VibrationCollapse]\n- [VibrationChainPersonality]

1114. [AI · name] 박수 짝짝!
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9255].name
   EN: Clappity Clap!
   PL: Klask-Klask!

1115. [AI · desc] 아군이 사용하는 스킬의 코인 위력 +(8/ 코인 수) (더하기 코인 적용), 최종 위력 +(8 / 코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n[편성 1번 인격 전용 효과]\n- 합 진행 시 매 합마다 자신이 [LookingFutureMirror] 1 얻음. 대상에게 [Vibration]과 [Combustion] 2 부여 (스킬당 최대 10회)\n- 합 승리 시 메인 타겟에게 [VibrationIgnition]로 [Switch_Vibration]하고, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n- 스킬 적중 시 대상이 흐트러짐 상태라면, 가하는 피해량 +30%\n- 크리티컬 적중 시 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소 (스킬당 2회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9256].desc
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\n[Effects apply only to #1 Deployed Identity]\n- In a Clash, gain 1 [LookingFutureMirror] with every Clash. Inflict 2 [Vibration] and [Combustion] on target (10 times per Skill)\n- On Clash Win, trigger [Switch_Vibration] into [VibrationIgnition] and trigger [VibrationExplosion] on the main target. Target loses 1 [Vibration] Count\n- On Hit with a Skill, if target is Staggered, deal +30% damage\n- On Crit, trigger [VibrationExplosion]. Target loses 1 [Vibration] Count (2 times per Skill)
   PL: Umiejętności używane przez sojuszników zyskują Moc Monet +(8/liczba monet) (moneta Plus), Moc Końcową +(8/liczba monet) (moneta Minus) (minimalny wzrost 1, zaokrąglając w dół, wliczając Umiejętności E.G.O)\n\n[Efekt wyłącznie dla Tożsamości na Przydziale #1]\n- Przy Starciu zyskuje 1 [LookingFutureMirror] w każdym Starciu. Nakłada 2 [Vibration] i [Combustion] na cel (maks. 10 razy na Umiejętność)\n- Przy wygranej Starciu [Switch_Vibration] na [VibrationIgnition] głównego celu i [VibrationExplosion]. Liczniki [Vibration] celu maleją o 1\n- Przy trafieniu Umiejętnością, jeżeli cel jest oszołomiony, zadaje +30% obrażeń\n- Przy trafieniu Trafieniem Krytycznym [VibrationExplosion]. Liczniki [Vibration] celu maleją o 1 (2 razy na Umiejętność)

1116. [AI · name] 불완전한 예지안
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9256].name
   EN: Imperfect Eye of Precognition
   PL: Niedoskonałe Oko Prekognicji

1117. [AI · desc] 아군이 사용하는 스킬의 코인 위력 +(8/ 코인 수) (더하기 코인 적용), 최종 위력 +(8 / 코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n합 진행 시, 대상의 [Sinking]과 자신의 [Breath]의 합 30당, 합 위력 +1 (최대 5)\n\n[SuperCoin]의 피해량 +25%\n[SuperCoin]으로 피해를 받을 때, 피해량 -25%,\n\n[검지 소속 인격 전용 효과]\n- 전장에 처음으로 등장할 때, [BlessingOfIndexPrescriptAlly] 6 얻음\n· [UnlockBuff_Base]을 획득 가능한 인격일 경우, 추가로 [UnlockBuffAlly_2] 얻음\n- [IndexPrescriptTargetToEnemy]을 보유한 적에게 입히는 피해량 +50%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].desc
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\nIn a Clash, gain Clash Power +1 for every 30 ([Sinking] on target + [Breath] on self) (max 5)\n\nDeal +25% damage with [SuperCoin]s\nTake -25% damage from [SuperCoin]s\n\n[The Index-faction Exclusive Effect]\n- Upon entering the Encounter for the first time, gain 6 [BlessingOfIndexPrescriptAlly]\n· If the unit is an Identity that can gain [UnlockBuff_Base], gain [UnlockBuffAlly_2] as well\n- Deal +50% damage against [IndexPrescriptTargetToEnemy]
   PL: Umiejętności używane przez sojuszników zyskują Moc Monet +(8/liczba monet) (moneta Plus), Moc Końcową +(8/liczba monet) (moneta Minus) (minimalny wzrost 1, zaokrąglając w dół, wliczając Umiejętności E.G.O)\n\nPrzy Starciu Moc Starcia +1 za każdą sumę 30 (Moc [Sinking] celu + Moc [Breath] jednostki) (maks. 5)\n\nObrażenia [SuperCoin] +25%\nObrażenia otrzymywane od [SuperCoin] -25%,\n\n[Efekt wyłącznie dla Tożsamości Wskazującego]\n- Przy pierwszym pojawieniu się na polu zyskuje 6 [BlessingOfIndexPrescriptAlly]\n· Jeżeli Tożsamość może zdobyć [UnlockBuff_Base], dodatkowo zyskuje [UnlockBuffAlly_2]\n- Zadaje +50% obrażeń wrogom z [IndexPrescriptTargetToEnemy]

1118. [AI · name] 남겨진 신탁
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].name
   EN: The Abandoned Oracle
   PL: Porzucona Wyrocznia

1119. [AI · desc] 아군이 사용하는 스킬의 코인 위력 +(8/ 코인 수) (더하기 코인 적용), 최종 위력 +(8 / 코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n스테이지 시작시 전장에 있는 중지 소속 아군 1명당 모든 아군이 보호막 50씩 얻음 (대기 인원 미포함, 이 효과로 획득한 보호막은 턴 종료시에도 사라지지 않음)\n\n 중지 소속 아군이 질투 속성이나 타격 속성 기본 스킬 공격 종료 시 입힌 스킬 피해량의 10%만큼 체력 회복\n- 반격 스킬로 발동했을 경우, 대신 입힌 스킬 피해량의 20%만큼 체력 회복\n- 초과된 체력 회복량은 보호막으로 획득함 (이 효과로 획득한 보호막은 턴 종료시에도 사라지지 않음)\n\n전투 시작시, 장착한 수비 스킬 수만큼 해당 턴 동안 중지 소속 아군의 공격 레벨이 증가 (최대 12)\n- 장착한 수비 스킬 수가 6 이상이면, 질투 속성 기본 스킬 피해량 +30%, 초과한 수비 스킬 수만큼 추가로 +10% (최대 추가 증가량 60%)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9258].desc
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\nEncounter Start: All allies gain 50 Shield for every The Middle-faction allied unit on the field (excluding Backup units; Shield gained via this effect does not expire at Turn End)\n\nAttack End with The Middle-faction allied units' Envy or Blunt Base Skills: Heal 10% of Skill damage dealt\n- If this effect is triggered by a Counter Skill, heal 20% of Skill damage dealt instead\n- Excess HP healed is converted into Shield (Shield gained via this effect does not expire at Turn End)\n\nCombat Start: The Middle-faction allied units gain Offense Level for the turn based on the number of Defense Skills equipped (max 12 Offense Level)\n- If 6+ Defense Skills are equipped, deal +30% damage with Envy Base Skills\n- Deal an additional +10% damage for every Defense Skill equipped beyond 6 (max 60%)
   PL: Umiejętności używane przez sojuszników zyskują Moc Monet +(8/liczba monet) (moneta Plus), Moc Końcową +(8/liczba monet) (moneta Minus) (minimalny wzrost 1, zaokrąglając w dół, wliczając Umiejętności E.G.O)\n\nNa początku spotkania wszyscy sojusznicy zyskują Tarczę 50 za każdą Tożsamość frakcji Środkowego na polu (bez jednostek zapasowych; Tarcza zdobyta dzięki temu efektowi nie znika na koniec tury)\n\nNa koniec ataku podstawową Umiejętnością Grzechu Zazdrości lub typu Uderzenia Tożsamości frakcji Środkowego odzyskuje HP równe 10% zadanych obrażeń Umiejętnością\n- Jeżeli wywołano Umiejętnością Kontry, odzyskuje zamiast tego HP równe 20% zadanych obrażeń Umiejętnością\n- Nadwyżka odzyskanego HP ponad Maks. HP jest zdobywana jako Tarcza (Tarcza zdobyta dzięki temu efektowi nie znika na koniec tury)\n\nNa początku walki Poziom Ataku Tożsamości frakcji Środkowego rośnie na czas tej tury w zależności od liczby założonych Umiejętności obronnych (maks. 12)\n- Jeżeli założone Umiejętności obronne to co najmniej 6, Umiejętności podstawowe Grzechu Zazdrości zadają +30% obrażeń, dodatkowo +10% za każdą Umiejętność obronną ponad warunek (maks. dodatkowy wzrost 60%)

1120. [AI · name] 앙갚음 장부 : 번외
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9258].name
   EN: The Book of Vengeance: Annex
   PL: Księga Zemsty : Aneks

1121. [AI · desc] 아군이 사용하는 스킬의 코인 위력 +(8/ 코인 수) (더하기 코인 적용), 최종 위력 +(8 / 코인 수) (빼기 코인 적용) (최소 증가 값 1, 소수점 <noparse>버림</noparse>, E.G.O 스킬 포함)\n\n약지 소속 인격이 기본 공격 스킬 사용 시, 대상에게 부여된 부정적인 효과의 개수에 따라 해당 스킬에 아래 효과 적용\n- 2 ~ : 합 위력 +2\n- 4 ~ : 피해량 +15%\n- 6 ~ : 코인 효과로 부여하는 부정적인 효과의 위력, 횟수 부여값 +1\n- 7 ~ : 기본 위력 +2\n- 8 ~ : 피해량 +35%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9259].desc
   EN: Allies' Plus Coin Skills: Gain Coin Power +(8 / # of Coins) (gains at least 1 Coin Power, includes E.G.O Skills; rounded down)\n\nAllies' Minus Coin Skills: Gain Final Power +(8 / # of Coins) (gains at least 1 Final Power, includes E.G.O Skills; rounded down)\n\nWhen The Ring-faction Identities use Base Attack Skills, apply the following effects based on the number of negative effect types on the target:\n- 2+: Clash Power +2\n- 4+: Deal +15% damage\n- 6+: Inflict +1 more Potency and Count of negative effects via Coin effects\n- 7+: Base Power +2\n- 8+: Deal +35% damage
   PL: Umiejętności używane przez sojuszników zyskują Moc Monet +(8/liczba monet) (moneta Plus), Moc Końcową +(8/liczba monet) (moneta Minus) (minimalny wzrost 1, zaokrąglając w dół, wliczając Umiejętności E.G.O)\n\nGdy Tożsamości Serdecznego użyją podstawowej Umiejętności ataku, stosuje na tej Umiejętności poniższe efekty w zależności od liczby ujemnych efektów nałożonych na cel:\n- 2+: Moc Starcia +2\n- 4+: obrażenia +15%\n- 6+: wartość ujemnych efektów nakładanych efektem Monety (Moc i Liczniki) +1\n- 7+: Moc Bazowa +2\n- 8+: obrażenia +35%

1122. [AI · name] 작품이 된 마에스트로 링
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9259].name
   EN: A Maestro's Ring-Turned-Artwork
   PL: Pierścień Maestra Zamieniony w Dzieło

1123. [AI · desc] 사망한 아군 인격 1명당, 모든 아군의 공격 레벨 1, 방어 레벨 1 증가 (최대 10)\n\n거미집의 검 료슈가 덱에 편성되어 있으면, 거미집의 검 료슈 이외의 인격이 사망할 시 전투 종료 후 부활이 발동하지 않음 (보스층, 히든 노드 클리어)\n\n[편성 1번 인격 전용 효과]\n\n턴 시작 시 자신을 제외한 모든 아군이 사망했을 경우, [RedButterfly] 얻음\n\n[거미집의 검 료슈 전용 효과]\n\n스테이지에 첫 등장 시 사망한 거미집 소속 아군 인격 1명당, [PhantomIncisionTotalID] 5 얻음\n사망한 거미집 소속 아군 인격 2명당, 최종 위력 +1, 코인 위력 +1, 가하는 피해량 10% (각각 최대 3, 30%)\n거미집의 검 료슈 외에 생존한 아군이 없으면, 모든 선택지 보정 +12
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].desc
   EN: All allies gain 1 Offense Level and 1 Defense Level for every defeated ally (max 10)\n\nIf Blade of the House of Spiders Ryōshū is in the Team loadout, any defeated Identities excluding Blade of the House of Spiders Ryōshū will not be revived after clearing an Encounter (Floor final boss nodes and Hidden nodes)\n\n[Effects apply only to #1 Deployed Identity]\n\nTurn Start: If there are no surviving allies apart from this unit, gain [RedButterfly]\n\n[Effects apply only to Blade of the House of Spiders Ryōshū]\n\nUpon entering the Encounter for the first time, for every The House of Spiders allied Identity that is defeated, gain 5 [PhantomIncisionTotalID]\nFor every 2 defeated The House of Spiders allies, Final Power +1, Coin Power +1, and deal +10% damage (max 3 and 30%, respectively)\nIf there are no surviving allies apart from Blade of the House of Spiders Ryōshū, gain +12 modifier for all Choice Event Skill checks
   PL: Za każdą pokonaną Tożsamość sojusznika Poziom Ataku i Poziom Obrony wszystkich sojuszników rośnie o 1 (maks. 10)\n\nJeżeli Ostrze Domu Pajęczyn Ryōshū jest w składzie decku, po śmierci Tożsamości innej niż Ostrze Domu Pajęczyn Ryōshū nie następuje wskrzeszenie po zakończeniu walki (piętra bossów, ukończenie Ukrytego Węzła)\n\n[Efekt wyłącznie dla Tożsamości na Przydziale #1]\n\nNa początku tury, jeżeli wszyscy sojusznicy poza jednostką są pokonani, zyskuje [RedButterfly]\n\n[Efekt wyłącznie dla Ostrza Domu Pajęczyn Ryōshū]\n\nPrzy pierwszym pojawieniu się na polu spotkania zyskuje 5 [PhantomIncisionTotalID] za każdą pokonaną Tożsamość sojusznika frakcji Domu Pajęczyn\nZa każde 2 pokonane Tożsamości sojusznika frakcji Domu Pajęczyn zyskuje Moc Końcową +1, Moc Monet +1 i +10% zadawanych obrażeń (każdy maks. 3, 30%)\nJeżeli nie ma żywych sojuszników poza Ostrzem Domu Pajęczyn Ryōshū, wszystkie korekty wyborów +12

1124. [AI · name] 붉게 얽힌 거미집
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].name
   EN: Spiderweb Entangled in Red
   PL: Pajęczyna Splątana na Czerwono

1125. [AI · desc] 적에게 크리티컬 적중시 다음 턴에 [Binding] 1 부여 (턴당 2회)\n[Binding]을 보유한 적에게 스킬 적중시, [Breath] 1 얻음. (인격당 턴당 2회)\n\n턴 시작 시 [Laceration]을 보유한 모든 적이 자신의 [Binding] 수치만큼 [AttackDown] 얻음 (최대 5)\n\n턴 시작 시 모든 적(집중 전투면 부위로 판정)에게 [Binding]이 부여되어있다면, 모든 아군이 [Breath] 3 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9274].desc
   EN: On Crit against an enemy, inflict 1 [Binding] next turn (2 times per turn)\nOn Hit using a Skill against an enemy that has [Binding], gain 1 [Breath] (2 times per turn per Identity)\n\nTurn Start: All enemies that have [Laceration] gain [AttackDown] equal to [Binding] on themselves (max 5)\n\nTurn Start: If all enemies(for Focused Encounters, all Parts) have [Binding], all allies gain 3 [Breath]
   PL: Przy trafieniu Trafieniem Krytycznym na wroga, nakłada 1 [Binding] na następną turę (2 razy na turę)\nPrzy trafieniu Umiejętnością wroga posiadającego [Binding], zyskuje 1 [Breath] (2 razy na turę na Tożsamość)\n\nNa początku tury wszyscy wrogowie posiadający [Laceration] zyskują [AttackDown] równy posiadanej wartości [Binding] (maks. 5)\n\nJeżeli wszyscy wrogowie (w walkach Skupionych — Partie) mają nałożony [Binding], wszyscy sojusznicy zyskują 3 [Breath]

1126. [AI · name] 오랏줄
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9274].name
   EN: Ohra Bond
   PL: Wiązadła Ohra

1127. [AI · desc] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬로 적에게 적중 시 [NailPersonality] 1 부여 (스킬당 1회)\n[NailPersonality]을 보유한 적에게 [VibrationExplosion]을 적용했으면 다음 턴에 [Binding] 1 부여 (턴당 3회)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9275].desc
   EN: When hitting an enemy using a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', inflict 1 [NailPersonality] (once per Skill)\nWhen triggering [VibrationExplosion] on an enemy that has [NailPersonality], inflict 1 [Binding] next turn (3 times per turn)
   PL: Przy trafieniu wroga Umiejętnością nakładającą Moc [Laceration], Liczniki [Laceration] lub Szczególne Krwawienie, nakłada 1 [NailPersonality] (1 raz na Umiejętność)\nPrzy wywołaniu [VibrationExplosion] na wrogu posiadającym [NailPersonality], nakłada 1 [Binding] na następną turę (3 razy na turę)

1128. [AI · name] N사 고정팀 가방
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9275].name
   EN: N Corp. Service des Clous Briefcase
   PL: Walizka Pinframing Korporacji N

1129. [AI · desc] 아군 인격이 [SupportProtect]를 얻을 때 [AttackDmgUp] 2, [Protection] 2 얻음\n\n[편성 1번 전용 효과]\n턴 종료시 다음 턴에 [Agility] 2 얻음\n인격의 속도가 적보다 빠르면, 속도 차이당 피해량 +3% (최대 30%)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9276].desc
   EN: When an allied Identity gains [SupportProtect], the said ally gains 2 [AttackDmgUp] and 2 [Protection]\n\n[Effects apply only to #1 Deployed Identity]\nTurn End: Gain 2 [Agility] next turn\nWhen an Identity's Speed is faster than the enemy's, deal +3% damage for every Speed difference (max 30%)
   PL: Gdy sojusznicza Tożsamość zyskuje [SupportProtect], ta Tożsamość zyskuje 2 [AttackDmgUp] i 2 [Protection]\n\n[Efekt wyłącznie dla Przydziału #1]\nNa koniec tury zyskuje 2 [Agility] na następną turę\nJeżeli Szybkość Tożsamości jest większa niż wroga, zadaje +3% obrażeń za każdy punkt różnicy Szybkości (maks. 30%)

1130. [AI · name] 백자연적
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9276].name
   EN: Baekja Water Dropper
   PL: Porcelanowa Pluwka

1131. [AI · desc] 아군이 이번 턴에 적에게 피격당하지 않았으면, 다음 턴에 [SlashDamageUp] 1 얻음\n아군이 적에게 피격 시, [Breath]을 4 얻고 이번 턴과 다음 턴에 [CriticalDamageUp] 1 얻음 (인격당 턴당 1회)\n- 검계 소속 인격이면, 이 기프트의 효과를 2배로 받음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9277].desc
   EN: If an ally was not hit by an enemy this turn, the said ally gains 1 [SlashDamageUp] next turn\nWhen an ally is hit by an enemy, the said ally gains 4 [Breath], and gains 1 [CriticalDamageUp] this turn and next turn (once per turn per Identity)\n- If the affected ally is a Blade Lineage Identity, gain double the effects of this E.G.O Gift
   PL: Jeżeli sojusznik nie został trafiony przez wroga w tej turze, zyskuje 1 [SlashDamageUp] na następną turę\nGdy sojusznik zostaje trafiony przez wroga, zyskuje 4 [Breath] oraz 1 [CriticalDamageUp] w tej turze i następnej (1 raz na turę na Tożsamość)\n- Jeżeli sojusznikiem jest Tożsamość Rodu Ostrza, otrzymuje 2 razy większe efekty tego Daru

1132. [AI · name] 창포검
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9277].name
   EN: Flagroot Cane Sword
   PL: Miecz-Laska z Tataraku

1133. [AI · desc] 참격 스킬을 사용하여 적에게 적중 시 다음 턴에 [DefenseDown] 1 부여 (스킬당 2회)\n아군이 공격하는 적보다 속도가 빠르면, 속도 차이 1당 기본 공격 스킬 피해량 +3% (최대 12%)\n- 적이 [Binding] 상태면, 피해량 증가량과 최대치가 2배로 적용됨
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9278].desc
   EN: On Hit against an enemy using a Slash Skill, inflict 1 [DefenseDown] next turn (2 times per Skill)\nIf an ally is faster than the enemy, the said ally deals +3% damage using Base Attack Skills for every 1 Speed Difference (max 12%)\n- If the enemy has [Binding], double the above damage boost and its maximum cap
   PL: Przy trafieniu wroga Umiejętnością Cięcia, nakłada 1 [DefenseDown] na następną turę (2 razy na Umiejętność)\nJeżeli sojusznik jest szybszy niż atakowany wróg, zadaje podstawowymi Umiejętnościami ataku +3% obrażeń za każdy punkt różnicy Szybkości (maks. 12%)\n- Jeżeli wróg ma stan [Binding], wzrost obrażeń i jego maksimum są stosowane podwójnie

1134. [AI · name] 바스라진 목제 형구
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9278].name
   EN: Crushed Wooden Manacle
   PL: Zgniecione Drewniane Kajdanki

1135. [AI · desc] [Breath] 1당, 참격 스킬의 피해량 +1% (최대 15%)
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9279].desc
   EN: Slash Skills deal +1% damage for every [Breath] (max 15%)
   PL: Umiejętności Cięcia zadają +1% obrażeń za każdy [Breath] (maks. 15%)

1136. [AI · name] 민무늬 코등이
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9279].name
   EN: Unadorned Sword-guard
   PL: Niezdobiony Jelec

1137. [AI · desc] 적의 참격 내성이 1.5 이하인 경우, 참격 내성 +0.3\n참격 스킬 공격 레벨 +2\n참격 내성이 약점(내성 1.0 초과, 흐트러짐 제외)인 적 공격 시, 참격 피해량 +(5+대상의 참격 내성 x10)% (최대 25%).\n\n[Breath] 1당, 참격 스킬의 피해량 +1.5% (최대 30%)\n\n검계 소속 인격을 제외한 편성 순서가 가장 빠른 S사 소속 인격 1인을 검계 소속으로 취급하고, 매 턴 [BongukGiftEnhance] 부여\n\n턴 시작시, 검계 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함)\n- 전투 시작 시 분노, 오만 스킬을 장착한 검계 소속 아군 인격에게 [BongukGiftEnhance] 1 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9280].desc
   EN: If an enemy has 1.5 or lower Slash Resist., Slash Resist. +0.3\nSlash Skills gain Offense Level +2\nWhen attacking enemies that are Weak (greater than 1.0 Resist.; Staggered states do not count) to Slash, deal +(5 + (target's Slash Resist. x 10))% damage (max 25%)\n\nSlash Skills deal +1.5% damage for every [Breath] (max 30%)\n\nCount 1 non-Blade Lineage S Corp. Identity with the earliest Deployment order as a Blade Lineage Identity and apply [BongukGiftEnhance] on it every turn\n\nTurn Start: Activates when there are 3 or more Blade Lineage Identities (only counts Identities on the field)\n- Combat Start: Apply 1 [BongukGiftEnhance] on allied Blade Lineage Identities that have equipped Wrath or Pride Skills
   PL: Jeżeli Odporność wroga na Cięcie wynosi co najwyżej 1,5, Odporność na Cięcie +0,3\nUmiejętności Cięcia zyskują Poziom Ataku +2\nPrzy atakowaniu wrogów słabych na Cięcie (Odporność powyżej 1,0; stany Oszołomienia się nie liczą), zadaje +(5+Odporność celu na Cięcie x 10)% obrażeń Cięcia (maks. 25%).\n\nUmiejętności Cięcia zadają +1,5% obrażeń za każdy [Breath] (maks. 30%)\n\nTraktuje 1 Tożsamość Korp. S przydzieloną najwcześniej w kolejności (poza Tożsamościami Rodu Ostrza) jako Tożsamość Rodu Ostrza i nakłada co turę [BongukGiftEnhance]\n\nNa początku tury uruchamia się, gdy na polu są co najmniej 3 Tożsamości Rodu Ostrza (liczone na polu)\n- Na początku walki nakłada 1 [BongukGiftEnhance] na sojusznicze Tożsamości Rodu Ostrza wyposażone w Umiejętności Gniewu lub Pychy

1138. [AI · name] 본국검보[本國劍譜]
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9280].name
   EN: The Book of the Homeland Swordplay [本國劍譜]
   PL: Księga Szermierki Ojczyzny [本國劍譜]

1139. [AI · desc] 턴 시작시, <noparse>새벽 사무소</noparse> 소속 인격이 3인 이상일 때 발동 (대기 인원 포함)\n첫 턴이면, 모든 아군에게 [DawnLight] 2 부여\n<noparse>새벽 사무소</noparse> 해결사 싱클레어가 전투 시작시 정신력을 10 회복하고, '불안정한 자아의 껍질' 패시브 효과로 불안정 E.G.O 밀랍날개 상태가 되는 정신력 조건이 25로 감소\n\n[<noparse>새벽 사무소</noparse> 소속 인격 전용 효과]\n기본 스킬의 공격 적중 시 대상에게 [Combustion] 2, [Vibration] 2 부여 (스킬당 1회)\n<noparse>새벽 사무소</noparse> 소속 인격을 [Combustion], [Vibration]을 부여하는 인격으로 취급됨\n- 이 효과로 인해서 기본 스킬이 [Combustion], [Vibration]을 부여하는 스킬로 취급됨\n스테이지 시작시 <noparse>새벽 사무소</noparse> 해결사 파우스트 인격이 전투에 등장해 있으면, [Firstlight] 1 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9282].desc
   EN: Turn Start: Activates when there are 3 or more <noparse>Dawn Office</noparse> Identities (counts Backup Identities)\n\nTurn 1: Apply 2 [DawnLight] on all allies\nCombat Start: <noparse>Dawn Office</noparse> Fixer Sinclair heals 10 SP, and the said Identity may enter the "<noparse>Volatile E.G.O::Waxen Pinion</noparse>" state via the Passive effect of "Unstable Shell of Ego" at 25+ SP instead of 40+ SP\n\n[<noparse>Dawn Office</noparse> Identities Exclusive Effect]\nOn Hit using Base Skills, inflict 2 [Combustion] and 2 [Vibration] on target (once per Skill)\n<noparse>Dawn Office</noparse> Identities are considered "Identities that inflict [Combustion] and [Vibration]"\n- <noparse>Dawn Office</noparse> Identities' Base Skills count as "Skills that inflict [Combustion] and [Vibration]"\nEncounter Start: If <noparse>Dawn Office</noparse> Faust is on the field, apply 1 [Firstlight] on the said Identity
   PL: Na początku tury uruchamia się, gdy są co najmniej 3 Tożsamości <noparse>Biura Świtu</noparse> (wliczając jednostki zapasowe)\nJeżeli to pierwsza tura, nakłada 2 [DawnLight] na wszystkich sojuszników\nNa początku walki Biuro Świtu Fikser Sinclair odzyskuje 10 Poczytalności, a próg Poczytalności wejścia w stan Niestabilne E.G.O::Woskowe Skrzydło przez efekt pasywki „Niestabilna Skorupa Ego” maleje do 25\n\n[Efekt wyłącznie dla Tożsamości <noparse>Biura Świtu</noparse>]\nPrzy trafieniu atakiem podstawową Umiejętnością nakłada na cel 2 [Combustion] i 2 [Vibration] (1 raz na Umiejętność)\nTożsamości <noparse>Biura Świtu</noparse> są traktowane jako Tożsamości nakładające [Combustion] i [Vibration]\n- Dzięki temu efektowi podstawowe Umiejętności są traktowane jako Umiejętności nakładające [Combustion] i [Vibration]\nJeżeli na początku spotkania Tożsamość Biuro Świtu Fikser Faust jest na polu, nakłada 1 [Firstlight]

1140. [AI · name] 날개 모양 양초
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9282].name
   EN: Wing-shaped Waxen Candle
   PL: Świeca w Kształcie Skrzydła

1141. [AI · desc] 턴 시작시, 엄지 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함)\n엄지 소속 인격이 턴 시작 시 [PlusCoinValueUp] 1, [AttackDmgUp] 2 얻음\n엄지 소속 인격 1명당 엄지 소속 인격이 [AttackUp] 1 얻음 (최대 4)\n대상이 보유한 [VibrationIgnition] 1당 피해량 +1% (최대 20%)\n- [Bullet]을 소모하는 스킬이면, 추가로 +1% (최대 20%)\n- 엄지 소속이면, 추가로 +1% (최대 20%)\n\n자신의 스킬 효과로 [VibrationExplosion]이 발동되었다면, 다음 턴에 [AttackUp] 2 얻음 (턴당 3회)\n\n거미집 엄지 아비 로쟈의 스킬 3 공격 종료시 거미집 엄지 제자 히스클리프에게 [EvolvingManual] 1 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9283].desc
   EN: Turn Start: Activates when there are 3 or more "The Thumb" Identities (only counts Identities on the field)\nTurn Start: "The Thumb" Identities gain 1 [PlusCoinValueUp] and 2 [AttackDmgUp]\n"The Thumb" Identities gain 1 [AttackUp] for every "The Thumb" Identity on the field (max 4)\nDeal +1% damage for every [VibrationIgnition] on target (max 20%)\n- Skills that spend [Bullet] deal an additional +1% damage (max 20%)\n- "The Thumb" Identities deal an additional +1% damage (max 20%)\n\nUnits that triggered [VibrationExplosion] with their Skill effects gain 2 [AttackUp] next turn (3 times per turn)\n\nAt Attack End of The House of Spiders: The Thumb Nursefather Rodion's Skill 3, apply 1 [EvolvingManual] on The House of Spiders: The Thumb Apprentice Heathcliff
   PL: Na początku tury uruchamia się, gdy są co najmniej 3 Tożsamości Kciuka (liczone na polu)\nTożsamości Kciuka zyskują na początku tury 1 [PlusCoinValueUp] i 2 [AttackDmgUp]\nTożsamości Kciuka zyskują 1 [AttackUp] za każdą Tożsamość Kciuka na polu (maks. 4)\nZadaje +1% obrażeń za każdą wartość [VibrationIgnition] celu (maks. 20%)\n- Jeżeli Umiejętność zużywa [Bullet], dodatkowo +1% (maks. 20%)\n- Jeżeli Tożsamość należy do Kciuka, dodatkowo +1% (maks. 20%)\n\nJeżeli [VibrationExplosion] zostało wywołane efektem Umiejętności jednostki, zyskuje 2 [AttackUp] na następną turę (3 razy na turę)\n\nNa koniec ataku Umiejętnością 3 Dom Pajęczyn: Ojciec Kciuka Rodion nakłada 1 [EvolvingManual] na Dom Pajęczyn: Ucznia Kciuka Heathcliff

1142. [AI · name] 상납된 시가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9283].name
   EN: Tributary Cigar
   PL: Cygaro Trybutowe

1143. [AI · desc] [편성 순서 1번 인격 전용 효과]\n\n시지프 소속 인격 또는 [PersonalityCharge]의 기본 스킬의 마지막 코인 적중 시 메인 타겟에게 해당 코인 최종 피해량의 <style="upgradeHighlight">10%</style>만큼 참격 피해를 줌 (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=19291].desc
   EN: [Effects apply only to #1 Deployed Identity]\n\n"Sisyphe" Identity or [PersonalityCharge]: On Base Skill final Coin Hit, deal Slash Damage equal to <style="upgradeHighlight">10%</style> of the said Coin's final damage on the main target (once per Skill)
   PL: [Efekt wyłącznie dla Tożsamości przydzielonej na 1. pozycji]\n\nPrzy trafieniu ostatnią monetą podstawowej Umiejętności Tożsamości Sisyphe lub [PersonalityCharge], zadaje na głównym celu obrażenia Cięcia równe <style="upgradeHighlight">10%</style> końcowych obrażeń tej monety (1 raz na Umiejętność)

1144. [AI · name] 꽃가위+
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=19291].name
   EN: Blossom Scissors+
   PL: Kwiatowe Nożyczki+

1145. [AI · desc] [편성 순서 1번 인격 전용 효과]\n\n시지프 소속 인격 또는 [PersonalityCharge]의 기본 스킬의 마지막 코인 적중 시 메인 타겟에게 해당 코인 최종 피해량의 <style="upgradeHighlight">15%</style>만큼 참격 피해를 줌 (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=29291].desc
   EN: [Effects apply only to #1 Deployed Identity]\n\n"Sisyphe" Identity or [PersonalityCharge]: On Base Skill final Coin Hit, deal Slash Damage equal to <style="upgradeHighlight">15%</style> of the said Coin's final damage on the main target (once per Skill)
   PL: [Efekt wyłącznie dla Tożsamości przydzielonej na 1. pozycji]\n\nPrzy trafieniu ostatnią monetą podstawowej Umiejętności Tożsamości Sisyphe lub [PersonalityCharge], zadaje na głównym celu obrażenia Cięcia równe <style="upgradeHighlight">15%</style> końcowych obrażeń tej monety (1 raz na Umiejętność)

1146. [AI · name] 꽃가위++
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=29291].name
   EN: Blossom Scissors++
   PL: Kwiatowe Nożyczki++

1147. [AI · desc] 아군이 기본 공격 스킬의 스킬 효과, 코인 효과로 체력 회복 시 50%만큼 추가 회복함 (턴당 3회, 소수점 <noparse>버림</noparse>)\n\n[오트쿠튀르::르루주 부티크 이스마엘 전용 효과]\n오트쿠튀르::르루주 붉은 신 싱클레어가 자신과 함께 전장에 있으면, 턴 시작시 [RougeIshmaelCocoon]을 1 얻고 [RougeIshmaelCocoon] 상태가 됨 (전투당 1회)\n- '<noparse>탈의실</noparse> 속으로...' 패시브 효과 중 '이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고, 즉시 [RougeIshmaelCocoon] 2를 얻고 [RougeIshmaelCocoon] 상태가 됨 (전투당 1회)' 효과가 발동했으면, 전용 효과는 발동 하지 않음\n- 전용 효과 발동 시 '<noparse>탈의실</noparse> 속으로...' 패시브 효과 중 '이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고, 즉시 [RougeIshmaelCocoon] 2를 얻고 [RougeIshmaelCocoon] 상태가 됨 (전투당 1회)' 효과가 발동하지 않음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9284].desc
   EN: When allies heal HP through Base Attack Skills' Skill or Coin effects, heal +50% HP (3 times per turn; rounded down)\n\n[Haute Couture::Boutique du Rouge Ishmael Exclusive Effect]\nIf Haute Couture::The Crimson God of Le Rouge Sinclair is with this unit on the field, gain 1 [RougeIshmaelCocoon] at Turn Start and enter [RougeIshmaelCocoon] state (once per Encounter)\n- If "In this Encounter, when this unit takes damage that brings its HP down to 0, nullify that damage; then, immediately gain 2 [RougeIshmaelCocoon] and enter the [RougeIshmaelCocoon] state (once per Encounter)" from the Passive "Into the <noparse>Changing Room</noparse>…" activated, the exclusive effect does not activate\n- When the exclusive effect activates, the effect "In this Encounter, when this unit takes damage that brings its HP down to 0, nullify that damage; then, immediately gain 2 [RougeIshmaelCocoon] and enter the [RougeIshmaelCocoon] state (once per Encounter)" from the Passive "Into the <noparse>Changing Room</noparse>…" does not activate
   PL: Gdy sojusznicy odzyskują HP efektem Umiejętności lub Monety podstawowej Umiejętności ataku, odzyskują dodatkowo 50% (3 razy na turę, zaokrąglając w dół)\n\n[Efekt wyłącznie dla Haute Couture::Boutique du Rouge Ishmael]\nJeżeli Haute Couture::Czerwony Bóg Le Rouge Sinclair jest na polu wraz z jednostką, na początku tury zyskuje 1 [RougeIshmaelCocoon] i wchodzi w stan [RougeIshmaelCocoon] (1 raz na walkę)\n- Jeżeli wystąpił efekt pasywki „W głąb <noparse>Przymierzalni</noparse>...”: „W tej walce, gdy jednostka otrzyma obrażenia redukujące HP do 0, nie otrzymuje tych obrażeń i natychmiast zyskuje 2 [RougeIshmaelCocoon] oraz wchodzi w stan [RougeIshmaelCocoon] (1 raz na walkę)”, efekt wyłącznie nie wywołuje się\n- Gdy wywołano efekt wyłącznie, efekt pasywki „W głąb <noparse>Przymierzalni</noparse>...” — „W tej walce, gdy jednostka otrzyma obrażenia redukujące HP do 0, nie otrzymuje tych obrażeń i natychmiast zyskuje 2 [RougeIshmaelCocoon] oraz wchodzi w stan [RougeIshmaelCocoon] (1 raz na walkę)” — nie wywołuje się

1148. [AI · desc] 이번 턴에 자신의 스킬 및 코인 효과로 체력 회복을 한 번 이상 시도한 수감자가 다음 턴에 스킬로 가하는 피해량 +10%, (해당 턴 시도된 회복 수치의 합 / 10)만큼 [AttackUp] 얻음 (최대 6, 소수점 <noparse>버림</noparse>)\n\n전장에 같은 소속 인격이 있으면, 자신을 제외한 같은 소속 인격이 위 효과로 얻은 [AttackUp]의 절반만큼 [AttackUp] 얻음 (최소 1, 턴당 최대 3까지 얻음, 소수점 <noparse>버림</noparse>)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9285].desc
   EN: Sinners who attempt to heal HP on self this turn using Skill or Coin effects gain the following effects next turn:\n- Skills deal +10% damage\n- Gain [AttackUp] equal to (sum of HP healed during the turn (including excess healing) / 10) (max 6; rounded down)\n\nIf there are other Identities on the field that are in the same faction as the units that activated the above effect, they gain half of the [AttackUp] the above units gained (min 1, max 3 per turn; rounded down)
   PL: Grzesznicy, którzy w tej turze przynajmniej raz odzyskali HP efektem Umiejętności lub Monety, zyskują na następną turę +10% obrażeń Umiejętnościami i [AttackUp] równy (suma odzyskanego HP w tej turze/10) (maks. 6, zaokrąglając w dół)\n\nJeżeli na polu są Tożsamości tej samej frakcji, Tożsamości tej samej frakcji poza jednostką zyskują [AttackUp] równy połowie [AttackUp] uzyskanego przez powyższy efekt (min. 1, maks. 3 na turę, zaokrąglając w dół)

1149. [AI · desc] [Charge] 위력이 2 이상인 아군이 [VibrationExplosion] 시 아래 효과 적용\n- (자신의 [Charge] 위력 x 횟수)만큼 질투 피해를 줌 (스킬당 2회, 1회당 최대 100)\n- 위 효과로 질투 피해를 2번 주었으면, 다음 턴에 대상에게 [Binding] 3 부여\n\n아군이 스킬로 [VibrationExplosion] 시 [VibrationExplosion]마다 (자신의 [Charge] 위력 / 3)만큼 다음 턴에 [AttackUp] 얻음 (턴당 최대 5, 소수점 <noparse>버림</noparse>)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9286].desc
   EN: When allies that have 2+ [Charge] Potency trigger [VibrationExplosion], apply the following effects:\n- Deal ([Charge] Potency on self x [Charge] Count) Envy Damage (2 times per skill, max 100 damage per tick)\n- Every 2 times the above effect deals Envy Damage, inflict 3 [Binding] next turn on target\n\nEvery time an ally triggers [VibrationExplosion] using a Skill, gain ([Charge] Potency on self / 3) [AttackUp] next turn (max 5 per turn; rounded down)
   PL: Gdy sojusznik z Mocą [Charge] co najmniej 2 wywołuje [VibrationExplosion], stosuje poniższe efekty:\n- Zadaje obrażenia Żądzy równe (Moc [Charge] jednostki x Liczniki) (2 razy na Umiejętność; maks. 100 obrażeń na 1 wywołanie)\n- Jeżeli powyższy efekt zadał obrażenia Żądzy 2 razy, nakłada 3 [Binding] na cel na następną turę\n\nGdy sojusznik wywołuje [VibrationExplosion] Umiejętnością, za każde [VibrationExplosion] zyskuje (Moc [Charge] jednostki/3) [AttackUp] na następną turę (maks. 5 na turę, zaokrąglając w dół)

1150. [AI · desc] 전투 시작 시 가장 보호막을 많이 보유한 인격의 공격 적중 시 현재 보호막의 50%만큼 나태 피해를 줌 (스킬당 2회, 1회당 최대 100, 소수점 <noparse>버림</noparse>)\n- 보호막 수치가 동일한 인격이 2명 이상이면, 편성 순서 순으로 적용\n\n[PersonalityCharge]이면, 대신 보호막의 100%만큼 나태 피해를 줌 (스킬당 3회, 1회당 최대 100, 소수점 <noparse>버림</noparse>)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9287].desc
   EN: Combat Start: On Hit from an Identity that has the highest Shield, deal (current Shield / 2) Sloth Damage (2 times per Skill, max 100 damage per tick; rounded down)\n- If 2+ Identities have the same Shield HP, applies to the Identity with the earlier Deployment Order\n\nIf the affected Identity is a [PersonalityCharge], deal Sloth Damage equal to current Shield instead (3 times per skill, max 100 per tick; rounded down)
   PL: Na początku walki, gdy atak trafi z Tożsamości posiadającej najwięcej Tarczy, zadaje obrażenia Lenistwa równe 50% obecnej Tarczy (2 razy na Umiejętność; maks. 100 na 1 wywołanie, zaokrąglając w dół)\n- Jeżeli 2 lub więcej Tożsamości ma tę samą wartość Tarczy, stosuje według kolejności przydziału\n\nJeżeli Tożsamość jest [PersonalityCharge], zadaje zamiast tego obrażenia Lenistwa równe 100% Tarczy (3 razy na Umiejętność; maks. 100 na 1 wywołanie, zaokrąglając w dół)

1151. [AI · desc] 턴 시작 시 [SewingKingMark]이 있는 적이 없으면, 무작위 적에게 [SewingKingMark] 부여 (집중 전투인 경우, 부위로 판정)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9288].desc
   EN: Turn Start: If no enemies have [SewingKingMark], inflict [SewingKingMark] on a random enemy (in Focused Encounters, a Part)
   PL: Na początku tury, jeżeli żaden wróg nie ma [SewingKingMark], nakłada [SewingKingMark] na losowego wroga (w walkach Skupionych — na Partię)

1152. [AI · desc] [Charge] 횟수 또는 특수 [Charge]을 소모하는 스킬의 피해량 +(자신의 [Charge] 위력 x 2)% (최대 10%)\n\n턴 종료 시 이번 턴에 [Charge] 횟수 또는 특수 [Charge]을 소모했으면, 다음 턴에 [Agility] 1 얻음\n\n대상의 속도가 자신보다 낮으면, 합 위력 +1\n- 자신이 시지프 소속이면, 대신 최종 위력 +1
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9289].desc
   EN: Skills that consume [Charge] Count or Unique [Charge] deal +([Charge] Potency on self x 2)% damage (max 10%)\n\nTurn End: Units that consumed [Charge] Count or Unique [Charge] this turn gain 1 [Agility] next turn\n\nIf a unit's Speed is faster than the target's, Clash Power +1\n- If the said unit is a "Sisyphe" Identity, gain Final Power +1 instead
   PL: Umiejętności zużywające Liczniki [Charge] lub Szczególne [Charge] zadają +(Moc [Charge] jednostki x 2)% obrażeń (maks. 10%)\n\nNa koniec tury jednostki, które w tej turze zużyły Liczniki [Charge] lub Szczególne [Charge], zyskują 1 [Agility] na następną turę\n\nJeżeli Szybkość celu jest niższa niż jednostki, Moc Starcia +1\n- Jeżeli Tożsamość należy do Sisyphe, zamiast tego zyskuje Moc Końcową +1

1153. [AI · desc] 이번 턴에 수비 스킬을 장착한 인격이 적의 공격으로 받는 피해량 -20%\n- 전투 종료 시 자신이 [PersonalityCharge]이면, 다음 턴에 [AttackUp] 2 얻음\n- 전투 종료 시 자신이 시지프 소속이면, 다음 턴에 [ResultEnhancement] 1 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9290].desc
   EN: Identities that equipped Defense Skills this turn take -20% damage from enemy attacks\n- Combat End: If the affected Identity is a [PersonalityCharge], gain 2 [AttackUp] next turn\n- Combat End: If the affected Identity is a "Sisyphe" Identity, gain 1 [ResultEnhancement] next turn
   PL: Tożsamości, które w tej turze założyły Umiejętności obronne, otrzymują -20% obrażeń od ataków wrogów\n- Na koniec walki jeżeli jednostka jest [PersonalityCharge], zyskuje 2 [AttackUp] na następną turę\n- Na koniec walki jeżeli Tożsamość należy do Sisyphe, zyskuje 1 [ResultEnhancement] na następną turę

1154. [AI · desc] [편성 순서 1번 인격 전용 효과]\n\n시지프 소속 인격 또는 [PersonalityCharge]의 기본 스킬의 마지막 코인 적중 시 메인 타겟에게 해당 코인 최종 피해량의 5%만큼 참격 피해를 줌 (스킬당 1회)
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9291].desc
   EN: [Effects apply only to #1 Deployed Identity]\n\n"Sisyphe" Identity or [PersonalityCharge]: On Base Skill final Coin Hit, deal Slash Damage equal to 5% of the said Coin's final damage on the main target (once per Skill)
   PL: [Efekt wyłącznie dla Tożsamości przydzielonej na 1. pozycji]\n\nPrzy trafieniu ostatnią monetą podstawowej Umiejętności Tożsamości Sisyphe lub [PersonalityCharge], zadaje na głównym celu obrażenia Cięcia równe 5% końcowych obrażeń tej monety (1 raz na Umiejętność)

1155. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태가 해제되고, 다음 턴 시작 시 모든 적에게 [Sinking] 위력 4, [Sinking] 횟수 4 부여 (전투당 1회 발동, 집중 전투에서는 부위로 판정)\n- 편성된 인격 중 워더링하이츠 소속과 에드가 가문 소속 인격의 합 2명당 전투당 발동 횟수가 1씩 증가 (최대 전투당 4회까지 발동 가능, 대기인원 포함)\n\n적 처치 시 [Sinking] 횟수가 가장 낮은 적 1명의 [Sinking] 횟수 2 증가 (집중 전투에서는 부위로 판정)\n\n정신력을 보유한 적에게 공격 적중시, 대상의 정신력이 -45이면, 대상의 [Sinking] 위력만큼 우울 피해를 입힘\n\n집중 전투에서 [Sinking] 위력과 [Sinking] 횟수의 합이 10 이상인 적에게 공격 적중시, 대상의 ([Sinking] 위력/2) 만큼 우울 피해를 입힘 (스킬당 1회 발동)\n\n적에게 공격 적중한 스킬이 [Sinking](횟수, 특수 [Sinking] 포함)을 부여하는 스킬일 경우, ([Sinking] 위력/2) 대신 ([Sinking] 위력)만큼 우울 피해를 입힘\n(턴에서 처음으로 공격 적중한 [Sinking] 부여 스킬에만 적용)\n\n[<noparse>와일드헌트</noparse> 히스클리프 전용 효과]\n턴 시작시 자신에게 [NightPathfinding]이 없으면, [NightPathfinding]을 1 얻음\n- 자신의 [Coffin]이 5/10이면, 대신 [NightPathfinding]을 2/3 얻음\n- 워더링하이츠, 에드가 가문 소속 인격에게 [SoundOfStorm] 1 부여 (전투 중 인격당 3회)\n\n[Coffin]을 획득할 때 2배로 얻음\n- 워더링하이츠, 에드가 가문 소속 인격이 적 처치 시에도 [Coffin] 2 얻음\n\n‘비탄하고, 애탄하며, 파탄하라’의 사용시 효과로 감소하는 정신력 수치 15 증가\n- 해당 스킬 및 기프트의 효과로 정신력이 -40 미만으로 내려가지 않음\n\n‘비탄하고, 애탄하며, 파탄하라’의 마지막 코인 적중시 적의 [Sinking]이 20 이상이면, 해당 코인 최종 피해량의 100%만큼 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].desc
   EN: Turn End: when Staggered, recover from Stagger; then, at the next Turn Start, inflict 4 [Sinking] Potency and +4 [Sinking] Count to all enemies (once per Encounter; in Focused Encounters, on all Parts)\n- The above effect activates ((deployed "Wuthering Heights" Identities + deployed "Edgar Family" Identities) / 2) more times per Encounter (max 4 times per Encounter; including Backup Units)\n\nOn Kill, 1 enemy that has the least [Sinking] Count gains +2 [Sinking] Count (in Focused Encounters, the Part)\n\nOn Hit against SP Units, if target has -45 SP, deal Gloom damage equal to [Sinking] Potency on target\n\nIn Focused Encounters, On Hit against enemies that have 10+ ([Sinking] Potency + [Sinking] Count):\nDeal (([Sinking] Potency on target) / 2) Gloom damage (once per Skill)\n\nIf the Skill that hit an enemy inflicts [Sinking] (including [Sinking] Count and Unique [Sinking]), instead of dealing ([Sinking] Potency on target / 2) Gloom damage, deal ([Sinking] Potency on target) Gloom damage\n(Each turn, this applies only to the first Sinking-inflicting Skill that hits)\n\n[<noparse>Wild Hunt</noparse> Heathcliff exclusive effect]\nTurn Start: If this unit does not have [NightPathfinding], gain 1 [NightPathfinding]\n- At 5/10 [Coffin], gain 2/3 [NightPathfinding]\n- Apply 1 [SoundOfStorm] on "Wuthering Heights" and "Edgar Family" Identities (3 times per Identity per Encounter)\n\nDouble the amount of [Coffin] gained\n- Gain 2 [Coffin] when "Wuthering Heights" or "Edgar Family" Identities defeat an enemy\n\n"Lament, Mourn, and Despair" Skill effects:\n- Lose 15 more SP from the "On Use" effect\n  · The effects of the Skill or this E.G.O Gift cannot reduce this unit's SP below -40\n- On final Coin Hit, if the enemy has 20+ [Sinking] deal Gloom damage equal to 100% of this Coin's final damage
   PL: Na koniec tury, gdy jednostka ulega Oszołomieniu, wychodzi z Oszołomienia, a na początku następnej tury nakłada na wszystkich wrogów 4 Moc [Sinking] i 4 Liczniki [Sinking] (1 wywołanie na walkę; w walkach Skupionych — na Partie)\n- Za każde 2 Tożsamości Wichrowych Wzgórz i Rodu Edgarów w składzie wywołania na walkę rosną o 1 (maks. 4 wywołania na walkę, wliczając jednostki zapasowe)\n\nPrzy zabiciu wroga Liczniki [Sinking] 1 wroga o najniższych Licznikach [Sinking] rosną o 2 (w walkach Skupionych — na Partie)\n\nPrzy trafieniu atakiem wroga posiadającego Poczytalność, jeżeli Poczytalność celu wynosi -45, zadaje obrażenia Posępności równe Mocy [Sinking] celu\n\nW walkach Skupionych przy trafieniu atakiem wroga o sumie Mocy [Sinking] i Liczników [Sinking] co najmniej 10, zadaje obrażenia Posępności równe (Moc [Sinking] celu/2) (1 wywołanie na Umiejętność)\n\nJeżeli Umiejętność, która trafiła wroga atakiem, nakłada [Sinking] (wliczając Liczniki i Szczególne [Sinking]), zadaje zamiast tego obrażenia Posępności równe (Moc [Sinking] celu)\n(stosowane tylko dla Umiejętności nakładającej [Sinking], która pierwsza trafiła atakiem w tej turze)\n\n[Efekt wyłącznie dla Dzikiego Gonu Heathcliff]\nNa początku tury, jeżeli nie ma [NightPathfinding], zyskuje 1 [NightPathfinding]\n- Jeżeli [Coffin] jednostki wynosi 5/10, zamiast tego zyskuje 2/3 [NightPathfinding]\n- Nakłada 1 [SoundOfStorm] na Tożsamości Wichrowych Wzgórz i Rodu Edgarów (3 razy na walkę na Tożsamość)\n\nZa każde zyskanie [Coffin] zyskuje 2 razy więcej\n- Tożsamości Wichrowych Wzgórz i Rodu Edgarów zyskują również 2 [Coffin] przy zabiciu wroga\n\nWartość Poczytalności zmniejszana efektem użycia „Zalujcie, Opłakujcie, Rozpaczajcie” rośnie o 15\n- Dzięki temu Umiejętność i Dar nie pozwalają Poczytalności spaść poniżej -40\n\nPrzy trafieniu ostatnią monetą „Zalujcie, Opłakujcie, Rozpaczajcie”, jeżeli [Sinking] wroga wynosi co najmniej 20, zadaje obrażenia Posępności równe 100% końcowych obrażeń tej monety

1156. [AI · name] 폭풍이 치는 언덕
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].name
   EN: Wuthering Heights
   PL: Wichrowe Wzgórza

1157. [AI · desc] 턴 시작시 정신력이 40 이상이거나 -40 이하이면, [GainSinStockAdder] 1 얻음\n\n[빼기 코인 스킬을 2개 이상 보유한 인격 전용 효과]\n턴 시작시 정신력 15 감소 (해당 효과로 정신력이 -40 미만으로 내려가지 않음)\n\n이번 전투에서 정신력이 -45가 되는 피해를 받았을 때, 해당 턴 동안 정신력이 -44로 유지됨 (전투당 1회)\n(※ 정신력 피해에만 적용되며, 정신력이 변경되거나 E.G.O 스킬 사용과 같이 정신력을 소모하는 경우에는 적용되지 않음)\n\n스킬 3 또는 E.G.O 스킬 공격 시작 전, 스킬 속성과 동일 속성의 E.G.O 자원을 최대 5개 소모하여, (소모한 값 x 10)%만큼 <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].desc
   EN: Turn Start: At 40+ SP, or at -40 SP or lower, gain 1 [GainSinStockAdder]\n\n[Effect exclusive to Identities that have 2 or more Minus Coin Skills]\nTurn Start: Lose 15 SP (this unit's SP does not drop below -40 from this effect)\n\nIn this Encounter, when taking SP damage that would reduce this unit's SP to -45, this unit's SP cannot drop below -44 for the turn (once per Encounter)\n(※ Applies only to SP damage; does not apply to SP-changing effects, or SP-consuming effects such as using E.G.O Skills)\n\nBefore Attack using Skill 3 or an E.G.O Skill, consume up to 5 E.G.O Resources of the same Affinity as the said Skill to deal +(E.G.O Resources consumed x 10)% damage
   PL: Na początku tury, jeżeli Poczytalność wynosi co najmniej 40 lub co najwyżej -40, zyskuje 1 [GainSinStockAdder]\n\n[Efekt wyłącznie dla Tożsamości posiadających co najmniej 2 Umiejętności monety Minus]\nNa początku tury traci 15 Poczytalności (dzięki temu efektowi Poczytalność nie spada poniżej -40)\n\nW tej walce, gdy jednostka otrzyma obrażenia Poczytalności obniżające ją do -45, jej Poczytalność pozostaje na -44 przez tę turę (1 raz na walkę)\n(※ stosowane tylko do obrażeń Poczytalności; nie stosuje się, gdy Poczytalność się zmienia lub jest zużywana, np. przez użycie Umiejętności E.G.O)\n\nPrzed rozpoczęciem ataku Umiejętnością 3 lub Umiejętnością E.G.O, zużywa do 5 Zasobów E.G.O tego samego Grzechu co Umiejętność, zadając <noparse>wzrost Obrażeń</noparse> o (zużyta wartość x 10)%

1158. [AI · name] 서리 온도
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].name
   EN: The Measure of Frost
   PL: Miara Mrozu

1159. [AI · desc] 이스마엘의 레벨이 40레벨로 상승\n이스마엘 인격의 동기화 단계, 에고의 환상해석 단계가 4단계로 상승\n이스마엘은 매 전투마다 [AaCePaBa]을 얻음.
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2017].desc
   EN: Ishmael's level rises to 40.\nIshmael's Uptie and Threadspin Tiers rise to Tier 4.\nIshmael gains [AaCePaBa] at the start of every encounter.
   PL: Poziom Ishmael rośnie do 40\nEtap Synchronizacji Tożsamości Ishmael i etap Splotu Nici jej E.G.O rosną do 4. etapu\nIshmael zyskuje [AaCePaBa] w każdej walce.

1160. [AI · name] 목 조르는 밧줄
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2017].name
   EN: Noose
   PL: Pętla

1161. [AI · desc] 우울 속성 스킬로 합 승리 시 정신력이 가장 낮은 아군 1명의 정신력 5 회복
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2018].desc
   EN: When winning a clash using a Gloom affinity Skill, 1 ally with the lowest SP heals 5 SP
   PL: Przy wygranej Starciu Umiejętnością Posępności, 1 sojusznik o najniższej Poczytalności odzyskuje 5 Poczytalności

1162. [AI · name] 역방향 매듭
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2018].name
   EN: Reverse Knot
   PL: Węzeł Odwrotny

1163. [AI · desc] 오만 속성 스킬로 받는 피해 -10%
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2019].desc
   EN: Pride damage taken -10%
   PL: Otrzymuje -10% obrażeń Umiejętnościami Grzechu Pychy

1164. [AI · name] 녹아내린 LCCB 사원증
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2019].name
   EN: Melted LCCB Employee Badge
   PL: Roztopiona Karta LCCB

1165. [AI · desc] 질투, 분노, 우울 속성 스킬의 피해량 +10%\n해당 속성 스킬의 공명 수가 6 이상이면 해당 속성의 스킬의 피해량 10% 추가 증가
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2020].desc
   EN: Deal +10% damage with Envy, Wrath, and Gloom affinity Skills\nDeal additional +10% corresponding affinity damage when activating 6+ Reson. with one of these affinities
   PL: Umiejętności Grzechów Zazdrości, Gniewu i Posępności zadają +10% obrażeń\nPrzy Rezonansie 6 lub wyższym jednego z tych Grzechów Umiejętności tego Grzechu zadają dodatkowo +10% obrażeń

1166. [AI · name] 절박 매듭
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2020].name
   EN: Desperate's Knot
   PL: Węzeł Rozpaczy

1167. [AI · desc] [Vibration]을 부여하는 스킬의 진동 부여 값 +1
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2021].desc
   EN: Inflict 1 additional [Vibration] with a Skill that inflicts Tremor
   PL: Umiejętności nakładające [Vibration] nakładają o 1 więcej [Vibration]

1168. [AI · name] 인어 기름
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2021].name
   EN: Mermaid Oil
   PL: Olej Syreny

1169. [AI · desc] 턴 종료 시 이번 턴에 체력이 최대 체력의 15% 이상 감소하였을 때, 다음 턴에 공격 위력 증가 2를 얻음
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2022].desc
   EN: Turn End: if more than 15% of the Max HP was lost this turn, gain 2 Attack Power Up next turn
   PL: Na koniec tury, jeżeli w tej turze HP spadło o co najmniej 15% Maks. HP, zyskuje 2 Wzrostu Mocy Ataku na następną turę

1170. [AI · name] 교차 매듭
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2022].name
   EN: Crossed Knot
   PL: Skrzyżowany Węzeł

1171. [AI · desc] 정신력이 0 미만일 때 질투, 분노, 우울 속성의 최종 위력 +1
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2023].desc
   EN: When at less than 0 SP, Final Power +1 to Envy, Wrath, and Gloom affinities
   PL: Przy Poczytalności poniżej 0 Umiejętności Grzechów Zazdrości, Gniewu i Posępności zyskują Moc Końcową +1

1172. [AI · name] 강박 매듭
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2023].name
   EN: Compulsive's Knot
   PL: Węzeł Natręctwa

1173. [AI · desc] [Laceration]이 부여된 적에게 스킬의 첫번째 코인 앞면 적중 시 호흡 1을 얻음
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2024].desc
   EN: Gain 1 Poise when a Skill's first coin Heads Hits against an enemy with [Laceration]
   PL: Przy trafieniu pierwszą monetą Awersu Umiejętnością na wroga z nałożonym [Laceration], zyskuje 1 Oddech

1174. [AI · name] 녹슨 갈고리
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2024].name
   EN: Rusted Hook
   PL: Zardzewiały Hak

1175. [AI · desc] [Bullet]을 보유한 캐릭터의 탄환 최대 값 +3
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2025].desc
   EN: Identities with [Bullet] start encounters with +3 max Ammo
   PL: Postacie posiadające [Bullet] zyskują maksymalną wartość amunicji +3

1176. [AI · name] 보급 탄창
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2025].name
   EN: Standard Issue Mag
   PL: Standardowy Magazynek

1177. [AI · desc] 이스마엘의 모든 스킬의 최종 위력 +2\n아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 신속, 공격 위력 증가 1을 얻음 (턴 당 1회)
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2026].desc
   EN: Ishmael's Skills gain +2 Final Power\nWhen an ally dies, remaining allies gain 1 Haste and 1 Attack Power Up next turn (Once per turn)
   PL: Wszystkie Umiejętności Ishmael zyskują Moc Końcową +2\nGdy sojusznik ginie, pozostali sojusznicy zyskują 1 Pośpiech i 1 Wzrost Mocy Ataku na następną turę (1 raz na turę)

1178. [AI · name] 풀리지 않는 매듭
   źródło: EGOgift_StoryDungeon-a1c5p3.json :: dataList[id=2026].name
   EN: Unbreakable Knot
   PL: Nierozwiązywalny Węzeł

1179. [AI · desc] 에고 기프트 획득 시 던전 내에서 아래의 효과 적용\n• 돈키호테의 레벨이 50레벨로 상승\n• 돈키호테 인격의 동기화 단계, E.G.O의 환상해석 단계가 4단계로 상승\n(레벨, 동기화, 환상해석 단계가 더 높은 경우 유지함.)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].desc
   EN: Upon obtaining this E.G.O Gift, gain the following effects:\n• Don Quixote's level rises to 50\n• Don Quixote's Uptie and Threadspin Tiers rise to Tier 4\n(If the Level, Uptie Tier, or Threadspin Tier are higher than the above values, then maintain those values.)
   PL: Przy zdobyciu tego Daru E.G.O stosuje w lochu następujące efekty\n• Poziom Don Kichota rośnie do 50\n• Etap Synchronizacji Tożsamości Don Kichota i etap Splotu Nici E.G.O rosną do 4. etapu\n(jeżeli Poziom, Synchronizacja lub Splot Nici mają wyższe wartości, są zachowywane.)

1180. [AI · name] 깨어진 꿈
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].name
   EN: A Broken Dream
   PL: Rozbite Marzenie

1181. [AI · desc] [Laceration], 특수 출혈과 [Burst]의 합이 10 이상 부여된 적에게 공격 적중 시 [Breath] 위력 1을 얻고, 자신의 [Breath] 횟수 1 증가 (스킬당 최대 3회 발동)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2048].desc
   EN: On Hit against targets with 10+ (sum of [Laceration], 'Unique Bleed', and [Burst]): gain 1 [Breath] Potency and Count (3 times per Skill)
   PL: Przy trafieniu celu z sumą [Laceration], Szczególnego Krwawienia i [Burst] co najmniej 10, zyskuje 1 Moc [Breath] i Liczniki [Breath] +1 (maks. 3 razy na Umiejętność)

1182. [AI · name] 라만차랜드 자유이용권
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2048].name
   EN: La Manchaland All-day Pass
   PL: Bilet Całodniowy La Manchaland

1183. [AI · desc] 스테이지 1턴 시작 시 모든 캐릭터가 [Laceration] 위력 4, [Laceration] 횟수 4를 얻음.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2049].desc ; dataList[id=2049].simpleDesc[abilityID=2049].simpleDesc
   EN: First Turn Start of an Encounter: all units gain 4 [Laceration] Potency and Count.
   PL: Na początku 1. tury spotkania wszystkie Postacie zyskują 4 Moc [Laceration] i 4 Liczniki [Laceration].

1184. [AI · name] 라만차랜드 일반이용권
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2049].name
   EN: La Manchaland Standard Pass
   PL: Przepustek La Manchalandu

1185. [AI · desc] 스킬 피해로 적 처치 시 현재 정신력이 가장 낮은 아군 1명의 정신력 8 회복.\n공격 종료 시 [Laceration], 특수 출혈과 [Burst]의 합이 10 이상 부여된 적이 사망한 경우, 다음 턴에 처치한 캐릭터가 [AttackUp] 2 얻음. (턴 당 3회 발동)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2050].desc
   EN: On Kill with a Skill damage: 1 ally with the least SP heals 8 SP.\nAttack End: If an enemy with 10+ (sum of [Laceration], 'Unique Bleed', and [Burst]) is defeated, the unit who killed that enemy gains 2 [AttackUp] next turn. (3 times per turn)
   PL: Przy zabiciu wroga obrażeniami Umiejętności, 1 sojusznik o najniższej Poczytalności odzyskuje 8 Poczytalności.\nNa koniec ataku, jeżeli ginie wróg z sumą [Laceration], Szczególnego Krwawienia i [Burst] co najmniej 10, pokonująca go Postać zyskuje 2 [AttackUp] na następną turę. (3 razy na turę)

1186. [AI · name] 승리의 증표
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2050].name
   EN: Token of Victory
   PL: Znak Zwycięstwa

1187. [AI · desc] 현재 체력 비율이 가장 높은 아군 1명이 공격 스킬 사용 시 [Laceration]을 10 얻고, [AttackUp] 3, [DefenseUp] 3 얻음.(턴 당 최대 1회)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2051].desc
   EN: When 1 ally with currently the highest HP percentage uses an Attack Skill, gain 10 [Laceration], 3 [AttackUp], and 3 [DefenseUp]. (once per turn)
   PL: Gdy 1 sojusznik o najwyższym aktualnym HP% użyje Umiejętności ataku, zyskuje 10 [Laceration], 3 [AttackUp] i 3 [DefenseUp]. (maks. 1 raz na turę)

1188. [AI · name] 고해 채찍
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2051].name
   EN: Self-flagellation Whip
   PL: Bicz Samoumęczenia

1189. [AI · desc] 연속 전투에서 새로운 적이 등장하면, 전투 시작 시 해당 적에게 [Laceration] 5, [Laceration] 횟수 3 부여.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2052].desc ; dataList[id=2052].simpleDesc[abilityID=2052].simpleDesc
   EN: Chain Battles: when a new enemy enters the battle, inflict 5 [Laceration] and +3 [Laceration] Count against that enemy at Combat Start.
   PL: Walki Łańcuchowe: gdy pojawi się nowy wróg, nakłada na niego na początku walki 5 [Laceration] i 3 Liczniki [Laceration].

1190. [AI · name] 퍼레이드의 가면
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2052].name
   EN: Mask of the Parade
   PL: Maska Parady

1191. [AI · desc] 아군 사망 시 해당 아군의 1,2,3스킬 속성의 E.G.O 자원 1개씩과 무작위 E.G.O 자원 1개 획득\n공격 종료 시 적이 사망했다면, 무작위 E.G.O 자원 1개 획득 (스킬당 최대 1회)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2053].desc
   EN: When an ally dies, gain 1 E.G.O resource for each of that ally's Skills 1, 2, and 3 and 1 random E.G.O resource\nAttack End: If the enemy is killed, gain 1 random E.G.O resource (once per Skill)
   PL: Gdy ginie sojusznik, zyskuje po 1 Zasobie E.G.O Grzechu Umiejętności 1, 2 i 3 tego sojusznika oraz 1 losowy Zasób E.G.O\nNa koniec ataku, jeżeli wróg ginie, zyskuje 1 losowy Zasób E.G.O (maks. 1 raz na Umiejętność)

1192. [AI · name] 먹어치우는 큐브
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2053].name
   EN: Devouring Cube
   PL: Żarłoczny Sześcian

1193. [AI · desc] 스테이지 1턴 시작 시 전투에 배치된 인격의 정신력이 5 감소하고, 해당 인격이 3턴동안 [Enhancement] 1 얻음.\n혈귀 인격인 경우, 정신력 10 감소. 3턴동안 [Enhancement] 2를 얻고, 스킬, 코인의 효과로 [Laceration] 위력, 횟수를 부여할 때 부여량 +1
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2054].desc
   EN: First Turn Start of an Encounter: every Identity on the field loses 5 SP and gains 1 [Enhancement] for 3 turns.\nIf the said Identity is a Bloodfiend, lose 10 SP, gain 2 [Enhancement] for 3 turns, and inflict +1 more [Laceration] Potency and Count with its Skill & Coin effects
   PL: Na początku 1. tury spotkania Poczytalność Tożsamości na polu maleje o 5, a ta Tożsamość zyskuje 1 [Enhancement] na 3 tury.\nJeżeli Tożsamość jest Krwiożercą, traci 10 Poczytalności; zyskuje 2 [Enhancement] na 3 tury, a przy nakładaniu Mocy [Laceration] i Liczników [Laceration] efektem Umiejętności lub Monety nakłada o 1 więcej

1194. [AI · name] 끝없는 허기
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2054].name
   EN: Endless Hunger
   PL: Nieustający Głód

1195. [AI · desc] 오만 속성의 스킬로 합 승리 시 정신력 5 회복.\n해당 스킬로 합 승리 후 적중 시 대상의 [Laceration] 횟수, [Burst] 횟수 1 증가 (스킬 당 최대 4회)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2055].desc
   EN: On Clash Win with a Pride Skill: heal 5 SP.\nOn Hit after Clash Win with the said Skill: inflict +1 [Laceration] Count and +1 [Burst] Count (4 times per Skill)
   PL: Przy wygranej Starciu Umiejętnością Grzechu Pychy odzyskuje 5 Poczytalności.\nPrzy trafieniu po wygranej tą Umiejętnością, zwiększa Liczniki [Laceration] i [Burst] celu o 1 (maks. 4 na Umiejętność)

1196. [AI · name] 작은 꿈
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2055].name
   EN: A Little Dream
   PL: Małe Marzenie

1197. [AI · desc] [Laceration] 또는 특수 출혈이 부여된 대상에게 공격 적중 시 체력 2-5 회복.\n[BloodDinner]을 소모하는 스킬의 코인 위력 +1
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2056].desc
   EN: On Hit against targets with [Laceration] or 'Unique Bleed': heal 2~5 HP.\nSkills that consume [BloodDinner]: Coin Power +1
   PL: Przy trafieniu celu z [Laceration] lub Szczególnym Krwawieniem, odzyskuje 2-5 HP.\nUmiejętności zużywające [BloodDinner] zyskują Moc Monet +1

1198. [AI · name] 허황된 꿈
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2056].name
   EN: A Hollow Dream
   PL: Puste Marzenie

1199. [AI · desc] 돈키호테의 모든 스킬의 최종 위력 +2\n아군이 사망한 경우, 남은 아군이 정신력을 15 회복하고, 턴 종료 시 다음 턴에 [Enhancement] 1을 얻음 (최대 [Enhancement] 획득량 : 3)
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2057].desc
   EN: All of Don Quixote's Skills gain Final Power +2\nWhen an ally dies, the remaining allies heal 15 SP, and at Turn End, gain 1 [Enhancement] next turn (max [Enhancement]: 3)
   PL: Wszystkie Umiejętności Don Kichota zyskują Moc Końcową +2\nGdy ginie sojusznik, sojusznicy odzyskują 15 Poczytalności, a na koniec tury zyskują 1 [Enhancement] na następną turę (maks. zdobytych [Enhancement]: 3)

1200. [AI · name] 다시 꾸는 꿈
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2057].name
   EN: The Dream Begins Anew
   PL: Marzenie na Nowo

1201. [AI · desc] 단일 코인 스킬을 사용하여 적에게 적중 시, 대상에게 [Laceration] 위력 1 부여하고 다음 턴까지 [DefenseDown] 2 부여.\n\n대상이 [Laceration]또는 특수 출혈에 걸린 상태일 경우, 효과가 강화되어 [Laceration] 위력 3 부여.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2058].desc
   EN: When hitting an enemy using a single-Coin Skill, inflict 1 [Laceration] Potency. Inflict 2 [DefenseDown] until the end of the next turn.\nIf the target already has [Laceration] or 'Unique Bleed', inflict 3 [Laceration] Potency instead.
   PL: Przy trafieniu wroga Umiejętnością z jedną monetą, nakłada 1 Moc [Laceration] i 2 [DefenseDown] do końca następnej tury.\n\nJeżeli cel jest w stanie [Laceration] lub 'Szczególnego Krwawienia', efekt jest wzmocniony i nakłada 3 Moc [Laceration].

1202. [AI · desc] 턴 종료 시, 모든 적에게 현재 속도만큼 [Burst] 위력을 부여.\n\n색욕 완전 공명을 발동하였다면 전투 시작 시, 무작위 적 하나에게 [Burst] 위력 3, [Burst] 횟수 3 부여.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2059].desc
   EN: Turn End: Inflict [Burst] Potency on all enemies equal to their current Speed values.\n\nWhen activating Lust Absolute Resonance, apply 3 [Burst] Potency and +3 [Burst] Count to a random enemy at Combat Start.
   PL: Na koniec tury nakłada Moc [Burst] równą ich bieżącej Szybkości wszystkim wrogom.\n\nPrzy wywołaniu Pełnego Rezonansu Żądzy, na początku walki nakłada 3 Moc [Burst] i 3 Liczniki [Burst] na losowego wroga.

1203. [AI · desc] 집중 전투 방식이 아닌 전투 스테이지 입장 시, 모든 적에게 최대 체력 20%만큼 고정 피해를 입힘.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2060].desc
   EN: At the start of a non-Focused Encounter, all enemies take fixed damage equal to 20% of their Max HP.
   PL: Na początku spotkania innego niż potyczki skupione zadaje obrażenia stałe równe 20% Maks. HP wszystkim wrogom.

1204. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬(E.G.O 스킬 제외)로 적에게 피해를 입힐 때, 가하는 피해량 +10%.\n\n해당 스킬로 적에게 이번 턴 동안 처음으로 [VibrationExplosion]을 적용하였다면, 다음 턴에 [Vibration] 횟수 2 부여 (턴 당 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2036].desc
   EN: When dealing damage to an enemy with Attack Skills(Not counting E.G.O Skills) that inflict [Vibration] Potency, Count, or Unique Tremor, deal +10% damage.\n\nIf the Skill triggered [VibrationExplosion] on the enemy for the first time this turn, inflict +2 [Vibration] Count next turn (once per turn)
   PL: Gdy Umiejętność ataku (poza Umiejętnościami E.G.O) nakładająca Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' zadaje wrogowi obrażenia, zadaje +10% obrażeń.\n\nJeżeli ta Umiejętność po raz pierwszy w tej turze wywoła [VibrationExplosion] na wrogu, nakłada w następnej turze +2 Licznika [Vibration] (1 raz na turę).

1205. [AI · name] 은빛 시계 케이스
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2036].name
   EN: Silver Watch Case
   PL: Srebrne Etui na Zegarek

1206. [AI · desc] 자신보다 속도가 높은 적과 합을 진행할 때, 합 위력 +1.\n\n자신보다 속도가 높은 적에게 피해를 가할 때, 다음 턴에 대상에게 [Vibration] 위력 3, [Vibration] 횟수 2 부여 (턴 당 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2037].desc
   EN: When Clashing with a faster enemy, Clash Power +1.\n\nWhen dealing damage to a faster enemy, inflict 3 [Vibration] Potency and +2 [Vibration] Count next turn. (once per turn)
   PL: Podczas starcia z wrogiem szybszym niż jednostka, Moc Starcia +1.\n\nGdy zadaje obrażenia wrogowi szybszemu, nakłada w następnej turze 3 Moc [Vibration] i +2 Licznika [Vibration] na cel (1 raz na turę).

1207. [AI · name] 빛바랜 시계 케이스
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2037].name
   EN: Faded Watch Case
   PL: Wyblakłe Etui na Zegarek

1208. [AI · desc] 턴 종료 시, 속도가 제일 빠른 적 1명에게 다음 턴에 [Binding] 1 부여 (환상체일 경우, 부위 하나).\n\n대상이 [Vibration] 또는 특수 진동을 보유한 경우, 효과가 강화되어 [Binding] 2 부여.\n\n아군이 [Binding]을 보유한 대상을 공격할 때, 가하는 피해량 +(5 + [[Binding] 수치x2.5])% (최대 15%).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2038].desc
   EN: Turn End: Inflict 1 [Binding] to the fastest enemy next turn. (for Abnormalities, a Part)\n\nIf the target has [Vibration] or 'Unique Tremor', inflict 2 [Binding] instead.\n\nWhen an ally attacks targets with [Binding], deal +(5 + (2.5 x [Binding] value)) more damage. (max 15%)
   PL: Na koniec tury nakłada w następnej turze 1 [Binding] na najszybszego wroga (w przypadku Anomalii — jedna Partia).\n\nJeżeli cel ma [Vibration] lub 'Szczególny Wstrząs', zamiast tego nakłada 2 [Binding].\n\nGdy sojusznik atakuje cel z [Binding], zadaje +(5 + (2.5 x wartość [Binding]))% obrażeń (maks. 15%).

1209. [AI · name] 경고장
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2038].name
   EN: Warning Notice
   PL: Ostrzeżenie

1210. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 낮은 적 3명에게 (9-현재 속도)만큼 [Vibration] 위력 부여 (최소 3).\n\n턴 시작 시 [Vibration] 또는 특수 진동을 12 이상 보유한 적을 대상으로 가하는 피해량 +10%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2039].desc
   EN: First Turn Start of a wave: inflict (9 - current Speed) [Vibration] Potency to 3 enemies with the slowest Speed. (min. 3)\n\nDeal +10% damage against targets with 12+ [Vibration] or 'Unique Tremor' at Turn Start.
   PL: Na pierwszym początku tury fali nakłada Moc [Vibration] równą (9-bieżąca Szybkość) na 3 wrogów z najniższą Szybkością (min. 3).\n\nZadaje +10% obrażeń celom z 12+ Moc [Vibration] lub 'Szczególny Wstrząs' na początku tury.

1211. [AI · name] 에칭 시계침
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2039].name
   EN: Etched Clock Hands
   PL: Grawerowane Wskazówki Zegara

1212. [AI · desc] 웨이브 첫 턴 시작 시, 속도가 제일 높은 적 1명에게 (9-현재 속도)만큼 [Vibration] 위력(최소 3)과 그 수치의 절반만큼 [Vibration] 횟수를 부여(올림하여 처리, 환상체일 경우 부위 하나).\n\n턴 시작 시 [Vibration] 또는 특수 진동을 12 이상 보유한 적에게 받는 피해량 -10%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2040].desc
   EN: First Turn Start of a wave: inflict (9 - current Speed) [Vibration] Potency (min. 3) and (9 - current Speed)/2 [Vibration] Count to 1 enemy with the fastest Speed. (rounded up; for Abnormalities, a Part)\n\nTake -10% damage from targets with 12+ [Vibration] or 'Unique Tremor' at Turn Start.
   PL: Na pierwszym początku tury fali nakłada (9-bieżąca Szybkość) Moc [Vibration] (min. 3) i tyle samo Licznika [Vibration], ile wynosi połowa tej wartości (zaokrąglone w górę; w przypadku Anomalii — jedna Partia) na 1 wroga z najwyższą Szybkością.\n\nOtrzymuje -10% obrażeń od celów z 12+ Moc [Vibration] lub 'Szczególny Wstrząs' na początku tury.

1213. [AI · name] 녹슨 시계침
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2040].name
   EN: Rusted Clock Hands
   PL: Zardzewiałe Wskazówki Zegara

1214. [AI · desc] [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬(E.G.O 스킬 제외)을 보유한 아군이 적과 합하여 승리 시, [Vibration] 위력 2, [Vibration] 횟수 2 부여 (턴 당 2회).\n\n유로지비 소속 인격일 경우 효과가 강화되어, [Vibration] 위력 3, [Vibration] 횟수 3 부여 (턴 당 3회)\n\n해당 인격이 자신보다 공격 레벨이 높은 적과 합 진행 시 합 위력 +2, 합하여 승리 시 가하는 피해량 +20%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2041].desc
   EN: When an ally with Attack Skills(Not E.G.O Skills) that inflict [Vibration] Potency, Count, or 'Unique Tremor' wins a Clash, inflict 2 [Vibration] Potency and +2 [Vibration] Count. (2 times per turn)\n\nYurodivy Identities: inflict 3 [Vibration] Potency and +3 [Vibration] Count instead (3 times per turn)\n\nIf the affected Identity Clashes against targets with higher Offense Levels, Clash Power +2; deal +20% damage when attacking after winning the Clash.
   PL: Gdy sojusznik z Umiejętnością ataku (poza Umiejętnościami E.G.O) nakładającą Moc [Vibration], Licznik [Vibration] lub 'Szczególny Wstrząs' wygrywa starcie z wrogiem, nakłada 2 Moc [Vibration] i +2 Licznika [Vibration] (2 razy na turę).\n\nTożsamości Yurodivy: efekt jest wzmocniony i nakładają 3 Moc [Vibration] i +3 Licznika [Vibration] (3 razy na turę).\n\nGdy ta Tożsamość prowadzi starcie z wrogiem o wyższym Poziomie Ataku, zyskuje Moc Starcia +2, a gdy atakuje po wygranej w starciu, zadaje +20% obrażeń.

1215. [AI · name] 낙수의 잔
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2041].name
   EN: Chalice of Trickle-down
   PL: Kielich Kapnących Kropli

1216. [AI · desc] 자신보다 속도가 2 이상 높은 적에게 가하는 피해량 +(5 + 속도 차이x2.5)% (최대 15%).\n\n턴 종료 시 이번 턴 동안 자신보다 속도가 2 이상 높은 적에게 공격 스킬(E.G.O 스킬 제외)을 사용하여 한 번이라도 피해를 입혔다면, 다음 턴에 대상에게 [Binding] 2, [ResultReduction] 1을 부여 (턴 당 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2042].desc
   EN: Deal +(5 + (2.5 x Speed difference))% damage against faster enemies with 2+ Speed difference. (max 15%)\n\nTurn End: If an ally dealt damage with an Attack Skill (Not counting E.G.O Skills) this turn against faster enemies with 2+ Speed difference, inflict 2 [Binding] and 1 [ResultReduction] to the enemy next turn. (once per turn)
   PL: Zadaje +(5 + różnica Szybkości x 2.5)% obrażeń wrogom szybszym o co najmniej 2 Szybkości (maks. 15%).\n\nNa koniec tury, jeżeli w tej turze zadano wrogom szybszym o co najmniej 2 Szybkości obrażenia Umiejętnością ataku (poza Umiejętnościami E.G.O) chociaż raz, nakłada w następnej turze na wroga 2 [Binding] i 1 [ResultReduction] (1 raz na turę).

1217. [AI · name] 선불 시간 영수증
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2042].name
   EN: Prepaid Time Receipt
   PL: Rachunek za Przedpłacony Czas

1218. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 공격 스킬(E.G.O 스킬 포함)을 사용하여 적을 [Switch_Vibration]할 경우, 변환되는 [Vibration] 위력과 [Vibration] 횟수 값이 1.5배로 적용(다른 유형으로 변환되는 경우에만 적용)되고 다음 턴에 [DefenseDown] 5를 부여 (턴 당 1회).\n\n턴 시작 시, 속도가 제일 낮은 적 3명에게 (12-현재 속도)만큼 [Vibration] 위력 부여 (최소 6, 웨이브 당 최대 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2043].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor'. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' triggers [Switch_Vibration] on an enemy with Attack Skills(Including E.G.O Skills): multiply the [Vibration] Potency and Count by 1.5(only when actually Converting them into different 'Tremor' types) and inflict 5 [DefenseDown] next turn. (once per turn)\n\nTurn Start: inflict (12 - current Speed) [Vibration] Potency (min. 6) to 3 enemies with the slowest Speed. (once per wave)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętności 3 sojuszników nakładających Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs zyskują Moc Monet +2 i zadają +25% obrażeń.\n\nGdy sojusznik nakładający Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs [Switch_Vibration] wroga Umiejętnością ataku (wliczając Umiejętności E.G.O), przekształcana Moc [Vibration] i Liczniki [Vibration] są stosowane 1,5 razy większe (tylko przy przekształceniu w inny typ) i nakłada 5 [DefenseDown] na następną turę (1 raz na turę).\n\nNa początku tury 3 wrogów o najniższej Szybkości zyskuje Moc [Vibration] równą (12-obecna Szybkość) (min. 6; maks. 1 raz na falę).

1219. [AI · name] 회중시계 : 타입 L
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2043].name
   EN: Pocket Watch : Type L
   PL: Zegarek Kieszonkowy : Typ L

1220. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 자신보다 속도가 2 이상 느린 적에게 피해를 입힐 때 가하는 피해량 +(대상이 보유한 [Vibration] 위력, 최대 25)%, 피해를 입힐 때마다 [DefenseDown] 2 부여 (최대 6).\n\n턴 시작 시, 속도가 제일 높은 적 1명에게 (12-현재 속도)만큼 [Vibration] 위력(최소 6)과 그 수치의 절반만큼 [Vibration] 횟수를 부여(올림하여 처리, 환상체일 경우 부위 하나, 웨이브 당 최대 1회).
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2044].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' deals damage to a slower enemy with 2+ Speed difference between them: deal +([Vibration] Potency on target, max 25)% damage and inflict 2 [DefenseDown] every time the ally deals damage (max 6)\n\nTurn Start: inflict (12 - current Speed) [Vibration] Potency (min. 6) and (12 - current Speed)/2 [Vibration] Count to 1 enemy with the fastest Speed. (rounded up; for Abnormalities, a Part; once per wave)
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętności 3 sojuszników nakładających Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs zyskują Moc Monet +2 i zadają +25% obrażeń.\n\nGdy sojusznik nakładający Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs zadaje obrażenia wrogowi o co najmniej 2 Szybkości wolniejszemu od niego, zadaje +(Moc [Vibration] celu, maks. 25)% obrażeń, a przy każdym zadaniu obrażeń nakłada 2 [DefenseDown] (maks. 6).\n\nNa początku tury nakłada 1 wrogowi z najwyższą Szybkością Moc [Vibration] równą (12-obecna Szybkość) (min. 6) i Liczniki [Vibration] równe połowie tej wartości (zaokrąglając w górę; w przypadku Anomalii — 1 Partię; maks. 1 raz na falę).

1221. [AI · name] 회중시계 : 타입 E
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2044].name
   EN: Pocket Watch : Type E
   PL: Zegarek Kieszonkowy : Typ E

1222. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n유로지비 소속 인격일 경우 효과가 강화되어 스킬 3의 코인 위력 +2, 피해량 +(25 + 대상이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합, 최대 100)%.\n\n유로지비 소속 인격이 턴 시작 시, 자신의 [Vibration] 횟수 3 증가.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2045].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nYurodivy Identities: Skill 3 gains Coin Power +2 and deal +(25 + (sum of [Vibration] Potency and Count on target))% damage. (max 100%)\n\nYurodivy Identities: gain +3 [Vibration] Count at Turn Start.
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętności 3 sojuszników nakładających Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs zyskują Moc Monet +2 i zadają +25% obrażeń.\n\nJeżeli Tożsamość należy do Jurodiwi, efekt jest wzmocniony: Umiejętność 3 zyskuje Moc Monet +2 i zadaje +(25 + suma Mocy [Vibration] i Liczników [Vibration] celu, maks. 100)% obrażeń.\n\nTożsamości Jurodiwi zwiększają na początku tury własne Liczniki [Vibration] o 3.

1223. [AI · name] 회중시계 : 타입 Y
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2045].name
   EN: Pocket Watch : Type Y
   PL: Zegarek Kieszonkowy : Typ Y

1224. [AI · desc] 턴 시작 시, [Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 공격 스킬을 보유한 인격이 5인 이상이면, 이번 전투 동안 발동 (E.G.O 스킬 제외. 대기 인원 제외)\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 사용하는 스킬 3의 코인 위력 +2, 피해량 +25%.\n\n[Vibration] 위력 또는 [Vibration] 횟수 또는 특수 진동을 부여하는 아군이 합을 진행할 때, 자신보다 속도가 2 이상 높은 적과 진행할 경우 합 위력 +2, 가하는 피해량 +(대상이 보유한 [Vibration] 위력, 최대 50)%.\n\n 턴 시작 시, 속도가 제일 느린 아군 셋이 속도가 느린 순으로 [AttackUp] 5, [AttackUp] 3, [AttackUp] 2를 얻음.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2046].desc
   EN: Turn Start: This Gift activates for the whole Encounter when 5 or more Identities have Attack Skills that apply [Vibration] Potency, Count, or 'Unique Tremor' effects. (except E.G.O Skills; except Backup Units)\n\nTo allies' Skill 3s that inflict [Vibration] Potency, Count, or 'Unique Tremor': Coin Power +2 and deal +25% damage.\n\nWhen an ally that inflicts [Vibration] Potency, Count, or 'Unique Tremor' Clashes against a faster enemy with 2+ Speed difference: Clash Power +2 and deal +([Vibration] Potency on target)% damage. (max 50%)\n\nTurn Start: from slowest to fastest, the 3 slowest allies gain 5 [AttackUp], 3 [AttackUp], and 2 [AttackUp] respectively.
   PL: Na początku tury, jeżeli co najmniej 5 Tożsamości ma Umiejętności ataku nakładające Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs, Dar ten uruchamia się na całą walkę (poza Umiejętnościami E.G.O; z pominięciem jednostek zapasowych)\n\nUmiejętności 3 sojuszników nakładających Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs zyskują Moc Monet +2 i zadają +25% obrażeń.\n\nGdy sojusznik nakładający Moc [Vibration], Liczniki [Vibration] lub Szczególny Wstrząs prowadzi Starcie z wrogiem o co najmniej 2 Szybkości szybszym od niego, zyskuje Moc Starcia +2 i zadaje +(Moc [Vibration] celu, maks. 50)% obrażeń.\n\nNa początku tury 3 najwolniejsi sojusznicy zyskują, w kolejności od najwolniejszego, 5 [AttackUp], 3 [AttackUp] i 2 [AttackUp].

1225. [AI · name] 회중시계 : 타입 P
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2046].name
   EN: Pocket Watch : Type P
   PL: Zegarek Kieszonkowy : Typ P

1226. [AI · desc] 모든 아군의 방어 레벨 +5
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1001].desc
   EN: All allies gain +5 Defense Level.
   PL: Poziom Obrony wszystkich sojuszników +5.

1227. [AI · name] 신도의 가면
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1001].name
   EN: Mask of a Devotee
   PL: Maska Wyznawcy

1228. [AI · desc] 모든 아군 최대 체력 +10%
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1002].desc
   EN: All allies gain +10% max HP.
   PL: Maks. HP wszystkich sojuszników +10%.

1229. [AI · name] 허름한 붕대
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1002].name
   EN: Shoddy Dressing
   PL: Lichy Opatrunek

1230. [AI · desc] 턴 시작 시 체력이 50% 미만인 아군의 체력 5 회복
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1003].desc
   EN: At the start of the turn, allies with 50% or less health heal 5 HP.
   PL: Na początku tury sojusznicy z HP poniżej 50% odzyskują 5 HP

1231. [AI · name] 짓물린 파편
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1003].name
   EN: Festered Fragment
   PL: Zagniły Odłamek

1232. [AI · desc] 모든 아군의 공격 레벨 +5, 방어 레벨 +5
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1004].desc
   EN: All allies gain +5 Offense Level and +5 Defense Level
   PL: Poziom Ataku i Poziom Obrony wszystkich sojuszników +5

1233. [AI · name] 피 묻은 신도의 가면
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1004].name
   EN: Bloodied Mask of a Devotee
   PL: Krwawa Maska Wyznawcy

1234. [AI · desc] 매 전투에서 3턴동안 모든 적에게 속박 2 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1005].desc
   EN: For the first 3 turns of battle, inflict 2 Bind on all enemies.
   PL: W każdej walce przez pierwsze 3 tury nakłada 2 Spętania na wszystkich wrogów.

1235. [AI · name] 흑단 브로치
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1005].name
   EN: Ebony Brooch
   PL: Hebanowa Broszka

1236. [AI · desc] 매 전투의 첫 턴마다 모든 적에게 화상 1(5회 발동) 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1006].desc
   EN: On the first turn of battle, inflict 1 Burn on all enemies 5 times.
   PL: W pierwszej turze każdej walki nakłada 1 Podpalenie na wszystkich wrogach (5 wywołań)

1237. [AI · name] 종말의 부조
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1006].name
   EN: Etched Doomsday
   PL: Rzeźba Zagłady

1238. [AI · desc] 모든 아군의 가하는 피해량 +10%
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1011].desc
   EN: All allies deal +10% damage.
   PL: Wszyscy sojusznicy zadają +10% obrażeń.

1239. [AI · name] 장난감 주먹
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1011].name
   EN: Toy Fist
   PL: Zabawkowa Pięść

1240. [AI · desc] 모든 아군의 속도 +1
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1012].desc
   EN: All allies gain +1 Speed.
   PL: Szybkość wszystkich sojuszników +1.

1241. [AI · name] 장난감 발
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1012].name
   EN: Toy Foot
   PL: Zabawkowa Stopa

1242. [AI · desc] 모든 아군의 최대 체력 +10%
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1013].desc
   EN: All allies gain +10% max HP
   PL: Maks. HP wszystkich sojuszników +10%

1243. [AI · name] 장난감 나사
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1013].name
   EN: Toy Screw
   PL: Zabawkowa Śruba

1244. [AI · desc] 매 턴 시작 시 현재 체력이 가장 낮은 아군 1명이 보호 2를 얻음
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1014].desc
   EN: At the start of the turn, apply 2 Protection to the ally with the least HP.
   PL: Na początku każdej tury 1 sojusznik o najniższym aktualnym HP zyskuje 2 Ochrony

1245. [AI · name] 무지개 태엽
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1014].name
   EN: Rainbow Mainspring
   PL: Tęczowa Sprężyna

1246. [AI · desc] 매 턴 시작 시 현재 체력이 가장 낮은 아군 1명이 보호 1을 얻음
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1015].desc
   EN: At the start of the turn, apply 1 Protection to the ally with the least HP.
   PL: Na początku każdej tury 1 sojusznik o najniższym aktualnym HP zyskuje 1 Ochrony

1247. [AI · name] 녹슨 태엽
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1015].name
   EN: Rusty Mainspring
   PL: Zardzewiała Sprężyna

1248. [AI · desc] 전투에서 체력이 0이 되는 피해를 입을 때, 체력이 1 미만으로 감소하지 않음\n다음 턴에 체력을 최대로 회복하고, 시술 3을 얻음\n전투 종료 시 체력이 남아있어도 사망함.(던전 내 1회 발동 후 소멸)
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1016].desc
   EN: During battle, if an ally takes lethal damage, their HP won’t go below 1.\nOn the next turn, fully heal their HP and gain 3 Surgery.\nThey will die at the end of the battle.\n(Activates once per dungeon, then the Gift expires.)
   PL: Gdy w walce sojusznik otrzyma obrażenia redukujące HP do 0, HP nie maleje poniżej 1\nNa następną turę odzyskuje HP do maksimum i zyskuje 3 Zabiegów\nNa koniec walki ginie, nawet jeżeli ma pozostałe HP. (wywoływane raz w lochu, po czym Dar znika)

1249. [AI · name] 긴급 시술 장치
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1016].name
   EN: Emergency Surgical Kit
   PL: Awaryjny Zestaw Zabiegowy

1250. [AI · desc] 색욕 속성 스킬로 합 승리 시 다음 턴에 속박, 취약 1 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1018].desc
   EN: After winning a Clash using a Lust skill, inflict 1 Bind and 1 Fragile next turn.
   PL: Przy wygranej Starciu Umiejętnością Grzechu Żądzy, nakłada 1 Spętania i 1 Wrażliwości na następną turę.

1251. [AI · name] 꿈틀거리는 리본
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1018].name
   EN: Writhing Ribbon
   PL: Wierzgająca Wstążka

1252. [AI · desc] 다음 3번의 전투 동안 신속 3을 얻은 상태로 전투 시작.\n전투 3회 종료 후 소멸
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1032].desc
   EN: Start the next 3 battles with 3 Haste.\nExpires afterward.
   PL: Zaczyna następne 3 walki z 3 Pośpiechu.\nZnika po 3 ukończonych walkach

1253. [AI · name] 횃불 더미
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1032].name
   EN: Torch Stack
   PL: Stos Pochodni

1254. [AI · desc] 특정 선택지에서 사용 가능. 사용 시 소멸.
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1033].desc
   EN: Used in certain events. Expires on use.
   PL: Można użyć w określonych wydarzeniach. Znika po użyciu.

1255. [AI · name] 옛 창고의 열쇠
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1033].name
   EN: Old Warehouse’s Key
   PL: Klucz do Starego Magazynu

1256. [AI · desc] 색욕 속성 스킬을 가진 수감자에게만 적용\n이번 턴에 공격으로 피해를 받지 않았으면, 다음 턴에 신속 2, 수비 위력 증가 2를 얻음\n이번 턴에 공격으로 피해를 받았으면, 다음 턴에 속박 2, 공격 위력 증가 2를 얻음
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1034].desc
   EN: Allies with Lust skills gain the following effects:\nIf the unit took no damage from attacks this turn, gain 2 Haste and 2 Defense Power Up next turn.\nIf the unit took damage from attacks this turn, gain 2 Bind and 2 Attack Power Up next turn.
   PL: Stosowane tylko u Grzeszników z Umiejętnościami Żądzy\nJeżeli jednostka nie otrzymała w tej turze obrażeń od ataków, zyskuje 2 Pośpiechu i 2 Wzrostu Mocy Obrony na następną turę\nJeżeli jednostka otrzymała w tej turze obrażenia od ataków, zyskuje 2 Spętania i 2 Wzrostu Mocy Ataku na następną turę

1257. [AI · name] 핏빛 갈기
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1034].name
   EN: Blood-red Mane
   PL: Krwistoczerwona Grzywa

1258. [AI · desc] 특정 선택지에서 사용 가능. 사용 시 소멸
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1037].desc
   EN: Used in certain events. Expires on use
   PL: Można użyć w określonych wydarzeniach. Znika po użyciu

1259. [AI · name] N사의 인장
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1037].name
   EN: N Corp. Seal
   PL: Pieczęć Korporacji N

1260. [AI · desc] 해당 의식을 진행한 인격의 분노 속성 스킬 위력 +2
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1038].desc
   EN: For the Identity that undertook the rite: Boost the Power of Wrath skills by 2.
   PL: Moc Umiejętności Grzechu Gniewu Tożsamości, która wykonała rytuał, +2

1261. [AI · name] 순수함의 증표
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1038].name
   EN: Token of Innocence
   PL: Znak Niewinności

1262. [AI · desc] 해당 의식을 진행한 인격의 우울 속성 스킬 위력 +2
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1039].desc
   EN: For the Identity that undertook the rite: Boost the Power of Gloom skills by 2.
   PL: Moc Umiejętności Grzechu Posępności Tożsamości, która wykonała rytuał, +2

1263. [AI · name] 눈물의 증표
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1039].name
   EN: Token of Tears
   PL: Znak Łez

1264. [AI · desc] 이전 턴에 피해를 10 이상 받았으면, 턴 시작 시 체력 5-15 회복
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1040].desc
   EN: At the start of the turn, if the character took 10+ damage last turn, heal 5-15 HP.
   PL: Na początku tury, jeżeli Postać otrzymała w poprzedniej turze co najmniej 10 obrażeń, odzyskuje 5-15 HP

1265. [AI · name] 빛나는 두개골
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1040].name
   EN: Sparkling Skull
   PL: Lśniąca Czaszka

1266. [AI · desc] 턴 시작 시 체력이 25% 미만이 공격 위력 증가 2 얻음
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1041].desc
   EN: At the start of the turn, apply 2 Attack Power Up to allies at 25% or lower health.
   PL: Na początku tury Postacie z HP poniżej 25% zyskują 2 Wzrostu Mocy Ataku

1267. [AI · name] 피 흘리는 손
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1041].name
   EN: Hemorrhagic Hand
   PL: Krwawiąca Dłoń

1268. [AI · desc] 합 승리 시 가하는 피해량 +10%
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1042].desc
   EN: Deal +10% damage in a won clash.
   PL: Zadaje +10% obrażeń przy wygranej Starciu.

1269. [AI · name] 조롱하는 혓바닥
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1042].name
   EN: Sniggering Tongue
   PL: Kpiący Język

1270. [AI · desc] 해당 의식을 진행한 인격의 색욕 속성 스킬 위력 +2
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1043].desc
   EN: For the Identity that undertook the rite: Boost the Power of Lust skills by 2.
   PL: Moc Umiejętności Grzechu Żądzy Tożsamości, która wykonała rytuał, +2

1271. [AI · name] 속죄의 증표
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1043].name
   EN: Token of Atonement
   PL: Znak Zadośćuczynienia

1272. [AI · desc] 모든 아군이 색욕 속성으로 받는 피해량 20% 감소
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1044].desc
   EN: All allies take -20% damage from Lust attacks.
   PL: Wszyscy sojusznicy otrzymują -20% obrażeń od ataków Grzechu Żądzy.

1273. [AI · name] 의식의 자격
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1044].name
   EN: Ritualist’s Right
   PL: Uprawnienie Rytualisty

1274. [AI · desc] 피격 시 아군 1명의 체력이 1 미만이 될 때, 해당 캐릭터가 체력을 최대 체력의 50%만큼 회복함\n(던전 내 1회 발동 후 소멸)
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1046].desc
   EN: If an ally takes a lethal attack, they heal 50% of their max HP.\n(Once per dungeon and expires after activation.)
   PL: Gdy HP 1 sojusznika spadnie poniżej 1, ta Postać odzyskuje HP równe 50% Maks. HP\n(wywoływane raz w lochu, po czym znika)

1275. [AI · name] 초록빛 허물
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1046].name
   EN: Green Skin
   PL: Zielony Zrzut

1276. [AI · desc] 수비 스킬의 위력 +1
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1048].desc
   EN: Defense Skill Power +1
   PL: Moc Umiejętności obronnych +1

1277. [AI · name] 투구
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1048].name
   EN: Topfhelm
   PL: Topfhelm

1278. [AI · desc] 스킬로 진동 부여 시 50% 확률로 1 추가 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1049].desc
   EN: When inflicting Tremor with skill effects, inflict 1 more at a 50% chance.
   PL: Przy nakładaniu Wstrząsu Umiejętnością, 50% szans na nałożenie 1 dodatkowego.

1279. [AI · desc] 스킬로 출혈 부여 시 50% 확률로 1 추가 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1050].desc
   EN: When inflicting Bleed with skill effects, inflict 1 more at a 50% chance.
   PL: Przy nakładaniu Krwawienia Umiejętnością, 50% szans na nałożenie 1 dodatkowego.

1280. [AI · desc] 오만 속성 스킬 사용 시 정신력 -5, 오만 속성 스킬의 가하는 피해량 +5%
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1051].desc
   EN: When using a Pride skill, lose 5 SP, but boost its damage by 5%
   PL: Przy użyciu Umiejętności Grzechu Pychy, traci 5 Poczytalności, a te Umiejętności zadają +5% obrażeń

1281. [AI · name] 못과 망치의 책
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1051].name
   EN: Nagel und Hammer Scriptures
   PL: Pisma Gwóźdź i Młot
