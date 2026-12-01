# Zwrotka AI K14 — angielskie nazwy jednostek i Umiejętności w tekstach AI (E-104)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K14_nazwy_jednostek.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passives` · elementów: 190

1. [AI · desc] 편성창에서\n- <noparse>쐐기 사무소</noparse> 해결사 돈키호테를 편성하면, 자동으로 싱클레어의 인격이 <noparse>쐐기 사무소</noparse> 해결사 싱클레어로 편성됨\n- <noparse>쐐기 사무소</noparse> 해결사 싱클레어가 편성 해제되면, 자동으로 돈키호테의 인격이 <noparse>쐐기 사무소</noparse> 해결사가 아닌 가장 최근 편성했던 인격으로 편성됨 (편성창 진입 시점에 이미 <noparse>쐐기 사무소</noparse> 해결사 인격으로 편성된 상태라면, 편성 해제될 때 LCB 수감자 돈키호테로 편성됨)\n\n턴 시작 시부터 전투 시작 전까지 자신의 속도가 아군 <noparse>쐐기 사무소</noparse> 해결사 싱클레어 인격의 속도보다 느리면, 속도가 같아지도록 자신의 속도가 증가함 (둘 중 하나라도 정신력이 -45이거나 속도 고정 효과가 있으면, 이 효과는 발동하지 않음)
   źródło: Passives.json :: dataList[id=1031602].desc
   EN: In the Team Loadout menu:\n- Equipping <noparse>Wedge Office</noparse> Fixer Don Quixote automatically equips Sinclair's Identity as <noparse>Wedge Office</noparse> Fixer Sinclair\n- When <noparse>Wedge Office</noparse> Fixer Sinclair is unequipped, automatically equip the most recently equipped Identity that isn't <noparse>Wedge Office</noparse> Fixer Don Quixote (If <noparse>Wedge Office</noparse> Fixer Don Quixote Identity was already equipped when entering the Team Loadout menu, removing this Identity will automatically equip the LCB Sinner Don Quixote Identity instead)\n\nFrom Turn Start ~ before Combat Start: If this unit's Speed is slower than allied <noparse>Wedge Office</noparse> Fixer Sinclair Identity's Speed, become faster until their Speed values are equal (this effect does not activate if either of the two Identities is at -45 SP, or is under an effect that fixes their Speed)
   PL: W oknie składu drużyny:\n- Przy wybraniu Fiksera Biura Klina Don Quixote Tożsamość Sinclaira zostaje automatycznie ustawiona jako Fikser Biura Klina Sinclair\n- Przy odłożeniu Fiksera Biura Klina Sinclair automatycznie zostaje ustawiona ostatnio wybrana Tożsamość Sinclaira, która nie jest Fikserem Biura Klina Don Quixote (jeżeli w momencie wejścia do okna składu drużyny wybraną Tożsamością był już Fikser Biura Klina Don Quixote, po odłożeniu tej Tożsamości automatycznie ustawia się Grzesznik LCB Don Quixote)\n\nOd początku tury do rozpoczęcia walki: jeżeli Szybkość tej jednostki jest niższa niż Szybkość sojuszniczej Tożsamości Fiksera Biura Klina Sinclair, jej Szybkość rośnie do ich zrównania (efekt nie działa, gdy którakolwiek z tych Tożsamości ma -45 Poczytalności albo jest pod efektem blokującym Szybkość)

2. [AI · desc] 아군 <noparse>새벽 사무소</noparse> 해결사 파우스트 인격이 ‘정오의 해체’ 스킬 사용 시, 해당 스킬의 1코인이 아래 효과 얻음 (턴당 1회)\n- [ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 돈키호테\n· [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가\n· [OnSucceedAttack] [Vibration] 2 부여\n· [OnSucceedAttack] [WedgeMarkYellow] 1 부여\n· [OnSucceedAttack] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedgeDawn] 1 증가
   źródło: Passives.json :: dataList[id=1031604].desc
   EN: When the allied <noparse>Dawn Office</noparse> Fixer Faust Identity uses the "Dismemberment at High Noon" Skill, the Skill's Coin 1 gains the following effects (once per turn):\n- [ComboSkill]: <noparse>Wedge Office</noparse> Fixer Don Quixote\n  · [OnSucceedAttack] Inflict 2 [Combustion] and +2 [Combustion] Count\n  · [OnSucceedAttack] Inflict 2 [Vibration]\n  · [OnSucceedAttack] Inflict 1 [WedgeMarkYellow]\n  · [OnSucceedAttack] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 1 [ComboWedgeDawn]
   PL: Gdy sojusznicza Tożsamość Fikserki Biura Świtu[TabExplain] Faust użyje Umiejętności „Rozczłonkowanie w Południe”, moneta 1 tej Umiejętności zyskuje poniższe efekty (1 raz na turę):\n- [ComboSkill]: Fikser Biura Klina[TabExplain] Don Quixote\n· [OnSucceedAttack] Nakłada 2 [Combustion] i zwiększa Licznik [Combustion] o 2\n· [OnSucceedAttack] Nakłada 2 [Vibration]\n· [OnSucceedAttack] Nakłada 1 [WedgeMarkYellow]\n· [OnSucceedAttack] Tożsamość sojusznicza <noparse>Biura Klina</noparse> — Szefowa Otis zyskuje 1 [ComboWedgeDawn]

3. [AI · desc] 전장에 등장 시, [NoirSuitAlly] 25 얻음\n\n턴 시작 시,\n- 자신의 최대 체력의 ([NoirSuitAlly]\n+ [RealisationAlly])/5%만큼 보호막 얻음\n- [RealisationAlly]가 있으면, ‘트리플 스탬피드 스티칭’이 ‘원 킥 - 쿠튀르 뮐티플’로 적용됨
   źródło: Passives.json :: dataList[id=1041603].desc
   EN: Upon entering the field, gain 25 [NoirSuitAlly]\n\nTurn Start:\n- Gain Shield equal to (([NoirSuitAlly] + [RealisationAlly]) / 5)% of this unit's max HP\n- If this unit has [RealisationAlly], convert "Triple Stamped Stitching" into "Single Kick - Couture Multiple"
   PL: Przy wejściu na pole zyskuje 25 [NoirSuitAlly]\n\nNa początku tury\n- zyskuje Tarczę równą (([NoirSuitAlly]\n+ [RealisationAlly]) / 5)% Maks. HP\n- jeżeli ma [RealisationAlly], „Potrójny Podbijany Ścieg” stosuje się jako „Single Kick - Couture Multiple”

4. [AI · desc] 전투 중 누적으로 자신의 [ChargeNoirAlly] 횟수를\n10 소모할 때마다 [ChargeNoirAlly] 위력 1 얻음\n\n턴 종료 시 자신의 [ChargeNoirAlly] 위력이 3 미만이면, [ChargeNoirAlly] 횟수를 전부 소모하여\n(소모한 수치 x 5)만큼 다음 턴에 보호막을 얻음\n\n자신의 [ChargeNoirAlly] 위력이 3 이상이면, [ChargeNoirAlly] 횟수가 12 미만일 때\n자신의 기본 스킬로 획득하는 [ChargeNoirAlly] 횟수 획득량 +1\n\n기본 공격 스킬 사용 시,\n- 대상의 [Vibration] 위력이 6 이상이면, 코인 위력 +1\n- 자신의 [ChargeNoirAlly] 위력이 3 이상이면, 코인 위력 +1\n- 피해량 +(자신의 [ChargeNoirAlly] 위력 x 2)% (최대 10%)\n· ‘트리플 스탬피드 스티칭’, ‘원 킥 - 쿠튀르 뮐티플’이면,\n대신 피해량 +(자신의 [ChargeNoirAlly] 위력 x 4)% (최대 20%)
   źródło: Passives.json :: dataList[id=1041604].desc
   EN: Gain 1 [ChargeNoirAlly] Potency for every 10 cumulative [ChargeNoirAlly] Count this unit consumes in this Encounter\n\nTurn End: At fewer than 3 [ChargeNoirAlly] Potency, consume all [ChargeNoirAlly] Count to gain ([ChargeNoirAlly] Count consumed x 5) Shield next turn\n\nAt 3+ [ChargeNoirAlly] Potency, this unit's Base Skills gain +1 more [ChargeNoirAlly] Count when this unit has fewer than 12 [ChargeNoirAlly] Count\n\nOn Base Attack Skill Use,\n- If target has 6+ [Vibration] Potency, Coin Power +1\n- At 3+ [ChargeNoirAlly] Potency, Coin Power +1\n- Deal +([ChargeNoirAlly] Potency x 2)% damage (max 10%)\n· If the said Skill is "Triple Stamped Stitching" or "Single Kick - Couture Multiple", deal +([ChargeNoirAlly] Potency x 4)% damage instead (max 20%)
   PL: Za każde łączne zużycie 10 własnego Licznika [ChargeNoirAlly] podczas walki zyskuje 1 Mocy [ChargeNoirAlly]\n\nNa koniec tury poniżej 3 Mocy [ChargeNoirAlly] zużywa całe Liczniki [ChargeNoirAlly], aby zyskać (zużyta wartość x 5) Tarczy w następnej turze\n\nPrzy 3+ Mocy [ChargeNoirAlly] podstawowe Umiejętności tej jednostki zyskują o 1 więcej Licznika [ChargeNoirAlly], gdy ma poniżej 12 Licznika [ChargeNoirAlly]\n\nPrzy użyciu podstawowej Umiejętności ataku,\n- Jeżeli cel ma 6+ Mocy [Vibration], Moc Monet +1\n- Przy 3+ Mocy [ChargeNoirAlly] Moc Monet +1\n- Zadaje +(własna Moc [ChargeNoirAlly] x 2)% obrażeń (maks. 10%)\n· Jeżeli tą Umiejętnością jest „Potrójny Podbijany Ścieg” albo „Single Kick - Couture Multiple”, zamiast tego zadaje +(własna Moc [ChargeNoirAlly] x 4)% obrażeń (maks. 20%)

5. [AI · desc] 편성창에서\n- <noparse>쐐기 사무소</noparse> 해결사 싱클레어를 편성하면, 자동으로 돈키호테의 인격이 <noparse>쐐기 사무소</noparse> 해결사 돈키호테로 편성됨\n- <noparse>쐐기 사무소</noparse> 해결사 돈키호테가 편성 해제되면, 자동으로 싱클레어의 인격이 <noparse>쐐기 사무소</noparse> 해결사가 아닌 가장 최근 편성했던 인격으로 편성됨 (편성창 진입 시점에 이미 <noparse>쐐기 사무소</noparse> 해결사 인격으로 편성된 상태라면, 편성 해제될 때 LCB 수감자 싱클레어로 편성됨)\n\n턴 시작 시부터 전투 시작 전까지 자신의 속도가 아군 <noparse>쐐기 사무소</noparse> 해결사 돈키호테 인격의 속도보다 느리면, 속도가 같아지도록 자신의 속도가 증가함 (둘 중 하나라도 정신력이 -45이거나 속도 고정 효과가 있으면, 이 효과는 발동하지 않음)
   źródło: Passives.json :: dataList[id=1101702].desc
   EN: In the Team Loadout menu:\n- Equipping <noparse>Wedge Office</noparse> Fixer Sinclair automatically equips Don Quixote's Identity as <noparse>Wedge Office</noparse> Fixer Don Quixote\n- When <noparse>Wedge Office</noparse> Fixer Don Quixote is unequipped, automatically equip the most recently equipped Identity that isn't <noparse>Wedge Office</noparse> Fixer Sinclair (If <noparse>Wedge Office</noparse> Fixer Sinclair Identity was already equipped when entering the Team Loadout menu, removing this Identity will automatically equip the LCB Sinner Sinclair Identity instead)\n\nFrom Turn Start ~ before Combat Start: If this unit's Speed is slower than allied <noparse>Wedge Office</noparse> Fixer Don Quixote Identity's Speed, become faster until their Speed values are equal (this effect does not activate if either of the two Identities is at -45 SP, or is under an effect that fixes their Speed)
   PL: W menu wyposażenia drużyny:\n- Wybranie Fiksera <noparse>Biura Klina</noparse> Sinclair automatycznie wybiera Tożsamość Don Quixote jako Fikser <noparse>Biura Klina</noparse> Don Quixote\n- Odwołanie Fiksera <noparse>Biura Klina</noparse> Don Quixote automatycznie wybiera Tożsamość Sinclair jako najnowszą wybraną Tożsamość, która nie jest Fikserem <noparse>Biura Klina</noparse> Sinclair (jeżeli Tożsamość Fikser <noparse>Biura Klina</noparse> Sinclair była już wybrana przy wejściu do menu wyposażenia, jej odwołanie automatycznie wybierze Grzesznik LCB Sinclair)\n\nOd początku tury do rozpoczęcia walki, jeżeli Szybkość jest niższa niż Szybkość sojusznika Tożsamości Fikser <noparse>Biura Klina</noparse> Don Quixote, Szybkość rośnie, aż wartości się zrównają (ten efekt nie uruchamia się, jeżeli którakolwiek z tych dwóch Tożsamości ma -45 Poczytalności albo działa na nią efekt unieruchamiający Szybkość)

6. [AI · desc] 아군 <noparse>새벽 사무소</noparse> 해결사 파우스트 인격이 ‘정오의 해체’ 스킬 사용 시, 해당 스킬의 2코인이 아래 효과 얻음 (턴당 1회)\n- [ComboSkill] : <noparse>쐐기 사무소</noparse> 해결사 싱클레어\n· [OnSucceedAttack] [Combustion] 2 부여, [Combustion] 횟수 2 증가\n· [OnSucceedAttack] [Vibration] 2 부여\n· [OnSucceedAttack] [WedgeMarkGreen] 1 부여\n· [OnSucceedAttack] 아군 <noparse>쐐기 사무소</noparse> 대표 오티스 인격의 [ComboWedgeDawn] 1 증가
   źródło: Passives.json :: dataList[id=1101704].desc
   EN: When the allied <noparse>Dawn Office</noparse> Fixer Faust Identity uses the "Dismemberment at High Noon" Skill, the Skill's Coin 2 gains the following effects (once per turn):\n- [ComboSkill]: <noparse>Wedge Office</noparse> Fixer Sinclair\n  · [OnSucceedAttack] Inflict 2 [Combustion] and +2 [Combustion] Count\n  · [OnSucceedAttack] Inflict 2 [Vibration]\n  · [OnSucceedAttack] Inflict 1 [WedgeMarkGreen]\n  · [OnSucceedAttack] Allied <noparse>Wedge Office</noparse> Rep Outis Identity gains 1 [ComboWedgeDawn]
   PL: Gdy sojusznik Tożsamości <noparse>Dawn Office</noparse> Fikser Faust używa Umiejętności „Rozczłonkowanie w Południe”, moneta 2 tej Umiejętności zyskuje poniższe efekty (1 raz na turę):\n- [ComboSkill]: Fikser <noparse>Biura Klina</noparse> Sinclair\n· [OnSucceedAttack] Nakłada 2 [Combustion] i zwiększa Licznik [Combustion] o 2\n· [OnSucceedAttack] Nakłada 2 [Vibration]\n· [OnSucceedAttack] Nakłada 1 [WedgeMarkGreen]\n· [OnSucceedAttack] Sojusznik Tożsamości Szef <noparse>Biura Klina</noparse> Outis zyskuje 1 [ComboWedgeDawn]

7. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[SapsareeCooking] 보유 시, 턴의 마지막 순서에 ‘앗! 제 식사시간인거예요’ 스킬 사용</u></b></mark></color>\n(자신을 제외한 모든 대상이 사망했거나, 흐트러짐 상태에서는 발동하지 않음)\n턴 종료 시 ‘앗! 제 식사시간인거예요’ 스킬을 사용하지 못했다면, [SapsareeHungry] 1 얻음
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=147402].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>If this unit has [SapsareeCooking], use the "Aah! I'm on lunch break, you hear?" Skill at the very end of the turn</u></b></mark></color>\n(does not activate if all other targets are defeated, or if this unit is Staggered)\nTurn End: If this unit failed to use the "Aah! I'm on lunch break, you hear?" Skill, gain 1 [SapsareeHungry]
   PL: <color=#ff6000><mark=#ff000040><b><u>jeżeli ta jednostka ma [SapsareeCooking], używa na samym końcu tury Umiejętności „Ach! To czas mojego lunchu, rozumiecie?”</u></b></mark></color>\n(nie uruchamia się, jeżeli wszystkie inne cele zostały pokonane albo ta jednostka jest Przełamana)\nKoniec tury: jeżeli ta jednostka nie użyła Umiejętności „Ach! To czas mojego lunchu, rozumiecie?”, zyskuje 1 [SapsareeHungry]

8. [AI · desc] 턴 종료 시 수셰프가 스킬 '앗! 제 식사시간인거예요'를 사용하지 못했다면, [SapsareeHungry] 1 얻음
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=147503].desc
   EN: Turn End: If Sous Chef failed to use the "Aah! I'm on lunch break, you hear?" Skill, gain 1 [SapsareeHungry]
   PL: Koniec tury: jeżeli Sous Chef nie użył Umiejętności „Ach! To czas mojego lunchu, rozumiecie?”, zyskuje 1 [SapsareeHungry]

9. [AI · desc] 턴 시작 시, 다음 효과 발동\n<color=#ff6000><mark=#ff000040><b><u>- [Wariness]이 10인 수감자가 1명 이상 있으면, 공격 슬롯 하나가 추가되고 해당 슬롯에 스킬 '경고방송' 장착</u></b></mark></color>\n- [ReliefSense]를 보유하지 않은 모든 수감자에게 [Wariness] 1 부여\n- [HorribleTerror]을 보유한 인격 1명당, [HorribleEat] 1 얻음\n\n<color=#ff6000><mark=#ff000040><b><u>수감자에게 스킬로 적중당하면,</u></b></mark></color> 해당 스킬 공격 종료 시 그 스킬로 적중당한 횟수만큼 대상 수감자에게 <color=#ff6000><mark=#ff000040><b><u>[Wariness] 부여</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=148102].desc
   EN: Turn Start: Activate the effects below\n<color=#ff6000><mark=#ff000040><b><u>-If 1 or more Sinners have 10 [Wariness], gain an Attack Slot and equip the "Warning Announcement" Skill on the said Slot</u></b></mark></color>\n- Apply 1 [Wariness] on all Sinners that do not have [ReliefSense]\n- Gain 1 [HorribleEat] for every Identity that has [HorribleTerror]\n\n<color=#ff6000><mark=#ff000040><b><u>When hit by a Sinner's Skill:</u></b></mark></color>\nAt Attack End of the said Skill, <color=#ff6000><mark=#ff000040><b><u>apply [Wariness]</u></b></mark></color> on the said Sinner equal to the number of times this unit was hit by that Skill
   PL: Początek tury: uruchamia następujące efekty\n<color=#ff6000><mark=#ff000040><b><u>- jeżeli 1+ Grzeszników ma 10 [Wariness], zyskuje dodatkowy slot ataku i zakłada na tym slocie Umiejętność „Komunikat Ostrzegawczy”</u></b></mark></color>\n- nakłada 1 [Wariness] na wszystkich Grzeszników nieposiadających [ReliefSense]\n- zyskuje 1 [HorribleEat] za każdą Tożsamość mającą [HorribleTerror]\n\n<color=#ff6000><mark=#ff000040><b><u>przy trafieniu Umiejętnością Grzesznika,</u></b></mark></color> po zakończeniu ataku tej Umiejętności <color=#ff6000><mark=#ff000040><b><u>nakłada [Wariness]</u></b></mark></color> na tego Grzesznika w liczbie równej liczbie trafień tą Umiejętnością

10. [AI · desc] 턴 시작 시 <color=#ff6000><mark=#ff000040><b><u>[ReliefSense]가 3인 수감자가 1명 이상 있으면, 공격 슬롯 하나가 추가되고 해당 슬롯에 스킬 '들어줘서… 고맙다…' 장착</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=148103].desc
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>-If 1 or more Sinners have 3 [ReliefSense], gain an Attack Slot and equip the "Thank you... for listening..." Skill on the said Slot</u></b></mark></color>
   PL: Początek tury: <color=#ff6000><mark=#ff000040><b><u>- jeżeli 1+ Grzeszników ma 3 [ReliefSense], zyskuje dodatkowy slot ataku i zakłada na tym slocie Umiejętność „Dziękuję... za wysłuchanie...”</u></b></mark></color>

11. [AI · desc] 턴 시작 시 자신에게 [Gourmandise]가 없으며, <color=#ff6000><mark=#ff000040><b><u>자신의 [ChargeRouge] 횟수가 15 이상이면, [ChargeRouge] 횟수를 모두 소모하고 [Gourmandise] 얻음</u></b></mark></color>\n\n[Gourmandise]가 있는 상태에서 다음 효과 얻음\n- 스킬 사용 시 자신의 [Laceration] 횟수 3 증가\n- 스킬 적중 시 [Laceration] 1 얻음\n- 부위 피격 시 [BuffetSick] 1 얻음\n- 합 패배 시 [BuffetSick] 3 얻음\n- 대상 처치 시 대상의 [BloodyMucus]이 3 이상이면, 다음 턴에 '붉은 신의 뜯긴 살점' 생성\n- 전투 종료 시 [BloodyMucus]을 보유한 적 1명당 정신력 3 회복\n\n턴 종료 시 [Gourmandise] 효과가 소멸할 때, <color=#ff6000><mark=#ff000040><b><u>자신이 보유한 [BuffetSick]의 총합이 30 이상이면</u></b></mark></color>, 다음 턴에 패턴이 약화되며 전장의 '붉은 신의 뜯긴 살점'이 흐트러짐 상태가 됨\n\n※[BloodyMucus]은 <color=#ff6000><mark=#ff000040><b><u>E.G.O 스킬, 수비 스킬 사용</u></b></mark></color>으로 수치를 감소시킬 수 있음\n※'붉은 신의 뜯긴 살점'은 사망한 대상의 [BloodyMucus]만큼 [DeterioratingBody]을 얻음\n※[DeterioratingBody]을 보유한 '붉은 신의 뜯긴 살점'은 사망하지 않음\n※'붉은 신의 뜯긴 살점'은 전장에 최대 3마리까지 생성됨
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=148402].desc
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>At 15+ [ChargeRouge] Count, if this unit does not have [Gourmandise], consume all [ChargeRouge] Count on self and gain [Gourmandise]</u></b></mark></color>\n\nGain the following effects while this unit has [Gourmandise]:\n- On Skill Use, gain +3 [Laceration] Count\n- On Hit, gain 1 [Laceration]\n- When hit on one of its Parts, gain 1 [BuffetSick]\n- On Clash Lose, gain 3 [BuffetSick]\n- On Kill, if target has 3+ [BloodyMucus], generate "Ripped Flesh of the Crimson God" next turn\n- Combat End: Heal 3 SP for every enemy that has [BloodyMucus]\n\nTurn End: <color=#ff6000><mark=#ff000040><b><u>If this unit has 30+ [BuffetSick]</u></b></mark></color> when [Gourmandise] expires, next turn, weaken this unit's patterns and Stagger "Ripped Flesh of the Crimson God" units on the field\n\n※ [BloodyMucus] Stack can be reduced by the following means: <color=#ff6000><mark=#ff000040><b>E.G.O Skill Use and Defense Skill Use</u></b></mark></color>\n※ "Ripped Flesh of the Crimson God" gains [DeterioratingBody] equal to [BloodyMucus] on the defeated target\n※ "Ripped Flesh of the Crimson God" that has [DeterioratingBody] cannot be defeated\n※ Up to 3 "Ripped Flesh of the Crimson God" can be generated on the field
   PL: Początek tury: <color=#ff6000><mark=#ff000040><b><u>przy 15+ Licznika [ChargeRouge], jeżeli ta jednostka nie ma [Gourmandise], zużywa wszystkie Liczniki [ChargeRouge] tej jednostki i zyskuje [Gourmandise]</u></b></mark></color>\n\ndopóki ta jednostka ma [Gourmandise], zyskuje następujące efekty:\n- przy użyciu Umiejętności zyskuje 3 Licznika [Laceration]\n- przy trafieniu zyskuje 1 [Laceration]\n- przy trafieniu w którąś ze swoich Części zyskuje 1 [BuffetSick]\n- Po przegranej w Starciu zyskuje 3 [BuffetSick]\n- przy zabiciu celu mającego 3+ [BloodyMucus] generuje w następnej turze „Wyrwane Ciało Karmazynowego Boga”\n- koniec walki: przywraca 3 SP za każdego wroga mającego [BloodyMucus]\n\nKoniec tury: <color=#ff6000><mark=#ff000040><b><u>jeżeli suma [BuffetSick] tej jednostki wynosi 30+</u></b></mark></color> w momencie wygaśnięcia [Gourmandise], w następnej turze osłabia swoje wzorce i Przełamuje jednostki „Wyrwane Ciało Karmazynowego Boga” na polu\n\n※ Stosy [BloodyMucus] można zmniejszyć przez: <color=#ff6000><mark=#ff000040><b><u>użycie Umiejętności E.G.O i Umiejętności obrony</u></b></mark></color>\n※ „Wyrwane Ciało Karmazynowego Boga” zyskuje [DeterioratingBody] równe [BloodyMucus] pokonanego celu\n※ „Wyrwane Ciało Karmazynowego Boga” mający [DeterioratingBody] nie zostaje pokonany\n※ na polu może powstać maks. 3 „Wyrwane Ciało Karmazynowego Boga”

12. [AI · desc] 턴 시작 시 자신의 [ChargeRouge]이 3, [ChargeRouge] 횟수가 10 이상이면 '공격적 마케팅' 사용\n\n자신의 잃은 체력 1%당 스킬 피해량 +1%
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=149302].desc
   EN: Turn Start: At 3+ [ChargeRouge] Potency and 10+ [ChargeRouge] Count, use "Aggressive Marketing" Skill\n\nSkills deal +1% damage for every 1% missing HP on self
   PL: Początek tury: przy 3+ Siły [ChargeRouge] i 10+ Licznika [ChargeRouge] używa Umiejętności „Agresywny Marketing”\n\nUmiejętności zadają +1% obrażeń za każde 1% utraconego HP tej jednostki

13. [AI · desc] 따갑게 내리쬐는 햇살의 영향으로 레벨이 상승한 상태\n\n스테이지 시작 시 [ChargeNoir] 위력 2, 횟수 15 얻음\n\n스테이지 시작 시 정신력 30으로 시작하고, 비휘발성 보호막 1000 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148305].desc
   EN: This unit's level is raised due to the influence of the shower of stinging sunshine\n\nEncounter Start: Gain 2 [ChargeNoir] Potency and +15 [ChargeNoir] Count\n\nStart the Encounter with 30 SP and 1000 persistent Shield
   PL: poziom tej jednostki jest podniesiony pod wpływem Deszczu Kłującego Słońca\n\nNa początku etapu: zyskuje 2 Siły [ChargeNoir] i +15 Licznika [ChargeNoir]\n\nrozpoczyna tę walkę z 30 SP i 1000 trwałej Tarczy

14. [AI · desc] 턴 시작시 전장에 존재하는 무두질된 죄수가 2개체 이하면, 추가 슬롯 생성\n턴 종료시 <color=#ff6000><mark=#ff000040><b><u>전장에 존재하는 무두질된 죄수</u></b></mark></color> 1개체당, 다음 턴에 [AttackDmgUp] 1 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=148801].desc
   EN: Turn Start: When there are 2 or fewer Tanned Prisoners on the field, gain additional Slot\nTurn End: Gain 1 [AttackDmgUp] next turn for every <color=#ff6000><mark=#ff000040><b><u>Tanned Prisoner on the field</u></b></mark></color>
   PL: Początek tury: jeżeli na polu jest 2 lub mniej Wygarbowanych Więźniów, tworzy dodatkowy slot\nKoniec tury: zyskuje 1 [AttackDmgUp] w następnej turze za każdego <color=#ff6000><mark=#ff000040><b><u>Wygarbowanego Więźnia na polu</u></b></mark></color>

15. [AI · desc] 사망 시, 이번 전투 동안 통제자의 방어 레벨이 영구적으로 1 감소
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149101].desc
   EN: On Death, the Overseer permanently loses 1 Defense Level for the rest of this Encounter
   PL: po śmierci Poziom Obrony Nadzorcy trwale maleje o 1 na resztę tej walki

16. [AI · desc] 수선사 아네트가\n- <color=#ff6000><mark=#ff000040><b><u>수감자에게 피격받을 때마다 자신의 최대 체력 0.8%만큼 흐트러짐 피해를 받음</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태가 되면,\n자신의 보호막, [FinishedFabric], [LargeTailoringShears]를 전부 잃고 [Vulnerable] 3 얻음</u></b></mark></color>\n\n턴 시작 시 자신의 체력이 60% 이하면,\n- 잃은 체력 20%당 [ResultEnhancement] 1, [SlashDamageUp] 1 얻음 (각각 최대 3)\n- ‘트리밍’의 마지막 코인, ‘커팅’의 두 번째 코인이 [SuperCoin]으로 변경됨
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149504].desc
   EN: Every time Annette the Alterationist is hit by a Sinner, <color=#ff6000><mark=#ff000040><b><u>raise Stagger Threshold equal to 0.8% HP</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>If this unit is Staggered, lose all Shield, [FinishedFabric], and [LargeTailoringShears]; then, gain 3 [Vulnerable]</u></b></mark></color>\n\nTurn Start: At 60% or less HP,\n- Gain 1 [ResultEnhancement] and 1 [SlashDamageUp] for every 20% missing HP (max 3 respectively)\n- Convert the final Coin of "Trimming" and Coin 2 of "Cutting" to [SuperCoin]
   PL: za każde trafienie Krawcowej Annette przez Grzesznika <color=#ff6000><mark=#ff000040><b><u>podnosi Próg Przełamania o wartość 0.8% HP</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>gdy przechodzi w Przełamanie, traci całą Tarczę, wszystkie [FinishedFabric] i [LargeTailoringShears], a następnie zyskuje 3 [Vulnerable]</u></b></mark></color>\n\nPoczątek tury: przy HP 60% lub mniej:\n- zyskuje 1 [ResultEnhancement] i 1 [SlashDamageUp] za każde 20% utraconego HP (maks. 3 każde)\n- ostatnia Moneta „Trimming” i druga Moneta „Cutting” zamieniają się w [SuperCoin]

17. [AI · desc] 전투 시작시 [AlriunePetal]을 1 얻음\n\n자신이 흐트러지면,\n- 다음 턴에 [Vulnerable]을 2 얻음\n- 수감자 및 조력자의 정신력을 20 회복\n- 흐트러짐에서 회복한 턴 시작시 [AlriunePetal]을 1로 초기화\n\n턴 시작시 [FlowerLaurelWreath]을 보유한 적이 없으면 <color=#ff6000><mark color=#ff000040><b><u>‘좋은 향기가 나는 월계관’을 장착함</color></mark></b></u>\n- ‘흙으로 돌아가고자 하는 소망을 품고’을 장착했을 경우 다음 턴에 장착함\n\n<color=#ff6000><mark color=#ff000040><b><u>[FlowerLaurelWreath] 효과를 보유하지 않은 적에게 스킬로 받는 피해량 -50%</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>[FlowerLaurelWreath] 효과를 보유한 적에게 스킬로 받는 피해량 +150%</color></mark></b></u>
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150102].desc
   EN: Combat Start: Gain 1 [AlriunePetal]\n\nIf this unit becomes Staggered,\n- Gain 2 [Vulnerable] next turn\n- Heal 20 SP on Sinners and Assist Units\n- Turn Start: If this unit recovered from Stagger, reset [AlriunePetal] to 1\n\nTurn Start: If no enemies have [FlowerLaurelWreath], <color=#ff6000><mark color=#ff000040><b><u>equip the "Fragrant Laurel Wreath" Skill</color></mark></b></u>\n- Equip the said Skill next turn if this unit equipped "Bearing the hope to return to dust..." this turn\n\n<color=#ff6000><mark color=#ff000040><b><u>Take -50% damage from Skills used by enemies that do not have [FlowerLaurelWreath]</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u> Take +150% damage from enemies that have [FlowerLaurelWreath]</color></mark></b></u>
   PL: Początek walki: zyskuje 1 [AlriunePetal]\n\njeżeli ta jednostka przechodzi w Przełamanie:\n- zyskuje 2 [Vulnerable] w następnej turze\n- przywraca 20 SP Grzesznikom i jednostkom wsparcia\n- Początek tury, w której doszła do siebie po Przełamaniu: resetuje [AlriunePetal] do 1\n\nPoczątek tury: jeżeli żaden wróg nie ma [FlowerLaurelWreath], <color=#ff6000><mark color=#ff000040><b><u>zakłada Umiejętność „Pachnący Wieniec Laurowy”</u></b></mark></color>\n- jeżeli w tej turze założono „Z Nadzieją Powrotu w Proch...”, zakłada ją w następnej turze\n\n<color=#ff6000><mark color=#ff000040><b><u>otrzymuje -50% obrażeń z Umiejętności wrogów nieposiadających [FlowerLaurelWreath]</u></b></mark></color>\n<color=#ff6000><mark color=#ff000040><b><u>otrzymuje +150% obrażeń od wrogów mających [FlowerLaurelWreath]</u></b></mark></color>

18. [AI · desc] 적이 흐트러졌으면, 대상에게 정신력 피해 20\n\n턴 시작 시 <color=#ff6000><mark color=#ff000040><b><u>패닉 또는 침식 상태인 대상이 있으면, 해당 대상에게 ‘살고자 하는 모든 것들과 무덤으로 돌아가리’를 사용함</color></mark></b></u> (턴당 2회, 속도가 느린 대상 순으로 사용, 조력자 제외)\n\n해당 대상이 해당 스킬로 사망했으면, 다음 턴에 흙에서 태어난 자 1명이 생성됨\n- 전투에 흙에서 태어난 자가 4명이면, 생성되지 않음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150103].desc
   EN: Deal 20 SP damage to Staggered enemies\n\nTurn Start: <color=#ff6000><mark color=#ff000040><b><u>If there is a target in Panic or in Corrosion, use "... It shall go back to the grave with all that desires to live" on the said target</color></mark></b></u> (max 2 times per turn, prioritizes the slowest enemies in ascending order of Speed, excluding Assist Units)\n\nIf the said Skill killed the target, summon 1 "One Who Emerged from the Earth" next turn\n- This effect does not activate when there are 4 "One Who Emerged from the Earth" on the field
   PL: zadaje 20 obrażeń SP przełamanym wrogom\n\nPoczątek tury: <color=#ff6000><mark color=#ff000040><b><u>jeżeli istnieje cel w Panice lub w Korozji, używa „... Zostanie złożone do grobu ze wszystkim, co chce żyć” na tym celu</u></b></mark></color> (maks. 2 razy na turę, używa na celach od najwolniejszych, z wyłączeniem jednostek wsparcia)\n\njeżeli ta Umiejętność pokonała cel, w następnej turze powstaje 1 Ten, Który Wyłonił się z Ziemi\n- efekt nie uruchamia się, jeżeli na polu są 4 jednostki „Ten, Który Wyłonił się z Ziemi”

19. [AI · desc] 따갑게 내리쬐는 햇살의 영향으로 레벨이 상승한 상태\n스테이지 시작 시 [SapsareeGold] 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151101].desc
   EN: This unit's level is raised due to the influence of the shower of stinging sunshine\n\nEncounter Start: Gain [SapsareeGold]
   PL: poziom tej jednostki jest podniesiony pod wpływem Deszczu Kłującego Słońca\nNa początku etapu: zyskuje [SapsareeGold]

20. [AI · desc] 따갑게 내리쬐는 햇살의 영향으로 레벨이 상승한 상태\n스테이지 시작 시 체력을 전부 회복하고, [GoldenManager] 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151201].desc
   EN: This unit's level is raised due to the influence of the shower of stinging sunshine\n\nEncounter Start: Heal all HP and gain [GoldenManager]
   PL: poziom tej jednostki jest podniesiony pod wpływem Deszczu Kłującego Słońca\n\nNa początku etapu: przywraca całe HP i zyskuje [GoldenManager]

21. [AI · name] 신의 대리인
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148501].name
   EN: Vicarius Dei
   PL: Namiestnik Boga

22. [AI · desc] 턴 시작 시, <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 둘을 소환함</u></b></mark></color>\n- 턴이 지날 때마다 턴 시작 시 소환하는 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 수 +1</u></b></mark></color>\n- 형벌 촛대는 전장에 최대 4개까지 존재할 수 있음\n\n전장의 형벌 촛대가 파괴될 때마다 간수가 [Vulnerable] 1 얻음\n\n스킬 사용 시\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 해당 스킬의 <color=#ff6000><mark=#ff000040><b><u>모든 코인이\n[SuperCoin]으로 변경되고 최종 위력 +2, 피해량 +100%</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -1
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148502].desc
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Summon 2 Candle of Retribution</u></b></mark></color>\n- Summon <color=#ff6000><mark=#ff000040><b><u>+1 more Candle of Retribution</u></b></mark></color> at Turn Start with every passing turn\n- Up to 4 Candles of Retribution can exist simultaneously on the field\n\nEvery time a Candle of Retribution is destroyed, the Warden gains 1 [Vulnerable]\n\nOn Skill Use:\n- <color=#ff6000><mark=#ff000040><b><u>If the main target has 1 Speed, convert all Coins on this unit's Skill into [SuperCoin]s, gain Final Power +2, and deal +100% damage</u></b></mark></color>\n- If there are no Candles of Retribution on the field, Clash Power -1
   PL: Początek tury: <color=#ff6000><mark=#ff000040><b><u>przywołuje 2 Świece Kary</u></b></mark></color>\n- z każdą kolejną turą przywołuje na początku tury <color=#ff6000><mark=#ff000040><b><u>+1 Świecę Kary więcej</u></b></mark></color>\n- na polu może istnieć maks. 4 Świece Kary\n\nza każdym razem, gdy Świeca Kary zostanie zniszczona, Strażnik zyskuje 1 [Vulnerable]\n\nprzy użyciu Umiejętności:\n- jeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>Szybkość 1</u></b></mark></color>, wszystkie Monety Umiejętności tej jednostki\nzamieniają się w [SuperCoin]y, Moc Końcowa +2, zadaje +100% obrażeń\n- jeżeli na polu nie ma Świec Kary, Moc Starcia -1

23. [AI · summary] 매 턴 형벌 촛대 소환, 파괴 시 [Vulnerable] 얻음\n메인 타겟의 속도가 1이면, 스킬 강화
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148502].summary
   EN: Summon Candle of Retribution every turn, gain [Vulnerable] when Candle is destroyed\nIf the main target has 1 Speed, strengthen the Skill
   PL: przywołuje Świecę Kary co turę, zyskuje [Vulnerable] gdy Candle zostanie zniszczone\njeżeli główny cel ma Szybkość 1, wzmacnia Umiejętność

24. [AI · desc] 턴 시작 시 [SpreadingVoiceSecondPhase]이 있으면,\n패턴이 변경되고 <color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘심판…! 선고…! 단죄…!’</u></b></mark></color>를 사용\n- 해당 턴에 속도 최솟값, 최댓값 +20\n- <color=#ff6000><mark=#ff000040><b><u>이 패턴에서 간수가 합 패배</u></b></mark></color> 시,\n다음 턴에 패턴이 추가로 변경되고 <color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘사형 집행’</u></b></mark></color>을 사용\n\n[SpreadingVoiceSecondPhase]/[EncompassingVoiceSecondPhase]가 변경될 때마다\n<color=#ff6000><mark=#ff000040><b><u>정신력이 45만큼 회복</u></b></mark></color>되고 <color=#ff6000><mark=#ff000040><b><u>[LeaderVoiceSecondPhase] 1 얻음</u></b></mark></color>\n\n체력이 50% 이하가 되면,\n해당 턴을 종료(특정 스킬 제외)하고 흐트러짐 상태면 흐트러짐 해제됨\n체력이 1 이하가 되면, 페이즈 변경
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148602].desc
   EN: Turn Start: If this unit has [SpreadingVoiceSecondPhase], gain a new pattern and <color=#ff6000><mark=#ff000040><b><u>use a powerful Skill, "Judgment... Sentencing... Condemnation!"</u></b></mark></color>\n- Min & Max Speed +20 for the turn\n- <color=#ff6000><mark=#ff000040><b><u>If the Warden loses the Clash while in this pattern</u></b></mark></color>, gain a changed pattern next turn, and <color=#ff6000><mark=#ff000040><b><u>use a powerful Skill, "Death Unto the Condemned"</u></b></mark></color>\n\nEvery time [SpreadingVoiceSecondPhase] and [EncompassingVoiceSecondPhase] are converted, <color=#ff6000><mark=#ff000040><b><u>heal 45 SP</u></b></mark></color> and <color=#ff6000><mark=#ff000040><b><u>gain 1 [LeaderVoiceSecondPhase]</u></b></mark></color>\n\nAt 50% or lower HP, end the turn (excluding certain Skills); if Staggered, recover from Stagger\nAt 1 or lower HP, enter a new Phase
   PL: Początek tury: jeżeli ta jednostka ma [SpreadingVoiceSecondPhase], przybiera nowy wzorzec i <color=#ff6000><mark=#ff000040><b><u>używa potężnej Umiejętności „Sąd...! Wyrok...! Potępienie!”</u></b></mark></color>\n- Szybkość min. i maks. +20 w tej turze\n- gdy <color=#ff6000><mark=#ff000040><b><u>Strażnik przegra Starcie w tym wzorcu</u></b></mark></color>, w następnej turze przybiera zmieniony wzorzec i <color=#ff6000><mark=#ff000040><b><u>używa potężnej Umiejętności „Egzekucja Skazańca”</u></b></mark></color>\n\nza każdą konwersją [SpreadingVoiceSecondPhase] i [EncompassingVoiceSecondPhase] <color=#ff6000><mark=#ff000040><b><u>przywraca 45 SP</u></b></mark></color> i <color=#ff6000><mark=#ff000040><b><u>zyskuje 1 [LeaderVoiceSecondPhase]</u></b></mark></color>\n\nprzy HP 50% lub mniej, kończy turę (z wyjątkiem pewnych Umiejętności); jeżeli jest Przełamana, dochodzi do siebie\nprzy HP 1 lub mniej, zmienia Fazę

25. [AI · name] 심판의 날
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148602].name
   EN: Dies Irae
   PL: Dzień Sądu

26. [AI · summary] [SpreadingVoiceSecondPhase]이 있으면 강력한 스킬 사용\n이때 합 패배 시 다음 턴에 '사형 집행' 사용
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148602].summary
   EN: Use a powerful Skill if this unit has [SpreadingVoiceSecondPhase]\nOn Clash Lose in this pattern, use "Death Unto the Condemned" next turn
   PL: jeżeli ta jednostka ma [SpreadingVoiceSecondPhase], używa potężnej Umiejętności\npo przegranej w Starciu w tym wzorcu używa „Egzekucja Skazańca” w następnej turze

27. [AI · desc] 간수가 자신의 스킬 효과로 수감자에게 [ConfessionSecondPhase]를 부여할 때,\n다음의 효과가 적용됨\n- [RestrainingNailSecondPhase], [ExecutionNailSecondPhase], [CeremonialNail], [MarkingNail]를 아울러 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]로 지칭</u></b></mark></color>함\n- 간수가 수감자에게 못이나 망치 못을 부여할 때, <color=#ff6000><mark=#ff000040><b><u>제일 마지막에 부여한 효과로 적용</u></b></mark></color>시키고 수치는 합산함\n- <color=#ff6000><mark=#ff000040><b><u>망치 못은 못으로 변경되지 않음</u></b></mark></color>\n\n수감자에게 공격 적중 시, 대상 수감자가 보유한 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] 1당\n피해량 +3%</u></b></mark></color> (최대 27%, 대상별로 적용)\n\n턴 시작 시 간수의 <color=#ff6000><mark=#ff000040><b><u>체력이 50% 이하</u></b></mark></color>면,\n스킬로 부여하는 모든 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase] 부여량 +1</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148605].desc
   EN: When the Warden inflicts [ConfessionSecondPhase] on Sinners using its Skill effects, apply the following:\n- The following effects are <color=#ff6000><mark=#ff000040><b><u>collectively referred to as [ConfessionSecondPhase]:</u></b></mark></color>\n  · [RestrainingNailSecondPhase]\n  · [ExecutionNailSecondPhase]\n  · [CeremonialNail]\n  · [MarkingNail]\n- When the Warden inflicts Nail[TabExplain] or Hammernail on the Sinners, <color=#ff6000><mark=#ff000040><b><u>only the effect that is inflicted last remains</u></b></mark></color>; however, Stacks between Nail[TabExplain] and Hammernail accumulate\n- <color=#ff6000><mark=#ff000040><b><u>Hammernail does not convert into Nail[TabExplain]</u></b></mark></color>\n\nOn Hit against a Sinner, <color=#ff6000><mark=#ff000040><b><u>deal +3% damage for every [ConfessionSecondPhase] on target</u></b></mark></color> (max 27%, separately for each target)\n\nTurn Start: <color=#ff6000><mark=#ff000040><b><u>If the Warden has 50% or lower HP</u></b></mark></color>, all Skills inflict <color=#ff6000><mark=#ff000040><b><u>+1 more [ConfessionSecondPhase]</u></b></mark></color>
   PL: gdy Strażnik nakłada [ConfessionSecondPhase] na Grzeszników efektami swoich Umiejętności, stosuje się:\n- następujące efekty są <color=#ff6000><mark=#ff000040><b><u>łącznie nazywane [ConfessionSecondPhase]:</u></b></mark></color>\n  · [RestrainingNailSecondPhase]\n  · [ExecutionNailSecondPhase]\n  · [CeremonialNail]\n  · [MarkingNail]\n- gdy Strażnik nakłada Nail[TabExplain] lub Hammernail na Grzeszników, <color=#ff6000><mark=#ff000040><b><u>pozostaje wyłącznie ostatnio nałożony efekt</u></b></mark></color>; Stosy między Nail[TabExplain] a Hammernail sumują się\n- <color=#ff6000><mark=#ff000040><b><u>Hammernail nie zamienia się w Nail[TabExplain]</u></b></mark></color>\n\nprzy trafieniu Grzesznika <color=#ff6000><mark=#ff000040><b><u>zadaje +3% obrażeń za każdą 1 [ConfessionSecondPhase] celu</u></b></mark></color> (maks. 27%, osobno dla każdego celu)\n\nPoczątek tury: <color=#ff6000><mark=#ff000040><b><u>jeżeli HP Strażnika wynosi 50% lub mniej</u></b></mark></color>, wszystkie Umiejętności nakładają <color=#ff6000><mark=#ff000040><b><u>dodatkowo +1 [ConfessionSecondPhase]</u></b></mark></color>

28. [AI · desc] 턴 시작 시 [SpreadingVoiceThirdPhase]이 있으면, 패턴이 변경되고\n<color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘시지프 시스템을 진짜 망가트리려고?’</u></b></mark></color>를 사용\n- 해당 턴에 속도 최솟값, 최댓값 +20\n- <color=#ff6000><mark=#ff000040><b><u>이 패턴에서 신부가 합 패배</u></b></mark></color> 시,\n다음 턴에 패턴이 추가로 변경되고 <color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘강제 퇴장’</u></b></mark></color>을 사용\n\n[SpreadingVoiceThirdPhase]/[EncompassingVoiceThirdPhase]가 변경될 때마다\n<color=#ff6000><mark=#ff000040><b><u>정신력이 45만큼 회복</u></b></mark></color>되고 <color=#ff6000><mark=#ff000040><b><u>[LeaderVoiceThirdPhase] 1 얻음</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148702].desc
   EN: Turn Start: If this unit has [SpreadingVoiceThirdPhase], gain a new pattern and use a <color=#ff6000><mark=#ff000040><b><u>powerful Skill, "Do you seriously mean to break the Sisyphe System?"</u></b></mark></color>\n- Min & Max Speed +20 for the turn\n- <color=#ff6000><mark=#ff000040><b><u>If the Chaplain loses the Clash</u></b></mark></color> while in this pattern, gain a changed pattern next turn, and <color=#ff6000><mark=#ff000040><b><u>use a powerful Skill, "Systemwide Ban"</u></b></mark></color>\n\nEvery time [SpreadingVoiceThirdPhase] and [EncompassingVoiceThirdPhase] are converted, <color=#ff6000><mark=#ff000040><b><u>heal 45 SP</u></b></mark></color> and <color=#ff6000><mark=#ff000040><b><u>gain 1 [LeaderVoiceThirdPhase]</u></b></mark></color>
   PL: Początek tury: jeżeli ta jednostka ma [SpreadingVoiceThirdPhase], przybiera nowy wzorzec i używa <color=#ff6000><mark=#ff000040><b><u>potężnej Umiejętności „Naprawdę chcecie zepsuć System Sisyphe?”</u></b></mark></color>\n- Szybkość min. i maks. +20 w tej turze\n- gdy <color=#ff6000><mark=#ff000040><b><u>Ksiądz przegra Starcie</u></b></mark></color> w tym wzorcu, w następnej turze przybiera zmieniony wzorzec i używa <color=#ff6000><mark=#ff000040><b><u>potężnej Umiejętności „Ban Systemowy”</u></b></mark></color>\n\nza każdą konwersją [SpreadingVoiceThirdPhase] i [EncompassingVoiceThirdPhase] <color=#ff6000><mark=#ff000040><b><u>przywraca 45 SP</u></b></mark></color> i <color=#ff6000><mark=#ff000040><b><u>zyskuje 1 [LeaderVoiceThirdPhase]</u></b></mark></color>

29. [AI · name] ‘심판의 날’
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148702].name
   EN: "Dies Irae"
   PL: „Dzień Sądu”

30. [AI · summary] [SpreadingVoiceThirdPhase]이 있으면 강력한 스킬 사용\n이때 합 패배 시 다음 턴에 '강제 퇴장' 사용
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148702].summary
   EN: Use a powerful Skill if this unit has [SpreadingVoiceThirdPhase]\nOn Clash Lose in this pattern, use "Systemwide Ban" next turn
   PL: jeżeli ta jednostka ma [SpreadingVoiceThirdPhase], używa potężnej Umiejętności\npo przegranej w Starciu w tym wzorcu używa „Ban Systemowy” w następnej turze

31. [AI · desc] 신부가 자신의 스킬 효과로 수감자에게 [ConfessionThirdPhase]를 부여할 때,\n다음의 효과가 적용됨\n- [RestrainingNailThirdPhase], [ExecutionNailThirdPhase], [GoldenNail]을 아울러\n<color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]로 지칭</u></b></mark></color>함\n- 신부가 수감자에게 못을 부여할 때, <color=#ff6000><mark=#ff000040><b><u>제일 마지막에 부여한 효과로 적용</u></b></mark></color>시키고 수치는 합산함\n- <color=#ff6000><mark=#ff000040><b><u>[RestrainingNailThirdPhase], [ExecutionNailThirdPhase]는\n[GoldenNail]로 변경되지 않음</u></b></mark></color>\n\n수감자에게 공격 적중 시, 대상 수감자가 보유한 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] 1당\n피해량 +5%</u></b></mark></color> (최대 45%, 대상별로 적용)\n\n턴 시작 시 신부의 <color=#ff6000><mark=#ff000040><b><u>체력이 50% 이하</u></b></mark></color>면,\n스킬로 부여하는 모든 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]의 부여량 +1</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148705].desc
   EN: When the Chaplain inflicts [ConfessionThirdPhase] on Sinners using its Skill effects, apply the following:\n- The following effects are <color=#ff6000><mark=#ff000040><b><u>collectively referred to as [ConfessionThirdPhase]</u></b></mark></color>:\n  · [RestrainingNailThirdPhase]\n  · [ExecutionNailThirdPhase]\n  · [GoldenNail]\n- When the Chaplain inflicts Nail[TabExplain] on the Sinners, <color=#ff6000><mark=#ff000040><b><u>only the effect that is inflicted last remains</u></b></mark></color>; however, Stacks between effects accumulate\n<color=#ff6000><mark=#ff000040><b><u>- [RestrainingNailThirdPhase] and [ExecutionNailThirdPhase] do not convert into [GoldenNail]</u></b></mark></color>\n\nOn Hit against a Sinner, <color=#ff6000><mark=#ff000040><b><u>deal +5% damage for every [ConfessionThirdPhase]</u></b></mark></color> on target (max 45%, separately for each target)\n\nTurn Start: <color=#ff6000><mark=#ff000040><b><u>If the Chaplain has 50% or lower HP</u></b></mark></color>, all Skills inflict <color=#ff6000><mark=#ff000040><b><u>+1 more [ConfessionThirdPhase]</u></b></mark></color>
   PL: gdy Ksiądz nakłada [ConfessionThirdPhase] na Grzeszników efektami swoich Umiejętności, stosuje się:\n- następujące efekty są <color=#ff6000><mark=#ff000040><b><u>łącznie nazywane [ConfessionThirdPhase]</u></b></mark></color>:\n  · [RestrainingNailThirdPhase]\n  · [ExecutionNailThirdPhase]\n  · [GoldenNail]\n- gdy Ksiądz nakłada Nail[TabExplain] na Grzeszników, <color=#ff6000><mark=#ff000040><b><u>pozostaje wyłącznie ostatnio nałożony efekt</u></b></mark></color>; Stosy między efektami sumują się\n<color=#ff6000><mark=#ff000040><b><u>- [RestrainingNailThirdPhase] i [ExecutionNailThirdPhase] nie zamieniają się w [GoldenNail]</u></b></mark></color>\n\nprzy trafieniu Grzesznika <color=#ff6000><mark=#ff000040><b><u>zadaje +5% obrażeń za każdą 1 [ConfessionThirdPhase]</u></b></mark></color> na celu (maks. 45%, osobno dla każdego celu)\n\nPoczątek tury: <color=#ff6000><mark=#ff000040><b><u>jeżeli HP Księdza wynosi 50% lub mniej</u></b></mark></color>, wszystkie Umiejętności nakładają <color=#ff6000><mark=#ff000040><b><u>dodatkowo +1 [ConfessionThirdPhase]</u></b></mark></color>

32. [AI · desc] 턴 시작 시, [GoldenHideWarderThirdPhase]과 [GoldenFabricWarderThirdPhase]가 무작위 수감자에게 부여됨\n\n<color=#ff6000><mark=#ff000040><b><u>관리자가 특정 행동을 할 경우,\n신부가 무작위 수감자에게 최대 체력 비례 피해를 입히고 [GoldenNail]을 부여</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>체력이 50% 미만이 되면, 신부가 시스템에 간섭하여</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>자신의 체력과 정신력을 최대로 회복하고 부정적인 효과를 전부 제거</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148711].desc
   EN: Turn Start: Random Sinners gain [GoldenHideWarderThirdPhase] and [GoldenFabricWarderThirdPhase]\n\n<color=#ff6000><mark=#ff000040><b><u>When "the Manager" takes a certain action, the Chaplain deals damage to a random Sinner based on the said Sinner's max HP and inflicts [GoldenNail] on them</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>At lower than 50% HP, the Chaplain manipulates his status on a system level</u></b></mark></color> to <color=#ff6000><mark=#ff000040><b><u>heal both HP and SP up to max and remove all negative effects from self</u></b></mark></color>
   PL: Początek tury: losowi Grzesznicy zyskują [GoldenHideWarderThirdPhase] i [GoldenFabricWarderThirdPhase]\n\n<color=#ff6000><mark=#ff000040><b><u>gdy „Kierownik” podejmie określone działanie, Ksiądz zadaje losowemu Grzesznikowi obrażenia proporcjonalne do Maks. HP tego Grzesznika i nakłada na niego [GoldenNail]</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>gdy HP spadnie poniżej 50%, Ksiądz manipuluje swoim statusem na poziomie systemu</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>przywraca HP i SP do maksimum i usuwa wszystkie negatywne efekty z siebie</u></b></mark></color>

33. [AI · desc] 아군이 피해로 인한 흐트러짐 상태가 되면,\n<color=#ff6000><mark=#ff000040><b><u>대상 아군의 흐트러짐을 해제하고 원호 공격</u></b></mark></color>을 시키는 '르 망카에트르' 사용 (턴당 1회)\n\n아군이 사망하면, 다음 턴 시작 시 [BuffetRevival] 3을 보유한 붉은 신의 뜯긴 살점 소환
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151704].desc
   EN: If an ally becomes Staggered due to damage, <color=#ff6000><mark=#ff000040><b><u>un-Stagger the ally, then use the "Le Manque-à-être" Skill that activates the said ally's <noparse>Assist Attack</noparse></u></b></mark></color> (once per turn)\n\nIf an ally is defeated, summon a Ripped Flesh of the Crimson God that has 3 [BuffetRevival] at the next Turn Start
   PL: gdy sojusznik przechodzi w Przełamanie z powodu obrażeń, <color=#ff6000><mark=#ff000040><b><u>przywraca sojusznika z Przełamania, po czym używa Umiejętności „Le Manque-à-être” wywołującej <noparse>Atak Wsparcia</noparse> tego sojusznika</u></b></mark></color> (1 raz na turę)\n\npo śmierci sojusznika, na początku następnej tury przywołuje Wyrwane Ciało Karmazynowego Boga posiadające 3 [BuffetRevival]

34. [AI · desc] 턴 시작 시 전장의 르루주 고위 스태프 1명당, [Protection] 2 얻음\n- 르루주 고위 스태프가 사망할 때마다 [Protection] 2 감소\n\n<color=#ff6000><mark=#ff000040><b><u>르루주 고위 스태프가 모두 사망한 상태</u></b></mark></color>이면, 다음 효과 적용\n- [Vulnerable] 2 얻음\n- 스킬 사용 시 대상이 <color=#ff6000><mark=#ff000040><b><u>[BuffetScruple]을 보유했으면, 코인 위력 -1</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151709].desc
   EN: Turn Start: Gain 2 [Protection] for every Le Rouge Senior Staff on the field\n- Lose 2 [Protection] every time a Le Rouge Senior Staff is defeated\n\n<color=#ff6000><mark=#ff000040><b><u>If all Le Rouge Senior Staff are defeated</u></b></mark></color>, apply the following effects:\n- Gain 2 [Vulnerable]\n- On Skill Use, <color=#ff6000><mark=#ff000040><b><u>if target has [BuffetScruple], Coin Power -1</u></b></mark></color>
   PL: Początek tury: zyskuje 2 [Protection] za każdą jednostkę Starszego Personelu Le Rouge na polu\n- traci 2 [Protection] za każdym razem, gdy Starszy Personel Le Rouge zostanie pokonany\n\njeżeli <color=#ff6000><mark=#ff000040><b><u>wszystkie jednostki Starszego Personelu Le Rouge zostały pokonane</u></b></mark></color>, stosuje następujące efekty:\n- zyskuje 2 [Vulnerable]\n- przy użyciu Umiejętności, jeżeli cel <color=#ff6000><mark=#ff000040><b><u>ma [BuffetScruple], Moc Monety -1</u></b></mark></color>

35. [AI · desc] [BuffetRevival] 소멸 시 본래의 모습(르루주 고위 스태프)으로 돌아가며, 붉은 신의 뜯긴 살점 상태에서 남아있던 체력 10 당, 정신력 5 회복. [ChargeRouge] 횟수 2 얻음\n- 얻은 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 모두 소모하고 소모한 수치 5당, 다음 턴에 [BuffetRouge] 1 얻음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151801].desc
   EN: When [BuffetRevival] expires, return to Le Rouge Senior Staff form; heal 5 SP for every 10 HP that remained while this unit was in Ripped Flesh of the Crimson God form; gain +2 [ChargeRouge] Count\n- If this unit gained 10+ [ChargeRouge] Count, consume all [ChargeRouge] Count; then, gain 1 [BuffetRouge] next turn for every 5 Stacks consumed
   PL: gdy [BuffetRevival] wygasa, wraca do postaci Starszego Personelu Le Rouge; przywraca 5 SP za każde 10 HP, które pozostały tej jednostce w postaci Wyrwanego Ciała Karmazynowego Boga; zyskuje 2 Licznika [ChargeRouge]\n- jeżeli zyskane Liczniki [ChargeRouge] osiągnęły 10+, zużywa wszystkie Liczniki [ChargeRouge]; następnie zyskuje 1 [BuffetRouge] w następnej turze za każde 5 zużytych Stosów

36. [AI · desc] 전장에 붉은 신이 있으면, 턴 종료 시 자신의 [ChargeRouge] 횟수가 감소하지 않음\n\n피격으로 인해 흐트러짐 상태가 되었을 때, 붉은 신의 스킬로 흐트러짐 상태에서 해제되면, 자신을 공격했던 대상에게 스킬'이 낫으로 답하나이다!'로 일방공격
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152103].desc
   EN: When The Crimson God is on the field, this unit does not lose [ChargeRouge] Count at Turn End\n\nWhen Staggered due to getting hit: When this unit recovers from Stagger due to The Crimson God's Skill, use "With sickles mine I answer your calling!" as Unopposed Attack against the attacker
   PL: gdy The Crimson God jest na polu, ta jednostka nie traci Liczników [ChargeRouge] na Koniec tury\n\ngdy przechodzi w Przełamanie od trafienia: gdy ta jednostka dochodzi do siebie po Przełamaniu dzięki Umiejętności The Crimson God, używa „Tym Sierpem Odpowiadam na Wasze Wołanie!” jako atak jednostronny na atakującego

37. [AI · desc] <color=#ff6000><mark color=#ff000040><b><u>3턴마다 시지프 백화점 설계도를 3명 소환</color></mark></b></u>하고 보호막을 자신의 최대 체력만큼 얻음\n- 해당 턴 동안 흐트러짐 상태시 흐트러짐을 해제하고 흐트러짐 상태가 되지 않음\n\n<color=#ff6000><mark color=#ff000040><b><u>시지프 백화점 설계도를 ‘포착’으로 죽였으면, [JeanneDesign]을 얻음</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 [JeanneDesign]이 3이면, [JeanneManager]으로 변경됨</color></mark></b></u>\n시지프 백화점 설계도를 <color=#ff6000><mark color=#ff000040><b><u>자신의 ‘포착’으로 한명도 죽이지 못했으면,</color></mark></b></u> 다음 턴에 [Vulnerable] 1 얻음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152203].desc
   EN: <color=#ff6000><mark color=#ff000040><b><u>Summon 3 "Grand Magasin Sisyphe Blueprint" every 3 turns</color></mark></b></u> and gain Shield equal to this unit's max HP\n- For that turn, when Staggered, recover from Stagger and cannot be Staggered again for the rest of the turn\n\n<color=#ff6000><mark color=#ff000040><b><u>After killing a "Grand Magasin Sisyphe Blueprint" with the "Focusing" Skill, gain [JeanneDesign]</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>At 3 [JeanneDesign], convert [JeanneDesign] into [JeanneManager]</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>If this unit failed to kill a single "Grand Magasin Sisyphe Blueprint" with its "Focusing" Skill</color></mark></b></u>, gain 1 [Vulnerable] next turn
   PL: <color=#ff6000><mark color=#ff000040><b><u>co 3 tury przywołuje 3 „Plan Grand Magasin Sisyphe”</u></b></mark></color> i zyskuje Tarczę równą Maks. HP tej jednostki\n- w tej turze, gdy przechodzi w Przełamanie, dochodzi do siebie i nie może ponownie przejść w Przełamanie przez resztę tej tury\n\n<color=#ff6000><mark color=#ff000040><b><u>po zabiciu „Plan Grand Magasin Sisyphe” Umiejętnością „Focusing” zyskuje [JeanneDesign]</u></b></mark></color>\n\n<color=#ff6000><mark color=#ff000040><b><u>przy 3 [JeanneDesign] zamienia [JeanneDesign] w [JeanneManager]</u></b></mark></color>\n<color=#ff6000><mark color=#ff000040><b><u>jeżeli nie zabiła ani jednego „Plan Grand Magasin Sisyphe” swoją Umiejętnością „Focusing”</u></b></mark></color>, zyskuje 1 [Vulnerable] w następnej turze

38. [AI · desc] 이번 페이즈동안 피해를 받지 않음\n\n턴 시작시, 자신이 [JeannePartnerTwo] 1, [JeannePathos] 1을, 뫼르소가 [JeannePartner] 1, [JeanneLogos] 1을 얻음 (전투당 1회)\n\n일방공격을 당하거나 합 패배 시 ‘작은 다툼들도 있었지.’ 스킬 발동\n<color=#ff6000><mark color=#ff000040><b><u>뫼르소의 위 슬롯에 특정 스킬을 생성함</color></mark></b></u>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152301].desc
   EN: Does not take any damage for this Phase\n\nTurn Start (once per Encounter): \n- Jeanne gains 1 [JeannePartnerTwo] and 1 [JeannePathos]\n- Meursault gains 1 [JeannePartner] and 1 [JeanneLogos]\n\nWhen attacked by Unopposed Attacks, or when losing a Clash, activate the "We had our little quarrels, yes." Skill\n<color=#ff6000><mark color=#ff000040><b><u>Generate a unique Skill in Meursault's upper Skill Slot</color></mark></b></u>
   PL: nie otrzymuje żadnych obrażeń w tej Fazie\n\nPoczątek tury (1 raz na walkę):\n- Jeanne zyskuje 1 [JeannePartnerTwo] i 1 [JeannePathos]\n- Meursault zyskuje 1 [JeannePartner] i 1 [JeanneLogos]\n\nprzy otrzymaniu ataku jednostronnego albo przegranej w Starciu uruchamia Umiejętność „Mieliśmy swoje małe kłótnie, tak.”\n<color=#ff6000><mark color=#ff000040><b><u>generuje unikalną Umiejętność w górnym slocie Umiejętności Meursaulta</u></b></mark></color>

39. [AI · desc] 정신력이 45로 고정됨\n\n턴 시작 시 시지프 시스템 설계도 - 르루주와 시지프 시스템 설계도 - 르누아르가 각각 2명이 되도록 소환함\n\n페이즈 변경 후 2턴째 부터 설계도 1명을 재단사 잔느 사르트르 형태로 변경함\n- [Vulnerable]이 없는 설계도 우선 변경됨\n- 이전 턴에 재단사 잔느 사르트르 상태가 된 설계도를 제외함\n- 흐트러짐 상태이면, 흐트러짐을 해제함\n\n재단사 잔느 사르트르 상태가 되었을 경우, ‘이 무대에서만큼은 모든게 정해져 있어.’ 스킬을 사용함\n- ‘이 무대에서만큼은 모든게 정해져 있어.’과의 합에서 뫼르소의 스킬이 승리했을 경우, 다음 턴 부터 해당 설계도가 매턴 [Vulnerable] 5 얻음\n\n재단사 잔느 사르트르 형태가 해제될 때마다, 다음 턴부터 설계도 중 1명이 잔느의 ‘권한: 차단’ 스킬을 장착함\n- 잔느의 스킬을 장착하는 설계도는 누적하여 1명씩 증가함\n\n설계도 사망 시, 아래 효과 적용\n- 잔느의 체력이 5% 감소함\n- 다른 설계도들이 [JeanneBlueprint] 1 얻음\n- 다음 턴에 설계도 중 1명이 잔느의 ‘권한: 차단’ 스킬 대신 ‘권한: 시선’ 스킬을 장착함
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152402].desc
   EN: This unit's SP is fixed at 45 \n\nTurn Start: Summon "Sisyphe System Blueprint - Le Rouge" and "Sisyphe System Blueprint - Le Noir" until there are 2 of each on the field\n\n2nd turn after Phase change: Convert 1 Blueprint unit into "Jeanne Sartre, the Sartorial Tailor" form\n- Prioritize the Blueprint unit that does not have [Vulnerable]\n- Exclude the Blueprint unit that entered the "Jeanne Sartre, the Sartorial Tailor" state on the previous turn\n- If Staggered, recover from Stagger\n\nWhen entering the "Jeanne Sartre, the Sartorial Tailor" state, use the "At least on this stage, everything's set and fixed." Skill\n- If Meursault's Skill wins the Clash against "At least on this stage, everything's set and fixed.", the said Blueprint unit gains 5 [Vulnerable] every turn starting from the next turn\n\nEvery time "Jeanne Sartre, the Sartorial Tailor" state is disabled, 1 Blueprint unit equips Jeanne's "Rights: Ban" Skill next turn\n- The number of Blueprint units that equip Jeanne's Skills increases cumulatively by 1\n\nWhen a Blueprint unit is defeated,\n- Jeanne loses 5% HP\n- All other Blueprint units gain 1 [JeanneBlueprint]\n- 1 Blueprint unit equips Jeanne's "Rights: Gaze" Skill instead of "Rights: Ban" next turn
   PL: SP tej jednostki jest stałe i wynosi 45\n\nPoczątek tury: przywołuje „Plan Systemu Sisyphe - Le Rouge” i „Plan Systemu Sisyphe - Le Noir” tak, by na polu było po 2 z każdego\n\nod 2. tury po zmianie Fazy zamienia 1 jednostkę Blueprint w postać „Krojczyni Jeanne Sartre”\n- priorytet: jednostki Blueprint bez [Vulnerable]\n- z wyłączeniem jednostki Blueprint, która przeszła w stan „Krojczyni Jeanne Sartre” w poprzedniej turze\n- jeżeli jest Przełamana, dochodzi do siebie\n\npo wejściu w stan „Krojczyni Jeanne Sartre” używa Umiejętności „Na tej scenie wszystko jest ustalone.”\n- jeżeli Umiejętność Meursaulta wygra Starcie z „Na tej scenie wszystko jest ustalone.”, ta jednostka Blueprint od następnej tury zyskuje 5 [Vulnerable] co turę\n\nza każdym razem, gdy stan „Krojczyni Jeanne Sartre” zostanie zdeaktywowany, od następnej tury 1 jednostka Blueprint wyposaża Umiejętność Jeanne „Uprawnienia: Ban”\n- liczba jednostek Blueprint wyposażających Umiejętności Jeanne rośnie łącznie o 1\n\npokonanie jednostki Blueprint uruchamia następujące efekty:\n- Jeanne traci 5% HP\n- wszystkie pozostałe jednostki Blueprint zyskują 1 [JeanneBlueprint]\n- od następnej tury 1 jednostka Blueprint wyposaża Umiejętność Jeanne „Uprawnienia: Wzrok” zamiast „Uprawnienia: Ban”

40. [AI · desc] 전투 중 <color=#ff6000><mark color=#ff000040><b><u>처음으로 피격</color></mark></b></u>받기 전, 자신의 타겟팅과 상관없이 <color=#ff6000><mark color=#ff000040><b><u>장착한 ‘백화점 설계도’를 사용함</color></mark></b></u> (턴당 1회)\n\n기본 스킬로 받는 피해량 -50%\n\n<color=#ff6000><mark color=#ff000040><b><u>E.G.O 스킬로 받는 피해량 +100%</color></mark></b></u>\n\n재단사 잔느 사르트르의 ‘포착’ 스킬 피격 시 사망함
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152501].desc
   EN: During the Encounter, <color=#ff6000><mark color=#ff000040><b><u>immediately before taking a hit for the first time</color></mark></b></u>, <color=#ff6000><mark color=#ff000040><b><u>use the equipped "Department Store Blueprint"</color></mark></b></u> regardless of how this unit's Skills are Chained (once per turn)\n\nTake -50% damage from Base Skills\n\n<color=#ff6000><mark color=#ff000040><b><u>Take +100% damage from E.G.O Skills</color></mark></b></u>\n\nThis unit is defeated when hit by the "Focusing" Skill of "Jeanne Sartre, the Sartorial Tailor"
   PL: w trakcie walki <color=#ff6000><mark color=#ff000040><b><u>bezpośrednio przed pierwszym otrzymanym trafieniem</u></b></mark></color> <color=#ff6000><mark color=#ff000040><b><u>używa wyposażonego „Schemat Domu Towarowego”</u></b></mark></color> niezależnie od tego, jak Umiejętności tej jednostki są Łączone (1 raz na turę)\n\notrzymuje -50% obrażeń od podstawowych Umiejętności\n\n<color=#ff6000><mark color=#ff000040><b><u>otrzymuje +100% obrażeń od Umiejętności E.G.O</u></b></mark></color>\n\nta jednostka zostaje pokonana, gdy zostanie trafiona Umiejętnością „Focusing” „Krojczyni Jeanne Sartre”

41. [AI · desc] 동일한 대상과의 합 진행 시 10합 당, 자신의 합 위력 1 증가\n\n등장 후 1턴 뒤 부터, 설계도 중 1명이 <color=#ff6000><mark color=#ff000040><b><u>재단사 잔느 사르트르 상태로 변경됨</color></mark></b></u>\n- [Vulnerable]이 없는 설계도 우선 변경됨\n- 이전 턴에 재단사 잔느 사르트르 상태가 된 설계도를 제외함\n- 흐트러짐 상태이면, 흐트러짐을 해제함\n\n재단사 잔느 사르트르 상태가 되었을 경우, <color=#ff6000><mark color=#ff000040><b><u>‘이 무대에서만큼은 모든게 정해져 있어.’ 스킬</color></mark></b></u>을 사용함\n- ‘이 무대에서만큼은 모든게 정해져 있어.’와의 합에서 <color=#ff6000><mark color=#ff000040><b><u>뫼르소의 스킬이 승리</color></mark></b></u>했을 경우, 다음 턴 부터 해당 설계도가 <color=#ff6000><mark color=#ff000040><b><u>매턴 [Vulnerable] 5 얻음</color></mark></b></u>\n\n설계도 사망 시 아래 효과 적용\n- <color=#ff6000><mark color=#ff000040><b><u>잔느의 체력이 5% 감소함</color></mark></b></u>\n- 다른 설계도들이 [JeanneBlueprint] 1 얻음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152601].desc
   EN: When Clashing against the same target, Clash Power +1 for every 10 Clashes\n\nStarting from the turn after this unit enters the field, 1 Blueprint unit enters the <color=#ff6000><mark color=#ff000040><b><u>"Jeanne Sartre, the Sartorial Tailor" state</color></mark></b></u>\n- Prioritize the Blueprint unit that does not have [Vulnerable]\n- Exclude the Blueprint unit that entered the "Jeanne Sartre, the Sartorial Tailor" state on the previous turn\n- If Staggered, recover from Stagger\n\nWhen entering the "Jeanne Sartre, the Sartorial Tailor" state, use the <color=#ff6000><mark color=#ff000040><b><u>"At least on this stage, everything's set and fixed." Skill</color></mark></b></u>\n- <color=#ff6000><mark color=#ff000040><b><u>If Meursault's Skill wins the Clash</color></mark></b></u> against "At least on this stage, everything's set and fixed.", the said Blueprint unit <color=#ff6000><mark color=#ff000040><b><u>gains 5 [Vulnerable] every turn</color></mark></b></u> starting from the next turn\n\nWhen a Blueprint unit is defeated,\n- <color=#ff6000><mark color=#ff000040><b><u>Jeanne loses 5% HP</color></mark></b></u>\n- All other Blueprint units gain 1 [JeanneBlueprint]
   PL: w Starciach z tym samym celem zyskuje Moc Starcia +1 za każde 10 Starć\n\nod tury po pojawieniu się na polu 1 jednostka Blueprint przechodzi w <color=#ff6000><mark color=#ff000040><b><u>stan „Krojczyni Jeanne Sartre”</u></b></mark></color>\n- priorytet: jednostki Blueprint bez [Vulnerable]\n- z wyłączeniem jednostki Blueprint, która przeszła w stan „Krojczyni Jeanne Sartre” w poprzedniej turze\n- jeżeli jest Przełamana, dochodzi do siebie\n\npo wejściu w stan „Krojczyni Jeanne Sartre” używa <color=#ff6000><mark color=#ff000040><b><u>Umiejętności „Na tej scenie wszystko jest ustalone.”</u></b></mark></color>\n- jeżeli <color=#ff6000><mark color=#ff000040><b><u>Umiejętność Meursaulta wygra Starcie</u></b></mark></color> z „Na tej scenie wszystko jest ustalone.”, ta jednostka Blueprint <color=#ff6000><mark color=#ff000040><b><u>zyskuje 5 [Vulnerable] co turę</u></b></mark></color> od następnej tury\n\npokonanie jednostki Blueprint uruchamia następujące efekty:\n- <color=#ff6000><mark color=#ff000040><b><u>Jeanne traci 5% HP</u></b></mark></color>\n- wszystkie pozostałe jednostki Blueprint zyskują 1 [JeanneBlueprint]

42. [AI · desc] 턴 시작시 자신의 녹색 점액이 0이면, 흐트러짐 상태가 됨. 진주 속성 내성이 0.5씩 감소함.\n흐트러짐이 풀릴 때, 녹색 점액 10을 얻음.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810101].desc ; dataList[id=813701].desc
   EN: Turn Start: If at 0 Green Slime, become Staggered. Pearl loses all Affinity Resistances by 0.5.\nGain 10 Green Slime when recovering from Stagger.
   PL: Początek tury: jeżeli jej Zielony Śluz wynosi 0, przechodzi w Przełamanie. Odporności Afinności Pearl maleją o 0.5 każda.\ngdy dochodzi do siebie z Przełamania, zyskuje 10 Zielonego Śluzu.

43. [AI · desc] 잠식 액체를 사용하는 턴에 속도가 1이 됨.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810104].desc ; dataList[id=813704].desc
   EN: Fix this Part's speed to 1 for a turn when using Devouring Fluid.
   PL: w turze użycia Płynu Podżerającego Szybkość tej części wynosi 1.

44. [AI · desc] 2페이즈가 되면 체력을 최대로 회복하고, 퀴케그, 스타벅이 보유한 선장의 명령 패시브를 발동시키지 않는다. 또한 퀴케그가 턴 종료 시 원호 방어 보호막 수치가 0이어도 흐트러짐 상태가 되지 않는다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810504].desc
   EN: Phase 2 Start: Fully heal HP; Queequeg and Starbuck no longer activate Captain's Orders Passive. Also, Queequeg no longer gets Staggered even when her Assist Defense Shield value reaches 0.
   PL: Początek Fazy 2: przywraca HP do maksimum; Queequeg i Starbuck nie uruchamiają już pasywki „Rozkazy Kapitana”. Ponadto Queequeg nie przechodzi w Przełamanie, nawet gdy wartość jej Bariery Wsparcia osiągnie 0.

45. [AI · desc] 꿈먹는 탁류가 맹목을 사용하고, 턴 종료시 파괴되지 않았다면 무작위 인격에게 체력 20 피해를 입힘.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810802].desc ; dataList[id=814002].desc
   EN: After the Dream-devouring Siltcurrent uses Blind Obsession, and if this unit is not destroyed at Turn End, deal 20 damage to a random Identity.
   PL: gdy Mułowy Prąd Pożerający Sny użyje Ślepej Obsesji, a ta jednostka nie zostanie zniszczona do końca tury, zadaje 20 obrażeń losowej Tożsamości.

46. [AI · desc] 죽음을 맞이했을 때, 체력이 1 이하로 떨어지지 않음.\n파괴된 표류물이 됨.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810803].desc ; dataList[id=814003].desc
   EN: HP does not drop below 1 upon defeat.\nTurns into a Destroyed Flotsam.
   PL: przy śmierci HP nie spada poniżej 1.\nstaje się Zniszczonymi Szczątkami.

47. [AI · desc] 걷는 진주에게 처치 당하면, 걷는 진주의 녹색 점액 3 증가.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810901].desc ; dataList[id=813801].desc
   EN: Apply 3 Green Slime to Ambling Pearl when defeated by Ambling Pearl.
   PL: gdy zostaje pokonana przez Kroczącą Perłę, Krocząca Perła zyskuje 3 Zielonego Śluzu.

48. [AI · desc] 턴 종료시, 모든 적에게 (2 + 살아있는 녹색 점액)만큼 독 부여.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810902].desc ; dataList[id=813802].desc
   EN: Turn End: Apply (2 + Surviving Green Slime) Poison to all enemies.
   PL: Koniec tury: nakłada (2 + liczba żyjących Zielonych Śluzów) Zatrucia wszystkim wrogom.

49. [AI · desc] 자신과 동일한 속성의 폭발하는 감정 효과를 가진 아군이 사망하면, 자신의 폭발하는 감정 효과가 제거되며, 나머지 아군을 모두 사망시키고, 다음 턴에 [AaCfPbBd]을 얻음.\n해당 속성의 폭발하는 감정 효과, 해당 속성의 보호가 모든 수감자에게 부여됨.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817201].desc
   EN: When an ally with the same Affinity to this unit's Explosive Emotions effect is defeated: lose Explosive Emotions effect on self, kill all other allies, and gain [AaCfPbBd] next turn.\nAll Sinners gain the effects of the corresponding Explosive Emotions effect, and protection against the corresponding Affinity.
   PL: gdy sojusznik z efektem Wybuchowych Emocji tej samej Afinności co ta jednostka ginie: jednostka traci swój efekt Wybuchowych Emocji, zabija wszystkich pozostałych sojuszników i zyskuje [AaCfPbBd] w następnej turze.\nwszyscy Grzesznicy zyskują efekt odpowiednich Wybuchowych Emocji i ochronę przed odpowiadającą Afinnością.

50. [AI · desc] 폭발하는 감정 효과가 있는 동안 모든 스킬의 속성이 해당 속성으로 변경됨.\n폭발하는 감정 효과가 제거된 후에도 해당 페이즈동안 변경된 스킬 속성이 유지됨.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817202].desc
   EN: When this unit has an Explosive Emotions effect, all Skill Affinities are replaced with the corresponding Affinity.\nEven after the Explosive Emotions effect expires, the changed Skill Affinities remain changed for the rest of the Phase.
   PL: gdy ta jednostka ma efekt Wybuchowych Emocji, Afinność wszystkich Umiejętności zmienia się na odpowiadającą Afinność.\nnawet po wygaśnięciu efektu Wybuchowych Emocji zmienione Afinności Umiejętności pozostają do końca Fazy.

51. [AI · desc] 적 중에서 전체 체력의 30%만큼 남은 적이 있다면, '아름답지 않은 건 필요없어!!'스킬을 사용함.
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837203].desc
   EN: If there are any enemies with 30% or less HP, use 'I Don't Need Ugly Things!!' Skill.
   PL: jeżeli istnieją wrogowie z HP równym 30% lub mniej, używa Umiejętności „Nie Potrzebuję Brzydkich Rzeczy!!”.

52. [AI · desc] 다른 아군에게 스킬 효과로 긍정적 버프를 부여할 때마다 [FestivalFever] 1 얻음 (종류 별로 1회)\n\n턴 시작 시, 자신을 제외한 다른 아군의 수만큼 [FestivalFever]를 얻음 (최대 3)\n턴 종료 시, 자신의 [FestivalFever]만큼 정신력을 회복 (정신력이 -45일 때는 발동하지 않음)\n\n턴 종료 시 [FestivalFever]가 10이면 다음 턴에 강력한 스킬을 사용 (단, '퍼레이드는 영원히 반복될거야' 효과가 활성화되면 발동하지 않음)
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838101].desc
   EN: Gain 1 [FestivalFever] every time this unit applies a positive buff to other allies with its Skill effects (once per type of buff)\n\nTurn Start: gain [FestivalFever] equal to the number of other allies (max 3)\nTurn End: heal SP equal to [FestivalFever] on self (does not activate at -45 SP)\n\nTurn End: at 10+ [FestivalFever], use a powerful Skill next turn (however, if 'The Parade Repeats for Eternity' is active, this effect does not activate)
   PL: zyskuje 1 [FestivalFever] za każdym razem, gdy efekty Umiejętności nakładają pozytywny Efekt na innych sojuszników (1 raz na typ Efektu)\n\nPoczątek tury: zyskuje [FestivalFever] równe liczbie innych sojuszników (maks. 3)\nKoniec tury: przywraca SP równe własnego [FestivalFever] (nie uruchamia się przy SP równym -45)\n\nKoniec tury: przy 10+ [FestivalFever] używa w następnej turze potężnej Umiejętności (jednak jeżeli aktywny jest efekt „Parada Powtarza się Wiecznie”, ten efekt się nie uruchamia)

53. [AI · name] 종부성사
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=837801].name
   EN: Unctio Extrema
   PL: Ostatnie Namaszczenie

54. [AI · name] 고백성사
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=837802].name
   EN: Sacramentum Paenitentiae
   PL: Sakrament Spowiedzi

55. [AI · desc] 이번 턴에 서글픈 포옹의 턴 종료 시 효과로 흐트러졌다면, 다음 턴 시작 시 [FaintMemory] 10 얻음
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=837903].desc
   EN: If this unit was Staggered due to the Turn End effect of A Sad Embrace, gain 10 [FaintMemory] at the next Turn Start
   PL: jeżeli Przełamanie nastąpiło przez efekt końca tury „Smutny Uścisk”, na Początku następnej tury zyskuje 10 [FaintMemory]

56. [AI · desc] 이 유닛이 제거되면 [BloodDinner] 30 증가\n수감자에 의해 처치 시 꿈꾸는 모험의 기억 생성
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=841101].desc
   EN: If this unit is eliminated, increase [BloodDinner] by 30\nWhen killed by a Sinner, generate Memories of the Dreaming Adventure
   PL: gdy ta jednostka zostaje usunięta, zwiększa [BloodDinner] o 30\nprzy pokonaniu przez Grzesznika tworzy Wspomnienia Śnionej Przygody

57. [AI · desc] 자신에게 [Precarious]이 있으면, 처치 시 꿈꾸는 모험의 기억이 생성되지 않음.
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=841103].desc
   EN: If this unit has [Precarious], Memories of the Dreaming Adventure will not be generated on death
   PL: jeżeli ta jednostka ma [Precarious], Wspomnienia Śnionej Przygody nie zostaną utworzone przy śmierci

58. [AI · desc] 이번 전투에서 사화?(이)가 체력을 전부 잃게 되면, 전투 종료
   źródło: Passives_Abnormality-a1c8p2.json :: dataList[id=116704].desc
   EN: When Shi Hua... something? loses all HP in this Encounter, the Encounter ends
   PL: gdy Shi Hua… coś tam? traci w tej walce całe HP, walka się kończy

59. [AI · desc] 턴 종료 시점에 체력이 60% 이하가 되었거나 다음 턴에 강력한 공격('쾌도난마')을 이번 전투에서 두 번째로 사용할 예정이면, 다음 턴에 패턴이 변경됨\n- 해당 턴 시작 시, [Irritation] 1 얻음\n- 해당 턴 시작 시, [BulletPropellantSpecial] 18 얻고 즉시 장전\n· [BulletPropellantSpecial]을 전부 소모할 경우, 해당 효과가 [BulletPropellant]으로 변경되고 다음 턴에 엄격한 엄지 솔다토 2명을 소환하여 [BulletPropellantSpecial]을 보급받음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114507].desc
   EN: If this unit's HP dropped to 60% or below at Turn End, or if this unit is set to use a powerful attack ('Tanglecleaver') next turn for the second time this Encounter, gain a new pattern next turn\n- When that turn starts, gain 1 [Irritation]\n- When that turn starts, gain 18 [BulletPropellantSpecial] and reload immediately\n· If this unit spends all [BulletPropellantSpecial], convert the effect to [BulletPropellant] and summon 2 of "Stern Soldato of the Thumb" units next turn and have them supply this unit with [BulletPropellantSpecial]\n- When Staggered, recover from Stagger
   PL: jeżeli na koniec tury HP spadło do 60% lub mniej, albo jeżeli w następnej turze ma po raz drugi w tej walce użyć potężnego ataku („Tanglecleaver”), przybiera nowy wzorzec w następnej turze\n- na Początku tej tury zyskuje 1 [Irritation]\n- na Początku tej tury zyskuje 18 [BulletPropellantSpecial] i natychmiast je ładuje\n· jeżeli zużyje wszystkie [BulletPropellantSpecial], ten efekt zmienia się w [BulletPropellant], a w następnej turze przywołuje 2 jednostki „Surowy Soldato Kciuka”, które dostarczają jej [BulletPropellantSpecial]\n- jeżeli jest w Przełamaniu, dochodzi do siebie z Przełamania

60. [AI · desc] 선물 주머니 부위가 파괴되었다면, 포장하겠어요 기본 위력 -2
   źródło: Passives_Abnormality-a1c951.json :: dataList[id=811304].desc
   EN: Base Power -2 to 'Let's Get Packing' if the Gift Sack Part is broken.
   PL: Moc Bazowa „Pakuję” -2, jeżeli Część „Worek z Prezentami” została zniszczona.

61. [AI · desc] 본체 체력이 60% 이하가 되면, 턴이 종료되고 패턴이 변경됨\n- '차원 도주' 패시브 비활성화\n- '갇혀버린 차원 탈출' 패시브 비활성화\n- 양팔이 파괴되지 않은 상태면, 일정 턴마다 강력한 스킬을 사용
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130904].desc
   EN: At 60% or less Core HP, end turn and gain a new pattern\n- Deactivate "Dimensional Escape" Passive\n- Deactivate "Trapped Dimensional Escape" Passive\n- If neither of its Arms are broken, use a powerful Skill every few turns
   PL: gdy HP Korpusu spadnie do 60% lub mniej, tur się kończy, a jednostka przybiera nowy wzorzec\n- wyłącza Pasyw „Wymiarowa Ucieczka”\n- wyłącza Pasyw „Uwięziona Wymiarowa Ucieczka”\n- jeżeli żadna z Rąk nie została zniszczona, co kilka tur używa potężnej Umiejętności

62. [AI · desc] 피가 흐르는 차원을 통과했다면, 피해량 +10%
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131001].desc
   EN: Deal +10% damage after passing through the Hemorrhaging Dimension[TabExplain]
   PL: jeżeli przeszła przez Krwawiący Wymiar[TabExplain], zadaje +10% obrażeń

63. [AI · desc] 독이 들끓는 차원을 통과했다면, 기본 본체 최대 체력 +20%
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131101].desc
   EN: Core gains +20% max HP after passing through the Poisonous Dimension[TabExplain]
   PL: jeżeli przeszła przez Wymiar Wrzącej Trucizny[TabExplain], Korpus zyskuje +20% Maks. HP

64. [AI · desc] 끊임없이 진동하는 차원을 통과했다면, 속도 1 증가
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131201].desc
   EN: Gain 1 Speed after passing through the Tremoring Dimension[TabExplain]
   PL: jeżeli przeszła przez Nieustannie Wstrząsany Wymiar[TabExplain], zyskuje 1 Szybkości

65. [AI · desc] 전류를 뿜어내는 차원을 통과했다면, 코인 위력 +1
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131301].desc
   EN: Gain +1 Coin Power after passing through the Electrifying Dimension[TabExplain]
   PL: jeżeli przeszła przez Wymiar Emitujący Prąd[TabExplain], zyskuje Moc Monety +1

66. [AI · desc] 턴 시작 시, 자신이 흐트러짐 상태가 아니면 [Protection] 2, [DefenseUp] 10 얻고 보호막을 현재 체력의 10%만큼 얻음\n\n이번 전투에서 ‘억압당한 육체’ 사용 횟수 1당, 위 효과로 얻는 [Protection] 1, [DefenseUp] 5, 보호막 수치 5% 감소
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131901].desc
   EN: Turn Start: if this unit isn't Staggered, gain 2 [Protection], 10 [DefenseUp], and Shield HP equal to 10% of this unit's current HP\n\nEvery time this unit uses "Repressed Flesh" Skill in this Encounter, gain 1 fewer [Protection], 5 fewer [DefenseUp], and reduce the percentage mentioned above by 5%
   PL: na Początku tury, jeżeli ta jednostka nie jest w Przełamaniu, zyskuje 2 [Protection], 10 [DefenseUp] i HP Tarczy równe 10% aktualnego HP jednostki\n\nza każde użycie Umiejętności „Tłumione Ciało” w tej walce ten efekt daje o 1 mniej [Protection], o 5 mniej [DefenseUp] i zmniejsza wspomniany procent o 5%

67. [AI · desc] 날개 부위 파괴 시, 마지막 공격자에게 자신의 [MRcAiBa]만큼\n[MRcAiBb]를 부여하고, 자신의 [MRcAiBa]를 소멸함\n\n‘홍염살’을 사용할 때, [MRcAiBa]가 0개면 ‘불씨[TabExplain] 지피기’를 추가로 사용함
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132002].desc
   EN: When the Wings Part is broken, inflict [MRcAiBb] equal to [MRcAiBa] Stack to the last attacker; then, all [MRcAiBa] on self expires.\n\nWhen using 'Ardor Blossom Star' at 0 [MRcAiBa], use 'Stoke the Flames' as well
   PL: gdy Część Skrzydeł zostaje zniszczona, nakłada ostatniemu atakującemu [MRcAiBb] równy Licznikowi [MRcAiBa], po czym wszystkie [MRcAiBa] tej jednostki wygasają.\n\nprzy użyciu „Gwiazda Płomiennego Kwiatu” z liczbą [MRcAiBa] równą 0, dodatkowo używa „Rozdmuchanie Płomieni”

68. [AI · desc] 똬리 틀기 사용 후 보호막을 전부 소모할 시 [SelfCharge] 전부 소모\n모든 부위가 다음 턴에 흐트러짐 상태가 됨
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132103].desc
   EN: After using 'Coil Up', if the Shield is exhausted, spend all [SelfCharge]\nAll parts become Staggered next turn
   PL: po użyciu „Zwinięcie w Kłębek”, jeżeli Tarcza została zużyta, zużywa wszystkie [SelfCharge]\nwszystkie Części przechodzą w Przełamanie w następnej turze

69. [AI · desc] ‘엄지 제자 - 루치오’가 전투 불능이 되면, 패시브 ‘사냥 시간’이 발동
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131406].desc
   EN: When "The Thumb Apprentice - Lucio" is defeated, activate "Time to Hunt" Passive
   PL: gdy „Uczeń z Kciuka - Lucio” zostaje pokonany, uruchamia się Pasyw „Czas na Łowy”

70. [AI · desc] 피격 시 혹은 ‘엄지 제자 - 루치오’가 전투 불능이 되면, 다음 턴에 [ObsessionAndGreed] 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131409].desc
   EN: When hit, or when "The Thumb Apprentice - Lucio" is defeated, gain [ObsessionAndGreed] next turn
   PL: przy otrzymaniu trafienia albo gdy „Uczeń z Kciuka - Lucio” zostaje pokonany, zyskuje [ObsessionAndGreed] w następnej turze

71. [AI · desc] 특정 턴마다 '확정된 상대' 스킬 사용\n<color=#ff6000><mark=#ff000040><b><u>공격 대상으로 지정된 대상만 해당 스킬에 합 가능</u></b></mark></color>\n\n자신의 '확정된 상대' 스킬이 합에서 패배하면, 36 ~ 60의 고정 피해 받음\n\n전투 종료시 자신이 이번 턴에 사용한 <color=#ff6000><mark=#ff000040><b><u>모든 '확정된 상대' 스킬이 합에서 패배</u></b></mark></color>했다면, 다음 턴에 [Vulnerable] 1 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132214].desc
   EN: Every few turns, use the "Destinated Opponent" Skill\n<color=#ff6000><mark=#ff000040><b><u>Only the target of this unit's attack can Clash with the said Skill Slot</u></b></mark></color>\n\nIf this unit's "Destinated Opponent" Skill loses a Clash, take 36 ~ 60 fixed damage\n\nCombat End: <color=#ff6000><mark=#ff000040><b><u>If every "Destinated Opponent" Skill this unit used in this turn lost a Clash</u></b></mark></color>, gain 1 [Vulnerable] next turn
   PL: co kilka tur używa Umiejętności „Wyznaczony Przeciwnik”\n<color=#ff6000><mark=#ff000040><b><u>tylko cel wskazany atakiem może stoczyć Starcie z tym slocie Umiejętności</u></b></mark></color>\n\njeżeli Umiejętność „Wyznaczony Przeciwnik” tej jednostki przegra Starcie, otrzymuje 36~60 stałych obrażeń\n\nna koniec walki: <color=#ff6000><mark=#ff000040><b><u>jeżeli wszystkie Umiejętności „Wyznaczony Przeciwnik” użyte przez tę jednostkę w tej turze przegrały Starcie</u></b></mark></color>, zyskuje 1 [Vulnerable] w następnej turze

72. [AI · desc] 엄지 아비가 참전한 이후부터 패시브‘사냥 표식’을 사용하지 않으며, 다음 효과가 추가됨\n- 정신력이 30미만인 경우 정신력이 30으로 회복\n- 턴 시작 시 [SupportProtect] 3 얻음\n<color=#ff6000><mark=#ff000040><b><u>- 속도에 관계없이 합을 할 수 있음\n- 베르길리우스와 우선으로 합을 진행</u></b></mark></color>\n- 엄지 아비가 합에서 승리하면, 해당 공격 종료 시 '콜피 소타니'로 일방 공격 (턴당 2회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132603].desc
   EN: After the Thumb Nursefather enters the field, deactivate the "Hunter's Mark" Passive and gain the following effects instead:\n- At less than 30 SP, heal up to 30 SP\n- Turn Start: Gain 3 [SupportProtect]\n<color=#ff6000><mark=#ff000040><b><u>- Can Clash regardless of Speed\n- Prioritize Clashing against Vergilius</u></b></mark></color>\n- When the Thumb Nursefather wins a Clash, and uses an Attack against the target, follow up with "Colpi Sottani" as an Unopposed Attack against the same target (2 times per turn)
   PL: od momentu, gdy The Thumb Nursefather wejdzie na pole bitwy, nie używa Pasywu „Znak Łowcy”, a zamiast tego zyskuje następujące efekty:\n- przy mniej niż 30 SP przywraca SP do 30\n- na Początku tury zyskuje 3 [SupportProtect]\n<color=#ff6000><mark=#ff000040><b><u>- może stoczyć Starcie niezależnie od Szybkości\n- priorytet: Starcie z Vergiliusem</u></b></mark></color>\n- gdy The Thumb Nursefather wygra Starcie i użyje Ataku na cel, następuje po nim „Colpi Sottani” jako nieprzeciwstawiany atak na tego samego celu (2 razy na turę)

73. [AI · desc] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제. 이후 [CrimsonTakeDamageUp] 2 얻고 다음 턴까지 ‘설치 미술 제 3호 ‘간이늑골’’ 사용 불가능 (전투당 1회)\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133101].desc
   EN: Take -30% HP, SP damage from [Combustion], [Burst], and [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nTake -50% damage from [Laceration]\n\nTurn Start: If this unit is Staggered, recover from Stagger. Afterward, gain 2 [CrimsonTakeDamageUp] and becomes unable to use 'Installation Art no. 3: Improvised Ribcage' until next turn (once per Encounter)\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: otrzymuje o 30% mniej obrażeń HP i SP od [Combustion], [Burst] i [Sinking]; otrzymuje o 30% mniej wzrostu Próg Przełamania od [Vibration]\notrzymuje o 50% mniej obrażeń od [Laceration]\n\nna Początku tury, jeżeli jest w Przełamaniu, dochodzi do siebie z Przełamania. następnie zyskuje 2 [CrimsonTakeDamageUp] i do następnej tury nie może użyć „Sztuka Instalacji nr 3: Improwizowana Klatka Piersiowa” (1 raz na walkę)\n\nna koniec tury zyskuje 1 [DefenseDown] w następnej turze za każde 4 [Combustion] jednostki (maks. 15)

74. [AI · desc] [MineTheRings] 소멸 시 아래 대상의 정신력을 30 회복하고 다음 턴에 아래 대상이 [AttackUp] 2, [DefenseUp] 2 얻음\n- 약지 아비 - 칼리스토\n- 약지 제자 - 알비나\n- 신체관극[TabExplain]
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133105].desc
   EN: When [MineTheRings] expires, the following units heal 30 SP and gain 2 [AttackUp] and 2 [DefenseUp] next turn:\n- The Ring Nursefather - Callisto\n- The Ring Apprentice - Albina\n- Corpus Theater[TabExplain]
   PL: gdy [MineTheRings] wygasają, wymienione niżej jednostki przywracają 30 SP i zyskują 2 [AttackUp] i 2 [DefenseUp] w następnej turze:\n- Piastun z Serdecznego Palca - Callisto\n- Uczennica z Serdecznego Palca - Albina\n- Teatr Ciała[TabExplain]

75. [AI · desc] 자신의 체력이 50% 미만인 경우, 흐트러짐 상태를 해제하고 이번 턴을 종료함\n- 이 효과가 발동한 다음 턴 시작 시 마지막 스킬 슬롯에 ‘폐장 - 설치미술 제 1호 ‘당신들이 흩뿌린 살과 뼈가 객석이 되어’’ 장착
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133107].desc
   EN: At less than 50% HP, recover from Stagger and end this turn\n- Following the activation of this effect, equip 'Closing Time - Installation Art no. 1: Your Flesh and Bones as the Gallery's Seats' on this unit's last Skill Slot at the start of the next turn
   PL: przy HP niższym niż 50% dochodzi do siebie z Przełamania i kończy tę turę\n- po uruchomieniu tego efektu wyposaża „Zamknięcie - Instalacja nr 1 „Wasze Ciało i Kości jako Siedziska Galerii”” na ostatnim slocie Umiejętności tej jednostki na początku następnej tury

76. [AI · desc] 신체관극과 연결된 캐릭터에게 아래의 효과가 적용됨\n- 행동 불가능 상태가 됨\n- 버프, 체력, 정신력이 갱신되지 않음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133201].desc
   EN: Apply the following effects to the unit tethered to Corpus Theater:\n- Become 'immobilized'\n- This unit's buffs, HP, and SP cannot be changed
   PL: nakłada następujące efekty na jednostkę powiązaną z Teatrem Ciała:\n- przechodzi w stan „unieruchomienia”\n- bonusy, HP i SP tej jednostki nie mogą się zmieniać

77. [AI · desc] 신체관극이 약지 아비에게 처치되면, 연결된 캐릭터는 전투 불가 상태가 됨
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133202].desc
   EN: If Corpus Theater is destroyed by the Ring Nursefather, the tethered unit becomes unavailable for the Encounter
   PL: jeżeli Teatr Ciała zostanie zniszczony przez The Ring Nursefather, powiązana jednostka staje się niedostępna w tej walce

78. [AI · desc] 신체관극이 약지 아비 외 다른 캐릭터에게 처치되면, 아래의 효과가 발동됨\n- 다음 턴에 연결된 캐릭터가 전투에 복귀하고 정신력이 10 미만이면, 정신력이 10이 됨\n- 약지 아비와 약지 제자의 정신력 10 감소\n- 모든 E.G.O 자원 2개씩 획득
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133203].desc
   EN: If Corpus Theater is destroyed by units other than the Ring Nursefather, activate the following effects:\n- The tethered unit returns to battle next turn; if the unit is at less than 10 SP, heal SP to 10\n- The Ring Nursefather and The Ring Apprentice lose 10 SP\n- Gain 2 E.G.O Resource for all Affinities
   PL: jeżeli Teatr Ciała zostanie zniszczony przez jednostkę inną niż The Ring Nursefather, uruchamiają się następujące efekty:\n- powiązana jednostka wraca do walki w następnej turze; jeżeli ma mniej niż 10 SP, przywraca SP do 10\n- The Ring Nursefather i The Ring Apprentice tracą 10 SP\n- zyskuje po 2 zasobów E.G.O każdej Afinności

79. [AI · desc] 체력이 50%가 되거나 흐트러짐 상태가 되면, 자신에게 걸린 부정적인 효과와 흐트러짐 상태를 해제하고 패턴이 변경됨\n이후 다음 효과 적용\n- 정신력이 0이 됨\n- [DefenseBug] 50 얻음\n- 패시브‘황제의 군세’를 통한 [OffenseBug] 부여량이 2배로 증가함
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133906].desc
   EN: At 50% HP, or when Staggered, recover from Stagger and remove all negative effects on this unit and gain a new pattern\nThen, gain the following effects:\n- Reset SP to 0\n- Gain 50 [DefenseBug]\n- Double the amount of [OffenseBug] inflicted by the Passive "The Emperor's Legion"
   PL: przy 50% HP albo przy przejściu w Przełamanie dochodzi do siebie z Przełamania, usuwa wszystkie negatywne efekty i przybiera nowy wzorzec\nnastępnie obowiązują następujące efekty:\n- SP wraca do 0\n- zyskuje 50 [DefenseBug]\n- ilość nakładanych przez Pasyw „Legion Imperatora” [OffenseBug] rośnie dwukrotnie

80. [AI · name] 육참
   źródło: Passives_Abnormality-exme.json :: dataList[id=145005].name
   EN: Yield My Flesh
   PL: Oddam Ciało

81. [AI · desc] [KeptBlood]가 처음으로 0이 되었을 때 패턴 변경\n나는... 이 행진의... 왕자이다...!를 사용할 때, 속도가 10으로 고정됨
   źródło: Passives_Abnormality-mowe.json :: dataList[id=835002].desc
   EN: Gains a new pattern when [KeptBlood] reaches 0 for the first time\nFix this unit's speed to 10 when using the Skill 'I Am... The Prince... of the Parade...!'
   PL: zmienia wzorzec, gdy [KeptBlood] po raz pierwszy spadnie do 0\nustawia Szybkość jednostki na 10 przy użyciu Umiejętności „Jestem... Księciem... tej Parady...!”

82. [AI · desc] 턴 종료 시점에 체력이 60% 이하가 되었거나 다음 턴에 강력한 공격('쾌도난마')을 이번 전투에서 두 번째로 사용할 예정이면, 다음 턴에 패턴이 변경됨\n- 해당 턴 시작 시, [Irritation] 1 얻음\n- 해당 턴 시작 시, [BulletPropellantSpecial] 18 얻고 즉시 장전\n· [BulletPropellantSpecial]을 전부 소모할 경우, 해당 효과가 [BulletPropellant]으로 변경되고 다음 턴에 엄격한 엄지 솔다토 2명을 소환하여 [BulletPropellantSpecial]을 보급받음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124107].desc
   EN: If this unit's HP dropped to 60% or below at Turn End, or if this unit is set to use a powerful attack ('Tanglecleaver') next turn for the second time this Encounter, gain a new pattern next turn\n- When that turn starts, gain 1 [Irritation]\n- When that turn starts, gain 18 [BulletPropellantSpecial] and reload immediately\n· If this unit spends all [BulletPropellantSpecial], convert the effect to [BulletPropellant] and summon 2 of "Stern Soldato of the Thumb" units next turn and have them supply this unit with [BulletPropellantSpecial]\n- When Staggered, recover from Stagger
   PL: jeżeli HP jednostki spadło do 60% lub mniej na koniec tury, albo jeżeli w następnej turze jednostka ma użyć potężnego ataku („Tanglecleaver”) po raz drugi w tej walce, zmienia wzorzec w następnej turze\n- na początku tej tury, zyskuje 1 [Irritation]\n- na początku tej tury, zyskuje 18 [BulletPropellantSpecial] i natychmiast przeładowuje\n· jeżeli jednostka zużyje całe [BulletPropellantSpecial], efekt zmienia się w [BulletPropellant], a jednostka przywołuje 2 jednostki „Surowy Soldato Kciuka” w następnej turze, aby zaopatrzyły ją w [BulletPropellantSpecial]\n- jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania

83. [AI · desc] 전투 시작 시, 베르길리우스가 [HungryCharon]를 1얻음\n[HungryCharon]가 3에 도달하면 강력한 공격('부릉부릉')을 사용\n※[FullCharon]으로 발생한 흐트러짐에서는 전투 시작 시 발동하지 않음
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124302].desc
   EN: Combat Start: Vergilius gains 1 [HungryCharon]\nAt 3 [HungryCharon], uses a devastating attack ("Vroom-Vroom")\n※ Does not activate at "Combat Start" if this unit is Staggered due to [FullCharon]
   PL: początek walki: Vergilius zyskuje 1 [HungryCharon]\nprzy 3 [HungryCharon], używa dewastującego ataku („Wru-Wru”)\n※ nie uruchamia się przy „początku walki”, jeżeli jednostka jest Przełamana wskutek [FullCharon]

84. [AI · desc] 증기총 부위 파괴 시, 모든 부위의 [Breath] 전부 소모\n증기총 부위가 파괴된 이후, [Breath]을 얻을 때마다 [Vulnerable]을 [Breath]만큼 얻음.\n증기총 부위가 파괴된 이후, 매 공격 스킬 사용 시 [Breath] 1을 잃음
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139303].desc
   EN: When Steam Blaster is broken, completely lose [Breath] on all parts\nOnce Steam Blaster is broken, every time this unit gains [Breath], gain [Vulnerable] for every [Breath] gained\nOnce Steam Blaster is broken, lose 1 [Breath] On Use of an Attack Skill
   PL: gdy Miotacz Pary zostaje zniszczony, wszystkie Części tracą cały [Breath]\npo zniszczeniu Miotacza Pary, za każdym razem, gdy jednostka zyskuje [Breath], zyskuje [Vulnerable] w liczbie równej zyskanemu [Breath]\npo zniszczeniu Miotacza Pary, traci 1 [Breath] przy użyciu Umiejętności ataku

85. [AI · desc] 증기총 부위 피격 시, [Breath]과 [Breath] 횟수 1 감소
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=139304].desc
   EN: When Steam Blaster is hit, lose 1 [Breath] and 1 [Breath] Count
   PL: gdy Miotacz Pary zostanie trafiony, traci 1 [Breath] i 1 Licznik [Breath]

86. [AI · desc] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제. 이후 [CrimsonTakeDamageUp] 2 얻고 다음 턴까지 ‘설치 미술 제 3호 ‘간이늑골’’ 사용 불가능 (전투당 1회)\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138301].desc
   EN: Take -30% HP, SP damage from [Combustion], [Vibration], [Burst], and [Sinking]\nTake -50% damage from [Laceration]\n\nTurn Start: If this unit is Staggered, recover from Stagger. Afterward, gain 2 [CrimsonTakeDamageUp] and becomes unable to use 'Installation Art no. 3: Improvised Ribcage' until next turn (once per Encounter)\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: otrzymuje o 30% mniej obrażeń HP i SP od [Combustion], [Vibration], [Burst] i [Sinking]\notrzymuje o 50% mniej obrażeń od [Laceration]\n\nna początku tury, jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania. następnie zyskuje 2 [CrimsonTakeDamageUp] i do następnej tury nie może używać „Sztuka Instalacji nr 3: Improwizowana Klatka Piersiowa” (1 raz na walkę)\n\nna koniec tury, zyskuje 1 [DefenseDown] w następnej turze za każde 4 [Combustion] jednostki (maks. 15)

87. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[SapsareeCooking] 보유 시, 턴의 마지막 순서에 ‘앗! 제 식사시간인거예요’ 스킬 사용</u></b></mark></color>\n(자신을 제외한 모든 대상이 사망했거나, 흐트러짐 상태에서는 발동하지 않음)\n턴 종료 시 ‘앗! 제 식사시간인거예요’ 스킬을 사용하지 못했다면, [SapsareeHungry] 1 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=155101].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>If this unit has [SapsareeCooking], use the "Aah! I'm on lunch break, you hear?" Skill at the very end of the turn</u></b></mark></color>\n(does not activate if all other targets are defeated, or if this unit is Staggered)\nTurn End: If this unit failed to use the "Aah! I'm on lunch break, you hear?" Skill, gain 1 [SapsareeHungry]
   PL: <color=#ff6000><mark=#ff000040><b><u>jeżeli jednostka ma [SapsareeCooking], używa Umiejętności „Ach! To czas mojego lunchu, rozumiecie?” na samym końcu tury</u></b></mark></color>\n(nie uruchamia się, jeżeli wszystkie inne cele zostały pokonane albo jednostka jest Przełamana)\nna koniec tury, jeżeli jednostka nie użyła Umiejętności „Ach! To czas mojego lunchu, rozumiecie?”, zyskuje 1 [SapsareeHungry]

88. [AI · desc] 턴 종료 시 자신이 살아있다면, 다음 턴에 랜덤한 시간살인마의 한 부위에 [Protection] 1 부여
   źródło: Passives_Abnormality-tkt-re.json :: dataList[id=123001].desc
   EN: Turn End: if this unit is alive, apply 1 [Protection] next turn to a random Part on The Time Ripper.
   PL: na koniec tury, jeżeli ta jednostka żyje, nakłada 1 [Protection] w następnej turze na losową Część Rozpruwacza Czasu.

89. [AI · desc] 턴 시작 시, <color=#ff6000><mark=#ff000040><b><u>[Protection] 8 얻음</u></b></mark></color>\n- 보유한 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 수만큼</u></b></mark></color> 턴 시작 시 획득하는 수치가 2 감소\n- ‘당신의 피부 아래 맥동하는 붉은 색감을 거칠게.’ <color=#ff6000><mark=#ff000040><b><u>합 패배 시,</u></b></mark></color> 이 효과가 다음 턴에 한하여 <color=#ff6000><mark=#ff000040><b><u>[Vulnerable] 2 얻는 효과</u></b></mark></color>로 변경됨\n\n스킬 코인으로 <color=#ff6000><mark=#ff000040><b><u>피격받을 때마다 방어 레벨이 1씩 증가</u></b></mark></color> (턴당 최대 20)\n- 턴 종료 시, 이 효과로 얻은 방어 레벨이 소멸됨\n- ‘당신의 피부 아래 맥동하는 붉은 색감을 거칠게.’ <color=#ff6000><mark=#ff000040><b><u>합 패배 시,</u></b></mark></color> 이 효과가 다음 턴에 한하여 스킬 코인으로 피격받을 때마다 <color=#ff6000><mark=#ff000040><b><u>방어 레벨이 1씩 감소</u></b></mark></color>하는 효과로 변경됨 (최대 20, 해당 턴 종료 시 효과 소멸됨)
   źródło: Passives_Abnormality-twth.json :: dataList[id=142302].desc
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Gain 8 [Protection]</u></b></mark></color>\n- Gain 2 fewer [Protection] at Turn Start <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect on this unit</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose using "Burst Forth the Pulsing Crimson under Your Skin" Skill, gain 2 [Vulnerable] from this effect instead</u></b></mark></color> for the next turn\n\n<color=#ff6000><mark=#ff000040><b><u>Gain 1 Defense Level each time this unit is hit</u></b></mark></color> by a Skill Coin (max 20 per turn)\n- Turn End: Defense Level gained due to this effect expires\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose using "Burst Forth the Pulsing Crimson under Your Skin" Skill, lose 1 Defense Level each time this unit is hit by a Skill Coin instead</u></b></mark></color> for the next turn (max 20; expires at Turn End)
   PL: na początku tury, <color=#ff6000><mark=#ff000040><b><u>zyskuje 8 [Protection]</u></b></mark></color>\n- liczba zyskiwana na początku tury maleje o 2 za każdy posiadany negatywny efekt\n- po przegranej Starcia Umiejętnością „Niech Pulsujący Karmazyn Wybuchnie pod Twoją Skórą.", <color=#ff6000><mark=#ff000040><b><u>przez następną turę efekt ten zmienia się w zyskiwanie 2 [Vulnerable]</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>za każde trafienie tą jednostki monetą Umiejętności zyskuje 1 Poziomu Obrony</u></b></mark></color> (maks. 20 na turę)\n- na koniec tury Poziom Obrony zdobyty tym efektem wygasa\n- po przegranej Starcia Umiejętnością „Niech Pulsujący Karmazyn Wybuchnie pod Twoją Skórą.", <color=#ff6000><mark=#ff000040><b><u>przez następną turę za każde trafienie monetą Umiejętności traci zamiast tego 1 Poziomu Obrony</u></b></mark></color> (maks. 20; wygasa na koniec tury)

90. [AI · desc] 턴 시작 시, <color=#ff6000><mark=#ff000040><b><u>[Protection] 10 얻음</u></b></mark></color>\n- 보유한 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 수만큼</u></b></mark></color> 턴 시작 시 획득하는 수치가 1 감소\n- ‘당신의 피부 아래 맥동하는 붉은 색감을 거칠게.’ <color=#ff6000><mark=#ff000040><b><u>합 패배 시,</u></b></mark></color> 이 효과가 다음 턴에 한하여 <color=#ff6000><mark=#ff000040><b><u>[Vulnerable] 2 얻는 효과</u></b></mark></color>로 변경됨\n\n스킬 코인으로 <color=#ff6000><mark=#ff000040><b><u>피격받을 때마다 방어 레벨이 1씩 증가</u></b></mark></color> (턴당 최대 20)\n- 턴 종료 시, 이 효과로 얻은 방어 레벨이 소멸됨\n- ‘당신의 피부 아래 맥동하는 붉은 색감을 거칠게.’ <color=#ff6000><mark=#ff000040><b><u>합 패배 시,</u></b></mark></color> 이 효과가 다음 턴에 한하여 스킬 코인으로 피격받을 때마다 <color=#ff6000><mark=#ff000040><b><u>방어 레벨이 1씩 감소</u></b></mark></color>하는 효과로 변경됨 (최대 20, 해당 턴 종료 시 효과 소멸됨)
   źródło: Passives_Abnormality-twth.json :: dataList[id=500703].desc
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Gain 10 [Protection]</u></b></mark></color>\n- Gain 1 fewer [Protection] at Turn Start <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect on this unit</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose using "Burst Forth the Pulsing Crimson under Your Skin" Skill, gain 2 [Vulnerable] from this effect instead</u></b></mark></color> for the next turn\n\n<color=#ff6000><mark=#ff000040><b><u>Gain 1 Defense Level each time this unit is hit</u></b></mark></color> by a Skill Coin (max 20 per turn)\n- Turn End: Defense Level gained due to this effect expires\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose using "Burst Forth the Pulsing Crimson under Your Skin" Skill, lose 1 Defense Level each time this unit is hit by a Skill Coin instead</u></b></mark></color> for the next turn (max 20; expires at Turn End)
   PL: na początku tury, <color=#ff6000><mark=#ff000040><b><u>zyskuje 10 [Protection]</u></b></mark></color>\n- liczba zyskiwana na początku tury maleje o 1 za każdy posiadany negatywny efekt\n- po przegranej Starcia Umiejętnością „Niech Pulsujący Karmazyn Wybuchnie pod Twoją Skórą.", <color=#ff6000><mark=#ff000040><b><u>przez następną turę efekt ten zmienia się w zyskiwanie 2 [Vulnerable]</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>za każde trafienie tą jednostki monetą Umiejętności zyskuje 1 Poziomu Obrony</u></b></mark></color> (maks. 20 na turę)\n- na koniec tury Poziom Obrony zdobyty tym efektem wygasa\n- po przegranej Starcia Umiejętnością „Niech Pulsujący Karmazyn Wybuchnie pod Twoją Skórą.", <color=#ff6000><mark=#ff000040><b><u>przez następną turę za każde trafienie monetą Umiejętności traci zamiast tego 1 Poziomu Obrony</u></b></mark></color> (maks. 20; wygasa na koniec tury)

91. [AI · desc] 턴 시작시 남은 체력 비율이 가장 적은 아군에게 [Protection] 2 부여\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 남은 체력이 30% 이하면,</color></mark></b></u> 같은 소속 아군의 스킬 3 적중 시 대상 적에게 ‘여명의 섬광’ 사용 (턴당 1회)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158001].desc
   EN: Turn Start: Apply 2 [Protection] to the ally that has the lowest remaining HP percentage\n\n<color=#ff6000><mark color=#ff000040><b><u>At 30%- HP,</color></mark></b></u> when an ally from the same faction hits using Skill 3, use the "Flash of Sunup" Skill against the targeted enemy (once per turn)
   PL: na początku tury nakłada 2 [Protection] sojusznikowi z najniższym procentem pozostałego HP\n\n<color=#ff6000><mark color=#ff000040><b><u>przy 30% HP lub mniej,</color></mark></b></u> gdy sojusznik z tej samej frakcji trafi Umiejętnością 3, używa Umiejętności „Błysk Świtu" przeciwko wskazanemu wrogowi (1 raz na turę)

92. [AI · desc] 스테이지 첫 등장 시 [DawnOfficeStigmaSOne] 0 얻음\n\n아래 조건 만족 시 [DawnOfficeStigmaSOne] 얻음\n- 기본 스킬 적중시 3 얻음 (스킬당 1회)\n· <noparse>새벽 사무소</noparse> - 수호자 패시브로 사용하는 ‘여명의 섬광’이면, 1 추가로 얻음\n· 대상에게 [Combustion]이 있으면, 1 추가로 얻음\n- (자신이 보유한 [Combustion] 발동으로 인한 피해/2) 만큼 얻음\n\n[DawnOfficeStigmaSOne]이 30이면, 강력한 스킬을 사용함\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 스킬 적중시 대상에게 [Combustion]이 있으면, 해당 스킬 마지막 코인 최종 피해량의 30%만큼 흐트러짐 피해</color></mark></b></u>\n- 파괴된 코인에는 해당 효과가 발동하지 않음
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158002].desc
   EN: Upon entering the Encounter for the first time: Gain 0 [DawnOfficeStigmaSOne]\n\nGain [DawnOfficeStigmaSOne] when the following conditions are met:\n- On Hit using Base Skills: Gain 3 Stacks (once per Skill)\n · If the said Skill is "Flash of Sunup" used via the <noparse>Dawn Office</noparse> - <noparse>Guardian</noparse> Passive, gain 1 additional Stack\n · If target has [Combustion], gain 1 more\n- Gain Stacks equal to (damage taken from [Combustion] activation on self / 2)\n\nAt 30 [DawnOfficeStigmaSOne], use a powerful Skill\n\n<color=#ff6000><mark color=#ff000040><b><u>On Hit using this unit's Skills, if target has [Combustion], raise target's Stagger Threshold by 30% of the final damage dealt by the said Skill's final Coin</color></mark></b></u>\n- This effect does not activate on Cracked Coins
   PL: przy pierwszym wejściu na scenę: zyskuje 0 [DawnOfficeStigmaSOne]\n\nzyskuje [DawnOfficeStigmaSOne], gdy spełnione są poniższe warunki\n- przy trafieniu podstawową Umiejętnością: zyskuje 3 Stosy (1 raz na Umiejętność)\n · jeżeli to „Błysk Świtu" użyta przez pasyw <noparse>Biuro Świtu</noparse> - Strażnik, zyskuje dodatkowo 1 Stos\n · jeżeli cel ma [Combustion], zyskuje 1 więcej\n- zyskuje Stosy równe (obrażenia otrzymane z aktywacji [Combustion] na sobie / 2)\n\nprzy 30 [DawnOfficeStigmaSOne] używa potężnej Umiejętności\n\n<color=#ff6000><mark color=#ff000040><b><u>przy trafieniu Umiejętnością tej jednostki, jeżeli cel ma [Combustion], podnosi Próg Przełamania celu o 30% końcowych obrażeń ostatniej monety tej Umiejętności</color></mark></b></u>\n- ten efekt nie aktywuje się na zniszczonych monetach

93. [AI · desc] 턴 시작시 속도가 빠른 아군에게 [ParryingResultUp] 2 부여\n- 속도가 동일하면, 필립, 살바도르, 유나 순으로 부여함\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 남은 체력이 30% 이하면,</color></mark></b></u> 같은 소속 아군의 스킬 3 적중 시 대상 적에게 ‘<noparse>연계</noparse>’ 사용 (턴당 1회)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158101].desc
   EN: Turn Start: Apply 2 [ParryingResultUp] to the ally with the fastest Speed\n- If Speed is equal, prioritize Philip, Salvador, then Yuna\n\n<color=#ff6000><mark color=#ff000040><b><u>At 30%- HP,</color></mark></b></u> when an ally from the same faction hits using Skill 3, use "<noparse>Seconded Offensive</noparse>" against the targeted enemy (once per turn)
   PL: na początku tury nakłada 2 [ParryingResultUp] sojusznikowi z najwyższą Szybkością\n- przy równej Szybkości, w kolejności: Philip, Salvador, Yuna\n\n<color=#ff6000><mark color=#ff000040><b><u>przy 30% HP lub mniej,</color></mark></b></u> gdy sojusznik z tej samej frakcji trafi Umiejętnością 3, używa „<noparse>Łączenie</noparse>" przeciwko wskazanemu wrogowi (1 raz na turę)

94. [AI · desc] 스테이지 첫 등장 시 [DawnOfficeStigmaYOne] 0 얻음\n\n아래 조건 만족 시 [DawnOfficeStigmaYOne] 얻음\n- 기본 스킬 적중시 3 얻음 (스킬당 1회)\n· <noparse>새벽 사무소</noparse> - 선배 패시브로 사용하는 ‘<noparse>연계</noparse>’이면, 1 추가로 얻음\n· 대상에게 [Combustion]이 있으면, 1 추가로 얻음\n- (자신이 보유한 [Combustion] 발동으로 인한 피해/2) 만큼 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>[DawnOfficeStigmaYOne]이 30이면, 강력한 스킬을 사용함</color></mark></b></u>
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158102].desc
   EN: Upon entering the Encounter for the first time: Gain 0 [DawnOfficeStigmaYOne]\n\nGain [DawnOfficeStigmaYOne] when the following conditions are met:\n- On Hit using Base Skills: Gain 3 Stacks (once per Skill)\n · If the said Skill is "<noparse>Seconded Offensive</noparse>" used via the <noparse>Dawn Office</noparse> - Seonbae Passive, gain 1 additional Stack\n · If target has [Combustion], gain 1 more\n- Gain Stacks equal to (damage taken from [Combustion] activation on self / 2)\n\n<color=#ff6000><mark color=#ff000040><b><u>At 30 [DawnOfficeStigmaYOne], use a powerful Skill</color></mark></b></u>
   PL: przy pierwszym wejściu na scenę: zyskuje 0 [DawnOfficeStigmaYOne]\n\nzyskuje [DawnOfficeStigmaYOne], gdy spełnione są poniższe warunki\n- przy trafieniu podstawową Umiejętnością: zyskuje 3 Stosy (1 raz na Umiejętność)\n · jeżeli to „<noparse>Łączenie</noparse>" użyta przez pasyw <noparse>Biura Świtu</noparse> - Seonbae, zyskuje dodatkowo 1 Stos\n · jeżeli cel ma [Combustion], zyskuje 1 więcej\n- zyskuje Stosy równe (obrażenia otrzymane z aktywacji [Combustion] na sobie / 2)\n\n<color=#ff6000><mark color=#ff000040><b><u>przy 30 [DawnOfficeStigmaYOne] używa potężnej Umiejętności</color></mark></b></u>

95. [AI · desc] 피격 시 공격자에게 [Combustion]을 부여하는 [PhilipShield] 상태와 공격 적중 시 대상에게 [Combustion]을 부여하는 [PhilipSword] 상태가 반복됨\n\n[PhilipReady]가 0이면, ‘타오르는 일격’을 사용함\n- 해당 턴 종료 후 다음 턴에 다시 [PhilipReady] 4 얻음
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158702].desc
   EN: Regularly shifts between [PhilipShield] and [PhilipSword] modes, inflicting [Combustion] after taking hits and upon attacking, respectively.\n\nAt 0 [PhilipReady], use "Blazing[TabExplain] Strike"\n- Gain 4 [PhilipReady] again next turn after the end of the turn this unit used "Blazing[TabExplain] Strike"
   PL: naprzemiennie przechodzi między stanami [PhilipShield] i [PhilipSword], nakładając [Combustion] odpowiednio przy otrzymaniu trafienia i przy atakowaniu\n\nprzy 0 [PhilipReady] używa „Płonący Cios"\n- po zakończeniu tury użycia „Płonący Cios" zyskuje ponownie 4 [PhilipReady] w następnej turze

96. [AI · desc] 처음 흐트러졌을 경우 다음 턴에 흐트러짐을 해제하고, 매 턴마다 [Protection] 10과 보호막 500 얻음\n다음 턴에 잊혀진 기사의 검을 소환함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122304].desc
   EN: When Staggered for the first time, recover from Stagger next turn; then, gain 10 [Protection] and 500 Shield every turn\nSummon a Forgotten Knight's Sword next turn
   PL: przy pierwszym Przełamaniu dochodzi do siebie z Przełamania w następnej turze, po czym co turę zyskuje 10 [Protection] i 500 Tarczy\nw następnej turze przyzywa Miecz Zapomnianego Rycerza

97. [AI · desc] 처음 흐트러졌을 경우 다음 턴에 흐트러짐을 해제하고, 매 턴마다 [Protection] 10과 보호막 500 얻음\n다음 턴에 마음을 부수는 검, 마음을 찢는 검, 마음을 꿰뚫는 검을 소환함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122307].desc
   EN: When Staggered for the first time, recover from Stagger next turn; then, gain 10 [Protection] and 500 Shield every turn\nSummon Heart-breaking Sword, Heart-tearing Sword, and Heart-piercing Sword next turn
   PL: przy pierwszym Przełamaniu dochodzi do siebie z Przełamania w następnej turze, po czym co turę zyskuje 10 [Protection] i 500 Tarczy\nw następnej turze przyzywa Miecz Łamiący Serce, Miecz Rozdzierający Serce i Miecz Przeszywający Serce

98. [AI · desc] 등장 시 [RunHallway]를 1~3 얻음\n턴 시작 시 [RunHallway]가 0이면, ‘무리 이동’ 스킬 사용\n(흐트러짐 상태 일 시, 흐트러짐 상태를 해제하고 발동)\n\n전투에 ‘큥큥이’가 있으면, 해당 패시브 발동하지 않음
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136601].desc
   EN: Upon entry, gain 1~3 [RunHallway]\nTurn Start: At 0 [RunHallway], use 'Herd Migration'\n(If this unit is Staggered, recover from Stagger when this effect triggers)\n\nIf 'BunBun' is on the battlefield, this passive does not activate
   PL: przy pojawieniu się zyskuje 1~3 [RunHallway]\nna początku tury, przy 0 [RunHallway], używa Umiejętności „Wędrówka Stada"\n(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)\n\njeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się

99. [AI · desc] 스테이지 시작 시 [RunHallway] 3 얻음\n턴 시작 시 [RunHallway]가 0이면, ‘무리 이동’ 스킬 사용\n(흐트러짐 상태 일 시, 흐트러짐 상태를 해제하고 발동)\n\n전투 중 ‘자신이 소환한 뀽뀽이’ 이외 남은 ‘뀽뀽이’가 없는 경우\n‘무리 이동’의 스킬 효과가 발동하지 않으며, 다음 턴 [RunHallway] 3 얻음
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136901].desc
   EN: Encounter Start: Gain 3 [RunHallway]\nTurn Start: At 0 [RunHallway], use 'Herd Migration'\n(If this unit is Staggered, recover from Stagger when this effect triggers)\n\nIf there are no BongBongs left on the battlefield except for "BongBongs spawned by this unit", the Skill effects of 'Herd Migration' do not trigger, and this unit gains 3 [RunHallway] next turn
   PL: na początku walki zyskuje 3 [RunHallway]\nna początku tury, przy 0 [RunHallway], używa Umiejętności „Wędrówka Stada"\n(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)\n\njeżeli na polu bitwy nie pozostał żaden „BongBong" poza „BongBongami przywołanymi przez tę jednostkę", efekty Umiejętności „Wędrówka Stada" nie aktywują się, a jednostka zyskuje 3 [RunHallway] w następnej turze

100. [AI · desc] 물주머니가 지속될수록 본체 체력을 (수치 * 20) 만큼 회복한다.
   źródło: Passives_Abnormality.json :: dataList[id=803102].desc
   EN: While the Fluid Sac status is active, the Core heals (20 * Fluid Sac Count) HP.
   PL: dopóki trwa stan Wodnego Pęcherza, Core przywraca HP równe (20 * Licznik Wodnego Pęcherza).

101. [AI · desc] 피주머니 상태에서, 몸통 부위 파괴당하면 모든 적에게 20의 고정 피해를 준다.
   źródło: Passives_Abnormality.json :: dataList[id=803103].desc
   EN: If the body is broken while Blood Sac is active, all enemies take 20 fixed damage.
   PL: jeżeli Korpus zostaje zniszczony w stanie Worka Krwi, wszyscy wrogowie otrzymują 20 stałych obrażeń.

102. [AI · desc] 전봇대가 흐트러지거나 부위 파괴되었을 때, 번개가 0이 됨. 해당 턴동안 골목파수견의 공격 스킬이 전부 취소된다.
   źródło: Passives_Abnormality.json :: dataList[id=803203].desc
   EN: When the telephone pole is Staggered or Broken, lose all Lightning.\nAll attacks of Alleyway Watchdog will then be canceled for the turn.
   PL: gdy Słup Telekomunikacyjny zostaje przełamany lub zniszczony, Błyskawice spadają do 0. w tej turze wszystkie umiejętności ataku Psa Stróżującego Zaułków zostają anulowane.

103. [AI · desc] 5턴 시작 시 성장 3을 보유한 곧 피어날 꽃 4개 생성
   źródło: Passives_Abnormality.json :: dataList[id=804401].desc
   EN: At the start of Turn 5, spawn 4 Soon-to-bloom Flowers with 3 Growing
   PL: na początku 5. tury przywołuje 4 jednostki „Kwiat, Który Wkrótce Zakwitnie” ze 3 Growing

104. [AI · desc] 찬란한 봄바람 스킬의 합 패배 시 정신력 -10
   źródło: Passives_Abnormality.json :: dataList[id=804404].desc
   EN: If 'Magnificent Spring Breeze' loses in a clash, lose 10 SP
   PL: jeżeli 'Wspaniała Wiosenna Bryza' przegra w Starciu, traci 10 Poczytalności

105. [AI · desc] 똬리틀기 사용 후 보호막을 전부 소모할 시 자가 충전 소모.\n모든 부위가 다음 턴에 흐트러짐 상태가 됨.
   źródło: Passives_Abnormality.json :: dataList[id=804504].desc
   EN: After using 'Coil Up', if the Shield is exhausted, spend Self-charge.\nAll parts become staggered next turn.
   PL: po użyciu 'Zwinięcie w Kłębek', jeżeli Tarcza została zużyta, zużywa Samoładowanie.\nwszystkie Części przechodzą w stan Przełamania w następnej turze.

106. [AI · desc] 전체 체력의 15%만큼 남았다면, 매 턴마다 속도 1로 고정. 공격 위력 감소 1 얻음\n새로 소환된 낡은 우산 체력 30% 증가. 매 턴마다 무언가를 찾는 울음소리 사용
   źródło: Passives_Abnormality.json :: dataList[id=804603].desc
   EN: At 15% HP, the unit's Speed is fixed at 1, and gains 1 Attack Power Down.\nNewly spawned Old Umbrellas have 30% more HP. Uses 'Cries Seeking Something' every turn.
   PL: przy 15% HP Szybkość jednostki zostaje ustalona na 1 i zyskuje 1 Spadek Mocy Ataku.\nnowo przywołane Stare Parasole mają o 30% więcej HP. co turę używa 'Płacz Szukający Czegoś'.

107. [AI · desc] 취기 5이상인 적에게 "이건 내가 먹어야지!"를 적중시켰다면, 흐트러짐 상태가 됨.
   źródło: Passives_Abnormality.json :: dataList[id=804801].desc
   EN: After using 'I'll Have This!' on enemies with 5+ Tipsy and successfully landing the attack, become staggered.
   PL: jeżeli 'To Ja To Zjem!' trafi wroga z 5+ Pijackim Nastrojem, przechodzi w stan Przełamania.

108. [AI · desc] 현재 체력이 최대 체력의 85%, 50%가 될 때마다 욕망의 나무 2개를 생성하고, 스킬 패턴이 변경됨
   źródło: Passives_Abnormality.json :: dataList[id=805001].desc
   EN: When the HP is brought to 85% and 50% of Max HP, respectively, spawns 2 Trees of Desires and changes behavior.
   PL: gdy HP spadnie do 85% i 50% Maks. HP, przywołuje 2 Drzewa Pożądań i zmienia wzór zachowania.

109. [AI · desc] 현재 체력이 최대 체력의 85%가 되면 욕망의 나무 2개를 생성하고, 스킬 패턴이 변경됨
   źródło: Passives_Abnormality.json :: dataList[id=805002].desc
   EN: When the HP is brought to 85% of Max HP, spawns 2 Trees of Desires and changes behavior.
   PL: gdy HP spadnie do 85% Maks. HP, przywołuje 2 Drzewa Pożądań i zmienia wzór zachowania.

110. [AI · desc] 현재 체력이 최대 체력의 50%가 되면 욕망의 나무 2개를 생성하고, 스킬 패턴이 변경됨
   źródło: Passives_Abnormality.json :: dataList[id=805003].desc
   EN: When the HP is brought to 50% of Max HP, spawns 2 Trees of Desires and changes behavior.
   PL: gdy HP spadnie do 50% Maks. HP, przywołuje 2 Drzewa Pożądań i zmienia wzór zachowania.

111. [AI · desc] 수확의 시간 스킬의 합 패배 시 정신력 -5
   źródło: Passives_Abnormality.json :: dataList[id=805004].desc
   EN: If 'Time of Harvest' loses in a clash, lose 5 SP
   PL: jeżeli 'Czas Żniw' przegra w Starciu, traci 5 Poczytalności

112. [AI · desc] 양분이 되어주세요 스킬을 3번 사용하면 다음 턴에 흐트러짐 상태가 됨
   źródło: Passives_Abnormality.json :: dataList[id=805007].desc
   EN: After using the skill Please Be My Nutrient 3 times, become staggered next turn.
   PL: po 3-krotnym użyciu Umiejętności 'Bądź Moim Pokarmem', w następnej turze przechodzi w stan Przełamania

113. [AI · desc] 자신이 처치되면 다음 턴에 처치한 수감자 신속 2 얻음.\n떠돌이 여우의 모든 부위에 속박 2 부여. 우산 파편 1 부여.
   źródło: Passives_Abnormality.json :: dataList[id=805201].desc
   EN: When this unit is defeated, the Sinner that defeated it gains 2 Haste next turn.\nAll parts of Drifting Fox are inflicted with 2 Bind and 1 Umbrella Splinters.
   PL: gdy ta jednostka zostaje pokonana, pokonujący ją Grzesznik zyskuje 2 Pośpiechu w następnej turze.\nwszystkie Części Błędnego Lisa otrzymują 2 Spętania i 1 Odłamki Parasola.

114. [AI · desc] 이 유닛에 간절한 성과 가 있을 때 아래의 효과가 적용된다.\n- 동랑의 공격으로만 처치 가능.\n- 수감자가 이 유닛의 체력을 1로 만들면, 수감자가 체력을 회복하고 이 유닛이 공허한 영예 를 얻음\n- 동랑이 이 유닛을 처치하면, 동랑이 체력을 회복한 뒤 다음 턴에 강화됨
   źródło: Passives_Abnormality.json :: dataList[id=805602].desc
   EN: While this unit has Earnest Accomplishment, the following effects apply:\n- Can only be defeated with Dongrang's attacks.\n- If a Sinner drops this unit's HP to 1, the Sinner heals HP, and this unit gains Empty Honor.\n- If Dongrang defeats this unit, Dongrang heals HP and powers up next turn.
   PL: gdy ta jednostka ma Szczere Osiągnięcie, stosowane są następujące efekty:\n- może zostać pokonana wyłącznie atakami Dongranga.\n- jeżeli Grzesznik sprowadzi HP tej jednostki do 1, Grzesznik przywraca HP, a ta jednostka zyskuje Pustą Chwałę.\n- jeżeli Dongrang pokona tę jednostkę, Dongrang przywraca HP, a w następnej turze zostaje wzmocniony

115. [AI · desc] 이 유닛에 공허한 영예 가 있을 때 아래의 효과가 적용된다.\n- 동랑의 공격으로만 처치 가능.\n- 동랑이 처치하면, 동랑이 체력을 잃은 뒤 공허함 1을 얻고 다음 턴에 약화됨
   źródło: Passives_Abnormality.json :: dataList[id=805603].desc
   EN: While this unit has Empty Honor, the following effects apply:\n- Can only be defeated with Dongrang's attacks.\n- If Dongrang defeats this unit, Dongrang loses HP, gains 1 Emptiness, and is weakened next turn
   PL: gdy ta jednostka ma Pustą Chwałę, stosowane są następujące efekty:\n- może zostać pokonana wyłącznie atakami Dongranga.\n- jeżeli Dongrang pokona tę jednostkę, Dongrang traci HP, zyskuje 1 Emptiness i w następnej turze zostaje osłabiony

116. [AI · desc] 매 턴 시작시 키다리 요정에게 회복량 증가 1, 공격 위력 1 증가를 부여함.
   źródło: Passives_Abnormality.json :: dataList[id=80620101].desc ; dataList[id=806201].desc
   EN: At the start of the turn, give 1 HP Healing Boost and 1 Attack Power Up to Fairy-Long-Legs.
   PL: na początku tury nakłada 1 HP Healing Boost i 1 Wzrost Mocy Ataku na Długonogą Wróżkę.

117. [AI · desc] 자신이 체력이 70% 미만이면, 마구 마구 찍기, 세게! 찍기, 게거품 스킬이 현재 체력이 자신을 제외하고 가장 낮은 아군을 지정함\n아군 공격 시 피해량만큼 체력 회복.\n아군 처치 시 피해량의 2배만큼 체력 회복.
   źródło: Passives_Abnormality91-4.json :: dataList[id=806304].desc
   EN: At less than 70% HP, Brutal Pummelling, Powerful! Pummel, and Foaming skills target another ally with the least current HP.\nWhen attacking an ally, heals HP by the damage dealt.\nWhen defeating an ally, heals HP by double the damage dealt.
   PL: przy mniej niż 70% HP, Umiejętności „Brutalne Walenie”, „Mocne! Bicie” i „Foaming” wskazują innego sojusznika z najniższym aktualnym HP.\natakując sojusznika, przywraca HP równe zadanym obrażeniom.\nzabijając sojusznika, przywraca HP równe podwojonym zadanym obrażeniom.

118. [AI · name] 참선
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852701].name
   EN: Dhyāna
   PL: Medytacja

119. [AI · desc] 모든 캐릭터가 공격 적중시마다 업보를 10씩 공격 대상에게 옮긴다. 합 횟수가 높을수록 옮겨지는 업보가 증가한다.(1합당 +5)\n아군이 살아있는 동안에는 나는 비워내느니에게는 업보가 옮겨지지 않는다.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852703].desc
   EN: All units transfer 10 of their Karma to their targets after a successful attack.\n(5 more Karma is transferred per Clash count.)\nKarma is not transferred to My Form Empties as long as its allies are alive.
   PL: wszystkie jednostki przenoszą 10 Karmy na swoje cele po udanym ataku.\n(+5 za każde starcie.)\nKarma nie jest przenoszona na jednostkę „Forma, Którą Wypełnia Pustka”, dopóki żyją jego sojusznicy.

120. [AI · name] 변
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852705].name
   EN: Nirmāna
   PL: Przemiana

121. [AI · desc] 전봇대가 흐트러짐 상태거나 부위 파괴되었으면, [DogThunder]가 0이 되고 이번 턴에 골목파수견의 공격 스킬이 전부 취소됨
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951803].desc
   EN: When the telephone pole is Staggered or Broken, lose all [DogThunder];\nAll Attack Skills of the Alleyway Watchdog will then be canceled for the turn
   PL: gdy Słup Telekomunikacyjny zostaje Przełamany lub zniszczony, [DogThunder] spada do 0;\nwszystkie Umiejętności ataku Psa Stróżującego Zaułków zostają w tej turze anulowane

122. [AI · name] 참선
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953401].name
   EN: Dhyāna
   PL: Medytacja

123. [AI · desc] 모든 캐릭터가 공격 적중시마다 [Cycle]를 10씩 공격 대상에게 옮김\n옮겨지는 [Cycle]는 1합 당 5만큼 증가함\n아군이 살아있는 동안에는 나는 비워내느니에게는 [Cycle]가 옮겨지지 않음
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953402].desc
   EN: All units transfer 10 of their [Cycle] to their targets On Hit\n([Cycle] Stack transferred increases by 5 per Clash count)\n[Cycle] is not transferred to My Form Empties as long as its allies are alive
   PL: wszystkie jednostki przenoszą 10 [Cycle] na swoje cele przy trafieniu\n(stos przenoszonego [Cycle] rośnie o 5 za każde starcie)\n[Cycle] nie jest przenoszona na jednostkę „Forma, Którą Wypełnia Pustka”, dopóki żyją jego sojusznicy

124. [AI · name] 변
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=953404].name
   EN: Nirmāna
   PL: Przemiana

125. [AI · desc] 체력이 전체 체력의 15%만큼 남았다면, 매 턴마다 속박 10, 공격 위력 감소 1 얻음\n새로 소환된 낡은 우산 체력 30% 증가. 매 턴마다 무언가를 찾는 울음소리 사용
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=853903].desc
   EN: At 15% HP, this unit gains 10 Bind and 1 Attack Power Down every turn\nNewly spawned Old Umbrellas have 30% more HP. Uses 'Cries Seeking Something' every turn.
   PL: przy 15% HP, co turę zyskuje 10 Spętania i 1 Spadek Mocy Ataku\nnowo przywołane Stare Parasole mają o 30% więcej HP. co turę używa 'Płacz Szukający Czegoś'.

126. [AI · desc] 이 유닛이 인격에 의해 처치되면 다음 턴에 처치한 캐릭터 신속 2 얻음.\n떠돌이 여우 모든 부위에 속박 2 부여.\n떠돌이 여우에게 우산 파편 1 부여.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854001].desc
   EN: When this unit is defeated, the unit that defeated it gains 2 Haste next turn.\nAll Drifting Fox parts are inflicted with 2 Bind.\nApply 1 Umbrella Splinters to Drifting Fox.
   PL: gdy ta jednostka zostaje pokonana, pokonująca ją jednostka zyskuje 2 Pośpiechu w następnej turze.\nwszystkie Części Błędnego Lisa otrzymują 2 Spętania.\nnakłada 1 Odłamki Parasola na Błędnego Lisa.

127. [AI · desc] 요정주가 있을 때, 모든 부위 <sprite name="Binding"><color=#e30000><u><link="Binding">속박</color></link></u>을 5 얻음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854202].desc
   EN: When Fairy Wine is on the field, all Parts gain 5 <sprite name="Binding"><color=#e30000><u><link="Binding">Bind</color></link></u>
   PL: gdy Wino Wróżek jest na polu, wszystkie Części zyskują 5 <sprite name="Binding"><color=#e30000><u><link="Binding">Spętania</link></u></color>

128. [AI · desc] 인격에게 죽었을 때, 모든 인격에게 다음 턴에 취기 5를 부여.\n죽지 않았을 때, 신사 요정에게 다음 턴에 체력 10% 회복, 공격 위력 증가 2, 신속 2, 보호 2를 부여함.\n턴 종료 시 소멸
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854301].desc ; dataList[id=854801].desc
   EN: When defeated by an Identity, inflict 5 Tipsy on all Identities next turn\nIf not defeated, Fairy Gentleman heals 10% HP and gains 2 Attack Power Up, 2 Haste, and 2 Protection next turn\nExpires at Turn End
   PL: gdy pokonane przez Tożsamość, nakłada 5 Pijackiego Nastroju wszystkim Tożsamościom w następnej turze.\njeżeli nie pokonane, Wróżkowy Dżentelmen przywraca 10% HP i zyskuje 2 Wzrost Mocy Ataku, 2 Pośpiechu i 2 Ochrony w następnej turze.\nwygasa na koniec tury

129. [AI · desc] 매 턴 시작 시 키다리 요정과 신사 요정이 체력 회복 증가 3, 공격 위력 증가 1을 얻음.\n4턴 이상 클로버가 생존해 있다면, 추가로 공격 위력 증가 1, 피해량 증가 2를 얻음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854601].desc
   EN: Apply the following effects on Fairy-Long-Legs and Fairy Gentleman:\n- Turn Start: Gain 3 HP Healing Boost and 1 Attack Power Up\n- If the Clover survives for 4+ Turns, gain an additional 1 Attack Power Up and 2 Damage Up
   PL: stosuje następujące efekty na Długonogą Wróżkę i Wróżkowego Dżentelmena:\n- na początku tury: zyskuje 3 HP Healing Boost i 1 Wzrost Mocy Ataku\n- jeżeli Clover przetrwa 4+ tury, dodatkowo zyskuje 1 Wzrost Mocy Ataku i 2 Wzrost Obrażeń

130. [AI · desc] 요정주가 있을 때, <sprite name="Binding"><color=#e30000><u><link="Binding">속박</color></link></u>을 5 얻음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854702].desc
   EN: When Fairy Wine is on the field, all Parts gain 5 <sprite name="Binding"><color=#e30000><u><link="Binding">Bind</color></link></u>
   PL: gdy Wino Wróżek jest na polu, wszystkie Części zyskują 5 <sprite name="Binding"><color=#e30000><u><link="Binding">Spętania</link></u></color>

131. [AI · desc] 황금 시간 발동 이후, 턴 시작 시 취약 2 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855102].desc
   EN: After activating Golden Time, gain 2 Fragile at the start of the turn.
   PL: po uaktywnieniu Złotego Czasu, zyskuje 2 Wrażliwości na początku tury.

132. [AI · desc] 증기총 부위 파괴 시, 모든 부위의 호흡 전부 소모.\n증기총 부위가 파괴된 이후, <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</color></link></u>을 얻을 때마다 <sprite name="Vulnerable"><color=#e30000><u><link="Vulnerable">취약</color></link></u>을 <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</color></link></u>만큼 얻음.\n증기총 부위가 파괴된 이후, 매 공격 스킬 사용 시 호흡 1을 잃음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855503].desc
   EN: When the Steam Blaster is broken, completely spend all parts' Poise.\nAfter the Steam Blaster is broken, gain <sprite name="Vulnerable"><color=#f8c200><u><link="Vulnerable">Fragile</color></link></u> equal to the number of <sprite name="Breath"><color=#e30000><u><link="Breath">Poise</color></link></u> every time this unit gains <sprite name="Breath"><color=#f8c200><u><link="Breath">Poise</color></link></u>.\nAfter the Steam Blaster is broken, lose 1 Poise every time this unit uses an Attack Skill.
   PL: gdy Miotacz Pary zostaje zniszczony, całkowicie zużywa Oddech wszystkich Części.\npo zniszczeniu Miotacza Pary, za każdym razem, gdy jednostka zyskuje <sprite name="Breath"><color=#f8c200><u><link="Breath">Oddech</link></u></color>, zyskuje <sprite name="Vulnerable"><color=#e30000><u><link="Vulnerable">Wrażliwość</link></u></color> w liczbie równej zyskanemu <sprite name="Breath"><color=#f8c200><u><link="Breath">Oddechowi</link></u></color>.\npo zniszczeniu Miotacza Pary, traci 1 Oddech przy każdym użyciu Umiejętności ataku.

133. [AI · desc] 증기총 부위 피격 시, <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</color></link></u>과 호흡 횟수 1 감소
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855506].desc
   EN: When the Steam Blaster is hit, lose 1 <sprite name="Breath"><color=#f8c200><u><link="Breath">Poise</color></link></u> and 1 Poise Count
   PL: gdy Miotacz Pary zostanie trafiony, traci 1 <sprite name="Breath"><color=#f8c200><u><link="Breath">Oddechu</link></u></color> i 1 Licznika Oddechu

134. [AI · desc] 장미 표지판이 제압되면 함께 제압됨
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855606].desc
   EN: Dies when Sign of Roses is defeated
   PL: ginie razem ze Znakiem Róż

135. [AI · desc] 피가 흐르는 차원을 통과했다면, 피해량 +10%
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856001].desc
   EN: Deal +10% damage after passing through the Hemorrhaging Dimension[TabExplain]
   PL: zadaje +10% obrażeń po przejściu przez Krwawiący Wymiar[TabExplain]

136. [AI · desc] 독이 들끓는 차원을 통과했다면, 본체 최대 체력 +20%
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856101].desc
   EN: Core gains +20% max HP after passing through the Poisonous Dimension[TabExplain]
   PL: Core zyskuje +20% Maks. HP po przejściu przez Wymiar Wrzącej Trucizny[TabExplain]

137. [AI · desc] 끊임없이 진동하는 차원을 통과했다면, 속도 최솟값 +1, 속도 최댓값 +1
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856201].desc
   EN: Min & Max Speed +1 after passing through the Tremoring Dimension[TabExplain]
   PL: Minimalna i Maksymalna Szybkość +1 po przejściu przez Nieustannie Wstrząsany Wymiar[TabExplain]

138. [AI · desc] 전류를 뿜어내는 차원을 통과했다면, 코인 위력 +1
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856301].desc
   EN: Gain +1 Coin Power after passing through the Electrifying Dimension[TabExplain]
   PL: zyskuje +1 Moc Monet po przejściu przez Wymiar Emitujący Prąd[TabExplain]

139. [AI · desc] 장미 표지판 본체 잡으면 사망
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856405].desc ; dataList[id=856504].desc ; dataList[id=856604].desc ; dataList[id=856704].desc ; dataList[id=856805].desc ; dataList[id=856905].desc ; dataList[id=857005].desc
   EN: Dies when the Core of Sign of Roses is killed
   PL: ginie, gdy Rdzeń Znaku Róż zostaje zabity

140. [AI · desc] 턴 시작시 요정주가 있으면, 모든 부위가 [Binding] 5 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960102].desc
   EN: Turn Start: When Fairy Wine is on the field, all Parts gain 5 [Binding]
   PL: na początku tury, gdy Wino Wróżek jest na polu, wszystkie Części zyskują 5 [Binding]

141. [AI · desc] 체력이 0이 되면, 무작위 인격 3명에게 다음 턴에 [TipsinessRail] 5를 부여하고, 남은 인격에게 다음 턴에 [ParryingResultDown] 5를 부여함\n\n턴 종료시 요정주가 소멸하고, 다음 턴에 신사 요정의 본체 체력 10% 회복, [Enhancement] 2, [Agility] 2, [Protection] 2를 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960201].desc
   EN: At 0 HP, inflict 5 [TipsinessRail] on 3 random Identities next turn, and inflict 5 [ParryingResultDown] on the other Identities next turn\n\nTurn End: Fairy Wine is removed from the field; Fairy Gentleman heals 10% Core HP and gains 2 [Enhancement], 2 [Agility], and 2 [Protection] next turn
   PL: przy 0 HP, nakłada 5 [TipsinessRail] na 3 losowe Tożsamości w następnej turze, a pozostałym Tożsamościom nakłada 5 [ParryingResultDown] w następnej turze\n\nna koniec tury Wino Wróżek znika z pola; Wróżkowy Dżentelmen przywraca 10% HP Core i zyskuje 2 [Enhancement], 2 [Agility] i 2 [Protection] w następnej turze

142. [AI · desc] 키다리 요정과 신사 요정에게 아래 효과 부여\n- 매 턴 시작 시 [Enhancement] 1 부여\n- 턴 종료 시 다음 턴에 [Enhancement] 1, [AttackDmgUp] 1 부여 (매 턴마다 얻는 효과량 +1)
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960401].desc
   EN: Apply the following effects on Fairy-Long-Legs and Fairy Gentleman:\n- Turn Start: Gain 1 [Enhancement]\n- Turn End: Gain 1 [Enhancement] and 1 [AttackDmgUp] next turn (gain +1 more every turn)
   PL: stosuje następujące efekty na Długonogą Wróżkę i Wróżkowego Dżentelmena:\n- na początku tury: zyskuje 1 [Enhancement]\n- na koniec tury: zyskuje 1 [Enhancement] i 1 [AttackDmgUp] w następnej turze (co turę zyskuje o 1 więcej)

143. [AI · desc] 본체 체력이 60% 이하가 되면, 턴이 종료되고 패턴이 변경됨\n- 차원 도주[TabExplain] 패시브 비활성화\n- 갇혀버린 차원 탈출 패시브 비활성화\n- 양팔이 파괴되지 않은 상태면, 일정 턴마다 강력한 스킬을 사용
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960504].desc
   EN: At 60% or less Core HP, end turn and gain a new pattern\n- Deactivate "Dimensional Escape" Passive\n- Deactivate "Trapped Dimensional Escape" Passive\n- If neither of the arms is broken, use a powerful Skill every few turns
   PL: przy 60% lub mniej HP Core, tura się kończy i wzorzec się zmienia\n- dezaktywuje pasywkę „Wymiarowa Ucieczka”\n- dezaktywuje pasywkę „Uwięziona Wymiarowa Ucieczka”\n- jeżeli żadne ramię nie jest zniszczone, co kilka tur używa potężnej Umiejętności

144. [AI · desc] 피가 흐르는 차원을 통과했다면, 피해량 +10%
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960601].desc
   EN: Deal +10% damage after passing through the Hemorrhaging Dimension[TabExplain]
   PL: jeżeli przeszła przez Krwawiący Wymiar[TabExplain], zadaje +10% obrażeń

145. [AI · desc] 독이 들끓는 차원을 통과했다면, 본체 최대 체력이 20% 증가
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960701].desc
   EN: Core gains +20% max HP after passing through the Poisonous Dimension[TabExplain]
   PL: jeżeli przeszła przez Wymiar Wrzącej Trucizny[TabExplain], Korpus zyskuje +20% Maks. HP

146. [AI · desc] 끊임없이 진동하는 차원을 통과했다면, 최소 속도와 최대 속도 1 증가
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960801].desc
   EN: Min & Max Speed +1 after passing through the Tremoring Dimension[TabExplain]
   PL: Minimalna i Maksymalna Szybkość +1 po przejściu przez Nieustannie Wstrząsany Wymiar[TabExplain]

147. [AI · desc] 전류를 뿜어내는 차원을 통과했다면, 코인 위력 +1
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960901].desc
   EN: Coin Power +1 after passing through the Electrifying Dimension[TabExplain]
   PL: zyskuje +1 Moc Monet po przejściu przez Wymiar Emitujący Prąd[TabExplain]

148. [AI · desc] 장미 표지판 본체 사망 시 사망
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961006].desc
   EN: Dies when the Core of Sign of Roses is killed
   PL: ginie, gdy Rdzeń Znaku Róż zostaje zabity

149. [AI · desc] 황금 시간 발동 이후, 턴 시작 시 [Vulnerable] 2 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961802].desc
   EN: After activating Golden Time, gain 2 [Vulnerable] at the next Turn Start
   PL: po uaktywnieniu Złotego Czasu, zyskuje 2 [Vulnerable] na początku następnej tury

150. [AI · desc] 증기총 부위 파괴 시, 모든 부위의 [Breath] 전부 소모\n증기총 부위가 파괴된 이후, [Breath]을 얻을 때마다 [Vulnerable]을 1 얻음\n증기총 부위가 파괴된 이후, 매 공격 스킬 사용 시 [Breath] 1을 잃음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962303].desc
   EN: When Steam Blaster is broken, completely lose [Breath] on all Parts\nOnce Steam Blaster is broken, every time this unit gains [Breath], gain 1 [Vulnerable] for every [Breath] gained\nOnce Steam Blaster is broken, lose 1 [Breath] On Use of an Attack Skill
   PL: gdy Miotacz Pary zostaje zniszczony, całkowicie traci [Breath] wszystkich Części\npo zniszczeniu Miotacza Pary, za każdym razem, gdy jednostka zyskuje [Breath], zyskuje 1 [Vulnerable] za każde zyskane [Breath]\npo zniszczeniu Miotacza Pary, traci 1 [Breath] przy każdym użyciu Umiejętności ataku

151. [AI · desc] 증기총 부위 피격 시, [Breath]과 [Breath] 횟수 1 감소
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962306].desc
   EN: When Steam Blaster is hit, lose 1 [Breath] and 1 [Breath] Count
   PL: gdy Miotacz Pary zostanie trafiony, traci 1 [Breath] i 1 Licznik [Breath]

152. [AI · desc] 체력이 전체 체력의 15%만큼 남았다면, \n- 매 턴마다 [Binding] 10, [Reduction] 1 얻음\n- 새로 소환된 낡은 우산 체력 30% 증가\n- 매 턴마다 ‘무언가를 찾는 울음소리’ 또는 ‘애원하는 울음소리’ 사용
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962403].desc
   EN: At 15% HP, trigger the following effects:\n- Gain 10 [Binding] and 1 [Reduction] every turn\n- Newly spawned Old Umbrellas have 30% more HP\n- Use "Cries Seeking Something" or "Pleading Cries" every turn
   PL: przy 15% HP uruchamia następujące efekty:\n- co turę zyskuje 10 [Binding] i 1 [Reduction]\n- nowo przywołane Stare Parasole mają o 30% więcej HP\n- co turę używa „Płacz Szukający Czegoś” lub „Błagalne Jęki”

153. [AI · desc] 이 유닛이 인격의 스킬 종료시 사망했으면, 해당 인격이 정신력 10 회복, 다음 턴에 [Agility] 2 얻음\n\n이 유닛 사망 시, 떠돌이 여우에게 모든 부위에 [ShardOfUmbrella] 1과 [Binding] 2 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962501].desc
   EN: When this unit is defeated at Skill End of an Identity, the said Identity heals 10 SP and gains 2 [Agility] next turn \n\nWhen this unit is defeated, inflict 1 [ShardOfUmbrella] and 2 [Binding] on all Drifting Fox Parts
   PL: gdy ta jednostka ginie na koniec Umiejętności Tożsamości, ta Tożsamość przywraca 10 Poczytalności i zyskuje 2 [Agility] w następnej turze\n\ngdy ta jednostka ginie, nakłada 1 [ShardOfUmbrella] i 2 [Binding] na wszystkie Części Błędnego Lisa

154. [AI · desc] 잠식 액체를 사용하는 턴에 속도가 3이 됨.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857302].desc
   EN: Fix this Part's speed to 3 for a turn when using Devouring Fluid.
   PL: w turze użycia „Płyn Podżerający”, Szybkość tej Części zostaje ustalona na 3.

155. [AI · desc] 홍염살을 사용할 때, 환상체의 [MRcAiBa]가 0개라면 불씨 지피기를 사용함.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857704].desc
   EN: When using Ardor Blossom Star, if the Abnormality has 0 [MRcAiBa], use Stoke the Flames.
   PL: przy użyciu „Gwiazda Płomiennego Kwiatu”, jeżeli anomalia ma 0 [MRcAiBa], używa „Rozdmuchanie Płomieni”.

156. [AI · desc] 흩뿌려지는 목화로 합 패배 시, 다음 턴에 뒤덮혀오는 목화를 사용함.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857805].desc
   EN: If this unit loses a Clash using Scattering Gossypium, use Encroaching Gossypium next turn.
   PL: jeżeli ta jednostka przegrywa Starcie używając „Rozsypująca Się Bawełna”, w następnej turze używa „Zalewająca Bawełna”.

157. [AI · desc] 주인님의 초상화와 연결된 슬롯일 경우, 초상화의 색상과 같은 색의 파장이 일어남
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860501].desc
   EN: If a Skill Slot is attached to the Master's Portrait, a shockwave in the same color as the aura around the Master's Portrait occurs when the Portrait is revealed
   PL: jeżeli slot Umiejętności jest podpięty do „Portret Pana”, przy ujawnieniu Portrait powstaje fala uderzeniowa w tym samym kolorze, co aura wokół „Portret Pana”

158. [AI · desc] 초상화가 있을 때, 속성 및 공격 유형 내성이 0.5씩 감소 및 [Protection] 8을 얻음.\n적이 주인님의 초상화를 처치했다면, [UninvitedGuest]을 부여, 다음 턴동안 자신의 물리 내성이 0.5 상승하고 취약 5 얻음.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860507].desc
   EN: When the Portraits are present, reduce Affinity & Attack Type Resistances by 0.5, and gain 8 [Protection].\nIf the enemies defeated the Master's Portrait, inflict [UninvitedGuest] to the unit that defeated it; then gain 0.5 Phys. Resistances and 5 Fragile for the next turn.
   PL: gdy Portrety są obecne, Odporność na Atrybuty i Typy Ataku maleje o 0.5, a jednostka zyskuje 8 [Protection].\njeżeli wrogowie pokonali „Portret Pana”, nakłada [UninvitedGuest] na jednostkę, która je pokonała; następnie zyskuje 0.5 Odporności na Typy Ataku i 5 Wrażliwości na następną turę.

159. [AI · desc] 턴 종료 시 전기양에게 다음 턴에 [ThundercloudFormation] 4 부여.\n이미 있다면, 부여하지 않음.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862801].desc
   EN: Turn End: Apply 4 [ThundercloudFormation] to the Dreaming Electric Sheep next turn.\nDoes not apply more of this effect if it already has this effect.
   PL: na koniec tury, nakłada 4 [ThundercloudFormation] na Śniącą Elektryczną Owcę w następnej turze.\njeżeli jednostka już ten efekt ma, nie nakłada kolejnego.

160. [AI · desc] 남은 체력이 전체 체력의 75% 이하일 때, 패턴 변경\n패턴 변경 시 옛 G사 부장과 짙어진 패잔병을 소환하고, 현재 체력이 가장 낮은 대상에게 징표 부여.\n- 자신의 속도 최솟값, 최댓값이 1이 됨.\n- 보호막 체력 300을 얻음.
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863003].desc
   EN: At 75%- HP, gain a new pattern\nWhen gaining a new pattern, summon G Corp. Head Manager and Downcast Veteran; then, inflict Stigmatized on the target with the least current HP\n- Change Min & Max Speed values on self to 1.\n- Gain 300 Shield HP.
   PL: przy 75%- HP, zmienia wzorzec\nprzy zmianie wzorca przywołuje Szefa Wydziału G Corp. i Zmroczonego Rozbitego Żołnierza; następnie nakłada Napiętnowanego na cel z najniższym aktualnym HP\n- Minimalna i Maksymalna Szybkość tej jednostki wynosi 1.\n- zyskuje 300 HP Tarczy.

161. [AI · desc] 흉탄의 사수에게 사망 시 다음 턴에 흉탄의 사수에게 [Agility] 1, [Enhancement] 1, [AttackDmgUp] 2 부여
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863101].desc
   EN: When killed by Der Fluchschütze, apply 1 [Agility], 1 [Enhancement], and 2 [AttackDmgUp] next turn to Der Fluchschütze
   PL: gdy jednostka ginie od Strzelca Przeklętej Kuli, nakłada na Strzelca Przeklętej Kuli 1 [Agility], 1 [Enhancement] i 2 [AttackDmgUp] w następnej turze

162. [AI · desc] 지난 날의 침낭이 등장한 첫 턴 시작 시, [Breath] 위력 10, [Breath] 횟수 10을 얻음\n\n턴 종료 시 [Breath] 위력 또는 [Breath] 횟수가 10 미만이면, 본체의 최대 체력의 2%만큼 머리의 체력을 소모하여 [Breath] 5 얻고 [Breath] 횟수 5 증가 (이 효과로 파괴되거나 사망하지 않음)
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863201].desc
   EN: At the first Turn Start of the turn Sleeping Bag of a Bygone Day appeared, it gains 10 [Breath] Potency and +10 [Breath] Count\n\nTurn End: at less than 10 [Breath] Potency or [Breath] Count, consume HP from the Head Part equal to 2% of the Core's max HP to gain 5 [Breath] and +5 [Breath] Count (cannot be Part broken or defeated due to this effect)
   PL: na początku pierwszej tury, w której pojawił się „Śpiwór Minionych Dni”, zyskuje 10 Siły [Breath] i +10 Licznik [Breath]\n\nna koniec tury, jeżeli Siła [Breath] lub Licznik [Breath] jest niższy niż 10, zużywa HP Części-Głowy równe 2% Maks. HP Core, by zyskać 5 [Breath] i +5 Licznik [Breath] (ten efekt nie może zniszczyć Części ani pokonać jednostki)

163. [AI · desc] 본체의 체력이 40% 이하가 되면 다음 턴에 ‘고통 함께하기’를 사용
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863207].desc
   EN: At 40% or less Core HP, use 'Share the Pain' next turn
   PL: przy 40% lub mniej HP Core, w następnej turze używa „Dziel Ból”

164. [AI · desc] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제. 이후 [CrimsonTakeDamageUp] 2 얻고 다음 턴까지 ‘설치 미술 제 3호 ‘간이늑골’’ 사용 불가능 (전투당 1회)\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955401].desc
   EN: Take -30% HP, SP damage from [Combustion], [Vibration], [Burst], and [Sinking]\nTake -50% damage from [Laceration]\n\nTurn Start: If this unit is Staggered, recover from Stagger. Afterward, gain 2 [CrimsonTakeDamageUp] and becomes unable to use "Installation Art no. 3: Improvised Ribcage" until next turn (once per Encounter)\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: otrzymuje -30% obrażeń HP i Poczytalności od [Combustion], [Vibration], [Burst] i [Sinking]\notrzymuje -50% obrażeń od [Laceration]\n\nna początku tury, jeżeli jest Przełamana, dochodzi do siebie z Przełamania. następnie zyskuje 2 [CrimsonTakeDamageUp] i do następnej tury nie może użyć „Sztuka Instalacji nr 3: Improwizowana Klatka Piersiowa" (1 raz na walkę)\n\nna koniec tury za każde 4 [Combustion] na sobie zyskuje 1 [DefenseDown] w następnej turze (maks. 15)

165. [AI · desc] 턴 종료 시 살아있는 아군이 자신만 있거나 본체 체력이 50%이하면, 다음 턴에 ‘영원히 같이 놀자~!’를 사용함 (전투당 1회)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955602].desc
   EN: Turn End: If this unit is the only surviving ally, or if the Core is at 50%- HP, use "Let's Play Together Forever~!" next turn (once per Encounter)
   PL: na koniec tury, jeżeli ta jednostka jest jedynym żyjącym sojusznikiem albo HP Core wynosi 50% lub mniej, używa w następnej turze „Bawmy się Razem Zawsze~!" (1 raz na walkę)

166. [AI · desc] 턴 시작 시 인형 부위가 <color=#ff9000><mark=#ff000040><b><u>자신을 제외한 아군 수만큼 [Protection]를 얻음</u></b></mark></color>\n\n인형 부위가 파괴되면 놀아줄래와 남은 아군이 사망함
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955603].desc
   EN: Turn Start: The "Stuffed Toy" Part <color=#ff9000><mark=#ff000040><b><u>gains [Protection] equal to the number of allies excluding this unit</u></b></mark></color>\n\nWhen the "Stuffed Toy" Part is destroyed, Will You Play? and its remaining allies are killed
   PL: na początku tury część „Pluszowa Zabawka" <color=#ff9000><mark=#ff000040><b><u>zyskuje [Protection] równą liczbie sojuszników poza tą jednostką</u></b></mark></color>\n\ngdy część „Pluszowa Zabawka" zostanie zniszczona, „Pobawisz się?” i pozostali sojusznicy giną

167. [AI · desc] 스테이지 시작 시, 최대 체력의 1.3%만큼 보호막을 얻음\n체력이 90% 미만으로 내려가지 않음\n\n세 번째 턴 종료 전에 보호막이 파괴되면,\n해당 턴이 즉시 종료되고, 다음 턴에 <color=#ff6000><mark=#ff000040><b><u>특수 패턴</u></b></mark></color> 발동\n\n스킬 ‘태동 시작’ 공격 종료 시, 스테이지 전투가 종료됨
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956301].desc
   EN: Encounter Start: Gain 1.3% HP as Shield\nHP does not fall below 90%\n\nIf this unit's Shield is broken before the end of Turn 3,\nEnd the turn immediately and activate <color=#ff6000><mark=#ff000040><b><u>a unique pattern</u></b></mark></color> next turn\n\nAt Attack End of "The Quickening" Skill: End the Encounter
   PL: na początku walki zyskuje Tarczę równą 1.3% HP\nHP nie spada poniżej 90%\n\njeżeli Tarcza tej jednostki pęknie przed końcem 3. tury,\ntura natychmiast się kończy, a w następnej turze aktywuje się <color=#ff6000><mark=#ff000040><b><u>unikatowy wzorzec</u></b></mark></color>\n\npo zakończeniu ataku Umiejętności „Pierwsze Ruchy Płodu": kończy walkę

168. [AI · desc] 역린 부위가 자신을 메인 타겟 대상으로 한 스킬 피해만 받으며, 그 외의 피해를 받지 않음\n역린 부위 피격 시 다음 턴 스킬 슬롯에서 역린 부위가 사라지며, ‘역린지화’ 스킬로 소모한 [YesdragonSelfRefraction] 수치 1당, [AttackUp] 1, [DefenseDown] 1 얻음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956802].desc ; dataList[id=956908].desc
   EN: The Inverted Scale Part takes damage only from Skills that it is the main target of; does not take damage from any other sources\nWhen the Inverted Scale Part is hit, remove the Inverted Scale Part from the Skill Slots next turn; gain 1 [AttackUp] and 1 [DefenseDown] for every [YesdragonSelfRefraction] Stack consumed by the "Wrath of the Inverted Scale" Skill
   PL: część „Odwrócona Łuska” otrzymuje obrażenia tylko z Umiejętności, dla których jest głównym celem; nie otrzymuje obrażeń z innych źródeł\ngdy część „Odwrócona Łuska” zostanie trafiona, znika ze slotów Umiejętności w następnej turze; za każdy Stos [YesdragonSelfRefraction] zużyty przez Umiejętność „Gniew Odwróconej Łuski" zyskuje 1 [AttackUp] i 1 [DefenseDown]

169. [AI · desc] <noparse>매화첨</noparse> 부위가 파괴되지 않는 동안, 사망하지 않음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956902].desc
   EN: Cannot be killed as long as the Flower-burying Wedge Part isn't broken
   PL: nie może zginąć dopóki część „Klin Grzebiący Kwiaty” nie zostanie zniszczona

170. [AI · desc] 역린 부위가 파괴될 시, ‘진노’ 패시브가 발동하지 않음.\n역린 부위가 파괴되어 있는 동안 모든 부위에 [AttackUp] 3, [DefenseDown] 6 얻음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956903].desc
   EN: When the Inverted Scale Part is broken, the "Thundering Wrath" Passive does not activate\nWhile the Inverted Scale Part is broken, all Parts gain 3 [AttackUp] and 6 [DefenseDown]
   PL: gdy część „Odwrócona Łuska” zostanie zniszczona, pasywka „Thundering Wrath" nie aktywuje się\ndopóki część „Odwrócona Łuska” jest zniszczona, wszystkie Części zyskują 3 [AttackUp] i 6 [DefenseDown]

171. [AI · desc] 스테이지 시작 시 [YesdragonSelfRefraction] 3 얻음\n턴 종료 시 다음 턴에 [YesdragonSelfRefraction] 1 얻음\n‘진노’ 패시브가 발동할 때마다 얻는 [YesdragonSelfRefraction] 1 씩 증가\n- 역린 부위가 파괴되면, 추가 수치 초기화
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956907].desc
   EN: Encounter Start: Gain 3 [YesdragonSelfRefraction]\nTurn End: Gain 1 [YesdragonSelfRefraction] next turn\nGain +1 more [YesdragonSelfRefraction] from this effect every time the "Thundering Wrath" Passive triggers\n- When the Inverted Scale is broken, reset the increased [YesdragonSelfRefraction] gain
   PL: na początku walki zyskuje 3 [YesdragonSelfRefraction]\nna koniec tury zyskuje 1 [YesdragonSelfRefraction] w następnej turze\nza każdym razem gdy pasywka „Thundering Wrath" się aktywuje, z tego efektu zyskuje o 1 [YesdragonSelfRefraction] więcej\n- gdy część „Odwrócona Łuska” zostanie zniszczona, przyrost wartości zostaje zresetowany

172. [AI · desc] 전투 중 아군이 흐트러짐 상태가 되면, 그 아군에게 '내 손 잡아' 사용 (턴당 2회)
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004104].desc
   EN: When an ally is Staggered during an Encounter, use "Grab My Hand" on the said ally (2 times per turn)
   PL: Gdy w walce któryś sojusznik zostanie Przełamany, używa na nim Umiejętności „Złap Mnie za Rękę” (2 razy na turę)

173. [AI · desc] 공격 스킬로 적을 처치하지 못했을 때, 해당 적에게 '내가 끝내줄게…' 사용 (턴당 1회)
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004107].desc
   EN: When this unit fails to defeat an enemy using its Attack Skills, use "I'll End It for You..." on the said enemy (once per turn)
   PL: Gdy Umiejętność ataku nie pokonuje wroga, używa na nim Umiejętności „Skończę to za Ciebie…” (1 raz na turę)

174. [AI · desc] 아군이 적을 공격하여 피해를 입히면, 해당 공격 종료시 '빈틈찌르기'로 일방 공격함 (턴 당 2회)
   źródło: Passives_Assist-a1c8p2.json :: dataList[id=40000201].desc
   EN: When an ally deals damage by striking an enemy, use the Skill 'Weakness Thrust' as an Unopposed Attack after the ally's attack ends (2 times per turn)
   PL: Gdy sojusznik zadaje obrażenia wrogowi atakiem, po zakończeniu tego ataku wykonuje atak bez oporu Umiejętnością „Pchnięcie w Słaby Punkt” (2 razy na turę)

175. [AI · desc] 적이 자신을 제외한 아군을 공격 종료 후 공격당한 아군의 체력이 25% 미만이면, 공격자를 '가척아원'으로 일방 공격함 (전투 당 1회)
   źródło: Passives_Assist-a1c8p2.json :: dataList[id=40000202].desc
   EN: When an enemy attacks another ally, and if the allied unit has less than 25% HP after the attack, use the Skill 'Aiding Strike' as an Unopposed Attack against the attacker (once per Encounter)
   PL: Gdy wróg zaatakuje sojusznika poza tą jednostką, a po ataku HP tego sojusznika będzie niższe niż 25%, wykonuje atak bez oporu na atakującym Umiejętnością „Wspierający Cios” (1 raz na walkę)

176. [AI · desc] 턴 종료 시 자신을 제외한 모든 아군이 외부 효과로 행동 불가능 상태가 되면, 다음 턴에 '홍염살 최대 감응 【열화침식】' 장착
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000701].desc
   EN: Turn End: If all allies except for this unit are immobilized due to external effects, equip 'A.B.S Max Attunement 【Degraded Corrosion】' next turn
   PL: Koniec tury: jeżeli wszyscy sojusznicy poza tą jednostką zostali unieruchomieni przez efekty zewnętrzne, w następnej turze wyposaża Umiejętność „Maks. Dostrojenie Gwiazdy Płomiennego Kwiatu 【Zdegradowana Korozja】”

177. [AI · desc] 외부 효과로 정신력 피해를 받지 않고, 행동 불가능 상태가 되지 않음\n\n턴 종료 전 아군이 외부 효과로 행동 불가능 상태가 되면, ‘연기[TabExplain] 거두기’ 사용
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001309].desc
   EN: This unit does not take SP damage due to external effects and cannot become immobilized\n\nIf an ally becomes immobilized due to external effects before Turn End, use 'Abate the Smoke[TabExplain]'
   PL: Nie otrzymuje obrażeń SP od efektów zewnętrznych i nie może zostać unieruchomiona\n\nJeżeli przed końcem tury sojusznik zostanie unieruchomiony przez efekty zewnętrzne, używa „Rozwianie Dymu[TabExplain]”

178. [AI · desc] 스킬 종료 시 [Breath] 3당, [WindBlade] 1 얻음 (최대 5, 턴당 2회)\n\n기본 공격 스킬 종료 시 [WindBlade]이 15 이상이면, 적에게 ‘상전 청린화’ 발동 (턴당 1회)\n\n수비 스킬 합 패배 시 [Agility]이 3 이상이면, 수비 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않으며, 피격후 적에게 ‘골단’ 발동 (턴당 2회, 강제 흐트러짐 제외)
   źródło: Passives_Assist-exme.json :: dataList[id=40003802].desc
   EN: Skill End: Gain 1 [WindBlade] for every 3 [Breath] (max 5, 2 times per turn)\n\nOn Base Attack Skill End: At 15+ [WindBlade], activate "Even the Balance - Lucent Rippling Flame" on the enemy (once per turn)\n\nOn Defense Skill Clash Lose, if this unit has 3+ [Agility], this unit cannot be Staggered from taking damage until Defense Skill End, and activate "To Claim Their Bones" against the enemy after being hit (2 times per turn, excluding forced Staggers)
   PL: Koniec Umiejętności: zyskuje 1 [WindBlade] za każde 3 [Breath] (maks. 5, 2 razy na turę)\n\nKoniec Umiejętności ataku bazowego: przy 15+ [WindBlade] uruchamia na wrogu „Rozliczenie - Błękitny Falujący Płomień” (1 raz na turę)\n\nPo przegranej starciu Umiejętnością obrony, przy 3+ [Agility], do końca tej Umiejętności nie może zostać Przełamana przez obrażenia, a po trafieniu uruchamia na wrogu „Łamanie Kości” (2 razy na turę, poza wymuszonym Przełamaniem)

179. [AI · desc] 이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고, 해당 턴 동안 체력이 1로 유지됨 (전투당 1회)\n\n턴 종료 시 [Breath] 위력이 30 이상이면, 다음 턴에 속도 20으로 고정하고 맨 왼쪽 슬롯에 ‘육참’ 장착\n- 스킬 효과로 '육참'을 사용할 수 없으면, 이 효과는 발동하지 않음
   źródło: Passives_Assist-exme.json :: dataList[id=40004005].desc
   EN: In this Encounter, when this unit takes damage that brings its HP down to 0, nullify that damage; then, this unit's HP cannot drop below 1 for the turn (once per Encounter)\n\nTurn End: At 30+ [Breath] Potency, fix this unit's Speed to 20 next turn and equip "Yield My Flesh" on the leftmost Skill Slot\n- If "Yield My Flesh" becomes inaccessible due to Skill effect, this effect does not activate
   PL: W tej walce: gdy ta jednostka ma otrzymać obrażenia obniżające jej HP do 0, nie otrzymuje ich, a przez resztę tury jej HP nie spada poniżej 1 (1 raz na walkę)\n\nKoniec tury: przy 30+ Siły [Breath] zamraża Szybkość tej jednostki na 20 w następnej turze i wyposaża „Oddam Ciało” w skrajnie lewym slocie\n- jeżeli przez efekt Umiejętności „Oddam Ciało” jest niedostępna, ten efekt nie działa

180. [AI · desc] 체력이 20%이하일 때, 배로 갚기를 사용한다. (웨이브당 한 번)
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009603].desc
   EN: Use "Multifold Retribution' at 20% or less HP. (Once per wave)
   PL: używa „Wielokrotna Zemsta” przy HP równym 20% lub mniej. (1 raz na falę)

181. [AI · desc] 턴 시작 시 자신의 체력이 50% 이하면, 무작위 사특한 주살승을 1명 희생하여 (자신의 최대 체력 10% + 희생한 대상의 최대 체력 50%)만큼 체력을 회복, 25만큼 정신력을 회복, 흐트러짐 상태에서 해제됨 (턴당 1회)
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020902].desc
   EN: Turn Start: at 50% or less HP, sacrifice a random Wicked Deathrite Monk to heal (10% of this unit's HP + 50% of the sacrificed unit's HP) HP, heal 25 SP, and recover from Stagger (once per turn)
   PL: na Początku tury, przy HP równym 50% lub mniej, poświęca losowego Niegodziwego Mnicha Obrzędu Śmierci, by przywrócić HP równe (10% Maks. HP tej jednostki + 50% Maks. HP poświęconej jednostki), przywraca 25 SP i dochodzi do siebie z Przełamania (1 raz na turę)

182. [AI · name] 어긋난 규율
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021703].name
   EN: Regola Infranta
   PL: Złamana Reguła

183. [AI · desc] 자신이 사망했으면, 다음 턴 시작 시 모든 검계 소속 아군에게 [Breath] 5 부여, [Breath] 횟수 2 증가\n\n턴 시작 시 [Breath] 위력이 20 이상이면, 맨 왼쪽 슬롯에 ‘연참’ 장착
   źródło: Passives_Enemy-exme.json :: dataList[id=9105704].desc ; dataList[id=9105804].desc
   EN: If this unit is defeated, apply 5 [Breath] and +2 [Breath] Count on all Blade Lineage allies at the next Turn Start\n\nTurn Start: At 20+ [Breath] Potency, equip "Slash Series" on the leftmost Slot
   PL: jeżeli jednostka zostanie pokonana, na następnym Początku tury nakłada 5 [Breath] i +2 Licznika [Breath] wszystkim sojusznikom z Linii Miecza\n\nna Początku tury przy 20+ Siły [Breath] wyposaża „Seria Cięć” w skrajnie lewy Slot

184. [AI · desc] 이번 전투에서 작은 아우 베르너에게 다음 효과 적용\n- 최대 체력 +25%\n- <color=#ff6000><mark=#ff000040><b><u>타격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>
   źródło: Passives_Enemy-schema.json :: dataList[id=600605].desc
   EN: In this Encounter, apply the following effects on Little Brother Werner:\n- <color=#ff6000><mark=#ff000040><b><u>Take +25% damage from Blunt Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>
   PL: w tej walce stosuje następujące efekty na Młodszego Brata Wernera:\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +25% obrażeń od Umiejętności Uderzenia (w przypadku Umiejętności E.G.O, zamiast tego +100% obrażeń)</u></b></mark></color>

185. [AI · desc] 전봇대가 흐트러짐 상태거나 부위 파괴되었으면, [DogThunder]가 0이 되고 이번 턴에 골목파수견의 공격 스킬이 전부 취소됨
   źródło: Passives_Enemy-schema.json :: dataList[id=601104].desc
   EN: When Telepole is Staggered or Broken, lose all [DogThunder];\nAll Attack Skills of the Alleyway Watchdog will then be canceled for the turn
   PL: gdy Słup Telegraficzny zostaje Przełamany lub zniszczony, [DogThunder] spada do 0;\nwszystkie Umiejętności ataku Psa Stróżującego Zaułków zostają w tej turze anulowane

186. [AI · desc] 황금 시간 발동 이후, 턴 시작 시 [Vulnerable] 2 얻음
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014203].desc
   EN: After activating Golden Time, gain 2 [Vulnerable] at the next Turn Start
   PL: po uaktywnieniu Złotego Czasu, zyskuje 2 [Vulnerable] na początku następnej tury

187. [AI · desc] 황금 시간 발동 이후, 턴 시작 시 [Vulnerable] 3 얻음
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014302].desc
   EN: After activating Golden Time, gain 3 [Vulnerable] at the next Turn Start
   PL: po uaktywnieniu Złotego Czasu, zyskuje 3 [Vulnerable] na początku następnej tury

188. [AI · desc] 황금 시간 발동 이후, 턴 종료 시 취약 3 얻음
   źródło: Passives_Enemy.json :: dataList[id=9007002].desc
   EN: After activating Golden Time, gain 3 Fragile at turn end.
   PL: po uaktywnieniu Złotego Czasu, zyskuje 3 Wrażliwości na koniec tury.

189. [AI · name] 파티 종료
   źródło: Passives_Enemy.json :: dataList[id=9100402].name
   EN: Se Acabó la Fiesta
   PL: Koniec Imprezy

190. [AI · desc] 스테이지 시작 시, 오래된 게딱지 탄을 1 얻음
   źródło: Passives_Enemy91-4.json :: dataList[id=9008102].desc
   EN: Encounter Start: Gain 1 Molted Shell Shot
   PL: na początku walki: zyskuje 1 Strzał Zrzuconym Pancerzem
