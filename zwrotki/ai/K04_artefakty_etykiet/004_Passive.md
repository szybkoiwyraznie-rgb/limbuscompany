# Zwrotka AI K04 — usunięcie przecieków etykiet pakietu z tekstów AI

Korekta: z tekstów AI usunięto przecieki etykiet elementów pakietu (`— nazwa] `, `— opis] `, `(ulepszenie N) — moneta N, efekt N — opis] `), które trafiały do gry. Pozostała treść bez zmian. Wygenerowano `tools/korekta_ai.py artefakty`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passive` · elementów: 38

1. [AI · desc] 턴 종료 시 (최대 체력 - 현재 체력) 3%당 공격 레벨 증가 1 얻음. (최대 5)\n턴 종료 시 [BloodDinner] 300당 다음 턴에 속도 최솟값, 최댓값 +1\n전체 체력의 60% 이하로 감소하지 않음.
   źródło: Passive-a1c971.json :: dataList[id=107901].desc
   EN: Turn End: For every 3% missing HP on self, gain 1 Offense Level Up. (max 5)\nTurn End: Gain +1 Min & Max Speed next turn for every 300 [BloodDinner]\nThis unit's HP cannot be reduced below 60%.
   PL: Na koniec tury zyskuje 1 Wzrost Poziomu Ataku za każde 3% brakującego HP (maks. 5)\nNa koniec tury zyskuje Minimalną i Maksymalną Szybkość +1 w następnej turze za każde 300 [BloodDinner]\nHP nie może spaść poniżej 60%.

2. [AI · desc] 전투 시작 시, [BloodArmor]을 1 얻음\n[BloodArmor]이 1 미만으로 감소하지 않음.\n[BloodArmor]이 10 이상이면, [BloodArmor_2nd]로 전환됨.\n[BloodArmor_2nd]이 20 이상이면, [BloodArmor_3rd]로 전환됨.\n단계에 따라 속도 최솟값, 최댓값 1 증가 (최대 2)\n[BloodArmor]이 소모되어, 부족해지면 이전 단계가 됨
   źródło: Passive-a1c971.json :: dataList[id=107902].desc
   EN: Combat Start: Gain 1 [BloodArmor]\n- [BloodArmor] cannot drop below 1\n- At 10+ [BloodArmor], convert them to [BloodArmor_2nd].\n- At 20+ [BloodArmor_2nd], convert them to [BloodArmor_3rd].\nGain Min & Max Speed based on the Stage of this effect (max 2)\nIf this unit consumes [BloodArmor] and drops below the above thresholds, revert to previous Stages accordingly
   PL: Na początku walki zyskuje 1 [BloodArmor]\n- [BloodArmor] nie może spaść poniżej 1\n- Przy 10+ [BloodArmor] zamienia się w [BloodArmor_2nd]\n- Przy 20+ [BloodArmor_2nd] zamienia się w [BloodArmor_3rd]\nZyskuje Minimalną i Maksymalną Szybkość zależnie od etapu tego efektu (maks. 2)\nJeżeli zużycie [BloodArmor] sprawi, że spadnie poniżej powyższych progów, wraca do poprzedniego etapu

3. [AI · desc] 턴 종료 시 패닉이면 패닉을 해제하고, [BloodDinner]을 50 소모해서 [Enhancement] 3을 얻음\n- [BloodDinner]을 소모하지 못했으면 [Laceration]을 30 얻고 [Enhancement] 3, [AttackDmgUp] 2를 얻음
   źródło: Passive-a1c971.json :: dataList[id=107903].desc
   EN: Turn End: If Panicked, recover from Panic, and consume 50 [BloodDinner] to gain 3 [Enhancement]\n- If this unit failed to consume [BloodDinner], gain 30 [Laceration], 3 [Enhancement], and 2 [AttackDmgUp]
   PL: Na koniec tury, jeżeli jest w Panice, wychodzi z Paniki i zużywa 50 [BloodDinner], aby zyskać 3 [Enhancement]\n- Jeżeli nie może zużyć [BloodDinner], otrzymuje 30 [Laceration] oraz zyskuje 3 [Enhancement] i 2 [AttackDmgUp]

4. [AI · desc] 전투 시작 시, [Bloodthirst]을 얻음
   źródło: Passive-a1c971.json :: dataList[id=107904].desc
   EN: Encounter Start: gain [Bloodthirst]
   PL: Na początku spotkania zyskuje [Bloodthirst]

5. [AI · desc] 전투 중 자신의 공격 스킬 종료시 적이 사망했으면, 대상의 최대 체력만큼 [BloodDinner] 증가
   źródło: Passive-a1c971.json :: dataList[id=107905].desc
   EN: If the target is defeated at the end of this unit's Attack Skill, increase [BloodDinner] by the target's max HP
   PL: Jeżeli na koniec własnej Umiejętności ataku podczas walki wróg ginie, zwiększa [BloodDinner] o Maks. HP celu

6. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 피해 50% 감소
   źródło: Passive-a1c971.json :: dataList[id=108001].desc
   EN: Unless this unit is Staggered or Part Broken, take -50% damage
   PL: Jeżeli nie jest Ogłuszona ani nie ma zniszczonej Party, otrzymuje -50% obrażeń

7. [AI · desc] 피격 시 대상에게 [Vibration] 횟수 2 증가\n대상에게 [Vibration]이 있으면, 적중 시 모든 적에게 [Vibration] 2 부여.\n공격 종료 시 적이 사망하면, 모든 적 [Vibration] 횟수 4 증가.
   źródło: Passive-a1c971.json :: dataList[id=108002].desc
   EN: When hit, inflict +2 [Vibration] against the Attacker\nIf the target has [Vibration], inflict 2 [Vibration] against all enemies On Hit.\nAttack End: If the target is defeated, inflict +4 [Vibration] against all enemies
   PL: Przy otrzymaniu trafienia zwiększa Licznik [Vibration] atakującego o 2\nJeżeli cel ma [Vibration], przy trafieniu nakłada 2 [Vibration] na wszystkich wrogów.\nNa koniec ataku, jeżeli cel ginie, zwiększa Licznik [Vibration] wszystkich wrogów o 4.

8. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 [Sinking] 피해 80% 감소
   źródło: Passive-a1c971.json :: dataList[id=108101].desc
   EN: Unless this unit is Staggered or Part Broken, take 80% less [Sinking] damage
   PL: Jeżeli nie jest Ogłuszona ani nie ma zniszczonej Party, otrzymuje 80% mniej obrażeń [Sinking]

9. [AI · desc] 턴 시작 시 정신력이 가장 높은 적을 제외한 모든 적에게 [Sinking]을 5 부여\n공격 종료 시 적이 사망하면, 모든 적 정신력 10 감소, 모든 적들에게 [Sinking] 3 부여, [Sinking] 횟수 2 증가
   źródło: Passive-a1c971.json :: dataList[id=108102].desc
   EN: Turn Start: Inflict 5 [Sinking] against all enemies except for the one with the most SP\nAttack End: If the enemy is defeated, all enemies lose 10 SP; then, inflict 3 [Sinking] and +2 [Sinking] Count against all enemies
   PL: Na początku tury nakłada 5 [Sinking] na wszystkich wrogów z wyjątkiem tego z najwyższą Poczytalnością\nNa koniec ataku, jeżeli wróg ginie, wszyscy wrogowie tracą 10 Poczytalności, a następnie nakłada 3 [Sinking] i zwiększa Licznik [Sinking] o 2 na wszystkich wrogach

10. [AI · desc] 스테이지 시작 시, 모든 적에게 [ObservedPerson] 1을 부여하고 [ObservedPerson]가 적용된 인원 수만큼 [Breath] 위력을 얻고 [Breath] 횟수 증가\n\n턴 시작 시, [ObservedPerson]를 보유하지 않은 대상에게 [ObservedPerson] 1 부여\n\n대상의 [ObservedPerson] 10당 스킬로 부여하는 [Vibration] 위력, [Vibration] 횟수 부여량 +1 (최대 3)
   źródło: Passive-a1c971.json :: dataList[id=108201].desc
   EN: Encounter Start: Apply 1 [ObservedPerson] on all enemies; then, gain [Breath] Potency and Count equal to the number of units with [ObservedPerson]\n\nTurn Start: Apply 1 [ObservedPerson] against targets without [ObservedPerson]\n\nFor every 10 [ObservedPerson] on the target, inflict +1 more [Vibration] Potency and Count with this unit's Skills (max 3)
   PL: Na początku sceny nakłada 1 [ObservedPerson] na wszystkich wrogów, a następnie zyskuje Moc [Breath] i Licznik [Breath] równy liczbie jednostek z [ObservedPerson]\n\nNa początku tury nakłada 1 [ObservedPerson] na cele bez [ObservedPerson]\n\nZa każde 10 stosów [ObservedPerson] celu nakłada o 1 więcej Mocy [Vibration] i Licznika [Vibration] Umiejętnościami (maks. 3)

11. [AI · desc] 자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 위력 1 추가로 얻음\n\n적의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 횟수 1 추가로 얻음
   źródło: Passive-a1c971.json :: dataList[id=108202].desc ; dataList[id=108209].desc
   EN: Gain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit\n\nGain +1 [Breath] Count every time this unit takes damage from enemies' Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken
   PL: Zyskuje 1 Mocy [Breath] za każde zadanie obrażeń efektami własnych Umiejętności ataku (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo 1 Moc [Breath] przy każdym trafieniu\n\nZyskuje +1 Licznika [Breath] za każde otrzymanie obrażeń efektami Umiejętności ataku wrogów (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo +1 Licznika [Breath] przy każdym otrzymanym trafieniu

12. [AI · desc] 턴 시작 시, 잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 15%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passive-a1c971.json :: dataList[id=108203].desc
   EN: Turn Start: Gain Shield equal to 30% of missing HP (Shield HP cannot exceed 15% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 1.5)% Shield HP\n- Shield takes +100% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 1 [DefenseDown] for every instance the Shield has been destroyed (max 5)
   PL: Na początku tury zyskuje Tarczę równą 30% brakującego HP (Tarcza nie może przekroczyć 15% Maks. HP)\n- W stanie [Combustion] wartość Tarczy gwałtownie maleje o ([Licznik Combustion] x 1.5)%\n- Tarcza otrzymuje +100% obrażeń z efektów [Burst]\n\nNa koniec tury, jeżeli Tarcza zyskana tym efektem została zniszczona, przez resztę walki zyskuje 1 [DefenseDown] na początku tury za każde zniszczenie (maks. 5)

13. [AI · desc] 턴 종료 시, 자신보다 정신력이 높은 대상의 정신력을 10만큼 빼앗음 (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음\n(호엔하임이 패닉 상태에서는 발동하지 않음)
   źródło: Passive-a1c971.json :: dataList[id=108204].desc
   EN: Turn End: Siphon 10 SP from targets with higher SP than this unit (max 3 targets in descending order of SP; does not apply cumulatively on the same target)\n(Does not activate if Hohenheim is Panicked)
   PL: Na koniec tury wysysa 10 Poczytalności z celów z wyższą Poczytalnością niż własna (maks. 3 cele, w malejącej kolejności Poczytalności, bez kumulowania na tym samym celu)\n(nie uruchamia się, gdy Hohenheim jest w Panice)

14. [AI · desc] 세 번째 턴이 되면 패턴이 변경되어 강력한 스킬을 사용할 준비를 시작함.\n이후에는 턴 종료 시 [Breath] 횟수가 30 이상이 되었을 때, 위 효과가 발동\n\n강력한 스킬 준비 단계 동안 체력 피해를 입지 않았으면, 해당 스킬의 파괴력이 크게 증가함 (보호막 피해는 적용되지 않음)
   źródło: Passive-a1c971.json :: dataList[id=108205].desc
   EN: On Turn 3: Gains a new pattern and prepares to use a powerful Skill.\nAfter Turn 3 is over: The above effect activates when this unit has 30+ [Breath] Count at Turn End\n\nIf this unit did not take any HP damage during the preparation period before using the powerful Skill, greatly enhance the Skill (does not count damages taken by Shield HP)
   PL: W trzeciej turze zmienia wzorzec i zaczyna przygotowywać potężną Umiejętność.\nPotem, na koniec tury, powyższy efekt uruchamia się przy 30+ Licznika [Breath]\n\nJeżeli podczas przygotowania potężnej Umiejętności nie otrzymała obrażeń HP, moc niszcząca tej Umiejętności gwałtownie rośnie (obrażenia Tarczy się nie liczą)

15. [AI · desc] 선택지에 의하여 약화된 경우, 「적응」 패시브가 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n적의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passive-a1c971.json :: dataList[id=108206].desc
   EN: When weakened due to a Choice Event, this Passive replaces 「Adaptation」\n\nGain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit; however, reduce the target's [ObservedPerson] by 3\n\nGain +1 [Breath] Count every time this unit takes damage from enemies' Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken; however, reduce the target's [ObservedPerson] by 3\n\nCritical Hit damage does not increase or decrease
   PL: Po osłabieniu przez Wydarzenie Wyboru ta pasywka zastępuje „Adaptację”\n\nZyskuje 1 Mocy [Breath] za każde zadanie obrażeń efektami własnych Umiejętności ataku (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo 1 Moc [Breath] przy każdym trafieniu, ale w zamian obniża stosy [ObservedPerson] celu o 3\n\nZyskuje +1 Licznika [Breath] za każde otrzymanie obrażeń efektami Umiejętności ataku wrogów (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo +1 Licznika [Breath] przy każdym otrzymanym trafieniu, ale w zamian obniża stosy [ObservedPerson] celu o 3\n\nObrażenia krytyczne nie ulegają zmianom

16. [AI · desc] 선택지에 의하여 약화된 경우, 「방어기제」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, 잃은 체력의 15%만큼 보호막을 얻음 (최대 체력의 5%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 2)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 150% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 2 얻음 (최대 10)
   źródło: Passive-a1c971.json :: dataList[id=108207].desc
   EN: When weakened due to a Choice Event, this Passive replaces 「Defense Mechanism」\n\nTurn Start: Gain Shield equal to 15% of missing HP (Shield HP cannot exceed 5% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 2)% Shield HP\n- Shield takes +150% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 2 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 10)
   PL: Po osłabieniu przez Wydarzenie Wyboru ta pasywka zastępuje „Mechanizm Obrony”\n\nNa początku tury zyskuje Tarczę równą 15% brakującego HP (Tarcza nie może przekroczyć 5% Maks. HP)\n- W stanie [Combustion] wartość Tarczy gwałtownie maleje o ([Licznik Combustion] x 2)%\n- Tarcza otrzymuje +150% obrażeń z efektów [Burst]\n\nNa koniec tury, jeżeli Tarcza zyskana tym efektem została zniszczona, przez resztę walki zyskuje 2 [DefenseDown] na początku tury za każde zniszczenie (maks. 10)

17. [AI · desc] 선택지에 의하여 약화된 경우, 「확증편향」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, 자신의 정신력이 15만큼 감소\n턴 종료 시, 자신보다 정신력이 높은 대상의 정신력을 5만큼 빼앗음 (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음)\n(호엔하임이 패닉 상태에서는 발동하지 않음)
   źródło: Passive-a1c971.json :: dataList[id=108208].desc
   EN: When weakened due to a Choice Event, this Passive replaces 「Confirmation Bias」\n\nTurn Start: Lose 15 SP\nTurn End: Siphon 5 SP from targets with higher SP than this unit (max 3 targets; in descending order of SP; cannot stack on the same target)\n(Does not activate if Hohenheim is Panicked)
   PL: Po osłabieniu przez Wydarzenie Wyboru ta pasywka zastępuje „Efekt Potwierdzenia”\n\nNa początku tury traci 15 Poczytalności\nNa koniec tury wysysa 5 Poczytalności z celów z wyższą Poczytalnością niż własna (maks. 3 cele, w malejącej kolejności Poczytalności, bez kumulowania na tym samym celu)\n(nie uruchamia się, gdy Hohenheim jest w Panice)

18. [AI · desc] 턴 시작 시, 잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 15%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passive-a1c971.json :: dataList[id=108210].desc
   EN: Turn Start: Gain Shield equal to 30% of missing HP (Shield HP cannot exceed 15% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 1.5)% Shield HP\n- Shield takes +100% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 1 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 5)
   PL: Na początku tury zyskuje Tarczę równą 30% brakującego HP (Tarcza nie może przekroczyć 15% Maks. HP)\n- W stanie [Combustion] wartość Tarczy gwałtownie maleje o ([Licznik Combustion] x 1.5)%\n- Tarcza otrzymuje +100% obrażeń z efektów [Burst]\n\nNa koniec tury, jeżeli Tarcza zyskana tym efektem została zniszczona, przez resztę walki zyskuje 1 [DefenseDown] na początku tury za każde zniszczenie (maks. 5)

19. [AI · desc] 선택지에 의하여 적응 패시브가 약화되어 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n적의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passive-a1c971.json :: dataList[id=108211].desc
   EN: When weakened due to a Choice Event, this Passive replaces 「Adaptation」\n\nGain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit; however, reduce the target's [ObservedPerson] by 3\n\nGain +1 [Breath] Count every time this unit takes damage from enemies' Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken; however, reduce the target's [ObservedPerson] by 3\n\nCritical Hit damage does not increase or decrease
   PL: Po osłabieniu przez Wydarzenie Wyboru ta pasywka zastępuje „Adaptację”\n\nZyskuje 1 Mocy [Breath] za każde zadanie obrażeń efektami własnych Umiejętności ataku (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo 1 Moc [Breath] przy każdym trafieniu, ale w zamian obniża stosy [ObservedPerson] celu o 3\n\nZyskuje +1 Licznika [Breath] za każde otrzymanie obrażeń efektami Umiejętności ataku wrogów (maks. 15 na turę)\n- Jeżeli cel ma 15+ stosów [ObservedPerson], zyskuje dodatkowo +1 Licznika [Breath] przy każdym otrzymanym trafieniu, ale w zamian obniża stosy [ObservedPerson] celu o 3\n\nObrażenia krytyczne nie ulegają zmianom

20. [AI · desc] 전투 시작 시, [BloodthirstHard]을 얻음\n\n<color=#ff6000><mark=#ff000040><b><u>스테이지 시작 시, 모든 수감자에게 [Laceration] 3 부여, [Laceration] 횟수 3 증가\n- 대기 해제된 수감자의 경우, 등장 턴에 효과 적용\n턴 시작 시, [Laceration]이 없는 수감자의 [Laceration] 횟수 3 증가</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>전투 시작 시 자신의 정신력이\n- 0 이상이면, 이번 턴 동안 [Laceration] 위력과 횟수 부여량 +2\n- 0 미만이면, 이번 턴 동안 모든 스킬의 코인이 [SuperCoin]으로 변경되고 피해량 +50%</u></b></mark></color>
   źródło: Passive-a1c971.json :: dataList[id=138904].desc
   EN: Encounter Start: Gain [BloodthirstHard]\n\n<color=#ff6000><mark=#ff000040><b><u>Encounter Start: Inflict 3 [Laceration] and +3 [Laceration] Count on all Sinners\n- For Sinners who Substitute in, this effect triggers in the turn said Sinners enter the battlefield\nTurn Start: Inflict +3 [Laceration] Count on Sinners without [Laceration]</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>Combat Start:\n- At 0+ SP, this unit inflicts an additional 2 [Laceration] Potency and Count\n- At less than 0 SP, converts Coins of all Skills into [SuperCoin]s and deal +50% damage</u></b></mark></color>
   PL: Na początku spotkania zyskuje [BloodthirstHard]\n\n<color=#ff6000><mark=#ff000040><b><u>Na początku sceny nakłada 3 [Laceration] i zwiększa Licznik [Laceration] o 3 na wszystkich Grzesznikach\n- Grzesznicy, którzy Weszli z rezerwy, otrzymują ten efekt w turze, w której wchodzą na pole bitwy\nNa początku tury zwiększa Licznik [Laceration] o 3 Grzesznikom bez [Laceration]</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>Na początku walki przy Poczytalności\n- 0 lub wyższej nakłada o 2 więcej Mocy i Licznika [Laceration] w tej turze\n- poniżej 0 w tej turze wszystkie monety Umiejętności stają się [SuperCoin]ami i zadaje +50% obrażeń</u></b></mark></color>

21. [AI · desc] 공격 적중 시, 자신의 체력 5 회복. 50% 확률로 [Laceration]을 1 부여
   źródło: Passive-a1c971.json :: dataList[id=9018101].desc
   EN: On Hit, heal 5 HP. 50% chance to inflict 1 [Laceration]
   PL: Przy trafieniu odzyskuje 5 HP. Z 50% szansą nakłada 1 [Laceration]

22. [AI · desc] 전투 시작 시 두명 이상의 타겟이 되었다면, [Protection] 1, [ParryingResultUp] 1. [PlusCoinValueUp] 1 얻음
   źródło: Passive-a1c971.json :: dataList[id=9018102].desc
   EN: Combat Start: if this unit is targeted by 2+ units, gain 1 [Protection], 1 [ParryingResultUp], and 1 [PlusCoinValueUp]
   PL: Na początku walki, jeżeli jest celem 2+ jednostek, zyskuje 1 [Protection], 1 [ParryingResultUp] i 1 [PlusCoinValueUp]

23. [AI · desc] 공격 종료시 대상을 흐트러짐 상태로 만들거나 처치했다면, 스테이지 시작시 최대 체력의 20%만큼 최대 체력 증가[TabExplain] (최대 100% 증가)
   źródło: Passive-a1c971.json :: dataList[id=9018103].desc
   EN: Attack End: If the target is either Staggered or defeated, raise this unit's max HP by 20% of the max HP at Encounter Start (max +100%)
   PL: Na koniec ataku, jeżeli Ogłuszyła cel albo go pokonała, na początku sceny zwiększa Maks. HP o 20% Maks. HP[TabExplain] (maks. +100%)

24. [AI · desc] 턴 종료시 자신의 공격 스킬을 적중 시키지 못했다면, 다음 턴에 속도 최솟값, 최댓값 1 증가, [AttackDmgUp] 3 얻음
   źródło: Passive-a1c971.json :: dataList[id=9018104].desc
   EN: Turn End: If this unit failed to hit with its Attack Skills, raise Min & Max Speed values by 1 and gain 3 [AttackDmgUp] next turn
   PL: Na koniec tury, jeżeli nie trafiła żadną własną Umiejętnością ataku, zyskuje w następnej turze Minimalną i Maksymalną Szybkość +1 oraz 3 [AttackDmgUp]

25. [AI · desc] 전투 시작 시, 자신을 타겟한 인격 수당 [Vulnerable] 1 얻음 (최대 5)\n전투 시작 시, 모든 적이 자신을 공격한다면, 공격 가중치 +1\n- 적 수만큼 공격 레벨 증가 1, 체력을 회복할 때, 5 추가로 회복
   źródło: Passive-a1c971.json :: dataList[id=9018105].desc
   EN: Combat Start: Gain 1 [Vulnerable] for every Identity that targeted this unit (max 5)\nCombat Start: If all enemies attack this unit, Atk Weight +1\n- Gain Offense Level equal to the number of enemies; when this unit heals, heal 5 additional HP
   PL: Na początku walki zyskuje 1 [Vulnerable] za każdą Tożsamość, która ją wskazała jako cel (maks. 5)\nNa początku walki, jeżeli wszyscy wrogowie ją atakują, Waga ataku +1\n- Zyskuje Poziom Ataku równy liczbie wrogów; przy odzyskiwaniu HP odzyskuje dodatkowo 5 HP

26. [AI · desc] 공격 적중 시 체력과 정신 피해를 같이 입힘
   źródło: Passive-a1c971.json :: dataList[id=9018106].desc
   EN: On Hit, inflict both HP and SP damage
   PL: Przy trafieniu zadaje jednocześnie obrażenia HP i Poczytalności

27. [AI · desc] 턴 시작 시, 정신력이 0 미만이면 5 ~ 20만큼 회복함
   źródło: Passive-a1c971.json :: dataList[id=9018201].desc
   EN: Turn Start: at less than 0 SP, heal 5~20 SP
   PL: Na początku tury, przy Poczytalności poniżej 0, odzyskuje 5~20 Poczytalności

28. [AI · desc] 피격 시 다음 턴에 [ParryingResultUp] 1, [Agility] 1 얻음 (최대 2)
   źródło: Passive-a1c971.json :: dataList[id=9018202].desc
   EN: When hit, gain 1 [ParryingResultUp] and 1 [Agility] next turn (max 2)
   PL: Przy otrzymaniu trafienia zyskuje w następnej turze 1 [ParryingResultUp] i 1 [Agility] (maks. 2)

29. [AI · desc] 공격 스킬로 적 처치 시, 모든 적에게 정신력 10 피해.
   źródło: Passive-walpu2.json :: dataList[id=814702].desc
   EN: When this unit defeats an enemy with an Attack Skill, deal 10 SP damage to all enemies.
   PL: Przy pokonaniu wroga Umiejętnością ataku zadaje 10 obrażeń Poczytalności wszystkim wrogom.

30. [AI · desc] 공격 스킬로 적을 흐트러짐 혹은 처치 시, 자신의 체력 50 회복 (본체, 부위 둘 다 회복)
   źródło: Passive-walpu2.json :: dataList[id=814801].desc
   EN: When Staggering or Defeating an enemy with an Attack Skill, this unit heals 50 HP (Both Core and Part)
   PL: Przy Ogłuszeniu albo pokonaniu wroga Umiejętnością ataku odzyskuje 50 HP (odzyskuje Rdzeń i Party)

31. [AI · desc] 전투 중 아군이 죽었다면, 다음 턴에 속박 1, 공격 위력 증가 1, 피해량 증가 3을 얻음.
   źródło: Passive-walpu2.json :: dataList[id=814901].desc
   EN: If an ally is defeated in Combat, gain 1 Bind, 1 Attack Power Up, and 3 Damage Up next turn.
   PL: Jeżeli sojusznik ginie w walce, zyskuje w następnej turze 1 Spętanie, 1 Wzrost Mocy Ataku i 3 Wzrost Obrażeń.

32. [AI · desc] 이 캐릭터가 사망하면 모든 적에게 다음 턴에 피해량 증가 5를 부여. 이 효과는 중첩되지 않는다.
   źródło: Passive-walpu2.json :: dataList[id=814902].desc
   EN: If this unit dies, apply 5 Damage Up next turn to all enemies. This effect does not stack.
   PL: Jeżeli ta jednostka ginie, nakłada 5 Wzrost Obrażeń na wszystkich wrogów w nast. turze. Efekt się nie kumuluje.

33. [AI · desc] 녹빛여명 - 의문 - δ를 제외한 아군이 없다면, 의문과 생명의 효과가 2배로 적용됨.
   źródło: Passive-walpu2.json :: dataList[id=815001].desc
   EN: If there are no other allies than Dawn of Green - Doubt - δ, double the effects of 'Doubt' and 'Life'.
   PL: Jeżeli nie ma innych sojuszników poza Zielonym Świtem - Wątpliwość - δ, efekty Wątpliwości i Życia działają 2 razy mocniej.

34. [AI · desc] 이 캐릭터가 살아있으면 턴 종료 시 적이 생성되지 않는다.
   źródło: Passive-walpu2.json :: dataList[id=815002].desc
   EN: If this unit is alive, no enemies are generated at Turn End.
   PL: Jeżeli ta jednostka żyje, na koniec tury nie generują się żadni wrogowie.

35. [AI · desc] 마법소녀 인격 또는 마법소녀 E.G.O 출격 인원 수가 일정 수 이상이면 아래 효과 발동 (인격, E.G.O 중복 적용 가능)\n(2) 아군 마법소녀 인격 또는 마법소녀 E.G.O의 스킬 피해량 +10%
   źródło: Passive_Ego.json :: dataList[id=50001].desc
   EN: Activate the following effects based on the number of "Magical Girl" Identities or "Magical Girl" E.G.O on the field (Identities and E.G.O are counted together)\n(2) Allied "Magical Girl" Identity's or allied "Magical Girl" E.G.O's Skills deal +10% damage
   PL: wywołuje poniższe efekty w zależności od liczby Tożsamości „Magiczna Dziewczynka" lub E.G.O „Magiczna Dziewczynka" na polu (Tożsamości i E.G.O liczone łącznie)\n(2) Umiejętności sojuszniczych Tożsamości „Magiczna Dziewczynka" lub sojuszniczego E.G.O „Magiczna Dziewczynka" zadają +10% obrażeń

36. [AI · desc] (3) 모든 아군의 빼기 코인 스킬 피해량 +10%\n'눈물로 벼려낸 검' E.G.O 스킬로 메인 타겟인 적에게 공격 종료시, [DespairKnightEGOAlly] 1 부여 (턴당 1회)
   źródło: Passive_Ego.json :: dataList[id=50002].desc
   EN: (3) All allies' Minus Coin Skills deal +10% damage\nAt Attack End against the enemy main target of "The Sword Sharpened with Tears" E.G.O Skill, inflict 1 [DespairKnightEGOAlly] (once per turn)
   PL: (3) Umiejętności sojuszników z Monetą Minus zadają +10% obrażeń\nna koniec ataku na wroga będącego celem głównym Umiejętności E.G.O „The Sword Sharpened with Tears", nakłada 1 [DespairKnightEGOAlly] (1 raz na turę)

37. [AI · desc] [SynergyActivationConditions]\n다음 [SynergyActivationConditions_ForthMatchFlame]을 만족한 4번째 성냥불 E.G.O가\n편성된 수에 따라 아래 효과 발동 (전투에 참여하지 않은 인격 포함)\n\n[SynergyActivationEffect]\n(2) 편성 창에 편성된 [PersonalityCombustion] 수가 3/5/7/10명 이상이면,\n4번째 성냥불 E.G.O의 피해량 20/40/60/80% 증가\n- 전투에 참여하지 않은 인격 포함\n- 해당 E.G.O 스킬의 공격 가중치보다 낮은 대상 1당, 피해량 +20%
   źródło: Passive_Ego.json :: dataList[id=50003].desc
   EN: [SynergyActivationConditions]\nActivate the [SynergyActivationEffect] based on the number of equipped 4th Match Flame E.G.O that meet the conditions stipulated in [SynergyActivationConditions_ForthMatchFlame] (includes Identities not on the field)\n\n[SynergyActivationEffect]\n(2) If 3+/5+/7+/10+ [PersonalityCombustion]s are equipped in the Team Loadout, 4th Match Flame E.G.O deals +20%/+40%/+60%/+80% damage\n- Includes Identities not on the field\n- Deal +20% damage for every excess Atk Weight beyond the # of actual targets
   PL: [SynergyActivationConditions]\nwywołuje [SynergyActivationEffect] w zależności od liczby wyposażonych E.G.O „4. Płomyk Zapałki" spełniających warunki z [SynergyActivationConditions_ForthMatchFlame] (wliczając Tożsamości nieuczestniczące w walce)\n\n[SynergyActivationEffect]\n(2) jeżeli w Oknie Składu wyposażono 3/5/7/10 lub więcej [PersonalityCombustion], E.G.O „4. Płomyk Zapałki" zadaje +20%/+40%/+60%/+80% obrażeń\n- wliczając Tożsamości nieuczestniczące w walce\n- zadaje +20% obrażeń za każdego 1 celu poniżej Wagi Ataku tej Umiejętności E.G.O

38. [AI · desc] (3) 4번째 성냥불 E.G.O 스킬 공격 종료 시, 적중한 모든 타겟의 [BurningMatch] 횟수가 1 증가하고 적중한 대상에게 25만큼 [BurningMatch] 위력을 무작위로 나누어 부여 (각 E.G.O마다 턴당 1회 발동)
   źródło: Passive_Ego.json :: dataList[id=50004].desc
   EN: (3) At 4th Match Flame E.G.O Skill Attack End, inflict +1 [BurningMatch] Count on all targets hit and randomly inflict 25 [BurningMatch] Potency between targets hit (once per turn per E.G.O)
   PL: (3) na koniec ataku Umiejętności E.G.O „4. Płomyk Zapałki", zwiększa Licznik [BurningMatch] wszystkich trafionych celów o 1 i losowo rozdziela 25 Siły [BurningMatch] między trafionych celów (uruchamia się 1 raz na turę na każde E.G.O)
