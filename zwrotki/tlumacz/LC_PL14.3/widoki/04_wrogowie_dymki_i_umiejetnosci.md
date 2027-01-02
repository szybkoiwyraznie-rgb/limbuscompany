# Wrogowie, dymki bojowe oraz umiejętności i pasywki przeciwników — Limbus Company

Zgrupowane według rozdziału / Kolei Refrakcji / Walpurgisnacht: nazwy przeciwników i ich części, kwestie w dymkach podczas walki, umiejętności oraz pasywki.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## [a1c5p3] Pasywka wroga: Passives_Abnormality-a1c5p3
- plik gry: `Passives_Abnormality-a1c5p3.json`

1. [[a1c5p3] Pasywka wroga [810802] — opis] 꿈먹는 탁류가 맹목을 사용하고, 턴 종료시 파괴되지 않았다면 무작위 인격에게 체력 20 피해를 입힘.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=810802].desc
   limit: do 190 znaków
   EN: After the Dream-devouring Siltcurrent uses <noparse>Blind Obsession</noparse>, and if this unit is not destroyed at Turn End, deal 20 damage to a random Identity.
   PL: Jeśli Mętny Nurt Pożerający Sny użyje Ślepej Obsesji i na koniec tury nie zostanie zniszczony, zadaje losowej Tożsamości 20 obrażeń HP.
2. [[a1c5p3] Pasywka wroga [814002] — opis] 꿈먹는 탁류가 맹목을 사용하고, 턴 종료시 파괴되지 않았다면 무작위 인격에게 체력 20 피해를 입힘.
   źródło: Passives_Abnormality-a1c5p3.json :: dataList[id=814002].desc
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [a1c9p1] Pasywka wroga: Passives_Abnormality-a1c9p1
- plik gry: `Passives_Abnormality-a1c9p1.json`

3. [[a1c9p1] Pasywka wroga [130904] — opis] 본체 체력이 60% 이하가 되면, 다음 턴에 패턴이 변경됨\n- '차원 도주' 패시브 비활성화\n- '갇혀버린 차원 탈출' 패시브 비활성화\n- 양팔이 파괴되지 않은 상태면, 일정 턴마다 강력한 스킬을 사용
   źródło: Passives_Abnormality-a1c9p1.json :: dataList[id=130904].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At 60% or less Core HP, gain a new pattern next turn\n- Deactivate "Dimensional Escape" Passive\n- Deactivate "Trapped Dimensional Escape" Passive\n- If neither of its Arms are broken, use a powerful Skill every few turns
   PL: Gdy HP Korpusu spadnie do 60% lub mniej, w następnej turze zmienia się wzorzec\n- Pasywka ‘Ucieczka w Wymiar’ przestaje działać\n- Pasywka ‘Ucieczka z wymiaru, który uwięził’ przestaje działać\n- Jeśli oba ramiona nie są zniszczone, co kilka tur używa potężnej umiejętności

## [a1c9p3] Pasywka wroga: Passives_Abnormality-a1c9p3
- plik gry: `Passives_Abnormality-a1c9p3.json`

4. [[a1c9p3] Pasywka wroga [133102] — opis] 등장 시 정신력 30 회복\n\n공격 스킬 적중 시 부정적인 효과를 부여하고 동시에 긍정적인 효과를 얻으면, 코인 종료 시 정신력 4 회복\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면 다음 턴에 [ResultEnhancement] 1 얻음 (턴당 2회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133102].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [ResultEnhancement]
   znaczenie tagów: [ResultEnhancement] = 위력 증가 / Power Up
   EN: When this unit enters the Encounter, heal 30 SP\n\nOn Hit with Attack Skill: If this unit inflicts negative effect and gains beneficial effect simultaneously, heal 4 SP at Coin End\n- If this unit is at max SP when healing SP with the above effect, gain 1 [ResultEnhancement] next turn (2 times per turn)
   PL: Przy pojawieniu się odzyskuje 30 pkt Poczytalności\n\nGdy umiejętność ataku przy trafieniu nakłada negatywny efekt i jednocześnie daje pozytywny, po monecie odzyskuje 4 pkt Poczytalności\n- Jeśli przy tym odzyskaniu Poczytalność jest maksymalna, zyskuje na następną turę: [ResultEnhancement] 1 (2 razy na turę)
5. [[a1c9p3] Pasywka wroga [133103] — opis] 스킬 종료 시 자신의 스킬로 피해를 줬으면, 대상 하나당 [HumanBoneTheRings] 30, [HumanBloodTheRings] 1 얻음\n- 공격 대상이 사망한 경우, 대상 수에 관계 없이 [HumanBoneTheRings] 30, [HumanBloodTheRings] 1만 얻음
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133103].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [HumanBoneTheRings], [HumanBloodTheRings]
   znaczenie tagów: [HumanBoneTheRings] = 생체 재료(뼈) / Corpus Ingredient (Bones); [HumanBloodTheRings] = 생체 재료(피) / Corpus Ingredient (Blood)
   EN: After using a Skill, gain 30 [HumanBoneTheRings] and 1 [HumanBloodTheRings] for every target damaged by this unit's Skill\n- If an attacked target is defeated, gain 30 [HumanBoneTheRings] and 1 [HumanBloodTheRings]
   PL: Po zakończeniu umiejętności, jeśli zadała nią obrażenia, za każdy cel zyskuje: [HumanBoneTheRings] 30, [HumanBloodTheRings] 1\n- Gdy cel ataku ginie, bez względu na liczbę celów zyskuje tylko: [HumanBoneTheRings] 30, [HumanBloodTheRings] 1
6. [[a1c9p3] Pasywka wroga [133203] — opis] 신체관극이 약지 아비 외 다른 캐릭터에게 처치되면, 아래의 효과가 발동됨\n- 다음 턴에 연결된 캐릭터가 전투에 복귀하고 정신력이 10 미만이면, 정신력이 10이 됨\n- 모든 E.G.O 자원 2개씩 획득
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133203].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If Corpus Theater is destroyed by units other than the Ring Nursefather, activate the following effects:\n- The tethered unit returns to battle next turn; if the unit is at less than 10 SP, heal SP to 10\n- Gain 2 E.G.O Resource for all Affinities
   PL: Jeśli Teatr Ciał zniszczy ktoś inny niż Ojciec Serdecznego Palca, działają poniższe efekty:\n- W następnej turze połączona postać wraca do walki; jeśli jej Poczytalność jest poniżej 10, rośnie do 10\n- Zyskuje po 2 wszystkie zasoby E.G.O
7. [[a1c9p3] Pasywka wroga [133204] — opis] [Combustion]으로 받는 피해가 3배가 됨
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133204].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Combustion]
   znaczenie tagów: [Combustion] = 화상 / Burn
   EN: Take x3 damage from [Combustion]
   PL: Obrażenia otrzymywane od efektu [Combustion] są potrojone
8. [[a1c9p3] Pasywka wroga [133602] — opis] 공격 스킬 적중 시 부정적인 효과를 부여하고 동시에 긍정적인 효과를 얻으면, 코인 종료 시 정신력 4 회복\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면 다음 턴에 [Agility] 1 얻음 (턴당 2회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=133602].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [Agility]
   znaczenie tagów: [Agility] = 신속 / Haste
   EN: On Hit with Attack Skills: If this unit inflicts negative effect and gains positive effect simultaneously, heal 4 SP at Coin End\n- If this unit is at max SP when healing SP with the above effect, gain 1 [Agility] next turn (2 times per turn)
   PL: Gdy umiejętność ataku przy trafieniu nakłada negatywny efekt i jednocześnie daje pozytywny, po monecie odzyskuje 4 pkt Poczytalności\n- Jeśli przy tym odzyskaniu Poczytalność jest maksymalna, zyskuje na następną turę: [Agility] 1 (2 razy na turę)
9. [[a1c9p3] Pasywka wroga [134502] — opis] 공격 스킬 적중 시 부정적인 효과를 부여하고 동시에 긍정적인 효과를 얻으면, 코인 종료 시 정신력 4 회복\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면 다음 턴에 [ResultEnhancement] 1 얻음 (턴당 2회)
   źródło: Passives_Abnormality-a1c9p3.json :: dataList[id=134502].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n, [ResultEnhancement]
   znaczenie tagów: [ResultEnhancement] = 위력 증가 / Power Up
   EN: On Hit with Attack Skills: If this unit inflicts negative effect and gains positive effect simultaneously, heal 4 SP at Coin End\n- If this unit is at max SP when healing SP with the above effect, gain 1 [ResultEnhancement] next turn (2 times per turn)
   PL: Gdy umiejętność ataku przy trafieniu nakłada negatywny efekt i jednocześnie daje pozytywny, po monecie odzyskuje 4 pkt Poczytalności\n- Jeśli przy tym odzyskaniu Poczytalność jest maksymalna, zyskuje na następną turę: [ResultEnhancement] 1 (2 razy na turę)

## [cultivation] Umiejętności wrogów / Anomalii — Skills_Abnormality-cultivation
- grupa rozdziału/trybu: `cultivation` · plik: `Skills_Abnormality-cultivation.json`

10. [Umiejętność wroga [124707] (ulepszenie 1) — opis] [Vibration] 위력이 가장 적은 적을 타겟팅 함\n[WhenUse] 대상에게 [Vibration]이 없으면, 기본 위력 -5\n[WhenUse] 대상의 [Vibration] 2당 기본 위력 +1 (최대 5)\n[BeforeAttack] 대상에게 [Vibration]이 없으면, 피해량 90% 감소\n[DefeatDuel] 기본 위력 4 감소\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [Vibration], [WhenUse], [BeforeAttack], [DefeatDuel]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [WhenUse] = [사용시] / [On Use]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes the target with the least [Vibration] Potency\n[WhenUse] If target does not have [Vibration], Base Power -5\n[WhenUse] Base Power +1 for every 2 [Vibration] on target (max 5)\n[BeforeAttack] If target does not have [Vibration], deal -90% damage\n[DefeatDuel] Base Power -4\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Atakuje wroga z najniższą mocą efektu [Vibration]\n[WhenUse] Jeśli cel nie ma efektu [Vibration]: moc bazowa -5\n[WhenUse] Moc bazowa +1 za każde 2 punkty efektu [Vibration] celu (maks. 5)\n[BeforeAttack] Jeśli cel nie ma efektu [Vibration]: obrażenia -90%\n[DefeatDuel] Moc bazowa -4\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
11. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Burst] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] (licznik +2)
12. [Umiejętność wroga [9102605] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Burst] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] (licznik +3)

## [cultivation] Umiejętności wrogów / Anomalii — Skills_Enemy-cultivation
- grupa rozdziału/trybu: `cultivation` · plik: `Skills_Enemy-cultivation.json`

13. [Umiejętność wroga [9021503] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [BurstPoison] 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021503].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Inflict [BurstPoison]
   PL: [OnSucceedAttack] Nakłada: [BurstPoison]
14. [Umiejętność wroga [9021603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [BurstPoison] 부여 (스킬당 1회)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Inflict [BurstPoison] (once per Skill)
   PL: [OnSucceedAttack] Nakłada: [BurstPoison] (1 raz na umiejętność)
15. [Umiejętność wroga [9102302] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 8 당 코인 위력 +1 (최대 3)\n[BeforeAttack] 자신에게 [SnakeStance]이 있으면, 공격 가중치 2 증가\n- [WideAreaRampage] 스킬이 됨.\n- 같은 대상을 공격했을 경우, 대상의 [Burst] 횟수가 1 이하면, [Burst] 횟수 1 증가, [BurstPoison] 1 소모\n[WinDuel] 모든 대상에게 [Burst] 횟수 1 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102302].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath], [Burst], [BeforeAttack], [SnakeStance], [WideAreaRampage], [BurstPoison], [WinDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise; [Burst] = 파열 / Rupture; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [SnakeStance] = 사완 / Serpent Arm; [WideAreaRampage] = 광역 난사 / Unfocused Volley; [BurstPoison] = 주살【독】 / Deathrite【Venom】; [WinDuel] = [합 승리시] / [Clash Win]
   EN: [WhenUse] Coin Power +1 for every 8 ([Breath] on self + [Burst] on target) (max 3)\n[BeforeAttack] If this unit has [SnakeStance], gain +2 Atk Weight\n- Becomes a [WideAreaRampage] Skill\n- When attacking the same target, if target has 2 or fewer [Burst] Count, inflict +1 [Burst] Count and consume 1 [BurstPoison]\n[WinDuel] Inflict +1 [Burst] Count on all targets
   PL: [WhenUse] Moc monety +1 za każde 8 punktów sumy mocy [Breath] na sobie i mocy [Burst] celu (maks. 3)\n[BeforeAttack] Jeśli ma efekt [SnakeStance], waga ataku +2\n- Staje się umiejętnością [WideAreaRampage].\n- Przy ataku na ten sam cel, jeśli [Burst] celu ma licznik 1 lub mniej, [Burst] (licznik +1) i zużywa: [BurstPoison] 1\n[WinDuel] Nakłada na wszystkie cele: [Burst] (licznik +1)
16. [Umiejętność wroga [9102303] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 자신에게 [SnakeStance]이 있으면, [BurstPoison] 5 소모
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SnakeStance], [BurstPoison]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SnakeStance] = 사완 / Serpent Arm; [BurstPoison] = 주살【독】 / Deathrite【Venom】
   EN: [OnSucceedAttack] Consume 5 [BurstPoison] for every [SnakeStance] on self (once per turn)
   PL: [OnSucceedAttack] Jeśli ma efekt [SnakeStance], zużywa: [BurstPoison] 5
17. [Umiejętność wroga [9102303] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] [BurstPoison] 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102303].levelList[level=1].coinlist[#0].coindescs[#3].desc
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [cultivation] Pasywka wroga: Passives_Abnormality-cultivation
- plik gry: `Passives_Abnormality-cultivation.json`

18. [[cultivation] Pasywka wroga [124703] — opis] 자신에게 [LegStrengthHorse]가 있으면, [Vibration]이 없는 대상에게 [VibrationExplosion] 효과가 있는 코인 적중시 [ReboundWei] 1 획득 ([ReboundWei]이 최댓값이라면 획득하지 않음)\n\n턴 종료 시 자신의 [ReboundWei]이 최댓값이라면 전부 소모하고 [LegStrengthHorse]1 감소
   źródło: Passives_Abnormality-cultivation.json :: dataList[id=124703].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n, [LegStrengthHorse], [Vibration], [VibrationExplosion], [ReboundWei]
   znaczenie tagów: [LegStrengthHorse] = 각력【오】 / Strider【Wu】; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [ReboundWei] = 반동 / Recoiling
   EN: If this unit has [LegStrengthHorse], gain 1 [ReboundWei] when hitting with a Skill that triggers [VibrationExplosion] against targets without [Vibration] (does not gain any [ReboundWei] if its Stack is already maxed)\n\nTurn End: if this unit's [ReboundWei] Stack is maxed, consume all of it; then, lose 1 [LegStrengthHorse]
   PL: Jeśli ma efekt [LegStrengthHorse], przy trafieniu celu bez efektu [Vibration] monetą z efektem [VibrationExplosion] zyskuje: [ReboundWei] 1 (nie zyskuje, gdy [ReboundWei] ma wartość maksymalną)\n\nJeśli na koniec tury [ReboundWei] na sobie ma wartość maksymalną, zużywa go w całości, a [LegStrengthHorse] -1

## [cultivation] Pasywka wroga: Passives_Enemy-cultivation
- plik gry: `Passives_Enemy-cultivation.json`

19. [[cultivation] Pasywka wroga [9102602] — opis] 스테이지 입장 시, 수업으로 얻는 지/용/인의 합에 비례하여 [StudyStatSinclair] 획득\n\n가시춘에게 받는 피해량 -(자신의 잃은 체력 비율)% (최소 -80%)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102602].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [StudyStatSinclair]
   znaczenie tagów: [StudyStatSinclair] = 알에서 나오기 위한 몸부림 / Thrashing to Hatch
   EN: Upon entering the Stage, gain [StudyStatSinclair] based on the sum of Zhi, Yong, and Ren gained from classes\n\nTake -(missing HP percentage on self)% damage from Jia Xichun (min -80%)
   PL: Przy wejściu na etap zyskuje [StudyStatSinclair] proporcjonalnie do sumy Mądrości, Odwagi i Dobroci zdobytych na lekcjach\n\nObrażenia otrzymywane od Jia Xichun -(procent utraconego HP)% (minimum -80%)
20. [[cultivation] Pasywka wroga [9102603] — opis] 흐트러짐 상태가 되면, 아래 효과 발동\n- 이번 턴에 체력 피해를 받지 않음\n- 자신의 해제 가능한 부정적인 효과 전부 제거\n- 해당 턴을 종료함\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제하고 [StudySignSinclair] 획득(전투 당 1회)\n- 이후 모든 스킬 사용 시, 파괴 불가 코인으로 변경됨
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102603].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n, [StudySignSinclair]
   znaczenie tagów: [StudySignSinclair] = 어느 표지 / A Sign
   EN: When Staggered, activate the following effects\n- Does not take HP damage for this turn\n- Remove all removable negative effect on self\n- End the turn\n\nTurn Start: if this unit is Staggered, recover from Stagger; then, gain [StudySignSinclair] (once per Encounter)\n- Every Skill used after this activates becomes Unbreakable Coins
   PL: Po wpadnięciu w przełamanie:\n- W tej turze nie otrzymuje obrażeń HP\n- Usuwa wszystkie swoje usuwalne negatywne efekty\n- Kończy tę turę\n\nNa początku tury w stanie przełamania wychodzi z niego i zyskuje efekt [StudySignSinclair] (1 raz na walkę)\n- Od tej chwili każda używana umiejętność ma Niezniszczalne Monety

## [mr8] Pasywka wroga: Passives_Abnormality-mr8
- plik gry: `Passives_Abnormality-mr8.json`

21. [[mr8] Pasywka wroga [160301] — nazwa] 관찰
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160301].name
   limit: do 40 znaków
   EN: Observation
   PL: Obserwacja
22. [[mr8] Pasywka wroga [160301] — opis] 스테이지에 첫 등장 시, 모든 적에게 [ObservedPerson] 1을 부여하고\n[ObservedPerson]가 적용된 인원 수만큼 [Breath] 위력을 얻고 [Breath] 횟수 증가\n\n턴 시작 시, [ObservedPerson]를 보유하지 않은 대상에게 [ObservedPerson] 1 부여\n\n대상의 [ObservedPerson] 10당 스킬로 부여하는 [Vibration] 위력, [Vibration] 횟수 부여량 +1 (최대 3)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160301].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n, [ObservedPerson], [Breath], [Vibration]
   znaczenie tagów: [ObservedPerson] = 피관찰자 / Subject of Observation; [Breath] = 호흡 / Poise; [Vibration] = 진동 / Tremor
   EN: Upon entering the Encounter for the first time, apply 1 [ObservedPerson] on all enemies; then, gain [Breath] Potency and Count equal to the number of units with [ObservedPerson]\n\nTurn Start: Apply 1 [ObservedPerson] against targets without [ObservedPerson]\n\nFor every 10 [ObservedPerson] on the target, inflict +1 more [Vibration] Potency and Count with this unit's Skills (max 3)
   PL: Na początku etapu nakłada na wszystkich wrogów: [ObservedPerson] 1,\nzyskuje moc efektu [Breath] równą liczbie osób z efektem [ObservedPerson] i zwiększa licznik efektu [Breath]\n\nNa początku tury nakłada na cele bez efektu [ObservedPerson]: [ObservedPerson] 1\n\nZa każde 10 punktów efektu [ObservedPerson] celu nakładana umiejętnościami moc i licznik efektu [Vibration] +1 (maks. 3)
23. [[mr8] Pasywka wroga [160302] — nazwa] 적응
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160302].name
   limit: do 40 znaków
   EN: Adaptation
   PL: Adaptacja
24. [[mr8] Pasywka wroga [160302] — opis] 자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 횟수 1 추가로 얻음\n\n<color=#ff9000><mark=#ff000040><b><u>턴 시작 시, 직전 턴에 자신에게 가장 많은 피해를 입힌 수감자에게 [ResultReduction] 3, [ObservedPerson] 5 부여\n- 대상의 [ObservedPerson]가 30이면, 대신 [ResultReduction] 5 부여</u></b></mark></color>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160302].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: <color=#ff9000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Breath], [ObservedPerson], [ResultReduction]
   znaczenie tagów: [Breath] = 호흡 / Poise; [ObservedPerson] = 피관찰자 / Subject of Observation; [ResultReduction] = 위력 감소 / Power Down
   EN: Gain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit\n\nGain +1 [Breath] Count every time this unit takes damage from a Sinner's Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken\n\n<color=#ff9000><mark=#ff000040><b><u>Turn Start: Inflict 3 [ResultReduction] and 5 [ObservedPerson] to the Sinner who dealt the most damage to this unit in the previous turn\n- If the target has 30 [ObservedPerson], inflict 5 [ResultReduction] instead</u></b></mark></color>
   PL: Zawsze gdy zadaje obrażenia efektem własnej umiejętności ataku, zyskuje: [Breath] (moc 1) (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15, zyskuje dodatkowo: [Breath] (moc 1)\n\nZawsze gdy otrzymuje obrażenia od efektu umiejętności ataku Grzesznika, zyskuje: [Breath] (licznik +1) (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15, zyskuje dodatkowo: [Breath] (licznik +1)\n\n<color=#ff9000><mark=#ff000040><b><u>Na początku tury nakłada na Grzesznika, który w poprzedniej turze zadał jej najwięcej obrażeń: [ResultReduction] 3, [ObservedPerson] 5\n- Jeśli [ObservedPerson] celu wynosi 30, zamiast tego nakłada: [ResultReduction] 5</u></b></mark></color>
25. [[mr8] Pasywka wroga [160303] — nazwa] 방어기제
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160303].name
   limit: do 40 znaków
   EN: Defense Mechanism
   PL: Mechanizm obronny
26. [[mr8] Pasywka wroga [160303] — opis] 턴 시작 시, <color=#ff9000><mark=#ff000040><b><u>잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 25%를 초과하여 얻을 수 없음)</u></b></mark></color>\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160303].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: <color=#ff9000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Combustion], [Burst], [DefenseDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: Turn Start: <color=#ff9000><mark=#ff000040><b><u>Gain Shield equal to 30% of missing HP (Shield HP cannot exceed 25% of the max HP)</u></b></mark></color>\n- If this unit has [Combustion], lose ([Combustion] Count x 1.5)% Shield HP\n- Shield takes +100% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 1 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 5)
   PL: Na początku tury <color=#ff9000><mark=#ff000040><b><u>zyskuje Tarczę równą 30% utraconego HP (nie więcej niż 25% maks. HP)</u></b></mark></color>\n- Przy efekcie [Combustion] wartość Tarczy mocno spada: o (licznik efektu [Combustion] x 1,5)%\n- Tarcza otrzymuje dodatkowe 100% obrażeń od efektu [Burst]\n\nJeśli na koniec tury Tarcza z tego efektu została zniszczona, do końca tej walki na początku tury zyskuje: [DefenseDown] 1, proporcjonalnie do liczby zniszczeń (maks. 5)
27. [[mr8] Pasywka wroga [160304] — nazwa] 확증편향
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160304].name
   limit: do 40 znaków
   EN: Confirmation Bias
   PL: Efekt potwierdzenia
28. [[mr8] Pasywka wroga [160304] — opis] 턴 종료 시, <color=#ff9000><mark=#ff000040><b><u>수감자의 정신력을 10만큼 빼앗음</u></b></mark></color> (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음\n(호엔하임이 패닉 상태에서는 발동하지 않음)\n\n<color=#ff9000><mark=#ff000040><b><u>자신의 정신력이 15 미만으로 내려가지 않음</u></b></mark></color>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160304].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: <color=#ff9000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n
   EN: Turn End: <color=#ff9000><mark=#ff000040><b><u>Siphon 10 SP from Sinners</u></b></mark></color> (max 3 Sinners in descending order of SP; does not apply cumulatively on the same target)\n(Does not activate if Hohenheim is Panicked)\n\n<color=#ff9000><mark=#ff000040><b><u>This unit's SP does not drop below 15</u></b></mark></color>
   PL: Na koniec tury <color=#ff9000><mark=#ff000040><b><u>odbiera Grzesznikom po 10 pkt Poczytalności</u></b></mark></color> (maks. 3; od najwyższej; bez kumulacji)\n(nie w panice Hohenheima)\n\n<color=#ff9000><mark=#ff000040><b><u>Poczytalność min. 15</u></b></mark></color>
29. [[mr8] Pasywka wroga [160305] — nazwa] 가설 정립
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160305].name
   limit: do 40 znaków
   EN: Establish Hypothesis
   PL: Postawienie hipotezy
30. [[mr8] Pasywka wroga [160305] — opis] 세 번째 턴이 되면 패턴이 변경되어 강력한 스킬을 사용할 준비를 시작함.\n이후에는 턴 종료 시 [Breath] 횟수가 30 이상이 되었을 때, 위 효과가 발동\n\n강력한 스킬 준비 단계 동안 체력 피해를 입지 않았으면, 해당 스킬의 파괴력이 크게 증가함 (보호막 피해는 적용되지 않음)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160305].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n, [Breath]
   znaczenie tagów: [Breath] = 호흡 / Poise
   EN: On Turn 3: Gains a new pattern and prepares to use a powerful Skill.\nAfter Turn 3 is over: The above effect activates when this unit has 30+ [Breath] Count at Turn End\n\nIf this unit did not take any HP damage during the preparation period before using the powerful Skill, greatly enhance the Skill (does not count damages taken by Shield HP)
   PL: W trzeciej turze wzorzec się zmienia i zaczynają się przygotowania do potężnej umiejętności.\nPotem powyższy efekt aktywuje się, gdy na koniec tury [Breath] ma licznik co najmniej 30\n\nJeśli w fazie przygotowań do potężnej umiejętności nie otrzyma obrażeń HP, niszczycielska siła tej umiejętności mocno rośnie (obrażenia Tarczy się nie liczą)
31. [[mr8] Pasywka wroga [160306] — nazwa] 부적응
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160306].name
   limit: do 40 znaków
   EN: Maladaptation
   PL: Nieprzystosowanie
32. [[mr8] Pasywka wroga [160306] — opis] 선택지에 의하여 약화된 경우, 「적응」 패시브가 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160306].desc
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: \n, [Breath], [ObservedPerson]
   znaczenie tagów: [Breath] = 호흡 / Poise; [ObservedPerson] = 피관찰자 / Subject of Observation
   EN: When weakened due to a Choice Event, this Passive replaces 「Adaptation」\n\nGain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit; however, reduce the target's [ObservedPerson] by 3\n\nGain +1 [Breath] Count every time this unit takes damage from a Sinner's Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken; however, reduce the target's [ObservedPerson] by 3\n\nCritical damage does not increase or decrease
   PL: Przy osłabieniu przez wybór pasywka ‘Adaptacja’ działa w zmienionej postaci:\n\nZa każdym razem, gdy zadaje obrażenia efektem własnej umiejętności ataku, zyskuje: [Breath] (moc 1) (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15, kosztem 3 punktów efektu [ObservedPerson] celu zyskuje dodatkowo: [Breath] (moc 1)\n\nZa każdym razem, gdy otrzymuje obrażenia od efektu umiejętności ataku Grzesznika, zyskuje: [Breath] (licznik +1) (maks. 15 na turę)\n- Jeśli [ObservedPerson] celu wynosi co najmniej 15, kosztem 3 punktów efektu [ObservedPerson] celu zyskuje dodatkowo: [Breath] (licznik +1)\n\nObrażenia krytyczne nie rosną ani nie maleją
33. [[mr8] Pasywka wroga [160307] — nazwa] 엉성한 방어기제
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160307].name
   limit: do 40 znaków
   EN: Inadequate Defense Mechanism
   PL: Nieudolny mechanizm obronny
34. [[mr8] Pasywka wroga [160307] — opis] 선택지에 의하여 약화된 경우, 「방어기제」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, 잃은 체력의 15%만큼 보호막을 얻음 (최대 체력의 5%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 2)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 150% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 2 얻음 (최대 10)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160307].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Burst], [DefenseDown]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Burst] = 파열 / Rupture; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: When weakened due to a Choice Event, this Passive replaces 「Defense Mechanism」\n\nTurn Start: Gain Shield equal to 15% of missing HP (Shield HP cannot exceed 5% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 2)% Shield HP\n- Shield takes +150% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 2 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 10)
   PL: Przy osłabieniu przez wybór pasywka ‘Mechanizm Obronny’ działa w zmienionej postaci:\n\nNa początku tury zyskuje Tarczę równą 15% utraconego HP (nie więcej niż 5% maks. HP)\n- Przy efekcie [Combustion] wartość Tarczy mocno spada: o (licznik efektu [Combustion] x 2)%\n- Tarcza otrzymuje dodatkowe 150% obrażeń od efektu [Burst]\n\nJeśli na koniec tury Tarcza z tego efektu została zniszczona, do końca tej walki na początku tury zyskuje: [DefenseDown] 2, proporcjonalnie do liczby zniszczeń (maks. 10)
35. [[mr8] Pasywka wroga [160308] — nazwa] 자기 의심
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160308].name
   limit: do 40 znaków
   EN: Self-doubt
   PL: Zwątpienie w siebie
36. [[mr8] Pasywka wroga [160308] — opis] 선택지에 의하여 약화된 경우, 「확증편향」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, <color=#ff9000><mark=#ff000040><b><u>[Vulnerable] 3 얻고</u></b></mark></color> 자신의 정신력이 15만큼 감소\n턴 종료 시, 자신보다 정신력이 높은 대상의 정신력을 5만큼 빼앗음 (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음)\n(호엔하임이 패닉 상태에서는 발동하지 않음)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160308].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: <color=#ff9000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: When weakened due to a Choice Event, this Passive replaces 「Confirmation Bias」\n\nTurn Start: <color=#ff9000><mark=#ff000040><b><u>Gain 3 [Vulnerable]</u></b></mark></color> and lose 15 SP\nTurn End: Siphon 5 SP from targets with higher SP than this unit (max 3 targets; in descending order of SP; cannot stack on the same target)\n(Does not activate if Hohenheim is Panicked)
   PL: Przy osłabieniu przez wybór pasywka ‘Efekt Potwierdzenia’ działa inaczej:\n\nNa początku tury <color=#ff9000><mark=#ff000040><b><u>zyskuje: [Vulnerable] 3</u></b></mark></color>, a własna Poczytalność -15\nNa koniec tury odbiera po 5 pkt Poczytalności celom o Poczytalności wyższej niż własna (maks. 3; od najwyższej; bez kumulacji na tym samym celu)\n(nie działa, gdy Hohenheim jest w panice)
37. [[mr8] Pasywka wroga [160309] — nazwa] 적응
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160309].name
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [[mr8] Pasywka wroga [160309] — opis] 자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 횟수 1 추가로 얻음\n\n<color=#ff9000><mark=#ff000040><b><u>턴 시작 시, 직전 턴에 자신에게 가장 많은 피해를 입힌 수감자에게 [ResultReduction] 3, [ObservedPerson] 5 부여\n- 대상의 [ObservedPerson]가 30이면, 대신 [ResultReduction] 5 부여</u></b></mark></color>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160309].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [[mr8] Pasywka wroga [160310] — nazwa] 방어기제
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160310].name
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [[mr8] Pasywka wroga [160310] — opis] 턴 시작 시, <color=#ff9000><mark=#ff000040><b><u>잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 25%를 초과하여 얻을 수 없음)</u></b></mark></color>\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160310].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [[mr8] Pasywka wroga [160311] — nazwa] 부적응
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160311].name
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [[mr8] Pasywka wroga [160311] — opis] 선택지에 의하여 약화된 경우, 「적응」 패시브가 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160311].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [[mr8] Pasywka wroga [160312] — nazwa] 패닉 변경 불가
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160312].name
   limit: do 40 znaków
   EN: Fixed Panic
   PL: Stała Panika
44. [[mr8] Pasywka wroga [160312] — opis] [PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160312].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n, [PanicChangeLock]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic
   EN: Apply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, raise SP to 45
   PL: Działa efekt [PanicChangeLock]; jeśli na koniec tury jest w panice, Poczytalność zmienia się na 45
45. [[mr8] Pasywka wroga [160601] — nazwa] 술래잡기 시작이야
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160601].name
   limit: do 40 znaków
   EN: Let's Play Tag! Here I Go!
   PL: Gramy w berka! Gonię!
46. [[mr8] Pasywka wroga [160601] — opis] 턴 시작 시 전장에 [TagGameBuff]가 없으면, 아래 우선 순위에 따라 질투 죄종 1/2/3명에게 [TagGameBuff] 3 부여함 (효과가 발동할 때마다 [TagGameBuff]를 부여하는 인원 수가 늘어남, 순위 내에서는 랜덤 적용됨)\n  • 1순위: 뫼르소, 돈키호테, 싱클레어\n  • 2순위: 히스클리프, 이스마엘\n  • 3순위: 오티스\n\n<color=#ff9000><mark=#ff000040><b><u>[TagGameBuff]인 질투 죄종이 살아있는 상태에서 [TagGameBuff]가 소멸하면</u></b></mark></color>, 아래 효과 발동\n- 모든 수감자가 각자 최대 체력의 40%만큼 체력 피해를 입음 (이 효과로 흐트러짐 가능, 사망 가능)\n- 침식/패닉이 가능한 무작위 수감자 1명의 정신력이 -45로 강제 변경됨\n\n[TagGameBuff]인 질투 죄종이 수감자에 의해 사망했으면, 처치한 수감자는 이번 전투 동안 [ResultEnhancement] 1 얻음 (스킬당 1회, 이 효과는 누적됨)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160601].desc
   limit: do 1170 znaków
   tokeny: zachowaj dokładnie: <color=#ff9000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [TagGameBuff], [ResultEnhancement]
   znaczenie tagów: [TagGameBuff] = 술래 / "It"; [ResultEnhancement] = 위력 증가 / Power Up
   EN: Turn Start: If there are no [TagGameBuff]s on the field, 1/2/3 Peccatulum Invidiae gain 3 [TagGameBuff] based on the following priority (the number of units receiving this effect increases every time this effect activates; application of the effect is randomized within priority):\n  • 1st Priority: Meursault, Don Quixote, Sinclair\n  • 2nd Priority: Heathcliff, Ishmael\n  • 3rd Priority: Outis\n\n<color=#ff9000><mark=#ff000040><b><u>If the [TagGameBuff] effect expires while the Peccatulum Invidiae that had the [TagGameBuff] effect is alive,</u></b></mark></color> activate the following effects:\n- All Sinners take fixed damage equal to 40% HP each (can be killed or Staggered by this effect)\n- Reduce SP to -45 for a random Sinner who can enter <noparse>E.G.O Corrosion</noparse> or Panic\n\nIf the Peccatulum Invidiae that has the [TagGameBuff] effect is killed by a Sinner, the said Sinner gains 1 [ResultEnhancement] for the rest of this Encounter (once per Skill; this effect can be gained cumulatively)
   PL: Jeśli na początku tury na polu walki nie ma [TagGameBuff], nakłada według poniższych priorytetów na 1/2/3 Peccatulum Invidiae: [TagGameBuff] 3 (z każdą aktywacją rośnie liczba obdarowanych; w obrębie priorytetu losowo)\n · Priorytet 1: Meursault, Don Quixote, Sinclair\n · Priorytet 2: Heathcliff, Ishmael\n · Priorytet 3: Outis\n\n<color=#ff9000><mark=#ff000040><b><u>Gdy efekt [TagGameBuff] wygaśnie, choć Peccatulum Invidiae, który go miał, nadal żyje</u></b></mark></color>:\n- Wszyscy Grzesznicy otrzymują obrażenia HP równe 40% swojego maks. HP (może to przełamać lub zabić)\n- Poczytalność 1 losowego Grzesznika zdolnego do korozji/paniki zmienia się na -45\n\nGdy Peccatulum Invidiae z efektem [TagGameBuff] zginie z rąk Grzesznika, zabójca zyskuje na czas tej walki: [ResultEnhancement] 1 (1 raz na umiejętność, kumuluje się)
47. [[mr8] Pasywka wroga [160602] — nazwa] 놀아줄래? 놀아줄래? 놀아줄래?
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160602].name
   limit: do 60 znaków
   EN: Will You Play? Will You Play? Will You Play?
   PL: Pobawisz się? Pobawisz się? Pobawisz się?
48. [[mr8] Pasywka wroga [160602] — opis] 턴 종료 시 살아있는 아군이 자신만 있거나 본체 체력이 50%이하면, 다음 턴에 ‘영원히 같이 놀자~!’를 사용함 (전투당 1회)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160602].desc
   limit: do 190 znaków
   EN: Turn End: If this unit is the only surviving ally, or if the Core is at 50%- HP, use "Let's Play Together Forever~!" next turn (once per Encounter)
   PL: Jeśli na koniec tury z żywych sojuszników została tylko ta jednostka lub HP Korpusu wynosi 50% lub mniej, w następnej turze używa ‘Bawmy się razem na zawsze~!’ (1 raz na walkę)
49. [[mr8] Pasywka wroga [160603] — nazwa] 끝나버린 놀이
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160603].name
   limit: do 40 znaków
   EN: No More Playtime
   PL: Koniec zabawy
50. [[mr8] Pasywka wroga [160603] — opis] 턴 시작 시 인형 부위가 <color=#ff9000><mark=#ff000040><b><u>자신을 제외한 질투 죄종 수만큼 [Protection]를 얻음</u></b></mark></color>\n\n인형 부위가 파괴되면 놀아줄래와 남은 질투 죄종이 사망함
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160603].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: <color=#ff9000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Protection]
   znaczenie tagów: [Protection] = 보호 / Protection
   EN: Turn Start: The "Stuffed Toy" Part <color=#ff9000><mark=#ff000040><b><u>gains [Protection] equal to the number of Peccatulum Invidiae excluding this unit</u></b></mark></color>\n\nWhen the "Stuffed Toy" Part is destroyed, Will You Play? and remaining Peccatulum Invidiae are killed
   PL: Na początku tury część Pluszak <color=#ff9000><mark=#ff000040><b><u>zyskuje: [Protection] równą liczbie Peccatulum Invidiae (poza sobą)</u></b></mark></color>\n\nPo zniszczeniu części Pluszak giną: Pobawisz się ze mną? i pozostałe Peccatulum Invidiae
51. [[mr8] Pasywka wroga [160604] — nazwa] 애착 인형
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160604].name
   limit: do 40 znaków
   EN: Attachment Plushie
   PL: Ukochana przytulanka
52. [[mr8] Pasywka wroga [160604] — opis] <color=#ff9000><mark=#ff000040><b><u>몸통 부위가 받는 체력 피해는 0으로 고정됨</u></b></mark></color>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160604].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff9000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>
   EN: <color=#ff9000><mark=#ff000040><b><u>HP damage taken by the Core is fixed at 0</u></b></mark></color>
   PL: <color=#ff9000><mark=#ff000040><b><u>Obrażenia HP otrzymywane przez część Tułów zawsze wynoszą 0</u></b></mark></color>
53. [[mr8] Pasywka wroga [160701] — nazwa] 억제된 힘
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160701].name
   limit: do 40 znaków
   EN: Suppressed Might
   PL: Stłumiona Moc
54. [[mr8] Pasywka wroga [160701] — opis] 스테이지 등장 시 [MiddleFingerLeashBuff] 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=160701].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [MiddleFingerLeashBuff]
   znaczenie tagów: [MiddleFingerLeashBuff] = 억제된 힘 / Suppressed Might
   EN: Upon entering the Encounter, gain [MiddleFingerLeashBuff]
   PL: Przy wejściu na etap zyskuje: [MiddleFingerLeashBuff]
55. [[mr8] Pasywka wroga [162101] — nazwa] 일첨지명[一櫼之命]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162101].name
   limit: do 50 znaków
   EN: Life Hanging on a Wedge [一櫼之命]
   PL: Życie zawieszone na klinie
56. [[mr8] Pasywka wroga [162101] — opis] 스테이지 시작 시 [YesdragonSelfRefraction] 3 얻음\n턴 종료 시 다음 턴에 [YesdragonSelfRefraction] 1 얻음\n‘진노’ 패시브가 발동할 때마다 얻는 [YesdragonSelfRefraction] 1 씩 증가
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162101].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n, [YesdragonSelfRefraction]
   znaczenie tagów: [YesdragonSelfRefraction] = 매화침[埋花針] / Flower-burying Pin [埋花針]
   EN: Encounter Start: Gain 3 [YesdragonSelfRefraction]\nTurn End: Gain 1 [YesdragonSelfRefraction] next turn\nGain +1 more [YesdragonSelfRefraction] from this effect every time the "Thundering Wrath" Passive triggers
   PL: Na początku etapu zyskuje: [YesdragonSelfRefraction] 3\nNa koniec tury zyskuje na następną turę: [YesdragonSelfRefraction] 1\nKażda aktywacja pasywki ‘Grzmiący Gniew’ zwiększa zyskiwaną tak wartość efektu [YesdragonSelfRefraction] o 1
57. [[mr8] Pasywka wroga [162102] — nazwa] 진노[震怒]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162102].name
   limit: do 40 znaków
   EN: Thundering Wrath [震怒]
   PL: Grzmiący gniew
58. [[mr8] Pasywka wroga [162102] — opis] 역린 부위가 자신을 메인 타겟 대상으로 한 스킬 피해만 받으며, 그 외의 피해를 받지 않음\n역린 부위 피격 시 다음 턴 스킬 슬롯에서 역린 부위가 사라지며, ‘역린지화’ 스킬로 소모한 [YesdragonSelfRefraction] 수치 1당, [AttackUp] 1, [DefenseDown] 1 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162102].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [YesdragonSelfRefraction], [AttackUp], [DefenseDown]
   znaczenie tagów: [YesdragonSelfRefraction] = 매화침[埋花針] / Flower-burying Pin [埋花針]; [AttackUp] = 공격 레벨 증가 / Offense Level Up; [DefenseDown] = 방어 레벨 감소 / Defense Level Down
   EN: The Inverted Scale Part takes damage only from Skills that it is the main target of; does not take damage from any other sources\nWhen the Inverted Scale Part is hit, remove the Inverted Scale Part from the Skill Slots next turn; gain 1 [AttackUp] and 1 [DefenseDown] for every [YesdragonSelfRefraction] Stack consumed by the "Wrath of the Inverted Scale" Skill
   PL: Część Odwrócona Łuska otrzymuje obrażenia tylko od umiejętności, których jest głównym celem; inne obrażenia jej nie dotyczą\nPo przyjęciu ciosu przez część Odwrócona Łuska znika ona w następnej turze ze slotów umiejętności, a za każdy punkt efektu [YesdragonSelfRefraction] zużytego umiejętnością ‘Klęska Odwróconej Łuski’ zyskuje: [AttackUp] 1, [DefenseDown] 1
59. [[mr8] Pasywka wroga [162104] — nazwa] 용의 비늘
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162104].name
   limit: do 40 znaków
   EN: Dragon's Scale
   PL: Smocza łuska
60. [[mr8] Pasywka wroga [162104] — opis] [Agility]과 [Binding]에 영향 받지 않음.\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 흐트러짐 손상 피해량 -50%
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162104].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [Agility], [Binding], [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [Agility] = 신속 / Haste; [Binding] = 속박 / Bind; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: Unaffected by [Agility] and [Binding]\nTake -50% HP damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]; -50% to Stagger Threshold raised by [Vibration]
   PL: Nie działają na tę jednostkę: [Agility], [Binding].\nObrażenia HP i przełamania otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50%
61. [[mr8] Pasywka wroga [162105] — nazwa] 오를 수 없는 하늘
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162105].name
   limit: do 40 znaków
   EN: The Unreachable Heavens
   PL: Nieosiągalne niebiosa
62. [[mr8] Pasywka wroga [162105] — opis] 스테이지 시작 시 머리 부위가 최대 체력의 100% 만큼 보호막을 얻음\n턴 종료 시 보호막이 사라지지 않음\n보호막이 파괴되면 페이즈가 변경됨
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162105].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Encounter Start: The Head Part gains Shield equal to 100% of this unit's max HP\nDoes not lose Shield at Turn End\nWhen the Shield is broken, enter a new phase
   PL: Na początku etapu część Głowa zyskuje Tarczę równą 100% maks. HP\nTarcza nie znika na koniec tury\nRozbicie Tarczy zmienia fazę
63. [[mr8] Pasywka wroga [162201] — nazwa] 더럽혀진 몸
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162201].name
   limit: do 40 znaków
   EN: Tarnished Body
   PL: Splugawione ciało
64. [[mr8] Pasywka wroga [162201] — opis] 모든 부위가 부위 파괴 가능 및 적출 불가 상태로 변경됨\n파괴된 부위는 3턴 뒤 최대 체력의 30%로 <noparse>재생</noparse>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162201].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>, \n
   EN: All Parts become Breakable and Unseverable\nBroken Parts regenerate in 3 turns with 30% HP
   PL: Części można zniszczyć, lecz nie wyłuskać\nZniszczona część <noparse>odrasta</noparse> po 3 turach z 30% maks. HP
65. [[mr8] Pasywka wroga [162202] — nazwa] 일첨지명[一櫼之命]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162202].name
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [[mr8] Pasywka wroga [162202] — opis] <noparse>매화첨</noparse> 부위가 파괴되지 않는 동안, 사망하지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162202].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <noparse>, </noparse>
   EN: Cannot be killed as long as the <noparse>Flower-burying Wedge</noparse> Part isn't broken
   PL: Nie ginie, dopóki część <noparse>Klin Grzebiący Kwiaty</noparse> nie jest zniszczona
67. [[mr8] Pasywka wroga [162203] — nazwa] 부서진 비늘
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162203].name
   limit: do 40 znaków
   EN: Broken Scale
   PL: Pęknięta łuska
68. [[mr8] Pasywka wroga [162203] — opis] 역린 부위가 파괴될 시, ‘진노’ 패시브가 발동하지 않고 모든 부위에 [DefenseDown] 6 얻음\n역린 부위가 파괴되어 있는 동안 턴 시작 시 모든 부위에 [AttackUp] 3, [DefenseDown] 6 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162203].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [DefenseDown], [AttackUp]
   znaczenie tagów: [DefenseDown] = 방어 레벨 감소 / Defense Level Down; [AttackUp] = 공격 레벨 증가 / Offense Level Up
   EN: When the Inverted Scale Part is broken, the "Thundering Wrath" Passive does not activate, and all Parts gain 6 [DefenseDown]\nWhile the Inverted Scale Part is broken, all Parts gain 3 [AttackUp] and 6 [DefenseDown] at Turn Start
   PL: Po zniszczeniu części Odwrócona Łuska pasywka ‘Grzmiący Gniew’ nie działa, a wszystkie części zyskują: [DefenseDown] 6\nDopóki część Odwrócona Łuska jest zniszczona, na początku tury wszystkie części zyskują: [AttackUp] 3, [DefenseDown] 6
69. [[mr8] Pasywka wroga [162204] — nazwa] 파괴된 머리
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162204].name
   limit: do 40 znaków
   EN: Broken Skull
   PL: Strzaskana głowa
70. [[mr8] Pasywka wroga [162204] — opis] 머리 부위가 파괴되어 있는 동안 매턴 마다 모든 부위에 [Vulnerable] 2 부여
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162204].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Vulnerable]
   znaczenie tagów: [Vulnerable] = 취약 / Fragile
   EN: While the Head part is broken, all Parts gain 2 [Vulnerable] every turn
   PL: Dopóki głowa jest zniszczona, co turę nakłada na wszystkie części: [Vulnerable] 2
71. [[mr8] Pasywka wroga [162207] — nazwa] 매화만개[梅花滿開]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162207].name
   limit: do 60 znaków
   EN: Erumpent Flower-burying Efflorescence [梅花滿開]
   PL: Pełny rozkwit śliwy
72. [[mr8] Pasywka wroga [162207] — opis] 스테이지 시작 시 [YesdragonSelfRefraction] 3 얻음\n턴 종료 시 다음 턴에 [YesdragonSelfRefraction] 1 얻음\n‘진노’ 패시브가 발동할 때마다 얻는 [YesdragonSelfRefraction] 1 씩 증가\n- 역린 부위가 재생되면, 추가 수치 초기화
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162207].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n, [YesdragonSelfRefraction]
   znaczenie tagów: [YesdragonSelfRefraction] = 매화침[埋花針] / Flower-burying Pin [埋花針]
   EN: Encounter Start: Gain 3 [YesdragonSelfRefraction]\nTurn End: Gain 1 [YesdragonSelfRefraction] next turn\nGain +1 more [YesdragonSelfRefraction] from this effect every time the "Thundering Wrath" Passive triggers\n- When the Inverted Scale regenerates, reset the increased [YesdragonSelfRefraction] gain
   PL: Na początku etapu zyskuje: [YesdragonSelfRefraction] 3\nNa koniec tury zyskuje na następną turę: [YesdragonSelfRefraction] 1\nKażda aktywacja pasywki ‘Grzmiący Gniew’ zwiększa zyskiwaną tak wartość efektu [YesdragonSelfRefraction] o 1\n- Odrodzenie części Odwrócona Łuska zeruje ten przyrost
73. [[mr8] Pasywka wroga [162208] — nazwa] 진노[震怒]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162208].name
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
74. [[mr8] Pasywka wroga [162208] — opis] 역린 부위가 자신을 메인 타겟 대상으로 한 스킬 피해만 받으며, 그 외의 피해를 받지 않음\n역린 부위 피격 시 다음 턴 스킬 슬롯에서 역린 부위가 사라지며, ‘역린지화’ 스킬로 소모한 [YesdragonSelfRefraction] 수치 1당, [AttackUp] 1, [DefenseDown] 1 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162208].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [[mr8] Pasywka wroga [162301] — nazwa] 용맥[龍脈]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162301].name
   limit: do 40 znaków
   EN: Dragon's Vein [龍脈]
   PL: Smocza żyła
76. [[mr8] Pasywka wroga [162301] — opis] 턴 시작 시 본체의 최대 체력의 300%만큼 보호막을 얻음\n- 공격 스킬 장착 시 해당 패시브 효과 발동하지 않음\n턴 시작 시 흐트러짐 상태이면, 흐트러짐을 해제
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162301].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Gain Shield equal to 300% of the Core's max HP\n- This effect does not trigger when Attack Skills are equipped\nTurn Start: When Staggered, recover from Stagger
   PL: Na początku tury zyskuje Tarczę równą 300% maks. HP Korpusu\n- Ta pasywka nie działa, gdy przygotowana jest umiejętność ataku\nW stanie przełamania na początku tury wychodzi z niego
77. [[mr8] Pasywka wroga [162302] — nazwa] 흘러나오는 용맥
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162302].name
   limit: do 40 znaków
   EN: The Dragon's Bleeding Vein
   PL: Krwawiąca smocza żyła
78. [[mr8] Pasywka wroga [162302] — opis] 피격 시 공격한 대상에게 다음 턴에 [YesdragonPower] 부여\n\n사망한 즉시 모든 수감자에게 [YesdragonPower] 부여
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162302].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [YesdragonPower]
   znaczenie tagów: [YesdragonPower] = 용의 기운[龍氣] / Dragon's Spirit [龍氣]
   EN: When hit, apply [YesdragonPower] on the attacker next turn\n\nOn death, immediately apply [YesdragonPower] on all Sinners
   PL: Po przyjęciu ciosu nakłada na następną turę na atakującego: [YesdragonPower]\n\nNatychmiast po śmierci nakłada na wszystkich Grzeszników: [YesdragonPower]
79. [[mr8] Pasywka wroga [162303] — nazwa] 회광반조[回光返照]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162303].name
   limit: do 40 znaków
   EN: One Last Radiance [回光返照]
   PL: Ostatni blask
80. [[mr8] Pasywka wroga [162303] — opis] 이번 턴에 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함.\n이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 ‘자천멸오’ 스킬을 사용함.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162303].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain]
   EN: When this unit takes damage that brings its HP down to 0, this unit's HP does not drop below 1 for the turn; recover from Stagger due to damage\nFor the rest of the turn, this unit cannot be Staggered or killed due to damage; then, use "Impale the Self, Impurity[TabExplain] to Purge" at the very end of that turn
   PL: Jeśli w tej turze otrzyma obrażenia sprowadzające HP do 0, do końca tury HP nie spada poniżej 1, a przełamanie od obrażeń znika.\nDo końca tury obrażenia nie mogą przełamać ani zabić tej jednostki, a jako ostatnia w turze używa umiejętności ‘Przebić siebie, by zmyć skazę’.
81. [[mr8] Pasywka wroga [162304] — nazwa] 고고한 정기
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162304].name
   limit: do 40 znaków
   EN: Lofty Energy
   PL: Wyniosła energia
82. [[mr8] Pasywka wroga [162304] — opis] 이 유닛은 회복과 원호 방어를 받지 않음\n자신을 메인 타겟 대상으로 한 스킬 피해만 받으며, 그 외의 피해를 받지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162304].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain]
   EN: This unit cannot be subject to healing or Assist Defense[TabExplain] effects\nTake damage only from Skills that this unit is the main target of; does not take damage from any other sources
   PL: Ta jednostka nie otrzymuje leczenia ani Osłaniania\nOtrzymuje obrażenia tylko od umiejętności, których jest głównym celem; inne obrażenia jej nie dotyczą
83. [[mr8] Pasywka wroga [162306] — nazwa] 굴절된 출구
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162306].name
   limit: do 40 znaków
   EN: Refracted Egress
   PL: Załamane wyjście
84. [[mr8] Pasywka wroga [162306] — opis] 퇴각 불가능
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162306].desc
   limit: do 120 znaków
   EN: Cannot Retreat
   PL: Odwrót niemożliwy
85. [[mr8] Pasywka wroga [162401] — nazwa] 물귀원주[物歸原主]
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162401].name
   limit: do 40 znaków
   EN: Return to Origin [物歸原主]
   PL: Powrót do prawowitego właściciela
86. [[mr8] Pasywka wroga [162401] — opis] 응룡의 ‘낙뢰’ 스킬 피격 시, 바로 사망하며 응룡에게 [YesdragonSelfRefraction] 1 부여
   źródło: Passives_Abnormality-mr8.json :: dataList[id=162401].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [YesdragonSelfRefraction]
   znaczenie tagów: [YesdragonSelfRefraction] = 매화침[埋花針] / Flower-burying Pin [埋花針]
   EN: When hit by Yinglong's "Levinfall" Skill, die instantly and apply 1 [YesdragonSelfRefraction] on Yinglong
   PL: Cios umiejętności ‘Uderzenie Pioruna’ Yinglonga zabija od razu i nakłada na Yinglonga: [YesdragonSelfRefraction] 1
87. [[mr8] Pasywka wroga [163501] — nazwa] 흙으로 빚어진 인형
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163501].name
   limit: do 40 znaków
   EN: A Doll Molded from Clay
   PL: Lalka ulepiona z gliny
88. [[mr8] Pasywka wroga [163501] — opis] 스테이지 시작시 체력을 최대로 회복함\n\n본체와 부위가 [Combustion], [Laceration]로 피해를 받지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163501].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed
   EN: Encounter Start: Heal to max HP\n\nThe Core and the Part do not take damage from [Combustion] and [Laceration]
   PL: Na początku etapu odzyskuje całe HP\n\nKorpus i części nie otrzymują obrażeń od efektów [Combustion], [Laceration]
89. [[mr8] Pasywka wroga [163501] — tekst klimatyczny] 도자기와 같은 피부는 흙으로부터 왔다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163501].flavor
   limit: do 120 znaków
   EN: That porcelain-like skin came from clay.
   PL: Skóra jak porcelana pochodzi z ziemi.
90. [[mr8] Pasywka wroga [163502] — nazwa] 시들지 않는 꽃
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163502].name
   limit: do 40 znaków
   EN: Unwithering Flower
   PL: Niewiędnący kwiat
91. [[mr8] Pasywka wroga [163502] — opis] 전투 시작시 [AlriunePetal]을 1 얻음\n\n자신이 흐트러지면,\n- 다음 턴에 [Vulnerable]을 2 얻음\n- 수감자 및 조력자의 정신력을 20 회복\n- 흐트러짐에서 회복한 턴 시작시 [AlriunePetal]을 1로 초기화\n\n턴 시작시 [FlowerLaurelWreathMirror]을 보유한 적이 없으면 <color=#ff6000><mark color=#ff000040><b><u>‘좋은 향기가 나는 월계관’을 장착함</color></mark></b></u>\n- ‘흙으로 돌아가고자 하는 소망을 품고’을 장착했을 경우 다음 턴에 장착함\n\n<color=#ff6000><mark color=#ff000040><b><u>[FlowerLaurelWreathMirror] 효과를 보유하지 않은 적에게 스킬로 받는 피해량 -50%</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>[FlowerLaurelWreathMirror] 효과를 보유한 적에게 스킬로 받는 피해량 +150%</color></mark></b></u>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163502].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [AlriunePetal], [Vulnerable], [FlowerLaurelWreathMirror]
   znaczenie tagów: [AlriunePetal] = 꽃잎 / Petals; [Vulnerable] = 취약 / Fragile; [FlowerLaurelWreathMirror] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: Combat Start: Gain 1 [AlriunePetal]\n\nIf this unit becomes Staggered,\n- Gain 2 [Vulnerable] next turn\n- Heal 20 SP on Sinners and Assist Units\n- Turn Start: If this unit recovered from Stagger, reset [AlriunePetal] to 1\n\nTurn Start: If no enemies have [FlowerLaurelWreathMirror], <color=#ff6000><mark color=#ff000040><b><u>equip the "Fragrant Laurel Wreath" Skill</color></mark></b></u>\n- Equip the said Skill next turn if this unit equipped "Bearing the hope to return to dust..." this turn\n\n<color=#ff6000><mark color=#ff000040><b><u>Take -50% damage from Skills used by enemies that do not have [FlowerLaurelWreathMirror]</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u> Take +150% damage from enemies that have [FlowerLaurelWreathMirror]</color></mark></b></u>
   PL: Na początku walki zyskuje: [AlriunePetal] 1\n\nGdy wpadnie w przełamanie:\n- Zyskuje na następną turę: [Vulnerable] 2\n- Grzesznicy i jednostki wsparcia odzyskują 20 pkt Poczytalności\n- Na początku tury, w której otrząśnie się z przełamania, [AlriunePetal] wraca do 1\n\nJeśli na początku tury żaden wróg nie ma efektu [FlowerLaurelWreathMirror], <color=#ff6000><mark color=#ff000040><b><u>zakłada umiejętność ‘Wonny Wieniec Laurowy’</color></mark></b></u>\n- Jeśli założona jest ‘W nadziei powrotu do prochu…’, zakłada ją w następnej turze\n\n<color=#ff6000><mark color=#ff000040><b><u>Obrażenia od umiejętności otrzymywane od wrogów bez efektu [FlowerLaurelWreathMirror] -50%</color></mark></b></u>\n<color=#ff6000><mark color=#ff000040><b><u>Obrażenia od umiejętności otrzymywane od wrogów z efektem [FlowerLaurelWreathMirror] +150%</color></mark></b></u>
92. [[mr8] Pasywka wroga [163502] — tekst klimatyczny] 꽃은 시든다. 그리고 다시 피어난다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163502].flavor
   limit: do 120 znaków
   EN: Flowers wilt. Then they bloom again.
   PL: Kwiat więdnie. A potem zakwita na nowo.
93. [[mr8] Pasywka wroga [163503] — nazwa] 입춘
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163503].name
   limit: do 40 znaków
   EN: Spring's Advent
   PL: Nadejście wiosny
94. [[mr8] Pasywka wroga [163503] — opis] 적이 흐트러졌으면, 대상에게 정신력 피해 20\n\n턴 시작 시 <color=#ff6000><mark color=#ff000040><b><u>패닉 또는 침식 상태인 대상이 있으면, 해당 대상에게 ‘살고자 하는 모든 것들과 무덤으로 돌아가리’를 사용함</color></mark></b></u> (턴당 2회, 속도가 느린 대상 순으로 사용, 조력자 제외)\n\n해당 대상이 해당 스킬로 사망했으면, 다음 턴에 흙에서 태어난 자 1명이 생성됨\n- 전투에 흙에서 태어난 자가 4명이면, 생성되지 않음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163503].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: Deal 20 SP damage to Staggered enemies\n\nTurn Start: <color=#ff6000><mark color=#ff000040><b><u>If there is a target in Panic or in Corrosion, use "... It shall go back to the grave with all that desires to live" on the said target</color></mark></b></u> (max 2 times per turn, prioritizes the slowest enemies in ascending order of Speed, excluding Assist Units)\n\nIf the said Skill killed the target, summon 1 "One Who Emerged from the Earth" next turn\n- This effect does not activate when there are 4 "One Who Emerged from the Earth" on the field
   PL: Jeśli wróg został przełamany, zadaje celowi 20 pkt obrażeń Poczytalności\n\nJeśli na początku tury <color=#ff6000><mark color=#ff000040><b><u>jest cel w stanie Paniki lub Korozji, używa na nim ‘…wróci do grobu ze wszystkim, co pragnie żyć’</color></mark></b></u> (2 razy na turę, w kolejności od najwolniejszych celów, z pominięciem jednostek wsparcia)\n\nJeśli cel zginie od tej umiejętności, w następnej turze powstaje 1 Ten, Który Wyszedł z Ziemi\n- Nie powstaje, gdy w walce są już 4 takie jednostki
95. [[mr8] Pasywka wroga [163503] — tekst klimatyczny] 봄이 오면 피어나리
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163503].flavor
   limit: do 120 znaków
   EN: When spring comes, it shall bloom.
   PL: Gdy przyjdzie wiosna, zakwitnie
96. [[mr8] Pasywka wroga [163601] — nazwa] 흙으로부터
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163601].name
   limit: do 40 znaków
   EN: From the Earth
   PL: Z ziemi
97. [[mr8] Pasywka wroga [163601] — opis] [Combustion], [Laceration]으로 피해를 받지 않음\n\n<color=#ff6000><mark color=#ff000040><b><u>[Vibration]으로 받는 흐트러짐 피해 +100%</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>자신이 흐트러짐이 되면 사망함</color></mark></b></u>
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163601].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Combustion], [Laceration], [Vibration]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor
   EN: This unit does not take damage from [Combustion] and [Laceration]\n\n<color=#ff6000><mark color=#ff000040><b><u>+100% to Stagger Threshold raised by [Vibration]</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>This unit is defeated when Staggered</color></mark></b></u>
   PL: Nie otrzymuje obrażeń od efektów [Combustion], [Laceration]\n\n<color=#ff6000><mark color=#ff000040><b><u>Obrażenia przełamania otrzymywane od efektu [Vibration] +100%</color></mark></b></u>\n\n<color=#ff6000><mark color=#ff000040><b><u>Po wpadnięciu w przełamanie ginie</color></mark></b></u>
98. [[mr8] Pasywka wroga [163601] — tekst klimatyczny] 다시 흙으로
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163601].flavor
   limit: do 120 znaków
   EN: Back to the earth.
   PL: Z powrotem w proch
99. [[mr8] Pasywka wroga [163701] — nazwa] 멎지 않는 곡성
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163701].name
   limit: do 40 znaków
   EN: Ceaseless Wailing
   PL: Nieustający lament
100. [[mr8] Pasywka wroga [163701] — opis] 스테이지 첫 등장 시 정신력 -45로 패닉을 얻고 전투 시작
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163701].desc
   limit: do 120 znaków
   EN: Upon entering the Encounter for the first time, change SP to -45 and enter Panic state
   PL: Przy pierwszym pojawieniu się na etapie zaczyna walkę w Panice, z Poczytalnością -45
101. [[mr8] Pasywka wroga [163701] — tekst klimatyczny] 옛것의 아이들은 더 이상 남지 않게되어버렸다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163701].flavor
   limit: do 120 znaków
   EN: The children of the thing of eld are no more.
   PL: Po dzieciach pradawnego nie został już nikt.
102. [[mr8] Pasywka wroga [163702] — nazwa] 엉킨 검은실
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163702].name
   limit: do 40 znaków
   EN: Tangled Black Thread
   PL: Splątana czarna nić
103. [[mr8] Pasywka wroga [163702] — opis] 스킬과 사기저하, 패닉 효과로 적에게 [TangleBlackYarn] 부여\n※[TangleBlackYarn]은 <color=#ff6000><mark color=#ff000040><b><u>수비 스킬을 사용하거나 특정 스킬을 통해 감소 가능</color></mark></b></u>\n\n피격 시 다음 효과 발동\n- 피격시 [SickBlackYarn] 1 얻음\n- 피격 당한 스킬이 <color=#ff6000><mark color=#ff000040><b><u>참격 속성</color></mark></b></u>이면, [SickBlackYarn] 1 추가 얻음\n- <color=#ff6000><mark color=#ff000040><b><u>가중치 5 이상</color></mark></b></u>인 스킬로 피격 시 다음 턴에 [HeavyBlackYarn] 얻음 (턴당 1회)
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163702].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [TangleBlackYarn], [SickBlackYarn], [HeavyBlackYarn]
   znaczenie tagów: [TangleBlackYarn] = 뒤엉킴 / Tangling; [SickBlackYarn] = 뜯겨져 나가는 검은실밥 / Bursting Blackstitch; [HeavyBlackYarn] = 검게 뭉친 실 / Clumped Black Threads
   EN: The effects of this unit's Skills, Low Morale, and Panic inflict [TangleBlackYarn] on the enemy\n※ [TangleBlackYarn] can be reduced either by <color=#ff6000><mark color=#ff000040><b><u>using Defense Skills or via certain Skills of this unit</color></mark></b></u>\nWhen hit, activate the following effects:\n- Gain 1 [SickBlackYarn]\n- If the Skill that hit this unit is a <color=#ff6000><mark color=#ff000040><b><u>Slash Skill</color></mark></b></u>, gain 1 additional [SickBlackYarn]\n- If the Skill that hit this unit has <color=#ff6000><mark color=#ff000040><b><u>5+ Atk Weight</color></mark></b></u>, gain [HeavyBlackYarn] next turn (once per turn)
   PL: Umiejętności oraz efekty spadku morale i Paniki nakładają na wrogów: [TangleBlackYarn]\n※[TangleBlackYarn] <color=#ff6000><mark color=#ff000040><b><u>można zmniejszyć umiejętnością obronną lub określonymi umiejętnościami</color></mark></b></u>\n\nPo przyjęciu ciosu działają efekty:\n- Zyskuje: [SickBlackYarn] 1\n- Jeśli umiejętność, która zadała cios, jest <color=#ff6000><mark color=#ff000040><b><u>typu Cięcie</color></mark></b></u>, zyskuje dodatkowo: [SickBlackYarn] 1\n- Po ciosie umiejętnością z <color=#ff6000><mark color=#ff000040><b><u>wagą ataku co najmniej 5</color></mark></b></u> zyskuje na następną turę: [HeavyBlackYarn] (1 raz na turę)
104. [[mr8] Pasywka wroga [163702] — tekst klimatyczny] 이것의 몸에 감긴 검은실은 이전에 없었다. 운좋게도 시대가 바뀌는 때에 실들이 옛것의 몸에 감겼고, 실로 감겨진 몸 덕분에 백화점의 시대에서 살아남을수있었다. 그리고 그 검은실이 이제 헤쳐풀어진다.\n\n아쿠아리움의 시대 이전에는 플라자의 시대, 방공호의 시대, 재판장의 시대 여러 시대가 있었고 그 이름과 형식은 다를지언정 시지프 시스템을 작동시키는 본질은 같았다.\n\n그리고 시대가 바뀔 때마다 사람들은 바뀐 세계에 인간의 모습을 한 채 적응해가며 시지프 속에서 시대를 견뎌왔다.\n\n지금 이 엉킨 실은 두 시대만이 아닌 퇴적되어온 모든 시대의 엉킴인 것이다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163702].flavor
   limit: do 1040 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The black thread wound around its body was not there before. By sheer fortune, when the previous age gave way to the next, those threads coiled around the body of the thing of eld. Wrapped in thread, it survived into the Age of the Department Store. Now, those black threads begin to come undone.\n\nBefore the Age of the Aquarium, came the Age of the Plaza, the Age of the Bomb Shelters, the Age of the Courtroom, and many others. Their names and forms may have differed, but the essence that drove the workings of the Sisyphe System remained ever the same.\n\nWith each passing Age, people adapted to the transformed world, enduring one era after another in their human form.\n\nWhat lies tangled in the threads of the present Age is not merely that of the two preceding Ages, but every Age that has settled here, layer upon layer.
   PL: Czarnej nici oplatającej jego ciało dawniej tu nie było. Szczęśliwym trafem, gdy zmieniały się epoki, nici owinęły ciało pradawnego, i dzięki temu spowitemu nicią ciału zdołał przetrwać w epoce domów towarowych. A teraz ta czarna nić się rozplątuje.\n\nPrzed epoką akwarium były epoki plaz, schronów przeciwlotniczych, sal sądowych, wiele epok, i choć różniły się nazwą i formą, to istota, która wprawiała w ruch System Sisyphe, była ta sama.\n\nA ilekroć zmieniała się epoka, ludzie, zachowując ludzką postać, przystosowywali się do zmienionego świata i przetrzymywali kolejne czasy w trybach Sisyphe.\n\nTeraz ta splątana nić to nie splot dwóch epok, lecz splot wszystkich, które nawarstwiły się przez wieki.
105. [[mr8] Pasywka wroga [163703] — nazwa] 옛 바다속으로
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163703].name
   limit: do 40 znaków
   EN: Into the Waters of Eld
   PL: W wody pradawnego morza
106. [[mr8] Pasywka wroga [163703] — opis] 부위가 <color=#ff6000><mark color=#ff000040><b><u>흐트러짐 상태</color></mark></b></u>가 되면, 다른 부위의 <color=#ff6000><mark color=#ff000040><b><u>흐트러짐 구간을 1개씩 제거하고 턴 종료</color></mark></b></u>\n이후 다음 턴 모든 부위에 [HideBlackYarn] 얻음\n\n<color=#ff6000><mark color=#ff000040><b><u>피격으로 [HideBlackYarn]가 소멸</color></mark></b></u>했으면,\n- [SickBlackYarn] 10 얻음\n- [SickBlackYarn]의 최댓값을 초과하여 얻었으면, 이번 턴과 다음 턴에 취약 3 얻음\n\n턴 종료 시 [HideBlackYarn]가 소멸했으면,\n- [SickBlackYarn]을 (7 - 남은 위력)만큼 얻음\n- 다음 턴에 [AngryBlackYarn] 1 얻음
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163703].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [HideBlackYarn], [SickBlackYarn], [AngryBlackYarn]
   znaczenie tagów: [HideBlackYarn] = 검은 물 웅덩이 / Pool of Black Water; [SickBlackYarn] = 뜯겨져 나가는 검은실밥 / Bursting Blackstitch; [AngryBlackYarn] = 옛 포식자의 본능 / Instinct of the Predator of Eld
   EN: If a Part becomes <color=#ff6000><mark color=#ff000040><b><u>Staggered</color></mark></b></u>, remove <color=#ff6000><mark color=#ff000040><b><u>1 Stagger Threshold from other Parts and end the turn</color></mark></b></u>; then, all Parts gain [HideBlackYarn] next turn\n\n<color=#ff6000><mark color=#ff000040><b><u>If [HideBlackYarn] expired due to being hit</color></mark></b></u>,\n- Gain 10 [SickBlackYarn]\n- If [SickBlackYarn] was gained beyond its max cap, gain 3 Fragile this turn and next turn\n\nTurn End: If [HideBlackYarn] expired,\n- Gain (7 - remaining Potency) [SickBlackYarn]\n- Gain 1 [AngryBlackYarn] next turn
   PL: Gdy część wejdzie w <color=#ff6000><mark color=#ff000040><b><u>stan przełamania</color></mark></b></u>, <color=#ff6000><mark color=#ff000040><b><u>usuwa po 1 progu przełamania z pozostałych części i kończy turę</color></mark></b></u>\nPotem w następnej turze wszystkie części zyskują: [HideBlackYarn]\n\nJeśli <color=#ff6000><mark color=#ff000040><b><u>[HideBlackYarn] zniknie od przyjętych ciosów</color></mark></b></u>:\n- Zyskuje: [SickBlackYarn] 10\n- Jeśli zysk przekroczył maks. wartość [SickBlackYarn], zyskuje w tej i następnej turze Podatność 3\n\nJeśli na koniec tury [HideBlackYarn] zniknie:\n- Zyskuje: [SickBlackYarn] (7 - pozostała moc)\n- Zyskuje na następną turę: [AngryBlackYarn] 1
107. [[mr8] Pasywka wroga [163703] — tekst klimatyczny] 한때 당연하고도 자유롭게 헤엄쳤던, 이제는 사라진 시대의 바다의 품속으로.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163703].flavor
   limit: do 140 znaków
   EN: Into the embrace of the sea from a bygone age, where once it swam as naturally and freely as could be.
   PL: W objęcia morza z minionej epoki, w którym kiedyś pływało się swobodnie, jak gdyby nigdy nic.
108. [[mr8] Pasywka wroga [163704] — nazwa] 아직 마르지 않은 물기
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163704].name
   limit: do 40 znaków
   EN: Lingering Dampness
   PL: Nieobeschnięta wilgoć
109. [[mr8] Pasywka wroga [163704] — opis] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -50%\n\n패닉 유형이 변경되지 않으며, 턴 종료 시 패닉 상태라면 정신력이 0이 됨
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163704].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: Take less HP and SP damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]; -50% to Stagger Threshold raised by [Vibration]\n\nThis unit's Panic Type does not change when inflicted with an effect that changes Panic Types\nTurn End: If this unit is in Panic, SP returns to 0
   PL: Obrażenia HP, Poczytalności i przełamania otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50%\n\nTyp paniki się nie zmienia; jeśli na koniec tury trwa stan Paniki, Poczytalność spada do 0
110. [[mr8] Pasywka wroga [163704] — tekst klimatyczny] 시지프 아쿠아리움은 사라졌지만, 이 몸에는 아직 실로 변하지 않은 미약한 그때 그 물기가 남아있다.
   źródło: Passives_Abnormality-mr8.json :: dataList[id=163704].flavor
   limit: do 180 znaków
   EN: Aquarium Sisyphe is gone, yet this body still retains a faint trace of the water from those days—moisture that has not yet turned to thread.
   PL: Akwarium Sisyphe zniknęło, ale w tym ciele wciąż zostało trochę tamtej wilgoci, która nie zmieniła się jeszcze w nić.

## [podstawowe] Dymek bojowy: BattleSpeechBubbleDlg
- plik gry: `BattleSpeechBubbleDlg.json`

111. [[podstawowe] Dymek bojowy [battle_special_11018_4] — kwestia] 이제야 좀 맑구나.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_11018_4].dlg
   limit: do 120 znaków
   EN: Ahh... there's my head sobering up at last.
   PL: Wreszcie trochę się przejaśniło.
112. [[podstawowe] Dymek bojowy [8sv-097] — kwestia] 비가 오기 전에… 나는…
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=8sv-097].dlg
   limit: do 120 znaków
   EN: Before the rain comes... I...
   PL: Zanim spadnie deszcz… ja…
113. [[podstawowe] Dymek bojowy [85SV-083] — kwestia] 입이 댓발 나오셨군… 할 건 해야겠지…
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-083].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: So that's what got you pouting...\nThere are things to be done, though...
   PL: Ależ nadąsana mina…\nCo trzeba, to trzeba zrobić…
114. [[podstawowe] Dymek bojowy [85SV-084] — kwestia] 이런 이런… (딸꾹) 이러면 안되겠지.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-084].dlg
   limit: do 120 znaków
   EN: Well, well... *hic* This won't do.
   PL: No, no… (hik) Tak nie wypada.
115. [[podstawowe] Dymek bojowy [85SV-085] — kwestia] 시선도, 중압감도, 모두 비워내고… 스스로마저 내려놓으시게.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-085].dlg
   limit: do 120 znaków
   EN: Let it all go. The gazes, the pressures, all of it—even your own self.
   PL: Opróżnij to wszystko: spojrzenia, brzemię… i odłóż nawet samego siebie.
116. [[podstawowe] Dymek bojowy [85SV-086] — kwestia] 그간 받은 가르침을 헛되게 쓰지 말게.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-086].dlg
   limit: do 120 znaków
   EN: Don't squander what you have been taught so far.
   PL: Nie zmarnuj nauk, które ci dano.
117. [[podstawowe] Dymek bojowy [85SV-087] — kwestia] 돌아가라했는데… 에잉 쯧, 고집도 참 세군.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-087].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I told you to go back the way you came...\nTsk. Stubborn as a mule.
   PL: Mówiłem, żeby zawrócić…\nEch, tsk, ależ upór.
118. [[podstawowe] Dymek bojowy [85SV-088] — kwestia] 그러게 돌아가라고 했지 않았나.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-088].dlg
   limit: do 120 znaków
   EN: See? That's why I told you to go back.
   PL: A nie mówiłem, żeby zawrócić?
119. [[podstawowe] Dymek bojowy [85SV-089] — kwestia] …할 일을 하시게나.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-089].dlg
   limit: do 120 znaków
   EN: ... Do what you must.
   PL: …Rób, co do ciebie należy.
120. [[podstawowe] Dymek bojowy [85SV-091] — kwestia] 크으, 술맛 좋고
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-091].dlg
   limit: do 120 znaków
   EN: Khh! Fabulous wine!
   PL: Khh, co za trunek.
121. [[podstawowe] Dymek bojowy [85SV-092] — kwestia] 빈틈이 있군
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-092].dlg
   limit: do 120 znaków
   EN: An opening.
   PL: Jest luka.
122. [[podstawowe] Dymek bojowy [85SV-093_4] — kwestia] 진진종참.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-093_4].dlg
   limit: do 120 znaków
   EN: True Decapitation Deathblow.
   PL: Ostateczne ścięcie.
123. [[podstawowe] Dymek bojowy [85SV-094_4] — kwestia] 무슨 생각이 아직도 그리 많나.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-094_4].dlg
   limit: do 120 znaków
   EN: You are still riddled by thoughts. Why is that?
   PL: Czemu ci tak pełno myśli w głowie?
124. [[podstawowe] Dymek bojowy [85SV-095] — kwestia] 아무리 스승이 좋아도 모습까지 따라하면...
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-095].dlg
   limit: do 120 znaków
   EN: A good master, yes, but to mimic even the form...
   PL: Choćby mistrz był najlepszy, żeby naśladować nawet jego postać...
125. [[podstawowe] Dymek bojowy [85SV-096] — kwestia] 이거… 날 노려서 쓰나...
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-096].dlg
   limit: do 120 znaków
   EN: Well, well... Shouldn't be making myself the target.
   PL: No proszę… akurat na mnie to szykować...
126. [[podstawowe] Dymek bojowy [85SV-074] — kwestia] 그 더러운 비늘을… 남김 없이 벗겨내주마…
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-074].dlg
   limit: do 120 znaków
   EN: I'll rip every bit of those filthy scales off your skin...
   PL: Te plugawe łuski… zedrę co do jednej…
127. [[podstawowe] Dymek bojowy [85SV-075_1] — kwestia] 크윽…
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-075_1].dlg
   limit: do 120 znaków
   EN: Gah...
   PL: Kgh…
128. [[podstawowe] Dymek bojowy [85SV-075_2] — kwestia] 울리는군…
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-075_2].dlg
   limit: do 120 znaków
   EN: My... head...
   PL: Dzwoni…
129. [[podstawowe] Dymek bojowy [85SV-075_3] — kwestia] 흔들렸나
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-075_3].dlg
   limit: do 120 znaków
   EN: You're shaken.
   PL: Zachwiało tobą?
130. [[podstawowe] Dymek bojowy [85SV-076_1] — kwestia] 접질렀다한들…!
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-076_1].dlg
   limit: do 120 znaków
   EN: Just a minor sprain...!
   PL: Choćby i skręcona noga…!
131. [[podstawowe] Dymek bojowy [85SV-076_2] — kwestia] 이 앞은… 지나갈 수 없다… 절대…
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-076_2].dlg
   limit: do 120 znaków
   EN: You... shall not pass... Not while I still stand...
   PL: Dalej… nie przejdziecie… nigdy…
132. [[podstawowe] Dymek bojowy [85SV-078] — kwestia] 격쇄참!
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-078].dlg
   limit: do 120 znaków
   EN: Trample and decapitate!
   PL: Stratować i ściąć!
133. [[podstawowe] Dymek bojowy [85SV-079] — kwestia] 더러운 뱀 주제에… 짓밟아주마.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-079].dlg
   limit: do 120 znaków
   EN: Filthy snakes...! I'll crush you beneath my hooves.
   PL: Plugawe węże… wdepczę was w ziemię.
134. [[podstawowe] Dymek bojowy [85SV-080] — kwestia] 진탕 흔들려라.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-080].dlg
   limit: do 120 znaków
   EN: Feel your brain wobble.
   PL: Niech wami porządnie wstrząśnie.
135. [[podstawowe] Dymek bojowy [85SV-081] — kwestia] 비킬 수 없다....
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-081].dlg
   limit: do 120 znaków
   EN: You... cannot pass...
   PL: Nie ustąpię....
136. [[podstawowe] Dymek bojowy [85SV-082] — kwestia] 감히... 아가씨를... 이 더러운... 짐승들이...!
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-082].dlg
   limit: do 120 znaków
   EN: My lady, no...! You... damned beasts...!
   PL: Jak śmiecie... panienkę... wy plugawe... bestie...!
137. [[podstawowe] Dymek bojowy [85SV-001] — opis] 사화정 스테이지 시작시 (개전)
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-001].desc
   limit: do 120 znaków
   EN: 사화정 스테이지 시작시 (개전)
   PL: Początek etapu Shi Huazhena (rozpoczęcie walki)
138. [[podstawowe] Dymek bojowy [85SV-001] — kwestia] 하, 저번이랑 같을 것 같아?
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-001].dlg
   limit: do 120 znaków
   EN: Hah! This won't go down like it did the last time!
   PL: Ha, myślisz, że będzie jak ostatnio?
139. [[podstawowe] Dymek bojowy [85SV-002] — opis] 사화정 전투 종료 (가시춘 승리)
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-002].desc
   limit: do 120 znaków
   EN: 사화정 전투 종료 (가시춘 승리)
   PL: Koniec walki z Shi Huazhenem (wygrana Jia Xichun)
140. [[podstawowe] Dymek bojowy [85SV-002] — kwestia] 젠장... 또야...?
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-002].dlg
   limit: do 120 znaków
   EN: Dammit... Just like the last time...
   PL: Cholera... znowu...?
141. [[podstawowe] Dymek bojowy [85SV-003] — opis] 사화정 전투 종료 (사화정 승리)
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-003].desc
   limit: do 120 znaków
   EN: 사화정 전투 종료 (사화정 승리)
   PL: Koniec walki z Shi Huazhenem (wygrana Shi Huazhena)
142. [[podstawowe] Dymek bojowy [85SV-003] — kwestia] 하, 좀 바뀌었나 했더만. 착각이었군.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-003].dlg
   limit: do 120 znaków
   EN: Ha, and here I thought you'd actually changed. I was mistaken.
   PL: Ha, już myślałem, że coś się zmieniło. Pomyłka.
143. [[podstawowe] Dymek bojowy [85SV-004] — opis] 사사정 2턴 시작시
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-004].desc
   limit: do 120 znaków
   EN: 사사정 2턴 시작시
   PL: Początek 2. tury walki z Shi Sijingiem
144. [[podstawowe] Dymek bojowy [85SV-004] — kwestia] 언제까지 그렇게 입을 다물 수 있을지 보겠습니다!
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-004].dlg
   limit: do 120 znaków
   EN: Let's see how long you'll manage to hold your silence!
   PL: Zobaczymy, jak długo da się tak milczeć!
145. [[podstawowe] Dymek bojowy [85SV-005] — opis] 사사정 전투 종료 (가시춘 승리)
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-005].desc
   limit: do 120 znaków
   EN: 사사정 전투 종료 (가시춘 승리)
   PL: Koniec walki z Shi Sijingiem (wygrana Jia Xichun)
146. [[podstawowe] Dymek bojowy [85SV-005] — kwestia] 어머니.. 아버지.. 죄송합니다..
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-005].dlg
   limit: do 120 znaków
   EN: Mother... Father... I've failed you...
   PL: Mamo.. Tato.. przepraszam..
147. [[podstawowe] Dymek bojowy [85SV-006] — opis] 사사정 전투 종료 (사사정 승리)
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-006].desc
   limit: do 120 znaków
   EN: 사사정 전투 종료 (사사정 승리)
   PL: Koniec walki z Shi Sijingiem (wygrana Shi Sijinga)
148. [[podstawowe] Dymek bojowy [85SV-006] — kwestia] 이런 말재간 뿐인 자가 홍원의 가주라니..
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-006].dlg
   limit: do 140 znaków
   EN: Have you nothing else to rely on but your eloquence? To think that <i>you</i>'re the Hierarch of Hongyuan...
   PL: I ktoś, kto umie tylko mleć językiem, ma być głową rodu Hongyuan..
149. [[podstawowe] Dymek bojowy [85SV-007] — opis] 왕청산 스테이지 시작시 (개전)
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-007].desc
   limit: do 120 znaków
   EN: 왕청산 스테이지 시작시 (개전)
   PL: Początek etapu Wang Qingshan (rozpoczęcie walki)
150. [[podstawowe] Dymek bojowy [85SV-007] — kwestia] 떠들어 대는 만큼 실력이 있는지 증명해.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-007].dlg
   limit: do 120 znaków
   EN: Then show me if you've got what it takes. Or are you all bark?
   PL: Udowodnij, że umiesz tyle, ile gadasz.
151. [[podstawowe] Dymek bojowy [85SV-008] — opis] 왕청산 전투 종료 (가시춘 승리)
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-008].desc
   limit: do 120 znaków
   EN: 왕청산 전투 종료 (가시춘 승리)
   PL: Koniec walki z Wang Qingshan (wygrana Jia Xichun)
152. [[podstawowe] Dymek bojowy [85SV-008] — kwestia] 큭.. 하지만 아직..
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-008].dlg
   limit: do 120 znaków
   EN: Hngh... Not yet...
   PL: Kh.. ale jeszcze nie..
153. [[podstawowe] Dymek bojowy [85SV-009] — opis] 왕청산 전투 종료 (왕청산 승리)
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-009].desc
   limit: do 120 znaków
   EN: 왕청산 전투 종료 (왕청산 승리)
   PL: Koniec walki z Wang Qingshan (wygrana Wang Qingshan)
154. [[podstawowe] Dymek bojowy [85SV-009] — kwestia] 입만 화려한 녀석이었나.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-009].dlg
   limit: do 120 znaków
   EN: All bark, I see.
   PL: Więc tylko w gębie takie cuda.
155. [[podstawowe] Dymek bojowy [85SV-010] — opis] 설반 3턴 시작시
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-010].desc
   limit: do 120 znaków
   EN: 설반 3턴 시작시
   PL: Początek 3. tury walki z Xue Panem
156. [[podstawowe] Dymek bojowy [85SV-010] — kwestia] 보여줄 건 이게 전부인가?
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-010].dlg
   limit: do 120 znaków
   EN: Is this really everything you've got?
   PL: To wszystko, co masz do pokazania?
157. [[podstawowe] Dymek bojowy [85SV-011] — opis] 설반 전투 종료 (가시춘 승리)
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-011].desc
   limit: do 120 znaków
   EN: 설반 전투 종료 (가시춘 승리)
   PL: Koniec walki z Xue Panem (wygrana Jia Xichun)
158. [[podstawowe] Dymek bojowy [85SV-011] — kwestia] 이렇게 끝낸다고? 아직 아무도 안 죽었잖아?
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-011].dlg
   limit: do 120 znaków
   EN: You're going to call it here? But we're both alive!
   PL: I na tym koniec? Przecież nikt jeszcze nie zginął!
159. [[podstawowe] Dymek bojowy [85SV-012] — opis] 설반 전투 종료 (설반 승리)
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-012].desc
   limit: do 120 znaków
   EN: 설반 전투 종료 (설반 승리)
   PL: Koniec walki z Xue Panem (wygrana Xue Pana)
160. [[podstawowe] Dymek bojowy [85SV-012] — kwestia] 고작 이 정도라면 목 붙여놓은 보람이 없지 않나.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=85SV-012].dlg
   limit: do 120 znaków
   EN: Is this all you've got? This is what I'd screwed my head back on for, huh?
   PL: Jeśli to wszystko, to po co było trzymać tę głowę na karku?
161. [[podstawowe] Dymek bojowy [battle_s2_11018_1_5] — kwestia] 종일 취하시게.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s2_11018_1_5].dlg
   limit: do 120 znaków
   EN: Stay in your cups all day.
   PL: Upijaj się do końca dnia.
162. [[podstawowe] Dymek bojowy [battle_s3_11018_1_1_4] — kwestia] 어딜 그리 보시는가?
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_11018_1_1_4].dlg
   limit: do 120 znaków
   EN: Something other than this catch your eye?
   PL: Gdzież to patrzysz?
163. [[podstawowe] Dymek bojowy [battle_s3_11018_1_2_4] — kwestia] 한 잔 더 받으시게나!
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_11018_1_2_4].dlg
   limit: do 120 znaków
   EN: Bottoms up! Here's another one for you!
   PL: Napij się jeszcze jednego!
164. [[podstawowe] Dymek bojowy [battle_special_11018_1_1_2] — kwestia] 무음.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_11018_1_1_2].dlg
   limit: do 120 znaków
   EN: Emptiness of sound.
   PL: Bez dźwięku.
165. [[podstawowe] Dymek bojowy [battle_special_11018_1_1_3] — kwestia] 무형.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_11018_1_1_3].dlg
   limit: do 120 znaków
   EN: Emptiness of form.
   PL: Bez kształtu.
166. [[podstawowe] Dymek bojowy [battle_special_11018_1_1_4] — kwestia] 무상히 드러내시게.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_11018_1_1_4].dlg
   limit: do 120 znaków
   EN: Let yourself be revealed in emptiness of mind.
   PL: Odsłoń się w nietrwałości.
167. [[podstawowe] Dymek bojowy [battle_special_11018_1_2_2] — kwestia] 울림 없이.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_11018_1_2_2].dlg
   limit: do 120 znaków
   EN: Leave no echo.
   PL: Bez echa.
168. [[podstawowe] Dymek bojowy [battle_special_11018_1_2_3] — kwestia] 형을 깨고.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_11018_1_2_3].dlg
   limit: do 120 znaków
   EN: Break from form.
   PL: Rozbij formę.
169. [[podstawowe] Dymek bojowy [battle_special_11018_1_2_4] — kwestia] 무념무상 꿰뚫리시게.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_11018_1_2_4].dlg
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Be of empty mind.\nAnd... I've already run you through.
   PL: Bez myśli, bez siebie\ndaj się przebić.
170. [[podstawowe] Dymek bojowy [battle_special_11018_2_1] — kwestia] 크으…
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_11018_2_1].dlg
   limit: do 120 znaków
   EN: Oooh...
   PL: Khyy…
171. [[podstawowe] Dymek bojowy [battle_special_11018_2_2] — kwestia] 히야.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_11018_2_2].dlg
   limit: do 120 znaków
   EN: Phoo-ie...
   PL: Hija.
172. [[podstawowe] Dymek bojowy [battle_special_11018_2_3] — kwestia] 후우…
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_11018_2_3].dlg
   limit: do 120 znaków
   EN: Whew...
   PL: Fuu…
173. [[podstawowe] Dymek bojowy [battle_s3_10516_1] — opis] 3번 스킬(죄) 사용
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_10516_1].desc
   limit: do 120 znaków
   EN: 3번 스킬(죄) 사용
   PL: Użycie 3. umiejętności (Grzech)
174. [[podstawowe] Dymek bojowy [battle_s3_10516_1] — kwestia] 허술하군
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_s3_10516_1].dlg
   limit: do 120 znaków
   EN: Careless.
   PL: Niedbale.
175. [[podstawowe] Dymek bojowy [battle_special_10516_1] — opis] 3-2스킬 사용
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_10516_1].desc
   limit: do 120 znaków
   EN: 3-2스킬 사용
   PL: Użycie umiejętności 3-2
176. [[podstawowe] Dymek bojowy [battle_special_10516_1] — kwestia] 거리도 방향도 가늠치 못하였으니, 머리를 내어줄 수밖에.
   źródło: BattleSpeechBubbleDlg.json :: dataList[id=battle_special_10516_1].dlg
   limit: do 120 znaków
   EN: You misjudged both the distance and the angle. Death is your only option.
   PL: Ani odległości, ani kierunku nie umiesz ocenić. Pozostaje ci tylko oddać głowę.

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Abnormality-cultivation-re
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Abnormality-cultivation-re.json`

177. [Umiejętność wroga [163801] (ulepszenie 1) — nazwa] 철마쇄(鐵馬碎)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163801].levelList[level=1].name
   limit: do 40 znaków
   EN: Ironsteed Trample
   PL: Żelazny rumak tratuje
178. [Umiejętność wroga [163801] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Vibration]의 합이 6 이상이라면, 기본 위력 +3\n[DefeatDuel] 대상의 [Vibration] 위력 2 감소
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163801].levelList[level=1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Vibration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has 6+ ([Burst] + [Vibration]), Base Power +3\n[DefeatDuel] Reduce target's [Vibration] Potency by 2
   PL: [WhenUse] Jeśli suma [Burst] i [Vibration] celu wynosi co najmniej 6: moc bazowa +3\n[DefeatDuel] Moc efektu [Vibration] celu -2
179. [Umiejętność wroga [163801] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 1
180. [Umiejętność wroga [163801] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +1)
181. [Umiejętność wroga [163802] (ulepszenie 1) — nazwa] 파도쇄(破蹈碎)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].name
   limit: do 40 znaków
   EN: Rupturing Trample
   PL: Tratujące kopyto
182. [Umiejętność wroga [163802] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 4)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [WhenUse], [Burst], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on target (max 4)
   PL: [WhenUse] Moc bazowa +2 za każde 4 punkty sumy [Burst] i [Vibration] celu (maks. 4)
183. [Umiejętność wroga [163802] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +3)
184. [Umiejętność wroga [163802] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 3
185. [Umiejętność wroga [163802] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 2
186. [Umiejętność wroga [163802] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +2)
187. [Umiejętność wroga [163803] (ulepszenie 1) — nazwa] 마진분쇄(馬陣粉碎)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163803].levelList[level=1].name
   limit: do 40 znaków
   EN: Line-Crushing Cavalry Charge
   PL: Szarża miażdżąca szyki
188. [Umiejętność wroga [163803] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Vibration]의 합이 6 이상이라면, 기본 위력 +2\n[WhenUse] 자신의 정신력이 -30 이하라면 코인이 뒷면으로 고정됨\n[DefeatDuel] 대상의 [Vibration] 위력 2 감소
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163803].levelList[level=1].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Vibration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has 6+ ([Burst] + [Vibration]), Base Power +2\n[WhenUse] At -30 or lower SP, this unit's Coins always flip Tails\n[DefeatDuel] Reduce target's [Vibration] Potency by 2
   PL: [WhenUse] Jeśli suma [Burst] i [Vibration] celu wynosi co najmniej 6: moc bazowa +2\n[WhenUse] Jeśli własna Poczytalność wynosi -30 lub mniej, monety zawsze wypadają na reszkę\n[DefeatDuel] Moc efektu [Vibration] celu -2
189. [Umiejętność wroga [163803] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 8 부여, [Burst] 횟수 5 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 8 [Burst] and +5 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] 8 (licznik +5)
190. [Umiejętność wroga [163804] (ulepszenie 1) — nazwa] 격쇄참(擊碎斬)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].name
   limit: do 40 znaków
   EN: Trample and Decapitate
   PL: Stratować i ściąć
191. [Umiejętność wroga [163804] (ulepszenie 1) — opis] [WhenUse] 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 4)\n- 대상의 [Burst]과 [Vibration]의 합이 15 이상이라면 빼기 코인 위력 +1
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Vibration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on target (max 4)\n- At 15+ ([Burst] + [Vibration]) on target, Minus Coin Power +1
   PL: [WhenUse] Moc bazowa +2 za każde 4 punkty sumy [Burst] i [Vibration] celu (maks. 4)\n- Jeśli suma [Burst] i [Vibration] celu wynosi co najmniej 15: moc Monety Ujemnej +1
192. [Umiejętność wroga [163804] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
193. [Umiejętność wroga [163804] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +1)
194. [Umiejętność wroga [163804] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] Nakłada: [Burst] (licznik +2)
195. [Umiejętność wroga [163804] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 2
196. [Umiejętność wroga [163804] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1.
197. [Umiejętność wroga [163805] (ulepszenie 1) — nazwa] 더러운 뱀들이… 뭉개주지…
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].name
   limit: do 60 znaków
   EN: Filthy snakes... I'll crush you all...
   PL: Plugawe węże… Zmiażdżę was…
198. [Umiejętność wroga [163805] (ulepszenie 1) — opis] [WhenUse] 메인 타겟 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 4)\n- 메인 타겟 대상의 [Burst]과 [Vibration]의 합이 10 이상이라면 빼기 코인 위력 +1\n[DefeatDuel] 기본 위력 8 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Vibration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on the main target (max 4)\n- At 10+ ([Burst] + [Vibration]) on the main target, Minus Coin Power +1\n[DefeatDuel] Base Power -8\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc bazowa +2 za każde 4 punkty sumy [Burst] i [Vibration] głównego celu (maks. 4)\n- Jeśli suma [Burst] i [Vibration] głównego celu wynosi co najmniej 10, moc monety ujemnej +1\n[DefeatDuel] Moc bazowa -8\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
199. [Umiejętność wroga [163805] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SuperCoin]
   znaczenie tagów: [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: [SuperCoin]
   PL: [SuperCoin]
200. [Umiejętność wroga [163805] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Burst]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] 2
201. [Umiejętność wroga [163805] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Umiejętność wroga [163805] (ulepszenie 1) — moneta 2, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 2
203. [Umiejętność wroga [163805] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Umiejętność wroga [163805] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Umiejętność wroga [163805] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Umiejętność wroga [163805] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
207. [Umiejętność wroga [163805] (ulepszenie 1) — moneta 4, efekt 3 — opis] [OnSucceedAttack] 서브 타겟에게 다음 턴에 [SweptAwayWei] 1 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SweptAwayWei]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SweptAwayWei] = 휩쓸림 / Galestruck
   EN: [OnSucceedAttack] Inflict [SweptAwayWei] against sub-targets next turn
   PL: [OnSucceedAttack] Nakłada na następną turę na cele poboczne: [SweptAwayWei] 1
208. [Umiejętność wroga [163806] (ulepszenie 1) — nazwa] 분마천진(奔馬穿陣)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].name
   limit: do 40 znaków
   EN: Swiftsteed Linebreaker
   PL: Rącza szarża przez szyki
209. [Umiejętność wroga [163806] (ulepszenie 1) — opis] [WhenUse] 메인 타겟 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 6)\n[DefeatDuel] 기본 위력 5 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Burst], [Vibration], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Burst] = 파열 / Rupture; [Vibration] = 진동 / Tremor; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on the main target (max 6)\n[DefeatDuel] Base Power -5\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc bazowa +2 za każde 4 punkty sumy [Burst] i [Vibration] głównego celu (maks. 6)\n[DefeatDuel] Moc bazowa -5\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
210. [Umiejętność wroga [163806] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
211. [Umiejętność wroga [163806] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 메인 타겟이라면 [Vibration] 5 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] If it's the main target, inflict +5 [Vibration]
   PL: [OnSucceedAttack] Na główny cel nakłada: [Vibration] 5
212. [Umiejętność wroga [163806] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 서브 타겟 1명에게 [Vibration] 3 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Vibration] against 1 sub-target
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na 1 cel poboczny: [Vibration] 3
213. [Umiejętność wroga [163806] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [Umiejętność wroga [163806] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
215. [Umiejętność wroga [163806] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 서브 타겟에게 다음 턴에 [SweptAwayWei] 1 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [SweptAwayWei]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [SweptAwayWei] = 휩쓸림 / Galestruck
   EN: [UnBrokenCoinOnSucceedAttack] Inflict [SweptAwayWei] against sub-targets next turn
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada na następną turę na cele poboczne: [SweptAwayWei] 1
216. [Umiejętność wroga [163807] (ulepszenie 1) — nazwa] 이 앞을 지나갈 순 없다…!
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].name
   limit: do 40 znaków
   EN: You Shall Not Pass...!
   PL: Tędy nie przejdziesz…!
217. [Umiejętność wroga [163807] (ulepszenie 1) — opis] [Vibration] 위력이 가장 적은 적을 타겟팅 함\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>대상에게 [Vibration]이 없으면,</color></mark></b></u> 기본 위력 -5\n[WhenUse] 대상의 [Vibration] 2당 기본 위력 +1 (최대 5)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>대상에게 [Vibration]이 없으면,</color></mark></b></u> 피해량 90% 감소\n[DefeatDuel] 기본 위력 4 감소\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Vibration], [WhenUse], [BeforeAttack], [DefeatDuel]
   znaczenie tagów: [Vibration] = 진동 / Tremor; [WhenUse] = [사용시] / [On Use]; [BeforeAttack] = [공격 시작 전] / [Before Attack]; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Prioritizes the target with the least [Vibration] Potency\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>If target does not have [Vibration],</color></mark></b></u> Base Power -5\n[WhenUse] Base Power +1 for every 2 [Vibration] on target (max 5)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>If target does not have [Vibration],</color></mark></b></u> deal -90% damage\n[DefeatDuel] Base Power -4\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Atakuje wroga z najniższą mocą efektu [Vibration]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeśli cel nie ma efektu [Vibration]:</color></mark></b></u> moc bazowa -5\n[WhenUse] Moc bazowa +1 za każde 2 punkty efektu [Vibration] celu (maks. 5)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>Jeśli cel nie ma efektu [Vibration]:</color></mark></b></u> obrażenia -90%\n[DefeatDuel] Moc bazowa -4\n[DefeatDuel] Obrażenia tej umiejętności nie przełamują celu
218. [Umiejętność wroga [163807] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
219. [Umiejętność wroga [163807] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Umiejętność wroga [163807] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
221. [Umiejętność wroga [163807] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Umiejętność wroga [163807] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
223. [Umiejętność wroga [163807] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
224. [Umiejętność wroga [163807] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Umiejętność wroga [163807] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Umiejętność wroga [163808] (ulepszenie 1) — nazwa] 광마열공충(狂馬裂空衝)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].name
   limit: do 40 znaków
   EN: Mad Steed's Voidrender
   PL: Szalony rumak rozdziera pustkę
227. [Umiejętność wroga [163808] (ulepszenie 1) — opis] 자신의 잃은 HP 1% 당 피해량 +1% (최대 80%)\n[BeforeAttack] 자신의 체력이 50% 이하라면 가중치 추가로 2 증가\n[BeforeAttack] 자신에게 [LegStrengthHorse]가 없다면, 이 스킬의 피해량 + 120%, 다음 턴에 [Vulnerable] 2를 얻음\n[DefeatDuel] 기본 위력 12 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n, [BeforeAttack], [LegStrengthHorse], [Vulnerable], [DefeatDuel]
   znaczenie tagów: [BeforeAttack] = [공격 시작 전] / [Before Attack]; [LegStrengthHorse] = 각력【오】 / Strider【Wu】; [Vulnerable] = 취약 / Fragile; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: Deal +1% damage for every 1% missing HP on self (max 80%)\n[BeforeAttack] At 50% or less HP, gain +2 more Atk Weight\n[BeforeAttack] If this unit does not have [LegStrengthHorse], this Skill deals +120% damage; then, gain 2 [Vulnerable] next turn\n[DefeatDuel] Base Power -12\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Obrażenia +1% za każdy 1% utraconego HP (maks. 80%)\n[BeforeAttack] Jeśli własne HP wynosi 50% lub mniej: waga ataku jeszcze +2\n[BeforeAttack] Bez efektu [LegStrengthHorse]: obrażenia tej umiejętności +120%, zyskuje na następną turę: [Vulnerable] 2\n[DefeatDuel] Moc bazowa -12\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
228. [Umiejętność wroga [163808] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
229. [Umiejętność wroga [163808] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Burst]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Burst] = 파열 / Rupture
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] Nakłada: [Burst] 5
230. [Umiejętność wroga [163808] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Burst] 5 부여, [Burst] 횟수 5 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Burst]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Burst] = 파열 / Rupture
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Burst] and +5 [Burst] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Burst] 5 (licznik +5)
231. [Umiejętność wroga [163808] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Umiejętność wroga [163808] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 5
233. [Umiejętność wroga [163808] (ulepszenie 1) — moneta 2, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Vibration] 5 부여, [Vibration] 횟수 5 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Vibration] and +5 [Vibration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Vibration] 5 (licznik +5)
234. [Umiejętność wroga [163808] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
235. [Umiejętność wroga [163808] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Umiejętność wroga [163808] (ulepszenie 1) — moneta 4, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
237. [Umiejętność wroga [163808] (ulepszenie 1) — moneta 4, efekt 2 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#3].coindescs[#1].desc
   (powtórzenie elementu 196 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
238. [Umiejętność wroga [163808] (ulepszenie 1) — moneta 4, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1.
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1.
239. [Umiejętność wroga [163901] (ulepszenie 1) — nazwa] 전선참(前旋斬)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163901].levelList[level=1].name
   limit: do 40 znaków
   EN: Frontal Swirl (前旋斬)
   PL: Cięcie z obrotu
240. [Umiejętność wroga [163901] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 5 당, 코인 위력 +1 (최대 2)\n[WhenUse] [SipOfAlcoholJin] 1 얻음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163901].levelList[level=1].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [SipOfAlcoholJin]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞)
   EN: [WhenUse] Coin Power +1 for every 5 [Laceration] on target (max 2)\n[WhenUse] Gain 1 [SipOfAlcoholJin]
   PL: [WhenUse] Moc monety +1 za każde 5 punktów efektu [Laceration] celu (maks. 2)\n[WhenUse] Zyskuje: [SipOfAlcoholJin] 1
241. [Umiejętność wroga [163901] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 3
242. [Umiejętność wroga [163901] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Nakłada: [Laceration] (licznik +2)
243. [Umiejętność wroga [163902] (ulepszenie 1) — nazwa] 인도주(咽道酒)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163902].levelList[level=1].name
   limit: do 60 znaków
   EN: Way of the Open-throat Chugging (咽道酒)
   PL: Picie na rozwartą gardziel
244. [Umiejętność wroga [163902] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 5 당, 코인 위력 +1 (최대 2)\n[WhenUse] [SipOfAlcoholJin] 1 얻음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163902].levelList[level=1].desc
   (powtórzenie elementu 240 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
245. [Umiejętność wroga [163902] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Umiejętność wroga [163902] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] Nakłada: [Laceration] 4
247. [Umiejętność wroga [163902] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] 대상의 [Laceration]이 5 이상이면, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Laceration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Laceration] = 출혈 / Bleed
   EN: [OnSucceedAttack] If target has 5+ [Laceration], inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] Jeśli [Laceration] celu wynosi co najmniej 5, nakłada: [Laceration] (licznik +2)
248. [Umiejętność wroga [163903] (ulepszenie 1) — nazwa] 낙주(落酒)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].name
   limit: do 40 znaków
   EN: Waterfall (落酒)
   PL: Wodospad trunku
249. [Umiejętność wroga [163903] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1\n[WhenUse] 대상의 [DrunkBlood] 당, 기본 위력 +1 (최대 2)\n[WinDuel] [SipOfAlcoholJin] 1 얻음\n[DefeatDuel] [SipOfAlcoholJin] 2 감소
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DrunkBlood], [WinDuel], [SipOfAlcoholJin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DrunkBlood] = 혈주(血注) / Bloodpour (血注); [WinDuel] = [합 승리시] / [Clash Win]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] If target has 5+ [Laceration], Coin Power +1\n[WhenUse] Base Power +1 for every [DrunkBlood] Count on target (max 2)\n[WinDuel] Gain 1 [SipOfAlcoholJin]\n[DefeatDuel] Lose 2 [SipOfAlcoholJin]
   PL: [WhenUse] Jeśli [Laceration] celu wynosi co najmniej 5: moc monety +1\n[WhenUse] Moc bazowa +1 za każdy punkt efektu [DrunkBlood] celu (maks. 2)\n[WinDuel] Zyskuje: [SipOfAlcoholJin] 1\n[DefeatDuel] [SipOfAlcoholJin] -2
250. [Umiejętność wroga [163903] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
251. [Umiejętność wroga [163903] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
252. [Umiejętność wroga [163903] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [Umiejętność wroga [163903] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Umiejętność wroga [163903] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Umiejętność wroga [163903] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].coinlist[#2].coindescs[#1].desc
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Umiejętność wroga [163903] (ulepszenie 1) — moneta 3, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] (licznik +3)
257. [Umiejętność wroga [163904] (ulepszenie 1) — nazwa] 취(取)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163904].levelList[level=1].name
   limit: do 40 znaków
   EN: Drunklaim (取)
   PL: Pochwycenie
258. [Umiejętność wroga [163904] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 5 당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [DrunkBlood] 당, 기본 위력 +1 (최대 2)\n[WhenUse] [SipOfAlcoholJin]이 3 이상이면, 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163904].levelList[level=1].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DrunkBlood], [SipOfAlcoholJin], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DrunkBlood] = 혈주(血注) / Bloodpour (血注); [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Coin Power +1 for every 5 [Laceration] on target (max 2)\n[WhenUse] Base Power +1 for every [DrunkBlood] on target (max 2)\n[WhenUse] At 3+ [SipOfAlcoholJin], convert all Coins to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc monety +1 za każde 5 punktów efektu [Laceration] celu (maks. 2)\n[WhenUse] Moc bazowa +1 za każdy punkt efektu [DrunkBlood] celu (maks. 2)\n[WhenUse] Jeśli [SipOfAlcoholJin] wynosi co najmniej 3, wszystkie monety to monety typu: [SuperCoin]\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
259. [Umiejętność wroga [163904] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 242 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Umiejętność wroga [163904] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Umiejętność wroga [163904] (ulepszenie 1) — moneta 3, efekt 1 — opis] 대상의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 20%)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163904].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Deal +1% damage for every ([Laceration] + [Laceration] Count) on the target (max 20%)
   PL: Obrażenia +1% za każdy punkt sumy mocy i licznika [Laceration] celu (maks. 20%)
262. [Umiejętność wroga [163904] (ulepszenie 1) — moneta 3, efekt 2 — opis] [OnSucceedAttack] 자신의 [SipOfAlcoholJin]이 3 이상이면, 이 코인 1회 재사용 (스킬당 1회)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163904].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SipOfAlcoholJin]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞)
   EN: [OnSucceedAttack] If this unit has 3+ [SipOfAlcoholJin], reuse this Skill once (once per Skill)
   PL: [OnSucceedAttack] Jeśli [SipOfAlcoholJin] na sobie wynosi co najmniej 3, ta moneta jest użyta ponownie 1 raz (1 raz na umiejętność)
263. [Umiejętność wroga [163905] (ulepszenie 1) — nazwa] 진진종참(眞鎭終斬)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].name
   limit: do 50 znaków
   EN: True Decapitation Deathblow (眞鎭終斬)
   PL: Ostateczne ścięcie
264. [Umiejętność wroga [163905] (ulepszenie 1) — opis] [WhenUse] 대상의 [Laceration] 6 당, 코인 위력 +5 (최대 10)\n[WhenUse] 메인 대상에게 [DrunkBlood]가 있으면, 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Laceration], [DrunkBlood], [SuperCoin], [DefeatDuel]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Laceration] = 출혈 / Bleed; [DrunkBlood] = 혈주(血注) / Bloodpour (血注); [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin; [DefeatDuel] = [합 패배] / [Clash Lose]
   EN: [WhenUse] Coin Power +5 for every 6 [Laceration] on target (max 10)\n[WhenUse] If target has [DrunkBlood], convert all Coins to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc monety +5 za każde 6 punktów efektu [Laceration] celu (maks. 10)\n[WhenUse] Jeśli główny cel ma efekt [DrunkBlood], wszystkie monety to monety typu: [SuperCoin]\n[DefeatDuel] Obrażenia -80%, a obrażenia tej umiejętności nie przełamują celu
265. [Umiejętność wroga [163905] (ulepszenie 1) — moneta 1, efekt 1 — opis] 대상의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 100%)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [Laceration]
   znaczenie tagów: [Laceration] = 출혈 / Bleed
   EN: Deal +1% damage for every ([Laceration] + [Laceration] Count) on the target (max 100%)
   PL: Obrażenia +1% za każdy punkt sumy mocy i licznika [Laceration] celu (maks. 100%)
266. [Umiejętność wroga [163905] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상의 [DrunkBlood] 당 피해량 +10% (최대 50%)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [DrunkBlood]
   znaczenie tagów: [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: Deal +10% damage for every [DrunkBlood] on target (max 50%)
   PL: Obrażenia +10% za każdy punkt efektu [DrunkBlood] celu (maks. 50%)
267. [Umiejętność wroga [163905] (ulepszenie 1) — moneta 1, efekt 3 — opis] [OnSucceedAttack] [SipOfAlcoholJin] 2 얻음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SipOfAlcoholJin]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞)
   EN: [OnSucceedAttack] Gain 2 [SipOfAlcoholJin]
   PL: [OnSucceedAttack] Zyskuje: [SipOfAlcoholJin] 2
268. [Umiejętność wroga [163905] (ulepszenie 1) — moneta 1, efekt 4 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [DrunkBlood] 수치 x 5)%만큼 색욕 피해
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [DrunkBlood]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: [OnSucceedAttack] Deal (([DrunkBlood] on target x 5)% of this Coin's final damage) Lust damage
   PL: [OnSucceedAttack] Obrażenia od Żądzy równe ([DrunkBlood] celu x 5)% końcowych obrażeń tej monety
269. [Umiejętność wroga [163906] (ulepszenie 1) — nazwa] 취고(醉靠)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163906].levelList[level=1].name
   limit: do 40 znaków
   EN: Intoxicated Leaning (醉靠)
   PL: Pijackie oparcie
270. [Umiejętność wroga [163906] (ulepszenie 1) — opis] [WhenUse] 자신의 [SipOfAlcoholJin]당 보호막 100 얻음 (최대 500)\n[WhenUse] 대상에게 [DrunkBlood] 가 있으면 [Laceration] 5 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163906].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [SipOfAlcoholJin], [DrunkBlood], [Laceration]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [DrunkBlood] = 혈주(血注) / Bloodpour (血注); [Laceration] = 출혈 / Bleed
   EN: [WhenUse] Gain 100 Shield for every [SipOfAlcoholJin] on self (max 500)\n[WhenUse] If target has [DrunkBlood], inflict 5 [Laceration]
   PL: [WhenUse] Zyskuje 100 pkt Tarczy za każdy punkt efektu [SipOfAlcoholJin] na sobie (maks. 500)\n[WhenUse] Jeśli cel ma efekt [DrunkBlood], nakłada: [Laceration] 5
271. [Umiejętność wroga [163907] (ulepszenie 1) — nazwa] 취회공(醉回攻)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163907].levelList[level=1].name
   limit: do 50 znaków
   EN: Drunken Returning Strike (醉回攻)
   PL: Pijacki kontratak z obrotu
272. [Umiejętność wroga [163907] (ulepszenie 1) — opis] [DuelCounter]\n[WhenUse] 자신의 [SipOfAlcoholJin]당 피해량 +20% (최대 100%)\n[WhenUse] 대상에게 [DrunkBlood]가 있으면, 피해량 +50%
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163907].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [DuelCounter], [WhenUse], [SipOfAlcoholJin], [DrunkBlood]
   znaczenie tagów: [DuelCounter] = [합 가능 반격] / [Clashable Counter]; [WhenUse] = [사용시] / [On Use]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: [DuelCounter]\n[WhenUse] Deal +20% damage for every [SipOfAlcoholJin] on self (max 100%)\n[WhenUse] If target has [DrunkBlood], deal +50% damage
   PL: [DuelCounter]\n[WhenUse] Obrażenia +20% za każdy punkt efektu [SipOfAlcoholJin] na sobie (maks. 100%)\n[WhenUse] Jeśli cel ma efekt [DrunkBlood]: obrażenia +50%
273. [Umiejętność wroga [163907] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [SlashResistDown] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [SlashResistDown]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [SlashResistDown] = 참격 내성 약화 / Slash Resist Down
   EN: [OnSucceedAttack] Inflict 2 [SlashResistDown] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [SlashResistDown] 2
274. [Umiejętność wroga [163907] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [DrunkBlood] 수치 x 5)%만큼 색욕 피해
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163907].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Umiejętność wroga [163908] (ulepszenie 1) — nazwa] 진 - 진진종참(眞-眞鎭終斬)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163908].levelList[level=1].name
   limit: do 70 znaków
   EN: Ultimate True Decapitation Deathblow (眞-眞鎭終斬)
   PL: Prawda - Ostateczne ścięcie
276. [Umiejętność wroga [163908] (ulepszenie 1) — opis] 가시춘을 타겟으로 함\n[CantChangeTarget]\n[WhenUse] 자신의 속도가 대상보다 높으면 코인 위력 +1\n[WhenUse] 자신의 [SipOfAlcoholJin] 당, 다음 턴에 [AttackUp] 1, [Agility] 1 획득 (최대 3)\n[WinDuel] 공격 가중치 7 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163908].levelList[level=1].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n, [CantChangeTarget], [WhenUse], [SipOfAlcoholJin], [AttackUp], [Agility], [WinDuel]
   znaczenie tagów: [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]; [WhenUse] = [사용시] / [On Use]; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [AttackUp] = 공격 레벨 증가 / Offense Level Up; [Agility] = 신속 / Haste; [WinDuel] = [합 승리시] / [Clash Win]
   EN: Prioritizes Jia Xichun\n[CantChangeTarget]\n[WhenUse] If this unit's Speed is faster than the target's, Coin Power +1\n[WhenUse] Gain 1 [AttackUp] and 1 [Agility] next turn for every [SipOfAlcoholJin] on self (max 3)\n[WinDuel] Gain +7 Atk Weight
   PL: Atakuje Jia Xichun\n[CantChangeTarget]\n[WhenUse] Jeśli własna szybkość jest wyższa niż szybkość celu: moc monety +1\n[WhenUse] Za każdy punkt efektu [SipOfAlcoholJin] na sobie zyskuje na następną turę: [AttackUp] 1, [Agility] 1 (maks. 3)\n[WinDuel] Waga ataku +7
277. [Umiejętność wroga [163908] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163908].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
278. [Umiejętność wroga [163908] (ulepszenie 1) — moneta 1, efekt 2 — opis] 대상의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 100%)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163908].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Umiejętność wroga [163908] (ulepszenie 1) — moneta 1, efekt 3 — opis] 대상의 [DrunkBlood] 당 피해량 +10% (최대 50%)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163908].levelList[level=1].coinlist[#0].coindescs[#2].desc
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Umiejętność wroga [163908] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163908].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Laceration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Laceration] = 출혈 / Bleed
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [Laceration] 10
281. [Umiejętność wroga [163908] (ulepszenie 1) — moneta 1, efekt 5 — opis] [UnBrokenCoinOnSucceedAttack] 이 코인 최종 피해량의 (대상의 [DrunkBlood] 수치 x 10)%만큼 색욕 피해
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163908].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [DrunkBlood]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: [UnBrokenCoinOnSucceedAttack] Deal (([DrunkBlood] on target x 10)% of this Coin's final damage) Lust damage
   PL: [UnBrokenCoinOnSucceedAttack] Obrażenia od Żądzy równe ([DrunkBlood] celu x 10)% końcowych obrażeń tej monety
282. [Umiejętność wroga [163909] (ulepszenie 1) — nazwa] 낙취참(落醉斬)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163909].levelList[level=1].name
   limit: do 50 znaków
   EN: Drunken Decapitation Bladefall (落醉斬)
   PL: Pijackie cięcie z góry
283. [Umiejętność wroga [163909] (ulepszenie 1) — opis] [WhenUse] 자신의 [Breath] 5 당, 기본 위력 +1 (최대 2)\n[WhenUse] 자신의 속도가 대상보다 높으면 코인 위력 +1
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163909].levelList[level=1].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [Breath]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Breath] = 호흡 / Poise
   EN: [WhenUse] Base Power +1 for every 5 [Breath] on self (max 2)\n[WhenUse] If this unit's Speed is faster than the target's, Coin Power +1
   PL: [WhenUse] Moc bazowa +1 za każde 5 punktów efektu [Breath] na sobie (maks. 2)\n[WhenUse] Jeśli własna szybkość jest wyższa niż szybkość celu: moc monety +1
284. [Umiejętność wroga [163909] (ulepszenie 1) — moneta 1, efekt 1 — opis] 진 - 진진종참(眞-眞鎭終斬)의 피해량 + 20%
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163909].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: Ultimate True Decapitation Deathblow (眞-眞鎭終斬) deals +20% damage
   PL: Obrażenia umiejętności Prawda - Ostateczne ścięcie +20%
285. [Umiejętność wroga [163909] (ulepszenie 1) — moneta 1, efekt 2 — opis] [CriticalOnSucceedAttack] 이 코인 재사용 (최대 5회)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163909].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [CriticalOnSucceedAttack]
   znaczenie tagów: [CriticalOnSucceedAttack] = [크리티컬 적중 시] / [On Crit]
   EN: [CriticalOnSucceedAttack] Reuse this Coin (5 times max)
   PL: [CriticalOnSucceedAttack] Ta moneta jest użyta ponownie (maks. 5 razy)
286. [Umiejętność wroga [163910] (ulepszenie 1) — nazwa] 취영보(醉影步)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163910].levelList[level=1].name
   limit: do 40 znaków
   EN: Drunken Shadowwalking (醉影步)
   PL: Pijacki krok cienia
287. [Umiejętność wroga [163910] (ulepszenie 1) — opis] [WhenUse] 현재 생존한 아군 2명 당 기본 위력 +6 (최대 12)\n[OnSucceedEvade] [Breath] 3 얻음\n[EndBattle] [Breath] 횟수 2 얻음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163910].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [OnSucceedEvade], [Breath], [EndBattle]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [OnSucceedEvade] = [회피 성공시] / [On Evade]; [Breath] = 호흡 / Poise; [EndBattle] = [턴 종료 시] / [Turn End]
   EN: [WhenUse] Base Power +6 for every 2 surviving ally (max 12)\n[OnSucceedEvade] Gain 3 [Breath]\n[EndBattle] Gain +2 [Breath] Count
   PL: [WhenUse] Moc bazowa +6 za każdych 2 obecnie żyjących sojuszników (maks. 12)\n[OnSucceedEvade] Zyskuje: [Breath] 3\n[EndBattle] Zyskuje: [Breath] (licznik +2)

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Abnormality_Mirror8-extreme
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Abnormality_Mirror8-extreme.json`

288. [Umiejętność wroga [163501] (ulepszenie 1) — nazwa] 봄의 탄생
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163501].levelList[level=1].name
   limit: do 40 znaków
   EN: Spring's Genesis
   PL: Narodziny wiosny
289. [Umiejętność wroga [163501] (ulepszenie 1) — opis] [EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상의 정신력 -5</color></mark></b></u>\n- [FlowerLaurelWreathMirror]을 보유한 대상은 제외
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [EndSkill], [FlowerLaurelWreathMirror]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [FlowerLaurelWreathMirror] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: [EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Target loses 5 SP</color></mark></b></u>\n- Except targets that have [FlowerLaurelWreathMirror]
   PL: [EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Poczytalność celu -5</color></mark></b></u>\n- Nie dotyczy celów z efektem [FlowerLaurelWreathMirror]
290. [Umiejętność wroga [163501] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Umiejętność wroga [163501] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] Nakłada: [Sinking] (licznik +3)
292. [Umiejętność wroga [163501] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Umiejętność wroga [163501] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada: [Vibration] (licznik +3)
294. [Umiejętność wroga [163502] (ulepszenie 1) — nazwa] 가을의 저뭄
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163502].levelList[level=1].name
   limit: do 40 znaków
   EN: Autumn's Passing
   PL: Zmierzch jesieni
295. [Umiejętność wroga [163502] (ulepszenie 1) — opis] [EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상의 정신력 -5</color></mark></b></u>\n- [FlowerLaurelWreathMirror]을 보유한 대상은 제외
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163502].levelList[level=1].desc
   (powtórzenie elementu 289 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Umiejętność wroga [163502] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 2
297. [Umiejętność wroga [163502] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [Umiejętność wroga [163503] (ulepszenie 1) — nazwa] 사람이 되고 싶었던 인형
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163503].levelList[level=1].name
   limit: do 50 znaków
   EN: A Doll Who Yearned to be Human
   PL: Lalka, która chciała być człowiekiem
299. [Umiejętność wroga [163503] (ulepszenie 1) — opis] [WhenUse] 대상의 [Vibration] 위력과 [Sinking] 위력의 합 3당 최종 위력 +1 (최대 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상의 정신력 -10</color></mark></b></u>\n- [FlowerLaurelWreathMirror]을 보유한 대상은 제외
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163503].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Vibration], [Sinking], [EndSkill], [FlowerLaurelWreathMirror]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [EndSkill] = [공격 종료시] / [Attack End]; [FlowerLaurelWreathMirror] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: [WhenUse] Final Power +1 for every 3 ([Vibration] Potency + [Sinking] Potency) on target (max 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Target loses 10 SP</color></mark></b></u>\n- Does not activate for targets that have [FlowerLaurelWreathMirror]
   PL: [WhenUse] Za każde 3 pkt sumy mocy [Vibration] i mocy [Sinking] celu: moc końcowa +1 (maks. 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Poczytalność celu -10</color></mark></b></u>\n- Nie dotyczy celów z efektem [FlowerLaurelWreathMirror]
300. [Umiejętność wroga [163503] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
301. [Umiejętność wroga [163503] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 대상의 [Sinking] 위력만큼 정신력 피해
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Deal SP damage equal to [Sinking] Potency on target
   PL: [OnSucceedAttack] Zadaje obrażenia Poczytalności równe mocy efektu [Sinking] celu
302. [Umiejętność wroga [163504] (ulepszenie 1) — nazwa] 인형이 되고 싶었던 사람
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].name
   limit: do 50 znaków
   EN: A Human Who Yearned to be a Doll
   PL: Człowiek, który chciał być lalką
303. [Umiejętność wroga [163504] (ulepszenie 1) — opis] [WideAreaRampage]\n[WhenUse] 메인 타겟의 [Vibration] 위력과 [Sinking] 위력의 합 3당 최종 위력 +1 (최대 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>모든 대상의 정신력 -10</color></mark></b></u>\n- [FlowerLaurelWreathMirror]을 보유한 대상은 제외
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WideAreaRampage], [WhenUse], [Vibration], [Sinking], [EndSkill], [FlowerLaurelWreathMirror]
   znaczenie tagów: [WideAreaRampage] = 광역 난사 / Unfocused Volley; [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [EndSkill] = [공격 종료시] / [Attack End]; [FlowerLaurelWreathMirror] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: [WideAreaRampage]\n[WhenUse] Final Power +1 for every 3 ([Vibration] Potency + [Sinking] Potency) on the main target (max 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>All targets lose 10 SP</color></mark></b></u>\n- Does not activate for targets that have [FlowerLaurelWreathMirror]
   PL: [WideAreaRampage]\n[WhenUse] Za każde 3 pkt sumy mocy [Vibration] i mocy [Sinking] głównego celu: moc końcowa +1 (maks. 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Poczytalność wszystkich celów -10</color></mark></b></u>\n- Nie dotyczy celów z efektem [FlowerLaurelWreathMirror]
304. [Umiejętność wroga [163504] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Umiejętność wroga [163504] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [AlriuneSillageMirror] 5 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AlriuneSillageMirror]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AlriuneSillageMirror] = 잔향 / Faint Aroma
   EN: [OnSucceedAttack] Inflict 5 [AlriuneSillageMirror]
   PL: [OnSucceedAttack] Nakłada: [AlriuneSillageMirror] 5
306. [Umiejętność wroga [163504] (ulepszenie 1) — moneta 2, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Umiejętność wroga [163504] (ulepszenie 1) — moneta 2, efekt 2 — opis] [OnSucceedAttack] [AlriuneSillageMirror] 5 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Umiejętność wroga [163504] (ulepszenie 1) — moneta 3, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
309. [Umiejętność wroga [163504] (ulepszenie 1) — moneta 3, efekt 2 — opis] 이 코인은 모든 공격 대상에게 적중함
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin hits all targets of the attack
   PL: Ta moneta trafia wszystkie cele ataku
310. [Umiejętność wroga [163504] (ulepszenie 1) — moneta 3, efekt 3 — opis] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 1
311. [Umiejętność wroga [163504] (ulepszenie 1) — moneta 3, efekt 4 — opis] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#2].coindescs[#3].desc
   (powtórzenie elementu 300 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Umiejętność wroga [163505] (ulepszenie 1) — nazwa] 좋은 향기가 나는 월계관
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163505].levelList[level=1].name
   limit: do 40 znaków
   EN: Fragrant Laurel Wreath
   PL: Wonny wieniec laurowy
313. [Umiejętność wroga [163505] (ulepszenie 1) — opis] <color=#ff6000><mark color=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</color></mark></b></u>\n이 스킬은 피해를 주지 않고, 대상의 [Sinking]을 발동 시키지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상에게 [FlowerLaurelWreathMirror]을 부여함 (턴당 1회)</color></mark></b></u>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163505].levelList[level=1].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [Sinking], [EndSkill], [FlowerLaurelWreathMirror]
   znaczenie tagów: [Sinking] = 침잠 / Sinking; [EndSkill] = [공격 종료시] / [Attack End]; [FlowerLaurelWreathMirror] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: <color=#ff6000><mark color=#ff000040><b><u>Can Clash with this Skill regardless of Speed</color></mark></b></u>\nThis Skill does not deal damage and does not activate [Sinking] on target\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Apply [FlowerLaurelWreathMirror] on target (once per turn)</color></mark></b></u>
   PL: <color=#ff6000><mark color=#ff000040><b><u>Z tą umiejętnością można wejść w starcie bez względu na szybkość</color></mark></b></u>\nTa umiejętność nie zadaje obrażeń i nie wywołuje efektu [Sinking] celu\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Nakłada na cel: [FlowerLaurelWreathMirror] (1 raz na turę)</color></mark></b></u>
314. [Umiejętność wroga [163505] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Umiejętność wroga [163505] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] 대상의 정신력 20 회복
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163505].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Target heals 20 SP
   PL: [OnSucceedAttack] Cel odzyskuje 20 pkt Poczytalności
316. [Umiejętność wroga [163506] (ulepszenie 1) — nazwa] 흙으로 돌아가고자 하는 소망을 품고
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163506].levelList[level=1].name
   limit: do 60 znaków
   EN: Bearing the hope to return to dust...
   PL: W nadziei powrotu do prochu…
317. [Umiejętność wroga [163506] (ulepszenie 1) — opis] [WhenUse] 메인 타겟의 [Vibration] 위력과 [Sinking] 위력의 합 3당 최종 위력 +1 (최대 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>메인 타겟에게 [FlowerLaurelWreathMirror]이 없으면, 최종 위력 +5</color></mark></b></u>\n[DefeatDuel]\n- 피해량 80%만큼 감소\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Sinking]을 발동 시키지 않음\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>모든 대상의 정신력 -10</color></mark></b></u>\n- [FlowerLaurelWreathMirror]을 보유한 대상은 제외\n[EndSkillAll] 자신의 [AlriunePetal]을 0으로 초기화
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163506].levelList[level=1].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [WhenUse], [Vibration], [Sinking], [FlowerLaurelWreathMirror], [DefeatDuel], [EndSkill], [EndSkillAll], [AlriunePetal]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [Vibration] = 진동 / Tremor; [Sinking] = 침잠 / Sinking; [FlowerLaurelWreathMirror] = 속죄의 월계관 / Laurel Wreath of Atonement; [DefeatDuel] = [합 패배] / [Clash Lose]; [EndSkill] = [공격 종료시] / [Attack End]; [EndSkillAll] = [스킬 종료시] / [Skill End]; [AlriunePetal] = 꽃잎 / Petals
   EN: [WhenUse] Final Power +1 for every 3 ([Vibration] Potency + [Sinking] Potency) on the main target (max 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>If the main target does not have [FlowerLaurelWreathMirror], Final Power +5</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Sinking] on target\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>All targets lose 10 SP</color></mark></b></u>\n- Does not activate for targets that have [FlowerLaurelWreathMirror]\n[EndSkillAll] Reset [AlriunePetal] on self to 0 Stack
   PL: [WhenUse] Za każde 3 pkt sumy mocy [Vibration] i mocy [Sinking] głównego celu: moc końcowa +1 (maks. 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeśli główny cel nie ma efektu [FlowerLaurelWreathMirror]: moc końcowa +5</color></mark></b></u>\n[DefeatDuel]\n- Obrażenia -80%\n- Obrażenia tej umiejętności nie przełamują celu\n- Nie wywołuje efektu [Sinking] celu\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Poczytalność wszystkich celów -10</color></mark></b></u>\n- Nie dotyczy celów z efektem [FlowerLaurelWreathMirror]\n[EndSkillAll] [AlriunePetal] na sobie spada do 0
318. [Umiejętność wroga [163506] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Umiejętność wroga [163506] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [AlriuneSillageMirror]만큼 [Vibration] 위력 부여 (각자 적용)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163506].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AlriuneSillageMirror], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AlriuneSillageMirror] = 잔향 / Faint Aroma; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Inflict [Vibration] Potency equal to [AlriuneSillageMirror] on target (calculated per-target)
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada moc efektu [Vibration] równą wartości efektu [AlriuneSillageMirror] celu (dla każdego celu osobno)
320. [Umiejętność wroga [163506] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] 대상의 [AlriuneSillageMirror]만큼 [Sinking] 위력 부여 (각자 적용)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163506].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [AlriuneSillageMirror], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [AlriuneSillageMirror] = 잔향 / Faint Aroma; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict [Sinking] Potency equal to [AlriuneSillageMirror] on target (calculated per-target)
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada moc efektu [Sinking] równą wartości efektu [AlriuneSillageMirror] celu (dla każdego celu osobno)
321. [Umiejętność wroga [163506] (ulepszenie 1) — moneta 1, efekt 4 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163506].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [VibrationExplosion], [Vibration]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [Vibration] = 진동 / Tremor
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [UnBrokenCoinOnSucceedAttack] Wywołuje: [VibrationExplosion]. [Vibration] celu: licznik -1
322. [Umiejętność wroga [163507] (ulepszenie 1) — nazwa] 살고자 하는 모든 것들과 무덤으로 돌아가리
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163507].levelList[level=1].name
   limit: do 90 znaków
   EN: ... It shall go back to the grave with all that desires to live
   PL: …wróci do grobu ze wszystkim, co pragnie żyć
323. [Umiejętność wroga [163507] (ulepszenie 1) — opis] [CantDuel] [CantChangeTarget]\n이 스킬은 대상의 수비 스킬을 발동 시키지 않음\n대상이 패닉 또는 침식 상태가 아니면 공격이 취소됨
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163507].levelList[level=1].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [CantDuel], [CantChangeTarget]
   znaczenie tagów: [CantDuel] = [합 불가능] / [Unclashable]; [CantChangeTarget] = [대상 변경 불가] / [Target Fixed]
   EN: [CantDuel] [CantChangeTarget]\nThis Skill does not trigger the target's Defense Skill\nIf target is not Panicked or Corroded, cancel this attack
   PL: [CantDuel] [CantChangeTarget]\nTa umiejętność nie uruchamia umiejętności obronnej celu\nJeśli cel nie jest w stanie Paniki ani Korozji, atak zostaje anulowany
324. [Umiejętność wroga [163507] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] 대상 최대 체력의 120%만큼 고정 피해
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163507].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]
   EN: [OnSucceedAttack] Deal fixed damage equal to 120% of target's max HP
   PL: [OnSucceedAttack] Stałe obrażenia równe 120% maks. HP celu
325. [Umiejętność wroga [163508] (ulepszenie 1) — nazwa] 모두의 마음 속 욕망이 꽃으로 대체될 때가 온다면...
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163508].levelList[level=1].name
   limit: do 90 znaków
   EN: When flowers substitute all the desire in everyone's hearts...
   PL: Gdy kwiaty zastąpią żądze we wszystkich sercach…
326. [Umiejętność wroga [163508] (ulepszenie 1) — opis] 속도에 상관없이 이 스킬과 합을 할 수 있음\n이 스킬은 피해를 주지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상의 정신력 -25</color></mark></b></u>\n- [FlowerLaurelWreathMirror]을 보유한 대상은 제외
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163508].levelList[level=1].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [EndSkill], [FlowerLaurelWreathMirror]
   znaczenie tagów: [EndSkill] = [공격 종료시] / [Attack End]; [FlowerLaurelWreathMirror] = 속죄의 월계관 / Laurel Wreath of Atonement
   EN: Can Clash with this Skill regardless of Speed\nThis Skill does not deal damage\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Target loses 25 SP</color></mark></b></u>\n- Except targets that have [FlowerLaurelWreathMirror]
   PL: Z tą umiejętnością można wejść w starcie bez względu na szybkość\nTa umiejętność nie zadaje obrażeń\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Poczytalność celu -25</color></mark></b></u>\n- Nie dotyczy celów z efektem [FlowerLaurelWreathMirror]
327. [Umiejętność wroga [163508] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163508].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [Umiejętność wroga [163508] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] 침잠 10 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163508].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: Zatonięcie 10
329. [Umiejętność wroga [163601] (ulepszenie 1) — nazwa] 꽃무더기
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163601].levelList[level=1].name
   limit: do 40 znaków
   EN: Flower Mound
   PL: Kopiec kwiatów
330. [Umiejętność wroga [163601] (ulepszenie 1) — opis] 이 스킬의 피해는 0으로 고정됨
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163601].levelList[level=1].desc
   limit: do 120 znaków
   EN: This Skill's damage is fixed to 0
   PL: Obrażenia tej umiejętności zawsze wynoszą 0
331. [Umiejętność wroga [163601] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [AlriuneSillageMirror] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [AlriuneSillageMirror]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [AlriuneSillageMirror] = 잔향 / Faint Aroma
   EN: [OnSucceedAttack] Inflict 1 [AlriuneSillageMirror]
   PL: [OnSucceedAttack] Nakłada: [AlriuneSillageMirror] 1
332. [Umiejętność wroga [163601] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [AlriuneSillageMirror] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Umiejętność wroga [163602] (ulepszenie 1) — nazwa] 마음의 균열
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163602].levelList[level=1].name
   limit: do 40 znaków
   EN: A Crack in the Heart
   PL: Pęknięcie w sercu
334. [Umiejętność wroga [163602] (ulepszenie 1) — opis] 이 스킬의 피해는 0으로 고정됨\n[WhenUse] 대상의 부정적인 효과의 위력 합 3개당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163602].levelList[level=1].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]
   EN: This Skill's damage is fixed to 0\n[WhenUse] Final Power +1 for every 3 (sum of Potency of negative effects on target) (max 2)
   PL: Obrażenia tej umiejętności zawsze wynoszą 0\n[WhenUse] Za każde 3 pkt sumy mocy negatywnych efektów celu: moc końcowa +1 (maks. 2)
335. [Umiejętność wroga [163602] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Sinking]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Sinking] = 침잠 / Sinking
   EN: [OnSucceedAttack] Inflict 4 [Sinking]
   PL: [OnSucceedAttack] Nakłada: [Sinking] 4
336. [Umiejętność wroga [163602] (ulepszenie 1) — moneta 1, efekt 2 — opis] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vibration]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vibration] = 진동 / Tremor
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] Nakłada: [Vibration] 4
337. [Umiejętność wroga [163602] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [OnSucceedAttack], [Vulnerable]
   znaczenie tagów: [OnSucceedAttack] = [적중시] / [On Hit]; [Vulnerable] = 취약 / Fragile
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] Nakłada na następną turę: [Vulnerable] 1
338. [Umiejętność wroga [163603] (ulepszenie 1) — nazwa] 휘감아드는 절망
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163603].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangling Despair
   PL: Oplatająca rozpacz
339. [Umiejętność wroga [163603] (ulepszenie 1) — opis] 이 스킬의 피해는 0으로 고정됨\n[WhenUse] 대상의 부정적인 효과의 합 3개당 최종 위력 +1 (최대 3)\n[DefeatDuel]\n- 대상의 [Sinking]을 발동 시키지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163603].levelList[level=1].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n, [WhenUse], [DefeatDuel], [Sinking]
   znaczenie tagów: [WhenUse] = [사용시] / [On Use]; [DefeatDuel] = [합 패배] / [Clash Lose]; [Sinking] = 침잠 / Sinking
   EN: This Skill's damage is fixed to 0\n[WhenUse] Final Power +1 for every 3 types of negative effects on target (max 3)\n[DefeatDuel]\n- Does not activate [Sinking] on target
   PL: Obrażenia tej umiejętności zawsze wynoszą 0\n[WhenUse] Za każde 3 pkt sumy negatywnych efektów celu: moc końcowa +1 (maks. 3)\n[DefeatDuel]\n- Nie wywołuje efektu [Sinking] celu
340. [Umiejętność wroga [163603] (ulepszenie 1) — moneta 1, efekt 1 — opis] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Umiejętność wroga [163603] (ulepszenie 1) — moneta 1, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   (powtórzenie elementu 321 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
342. [Umiejętność wroga [163603] (ulepszenie 1) — moneta 1, efekt 3 — opis] [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>대상의 [Sinking] 위력만큼 정신력 피해</color></mark></b></u>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163603].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, [UnBrokenCoinOnSucceedAttack], [Sinking]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [Sinking] = 침잠 / Sinking
   EN: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>Deal SP damage equal to [Sinking] Potency on target</color></mark></b></u>
   PL: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>Zadaje obrażenia Poczytalności równe mocy efektu [Sinking] celu</color></mark></b></u>

## [podstawowe] Umiejętności wrogów / Anomalii — Skills_Enemy-schema
- grupa rozdziału/trybu: `podstawowe` · plik: `Skills_Enemy-schema.json`

343. [Umiejętność wroga [600501] (ulepszenie 1) — nazwa] 다들 집합
   źródło: Skills_Enemy-schema.json :: dataList[id=600501].levelList[level=1].name
   limit: do 40 znaków
   EN: Assemble
   PL: Wszyscy na zbiórkę
344. [Umiejętność wroga [600501] (ulepszenie 1) — opis] [StartBattle] 다음 턴에 아군 2명 소환 (턴당 1회)
   źródło: Skills_Enemy-schema.json :: dataList[id=600501].levelList[level=1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [StartBattle]
   znaczenie tagów: [StartBattle] = [전투 시작시] / [Combat Start]
   EN: [StartBattle] Summon 2 allies next turn (once per turn)
   PL: [StartBattle] W następnej turze przywołuje 2 sojuszników (1 raz na turę)

## [podstawowe] Pasywka wroga: Passives_Abnormality-cultivation-re
- plik gry: `Passives_Abnormality-cultivation-re.json`

345. [[podstawowe] Pasywka wroga [163801] — nazwa] 전 흑수 - 오 필두
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163801].name
   limit: do 40 znaków
   EN: Former Heishou - Wu Adept
   PL: Były Heishou - Przodownik Gałęzi Wu
346. [[podstawowe] Pasywka wroga [163801] — opis] 스테이지 시작 시 정신력이 -15로 감소하고, [LegStrengthHorse] 3, [CrazyWeiBokGak] 1 얻음\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50% (소수점 버림)\n\n자신의 [SuperCoin]이 파괴된 채 적중시, 대상의 [Burst] 효과를 발동하지 않음 (횟수 차감 없음)\n\n흐트러진 적에게 피해량 +50%
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163801].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [LegStrengthHorse], [CrazyWeiBokGak], [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [SuperCoin]
   znaczenie tagów: [LegStrengthHorse] = 각력【오】 / Strider【Wu】; [CrazyWeiBokGak] = 광폭화 / Berserking; [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [SuperCoin] = 파괴 불가 코인 / Unbreakable Coin
   EN: Encounter Start: reset this unit's SP to -15 and gain 3 [LegStrengthHorse] and 1 [CrazyWeiBokGak]\nTake -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] (rounded down)\n\nIf this unit hits with a Cracked [SuperCoin], it does not activate the target's [Burst] effect (does not consume Count either)\n\nDeal +50% damage against Staggered enemies
   PL: Na początku etapu Poczytalność spada do -15, zyskuje: [LegStrengthHorse] 3, [CrazyWeiBokGak] 1\nObrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50% (z zaokrągleniem w dół)\n\nTrafienie zniszczoną własną monetą typu [SuperCoin] nie wywołuje efektu [Burst] celu (licznik nie spada)\n\nObrażenia zadawane przełamanym wrogom +50%
347. [[podstawowe] Pasywka wroga [163802] — nazwa] 짓밟아서… 으깨드리겠습니다
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163802].name
   limit: do 60 znaków
   EN: I will trample... and crush you to mulch
   PL: Stratuję… i zmiażdżę na miazgę
348. [[podstawowe] Pasywka wroga [163802] — opis] 자신에게 [LegStrengthHorse]가 있으면, [VibrationExplosion]을 적중 시킬 때 마다 대상이 메인 타겟이면 [ConcussionWei]을 1 부여함
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163802].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: [LegStrengthHorse], [VibrationExplosion], [ConcussionWei]
   znaczenie tagów: [LegStrengthHorse] = 각력【오】 / Strider【Wu】; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [ConcussionWei] = 뇌진탕 / Concussion
   EN: If this unit has [LegStrengthHorse], inflict 1 [ConcussionWei] against the main target when this unit triggers [VibrationExplosion] against the main target
   PL: Jeśli ma efekt [LegStrengthHorse], przy każdym trafieniu z efektem [VibrationExplosion] nakłada na główny cel: [ConcussionWei] 1
349. [[podstawowe] Pasywka wroga [163803] — nazwa] 혼비중천(魂飛中天)
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163803].name
   limit: do 40 znaków
   EN: Soul Lost in Daylight (魂飛中天)
   PL: Dusza ulatuje w biały dzień
350. [[podstawowe] Pasywka wroga [163803] — opis] 자신에게 [LegStrengthHorse]가 있으면, <color=#ff6000><mark color=#ff000040><b><u>[Vibration]이 없는 대상에게 [VibrationExplosion] 효과가 있는 코인 적중시 [ReboundWei] 1 획득</color></mark></b></u> ([ReboundWei]이 최댓값이라면 획득하지 않음)\n\n턴 종료 시 자신의 [ReboundWei]이 최댓값이라면 전부 소모하고 [LegStrengthHorse]1 감소
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163803].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [LegStrengthHorse], [Vibration], [VibrationExplosion], [ReboundWei]
   znaczenie tagów: [LegStrengthHorse] = 각력【오】 / Strider【Wu】; [Vibration] = 진동 / Tremor; [VibrationExplosion] = 진동 폭발 / Tremor Burst; [ReboundWei] = 반동 / Recoiling
   EN: If this unit has [LegStrengthHorse], <color=#ff6000><mark color=#ff000040><b><u>gain 1 [ReboundWei] when hitting with a Skill that triggers [VibrationExplosion] against targets without [Vibration]</color></mark></b></u> (does not gain any [ReboundWei] if its Stack is already maxed)\n\nTurn End: If this unit's [ReboundWei] Stack is maxed, consume all of it; then, lose 1 [LegStrengthHorse]
   PL: Jeśli ma efekt [LegStrengthHorse], <color=#ff6000><mark color=#ff000040><b><u>przy trafieniu celu bez efektu [Vibration] monetą z efektem [VibrationExplosion] zyskuje: [ReboundWei] 1</color></mark></b></u> (nie zyskuje, gdy [ReboundWei] ma wartość maksymalną)\n\nJeśli na koniec tury [ReboundWei] na sobie ma wartość maksymalną, zużywa go w całości, a [LegStrengthHorse] -1
351. [[podstawowe] Pasywka wroga [163804] — nazwa] 그 더러운 비늘 하나 남지 않도록…
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163804].name
   limit: do 70 znaków
   EN: I'll scrape every filthy scale off your skin...
   PL: Nie zostawię ani jednej plugawej łuski…
352. [[podstawowe] Pasywka wroga [163804] — opis] 턴 시작 시 자신의 속도 2 당 [AttackUp] 1 얻음 (최대 2)\n자신의 속도가 5 이상이면, 추가로 [SlashDamageUp] 1, [HitDamageUp] 1 얻음
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163804].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n, [AttackUp], [SlashDamageUp], [HitDamageUp]
   znaczenie tagów: [AttackUp] = 공격 레벨 증가 / Offense Level Up; [SlashDamageUp] = 참격 피해량 증가 / Slash DMG Up; [HitDamageUp] = 타격 피해량 증가 / Blunt DMG Up
   EN: Turn Start: gain 1 [AttackUp] for every 2 Speed this unit has (max 2)\nAt 5+ Speed, gain 1 [SlashDamageUp] and 1 [HitDamageUp] as well
   PL: Na początku tury za każde 2 punkty własnej szybkości zyskuje: [AttackUp] 1 (maks. 2)\nJeśli własna szybkość wynosi co najmniej 5, zyskuje dodatkowo: [SlashDamageUp] 1, [HitDamageUp] 1
353. [[podstawowe] Pasywka wroga [163805] — nazwa] 감히 이곳이 어디라고…!
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163805].name
   limit: do 40 znaków
   EN: Intrepid trespasser...!
   PL: Jak śmiesz tu wkraczać…!
354. [[podstawowe] Pasywka wroga [163805] — opis] 합에서 졌을 경우 합을 진행했던 대상의 코인이 더하기 코인이라면 대상의 정신력 5 회복 시키거나, 빼기 코인이라면 대상의 정신력 5 감소 시키고(정신력이 -40 이하라면 이 효과를 받지 않음) 대상이 사용했던 스킬 속성의 E.G.O 자원 +2. (턴 당 3회 발동)\n- 해당 스킬이 분노 혹은 탐식 속성 스킬이라면 가장 부족한 E.G.O 자원 추가로 +2.
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163805].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Clash Lose: if the target's Coin was a Plus Coin, target heals 5 SP; if the target's Coin was a Minus Coin, target loses 5 SP (does not activate if the target's SP is at -40 or less). Then, give 2 E.G.O resources to the Affinity of the Skill the target used (3 times per turn)\n- If the Skill's Affinity was Wrath or Gluttony, give 2 E.G.O resources of the least-owned Affinities as well
   PL: Po przegranym starciu, jeśli moneta celu, z którym toczyło się starcie, jest Monetą Dodatnią, cel odzyskuje 5 pkt Poczytalności; jeśli jest Monetą Ujemną, cel traci 5 pkt Poczytalności (bez tego efektu, gdy Poczytalność wynosi -40 lub mniej); zasoby E.G.O typu umiejętności użytej przez cel +2. (3 razy na turę)\n- Jeśli była to umiejętność typu Gniew lub Obżarstwo, dodatkowo +2 najsłabiej zgromadzonych zasobów E.G.O.
355. [[podstawowe] Pasywka wroga [163806] — nazwa] 흐려진 판단력
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163806].name
   limit: do 40 znaków
   EN: Clouded Mind
   PL: Zmącony osąd
356. [[podstawowe] Pasywka wroga [163806] — opis] [ReboundWei] 획득 시 정신력 5 회복\n\n[LegStrengthHorse] 감소 시 정신력 15 감소\n\n<color=#ff6000><mark color=#ff000040><b><u>턴 종료시 정신력이 45면, 정신력이 0이 됨</color></mark></b></u>\n\n턴 시작 시 자신의 체력이 50% 이하면, 합 위력 +1\n- 자신의 정신력이 0 이상이면, 대신 합 위력 +2
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163806].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n, [ReboundWei], [LegStrengthHorse]
   znaczenie tagów: [ReboundWei] = 반동 / Recoiling; [LegStrengthHorse] = 각력【오】 / Strider【Wu】
   EN: Heal 5 SP upon gaining [ReboundWei]\n\nLose 15 SP upon losing [LegStrengthHorse]\n\n<color=#ff6000><mark color=#ff000040><b><u>Turn End: At 45 SP, SP drops to 0</color></mark></b></u>\n\nTurn Start: At 50% or less HP, Clash Power +1\n- At 0+ SP, Clash Power +2 instead
   PL: [ReboundWei]: +5 Poczytalności\n\n[LegStrengthHorse] maleje: -15 Poczytalności\n\n<color=#ff6000><mark color=#ff000040><b><u>Koniec tury: Poczytalność 45 spada do 0</color></mark></b></u>\n\nPoczątek tury: HP do 50%: starcie +1\n- Poczytalność od 0: starcie +2
357. [[podstawowe] Pasywka wroga [163901] — nazwa] 그간의 피해
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163901].name
   limit: do 40 znaków
   EN: Damage Taken
   PL: Dotychczasowe obrażenia
358. [[podstawowe] Pasywka wroga [163901] — opis] 전투 중 피해를 입었을 때, 해당 턴동안 가하는 피해량 +20%\n전투 중 합 패배시 해당 스킬로부터 받는 피해량 +15%
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163901].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When taking damage during the combat phase: +20% damage for the turn\nDuring the combat phase: On Clash Lose, take +15% damage from the Skill
   PL: Po otrzymaniu obrażeń w walce zadawane obrażenia +20% do końca tej tury\nPo przegranym starciu w walce obrażenia otrzymywane od tej umiejętności +15%
359. [[podstawowe] Pasywka wroga [163902] — nazwa] 만취 수행
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163902].name
   limit: do 40 znaków
   EN: Plastered Training
   PL: Pijacki trening
360. [[podstawowe] Pasywka wroga [163902] — opis] 자신의 잃은 체력 1%당 가하는 피해량 +2% (최대 100%)
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163902].desc
   limit: do 120 znaków
   EN: Deal +2% damage for every 1% missing HP on self (max 100%)
   PL: Zadawane obrażenia +2% za każdy 1% utraconego HP (maks. 100%)
361. [[podstawowe] Pasywka wroga [163903] — nazwa] 술과 함께라면 아무것도 두려울 것이 없지
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163903].name
   limit: do 80 znaków
   EN: I've got nothing to fear with a bottle of wine by my side
   PL: Z trunkiem u boku niczego się nie boję
362. [[podstawowe] Pasywka wroga [163903] — opis] 턴 시작 시 자신의 [SipOfAlcoholJin]이 최대 값이라면 2 소모하고 [DrunkAwakening]을 획득함
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163903].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [SipOfAlcoholJin], [DrunkAwakening]
   znaczenie tagów: [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞); [DrunkAwakening] = 정신 각성 / Mental Awakening
   EN: Turn Start: at max [SipOfAlcoholJin] Stack, consume 2 of its Stack and gain [DrunkAwakening]
   PL: Na początku tury, jeśli [SipOfAlcoholJin] ma maks. wartość, zużywa 2 i zyskuje: [DrunkAwakening]
363. [[podstawowe] Pasywka wroga [163904] — nazwa] 취수야객
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163904].name
   limit: do 50 znaków
   EN: Night Drifter of the Drunken Palm
   PL: Nocny Wędrowiec Pijanej Dłoni
364. [[podstawowe] Pasywka wroga [163904] — opis] 스테이지 시작 시 정신력이 15로 증가함\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50% (소수점 버림)\n\n수감자에게 받는 피해량 -30%\n\n전 턴에 [SipOfAlcoholJin]을 2 이상 얻었다면 턴 시작 시 자신의 잃은 체력 10%당 정신력 5 회복 (최대 40)\n\n페이즈 변환 시 자신이 흐트러짐 상태라면 해제함
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163904].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking], [SipOfAlcoholJin]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking; [SipOfAlcoholJin] = 한 모금(眞) / Swig (眞)
   EN: Encounter Start: Reset this unit's SP to 15\nTake -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] (rounded down)\n\nTake -30% damage from Sinners\n\nIf this unit gained 2 or more [SipOfAlcoholJin] last turn, heal 5 SP for every 10% missing HP at Turn Start (max 40)\n\nWhen entering a new phase, if this unit is Staggered, recover from Stagger
   PL: Na początku etapu Poczytalność rośnie do 15\nObrażenia otrzymywane od efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] -50% (z zaokrągleniem w dół)\n\nObrażenia otrzymywane od Grzeszników -30%\n\nJeśli w poprzedniej turze zyskano co najmniej 2 [SipOfAlcoholJin], na początku tury odzyskuje 5 pkt Poczytalności za każde 10% utraconego HP (maks. 40)\n\nPrzy zmianie fazy wychodzi ze stanu przełamania
365. [[podstawowe] Pasywka wroga [163905] — nazwa] 혈적성하(血滴成河)
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163905].name
   limit: do 40 znaków
   EN: River of Blooddrops (血滴成河)
   PL: Z kropel krwi rzeka
366. [[podstawowe] Pasywka wroga [163905] — opis] 턴 종료 시 [Laceration]이 10 이상인 적이 한 명이라도 있을 경우 발동함\n[Laceration]을 가지고 있는 적에게 [Laceration] 5 당 [DrunkBlood]를 1 부여함 (수감자당 3회)
   źródło: Passives_Abnormality-cultivation-re.json :: dataList[id=163905].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n, [Laceration], [DrunkBlood]
   znaczenie tagów: [Laceration] = 출혈 / Bleed; [DrunkBlood] = 혈주(血注) / Bloodpour (血注)
   EN: Activates if at least 1 enemy has 10+ [Laceration] at Turn End\nAgainst enemies with [Laceration], inflict 1 [DrunkBlood] for every 5 [Laceration] they have (3 times per Sinner)
   PL: Aktywuje się, jeśli na koniec tury choć jeden wróg ma efekt [Laceration] co najmniej 10\nNakłada na wrogów z efektem [Laceration]: [DrunkBlood] 1 za każde 5 punktów [Laceration] (3 razy na Grzesznika)

## [podstawowe] Pasywka wroga: Passives_Abnormality
- plik gry: `Passives_Abnormality.json`

367. [[podstawowe] Pasywka wroga [805201] — opis] 자신이 처치되면 다음 턴에 처치한 수감자 신속 2 얻음.\n떠돌이 여우의 모든 부위에 다음 턴에 속박 2, 우산 파편 1 부여.
   źródło: Passives_Abnormality.json :: dataList[id=805201].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When this unit is defeated, the Sinner that defeated it gains 2 Haste next turn.\nInflict 2 Bind and 1 Umbrella Splinters next turn on all Drifting Fox Parts
   PL: Po śmierci Grzesznik, który dokonał zabicia, zyskuje w następnej turze Przyspieszenie 2.\nNakłada na następną turę na wszystkie części Włóczęgi Lisa Spętanie 2 i Odłamki Parasola 1.

## [podstawowe] Pasywka wroga: Passives_Enemy-schema
- plik gry: `Passives_Enemy-schema.json`

368. [[podstawowe] Pasywka wroga [600508] — opis] 이번 전투에서 리카르도에게 다음 효과 적용\n- 최대 체력 +25%, 흐트러짐 선 하나 제거(25%)\n- <color=#ff6000><mark=#ff000040><b><u>타격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>\n- 정신력이 -15 미만으로 내려가지 않음\n- 정신력이 -15에서는 [Sinking]으로 정신력 감소 대신 우울 속성 피해를 받음\n- 자신과 동일한 진영의 중지 소속이 사망할 때마다 리카르도의 속도 최솟값, 최댓값 +1 (각각 최대 3)\n- ‘다들 집합’ 사용 시, 아군 2명을 추가로 소환 (턴당 1회)
   źródło: Passives_Enemy-schema.json :: dataList[id=600508].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [Sinking]
   znaczenie tagów: [Sinking] = 침잠 / Sinking
   EN: In this Encounter, apply the following effects on Ricardo:\n- Max HP +25%, remove one Stagger Threshold (25%)\n- <color=#ff6000><mark=#ff000040><b><u>Take +50% damage from Blunt Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>\n- SP does not drop below -15\n- At -15 SP, take Gloom damage from [Sinking] instead of losing SP\n- Min & Max Speed +1 every time this unit's ally from "The Middle" is killed (max 3 each)\n- Upon using the "Assemble" Skill, summon 2 more allies (once per turn)
   PL: W tej walce na Ricarda działają efekty:\n- Maks. HP +25%, znika jeden próg przełamania (25%)\n- <color=#ff6000><mark=#ff000040><b><u>Obrażenia otrzymywane od umiejętności typu Uderzenie +50% (od umiejętności E.G.O: 100%)</u></b></mark></color>\n- Poczytalność nie spada poniżej -15\n- Przy Poczytalności -15 zamiast utraty Poczytalności od efektu [Sinking] otrzymuje obrażenia od Przygnębienia\n- Za każdym razem, gdy ginie sojusznik ze Środkowego Palca, minimalna i maksymalna szybkość Ricarda +1 (maks. po 3)\n- Przy użyciu ‘Wszyscy na Zbiórkę’ wzywa dodatkowo 2 sojuszników (1 raz na turę)
369. [[podstawowe] Pasywka wroga [600102] — opis] 2페이즈에서 특정 턴마다 르루주 시그니처 소맷자락[TabExplain] 부위 6개 생성하고 정신력 15 회복\n- 생성된 소맷자락[TabExplain] 부위는 [RougeManagerTentacle] 얻음\n- 소맷자락[TabExplain] 부위가 있으면, 흐트러짐 상태가 되지 않음\n- 소맷자락[TabExplain] 부위가 파괴될 때마다 가장 적은 무작위 E.G.O 자원 +2, 부위를 파괴한 대상의 정신력 10 회복\n\n소맷자락[TabExplain] 부위를 생성한 턴 종료 시 <color=#ff6000><mark=#ff000040><b><u>소맷자락[TabExplain] 부위가 하나라도 남아 있으면</u></b></mark></color>, 다음 턴에 ‘디렉팅’ 사용\n- 남은 소맷자락[TabExplain] 부위는 ‘디렉팅’을 사용한 턴 종료 시 모두 사라짐\n\n<color=#ff6000><mark=#ff000040><b><u>소맷자락[TabExplain] 부위를 모두 파괴했거나 ‘디렉팅’이 합에서 패배</u></b></mark></color>하면, 다음 턴에 공격 슬롯이 줄어듦\n- 소맷자락[TabExplain] 부위를 모두 파괴한 경우, 다음 턴 동안 [Vulnerable] 3, [Binding] 2 얻음
   źródło: Passives_Enemy-schema.json :: dataList[id=600102].desc
   limit: do 1070 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [TabExplain], [RougeManagerTentacle], [Vulnerable], [Binding]
   znaczenie tagów: [RougeManagerTentacle] = 소맷자락 / Trailing Sleeve; [Vulnerable] = 취약 / Fragile; [Binding] = 속박 / Bind
   EN: On certain turns during Phase 2, spawn 6 Le Rouge Signature Sleeve[TabExplain] Hem Parts and heal 15 SP\n- The spawned Sleeve[TabExplain] Hem Parts gain [RougeManagerTentacle]\n- This unit cannot be Staggered while any Sleeve[TabExplain] Hem Part remains\n- Every time a Sleeve[TabExplain] Hem Part is destroyed, gain 2 random least-owned E.G.O resources; the unit that destroyed the Part heals 10 SP\n\n<color=#ff6000><mark=#ff000040><b><u>If at least 1 Sleeve[TabExplain] Hem Part remains</u></b></mark></color> at the end of the turn it was spawned, use "Directing" next turn\n- All remaining Sleeve[TabExplain] Hem Parts disappear at the end of the turn this unit uses "Directing"\n\n<color=#ff6000><mark=#ff000040><b><u>If all Sleeve[TabExplain] Hem Parts are destroyed or "Directing" loses a Clash</u></b></mark></color>, this unit's Slots are reduced next turn\n- If all Sleeve[TabExplain] Hem Parts are destroyed, this unit gains 3 [Vulnerable] and 2 [Binding] next turn
   PL: W 2. fazie w określonych turach tworzy 6 części Rękaw Signature Le Rouge[TabExplain] i odzyskuje 15 pkt Poczytalności\n- Utworzone części Rękaw Signature[TabExplain] zyskują: [RougeManagerTentacle]\n- Dopóki istnieje część Rękaw Signature[TabExplain], nie ulega przełamaniu\n- Za każdą zniszczoną część Rękaw Signature[TabExplain]: +2 losowe najmniej zgromadzone zasoby E.G.O, a ten, kto ją zniszczył, odzyskuje 10 pkt Poczytalności\n\nJeśli na koniec tury, w której powstały, <color=#ff6000><mark=#ff000040><b><u>zostanie choć jedna część Rękaw Signature[TabExplain]</u></b></mark></color>, w następnej turze używa ‘Directing’\n- Pozostałe części Rękaw Signature[TabExplain] znikają na koniec tury z ‘Directing’\n\nJeśli <color=#ff6000><mark=#ff000040><b><u>wszystkie części Rękaw Signature[TabExplain] zostaną zniszczone lub ‘Directing’ przegra starcie</u></b></mark></color>, w następnej turze ubywa slotów ataku\n- Po zniszczeniu wszystkich części zyskuje na następną turę: [Vulnerable] 3, [Binding] 2
370. [[podstawowe] Pasywka wroga [600102] — podsumowanie] 르루주 시그니처 소맷자락[TabExplain] 부위가 남으면 다음 턴에 ‘디렉팅’ 사용\n소맷자락[TabExplain] 부위를 모두 파괴하면 다음 턴에 공격 슬롯 감소
   źródło: Passives_Enemy-schema.json :: dataList[id=600102].summary
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain]
   EN: Use "Directing" next turn if any Sleeve[TabExplain] Hem Part remains\nSlots are reduced next turn if all Sleeve[TabExplain] Hem Parts are destroyed
   PL: Jeśli zostaną części Rękaw Signature Le Rouge[TabExplain], w następnej turze ‘Directing’\nZniszczenie wszystkich[TabExplain]: w następnej turze mniej slotów ataku
371. [[podstawowe] Pasywka wroga [600103] — opis] 1페이즈 동안, 턴 시작 시 <color=#ff6000><mark=#ff000040><b><u>르루주 고위 스태프가 모두 사망한 상태</u></b></mark></color>이면, 이번 턴 동안 공격 슬롯이 줄어들고 턴 종료 시 르루주 고위 스태프 3명을 불러옴 (새롭게 등장한 적들은 정신력이 30인 상태로 등장)\n\n이번 전투에서 처음으로 체력이 70% 미만이 되었을 때 턴이 즉시 종료되고, 2페이즈로 전환\n- 전장의 르루주 고위 스태프가 모두 퇴장함\n\n2페이즈에서 처음으로 체력이 35% 미만이 되었을 때 턴이 즉시 종료되고, 다음 턴에 르루주 시그니처 소맷자락[TabExplain] 부위 6개 생성\n- 소맷자락[TabExplain] 부위를 생성한 턴에는 발동하지 않음
   źródło: Passives_Enemy-schema.json :: dataList[id=600103].desc
   limit: do 860 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [TabExplain]
   EN: Turn Start: During Phase 1, <color=#ff6000><mark=#ff000040><b><u>if all Le Rouge Senior Staff have been defeated</u></b></mark></color>, this unit's Slots are reduced for the turn, and this unit summons 3 Le Rouge Senior Staff at Turn End (newly-summoned units enter the field with 30 SP)\n\nIf this unit's HP drops below 70% for the first time in this Encounter, immediately end the turn and enter Phase 2\n- All Le Rouge Senior Staff on the field leave the battlefield\n\nIf this unit's HP drops below 35% for the first time in Phase 2, immediately end the turn and spawn 6 Le Rouge Signature Sleeve[TabExplain] Hem Parts next turn\n- This effect does not activate on the turn when Le Rouge Signature Sleeve[TabExplain] Hem Parts have been spawned
   PL: W 1. fazie, jeśli na początku tury <color=#ff6000><mark=#ff000040><b><u>cały Starszy personel Le Rouge nie żyje</u></b></mark></color>, w tej turze ubywa slotów ataku, a na koniec tury przywołuje 3 jednostki: Starszy personel Le Rouge (nowi wrogowie pojawiają się z 30 pkt Poczytalności)\n\nGdy w tej walce HP po raz pierwszy spadnie poniżej 70%, tura natychmiast się kończy i zaczyna się 2. faza\n- Cały Starszy personel Le Rouge schodzi z pola walki\n\nGdy w 2. fazie HP po raz pierwszy spadnie poniżej 35%, tura natychmiast się kończy, a w następnej turze powstaje 6 części Rękaw Signature Le Rouge[TabExplain]\n- Nie aktywuje się w turze, w której powstały części Rękaw Signature[TabExplain]
372. [[podstawowe] Pasywka wroga [600104] — opis] [PanicChangeLock] 효과가 적용되며,\n정신력이 -15 미만으로 내려가지 않음\n정신력이 -15에서는 [Sinking]으로 정신력 감소 대신 우울 속성 피해를 받음\n\n르루주 시그니처 소맷자락[TabExplain] 부위가 공격 스킬 사용 시 정신력 5 회복
   źródło: Passives_Enemy-schema.json :: dataList[id=600104].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [PanicChangeLock], [Sinking], [TabExplain]
   znaczenie tagów: [PanicChangeLock] = 패닉 변경 불가 / Fixed Panic; [Sinking] = 침잠 / Sinking
   EN: Apply the [PanicChangeLock] effect\nSP does not drop below -15\nAt -15 SP, take Gloom damage from [Sinking] instead of losing SP\n\nWhen the Le Rouge Signature Sleeve[TabExplain] Hem Part uses an Attack Skill, heal 5 SP
   PL: Działa efekt [PanicChangeLock],\na Poczytalność nie spada poniżej -15\nPrzy Poczytalności -15 zamiast utraty Poczytalności od efektu [Sinking] otrzymuje obrażenia od Przygnębienia\n\nGdy część Rękaw Signature Le Rouge[TabExplain] używa umiejętności ataku, odzyskuje 5 pkt Poczytalności

## [refraction2] Pasywka wroga: Passives_Abnormality_Refraction2
- plik gry: `Passives_Abnormality_Refraction2.json`

373. [[refraction2] Pasywka wroga [854001] — opis] 이 유닛이 인격에 의해 처치되면 다음 턴에 처치한 캐릭터 신속 2 얻음.\n떠돌이 여우 모든 부위에 다음 턴에 속박 2, 우산 파편 1 부여.
   źródło: Passives_Abnormality_Refraction2.json :: dataList[id=854001].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When this unit is defeated, the Identity that defeated it gains 2 Haste next turn.\nInflict 2 Bind and 1 Umbrella Splinters next turn on all Drifting Fox Parts
   PL: Gdy tę jednostkę zabije Tożsamość, w następnej turze zabójca zyskuje Przyspieszenie 2.\nNakłada na następną turę na wszystkie części Włóczęgi Lisa: Spętanie 2, Odłamki Parasola 1.

## [refraction2bokgak] Pasywka wroga: Passives_Abnormality_Refraction2BokGak
- plik gry: `Passives_Abnormality_Refraction2BokGak.json`

374. [[refraction2bokgak] Pasywka wroga [962501] — opis] 이 유닛이 인격의 스킬 종료시 사망했으면, 해당 인격이 정신력 10 회복, 다음 턴에 [Agility] 2 얻음\n\n이 유닛 사망 시, 떠돌이 여우에게 모든 부위에 다음 턴에 [ShardOfUmbrella] 1과 [Binding] 2 부여
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=962501].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n, [Agility], [ShardOfUmbrella], [Binding]
   znaczenie tagów: [Agility] = 신속 / Haste; [ShardOfUmbrella] = 우산 파편 / Umbrella Splinters; [Binding] = 속박 / Bind
   EN: When this unit is defeated at Skill End of an Identity, the said Identity heals 10 SP and gains 2 [Agility] next turn \n\nWhen this unit is defeated, inflict 1 [ShardOfUmbrella] and 2 [Binding] next turn on all Drifting Fox Parts
   PL: Jeśli ta jednostka ginie na zakończenie umiejętności Tożsamości, ta Tożsamość odzyskuje 10 pkt Poczytalności i zyskuje na następną turę: [Agility] 2\n\nPo śmierci tej jednostki nakłada na następną turę na wszystkie części Włóczęgi Lisa: [ShardOfUmbrella] 1, [Binding] 2
375. [[refraction2bokgak] Pasywka wroga [960504] — opis] 본체 체력이 60% 이하가 되면, 다음 턴에 패턴이 변경됨\n- 차원 도주[TabExplain] 패시브 비활성화\n- 갇혀버린 차원 탈출 패시브 비활성화\n- 양팔이 파괴되지 않은 상태면, 일정 턴마다 강력한 스킬을 사용
   źródło: Passives_Abnormality_Refraction2BokGak.json :: dataList[id=960504].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n, [TabExplain]
   EN: At 60% or less Core HP, gain a new pattern next turn\n- Deactivate "Dimensional Escape" Passive\n- Deactivate "Trapped Dimensional Escape" Passive\n- If neither of the arms is broken, use a powerful Skill every few turns
   PL: Gdy HP Korpusu spadnie do 60% lub mniej, w następnej turze zmienia się wzorzec\n- Pasywka ‘Ucieczka w Wymiar’[TabExplain] przestaje działać\n- Pasywka ‘Ucieczka z wymiaru, który uwięził’ przestaje działać\n- Jeśli oba ramiona nie są zniszczone, co kilka tur używa potężnej umiejętności

## [refraction6] Umiejętności wrogów / Anomalii — Skills_Abnormality_Refraction6
- grupa rozdziału/trybu: `refraction6` · plik: `Skills_Abnormality_Refraction6.json`

376. [Umiejętność wroga [956909] (ulepszenie 1) — moneta 3, efekt 2 — opis] [UnBrokenCoinOnSucceedAttack] [CondensedBloodRefraction] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956909].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [UnBrokenCoinOnSucceedAttack], [CondensedBloodRefraction]
   znaczenie tagów: [UnBrokenCoinOnSucceedAttack] = [파괴되지 않고 적중시] / [On Hit without Cracking]; [CondensedBloodRefraction] = 용혈[龍血] / Dragon's Blood [龍血]
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [CondensedBloodRefraction] Count
   PL: [UnBrokenCoinOnSucceedAttack] Nakłada: [CondensedBloodRefraction] (licznik +2)
377. [Umiejętność wroga [957001] (ulepszenie 1) — moneta 1, efekt 1 — opis] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=957001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Umiejętność wroga [957001] (ulepszenie 1) — moneta 2, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=957001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   (powtórzenie elementu 179 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
379. [Umiejętność wroga [957001] (ulepszenie 1) — moneta 3, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=957001].levelList[level=1].coinlist[#2].coindescs[#0].desc
   (powtórzenie elementu 179 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
380. [Umiejętność wroga [957001] (ulepszenie 1) — moneta 4, efekt 1 — opis] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=957001].levelList[level=1].coinlist[#3].coindescs[#0].desc
   (powtórzenie elementu 179 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## [refraction6] Pasywka wroga: Passives_Abnormality_Refraction6
- plik gry: `Passives_Abnormality_Refraction6.json`

381. [[refraction6] Pasywka wroga [956903] — opis] 역린 부위가 파괴될 시, ‘진노’ 패시브가 발동하지 않고 모든 부위에 [DefenseDown] 6 얻음\n역린 부위가 파괴되어 있는 동안 턴 시작 시 모든 부위에 [AttackUp] 3, [DefenseDown] 6 얻음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956903].desc
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [[refraction6] Pasywka wroga [956907] — opis] 스테이지 시작 시 [YesdragonSelfRefraction] 3 얻음\n턴 종료 시 다음 턴에 [YesdragonSelfRefraction] 1 얻음\n‘진노’ 패시브가 발동할 때마다 얻는 [YesdragonSelfRefraction] 1 씩 증가\n- 역린 부위가 재생되면, 추가 수치 초기화
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956907].desc
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
383. [[refraction6] Pasywka wroga [955601] — opis] 턴 시작 시 [TagGameBuff]가 없으면, 자신을 제외한 레벨이 가장 낮은 아군 1/2/3명이 3턴 동안 [TagGameBuff]가 됨 (이 효과 발동 횟수에 따라 인원 수가 증가함)\n\n<color=#ff9000><mark=#ff000040><b><u>[TagGameBuff]가 살아있는 상태에서 [TagGameBuff]가 끝났으면</u></b></mark></color>, 아래 효과 발동\n- 모든 수감자가 각자 최대 체력의 40%만큼 고정 체력 피해를 입음\n- 침식/패닉이 가능한 무작위 수감자 1명의 정신력이 -45로 강제 변경됨\n\n[TagGameBuff]가 수감자에 의해 사망했으면, 처치한 수감자는 이번 전투 동안 [ResultEnhancement] 1 얻음 (스킬당 1회, 이 효과는 누적됨)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955601].desc
   limit: do 820 znaków
   tokeny: zachowaj dokładnie: <color=#ff9000>, <mark=#ff000040>, <b>, <u>, </u>, </b>, </mark>, </color>, \n, [TagGameBuff], [ResultEnhancement], [TabExplain]
   znaczenie tagów: [TagGameBuff] = 술래 / "It"; [ResultEnhancement] = 위력 증가 / Power Up
   EN: Turn Start: If there are no [TagGameBuff]s, this unit's 1/2/3 other allies that have the lowest Level become [TagGameBuff] for 3 turns (number of units receiving this effect increases every time this effect activates)\n\n<color=#ff9000><mark=#ff000040><b><u>If [TagGameBuff] effect expires while the unit that had the [TagGameBuff] effect is alive</u></b></mark></color>, gain the following effects:\n- All Sinners take fixed damage equal to 40% HP each\n- Reduce SP to -45 for a random Sinner who can enter E.G.O Corrosion[TabExplain] or Panic\n\nIf a Sinner kills a [TagGameBuff], the said Sinner gains 1 [ResultEnhancement] for the rest of this Encounter (once per Skill; this effect can be gained cumulatively)
   PL: Jeśli na początku tury nie ma [TagGameBuff]: 1/2/3 sojuszników o najniższym poziomie (poza sobą) otrzymuje na 3 tury: [TagGameBuff] (liczba rośnie z każdą aktywacją tego efektu)\n\n<color=#ff9000><mark=#ff000040><b><u>Gdy efekt [TagGameBuff] kończy się u żyjącej jednostki</u></b></mark></color>:\n- Wszyscy Grzesznicy otrzymują stałe obrażenia HP równe 40% swojego maks. HP\n- Poczytalność 1 losowego Grzesznika zdolnego do korozji[TabExplain]/paniki zmienia się na -45\n\nGdy jednostka z efektem [TagGameBuff] zginie z rąk Grzesznika, zabójca zyskuje na czas tej walki: [ResultEnhancement] 1 (1 raz na umiejętność, kumuluje się)

## [twth] Pasywka wroga: Passives_Abnormality-twth
- plik gry: `Passives_Abnormality-twth.json`

384. [[twth] Pasywka wroga [500601] — opis] 동일한 대상과의 합 횟수가 10을 초과하면, 합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨
   źródło: Passives_Abnormality-twth.json :: dataList[id=500601].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n, [Combustion], [Laceration], [Vibration], [Burst], [Sinking]
   znaczenie tagów: [Combustion] = 화상 / Burn; [Laceration] = 출혈 / Bleed; [Vibration] = 진동 / Tremor; [Burst] = 파열 / Rupture; [Sinking] = 침잠 / Sinking
   EN: At more than 10 Clashes against the same enemy, randomly gain or lose Clash Power by (Clash Count/10) in a Clash (rounded down)\n\nMax Potency cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]: 30\nMax Count cap for [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]: 10
   PL: Gdy liczba starć z tym samym celem przekroczy 10, siła starcia losowo rośnie lub maleje o (liczba starć/10) (z zaokrągleniem w dół)\n\nMoc efektów [Combustion], [Laceration], [Vibration], [Burst], [Sinking] kumuluje się do 30, a licznik do 10
385. [[twth] Pasywka wroga [500701] — opis] 동일한 대상과의 합 횟수가 10을 초과하면, 합 위력이 현재 (합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨
   źródło: Passives_Abnormality-twth.json :: dataList[id=500701].desc
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
