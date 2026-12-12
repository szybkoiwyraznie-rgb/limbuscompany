# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passives` · elementów: 408

1. [AI · desc] 스테이지 시작시 [ChoiSwordsmanship] 5 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>3턴 마다 자신의 본국태세를 변경함</color></mark></b></u>\n\n턴 종료시 보호막을 보유한 상태면, 다음 턴에 [Breath] 5, [Breath] 횟수 2 얻음\n\n임경업이 아래 조건을 만족 시 ‘본국궁 - 살 날리기’가 포함된 패턴을 사용함\n- 2턴 연속으로 모든 합에서 졌을 시 (일방 공격은 체크하지 않음) \n- 흐트러진 다음 턴\n- 사기저하 및 패닉 시
   źródło: Passives-BossRaid.json :: dataList[id=501201].desc
   EN: Encounter Start: Gain 5 [ChoiSwordsmanship]\n\n<color=#ff6000><mark color=#ff000040><b><u>Assume a different Battleform of the Homeland every 3 turns</color></mark></b></u>\n\nTurn End: If this unit has Shield, gain 5 [Breath] and +2 [Breath] Count next turn\n\nWhen Im Gyeong-eop meets the following conditions, she uses a pattern that includes the "Bow of the Homeland - Arrowloose" Skill\n- When this unit lost all Clashes for 2 turns in a row (does not check for Unopposed Attacks)\n- In the turn after the turn in which this unit spent in Stagger\n- When in Low Morale or Panic
   PL: Na początku sceny zyskuje 5 [ChoiSwordsmanship]\n\n<color=#ff6000><mark color=#ff000040><b><u>Co 3 tury zmienia własną Postawę Ojczyzny</u></b></mark></color>\n\nNa koniec tury, jeżeli ma Tarczę, zyskuje 5 [Breath] i 2 Licznika [Breath] w następnej turze\n\nGdy Im Gyeong-eop spełnia poniższe warunki, stosuje wzorzec zawierający Umiejętność „Łuk Ojczyzny - Wypuszczenie Strzały”\n- Jeżeli przez 2 tury z rzędu przegrywa wszystkie starcia (ataki bez kontr nie są liczone)\n- W turze po Przełamaniu\n- Przy spadku morale i Panice

2. [AI · desc] [Laceration], [Burst], [Sinking]으로 받는 피해량 -30% (소수점 버림)\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n스테이지 첫 등장 시 [ChoiSwordsmanshipShield] 5 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanshipShield]이 소멸되었으면 다음 턴 흐트러짐 상태가 됨\n위 효과로 흐트러진 턴 종료 시 페이즈 변경</color></mark></b></u>\n- 1페이즈 중에는 체력이 <color=#ff6000><mark color=#ff000040><b><u>70% 미만</color></mark></b></u>으로 감소하지 않음\n- 체력이 70% 미만이면, 턴을 <color=#ff6000><mark color=#ff000040><b><u>즉시 종료</color></mark></b></u>하고 페이즈 변경\n- 페이즈 변경된 턴 시작시, 정신력 45까지 회복
   źródło: Passives-BossRaid.json :: dataList[id=501202].desc
   EN: Take -30% damage from [Laceration], [Burst], and [Sinking] (rounded down)\n\nGain the effects of [PanicChangeLock]; If this unit is Panicked at Turn End, reset SP to 45\n\nUpon entering the Encounter for the first time, gain 5 [ChoiSwordsmanshipShield]\n\n<color=#ff6000><mark color=#ff000040><b><u>When [ChoiSwordsmanshipShield] expires, become Staggered next turn\nAt the end of the turn this unit was Staggered, enter a new phase</color></mark></b></u>\n- Phase 1: This unit's HP cannot drop <color=#ff6000><mark color=#ff000040><b><u>below 70%</color></mark></b></u>\n- At less than 70% HP, end the turn <color=#ff6000><mark color=#ff000040><b><u>immediately</color></mark></b></u> and enter a new phase\n- At the start of the turn the phase changed, heal up to 45 SP
   PL: Otrzymuje -30% obrażeń z [Laceration], [Burst] i [Sinking] (zaokrąglone w dół)\n\nOtrzymuje efekty [PanicChangeLock]; jeżeli na koniec tury jest w Panice, Poczytalność ustawia się na 45\n\nPrzy pierwszym wejściu na scenę zyskuje 5 [ChoiSwordsmanshipShield]\n\n<color=#ff6000><mark color=#ff000040><b><u>Jeżeli [ChoiSwordsmanshipShield] wygaśnie, w następnej turze zostaje Przełamana\nNa koniec tury Przełamania tym efektem zmienia fazę</u></b></mark></color>\n- Podczas Fazy 1 HP nie spada poniżej <color=#ff6000><mark color=#ff000040><b><u>70%</u></b></mark></color>

3. [AI · desc] 스테이지 시작시 [ChoiSwordsmanship] 5 얻음\n\n3턴 마다 자신의 본국태세를 변경함\n\n참격 속성 스킬이 적중했으면, [Breath] 위력 1 얻음 (스킬당 1회)\n\n아래 조건 만족 시 ‘본국궁 - 살 날리기’가 포함된 패턴을 사용함\n- 2턴 연속으로 모든 합에서 졌을 시 (일방 공격은 체크하지 않음) \n- 흐트러진 다음 턴\n- 사기저하 및 패닉 시\n\n턴 시작시 자신의 [ChoiSwordsmanship] 수치가 최솟값이거나 최댓값일 때 강력한 스킬을 사용함\n전 턴에 ‘본국궁 - 살 날리기’를 사용했으면, 자신의 [ChoiSwordsmanship] 수치와 상관없이 강력한 스킬을 사용함\n자신의 체력이 60% 이하면, 자신의 [ChoiSwordsmanship] 수치와 상관없이 강력한 스킬을 사용함 (전투당 1회)
   źródło: Passives-BossRaid.json :: dataList[id=501301].desc
   EN: Encounter Start: Gain 5 [ChoiSwordsmanship]\n\nAssume a different Battleform of the Homeland every 3 turns\n\nOn Hit using a Slash Skill, gain 1 [Breath] Potency (once per Skill)\n\nWhen the following conditions are met, use a pattern that includes the "Bow of the Homeland - Arrowloose" Skill\n- When this unit lost all Clashes for 2 turns in a row (does not check for Unopposed Attacks)\n- Turn after Stagger\n- When in Low Morale or Panic\n\nTurn Start: At Min or Max [ChoiSwordsmanship] Stacks, use a powerful Skill\nIf this unit used the "Bow of the Homeland - Arrowloose" Skill in the last turn, use a powerful Skill regardless of [ChoiSwordsmanship] Stack on self\nAt 60% or lower HP, use a powerful Skill regardless of [ChoiSwordsmanship] Stack on self
   PL: Na początku sceny zyskuje 5 [ChoiSwordsmanship]\n\nCo 3 tury zmienia własną Postawę Ojczyzny\n\nPrzy trafieniu Umiejętnością Sieczną zyskuje 1 Moc [Breath] (1 raz na Umiejętność)\n\nPo spełnieniu poniższych warunków stosuje wzorzec zawierający Umiejętność „Łuk Ojczyzny - Wypuszczenie Strzały”\n- Jeżeli przez 2 tury z rzędu przegrywa wszystkie starcia (ataki bez kontr nie są liczone)\n- W turze po Przełamaniu\n- Przy spadku morale i Panice\n\nNa początku tury przy minimalnej lub maksymalnej wartości [ChoiSwordsmanship] stosuje potężną Umiejętność\nJeżeli w poprzedniej turze stosowała „Łuk Ojczyzny - Wypuszczenie Strzały”, stosuje potężną Umiejętność niezależnie od wartości [ChoiSwordsmanship]\nJeżeli HP wynosi 60% lub mniej, [ChoiSwordsmanship] tej jednostki nie maleje

4. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -30% (소수점 버림[TabExplain], [VibrationExplosion]로 인한 흐트러짐 손상은 제외)\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n턴 시작 시 아래 효과 적용\n- [ChoiSwordsmanshipOne]이고, [ChoiSwordsmanship] 수치가 5 미만이면, (5 - [ChoiSwordsmanship] 수치)만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음\n- [ChoiSwordsmanshipMany]이고, [ChoiSwordsmanship] 수치가 5 초과면, 초과하는 값만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음
   źródło: Passives-BossRaid.json :: dataList[id=501305].desc
   EN: Take -30% damage from [Combustion], [Laceration], [Vibration], [Burst], [Sinking] (rounded down, excluding Stagger Threshold raised by [VibrationExplosion])\n\nGain the effects of [PanicChangeLock]; If this unit is Panicked at Turn End, reset SP to 45\n\nTurn Start: Gain the following effects:\n- When in [ChoiSwordsmanshipOne]: At less than 5 [ChoiSwordsmanship] Stack, gain (5 - [ChoiSwordsmanship] Stack) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>\n- When in [ChoiSwordsmanshipMany]: At more than 5 [ChoiSwordsmanship] Stack, gain <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> equal to surplus [ChoiSwordsmanship] Stack past 5
   PL: Otrzymuje -30% obrażeń z [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] (zaokrąglone w dół[TabExplain], z wyłączeniem Podniesienia Prógu Przełamania przez [VibrationExplosion])\n\nOtrzymuje efekty [PanicChangeLock]; jeżeli na koniec tury jest w Panice, Poczytalność ustawia się na 45\n\nNa początku tury uruchamia poniższe efekty\n- W [ChoiSwordsmanshipOne], przy mniej niż 5 stosach [ChoiSwordsmanship], zyskuje (5 - stosy [ChoiSwordsmanship]) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</u></b></mark></color>\n- W [ChoiSwordsmanshipMany], przy więcej niż 5 stosach [ChoiSwordsmanship], zyskuje (nadwyżka ponad 5) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</u></b></mark></color>

5. [AI · desc] 턴 시작 시, 이전 턴에 <color=#ff6000><mark=#ff000040><b><u>자신에게 가장 많은 피해를 입힌 수감자에게 [Prey_leiheng] 1 부여</u></b></mark></color>\n\n뇌횡이 [Prey_leiheng]을 보유한 수감자를 공격하여 공격 종료 시 대상이\n- 흐트러진 경우, 모든 수감자들이 정신력 10 감소하고 이번 턴과 다음 턴에 [ParryingResultDown] 1 얻음 (턴당 1회)\n- 사망한 경우, 위의 효과가 1회 추가로 발동
   źródło: Passives-BossRaid.json :: dataList[id=501903].desc
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Inflict 1 [Prey_leiheng] against the Sinner that dealt the most damage to this unit</u></b></mark></color> last turn\n\nAfter Lei Heng attacks the Sinner that has [Prey_leiheng]:\n- If target is Staggered, all Sinners lose 10 SP and gain 1 [ParryingResultDown] for this turn and next turn (once per turn)\n- If target is defeated, activate the above effect once more
   PL: Na początku tury <color=#ff6000><mark=#ff000040><b><u>nakłada 1 [Prey_leiheng] na Grzesznika, który w poprzedniej turze zadał jej najwięcej obrażeń</u></b></mark></color>\n\nPo tym, jak Lei Heng zaatakowała Grzesznika posiadającego [Prey_leiheng], na koniec ataku, jeżeli cel\n- został Przełamany, wszyscy Grzesznicy tracą 10 Poczytalności i zyskują 1 [ParryingResultDown] w tej i następnej turze (1 raz na turę)\n- zginął, powyższy efekt uruchamia się dodatkowo 1 raz

6. [AI · desc] 첫 번째 턴 종료 시, [BulletPropellant]을 장전하고 다음 턴에 패턴이 변경됨\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501905].desc
   EN: At the end of Turn 1, reload [BulletPropellant] and gain a new pattern next turn\n- If this unit is Staggered, recover from Stagger
   PL: Na koniec pierwszej tury przeładowuje [BulletPropellant] i zmienia wzorzec w następnej turze\n- Jeżeli jest Przełamana, wychodzi z Przełamania

7. [AI · desc] 턴 종료 시점에 체력이 85% 이하가 되었거나 두 번째 턴 종료 시, 다음 턴에 패턴이 변경됨\n- 강력한 공격('쾌도난마')을 사용하며, 3번째 턴마다 반복함. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +10\n- 해당 턴 시작 시, [BattleSense] 25 얻음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501906].desc
   EN: Turn End: At 85% or less HP, or at the end of Turn 2, gain a new pattern next turn\n- Use a powerful attack ("Tanglecleaver"), repeat every 3rd turn. +10 to Min & Max Speed for turns in which this unit uses this Skill\n- At the start of that turn, gain 25 [BattleSense]\n- If this unit is Staggered, recover from Stagger
   PL: Na koniec tury przy HP 85% lub mniej albo na koniec drugiej tury zmienia wzorzec w następnej turze\n- Stosuje potężny atak („Tanglecleaver”), powtarzany co 3. turę; Minimalna i Maksymalna Szybkość +10 w turach, w których stosuje tę Umiejętność\n- Na początku tej tury zyskuje 25 [BattleSense]\n- Jeżeli jest Przełamana, wychodzi z Przełamania

8. [AI · desc] 전투 진행 중 체력이 66% 이하가 되었으면, 다음 턴에 페이즈가 전환되고 패턴이 변경됨\n- 해당 턴 시작 시, [Irritation] 1 얻음\n- 해당 턴 시작 시, [BulletPropellantSpecial] 18 얻고 즉시 장전\n· [BulletPropellantSpecial]을 전부 소모할 경우, 해당 효과가 [BulletPropellant]으로 변경되고 다음 턴에 엄격한 엄지 솔다토 2명을 소환하여 [BulletPropellantSpecial]을 보급받음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501907].desc
   EN: If this unit's HP dropped to 66% or below during combat, enter a new phase next turn and gain a new pattern\n- When that turn starts, gain 1 [Irritation]\n- When that turn starts, gain 18 [BulletPropellantSpecial] and reload immediately\n· If this unit spends all [BulletPropellantSpecial], convert the effect to [BulletPropellant] and summon 2 of "Stern Soldato of the Thumb" units next turn and have them supply this unit with [BulletPropellantSpecial]\n- When Staggered, recover from Stagger
   PL: Jeżeli podczas walki HP spadło do 66% lub mniej, w następnej turze zmienia fazę i wzorzec\n- Na początku tej tury zyskuje 1 [Irritation]\n- Na początku tej tury zyskuje 18 [BulletPropellantSpecial] i natychmiast przeładowuje\n· Jeżeli zużyje wszystkie [BulletPropellantSpecial], zamienia ten efekt w [BulletPropellant] i przywołuje 2 jednostki „Surowego Soldato Kciuka”, które zaopatrują ją w [BulletPropellantSpecial]\n- Jeżeli jest Przełamana, wychodzi z Przełamania

9. [AI · desc] 턴 종료 시점에 체력이 50% 이하가 되었으면, 다음 턴에 패턴이 변경됨\n- 강력한 공격 '쾌도난마'가 '초절맹호살격난참'으로 변경됨. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +15\n- [BattleSense]이 [RestoredBattleSense]으로 변경\n- [Irritation]가 [HugeIrritation]으로 변경\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501908].desc
   EN: Turn End: At 50% or lower HP, gain a new pattern next turn\n- Replace the powerful attack "Tanglecleaver" with "Savage Tigerslayer's Perfected Flurry of Blades"; Min & Max Speed +15 for turns in which this unit uses this Skill\n- Convert [BattleSense] to [RestoredBattleSense]\n- Convert [Irritation] to [HugeIrritation]\n- If this unit is Staggered, recover from Stagger
   PL: Na koniec tury przy HP 50% lub mniej zmienia wzorzec w następnej turze\n- Potężny atak „Tanglecleaver” zmienia się w „Savage Tigerslayer's Perfected Flurry of Blades”; Minimalna i Maksymalna Szybkość +15 w turach, w których stosuje tę Umiejętność\n- [BattleSense] zamienia się w [RestoredBattleSense]\n- [Irritation] zamienia się w [HugeIrritation]\n- Jeżeli jest Przełamana, wychodzi z Przełamania

10. [AI · desc] 사용할 수 있는 반격 스킬이 있는 동안 흐트러짐 상태가 되지 않음.
   źródło: Passives-a1c9116.json :: dataList[id=9102004].desc
   EN: Cannot be Staggered while a usable Counter Skill is in this unit's Skill Slot.
   PL: Nie może zostać Przełamana, dopóki w slocie Umiejętności znajduje się użyteczna Umiejętność Kontr.

11. [AI · desc] 적에게 진동 폭발 시 입히는 흐트러짐 손상 4 당 [DefenseDown] 1 부여 (턴마다 적 1명당 최대 5)
   źródło: Passives.json :: dataList[id=1010501].desc
   EN: Upon triggering [VibrationExplosion] on an enemy, inflict 1 [DefenseDown] for every 4 Stagger Threshold raised (max 5 [DefenseDown] per enemy per turn)
   PL: Przy wywołaniu Wybuchu Wstrząsu na wrogu nakłada 1 [DefenseDown] za każde 4 podniesienia Progu Przełamania (maks. 5 [DefenseDown] na wroga na turę)

12. [AI · desc] 최대 체력이 가장 낮은 아군 1명이 적에게 진동 폭발 시 입히는 흐트러짐 손상 4 당 다음 턴에 [DefenseDown] 1 부여 (턴마다 적 1명당 최대 3)
   źródło: Passives.json :: dataList[id=1010521].desc
   EN: 1 ally that has the lowest max HP: For every 4 Stagger Threshold raised by triggering [VibrationExplosion] on an enemy, inflict 1 [DefenseDown] next turn (max 3 [DefenseDown] per enemy per turn)
   PL: 1 sojusznik z najniższym Maks. HP: za każde 4 podniesienia Progu Przełamania zadane wywołaniem Wybuchu Wstrząsu na wrogu, nakłada w następnej turze 1 [DefenseDown] (maks. 3 [DefenseDown] na wroga na turę)

13. [AI · name] 외형 또한 이전 L사의 E.G.O에 비해, 환상체와 가깝게 추출할 수 있소
   źródło: Passives.json :: dataList[id=1011101].name ; dataList[id=1011111].name
   EN: This is reflected in their appearance, more closely resembling the source Abnormality than E.G.O of the former L Corp. do
   PL: Zewnętrzna postać również może być wyekstrahowana bliżej Anomalii niż w przypadku dawnego E.G.O L Corp.

14. [AI · name] 흉탄
   źródło: Passives.json :: dataList[id=1011301].name
   EN: Fell Bullet
   PL: Złowieszcza Kula

15. [AI · desc] 턴 시작 시,\n- 자신의 [UnlockBuff_Base] 단계에 따라 [IndexPrescriptYi_0]/[IndexPrescriptYi_1]/[IndexPrescriptYi_2]/[IndexPrescriptYi_3] 얻음\n- 무작위 적 1명에게 [IndexPrescriptTargetToEnemy] 부여 (집중 전투면, 부위에 부여)\n- 조작 슬롯의 자신의 기본 공격 스킬에 [IndexPrescriptTargetMarkToEnemy] 부여 (슬롯당 1개, 최대 2개 부여)\n· [UnlockBuffAlly_2] 이상이면, 스킬 3에 우선 부여 (강화된 스킬 우선)\n- 흐트러짐, 행동 불가[TabExplain], 패닉, E.G.O 침식 상태면, 위의 모든 효과와 [IndexPrescript_Base_2nd] 수행 여부가 적용되지 않음
   źródło: Passives.json :: dataList[id=1011502].desc
   EN: Turn Start:\n- Gain [IndexPrescriptYi_0] / [IndexPrescriptYi_1] / [IndexPrescriptYi_2] / [IndexPrescriptYi_3] based on [UnlockBuff_Base] stage on self\n- Inflict [IndexPrescriptTargetToEnemy] to a random enemy (in Focused Encounters, a Part)\n- Apply [IndexPrescriptTargetMarkToEnemy] to Base Attack Skills on this unit's Dashboard (1 per Slot, max 2 Skills)\n· At [UnlockBuffAlly_2]+, the effect above prioritizes Skill 3 (prioritizes empowered Skill)\n- All of the effects above and [IndexPrescript_Base_2nd] execution checks do not trigger when this unit is Staggered, Immobilized[TabExplain], in Panic, or in E.G.O Corrosion[TabExplain]
   PL: Na początku tury:\n- Zyskuje [IndexPrescriptYi_0] / [IndexPrescriptYi_1] / [IndexPrescriptYi_2] / [IndexPrescriptYi_3] w zależności od stopnia [UnlockBuff_Base] na tej jednostce\n- Nakłada [IndexPrescriptTargetToEnemy] na 1 losowego wroga (w walkach skupionych: na część)\n- Nakłada [IndexPrescriptTargetMarkToEnemy] na Umiejętności bazowego ataku na panelu tej jednostki (1 na slot, maks. 2 Umiejętności)\n· Przy [UnlockBuffAlly_2]+ efekt ten priorytetowo obejmuje Umiejętność 3 (priorytetowo ulepszoną Umiejętność)\n- Wszystkie powyższe efekty oraz sprawdzanie wykonania [IndexPrescript_Base_2nd] nie działają, gdy ta jednostka jest Przełamana, Unieruchomiona[TabExplain], w Panice lub w Korozji E.G.O[TabExplain]

16. [AI · desc] 스테이지에 첫 등장 시, [BurningWoundYisangMask] 얻음\n- 이 효과를 보유 중일 때 이번 전투에서 처음으로 흐트러지면,\n턴 종료 시 흐트러짐을 해제(강제 흐트러짐 제외)하고\n[BurningWoundYisangMask]이 [BurningWoundYisang]로 변경됨\n\n검지 대행자 - <noparse>개화</noparse> E.G.O::대행 돈키호테가 자신과 함께 전장에 있으면, 돈키호테에게 [SatisfyingEsteemNeeds] 부여
   źródło: Passives.json :: dataList[id=1011504].desc
   EN: Upon entering the Encounter for the first time, gain [BurningWoundYisangMask]\n- Turn End: If this unit was Staggered for the first time in this Encounter while under this effect, recover from Stagger (excluding forced Stagger) and convert [BurningWoundYisangMask] to [BurningWoundYisang]\n\nApply [SatisfyingEsteemNeeds] to The Index Proxy - Effloresced E.G.O::Procuration Don Quixote when both units are on the field
   PL: Przy pierwszym pojawieniu się na etapie zyskuje [BurningWoundYisangMask]\n- Jeżeli podczas posiadania tego efektu jednostka zostanie Przełamana po raz pierwszy w tej walce, na koniec tury dochodzi do siebie z Przełamania (z wyłączeniem wymuszonego Przełamania), a [BurningWoundYisangMask] zamienia się w [BurningWoundYisang]\n\nNakłada [SatisfyingEsteemNeeds] na Pełnomocnika Wskaziciela - Rozkwitłe E.G.O::Pełnomocnictwo Don Quixote, gdy oba te elementy są na polu walki

17. [AI · name] 검지 아비
   źródło: Passives.json :: dataList[id=1011504].name
   EN: The Index Nursefather
   PL: Ojciec Wskaziciela

18. [AI · desc] 이번 턴에 아군이 적에게 처음으로 사용한 참격, 관통, 타격 기본 공격 스킬의 피해량이 각각 +5%\n- 효과가 적용된 스킬이 검지 소속 인격의 스킬이면, 대신 +10%\n- 공격 시작 전 기준으로 적용됨
   źródło: Passives.json :: dataList[id=1011521].desc
   EN: Deal +5% damage with Slash, Pierce, and Blunt Base Attack Skills that are used for the first time by any ally each turn (once per type across all allies)\n- The Index Identities deal +10% damage instead\n- This effect's application is determined Before Attack
   PL: Umiejętności bazowe Cięcia, Kłucia i Obuchu użyte po raz pierwszy w tej turze przez dowolnego sojusznika zadają po +5% obrażeń (raz na typ wśród wszystkich sojuszników)\n- Tożsamości frakcji Wskaziciela zadają zamiast tego +10% obrażeń\n- Efekt jest rozliczany przed rozpoczęciem ataku

19. [AI · desc] 상시 적용: [BulletJoesu] 6개 보유\n\n턴 종료 시 [BulletJoesu]가 6개 미만이면, [MoreJoesu]\n\n[BulletJoesu]를 소모하는 코인 시작 시 [BulletJoesu]가 부족하면, 자신의 최대 체력의 (부족한 수치 x 3)%만큼 체력 피해(보호막 피해 포함)를 받고, 부족한 수치만큼 [BulletJoesu] 얻음\n- 이 효과로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음\n\n전투 중 누적으로 자신의 [ChargeNoirAlly] 횟수를 10 소모할 때마다 [ChargeNoirAlly] 위력 1 얻음
   źródło: Passives.json :: dataList[id=1011702].desc
   EN: Always Active: Begin Encounters with 6 [BulletJoesu]\n\nTurn End: At fewer than 6 [BulletJoesu], [MoreJoesu]\n\nAt Coin Start of a Coin that spends [BulletJoesu], if this unit does not have enough [BulletJoesu], take (missing [BulletJoesu] x 3)% HP damage (including Shield damage) and gain necessary amount of [BulletJoesu] for the Coin\n- This damage does not Stagger or reduce this unit's HP below 1\n\nGain 1 [ChargeNoirAlly] Potency every time this unit consumes 10 cumulative [ChargeNoirAlly] Count in this Encounter
   PL: Zawsze aktywne: Rozpoczyna spotkania z 6 [BulletJoesu]\n\nNa koniec tury przy mniej niż 6 [BulletJoesu] wykonuje [MoreJoesu]\n\nNa początku monety zużywającej [BulletJoesu], jeżeli brakuje [BulletJoesu], otrzymuje (brakująca wartość × 3)% obrażeń HP (wliczając obrażenia Tarczy) i zyskuje brakującą ilość [BulletJoesu]\n- Ten efekt nie powoduje Przełamania ani nie obniża HP poniżej 1\n\nZyskuje 1 Mocy [ChargeNoirAlly] za każde skumulowane zużycie 10 Licznika [ChargeNoirAlly] w tym spotkaniu

20. [AI · desc] [Combustion] 피해로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음.
   źródło: Passives.json :: dataList[id=1021101].desc
   EN: Cannot be Staggered or fall below 1 HP due to [Combustion] damage
   PL: Nie może zostać Przełamana ani spaść poniżej 1 HP od obrażeń [Combustion].

21. [AI · desc] 턴 시작 시\n- 자신의 [BlessingOfIndexPrescriptAlly] 수치에 따라 [IndexPrescriptFaust_0] / [IndexPrescriptFaust_1] / [IndexPrescriptFaust_2] /[IndexPrescriptFaust_3] 얻음\n- 무작위 적 1명에게 [IndexPrescriptTargetToEnemy] 부여 (집중 전투면, 부위에 부여)\n- 조작 슬롯의 자신의 기본 공격 스킬에 [IndexPrescriptTargetMarkToEnemy] 부여 (슬롯당 1개, 최대 2개 부여)\n· [BlessingOfIndexPrescriptAlly]가 6 이상이면, 스킬 3에 우선 부여\n- 흐트러짐, 행동 불가[TabExplain], 패닉, E.G.O 침식 상태면, 위의 모든 효과와 [IndexPrescript_Base] 수행 여부가 적용되지 않음
   źródło: Passives.json :: dataList[id=1021402].desc
   EN: Turn Start:\n- Gain [IndexPrescriptFaust_0] / [IndexPrescriptFaust_1] / [IndexPrescriptFaust_2] / [IndexPrescriptFaust_3] based on [BlessingOfIndexPrescriptAlly] on self\n- Inflict [IndexPrescriptTargetToEnemy] to a random enemy (in Focused Encounters, the Part)\n- Apply [IndexPrescriptTargetMarkToEnemy] to Base Attack Skills on this unit's Dashboard (1 per Slot, max 2 Skills)\n· At 6+ [BlessingOfIndexPrescriptAlly], the effect above prioritizes Skill 3\n- All of the effects above and [IndexPrescript_Base] execution checks do not trigger when this unit is Staggered, Immobilized[TabExplain], in Panic, or in E.G.O Corrosion[TabExplain]
   PL: Na początku tury\n- Zyskuje [IndexPrescriptFaust_0] / [IndexPrescriptFaust_1] / [IndexPrescriptFaust_2] / [IndexPrescriptFaust_3] zależnie od własnej wartości [BlessingOfIndexPrescriptAlly]\n- Nakłada [IndexPrescriptTargetToEnemy] na 1 losowego wroga (w walce skupionej: na część ciała)\n- Nakłada [IndexPrescriptTargetMarkToEnemy] na własne podstawowe Umiejętności ataku w Panelu Sterowania (1 na slot, maks. 2 Umiejętności)\n· Przy 6+ [BlessingOfIndexPrescriptAlly] efekt nakłada najpierw na Umiejętność 3\n- Jeżeli ta jednostka jest Przełamana, Niezdolna do działania[TabExplain], w Panice lub w Korozji E.G.O[TabExplain], żaden z powyższych efektów ani warunek wykonania [IndexPrescript_Base] nie działa

22. [AI · desc] 편성 순서가 가장 빠른 인격에게 효과 적용\n- 검지 소속 인격이 있으면, 해당 인격에게 우선 적용\n\n전투 시작 시 자신의 조작 슬롯 중 가장 왼쪽 스킬로 지정한 적 슬롯을 다른 아군이 같이 지정했으면, 해당 스킬의 피해량이 자신을 제외하고 해당 슬롯을 타겟한 인원 수 1명당 5% 증가\n(최대 15%, 자신과 아군 모두 기본 공격 스킬로 메인 타겟할 때 적용)
   źródło: Passives.json :: dataList[id=1021421].desc
   EN: Effects apply to the Identity with the earliest Deployment order\n- Prioritizes The Index-faction Identities\n\nCombat Start: If this unit's leftmost Skill on the Dashboard and other allies target the same enemy Slot, said Skill deals +5% damage for every ally targeting the same Slot excluding this unit (max 15%, applies when this unit and allies both use Base Attack Skills to main-target enemy Slot)
   PL: Efekt stosuje do Tożsamości pierwszej w kolejności przydziału\n- Najpierw Tożsamości frakcji Wskaziciela\n\nNa początku walki, jeżeli inni sojusznicy namierzyli ten sam slot wroga, co skrajnie lewa Umiejętność tej jednostki w Panelu Sterowania, ta Umiejętność zadaje +5% obrażeń za każdego 1 sojusznika namierzającego ten slot, nie licząc tej jednostki\n(maks. 15%; działa, gdy ta jednostka i sojusznicy namierzają główny cel podstawową Umiejętnością ataku)

23. [AI · desc] 스테이지에 첫 등장 시 [IronMaidenPersonality] 얻음\n\n턴 종료 시 자신에게 [FasciaPersonality]가 있으면, [IronMaidenPersonality]이 소멸하고, [SilverOpportunity] 얻음 (전투당 1회)\n- 흐트러짐 상태면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1021503].desc
   EN: Upon entering the Encounter for the first time, gain [IronMaidenPersonality]\n\nTurn End: If this unit has [FasciaPersonality], this unit loses [IronMaidenPersonality] and gains [SilverOpportunity] (once per Encounter)\n- When Staggered, recover from Stagger (excluding forced Staggers)
   PL: Przy pierwszym pojawieniu się na polu zyskuje [IronMaidenPersonality]\n\nNa koniec tury: jeżeli ta jednostka ma [FasciaPersonality], traci [IronMaidenPersonality] i zyskuje [SilverOpportunity] (1 raz na spotkanie)\n- Jeżeli jest Przełamana, dochodzi do siebie z Przełamania (nie licząc wymuszonego Przełamania)

24. [AI · desc] 자신 이외의 새벽 사무소[TabExplain] 소속 인격이 다음 조건 만족 시,\n새벽 사무소[TabExplain] 해결사 파우스트가 ‘연계’ 사용 (인격별 턴당 1회)\n- 기본 스킬 공격 종료 시 적중한 적이 흐트러졌을 때, 대상에게 사용\n(해당 스킬 공격 시작 전 이미 흐트러짐 상태였으면 발동하지 않음)\n- 새벽 사무소[TabExplain] 대표 그레고르의 ‘새벽을 가르는 검’, ‘새벽녘’ 또는\n새벽 사무소[TabExplain] 해결사 싱클레어의 ‘낙인’, ‘타오르는 일격’ 공격 종료 시, 적중한 적에게 사용 (흐트러진 대상 우선)\n\n새벽 사무소[TabExplain] 해결사 싱클레어가 전장에 있으면,\n새벽 사무소[TabExplain] 해결사 파우스트가 사용하는 기본 스킬의 재사용 코인 적중 시\n대상 적의 [Combustion] 위력만큼 분노 피해를 추가로 입힘 (최대 10, 턴당 최대 20)\n- [Combustion]이 발동한 것으로 취급
   źródło: Passives.json :: dataList[id=1021601].desc
   EN: When other Dawn Office[TabExplain] Identities meet the following conditions, Dawn Office[TabExplain] Fixer Faust uses the "Seconded Offensive" Skill against the targeted enemy (once per turn per Identity)\n- At Base Skill Attack End: If the enemy that was hit is Staggered, use "Seconded Offensive" against said enemy\n(Does not activate if the said enemy was already Staggered Before Attack of the said Skill)\n- At Attack End of the following Skills, use "Seconded Offensive" on the enemy they hit (prioritizes Staggered targets):\n  · Dawn Office[TabExplain] Rep Gregor's "Dawnsplitter" and "Crack of Dawn"\n  · Dawn Office[TabExplain] Fixer Sinclair's "Stigmatize" and "Blazing[TabExplain] Strike"\n\nIf Dawn Office[TabExplain] Fixer Sinclair is on the field: On Hit using Reused Coins of Dawn Office[TabExplain] Fixer Faust's Base Skills, deal additional Wrath damage equal to [Combustion] on targeted enemy (max 10; max 20 per turn)\n- Counts as activating [Combustion]
   PL: Jeżeli inne Tożsamości Biura Świtu[TabExplain] spełnią poniższe warunki, Fikserka Biura Świtu[TabExplain] Faust używa Umiejętności „Łączenie” na namierzonym wrogu (1 raz na turę na Tożsamość)\n- Na koniec ataku podstawowej Umiejętności: jeżeli trafiony wróg został Przełamany, używa „Łączenia” na tym wrogu\n(Nie uruchamia się, jeżeli wróg był już Przełamany przed atakiem tej Umiejętności)\n- Na koniec ataku Umiejętności „Ostrze Rozcinające Świt” i „Biały Świt” Szefa Biura Świtu[TabExplain] Gregora albo Umiejętności „Napiętnowanie” i „Płonące Uderzenie” Fiksera Biura Świtu[TabExplain] Sinclaira używa „Łączenia” na trafionym wrogu (najpierw Przełamani)\n\nJeżeli na polu jest Fikser Biura Świtu[TabExplain] Sinclair, gdy ponownie użyte monety podstawowych Umiejętności Fikserki Biura Świtu[TabExplain] Faust trafią, zadaje dodatkowe obrażenia Gniewu równe Mocy [Combustion] namierzonego wroga (maks. 10, maks. 20 na turę)\n- Liczy się jako uruchomienie [Combustion]

25. [AI · desc] 스테이지 첫 등장 시 [StigmaWorkshopCelloCaseOne] 0 얻음\n\n[Combustion] 피해로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음\n[Combustion] 효과로 받는 피해량 -50% (소수점 버림)\n- 체력이 50% 미만이면 효과가 강화되어, [Combustion] 효과로 받는 피해량 -75% (소수점 버림)
   źródło: Passives.json :: dataList[id=1021602].desc
   EN: Upon entering the Encounter for the first time, gain 0 [StigmaWorkshopCelloCaseOne]\n\nCannot be Staggered or fall below 1 HP due to [Combustion] damage\nTake -50% damage from [Combustion] effects (rounded down)\n- At less than 50% HP, take -75% damage from [Combustion] effects instead (rounded down)
   PL: Przy pierwszym pojawieniu się na polu zyskuje 0 [StigmaWorkshopCelloCaseOne]\n\nNie może zostać Przełamana ani spaść poniżej 1 HP od obrażeń [Combustion]\nOtrzymuje -50% obrażeń od efektów [Combustion] (zaokrąglone w dół)\n- Przy HP poniżej 50% efekt się wzmacnia: otrzymuje -75% obrażeń od efektów [Combustion] (zaokrąglone w dół)

26. [AI · desc] <style="highlight">자신에게 [Firstlight]이 있을 때 전투 시작 시 (수치 x 3)만큼 [StigmaWorkshopCelloCaseOne] 얻음</style>\n\n자신 이외의 새벽 사무소[TabExplain] 소속 인격이 다음 조건 만족 시,\n새벽 사무소[TabExplain] 해결사 파우스트가 ‘연계’ 사용 (인격별 턴당 1회)\n- 기본 스킬 공격 종료 시 적중한 적이 흐트러졌을 때, 대상에게 사용\n(해당 스킬 공격 시작 전 이미 흐트러짐 상태였으면 발동하지 않음)\n- 새벽 사무소[TabExplain] 대표 그레고르의 ‘새벽을 가르는 검’, ‘새벽녘’ 또는\n새벽 사무소[TabExplain] 해결사 싱클레어의 ‘낙인’, ‘타오르는 일격’ 공격 종료 시, 적중한 적에게 사용 (흐트러진 대상 우선)\n\n새벽 사무소[TabExplain] 해결사 싱클레어가 전장에 있으면,\n새벽 사무소[TabExplain] 해결사 파우스트가 사용하는 기본 스킬의 재사용 코인 적중 시\n대상 적의 [Combustion] 위력만큼 분노 피해를 추가로 입힘 (최대 10, 턴당 최대 20)\n- [Combustion]이 발동한 것으로 취급
   źródło: Passives.json :: dataList[id=1021611].desc
   EN: <style="highlight">Combat Start: When this unit has [Firstlight], gain (Stack x 3) [StigmaWorkshopCelloCaseOne]</style>\n\nWhen other Dawn Office[TabExplain] Identities meet the following conditions, Dawn Office[TabExplain] Fixer Faust uses the "Seconded Offensive" Skill against the targeted enemy (once per turn per Identity)\n- At Base Skill Attack End: If the enemy that was hit is Staggered, use "Seconded Offensive" against said enemy\n(Does not activate if the said enemy was already Staggered Before Attack of the said Skill)\n- At Attack End of the following Skills, use "Seconded Offensive" on the enemy they hit (prioritizes Staggered targets):\n  · Dawn Office[TabExplain] Rep Gregor's "Dawnsplitter" and "Crack of Dawn"\n  · Dawn Office[TabExplain] Fixer Sinclair's "Stigmatize" and "Blazing[TabExplain] Strike"\n\nIf Dawn Office[TabExplain] Fixer Sinclair is on the field: On Hit using Reused Coins of Dawn Office[TabExplain] Fixer Faust's Base Skills, deal additional Wrath damage equal to [Combustion] on the targeted enemy (max 10; max 20 per turn)\n- Counts as activating [Combustion]
   PL: <style="highlight">Na początku walki, gdy ta jednostka ma [Firstlight], zyskuje (stos x 3) [StigmaWorkshopCelloCaseOne]</style>\n\nJeżeli inne Tożsamości Biura Świtu[TabExplain] spełnią poniższe warunki, Fikserka Biura Świtu[TabExplain] Faust używa Umiejętności „Łączenie” na namierzonym wrogu (1 raz na turę na Tożsamość)\n- Na koniec ataku podstawowej Umiejętności: jeżeli trafiony wróg został Przełamany, używa „Łączenia” na tym wrogu\n(Nie uruchamia się, jeżeli wróg był już Przełamany przed atakiem tej Umiejętności)\n- Na koniec ataku Umiejętności „Ostrze Rozcinające Świt” i „Biały Świt” Szefa Biura Świtu[TabExplain] Gregora albo Umiejętności „Napiętnowanie” i „Płonące Uderzenie” Fiksera Biura Świtu[TabExplain] Sinclaira używa „Łączenia” na trafionym wrogu (najpierw Przełamani)\n\nJeżeli na polu jest Fikser Biura Świtu[TabExplain] Sinclair, gdy ponownie użyte monety podstawowych Umiejętności Fikserki Biura Świtu[TabExplain] Faust trafią, zadaje dodatkowe obrażenia Gniewu równe Mocy [Combustion] namierzonego wroga (maks. 10, maks. 20 na turę)\n- Liczy się jako uruchomienie [Combustion]

27. [AI · name] 응원
   źródło: Passives.json :: dataList[id=1030121].name
   EN: Support
   PL: Kibicowanie

28. [AI · desc] 전투 시작 시 이번 턴에 충전 횟수 (우울 공명 수/3)만큼 증가
   źródło: Passives.json :: dataList[id=1030201].desc
   EN: At the start of the combat phase, gain Charge Count by (Gloom Reson. / 3).
   PL: Na początku walki zwiększa w tej turze Licznik Ładowania o (Rezonans Przygnębienia / 3)

29. [AI · name] 원한 문신
   źródło: Passives.json :: dataList[id=1030601].name ; dataList[id=1030611].name
   EN: Vengeance Tattoo
   PL: Tatuaż urazy

30. [AI · desc] 자신의 스킬 슬롯에 [Aggro]가 있을 때 합 위력 +1\n명령 페이즈에서 자신을 공격 스킬의 타겟으로 삼은 적에게 공격을 적중할 때마다 체력 4 회복 (환상체인 경우 부위로 판정)
   źródło: Passives.json :: dataList[id=1030701].desc
   EN: If this unit's Skill Slot has [Aggro], Clash Power +1\nHeal 4 HP every time this unit hits enemies that targeted this unit with an Attack Skill in the Chaining Phase (For Abnormalities, the Parts that targeted this unit with an Attack Skill)
   PL: Gdy slot Umiejętności tej jednostki ma [Aggro], Moc Starcia +1\nOdzyskuje 4 HP za każde trafienie wroga, który w fazie rozkazów namierzył tę jednostkę Umiejętnością ataku (w przypadku Anomalii: liczy się części ciała)

31. [AI · desc] 자신의 스킬 슬롯에 [Aggro]가 있을 때 합 위력 +1\n명령 페이즈에서 자신을 공격 스킬의 타겟으로 삼은 적에게 공격을 적중할 때마다 체력 6 회복 (환상체인 경우 부위로 판정)
   źródło: Passives.json :: dataList[id=1030711].desc
   EN: If this unit's Skill Slot has [Aggro], Clash Power +1\nHeal 6 HP every time this unit hits enemies that targeted this unit with an Attack Skill in the Chaining Phase (For Abnormalities, each Part is calculated separately)
   PL: Gdy slot Umiejętności tej jednostki ma [Aggro], Moc Starcia +1\nOdzyskuje 6 HP za każde trafienie wroga, który w fazie rozkazów namierzył tę jednostkę Umiejętnością ataku (w przypadku Anomalii: liczy się części ciała)

32. [AI · desc] 턴 종료 시 체력이 10% ~ 20% 사이로 남았을 때, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제 (전투 당 1회)\n\n[TimeRentalTwoPersonality]가 해제될 경우, 다음 턴에 보유 중인 스킬 슬롯 중 하나의 [Aggro] 8 증가
   źródło: Passives.json :: dataList[id=1030901].desc
   EN: Turn End: If this unit's HP is between 10% ~ 20%, instantly heal 80% of this unit's max HP, and recover from Stagger. (once per Encounter)\n\nWhen this unit loses [TimeRentalTwoPersonality], gain +8 [Aggro] to one of this unit's Skill Slots next turn
   PL: Na koniec tury, jeżeli HP wynosi od 10% do 20%, natychmiast odzyskuje 80% Maks. HP i dochodzi do siebie z Przełamania. (1 raz na spotkanie)\n\nGdy ta jednostka traci [TimeRentalTwoPersonality], w następnej turze [Aggro] jednego z jej slotów Umiejętności rośnie o 8

33. [AI · desc] 턴 시작 시\n- 자신의 [UnlockBuff_Base] 단계에 따라 [IndexPrescriptDon_0] / [IndexPrescriptDon_1] / [IndexPrescriptDon_2] / [IndexPrescriptDon_3] 얻음\n- 무작위 적 1명에게 [IndexPrescriptTargetToEnemy] 부여 (집중 전투면, 부위에 부여)\n- 조작 슬롯의 자신의 기본 공격 스킬에 [IndexPrescriptTargetMarkToEnemy] 부여 (슬롯당 1개, 최대 2개 부여)\n· [UnlockBuffAlly_2] 이상이면, 스킬 3에 우선 부여\n- 흐트러짐, 행동 불가[TabExplain], 패닉, E.G.O 침식 상태면, 위의 모든 효과와 [IndexPrescript_Base_2nd] 수행 여부가 적용되지 않음\n\n턴 시작 시 [UnlockBuffAlly_3]이면, [Blandishment_Shin] 얻음
   źródło: Passives.json :: dataList[id=1031402].desc
   EN: Turn Start:\n- Gain [IndexPrescriptDon_0] / [IndexPrescriptDon_1] / [IndexPrescriptDon_2] / [IndexPrescriptDon_3] based on [UnlockBuff_Base] stage on self\n- Inflict [IndexPrescriptTargetToEnemy] to a random enemy (in Focused Encounters, the Part)\n- Apply [IndexPrescriptTargetMarkToEnemy] to Base Attack Skills on this unit's Dashboard (1 per Slot, max 2 Skills)\n· At [UnlockBuffAlly_2]+, the effect above prioritizes Skill 3\n- All of the effects above and [IndexPrescript_Base_2nd] execution checks do not trigger when this unit is Staggered, Immobilized[TabExplain], in Panic, or in E.G.O Corrosion[TabExplain]\n\nIf this unit has [UnlockBuffAlly_3] at Turn Start, gain [Blandishment_Shin]
   PL: Na początku tury\n- Zyskuje [IndexPrescriptDon_0] / [IndexPrescriptDon_1] / [IndexPrescriptDon_2] / [IndexPrescriptDon_3] zależnie od poziomu [UnlockBuff_Base]\n- Nakłada [IndexPrescriptTargetToEnemy] na 1 losowego wroga (w walce skupionej: na część ciała)\n- Nakłada [IndexPrescriptTargetMarkToEnemy] na własne podstawowe Umiejętności ataku w Panelu Sterowania (1 na slot, maks. 2 Umiejętności)\n· Przy [UnlockBuffAlly_2]+ efekt nakłada najpierw na Umiejętność 3\n- Jeżeli ta jednostka jest Przełamana, Niezdolna do działania[TabExplain], w Panice lub w Korozji E.G.O[TabExplain], żaden z powyższych efektów ani warunek wykonania [IndexPrescript_Base_2nd] nie działa\n\nNa początku tury przy [UnlockBuffAlly_3] zyskuje [Blandishment_Shin]

34. [AI · desc] 턴 종료 시 [BlessingOfIndexPrescriptAlly]가 3/6/9이면, [UnlockBuffAlly_1]/[UnlockBuffAlly_2]/[UnlockBuffAlly_3] 얻음\n\n[UnlockBuffAlly_1]을 얻으면, 정신력을 15 소모하여 <noparse>개화</noparse> E.G.O::대행 상태가 됨\n- 정신력 소모 전 정신력이 25까지 증가하고 (증가한 정신력/5)만큼 [KarmaOfIndexAlly] 얻음 (소수점 올림)\n- 이후 턴 시작 시 [UnlockBuff_Base]이 있고, 정신력이 25 이상이면,\n정신력을 15 소모하여 해당 상태가 됨\n\n<noparse>개화</noparse> E.G.O::대행 상태가 될 때,\n- 해당 턴의 흐트러짐 해제\n(해제할 수 없는 흐트러짐이면 해당 상태가 될 수 없음)\n- 해당 상태일 때, [Blandishment] 얻음\n\n턴 시작 시 정신력이 0 이하면, 해당 상태 해제
   źródło: Passives.json :: dataList[id=1031404].desc
   EN: Turn End: At 3/6/9 [BlessingOfIndexPrescriptAlly], gain [UnlockBuffAlly_1]/[UnlockBuffAlly_2]/[UnlockBuffAlly_3].\n\nIf this unit gained [UnlockBuffAlly_1], consume 15 SP to enter <noparse>Effloresced</noparse> E.G.O::Procuration state:\n- Before consuming SP to enter this state, heal SP to 25 and gain [KarmaOfIndexAlly] equal to (SP healed / 5) (rounded up)\n- At Turn Start after the above checks, if this unit has [UnlockBuff_Base] and is at 25+ SP, consume 15 SP to enter this state\n\n- If this unit gets Staggered when entering <noparse>Effloresced</noparse> E.G.O::Procuration state, recover from Stagger (if this unit's Stagger cannot be naturally recovered from, does not enter <noparse>Effloresced</noparse> E.G.O::Procuration state)\n- Gain [Blandishment] while in <noparse>Effloresced</noparse> EGO::Procuration state\n\nTurn Start: At 0 or less SP, this unit exits <noparse>Effloresced</noparse> E.G.O::Procuration state
   PL: Na koniec tury przy 3/6/9 [BlessingOfIndexPrescriptAlly] zyskuje [UnlockBuffAlly_1]/[UnlockBuffAlly_2]/[UnlockBuffAlly_3].\n\nGdy ta jednostka zyska [UnlockBuffAlly_1], zużywa 15 Poczytalności, by wejść w stan <noparse>Rozkwita</noparse> E.G.O::Pełnomocnictwo:\n- Przed zużyciem Poczytalności odzyskuje ją do 25 i zyskuje [KarmaOfIndexAlly] równy (odzyskane Poczytalności / 5) (zaokrąglone w górę)\n- Na początku następnej tury, jeżeli ta jednostka ma [UnlockBuff_Base] i ma 25+ Poczytalności, zużywa 15 Poczytalności, by wejść w ten stan\n\nWchodząc w stan <noparse>Rozkwita</noparse> E.G.O::Pełnomocnictwo:\n- Dochodzi do siebie z Przełamania w tej turze\n(jeżeli Przełamania nie da się naturalnie usunąć, ta jednostka nie wchodzi w stan <noparse>Rozkwita</noparse> E.G.O::Pełnomocnictwo)\n- W tym stanie zyskuje [Blandishment]\n\nNa początku tury przy Poczytalności 0 lub niższej ta jednostka wychodzi ze stanu <noparse>Rozkwita</noparse> E.G.O::Pełnomocnictwo

35. [AI · desc] 전투 시작 시, 정신력이 가장 낮은 아군 1명의 정신력 15 회복\n- 더하기 코인을 사용하는 인격에게 우선으로 적용\n- 대상이 검지 소속이면 효과가 강화되어 추가로 [AttackDmgUp] 1 부여\n- 침식, 패닉 등 정신력을 회복할 수 없는 대상에게는 적용되지 않음
   źródło: Passives.json :: dataList[id=1031421].desc
   EN: Combat Start: Heal 15 SP for the ally that has the lowest SP\n- This effect prioritizes Plus Coin Identities\n- If the affected unit is in The Index faction, they gain 1 [AttackDmgUp] as well\n- This effect does not apply to units under effects that prevent SP recovery such as E.G.O Corrosion[TabExplain], Panic, etc.
   PL: Na początku walki odzyskuje 15 Poczytalności sojusznika z najniższą Poczytalnością\n- Efekt najpierw dotyczy Tożsamości używających monet Plus\n- Jeżeli taką jednostką jest członek frakcji Wskaziciela, efekt się wzmacnia: dodatkowo nakłada 1 [AttackDmgUp]\n- Nie działa na jednostki, które nie mogą odzyskać Poczytalności (np. Korozja E.G.O[TabExplain], Panika)

36. [AI · name] 등떠밀기
   źródło: Passives.json :: dataList[id=1040121].name
   EN: Hustle
   PL: Popychanie

37. [AI · name] 흑운도
   źródło: Passives.json :: dataList[id=1040301].name
   EN: Kokuuntō
   PL: Kokuuntō

38. [AI · desc] 자신을 제외한 아군의 공격으로 흐트러짐 상태가 된 적을 스킬 1로 공격함. (턴 당 1회)\n여러 적이 흐트러졌을 경우 체력이 가장 낮은 적(환상체일 때, 본체 우선 이후 부위)을 공격함.\n이 효과로 스킬 1을 사용할 때 코인 효과로 자신이 얻는 [Vibration] 횟수가 1 증가하고, 해당 스킬의 마지막 코인 적중시 [VibrationExplosion]
   źródło: Passives.json :: dataList[id=1040901].desc
   EN: - When another ally Staggers an enemy with an attack: follow up with a Skill 1 against the Staggered enemy. (once per Turn)\n- If multiple enemies are Staggered at once, target the enemy with the least HP(for Abnormalities, target the Abnormality with the least HP; then, target the Part with the least HP).\n- When using Skill 1 with this effect, this unit gains +1 more [Vibration] Count from its Coin effects, and triggers a [VibrationExplosion] with the last Coin On Hit
   PL: - Gdy inny sojusznik Przełamie wroga atakiem, używa Umiejętności 1 na Przełamanym wrogu. (1 raz na turę)\n- Jeżeli Przełamano kilku wrogów naraz, namierza wroga z najmniejszym HP (w przypadku Anomalii: najpierw trzon o najmniejszym HP, potem część ciała).\n- Używając Umiejętności 1 z tym efektem, ta jednostka zyskuje o 1 więcej Licznika [Vibration] z efektów monet, a ostatnia moneta przy trafieniu wywołuje [VibrationExplosion]

39. [AI · desc] 흐트러짐 상태가 되면, [Protection] 4를 얻고 다음 턴에 [ContemptPersonality] 획득 (전투 당 1회)\n\n사망 시, [GazeRyoshu] 또는 [ContemptRyoshu]이 많은 순으로 적 3명에게 아래 효과 적용 (집중 전투일 경우, 부위로 판정)\n- 다음 턴에 [Binding] 2 부여\n- [Laceration] 2 부여, [Laceration] 횟수 1 증가\n- [Vibration] 2 부여, [Vibration] 횟수 1 증가
   źródło: Passives.json :: dataList[id=1041202].desc
   EN: When Staggered, gain 4 [Protection] and gain [ContemptPersonality] next turn (once per Encounter)\n\nOn death, apply the following effects against 3 enemies that have the most [GazeRyoshu] or [ContemptRyoshu] (in descending order; in Focused Encounters, Parts)\n- Inflict 2 [Binding] next turn\n- Inflict 2 [Laceration] and +1 [Laceration] Count\n- Inflict 2 [Vibration] and +1 [Vibration] Count
   PL: Po Przełamaniu zyskuje 4 [Protection] i zyskuje [ContemptPersonality] w następnej turze (1 raz na spotkanie)\n\nPo śmierci stosuje na 3 wrogach z największą liczbą [GazeRyoshu] lub [ContemptRyoshu] (w walce skupionej: częściach ciała) poniższe efekty:\n- Nakłada w następnej turze 2 [Binding]\n- Nakłada 2 [Laceration] i zwiększa Licznik [Laceration] o 1\n- Nakłada 2 [Vibration] i zwiększa Licznik [Vibration] o 1

40. [AI · desc] 상시 적용 : [BulletGodok] 6개 보유\n\n[BulletGodok]이 1 이상일 때, 자신 또는 아군의 공격 종료시 적의 정신력이\n-40미만이거나 흐트러짐 상태면 '탕. 탕.'으로 일방공격 (턴당 1회)\n\n자신의 공격 종료시 [BulletGodok]이 0이면, 대상을 '멈추지 않는 이야기'로 일방공격하고 정신력을 10 소모하여 [FullReload]
   źródło: Passives.json :: dataList[id=1041402].desc
   EN: Always Active: Begin Encounters with 6 [BulletGodok]\n\nAt 1+ [BulletGodok], if the enemy has less than -40 SP or is Staggered at this unit or an ally's Attack End, use 'Bang. Bang.' as an Unopposed Attack (once per turn)\n\nAttack End: At 0 [BulletGodok], use 'Stories that Never Cease' as an Unopposed Attack against the target and consume 10 SP to [FullReload]
   PL: Zawsze aktywne: rozpoczyna spotkania z 6 [BulletGodok]\n\nPrzy 1+ [BulletGodok], jeżeli na koniec ataku tej jednostki lub sojusznika wróg ma Poczytalność poniżej -40 albo jest Przełamany, używa „Kabum. Kabum.” jako ataku nieopartego (1 raz na turę)\n\nNa koniec ataku przy 0 [BulletGodok] używa „Historie, Które Nie Ustają” jako ataku nieopartego na celu i zużywa 10 Poczytalności, aby [FullReload]

41. [AI · desc] 적이 [Sinking] 피해를 받으면 [AlriuneEGOWe] 1 얻음\n적에게 부여되는 [AlriuneEGOThey]만큼 [AlriuneEGOWe] 얻음\n[VibrationExplosion] 발생 시, [AlriuneEGOWe] 2 얻음\n\n자신의 공격 스킬 종료시, 자신의 [AlriuneEGOWe]이 30 이상이면, [AlriuneEGOThey]이 가장 높은 대상에게 '황홀한 종말' 발동\n\n흐트러진 대상에게 가하는 피해량 +(대상의 [AlriuneEGOThey])%\n\n이번 턴에 자신의 체력을 최대 체력의 10% 이상 잃으면, 최대 체력의 3%, 정신력 10 회복 (턴당 1회)
   źródło: Passives.json :: dataList[id=1041411].desc
   EN: Gain 1 [AlriuneEGOWe] if the enemy takes [Sinking] damage\nGain [AlriuneEGOWe] equal to [AlriuneEGOThey] inflicted every time enemies gain [AlriuneEGOThey]\nGain 2 [AlriuneEGOWe] every time Tremor Burst is triggered regardless of the unit\n\nAttack Skill End: At 30+ [AlriuneEGOWe], use 'Magnificent End' against the target that has the highest [AlriuneEGOThey] Stack\n\nDeal +([AlriuneEGOThey] on the target)% damage against Staggered targets\n\nIf this unit lost 10%+ HP this turn, heal 3% HP and 10 SP (once per turn)
   PL: Gdy wróg otrzymuje obrażenia [Sinking], zyskuje 1 [AlriuneEGOWe]\nZyskuje [AlriuneEGOWe] równy nakładanym [AlriuneEGOThey] za każdym razem, gdy wrogowie zyskują [AlriuneEGOThey]\nGdy wywołany zostaje [VibrationExplosion], zyskuje 2 [AlriuneEGOWe]\n\nNa koniec Umiejętności ataku przy 30+ [AlriuneEGOWe] uruchamia „Wspaniałomyślny Koniec” na celu z najwyższym Stosem [AlriuneEGOThey]\n\nZadaje +([AlriuneEGOThey] celu)% obrażeń Przełamanym celom\n\nJeżeli ta jednostka straciła w tej turze 10%+ HP, odzyskuje 3% HP i 10 Poczytalności (1 raz na turę)

42. [AI · desc] 전투에 첫 등장 시, [SojiRyoshuEchoPast] 0, [SojiRyoshuEntangle] 0 얻음.\n\n전투에 첫 등장 시, 편성된 거미집 소속 아군 인격(자신 포함) 3명당 [SojiRyoshuEchoPast]의 최솟값, 최댓값이 1 증가 (최대 3)\n\n거미집 소속 인격이 출전중이면, 자신이 체력 피해를 받을 때 현재 체력 비율이 가장 낮은 거미집 소속 아군 인격에게 받은 체력 피해를 전가함\n\n체력이 0이 되는 피해를 받을 때 해당 턴 동안 체력이 1 미만으로 감소하지 않음 (전투당 1회)\n\n거미집 소속 아군 인격이 사망한 상태면, 아래 효과 적용\n- [SojiRyoshuEchoPast] 1 얻음\n- 사망한 인격에 따라 이번 전투 동안 아래 추가 효과를 얻음\n · 거미집 검지 아비 이상 : 기본 공격 스킬 사용시 마지막 코인이 [SuperCoin]으로 변경됨. 기본 공격 스킬의 [SuperCoin]의 피해량 +10%\n · 검지 대행자 - 개화[TabExplain] E.G.O:: 대행 돈키호테 : 기본 공격 스킬 사용시 [Breath] 2 얻음. 기본 공격 스킬 크리티컬 적중시 [Sinking] 1 부여\n · 거미집 중지 제자 이스마엘 : 방어 레벨 +2, 기본 스킬로 부여하는 [Combustion] 위력 +1\n · 거미집 약지 아비 홍루 : [MelodyBodyArt] 얻음\n · 거미집 약지 제자 파우스트 : 매 턴 시작시 최대 체력의 10%만큼 보호막 얻음\n · 거미집 소지 제자 싱클레어 : 매 턴 시작시 [Breath] 횟수 1, [CriticalDamageUp] 1 얻음\n\n대기 해제 또는 복귀할 인격이 없으면, 사망 상태인 아군 거미집 소속 인격 3명당 거미집의 검 료슈의 슬롯 수 +1 (최대 3회 증가)\n- 이 효과로 인해 해당 전투의 최대 슬롯 수를 초과하여 슬롯이 증가할 수 없음\n- 일부 콘텐츠의 슬롯 증가 제한 효과를 무시하고 발동 가능\n\n이 인격은 [Combustion], [Laceration], [Breath]을 부여하는 인격으로만 취급됨\n\n특정 조건 달성 시 이번 전투 동안 전투 BGM을 변경 (일부 전투 제외)
   źródło: Passives.json :: dataList[id=1041502].desc
   EN: Upon entering the Encounter for the first time, gain 0 [SojiRyoshuEchoPast] and 0 [SojiRyoshuEntangle]\n\nUpon entering the Encounter for the first time, for every 3 The House of Spiders Identities in the Loadout (including this unit), raise [SojiRyoshuEchoPast]'s Min & Max Stack cap by 1 (max 3)\n\nIf any of The House of Spiders allied Identities are on the field, transfer HP damage taken to The House of Spiders Identity that has the lowest current HP percentage\n\nWhen this unit takes damage that brings its HP down to 0, this unit's HP does not drop below 1 for the turn (once per Encounter)\n\nApply the following effects based on The House of Spiders ally death:\n- Gain 1 [SojiRyoshuEchoPast]\n- For this Encounter, gain additional effects based on which of The House of Spiders allied Identity was defeated\n · The House of Spiders: The Index Nursefather Yi Sang: On Base Attack Skill Use, convert the final Coin into [SuperCoin]. Deal +10% damage with Base Attack Skills' [SuperCoin]s\n · The Index Proxy - Effloresced E.G.O::Procuration Don Quixote: On Base Attack Skill Use, gain 2 [Breath]. On Crit using Base Attack Skills, inflict 1 [Sinking]\n · The House of Spiders: The Middle Apprentice Ishmael: Defense Level +2. Inflict +1 more [Combustion] Potency using Base Skills\n · The House of Spiders: The Ring Nursefather Hong Lu: Gain [MelodyBodyArt]\n · The House of Spiders: The Ring Apprentice Faust: Gain Shield equal to 10% HP at every Turn Start\n · The House of Spiders: The Pinky Apprentice Sinclair: Gain +1 [Breath] Count and 1 [CriticalDamageUp] at every Turn Start\n\nIf there are no Identities left to Substitute or Return, Blade of the House of Spiders Ryōshū gains +1 Skill Slot for every 3 The House of Spiders allies that are defeated (max 3 times)\n- This effect cannot increase Skill Slots beyond the maximum Skill Slot cap of this Encounter\n- For certain game contents, this effect can activate regardless of the contents' Skill Slot increase restriction\n\nThis Identity only counts as an "Identity that applies [Combustion], [Laceration], and [Breath]"\n\nWhen conditions are met, change battle music for the rest of the Encounter (excluding certain Encounters)
   PL: Przy pierwszym pojawieniu się na polu zyskuje 0 [SojiRyoshuEchoPast] i 0 [SojiRyoshuEntangle]\n\nPrzy pierwszym pojawieniu się na polu, za każde 3 Tożsamości Domu Pajęczyn w składzie (łącznie z tą jednostką), podnosi minimalny i maksymalny stos [SojiRyoshuEchoPast] o 1 (maks. 3)\n\nJeżeli jakakolwiek sojusznicza Tożsamość Domu Pajęczyn jest na polu, przenosi otrzymane obrażenia HP na sojuszniczą Tożsamość Domu Pajęczyn z najniższym obecnym procentem HP\n\nGdy ta jednostka otrzymuje obrażenia redukujące HP do 0, jej HP nie spada poniżej 1 w tej turze (1 raz na spotkanie)\n\nGdy sojusznicza Tożsamość Domu Pajęczyn ginie, stosuje poniższe efekty:\n- Zyskuje 1 [SojiRyoshuEchoPast]\n- Na czas tego spotkania zyskuje dodatkowe efekty zależnie od tego, która Tożsamość Domu Pajęczyn została pokonana\n · Wyroczni Abi Yi Sang Domu Pajęczyn: przy użyciu podstawowej Umiejętności ataku ostatnia moneta zmienia się w [SuperCoin]. Zadaje +10% obrażeń monetami [SuperCoin] podstawowych Umiejętności ataku\n · Pełnomocnik Wskaziciela - Rozkwita E.G.O::Pełnomocnictwo Don Quixote: przy użyciu podstawowej Umiejętności ataku zyskuje 2 [Breath]. Przy trafieniu krytycznym podstawowymi Umiejętnościami ataku nakłada 1 [Sinking]\n · Środkowego Uczeń Ishmael Domu Pajęczyn: Poziom obrony +2. Nakłada o 1 więcej Mocy [Combustion] podstawowymi Umiejętnościami\n · Ringu Abi Hong Lu Domu Pajęczyn: zyskuje [MelodyBodyArt]\n · Ringu Uczeń Faust Domu Pajęczyn: na początku każdej tury zyskuje Tarczę równą 10% HP\n · Wyroczni Mały Palec Uczeń Sinclair Domu Pajęczyn: na początku każdej tury zyskuje +1 Licznika [Breath] i 1 [CriticalDamageUp]\n\nGdy nie ma już Tożsamości do Wejścia z rezerwy lub Powrotu, Ostrze Domu Pajęczyn Ryōshū zyskuje +1 slot Umiejętności za każde 3 pokonane sojusznicze Tożsamości Domu Pajęczyn (maks. 3 razy)\n- Ten efekt nie może zwiększyć slotów Umiejętności ponad maksymalny limit slotów tego spotkania\n- Dla niektórych treści ten efekt może się uruchomić, ignorując ograniczenie zwiększania slotów Umiejętności tych treści\n\nTa Tożsamość liczy się wyłącznie jako „Tożsamość nakładająca [Combustion], [Laceration] i [Breath]”[TabExplain]\n\nPo spełnieniu warunków zmienia muzykę walki na czas tego spotkania (wyłączając niektóre walki)

43. [AI · desc] 적에게 [VibrationExplosion] 시, [VibrationExplosion]의 흐트러짐 피해량 +15%\n- 자신의 [ChargeNoirAlly] 횟수가 12 이상이면, 대신 [VibrationExplosion] 시 자신의 [ChargeNoirAlly] 횟수 1을 소모하여 [VibrationExplosion]의 흐트러짐 피해량 +30% (대상별로 적용)\n\n자신에게 보호막이 있을 때 적에게 피격 시,\n대상 적에게 [Vibration] 위력 2 부여 (적 별로 턴당 2회)
   źródło: Passives.json :: dataList[id=1041601].desc
   EN: When triggering [VibrationExplosion] on the enemy, increase the Stagger Threshold raise by +15%\n- At 12+ [ChargeNoirAlly] Count, consume 1 [ChargeNoirAlly] Count when triggering [VibrationExplosion] to increase the Stagger Threshold raise by +30% instead (effect applied per target)\n\nWhen hit, if this unit has Shield, inflict 2 [Vibration] Potency on the attacker (2 times per turn per enemy)
   PL: Gdy wywołuje [VibrationExplosion] na wrogu, podniesienie Progu Przełamania +15%\n- Przy 12+ Liczniku [ChargeNoirAlly] zamiast tego zużywa 1 Licznika [ChargeNoirAlly] przy wywołaniu [VibrationExplosion], aby podnieść Próg Przełamania o +30% (efekt stosowany per cel)\n\nGdy zostaje trafiona, jeżeli ma Tarczę, nakłada 2 Mocy [Vibration] na atakującego wroga (2 razy na turę per wróg)

44. [AI · summary] 흐트러짐 피해량 증가
   źródło: Passives.json :: dataList[id=1041601].summary
   EN: Increase Stagger Threshold raise
   PL: Podnosi podniesienie Progu Przełamania

45. [AI · desc] [Charge], 특수 [Charge]을 보유한 아군 중 편성 순서가 가장 빠른 아군 1명이 기본 스킬을 사용하여 [VibrationExplosion]로 입히는 흐트러짐 피해량 +12.5%
   źródło: Passives.json :: dataList[id=1041621].desc
   EN: Among allies that have [Charge] or Unique [Charge], when 1 ally with the earliest Deployment Order triggers [VibrationExplosion] using its Base Skills, increase the Stagger Threshold raise by +12.5%
   PL: Wśród sojuszników z [Charge] lub Specjalnym [Charge] 1 Sojusznik przydzielony najwcześniej zwiększa podniesienie Progu Przełamania przez [VibrationExplosion] wywoływane podstawowymi Umiejętnościami o +12.5%

46. [AI · summary] 진동 폭발 시 흐트러짐 피해량이 증가\n피격 시 진동 위력 부여
   źródło: Passives.json :: dataList[id=1041621].summary
   EN: Increase Stagger Threshold raised by Tremor Burst\nInflict Tremor Potency when hit
   PL: Zwiększa podniesienie Progu Przełamania przez Wybuch Wstrząsu\nPrzy trafieniu nakłada Moc Wstrząsu

47. [AI · desc] 대상의 진동 이 5 이상이면 대상의 합 위력 -1\n흐트러짐 상태가 해제될 때 최대 체력의 5%만큼 체력 회복
   źródło: Passives.json :: dataList[id=1050501].desc
   EN: In a clash, the opponent has -1 Clash Power if they have 5+ Tremor.\nWhen recovering from Stagger, heal 5% of Max HP.
   PL: Przy 5+ [Vibration] celu jego Moc Starcia -1\nGdy wydobywa się z Przełamania, odzyskuje 5% Maks. HP.

48. [AI · name] 천퇴성도 [天退星刀]
   źródło: Passives.json :: dataList[id=1051201].name ; dataList[id=1051211].name
   EN: Tiantui Star's Blade [天退星刀]
   PL: Ostrze Gwiazdy Tiantui

49. [AI · desc] 상시 적용 : [BulletPropellantAlly] 12개 보유\n\n[BulletPropellantAlly], [BulletPropellantSpecialAlly]을 소모하는 코인을 굴릴 때, 해당 특수 탄환이 없는 경우에도 공격을 취소하지 않는 대신 해당 코인의 적중 시 [Combustion] 부여, [Combustion] 횟수 증가 효과가 발동하지 않음\n\n이번 전투에서 처음으로 수비 스킬을 장착하였거나 [BulletPropellantAlly]을 전부 사용, 또는 흐트러졌다면, 해당 턴 종료 시 [BulletPropellantSpecialAlly] 8발을 장전하고 [IrritationAlly] 1 얻음 (전투당 1회)\n- 흐트러짐 상태에서 효과 발동 시, 흐트러짐 상태 해제 (강제 흐트러짐 제외)\n- [BulletPropellantAlly]이 남아있으면 전부 소멸\n- 자신이 소모한 [BulletPropellantAlly]과 [BulletPropellantSpecialAlly]의 합이 8 이상이면, [IrritationAlly]이 [HugeIrritationAlly]으로 변경\n\n[BulletPropellantSpecialAlly]의 마지막 탄환을 소모하는 기본 공격 스킬을 사용할 경우,\n- 공격 시작 전 공격 가중치 +2\n- 다음 턴에 [BeastEyesAlly] 1 얻음
   źródło: Passives.json :: dataList[id=1051202].desc
   EN: Always Active: begin Encounters with 12 [BulletPropellantAlly]\n\nWhen flipping a Coin that consumes [BulletPropellantAlly] or [BulletPropellantSpecialAlly]: while not having those 'Unique Ammo' does not cancel this unit's attacks, the Coin's On Hit "inflict [Combustion]" and "inflict [Combustion] Count" effects do not activate\n\nIf this unit equipped Defense Skills for the first time in this Encounter, or if this unit spent all of his [BulletPropellantAlly], or if this unit is Staggered: at the end of that turn, reload 8 [BulletPropellantSpecialAlly] and gain 1 [IrritationAlly] (once per Encounter)\n- If this effect activates while this unit is Staggered, recover from Stagger (excluding forced Staggers)\n- Remove all [BulletPropellantAlly] if this unit has any leftover [BulletPropellantAlly]\n- At 8+ (sum of [BulletPropellantAlly] and [BulletPropellantSpecialAlly] spent), convert [IrritationAlly] to [HugeIrritationAlly]\n\nWhen this unit uses a Base Attack Skill that spends the final Round of [BulletPropellantSpecialAlly]...\n- Gain Atk Weight +2 before attacking\n- Gain 1 [BeastEyesAlly] next turn
   PL: Zawsze aktywne: rozpoczyna spotkania z 12 [BulletPropellantAlly]\n\nPodczas rzutu monetą zużywającą [BulletPropellantAlly] lub [BulletPropellantSpecialAlly]: w braku tego „specjalnego amunicji” ataki nie zostają anulowane, lecz efekty przy trafieniu tej monety — „nakłada [Combustion]”, „zwiększa Licznik [Combustion]” — nie uruchamiają się\n\nJeżeli ta jednostka wyposażyła Umiejętności obrony po raz pierwszy w tym spotkaniu, zużyła całe [BulletPropellantAlly] albo jest Przełamana: na koniec tej tury przeładowuje 8 [BulletPropellantSpecialAlly] i zyskuje 1 [IrritationAlly] (1 raz na spotkanie)\n- Jeżeli efekt uruchomił się w stanie Przełamania, wydobywa się z Przełamania (z wyłączeniem wymuszonego Przełamania)\n- Jeżeli pozostało jej jakiekolwiek [BulletPropellantAlly], usuwa je wszystkie\n- Przy 8+ (suma zużytego [BulletPropellantAlly] i [BulletPropellantSpecialAlly]) zmienia [IrritationAlly] w [HugeIrritationAlly]\n\nGdy ta jednostka użyje podstawowej Umiejętności ataku zużywającej ostatni pocisk [BulletPropellantSpecialAlly],\n- Waga ataku +2 przed atakiem\n- Zyskuje 1 [BeastEyesAlly] w następnej turze

50. [AI · name] 삽시호 [揷翅虎]
   źródło: Passives.json :: dataList[id=1051202].name
   EN: Chachihu [揷翅虎]
   PL: Chachihu

51. [AI · desc] 턴 시작 시 [BloodArmorMeursault]가 최대인 라만차랜드 소속 인격에게 아래 효과 적용\n· [FocusOnActing] 1 얻음\n· 피해로 인한 흐트러짐 상태일 때, 흐트러짐 해제하고 [BloodArmorMeursault] 전부 소모 (스테이지 및 인격당 1회, 강제 흐트러짐 제외)\n\n전투 인원에 라만차랜드 공주 로쟈가 있다면, 라만차랜드 공주 로쟈와 라만차랜드 왕자 뫼르소의 스킬 3 피해량 +15% (강화 스킬 포함)
   źródło: Passives.json :: dataList[id=1051303].desc
   EN: Turn Start: The following effects activate for La Manchaland Identities that have max [BloodArmorMeursault] Stack\n· Gain 1 [FocusOnActing]\n· When Staggered due to damage, recover from Stagger; then, consume all [BloodArmorMeursault] on self (once per Stage per Identity; excluding forced Staggers)\n\nIf The Princess of La Manchaland Rodion is on the field, she and The Prince of La Manchaland Meursault both deal +15% damage using their Skill 3 (including Empowered Skills)
   PL: Na początku tury stosuje poniższe efekty na Tożsamościach La Manchaland z maksymalnym stosem [BloodArmorMeursault]\n· Zyskuje 1 [FocusOnActing]\n· W stanie Przełamania od obrażeń wydobywa się z Przełamania, po czym zużywa całe własne [BloodArmorMeursault] (1 raz na spotkanie per Tożsamość; z wyłączeniem wymuszonego Przełamania)\n\nJeżeli na polu znajduje się Rodion, Księżniczka La Manchalandu, ona i Meursault, Książę La Manchalandu zadają +15% obrażeń Umiejętnością 3 (łącznie z Umiejętnościami Wzmocnionymi)

52. [AI · name] 유희
   źródło: Passives.json :: dataList[id=1060101].name
   EN: Entertainment
   PL: Lozlywka

53. [AI · name] 흑운도
   źródło: Passives.json :: dataList[id=1060201].name
   EN: Hēiyúndào
   PL: Kokuuntō

54. [AI · desc] 정신력이 가장 낮은 아군 1명이 공격 종료 후 대상을 흐트러짐 상태로 만들거나, 처치하면 정신력 7 회복
   źródło: Passives.json :: dataList[id=1060821].desc
   EN: Attack End: If the target is in a staggered or defeated state by an attack from 1 ally with the least SP, the ally heals 7 SP.
   PL: Gdy 1 Sojusznik z najniższą Poczytalnością Przełamuje albo pokonuje cel na koniec ataku, ten sojusznik odzyskuje 7 Poczytalności.

55. [AI · desc] 스테이지에 첫 등장 시 [GoldenOpportunity] 21 얻음\n\n약지 소속 아군 인격이 스킬 사용 시 [GoldenOpportunity] 1 감소 (인격별 턴당 1회)\n\n턴 종료 시 자신에게 [GoldenOpportunity]이 없으면, 다음 턴 시작 시 기본 스킬 하나를 ‘폐장 - 설치미술 제 1호 ‘여러분이 흩뿌린 살과 뼈가 객석이 되어’’로 변경 (전투당 1회, 가장 왼쪽 슬롯의 아래 스킬 우선 적용)\n- 변경된 스킬이 다른 스킬로 변경되어 사용할 수 없게 되면, 위 효과를 다시 발동함\n\n턴 종료 시 이번 전투에서 처음으로 흐트러졌으면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1061405].desc
   EN: Upon entering the Encounter for the first time, gain 21 [GoldenOpportunity]\n\nWhen The Ring-faction allied Identities use a Skill, lose 1 [GoldenOpportunity] (once per turn per Identity)\n\nTurn End: If this unit does not have [GoldenOpportunity], replace one of its Base Skills with "Closing Time - Installation Art no. 1: Your Flesh and Bones as the Gallery's Seats" at next Turn Start (once per Encounter; Prioritizes the Skill on the leftmost Slot's bottom row on the Dashboard)\n- If the replaced Skill becomes inaccessible due to being replaced by a different Skill, activate the above effect again\n\nTurn End: If this unit was Staggered for the first time in this Encounter, recover from Stagger (excluding forced Stagger)
   PL: Przy pierwszym pojawieniu się na polu zyskuje 21 [GoldenOpportunity]\n\nGdy sojusznicze Tożsamości frakcji Ringu używają Umiejętności, traci 1 [GoldenOpportunity] (1 raz na turę per Tożsamość)\n\nNa koniec tury, jeżeli nie ma [GoldenOpportunity], na początku następnej tury podstawowa Umiejętność zostaje zamieniona na „Końcowa Godzina - Sztuka Instalacji nr 1: Twoje Ciało i Kości jako Fotele Galerii” (1 raz na spotkanie; najpierw Umiejętność lewego dolnego pola slotu po lewej stronie panelu)\n- Jeżeli zamieniona Umiejętność stanie się niedostępna, bo została zamieniona na inną, ponownie uruchamia powyższy efekt\n\nNa koniec tury, jeżeli po raz pierwszy w tym spotkaniu została Przełamana, doszodzi z Przełamania (z wyłączeniem wymuszonego Przełamania)

56. [AI · summary] 흐트러짐 해제
   źródło: Passives.json :: dataList[id=1061405].summary
   EN: Recover from Stagger
   PL: Dojdzenie z Przełamania

57. [AI · desc] - 턴 시작 시 [NightPathfinding]이 있을 때, [NightPathfinding]에 탑승함\n- [NightPathfinding]에 탑승할 때마다 정신력 5 소모\n- 전투 중 사망한 아군이 3명 이상이면, 다음 턴에 [NightPathfinding]을 얻음. (전투당 1번)\n- [NightPathfinding]에 탑승할 때, 피해나 흐트러짐 손상으로 흐트러짐 상태가 된 경우, 흐트러짐 상태를 해제함. 해제할 수 없는 흐트러짐 상태인 경우, [NightPathfinding]에 탑승할 수 없음.\n- 대상 처치 시 관 1 얻음
   źródło: Passives.json :: dataList[id=1071002].desc
   EN: - Turn Start: if this unit has [NightPathfinding], mount [NightPathfinding].\n- Lose 5 SP every time this unit mounts [NightPathfinding]\n- If 3+ allies have been defeated in this Encounter, gain [NightPathfinding] next turn. (once per Encounter)\n- If this unit gets Staggered due to damage or raised Stagger Threshold when mounting [NightPathfinding], recover from Stagger. If the Stagger is something that cannot be naturally recovered from, this unit does not mount [NightPathfinding].\n\n- Gain 1 Coffin when killing the target.
   PL: - Na początku tury, jeżeli ma [NightPathfinding], dosiada [NightPathfinding]\n- Za każde dosiadanie [NightPathfinding] traci 5 Poczytalności\n- Jeżeli w tej walce zginęło 3 lub więcej sojuszników, zyskuje [NightPathfinding] w następnej turze. (1 raz na walkę)\n- Jeżeli podczas dosiadania [NightPathfinding] zostanie Przełamany przez obrażenia albo Podniesienie Progu Przełamania, doszodzi z Przełamania. Jeżeli Przełamanie nie może ustąpić naturalnie, nie dosiada [NightPathfinding].\n- Przy zabiciu celu zyskuje 1 Trumny

58. [AI · name] 흑운도
   źródło: Passives.json :: dataList[id=1071201].name ; dataList[id=1071211].name ; dataList[id=1090201].name ; dataList[id=1120801].name
   EN: Dark Cloud Blade
   PL: Kokuuntō

59. [AI · desc] 홍원 군주 홍루와 [HeishouCombo] 발동 시, 홍원 군주 홍루가 [HeishouComboCountHonglu]으로 아래 효과 얻음\n- 자신의 기본 스킬로 공격 적중 시 해당 적에게 가한 탐식 피해의 5%만큼 분노 피해를 줌\n\n[Combustion] 피해로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음\n\n대기 해제 또는 복귀로 등장한 턴에 [ChickenStance] 3, [Combustion] 횟수 3 얻음
   źródło: Passives.json :: dataList[id=1071402].desc
   EN: When activating [HeishouCombo], The Lord of Hongyuan Hong Lu gains the following effect as the [HeishouComboCountHonglu] effect:\n- On Hit using this unit's Base Skill: Deal 5% of Gluttony damage dealt as Wrath damage\n\nCannot be Staggered or fall below 1 HP due to [Combustion] damage.\n\nGain 3 [ChickenStance] and +3 [Combustion] Count in the same turn it Substitutes or Returns in.
   PL: Przy uruchomieniu [HeishouCombo] Władca Hongyuan Hong Lu zyskuje poniższy efekt jako efekt [HeishouComboCountHonglu]:\n- Przy trafieniu własną podstawową Umiejętnością ataku zadaje obrażenia Gniewu równe 5% obrażeń Obżarstwa zadanych temu wrogowi\n\nNie może zostać Przełamany ani spaść poniżej 1 HP przez obrażenia [Combustion].\n\nW turze Wejścia z rezerwy albo Powrotu zyskuje 3 [ChickenStance] i zwiększa Licznik [Combustion] o 3

60. [AI · name] 앙갚음 장부
   źródło: Passives.json :: dataList[id=1071502].name ; dataList[id=1071512].name
   EN: The Book of Vengeance
   PL: Księga zemsty

61. [AI · desc] 전투 시작시 수비 스킬을 장착한 중지 소속 아군 인격이 이번 턴 동안 일방공격으로 받는 피해량 -20%\n\n전투 시작시 질투 공명 4 이상이면, 조작 패널에서 자신의 양 옆의 중지 소속 아군 인격이 사용할 수 있는 반격 스킬이 있는 동안 피해로 인해 흐트러짐 상태가 되지 않음 (강제 흐트러짐 제외)\n- 질투 공명 6 이상이면, 모든 중지 소속 아군 인격에게 적용됨
   źródło: Passives.json :: dataList[id=1071503].desc
   EN: Combat Start: The Middle-faction allies that have equipped Defense Skills take -20% damage from Unopposed Attacks for this turn\n\nCombat Start: At 4+ Envy Reson., The Middle-faction allies adjacent to this unit on the Dashboard cannot be Staggered by damage as long as they have usable Counter Skills equipped in their Slots (excluding Forced Staggers)\n- At 6+ Envy Reson., this effect applies to all of The Middle-faction allies
   PL: Na początku walki Tożsamości frakcji Środkowego z wyposażoną Umiejętnością obrony otrzymują -20% obrażeń z ataków nieopartych w tej turze\n\nNa początku walki przy 4+ Rezonansie Zazdrości Tożsamości frakcji Środkowego przylegające do tej jednostki na panelu nie mogą zostać Przełamane obrażeniami, dopóki mają wyposażoną możliwą do użycia Umiejętność Kontry (z wyłączeniem wymuszonego Przełamania)\n- Przy 6+ Rezonansie Zazdrości ten efekt dotyczy wszystkich Tożsamości frakcji Środkowego

62. [AI · name] 의리 사슬
   źródło: Passives.json :: dataList[id=1071521].name
   EN: Chains of Loyalty
   PL: Łańcuch lojalności

63. [AI · desc] 거미집 엄지 아비 로쟈가 전장에 있을 경우, 다음 효과 발동\n(자신이 패닉 또는 흐트러진 턴 제외)\n- 거미집 엄지 아비 로쟈가 [FutureEyeOnRodion]이 있을 때 적에게 기본 스킬 적중 시,\n해당 공격 종료 시점에 대상에게 ‘팔레르모 스파다’로 일방 공격 (턴당 1회)\n- 전투 시작 시 거미집 엄지 아비 로쟈가 [FutureEyeOffRodion]이 있는 상태에서 적으로부터 일방 공격으로 지정된 스킬이 있으면,\n거미집 엄지 제자 히스클리프가 [SupportProtect] 1 얻음\n(이 [SupportProtect]는 거미집 엄지 아비 로쟈를 대상으로만 발동)
   źródło: Passives.json :: dataList[id=1071603].desc
   EN: If The House of Spiders: The Thumb Nursefather Rodion is on the field, activate the following:\n(Does not activate in turns where this unit is Panicked or Staggered)\n- When The Thumb Nursefather Rodion (that has [FutureEyeOnRodion]) hits an enemy with a Base Skill, at its Attack End, follow up with "La Spada di Palermo" as an Unopposed Attack against the target (once per turn)\n- Combat Start: When The Thumb Nursefather Rodion (that has [FutureEyeOffRodion]) is targeted by an enemy's Unopposed Skill, The Thumb Apprentice Heathcliff gains 1 [SupportProtect]\n(This [SupportProtect] activates only for The House of Spiders: The Thumb Nursefather Rodion)
   PL: Jeżeli Dom Pajęczyn: Abi Kciuka Rodion jest na polu, uruchamia poniższe efekty:\n(nie aktywuje w turze Paniki albo Przełamania tej jednostki)\n- Gdy Abi Kciuka Rodion (posiadająca [FutureEyeOnRodion]) trafia wroga podstawową Umiejętnością, na koniec tego ataku podąża „La Spada di Palermo” jako atak nieoparty przeciwko celowi (1 raz na turę)\n- Na początku walki, jeżeli Abi Kciuka Rodion (posiadająca [FutureEyeOffRodion]) jest celem ataku nieopartego wroga, Uczeń Kciuka Heathcliff zyskuje 1 [SupportProtect]\n(ten [SupportProtect] uruchamia się wyłącznie dla Dom Pajęczyn: Abi Kciuka Rodion)

64. [AI · desc] 속도가 가장 빠른 아군 1명이 기본 공격 스킬로 합 승리 시,\n대상 적의 [Combustion] 횟수 1 증가 (턴당 1회)\n- 엄지 소속 인격에게 우선 적용\n- 엄지 소속 인격이면 효과가 강화되어, 대신 대상의 [Combustion] 횟수와 [Vibration] 횟수 1 증가\n- 전투 시작 시 적이 1명만 있으면(환상체일 경우, 본체 기준), 이 패시브 효과로 부여하는 [Combustion] 횟수와 [Vibration] 횟수 +1
   źródło: Passives.json :: dataList[id=1071621].desc
   EN: 1 ally with the fastest Speed: On Clash Win using Base Attack Skills, inflict +1 [Combustion] Count on target (once per turn)\n- Prioritizes "The Thumb" Identities\n- If the ally is "The Thumb" Identity, inflict +1 [Combustion] Count and [Vibration] Count instead\n- Combat Start: If there is only 1 enemy on the field, (for Abnormalities, a Core), this effect inflicts +1 more [Combustion] Count and [Vibration] Count
   PL: Gdy 1 Sojusznik z najwyższą Szybkością wygrywa starcie podstawową Umiejętnością ataku, zwiększa Licznik [Combustion] celu o 1 (1 raz na turę)\n- Najpierw Tożsamości Kciuka\n- Jeżeli tę Tożsamością jest Kciuk, zamiast tego zwiększa Licznik [Combustion] i Licznik [Vibration] celu o 1\n- Na początku walki, jeżeli na polu jest tylko 1 wróg (dla Anomalii liczy się Rdzeń), ten pasywny efekt zwiększa Licznik [Combustion] i Licznik [Vibration] o 1 więcej

65. [AI · desc] 자신의 체력이 최대 체력의 3%만큼 감소할 때마다 [ChargeRougeAlly] 횟수 1 얻음 (턴당 최대 20)\n\n자신의 체력이 최대 체력의 1.5%만큼 감소할 때마다 [NiddlePinGather] 1 얻음\n\n자신의 기본 스킬의 체력 감소 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음 (체력이 1인 경우, 기본 스킬 효과중 체력 소모로 발동되는 효과를 적용 받을 수 있음)
   źródło: Passives.json :: dataList[id=1071703].desc
   EN: Every time this unit loses 3% HP, gain +1 [ChargeRougeAlly] Count (max 20 per turn)\n\nEvery time this unit loses 1.5% HP, gain 1 [NiddlePinGather]\n\nHP consumption effects from this unit's Base Skills do not Stagger or reduce this unit's HP below 1 (At 1 HP, Base Skill effects that consume HP will be activated for free)
   PL: Za każde utratę 3% HP zyskuje 1 Licznika [ChargeRougeAlly] (maks. 20 na turę)\n\nZa każde utratę 1.5% HP zyskuje 1 [NiddlePinGather]\n\nEfekty zużycia HP własnych podstawowych Umiejętności nie Przełamują ani nie obniżają HP tej jednostki poniżej 1 (przy 1 HP efekty zużycia HP podstawowych Umiejętności uruchamiane są bezpłatnie)

66. [AI · desc] 자신의 체력이 최대 체력의 3%만큼 감소할 때마다 [ChargeRougeAlly] 횟수 1 얻음 (턴당 최대 20)\n\n자신의 체력이 최대 체력의 1.5%만큼 감소할 때마다 [NiddlePinGather] 1 얻음\n\n자신의 기본 스킬의 체력 감소 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음 (체력이 1인 경우, 기본 스킬 효과중 체력 소모로 발동되는 효과를 적용 받을 수 있음)\n\n자신의 [NeedlekinAlly]가 3일 때 자신의 공격 스킬 종료시, 무작위 적에게 '옆선 바깥에 박음선 두 줄 보이면 더블니들. 탈락!' 스킬 사용
   źródło: Passives.json :: dataList[id=1071713].desc
   EN: Every time this unit loses 3% HP, gain +1 [ChargeRougeAlly] Count (max 20 per turn)\n\nEvery time this unit loses 1.5% HP, gain 1 [NiddlePinGather]\n\nHP consumption effects from this unit's Base Skills do not Stagger or reduce this unit's HP below 1 (at 1 HP, Base Skill effects that consume HP will be activated for free)\n\nAt 3 [NeedlekinAlly], use the "Double stitching past the side seam? Double-needle! Rejected!" Skill on random enemies at Attack Skill End
   PL: Za każde utratę 3% HP zyskuje 1 Licznika [ChargeRougeAlly] (maks. 20 na turę)\n\nZa każde utratę 1.5% HP zyskuje 1 [NiddlePinGather]\n\nEfekty zużycia HP własnych podstawowych Umiejętności nie Przełamują ani nie obniżają HP tej jednostki poniżej 1 (przy 1 HP efekty zużycia HP podstawowych Umiejętności uruchamiane są bezpłatnie)\n\nPrzy 3 [NeedlekinAlly], na koniec Umiejętności ataku używa Umiejętności „Podwójny ścieg za szwem bocznym? Podwójna igła! Odrzucone!” na losowych wrogach

67. [AI · desc] 전투 시작 시 정신력 -15.\n다음 턴 시작 시 공격 위력 증가를 (우울 공명 수/3)만큼 얻음
   źródło: Passives.json :: dataList[id=1080201].desc
   EN: At the start of the combat phase, lose 15 SP.\nGain (Gloom Res / 3) Attack Power Up next turn.
   PL: Na początku walki traci 15 Poczytalności.\nNa początku następnej tury zyskuje Wzrost Mocy Ataku równy (Rezonans Przygnębienia/3)

68. [AI · desc] 전투 중 자신이 사망했으면, 자신 다음 턴에 대기해제 되는 인격(대기 편성 순서상 가장 빠른 인격)에게 전투 시작 시 [CheerUpXichun] 부여\n\n연속 전투에서 자신이 퇴각 혹은 대기 상태일 때, 아래의 효과 발동\n전투 시작 시 체력이 최대 체력의 50% 이하이고, 수비 스킬을 사용한 인격 중 편성 순서가 가장 빠른 인격이 턴 종료 시 피해로 인한 흐트러짐을 해제하고  [RetreatForCommon]함 (전투당 2회 발동)
   źródło: Passives.json :: dataList[id=1081221].desc
   EN: If this unit is defeated in an Encounter, apply [CheerUpXichun] to the subsequently Substituting Identity (the fastest Backup Unit in the Deployment Order) next turn\n\nIn Chain Battles, if this unit is a Backup unit or has Retreated, activate the following:\n- Combat Start: Among the Identities who 1) are at 50% HP or lower, and 2) used a Defense Skill, choose the Identity with the earliest Deployment order. At Turn End, that Identity recovers from Stagger due to damage and performs a [RetreatForCommon] (2 times per Encounter)
   PL: Jeżeli ta jednostka ginie podczas walki, nakłada [CheerUpXichun] na początku walki Tożsamości, która Wejdzie z rezerwy w następnej turze (najwcześniej przydzielona jednostka w rezerwie)\n\nW walkach łańcuchowych, gdy ta jednostka jest w rezerwie albo się wycofała, uruchamia poniższy efekt:\nNa początku walki Tożsamość z HP równym 50% Maks. HP lub niższym, która użyła Umiejętności obrony i ma najwcześniejszy przydział, na koniec tury dochodzi z Przełamania od obrażeń i wycofuje się [RetreatForCommon] (2 razy na spotkanie)

69. [AI · desc] 수비 스킬 합 패배 시 [Agility]이 3 이상이면, 수비 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않으며, 피격 후 ‘골단’ 발동 (턴당 2회, 강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1081503].desc
   EN: On Defense Skill Clash Lose, if this unit has 3+ [Agility], this unit cannot be Staggered from taking damage until Defense Skill End, and activate "To Claim Their Bones" after being hit (2 times per turn, excluding forced Staggers)
   PL: Przy przegranej w starciu Umiejętności obrony, przy 3+ [Agility], do końca Umiejętności obrony nie może zostać Przełamana obrażeniami, a po trafieniu stosuje „Odbieranie Kości” (2 razy na turę, z wyłączeniem wymuszonego Przełamania)

70. [AI · desc] <style="highlight">기본 공격 스킬 종료 시 자신의 [WindBladeIshmael]이 15 이상이면, ‘상전 청린화’ 발동 (턴당 1회)</style>\n\n수비 스킬 합 패배 시 [Agility]이 3 이상이면, 수비 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않으며, 피격 후 ‘골단’ 발동 (턴당 2회, 강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1081513].desc
   EN: <style="highlight">On Base Attack Skill End, if this unit has 15+ [WindBladeIshmael], activate "Even the Balance - Lucent Rippling Flame" (once per turn)</style>\n\nOn Defense Skill Clash Lose, if this unit has 3+ [Agility], this unit cannot be Staggered from taking damage until Defense Skill End, and activate "To Claim Their Bones" after being hit (2 times per turn, excluding forced Staggers)
   PL: <style="highlight">Na koniec podstawowej Umiejętności ataku, przy 15+ stosach [WindBladeIshmael], stosuje „Rozliczenie - Błękitny Falujący Płomień” (1 raz na turę)</style>\n\nPrzy przegranej w starciu Umiejętności obrony, przy 3+ [Agility], do końca Umiejętności obrony nie może zostać Przełamana obrażeniami, a po trafieniu stosuje „Odbieranie Kości” (2 razy na turę, z wyłączeniem wymuszonego Przełamania)

71. [AI · desc] 전투 중 누적으로 자신의 [ChargeRougeAlly] 횟수 10을 소모할 때마다 [ChargeRougeAlly] 1 얻음\n\n자신의 기본 스킬의 체력 감소 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음\n(체력이 1인 경우, 기본 스킬 효과 중 체력 소모로 발동되는 효과를 적용 받을 수 있음)\n\n이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고, 즉시 [RougeIshmaelCocoon] 2를 얻고 [RougeIshmaelCocoon] 상태가 됨 (전투당 1회)\n- 수비 스킬 효과로 [RougeIshmaelCocoon] 상태가 되었으면, 해당 효과는 이번 전투 동안 발동하지 않음\n\n[RougeIshmaelCocoon] 상태가 될 때 자신의 최대 체력만큼 보호막을 얻음\n- 이 효과로 얻은 보호막은 턴 종료시에도 사라지지 않음\n- [RougeIshmaelCocoon] 상태가 해제될 때 위 효과에서 얻은 보호막은 사라짐\n\n[RougeIshmaelCocoon] 상태일 때, ‘목소리에 따라 기꺼이 나의 안으로’만 사용 가능함 (E.G.O 스킬 사용 불가)\n\n턴 종료시 [RougeIshmaelCocoon]이 0이면, [RougeIshmaelCocoon] 상태가 해제 되며 [RougeIshmaelEclose] 상태가 되고, [ChargeRougeAlly] 횟수 5 얻음
   źródło: Passives.json :: dataList[id=1081602].desc
   EN: Gain 1 [ChargeRougeAlly] for every 10 cumulative [ChargeRougeAlly] Count this unit consumes in this Encounter\n\nHP consumption effects from this unit's Base Skills do not Stagger or reduce this unit's HP below 1\n(At 1 HP, Base Skill effects that consume HP will be activated for free)\n\nIn this Encounter, when this unit takes damage that brings its HP down to 0, nullify that damage; then, immediately gain 2 [RougeIshmaelCocoon] and enter the [RougeIshmaelCocoon] state (once per Encounter)\n- If this unit entered [RougeIshmaelCocoon] state via its Defense Skill effects, the above effect will not trigger for the rest of the Encounter\n\nWhen entering [RougeIshmaelCocoon] state, gain Shield equal to this unit's max HP\n- Shield gained from this effect does not expire at Turn End\n- When [RougeIshmaelCocoon] state expires, Shield gained from the above effect expires\n\n- While in the [RougeIshmaelCocoon] state, aside from its exclusive Skill "As the Voice Says, I Gladly Withdraw into Myself", cannot equip Defense Skills or E.G.O Skills\n\nTurn End: At 0 [RougeIshmaelCocoon] Stack, leave [RougeIshmaelCocoon] state and enter [RougeIshmaelEclose] state; then, gain +5 [ChargeRougeAlly] Count
   PL: Za każde łączne zużycie 10 własnego Licznika [ChargeRougeAlly] podczas walki zyskuje 1 [ChargeRougeAlly]\n\nEfekty zużycia HP własnych podstawowych Umiejętności nie Przełamują ani nie obniżają HP tej jednostki poniżej 1\n(Przy 1 HP efekty zużycia HP podstawowych Umiejętności uruchamiane są bezpłatnie)\n\nW tym spotkaniu, gdy ta jednostka otrzymuje obrażenia redukujące HP do 0, unieważnia te obrażenia; natychmiast zyskuje 2 [RougeIshmaelCocoon] i wchodzi w stan [RougeIshmaelCocoon] (1 raz na spotkanie)\n- Jeżeli weszła w stan [RougeIshmaelCocoon] przez efekty Umiejętności obrony, powyższy efekt nie uruchamia się do końca spotkania\n\nWchodząc w stan [RougeIshmaelCocoon], zyskuje Tarczę równą własnemu Maks. HP\n- Tarcza zyskana tym efektem nie wygasa na koniec tury\n- Gdy stan [RougeIshmaelCocoon] wygasa, Tarcza zyskana powyższym efektem wygasa\n\nW stanie [RougeIshmaelCocoon] dostępna jest wyłącznie Umiejętność „Na Głos Chętnie Wycofuję się do Siebie” (Umiejętności E.G.O niedostępne)\n\nNa koniec tury, przy 0 stosów [RougeIshmaelCocoon], stan [RougeIshmaelCocoon] wygasa, jednostka wchodzi w stan [RougeIshmaelEclose] i zyskuje 5 Licznika [ChargeRougeAlly]

72. [AI · desc] 속도가 가장 느린 아군 1명이 [VibrationExplosion]로 입히는 흐트러짐 피해량 +20%
   źródło: Passives.json :: dataList[id=1090521].desc
   EN: When 1 ally with the slowest Speed triggers [VibrationExplosion], increase the Stagger Threshold raise by +20%.
   PL: Gdy 1 Sojusznik z najniższą Szybkością wywołuje [VibrationExplosion], zwiększa Podnoszenie Progu Przełamania o +20%.

73. [AI · desc] 턴 종료 시 체력이 16% ~ 20% 사이로 남았을 때, 전체 체력의 60%만큼 즉시 회복. 흐트러짐 상태 해제 (전투 당 1회)\n\n[TimeSuspend]를 보유한 대상과 합을 진행할 때 합 위력 +2\n[TimeSuspend]를 보유한 적에게 피해를 받을 때, 받는 피해량 -10%
   źródło: Passives.json :: dataList[id=1090901].desc
   EN: Turn End: If this unit's HP is between 16% ~ 20%, instantly heal up to 60% of Max HP, and recover from Stagger. (once per Encounter)\n\nWhen Clashing against targets that have [TimeSuspend], Clash Power +2\nTake -10% damage from targets that have [TimeSuspend]
   PL: Na koniec tury, jeżeli HP wynosi od 16% do 20%, natychmiast odzyskuje do 60% Maks. HP i dochodzi z Przełamania. (1 raz na spotkanie)\n\nW starciu z celami posiadającymi [TimeSuspend] Moc Starcia +2\nPrzy otrzymaniu obrażeń od wrogów posiadających [TimeSuspend] otrzymuje -10% obrażeń

74. [AI · desc] 스테이지에 첫 등장 시 [FutureEyeOnRodion] 30 얻음\n자신의 [FutureEyeOnRodion] 수치가 0이 되면, [FutureEyeOnRodion]이 [FutureEyeOffRodion]로 변경됨\n\n[FutureEyeOnRodion]이 있을 때, 다음 효과 발동\n- 합 진행 시 매 합마다 [LookingFutureRodion] 1 얻음 (스킬당 5회)\n- 일방 공격 혹은 [SuperCoin] 공격을 당하거나 공격 스킬에 합 패배 시 ‘예지’ 스킬 발동 (턴당 1회)\n\n[FutureEyeOnRodion]은 다음 조건에 따라 수치가 감소\n- 매 합마다 [FutureEyeOnRodion] 1 감소\n- 일방 공격 혹은 [SuperCoin] 공격을 당하여, 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 3 감소\n- 합 패배 시 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 5 감소\n\n전투 중 자신의 [FutureEyeOnRodion]이 0이 되거나, 흐트러짐 상태가 되거나 거미집 엄지 제자 히스클리프가 사망하였으면, 다음 턴에 [ObsessionAndGreedRodion] 얻음\n(대기 해제 시 거미집 엄지 제자 히스클리프가 사망한 상태면, 턴 시작 시 [ObsessionAndGreedRodion] 얻음)\n\n턴 종료 시 이번 전투에서 처음으로 흐트러졌으면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1091602].desc
   EN: Upon entering the Encounter for the first time, gain 30 [FutureEyeOnRodion]\nAt 0 [FutureEyeOnRodion] Stack, convert [FutureEyeOnRodion] into [FutureEyeOffRodion]\n\nWhile this unit has [FutureEyeOnRodion], activate the following effects:\n- In a Clash, gain 1 [LookingFutureRodion] with every Clash (5 times per Skill)\n- When attacked by an Unopposed Attack, [SuperCoin] Attack, or losing a Clash against an Attack Skill, activate the "Precognition" Skill (once per turn)\n\nThe following causes this unit to lose [FutureEyeOnRodion] Stack:\n- Lose 1 [FutureEyeOnRodion] with every Clash\n- When this unit activates the "Precognition" Skill via Passive effect due to being attacked by an Unopposed Attack or [SuperCoin] Attack, lose 3 [FutureEyeOnRodion]\n- When this unit activates the "Precognition" Skill via Passive effect due to losing a Clash, lose 5 [FutureEyeOnRodion]\n\nThe following causes this unit to gain [ObsessionAndGreedRodion] next turn:\n- If this unit's [FutureEyeOnRodion] Stack drops to 0\n- If this unit is Staggered\n- If The House of Spiders: The Thumb Apprentice Heathcliff is defeated (if the said Identity is already defeated when this unit Substitutes in, gain [ObsessionAndGreedRodion] at Turn Start)\n\nTurn End: When Staggered for the first time in this Encounter, recover from Stagger (excluding forced Staggers)
   PL: Przy pierwszym wejściu na pole spotkania zyskuje 30 [FutureEyeOnRodion]\nPrzy 0 stosów [FutureEyeOnRodion], [FutureEyeOnRodion] zamienia się w [FutureEyeOffRodion]\n\nPrzy posiadaniu [FutureEyeOnRodion] uruchamia poniższe efekty:\n- W starciu zyskuje 1 [LookingFutureRodion] przy każdym starciu (5 razy na Umiejętność)\n- Przy otrzymaniu ataku nieopartego, ataku [SuperCoin] albo przegranej w starciu z Umiejętnością ataku stosuje Umiejętność „Przeczuwanie” (1 raz na turę)\n\n[FutureEyeOnRodion] zmniejsza się w następujących warunkach:\n- Traci 1 [FutureEyeOnRodion] przy każdym starciu\n- Przy stosowaniu Umiejętności „Przeczuwanie” przez pasywny efekt z powodu otrzymania ataku nieopartego albo ataku [SuperCoin] traci 3 [FutureEyeOnRodion]\n- Przy stosowaniu Umiejętności „Przeczuwanie” przez pasywny efekt z powodu przegranej w starciu traci 5 [FutureEyeOnRodion]\n\nPoniższe warunki powodują zyskanie [ObsessionAndGreedRodion] w następnej turze:\n- Jeżeli stos [FutureEyeOnRodion] spadnie do 0\n- Jeżeli zostanie Przełamana\n- Jeżeli Dom Pajęczyn: Uczeń Kciuka Heathcliff ginie (jeżeli ta Tożsamość już nie żyje, gdy ta jednostka Wchodzi z rezerwy, zyskuje [ObsessionAndGreedRodion] na początku tury)\n\nNa koniec tury, jeżeli po raz pierwszy w tym spotkaniu zostaje Przełamana, dochodzi z Przełamania (z wyłączeniem wymuszonego Przełamania)

75. [AI · desc] 스테이지에 첫 등장 시 [FutureEyeOnRodion] 30 얻음\n자신의 [FutureEyeOnRodion] 수치가 0이 되면, [FutureEyeOnRodion]이 [FutureEyeOffRodion]로 변경됨\n\n[FutureEyeOnRodion]이 있을 때, 다음 효과 발동\n- 합 진행 시 매 합마다 [LookingFutureRodion] 1 얻음 (스킬당 5회)\n- 일방 공격 혹은 [SuperCoin] 공격을 당하거나 공격 스킬에 합 패배 시 ‘예지’ 스킬 발동 (턴당 1회)\n\n[FutureEyeOnRodion]은 다음 조건에 따라 수치가 감소\n- 매 합마다 [FutureEyeOnRodion] 1 감소\n- 일방 공격 혹은 [SuperCoin] 공격을 당하여, 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 3 감소\n- 합 패배 시 패시브 효과로 인해 ‘예지’ 스킬 발동 시 [FutureEyeOnRodion] 5 감소\n\n<style="highlight">자신의 [FutureEyeOnRodion]이 [FutureEyeOffRodion]로 변경된 턴 종료 시, 다음 효과 발동\n- [FullReload] (전투당 1회)\n- 다음 턴 시작 시 조작 슬롯에 ‘처분’이 없다면, 기본 스킬 하나를 ‘처분’으로 변경 (가장 왼쪽 슬롯의 위 스킬 우선)</style>\n\n전투 중 자신의 [FutureEyeOnRodion]이 0이 되거나, 흐트러짐 상태가 되거나 거미집 엄지 제자 히스클리프가 사망하였으면, 다음 턴에 [ObsessionAndGreedRodion] 얻음\n(대기 해제 시 거미집 엄지 제자 히스클리프가 사망한 상태면, 턴 시작 시 [ObsessionAndGreedRodion] 얻음)\n\n턴 종료 시 이번 전투에서 처음으로 흐트러졌으면, 흐트러짐 해제 (강제 흐트러짐 제외)
   źródło: Passives.json :: dataList[id=1091612].desc
   EN: Upon entering the Encounter for the first time, gain 30 [FutureEyeOnRodion]\nAt 0 [FutureEyeOnRodion] Stack, convert [FutureEyeOnRodion] into [FutureEyeOffRodion]\n\nWhile this unit has [FutureEyeOnRodion], activate the following effects:\n- In a Clash, gain 1 [LookingFutureRodion] with every Clash (5 times per Skill)\n- When attacked by an Unopposed Attack, [SuperCoin] Attack, or losing a Clash against an Attack Skill, activate the "Precognition" Skill (once per turn)\n\nThe following causes this unit to lose [FutureEyeOnRodion] Stack:\n- Lose 1 [FutureEyeOnRodion] with every Clash\n- When this unit activates the "Precognition" Skill via Passive effect due to being attacked by an Unopposed Attack or [SuperCoin] Attack, lose 3 [FutureEyeOnRodion]\n- When this unit activates the "Precognition" Skill via Passive effect due to losing a Clash, lose 5 [FutureEyeOnRodion]\n\n<style="highlight">At the end of the turn this unit's [FutureEyeOnRodion] is converted into [FutureEyeOffRodion], activate the following effects:\n- [FullReload] (once per Encounter)\n- At the start of the next turn, if this unit has no "Disposal" on its Dashboard, replace a Base Skill with "Disposal" (prioritizes the Skill on the leftmost Slot's top row)</style>\n\nThe following causes this unit to gain [ObsessionAndGreedRodion] next turn:\n- If this unit's [FutureEyeOnRodion] Stack drops to 0\n- If this unit is Staggered\n- If The House of Spiders: The Thumb Apprentice Heathcliff is defeated (if the said Identity is already defeated when this unit Substitutes in, gain [ObsessionAndGreedRodion] at Turn Start)\n\nTurn End: When Staggered due to damage for the first time in this Encounter, recover from Stagger (excluding forced Staggers)
   PL: Przy pierwszym wejściu na pole spotkania zyskuje 30 [FutureEyeOnRodion]\nPrzy 0 stosów [FutureEyeOnRodion], [FutureEyeOnRodion] zamienia się w [FutureEyeOffRodion]\n\nPrzy posiadaniu [FutureEyeOnRodion] uruchamia poniższe efekty:\n- W starciu zyskuje 1 [LookingFutureRodion] przy każdym starciu (5 razy na Umiejętność)\n- Przy otrzymaniu ataku nieopartego, ataku [SuperCoin] albo przegranej w starciu z Umiejętnością ataku stosuje Umiejętność „Przeczuwanie” (1 raz na turę)\n\n[FutureEyeOnRodion] zmniejsza się w następujących warunkach:\n- Traci 1 [FutureEyeOnRodion] przy każdym starciu\n- Przy stosowaniu Umiejętności „Przeczuwanie” przez pasywny efekt z powodu otrzymania ataku nieopartego albo ataku [SuperCoin] traci 3 [FutureEyeOnRodion]\n- Przy stosowaniu Umiejętności „Przeczuwanie” przez pasywny efekt z powodu przegranej w starciu traci 5 [FutureEyeOnRodion]\n\n<style="highlight">Na koniec tury, w której [FutureEyeOnRodion] zamieniło się w [FutureEyeOffRodion], uruchamia poniższe efekty:\n- [FullReload] (1 raz na spotkanie)\n- Na początku następnej tury, jeżeli nie ma „Utylizacji” na panelu, zamienia jedną podstawową Umiejętność na „Utylizacja” (najpierw górna Umiejętność lewego slotu)</style>\n\nPoniższe warunki powodują zyskanie [ObsessionAndGreedRodion] w następnej turze:\n- Jeżeli stos [FutureEyeOnRodion] spadnie do 0\n- Jeżeli zostanie Przełamana\n- Jeżeli Dom Pajęczyn: Uczeń Kciuka Heathcliff ginie (jeżeli ta Tożsamość już nie żyje, gdy ta jednostka Wchodzi z rezerwy, zyskuje [ObsessionAndGreedRodion] na początku tury)\n\nNa koniec tury, jeżeli po raz pierwszy w tym spotkaniu zostaje Przełamana obrażeniami, dochodzi z Przełamania (z wyłączeniem wymuszonego Przełamania)

76. [AI · desc] 회피 성공 시 (우울 공명 수 x5)% 확률로 회피 스킬의 위력만큼 흐트러짐 회복
   źródło: Passives.json :: dataList[id=1100401].desc
   EN: After a successful evade, lower Stagger Threshold by the evade skill’s Power at a (5x Gloom Reson.)% chance.
   PL: Po skutecznym uniku, z szansą (Rezonans Przygnębienia x 5)%, Obniża Próg Przełamania o Moc Umiejętności uniku

77. [AI · desc] 턴 시작 시 정신력이 40 이상이면, 정신력을 20 소모하여 불안정 E.G.O::밀랍날개 상태가 됨. (이후 턴 시작 시 효과가 추가로 발동되지 않음)\n또는 한 턴에 아군이 2명 이상 사망했을 때, 턴 종료 시 정신력이 -45가 아니면, 정신력을 20으로 변경한 후 불안정 E.G.O::밀랍날개 상태가 됨. (두 조건이 동시에 발생한 경우, 정신력 결과 값은 높은 쪽으로 결정됨.)\n\n불안정 E.G.O 상태가 될 때, 피해나 흐트러짐 손상으로 흐트러짐 상태가 된 경우, 흐트러짐 상태를 해제함. 해제할 수 없는 흐트러짐 상태인 경우, 불안정 E.G.O 상태가 될 수 없음.\n\n불안정 E.G.O 상태동안 [UnstableFeeling]을 얻음.\n\n턴 시작 시 정신력이 0 이하면, 불안정 E.G.O 상태가 해제됨.
   źródło: Passives.json :: dataList[id=1100902].desc
   EN: Turn Start: At 40+ SP, consume 20 SP to enter the Volatile E.G.O::Waxen Pinion state. (this 'Turn Start' effect does not activate repeatedly)\n\nIf 2+ allies are defeated in a single turn, and if this unit's SP isn't at -45 at Turn End, reset SP to 20; then, enter the Volatile E.G.O::Waxen Pinion state. (if both conditions are met at the same time, whichever condition that results in a higher SP goes into effect)\n\nIf this unit gets Staggered due to damage or raised Stagger Threshold when entering the Volatile E.G.O state, recover from Stagger. If the Stagger is something that cannot be naturally recovered from, this unit does not enter the Volatile E.G.O state.\n\nGain [UnstableFeeling] while in the Volatile E.G.O state.\n\nTurn Start: At 0 or less SP, exit the Volatile E.G.O::Waxen Pinion state.
   PL: Na początku tury, przy Poczytalności 40 lub wyższej, zużywa 20 Poczytalności, aby wejść w stan Niestabilnego E.G.O::Woskowe Skrzydło. (efekt „na początku tury” nie uruchamia się ponownie)\nAlbo, gdy 2 lub więcej sojuszników ginie w jednej turze, na koniec tury, jeżeli Poczytalność nie wynosi -45, zmienia ją na 20, po czym wchodzi w stan Niestabilnego E.G.O::Woskowe Skrzydło. (jeżeli oba warunki zostały spełnione jednocześnie, wyższa wartość Poczytalności decyduje)\n\nWchodząc w stan Niestabilnego E.G.O, jeżeli zostanie Przełamana obrażeniami albo Podniesieniem Progu Przełamania, dochodzi z Przełamania. Jeżeli Przełamania nie można naturalnie wyleczyć, nie może wejść w stan Niestabilnego E.G.O.\n\nW stanie Niestabilnego E.G.O zyskuje [UnstableFeeling].\n\nNa początku tury, przy Poczytalności 0 lub niższej, stan Niestabilnego E.G.O zostaje zdjęty.

78. [AI · desc] 홍원 군주 홍루와 [HeishouCombo] 발동 시, 홍원 군주 홍루가 [HeishouComboCountHonglu]으로 아래 효과 얻음\n- 스킬로 [Burst] 위력 또는 횟수 부여 시, [Combustion] 1 부여 (턴 당 3회)\n\n[Combustion] 피해로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음.\n\n대기 해제 또는 복귀로 등장한 턴에 [ChickenStance] 3 얻음
   źródło: Passives.json :: dataList[id=1101402].desc
   EN: When activating [HeishouCombo], The Lord of Hongyuan Hong Lu gains the following effect as the [HeishouComboCountHonglu] effect:\n- When using a Skill to inflict [Burst] Potency or Count, inflict 1 [Combustion] (3 times per turn)\n\nCannot be Staggered or fall below 1 HP due to [Combustion] damage.\n\nGain 3 [ChickenStance] in the same turn it Substitutes or Returns in.
   PL: Przy uruchomieniu [HeishouCombo], Wataha Heishou: Lord Hongyuan Hong Lu zyskuje poniższy efekt jako [HeishouComboCountHonglu]:\n- Przy nakładaniu Mocy albo Licznika [Burst] Umiejętnością nakłada 1 [Combustion] (3 razy na turę)\n\nNie może zostać Przełamana ani spaść poniżej 1 HP z powodu obrażeń [Combustion].\n\nZyskuje 3 [ChickenStance] w turze, w której Weszła z rezerwy albo Powróciła

79. [AI · desc] 다음 조건에 따라 [HungrySinclair] 얻음 (턴당 최대 50)\n- 자신의 [ChargeRougeAlly] 횟수 소모 시 소모한 횟수만큼 얻음\n- 자신의 기본 스킬로 자신을 제외한 아군의 체력 회복 시 실제 회복량만큼 얻음\n- 아군의 체력 감소량 누적 10당 1 얻음\n- 자신을 제외한 르루주 소속 아군 인격의 기본 공격 적중 시 2 얻음\n- 턴 종료 시 자신을 제외한 르루주 소속 아군 인격 1명당 5 얻음\n\n턴 종료 시 [TransformSinclair]이 없고 [HungrySinclair]가 100 이상이면,\n다음 턴 시작 시 가장 왼쪽 슬롯의 아래 스킬을 ‘라 보라시테(la voracité)’로 변경\n\n이번 전투에서 ‘라 보라시테(la voracité)’ 또는 ‘라 카스트라시옹(la castration)’을 처음 장착한 전투 시작 시, [BuffetThirst]와 [TransformSinclair]을 얻고 자신의 흐트러짐 구간 제거\n- 장착했던 기본 스킬을 고귀한 품격 전용 스킬로 변경\n- 아군을 지정했던 기본 스킬은 무작위 적에게 일방 공격\n- 해당 효과로 발동한 스킬 공격 종료 시 [HungrySinclair] 모두 소모\n\n턴 종료 시 [TransformSinclair]이 있고, [HungrySinclair]가 150이면,\n다음 턴 시작 시 조작 슬롯에 ‘라 보라시테(la voracité)’가 없을 경우, 기본 스킬 1개를 ‘라 보라시테(la voracité)’로 변경 (가장 왼쪽 슬롯의 아래 스킬 우선)
   źródło: Passives.json :: dataList[id=1101603].desc
   EN: Gain [HungrySinclair] based on the following conditions (50 per turn):\n- When this unit consumes [ChargeRougeAlly] Count, gain Stack equal to [ChargeRougeAlly] Count consumed\n- When this unit's Base Skills heal other allies' HP, gain Stack equal to actual amount healed\n- Gain 1 Stack for every 10 cumulative HP allies lost\n- On Base Attack Hit by another "Le Rouge" allied Identity, gain 2 Stacks\n- Turn End: Gain 5 Stacks for every other "Le Rouge" allied Identity on the field\n\nTurn End: At 100+ [HungrySinclair], and if this unit does not have [TransformSinclair], replace the Skill on the leftmost Skill Slot's bottom row with "La Voracité" at the next Turn Start\n\nCombat Start: If this unit equipped "La Voracité" or "La Castration" for the first time in this Encounter, gain [BuffetThirst] and [TransformSinclair]; then, remove this unit's Stagger Threshold\n- Replace equipped Base Skills with [TransformSinclair] exclusive Skills\n- Base Skills that targeted allies activate Unopposed Attack against random enemies\n- At Attack End of the Skill activated by the said effect, consume all [HungrySinclair]\n\nTurn End: At 150 [HungrySinclair], if this unit has [TransformSinclair], and if this unit does not have "La Voracité" on its Dashboard at the next Turn Start, replace a Base Skill with "La Voracité" (prioritizes the Skill on the leftmost Slot's bottom row)
   PL: Zyskuje [HungrySinclair] według następujących warunków (maks. 50 na turę):\n- Zużywając Licznik [ChargeRougeAlly], zyskuje stosy równy zużytym Licznikom\n- Gdy podstawowe Umiejętności odzyskują HP innym sojusznikom, zyskuje stosy równy rzeczywistej wartości leczenia\n- Zyskuje 1 stos za każde łączne utracone 10 HP sojuszników\n- Przy trafieniu podstawowym atakiem innego sojusznika Le Rouge zyskuje 2 stosy\n- Na koniec tury zyskuje 5 stosów za każdego sojusznika Le Rouge na polu poza tą jednostką\n\nNa koniec tury, przy 100+ [HungrySinclair], jeżeli nie ma [TransformSinclair], na początku następnej tury zamienia Umiejętność dolnego wiersza lewego slotu na „La Voracité”\n\nNa początku walki, jeżeli po raz pierwszy w tej walce wyposażona jest „La Voracité” albo „La Castration”, zyskuje [BuffetThirst] i [TransformSinclair] oraz usuwa swój Próg Przełamania\n- Zamienia wyposażone podstawowe Umiejętności na Umiejętności wyłączne [TransformSinclair]\n- Podstawowe Umiejętności celujące w sojuszników atakują nieoparciego losowego wroga\n- Na koniec ataku Umiejętności uruchomionej tym efektem zużywa cały [HungrySinclair]\n\nNa koniec tury, przy 150 [HungrySinclair], jeżeli ma [TransformSinclair], a na początku następnej tury nie ma „La Voracité” na panelu, zamienia jedną podstawową Umiejętność na „La Voracité” (najpierw dolna Umiejętność lewego slotu)

80. [AI · desc] 자신의 기본 스킬 효과로 아군의 체력 소모 시, 해당 효과로 대상이 흐트러지거나 체력이 1 미만으로 감소하지 않음\n\n색욕 공명이 3 이상이면, 전투 종료 시 자신을 제외한 아군 (색욕 공명 / 3)명에게 다음 턴에 [BuffetThirst] 부여 (소수점 올림)\n- 르루주 소속 아군 우선. 편성 순서 순으로 부여\n\n아군에게 [SupportAlly] 스킬 사용 시 행동 가능한 르루주 소속 아군 중 현재 체력이 가장 높은 1명에게 [BuffetFriendShield] 1 부여 (턴당 1회)\n자신을 제외한 아군 [PersonalityCharge]의 기본 공격 종료 시 메인 타겟이 사망하지 않았으면 해당 적에게 ‘주 부제드(je vous aide)’ 사용 (턴당 1회)
   źródło: Passives.json :: dataList[id=1101604].desc
   EN: When this unit's Base Skill effects consume an ally's HP, the ally cannot become Staggered by the said effects, and its HP does not drop below 1.\n\nCombat End: At 3+ Lust Reson., apply [BuffetThirst] next turn on (Lust Reson. / 3) other allies (rounded up)\n- Prioritizes "Le Rouge" allies, in Deployment order\n\nWhen using a [SupportAlly] Skill on an ally, apply 1 [BuffetFriendShield] to the non-immobilized "Le Rouge" ally with the highest current HP (once per turn)\nAt Base Attack End by another allied [PersonalityCharge], if the said Skill did not defeat its main target, use "Je vous aide" against that enemy (once per turn)
   PL: Gdy efekty jej podstawowych Umiejętności zużywają HP sojusznika, ten nie zostaje Przełamany tymi efektami, a jego HP nie spada poniżej 1\n\nPrzy Rezonansie Żądzy 3+, na koniec walki nakłada [BuffetThirst] w następnej turze na (Rezonans Żądzy / 3) Sojuszników poza tą jednostką (zaokrąglone w górę)\n- Najpierw sojusznicy Le Rouge, nakładane w kolejności przydziału\n\nPrzy użyciu Umiejętności [SupportAlly] na sojuszniku nakłada 1 [BuffetFriendShield] na działającego sojusznika Le Rouge z najwyższym obecnym HP (1 raz na turę)\nNa koniec podstawowego ataku [PersonalityCharge] poza tą jednostką, jeżeli główny cel nie zginął, stosuje „Je vous aide” przeciwko temu wrogowi (1 raz na turę)

81. [AI · desc] 르루주 소속 아군이 피해로 흐트러지면, 해당 아군에게 ‘르 망카에트르(le manque-à-être)’ 사용 (턴당 1회, 강제 흐트러짐 제외)\n\n자신에게 [TransformSinclair]이 없으면,\n- 르루주 소속이 아닌 아군이 피해로 흐트러지면, 해당 아군에게 ‘르 망카에트르(le manque-à-être)’ 사용 (전투당 1회, 강제 흐트러짐 제외)\n\n자신에게 [TransformSinclair]이 있으면,\n- 자신을 제외한 르루주 소속 아군 인격이 체력이 0이 되는 피해를 받았을 때, 체력이 1 미만으로 감소하지 않고 최대 체력의 50%만큼 체력 회복 (소수점 올림, 인격별 전투당 1회)
   źródło: Passives.json :: dataList[id=1101611].desc
   EN: When a "Le Rouge" ally becomes Staggered due to damage, use "Le Manque-à-être" on the said ally (once per turn, excluding forced Stagger)\n\nIf this unit does not have [TransformSinclair],\n- When a non-"Le Rouge" ally becomes Staggered due to damage, use "Le Manque-à-être" on the said ally (once per Encounter, excluding forced Stagger)\n\nIf this unit has [TransformSinclair],\n- When another "Le Rouge" ally takes damage that brings its HP down to 0, HP does not drop below 1, and the said ally heals 50% HP (rounded up, once per Encounter per Identity)
   PL: Gdy sojusznik Le Rouge zostaje Przełamany obrażeniami, stosuje na nim „Le Manque-à-être” (1 raz na turę, z wyłączeniem wymuszonego Przełamania)\n\nJeżeli nie ma [TransformSinclair]:\n- Gdy sojusznik spoza Le Rouge zostaje Przełamany obrażeniami, stosuje na nim „Le Manque-à-être” (1 raz na spotkanie, z wyłączeniem wymuszonego Przełamania)\n\nJeżeli ma [TransformSinclair]:\n- Gdy inny sojusznik Le Rouge otrzymuje obrażenia sprowadzające HP do 0, HP nie spada poniżej 1, a ten sojusznik odzyskuje 50% Maks. HP (zaokrąglone w górę, 1 raz na spotkanie na Tożsamość)

82. [AI · desc] 자신의 기본 스킬 효과로 아군의 체력 소모 시, 해당 효과로 대상이 흐트러지거나 체력이 1 미만으로 감소하지 않음\n\n색욕 공명이 3 이상이면, 전투 종료 시 자신을 제외한 아군 (색욕 공명 / 3)명에게 다음 턴에 [BuffetThirst] 부여 (소수점 올림)\n- 르루주 소속 아군 우선. 편성 순서 순으로 부여\n- 자신에게 [TransformSinclair]이 있으면 부여 대상 아군 수 +1 (최대 4명)\n\n자신에게 [TransformSinclair]이 없으면,\n- 아군에게 [SupportAlly] 스킬 사용 시 행동 가능한 르루주 소속 아군 중 현재 체력이 가장 높은 1명에게 [BuffetFriendShield] 1 부여 (턴당 1회)\n- 자신을 제외한 아군 [PersonalityCharge]의 기본 공격 종료 시 메인 타겟이 사망하지 않았으면 해당 적에게 ‘주 부제드(je vous aide)’ 사용 (턴당 1회)\n\n자신에게 [TransformSinclair]이 있으면,\n- [RougeFamilySinclair] 얻음\n- 현재 전투 장소에 [DinnerField] 활성화\n- 턴 종료 시 다음 턴에 [BuffetThirst] 얻음\n- 전투 시작 시 행동 가능한 르루주 소속 아군 중 현재 체력이 가장 높은 1명에게 [BuffetFriendShield] 부여\n- 적에게 기본 공격 스킬 공격 종료 시, 메인 타겟의 [BoneNailSinclair] 수치가 5이면 ‘라 드망드(la demande)’ 사용 (턴당 1회)
   źródło: Passives.json :: dataList[id=1101614].desc
   EN: When this unit's Base Skill effects consume an ally's HP, the ally cannot become Staggered by the said effects, and its HP does not drop below 1.\n\nCombat End: At 3+ Lust Reson., apply [BuffetThirst] next turn on (Lust Reson. / 3) other allies (rounded up)\n- Prioritizes "Le Rouge" allies, in Deployment order\n- If this unit has [TransformSinclair], apply this effect to +1 more ally (max 4 allies)\n\nIf this unit does not have [TransformSinclair],\n- When using a [SupportAlly] Skill on an ally, apply 1 [BuffetFriendShield] to the non-immobilized "Le Rouge" ally with the highest current HP (once per turn)\n- At Base Attack End by another allied [PersonalityCharge], if the said Skill did not defeat its main target, use "Je vous aide" against that enemy (once per turn)\n\nIf this unit has [TransformSinclair],\n- Gain [RougeFamilySinclair]\n- Activate [DinnerField] on the current battlefield\n- Turn End: Gain [BuffetThirst] next turn\n- Combat Start: Apply 1 [BuffetFriendShield] to the non-immobilized "Le Rouge" ally with the highest current HP\n- At Attack End of a Base Attack Skill against enemies, if the main target has 5 [BoneNailSinclair], use "La Demande" (once per turn)
   PL: Gdy efekty jej podstawowych Umiejętności zużywają HP sojusznika, ten nie zostaje Przełamany tymi efektami, a jego HP nie spada poniżej 1\n\nPrzy Rezonansie Żądzy 3+, na koniec walki nakłada [BuffetThirst] w następnej turze na (Rezonans Żądzy / 3) Sojuszników poza tą jednostką (zaokrąglone w górę)\n- Najpierw sojusznicy Le Rouge, nakładane w kolejności przydziału\n- Jeżeli ma [TransformSinclair], nakłada ten efekt na +1 więcej sojusznika (maks. 4)\n\nJeżeli nie ma [TransformSinclair]:\n- Przy użyciu Umiejętności [SupportAlly] na sojuszniku nakłada 1 [BuffetFriendShield] na działającego sojusznika Le Rouge z najwyższym obecnym HP (1 raz na turę)\n- Na koniec podstawowego ataku [PersonalityCharge] poza tą jednostką, jeżeli główny cel nie zginął, stosuje „Je vous aide” przeciwko temu wrogowi (1 raz na turę)\n\nJeżeli ma [TransformSinclair]:\n- Zyskuje [RougeFamilySinclair]\n- Aktywuje [DinnerField] na obecnym polu bitwy\n- Na koniec tury zyskuje [BuffetThirst] w następnej turze\n- Na początku walki nakłada 1 [BuffetFriendShield] na działającego sojusznika Le Rouge z najwyższym obecnym HP\n- Na koniec ataku podstawową Umiejętnością ataku przeciwko wrogom, jeżeli główny cel ma 5 stosów [BoneNailSinclair], stosuje „La Demande” (1 raz na turę)

83. [AI · desc] 적에게 진동 폭발 시 흐트러짐 손상의 30%만큼 나태 속성 피해를 입힘 (최대 20. 소수점 버림)
   źródło: Passives.json :: dataList[id=1110501].desc
   EN: Upon triggering Tremor Burst on an enemy, inflict 30% of Raised Stagger Threshold as Sloth damage (Max 20; rounded down)
   PL: Przy wywołaniu Wybuchu Wstrząsu u wroga zadaje obrażenia Lenistwa równe 30% Podniesionego Progu Przełamania (maks. 20, zaokrąglone w dół)

84. [AI · desc] 회피 성공 시 다음 턴에 [Agility] 1을 얻고, 자신의 흐트러짐 5 회복  (최대 3회)
   źródło: Passives.json :: dataList[id=1110611].desc
   EN: On Evade, gain 1 [Agility] next turn; lower this unit's Stagger Threshold by 5 (Max 3)
   PL: Przy skutecznym uniku zyskuje 1 [Agility] w następnej turze i Obniża Próg Przełamania o 5 (maks. 3 razy)

85. [AI · name] 버틀러 교육
   źródło: Passives.json :: dataList[id=1110821].name
   EN: Butler Training
   PL: Szkolenie kamerdynerskie

86. [AI · desc] 턴 종료 시 체력이 10% ~ 20% 사이로 남았을 때, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제 (전투 당 1회)\n\n자신이 [TimeRentalTwoPersonality] 상태면, 자신의 스킬 최종 위력 +1
   źródło: Passives.json :: dataList[id=1111301].desc
   EN: Turn End: If this unit's HP is between 10% ~ 20%, instantly heal 80% of this unit's max HP, and recover from Stagger. (once per Encounter)\n\nIf this unit has [TimeRentalTwoPersonality], its Skills gain Final Power +1
   PL: Na koniec tury przy HP między 10% ~ 20% natychmiast odzyskuje 80% Maks. HP i dochodzi z Przełamania (1 raz na spotkanie)\n\nJeżeli ma [TimeRentalTwoPersonality], jej Umiejętności zyskują Moc Końcowa +1

87. [AI · desc] 속도가 가장 빠른 아군 1명이 흐트러짐 상태인 대상을 공격할 때, 피해량 +10%
   źródło: Passives.json :: dataList[id=1111321].desc
   EN: 1 ally with the fastest Speed deals +10% damage when attacking a Staggered target.
   PL: 1 Sojusznik z najwyższą Szybkością zadaje +10% obrażeń atakując cel Przełamany

88. [AI · name] 봉인된 검 [레바테인]
   źródło: Passives.json :: dataList[id=1111503].name ; dataList[id=1111513].name
   EN: Sealed Sword [Lævateinn]
   PL: Zapieczętowany miecz [Lævateinn]

89. [AI · desc] 스테이지에 첫 등장 시, [MiddleFatherSwordOneOutis] 얻음\n\n<style="highlight">턴 시작시 [CountSkillMidOutis]가 0이면, [CountSkillMidOutis]를 아래 수치에 맞게 얻음\n- [MiddleFatherSwordOneOutis]: 1\n- [MiddleFatherSwordTwoOutis]: 2\n- [MiddleFatherSwordThreeOutis]: 2\n\n아래 조건 만족 시 [CountSkillMidOutis] 1 감소 (턴당 1회)\n- ‘<noparse>원한</noparse> 스탬핑’ 스킬 사용 시 (반격으로 발동 포함)\n- 질투 완전 공명 수의 합이 6 이상이면, 해당 턴 종료 시\n\n[CountSkillMidOutis]가 0이면, 자신의 스킬 종료 시 ‘포장을 뜯어볼까’로 일방 공격함\n- 턴 종료 시 [CountSkillMidOutis]가 0이고, 해당 턴에 ‘포장을 뜯어볼까’를 사용하지 못했으면, 다음 턴 전투 시작 시 해당 스킬 사용\n- 자신의 검이 [MiddleFatherSwordOneOutis] 상태일 때, 자신의 체력이 80% 미만이면, [CountSkillMidOutis]와 상<noparse>관</noparse> 없이 해당 스킬 사용\n\n자신의 체력이 50% 이하면, [MiddleFatherGutsOutis] 3 얻음 (전투당 1회)\n\n전투에서 처음으로 흐트러지면, 턴 종료 시 흐트러짐을 해제하고 [ResentmentSpiderOutis]을 15 얻음 (강제 흐트러짐 제외)\n\n턴 시작 시 자신의 [ResentmentSpiderOutis]이 15면, 자신의 조작 슬롯의 기본 스킬 하나를 ‘<noparse>원한</noparse> 스탬핑’ 또는 ‘즉결처형’으로 변경 (전투당 3회)\n- 가장 왼쪽 슬롯의 아래 스킬만 적용\n- 해당 슬롯에 이미 해당 스킬이 있는 경우, 발동하지 않음</style>
   źródło: Passives.json :: dataList[id=1111507].desc
   EN: Upon entering the Encounter for the first time, gain [MiddleFatherSwordOneOutis]\n\n<style="highlight">Turn Start: At 0 [CountSkillMidOutis], gain [CountSkillMidOutis] corresponding to the unsealing stage\n- [MiddleFatherSwordOneOutis]: Gain 1 [CountSkillMidOutis]\n- [MiddleFatherSwordTwoOutis]: Gain 2 [CountSkillMidOutis]\n- [MiddleFatherSwordThreeOutis]: Gain 2 [CountSkillMidOutis]\n\nWhen the following conditions are met, lose 1 [CountSkillMidOutis] (once per turn)\n- Upon using the "Stamp of Vengeance" Skill, lose 1 Stack (including "Stamp of Vengeance" activation via Counter)\n- At 6+ sum of Envy A-Reson, lose 1 Stack at Turn End\n\nAt 0 [CountSkillMidOutis] Stack, use "Time to Unpack!" as an Unopposed Attack at Skill End\n- Turn End: At 0 [CountSkillMidOutis] Stack, and if this unit failed to use "Time to Unpack!" in that turn, use "Time to Unpack!" at the next turn's Combat Start\n- While this unit's sword has [MiddleFatherSwordOneOutis], at less than 80% HP, use "Time to Unpack!" regardless of [CountSkillMidOutis] Stack\n\nAt 50%- HP, gain 3 [MiddleFatherGutsOutis] (once per Encounter)\n\nWhen Staggered for the first time in this Encounter, recover from Stagger at Turn End and gain 15 [ResentmentSpiderOutis] (excluding forced Staggers)\n\nTurn Start: At 15 [ResentmentSpiderOutis], replace a Base Skill on this unit's Dashboard with "Stamp of Vengeance" or "Complete and Total Extermination" (3 times per Encounter)\n- Applies only on the Skill on the leftmost Slot's bottom row on the Dashboard\n- This effect does not activate if either "Stamp of Vengeance" or "Complete and Total Extermination" is already in the affected Slot</style>
   PL: Przy pierwszym wejściu na scenę zyskuje [MiddleFatherSwordOneOutis]\n\n<style="highlight">Na początku tury, przy 0 stosów [CountSkillMidOutis], zyskuje [CountSkillMidOutis] według etapu odpięczętowania\n- [MiddleFatherSwordOneOutis]: zyskuje 1 stos [CountSkillMidOutis]\n- [MiddleFatherSwordTwoOutis]: zyskuje 2 stosy [CountSkillMidOutis]\n- [MiddleFatherSwordThreeOutis]: zyskuje 2 stosy [CountSkillMidOutis]\n\nPo spełnieniu poniższych warunków traci 1 stos [CountSkillMidOutis] (1 raz na turę)\n- Przy użyciu Umiejętności „Pieczątka Zemsty” (łącznie z uruchomieniem przez Kontrę)\n- Przy sumie Pełnych Rezonansów Zazdrości 6 lub wyższej traci 1 stos na koniec tury\n\nPrzy 0 stosów [CountSkillMidOutis] stosuje „Czas Rozpakować!” jako atak nieoparty na koniec Umiejętności\n- Na koniec tury, przy 0 stosów [CountSkillMidOutis], jeżeli nie użyła „Czas Rozpakować!” w tej turze, stosuje tę Umiejętność na początku walki następnej tury\n- Gdy miecz ma stan [MiddleFatherSwordOneOutis], przy HP poniżej 80% stosuje tę Umiejętność niezależnie od stosów [CountSkillMidOutis]\n\nPrzy HP 50% lub niższym zyskuje 3 [MiddleFatherGutsOutis] (1 raz na spotkanie)\n\nPrzy pierwszym Przełamaniu w tym spotkaniu dochodzi z Przełamania na koniec tury i zyskuje 15 [ResentmentSpiderOutis] (z wyłączeniem wymuszonego Przełamania)\n\nNa początku tury, przy 15 [ResentmentSpiderOutis], zamienia jedną podstawową Umiejętność na panelu na „Pieczątkę Zemsty” albo „Całkowitą Zagładę” (3 razy na spotkanie)\n- Dotyczy wyłącznie dolnej Umiejętności lewego slotu na panelu\n- Nie uruchamia się, jeżeli w danym slocie znajduje się już któraś z tych Umiejętności</style>

90. [AI · desc] 스테이지에 첫 등장 시, [MiddleFatherSwordOneOutis] 얻음\n\n<style="highlight">각 검의 단계 효과를 얻으면, [CountSkillMidOutis]를 아래 수치에 맞게 얻음\n- [MiddleFatherSwordOneOutis]: 1\n- [MiddleFatherSwordTwoOutis]: 2\n- [MiddleFatherSwordThreeOutis]: 2\n\n아래 조건 만족 시 [CountSkillMidOutis] 1 감소 (턴당 1회)\n- ‘<noparse>원한</noparse> 스탬핑’ 스킬 사용 시 (반격으로 발동 포함)\n- 질투 완전 공명 수의 합이 6 이상이면, 해당 턴 종료 시\n\n[CountSkillMidOutis]가 0이면, 자신의 스킬 종료 시 ‘포장을 뜯어볼까’로 일방 공격함\n- 턴 종료 시 [CountSkillMidOutis]가 0이고, 해당 턴에 ‘포장을 뜯어볼까’를 사용하지 못했으면, 다음 턴 전투 시작 시 해당 스킬 사용\n- 자신의 검이 [MiddleFatherSwordOneOutis] 상태일 때, 자신의 체력이 80% 미만이면, [CountSkillMidOutis]와 상<noparse>관</noparse> 없이 해당 스킬 사용\n\n자신의 체력이 50% 이하면, [MiddleFatherGutsOutis] 3 얻음 (전투당 1회)\n\n전투에서 처음으로 흐트러지면, 턴 종료 시 흐트러짐을 해제하고 [ResentmentSpiderOutis]을 15 얻음 (강제 흐트러짐 제외)\n\n턴 시작 시 자신의 [ResentmentSpiderOutis]이 15면, 자신의 조작 슬롯의 기본 스킬 하나를 ‘<noparse>원한</noparse> 스탬핑’ 또는 ‘즉결처형’으로 변경 (전투당 3회)\n- 가장 왼쪽 슬롯의 아래 스킬만 적용\n- 해당 슬롯에 이미 해당 스킬이 있는 경우, 발동하지 않음</style>
   źródło: Passives.json :: dataList[id=1111513].desc
   EN: Upon entering the Encounter for the first time, gain [MiddleFatherSwordOneOutis]\n\n<style="highlight">When each Seal is removed from the sword, gain [CountSkillMidOutis] corresponding to the unsealing stage\n- [MiddleFatherSwordOneOutis]: Gain 1 [CountSkillMidOutis]\n- [MiddleFatherSwordTwoOutis]: Gain 2 [CountSkillMidOutis]\n- [MiddleFatherSwordThreeOutis]: Gain 2 [CountSkillMidOutis]\n\nWhen the following conditions are met, lose 1 [CountSkillMidOutis] (once per turn)\n- Upon using the "Stamp of Vengeance" Skill, lose 1 Stack (including "Stamp of Vengeance" activation via Counter)\n- At 6+ sum of Envy A-Reson, lose 1 Stack at Turn End\n\nAt 0 [CountSkillMidOutis] Stack, use "Time to Unpack!" as an Unopposed Attack at Skill End\n- Turn End: At 0 [CountSkillMidOutis] Stack, and if this unit failed to use "Time to Unpack!" in that turn, use "Time to Unpack!" at the next turn's Combat Start\n- While this unit's sword has [MiddleFatherSwordOneOutis], at less than 80% HP, use "Time to Unpack!" regardless of [CountSkillMidOutis] Stack\n\nAt 50%- HP, gain 3 [MiddleFatherGutsOutis] (once per Encounter)\n\nWhen Staggered for the first time in this Encounter, recover from Stagger at Turn End and gain 15 [ResentmentSpiderOutis] (excluding forced Staggers)\n\nTurn Start: At 15 [ResentmentSpiderOutis], replace a Base Skill on this unit's Dashboard with "Stamp of Vengeance" or "Complete and Total Extermination" (3 times per Encounter)\n- Applies only on the Skill on the leftmost Slot's bottom row on the Dashboard\n- This effect does not activate if either "Stamp of Vengeance" or "Complete and Total Extermination" is already in the affected Slot</style>
   PL: Przy pierwszym wejściu na scenę zyskuje [MiddleFatherSwordOneOutis]\n\n<style="highlight">Po zdjęciu każdej pieczęci z miecza zyskuje [CountSkillMidOutis] według etapu odpięczętowania\n- [MiddleFatherSwordOneOutis]: zyskuje 1 stos [CountSkillMidOutis]\n- [MiddleFatherSwordTwoOutis]: zyskuje 2 stosy [CountSkillMidOutis]\n- [MiddleFatherSwordThreeOutis]: zyskuje 2 stosy [CountSkillMidOutis]\n\nPo spełnieniu poniższych warunków traci 1 stos [CountSkillMidOutis] (1 raz na turę)\n- Przy użyciu Umiejętności „Pieczątka Zemsty” (łącznie z uruchomieniem przez Kontrę)\n- Przy sumie Pełnych Rezonansów Zazdrości 6 lub wyższej traci 1 stos na koniec tury\n\nPrzy 0 stosów [CountSkillMidOutis] stosuje „Czas Rozpakować!” jako atak nieoparty na koniec Umiejętności\n- Na koniec tury, przy 0 stosów [CountSkillMidOutis], jeżeli nie użyła „Czas Rozpakować!” w tej turze, stosuje tę Umiejętność na początku walki następnej tury\n- Gdy miecz ma stan [MiddleFatherSwordOneOutis], przy HP poniżej 80% stosuje tę Umiejętność niezależnie od stosów [CountSkillMidOutis]\n\nPrzy HP 50% lub niższym zyskuje 3 [MiddleFatherGutsOutis] (1 raz na spotkanie)\n\nPrzy pierwszym Przełamaniu w tym spotkaniu dochodzi z Przełamania na koniec tury i zyskuje 15 [ResentmentSpiderOutis] (z wyłączeniem wymuszonego Przełamania)\n\nNa początku tury, przy 15 [ResentmentSpiderOutis], zamienia jedną podstawową Umiejętność na panelu na „Pieczątkę Zemsty” albo „Całkowitą Zagładę” (3 razy na spotkanie)\n- Dotyczy wyłącznie dolnej Umiejętności lewego slotu na panelu\n- Nie uruchamia się, jeżeli w danym slocie znajduje się już któraś z tych Umiejętności</style>

91. [AI · desc] 자신의 스킬로 가하는 [VibrationExplosion]의 흐트러짐 피해량 +10%\n전투 시작시 [PenetrateResultUp], [PenetrateDamageUp] 1 얻음
   źródło: Passives.json :: dataList[id=1111601].desc
   EN: Increase the Stagger Threshold raise by +10% for [VibrationExplosion] triggered by this unit's Skills\nCombat Start: Gain 1 [PenetrateResultUp] and 1 [PenetrateDamageUp]
   PL: Zwiększa Podniesienie Progu Przełamania przez [VibrationExplosion] wywoływane jej Umiejętnościami o +10%\nNa początku walki zyskuje 1 [PenetrateResultUp] i 1 [PenetrateDamageUp]

92. [AI · desc] 자신이 이번 전투에서 소모한 [FirePunchFuel], [FirePunchFuelOverheated]당 피해량 +0.2% (최대 40%)\n- 메인 타겟이 <혈귀>, <피주머니>거나, 대상의 [Combustion]과 [Combustion] 횟수의 합이 30 이상이면, 대신 피해량 +0.3% (최대 60%)\n\n[FirePunchFuel], [FirePunchFuelOverheated]가 1 이상일 때, [Combustion]이 부여된 적을 흐트러짐 상태로 만들거나 처치하면 [Combustion]이 없거나 [Combustion] 횟수가 가장 낮은 무작위 적 2명의 [Combustion] 횟수 2 증가 (턴 당 1 회)\n- 집중 전투인 경우 부위에 부여
   źródło: Passives.json :: dataList[id=1121101].desc
   EN: Deal +0.2% damage for every [FirePunchFuel] and [FirePunchFuelOverheated] this unit consumed in this Encounter (max 40%)\n- If the main target is a <Bloodfiend>, <Bloodbag>, or if they have 30+ ([Combustion] + [Combustion] Count), deal +0.3% damage instead (max 60%)\n\nAt 1+ [FirePunchFuel] or [FirePunchFuelOverheated], if this unit Staggers or defeats enemies that have [Combustion], inflict +2 [Combustion] Count against 2 random enemies that do not have [Combustion] or has the least [Combustion] Count (once per turn)\n- For Focused Encounters, on Parts
   PL: Zadaje +0.2% obrażeń za każde [FirePunchFuel] i [FirePunchFuelOverheated] zużyte w tym spotkaniu (maks. 40%)\n- Jeżeli główny cel jest <Krwiożercą>, <Wornikiem Krwi> albo ma 30+ (suma [Combustion] i Licznika [Combustion]), zadaje zamiast tego +0.3% obrażeń (maks. 60%)\n\nPrzy 1+ [FirePunchFuel] lub [FirePunchFuelOverheated], gdy Przełamuje albo pokonuje wrogów posiadających [Combustion], zwiększa Licznik [Combustion] o 2 u 2 losowych wrogów bez [Combustion] albo z najniższym Licznikiem [Combustion] (1 raz na turę)\n- W walkach skupionych Party nakłada na Party

93. [AI · desc] 자신이 적 처치 또는 부위 파괴 시, 다음 턴에 [PenetrateResultUp] 2 얻음 (턴당 1회)\n\n기본 공격 스킬 사용 시 대상의 속도가 자신보다 느리면 속도 차이 2당, 대상에게 [Disarming] 1 부여 (턴당 최대 2)\n\n아군이 적에게 기본 공격 스킬 종료 시 적(본체)의 체력이 20% 이하인 경우, 대상에게 ‘메르체’ 사용 (턴당 1회)\n- 공격 종료 시 생존한 적이 1명이면, 대상이 흐트러짐 상태일 때에도 발동
   źródło: Passives.json :: dataList[id=1121311].desc
   EN: When this unit kills an enemy or breaks a Part, gain 2 [PenetrateResultUp] next turn (once per turn)\n\nWhen using a Base Attack Skill, if this unit's Speed is faster than the target's, inflict [Disarming] on the target for every 2 Speed difference (max 2 per turn)\n\nAfter ally Attack using Base Attack Skills, if the enemy(Core) has 20%- HP, use 'Mercé' on the target (once per turn)\n- If there is only 1 surviving enemy after an attack, this Passive also activates when the target is Staggered
   PL: Przy pokonaniu wroga albo zniszczeniu Party zyskuje 2 [PenetrateResultUp] w następnej turze (1 raz na turę)\n\nPrzy użyciu podstawowej Umiejętności ataku, jeżeli Szybkość celu jest niższa, nakłada 1 [Disarming] na cel za każde 2 różnicy Szybkości (maks. 2 na turę)\n\nNa koniec ataku podstawową Umiejętnością sojusznika, jeżeli wróg (Rdzeń) ma 20% HP lub mniej, stosuje „Mercé” na celu (1 raz na turę)\n- Jeżeli po ataku przeżył tylko 1 wróg, ta pasywka uruchamia się także wtedy, gdy cel jest Przełamany

94. [AI · desc] 전투 시작 시 <style="highlight">우울 공명 2당,</style> [LanternGregBigBird] 1 얻음 <style="highlight">(최대 3)</style>\n\n전투 시작 시 [DelusionGregBigBird]이 부여된 적이 있으면, 정신력 <style="highlight">5</style> 회복\n\n턴 종료 시 아래 조건에 포함되지 않은 아군 중 편성 순서가 가장 빠른 아군에게 다음 턴에 [ObedienceGregBigBird] 부여\n- 자기 자신\n- [ObedienceGregBigBird]을 보유한 아군\n- 패닉/침식 등의 정신력 회복이 불가능한 아군
   źródło: Passives.json :: dataList[id=1121411].desc
   EN: Combat Start: Gain 1 [LanternGregBigBird] <style="highlight">for every 2 Gloom Reson. (max 3)</style>\n\nCombat Start: If an enemy has [DelusionGregBigBird], heal <style="highlight">5</style> SP\n\nTurn End: Apply [ObedienceGregBigBird] next turn to the ally with the earliest Deployment order among those that do not fit the following conditions:\n- Is this unit\n- Is an ally that has [ObedienceGregBigBird]\n- Is an ally that cannot heal SP due to conditions such as Panic or Corrosion
   PL: Na początku walki zyskuje 1 [LanternGregBigBird] <style="highlight">za każde 2 Rezonansu Przygnębienia (maks. 3)</style>\n\nNa początku walki odzyskuje <style="highlight">5</style> Poczytalności, jeżeli istnieje wróg z [DelusionGregBigBird]\n\nNa koniec tury nakłada [ObedienceGregBigBird] w następnej turze na sojusznika z najwcześniejszą kolejnością Przydziału, który nie spełnia poniższych warunków:\n- Jest tą jednostką\n- Jest sojusznikiem posiadającym [ObedienceGregBigBird]\n- Jest sojusznikiem, który nie może odzyskiwać Poczytalności przez stany takie jak Panika lub Korozja

95. [AI · desc] 전투 시작 시, 자신의 [Charge] 횟수 5 증가 (전투당 1회)\n\n전투 종료 시 자신의 [Charge] 횟수가 12를 초과하면,\n초과한 [Charge] 횟수를 최대 8까지 소모하고 이 효과로 소모한 수치의 절반만큼 아군 1명의 [Charge] 횟수 증가 (아군 [Charge] 횟수 최소 1 증가, 소수점 버림)\n- 자신보다 편성 순서가 빠른 아군 중 [Charge] 횟수가 낮은 아군에게 우선 적용\n- 전장에 자신보다 편성 순서가 빠른 아군이 없거나 자신의 [Charge]이 3 이상이면, 이 효과가 비활성화\n\n우울 또는 질투 공명이 3 이상이면,\n다음 턴에 자신보다 편성 순서가 빠른 아군의 [Charge] 횟수 2 증가\n- 편성 순으로 (우울, 질투 중 높은 공명 수-2)명에게 효과 적용 (최대 3명)\n- 자신의 [Charge]이 3 이상이면, 대신 아군의 [Charge] 횟수 4 증가\n- 전장에 자신보다 편성 순서가 빠른 아군이 없으면, 대신 자신의 [Charge] 횟수 4 증가
   źródło: Passives.json :: dataList[id=1121501].desc
   EN: Combat Start: Gain +5 [Charge] Count (once per Encounter)\n\nCombat End: At more than 12 [Charge] Count, consume excess [Charge] Count up to 8 and apply +(half of [Charge] Count consumed due to this effect) [Charge] Count on an ally (min 1, rounded down)\n- This effect prioritizes the ally that has the lowest [Charge] Count among allies with earlier Deployment order than this unit\n- If there are no allies with earlier Deployment order than this unit on the battlefield, or if this unit has 3+ [Charge], deactivate this effect\n\nAt 3+ Gloom or Envy Reson., apply +2 [Charge] Count next turn on allies with earlier Deployment order than this unit\n- Applies on (Higher Reson. between Gloom and Envy - 2) allies, in Deployment order (max 3 allies)\n- At 3+ [Charge], apply +4 [Charge] Count on allies instead\n- If there are no allies with earlier Deployment order than this unit on the battlefield, gain +4 [Charge] Count instead
   PL: Na początku walki zyskuje +5 Licznika [Charge] (1 raz na spotkanie)\n\nNa koniec walki, przy ponad 12 Licznika [Charge], zużywa nadmiarowe Liczniki [Charge] do 8 i zwiększa Licznik [Charge] 1 sojusznika o połowę zużytych z tego efektu Liczników (min. 1, zaokrąglone w dół)\n- Ten efekt najpierw wybiera sojusznika z najniższym Licznikiem [Charge] spośród sojuszników z wcześniejszą kolejnością Przydziału\n- Jeżeli na polu nie ma sojuszników z wcześniejszą kolejnością Przydziału albo ma 3+ [Charge], ten efekt jest nieaktywny\n\nPrzy Rezonansie Przygnębienia lub Zazdrości 3+, zwiększa Licznik [Charge] sojuszników z wcześniejszą kolejnością Przydziału o 2 w następnej turze\n- Nakłada w kolejności Przydziału na (wyższy Rezonans spośród Przygnębienia i Zazdrości - 2) sojuszników (maks. 3)\n- Przy 3+ [Charge] zamiast tego zwiększa Licznik [Charge] sojuszników o 4\n- Jeżeli na polu nie ma sojuszników z wcześniejszą kolejnością Przydziału, zamiast tego zwiększa własny Licznik [Charge] o 4

96. [AI · desc] 전투 시작 시, 자신의 [Charge] 횟수 <style="highlight">10</style> 증가 (전투당 1회)\n\n전투 종료 시 자신의 [Charge] 횟수가 12를 초과하면,\n초과한 [Charge] 횟수를 최대 8까지 소모하고 이 효과로 소모한 수치의 절반만큼 아군 1명의 [Charge] 횟수 증가 <style="highlight">(소수점 올림)</style>\n- 자신보다 편성 순서가 빠른 아군 중 [Charge] 횟수가 낮은 아군에게 우선 적용\n- 전장에 자신보다 편성 순서가 빠른 아군이 없거나 자신의 [Charge]이 3 이상이면, 이 효과가 비활성화\n\n우울 또는 질투 공명이 <style="highlight">2</style> 이상이면,\n다음 턴에 자신보다 편성 순서가 빠른 아군의 [Charge] 횟수 2 증가\n- 편성 순으로 (우울, 질투 중 높은 공명 수-<style="highlight">1</style>)명에게 효과 적용 (최대 3명)\n- 자신의 [Charge]이 3 이상이면, 대신 아군의 [Charge] 횟수 4 증가\n- 전장에 자신보다 편성 순서가 빠른 아군이 없으면, 대신 자신의 [Charge] 횟수 4 증가
   źródło: Passives.json :: dataList[id=1121511].desc
   EN: Combat Start: Gain +<style="highlight">10</style> [Charge] Count (once per Encounter)\n\nCombat End: At more than 12 [Charge] Count, consume excess [Charge] Count up to 8 and apply +(half of [Charge] Count consumed due to this effect) [Charge] Count on an ally <style="highlight">(rounded up)</style>\n- This effect prioritizes the ally that has the lowest [Charge] Count among allies with earlier Deployment order than this unit\n- If there are no allies with earlier Deployment order than this unit on the battlefield, or if this unit has 3+ [Charge], deactivate this effect\n\nAt <style="highlight">2</style>+ Gloom or Envy Reson., apply +2 [Charge] Count next turn on allies with earlier Deployment order than this unit\n- Applies on (Higher Reson. between Gloom and Envy - <style="highlight">1</style>) allies, in Deployment order (max 3 allies)\n- At 3+ [Charge], apply +4 [Charge] Count on allies instead\n- If there are no allies with earlier Deployment order than this unit on the battlefield, gain +4 [Charge] Count instead
   PL: Na początku walki zyskuje +<style="highlight">10</style> Licznika [Charge] (1 raz na spotkanie)\n\nNa koniec walki, przy ponad 12 Licznika [Charge], zużywa nadmiarowe Liczniki [Charge] do 8 i zwiększa Licznik [Charge] 1 sojusznika o połowę zużytych z tego efektu Liczników <style="highlight">(zaokrąglone w górę)</style>\n- Ten efekt najpierw wybiera sojusznika z najniższym Licznikiem [Charge] spośród sojuszników z wcześniejszą kolejnością Przydziału\n- Jeżeli na polu nie ma sojuszników z wcześniejszą kolejnością Przydziału albo ma 3+ [Charge], ten efekt jest nieaktywny\n\nPrzy Rezonansie Przygnębienia lub Zazdrości <style="highlight">2</style>+, zwiększa Licznik [Charge] sojuszników z wcześniejszą kolejnością Przydziału o 2 w następnej turze\n- Nakłada w kolejności Przydziału na (wyższy Rezonans spośród Przygnębienia i Zazdrości - <style="highlight">1</style>) sojuszników (maks. 3)\n- Przy 3+ [Charge] zamiast tego zwiększa Licznik [Charge] sojuszników o 4\n- Jeżeli na polu nie ma sojuszników z wcześniejszą kolejnością Przydziału, zamiast tego zwiększa własny Licznik [Charge] o 4

97. [AI · desc] 자신 이외의 새벽 사무소[TabExplain] 소속 인격이 다음 조건 만족 시, 새벽 사무소[TabExplain] 대표 그레고르가 대상 적에게 ‘여명의 섬광’ 사용 (인격별 턴당 1회)\n- 기본 스킬 공격 종료 시 적중한 적이 흐트러졌을 때, 대상에게 사용\n(해당 스킬 공격 시작 전 이미 흐트러짐 상태였으면 발동하지 않음)\n- 새벽 사무소[TabExplain] 해결사 파우스트의 ‘사출’, ‘사출-정오’, ‘정오의 해체’ 또는 새벽 사무소[TabExplain] 해결사 싱클레어의 ‘낙인’, ‘타오르는 일격’ 공격 종료 시, 적중한 적에게 사용 (흐트러진 대상 우선)\n\n새벽 사무소[TabExplain] 해결사 싱클레어가 전장에 있으면, 새벽 사무소[TabExplain] 대표 그레고르가 사용하는 기본 스킬의 추가된 코인 적중 시 대상 적의 [Combustion] 위력만큼 분노 피해를 추가로 입힘 (최대 10, 턴당 최대 20)\n- [Combustion]이 발동한 것으로 취급
   źródło: Passives.json :: dataList[id=1121601].desc
   EN: When other Dawn Office[TabExplain] Identities meet the following conditions, Dawn Office[TabExplain] Rep Gregor uses the "Flash of Sunup" Skill against the targeted enemy (once per turn per Identity)\n- At Base Skill Attack End: If the enemy that was hit is Staggered, use "Flash of Sunup" against said enemy\n(Does not activate if the said enemy was already Staggered Before Attack of the said Skill)\n- At Attack End of the following Skills, use "Flash of Sunup" on the enemy they hit (prioritizes Staggered targets):\n  · Dawn Office[TabExplain] Fixer Faust's "Eject", "Eject - High Noon[TabExplain]", and "Dismemberment at High Noon[TabExplain]"\n  · Dawn Office[TabExplain] Fixer Sinclair's "Stigmatize" and "Blazing[TabExplain] Strike"\n\nIf Dawn Office[TabExplain] Fixer Sinclair is on the field: On Hit using Coins added to Dawn Office[TabExplain] Rep Gregor's Base Skills, deal additional Wrath damage equal to [Combustion] on targeted enemy (max 10; max 20 per turn)\n- Counts as activating [Combustion]
   PL: Gdy inne Tożsamości Biura Świtu[TabExplain] spełnią poniższe warunki, Biuro Świtu[TabExplain] Rep Gregor stosuje Umiejętność „Błysk Świtu” przeciwko wskazanemu wrogowi (1 raz na turę na Tożsamość)\n- Na koniec ataku podstawową Umiejętnością: jeżeli trafiony wróg został Przełamany, stosuje „Błysk Świtu” przeciwko temu wrogowi\n(nie uruchamia się, jeżeli ten wróg był już Przełamany przed rozpoczęciem ataku tej Umiejętności)\n- Na koniec ataku Umiejętnościami „Wyrzut”, „Wyrzut - Zenit[TabExplain]” i „Rozczłonkowanie w Południe[TabExplain]” Biura Świtu[TabExplain] Fikser Faust albo „Stygmatyzacja” i „Płonący[TabExplain] Cios” Biura Świtu[TabExplain] Fikser Sinclair stosuje „Błysk Świtu” na trafionym wrogu (najpierw Przełamani)\n\nJeżeli Biuro Świtu[TabExplain] Fikser Sinclair jest na polu bitwy, przy trafieniu dodatkową monetą podstawowych Umiejętności Biura Świtu[TabExplain] Rep Gregor zadaje dodatkowo obrażenia Gniewu równe Mocy [Combustion] wskazanego wroga (maks. 10, maks. 20 na turę)\n- Traktowane jako uruchomienie [Combustion]

98. [AI · desc] 스테이지 첫 등장 시 [StigmaWorkshopHandStep1] 0 얻음\n\n[Combustion] 피해로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음\n[Combustion] 효과로 받는 피해량 -50% (소수점 버림)\n- 체력이 50% 미만이면 효과가 강화되어, [Combustion] 효과로 받는 피해량 -75% (소수점 버림)
   źródło: Passives.json :: dataList[id=1121602].desc
   EN: Upon entering the Encounter for the first time, gain 0 [StigmaWorkshopHandStep1]\n\nCannot be Staggered or fall below 1 HP due to [Combustion] damage\nTake -50% damage from [Combustion] effects (rounded down)\n- At less than 50% HP, take -75% damage from [Combustion] effects instead (rounded down)
   PL: Przy pierwszym wejściu na scenę zyskuje 0 stosów [StigmaWorkshopHandStep1]\n\nNie może zostać Przełamana obrażeniami [Combustion] ani stracić HP poniżej 1 przez obrażenia [Combustion]\nOtrzymuje -50% obrażeń z efektów [Combustion] (zaokrąglone w dół)\n- Przy HP poniżej 50% efekt wzmacnia się: otrzymuje -75% obrażeń z efektów [Combustion] (zaokrąglone w dół)

99. [AI · desc] 자신에게 [DawnLight]가 있을 때, 기본 공격 스킬 적중시 [StigmaWorkshopHandStep1] 2 얻음\n\n자신 이외의 새벽 사무소[TabExplain] 소속 인격이 다음 조건 만족 시, 새벽 사무소[TabExplain] 대표 그레고르가 대상 적에게 ‘여명의 섬광’ 사용 (인격별 턴당 1회)\n- 기본 스킬 공격 종료 시 적중한 적이 흐트러졌을 때, 대상에게 사용\n(해당 스킬 공격 시작 전 이미 흐트러짐 상태였으면 발동하지 않음)\n- 새벽 사무소[TabExplain] 해결사 파우스트의 ‘사출’, ‘사출-정오’, ‘정오의 해체’ 또는 새벽 사무소[TabExplain] 해결사 싱클레어의 ‘낙인’, ‘타오르는 일격’ 공격 종료 시, 적중한 적에게 사용 (흐트러진 대상 우선)\n\n새벽 사무소[TabExplain] 해결사 싱클레어가 전장에 있으면, 새벽 사무소[TabExplain] 대표 그레고르가 사용하는 기본 스킬의 추가된 코인 적중 시 대상 적의 [Combustion] 위력만큼 분노 피해를 추가로 입힘 (최대 10, 턴당 최대 20)\n- [Combustion]이 발동한 것으로 취급
   źródło: Passives.json :: dataList[id=1121611].desc
   EN: When this unit has [DawnLight], gain 2 [StigmaWorkshopHandStep1] On Hit using Base Attack Skills\n\nWhen other Dawn Office[TabExplain] Identities meet the following conditions, Dawn Office[TabExplain] Rep Gregor uses the "Flash of Sunup" Skill against the targeted enemy (once per turn per Identity)\n- At Base Skill Attack End: If the enemy that was hit is Staggered, use "Flash of Sunup" against said enemy\n(Does not activate if the said enemy was already Staggered Before Attack of the said Skill)\n- At Attack End of the following Skills, use "Flash of Sunup" on the enemy they hit (prioritizes Staggered targets):\n  · Dawn Office[TabExplain] Fixer Faust's "Eject", "Eject - High Noon[TabExplain]", and "Dismemberment at High Noon[TabExplain]"\n  · Dawn Office[TabExplain] Fixer Sinclair's "Stigmatize" and "Blazing[TabExplain] Strike"\n\nIf Dawn Office[TabExplain] Fixer Sinclair is on the field: On Hit using Coins added to Dawn Office[TabExplain] Rep Gregor's Base Skills, deal additional Wrath damage equal to [Combustion] on the targeted enemy (max 10; max 20 per turn)\n- Counts as activating [Combustion]
   PL: Posiadając [DawnLight], przy trafieniu podstawową Umiejętnością ataku zyskuje 2 stosy [StigmaWorkshopHandStep1]\n\nGdy inne Tożsamości Biura Świtu[TabExplain] spełnią poniższe warunki, Biuro Świtu[TabExplain] Rep Gregor stosuje Umiejętność „Błysk Świtu” przeciwko wskazanemu wrogowi (1 raz na turę na Tożsamość)\n- Na koniec ataku podstawową Umiejętnością: jeżeli trafiony wróg został Przełamany, stosuje „Błysk Świtu” przeciwko temu wrogowi\n(nie uruchamia się, jeżeli ten wróg był już Przełamany przed rozpoczęciem ataku tej Umiejętności)\n- Na koniec ataku Umiejętnościami „Wyrzut”, „Wyrzut - Zenit[TabExplain]” i „Rozczłonkowanie w Południe[TabExplain]” Biura Świtu[TabExplain] Fikser Faust albo „Stygmatyzacja” i „Płonący[TabExplain] Cios” Biura Świtu[TabExplain] Fikser Sinclair stosuje „Błysk Świtu” na trafionym wrogu (najpierw Przełamani)\n\nJeżeli Biuro Świtu[TabExplain] Fikser Sinclair jest na polu bitwy, przy trafieniu dodatkową monetą podstawowych Umiejętności Biura Świtu[TabExplain] Rep Gregor zadaje dodatkowo obrażenia Gniewu równe Mocy [Combustion] wskazanego wroga (maks. 10, maks. 20 na turę)\n- Traktowane jako uruchomienie [Combustion]

100. [AI · desc] 자신의 기본 스킬의 체력 감소 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음 (체력이 1인 경우, 기본 스킬 효과중 체력 소모로 발동되는 효과를 적용 받을 수 있음)\n\n[RougeGregLink]을 보유한 아군이 적에게 사용한 색욕 속성 스킬의 공격 종료 시, 해당 공격의 메인 타겟에게 ‘자아내기’ 스킬 사용 (턴당 1회)\n- 메인 타겟이 사망했으면, 무작위 적에게 사용\n- 이 효과로 ‘자아내기’ 스킬 사용 시, [RougeGregWarmUp] 1 얻음
   źródło: Passives.json :: dataList[id=1121703].desc
   EN: HP consumption effects from this unit's Base Skills do not Stagger or reduce this unit's HP below 1 (At 1 HP, Base Skill effects that consume HP will be activated for free)\n\nAt Attack End of Lust Skill used against an enemy by the ally that has [RougeGregLink], this unit uses the "Draw Forth the Thread" Skill against the main target of the said attack (once per turn)\n- If the main target is already defeated, the "Draw Forth the Thread" Skill is used against a random enemy\n- When using the "Draw Forth the Thread" Skill due to this effect, gain 1 [RougeGregWarmUp]
   PL: Efekty zużywające HP z jej podstawowych Umiejętności nie Przełamują jej ani nie obniżają HP poniżej 1 (przy 1 HP efekty podstawowych Umiejętności zużywające HP uruchamiają się bez zużycia)\n\nNa koniec ataku Umiejętnością Żądzy użytej na wrogu przez sojusznika posiadającego [RougeGregLink] stosuje Umiejętność „Wyciągnięcie Nići” na głównym celu tego ataku (1 raz na turę)\n- Jeżeli główny cel już zginął, stosuje „Wyciągnięcie Nići” na losowym wrogu\n- Stosując „Wyciągnięcie Nići” tym efektem zyskuje 1 [RougeGregWarmUp]

101. [AI · desc] [RougeThreeCocoon] 패턴\n\n보유한 [RougeThreeNormal]을 제거하고 [RougeThreeCocoon] 1, [RougeThreeCocoonShield] 500 얻음\n\n<color=#ff6000><mark=#ff000040><b><u>피격 시, [RougeThreeCocoonHit]을 얻음</u></b></mark></color>\n[RougeThreeCocoonShield]이 0이 되거나 [RougeThreeCocoon]이 3이 되면 정신력이 20 감소하고 턴 종료. 다음 턴에 [RougeThreeNormal] 패턴으로 변경되고 이번 전투 동안 [AttackDmgUp] 1 얻음 (흐트러짐 상태였으면 흐트러짐 상태를 해제)
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=146602].desc
   EN: [RougeThreeCocoon] Pattern\n\nRemove [RougeThreeNormal] on self. Gain 1 [RougeThreeCocoon] and 500 [RougeThreeCocoonShield]\n\n<color=#ff6000><mark=#ff000040><b><u>When hit, gain [RougeThreeCocoonHit]</u></b></mark></color>\nAt 0 [RougeThreeCocoonShield] or 3 [RougeThreeCocoon], lose 20 SP and end the turn. Then, enter [RougeThreeNormal] pattern next turn and gain 1 [AttackDmgUp] for the rest of this Encounter (if this unit is Staggered, recover from Stagger)
   PL: wzorzec [RougeThreeCocoon]\n\nusuwa [RougeThreeNormal] z tej jednostki. Zyskuje 1 [RougeThreeCocoon] i 500 [RougeThreeCocoonShield]\n\n<color=#ff6000><mark=#ff000040><b><u>przy trafieniu zyskuje [RougeThreeCocoonHit]</u></b></mark></color>\nprzy 0 [RougeThreeCocoonShield] lub 3 [RougeThreeCocoon] traci 20 SP i kończy turę. Następnie wchodzi w następnej turze we wzorzec [RougeThreeNormal] i na resztę tej walki zyskuje 1 [AttackDmgUp] (jeżeli ta jednostka jest Przełamana, dochodzi do siebie)

102. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[SapsareeCooking] 보유 시, 턴의 마지막 순서에 ‘앗! 제 식사시간인거예요’ 스킬 사용</u></b></mark></color>\n(자신을 제외한 모든 대상이 사망했거나, 흐트러짐 상태에서는 발동하지 않음)\n턴 종료 시 ‘앗! 제 식사시간인거예요’ 스킬을 사용하지 못했다면, [SapsareeHungry] 1 얻음
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=147402].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>If this unit has [SapsareeCooking], use the "Aah! I'm on lunch break, you hear?" Skill at the very end of the turn</u></b></mark></color>\n(does not activate if all other targets are defeated, or if this unit is Staggered)\nTurn End: If this unit failed to use the "Aah! I'm on lunch break, you hear?" Skill, gain 1 [SapsareeHungry]
   PL: <color=#ff6000><mark=#ff000040><b><u>jeżeli ta jednostka ma [SapsareeCooking], używa na samym końcu tury Umiejętności „Aah! I'm on lunch break, you hear?”</u></b></mark></color>\n(nie uruchamia się, jeżeli wszystkie inne cele zostały pokonane albo ta jednostka jest Przełamana)\nKoniec tury: jeżeli ta jednostka nie użyła Umiejętności „Aah! I'm on lunch break, you hear?”, zyskuje 1 [SapsareeHungry]

103. [AI · desc] 4턴마다 강력한 탐식 스킬 사용\n(흐트러짐으로 발동되지 못한 경우, 다음 턴에 발동)\n- 턴 종료 시 [SapsareeYammi]가 5 이상이면, 다음 턴에 강력한 탐식 스킬 사용\n\n턴 종료 시 [SapsareeHungry]가 3 이상이면, 다음 턴에 강력한 분노 스킬 사용
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=147403].desc
   EN: Use a powerful Gluttony Skill every 4 turns\n(If this effect could not be activated due to Stagger, activate it next turn)\n- Turn End: At 5+ [SapsareeYammi], use a powerful Gluttony Skill next turn\n\nTurn End: At 3+ [SapsareeHungry], use a powerful Wrath Skill next turn
   PL: co 4 tury używa potężnej Umiejętności Obżarstwa\n(jeżeli efekt nie mógł się uruchomić przez Przełamanie, uruchamia się w następnej turze)\n- Koniec tury: przy 5+ [SapsareeYammi] używa w następnej turze potężnej Umiejętności Obżarstwa\n\nKoniec tury: przy 3+ [SapsareeHungry] używa w następnej turze potężnej Umiejętności Gniewu

104. [AI · desc] 스테이지 시작 시, [NoirBindArmor] 3 얻음\n\n턴 시작 시, 자신의 최대 체력의 ([NoirBindArmor] 수치)%만큼 보호막 얻음 (흐트러진 경우 제외)
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=148201].desc
   EN: Encounter Start: Gain 3 [NoirBindArmor]\n\nTurn Start: Gain Shield equal to ([NoirBindArmor] Stack)% of this unit's max HP (unless Staggered)
   PL: Na początku etapu: zyskuje 3 [NoirBindArmor]\n\nPoczątek tury: zyskuje Tarczę równą (Stosy [NoirBindArmor])% Maks. HP tej jednostki (chyba że jest Przełamana)

105. [AI · desc] 스테이지 시작 시, [NoirSuit] 30 얻음\n\n턴 시작 시,\n- 자신의 최대 체력의 ([NoirSuit]/5)%만큼 보호막 얻음 (흐트러진 경우 제외)
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=148301].desc
   EN: Encounter Start: Gain 30 [NoirSuit]\n\nTurn Start: Gain Shield equal to ([NoirSuit] / 5)% of this unit's max HP (unless Staggered)
   PL: Na początku etapu: zyskuje 30 [NoirSuit]\n\nPoczątek tury: zyskuje Tarczę równą (Stosy [NoirSuit] / 5)% Maks. HP tej jednostki (chyba że jest Przełamana)

106. [AI · desc] 턴 시작 시 [Realisation]가 있으면, ‘원 킥’이 ‘원 킥 - 쿠튀르 뮐티플’로 적용됨\n\n[VibrationExplosion] 시, [VibrationExplosion]의 흐트러짐 피해량 +20%\n- 자신의 [ChargeNoir] 횟수가 12 이상이면, 대신 [VibrationExplosion] 시 자신의 [ChargeNoir] 횟수 1을\n소모하여 [VibrationExplosion]의 흐트러짐 피해량 +40% (대상별로 적용)\n\n[VibrationExplosion] 시 타겟에게 흐트러짐 구간이 없으면,\n자신의 [DefenseUp] 수치만큼 고정 피해를 입힘 (최대 20)
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=148303].desc
   EN: Turn Start: If this unit has [Realisation], activate "Single Kick" as "Single Kick - Couture Multiple" instead\n\nWhen triggering [VibrationExplosion], apply +20% to Stagger Threshold raised by [VibrationExplosion]\n- At 12+ [ChargeNoir] Count, when triggering [VibrationExplosion], consume 1 [ChargeNoir] Count on self and instead apply +40% to Stagger Threshold raised by [VibrationExplosion] (per-target)\n\nWhen triggering [VibrationExplosion], if target does not have a Stagger threshold, deal fixed damage equal to [DefenseUp] Stack on self (max 20)
   PL: Początek tury: jeżeli ta jednostka ma [Realisation], zamiast „Single Kick” stosuje „Single Kick - Couture Multiple”\n\nprzy wywołaniu [VibrationExplosion] podniesienie Progu Przełamania przez [VibrationExplosion] zwiększa się o 20%\n- przy 12+ Licznika [ChargeNoir] wywołując [VibrationExplosion] zużywa 1 Licznika [ChargeNoir] tej jednostki, a podniesienie Progu Przełamania przez [VibrationExplosion] zwiększa się zamiast tego o 40% (na każdego celu)\n\njeżeli przy wywołaniu [VibrationExplosion] cel nie ma Progu Przełamania, zadaje obrażenia stałe równe Stosom [DefenseUp] tej jednostki (maks. 20)

107. [AI · desc] 턴 시작 시 자신에게 [Gourmandise]가 없으며, <color=#ff6000><mark=#ff000040><b><u>자신의 [ChargeRouge] 횟수가 15 이상이면, [ChargeRouge] 횟수를 모두 소모하고 [Gourmandise] 얻음</u></b></mark></color>\n\n[Gourmandise]가 있는 상태에서 다음 효과 얻음\n- 스킬 사용 시 자신의 [Laceration] 횟수 3 증가\n- 스킬 적중 시 [Laceration] 1 얻음\n- 부위 피격 시 [BuffetSick] 1 얻음\n- 합 패배 시 [BuffetSick] 3 얻음\n- 대상 처치 시 대상의 [BloodyMucus]이 3 이상이면, 다음 턴에 '붉은 신의 뜯긴 살점' 생성\n- 전투 종료 시 [BloodyMucus]을 보유한 적 1명당 정신력 3 회복\n\n턴 종료 시 [Gourmandise] 효과가 소멸할 때, <color=#ff6000><mark=#ff000040><b><u>자신이 보유한 [BuffetSick]의 총합이 30 이상이면</u></b></mark></color>, 다음 턴에 패턴이 약화되며 전장의 '붉은 신의 뜯긴 살점'이 흐트러짐 상태가 됨\n\n※[BloodyMucus]은 <color=#ff6000><mark=#ff000040><b><u>E.G.O 스킬, 수비 스킬 사용</u></b></mark></color>으로 수치를 감소시킬 수 있음\n※'붉은 신의 뜯긴 살점'은 사망한 대상의 [BloodyMucus]만큼 [DeterioratingBody]을 얻음\n※[DeterioratingBody]을 보유한 '붉은 신의 뜯긴 살점'은 사망하지 않음\n※'붉은 신의 뜯긴 살점'은 전장에 최대 3마리까지 생성됨
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=148402].desc
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>At 15+ [ChargeRouge] Count, if this unit does not have [Gourmandise], consume all [ChargeRouge] Count on self and gain [Gourmandise]</u></b></mark></color>\n\nGain the following effects while this unit has [Gourmandise]:\n- On Skill Use, gain +3 [Laceration] Count\n- On Hit, gain 1 [Laceration]\n- When hit on one of its Parts, gain 1 [BuffetSick]\n- On Clash Lose, gain 3 [BuffetSick]\n- On Kill, if target has 3+ [BloodyMucus], generate "Ripped Flesh of the Crimson God" next turn\n- Combat End: Heal 3 SP for every enemy that has [BloodyMucus]\n\nTurn End: <color=#ff6000><mark=#ff000040><b><u>If this unit has 30+ [BuffetSick]</u></b></mark></color> when [Gourmandise] expires, next turn, weaken this unit's patterns and Stagger "Ripped Flesh of the Crimson God" units on the field\n\n※ [BloodyMucus] Stack can be reduced by the following means: <color=#ff6000><mark=#ff000040><b>E.G.O Skill Use and Defense Skill Use</u></b></mark></color>\n※ "Ripped Flesh of the Crimson God" gains [DeterioratingBody] equal to [BloodyMucus] on the defeated target\n※ "Ripped Flesh of the Crimson God" that has [DeterioratingBody] cannot be defeated\n※ Up to 3 "Ripped Flesh of the Crimson God" can be generated on the field
   PL: Początek tury: <color=#ff6000><mark=#ff000040><b><u>przy 15+ Licznika [ChargeRouge], jeżeli ta jednostka nie ma [Gourmandise], zużywa wszystkie Liczniki [ChargeRouge] tej jednostki i zyskuje [Gourmandise]</u></b></mark></color>\n\ndopóki ta jednostka ma [Gourmandise], zyskuje następujące efekty:\n- przy użyciu Umiejętności zyskuje 3 Licznika [Laceration]\n- przy trafieniu zyskuje 1 [Laceration]\n- przy trafieniu w którąś ze swoich Części zyskuje 1 [BuffetSick]\n- Po przegranej w Starciu zyskuje 3 [BuffetSick]\n- przy zabiciu celu mającego 3+ [BloodyMucus] generuje w następnej turze „Ripped Flesh of the Crimson God”\n- koniec walki: przywraca 3 SP za każdego wroga mającego [BloodyMucus]\n\nKoniec tury: <color=#ff6000><mark=#ff000040><b><u>jeżeli suma [BuffetSick] tej jednostki wynosi 30+</u></b></mark></color> w momencie wygaśnięcia [Gourmandise], w następnej turze osłabia swoje wzorce i Przełamuje jednostki „Ripped Flesh of the Crimson God” na polu\n\n※ Stosy [BloodyMucus] można zmniejszyć przez: <color=#ff6000><mark=#ff000040><b><u>użycie Umiejętności E.G.O i Umiejętności obrony</u></b></mark></color>\n※ „Ripped Flesh of the Crimson God” zyskuje [DeterioratingBody] równe [BloodyMucus] pokonanego celu\n※ „Ripped Flesh of the Crimson God” mający [DeterioratingBody] nie zostaje pokonany\n※ na polu może powstać maks. 3 „Ripped Flesh of the Crimson God”

108. [AI · desc] 턴 시작 시 [SavePlacenta] 1 얻으며, 생명줄 부위에 [Protection] 5 부여\n[Gourmandise]를 갖고 있거나 흐트러짐 상태이면, 해당 패시브가 발동하지 않음
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=148404].desc
   EN: Turn Start: Gain 1 [SavePlacenta] and apply 5 [Protection] on the Lifecord Part\nIf this unit has [Gourmandise], or if it is Staggered, this Passive does not activate
   PL: Początek tury: zyskuje 1 [SavePlacenta] i nakłada 5 [Protection] na Część Lifecord\njeżeli ta jednostka ma [Gourmandise] albo jest Przełamana, ta pasywka się nie uruchamia

109. [AI · desc] 스테이지 시작 시, [NoirBindArmor] 5 얻음\n\n턴 시작 시, 자신의 최대 체력의 ([NoirBindArmor] 수치/2)%만큼 보호막 얻음\n\n흐트러짐 상태가 되면 [NoirBindArmor]을 모두 잃고,\n턴 시작 시 흐트러짐 상태가 해제되면 [NoirBindArmor] 5 얻음
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=149201].desc
   EN: Encounter Start: Gain 5 [NoirBindArmor]\n\nTurn Start: Gain Shield equal to ([NoirBindArmor] Stack / 2)% of this unit's max HP\n\nWhen Staggered, lose all [NoirBindArmor]\nTurn Start: When this unit recovers from Stagger, gain 5 [NoirBindArmor]
   PL: Na początku etapu: zyskuje 5 [NoirBindArmor]\n\nPoczątek tury: zyskuje Tarczę równą (Stosy [NoirBindArmor] / 2)% Maks. HP tej jednostki\n\ngdy staje się Przełamana, traci wszystkie [NoirBindArmor]\nPoczątek tury: gdy ta jednostka dochodzi do siebie po Przełamaniu, zyskuje 5 [NoirBindArmor]

110. [AI · desc] 3배수 턴마다 고치의 울음소리가 들림\n2페이즈 진입시 고치의 울음소리가 매 턴 지속됨\n\n고치의 울음소리가 들리는 턴에는 행동불가상태에 면역\n\n흐트러짐 구간을 지나면 다음 턴에 [Vulnerable] 2 얻음
   źródło: Passives_Abnormality-a1c10p1.json :: dataList[id=149603].desc
   EN: "Cry of the Cocoon" is heard every "multiple of 3" turns\nUpon entering Phase 2, "Cry of the Cocoon" continues to be heard every turn\n\nThis unit cannot be immobilized in the turn "Cry of the Cocoon" is heard\n\nIf this unit's HP is brought past its Stagger Threshold, gain 2 [Vulnerable] next turn
   PL: „Cry of the Cocoon” słychać w turach będących wielokrotnością 3\nod wejścia do Fazy 2 „Cry of the Cocoon” słychać w każdej turze\n\nw turze, w której słychać „Cry of the Cocoon”, ta jednostka jest odporna na stan unieruchomienia\n\njeżeli HP tej jednostki spadnie poniżej jej Progu Przełamania, zyskuje w następnej turze 2 [Vulnerable]

111. [AI · desc] 스테이지 시작 시 또는 흐트러짐 상태에서 벗어난 이후 턴 시작 시,\n[FinishedFabric] 30 얻음\n\n[PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 30으로 변경됨\n\n턴 시작 시,\n- 자신의 <color=#ff6000><mark=#ff000040><b><u>최대 체력의 ([FinishedFabric] 수치)%만큼 보호막</u></b></mark></color> 얻음 (최대 30%)\n- [FinishedFabric] 수치만큼 정신력 회복
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149503].desc
   EN: At Encounter Start or at the start of the turn this unit recovered from Stagger, gain 30 [FinishedFabric]\n\nApply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, change SP to 30\n\nTurn Start:\n- <color=#ff6000><mark=#ff000040><b><u>Gain Shield equal to ([FinishedFabric] Stack)% HP</u></b></mark></color> (max 30%)\n- Heal SP equal to [FinishedFabric] Stack
   PL: Na początku etapu albo na początku tury, w której ta jednostka doszła do siebie po Przełamaniu, zyskuje 30 [FinishedFabric]\n\nstosuje efekt [PanicChangeLock]\nKoniec tury: jeżeli ta jednostka jest w Panice, jej SP wynosi 30\n\nPoczątek tury:\n- <color=#ff6000><mark=#ff000040><b><u>zyskuje Tarczę równą (Stosy [FinishedFabric])% HP</u></b></mark></color> (maks. 30%)\n- przywraca SP równe Stosom [FinishedFabric]

112. [AI · desc] 수선사 아네트가\n- <color=#ff6000><mark=#ff000040><b><u>수감자에게 피격받을 때마다 자신의 최대 체력 0.8%만큼 흐트러짐 피해를 받음</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태가 되면,\n자신의 보호막, [FinishedFabric], [LargeTailoringShears]를 전부 잃고 [Vulnerable] 3 얻음</u></b></mark></color>\n\n턴 시작 시 자신의 체력이 60% 이하면,\n- 잃은 체력 20%당 [ResultEnhancement] 1, [SlashDamageUp] 1 얻음 (각각 최대 3)\n- ‘트리밍’의 마지막 코인, ‘커팅’의 두 번째 코인이 [SuperCoin]으로 변경됨
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=149504].desc
   EN: Every time Annette the Alterationist is hit by a Sinner, <color=#ff6000><mark=#ff000040><b><u>raise Stagger Threshold equal to 0.8% HP</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>If this unit is Staggered, lose all Shield, [FinishedFabric], and [LargeTailoringShears]; then, gain 3 [Vulnerable]</u></b></mark></color>\n\nTurn Start: At 60% or less HP,\n- Gain 1 [ResultEnhancement] and 1 [SlashDamageUp] for every 20% missing HP (max 3 respectively)\n- Convert the final Coin of "Trimming" and Coin 2 of "Cutting" to [SuperCoin]
   PL: za każde trafienie Annette the Alterationist przez Grzesznika <color=#ff6000><mark=#ff000040><b><u>podnosi Próg Przełamania o wartość 0.8% HP</u></b></mark></color>\n\n<color=#ff6000><mark=#ff000040><b><u>gdy przechodzi w Przełamanie, traci całą Tarczę, wszystkie [FinishedFabric] i [LargeTailoringShears], a następnie zyskuje 3 [Vulnerable]</u></b></mark></color>\n\nPoczątek tury: przy HP 60% lub mniej:\n- zyskuje 1 [ResultEnhancement] i 1 [SlashDamageUp] za każde 20% utraconego HP (maks. 3 każde)\n- ostatnia Moneta „Trimming” i druga Moneta „Cutting” zamieniają się w [SuperCoin]

113. [AI · desc] 전투 시작시 [AlriunePetal]을 1 얻음\n\n자신이 흐트러지면,\n- 다음 턴에 [Vulnerable]을 2 얻음\n- 수감자 및 조력자의 정신력을 20 회복\n- 흐트러짐에서 회복한 턴 시작시 [AlriunePetal]을 1로 초기화\n\n턴 시작시 [FlowerLaurelWreath]을 보유한 적이 없으면 <color=#ff6000><mark color=#ff000040><b><u>‘좋은 향기가 나는 월계관’을 장착함</color></mark></b></u>\n- ‘흙으로 돌아가고자 하는 소망을 품고’을 장착했을 경우 다음 턴에 장착함\n\n<color=#ff6000><mark color=#ff000040><b><u>[FlowerLaurelWreath] 효과를 보유하지 않은 적에게 스킬로 받는 피해량 -50%</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>[FlowerLaurelWreath] 효과를 보유한 적에게 스킬로 받는 피해량 +150%</color></mark></b></u>
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150102].desc
   EN: Combat Start: Gain 1 [AlriunePetal]\n\nIf this unit becomes Staggered,\n- Gain 2 [Vulnerable] next turn\n- Heal 20 SP on Sinners and Assist Units\n- Turn Start: If this unit recovered from Stagger, reset [AlriunePetal] to 1\n\nTurn Start: If no enemies have [FlowerLaurelWreath], <color=#ff6000><mark color=#ff000040><b><u>equip the "Fragrant Laurel Wreath" Skill</color></mark></b></u>\n- Equip the said Skill next turn if this unit equipped "Bearing the hope to return to dust..." this turn\n\n<color=#ff6000><mark color=#ff000040><b><u>Take -50% damage from Skills used by enemies that do not have [FlowerLaurelWreath]</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u> Take +150% damage from enemies that have [FlowerLaurelWreath]</color></mark></b></u>
   PL: Początek walki: zyskuje 1 [AlriunePetal]\n\njeżeli ta jednostka przechodzi w Przełamanie:\n- zyskuje 2 [Vulnerable] w następnej turze\n- przywraca 20 SP Grzesznikom i jednostkom wsparcia\n- Początek tury, w której doszła do siebie po Przełamaniu: resetuje [AlriunePetal] do 1\n\nPoczątek tury: jeżeli żaden wróg nie ma [FlowerLaurelWreath], <color=#ff6000><mark color=#ff000040><b><u>zakłada Umiejętność „Fragrant Laurel Wreath”</u></b></mark></color>\n- jeżeli w tej turze założono „Bearing the hope to return to dust...”, zakłada ją w następnej turze\n\n<color=#ff6000><mark color=#ff000040><b><u>otrzymuje -50% obrażeń z Umiejętności wrogów nieposiadających [FlowerLaurelWreath]</u></b></mark></color>\n<color=#ff6000><mark color=#ff000040><b><u>otrzymuje +150% obrażeń od wrogów mających [FlowerLaurelWreath]</u></b></mark></color>

114. [AI · desc] 적이 흐트러졌으면, 대상에게 정신력 피해 20\n\n턴 시작 시 <color=#ff6000><mark color=#ff000040><b><u>패닉 또는 침식 상태인 대상이 있으면, 해당 대상에게 ‘살고자 하는 모든 것들과 무덤으로 돌아가리’를 사용함</color></mark></b></u> (턴당 2회, 속도가 느린 대상 순으로 사용, 조력자 제외)\n\n해당 대상이 해당 스킬로 사망했으면, 다음 턴에 흙에서 태어난 자 1명이 생성됨\n- 전투에 흙에서 태어난 자가 4명이면, 생성되지 않음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150103].desc
   EN: Deal 20 SP damage to Staggered enemies\n\nTurn Start: <color=#ff6000><mark color=#ff000040><b><u>If there is a target in Panic or in Corrosion, use "... It shall go back to the grave with all that desires to live" on the said target</color></mark></b></u> (max 2 times per turn, prioritizes the slowest enemies in ascending order of Speed, excluding Assist Units)\n\nIf the said Skill killed the target, summon 1 "One Who Emerged from the Earth" next turn\n- This effect does not activate when there are 4 "One Who Emerged from the Earth" on the field
   PL: zadaje 20 obrażeń SP przełamanym wrogom\n\nPoczątek tury: <color=#ff6000><mark color=#ff000040><b><u>jeżeli istnieje cel w Panice lub w Korozji, używa „... It shall go back to the grave with all that desires to live” na tym celu</u></b></mark></color> (maks. 2 razy na turę, używa na celach od najwolniejszych, z wyłączeniem jednostek wsparcia)\n\njeżeli ta Umiejętność pokonała cel, w następnej turze powstaje 1 One Who Emerged from the Earth\n- efekt nie uruchamia się, jeżeli na polu są 4 One Who Emerged from the Earth

115. [AI · desc] [Combustion], [Laceration]으로 피해를 받지 않음\n\n<color=#ff6000><mark color=#ff000040><b><u>[Vibration]으로 받는 흐트러짐 피해 +100%</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>자신이 흐트러짐이 되면 사망함</color></mark></b></u>
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150201].desc
   EN: This unit does not take damage from [Combustion] and [Laceration]\n\n<color=#ff6000><mark color=#ff000040><b><u>+100% to Stagger Threshold raised by [Vibration]</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>This unit is defeated when Staggered</color></mark></b></u>
   PL: ta jednostka nie otrzymuje obrażeń od [Combustion] i [Laceration]\n\n<color=#ff6000><mark color=#ff000040><b><u>podniesienie Progu Przełamania przez [Vibration] zwiększa się o 100%</u></b></mark></color>\n\n<color=#ff6000><mark color=#ff000040><b><u>ta jednostka zostaje pokonana, gdy przechodzi w Przełamanie</u></b></mark></color>

116. [AI · desc] 부위가 <color=#ff6000><mark color=#ff000040><b><u>흐트러짐 상태</color></mark></b></u>가 되면, 다른 부위의 <color=#ff6000><mark color=#ff000040><b><u>흐트러짐 구간을 1개씩 제거하고 턴 종료</color></mark></b></u>\n이후 다음 턴 모든 부위에 [HideBlackYarn] 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>피격으로 [HideBlackYarn]가 소멸</color></mark></b></u>했으면,\n- [SickBlackYarn] 10 얻음\n- [SickBlackYarn]의 최댓값을 초과하여 얻었으면, 이번 턴과 다음 턴에 취약 3 얻음\n\n턴 종료 시 [HideBlackYarn]가 소멸했으면,\n- [SickBlackYarn]을 (7 - 남은 위력)만큼 얻음\n- 다음 턴에 [AngryBlackYarn] 1 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150303].desc
   EN: If a Part becomes <color=#ff6000><mark color=#ff000040><b><u>Staggered</color></mark></b></u>, remove <color=#ff6000><mark color=#ff000040><b><u>1 Stagger Threshold from other Parts and end the turn</color></mark></b></u>; then, all Parts gain [HideBlackYarn] next turn\n\n<color=#ff6000><mark color=#ff000040><b><u>If [HideBlackYarn] expired due to being hit</color></mark></b></u>,\n- Gain 10 [SickBlackYarn]\n- If [SickBlackYarn] was gained beyond its max cap, gain 3 Fragile this turn and next turn\n\nTurn End: If [HideBlackYarn] expired,\n- Gain (7 - remaining Potency) [SickBlackYarn]\n- Gain 1 [AngryBlackYarn] next turn
   PL: gdy <color=#ff6000><mark color=#ff000040><b><u>Część przechodzi w Przełamanie</u></b></mark></color>, <color=#ff6000><mark color=#ff000040><b><u>usuwa po 1 Próg Przełamania z innych Części i kończy turę</u></b></mark></color>, a następnie wszystkie Części zyskują [HideBlackYarn] w następnej turze\n\n<color=#ff6000><mark color=#ff000040><b><u>jeżeli [HideBlackYarn] wygasło przez trafienie</u></b></mark></color>,\n- zyskuje 10 [SickBlackYarn]\n- jeżeli zyskane [SickBlackYarn] przekroczyło maksimum, zyskuje w tej i w następnej turze 3 Kruchości\n\njeżeli [HideBlackYarn] wygasło na koniec tury,\n- zyskuje (7 - pozostała Siła) [SickBlackYarn]\n- zyskuje 1 [AngryBlackYarn] w następnej turze

117. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -50%\n\n패닉 유형이 변경되지 않으며, 턴 종료 시 패닉 상태라면 정신력이 0이 됨
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150304].desc
   EN: Take less HP and SP damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]; -50% to Stagger Threshold raised by [Vibration]\n\nThis unit's Panic Type does not change when inflicted with an effect that changes Panic Types\nTurn End: If this unit is in Panic, SP returns to 0
   PL: otrzymuje -50% obrażeń HP i SP od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]; podniesienie Progu Przełamania przez [Vibration] zmniejsza się o 50%\n\ntyp Paniki tej jednostki nie ulega zmianie\nKoniec tury: jeżeli ta jednostka jest w Panice, jej SP wynosi 0

118. [AI · desc] 스테이지 첫 등장 시, [NoirBindArmor] 5 얻음\n\n턴 시작 시, 자신의 최대 체력의 ([NoirBindArmor] 수치)%만큼 보호막 얻음\n\n흐트러짐 상태가 되면 [NoirBindArmor]을 모두 잃고,\n턴 시작 시 흐트러짐 상태가 해제되면 [NoirBindArmor] 5 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=150401].desc ; dataList[id=150501].desc
   EN: Upon entering the Encounter for the first time, gain 5 [NoirBindArmor]\n\nTurn Start: Gain Shield equal to ([NoirBindArmor] Stack)% of this unit's max HP\n\nWhen Staggered, lose all [NoirBindArmor]\nTurn Start: When this unit recovers from Stagger, gain 5 [NoirBindArmor]
   PL: Przy pierwszym pojawieniu się w walce zyskuje 5 [NoirBindArmor]\n\nPoczątek tury: zyskuje Tarczę równą (Stosy [NoirBindArmor])% Maks. HP tej jednostki\n\ngdy staje się Przełamana, traci wszystkie [NoirBindArmor]\nPoczątek tury: gdy ta jednostka dochodzi do siebie po Przełamaniu, zyskuje 5 [NoirBindArmor]

119. [AI · desc] 3배수 턴마다 고치의 울음소리가 들림\n2페이즈 진입시 고치의 울음소리가 매 턴 지속됨\n\n고치의 울음소리가 들리는 턴에는 행동불가상태에 면역\n\n흐트러짐 구간을 지나면 다음 턴에 [Vulnerable] 2 얻음
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151003].desc
   EN: "Cry of the Cocoon" is heard every "multiple of 3" turns\nUpon entering Phase 2, "Cry of the Cocoon" continues to be heard every turn\n\nThis unit cannot be immobilized in the turn "Cry of the Cocoon" is heard\n\nIf this unit's HP is brought past its Stagger Threshold, gain 2 [Vulnerable] next turn
   PL: „Cry of the Cocoon” słychać w turach będących wielokrotnością 3\nod wejścia do Fazy 2 „Cry of the Cocoon” słychać w każdej turze\n\nw turze, w której słychać „Cry of the Cocoon”, ta jednostka jest odporna na stan unieruchomienia\n\njeżeli HP tej jednostki spadnie poniżej jej Progu Przełamania, zyskuje w następnej turze 2 [Vulnerable]

120. [AI · desc] 흐트러지거나 행동 불가인 대상에게 가하는 피해 +40%
   źródło: Passives_Abnormality-a1c10p2.json :: dataList[id=151902].desc
   EN: Deal +40% damage to Staggered or immobilized targets
   PL: zadaje +40% obrażeń celom przełamanym lub unieruchomionym

121. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[Sinking] 효과로 자신의 정신력이 감소하지 않는 대신</u></b></mark></color>,\n그 수치만큼 우울 피해를 받음\n\n수감자에게 피격 시, 대상 수감자의 [Sinking] 횟수 1 증가\n(수감자별 턴당 최대 2)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148503].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>This unit does not lose SP from [Sinking] effects</u></b></mark></color>; instead, when [Sinking] effects trigger, this unit takes Gloom damage equal to Sinking Potency\n\nWhen hit by a Sinner, the said Sinner gains +1 [Sinking] Count (2 per turn per Sinner)
   PL: <color=#ff6000><mark=#ff000040><b><u>ta jednostka nie traci SP z powodu efektów [Sinking]</u></b></mark></color>; zamiast tego, gdy efekt [Sinking] się uruchamia, otrzymuje obrażenia Przygnębienia równe Siły Zatonięcia\n\nprzy trafieniu przez Grzesznika, ten Grzesznik zyskuje 1 Licznika [Sinking] (maks. 2 na turę na Grzesznika)

122. [AI · summary] [Sinking]으로 정신력 감소 대신 우울 피해를 받음\n피격 시 공격자의 [Sinking] 횟수 증가
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148503].summary ; dataList[id=148603].summary
   EN: Take Gloom damage from [Sinking] instead of losing SP\nWhen hit, the attacker gains [Sinking] Count
   PL: otrzymuje obrażenia Przygnębienia z [Sinking] zamiast tracić SP\nprzy trafieniu atakujący zyskuje Licznik [Sinking]

123. [AI · desc] 턴 시작 시 [SpreadingVoiceSecondPhase]이 있으면,\n패턴이 변경되고 <color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘심판…! 선고…! 단죄…!’</u></b></mark></color>를 사용\n- 해당 턴에 속도 최솟값, 최댓값 +20\n- <color=#ff6000><mark=#ff000040><b><u>이 패턴에서 간수가 합 패배</u></b></mark></color> 시,\n다음 턴에 패턴이 추가로 변경되고 <color=#ff6000><mark=#ff000040><b><u>강력한 스킬 ‘사형 집행’</u></b></mark></color>을 사용\n\n[SpreadingVoiceSecondPhase]/[EncompassingVoiceSecondPhase]가 변경될 때마다\n<color=#ff6000><mark=#ff000040><b><u>정신력이 45만큼 회복</u></b></mark></color>되고 <color=#ff6000><mark=#ff000040><b><u>[LeaderVoiceSecondPhase] 1 얻음</u></b></mark></color>\n\n체력이 50% 이하가 되면,\n해당 턴을 종료(특정 스킬 제외)하고 흐트러짐 상태면 흐트러짐 해제됨\n체력이 1 이하가 되면, 페이즈 변경
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148602].desc
   EN: Turn Start: If this unit has [SpreadingVoiceSecondPhase], gain a new pattern and <color=#ff6000><mark=#ff000040><b><u>use a powerful Skill, "Judgment... Sentencing... Condemnation!"</u></b></mark></color>\n- Min & Max Speed +20 for the turn\n- <color=#ff6000><mark=#ff000040><b><u>If the Warden loses the Clash while in this pattern</u></b></mark></color>, gain a changed pattern next turn, and <color=#ff6000><mark=#ff000040><b><u>use a powerful Skill, "Death Unto the Condemned"</u></b></mark></color>\n\nEvery time [SpreadingVoiceSecondPhase] and [EncompassingVoiceSecondPhase] are converted, <color=#ff6000><mark=#ff000040><b><u>heal 45 SP</u></b></mark></color> and <color=#ff6000><mark=#ff000040><b><u>gain 1 [LeaderVoiceSecondPhase]</u></b></mark></color>\n\nAt 50% or lower HP, end the turn (excluding certain Skills); if Staggered, recover from Stagger\nAt 1 or lower HP, enter a new Phase
   PL: Początek tury: jeżeli ta jednostka ma [SpreadingVoiceSecondPhase], przybiera nowy wzorzec i <color=#ff6000><mark=#ff000040><b><u>używa potężnej Umiejętności „Judgment... Sentencing... Condemnation!”</u></b></mark></color>\n- Szybkość min. i maks. +20 w tej turze\n- gdy <color=#ff6000><mark=#ff000040><b><u>The Warden przegra Starcie w tym wzorcu</u></b></mark></color>, w następnej turze przybiera zmieniony wzorzec i <color=#ff6000><mark=#ff000040><b><u>używa potężnej Umiejętności „Death Unto the Condemned”</u></b></mark></color>\n\nza każdą konwersją [SpreadingVoiceSecondPhase] i [EncompassingVoiceSecondPhase] <color=#ff6000><mark=#ff000040><b><u>przywraca 45 SP</u></b></mark></color> i <color=#ff6000><mark=#ff000040><b><u>zyskuje 1 [LeaderVoiceSecondPhase]</u></b></mark></color>\n\nprzy HP 50% lub mniej, kończy turę (z wyjątkiem pewnych Umiejętności); jeżeli jest Przełamana, dochodzi do siebie\nprzy HP 1 lub mniej, zmienia Fazę

124. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[Sinking] 효과로 자신의 정신력이 감소하지 않는 대신</u></b></mark></color>,\n그 수치만큼 우울 피해를 받음\n\n수감자에게 피격 시, 대상 수감자의 [Sinking] 횟수 1 증가\n(수감자별 턴당 최대 2)\n\n[Breath] 위력을 20까지만 얻는 대신,\n<color=#ff6000><mark=#ff000040><b><u>이를 초과하여 얻는 [Breath] 위력 수치만큼 정신력 회복</u></b></mark></color>
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148603].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>This unit does not lose SP from [Sinking] effects</u></b></mark></color>; instead, this unit takes Gloom damage equal to Sinking Potency\n\nWhen hit by a Sinner, the said Sinner gains +1 [Sinking] Count (2 times per turn per Sinner)\n\nThis unit cannot gain [Breath] Potency past 20; <color=#ff6000><mark=#ff000040><b><u>instead, heal SP equal to excess [Breath] Potency gained</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>ta jednostka nie traci SP z powodu efektów [Sinking]</u></b></mark></color>; zamiast tego otrzymuje obrażenia Przygnębienia równe Siły Zatonięcia\n\nprzy trafieniu przez Grzesznika, ten Grzesznik zyskuje 1 Licznika [Sinking] (2 razy na turę na Grzesznika)\n\nta jednostka nie może zyskać Siły [Breath] powyżej 20; <color=#ff6000><mark=#ff000040><b><u>zamiast tego przywraca SP równe nadmiarowi zyskanej Siły [Breath]</u></b></mark></color>

125. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[Sinking] 효과로 자신의 정신력이 감소하지 않는 대신</u></b></mark></color>,\n그 수치만큼 우울 피해를 받음\n\n수감자에게 피격 시, 대상 수감자의 [Sinking] 횟수 1 증가\n(수감자별 턴당 최대 2)\n\n[Breath] 위력을 20까지만 얻는 대신,\n<color=#ff6000><mark=#ff000040><b><u>이를 초과하여 얻는 [Breath] 위력만큼 정신력 회복</u></b></mark></color>\n\n수감자에게 [VibrationExplosion] 시 대상 수감자에게 <color=#ff6000><mark=#ff000040><b><u>흐트러짐 선이 없으면</u></b></mark></color>,\n흐트러짐 피해 대신 대상의 [Vibration] 위력 절반만큼 <color=#ff6000><mark=#ff000040><b><u>나태 피해를 입힘</u></b></mark></color> (흐트러진 대상 제외, 대상별로 적용)
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148703].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>This unit does not lose SP from [Sinking] effects</u></b></mark></color>; instead, when [Sinking] effects trigger, this unit takes Gloom damage equal to Sinking Potency\n\nWhen hit by a Sinner, the said Sinner gains +1 [Sinking] Count (2 per turn per Sinner)\n\nThis unit cannot gain [Breath] Potency past 20; <color=#ff6000><mark=#ff000040><b><u>instead, heal SP equal to excess [Breath] Potency gained</u></b></mark></color>\n\nWhen triggering [VibrationExplosion] on Sinners, <color=#ff6000><mark=#ff000040><b><u>if the targeted Sinner does not have a Stagger Threshold</u></b></mark></color>, <color=#ff6000><mark=#ff000040><b><u>deal ([Vibration] Potency on target / 2) Sloth damage</u></b></mark></color> (except Staggered targets; calculated separately for each target)
   PL: <color=#ff6000><mark=#ff000040><b><u>ta jednostka nie traci SP z powodu efektów [Sinking]</u></b></mark></color>; zamiast tego, gdy efekt [Sinking] się uruchamia, otrzymuje obrażenia Przygnębienia równe Siły Zatonięcia\n\nprzy trafieniu przez Grzesznika, ten Grzesznik zyskuje 1 Licznika [Sinking] (maks. 2 na turę na Grzesznika)\n\nta jednostka nie może zyskać Siły [Breath] powyżej 20; <color=#ff6000><mark=#ff000040><b><u>zamiast tego przywraca SP równe nadmiarowi zyskanej Siły [Breath]</u></b></mark></color>\n\nprzy wywołaniu [VibrationExplosion] na Grzesznikach, jeżeli <color=#ff6000><mark=#ff000040><b><u>atakowany Grzesznik nie ma Progu Przełamania</u></b></mark></color>, zamiast obrażeń Przełamania zadaje <color=#ff6000><mark=#ff000040><b><u>obrażenia Lenistwa równe (Siła [Vibration] celu / 2)</u></b></mark></color> (z wyłączeniem przełamanych celów; rozpatrywane osobno dla każdego celu)

126. [AI · summary] 피격 시 공격자의 [Sinking] 횟수 증가\n[VibrationExplosion] 시 흐트러짐 선이 없으면 나태 피해
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=148703].summary
   EN: When hit, inflict [Sinking] Count on the attacker\nOn [VibrationExplosion], deal Sloth damage if target does not have a Stagger Threshold
   PL: przy trafieniu atakujący zyskuje Licznik [Sinking]\nprzy [VibrationExplosion] zadaje obrażenia Lenistwa, jeżeli cel nie ma Progu Przełamania

127. [AI · desc] 아군이 피해로 인한 흐트러짐 상태가 되면,\n<color=#ff6000><mark=#ff000040><b><u>대상 아군의 흐트러짐을 해제하고 원호 공격</u></b></mark></color>을 시키는 '르 망카에트르' 사용 (턴당 1회)\n\n아군이 사망하면, 다음 턴 시작 시 [BuffetRevival] 3을 보유한 붉은 신의 뜯긴 살점 소환
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=151704].desc
   EN: If an ally becomes Staggered due to damage, <color=#ff6000><mark=#ff000040><b><u>un-Stagger the ally, then use the "Le Manque-à-être" Skill that activates the said ally's <noparse>Assist Attack</noparse></u></b></mark></color> (once per turn)\n\nIf an ally is defeated, summon a Ripped Flesh of the Crimson God that has 3 [BuffetRevival] at the next Turn Start
   PL: gdy sojusznik przechodzi w Przełamanie z powodu obrażeń, <color=#ff6000><mark=#ff000040><b><u>przywraca sojusznika z Przełamania, po czym używa Umiejętności „Le Manque-à-être” wywołującej <noparse>Atak Wsparcia</noparse> tego sojusznika</u></b></mark></color> (1 raz na turę)\n\npo śmierci sojusznika, na początku następnej tury przywołuje Ripped Flesh of the Crimson God posiadającego 3 [BuffetRevival]

128. [AI · desc] 전장에 붉은 신이 있으면, 턴 종료 시 자신의 [ChargeRouge] 횟수가 감소하지 않음\n\n피격으로 인해 흐트러짐 상태가 되었을 때, 붉은 신의 스킬로 흐트러짐 상태에서 해제되면, 자신을 공격했던 대상에게 스킬'이 낫으로 답하나이다!'로 일방공격
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152103].desc
   EN: When The Crimson God is on the field, this unit does not lose [ChargeRouge] Count at Turn End\n\nWhen Staggered due to getting hit: When this unit recovers from Stagger due to The Crimson God's Skill, use "With sickles mine I answer your calling!" as Unopposed Attack against the attacker
   PL: gdy The Crimson God jest na polu, ta jednostka nie traci Liczników [ChargeRouge] na Koniec tury\n\ngdy przechodzi w Przełamanie od trafienia: gdy ta jednostka dochodzi do siebie po Przełamaniu dzięki Umiejętności The Crimson God, używa „With sickles mine I answer your calling!” jako atak jednostronny na atakującego

129. [AI · desc] 전투 중 누적으로 자신의 [ChargeKhaki] 횟수를 10 소모할 때마다 [ChargeKhaki] 위력 1 얻음\n- 턴 종료시 [ChargeKhaki] 횟수 감소하는 효과가 발동하지 않음\n\n자신의 [ChargeKhaki] 횟수만큼 턴 종료 시 [Breath] 위력 얻음 (최대 10)\n자신의 [ChargeKhaki] 위력만큼 턴 종료 시 [Breath] 횟수 얻음 (최대 5)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -60%\n- [Vibration]으로 받는 흐트러짐 피해량 -60%\n\n동일한 대상과의 합 진행 시 10합 당, 자신의 합 위력 +1
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152201].desc
   EN: Gain 1 [ChargeKhaki] Potency for every 10 cumulative [ChargeKhaki] Count this unit consumes in this Encounter\n- The "Turn End: Lose 1 Count" effect on [ChargeKhaki] does not trigger\n\nTurn End: Gain [Breath] Potency equal to [ChargeKhaki] Count on self (max 10)\nTurn End: Gain [Breath] Count equal to [ChargeKhaki] Potency on self (max 5)\n\nTake -60% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]\n- Stagger Threshold raised from [Vibration] -60%\n\nAt 10+ Clashes against the same target, gain Clash Power by (Clash Count / 10)
   PL: zyskuje 1 Siły [ChargeKhaki] za każde 10 łącznie zużytych Liczników [ChargeKhaki] tej jednostki w tej walce\n- efekt [ChargeKhaki] „Koniec tury: traci 1 Licznika” się nie uruchamia\n\nKoniec tury: zyskuje Siłę [Breath] równą Licznikom [ChargeKhaki] tej jednostki (maks. 10)\nKoniec tury: zyskuje Licznik [Breath] równy Sile [ChargeKhaki] tej jednostki (maks. 5)\n\notrzymuje -60% obrażeń od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]\n- podniesienie Progu Przełamania przez [Vibration] zmniejsza się o 60%\n\nprzy 10+ Starciach z tym samym celem zyskuje Moc Starcia równą (liczba Starć / 10)

130. [AI · desc] <color=#ff6000><mark color=#ff000040><b><u>3턴마다 시지프 백화점 설계도를 3명 소환</color></mark></b></u>하고 보호막을 자신의 최대 체력만큼 얻음\n- 해당 턴 동안 흐트러짐 상태시 흐트러짐을 해제하고 흐트러짐 상태가 되지 않음\n\n<color=#ff6000><mark color=#ff000040><b><u>시지프 백화점 설계도를 ‘포착’으로 죽였으면, [JeanneDesign]을 얻음</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 [JeanneDesign]이 3이면, [JeanneManager]으로 변경됨</color></mark></b></u>\n시지프 백화점 설계도를 <color=#ff6000><mark color=#ff000040><b><u>자신의 ‘포착’으로 한명도 죽이지 못했으면,</color></mark></b></u> 다음 턴에 [Vulnerable] 1 얻음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152203].desc
   EN: <color=#ff6000><mark color=#ff000040><b><u>Summon 3 "Grand Magasin Sisyphe Blueprint" every 3 turns</color></mark></b></u> and gain Shield equal to this unit's max HP\n- For that turn, when Staggered, recover from Stagger and cannot be Staggered again for the rest of the turn\n\n<color=#ff6000><mark color=#ff000040><b><u>After killing a "Grand Magasin Sisyphe Blueprint" with the "Focusing" Skill, gain [JeanneDesign]</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>At 3 [JeanneDesign], convert [JeanneDesign] into [JeanneManager]</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>If this unit failed to kill a single "Grand Magasin Sisyphe Blueprint" with its "Focusing" Skill</color></mark></b></u>, gain 1 [Vulnerable] next turn
   PL: <color=#ff6000><mark color=#ff000040><b><u>co 3 tury przywołuje 3 „Grand Magasin Sisyphe Blueprint”</u></b></mark></color> i zyskuje Tarczę równą Maks. HP tej jednostki\n- w tej turze, gdy przechodzi w Przełamanie, dochodzi do siebie i nie może ponownie przejść w Przełamanie przez resztę tej tury\n\n<color=#ff6000><mark color=#ff000040><b><u>po zabiciu „Grand Magasin Sisyphe Blueprint” Umiejętnością „Focusing” zyskuje [JeanneDesign]</u></b></mark></color>\n\n<color=#ff6000><mark color=#ff000040><b><u>przy 3 [JeanneDesign] zamienia [JeanneDesign] w [JeanneManager]</u></b></mark></color>\n<color=#ff6000><mark color=#ff000040><b><u>jeżeli nie zabiła ani jednego „Grand Magasin Sisyphe Blueprint” swoją Umiejętnością „Focusing”</u></b></mark></color>, zyskuje 1 [Vulnerable] w następnej turze

131. [AI · desc] 정신력이 45로 고정됨\n\n턴 시작 시 시지프 시스템 설계도 - 르루주와 시지프 시스템 설계도 - 르누아르가 각각 2명이 되도록 소환함\n\n페이즈 변경 후 2턴째 부터 설계도 1명을 재단사 잔느 사르트르 형태로 변경함\n- [Vulnerable]이 없는 설계도 우선 변경됨\n- 이전 턴에 재단사 잔느 사르트르 상태가 된 설계도를 제외함\n- 흐트러짐 상태이면, 흐트러짐을 해제함\n\n재단사 잔느 사르트르 상태가 되었을 경우, ‘이 무대에서만큼은 모든게 정해져 있어.’ 스킬을 사용함\n- ‘이 무대에서만큼은 모든게 정해져 있어.’과의 합에서 뫼르소의 스킬이 승리했을 경우, 다음 턴 부터 해당 설계도가 매턴 [Vulnerable] 5 얻음\n\n재단사 잔느 사르트르 형태가 해제될 때마다, 다음 턴부터 설계도 중 1명이 잔느의 ‘권한: 차단’ 스킬을 장착함\n- 잔느의 스킬을 장착하는 설계도는 누적하여 1명씩 증가함\n\n설계도 사망 시, 아래 효과 적용\n- 잔느의 체력이 5% 감소함\n- 다른 설계도들이 [JeanneBlueprint] 1 얻음\n- 다음 턴에 설계도 중 1명이 잔느의 ‘권한: 차단’ 스킬 대신 ‘권한: 시선’ 스킬을 장착함
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152402].desc
   EN: This unit's SP is fixed at 45 \n\nTurn Start: Summon "Sisyphe System Blueprint - Le Rouge" and "Sisyphe System Blueprint - Le Noir" until there are 2 of each on the field\n\n2nd turn after Phase change: Convert 1 Blueprint unit into "Jeanne Sartre, the Sartorial Tailor" form\n- Prioritize the Blueprint unit that does not have [Vulnerable]\n- Exclude the Blueprint unit that entered the "Jeanne Sartre, the Sartorial Tailor" state on the previous turn\n- If Staggered, recover from Stagger\n\nWhen entering the "Jeanne Sartre, the Sartorial Tailor" state, use the "At least on this stage, everything's set and fixed." Skill\n- If Meursault's Skill wins the Clash against "At least on this stage, everything's set and fixed.", the said Blueprint unit gains 5 [Vulnerable] every turn starting from the next turn\n\nEvery time "Jeanne Sartre, the Sartorial Tailor" state is disabled, 1 Blueprint unit equips Jeanne's "Rights: Ban" Skill next turn\n- The number of Blueprint units that equip Jeanne's Skills increases cumulatively by 1\n\nWhen a Blueprint unit is defeated,\n- Jeanne loses 5% HP\n- All other Blueprint units gain 1 [JeanneBlueprint]\n- 1 Blueprint unit equips Jeanne's "Rights: Gaze" Skill instead of "Rights: Ban" next turn
   PL: SP tej jednostki jest stałe i wynosi 45\n\nPoczątek tury: przywołuje „Sisyphe System Blueprint - Le Rouge” i „Sisyphe System Blueprint - Le Noir” tak, by na polu było po 2 z każdego\n\nod 2. tury po zmianie Fazy zamienia 1 jednostkę Blueprint w postać „Jeanne Sartre, the Sartorial Tailor”\n- priorytet: jednostki Blueprint bez [Vulnerable]\n- z wyłączeniem jednostki Blueprint, która przeszła w stan „Jeanne Sartre, the Sartorial Tailor” w poprzedniej turze\n- jeżeli jest Przełamana, dochodzi do siebie\n\npo wejściu w stan „Jeanne Sartre, the Sartorial Tailor” używa Umiejętności „At least on this stage, everything's set and fixed.”\n- jeżeli Umiejętność Meursaulta wygra Starcie z „At least on this stage, everything's set and fixed.”, ta jednostka Blueprint od następnej tury zyskuje 5 [Vulnerable] co turę\n\nza każdym razem, gdy stan „Jeanne Sartre, the Sartorial Tailor” zostanie zdeaktywowany, od następnej tury 1 jednostka Blueprint wyposaża Umiejętność Jeanne „Rights: Ban”\n- liczba jednostek Blueprint wyposażających Umiejętności Jeanne rośnie łącznie o 1\n\npokonanie jednostki Blueprint uruchamia następujące efekty:\n- Jeanne traci 5% HP\n- wszystkie pozostałe jednostki Blueprint zyskują 1 [JeanneBlueprint]\n- od następnej tury 1 jednostka Blueprint wyposaża Umiejętność Jeanne „Rights: Gaze” zamiast „Rights: Ban”

132. [AI · desc] 동일한 대상과의 합 진행 시 10합 당, 자신의 합 위력 1 증가\n\n등장 후 1턴 뒤 부터, 설계도 중 1명이 <color=#ff6000><mark color=#ff000040><b><u>재단사 잔느 사르트르 상태로 변경됨</color></mark></b></u>\n- [Vulnerable]이 없는 설계도 우선 변경됨\n- 이전 턴에 재단사 잔느 사르트르 상태가 된 설계도를 제외함\n- 흐트러짐 상태이면, 흐트러짐을 해제함\n\n재단사 잔느 사르트르 상태가 되었을 경우, <color=#ff6000><mark color=#ff000040><b><u>‘이 무대에서만큼은 모든게 정해져 있어.’ 스킬</color></mark></b></u>을 사용함\n- ‘이 무대에서만큼은 모든게 정해져 있어.’와의 합에서 <color=#ff6000><mark color=#ff000040><b><u>뫼르소의 스킬이 승리</color></mark></b></u>했을 경우, 다음 턴 부터 해당 설계도가 <color=#ff6000><mark color=#ff000040><b><u>매턴 [Vulnerable] 5 얻음</color></mark></b></u>\n\n설계도 사망 시 아래 효과 적용\n- <color=#ff6000><mark color=#ff000040><b><u>잔느의 체력이 5% 감소함</color></mark></b></u>\n- 다른 설계도들이 [JeanneBlueprint] 1 얻음
   źródło: Passives_Abnormality-a1c10p3.json :: dataList[id=152601].desc
   EN: When Clashing against the same target, Clash Power +1 for every 10 Clashes\n\nStarting from the turn after this unit enters the field, 1 Blueprint unit enters the <color=#ff6000><mark color=#ff000040><b><u>"Jeanne Sartre, the Sartorial Tailor" state</color></mark></b></u>\n- Prioritize the Blueprint unit that does not have [Vulnerable]\n- Exclude the Blueprint unit that entered the "Jeanne Sartre, the Sartorial Tailor" state on the previous turn\n- If Staggered, recover from Stagger\n\nWhen entering the "Jeanne Sartre, the Sartorial Tailor" state, use the <color=#ff6000><mark color=#ff000040><b><u>"At least on this stage, everything's set and fixed." Skill</color></mark></b></u>\n- <color=#ff6000><mark color=#ff000040><b><u>If Meursault's Skill wins the Clash</color></mark></b></u> against "At least on this stage, everything's set and fixed.", the said Blueprint unit <color=#ff6000><mark color=#ff000040><b><u>gains 5 [Vulnerable] every turn</color></mark></b></u> starting from the next turn\n\nWhen a Blueprint unit is defeated,\n- <color=#ff6000><mark color=#ff000040><b><u>Jeanne loses 5% HP</color></mark></b></u>\n- All other Blueprint units gain 1 [JeanneBlueprint]
   PL: w Starciach z tym samym celem zyskuje Moc Starcia +1 za każde 10 Starć\n\nod tury po pojawieniu się na polu 1 jednostka Blueprint przechodzi w <color=#ff6000><mark color=#ff000040><b><u>stan „Jeanne Sartre, the Sartorial Tailor”</u></b></mark></color>\n- priorytet: jednostki Blueprint bez [Vulnerable]\n- z wyłączeniem jednostki Blueprint, która przeszła w stan „Jeanne Sartre, the Sartorial Tailor” w poprzedniej turze\n- jeżeli jest Przełamana, dochodzi do siebie\n\npo wejściu w stan „Jeanne Sartre, the Sartorial Tailor” używa <color=#ff6000><mark color=#ff000040><b><u>Umiejętności „At least on this stage, everything's set and fixed.”</u></b></mark></color>\n- jeżeli <color=#ff6000><mark color=#ff000040><b><u>Umiejętność Meursaulta wygra Starcie</u></b></mark></color> z „At least on this stage, everything's set and fixed.”, ta jednostka Blueprint <color=#ff6000><mark color=#ff000040><b><u>zyskuje 5 [Vulnerable] co turę</u></b></mark></color> od następnej tury\n\npokonanie jednostki Blueprint uruchamia następujące efekty:\n- <color=#ff6000><mark color=#ff000040><b><u>Jeanne traci 5% HP</u></b></mark></color>\n- wszystkie pozostałe jednostki Blueprint zyskują 1 [JeanneBlueprint]

133. [AI · desc] 턴 시작시 자신의 녹색 점액이 0이면, 흐트러짐 상태가 됨. 진주 속성 내성이 0.5씩 감소함.\n흐트러짐이 풀릴 때, 녹색 점액 10을 얻음.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810101].desc ; dataList[id=813701].desc
   EN: Turn Start: If at 0 Green Slime, become Staggered. Pearl loses all Affinity Resistances by 0.5.\nGain 10 Green Slime when recovering from Stagger.
   PL: Początek tury: jeżeli jej Green Slime wynosi 0, przechodzi w Przełamanie. Odporności Afinności Pearl maleją o 0.5 każda.\ngdy dochodzi do siebie z Przełamania, zyskuje 10 Green Slime.

134. [AI · desc] 껍질 부위는 흐트러짐 상태여도 원래 내성을 유지함.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810103].desc ; dataList[id=813703].desc
   EN: The Shell Part retains its resistances even during Staggered state.
   PL: część Shell zachowuje swoje odporności nawet w Przełamaniu.

135. [AI · desc] 흐트러짐 상태가 되면, 턴 종료 시 정신력이 0 미만인 경우, 정신력을 0으로 초기화한다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810306].desc
   EN: When Staggered and when at less than 0 SP at Turn End, reset SP to 0.
   PL: gdy przechodzi w Przełamanie i przy SP poniżej 0 na koniec tury, jej SP wraca do 0.

136. [AI · desc] 이 캐릭터가 흐트러짐 상태가 되면, 턴 종료 시 자신을 제외한 모든 아군의 정신력이 0 미만인 경우, 정신력을 0으로 초기화한다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810503].desc
   EN: When this unit is Staggered, and when all other allies are at less than 0 SP at Turn End, reset their SP to 0.
   PL: gdy ta jednostka przechodzi w Przełamanie, na koniec tury, jeżeli SP wszystkich pozostałych sojuszników jest poniżej 0, ich SP wraca do 0.

137. [AI · desc] 2페이즈가 되면 체력을 최대로 회복하고, 퀴케그, 스타벅이 보유한 선장의 명령 패시브를 발동시키지 않는다. 또한 퀴케그가 턴 종료 시 원호 방어 보호막 수치가 0이어도 흐트러짐 상태가 되지 않는다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810504].desc
   EN: Phase 2 Start: Fully heal HP; Queequeg and Starbuck no longer activate Captain's Orders Passive. Also, Queequeg no longer gets Staggered even when her Assist Defense Shield value reaches 0.
   PL: Początek Fazy 2: przywraca HP do maksimum; Queequeg i Starbuck nie uruchamiają już pasywki Captain's Orders. Ponadto Queequeg nie przechodzi w Przełamanie, nawet gdy wartość jej Bariery Wsparcia osiągnie 0.

138. [AI · desc] 페이즈 시작 시 핍의 자아 20을 얻는다. \n턴 종료 시 핍의 자아 1당 정신력을 3 회복한다.\n턴 종료 시 [AaCePcBo]가 0이면 다음 턴에 흐트러짐 상태가 된다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810602].desc
   EN: Phase Start: Gain 20 Pip's Ego.\nTurn End: Heal 3 SP for every Pip's Ego.\nTurn End: If [AaCePcBo] is at 0, get Staggered next turn.
   PL: Początek fazy: zyskuje 20 Pipów.\nKoniec tury: przywraca 3 SP za każde 1 Pipy.\nKoniec tury: jeżeli [AaCePcBo] wynosi 0, przechodzi w Przełamanie w następnej turze.

139. [AI · desc] 페이즈 시작 시 스타벅의 자아 20을 얻는다. \n[AaCePcBj]가 있는 대상과의 합 패배 시 합에서 파괴된 코인 수만큼 [AaCePcBp]가 감소한다.\n턴 시작 시 스타벅의 자아 5당 보호 1 을 얻는다.\n턴 종료 시 [AaCePcBp]가 0이면 다음 턴에 흐트러짐 상태가 된다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810603].desc
   EN: Phase Start: Gain 20 Starbuck's Ego.\nLose 1 [AaCePcBp] for every Coin destroyed in Clash against targets with [AaCePcBj].\nTurn Start: Gain 1 Protection for every 5 Starbuck's Ego.\nTurn End: If [AaCePcBp] is at 0, get Staggered next turn.
   PL: Początek fazy: zyskuje 20 Ego Starbuck.\npo przegranej w Starciu z celem mającym [AaCePcBj] traci 1 [AaCePcBp] za każdą Monetę zniszczoną w Starciu.\nPoczątek tury: zyskuje 1 Ochrony za każde 5 Ego Starbuck.\nKoniec tury: jeżeli [AaCePcBp] wynosi 0, przechodzi w Przełamanie w następnej turze.

140. [AI · desc] 페이즈 시작 시 퀴케그의 자아 30을 얻는다. \n턴 종료 시 보호막이 남아있으면 퀴케그의 자아를 5 회복하고, 보호막이 없으면 [AaCePcBq]가 10 감소한다.\n턴 종료 시 [AaCePcBq]가 0이면 다음 턴에 흐트러짐 상태가 된다.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810605].desc
   EN: Phase Start: Gain 30 Queequeg's Ego.\nTurn End: If this unit still has remaining Shield, regain 5 Queequeg's Ego. If this unit does not have remaining Shield, lose 10 [AaCePcBq].\nTurn End: If [AaCePcBq] is at 0, get Staggered next turn.
   PL: Początek fazy: zyskuje 30 Ego Queequeg.\nKoniec tury: jeżeli ta jednostka ma pozostałą Tarczę, odzyskuje 5 Ego Queequeg; jeżeli Tarczy nie ma, traci 10 [AaCePcBq].\nKoniec tury: jeżeli [AaCePcBq] wynosi 0, przechodzi w Przełamanie w następnej turze.

141. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면, 공격 스킬 적중 시 5만큼 흐트러짐 회복
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=815901].desc
   EN: Unless this unit is Staggered or Part Broken, lower its Stagger Threshold by 5 On Hit with an Attack Skill
   PL: o ile ta jednostka nie jest w Przełamaniu i nie ma zniszczonej Części, przy trafieniu Umiejętnością ataku obniża swój Próg Przełamania o 5

142. [AI · name] 죄악 저항
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=815901].name ; dataList[id=816001].name
   EN: Sin Resistance
   PL: Odporność na grzechy

143. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면, 자신이 받는 파열 피해 50% 감소
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816001].desc
   EN: Unless this unit is Staggered or Part Broken, take 50% less [Burst] damage
   PL: o ile ta jednostka nie jest w Przełamaniu i nie ma zniszczonej Części, otrzymuje o 50% mniej obrażeń [Burst]

144. [AI · desc] 스킬 종료 시 히스클리프에게 공격을 적중시키지 못했으면 폭발하는 감정 1 감소\n턴 종료 시 흐트러짐 상태였으면, 폭발하는 감정 3 감소\n폭발하는 감정은 한 턴 당 최대 3 감소하며, 턴 종료 시 수치가 1이면, 해당 버프가 해제됨
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816405].desc
   EN: If this unit failed to land a hit on Heathcliff by Skill End, lose 1 Explosive Emotion\nIf this unit is Staggered at Turn End, lose 3 Explosive Emotion\nThis unit does not lose more than 3 Explosive Emotion per turn; if the value of Explosive Emotion is 1 at Turn End, lose the said effect
   PL: jeżeli jednostka nie trafiła Heathcliffa do końca Umiejętności, traci 1 Explosive Emotion\njeżeli na koniec tury jest w Przełamaniu, traci 3 Explosive Emotion\nnie traci więcej niż 3 Explosive Emotion na turę; jeżeli na koniec tury wartość wynosi 1, efekt zostaje odebrany

145. [AI · desc] 스킬 종료 시 공격을 적중시키지 못했으면 폭발하는 감정 1 감소\n턴 종료 시 흐트러짐 상태였으면, 폭발하는 감정 3 감소\n폭발하는 감정은 한 턴 당 최대 3 감소하며, 턴 종료 시 수치가 1이면, 해당 버프가 해제됨
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816407].desc
   EN: If this unit failed to land a hit by Skill End, lose 1 Explosive Emotion\nIf this unit is Staggered at Turn End, lose 3 Explosive Emotion\nThis unit does not lose more than 3 Explosive Emotion per turn; if the value of Explosive Emotion is 1 at Turn End, lose the said effect
   PL: jeżeli jednostka nie trafiła przeciwnika do końca Umiejętności, traci 1 Explosive Emotion\njeżeli na koniec tury jest w Przełamaniu, traci 3 Explosive Emotion\nnie traci więcej niż 3 Explosive Emotion na turę; jeżeli na koniec tury wartość wynosi 1, efekt zostaje odebrany

146. [AI · desc] 첫 흐트러짐 해제 이후 합 승리 시 공격 스킬 적중시 피해량의 10%만큼 추가 분노 피해를 입힘.
   źródło: Passives_Abnormality-a1c6p2.json :: dataList[id=816502].desc
   EN: After the first recovery from Stagger, and after Clash Win, deal 10% of the damage dealt On Hit as Wrath bonus damage.
   PL: po pierwszym dojściu do siebie z Przełamania, po wygranej w Starciu zadaje przy trafieniu dodatkowe obrażenia Gniewu równe 10% zadanych obrażeń.

147. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 [Combustion] 피해 80% 감소.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=816101].desc
   EN: Unless this unit is Staggered or Part Broken, take 80% less [Combustion] damage.
   PL: o ile ta jednostka nie jest w Przełamaniu i nie ma zniszczonej Części, otrzymuje o 80% mniej obrażeń [Combustion].

148. [AI · desc] 흐트러짐 상태의 적이 있다면, 공격 스킬로 대상을 우선 지정함.\n흐트러짐 상태의 적 적중시, 피해량 +20%
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817102].desc
   EN: If there are Staggered enemies, this unit prioritizes Staggered targets with its Attack Skills\nDeal +20% damage to Staggered enemies On Hit
   PL: jeżeli istnieją wrogowie w Przełamaniu, priorytet: cele w Przełamaniu dla Umiejętności ataku\nprzy trafieniu w wroga w Przełamaniu zadaje +20% obrażeń

149. [AI · desc] 흐트러짐 상태가 되면, 수치가 2 이하인 모든 [AaCfPcBc] 제거
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=817104].desc
   EN: All [AaCfPcBc] less than or equal to 2 expires when this unit is Staggered
   PL: gdy ta jednostka przechodzi w Przełamanie, wszystkie [AaCfPcBc] o wartości 2 lub mniejszej znikają

150. [AI · desc] 체력이 1인 동안 흐트러짐 상태가 되고, 체력이 1 미만으로 감소하지 않는다.
   źródło: Passives_Abnormality-a1c6p3.json :: dataList[id=821401].desc
   EN: Become Staggered as long as this unit's HP is at 1. The HP does not drop below 1.
   PL: podczas gdy HP wynosi 1, jednostka jest w Przełamaniu; HP nie spada poniżej 1.

151. [AI · desc] 대상이 흐트러짐 상태일 때, '살뤼'를 사용함
   źródło: Passives_Abnormality-a1c7p1.json :: dataList[id=837103].desc
   EN: Use Salut if the target is Staggered
   PL: używa „Salut”, gdy cel jest w Przełamaniu

152. [AI · desc] 턴 종료 시 살아있는 아군이 없고 추가로 등장할 수 있는 아군도 없는 경우, 다음 턴에 [FestivalFever], [IncompleteParade]를 전부 소모하고 흐트러짐 상태가 됨 (턴 시작 시 살아있는 아군이 없는 경우에는 즉시 발동)\n\n흐트러진 다음 턴에 권속 혈귀 2명을 소환함
   źródło: Passives_Abnormality-a1c7p2.json :: dataList[id=838106].desc
   EN: Turn End: If there are no surviving allies nor Backup allies, consume all [FestivalFever] and [IncompleteParade] next turn and become Staggered (activates immediately if there are no surviving allies at Turn Start)\n\nIn the turn after this unit is Staggered, summon 2 Kindred Bloodfiends
   PL: Koniec tury: jeżeli nie ma żyjących sojuszników ani sojuszników rezerwowych, w następnej turze zużywa całe [FestivalFever] i [IncompleteParade] i przechodzi w Przełamanie (uruchamia się natychmiast, jeżeli na Początku tury nie ma żyjących sojuszników)\n\nw turze po Przełamaniu przywołuje 2 Kindred Bloodfiends

153. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 [Laceration] 피해 50% 감소
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=837301].desc
   EN: Unless this unit is Staggered or Part Broken, take 50% less [Laceration] damage
   PL: o ile ta jednostka nie jest w Przełamaniu i nie ma zniszczonej Części, otrzymuje o 50% mniej obrażeń [Laceration]

154. [AI · name] 죄악 저항
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=837301].name ; dataList[id=837401].name
   EN: Sin Resistance
   PL: Odporność na grzechy

155. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면 크리티컬 피해를 받을 때 크리티컬 피해량의 절반만큼 받음.
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=837401].desc
   EN: Unless this unit is Staggered or Part Broken, take only half of Critical Damage.
   PL: o ile ta jednostka nie jest w Przełamaniu i nie ma zniszczonej Części, otrzymuje tylko połowę obrażeń krytycznych.

156. [AI · desc] 이번 턴에 서글픈 포옹의 턴 종료 시 효과로 흐트러졌다면, 다음 턴 시작 시 [FaintMemory] 10 얻음
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=837903].desc
   EN: If this unit was Staggered due to the Turn End effect of A Sad Embrace, gain 10 [FaintMemory] at the next Turn Start
   PL: jeżeli Przełamanie nastąpiło przez efekt końca tury „A Sad Embrace”, na Początku następnej tury zyskuje 10 [FaintMemory]

157. [AI · desc] 80%, 60%, 40%가 되었을 때, 체력이 더이상 떨어지지 않고 패턴이 변경됨\n패턴 변경 시, 흐트러짐 상태가 해제되고 다음 턴에 속도가 10이됨
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=838001].desc
   EN: Upon hitting 80%, 60%, and 40% HP, no longer take damage and gain a new pattern\nUpon gaining a new pattern, recover from Stagger and raise Speed to 10 next turn
   PL: przy 80%, 60% i 40% HP przestaje tracić HP i przybiera nowy wzorzec\npo zmianie wzorca dochodzi do siebie z Przełamania, a Szybkość w następnej turze wynosi 10

158. [AI · name] 경혈
   źródło: Passives_Abnormality-a1c7p3.json :: dataList[id=838005].name
   EN: Hardblood
   PL: Twarda krew

159. [AI · desc] 인격의 체력이 1 이하가 되면, 전투에서 후퇴시킴
   źródło: Passives_Abnormality-a1c8p2.json :: dataList[id=113708].desc
   EN: When an Identity's HP drops to 1 or below, retreat them from the Encounter
   PL: gdy HP Tożsamości spadnie do 1 lub mniej, wycofuje ją z walki

160. [AI · desc] 매 턴 시작 시, 본체와 부위에 보호막 900을 얻음.\n- 홍루에게 [Teaching]이 있으면, 수치당 300을 감소해서 얻음\n- 홍루에게 [Teaching] 3 이상있으면, 이후 전투동안 보호막을 얻지 않음
   źródło: Passives_Abnormality-a1c8p2.json :: dataList[id=114107].desc
   EN: Every Turn Start: Core and Part gain 900 Shield.\n- When Hong Lu has [Teaching], lose 300 Shield per Stack on Hong Lu\n- When Hong Lu has 3+ [Teaching], this unit does not gain Shield for the rest of the Encounter
   PL: na każdym Początku tury Korpus i Części zyskują 900 Tarczy.\n- o 300 mniej za każdy [Teaching] Hong Lu\n- jeżeli Hong Lu ma 3+ [Teaching], ta jednostka nie zyskuje Tarczy do końca walki

161. [AI · desc] 이번 전투에서 자신의 체력이 최대 체력의 절반 이하가 되는 피해를 받으면 해당 피해를 받지 않고 턴이 즉시 종료되며, 등장 순서의 제일 뒤로 이동함 (흐트러짐 상태일 경우, 즉시 해제)\n\n등장할 적이 더 이상 없거나 충분하지 않으면 (이번 턴에 사망한 적이 추가로 등장할 적의 수보다 많은 경우), 이 효과가 발동하지 않음
   źródło: Passives_Abnormality-a1c8p2.json :: dataList[id=115904].desc
   EN: In this Encounter, if this unit takes damage that brings this unit's HP down to half or less, nullify that damage and end the turn. Then, move to the rearmost position of the Substitution order (when Staggered, recover immediately)\n\nIf there are no more enemies to Substitute in, or if there aren't enough of them left, (as in, if there are more dead enemies this turn than there are waiting to Substitute into the Encounter) this effect does not activate
   PL: w tej walce, jeżeli ta jednostka otrzymuje obrażenia sprowadzające jej HP do połowy lub mniej, niweluje te obrażenia, natychmiast kończy turę i przesuwa się na sam koniec kolejki pojawiania (jeżeli jest w Przełamaniu, natychmiast z niego dochodzi do siebie)\n\njeżeli nie ma już wrogów do zastąpienia albo jest ich za mało (tzn. jeżeli liczba wrogów zabitych w tej turze przewyższa liczbę oczekujących na pojawienie się), ten efekt nie uruchamia się

162. [AI · desc] 턴 시작 시 자신의 체력이 50% 이하면, 무작위 사씨 가문 사병을 1명 희생하여 (자신의 최대 체력 10% + 희생한 대상의 최대 체력 50%)만큼 체력을 회복하고 정신력 25만큼 회복, 흐트러짐 상태에서 해제됨 (턴 당 1회)
   źródło: Passives_Abnormality-a1c8p2.json :: dataList[id=116001].desc
   EN: Turn Start: if this unit has 50% or less HP, sacrifice a random Shi Family Mercenary to heal (10% of this unit's HP + 50% of the sacrificed unit's HP) HP, heal 25 SP, and recover from Stagger (once per turn)
   PL: na Początku tury, jeżeli HP jednostki wynosi 50% lub mniej, poświęca losowego Shi Family Mercenary, by przywrócić HP równe (10% Maks. HP tej jednostki + 50% Maks. HP poświęconej jednostki), przywraca 25 SP i dochodzi do siebie z Przełamania (1 raz na turę)

163. [AI · desc] 적에게 자신의 공격 적중 시, [GazeReplica] 1 부여 (인격 당 턴 당 1회)\n적에게 자신이 공격당하면, 공격자에게 [GazeReplica] 1 부여 (인격 당 턴 당 1회)\n턴 시작시 홍루가 전투에 등장해 있으면, 홍루에게 [GazeReplica] 1 부여
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=113501].desc
   EN: On Hit against an enemy, inflict 1 [GazeReplica] (once per Identity per turn)\nWhen attacked by an enemy, inflict 1 [GazeReplica] against the attacker (once per Identity per turn)\nTurn Start: if Hong Lu is on the field, inflict 1 [GazeReplica] against Hong Lu
   PL: przy trafieniu własnym atakiem we wroga nakłada 1 [GazeReplica] (1 raz na Tożsamość na turę)\ngdy zostaje zaatakowana przez wroga, nakłada 1 [GazeReplica] atakującemu (1 raz na Tożsamość na turę)\nna Początku tury, jeżeli Hong Lu jest na polu bitwy, nakłada 1 [GazeReplica] Hong Lu

164. [AI · name] 엄지 간부 카포 IIII
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114501].name
   EN: The Thumb's Officer, Capo IIII
   PL: Oficer Kciuka, Capo IIII

165. [AI · name] 동부십검
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114502].name
   EN: Ten Blades of the East
   PL: Dziesięć Ostrzy Wschodu

166. [AI · desc] 턴 시작 시, 이전 턴에 자신에게 가장 많은 피해를 입힌 대상에게 [Prey] 1 부여\n\n뇌횡이 [Prey]을 보유한 대상을 공격하여 공격 종료 시 대상이\n- 흐트러진 경우, 모든 적의 정신력이 10 감소하고 이번 턴과 다음 턴에 [ParryingResultDown] 1 부여 (턴당 1회)\n- 사망한 경우, 위의 효과가 1회 추가로 발동
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114503].desc
   EN: Turn Start: inflict 1 [Prey] against the target that dealt the most damage to this unit last turn\n\nAfter Lei Heng attacks the target with [Prey], if the target is:\n- Staggered, all enemies lose 10 SP and gain 1 [ParryingResultDown] for this turn and next turn (once per turn)\n- Defeated, activate the above effect once more
   PL: na Początku tury nakłada 1 [Prey] celowi, który zadał tej jednostce najwięcej obrażeń w poprzedniej turze\n\npo tym, jak Lei Heng zaatakuje cel z [Prey], jeżeli cel:\n- przeszedł w Przełamanie, wszyscy wrogowie tracą 10 SP i zyskują 1 [ParryingResultDown] w tej i następnej turze (1 raz na turę)\n- został pokonany, uruchamia powyższy efekt dodatkowy raz

167. [AI · name] 사냥감 선정
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114503].name
   EN: Chosen Prey
   PL: Wybór zwierzyny

168. [AI · name] 천퇴성도 [天退星刀]
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114504].name
   EN: Tiantui Star's Blade [天退星刀]
   PL: Ostrze Gwiazdy Tiantui

169. [AI · desc] 턴 종료 시점에 체력이 90% 이하가 되었거나 2번째 턴 종료 시, [BulletPropellant]을 장전하고 다음 턴에 패턴이 변경됨\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114505].desc
   EN: Turn End: at 90% or less HP, or at the end of the 2nd turn, reload [BulletPropellant] and gain a new pattern next turn\n- If this unit is Staggered, recover from Stagger
   PL: na koniec tury, jeżeli HP spadło do 90% lub mniej, albo na koniec 2. tury, ładuje [BulletPropellant] i przybiera nowy wzorzec w następnej turze\n- jeżeli jest w Przełamaniu, dochodzi do siebie z Przełamania

170. [AI · name] 호표탄 장전
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114505].name
   EN: Tigermark Round Reload
   PL: Ładowanie tygrysiego pocisku

171. [AI · desc] 턴 종료 시점에 체력이 80% 이하가 되었거나 4번째 턴 종료 시, 다음 턴에 패턴이 변경됨\n- 강력한 공격('쾌도난마')을 사용하며, 3번째 턴마다 반복함. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +10\n- 해당 턴 시작 시, [BattleSense] 25 얻음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114506].desc
   EN: Turn End: at 80% or less HP, or at the end of the 4th turn, gain a new pattern next turn\n- Use a powerful attack ('Tanglecleaver'), repeat every 3rd turn. +10 to Min & Max Speed for turns in which this unit uses this Skill\n- At the start of that turn, gain 25 [BattleSense]\n- If this unit is Staggered, recover from Stagger
   PL: na koniec tury, jeżeli HP spadło do 80% lub mniej, albo na koniec 4. tury, przybiera nowy wzorzec w następnej turze\n- używa potężnego ataku („Tanglecleaver”), powtarza go co 3. turę. Min. i Maks. Szybkość +10 w turach, w których używa tej Umiejętności\n- na Początku tej tury zyskuje 25 [BattleSense]\n- jeżeli jest w Przełamaniu, dochodzi do siebie z Przełamania

172. [AI · name] 뇌횡 [雷橫]
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114506].name
   EN: Lei Heng [雷橫]
   PL: Lei Heng

173. [AI · desc] 턴 종료 시점에 체력이 60% 이하가 되었거나 다음 턴에 강력한 공격('쾌도난마')을 이번 전투에서 두 번째로 사용할 예정이면, 다음 턴에 패턴이 변경됨\n- 해당 턴 시작 시, [Irritation] 1 얻음\n- 해당 턴 시작 시, [BulletPropellantSpecial] 18 얻고 즉시 장전\n· [BulletPropellantSpecial]을 전부 소모할 경우, 해당 효과가 [BulletPropellant]으로 변경되고 다음 턴에 엄격한 엄지 솔다토 2명을 소환하여 [BulletPropellantSpecial]을 보급받음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114507].desc
   EN: If this unit's HP dropped to 60% or below at Turn End, or if this unit is set to use a powerful attack ('Tanglecleaver') next turn for the second time this Encounter, gain a new pattern next turn\n- When that turn starts, gain 1 [Irritation]\n- When that turn starts, gain 18 [BulletPropellantSpecial] and reload immediately\n· If this unit spends all [BulletPropellantSpecial], convert the effect to [BulletPropellant] and summon 2 of "Stern Soldato of the Thumb" units next turn and have them supply this unit with [BulletPropellantSpecial]\n- When Staggered, recover from Stagger
   PL: jeżeli na koniec tury HP spadło do 60% lub mniej, albo jeżeli w następnej turze ma po raz drugi w tej walce użyć potężnego ataku („Tanglecleaver”), przybiera nowy wzorzec w następnej turze\n- na Początku tej tury zyskuje 1 [Irritation]\n- na Początku tej tury zyskuje 18 [BulletPropellantSpecial] i natychmiast je ładuje\n· jeżeli zużyje wszystkie [BulletPropellantSpecial], ten efekt zmienia się w [BulletPropellant], a w następnej turze przywołuje 2 jednostki „Stern Soldato of the Thumb”, które dostarczają jej [BulletPropellantSpecial]\n- jeżeli jest w Przełamaniu, dochodzi do siebie z Przełamania

174. [AI · name] 천퇴성 [天退星]
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114507].name
   EN: Tiantui Star [天退星]
   PL: Gwiazda Tiantui

175. [AI · desc] 턴 종료 시점에 체력이 40% 이하가 되었거나 다음 턴에 강력한 공격('쾌도난마')을 이번 전투에서 세 번째로 사용할 예정이면, 다음 턴에 패턴이 변경됨\n- 강력한 공격 '쾌도난마'가 '초절맹호살격난참'으로 변경됨. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +15\n- [BattleSense]이 [RestoredBattleSense]으로 변경\n- [Irritation]가 [HugeIrritation]으로 변경\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114508].desc
   EN: Turn End: at 40% or less HP, or if this unit is set to use a powerful attack ('Tanglecleaver') next turn for the third time this Encounter, gain a new pattern next turn\n- Replace the powerful attack 'Tanglecleaver' with 'Savage Tigerslayer's Perfected Flurry of Blades'. +15 to Min & Max Speed for turns in which this unit uses this Skill\n- Convert [BattleSense] to [RestoredBattleSense]\n- Convert [Irritation] to [HugeIrritation]\n- If this unit is Staggered, recover from Stagger
   PL: jeżeli na koniec tury HP spadło do 40% lub mniej, albo jeżeli w następnej turze ma po raz trzeci w tej walce użyć potężnego ataku („Tanglecleaver”), przybiera nowy wzorzec w następnej turze\n- potężny atak „Tanglecleaver” zmienia się w „Savage Tigerslayer's Perfected Flurry of Blades”. Min. i Maks. Szybkość +15 w turach, w których używa tej Umiejętności\n- [BattleSense] zmienia się w [RestoredBattleSense]\n- [Irritation] zmienia się w [HugeIrritation]\n- jeżeli jest w Przełamaniu, dochodzi do siebie z Przełamania

176. [AI · name] 소지 천퇴성 뇌횡
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114508].name
   EN: Lei Heng, The Pinky's Tiantui Star
   PL: Lei Heng, Gwiazda Tiantui Małego Palca

177. [AI · name] 삽시호 [揷翅虎]
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114510].name
   EN: Chachihu [揷翅虎]
   PL: Chachihu

178. [AI · name] 천퇴성도 오버히트
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114512].name
   EN: Tiantui Star's Blade - Overheat
   PL: Ostrze Gwiazdy Tiantui - przegrzanie

179. [AI · desc] 홍루 사망 시 전투 패배. 모든 스킬이 홍루를 우선 타겟팅함
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=114602].desc
   EN: Lose Encounter when Hong Lu dies. All Skills prioritize Hong Lu
   PL: porażka w walce, gdy Hong Lu ginie. wszystkie Umiejętności wskazują Hong Lu jako cel priorytetowy

180. [AI · desc] 체력이 0이 되면, 몸통 부위가 다음 턴에 흐트러짐 상태가 됨\n이후 적출된 상태가 되고, 몸통 부위가 [Vulnerable] 2를 얻음
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=115208].desc
   EN: At 0 HP, the Body Part becomes Staggered next turn\nThen, this Part becomes Severed, and the Body Part gains 2 [Vulnerable]
   PL: przy 0 HP, Część Korpusu przechodzi w Przełamanie w następnej turze\nnastępnie zostaje wycięta, a Część Korpusu zyskuje 2 [Vulnerable]

181. [AI · name] 맹호표탄 지원
   źródło: Passives_Abnormality-a1c8p3.json :: dataList[id=117101].name
   EN: Savage Tigermark Support
   PL: Wsparcie dzikim tygrysim pociskiem

182. [AI · name] 기세[묘]
   źródło: Passives_Abnormality-a1c9116.json :: dataList[id=112602].name
   EN: Vigor [Mao]
   PL: Impet [Mao]

183. [AI · name] 각력[묘]
   źródło: Passives_Abnormality-a1c9116.json :: dataList[id=112603].name
   EN: Strider [Mao]
   PL: Siła nóg [Mao]

184. [AI · name] 압도[묘]
   źródło: Passives_Abnormality-a1c9116.json :: dataList[id=112604].name
   EN: Dominator [Mao]
   PL: Przytłoczenie [Mao]

185. [AI · name] 원한 문신
   źródło: Passives_Abnormality-a1c9116.json :: dataList[id=112702].name
   EN: Vengeance Tattoo
   PL: Tatuaż urazy

186. [AI · name] 앙갚음 장부
   źródło: Passives_Abnormality-a1c9116.json :: dataList[id=112704].name
   EN: The Book of Vengeance
   PL: Księga zemsty

187. [AI · name] 머리 털기
   źródło: Passives_Abnormality-a1c9116.json :: dataList[id=112707].name
   EN: Brush it Off
   PL: Otrząsnąć się

188. [AI · desc] 흐트러짐 상태가 되면, 모든 [Charge] 횟수 잃음.
   źródło: Passives_Abnormality-a1c951.json :: dataList[id=811302].desc
   EN: Lose all [Charge] Count when this unit is Staggered.
   PL: traci wszystkie Liczniki [Charge], gdy przechodzi w Przełamanie.

189. [AI · desc] 3턴마다 료슈를 제외한 나머지 적들을 우선으로 무작위 1명을 지정하여, 속도를 1로 만들고 모든 스킬의 타겟으로 지정한다\n(흐트러짐으로 발동되지 못한 경우, 다음 턴에 발동한다)
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130604].desc
   EN: Every 3 turns, select a random enemy (except Ryōshū), reduce their Speed to 1, and target it with all of this unit's Skills\n(If this effect could not be activated due to Stagger, activate it next turn)
   PL: co 3 tury wskazuje losowego wroga (poza Ryōshū) jako priorytet, ustala jego Szybkość na 1 i wskazuje go celom wszystkich Umiejętności\n(jeżeli efekt nie mógł się uruchomić z powodu Przełamania, uruchamia się w następnej turze)

190. [AI · desc] 요정이 죽었을 때, 모든 인격이 다음 턴에 [Breath] 5, [Breath] 횟수 2 얻음
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130806].desc
   EN: When the Fairy is killed, all Identities gain 5 [Breath] and +2 [Breath] Count next turn
   PL: gdy Wróżka ginie, wszystkie Tożsamości zyskują 5 [Breath] i 2 Licznika [Breath] w następnej turze

191. [AI · desc] 두 번째 턴부터 일정 턴마다 4개의 무작위 차원을 소환하여 몸을 숨김.\n- 모든 부위가 흐트러짐 상태이면, 다음 턴에 발동\n- 차원으로 몸을 숨긴 상태에서는 흐트러짐 상태가 되지 않음.
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130901].desc
   EN: Starting from turn 2, this unit summons 4 random Dimensions and hides\n- When all Parts are Staggered, this effect activates next turn\n- Cannot be Staggered while hidden inside a 'Dimensional Rift'.
   PL: od 2. tury, co kilka tur przywołuje 4 losowe Wymiary i się ukrywa.\n- jeżeli wszystkie Części są w Przełamaniu, efekt uruchamia się w następnej turze\n- ukryta wewnątrz „Dimensional Rift” nie może przejść w Przełamanie.

192. [AI · desc] 차원이 모두 파괴되면, 다음 턴에 차원에서 빠져나와 자신을 드러냄\n이후 [Charge] 횟수 5를 잃고, 모든 부위가 흐트러짐 손상 30을 입음
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130902].desc
   EN: When all 'Dimensional Rifts' are broken, this unit voluntarily emerges from a 'Dimensional Rift' next turn\nAfterward, this unit loses 5 [Charge] Count and all of its Parts' Stagger Thresholds are raised by 30
   PL: gdy wszystkie Wymiary zostaną zniszczone, ta jednostka dobrowolnie wydostaje się z „Dimensional Rift” w następnej turze i się ujawnia\nnastępnie traci 5 Licznika [Charge], a wszystkie jej Części otrzymują 30 obrażeń Próg Przełamania

193. [AI · desc] 공격 스킬 종료시, 각 대상에게 (크리티컬로 적중한 참격 코인 개수 x 10)만큼 참격 피해 (해당 피해로는 흐트러지지 않음)
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131801].desc
   EN: Attack Skill End: Deal (# of Slash Coins that hit Critically x 10) Slash damage against each target (cannot be Staggered due to this damage)
   PL: koniec Umiejętności ataku: zadaje każdemu celowi obrażenia Cięcia równe (liczba Monet Cięcia trafiających krytycznie x 10) (te obrażenia nie powodują Przełamania)

194. [AI · desc] 턴 시작 시, 자신이 흐트러짐 상태가 아니면 [Protection] 2, [DefenseUp] 10 얻고 보호막을 현재 체력의 10%만큼 얻음\n\n이번 전투에서 ‘억압당한 육체’ 사용 횟수 1당, 위 효과로 얻는 [Protection] 1, [DefenseUp] 5, 보호막 수치 5% 감소
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131901].desc
   EN: Turn Start: if this unit isn't Staggered, gain 2 [Protection], 10 [DefenseUp], and Shield HP equal to 10% of this unit's current HP\n\nEvery time this unit uses "Repressed Flesh" Skill in this Encounter, gain 1 fewer [Protection], 5 fewer [DefenseUp], and reduce the percentage mentioned above by 5%
   PL: na Początku tury, jeżeli ta jednostka nie jest w Przełamaniu, zyskuje 2 [Protection], 10 [DefenseUp] i HP Tarczy równe 10% aktualnego HP jednostki\n\nza każde użycie Umiejętności „Repressed Flesh” w tej walce ten efekt daje o 1 mniej [Protection], o 5 mniej [DefenseUp] i zmniejsza wspomniany procent o 5%

195. [AI · desc] 자신이 흐트러짐 상태가 아닐 때, 공격자의 마지막 코인으로 피격 시 효과 발동\n- 공격자에게 해당 코인으로 받은 피해량의 20%만큼 관통 피해를 입히고 출혈 2 부여 (스킬당 최대 피해 100)\n- 이 효과의 피해로 대상이 흐트러지지 않음
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131902].desc
   EN: If this unit isn't Staggered, when hit by the last Coin of an attacker, activate the following:\n- Deal Pierce damage by 20% of the said Coin's damage and inflict 2 [Laceration] (max damage per Skill: 100)\n- Damage from this effect cannot Stagger the target
   PL: jeżeli ta jednostka nie jest w Przełamaniu, przy otrzymaniu trafienia ostatnią Monetą atakującego uruchamia następujący efekt:\n- zadaje atakującemu obrażenia Przebiciem równe 20% obrażeń otrzymanych tą Monetą i nakłada 2 [Laceration] (maks. obrażeń na Umiejętność: 100)\nobrażenia z tego efektu nie mogą Przełamać celu

196. [AI · desc] 등장 시 정신력 30 회복\n\n자신의 체력이 60% 남았을 때, 흐트러짐 상태를 해제하고 이번 턴을 종료함 (전투당 1회)
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131903].desc
   EN: Upon entry, heal 30 SP\n\nAt 60% HP, recover from Stagger and end the turn (once per Encounter)
   PL: przy pojawieniu się przywraca 30 SP\n\nprzy 60% HP dochodzi do siebie z Przełamania i kończy tę turę (1 raz na walkę)

197. [AI · desc] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%\n[Laceration]로 받는 피해량 -50%
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=131904].desc
   EN: Take -30% HP, SP damage from [Combustion], [Burst], [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nTake -50% damage from [Laceration]
   PL: otrzymuje o 30% mniej obrażeń HP i SP od [Combustion], [Burst] i [Sinking]; otrzymuje o 30% mniej wzrostu Próg Przełamania od [Vibration]\notrzymuje o 50% mniej obrażeń od [Laceration]

198. [AI · desc] 똬리 틀기 사용 후 보호막을 전부 소모할 시 [SelfCharge] 전부 소모\n모든 부위가 다음 턴에 흐트러짐 상태가 됨
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132103].desc
   EN: After using 'Coil Up', if the Shield is exhausted, spend all [SelfCharge]\nAll parts become Staggered next turn
   PL: po użyciu „Coil Up”, jeżeli Tarcza została zużyta, zużywa wszystkie [SelfCharge]\nwszystkie Części przechodzą w Przełamanie w następnej turze

199. [AI · desc] 스테이지 시작시, [TimeEntangleFour] 얻음\n패턴의 첫 턴 시작시 [TimeGapAb]를 ([TimeEntangleDesc] 단계 x 400)만큼 얻음\n([TimeEntangleDesc] 단계 당 1회)\n\n[TimeEntangleDesc] 3, 4단계에서 <color=#ff6000><mark=#ff000040><b><u>[TimeGapAb]를 모두 잃으면 패턴이 변경되고, 다음 턴 동안 흐트러짐</u></b></mark></color>\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132203].desc
   EN: Encounter Start: Gain [TimeEntangleFour]\nAt the start of the first turn of each pattern, gain [TimeGapAb] equal to ([TimeEntangleDesc] stage x 400) (once per [TimeEntangleDesc] stage)\n\nAt stage 3 and 4 [TimeEntangleDesc], <color=#ff6000><mark=#ff000040><b><u>if this unit loses all [TimeGapAb], the pattern changes and become Staggered for the next turn</u></b></mark></color>\n\nTake -30% HP, SP damage from [Combustion], [Laceration], [Burst], and [Sinking]; -30% to Stagger Threshold raised by [Vibration]
   PL: Początek walki: zyskuje [TimeEntangleFour]\nna Początku pierwszej tury każdego wzorca zyskuje [TimeGapAb] równy (Etap [TimeEntangleDesc] x 400) (1 raz na Etap [TimeEntangleDesc])\n\nna Etapie 3 i 4 [TimeEntangleDesc], <color=#ff6000><mark=#ff000040><b><u>jeżeli jednostka straci wszystkie [TimeGapAb], wzorzec się zmienia, a ona przechodzi w Przełamanie na następną turę</u></b></mark></color>\n\notrzymuje o 30% mniej obrażeń HP i SP od [Combustion], [Laceration], [Burst] i [Sinking]; otrzymuje o 30% mniej wzrostu Próg Przełamania od [Vibration]

200. [AI · desc] 자신의 코인 적중 시, (해당 코인 최종 피해량 / 10)만큼 참격 피해 (자신의 [TimeEntangleDesc] 단계만큼 발동. 이 피해로 흐트러지지 않음)
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132204].desc
   EN: On hit with this unit's Coin, deal Slash damage equal to (the Coin's final damage / 10)\n- This effect activates ([TimeEntangleDesc] stage) times; damage from this effect cannot Stagger target
   PL: przy trafieniu Monetą tej jednostki zadaje obrażenia Cięcia równe (końcowe obrażenia tej Monety / 10)\n- ten efekt uruchamia się tyle razy, ile wynosi Etap [TimeEntangleDesc]; obrażenia z tego efektu nie mogą Przełamać celu

201. [AI · desc] 공격 스킬 종료시, 각 대상에게 (크리티컬로 적중한 참격 코인 개수 x 10)만큼 참격 피해 (이 피해로 흐트러지지 않음)\n\n공격 스킬 종료시, 자신이 보유한 20을 초과하는 [Breath]을 전부 소모하여 소모값만큼 대상에게 [PhantomIncision] 부여
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132205].desc
   EN: Attack Skill End: Deal (# of Slash Coins that hit Critically x 10) Slash damage against each target) (damage from this effect cannot Stagger target)\n\nAttack Skill End: Consume every surplus [Breath] Potency past 20 on self and inflict [PhantomIncision] to target by [Breath] Potency consumed
   PL: koniec Umiejętności ataku: zadaje każdemu celowi obrażenia Cięcia równe (liczba Monet Cięcia trafiających krytycznie x 10) (obrażenia z tego efektu nie mogą Przełamać celu)\n\nkoniec Umiejętności ataku: zużywa całą nadwyżkę Siły [Breath] ponad 20 i nakłada tyle [PhantomIncision] celowi, ile zużyto Siły [Breath]

202. [AI · desc] 턴 종료 시 [BlessingOfIndexPrescriptEnemy]가 3/6/9거나 체력이 90%/75%/60% 이하면,\n- [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3] 얻음\n- 정신력이 45로 증가\n- <color=#ff6000><mark=#ff000040><b><u>보유한 [PressureOfPrescript] 전부 소모</u></b></mark></color>, 흐트러짐 해제\n- 처음으로 [UnlockBuff_Base] 획득한 다음 턴에 [BlessingOfIndexPrescriptEnemy] 1 얻음\n\n체력 조건으로 [UnlockBuff_Base] 획득 시\n- (증가한 정신력/15)만큼 [KarmaOfIndexStudent] 얻음\n- [BlessingOfIndexPrescriptEnemy]가 3/6/9 미만이면, 3/6/9로 변경,\n증가한 수치 1당 다음 턴 시작 시 [DefenseDown] 1, [KarmaOfIndexStudent] 2 얻음\n\n강력한 공격을 사용하는 턴의 속도 최솟값, 최댓값 +10
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132503].desc
   EN: Turn End: At 3/6/9 [BlessingOfIndexPrescriptEnemy] or at 90%-/75%-/60%- HP,\n- Gain [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3]\n- Heal to 45 SP\n- <color=#ff6000><mark=#ff000040><b><u>Consume all [PressureOfPrescript]</u></b></mark></color> and recover from Stagger\n- Gain 1 [BlessingOfIndexPrescriptEnemy] in the turn after [UnlockBuff_Base] was gained for the first time\n\nIf [UnlockBuff_Base] was gained based on HP conditional above,\n- Gain [KarmaOfIndexStudent] by (sum of healed SP / 15)\n- Increase [BlessingOfIndexPrescriptEnemy] to 3/6/9 if this unit had less than 3/6/9 [BlessingOfIndexPrescriptEnemy]; gain 1 [DefenseDown] and 2 [KarmaOfIndexStudent] next turn for every [BlessingOfIndexPrescriptEnemy] Stack gained\n\nMin & Max Speed +10 in the turn this unit uses its powerful attack
   PL: na koniec tury, przy 3/6/9 [BlessingOfIndexPrescriptEnemy] albo przy HP równym 90%/75%/60% lub mniej:\n- zyskuje [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3]\n- przywraca SP do 45\n- <color=#ff6000><mark=#ff000040><b><u>zużywa wszystkie [PressureOfPrescript]</u></b></mark></color> i dochodzi do siebie z Przełamania\n- w turze po pierwszym uzyskaniu [UnlockBuff_Base] zyskuje 1 [BlessingOfIndexPrescriptEnemy]\n\njeżeli [UnlockBuff_Base] zostało uzyskane dzięki warunkowi HP opisanemu powyżej:\n- zyskuje (przywrócone SP / 15) [KarmaOfIndexStudent]\n- jeżeli jednostka miała mniej niż 3/6/9 [BlessingOfIndexPrescriptEnemy], zwiększa [BlessingOfIndexPrescriptEnemy] do 3/6/9; za każdy zyskany Licznik [BlessingOfIndexPrescriptEnemy] zyskuje 1 [DefenseDown] i 2 [KarmaOfIndexStudent] w następnej turze\n\nMin. i Maks. Szybkość +10 w turze użycia potężnego ataku

203. [AI · desc] 턴 시작 시 [UnlockBuff_Base]이 있고, 정신력이 25 이상이면,\n정신력을 15 소모하여 개화[TabExplain] E.G.O::대행 상태가 되고, 흐트러짐 해제\n- 해당 상태 동안 내성 변경, [Blandishment_Enemy] 얻음\n- 턴 시작 시 정신력이 0 이하면, 개화[TabExplain] E.G.O::대행 상태 해제
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132504].desc
   EN: Turn Start: if this unit has [UnlockBuff_Base] and is at 25+ SP, consume 15 SP to enter Effloresced[TabExplain] E.G.O::Procuration state and recover from Stagger\n- Gain [Blandishment_Enemy] and a different set of Resistance values while in this state\n- Turn Start: at 0 or less SP, exit Effloresced[TabExplain] E.G.O::Procuration state
   PL: na Początku tury, jeżeli ta jednostka ma [UnlockBuff_Base] i SP równe 25 lub więcej, zużywa 15 SP, by wejść w stan Effloresced[TabExplain] E.G.O::Procuration, i dochodzi do siebie z Przełamania\n- w tym stanie zyskuje [Blandishment_Enemy] i inny zestaw wartości Odporności\n- na Początku tury przy SP równym 0 lub mniej wychodzi ze stanu Effloresced[TabExplain] E.G.O::Procuration

204. [AI · desc] 전장에 베스파 등장 시,\n- 특정 턴이 되어 등장 시 [UnlockBuff_Base] 단계가 2 미만이면, [UnlockBuff_3] 얻고, 정신력을 45까지 회복, 흐트러짐 해제\n- [Blandishment_Shin_Enemy], 최대 체력의 50%만큼 보호막 얻음 (이번 전투 동안 유지)\n- '해금[TabExplain]' 패시브의 [PressureOfPrescript] 소모 효과 비활성화\n- [PressureOfPrescript]이 [PressureOfPrescript_2nd]으로 변경되고, 최대로 증가\n- 턴 시작 시 [PressureOfPrescript_2nd] 1 얻음\n- 이후 정신력이 0 미만으로 감소하지 않음\n\n체력이 20% 이하가 될 때, [PressureOfPrescript_2nd]이 최대로 증가
   źródło: Passives_Abnormality-a1c9p2.json :: dataList[id=132505].desc
   EN: When Vespa enters the battlefield:\n- If [UnlockBuff_Base] is below stage II, gain [UnlockBuff_3], heal SP to 45, and recover from Stagger\n- Gain 1 [Blandishment_Shin_Enemy] and gain Shield equal to 50% of max HP (lasts for the rest of this Encounter)\n- Disable the [PressureOfPrescript] cost of activating the 'Unlock[TabExplain]' Passive\n- Intensify [PressureOfPrescript] to [PressureOfPrescript_2nd] and max out its Stack\n- Turn Start: Gain 1 [PressureOfPrescript_2nd]\n- Then, this unit's SP does not drop below 0\n\nAt 20% or less HP, max out [PressureOfPrescript_2nd] Stack
   PL: gdy Vespa pojawia się na polu bitwy:\n- jeżeli pojawia się w określonej turze z [UnlockBuff_Base] poniżej Etapu II, zyskuje [UnlockBuff_3], przywraca SP do 45 i dochodzi do siebie z Przełamania\n- zyskuje 1 [Blandishment_Shin_Enemy] i Tarczę równą 50% Maks. HP (utrzymuje się przez tę walkę)\n- wyłącza koszt [PressureOfPrescript] aktywacji Pasywu „Unlock[TabExplain]”\n- [PressureOfPrescript] zmienia się w [PressureOfPrescript_2nd] i osiąga maksimum\n- na Początku tury zyskuje 1 [PressureOfPrescript_2nd]\n- od tej pory SP tej jednostki nie spada poniżej 0\n\nprzy HP równym 20% lub mniej, [PressureOfPrescript_2nd] osiąga maksimum

205. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%\n[AccelBullet]이 1 이상이면, [AccelBullet]을 소모하는 스킬의 피해량 +30%, 보호막에 입히는 피해량 +150%\n[AccelBullet] 소모한 수치 1당, [Breath] 4 얻음\n[AccelBullet]을 소모하는 코인을 굴릴 때, 가속탄이 없는 경우에도 공격을 취소하지 않음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131404].desc
   EN: Take -30% HP, SP damage from [Combustion], [Laceration], [Burst], [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nAt 1+ [AccelBullet], Skills that spend [AccelBullet] deal +30% damage and deal +150% damage against Shields\nGain 4 [Breath] for every [AccelBullet] spent\nWhen flipping a Coin that spends [AccelBullet], does not cancel the attack even if this unit does not have Acceleration Round
   PL: otrzymuje o 30% mniej obrażeń HP i SP od [Combustion], [Laceration], [Burst] i [Sinking]; otrzymuje o 30% mniej wzrostu Próg Przełamania od [Vibration]\nprzy 1+ [AccelBullet], Umiejętności zużywające [AccelBullet] zadają +30% obrażeń i zadają +150% obrażeń Tarczom\nzyskuje 4 [Breath] za każdy zużyty [AccelBullet]\nprzy rzucie Monety zużywającej [AccelBullet] nie przerywa ataku, nawet jeżeli jednostka nie ma Acceleration Round

206. [AI · desc] 턴 시작 시 흐트러짐 상태면 흐트러짐을 해제\n\n무작위 수감자 1명을 지정하여, [TeachersPrey]을 부여\n- 이후 4턴마다 1번씩 발동\n- 스킬 ‘처분’으로 대상을 처치할 시 다음 턴에 다시 발동
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=131410].desc
   EN: Turn Start: If this unit is Staggered, recover from Stagger\n\nSelect a random Sinner and inflict [TeachersPrey]\n- Activates every 4 turns after the initial activation\n- If this unit kills the target with the Skill "Disposal," activate it again next turn
   PL: na Początku tury, jeżeli jest w Przełamaniu, dochodzi do siebie z Przełamania\n\nwskazuje losowego Grzesznika i nakłada [TeachersPrey]\n- uruchamia się co 4 tury po pierwszym uruchomieniu\n- jeżeli zabije cel Umiejętnością „Disposal”, uruchamia się ponownie w następnej turze

207. [AI · flavor] 특색과의 전투는 그를 분명 강하게 만들었을것이다.\n살아남아 그 경험을 양분으로 삼을수만 있다면
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132601].flavor
   EN: Meeting a Color Fixer in battle is doubtless an experience that will elevate his skills to the next level.\nIf he survives this battle, that is.
   PL: Spotkanie z Barwnym Fikserem w walce to niewątpliwie doświadczenie, które podniesie jego umiejętności na wyższy poziom.\no ile przeżyje tę walkę.

208. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst]로 받는 피해량 -30% (소수점 버림)\n받는 흐트러짐 피해량 - 50% (소수점 버림)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132701].desc
   EN: Takes -30% damage from [Combustion], [Laceration], [Vibration], and [Burst] (rounded down)\n-50% to the amount of Stagger Threshold raised (rounded down)
   PL: otrzymuje o 30% mniej obrażeń od [Combustion], [Laceration], [Vibration] i [Burst] (zaokrąglając w dół)\notrzymuje o 50% mniej wzrostu Próg Przełamania (zaokrąglając w dół)

209. [AI · name] 앙갚음 장부
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=132702].name
   EN: The Book of Vengeance
   PL: Księga zemsty

210. [AI · desc] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제. 이후 [CrimsonTakeDamageUp] 2 얻고 다음 턴까지 ‘설치 미술 제 3호 ‘간이늑골’’ 사용 불가능 (전투당 1회)\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133101].desc
   EN: Take -30% HP, SP damage from [Combustion], [Burst], and [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nTake -50% damage from [Laceration]\n\nTurn Start: If this unit is Staggered, recover from Stagger. Afterward, gain 2 [CrimsonTakeDamageUp] and becomes unable to use 'Installation Art no. 3: Improvised Ribcage' until next turn (once per Encounter)\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: otrzymuje o 30% mniej obrażeń HP i SP od [Combustion], [Burst] i [Sinking]; otrzymuje o 30% mniej wzrostu Próg Przełamania od [Vibration]\notrzymuje o 50% mniej obrażeń od [Laceration]\n\nna Początku tury, jeżeli jest w Przełamaniu, dochodzi do siebie z Przełamania. następnie zyskuje 2 [CrimsonTakeDamageUp] i do następnej tury nie może użyć „Installation Art no. 3: Improvised Ribcage” (1 raz na walkę)\n\nna koniec tury zyskuje 1 [DefenseDown] w następnej turze za każde 4 [Combustion] jednostki (maks. 15)

211. [AI · desc] 자신의 체력이 50% 미만인 경우, 흐트러짐 상태를 해제하고 이번 턴을 종료함\n- 이 효과가 발동한 다음 턴 시작 시 마지막 스킬 슬롯에 ‘폐장 - 설치미술 제 1호 ‘당신들이 흩뿌린 살과 뼈가 객석이 되어’’ 장착
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133107].desc
   EN: At less than 50% HP, recover from Stagger and end this turn\n- Following the activation of this effect, equip 'Closing Time - Installation Art no. 1: Your Flesh and Bones as the Gallery's Seats' on this unit's last Skill Slot at the start of the next turn
   PL: przy HP niższym niż 50% dochodzi do siebie z Przełamania i kończy tę turę\n- po uruchomieniu tego efektu wyposaża „Closing Time - Installation Art no. 1: Your Flesh and Bones as the Gallery's Seats” na ostatnim slocie Umiejętności tej jednostki na początku następnej tury

212. [AI · name] 구속
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133201].name
   EN: Bondage
   PL: Więzy

213. [AI · desc] 흐트러짐 상태가 되면, 흐트러짐 상태를 해제하고 이번 턴을 종료함 (전투당 1회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133303].desc
   EN: When Staggered, recover from Stagger and end this turn (once per Encounter)
   PL: gdy przejdzie w Przełamanie, dochodzi do siebie z Przełamania i kończy tę turę (1 raz na walkę)

214. [AI · desc] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133601].desc
   EN: Take -30% HP, SP damage from [Combustion], [Burst], and [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nTake -50% damage from [Laceration]\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: otrzymuje o 30% mniej obrażeń HP i SP od [Combustion], [Burst] i [Sinking]; otrzymuje o 30% mniej wzrostu Próg Przełamania od [Vibration]\notrzymuje o 50% mniej obrażeń od [Laceration]\n\nna koniec tury zyskuje 1 [DefenseDown] w następnej turze za każde 4 [Combustion] jednostki (maks. 15)

215. [AI · desc] 턴 종료 시 [BlessingOfIndexPrescriptEnemy]가 6/9거나 체력이 80%/60% 이하면,\n- [UnlockBuff_2]/[UnlockBuff_3] 얻음\n- 정신력이 45로 증가\n- 보유한 [PressureOfPrescript] 전부 소모, 흐트러짐 해제\n\n체력 조건으로 [UnlockBuff_Base] 획득 시\n- (증가한 정신력/15)만큼 [KarmaOfIndexStudent] 얻음\n- [BlessingOfIndexPrescriptEnemy]가 6/9 미만이면, 6/9로 변경\n증가한 수치 1당 다음 턴 시작 시 [DefenseDown] 1, [KarmaOfIndexStudent] 2 얻음\n\n강력한 공격을 사용하는 턴의 속도 최솟값, 최댓값 +10
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133703].desc
   EN: Turn End: At 6/9 [BlessingOfIndexPrescriptEnemy] or at 80%-/60%- HP,\n- Gain [UnlockBuff_2]/[UnlockBuff_3]\n- Heal to 45 SP\n- Consume all [PressureOfPrescript] and recover from Stagger\n\nIf [UnlockBuff_Base] was gained based on HP conditional above,\n- Gain [KarmaOfIndexStudent] by (sum of healed SP / 15)\n- Increase [BlessingOfIndexPrescriptEnemy] to 6/9 if this unit had less than 6/9 [BlessingOfIndexPrescriptEnemy]; gain 1 [DefenseDown] and 2 [KarmaOfIndexStudent] next turn for every [BlessingOfIndexPrescriptEnemy] gained\n\nMin & Max Speed +10 in the turn this unit uses its powerful attack
   PL: na koniec tury, przy 6/9 [BlessingOfIndexPrescriptEnemy] albo przy HP równym 80%/60% lub mniej:\n- zyskuje [UnlockBuff_2]/[UnlockBuff_3]\n- przywraca SP do 45\n- zużywa wszystkie [PressureOfPrescript] i dochodzi do siebie z Przełamania\n\njeżeli [UnlockBuff_Base] zostało uzyskane dzięki warunkowi HP opisanemu powyżej:\n- zyskuje (przywrócone SP / 15) [KarmaOfIndexStudent]\n- jeżeli jednostka miała mniej niż 6/9 [BlessingOfIndexPrescriptEnemy], zwiększa [BlessingOfIndexPrescriptEnemy] do 6/9; za każdy zyskany [BlessingOfIndexPrescriptEnemy] zyskuje 1 [DefenseDown] i 2 [KarmaOfIndexStudent] w następnej turze\n\nMin. i Maks. Szybkość +10 w turze użycia potężnego ataku

216. [AI · desc] 공격 스킬 종료시, 각 대상에게 (크리티컬로 적중한 참격 코인 개수 x 10)만큼 참격 피해 (해당 피해로는 흐트러지지 않음)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133802].desc
   EN: Attack Skill End: Deal (# of Slash Coins that hit Critically x 10) Slash damage against each target (cannot be Staggered due to this damage)
   PL: koniec Umiejętności ataku: zadaje każdemu celowi obrażenia Cięcia równe (liczba Monet Cięcia trafiających krytycznie x 10) (te obrażenia nie powodują Przełamania)

217. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -50%\n해당 피해로는 흐트러짐이 발생하지 않음\n본체 잃은 체력 25%당, 턴 시작 시 [ResultReduction] 2 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133904].desc
   EN: Take -50% HP, SP damage from [Combustion], [Laceration], [Burst], and [Sinking]; -50% to Stagger Threshold raised by [Vibration]\nCannot be Staggered due to this damage\nTurn Start: Gain 2 [ResultReduction] for every 25% missing HP on the Core
   PL: otrzymuje o 50% mniej obrażeń HP i SP od [Combustion], [Laceration], [Burst] i [Sinking]; otrzymuje o 50% mniej wzrostu Próg Przełamania od [Vibration]\nte obrażenia nie powodują Przełamania\nna Początku tury zyskuje 2 [ResultReduction] za każde 25% brakującego HP Korpusu

218. [AI · desc] 체력이 50%가 되거나 흐트러짐 상태가 되면, 자신에게 걸린 부정적인 효과와 흐트러짐 상태를 해제하고 패턴이 변경됨\n이후 다음 효과 적용\n- 정신력이 0이 됨\n- [DefenseBug] 50 얻음\n- 패시브‘황제의 군세’를 통한 [OffenseBug] 부여량이 2배로 증가함
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133906].desc
   EN: At 50% HP, or when Staggered, recover from Stagger and remove all negative effects on this unit and gain a new pattern\nThen, gain the following effects:\n- Reset SP to 0\n- Gain 50 [DefenseBug]\n- Double the amount of [OffenseBug] inflicted by the Passive "The Emperor's Legion"
   PL: przy 50% HP albo przy przejściu w Przełamanie dochodzi do siebie z Przełamania, usuwa wszystkie negatywne efekty i przybiera nowy wzorzec\nnastępnie obowiązują następujące efekty:\n- SP wraca do 0\n- zyskuje 50 [DefenseBug]\n- ilość nakładanych przez Pasyw „The Emperor's Legion” [OffenseBug] rośnie dwukrotnie

219. [AI · desc] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제. 이후 [CrimsonTakeDamageUp] 2 얻음 (전투당 1회)\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134501].desc
   EN: Take -30% HP, SP damage from [Combustion], [Burst], and [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nTake -50% damage from [Laceration]\n\nTurn Start: If this unit is Staggered, recover from Stagger. Afterward, gain 2 [CrimsonTakeDamageUp] (once per Encounter)\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: otrzymuje o 30% mniej obrażeń HP i SP od [Combustion], [Burst] i [Sinking]; otrzymuje o 30% mniej wzrostu Próg Przełamania od [Vibration]\notrzymuje o 50% mniej obrażeń od [Laceration]\n\nna Początku tury, jeżeli jest w Przełamaniu, dochodzi do siebie z Przełamania. następnie zyskuje 2 [CrimsonTakeDamageUp] (1 raz na walkę)\n\nna koniec tury zyskuje 1 [DefenseDown] w następnej turze za każde 4 [Combustion] jednostki (maks. 15)

220. [AI · name] 적응
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137802].name ; dataList[id=137809].name
   EN: Adaptation
   PL: Adaptacja

221. [AI · name] 방어기제
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137803].name ; dataList[id=137810].name
   EN: Defense Mechanism
   PL: Mechanizm obronny

222. [AI · name] 확증편향
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137804].name
   EN: Confirmation Bias
   PL: Efekt potwierdzenia

223. [AI · name] 가설 정립
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137805].name
   EN: Establish Hypothesis
   PL: Postawienie hipotezy

224. [AI · name] 부적응
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137806].name ; dataList[id=137811].name
   EN: Maladaptation
   PL: Nieprzystosowanie

225. [AI · name] 엉성한 방어기제
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137807].name
   EN: Inadequate Defense Mechanism
   PL: Nieudolny mechanizm obronny

226. [AI · name] 자기 의심
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=137808].name
   EN: Self-doubt
   PL: Zwątpienie w siebie

227. [AI · desc] 스테이지 시작 시 정신력이 -15로 감소하고, [LegStrengthHorse] 3, [CrazyWei] 1 얻음\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50% (소수점 버림)\n\n자신의 [SuperCoin]이 파괴된 채 적중시, 대상의 [Burst] 효과를 발동하지 않음 (횟수 차감 없음)\n\n흐트러진 적에게 피해량 +50%
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124701].desc
   EN: Encounter Start: reset this unit's SP to -15 and gain 3 [LegStrengthHorse] and 1 [CrazyWei]\nTake -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] (rounded down)\n\nIf this unit hits with a Cracked [SuperCoin], it does not activate the target's [Burst] effect (does not consume Count either)\n\nDeal +50% damage against Staggered enemies
   PL: Początek walki: SP tej jednostki zostaje ustalone na -15, zyskuje 3 [LegStrengthHorse] i 1 [CrazyWei]\notrzymuje o 50% mniej obrażeń od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] (zaokrąglane w dół)\n\nprzy trafieniu rozbitym [SuperCoin]em nie uruchamia efektu [Burst] celu (nie zużywa też jego Licznika)\n\nzadaje +50% obrażeń Przełamanym wrogom

228. [AI · desc] 스테이지 시작 시 정신력이 10으로 증가함\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50% (소수점 버림)\n\n수감자에게 받는 피해량 -30%\n\n전 턴에 [SipOfAlcoholJin]을 2 이상 얻었다면 턴 시작 시 자신의 잃은 체력 10%당 정신력 5 회복 (최대 40)\n\n페이즈 변환 시 자신이 흐트러짐 상태라면 해제함
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=127204].desc
   EN: Encounter Start: reset this unit's SP to 10\nTake -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] (rounded down)\n\nTake -30% damage from Sinners\n\nIf this unit gained 2 or more [SipOfAlcoholJin] last turn, heal 5 SP for every 10% missing HP at Turn Start (max 40)\n\nWhen entering a new phase, if this unit is Staggered, recover from Stagger
   PL: Początek walki: SP tej jednostki zostaje ustalone na 10\notrzymuje o 50% mniej obrażeń od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] (zaokrąglane w dół)\n\notrzymuje o 30% mniej obrażeń od Grzeszników\n\njeżeli w poprzedniej turze jednostka zyskała 2 lub więcej [SipOfAlcoholJin], na Początku tury przywraca 5 SP za każde 10% brakującego HP (maks. 40)\n\nprzy wejściu w nową fazę, jeżeli jednostka jest w Przełamaniu, dochodzi do siebie z Przełamania

229. [AI · desc] 공격 적중 시 대상이 흐트러짐 상태에 빠지면, 다음 턴에 [Binding] 2 부여 (턴당 1회)
   źródło: Passives_Abnormality-exme.json :: dataList[id=144803].desc
   EN: On Hit, if target is Staggered, inflict 2 [Binding] next turn (once per turn)
   PL: przy trafieniu, jeżeli cel wpada w Przełamanie, nakłada 2 [Binding] w następnej turze (1 raz na turę)

230. [AI · desc] 스테이지 시작시 [ChoiSwordsmanship] 5 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>3턴 마다 자신의 본국태세를 변경함</color></mark></b></u>\n\n턴 종료시 보호막을 보유한 상태면, 다음 턴에 [Breath] 5, [Breath] 횟수 2 얻음\n\n아래 조건 만족 시 ‘본국궁 - 살 날리기’가 포함된 패턴을 사용함\n- 2턴 연속으로 모든 합에서 졌을 시 (일방 공격은 체크하지 않음) \n- 흐트러진 다음 턴\n- 사기저하 및 패닉 시
   źródło: Passives_Abnormality-exme.json :: dataList[id=145001].desc
   EN: Encounter Start: Gain 5 [ChoiSwordsmanship]\n\n<color=#ff6000><mark color=#ff000040><b><u>Assume a different Battleform of the Homeland every 3 turns</color></mark></b></u>\n\nTurn End: If this unit has Shield, gain 5 [Breath] and +2 [Breath] Count next turn\n\nWhen the following conditions are met, use a pattern that includes the "Bow of the Homeland - Arrowloose" Skill\n- When this unit lost all Clashes for 2 turns in a row (does not check for Unopposed Attacks)\n- In the turn after the turn in which this unit spent in Stagger\n- When in Low Morale or Panic
   PL: Początek walki: zyskuje 5 [ChoiSwordsmanship]\n\n<color=#ff6000><mark color=#ff000040><b><u>co 3 tury zmienia Formę Bojową Ojczyzny</u></b></mark></color>\n\nna koniec tury, jeżeli jednostka ma Tarczę, zyskuje 5 [Breath] i +2 Licznika [Breath] w następnej turze\n\nprzy spełnieniu poniższych warunków używa wzorca zawierającego Umiejętność „Bow of the Homeland - Arrowloose”\n- po przegraniu wszystkich Starć przez 2 tury z rzędu (Ataki Jednostronne nie są sprawdzane)\n- w turze następującej po turze spędzonej w Przełamaniu\n- przy Niskim Morale albo w Panice

231. [AI · name] 본국검술[살] - 대환도
   źródło: Passives_Abnormality-exme.json :: dataList[id=145001].name
   EN: Swordplay of the Homeland [Sal] - Great Hwando
   PL: Ojczysta szermierka [Sal] - Wielki hwando

232. [AI · name] 두정갑[살] - 철벽
   źródło: Passives_Abnormality-exme.json :: dataList[id=145002].name
   EN: Dujeong Brigandine [Sal] - Iron Bulwark
   PL: Brygantyna dujeong [Sal] - Żelazny mur

233. [AI · name] 단련하는 무예
   źródło: Passives_Abnormality-exme.json :: dataList[id=145003].name
   EN: Martial Arts of Perseverance
   PL: Szlifowanie sztuk walki

234. [AI · name] 지끈거리는 기억
   źródło: Passives_Abnormality-exme.json :: dataList[id=145004].name
   EN: Headsplitting Memory
   PL: Rozsadzające głowę wspomnienie

235. [AI · name] 현상된 기억
   źródło: Passives_Abnormality-exme.json :: dataList[id=145006].name
   EN: Developed Memories
   PL: Wywołane wspomnienia

236. [AI · name] 어긋난 기억
   źródło: Passives_Abnormality-exme.json :: dataList[id=145007].name
   EN: Mismatched Memories
   PL: Rozbieżne wspomnienia

237. [AI · desc] 스테이지 시작시 [ChoiSwordsmanship] 5 얻음\n\n3턴 마다 자신의 본국태세를 변경함\n\n참격 속성 스킬이 적중했으면, [Breath] 위력 1 얻음 (스킬당 1회)\n\n아래 조건 만족 시 ‘본국궁 - 살 날리기’가 포함된 패턴을 사용함\n- 2턴 연속으로 모든 합에서 졌을 시 (일방 공격은 체크하지 않음) \n- 흐트러진 다음 턴\n- 사기저하 및 패닉 시\n\n턴 시작시 자신의 [ChoiSwordsmanship] 수치가 최솟값이거나 최댓값일 때 강력한 스킬을 사용함\n전 턴에 ‘본국궁 - 살 날리기’를 사용했으면, 자신의 [ChoiSwordsmanship] 수치와 상관없이 강력한 스킬을 사용함\n자신의 체력이 55% 이하면, 자신의 [ChoiSwordsmanship] 수치와 상관없이 강력한 스킬을 사용함 (전투당 1회)
   źródło: Passives_Abnormality-exme.json :: dataList[id=145101].desc
   EN: Encounter Start: Gain 5 [ChoiSwordsmanship]\n\nAssume a different Battleform of the Homeland every 3 turns\n\nOn Hit using a Slash Skill, gain 1 [Breath] Potency (once per Skill)\n\nWhen the following conditions are met, use a pattern that includes the "Bow of the Homeland - Arrowloose" Skill\n- When this unit lost all Clashes for 2 turns in a row (does not check for Unopposed Attacks)\n- Turn after Stagger\n- When in Low Morale or Panic\n\nTurn Start: At Min or Max [ChoiSwordsmanship] Stacks, use a powerful Skill\nIf this unit used the "Bow of the Homeland - Arrowloose" Skill in the last turn, use a powerful Skill regardless of [ChoiSwordsmanship] Stack on self\nAt 55% or lower HP, use a powerful Skill regardless of [ChoiSwordsmanship] Stack on self
   PL: Początek walki: zyskuje 5 [ChoiSwordsmanship]\n\nco 3 tury zmienia Formę Bojową Ojczyzny\n\nprzy trafieniu Umiejętnością Cięcia zyskuje 1 Siły [Breath] (1 raz na Umiejętność)\n\nprzy spełnieniu poniższych warunków używa wzorca zawierającego Umiejętność „Bow of the Homeland - Arrowloose”\n- po przegraniu wszystkich Starć przez 2 tury z rzędu (Ataki Jednostronne nie są sprawdzane)\n- w turze po Przełamaniu\n- przy Niskim Morale albo w Panice\n\nna Początku tury, jeżeli Licznik [ChoiSwordsmanship] jednostki osiąga minimum albo maksimum, używa potężnej Umiejętności\njeżeli w poprzedniej turze użyto Umiejętności „Bow of the Homeland - Arrowloose”, używa potężnej Umiejętności niezależnie od Licznika [ChoiSwordsmanship]\nprzy HP równym 55% lub mniej używa potężnej Umiejętności niezależnie od Licznika [ChoiSwordsmanship]

238. [AI · name] 본국검술[살] - 살과 살 가르기
   źródło: Passives_Abnormality-exme.json :: dataList[id=145101].name
   EN: Swordplay of the Homeland [Sal] - Rend Flesh from Flesh
   PL: Ojczysta szermierka [Sal] - Oddzielić ciało od ciała

239. [AI · desc] <color=#ff6000><mark color=#ff000040><b><u>턴 시작시 자신의 본국태세에 따라 [ChoiSwordsmanship] 2를 얻거나 잃음 (1턴은 발동하지 않음)</color></mark></b></u>\n- [ChoiSwordsmanshipOne]: 얻음\n- [ChoiSwordsmanshipMany]: 잃음\n\n질투 속성 스킬을 장착한 턴에는 [ChoiSwordsmanship] 수치 조정 효과에 영향을 받지 않고 <color=#ff6000><mark color=#ff000040><b><u>다음 턴에 [ChoiSwordsmanship]을 5로 초기화함</color></mark></b></u>
   źródło: Passives_Abnormality-exme.json :: dataList[id=145104].desc
   EN: <color=#ff6000><mark color=#ff000040><b><u>Turn Start: Gain or lose 2 [ChoiSwordsmanship] Stack based on Battleform of the Homeland on self (does not activate in the first turn of the Encounter)</color></mark></b></u>\n- [ChoiSwordsmanshipOne]: Gain Stack\n- [ChoiSwordsmanshipMany]: Lose Stack\n\nIn the turn where this unit equipped Envy Skills, this unit will not be affected by [ChoiSwordsmanship] Stack adjustment effects, and will <color=#ff6000><mark color=#ff000040><b><u>reset [ChoiSwordsmanship] Stack to 5 next turn</color></mark></b></u>
   PL: <color=#ff6000><mark color=#ff000040><b><u>na Początku tury zyskuje albo traci 2 Liczniki [ChoiSwordsmanship] zależnie od Formy Bojowej Ojczyzny (nie uruchamia się w pierwszej turze walki)</u></b></mark></color>\n- w [ChoiSwordsmanshipOne]: zyskuje Liczniki\n- w [ChoiSwordsmanshipMany]: traci Liczniki\n\nw turze, w której jednostka wyposażyła Umiejętności Zazdrości, nie podlega efektom korekty Licznika [ChoiSwordsmanship] i <color=#ff6000><mark color=#ff000040><b><u>resetuje Licznik [ChoiSwordsmanship] do 5 w następnej turze</u></b></mark></color>

240. [AI · name] 본국검술[살] - 태세 변경
   źródło: Passives_Abnormality-exme.json :: dataList[id=145104].name
   EN: Swordplay of the Homeland [Sal] - Shift Battleform
   PL: Ojczysta szermierka [Sal] - Zmiana postawy

241. [AI · name] 두정갑[살] - 태산
   źródło: Passives_Abnormality-exme.json :: dataList[id=145105].name
   EN: Dujeong Brigandine [Sal] - Great Mountain
   PL: Brygantyna dujeong [Sal] - Wielka góra

242. [AI · desc] 적에게 [VibrationExplosion] 시, 대상의 [LensmanNail] 수치만큼 흐트러짐 손상을 입힘
   źródło: Passives_Abnormality-exme.json :: dataList[id=145202].desc
   EN: On triggering [VibrationExplosion] on an enemy, raise target's Stagger Threshold by [LensmanNail] Stack
   PL: przy uruchomieniu [VibrationExplosion] na wrogu podnosi Próg Przełamania celu o Licznik [LensmanNail]

243. [AI · name] 장소형 뒤틀림: 현상소
   źródło: Passives_Abnormality-exme.json :: dataList[id=146001].name
   EN: Location-type Distortion: Photo Lab
   PL: Zniekształcenie miejsca: Ciemnia

244. [AI · name] 흩어지는 기억
   źródło: Passives_Abnormality-exme.json :: dataList[id=146101].name
   EN: Scattering Memories
   PL: Rozwiewające się wspomnienia

245. [AI · desc] 턴 종료 시 돈키호테에게  [RegainedStrength] 1 부여
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124004].desc
   EN: Turn End: Apply 1 [RegainedStrength] on Don Quixote
   PL: na koniec tury, nakłada 1 [RegainedStrength] na Don Quixote

246. [AI · desc] 턴 종료 시점에 체력이 90% 이하가 되었거나 2번째 턴 종료 시, [BulletPropellant]을 장전하고 다음 턴에 패턴이 변경됨\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124105].desc
   EN: Turn End: at 90% or less HP, or at the end of the 2nd turn, reload [BulletPropellant] and gain a new pattern next turn\n- If this unit is Staggered, recover from Stagger
   PL: Na koniec tury: jeżeli HP 90% lub mniej, albo na koniec 2. tury, przeładowuje [BulletPropellant] i zmienia wzorzec w następnej turze\n- jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania

247. [AI · name] 호표탄 장전
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124105].name
   EN: Tigermark Round Reload
   PL: Ładowanie tygrysiego pocisku

248. [AI · desc] 턴 종료 시점에 체력이 80% 이하가 되었거나 4번째 턴 종료 시, 다음 턴에 패턴이 변경됨\n- 강력한 공격('쾌도난마')을 사용하며, 3번째 턴마다 반복함. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +10\n- 해당 턴 시작 시, [BattleSense] 25 얻음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124106].desc
   EN: Turn End: at 80% or less HP, or at the end of the 4th turn, gain a new pattern next turn\n- Use a powerful attack ('Tanglecleaver'), repeat every 3rd turn. +10 to Min & Max Speed for turns in which this unit uses this Skill\n- At the start of that turn, gain 25 [BattleSense]\n- If this unit is Staggered, recover from Stagger
   PL: Na koniec tury: jeżeli HP 80% lub mniej, albo na koniec 4. tury, zmienia wzorzec w następnej turze\n- używa potężnego ataku („Tanglecleaver”), powtarzając go co 3. turę. +10 do Minimalnej i Maksymalnej Szybkości w turach, w których jednostka używa tej Umiejętności\n- na początku tej tury, zyskuje 25 [BattleSense]\n- jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania

249. [AI · name] 뇌횡 [雷橫]
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124106].name
   EN: Lei Heng [雷橫]
   PL: Lei Heng

250. [AI · desc] 턴 종료 시점에 체력이 60% 이하가 되었거나 다음 턴에 강력한 공격('쾌도난마')을 이번 전투에서 두 번째로 사용할 예정이면, 다음 턴에 패턴이 변경됨\n- 해당 턴 시작 시, [Irritation] 1 얻음\n- 해당 턴 시작 시, [BulletPropellantSpecial] 18 얻고 즉시 장전\n· [BulletPropellantSpecial]을 전부 소모할 경우, 해당 효과가 [BulletPropellant]으로 변경되고 다음 턴에 엄격한 엄지 솔다토 2명을 소환하여 [BulletPropellantSpecial]을 보급받음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124107].desc
   EN: If this unit's HP dropped to 60% or below at Turn End, or if this unit is set to use a powerful attack ('Tanglecleaver') next turn for the second time this Encounter, gain a new pattern next turn\n- When that turn starts, gain 1 [Irritation]\n- When that turn starts, gain 18 [BulletPropellantSpecial] and reload immediately\n· If this unit spends all [BulletPropellantSpecial], convert the effect to [BulletPropellant] and summon 2 of "Stern Soldato of the Thumb" units next turn and have them supply this unit with [BulletPropellantSpecial]\n- When Staggered, recover from Stagger
   PL: jeżeli HP jednostki spadło do 60% lub mniej na koniec tury, albo jeżeli w następnej turze jednostka ma użyć potężnego ataku („Tanglecleaver”) po raz drugi w tej walce, zmienia wzorzec w następnej turze\n- na początku tej tury, zyskuje 1 [Irritation]\n- na początku tej tury, zyskuje 18 [BulletPropellantSpecial] i natychmiast przeładowuje\n· jeżeli jednostka zużyje całe [BulletPropellantSpecial], efekt zmienia się w [BulletPropellant], a jednostka przywołuje 2 jednostki „Stern Soldato of the Thumb” w następnej turze, aby zaopatrzyły ją w [BulletPropellantSpecial]\n- jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania

251. [AI · name] 천퇴성 [天退星]
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124107].name
   EN: Tiantui Star [天退星]
   PL: Gwiazda Tiantui

252. [AI · desc] 턴 종료 시점에 체력이 40% 이하가 되었거나 다음 턴에 강력한 공격('쾌도난마')을 이번 전투에서 세 번째로 사용할 예정이면, 다음 턴에 패턴이 변경됨\n- 강력한 공격 '쾌도난마'가 '초절맹호살격난참'으로 변경됨. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +15\n- [BattleSense]이 [RestoredBattleSense]으로 변경\n- [Irritation]가 [DerivativeHugeIrritation]으로 변경\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124108].desc
   EN: Turn End: at 40% or less HP, or if this unit is set to use a powerful attack ('Tanglecleaver') next turn for the third time this Encounter, gain a new pattern next turn\n- Replace the powerful attack 'Tanglecleaver' with 'Savage Tigerslayer's Perfected Flurry of Blades'. +15 to Min & Max Speed for turns in which this unit uses this Skill\n- Convert [BattleSense] to [RestoredBattleSense]\n- Convert [Irritation] to [DerivativeHugeIrritation]\n- If this unit is Staggered, recover from Stagger
   PL: Na koniec tury: jeżeli HP 40% lub mniej, albo jeżeli w następnej turze jednostka ma użyć potężnego ataku („Tanglecleaver”) po raz trzeci w tej walce, zmienia wzorzec w następnej turze\n- potężny atak „Tanglecleaver” zmienia się w „Savage Tigerslayer's Perfected Flurry of Blades”. +15 do Minimalnej i Maksymalnej Szybkości w turach, w których jednostka używa tej Umiejętności\n- zmienia [BattleSense] w [RestoredBattleSense]\n- zmienia [Irritation] w [DerivativeHugeIrritation]\n- jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania

253. [AI · name] 소지 천퇴성 뇌횡
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124108].name
   EN: Lei Heng, The Pinky's Tiantui Star
   PL: Lei Heng, Gwiazda Tiantui Małego Palca

254. [AI · name] 천퇴성도 오버히트
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124112].name
   EN: Tiantui Star's Blade - Overheat
   PL: Ostrze Gwiazdy Tiantui - przegrzanie

255. [AI · desc] [FullCharon]이 10이상 일 때\n- 턴 시작 시 강제 흐트러짐 발생(1턴 동안)\n- 턴이 종료되면 [HungryCharon], [FullCharon] 모두 제거
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124301].desc
   EN: At 10+ [FullCharon]...\n- Turn Start: enter a forced Stagger State (for a turn)\n- Turn End: remove [HungryCharon] and [FullCharon] completely
   PL: przy 10+ [FullCharon]\n- na początku tury, przechodzi w wymuszone Przełamanie (na 1 turę)\n- na koniec tury, całkowicie usuwa [HungryCharon] i [FullCharon]

256. [AI · desc] 전투 시작 시, 베르길리우스가 [HungryCharon]를 1얻음\n[HungryCharon]가 3에 도달하면 강력한 공격('부릉부릉')을 사용\n※[FullCharon]으로 발생한 흐트러짐에서는 전투 시작 시 발동하지 않음
   źródło: Passives_Abnormality-mr6.json :: dataList[id=124302].desc
   EN: Combat Start: Vergilius gains 1 [HungryCharon]\nAt 3 [HungryCharon], uses a devastating attack ("Vroom-Vroom")\n※ Does not activate at "Combat Start" if this unit is Staggered due to [FullCharon]
   PL: początek walki: Vergilius zyskuje 1 [HungryCharon]\nprzy 3 [HungryCharon], używa dewastującego ataku („Vroom-Vroom”)\n※ nie uruchamia się przy „początku walki”, jeżeli jednostka jest Przełamana wskutek [FullCharon]

257. [AI · desc] 체력이 50% 이하가 되면 특정 1명을 지정하는 특수 스킬 사용\n해당 턴 부터 다음 2턴 동안 흐트러짐, 패닉 상태가 되지 않음.\n대결 효과를 보유한 캐릭터가 이상이면, 동백이 공격 위력 증가 1을 얻음\n이상이 대결에서 승리한 경우, 다음 턴에 모든 아군이 피해량 증가 3을 얻음.\n동백이 대결에서 승리한 경우, 정신력을 최대로 회복함.
   źródło: Passives_Abnormality-mr6.json :: dataList[id=814201].desc
   EN: When HP falls below 50%, uses a special skill to target 1 unit, then becomes immune to Stagger and Panic for the next 2 turns.\nIf Yi Sang has 'Dueling', Dongbaek gains 1 Attack Power Up.\nIf Yi Sang wins the duel, all allies gain 3 Damage Up next turn.\nIf Dongbaek wins the duel, Dongbaek fully heals SP.
   PL: gdy HP spadnie poniżej 50%, używa specjalnej Umiejętności celującej w 1 jednostkę, a przez następne 2 tury nie przechodzi w Przełamanie ani w Panikę.\njeżeli Yi Sang ma „Dueling”, Dongbaek zyskuje 1 Wzrost Mocy Ataku.\njeżeli Yi Sang wygra Starcie, wszyscy sojusznicy zyskują 3 Wzrostu Obrażeń w następnej turze.\njeżeli Dongbaek wygra Starcie, przywraca SP do maksimum.

258. [AI · desc] [BloodPocket]가 있으면, 몸통의 분노 내성 -50%, 우울 내성 +50%
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141001].desc
   EN: If this unit has [BloodPocket]:\n- The Body's Wrath Resist. -50%\n- The Body's Gloom Resist. +50%
   PL: jeżeli jednostka ma [BloodPocket]:\n- odporność Korpusa na Gniew -50%\n- odporność Korpusa na Przygnębienie +50%

259. [AI · name] 물주머니
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141002].name ; dataList[id=141101].name ; dataList[id=141202].name
   EN: Fluid Sac
   PL: Wodny Pęcherz

260. [AI · desc] [BloodPocket]가 있으면, 몸통의 분노 내성 -35%, 우울 내성 +35%
   źródło: Passives_Abnormality-mr7-extreme.json :: dataList[id=141201].desc
   EN: If this unit has [BloodPocket]:\n- The Body's Wrath Resist. -35%\n- The Body's Gloom Resist. +35%
   PL: jeżeli jednostka ma [BloodPocket]:\n- odporność Korpusa na Gniew -35%\n- odporność Korpusa na Przygnębienie +35%

261. [AI · desc] 3턴마다 무작위 1명을 지정하여, 속도를 1로 만들고 모든 스킬의 타겟으로 지정함\n(흐트러짐으로 발동되지 못한 경우, 다음 턴에 발동함)
   źródło: Passives_Abnormality-mr7.json :: dataList[id=135201].desc
   EN: Every 3 turns, select a random enemy, reduce their Speed to 1, and target it with all of this unit's Skills\n(If this effect could not be activated due to Stagger, activate it next turn)
   PL: co 3 tury, wybiera losowego wroga, ustawia mu Szybkość na 1 i ustanawia go celem wszystkich swoich Umiejętności\n(jeżeli efekt nie mógł się uruchomić wskutek Przełamania, uruchamia go w następnej turze)

262. [AI · desc] 턴 종료 시 [BlessingOfIndexPrescriptEnemy]가 3/6/9거나 체력이 90%/70%/50% 이하면,\n- [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3] 얻음\n- 정신력이 45로 증가\n- 보유한 [PressureOfPrescript] 전부 소모, 흐트러짐 해제\n- 처음으로 [UnlockBuff_Base] 획득한 다음 턴에 [BlessingOfIndexPrescriptEnemy] 1 얻음\n\n체력 조건으로 [UnlockBuff_Base] 획득 시\n- (증가한 정신력/15)만큼 [KarmaOfIndexStudent] 얻음\n- [BlessingOfIndexPrescriptEnemy]가 3/6/9 미만이면, 3/6/9로 변경,\n증가한 수치 1당 다음 턴 시작 시 [DefenseDown] 1, [KarmaOfIndexStudent] 2 얻음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=135503].desc
   EN: Turn End: At 3/6/9 [BlessingOfIndexPrescriptEnemy] or at 90%-/70%-/50%- HP,\n- Gain [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3]\n- Heal to 45 SP\n- Consume all [PressureOfPrescript] and recover from Stagger\n- Gain 1 [BlessingOfIndexPrescriptEnemy] in the turn after [UnlockBuff_Base] was gained for the first time\n\nIf [UnlockBuff_Base] was gained based on HP conditional above,\n- Gain [KarmaOfIndexStudent] by (sum of healed SP / 15)\n- Increase [BlessingOfIndexPrescriptEnemy] to 3/6/9 if this unit had less than 3/6/9 [BlessingOfIndexPrescriptEnemy]; gain 1 [DefenseDown] and 2 [KarmaOfIndexStudent] next turn for every [BlessingOfIndexPrescriptEnemy] Stack gained
   PL: Na koniec tury: przy 3/6/9 [BlessingOfIndexPrescriptEnemy] albo przy HP 90%/70%/50% lub mniej:\n- zyskuje [UnlockBuff_1]/[UnlockBuff_2]/[UnlockBuff_3]\n- przywraca SP do 45\n- zużywa całe [PressureOfPrescript] i dochodzi do siebie z Przełamania\n- zyskuje 1 [BlessingOfIndexPrescriptEnemy] w turze po pierwszym zyskaniu [UnlockBuff_Base]\n\njeżeli [UnlockBuff_Base] został zyskany na skutek warunku HP powyżej:\n- zyskuje [KarmaOfIndexStudent] równe (przywrócone SP / 15)\n- jeżeli jednostka miała mniej niż 3/6/9 [BlessingOfIndexPrescriptEnemy], zwiększa Licznik [BlessingOfIndexPrescriptEnemy] do 3/6/9; za każdy zyskany Licznik [BlessingOfIndexPrescriptEnemy] zyskuje 1 [DefenseDown] i 2 [KarmaOfIndexStudent] w następnej turze

263. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%\n[AccelBullet]이 1 이상이면, [AccelBullet]을 소모하는 스킬의 피해량 +30%, 보호막에 입히는 피해량 +150%\n[AccelBullet] 소모한 수치 1당, [Breath] 4 얻음\n[AccelBullet]을 소모하는 코인을 굴릴 때, 가속탄이 없는 경우에도 공격을 취소하지 않음
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137904].desc
   EN: Take -30% HP, SP damage from [Combustion], [Laceration], [Burst], [Sinking]; -30% to Stagger Threshold raised by [Vibration]\nAt 1+ [AccelBullet], Skills that spend [AccelBullet] deal +30% damage and deal +150% damage against Shields\nGain 4 [Breath] for every [AccelBullet] spent\nWhen flipping a Coin that spends [AccelBullet], does not cancel the attack even if this unit does not have Acceleration Round
   PL: otrzymuje o 30% mniej obrażeń HP i SP od [Combustion], [Laceration], [Burst], [Sinking]; o 30% mniej podnosi Próg Przełamania od [Vibration]\nprzy 1+ [AccelBullet], Umiejętności zużywające [AccelBullet] zadają +30% obrażeń i +150% obrażeń Tarczom\nzyskuje 4 [Breath] za każde zużyte [AccelBullet]\npodczas rzutu Monetą zużywającą [AccelBullet], nie przerywa ataku, nawet jeżeli jednostka nie ma Acceleration Round

264. [AI · desc] 턴 시작 시 흐트러짐 상태면 흐트러짐을 해제\n\n무작위 수감자 1명을 지정하여, [TeachersPrey]을 부여\n- 이후 4턴마다 1번씩 발동\n- 스킬 ‘처분’으로 대상을 처치할 시 다음 턴에 다시 발동
   źródło: Passives_Abnormality-mr7.json :: dataList[id=137910].desc
   EN: Turn Start: If this unit is Staggered, recover from Stagger\n\nSelect a random Sinner and inflict [TeachersPrey]\n- Activates every 4 turns after the initial activation\n- If this unit kills the target with the Skill "Disposal," activate it again next turn
   PL: na początku tury, jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania\n\nwybiera losowego Grzesznika i nakłada [TeachersPrey]\n- uruchamia się raz na 4 tury po pierwszym uruchomieniu\n- jeżeli jednostka zabije cel Umiejętnością „Disposal”, uruchamia się ponownie w następnej turze

265. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst]로 받는 피해량 -30% (소수점 버림)\n받는 흐트러짐 피해량 -50% (소수점 버림)
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138201].desc
   EN: Takes -30% damage from [Combustion], [Laceration], [Vibration], and [Burst] (rounded down)\n-50% to the amount of Stagger Threshold raised (rounded down)
   PL: otrzymuje o 30% mniej obrażeń od [Combustion], [Laceration], [Vibration] i [Burst] (zaokrąglone w dół)\noprócz tego o 50% mniej podnosi Próg Przełamania (zaokrąglone w dół)

266. [AI · name] 앙갚음 장부
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138202].name
   EN: The Book of Vengeance
   PL: Księga zemsty

267. [AI · desc] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제. 이후 [CrimsonTakeDamageUp] 2 얻고 다음 턴까지 ‘설치 미술 제 3호 ‘간이늑골’’ 사용 불가능 (전투당 1회)\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality-mr7.json :: dataList[id=138301].desc
   EN: Take -30% HP, SP damage from [Combustion], [Vibration], [Burst], and [Sinking]\nTake -50% damage from [Laceration]\n\nTurn Start: If this unit is Staggered, recover from Stagger. Afterward, gain 2 [CrimsonTakeDamageUp] and becomes unable to use 'Installation Art no. 3: Improvised Ribcage' until next turn (once per Encounter)\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: otrzymuje o 30% mniej obrażeń HP i SP od [Combustion], [Vibration], [Burst] i [Sinking]\notrzymuje o 50% mniej obrażeń od [Laceration]\n\nna początku tury, jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania. następnie zyskuje 2 [CrimsonTakeDamageUp] i do następnej tury nie może używać „Installation Art no. 3: Improvised Ribcage” (1 raz na walkę)\n\nna koniec tury, zyskuje 1 [DefenseDown] w następnej turze za każde 4 [Combustion] jednostki (maks. 15)

268. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[SapsareeCooking] 보유 시, 턴의 마지막 순서에 ‘앗! 제 식사시간인거예요’ 스킬 사용</u></b></mark></color>\n(자신을 제외한 모든 대상이 사망했거나, 흐트러짐 상태에서는 발동하지 않음)\n턴 종료 시 ‘앗! 제 식사시간인거예요’ 스킬을 사용하지 못했다면, [SapsareeHungry] 1 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=155101].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>If this unit has [SapsareeCooking], use the "Aah! I'm on lunch break, you hear?" Skill at the very end of the turn</u></b></mark></color>\n(does not activate if all other targets are defeated, or if this unit is Staggered)\nTurn End: If this unit failed to use the "Aah! I'm on lunch break, you hear?" Skill, gain 1 [SapsareeHungry]
   PL: <color=#ff6000><mark=#ff000040><b><u>jeżeli jednostka ma [SapsareeCooking], używa Umiejętności „Aah! I'm on lunch break, you hear?” na samym końcu tury</u></b></mark></color>\n(nie uruchamia się, jeżeli wszystkie inne cele zostały pokonane albo jednostka jest Przełamana)\nna koniec tury, jeżeli jednostka nie użyła Umiejętności „Aah! I'm on lunch break, you hear?”, zyskuje 1 [SapsareeHungry]

269. [AI · desc] 스테이지 시작 시, [NoirSuit] 30 얻음\n\n턴 시작 시,\n- 자신의 최대 체력의 ([NoirSuit]/5)%만큼 보호막 얻음 (흐트러진 경우 제외)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=156301].desc
   EN: Encounter Start: Gain 30 [NoirSuit]\n\nTurn Start: Gain Shield equal to ([NoirSuit] / 5)% of this unit's max HP (unless Staggered)
   PL: przy wejściu na etap, zyskuje 30 [NoirSuit]\n\nna początku tury, zyskuje Tarczę równą ([NoirSuit] / 5)% Maks. HP jednostki (chyba że jest Przełamana)

270. [AI · name] 하달받은 명령
   źródło: Passives_Abnormality-night-clean-up-re.json :: dataList[id=9018601].name
   EN: Received Mission
   PL: Otrzymany rozkaz

271. [AI · desc] 전투 시작 시 [Protection] 8 얻음\n- 전투 시작 시 사기 저하 상태인 경우, 얻는 [Protection] 수치가 절반으로 감소\n- 전투 시작 시 흐트러짐 혹은 패닉 상태인 경우, [Protection]를 얻지 않음
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=128801].desc
   EN: Combat Start: gain 8 [Protection]\n- Combat Start: if this unit has Low Morale, halve the amount of [Protection] gained\n- Combat Start: if this unit is Staggered or Panicked, it does not gain [Protection]
   PL: początek walki: zyskuje 8 [Protection]\n- początek walki: jeżeli jednostka ma Niskie Morale, zyskiwane [Protection] jest zmniejszone o połowę\n- początek walki: jeżeli jednostka jest Przełamana albo w Panice, nie zyskuje [Protection]

272. [AI · desc] 체력이 50% 이하가 되면, 전투가 즉시 종료되고 패턴이 변경됨\n- '주광성 행렬' 패시브 비활성화\n- [AbyssalVitality] 100 얻음\n- 이 패시브를 얻거나 혹은 흐트러짐 상태에서 해제되면, 잃은 체력 만큼의 보호막 얻음 (턴당 최대 1회)\n- 자신이 보호막 획득 시, [IndelibleGoodwill] 효과가 적용됨\n\n턴 시작 시,\n- [NervousImpairment]이 15 미만인 모든 적에게 [NervousImpairment] 5 부여\n- ('저들이 믿는 선의가 가치를 잃기 전에'를 이번 전투 동안 사용한 횟수 x 2)만큼 [Vulnerable] 얻음 (최대 6)\n\n패턴 변경 이후에는 매 턴마다 흐트러진 적 수만큼 자신의 스킬 슬롯 수 감소 (최대 6, 강력한 스킬 사용하는 턴에는 적용되지 않음)
   źródło: Passives_Abnormality-pilgrimage.json :: dataList[id=129703].desc
   EN: At 50%- HP, immediately ends combat phase and gains a new pattern\n- Disable the Phototaxic Procession Passive\n- Gain 100 [AbyssalVitality]\n- When gaining this Passive, or when recovering from Stagger, gain Shield equal to the amount of HP lost (once per turn)\n- When gaining Shield, activate the effects of [IndelibleGoodwill]\n\nTurn Start:\n- Apply 5 [NervousImpairment] to all enemies with less than 15 [NervousImpairment]\n- Gain [Vulnerable] equal to double the number of times ("Before the compassion they believe in loses its worth.") was used during this Encounter. (max 6)\n\nAfter gaining a new pattern: reduce this unit's Skill Slots by the number of Staggered enemies every turn (by 6 max; does not apply to turns when this unit uses a powerful Skill)
   PL: przy HP 50% lub mniej, natychmiast kończy fazę walki i zmienia wzorzec\n- dezaktywuje passivkę Phototaxic Procession\n- zyskuje 100 [AbyssalVitality]\n- przy zyskiwaniu tej passivki albo dochodzeniu do siebie z Przełamania, zyskuje Tarczę równą utraconemu HP (maks. 1 raz na turę)\n- przy zyskiwaniu Tarczy, uruchamia efekty [IndelibleGoodwill]\n\nna początku tury:\n- nakłada 5 [NervousImpairment] wszystkim wrogom z mniej niż 15 [NervousImpairment]\n- zyskuje [Vulnerable] równe dwukrotności liczby użyć („Before the compassion they believe in loses its worth.”) w tej walce (maks. 6)\n\npo zmianie wzorca: co turę zmniejsza liczbę slotów Umiejętności jednostki o liczbę Przełamanych wrogów (maks. 6; nie dotyczy tur, w których jednostka używa potężnej Umiejętności)

273. [AI · desc] 턴 시작 시 아군 약지 야수파 스튜던트에게\n각 대상이 생존한 턴 수(현재 턴 포함)만큼\n[AttackUp], [DefenseUp]를 무작위로 섞어 부여 (최대 5)\n\n흐트러진 아군 스튜던트가 있으면, <color=#ff6000><mark=#ff000040><b><u>턴 종료 시 대상의 흐트러짐을 해제</u></b></mark></color>\n- 이 효과로 흐트러짐이 해제된 스튜던트는 다음 턴에 한하여 모든 공격 내성과 속성 내성이 취약으로 변경됨\n\n패닉 상태인 스튜던트가 있으면, 턴 종료 시 대상의 정신력을 45까지 회복
   źródło: Passives_Abnormality-twth.json :: dataList[id=142202].desc ; dataList[id=500603].desc
   EN: Turn Start: Randomly apply [AttackUp] and [DefenseUp] to allied Fauvist Students of the Ring equal to the number of turns (including the current turn) each unit has survived, respectively (max 5)\n\nTurn End: If an allied Student is Staggered, <color=#ff6000><mark=#ff000040><b><u>recover them from Stagger</u></b></mark></color>\n- All Attack Type and Affinity Resistance for the Students who recovered from Stagger due to this effect becomes "Fatal" for the next turn\n\nTurn End: If a Student is in Panic, heal their SP up to 45
   PL: na początku tury nakłada sojusznikom Fauvist Student of the Ring losowo [AttackUp] i [DefenseUp] w liczbie równej liczbie tur (włącznie z bieżącą), które każdy z nich przeżył (maks. 5)\n\nna koniec tury, jeżeli sojusznik Student jest Przełamany, <color=#ff6000><mark=#ff000040><b><u>przywraca go z Przełamania</u></b></mark></color>\n- wszystkie odporności na Typy Ataku i Atrybuty Studentów, którzy doszli do siebie z Przełamania tym efektem, zmieniają się w następnej turze na „Zabójcza"\n\nna koniec tury, jeżeli Student jest w Panice, przywraca jego Poczytalność do 45

274. [AI · name] 사영전투
   źródło: Passives_Abnormality-twth.json :: dataList[id=500601].name ; dataList[id=500701].name
   EN: Reflectrial
   PL: Bój odbić

275. [AI · desc] 스테이지 첫 등장 시 [DawnOfficeStigmaSOne] 0 얻음\n\n아래 조건 만족 시 [DawnOfficeStigmaSOne] 얻음\n- 기본 스킬 적중시 3 얻음 (스킬당 1회)\n· <noparse>새벽 사무소</noparse> - 수호자 패시브로 사용하는 ‘여명의 섬광’이면, 1 추가로 얻음\n· 대상에게 [Combustion]이 있으면, 1 추가로 얻음\n- (자신이 보유한 [Combustion] 발동으로 인한 피해/2) 만큼 얻음\n\n[DawnOfficeStigmaSOne]이 30이면, 강력한 스킬을 사용함\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 스킬 적중시 대상에게 [Combustion]이 있으면, 해당 스킬 마지막 코인 최종 피해량의 30%만큼 흐트러짐 피해</color></mark></b></u>\n- 파괴된 코인에는 해당 효과가 발동하지 않음
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158002].desc
   EN: Upon entering the Encounter for the first time: Gain 0 [DawnOfficeStigmaSOne]\n\nGain [DawnOfficeStigmaSOne] when the following conditions are met:\n- On Hit using Base Skills: Gain 3 Stacks (once per Skill)\n · If the said Skill is "Flash of Sunup" used via the <noparse>Dawn Office</noparse> - <noparse>Guardian</noparse> Passive, gain 1 additional Stack\n · If target has [Combustion], gain 1 more\n- Gain Stacks equal to (damage taken from [Combustion] activation on self / 2)\n\nAt 30 [DawnOfficeStigmaSOne], use a powerful Skill\n\n<color=#ff6000><mark color=#ff000040><b><u>On Hit using this unit's Skills, if target has [Combustion], raise target's Stagger Threshold by 30% of the final damage dealt by the said Skill's final Coin</color></mark></b></u>\n- This effect does not activate on Cracked Coins
   PL: przy pierwszym wejściu na scenę: zyskuje 0 [DawnOfficeStigmaSOne]\n\nzyskuje [DawnOfficeStigmaSOne], gdy spełnione są poniższe warunki\n- przy trafieniu podstawową Umiejętnością: zyskuje 3 Stosy (1 raz na Umiejętność)\n · jeżeli to „Flash of Sunup" użyta przez pasyw <noparse>Biuro Świtu</noparse> - Strażnik, zyskuje dodatkowo 1 Stos\n · jeżeli cel ma [Combustion], zyskuje 1 więcej\n- zyskuje Stosy równe (obrażenia otrzymane z aktywacji [Combustion] na sobie / 2)\n\nprzy 30 [DawnOfficeStigmaSOne] używa potężnej Umiejętności\n\n<color=#ff6000><mark color=#ff000040><b><u>przy trafieniu Umiejętnością tej jednostki, jeżeli cel ma [Combustion], podnosi Próg Przełamania celu o 30% końcowych obrażeń ostatniej monety tej Umiejętności</color></mark></b></u>\n- ten efekt nie aktywuje się na zniszczonych monetach

276. [AI · desc] 스테이지 첫 등장 시, 아래 효과 적용\n- 정신력 45 회복\n- 모든 쐐기 사무소 소속 아군에게 [WalpuTenWedgeOffice] 3 부여\n\n턴 시작 시 <color=#ff6000><mark color=#ff000040><b><u>흐트러짐 상태인 아군이 있으면</color></mark></b></u> 쐐기 사무소 대표 오스카가 [SupportProtect] 2 얻음 (자신 제외)\n<color=#ff6000><mark color=#ff000040><b><u>전투 중 아군이 흐트러지면</color></mark></b></u>, 쐐기 사무소 대표 오스카가 [SupportProtect] 1 얻음 (턴당 1회, 상시 체크)\n- 위 두 효과로 [SupportProtect] 획득 시 쐐기 사무소 대표 오스카가 흐트러짐 상태면, 흐트러짐을 해제 (강제 흐트러짐 제외)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158302].desc
   EN: Upon entering the Encounter for the first time, activate the following effects:\n- Heal 45 SP\n- Apply 3 [WalpuTenWedgeOffice] to all Wedge Office[TabExplain] allies\n\nTurn Start: <color=#ff6000><mark color=#ff000040><b><u>If an ally is Staggered,</color></mark></b></u> Wedge Office[TabExplain] Rep Oscar gains 2 [SupportProtect] (excluding self)\n<color=#ff6000><mark color=#ff000040><b><u>When an ally becomes Staggered during combat,</color></mark></b></u> Wedge Office[TabExplain] Rep Oscar gains 1 [SupportProtect] (once per turn; checked continuously)\n- If Wedge Office[TabExplain] Rep Oscar is Staggered when gaining [SupportProtect] from the above two effects, recover from Stagger (excluding forced Staggers)
   PL: przy pierwszym wejściu na scenę, aktywują się następujące efekty\n- przywraca 45 Poczytalności\n- nakłada 3 [WalpuTenWedgeOffice] wszystkim sojusznikom Biura Klina\n\nna początku tury, <color=#ff6000><mark color=#ff000040><b><u>jeżeli jakiś sojusznik jest Przełamany</color></mark></b></u>, Biuro Klina[TabExplain] Rep Oscar zyskuje 2 [SupportProtect] (z wyłączeniem siebie)\n<color=#ff6000><mark color=#ff000040><b><u>gdy w trakcie walki sojusznik zostanie Przełamany</color></mark></b></u>, Biuro Klina[TabExplain] Rep Oscar zyskuje 1 [SupportProtect] (1 raz na turę; sprawdzane stale)\n- jeżeli Biuro Klina[TabExplain] Rep Oscar jest Przełamany w chwili zdobycia [SupportProtect] z powyższych dwóch efektów, dochodzi do siebie z Przełamania (z wyłączeniem wymuszonego Przełamania)

277. [AI · desc] [VibrationExplosion]로 가하는 흐트러짐 피해량 +10%\n턴 시작 시 [PenetrateResultUp], [PenetrateDamageUp] 1 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>현재 체력 비율이 50% 이상이거나 보호막을 보유한 대상에게 가하는 피해량 +20%</color></mark></b></u>\n\n기본 스킬로 피해를 줄 때 대상의 방어 레벨이 적중한 스킬의 공격 레벨보다 높으면, 수치 차이 1당 피해량 +2% (최대 30%)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158304].desc
   EN: +10% to Stagger Threshold raised by [VibrationExplosion]\nTurn Start: Gain 1 [PenetrateResultUp] and [PenetrateDamageUp]\n\n<color=#ff6000><mark color=#ff000040><b><u>Deal +20% damage to targets at 50%+ current HP and targets that have Shield</color></mark></b></u>\n\nWhen dealing damage using Base Skills, if the target's Defense Level is higher than the Offense Level of the Skill that hit, deal +2% damage for every 1 Level of difference (max 30%)
   PL: Podnosi Próg Przełamania wywoływany przez [VibrationExplosion] o 10%\nna początku tury zyskuje 1 [PenetrateResultUp] i 1 [PenetrateDamageUp]\n\n<color=#ff6000><mark color=#ff000040><b><u>zadaje +20% obrażeń celom z 50%+ aktualnego HP i celom posiadającym Tarczę</color></mark></b></u>\n\nzadając obrażenia podstawową Umiejętnością, jeżeli Poziom Obrony celu jest wyższy niż Poziom Ataku trafionej Umiejętności, zadaje +2% obrażeń za każdą 1 jednostkę różnicy (maks. 30%)

278. [AI · desc] 아래 조건 중 하나라도 만족하면 [WalpuTenBattleFieldKnow] 1 얻음 (턴당 1회)\n- 전투 중 적이 사망했거나 흐트러짐 상태가 될 경우\n- <color=#ff6000><mark color=#ff000040><b><u>부정적인 효과가 4종류 이상 있는 대상에게 공격 적중 시</color></mark></b></u>\n- [WalpuTenWedgeMarkSilver]가 있는 대상에게 공격 적중 시\n\n관통 스킬로 마지막 코인 적중 시 메인 타겟에게 [WalpuTenWedgeMarkGold] 1 부여 (스킬당 1회)
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158401].desc
   EN: When any of the following conditions are met, gain 1 [WalpuTenBattleFieldKnow] (once per turn)\n- When an enemy is defeated or becomes Staggered during combat\n- <color=#ff6000><mark color=#ff000040><b><u>On Hit against a target that has 4 or more types of negative effect</color></mark></b></u>\n- On Hit against a target that has [WalpuTenWedgeMarkSilver]\n\nOn final Coin Hit using Pierce Skills, inflict 1 [WalpuTenWedgeMarkGold] on the main target (once per Skill)
   PL: gdy spełniony zostanie dowolny z poniższych warunków, zyskuje 1 [WalpuTenBattleFieldKnow] (1 raz na turę)\n- gdy w trakcie walki wróg zginie lub wpadnie w Przełamanie\n- <color=#ff6000><mark color=#ff000040><b><u>gdy atak trafi cel mający 4 lub więcej rodzaje negatywnych efektów</color></mark></b></u>\n- gdy atak trafi cel mający [WalpuTenWedgeMarkSilver]\n\nprzy trafieniu ostatnią monetą Umiejętności Przebicia nakłada 1 [WalpuTenWedgeMarkGold] na główny cel (1 raz na Umiejętność)

279. [AI · desc] 턴 종료시 흐트러짐 상태가 아니라면 모든 적에게 [Combustion] 2 부여\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 정신력이 20/40/45 이상이면</color></mark></b></u>, 최종 위력이 1/2/3씩 증가\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 체력이 50% 이하면</color></mark></b></u>, 최종 위력 +1
   źródło: Passives_Abnormality-walpu10.json :: dataList[id=158701].desc
   EN: Turn End: If this unit is not Staggered, inflict 2 [Combustion] on all enemies\n\n<color=#ff6000><mark color=#ff000040><b><u>At 20+/40+/45+ SP,</color></mark></b></u> Final Power +1/+2/+3\n\n<color=#ff6000><mark color=#ff000040><b><u>At 50%- HP,</color></mark></b></u> Final Power +1
   PL: na koniec tury, jeżeli jednostka nie jest Przełamana, nakłada 2 [Combustion] wszystkim wrogom\n\n<color=#ff6000><mark color=#ff000040><b><u>przy 20+/40+/45+ Poczytalności</color></mark></b></u>, Moc Końcowa +1/+2/+3\n\n<color=#ff6000><mark color=#ff000040><b><u>przy 50% HP lub mniej</color></mark></b></u>, Moc Końcowa +1

280. [AI · desc] 첫번째 흐트러짐 이후 턴 종료 시 [ColdBlackTear]을 5 이상 가지고 있는 수감자가 있다면 다음 턴에 광역기를 사용함\n첫번째 흐트러짐 이후 턴 종료 시 모든 수감자에게 [ColdBlackTear]이 있다면, 다음 턴에 [SignOfDespair]를 획득함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122303].desc
   EN: Turn End after getting Staggered for the first time: if there is a Sinner with 5+ [ColdBlackTear], uses an AoE Skill next turn\nTurn End after getting Staggered for the first time: if all Sinners have [ColdBlackTear], gain [SignOfDespair] next turn
   PL: na koniec tury po pierwszym Przełamaniu, jeżeli jakiś Grzesznik ma 5+ [ColdBlackTear], używa w następnej turze Umiejętności obszarowej\nna koniec tury po pierwszym Przełamaniu, jeżeli wszyscy Grzesznicy mają [ColdBlackTear], zyskuje w następnej turze [SignOfDespair]

281. [AI · desc] 처음 흐트러졌을 경우 다음 턴에 흐트러짐을 해제하고, 매 턴마다 [Protection] 10과 보호막 500 얻음\n다음 턴에 잊혀진 기사의 검을 소환함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122304].desc
   EN: When Staggered for the first time, recover from Stagger next turn; then, gain 10 [Protection] and 500 Shield every turn\nSummon a Forgotten Knight's Sword next turn
   PL: przy pierwszym Przełamaniu dochodzi do siebie z Przełamania w następnej turze, po czym co turę zyskuje 10 [Protection] i 500 Tarczy\nw następnej turze przyzywa Sword of a Forgotten Knight

282. [AI · desc] 검이 자신에게 꽂힐 때 마다 매 턴마다 얻는 [Protection]를 3, 보호막을 100 감소하고, [CollapsedPride]를 1 얻음\n자신의 [CollapsedPride]가 3일 경우 [Protection]와 보호막을 더 이상 얻지 않고 다음 턴에 흐트러짐 상태가 되고 [WornOutKnight]를 얻음
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122305].desc
   EN: Every time a sword pierces this unit, gain 1 [CollapsedPride], and [Protection] gained every turn is reduced by 3 while Shield HP gained every turn is reduced by 100\nAt 3 [CollapsedPride], this unit no longer gains [Protection] and Shield every turn, and instead becomes Staggered next turn and gains [WornOutKnight]
   PL: za każdym razem, gdy miecz wbije się w tę jednostkę, zyskuje 1 [CollapsedPride], a zyskiwane co turę [Protection] maleje o 3, a zyskiwane co turę HP Tarczy maleje o 100\nprzy 3 [CollapsedPride] jednostka przestaje zyskiwać [Protection] i Tarczę co turę, a zamiast tego zostaje Przełamana w następnej turze i zyskuje [WornOutKnight]

283. [AI · desc] 처음 흐트러졌을 경우 다음 턴에 흐트러짐을 해제하고, 매 턴마다 [Protection] 10과 보호막 500 얻음\n다음 턴에 마음을 부수는 검, 마음을 찢는 검, 마음을 꿰뚫는 검을 소환함
   źródło: Passives_Abnormality-walpu6.json :: dataList[id=122307].desc
   EN: When Staggered for the first time, recover from Stagger next turn; then, gain 10 [Protection] and 500 Shield every turn\nSummon Heart-breaking Sword, Heart-tearing Sword, and Heart-piercing Sword next turn
   PL: przy pierwszym Przełamaniu dochodzi do siebie z Przełamania w następnej turze, po czym co turę zyskuje 10 [Protection] i 500 Tarczy\nw następnej turze przyzywa Heart-breaking Sword, Heart-tearing Sword i Heart-piercing Sword

284. [AI · desc] 등장 시 [RunHallway]를 1~3 얻음\n턴 시작 시 [RunHallway]가 0이면, ‘무리 이동’ 스킬 사용\n(흐트러짐 상태 일 시, 흐트러짐 상태를 해제하고 발동)\n\n전투에 ‘큥큥이’가 있으면, 해당 패시브 발동하지 않음
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136601].desc
   EN: Upon entry, gain 1~3 [RunHallway]\nTurn Start: At 0 [RunHallway], use 'Herd Migration'\n(If this unit is Staggered, recover from Stagger when this effect triggers)\n\nIf 'BunBun' is on the battlefield, this passive does not activate
   PL: przy pojawieniu się zyskuje 1~3 [RunHallway]\nna początku tury, przy 0 [RunHallway], używa Umiejętności „Herd Migration"\n(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)\n\njeżeli na polu bitwy jest „BunBun", ta pasywka nie aktywuje się

285. [AI · desc] 스테이지 시작 시 [RunHallway] 3 얻음\n턴 시작 시 [RunHallway]가 0이면, ‘무리 이동’ 스킬 사용\n(흐트러짐 상태 일 시, 흐트러짐 상태를 해제하고 발동)\n\n전투 중 ‘자신이 소환한 뀽뀽이’ 이외 남은 ‘뀽뀽이’가 없는 경우\n‘무리 이동’의 스킬 효과가 발동하지 않으며, 다음 턴 [RunHallway] 3 얻음
   źródło: Passives_Abnormality-walpu8.json :: dataList[id=136901].desc
   EN: Encounter Start: Gain 3 [RunHallway]\nTurn Start: At 0 [RunHallway], use 'Herd Migration'\n(If this unit is Staggered, recover from Stagger when this effect triggers)\n\nIf there are no BongBongs left on the battlefield except for "BongBongs spawned by this unit", the Skill effects of 'Herd Migration' do not trigger, and this unit gains 3 [RunHallway] next turn
   PL: na początku walki zyskuje 3 [RunHallway]\nna początku tury, przy 0 [RunHallway], używa Umiejętności „Herd Migration"\n(jeżeli jednostka jest Przełamana, dochodzi do siebie z Przełamania przy aktywacji tego efektu)\n\njeżeli na polu bitwy nie pozostał żaden „BongBong" poza „BongBongami przywołanymi przez tę jednostkę", efekty Umiejętności „Herd Migration" nie aktywują się, a jednostka zyskuje 3 [RunHallway] w następnej turze

286. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 [Combustion] 피해 50% 감소.
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815101].desc
   EN: Unless this unit is Staggered or Part Broken, take 50% less [Combustion] damage.
   PL: o ile jednostka nie jest Przełamana lub nie ma zniszczonej części, otrzymuje -50% obrażeń z [Combustion].

287. [AI · name] 죄악 저항
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815101].name ; dataList[id=815201].name
   EN: Sin Resistance
   PL: Odporność na grzechy

288. [AI · desc] 흐트러짐 상태, 부위 파괴 상태가 아니라면 자신이 받는 [Sinking] 피해 50% 감소.
   źródło: Passives_Abnormality-ycgd.json :: dataList[id=815201].desc
   EN: Unless this unit is Staggered or Part Broken, take 50% less [Sinking] damage.
   PL: o ile jednostka nie jest Przełamana lub nie ma zniszczonej części, otrzymuje -50% obrażeń z [Sinking].

289. [AI · desc] 분노 내성이 상승한다.\n우울 내성이 하락한다.
   źródło: Passives_Abnormality.json :: dataList[id=803101].desc
   EN: Wrath Resistance increases.\nGloom Resistance decreases.
   PL: odporność na Gniew wzrasta.\nodporność na Przygnębienie maleje.

290. [AI · name] 물주머니
   źródło: Passives_Abnormality.json :: dataList[id=803102].name
   EN: Fluid Sac
   PL: Wodny Pęcherz

291. [AI · desc] 전봇대가 흐트러지거나 부위 파괴되었을 때, 번개가 0이 됨. 해당 턴동안 골목파수견의 공격 스킬이 전부 취소된다.
   źródło: Passives_Abnormality.json :: dataList[id=803203].desc
   EN: When the telephone pole is Staggered or Broken, lose all Lightning.\nAll attacks of Alleyway Watchdog will then be canceled for the turn.
   PL: gdy Słup Telekomunikacyjny zostaje przełamany lub zniszczony, Błyskawice spadają do 0. w tej turze wszystkie umiejętności ataku Alleyway Watchdog zostają anulowane.

292. [AI · desc] 턴 종료 시 해소되지 않은 슬픔 이 3 이상 있을 때, 머리가 파괴되어 있는 경우, 다음 턴에 흐트러짐 상태가 된다.
   źródło: Passives_Abnormality.json :: dataList[id=804102].desc
   EN: At the end of the turn, if the unit has 3+ Unresolved Sorrow and the head is broken, becomes staggered next turn.
   PL: na koniec tury, jeżeli jednostka ma 3+ Nierozwiązanego Smutku, a głowa jest zniszczona, w następnej turze przechodzi w stan Przełamania.

293. [AI · desc] 머리가 흐트러짐 상태가 되면, 다음 턴에 모든 부위가 흐트러짐 상태가 된다.
   źródło: Passives_Abnormality.json :: dataList[id=804103].desc
   EN: When the head is staggered, all parts become staggered next turn.
   PL: gdy głowa przechodzi w stan Przełamania, wszystkie Części przechodzą w stan Przełamania w następnej turze.

294. [AI · desc] 머리가 파괴되면 다음 턴에 모든 부위가 흐트러짐 상태가 된다. 이후 이번 전투 동안 모든 부위가 공격 위력 감소 3을 얻는다.
   źródło: Passives_Abnormality.json :: dataList[id=804104].desc
   EN: When the head is broken, all parts become staggered next turn. Afterwards, all parts have 3 Attack Power Down for the duration of the battle.
   PL: gdy głowa zostaje zniszczona, wszystkie Części przechodzą w stan Przełamania w następnej turze. później, przez resztę walki wszystkie Części mają 3 Spadek Mocy Ataku.

295. [AI · desc] 패닉 상태면 흐트러짐 상태가 됨
   źródło: Passives_Abnormality.json :: dataList[id=804303].desc
   EN: In panic, become staggered.
   PL: w Panice przechodzi w stan Przełamania

296. [AI · desc] 체력이 50% 이하가 되면 특정 1명을 지정하는 특수 스킬 사용\n해당 턴 부터 다음 2턴 동안 흐트러짐, 패닉 상태가 되지 않음.\n대결 효과를 보유한 캐릭터가 이상이면, 동백이 공격 위력 증가 1을 얻음\n이상이 대결에서 승리한 경우, 다음 턴에 모든 아군이 피해량 증가 3을 얻음.\n동백이 대결에서 승리한 경우, 정신력을 최대로 회복함.
   źródło: Passives_Abnormality.json :: dataList[id=804403].desc
   EN: When HP falls below 50%, uses a special skill to target 1 unit, then becomes immune to Stagger and Panic for the next 2 turns.\nIf Yi Sang has 'Dueling', Dongbaek gains 1 Attack Power Up.\nIf Yi Sang wins the duel, all allies gain 3 Damage Up next turn.\nIf Dongbaek wins the duel, Dongbaek fully heals SP.
   PL: gdy HP spadnie poniżej 50%, używa specjalnej Umiejętności wskazującej 1 jednostkę, a przez następne 2 tury staje się odporna na Przełamanie i Panikę.\njeżeli Yi Sang ma 'Dueling', Dongbaek zyskuje 1 Wzrost Mocy Ataku.\njeżeli Yi Sang wygra pojedynek, wszyscy sojusznicy zyskują 3 Wzrost Obrażeń w następnej turze.\njeżeli Dongbaek wygra pojedynek, w pełni przywraca Poczytalność.

297. [AI · desc] 똬리틀기 사용 후 보호막을 전부 소모할 시 자가 충전 소모.\n모든 부위가 다음 턴에 흐트러짐 상태가 됨.
   źródło: Passives_Abnormality.json :: dataList[id=804504].desc
   EN: After using 'Coil Up', if the Shield is exhausted, spend Self-charge.\nAll parts become staggered next turn.
   PL: po użyciu 'Coil Up', jeżeli Tarcza została zużyta, zużywa Samoładowanie.\nwszystkie Części przechodzą w stan Przełamania w następnej turze.

298. [AI · desc] 취기 5이상인 적에게 "이건 내가 먹어야지!"를 적중시켰다면, 흐트러짐 상태가 됨.
   źródło: Passives_Abnormality.json :: dataList[id=804801].desc
   EN: After using 'I'll Have This!' on enemies with 5+ Tipsy and successfully landing the attack, become staggered.
   PL: jeżeli 'I'll Have This!' trafi wroga z 5+ Pijackim Nastrojem, przechodzi w stan Przełamania.

299. [AI · desc] 흐트러짐 상태에서 돌아올 때 공격 위력 증가 1을 얻음
   źródło: Passives_Abnormality.json :: dataList[id=805006].desc
   EN: When recovering from stagger, gain 1 Attack Power Up.
   PL: powracając z Przełamania, zyskuje 1 Wzrost Mocy Ataku

300. [AI · desc] 양분이 되어주세요 스킬을 3번 사용하면 다음 턴에 흐트러짐 상태가 됨
   źródło: Passives_Abnormality.json :: dataList[id=805007].desc
   EN: After using the skill Please Be My Nutrient 3 times, become staggered next turn.
   PL: po 3-krotnym użyciu Umiejętności 'Please Be My Nutrient', w następnej turze przechodzi w stan Przełamania

301. [AI · desc] 턴 종료 시 [PreparedMeat]가 부여된 아군이 흐트러짐 상태면, 해당 캐릭터를 처치함.
   źródło: Passives_Abnormality.json :: dataList[id=826501].desc
   EN: Turn End: If the ally with [PreparedMeat] is Staggered, kill the ally.
   PL: na koniec tury: jeżeli sojusznik z [PreparedMeat] jest Przełamany, zabija tego sojusznika.

302. [AI · desc] 이 유닛이 처치되면 kqe-1j-23가 피해를 100 받고, 다음 턴에 흐트러짐 상태가 된다.\n이후 이번 전투동안 팔을 활용한 스킬을 사용할 수 없게 된다.
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852001].desc
   EN: When this unit is defeated, Kqe-1j-23 takes 100 damage and becomes Staggered next turn.\nIt then loses arm-related skills for the rest of the battle.
   PL: gdy ta jednostka zostaje pokonana, Kqe-1j-23 otrzymuje 100 obrażeń i w następnej turze przechodzi w stan Przełamania.\npóźniej, do końca walki, traci Umiejętności wykorzystujące ramiona.

303. [AI · desc] 턴 시작 시, 체력이 소모되어 있다면 전체 체력의 25% 회복 (최대 3회, 흐트러짐 상태라면 흐트러짐 해제)
   źródło: Passives_Abnormality_Refraction.json :: dataList[id=852102].desc
   EN: Turn Start: If this unit's HP is not at full, heal 25% HP (max 3 times; recover from Stagger if this unit is Staggered)
   PL: na początku tury: jeżeli HP jednostki nie jest pełne, przywraca 25% HP (maks. 3 razy; dochodzi do siebie z Przełamania, jeżeli jest Przełamana)

304. [AI · desc] 전봇대가 흐트러짐 상태거나 부위 파괴되었으면, [DogThunder]가 0이 되고 이번 턴에 골목파수견의 공격 스킬이 전부 취소됨
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=951803].desc
   EN: When the telephone pole is Staggered or Broken, lose all [DogThunder];\nAll Attack Skills of the Alleyway Watchdog will then be canceled for the turn
   PL: gdy Słup Telekomunikacyjny zostaje Przełamany lub zniszczony, [DogThunder] spada do 0;\nwszystkie Umiejętności ataku Alleyway Watchdog zostają w tej turze anulowane

305. [AI · desc] 사망 시, kqe-1j-23가 100 피해를 받고, 다음 턴에 흐트러짐 상태가 되며, 이번 전투동안 [Duress]을 부여하는 스킬 사용 불가
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952001].desc
   EN: On death, kqe-1j-23 takes 100 damage, becomes Staggered next turn, and is prohibited from using all Skills that inflict [Duress] for the rest of the Encounter
   PL: w chwili śmierci kqe-1j-23 otrzymuje 100 obrażeń, w następnej turze przechodzi w stan Przełamania, a przez resztę walki nie może używać Umiejętności nakładających [Duress]

306. [AI · desc] [BloodPocket]가 있으면, 몸통의 분노 내성 -50%, 우울 내성 +50%
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952101].desc
   EN: If this unit has [BloodPocket]:\n- The Body's Wrath Resist. -50%\n- The Body's Gloom Resist. +50%
   PL: jeżeli jednostka ma [BloodPocket]:\n- odporność Korpusa na Gniew -50%\n- odporność Korpusa na Przygnębienie +50%

307. [AI · name] 물주머니
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952102].name
   EN: Fluid Sac
   PL: Wodny Pęcherz

308. [AI · desc] 턴 시작 시, 체력이 소모되어 있다면 전체 체력의 25% 회복 (최대 3회, 흐트러짐 상태라면 흐트러짐 해제)
   źródło: Passives_Abnormality_Refraction1BokGak.json :: dataList[id=952702].desc
   EN: Turn Start: If this unit's HP is not at full, heal 25% HP (max 3 times; recover from Stagger if this unit is Staggered)
   PL: na początku tury: jeżeli HP jednostki nie jest pełne, przywraca 25% HP (maks. 3 razy; dochodzi do siebie z Przełamania, jeżeli jest Przełamana)

309. [AI · desc] 인격에게 죽었을 때, 모든 인격에게 다음 턴에 취기 5를 부여.\n죽지 않았을 때, 신사 요정에게 다음 턴에 체력 10% 회복, 공격 위력 증가 2, 신속 2, 보호 2를 부여함.\n턴 종료 시 소멸
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854301].desc ; dataList[id=854801].desc
   EN: When defeated by an Identity, inflict 5 Tipsy on all Identities next turn\nIf not defeated, Fairy Gentleman heals 10% HP and gains 2 Attack Power Up, 2 Haste, and 2 Protection next turn\nExpires at Turn End
   PL: gdy pokonane przez Tożsamość, nakłada 5 Pijackiego Nastroju wszystkim Tożsamościom w następnej turze.\njeżeli nie pokonane, Fairy Gentleman przywraca 10% HP i zyskuje 2 Wzrost Mocy Ataku, 2 Pośpiechu i 2 Ochrony w następnej turze.\nwygasa na koniec tury

310. [AI · desc] 요정이 죽었을 때, 모든 인격이 다음 턴에 호흡 5, 호흡 횟수 2 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854907].desc
   EN: When the Fairy is killed, all Identities gain 5 Poise and 2 Poise Count next turn
   PL: gdy Wróżka ginie, wszystkie Tożsamości zyskują 5 Poise i 2 Liczniki Poise w następnej turze

311. [AI · desc] 2턴부터 일정 턴마다 차원으로 숨음.\n모든 부위가 흐트러짐 상태이면, 다음 턴에 숨음.\n차원으로 숨었을 때에는, 흐트러짐 상태가 되지 않음.\n본체 체력이 최대 체력의 30% 이하면, 차원으로 숨지 않음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855001].desc
   EN: Starting from turn 2, escape to a 'Dimensional Rift' every few turns.\nWhen all parts are Staggered, escape to a 'Dimensional Rift' next turn.\nCannot be Staggered while inside a 'Dimensional Rift'.\nWhen Core is at 30% or less HP, does not escape to a 'Dimensional Rift'.
   PL: od 2. tury, co kilka tur ucieka do 'Dimensional Rift'.\ngdy wszystkie Części są Przełamane, ucieka do 'Dimensional Rift' w następnej turze.\npo ukryciu się w 'Dimensional Rift' nie może być Przełamana.\ngdy HP Core wynosi 30% lub mniej, nie ucieka do 'Dimensional Rift'.

312. [AI · desc] 모든 차원이 생성된 턴에 파괴되면, 다음 턴에 스스로 차원을 찢고 나옴.\n이후 충전 횟수 5를 잃고, 모든 부위가 흐트러짐 손상 30을 입음.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855002].desc
   EN: When all 'Dimensional Rifts' are broken on the same turn they are created, voluntarily emerge from a 'Dimensional Rift' next turn.\nAfterward, lose 5 Charge Count and raise Stagger Threshold by 30 on all parts.
   PL: gdy wszystkie 'Dimensional Rifts' zostaną zniszczone w tej samej turze, w której powstały, dobrowolnie wychodzi z 'Dimensional Rift' w następnej turze.\npóźniej traci 5 Liczników Ładowania i podnosi Próg Przełamania o 30 na wszystkich Częściach.

313. [AI · desc] 턴 종료 시 체력이 6% ~ 24%사이로 남았을 때, 전체 체력의 80%만큼 본체와 부위체력 즉시 회복. 흐트러짐 상태 해제. (최대 1회)
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=855101].desc
   EN: At the end of the turn, if the HP is between 6% and 24%, Core parts instantly heal up to 80% of Max HP, and recover from stagger. (One-time only)
   PL: na koniec tury, jeżeli HP wynosi między 6% a 24%, Core i Części natychmiast przywracają do 80% Maks. HP i dochodzą do siebie z Przełamania. (tylko 1 raz)

314. [AI · desc] 피격 시 다음 턴에 흐트러짐 상태가 아니면 보호 5를 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856601].desc
   EN: When hit, gain 5 Protection next turn unless Staggered
   PL: przy trafieniu zyskuje 5 Ochrony w następnej turze, jeżeli nie jest Przełamana

315. [AI · desc] 피격 시 다음 턴에 우울 내성이 약점(1.5)으로 변경되고, 보호 5 를 얻음
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856802].desc
   EN: When hit, Gloom Resist turns into Gloom Weak(1.5) and gain 5 Protection
   PL: przy trafieniu odporność na Przygnębienie zmienia się w słabość Przygnębienia (1.5) i zyskuje 5 Ochrony

316. [AI · name] 일렁이는 우울
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=856804].name
   EN: Shimmering Gloom
   PL: Drgająca Przygnębienie

317. [AI · desc] 체력이 0이 되면, 무작위 인격 3명에게 다음 턴에 [TipsinessRail] 5를 부여하고, 남은 인격에게 다음 턴에 [ParryingResultDown] 5를 부여함\n\n턴 종료시 요정주가 소멸하고, 다음 턴에 신사 요정의 본체 체력 10% 회복, [Enhancement] 2, [Agility] 2, [Protection] 2를 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960201].desc
   EN: At 0 HP, inflict 5 [TipsinessRail] on 3 random Identities next turn, and inflict 5 [ParryingResultDown] on the other Identities next turn\n\nTurn End: Fairy Wine is removed from the field; Fairy Gentleman heals 10% Core HP and gains 2 [Enhancement], 2 [Agility], and 2 [Protection] next turn
   PL: przy 0 HP, nakłada 5 [TipsinessRail] na 3 losowe Tożsamości w następnej turze, a pozostałym Tożsamościom nakłada 5 [ParryingResultDown] w następnej turze\n\nna koniec tury Fairy Wine znika z pola; Fairy Gentleman przywraca 10% HP Core i zyskuje 2 [Enhancement], 2 [Agility] i 2 [Protection] w następnej turze

318. [AI · desc] 두 번째 턴부터 일정 턴마다 4개의 무작위 차원을 소환하여 몸을 숨김.\n- 모든 부위가 흐트러짐 상태이면, 다음 턴에 발동\n- 차원으로 몸을 숨긴 상태에서는 흐트러짐 상태가 되지 않음.
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960501].desc
   EN: Starting from Turn 2, this unit summons 4 random Dimensions and hides\n- When all Parts are Staggered, this effect activates next turn\n- Cannot be Staggered while hidden inside a "Dimensional Rift"
   PL: od 2. tury, co kilka tur przywołuje 4 losowe Wymiary i ukrywa się.\n- gdy wszystkie Części są Przełamane, efekt uruchamia się w następnej turze\n- po ukryciu się w 'Dimensional Rift' nie może być Przełamana.

319. [AI · desc] 차원이 모두 파괴되면, 다음 턴에 차원에서 빠져나와 자신을 드러냄\n이후 [Charge] 횟수 5를 잃고, 모든 부위가 흐트러짐 손상 30을 입음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960502].desc
   EN: When all "Dimensional Rifts" are broken, this unit voluntarily emerges from a "Dimensional Rift" next turn\nAfterward, this unit loses 5 [Charge] Count and all of its Parts' Stagger Thresholds are raised by 30
   PL: gdy wszystkie 'Dimensional Rifts' zostaną zniszczone, dobrowolnie wychodzi z 'Dimensional Rift' w następnej turze i się ujawnia\npóźniej traci 5 Liczników [Charge], a Próg Przełamania wszystkich Części podnosi się o 30

320. [AI · desc] 피격 시 다음 턴에 흐트러짐 상태가 아니면 [Protection] 5를 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961301].desc
   EN: When hit, gain 5 [Protection] next turn unless Staggered
   PL: przy trafieniu zyskuje 5 [Protection] w następnej turze, jeżeli nie jest Przełamana

321. [AI · desc] 피격 시 다음 턴에 우울 내성이 약점(1.5)으로 변경되고, [Protection] 5 를 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961502].desc
   EN: When hit, change Gloom Resist. to Weak(1.5) and gain 5 [Protection] next turn
   PL: przy trafieniu odporność na Przygnębienie zmienia się w słabość Przygnębienia (1.5) i zyskuje 5 [Protection] w następnej turze

322. [AI · name] 일렁이는 우울
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961504].name
   EN: Shimmering Gloom
   PL: Drgająca Przygnębienie

323. [AI · desc] 턴 종료 시 체력이 6% ~ 24% 사이로 남았을 때, 전체 체력의 80%만큼 본체와 부위 체력 즉시 회복. 흐트러짐 상태 해제 (전투당 1회)
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=961801].desc
   EN: Turn End: If the HP is between 6% and 24%, the Core and Parts instantly heal up to 80% of max HP, and this unit recovers from Stagger (once per Encounter)
   PL: na koniec tury, jeżeli HP wynosi między 6% a 24%, Core i Części natychmiast przywracają do 80% Maks. HP, a jednostka dochodzi do siebie z Przełamania. (raz na walkę)

324. [AI · desc] 요정이 죽었을 때, 모든 인격이 다음 턴에 [Breath] 5, [Breath] 횟수 2 얻음
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962007].desc
   EN: When the Fairy is killed, all Identities gain 5 [Breath] and +2 [Breath] Count next turn
   PL: gdy Wróżka ginie, wszystkie Tożsamości zyskują 5 [Breath] i 2 Licznika [Breath] w następnej turze

325. [AI · desc] 이 유닛이 인격의 스킬 종료시 사망했으면, 해당 인격이 정신력 10 회복, 다음 턴에 [Agility] 2 얻음\n\n이 유닛 사망 시, 떠돌이 여우에게 모든 부위에 [ShardOfUmbrella] 1과 [Binding] 2 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962501].desc
   EN: When this unit is defeated at Skill End of an Identity, the said Identity heals 10 SP and gains 2 [Agility] next turn \n\nWhen this unit is defeated, inflict 1 [ShardOfUmbrella] and 2 [Binding] on all Drifting Fox Parts
   PL: gdy ta jednostka ginie na koniec Umiejętności Tożsamości, ta Tożsamość przywraca 10 Poczytalności i zyskuje 2 [Agility] w następnej turze\n\ngdy ta jednostka ginie, nakłada 1 [ShardOfUmbrella] i 2 [Binding] na wszystkie Części Drifting Fox

326. [AI · desc] 턴 시작시 자신의 녹색 점액이 0이면, 흐트러짐 상태가 됨. 진주 부위가 흐트러짐 상태일 때, 진주 부위의 속성 내성이 0.5씩 감소함.\n흐트러짐이 풀릴 때, 녹색 점액 10을 얻음.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857301].desc
   EN: Turn Start: If at 0 Green Slime, become Staggered. When the Pearl Part is Staggered, Pearl Part loses all Affinity Resistances by 0.5.\nGain 10 Green Slime when recovering from Stagger.
   PL: na początku tury, jeżeli Zielony Śluz wynosi 0, przechodzi w Przełamanie. gdy Część-Perła jest Przełamana, wszystkie Odporności na Atrybuty Części-Perły maleją o 0.5.\ngdy dochodzi do siebie z Przełamania, zyskuje 10 Zielonego Śluzu.

327. [AI · desc] 턴 종료 시 흐트러짐 상태인 적이 흐트러짐 상태에서 풀려나는 대신 다음 턴에 (흐트러짐 단계 × 8)만큼 [Laceration], [Reduction] 2를 얻음.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=857801].desc
   EN: Turn End: un-Stagger enemies, and inflict (Stagger LV x 8) [Laceration] and 2 [Reduction] on them next turn.
   PL: na koniec tury przywraca wrogów z Przełamania i nakłada im (Poziom Przełamania x 8) [Laceration] oraz 2 [Reduction] w następnej turze.

328. [AI · desc] 현재 본체 체력이 최대 체력의 30%이하가 되면, 모든 인격의 [MRcAmBa], [MRcAmBc]을 제거하고 모든 인격에게 [MRcAmBd]를 부여함.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=858502].desc
   EN: When the Core HP drops below 30% of Max HP, remove [MRcAmBa] and [MRcAmBc] from all Identities; then, inflict [MRcAmBd] against all Identities.
   PL: gdy HP Core spadnie poniżej 30% Maks. HP, usuwa [MRcAmBa] i [MRcAmBc] wszystkim Tożsamościom; następnie nakłada [MRcAmBd] na wszystkie Tożsamości.

329. [AI · desc] 경멸을 가지고 있는 상태로 손아귀가 되었다면, 인격에 의해 손아귀가 파괴될 때, 턴 종료 시 모든 인격의 경멸 없앰.
   źródło: Passives_Abnormality_Refraction3.json :: dataList[id=860402].desc
   EN: Turn End: If this unit had <noparse>Contempt</noparse> when getting Grasped, remove <noparse>Contempt</noparse> from all Identities when the Grasp is broken by an Identity.
   PL: na koniec tury, jeżeli ta jednostka stała się Uchwytem, mając <noparse>Contempt</noparse>, usuwa <noparse>Contempt</noparse> wszystkim Tożsamościom, gdy Uchwyt zostaje zniszczony przez Tożsamość.

330. [AI · desc] [ConnectedPlug]당 속도 최소값 1증가, [Vulnerable] 1, [AttackDmgUp] 1을 얻음\n[ConnectedPlug]가 3이 되어 다음 턴에 흐트러짐 상태가 된다면 [Vulnerable] 4를 얻음
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=860801].desc
   EN: For every [ConnectedPlug], gain 1 Min. Speed value, 1 [Vulnerable], and 1 [AttackDmgUp]\nWhen this unit is Staggered next turn due to having 3 [ConnectedPlug], gain 4 [Vulnerable]
   PL: za każdy [ConnectedPlug], Minimalna Szybkość +1, zyskuje 1 [Vulnerable] i 1 [AttackDmgUp]\ngdy jednostka przechodzi w Przełamanie w następnej turze z powodu posiadania 3 [ConnectedPlug], zyskuje 4 [Vulnerable]

331. [AI · desc] 턴 종료시 [BloodDinner]이 20 이상이면, 최대 50까지 소모하여 소모한 [BloodDinner]만큼 본체와 머리 부위 체력 회복\n- 머리 부위가 흐트러졌거나, 파괴된 상태면 발동하지 않음
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863301].desc
   EN: Turn End: at 20+ [BloodDinner], consume up to 50 [BloodDinner] and heal the Core and the Head Parts equal to [BloodDinner] consumed\n- Does not activate if the Head Part is either Staggered or Destroyed
   PL: na koniec tury, przy 20+ [BloodDinner], zużywa do 50 [BloodDinner] i przywraca Core i Części-Głowie HP równe zużytemu [BloodDinner]\n- nie uruchamia się, jeżeli Część-Głowa jest Przełamana albo zniszczona

332. [AI · desc] 공격 종료 시 자신의 공격 스킬로 입힌 피해량의 절반만큼 본체, 부위 체력 회복\n- 머리 부위가 흐트러졌거나, 파괴된 상태면 발동하지 않음
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863302].desc
   EN: Attack End: Heal the Core and the Part equal to the amount of damage this unit's Attack Skill dealt\n- Does not activate if the Head Part is either Staggered or Destroyed
   PL: na koniec ataku, przywraca Core i Części HP równe obrażeniom zadanym przez Umiejętność ataku tej jednostki\n- nie uruchamia się, jeżeli Część-Głowa jest Przełamana albo zniszczona

333. [AI · desc] 몸통 부위에 스킬로 피해를 입으면, 공격자의 [Laceration] 횟수 1 증가 (인격 당 턴 당 1회)
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863306].desc
   EN: If this unit's Body Part takes damage from an enemy Skill, inflict +1 [Laceration] Count on the attacker (once per turn per Identity)
   PL: gdy Część-Korpus tej jednostki przyjmuje obrażenia od Umiejętności wroga, nakłada +1 Licznik [Laceration] na atakującego (1 raz na turę na Tożsamość)

334. [AI · desc] 이 캐릭터가 전투에 등장하면, [TimeEntangleFour] 얻음\n[TimeGapAb]가 없으면, [TimeGapAb]를 ([TimeEntangleDesc] 단계 x  400)만큼 얻음. ([TimeEntangleDesc] 단계 당 1회)\n\n[TimeEntangleDesc] 3, 4단계에서 <color=#ff6000><mark=#ff000040><b><u>[TimeGapAb]를 모두 잃으면 패턴이 변경되고, 다음 턴 동안 흐트러짐</u></b></mark></color>\n\n[TimeEntangleDesc] 2단계에서 <color=#ff6000><mark=#ff000040><b><u>[TimeGapAb]를 모두 잃으면 패턴이 변경됨</u></b></mark></color>\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955002].desc
   EN: Upon entering the Encounter, this unit gains [TimeEntangleFour]\nIf this unit does not have [TimeGapAb], this unit gains [TimeGapAb] equal to ([TimeEntangleDesc] stage x 400) (once per [TimeEntangleDesc] stage)\n\nAt stage 3 and 4 [TimeEntangleDesc], <color=#ff6000><mark=#ff000040><b><u>if this unit loses all [TimeGapAb], the pattern changes and become Staggered for the next turn</u></b></mark></color>\n\nAt stage 2 [TimeEntangleDesc], <color=#ff6000><mark=#ff000040><b><u>if this unit loses all [TimeGapAb], the pattern changes</u></b></mark></color>\n\nTake -30% HP, SP damage from [Combustion], [Laceration], [Burst], and [Sinking]; -30% to Stagger Threshold raised by [Vibration]
   PL: po pojawieniu się w walce ta jednostka zyskuje [TimeEntangleFour]\njeżeli ta jednostka nie ma [TimeGapAb], zyskuje [TimeGapAb] równe (stopień [TimeEntangleDesc] x 400) (1 raz na stopień [TimeEntangleDesc])\n\nna stopniu 3 i 4 [TimeEntangleDesc], <color=#ff6000><mark=#ff000040><b><u>jeżeli ta jednostka straci całą wartość [TimeGapAb], wzorzec się zmienia, a w następnej turze przechodzi w Przełamanie</u></b></mark></color>\n\nna stopniu 2 [TimeEntangleDesc], <color=#ff6000><mark=#ff000040><b><u>jeżeli ta jednostka straci całą wartość [TimeGapAb], wzorzec się zmienia</u></b></mark></color>\n\notrzymuje -30% obrażeń HP i Poczytalności od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]; [Vibration] podnosi Próg Przełamania o 30% mniej

335. [AI · name] 방어기제
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955303].name ; dataList[id=955310].name
   EN: Defense Mechanism
   PL: Mechanizm obronny

336. [AI · name] 확증편향
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955304].name
   EN: Confirmation Bias
   PL: Efekt potwierdzenia

337. [AI · name] 가설 정립
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955305].name
   EN: Establish Hypothesis
   PL: Postawienie hipotezy

338. [AI · name] 부적응
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955306].name ; dataList[id=955311].name
   EN: Maladaptation
   PL: Nieprzystosowanie

339. [AI · name] 엉성한 방어기제
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955307].name
   EN: Inadequate Defense Mechanism
   PL: Nieudolny mechanizm obronny

340. [AI · name] 자기 의심
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955308].name
   EN: Self-doubt
   PL: Zwątpienie w siebie

341. [AI · desc] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제. 이후 [CrimsonTakeDamageUp] 2 얻고 다음 턴까지 ‘설치 미술 제 3호 ‘간이늑골’’ 사용 불가능 (전투당 1회)\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955401].desc
   EN: Take -30% HP, SP damage from [Combustion], [Vibration], [Burst], and [Sinking]\nTake -50% damage from [Laceration]\n\nTurn Start: If this unit is Staggered, recover from Stagger. Afterward, gain 2 [CrimsonTakeDamageUp] and becomes unable to use "Installation Art no. 3: Improvised Ribcage" until next turn (once per Encounter)\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: otrzymuje -30% obrażeń HP i Poczytalności od [Combustion], [Vibration], [Burst] i [Sinking]\notrzymuje -50% obrażeń od [Laceration]\n\nna początku tury, jeżeli jest Przełamana, dochodzi do siebie z Przełamania. następnie zyskuje 2 [CrimsonTakeDamageUp] i do następnej tury nie może użyć „Installation Art no. 3: Improvised Ribcage" (1 raz na walkę)\n\nna koniec tury za każde 4 [Combustion] na sobie zyskuje 1 [DefenseDown] w następnej turze (maks. 15)

342. [AI · desc] [StackPresentActivate]면, 다음 효과가 적용됨\n- 크리티컬 발동 시 [Breath] 횟수가 감소하지 않으며, 턴 시작 시 (2 + 수감자 수)만큼 [Breath] 얻고 [Breath] 횟수 증가\n- 스킬 ‘파사’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackPresentActivate]/2)만큼 흐트러짐 피해 (소수점 버림)’ 효과 추가\n- 적중 시 크리티컬 피해량 +(자신의 [Breath] 위력과 횟수 합 x 2)% (최대 120%, 합 패배 시 수치가 1/3으로 감소)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567020].desc
   EN: When [StackPresentActivate], gain the following effects:\n- Does not lose [Breath] Count On Crit; Turn Start: gain (2 + # of Sinners) [Breath] and [Breath] Count\n- Skill "Smite the Wicked" gains Final Power +2 and its final Coin gains "On Hit, raise Stagger Threshold by ([StackPresentActivate] Stack / 2) (rounded down)" effect\n- On Hit, deal +(([Breath] Potency on self + [Breath] Count on self) x 2)% damage on Critical Hit (max 120%; on Clash Lose, apply only one-third of the effect's full value)
   PL: gdy aktywny jest [StackPresentActivate], zyskuje następujące efekty:\n- przy trafieniu krytycznym nie traci Liczników [Breath]; na początku tury zyskuje (2 + liczba Grzeszników) [Breath] i zwiększa Licznik [Breath]\n- Umiejętność „Smite the Wicked" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu podnosi Próg Przełamania o (Stos [StackPresentActivate]/2) (zaokrąglone w dół)"\n- przy trafieniu krytycznym zadaje +((Moc [Breath] na sobie + Licznik [Breath] na sobie) x 2)% obrażeń (maks. 120%; w razie przegranej Starcia stosowana jest tylko 1/3 pełnej wartości efektu)

343. [AI · desc] [StackPresentActivate]면, 다음 효과가 적용됨\n<mark=#000000AA>- <color=#e5e5e5><s></color>크리티컬 발동 시 [Breath] 횟수가 감소하지 않으며, 턴 시작 시 (2 + 수감자 수)만큼 [Breath] 얻고 [Breath] 횟수 증가<color=#ff0000></s></color></mark>\n- 스킬 ‘파사’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackPresentActivate]/2)만큼 흐트러짐 피해 (소수점 버림)’ 효과 추가\n- 적중 시 크리티컬 피해량 +(자신의 [Breath] 위력과 횟수 합 x 2)% (최대 120%, 합 패배 시 수치가 1/3으로 감소)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567021].desc
   EN: When [StackPresentActivate], gain the following effects:\n<mark=#000000AA>- <color=#e5e5e5><s></color>Does not lose [Breath] Count On Crit; Turn Start: gain (2 + # of Sinners) [Breath] and [Breath] Count<color=#ff0000></s></color></mark>\n- Skill "Smite the Wicked" gains Final Power +2 and its final Coin gains "On Hit, raise Stagger Threshold by ([StackPresentActivate] Stack / 2) (rounded down)" effect\n- On Hit, deal +(([Breath] Potency on self + [Breath] Count on self) x 2)% damage on Critical Hit (max 120%; on Clash Lose, apply only one-third of the effect's full value)
   PL: gdy aktywny jest [StackPresentActivate], zyskuje następujące efekty:\n<mark=#000000AA>- <color=#e5e5e5><s></color>przy trafieniu krytycznym nie traci Liczników [Breath]; na początku tury zyskuje (2 + liczba Grzeszników) [Breath] i zwiększa Licznik [Breath]<color=#ff0000></s></color></mark>\n- Umiejętność „Smite the Wicked" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu podnosi Próg Przełamania o (Stos [StackPresentActivate]/2) (zaokrąglone w dół)"\n- przy trafieniu krytycznym zadaje +((Moc [Breath] na sobie + Licznik [Breath] na sobie) x 2)% obrażeń (maks. 120%; w razie przegranej Starcia stosowana jest tylko 1/3 pełnej wartości efektu)

344. [AI · desc] [StackPresentActivate]면, 다음 효과가 적용됨\n- 크리티컬 발동 시 [Breath] 횟수가 감소하지 않으며, 턴 시작 시 (2 + 수감자 수)만큼 [Breath] 얻고 [Breath] 횟수 증가\n<mark=#000000AA>- <color=#e5e5e5><s></color>스킬 ‘파사’의 최종 위력 +2, 마지막 코인에 ‘적중 시 [StackPresentActivate]/2)만큼 흐트러짐 피해 (소수점 버림)’ 효과 추가<color=#ff0000></s></color></mark>\n- 적중 시 크리티컬 피해량 +(자신의 [Breath] 위력과 횟수 합 x 2)% (최대 120%, 합 패배 시 수치가 1/3으로 감소)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567022].desc
   EN: When [StackPresentActivate], gain the following effects:\n- Does not lose [Breath] Count On Crit; Turn Start: gain (2 + # of Sinners) [Breath] and [Breath] Count\n<mark=#000000AA>- <color=#e5e5e5><s></color>Skill "Smite the Wicked" gains Final Power +2 and its final Coin gains "On Hit, raise Stagger Threshold by ([StackPresentActivate] Stack / 2) (rounded down)" effect<color=#ff0000></s></color></mark>\n- On Hit, deal +(([Breath] Potency on self + [Breath] Count on self) x 2)% damage on Critical Hit (max 120%; on Clash Lose, apply only one-third of the effect's full value)
   PL: gdy aktywny jest [StackPresentActivate], zyskuje następujące efekty:\n- przy trafieniu krytycznym nie traci Liczników [Breath]; na początku tury zyskuje (2 + liczba Grzeszników) [Breath] i zwiększa Licznik [Breath]\n<mark=#000000AA>- <color=#e5e5e5><s></color>Umiejętność „Smite the Wicked" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu podnosi Próg Przełamania o (Stos [StackPresentActivate]/2) (zaokrąglone w dół)"<color=#ff0000></s></color></mark>\n- przy trafieniu krytycznym zadaje +((Moc [Breath] na sobie + Licznik [Breath] na sobie) x 2)% obrażeń (maks. 120%; w razie przegranej Starcia stosowana jest tylko 1/3 pełnej wartości efektu)

345. [AI · desc] [StackPresentActivate]면, 다음 효과가 적용됨\n- 크리티컬 발동 시 [Breath] 횟수가 감소하지 않으며, 턴 시작 시 (2 + 수감자 수)만큼 [Breath] 얻고 [Breath] 횟수 증가\n- 스킬 ‘파사’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackPresentActivate]/2)만큼 흐트러짐 피해 (소수점 버림)’ 효과 추가\n<mark=#000000AA>- <color=#e5e5e5><s></color>적중 시 크리티컬 피해량 +(자신의 [Breath] 위력과 횟수 합 x 2)% (최대 120%, 합 패배 시 수치가 1/3으로 감소)<color=#ff0000></s></color></mark>
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567023].desc
   EN: When [StackPresentActivate], gain the following effects:\n- Does not lose [Breath] Count On Crit; Turn Start: gain (2 + # of Sinners) [Breath] and [Breath] Count\n- Skill "Smite the Wicked" gains Final Power +2 and its final Coin gains "On Hit, raise Stagger Threshold by ([StackPresentActivate] Stack / 2) (rounded down)" effect\n<mark=#000000AA>- <color=#e5e5e5><s></color>On Hit, deal +(([Breath] Potency on self + [Breath] Count on self) x 2)% damage on Critical Hit (max 120%; on Clash Lose, apply only one-third of the effect's full value)<color=#ff0000></s></color></mark>
   PL: gdy aktywny jest [StackPresentActivate], zyskuje następujące efekty:\n- przy trafieniu krytycznym nie traci Liczników [Breath]; na początku tury zyskuje (2 + liczba Grzeszników) [Breath] i zwiększa Licznik [Breath]\n- Umiejętność „Smite the Wicked" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu podnosi Próg Przełamania o (Stos [StackPresentActivate]/2) (zaokrąglone w dół)"\n<mark=#000000AA>- <color=#e5e5e5><s></color>przy trafieniu krytycznym zadaje +((Moc [Breath] na sobie + Licznik [Breath] na sobie) x 2)% obrażeń (maks. 120%; w razie przegranej Starcia stosowana jest tylko 1/3 pełnej wartości efektu)<color=#ff0000></s></color></mark>

346. [AI · desc] [Agility]과 [Binding]에 영향 받지 않음.\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 흐트러짐 손상 피해량 -50%
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956804].desc
   EN: Unaffected by [Agility] and [Binding]\nTake -50% HP damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]; -50% to Stagger Threshold raised by [Vibration]
   PL: niezależna od [Agility] i [Binding]\notrzymuje -50% obrażeń HP od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]; [Vibration] podnosi Próg Przełamania o 50% mniej

347. [AI · desc] 턴 시작 시 본체의 최대 체력의 300%만큼 보호막을 얻음\n- 공격 스킬 장착 시 해당 패시브 효과 발동하지 않음\n턴 시작 시 흐트러짐 상태이면, 흐트러짐을 해제
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957001].desc
   EN: Turn Start: Gain Shield equal to 300% of the Core's max HP\n- This effect does not trigger when Attack Skills are equipped\nTurn Start: When Staggered, recover from Stagger
   PL: na początku tury zyskuje Tarczę równą 300% Maks. HP Core\n- ten efekt nie aktywuje się gdy wyposażone są Umiejętności ataku\nna początku tury, jeżeli jest Przełamana, dochodzi do siebie z Przełamania

348. [AI · desc] 이번 턴에 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함.\n이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 ‘자천멸오’ 스킬을 사용함.
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957003].desc
   EN: When this unit takes damage that brings its HP down to 0, this unit's HP does not drop below 1 for the turn; recover from Stagger due to damage\nFor the rest of the turn, this unit cannot be Staggered or killed due to damage; then, use "Impale the Self, Impurity[TabExplain] to Purge" at the very end of that turn
   PL: gdy ta jednostka otrzyma obrażenia sprowadzające jej HP do 0, w tej turze jej HP nie spada poniżej 1; dochodzi do siebie z Przełamania od obrażeń\nprzez resztę tury ta jednostka nie może zostać Przełamana ani zginąć od obrażeń, a na samym końcu tury używa Umiejętności „Impale the Self, Impurity[TabExplain] to Purge"

349. [AI · desc] 나생접::나비가 보유한 [StackPastActivate] 수치가 표시됨\n\n<color=#ff6000><mark=#ff000040><b><u>메인 타겟으로 피격</u></b></mark></color>받을 때마다\n- 나생접::나비의 [StackPastActivate] -1 (코인당 1회)\n- 자신을 타겟한 수감자의 정신력 10 회복 (수감자별 턴당 1회)\n\n이번 턴에 <color=#ff6000><mark=#ff000040><b><u>메인 타겟으로 피격받지 않았으면,</u></b></mark></color>\n전투 종료 시 나생접::나비의 [StackPastActivate] +5\n- 나생접::나비가 흐트러졌으면, 이 효과가 발동하지 않음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957201].desc
   EN: Displays current [StackPastActivate] Stack on Butterfly[TabExplain] of Entangled Lives::Imago\n\nEvery time this unit is <color=#ff6000><mark=#ff000040><b><u>hit as the main target</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago loses 1 [StackPastActivate] Stack (once per Coin)\n- The Sinner who attacked this unit heals 10 SP (once per turn per Sinner)\n\nIf this unit <color=#ff6000><mark=#ff000040><b><u>did not get hit as the main target this turn</u></b></mark></color>, Butterfly[TabExplain] of Entangled Lives::Imago gains 5 [StackPastActivate] Stack at Combat End\n- If Butterfly[TabExplain] of Entangled Lives::Imago is Staggered, this effect does not activate
   PL: wyświetla aktualny Stos [StackPastActivate] jednostki Butterfly[TabExplain] of Entangled Lives::Imago\n\nza każdym razem gdy ta jednostka zostanie <color=#ff6000><mark=#ff000040><b><u>trafiona jako główny cel</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago traci 1 Stos [StackPastActivate] (1 raz na monetę)\n- Grzesznik, który zaatakował tę jednostkę, przywraca 10 Poczytalności (1 raz na turę na Grzesznika)\n\njeżeli w tej turze ta jednostka <color=#ff6000><mark=#ff000040><b><u>nie została trafiona jako główny cel</u></b></mark></color>, na koniec walki Butterfly[TabExplain] of Entangled Lives::Imago zyskuje 5 Stosów [StackPastActivate]\n- jeżeli Butterfly[TabExplain] of Entangled Lives::Imago jest Przełamane, ten efekt nie aktywuje się

350. [AI · desc] 나생접::나비가 보유한 [StackPresentActivate] 수치가 표시됨\n\n<color=#ff6000><mark=#ff000040><b><u>메인 타겟으로 피격</u></b></mark></color>받을 때마다\n- 나생접::나비의 [StackPresentActivate] -1 (코인당 1회)\n- 자신을 타겟한 수감자의 정신력 10 회복 (수감자별 턴당 1회)\n\n<color=#ff6000><mark=#ff000040><b><u>이번 턴에 메인 타겟으로 피격받지 않았으면,</u></b></mark></color>\n전투 종료 시 나생접::나비의 [StackPresentActivate] +5\n- 나생접::나비가 흐트러졌으면, 이 효과가 발동하지 않음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957301].desc
   EN: Displays current [StackPresentActivate] Stack on Butterfly[TabExplain] of Entangled Lives::Imago\n\nEvery time this unit is <color=#ff6000><mark=#ff000040><b><u>hit as the main target</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago loses 1 [StackPresentActivate] Stack (once per Coin)\n- The Sinner who attacked this unit heals 10 SP (once per turn per Sinner)\n\nIf this unit <color=#ff6000><mark=#ff000040><b><u>did not get hit as the main target this turn</u></b></mark></color>, Butterfly[TabExplain] of Entangled Lives::Imago gains 5 [StackPresentActivate] Stack at Combat End\n- If Butterfly[TabExplain] of Entangled Lives::Imago is Staggered, this effect does not activate
   PL: wyświetla aktualny Stos [StackPresentActivate] jednostki Butterfly[TabExplain] of Entangled Lives::Imago\n\nza każdym razem gdy ta jednostka zostanie <color=#ff6000><mark=#ff000040><b><u>trafiona jako główny cel</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago traci 1 Stos [StackPresentActivate] (1 raz na monetę)\n- Grzesznik, który zaatakował tę jednostkę, przywraca 10 Poczytalności (1 raz na turę na Grzesznika)\n\njeżeli w tej turze ta jednostka <color=#ff6000><mark=#ff000040><b><u>nie została trafiona jako główny cel</u></b></mark></color>, na koniec walki Butterfly[TabExplain] of Entangled Lives::Imago zyskuje 5 Stosów [StackPresentActivate]\n- jeżeli Butterfly[TabExplain] of Entangled Lives::Imago jest Przełamane, ten efekt nie aktywuje się

351. [AI · desc] 나생접::나비가 보유한 [StackFutureActivate] 수치가 표시됨\n\n<color=#ff6000><mark=#ff000040><b><u>메인 타겟으로 피격</u></b></mark></color>받을 때마다\n- 나생접::나비의 [StackFutureActivate] -1 (코인당 1회)\n- 자신을 타겟한 수감자의 정신력 10 회복 (수감자별 턴당 1회)\n\n<color=#ff6000><mark=#ff000040><b><u>이번 턴에 메인 타겟으로 피격받지 않았으면,</u></b></mark></color>\n전투 종료 시 나생접::나비의 [StackFutureActivate] +5\n- 나생접::나비가 흐트러졌으면, 이 효과가 발동하지 않음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957401].desc
   EN: Displays current [StackFutureActivate] Stack on Butterfly[TabExplain] of Entangled Lives::Imago\n\nEvery time this unit is <color=#ff6000><mark=#ff000040><b><u>hit as the main target</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago loses 1 [StackFutureActivate] Stack (once per Coin)\n- The Sinner who attacked this unit heals 10 SP (once per turn per Sinner)\n\nIf this unit <color=#ff6000><mark=#ff000040><b><u>did not get hit as the main target this turn</u></b></mark></color>, Butterfly[TabExplain] of Entangled Lives::Imago gains 5 [StackFutureActivate] Stack at Combat End\n- If Butterfly[TabExplain] of Entangled Lives::Imago is Staggered, this effect does not activate
   PL: wyświetla aktualny Stos [StackFutureActivate] jednostki Butterfly[TabExplain] of Entangled Lives::Imago\n\nza każdym razem gdy ta jednostka zostanie <color=#ff6000><mark=#ff000040><b><u>trafiona jako główny cel</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago traci 1 Stos [StackFutureActivate] (1 raz na monetę)\n- Grzesznik, który zaatakował tę jednostkę, przywraca 10 Poczytalności (1 raz na turę na Grzesznika)\n\njeżeli w tej turze ta jednostka <color=#ff6000><mark=#ff000040><b><u>nie została trafiona jako główny cel</u></b></mark></color>, na koniec walki Butterfly[TabExplain] of Entangled Lives::Imago zyskuje 5 Stosów [StackFutureActivate]\n- jeżeli Butterfly[TabExplain] of Entangled Lives::Imago jest Przełamane, ten efekt nie aktywuje się

352. [AI · desc] 자신의 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n피격 시 [Protection] 1, [AttackUp] 1 얻음, 정신력 3 회복 (턴 당 1회)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000503].desc
   EN: Remove the first Stagger Threshold from this unit\nWhen hit, gain 1 [Protection], 1 [AttackUp], and heal 3 SP (once per turn)
   PL: Usuwa pierwszy Próg Przełamania tej jednostki\nPo otrzymaniu obrażeń zyskuje 1 [Protection] i 1 [AttackUp] oraz odzyskuje 3 SP (1 raz na turę)

353. [AI · name] 해결사 정신
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000503].name
   EN: Spirit of Fixers
   PL: Duch Fikserów

354. [AI · desc] 전투 중 아군이 흐트러짐 상태가 되면, 그 아군에게 '내 손 잡아' 사용 (턴당 2회)
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004104].desc
   EN: When an ally is Staggered during an Encounter, use "Grab My Hand" on the said ally (2 times per turn)
   PL: Gdy w walce któryś sojusznik zostanie Przełamany, używa na nim Umiejętności „Grab My Hand” (2 razy na turę)

355. [AI · desc] [Combustion] 피해로 흐트러지거나 체력이 1 미만으로 감소하지 않고, 외부 효과로 행동 불가능 상태가 되지 않음\n\n[Combustion]으로 받는 피해량 -50%
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000702].desc
   EN: Damage from [Combustion] cannot Stagger this unit and does not reduce this unit's HP below 1; this unit cannot be immobilized due to external effects\n\nTake -50% damage from [Combustion]
   PL: Obrażenia od [Combustion] nie Przełamują tej jednostki i nie obniżają jej HP poniżej 1; ta jednostka nie może zostać unieruchomiona przez efekty zewnętrzne\n\nOtrzymuje -50% obrażeń od [Combustion]

356. [AI · name] 초고열 글라디우스
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001202].name
   EN: White-hot Gladius
   PL: Rozżarzony gladius

357. [AI · name] 피눈물
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001203].name
   EN: Bloody Tears
   PL: Krwawe łzy

358. [AI · name] 피의 장막
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001204].name
   EN: Blood Barrier
   PL: Krwawa zasłona

359. [AI · name] 신(心) - 붉은시선
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001205].name ; dataList[id=40001401].name
   EN: Shin (心) - The Red Gaze
   PL: Shin - Szkarłatne Spojrzenie

360. [AI · desc] 최대 체력이 1000 이상인 적 사망 시 [SignAwakenSinclair], [LimitedAwakenSinclair] 얻음 (전투당 1회)\n- 이후 오만, 분노, 질투 속성 스킬 사용 시 [SuperCoin]으로 변경됨
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001308].desc
   EN: Gain [SignAwakenSinclair] and [LimitedAwakenSinclair] when an enemy with 1,000+ max HP is killed (once per Encounter)\n- Afterward, convert all Coins into [SuperCoin]s when this unit uses Pride, Wrath, Envy Skills
   PL: Zabijając wroga z Maks. HP 1000+, zyskuje [SignAwakenSinclair] i [LimitedAwakenSinclair] (1 raz na walkę)\n- potem, używając Umiejętności o Afiniczności Pychy, Gniewu lub Zazdrości, zamienia wszystkie Monety na [SuperCoin]

361. [AI · desc] 스킬 종료 시 [Breath] 3당, [WindBlade] 1 얻음 (최대 5, 턴당 2회)\n\n기본 공격 스킬 종료 시 [WindBlade]이 15 이상이면, 적에게 ‘상전 청린화’ 발동 (턴당 1회)\n\n수비 스킬 합 패배 시 [Agility]이 3 이상이면, 수비 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않으며, 피격후 적에게 ‘골단’ 발동 (턴당 2회, 강제 흐트러짐 제외)
   źródło: Passives_Assist-exme.json :: dataList[id=40003802].desc
   EN: Skill End: Gain 1 [WindBlade] for every 3 [Breath] (max 5, 2 times per turn)\n\nOn Base Attack Skill End: At 15+ [WindBlade], activate "Even the Balance - Lucent Rippling Flame" on the enemy (once per turn)\n\nOn Defense Skill Clash Lose, if this unit has 3+ [Agility], this unit cannot be Staggered from taking damage until Defense Skill End, and activate "To Claim Their Bones" against the enemy after being hit (2 times per turn, excluding forced Staggers)
   PL: Koniec Umiejętności: zyskuje 1 [WindBlade] za każde 3 [Breath] (maks. 5, 2 razy na turę)\n\nKoniec Umiejętności ataku bazowego: przy 15+ [WindBlade] uruchamia na wrogu „Even the Balance - Lucent Rippling Flame” (1 raz na turę)\n\nPo przegranej starciu Umiejętnością obrony, przy 3+ [Agility], do końca tej Umiejętności nie może zostać Przełamana przez obrażenia, a po trafieniu uruchamia na wrogu „To Claim Their Bones” (2 razy na turę, poza wymuszonym Przełamaniem)

362. [AI · desc] 자신의 [Breath] 횟수가 1이면, [Breath] 횟수가 감소하지 않는 대신 자신의 체력 10 감소 (이 효과로 흐트러지지 않고, 체력이 1 미만이 되지 않음)\n\n기본 스킬의 크리티컬 피해량이 (자신의 잃은 체력 비율 / 2)만큼 증가함 (최대 50%)
   źródło: Passives_Assist-exme.json :: dataList[id=40004002].desc
   EN: At 1 [Breath] Count, lose 10 HP instead of losing [Breath] Count (this effect cannot Stagger this unit and does not drop this unit's HP below 1)\n\nDeal +(missing HP percentage on self / 2) damage on Critical Hit using Base Skills (max 50%)
   PL: Przy 1 Licznika [Breath] zamiast tracić Licznik [Breath] traci 10 HP (ten efekt nie Przełamuje tej jednostki, a jej HP nie spada poniżej 1)\n\nObrażenia krytyczne Umiejętności bazowych tej jednostki rosną o (procent utraconego HP / 2) (maks. 50%)

363. [AI · name] 육참골단
   źródło: Passives_Assist-exme.json :: dataList[id=40004005].name
   EN: Yield My Flesh to Claim Their Bones
   PL: Poświęcić ciało, by zmiażdżyć kości

364. [AI · desc] 등장 시 모든 수감자에게 [ResultEnhancement] 1 부여\n흐트러짐 상태가 되지 않음
   źródło: Passives_Assist-walpu6.json :: dataList[id=40000301].desc
   EN: Upon entry, apply 1 [ResultEnhancement] to all Sinners\nCannot be Staggered
   PL: Przy wejściu nakłada 1 [ResultEnhancement] na wszystkich Grzeszników\nNie może zostać Przełamana

365. [AI · desc] 관통 내성 또는 질투 내성이 1.5 이상인 대상에게 부여하는 [NiddlePin] 수치 +1
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106301].desc
   EN: Inflict +1 more [NiddlePin] Stack against targets that have 1.5+ Pierce Resist. or Envy Resist.
   PL: nakłada o 1 więcej Stosów [NiddlePin] na cele mające 1.5+ Odporności na Kłucie lub Zazdrość

366. [AI · name] 의리 사슬
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809902].name ; dataList[id=9009604].name
   EN: Chains of Loyalty
   PL: Łańcuch lojalności

367. [AI · name] 머리 털기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809904].name
   EN: Brush it Off
   PL: Otrząsnąć się

368. [AI · name] 원한 문신
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009601].name
   EN: Vengeance Tattoo
   PL: Tatuaż urazy

369. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 정신력 12 회복. 다음 턴에 방어 레벨 감소 2 얻음. (최대 1회)
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012601].desc
   EN: Turn End: if Staggered, heal 12 SP. Gain 2 Defense Level Down next turn. (one time max)
   PL: Koniec tury: jeżeli przechodzi w Przełamanie, przywraca 12 SP. Zyskuje 2 Spadek Poziomu Obrony (maks. 1).

370. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태에서 벗어나고 정신력 20 회복. 다음 턴에 공격 레벨 증가 1 얻음. (최대 1)
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101401].desc
   EN: Turn End: if Staggered, recover from the Staggered state and heal 20 SP. Gain 1 Offense Level Up next turn. (1 max)
   PL: Koniec tury: jeżeli przechodzi w Przełamanie, dochodzi do siebie i przywraca 20 SP. Zyskuje 1 Wzrost Poziomu Ataku w następnej turze (maks. 1).

371. [AI · desc] 첫 흐트러짐 해제 이후 합 승리 시 공격 스킬 적중시 피해량의 10%만큼 추가 분노 피해를 입힘.
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817002].desc
   EN: After the first recovery from Stagger, and after Clash Win, deal 10% of the damage dealt On Hit as Wrath bonus damage.
   PL: po pierwszym dojściu do siebie z Przełamania, po wygranej w Starciu zadaje przy trafieniu dodatkowe obrażenia Gniewu równe 10% zadanych obrażeń.

372. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태에서 벗어나고 정신력 20 회복. 다음 턴에 공격 레벨 증가 1 얻음. (최대 1)
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013601].desc
   EN: Turn End: if Staggered, recover from the Staggered state and heal 20 SP. Gain 1 Offense Level Up next turn. (one time max)
   PL: Koniec tury: jeżeli przechodzi w Przełamanie, dochodzi do siebie i przywraca 20 SP. Zyskuje 1 Wzrost Poziomu Ataku w następnej turze. (maks. 1)

373. [AI · desc] 흐트러짐 상태가 되었을 때, 마지막으로 공격한 대상의 [Burst] 위력과 [Burst] 횟수가 절반으로 감소함
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019501].desc
   EN: When this unit is Staggered, halve the [Burst] Potency and [Burst] Count on the target this unit hit last
   PL: gdy ta jednostka przechodzi w Przełamanie, Siła [Burst] i Licznik [Burst] ostatnio przez nią trafionego celu maleją o połowę

374. [AI · desc] 자신의 체력이 70% 이상일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면 다음 턴에 [Reduction] 1 얻음\n자신의 체력이 70% 미만일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면, 다음 턴동안 부여하는 [Laceration], [Laceration] 횟수 +1
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019803].desc
   EN: At 70%+ HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, gain 1 [Reduction] next turn\nAt less than 70% HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, inflict +1 more [Laceration] and [Laceration] Count next turn
   PL: przy 70%+ HP: na koniec tury, jeżeli nie trafiła Hong Lu Umiejętnością, zyskuje 1 [Reduction] w następnej turze\nponiżej 70% HP: na koniec tury, jeżeli nie trafiła Hong Lu Umiejętnością, nakłada w następnej turze o 1 więcej Siły [Laceration] i Licznika [Laceration]

375. [AI · desc] 자신의 체력이 70% 이상일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면 다음 턴에 [Reduction] 1 얻음\n자신의 체력이 70% 미만일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면, 다음 턴에 [Enhancement] 1 얻음\n- 다음 턴동안 부여하는 [Laceration], [Laceration] 횟수 +1
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020002].desc
   EN: At 70%+ HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, gain 1 [Reduction] next turn\nAt less than 70% HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, gain 1 [Enhancement] next turn\n- inflict +1 more [Laceration] and [Laceration] Count next turn
   PL: przy 70%+ HP: na koniec tury, jeżeli nie trafiła Hong Lu Umiejętnością, zyskuje 1 [Reduction] w następnej turze\nponiżej 70% HP: na koniec tury, jeżeli nie trafiła Hong Lu Umiejętnością, zyskuje 1 [Enhancement] w następnej turze\n- nakłada w następnej turze o 1 więcej Siły [Laceration] i Licznika [Laceration]

376. [AI · desc] 합 패배 시, 정신력 5 감소\n흐트러짐 시, 다음 턴에 [Vulnerable] 2를 얻음 (턴 당 1회)
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020302].desc
   EN: Lose 5 SP on Clash Lose\nWhen Staggered, gain 2 [Vulnerable] next turn (once per turn)
   PL: po przegranej w Starciu traci 5 SP\nw Przełamaniu zyskuje 2 [Vulnerable] w następnej turze (1 raz na turę)

377. [AI · desc] 자신의 체력이 50% 남았을 때, 흐트러짐 상태를 해제하고 이번 턴을 종료함.\n다음 턴에 속도가 10으로 고정됨
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102103].desc
   EN: At 50% HP, recover from Stagger and end this turn.\nFix this unit's Speed to 10 next turn
   PL: przy 50% HP dochodzi do siebie z Przełamania i kończy tę turę.\nSzybkość w następnej turze jest ustalona na 10

378. [AI · desc] 자신의 체력이 70% 이상일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면, 다음 턴에 [AttackDown] 3 얻음\n자신의 체력이 70% 미만일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면, 다음 턴에 [AttackUp] 6 얻음
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102104].desc
   EN: At 70%+ HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, gain 3 [AttackDown] next turn\nAt less than 70% HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, gain 6 [AttackUp] next turn
   PL: przy 70%+ HP: na koniec tury, jeżeli nie trafiła Hong Lu Umiejętnością, zyskuje 3 [AttackDown] w następnej turze\nponiżej 70% HP: na koniec tury, jeżeli nie trafiła Hong Lu Umiejętnością, zyskuje 6 [AttackUp] w następnej turze

379. [AI · desc] 흐트러짐 상태가 되었을 때, 마지막으로 공격한 대상의 [Burst] 위력과 [Burst] 횟수가 전부 감소
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102201].desc
   EN: When this unit is Staggered, eliminate the [Burst] Potency and [Burst] Count on the target this unit hit last
   PL: gdy ta jednostka przechodzi w Przełamanie, eliminuje Siłę [Burst] i Licznik [Burst] ostatnio przez nią trafionego celu

380. [AI · desc] 턴 시작 시, (이번 전투 동안 적에게 스킬 공격으로 피해를 받은 횟수/2)만큼 [DefenseUp] 얻음 (최대 10)\n\n처음으로 흐트러진 이후에는 이 효과가 사라지고, 다음 턴 부터 턴 시작 시 [DefenseDown] 10 얻음
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020501].desc
   EN: Turn Start: gain [DefenseUp] equal to (number of times this unit was hit by the enemies' Skill Attacks / 2) (max 10)\n\nLose this effect when Staggered for the first time; then, at the next Turn Start, gain 10 [DefenseDown]
   PL: na Początku tury zyskuje [DefenseUp] równy (liczba trafień otrzymanych od Umiejętności ataku wrogów w tej walce / 2) (maks. 10)\n\npo pierwszym przejściu w Przełamanie efekt ten znika, a na Początku tury od następnej tury zyskuje 10 [DefenseDown]

381. [AI · desc] 체력이 최대 상태가 아니면 턴 시작 시, 잃은 체력의 80%만큼 자신의 체력을 회복\n- 회복할 때마다 이 패시브의 효과가 절반으로 감소 (최소 10%까지 감소, 체력을 1 이상 회복하는 경우에만 적용됨)\n- 흐트러짐 상태에서는 이 효과가 발동하지 않음\n\n처음으로 흐트러진 이후 또는 회복 효과가 최소가 되면 매 턴 시작 시 [Vulnerable] 3 얻음
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020601].desc
   EN: Turn Start: if this unit isn't at max HP, heal 80% of the missing HP\n- With every healing, halve the healing effect of this Passive by half (halves down to 10% minimum; applies only when this unit heals more than 1 HP)\n- Does not activate when Staggered\n\nAfter this unit is Staggered for the first time, or when the healing effect is reduced to its minimum, gain 3 [Vulnerable] at every Turn Start
   PL: na Początku tury, jeżeli HP nie jest pełne, przywraca HP równe 80% brakującego HP\n- przy każdym przywróceniu efekt tego Pasywu maleje o połowę (spada do minimum 10%; dotyczy tylko przywrócenia co najmniej 1 HP)\n- nie uruchamia się w Przełamaniu\n\npo pierwszym przejściu w Przełamanie albo po spadnięciu efektu przywracania do minimum zyskuje 3 [Vulnerable] na każdym Początku tury

382. [AI · desc] 이번 전투에서 체력이 0이 되는 피해를 받았을 때, 다음 턴까지 체력이 1로 유지되고 피해량 +50% (전투당 1회)\n\n흐트러짐 상태에서는 이 효과가 발동하지 않음
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020701].desc
   EN: When this unit takes damage that brings its HP down to 0, and maintain this unit's HP at 1 until the next turn; deal +50% damage (once per Encounter)\n\nDoes not activate when Staggered
   PL: gdy w tej walce ta jednostka otrzymuje obrażenia sprowadzające HP do 0, jej HP pozostaje równe 1 do następnej tury; zadaje +50% obrażeń (1 raz na walkę)\n\nnie uruchamia się w Przełamaniu

383. [AI · desc] 턴 시작 시 자신의 체력이 50% 이하면, 무작위 사특한 주살승을 1명 희생하여 (자신의 최대 체력 10% + 희생한 대상의 최대 체력 50%)만큼 체력을 회복, 25만큼 정신력을 회복, 흐트러짐 상태에서 해제됨 (턴당 1회)
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020902].desc
   EN: Turn Start: at 50% or less HP, sacrifice a random Wicked Deathrite Monk to heal (10% of this unit's HP + 50% of the sacrificed unit's HP) HP, heal 25 SP, and recover from Stagger (once per turn)
   PL: na Początku tury, przy HP równym 50% lub mniej, poświęca losowego Wicked Deathrite Monk, by przywrócić HP równe (10% Maks. HP tej jednostki + 50% Maks. HP poświęconej jednostki), przywraca 25 SP i dochodzi do siebie z Przełamania (1 raz na turę)

384. [AI · desc] 흐트러진 적에게 피해량 +10%\n전 턴에 적을 흐트러뜨렸다면, 다음 턴에 합 승리 후 스킬 적중시 [Vibration] 2 부여 (턴 당 2회)
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021702].desc
   EN: Deal +10% damage against Staggered enemies\nIf an enemy was Staggered in the last turn: for the next turn, inflict 2 [Vibration] On Hit with a Skill after Clash Win (2 times per turn)
   PL: zadaje +10% obrażeń Przełamanym wrogom\njeżeli w poprzedniej turze któryś wróg przeszedł w Przełamanie: w następnej turze nakłada 2 [Vibration] przy trafieniu Umiejętnością po wygranej w Starciu (2 razy na turę)

385. [AI · desc] 흐트러졌을 경우 다음 턴에 흐트러짐을 해제하고 [Binding] 2 얻음\n이후 매 턴 시작 시 [Vulnerable] 2 , [Enhancement] 1 얻음
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103801].desc
   EN: When Staggered, recover from Stagger next turn and gain 2 [Binding]\nEvery subsequent Turn Start: gain 2 [Vulnerable] and 1 [Enhancement]
   PL: przy Przełamaniu dochodzi do siebie z Przełamania w następnej turze i zyskuje 2 [Binding]\nnastępnie na każdym Początku tury zyskuje 2 [Vulnerable] i 1 [Enhancement]

386. [AI · desc] 흐트러짐이 풀릴 때, [Enhancement] 1 얻음
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102601].desc
   EN: When recovering from Stagger, gain 1 [Enhancement]
   PL: gdy dochodzi do siebie z Przełamania, zyskuje 1 [Enhancement]

387. [AI · desc] 턴 시작 시, 흐트러짐 상태면 흐트러짐 해제하고 [StudySignSinclair] 획득(전투 당 1회)\n- 이후 모든 스킬 사용 시, 파괴 불가 코인으로 변경됨
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102603].desc
   EN: Turn Start: if this unit is Staggered, recover from Stagger; then, gain [StudySignSinclair] (once per Encounter)\n- Every Skill used after this activates becomes Unbreakable Coins
   PL: na Początku tury, jeżeli jednostka jest w Przełamaniu, dochodzi do siebie z Przełamania, a następnie zyskuje [StudySignSinclair] (1 raz na walkę)\n- każda Umiejętność użyta po uruchomieniu tego efektu ma Niezniszczalne Monety

388. [AI · desc] 자신의 [Breath] 횟수가 1이면, [Breath] 횟수가 감소하지 않는 대신 자신의 체력 10 감소 (이 효과로 흐트러지지 않고, 체력이 1 미만이 되지 않음)\n\n기본 스킬의 크리티컬 피해량이 (자신의 잃은 체력 비율 / 2)만큼 증가함 (최대 50%)
   źródło: Passives_Enemy-exme.json :: dataList[id=9105701].desc
   EN: At 1 [Breath] Count, lose 10 HP instead of losing [Breath] Count (this effect cannot Stagger this unit and does not drop this unit's HP below 1)\n\nDeal +(missing HP percentage on self / 2) damage on Critical Hit using Base Skills (max 50%)
   PL: przy 1 Liczniku [Breath] zamiast tracić Licznik [Breath] traci 10 HP (ten efekt nie Przełamie jednostki i nie obniży jej HP poniżej 1)\n\nUmiejętnościami bazowymi zadaje +((procent brakującego HP jednostki) / 2) obrażeń przy trafieniu krytycznym (maks. 50%)

389. [AI · name] 지끈거리는 기억
   źródło: Passives_Enemy-exme.json :: dataList[id=9105703].name
   EN: Headsplitting Memory
   PL: Rozsadzające głowę wspomnienie

390. [AI · flavor] “도상적으로 구축된 표상. 이 훈련을 통해 많은 걸 체험해볼 수 있을 거야. 특히 관리자, 당신은 유독 이 훈련에 잘 맞거든.”\n“시지프 탑이 건재했다면, 당신의 시스템은 어떤 모습이었을까?”
   źródło: Passives_Enemy-schema.json :: dataList[id=600201].flavor ; dataList[id=600405].flavor ; dataList[id=600508].flavor ; dataList[id=600605].flavor ; dataList[id=601305].flavor
   EN: "A series of representations, crafted in groupings of schema. There's a great deal you can experience through this training, so.. bon courage, Manager. You in particular, well... I must say this suits you especially well."\n\n"If Sisyphe Tower were still standing, I wonder what form your iteration of the system would've taken?"
   PL: „Ciąg reprezentacji, zbudowany w grupowaniu schematów. Przez ten trening można doświadczyć bardzo wiele, więc... powodzenia, Kierowniku. Zwłaszcza Tobie, cóż... powiem, że pasuje to do Ciebie szczególnie dobrze.”\n\n„Gdyby Wieża Syzyfa wciąż stała, zastanawiam się, jaką formę przyjęłaby Twoja wersja systemu?”

391. [AI · desc] 이번 전투에서 흑운회 부조장 쥰에게 다음 효과 적용\n- 최대 체력 +75%, 흐트러짐 선 하나 제거 (30%)\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>\n- 자신의 체력이 처음으로 50% 이하가 되었을 때 턴이 즉시 종료되고,\n자신을 제외한 자신 진영 흑운회 소속이 다섯 미만이면 결연한 흑운회 조직원, 긴장한 흑운회 조직원을 합하여 다섯 명까지 불러옴 (새롭게 등장한 적들은 정신력이 30인 상태로 등장)
   źródło: Passives_Enemy-schema.json :: dataList[id=600405].desc
   EN: In this Encounter, apply the following effects on Kurokumo Clan Captain Jun:\n- Max HP +75%, Remove one Stagger Threshold (30%)\n- <color=#ff6000><mark=#ff000040><b><u>Take +50% damage from Slash Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>\n- If this unit's HP has dropped to 50% or below for the first time, the turn ends immediately;\nIf this unit has fewer than 5 "Kurokumo Clan" allies on the field (excluding this unit), summon up to 5 allies (combining <noparse>Determined</noparse> Kurokumo Henchmen and Tense Kurokumo Henchmen; newly-summoned units enter the field with 30 SP)
   PL: w tej walce stosuje następujące efekty na Kurokumo Clan Captain Jun:\n- Maks. HP +75%, usunięcie jednego Progu Przełamania (30%)\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +50% obrażeń od Umiejętności Cięcia (w przypadku Umiejętności E.G.O, zamiast tego +100% obrażeń)</u></b></mark></color>\n- gdy HP jednostki po raz pierwszy spadnie do 50% lub mniej, tura natychmiast się kończy;\njeżeli na polu jest mniej niż 5 sojuszników „Kurokumo Clan” (poza tą jednostką), przywołuje do 5 sojuszników (łącznie <noparse>Determined</noparse> Kurokumo Henchmen i Tense Kurokumo Henchmen; nowo przywołane jednostki wchodzą na pole z 30 Poczytalności)

392. [AI · desc] 이번 전투에서 리카르도에게 다음 효과 적용\n- 최대 체력 +25%, 흐트러짐 선 하나 제거(25%)\n- <color=#ff6000><mark=#ff000040><b><u>타격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>\n- 정신력이 0 미만으로 내려가지 않음\n- 자신과 동일한 진영의 중지 소속이 사망할 때마다 리카르도의 속도 최솟값, 최댓값 +1 (각각 최대 3)\n- ‘다들 집합’ 사용 시, 아군 2명을 추가로 소환
   źródło: Passives_Enemy-schema.json :: dataList[id=600508].desc
   EN: In this Encounter, apply the following effects on Ricardo:\n- Max HP +25%, Remove one Stagger Threshold (25%)\n- <color=#ff6000><mark=#ff000040><b><u>Take +50% damage from Blunt Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>\n- SP does not drop below 0\n- Min & Max Speed +1 every time this unit's ally from "The Middle" is killed (max 3 each)\n- Upon using the "Assemble" Skill, summon 2 more allies
   PL: w tej walce stosuje następujące efekty na Ricardo:\n- Maks. HP +25%, usunięcie jednego Progu Przełamania (25%)\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +50% obrażeń od Umiejętności Uderzenia (w przypadku Umiejętności E.G.O, zamiast tego +100% obrażeń)</u></b></mark></color>\n- Poczytalność nie spada poniżej 0\n- Minimalna i Maksymalna Szybkość +1 za każdym razem, gdy ginie sojusznik tej jednostki ze „The Middle” (każda maks. 3)\n- po użyciu Umiejętności „Assemble”, przywołuje 2 dodatkowych sojuszników

393. [AI · desc] 전봇대가 흐트러짐 상태거나 부위 파괴되었으면, [DogThunder]가 0이 되고 이번 턴에 골목파수견의 공격 스킬이 전부 취소됨
   źródło: Passives_Enemy-schema.json :: dataList[id=601104].desc
   EN: When Telepole is Staggered or Broken, lose all [DogThunder];\nAll Attack Skills of the Alleyway Watchdog will then be canceled for the turn
   PL: gdy Telepole zostaje Przełamany lub zniszczony, [DogThunder] spada do 0;\nwszystkie Umiejętności ataku Alleyway Watchdog zostają w tej turze anulowane

394. [AI · desc] 이번 전투에서 흑운회 부조장 쥰에게 다음 효과 적용\n- 최대 체력 +75%, 흐트러짐 선 하나 제거 (30%)\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>
   źródło: Passives_Enemy-schema.json :: dataList[id=601305].desc
   EN: In this Encounter, apply the following effects on Kurokumo Clan Captain Jun:\n- Max HP +75%, remove one Stagger Threshold (30%)\n- <color=#ff6000><mark=#ff000040><b><u>Take +50% damage from Slash Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>
   PL: w tej walce stosuje następujące efekty na Kurokumo Clan Captain Jun:\n- Maks. HP +75%, usunięcie jednego Progu Przełamania (30%)\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +50% obrażeń od Umiejętności Cięcia (w przypadku Umiejętności E.G.O, zamiast tego +100% obrażeń)</u></b></mark></color>

395. [AI · desc] 턴 시작 시 흐트러짐 상태라면, [TimeRentalTwo] 횟수 3 얻음.
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014201].desc
   EN: Turn Start: If this unit is staggered, gain +3 [TimeRentalTwo] Count.
   PL: na początku tury, jeżeli ta jednostka jest Przełamana, zyskuje +3 Licznika [TimeRentalTwo].

396. [AI · desc] 턴 종료 시 체력이 16% ~ 20%사이로 남았을 때, 전체 체력의 60%만큼 즉시 회복. 흐트러짐 상태 해제. (최대 1회)
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014202].desc
   EN: At the end of the turn, if the HP is between 16% and 20%, instantly heal up to 60% of Max HP, and recover from stagger. (One time max)
   PL: na koniec tury, jeżeli HP wynosi od 16% do 20%, natychmiast przywraca 60% Maks. HP i dochodzi do siebie z Przełamania. (maks. 1 raz)

397. [AI · desc] 턴 종료 시 체력이 10% ~ 20%사이로 남았을 때, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제. (최대 1회)
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014301].desc
   EN: At the end of the turn, if the HP is between 10% and 20%, instantly heal up to 80% of Max HP, and recover from stagger. (One time max)
   PL: na koniec tury, jeżeli HP wynosi od 10% do 20%, natychmiast przywraca 80% Maks. HP i dochodzi do siebie z Przełamania. (maks. 1 raz)

398. [AI · desc] 자신의 공격 혹은 [VibrationExplosion]로 대상이 흐트러짐 상태가 된다면, 모든 아군의 정신력 10 회복
   źródło: Passives_Enemy-tkt.json :: dataList[id=9101701].desc
   EN: If the target is Staggered by this unit's Attack or [VibrationExplosion], all allies heal 10 SP
   PL: jeżeli cel staje się Przełamany od ataku tej jednostki lub [VibrationExplosion], wszyscy sojusznicy przywracają 10 Poczytalności

399. [AI · desc] 흐트러짐 상태가 되면, 자신의 [Smoke] 전부 소모
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017805].desc
   EN: When Staggered, lose all [Smoke] on self
   PL: po wpadnięciu w Przełamanie traci wszystkie [Smoke] na sobie

400. [AI · desc] 자신이 받는 진동 폭발에 의한 흐트러짐 손상 +50%
   źródło: Passives_Enemy.json :: dataList[id=9004603].desc
   EN: This unit's stagger threshold rises by 50% more when affected by Tremor Burst
   PL: Próg Przełamania tej jednostki rośnie o 50% bardziej, gdy jest objęta efektem Tremor Burst

401. [AI · desc] 흐트러짐 상태가 된다면, 이후로 부여하는 파열, 파열 횟수 1 감소
   źródło: Passives_Enemy.json :: dataList[id=9004901].desc
   EN: After being staggered, inflict 1 less Rupture and Rupture Count
   PL: po przejściu w stan Przełamania, nakłada o 1 mniej Rozdarcia i Liczników Rozdarcia

402. [AI · desc] 흐트러짐 상태가 된다면, 이후로 부여하는 진동, 진동 횟수 1 감소
   źródło: Passives_Enemy.json :: dataList[id=9005001].desc
   EN: After being staggered, inflict 1 less Tremor and Tremor Count
   PL: po przejściu w stan Przełamania, nakłada o 1 mniej Wstrząsu i Liczników Wstrząsu

403. [AI · desc] 턴 종료 시 체력이 12% ~ 24%사이로 남았을 때, 전체 체력의 65%만큼 즉시 회복. 흐트러짐 상태 해제. (최대 1회)
   źródło: Passives_Enemy.json :: dataList[id=9007001].desc
   EN: At the end of the turn, if the HP is between 12% and 24%, instantly heal up to 65% of Max HP, and recover from stagger. (One-time only)
   PL: na koniec tury, jeżeli HP wynosi między 12% a 24%, natychmiast przywraca do 65% Maks. HP i dochodzi do siebie z Przełamania. (tylko 1 raz)

404. [AI · desc] 자신의 공격으로 흐트러짐 상태를 만들었다면, 다음 턴에 피해량 증가 3 얻음
   źródło: Passives_Enemy.json :: dataList[id=9100701].desc
   EN: When staggering a unit with an attack, gain 3 Damage Up next turn.
   PL: gdy przełamie jednostkę atakiem, zyskuje 3 Wzrost Obrażeń w następnej turze.

405. [AI · desc] 흐트러짐 상태가 된다면, 이후로 부여하는 파열, 파열 횟수 3 감소
   źródło: Passives_Enemy.json :: dataList[id=9100702].desc
   EN: After being staggered, inflict 3 less Rupture and Rupture Count
   PL: po przejściu w stan Przełamania, nakłada o 3 mniej Rozdarcia i Liczników Rozdarcia

406. [AI · desc] 흐트러짐 상태가 된다면, 이후로 부여하는 진동, 진동 횟수 3 감소
   źródło: Passives_Enemy.json :: dataList[id=9100703].desc
   EN: After being staggered, inflict 3 less Tremor and Tremor Count
   PL: po przejściu w stan Przełamania, nakłada o 3 mniej Wstrząsu i Liczników Wstrząsu

407. [AI · desc] 얽혀온 저주 부적이 10이라면, 10만큼 흐트러짐 손상. 전부 소멸.
   źródło: Passives_Enemy.json :: dataList[id=9100902].desc
   EN: At 10 Entangled Curse Talismans, raise stagger threshold by 10, then remove the status.
   PL: przy 10 Splątanych Talizmanach Przekleństwa, podnosi Próg Przełamania o 10, a następnie usuwa ten status.

408. [AI · desc] 전투 시작 시 공격 위력 증가를 (우울 공명 수/3)만큼 얻음\n턴 종료 시 이번 턴에 피해를 주지 못한 경우 정신력 -15
   źródło: Passives_check4.json :: dataList[id=1080211].desc
   EN: At the start of the combat phase, gain (Gloom Reson. / 3) Attack Power Up.\nIf this unit fails to deal damage this turn, lose 15 SP at the end of the turn.
   PL: na początku fazy walki zyskuje Wzrost Mocy Ataku w liczbie równej (Rezonans Przygnębienia / 3)\njeżeli jednostka nie zada obrażeń w tej turze, traci 15 Poczytalności na koniec tury.
