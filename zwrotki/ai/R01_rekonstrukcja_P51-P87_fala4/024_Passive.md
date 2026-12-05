# Zwrotka AI R01 — rekonstrukcja wpisów AI spoza zwrotek P01–P50 (P51–P87, fala 4, poprawki E-015…E-084) ze stanu 3f937e4

Zwrotka AI z wypełnionymi `PL:` (eksport `--tryb ai`). Import wyłącznie przez `tools/import_zwrotki.py --ai` (rejestr `zwrotki/REJESTR.json`).

Rodzina plików: `Passive` · elementów: 333

1. [AI · desc] 턴 종료 시 (최대 체력 - 현재 체력) 3%당 공격 레벨 증가 1 얻음. (최대 5)\n턴 종료 시 [BloodDinner] 300당 다음 턴에 속도 최솟값, 최댓값 +1\n전체 체력의 60% 이하로 감소하지 않음.
   źródło: Passive-a1c971.json :: dataList[id=107901].desc
   EN: Turn End: For every 3% missing HP on self, gain 1 Offense Level Up. (max 5)\nTurn End: Gain +1 Min & Max Speed next turn for every 300 [BloodDinner]\nThis unit's HP cannot be reduced below 60%.
   PL: — opis] Na koniec tury zyskuje 1 Wzrost Poziomu Ataku za każde 3% brakującego HP (maks. 5)\nNa koniec tury zyskuje Minimalną i Maksymalną Szybkość +1 w następnej turze za każde 300 [BloodDinner]\nHP nie może spaść poniżej 60%.

2. [AI · name] 형제들이 부르고 있으며,
   źródło: Passive-a1c971.json :: dataList[id=107901].name
   EN: My Siblings Call to Me
   PL: — nazwa] Wołają Mnie Bracia

3. [AI · desc] 전투 시작 시, [BloodArmor]을 1 얻음\n[BloodArmor]이 1 미만으로 감소하지 않음.\n[BloodArmor]이 10 이상이면, [BloodArmor_2nd]로 전환됨.\n[BloodArmor_2nd]이 20 이상이면, [BloodArmor_3rd]로 전환됨.\n단계에 따라 속도 최솟값, 최댓값 1 증가 (최대 2)\n[BloodArmor]이 소모되어, 부족해지면 이전 단계가 됨
   źródło: Passive-a1c971.json :: dataList[id=107902].desc
   EN: Combat Start: Gain 1 [BloodArmor]\n- [BloodArmor] cannot drop below 1\n- At 10+ [BloodArmor], convert them to [BloodArmor_2nd].\n- At 20+ [BloodArmor_2nd], convert them to [BloodArmor_3rd].\nGain Min & Max Speed based on the Stage of this effect (max 2)\nIf this unit consumes [BloodArmor] and drops below the above thresholds, revert to previous Stages accordingly
   PL: — opis] Na początku walki zyskuje 1 [BloodArmor]\n- [BloodArmor] nie może spaść poniżej 1\n- Przy 10+ [BloodArmor] zamienia się w [BloodArmor_2nd]\n- Przy 20+ [BloodArmor_2nd] zamienia się w [BloodArmor_3rd]\nZyskuje Minimalną i Maksymalną Szybkość zależnie od etapu tego efektu (maks. 2)\nJeżeli zużycie [BloodArmor] sprawi, że spadnie poniżej powyższych progów, wraca do poprzedniego etapu

4. [AI · name] 경혈
   źródło: Passive-a1c971.json :: dataList[id=107902].name
   EN: Hardblood
   PL: Twarda Krew

5. [AI · desc] 턴 종료 시 패닉이면 패닉을 해제하고, [BloodDinner]을 50 소모해서 [Enhancement] 3을 얻음\n- [BloodDinner]을 소모하지 못했으면 [Laceration]을 30 얻고 [Enhancement] 3, [AttackDmgUp] 2를 얻음
   źródło: Passive-a1c971.json :: dataList[id=107903].desc
   EN: Turn End: If Panicked, recover from Panic, and consume 50 [BloodDinner] to gain 3 [Enhancement]\n- If this unit failed to consume [BloodDinner], gain 30 [Laceration], 3 [Enhancement], and 2 [AttackDmgUp]
   PL: — opis] Na koniec tury, jeżeli jest w Panice, wychodzi z Paniki i zużywa 50 [BloodDinner], aby zyskać 3 [Enhancement]\n- Jeżeli nie może zużyć [BloodDinner], otrzymuje 30 [Laceration] oraz zyskuje 3 [Enhancement] i 2 [AttackDmgUp]

6. [AI · name] 피를 원하고 있어
   źródło: Passive-a1c971.json :: dataList[id=107903].name
   EN: They Crave Blood
   PL: — nazwa] Pragną Krwi

7. [AI · desc] 전투 시작 시, [Bloodthirst]을 얻음
   źródło: Passive-a1c971.json :: dataList[id=107904].desc
   EN: Encounter Start: gain [Bloodthirst]
   PL: — opis] Na początku spotkania zyskuje [Bloodthirst]

8. [AI · name] 피갈망
   źródło: Passive-a1c971.json :: dataList[id=107904].name ; dataList[id=138904].name
   EN: Yearning for Blood
   PL: Tęsknota za Krwią

9. [AI · desc] 전투 중 자신의 공격 스킬 종료시 적이 사망했으면, 대상의 최대 체력만큼 [BloodDinner] 증가
   źródło: Passive-a1c971.json :: dataList[id=107905].desc
   EN: If the target is defeated at the end of this unit's Attack Skill, increase [BloodDinner] by the target's max HP
   PL: — opis] Jeżeli na koniec własnej Umiejętności ataku podczas walki wróg ginie, zwiększa [BloodDinner] o Maks. HP celu

10. [AI · name] 더 많은 혈찬을
   źródło: Passive-a1c971.json :: dataList[id=107905].name
   EN: More Bloodfeast
   PL: — nazwa] Więcej Krwawej Uczty

11. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 피해 50% 감소
   źródło: Passive-a1c971.json :: dataList[id=108001].desc
   EN: Unless this unit is Staggered or Part Broken, take -50% damage
   PL: — opis] Jeżeli nie jest Ogłuszona ani nie ma zniszczonej Party, otrzymuje -50% obrażeń

12. [AI · name] 죄악 저항
   źródło: Passive-a1c971.json :: dataList[id=108001].name ; dataList[id=108101].name
   EN: Sin Resistance
   PL: — nazwa] Odporność na Grzechy

13. [AI · desc] 피격 시 대상에게 [Vibration] 횟수 2 증가\n대상에게 [Vibration]이 있으면, 적중 시 모든 적에게 [Vibration] 2 부여.\n공격 종료 시 적이 사망하면, 모든 적 [Vibration] 횟수 4 증가.
   źródło: Passive-a1c971.json :: dataList[id=108002].desc
   EN: When hit, inflict +2 [Vibration] against the Attacker\nIf the target has [Vibration], inflict 2 [Vibration] against all enemies On Hit.\nAttack End: If the target is defeated, inflict +4 [Vibration] against all enemies
   PL: — opis] Przy otrzymaniu trafienia zwiększa Licznik [Vibration] atakującego o 2\nJeżeli cel ma [Vibration], przy trafieniu nakłada 2 [Vibration] na wszystkich wrogów.\nNa koniec ataku, jeżeli cel ginie, zwiększa Licznik [Vibration] wszystkich wrogów o 4.

14. [AI · name] 울려퍼지는 진동
   źródło: Passive-a1c971.json :: dataList[id=108002].name
   EN: Resonating Tremor
   PL: — nazwa] Rezonujące Drgania

15. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 [Sinking] 피해 80% 감소
   źródło: Passive-a1c971.json :: dataList[id=108101].desc
   EN: Unless this unit is Staggered or Part Broken, take 80% less [Sinking] damage
   PL: — opis] Jeżeli nie jest Ogłuszona ani nie ma zniszczonej Party, otrzymuje 80% mniej obrażeń [Sinking]

16. [AI · desc] 턴 시작 시 정신력이 가장 높은 적을 제외한 모든 적에게 [Sinking]을 5 부여\n공격 종료 시 적이 사망하면, 모든 적 정신력 10 감소, 모든 적들에게 [Sinking] 3 부여, [Sinking] 횟수 2 증가
   źródło: Passive-a1c971.json :: dataList[id=108102].desc
   EN: Turn Start: Inflict 5 [Sinking] against all enemies except for the one with the most SP\nAttack End: If the enemy is defeated, all enemies lose 10 SP; then, inflict 3 [Sinking] and +2 [Sinking] Count against all enemies
   PL: — opis] Na początku tury nakłada 5 [Sinking] na wszystkich wrogów z wyjątkiem tego z najwyższą Poczytalnością\nNa koniec ataku, jeżeli wróg ginie, wszyscy wrogowie tracą 10 Poczytalności, a następnie nakłada 3 [Sinking] i zwiększa Licznik [Sinking] o 2 na wszystkich wrogach

17. [AI · name] 전염되는 우울
   źródło: Passive-a1c971.json :: dataList[id=108102].name
   EN: Infectious Gloom
   PL: — nazwa] Zaraźliwa Posępność

18. [AI · desc] 스테이지 시작 시, 모든 적에게 [ObservedPerson] 1을 부여하고 [ObservedPerson]가 적용된 인원 수만큼 [Breath] 위력을 얻고 [Breath] 횟수 증가\n\n턴 시작 시, [ObservedPerson]를 보유하지 않은 대상에게 [ObservedPerson] 1 부여\n\n대상의 [ObservedPerson] 10당 스킬로 부여하는 [Vibration] 위력, [Vibration] 횟수 부여량 +1 (최대 3)
   źródło: Passive-a1c971.json :: dataList[id=108201].desc
   EN: Encounter Start: Apply 1 [ObservedPerson] on all enemies; then, gain [Breath] Potency and Count equal to the number of units with [ObservedPerson]\n\nTurn Start: Apply 1 [ObservedPerson] against targets without [ObservedPerson]\n\nFor every 10 [ObservedPerson] on the target, inflict +1 more [Vibration] Potency and Count with this unit's Skills (max 3)
   PL: — opis] Na początku sceny nakłada 1 [ObservedPerson] na wszystkich wrogów, a następnie zyskuje Moc [Breath] i Licznik [Breath] równy liczbie jednostek z [ObservedPerson]\n\nNa początku tury nakłada 1 [ObservedPerson] na cele bez [ObservedPerson]\n\nZa każde 10 stosów [ObservedPerson] celu nakłada o 1 więcej Mocy [Vibration] i Licznika [Vibration] Umiejętnościami (maks. 3)

19. [AI · name] 관찰
   źródło: Passive-a1c971.json :: dataList[id=108201].name
   EN: Observation
   PL: Obserwacja

20. [AI · desc] 자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 위력 1 추가로 얻음\n\n적의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 횟수 1 추가로 얻음
   źródło: Passive-a1c971.json :: dataList[id=108202].desc ; dataList[id=108209].desc
   EN: Gain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit\n\nGain +1 [Breath] Count every time this unit takes damage from enemies' Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken
   PL: — opis] Zyskuje 1 Mocy [Breath] za każde zadanie obrażeń efektami własnych Umiejętności ataku (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo 1 Moc [Breath] przy każdym trafieniu\n\nZyskuje +1 Licznika [Breath] za każde otrzymanie obrażeń efektami Umiejętności ataku wrogów (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo +1 Licznika [Breath] przy każdym otrzymanym trafieniu

21. [AI · name] 적응
   źródło: Passive-a1c971.json :: dataList[id=108202].name ; dataList[id=108209].name
   EN: Adaptation
   PL: — nazwa] Adaptacja

22. [AI · desc] 턴 시작 시, 잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 15%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passive-a1c971.json :: dataList[id=108203].desc
   EN: Turn Start: Gain Shield equal to 30% of missing HP (Shield HP cannot exceed 15% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 1.5)% Shield HP\n- Shield takes +100% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 1 [DefenseDown] for every instance the Shield has been destroyed (max 5)
   PL: — opis] Na początku tury zyskuje Tarczę równą 30% brakującego HP (Tarcza nie może przekroczyć 15% Maks. HP)\n- W stanie [Combustion] wartość Tarczy gwałtownie maleje o ([Licznik Combustion] x 1.5)%\n- Tarcza otrzymuje +100% obrażeń z efektów [Burst]\n\nNa koniec tury, jeżeli Tarcza zyskana tym efektem została zniszczona, przez resztę walki zyskuje 1 [DefenseDown] na początku tury za każde zniszczenie (maks. 5)

23. [AI · name] 방어기제
   źródło: Passive-a1c971.json :: dataList[id=108203].name ; dataList[id=108210].name
   EN: Defense Mechanism
   PL: — nazwa] Mechanizm Obrony

24. [AI · desc] 턴 종료 시, 자신보다 정신력이 높은 대상의 정신력을 10만큼 빼앗음 (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음\n(호엔하임이 패닉 상태에서는 발동하지 않음)
   źródło: Passive-a1c971.json :: dataList[id=108204].desc
   EN: Turn End: Siphon 10 SP from targets with higher SP than this unit (max 3 targets in descending order of SP; does not apply cumulatively on the same target)\n(Does not activate if Hohenheim is Panicked)
   PL: — opis] Na koniec tury wysysa 10 Poczytalności z celów z wyższą Poczytalnością niż własna (maks. 3 cele, w malejącej kolejności Poczytalności, bez kumulowania na tym samym celu)\n(nie uruchamia się, gdy Hohenheim jest w Panice)

25. [AI · name] 확증편향
   źródło: Passive-a1c971.json :: dataList[id=108204].name
   EN: Confirmation Bias
   PL: — nazwa] Efekt Potwierdzenia

26. [AI · desc] 세 번째 턴이 되면 패턴이 변경되어 강력한 스킬을 사용할 준비를 시작함.\n이후에는 턴 종료 시 [Breath] 횟수가 30 이상이 되었을 때, 위 효과가 발동\n\n강력한 스킬 준비 단계 동안 체력 피해를 입지 않았으면, 해당 스킬의 파괴력이 크게 증가함 (보호막 피해는 적용되지 않음)
   źródło: Passive-a1c971.json :: dataList[id=108205].desc
   EN: On Turn 3: Gains a new pattern and prepares to use a powerful Skill.\nAfter Turn 3 is over: The above effect activates when this unit has 30+ [Breath] Count at Turn End\n\nIf this unit did not take any HP damage during the preparation period before using the powerful Skill, greatly enhance the Skill (does not count damages taken by Shield HP)
   PL: — opis] W trzeciej turze zmienia wzorzec i zaczyna przygotowywać potężną Umiejętność.\nPotem, na koniec tury, powyższy efekt uruchamia się przy 30+ Licznika [Breath]\n\nJeżeli podczas przygotowania potężnej Umiejętności nie otrzymała obrażeń HP, moc niszcząca tej Umiejętności gwałtownie rośnie (obrażenia Tarczy się nie liczą)

27. [AI · name] 가설 정립
   źródło: Passive-a1c971.json :: dataList[id=108205].name
   EN: Establish Hypothesis
   PL: — nazwa] Stawianie Hipotezy

28. [AI · desc] 선택지에 의하여 약화된 경우, 「적응」 패시브가 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n적의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passive-a1c971.json :: dataList[id=108206].desc
   EN: When weakened due to a Choice Event, this Passive replaces 「Adaptation」\n\nGain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit; however, reduce the target's [ObservedPerson] by 3\n\nGain +1 [Breath] Count every time this unit takes damage from enemies' Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken; however, reduce the target's [ObservedPerson] by 3\n\nCritical Hit damage does not increase or decrease
   PL: — opis] Po osłabieniu przez Wydarzenie Wyboru ta pasywka zastępuje „Adaptację”\n\nZyskuje 1 Mocy [Breath] za każde zadanie obrażeń efektami własnych Umiejętności ataku (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo 1 Moc [Breath] przy każdym trafieniu, ale w zamian obniża stosy [ObservedPerson] celu o 3\n\nZyskuje +1 Licznika [Breath] za każde otrzymanie obrażeń efektami Umiejętności ataku wrogów (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo +1 Licznika [Breath] przy każdym otrzymanym trafieniu, ale w zamian obniża stosy [ObservedPerson] celu o 3\n\nObrażenia krytyczne nie ulegają zmianom

29. [AI · name] 부적응
   źródło: Passive-a1c971.json :: dataList[id=108206].name ; dataList[id=108211].name
   EN: Maladaptation
   PL: — nazwa] Maladaptacja

30. [AI · desc] 선택지에 의하여 약화된 경우, 「방어기제」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, 잃은 체력의 15%만큼 보호막을 얻음 (최대 체력의 5%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 2)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 150% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 2 얻음 (최대 10)
   źródło: Passive-a1c971.json :: dataList[id=108207].desc
   EN: When weakened due to a Choice Event, this Passive replaces 「Defense Mechanism」\n\nTurn Start: Gain Shield equal to 15% of missing HP (Shield HP cannot exceed 5% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 2)% Shield HP\n- Shield takes +150% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 2 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 10)
   PL: — opis] Po osłabieniu przez Wydarzenie Wyboru ta pasywka zastępuje „Mechanizm Obrony”\n\nNa początku tury zyskuje Tarczę równą 15% brakującego HP (Tarcza nie może przekroczyć 5% Maks. HP)\n- W stanie [Combustion] wartość Tarczy gwałtownie maleje o ([Licznik Combustion] x 2)%\n- Tarcza otrzymuje +150% obrażeń z efektów [Burst]\n\nNa koniec tury, jeżeli Tarcza zyskana tym efektem została zniszczona, przez resztę walki zyskuje 2 [DefenseDown] na początku tury za każde zniszczenie (maks. 10)

31. [AI · name] 엉성한 방어기제
   źródło: Passive-a1c971.json :: dataList[id=108207].name
   EN: Inadequate Defense Mechanism
   PL: — nazwa] Nieadekwatny Mechanizm Obrony

32. [AI · desc] 선택지에 의하여 약화된 경우, 「확증편향」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, 자신의 정신력이 15만큼 감소\n턴 종료 시, 자신보다 정신력이 높은 대상의 정신력을 5만큼 빼앗음 (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음)\n(호엔하임이 패닉 상태에서는 발동하지 않음)
   źródło: Passive-a1c971.json :: dataList[id=108208].desc
   EN: When weakened due to a Choice Event, this Passive replaces 「Confirmation Bias」\n\nTurn Start: Lose 15 SP\nTurn End: Siphon 5 SP from targets with higher SP than this unit (max 3 targets; in descending order of SP; cannot stack on the same target)\n(Does not activate if Hohenheim is Panicked)
   PL: — opis] Po osłabieniu przez Wydarzenie Wyboru ta pasywka zastępuje „Efekt Potwierdzenia”\n\nNa początku tury traci 15 Poczytalności\nNa koniec tury wysysa 5 Poczytalności z celów z wyższą Poczytalnością niż własna (maks. 3 cele, w malejącej kolejności Poczytalności, bez kumulowania na tym samym celu)\n(nie uruchamia się, gdy Hohenheim jest w Panice)

33. [AI · name] 자기 의심
   źródło: Passive-a1c971.json :: dataList[id=108208].name
   EN: Self-doubt
   PL: — nazwa] Samowątpienie

34. [AI · desc] 턴 시작 시, 잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 15%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passive-a1c971.json :: dataList[id=108210].desc
   EN: Turn Start: Gain Shield equal to 30% of missing HP (Shield HP cannot exceed 15% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 1.5)% Shield HP\n- Shield takes +100% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 1 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 5)
   PL: — opis] Na początku tury zyskuje Tarczę równą 30% brakującego HP (Tarcza nie może przekroczyć 15% Maks. HP)\n- W stanie [Combustion] wartość Tarczy gwałtownie maleje o ([Licznik Combustion] x 1.5)%\n- Tarcza otrzymuje +100% obrażeń z efektów [Burst]\n\nNa koniec tury, jeżeli Tarcza zyskana tym efektem została zniszczona, przez resztę walki zyskuje 1 [DefenseDown] na początku tury za każde zniszczenie (maks. 5)

35. [AI · desc] 선택지에 의하여 적응 패시브가 약화되어 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n적의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passive-a1c971.json :: dataList[id=108211].desc
   EN: When weakened due to a Choice Event, this Passive replaces 「Adaptation」\n\nGain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit; however, reduce the target's [ObservedPerson] by 3\n\nGain +1 [Breath] Count every time this unit takes damage from enemies' Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken; however, reduce the target's [ObservedPerson] by 3\n\nCritical Hit damage does not increase or decrease
   PL: — opis] Po osłabieniu przez Wydarzenie Wyboru ta pasywka zastępuje „Adaptację”\n\nZyskuje 1 Mocy [Breath] za każde zadanie obrażeń efektami własnych Umiejętności ataku (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo 1 Moc [Breath] przy każdym trafieniu, ale w zamian obniża stosy [ObservedPerson] celu o 3\n\nZyskuje +1 Licznika [Breath] za każde otrzymanie obrażeń efektami Umiejętności ataku wrogów (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo +1 Licznika [Breath] przy każdym otrzymanym trafieniu, ale w zamian obniża stosy [ObservedPerson] celu o 3\n\nObrażenia krytyczne nie ulegają zmianom

36. [AI · desc] 전투 시작 시, [BloodthirstHard]을 얻음\n\n<color=#ff6000><mark=#ff000040><b><u>스테이지 시작 시, 모든 수감자에게 [Laceration] 3 부여, [Laceration] 횟수 3 증가\n- 대기 해제된 수감자의 경우, 등장 턴에 효과 적용\n턴 시작 시, [Laceration]이 없는 수감자의 [Laceration] 횟수 3 증가</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>전투 시작 시 자신의 정신력이\n- 0 이상이면, 이번 턴 동안 [Laceration] 위력과 횟수 부여량 +2\n- 0 미만이면, 이번 턴 동안 모든 스킬의 코인이 [SuperCoin]으로 변경되고 피해량 +50%</u></b></mark></color>
   źródło: Passive-a1c971.json :: dataList[id=138904].desc
   EN: Encounter Start: Gain [BloodthirstHard]\n\n<color=#ff6000><mark=#ff000040><b><u>Encounter Start: Inflict 3 [Laceration] and +3 [Laceration] Count on all Sinners\n- For Sinners who Substitute in, this effect triggers in the turn said Sinners enter the battlefield\nTurn Start: Inflict +3 [Laceration] Count on Sinners without [Laceration]</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>Combat Start:\n- At 0+ SP, this unit inflicts an additional 2 [Laceration] Potency and Count\n- At less than 0 SP, converts Coins of all Skills into [SuperCoin]s and deal +50% damage</u></b></mark></color>
   PL: — opis] Na początku spotkania zyskuje [BloodthirstHard]\n\n<color=#ff6000><mark=#ff000040><b><u>Na początku sceny nakłada 3 [Laceration] i zwiększa Licznik [Laceration] o 3 na wszystkich Grzesznikach\n- Grzesznicy, którzy Weszli z rezerwy, otrzymują ten efekt w turze, w której wchodzą na pole bitwy\nNa początku tury zwiększa Licznik [Laceration] o 3 Grzesznikom bez [Laceration]</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>Na początku walki przy Poczytalności\n- 0 lub wyższej nakłada o 2 więcej Mocy i Licznika [Laceration] w tej turze\n- poniżej 0 w tej turze wszystkie monety Umiejętności stają się [SuperCoin]ami i zadaje +50% obrażeń</u></b></mark></color>

37. [AI · desc] 공격 적중 시, 자신의 체력 5 회복. 50% 확률로 [Laceration]을 1 부여
   źródło: Passive-a1c971.json :: dataList[id=9018101].desc
   EN: On Hit, heal 5 HP. 50% chance to inflict 1 [Laceration]
   PL: — opis] Przy trafieniu odzyskuje 5 HP. Z 50% szansą nakłada 1 [Laceration]

38. [AI · name] 이빨
   źródło: Passive-a1c971.json :: dataList[id=9018101].name
   EN: Teeth
   PL: — nazwa] Zęby

39. [AI · desc] 전투 시작 시 두명 이상의 타겟이 되었다면, [Protection] 1, [ParryingResultUp] 1. [PlusCoinValueUp] 1 얻음
   źródło: Passive-a1c971.json :: dataList[id=9018102].desc
   EN: Combat Start: if this unit is targeted by 2+ units, gain 1 [Protection], 1 [ParryingResultUp], and 1 [PlusCoinValueUp]
   PL: — opis] Na początku walki, jeżeli jest celem 2+ jednostek, zyskuje 1 [Protection], 1 [ParryingResultUp] i 1 [PlusCoinValueUp]

40. [AI · name] 초롱
   źródło: Passive-a1c971.json :: dataList[id=9018102].name
   EN: Lantern
   PL: — nazwa] Lampa

41. [AI · desc] 공격 종료시 대상을 흐트러짐 상태로 만들거나 처치했다면, 스테이지 시작시 최대 체력의 20%만큼 최대 체력 증가[TabExplain] (최대 100% 증가)
   źródło: Passive-a1c971.json :: dataList[id=9018103].desc
   EN: Attack End: If the target is either Staggered or defeated, raise this unit's max HP by 20% of the max HP at Encounter Start (max +100%)
   PL: — opis] Na koniec ataku, jeżeli Ogłuszyła cel albo go pokonała, na początku sceny zwiększa Maks. HP o 20% Maks. HP[TabExplain] (maks. +100%)

42. [AI · name] 검열된 용기
   źródło: Passive-a1c971.json :: dataList[id=9018103].name
   EN: Censored Courage
   PL: — nazwa] Ocenzurowana Odwaga

43. [AI · desc] 턴 종료시 자신의 공격 스킬을 적중 시키지 못했다면, 다음 턴에 속도 최솟값, 최댓값 1 증가, [AttackDmgUp] 3 얻음
   źródło: Passive-a1c971.json :: dataList[id=9018104].desc
   EN: Turn End: If this unit failed to hit with its Attack Skills, raise Min & Max Speed values by 1 and gain 3 [AttackDmgUp] next turn
   PL: — opis] Na koniec tury, jeżeli nie trafiła żadną własną Umiejętnością ataku, zyskuje w następnej turze Minimalną i Maksymalną Szybkość +1 oraz 3 [AttackDmgUp]

44. [AI · name] 검열된 정의
   źródło: Passive-a1c971.json :: dataList[id=9018104].name
   EN: Censored Justice
   PL: — nazwa] Ocenzurowana Sprawiedliwość

45. [AI · desc] 전투 시작 시, 자신을 타겟한 인격 수당 [Vulnerable] 1 얻음 (최대 5)\n전투 시작 시, 모든 적이 자신을 공격한다면, 공격 가중치 +1\n- 적 수만큼 공격 레벨 증가 1, 체력을 회복할 때, 5 추가로 회복
   źródło: Passive-a1c971.json :: dataList[id=9018105].desc
   EN: Combat Start: Gain 1 [Vulnerable] for every Identity that targeted this unit (max 5)\nCombat Start: If all enemies attack this unit, Atk Weight +1\n- Gain Offense Level equal to the number of enemies; when this unit heals, heal 5 additional HP
   PL: — opis] Na początku walki zyskuje 1 [Vulnerable] za każdą Tożsamość, która ją wskazała jako cel (maks. 5)\nNa początku walki, jeżeli wszyscy wrogowie ją atakują, Waga ataku +1\n- Zyskuje Poziom Ataku równy liczbie wrogów; przy odzyskiwaniu HP odzyskuje dodatkowo 5 HP

46. [AI · name] 어딘가 다른 초롱
   źródło: Passive-a1c971.json :: dataList[id=9018105].name
   EN: Oddly Uncanny Lantern
   PL: — nazwa] Dziwnie Niepokojąca Lampa

47. [AI · desc] 공격 적중 시 체력과 정신 피해를 같이 입힘
   źródło: Passive-a1c971.json :: dataList[id=9018106].desc
   EN: On Hit, inflict both HP and SP damage
   PL: — opis] Przy trafieniu zadaje jednocześnie obrażenia HP i Poczytalności

48. [AI · name] BLACK 속성 무기
   źródło: Passive-a1c971.json :: dataList[id=9018106].name
   EN: BLACK Type Weapon
   PL: — nazwa] Broń Typu BLACK

49. [AI · desc] 턴 시작 시, 정신력이 0 미만이면 5 ~ 20만큼 회복함
   źródło: Passive-a1c971.json :: dataList[id=9018201].desc
   EN: Turn Start: at less than 0 SP, heal 5~20 SP
   PL: — opis] Na początku tury, przy Poczytalności poniżej 0, odzyskuje 5~20 Poczytalności

50. [AI · name] 검열된 지혜
   źródło: Passive-a1c971.json :: dataList[id=9018201].name
   EN: Censored Wisdom
   PL: — nazwa] Ocenzurowana Mądrość

51. [AI · desc] 피격 시 다음 턴에 [ParryingResultUp] 1, [Agility] 1 얻음 (최대 2)
   źródło: Passive-a1c971.json :: dataList[id=9018202].desc
   EN: When hit, gain 1 [ParryingResultUp] and 1 [Agility] next turn (max 2)
   PL: — opis] Przy otrzymaniu trafienia zyskuje w następnej turze 1 [ParryingResultUp] i 1 [Agility] (maks. 2)

52. [AI · name] 검열된 절제
   źródło: Passive-a1c971.json :: dataList[id=9018202].name
   EN: Censored Temperance
   PL: — nazwa] Ocenzurowana Umiarkowanieść

53. [AI · desc] 공격 스킬로 적 처치 시, 모든 적에게 정신력 10 피해.
   źródło: Passive-walpu2.json :: dataList[id=814702].desc
   EN: When this unit defeats an enemy with an Attack Skill, deal 10 SP damage to all enemies.
   PL: — opis] Przy pokonaniu wroga Umiejętnością ataku zadaje 10 obrażeń Poczytalności wszystkim wrogom.

54. [AI · name] 의문
   źródło: Passive-walpu2.json :: dataList[id=814702].name
   EN: Doubt
   PL: Wątpliwość

55. [AI · desc] 공격 스킬로 적을 흐트러짐 혹은 처치 시, 자신의 체력 50 회복 (본체, 부위 둘 다 회복)
   źródło: Passive-walpu2.json :: dataList[id=814801].desc
   EN: When Staggering or Defeating an enemy with an Attack Skill, this unit heals 50 HP (Both Core and Part)
   PL: — opis] Przy Ogłuszeniu albo pokonaniu wroga Umiejętnością ataku odzyskuje 50 HP (odzyskuje Rdzeń i Party)

56. [AI · name] 생명
   źródło: Passive-walpu2.json :: dataList[id=814801].name
   EN: Life
   PL: — nazwa] Życie

57. [AI · desc] 전투 중 아군이 죽었다면, 다음 턴에 속박 1, 공격 위력 증가 1, 피해량 증가 3을 얻음.
   źródło: Passive-walpu2.json :: dataList[id=814901].desc
   EN: If an ally is defeated in Combat, gain 1 Bind, 1 Attack Power Up, and 3 Damage Up next turn.
   PL: — opis] Jeżeli sojusznik ginie w walce, zyskuje w następnej turze 1 Spętanie, 1 Wzrost Mocy Ataku i 3 Wzrost Obrażeń.

58. [AI · name] 고통
   źródło: Passive-walpu2.json :: dataList[id=814901].name
   EN: Pain
   PL: Ból

59. [AI · desc] 이 캐릭터가 사망하면 모든 적에게 다음 턴에 피해량 증가 5를 부여. 이 효과는 중첩되지 않는다.
   źródło: Passive-walpu2.json :: dataList[id=814902].desc
   EN: If this unit dies, apply 5 Damage Up next turn to all enemies. This effect does not stack.
   PL: — opis] Jeżeli ta jednostka ginie, nakłada 5 Wzrost Obrażeń na wszystkich wrogów w nast. turze. Efekt się nie kumuluje.

60. [AI · name] 약점
   źródło: Passive-walpu2.json :: dataList[id=814902].name
   EN: Weakness
   PL: Słaba

61. [AI · desc] 녹빛여명 - 의문 - δ를 제외한 아군이 없다면, 의문과 생명의 효과가 2배로 적용됨.
   źródło: Passive-walpu2.json :: dataList[id=815001].desc
   EN: If there are no other allies than Dawn of Green - Doubt - δ, double the effects of 'Doubt' and 'Life'.
   PL: — opis] Jeżeli nie ma innych sojuszników poza Zielonym Świtem - Wątpliwość - δ, efekty Wątpliwości i Życia działają 2 razy mocniej.

62. [AI · name] 무책임
   źródło: Passive-walpu2.json :: dataList[id=815001].name
   EN: Irresponsible
   PL: — nazwa] Nieodpowiedzialność

63. [AI · desc] 이 캐릭터가 살아있으면 턴 종료 시 적이 생성되지 않는다.
   źródło: Passive-walpu2.json :: dataList[id=815002].desc
   EN: If this unit is alive, no enemies are generated at Turn End.
   PL: — opis] Jeżeli ta jednostka żyje, na koniec tury nie generują się żadni wrogowie.

64. [AI · name] 시작
   źródło: Passive-walpu2.json :: dataList[id=815002].name
   EN: Beginning
   PL: Start

65. [AI · desc] 피격 시 다음 턴에 속박 3을 얻고, 대상을 약점, 취약인 속성으로 공격 시 피해량 +20%\n(턴 당 1회 발동)
   źródło: Passive_Ego.json :: dataList[id=2010111].desc
   EN: When hit: Next turn, gain 3 [Binding] and deal +20% damage when attacking with an Attack Type or Affinity the target is Weak or Fatal against (once per turn)
   PL: Po otrzymaniu obrażeń następna tura zyskuje 3 Spętania; zadaje +20% obrażeń, atakując Typem ataku lub Grzechem, na który odporność celu to Zabójcza lub Słaba\n(wywołuje 1 raz na turę)

66. [AI · name] 침묵
   źródło: Passive_Ego.json :: dataList[id=2010111].name
   EN: Silence
   PL: Cisza

67. [AI · desc] 합 승리 시 대상에게 (분노 완전 공명 수/2)만큼 화상 부여 (스킬당 1회)
   źródło: Passive_Ego.json :: dataList[id=2010211].desc
   EN: On Clash Win, inflict (Wrath A-Reson. / 2) [Combustion] (once per Skill)
   PL: Po wygranym Starciu nakłada na cel (Rezonans Absolutny Gniewu/2) Podpalenia (1 raz na Umiejętność)

68. [AI · name] 불티
   źródło: Passive_Ego.json :: dataList[id=2010211].name ; dataList[id=2010212].name
   EN: Ember
   PL: Iskra

69. [AI · desc] <style="highlight">분노 속성 또는 [Combustion] 위력, 횟수를 부여하는 스킬 사용 시 모든 공격 대상의 [Combustion]의 합이 6 이상이면, 합 위력 +1</style>\n\n합 승리 시 <style="highlight">메인 타겟</style>에게 (분노 <style="highlight">공명 수 x 2</style>)만큼 [Combustion] 부여 (스킬당 <style="highlight">최대 8</style>)
   źródło: Passive_Ego.json :: dataList[id=2010212].desc
   EN: <style="highlight">On Use of a Wrath Skill or a Skill that inflicts [Combustion] Potency or Count: At 6+ total sum of [Combustion] on all targets, Clash Power +1</style>\n\nOn Clash Win, inflict (Wrath <style="highlight">Reson. x 2</style>) [Combustion] <style="highlight">on the main target</style> (<style="highlight">max 8</style> per Skill)
   PL: <style="highlight">Przy użyciu Umiejętności Gniewu lub nakładającej Siłę, Licznik [Combustion]: przy sumie [Combustion] wszystkich celów ataku 6+ +1 do Mocy Starcia</style>\n\nPo wygranym Starciu nakłada <style="highlight">na cel główny</style> (Rezonans Gniewu <style="highlight">x 2</style>) [Combustion] (na Umiejętność <style="highlight">maks. 8</style>)

70. [AI · summary] 합 위력이 증가함\n조건 만족 시 [Combustion] 부여
   źródło: Passive_Ego.json :: dataList[id=2010212].summary
   EN: Gain Clash Power\nWhen conditions are met, inflict [Combustion]
   PL: Zyskuje Moc Starcia\nNakłada [Combustion] przy spełnionych warunkach

71. [AI · desc] 매 턴마다 타격 보호, 나태 보호 3을 얻음
   źródło: Passive_Ego.json :: dataList[id=2010311].desc
   EN: Gain 3 [HitTakeDamageDown] and [AmberTakeDamageDown] every turn
   PL: Co turę zyskuje 3 Ochrony przed Obuchem i Ochrony przed Lenistwem

72. [AI · name] 돌하르방
   źródło: Passive_Ego.json :: dataList[id=2010311].name
   EN: Dol Hareubang
   PL: Dol Hareubang

73. [AI · desc] 턴 시작 시 이전 턴에 피해를 받지 않았으면, 자신의 충전 횟수 4 증가\n자신보다 속도가 느린 적에게 공격 적중 시 대상의 파열 횟수 1 증가 (턴 당 최대 3회)
   źródło: Passive_Ego.json :: dataList[id=2010411].desc
   EN: Turn Start: If this unit took no damage last turn, gain +4 [Charge] Count.\nOn Hit against an enemy that has a slower Speed, inflict +1 [Burst] Count (3 times per turn).
   PL: Na początku tury: jeżeli w poprzedniej turze nie otrzymano obrażeń, +4 do własnych Liczników Ładowania.\nPrzy trafieniu atakiem we wroga o wolniejszej Prędkości +1 do Licznika Rozdarcia celu (maks. 3 razy na turę).

74. [AI · name] 헤메이는 자
   źródło: Passive_Ego.json :: dataList[id=2010411].name
   EN: Rambling Man
   PL: Zabłąkany

75. [AI · desc] 턴 시작 시 모든 아군의 정신력 3 회복
   źródło: Passive_Ego.json :: dataList[id=2010511].desc
   EN: Turn Start: All allies heal 3 SP
   PL: Na początku tury wszyscy sojusznicy odzyskują 3 SP

76. [AI · name] 비 갠 뒤 햇살
   źródło: Passive_Ego.json :: dataList[id=2010511].name
   EN: Ray of Sun After Rain
   PL: Promień Słońca po Deszczu

77. [AI · desc] 대상의 [Sinking] 위력이 6 이상이면, 합 위력 +1\n대상의 [Sinking] 횟수가 4 이상이면, 합 위력 +1
   źródło: Passive_Ego.json :: dataList[id=2010611].desc
   EN: If the target has 6+ [Sinking] Potency, Clash Power +1\nIf the target has 4+ [Sinking] Count, Clash Power +1
   PL: Jeżeli cel ma 6+ Siły [Sinking], +1 do Mocy Starcia\nJeżeli cel ma 4+ Licznika [Sinking], +1 do Mocy Starcia

78. [AI · name] 조각난 어제
   źródło: Passive_Ego.json :: dataList[id=2010611].name
   EN: Fractured Yesterday
   PL: Pęknięte Wczoraj

79. [AI · desc] 공격 종료 시 대상이 사망했으면 [Breath] 횟수 2 증가 (턴 당 최대 2회)
   źródło: Passive_Ego.json :: dataList[id=2010711].desc
   EN: Attack End: If the target is killed, gain +2 [Breath] Count (2 times per turn)
   PL: Koniec Ataku: jeżeli cel zginął, zyskuje +2 Licznika [Breath] (maks. 2 razy na turę)

80. [AI · name] 다음
   źródło: Passive_Ego.json :: dataList[id=2010711].name
   EN: Next
   PL: Dalej

81. [AI · desc] 대상이 [ThreeMirrorpartYiSang]를 보유 중이면, 자신의 기본 공격 스킬로 부여하는 [Combustion] 위력, [Sinking] 위력 부여량 +1 (턴당 최대 8 추가 부여)\n[Combustion] 피해로 사망한 적 1명당 다음 턴에 무작위 물리 속성의 <noparse>피해량 증가</noparse> 1 얻음 (턴당 최대 3, 획득 시마다 무작위로 획득)
   źródło: Passive_Ego.json :: dataList[id=2010811].desc
   EN: If target has [ThreeMirrorpartYiSang], inflict +1 more [Combustion] Potency and [Sinking] Potency with this unit's Base Attack Skills (up to a total of 8 additional Potency per turn)\nFor every enemy killed due to [Combustion] damage, gain a "DMG Up" next turn for a random Attack Type (3 per turn; randomized for each instance)
   PL: Jeżeli cel posiada [ThreeMirrorpartYiSang], Umiejętności Podstawowego Ataku tej jednostki nakładają +1 więcej Siły [Combustion] i Siły [Sinking] (do maks. 8 dodatkowej Siły na turę)\nZa każdego wroga zmarłego od obrażeń [Combustion] następnej tury zyskuje 1 <noparse>Wzrost Obrażeń</noparse> losowego Typu ataku (maks. 3 na turę; za każdym razem losowo)

82. [AI · name] 하늘 엮기
   źródło: Passive_Ego.json :: dataList[id=2010811].name
   EN: Skyweaving
   PL: Tkanie Nieba

83. [AI · summary] [ThreeMirrorpartYiSang]를 보유 중인 적에게 [Combustion], [Sinking] 위력 부여량 증가\n[Combustion] 피해로 사망한 적 당 무작위 물리 속성 <noparse>피해량 증가</noparse> 획득
   źródło: Passive_Ego.json :: dataList[id=2010811].summary
   EN: Inflicts more [Combustion] and [Sinking] Potency to enemies with [ThreeMirrorpartYiSang]\nFor every enemy killed by [Combustion] damage, gain DMG Up for a random Attack Type
   PL: Nakłada więcej Siły [Combustion] i Siły [Sinking] na wrogów posiadających [ThreeMirrorpartYiSang]\nZa każdego wroga zabitego obrażeniami [Combustion] zyskuje <noparse>Wzrost Obrażeń</noparse> losowego Typu ataku

84. [AI · desc] 대상이 [SinkingWhite]를 보유하고 있으면, 합 위력 +1\n\n[Sinking]과 모든 [SinkingWhite]의 합이 15 이상인 대상에게 공격 적중시, [SinkingWhite](산나비) 1, [SinkingWhite](죽은나비) 1 부여 (턴당 1회. 집중 전투인 경우, 부위로 판정)\n\n[AlwaysUseEGOPassive2010911]\n\n기본 스킬의 공격 적중 시 대상에게 [Vibration] 2 부여 (스킬당 1회)\n\n이 인격은 [Vibration], [Sinking]을 부여하는 인격으로 취급됨\n- 이 효과로 인해서 기본 스킬이 [Vibration], [Sinking]을 부여하는 스킬로 취급됨\n\n[WhenUseEGOPassive2010911]\n\n자신의 [BulletLament](위력 + 횟수) 최댓값 +10\n[ReloadLament] 후, 정신력을 10 회복하고 자신의 모든 스킬 슬롯에서 '이상으로 장례는 이상이오'를 제외한 등급이 가장 낮은 기본 공격 스킬 1개를 [Discard] (턴당 2회)\n수비 스킬을 장착한 턴 종료시, 정신력을 10 회복\n턴 종료시 흐트러짐 상태면, 흐트러짐을 해제하고, [ReloadLament] (전투당 1회. 강제 흐트러짐 제외)
   źródło: Passive_Ego.json :: dataList[id=2010911].desc
   EN: If target has [SinkingWhite], Clash Power +1\n\nOn Hit against targets that have 15+ ([Sinking] + both [SinkingWhite]), inflict 1 [SinkingWhite](The Living) and 1 [SinkingWhite](The Departed) (once per turn; for Focused Encounters, the Part)\n\n[AlwaysUseEGOPassive2010911]\n\nOn Hit, Base Skills inflict 2 [Vibration] on target (once per Skill)\n\nThis Identity counts as an "Identity that inflicts [Vibration] and [Sinking]"\n- This Identity's Base Skills count as "Skills that inflict [Vibration] and [Sinking]"\n\n\n[WhenUseEGOPassive2010911]\n\nMaximum cap +10 for the sum of [BulletLament] Potency and Count\nAfter [ReloadLament]ing, heal 10 SP and [Discard] 1 Base Attack Skill of the lowest rank in all of this unit's Skill Slots (except "Goodbye Now, a Sorrow in You") (2 times per turn)\nTurn End: If this unit had a Defense Skill equipped this turn, heal 10 SP\nTurn End: When Staggered, recover from Stagger, then [ReloadLament] (once per Encounter; excluding forced Staggers)
   PL: Jeżeli cel posiada [SinkingWhite], +1 do Mocy Starcia\n\nPrzy trafieniu atakiem celu, którego suma [Sinking] i wszystkich [SinkingWhite] wynosi 15+, nakłada 1 [SinkingWhite](Żyjącego) i 1 [SinkingWhite](Zmarłego) (1 raz na turę; w walkach skupionych liczone per Część)\n\n[AlwaysUseEGOPassive2010911]\n\nPrzy trafieniu Umiejętności Podstawowe nakładają na cel 2 [Vibration] (1 raz na Umiejętność)\n\nTa Tożsamość liczy się jako „Tożsamość nakładająca [Vibration] i [Sinking]”\n- przez ten efekt Umiejętności Podstawowe tej Tożsamości liczą się jako „Umiejętności nakładające [Vibration] i [Sinking]”\n\n[WhenUseEGOPassive2010911]\n\nMaksymalny limit sumy Siły i Licznika własnych [BulletLament] +10\nPo [ReloadLament] odzyskuje 10 SP i odrzuca przez [Discard] 1 Umiejętność Podstawowego Ataku najniższej rangi ze wszystkich Slotów Umiejętności tej jednostki (z wyjątkiem „Goodbye Now, a Sorrow in You”) (2 razy na turę)\nNa koniec tury: jeżeli jednostka miała w tej turze wyposażoną Umiejętność Obrony, odzyskuje 10 SP\nNa koniec tury: jeżeli jednostka jest Oszołomiona, usuwa Oszołomienie, po czym wykonuje [ReloadLament] (1 raz na walkę; nie licząc wymuszonych Oszołomień)

85. [AI · name] 날개축처어진나비는입김에어리는가난한이슬을먹는다
   źródło: Passive_Ego.json :: dataList[id=2010911].name
   EN: TheWilt-wingedButterflyFeedsUpon\nThePauperDewInMistedBreath
   PL: MotylZeZwiędłymiSkrzydłamiPożera\nUbogąRosęWMgliścieOddechu

86. [AI · summary] 합 위력 증가, [SinkingWhite] 부여
   źródło: Passive_Ego.json :: dataList[id=2010911].summary
   EN: Gain Clash Power and inflict [SinkingWhite]
   PL: Zyskuje Moc Starcia i nakłada [SinkingWhite]

87. [AI · desc] 자신의 공격 중 적이 흐트러짐 상태가 되었으면, 정신력이 가장 낮은 아군 1명의 다음 턴 정신력 회복 효율 +2 (턴 당 최대 3회)
   źródło: Passive_Ego.json :: dataList[id=2020111].desc
   EN: If the enemy is Staggered during this unit's attack, apply +2 [MentalSystemResultIncrease_Typo] next turn on the ally that has the least SP (3 times per turn)
   PL: Jeżeli wróg zostaje Oszołomiony podczas ataku tej jednostki, nakłada +2 [MentalSystemResultIncrease_Typo] następnej tury na sojusznika z najniższym SP (maks. 3 razy na turę)

88. [AI · name] 권태
   źródło: Passive_Ego.json :: dataList[id=2020111].name
   EN: Ennui
   PL: Ennui

89. [AI · desc] 턴 시작 시 자신을 포함하여 체력이 가장 낮은 아군 1명에게 보호 2 부여
   źródło: Passive_Ego.json :: dataList[id=2020211].desc
   EN: Turn Start: Apply 2 [Protection] to the ally that has the least HP (including this unit)
   PL: Na początku tury nakłada 2 [Protection] na sojusznika z najniższym HP (wliczając tę jednostkę)

90. [AI · name] 감싸는 액체
   źródło: Passive_Ego.json :: dataList[id=2020211].name
   EN: Liquid Veil
   PL: Płynna Zasłona

91. [AI · desc] 자신에게 부여된 부정적 효과 1개당 피해량 +10% (최대 50%)
   źródło: Passive_Ego.json :: dataList[id=2020311].desc
   EN: Deal +10% damage for every type of negative effect on this unit (max 50%)
   PL: zadaje +10% obrażeń za każdy rodzaj negatywnego efektu na tej jednostce (maks. 50%)

92. [AI · name] 아파!
   źródło: Passive_Ego.json :: dataList[id=2020311].name
   EN: It Hurts!
   PL: Boli!

93. [AI · desc] 자신에게 [Charge]이 있을 때 충전 횟수 1 당 피해량 +2%\n스킬의 효과로 소모하는 충전 횟수의 값 -2
   źródło: Passive_Ego.json :: dataList[id=2020411].desc
   EN: If this unit has [Charge], deal +2% damage for every [Charge] Count.\nSkills consume -2 [Charge] Count.
   PL: Jeżeli ta jednostka posiada [Charge], zadaje +2% obrażeń za każdy Licznika [Charge].\nUmiejętności zużywają -2 Licznika [Charge].

94. [AI · name] 적응형 방출
   źródło: Passive_Ego.json :: dataList[id=2020411].name
   EN: Adaptive Release
   PL: Adaptacyjne Uwolnienie

95. [AI · desc] 색욕 속성 스킬로 앞면 적중 시 대상에게 화상 1 부여 (턴 당 최대 6회)
   źródło: Passive_Ego.json :: dataList[id=2020511].desc
   EN: On Heads Hit using a Lust affinity Skill, inflict 1 [Combustion] on target (6 times per turn)
   PL: Przy trafieniu awersem Umiejętności Grzechu Żądzy nakłada 1 [Combustion] na cel (maks. 6 razy na turę)

96. [AI · name] 불꽃의 검
   źródło: Passive_Ego.json :: dataList[id=2020511].name ; dataList[id=2020512].name
   EN: Flamebrand
   PL: Miecz Płomieni

97. [AI · desc] <style="highlight">분노 또는</style> 색욕 속성 스킬로 앞면 적중 시 대상에게 [Combustion] 1 부여 (턴 당 최대 6회)\n<style="highlight">- 대상의 [Combustion] 위력이 최대치면, 대신 [DefenseDown] 1 부여\n\n탐식 속성 기본 스킬 사용 시, 탐식 E.G.O 자원 +1 (턴당 1회)</style>
   źródło: Passive_Ego.json :: dataList[id=2020512].desc
   EN: On Heads Hit using a <style="highlight">Wrath or</style> a Lust Skill, inflict 1 [Combustion] (6 times per turn)\n<style="highlight">- If target has max [Combustion] Potency, inflict 1 [DefenseDown] instead\n\nOn Gluttony Base Skill Use, gain 1 Gluttony E.G.O resource (once per turn)</style>
   PL: Przy trafieniu awersem Umiejętności <style="highlight">Gniewu lub</style> Żądzy nakłada 1 [Combustion] (maks. 6 razy na turę)\n<style="highlight">- jeżeli Siła [Combustion] celu jest na maksimum, zamiast tego nakłada 1 [DefenseDown]\n\nPrzy użyciu Umiejętności Podstawowej Obżarstwa zyskuje 1 zasób E.G.O Obżarstwa (1 raz na turę)</style>

98. [AI · desc] 자신이 적에게 스킬을 사용하여 [VibrationExplosion] 부여 시, 다음 턴에 [Agility] 1 얻음 (턴 당 최대 4회, E.G.O 스킬 포함)
   źródło: Passive_Ego.json :: dataList[id=2020611].desc
   EN: When this unit uses a Skill to trigger [VibrationExplosion] on an enemy, gain 1 [Agility] next turn. (4 times per turn, including E.G.O Skills)
   PL: Gdy ta jednostka wywołuje [VibrationExplosion] na wrogu Umiejętnością, następnej tury zyskuje 1 [Agility]. (maks. 4 razy na turę, licząc Umiejętności E.G.O)

99. [AI · name] 달리는 시간
   źródło: Passive_Ego.json :: dataList[id=2020611].name
   EN: Running Time
   PL: Pędzący Czas

100. [AI · summary] [VibrationExplosion] 부여 시, 다음 턴에 [Agility] 1 얻음 (턴 당 최대 4회, E.G.O 스킬 포함)
   źródło: Passive_Ego.json :: dataList[id=2020611].summary
   EN: When using a Skill to trigger [VibrationExplosion] on an enemy, gain 1 [Agility] next turn. (4 times per turn, including E.G.O Skills)
   PL: Gdy wywołuje [VibrationExplosion] na wrogu Umiejętnością, następnej tury zyskuje 1 [Agility]. (maks. 4 razy na turę, licząc Umiejętności E.G.O)

101. [AI · desc] 공격 종료 시 대상이 흐트러지거나 사망한 경우, 무작위 적 2명의 [Burst] 횟수 1 증가 (턴 당 1회, 중첩 불가, 집중전투인 경우 부위로 판정)
   źródło: Passive_Ego.json :: dataList[id=2020711].desc
   EN: Attack End: If the target is Staggered or defeated, inflict +1 [Burst] Count against 2 random enemies (once per turn; cannot stack; in Focused Encounters, against 2 random Parts)
   PL: Koniec Ataku: jeżeli cel zostaje Oszołomiony lub pokonany, nakłada +1 Licznika [Burst] na 2 losowych wrogów (1 raz na turę; nie kumuluje się; w walkach skupionych na 2 losowe Części)

102. [AI · name] 퍼져나가는 올가미
   źródło: Passive_Ego.json :: dataList[id=2020711].name
   EN: Sprawling Lasso
   PL: Rozprzestrzeniająca się Lasso

103. [AI · summary] 공격 종료 시 대상이 흐트러지거나 사망한 경우, 무작위 적 2명의 [Burst] 횟수 1 증가
   źródło: Passive_Ego.json :: dataList[id=2020711].summary
   EN: Attack End: If the target is Staggered or defeated, inflict +1 [Burst] Count against 2 random enemies
   PL: Koniec Ataku: jeżeli cel zostaje Oszołomiony lub pokonany, nakłada +1 Licznika [Burst] na 2 losowych wrogów

104. [AI · desc] 이 E.G.O 스킬을 사용한 다음 턴 시작 시, [NebulizerExhale] 1 얻음 (턴 당 1회)\n- 이 수치는 이번 전투 동안 누적됨\n\n전투 시작 시 [NebulizerExhale]의 효과로 아군에게 [Breath] 횟수를 10 부여할 때마다 [NebulizerExhale] 1 얻음\n\n턴 종료시 아군 (최대 공명 수)명의 체력을 현재 체력 비율이 가장 낮은 순으로 최대 체력의 ([NebulizerExhale] 수치)%만큼 회복 (최대 6명)\n- 회복 대상의 [Breath] 위력이 20 이상이면, 회복 1회 추가 발동
   źródło: Passive_Ego.json :: dataList[id=2020811].desc
   EN: Next Turn Start after using this E.G.O Skill: gain 1 [NebulizerExhale] (once per turn)\n- This value Stacks throughout the Encounter\n\nCombat Start: gain 1 [NebulizerExhale] every time this unit applies 10 [Breath] Count to allies that have [NebulizerExhale] effects\n\nTurn End: starting from allies with the lowest HP percentages, heal ([NebulizerExhale] Stack)% HP for (highest Reson.) allies (max 6)\n- If the unit receiving healing has 20+ [Breath] Potency, activate healing 1 more time
   PL: Początek tury następnej po użyciu tej Umiejętności E.G.O: zyskuje 1 [NebulizerExhale] (1 raz na turę)\n- ta wartość kumuluje się przez całą walkę\n\nPoczątek walki: zyskuje 1 [NebulizerExhale] za każde nałożenie 10 Liczników [Breath] na sojuszników objętych efektami [NebulizerExhale]\n\nKoniec tury: leczy (najwyższy Rezonans) sojuszników o ([NebulizerExhale] Stos)% HP, zaczynając od sojuszników z najniższym procentem HP (maks. 6)\n- jeżeli leczona jednostka ma 20+ Siły [Breath], wywołuje leczenie 1 dodatkowy raz

105. [AI · name] 숨
   źródło: Passive_Ego.json :: dataList[id=2020811].name ; dataList[id=2040811].name
   EN: Breath
   PL: Oddech

106. [AI · desc] 턴 시작 시, 자신과 현재 체력 비율이 가장 낮은 아군 1명의 체력을 자신의 최대 체력의 ([CuredFilm] 수치)%만큼 회복\n- 자신의 체력이 최대일 경우, 대신 현재 체력 비율이 가장 낮은 다른 아군 2명의 체력을 회복\n- 회복받는 대상의 체력이 25% 이하거나 흐트러짐 상태면, 이 효과로 회복하는 수치가 1.5배로 증가\n\n턴 종료 시 이번 전투에서 파우스트가 가장 마지막에 사용한 E.G.O 스킬이 명령 : 용해일 경우, [CuredFilm] 효과의 턴 종료 시 감소량이 1로 변경\n- 이 효과는 E.G.O 스킬을 사용한 턴부터 즉시 적용
   źródło: Passive_Ego.json :: dataList[id=2020911].desc
   EN: Turn Start: heal self and 1 ally with the lowest HP percentage by ([CuredFilm] Stack)% of this unit's max HP\n- If this unit is at max HP, heal 2 other allies with the lowest HP percentages instead\n- If the heal-receiving units are at 25% or lower HP, or are Staggered, multiply this effect's healing by 1.5\n\nTurn End: if the last E.G.O Skill Faust used during this Encounter was Command : Meltdown, lose only 1 Stack of [CuredFilm] at Turn End instead\n- This effect activates in the same turn the E.G.O Skill is used
   PL: Na początku tury leczy siebie i 1 sojusznika z najniższym procentem HP o ([CuredFilm] Stos)% Maks. HP tej jednostki\n- jeżeli HP tej jednostki jest pełne, zamiast tego leczy 2 innych sojuszników z najniższym procentem HP\n- jeżeli HP leczonych jednostek wynosi 25% lub mniej albo są Oszołomione, mnoży leczenie tego efektu x 1,5\n\nNa koniec tury jeżeli ostatnią Umiejętnością E.G.O użytą przez Faust w tej walce było Rozkaz : Roztopienie, na koniec tury [CuredFilm] traci zamiast tego tylko 1 Stos\n- ten efekt działa już w turze użycia Umiejętności E.G.O

107. [AI · name] 의사
   źródło: Passive_Ego.json :: dataList[id=2020911].name
   EN: Doctor
   PL: Lekarz

108. [AI · summary] 턴 시작 시, 자신과 현재 체력 비율이 가장 낮은 아군 체력 회복
   źródło: Passive_Ego.json :: dataList[id=2020911].summary
   EN: Turn Start: heal self and 1 ally with the lowest HP percentage
   PL: Na początku tury leczy siebie i 1 sojusznika z najniższym procentem HP

109. [AI · desc] 이 효과는 E.G.O 스킬 종료 후 즉시 적용\n\n자신의 [Combustion] 10 당 적에게 기본 공격 스킬 효과, 코인 효과로 부여하는 [Combustion] 위력 +1 (최대 2, 특수 <noparse>화상</noparse> 제외)\n\n‘홍염살 최대 감응 【열화침식】’ 스킬을 사용했으면, 해당 공격 종료시 사망하지 않고 전체 체력의 40%만큼 회복하고 다음 턴에 [HitDamageUp] 2, [CrimsonDamageUp] 1 얻음. (전투당 1회 발동)
   źródło: Passive_Ego.json :: dataList[id=2021011].desc
   EN: This effect triggers immediately after using E.G.O Skill\n\nFor every 10 [Combustion] on self, increase [Combustion] Potency inflicted on enemies with this unit's Base Attack Skill effects and Coin effects by 1 (max 2, excluding 'Unique Burn')\n\nWhen this unit uses 'A.B.S Max Attunement 【Degraded Corrosion】'  Skill, this unit does not die at the Skill's Attack End; instead, heal 40% HP and gain 2 [HitDamageUp] and 1 [CrimsonDamageUp] next turn (once per Encounter)
   PL: Ten efekt uruchamia się natychmiast po użyciu Umiejętności E.G.O\n\nza każde 10 własnego [Combustion] Siła [Combustion] nakładana wrogom efektami Umiejętności Podstawowego Ataku i efektami Monet tej jednostki +1 (maks. 2, z wyłączeniem Szczególnego <noparse>Podpalenia</noparse>)\n\nPo użyciu Umiejętności „A.B.S Max Attunement 【Degraded Corrosion】” ta jednostka nie umiera na koniec ataku tej Umiejętności; zamiast tego odzyskuje 40% całkowitego HP, a następnej tury zyskuje 2 [HitDamageUp] i 1 [CrimsonDamageUp] (wywołuje 1 raz na walkę)

110. [AI · name] 꺼지지 않은 불씨
   źródło: Passive_Ego.json :: dataList[id=2021011].name
   EN: Unsnuffed Embers
   PL: Niezagaszone Żary

111. [AI · desc] 자신의 [BulletHole]이 5면, ‘구멍’ E.G.O 스킬(각성, 침식) 사용 시 E.G.O 자원을 소모하지 않음\n\n턴 시작 시 [BulletHole] 1, [BlackWingHole] 1 얻음\n\n아군이 적 처치 시, 해당 캐릭터의 정신력 5 회복하고 다음 턴에 [Enhancement] 1 부여 (턴당 1회)\n\n[Charge] 횟수 최대치 +5\n\n자신의 [Charge] 횟수 최대치를 초과하여 [Charge] 횟수를 얻으면, 초과값만큼 [Breath] 위력 또는 횟수를 무작위로 얻음 (턴당 최대 6 전환 가능)
   źródło: Passive_Ego.json :: dataList[id=2021111].desc
   EN: If this unit has 5 [BulletHole], does not consume E.G.O Resource when using "Hollow" E.G.O's Skills (both Awakening and Corrosion)\n\nTurn Start: Gain 1 [BulletHole] and 1 [BlackWingHole]\n\nWhen an ally defeats an enemy, the said ally heals 5 SP and gains 1 [Enhancement] next turn (once per turn)\n\n[Charge] Count max cap +5\n\nIf this unit gains [Charge] Count past the max [Charge] Count Cap, this unit randomly gains [Breath] Potency or Count equal to the surplus [Charge] Count gained (max 6 [Charge] Count converted per turn)
   PL: Jeżeli ta jednostka ma 5 [BulletHole], Umiejętności E.G.O „Dziura” (zarówno Przebudzenie, jak i Korozja) nie zużywają zasobów E.G.O\n\nNa początku tury zyskuje 1 [BulletHole] i 1 [BlackWingHole]\n\nGdy sojusznik pokonuje wroga, ten sojusznik odzyskuje 5 SP, a następnej tury zyskuje 1 [Enhancement] (1 raz na turę)\n\nMaksymalny limit Liczników [Charge] +5\n\nJeżeli ta jednostka zyskuje Liczniki [Charge] ponad swój maksymalny limit, losowo zyskuje Siłę lub Licznik [Breath] równy nadwyżce Liczników [Charge] (maks. 6 Liczników [Charge] na turę)

112. [AI · flavor] 구멍은 뚫려서 생기는 것이 아니라, 결여로 인해 생기는 것. 구멍은 채워지길 원하나 오히려 쏟아져 나온다.
   źródło: Passive_Ego.json :: dataList[id=2021111].flavor
   EN: It is not penetration that bores a hollow; it is emptiness.\nThe hollow desires to be filled, yet instead, things only ever spill forth from within.
   PL: Dziury nie powstaje przebicie; powstaje ona z braku.\nDziura pragnie być wypełniona, lecz z jej wnętrza jedynie się wylewa.

113. [AI · name] 르 트루 드 비당주(le trou de vidange)
   źródło: Passive_Ego.json :: dataList[id=2021111].name
   EN: Le Trou de Vidange
   PL: Le Trou de Vidange

114. [AI · desc] 공격 적중 시 대상에게 [Laceration]이 있으면 체력 3 회복
   źródło: Passive_Ego.json :: dataList[id=2030111].desc
   EN: On Hit, if target has [Laceration], heal 3 HP
   PL: Przy trafieniu jeżeli cel ma [Laceration], odzyskuje 3 HP

115. [AI · name] 과도한 열정
   źródło: Passive_Ego.json :: dataList[id=2030111].name
   EN: Immoderate Passion
   PL: Nieumiarkowana Namiętność

116. [AI · desc] 조작 패널에서 가장 오른쪽의 스킬로 공격하는 대상에게 공격 종료 시 (우울 완전 공명 수X2)만큼 정신력 피해\n(정신력이 없는 대상에게는 우울 속성 피해로 적용)
   źródło: Passive_Ego.json :: dataList[id=2030211].desc
   EN: The target of the rightmost Skill on the Dashboard loses (2 x Gloom A-Reson.) SP at the Skill's Attack End (targets that are Non-SP Units take Gloom damage instead)
   PL: Cel najbardziej prawej Umiejętności na panelu sterowania traci na koniec Ataku tej Umiejętności (2 x Rezonans Absolutny Posępności) SP\n(celami bez SP są jednostki otrzymujące zamiast tego obrażenia Posępności)

117. [AI · name] 밀려오는 우울
   źródło: Passive_Ego.json :: dataList[id=2030211].name
   EN: Wave of Depression
   PL: Fala Posępności

118. [AI · desc] 전투 시작 시 [Charge]을 보유한 무작위 아군의 충전 횟수가 (질투 완전 공명 수/2)만큼 증가
   źródło: Passive_Ego.json :: dataList[id=2030311].desc
   EN: Combat Start: A random ally that has [Charge] gains +(Envy A-Reson. / 2) [Charge] Count
   PL: Początek walki: losowy sojusznik posiadający [Charge] zyskuje +(Rezonans Absolutny Zawiści / 2) Licznika [Charge]

119. [AI · name] 무작위 방출
   źródło: Passive_Ego.json :: dataList[id=2030311].name
   EN: Haphazard Discharge
   PL: Chaotyczne Rozładowanie

120. [AI · desc] 턴 시작 시 색욕이 아닌 무작위 속성의 E.G.O 자원 2개를 색욕 E.G.O 자원 1개로 변경
   źródło: Passive_Ego.json :: dataList[id=2030411].desc
   EN: Turn Start: Convert 2 random non-Lust E.G.O resources into 1 Lust resource
   PL: Na początku tury zamienia 2 losowe zasoby E.G.O innego Grzechu niż Żądza na 1 zasób E.G.O Żądzy

121. [AI · name] 폭식의 도가니
   źródło: Passive_Ego.json :: dataList[id=2030411].name ; dataList[id=2030412].name
   EN: Cauldron of Gorging
   PL: Kocioł Obżarstwa

122. [AI · desc] 턴 시작 시 색욕이 아닌 무작위 속성의 E.G.O 자원 <style="highlight">1개</style>를 색욕 E.G.O 자원 1개로 변경\n<style="highlight">- 색욕 E.G.O 자원이 20개 이상이면 해당 효과가 발동하지 않고, 대신 [ScarletResultUp] 1 얻음\n\n색욕 속성 기본 스킬 공격 시작 전 보유한 색욕 E.G.O 자원 1개당 피해량 +1% (최대 10%)</style>
   źródło: Passive_Ego.json :: dataList[id=2030412].desc
   EN: Turn Start: Convert <style="highlight">1</style> random non-Lust E.G.O resource into 1 Lust E.G.O resource\n<style="highlight">- At 20+ Lust E.G.O resource, this effect does not activate and this unit gains 1 [ScarletResultUp] instead\n\nLust Base Skills deal +1% damage for every Lust Resource owned Before Attack (max 10%)</style>
   PL: Na początku tury zamienia <style="highlight">1</style> losowy zasób E.G.O innego Grzechu niż Żądza na 1 zasób E.G.O Żądzy\n<style="highlight">- przy 20+ zasobach E.G.O Żądzy ten efekt się nie uruchamia; zamiast tego ta jednostka zyskuje 1 [ScarletResultUp]\n\nUmiejętności Podstawowe Żądzy zadają +1% obrażeń za każdy posiadany zasób Żądzy przed atakiem (maks. 10%)</style>

123. [AI · desc] [Laceration]이 부여된 적 처치 시 호흡 2, 호흡 횟수 2 얻음 (턴 당 3회)
   źródło: Passive_Ego.json :: dataList[id=2030511].desc
   EN: Gain 2 [Breath] and +2 [Breath] Count when defeating an enemy that has [Laceration] (3 times per turn)
   PL: zyskuje 2 [Breath] i +2 Licznika [Breath] przy pokonaniu wroga posiadającego [Laceration] (maks. 3 razy na turę)

124. [AI · name] 무너진 돌탑
   źródło: Passive_Ego.json :: dataList[id=2030511].name
   EN: Fallen Stone Pagoda
   PL: Zrujnowana Kamienna Pagoda

125. [AI · desc] 자신의 참격 스킬 또는 질투 속성 스킬 종료 시 대상이 사망했으면, 다음 턴에 [Enhancement] 1 얻음 (턴 당 1회)
   źródło: Passive_Ego.json :: dataList[id=2030611].desc
   EN: If the target is defeated at this unit's Slash or Envy Affinity Skill End, gain 1 [Enhancement] next turn (once per turn)
   PL: Jeżeli cel ginie na koniec Umiejętności Cięcia lub Grzechu Zawiści tej jednostki, następnej tury zyskuje 1 [Enhancement] (1 raz na turę)

126. [AI · name] 폭풍 같은 비명
   źródło: Passive_Ego.json :: dataList[id=2030611].name
   EN: Tempestuous Screaming
   PL: Burzliwy Wrzask

127. [AI · desc] [Laceration]로 인한 피해가 10 이상 발생할 때마다 자신의 정신력 1 회복 (턴 당 최대 10)
   źródło: Passive_Ego.json :: dataList[id=2030711].desc
   EN: Every time 10+ [Laceration] damage occurs, heal 1 SP on self (10 per turn)
   PL: Za każdym razem gdy wystąpi 10+ obrażeń od [Laceration], odzyskuje 1 SP (maks. 10 na turę)

128. [AI · name] 높게 치솟은 붉은 꽃
   źródło: Passive_Ego.json :: dataList[id=2030711].name
   EN: Spiring Crimson Blossom
   PL: Wznoszący Karmazynowy Kwiat

129. [AI · desc] 자신의 스킬 적중시 대상의 [Burst]이 15 이상이거나 크리티컬 피해를 입혔다면 [DefenseDown] 1 부여 (최대 6)\n- 이 패시브 효과가 적용되면, E.G.O 기프트 낡은 목각 인형 효과와 중첩되어 발동하지 않음.
   źródło: Passive_Ego.json :: dataList[id=2030811].desc
   EN: On Hit with this unit's Skills: if the target either has 15+ [Burst], or if this unit dealt a Critical Hit, inflict 1 [DefenseDown] (max 6)\n- When this Passive activates, its effects do not stack with the effects of E.G.O Gift "Old Wooden Doll".
   PL: Przy trafieniu Umiejętnościami tej jednostki: jeżeli cel ma 15+ [Burst] albo ta jednostka zadała Trafienie Krytyczne, nakłada 1 [DefenseDown] (maks. 6)\n- gdy ten efekt Pasywnego się uruchamia, nie kumuluje się z efektem Daru E.G.O „Stara Drewniana Lalka”.

130. [AI · name] 쇠약부
   źródło: Passive_Ego.json :: dataList[id=2030811].name
   EN: Enfeebling Talisman
   PL: Talizman Osłabienia

131. [AI · desc] 전투 중 누적으로 [Charge] 횟수를 10 소모할 때마다, [Charge] 1 얻음\n- 이미 자신의 [Charge] 횟수를 소모하여 [Charge]을 얻고 있다면, 중복되지 않음\n- 자신의 [Charge]당 자신의 [Charge] 횟수를 소모하는 기본 공격 스킬의 피해량 +5% (최대 25%)\n\n로보토미 E.G.O::사랑과 증오의 이름으로 돈키호테이면, 스킬 3이 1개 추가됨
   źródło: Passive_Ego.json :: dataList[id=2030911].desc
   EN: Gain 1 [Charge] every time this unit consumes 10 cumulative [Charge] Count\n- If this unit already gains [Charge] by consuming [Charge] Count on self, this effect does not stack with that effect\n- This unit's Base Attack Skills that consume [Charge] Count: deal +5% damage for every [Charge] on self (max 25%)\n\nIf this unit is Lobotomy E.G.O::In the Name of Love and Hate Don Quixote, gain 1 additional Skill 3 use
   PL: zyskuje 1 [Charge] za każde skumulowane zużycie 10 Liczników [Charge]\n- jeżeli ta jednostka już zyskuje [Charge] zużywając własne Liczniki [Charge], ten efekt nie kumuluje się z tamtym\n- Umiejętności Podstawowego Ataku tej jednostki zużywające Liczniki [Charge]: zadają +5% obrażeń za każde własne [Charge] (maks. 25%)\n\nJeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Kichote, zyskuje 1 dodatkowe użycie Umiejętności 3

132. [AI · name] 아르카나 적성 회로
   źródło: Passive_Ego.json :: dataList[id=2030911].name
   EN: Arcana Aptitude Circuit
   PL: Obwód Predyspozycji Arcana

133. [AI · desc] 질투 속성인 스킬의 피해량 +10%\n- 질투 공명 수 1당, 추가로 해당 스킬의 피해량 +1% (최대 7%)\n\n턴 시작 시 (이번 전투 동안 누적된 자신의 체력 피해(보호막 피해 포함) / 20)만큼 [AttackUp] 얻음 (최대 3)\n\n전투 시작 시 질투 완전 공명을 했으면, 모든 적에게 [NiddleEGO] 1 부여 (집중 전투일 경우, 부위로 판정)
   źródło: Passive_Ego.json :: dataList[id=2031011].desc
   EN: Envy Skills deal +10% damage\n- Said Skills deal +1% more damage for every 1 Envy Reson. (max 7%)\n\nTurn Start: Gain [AttackUp] equal to (cumulative HP damage taken by this unit in this Encounter (including Shield damage) / 20) (max 3)\n\nCombat Start: On Envy A-Reson., inflict 1 [NiddleEGO] to all enemies (in Focused Encounters, all Parts)
   PL: Umiejętności Zawiści zadają +10% obrażeń\n- te Umiejętności zadają +1% więcej obrażeń za każdy 1 Rezonans Zawiści (maks. 7%)\n\nNa początku tury zyskuje [AttackUp] równy (skumulowane obrażenia HP otrzymane przez tę jednostkę w tej walce (wliczając obrażenia Tarczy) / 20) (maks. 3)\n\nPoczątek walki: przy Rezonansie Absolutnym Zawiści nakłada 1 [NiddleEGO] na wszystkich wrogów (w walkach skupionych na wszystkich Częściach)

134. [AI · name] 이번엔 그대가 바늘을 삼킬 차례라네..!
   źródło: Passive_Ego.json :: dataList[id=2031011].name
   EN: 'Tis Thy Turn to Swallow the Needle!
   PL: Teraz twoja kolej, by połknąć igłę..!

135. [AI · desc] 이전 턴에 자신이 처치한 적의 수당 5%만큼 가하는 피해 증가, 받는 피해 증가
   źródło: Passive_Ego.json :: dataList[id=2040111].desc
   EN: Deal and take +5% damage for every enemy this unit defeated last turn
   PL: zadaje i otrzymuje +5% obrażeń za każdego wroga pokonanego przez tę jednostkę w poprzedniej turze

136. [AI · name] 예술
   źródło: Passive_Ego.json :: dataList[id=2040111].name
   EN: Art
   PL: Sztuka

137. [AI · desc] 4번째로 사용하는 스킬의 최종 위력 +4, 적중 시마다 화상 4 부여
   źródło: Passive_Ego.json :: dataList[id=2040211].desc
   EN: Every 4th Skill this unit uses gains Final Power +4 and inflicts 4 [Combustion] On Hit
   PL: Każda 4. użyta Umiejętność tej jednostki zyskuje +4 do Mocy Końcowej i nakłada 4 [Combustion] przy trafieniu

138. [AI · name] 4번째 성냥불
   źródło: Passive_Ego.json :: dataList[id=2040211].name ; dataList[id=2040212].name ; dataList[id=50003].name ; dataList[id=50004].name
   EN: 4th Match Flame
   PL: 4. Płomyk Zapałki

139. [AI · desc] 4번째로 사용하는 스킬의 최종 위력 +4, 적중 시마다 [Combustion] 4 부여\n- 해당 스킬이 분노 속성이면, 추가로 피해량 +(모든 공격 대상의 화상 위력 / 2)% (최대 20%)\n- 해당 스킬이 E.G.O 스킬이면, 첫번째 코인 시작 시\n· 더하기 코인이면, 정신력 10 회복\n· 빼기 코인이면, 정신력 15 감소 (이 효과로 정신력이 -40 미만이 되지 않음)
   źródło: Passive_Ego.json :: dataList[id=2040212].desc
   EN: Every 4th Skill this unit uses gains Final Power +4 and inflicts 4 [Combustion] On Hit\n- If the said Skill is a Wrath Skill, deal +([Combustion] Potency on all targets / 2)% additional damage (max 20%)\n- If the said Skill is an E.G.O Skill, apply the following effects at Coin Start of the first Coin:\n· If the said Coin is a Plus Coin, heal 10 SP\n· If the said Coin is a Minus Coin, lose 15 SP (this effect cannot reduce this unit's SP below -40)
   PL: Każda 4. użyta Umiejętność tej jednostki zyskuje +4 do Mocy Końcowej i nakłada 4 [Combustion] przy trafieniu\n- jeżeli to Umiejętność Gniewu, dodatkowo zadaje +(Siła [Combustion] wszystkich celów ataku / 2)% obrażeń (maks. 20%)\n- jeżeli to Umiejętność E.G.O, na początku pierwszej Monety stosuje poniższe efekty:\n· jeżeli to Moneta Plus, odzyskuje 10 SP\n· jeżeli to Moneta Minus, traci 15 SP (ten efekt nie obniża SP tej jednostki poniżej -40)

140. [AI · summary] 4번째로 사용하는 스킬이 강화됨
   źródło: Passive_Ego.json :: dataList[id=2040212].summary
   EN: Every 4th Skill used is enhanced
   PL: Każda 4. użyta Umiejętność jest wzmocniona

141. [AI · desc] 합 승리 시 다음 턴에 속박 1 부여 (턴 당 최대 3회)
   źródło: Passive_Ego.json :: dataList[id=2040311].desc
   EN: On Clash Win, inflict 1 [Binding] next turn (3 times per turn)
   PL: Po wygranym Starciu nakłada 1 [Binding] następnej tury (maks. 3 razy na turę)

142. [AI · name] 거미줄
   źródło: Passive_Ego.json :: dataList[id=2040311].name
   EN: Spider's Webs
   PL: Pajęcza Nić

143. [AI · desc] 이번 턴에 최대 체력의 10%를 초과하여 체력을 회복한 경우, 다음 턴에 공격 위력 증가 1을 얻음
   źródło: Passive_Ego.json :: dataList[id=2040411].desc
   EN: If this unit healed more than 10% of its Max HP this turn, gain 1 [Enhancement] next turn.
   PL: Jeżeli ta jednostka odzyskała w tej turze więcej niż 10% Maks. HP, następnej tury zyskuje 1 [Enhancement].

144. [AI · name] 포식
   źródło: Passive_Ego.json :: dataList[id=2040411].name
   EN: Predator
   PL: Drapieżność

145. [AI · desc] [Sinking]이 5 이상 부여된 적에게 공격 적중 시 수비 위력 감소 1 부여 (턴 당 최대 5회)
   źródło: Passive_Ego.json :: dataList[id=2040511].desc
   EN: On Hit, if target has 5+ [Sinking], inflict 1 [Disarming] (5 times per turn)
   PL: Przy trafieniu jeżeli cel ma 5+ [Sinking], nakłada 1 [Disarming] (maks. 5 razy na turę)

146. [AI · name] 뚜껑 따인 음료수
   źródło: Passive_Ego.json :: dataList[id=2040511].name ; dataList[id=2040512].name
   EN: Opened Can
   PL: Otwarta Puszka

147. [AI · desc] [Sinking]이 5 이상 부여된 적에게 공격 적중 시 [Disarming] 1 부여 (턴 당 최대 5회)\n\n<style="highlight">흐트러짐 또는 패닉 상태인 적에게 공격 적중 시 다음 턴에 [AttackUp] 1 얻음 (턴 당 3회. 집중 전투인 경우, 본체로 판정)</style>
   źródło: Passive_Ego.json :: dataList[id=2040512].desc
   EN: On Hit, if target has 5+ [Sinking], inflict 1 [Disarming] (5 times per turn)\n\n<style="highlight">On Hit against an enemy in Staggered or Panic states, gain 1 [AttackUp] next turn (3 times per turn; in Focused Encounters, the Core)</style>
   PL: Przy trafieniu jeżeli cel ma 5+ [Sinking], nakłada 1 [Disarming] (maks. 5 razy na turę)\n\n<style="highlight">Przy trafieniu wroga w stanie Oszołomienia lub Paniki następnej tury zyskuje 1 [AttackUp] (3 razy na turę; w walkach skupionych liczone per Rdzeń)</style>

148. [AI · desc] 오만 속성 스킬로 크리티컬 적중 시 호흡 횟수 1 증가 (턴 당 최대 3회)
   źródło: Passive_Ego.json :: dataList[id=2040611].desc
   EN: On Crit with a Pride affinity Skill, gain 1 [Breath] Count (3 times per turn)
   PL: Przy trafieniu krytycznym Umiejętnością Grzechu Pychy zyskuje 1 Licznika [Breath] (maks. 3 razy na turę)

149. [AI · name] 꿈 먹기
   źródło: Passive_Ego.json :: dataList[id=2040611].name
   EN: Dream Devouring
   PL: Pożeranie Snów

150. [AI · desc] 자신이 적에게 기본 공격 스킬을 사용할 때마다 자신이 사용한 스킬 속성 이외의 제일 적게 보유한 무작위 속성 E.G.O 자원 1개를 추가로 얻음 (턴 당 2회)
   źródło: Passive_Ego.json :: dataList[id=2040711].desc
   EN: Whenever this unit uses a base Attack Skill against an enemy, gain 1 additional E.G.O resource for a random, least-owned Affinity that doesn't correspond to the Affinity of the Attack Skill used (2 times per turn)
   PL: Za każdym razem gdy ta jednostka używa Umiejętności Podstawowego Ataku na wrogu, dodatkowo zyskuje 1 zasób E.G.O losowego, najmniej posiadanego Grzechu nieodpowiadającego Grzechowi użytej Umiejętności Ataku (2 razy na turę)

151. [AI · name] 시선의 흔적
   źródło: Passive_Ego.json :: dataList[id=2040711].name
   EN: Mark of the Gaze
   PL: Ślad Spojrzenia

152. [AI · desc] 이 E.G.O 스킬을 사용한 다음 턴 시작 시, [NebulizerInhale] 1 얻음 (턴 당 1회)\n- 이 스킬로 적을 처치하였다면 처치한 대상 수만큼 [NebulizerInhale] 추가로 얻음\n- 이 스킬로 아군을 처치하였다면 (처치한 대상 수 X 2)만큼 [NebulizerInhale] 추가로 얻음\n- 이 수치는 이번 전투 동안 누적됨
   źródło: Passive_Ego.json :: dataList[id=2040811].desc
   EN: Next Turn Start after using this E.G.O Skill: gain 1 [NebulizerInhale] (once per turn)\n- If this Skill defeated enemies, gain additional [NebulizerInhale] equal to the number of targets defeated\n- If this Skill defeated allies, gain (targets defeated x 2) additional [NebulizerInhale]\n- This value Stacks over this Encounter's duration
   PL: Początek tury następnej po użyciu tej Umiejętności E.G.O: zyskuje 1 [NebulizerInhale] (1 raz na turę)\n- jeżeli ta Umiejętność pokonała wrogów, dodatkowo tyle [NebulizerInhale], ile celów pokonano\n- jeżeli ta Umiejętność pokonała sojuszników, dodatkowo (pokonane cele x 2) [NebulizerInhale]\n- ta wartość kumuluje się przez czas trwania tej walki

153. [AI · desc] 공격 스킬 종료 시 적이 흐트러짐 상태가 되었거나 사망했으면, 다음 턴에 [CriticalDamageUp] 1 얻음 (턴당 3회)
   źródło: Passive_Ego.json :: dataList[id=2040911].desc
   EN: After using an Attack Skill, if the enemy is Staggered or defeated, gain 1 [CriticalDamageUp] next turn (3 times per turn)
   PL: [OnSucceedAttack] jeżeli cel wpada w Oszołomienie lub ginie, następnej tury zyskuje 1 [CriticalDamageUp] (3 razy na turę)

154. [AI · name] 삼도[三途]
   źródło: Passive_Ego.json :: dataList[id=2040911].name
   EN: Sanzu [三途]
   PL: Sanzu [三途]

155. [AI · desc] 전투 시작 시 자신이 3개 이상의 스킬의 타겟이 되었다면, 보호 3을 얻음
   źródło: Passive_Ego.json :: dataList[id=2050111].desc
   EN: Combat Start: Gain 3 [Protection] if this unit is targeted by 3 or more Skills
   PL: Początek walki: przy 3+ Umiejętnościach skierowanych na tę jednostkę zyskuje 3 Ochrony

156. [AI · name] 판단 거부
   źródło: Passive_Ego.json :: dataList[id=2050111].name
   EN: Refusal to Judge
   PL: Odmowa Osądu

157. [AI · desc] 체력이 25%미만일 때 <나사빠진 일격> E.G.O 스킬 사용시 매 턴마다 공격 위력 증가, 수비 위력 증가, 신속 3을 얻고, 3턴 뒤 사망함.
   źródło: Passive_Ego.json :: dataList[id=2050211].desc
   EN: If the E.G.O Skill <Screwloose Wallop> is used when this unit is at less than 25% HP, this unit gains 3 [Enhancement], [Endurance], and [Agility] every turn, but dies in 3 turns
   PL: przy HP niższym niż 25% użycie Umiejętności E.G.O <Cios Wywalonej Śruby> daje tej jednostce co turę 3 zwiększenia Mocy Umiejętności, Wytrzymałości i Szybkości, ale umiera ona po 3 turach

158. [AI · name] 마지막 개조
   źródło: Passive_Ego.json :: dataList[id=2050211].name
   EN: Final Augment
   PL: Ostateczna Przeróbka

159. [AI · desc] 조작 패널에서 가장 왼쪽의 스킬로 합 승리 시 다음 턴에 무작위 아군에게 공격 위력 증가 또는 수비 위력 증가 1 부여
   źródło: Passive_Ego.json :: dataList[id=2050311].desc
   EN: After winning a Clash with the leftmost Skill on the Dashboard, apply 1 [Enhancement] or [Endurance] to a random ally next turn
   PL: po wygranej Walce lewym Umiejętnością Panelu Sterowania nakłada 1 [Enhancement] lub [Endurance] na losowego sojusznika następnej tury

160. [AI · name] 하늘의 계시
   źródło: Passive_Ego.json :: dataList[id=2050311].name
   EN: Revelation from Above
   PL: Objawienie z Nieba

161. [AI · desc] 전투 시작 시 자신이 2개 이상의 스킬의 타겟이 되었다면, 스킬 기본 위력이 1 증가하고, 피격 시 공격자에게 화상 1 부여 (턴 당 최대 5회)
   źródło: Passive_Ego.json :: dataList[id=2050411].desc
   EN: Combat Start: If this unit is targeted by 2 or more Skills, this unit’s Skills gain +1 Base Power; when hit, inflict 1 [Combustion] on the attacker (5 times per turn)
   PL: Początek walki: przy 2+ Umiejętnościach skierowanych na tę jednostkę Moc Bazowa Umiejętności tej jednostki +1; przy trafieniu nakłada 1 [Combustion] na atakującego (5 razy na turę)

162. [AI · name] 삭히지 못한 흥분
   źródło: Passive_Ego.json :: dataList[id=2050411].name
   EN: Untempered Agitation
   PL: Nieukojone Pobudzenie

163. [AI · desc] 자신의 조작 패널에서 가장 왼쪽에 위치한 스킬의 기본 위력 1 감소. 코인 위력 2 증가\n턴 시작 시 속도가 4 이하면, 타격 위력 증가 1을 얻음.
   źródło: Passive_Ego.json :: dataList[id=2050511].desc
   EN: Base Power -1 and Coin Power +2 to the leftmost Skill on this unit's Dashboard\nTurn Start: At 4- Speed, Gain 1 [HitResultUp]
   PL: Moc Bazowa lewej Umiejętności Panelu Sterowania tej jednostki -1, Moc Monety +2\nPoczątek tury: przy Szybkości 4- zyskuje 1 zwiększenia Mocy Uderzenia

164. [AI · name] 구속당한 분노
   źródło: Passive_Ego.json :: dataList[id=2050511].name
   EN: Bound Wrath
   PL: Skuty Gniew

165. [AI · desc] 전투 시작 시 공명이 4 이상 발동하였다면, [AttackUp] 2, [DefenseUp] 2 얻음.\n해당 공명이 질투 공명이었다면, 자신의 조작 패널 양 옆 아군에게도 부여
   źródło: Passive_Ego.json :: dataList[id=2050611].desc
   EN: Combat Start: At 4+ Reson., gain 2 [AttackUp] and 2 [DefenseUp].\nIf the Reson. was an Envy Reson., apply the above effects to the 2 units adjacent to this unit on the Dashboard as well
   PL: Początek walki: przy Rezonansie 4+ zyskuje 2 [AttackUp] i 2 [DefenseUp].\njeżeli ten Rezonans był Rezonansem Zawiści, nakłada powyższe efekty także na 2 sojuszników sąsiadujących z tą jednostką przy Panelu Sterowania

166. [AI · name] 과부하 케이블
   źródło: Passive_Ego.json :: dataList[id=2050611].name
   EN: Overloading Cables
   PL: Przeciążone Kable

167. [AI · desc] 자신이 [Laceration] 피해를 가하거나 받을 때, [Laceration] 피해만큼 자신의 체력을 회복 (턴 당 최대 10)\n- [Laceration]을 부여하는 스킬, 코인 효과 발동 시, 대상에게 [RoseWedge]가 있으면 대상에게 [Laceration] 1 부여. (턴 당 2회)
   źródło: Passive_Ego.json :: dataList[id=2050711].desc
   EN: When this unit deals or takes [Laceration] damage, heal HP equal to the [Laceration] damage (max 10 per turn)\n- When activating a Skill/Coin effect that inflicts [Laceration], if the target has [RoseWedge], inflict 1 [Laceration] against the target. (2 times per turn)
   PL: przy zadawaniu lub otrzymywaniu obrażeń [Laceration] leczy HP równe obrażeniom [Laceration] (maks. 10 na turę)\n- przy uruchomieniu efektu Umiejętności/Monety nakładającej [Laceration], jeżeli cel ma [RoseWedge], nakłada na cel 1 [Laceration] (2 razy na turę)

168. [AI · name] 잔혹한 만찬
   źródło: Passive_Ego.json :: dataList[id=2050711].name
   EN: Bloodthirsty Banquet
   PL: Krwiożercza Uczta

169. [AI · desc] 턴 시작시, 홀수 턴이면 [AttackDmgUp] 1, 짝수 턴이면 [Protection] 1 얻음\n- 메트로놈 E.G.O 기프트와 중첩하여 발동되지 않음. (해당 기프트가 강화 상태인 경우, 이 효과의 값을 차감한 뒤 얻음)\n- 다른 아군에게 부여하는 효과는 영향을 주지 않음\n\nEGO스킬 사용 시, 다음 턴에 [AccumulatedPastSinner] 1 얻음 (전투 당 1회)\n- 이후 턴 종료시마다, [AccumulatedPastSinner] 1 얻음
   źródło: Passive_Ego.json :: dataList[id=2050811].desc
   EN: Turn Start: in odd-numbered turns, gain 1 [AttackDmgUp]; in even-numbered turns, gain 1 [Protection]\n- Does not stack with the Metronome E.G.O Gift. (If the said E.G.O Gift is at an enhanced state, its effect subtracts the values gained from this effect)\n- Does not affect the instances of its effect applied to other allies\n\nWhen using E.G.O Skill, gain 1 [AccumulatedPastSinner] next turn (once per Encounter)\n- Gain 1 [AccumulatedPastSinner] at every subsequent Turn End
   PL: Początek tury: w nieparzystych turach zyskuje 1 [AttackDmgUp], w parzystych turach 1 [Protection]\n- nie kumuluje się z Prezentem E.G.O Metronom. (jeżeli ten Prezent jest w stanie wzmocnionym, najpierw odejmowane są jego wartości)\n- nie wpływa na instancje tego efektu nakładane na innych sojuszników\n\nprzy użyciu Umiejętności E.G.O zyskuje 1 [AccumulatedPastSinner] następnej tury (1 raz na Encounter)\n- po tym zyskuje 1 [AccumulatedPastSinner] przy każdym kolejnym zakończeniu tury

170. [AI · name] 메트로놈
   źródło: Passive_Ego.json :: dataList[id=2050811].name
   EN: Metronome
   PL: Metronom

171. [AI · desc] [AlwaysUseEGOPassive2050911]\n\n기본 스킬의 공격 적중 시 대상에게 [Laceration] 2 부여 (스킬당 1회)\n\n이 인격은 [Laceration], [Breath]을 부여하는 인격으로 취급됨\n- 이 효과로 인해서 기본 스킬이 [Laceration]과 [Breath]을 부여하는 스킬로 취급됨\n\n[WhenUseEGOPassive]\n\n아군 사망 시 다음 턴에 [AlcoholKimPersonal] 1 얻음\n- 사망한 아군이 검계 소속이면, 대신 [AlcoholKimPersonal] 2 얻음\n\n턴 시작 시 자신에게 [AlcoholKimPersonal]가 있으면, [GhostKimPersonal] 상태가 됨\n- 검계 우두머리 뫼르소면, 추가로 [RootSoupKimPersonal] 얻음\n\n턴 시작 시 자신에게 [AlcoholKimPersonal]가 없으면, 자신의 [GhostKimPersonal], [GrudgePersonal], [RootSoupKimPersonal] 소멸함\n\n[AlcoholKimPersonal]가 있을 때 체력이 0이 되는 피해를 받으면, 자신의 체력을 최대 체력의 ([AlcoholKimPersonal] 수치 x 25)%만큼 회복하고 [AlcoholKimPersonal] 소멸함 (전투당 1회, 인격 패시브 우선 발동)\n- 흐트러짐 상태면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passive_Ego.json :: dataList[id=2050911].desc
   EN: [AlwaysUseEGOPassive2050911]\n\nOn Hit with a Base Skill, inflict 2 [Laceration] on target (once per Skill)\n\nThis Identity counts as an "Identity that applies [Laceration] and [Breath]"\n- This Identity's Base Skills count as "Skills that apply [Laceration] and [Breath]"\n\n[WhenUseEGOPassive]\n\nWhen an ally is defeated, gain 1 [AlcoholKimPersonal] next turn\n- If the defeated ally is in Blade Lineage, gain 2 [AlcoholKimPersonal] instead\n\nTurn Start: If this unit has [AlcoholKimPersonal], enter [GhostKimPersonal] state\n- Blade Lineage Mentor Meursault gains [RootSoupKimPersonal] as well when the above effect activates\n\nTurn Start: If this unit does not have [AlcoholKimPersonal], the following effects expire - [GhostKimPersonal], [GrudgePersonal], and [RootSoupKimPersonal]\n\nWhen this unit has [AlcoholKimPersonal]: When this unit takes damage that brings its HP down to 0, heal ([AlcoholKimPersonal] Stack x 25)% HP; then, [AlcoholKimPersonal] expires (once per Encounter; this effect activates after Identity Passives with similar effects)\n- When Staggered, recover from Stagger (excluding forced Staggers)
   PL: [AlwaysUseEGOPassive2050911]\n\nprzy trafieniu Podstawową Umiejętnością Ataku nakłada 2 [Laceration] na cel (1 raz na Umiejętność)\n\nta Tożsamość liczy się jako Tożsamość nakładająca [Laceration] i [Breath]\n- przez ten efekt Podstawowe Umiejętności tej jednostki liczą się jako Umiejętności nakładające [Laceration] i [Breath]\n\n[WhenUseEGOPassive]\n\nprzy pokonaniu sojusznika zyskuje 1 [AlcoholKimPersonal] następnej tury\n- jeżeli pokonany sojusznik należy do Rodu Ostrza, zamiast tego zyskuje 2 [AlcoholKimPersonal]\n\nPoczątek tury: jeżeli ta jednostka ma [AlcoholKimPersonal], wchodzi w stan [GhostKimPersonal]\n- Mentor Rodu Ostrza Meursault zyskuje przy tym dodatkowo [RootSoupKimPersonal]\n\nPoczątek tury: jeżeli ta jednostka nie ma [AlcoholKimPersonal], wygasają następujące efekty: [GhostKimPersonal], [GrudgePersonal] i [RootSoupKimPersonal]\n\njeżeli ta jednostka ma [AlcoholKimPersonal] i otrzymuje obrażenia sprowadzające jej HP do 0, leczy HP równe (Licznik [AlcoholKimPersonal] x 25)% Maks. HP, po czym [AlcoholKimPersonal] wygasa (1 raz na walkę; ten efekt uruchamia się po Pasywach Tożsamości o podobnym działaniu)\n- w stanie Oszołomienia dochodzi do siebie (poza wymuszonym Oszołomieniem)

172. [AI · name] 칼끝에 맺힌 술방울
   źródło: Passive_Ego.json :: dataList[id=2050911].name
   EN: Beads of Liquor at Bladepoint
   PL: Kropla Alkoholu na Czubku Ostrza

173. [AI · summary] [AlcoholKimPersonal] 얻음
   źródło: Passive_Ego.json :: dataList[id=2050911].summary
   EN: Gain [AlcoholKimPersonal]
   PL: zyskuje [AlcoholKimPersonal]

174. [AI · desc] [AlwaysUseEGOPassive]\n자신의 [BulletHole]이 5면, ‘구멍’ E.G.O 스킬(각성, 침식) 사용 시 E.G.O 자원을 소모하지 않음\n\n턴 시작 시 [BulletHole] 1 얻음\n\n[WhenUseEGOPassive]\n턴 시작 시, [BlackWingHole] 1 얻음\n\n자신이 [Bullet]을 누적 3개 소모하거나 잃을 때마다 정신력을 5 회복하고, 다음 턴에 [ResultEnhancement] 1 얻음 (특수 [Bullet] 포함. 턴당 [Bullet] 최대 9개까지 판정)
   źródło: Passive_Ego.json :: dataList[id=2051011].desc
   EN: [AlwaysUseEGOPassive]\nIf this unit has 5 [BulletHole], does not consume E.G.O Resource when using "Hollow" E.G.O's Skills (both Awakening and Corrosion)\n\nTurn Start: Gain 1 [BulletHole]\n\n[WhenUseEGOPassive]\nTurn Start: Gain 1 [BlackWingHole]\n\nHeal 5 SP every time this unit consumes or loses 3 cumulative [Bullet], and gain 1 [ResultEnhancement] next turn (including Unique [Bullet]; counts up to 9 [Bullet] per turn)
   PL: [AlwaysUseEGOPassive]\njeżeli ta jednostka ma 5 [BulletHole], użycie Umiejętności E.G.O „Hollow” (zarówno Przebudzenia, jak i Erozji) nie zużywa zasobów E.G.O\n\nPoczątek tury: zyskuje 1 [BulletHole]\n\n[WhenUseEGOPassive]\nPoczątek tury: zyskuje 1 [BlackWingHole]\n\nza każde skumulowane zużycie lub utratę 3 [Bullet] odzyskuje 5 SP i zyskuje 1 [ResultEnhancement] następnej tury (w tym unikalne [Bullet]; rozpatrywane do maks. 9 [Bullet] na turę)

175. [AI · flavor] 타자의 시선이 나에게 박혀 구멍을 내고 온갖 것을 쏟아내게 한다. 쏟아져 나온 것은 탄환이 되어 다시 네게 쏘아져 구멍을 뚫는다.
   źródło: Passive_Ego.json :: dataList[id=2051011].flavor
   EN: The gaze of another nails into me, driving a hollow from which multitudes spill forth.\nThe discharge is then forged into a bullet that punches a hollow into you.
   PL: Spojrzenie innego wbija się we mnie, wydrążając otwór, z którego wysypuje się mnóstwo.\nTo wyładowanie zostaje obite w pocisk, który znów wierci w tobie otwór.

176. [AI · name] 레모라지 앵테른(l'hémorragie interne)
   źródło: Passive_Ego.json :: dataList[id=2051011].name
   EN: L'Hémorragie interne
   PL: L'Hémorragie interne

177. [AI · desc] 전투 시작 시 정신력이 가장 낮은 아군의 정신력을 조작 패널에서 가장 높은 자신의 완전 공명 수만큼 회복 \n패닉 상태의 아군 제외
   źródło: Passive_Ego.json :: dataList[id=2060111].desc
   EN: Combat Start: Heal (this unit's highest A-Reson.) SP for the ally that has the least SP, excluding allies in Panic
   PL: Początek walki: sojusznik z najniższym SP odzyskuje SP równe najwyższemu Absolutnemu Rezonansowi tej jednostki\n- z wyłączeniem sojuszników w Panice

178. [AI · name] 파문
   źródło: Passive_Ego.json :: dataList[id=2060111].name
   EN: Ripple
   PL: Zmarszczka

179. [AI · desc] 조작 패널에서 가장 왼쪽의 스킬로 공격하는 대상에게 공격 종료 시 \n다음 턴에 (색욕 완전 공명 수/4)만큼 색욕 취약 부여
   źródło: Passive_Ego.json :: dataList[id=2060211].desc
   EN: Inflict (Lust A-Reson. / 4) [ScarletTakeDamageUp] next turn on the target of the leftmost Skill on the Dashboard at the Skill's Attack End
   PL: na cel lewej Umiejętności Panelu Sterowania, na koniec ataku tej Umiejętności\nnakłada (Absolutnego Rezonansu Żądzy / 4) zwiększenia otrzymywanych obrażeń od Żądzy następnej tury

180. [AI · name] 구속하는 리본
   źródło: Passive_Ego.json :: dataList[id=2060211].name
   EN: Binding Ribbons
   PL: Uwiązujące Wstążki

181. [AI · desc] 부정적인 효과를 가진 적에게 공격 적중 시 자신의 충전 횟수 1 증가 (턴 당 최대 4회)\n체력이 0이 될 때 충전 횟수를 전부 소모하고, 소모한 값에 비례하여 체력 회복 (전투당 1회 발동. 회복량 최대값: 전체 체력의 25%)
   źródło: Passive_Ego.json :: dataList[id=2060311].desc
   EN: On Hit against an enemy that has negative status effects, gain +1 [Charge] Count (4 times per turn).\nWhen HP falls to 0, consume all [Charge] Count and heal HP based on Stacks consumed (once per Encounter; max 25% HP)
   PL: przy trafieniu wroga posiadającego negatywne efekty zyskuje +1 Licznika [Charge] (4 razy na turę).\nprzy spadku HP do 0 zużywa wszystkie Liczniki [Charge], lecąc HP proporcjonalnie do zużytych Liczników (1 raz na walkę; maks. 25% HP)

182. [AI · name] 뒤얽힌 현상 복구
   źródło: Passive_Ego.json :: dataList[id=2060311].name
   EN: Entangled Phenomena Restoration
   PL: Odtworzenie Splątanych Zjawisk

183. [AI · desc] 적 사망 시 정신력이 가장 낮은 아군 1명의 정신력 1 회복\n적이 사망할 때마다 회복량 2 증가 (최대 9)\n웨이브 시작시 증가된 값 초기화
   źródło: Passive_Ego.json :: dataList[id=2060411].desc
   EN: When an enemy is defeated, the ally that has the least SP heals 1 SP\nWhenever an enemy is defeated, the amount of SP healed increases by 2 (max 9)\nThe amount above is reset at the start of a new wave
   PL: przy pokonaniu wroga 1 sojusznik z najniższym SP odzyskuje 1 SP\nza każde pokonanie wroga wartość leczenia rośnie o 2 (maks. 9)\nrosnąca wartość resetuje się na początku fali

184. [AI · name] 먼 바다의 갈매기 울음 소리
   źródło: Passive_Ego.json :: dataList[id=2060411].name
   EN: Seagull Squawking Of The Distant Seas
   PL: Płacz Mewy z Dalekich Mórz

185. [AI · desc] 피격 시 현재 체력이 최대 체력의 50% 미만이면, 공격자에게 파열 1 부여. (턴 당 가장 많은 탐식 완전 공명 수만큼 발동)
   źródło: Passive_Ego.json :: dataList[id=2060511].desc
   EN: If struck at less than 50% HP, inflict 1 [Burst] on the attacker. (Activates (Highest Gluttony A-Reson) times per turn)
   PL: przy trafieniu tej jednostki jeżeli HP niższe niż 50% Maks. HP nakłada 1 [Burst] na atakującego. (uruchamia się (Absolutny Rezonans Obżarstwa) razy na turę)

186. [AI · name] 녹색 진액
   źródło: Passive_Ego.json :: dataList[id=2060511].name
   EN: Green Slime
   PL: Zielony Śluz

187. [AI · desc] 자신이 적에게 스킬을 사용하여 [VibrationExplosion] 부여 시, 다음 턴에 [AttackDown] 1, [DefenseDown] 2 부여. (턴 당 최대 3회, E.G.O 스킬 포함)
   źródło: Passive_Ego.json :: dataList[id=2060611].desc
   EN: When this unit uses a Skill to trigger [VibrationExplosion] on an enemy, inflict 1 [AttackDown] and 2 [DefenseDown] on the enemy next turn. (3 times per turn, including E.G.O Skills)
   PL: przy wywołaniu [VibrationExplosion] na wrogu Umiejętnością tej jednostki nakłada na wroga 1 [AttackDown] i 2 [DefenseDown] następnej tury. (3 razy na turę, wliczając Umiejętności E.G.O)

188. [AI · name] 우울감
   źródło: Passive_Ego.json :: dataList[id=2060611].name
   EN: Gloominess
   PL: Przygnębienie

189. [AI · summary] [VibrationExplosion] 부여 시, 다음 턴에 [AttackDown] 1, [DefenseDown] 2 부여
   źródło: Passive_Ego.json :: dataList[id=2060611].summary
   EN: When triggering [VibrationExplosion], inflict 1 [AttackDown] and 2 [DefenseDown] next turn
   PL: przy wywołaniu [VibrationExplosion] nakłada 1 [AttackDown] i 2 [DefenseDown] następnej tury

190. [AI · desc] [Burst], [Laceration] 피해로 적 또는 아군이 사망하면, 무작위 적 1명에게 [Snare] 2를 부여하고, 다음 턴에 [Agility] 1 얻음 (턴 당 1회)
   źródło: Passive_Ego.json :: dataList[id=2060711].desc
   EN: If an enemy or an ally is killed due to [Burst] or [Laceration] damage, inflict 2 [Snare] against a random enemy, and gain 1 [Agility] next turn (once per turn)
   PL: jeżeli [Burst] lub [Laceration] pokonuje wroga lub sojusznika, nakłada 2 [Snare] na losowego wroga i zyskuje 1 [Agility] następnej tury (1 raz na turę)

191. [AI · name] 사냥의 시간
   źródło: Passive_Ego.json :: dataList[id=2060711].name
   EN: Time to Hunt
   PL: Czas Polowania

192. [AI · desc] 자신의 공격, 반격 스킬 종료 시 대상이 사망했으면\n- 다음 턴에 [Agility] 2 얻음 (턴 당 1회)\n- 다음 턴에 자신을 포함한 모든 아군에게 해당 스킬의 물리, 죄악 속성의 피해량 증가를 1 부여 (턴 당 1회)\n- 다음 턴에 모든 적에게 [Reduction] 1 부여 (턴 당 1회)\n\n자신 사망시\n- 다음 턴에 모든 아군에게 [ShamrockDamageUp], [PenetrateDamageUp] 1 부여 (턴 당 1회)\n- 다음 턴에 모든 적에게 [Reduction] 1 부여 (턴 당 1회)
   źródło: Passive_Ego.json :: dataList[id=2060811].desc
   EN: If the target is defeated after this unit's Attack or Counter Skills:\n- Gain 2 [Agility] next turn (once per turn)\n- To all allies, including this unit: next turn, apply 1 DMG Up to the Damage Type & Affinity of the Skill used to activate this effect (once per turn)\n- Inflict 1 [Reduction] to all enemies next turn (once per turn)\n\nWhen this unit dies:\n- Apply 1 [ShamrockDamageUp] and [PenetrateDamageUp] to all allies next turn (once per turn)\n- Inflict 1 [Reduction] to all enemies next turn (once per turn)
   PL: jeżeli cel ginie po Umiejętności ataku lub kontrataku tej jednostki\n- następnej tury zyskuje 2 [Agility] (1 raz na turę)\n- następnej tury nakłada na wszystkich sojuszników, wliczając tę jednostkę, 1 zwiększenia zadawanych obrażeń dla typu fizycznego i Grzechu tej Umiejętności (1 raz na turę)\n- następnej tury nakłada 1 [Reduction] na wszystkich wrogów (1 raz na turę)\n\nprzy śmierci tej jednostki\n- następnej tury nakłada 1 [ShamrockDamageUp] i 1 [PenetrateDamageUp] na wszystkich sojuszników (1 raz na turę)\n- następnej tury nakłada 1 [Reduction] na wszystkich wrogów (1 raz na turę)

193. [AI · name] 읍루
   źródło: Passive_Ego.json :: dataList[id=2060811].name ; dataList[id=2100811].name
   EN: Crying Tears
   PL: Płaczące Łzy

194. [AI · desc] 턴 종료 시, 영작오 홍루 사용 시 소모되는 E.G.O 자원(나태, 우울, 오만) 중 가장 적게 보유한 E.G.O 자원 1개를 얻음\n\n이번 전투에서 [Cianjing], [SeniorCianjing]이 감소 또는 소모된 수치 1당 피해량 +1% (최대 15%)
   źródło: Passive_Ego.json :: dataList[id=2060911].desc
   EN: Turn End: among the E.G.O resources consumed to use To Remain Oneself Hong Lu(Sloth, Gloom, Pride), gain 1 E.G.O resource of the least-owned Affinity.\n\nDeal +1% damage for every [Cianjing] or [SeniorCianjing] Stack lost or consumed in this Encounter (max 15%)
   PL: Koniec tury: spośród zasobów E.G.O zużywanych przy użyciu To Remain Oneself Hong Lu (Nieczułość, Posępność, Pycha) zyskuje 1 zasób E.G.O najmniej posiadanego Grzechu.\n\nzadaje +1% obrażeń za każde 1 skumulowane zużycie lub utratę [Cianjing] lub [SeniorCianjing] w tej walce (maks. 15%)

195. [AI · name] 시를 쓰고 술에 취하다
   źródło: Passive_Ego.json :: dataList[id=2060911].name
   EN: So is Writ, an Ode to Wine
   PL: Tak Spisana, Oda do Wina

196. [AI · summary] 턴 종료 시 E.G.O 자원 얻음\n시엔징, 상급 시엔징 감소 또는 소모 수치만큼 피해량 증가
   źródło: Passive_Ego.json :: dataList[id=2060911].summary
   EN: Turn End: gain E.G.O resources\nDeal more damage based on how much Thunderer or Higher Thunderer was lost or consumed
   PL: Koniec tury: zyskuje zasoby E.G.O\nzadaje więcej obrażeń w zależności od skumulowanego zużycia lub utraty Cianjingu lub Wyższego Cianjingu

197. [AI · desc] [Charge] 횟수 최대치 +5\n\n[Charge] 횟수 또는 특수 [Charge]을 소모하는 스킬 3(E.G.O 스킬 제외)의 피해량 +10%\n\n턴 종료 시 이번 턴에 피격되지 않았으면, 정신력 4 회복\n- 자신이 빼기 코인 기본 공격 스킬을 2개 이상 보유했으면, 대신 정신력 4 감소 (이 효과로 정신력이 -40 미만이 되지 않음)
   źródło: Passive_Ego.json :: dataList[id=2061011].desc
   EN: Max [Charge] Count +5\n\nSkill 3 (except E.G.O Skills) that consume [Charge] Count or Unique [Charge] deals +10% damage\n\nTurn End: If this unit was not hit this turn, heal 4 SP\n- If this unit has 2+ Minus Coin Base Attack Skills, lose 4 SP instead (this effect cannot reduce this unit's SP below -40)
   PL: Maks. Licznik [Charge] +5\n\n3. Umiejętność tej jednostki (poza Umiejętnościami E.G.O) zużywająca Licznik [Charge] lub Szczególne [Charge] zadaje +10% obrażeń\n\nKoniec tury: jeżeli ta jednostka nie była trafiona w tej turze, odzyskuje 4 SP\n- jeżeli ta jednostka ma 2+ Podstawowe Umiejętności Ataku z Monetą Minus, zamiast tego traci 4 SP (nie obniża SP tej jednostki poniżej -40)

198. [AI · name] 아무도 상처 받지 않는 도시
   źródło: Passive_Ego.json :: dataList[id=2061011].name
   EN: The City Where No One Can Hurt Another
   PL: Miasto, w Którym Nikogo Nie Da się Skrzywdzić

199. [AI · desc] 자신의 1.5를 초과하는 물리 내성이 1.5로 조정됨 (흐트러짐 상태 제외)\n자신이 흐트러짐 상태면, 받는 피해량 -30% (강제 흐트러짐 포함)\n\n자신의 [DespairKnightEGOMind]가 999면, '눈물로 벼려낸 검' E.G.O 스킬(각성, 침식) 사용 시 E.G.O 자원을 소모하지 않음\n\n자신을 포함한 아군이 받은 피해만큼 [DespairKnightEGOMind] 얻음 (보호막 피해 포함)\n아군 사망시 [DespairKnightEGOSword] 1 얻음 (턴당 1회)\n[DespairKnightEGOProtect]를 보유한 아군 사망 시 [DespairKnightEGOSword] 1 얻음 (턴당 1회)\n\n사망 상태인 아군 2명당 자신의 공격 레벨 +1, 방어 레벨 -1 (최대 5)
   źródło: Passive_Ego.json :: dataList[id=2061111].desc
   EN: This unit's Attack Type Resist. that are higher than 1.5 are adjusted to 1.5 (except while Staggered)\nIf this unit is Staggered, take -30% damage (including forced Staggers)\n\nAt 999 [DespairKnightEGOMind], does not consume E.G.O resource when using the "The Sword Sharpened with Tears" E.G.O Skill (both Awakening and Corrosion)\n\nGain [DespairKnightEGOMind] equal to damage taken by allies (including this unit; including Shield damage)\nOn Ally Death, gain 1 [DespairKnightEGOSword] (once per turn)\nWhen an ally that has [DespairKnightEGOProtect] is defeated, gain 1 [DespairKnightEGOSword] (once per turn)\n\nOffense Level +1 and Defense Level -1 for every 2 defeated allies (max 5)
   PL: Odporności tej jednostki na typy ataku wyższe niż 1,5 są korygowane do 1,5 (z wyłączeniem stanu Oszołomienia)\njeżeli ta jednostka jest Oszołomiona, otrzymuje -30% obrażeń (w tym wymuszone Oszołomienie)\n\nprzy 999 [DespairKnightEGOMind] użycie Umiejętności E.G.O „The Sword Sharpened with Tears” (zarówno Przebudzenia, jak i Korozji) nie zużywa zasobów E.G.O\n\nzyskuje [DespairKnightEGOMind] równe obrażeniom otrzymanym przez sojuszników, wliczając tę jednostkę (wliczając obrażenia Tarczy)\nprzy śmierci sojusznika zyskuje 1 [DespairKnightEGOSword] (1 raz na turę)\nprzy pokonaniu sojusznika posiadającego [DespairKnightEGOProtect] zyskuje 1 [DespairKnightEGOSword] (1 raz na turę)\n\nPoziom Ataku +1 i Poziom Obrony -1 za każdych 2 pokonanych sojuszników (maks. 5)

200. [AI · name] 절망속에서
   źródło: Passive_Ego.json :: dataList[id=2061111].name
   EN: From the Depths of Despair
   PL: Z Głębin Rozpaczy

201. [AI · summary] 내성 강화, 받는 피해량이 감소.
   źródło: Passive_Ego.json :: dataList[id=2061111].summary
   EN: Strengthen Resist., take less damage
   PL: Wzmocnienie odporności, zmniejszenie otrzymywanych obrażeń.

202. [AI · desc] 다른 아군이 적을 처치하면 다음 턴 시작 시 공격 위력 증가 1, 신속 1을 얻음 (최대 3)
   źródło: Passive_Ego.json :: dataList[id=2070111].desc
   EN: When another ally defeats an enemy, gain 1 [Enhancement] and 1 [Agility] at the next Turn Start (max 3)
   PL: jeżeli inny sojusznik pokonuje wroga, na początku następnej tury zyskuje 1 [Enhancement] i 1 [Agility] (maks. 3)

203. [AI · name] 오기
   źródło: Passive_Ego.json :: dataList[id=2070111].name
   EN: Vying Spirit
   PL: Zawziętość

204. [AI · desc] 적 처치 시 해당 턴의 (질투 완전 공명 수/2)만큼 충전 횟수 증가
   źródło: Passive_Ego.json :: dataList[id=2070211].desc
   EN: On Enemy Kill, gain +(the turn's Envy A-Reson. / 2) [Charge] Count
   PL: przy pokonaniu wroga zyskuje (Absolutnego Rezonansu Zawiści w tej turze / 2) Licznika [Charge]

205. [AI · name] 포효
   źródło: Passive_Ego.json :: dataList[id=2070211].name
   EN: Roar
   PL: Ryk

206. [AI · desc] 피격 시 충전 횟수를 1 소모하여 최대 체력의 2.5%만큼 체력 회복\n피격 시 체력이 40%미만인 경우 충전 횟수가 1 증가한 뒤, 체력 회복 효과가 발동됨 (충전 횟수는 턴 당 최대 10까지 증가 가능)
   źródło: Passive_Ego.json :: dataList[id=2070311].desc
   EN: When hit, consume 1 [Charge] Count to heal 2.5% HP\nAt less than 40% HP, gain +1 [Charge] Count before activating the healing effect (can gain up to 10 [Charge] Count per turn)
   PL: przy trafieniu zużywa 1 Licznika [Charge], by odzyskać 2,5% HP\nprzy trafieniu przy HP niższym niż 40% najpierw zyskuje +1 Licznika [Charge], a następnie uruchamia efekt leczenia (Licznik [Charge] może wzrosnąć maks. o 10 na turę)

207. [AI · name] 신경질적인 방전
   źródło: Passive_Ego.json :: dataList[id=2070311].name
   EN: Temperamental Discharge
   PL: Pobudliwe Wyładowanie

208. [AI · desc] 흐트러짐 상태에서 회복될 때, 최대 체력이 인격의 기본 최대 체력의 15%만큼 증가.\n이후 체력을 현재 최대 체력의 15%만큼 회복. 현재 체력이 현재 최대 체력의 30% 미만인 경우, 대신 25%만큼 회복.\n(스테이지당 최대 3회 발동. 스테이지 종료 시 최대 체력 증가가 해제되며, 해제 시점의 체력 비율에 맞게 현재 체력이 조정됨.)
   źródło: Passive_Ego.json :: dataList[id=2070411].desc
   EN: Raise Max HP equal to 15% of this Identity's base Max HP when recovering from Stagger.\nThen, heal 15% of current Max HP. If this unit has less than 30% of its current Max HP, heal 25% of current Max HP instead (3 times per Encounter. At Encounter End, revert to base Max HP. Current HP value will be adjusted to reflect the HP percentage at the time of Encounter End)
   PL: przy dochodzeniu do siebie z Oszołomienia Maks. HP tej jednostki rośnie o 15% bazowych Maks. HP Tożsamości.\nnastępnie odzyskuje 15% aktualnych Maks. HP; przy HP niższym niż 30% aktualnych Maks. HP odzyskuje zamiast tego 25%.\n(uruchamia się maks. 3 razy na walkę. na koniec walki Maks. HP wraca do wartości bazowej, a aktualne HP zostaje dostosowane do procentowego HP z chwili zakończenia walki.)

209. [AI · name] 참선
   źródło: Passive_Ego.json :: dataList[id=2070411].name
   EN: Dhyāna
   PL: Dhyāna

210. [AI · desc] 자신에게 상태 이상 또는 부정적인 효과가 있을 때, 메인 공격 대상 또는 자신을 공격하는 대상에게 긍정적인 효과가 있으면, 스킬, 코인 효과로 자신과 적에게 부여하는 화상, 출혈, 진동, 파열, 침잠 위력 +1, 스킬, 코인 효과로 자신이 얻는 호흡, 충전 횟수 +1
   źródło: Passive_Ego.json :: dataList[id=2070511].desc
   EN: When this unit has a status effect or a negative effect, and if the main target or the attacker has a positive effect:\n- Inflict +1 more [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] Potency to self and enemies with Skill effects or Coin effects\n- Gain +1 more [Breath] and [Charge] Count with Skill effects or Coin effects
   PL: gdy ta jednostka ma stan lub negatywny efekt, a główny cel ataku lub atakujący tę jednostkę ma pozytywny efekt:\n- efekty Umiejętności i Monety nakładają +1 więcej Siły Podpalenia, Krwawienia, Wstrząsu, Rozdarcia i Zatonięcia na tę jednostkę i wrogów\n- efekty Umiejętności i Monety dają +1 więcej Licznika [Breath] i [Charge] tej jednostce

211. [AI · name] 무한한 증오
   źródło: Passive_Ego.json :: dataList[id=2070511].name
   EN: Infinite Hatred
   PL: Nieskończona Nienawiść

212. [AI · desc] - 전투 시작 시 자신의 스킬을 포함한 공명 중 가장 높은 공명이 4 이상이 되었다면, 자신과 공명에 포함된 모든 아군에게 [AttackUp] 3, [DefenseUp] 3 부여\n- 해당 공명이 완전 공명이면, 추가 2 부여
   źródło: Passive_Ego.json :: dataList[id=2070611].desc
   EN: - Combat Start: At 4+ highest Reson. that includes this unit's Skills, apply 3 [AttackUp] and 3 [DefenseUp] to self and all allies who were a part of that Reson.\n- If the said Reson. was an A-Reson., apply 2 additional [AttackUp] and [DefenseUp]
   PL: - Początek walki: przy 4+ najwyższego Rezonansu, w którym uczestniczyły Umiejętności tej jednostki, nakłada 3 [AttackUp] i 3 [DefenseUp] na tę jednostkę i wszystkich sojuszników uczestniczących w tym Rezonansie\n- jeżeli ten Rezonans był Rezonansem Absolutnym, nakłada dodatkowo po 2 [AttackUp] i [DefenseUp]

213. [AI · name] 구속의 사슬
   źródło: Passive_Ego.json :: dataList[id=2070611].name
   EN: Chains of Binding
   PL: Łańcuchy Uwiązania

214. [AI · desc] 전투 시작 시 최대 공명이 3 이상이면, [Breath] 3 얻음.
   źródło: Passive_Ego.json :: dataList[id=2070711].desc
   EN: Combat Start: At 3+ highest Reson., gain 3 [Breath].
   PL: Początek walki: przy najwyższym Rezonansie 3+ zyskuje 3 [Breath].

215. [AI · name] 뭉개진 펜던트
   źródło: Passive_Ego.json :: dataList[id=2070711].name
   EN: Crushed Pendant
   PL: Zmiażdżony Wisiorek

216. [AI · desc] 스킬, 코인, 패시브 효과로 [VibrationExplosion]이 발생한 적에게 이번 턴에 [Vulnerable] 1 부여 (적 1명 당 턴 당 1회 발동).\n- 진동 폭발 시 [Vulnerable]을 부여하는 E.G.O 기프트와 중첩하여 발동되지 않음. (해당 기프트가 강화 상태인 경우, 이 효과의 값을 차감한 뒤 부여됨.)
   źródło: Passive_Ego.json :: dataList[id=2070811].desc
   EN: Inflict [Vulnerable] this turn on enemies who were hit by [VibrationExplosion] from Skill, Coin, or Passive effects.\n- Does not stack with E.G.O Gifts that inflict [Vulnerable] upon triggering [VibrationExplosion]. (If the said E.G.O Gifts have been enhanced, subtract this effect's value from the final value before inflicting it.)
   PL: [Vulnerable] nakłada się w tej turze na wrogów, na których [VibrationExplosion] został wyzwolony przez efekty Umiejętności, Monety lub Pasywu.\n(1 raz na turę na wroga)\n- nie kumuluje się z Prezentami E.G.O nakładającymi [Vulnerable] przy wyzwoleniu [VibrationExplosion]. (jeżeli ten Prezent jest w stanie wzmocnionym, jego wartość jest najpierw odejmowana od nakładanej wartości.)

217. [AI · name] 망가진 종
   źródło: Passive_Ego.json :: dataList[id=2070811].name
   EN: Broken Bell
   PL: Zbity Dzwon

218. [AI · summary] [VibrationExplosion]시 [Vulnerable] 1 부여
   źródło: Passive_Ego.json :: dataList[id=2070811].summary
   EN: Inflict 1 [Vulnerable] upon triggering [VibrationExplosion]
   PL: nakłada 1 [Vulnerable] przy wyzwoleniu [VibrationExplosion]

219. [AI · desc] 자신이 [Combustion] 위력 또는 특수 화상을 부여하는 스킬 또는 질투 속성 스킬을 사용하여 적에게 적중 시, 대상에게 해당 스킬의 코인 수 절반만큼 추가로 [Combustion] 위력 부여\n(소수점 올림, 턴당 3회)
   źródło: Passive_Ego.json :: dataList[id=2070911].desc
   EN: On Hit with Skills that apply [Combustion] Potency or 'Unique Burn[TabExplain]', or On Hit with Envy Skills: Inflict additional [Combustion] Potency on target by half of the Skill's total Coins (rounded up; max 3 times per turn)
   PL: przy trafieniu wroga Umiejętnością nakładającą Siłę [Combustion] lub Szczególne Podpalenie[TabExplain] albo Umiejętnością Grzechu Zawiści, nakłada dodatkowo Siłę [Combustion] równą połowie liczby Monet tej Umiejętności na cel\n(zaokrąglone w górę, 3 razy na turę)

220. [AI · name] 회로 연결
   źródło: Passive_Ego.json :: dataList[id=2070911].name
   EN: Circuit Wiring
   PL: Instalacja Obwodu

221. [AI · desc] 승률이 우세인 합 진행 시 합 위력 +2. 승률이 불리인 합 진행 시 합 위력 -2
   źródło: Passive_Ego.json :: dataList[id=2080111].desc
   EN: In a Clash:\n- If win rate is Favored or above, Clash Power +2\n- If win rate is Struggling or below, Clash Power -2
   PL: jeżeli szansa wygranej Walki jest korzystna lub lepsza, Moc Walce +2. jeżeli szansa wygranej Walki jest niekorzystna lub gorsza, Moc Walce -2

222. [AI · name] 강박
   źródło: Passive_Ego.json :: dataList[id=2080111].name
   EN: Compulsion
   PL: Kompulsja

223. [AI · desc] 합 승리 시 분홍 리본 1 부여
   źródło: Passive_Ego.json :: dataList[id=2080211].desc
   EN: On Clash Win, inflict 1 [PinkRibbon_Ishmael]
   PL: przy wygranej Walce nakłada 1 [PinkRibbon_Ishmael]

224. [AI · name] 분홍 리본
   źródło: Passive_Ego.json :: dataList[id=2080211].name
   EN: Pink Ribbons
   PL: Różowa Wstążka

225. [AI · desc] [Combustion]이 부여된 적에게 공격 적중 시 무작위 적 3 명에게 화상 1 부여
   źródło: Passive_Ego.json :: dataList[id=2080311].desc
   EN: On hit, if the target has [Combustion], inflict 1 [Combustion] on 3 random enemies
   PL: przy trafieniu, jeżeli cel ma [Combustion], nakłada 1 Podpalenia na 3 losowych wrogów

226. [AI · name] 흩날리는 불꽃
   źródło: Passive_Ego.json :: dataList[id=2080311].name
   EN: Shower of Fire
   PL: Sypiący się Ogień

227. [AI · desc] 공격하는 대상의 체력이 30% 미만일 때 분노 속성 스킬의 피해량 + 20%
   źródło: Passive_Ego.json :: dataList[id=2080411].desc
   EN: When attacking a target that has less than 30% HP, Wrath Skills deal +20% damage
   PL: przy atakowaniu celu z HP niższym niż 30% Umiejętności Grzechu Gniewu zadają +20% obrażeń

228. [AI · name] 환호 속 숨통 끊기
   źródło: Passive_Ego.json :: dataList[id=2080411].name
   EN: Slaying Amid Cheers
   PL: Duszenie Wśród Owacji

229. [AI · desc] 턴 종료 시 자신을 제외한 체력이 가장 낮은 아군 1명에게 침잠 5를 부여하고, 다음 턴에 신속 1, 공격 레벨 증가 3 부여
   źródło: Passive_Ego.json :: dataList[id=2080511].desc
   EN: At the end of the turn, inflict 5 [Sinking] to 1 other ally with the lowest HP; Apply 1 [Agility] and 3 [AttackUp] next turn
   PL: na koniec tury nakłada 5 Zatonięcia na 1 innego sojusznika z najniższym HP, a następnej tury nakłada 1 [Agility] i 3 [AttackUp]

230. [AI · name] 무모한 항해
   źródło: Passive_Ego.json :: dataList[id=2080511].name
   EN: Temeritous Voyage
   PL: Nieustraszona Żegluga

231. [AI · desc] 스킬 사용 시 메인 타겟이 이번 턴에 체력 피해를 받아 체력이 감소한 상태면, 적중시 자신의 체력이 최대인 경우, 피해량이 5 ~ 10% 증가하고, 자신의 체력이 감소한 상태인 경우, 체력을 2 ~ 5 회복. (턴 당 7회 발동)
   źródło: Passive_Ego.json :: dataList[id=2080611].desc
   EN: If the main target took HP damage this turn and isn't at max HP at Skill Use:\nOn Hit,\n- When this unit is at max HP, deal +5~+10% damage.\n- When this unit isn't at max HP, heal 2~5 HP. \n(7 times per turn)
   PL: przy użyciu Umiejętności jeżeli główny cel otrzymał w tej turze obrażenia HP i ma HP poniżej maksimum:\nprzy trafieniu\n- przy pełnym HP tej jednostki zadaje +5~+10% obrażeń.\n- jeżeli HP tej jednostki nie jest pełne, odzyskuje 2~5 HP.\n(7 razy na turę)

232. [AI · name] 식탐
   źródło: Passive_Ego.json :: dataList[id=2080611].name
   EN: Gluttony
   PL: Żarłoczność

233. [AI · summary] 대상의 체력이 감소했으면, 적중시 피해량 증가 또는 체력 회복
   źródło: Passive_Ego.json :: dataList[id=2080611].summary
   EN: If the target isn't at max HP, deal more damage On Hit or heal HP On Hit
   PL: jeżeli HP celu jest poniżej maksimum, przy trafieniu zadaje więcej obrażeń lub odzyskuje HP

234. [AI · desc] 대상에게 [UninvitedGuestPersonality] 또는 패닉 유형 변경 효과가 있으면, 합 위력 +1.\n해당 대상에게 공격 적중시 정신력이 가장 낮은 아군 1명의 정신력 5 회복. (턴 당 1회)
   źródło: Passive_Ego.json :: dataList[id=2080711].desc
   EN: If the target has [UninvitedGuestPersonality] or any of the Panic Type changing effects, Clash Power +1.\nOn Hit against the said target, heal 1 ally with the least SP for 5 SP. (once per turn)
   PL: jeżeli cel ma [UninvitedGuestPersonality] lub efekt zmiany typu Paniki, Moc Walce +1.\nprzy trafieniu w ten cel odzyskuje 5 SP dla 1 sojusznika z najniższym SP. (1 raz na turę)

235. [AI · name] 불청객 맞이
   źródło: Passive_Ego.json :: dataList[id=2080711].name
   EN: Interloper Reception
   PL: Powitanie Natręta

236. [AI · desc] 아군이 스킬, 코인 효과로 얻는 [Vibration] 횟수의 값 +1 (턴 당 2회 발동)\n- 아군의 공격 대상이 흐트러짐, 사기저하, 패닉 상태면 대신 +2\n- 동일한 효과를 갖는 E.G.O 기프트와 중첩하여 발동되지 않음.
   źródło: Passive_Ego.json :: dataList[id=2080811].desc
   EN: Allies gain +1 more [Vibration] Count from Skill or Coin effects (2 times per turn)\n- If the ally's target is in Staggered, Low Morale, or Panic states, gain +2 more instead\n- Effect does not stack with E.G.O Gifts of an identical effect.
   PL: sojusznicy zyskują +1 więcej Licznika [Vibration] z efektów Umiejętności lub Monety (2 razy na turę)\n- jeżeli cel ataku sojusznika jest Oszołomiony, z Niskim Moral lub w Panice, zamiast tego +2\n- nie kumuluje się z Prezentem E.G.O o identycznym efekcie.

237. [AI · name] 어둠 속 시선
   źródło: Passive_Ego.json :: dataList[id=2080811].name
   EN: A Gaze in the Shadows
   PL: Spojrzenie w Cieniu

238. [AI · desc] 자신의 공격 스킬로 [Sinking] 위력, [Sinking] 횟수 또는 특수 침잠을 부여할 때마다, 다음 턴에 [AttackUp] 1 얻음 (최대 2)\n- 완전 공명 수가 3 이상이면, 위 효과를 대신하여, 다음 턴에 [AttackUp] 1 얻음 (최대 3)
   źródło: Passive_Ego.json :: dataList[id=2080911].desc
   EN: Whenever this unit inflicts [Sinking] Potency, [Sinking] Count, or 'Unique Sinking' using its Attack Skills, gain 1 [AttackUp] next turn (max 2)\n- At 3+ A-Reson., with the same conditionals, gain 1 [AttackUp] next turn instead (max 3)
   PL: za każdym razem, gdy ta jednostka nakłada Siłę [Sinking], Licznik [Sinking] lub Szczególne Zatonięcie swoimi Umiejętnościami Ataku, następnej tury zyskuje 1 [AttackUp] (maks. 2)\n- przy Rezonansie Absolutnym 3+ przy tym samym warunku zamiast tego zyskuje 1 [AttackUp] (maks. 3)

239. [AI · name] 고독반살
   źródło: Passive_Ego.json :: dataList[id=2080911].name
   EN: Reversal Death by Gu Poison
   PL: Śmierć przez Gu-Oswojoną Odwrotnie

240. [AI · desc] - 전투 시작 시 적이 1명만 있으면, 조작 패널에서 가장 왼쪽에 있는 자신의 공격 스킬 합 위력 +1, 합 승리 후 적중시 피해량 +11.5% (E.G.O 스킬 포함)\n- 복귀, 대기 해제한 턴 동안 자신의 속도 최솟값, 최댓값 +1, 합 위력 +1
   źródło: Passive_Ego.json :: dataList[id=2081011].desc
   EN: - Combat Start: if there is just a single enemy, this unit's leftmost Attack Skill on the Dashboard gains Clash Power +1, and deals +11.5% damage on Hit after Clash Win (including E.G.O Skills)\n- For the turns in which this unit Returned or Substituted in: Min & Max Speed +1, Clash Power +1
   PL: - na początku Walki jeżeli jest tylko 1 wróg, skrajna lewa Umiejętność Ataku tej jednostki na Pulpicie zyskuje Moc Walce +1, a przy trafieniu po wygranej Walce zadaje +11.5% obrażeń (wliczając Umiejętności E.G.O)\n- w turach, w których ta jednostka Wróciła na pole lub Zastąpiła inną jednostkę: Min. i Maks. Szybkość +1, Moc Walce +1

241. [AI · name] 심해의 춤
   źródło: Passive_Ego.json :: dataList[id=2081011].name
   EN: Abyssal Dance
   PL: Abisalny Taniec

242. [AI · desc] 정신력 회복 효율 +1, 정신력 감소 효율 -1
   źródło: Passive_Ego.json :: dataList[id=2090111].desc
   EN: +1 [MentalSystemResultIncrease_Typo], -1 [MentalSystemResultDecrease_Typo]
   PL: +1 [MentalSystemResultIncrease_Typo], -1 [MentalSystemResultDecrease_Typo]

243. [AI · name] 단절
   źródło: Passive_Ego.json :: dataList[id=2090111].name
   EN: Severance
   PL: Severance

244. [AI · desc] [Combustion]이 부여된 적 처치 시 최대 체력의 (분노 완전 공명 수)% 만큼 체력 회복
   źródło: Passive_Ego.json :: dataList[id=2090211].desc
   EN: After defeating an enemy that has [Combustion], heal (Wrath A-Reson.)% HP
   PL: po pokonaniu wroga z [Combustion] odzyskuje HP równe (Rezonansowi Absolutnemu Gniewu)% Maks. HP

245. [AI · name] 불씨
   źródło: Passive_Ego.json :: dataList[id=2090211].name ; dataList[id=2090212].name
   EN: Spark of Flame
   PL: Ognik

246. [AI · desc] <style="highlight">전투 시작 시 분노 완전 공명이 발동했으면, 합 승리 시 메인 타겟에게 [CrimsonTakeDamageUp] 1 부여 (턴당 1회)</style>\n\n[Combustion]이 부여된 적 처치 시 최대 체력의 <style="highlight">(분노 공명 수)</style>% 만큼 체력 회복 <style="highlight">(최대 12%)</style>
   źródło: Passive_Ego.json :: dataList[id=2090212].desc
   EN: <style="highlight">Combat Start: If Wrath A-Reson. was activated, inflict 1 [CrimsonTakeDamageUp] on the main target on Clash Win (once per turn)</style>\n\nAfter defeating an enemy that has [Combustion], heal <style="highlight">(Wrath Reson.)</style>% HP <style="highlight">(max 12%)</style>
   PL: <style="highlight">na początku Walki jeżeli został aktywowany Rezonans Absolutny Gniewu, przy wygranej Walce nakłada 1 [CrimsonTakeDamageUp] na główny cel (1 raz na turę)</style>\n\npo pokonaniu wroga z [Combustion] odzyskuje HP równe <style="highlight">(Rezonansowi Gniewu)</style>% Maks. HP <style="highlight">(maks. 12%)</style>

247. [AI · summary] [CrimsonTakeDamageUp] 부여\n조건 만족 시 일정 체력 회복
   źródło: Passive_Ego.json :: dataList[id=2090212].summary
   EN: Inflict [CrimsonTakeDamageUp]\nHeal HP when conditions are met
   PL: nakłada [CrimsonTakeDamageUp]\nodzyskuje HP po spełnieniu warunków

248. [AI · desc] [Sinking]이 5 이상 부여된 적에게 공격 적중 시 다음 턴에 속박, 공격 위력 감소 1 부여\n(적 1명 당 최대 3)
   źródło: Passive_Ego.json :: dataList[id=2090311].desc
   EN: On hit, if the target has 5+ [Sinking], inflict 1 [Binding] and [Reduction] next turn\n(3 times per unit)
   PL: przy trafieniu wroga, na którego nałożono 5+ [Sinking], następnej tury nakłada 1 [Binding] i 1 [Reduction]\n(3 razy na wroga)

249. [AI · name] 추위
   źródło: Passive_Ego.json :: dataList[id=2090311].name
   EN: Coldness
   PL: Zimno

250. [AI · desc] 관통 속성 스킬로 앞면 적중 시 속박 1 부여 (턴 당 최대 2회)
   źródło: Passive_Ego.json :: dataList[id=2090411].desc
   EN: On Heads Hit with a Pierce Skill, inflict 1 [Binding] (2 times per turn)
   PL: przy trafieniu Monetą na Wierzch Umiejętnością Kłucia nakłada 1 [Binding] (maks. 2 razy na turę)

251. [AI · name] 끈적거리는 오물
   źródło: Passive_Ego.json :: dataList[id=2090411].name
   EN: Sticky Filth
   PL: Lepka Brud

252. [AI · desc] 적이 흐트러짐 상태에 빠질 때마다 아군 중 현재 체력 비율이 가장 낮은 아군 1명이 해당 캐릭터의 최대 체력의 4%만큼 체력을 회복 (턴 당 1회 발동)
   źródło: Passive_Ego.json :: dataList[id=2090511].desc
   EN: Whenever an enemy is Staggered, the ally with the least HP percentage heals 4% of their Max HP. (Once per turn)
   PL: za każdym Oszołomieniem wroga sojusznik z najniższym aktualnym procentem HP odzyskuje HP równe 4% Maks. HP tego sojusznika (1 raz na turę)

253. [AI · name] 하늘의 선고
   źródło: Passive_Ego.json :: dataList[id=2090511].name
   EN: Sentencing from Above
   PL: Wyrok z Niebios

254. [AI · desc] 자신의 스킬 패널에서 가장 왼쪽에 위치한 스킬의 [Laceration] 위력 부여량이 2배로 증가 (턴 당 1회 적용)
   źródło: Passive_Ego.json :: dataList[id=2090611].desc
   EN: This unit's leftmost Skill on the Dashboard inflicts double the [Laceration] Potency (once per turn)
   PL: skrajna lewa Umiejętność tej jednostki na Pulpicie nakłada 2 razy większą Siłę [Laceration] (1 raz na turę)

255. [AI · name] 집착
   źródło: Passive_Ego.json :: dataList[id=2090611].name
   EN: Obsession
   PL: Obsesja

256. [AI · summary] 스킬의 [Laceration] 위력 부여량 2배 증가
   źródło: Passive_Ego.json :: dataList[id=2090611].summary
   EN: This Skill Inflicts x2 [Laceration] Potency
   PL: ta Umiejętność nakłada 2 razy większą Siłę [Laceration]

257. [AI · desc] 기본 공격 스킬을 사용하여 적에게 [Laceration] 또는 특수 출혈을 부여할 경우, [DefenseDown] 1 부여 (턴 당 1회)\n- 대상 적이 [Laceration] 또는 특수 출혈을 보유하였다면 [Laceration] 2 추가로 부여 (턴 당 1회)\n\n자신을 포함한 아군이 적에게 스킬로 직접적인 체력 피해를 받은 경우, 대상 적에게 [Curse] 1 부여 (턴 당 2회)
   źródło: Passive_Ego.json :: dataList[id=2090711].desc
   EN: When inflicting [Laceration] or 'Unique Bleed' against an enemy with Base Attack Skills, inflict 1 [DefenseDown] (once per turn)\n- If the target has [Laceration] or 'Unique Bleed', inflict additional 2 [Laceration] (once per turn)\n\nIf an ally, including this unit, takes direct HP damage from the enemy, inflict 1 [Curse] against the target enemy (2 times per turn)
   PL: przy nakładaniu [Laceration] lub Szczególnego Krwawienia na wroga Podstawową Umiejętnością Ataku, nakłada 1 [DefenseDown] (1 raz na turę)\n- jeżeli cel ma [Laceration] lub Szczególne Krwawienie, dodatkowo nakłada 2 [Laceration] (1 raz na turę)\n\njeżeli sojusznik, wliczając tę jednostkę, otrzymał bezpośrednie obrażenia HP od wroga, nakłada 1 [Curse] na tego wroga (2 razy na turę)

258. [AI · name] 가슴에 박힌 쇠말뚝
   źródło: Passive_Ego.json :: dataList[id=2090711].name
   EN: Iron Stake against the Heart
   PL: Żelazny Pal wbity w Serce

259. [AI · desc] [Combustion] 횟수가 10 이상인 대상 사망 시 모든 적에게 대상의 [Combustion] 횟수를 나누어 부여하고, 자신의 정신력 8 회복 (집중 전투인 경우 모든 부위에 나누어 부여. 대상당 최대 부여량: 3, 턴 당 2회 발동)\n- 자신의 정신력이 최대치면, 대신 정신력이 가장 낮은 아군 1명 정신력 5 회복
   źródło: Passive_Ego.json :: dataList[id=2090811].desc
   EN: When a target that has 10+ [Combustion] Count is defeated, inflict the [Combustion] Count on target between all enemies and heal 8 SP on self (in Focused Encounters, between all Parts; 3 max per target, 2 times per turn)\n- At max SP, heal 5 SP for 1 ally that has the least SP instead
   PL: po pokonaniu celu posiadającego 10+ Licznika [Combustion] rozdziela Licznik [Combustion] celu między wszystkich wrogów i odzyskuje 8 SP (w walkach skupionych rozdziela między wszystkie Części; maks. 3 na cel, uruchamia się 2 razy na turę)\n- przy maksymalnym SP zamiast tego odzyskuje 5 SP dla 1 sojusznika z najniższym SP

260. [AI · name] 작열유희
   źródło: Passive_Ego.json :: dataList[id=2090811].name
   EN: Blazing Amusement
   PL: Płonąca Rozrywka

261. [AI · desc] 조작 패널에서 가장 왼쪽에 장착한 자신의 기본 공격 스킬이\n분노 또는 색욕 속성 스킬이면,\n해당 스킬로 메인 타겟에게 입힌 피해량의 30%만큼\n무작위 적 1명에게 공격 종료시 해당 스킬 죄악 속성 피해를 입힘 (최대 피해 30, 집중 전투의 경우, 부위로 판정)\n\n위 효과로 최대 피해를 입혔으면 다음 턴에 해당 죄악 속성 <noparse>피해량 증가</noparse> 1 얻고 2턴 동안 위 효과가 발동되지 않음
   źródło: Passive_Ego.json :: dataList[id=2090911].desc
   EN: If this unit's leftmost Base Attack Skill on the Dashboard is a Wrath or a Lust Skill, at Attack End, deal 30% of the damage dealt against the main target with that Skill as its corresponding Affinity damage to a random enemy (max 30 damage; for Focused Encounters, a Part)\n\nIf this unit dealt the maximum possible damage with the above effect, gain 1 Affinity DMG Up for the corresponding Affinity next turn, and disable the above effect from triggering for 2 turns
   PL: jeżeli skrajna lewa Podstawowa Umiejętność Ataku tej jednostki na Pulpicie jest Umiejętnością Gniewu lub Żądzy, na koniec ataku zadaje 1 losowemu wrogowi 30% obrażeń zadanych głównemu celowi tą Umiejętnością jako obrażenia odpowiadającego Grzechu (maks. 30 obrażeń; w walkach skupionych per Część)\n\njeżeli tym efektem zadała maksymalne możliwe obrażenia, następnej tury zyskuje 1 zwiększenia zadawanych obrażeń odpowiadającego Grzechu, a powyższy efekt nie może się uruchomić przez 2 tury

262. [AI · name] 나방과 나비의 차이
   źródło: Passive_Ego.json :: dataList[id=2090911].name
   EN: What Distinguishes Moths from Butterflies
   PL: Czym Ćmy Różnią się od Motyli

263. [AI · desc] [Breath] 위력 또는 횟수를 얻을 때, 자신의 [Breath] 횟수 1 증가 (턴당 2회)\n\n자신이 [PersonalityBreath] 또는 [PersonalityVibration]이면, 기본 공격 가중치가 1이거나 [WideAreaRampage]인 기본 스킬로 가하는 피해량 +10%\n\n공격 종료 시 대상이 흐트러짐 상태거나 사망했으면, 다음 턴에 대상이 보유한 [Vibration] 위력의 1/3만큼을 다른 무작위 적들에게 나누어 부여 (소수점 올림, 집중 전투면, 부위로 판정)\n- 이 효과는 E.G.O 기프트 거울 촉각 공감각 효과와 중첩되어 발동하지 않음
   źródło: Passive_Ego.json :: dataList[id=2091011].desc
   EN: When this unit gains [Breath] Potency or Count, gain +1 [Breath] Count (2 times per turn)\n\nIf this unit is a [PersonalityBreath] or a [PersonalityVibration], Base Skills that have 1 base Atk Weight or are [WideAreaRampage] deal +10% damage\n\nAt Attack End, if target is Staggered or defeated, randomly inflict 1/3 of [Vibration] Potency on target between other random enemies next turn (rounded up; for Focused Encounters, Parts)\n- This effect does not stack with the effects of the E.G.O Gift "Mirror Tactile Synaesthesia"
   PL: gdy ta jednostka zyskuje Siłę lub Licznik [Breath], zyskuje +1 Licznika [Breath] (2 razy na turę)\n\njeżeli ta jednostka jest [PersonalityBreath] lub [PersonalityVibration], Podstawowe Umiejętności z bazową Wagą Ataku 1 lub typu [WideAreaRampage] zadają +10% obrażeń\n\nna koniec ataku jeżeli cel jest Oszołomiony lub pokonany, następnej tury rozdziela 1/3 Siły [Vibration] celu między innych losowych wrogów (zaokrąglone w górę; w walkach skupionych per Część)\n- nie kumuluje się z efektami Prezentu E.G.O „Lustrzana Dotykowa Synestezja”

264. [AI · name] 분열된 촉각
   źródło: Passive_Ego.json :: dataList[id=2091011].name
   EN: Schismatic Stereognosis
   PL: Rozłamowa Stereognozja

265. [AI · desc] 한 스킬에서 공격 적중 시 이전에 판정한 코인과 다른 면의 코인 나오면 정신력 -5, 이번 턴에 피해량 증가 1을 얻음 (턴 당 최대 3회)
   źródło: Passive_Ego.json :: dataList[id=2100111].desc
   EN: If a Coin hits with a different side from the previous Coin of the same Skill, lose 5 SP and gain 1 [AttackDmgUp] this turn (3 times per turn)
   PL: przy trafieniu Monetą inną stroną niż poprzednia Moneta tej samej Umiejętności, traci 5 SP i w tej turze zyskuje 1 [AttackDmgUp] (maks. 3 razy na turę)

266. [AI · name] 불안정
   źródło: Passive_Ego.json :: dataList[id=2100111].name
   EN: Unstable
   PL: Niestabilność

267. [AI · desc] 공격, 반격 스킬로 적 처치 시 처치한 스킬의 E.G.O 자원을 5개 획득
   źródło: Passive_Ego.json :: dataList[id=2100211].desc
   EN: After defeating an enemy with an attack or counter skill, gain 5 E.G.O resources of that skill’s Affinity.
   PL: po pokonaniu wroga Umiejętnością Ataku lub Kontry, zyskuje 5 zasobów E.G.O odpowiadających Grzechowi tej Umiejętności.

268. [AI · name] 산제물 의식
   źródło: Passive_Ego.json :: dataList[id=2100211].name
   EN: Live Offering
   PL: Żywa Ofiara

269. [AI · desc] 뒷면 적중 시 대상이 적인 경우, 화상 1 부여
   źródło: Passive_Ego.json :: dataList[id=2100311].desc
   EN: On Tails Hit, inflict 1 [Combustion] if target is an enemy
   PL: przy trafieniu Reszką, jeżeli celem jest wróg, nakłada 1 Podpalenia

270. [AI · name] 스튜 분출
   źródło: Passive_Ego.json :: dataList[id=2100311].name ; dataList[id=2100312].name
   EN: Stew Spewage
   PL: Wyrzut Gulaszu

271. [AI · desc] 뒷면 적중 시 대상이 적인 경우, [Combustion] 1 부여\n\n<style="highlight">적에게 [Combustion] 위력 또는 횟수를 부여하는 기본 공격 스킬 사용 시\n\n- 더하기 코인 스킬이면\n· 정신력이 40 미만이면, 정신력 4 회복\n· 정신력이 40 이상이면, 피해량 +10%\n\n- 빼기 코인 스킬이면\n· 정신력이 -25 초과면, 정신력 4 감소 (이 효과로 정신력이 -40미만으로 내려가지 않음)\n· 정신력이 -25 이하면, 피해량 +10%</style>
   źródło: Passive_Ego.json :: dataList[id=2100312].desc
   EN: On Tails Hit, inflict 1 [Combustion] if target is an enemy\n\n<style="highlight">When using Base Attack Skills that inflict [Combustion] Potency or Count against enemies,\n\n- For Plus Coin Skills:\n· At lower than 40 SP, heal 4 SP\n· At 40 or higher SP, deal +10% damage\n\n- For Minus Coin Skills:\n· At higher than -25 SP, lose 4 SP (this effect cannot reduce this unit's SP below -40)\n· At -25 or lower SP, deal +10% damage</style>
   PL: przy trafieniu Reszką, jeżeli celem jest wróg, nakłada 1 [Combustion]\n\n<style="highlight">przy użyciu Podstawowych Umiejętności Ataku nakładających Siłę lub Licznik [Combustion] na wrogów,\n\n- dla Umiejętności z Monetą Plus:\n· przy SP niższym niż 40 odzyskuje 4 SP\n· przy SP 40 lub wyższym zadaje +10% obrażeń\n\n- dla Umiejętności z Monetą Minus:\n· przy SP wyższym niż -25 traci 4 SP (ten efekt nie obniża SP tej jednostki poniżej -40)\n· przy SP -25 lub niższym zadaje +10% obrażeń</style>

272. [AI · summary] 뒷면 적중시 [Combustion] 부여, 정신력 회복 및 감소 또는 <noparse>피해량 증가</noparse>
   źródło: Passive_Ego.json :: dataList[id=2100312].summary
   EN: On Tails Hit, inflict [Combustion] on target. Heal or lose SP on self; or deal more damage
   PL: przy trafieniu Reszką nakłada [Combustion] na cel. odzyskuje lub traci SP; albo zadaje więcej obrażeń

273. [AI · desc] 전투 시작 시 자신을 메인 타겟으로 공격하는 대상을 처치하면, 자신의 체력을 최대 체력의 (3 + (탐식 완전 공명 수))% 만큼 회복
   źródło: Passive_Ego.json :: dataList[id=2100411].desc
   EN: After defeating an enemy that main-targets this unit at Combat Start, heal (3 + (Gluttony A-Reson.))% HP
   PL: po pokonaniu wroga atakującego tę jednostkę jako cel główny, na początku walki leczy HP o (3 + (Rezonans Absolutny Obżarstwa))% Maks. HP

274. [AI · name] 미끼 요정
   źródło: Passive_Ego.json :: dataList[id=2100411].name
   EN: Fairy Lure
   PL: Wabik Wróżek

275. [AI · desc] 색욕 속성 스킬의 앞면 적중 시 자신과 대상에게 정신력 피해 4를 입힘.\n(정신력이 없는 대상에게는 정신력 피해가 적용되지 않음)\n색욕 속성 스킬로 처치 시 색욕 E.G.O 자원을 5개 획득
   źródło: Passive_Ego.json :: dataList[id=2100511].desc
   EN: On Heads Hit with a Lust affinity Skill, lower this unit and the target's SP by 4.\n(Does not work against targets that are Non-SP Units)\nGain 5 Lust E.G.O resources On Kill with a Lust affinity Skill
   PL: przy trafieniu Orłem Umiejętnością Żądzy, zadaje 4 obrażeń SP sobie i celowi.\n(nie działa wobec celów będących jednostkami bez SP)\npo pokonaniu wroga Umiejętnością Żądzy, zyskuje 5 zasobów E.G.O Żądzy

276. [AI · name] 파멸의 예언
   źródło: Passive_Ego.json :: dataList[id=2100511].name
   EN: Prophecy of Ruin
   PL: Proroctwo Zagłady

277. [AI · desc] 턴 시작 시 자신에게 보호막이 적용 중일 때, [Protection] 1 얻음\n자신에게 [ShieldManagerCryingToad]이 적용 중일 때, [Protection] 1 추가로 얻음
   źródło: Passive_Ego.json :: dataList[id=2100611].desc
   EN: Turn Start: If this unit has Shield, gain 1 [Protection]\nIf this unit is under [ShieldManagerCryingToad]'s effect, gain 1 additional [Protection]
   PL: na początku tury, gdy na tej jednostce działa Tarcza, zyskuje 1 [Protection]\ngdy na tej jednostce działa [ShieldManagerCryingToad], dodatkowo zyskuje 1 [Protection]

278. [AI · name] 눈물막
   źródło: Passive_Ego.json :: dataList[id=2100611].name
   EN: Tear Film
   PL: Błona Łez

279. [AI · summary] 보호막 적용 중일 때, [Protection] 1 얻음\n[ShieldManagerCryingToad] 적용 중일 때, [Protection] 1 얻음
   źródło: Passive_Ego.json :: dataList[id=2100611].summary
   EN: If this unit has Shield, gain 1 [Protection]\nIf [ShieldManagerCryingToad] is active, gain 1 [Protection]
   PL: gdy na tej jednostce działa Tarcza, zyskuje 1 [Protection]\ngdy działa [ShieldManagerCryingToad], zyskuje 1 [Protection]

280. [AI · desc] 전투 시작 시 자신에게 부정적인 효과가 부여되어 있으면 [ParryingResultUp] 1, [Endurance] 1 얻음\n- 자신에게 부여된 부정적 효과 3개당 [Protection] 1 얻음 (최대 2)
   źródło: Passive_Ego.json :: dataList[id=2100711].desc
   EN: Combat Start: if this unit has a negative effect, gain 1 [ParryingResultUp] and 1 [Endurance]\n- Gain 1 [Protection] for every 3 negative effect on self (max 2)
   PL: Początek walki: jeżeli ta jednostka ma nałożony negatywny efekt, zyskuje 1 [ParryingResultUp] i 1 [Endurance]\n- zyskuje 1 [Protection] za każde 3 negatywnych efektów na sobie (maks. 2)

281. [AI · name] 눌어붙은 가죽
   źródło: Passive_Ego.json :: dataList[id=2100711].name
   EN: Grimy Hide
   PL: Zaskorupiona Skóra

282. [AI · desc] - 턴 종료시, 이번 턴에 자신이 부정적인 효과를 보유했거나 자신의 체력이나 정신력이 감소했으면 정신력 5 회복.\n- 아군이나 자신이 사망한 경우 다음 턴에 모든 적에게 [Vulnerable] 1 부여 (턴 당 최대 1회)
   źródło: Passive_Ego.json :: dataList[id=2100811].desc
   EN: - Turn End: If this unit had a negative effect or lost its HP or SP, heal 5 SP.\n- If this unit or an ally is defeated, inflict 1 [Vulnerable] to all enemies next turn (once per turn)
   PL: - na koniec tury, jeżeli ta jednostka miała negatywny efekt albo straciła HP lub SP, odzyskuje 5 SP.\n- jeżeli ta jednostka lub sojusznik został pokonany, następnej tury nakłada 1 [Vulnerable] na wszystkich wrogów (maks. 1 raz na turę)

283. [AI · desc] 턴 시작 시 [ThatIsRhythm] 2 얻음\n\n대상 처치 시 자신의 체력을 최대 체력의 5%만큼 회복하고, 자신의 정신력 5 회복 (턴당 1회)\n- E.G.O 스킬 - 하모니로 처치했으면 위 효과가 2배로 적용됨\n\n이번 턴에 자신의 정신력이 감소했으면, 턴 종료 시 자신의 정신력을 (4 + 적 전체의 [Combustion]과 [Laceration] 위력의 합 / 10)만큼 회복 (최대 10, 소수점 버림)
   źródło: Passive_Ego.json :: dataList[id=2100911].desc
   EN: Turn Start: Gain 2 [ThatIsRhythm]\n\nOn Target Kill: This unit heals 5% HP and 5 SP (once per turn)\n- If target was killed by E.G.O Skill - Harmony, double the amount this effect heals\n\nTurn End: If this unit lost SP this turn, heal (4 + sum of [Combustion] and [Laceration] on all enemies / 10) SP (max 10; rounded down)
   PL: na początku tury zyskuje 2 [ThatIsRhythm]\n\npo pokonaniu celu ta jednostka odzyskuje 5% HP i 5 SP (1 raz na turę)\n- jeżeli cel został pokonany Umiejętnością E.G.O „Harmonia", ten efekt leczy podwójną ilość\n\nna koniec tury, jeżeli ta jednostka straciła SP w tej turze, odzyskuje (4 + suma Siły [Combustion] i [Laceration] wszystkich wrogów / 10) SP (maks. 10, zaokrąglone w dół)

284. [AI · name] 그건, 리듬이었어요
   źródło: Passive_Ego.json :: dataList[id=2100911].name
   EN: That... was Indeed a Rhythm
   PL: To... Był Na Prawdę Rytm

285. [AI · desc] 매 턴마다 한번도 피격 당하지 않을 경우, 다음 턴에 피해량 증가 1을 얻음 (최대 3회 중첩 가능)
   źródło: Passive_Ego.json :: dataList[id=2110111].desc
   EN: Gain 1 [AttackDmgUp] next turn if this unit isn't hit during a turn. Gain 1 more [AttackDmgUp] with every consecutive turn this unit isn't hit (max 3)
   PL: jeżeli ta jednostka nie zostanie trafiona w trakcie tury, następnej tury zyskuje 1 [AttackDmgUp]. za każdą kolejną turę bez trafienia zyskuje 1 dodatkowy [AttackDmgUp] (maks. 3)

286. [AI · name] 완벽한 전술
   źródło: Passive_Ego.json :: dataList[id=2110111].name
   EN: Tactical Perfection
   PL: Doskonała Taktyka

287. [AI · desc] 매 턴마다 관통 피해량 증가 1을 얻음\n앞면 적중 시 다음 턴에 속박 1 부여, 파열 횟수 1 증가
   źródło: Passive_Ego.json :: dataList[id=2110211].desc
   EN: Gain 1 [PenetrateDamageUp] every turn\nHeads Hit: Inflict 1 [Binding] and +1 [Burst] Count next turn
   PL: co turę zyskuje 1 [PenetrateDamageUp]\nprzy trafieniu Orłem następnej tury nakłada 1 [Binding] i +1 Licznika [Burst]

288. [AI · name] 불신의 줄기
   źródło: Passive_Ego.json :: dataList[id=2110211].name
   EN: Stem of Distrust
   PL: Łodyga Nieufności

289. [AI · desc] 매 턴마다 색욕 피해량 증가 1을 얻음. 자신의 정신력이 0 미만이면 추가로 1을 더 얻음
   źródło: Passive_Ego.json :: dataList[id=2110311].desc
   EN: Gain 1 [ScarletDamageUp] every turn\nGain 1 more when this unit has less than 0 SP
   PL: co turę zyskuje 1 [ScarletDamageUp]. jeżeli SP tej jednostki jest niższe niż 0, dodatkowo zyskuje 1

290. [AI · name] 비워냄
   źródło: Passive_Ego.json :: dataList[id=2110311].name
   EN: Emptying
   PL: Opróżnianie

291. [AI · desc] 합 종료 시 호흡 2를 얻음\n흐트러짐 상태가 되면 보호 2를 얻고, 흐트러짐 상태에서 돌아올 때 호흡 5를 얻음
   źródło: Passive_Ego.json :: dataList[id=2110411].desc
   EN: After a clash, gain 2 [Breath]\nWhen staggered, gain 2 [Protection]; when recovering from stagger, gain 5 [Breath]
   PL: po zakończeniu starcia zyskuje 2 [Breath]\ngdy zostaje Oszołamiona, zyskuje 2 [Protection]; gdy wraca z Oszołomienia, zyskuje 5 [Breath]

292. [AI · name] 사냥의 호흡
   źródło: Passive_Ego.json :: dataList[id=2110411].name
   EN: Breath of the Hunt
   PL: Oddech Polowania

293. [AI · desc] 자신을 제외한 아군에게 스킬, 코인 효과로 긍정적인 버프를 부여할 때 무작위 적 1명에게 화상, 출혈, 진동, 파열, 침잠 중 무작위 효과 1개의 위력 1 부여 (턴 당 최대 5회 발동. 적 1명 당 최대 5회 부여 가능, 환상체의 경우 무작위 부위에 부여됨.)
   źródło: Passive_Ego.json :: dataList[id=2110511].desc
   EN: When applying positive effects to other allies with Skill effects or Coin effects, randomly select one of the following effects: [Combustion], [Laceration], [Vibration], [Burst], or [Sinking].\nThen, inflict 1 Potency of the selected effect to 1 random enemy. (Activates 5 times per Turn. Can be applied up to 5 times per enemy. For abnormalities, applied to a random Part.)
   PL: gdy nakłada pozytywne efekty na innych sojuszników efektami Umiejętności lub Monet, nakłada 1 Siły 1 losowo wybranego z następujących efektów: [Combustion], [Laceration], [Vibration], [Burst] lub [Sinking] na 1 losowego wroga (uruchamia się maks. 5 razy na turę. maks. 5 nakładań na 1 wroga, w przypadku aberracji na losową Część.)

294. [AI · name] 평등한 선물
   źródło: Passive_Ego.json :: dataList[id=2110511].name
   EN: Fair Presents
   PL: Równe Prezenty

295. [AI · desc] 자신의 공격 종료 시 대상이 흐트러짐 상태가 되었거나 사망하였으면, 오만 속성 E.G.O 자원 +1, 나머지 속성의 E.G.O 자원 중 무작위 1종 +1 (턴 당 최대 3회 발동)
   źródło: Passive_Ego.json :: dataList[id=2110611].desc
   EN: Attack End: If the target this unit attacked is Staggered or defeated, gain +1 Pride E.G.O resource and +1 E.G.O resource for 1 other random Affinity (3 times per turn)
   PL: na koniec ataku tej jednostki, jeżeli cel stał się Oszołomiony lub został pokonany, zyskuje +1 zasobu E.G.O Pychy i +1 zasobu E.G.O 1 losowej innej Afiniczności (uruchamia się maks. 3 razy na turę)

296. [AI · name] 성대한 환대
   źródło: Passive_Ego.json :: dataList[id=2110611].name
   EN: Grand Welcome
   PL: Wspaniałe Powitanie

297. [AI · desc] [Charge] 횟수 최대치 +5\n([Charge] - 1)당 [Charge] 횟수를 소모하는 스킬의 피해량 +2% (최대 10%)
   źródło: Passive_Ego.json :: dataList[id=2110711].desc
   EN: Max [Charge] Count +5\nSkills that consume [Charge] Count deal +2% damage for every ([Charge] - 1) (max 10%)
   PL: maks. Licznik [Charge] +5\nUmiejętności zużywające Licznik [Charge] zadają +2% obrażeń za każde ([Charge] - 1) (maks. 10%)

298. [AI · name] 헤메이는 자
   źródło: Passive_Ego.json :: dataList[id=2110711].name
   EN: Rambling Man
   PL: Błądzący Człowiek

299. [AI · summary] [Charge] 횟수를 소모하는 스킬의 피해량이 증가
   źródło: Passive_Ego.json :: dataList[id=2110711].summary
   EN: Skills that consume [Charge] Count deal more damage
   PL: Umiejętności zużywające Licznik [Charge] zadają więcej obrażeń

300. [AI · desc] 기본 공격 스킬로 적중 시, 자신의 ([FreischutzShotCount] / 3)만큼 [Combustion] 부여 (턴 당 최대 3회 부여)\n- 로보토미 E.G.O:: 마탄[TabExplain] 오티스 인격인 경우, 대신 자신의 [FreischutzShotCount]만큼 [Combustion] 부여 (턴 당 최대 3회 부여)\n- 대상의 [Combustion] 위력이 30 이상이면, 위 효과를 대신하여 [DarkFlame] 1 부여 (턴 당 최대 2회 부여)
   źródło: Passive_Ego.json :: dataList[id=2110811].desc
   EN: - On Hit with Base Attack Skills: inflict ([FreischutzShotCount] / 3) [Combustion] (3 times per turn)\n- For Lobotomy E.G.O::Magic Bullet[TabExplain] Outis Identity, inflict ([FreischutzShotCount]) [Combustion] instead (3 times per turn)\n- If the target has 30+ [Combustion], inflict 1 [DarkFlame] instead of the above effect (2 times per turn)
   PL: przy trafieniu Podstawową Umiejętnością Ataku, nakłada tyle [Combustion], ile wynosi ([FreischutzShotCount] / 3) (maks. 3 na turę)\n- w przypadku Tożsamości Outis Lobotomy E.G.O::Magic Bullet[TabExplain], zamiast tego nakłada tyle [Combustion], ile wynosi [FreischutzShotCount] (maks. 3 na turę)\n- jeżeli Siła [Combustion] celu wynosi 30 lub więcej, zamiast tego nakłada 1 [DarkFlame] (maks. 2 na turę)

301. [AI · name] 일곱 개의 탄환
   źródło: Passive_Ego.json :: dataList[id=2110811].name
   EN: Seven Bullets
   PL: Siedem Pocisków

302. [AI · desc] 합 승리 시, 대상에게 4만큼 질투 피해를 입힘\n- 대상의 체력이 33%미만이거나 자신의 체력이 33% 미만이면, 다음 턴에 [ResultReduction] 1 부여 (턴당 1회)\n- E.G.O 기프트 <noparse>저주</noparse> 인형이 발동한 턴에는 이 패시브 효과로 [ResultReduction]를 부여하지 않음
   źródło: Passive_Ego.json :: dataList[id=2110911].desc
   EN: On Clash Win, deal 4 Envy damage to target\n- At less than 33% HP, or if target has less than 33% HP, inflict 1 [ResultReduction] next turn (once per turn)\n- This Passive's effect does not inflict [ResultReduction] in the same turn the E.G.O Gift <noparse>Voodoo Doll</noparse> activated
   PL: przy wygranej starciu zadaje celowi 4 obrażeń Zazdrości\n- jeżeli HP celu jest niższe niż 33% albo własne HP jest niższe niż 33%, następnej tury nakłada 1 [ResultReduction] (1 raz na turę)\n- w turze, w której uruchomił się Prezent E.G.O „Laleczka Voodoo", ten efekt pasywny nie nakłada [ResultReduction]

303. [AI · name] 저주벌칙
   źródło: Passive_Ego.json :: dataList[id=2110911].name
   EN: Loser's Penalty: Voodoo
   PL: Kara dla Przegranych: Voodoo

304. [AI · summary] 합 승리 시, 질투 피해를 입힘\n조건 만족 시, 다음 턴에 [ResultReduction] 부여
   źródło: Passive_Ego.json :: dataList[id=2110911].summary
   EN: Clash Win: Deal Envy damage\nIf conditions are met, inflict [ResultReduction] next turn
   PL: przy wygranej starciu zadaje obrażenia Zazdrości\njeżeli warunki są spełnione, następnej tury nakłada [ResultReduction]

305. [AI · desc] 턴 시작 시 체력이 25% 미만이면 체력을 15 회복하고, 보호 2를 얻음.\n해당 효과 발동 시 자신을 제외한 무작위 아군과 적 1명의 정신력 감소 효율 +2
   źródło: Passive_Ego.json :: dataList[id=2120111].desc
   EN: Turn Start: At less than 25% HP, heal 15 HP and gain 2 [Protection]\nWhen the above effect activates, inflict +2 [MentalSystemResultDecrease_Typo] on 1 random other ally and 1 random enemy
   PL: na początku tury, przy HP niższym niż 25%, odzyskuje 15 HP i zyskuje 2 [Protection]\ngdy ten efekt się uruchomi, nakłada +2 [MentalSystemResultDecrease_Typo] na 1 innego losowego sojusznika i 1 losowego wroga

306. [AI · name] 이형발작
   źródło: Passive_Ego.json :: dataList[id=2120111].name
   EN: Uncontrolled Morph
   PL: Niekontrolowana Przemiana

307. [AI · desc] 공격 적중 시 (탐식 완전 공명 수 x 8)% 확률로 구더기 5 부여
   źródło: Passive_Ego.json :: dataList[id=2120211].desc
   EN: On Hit, inflict 5 [Muckworm] with a (Gluttony A-Reson. x 8)% chance
   PL: przy trafieniu nakłada 5 [Muckworm] z szansą (Rezonans Absolutny Obżarstwa x 8)%

308. [AI · name] 구더기
   źródło: Passive_Ego.json :: dataList[id=2120211].name
   EN: Maggots
   PL: Czerwie

309. [AI · desc] 파열이 부여된 적 처치 시 최대 체력의  (탐식 완전 공명 수)% 만큼 체력 회복
   źródło: Passive_Ego.json :: dataList[id=2120311].desc
   EN: After defeating an enemy that has [Burst], heal (Gluttony A-Reson.)% HP.
   PL: po pokonaniu wroga posiadającego [Burst], odzyskuje HP równe (Rezonans Absolutny Obżarstwa)% Maks. HP.

310. [AI · name] 양분 흡수
   źródło: Passive_Ego.json :: dataList[id=2120311].name
   EN: Nutrient Absorption
   PL: Pobór Substancji

311. [AI · desc] 앞면 적중 시 자신의 충전 횟수 2를 소모하여 충전을 보유한 아군 중 충전 횟수가 가장 낮은 아군 1명의 충전 횟수 1 증가
   źródło: Passive_Ego.json :: dataList[id=2120411].desc
   EN: On Heads Hit, consume 2 [Charge] Count to apply +1 [Charge] Count on the [Charge]-possessing ally that has the lowest [Charge] Count
   PL: przy trafieniu Orłem zużywa 2 Licznika [Charge], by nakładać +1 Licznika [Charge] na sojusznika posiadającego [Charge] z najniższym Licznikiem [Charge]

312. [AI · name] 교류 방출
   źródło: Passive_Ego.json :: dataList[id=2120411].name
   EN: Alternating Discharge
   PL: Naprzemienne Wyładowanie

313. [AI · desc] 턴 시작 시, 무작위 적 1명에게 파열 위력 2 부여.(집중 전투인 경우, 모든 부위에 부여)\n완전 공명을 발동하였다면 전투 시작 시, 모든 적에게 파열 위력 2 부여.
   źródło: Passive_Ego.json :: dataList[id=2120511].desc
   EN: Turn Start: Inflict 2 [Burst] Potency on a random enemy(In Focused Encounters, all parts)\nWhen activating Absolute Resonance, inflict 2 [Burst] Potency on all enemies at Combat Start
   PL: na początku tury nakłada 2 Siły [Burst] na 1 losowego wroga.(w walkach skupionych na wszystkie Części)\njeżeli wywołano Rezonans Absolutny, na początku walki nakłada 2 Siły [Burst] na wszystkich wrogów.

314. [AI · name] 장미 면류관
   źródło: Passive_Ego.json :: dataList[id=2120511].name
   EN: Crown of Roses
   PL: Korona z Róż

315. [AI · desc] 자신의 공격 종료 시 대상이 사망한 경우, 가장 수량이 적은 E.G.O. 자원 1개 획득.\n대상의 ([Sinking] 위력 + 횟수) 5 당 추가로 1개 획득 (최대 3)\n(가장 수량이 적은 E.G.O 자원이 2개 이상이면, 부족한 자원 중 무작위로 획득)
   źródło: Passive_Ego.json :: dataList[id=2120611].desc
   EN: Attack End: If the target is defeated after this unit's attack, gain 1 E.G.O resource for the least-owned E.G.O resource.\nGain 1 additional E.G.O resource for every 5 ([Sinking] Potency + Count) (max 3)\n(If there are 2 or more "least-owned E.G.O resource", select 1 of those Affinities at random to gain an E.G.O resource)
   PL: na koniec ataku tej jednostki, jeżeli cel został pokonany, zyskuje 1 zasobu najmniej posiadanej Afiniczności E.G.O.\ndodatkowo zyskuje 1 zasobu za każde 5 (Siła [Sinking] celu + Licznik) (maks. 3)\n(jeżeli najmniej posiadanych Afiniczności E.G.O jest 2 lub więcej, zyskuje losowo zasób 1 z nich)

316. [AI · name] 되돌릴 수 있다면...
   źródło: Passive_Ego.json :: dataList[id=2120611].name
   EN: If I Could Go Back...
   PL: Gdybym Mógł Wrócić...

317. [AI · desc] 턴 종료시 자신이 부정적인 효과를 보유하고 있으면, 다음 턴에 [Enhancement] 1 얻음\n패닉 상태인 대상이나 E.G.O 침식 상태인 대상을 공격할 때, 피해량 + 15%
   źródło: Passive_Ego.json :: dataList[id=2120711].desc
   EN: Turn End: if this unit has a negative effect, gain 1 [Enhancement] next turn\nWhen attacking targets that are either in Panic or in E.G.O Corrosion: deal +15% damage
   PL: na koniec tury, jeżeli ta jednostka ma negatywny efekt, następnej tury zyskuje 1 [Enhancement]\nprzy atakowaniu celów w panice lub w erosji E.G.O, zadaje +15% obrażeń

318. [AI · name] 애도
   źródło: Passive_Ego.json :: dataList[id=2120711].name
   EN: Lament
   PL: Kondolencje

319. [AI · desc] 전투 시작시 흐트러짐, 사기저하, 패닉 상태인 적의 수만큼 모든 적에게 각각 [AttackDown] 1 또는 [DefenseDown] 1 부여. (턴 당 최대 2회)\n- 동일한 효과를 갖는 E.G.O 기프트와 중첩하여 발동되지 않음.
   źródło: Passive_Ego.json :: dataList[id=2120811].desc
   EN: Combat Start: against all enemies, inflict 1 [AttackDown] or 1 [DefenseDown] to all enemies (# of enemies in Staggered, Low Morale, or Panic states) times. (2 times per turn)\n- Effect does not stack with E.G.O Gifts with the same effect.
   PL: na początku walki nakłada na wszystkich wrogów po 1 [AttackDown] lub 1 [DefenseDown] (tyle razy, ile wynosi liczba wrogów Oszołamionych, w Niskim Moralu lub w Panice). (maks. 2 razy na turę)\n- nie kumuluje się z Prezentami E.G.O o tym samym efekcie.

320. [AI · name] 잠들지 못하는 밤
   źródło: Passive_Ego.json :: dataList[id=2120811].name
   EN: Insomniac Night
   PL: Noc bez Snu

321. [AI · desc] 아래 조건 만족 시 [MlynarWaiting] 얻음\n- 자신의 체력 피해 3 당 1 얻음\n- 자신의 보호막 피해 5 당 1 얻음\n- 본인을 제외한 아군이 흐트러지면, 한 명당 10 얻음\n- 본인을 제외한 아군이 사망하면, 한 명당 20 얻음\n\n턴 시작 시 피해로 인한 흐트러짐 상태일 때, [MlynarWaiting]이 40이면, 해당 턴 동안 모든 내성을 2로 고정하고 자신의 흐트러짐을 해제 (전투당 1회, 강제 흐트러짐 제외)
   źródło: Passive_Ego.json :: dataList[id=2120911].desc
   EN: Gain [MlynarWaiting] when meeting one of the following conditions:\n- Gain 1 for every 3 HP damage taken\n- Gain 1 for every 5 Shield HP damage taken\n- Gain 10 per Staggered ally when other allies become Staggered\n- Gain 20 per dead ally when other allies are killed\n\nTurn Start: if this unit is Staggered due to damage, and if this unit has 40+ [MlynarWaiting], fix all of this unit's Resistance values to 2 for the turn and recover from Stagger (once per Encounter; excluding forced Staggers)
   PL: zyskuje [MlynarWaiting] przy spełnieniu jednego z poniższych warunków\n- zyskuje 1 za każde 3 otrzymanych obrażeń HP\n- zyskuje 1 za każde 5 otrzymanych obrażeń Tarczy\n- zyskuje 10 za każdego sojusznika innego niż ta jednostka, który zostaje Oszołamiony\n- zyskuje 20 za każdego sojusznika innego niż ta jednostka, który zostaje pokonany\n\nna początku tury, jeżeli ta jednostka jest Oszołamiona przez obrażenia i ma 40+ [MlynarWaiting], na czas tej tury ustala wartość wszystkich jej Odporności na 2 i zdejmuje z siebie Oszołomienie (1 raz na walkę; z wyłączeniem wymuszonego Oszołomienia)

322. [AI · name] 협객
   źródło: Passive_Ego.json :: dataList[id=2120911].name
   EN: Wanderer
   PL: Wierny Wojownik

323. [AI · desc] 최대 공명 수가 3 이상이면, 스킬 적중 시 메인 타겟에게 다음 턴에 [Binding] 1 부여 (턴당 1회)\n\n자신의 [Charge] 위력이 3 이상이면, 자신이 [Charge] 횟수를 얻거나 소모하는 기본 스킬 및 적에게 [Combustion] 위력 또는 횟수를 부여하는 기본 스킬 피해량 +10%
   źródło: Passive_Ego.json :: dataList[id=2121011].desc
   EN: At 3+ highest Reson.: On Hit using a Skill, inflict 1 [Binding] next turn on the main target (once per turn)\n\nAt 3+ [Charge] Potency, the following Base Skills deal +10% damage:\n- Base Skills that gain or consume [Charge] Count\n- Base Skills that inflict [Combustion] Potency or Count on the enemy
   PL: przy najwyższym Rezonansie 3+: przy trafieniu Umiejętnością, następnej tury nakłada 1 [Binding] na cel główny (1 raz na turę)\n\nprzy 3+ Siły [Charge] następujące Podstawowe Umiejętności zadają +10% obrażeń:\n- Podstawowe Umiejętności zyskujące lub zużywające Licznik [Charge]\n- Podstawowe Umiejętności nakładające Siłę lub Licznik [Combustion] na wrogów

324. [AI · name] 전입 신고 처리
   źródło: Passive_Ego.json :: dataList[id=2121011].name
   EN: Processing Transfer Reg
   PL: Przetwarzanie Zgłoszenia Zamieszkowania

325. [AI · desc] 마법소녀 인격 또는 마법소녀 E.G.O 출격 인원 수가 일정 수 이상이면 아래 효과 발동 (인격, E.G.O 중복 적용 가능)\n(2) 아군 마법소녀 인격 또는 마법소녀 E.G.O의 스킬 피해량 +10%
   źródło: Passive_Ego.json :: dataList[id=50001].desc
   EN: Activate the following effects based on the number of "Magical Girl" Identities or "Magical Girl" E.G.O on the field (Identities and E.G.O are counted together)\n(2) Allied "Magical Girl" Identity's or allied "Magical Girl" E.G.O's Skills deal +10% damage
   PL: — opis] wywołuje poniższe efekty w zależności od liczby Tożsamości „Magiczna Dziewczynka" lub E.G.O „Magiczna Dziewczynka" na polu (Tożsamości i E.G.O liczone łącznie)\n(2) Umiejętności sojuszniczych Tożsamości „Magiczna Dziewczynka" lub sojuszniczego E.G.O „Magiczna Dziewczynka" zadają +10% obrażeń

326. [AI · name] 매지컬 아르카나
   źródło: Passive_Ego.json :: dataList[id=50001].name ; dataList[id=50002].name
   EN: Magical Arcana
   PL: Magiczna Arcana

327. [AI · summary] (2) 마법소녀 인격, EGO의 스킬 피해량 +10%
   źródło: Passive_Ego.json :: dataList[id=50001].summary
   EN: (2) Magical Girl Identities / E.G.O deal +10% damage using Skills
   PL: — podsumowanie] (2) Tożsamości/E.G.O „Magiczna Dziewczynka" zadają +10% obrażeń Umiejętnościami

328. [AI · desc] (3) 모든 아군의 빼기 코인 스킬 피해량 +10%\n'눈물로 벼려낸 검' E.G.O 스킬로 메인 타겟인 적에게 공격 종료시, [DespairKnightEGOAlly] 1 부여 (턴당 1회)
   źródło: Passive_Ego.json :: dataList[id=50002].desc
   EN: (3) All allies' Minus Coin Skills deal +10% damage\nAt Attack End against the enemy main target of "The Sword Sharpened with Tears" E.G.O Skill, inflict 1 [DespairKnightEGOAlly] (once per turn)
   PL: — opis] (3) Umiejętności sojuszników z Monetą Minus zadają +10% obrażeń\nna koniec ataku na wroga będącego celem głównym Umiejętności E.G.O „The Sword Sharpened with Tears", nakłada 1 [DespairKnightEGOAlly] (1 raz na turę)

329. [AI · summary] (3) 모든 아군 빼기 코인 스킬 피해량 +10%, '눈물로 벼려낸 검' 공격 종료시, [DespairKnightEGOAlly] 1 부여
   źródło: Passive_Ego.json :: dataList[id=50002].summary
   EN: (3) All allies' Minus Coin Skills deal +10% damage\nAttack End of "The Sword Sharpened with Tears": Inflict 1 [DespairKnightEGOAlly]
   PL: — podsumowanie] (3) Umiejętności sojuszników z Monetą Minus zadają +10% obrażeń\nna koniec ataku „The Sword Sharpened with Tears", nakłada 1 [DespairKnightEGOAlly]

330. [AI · desc] [SynergyActivationConditions]\n다음 [SynergyActivationConditions_ForthMatchFlame]을 만족한 4번째 성냥불 E.G.O가\n편성된 수에 따라 아래 효과 발동 (전투에 참여하지 않은 인격 포함)\n\n[SynergyActivationEffect]\n(2) 편성 창에 편성된 [PersonalityCombustion] 수가 3/5/7/10명 이상이면,\n4번째 성냥불 E.G.O의 피해량 20/40/60/80% 증가\n- 전투에 참여하지 않은 인격 포함\n- 해당 E.G.O 스킬의 공격 가중치보다 낮은 대상 1당, 피해량 +20%
   źródło: Passive_Ego.json :: dataList[id=50003].desc
   EN: [SynergyActivationConditions]\nActivate the [SynergyActivationEffect] based on the number of equipped 4th Match Flame E.G.O that meet the conditions stipulated in [SynergyActivationConditions_ForthMatchFlame] (includes Identities not on the field)\n\n[SynergyActivationEffect]\n(2) If 3+/5+/7+/10+ [PersonalityCombustion]s are equipped in the Team Loadout, 4th Match Flame E.G.O deals +20%/+40%/+60%/+80% damage\n- Includes Identities not on the field\n- Deal +20% damage for every excess Atk Weight beyond the # of actual targets
   PL: — opis] [SynergyActivationConditions]\nwywołuje [SynergyActivationEffect] w zależności od liczby wyposażonych E.G.O „4. Płomyk Zapałki" spełniających warunki z [SynergyActivationConditions_ForthMatchFlame] (wliczając Tożsamości nieuczestniczące w walce)\n\n[SynergyActivationEffect]\n(2) jeżeli w Oknie Składu wyposażono 3/5/7/10 lub więcej [PersonalityCombustion], E.G.O „4. Płomyk Zapałki" zadaje +20%/+40%/+60%/+80% obrażeń\n- wliczając Tożsamości nieuczestniczące w walce\n- zadaje +20% obrażeń za każdego 1 celu poniżej Wagi Ataku tej Umiejętności E.G.O

331. [AI · summary] (2) 4번째 성냥불 E.G.O 스킬 피해량 증가[TabExplain]
   źródło: Passive_Ego.json :: dataList[id=50003].summary
   EN: (2) 4th Match Flame E.G.O deals more damage
   PL: — podsumowanie] (2) Umiejętności E.G.O „4. Płomyk Zapałki" zadają więcej obrażeń[TabExplain]

332. [AI · desc] (3) 4번째 성냥불 E.G.O 스킬 공격 종료 시, 적중한 모든 타겟의 [BurningMatch] 횟수가 1 증가하고 적중한 대상에게 25만큼 [BurningMatch] 위력을 무작위로 나누어 부여 (각 E.G.O마다 턴당 1회 발동)
   źródło: Passive_Ego.json :: dataList[id=50004].desc
   EN: (3) At 4th Match Flame E.G.O Skill Attack End, inflict +1 [BurningMatch] Count on all targets hit and randomly inflict 25 [BurningMatch] Potency between targets hit (once per turn per E.G.O)
   PL: — opis] (3) na koniec ataku Umiejętności E.G.O „4. Płomyk Zapałki", zwiększa Licznik [BurningMatch] wszystkich trafionych celów o 1 i losowo rozdziela 25 Siły [BurningMatch] między trafionych celów (uruchamia się 1 raz na turę na każde E.G.O)

333. [AI · summary] (3) 4번째 성냥불 E.G.O 스킬 공격 종료 시, 적중한 타겟에게 [BurningMatch] 부여
   źródło: Passive_Ego.json :: dataList[id=50004].summary
   EN: (3) At 4th Match Flame E.G.O Skill Attack End, inflict [BurningMatch] on targets hit
   PL: — podsumowanie] (3) na koniec ataku Umiejętności E.G.O „4. Płomyk Zapałki", nakłada [BurningMatch] na trafione cele
