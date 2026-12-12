# Zwrotka AI K04 — usunięcie przecieków etykiet pakietu z tekstów AI

Korekta: z tekstów AI usunięto przecieki etykiet elementów pakietu (`— nazwa] `, `— opis] `, `(ulepszenie N) — moneta N, efekt N — opis] `), które trafiały do gry. Pozostała treść bez zmian. Wygenerowano `tools/korekta_ai.py artefakty`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Passives` · elementów: 84

1. [AI · desc] 턴 시작시마다 현재 턴 수만큼 [AttackUp] 얻음
   źródło: Passives-BossRaid.json :: dataList[id=500101].desc
   EN: Turn Start: Gain [AttackUp] equal to current turn count
   PL: Na początku tury zyskuje [AttackUp] równy numerowi bieżącej tury

2. [AI · desc] 턴 시작시, 모든 적에게 [RicardoBookRaid] 1 부여\n\n피격시 공격자에게 [RicardoBookRaid] 2 부여\n공격 적중시 대상의 [RicardoBookRaid] 1 감소\n\n이번 전투 동안 자신이 감소시킨 [RicardoBookRaid]만큼 [RicardoTattooRaid] 얻음
   źródło: Passives-BossRaid.json :: dataList[id=500102].desc
   EN: Turn Start: Inflict 1 [RicardoBookRaid] on all enemies\n\nWhen hit, inflict 2 [RicardoBookRaid] on the attacker\nOn Hit, reduce [RicardoBookRaid] on target by 1\n\nGain [RicardoTattooRaid] equal to the cumulative Stack of [RicardoBookRaid] reduced by this unit in this Encounter
   PL: Na początku tury nakłada 1 [RicardoBookRaid] na wszystkich wrogów\n\nPrzy otrzymaniu trafienia nakłada 2 [RicardoBookRaid] na atakującego\nPrzy trafieniu obniża [RicardoBookRaid] celu o 1\n\nW tej walce zyskuje [RicardoTattooRaid] równy liczbie [RicardoBookRaid] obniżonej przez tę jednostkę

3. [AI · desc] 스킬 사용시 대상의 <color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid]이 20 이상이면,</u></b></mark></color>\n해당 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n\n<color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid]이 최대인 대상을 리카르도가 스킬로 지정</u></b></mark></color>했으면, <color=#ff6000><mark=#ff000040><b><u>타겟 변경 불가</u></b></mark></color> 상태가 됨
   źródło: Passives-BossRaid.json :: dataList[id=500103].desc
   EN: On Use of a Skill, if target has <color=#ff6000><mark=#ff000040><b><u>20+ [RicardoBookRaid]</u></b></mark></color>, convert all Coins on that Skill to [SuperCoin]s\n\n<color=#ff6000><mark=#ff000040><b><u>If Ricardo's Skill targets a unit that has max [RicardoBookRaid] Stack, the said Skill gains the 'Cannot change target' attribute</u></b></mark></color>
   PL: Przy użyciu Umiejętności, jeżeli cel ma <color=#ff6000><mark=#ff000040><b><u>20+ stosów [RicardoBookRaid]</u></b></mark></color>,\nwszystkie monety tej Umiejętności stają się [SuperCoin]ami\n\nJeżeli Umiejętność Ricarda wskazuje jako cel jednostkę z <color=#ff6000><mark=#ff000040><b><u>maksymalną liczbą stosów [RicardoBookRaid]</u></b></mark></color>, umiejętność uzyskuje stan <color=#ff6000><mark=#ff000040><b><u>zablokowanej zmiany celu</u></b></mark></color>

4. [AI · desc] 전투 시작시 대상이 <color=#ff6000><mark=#ff000040><b><u>수비 스킬을 장착했으면,</u></b></mark></color>\n해당 대상에게 가하는 피해량 -30%
   źródło: Passives-BossRaid.json :: dataList[id=500104].desc
   EN: Combat Start: <color=#ff6000><mark=#ff000040><b><u>If target has equipped Defense Skills</u></b></mark></color>, deal -30% damage against those targets
   PL: Na początku walki, jeżeli cel <color=#ff6000><mark=#ff000040><b><u>wyposażył Umiejętności obrony</u></b></mark></color>,\nzadaje tym celom -30% obrażeń

5. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>체력이 60% 이하면, 페이즈 변경</u></b></mark></color>\n- 자신의 고유 효과 외 나머지 효과 전부 소멸
   źródło: Passives-BossRaid.json :: dataList[id=500105].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>At 60%- HP, enter a new phase</u></b></mark></color>\n- Remove all effects other than those exclusive to this unit
   PL: <color=#ff6000><mark=#ff000040><b><u>Przy 60% HP lub mniej, zmienia fazę</u></b></mark></color>\n- Wszystkie efekty inne niż własne unikalne efekty znikają

6. [AI · desc] 2페이즈 전용 패시브\n2페이즈 시작시 리카르도에게 [BurstAgility], [BurstZilu]를 부여함\n리카르도가 받는 탐식 피해 +50%
   źródło: Passives-BossRaid.json :: dataList[id=500106].desc
   EN: Phase 2 exclusive Passive\nAt the start of Phase 2, inflict [BurstAgility] and [BurstZilu] on Ricardo\nRicardo takes +50% Gluttony damage
   PL: Pasywka wyłącznie dla Fazy 2\nNa początku Fazy 2 nakłada [BurstAgility] i [BurstZilu] na Ricarda\nRicardo otrzymuje +50% obrażeń Łaknienia

7. [AI · desc] 턴 시작시 <color=#ff6000><mark=#ff000040><b><u>[RicardoBookRaid]이 30인 대상이 있으면,</u></b></mark></color>\n추가 스킬 슬롯을 생성하여 '즉결 처형이다!' 사용
   źródło: Passives-BossRaid.json :: dataList[id=500107].desc
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>If there is a unit that has 30 [RicardoBookRaid]</u></b></mark></color>, gain an additional Skill Slot and use "IMMEDIATE, COMPLETE, AND TOTAL EXTERMINATION!" Skill with it
   PL: Na początku tury, jeżeli istnieje cel z <color=#ff6000><mark=#ff000040><b><u>30 stosami [RicardoBookRaid]</u></b></mark></color>,\ntworzy dodatkowy slot Umiejętności i stosuje nim Umiejętność „Całkowita Zagłada!”

8. [AI · desc] 2턴부터 매 턴 시작 시 자신을 포함한 <color=#ff6000><mark=#ff000040><b><u>모든 아군의 정신력 10 회복</u></b></mark></color>\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -20%
   źródło: Passives-BossRaid.json :: dataList[id=500108].desc
   EN: Starting from turn 2, <color=#ff6000><mark=#ff000040><b><u>all allies, including this unit, heal 10 SP at Turn Start</u></b></mark></color>\nTake -20% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]
   PL: Od 2. tury <color=#ff6000><mark=#ff000040><b><u>wszyscy sojusznicy, włącznie z tą jednostką, odzyskują 10 Poczytalności na początku tury</u></b></mark></color>\nOtrzymuje -20% obrażeń z [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]

9. [AI · desc] 패닉 변경 불가 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 0으로 변경됨\n\n<color=#ff6000><mark=#ff000040><b><u>체력이 50% 이하면, 페이즈 변경</u></b></mark></color>\n-자신의 고유 효과 외 나머지 효과 전부 소멸
   źródło: Passives-BossRaid.json :: dataList[id=500109].desc
   EN: Gain the Fixed Panic attribute\nTurn End: If this unit is in Panic, reset SP to 0\n\n<color=#ff6000><mark=#ff000040><b><u>At 50%- HP, enter a new phase</u></b></mark></color>\n- Remove all effects other than those exclusive to this unit
   PL: Otrzymuje efekt uniemożliwiający zmianę Paniki,\nna koniec tury, jeżeli jest w Panice, Poczytalność spada do 0\n\n<color=#ff6000><mark=#ff000040><b><u>Przy 50% HP lub mniej, zmienia fazę</u></b></mark></color>\n-Wszystkie efekty inne niż własne unikalne efekty znikają

10. [AI · desc] 패닉 변경 불가 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 0으로 변경됨
   źródło: Passives-BossRaid.json :: dataList[id=500110].desc
   EN: Gain the Fixed Panic attribute\nTurn End: If this unit is in Panic, reset SP to 0
   PL: Otrzymuje efekt uniemożliwiający zmianę Paniki,\nna koniec tury, jeżeli jest w Panice, Poczytalność spada do 0

11. [AI · desc] 스테이지 시작시 [ChoiSwordsmanship] 5 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>3턴 마다 자신의 본국태세를 변경함</color></mark></b></u>\n\n턴 종료시 보호막을 보유한 상태면, 다음 턴에 [Breath] 5, [Breath] 횟수 2 얻음\n\n임경업이 아래 조건을 만족 시 ‘본국궁 - 살 날리기’가 포함된 패턴을 사용함\n- 2턴 연속으로 모든 합에서 졌을 시 (일방 공격은 체크하지 않음) \n- 흐트러진 다음 턴\n- 사기저하 및 패닉 시
   źródło: Passives-BossRaid.json :: dataList[id=501201].desc
   EN: Encounter Start: Gain 5 [ChoiSwordsmanship]\n\n<color=#ff6000><mark color=#ff000040><b><u>Assume a different Battleform of the Homeland every 3 turns</color></mark></b></u>\n\nTurn End: If this unit has Shield, gain 5 [Breath] and +2 [Breath] Count next turn\n\nWhen Im Gyeong-eop meets the following conditions, she uses a pattern that includes the "Bow of the Homeland - Arrowloose" Skill\n- When this unit lost all Clashes for 2 turns in a row (does not check for Unopposed Attacks)\n- In the turn after the turn in which this unit spent in Stagger\n- When in Low Morale or Panic
   PL: Na początku sceny zyskuje 5 [ChoiSwordsmanship]\n\n<color=#ff6000><mark color=#ff000040><b><u>Co 3 tury zmienia własną Postawę Ojczyzny</u></b></mark></color>\n\nNa koniec tury, jeżeli ma Tarczę, zyskuje 5 [Breath] i 2 Licznika [Breath] w następnej turze\n\nGdy Im Gyeong-eop spełnia poniższe warunki, stosuje wzorzec zawierający Umiejętność „Łuk Ojczyzny - Wypuszczenie Strzały”\n- Jeżeli przez 2 tury z rzędu przegrywa wszystkie starcia (ataki bez kontr nie są liczone)\n- W turze po Ogłuszeniu\n- Przy spadku morale i Panice

12. [AI · desc] [Laceration], [Burst], [Sinking]으로 받는 피해량 -30% (소수점 버림)\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n스테이지 첫 등장 시 [ChoiSwordsmanshipShield] 5 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>[ChoiSwordsmanshipShield]이 소멸되었으면 다음 턴 흐트러짐 상태가 됨\n위 효과로 흐트러진 턴 종료 시 페이즈 변경</color></mark></b></u>\n- 1페이즈 중에는 체력이 <color=#ff6000><mark color=#ff000040><b><u>70% 미만</color></mark></b></u>으로 감소하지 않음\n- 체력이 70% 미만이면, 턴을 <color=#ff6000><mark color=#ff000040><b><u>즉시 종료</color></mark></b></u>하고 페이즈 변경\n- 페이즈 변경된 턴 시작시, 정신력 45까지 회복
   źródło: Passives-BossRaid.json :: dataList[id=501202].desc
   EN: Take -30% damage from [Laceration], [Burst], and [Sinking] (rounded down)\n\nGain the effects of [PanicChangeLock]; If this unit is Panicked at Turn End, reset SP to 45\n\nUpon entering the Encounter for the first time, gain 5 [ChoiSwordsmanshipShield]\n\n<color=#ff6000><mark color=#ff000040><b><u>When [ChoiSwordsmanshipShield] expires, become Staggered next turn\nAt the end of the turn this unit was Staggered, enter a new phase</color></mark></b></u>\n- Phase 1: This unit's HP cannot drop <color=#ff6000><mark color=#ff000040><b><u>below 70%</color></mark></b></u>\n- At less than 70% HP, end the turn <color=#ff6000><mark color=#ff000040><b><u>immediately</color></mark></b></u> and enter a new phase\n- At the start of the turn the phase changed, heal up to 45 SP
   PL: Otrzymuje -30% obrażeń z [Laceration], [Burst] i [Sinking] (zaokrąglone w dół)\n\nOtrzymuje efekty [PanicChangeLock]; jeżeli na koniec tury jest w Panice, Poczytalność ustawia się na 45\n\nPrzy pierwszym wejściu na scenę zyskuje 5 [ChoiSwordsmanshipShield]\n\n<color=#ff6000><mark color=#ff000040><b><u>Jeżeli [ChoiSwordsmanshipShield] wygaśnie, w następnej turze zostaje Ogłuszona\nNa koniec tury Ogłuszenia tym efektem zmienia fazę</u></b></mark></color>\n- Podczas Fazy 1 HP nie spada poniżej <color=#ff6000><mark color=#ff000040><b><u>70%</u></b></mark></color>

13. [AI · desc] 합 승리시 [Breath] 횟수 2 증가 (턴당 2회)\n\n자신의 스킬이 적중한 대상의 [Laceration] 위력이 5 미만이면, 공격 종료시 대상에게 [Laceration] 1 부여, [Laceration] 횟수 2 증가 (스킬당 1회, 턴당 2회, 메인 타겟 우선 적용)
   źródło: Passives-BossRaid.json :: dataList[id=501203].desc
   EN: On Clash Win, gain +2 [Breath] Count (2 times per turn)\n\nIf the target this unit's Skill hit has less than 5 [Laceration] Potency, inflict 1 [Laceration] and +2 [Laceration] Count at Attack End (once per Skill, 2 times per turn, prioritize the main target)
   PL: Po wygranej w starciu zyskuje +2 Licznika [Breath] (2 razy na turę)\n\nJeżeli cel trafiony Umiejętnością ma mniej niż 5 Mocy [Laceration], na koniec ataku nakłada 1 [Laceration] i zwiększa Licznik [Laceration] o 2 (1 raz na Umiejętność, 2 razy na turę, najpierw główny cel)

14. [AI · desc] 합 패배 시 [RegretSCorp] 1 얻음 (턴당 1회)
   źródło: Passives-BossRaid.json :: dataList[id=501204].desc
   EN: On Clash Lose, gain 1 [RegretSCorp] (once per turn)
   PL: Po przegranej w starciu zyskuje 1 [RegretSCorp] (1 raz na turę)

15. [AI · desc] 스테이지 등장시, [PhotoTransitionChoi] 3 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>턴 시작 시 [PhotoTransitionChoi]이 0이면, 퇴각하고 맵이 변경됨</color></mark></b></u>\n\n복귀 시 퇴각한 턴 만큼 본국태세에 따라 [ChoiSwordsmanship]을 얻거나 잃음\n- [ChoiSwordsmanshipOne]: 얻음\n- [ChoiSwordsmanshipMany]: 잃음\n\n[ChoiSwordsmanshipShield]이 소멸되었으면, [PhotoTransitionChoi]를 소멸시킴
   źródło: Passives-BossRaid.json :: dataList[id=501205].desc
   EN: Upon entering the Encounter, gain 3 [PhotoTransitionChoi]\n\n<color=#ff6000><mark color=#ff000040><b><u>Turn Start: At 0 [PhotoTransitionChoi] Stack, Retreat and transition into a different location</color></mark></b></u>\n\nWhen Returning to the field, based on current Battleform of the Homeland, gain or lose [ChoiSwordsmanship]\n- When in [ChoiSwordsmanshipOne]: Gain Stack\n- When in [ChoiSwordsmanshipMany]: Lose Stack\n\nIf [ChoiSwordsmanshipShield] expires, [PhotoTransitionChoi] expires
   PL: Przy wejściu na scenę zyskuje 3 [PhotoTransitionChoi]\n\n<color=#ff6000><mark color=#ff000040><b><u>Na początku tury przy 0 stosach [PhotoTransitionChoi] wycofuje się, a mapa ulega zmianie</u></b></mark></color>\n\nPrzy powrocie na pole bitwy zyskuje lub traci [ChoiSwordsmanship] zależnie od obecnej Postawy Ojczyzny\n- W [ChoiSwordsmanshipOne]: zyskuje stosy\n- W [ChoiSwordsmanshipMany]: traci stosy\n\nJeżeli [ChoiSwordsmanshipShield] wygasło, usuwa [PhotoTransitionChoi]

16. [AI · desc] 동일한 대상과의 합 횟수가 10 이상이 되면, 합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)\n\n[Laceration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨\n\n[Combustion], [Vibration]은 위력이 <color=#ff6000><mark color=#ff000040><b><u>최대 50까지 누적되고 횟수는 최대 30까지</color></mark></b></u> 누적됨
   źródło: Passives-BossRaid.json :: dataList[id=501206].desc
   EN: At 10+ Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count/10) in a Clash (rounded down)\n\nMax Potency cap for [Laceration], [Burst], and [Sinking]: 30\nMax Count cap for [Laceration], [Burst], and [Sinking]: 10\n\n<color=#ff6000><mark color=#ff000040><b><u>Max Potency cap for [Combustion] and [Vibration]: 50\nMax Count cap for [Combustion] and [Vibration]: 30</color></mark></b></u>
   PL: Po 10+ starciach z tym samym przeciwnikiem Moc Starcia losowo rośnie lub maleje o (Liczba Starć/10) w starciu (zaokrąglone w dół)\n\nMoc [Laceration], [Burst] i [Sinking] kumuluje się do maks. 30, a ich Licznik do maks. 10\n\nMoc [Combustion] i [Vibration] kumuluje się do <color=#ff6000><mark color=#ff000040><b><u>maks. 50, a ich Licznik do maks. 30</u></b></mark></color>

17. [AI · desc] 턴 시작 시 아래 효과 적용\n- [ChoiSwordsmanshipOne]이고, [ChoiSwordsmanship] 수치가 5 미만이면,\n(5 - [ChoiSwordsmanship] 수치)만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음\n- [ChoiSwordsmanshipMany]이고, [ChoiSwordsmanship] 수치가 5 초과면,\n초과하는 값만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음
   źródło: Passives-BossRaid.json :: dataList[id=501207].desc
   EN: Turn Start: Gain the following effects:\n- When in [ChoiSwordsmanshipOne]: At less than 5 [ChoiSwordsmanship] Stack, gain (5 - [ChoiSwordsmanship] Stack) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>\n- When in [ChoiSwordsmanshipMany]: At more than 5 [ChoiSwordsmanship] Stack, gain <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> equal to surplus [ChoiSwordsmanship] Stack past 5
   PL: Na początku tury uruchamia poniższe efekty\n- W [ChoiSwordsmanshipOne], przy mniej niż 5 stosach [ChoiSwordsmanship], zyskuje (5 - stosy [ChoiSwordsmanship]) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</u></b></mark></color>\n- W [ChoiSwordsmanshipMany], przy więcej niż 5 stosach [ChoiSwordsmanship], zyskuje (nadwyżka ponad 5) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</u></b></mark></color>

18. [AI · desc] 스테이지 시작시 [ChoiSwordsmanship] 5 얻음\n\n3턴 마다 자신의 본국태세를 변경함\n\n참격 속성 스킬이 적중했으면, [Breath] 위력 1 얻음 (스킬당 1회)\n\n아래 조건 만족 시 ‘본국궁 - 살 날리기’가 포함된 패턴을 사용함\n- 2턴 연속으로 모든 합에서 졌을 시 (일방 공격은 체크하지 않음) \n- 흐트러진 다음 턴\n- 사기저하 및 패닉 시\n\n턴 시작시 자신의 [ChoiSwordsmanship] 수치가 최솟값이거나 최댓값일 때 강력한 스킬을 사용함\n전 턴에 ‘본국궁 - 살 날리기’를 사용했으면, 자신의 [ChoiSwordsmanship] 수치와 상관없이 강력한 스킬을 사용함\n자신의 체력이 60% 이하면, 자신의 [ChoiSwordsmanship] 수치와 상관없이 강력한 스킬을 사용함 (전투당 1회)
   źródło: Passives-BossRaid.json :: dataList[id=501301].desc
   EN: Encounter Start: Gain 5 [ChoiSwordsmanship]\n\nAssume a different Battleform of the Homeland every 3 turns\n\nOn Hit using a Slash Skill, gain 1 [Breath] Potency (once per Skill)\n\nWhen the following conditions are met, use a pattern that includes the "Bow of the Homeland - Arrowloose" Skill\n- When this unit lost all Clashes for 2 turns in a row (does not check for Unopposed Attacks)\n- Turn after Stagger\n- When in Low Morale or Panic\n\nTurn Start: At Min or Max [ChoiSwordsmanship] Stacks, use a powerful Skill\nIf this unit used the "Bow of the Homeland - Arrowloose" Skill in the last turn, use a powerful Skill regardless of [ChoiSwordsmanship] Stack on self\nAt 60% or lower HP, use a powerful Skill regardless of [ChoiSwordsmanship] Stack on self
   PL: Na początku sceny zyskuje 5 [ChoiSwordsmanship]\n\nCo 3 tury zmienia własną Postawę Ojczyzny\n\nPrzy trafieniu Umiejętnością Sieczną zyskuje 1 Moc [Breath] (1 raz na Umiejętność)\n\nPo spełnieniu poniższych warunków stosuje wzorzec zawierający Umiejętność „Łuk Ojczyzny - Wypuszczenie Strzały”\n- Jeżeli przez 2 tury z rzędu przegrywa wszystkie starcia (ataki bez kontr nie są liczone)\n- W turze po Ogłuszeniu\n- Przy spadku morale i Panice\n\nNa początku tury przy minimalnej lub maksymalnej wartości [ChoiSwordsmanship] stosuje potężną Umiejętność\nJeżeli w poprzedniej turze stosowała „Łuk Ojczyzny - Wypuszczenie Strzały”, stosuje potężną Umiejętność niezależnie od wartości [ChoiSwordsmanship]\nJeżeli HP wynosi 60% lub mniej, [ChoiSwordsmanship] tej jednostki nie maleje

19. [AI · desc] <color=#ff6000><mark color=#ff000040><b><u>턴 시작시 자신의 본국태세에 따라 [ChoiSwordsmanship] 2를 얻거나 잃음 (1턴은 발동하지 않음)</color></mark></b></u>\n- [ChoiSwordsmanshipOne]: 얻음\n- [ChoiSwordsmanshipMany]: 잃음\n\n질투 속성 스킬을 장착한 턴에는 [ChoiSwordsmanship] 수치 조정 효과에 영향을 받지 않고 <color=#ff6000><mark color=#ff000040><b><u>다음 턴에 [ChoiSwordsmanship]을 5로 초기화함</color></mark></b></u>
   źródło: Passives-BossRaid.json :: dataList[id=501304].desc
   EN: <color=#ff6000><mark color=#ff000040><b><u>Turn Start: Gain or lose 2 [ChoiSwordsmanship] Stack based on Battleform of the Homeland on self (does not activate in the first turn of the Encounter)</color></mark></b></u>\n- [ChoiSwordsmanshipOne]: Gain Stack\n- [ChoiSwordsmanshipMany]: Lose Stack\n\nIn the turn where this unit equipped Envy Skills, this unit will not be affected by [ChoiSwordsmanship] Stack adjustment effects, and will <color=#ff6000><mark color=#ff000040><b><u>reset [ChoiSwordsmanship] Stack to 5 next turn</color></mark></b></u>
   PL: <color=#ff6000><mark color=#ff000040><b><u>Na początku tury zyskuje lub traci 2 stosy [ChoiSwordsmanship] zależnie od własnej Postawy Ojczyzny (nie uruchamia się w 1. turze spotkania)</u></b></mark></color>\n- W [ChoiSwordsmanshipOne]: zyskuje stosy\n- W [ChoiSwordsmanshipMany]: traci stosy\n\nW turze z wyposażonymi Umiejętnościami Zazdrości nie podlega efektowi regulacji wartości [ChoiSwordsmanship] i <color=#ff6000><mark color=#ff000040><b><u>na początku następnej tury ustawia [ChoiSwordsmanship] na 5</u></b></mark></color>

20. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -30% (소수점 버림[TabExplain], [VibrationExplosion]로 인한 흐트러짐 손상은 제외)\n\n[PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨\n\n턴 시작 시 아래 효과 적용\n- [ChoiSwordsmanshipOne]이고, [ChoiSwordsmanship] 수치가 5 미만이면, (5 - [ChoiSwordsmanship] 수치)만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음\n- [ChoiSwordsmanshipMany]이고, [ChoiSwordsmanship] 수치가 5 초과면, 초과하는 값만큼 <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>을 얻음
   źródło: Passives-BossRaid.json :: dataList[id=501305].desc
   EN: Take -30% damage from [Combustion], [Laceration], [Vibration], [Burst], [Sinking] (rounded down, excluding Stagger Threshold raised by [VibrationExplosion])\n\nGain the effects of [PanicChangeLock]; If this unit is Panicked at Turn End, reset SP to 45\n\nTurn Start: Gain the following effects:\n- When in [ChoiSwordsmanshipOne]: At less than 5 [ChoiSwordsmanship] Stack, gain (5 - [ChoiSwordsmanship] Stack) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u>\n- When in [ChoiSwordsmanshipMany]: At more than 5 [ChoiSwordsmanship] Stack, gain <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</color></mark></b></u> equal to surplus [ChoiSwordsmanship] Stack past 5
   PL: Otrzymuje -30% obrażeń z [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] (zaokrąglone w dół[TabExplain], z wyłączeniem Podniesienia Prógu Oszołomienia przez [VibrationExplosion])\n\nOtrzymuje efekty [PanicChangeLock]; jeżeli na koniec tury jest w Panice, Poczytalność ustawia się na 45\n\nNa początku tury uruchamia poniższe efekty\n- W [ChoiSwordsmanshipOne], przy mniej niż 5 stosach [ChoiSwordsmanship], zyskuje (5 - stosy [ChoiSwordsmanship]) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</u></b></mark></color>\n- W [ChoiSwordsmanshipMany], przy więcej niż 5 stosach [ChoiSwordsmanship], zyskuje (nadwyżka ponad 5) <color=#ff6000><mark color=#ff000040><b><u>[Vulnerable]</u></b></mark></color>

21. [AI · desc] 이 유닛은 사망하지 않고, 자신을 메인 타겟 대상으로 한 스킬 피해만 적용되며, 그 외의 피해를 받지 않음 \n\n속도가 1로 고정됨\n\n스테이지 등장 후 턴 시작시, [PhotoTransitionChoiCamera]을 3 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>자신의 체력이 1이 되거나 턴 시작시 [PhotoTransitionChoiCamera]이 0이면</color></mark></b></u>, 아래 효과 적용\n- N사 2등급 직원과 자신을 소멸 시킴\n- 임경업을 복귀시킴\n- 맵을 변경함</color></mark></b></u>
   źródło: Passives-BossRaid.json :: dataList[id=501401].desc
   EN: This unit cannot be killed, and does not take any damage from sources other than Skill damage from Skills attacking this unit as the main target\n\nThis unit's Speed is fixed to 1\n\nTurn Start after entering the Encounter: Gain 3 [PhotoTransitionChoiCamera]\n\n<color=#ff6000><mark color=#ff000040><b><u>If this unit's HP reaches 1, or if [PhotoTransitionChoiCamera] reaches 0 Stack at Turn Start</color></mark></b></u>, activate the following:\n- Remove self and N Corp. Class 2 Staff from the Encounter\n- Return Im Gyeong-eop to the Encounter\n- Move the battle to a different location
   PL: Ta jednostka nie może zginąć, otrzymuje wyłącznie obrażenia z Umiejętności celujących w nią jako główny cel i nie otrzymuje żadnych innych obrażeń \n\nSzybkość jest na stałe ustawiona na 1\n\nNa początku tury po wejściu na scenę zyskuje 3 [PhotoTransitionChoiCamera]\n\n<color=#ff6000><mark color=#ff000040><b><u>Jeżeli HP tej jednostki osiąga 1 albo liczba stosów [PhotoTransitionChoiCamera] na początku tury spada do 0</u></b></mark></color>, uruchamia poniższe efekty\n- Usuwa z pola bitwy Personel Korp. N Klasy 2 oraz tę jednostkę\n- Sprowadza Im Gyeong-eop z powrotem\n- Zmienia mapę</u></b></mark></color>

22. [AI · desc] 사망 시, 가장 적은 수량의 E.G.O 자원 +1
   źródło: Passives-BossRaid.json :: dataList[id=501501].desc
   EN: On death, give +1 E.G.O resource of the least-owned Affinity
   PL: Po śmierci daje +1 zasobu E.G.O Afinności o najmniejszym stanie

23. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -30%\n\n[BulletPropellant]을 소모하는 코인을 굴릴 때, [BulletPropellant]이 없는 경우에도 공격을 취소하지 않는 대신 해당 코인의 적중 시 [Combustion] 부여, [Combustion] 횟수 증가 효과가 발동하지 않음\n\n합 진행 시, (1 + 합을 진행한 횟수/3)만큼 대상의 [Vibration] 횟수 증가\n(최대 3, 하나의 대상에게 턴당 최대 3회 적용)
   źródło: Passives-BossRaid.json :: dataList[id=501901].desc
   EN: Take -30% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]\n\nWhen flipping a Coin that consumes [BulletPropellant]: While not having [BulletPropellant] does not cancel this unit's attacks, the Coin's "inflict [Combustion]" and "inflict [Combustion] Count" effects do not activate\n\nIn a Clash, inflict +(1 + (# of Clashes / 3)) [Vibration] Count\n(max 3; 3 times per turn against the same target)
   PL: Otrzymuje -30% obrażeń z [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]\n\nPrzy rzucie monety zużywającej [BulletPropellant]: brak [BulletPropellant] nie przerywa ataku, ale efekty monety „nakłada [Combustion]” i „zwiększa Licznik [Combustion]” nie uruchamiają się\n\nPodczas starcia zwiększa Licznik [Vibration] celu o (1 + Liczba Starcy/3)\n(maks. 3, maks. 3 razy na turę na jednym celu)

24. [AI · desc] 스테이지 시작 시와 패턴이 변경되는 턴 시작 시,\n- [Bothersome] 1 얻음\n- 자신의 잃은 체력 10%당 정신력 5 회복 (최대 40)\n\n[PanicChangeLock] 효과가 적용되며,\n턴 종료 시 패닉 상태면 정신력이 45로 변경됨
   źródło: Passives-BossRaid.json :: dataList[id=501902].desc
   EN: At Encounter Start, and at Turn Start upon gaining a new pattern:\n- Gain 1 [Bothersome]\n- Heal 5 SP for every 10% missing HP on self (max 40)\n\nGain the effects of [PanicChangeLock]\nTurn End: If this unit is in Panic, reset SP to 45
   PL: Na początku sceny i na początku tury po zmianie wzorca\n- Zyskuje 1 [Bothersome]\n- Odzyskuje 5 Poczytalności za każde 10% brakującego HP (maks. 40)\n\nOtrzymuje efekty [PanicChangeLock]\nNa koniec tury, jeżeli jest w Panice, Poczytalność ustawia się na 45

25. [AI · desc] 턴 시작 시, 이전 턴에 <color=#ff6000><mark=#ff000040><b><u>자신에게 가장 많은 피해를 입힌 수감자에게 [Prey_leiheng] 1 부여</u></b></mark></color>\n\n뇌횡이 [Prey_leiheng]을 보유한 수감자를 공격하여 공격 종료 시 대상이\n- 흐트러진 경우, 모든 수감자들이 정신력 10 감소하고 이번 턴과 다음 턴에 [ParryingResultDown] 1 얻음 (턴당 1회)\n- 사망한 경우, 위의 효과가 1회 추가로 발동
   źródło: Passives-BossRaid.json :: dataList[id=501903].desc
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Inflict 1 [Prey_leiheng] against the Sinner that dealt the most damage to this unit</u></b></mark></color> last turn\n\nAfter Lei Heng attacks the Sinner that has [Prey_leiheng]:\n- If target is Staggered, all Sinners lose 10 SP and gain 1 [ParryingResultDown] for this turn and next turn (once per turn)\n- If target is defeated, activate the above effect once more
   PL: Na początku tury <color=#ff6000><mark=#ff000040><b><u>nakłada 1 [Prey_leiheng] na Grzesznika, który w poprzedniej turze zadał jej najwięcej obrażeń</u></b></mark></color>\n\nPo tym, jak Lei Heng zaatakowała Grzesznika posiadającego [Prey_leiheng], na koniec ataku, jeżeli cel\n- został Ogłuszony, wszyscy Grzesznicy tracą 10 Poczytalności i zyskują 1 [ParryingResultDown] w tej i następnej turze (1 raz na turę)\n- zginął, powyższy efekt uruchamia się dodatkowo 1 raz

26. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>일방 공격 적중 시</u></b></mark></color> 피해량이 30%만큼 증가하고, 다음 턴에 [Vulnerable] 1 부여\n\n[BulletPropellant]을 소모하여 적중한 스킬 코인의 피해량이 20%만큼 증가하고, 다음 턴에 [DefenseDown] 2 부여\n\n<color=#ff6000><mark=#ff000040><b><u>대상이 수비 스킬을 장착한 경우에는 위의 효과가 적용되지 않음</u></b></mark></color>
   źródło: Passives-BossRaid.json :: dataList[id=501904].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>On Hit, Unopposed Attacks</u></b></mark></color> deal +30% damage and inflict 1 [Vulnerable] next turn\n\nSkill Coins that spent [BulletPropellant] deal +20% damage On Hit and inflict 2 [DefenseDown] next turn\n\n<color=#ff6000><mark=#ff000040><b><u>The above effects do not activate if the target equipped a Defense Skill</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>Ataki bez kontr przy trafieniu</u></b></mark></color> zadają +30% obrażeń i nakładają 1 [Vulnerable] w następnej turze\n\nMonety Umiejętności, które zużyły [BulletPropellant], zadają przy trafieniu +20% obrażeń i nakładają 2 [DefenseDown] w następnej turze\n\n<color=#ff6000><mark=#ff000040><b><u>Powyższe efekty nie uruchamiają się, jeżeli cel wyposażył Umiejętność obrony</u></b></mark></color>

27. [AI · desc] 첫 번째 턴 종료 시, [BulletPropellant]을 장전하고 다음 턴에 패턴이 변경됨\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501905].desc
   EN: At the end of Turn 1, reload [BulletPropellant] and gain a new pattern next turn\n- If this unit is Staggered, recover from Stagger
   PL: Na koniec pierwszej tury przeładowuje [BulletPropellant] i zmienia wzorzec w następnej turze\n- Jeżeli jest Ogłuszona, wychodzi z Ogłuszenia

28. [AI · desc] 턴 종료 시점에 체력이 85% 이하가 되었거나 두 번째 턴 종료 시, 다음 턴에 패턴이 변경됨\n- 강력한 공격('쾌도난마')을 사용하며, 3번째 턴마다 반복함. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +10\n- 해당 턴 시작 시, [BattleSense] 25 얻음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501906].desc
   EN: Turn End: At 85% or less HP, or at the end of Turn 2, gain a new pattern next turn\n- Use a powerful attack ("Tanglecleaver"), repeat every 3rd turn. +10 to Min & Max Speed for turns in which this unit uses this Skill\n- At the start of that turn, gain 25 [BattleSense]\n- If this unit is Staggered, recover from Stagger
   PL: Na koniec tury przy HP 85% lub mniej albo na koniec drugiej tury zmienia wzorzec w następnej turze\n- Stosuje potężny atak („Tanglecleaver”), powtarzany co 3. turę; Minimalna i Maksymalna Szybkość +10 w turach, w których stosuje tę Umiejętność\n- Na początku tej tury zyskuje 25 [BattleSense]\n- Jeżeli jest Ogłuszona, wychodzi z Ogłuszenia

29. [AI · desc] 전투 진행 중 체력이 66% 이하가 되었으면, 다음 턴에 페이즈가 전환되고 패턴이 변경됨\n- 해당 턴 시작 시, [Irritation] 1 얻음\n- 해당 턴 시작 시, [BulletPropellantSpecial] 18 얻고 즉시 장전\n· [BulletPropellantSpecial]을 전부 소모할 경우, 해당 효과가 [BulletPropellant]으로 변경되고 다음 턴에 엄격한 엄지 솔다토 2명을 소환하여 [BulletPropellantSpecial]을 보급받음\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501907].desc
   EN: If this unit's HP dropped to 66% or below during combat, enter a new phase next turn and gain a new pattern\n- When that turn starts, gain 1 [Irritation]\n- When that turn starts, gain 18 [BulletPropellantSpecial] and reload immediately\n· If this unit spends all [BulletPropellantSpecial], convert the effect to [BulletPropellant] and summon 2 of "Stern Soldato of the Thumb" units next turn and have them supply this unit with [BulletPropellantSpecial]\n- When Staggered, recover from Stagger
   PL: Jeżeli podczas walki HP spadło do 66% lub mniej, w następnej turze zmienia fazę i wzorzec\n- Na początku tej tury zyskuje 1 [Irritation]\n- Na początku tej tury zyskuje 18 [BulletPropellantSpecial] i natychmiast przeładowuje\n· Jeżeli zużyje wszystkie [BulletPropellantSpecial], zamienia ten efekt w [BulletPropellant] i przywołuje 2 jednostki „Surowego Soldato Kciuka”, które zaopatrują ją w [BulletPropellantSpecial]\n- Jeżeli jest Ogłuszona, wychodzi z Ogłuszenia

30. [AI · desc] 턴 종료 시점에 체력이 50% 이하가 되었으면, 다음 턴에 패턴이 변경됨\n- 강력한 공격 '쾌도난마'가 '초절맹호살격난참'으로 변경됨. 이 스킬을 사용하는 턴의 속도 최솟값, 최댓값 +15\n- [BattleSense]이 [RestoredBattleSense]으로 변경\n- [Irritation]가 [HugeIrritation]으로 변경\n- 흐트러짐 상태면, 흐트러짐 해제
   źródło: Passives-BossRaid.json :: dataList[id=501908].desc
   EN: Turn End: At 50% or lower HP, gain a new pattern next turn\n- Replace the powerful attack "Tanglecleaver" with "Savage Tigerslayer's Perfected Flurry of Blades"; Min & Max Speed +15 for turns in which this unit uses this Skill\n- Convert [BattleSense] to [RestoredBattleSense]\n- Convert [Irritation] to [HugeIrritation]\n- If this unit is Staggered, recover from Stagger
   PL: Na koniec tury przy HP 50% lub mniej zmienia wzorzec w następnej turze\n- Potężny atak „Tanglecleaver” zmienia się w „Savage Tigerslayer's Perfected Flurry of Blades”; Minimalna i Maksymalna Szybkość +15 w turach, w których stosuje tę Umiejętność\n- [BattleSense] zamienia się w [RestoredBattleSense]\n- [Irritation] zamienia się w [HugeIrritation]\n- Jeżeli jest Ogłuszona, wychodzi z Ogłuszenia

31. [AI · desc] 전투 시작 시 <color=#ff6000><mark=#ff000040><b><u>자신의 속도에 비례</u></b></mark></color>하여,\n- 수치만큼 정신력을 회복. 정신력이 0 미만이면 회복 수치가 2배로 적용됨\n- (수치/3)만큼 [SlashDamageUp] 얻음 (최대 5)\n\n전투 시작 시 <color=#ff6000><mark=#ff000040><b><u>자신이 [Binding]을 3 이상 보유하였다면 위의 효과가 발동하지 않고,</u></b></mark></color> 보유한 [Binding] 수치만큼 [DefenseDown] 얻음 (최대 9)
   źródło: Passives-BossRaid.json :: dataList[id=501910].desc
   EN: Combat Start: <color=#ff6000><mark=#ff000040><b><u>Based on this unit's Speed value</u></b></mark></color>,\n- Heal SP equal to Speed value. At less than 0 SP, double the heal amount\n- Gain (Speed Value / 3) [SlashDamageUp] (max 5)\n\nCombat Start: <color=#ff6000><mark=#ff000040><b><u>If this unit has 3+ [Binding], the above effect does not activate;</u></b></mark></color> gain [DefenseDown] equal to [Binding] on self (max 9)
   PL: Na początku walki <color=#ff6000><mark=#ff000040><b><u>zależnie od wartości Szybkości</u></b></mark></color>\n- odzyskuje Poczytalność równą tej wartości; przy Poczytalności poniżej 0 odzysk x2\n- zyskuje (Wartość Szybkości/3) [SlashDamageUp] (maks. 5)\n\nNa początku walki, <color=#ff6000><mark=#ff000040><b><u>jeżeli ma 3+ [Binding], powyższy efekt nie uruchamia się</u></b></mark></color> i zyskuje [DefenseDown] równy liczbie posiadanych stosów [Binding] (maks. 9)

32. [AI · desc] 동일한 대상과의 합 횟수가 10 이상이 되면,\n합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (최대 10)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고\n횟수는 최대 10까지 누적됨\n\n첫 번째 편성으로 입장할 때 스테이지 시작 시,\n- 자신과 전장에 있는 모든 수감자의 정신력을 30으로 변경\n(빼기 코인 인격이면, -30으로 적용)\n- 모든 속성 E.G.O 자원 +3\n\n패시브 천퇴성 효과 발동 시,\n턴이 종료되고 다음 턴에 2페이즈로 변경됨\n- 보유 효과가 페이즈 전환으로 인해 초기화되지 않음\n\n두 번째, 세 번째 편성으로 입장할 때 스테이지 시작 시,\n현재 체력 비율에 따라 아래의 패시브가 순서대로 이미 발동했던 것으로 취급함\n- 85% 초과 : <noparse>호표탄</noparse> 장전\n- 85% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡\n- 66% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡, 천퇴성\n- 50% 이하 : <noparse>호표탄</noparse> 장전, 뇌횡, 천퇴성, 소지 천퇴성 뇌횡
   źródło: Passives-BossRaid.json :: dataList[id=501911].desc
   EN: At 10+ Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count/10) in a Clash (max 10)\n\nMax Potency cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]: 30\nMax Count cap for the above effects: 10\n\nTeam 1 Encounter Start:\n- This unit and all Sinners on the field: Change SP to 30 (for Minus Coin Identities, -30)\n- Gain +3 E.G.O Resource for all Affinities\n\nUpon activating the Passive effects of "Tiantui Star",\nEnd the turn and enter Phase 2 next turn\n- Entering the new phase does not reset effects on this unit\n\nTeam 2 & 3 Encounter Start:\nBased on this unit's current HP percentage, the Passive effects below are considered to have activated in the order listed\n- More than 85% HP: Tigermark Round[TabExplain] Reload[TabExplain]\n- 85% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng\n- 66% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng; Tiantui Star\n- 50% or lower: Tigermark Round[TabExplain] Reload[TabExplain]; Lei Heng; Tiantui Star; Lei Heng, The Pinky's Tiantui Star
   PL: Po 10+ starciach z tym samym przeciwnikiem Moc Starcia losowo rośnie lub maleje o (Liczba Starć/10) w starciu (maks. 10)\n\nMoc [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] kumuluje się do maks. 30, a Licznik powyższych efektów do maks. 10\n\nPrzy wejściu w 1. Przydziale na początku sceny\n- Zmienia Poczytalność siebie i wszystkich Grzeszników na polu bitwy na 30 (dla Tożsamości z monetami minus, na -30)\n- Zyskuje +3 zasobów E.G.O dla wszystkich Afinności\n\nPo uruchomieniu efektów pasywki „Gwiazda Tiantui”\ntura się kończy, a w następnej turze wchodzi w Fazę 2\n- Wejście w nową fazę nie resetuje efektów tej jednostki\n\nPrzy wejściu w 2. i 3. Przydziale na początku sceny, według obecnego procentu HP poniższe pasywki traktowane są jako już uruchomione, w podanej kolejności\n- Ponad 85%: <noparse>Nabój Tygrysiego Znaku</noparse> Przeładowanie\n- 85% lub mniej: <noparse>Nabój Tygrysiego Znaku</noparse> Przeładowanie, Lei Heng\n- 66% lub mniej: <noparse>Nabój Tygrysiego Znaku</noparse> Przeładowanie, Lei Heng, Gwiazda Tiantui\n- 50% lub mniej: <noparse>Nabój Tygrysiego Znaku</noparse> Przeładowanie, Lei Heng, Gwiazda Tiantui, Lei Heng, Gwiazda Tiantui Małego Palca

33. [AI · desc] 강력한 공격('쾌도난마', '초절맹호살격난참')을 사용하였다면, 이번 전투 동안 강력한 공격을 사용한 횟수만큼 다음 턴에 [Complacency] 얻음 (최대 5)
   źródło: Passives-BossRaid.json :: dataList[id=501912].desc
   EN: If this unit used a powerful attack ("Tanglecleaver" or "Savage Tigerslayer's Perfected Flurry of Blades"), gain [Complacency] next turn equal to the number of times those skills were used (max 5)
   PL: Jeżeli stosowała potężny atak („Tanglecleaver” albo „Savage Tigerslayer's Perfected Flurry of Blades”), zyskuje w następnej turze [Complacency] równy liczbie użyć tych Umiejętności w tej walce (maks. 5)

34. [AI · desc] 턴 시작 시, [Vulnerable] 3 얻음\n턴 종료 시, 뇌횡에게 [BulletPropellantSpecial]을 지원함.\n\n사망 시, 다음 턴에 뇌횡이 [Vulnerable] 1 얻음
   źródło: Passives-BossRaid.json :: dataList[id=502001].desc
   EN: Turn Start: Gain 3 [Vulnerable]\nTurn End: Supply [BulletPropellantSpecial] to Lei Heng\n\nIf this unit is killed, Lei Heng gains 1 [Vulnerable] next turn
   PL: Na początku tury zyskuje 3 [Vulnerable]\nNa koniec tury zaopatruje Lei Heng w [BulletPropellantSpecial]\n\nPo śmierci Lei Heng zyskuje 1 [Vulnerable] w następnej turze

35. [AI · desc] 합 승리시, 다음 턴에 [Agility] 2 얻음 (턴 당 1회)
   źródło: Passives-a1c9116.json :: dataList[id=9018301].desc
   EN: On Clash Win, gain 2 [Agility] next turn (once per turn)
   PL: Po wygranej w starciu zyskuje 2 [Agility] w następnej turze (1 raz na turę)

36. [AI · desc] 스테이지 시작 시, [RepressedMurderousIntend]를 얻음
   źródło: Passives-a1c9116.json :: dataList[id=9018501].desc
   EN: Encounter Start: gain [RepressedMurderousIntend]
   PL: Na początku sceny zyskuje [RepressedMurderousIntend]

37. [AI · desc] [BurstAgility]을 가지고 있는 적 적중시, 대상의 [Burst] 횟수 1 증가 (턴 당 최대 3회)
   źródło: Passives-a1c9116.json :: dataList[id=9018502].desc
   EN: On Hit against enemy with [BurstAgility]: inflict +1 [Burst] Count on the target (3 times per turn)
   PL: Przy trafieniu wroga posiadającego [BurstAgility] zwiększa Licznik [Burst] celu o 1 (maks. 3 razy na turę)

38. [AI · desc] 자신보다 속도가 낮은 대상 공격 시, 부여하는 [Burst] 혹은 [Burst] 횟수 +1
   źródło: Passives-a1c9116.json :: dataList[id=9018503].desc
   EN: When attacking targets with slower Speed than this unit's, inflict +1 more [Burst] or [Burst] Count
   PL: Przy atakowaniu celów z niższą Szybkością nakłada o 1 więcej [Burst] albo zwiększa Licznik [Burst] o 1

39. [AI · desc] 자신의 속도가 대상보다 3 이상 높으면 코인 위력 +1
   źródło: Passives-a1c9116.json :: dataList[id=9018504].desc
   EN: If this unit's Speed is faster than the target's by 3 or more, Coin Power +1
   PL: Jeżeli Szybkość jest o 3 lub więcej wyższa niż celu, Moc Monet +1

40. [AI · desc] 턴 종료 시 이번 턴에 사망한 캐릭터가 있으면, 최대 체력의 5% 회복\n적 처치 시 최대 체력의 2~5% 회복
   źródło: Passives-a1c9116.json :: dataList[id=9018702].desc
   EN: Turn End: if anyone died this turn, heal 5% HP\nOn Kill, heal 2~5% HP
   PL: Na koniec tury, jeżeli ktoś zginął w turze, odzyskuje 5% Maks. HP\nPrzy pokonaniu wroga odzyskuje 2~5% Maks. HP

41. [AI · desc] 턴 종료시 생존한 청소부의 수만큼 정신력 회복
   źródło: Passives-a1c9116.json :: dataList[id=9018703].desc
   EN: Turn End: heal SP equal to the number of surviving Sweepers
   PL: Na koniec tury odzyskuje Poczytalność równą liczbie ocalałych Sprzątaczy

42. [AI · desc] 2웨이브 이후로 등장할 경우, 정신력 30으로 등장함.
   źródło: Passives-a1c9116.json :: dataList[id=9018704].desc
   EN: When joining after Wave 2, enter with 30 SP.
   PL: Jeżeli pojawia się po 2. Falze, wchodzi na pole bitwy z 30 Poczytalności.

43. [AI · desc] 합 승리시, 다음 턴에 대상에게 [Binding] 2 부여  (턴 당 1회)
   źródło: Passives-a1c9116.json :: dataList[id=9019301].desc
   EN: On Clash Win, inflict 2 [Binding] on the target next turn (once per turn)
   PL: Po wygranej w starciu nakłada 2 [Binding] na cel w następnej turze (1 raz na turę)

44. [AI · desc] 피격 시, 대상에게 [MiddleFingerBook] 1 부여 (턴 당 1명의 대상에게 최대 1)\n스킬 사용시 대상이 [MiddleFingerBook]이면, ([MiddleFingerBook] 수치 / 4)만큼 합 위력이 증가 (최대 2)\n- 대상의 [MiddleFingerBook] 수치가 8 이상이면, ([MiddleFingerBook] 수치 / 3)만큼 기본 위력이 증가 (최대 3)
   źródło: Passives-a1c9116.json :: dataList[id=9102001].desc
   EN: When hit, inflict 1 [MiddleFingerBook] against the attacker (1 target per turn; max 1)\nOn Skill Use, if the target has [MiddleFingerBook], gain ([MiddleFingerBook] / 4) Clash Power (max 2)\n- If the target has 8+ [MiddleFingerBook], gain ([MiddleFingerBook] / 3) Base Power (max 3)
   PL: Przy otrzymaniu trafienia nakłada 1 [MiddleFingerBook] na atakującego (maks. 1 cel na turę)\nPrzy użyciu Umiejętności, jeżeli cel ma [MiddleFingerBook], zyskuje Moc Starcia równą (stosy [MiddleFingerBook]/4) (maks. 2)\n- Jeżeli cel ma 8+ stosów [MiddleFingerBook], zyskuje Moc Bazowa równą (stosy [MiddleFingerBook]/3) (maks. 3)

45. [AI · desc] 이번 전투에서 중지 소속 아군이 사망할 때마다 [AttackUp] 1 얻음 (최대 5)
   źródło: Passives-a1c9116.json :: dataList[id=9102002].desc
   EN: Every time a Middle ally is killed in this encounter, gain 1 [AttackUp] (max 5)
   PL: Za każdą śmierć sojusznika Środkowego w tej walce zyskuje 1 [AttackUp] (maks. 5)

46. [AI · desc] 중지 소속 아군 사망 시 다음 턴에 [PlusCoinValueUp] 1 얻음. (최대 2)
   źródło: Passives-a1c9116.json :: dataList[id=9102003].desc
   EN: When an ally from the Middle is killed, gain 1 [PlusCoinValueUp] next turn. (max 2)
   PL: Gdy sojusznik Środkowego ginie, zyskuje 1 [PlusCoinValueUp] w następnej turze. (maks. 2)

47. [AI · desc] 사용할 수 있는 반격 스킬이 있는 동안 흐트러짐 상태가 되지 않음.
   źródło: Passives-a1c9116.json :: dataList[id=9102004].desc
   EN: Cannot be Staggered while a usable Counter Skill is in this unit's Skill Slot.
   PL: Nie może zostać Ogłuszona, dopóki w slocie Umiejętności znajduje się użyteczna Umiejętność Kontr.

48. [AI · desc] 대상이 자신보다 최대 체력이 높으면 피해량 +10%
   źródło: Passives-x1p1c1.json :: dataList[id=40003101].desc
   EN: Deal +10% damage to targets with higher Max HP.
   PL: Zadaje +10% obrażeń celom z wyższym Maks. HP.

49. [AI · desc] 최대 체력이 가장 낮은 아군 1명 타격 스킬의 피해량 +10%
   źródło: Passives-x1p1c1.json :: dataList[id=40003102].desc
   EN: 1 ally with the lowest Max HP deals +10% Blunt damage.
   PL: 1 Sojusznik z najniższym Maks. HP zadaje +10% obrażeń Uderzenia.

50. [AI · desc] 적중 시 출혈 1 부여 (턴 당 3회)
   źródło: Passives-ycgd.json :: dataList[id=9011001].desc
   EN: On Hit, inflict 1 Bleed (3 times per turn)
   PL: Przy trafieniu nakłada 1 Krwawienie (3 razy na turę)

51. [AI · desc] 합 승리 시 출혈 횟수 1 증가
   źródło: Passives-ycgd.json :: dataList[id=9011002].desc
   EN: Clash Win: inflict +1 Bleed Count
   PL: Po wygranej w starciu zwiększa Licznik Krwawienia o 1

52. [AI · desc] 공격 스킬이 출혈을 부여할 때, 부여하는 출혈 수치 +1
   źródło: Passives-ycgd.json :: dataList[id=9011301].desc
   EN: Inflict +1 more Bleed when an Attack Skill inflicts Bleed
   PL: Gdy Umiejętność ataku nakłada Krwawienie, nakłada o 1 więcej Krwawienia

53. [AI · desc] 참격 스킬의 최종 위력 +1
   źródło: Passives-ycgd.json :: dataList[id=9101301].desc
   EN: Slash Skill Final Power +1
   PL: Moc Końcowa Umiejętności Siecznych +1

54. [AI · desc] 아군 사망 시 다음 턴에 행동 슬롯 1 증가. (슬롯은 총 5개까지 증가)
   źródło: Passives-ycgd.json :: dataList[id=9101302].desc
   EN: When an ally is defeated, gain 1 Skill Slot next turn (Can have up to 5 Slots max)
   PL: Gdy sojusznik ginie, zyskuje 1 slot Umiejętności w następnej turze. (maks. 5 slotów)

55. [AI · desc] 이번 턴 동안 자신의 공격 적중 시 피해량 +1
   źródło: Passives.json :: dataList[id=1000101].desc
   EN: Deal +1 damage with attacks after every successful hit this turn.
   PL: Przy każdym trafieniu atakiem zadaje +1 obrażeń w tej turze.

56. [AI · desc] 이번 턴 동안 무작위 아군 1명의 공격 적중 시 피해량 +1
   źródło: Passives.json :: dataList[id=1000121].desc
   EN: Give a random ally the following effect: Deal +1 damage with attacks after every successful hit this turn.
   PL: Nakłada na 1 losowego sojusznika poniższy efekt: Przy każdym trafieniu atakiem zadaje +1 obrażeń w tej turze.

57. [AI · desc] 이번 턴 동안 피격 시 50% 확률로 체력 3 회복
   źródło: Passives.json :: dataList[id=1000201].desc
   EN: When hit by an attack this turn, heal 3 HP at a 50% chance.
   PL: Przy otrzymaniu trafienia w tej turze odzyskuje 3 HP z 50% szansą.

58. [AI · desc] 이번 턴 동안 무작위 아군 1명 피격 시 50% 확률로 체력 3 회복
   źródło: Passives.json :: dataList[id=1000221].desc
   EN: Give a random ally the following effect: When hit by an attack this turn, heal 3 HP at a 50% chance.
   PL: Nakłada na 1 losowego sojusznika poniższy efekt: Przy otrzymaniu trafienia w tej turze odzyskuje 3 HP z 50% szansą.

59. [AI · desc] 이번 턴 동안 자신이 받는 피해량 -1
   źródło: Passives.json :: dataList[id=1000301].desc
   EN: Take 1 less damage this turn.
   PL: Otrzymuje o 1 mniej obrażeń w tej turze.

60. [AI · desc] 이번 턴 동안 무작위 아군 1명의 받는 피해량 -1
   źródło: Passives.json :: dataList[id=1000321].desc
   EN: Give a random ally the following effect: Take 1 less damage this turn.
   PL: Nakłada na 1 losowego sojusznika poniższy efekt: Otrzymuje o 1 mniej obrażeń w tej turze.

61. [AI · desc] 전투 시작 시 자신의 체력 5 회복
   źródło: Passives.json :: dataList[id=1000401].desc
   EN: Heal 5 HP at the start of the combat phase.
   PL: Na początku fazy walki odzyskuje 5 HP.

62. [AI · desc] 전투 시작 시 무작위 아군 1명의 체력 5 회복
   źródło: Passives.json :: dataList[id=1000421].desc
   EN: Give a random ally the following effect: Heal 5 HP at the start of the combat phase.
   PL: Nakłada na 1 losowego sojusznika poniższy efekt: Na początku fazy walki odzyskuje 5 HP.

63. [AI · desc] 전투 시작 시 자신의 정신력 5 회복
   źródło: Passives.json :: dataList[id=1000501].desc
   EN: Heal 5 SP at the start of the combat phase.
   PL: Na początku fazy walki odzyskuje 5 Poczytalności.

64. [AI · desc] 전투 시작 시 무작위 아군 1명의 정신력 5 회복
   źródło: Passives.json :: dataList[id=1000521].desc
   EN: Give a random ally the following effect: Heal 5 SP at the start of the combat phase.
   PL: Nakłada na 1 losowego sojusznika poniższy efekt: Na początku fazy walki odzyskuje 5 Poczytalności.

65. [AI · desc] 자신의 겨루기 승리 시 피해량 +2
   źródło: Passives.json :: dataList[id=1000601].desc
   EN: Deal +2 damage after winning a clash.
   PL: Po wygranej w starciu zadaje +2 obrażeń.

66. [AI · desc] 무작위 아군 1명의 겨루기 승리 시 피해량 +2
   źródło: Passives.json :: dataList[id=1000621].desc
   EN: Give a random ally the following effect: Deal +2 damage after winning a clash.
   PL: Nakłada na 1 losowego sojusznika poniższy efekt: Po wygranej w starciu zadaje +2 obrażeń.

67. [AI · desc] 이번 턴 동안 피격 시 25% 확률로 공격자에게 피해 1
   źródło: Passives.json :: dataList[id=1000701].desc
   EN: When hit by an attack this turn, deal 1 damage to the attacker at a 25% chance.
   PL: Przy otrzymaniu trafienia w tej turze zadaje 1 obrażeń atakującemu z 25% szansą.

68. [AI · desc] 이번 턴 동안 무작위 아군 1명 피격 시 25% 확률로 공격자에게 피해 1
   źródło: Passives.json :: dataList[id=1000721].desc
   EN: Give a random ally the following effect: When hit by an attack this turn, deal 1 damage to the attacker at a 25% chance.
   PL: Nakłada na 1 losowego sojusznika poniższy efekt: Przy otrzymaniu trafienia w tej turze zadaje 1 obrażeń atakującemu z 25% szansą.

69. [AI · desc] 스테이지에 첫 등장 시, [MiddleFatherSwordOneOutis] 얻음\n\n<style="highlight">턴 시작시 [CountSkillMidOutis]가 0이면, [CountSkillMidOutis]를 아래 수치에 맞게 얻음\n- [MiddleFatherSwordOneOutis]: 1\n- [MiddleFatherSwordTwoOutis]: 2\n- [MiddleFatherSwordThreeOutis]: 2\n\n아래 조건 만족 시 [CountSkillMidOutis] 1 감소 (턴당 1회)\n- ‘<noparse>원한</noparse> 스탬핑’ 스킬 사용 시 (반격으로 발동 포함)\n- 질투 완전 공명 수의 합이 6 이상이면, 해당 턴 종료 시\n\n[CountSkillMidOutis]가 0이면, 자신의 스킬 종료 시 ‘포장을 뜯어볼까’로 일방 공격함\n- 턴 종료 시 [CountSkillMidOutis]가 0이고, 해당 턴에 ‘포장을 뜯어볼까’를 사용하지 못했으면, 다음 턴 전투 시작 시 해당 스킬 사용\n- 자신의 검이 [MiddleFatherSwordOneOutis] 상태일 때, 자신의 체력이 80% 미만이면, [CountSkillMidOutis]와 상<noparse>관</noparse> 없이 해당 스킬 사용\n\n자신의 체력이 50% 이하면, [MiddleFatherGutsOutis] 3 얻음 (전투당 1회)\n\n전투에서 처음으로 흐트러지면, 턴 종료 시 흐트러짐을 해제하고 [ResentmentSpiderOutis]을 15 얻음 (강제 흐트러짐 제외)\n\n턴 시작 시 자신의 [ResentmentSpiderOutis]이 15면, 자신의 조작 슬롯의 기본 스킬 하나를 ‘<noparse>원한</noparse> 스탬핑’ 또는 ‘즉결처형’으로 변경 (전투당 3회)\n- 가장 왼쪽 슬롯의 아래 스킬만 적용\n- 해당 슬롯에 이미 해당 스킬이 있는 경우, 발동하지 않음</style>
   źródło: Passives.json :: dataList[id=1111507].desc
   EN: Upon entering the Encounter for the first time, gain [MiddleFatherSwordOneOutis]\n\n<style="highlight">Turn Start: At 0 [CountSkillMidOutis], gain [CountSkillMidOutis] corresponding to the unsealing stage\n- [MiddleFatherSwordOneOutis]: Gain 1 [CountSkillMidOutis]\n- [MiddleFatherSwordTwoOutis]: Gain 2 [CountSkillMidOutis]\n- [MiddleFatherSwordThreeOutis]: Gain 2 [CountSkillMidOutis]\n\nWhen the following conditions are met, lose 1 [CountSkillMidOutis] (once per turn)\n- Upon using the "Stamp of Vengeance" Skill, lose 1 Stack (including "Stamp of Vengeance" activation via Counter)\n- At 6+ sum of Envy A-Reson, lose 1 Stack at Turn End\n\nAt 0 [CountSkillMidOutis] Stack, use "Time to Unpack!" as an Unopposed Attack at Skill End\n- Turn End: At 0 [CountSkillMidOutis] Stack, and if this unit failed to use "Time to Unpack!" in that turn, use "Time to Unpack!" at the next turn's Combat Start\n- While this unit's sword has [MiddleFatherSwordOneOutis], at less than 80% HP, use "Time to Unpack!" regardless of [CountSkillMidOutis] Stack\n\nAt 50%- HP, gain 3 [MiddleFatherGutsOutis] (once per Encounter)\n\nWhen Staggered for the first time in this Encounter, recover from Stagger at Turn End and gain 15 [ResentmentSpiderOutis] (excluding forced Staggers)\n\nTurn Start: At 15 [ResentmentSpiderOutis], replace a Base Skill on this unit's Dashboard with "Stamp of Vengeance" or "Complete and Total Extermination" (3 times per Encounter)\n- Applies only on the Skill on the leftmost Slot's bottom row on the Dashboard\n- This effect does not activate if either "Stamp of Vengeance" or "Complete and Total Extermination" is already in the affected Slot</style>
   PL: Przy pierwszym wejściu na scenę zyskuje [MiddleFatherSwordOneOutis]\n\n<style="highlight">Na początku tury, przy 0 stosów [CountSkillMidOutis], zyskuje [CountSkillMidOutis] według etapu odpięczętowania\n- [MiddleFatherSwordOneOutis]: zyskuje 1 stos [CountSkillMidOutis]\n- [MiddleFatherSwordTwoOutis]: zyskuje 2 stosy [CountSkillMidOutis]\n- [MiddleFatherSwordThreeOutis]: zyskuje 2 stosy [CountSkillMidOutis]\n\nPo spełnieniu poniższych warunków traci 1 stos [CountSkillMidOutis] (1 raz na turę)\n- Przy użyciu Umiejętności „Pieczątka Zemsty” (łącznie z uruchomieniem przez Kontrę)\n- Przy sumie Pełnych Rezonansów Zazdrości 6 lub wyższej traci 1 stos na koniec tury\n\nPrzy 0 stosów [CountSkillMidOutis] stosuje „Czas Rozpakować!” jako atak nieoparty na koniec Umiejętności\n- Na koniec tury, przy 0 stosów [CountSkillMidOutis], jeżeli nie użyła „Czas Rozpakować!” w tej turze, stosuje tę Umiejętność na początku walki następnej tury\n- Gdy miecz ma stan [MiddleFatherSwordOneOutis], przy HP poniżej 80% stosuje tę Umiejętność niezależnie od stosów [CountSkillMidOutis]\n\nPrzy HP 50% lub niższym zyskuje 3 [MiddleFatherGutsOutis] (1 raz na spotkanie)\n\nPrzy pierwszym Ogłuszeniu w tym spotkaniu dochodzi z Ogłuszenia na koniec tury i zyskuje 15 [ResentmentSpiderOutis] (z wyłączeniem wymuszonego Ogłuszenia)\n\nNa początku tury, przy 15 [ResentmentSpiderOutis], zamienia jedną podstawową Umiejętność na panelu na „Pieczątkę Zemsty” albo „Całkowitą Zagładę” (3 razy na spotkanie)\n- Dotyczy wyłącznie dolnej Umiejętności lewego slotu na panelu\n- Nie uruchamia się, jeżeli w danym slocie znajduje się już któraś z tych Umiejętności</style>

70. [AI · desc] 전투 시작시, [RougeGregAutoHeal] 1 얻음\n전투 시작시, 색욕 공명 수만큼 자신의 [ChargeRougeAlly] 횟수 증가 (최대 7)
   źródło: Passives.json :: dataList[id=1121701].desc
   EN: Combat Start: Gain 1 [RougeGregAutoHeal]\nCombat Start: Gain +(Lust Reson.) [ChargeRougeAlly] Count (max 7)
   PL: Na początku walki zyskuje 1 [RougeGregAutoHeal]\nNa początku walki zwiększa Licznik [ChargeRougeAlly] o Rezonans Żądzy (maks. 7)

71. [AI · name] 물레를 돌려주도록 할까
   źródło: Passives.json :: dataList[id=1121701].name
   EN: All right, suppose I'll get wheeling then, huh?
   PL: Dobrze, zatem kręcę kołowrotkiem.

72. [AI · desc] 전투 중 누적으로 자신의 [ChargeRougeAlly] 횟수 10을 소모할 때마다 [ChargeRougeAlly] 위력 1 얻음\n\n전투에 오트쿠튀르::르루주 붉은 신 싱클레어가 있으면, [GoldBuffet] 1 부여\n\n턴 시작시 자신의 [RougeGregWarmUp]이 최댓값이면, 아군 오트쿠튀르::르루주 붉은 신 싱클레어 인격이 [TransformSinclair]을 보유한 동안 아래 효과 얻음 (전투당 1회)\n\n- [RougeFamilySinclair] 1 얻음\n- [ChargeRougeAlly] 횟수 최대치 +5\n- ‘라 보라시테(la voracité)’, ‘라 카스트라시옹(la castration)’ 스킬 사용 전 [ChargeRougeAlly] 횟수 5 얻음
   źródło: Passives.json :: dataList[id=1121702].desc
   EN: Gain 1 [ChargeRougeAlly] Potency for every 10 cumulative [ChargeRougeAlly] Count this unit consumes in this Encounter\n\nIf Haute Couture::The Crimson God of Le Rouge Sinclair is on the field, apply 1 [GoldBuffet]\n\nTurn Start: At max [RougeGregWarmUp], allied Haute Couture::The Crimson God of Le Rouge Sinclair Identity gains the following effects while under the [TransformSinclair] state (once per Encounter):\n- Gain 1 [RougeFamilySinclair]\n- [ChargeRougeAlly] Count max cap +5\n- Gain +5 [ChargeRougeAlly] Count before using the "La Voracité" and "La Castration" Skills
   PL: Zyskuje 1 Mocy [ChargeRougeAlly] za każde łączne zużycie 10 Licznika [ChargeRougeAlly] podczas walki\n\nJeżeli Haute Couture::Szkarłatny Bóg Le Rouge Sinclair jest na polu bitwy, nakłada 1 [GoldBuffet]\n\nNa początku tury, przy maksymalnej wartości [RougeGregWarmUp], sojusznik Tożsamości Haute Couture::Szkarłatny Bóg Le Rouge Sinclair zyskuje poniższe efekty podczas stanu [TransformSinclair] (1 raz na spotkanie)\n\n- Zyskuje 1 [RougeFamilySinclair]\n- Maksymalny limit Licznika [ChargeRougeAlly] +5\n- Zyskuje +5 Licznika [ChargeRougeAlly] przed użyciem Umiejętności „La Voracité” i „La Castration”

73. [AI · name] 새롭게 들려오는 붉은 목소리
   źródło: Passives.json :: dataList[id=1121702].name
   EN: A new Voice... A new, <i>Crimson</i> Voice
   PL: Nowy Głos... Nowy, <i>Szkarłatny</i> Głos

74. [AI · desc] 자신의 기본 스킬의 체력 감소 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음 (체력이 1인 경우, 기본 스킬 효과중 체력 소모로 발동되는 효과를 적용 받을 수 있음)\n\n[RougeGregLink]을 보유한 아군이 적에게 사용한 색욕 속성 스킬의 공격 종료 시, 해당 공격의 메인 타겟에게 ‘자아내기’ 스킬 사용 (턴당 1회)\n- 메인 타겟이 사망했으면, 무작위 적에게 사용\n- 이 효과로 ‘자아내기’ 스킬 사용 시, [RougeGregWarmUp] 1 얻음
   źródło: Passives.json :: dataList[id=1121703].desc
   EN: HP consumption effects from this unit's Base Skills do not Stagger or reduce this unit's HP below 1 (At 1 HP, Base Skill effects that consume HP will be activated for free)\n\nAt Attack End of Lust Skill used against an enemy by the ally that has [RougeGregLink], this unit uses the "Draw Forth the Thread" Skill against the main target of the said attack (once per turn)\n- If the main target is already defeated, the "Draw Forth the Thread" Skill is used against a random enemy\n- When using the "Draw Forth the Thread" Skill due to this effect, gain 1 [RougeGregWarmUp]
   PL: Efekty zużywające HP z jej podstawowych Umiejętności nie Ogłuszają jej ani nie obniżają HP poniżej 1 (przy 1 HP efekty podstawowych Umiejętności zużywające HP uruchamiają się bez zużycia)\n\nNa koniec ataku Umiejętnością Żądzy użytej na wrogu przez sojusznika posiadającego [RougeGregLink] stosuje Umiejętność „Wyciągnięcie Nići” na głównym celu tego ataku (1 raz na turę)\n- Jeżeli główny cel już zginął, stosuje „Wyciągnięcie Nići” na losowym wrogu\n- Stosując „Wyciągnięcie Nići” tym efektem zyskuje 1 [RougeGregWarmUp]

75. [AI · name] 번잡하게 얽힌 타래
   źródło: Passives.json :: dataList[id=1121703].name
   EN: Skein in a Snarl
   PL: Kłębek Splątany w Węzeł

76. [AI · desc] 전투 시작시 현재 체력 비율이 가장 낮은 아군 1명에게 [RougeGregAutoHeal] 1 부여
   źródło: Passives.json :: dataList[id=1121721].desc
   EN: Combat Start: Apply 1 [RougeGregAutoHeal] on 1 ally that has the lowest current HP percentage
   PL: Na początku walki nakłada 1 [RougeGregAutoHeal] na 1 Sojusznika z najniższym procentem HP

77. [AI · name] 덧바느질
   źródło: Passives.json :: dataList[id=1121721].name
   EN: Darning
   PL: Łatanie

78. [AI · desc] 턴 종료 시 체력이 최대 체력의 50% 이상인 적에게 다음 턴에 [Binding] 3 부여.\n자신에게 스킬을 사용하려는 적이 체력이 감소된 상태면, 해당 캐릭터의 남은 체력 20%당 [Reduction] 1 얻음.
   źródło: Passives.json :: dataList[id=999901].desc
   EN: Inflict 3 [Binding] next turn against enemies with 50% or more HP at Turn End\nIf the enemy that's about to use a Skill against this unit is not at full HP, that unit gains 1 [Reduction] for every 20% remaining HP
   PL: Na koniec tury nakłada 3 [Binding] na wrogów z 50% HP lub więcej, w następnej turze.\nJeżeli wróg zamierzający użyć Umiejętności na tej jednostce ma obniżone HP, ten wróg zyskuje 1 [Reduction] za każde 20% pozostałego HP.

79. [AI · desc] 글라디우스 스킬 적중시 [AaCfPcBi] 1 부여
   źródło: Passives.json :: dataList[id=999902].desc
   EN: Inflict 1 [AaCfPcBi] On Hit with a Gladius Skill
   PL: Przy trafieniu Umiejętnością Gladius nakłada 1 [AaCfPcBi]

80. [AI · desc] 스킬 사용시 최대 체력의 3%만큼 고정 피해를 받음(해당 효과로 사망하지 않음).\n공격 종료 시 사망한 유닛 당 최대 체력의 15% 회복
   źródło: Passives.json :: dataList[id=999903].desc
   EN: On Skill Use: Take 3% of max HP as fixed damage (this damage cannot kill this unit).\nAttack End: heal 15% of max HP for every unit killed
   PL: Przy użyciu Umiejętności otrzymuje 3% Maks. HP jako obrażenia stałe (ten efekt nie zabija).\nNa koniec ataku odzyskuje 15% Maks. HP za każdą pokonaną jednostkę

81. [AI · desc] 매 턴마다 자신을 포함한 모든 아군이 보호막을 얻음.\n이번 전투에서 자신을 포함한 모든 아군의 체력이 1 미만으로 감소하지 않음.
   źródło: Passives.json :: dataList[id=999904].desc
   EN: All allies, including this unit, gain Shield every turn.\nAll allies, including this unit, does not drop below 1 HP for this Encounter.
   PL: Każdej tury wszyscy sojusznicy, włącznie z tą jednostką, zyskują Tarczę.\nW tej walce wszyscy sojusznicy, włącznie z tą jednostką, nie mogą stracić HP poniżej 1.

82. [AI · desc] '붉은시선' 능력 사용 가능
   źródło: Passives.json :: dataList[id=999905].desc
   EN: 'The Red Gaze' becomes available
   PL: Umiejętność „Czerwone Spojrzenie” dostępna

83. [AI · desc] 정신력에 비례하여 망을 생성할 수 있음
   źródło: Passives.json :: dataList[id=999906].desc
   EN: Generates Mang based on SP
   PL: Generuje Mang zależnie od Poczytalności

84. [AI · desc] 정신력을 소모하여 망을 생성. 망의 수에 따라 피해량이 증가
   źródło: Passives.json :: dataList[id=999907].desc
   EN: Consume SP to generate Mang. Deal more damage based on the number of Mang
   PL: Zużywa Poczytalność, aby wygenerować Mang. Zadaje więcej obrażeń zależnie od liczby Mang
