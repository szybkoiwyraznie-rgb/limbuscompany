# Zwrotka AI R01 — rekonstrukcja wpisów AI spoza zwrotek P01–P50 (P51–P87, fala 4, poprawki E-015…E-084) ze stanu 3f937e4

Zwrotka AI z wypełnionymi `PL:` (eksport `--tryb ai`). Import wyłącznie przez `tools/import_zwrotki.py --ai` (rejestr `zwrotki/REJESTR.json`).

Rodzina plików: `Passives` · elementów: 1025

1. [AI · desc] 2턴 시작 시 묶인 왕의 하수인을 소환한다.\n묶인 왕의 하수인은 사망 시 또 다른 하수인으로 대체되며, 총 12명의 하수인이 소환된다.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862901].desc
   EN: Turn 2 Start: Summon the retinue of the King in Binds.\nThe King has twelve retainers. Upon the death of a retainer, another will fill its place until there are none.
   PL: na początku 2. tury przywołuje świtę Króla w Spętaniu.\nwasale Króla w Spętaniu ginąc, są zastępowani kolejnymi wasalami; łącznie przywoływanych jest 12 wasali.

2. [AI · name] 연회의 서막
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862901].name
   EN: Prelude of the Banquet
   PL: Prelude of the Banquet

3. [AI · desc] 하수인이 모두 사망하면, 전투에 직접 참여한다.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862902].desc
   EN: When all retainers are defeated, the King joins the fight.
   PL: gdy wszyscy wasale zostaną pokonani, Król dołącza do walki.

4. [AI · name] 연회의 끝
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862902].name
   EN: Closing of the Banquet
   PL: Closing of the Banquet

5. [AI · desc] 몸통 부위 파괴 시 모든 적에게 [BandageOfTheBoundKing]를 부여한다.
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862904].desc
   EN: When the Body Part is destroyed, apply [BandageOfTheBoundKing] on all enemies.
   PL: gdy Część-Korpus zostaje zniszczona, nakłada [BandageOfTheBoundKing] na wszystkich wrogów.

6. [AI · name] 끊어지는 붕대
   źródło: Passives_Abnormality_Refraction4.json :: dataList[id=862904].name
   EN: Snapping Bandages
   PL: Snapping Bandages

7. [AI · desc] 자신보다 속도가 느리다면, 속도차만큼 피해량 +10% (최대 30%)\n자신보다 속도가 빠르다면, 속도차만큼 피해량 -10% (최대 30%)
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863001].desc
   EN: If this unit's Speed is faster than the target's, deal +10% damage for every Speed difference (max 30%)\nIf this unit's Speed is slower than the target's deal -10% damage for every Speed difference (max 30%)
   PL: jeżeli Szybkość tej jednostki jest większa niż celu, zadaje +10% obrażeń za każdy punkt różnicy Szybkości (maks. 30%)\njeżeli Szybkość tej jednostki jest mniejsza niż celu, zadaje 10% mniej obrażeń za każdy punkt różnicy Szybkości (maks. 30%)

8. [AI · name] 근접 전투
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863001].name
   EN: Melee Combat
   PL: Walka Wręcz

9. [AI · desc] 자신의 [Breath] 5 당, 속도 최솟값, 최댓값 1 증가 (최대 4)
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863002].desc
   EN: Raise Min & Max Speed values by 1 for every 5 [Breath] on self (max 4)
   PL: Minimalna i Maksymalna Szybkość +1 za każde 5 [Breath] (maks. 4)

10. [AI · name] 약진
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863002].name
   EN: Charge Forth
   PL: Szarża

11. [AI · desc] 남은 체력이 전체 체력의 75% 이하일 때, 패턴 변경\n패턴 변경 시 옛 G사 부장과 짙어진 패잔병을 소환하고, 현재 체력이 가장 낮은 대상에게 징표 부여.\n- 자신의 속도 최솟값, 최댓값이 1이 됨.\n- 보호막 체력 300을 얻음.
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863003].desc
   EN: At 75%- HP, gain a new pattern\nWhen gaining a new pattern, summon G Corp. Head Manager and Downcast Veteran; then, inflict Stigmatized on the target with the least current HP\n- Change Min & Max Speed values on self to 1.\n- Gain 300 Shield HP.
   PL: przy 75%- HP, zmienia wzorzec\nprzy zmianie wzorca przywołuje G Corp. Head Manager i Downcast Veteran; następnie nakłada Napiętnowanego na cel z najniższym aktualnym HP\n- Minimalna i Maksymalna Szybkość tej jednostki wynosi 1.\n- zyskuje 300 HP Tarczy.

12. [AI · name] 과녁 소환
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863003].name
   EN: Summon Targets
   PL: Summon Targets

13. [AI · desc] 대상 지정 사격, 대상 조정 사격을 사용할 때, 속도가 가장 느린 대상 중 현재 체력이 가장 낮은 대상에게 [FellBulletMark] 부여
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863004].desc
   EN: When using Designated Target Fire or Target Readjustment Fire: among targets with the slowest Speed, inflict [FellBulletMark] against target with the least current HP
   PL: przy użyciu Wystrzału Wskazanego Celu: wśród celów z najniższą Szybkością, nakłada [FellBulletMark] na cel z najniższym aktualnym HP

14. [AI · name] 대상 지정
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863004].name
   EN: Designate Target
   PL: Wskazanie Celu

15. [AI · desc] 흉탄의 사수에게 사망 시 다음 턴에 흉탄의 사수에게 [Agility] 1, [Enhancement] 1, [AttackDmgUp] 2 부여
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863101].desc
   EN: When killed by Der Fluchschütze, apply 1 [Agility], 1 [Enhancement], and 2 [AttackDmgUp] next turn to Der Fluchschütze
   PL: gdy jednostka ginie od Der Fluchschütze, nakłada na Der Fluchschütze 1 [Agility], 1 [Enhancement] i 2 [AttackDmgUp] w następnej turze

16. [AI · name] 지정 사살
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863101].name
   EN: Designated Execution
   PL: Designated Execution

17. [AI · desc] 수감자에게 사망 시 자신을 처치한 속성의 E.G.O 자원 3개를 줌
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863102].desc
   EN: When killed by a Sinner, give 3 E.G.O resources in the affinity of the Skill that killed this unit
   PL: gdy jednostka ginie od Grzesznika, daje 3 zasoby E.G.O atrybutu Umiejętności, która ją zabiła

18. [AI · name] 선수필승
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863102].name
   EN: First Strike Wins
   PL: First Strike Wins

19. [AI · desc] 전투 시작 시 자신에게 징표가 없으면, 보호막 300을 얻음.
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863103].desc
   EN: If this unit doesn't have Stigmatized at Combat Start, gain 300 Shield.
   PL: jeżeli jednostka nie ma Napiętnowanego na początku walki, zyskuje 300 Tarczy.

20. [AI · name] 내가 아니야
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863103].name
   EN: Not Me
   PL: Not Me

21. [AI · desc] 지난 날의 침낭이 등장한 첫 턴 시작 시, [Breath] 위력 10, [Breath] 횟수 10을 얻음\n\n턴 종료 시 [Breath] 위력 또는 [Breath] 횟수가 10 미만이면, 본체의 최대 체력의 2%만큼 머리의 체력을 소모하여 [Breath] 5 얻고 [Breath] 횟수 5 증가 (이 효과로 파괴되거나 사망하지 않음)
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863201].desc
   EN: At the first Turn Start of the turn Sleeping Bag of a Bygone Day appeared, it gains 10 [Breath] Potency and +10 [Breath] Count\n\nTurn End: at less than 10 [Breath] Potency or [Breath] Count, consume HP from the Head Part equal to 2% of the Core's max HP to gain 5 [Breath] and +5 [Breath] Count (cannot be Part broken or defeated due to this effect)
   PL: na początku pierwszej tury, w której pojawił się „Sleeping Bag of a Bygone Day”, zyskuje 10 Siły [Breath] i +10 Licznik [Breath]\n\nna koniec tury, jeżeli Siła [Breath] lub Licznik [Breath] jest niższy niż 10, zużywa HP Części-Głowy równe 2% Maks. HP Core, by zyskać 5 [Breath] i +5 Licznik [Breath] (ten efekt nie może zniszczyć Części ani pokonać jednostki)

22. [AI · name] 산소 공급
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863201].name
   EN: Oxygen Supply
   PL: Oxygen Supply

23. [AI · desc] [Breath]으로 인하여 발동하는 크리티컬 확률이 1.5배로 증가\n\n크리티컬 발동 시,\n- [Breath] 위력이 15 이상이면, (보유한 [Breath] 위력/5)만큼 소모하여 크리티컬 피해량이 (소모한 [Breath] 위력 x 4)%만큼 증가\n- [Breath] 횟수가 15 이상이면, (보유한 [Breath] 횟수/5)만큼 소모하여 크리티컬 피해량이 (소모한 [Breath] 횟수 x 8)%만큼 증가
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863202].desc
   EN: Multiply Critical Chance from [Breath] effects by x 1.5\n\nOn Crit:\n- At 15+ [Breath] Potency, consume up to ([Breath] Potency on self / 5) [Breath] Potency to deal +([Breath] Potency consumed x 4)% damage on Crit\n- At 15+ [Breath] Count, consume up to ([Breath] Count on self / 5) [Breath] Count to deal +([Breath] Count consumed x 8)% damage on Crit
   PL: mnoży szansę trafienia krytycznego z efektów [Breath] x 1.5\n\nprzy trafieniu krytycznym:\n- przy 15+ Siły [Breath], zużywa do (Siła [Breath] / 5) Siły [Breath], by zadać +(zużyta Siła [Breath] x 4)% obrażeń krytycznych\n- przy 15+ Liczników [Breath], zużywa do (Licznik [Breath] / 5) Liczników [Breath], by zadać +(zużyty Licznik [Breath] x 8)% obrażeń krytycznych

24. [AI · name] 깊은 들숨
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863202].name
   EN: Deep Breath
   PL: Głęboki Wdech

25. [AI · desc] ‘그건… 내꺼야!’를 사용하는 턴이면 자신의 속도가 1로 고정되고 턴 시작 시, 스테이지 내 모든 대상에게 [Breath] 위력 6, [Breath] 횟수 6 부여\n\n해당 턴 종료 시에 [Breath] 위력 5, [Breath] 횟수 5를 초과한 수치만큼 전부 소모하고, 다음 턴 시작 시 그 수치만큼 머리에 [Breath] 위력과 [Breath] 횟수를 부여
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863203].desc
   EN: In the turn this unit uses 'That's... Mine!', fix its Speed to 1. At Turn Start, apply 6 [Breath] Potency and +6 [Breath] Count to all units present on the Stage.\n\nAt the end of the same turn, consume any excess [Breath] Potency and [Breath] Count past 5 Potency and 5 Count; then, at the next Turn Start, apply the same amount of [Breath] Potency and [Breath] Count consumed to the Head Part
   PL: w turze użycia „That's... Mine!”, Szybkość tej jednostki zostaje ustalona na 1. na początku tury nakłada 6 Siły [Breath] i +6 Licznik [Breath] wszystkim jednostkom na scenie.\n\nna koniec tej tury zużywa cały nadmiar Siły [Breath] i Licznika [Breath] powyżej 5 Siły i 5 Licznika; następnie na początku następnej tury nakłada tyle samo Siły [Breath] i Licznika [Breath] na Część-Głowę

26. [AI · name] 산소 포화 상태
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863203].name
   EN: Oxygen-saturated
   PL: Oxygen-saturated

27. [AI · desc] 몸통 파괴 시, 다음 턴에 몸통 부위가 사라지고 사람 부위가 드러남
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863204].desc
   EN: When the Body Part is broken, remove the Body Part next turn and replace it with a Person Part
   PL: gdy Część-Korpus zostaje zniszczona, w następnej turze Korpus znika, a jego miejsce zajmuje Część-Człowiek

28. [AI · name] 늑골 파괴
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863204].name
   EN: Shattered Ribcage
   PL: Shattered Ribcage

29. [AI · desc] 전투 종료 시, 사람이 보유한 [Breath] 위력과 [Breath] 횟수가 반감됨\n다음 턴에 사람 부위가 사라지고 몸통 부위가 회복되어 드러남
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863205].desc
   EN: At Combat End, halve the [Breath] Potency and [Breath] Count on the Person Part\nNext Turn, the Person Part disappears and is replaced by Body Part
   PL: na koniec walki, Siła [Breath] i Licznik [Breath] Części-Człowieka maleją o połowę\nw następnej turze Część-Człowiek znika, a jej miejsce zajmuje Część-Korpus

30. [AI · name] 늑골 재생
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863205].name
   EN: Ribcage Regeneration
   PL: Ribcage Regeneration

31. [AI · desc] 합에서 패배하여 피격받을 때마다 [Breath] 위력 1 감소\n\n일방 공격으로 피격받을 때마다 [Breath] 횟수 1 감소\n\n크리티컬, 패시브 발동 여부와 관계 없이 [Breath] 위력과 [Breath] 횟수가 항상 5 미만으로 내려가지 않음
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863206].desc
   EN: Every time this unit loses a Clash and takes a hit, lose 1 [Breath] Potency\n\nEvery time this unit is hit by an Unopposed Attack, lose 1 [Breath] Count\n\nThis unit's [Breath] Potency and [Breath] Count, regardless of whether an attack hit Critically or whether its Passive activated, does not drop below 5
   PL: za każdą przegraną w Starciu z przyjęciem trafienia, traci 1 Siłę [Breath]\n\nza każde trafienie atakiem bez kontr, traci 1 Licznik [Breath]\n\nSiła [Breath] i Licznik [Breath] tej jednostki — niezależnie od trafień krytycznych i aktywacji pasywki — nie spadają poniżej 5

32. [AI · name] 끊어지는 고통
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863206].name
   EN: Excruciating Suffering
   PL: Excruciating Suffering

33. [AI · desc] 본체의 체력이 40% 이하가 되면 다음 턴에 ‘고통 함께하기’를 사용
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863207].desc
   EN: At 40% or less Core HP, use 'Share the Pain' next turn
   PL: przy 40% lub mniej HP Core, w następnej turze używa „Share the Pain”

34. [AI · name] 절규 소리
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863207].name
   EN: Anguished Screaming
   PL: Anguished Screaming

35. [AI · desc] 사람 사망 시, 다음 턴까지 몸통과 머리의 참격, 관통, 타격 내성 +0.2 (전투당 1회)
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863208].desc
   EN: When the Person dies, both the Body and the Head Parts gain +0.2 Resistance to Slash, Pierce, and Blunt until next turn (once per Encounter)
   PL: gdy Człowiek ginie, Część-Korpus i Część-Głowa zyskują +0.2 Odporności na Cięcie, Przebicie i Uderzenie do następnej tury (raz na walkę)

36. [AI · name] 후유증
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863208].name
   EN: After Effect
   PL: After Effect

37. [AI · desc] 턴 종료시 [BloodDinner]이 20 이상이면, 최대 50까지 소모하여 소모한 [BloodDinner]만큼 본체와 머리 부위 체력 회복\n- 머리 부위가 흐트러졌거나, 파괴된 상태면 발동하지 않음
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863301].desc
   EN: Turn End: at 20+ [BloodDinner], consume up to 50 [BloodDinner] and heal the Core and the Head Parts equal to [BloodDinner] consumed\n- Does not activate if the Head Part is either Staggered or Destroyed
   PL: na koniec tury, przy 20+ [BloodDinner], zużywa do 50 [BloodDinner] i przywraca Core i Części-Głowie HP równe zużytemu [BloodDinner]\n- nie uruchamia się, jeżeli Część-Głowa jest Oszołamiona albo zniszczona

38. [AI · name] 탐닉하는 꽃잎
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863301].name
   EN: Indulgent Petals
   PL: Indulgent Petals

39. [AI · desc] 공격 종료 시 자신의 공격 스킬로 입힌 피해량의 절반만큼 본체, 부위 체력 회복\n- 머리 부위가 흐트러졌거나, 파괴된 상태면 발동하지 않음
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863302].desc
   EN: Attack End: Heal the Core and the Part equal to the amount of damage this unit's Attack Skill dealt\n- Does not activate if the Head Part is either Staggered or Destroyed
   PL: na koniec ataku, przywraca Core i Części HP równe obrażeniom zadanym przez Umiejętność ataku tej jednostki\n- nie uruchamia się, jeżeli Część-Głowa jest Oszołamiona albo zniszczona

40. [AI · name] 한 방울의 양분
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863302].name
   EN: A Drop of Nourishment
   PL: Kropla Pożywienia

41. [AI · desc] 턴 종료시 이번 턴에 자신이 체력을 회복했으면, 회복한 체력 10 당 다음 턴에 [AttackUp] 1, [DefenseDown] 1 얻음 (최대 10)
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863303].desc
   EN: Turn End: if this unit healed HP, gain 1 [AttackUp] and 1 [DefenseDown] next turn for every 10 HP healed (max 10)
   PL: na koniec tury, jeżeli jednostka przywróciła HP, zyskuje 1 [AttackUp] i 1 [DefenseDown] w następnej turze za każde 10 przywróconego HP (maks. 10)

42. [AI · name] 갈망
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863303].name
   EN: Yearning
   PL: Yearning

43. [AI · desc] 현재 [BloodDinner]이 100 이상이면 특수 스킬 사용\n턴 종료시, 자신의 [BloodDinner_Accumulation]이 500 이상이거나, 자신의 현재 체력이 최대 체력의 60% 미만이면 패턴이 변경됨
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863304].desc
   EN: At 100+ [BloodDinner], use a special Skill\nTurn End: at 500+ [BloodDinner_Accumulation] by this unit, or if this unit is at less than 60% HP, gain a new pattern
   PL: przy 100+ [BloodDinner], używa specjalnej Umiejętności\nna koniec tury, jeżeli [BloodDinner_Accumulation] tej jednostki wynosi 500+ albo HP jednostki jest niższe niż 60%, zmienia wzorzec

44. [AI · name] 잔혹한 혈향
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863304].name
   EN: Bloodthirsty Stench
   PL: Bloodthirsty Stench

45. [AI · desc] [Combustion], [Laceration], [Vibration], [Burst], [Sinking]의 위력이 50까지만 누적됨 (특수 화상, 출혈, 진동, 파열, 침잠 포함)
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863305].desc
   EN: [Combustion], [Laceration], [Vibration], [Burst], and [Sinking] Potency only stacks up to 50 (including the Unique variations of above Keywords)
   PL: [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] kumuluje Siłę do maks. 50 (w tym Szczególne warianty powyższych Słów kluczowych)

46. [AI · name] 굴절된 죄악
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863305].name
   EN: Refracted Sin
   PL: Załamany Grzech

47. [AI · desc] 몸통 부위에 스킬로 피해를 입으면, 공격자의 [Laceration] 횟수 1 증가 (인격 당 턴 당 1회)
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863306].desc
   EN: If this unit's Body Part takes damage from an enemy Skill, inflict +1 [Laceration] Count on the attacker (once per turn per Identity)
   PL: gdy Część-Korpus tej jednostki przyjmuje obrażenia od Umiejętności wroga, nakłada +1 Licznik [Laceration] na atakującego (1 raz na turę na Osobowość)

48. [AI · name] 날카로운 가시
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863306].name
   EN: Sharp Thorn
   PL: Sharp Thorn

49. [AI · desc] 턴 시작시 자신의 [BloodDinner_Accumulation] 100 당 [DefenseDown] 1 얻음 (최대 10)\n턴 시작시 자신의 [BloodDinner_Accumulation] 200 당 [TakeHpHealIncrease] 1 얻음 (최대 5)
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863307].desc
   EN: Turn Start: gain 1 [DefenseDown] for every 100 [BloodDinner_Accumulation] by this unit (max 10)\nTurn Start: gain 1 [TakeHpHealIncrease] for every 200 [BloodDinner_Accumulation] by this unit (max 5)
   PL: na początku tury, zyskuje 1 [DefenseDown] za każde 100 [BloodDinner_Accumulation] tej jednostki (maks. 10)\nna początku tury, zyskuje 1 [TakeHpHealIncrease] za każde 200 [BloodDinner_Accumulation] tej jednostki (maks. 5)

50. [AI · name] 끝없는 갈증
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863307].name
   EN: Endless Thirst
   PL: Endless Thirst

51. [AI · desc] 3배수 턴마다 선택지 이벤트 발생.
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863308].desc
   EN: Triggers a Choice Event every 'multiple of 3' turns.
   PL: uruchamia Wydarzenie Wyboru co turę będącą wielokrotnością 3.

52. [AI · name] 끝없는 갈망
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863308].name
   EN: Endless Yearning
   PL: Endless Yearning

53. [AI · desc] 이 캐릭터가 등장한지 9턴 경과하면, 다음 턴부터 [AttackUp]를 10턴 이상 경과한 턴 당 1씩 얻음 (최대 10)
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863309].desc
   EN: If 9 turns have passed since this unit appeared on the field, starting next turn, gain 1 [AttackUp] every turn past the 10th turn (max 10)
   PL: jeżeli od pojawienia się tej jednostki na polu minęło 9 tur, od następnej tury zyskuje 1 [AttackUp] za każdą turę po 10. (maks. 10)

54. [AI · name] 굴절률 증가
   źródło: Passives_Abnormality_Refraction5.json :: dataList[id=863309].name
   EN: Increased Refraction Rate
   PL: Increased Refraction Rate

55. [AI · desc] 이 캐릭터가 전투에 등장하면, [TimeEntangleFour] 얻음\n[TimeGapAb]가 없으면, [TimeGapAb]를 ([TimeEntangleDesc] 단계 x  400)만큼 얻음. ([TimeEntangleDesc] 단계 당 1회)\n\n[TimeEntangleDesc] 3, 4단계에서 <color=#ff6000><mark=#ff000040><b><u>[TimeGapAb]를 모두 잃으면 패턴이 변경되고, 다음 턴 동안 흐트러짐</u></b></mark></color>\n\n[TimeEntangleDesc] 2단계에서 <color=#ff6000><mark=#ff000040><b><u>[TimeGapAb]를 모두 잃으면 패턴이 변경됨</u></b></mark></color>\n\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력, 흐트러짐 손상 피해량 -30%
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955002].desc
   EN: Upon entering the Encounter, this unit gains [TimeEntangleFour]\nIf this unit does not have [TimeGapAb], this unit gains [TimeGapAb] equal to ([TimeEntangleDesc] stage x 400) (once per [TimeEntangleDesc] stage)\n\nAt stage 3 and 4 [TimeEntangleDesc], <color=#ff6000><mark=#ff000040><b><u>if this unit loses all [TimeGapAb], the pattern changes and become Staggered for the next turn</u></b></mark></color>\n\nAt stage 2 [TimeEntangleDesc], <color=#ff6000><mark=#ff000040><b><u>if this unit loses all [TimeGapAb], the pattern changes</u></b></mark></color>\n\nTake -30% HP, SP damage from [Combustion], [Laceration], [Burst], and [Sinking]; -30% to Stagger Threshold raised by [Vibration]
   PL: po pojawieniu się w walce ta jednostka zyskuje [TimeEntangleFour]\njeżeli ta jednostka nie ma [TimeGapAb], zyskuje [TimeGapAb] równe (stopień [TimeEntangleDesc] x 400) (1 raz na stopień [TimeEntangleDesc])\n\nna stopniu 3 i 4 [TimeEntangleDesc], <color=#ff6000><mark=#ff000040><b><u>jeżeli ta jednostka straci całą wartość [TimeGapAb], wzorzec się zmienia, a w następnej turze przechodzi w Oszołamienie</u></b></mark></color>\n\nna stopniu 2 [TimeEntangleDesc], <color=#ff6000><mark=#ff000040><b><u>jeżeli ta jednostka straci całą wartość [TimeGapAb], wzorzec się zmienia</u></b></mark></color>\n\notrzymuje -30% obrażeń HP i Poczytalności od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]; [Vibration] podnosi Próg Oszołomienia o 30% mniej

56. [AI · name] 중첩된 잔상
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955002].name
   EN: Superposed Afterimage
   PL: Superposed Afterimage

57. [AI · desc] <color=#ff9000><mark=#ff000040><b><u>일방 공격으로 받는 피해량 -50%</u></b></mark></color>\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -50%\n[UnlockBuff_Base]으로 정신력 회복 시 정신력이 15 미만이면, 정신력을 15까지 회복\n\n스테이지 시작 시, [BurningWoundRien_Mask] 얻고 정신력을 45까지 회복\n\n체력이 55% 이하면, 턴이 종료되고 페이즈 변경\n- 자신의 고유 효과 외 나머지 효과 전부 소멸\n- [StackRienSpecialSkill] 0으로 초기화
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955101].desc
   EN: <color=#ff9000><mark=#ff000040><b><u>Take -50% damage from Unopposed Attacks</u></b></mark></color>\nTake -50% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]\nWhen healing SP from [UnlockBuff_Base], if this unit's SP is below 15, heal SP up to 15\n\nEncounter Start: Gain [BurningWoundRien_Mask] and heal SP up to 45\n\nAt 55%- HP, end the turn and gain a new pattern\n- Remove all effects other than those exclusive to this unit\n- Change [StackRienSpecialSkill] Stack to 0
   PL: <color=#ff9000><mark=#ff000040><b><u>otrzymuje -50% obrażeń z ataków bez kontr</u></b></mark></color>\notrzymuje -50% obrażeń od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]\ngdy odzyskuje Poczytalność z [UnlockBuff_Base], jeżeli Poczytalność tej jednostki jest poniżej 15, przywraca ją do 15\n\nna początku walki zyskuje [BurningWoundRien_Mask] i przywraca Poczytalność do 45\n\nprzy 55% HP lub mniej, tura się kończy i rozpoczyna się nowy wzorzec\n- usuwa wszystkie efekty inne niż własne tej jednostki\n- zmienia Stos [StackRienSpecialSkill] na 0

58. [AI · flavor] 지령이 말한 대로 그때를 기다렸다고.\n딸이 나가도 기다리고 기다렸지.\n\n그러다 림버스 컴퍼니에서 연락이 왔고 뒷문이 열려있더구나.\n그리고 단말기가 울려서 딸을 데리러 가야 할 때가 되었다는 것을 알았지.
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955101].flavor
   EN: I waited for "the moment" as the Prescript told me to.\nEven after my darling daughter left, I waited.\n\nAnd after a while, I was contacted by Limbus Company, and saw that the Backdoor was open.\nThat's when the device beeped and let me know that it was finally time to bring my daughter home.
   PL: Czekałem na „tamtą chwilę", tak jak nakazywała Preskrypcja.\nCzekałem, nawet gdy moja córeczka odeszła.\n\nPo pewnym czasie skontaktowało się ze mną Limbus Company, a ja zobaczyłem, że tylne drzwi są otwarte.\nWtedy urządzenie zapiszczało i dało mi znać, że przyszedł czas, by przywrócić córkę do domu.

59. [AI · name] 검지 아비 뤼엔
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955101].name
   EN: Rien, The Index Nursefather
   PL: Rien, The Index Nursefather

60. [AI · desc] <color=#ff9000><mark=#ff000040><b><u>코인마다 무기가 무작위로 정해지며 특수 효과 적용</u></b></mark></color>\n- [RienWeapon01Hatchet]\n- [RienWeapon02Stiletto]\n- [RienWeapon03Greatsword]\n- [RienWeapon04Rapier]\n- [RienWeapon05Sledgehammer]\n- [RienWeapon06Ultragreatsword]\n- [RienWeapon07Lance]\n- [RienWeapon08Chain]\n- [RienWeapon09Scythe]\n\n공격 스킬 사용 시, [StackRienSpecialSkill] 1 얻음 (최대 9)\n- 스킬별 1회 획득 가능 (동일한 스킬로 2를 초과하여 얻을 수 없음)\n\n<color=#ff9000><mark=#ff000040><b><u>턴 시작 시 [StackRienSpecialSkill]가 9면, 강력한 스킬을 사용</u></b></mark></color>\n- 첫 사용 후 공격 종료 시, [Shin_Rien] 얻음\n- 스킬 종류별 [StackRienSpecialSkill] 획득 여부 초기화\n- 속도 최솟값, 최댓값 +15\n- 턴 종료 시 다음 턴에, [Vulnerable] 1, [ResultReduction] 2 얻음\n\n등장 이후 네 번째 턴 시작 시, [StackRienSpecialSkill]가 9 미만이면, 9까지 증가하고 (증가한 수치 x 3)만큼 [KarmaOfIndexRien] 얻음\n- 이후 네 턴마다 이 효과 발동
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955102].desc
   EN: <color=#ff9000><mark=#ff000040><b><u>A random weapon is assigned to every Coin. Each weapon has a unique effect.</u></b></mark></color>\n- [RienWeapon01Hatchet]\n- [RienWeapon02Stiletto]\n- [RienWeapon03Greatsword]\n- [RienWeapon04Rapier]\n- [RienWeapon05Sledgehammer]\n- [RienWeapon06Ultragreatsword]\n- [RienWeapon07Lance]\n- [RienWeapon08Chain]\n- [RienWeapon09Scythe]\n\nWhen using an Attack Skill, gain 1 [StackRienSpecialSkill] (max 9)\n- Can be gained once per Skill; does not gain Stack from the same Skill twice\n\n<color=#ff9000><mark=#ff000040><b><u>Turn Start: At 9 [StackRienSpecialSkill] Stacks, use a powerful Skill</u></b></mark></color>\n- Attack End: After using the powerful Skill for the first time, gain [Shin_Rien]\n- Reset the per-Skill [StackRienSpecialSkill] cap\n- Min & Max Speed +15\n- Turn End: Gain 1 [Vulnerable] and 2 [ResultReduction] next turn\n\nTurn 4 Start after entering the field: At less than 9 [StackRienSpecialSkill], bring its Stack to 9; then, gain (Stack gained x 3) [KarmaOfIndexRien]\n- Then, activate this effect every 4 turns
   PL: <color=#ff9000><mark=#ff000040><b><u>każdej monecie przypisywana jest losowa broń; każda broń ma unikatowy efekt.</u></b></mark></color>\n- [RienWeapon01Hatchet]\n- [RienWeapon02Stiletto]\n- [RienWeapon03Greatsword]\n- [RienWeapon04Rapier]\n- [RienWeapon05Sledgehammer]\n- [RienWeapon06Ultragreatsword]\n- [RienWeapon07Lance]\n- [RienWeapon08Chain]\n- [RienWeapon09Scythe]\n\nprzy użyciu Umiejętności ataku zyskuje 1 [StackRienSpecialSkill] (maks. 9)\n- można zdobyć 1 raz na Umiejętność; ta sama Umiejętność nie daje Stosu drugi raz\n\n<color=#ff9000><mark=#ff000040><b><u>na początku tury przy 9 [StackRienSpecialSkill], używa potężnej Umiejętności</u></b></mark></color>\n- po zakończeniu ataku po pierwszym użyciu zyskuje [Shin_Rien]\n- resetuje licznik zdobywania [StackRienSpecialSkill] per Umiejętność\n- Szybkość minimalna i maksymalna +15\n- na koniec tury zyskuje w następnej turze 1 [Vulnerable] i 2 [ResultReduction]\n\nprzy czwartym początku tury po pojawieniu się w walce, jeżeli [StackRienSpecialSkill] jest poniżej 9, podnosi Stos do 9, po czym zyskuje (liczba zdobytych Stosów x 3) [KarmaOfIndexRien]\n- następnie ten efekt aktywuje się co 4 tury

61. [AI · flavor] 단말기 안에는 특이점과 유사한 기술을 이용해 형태와 질량을 변동시킬 수 있는, 금속 같은 액체가 들어 있다.\n이 액체는 단말기가 수령한 지령에 따라 모습을 바꾸며, 살해 대상의 정보와 주어진 제한 시간에 맞춰 무기로 변환된다.\n어느 날에는 지나치게 작은 단검이 배정되어 다른 무기로 바뀌기를 기다렸지만, 살해 제한 시간이 다가올 때까지 쓸만한 무기가 나오지 않았다. 결국, 마지막까지 기다려 나온 것이 포크였기에, 그 포크로 대상을 죽여야만 했다.
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955102].flavor
   EN: A vial of what looks like liquid metal capable of changing its shape and mass, its qualities almost like those of Singularities, swishes inside the Device.\nThe form the fluid takes is contingent on the Prescript the Device receives. The weapons it produces depend on the information regarding the target and the time limit given to carry out the assassination.\nOne day, as he received a dagger too small for the task, he elected to wait until it produced a different weapon. However, despite the approaching deadline, it refused to provide him a proper weapon; he had no choice but to kill his target with a fork.
   PL: Wewnątrz Urządzenia chlupocze fiolka płynnego metalu zdolnego zmieniać kształt i masę — jego właściwości niemal przypominają Singularności.\nPostać, jaką przybiera płyn, zależy od Preskrypcji otrzymanej przez Urządzenie. Wytwarzana broń zależy od informacji o celu i limitu czasu wyznaczonego na dokonanie zabójstwa.\nPewnego dnia otrzymał sztylet zbyt mały do tego zadania i postanowił zaczekać, aż pojawi się inna broń. Jednak mimo zbliżającego się terminu Urządzenie nie chciało dać mu porządnej broni; nie pozostało mu nic innego, jak zabić cel widelcem.

62. [AI · name] 신탁 단말기 [카두세우스]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955102].name
   EN: Oracle Device [Caduceus]
   PL: Oracle Device [Caduceus]

63. [AI · desc] 턴 시작 시,\n- [UnlockBuff_Base] 단계에 따라 [IndexPrescript_Base_2nd] 얻음\n- 무작위 수감자에게 [IndexPrescriptTargetToPersonality]을 부여하고, 우선 공격함\n<color=#ff9000><mark=#ff000040><b><u>- [IndexPrescriptTargetToPersonality]에게 사용하는 스킬의 코인이 전부 [SuperCoin]으로 변경됨</u></b></mark></color>\n\n공격 시 [IndexPrescriptTargetToPersonality]이 사망하거나 대상을 공격하지 못하게 될 경우,\n<color=#ff9000><mark=#ff000040><b><u>사용하지 않은 나머지 스킬을 무작위 수감자에게 사용\n- 현재 체력이 가장 낮은 대상 우선 (체력이 1인 경우 제외)\n- 무작위로 선택된 수감자가 사망하거나 체력이 1이 될 경우, 다른 수감자에게 반복</u></b></mark></color>\n\n[BlessingOfIndexPrescriptEnemy]당 [IndexPrescriptTargetToPersonality]에게 가하는 피해량 +2.5% (최대 20%)\n- [BlessingOfIndexPrescriptEnemy]가 9면, 대신 모든 대상에게 가하는 피해량 +30%
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955103].desc
   EN: Turn Start:\n- Gain [IndexPrescript_Base_2nd] based on [UnlockBuff_Base] stage on self\n- Apply [IndexPrescriptTargetToPersonality] against a random Sinner, and prioritize attacking them\n<color=#ff9000><mark=#ff000040><b><u>- When using a Skill against [IndexPrescriptTargetToPersonality], convert all Coins on that Skill to [SuperCoin]s</u></b></mark></color>\n\nWhen attacking, if [IndexPrescriptTargetToPersonality] is killed, or if this unit can no longer attack that target, <color=#ff9000><mark=#ff000040><b><u>use the remaining Skills against a random Sinner\n- Prioritizes targets with the lowest current HP, unless they have 1 HP\n- When the randomly chosen Sinner is killed, or if the said Sinner's HP is brought down to 1, repeat this effect on another Sinner</u></b></mark></color>\n\nDeal +2.5% damage against [IndexPrescriptTargetToPersonality] for every [BlessingOfIndexPrescriptEnemy] (max 20%)\n- At 9 [BlessingOfIndexPrescriptEnemy], deal +30% damage against all targets
   PL: na początku tury:\n- zyskuje [IndexPrescript_Base_2nd] zgodnie ze stopniem [UnlockBuff_Base]\n- nakłada [IndexPrescriptTargetToPersonality] na losowego Grzesznika i atakuje go priorytetowo\n<color=#ff9000><mark=#ff000040><b><u>- monety Umiejętności używanej przeciwko [IndexPrescriptTargetToPersonality] w całości zmieniają się w [SuperCoin]y</u></b></mark></color>\n\njeżeli podczas ataku [IndexPrescriptTargetToPersonality] zginie lub jednostka nie może już zaatakować tego celu, <color=#ff9000><mark=#ff000040><b><u>używa pozostałych, niewykorzystanych Umiejętności na losowego Grzesznika\n- priorytet: cele z najniższym aktualnym HP (poza celami z 1 HP)\n- gdy losowo wybrany Grzesznik zginie lub jego HP spadnie do 1, powtarza ten efekt na innym Grzeszniku</u></b></mark></color>\n\nzadaje +2.5% obrażeń przeciwko [IndexPrescriptTargetToPersonality] za każdy [BlessingOfIndexPrescriptEnemy] (maks. 20%)\n- przy 9 [BlessingOfIndexPrescriptEnemy], zamiast tego zadaje +30% obrażeń wszystkim celom

64. [AI · flavor] 제가 가족을 꾸리길 원하십니까. \n\n“당신 같은 남편을 어쩜 이렇게 운명적으로 만날 수 있었을까요.”
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955103].flavor
   EN: Do you wish me to raise a family?\n\n"It must've been fate that brought us together. To think that I'd ever meet a husband like you..."
   PL: Chce pan, żebym założyła rodzinę?\n\n„To musiał być los, który nas połączył. Pomyśleć, że mogłam spotkać męża takiego jak ty..."

65. [AI · name] 지령의 뜻
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955103].name ; dataList[id=955203].name
   EN: Will of the Prescript
   PL: Will of the Prescript

66. [AI · desc] 이번 턴에 [IndexPrescript_Base_2nd]을 수행했으면,\n턴 종료 시 정신력 10 회복, [BlessingOfIndexPrescriptEnemy] 3 얻음 (턴당 1회)\n\n이번 턴에<color=#ff9000><mark=#ff000040><b><u>[IndexPrescript_Base_2nd]을 수행하지 못했으면,\n턴 종료 시 [KarmaOfIndexRien] 8 얻음</u></b></mark></color>\n- [UnlockBuff_Base]이 없으면, 턴 종료 시 [BlessingOfIndexPrescriptEnemy] 1 얻음\n- [BlessingOfIndexPrescriptEnemy]가 9면, [KarmaOfIndexRien]를 얻지 않음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955104].desc
   EN: Turn End: If [IndexPrescript_Base_2nd] was executed this turn, heal 10 SP and gain 3 [BlessingOfIndexPrescriptEnemy] (once per turn)\n\n<color=#ff9000><mark=#ff000040><b><u>Turn End: If [IndexPrescript_Base_2nd] was not executed this turn, gain 8 [KarmaOfIndexRien]</u></b></mark></color>\n- If this unit does not have [UnlockBuff_Base], gain 1 [BlessingOfIndexPrescriptEnemy] at Turn End\n- At 9 [BlessingOfIndexPrescriptEnemy], does not gain [KarmaOfIndexRien]
   PL: na koniec tury, jeżeli w tej turze wykonano [IndexPrescript_Base_2nd], przywraca 10 Poczytalności i zyskuje 3 [BlessingOfIndexPrescriptEnemy] (1 raz na turę)\n\n<color=#ff9000><mark=#ff000040><b><u>na koniec tury, jeżeli w tej turze nie wykonano [IndexPrescript_Base_2nd], zyskuje 8 [KarmaOfIndexRien]</u></b></mark></color>\n- jeżeli jednostka nie ma [UnlockBuff_Base], na koniec tury zyskuje 1 [BlessingOfIndexPrescriptEnemy]\n- przy 9 [BlessingOfIndexPrescriptEnemy] nie zyskuje [KarmaOfIndexRien]

67. [AI · flavor] 제가 가족을 잃기를 원하십니까.\n\n“여보. 잠시 북부에 좀 다녀올게.”\n“아, 오후에 택배가 오기로 했으니 대신 받아줄 수 있겠니, 딸?”
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955104].flavor
   EN: Do you wish me to lose my family?\n\n"Honey, I gotta take a quick trip up north today."\n"Ah, also—hey, buddy. I'm expecting a package this afternoon, so would you be a dear and pick it up for me, sweetheart?"
   PL: Chce pan, żebym stracił rodzinę?\n\n„Kochanie, wybieram się dziś na chwilę na północ."\n„A, i jeszcze — hej, ty. Czekam dziś na paczkę, przyniósłbyś ją za mnie, kochanie?"

68. [AI · name] 지령 수행
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955104].name ; dataList[id=955204].name
   EN: Undertake Prescript
   PL: Undertake Prescript

69. [AI · desc] 턴 종료 시 [BlessingOfIndexPrescriptEnemy]가 3/6/9거나 체력이 95%/85%/75% 이하면,\n- [UnlockBuff_Rien1]/[UnlockBuff_Rien2]/[UnlockBuff_Rien3] 얻음\n\n등장 이후 첫 번째 턴 종료 시 [UnlockBuff_Base] 단계가 1 미만이면, [UnlockBuff_Rien1] 얻음\n등장 이후 세 번째 턴 종료 시 [UnlockBuff_Base] 단계가 2 미만이면, [UnlockBuff_Rien2] 얻음\n\n체력 또는 턴 조건으로 [UnlockBuff_Base] 시,\n- [BlessingOfIndexPrescriptEnemy]가 3/6/9 미만이면, 3/6/9로 변경,\n증가한 수치 1당 다음 턴 시작 시 [KarmaOfIndexRien] 5 얻음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955105].desc
   EN: Turn End: At 3/6/9 [BlessingOfIndexPrescriptEnemy] or at 95%-/85%-/75%- HP,- Gain [UnlockBuff_Rien1]/[UnlockBuff_Rien2]/[UnlockBuff_Rien3]\n\nTurn 1 End after entering the field: At lower than [UnlockBuff_Base] stage 1, gain [UnlockBuff_Rien1]\nTurn 3 End after entering the field: At lower than [UnlockBuff_Base] stage 2, gain [UnlockBuff_Rien2]\n\nWhen [UnlockBuff_Base] is activated due to HP or Turn conditionals:\n- At less than 3/6/9 [BlessingOfIndexPrescriptEnemy] Stack, raise them to 3/6/9\nGain 5 [KarmaOfIndexRien] at the next Turn Start for every Stack gained
   PL: na koniec tury, przy 3/6/9 [BlessingOfIndexPrescriptEnemy] lub przy 95%/85%/75% HP lub mniej, zyskuje [UnlockBuff_Rien1]/[UnlockBuff_Rien2]/[UnlockBuff_Rien3]\n\nprzy pierwszym końcu tury od pojawienia się w walce, jeżeli stopień [UnlockBuff_Base] jest niższy niż 1, zyskuje [UnlockBuff_Rien1]\nprzy trzecim końcu tury od pojawienia się w walce, jeżeli stopień [UnlockBuff_Base] jest niższy niż 2, zyskuje [UnlockBuff_Rien2]\n\ngdy [UnlockBuff_Base] aktywuje się przez warunek HP lub tur:\n- jeżeli Stosy [BlessingOfIndexPrescriptEnemy] są poniżej 3/6/9, podnosi je do 3/6/9\nzyskuje 5 [KarmaOfIndexRien] na początku następnej tury za każdy zdobyty Stos

70. [AI · flavor] “지령을 따라가다 보면 닫힌 것들이 풀리기 마련.”
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955105].flavor
   EN: "Following the Prescripts is to unlock what is locked."
   PL: „Podążanie za Nakazami odblokowuje to, co zamknięte.”

71. [AI · name] 해금
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955105].name
   EN: Unlock
   PL: Unlock

72. [AI · desc] [PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 15로 변경됨
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955106].desc
   EN: Apply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, raise SP to 15
   PL: nakłada efekt [PanicChangeLock]\nna koniec tury, jeżeli ta jednostka jest w Panice, Poczytalność rośnie do 15

73. [AI · name] 패닉 변경 불가
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955106].name ; dataList[id=955205].name ; dataList[id=955312].name
   EN: Fixed Panic
   PL: Zablokowana Panika

74. [AI · desc] <color=#ff9000><mark=#ff000040><b><u>일방 공격으로 받는 피해량 -75%</u></b></mark></color>\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 피해량 -75%\n[UnlockBuff_Base]으로 정신력 회복 시 정신력이 30 미만이면, 정신력을 30까지 회복\n\n체력이 55% 이하가 되어 페이즈 변경 시, 다음 효과 적용\n- 자신의 고유 효과를 제외한 나머지 효과 전부 소멸\n- [StackRienSpecialSkill] 0으로 초기화\n- [IndexPrescript_RienSecondPhase] 얻음\n- [BurningWoundRien_Mask]이 [BurningWoundRien]로 변경\n- [KarmaOfIndexRien]가 [KarmaOfIndexRien_2Phase]로 변경되고 10 얻음\n- [Shin_Rien]이 없으면 즉시 얻음\n\n체력이 25% 이하면 패턴이 변경되어 특정 스킬이 더욱 강력해짐
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955201].desc
   EN: <color=#ff9000><mark=#ff000040><b><u>Take -75% damage from Unopposed Attacks</u></b></mark></color>\nTake -75% damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]\nWhen healing SP from [UnlockBuff_Base], if this unit's SP is below 30, heal up to 30 SP\n\nWhen this unit enters a new phase at 55% HP, gain the following effects:\n- Remove all effects other than those exclusive to this unit\n- Reset [StackRienSpecialSkill] Stack to 0\n- Gain [IndexPrescript_RienSecondPhase]\n- Convert [BurningWoundRien_Mask] to [BurningWoundRien]\n- Convert [KarmaOfIndexRien] to [KarmaOfIndexRien_2Phase]; then gain 10 Stacks of that effect\n- If this unit does not have [Shin_Rien], immediately gain that effect\n\nAt 25% or lower HP, gain a new pattern and greatly enhance a certain Skill
   PL: <color=#ff9000><mark=#ff000040><b><u>otrzymuje -75% obrażeń z ataków bez kontr</u></b></mark></color>\notrzymuje -75% obrażeń od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]\ngdy odzyskuje Poczytalność z [UnlockBuff_Base], jeżeli Poczytalność tej jednostki jest poniżej 30, przywraca ją do 30\n\ngdy ta jednostka wchodzi w nową fazę przy 55% HP, zyskuje następujące efekty:\n- usuwa wszystkie efekty inne niż własne tej jednostki\n- resetuje Stos [StackRienSpecialSkill] do 0\n- zyskuje [IndexPrescript_RienSecondPhase]\n- zamienia [BurningWoundRien_Mask] w [BurningWoundRien]\n- zamienia [KarmaOfIndexRien] w [KarmaOfIndexRien_2Phase], po czym zyskuje 10 Stosów tego efektu\n- jeżeli ta jednostka nie ma [Shin_Rien], natychmiast go zyskuje\n\nprzy 25% HP lub mniej zyskuje nowy wzorzec i znacznie wzmacnia pewną Umiejętność

75. [AI · flavor] 누군가를 따라해야 하는 것만 같았고 그게 누군지 몰라 지령을 의심하고 거스를 뻔했지만, 뒤늦게 자신이 누구를 닮게 되었는지 깨닫고, 지령의 뜻을 받아들여 완성된 거짓 아비.
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955201].flavor
   EN: Once, he harbored a suspicion that he was being shaped into an imitation of someone; he doubted the Will and nearly defied it, for he did not know whom he was to mimic. Only when it was too late did he understand its intent and come to accept the Prescript's will.\nOnly then was the false father completed.
   PL: Kiedyś podejrzewał, że ma stać się czyimś naśladownictwem; ponieważ nie wiedział, kogo ma odwzorować, zwątpił w Preskrypcję i niemal jej się sprzeciwił. Dopiero gdy było już za późno, zrozumiał jej zamiar i przyjął wolę Preskrypcji.\nDopiero wtedy został ukończony fałszywy ojciec.

76. [AI · name] 아비 뤼엔 [모조품]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955201].name
   EN: Rien, the Father [Imitation]
   PL: Rien, the Father [Imitation]

77. [AI · desc] <color=#ff9000><mark=#ff000040><b><u>코인마다 무기가 무작위로 정해지며 특수 효과 적용</u></b></mark></color>\n- [RienWeapon01Hatchet2phase]\n- [RienWeapon02Stiletto2phase]\n- [RienWeapon03Greatsword2phase]\n- [RienWeapon04Rapier2phase]\n- [RienWeapon05Sledgehammer2phase]\n- [RienWeapon06Ultragreatsword2phase]\n- [RienWeapon07Lance2phase]\n- [RienWeapon08Chain2phase]\n- [RienWeapon09Scythe2phase]\n\n공격 스킬 사용 시, [StackRienSpecialSkill] 1 얻음 (최대 9)\n- 스킬별 1회 획득 가능 (동일한 스킬로 2를 초과하여 얻을 수 없음)\n- 특수 패턴에서만 사용하는 스킬로는 얻지 않음\n\n턴 시작 시 [StackRienSpecialSkill]가 9면, 강력한 스킬을 사용\n- 스킬 종류별 [StackRienSpecialSkill] 획득 여부 초기화\n- 속도 최솟값, 최댓값 +15\n- 턴 종료 시 다음 턴에, [Vulnerable] 2, [ResultReduction] 3 얻음\n\n페이즈가 변경된 턴부터 효과 발동\n- 세 턴마다 [StackRienSpecialSkill]가 9 미만이면,\n9까지 증가하고 (증가한 수치 x 5)만큼 [KarmaOfIndexRien_2Phase] 얻음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955202].desc
   EN: <color=#ff9000><mark=#ff000040><b><u>A random weapon is assigned to every Coin. Each weapon has a unique effect.</u></b></mark></color>\n- [RienWeapon01Hatchet2phase]\n- [RienWeapon02Stiletto2phase]\n- [RienWeapon03Greatsword2phase]\n- [RienWeapon04Rapier2phase]\n- [RienWeapon05Sledgehammer2phase]\n- [RienWeapon06Ultragreatsword2phase]\n- [RienWeapon07Lance2phase]\n- [RienWeapon08Chain2phase]\n- [RienWeapon09Scythe2phase]\n\nWhen using an Attack Skill, gain 1 [StackRienSpecialSkill] (max 9)\n- Can be gained once per Skill; does not gain Stack from the same Skill twice\n- Does not gain Stack from a Skill used only in a special pattern\n\nTurn Start: At 9 [StackRienSpecialSkill] Stacks, use a powerful Skill\n- Reset the per-Skill [StackRienSpecialSkill] cap\n- Min & Max Speed +15\n- Turn End: Gain 2 [Vulnerable] and 3 [ResultReduction] next turn\n\nActivate the following, starting from the turn in which the phase changed\n- Every 3 turns, at less than 9 [StackRienSpecialSkill], bring its Stack to 9; then, gain (Stack gained x 5) [KarmaOfIndexRien_2Phase]
   PL: <color=#ff9000><mark=#ff000040><b><u>każdej monecie przypisywana jest losowa broń; każda broń ma unikatowy efekt.</u></b></mark></color>\n- [RienWeapon01Hatchet2phase]\n- [RienWeapon02Stiletto2phase]\n- [RienWeapon03Greatsword2phase]\n- [RienWeapon04Rapier2phase]\n- [RienWeapon05Sledgehammer2phase]\n- [RienWeapon06Ultragreatsword2phase]\n- [RienWeapon07Lance2phase]\n- [RienWeapon08Chain2phase]\n- [RienWeapon09Scythe2phase]\n\nprzy użyciu Umiejętności ataku zyskuje 1 [StackRienSpecialSkill] (maks. 9)\n- można zdobyć 1 raz na Umiejętność; ta sama Umiejętność nie daje Stosu drugi raz\n- nie zyskuje Stosu z Umiejętności używanych tylko w specjalnym wzorcu\n\nna początku tury przy 9 [StackRienSpecialSkill], używa potężnej Umiejętności\n- resetuje licznik zdobywania [StackRienSpecialSkill] per Umiejętność\n- Szybkość minimalna i maksymalna +15\n- na koniec tury zyskuje w następnej turze 2 [Vulnerable] i 3 [ResultReduction]\n\nefekt aktywuje się od tury, w której nastąpiła zmiana fazy\n- co 3 tury, jeżeli [StackRienSpecialSkill] jest poniżej 9,\npodnosi Stos do 9, po czym zyskuje (liczba zdobytych Stosów x 5) [KarmaOfIndexRien_2Phase]

78. [AI · flavor] 전파를 통해 지령을 보내는 도시의 신, 헤르메스가 선사한 최고의 무기이자 저주.
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955202].flavor
   EN: An unparalleled weapon and a curse bestowed by Hermes, a god of the City whose Prescripts are distributed by radio waves.
   PL: Najlepsza broń i przekleństwo podarowane przez Hermesa, boga Miasta, którego Prescripty rozsyłane są falami radiowymi.

79. [AI · name] 신탁 단말기 [카두세우스] - 완전 해금
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955202].name
   EN: Oracle Device [Caduceus] - Full Unlock
   PL: Oracle Device [Caduceus] - Full Unlock

80. [AI · desc] 턴 시작 시,\n- 무작위 수감자에게 [IndexPrescriptTargetToPersonality]을 부여하고, 우선 공격함\n<color=#ff9000><mark=#ff000040><b><u>- [IndexPrescriptTargetToPersonality]에게 사용하는 스킬의 코인이 전부 [SuperCoin]으로 변경됨</u></b></mark></color>\n- [BlessingOfIndexPrescriptEnemy]만큼 [Protection] 얻음 (최대 9)\n<color=#ff9000><mark=#ff000040><b><u>- [KarmaOfIndexRien_2Phase] 20당, 1 감소</u></b></mark></color>\n\n공격 시 [IndexPrescriptTargetToPersonality]이 사망하거나 대상을 공격하지 못하게 될 경우, <color=#ff9000><mark=#ff000040><b><u>사용하지 않은 나머지 스킬을 다른 무작위 수감자 한 명에게 사용\n- 현재 체력이 가장 낮은 대상 우선 (체력 1인 경우 제외)\n- 무작위로 선택된 수감자가 사망하거나 체력이 1이 될 경우, 다른 수감자에게 반복</u></b></mark></color>\n\n[BlessingOfIndexPrescriptEnemy]당 [IndexPrescriptTargetToPersonality]에게 가하는 피해량 +5% (최대 40%)\n- [BlessingOfIndexPrescriptEnemy]가 9면, 대신 모든 대상에게 가하는 피해량 +50%\n\n페이즈가 변경되고 두 번째 턴부터 효과 발동\n- 턴 시작 시 [BlackNightmare] 얻음.\n· 직전 턴에 강력한 스킬을 사용하였으면, 해당 턴에는 [BlackNightmare] 사라짐
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955203].desc
   EN: Turn Start:\n- Apply [IndexPrescriptTargetToPersonality] against a random Sinner, and prioritize attacking them\n<color=#ff9000><mark=#ff000040><b><u>- When using a Skill against [IndexPrescriptTargetToPersonality], convert all Coins on that Skill to [SuperCoin]s</u></b></mark></color>\n- Gain [Protection] equal to [BlessingOfIndexPrescriptEnemy] (max 9)\n<color=#ff9000><mark=#ff000040><b><u>\n- Lose 1 Stack for every 20 [KarmaOfIndexRien_2Phase]</u></b></mark></color>\n\nWhen attacking, if [IndexPrescriptTargetToPersonality] is killed, or if this unit can no longer attack that target, <color=#ff9000><mark=#ff000040><b><u>use the remaining Skills against a random other Sinner\n- Prioritizes targets with the lowest current HP, unless they have 1 HP\n- When the randomly chosen Sinner is killed, or if the said Sinner's HP is brought down to 1, repeat this effect on another Sinner</u></b></mark></color>\n\nDeal +5% damage against [IndexPrescriptTargetToPersonality] for every [BlessingOfIndexPrescriptEnemy] (max 40%)\n- At 9 [BlessingOfIndexPrescriptEnemy], deal +50% damage against all targets\n\nStarting from the first turn after the phase change, activate the following effects:\n- Turn Start: Gain [BlackNightmare]\n· If this unit used a powerful attack in the previous turn, lose [BlackNightmare] for that turn
   PL: na początku tury:\n- nakłada [IndexPrescriptTargetToPersonality] na losowego Grzesznika i atakuje go priorytetowo\n<color=#ff9000><mark=#ff000040><b><u>- monety Umiejętności używanej przeciwko [IndexPrescriptTargetToPersonality] w całości zmieniają się w [SuperCoin]y</u></b></mark></color>\n- zyskuje [Protection] równy wartości [BlessingOfIndexPrescriptEnemy] (maks. 9)\n<color=#ff9000><mark=#ff000040><b><u>- traci 1 Stos za każde 20 [KarmaOfIndexRien_2Phase]</u></b></mark></color>\n\njeżeli podczas ataku [IndexPrescriptTargetToPersonality] zginie lub jednostka nie może już zaatakować tego celu, <color=#ff9000><mark=#ff000040><b><u>używa pozostałych, niewykorzystanych Umiejętności na innego losowego Grzesznika\n- priorytet: cele z najniższym aktualnym HP (poza celami z 1 HP)\n- gdy losowo wybrany Grzesznik zginie lub jego HP spadnie do 1, powtarza ten efekt na innym Grzeszniku</u></b></mark></color>\n\nzadaje +5% obrażeń przeciwko [IndexPrescriptTargetToPersonality] za każdy [BlessingOfIndexPrescriptEnemy] (maks. 40%)\n- przy 9 [BlessingOfIndexPrescriptEnemy], zamiast tego zadaje +50% obrażeń wszystkim celom\n\nefekty aktywują się od pierwszej tury po zmianie fazy:\n- na początku tury zyskuje [BlackNightmare]\n· jeżeli w poprzedniej turze użyto potężnego ataku, w tej turze [BlackNightmare] znika

81. [AI · flavor] 가족을 꾸렸습니다.\n\n“당신은 지금 이곳에 있으면 안될 텐데.”\n“아직 작업이 한창이다. 무엇보다 섬세하고 아름답게 장식하고 있거든.”\n“…네놈, 설마 지령을 거스를 셈인가.”
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955203].flavor
   EN: I raised a family.\n\n"You're not supposed to be here right now."\n"My work is still much underway, and I'd like to carve them up in peace so they can attain the most exquisite beauty I can sculpt."\n"... Don't tell me, are you here to defy the Prescript?"
   PL: Założyłem rodzinę.\n\n„Nie powinieneś tu być."\n„Moje dzieło wciąż się toczy; chcę złożyć je w spokoju, by mogło osiągnąć najdoskonalsze piękno, jakie zdołam wyrzeźbić."\n„...Nie mów mi, że przyszedłeś przeciwko Preskrypcji."

82. [AI · desc] 이번 턴에 [IndexPrescript_Base_2nd]을 수행했으면,\n턴 종료 시 정신력 15 회복, [BlessingOfIndexPrescriptEnemy] 1 얻음 (턴당 1회)\n\n이번 턴에 <color=#ff9000><mark=#ff000040><b><u>[IndexPrescript_Base_2nd]을 수행하지 못했으면,\n턴 종료 시 [KarmaOfIndexRien_2Phase] 8 얻고 [BlessingOfIndexPrescriptEnemy] 1 잃음</u></b></mark></color>\n- 강력한 스킬을 사용한 턴일 경우, 대신 [KarmaOfIndexRien_2Phase] 12 얻고 [BlessingOfIndexPrescriptEnemy] 2 잃음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955204].desc
   EN: Turn End: If [IndexPrescript_Base_2nd] was executed this turn, heal 15 SP and gain 1 [BlessingOfIndexPrescriptEnemy] (once per turn)\n\n<color=#ff9000><mark=#ff000040><b><u>Turn End: If [IndexPrescript_Base_2nd] was not executed this turn, gain 8 [KarmaOfIndexRien_2Phase] and lose 1 [BlessingOfIndexPrescriptEnemy]</u></b></mark></color>\n- If this unit used a powerful Skill this turn, gain 12 [KarmaOfIndexRien_2Phase] and lose 2 [BlessingOfIndexPrescriptEnemy] instead
   PL: na koniec tury, jeżeli w tej turze wykonano [IndexPrescript_Base_2nd], przywraca 15 Poczytalności i zyskuje 1 [BlessingOfIndexPrescriptEnemy] (1 raz na turę)\n\n<color=#ff9000><mark=#ff000040><b><u>na koniec tury, jeżeli w tej turze nie wykonano [IndexPrescript_Base_2nd], zyskuje 8 [KarmaOfIndexRien_2Phase] i traci 1 [BlessingOfIndexPrescriptEnemy]</u></b></mark></color>\n- jeżeli w tej turze użyto potężnej Umiejętności, zamiast tego zyskuje 12 [KarmaOfIndexRien_2Phase] i traci 2 [BlessingOfIndexPrescriptEnemy]

83. [AI · flavor] 가족을… 잃었습니다.\n \n“가지마…”\n“이대로 가지마… 아빠…  우리… 살려줘…”
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955204].flavor
   EN: I... lost my family.\n\n"Don't go..."\n"Don't go... Not... like this... Daddy... Please... help us..."
   PL: Rodzina... została... stracona.\n\n„Nie odchodź..."\n„Nie odchodź... Tylko nie... tak... Tato... Prosimy... ratuj nas..."

84. [AI · desc] [PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 30으로 변경됨
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955205].desc
   EN: Apply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, raise SP to 30
   PL: nakłada efekt [PanicChangeLock]\nna koniec tury, jeżeli ta jednostka jest w Panice, Poczytalność rośnie do 30

85. [AI · desc] 스테이지 시작 시, 모든 적에게 [ObservedPerson] 1을 부여하고\n[ObservedPerson]가 적용된 인원 수만큼 [Breath] 위력을 얻고 [Breath] 횟수 증가\n\n턴 시작 시, [ObservedPerson]를 보유하지 않은 대상에게 [ObservedPerson] 1 부여\n\n대상의 [ObservedPerson] 10당 스킬로 부여하는 [Vibration] 위력, [Vibration] 횟수 부여량 +1 (최대 3)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955301].desc
   EN: Encounter Start: Apply 1 [ObservedPerson] on all enemies; then, gain [Breath] Potency and Count equal to the number of units with [ObservedPerson]\n\nTurn Start: Apply 1 [ObservedPerson] against targets without [ObservedPerson]\n\nFor every 10 [ObservedPerson] on the target, inflict +1 more [Vibration] Potency and Count with this unit's Skills (max 3)
   PL: na początku walki nakłada 1 [ObservedPerson] na wszystkich wrogów, po czym zyskuje Moc [Breath] i Licznik [Breath] równy liczbie jednostek z [ObservedPerson]\n\nna początku tury nakłada 1 [ObservedPerson] na cele bez [ObservedPerson]\n\nza każde 10 [ObservedPerson] na celu Umiejętności tej jednostki nakładają o 1 więcej Mocy [Vibration] i Licznika [Vibration] (maks. 3)

86. [AI · name] 관찰
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955301].name
   EN: Observation
   PL: Obserwacja

87. [AI · desc] 자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, [Breath] 횟수 1 추가로 얻음\n\n<color=#ff9000><mark=#ff000040><b><u>턴 시작 시, 직전 턴에 자신에게 가장 많은 피해를 입힌 수감자에게 [ResultReduction] 3, [ObservedPerson] 5 부여\n- 대상의 [ObservedPerson]가 30이면, 대신 [ResultReduction] 5 부여</u></b></mark></color>
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955302].desc ; dataList[id=955309].desc
   EN: Gain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit\n\nGain +1 [Breath] Count every time this unit takes damage from a Sinner's Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken\n\n<color=#ff9000><mark=#ff000040><b><u>Turn Start: Inflict 3 [ResultReduction] and 5 [ObservedPerson] to the Sinner who dealt the most damage to this unit in the previous turn\n- If the target has 30 [ObservedPerson], inflict 5 [ResultReduction] instead</u></b></mark></color>
   PL: zyskuje 1 Moc [Breath] za każdym razem gdy zadaje obrażenia efektami Umiejętności ataku (maks. 15 na turę)\n- jeżeli cel ma 15+ [ObservedPerson], zyskuje dodatkowo 1 Moc [Breath] przy każdym trafieniu\n\nzyskuje +1 Licznik [Breath] za każdym razem gdy otrzymuje obrażenia efektami Umiejętności ataku Grzesznika (maks. 15 na turę)\n- jeżeli cel ma 15+ [ObservedPerson], zyskuje dodatkowo +1 Licznik [Breath] przy każdym otrzymanym trafieniu\n\n<color=#ff9000><mark=#ff000040><b><u>na początku tury nakłada 3 [ResultReduction] i 5 [ObservedPerson] na Grzesznika, który w poprzedniej turze zadał tej jednostce najwięcej obrażeń\n- jeżeli cel ma 30 [ObservedPerson], zamiast tego nakłada 5 [ResultReduction]</u></b></mark></color>

88. [AI · name] 적응
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955302].name ; dataList[id=955309].name
   EN: Adaptation
   PL: Adaptacja

89. [AI · desc] 턴 시작 시, <color=#ff9000><mark=#ff000040><b><u>잃은 체력의 30%만큼 보호막을 얻음 (최대 체력의 25%를 초과하여 얻을 수 없음)</u></b></mark></color>\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 1.5)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 100% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 1 얻음 (최대 5)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955303].desc ; dataList[id=955310].desc
   EN: Turn Start: <color=#ff9000><mark=#ff000040><b><u>Gain Shield equal to 30% of missing HP (Shield HP cannot exceed 25% of the max HP)</u></b></mark></color>\n- If this unit has [Combustion], lose ([Combustion] Count x 1.5)% Shield HP\n- Shield takes +100% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 1 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 5)
   PL: na początku tury <color=#ff9000><mark=#ff000040><b><u>zyskuje Tarczę równą 30% brakującego HP (HP Tarczy nie może przekroczyć 25% Maks. HP)</u></b></mark></color>\n- jeżeli ta jednostka ma [Combustion], traci (Licznik [Combustion] x 1.5)% HP Tarczy\n- Tarcza otrzymuje +100% obrażeń z efektów [Burst]\n\nna koniec tury, jeżeli Tarcza zyskana dzięki temu efektowi została zniszczona, przez resztę tej walki na początku tury zyskuje 1 [DefenseDown] za każde zniszczenie Tarczy (maks. 5)

90. [AI · name] 방어기제
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955303].name ; dataList[id=955310].name
   EN: Defense Mechanism
   PL: Mechanizm Obrony

91. [AI · desc] 턴 종료 시, <color=#ff9000><mark=#ff000040><b><u>수감자의 정신력을 10만큼 빼앗음</u></b></mark></color> (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음\n(호엔하임이 패닉 상태에서는 발동하지 않음)\n\n<color=#ff9000><mark=#ff000040><b><u>자신의 정신력이 15 미만으로 내려가지 않음</u></b></mark></color>
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955304].desc
   EN: Turn End: <color=#ff9000><mark=#ff000040><b><u>Siphon 10 SP from Sinners</u></b></mark></color> (max 3 Sinners in descending order of SP; does not apply cumulatively on the same target)\n(Does not activate if Hohenheim is Panicked)\n\n<color=#ff9000><mark=#ff000040><b><u>This unit's SP does not drop below 15</u></b></mark></color>
   PL: na koniec tury <color=#ff9000><mark=#ff000040><b><u>wyssie 10 Poczytalności Grzesznikom</u></b></mark></color> (maks. 3 Grzeszników w kolejności od najwyższej Poczytalności; nie kumuluje się na tym samym celu)\n(nie aktywuje się gdy Hohenheim jest w Panice)\n\n<color=#ff9000><mark=#ff000040><b><u>Poczytalność tej jednostki nie spada poniżej 15</u></b></mark></color>

92. [AI · name] 확증편향
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955304].name
   EN: Confirmation Bias
   PL: Efekt Potwierdzenia

93. [AI · desc] 세 번째 턴이 되면 패턴이 변경되어 강력한 스킬을 사용할 준비를 시작함.\n이후에는 턴 종료 시 [Breath] 횟수가 30 이상이 되었을 때, 위 효과가 발동\n\n강력한 스킬 준비 단계 동안 체력 피해를 입지 않았으면, 해당 스킬의 파괴력이 크게 증가함 (보호막 피해는 적용되지 않음)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955305].desc
   EN: On Turn 3: Gains a new pattern and prepares to use a powerful Skill.\nAfter Turn 3 is over: The above effect activates when this unit has 30+ [Breath] Count at Turn End\n\nIf this unit did not take any HP damage during the preparation period before using the powerful Skill, greatly enhance the Skill (does not count damages taken by Shield HP)
   PL: w 3. turze zyskuje nowy wzorzec i przygotowuje się do użycia potężnej Umiejętności.\npóźniej, na koniec tury, ten efekt aktywuje się gdy Licznik [Breath] tej jednostki wynosi 30 lub więcej\n\njeżeli w okresie przygotowań przed użyciem potężnej Umiejętności ta jednostka nie otrzymała obrażeń HP, Umiejętność zostaje znacznie wzmocniona (obrażenia przyjęte przez HP Tarczy nie liczą się)

94. [AI · name] 가설 정립
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955305].name
   EN: Establish Hypothesis
   PL: Stawianie Hipotezy

95. [AI · desc] 선택지에 의하여 약화된 경우, 「적응」 패시브가 다음 효과로 변경 적용됨\n\n자신의 공격 스킬 효과로 피해를 입힐 때마다 [Breath] 위력 1 얻음 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 위력 1 추가로 얻음\n\n수감자의 공격 스킬 효과로 피해를 받을 때마다 [Breath] 횟수 1 증가 (턴 당 최대 15)\n- 대상의 [ObservedPerson]가 15 이상이면, 대상의 [ObservedPerson] 3을 감소시키는 대신 [Breath] 횟수 1 추가로 얻음\n\n크리티컬 피해량이 증가하거나 감소하지 않음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955306].desc ; dataList[id=955311].desc
   EN: When weakened due to a Choice Event, this Passive replaces 「Adaptation」\n\nGain 1 [Breath] Potency every time this unit inflicts damage with Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain 1 additional [Breath] Potency with every hit; however, reduce the target's [ObservedPerson] by 3\n\nGain +1 [Breath] Count every time this unit takes damage from a Sinner's Attack Skill effects (15 per turn)\n- If the target has 15+ [ObservedPerson], gain +1 additional [Breath] Count with every hit taken; however, reduce the target's [ObservedPerson] by 3\n\nCritical damage does not increase or decrease
   PL: gdy jednostka zostanie osłabiona przez Wybór, ta pasywka zastępuje 「Adaptacja」 następującymi efektami\n\nzyskuje 1 Moc [Breath] za każdym razem gdy zadaje obrażenia efektami Umiejętności ataku (maks. 15 na turę)\n- jeżeli cel ma 15+ [ObservedPerson], zyskuje dodatkowo 1 Moc [Breath] przy każdym trafieniu, ale zmniejsza [ObservedPerson] celu o 3\n\nzyskuje +1 Licznik [Breath] za każdym razem gdy otrzymuje obrażenia efektami Umiejętności ataku Grzesznika (maks. 15 na turę)\n- jeżeli cel ma 15+ [ObservedPerson], zyskuje dodatkowo +1 Licznik [Breath] przy każdym otrzymanym trafieniu, ale zmniejsza [ObservedPerson] celu o 3\n\nobrażenia krytyczne nie zwiększają się i nie zmniejszają

96. [AI · name] 부적응
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955306].name ; dataList[id=955311].name
   EN: Maladaptation
   PL: Maladaptacja

97. [AI · desc] 선택지에 의하여 약화된 경우, 「방어기제」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, 잃은 체력의 15%만큼 보호막을 얻음 (최대 체력의 5%를 초과하여 얻을 수 없음)\n- [Combustion] 상태일 경우, ([Combustion] 횟수 x 2)%만큼 보호막 수치가 대폭 감소\n- 보호막이 [Burst] 효과 피해를 150% 추가로 받음\n\n턴 종료 시 이 효과로 얻은 보호막이 파괴되었다면, 파괴된 횟수에 비례하여 이번 전투 동안 턴 시작 시 [DefenseDown] 2 얻음 (최대 10)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955307].desc
   EN: When weakened due to a Choice Event, this Passive replaces 「Defense Mechanism」\n\nTurn Start: Gain Shield equal to 15% of missing HP (Shield HP cannot exceed 5% of the max HP)\n- If this unit has [Combustion], lose ([Combustion] Count x 2)% Shield HP\n- Shield takes +150% damage from [Burst] effects\n\nTurn End: If the Shield gained due to this effect is destroyed, for the rest of this Encounter, gain 2 [DefenseDown] at Turn Start for every instance the Shield has been destroyed (max 10)
   PL: gdy jednostka zostanie osłabiona przez Wybór, ta pasywka zastępuje 「Mechanizm Obrony」 następującymi efektami\n\nna początku tury zyskuje Tarczę równą 15% brakującego HP (HP Tarczy nie może przekroczyć 5% Maks. HP)\n- jeżeli ta jednostka ma [Combustion], traci (Licznik [Combustion] x 2)% HP Tarczy\n- Tarcza otrzymuje +150% obrażeń z efektów [Burst]\n\nna koniec tury, jeżeli Tarcza zyskana dzięki temu efektowi została zniszczona, przez resztę tej walki na początku tury zyskuje 2 [DefenseDown] za każde zniszczenie Tarczy (maks. 10)

98. [AI · name] 엉성한 방어기제
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955307].name
   EN: Inadequate Defense Mechanism
   PL: Nieadekwatny Mechanizm Obrony

99. [AI · desc] 선택지에 의하여 약화된 경우, 「확증편향」 패시브가 다음 효과로 변경 적용됨\n\n턴 시작 시, <color=#ff9000><mark=#ff000040><b><u>[Vulnerable] 3 얻고</u></b></mark></color> 자신의 정신력이 15만큼 감소\n턴 종료 시, 자신보다 정신력이 높은 대상의 정신력을 5만큼 빼앗음 (최대 3명, 정신력이 높은 순으로 적용, 동일한 대상에게 중첩 적용되지 않음)\n(호엔하임이 패닉 상태에서는 발동하지 않음)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955308].desc
   EN: When weakened due to a Choice Event, this Passive replaces 「Confirmation Bias」\n\nTurn Start: <color=#ff9000><mark=#ff000040><b><u>Gain 3 [Vulnerable]</u></b></mark></color> and lose 15 SP\nTurn End: Siphon 5 SP from targets with higher SP than this unit (max 3 targets; in descending order of SP; cannot stack on the same target)\n(Does not activate if Hohenheim is Panicked)
   PL: gdy jednostka jest osłabiona przez Wybór, ta pasywka zastępuje 「Efekt Potwierdzenia」 następującymi efektami\n\nna początku tury <color=#ff9000><mark=#ff000040><b><u>zyskuje 3 [Vulnerable]</u></b></mark></color> i traci 15 Poczytalności\nna koniec tury wyssie 5 Poczytalności celom z wyższą Poczytalnością niż ta jednostka (maks. 3 cele; w kolejności od najwyższej Poczytalności; nie kumuluje się na tym samym celu)\n(nie aktywuje się gdy Hohenheim jest w Panice)

100. [AI · name] 자기 의심
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955308].name
   EN: Self-doubt
   PL: Samowątpienie

101. [AI · desc] [PanicChangeLock] 효과가 적용되며, 턴 종료 시 패닉 상태면 정신력이 45로 변경됨
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955312].desc
   EN: Apply the [PanicChangeLock] effect\nTurn End: If this unit is in Panic, raise SP to 45
   PL: nakłada efekt [PanicChangeLock]\nna koniec tury, jeżeli ta jednostka jest w Panice, Poczytalność rośnie do 45

102. [AI · desc] [Combustion], [Vibration], [Burst], [Sinking]으로 받는 체력, 정신력 피해량 -30%\n[Laceration]로 받는 피해량 -50%\n\n턴 시작 시, 흐트러짐 상태면 흐트러짐 해제. 이후 [CrimsonTakeDamageUp] 2 얻고 다음 턴까지 ‘설치 미술 제 3호 ‘간이늑골’’ 사용 불가능 (전투당 1회)\n\n턴 종료 시 자신의 [Combustion] 4당, 다음 턴에 [DefenseDown] 1 얻음 (최대 15)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955401].desc
   EN: Take -30% HP, SP damage from [Combustion], [Vibration], [Burst], and [Sinking]\nTake -50% damage from [Laceration]\n\nTurn Start: If this unit is Staggered, recover from Stagger. Afterward, gain 2 [CrimsonTakeDamageUp] and becomes unable to use "Installation Art no. 3: Improvised Ribcage" until next turn (once per Encounter)\n\nTurn End: Gain 1 [DefenseDown] next turn for every 4 [Combustion] on self (max 15)
   PL: otrzymuje -30% obrażeń HP i Poczytalności od [Combustion], [Vibration], [Burst] i [Sinking]\notrzymuje -50% obrażeń od [Laceration]\n\nna początku tury, jeżeli jest Oszołamiona, dochodzi do siebie z Oszołamienia. następnie zyskuje 2 [CrimsonTakeDamageUp] i do następnej tury nie może użyć „Installation Art no. 3: Improvised Ribcage" (1 raz na walkę)\n\nna koniec tury za każde 4 [Combustion] na sobie zyskuje 1 [DefenseDown] w następnej turze (maks. 15)

103. [AI · name] 제 모든 신체 요소는 이미 티비아에
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955401].name
   EN: All of My Corpus has been Given to Tibia
   PL: All of My Corpus has been Given to Tibia

104. [AI · desc] 턴 시작 시 [TagGameBuff]가 없으면, 자신을 제외한 레벨이 가장 낮은 아군 1/2/3명이 3턴 동안 [TagGameBuff]가 됨 (이 효과 발동 횟수에 따라 인원 수가 증가함)\n\n<color=#ff9000><mark=#ff000040><b><u>[TagGameBuff]가 살아있는 상태에서 [TagGameBuff]가 끝났으면</u></b></mark></color>, 아래 효과 발동\n- 모든 수감자가 각자 최대 체력의 40%만큼 고정 체력 피해를 입음\n- 침식/패닉이 가능한 무작위 수감자 1명의 정신력이 -45로 강제 변경됨\n\n[TagGameBuff]가 수감자에 의해 사망했으면, 처치한 수감자는 이번 전투 동안 [ResultEnhancement] 1 얻음 (이 효과는 누적됨)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955601].desc
   EN: Turn Start: If there are no [TagGameBuff]s, this unit's 1/2/3 other allies that have the lowest Level become [TagGameBuff] for 3 turns (number of units receiving this effect increases every time this effect activates)\n\n<color=#ff9000><mark=#ff000040><b><u>If [TagGameBuff] effect expires while the unit that had the [TagGameBuff] effect is alive</u></b></mark></color>, gain the following effects:\n- All Sinners take fixed damage equal to 40% HP each\n- Reduce SP to -45 for a random Sinner who can enter E.G.O Corrosion[TabExplain] or Panic\n\nIf a Sinner kills a [TagGameBuff], the said Sinner gains 1 [ResultEnhancement] for the rest of this Encounter (this effect can be gained cumulatively)
   PL: na początku tury, jeżeli nie ma żadnego [TagGameBuff], 1/2/3 sojuszników tej jednostki (poza nią samą) o najniższym poziomie staje się [TagGameBuff] na 3 tury (liczba objętych jednostek rośnie z każdą aktywacją tego efektu)\n\njeżeli <color=#ff9000><mark=#ff000040><b><u>efekt [TagGameBuff] wygaśnie, a jednostka z tym efektem żyje</u></b></mark></color>, aktywują się następujące efekty:\n- wszyscy Grzesznicy otrzymują stałe obrażenia równe 40% własnego HP\n- Poczytalność losowego Grzesznika zdolnego do Erozji E.G.O[TabExplain] lub Paniki zostaje wymuszona na -45\n\njeżeli Grzesznik zabije [TagGameBuff], ten Grzesznik zyskuje 1 [ResultEnhancement] na resztę tej walki (efekt kumuluje się)

105. [AI · name] 술래잡기 시작이야
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955601].name
   EN: Let's Play Tag! Here I Go!
   PL: Let's Play Tag! Here I Go!

106. [AI · desc] 턴 종료 시 살아있는 아군이 자신만 있거나 본체 체력이 50%이하면, 다음 턴에 ‘영원히 같이 놀자~!’를 사용함 (전투당 1회)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955602].desc
   EN: Turn End: If this unit is the only surviving ally, or if the Core is at 50%- HP, use "Let's Play Together Forever~!" next turn (once per Encounter)
   PL: na koniec tury, jeżeli ta jednostka jest jedynym żyjącym sojusznikiem albo HP Core wynosi 50% lub mniej, używa w następnej turze „Let's Play Together Forever~!" (1 raz na walkę)

107. [AI · name] 놀아줄래? 놀아줄래? 놀아줄래?
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955602].name
   EN: Will You Play? Will You Play? Will You Play?
   PL: Will You Play? Will You Play? Will You Play?

108. [AI · desc] 턴 시작 시 인형 부위가 <color=#ff9000><mark=#ff000040><b><u>자신을 제외한 아군 수만큼 [Protection]를 얻음</u></b></mark></color>\n\n인형 부위가 파괴되면 놀아줄래와 남은 아군이 사망함
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955603].desc
   EN: Turn Start: The "Stuffed Toy" Part <color=#ff9000><mark=#ff000040><b><u>gains [Protection] equal to the number of allies excluding this unit</u></b></mark></color>\n\nWhen the "Stuffed Toy" Part is destroyed, Will You Play? and its remaining allies are killed
   PL: na początku tury część „Stuffed Toy" <color=#ff9000><mark=#ff000040><b><u>zyskuje [Protection] równą liczbie sojuszników poza tą jednostką</u></b></mark></color>\n\ngdy część „Stuffed Toy" zostanie zniszczona, Will You Play? i pozostali sojusznicy giną

109. [AI · name] 끝나버린 놀이
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955603].name
   EN: No More Playtime
   PL: No More Playtime

110. [AI · desc] <color=#ff9000><mark=#ff000040><b><u>몸통 부위가 받는 체력 피해는 0으로 고정됨</u></b></mark></color>
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955604].desc
   EN: <color=#ff9000><mark=#ff000040><b><u>HP damage taken by the Core is fixed at 0</u></b></mark></color>
   PL: <color=#ff9000><mark=#ff000040><b><u>obrażenia HP otrzymywane przez Core są stałe i wynoszą 0</u></b></mark></color>

111. [AI · name] 애착 인형
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955604].name
   EN: Attachment Plushie
   PL: Attachment Plushie

112. [AI · desc] 스테이지 등장 시 [MiddleFingerLeashBuff] 얻음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955701].desc
   EN: Upon entering the Encounter, gain [MiddleFingerLeashBuff]
   PL: po pojawieniu się w walce zyskuje [MiddleFingerLeashBuff]

113. [AI · name] 억제된 힘
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=955701].name
   EN: Suppressed Might
   PL: Stłumiona Siła

114. [AI · desc] 스테이지 시작 시, 최대 체력의 1.3%만큼 보호막을 얻음\n체력이 90% 미만으로 내려가지 않음\n\n세 번째 턴 종료 전에 보호막이 파괴되면,\n해당 턴이 즉시 종료되고, 다음 턴에 <color=#ff6000><mark=#ff000040><b><u>특수 패턴</u></b></mark></color> 발동\n\n스킬 ‘태동 시작’ 공격 종료 시, 스테이지 전투가 종료됨
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956301].desc
   EN: Encounter Start: Gain 1.3% HP as Shield\nHP does not fall below 90%\n\nIf this unit's Shield is broken before the end of Turn 3,\nEnd the turn immediately and activate <color=#ff6000><mark=#ff000040><b><u>a unique pattern</u></b></mark></color> next turn\n\nAt Attack End of "The Quickening" Skill: End the Encounter
   PL: na początku walki zyskuje Tarczę równą 1.3% HP\nHP nie spada poniżej 90%\n\njeżeli Tarcza tej jednostki pęknie przed końcem 3. tury,\ntura natychmiast się kończy, a w następnej turze aktywuje się <color=#ff6000><mark=#ff000040><b><u>unikatowy wzorzec</u></b></mark></color>\n\npo zakończeniu ataku Umiejętności „The Quickening": kończy walkę

115. [AI · name] 태동
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956301].name
   EN: Quickening of the Unborn
   PL: Quickening of the Unborn

116. [AI · desc] 속도가 1로 고정되고 체력이 1 미만으로 감소하지 않음\n등장 이후 첫 번째 턴 시작 시, 보호막 333 얻음\n\n스킬 ‘우화’ 공격 종료 시, 스테이지 전투가 종료됨\n- 보호막이 파괴되었으면, 대신 다음 턴이 시작되어 <color=#ff6000><mark=#ff000040><b><u>특수한 선택지</u></b></mark></color>가 등장하고 이후 스테이지 종료
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956401].desc ; dataList[id=956501].desc ; dataList[id=956601].desc
   EN: Fix this unit's Speed to 1; this unit's HP does not drop below 1\nFirst Turn Start after entering the Encounter: Gain 333 Shield\n\nAt Attack End of the Skill "Eclosion", end Encounter\n- If the Shield is broken, proceed to the next turn instead and <color=#ff6000><mark=#ff000040><b><u>face a unique Choice Event</u></b></mark></color> before the Encounter ends
   PL: Szybkość tej jednostki jest stała (1); HP tej jednostki nie spada poniżej 1\npierwszy początek tury po pojawieniu się w walce: zyskuje 333 Tarczy\n\npo zakończeniu ataku Umiejętności „Eclosion" kończy walkę\n- jeżeli Tarcza została zniszczona, zamiast tego rozpoczyna się następna tura, pojawia się <color=#ff6000><mark=#ff000040><b><u>unikatowy Wybór</u></b></mark></color>, a następnie walka się kończy

117. [AI · name] 우화 - 전생
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956401].name
   EN: Eclosion - Life That Was
   PL: Eclosion - Life That Was

118. [AI · desc] [HeatedWingScales]의 효과가 4배로 적용\n\nE.G.O 스킬로 받는 피해량 +100%
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956402].desc
   EN: Quadruple the effects of [HeatedWingScales]\n\nTake +100% damage from E.G.O Skills
   PL: efekty [HeatedWingScales] działają z czterokrotną siłą\n\notrzymuje +100% obrażeń z Umiejętności E.G.O

119. [AI · name] 단조의 세월
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956402].name
   EN: Time of Forging
   PL: Time of Forging

120. [AI · name] 우화 - 금생
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956501].name
   EN: Eclosion - Life That Is
   PL: Eclosion - Life That Is

121. [AI · desc] [TransparentWingScales]의 효과가 4배로 적용\n\nE.G.O 스킬로 받는 피해량 +100%
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956502].desc
   EN: Quadruple the effects of [TransparentWingScales]\n\nTake +100% damage from E.G.O Skills
   PL: efekty [TransparentWingScales] działają z czterokrotną siłą\n\notrzymuje +100% obrażeń z Umiejętności E.G.O

122. [AI · name] 찰나의 일순
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956502].name
   EN: Kṣaṇa of Circumvolution
   PL: Kṣaṇa of Circumvolution

123. [AI · name] 우화 - 내생
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956601].name
   EN: Eclosion - Life That Will Be
   PL: Eclosion - Life That Will Be

124. [AI · desc] [RustedWingScales]의 효과가 4배로 적용\n\nE.G.O 스킬로 받는 피해량 +100%
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956602].desc
   EN: Quadruple the effects of [RustedWingScales]\n\nTake +100% damage from E.G.O Skills
   PL: efekty [RustedWingScales] działają z czterokrotną siłą\n\notrzymuje +100% obrażeń z Umiejętności E.G.O

125. [AI · name] 억겁의 산화
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956602].name
   EN: Erosion of Kalpas
   PL: Erosion of Kalpas

126. [AI · desc] [StackPastActivate]면, 다음 효과가 적용됨\n- 수감자에게 피격받을 때마다 대상 수감자에게 [Combustion] 1 부여, [Combustion] 횟수 1 증가\n- 스킬 ‘겁화’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackPastActivate]/2)만큼 정신력 피해 입힘 (소수점 버림)’ 효과 추가\n- 턴 시작 시 [Combustion] 위력과 횟수 합이 10 이상인 모든 수감자에게 [TakeHpHealReduce] 5, [CrimsonTakeDamageUp] 3 부여
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567010].desc
   EN: When [StackPastActivate], gain the following effects:\n- When hit by Sinners, inflict 1 [Combustion] and +1 [Combustion] Count on the\nattacking Sinner\n- Skill "Kalpāgni" gains Final Power +2 and its final Coin gains "On Hit,\ninflict ([StackPastActivate] Stack / 2) SP damage (rounded down)" effect\n- Turn Start: Inflict 5 [TakeHpHealReduce] and 3 [CrimsonTakeDamageUp] on all Sinners who have 10+ ([Combustion] Potency + [Combustion] Count)
   PL: gdy aktywny jest [StackPastActivate], zyskuje następujące efekty:\n- za każdym razem gdy otrzymuje trafienie od Grzesznika, nakłada na atakującego Grzesznika 1 [Combustion] i zwiększa Licznik [Combustion] o 1\n- Umiejętność „Kalpāgni" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu zadaje (Stos [StackPastActivate]/2) obrażeń Poczytalności (zaokrąglone w dół)"\n- na początku tury nakłada 5 [TakeHpHealReduce] i 3 [CrimsonTakeDamageUp] na wszystkich Grzeszników z sumą (Moc [Combustion] + Licznik [Combustion]) 10 lub wyższą

127. [AI · name] 과거 [過去]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567010].name ; dataList[id=9567011].name ; dataList[id=9567012].name ; dataList[id=9567013].name
   EN: Past [過去]
   PL: Past [過去]

128. [AI · desc] [StackPastActivate]면, 다음 효과가 적용됨\n<mark=#000000AA>- <color=#ff9000><s></color>수감자에게 피격받을 때마다 대상 수감자에게 [Combustion] 1 부여, [Combustion] 횟수 1 증가<color=#ff0000></s></color></mark>\n- 스킬 ‘겁화’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackPastActivate]/2)만큼 정신력 피해 입힘 (소수점 버림)’ 효과 추가\n- 턴 시작 시 [Combustion] 위력과 횟수 합이 10 이상인 모든 수감자에게 [TakeHpHealReduce] 5, [CrimsonTakeDamageUp] 3 부여
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567011].desc
   EN: When [StackPastActivate], gain the following effects:\n<mark=#000000AA>- <color=#ff9000><s></color>When hit by Sinners, inflict 1 [Combustion] and +1 [Combustion] Count on the\nattacking Sinner<color=#ff0000></s></color></mark>\n- Skill "Kalpāgni" gains Final Power +2 and its final Coin gains "On Hit,\ninflict ([StackPastActivate] Stack / 2) SP damage (rounded down)" effect\n- Turn Start: Inflict 5 [TakeHpHealReduce] and 3 [CrimsonTakeDamageUp] on all Sinners who have 10+ ([Combustion] Potency + [Combustion] Count)
   PL: gdy aktywny jest [StackPastActivate], zyskuje następujące efekty:\n<mark=#000000AA>- <color=#ff9000><s></color>za każdym razem gdy otrzymuje trafienie od Grzesznika, nakłada na atakującego\nGrzesznika 1 [Combustion] i zwiększa Licznik [Combustion] o 1<color=#ff0000></s></color></mark>\n- Umiejętność „Kalpāgni" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu zadaje (Stos [StackPastActivate]/2) obrażeń Poczytalności (zaokrąglone w dół)"\n- na początku tury nakłada 5 [TakeHpHealReduce] i 3 [CrimsonTakeDamageUp] na wszystkich Grzeszników z sumą (Moc [Combustion] + Licznik [Combustion]) 10 lub wyższą

129. [AI · desc] [StackPastActivate]면, 다음 효과가 적용됨\n- 수감자에게 피격받을 때마다 대상 수감자에게 [Combustion] 1 부여, [Combustion] 횟수 1 증가\n<mark=#000000AA>- <color=#ff9000><s></color>스킬 ‘겁화’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackPastActivate]/2)만큼 정신력 피해 입힘 (소수점 버림)’ 효과 추가<color=#ff0000></s></color></mark>\n- 턴 시작 시 [Combustion] 위력과 횟수 합이 10 이상인 모든 수감자에게 [TakeHpHealReduce] 5, [CrimsonTakeDamageUp] 3 부여
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567012].desc
   EN: When [StackPastActivate], gain the following effects:\n- When hit by Sinners, inflict 1 [Combustion] and +1 [Combustion] Count on the\nattacking Sinner\n<mark=#000000AA>- <color=#ff9000><s></color>Skill "Kalpāgni" gains Final Power +2 and its final Coin gains "On Hit,\ninflict ([StackPastActivate] Stack / 2) SP damage (rounded down)" effect<color=#ff0000></s></color></mark>\n- Turn Start: Inflict 5 [TakeHpHealReduce] and 3 [CrimsonTakeDamageUp] on all Sinners who have 10+ ([Combustion] Potency + [Combustion] Count)
   PL: gdy aktywny jest [StackPastActivate], zyskuje następujące efekty:\n- za każdym razem gdy otrzymuje trafienie od Grzesznika, nakłada na atakującego Grzesznika 1 [Combustion] i zwiększa Licznik [Combustion] o 1\n<mark=#000000AA>- <color=#ff9000><s></color>Umiejętność „Kalpāgni" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu zadaje (Stos\n[StackPastActivate]/2) obrażeń Poczytalności (zaokrąglone w dół)"<color=#ff0000></s></color></mark>\n- na początku tury nakłada 5 [TakeHpHealReduce] i 3 [CrimsonTakeDamageUp] na wszystkich Grzeszników z sumą (Moc [Combustion] + Licznik [Combustion]) 10 lub wyższą

130. [AI · desc] [StackPastActivate]면, 다음 효과가 적용됨\n- 수감자에게 피격받을 때마다 대상 수감자에게 [Combustion] 1 부여, [Combustion] 횟수 1 증가\n- 스킬 ‘겁화’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackPastActivate]/2)만큼 정신력 피해 입힘 (소수점 버림)’ 효과 추가\n<mark=#000000AA>- <color=#ff9000><s></color>턴 시작 시 [Combustion] 위력과 횟수 합이 10 이상인 모든 수감자에게 [TakeHpHealReduce] 5, [CrimsonTakeDamageUp] 3 부여<color=#ff0000></s></color></mark>
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567013].desc
   EN: When [StackPastActivate], gain the following effects:\n- When hit by Sinners, inflict 1 [Combustion] and +1 [Combustion] Count on the\nattacking Sinner\n- Skill "Kalpāgni" gains Final Power +2 and its final Coin gains "On Hit,\ninflict ([StackPastActivate] Stack / 2) SP damage (rounded down)" effect\n<mark=#000000AA>- <color=#ff9000><s></color>Turn Start: Inflict 5 [TakeHpHealReduce] and 3 [CrimsonTakeDamageUp] on all Sinners who have 10+ ([Combustion] Potency + [Combustion] Count)<color=#ff0000></s></color></mark>
   PL: gdy aktywny jest [StackPastActivate], zyskuje następujące efekty:\n- za każdym razem gdy otrzymuje trafienie od Grzesznika, nakłada na atakującego Grzesznika 1 [Combustion] i zwiększa Licznik [Combustion] o 1\n- Umiejętność „Kalpāgni" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu zadaje (Stos [StackPastActivate]/2) obrażeń Poczytalności (zaokrąglone w dół)"\n<mark=#000000AA>- <color=#ff9000><s></color>na początku tury nakłada 5 [TakeHpHealReduce] i 3 [CrimsonTakeDamageUp] na wszystkich Grzeszników z sumą (Moc [Combustion] + Licznik\n[Combustion]) 10 lub wyższą<color=#ff0000></s></color></mark>

131. [AI · desc] [StackPresentActivate]면, 다음 효과가 적용됨\n- 크리티컬 발동 시 [Breath] 횟수가 감소하지 않으며, 턴 시작 시 (2 + 수감자 수)만큼 [Breath] 얻고 [Breath] 횟수 증가\n- 스킬 ‘파사’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackPresentActivate]/2)만큼 흐트러짐 피해 (소수점 버림)’ 효과 추가\n- 적중 시 크리티컬 피해량 +(자신의 [Breath] 위력과 횟수 합 x 2)% (최대 120%, 합 패배 시 수치가 1/3으로 감소)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567020].desc
   EN: When [StackPresentActivate], gain the following effects:\n- Does not lose [Breath] Count On Crit; Turn Start: gain (2 + # of Sinners) [Breath] and [Breath] Count\n- Skill "Smite the Wicked" gains Final Power +2 and its final Coin gains "On Hit, raise Stagger Threshold by ([StackPresentActivate] Stack / 2) (rounded down)" effect\n- On Hit, deal +(([Breath] Potency on self + [Breath] Count on self) x 2)% damage on Critical Hit (max 120%; on Clash Lose, apply only one-third of the effect's full value)
   PL: gdy aktywny jest [StackPresentActivate], zyskuje następujące efekty:\n- przy trafieniu krytycznym nie traci Liczników [Breath]; na początku tury zyskuje (2 + liczba Grzeszników) [Breath] i zwiększa Licznik [Breath]\n- Umiejętność „Smite the Wicked" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu podnosi Próg Oszołomienia o (Stos [StackPresentActivate]/2) (zaokrąglone w dół)"\n- przy trafieniu krytycznym zadaje +((Moc [Breath] na sobie + Licznik [Breath] na sobie) x 2)% obrażeń (maks. 120%; w razie przegranej Starcia stosowana jest tylko 1/3 pełnej wartości efektu)

132. [AI · name] 현재 [現在]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567020].name ; dataList[id=9567021].name ; dataList[id=9567022].name ; dataList[id=9567023].name
   EN: Present [現在]
   PL: Present [現在]

133. [AI · desc] [StackPresentActivate]면, 다음 효과가 적용됨\n<mark=#000000AA>- <color=#e5e5e5><s></color>크리티컬 발동 시 [Breath] 횟수가 감소하지 않으며, 턴 시작 시 (2 + 수감자 수)만큼 [Breath] 얻고 [Breath] 횟수 증가<color=#ff0000></s></color></mark>\n- 스킬 ‘파사’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackPresentActivate]/2)만큼 흐트러짐 피해 (소수점 버림)’ 효과 추가\n- 적중 시 크리티컬 피해량 +(자신의 [Breath] 위력과 횟수 합 x 2)% (최대 120%, 합 패배 시 수치가 1/3으로 감소)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567021].desc
   EN: When [StackPresentActivate], gain the following effects:\n<mark=#000000AA>- <color=#e5e5e5><s></color>Does not lose [Breath] Count On Crit; Turn Start: gain (2 + # of Sinners) [Breath] and [Breath] Count<color=#ff0000></s></color></mark>\n- Skill "Smite the Wicked" gains Final Power +2 and its final Coin gains "On Hit, raise Stagger Threshold by ([StackPresentActivate] Stack / 2) (rounded down)" effect\n- On Hit, deal +(([Breath] Potency on self + [Breath] Count on self) x 2)% damage on Critical Hit (max 120%; on Clash Lose, apply only one-third of the effect's full value)
   PL: gdy aktywny jest [StackPresentActivate], zyskuje następujące efekty:\n<mark=#000000AA>- <color=#e5e5e5><s></color>przy trafieniu krytycznym nie traci Liczników [Breath]; na początku tury zyskuje (2 + liczba Grzeszników) [Breath] i zwiększa Licznik [Breath]<color=#ff0000></s></color></mark>\n- Umiejętność „Smite the Wicked" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu podnosi Próg Oszołomienia o (Stos [StackPresentActivate]/2) (zaokrąglone w dół)"\n- przy trafieniu krytycznym zadaje +((Moc [Breath] na sobie + Licznik [Breath] na sobie) x 2)% obrażeń (maks. 120%; w razie przegranej Starcia stosowana jest tylko 1/3 pełnej wartości efektu)

134. [AI · desc] [StackPresentActivate]면, 다음 효과가 적용됨\n- 크리티컬 발동 시 [Breath] 횟수가 감소하지 않으며, 턴 시작 시 (2 + 수감자 수)만큼 [Breath] 얻고 [Breath] 횟수 증가\n<mark=#000000AA>- <color=#e5e5e5><s></color>스킬 ‘파사’의 최종 위력 +2, 마지막 코인에 ‘적중 시 [StackPresentActivate]/2)만큼 흐트러짐 피해 (소수점 버림)’ 효과 추가<color=#ff0000></s></color></mark>\n- 적중 시 크리티컬 피해량 +(자신의 [Breath] 위력과 횟수 합 x 2)% (최대 120%, 합 패배 시 수치가 1/3으로 감소)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567022].desc
   EN: When [StackPresentActivate], gain the following effects:\n- Does not lose [Breath] Count On Crit; Turn Start: gain (2 + # of Sinners) [Breath] and [Breath] Count\n<mark=#000000AA>- <color=#e5e5e5><s></color>Skill "Smite the Wicked" gains Final Power +2 and its final Coin gains "On Hit, raise Stagger Threshold by ([StackPresentActivate] Stack / 2) (rounded down)" effect<color=#ff0000></s></color></mark>\n- On Hit, deal +(([Breath] Potency on self + [Breath] Count on self) x 2)% damage on Critical Hit (max 120%; on Clash Lose, apply only one-third of the effect's full value)
   PL: gdy aktywny jest [StackPresentActivate], zyskuje następujące efekty:\n- przy trafieniu krytycznym nie traci Liczników [Breath]; na początku tury zyskuje (2 + liczba Grzeszników) [Breath] i zwiększa Licznik [Breath]\n<mark=#000000AA>- <color=#e5e5e5><s></color>Umiejętność „Smite the Wicked" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu podnosi Próg Oszołomienia o (Stos [StackPresentActivate]/2) (zaokrąglone w dół)"<color=#ff0000></s></color></mark>\n- przy trafieniu krytycznym zadaje +((Moc [Breath] na sobie + Licznik [Breath] na sobie) x 2)% obrażeń (maks. 120%; w razie przegranej Starcia stosowana jest tylko 1/3 pełnej wartości efektu)

135. [AI · desc] [StackPresentActivate]면, 다음 효과가 적용됨\n- 크리티컬 발동 시 [Breath] 횟수가 감소하지 않으며, 턴 시작 시 (2 + 수감자 수)만큼 [Breath] 얻고 [Breath] 횟수 증가\n- 스킬 ‘파사’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackPresentActivate]/2)만큼 흐트러짐 피해 (소수점 버림)’ 효과 추가\n<mark=#000000AA>- <color=#e5e5e5><s></color>적중 시 크리티컬 피해량 +(자신의 [Breath] 위력과 횟수 합 x 2)% (최대 120%, 합 패배 시 수치가 1/3으로 감소)<color=#ff0000></s></color></mark>
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567023].desc
   EN: When [StackPresentActivate], gain the following effects:\n- Does not lose [Breath] Count On Crit; Turn Start: gain (2 + # of Sinners) [Breath] and [Breath] Count\n- Skill "Smite the Wicked" gains Final Power +2 and its final Coin gains "On Hit, raise Stagger Threshold by ([StackPresentActivate] Stack / 2) (rounded down)" effect\n<mark=#000000AA>- <color=#e5e5e5><s></color>On Hit, deal +(([Breath] Potency on self + [Breath] Count on self) x 2)% damage on Critical Hit (max 120%; on Clash Lose, apply only one-third of the effect's full value)<color=#ff0000></s></color></mark>
   PL: gdy aktywny jest [StackPresentActivate], zyskuje następujące efekty:\n- przy trafieniu krytycznym nie traci Liczników [Breath]; na początku tury zyskuje (2 + liczba Grzeszników) [Breath] i zwiększa Licznik [Breath]\n- Umiejętność „Smite the Wicked" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu podnosi Próg Oszołomienia o (Stos [StackPresentActivate]/2) (zaokrąglone w dół)"\n<mark=#000000AA>- <color=#e5e5e5><s></color>przy trafieniu krytycznym zadaje +((Moc [Breath] na sobie + Licznik [Breath] na sobie) x 2)% obrażeń (maks. 120%; w razie przegranej Starcia stosowana jest tylko 1/3 pełnej wartości efektu)<color=#ff0000></s></color></mark>

136. [AI · desc] [StackFutureActivate]면, 다음 효과가 적용됨\n- 턴 시작 시 모든 수감자의 [Laceration] 횟수가 (3 + 현재 턴 수/2)만큼 증가 (소수점 올림)\n- 스킬 ‘혈화’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackFutureActivate] x 3)만큼 자신의 체력 회복’ 효과 추가\n- 자신 또는 수감자에게 [Laceration]이 발동할 때마다 해당 [Laceration] 피해만큼 자신의 체력을 회복 (소수점 버림)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567030].desc
   EN: When [StackFutureActivate], gain the following effects:\n- Turn Start: All Sinners gain +(3 + # of current turn / 2) [Laceration] Count (rounded up)\n- Skill "Bloodflower" gains Final Power +2 and its final Coin gains "On Hit,\nheal ([StackFutureActivate] Stack x 3) HP on self" effect\n- Whenever [Laceration] activates on self or on Sinners, heal HP equal to the said [Laceration] damage (rounded down)
   PL: gdy aktywny jest [StackFutureActivate], zyskuje następujące efekty:\n- na początku tury wszyscy Grzesznicy zyskują +(3 + numer bieżącej tury/2) Licznika [Laceration] (zaokrąglone w górę)\n- Umiejętność „Bloodflower" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu przywraca sobie (Stos [StackFutureActivate] x 3) HP"\n- za każdym razem gdy [Laceration] aktywuje się na tej jednostce lub na Grzesznikach, przywraca HP równe obrażeniom tego [Laceration] (zaokrąglone w dół)

137. [AI · name] 미래 [未來]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567030].name ; dataList[id=9567031].name ; dataList[id=9567032].name ; dataList[id=9567033].name
   EN: Future [未來]
   PL: Future [未來]

138. [AI · desc] [StackFutureActivate]면, 다음 효과가 적용됨\n<mark=#000000AA>- <color=#d93737><s></color>턴 시작 시 모든 수감자의 [Laceration] 횟수가 (3 + 현재 턴 수/2)만큼 증가 (소수점 올림)<color=#ff0000></s></color></mark>\n- 스킬 ‘혈화’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackFutureActivate] x 3)만큼 자신의 체력 회복’ 효과 추가\n- 자신 또는 수감자에게 [Laceration]이 발동할 때마다 해당 [Laceration] 피해만큼 자신의 체력을 회복 (소수점 버림)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567031].desc
   EN: When [StackFutureActivate], gain the following effects:\n<mark=#000000AA>- <color=#d93737><s></color>Turn Start: All Sinners gain +(3 + # of current turn / 2) [Laceration] Count (rounded up)<color=#ff0000></s></color></mark>\n- Skill "Bloodflower" gains Final Power +2 and its final Coin gains "On Hit,\nheal ([StackFutureActivate] Stack x 3) HP on self" effect\n- Whenever [Laceration] activates on self or on Sinners, heal HP equal to the said [Laceration] damage (rounded down)
   PL: gdy aktywny jest [StackFutureActivate], zyskuje następujące efekty:\n<mark=#000000AA>- <color=#d93737><s></color>na początku tury wszyscy Grzesznicy zyskują +(3 + numer bieżącej\ntury/2) Licznika [Laceration] (zaokrąglone w górę)<color=#ff0000></s></color></mark>\n- Umiejętność „Bloodflower" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu przywraca sobie (Stos [StackFutureActivate] x 3) HP"\n- za każdym razem gdy [Laceration] aktywuje się na tej jednostce lub na Grzesznikach, przywraca HP równe obrażeniom tego [Laceration] (zaokrąglone w dół)

139. [AI · desc] [StackFutureActivate]면, 다음 효과가 적용됨\n- 턴 시작 시 모든 수감자의 [Laceration] 횟수가 (3 + 현재 턴 수/2)만큼 증가 (소수점 올림)\n<mark=#000000AA>- <color=#d93737><s></color>스킬 ‘혈화’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackFutureActivate] x 3)만큼 자신의 체력 회복’ 효과 추가<color=#ff0000></s></color></mark>\n- 자신 또는 수감자에게 [Laceration]이 발동할 때마다 해당 [Laceration] 피해만큼 자신의 체력을 회복 (소수점 버림)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567032].desc
   EN: When [StackFutureActivate], gain the following effects:\n- Turn Start: All Sinners gain +(3 + # of current turn / 2) [Laceration] Count (rounded up)\n<mark=#000000AA>- <color=#d93737><s></color>Skill "Bloodflower" gains Final Power +2 and its final Coin gains "On Hit,\nheal ([StackFutureActivate] Stack x 3) HP on self" effect<color=#ff0000></s></color></mark>\n- Whenever [Laceration] activates on self or on Sinners, heal HP equal to the said [Laceration] damage (rounded down)
   PL: gdy aktywny jest [StackFutureActivate], zyskuje następujące efekty:\n- na początku tury wszyscy Grzesznicy zyskują +(3 + numer bieżącej tury/2) Licznika [Laceration] (zaokrąglone w górę)\n<mark=#000000AA>- <color=#d93737><s></color>Umiejętność „Bloodflower" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu\nprzywraca sobie (Stos [StackFutureActivate] x 3) HP"<color=#ff0000></s></color></mark>\n- za każdym razem gdy [Laceration] aktywuje się na tej jednostce lub na Grzesznikach, przywraca HP równe obrażeniom tego [Laceration] (zaokrąglone w dół)

140. [AI · desc] [StackFutureActivate]면, 다음 효과가 적용됨\n- 턴 시작 시 모든 수감자의 [Laceration] 횟수가 (3 + 현재 턴 수/2)만큼 증가 (소수점 올림)\n- 스킬 ‘혈화’의 최종 위력 +2, 마지막 코인에 ‘적중 시 ([StackFutureActivate] x 3)만큼 자신의 체력 회복’ 효과 추가\n<mark=#000000AA>- <color=#d93737><s></color>자신 또는 수감자에게 [Laceration]이 발동할 때마다 해당 [Laceration] 피해만큼 자신의 체력을 회복 (소수점 버림)<color=#ff0000></s></color></mark>
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=9567033].desc
   EN: When [StackFutureActivate], gain the following effects:\n- Turn Start: All Sinners gain +(3 + # of current turn / 2) [Laceration] Count (rounded up)\n- Skill "Bloodflower" gains Final Power +2 and its final Coin gains "On Hit,\nheal ([StackFutureActivate] Stack x 3) HP" effect\n<mark=#000000AA>- <color=#d93737><s></color>Whenever [Laceration] activates on self or on Sinners, heal HP equal to the said [Laceration] damage (rounded down)<color=#ff0000></s></color></mark>
   PL: gdy aktywny jest [StackFutureActivate], zyskuje następujące efekty:\n- na początku tury wszyscy Grzesznicy zyskują +(3 + numer bieżącej tury/2) Licznika [Laceration] (zaokrąglone w górę)\n- Umiejętność „Bloodflower" zyskuje Moc Końcową +2, a jej ostatnia moneta zyskuje efekt „przy trafieniu przywraca sobie (Stos [StackFutureActivate] x 3) HP"\n<mark=#000000AA>- <color=#d93737><s></color>za każdym razem gdy [Laceration] aktywuje się na tej jednostce lub na Grzesznikach, przywraca HP równe\nobrażeniom tego [Laceration] (zaokrąglone w dół)<color=#ff0000></s></color></mark>

141. [AI · desc] 동일한 대상과의 합 횟수가 10 이상이 되면, 합 위력이 현재\n(합 횟수/10)만큼 무작위로 증가 또는 감소 (소수점 버림)\n\n스테이지 시작 시,\n- 제 1 구간에 등장한 나생접::고치의 체력으로 전투 시작 (보호막 제외)\n- [StackPastActivate]/[StackPresentActivate]/[StackFutureActivate] 각각 10 얻음\n\n체력이 66%/33% 미만이면, 슬롯 패턴이 변경됨\n- 이번 전투에서 처음으로 체력이 <color=#ff6000><mark=#ff000040><b><u>66%/33% 미만</u></b></mark></color>으로 내려가면,\n다음 턴에 <color=#ff6000><mark=#ff000040><b><u>[StackPastActivate], [StackPresentActivate], [StackFutureActivate]를 각각 10 얻음</u></b></mark></color>
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956704].desc
   EN: At 10+ Clashes against the same target, randomly gain or lose Clash Power by (Clash Count / 10) in a Clash (rounded down)\n\nEncounter Start:\n- Begin Encounter with the same HP as Butterfly[TabExplain] of Entangled Lives::The Pupa (excluding Shield)\n- Gain 10 Stacks each of [StackPastActivate] / [StackPresentActivate] / [StackFutureActivate]\n\nAt less than 66%/33% HP, gain new Slot patterns\n- <color=#ff6000><mark=#ff000040><b><u>When this unit's HP drops below 66%/33%</u></b></mark></color> for the first time in this Encounter, <color=#ff6000><mark=#ff000040><b><u>gain 10 Stacks each of [StackPastActivate], [StackPresentActivate], and [StackFutureActivate]</u></b></mark></color> next turn
   PL: przy 10+ Starciach z tym samym celem, w Starciu Moc Starcia losowo rośnie lub maleje o (liczba Starć/10) (zaokrąglone w dół)\n\nna początku walki:\n- rozpoczyna walkę z HP równym Butterfly[TabExplain] of Entangled Lives::The Pupa (bez Tarczy)\n- zyskuje po 10 Stosów [StackPastActivate] / [StackPresentActivate] / [StackFutureActivate]\n\nprzy poniżej 66%/33% HP zyskuje nowe wzorce slotów\n- gdy HP tej jednostki po raz pierwszy w tej walce spadnie <color=#ff6000><mark=#ff000040><b><u>poniżej 66%/33%</u></b></mark></color>, w następnej turze <color=#ff6000><mark=#ff000040><b><u>zyskuje po 10 Stosów [StackPastActivate], [StackPresentActivate] i [StackFutureActivate]</u></b></mark></color>

142. [AI · name] 삼세인과 [三世因果]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956704].name
   EN: Causality that Threads the Past, the Present, and the Future [三世因果]
   PL: Causality that Threads the Past, the Present, and the Future [三世因果]

143. [AI · desc] 턴 시작 시 <color=#ff6000><mark=#ff000040><b><u>가장 높은 수치의 상태가 활성화</u></b></mark></color>되고 특수한 스킬을 사용\n- 수치가 동일하면 상태 유지\n- 비활성화된 상태는 [StackPast]/[StackPresent]/[StackFuture]로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>상태가 변경</u></b></mark></color>되었으면, [TimeGap] 1 얻음\n\n<color=#ff6000><mark=#ff000040><b><u>나생접 환영::과거/현재/미래가 메인 타겟으로 피격받을 때</u></b></mark></color>마다\n나생접::나비가 보유한 [StackPastActivate]/[StackPresentActivate]/[StackFutureActivate] 수치가 감소\n\n<color=#ff6000><mark=#ff000040><b><u>[StackPastActivate]/[StackPresentActivate]/[StackFutureActivate]의 수치가 높아지면,</u></b></mark></color>\n나생접::나비의 스킬 위력과 피해량이 <color=#ff6000><mark=#ff000040><b><u>크게 증가하고</u></b></mark></color>\n부여 및 획득하는 <color=#ff6000><mark=#ff000040><b><u>상태 이상 수치가 크게 증가</u></b></mark></color>
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956705].desc
   EN: Turn Start: <color=#ff6000><mark=#ff000040><b><u>Activate the highest-Stacked state of time</u></b></mark></color> between [StackPastActivate], [StackPresentActivate], and [StackFutureActivate] and use a special Skill\n- If multiple states of time share the highest Stack, the currently active state of time does not change\n- Inactive states of time become [StackPast], [StackPresent], or [StackFuture], respectively\n- When the <color=#ff6000><mark=#ff000040><b><u>currently active state of time changes</u></b></mark></color>, gain 1 [TimeGap]\n\n<color=#ff6000><mark=#ff000040><b><u>Every time Illusory Butterfly[TabExplain] of Entangled Lives::The Past / The Present / The Future are hit as main targets</u></b></mark></color>, Butterfly[TabExplain] of Entangled Lives::Imago loses [StackPastActivate] / [StackPresentActivate] / [StackFutureActivate] Stack\n\n<color=#ff6000><mark=#ff000040><b><u>Higher [StackPastActivate] / [StackPresentActivate] / [StackFutureActivate] Stacks</u></b></mark></color> lead to Butterfly[TabExplain] of Entangled Lives::Imago's Skill Power and damage output becoming <color=#ff6000><mark=#ff000040><b><u>greatly enhanced</u></b></mark></color>, and <color=#ff6000><mark=#ff000040><b><u>greatly increase the amount of status effects it inflicts or gains</u></b></mark></color>
   PL: na początku tury <color=#ff6000><mark=#ff000040><b><u>aktywuje się stan czasu o najwyższej wartości</u></b></mark></color> spośród [StackPastActivate], [StackPresentActivate] i [StackFutureActivate], a jednostka używa specjalnej Umiejętności\n- jeżeli kilka stanów czasu ma najwyższą wartość, aktywny stan czasu pozostaje bez zmian\n- nieaktywne stany czasu zmieniają się odpowiednio w [StackPast], [StackPresent] lub [StackFuture]\n- gdy <color=#ff6000><mark=#ff000040><b><u>aktywny stan czasu ulegnie zmianie</u></b></mark></color>, zyskuje 1 [TimeGap]\n\n<color=#ff6000><mark=#ff000040><b><u>za każdym razem gdy Illusory Butterfly[TabExplain] of Entangled Lives::The Past / The Present / The Future zostaną trafione jako główne cele</u></b></mark></color>, Butterfly[TabExplain] of Entangled Lives::Imago traci Stos [StackPastActivate] / [StackPresentActivate] / [StackFutureActivate]\n\n<color=#ff6000><mark=#ff000040><b><u>wyższe Stosy [StackPastActivate] / [StackPresentActivate] / [StackFutureActivate]</u></b></mark></color> sprawiają, że Moc Umiejętności i obrażenia Butterfly[TabExplain] of Entangled Lives::Imago stają się <color=#ff6000><mark=#ff000040><b><u>znacznie większe</u></b></mark></color>, a <color=#ff6000><mark=#ff000040><b><u>nakładane i otrzymywane wartości statusów znacznie rosną</u></b></mark></color>

144. [AI · name] 나생의 시간
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956705].name
   EN: Moment of Entangled Lives
   PL: Moment of Entangled Lives

145. [AI · desc] 스테이지 시작 시 [YesdragonSelfRefraction] 3 얻음\n턴 종료 시 다음 턴에 [YesdragonSelfRefraction] 1 얻음\n‘진노’ 패시브가 발동할 때마다 얻는 [YesdragonSelfRefraction] 1 씩 증가
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956801].desc
   EN: Encounter Start: Gain 3 [YesdragonSelfRefraction]\nTurn End: Gain 1 [YesdragonSelfRefraction] next turn\nGain +1 more [YesdragonSelfRefraction] from this effect every time the "Thundering Wrath" Passive triggers
   PL: na początku walki zyskuje 3 [YesdragonSelfRefraction]\nna koniec tury zyskuje 1 [YesdragonSelfRefraction] w następnej turze\nza każdym razem gdy pasywka „Thundering Wrath" się aktywuje, z tego efektu zyskuje o 1 [YesdragonSelfRefraction] więcej

146. [AI · name] 일첨지명[一櫼之命]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956801].name ; dataList[id=956902].name
   EN: Life Hanging on a Wedge [一櫼之命]
   PL: Life Hanging on a Wedge [一櫼之命]

147. [AI · desc] 역린 부위가 자신을 메인 타겟 대상으로 한 스킬 피해만 받으며, 그 외의 피해를 받지 않음\n역린 부위 피격 시 다음 턴 스킬 슬롯에서 역린 부위가 사라지며, ‘역린지화’ 스킬로 소모한 [YesdragonSelfRefraction] 수치 1당, [AttackUp] 1, [DefenseDown] 1 얻음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956802].desc ; dataList[id=956908].desc
   EN: The Inverted Scale Part takes damage only from Skills that it is the main target of; does not take damage from any other sources\nWhen the Inverted Scale Part is hit, remove the Inverted Scale Part from the Skill Slots next turn; gain 1 [AttackUp] and 1 [DefenseDown] for every [YesdragonSelfRefraction] Stack consumed by the "Wrath of the Inverted Scale" Skill
   PL: część Inverted Scale otrzymuje obrażenia tylko z Umiejętności, dla których jest głównym celem; nie otrzymuje obrażeń z innych źródeł\ngdy część Inverted Scale zostanie trafiona, znika ze slotów Umiejętności w następnej turze; za każdy Stos [YesdragonSelfRefraction] zużyty przez Umiejętność „Wrath of the Inverted Scale" zyskuje 1 [AttackUp] i 1 [DefenseDown]

148. [AI · name] 진노[震怒]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956802].name ; dataList[id=956908].name
   EN: Thundering Wrath [震怒]
   PL: Thundering Wrath [震怒]

149. [AI · desc] [Agility]과 [Binding]에 영향 받지 않음.\n[Combustion], [Laceration], [Vibration], [Burst], [Sinking]으로 받는 체력, 흐트러짐 손상 피해량 -50%
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956804].desc
   EN: Unaffected by [Agility] and [Binding]\nTake -50% HP damage from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking]; -50% to Stagger Threshold raised by [Vibration]
   PL: niezależna od [Agility] i [Binding]\notrzymuje -50% obrażeń HP od [Combustion], [Laceration], [Vibration], [Burst] i [Sinking]; [Vibration] podnosi Próg Oszołomienia o 50% mniej

150. [AI · name] 용의 비늘
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956804].name
   EN: Dragon's Scale
   PL: Dragon's Scale

151. [AI · desc] 스테이지 시작 시 머리 부위가 최대 체력의 100% 만큼 보호막을 얻음\n턴 종료 시 보호막이 사라지지 않음\n보호막이 파괴되면 페이즈가 변경됨
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956805].desc
   EN: Encounter Start: The Head Part gains Shield equal to 100% of this unit's max HP\nDoes not lose Shield at Turn End\nWhen the Shield is broken, enter a new phase
   PL: na początku walki część Head zyskuje Tarczę równą 100% Maks. HP tej jednostki\nna koniec tury nie traci Tarczy\ngdy Tarcza pęknie, rozpoczyna się nowa faza

152. [AI · name] 오를 수 없는 하늘
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956805].name
   EN: The Unreachable Heavens
   PL: The Unreachable Heavens

153. [AI · desc] 모든 부위가 부위 파괴 가능 및 적출 불가 상태로 변경됨\n파괴된 부위는 3턴 뒤 최대 체력의 30%로 <noparse>재생</noparse>
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956901].desc
   EN: All Parts become Breakable and Unseverable\nBroken Parts regenerate in 3 turns with 30% HP
   PL: wszystkie Części mogą być zniszczone, ale nie da się ich odciąć\nzniszczone Części po 3 turach <noparse>odrastają</noparse> z 30% HP

154. [AI · name] 더럽혀진 몸
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956901].name
   EN: Tarnished Body
   PL: Tarnished Body

155. [AI · desc] <noparse>매화첨</noparse> 부위가 파괴되지 않는 동안, 사망하지 않음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956902].desc
   EN: Cannot be killed as long as the Flower-burying Wedge Part isn't broken
   PL: nie może zginąć dopóki część Flower-burying Wedge nie zostanie zniszczona

156. [AI · desc] 역린 부위가 파괴될 시, ‘진노’ 패시브가 발동하지 않음.\n역린 부위가 파괴되어 있는 동안 모든 부위에 [AttackUp] 3, [DefenseDown] 6 얻음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956903].desc
   EN: When the Inverted Scale Part is broken, the "Thundering Wrath" Passive does not activate\nWhile the Inverted Scale Part is broken, all Parts gain 3 [AttackUp] and 6 [DefenseDown]
   PL: gdy część Inverted Scale zostanie zniszczona, pasywka „Thundering Wrath" nie aktywuje się\ndopóki część Inverted Scale jest zniszczona, wszystkie Części zyskują 3 [AttackUp] i 6 [DefenseDown]

157. [AI · name] 부서진 비늘
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956903].name
   EN: Broken Scale
   PL: Broken Scale

158. [AI · desc] 머리 부위가 파괴되어 있는 동안 매턴 마다 모든 부위에 [Vulnerable] 2 부여
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956904].desc
   EN: While the Head part is broken, all Parts gain 2 [Vulnerable] every turn
   PL: dopóki część Head jest zniszczona, wszystkie Części zyskują 2 [Vulnerable] co turę

159. [AI · name] 파괴된 머리
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956904].name
   EN: Broken Skull
   PL: Broken Skull

160. [AI · desc] 스테이지 시작 시 [YesdragonSelfRefraction] 3 얻음\n턴 종료 시 다음 턴에 [YesdragonSelfRefraction] 1 얻음\n‘진노’ 패시브가 발동할 때마다 얻는 [YesdragonSelfRefraction] 1 씩 증가\n- 역린 부위가 파괴되면, 추가 수치 초기화
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956907].desc
   EN: Encounter Start: Gain 3 [YesdragonSelfRefraction]\nTurn End: Gain 1 [YesdragonSelfRefraction] next turn\nGain +1 more [YesdragonSelfRefraction] from this effect every time the "Thundering Wrath" Passive triggers\n- When the Inverted Scale is broken, reset the increased [YesdragonSelfRefraction] gain
   PL: na początku walki zyskuje 3 [YesdragonSelfRefraction]\nna koniec tury zyskuje 1 [YesdragonSelfRefraction] w następnej turze\nza każdym razem gdy pasywka „Thundering Wrath" się aktywuje, z tego efektu zyskuje o 1 [YesdragonSelfRefraction] więcej\n- gdy część Inverted Scale zostanie zniszczona, przyrost wartości zostaje zresetowany

161. [AI · name] 매화만개[梅花滿開]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=956907].name
   EN: Erumpent Flower-burying Efflorescence [梅花滿開]
   PL: Erumpent Flower-burying Efflorescence [梅花滿開]

162. [AI · desc] 턴 시작 시 본체의 최대 체력의 300%만큼 보호막을 얻음\n- 공격 스킬 장착 시 해당 패시브 효과 발동하지 않음\n턴 시작 시 흐트러짐 상태이면, 흐트러짐을 해제
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957001].desc
   EN: Turn Start: Gain Shield equal to 300% of the Core's max HP\n- This effect does not trigger when Attack Skills are equipped\nTurn Start: When Staggered, recover from Stagger
   PL: na początku tury zyskuje Tarczę równą 300% Maks. HP Core\n- ten efekt nie aktywuje się gdy wyposażone są Umiejętności ataku\nna początku tury, jeżeli jest Oszołamiona, dochodzi do siebie z Oszołamienia

163. [AI · name] 용맥[龍脈]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957001].name
   EN: Dragon's Vein [龍脈]
   PL: Dragon's Vein [龍脈]

164. [AI · desc] 피격 시 공격한 대상에게 다음 턴에 [YesdragonPower] 부여\n\n사망한 즉시 모든 수감자에게 [YesdragonPower] 부여
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957002].desc
   EN: When hit, apply [YesdragonPower] on the attacker next turn\n\nOn death, immediately apply [YesdragonPower] on all Sinners
   PL: przy otrzymaniu trafienia nakłada [YesdragonPower] na atakującego w następnej turze\n\nnatychmiast po śmierci nakłada [YesdragonPower] na wszystkich Grzeszników

165. [AI · name] 흘러나오는 용맥
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957002].name
   EN: The Dragon's Bleeding Vein
   PL: The Dragon's Bleeding Vein

166. [AI · desc] 이번 턴에 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함.\n이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 ‘자천멸오’ 스킬을 사용함.
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957003].desc
   EN: When this unit takes damage that brings its HP down to 0, this unit's HP does not drop below 1 for the turn; recover from Stagger due to damage\nFor the rest of the turn, this unit cannot be Staggered or killed due to damage; then, use "Impale the Self, Impurity[TabExplain] to Purge" at the very end of that turn
   PL: gdy ta jednostka otrzyma obrażenia sprowadzające jej HP do 0, w tej turze jej HP nie spada poniżej 1; dochodzi do siebie z Oszołamienia od obrażeń\nprzez resztę tury ta jednostka nie może zostać Oszołamiona ani zginąć od obrażeń, a na samym końcu tury używa Umiejętności „Impale the Self, Impurity[TabExplain] to Purge"

167. [AI · name] 회광반조[回光返照]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957003].name
   EN: One Last Radiance [回光返照]
   PL: One Last Radiance [回光返照]

168. [AI · desc] 이 유닛은 회복과 원호 방어를 받지 않음\n자신을 메인 타겟 대상으로 한 스킬 피해만 받으며, 그 외의 피해를 받지 않음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957004].desc
   EN: This unit cannot be subject to healing or Assist Defense[TabExplain] effects\nTake damage only from Skills that this unit is the main target of; does not take damage from any other sources
   PL: ta jednostka nie może być leczona ani korzystać z Asysty obronnej[TabExplain]\notrzymuje obrażenia tylko z Umiejętności, dla których jest głównym celem; nie otrzymuje obrażeń z innych źródeł

169. [AI · name] 고고한 정기
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957004].name
   EN: Lofty Energy
   PL: Lofty Energy

170. [AI · desc] 퇴각 불가능
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957006].desc
   EN: Cannot Retreat
   PL: Cannot Retreat

171. [AI · name] 굴절된 출구
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957006].name
   EN: Refracted Egress
   PL: Załamane Wyjście

172. [AI · desc] 응룡의 ‘낙뢰’ 스킬 피격 시, 바로 사망하며 응룡에게 [YesdragonSelfRefraction] 1 부여
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957101].desc
   EN: When hit by Yinglong's "Levinfall" Skill, die instantly and apply 1 [YesdragonSelfRefraction] on Yinglong
   PL: gdy zostanie trafiona Umiejętnością „Levinfall" Yinglonga, natychmiast ginie i nakłada 1 [YesdragonSelfRefraction] na Yinglonga

173. [AI · name] 물귀원주[物歸原主]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957101].name
   EN: Return to Origin [物歸原主]
   PL: Return to Origin [物歸原主]

174. [AI · desc] 나생접::나비가 보유한 [StackPastActivate] 수치가 표시됨\n\n<color=#ff6000><mark=#ff000040><b><u>메인 타겟으로 피격</u></b></mark></color>받을 때마다\n- 나생접::나비의 [StackPastActivate] -1 (코인당 1회)\n- 자신을 타겟한 수감자의 정신력 10 회복 (수감자별 턴당 1회)\n\n이번 턴에 <color=#ff6000><mark=#ff000040><b><u>메인 타겟으로 피격받지 않았으면,</u></b></mark></color>\n전투 종료 시 나생접::나비의 [StackPastActivate] +5\n- 나생접::나비가 흐트러졌으면, 이 효과가 발동하지 않음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957201].desc
   EN: Displays current [StackPastActivate] Stack on Butterfly[TabExplain] of Entangled Lives::Imago\n\nEvery time this unit is <color=#ff6000><mark=#ff000040><b><u>hit as the main target</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago loses 1 [StackPastActivate] Stack (once per Coin)\n- The Sinner who attacked this unit heals 10 SP (once per turn per Sinner)\n\nIf this unit <color=#ff6000><mark=#ff000040><b><u>did not get hit as the main target this turn</u></b></mark></color>, Butterfly[TabExplain] of Entangled Lives::Imago gains 5 [StackPastActivate] Stack at Combat End\n- If Butterfly[TabExplain] of Entangled Lives::Imago is Staggered, this effect does not activate
   PL: wyświetla aktualny Stos [StackPastActivate] jednostki Butterfly[TabExplain] of Entangled Lives::Imago\n\nza każdym razem gdy ta jednostka zostanie <color=#ff6000><mark=#ff000040><b><u>trafiona jako główny cel</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago traci 1 Stos [StackPastActivate] (1 raz na monetę)\n- Grzesznik, który zaatakował tę jednostkę, przywraca 10 Poczytalności (1 raz na turę na Grzesznika)\n\njeżeli w tej turze ta jednostka <color=#ff6000><mark=#ff000040><b><u>nie została trafiona jako główny cel</u></b></mark></color>, na koniec walki Butterfly[TabExplain] of Entangled Lives::Imago zyskuje 5 Stosów [StackPastActivate]\n- jeżeli Butterfly[TabExplain] of Entangled Lives::Imago jest Oszołamione, ten efekt nie aktywuje się

175. [AI · name] 과거 - 분절 [分節]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957201].name
   EN: The Past - Segmentation [分節]
   PL: The Past - Segmentation [分節]

176. [AI · desc] 속도가 1로 고정되고 체력이 1 미만으로 감소하지 않음\n\n자신이 체력 피해를 받을 때, 받은 피해의\n절반만큼을 나생접::나비에게 전가함 (소수점 버림)
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957202].desc ; dataList[id=957302].desc ; dataList[id=957402].desc
   EN: Fix this unit's Speed to 1; this unit's HP does not drop below 1\n\nWhen this unit takes HP damage, transfer half of damage taken to Butterfly[TabExplain] of Entangled Lives::Imago (rounded down)
   PL: Szybkość tej jednostki jest stała (1); HP tej jednostki nie spada poniżej 1\n\ngdy ta jednostka otrzymuje obrażenia HP, połowa otrzymanych obrażeń przenosi się na Butterfly[TabExplain] of Entangled Lives::Imago (zaokrąglone w dół)

177. [AI · name] 과거 - 연기 [緣起]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957202].name
   EN: The Past - Origination [緣起]
   PL: The Past - Origination [緣起]

178. [AI · desc] 나생접::나비가 보유한 [StackPresentActivate] 수치가 표시됨\n\n<color=#ff6000><mark=#ff000040><b><u>메인 타겟으로 피격</u></b></mark></color>받을 때마다\n- 나생접::나비의 [StackPresentActivate] -1 (코인당 1회)\n- 자신을 타겟한 수감자의 정신력 10 회복 (수감자별 턴당 1회)\n\n<color=#ff6000><mark=#ff000040><b><u>이번 턴에 메인 타겟으로 피격받지 않았으면,</u></b></mark></color>\n전투 종료 시 나생접::나비의 [StackPresentActivate] +5\n- 나생접::나비가 흐트러졌으면, 이 효과가 발동하지 않음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957301].desc
   EN: Displays current [StackPresentActivate] Stack on Butterfly[TabExplain] of Entangled Lives::Imago\n\nEvery time this unit is <color=#ff6000><mark=#ff000040><b><u>hit as the main target</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago loses 1 [StackPresentActivate] Stack (once per Coin)\n- The Sinner who attacked this unit heals 10 SP (once per turn per Sinner)\n\nIf this unit <color=#ff6000><mark=#ff000040><b><u>did not get hit as the main target this turn</u></b></mark></color>, Butterfly[TabExplain] of Entangled Lives::Imago gains 5 [StackPresentActivate] Stack at Combat End\n- If Butterfly[TabExplain] of Entangled Lives::Imago is Staggered, this effect does not activate
   PL: wyświetla aktualny Stos [StackPresentActivate] jednostki Butterfly[TabExplain] of Entangled Lives::Imago\n\nza każdym razem gdy ta jednostka zostanie <color=#ff6000><mark=#ff000040><b><u>trafiona jako główny cel</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago traci 1 Stos [StackPresentActivate] (1 raz na monetę)\n- Grzesznik, który zaatakował tę jednostkę, przywraca 10 Poczytalności (1 raz na turę na Grzesznika)\n\njeżeli w tej turze ta jednostka <color=#ff6000><mark=#ff000040><b><u>nie została trafiona jako główny cel</u></b></mark></color>, na koniec walki Butterfly[TabExplain] of Entangled Lives::Imago zyskuje 5 Stosów [StackPresentActivate]\n- jeżeli Butterfly[TabExplain] of Entangled Lives::Imago jest Oszołamione, ten efekt nie aktywuje się

179. [AI · name] 현재 - 분절 [分節]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957301].name
   EN: The Present - Segmentation [分節]
   PL: The Present - Segmentation [分節]

180. [AI · name] 현재 - 연기 [緣起]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957302].name
   EN: The Present - Origination [緣起]
   PL: The Present - Origination [緣起]

181. [AI · desc] 나생접::나비가 보유한 [StackFutureActivate] 수치가 표시됨\n\n<color=#ff6000><mark=#ff000040><b><u>메인 타겟으로 피격</u></b></mark></color>받을 때마다\n- 나생접::나비의 [StackFutureActivate] -1 (코인당 1회)\n- 자신을 타겟한 수감자의 정신력 10 회복 (수감자별 턴당 1회)\n\n<color=#ff6000><mark=#ff000040><b><u>이번 턴에 메인 타겟으로 피격받지 않았으면,</u></b></mark></color>\n전투 종료 시 나생접::나비의 [StackFutureActivate] +5\n- 나생접::나비가 흐트러졌으면, 이 효과가 발동하지 않음
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957401].desc
   EN: Displays current [StackFutureActivate] Stack on Butterfly[TabExplain] of Entangled Lives::Imago\n\nEvery time this unit is <color=#ff6000><mark=#ff000040><b><u>hit as the main target</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago loses 1 [StackFutureActivate] Stack (once per Coin)\n- The Sinner who attacked this unit heals 10 SP (once per turn per Sinner)\n\nIf this unit <color=#ff6000><mark=#ff000040><b><u>did not get hit as the main target this turn</u></b></mark></color>, Butterfly[TabExplain] of Entangled Lives::Imago gains 5 [StackFutureActivate] Stack at Combat End\n- If Butterfly[TabExplain] of Entangled Lives::Imago is Staggered, this effect does not activate
   PL: wyświetla aktualny Stos [StackFutureActivate] jednostki Butterfly[TabExplain] of Entangled Lives::Imago\n\nza każdym razem gdy ta jednostka zostanie <color=#ff6000><mark=#ff000040><b><u>trafiona jako główny cel</u></b></mark></color>:\n- Butterfly[TabExplain] of Entangled Lives::Imago traci 1 Stos [StackFutureActivate] (1 raz na monetę)\n- Grzesznik, który zaatakował tę jednostkę, przywraca 10 Poczytalności (1 raz na turę na Grzesznika)\n\njeżeli w tej turze ta jednostka <color=#ff6000><mark=#ff000040><b><u>nie została trafiona jako główny cel</u></b></mark></color>, na koniec walki Butterfly[TabExplain] of Entangled Lives::Imago zyskuje 5 Stosów [StackFutureActivate]\n- jeżeli Butterfly[TabExplain] of Entangled Lives::Imago jest Oszołamione, ten efekt nie aktywuje się

182. [AI · name] 미래 - 분절 [分節]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957401].name
   EN: The Future - Segmentation [分節]
   PL: The Future - Segmentation [分節]

183. [AI · name] 미래 - 연기 [緣起]
   źródło: Passives_Abnormality_Refraction6.json :: dataList[id=957402].name
   EN: The Future - Origination [緣起]
   PL: The Future - Origination [緣起]

184. [AI · desc] 3턴부터 매 턴 시작시 마다 [AttackUp] 2 얻음
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000501].desc
   EN: Starting from Turn 3: gain 2 [AttackUp] at every Turn Start
   PL: Od tury 3: zyskuje 2 [AttackUp] na początku każdej tury

185. [AI · name] 내면의 자신
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000501].name
   EN: The Inner Self
   PL: The Inner Self

186. [AI · desc] 자신의 공격 시작 전 해당 적의 타격 내성 +1.0 (스킬 종료 시 초기화)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000502].desc
   EN: Before Attack: the targeted enemy gains +1 Blunt Resist. (resets after Skill ends)
   PL: Przed własnym atakiem: atakowany wróg zyskuje +1,0 Odporności na Uderzenie (resetuje się po zakończeniu Umiejętności)

187. [AI · name] 알아가는 지식
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000502].name
   EN: Widening Knowledge
   PL: Widening Knowledge

188. [AI · desc] 자신의 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n피격 시 [Protection] 1, [AttackUp] 1 얻음, 정신력 3 회복 (턴 당 1회)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000503].desc
   EN: Remove the first Stagger Threshold from this unit\nWhen hit, gain 1 [Protection], 1 [AttackUp], and heal 3 SP (once per turn)
   PL: Usuwa pierwszy Próg Oszołomienia tej jednostki\nPo otrzymaniu obrażeń zyskuje 1 [Protection] i 1 [AttackUp] oraz odzyskuje 3 SP (1 raz na turę)

189. [AI · name] 해결사 정신
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000503].name
   EN: Spirit of Fixers
   PL: Duch Fixerów

190. [AI · desc] 턴 종료 시 자신의 [Breath] 위력이 15 이상이면, [Breath] 위력이 절반으로 감소하고 아래 효과 발동\n자신을 포함한 모든 아군의 체력을 10 회복\n자신을 포함한 모든 아군의 정신력 3 회복\n- 자신을 포함한 모든 아군의 해제 가능한 부정적인 효과를 절반으로 감소
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000504].desc
   EN: Turn End: at 15+ [Breath] Potency, halve [Breath] Potency and gain the following effects:\n- All allies, including this unit, heal 10 HP\n- All allies, including this unit, heal 3 SP\n- Halve all removable negative effects from all allies, including this unit
   PL: Koniec tury: przy 15+ Siły [Breath], połowa Siły [Breath] i wywołuje następujące efekty:\n- wszyscy sojusznicy, licząc tę jednostkę, odzyskują 10 HP\n- wszyscy sojusznicy, licząc tę jednostkę, odzyskują 3 SP\n- połowa wszystkich usuwalnych negatywnych efektów wszystkich sojuszników, licząc tę jednostkę

191. [AI · name] 천애검
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000504].name
   EN: The Tianya Sword
   PL: The Tianya Sword

192. [AI · desc] 스테이지 시작 시 자신의 정신력 10 회복, [AttackUp] 2, [DefenseUp] 2 얻음
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000505].desc
   EN: Encounter Start: heals 10 SP, gain 2 [AttackUp], and 2 [DefenseUp]
   PL: Na początku etapu: przywraca 10 SP, zyskuje 2 [AttackUp] i 2 [DefenseUp]

193. [AI · name] 전쟁을 대비하는 법
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000505].name
   EN: How to Prepare for War
   PL: How to Prepare for War

194. [AI · desc] 이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고, 해당 턴 동안 체력이 1로 유지됨. (전투 당 1회)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000506].desc
   EN: In this Encounter, when this unit takes damage that brings their HP down to 0, nullify that damage; then, this unit's HP cannot drop below 1 for the turn. (once per Encounter)
   PL: W tej walce: gdy ta jednostka ma otrzymać obrażenia obniżające jej HP do 0, nie otrzymuje ich, a przez resztę tury jej HP nie spada poniżej 1. (1 raz na walkę)

195. [AI · name] 살아남는 법
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000506].name
   EN: How to Survive
   PL: How to Survive

196. [AI · desc] 자신을 제외한 아군 피격 시 [AttackUp] 1 얻고, 다음 턴에 [Agility] 2 얻음 (턴 당 1회)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000507].desc
   EN: When other allies are hit, gain 1 [AttackUp]; then, gain 2 [Agility] next turn (once per turn)
   PL: Gdy sojusznicy poza tą jednostką zostaną trafieni, zyskuje 1 [AttackUp], a w następnej turze 2 [Agility] (1 raz na turę)

197. [AI · name] 무감정대응
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000507].name
   EN: Apathetic Response
   PL: Apathetic Response

198. [AI · desc] 공격 적중 시 대상에게 [Binding] 또는 [Laceration] 이 있으면, 다음 턴에 합 위력 증가 1 얻음 (턴 당 2회)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000508].desc
   EN: On Hit: if target has [Binding] or [Laceration], gain 1 Clash Power Up next turn (2 times per turn)
   PL: Przy trafieniu atakiem: jeżeli cel ma [Binding] lub [Laceration], w następnej turze zyskuje Wzrost Mocy Starcia 1 (2 razy na turę)

199. [AI · name] 포로 고문 기술
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000508].name
   EN: POW Torture Technique
   PL: POW Torture Technique

200. [AI · desc] 턴 시작 시 자신을 포함한 모든 아군의 정신력을 5 회복\n 전투 시작 시 메인 타겟의 정신력이 자신보다 같거나 높다면 [Protection] 1 얻음 (턴 당 1회)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000509].desc
   EN: Turn Start: all allies, including this unit, heals 5 SP\nCombat Start: if the main target's SP is equal to or higher than this unit's, gain 1 [Protection] (once per turn)
   PL: Początek tury: wszyscy sojusznicy, licząc tę jednostkę, odzyskują 5 SP\n Początek walki: jeżeli Poczytalność celu głównego jest równa lub wyższa od Poczytalności tej jednostki, zyskuje 1 [Protection] (1 raz na turę)

201. [AI · name] 상대를 달래주는 마음
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000509].name
   EN: The Reassuring Heart
   PL: The Reassuring Heart

202. [AI · desc] 모든 코인이 파괴되지 않고 합 승리 후 공격 시 적중에 관계 없이 해당 스킬의 마지막 코인까지 모든 코인이 앞면이었으면, 마지막 코인의 피해량 +30%
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000510].desc
   EN: On Clash Win without losing any Coins: regardless of whether they hit or not, if every Coin flipped by that Skill, down to the final Coin, flipped heads, the final Coin deals +30% damage
   PL: Po wygranej starciu bez utraty Monet: niezależnie od trafienia, jeżeli wszystkie Monety tej Umiejętności — aż po ostatnią — wypadły awersem, ostatnia Moneta zadaje +30% obrażeń

203. [AI · name] 도신
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000510].name
   EN: God of Gamblers
   PL: God of Gamblers

204. [AI · desc] 턴 시작 시 싱클레어 수감자가 전투에 참여 중이면, 자신과 싱클레어가 [AttackUp] 2 , [DefenseUp] 2 얻음 (대기 인원 제외)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000511].desc
   EN: Turn Start: if Sinner Sinclair is participating in this battle, this unit and Sinclair both gain 2 [AttackUp] and 2 [DefenseUp] (does not count if he is a Backup Unit)
   PL: Początek tury: jeżeli Grzesznik Sinclair uczestniczy w walce, ta jednostka i Sinclair zyskują po 2 [AttackUp] i 2 [DefenseUp] (nie licząc Rezerwy)

205. [AI · name] 짝꿍이자 라이벌
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000511].name
   EN: My Bestie and a Rival
   PL: My Bestie and a Rival

206. [AI · desc] 턴 시작 시 자신을 포함한 모든 아군에게 [DefenseUp] 1 부여
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000512].desc
   EN: Turn Start: apply 1 [DefenseUp] to all allies, including this unit
   PL: Początek tury: nakłada 1 [DefenseUp] na wszystkich sojuszników, licząc tę jednostkę

207. [AI · name] 홍원의 가주
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000512].name ; dataList[id=940000513].name ; dataList[id=940000514].name ; dataList[id=940000515].name
   EN: The Hierarch of Hongyuan
   PL: Hierarcha Hongyuan

208. [AI · desc] 턴 시작 시 자신을 포함한 모든 아군에게 [AttackUp] 1, [DefenseUp] 1 부여
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000513].desc
   EN: Turn Start: apply 1 [AttackUp] and 1 [DefenseUp] to all allies, including this unit
   PL: Początek tury: nakłada 1 [AttackUp] i 1 [DefenseUp] na wszystkich sojuszników, licząc tę jednostkę

209. [AI · desc] 턴 시작 시 자신을 포함한 모든 아군에게 [AttackUp] 2, [DefenseUp] 2 부여
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000514].desc
   EN: Turn Start: apply 2 [AttackUp] and 2 [DefenseUp] to all allies, including this unit
   PL: Początek tury: nakłada 2 [AttackUp] i 2 [DefenseUp] na wszystkich sojuszników, licząc tę jednostkę

210. [AI · desc] 턴 시작 시 자신을 포함한 모든 아군에게 [AttackUp] 3, [DefenseUp] 3 부여
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000515].desc
   EN: Turn Start: apply 3 [AttackUp] and 3 [DefenseUp] to all allies, including this unit
   PL: Początek tury: nakłada 3 [AttackUp] i 3 [DefenseUp] na wszystkich sojuszników, licząc tę jednostkę

211. [AI · desc] 합 패배 시, [Protection] 1, [DefenseUp] 3 얻음 (턴 당 2회)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000516].desc
   EN: On Clash Lose, gain 1 [Protection] and 3 [DefenseUp] (2 times per turn)
   PL: Po przegranej starciu: zyskuje 1 [Protection] i 3 [DefenseUp] (2 razy na turę)

212. [AI · name] 금강환단
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000516].name ; dataList[id=940000517].name ; dataList[id=940000518].name ; dataList[id=940000519].name ; dataList[id=940000520].name
   EN: Jin Gang Bolus
   PL: Jin Gang Bolus

213. [AI · desc] 합 패배 시, [Protection] 1 , [AttackUp] 1, [DefenseUp] 3 얻음 (턴 당 2회)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000517].desc
   EN: On Clash Lose, gain 1 [Protection], 1 [AttackUp], and 3 [DefenseUp] (2 times per turn)
   PL: Po przegranej starciu: zyskuje 1 [Protection], 1 [AttackUp] i 3 [DefenseUp] (2 razy na turę)

214. [AI · desc] 합 패배 시, [Protection] 2, [AttackUp] 1 , [DefenseUp] 3 얻음 (턴 당 2회)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000518].desc
   EN: On Clash Lose, gain 2 [Protection], 1 [AttackUp], and 3 [DefenseUp] (2 times per turn)
   PL: Po przegranej starciu: zyskuje 2 [Protection], 1 [AttackUp] i 3 [DefenseUp] (2 razy na turę)

215. [AI · desc] 합 패배 시, [Protection] 2, [AttackUp] 1 , [DefenseUp] 4 얻음 (턴 당 2회)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000519].desc
   EN: On Clash Lose, gain 2 [Protection], 1 [AttackUp], and 4 [DefenseUp] (2 times per turn)
   PL: Po przegranej starciu: zyskuje 2 [Protection], 1 [AttackUp] i 4 [DefenseUp] (2 razy na turę)

216. [AI · desc] 합 패배 시, [Protection] 3, [AttackUp] 1 , [DefenseUp] 4 얻음 (턴 당 2회)
   źródło: Passives_Assist-Cultivation.json :: dataList[id=940000520].desc
   EN: On Clash Lose, gain 3 [Protection], 1 [AttackUp], and 4 [DefenseUp] (2 times per turn)
   PL: Po przegranej starciu: zyskuje 3 [Protection], 1 [AttackUp] i 4 [DefenseUp] (2 razy na turę)

217. [AI · desc] [Charge] 효과를 얻을 때, 대신 [ChargeRouge] 얻음\n\n스테이지 시작 시 [ChargeRouge] 위력 1 얻음\n\n턴 시작 시 자신의 [ChargeRouge] 위력이 2 이상이면, (자신의 [ChargeRouge] 위력 x 2)만큼 자신의 [ChargeRouge] 횟수 증가
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004101].desc
   EN: When this unit gains [Charge], gains [ChargeRouge] instead\n\nEncounter Start: Gain 1 [ChargeRouge] Potency\n\nTurn Start: At 2+ [ChargeRouge] Potency, gain +([ChargeRouge] Potency x 2) [ChargeRouge] Count
   PL: Gdy ta jednostka zyskuje [Charge], zamiast tego zyskuje [ChargeRouge]\n\nPoczątek etapu: zyskuje 1 Siły [ChargeRouge]\n\nPoczątek tury: przy 2+ Siły [ChargeRouge], zwiększa Licznik [ChargeRouge] o (Siła [ChargeRouge] x 2)

218. [AI · flavor] 어리지만 분명 신격을 가졌다.
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004101].flavor
   EN: A young god, but a god nonetheless.
   PL: Młody bóg — ale jednak bóg.

219. [AI · name] 어린 붉은 신
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004101].name
   EN: The Nascent Crimson God
   PL: The Nascent Crimson God

220. [AI · summary] [ChargeRouge] 얻음
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004101].summary
   EN: Gain [ChargeRouge]
   PL: Zyskuje [ChargeRouge]

221. [AI · desc] 전투에서 [Laceration] 효과가 발동할 때마다 자신의 [ChargeRouge] 횟수 1 증가
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004102].desc
   EN: Gain +1 [ChargeRouge] Count every time [Laceration] effect is activated in an Encounter
   PL: Za każdym razem, gdy w walce uruchamia się efekt [Laceration], zwiększa Licznik [ChargeRouge] o 1

222. [AI · flavor] 왜 피를 볼때마다 내 심장이 자꾸 뛰는거야…?
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004102].flavor
   EN: Why... does blood make my heart rush so excitedly?
   PL: Dlaczego... przy każdym widoku krwi serce mi tak szaleje…?

223. [AI · name] 맥동하는 본성
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004102].name
   EN: Pulsating Nature
   PL: Pulsating Nature

224. [AI · summary] [ChargeRouge] 횟수 증가
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004102].summary
   EN: Gain [ChargeRouge] Count
   PL: Zwiększa Licznik [ChargeRouge]

225. [AI · desc] 자신의 [ChargeRouge] 위력에 따라 다음 효과를 전부 얻음\n- 1 : 자신의 [ChargeRouge] 횟수 1당, 가하는 피해량 +2% (최대 20%), 대상의 체력 회복량 +10% (최대 100%, 소수점 버림)\n- 2 : 자신의 [ChargeRouge] 위력 2당, 기본 위력 +1\n- 3 : 턴 시작 시 자신에게 [GourmandiseAlly] 효과가 없고 자신의 [ChargeRouge] 횟수가 15 이상이면, [ChargeRouge] 횟수를 모두 소모하고 [GourmandiseAlly] 3 얻음\n- 4 : 스킬 슬롯 수 +1\n- 5 : 스테이지 시작 시 [GourmandiseAlly] 3을 얻고 모든 적에게 [BloodyMucusAlly] 3 부여
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004103].desc
   EN: Gain the following effects based on [ChargeRouge] Potency on self\n- 1+: For every [ChargeRouge] Count, deal +2% damage and heal +10% HP on target (max 20%, 100% respectively; rounded down)\n- 2+: Base Power +1 for every 2 [ChargeRouge] Potency on self\n- 3+: Turn Start: If this unit does not have [GourmandiseAlly], and if this unit has 15+ [ChargeRouge] Count, consume all [ChargeRouge] Count and gain 3 [GourmandiseAlly]\n- 4+: Skill Slot +1\n- 5+: Encounter Start: Gain 3 [GourmandiseAlly] and inflict 3 [BloodyMucusAlly] on all enemies
   PL: Zyskuje wszystkie poniższe efekty w zależności od Siły [ChargeRouge] tej jednostki\n- 1: za każde 1 Licznika [ChargeRouge] zadaje +2% obrażeń (maks. 20%) i przywraca celowi +10% HP (maks. 100%, zaokrąglone w dół)\n- 2: za każde 2 Siły [ChargeRouge] Moc Bazowa +1\n- 3: na początku tury, jeżeli ta jednostka nie ma efektu [GourmandiseAlly], a jej Licznik [ChargeRouge] wynosi 15+, zużywa cały Licznik [ChargeRouge] i zyskuje 3 [GourmandiseAlly]\n- 4: liczba slotów Umiejętności +1\n- 5: na początku etapu zyskuje 3 [GourmandiseAlly] i nakłada 3 [BloodyMucusAlly] na wszystkich wrogów

226. [AI · flavor] 그들의 등 뒤를 보며 한 걸음 한 걸음 세상을, 백화점을 알아간다. 그리고 자신에 대한 것도. 자신의 육체 중 눈만이 가장 또렷하고 자연스러웠기에.
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004103].flavor
   EN: With every step they take, toddling from behind their first guardians, the child learns about the world, about the department store... and themself, for their eyes were the clearest and the most natural part of their body.
   PL: Patrząc im na plecy, krok po kroku poznawało świat i dom towarowy. A także siebie — bo spośród części tego ciała tylko oczy było najjaśniejsze i najbardziej naturalne.

227. [AI · name] 여정
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004103].name
   EN: The Adventure
   PL: The Adventure

228. [AI · summary] 자신의 [ChargeRouge] 위력에 따라 강화됨
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004103].summary
   EN: Effect enhanced based on [ChargeRouge] Potency on self
   PL: Efekt wzmocniony w zależności od Siły [ChargeRouge] tej jednostki

229. [AI · desc] 전투 중 아군이 흐트러짐 상태가 되면, 그 아군에게 '내 손 잡아' 사용 (턴당 2회)
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004104].desc
   EN: When an ally is Staggered during an Encounter, use "Grab My Hand" on the said ally (2 times per turn)
   PL: Gdy w walce któryś sojusznik zostanie Oszołomiony, używa na nim Umiejętności „Grab My Hand” (2 razy na turę)

230. [AI · name] 도움의 손길
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004104].name
   EN: A Helping Hand
   PL: A Helping Hand

231. [AI · desc] 자신에게 [GourmandiseAlly] 효과가 있으면 다음 효과를 얻음\n- 가하는 피해량의 20% 만큼 체력 회복\n- 스킬 사용 시 자신의 [Laceration] 횟수 3 증가\n- 스킬 적중 시 [Laceration] 1 얻음
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004105].desc
   EN: If this unit has [GourmandiseAlly], gain the following effects:\n- Heal HP equal to 20% of damage dealt\n- On Skill Use, gain +3 [Laceration] Count\n- On Hit using a Skill, gain 1 [Laceration]
   PL: Jeżeli ta jednostka ma efekt [GourmandiseAlly], zyskuje następujące efekty:\n- przywraca HP równe 20% zadanych obrażeń\n- przy użyciu Umiejętności zwiększa Licznik [Laceration] o 3\n- przy trafieniu Umiejętnością zyskuje 1 [Laceration]

232. [AI · flavor] 팔과 다리 모든게 낯설지만 안에서부터 시작된 미약한 고동은 점차 미칠듯 맥동하려고만 한다.
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004105].flavor
   EN: Though the arms, legs, and everything else about their body feels alien to the child, the faint beating from their core will soon begin its mad pulsation.
   PL: Choć ramiona, nogi i wszystko inne w tym ciele wydają się obce, słabe tętno z jego wnętrza stopniowo zaczyna jedynie szaleńczo pulsować.

233. [AI · name] 주체되지 않는 몸
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004105].name
   EN: Body Out of Control
   PL: Body Out of Control

234. [AI · summary] [Laceration] 1 얻음
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004105].summary
   EN: Gain 1 [Laceration]
   PL: Zyskuje 1 [Laceration]

235. [AI · desc] 공격 스킬로 적을 처치하지 못했을 때, 해당 적에게 '내가 끝내줄게…' 사용 (턴당 1회)
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004107].desc
   EN: When this unit fails to defeat an enemy using its Attack Skills, use "I'll End It for You..." on the said enemy (once per turn)
   PL: Gdy Umiejętność ataku nie pokonuje wroga, używa na nim Umiejętności „I'll End It for You...” (1 raz na turę)

236. [AI · flavor] 가죽을 꿰메기 위해서는 뾰족하기만하지 않은 굵고 튼튼한 못이 필요하댔어. 그렇게해도 뚫리지 않는다면 한번 더..!
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004107].flavor
   EN: They said I needed a thick, sturdy nail to punch through leather for sewing. If that didn't work, I just need to try again...!
   PL: Mówili, że do przeszywania skóry potrzeba gwoździa grubego i mocnego, nie tylko ostrego. Jeśli to nie przebije — spróbuję jeszcze raz…!

237. [AI · name] 가죽 봉제 못
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004107].name
   EN: Leather-sewing Nail
   PL: Leather-sewing Nail

238. [AI · desc] 이 유닛 사망 시 전투 패배
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004108].desc ; dataList[id=40004202].desc
   EN: Lose this Encounter if this unit is killed
   PL: Jeżeli ta jednostka ginie, walka jest przegrana

239. [AI · flavor] 길을 잘못 들 수는 있어도, 흐름을 거스르거나 이탈하는 것은 ‘그것’에 따라 금지되어 있다.
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004108].flavor ; dataList[id=40004202].flavor
   EN: One may get lost and wander onto the wrong path, but willful defiance or deviation from the flow are forbidden by "it."
   PL: Można zabłądzić i zbić z drogi, lecz bunt przeciw nurtowi albo jego porzucenie zakazuje „ono”.

240. [AI · name] 운명 이탈
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004108].name ; dataList[id=40004202].name
   EN: Fate Lost
   PL: Fate Lost

241. [AI · desc] 이 유닛은 자신을 메인 타겟으로 지정한 스킬의 피해만 적용되며, 그 외의 피해를 받지 않음\n\n전투에 처음 등장할 때, 전장에 [BuffetField] 생성\n\n턴 시작 시 [BuffetField] 범위 안의 대상에게 다음 효과가 적용됨\n- 아군 (자신 포함)\n· 최대 체력의 5%만큼 체력 회복\n· [Charge] 횟수 4 증가\n· [Protection] 1 부여\n· 대상 아군이 르루주 소속이면, [Enhancement] 2 부여\n· E.G.O 스킬 피해량 +50%\n\n- 적\n· [AttackDown] 3 부여\n· [DefenseDown] 3 부여\n· [BloodyMucusAlly] 2 부여
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004203].desc
   EN: This unit takes damage only from Skills mainly targeting this unit, and it takes no other damage\n\nUpon entering the Encounter for the first time, generate [BuffetField] on the field\n\nTurn Start: Targets within the [BuffetField] gain the following effects:\n- Allies (including this unit)\n  · Heal 5% HP\n  · Gain +4 [Charge] Count\n  · Gain 1 [Protection]\n  · If the affected ally is a "Le Rouge" unit, gain 2 [Enhancement]\n  · E.G.O Skills deal +50% damage\n\n- Enemies\n  · Gain 3 [AttackDown]\n  · Gain 3 [DefenseDown]\n  · Gain 2 [BloodyMucusAlly]
   PL: Ta jednostka otrzymuje obrażenia tylko od Umiejętności, których celem głównym jest ta jednostka; innych obrażeń nie otrzymuje\n\nGdy po raz pierwszy pojawia się w walce, tworzy [BuffetField] na polu walki\n\nPoczątek tury: jednostki w zasięgu [BuffetField] otrzymują następujące efekty\n- sojusznicy (licząc tę jednostkę)\n· przywraca 5% Maks. HP\n· zwiększa Licznik [Charge] o 4\n· nakłada 1 [Protection]\n· jeżeli dotknięty sojusznik należy do frakcji Le Rouge, nakłada 2 [Enhancement]\n· Umiejętności E.G.O zadają +50% obrażeń\n\n- wrogowie\n· nakłada 3 [AttackDown]\n· nakłada 3 [DefenseDown]\n· nakłada 2 [BloodyMucusAlly]

242. [AI · flavor] 붉은신은 눈앞의 것을 섭취하고 섭취한다. 그 결과 점막질의 지대가 펼쳐진다. 그것은 섭취의 결과물. 나에게서 나왔지만 내것인지 아닌지의 경계가 흐려지는 비체이자 끈적임. 이 위에서 나의 것은 맥동하고, 아닌것은 녹아내린다. 경계 밖의 것은 공포스럽기에.
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004203].flavor
   EN: In an endless feast, the Crimson God consumes and consumes; what is devoured is then digested and excreted as a field of mucus around them.\nThis is the outcome of consumption, where the distinction between self and other blurs. Is this phlegmatic discharge a part of me, or is it of another? Within this boundary, all that is mine pulsates, while all that is not disintegrates.\n\nFor I am afraid of what lies outside the periphery.
   PL: W nieustającej uczcie Karmazynowy Bóg pożera i pożera; to, co połknięte, zostaje strawione i wydalone jako pole śluzu wokół niego.\nTo owoc konsumpcji, w której granica między mną a innymi zaciera się. Czy ta flegmatyczna wydzielina jest częścią mnie, czy czegoś obcego? W tych granicach wszystko, co moje, pulsuje, a to, co nie moje — rozpada się.\n\nBo przeraża mnie to, co leży poza ich obwodem.

243. [AI · name] 르 비스쾨아브젝트(le Visqueux-Abject)
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004203].name
   EN: Le Visqueux-Abject
   PL: Le Visqueux-Abject

244. [AI · desc] 스테이지 시작시, [ChargeRouge] 위력 5 얻음\n\n턴 종료시 자신의 [ChargeRouge] 횟수가 15 이상이면, '라 노제 (la nausée)' 스킬 장착\n매 턴 시작시 [Aggro] 20 얻음
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004204].desc
   EN: Encounter Start: Gain 5 [ChargeRouge] Potency\n\nTurn End: At 15+ [ChargeRouge] Count, equip "La Nausée" Skill\nEvery Turn Start: Gain +20 [Aggro]
   PL: Początek etapu: zyskuje 5 Siły [ChargeRouge]\n\nKoniec tury: przy Liczniku [ChargeRouge] 15+, wyposaża Umiejętność „La Nausée”\nNa początku każdej tury zyskuje +20 [Aggro]

245. [AI · flavor] 유년기가 언제 끝나는지를 누가 정해주는가? 붉은 아이는 여정을 통해 성장했다. 여정의 경험을 통해 무언가가 되려하였고, 그렇게 되어가고 있다 생각했지만 그 과정은 갑작스럽게 끝났다. 유년기는 스스로 끝을 맺을수있는게 아니었다. 갑작스럽게 밖에서부터 현실이 들이밀어지며 강제적이면서도 성마르게 통보된다. 이제 끝이라고.
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004204].flavor
   EN: Who determines the childhood's end?\n\nThe crimson child matured throughout the adventure, shaped by their experiences and sketching their own future at the end of the journey—or so they thought. Their childhood came to a sudden halt, and so too did the adventure; it was never something they could've ended on their own terms.\n\nChildhood's end is a sudden, violent intrusion of reality from the world outside, more a forceful notice than a promised ritual: "You're not a child anymore."
   PL: Kto wyznacza koniec dzieciństwa?\n\nKarmazynowe dziecko dorastało podczas wyprawy, kształtowane przez doświadczenia i szkicujące własną przyszłość na jej końcu — tak przynajmniej myślało. Dzieciństwo skończyło się nagle, a wraz z nim wyprawa; nigdy nie było czymś, co można zakończyć na własnych warunkach.\n\nKoniec dzieciństwa to nagła, brutalna ingerencja rzeczywistości ze świata zewnętrznego — bardziej wymuszona nota niż obiecywany rytuał: „Nie jesteś już dzieckiem.”

246. [AI · name] 라 팽 드 랑팡스(La Fin de l'enfance)
   źródło: Passives_Assist-a1c10p2.json :: dataList[id=40004204].name
   EN: La Fin de l'Enfance
   PL: La Fin de l'Enfance

247. [AI · desc] 아군이 적을 공격하여 피해를 입히면, 해당 공격 종료시 '빈틈찌르기'로 일방 공격함 (턴 당 2회)
   źródło: Passives_Assist-a1c8p2.json :: dataList[id=40000201].desc
   EN: When an ally deals damage by striking an enemy, use the Skill 'Weakness Thrust' as an Unopposed Attack after the ally's attack ends (2 times per turn)
   PL: Gdy sojusznik zadaje obrażenia wrogowi atakiem, po zakończeniu tego ataku wykonuje atak bez oporu Umiejętnością „Weakness Thrust” (2 razy na turę)

248. [AI · name] 가척
   źródło: Passives_Assist-a1c8p2.json :: dataList[id=40000201].name
   EN: Paired Assault
   PL: Paired Assault

249. [AI · desc] 적이 자신을 제외한 아군을 공격 종료 후 공격당한 아군의 체력이 25% 미만이면, 공격자를 '가척아원'으로 일방 공격함 (전투 당 1회)
   źródło: Passives_Assist-a1c8p2.json :: dataList[id=40000202].desc
   EN: When an enemy attacks another ally, and if the allied unit has less than 25% HP after the attack, use the Skill 'Aiding Strike' as an Unopposed Attack against the attacker (once per Encounter)
   PL: Gdy wróg zaatakuje sojusznika poza tą jednostką, a po ataku HP tego sojusznika będzie niższe niż 25%, wykonuje atak bez oporu na atakującym Umiejętnością „Aiding Strike” (1 raz na walkę)

250. [AI · name] 부자
   źródło: Passives_Assist-a1c8p2.json :: dataList[id=40000202].name
   EN: Aiding Stab
   PL: Aiding Stab

251. [AI · desc] 턴 종료시 자신의 호흡 3 당, 다음 턴에 방어 레벨 증가 1 얻음 (최대 6)
   źródło: Passives_Assist-a1c8p2.json :: dataList[id=40000203].desc
   EN: Turn End: gain 1 Defense Level Up next turn for every 3 Poise on self (max 6)
   PL: Koniec tury: za każde 3 Równowagi tej jednostki zyskuje 1 Wzrost Poziomu Obrony w następnej turze (maks. 6)

252. [AI · name] 흡조
   źródło: Passives_Assist-a1c8p2.json :: dataList[id=40000203].name
   EN: Siphoning Fulfillment
   PL: Siphoning Fulfillment

253. [AI · desc] 적 처치시, 정신력이 가장 낮은 수감자 2명의 정신력 10 회복
   źródło: Passives_Assist-a1c8p2.json :: dataList[id=40000204].desc
   EN: On Kill, heal 10 SP for 2 Sinners with the least SP
   PL: Przy zabiciu wroga: odzyskuje 10 SP dla 2 Grzeszników z najniższą Poczytalnością

254. [AI · name] 고양
   źródło: Passives_Assist-a1c8p2.json :: dataList[id=40000204].name
   EN: Morale Boost
   PL: Podniesienie Moralu

255. [AI · desc] 턴 시작시 [YellowHarpoon]을 얻음 (전투당 1회)\n\n정신력이 35인 상태로 전투를 시작함\n\n턴 종료시 적의 체력이 50% 미만일 때, [YellowHarpoonSin] 얻음
   źródło: Passives_Assist-a1c9p2.json :: dataList[id=40000601].desc
   EN: Turn Start: Gain [YellowHarpoon] (once per Encounter)\n\nBegins Encounter at 35 SP\n\nTurn End: If the enemy has less than 50% HP, gain [YellowHarpoonSin]
   PL: Początek tury: zyskuje [YellowHarpoon] (1 raz na walkę)\n\nRozpoczyna walkę z 35 SP\n\nKoniec tury: jeżeli HP wroga jest niższe niż 50%, zyskuje [YellowHarpoonSin]

256. [AI · flavor] <color=#fde55d>“아니이 들어봐바! 막내 넌 그 작살을 진짜 잘 쓰고!\n그 작살은 완전 특별한거고! 넌 노란색을 노리고 있었고!\n그러니까 노란작살이 딱이지!!!”</color>
   źródło: Passives_Assist-a1c9p2.json :: dataList[id=40000601].flavor
   EN: <color=#fde55d>"Okay, hear me out. Hear me out, Baby bee!\nYou're good with harpoons, right?\nYou use a super snazzy special harpoon, right?\nAnd you're shootin' for the Yellow Color, right?\nBam! There ya have it!\n\n<b>The Yellow Harpoon</b>!!!"</color>
   PL: <color=#fde55d>„Nie, no posłuchaj! Mała, ty naprawdę świetnie władasz harpuną!\nTa harpuna jest po prostu wyjątkowa! A ty celowałaś w żółty kolor!\nWięc „Żółty Harpun” — idealnie!!!”</color>

257. [AI · name] 노란작살 (작명: 에즈라)
   źródło: Passives_Assist-a1c9p2.json :: dataList[id=40000601].name
   EN: The Yellow Harpoon (named by: Ezra)
   PL: Żółty Harpun (nazwał: Ezra)

258. [AI · desc] [BeeSting]이 있는 대상에게 합 승리시 대상의 [Vibration]을\n[VibrationBleeding]로 [Switch_Vibration]\n\n[ArtifactBeeSting]이 있는 대상에게 합 승리시 대상의 [Vibration]을 [VibrationEcho]으로 [FusionVibration]\n\n[BeeSting], [ArtifactBeeSting]이 있는 대상에게 마지막 코인 적중시 [VibrationExplosion]
   źródło: Passives_Assist-a1c9p2.json :: dataList[id=40000602].desc
   EN: On Clash Win against targets with [BeeSting], trigger [Switch_Vibration] on their [Vibration] into [VibrationBleeding]\n\nOn Clash Win against targets with [ArtifactBeeSting], trigger [FusionVibration] on their [Vibration] into [VibrationEcho]\n\nOn Hit with the final Coin against targets with both [BeeSting] and [ArtifactBeeSting], trigger [VibrationExplosion]
   PL: Przy wygranej starciu z celem z [BeeSting] uruchamia [Switch_Vibration], zamieniając [Vibration] celu na [VibrationBleeding]\n\nPrzy wygranej starciu z celem z [ArtifactBeeSting] uruchamia [FusionVibration], zamieniając [Vibration] celu na [VibrationEcho]\n\nPrzy trafieniu ostatnią Monetą celu z [BeeSting] i [ArtifactBeeSting] uruchamia [VibrationExplosion]

259. [AI · flavor] <color=#fde55d>유적 심층에서 발견되는 가장 귀한 등급의 유물.\n과거, 피범벅이 된 소년은 이 창날을 우연히 주웠고, 사용에 적합한 적성을 우연히 가지고 있었다. 우연은 무엇인가.</color>
   źródło: Passives_Assist-a1c9p2.json :: dataList[id=40000602].flavor
   EN: <color=#fde55d>A precious Relic of the highest rarity, found in the depths of the Ruins.\nIt was by mere coincidence that the young boy, blood-soaked, came to be in possession of this speartip; coincidentally, he also possessed the aptitude to wield it. \n\nWhat is coincidence, indeed?</color>
   PL: <color=#fde55d>Najwyższego stopnia relikwia, odkrywana w głębinach Ruin.\nKiedyś chłopiec ocieczony krwią podniósł ten grot przypadkiem — i przypadkiem miał predyspozycje, by go używać. Cóż to jest przypadek.</color>

260. [AI · name] 궁니르
   źródło: Passives_Assist-a1c9p2.json :: dataList[id=40000602].name
   EN: Gungnir
   PL: Gungnir

261. [AI · desc] 턴 종료 시 자신을 제외한 모든 아군이 외부 효과로 행동 불가능 상태가 되면, 다음 턴에 '홍염살 최대 감응 【열화침식】' 장착
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000701].desc
   EN: Turn End: If all allies except for this unit are immobilized due to external effects, equip 'A.B.S Max Attunement 【Degraded Corrosion】' next turn
   PL: Koniec tury: jeżeli wszyscy sojusznicy poza tą jednostką zostali unieruchomieni przez efekty zewnętrzne, w następnej turze wyposaża Umiejętność „A.B.S Max Attunement 【Degraded Corrosion】”

262. [AI · flavor] ‘전부… 역시…’
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000701].flavor
   EN: 'I knew it... Everyone...'
   PL: „Wszyscy… no tak, przeczuwałem…”

263. [AI · name] 최후의 수단
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000701].name
   EN: The Last Resort
   PL: The Last Resort

264. [AI · desc] [Combustion] 피해로 흐트러지거나 체력이 1 미만으로 감소하지 않고, 외부 효과로 행동 불가능 상태가 되지 않음\n\n[Combustion]으로 받는 피해량 -50%
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000702].desc
   EN: Damage from [Combustion] cannot Stagger this unit and does not reduce this unit's HP below 1; this unit cannot be immobilized due to external effects\n\nTake -50% damage from [Combustion]
   PL: Obrażenia od [Combustion] nie Oszołamiają tej jednostki i nie obniżają jej HP poniżej 1; ta jednostka nie może zostać unieruchomiona przez efekty zewnętrzne\n\nOtrzymuje -50% obrażeń od [Combustion]

265. [AI · name] 내화
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000702].name
   EN: Fireproof
   PL: Ognioodporność

266. [AI · desc] 스테이지 시작 시 [LvUpFireFly] 얻음\n\n자신의 체력이 70% 미만이면, 공격 적중 시 대상과 자신에게 [Combustion] 1 부여
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000703].desc
   EN: Encounter Start: Gain [LvUpFireFly]\n\nOn Hit: At less than 70% HP, apply 1 [Combustion] to target and self
   PL: Początek etapu: zyskuje [LvUpFireFly]\n\nPrzy HP niższym niż 70%, przy trafieniu atakiem nakłada 1 [Combustion] na cel i na siebie

267. [AI · name] E.G.O 감응도 증가
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000703].name
   EN: E.G.O Attunement Boost
   PL: Wzrost Dostrojenia E.G.O

268. [AI · desc] 턴 시작 시 E.G.O 장비를 착용한 아군 1명당 [AttackUp] 1 얻음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000704].desc
   EN: Turn Start: Gain 1 [AttackUp] for every ally wearing E.G.O gear
   PL: Początek tury: zyskuje 1 [AttackUp] za każdego 1 sojusznika w Sprzęcie E.G.O

269. [AI · name] E.G.O 공명도 증가
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000704].name
   EN: E.G.O Resonance Boost
   PL: E.G.O Resonance Boost

270. [AI · desc] 이 캐릭터는 최대 체력이 가장 낮은 적을 우선 공격함\n\n[Combustion]을 부여하는 공격 스킬 또는 [Combustion] 피해로 적 처치 시 정신력 10 회복 (턴당 1회)
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000705].desc
   EN: This unit prioritizes attacking enemies with the lowest max HP\n\nHeal 10 SP when killing enemies with [Combustion] damage or Attack Skills that apply [Combustion] (max once per turn)
   PL: Ta jednostka atakuje w pierwszej kolejności wrogów z najniższym Maks. HP\n\nZabijając wroga obrażeniami od [Combustion] lub Umiejętnością ataku nakładającą [Combustion], odzyskuje 10 SP (maks. 1 raz na turę)

271. [AI · name] 불에 뛰어드는 나방과 같이
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000705].name
   EN: Like a Moth to a Flame
   PL: Like a Moth to a Flame

272. [AI · desc] 호엔하임이 사망한 상태에서 이 유닛 사망 시 전투 패배
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000706].desc
   EN: Lose this Encounter if this unit is killed after Hohenheim is killed
   PL: Jeżeli ta jednostka ginie, gdy Hohenheim już nie żyje, walka jest przegrana

273. [AI · flavor] 길을 잘못 들 수는 있어도, 흐름을 거스르거나 이탈하는 것은 ‘그것’에 따라 금지되어 있다.
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000706].flavor ; dataList[id=40000806].flavor ; dataList[id=40000904].flavor ; dataList[id=40001003].flavor ; dataList[id=40001104].flavor ; dataList[id=40001208].flavor ; dataList[id=40001310].flavor
   EN: One may get lost and wander onto the wrong path, but willful defiance or deviation from the flow are forbidden by "it."
   PL: Można zabłądzić i zbić z drogi, lecz bunt przeciw nurtowi albo jego porzucenie zakazuje „ono”.

274. [AI · name] 운명 이탈
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000706].name ; dataList[id=40000806].name ; dataList[id=40000904].name ; dataList[id=40001003].name ; dataList[id=40001104].name ; dataList[id=40001208].name ; dataList[id=40001310].name
   EN: Fate Lost
   PL: Fate Lost

275. [AI · desc] 스테이지 시작 시 [LvUpHohenheimBigBird] 얻음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000801].desc
   EN: Encounter Start: Gain [LvUpHohenheimBigBird]
   PL: Początek etapu: zyskuje [LvUpHohenheimBigBird]

276. [AI · name] 역시 본사 E.G.O의 감응도에 따른 침식도는 만만치 않네
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000801].name
   EN: Can't Underestimate the HQ's E.G.O Attunement and its Corrosion
   PL: Can't Underestimate the HQ's E.G.O Attunement and its Corrosion

277. [AI · desc] 턴 시작 시 E.G.O 장비를 착용한 아군 1명당 [DefenseUp] 1 얻음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000802].desc
   EN: Turn Start: Gain 1 [DefenseUp] for every ally wearing E.G.O gear
   PL: Początek tury: zyskuje 1 [DefenseUp] za każdego 1 sojusznika w Sprzęcie E.G.O

278. [AI · flavor] 저자 호엔하임.
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000802].flavor
   EN: Written by Hohenheim.
   PL: Autorem: Hohenheim.

279. [AI · name] E.G.O 장비 숙련 매뉴얼
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000802].name
   EN: E.G.O Gear Proficiency Manual
   PL: Podręcznik Wprawy w Sprzęcie E.G.O

280. [AI · desc] 턴 시작 시 [LanternHohenheimBigBird]가 없으면, [LanternHohenheimBigBird] 1 얻음\n\n<color=#ff6000><mark=#ff000040><b><u>턴 종료 시 [LanternHohenheimBigBird]가 20이면, 다음 턴에 강력한 공격을 사용하는 적에게 [DelusionHohenheimBigBird] 부여</u></b></mark></color>
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000803].desc
   EN: Turn Start: If this unit does not have [LanternHohenheimBigBird], gain 1 [LanternHohenheimBigBird]\n\n<color=#ff6000><mark=#ff000040><b><u>Turn End: At 20 [LanternHohenheimBigBird], inflict [DelusionHohenheimBigBird] to the enemy that uses its powerful attack next turn</u></b></mark></color>
   PL: Początek tury: jeżeli ta jednostka nie ma [LanternHohenheimBigBird], zyskuje 1 [LanternHohenheimBigBird]\n\n<color=#ff6000><mark=#ff000040><b><u>Koniec tury: przy 20 [LanternHohenheimBigBird] nakłada [DelusionHohenheimBigBird] na wroga, który w następnej turze użyje potężnego ataku</u></b></mark></color>

281. [AI · name] 검은 숲에서 길을 잃었을 때 함부로 빛을 따라가지는 말아야 한다는 건가
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000803].name
   EN: Don't Blindly Follow the Light when Lost in the Black Forest
   PL: Don't Blindly Follow the Light when Lost in the Black Forest

282. [AI · desc] 이 캐릭터는 속도 최댓값이 가장 높은 적을 우선 공격함\n\n스킬 지정 시 속도에 관계 없이 공격 대상을 자신으로 변경할 수 있음 (집중 전투 전용)
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000804].desc
   EN: This unit prioritizes attacking the enemy with the fastest Max Speed\n\nWhen chaining Skills, this unit can draw enemies' attack toward self regardless of Speed (Focused Encounters only)
   PL: Ta jednostka atakuje w pierwszej kolejności wroga z najwyższą Maks. Szybkością\n\nPrzy łańcuchowaniu Umiejętności może przyciągnąć atak wrogów na siebie niezależnie od Szybkości (tylko w walkach skupionych)

283. [AI · name] 현혹의 램프
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000804].name
   EN: Dazzling Lamp
   PL: Olśniewająca Lampa

284. [AI · desc] 턴 시작 시 자신을 제외한 속도가 가장 낮은 아군 1명에게 다음 턴에 [Agility] (자신의 [Binding] / 2) 부여 (최대 2. 소수점 버림[TabExplain])\n\n모든 아군 중에서 자신이 속도가 가장 낮으면, 기본 공격 스킬로 가하는 피해량 +10%\n- 자신의 속도가 1이면, 대신 피해량 +20%
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000805].desc
   EN: Turn Start: Apply ([Binding] on self /2) [Agility] to the ally (excluding this unit) with the slowest Speed next turn (max 2, rounded down)\n\nIf this unit has the slowest Speed, deal +10% damage with Base Attack Skills\n- If this unit's Speed is 1, deal +20% damage instead
   PL: Początek tury: nakłada w następnej turze na 1 sojusznika (poza nią) z najniższą Szybkością [Agility] w wysokości ([Binding] tej jednostki / 2) (maks. 2, zaokrąglone w dół[TabExplain])\n\nJeżeli ta jednostka ma najniższą Szybkość wśród sojuszników, podstawowe ataki zadają +10% obrażeń\n- przy Szybkości 1 tej jednostki zamiast tego +20% obrażeń

285. [AI · name] 이 눈으로 검은 숲 전체를 지켜봐 왔다는군
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000805].name
   EN: Its Eyes Have Watched Over the Entire Black Forest
   PL: Its Eyes Have Watched Over the Entire Black Forest

286. [AI · desc] 알리사가 사망한 상태에서 이 유닛 사망 시 전투 패배
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000806].desc
   EN: Lose this Encounter if this unit is killed after Alyssa is killed
   PL: Jeżeli ta jednostka ginie, gdy Alyssa już nie żyje, walka jest przegrana

287. [AI · desc] 스테이지 시작시, [YellowHarpoon]을 얻음\n\n턴 시작시 중지 아비의 [ReinforcedTattooSpider]이 2이고 자신의 정신력이 0 이상이면, [YellowHarpoonSin]을 얻음\n\n자신의 정신력이 0 미만이면, [YellowHarpoonSin] 제거
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000901].desc
   EN: Encounter Start: Gain [YellowHarpoon]\n\nTurn Start: If this unit has 0+ SP and The Middle Nursefather has 2 [ReinforcedTattooSpider], gain [YellowHarpoonSin]\n\nAt less than 0 SP, lose [YellowHarpoonSin]
   PL: Początek etapu: zyskuje [YellowHarpoon]\n\nPoczątek tury: jeżeli ta jednostka ma 0+ SP, a Ojciec Środkowego ma 2 [ReinforcedTattooSpider], zyskuje [YellowHarpoonSin]\n\nPrzy SP niższym niż 0 traci [YellowHarpoonSin]

288. [AI · flavor] <color=#fde55d>“아니이 들어봐바! 막내 넌 그 작살을 진짜 잘 쓰고!\n그 작살은 완전 특별한거고! 넌 노란색을 노리고 있었고!\n그러니까 노란작살이 딱이지!!!”</color>
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000901].flavor
   EN: <color=#fde55d>"Okay, hear me out. Hear me out, Baby bee!\nYou're good with harpoons, right?\nYou use a super snazzy special harpoon, right?\nAnd you're shootin' for the Yellow Color, right?\nBam! There ya have it!\n\n<b>The Yellow Harpoon</b>!!!"</color>
   PL: <color=#fde55d>„Nie, no posłuchaj! Mała, ty naprawdę świetnie władasz harpuną!\nTa harpuna jest po prostu wyjątkowa! A ty celowałaś w żółty kolor!\nWięc „Żółty Harpun” — idealnie!!!”</color>

289. [AI · name] 노란작살 (작명: 에즈라)
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000901].name
   EN: The Yellow Harpoon (named by: Ezra)
   PL: Żółty Harpun (nazwał: Ezra)

290. [AI · desc] 모제스가 ‘붉은 숨을 깊게 들이마신다.’를 장착한 턴에 [YellowHarpoonSin]을 얻고 이후 제거하지 않음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000902].desc
   EN: In the turn Moses equips 'Inhale Deep the Red Breath', this unit gains [YellowHarpoonSin] permanently
   PL: W turze, w której Moses wyposaża „Inhale Deep the Red Breath”, ta jednostka zyskuje [YellowHarpoonSin] — i już go nie traci

291. [AI · name] 뒤틀림 탐정 사무소의 말벌
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000902].name
   EN: The Wasp of the Distortion Detective Office
   PL: The Wasp of the Distortion Detective Office

292. [AI · desc] 이 유닛 사망 시 전투 패배
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40000904].desc ; dataList[id=40001003].desc ; dataList[id=40001104].desc ; dataList[id=40001208].desc ; dataList[id=40001310].desc
   EN: Lose this Encounter if this unit is killed
   PL: Jeżeli ta jednostka ginie, walka jest przegrana

293. [AI · desc] 스테이지 시작시, [MosesWarPTSD]을 얻음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001001].desc
   EN: Encounter Start: Gain [MosesWarPTSD]
   PL: Początek etapu: zyskuje [MosesWarPTSD]

294. [AI · name] 깊은 사색
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001001].name
   EN: Deep Contemplation
   PL: Deep Contemplation

295. [AI · desc] 중지 아비가 레바테인 보유 시 [MosesSin]를 얻고,\n‘붉은 숨을 깊게 들이마신다.’를 매 턴 사용함\n\n[MosesRedBreathCharge]을 보유 중이면, 패닉 상태가 되지 않음\n\n<color=#ff6000><mark color=#ff000040><b><u>턴 종료시 자신의 [MosesRedBreathCharge]이 3이면, 강력한 스킬을 사용함</color></mark></b></u>
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001002].desc
   EN: If the Middle Nursefather has Lævateinn, this unit gains [MosesSin] and uses 'Inhale Deep the Red Breath' every turn\n\nIf this unit has [MosesRedBreathCharge], becomes immune to Panic\n\n<color=#ff6000><mark color=#ff000040><b><u>Turn End: At 3 [MosesRedBreathCharge], use a powerful Skill</color></mark></b></u>
   PL: Gdy Ojciec Środkowego ma Lævateinn, ta jednostka zyskuje [MosesSin] i każdej tury używa „Inhale Deep the Red Breath”\n\nJeżeli ta jednostka ma [MosesRedBreathCharge], nie przechodzi w Panikę\n\n<color=#ff6000><mark color=#ff000040><b><u>Koniec tury: przy 3 [MosesRedBreathCharge] używa potężnej Umiejętności</u></b></mark></color>

296. [AI · flavor] 물리력을 이루는 모든 것을 한 점에 모으고 쌓아 만들어 낸, 적층된 원기둥을 다른 한 점으로 밀어낸다.
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001002].flavor
   EN: Concentrate into a single point all that constitutes the physical force and stack the layers into a cylindrical pillar—then expel it toward another single point.
   PL: Skupia w jednym punkcie wszystko, co tworzy siłę fizyczną, i nakłada warstwa po warstwie, formując walcowaty słup — po czym wystrzeliwuje go ku drugiemu punktowi.

297. [AI · name] 붉은 점
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001002].name
   EN: Crimson Point
   PL: Crimson Point

298. [AI · desc] 스테이지 시작시 [DimensionalBagEzraA]을 1 얻음\n\n현재 사용하는 공방 무기 스킬을 1회 이상 사용했으면, 다음 턴에 공방 무기를 교체함\n\n사용 공방 무기\n- 알라스 공방 장갑\n- 네스터 공방 망치\n- 스크류 아틀리에제 드릴 망치\n- 나미르 공방 건틀릿
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001101].desc
   EN: Encounter Start: Gain 1 [DimensionalBagEzraA]\n\nIf this unit used the current Workshop weapon more than once, switch weapons the next turn\n\nList of weapons:\n- Allas Workshop Gloves\n- Nester Workshop Hammer\n- Screw Atelier Drill Hammer\n- Namir Workshop Gauntlets
   PL: Początek etapu: zyskuje 1 [DimensionalBagEzraA]\n\nJeżeli ta jednostka użyła aktualnej broni warsztatowej co najmniej 1 raz, w następnej turze wymienia broń warsztatową\n\nLista broni warsztatowej:\n- Allas Workshop Gloves\n- Nester Workshop Hammer\n- Screw Atelier Drill Hammer\n- Namir Workshop Gauntlets

299. [AI · name] 차원가방 [에즈라]
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001101].name
   EN: Dimensional Bag [Ezra]
   PL: Dimensional Bag [Ezra]

300. [AI · desc] 모제스가 ‘붉은 숨을 깊게 들이마신다.’를 장착한 턴부터\n유리아 공방 - 특제 수제작 골든 리트리버 전용 도끼만 사용함\n\n모제스가 ‘붉은 숨을 깊게 들이마신다.’를 장착한 턴부터 [MiddleFingerEzraSin]를 얻음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001102].desc
   EN: This unit's weapon rotation is fixed to 'YuRia Atelier Special Handmade Golden Retriever-Exclusive Axe' starting from the turn Moses equips 'Inhale Deep the Red Breath'\n\nThis unit gains [MiddleFingerEzraSin] starting from the turn Moses equips 'Inhale Deep the Red Breath'
   PL: Od tury, w której Moses wyposaża „Inhale Deep the Red Breath”,\nta jednostka używa wyłącznie broni „YuRia Atelier Special Handmade Golden Retriever-Exclusive Axe”\n\nOd tury, w której Moses wyposaża „Inhale Deep the Red Breath”, ta jednostka zyskuje [MiddleFingerEzraSin]

301. [AI · flavor] “그때 그 혈귀가 있던 호텔에서의 일, 갑자기 생각나지 않아요? 대박이었는데.”
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001102].flavor
   EN: "Remember that case in that hotel with the Bloodfiend? Man, that was sick."
   PL: „Nie pamiętasz tej sprawy w hotelu z Krwiożercą? To było mocne.”

302. [AI · name] 탐정..! 아니.. 팀장님 저희만 믿으세요!
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001102].name
   EN: Detecti—I mean, Team Leader! We've Got Your Back!
   PL: Detecti—I mean, Team Leader! We've Got Your Back!

303. [AI · desc] 턴 종료 시 체력이 최대 체력의 50% 이상인 적에게 다음 턴에 [Binding] 3 부여\n<color=#ff6000><mark=#ff000040><b><u>자신에게 공격 스킬을 사용하려는 적이 [Reduction] 1 얻음</u></b></mark></color>
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001201].desc
   EN: Turn End: Inflict 3 [Binding] next turn against enemies with 50% or more HP\n<color=#ff6000><mark=#ff000040><b><u>Enemies that are about to use Attack Skills against this unit gain 1 [Reduction]</u></b></mark></color>
   PL: Koniec tury: nakłada 3 [Binding] na wrogów z 50%+ Maks. HP na następną turę\n<color=#ff6000><mark=#ff000040><b><u>Wrogowie, którzy mają użyć Umiejętności ataku na tej jednostce, zyskują 1 [Reduction]</u></b></mark></color>

304. [AI · name] 붉은시선
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001201].name
   EN: The Red Gaze
   PL: Czerwone Spojrzenie

305. [AI · desc] 글라디우스 스킬 적중시 [AaCfPcBiv2] 1 부여
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001202].desc
   EN: Inflict 1 [AaCfPcBiv2] On Hit with a Gladius Skill
   PL: Przy trafieniu Umiejętnością Gladius nakłada 1 [AaCfPcBiv2]

306. [AI · name] 초고열 글라디우스
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001202].name
   EN: White-hot Gladius
   PL: Rozżarzony Gladius

307. [AI · desc] 스킬 사용시 최대 체력의 3%만큼 고정 피해를 받음(해당 효과로 사망하지 않음)\n스킬 적중시, 입힌 체력 피해량의 10% 만큼 체력 회복
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001203].desc
   EN: On Skill Use: Take 3% of max HP as fixed damage (this damage cannot kill this unit).\nOn Hit with a Skill: Heal 10% of HP damage dealt
   PL: Przy użyciu Umiejętności: otrzymuje 3% Maks. HP jako stałe obrażenia (nie zabijają tej jednostki)\nPrzy trafieniu Umiejętnością: przywraca HP równe 10% zadanych obrażeń

308. [AI · name] 피눈물
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001203].name
   EN: Bloody Tears
   PL: Krwawe Łzy

309. [AI · desc] 매 턴마다 자신을 포함한 모든 아군이 보호막을 얻음.
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001204].desc
   EN: Every turn, all allies, including this unit, gains Shield HP
   PL: W każdej turze wszyscy sojusznicy, licząc tę jednostkę, zyskują Tarczę.

310. [AI · name] 피의 장막
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001204].name
   EN: Blood Barrier
   PL: Krwawa Bariera

311. [AI · desc] ‘엄지 아비 - 발렌치나’가 [ObsessionAndGreed]를 보유하면, 다음 턴에 [VergiliusSin]을 얻음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001205].desc
   EN: When 'The Thumb Nursefather - Valencina' has [ObsessionAndGreed], this unit gains [VergiliusSin] next turn
   PL: Gdy „Ojciec Kciuka - Valencina” ma [ObsessionAndGreed], ta jednostka zyskuje [VergiliusSin] w następnej turze

312. [AI · name] 신(心) - 붉은시선
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001205].name ; dataList[id=40001401].name
   EN: Shin (心) - The Red Gaze
   PL: Shin (心) - Czerwone Spojrzenie

313. [AI · desc] 개화[TabExplain] E.G.O::라바크롬 상귀니스 상태가 되며, 다음 효과 적용\n- 매턴마다 신속 3 얻음\n- [Laceration] 피해를 받지 않음\n- E.G.O 발현 스킬들을 사용할 수 있음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001206].desc
   EN: Enter Effloresced[TabExplain] E.G.O::Lavacrum Sanguinis state, and gain the following effects:\n- Gain 3 Haste every turn\n- Become immune to [Laceration] damage\n- Unlocks E.G.O Manifestation Skills
   PL: Przechodzi w stan Effloresced[TabExplain] E.G.O::Lavacrum Sanguinis i zyskuje następujące efekty:\n- zyskuje 3 Pośpiechu co turę\n- nie otrzymuje obrażeń od [Laceration]\n- odblokowuje Umiejętności Wyzwolenia E.G.O

314. [AI · name] 개화 E.G.O::라바크롬 상귀니스
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001206].name
   EN: Effloresced E.G.O::Lavacrum Sanguinis
   PL: Effloresced E.G.O::Lavacrum Sanguinis

315. [AI · desc] 단테의 지휘에 호응하여, 자신의 스킬 타겟을 변경
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001209].desc
   EN: Observes Dante's command and adjusts his Skills' targets accordingly
   PL: Słucha komend Dantego i odpowiednio dostosowuje cele swoich Umiejętności

316. [AI · flavor] ‘흐름을 따라…’
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001209].flavor
   EN: 'Following the flow...'
   PL: „Podążam za nurtem…”

317. [AI · name] 길잡이
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001209].name
   EN: The Guide
   PL: Przewodnik

318. [AI · desc] [Burst] 위력, 횟수를 부여하는 스킬 사용 시 대상의 [Burst]이 20 미만이면, 공격 적중 시 대상의 [Burst] 횟수를 소모하지 않음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001301].desc
   EN: Targets with less than 20 [Burst] do not lose [Burst] Count when this unit hits them with Skills that inflict [Burst] Potency or Count
   PL: Cele z mniej niż 20 [Burst] nie tracą Licznika [Burst], gdy ta jednostka trafia ich Umiejętnościami nakładającymi Moc lub Licznik [Burst]

319. [AI · flavor] 제2차 연기전쟁에서는 게릴라 부대의 성과가 중요했다.\n그중에서도 작전 지역에 강하하여 전장의 판도를 바꾸는 공수부대들은 전쟁 내내 두려움의 대상이었다.\n그들은 날개의 기술 등을 이용해 저마다의 방식으로 예고 없이 나타나 전투를 수행했고, 목표를 달성하는 즉시 홀연히 자취를 감추었다.\n그러한 공수부대들 가운데서도 ‘아브락사스의 전차’는 악명 높은 ‘101문의 낙하자들’, ‘차원 유랑단’과 나란히 경외와 공포를 불러일으키는 존재 중 하나였다.
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001301].flavor
   EN: Guerrilla warfare played an important role during the Second Smoke War.\nThe most feared among the undertakers of these ambushes were none other than the airborne forces that descended directly upon the combat zone and turned the tide of the battle unexpectedly.\nThese airborne soldiers would appear out of nowhere by utilizing technologies such as Singularities of the Wings—they would carry out their mission immediately, and once their objectives were accomplished, they would disappear without a trace.\n"The Abraxas Chariot" was one of the groups that inspired the most dread in the War alongside those airborne forces such as "Descenders of 101 Doors" and "The Dimension Roamers."
   PL: W Drugiej Wojnie Dymów kluczową rolę odgrywały oddziały partyzanckie.\nNajwiększą postrachem były jednostki powietrznodesantowe, zrzucane wprost na teren operacji, które nieoczekiwianie odmieniały losy bitwy.\nDzięki technologiom takim jak Singularities of the Wings pojawiały się bez ostrzeżenia, natychmiast wykonywały zadanie, a po jego osiągnięciu znikwały bez śladu.\nSpośród nich „Abraxas Chariot” — obok „Descenders of 101 Doors” i „The Dimension Roamers” — należało do tych, które budziły najwięcej trwogi.

320. [AI · name] 공수특전단 - 아브락사스의 전차
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001301].name
   EN: Special Airborne Operations Force - Abraxas Chariot
   PL: Special Airborne Operations Force - Abraxas Chariot

321. [AI · desc] <기계 융화 생명체>와 <뒤틀림>에게 가하는 피해량 +40%\n\n적 처치 시 자신을 제외한 모든 아군의 정신력 20 회복 (턴당 1회)
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001302].desc
   EN: Deal +40% damage to <Mechanical Amalgam> and <Distortion>\n\nOn Kill, all other allies heal 20 SP (once per turn)
   PL: Zadaje +40% obrażeń <Mechanical Amalgam> i <Distortion>\n\nPrzy zabiciu wroga wszyscy sojusznicy poza tą jednostką odzyskują 20 SP (1 raz na turę)

322. [AI · flavor] 2차 연기전쟁은 인간과 인간으로 보이지 않는 인간들의 싸움이었다.
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001302].flavor
   EN: The Second Smoke War was a conflict between humans and humans who no longer looked the part.
   PL: Druga Wojna Dymów była konfliktem między ludźmi a ludźmi, którzy już nie wyglądali jak ludzie.

323. [AI · name] 의체 해체
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001302].name
   EN: Dismantle Prosthesis
   PL: Dismantle Prosthesis

324. [AI · desc] 공격 종료 시 대상의 긍정적인 효과를 1개 해제하고 [Burst] 4 부여 (턴당 1회)\n\n턴 종료 시 자신의 부정적인 효과를 1개 해제하고 [Breath] 5 얻고 [Breath] 횟수 2 증가
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001304].desc
   EN: Attack End: Remove 1 beneficial effect from target and inflict 4 [Burst] (once per turn)\n\nTurn End: Remove 1 negative effect from self and gain 5 [Breath] and +2 [Breath] Count
   PL: Koniec ataku: usuwa 1 pozytywny efekt celu i nakłada 4 [Burst] (1 raz na turę)\n\nKoniec tury: usuwa 1 negatywny efekt z siebie, zyskuje 5 [Breath] i zwiększa Licznik [Breath] o 2

325. [AI · flavor] 이름 모를 할버드와 바스타드 소드를 든 청년은 칙칙한 녹색 코트를 걸친 채 적진을 누비다 사라졌다. \n그렇기에 누군가에겐 초록공포, 누군가에겐 초록구원이라 불리었다.
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001304].flavor
   EN: Wielding a nameless halberd and a bastard sword, the young man, clad in a dull green coat, would ravage through the enemy lines before vanishing without a trace once he was done.\nSome called him the Green Damnation, while others called him the Green Deliverance.
   PL: Młodzieniec z bezimiennym halbardem i bastardowym mieczem, otulony przygaszonym zielonym płaszczem, szarpał linie wroga, po czym znikał bez śladu.\nJedni nazywali go Zielonym Potępieniem, inni Zielonym Ocaleniem.

326. [AI · name] 할버드와 바스타드 소드
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001304].name
   EN: Halberd and Bastard Sword
   PL: Halberd and Bastard Sword

327. [AI · desc] 턴 시작 시 [WillAwakenSinclair] 얻음 (전투당 1회)
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001306].desc
   EN: Turn Start: Gain [WillAwakenSinclair] (once per Encounter)
   PL: Początek tury: zyskuje [WillAwakenSinclair] (1 raz na walkę)

328. [AI · name] 신(心) - 어느 싱클레어
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001306].name
   EN: Shin (心) - A Certain Sinclair
   PL: Shin (心) - Pewien Sinclair

329. [AI · desc] 자신을 포함한 아군이 스킬 사용 시 획득하는 E.G.O 자원 수 +1\n\n턴 종료 시 자신을 제외한 수감자 1명당, 자신의 정신력을 6 회복함
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001307].desc
   EN: All allies, including this unit, gain 1 more E.G.O resource when using Skills\n\nTurn End: Heal 6 SP for every other Sinner present in the Encounter
   PL: Wszyscy sojusznicy, licząc tę jednostkę, zyskują przy użyciu Umiejętności 1 zasób E.G.O więcej\n\nKoniec tury: odzyskuje 6 SP za każdego 1 Grzesznika poza tą jednostką

330. [AI · name] 표지 - 미래현현
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001307].name
   EN: Sign - Manifestation of the Future
   PL: Znak - Manifestacja Przyszłości

331. [AI · desc] 최대 체력이 1000 이상인 적 사망 시 [SignAwakenSinclair], [LimitedAwakenSinclair] 얻음 (전투당 1회)\n- 이후 오만, 분노, 질투 속성 스킬 사용 시 [SuperCoin]으로 변경됨
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001308].desc
   EN: Gain [SignAwakenSinclair] and [LimitedAwakenSinclair] when an enemy with 1,000+ max HP is killed (once per Encounter)\n- Afterward, convert all Coins into [SuperCoin]s when this unit uses Pride, Wrath, Envy Skills
   PL: Zabijając wroga z Maks. HP 1000+, zyskuje [SignAwakenSinclair] i [LimitedAwakenSinclair] (1 raz na walkę)\n- potem, używając Umiejętności o Afiniczności Pychy, Gniewu lub Zawiści, zamienia wszystkie Monety na [SuperCoin]

332. [AI · name] 내면에 귀를 기울이고 그 소리의 표상을 붙잡는다면…
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001308].name
   EN: Lend My Ear to the Inner Self, Hold onto the Representation of its Voice...
   PL: Lend My Ear to the Inner Self, Hold onto the Representation of its Voice...

333. [AI · desc] 외부 효과로 정신력 피해를 받지 않고, 행동 불가능 상태가 되지 않음\n\n턴 종료 전 아군이 외부 효과로 행동 불가능 상태가 되면, ‘연기[TabExplain] 거두기’ 사용
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001309].desc
   EN: This unit does not take SP damage due to external effects and cannot become immobilized\n\nIf an ally becomes immobilized due to external effects before Turn End, use 'Abate the Smoke[TabExplain]'
   PL: Nie otrzymuje obrażeń SP od efektów zewnętrznych i nie może zostać unieruchomiona\n\nJeżeli przed końcem tury sojusznik zostanie unieruchomiony przez efekty zewnętrzne, używa „Abate the Smoke[TabExplain]”

334. [AI · flavor] 제2차 전쟁의 연기는 1차 전쟁 당시의 연기와 본질적으로 다르지 않았다.\n연기는 정신에 침투해, 이성을 흐릿하게 만든다.\n이를 숨쉬듯 자연스럽게 일상으로 받아들일 수 있어야만, 연기전쟁에서 살아남을 수 있다.
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001309].flavor
   EN: The Smoke of the Second War was no different in nature from that of the First—it invaded the mind and clouded the judgement of the victim.\nSurvival was reserved only for those who learned to accept the Smoke as part of their daily lives.
   PL: Dym Drugiej Wojny nie różnił się istotnie od dymu z czasów Pierwszej — wdzierał się w umysł i zacierał osąd.\nPrzetrwać w Wojnie Dymów mógł tylko ten, kto nauczył się przyjmować dym jako część codzienności, tak naturalnie jak oddech.

335. [AI · name] 연기 버티기
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001309].name
   EN: Withstand the Smoke
   PL: Withstand the Smoke

336. [AI · desc] 스테이지 시작 시 [VergiliusSin]을 얻음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001401].desc
   EN: Encounter Start: Gain [VergiliusSin]
   PL: Początek etapu: zyskuje [VergiliusSin]

337. [AI · desc] 턴 시작 시, 현재 턴 수만큼 [CutbondRyoshu] 얻음\n자신의 코인이 사용될 때마다 [CutbondRyoshu] 1 얻음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001501].desc
   EN: Turn Start: Gain [CutbondRyoshu] equal to current turn count\nGain 1 [CutbondRyoshu] for every use of this unit's Coin
   PL: Początek tury: zyskuje [CutbondRyoshu] równy liczbie bieżącej tury\nZyskuje 1 [CutbondRyoshu] za każde użycie Monety tej jednostki

338. [AI · flavor] ‘내가 아라야를 이미 거미집 밖으로 피신시킨 것처럼 보여야만 한다.’\n\n‘아라야를 찾으러 따라오는 아비들을 처리하기 위해, 칼부림을 벌인 것처럼 보이게 한다.’
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001501].flavor
   EN: 'I must make it look as though Araya is already safely out of the House of Spiders.'\n\n'I'll stage it by raising this blade against the Nursefathers—that should sell the story that I am trying to stop them from going after Araya.'
   PL: „Muszę wyglądać, jakbym już uratował Arayę i wyniósł ją z Domu Pajęczyn.”\n\n„Ustawiam scenę: rąbam Ojców, którzy tropią Arayę — jakbym próbował ich powstrzymać.”

339. [AI · name] 무아몽중 [無我夢中]
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001501].name
   EN: Wading Through a Dream, the Self Nowhere to be Found [無我夢中]
   PL: Wading Through a Dream, the Self Nowhere to be Found [無我夢中]

340. [AI · desc] 스테이지 시작 시, [HeavenlyKillerStar]을 얻고 정신력이 -44로 고정됨\n\n침잠 효과를 포함하여 정신력 피해를 받을 때, 대신 그 수치의 3배만큼 체력 피해를 입음
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001502].desc
   EN: Encounter Start: Gain [HeavenlyKillerStar] and fix SP at -44\n\nWhen taking SP damage including effects caused by Sinking, take (SP damage x 3) HP damage instead
   PL: Początek etapu: zyskuje [HeavenlyKillerStar], a jej SP zostaje zamrożone na -44\n\nOtrzymując obrażenia SP (w tym efekty wynikające z Zatonięcia), zamiast tego otrzymuje 3-krotność tej wartości jako obrażenia HP

341. [AI · flavor] ‘아비들의 힘과 지독함은 내가 가장 잘 안다.’\n\n‘그자들을 속이기 위해선 필사적으로 연기해야 한다.’\n\n‘아비들 하나하나에 맞춰, 어떤 식으로 상대할지, 어떻게 칼을 맞댈지.’\n\n‘정신을 놓는 와중에도 머릿속에서 수없이 그려낸다.’
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001502].flavor
   EN: 'I know better than anyone how strong and tenacious the Nursefathers are.'\n\n'If I am to deceive them, I'll need to stage a desperate act with everything at my disposal.'\n\n'Plan how I'll take on each of them—how their swords will clash with mine.'\n\n'I may lose control over my own mind, but I <i>will</i> make sure to run the picture through my head over and over.'
   PL: „Lepiej niż ktokolwiek znam siłę i zacietrzewienie Ojców.”\n\n„By ich oszukać, muszę zagrać rozpaczliwie, ze wszystkim, co mam.”\n\n„Rozkładam każdą z nich: jak z nią walczyć, jak krzyżować ze mną ostrza.”\n\n„Nawet gdy umysł mi odpływa, bez końca przewijam obraz w głowie.”

342. [AI · name] 아비규환 [阿鼻叫喚]
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001502].name
   EN: Like the Naraka of Avīci and Raurava [阿鼻叫喚]
   PL: Like the Naraka of Avīci and Raurava [阿鼻叫喚]

343. [AI · desc] 공격 적중 시, [CutoffRyoshu] 1 부여\n- 턴 시작 시 자신의 [CutbondRyoshu] 10당 [CutoffRyoshu] 부여값 +1 (최대 4)\n\n피격 시, 피해량이 (대상의 [CutoffRyoshu] + 자신의 [CutbondRyoshu])%만큼 감소 (최대 90%)\n\n모든 스킬 공격이 종료되었을 때 [CutoffRyoshu] 100을 보유한 적이 있으면, 대상에게 강력한 스킬을 사용
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001503].desc
   EN: On Hit, inflict 1 [CutoffRyoshu]\n- Turn Start: Inflict 1 more [CutoffRyoshu] for every 10 [CutbondRyoshu] on self (max 4)\n\nWhen hit, take -([CutbondRyoshu] on self + [CutoffRyoshu] on target)% damage (max 90%)\n\nIf there is an enemy that has 100 [CutoffRyoshu] after this unit finishes all attacks with its Skills, use a powerful Skill on target
   PL: Przy trafieniu atakiem nakłada 1 [CutoffRyoshu]\n- początek tury: za każde 10 [CutbondRyoshu] tej jednostki nakłada o 1 więcej [CutoffRyoshu] (maks. 4)\n\nPo otrzymaniu obrażeń ich wartość spada o ([CutbondRyoshu] tej jednostki + [CutoffRyoshu] celu)% (maks. 90%)\n\nJeżeli po zakończeniu wszystkich ataków Umiejętnościami istnieje wróg z 100 [CutoffRyoshu], używa na nim potężnej Umiejętności

344. [AI · flavor] ‘아비들을 죽일 수는 없겠지만, 발을 묶어두고 잠시 무력화시킬 수는 있겠지.’\n\n‘그러고 나서.’\n\n‘나가서’\n\n‘강해져서 돌아가야 한다.’\n\n‘나보다 강한 누군가를 내 편으로 만들든, 수를 늘리든, 아비들을 확실히 없앨 수 있을 수단을 준비해야 한다.’
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001503].flavor
   EN: 'I'm not strong enough to kill the Nursefathers—this I know. But I can still incapacitate and hold them back, if only for a little while.'\n\n'And then...'\n\n'And then, I'll leave...'\n\n'I'll leave and come back stronger.'\n\n'Secure the help of someone stronger than me, or gain more allies... Either way, I must come back with a guaranteed means of dealing with them once and for all.'
   PL: „Nie zabiję Ojców — to wiem. Ale mogę ich na chwilę unieruchomić i powstrzymać.”\n\n„A potem.”\n\n„Wyjdę.”\n\n„I wrócę silniejszy.”\n\n„Zdobędę kogoś silniejszego ode mnie albo powiększę swoją stronę — muszę wrócić ze środkiem, który na pewno położy im kres.”

345. [AI · name] 지리멸렬 [支離滅裂]
   źródło: Passives_Assist-a1c9p3.json :: dataList[id=40001503].name
   EN: Severed and Torn until Even the Form is Undone [支離滅裂]
   PL: Severed and Torn until Even the Form is Undone [支離滅裂]

346. [AI · desc] 스테이지 시작 시 [AengduNewArm] 얻음\n\n자신을 제외한 현재 체력이 최대 체력의 50% 미만인 아군이 있다면, [SupportProtect] 1 얻음 (턴당 1회)
   źródło: Passives_Assist-exme.json :: dataList[id=40003801].desc
   EN: Encounter Start: Gain [AengduNewArm]\n\nIf there is an ally at less than 50% HP on the field excluding this unit, gain 1 [SupportProtect] (once per turn)
   PL: Początek etapu: zyskuje [AengduNewArm]\n\nJeżeli na polu jest sojusznik (poza tą jednostką) z HP niższym niż 50% Maks. HP, zyskuje 1 [SupportProtect] (1 raz na turę)

347. [AI · flavor] “겉으로는 다른 둥지나 뒷골목에서 볼 수 있는 의체와 다를 바 없어 보이지만… 림버스 컴퍼니만의 기술이 들어갔다고 하네요. 림버스 컴퍼니만의 기술이라, 그게 뭘까요?”\n“이 시제품은 LCD 부서를 주축으로 만들어졌으니 당연히 뒤틀림의 힘과 연관되었을 것 같은데... 아. 저는 운반 업무를 맡았을 뿐이라, 잘 알진 못합니다. 어디까지나 추측이죠. 아무튼 평범한 신체 강화용 의체는 아닐 겁니다.”
   źródło: Passives_Assist-exme.json :: dataList[id=40003801].flavor
   EN: "On the outside, it looks no different from prostheses you might find in other Nests or Backstreets... But apparently, this particular prosthetic limb has been created using technology unique to Limbus Company. I wonder what that could be..."\n\n"Since the development of this prototype was led by the LCD Department, I would assume it has something to do with the power of Distortions... Oh, that's not to say that I have any certainty regarding the matter—I was only in charge of transporting it, you see. It's just a simple speculation, really. In any case, I doubt this is your average prosthetic limb meant for body enhancement."
   PL: „Z zewnątrz wygląda jak każda inna proteza z innych Gniazd czy Zaułków… Podobno jednak użyto w niej technologii unikatowej dla Limbus Company. Cóż to może być…”\n\n„Skoro rozwój tego prototypu nadawał Departament LCD, pewnie ma coś wspólnego z mocą Zniekształceń… O, nie, nie mam pewności — ja tylko odpowiadałem za transport. To tylko domysły. Zresztą na pewno nie jest to zwykła proteza do wzmacniania ciała.”

348. [AI · name] 림버스 컴퍼니 제작 특수 의체 시제품 mk5 - 도깨비팔
   źródło: Passives_Assist-exme.json :: dataList[id=40003801].name
   EN: Limbus Company Specialized Custom Prosthetic Prototype mk5 - Dokkaebi Arms
   PL: Specjalna Prototypowa Proteza mk5 Limbus Company - Ramię Dokkaebi

349. [AI · summary] [SupportProtect] 얻음
   źródło: Passives_Assist-exme.json :: dataList[id=40003801].summary
   EN: Gain [SupportProtect]
   PL: Zyskuje [SupportProtect]

350. [AI · desc] 스킬 종료 시 [Breath] 3당, [WindBlade] 1 얻음 (최대 5, 턴당 2회)\n\n기본 공격 스킬 종료 시 [WindBlade]이 15 이상이면, 적에게 ‘상전 청린화’ 발동 (턴당 1회)\n\n수비 스킬 합 패배 시 [Agility]이 3 이상이면, 수비 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않으며, 피격후 적에게 ‘골단’ 발동 (턴당 2회, 강제 흐트러짐 제외)
   źródło: Passives_Assist-exme.json :: dataList[id=40003802].desc
   EN: Skill End: Gain 1 [WindBlade] for every 3 [Breath] (max 5, 2 times per turn)\n\nOn Base Attack Skill End: At 15+ [WindBlade], activate "Even the Balance - Lucent Rippling Flame" on the enemy (once per turn)\n\nOn Defense Skill Clash Lose, if this unit has 3+ [Agility], this unit cannot be Staggered from taking damage until Defense Skill End, and activate "To Claim Their Bones" against the enemy after being hit (2 times per turn, excluding forced Staggers)
   PL: Koniec Umiejętności: zyskuje 1 [WindBlade] za każde 3 [Breath] (maks. 5, 2 razy na turę)\n\nKoniec Umiejętności ataku bazowego: przy 15+ [WindBlade] uruchamia na wrogu „Even the Balance - Lucent Rippling Flame” (1 raz na turę)\n\nPo przegranej starciu Umiejętnością obrony, przy 3+ [Agility], do końca tej Umiejętności nie może zostać Oszołomiona przez obrażenia, a po trafieniu uruchamia na wrogu „To Claim Their Bones” (2 razy na turę, poza wymuszonym Oszołomieniem)

351. [AI · name] 귀화요격
   źródło: Passives_Assist-exme.json :: dataList[id=40003802].name
   EN: Demonfire Spinecleaver
   PL: Przechwyt Demonognia

352. [AI · summary] 조건 만족 시 추가 스킬 발동
   źródło: Passives_Assist-exme.json :: dataList[id=40003802].summary
   EN: Activate additional Skill when conditions are met
   PL: Uruchamia dodatkową Umiejętność przy spełnieniu warunków

353. [AI · desc] 크리티컬 적중 시 다음 턴에 [Agility] 1 얻음 (스킬당 3회, 턴당 2회)
   źródło: Passives_Assist-exme.json :: dataList[id=40003803].desc
   EN: On Crit, gain 1 [Agility] next turn (3 times per Skill, 2 times per turn)
   PL: Przy trafieniu krytycznym zyskuje 1 [Agility] w następnej turze (3 razy na Umiejętność, 2 razy na turę)

354. [AI · name] 쾌검
   źródło: Passives_Assist-exme.json :: dataList[id=40003803].name
   EN: Swiftblade
   PL: Swiftblade

355. [AI · summary] [Agility] 얻음
   źródło: Passives_Assist-exme.json :: dataList[id=40003803].summary
   EN: Gain [Agility]
   PL: Zyskuje [Agility]

356. [AI · desc] 자신을 제외한 아군 검계 소속 인원이 3명 이상 사망한 경우\n- 자신의 스킬, 코인 효과로 [Breath] 위력, 횟수를 얻을 때, [Breath] 위력, 횟수 1 추가 증가\n- 아군 검계 소속 인원이 5명 이상 사망한 경우, 대신 2 증가\n- 전투 시작 시 자신에게 [SwordPlayOfTheHomeland] 부여
   źródło: Passives_Assist-exme.json :: dataList[id=40003804].desc
   EN: When 3 or more other Blade Lineage allies are defeated:\n- When gaining [Breath] Potency/Count using this unit's own Skills and Coin effects: Gain 1 more of each\n- When 5 or more other Blade Lineage allies are defeated, gain 2 more of each instead\n- Combat Start: Apply [SwordPlayOfTheHomeland] on self
   PL: Gdy poległo 3 lub więcej sojuszników Rodu Ostrza (poza tą jednostką):\n- przy zyskiwaniu Siły/Licznika [Breath] dzięki własnym Umiejętnościom i efektom Monet zyskuje o 1 więcej każdego\n- gdy poległo 5 lub więcej sojuszników Rodu Ostrza, zamiast tego o 2 więcej każdego\n- początek walki: nakłada na siebie [SwordPlayOfTheHomeland]

357. [AI · name] 돌아가야 할 곳
   źródło: Passives_Assist-exme.json :: dataList[id=40003804].name
   EN: To Where I Must Return
   PL: Tam, Dokąd Muszę Wrócić

358. [AI · desc] 스테이지 시작시 [DimensionalBagEzraA]을 1 얻음\n\n현재 사용하는 공방 무기 스킬을 1회 이상 사용했으면, 다음 턴에 공방 무기를 교체함\n\n사용 공방 무기\n- 알라스 공방 장갑\n- 네스터 공방 망치\n- 스크류 아틀리에제 드릴 망치\n- 나미르 공방 건틀릿\n- 유리아 공방 도끼
   źródło: Passives_Assist-exme.json :: dataList[id=40003901].desc
   EN: Encounter Start: Gain 1 [DimensionalBagEzraA]\n\nIf this unit used the current Workshop weapon more than once, switch weapons the next turn\n\nList of weapons:\n- Allas Workshop Gloves\n- Nester Workshop Hammer\n- Screw Atelier Drill Hammer\n- Namir Workshop Gauntlets\n- YuRia Atelier Axe
   PL: Początek etapu: zyskuje 1 [DimensionalBagEzraA]\n\nJeżeli ta jednostka użyła aktualnej broni warsztatowej co najmniej 1 raz, w następnej turze wymienia broń warsztatową\n\nLista broni warsztatowej:\n- Allas Workshop Gloves\n- Nester Workshop Hammer\n- Screw Atelier Drill Hammer\n- Namir Workshop Gauntlets\n- YuRia Atelier Axe

359. [AI · name] 차원가방 [에즈라]
   źródło: Passives_Assist-exme.json :: dataList[id=40003901].name
   EN: Dimensional Bag [Ezra]
   PL: Dimensional Bag [Ezra]

360. [AI · desc] 스테이지 첫 등장 시 [BrandedKimSatgat] 얻음
   źródło: Passives_Assist-exme.json :: dataList[id=40004001].desc
   EN: Upon entering the Encounter for the first time, gain [BrandedKimSatgat]
   PL: Przy pierwszym pojawieniu się w etapie zyskuje [BrandedKimSatgat]

361. [AI · name] 도망자
   źródło: Passives_Assist-exme.json :: dataList[id=40004001].name
   EN: Fugitive
   PL: Fugitive

362. [AI · desc] 자신의 [Breath] 횟수가 1이면, [Breath] 횟수가 감소하지 않는 대신 자신의 체력 10 감소 (이 효과로 흐트러지지 않고, 체력이 1 미만이 되지 않음)\n\n기본 스킬의 크리티컬 피해량이 (자신의 잃은 체력 비율 / 2)만큼 증가함 (최대 50%)
   źródło: Passives_Assist-exme.json :: dataList[id=40004002].desc
   EN: At 1 [Breath] Count, lose 10 HP instead of losing [Breath] Count (this effect cannot Stagger this unit and does not drop this unit's HP below 1)\n\nDeal +(missing HP percentage on self / 2) damage on Critical Hit using Base Skills (max 50%)
   PL: Przy 1 Licznika [Breath] zamiast tracić Licznik [Breath] traci 10 HP (ten efekt nie Oszołomuje tej jednostki, a jej HP nie spada poniżej 1)\n\nObrażenia krytyczne Umiejętności bazowych tej jednostki rosną o (procent utraconego HP / 2) (maks. 50%)

363. [AI · name] 살수본위
   źródło: Passives_Assist-exme.json :: dataList[id=40004002].name
   EN: Bearing of a Salsu
   PL: Postawa Salsu

364. [AI · desc] 전투 시작 시 오만 공명이 발동했으면,\n- [Breath] (오만 공명 수 x 2) 얻음 (최대 8)\n- 자신을 제외한 모든 수감자 및 조력자에게 [SlashResultUp] 1, [CriticalDamageUp] 1 부여 (대상이 검계 소속이면, 2배로 부여함)\n\n턴 종료 시 다음 턴에 (자신의 [Breath] / 4)만큼 [Agility] 얻음 (최대 6, 소수점 버림)
   źródło: Passives_Assist-exme.json :: dataList[id=40004003].desc
   EN: Combat Start: If Pride Reson. was activated,\n- Gain (Pride Reson. x 2) [Breath] (max 8)\n- Apply 1 [SlashResultUp] and 1 [CriticalDamageUp] on all Sinners and Assist Units excluding this unit (for Blade Lineage targets, double this effect)\n\nTurn End: Gain ([Breath] on self / 4) [Agility] next turn (max 6, rounded down)
   PL: Początek walki: jeżeli aktywowano Rezonans Pychy,\n- zyskuje (Rezonans Pychy x 2) [Breath] (maks. 8)\n- nakłada 1 [SlashResultUp] i 1 [CriticalDamageUp] na wszystkich Grzeszników i jednostki asystujące poza tą jednostką (na cele z Rodu Ostrza nakłada podwójnie)\n\nKoniec tury: zyskuje ([Breath] tej jednostki / 4) [Agility] w następnej turze (maks. 6, zaokrąglone w dół)

365. [AI · name] 본국검술
   źródło: Passives_Assist-exme.json :: dataList[id=40004003].name
   EN: Swordplay of the Homeland
   PL: Szermierka Ojczyzny

366. [AI · desc] 자신의 스킬 및 코인 효과로 [Breath] 위력, 횟수를 얻을 때, 자신을 제외한 [Breath]이 없거나 [Breath] 위력이 가장 낮은 수감자 및 조력자 2명에게 [Breath] 위력 1, [Breath] 횟수 1 증가\n- 아군이 검계 소속이면, 대신 [Breath] 위력 3, [Breath] 횟수 2 증가\n\n검계 소속 수감자 및 조력자 사망시 자신의 정신력 10 감소
   źródło: Passives_Assist-exme.json :: dataList[id=40004004].desc
   EN: When gaining [Breath] Potency/Count using this unit's own Skills and Coin effects: Apply 1 [Breath] Potency and 1 [Breath] Count on the Sinner and 2 Assist Units that do not have [Breath] or have the lowest [Breath] Potency (excluding this unit)\n- For Blade Lineage allies, apply 3 [Breath] Potency and +2 [Breath] Count instead\n\nWhen a Blade Lineage Sinner or Assist Unit is defeated, this unit loses 10 SP
   PL: Zyskując Siłę/Licznik [Breath] dzięki własnym Umiejętnościom i efektom Monet, zwiększa Siłę [Breath] o 1 i Licznik [Breath] o 1 dla Grzesznika i 2 jednostek asystujących bez [Breath] lub z najniższą Mocą [Breath] (poza tą jednostką)\n- jeżeli sojusznik należy do Rodu Ostrza, zamiast tego zwiększa Siłę [Breath] o 3 i Licznik [Breath] o 2\n\nGdy ginie Grzesznik lub jednostka asystująca z Rodu Ostrza, ta jednostka traci 10 SP

367. [AI · name] 검계 우두머리
   źródło: Passives_Assist-exme.json :: dataList[id=40004004].name
   EN: Blade Lineage Mentor
   PL: Mentor Rodu Ostrza

368. [AI · desc] 이번 전투에서 체력이 0이 되는 피해를 받았을 때, 해당 피해를 받지 않고, 해당 턴 동안 체력이 1로 유지됨 (전투당 1회)\n\n턴 종료 시 [Breath] 위력이 30 이상이면, 다음 턴에 속도 20으로 고정하고 맨 왼쪽 슬롯에 ‘육참’ 장착\n- 스킬 효과로 '육참'을 사용할 수 없으면, 이 효과는 발동하지 않음
   źródło: Passives_Assist-exme.json :: dataList[id=40004005].desc
   EN: In this Encounter, when this unit takes damage that brings its HP down to 0, nullify that damage; then, this unit's HP cannot drop below 1 for the turn (once per Encounter)\n\nTurn End: At 30+ [Breath] Potency, fix this unit's Speed to 20 next turn and equip "Yield My Flesh" on the leftmost Skill Slot\n- If "Yield My Flesh" becomes inaccessible due to Skill effect, this effect does not activate
   PL: W tej walce: gdy ta jednostka ma otrzymać obrażenia obniżające jej HP do 0, nie otrzymuje ich, a przez resztę tury jej HP nie spada poniżej 1 (1 raz na walkę)\n\nKoniec tury: przy 30+ Siły [Breath] zamraża Szybkość tej jednostki na 20 w następnej turze i wyposaża „Yield My Flesh” w skrajnie lewym slocie\n- jeżeli przez efekt Umiejętności „Yield My Flesh” jest niedostępna, ten efekt nie działa

369. [AI · name] 육참골단
   źródło: Passives_Assist-exme.json :: dataList[id=40004005].name
   EN: Yield My Flesh to Claim Their Bones
   PL: Oddam Ciało, by Złamać Ich Kości

370. [AI · desc] 이 유닛 사망 시 전투 패배
   źródło: Passives_Assist-exme.json :: dataList[id=40004006].desc
   EN: Lose this Encounter if this unit is killed
   PL: Jeżeli ta jednostka ginie, walka jest przegrana

371. [AI · flavor] 길을 잘못 들 수는 있어도, 흐름을 거스르거나 이탈하는 것은 ‘그것’에 따라 금지되어 있다.
   źródło: Passives_Assist-exme.json :: dataList[id=40004006].flavor
   EN: One may get lost and wander onto the wrong path, but willful defiance or deviation from the flow are forbidden by "it."
   PL: Można zabłądzić i zbić z drogi, lecz bunt przeciw nurtowi albo jego porzucenie zakazuje „ono”.

372. [AI · name] 운명 이탈
   źródło: Passives_Assist-exme.json :: dataList[id=40004006].name
   EN: Fate Lost
   PL: Fate Lost

373. [AI · desc] 스테이지 시작시 [HeatingWireOffSpider]를 가지고 시작함\n\n턴 시작 시 자신이 보유한 [ReinforcedTattooSpiderDaughterTwo]이 2 이상이면 [HeatingWireOnSpiderTwo]으로 바뀌고, [Laceration]을 부여하는 스킬로 [Combustion]을 추가로 부여함
   źródło: Passives_Assist-twth.json :: dataList[id=40003701].desc
   EN: Begins Encounter with [HeatingWireOffSpider]\n\nTurn Start: At 2+ [ReinforcedTattooSpiderDaughterTwo], gain [HeatingWireOnSpiderTwo] and also inflict [Combustion] with Skills that inflict [Laceration]
   PL: Rozpoczyna etap z [HeatingWireOffSpider]\n\nPoczątek tury: przy 2+ [ReinforcedTattooSpiderDaughterTwo] [HeatingWireOffSpider] zmienia się w [HeatingWireOnSpiderTwo], a Umiejętności nakładające [Laceration] nakładają dodatkowo [Combustion]

374. [AI · name] 열선 무기
   źródło: Passives_Assist-twth.json :: dataList[id=40003701].name
   EN: Thermal Weapon
   PL: Broń Termiczna

375. [AI · desc] 스킬 2개가 적중했으면, [ReinforcedTattooSpiderDaughterTwo] 1 얻음 (적중 횟수는 누적됨)
   źródło: Passives_Assist-twth.json :: dataList[id=40003702].desc
   EN: If this unit hit with more than 2 Skills, gain 1 [ReinforcedTattooSpiderDaughterTwo] for every excess Skill that hit
   PL: Jeżeli ta jednostka trafiła więcej niż 2 Umiejętnościami, zyskuje 1 [ReinforcedTattooSpiderDaughterTwo] za każdą nadwyżkową Umiejętność, która trafiła

376. [AI · name] <s>중지</s>
   źródło: Passives_Assist-twth.json :: dataList[id=40003702].name
   EN: <s>The Middle</s>
   PL: <s>Środkowy</s>

377. [AI · desc] 스킬 피격 시 [ResentmentSpiderDaughterTwo] 2 얻음 (스킬당 1회)\n\n아군이 피격 시 [ResentmentSpiderDaughterTwo] 1 얻음 (스킬당 1회)\n\n[ResentmentSpiderDaughterTwo]이 최댓값이면 강력한 공격을 사용함\n\n턴 종료시 체력이 80%, 60%, 40% 미만이면, [ResentmentSpiderDaughterTwo] 최댓값으로 획득함
   źródło: Passives_Assist-twth.json :: dataList[id=40003703].desc
   EN: When hit by a Skill, gain 2 [ResentmentSpiderDaughterTwo] (once per Skill)\n\nWhen an ally is hit, gain 1 [ResentmentSpiderDaughterTwo] (once per Skill)\n\nAt max [ResentmentSpiderDaughterTwo] Stack, use a powerful attack\n\nTurn End: At less than 80% / 60% / 40% HP, max out this unit's [ResentmentSpiderDaughterTwo] Stack
   PL: Po trafieniu Umiejętnością zyskuje 2 [ResentmentSpiderDaughterTwo] (1 raz na Umiejętność)\n\nGdy trafiony zostaje sojusznik, zyskuje 1 [ResentmentSpiderDaughterTwo] (1 raz na Umiejętność)\n\nPrzy maksymalnym stosie [ResentmentSpiderDaughterTwo] używa potężnego ataku\n\nKoniec tury: przy HP niższym niż 80% / 60% / 40% zdobywa [ResentmentSpiderDaughterTwo] do maksimum

378. [AI · name] 원한
   źródło: Passives_Assist-twth.json :: dataList[id=40003703].name
   EN: Resentment
   PL: Uraza

379. [AI · desc] 등장 시 모든 수감자에게 [ResultEnhancement] 1 부여\n흐트러짐 상태가 되지 않음
   źródło: Passives_Assist-walpu6.json :: dataList[id=40000301].desc
   EN: Upon entry, apply 1 [ResultEnhancement] to all Sinners\nCannot be Staggered
   PL: Przy wejściu nakłada 1 [ResultEnhancement] na wszystkich Grzeszników\nNie może zostać Oszołomiona

380. [AI · name] 사랑과 정의의 이름으로~ 지금 이 곳에 등장!
   źródło: Passives_Assist-walpu6.json :: dataList[id=40000301].name
   EN: In the name of Love and Justice~ Here comes Magical Girl!
   PL: In the name of Love and Justice~ Here comes Magical Girl!

381. [AI · desc] 아르카나[TabExplain] 슬레이브가 적중한 대상에게 [WornOutKnight]가 있을 경우 턴 종료 시 제압에 성공함
   źródło: Passives_Assist-walpu6.json :: dataList[id=40000302].desc
   EN: If the target that ARCANA[TabExplain] SLAVE hit has [WornOutKnight], wins Suppression at Turn End
   PL: Jeżeli cel trafiony „ARCANA[TabExplain] SLAVE” ma [WornOutKnight], na koniec tury odnosi sukces w Poddaniu

382. [AI · name] 모두들, 너무 고마워!
   źródło: Passives_Assist-walpu6.json :: dataList[id=40000302].name ; dataList[id=40000306].name
   EN: Thanks so much, everyone!
   PL: Thanks so much, everyone!

383. [AI · desc] 아르카나[TabExplain] 슬레이브가 적중한 대상에게 [WornOutKnight]가 없을 경우 모든 아군에게 [FailedToAssistQueen]를 부여함
   źródło: Passives_Assist-walpu6.json :: dataList[id=40000303].desc
   EN: If the target that ARCANA[TabExplain] SLAVE hit does not have [WornOutKnight], apply [FailedToAssistQueen] to all allies
   PL: Jeżeli cel trafiony „ARCANA[TabExplain] SLAVE” nie ma [WornOutKnight], nakłada [FailedToAssistQueen] na wszystkich sojuszników

384. [AI · name] 나도… 결국 다른 사람들이랑 똑같았던거야?
   źródło: Passives_Assist-walpu6.json :: dataList[id=40000303].name ; dataList[id=40000305].name
   EN: In the end, I'm... just like the others?
   PL: In the end, I'm... just like the others?

385. [AI · desc] 자신의 [PowerOfLoveAndJustice]의 횟수가 10 이상이면, 다음 턴에 횟수를 10 감소하고 [PowerOfLoveAndJustice]의 위력을 1 얻음\n\n자신의 [PowerOfLoveAndJustice]의 위력이 3이면, [Burst] 위력 부여 시 대상의 [Burst] 횟수도 1 추가로 증가 시킴 (턴 당 2회)
   źródło: Passives_Assist-walpu6.json :: dataList[id=40000304].desc
   EN: At 10+ [PowerOfLoveAndJustice] Count: lose 10 of its Count and gain 1 [PowerOfLoveAndJustice] Potency next turn\n\nAt 3 [PowerOfLoveAndJustice] Potency: when inflicting [Burst] Potency, inflict 1 [Burst] Count as well (2 times per turn)
   PL: Przy 10+ Licznika [PowerOfLoveAndJustice]: w następnej turze traci 10 Licznika i zyskuje 1 Siły [PowerOfLoveAndJustice]\n\nPrzy 3 Siły [PowerOfLoveAndJustice]: nakładając Siłę [Burst], nakłada dodatkowo 1 Licznika [Burst] (2 razy na turę)

386. [AI · name] 사랑과 정의의 힘
   źródło: Passives_Assist-walpu6.json :: dataList[id=40000304].name
   EN: Power of Love and Justice
   PL: Power of Love and Justice

387. [AI · desc] 아르카나[TabExplain] 슬레이브가 적중한 대상에게 [WornOutKnight]가 없고 대상의 체력이 600 이하가 아닐 경우 모든 아군에게 [FailedToAssistQueen]를 부여함
   źródło: Passives_Assist-walpu6.json :: dataList[id=40000305].desc
   EN: If the target that ARCANA[TabExplain] SLAVE hit does not have [WornOutKnight] and isn't at 600- HP, apply [FailedToAssistQueen] to all allies
   PL: Jeżeli cel trafiony „ARCANA[TabExplain] SLAVE” nie ma [WornOutKnight], a jego HP jest wyższe niż 600, nakłada [FailedToAssistQueen] na wszystkich sojuszników

388. [AI · desc] 아르카나[TabExplain] 슬레이브가 적중한 대상에게 [WornOutKnight]가 있고 대상의 체력이 600 이하일 경우 턴 종료 시 제압에 성공함
   źródło: Passives_Assist-walpu6.json :: dataList[id=40000306].desc
   EN: If the target that ARCANA[TabExplain] SLAVE hit has [WornOutKnight] and 600- HP, wins Suppression at Turn End
   PL: Jeżeli cel trafiony „ARCANA[TabExplain] SLAVE” ma [WornOutKnight] i HP 600 lub mniej, na koniec tury odnosi sukces w Poddaniu

389. [AI · desc] 자신의 공격 스킬로 대상 처치 시 대상이 가지고 있던, [Burst]만큼 [Breath]을 얻음 (최대 5)
   źródło: Passives_Assist.json :: dataList[id=40000101].desc
   EN: On Kill with this unit's Attack Skill, gain [Breath] equal to [Burst] on the target (max 5)
   PL: Zabijając wroga Umiejętnością ataku, zyskuje tyle [Breath], ile [Burst] miał cel (maks. 5)

390. [AI · name] 파상흡환
   źródło: Passives_Assist.json :: dataList[id=40000101].name
   EN: Bursting Strike, Breathing Siphon
   PL: Bursting Strike, Breathing Siphon

391. [AI · desc] 부여하는 [Burst] 위력 혹은 [Burst] 횟수 +1 (턴 당 2 회)\n공격 대상보다 공격 레벨이 높을 경우, 합 위력 +1
   źródło: Passives_Assist.json :: dataList[id=40000102].desc
   EN: Inflict +1 more [Burst] Potency or [Burst] Count (2 times per turn)\nIf this unit's Offense Level is higher than the target's, Clash Power +1
   PL: Nakłada o 1 więcej Siły lub Licznika [Burst] (2 razy na turę)\nJeżeli Poziom Ataku tej jednostki jest wyższy niż Poziom Ataku celu, Moc Starcia +1

392. [AI · name] 파초환단
   źródło: Passives_Assist.json :: dataList[id=40000102].name
   EN: Ba Jiao Banana Bolus
   PL: Ba Jiao Banana Bolus

393. [AI · desc] 합 패배 시, [DefenseUp] 3 얻음 (턴 당 2회)
   źródło: Passives_Assist.json :: dataList[id=40000103].desc
   EN: Clash Lose: gain 3 [DefenseUp] (2 times per turn)
   PL: Po przegranej starciu: zyskuje 3 [DefenseUp] (2 razy na turę)

394. [AI · name] 금강환단
   źródło: Passives_Assist.json :: dataList[id=40000103].name
   EN: Jin Gang Bolus
   PL: Jin Gang Bolus

395. [AI · desc] 스킬에 피격 시 [Laceration] 3 얻음 (스킬당 1회)\n\n위 효과 발동 시 다음 턴에 [ResultEnhancement] 1 얻음 (최대 2)
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9105901].desc
   EN: When hit by a Skill, gain 3 [Laceration] (once per Skill)\n\nWhen the above effect activates, gain 1 [ResultEnhancement] next turn (max 2)
   PL: przy trafieniu Umiejętnością zyskuje 3 [Laceration] (1 raz na Umiejętność)\n\nprzy uruchomieniu powyższego efektu zyskuje w następnej turze 1 [ResultEnhancement] (maks. 2)

396. [AI · name] 유리병은 조심해서 다뤄야하는데…!
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9105901].name
   EN: Glass bottles need to be handled carefully...!
   PL: Glass bottles need to be handled carefully...!

397. [AI · desc] 자신에게 [Laceration]이 없는 상태로 턴 종료 시, 정신력 5 회복
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9105902].desc
   EN: Turn End: If this unit does not have [Laceration], heal 5 SP
   PL: Koniec tury: jeżeli ta jednostka nie ma [Laceration], przywraca 5 SP

398. [AI · name] 내 병은 안전해
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9105902].name
   EN: Phew, my bottle's safe
   PL: Phew, my bottle's safe

399. [AI · desc] 자신의 체력이 최대가 아닐 때, 자신의 스킬이 적중한 대상이 [Laceration]을 보유 중이면, 최대 체력의 2% 회복 (턴당 2회, 소수점 내림)
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9105903].desc
   EN: If the target hit by this unit's Skill has [Laceration], and if this unit is not at max HP, heal 2% HP (2 times pre turn; rounded down)
   PL: jeżeli cel trafiony Umiejętnością tej jednostki ma [Laceration], a ta jednostka nie ma pełnego HP, przywraca 2% HP (2 razy na turę; zaokrąglone w dół)

400. [AI · name] 병을 채워야 해
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9105903].name
   EN: I must fill the bottle
   PL: I must fill the bottle

401. [AI · desc] 합 시작 시 대상이 보유한 효과 1개당, 다음 턴에 [Breath] 위력 2 얻음 (최대 10)\n- 보유한 효과가 3개 이상이면, 다음 턴에 자신의 [Breath] 횟수 3 증가
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106001].desc
   EN: Clash Start: Gain 2 [Breath] Potency next turn for every type of effect on target (max 10)\n- If target has 3+ types of effects, gain +3 [Breath] Count next turn
   PL: Początek Starcia: zyskuje w następnej turze 2 Siły [Breath] za każdy rodzaj efektu celu (maks. 10)\n- jeżeli cel ma 3+ rodzajów efektów, zyskuje w następnej turze 3 Licznika [Breath]

402. [AI · flavor] 가치를 만들어낼 수 없는 르카키들이기에 가치 있는 것을 뒤집어 찾아내야 한다.
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106001].flavor
   EN: Unable to create worth or value of their own, the Kakis dig through the pockets of the valued in the department store, searching for things of worth.
   PL: Kaki nie potrafią sami tworzyć wartości — dlatego muszą wygrzebywać cenne rzeczy z kieszeni tych, którzy wartość posiadają.

403. [AI · name] 디깅
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106001].name
   EN: Digging
   PL: Digging

404. [AI · desc] 자신의 [Breath] 위력이 6 이상이면, 코인 위력 +1
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106002].desc
   EN: At 6+ [Breath] Potency, Coin Power +1
   PL: przy 6+ Siły [Breath] Moc Monety +1

405. [AI · flavor] 이번에는 어떤 코어가 트렌드인 거야?!
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106002].flavor
   EN: So, what's the core trend this season? Tell me before everyone else gets one!
   PL: So, what's the core trend this season? Tell me before everyone else gets one!

406. [AI · name] 트렌드 기다림
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106002].name
   EN: Awaiting Seasonal Trend
   PL: Awaiting Seasonal Trend

407. [AI · desc] 턴 시작 시 자신의 잃은 체력 10%당, 정신력 3 회복 (최대 15)
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106003].desc
   EN: Turn Start: Heal 3 SP for every 10% missing HP on self (max 15)
   PL: Początek tury: przywraca 3 SP za każde 10% utraconego HP tej jednostki (maks. 15)

408. [AI · name] 지키기 위한 발악
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106003].name
   EN: Clinging to What Little Remains
   PL: Clinging to What Little Remains

409. [AI · desc] 전투에 첫 등장 시, [RisingMadnessSisyphe] 2 얻음\n- 턴 시작 시 이번 전투에서 체력이 처음으로 50% 이하가 되면,\n[RisingMadnessSisyphe]이 [RisingMadnessSisyphe2nd]로 변경됨
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106004].desc
   EN: Upon entering the Encounter for the first time, gain 2 [RisingMadnessSisyphe]\n- Turn Start: When this unit's HP drops below 50% for the first time in this Encounter, convert [RisingMadnessSisyphe] into [RisingMadnessSisyphe2nd]
   PL: Przy pierwszym pojawieniu się w walce zyskuje 2 [RisingMadnessSisyphe]\n- Początek tury: gdy HP tej jednostki po raz pierwszy w tej walce spadnie poniżej 50%, [RisingMadnessSisyphe] zamienia się w [RisingMadnessSisyphe2nd]

410. [AI · flavor] 따듯한 목소리를 들었지만 더 변하지 못하고 육신에 정신이 갇힌 채 분열로 광증에 빠졌다.
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106004].flavor ; dataList[id=9106604].flavor ; dataList[id=9106702].flavor
   EN: They heard the warm Voice, yet could change no further. With the mind trapped within the flesh, the self schismatized from itself and fell into madness.
   PL: Usłyszeli ciepły Głos, lecz nie mogli już dalej się zmienić. Z umysłem uwięzionym w ciele jaźń rozpadła się sama ze sobą i popadła w obłęd.

411. [AI · name] 들려… 또 다른 신의 목소리가…
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106004].name ; dataList[id=9106604].name ; dataList[id=9106702].name
   EN: I hear it... the Voice of another god...!
   PL: I hear it... the Voice of another god...!

412. [AI · desc] 관통 내성 또는 질투 내성이 1.5 이상인 대상에게 부여하는 [NiddlePin] 수치 +1
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106301].desc
   EN: Inflict +1 more [NiddlePin] Stack against targets that have 1.5+ Pierce Resist. or Envy Resist.
   PL: nakłada o 1 więcej Stosów [NiddlePin] na cele mające 1.5+ Odporności na Kłucie lub Zawiść

413. [AI · flavor] 재봉 땀수가 중요해 땀수
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106301].flavor
   EN: Ends per inch, picks per inch, stitch per inch. Important!
   PL: Ends per inch, picks per inch, stitch per inch. Important!

414. [AI · name] 바느질
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106301].name
   EN: Sewing
   PL: Sewing

415. [AI · desc] [NiddlePin]을 보유한 적에게 스킬로 [Laceration] 위력을 부여할 때, 부여량 (대상의 [NiddlePin] 수치)만큼 증가 (최대 3)
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106302].desc
   EN: When using Skills to inflict [Laceration] Potency against enemies that have [NiddlePin], inflict +([NiddlePin] Stack on target) more [Laceration] Potency (max 3)
   PL: nakładając Umiejętnościami Siłę [Laceration] na wrogów mających [NiddlePin], nakłada dodatkowo (Stosy [NiddlePin] celu) Siły [Laceration] (maks. 3)

416. [AI · flavor] 못과 바늘은 다르지 않다.
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106302].flavor
   EN: A needle is no different from a nail.
   PL: Igła nie różni się od gwoździa.

417. [AI · name] 작고 뾰족한 못
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106302].name
   EN: Tiny and Sharp Nails
   PL: Tiny and Sharp Nails

418. [AI · desc] 전투에 첫 등장 시, [NoirBindArmor] 5 얻음\n\n턴 시작 시, 10 + 자신의 최대 체력의 ([NoirBindArmor] 수치)%만큼 보호막 얻음
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106601].desc
   EN: Upon entering the Encounter for the first time, gain 5 [NoirBindArmor]\n\nTurn Start: Gain Shield equal to (10 + [NoirBindArmor] Stack)% of this unit's max HP
   PL: Przy pierwszym pojawieniu się w walce zyskuje 5 [NoirBindArmor]\n\nPoczątek tury: zyskuje Tarczę równą (10 + Stosy [NoirBindArmor])% Maks. HP tej jednostki

419. [AI · flavor] 르누아르 원단은 갑옷과 같이 탄탄하고 고정된 실루엣으로 고객의 체형을 보정해준다.
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106601].flavor
   EN: Le Noir's Worsted holds the body like armor, accentuating it beneath a firm, fixed silhouette.
   PL: Tkanina Le Noir trzyma ciało jak zbroję, eksponując je pod twardą, niezmienną sylwetką.

420. [AI · name] 르누아르 원단
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106601].name
   EN: Le Noir: Fabric
   PL: Le Noir: Fabric

421. [AI · desc] 전투 중 누적으로 자신의 [ChargeNoir] 횟수를\n- 5 소모할 때마다 [NoirBindArmor] 1 얻음\n- 10 소모할 때마다 [ChargeNoir] 1 얻음
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106602].desc
   EN: Gain 1 [NoirBindArmor] for every 5 cumulative [ChargeNoir] Count this unit consumes in this Encounter\nGain 1 [ChargeNoir] for every 10 cumulative [ChargeNoir] Count this unit consumes in this Encounter
   PL: zyskuje 1 [NoirBindArmor] za każde 5 łącznie zużytych Liczników [ChargeNoir] tej jednostki w tej walce\nzyskuje 1 [ChargeNoir] za każde 10 łącznie zużytych Liczników [ChargeNoir] tej jednostki w tej walce

422. [AI · flavor] 응축하여 힘을 모아 고정한다. 변화시키지 않는 것이 변화시키는 것보다 더 큰 힘이 필요할 때가 있다.
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106602].flavor
   EN: Force is compressed, gathered, and fixed in place. Sometimes, it takes more force to prevent change than to cause it.
   PL: Siła zostaje sprężona, skupiona i utrwalona. Czasem potrzeba więcej siły, by powstrzymać zmianę, niż ją wywołać.

423. [AI · name] 보존
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106602].name
   EN: Preservation
   PL: Preservation

424. [AI · desc] 턴 시작 시 자신의 [ChargeNoir] 횟수가 10 이상이면 강력한 스킬을 사용\n\n스킬 사용 시 자신의 [ChargeNoir] 횟수가 15 이상이면,\n자신의 [ChargeNoir] 횟수를 3 소모하여 피해량 +20%
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106603].desc
   EN: Turn Start: At 10+ [ChargeNoir] Count, use a powerful Skill\n\nOn Skill Use, at 15+ [ChargeNoir] Count, consume 3 [ChargeNoir] Count to deal +20% damage
   PL: Początek tury: przy 10+ Licznika [ChargeNoir] używa potężnej Umiejętności\n\nprzy użyciu Umiejętności, przy 15+ Licznika [ChargeNoir], zużywa 3 Licznika [ChargeNoir], aby zadać +20% obrażeń

425. [AI · flavor] 이 새로운 목소리는 내가 변하지 않을 수 있게 나를 바꿔줄 거라고 말해줘…
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106603].flavor
   EN: This new Voice tells me that it will help change me... so that I'll never change again.
   PL: Ten nowy Głos mówi mi, że przemieni mnie... tak, abym już nigdy nie musiał się zmieniać.

426. [AI · name] 정지를 위한 변화
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106603].name
   EN: Change for Inertness
   PL: Change for Inertness

427. [AI · desc] 전투에 첫 등장 시, [RisingMadnessNoir] 2 얻음\n- 턴 시작 시 이번 전투에서 체력이 처음으로 50% 이하가 되면,\n[RisingMadnessNoir]이 [RisingMadnessNoir2nd]로 변경됨\n\n합 패배 시, [ChargeNoir] 횟수 2 얻음
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106604].desc
   EN: Upon entering the Encounter for the first time, gain 2 [RisingMadnessNoir]\n- Turn Start: When this unit's HP drops below 50% for the first time in this Encounter, convert [RisingMadnessNoir] into [RisingMadnessNoir2nd]\n\nOn Clash Lose, gain +2 [ChargeNoir] Count
   PL: Przy pierwszym pojawieniu się w walce zyskuje 2 [RisingMadnessNoir]\n- Początek tury: gdy HP tej jednostki po raz pierwszy w tej walce spadnie poniżej 50%, [RisingMadnessNoir] zamienia się w [RisingMadnessNoir2nd]\n\nPo przegranej w Starciu zyskuje 2 Licznika [ChargeNoir]

428. [AI · desc] 턴 시작 시 자신의 [ChargeRouge] 위력이 3, [ChargeRouge] 횟수가 10 이상이면 강력한 스킬을 사용\n\n자신의 잃은 체력 1%당 스킬 피해량 +1%
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106701].desc
   EN: Turn Start: At 3+ [ChargeRouge] Potency and 10+ [ChargeRouge] Count, use a powerful Skill\n\nSkills deal +1% damage for every 1% missing HP on self
   PL: Początek tury: przy 3+ Siły [ChargeRouge] i 10+ Licznika [ChargeRouge] używa potężnej Umiejętności\n\nUmiejętności zadają +1% obrażeń za każde 1% utraconego HP tej jednostki

429. [AI · flavor] 더 나답게… 옷만으로 표현되지 않는 진짜 나의 모습을…!
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106701].flavor
   EN: So that I can be myself... My true self, expressed beyond what mere clothes can express!
   PL: So that I can be myself... My true self, expressed beyond what mere clothes can express!

430. [AI · name] 절박함
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106701].name
   EN: Desperation
   PL: Desperation

431. [AI · desc] 스테이지 시작 시, [RisingMadnessRouge] 얻음\n- 턴 시작 시 이번 전투에서 체력이 처음으로 50% 이하가 되면,\n[RisingMadnessRouge]이 [RisingMadnessRouge2nd]로 변경됨\n\n합 패배 시, [ChargeRouge] 횟수 2 얻음
   źródło: Passives_Enemy-a1c10p1.json :: dataList[id=9106702].desc
   EN: Encounter Start: Gain [RisingMadnessRouge]\n- Turn Start: When this unit's HP drops below 50% for the first time in this Encounter, convert [RisingMadnessRouge] into [RisingMadnessRouge2nd]\n\nOn Clash Lose, gain +2 [ChargeRouge] Count
   PL: Na początku etapu: zyskuje [RisingMadnessRouge]\n- Początek tury: gdy HP tej jednostki po raz pierwszy w tej walce spadnie poniżej 50%, [RisingMadnessRouge] zamienia się w [RisingMadnessRouge2nd]\n\nPo przegranej w Starciu zyskuje 2 Licznika [ChargeRouge]

432. [AI · desc] 이 캐릭터가 사망하면 구멍 손바닥 고래에게 피해를 준다.
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008301].desc ; dataList[id=9101101].desc
   EN: Whale of the Porous Hand takes damage when this unit is defeated.
   PL: gdy ta jednostka zostaje pokonana, zadaje obrażenia Whale of the Porous Hand

433. [AI · name] 고래와의 연결
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008301].name ; dataList[id=9101101].name
   EN: Cetacean Strand
   PL: Cetacean Strand

434. [AI · desc] 사망한다면, 연결된 인어들에게 체력 10의 피해를 주고 다음 턴에 피해량 증가 2를 부여.\n연결된 인어들은 해당 피해로 체력이 1이하로 떨어지지 않음.
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008302].desc
   EN: Upon death, deal 10 damage to connected Mermaids. Then, apply 2 Damage Up next turn.\nThis effect cannot drop the connected Mermaids' HP below 1.
   PL: po śmierci zadaje połączonym Syrenom 10 obrażeń i nakłada im 2 Wzrost Obrażeń w następnej turze.\npowiązane Syreny nie mogą stracić przez te obrażenia więcej HP niż do 1.

435. [AI · name] 연결된 아픔
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008302].name
   EN: Connected Pain
   PL: Connected Pain

436. [AI · desc] <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</color></link></u>이 있을 때, 합 승리 시 <sprite name="Breath"><color=#f8c200><u><link="Breath">호흡</color></link></u>을 5 얻음.
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008401].desc
   EN: If this unit has <sprite name="Breath"><color=#f8c200><u><link="Breath">Poise</color></link></u>, gain 5 <sprite name="Breath"><color=#f8c200><u><link="Breath">Poise</color></link></u> upon Clash Win.
   PL: gdy ta jednostka ma <sprite name="Breath"><color=#f8c200><u><link="Breath">Oddech</link></u></color>, przy wygranej Starciu zyskuje 5 <sprite name="Breath"><color=#f8c200><u><link="Breath">Oddechu</link></u></color>.

437. [AI · name] 여유로운 호흡
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008401].name
   EN: Easy Breathing
   PL: Easy Breathing

438. [AI · desc] 매 턴마다 첫번째 코인 적중시 앞면이면 다음 턴에 피해량 증가 1을 얻음.\n첫번째 코인 적중시 뒷면이면 다음 턴에 피해량 감소 1을 얻음
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008402].desc
   EN: Every turn, if the first Coin 'Heads Hits', gain 1 Damage Up next turn.\nIf the first Coin 'Tails Hits', gain 1 Damage Down next turn.
   PL: w każdej turze, gdy pierwsza Moneta trafia Awersem, zyskuje 1 Wzrost Obrażeń w następnej turze.\ngdy pierwsza Moneta trafia Rewersem, zyskuje 1 Spadek Obrażeń w następnej turze

439. [AI · name] 동전의 양면
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008402].name ; dataList[id=9101201].name
   EN: Two Sides Of a Coin
   PL: Two Sides Of a Coin

440. [AI · desc] 적중시 대상에게 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>이 있다면, 대상의 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>만큼 정신력 회복
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008601].desc ; dataList[id=9008702].desc
   EN: On Hit, if target has <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u>, regain SP equal to <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> on target
   PL: przy trafieniu, jeżeli cel ma <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienie</link></u></color>, przywraca SP równe <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawieniu</link></u></color> celu

441. [AI · name] 거기 따끔하지 않아?
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008601].name ; dataList[id=9008702].name ; dataList[id=9101205].name
   EN: Ain't That a Prick?
   PL: Ain't That a Prick?

442. [AI · desc] 속도가 1일 때, <sprite name="Protection"><color=#f8c200><u><link="Protection">보호</color></link></u>를 얻으면 1 추가로 얻음.
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008701].desc
   EN: When gaining Protection, gain 1 additional <sprite name="Protection"><color=#f8c200><u><link="Protection">Protection</color></link></u> if this unit's Speed is at 1
   PL: zyskując <sprite name="Protection"><color=#f8c200><u><link="Protection">Ochronę</link></u></color>, przy Szybkości 1 zyskuje dodatkowo 1 <sprite name="Protection"><color=#f8c200><u><link="Protection">Ochrony</link></u></color>.

443. [AI · name] 최전선으로!!
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9008701].name
   EN: To the Front Lines!!
   PL: To the Front Lines!!

444. [AI · desc] 매 턴마다 첫번째 코인이 앞면이면 다음 턴에 피해량 증가 2, 공격 위력 증가 1을 얻음.\n첫번째 코인이 뒷면이면 다음 턴에 피해량 감소 2, 공격 위력 감소 1을 얻음
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101201].desc
   EN: Every turn, if the first Coin 'Heads Hits', gain 2 Damage Up and 1 Attack Power Up next turn.\nIf the first Coin 'Tails Hits', gain 2 Damage Down and 1 Attack Power Down next turn.
   PL: w każdej turze, gdy pierwsza Moneta trafia Awersem, zyskuje 2 Wzrost Obrażeń i 1 Wzrost Mocy Ataku w następnej turze.\ngdy pierwsza Moneta trafia Rewersem, zyskuje 2 Spadek Obrażeń i 1 Spadek Mocy Ataku w następnej turze

445. [AI · desc] 합 패배시, 호흡 4, 호흡 횟수 3 증가.
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101202].desc
   EN: Upon Clash Lose, gain 4 Poise and 3 Poise Count.
   PL: po przegranej w Starciu zyskuje 4 Oddechu i 3 Licznika Oddechu.

446. [AI · name] 잠깐… 다가오지마!
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101202].name
   EN: No... Get Away From Me!
   PL: No... Get Away From Me!

447. [AI · desc] 크리티컬 적중시 다음 턴에 더하기 코인 강화 1를 얻음.\n자신의 정신력 15 회복.\n자신을 제외한 모든 아군의 정신력 10 회복\n(매 턴마다 한 번 발동)
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101203].desc
   EN: On Critical Hit, gain 1 Plus Coin Boost next turn.\nHeal 15 SP on self.\nAll other allies heal 10 SP.\n(Activates once per turn)
   PL: przy trafieniu krytycznym zyskuje 1 Wzmocnienia Monet Plus w następnej turze.\nprzywraca 15 SP sobie.\npozostali sojusznicy przywracają 10 SP\n(1 raz na turę)

448. [AI · name] 환호하라!
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101203].name
   EN: Huzzah, Men!
   PL: Huzzah, Men!

449. [AI · desc] 전투에서 붙잡혔을 때, 모든 아군의 정신력 -30
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101204].desc
   EN: Being captured in this encounter causes all allies to lose 30 SP
   PL: pojmanie w tej walce powoduje utratę 30 SP przez wszystkich sojuszników

450. [AI · name] 뭣들 하는 거야?
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101204].name
   EN: What Are You Doing?!
   PL: What Are You Doing?!

451. [AI · desc] 적중시 대상에게 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>이 있다면, 대상의 <sprite name="Laceration"><color=#e30000><u><link="Laceration">출혈</color></link></u>만큼 정신력 회복
   źródło: Passives_Enemy-a1c5p1.json :: dataList[id=9101205].desc
   EN: If target has <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> On Hit, regain SP equal to <sprite name="Laceration"><color=#e30000><u><link="Laceration">Bleed</color></link></u> on target
   PL: przy trafieniu, jeżeli cel ma <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawienie</link></u></color>, przywraca SP równe <sprite name="Laceration"><color=#e30000><u><link="Laceration">Krwawieniu</link></u></color> celu

452. [AI · desc] 턴 시작 시 자신을 포함한 모든 아군의 정신력 10 회복
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809901].desc
   EN: All allies heal 10 SP at Turn Start
   PL: Początek tury: wszyscy sojusznicy (łącznie z tą jednostką) przywracają 10 SP

453. [AI · name] 작은 형님
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809901].name
   EN: The Big Brother
   PL: The Big Brother

454. [AI · desc] 중지 소속 아군 사망 시 다음 턴에 더하기 코인 강화 1을 얻음. (최대 2)
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809902].desc
   EN: When an ally from the Middle is killed, gain 1 Plus Coin Boost next turn. (Max 2)
   PL: gdy ginie sojusznik Środkowego, zyskuje 1 Wzmocnienia Monet Plus w następnej turze. (maks. 2)

455. [AI · name] 의리 사슬
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809902].name ; dataList[id=9009604].name
   EN: Chains of Loyalty
   PL: Chains of Loyalty

456. [AI · desc] 자신을 공격한 대상이 스킬 피해로 자신에게 체력 피해를 12 이상 입히지 못한 경우, 대상의 정신력 10 감소
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809903].desc
   EN: If an enemy that attacked this unit fails to deal more than 12 HP damage with their Skill, the enemy loses 10 SP
   PL: jeżeli wróg atakujący tę jednostkę nie zada jej ponad 12 obrażeń HP Umiejętnością, traci 10 SP

457. [AI · name] 위압
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809903].name
   EN: Domineer
   PL: Domineer

458. [AI · desc] 패닉 상태가 되면, 다음 턴 시작 시 패닉 상태를 해제하고, 정신력이 0으로 초기화 됨.
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809904].desc
   EN: When in panic, recover from panic at the start of the next turn and reset SP to 0.
   PL: gdy przechodzi w Panikę, na początku następnej tury dochodzi do siebie z Paniki i jej SP wraca do 0.

459. [AI · name] 머리 털기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809904].name
   EN: Brush it Off
   PL: Brush it Off

460. [AI · desc] 합에서 3회 패배하면, 다음 턴에 방어 레벨 감소 6를 얻음
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809905].desc
   EN: Gain 6 Defense Level Down next turn after losing a Clash 3 times
   PL: po 3 przegranych Starciach zyskuje 6 Spadek Poziomu Obrony w następnej turze

461. [AI · name] 퍼석해져버린 머리
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=809905].name
   EN: In the World of Bristly
   PL: In the World of Bristly

462. [AI · desc] 교전 중 사망시 자신을 마지막으로 공격한 인격의 정신력 피해 10
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008801].desc
   EN: When killed in combat, deal 10 SP damage to the unit that attacked it last
   PL: gdy zostaje pokonana w walce, zadaje 10 obrażeń SP jednostce, która atakowała ją jako ostatnia

463. [AI · name] 형용할 수 없는 형체
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008801].name
   EN: Ineffable Shape
   PL: Ineffable Shape

464. [AI · desc] 매 턴마다 자신을 제외한 살아있는 백화인 아군당 자신의 공격 레벨과 방어 레벨이 2씩 증가한다.
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008901].desc
   EN: Gain 2 Offense Level and Defense Level for every living Pallidified ally (not counting this unit)
   PL: za każdego żyjącego Zbielałego sojusznika (nie licząc tej jednostki) zyskuje 2 Poziomu Ataku i Poziomu Obrony

465. [AI · name] 백화
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008901].name
   EN: Pallidification
   PL: Pallidification

466. [AI · desc] 전체 체력의 10%만큼 남았을 경우, 적중 시 정신력 피해 20을 입히고 다음 턴에 창백한 소음 1을 부여한 뒤, 사망함.
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008902].desc
   EN: At 10% of Max HP, inflict 20 SP damage On Hit, inflict 1 Pallid Noise next turn, then dies.
   PL: przy 10% Maks. HP, przy trafieniu zadaje 20 obrażeń SP, nakłada 1 Bladego Szumu w następnej turze, po czym umiera.

467. [AI · name] 덮쳐오는 부정
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008902].name
   EN: Crashing Filth
   PL: Crashing Filth

468. [AI · desc] 턴 종료 시 백화 상태의 아군이 있을 때, 자신을 제외한 백화 상태 아군 수만큼 정신력 20이상의 모든 적 정신력 감소
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008903].desc ; dataList[id=9009001].desc
   EN: If there are surviving Pallidified allies at Turn End, all enemies with 20 or more SP lose 1 SP for every surviving Pallidified ally (not counting this unit)
   PL: Koniec tury: jeżeli żyją Zbielali sojusznicy, wszyscy wrogowie z 20 lub więcej SP tracą 1 SP za każdego żyjącego Zbielałego sojusznika (nie licząc tej jednostki)

469. [AI · name] 퍼져가는 불결
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008903].name ; dataList[id=9009001].name
   EN: Spreading Flames
   PL: Spreading Flames

470. [AI · desc] 정신력이 -20인 상태로 전투에 참전함.
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9008904].desc
   EN: Begins encounter with -20 SP.
   PL: rozpoczyna tę walkę z -20 SP.

471. [AI · desc] 턴 종료 시 백화 상태의 아군이 있을 때, 자신을 제외한 모든 백화 상태 아군을 (자신을 제외한 백화 상태 아군 수 * 3)만큼 체력 회복
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009101].desc
   EN: If there are surviving Pallidified allies at Turn End, all other Pallidified allies heal (# of other Pallidified allies * 3) HP
   PL: Koniec tury: jeżeli żyją Zbielali sojusznicy, wszyscy pozostali Zbielali sojusznicy przywracają (liczba pozostałych Zbielałych sojuszników x 3) HP

472. [AI · name] 응어리 치유
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009101].name
   EN: Healing Resentment
   PL: Healing Resentment

473. [AI · desc] 자신을 제외한 살아있는 아군당 자신의 방어 레벨이 1 증가
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009201].desc
   EN: Defense Level +1 for every surviving ally (not counting this unit)
   PL: Poziom Obrony +1 za każdego żyjącego sojusznika (nie licząc tej jednostki)

474. [AI · name] 쌓여가는 유기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009201].name
   EN: Cumulating Organic Material
   PL: Cumulating Organic Material

475. [AI · desc] 아군이 죽었다면, 다음 턴에 취약 1 얻음
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009202].desc
   EN: Gain 1 Fragile next turn if an ally dies
   PL: jeżeli ginie sojusznik, zyskuje 1 Kruchości w następnej turze

476. [AI · name] 붕괴한 무기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009202].name
   EN: Disintegrating Inorganic Material
   PL: Disintegrating Inorganic Material

477. [AI · desc] 자신을 제외한 살아있는 아군당 자신의 공격 레벨이 1 증가
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009301].desc
   EN: Offense Level +1 for every surviving ally (not counting this unit)
   PL: Poziom Ataku +1 za każdego żyjącego sojusznika (nie licząc tej jednostki)

478. [AI · name] 얽혀있는 유기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009301].name
   EN: Intertwined Organic Material
   PL: Intertwined Organic Material

479. [AI · desc] 아군이 죽었다면, 다음 턴에 공격 위력 감소 1 얻음
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009302].desc
   EN: Gain 1 Attack Power Down next turn if an ally dies
   PL: jeżeli ginie sojusznik, zyskuje 1 Spadek Mocy Ataku w następnej turze

480. [AI · name] 헤쳐진 무기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009302].name
   EN: Scattered Inorganic Material
   PL: Scattered Inorganic Material

481. [AI · desc] 자신의 공격으로 적을 처치했다면, 다음 턴에 모든 백화 상태의 아군에게 호흡 5 부여. 호흡 횟수 1 증가
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009401].desc
   EN: If this unit dealt the final blow, apply 5 Poise to all Pallidified allies. Apply 1 Poise Count
   PL: jeżeli to ta jednostka zadała cios kończący, nakłada 5 Oddechu wszystkim Zbielałym sojusznikom. Nakłada 1 Licznika Oddechu

482. [AI · name] 유기적인 호흡
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009401].name
   EN: Organic Breathing
   PL: Organic Breathing

483. [AI · desc] 자신의 공격으로 적을 처치했다면, 다음 턴에 모든 아군에게 보호 1, 방어 레벨 증가 2 부여
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009501].desc
   EN: If this unit dealt the final blow, apply 1 Protection and 2 Defense Level Up to all allies.
   PL: jeżeli to ta jednostka zadała cios kończący, nakłada 1 Ochrony i 2 Wzrost Poziomu Obrony wszystkim sojusznikom.

484. [AI · name] 유기적인 경화
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009501].name
   EN: Organic Hardening
   PL: Organic Hardening

485. [AI · desc] 이번 전투에서 중지 소속 아군이 사망할 때마다 공격 레벨 증가 1을 얻음 (최대 5)
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009601].desc
   EN: Every time a Middle ally is killed in this encounter, gain 1 Offense Level Up (Max 5)
   PL: za każdego sojusznika Środkowego pokonanego w tej walce zyskuje 1 Wzrost Poziomu Ataku (maks. 5)

486. [AI · name] 원한 문신
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009601].name
   EN: Vengeance Tattoo
   PL: Vengeance Tattoo

487. [AI · desc] 합 패배시 다음 턴에 빼기 코인 강화 1얻음 (턴 당 최대 2번)
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009602].desc
   EN: Upon Clash Lose, gain 1 Minus Coin Boost next turn (2 times per turn)
   PL: po przegranej w Starciu zyskuje 1 Wzmocnienia Monet Minus w następnej turze (2 razy na turę)

488. [AI · name] 사소한 원한
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009602].name
   EN: Little Vengeance
   PL: Little Vengeance

489. [AI · desc] 체력이 20%이하일 때, 배로 갚기를 사용한다. (웨이브당 한 번)
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009603].desc
   EN: Use "Multifold Retribution' at 20% or less HP. (Once per wave)
   PL: używa „Multifold Retribution” przy HP równym 20% lub mniej. (1 raz na falę)

490. [AI · name] 배로 갚기
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009603].name
   EN: Multifold Retribution
   PL: Multifold Retribution

491. [AI · desc] 중지 소속 아군 사망 시 다음 턴에 더하기 코인 강화 1을 얻음.
   źródło: Passives_Enemy-a1c5p2.json :: dataList[id=9009604].desc
   EN: When a Middle ally is killed, gain 1 Plus Coin Boost next turn.
   PL: gdy ginie sojusznik Środkowego, zyskuje 1 Wzmocnienia Monet Plus w następnej turze.

492. [AI · desc] 턴 시작 시 (자신을 제외한 살아있는 아군 수)만큼 자신의 공격 레벨과 방어 레벨이 증가
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009801].desc
   EN: At Turn Start, gain Offense Level and Defense Level by the number of surviving allies (not including this unit)
   PL: Początek tury: zyskuje Poziom Ataku i Poziom Obrony w liczbie równej liczbie żyjących sojuszników (nie licząc tej jednostki)

493. [AI · name] 억제된 백화
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009801].name
   EN: Suppressed Pallidification
   PL: Suppressed Pallidification

494. [AI · desc] 턴 시작 시 (자신을 제외한 살아있는 아군 수 x 3) 만큼 정신력을 회복한다.
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009802].desc
   EN: At Turn Start, heal SP by (# of other surviving allies x 3)
   PL: Początek tury: przywraca (liczba innych żyjących sojuszników x 3) SP.

495. [AI · name] 선장님의 명령
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009802].name
   EN: Captain's Orders
   PL: Captain's Orders

496. [AI · desc] 턴 종료 시 체력이 50% 미만이면, 다음 턴에 공격 위력 증가 1을 얻는다. (전투 당 1회 발동)
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009803].desc
   EN: Turn End: At 50%- HP, gain 1 Attack Power Up next turn. (once per encounter)
   PL: Koniec tury: przy 50% HP lub mniej zyskuje 1 Wzrost Mocy Ataku w następnej turze. (1 raz na walkę)

497. [AI · name] 주입된 증오와 미움
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009803].name
   EN: Injected Hatred and Animosity
   PL: Wstrzyknięta Nienawiść i Wrogość

498. [AI · desc] 턴 종료 시 정신력이 0 미만이면, 50% 확률로 스킬 패턴이 변경된다.
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009804].desc
   EN: Turn End: At less than 0 SP, 50% chance to change Skill patterns.
   PL: Koniec tury: przy SP poniżej 0, 50% szans na zmianę wzorca Umiejętności.

499. [AI · name] 덮쳐오는 백화
   źródło: Passives_Enemy-a1c5p3.json :: dataList[id=9009804].name
   EN: Crashing Pallidification
   PL: Crashing Pallidification

500. [AI · desc] 전투 시작 시 체력이 가장 낮은 적이라면, 피해량 +10%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011601].desc
   EN: Deal +10% damage to targets with the least HP
   PL: zadaje +10% obrażeń celom z najniższym HP

501. [AI · name] 너로...구
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011601].name
   EN: It's... you...
   PL: It's... you...

502. [AI · summary] 피해량 +10%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011601].summary
   EN: Damage +10%
   PL: zadaje +10% obrażeń

503. [AI · desc] 합 패배시, 대상의 정신력 3 피해
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011801].desc
   EN: Target takes 3 SP damage if this unit loses the clash
   PL: po przegranej w Starciu cel otrzymuje 3 obrażeń SP

504. [AI · name] ...
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011801].name
   EN: ...
   PL: ...

505. [AI · summary] 대상의 정신력 3 피해
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9011801].summary
   EN: Target takes 3 SP damage
   PL: cel otrzymuje 3 obrażeń SP

506. [AI · desc] 스킬 사용시 대상의 체력이 50%미만일 때, 스킬 위력 +1
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012001].desc
   EN: When using a Skill, if target's HP is below 50%, Skill Power +1
   PL: przy użyciu Umiejętności, jeżeli HP celu jest poniżej 50%, Moc Umiejętności +1

507. [AI · name] 정돈
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012001].name
   EN: Cleaning
   PL: Cleaning

508. [AI · summary] 스킬 위력 +1
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012001].summary
   EN: Skill Power +1
   PL: Moc Umiejętności +1

509. [AI · desc] 스킬 사용 시 대상의 체력이 50%미만일 때, 피해량 +30%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012201].desc
   EN: When using a Skill, if target's HP is below 50%, deal +30% damage
   PL: przy użyciu Umiejętności, jeżeli HP celu jest poniżej 50%, zadaje +30% obrażeń

510. [AI · name] 정리
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012201].name
   EN: Organizing
   PL: Organizing

511. [AI · summary] 피해량 +30%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012201].summary
   EN: Damage +30%
   PL: zadaje +30% obrażeń

512. [AI · desc] 스킬 사용 시 자신의 속도가 대상보다 빠르면, 합 위력 +1
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012301].desc
   EN: When using a Skill, if this unit's Speed is faster than the target's, Clash Power +1
   PL: przy użyciu Umiejętności, jeżeli Szybkość tej jednostki jest wyższa niż Szybkość celu, Moc Starcia +1

513. [AI · name] 독 안에 든 쥐
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012301].name
   EN: Dead End
   PL: Dead End

514. [AI · summary] 합 위력 +1
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012301].summary
   EN: Clash Power +1
   PL: Moc Starcia +1

515. [AI · desc] 스킬 사용 시 자신의 속도가 대상보다 빠르면, 합 위력 +1, 피해량 +20%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012501].desc
   EN: When using a Skill, if this unit's Speed is faster than the target's, gain Clash Power +1 and deal +20% damage
   PL: przy użyciu Umiejętności, jeżeli Szybkość tej jednostki jest wyższa niż Szybkość celu, Moc Starcia +1 i zadaje +20% obrażeń

516. [AI · name] 쥐사냥
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012501].name
   EN: Rat Hunt
   PL: Rat Hunt

517. [AI · summary] 합 위력 +1, 피해량 +20%
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012501].summary
   EN: Clash Power +1, deal +20% damage
   PL: Moc Starcia +1, zadaje +20% obrażeń

518. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 정신력 12 회복. 다음 턴에 방어 레벨 감소 2 얻음. (최대 1회)
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012601].desc
   EN: Turn End: if Staggered, heal 12 SP. Gain 2 Defense Level Down next turn. (one time max)
   PL: Koniec tury: jeżeli przechodzi w Oszołamienie, przywraca 12 SP. Zyskuje 2 Spadek Poziomu Obrony (maks. 1).

519. [AI · name] 최선을... 다하겠습니다
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012601].name
   EN: I Will... Do My Best
   PL: I Will... Do My Best

520. [AI · desc] 턴 종료 시 패닉 상태에서 벗어났다면, 다음 턴에 공격 위력 증가 1 얻음
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012602].desc
   EN: Turn End: if this unit recovered from Panic, gain 1 Attack Power Up next turn
   PL: Koniec tury: jeżeli dochodzi do siebie z Paniki, zyskuje 1 Wzrost Mocy Ataku w następnej turze

521. [AI · name] 죄송합니다...마님!
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012602].name
   EN: Apologies... Mistress!
   PL: Apologies... Mistress!

522. [AI · summary] 다음 턴에 공격 위력 증가 1 얻음
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9012602].summary
   EN: Gain 1 Attack Power Up next turn
   PL: zyskuje 1 Wzrost Mocy Ataku w następnej turze

523. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태에서 벗어나고 정신력 20 회복. 다음 턴에 공격 레벨 증가 1 얻음. (최대 1)
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101401].desc
   EN: Turn End: if Staggered, recover from the Staggered state and heal 20 SP. Gain 1 Offense Level Up next turn. (1 max)
   PL: Koniec tury: jeżeli przechodzi w Oszołamienie, dochodzi do siebie i przywraca 20 SP. Zyskuje 1 Wzrost Poziomu Ataku w następnej turze (maks. 1).

524. [AI · name] 제대로 치워주지...
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101401].name
   EN: I'll Clean You Up...
   PL: I'll Clean You Up...

525. [AI · desc] 대상이 자신보다 속도가 낮다면, 합 위력 +2
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101402].desc
   EN: If this unit's Speed is faster than the target's, Clash Power +2
   PL: jeżeli Szybkość tej jednostki jest wyższa niż Szybkość celu, Moc Starcia +2

526. [AI · name] 무례한 것!
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101402].name
   EN: Insolent Fool!
   PL: Insolent Fool!

527. [AI · summary] 합 위력 +2
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101402].summary
   EN: Clash Power +2
   PL: Moc Starcia +2

528. [AI · desc] 한 공격 스킬의 코인이 모두 앞면이라면, 정신력 10 회복
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101403].desc
   EN: Heal 10 SP when every Coin of an Attack Skill flips heads
   PL: przywraca 10 SP, gdy wszystkie Monety Umiejętności ataku wypadną Awersami

529. [AI · name] 마님의 소리가...!
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101403].name
   EN: The Mistress's Voice...!
   PL: The Mistress's Voice...!

530. [AI · summary] 정신력 10 회복
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101403].summary
   EN: Heal 10 SP
   PL: przywraca 10 SP

531. [AI · desc] 공격시 대상에게 침잠이 있고 대상의 정신력이 -15이하라면, 다음 턴에 공격 레벨 증가 3 얻음. (대상당 한 번)
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101404].desc
   EN: If the target has Sinking, and if the target has -15 or less SP, gain 3 Offense Level Up next turn. (once per target)
   PL: przy ataku, jeżeli cel ma Zatonięcie i SP celu wynosi -15 lub mniej, zyskuje 3 Wzrost Poziomu Ataku w następnej turze. (1 raz na cel)

532. [AI · name] 마님, 보고 계신가요?!
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9101404].name
   EN: Will You Witness Me, Mistress?!
   PL: Will You Witness Me, Mistress?!

533. [AI · desc] 패닉 유형을 변경하는 버프 획득 시, 패닉 유형이 변경되지 않음. 대신 정신력이 없는 대상에게 부여되는 효과가 부여됨
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9999998].desc
   EN: This unit's Panic Type does not change when inflicted with an effect that changes Panic Types. Instead, this unit is inflicted with an effect that is inflicted against Non-SP Units.
   PL: gdy ta jednostka zyskuje Efekt zmieniający typ Paniki, typ Paniki się nie zmienia. Zamiast tego nakładany jest efekt nakładany na jednostki bez SP.

534. [AI · name] 패닉 변경 불가
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9999998].name
   EN: Fixed Panic
   PL: Panika zablokowana

535. [AI · desc] 턴 종료 시 패닉 상태라면 정신력이 0이됨.
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9999999].desc
   EN: Turn End: if in Panic, reset SP to 0.
   PL: Koniec tury: jeżeli jest w Panice, SP wraca do 0.

536. [AI · name] 패닉 회복
   źródło: Passives_Enemy-a1c6p1.json :: dataList[id=9999999].name
   EN: Panic Recovery
   PL: Panic Recovery

537. [AI · desc] 합 진행 시, 합 위력 -1
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012801].desc
   EN: In a Clash, Clash Power -1
   PL: podczas Starcia, Moc Starcia -1

538. [AI · name] 느슨한 이행
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012801].name
   EN: Lenient Rule Fulfillment
   PL: Lenient Rule Fulfillment

539. [AI · summary] 합 위력 -1
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012801].summary
   EN: Clash Power -1
   PL: Moc Starcia -1

540. [AI · desc] [Laceration]이 있는 대상에게 적중 시 자신의 정신력 2 회복
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012802].desc ; dataList[id=9013102].desc
   EN: Heal 2 SP on self On Hit against targets with [Laceration]
   PL: przy trafieniu w cel z [Laceration] przywraca 2 SP

541. [AI · name] 혈점
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012802].name
   EN: Bloody Point
   PL: Bloody Point

542. [AI · summary] 자신의 정신력 2 회복
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9012802].summary
   EN: Heal 2 SP on self
   PL: przywraca 2 SP

543. [AI · desc] 아군이 죽음을 맞이할 때, 다음 턴부터 슬롯이 1 증가함 (최대 2)
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013001].desc ; dataList[id=9013301].desc
   EN: When an ally is defeated, gain 1 Slot next turn (max 2)
   PL: gdy sojusznik zostaje pokonany, zyskuje 1 Slot w następnej turze (maks. 2)

544. [AI · name] 전력 보강
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013001].name ; dataList[id=9013301].name ; dataList[id=9101502].name
   EN: Reinforcements
   PL: Reinforcements

545. [AI · desc] 합 진행 시, 합 위력 +1
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013101].desc
   EN: In a Clash, Clash Power +1
   PL: podczas Starcia, Moc Starcia +1

546. [AI · name] 본연의 멋
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013101].name
   EN: Natural Style
   PL: Natural Style

547. [AI · summary] 합 위력 +1
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013101].summary
   EN: Clash Power +1
   PL: Moc Starcia +1

548. [AI · name] 혈점묘화
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013102].name
   EN: Sanguine Pointillism
   PL: Sanguine Pointillism

549. [AI · desc] 합 승리 시, 자신을 포함한 모든 아군의 정신력 3 회복
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013302].desc
   EN: Clash Win: all allies, including this unit, heals 3 SP
   PL: wygrana w Starciu: wszyscy sojusznicy (łącznie z tą jednostką) przywracają po 3 SP

550. [AI · name] 예술의 한 점
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9013302].name
   EN: A Single Point of Art
   PL: A Single Point of Art

551. [AI · desc] 턴 종료 시 자신의 정신력이 -10 이하일 때, 다음 턴에 [AttackUp] 3 얻음.
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101501].desc
   EN: Turn End: if this unit's SP is at -10 or less, gain 3 [AttackUp] next turn.
   PL: Koniec tury: jeżeli SP tej jednostki wynosi -10 lub mniej, zyskuje 3 [AttackUp] w następnej turze.

552. [AI · name] 육체 시술 - 육체 증폭
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101501].name
   EN: Body Augment - Phys. Boost
   PL: Body Augment - Phys. Boost

553. [AI · desc] 아군이 죽음을 맞이할 때, 다음 턴부터 슬롯이 1 증가함 (최대 3)
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101502].desc
   EN: When an ally is defeated, gain 1 Slot next turn (max 3)
   PL: gdy sojusznik zostaje pokonany, zyskuje 1 Slot w następnej turze (maks. 3)

554. [AI · desc] 패닉 상태라면, 턴 종료 시 정신력이 0이 됨.
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101503].desc
   EN: When in Panic, reset SP to 0 at Turn End.
   PL: jeżeli jest w Panice, na koniec tury SP wraca do 0.

555. [AI · name] 육체 시술 - 쿨다운
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101503].name
   EN: Body Augment - Cooldown
   PL: Body Augment - Cooldown

556. [AI · desc] 죽은 아군 수당 다음 턴부터 [AttackDown] 2를 얻음.
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101504].desc
   EN: Every time an ally is defeated, gain 2 [AttackDown] starting next turn.
   PL: za każdego pokonanego sojusznika zyskuje 2 [AttackDown] od następnej tury.

557. [AI · name] 이럴리가 없어
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101504].name
   EN: This Can't Be
   PL: This Can't Be

558. [AI · desc] 5합 이상에서 승리할 경우, 가하는 피해량 +50%
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101505].desc
   EN: If this unit wins after 5+ Clashes, deal +50% damage
   PL: jeżeli wygrywa w 5. Starciu lub późniejszym, zadaje +50% obrażeń

559. [AI · name] 이번에는 이겼다...!
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101505].name
   EN: This Time, I Win...!
   PL: This Time, I Win...!

560. [AI · desc] 턴 시작 시 자신을 제외한 정신력이 가장 낮은 아군 2명에게 [Enhancement] 1 부여\n아군이 사망할 때마다 이번 전투동안 슬롯 수 + 1
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101601].desc
   EN: Turn Start: apply 1 [Enhancement] to 2 other allies with the least SP\nFor this Encounter, gain a Slot every time an ally is defeated
   PL: Początek tury: nakłada 1 [Enhancement] na 2 innych sojuszników z najmniejszym SP\nna czas tej walki zyskuje 1 Slot za każdym razem, gdy sojusznik zostaje pokonany

561. [AI · name] 데드레빗츠 보스?
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101601].name
   EN: Dead Rabbits Boss?
   PL: Dead Rabbits Boss?

562. [AI · desc] 적이 아군을 처치하면 다음 턴에 [Enhancement] 1, [Agility] 1을 얻음 (턴 당 최대 3)
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101604].desc
   EN: If an enemy defeats an ally, gain 1 [Enhancement] and 1 [Agility] next turn (3 times per turn)
   PL: gdy wróg pokonuje sojusznika, zyskuje 1 [Enhancement] i 1 [Agility] w następnej turze (do 3 razy na turę)

563. [AI · name] 쓸모 없는 것들...
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101604].name
   EN: Useless Fools...
   PL: Useless Fools...

564. [AI · desc] 공격 적중 시 피해량의 50%만큼 관통 추가 피해를 줌
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101605].desc
   EN: On Hit, inflict bonus Pierce damage equal to 50% of the damage dealt
   PL: przy trafieniu zadaje dodatkowe obrażenia Przebijające równe 50% zadanych obrażeń

565. [AI · name] 가시 배트
   źródło: Passives_Enemy-a1c6p2.json :: dataList[id=9101605].name
   EN: Spiked Bat
   PL: Spiked Bat

566. [AI · desc] 자신의 체력이 65% 이하가 되면, 합 승리시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음\n자신의 체력이 40% 이하가 되면, 사용시 [AttackUp] 1, [TakeHpHealIncrease]를 1 얻음\n한 번이라도 조건이 만족되면, 해당 조건으로 계속 발동됨.
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817001].desc
   EN: At less than 65% HP: gain 1 [AttackUp] and 1 [TakeHpHealIncrease] on Clash Win\nAt less than 40% HP: gain 1 [AttackUp] and 1 [TakeHpHealIncrease] On Use\nThe effects linger even after the conditions no longer apply, as long as they have been activated at least once.
   PL: przy HP 65% lub mniej: zyskuje 1 [AttackUp] i 1 [TakeHpHealIncrease] po wygranej w Starciu\nprzy HP 40% lub mniej: zyskuje 1 [AttackUp] i 1 [TakeHpHealIncrease] przy użyciu Umiejętności\npodczas gdy warunek zostanie spełniony choć raz, efekt działa nadal.

567. [AI · name] ...감
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817001].name
   EN: ...rity
   PL: ...rity

568. [AI · desc] 첫 흐트러짐 해제 이후 합 승리 시 공격 스킬 적중시 피해량의 10%만큼 추가 분노 피해를 입힘.
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817002].desc
   EN: After the first recovery from Stagger, and after Clash Win, deal 10% of the damage dealt On Hit as Wrath bonus damage.
   PL: po pierwszym dojściu do siebie z Oszołamienia, po wygranej w Starciu zadaje przy trafieniu dodatkowe obrażenia Gniewu równe 10% zadanych obrażeń.

569. [AI · name] 향...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817002].name
   EN: Dir...
   PL: Dir...

570. [AI · desc] 적 처치 시, 본체 및 부위 체력을 200 회복.\n다음 턴에 [Agility] 1, [DefenseUp] 3, [AttackUp] 2 얻음.
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817003].desc
   EN: On Kill, heal 200 HP for Core and Part.\nGain 1 [Agility], 3 [DefenseUp], and 2 [AttackUp] next turn.
   PL: przy pokonaniu wroga przywraca 200 HP Korpusowi i Części.\nzyskuje 1 [Agility], 3 [DefenseUp] i 2 [AttackUp] w następnej turze.

571. [AI · name] 포...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817003].name
   EN: Pred...
   PL: Pred...

572. [AI · desc] [AaCfPbBe]을 가지고 있는 대상 우선 공격
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817004].desc
   EN: Prioritizes targets with [AaCfPbBe]
   PL: priorytet: cele z [AaCfPbBe]

573. [AI · name] ...식
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=817004].name
   EN: ...ked
   PL: ...ked

574. [AI · desc] 턴 종료시 흐트러짐 상태가 되었을 때, 흐트러짐 상태에서 벗어나고 정신력 20 회복. 다음 턴에 공격 레벨 증가 1 얻음. (최대 1)
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013601].desc
   EN: Turn End: if Staggered, recover from the Staggered state and heal 20 SP. Gain 1 Offense Level Up next turn. (one time max)
   PL: Koniec tury: jeżeli przechodzi w Oszołamienie, dochodzi do siebie i przywraca 20 SP. Zyskuje 1 Wzrost Poziomu Ataku w następnej turze. (maks. 1)

575. [AI · name] 다...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013601].name
   EN: ies...
   PL: ies...

576. [AI · desc] 턴 종료 시 패닉 상태에서 벗어났다면, 다음 턴에 공격 위력 증가 1 얻음
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013602].desc
   EN: Turn End: if this unit recovered from Panic, gain 1 Attack Power Up next turn
   PL: Koniec tury: jeżeli dochodzi do siebie z Paniki, zyskuje 1 Wzrost Mocy Ataku w następnej turze

577. [AI · name] 치...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013602].name
   EN: Yo...
   PL: Yo...

578. [AI · desc] 대상이 자신보다 속도가 낮다면, 합 위력 +2
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013603].desc
   EN: If this unit's Speed is faster than the target's, Clash Power +2
   PL: jeżeli Szybkość tej jednostki jest wyższa niż Szybkość celu, Moc Starcia +2

579. [AI · name] 것...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013603].name
   EN: ool...
   PL: ool...

580. [AI · desc] 한 공격 스킬의 모든 코인이 적중했을 때, 코인이 모두 앞면이라면, 정신력 10 회복
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013604].desc ; dataList[id=9013804].desc
   EN: Heal 10 SP when every Coin of an Attack Skill hits heads
   PL: przywraca 10 SP, gdy wszystkie Monety Umiejętności ataku trafią Awersami

581. [AI · name] 가...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013604].name
   EN: oice...!
   PL: oice...!

582. [AI · desc] 합 진행 시, 합 위력 -1, 자신의 체력 10 피해 (이 피해로 체력이 0이 되지않음)
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013606].desc
   EN: In a Clash, Clash Power -1; take 10 HP damage on self with each Clash (this effect does not reduce this unit's HP to 0)
   PL: podczas Starcia: Moc Starcia -1 i otrzymuje 10 obrażeń HP (te obrażenia nie doprowadzą HP do 0)

583. [AI · name] 위…
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013606].name
   EN: Threa...
   PL: Threa...

584. [AI · desc] 합 패배시, 공격 레벨 증가 3 얻음. (턴 당 1회)
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013607].desc
   EN: Upon Clash Lose, gain 3 Offense Level Up. (Once per turn)
   PL: po przegranej w Starciu zyskuje 3 Wzrost Poziomu Ataku. (1 raz na turę)

585. [AI · name] 기...리
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013607].name
   EN: Opp... tta
   PL: Opp... tta

586. [AI · desc] 턴 종료 시 자신의 정신력이 -10 이하일 때, 다음 턴에 공격 레벨 증가 3 얻음.
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013701].desc
   EN: Turn End: if this unit's SP is at -10 or less, gain 3 Offense Level Up next turn.
   PL: Koniec tury: jeżeli SP tej jednostki wynosi -10 lub mniej, zyskuje 3 Wzrost Poziomu Ataku w następnej turze.

587. [AI · name] 육체...증폭
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013701].name
   EN: Bod... ...st
   PL: Bod... ...st

588. [AI · desc] 공격 스킬 사용 시 대상의 체력이 70이하일 때, 기본 위력 +1, 피해량 +20%
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013801].desc
   EN: When using an Attack Skill, if target's HP is below 70, gain Base Power +1 and deal +20% damage
   PL: przy użyciu Umiejętności ataku, jeżeli HP celu wynosi 70 lub mniej, Moc Bazowa +1 i zadaje +20% obrażeń

589. [AI · name] 정...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013801].name
   EN: Hou...
   PL: Hou...

590. [AI · desc] 사용 시 자신의 속도가 대상보다 빠르면, 합 위력 +2, 피해량 +20%
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013802].desc
   EN: When using a Skill, if this unit's Speed is faster than the target's, gain Clash Power +2 and deal +20% damage
   PL: przy użyciu Umiejętności, jeżeli Szybkość tej jednostki jest wyższa niż Szybkość celu, Moc Starcia +2 i zadaje +20% obrażeń

591. [AI · name] ...몰이
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013802].name
   EN: ...erding
   PL: ...erding

592. [AI · name] 뚜...
   źródło: Passives_Enemy-a1c6p3.json :: dataList[id=9013804].name
   EN: Tou...
   PL: Tou...

593. [AI · desc] 턴 시작 시 [Laceration]이 있는 대상이 없으면, 속도 최댓값 -2 (아군, 적군 전부 포함)
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015202].desc
   EN: Turn Start: if no one has [Laceration], Min Speed -2 (checks both allies & enemies)
   PL: Początek tury: jeżeli nikt nie ma [Laceration], Maks. Szybkość -2 (dotyczy sojuszników i wrogów)

594. [AI · name] 노쇠
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015202].name
   EN: Withered
   PL: Withered

595. [AI · desc] 공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 15%만큼 체력 회복
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015203].desc
   EN: On Hit, if the target has [Laceration], heal by 15% of damage dealt
   PL: przy trafieniu, jeżeli cel ma [Laceration], przywraca HP równe 15% zadanych obrażeń

596. [AI · name] 흡혈
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015203].name ; dataList[id=9015401].name
   EN: Bloodsucking
   PL: Bloodsucking

597. [AI · desc] 공격 종료시 대상의 [Laceration]이 8 이상이면, [HardenedBlood] 1 얻음
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015204].desc
   EN: Attack End: If the target has 8+ [Laceration], gain 1 [HardenedBlood]
   PL: po zakończeniu Ataku: jeżeli cel ma 8+ [Laceration], zyskuje 1 [HardenedBlood]

598. [AI · name] 혈액 경화
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015204].name ; dataList[id=9015402].name
   EN: Blood Coagulation
   PL: Blood Coagulation

599. [AI · desc] [BloodScissor]이 1 이상이면, 가위의 날이 강화됨.
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015205].desc
   EN: At 1+ [BloodScissor], enhance the blades of the scissor.
   PL: przy 1+ [BloodScissor], ostrza nożyc są wzmocnione.

600. [AI · name] 핏빛 가위날
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015205].name ; dataList[id=9015405].name
   EN: Blood-tinged Scissorblades
   PL: Blood-tinged Scissorblades

601. [AI · desc] 전투 시작 시, [StarvingBarberOne] 얻음
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015206].desc
   EN: Gain [StarvingBarberOne] at the start of the Encounter
   PL: Początek walki: zyskuje [StarvingBarberOne]

602. [AI · name] 굶주림과 노쇠
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015206].name
   EN: Starved and Withered
   PL: Starved and Withered

603. [AI · desc] 피격 시 자신의 [Laceration] 횟수 1 증가.\n체력이 20% 감소할 때마다 [HardenedBlood] 1 얻음.\n아군 또는 적에 혈귀가 있는 경우, 사망 시, [BloodDinner]이 30만큼 증가
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015207].desc
   EN: When hit, gain +1 [Laceration] Count.\nGain 1 [HardenedBlood] every time this unit loses 20% HP.\nIf there is a Bloodfiend on the field, regardless of whether it is an ally or an enemy, increase [BloodDinner] by 30
   PL: przy otrzymaniu trafienia zyskuje 1 Licznika [Laceration].\nzyskuje 1 [HardenedBlood] za każdym razem, gdy traci 20% HP.\njeżeli na polu bitwy znajduje się Bloodfiend — sojusznik lub wróg — przy śmierci zwiększa [BloodDinner] o 30

604. [AI · name] 피주머니
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015207].name
   EN: Bloodbag
   PL: Bloodbag

605. [AI · desc] 공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 20%만큼 체력 회복
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015401].desc
   EN: On Hit, if the target has [Laceration], heal by 20% of damage dealt
   PL: przy trafieniu, jeżeli cel ma [Laceration], przywraca HP równe 20% zadanych obrażeń

606. [AI · desc] 공격 종료시 대상의 [Laceration]이 5 이상이면, [HardenedBlood] 1 얻음
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015402].desc
   EN: Attack End: If the target has 5+ [Laceration], gain 1 [HardenedBlood]
   PL: po zakończeniu Ataku: jeżeli cel ma 5+ [Laceration], zyskuje 1 [HardenedBlood]

607. [AI · desc] - [Laceration]이 부여된 대상을 우선적으로 공격\n- 턴 종료 시 이번 턴에 피해를 주지 못한 경우, 다음 턴에 취약 2, 공격 레벨 증가 2를 얻음\n- 턴 종료 시 이번 턴에 피해를 줬다면,정신력 5 회복
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015403].desc
   EN: - Prioritizes targets with [Laceration]\nTurn End: if this unit failed to deal any damage this turn, gain 2 [Vulnerable] and 2 Offense Level Up next turn\n- Turn End: if this unit dealt damage this turn, heal 5 SP
   PL: - priorytet: cele z [Laceration]\n- Koniec tury: jeżeli nie zadała żadnych obrażeń w tej turze, zyskuje 2 [Vulnerable] i 2 Wzrost Poziomu Ataku w następnej turze\n- Koniec tury: jeżeli zadała obrażenia w tej turze, przywraca 5 SP

608. [AI · name] 피의 갈증
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015403].name
   EN: Thirst for Blood
   PL: Thirst for Blood

609. [AI · desc] 이 캐릭터가 전투에 등장해 있거나, 등장할 적 리스트에 포함되어 있으면, 1턴부터 모든 캐릭터가 받은 [Laceration] 피해만큼 [BloodDinner]이 증가함.\n이 캐릭터가 전투에 등장할 때 전장에 흩뿌려진 잠재된 피를 드러낸다.
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015404].desc
   EN: If this unit is on field, or is one of the units that can appear on this Stage, increase [BloodDinner] value by the amount of [Laceration] damage collectively received by every unit. \nWhen this unit enters the field, the sleeping blood drenching the battlefield will surface.
   PL: jeżeli ta jednostka jest na polu bitwy lub znajduje się na liście wrogów mogących się pojawić w tej walce, od 1. tury [BloodDinner] rośnie o łączną wartość obrażeń [Laceration] otrzymanych przez wszystkie jednostki.\ngdy ta jednostka pojawia się na polu bitwy, uśpiona krew przesiąkająca pole bitwy wynurza się na powierzchnię.

610. [AI · name] 혈찬
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015404].name
   EN: Bloodfeast
   PL: Bloodfeast

611. [AI · desc] [BloodScissor]이 2 이상이면, 가위의 날이 강화됨.
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015405].desc
   EN: At 2+ [BloodScissor], enhance the blades of the scissor.
   PL: przy 2+ [BloodScissor], ostrza nożyc są wzmocnione.

612. [AI · desc] 대상이 <혈귀>, <피주머니>면 피해량 +10%
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015601].desc
   EN: If the target is a <Bloodfiend> or a <Bloodbag>, deal +10% damage
   PL: jeżeli cel to <Bloodfiend> lub <Bloodbag>, zadaje +10% obrażeń

613. [AI · name] 혈귀 사냥꾼
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015601].name
   EN: Bloodfiend Hunter
   PL: Bloodfiend Hunter

614. [AI · desc] 적에게 공격 스킬 적중 시 10% 확률로 [Burst] 횟수 2 증가
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015602].desc
   EN: When hitting an enemy with an Attack Skill, 10% chance to inflict +2 [Burst] Count
   PL: przy trafieniu wroga Umiejętnością ataku 10% szans na nałożenie 2 Licznika [Burst]

615. [AI · name] 과격한 사냥법
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015602].name
   EN: Aggressive Hunting Techniques
   PL: Aggressive Hunting Techniques

616. [AI · desc] 스킬 사용 시, 대상의 [Burst]이 10 이상이면, 스킬에서 [Burst]을 부여하는 대신 피해량이 30% 증가
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015603].desc
   EN: On Skill use, if the target has 10+ [Burst], deal +30% damage instead of inflicting [Burst] with this unit's Skills
   PL: przy użyciu Umiejętności, jeżeli cel ma 10+ [Burst], zamiast nakładać [Burst] zadaje +30% obrażeń

617. [AI · name] 대 혈귀전용 망치
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015603].name
   EN: Anti-Bloodfiend Hammer
   PL: Anti-Bloodfiend Hammer

618. [AI · desc] 턴 종료시, 자신에게 [Laceration]이 있으면 [Laceration] 횟수 1 감소
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015604].desc
   EN: Turn End: if this unit has [Laceration], lose 1 [Laceration] Count
   PL: Koniec tury: jeżeli ta jednostka ma [Laceration], traci 1 Licznika [Laceration]

619. [AI · name] 지혈제
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9015604].name
   EN: Styptics
   PL: Styptics

620. [AI · desc] 합 승리시, 대상에게 [TrulyWeak] 디버프를 부여함
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016001].desc
   EN: On Clash Win, inflict [TrulyWeak]
   PL: wygrana w Starciu: nakłada debuff [TrulyWeak] na cel

621. [AI · name] 약자 표식
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016001].name
   EN: Weakling Mark
   PL: Weakling Mark

622. [AI · desc] 약자를 괴롭히는 것을 좋아함
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016002].desc
   EN: Loves bullying the weak
   PL: uwielbia znęcać się nad słabszymi

623. [AI · name] 악의 무리
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016002].name
   EN: The Wicked Caitiffs
   PL: The Wicked Caitiffs

624. [AI · desc] [TrulyWeak] 디버프를 가진 적을 공격할 때, 합 위력 1 증가
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016003].desc
   EN: Clash Power +1 when attacking an enemy with [TrulyWeak]
   PL: Moc Starcia +1 przy atakowaniu wroga z debuffem [TrulyWeak]

625. [AI · name] 비열함
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016003].name
   EN: Bullies
   PL: Bullies

626. [AI · desc] 이 캐릭터가 가하는 피해량 +15%
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016101].desc
   EN: Deals +15% damage
   PL: zadaje +15% obrażeń

627. [AI · name] 시시하지 않은 전투
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016101].name
   EN: An Encounter of Moderate Difficulty
   PL: An Encounter of Moderate Difficulty

628. [AI · desc] 현재 체력이 최대 체력의 50% 이하인 대상에게 가하는 피해량 +25%
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016102].desc
   EN: Deal +25% damage against targets with 50%- HP
   PL: zadaje +25% obrażeń celom z 50% HP lub mniej

629. [AI · name] 사람까지 잡아먹는 곰
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016102].name
   EN: The Man-eating Bear
   PL: The Man-eating Bear

630. [AI · desc] 합 진행 시 대상의 정신력이 1 감소할 수도 있음
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016103].desc
   EN: In a Clash, the opponent just might lose 1 SP, maybe
   PL: podczas Starcia przeciwnik czasem traci 1 SP — może

631. [AI · name] 무시무시함
   źródło: Passives_Enemy-a1c7p1.json :: dataList[id=9016103].name
   EN: Big & Scary
   PL: Big & Scary

632. [AI · desc] 공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 5 ~ 10% 만큼 체력 회복
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9015801].desc
   EN: On Hit, if the target has [Laceration], heal by 5~10% of damage dealt
   PL: przy trafieniu, jeżeli cel ma [Laceration], przywraca HP równe 5~10% zadanych obrażeń

633. [AI · name] 어설픈 흡혈
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9015801].name
   EN: Clumsy Bloodsucking
   PL: Clumsy Bloodsucking

634. [AI · desc] 전투 시작 시, [StarvingPriestOne] 얻음
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017101].desc
   EN: Gain [StarvingPriestOne] at the start of the Encounter
   PL: Początek walki: zyskuje [StarvingPriestOne]

635. [AI · name] 굶주림과 노쇠
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017101].name ; dataList[id=9017506].name
   EN: Starved and Withered
   PL: Starved and Withered

636. [AI · desc] 스킬 효과로 긍정적 버프 효과를 얻을 때마다 [FestivalFever] 1 얻음 (종류 별로 1회)\n\n턴 시작 시, 자신을 제외한 다른 아군의 수만큼 [FestivalFever]를 얻음 (최대 3)\n턴 종료 시, 이번 턴에 사망한 아군의 수만큼 [FestivalFever]를 잃음\n\n[FestivalFever]가 8 이상이면 강력한 스킬을 사용
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017301].desc
   EN: Gain 1 [FestivalFever] every time this unit gains positive buff with Skill effects (once per type of buff)\n\nTurn Start: gain [FestivalFever] equal to the number of other allies (max 3)\nTurn End: lose [FestivalFever] equal to the number of allies that were killed this turn\n\nTurn End: at 8+ [FestivalFever], use a powerful Skill next turn
   PL: zyskuje 1 [FestivalFever] za każdym razem, gdy efekty Umiejętności nakładają na jednostkę pozytywny Efekt (1 raz na typ Efektu)\n\nPoczątek tury: zyskuje [FestivalFever] równe liczbie innych sojuszników (maks. 3)\nKoniec tury: traci [FestivalFever] równe liczbie sojuszników poległych w tej turze\n\nKoniec tury: przy 8+ [FestivalFever] używa w następnej turze potężnej Umiejętności

637. [AI · name] 축제 소리
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017301].name
   EN: Festive Sounds
   PL: Festive Sounds

638. [AI · desc] 공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 15%만큼 체력 회복
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017302].desc
   EN: On Hit, if the target has [Laceration], heal by 15% of damage dealt
   PL: przy trafieniu, jeżeli cel ma [Laceration], przywraca HP równe 15% zadanych obrażeń

639. [AI · name] 흡혈
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017302].name ; dataList[id=9017502].name
   EN: Bloodsucking
   PL: Bloodsucking

640. [AI · desc] 공격 종료시 대상의 [Laceration]이 8 이상이면, [HardenedBlood] 1 얻음
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017303].desc
   EN: Attack End: If the target has 8+ [Laceration], gain 1 [HardenedBlood]
   PL: po zakończeniu Ataku: jeżeli cel ma 8+ [Laceration], zyskuje 1 [HardenedBlood]

641. [AI · name] 혈액 경화
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017303].name ; dataList[id=9017503].name
   EN: Blood Coagulation
   PL: Blood Coagulation

642. [AI · desc] [Laceration]이 부여된 대상을 우선적으로 공격\n턴 종료 시 이번 턴에 피해를 입히지 못한 경우, 다음 턴에 [Vulnerable] 2, [AttackUp] 2를 얻음
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017304].desc
   EN: Prioritizes targets with [Laceration]\nTurn End: if this unit failed to deal any damage this turn, gain 2 [Vulnerable] and 2 [AttackUp] next turn
   PL: priorytet: cele z [Laceration]\nKoniec tury: jeżeli nie zadała żadnych obrażeń w tej turze, zyskuje 2 [Vulnerable] i 2 [AttackUp] w następnej turze

643. [AI · name] 피의 갈증
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017304].name ; dataList[id=9017504].name
   EN: Thirst for Blood
   PL: Thirst for Blood

644. [AI · desc] 피격 시 자신의 [Laceration] 횟수 1 증가\n체력이 20% 감소할 때마다 [HardenedBlood] 1, [BloomingThorns] 2 얻음.\n아군 또는 적에 혈귀가 있는 경우, 사망 시, [BloodDinner]이 30만큼 증가
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017305].desc
   EN: When hit, gain +1 [Laceration] Count.\nGain 1 [HardenedBlood] and 2 [BloomingThorns] every time this unit loses 20% HP.\nIf there is a Bloodfiend on the field, regardless of whether it is an ally or an enemy, increase [BloodDinner] by 30 upon death
   PL: przy otrzymaniu trafienia zyskuje 1 Licznika [Laceration].\nzyskuje 1 [HardenedBlood] i 2 [BloomingThorns] za każdym razem, gdy traci 20% HP.\njeżeli na polu bitwy znajduje się Bloodfiend — sojusznik lub wróg — przy śmierci zwiększa [BloodDinner] o 30

645. [AI · name] 피주머니
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017305].name
   EN: Bloodbag
   PL: Bloodbag

646. [AI · desc] 스킬 효과로 긍정적 버프 효과를 얻을 때마다 [FestivalFever] 1 얻음 (종류 별로 1회)\n\n턴 시작 시, 자신을 제외한 다른 아군의 수만큼 [FestivalFever]를 얻음 (최대 3)\n턴 종료 시, 이번 턴에 사망한 아군의 수만큼 [FestivalFever]를 잃음\n턴 종료 시, 자신의 [FestivalFever]만큼 정신력을 회복 (정신력이 -45일 때는 발동하지 않음)\n\n턴 종료 시 [FestivalFever]가 8 이상이면 다음 턴에 강력한 스킬을 사용
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017501].desc
   EN: Gain 1 [FestivalFever] every time this unit gains positive buff with Skill effects (once per type of buff)\n\nTurn Start: gain [FestivalFever] equal to the number of other allies (max 3)\nTurn End: lose [FestivalFever] equal to the number of allies that were killed this turn\nTurn End: heal SP equal to [FestivalFever] on self (does not activate at -45 SP)\n\nTurn End: at 8+ [FestivalFever], use a powerful Skill next turn
   PL: zyskuje 1 [FestivalFever] za każdym razem, gdy efekty Umiejętności nakładają na jednostkę pozytywny Efekt (1 raz na typ Efektu)\n\nPoczątek tury: zyskuje [FestivalFever] równe liczbie innych sojuszników (maks. 3)\nKoniec tury: traci [FestivalFever] równe liczbie sojuszników poległych w tej turze\nKoniec tury: przywraca SP równe własnego [FestivalFever] (nie uruchamia się przy SP równym -45)\n\nKoniec tury: przy 8+ [FestivalFever] używa w następnej turze potężnej Umiejętności

647. [AI · name] 축제 분위기
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017501].name
   EN: Festive Mood
   PL: Festive Mood

648. [AI · desc] 공격 적중시 대상에게 [Laceration]이 있으면, 피해량의 20%만큼 체력 회복
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017502].desc
   EN: On Hit, if the target has [Laceration], heal by 20% of damage dealt
   PL: przy trafieniu, jeżeli cel ma [Laceration], przywraca HP równe 20% zadanych obrażeń

649. [AI · desc] 공격 종료시 대상의 [Laceration]이 5 이상이면, [HardenedBlood] 1 얻음
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017503].desc
   EN: Attack End: If the target has 5+ [Laceration], gain 1 [HardenedBlood]
   PL: po zakończeniu Ataku: jeżeli cel ma 5+ [Laceration], zyskuje 1 [HardenedBlood]

650. [AI · desc] - [Laceration]이 부여된 대상을 우선적으로 공격\n- 턴 종료 시 이번 턴에 피해를 입히지 못한 경우, 다음 턴에 취약 2, 공격 레벨 증가 2를 얻음\n- 턴 종료 시 이번 턴에 피해를 입혔다면, 정신력 5 회복
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017504].desc
   EN: - Prioritizes targets with [Laceration]\nTurn End: if this unit failed to deal any damage this turn, gain 2 [Vulnerable] and 2 Offense Level Up next turn\n- Turn End: if this unit dealt damage this turn, heal 5 SP
   PL: - priorytet: cele z [Laceration]\n- Koniec tury: jeżeli nie zadała żadnych obrażeń w tej turze, zyskuje 2 [Vulnerable] i 2 Wzrost Poziomu Ataku w następnej turze\n- Koniec tury: jeżeli zadała obrażenia w tej turze, przywraca 5 SP

651. [AI · desc] 이 캐릭터가 전투에 등장해 있거나, 등장할 적 리스트에 포함되어 있으면, 1턴부터 모든 캐릭터가 받은 [Laceration] 피해만큼 [BloodDinner]이 증가함.\n이 캐릭터가 전투에 등장할 때 전장에 흩뿌려진 잠재된 피를 드러낸다.
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017505].desc
   EN: If this unit is on field, or is one of the units that can appear on this Stage, increase [BloodDinner] value by the amount of [Laceration] damage collectively received by every unit. \nWhen this unit enters the field, the sleeping blood drenching the battlefield will surface.
   PL: jeżeli ta jednostka jest na polu bitwy lub znajduje się na liście wrogów mogących się pojawić w tej walce, od 1. tury [BloodDinner] rośnie o łączną wartość obrażeń [Laceration] otrzymanych przez wszystkie jednostki.\ngdy ta jednostka pojawia się na polu bitwy, uśpiona krew przesiąkająca pole bitwy wynurza się na powierzchnię.

652. [AI · name] 혈찬
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017505].name
   EN: Bloodfeast
   PL: Bloodfeast

653. [AI · desc] 전투 시작 시, [StarvingDolcineaServant] 얻음
   źródło: Passives_Enemy-a1c7p2.json :: dataList[id=9017506].desc
   EN: Gain [StarvingDolcineaServant] at the start of the Encounter
   PL: Początek walki: zyskuje [StarvingDolcineaServant]

654. [AI · desc] 흐트러짐 상태가 되었을 때, 마지막으로 공격한 대상의 [Burst] 위력과 [Burst] 횟수가 절반으로 감소함
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019501].desc
   EN: When this unit is Staggered, halve the [Burst] Potency and [Burst] Count on the target this unit hit last
   PL: gdy ta jednostka przechodzi w Oszołamienie, Siła [Burst] i Licznik [Burst] ostatnio przez nią trafionego celu maleją o połowę

655. [AI · name] 엇나간 저주
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019501].name ; dataList[id=9102201].name
   EN: Off-mark Curse
   PL: Off-mark Curse

656. [AI · desc] 턴 종료 시, 이번 턴에 스킬 적중했다면 다음 턴에 [Enhancement] 1 얻음\n자신이 스스로 사망할 경우, 다음 턴에 모든 아군에게 [Enhancement] 1 부여
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019502].desc
   EN: Turn End: If this unit hit a target this turn, gain 1 [Enhancement] next turn\nIf this unit kills itself, apply 1 [Enhancement] to all allies
   PL: Koniec tury: jeżeli ta jednostka trafiła cel w tej turze, zyskuje 1 [Enhancement] w następnej turze\njeżeli zabije się sama, nakłada 1 [Enhancement] wszystkim sojusznikom

657. [AI · name] 단지에 깃든 저주
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019502].name ; dataList[id=9019601].name ; dataList[id=9019701].name ; dataList[id=9102203].name
   EN: Jar-haunting Curse
   PL: Jar-haunting Curse

658. [AI · desc] 스킬 적중 시, 대상의 남은 [Burst] 횟수가 1이라면, [Burst] 횟수 1 증가 (턴 당 2회)\n공격 적중 시, 대상의 남은 [Burst]이 1이라면, [Burst] 2 부여 (턴 당 2회)\n자신이 스스로 사망할 경우, 모든 적에게 [Burst] 2 부여, [Burst] 횟수 1 증가
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019601].desc
   EN: On Skill hit: if target has 1 remaining [Burst] Count, inflict +1 [Burst] Count (2 times per turn)\nOn Hit: if target has 1 remaining [Burst], inflict 2 [Burst] (2 times per turn)\nIf this unit kills itself, inflict 2 [Burst] and +1 [Burst] Count on all enemies
   PL: przy trafieniu Umiejętnością: jeżeli cel ma 1 pozostałego Licznika [Burst], nakłada 1 Licznika [Burst] (2 razy na turę)\nprzy trafieniu: jeżeli cel ma 1 pozostałe [Burst], nakłada 2 [Burst] (2 razy na turę)\njeżeli jednostka zabije się sama, nakłada 2 [Burst] i 1 Licznika [Burst] wszystkim wrogom

659. [AI · desc] 스킬 적중 시, [Burst]이 4 이상인 대상이라면, 다음 턴에 [DefenseDown] 1 부여 (턴 당 3회)\n자신이 스스로 사망할 경우, 다음 턴에 모든 적에게 [DefenseDown] 3 부여
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019701].desc
   EN: On Skill hit: if target has 4+ [Burst], inflict 1 [DefenseDown] next turn (3 times per turn)\nIf this unit kills itself, inflict 3 [DefenseDown] on all enemies
   PL: przy trafieniu Umiejętnością: jeżeli cel ma 4+ [Burst], nakłada 1 [DefenseDown] w następnej turze (3 razy na turę)\njeżeli jednostka zabije się sama, nakłada 3 [DefenseDown] wszystkim wrogom

660. [AI · desc] 전투 중 피격당했을 때, 해당 턴동안 가하는 피해량 +10%\n전투 중 피격당했을 때, 합 승리시, 가하는 피해량 +20%
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019801].desc
   EN: When hit during the combat phase: +10% damage for the turn\nWhen hit during the combat phase: on Clash Win, +20% damage
   PL: przy otrzymaniu trafienia podczas fazy walki: +10% obrażeń w tej turze\nprzy otrzymaniu trafienia podczas fazy walki: po wygranej w Starciu +20% obrażeń

661. [AI · name] 그간의 피해
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019801].name ; dataList[id=9102101].name
   EN: Damage Taken
   PL: Damage Taken

662. [AI · desc] 홍루를 우선 공격함
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019802].desc
   EN: Prioritizes Hong Lu
   PL: priorytet: Hong Lu

663. [AI · name] 목표 - 가보옥
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019802].name
   EN: Target - Jia Baoyu
   PL: Target - Jia Baoyu

664. [AI · desc] 자신의 체력이 70% 이상일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면 다음 턴에 [Reduction] 1 얻음\n자신의 체력이 70% 미만일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면, 다음 턴동안 부여하는 [Laceration], [Laceration] 횟수 +1
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019803].desc
   EN: At 70%+ HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, gain 1 [Reduction] next turn\nAt less than 70% HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, inflict +1 more [Laceration] and [Laceration] Count next turn
   PL: przy 70%+ HP: na koniec tury, jeżeli nie trafiła Hong Lua Umiejętnością, zyskuje 1 [Reduction] w następnej turze\nponiżej 70% HP: na koniec tury, jeżeli nie trafiła Hong Lua Umiejętnością, nakłada w następnej turze o 1 więcej Siły [Laceration] i Licznika [Laceration]

665. [AI · name] 또렷해지는 목표
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9019803].name
   EN: Focusing on Target
   PL: Focusing on Target

666. [AI · desc] 자신의 잃은 체력 1%당 가하는 피해량 +0.5% (최대 50%)
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020001].desc
   EN: Deal +0.5% damage for every 1% missing HP on self (max 50%)
   PL: zadaje +0.5% obrażeń za każde 1% brakującego HP jednostki (maks. 50%)

667. [AI · name] 임무 수행
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020001].name
   EN: Mission Progress
   PL: Mission Progress

668. [AI · desc] 자신의 체력이 70% 이상일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면 다음 턴에 [Reduction] 1 얻음\n자신의 체력이 70% 미만일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면, 다음 턴에 [Enhancement] 1 얻음\n- 다음 턴동안 부여하는 [Laceration], [Laceration] 횟수 +1
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020002].desc
   EN: At 70%+ HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, gain 1 [Reduction] next turn\nAt less than 70% HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, gain 1 [Enhancement] next turn\n- inflict +1 more [Laceration] and [Laceration] Count next turn
   PL: przy 70%+ HP: na koniec tury, jeżeli nie trafiła Hong Lua Umiejętnością, zyskuje 1 [Reduction] w następnej turze\nponiżej 70% HP: na koniec tury, jeżeli nie trafiła Hong Lua Umiejętnością, zyskuje 1 [Enhancement] w następnej turze\n- nakłada w następnej turze o 1 więcej Siły [Laceration] i Licznika [Laceration]

669. [AI · name] 뚜렷해지는 목표
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020002].name
   EN: Honing in on Target
   PL: Honing in on Target

670. [AI · desc] 받은 피해가 최소 10 이상이어야 피해를 받음\n그 이하의 피해는 0으로 받음
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020101].desc
   EN: Can be damaged only with damages equal to or higher than 10\nAll damage under 10 is nullified
   PL: może otrzymać obrażenia tylko o wartości 10 lub wyższej\nwszystkie obrażenia poniżej 10 są niwelowane

671. [AI · name] 훈련용 인형
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020101].name
   EN: Training Dummy
   PL: Training Dummy

672. [AI · desc] 턴 종료 시 스킬 적중을 성공하지 못했으면, 성공하지 못한 턴 수만큼 다음 턴에 [ParryingResultUp] 얻음\n적에게 스킬 적중 시 누적된 값이 초기화됨
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020102].desc
   EN: Turn End: if this unit failed to hit with a Skill, gain [ParryingResultUp] next turn equal to the number of turns this unit failed to hit\nIf this unit hits an enemy with a Skill, reset the above stack
   PL: Koniec tury: jeżeli ta jednostka nie trafiła Umiejętnością, zyskuje [ParryingResultUp] w następnej turze równy liczbie tur bez trafienia\nprzy trafieniu wroga Umiejętnością powyższa liczba się resetuje

673. [AI · name] 성장하는 훈련용 인형
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020102].name
   EN: Upgradable Training Dummy
   PL: Upgradable Training Dummy

674. [AI · desc] 턴 종료 시, 공격 스킬 4개 이상에 피격 당했으면, 자신을 공격한 모든 적에게 피격당한 턴 수만큼 다음 턴에 [AttackDmgUp] 1 부여\n공격 스킬 3개 이하에 피격 당했다면, 누적된 값이 초기화됨
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020103].desc
   EN: Turn End: if this unit was hit by 4 or more Attack Skills, to all enemies that attacked this unit, apply 1 [AttackDmgUp] next turn for every turn this unit was hit\nIf this unit was hit by 3 or fewer Attack Skills, reset the above stack
   PL: Koniec tury: jeżeli ta jednostka otrzymała trafienia od 4 lub więcej Umiejętności ataku, nakłada 1 [AttackDmgUp] w następnej turze wszystkim wrogom, którzy ją zaatakowali, za każdą turę otrzymywania trafień\njeżeli otrzymała trafienia od 3 lub mniej Umiejętności ataku, powyższa liczba się resetuje

675. [AI · name] 기본기 다지기
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020103].name
   EN: Remember the Basics
   PL: Remember the Basics

676. [AI · desc] 턴 종료 시, 이번 턴에 공격이 적중했다면 다음 턴에 [Enhancement] 1 을 얻음\n대상이 홍루라면, 다음 턴에 [ParryingResultUp] 1, [AttackDmgUp] 1을 추가로 얻음
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020301].desc
   EN: Turn End: If this unit hit a target this turn, gain 1 [Enhancement] next turn\nIf the target is Hong Lu, gain 1 [ParryingResultUp] and 1 [AttackDmgUp] next turn as well
   PL: Koniec tury: jeżeli ta jednostka trafiła cel w tej turze, zyskuje 1 [Enhancement] w następnej turze\njeżeli celem jest Hong Lu, dodatkowo zyskuje 1 [ParryingResultUp] i 1 [AttackDmgUp] w następnej turze

677. [AI · name] 수월한 임무
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020301].name
   EN: Easy Money
   PL: Easy Money

678. [AI · desc] 합 패배 시, 정신력 5 감소\n흐트러짐 시, 다음 턴에 [Vulnerable] 2를 얻음 (턴 당 1회)
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020302].desc
   EN: Lose 5 SP on Clash Lose\nWhen Staggered, gain 2 [Vulnerable] next turn (once per turn)
   PL: po przegranej w Starciu traci 5 SP\nw Oszołamieniu zyskuje 2 [Vulnerable] w następnej turze (1 raz na turę)

679. [AI · name] 이게 아닌데
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9020302].name
   EN: oh no
   PL: oh no

680. [AI · desc] 전투 중 피격당했을 때, 해당 턴동안 가하는 피해량 +20%\n전투 중 합 패배시 해당 스킬로부터 받는 피해량 +15%
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102101].desc
   EN: When hit during the combat phase: +20% damage for the turn\nDuring the combat phase: On Clash Lose, take +15% damage from the Skill
   PL: przy otrzymaniu trafienia podczas fazy walki: +20% obrażeń w tej turze\npodczas fazy walki: po przegranej w Starciu otrzymuje +15% obrażeń od tej Umiejętności

681. [AI · desc] 자신의 잃은 체력 1%당 가하는 피해량 +2% (최대 100%)
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102102].desc
   EN: Deal +2% damage for every 1% missing HP on self (max 100%)
   PL: zadaje +2% obrażeń za każde 1% brakującego HP jednostki (maks. 100%)

682. [AI · name] 만취 수행
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102102].name
   EN: Plastered Training
   PL: Plastered Training

683. [AI · desc] 자신의 체력이 50% 남았을 때, 흐트러짐 상태를 해제하고 이번 턴을 종료함.\n다음 턴에 속도가 10으로 고정됨
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102103].desc
   EN: At 50% HP, recover from Stagger and end this turn.\nFix this unit's Speed to 10 next turn
   PL: przy 50% HP dochodzi do siebie z Oszołamienia i kończy tę turę.\nSzybkość w następnej turze jest ustalona na 10

684. [AI · name] 이런 이런… 딸꾹 이러면 안되겠지
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102103].name
   EN: Well, well... Hic. This won't do
   PL: Well, well... Hic. This won't do

685. [AI · desc] 자신의 체력이 70% 이상일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면, 다음 턴에 [AttackDown] 3 얻음\n자신의 체력이 70% 미만일 때, 턴 종료 시, 홍루에게 스킬이 적중하지 못했다면, 다음 턴에 [AttackUp] 6 얻음
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102104].desc
   EN: At 70%+ HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, gain 3 [AttackDown] next turn\nAt less than 70% HP: at Turn End, if this unit failed to hit Hong Lu with a Skill, gain 6 [AttackUp] next turn
   PL: przy 70%+ HP: na koniec tury, jeżeli nie trafiła Hong Lua Umiejętnością, zyskuje 3 [AttackDown] w następnej turze\nponiżej 70% HP: na koniec tury, jeżeli nie trafiła Hong Lua Umiejętnością, zyskuje 6 [AttackUp] w następnej turze

686. [AI · name] 확고해진 목표
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102104].name
   EN: Clear Target
   PL: Clear Target

687. [AI · desc] 흐트러짐 상태가 되었을 때, 마지막으로 공격한 대상의 [Burst] 위력과 [Burst] 횟수가 전부 감소
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102201].desc
   EN: When this unit is Staggered, eliminate the [Burst] Potency and [Burst] Count on the target this unit hit last
   PL: gdy ta jednostka przechodzi w Oszołamienie, eliminuje Siłę [Burst] i Licznik [Burst] ostatnio przez nią trafionego celu

688. [AI · desc] 적중시 대상의 ([Burst] 위력 + [Burst] 횟수)가 5 이상이면, [DefenseDown] 1 부여 (턴 당 최대 5)
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102202].desc
   EN: On Hit, if the target has 5+ ([Burst] Potency + [Burst] Count), inflict 1 [DefenseDown] (5 times per turn)
   PL: przy trafieniu, jeżeli (Siła [Burst] celu + Licznik [Burst] celu) wynosi 5 lub więcej, nakłada 1 [DefenseDown] (do 5 razy na turę)

689. [AI · name] 주귀 단지
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102202].name
   EN: Cursed Spirit Jar
   PL: Cursed Spirit Jar

690. [AI · desc] 턴 종료 시, 등장하고 진행된 턴 수에 따라 모든 적에게 [Poison]을 부여함 (최대 5)\n자신이 스스로 사망할 경우, 다음 턴에 모든 적에게 (진행된 턴 x 5)만큼 [Poison]을 부여함 (최대 25), [Burst] 횟수 2 증가
   źródło: Passives_Enemy-a1c8p1.json :: dataList[id=9102203].desc
   EN: Turn End: against all enemies, inflict [Poison] equal to the number of turns that passed since this unit joined the battle (max 5)\nIf this unit kills itself, apply (# of turns x 5) [Poison] and inflict +2 [Burst] Count on all enemies next turn (max 25)
   PL: Koniec tury: nakłada [Poison] wszystkim wrogom równy liczbie tur od dołączenia tej jednostki do walki (maks. 5)\njeżeli jednostka zabije się sama, nakłada (liczba tur x 5) [Poison] wszystkim wrogom w następnej turze (maks. 25) oraz 2 Licznika [Burst]

691. [AI · desc] 턴 시작 시, (이번 전투 동안 적에게 스킬 공격으로 피해를 받은 횟수/2)만큼 [DefenseUp] 얻음 (최대 10)\n\n처음으로 흐트러진 이후에는 이 효과가 사라지고, 다음 턴 부터 턴 시작 시 [DefenseDown] 10 얻음
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020501].desc
   EN: Turn Start: gain [DefenseUp] equal to (number of times this unit was hit by the enemies' Skill Attacks / 2) (max 10)\n\nLose this effect when Staggered for the first time; then, at the next Turn Start, gain 10 [DefenseDown]
   PL: na Początku tury zyskuje [DefenseUp] równy (liczba trafień otrzymanych od Umiejętności ataku wrogów w tej walce / 2) (maks. 10)\n\npo pierwszym przejściu w Oszołamienie efekt ten znika, a na Początku tury od następnej tury zyskuje 10 [DefenseDown]

692. [AI · name] 실험 목표 - 생장
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020501].name
   EN: Experiment Goal - Maturation
   PL: Experiment Goal - Maturation

693. [AI · desc] 체력이 최대 상태가 아니면 턴 시작 시, 잃은 체력의 80%만큼 자신의 체력을 회복\n- 회복할 때마다 이 패시브의 효과가 절반으로 감소 (최소 10%까지 감소, 체력을 1 이상 회복하는 경우에만 적용됨)\n- 흐트러짐 상태에서는 이 효과가 발동하지 않음\n\n처음으로 흐트러진 이후 또는 회복 효과가 최소가 되면 매 턴 시작 시 [Vulnerable] 3 얻음
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020601].desc
   EN: Turn Start: if this unit isn't at max HP, heal 80% of the missing HP\n- With every healing, halve the healing effect of this Passive by half (halves down to 10% minimum; applies only when this unit heals more than 1 HP)\n- Does not activate when Staggered\n\nAfter this unit is Staggered for the first time, or when the healing effect is reduced to its minimum, gain 3 [Vulnerable] at every Turn Start
   PL: na Początku tury, jeżeli HP nie jest pełne, przywraca HP równe 80% brakującego HP\n- przy każdym przywróceniu efekt tego Pasywu maleje o połowę (spada do minimum 10%; dotyczy tylko przywrócenia co najmniej 1 HP)\n- nie uruchamia się w Oszołamieniu\n\npo pierwszym przejściu w Oszołamienie albo po spadnięciu efektu przywracania do minimum zyskuje 3 [Vulnerable] na każdym Początku tury

694. [AI · name] 실험 목표 - 발아
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020601].name
   EN: Experiment Goal - Germination
   PL: Experiment Goal - Germination

695. [AI · desc] 이번 전투에서 체력이 0이 되는 피해를 받았을 때, 다음 턴까지 체력이 1로 유지되고 피해량 +50% (전투당 1회)\n\n흐트러짐 상태에서는 이 효과가 발동하지 않음
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020701].desc
   EN: When this unit takes damage that brings its HP down to 0, and maintain this unit's HP at 1 until the next turn; deal +50% damage (once per Encounter)\n\nDoes not activate when Staggered
   PL: gdy w tej walce ta jednostka otrzymuje obrażenia sprowadzające HP do 0, jej HP pozostaje równe 1 do następnej tury; zadaje +50% obrażeń (1 raz na walkę)\n\nnie uruchamia się w Oszołamieniu

696. [AI · name] 실험 목표 - 만발
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020701].name
   EN: Experiment Goal - Blossom
   PL: Experiment Goal - Blossom

697. [AI · desc] [OminousTalisman]을 적에게 부여할 때마다 자신의 정신력 10을 소모함\n\n[OminousTalisman]을 보유한 대상에게 가하는 피해량이 (0 - 자신의 정신력)%만큼 증가 (최대 30%, 최소 0%)
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020801].desc
   EN: Whenever this unit inflicts [OminousTalisman] against an enemy, lose 10 SP\n\nAgainst targets with [OminousTalisman], deal +(0 - SP on self)% damage (max 30%, min 0%)
   PL: za każdym razem, gdy nakłada [OminousTalisman] wrogowi, traci 10 SP\n\nwobec celów z [OminousTalisman] zadaje +(0 - SP jednostki)% obrażeń (maks. 30%, min. 0%)

698. [AI · name] 부적술사
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020801].name
   EN: Talisman Sorcerer
   PL: Talisman Sorcerer

699. [AI · desc] 사망 시, [OminousTalisman]이 없는 무작위 적에게 [OminousTalisman] 10 부여\n- 모든 적이 [OminousTalisman]을 보유하였다면, 대신 모든 적의 [OminousTalisman] 1 감소
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020802].desc
   EN: On death, apply 10 [OminousTalisman] against a random enemy without [OminousTalisman]\n- If all enemies already have [OminousTalisman], then reduce all enemies' [OminousTalisman] by 1 instead
   PL: przy śmierci nakłada 10 [OminousTalisman] losowemu wrogowi bez [OminousTalisman]\n- jeżeli wszyscy wrogowie już mają [OminousTalisman], zamiast tego zmniejsza [OminousTalisman] wszystkich wrogów o 1

700. [AI · name] 불길함 전이
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020802].name
   EN: Proliferating Misfortune
   PL: Proliferating Misfortune

701. [AI · desc] [OminousTalisman]을 적에게 부여할 때 대상이 이미 [OminousTalisman]을 보유하였다면, 대상이 보유한 [OminousTalisman]을 1~2만큼 소모하고 그 수치만큼 이번 턴과 다음 턴에 [DefenseDown] 부여
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020803].desc
   EN: When inflicting [OminousTalisman] on an enemy, if the target already has [OminousTalisman], consume 1~2 [OminousTalisman] on the target and inflict the same value as [DefenseDown] Stacks to the target this turn and next turn
   PL: gdy nakłada [OminousTalisman] wrogowi, jeżeli cel już posiada [OminousTalisman], zużywa 1–2 [OminousTalisman] celu i nakłada tyle samo [DefenseDown] temu celowi w tej turze i następnej

702. [AI · name] 사특한 기운
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020803].name ; dataList[id=9020903].name
   EN: Wicked Energy
   PL: Wicked Energy

703. [AI · desc] [OminousTalisman]을 적에게 부여할 때마다 자신의 정신력 10을 소모함\n\n[OminousTalisman]을 보유한 대상에게 가하는 피해량이 (10 - 자신의 정신력)%만큼 증가 (최대 50%, 최소 0%)
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020901].desc
   EN: Whenever this unit inflicts [OminousTalisman] against an enemy, lose 10 SP\n\nAgainst targets with [OminousTalisman], deal +(10 - SP on self)% damage (max 50%, min 0%)
   PL: za każdym razem, gdy nakłada [OminousTalisman] wrogowi, traci 10 SP\n\nwobec celów z [OminousTalisman] zadaje +(10 - SP jednostki)% obrażeń (maks. 50%, min. 0%)

704. [AI · name] 뛰어난 부적술사
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020901].name
   EN: Skilled Talisman Sorcerer
   PL: Skilled Talisman Sorcerer

705. [AI · desc] 턴 시작 시 자신의 체력이 50% 이하면, 무작위 사특한 주살승을 1명 희생하여 (자신의 최대 체력 10% + 희생한 대상의 최대 체력 50%)만큼 체력을 회복, 25만큼 정신력을 회복, 흐트러짐 상태에서 해제됨 (턴당 1회)
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020902].desc
   EN: Turn Start: at 50% or less HP, sacrifice a random Wicked Deathrite Monk to heal (10% of this unit's HP + 50% of the sacrificed unit's HP) HP, heal 25 SP, and recover from Stagger (once per turn)
   PL: na Początku tury, przy HP równym 50% lub mniej, poświęca losowego Wicked Deathrite Monk, by przywrócić HP równe (10% Maks. HP tej jednostki + 50% Maks. HP poświęconej jednostki), przywraca 25 SP i dochodzi do siebie z Oszołamienia (1 raz na turę)

706. [AI · name] 흡혼요법
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020902].name
   EN: Soul Siphon Technique
   PL: Soul Siphon Technique

707. [AI · desc] [OminousTalisman]을 적에게 부여할 때 대상이 이미 [OminousTalisman]을 보유하였다면, 대상이 보유한 [OminousTalisman]을 최대 3만큼 소모하고 그 수치만큼 이번 턴과 다음 턴에 [DefenseDown] 부여
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9020903].desc
   EN: When inflicting [OminousTalisman] on an enemy, if the target already has [OminousTalisman], consume up to 3 [OminousTalisman] on the target and inflict the same value as [DefenseDown] Stacks to the target this turn and next turn
   PL: gdy nakłada [OminousTalisman] wrogowi, jeżeli cel już posiada [OminousTalisman], zużywa do 3 [OminousTalisman] celu i nakłada tyle samo [DefenseDown] temu celowi w tej turze i następnej

708. [AI · desc] 대상이 홍루라면, 피해량 +10%
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9021001].desc
   EN: Deal +10% damage against Hong Lu
   PL: zadaje +10% obrażeń Hong Lu

709. [AI · name] 가주 후보 견제
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9021001].name
   EN: Rival Candidate
   PL: Rival Candidate

710. [AI · desc] 전투 중 누적으로 자신의 [Charge] 횟수 10을 소모할 때마다, [Charge] 1 얻음\n턴 종료 시, [Charge]이 2 이상이면, 다음 턴에 [ParryingResultUp] 1 얻음
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9021002].desc
   EN: Gain 1 [Charge] every time this unit consumes 10 cumulative [Charge] Count in this Encounter\nTurn End: At 2+ [Charge], gain 1 [ParryingResultUp] next turn
   PL: zyskuje 1 [Charge] za każde 10 Licznika [Charge] łącznie zużyte przez jednostkę w tej walce\nna koniec tury, przy 2+ [Charge], zyskuje 1 [ParryingResultUp] w następnej turze

711. [AI · name] 사(史)제 충전 회로
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9021002].name
   EN: Shi(史) Family Charge Circuitry
   PL: Shi(史) Family Charge Circuitry

712. [AI · desc] 대상의 [Burst] 6 당, 피해량 +5% (최대 10%)
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9021003].desc
   EN: Deal +5% damage for every 6 [Burst] on target (Max 10%)
   PL: zadaje +5% obrażeń za każde 6 [Burst] celu (maks. 10%)

713. [AI · name] 충전 회로 발동
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9021003].name
   EN: Charge Circuitry Activation
   PL: Charge Circuitry Activation

714. [AI · desc] 턴 종료 시, 자신의 [Charge]이 3 이상이면, 다음 턴에 [DefenseDown] 3, [AttackDmgUp] 1 얻음
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9021004].desc
   EN: Turn End: at 3+ [Charge], gain 3 [DefenseDown] and 1 [AttackDmgUp] next turn
   PL: Koniec tury: przy 3+ [Charge], zyskuje 3 [DefenseDown] i 1 [AttackDmgUp] w następnej turze

715. [AI · name] 과부하
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9021004].name
   EN: Overload
   PL: Overload

716. [AI · desc] 턴 종료 시, 자신의 [Charge]이 5 이상이면, 다음 턴에 [DefenseDown] 4, [AttackDmgUp] 3 얻음
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9021201].desc
   EN: Turn End: at 5+ [Charge], gain 4 [DefenseDown] and 3 [AttackDmgUp] next turn
   PL: Koniec tury: przy 5+ [Charge], zyskuje 4 [DefenseDown] i 3 [AttackDmgUp] w następnej turze

717. [AI · name] 심한 과부하
   źródło: Passives_Enemy-a1c8p2.json :: dataList[id=9021201].name
   EN: Severe Overload
   PL: Severe Overload

718. [AI · desc] 턴 시작 시, [Breath] 5 획득, [Breath] 횟수 2 증가\n전투 시작 단계에서 [Breath] 상태인 아군이 스킬을 사용하여 적에게 치명타 피해를 입힐 경우, 다음 턴 시작 시 랜덤 아군에게 [Breath] 위력 5 부여, [Breath] 횟수 2 증가. (턴 당 1회 발동)
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021301].desc
   EN: Turn Start: gain 5 [Breath] and +2 [Breath] Count\nCombat Start: if an ally with [Breath] Critically Hits an enemy with a Skill, apply 5 [Breath] Potency and +2 [Breath] Potency to a random ally at the next Turn Start (once per turn)
   PL: na Początku tury zyskuje 5 [Breath] i 2 Licznika [Breath]\nna etapie początku walki, jeżeli sojusznik z [Breath] zada wrogowi trafienie krytyczne Umiejętnością, na następnym Początku tury nakłada losowemu sojusznikowi 5 Siły [Breath] i 2 Licznika [Breath]. (uruchamia się 1 raz na turę)

719. [AI · name] 네잎클로버
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021301].name
   EN: Four-leaf Clover
   PL: Four-leaf Clover

720. [AI · desc] 체력 50% 이하일 시, [Laceration]이 있는 적에게 공격 적중 시, 상대의 [Laceration] 당 자신의 전체 체력의 1% 만큼 회복 (최대 10 %, 전투 당 1회 발동)
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021302].desc
   EN: At 50%- HP: On Hit against enemies with [Laceration], heal 1% HP for every [Laceration] on target (max 10%; once per Encounter)
   PL: przy 50% HP lub mniej: przy trafieniu wrogów z [Laceration], przywraca 1% całkowitego HP za każdy [Laceration] celu (maks. 10%; 1 raz na walkę)

721. [AI · name] 맛있는 살점
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021302].name
   EN: Tasty Flesh
   PL: Tasty Flesh

722. [AI · desc] 전 턴에 [VibrationExplosion]을 시켰다면, 다음 턴에 [Enhancement] 1, [AttackDmgUp] 1 얻음
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021701].desc
   EN: If this unit triggered [VibrationExplosion] last turn, gain 1 [Enhancement] and 1 [AttackDmgUp] next turn
   PL: jeżeli ta jednostka uruchomiła [VibrationExplosion] w poprzedniej turze, zyskuje 1 [Enhancement] i 1 [AttackDmgUp] w następnej turze

723. [AI · name] 규율 집행 - 준비 단계
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021701].name
   EN: Esecuzione della Regola - Preparation Stage
   PL: Esecuzione della Regola - Preparation Stage

724. [AI · desc] 흐트러진 적에게 피해량 +10%\n전 턴에 적을 흐트러뜨렸다면, 다음 턴에 합 승리 후 스킬 적중시 [Vibration] 2 부여 (턴 당 2회)
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021702].desc
   EN: Deal +10% damage against Staggered enemies\nIf an enemy was Staggered in the last turn: for the next turn, inflict 2 [Vibration] On Hit with a Skill after Clash Win (2 times per turn)
   PL: zadaje +10% obrażeń Oszołomionym wrogom\njeżeli w poprzedniej turze któryś wróg przeszedł w Oszołamienie: w następnej turze nakłada 2 [Vibration] przy trafieniu Umiejętnością po wygranej w Starciu (2 razy na turę)

725. [AI · name] 규율 집행 - 아랫턱 부수기
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021702].name
   EN: Esecuzione della Regola - Crush the Lower Jaw
   PL: Esecuzione della Regola - Crush the Lower Jaw

726. [AI · desc] 죽은 아군이 1명 이상이라면, 다음 턴부터 [ParryingResultUp] 1 얻음
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021703].desc
   EN: If 1 or more ally has been defeated, gain 1 [ParryingResultUp] starting next turn
   PL: jeżeli został pokonany co najmniej 1 sojusznik, zyskuje 1 [ParryingResultUp] od następnej tury

727. [AI · name] 어긋난 규율
   źródło: Passives_Enemy-a1c8p3.json :: dataList[id=9021703].name
   EN: Regola Infranta
   PL: Regola Infranta

728. [AI · desc] 살아있는 적 수당 앞면 확률 2% 증가. (최대 95%)
   źródło: Passives_Enemy-a1c951.json :: dataList[id=9010101].desc
   EN: Every surviving enemy gives this unit +2% chance to flip Heads. (Max 95%)
   PL: każdy żyjący wróg daje tej jednostce +2% szansy na wyrzucenie Orła. (maks. 95%)

729. [AI · name] 싱싱한 인간이움
   źródło: Passives_Enemy-a1c951.json :: dataList[id=9010101].name
   EN: Fresh Human-omes!
   PL: Fresh Human-omes!

730. [AI · desc] 턴 종료 시 살아있는 적보다 살아있는 아군이 적을 때, 다음 턴에 [Agility] 1, [Enhancement] 1을 얻음.
   źródło: Passives_Enemy-a1c951.json :: dataList[id=9010102].desc
   EN: Turn End: when there are more surviving enemies than surviving allies, gain 1 [Agility] and 1 [Enhancement] next turn.
   PL: Koniec tury: gdy żyjących wrogów jest więcej niż żyjących sojuszników, zyskuje 1 [Agility] i 1 [Enhancement] w następnej turze.

731. [AI · name] 내 몫이움
   źródło: Passives_Enemy-a1c951.json :: dataList[id=9010102].name
   EN: Mine-omes
   PL: Mine-omes

732. [AI · desc] 메인 타겟에게 부정적인 효과가 3개 이상이면, 최종 위력 +1
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103601].desc
   EN: If the main target has 3+ types of negative effects, Final Power +1
   PL: jeżeli główny cel ma 3+ typy negatywnych efektów, Moc Końcowa +1

733. [AI · name] 약지 아비의 작품
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103601].name
   EN: The Ring Nursefather's Artwork
   PL: The Ring Nursefather's Artwork

734. [AI · desc] 흐트러졌을 경우 다음 턴에 흐트러짐을 해제하고 [Binding] 2 얻음\n이후 매 턴 시작 시 [Vulnerable] 2 , [Enhancement] 1 얻음
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103801].desc
   EN: When Staggered, recover from Stagger next turn and gain 2 [Binding]\nEvery subsequent Turn Start: gain 2 [Vulnerable] and 1 [Enhancement]
   PL: przy Oszołamieniu dochodzi do siebie z Oszołamienia w następnej turze i zyskuje 2 [Binding]\nnastępnie na każdym Początku tury zyskuje 2 [Vulnerable] i 1 [Enhancement]

735. [AI · name] 뼈대에 묶인 매듭
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103801].name
   EN: Bonebound Knot
   PL: Bonebound Knot

736. [AI · desc] 합 승리시 [PinkRibbon_Ishmael] 1 부여
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103802].desc
   EN: Clash Win: inflict 1 [PinkRibbon_Ishmael]
   PL: po wygranej w Starciu: nakłada 1 [PinkRibbon_Ishmael]

737. [AI · name] 분홍 리본
   źródło: Passives_Enemy-a1c9p1.json :: dataList[id=9103802].name
   EN: Pink Ribbons
   PL: Pink Ribbons

738. [AI · desc] 턴동안 자신이 [BurstPoison]을 소모 시켜 수치를 0으로 만들었으면, 다음 턴에 [PenetrateDamageUp] 1 얻음 (최대 2)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9021501].desc ; dataList[id=9102302].desc
   EN: For a turn, if this unit reduced the target's [BurstPoison] down to 0 Stack, gain 1 [PenetrateDamageUp] next turn (max 2)
   PL: w ciągu tury, jeżeli jednostka zredukowała Licznik [BurstPoison] celu do 0, zyskuje 1 [PenetrateDamageUp] w następnej turze (maks. 2)

739. [AI · name] 기회는 지금
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9021501].name
   EN: Now's Our Chance
   PL: Now's Our Chance

740. [AI · desc] 대상에게 [BurstPoison]이 있으면, 자신의 [SnakeStance]당 가하는 피해량 +2.5% (최대 7.5%)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9021502].desc
   EN: If target has [BurstPoison], deal +2.5% damage for every [SnakeStance] on self (max 7.5%)
   PL: jeżeli cel ma [BurstPoison], zadaje +2.5% obrażeń za każde [SnakeStance] jednostki (maks. 7.5%)

741. [AI · name] 사독(蛇毒)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9021502].name
   EN: Snake Venom
   PL: Snake Venom

742. [AI · desc] [WideAreaRampage] 공격을 할 때, 같은 대상을 공격했다면 피해량 +20%, 부여하는 [Burst] 위력 혹은 [Burst] 횟수 +1
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102301].desc
   EN: When using an [WideAreaRampage] attack, when attacking the same target, deal +20% damage and inflict +1 more [Burst] Potency or Count
   PL: przy ataku [WideAreaRampage], atakując tego samego celu, zadaje +20% obrażeń i nakłada o 1 więcej Siły albo Licznika [Burst]

743. [AI · name] 약점이 보인다
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102301].name
   EN: I See Your Weakness
   PL: I See Your Weakness

744. [AI · name] 기회가 보인다
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102302].name
   EN: I Spy an Opportunity
   PL: I Spy an Opportunity

745. [AI · desc] 대상에게 [BurstPoison]이 있으면, 자신의 [SnakeStance]당 가하는 피해량 +5% (최대 15%)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102303].desc
   EN: If target has [BurstPoison], deal +5% damage for every [SnakeStance] on self (max 15%)
   PL: jeżeli cel ma [BurstPoison], zadaje +5% obrażeń za każde [SnakeStance] jednostki (maks. 15%)

746. [AI · name] 사극독(蛇極毒)
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102303].name
   EN: Snake Deathvenom
   PL: Snake Deathvenom

747. [AI · desc] 흐트러짐이 풀릴 때, [Enhancement] 1 얻음
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102601].desc
   EN: When recovering from Stagger, gain 1 [Enhancement]
   PL: gdy dochodzi do siebie z Oszołamienia, zyskuje 1 [Enhancement]

748. [AI · name] 각오
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102601].name
   EN: Determination
   PL: Determination

749. [AI · desc] 스테이지 입장 시, 수업으로 얻는 지/용/인의 합에 비례하여 [StudyStatSinclair] 획득
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102602].desc
   EN: Upon entering the Stage, gain [StudyStatSinclair] based on the sum of Zhi, Yong, and Ren gained from classes
   PL: przy wejściu na etap zyskuje [StudyStatSinclair] zależnie od sumy Zhi, Yong i Ren zdobytych na zajęciach

750. [AI · name] 수업의 성과
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102602].name
   EN: Fruits of Education
   PL: Fruits of Education

751. [AI · desc] 턴 시작 시, 흐트러짐 상태면 흐트러짐 해제하고 [StudySignSinclair] 획득(전투 당 1회)\n- 이후 모든 스킬 사용 시, 파괴 불가 코인으로 변경됨
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102603].desc
   EN: Turn Start: if this unit is Staggered, recover from Stagger; then, gain [StudySignSinclair] (once per Encounter)\n- Every Skill used after this activates becomes Unbreakable Coins
   PL: na Początku tury, jeżeli jednostka jest w Oszołamieniu, dochodzi do siebie z Oszołamienia, a następnie zyskuje [StudySignSinclair] (1 raz na walkę)\n- każda Umiejętność użyta po uruchomieniu tego efektu ma Niezniszczalne Monety

752. [AI · name] 내면에 귀를 기울인다면…
   źródło: Passives_Enemy-cultivation.json :: dataList[id=9102603].name
   EN: If I lend my ear to the inner self...
   PL: If I lend my ear to the inner self...

753. [AI · desc] 자신의 [Breath] 횟수가 1이면, [Breath] 횟수가 감소하지 않는 대신 자신의 체력 10 감소 (이 효과로 흐트러지지 않고, 체력이 1 미만이 되지 않음)\n\n기본 스킬의 크리티컬 피해량이 (자신의 잃은 체력 비율 / 2)만큼 증가함 (최대 50%)
   źródło: Passives_Enemy-exme.json :: dataList[id=9105701].desc
   EN: At 1 [Breath] Count, lose 10 HP instead of losing [Breath] Count (this effect cannot Stagger this unit and does not drop this unit's HP below 1)\n\nDeal +(missing HP percentage on self / 2) damage on Critical Hit using Base Skills (max 50%)
   PL: przy 1 Liczniku [Breath] zamiast tracić Licznik [Breath] traci 10 HP (ten efekt nie Oszołomi jednostki i nie obniży jej HP poniżej 1)\n\nUmiejętnościami bazowymi zadaje +((procent brakującego HP jednostki) / 2) obrażeń przy trafieniu krytycznym (maks. 50%)

754. [AI · name] 살수본위
   źródło: Passives_Enemy-exme.json :: dataList[id=9105701].name
   EN: Bearing of a Salsu
   PL: Bearing of a Salsu

755. [AI · desc] 자신의 스킬 및 코인 효과로 [Breath] 위력을 얻을 때, [Breath]이 없거나 [Breath] 위력이 가장 낮은 아군 1명에게 [Breath] 1 부여 (턴당 최대 5회)\n\n턴 시작 시 전장에 김삿갓이 있으면, [SlashDamageUp] 1 얻고 자신의 [Laceration] 횟수 2 증가
   źródło: Passives_Enemy-exme.json :: dataList[id=9105702].desc
   EN: When gaining [Breath] Potency using this unit's own Skills and Coin effects, apply 1 [Breath] on an ally that does not have [Breath] or has the lowest [Breath] Potency (5 times per turn)\n\nTurn Start: If Bamboo-hatted Kim is on the field, gain 1 [SlashDamageUp] and +2 [Laceration] Count
   PL: zyskując Siłę [Breath] efektami własnych Umiejętności i Monet, nakłada 1 [Breath] sojusznikowi bez [Breath] albo z najniższą Siłą [Breath] (maks. 5 razy na turę)\n\nna Początku tury, jeżeli Kim w Bambusowym Kapeluszu jest na polu walki, zyskuje 1 [SlashDamageUp] i nakłada +2 Licznika [Laceration]

756. [AI · name] 함께 쉬었던 숨
   źródło: Passives_Enemy-exme.json :: dataList[id=9105702].name
   EN: A Breath Taken Together
   PL: A Breath Taken Together

757. [AI · desc] 합 패배 시 [RegretSCorp] 1 얻음
   źródło: Passives_Enemy-exme.json :: dataList[id=9105703].desc
   EN: On Clash Lose, gain 1 [RegretSCorp]
   PL: po przegranej w Starciu zyskuje 1 [RegretSCorp]

758. [AI · name] 지끈거리는 기억
   źródło: Passives_Enemy-exme.json :: dataList[id=9105703].name
   EN: Headsplitting Memory
   PL: Headsplitting Memory

759. [AI · desc] 자신이 사망했으면, 다음 턴 시작 시 모든 검계 소속 아군에게 [Breath] 5 부여, [Breath] 횟수 2 증가\n\n턴 시작 시 [Breath] 위력이 20 이상이면, 맨 왼쪽 슬롯에 ‘연참’ 장착
   źródło: Passives_Enemy-exme.json :: dataList[id=9105704].desc ; dataList[id=9105804].desc
   EN: If this unit is defeated, apply 5 [Breath] and +2 [Breath] Count on all Blade Lineage allies at the next Turn Start\n\nTurn Start: At 20+ [Breath] Potency, equip "Slash Series" on the leftmost Slot
   PL: jeżeli jednostka zostanie pokonana, na następnym Początku tury nakłada 5 [Breath] i +2 Licznika [Breath] wszystkim sojusznikom z Linii Miecza\n\nna Początku tury przy 20+ Siły [Breath] wyposaża „Slash Series” w skrajnie lewy Slot

760. [AI · name] 마지막 숨
   źródło: Passives_Enemy-exme.json :: dataList[id=9105704].name ; dataList[id=9105804].name
   EN: The Last Breath
   PL: The Last Breath

761. [AI · desc] 턴 시작 시 체력 3% 회복\n체력이 50% 미만이면 체력 5% 추가 회복
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7104701].desc ; dataList[id=7105101].desc ; dataList[id=7105501].desc
   EN: Turn Start: heal 3% HP\nAt less than 50% HP, heal 5% additional HP
   PL: na początku tury: przywraca 3% HP\nprzy mniej niż 50% HP, dodatkowo przywraca 5% HP

762. [AI · name] HP탄
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7104701].name ; dataList[id=7105101].name ; dataList[id=7105501].name
   EN: HP Bullets
   PL: HP Bullets

763. [AI · desc] 턴 시작 시, [AttackDmgUp] 2, [Vulnerable] 2 얻음.
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105001].desc
   EN: Turn Start: Gain 2 [AttackDmgUp] and 2 [Vulnerable].
   PL: na początku tury: zyskuje 2 [AttackDmgUp] i 2 [Vulnerable].

764. [AI · name] 과부하 HP탄
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105001].name ; dataList[id=7105801].name
   EN: Overloaded HP Bullet
   PL: Overloaded HP Bullet

765. [AI · desc] 턴 시작 시, 체력이 소모되어 있다면 전체 체력의 25% 회복 (최대 3회)
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105002].desc
   EN: Turn Start: if this unit's HP is not at full, heal 25% HP (3 times max)
   PL: na początku tury: jeżeli HP jednostki nie jest pełne, przywraca 25% HP (maks. 3 razy)

766. [AI · name] HP 앰플 주입
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105002].name
   EN: HP Ampule Injection
   PL: HP Ampule Injection

767. [AI · desc] 대상보다 체력이 높다면, 합 위력 (대상과의 체력 차이 / 50) 만큼 추가 (최대 3)\n합 위력 증가[TabExplain] 효과를 받았으면, 공격 종료 후 [Vulnerable] 1 얻음
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105102].desc
   EN: If this unit has more HP than the target, gain Clash Power +(HP difference / 50) (max 3)\nIf this unit gained Clash Power from the above effect, gain 1 [Vulnerable] after Attack End
   PL: jeżeli HP tej jednostki jest wyższe niż celu, zyskuje Moc Starcia +(różnica HP / 50) (maks. 3)\njeżeli jednostka zyskała Moc Starcia dzięki powyższemu efektowi, po zakończeniu ataku zyskuje 1 [Vulnerable]

768. [AI · name] 탱고 양념장
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105102].name
   EN: Tango Marinade
   PL: Tango Marinade

769. [AI · desc] 뒷면 적중 시 [Sinking] 3 부여
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105502].desc
   EN: On Tails Hit, inflict 3 [Sinking]
   PL: przy trafieniu Rewersem, nakłada 3 [Sinking]

770. [AI · name] 흘러오는 우울
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105502].name
   EN: Floods of Sorrow
   PL: Floods of Sorrow

771. [AI · desc] 턴 종료 시, 자신의 정신력 5 감소
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105503].desc
   EN: Turn End: Lose 5 SP
   PL: na koniec tury: traci 5 Poczytalności

772. [AI · name] 넘쳐흐르는 슬픔
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105503].name
   EN: Overflowing Sorrow
   PL: Overflowing Sorrow

773. [AI · desc] 턴 시작 시 체력 5% 회복
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105701].desc
   EN: Turn Start: Heal 5% HP.
   PL: na początku tury: przywraca 5% HP.

774. [AI · name] 회복 앰플 주입
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105701].name
   EN: Healing Ampule Injection
   PL: Healing Ampule Injection

775. [AI · desc] 턴 시작시, [AttackDmgUp]2, [Vulnerable] 2 얻음
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105801].desc
   EN: Turn Start: Gain 2 [AttackDmgUp] and 2 [Vulnerable]
   PL: na początku tury, zyskuje 2 [AttackDmgUp] i 2 [Vulnerable]

776. [AI · desc] 체력이 25% 미만이면 전체 체력의 40%까지 회복 (최대 1회)
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105802].desc
   EN: At less than 25% HP, heal up to 40% of max HP (1 time max)
   PL: przy mniej niż 25% HP, przywraca do 40% Maks. HP (maks. 1 raz)

777. [AI · name] 긴급 앰플 투약
   źródło: Passives_Enemy-mr7-extreme.json :: dataList[id=7105802].name
   EN: Emergency Ampule Administration
   PL: Emergency Ampule Administration

778. [AI · desc] 턴 종료 시, 자신이 이번 턴에 피해를 받지 않았으면 다음 턴에 [Agility] 2 얻음\n자신이 공격 대상보다 속도가 빠르면, 속도 차이 1 당 스킬 피해량 +5% (최대 50%)
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128901].desc
   EN: Turn End: if this unit did not take damage this turn, gain 2 [Agility] next turn\nIf this unit's Speed is faster than the attack target's, deal +5% damage for every 1 Speed difference (max 50%)
   PL: na koniec tury, jeżeli jednostka nie otrzymała obrażeń w tej turze, zyskuje 2 [Agility] w następnej turze\njeżeli Szybkość jednostki jest wyższa niż Szybkość celu ataku, zadaje +5% obrażeń za każdą 1 różnicę Szybkości (maks. 50%)

779. [AI · name] 주의 분산
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128901].name
   EN: Diversion
   PL: Diversion

780. [AI · desc] 일방 공격 적중 시, [NervousImpairment] 1 부여
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128902].desc
   EN: On Hit with an Unopposed Attack, inflict 1 [NervousImpairment]
   PL: przy trafieniu Atakiem Jednostronnym, nakłada 1 [NervousImpairment]

781. [AI · name] 도포된 검
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128902].name
   EN: Dipped Blade
   PL: Dipped Blade

782. [AI · desc] 턴 시작시 생존한 아군 1명 당 정신력 3 회복
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128903].desc
   EN: Turn Start: heal 3 SP for every surviving ally
   PL: na początku tury, przywraca 3 SP za każdego ocalałego sojusznika

783. [AI · name] 심해 숭배
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=128903].name
   EN: Abyssal Worship
   PL: Abyssal Worship

784. [AI · desc] [Sinking]이 없는 대상에게 공격 적중 시 부여하는 [Sinking] 위력 부여값 +1
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102701].desc
   EN: Inflict +1 more [Sinking] Potency On Hit against targets without [Sinking]
   PL: nakłada o 1 więcej Siły [Sinking] przy trafieniu celów bez [Sinking]

785. [AI · name] 심해의 공포
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102701].name ; dataList[id=9102801].name
   EN: Abyssal Horror
   PL: Abyssal Horror

786. [AI · desc] [Sinking]이 없는 대상에게 공격 적중 시 부여하는 [Sinking] 위력 부여값 +2
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102801].desc
   EN: Inflict +2 more [Sinking] Potency On Hit against targets without [Sinking]
   PL: nakłada o 2 więcej Siły [Sinking] przy trafieniu celów bez [Sinking]

787. [AI · desc] [NetherseaBrandUnit] 위에 있을 경우, 합 위력이 2만큼 증가하고 공격 적중 시 부여하는 [NervousImpairment] 부여값이 2배로 증가
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102802].desc
   EN: When on top of [NetherseaBrandUnit]: gain Clash Power +2 and double the amount of [NervousImpairment] inflicted On Hit
   PL: gdy jednostka znajduje się na [NetherseaBrandUnit]: zyskuje Moc Starcia +2, a nakładane przy trafieniu [NervousImpairment] są podwojone

788. [AI · name] 명흔 낙원
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102802].name ; dataList[id=9102904].name ; dataList[id=9103003].name ; dataList[id=9103101].name
   EN: Nethersea Brand Utopia
   PL: Nethersea Brand Utopia

789. [AI · desc] [WaitingforCommandMod] 상태에서는 피해를 입기 전까지 공격 스킬을 사용하지 않음\n\n[WaitingforCommandMod] 상태에서 피해를 입을 시, [ParticipationMod] 상태에 돌입하여 다음 턴부터 공격 스킬을 사용
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102901].desc
   EN: When in [WaitingforCommandMod], does not use Attack Skills until taking damage.\n\nWhen this unit takes damage while in [WaitingforCommandMod], enter [ParticipationMod] and start using Attack Skills starting next turn
   PL: w stanie [WaitingforCommandMod] nie używa Umiejętności ataku, dopóki nie otrzyma obrażeń.\n\ngdy jednostka otrzyma obrażenia w stanie [WaitingforCommandMod], przechodzi w stan [ParticipationMod] i od następnej tury używa Umiejętności ataku

790. [AI · name] 명령 대기
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102901].name
   EN: Standby
   PL: Standby

791. [AI · desc] [ParticipationMod] 상태에서 턴 시작 시,\n- [NervousImpairment]이 15 미만인 모든 적에게 [NervousImpairment] 3 부여\n- 속도 최솟값, 최댓값 3 증가\n- 잃은 체력 10%당 [AttackUp] 1 얻음 (최대 8)\n\n[ParticipationMod] 상태에서 턴 종료 시, 최대 체력의 10%만큼 고정 체력 피해를 입음
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102902].desc
   EN: Turn Start in [ParticipationMod]:\n- Inflict 3 [NervousImpairment] to all enemies with less than 15 [NervousImpairment]\n- Min & Max Speed +3\nGain 1 [AttackUp] for every 10% missing HP (max 8)\n\nTurn End in [ParticipationMod]: take fixed damage equal to 10% HP
   PL: na początku tury w stanie [ParticipationMod]:\n- nakłada 3 [NervousImpairment] wszystkim wrogom z mniej niż 15 [NervousImpairment]\n- Minimalna i Maksymalna Szybkość +3\nzyskuje 1 [AttackUp] za każde 10% brakującego HP (maks. 8)\n\nna koniec tury w stanie [ParticipationMod], otrzymuje stałe obrażenia równe 10% HP

792. [AI · name] 참전
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102902].name
   EN: Combat-Ready
   PL: Combat-Ready

793. [AI · desc] 대상과 합을 진행하거나 일방 공격 적중 시, 대상에게 [NervousImpairment] 2 부여\n- 자신이 [NetherseaBrandUnit] 위에 있을 경우, [NervousImpairment] 1 추가로 부여
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102903].desc
   EN: When Clashing with the target, or On Hit with an Unopposed attack, inflict 2 [NervousImpairment]\n- If this unit is on top of [NetherseaBrandUnit], inflict 1 more [NervousImpairment]
   PL: podczas Starcia z celem albo przy trafieniu Atakiem Jednostronnym, nakłada 2 [NervousImpairment] na cel\n- jeżeli jednostka znajduje się na [NetherseaBrandUnit], nakłada dodatkowo 1 [NervousImpairment]

794. [AI · name] 생존 반사
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102903].name
   EN: Survival Reflexes
   PL: Survival Reflexes

795. [AI · desc] [NetherseaBrandUnit] 위에 있을 경우, 최종 위력과 코인 위력이 각각 2만큼 증가하고 공격 적중 시 부여하는 [NervousImpairment] 부여값이 2배로 증가
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9102904].desc
   EN: When on top of [NetherseaBrandUnit]: gain Final Power +2 and Coin Power +2, and double the amount of [NervousImpairment] inflicted On Hit
   PL: gdy jednostka znajduje się na [NetherseaBrandUnit]: zyskuje Moc Końcowa +2 i Moc Monety +2, a nakładane przy trafieniu [NervousImpairment] są podwojone

796. [AI · desc] 모든 속성 내성 -0.5
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103001].desc
   EN: -0.5 to all Affinity Resistances
   PL: -0.5 do wszystkich Odporności Afiniczności

797. [AI · name] 심층 인지
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103001].name
   EN: In-depth Cognition
   PL: In-depth Cognition

798. [AI · desc] 사망 시 다음 턴에 자신의 진영에 [NetherseaBrandUnit]을 생성한다.
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103002].desc
   EN: On death, generate [NetherseaBrandUnit] in the allied units' territory next turn.
   PL: po śmierci, tworzy [NetherseaBrandUnit] na terenie jednostek sojuszniczych w następnej turze.

799. [AI · name] 확산 본능
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103002].name
   EN: Propagatory Instinct
   PL: Propagatory Instinct

800. [AI · desc] [NetherseaBrandUnit] 위에 있을 경우, 최종 위력과 코인 위력이 각각 1만큼 증가하고 공격 적중 시 부여하는 [NervousImpairment] 부여값이 2배로 증가
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103003].desc
   EN: When on top of [NetherseaBrandUnit]: gain Final Power +1 and Coin Power +1, and double the amount of [NervousImpairment] inflicted On Hit
   PL: gdy jednostka znajduje się na [NetherseaBrandUnit]: zyskuje Moc Końcowa +1 i Moc Monety +1, a nakładane przy trafieniu [NervousImpairment] są podwojone

801. [AI · desc] 공격 스킬이 가장 가까운 대상을 메인 타겟으로 지정하며, 앞에 있는 순서대로 서브 타겟을 지정\n\n\n[NetherseaBrandUnit] 위에 있을 경우,\n- 제일 멀리 떨어진 대상을 타겟으로 지정하고 모든 스킬 코인이 [SuperCoin]으로 변경됨\n- 최종 위력과 코인 위력이 각각 2만큼 증가하고 공격 적중 시 부여하는 [NervousImpairment] 부여값이 2배로 증가
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103101].desc
   EN: Attack Skills designate the closest enemy as the main target, and select sub-targets from the front\n\n\nWhen on top of [NetherseaBrandUnit]...\n- Designates the furthest enemy as the target, and converts all coins to [SuperCoin]s\n- Gain Final Power +2 and Coin Power +2; double the amount of [NervousImpairment] inflicted On Hit
   PL: Umiejętności ataku wyznaczają najbliższego wroga jako główny cel i wybierają cele drugorzędne od przodu\n\n\ngdy jednostka znajduje się na [NetherseaBrandUnit]...\n- wyznacza najdalszego wroga jako cel, a wszystkie Monety Umiejętności zmieniają się w [SuperCoin]y\n- zyskuje Moc Końcowa +2 i Moc Monety +2; nakładane przy trafieniu [NervousImpairment] są podwojone

802. [AI · summary] [NetherseaBrandUnit] 위에 있을 경우, 스킬이 강화됨
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103101].summary
   EN: When on top of [NetherseaBrandUnit], enhance Skills
   PL: gdy jednostka znajduje się na [NetherseaBrandUnit], Umiejętności są wzmocnione

803. [AI · desc] 속도가 1로 고정되며, [NetherseaBrandUnit]이 등장할 수 있는 전투에서 비활성화 상태로 배치됨\n\n전장에 [NetherseaBrandUnit]이 등장하면 활성화되어 피해를 받을 수 있는 상태로 변경됨\n- 피해를 받아 체력이 1이 되면, 성도의 손이 가동되어 전장의 [NetherseaBrandUnit]을 전부 제거. 이 효과 발동 시, 다음 턴 동안 성도의 손이 비활성화됨\n- 자신을 메인 타겟으로 한 스킬의 피해만 받으며, 그 외의 피해를 받지 않음\n- 비활성화 상태가 되면 보유한 효과를 전부 제거하고 체력이 최대로 변경
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103201].desc
   EN: This unit's Speed is fixed to 1. Spawns in an inactive state in battles that [NetherseaBrandUnit] may appear.\n\nWhen [NetherseaBrandUnit] appears on the battlefield, this unit becomes active and damageable.\n- When this unit's HP drops to 1 from damage, trigger Hand of the Saint and remove all [NetherseaBrandUnit] from the battlefield. When this effect triggers, Hand of the Saint becomes inactive for the next turn.\n- This unit takes damage only from Skills mainly targeting this unit, and it takes no other damage.\n- When it becomes inactive, it removes all effects from self and heals back to max HP.
   PL: Szybkość jednostki jest stała: 1. pojawia się w stanie nieaktywnym w walkach, w których może wystąpić [NetherseaBrandUnit].\n\ngdy [NetherseaBrandUnit] pojawi się na polu walki, jednostka staje się aktywna i podatna na obrażenia.\n- gdy HP jednostki spadnie do 1 od obrażeń, uruchamia Hand of the Saint i usuwa całe [NetherseaBrandUnit] z pola walki. po uruchomieniu tego efektu, Hand of the Saint jest nieaktywna przez następną turę.\n- jednostka otrzymuje obrażenia tylko od Umiejętności celujących głównie w tę jednostkę i nie otrzymuje żadnych innych obrażeń.\n- gdy przechodzi w stan nieaktywny, usuwa wszystkie swoje efekty i przywraca HP do maksimum

804. [AI · name] 잔해 제거
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103201].name
   EN: Debris Removal
   PL: Debris Removal

805. [AI · summary] 전장의 [NetherseaBrandUnit]을 전부 제거
   źródło: Passives_Enemy-pilgrimage.json :: dataList[id=9103201].summary
   EN: Remove all [NetherseaBrandUnit] on the battlefield
   PL: usuwa całe [NetherseaBrandUnit] z pola walki

806. [AI · desc] [PanicChangeLock] 효과가 적용되며,\n정신력이 0 미만으로 내려가지 않음\n\n이번 전투에서 흑운회 제3조장 미네에게 다음 효과 적용\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 E.G.O 스킬과 합 진행 시, 합 위력 -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 E.G.O 스킬로 받는 피해량 +(150/코인 수)%</u></b></mark></color>
   źródło: Passives_Enemy-schema.json :: dataList[id=600201].desc
   EN: Apply the [PanicChangeLock] effect\n\nSP does not drop below 0\n\nIn this Encounter, apply the following effects on Mine, Patriarch of the Kurokumo Clan's Third Family:\n- <color=#ff6000><mark=#ff000040><b><u>In a Clash against Slash E.G.O Skills, Clash Power -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Take +(150 / # of Coins)% damage from Slash E.G.O Skills</u></b></mark></color>
   PL: stosuje efekt [PanicChangeLock],\nPoczytalność nie spada poniżej 0\n\nw tej walce stosuje następujące efekty na Mine, Patriarsze Trzeciej Rodziny Klanu Kurokumo:\n- <color=#ff6000><mark=#ff000040><b><u>w Starciu przeciwko Umiejętnościom E.G.O atrybutu Cięcia, Moc Starcia -5</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +(150 / liczba monet)% obrażeń od Umiejętności E.G.O atrybutu Cięcia</u></b></mark></color>

807. [AI · flavor] “도상적으로 구축된 표상. 이 훈련을 통해 많은 걸 체험해볼 수 있을 거야. 특히 관리자, 당신은 유독 이 훈련에 잘 맞거든.”\n“시지프 탑이 건재했다면, 당신의 시스템은 어떤 모습이었을까?”
   źródło: Passives_Enemy-schema.json :: dataList[id=600201].flavor ; dataList[id=600405].flavor ; dataList[id=600508].flavor ; dataList[id=600605].flavor ; dataList[id=601305].flavor
   EN: "A series of representations, crafted in groupings of schema. There's a great deal you can experience through this training, so.. bon courage, Manager. You in particular, well... I must say this suits you especially well."\n\n"If Sisyphe Tower were still standing, I wonder what form your iteration of the system would've taken?"
   PL: „Ciąg reprezentacji, zbudowany w grupowaniu schematów. Przez ten trening można doświadczyć bardzo wiele, więc... powodzenia, Menedżerze. Zwłaszcza Tobie, cóż... powiem, że pasuje to do Ciebie szczególnie dobrze.”\n\n„Gdyby Wieża Syzyfa wciąż stała, zastanawiam się, jaką formę przyjęłaby Twoja wersja systemu?”

808. [AI · name] 도상구축
   źródło: Passives_Enemy-schema.json :: dataList[id=600201].name ; dataList[id=600405].name ; dataList[id=600508].name ; dataList[id=600605].name ; dataList[id=601305].name
   EN: Schemacraft
   PL: Schemacraft

809. [AI · desc] 세 번째 턴 시작 시, 스킬 슬롯에 ‘발도 자세’를 장착하고 이번 턴 동안 반복하여 사용\n- 해당 턴 시작 시, (25 + 자신의 잃은 체력 비율/2)만큼 [SharpSensibility] 얻음 (소수점 버림)\n- 해당 턴 동안 <color=#ff6000><mark=#ff000040><b><u>수감자의 기본 공격 가중치가 1인 E.G.O 스킬에 1회 피격되면, ‘발도 자세’가 취소되고</u></b></mark></color> 다음 효과 적용\n(피격 판정은 스킬당 1회)\n· [SharpSensibility]가 0으로 변경됨\n· 모든 E.G.O 자원 +1\n· 다음 턴 동안 [Vulnerable] 5 얻고 ‘쿠모기리’와 ‘공간참’의 합 위력 -5\n- 이후 두 턴마다 반복하며, <color=#ff6000><mark=#ff000040><b><u>패턴을 반복할 때마다 취소에 필요한 피격 횟수 +1 (최대 +3)</u></b></mark></color>\n\n‘발도 자세’를 장착한 턴 종료 이후 다음 턴 시작 시, ‘쿠모기리’ 사용\n\n이번 전투에서 처음으로 체력이 50% 이하가 되었을 때 턴이 즉시 종료되고,\n자신과 쥰을 제외한 자신 진영 흑운회 소속이 다섯 미만이면, 능숙한 흑운회 조직원, 나른한 흑운회 조직원을 합하여 다섯 명까지 불러옴 (새롭게 등장한 적들은 정신력이 30인 상태로 등장)\n\n패턴 변경 이후로는 다음의 효과가 적용됨\n- 가하는 피해량 +(자신의 잃은 체력 비율)% (최대 100%)\n- ‘쿠모기리’가 ‘공간참’으로 변경됨
   źródło: Passives_Enemy-schema.json :: dataList[id=600202].desc
   EN: Turn 3 Start: This unit equips "Battō Shisei" in its Skill Slots and uses it repeatedly during this turn\n- Said Turn Start: Gain (25 + (missing HP percentage on self) / 2)[SharpSensibility] (rounded down)\n- During said turn, <color=#ff6000><mark=#ff000040><b><u>when hit once by a Sinner's E.G.O Skill with 1 base Atk Weight, cancel "Ready to Draw"</u></b></mark></color> and activate the following effects (each Skill only counts as hitting once):\n  · Change [SharpSensibility] to 0\n  · Gain +1 for all E.G.O Resource\n  · Gain 5 [Vulnerable] for the next turn; Clash Power -5 for "Kumogiri" and "Rend Space"\n- Repeat the above every 2 turns. <color=#ff6000><mark=#ff000040><b><u>Every time this unit enters this pattern, +1 to the number of hits required to cancel "Ready to Draw" (max +3)</u></b></mark></color>\n\nTurn Start: If this unit had "Battō Shisei" equipped at last Turn End, use "Kumogiri"\n\nWhen this unit's HP drops to 50% or below for the first time in this Encounter, immediately end the turn; then, if there are fewer than 5 "Kurokumo Clan" allies other than this unit and Jun, summon up to 5 allies comprised of Adept Kurokumo Henchwoman and Tired Kurokumo Henchwoman.\n(above units are summoned at 30 SP)\n\nAfter entering a different pattern, gain the following effects:\n- Deal +(missing HP percentage on self)% damage (max 100%)\n- Replace "Kumogiri" with "Rend Space"
   PL: na początku 3. tury jednostka wyposaża „Battō Shisei” w slotach Umiejętności i używa go wielokrotnie w tej turze\n- na początku tamtej tury, zyskuje (25 + (procent brakującego HP jednostki) / 2)[SharpSensibility] (zaokrąglone w dół)\n- w tamtej turze, <color=#ff6000><mark=#ff000040><b><u>gdy zostanie trafiona 1 raz Umiejętnością E.G.O Grzesznika o bazowej Wadze Ataku 1, „Battō Shisei” zostaje anulowane</u></b></mark></color> i stosowane są następujące efekty (każda Umiejętność liczy się jako jedno trafienie):\n  · [SharpSensibility] zmienia się na 0\n  · zyskuje +1 wszystkich zasobów E.G.O\n  · zyskuje 5 [Vulnerable] na następną turę; Moc Starcia „Kumogiri” i „Rend Space” -5\n- powtarza powyższe co 2 tury. <color=#ff6000><mark=#ff000040><b><u>za każdym razem, gdy jednostka wchodzi w ten wzór, liczba trafień wymaganych do anulowania „Battō Shisei” rośnie o 1 (maks. +3)</u></b></mark></color>\n\nna początku tury: jeżeli jednostka miała wyposażone „Battō Shisei” na koniec poprzedniej tury, używa „Kumogiri”\n\ngdy HP jednostki po raz pierwszy w tej walce spadnie do 50% lub mniej, tura natychmiast się kończy; następnie, jeżeli jest mniej niż 5 sojuszników „Kurokumo Clan” poza tą jednostką i Jun, przywołuje do 5 sojuszników: Adept Kurokumo Henchwoman i Tired Kurokumo Henchwoman.\n(wymienione jednostki pojawiają się z 30 Poczytalności)\n\npo zmianie wzoru zyskuje następujące efekty:\n- zadaje +(procent brakującego HP jednostki)% obrażeń (maks. 100%)\n- zamienia „Kumogiri” w „Rend Space”

810. [AI · flavor] 흑운회의 초대 조장이 창시한 흑운회 고유의 발도술. 검은 구름 속에서 번개가 번쩍이듯, 언제 어디에서 검격이 날아들지 알 수 없다.
   źródło: Passives_Enemy-schema.json :: dataList[id=600202].flavor
   EN: The Kurokumo Clan owes its signature sword-drawing technique to its very first Patriarch. Keep a wary eye on the bank of black clouds all you like, but you will never predict where the flash of the lightning-fast sword will strike, or when.
   PL: Sztukę dobywania miecza, znak rozpoznawczy Klanu Kurokumo, stworzył jego pierwszy Patriarcha. Możesz wpatrywać się w czarne chmury, jak chcesz, ale nigdy nie przewidzisz, gdzie i kiedy błyskawicznie szybkie ostrze uderzy.

811. [AI · name] 발도술[쿠로쿠모]
   źródło: Passives_Enemy-schema.json :: dataList[id=600202].name
   EN: Battōjutsu [Kurokumo]
   PL: Battōjutsu [Kurokumo]

812. [AI · summary] 두 턴마다 ‘발도 자세’ 후 ‘쿠모기리’ 사용\n‘발도 자세’는 E.G.O 스킬에 피격되면 취소\n체력 50% 이하 시 조직원 소환, 가하는 피해량이 증가
   źródło: Passives_Enemy-schema.json :: dataList[id=600202].summary
   EN: Every 2 turns, use "Battō Shisei" followed by "Kumogiri"\n"Battō Shisei" Skill is canceled when hit by E.G.O Skills\nAt 50%- HP, summon allies and deal more damage
   PL: co 2 tury używa „Battō Shisei”, a następnie „Kumogiri”\n„Battō Shisei” zostaje anulowane po trafieniu Umiejętnością E.G.O\nprzy 50%- HP przywołuje sojuszników i zadaje więcej obrażeń

813. [AI · desc] 자신을 포함하여 자신과 동일한 진영의 흑운회 소속이 이번 전투 동안 [BlackCloudBladeEnemy] 1 얻음\n- 효과 적용 대상의 체력이 전투에서 처음으로 50% 이하가 되면, [EngageToBattleEnemy] 1을 추가로 얻음\n\n<color=#ff6000><mark=#ff000040><b><u>자신과 동일한 진영의 흑운회 소속이 사망할 때마다 흑운회 제3조장 미네의 속도 최솟값, 최댓값 +1 (각각 최대 5)</u></b></mark></color>
   źródło: Passives_Enemy-schema.json :: dataList[id=600203].desc
   EN: Allied "Kurokumo Clan" units, including this unit, gain 1 [BlackCloudBladeEnemy] for the Encounter\n- When an affected unit's HP drops 50% or below for the first time in this Encounter, additionally gain 1 [EngageToBattleEnemy]\n\n<color=#ff6000><mark=#ff000040><b><u>Whenever an allied "Kurokumo Clan" unit is defeated, Min & Max Speed +1 for Mine, Patriarch of the Kurokumo Clan's Third Family (max +5 each)</u></b></mark></color>
   PL: sojusznicze jednostki „Kurokumo Clan”, włączając tę jednostkę, zyskują 1 [BlackCloudBladeEnemy] na czas walki\n- gdy HP objętej efektem jednostki po raz pierwszy w tej walce spadnie do 50% lub mniej, dodatkowo zyskuje 1 [EngageToBattleEnemy]\n\n<color=#ff6000><mark=#ff000040><b><u>za każdym razem, gdy sojusznicza jednostka „Kurokumo Clan” zostaje pokonana, Minimalna i Maksymalna Szybkość Mine, Patriarchy Trzeciej Rodziny Klanu Kurokumo +1 (każda maks. +5)</u></b></mark></color>

814. [AI · flavor] 남부에서 동부까지 세력을 뻗친 흑운회는 여러 조로 구성되어 있다. 그중 하나의 집단으로서 의미를 갖는 것은 제1조부터 제4조까지다. 이들은 각 조장에 따라 같은 조직임에도 서로 다른 면모를 갖는다.\n\n제1조장은 흑운회를 다스리고, 제2조장은 흑운회의 가장 날카로운 검이 되었으며, 제3조장은 칼싸움과 살육을 즐겨 싸움판을 찾아다닌다. 반면 제4조장은 어느 날 실종되어 그 행방이 묘연하다.
   źródło: Passives_Enemy-schema.json :: dataList[id=600203].flavor
   EN: The Kurokumo Clan's reach extends from the South of the City all the way to the East. Its subsidiaries are many, but only the First through the Fourth have each acquired an identity of their own. In the character of each, one may recognize the hand of its Patriarch.\n\nThe First rules the Clan. The Second became its keenest blade. The Third enjoys a good battle of blades and the slaughter that comes with it, going wherever there's plenty of both. As for the Fourth... one day the Fourth simply vanished. To where, no one can say.
   PL: Zasięg Klanu Kurokumo sięga od Południa Miasta aż po Wschód. Jego odgałęzień jest wiele, ale dopiero od Pierwszej do Czwartej Rodziny każda zyskała własną tożsamość. W charakterze każdej z nich można rozpoznać rękę jej Patriarchy.\n\nPierwsza rządzi Klanem. Druga stała się jego najostrzejszym ostrzem. Trzecia lubi dobre bitwy na ostrza i rzeź, która z nimi przychodzi, i trafia tam, gdzie jest ich pod dostatkiem. A Czwarta... pewnego dnia Czwarta po prostu zniknęła. Dokąd — nikt nie wie.

815. [AI · name] 흑운회 제3조장
   źródło: Passives_Enemy-schema.json :: dataList[id=600203].name
   EN: Patriarch of the Third Family, a Kurokumo Clan Subsidiary
   PL: Mine, Patriarcha Trzeciej Rodziny Klanu Kurokumo

816. [AI · desc] 이번 전투에서 흑운회 부조장 쥰에게 다음 효과 적용\n- 최대 체력 +75%, 흐트러짐 선 하나 제거 (30%)\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>\n- 자신의 체력이 처음으로 50% 이하가 되었을 때 턴이 즉시 종료되고,\n자신을 제외한 자신 진영 흑운회 소속이 다섯 미만이면 결연한 흑운회 조직원, 긴장한 흑운회 조직원을 합하여 다섯 명까지 불러옴 (새롭게 등장한 적들은 정신력이 30인 상태로 등장)
   źródło: Passives_Enemy-schema.json :: dataList[id=600405].desc
   EN: In this Encounter, apply the following effects on Kurokumo Clan Captain Jun:\n- Max HP +75%, Remove one Stagger Threshold (30%)\n- <color=#ff6000><mark=#ff000040><b><u>Take +50% damage from Slash Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>\n- If this unit's HP has dropped to 50% or below for the first time, the turn ends immediately;\nIf this unit has fewer than 5 "Kurokumo Clan" allies on the field (excluding this unit), summon up to 5 allies (combining <noparse>Determined</noparse> Kurokumo Henchmen and Tense Kurokumo Henchmen; newly-summoned units enter the field with 30 SP)
   PL: w tej walce stosuje następujące efekty na Kurokumo Clan Captain Jun:\n- Maks. HP +75%, usunięcie jednego Progu Oszołomienia (30%)\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +50% obrażeń od Umiejętności Cięcia (w przypadku Umiejętności E.G.O, zamiast tego +100% obrażeń)</u></b></mark></color>\n- gdy HP jednostki po raz pierwszy spadnie do 50% lub mniej, tura natychmiast się kończy;\njeżeli na polu jest mniej niż 5 sojuszników „Kurokumo Clan” (poza tą jednostką), przywołuje do 5 sojuszników (łącznie <noparse>Determined</noparse> Kurokumo Henchmen i Tense Kurokumo Henchmen; nowo przywołane jednostki wchodzą na pole z 30 Poczytalności)

817. [AI · desc] 이번 전투에서 리카르도에게 다음 효과 적용\n- 최대 체력 +25%, 흐트러짐 선 하나 제거(25%)\n- <color=#ff6000><mark=#ff000040><b><u>타격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>\n- 정신력이 0 미만으로 내려가지 않음\n- 자신과 동일한 진영의 중지 소속이 사망할 때마다 리카르도의 속도 최솟값, 최댓값 +1 (각각 최대 3)\n- ‘다들 집합’ 사용 시, 아군 2명을 추가로 소환
   źródło: Passives_Enemy-schema.json :: dataList[id=600508].desc
   EN: In this Encounter, apply the following effects on Ricardo:\n- Max HP +25%, Remove one Stagger Threshold (25%)\n- <color=#ff6000><mark=#ff000040><b><u>Take +50% damage from Blunt Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>\n- SP does not drop below 0\n- Min & Max Speed +1 every time this unit's ally from "The Middle" is killed (max 3 each)\n- Upon using the "Assemble" Skill, summon 2 more allies
   PL: w tej walce stosuje następujące efekty na Ricardo:\n- Maks. HP +25%, usunięcie jednego Progu Oszołomienia (25%)\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +50% obrażeń od Umiejętności Uderzenia (w przypadku Umiejętności E.G.O, zamiast tego +100% obrażeń)</u></b></mark></color>\n- Poczytalność nie spada poniżej 0\n- Minimalna i Maksymalna Szybkość +1 za każdym razem, gdy ginie sojusznik tej jednostki ze „The Middle” (każda maks. 3)\n- po użyciu Umiejętności „Assemble”, przywołuje 2 dodatkowych sojuszników

818. [AI · desc] 이번 전투에서 작은 아우 베르너에게 다음 효과 적용\n- 최대 체력 +25%\n- <color=#ff6000><mark=#ff000040><b><u>타격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>
   źródło: Passives_Enemy-schema.json :: dataList[id=600605].desc
   EN: In this Encounter, apply the following effects on Little Brother Werner:\n- <color=#ff6000><mark=#ff000040><b><u>Take +25% damage from Blunt Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>
   PL: w tej walce stosuje następujące efekty na Little Brother Werner:\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +25% obrażeń od Umiejętności Uderzenia (w przypadku Umiejętności E.G.O, zamiast tego +100% obrażeń)</u></b></mark></color>

819. [AI · desc] 특정 턴마다, 전봇대 부위가 [ElectricPolePower] 10 얻음\n[ElectricPolePower]의 효과로 0이 되어 소멸하면, 전봇대 부위가 파괴됨\n턴 종료 시까지 [ElectricPolePower]이 남아 있으면, 다음 턴에 강력한 스킬 사용
   źródło: Passives_Enemy-schema.json :: dataList[id=601101].desc
   EN: The "Telepole" Part gains 10 [ElectricPolePower] every specific turn\nIf [ElectricPolePower] is reduced to 0 due to its effects, the "Telepole" Part will be destroyed\nIf [ElectricPolePower] remains until Turn End, this unit uses a powerful Skill next turn
   PL: Część „Telepole” zyskuje 10 [ElectricPolePower] w określone tury\njeżeli [ElectricPolePower] spadnie do 0 przez swoje efekty, Część „Telepole” zostaje zniszczona\njeżeli [ElectricPolePower] utrzyma się do końca tury, jednostka używa potężnej Umiejętności w następnej turze

820. [AI · name] 반짝
   źródło: Passives_Enemy-schema.json :: dataList[id=601101].name
   EN: Sparkle
   PL: Sparkle

821. [AI · desc] 자신의 [DogThunder]가 5 이상이면, 다음 턴부터 부위마다 피격 시 이번 턴에 [ElectricShock] 3 부여 ([DogThunder]가 0이 되기전까지 지속)\n나태 속성 공격에 피격 시 [ElectricShock] 부여량이 절반으로 감소 (소수점올림)
   źródło: Passives_Enemy-schema.json :: dataList[id=601102].desc
   EN: At 5+ [DogThunder], all Parts will inflict 3 [ElectricShock] on the attacker when hit, starting from the next turn (lasts until [DogThunder] reaches 0)\nWhen hit by a Sloth attack, the amount of [ElectricShock] inflicted is halved (rounded up)
   PL: przy 5+ [DogThunder], począwszy od następnej tury, wszystkie Części przy trafieniu nakładają 3 [ElectricShock] na atakującego (działa, dopóki [DogThunder] nie spadnie do 0)\ngdy zostanie trafiona atakiem atrybutu Lenistwa, nakładana liczba [ElectricShock] zostaje zmniejszona o połowę (zaokrąglona w górę)

822. [AI · name] 피뢰침
   źródło: Passives_Enemy-schema.json :: dataList[id=601102].name
   EN: Lightning Rod
   PL: Lightning Rod

823. [AI · desc] 전봇대가 파괴되지 않았으면 공격 종료 시, [DogThunder] 1 얻음\n전봇대 피격 시, [DogThunder] 1 소모
   źródło: Passives_Enemy-schema.json :: dataList[id=601103].desc
   EN: While the Telepole isn’t broken, gain 1 [DogThunder] after an attack\nWhenever the Telepole is hit by an attack, lose 1 [DogThunder]
   PL: dopóki Telepole nie zostanie zniszczony, zyskuje 1 [DogThunder] po ataku\nza każdym razem, gdy Telepole zostanie trafiony atakiem, traci 1 [DogThunder]

824. [AI · name] 번개
   źródło: Passives_Enemy-schema.json :: dataList[id=601103].name
   EN: Lightning
   PL: Lightning

825. [AI · desc] 전봇대가 흐트러짐 상태거나 부위 파괴되었으면, [DogThunder]가 0이 되고 이번 턴에 골목파수견의 공격 스킬이 전부 취소됨
   źródło: Passives_Enemy-schema.json :: dataList[id=601104].desc
   EN: When Telepole is Staggered or Broken, lose all [DogThunder];\nAll Attack Skills of the Alleyway Watchdog will then be canceled for the turn
   PL: gdy Telepole zostaje Oszołamiony lub zniszczony, [DogThunder] spada do 0;\nwszystkie Umiejętności ataku Alleyway Watchdog zostają w tej turze anulowane

826. [AI · name] 부서지는 파편
   źródło: Passives_Enemy-schema.json :: dataList[id=601104].name
   EN: Breaking Pieces
   PL: Breaking Pieces

827. [AI · desc] 이번 전투에서 흑운회 부조장 쥰에게 다음 효과 적용\n- 최대 체력 +75%, 흐트러짐 선 하나 제거 (30%)\n- <color=#ff6000><mark=#ff000040><b><u>참격 속성 스킬로 받는 피해량 +50% (E.G.O 스킬일 경우, 대신 100%)</u></b></mark></color>
   źródło: Passives_Enemy-schema.json :: dataList[id=601305].desc
   EN: In this Encounter, apply the following effects on Kurokumo Clan Captain Jun:\n- Max HP +75%, remove one Stagger Threshold (30%)\n- <color=#ff6000><mark=#ff000040><b><u>Take +50% damage from Slash Skills (for E.G.O Skills, take +100% damage instead)</u></b></mark></color>
   PL: w tej walce stosuje następujące efekty na Kurokumo Clan Captain Jun:\n- Maks. HP +75%, usunięcie jednego Progu Oszołomienia (30%)\n- <color=#ff6000><mark=#ff000040><b><u>otrzymuje +50% obrażeń od Umiejętności Cięcia (w przypadku Umiejętności E.G.O, zamiast tego +100% obrażeń)</u></b></mark></color>

828. [AI · desc] [VibrationDistribution] 버프 획득 시 살아있는 아군이 없더라도 무조건 1명 있는 취급함\n만약, 살아있는 아군이 없는 상태로 [VibrationDistribution] 효과를 받았다면 다음 턴에 [Vulnerable] 1 얻음
   źródło: Passives_Enemy-tkt-re.json :: dataList[id=9102401].desc
   EN: When gaining [VibrationDistribution], even if there are no surviving allies, behave as though there is 1 other surviving ally\nIf this unit gains [VibrationDistribution] while there are no surviving allies, gain 1 [Vulnerable] next turn
   PL: przy zdobywaniu [VibrationDistribution], nawet gdy nie ma żyjących sojuszników, traktuje tak, jakby był 1 inny żyjący sojusznik\njeżeli ta jednostka zyskuje [VibrationDistribution], gdy nie ma żyjących sojuszników, zyskuje 1 [Vulnerable] w następnej turze

829. [AI · name] 모두를 위해
   źródło: Passives_Enemy-tkt-re.json :: dataList[id=9102401].name
   EN: For Everyone
   PL: For Everyone

830. [AI · desc] 턴 시작 시 흐트러짐 상태라면, [TimeRentalTwo] 횟수 3 얻음.
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014201].desc
   EN: Turn Start: If this unit is staggered, gain +3 [TimeRentalTwo] Count.
   PL: na początku tury, jeżeli ta jednostka jest Oszołamiona, zyskuje +3 Licznika [TimeRentalTwo].

831. [AI · name] 시간 긴급 대출
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014201].name
   EN: Emergency Time Loan
   PL: Emergency Time Loan

832. [AI · desc] 턴 종료 시 체력이 16% ~ 20%사이로 남았을 때, 전체 체력의 60%만큼 즉시 회복. 흐트러짐 상태 해제. (최대 1회)
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014202].desc
   EN: At the end of the turn, if the HP is between 16% and 20%, instantly heal up to 60% of Max HP, and recover from stagger. (One time max)
   PL: na koniec tury, jeżeli HP wynosi od 16% do 20%, natychmiast przywraca 60% Maks. HP i dochodzi do siebie z Oszołamienia. (maks. 1 raz)

833. [AI · name] 황금 시간 I
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014202].name
   EN: Golden Time I
   PL: Golden Time I

834. [AI · desc] 황금 시간 발동 이후, 턴 시작 시 [Vulnerable] 2 얻음
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014203].desc
   EN: After activating Golden Time, gain 2 [Vulnerable] at the next Turn Start
   PL: po uaktywnieniu Golden Time, zyskuje 2 [Vulnerable] na początku następnej tury

835. [AI · name] 시간반동 I
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014203].name
   EN: Time Recoil I
   PL: Time Recoil I

836. [AI · desc] 턴 시작 시 [TimeRentalTwo]가 없을 때, 자신의 진동 횟수 5 증가
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014204].desc
   EN: Turn Start: If this unit does not have [TimeRentalTwo], gain +5 Tremor Count
   PL: na początku tury, jeżeli ta jednostka nie ma [TimeRentalTwo], zyskuje +5 Licznika Wstrząsu

837. [AI · name] 시간 대여 준비
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014204].name
   EN: Ready to Borrow Time
   PL: Ready to Borrow Time

838. [AI · desc] 턴 종료 시 체력이 10% ~ 20%사이로 남았을 때, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제. (최대 1회)
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014301].desc
   EN: At the end of the turn, if the HP is between 10% and 20%, instantly heal up to 80% of Max HP, and recover from stagger. (One time max)
   PL: na koniec tury, jeżeli HP wynosi od 10% do 20%, natychmiast przywraca 80% Maks. HP i dochodzi do siebie z Oszołamienia. (maks. 1 raz)

839. [AI · name] 황금 시간 II
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014301].name
   EN: Golden Time II
   PL: Golden Time II

840. [AI · desc] 황금 시간 발동 이후, 턴 시작 시 [Vulnerable] 3 얻음
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014302].desc
   EN: After activating Golden Time, gain 3 [Vulnerable] at the next Turn Start
   PL: po uaktywnieniu Golden Time, zyskuje 3 [Vulnerable] na początku następnej tury

841. [AI · name] 시간반동 II
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014302].name
   EN: Time Recoil II
   PL: Time Recoil II

842. [AI · desc] 스테이지 시작 시, [TimeRentalTwo] 횟수 4 증가
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014303].desc
   EN: Encounter Start: Gain +4 [TimeRentalTwo] Count
   PL: na początku walki: zyskuje +4 Licznika [TimeRentalTwo]

843. [AI · name] 시간 대여
   źródło: Passives_Enemy-tkt.json :: dataList[id=9014303].name
   EN: Borrow Time
   PL: Wypożyczony Czas

844. [AI · desc] 자신의 공격 혹은 [VibrationExplosion]로 대상이 흐트러짐 상태가 된다면, 모든 아군의 정신력 10 회복
   źródło: Passives_Enemy-tkt.json :: dataList[id=9101701].desc
   EN: If the target is Staggered by this unit's Attack or [VibrationExplosion], all allies heal 10 SP
   PL: jeżeli cel staje się Oszołamiony od ataku tej jednostki lub [VibrationExplosion], wszyscy sojusznicy przywracają 10 Poczytalności

845. [AI · name] 모두의 성과
   źródło: Passives_Enemy-tkt.json :: dataList[id=9101701].name
   EN: Collective Achievement
   PL: Collective Achievement

846. [AI · desc] 턴 시작 시\n- 자신의 [BlessingOfIndexPrescriptEnemy] 수치에 따라 [IndexPrescriptEnemy_0]/[IndexPrescriptEnemy_1]/[IndexPrescriptEnemy_2]/[IndexPrescriptEnemy_3] 얻음 \n- 무작위 수감자 1명에게 [IndexPrescriptTargetToPersonality] 부여\n(집중 전투일 경우, 우선 공격함)
   źródło: Passives_Enemy-twth.json :: dataList[id=9103401].desc
   EN: Turn Start:\n- Gain [IndexPrescriptEnemy_0]/[IndexPrescriptEnemy_1]/[IndexPrescriptEnemy_2]/[IndexPrescriptEnemy_3] based on [BlessingOfIndexPrescriptEnemy] Stack on self\n- Inflict [IndexPrescriptTargetToPersonality] to a random Sinner (in Focused Encounters, attacks prioritize the Sinner that has [IndexPrescriptTargetToPersonality])
   PL: na początku tury\n- zyskuje [IndexPrescriptEnemy_0]/[IndexPrescriptEnemy_1]/[IndexPrescriptEnemy_2]/[IndexPrescriptEnemy_3] zależnie od Stosu [BlessingOfIndexPrescriptEnemy] na sobie\n- nakłada [IndexPrescriptTargetToPersonality] na 1 losowego Grzesznika\n(w walce skupionej ataki priorytetowo traktują Grzesznika z [IndexPrescriptTargetToPersonality])

847. [AI · flavor] “지령이 여러 방식으로 전달된다는 것을 아시는 분도 있을 겁니다.  그중에서 쪽지로 전달받는 지령이 가장 일반적이며, 이를 선호하는 사람들이 많습니다.”
   źródło: Passives_Enemy-twth.json :: dataList[id=9103401].flavor
   EN: "Some of you may already be aware that the Prescripts are delivered through various means. Of these, the Paper Slip is the most commonplace—and the most preferred by many."
   PL: „Niektórzy z was być może już wiedzą, że zlecenia trafiają do wykonawców różnymi drogami. Spośród nich kartka papieru jest najbardziej zwyczajna — i najbardziej przez wielu preferowana."

848. [AI · name] 쪽지로 전해진 지령
   źródło: Passives_Enemy-twth.json :: dataList[id=9103401].name
   EN: Prescript Delivered on Paper Slips
   PL: Prescript Delivered on Paper Slips

849. [AI · desc] 이번 턴에 [IndexPrescript_Base]을 수행했으면,\n턴 종료 시 정신력 5 회복, [BlessingOfIndexPrescriptEnemy] 2 얻음 (턴당 1회)\n- [IndexPrescriptEnemy_2]을 보유 중이거나 [IndexPrescript_Base] 수행 시 타겟에게\n[IndexPrescriptTargetToPersonality]이 있으면, 대신 정신력 10 회복, [BlessingOfIndexPrescriptEnemy] 3 얻음\n\n이번 턴에 [IndexPrescript_Base]을 수행하지 못했으면,\n턴 종료 시 [KarmaOfIndexEnemy] 10 얻음\n- [BlessingOfIndexPrescriptEnemy] 6 미만이면, 턴 종료 시 [BlessingOfIndexPrescriptEnemy] 1 얻음 \n- [BlessingOfIndexPrescriptEnemy] 9면, [KarmaOfIndexEnemy]를 얻지 않음
   źródło: Passives_Enemy-twth.json :: dataList[id=9103402].desc
   EN: Turn End: If [IndexPrescript_Base] was executed this turn, heal 5 SP and gain 2 [BlessingOfIndexPrescriptEnemy] (once per turn)\n- If this unit has [IndexPrescriptEnemy_2], or if target has [IndexPrescriptTargetToPersonality] when this unit is executing [IndexPrescript_Base], heal 10 SP and gain 3 [BlessingOfIndexPrescriptEnemy] instead\n\nTurn End: If [IndexPrescript_Base] was not executed this turn, gain 10 [KarmaOfIndexEnemy]\n- At less than 6 [BlessingOfIndexPrescriptEnemy], gain 1 [BlessingOfIndexPrescriptEnemy]\n- At 9 [BlessingOfIndexPrescriptEnemy], does not gain [KarmaOfIndexEnemy]
   PL: na koniec tury, jeżeli w tej turze wykonano [IndexPrescript_Base], przywraca 5 Poczytalności i zyskuje 2 [BlessingOfIndexPrescriptEnemy] (1 raz na turę)\n- jeżeli ta jednostka ma [IndexPrescriptEnemy_2] lub gdy wykonuje [IndexPrescript_Base] cel ma [IndexPrescriptTargetToPersonality], zamiast tego przywraca 10 Poczytalności i zyskuje 3 [BlessingOfIndexPrescriptEnemy]\n\nna koniec tury, jeżeli w tej turze nie wykonano [IndexPrescript_Base], zyskuje 10 [KarmaOfIndexEnemy]\n- przy poniżej 6 [BlessingOfIndexPrescriptEnemy], zyskuje 1 [BlessingOfIndexPrescriptEnemy] na koniec tury\n- przy 9 [BlessingOfIndexPrescriptEnemy], nie zyskuje [KarmaOfIndexEnemy]

850. [AI · flavor] “그렇다면 지령의 전달 방식… 그 종류는 몇 가지나 있을까요? 그리고 여러 형태의 지령은 하나로부터 나오는 걸까요? 아니면 전달 방식마다 다른 주체가 존재하는 걸까요?”\n“그걸 탐구하는 것이 저희 검지 연구회가 하는 일입니다. 가입하시겠어요?”
   źródło: Passives_Enemy-twth.json :: dataList[id=9103402].flavor
   EN: "Then the question we must ask is: How many forms might the Prescripts take? Do they all flow from a single origin, or are there distinct entities behind each?"\n\n"Unraveling these mysteries is the purpose of the Society for the Research of the Index. Now, would you like to join us and explore the answers together?"
   PL: „A zatem pytanie, które musimy zadać: ile form mogą przyjmować zlecenia Index? Czy wszystkie płyną z jednego źródła, czy za każdą z nich stoi odrębny sprawca?"\n\n„Rozplątywanie tych zagadek to cel naszego Towarzystwa Badań nad Indeksem. Dołączysz?"

851. [AI · name] 지령의 뜻
   źródło: Passives_Enemy-twth.json :: dataList[id=9103402].name
   EN: Will of the Prescript
   PL: Will of the Prescript

852. [AI · desc] [BlessingOfIndexPrescriptEnemy]당 [IndexPrescriptTargetToPersonality]에게 가하는 피해량 +2.5% (최대 20%)\n- [BlessingOfIndexPrescriptEnemy]가 9면, 대신 모든 대상에게 가하는 피해량 +30%\n\n[IndexPrescriptTargetToPersonality]을 보유한 대상에게 적중 시,\n[Breath] 1 얻고 [Sinking] 1 부여 (턴당 1회)\n- [BlessingOfIndexPrescriptEnemy] 3당, 턴당 발동 가능한 횟수 +1 (최대 2)
   źródło: Passives_Enemy-twth.json :: dataList[id=9103403].desc
   EN: Deal +2.5% damage against [IndexPrescriptTargetToPersonality] for every [BlessingOfIndexPrescriptEnemy] on self (max 20%)\n- At 9 [BlessingOfIndexPrescriptEnemy], deal +30% damage against all targets instead\n\nOn Hit against [IndexPrescriptTargetToPersonality], gain 1 [Breath] and inflict 1 [Sinking] (once per turn)\n- Increases the number of times this effect can trigger per turn by 1 for every 3 [BlessingOfIndexPrescriptEnemy] (max 2)
   PL: zadaje +2.5% obrażeń [IndexPrescriptTargetToPersonality] za każdy [BlessingOfIndexPrescriptEnemy] na sobie (maks. 20%)\n- przy 9 [BlessingOfIndexPrescriptEnemy], zamiast tego zadaje +30% obrażeń wszystkim celom\n\nprzy trafieniu celu z [IndexPrescriptTargetToPersonality], zyskuje 1 [Breath] i nakłada 1 [Sinking] (1 raz na turę)\n- za każde 3 [BlessingOfIndexPrescriptEnemy], liczba aktywacji tego efektu na turę rośnie o 1 (maks. 2)

853. [AI · flavor] 보잘것없어 보이는 평범한 검.\n이 검은 지령을 따라가며 수행하는 지령의 내용과 어디선가 나타나는 전령들의 도움, 그리고 대행자들의 사사를 통해 점차 개성을 가진 검으로 완성되어 간다.
   źródło: Passives_Enemy-twth.json :: dataList[id=9103403].flavor
   EN: A modest blade, unassuming and unworthy of note.\nYet in following the Prescript—the fulfilling of its directives, the aid of Messengers that emerge from unseen places, the teachings of the Proxies—is it slowly perfected into a weapon imbued with a singular uniqueness.
   PL: Skromne ostrze, niepozorne i niegodne wzmianki.\nJednakże podążając za zleceniem — wypełniając jego dyrektywy, dzięki pomocy Posłańców wyłaniających się z niewidocznych miejsc i naukom Pełnomocników — powoli doskonali się w broń obdarzoną unikatowym charakterem.

854. [AI · name] 수행자의 검
   źródło: Passives_Enemy-twth.json :: dataList[id=9103403].name
   EN: Proselyte's Blade
   PL: Proselyte's Blade

855. [AI · desc] 공격 적중 전 대상에게 [Laceration]이 없었으면, 대상의 [Laceration] 횟수 3 증가 (적 별로 턴당 1회)
   źródło: Passives_Enemy-twth.json :: dataList[id=9104301].desc
   EN: Before hitting, if target does not have [Laceration], inflict +3 [Laceration] Count (once per turn per enemy)
   PL: przed trafieniem, jeżeli cel nie miał [Laceration], nakłada +3 Licznika [Laceration] (1 raz na turę na wroga)

856. [AI · name] 강렬한 원색 - 루주
   źródło: Passives_Enemy-twth.json :: dataList[id=9104301].name
   EN: Intense Primary Color - Rouge
   PL: Intense Primary Color - Rouge

857. [AI · desc] 적에게 스킬 적중 시 대상에게 [BearClawWound] 1 부여\n\n[BearClawWound]를 4 부여 할 때마다, 다음 턴에 [Enhancement] 1 얻음 (턴당 2회)
   źródło: Passives_Enemy-twth.json :: dataList[id=9104302].desc
   EN: On Hit with a Skill, inflict 1 [BearClawWound]\n\nGain 1 [Enhancement] next turn for every 4 [BearClawWound] inflicted (2 times per turn)
   PL: przy trafieniu Umiejętnością nakłada 1 [BearClawWound]\n\nza każde nałożone 4 [BearClawWound] zyskuje 1 [Enhancement] w następnej turze (2 razy na turę)

858. [AI · flavor] “시작은 하나의 동물로.”\n“점차 예술과 야성을 탐구해 갈수록, 그 위에 다른 짐승을 더해가죠.”
   źródło: Passives_Enemy-twth.json :: dataList[id=9104302].flavor
   EN: "The first step is always but a single animal."\n\n"And with every quest for art and ferity, another beast is layered atop the previous specimen.'"
   PL: „Pierwszym krokiem zawsze jest tylko jedno zwierzę."\n\n„A z każdą kolejną eksploracją sztuki i dzikości, na poprzedni okaz nakłada się kolejną bestię."

859. [AI · name] 야수파 - 마스크 드 시앵
   źródło: Passives_Enemy-twth.json :: dataList[id=9104302].name
   EN: Le Fauvisme - Masque de Chien
   PL: Le Fauvisme - Masque de Chien

860. [AI · desc] 자신 혹은 아군이 피격 시 다음 턴에 [AttackUp] 1 얻음 (스킬당 1회, 턴당 최대 3)
   źródło: Passives_Enemy-twth.json :: dataList[id=9104303].desc
   EN: When this unit or an ally is hit, gain 1 [AttackUp] next turn (once per Skill, 3 times per turn)
   PL: gdy ta jednostka lub sojusznik zostanie trafiony, zyskuje 1 [AttackUp] w następnej turze (1 raz na Umiejętność, maks. 3 na turę)

861. [AI · name] 차오르는 영감
   źródło: Passives_Enemy-twth.json :: dataList[id=9104303].name
   EN: Welling Inspiration
   PL: Welling Inspiration

862. [AI · desc] 사망 시, 무작위 적 2명에게 [BearClawWound] 3 부여
   źródło: Passives_Enemy-twth.json :: dataList[id=9104304].desc
   EN: When this unit is killed, inflict 3 [BearClawWound] on 2 random enemies
   PL: gdy ta jednostka ginie, nakłada 3 [BearClawWound] na 2 losowych wrogów

863. [AI · name] 마지막 붓질
   źródło: Passives_Enemy-twth.json :: dataList[id=9104304].name ; dataList[id=9104504].name
   EN: Final Brushstroke
   PL: Final Brushstroke

864. [AI · desc] 공격 적중 전 대상에게 [Sinking]이 없었으면, 대상의 [Sinking] 횟수 3 증가 (적 별로 턴당 1회)
   źródło: Passives_Enemy-twth.json :: dataList[id=9104501].desc
   EN: Before hitting, if target does not have [Sinking], inflict +3 [Sinking] Count (once per turn per enemy)
   PL: przed trafieniem, jeżeli cel nie miał [Sinking], nakłada +3 Licznika [Sinking] (1 raz na turę na wroga)

865. [AI · name] 강렬한 원색 - 블뢰
   źródło: Passives_Enemy-twth.json :: dataList[id=9104501].name
   EN: Intense Primary Color - Bleu
   PL: Intense Primary Color - Bleu

866. [AI · desc] 적에게 스킬 적중 시 대상에게 [EagleClawWound] 1 부여\n- 자신에게 [Agility]이 있으면 [EagleClawWound] 부여량 +1\n\n[EagleClawWound]를 4 부여 할 때마다, 다음 턴에 [Agility] 1 얻음 (턴당 2회)
   źródło: Passives_Enemy-twth.json :: dataList[id=9104502].desc
   EN: On Hit with a Skill, inflict 1 [EagleClawWound]\n- If this unit has [Agility], inflict 1 additional [EagleClawWound]\n\nGain 1 [Agility] next turn for every 4 [EagleClawWound] inflicted (2 times per turn)
   PL: przy trafieniu Umiejętnością nakłada 1 [EagleClawWound]\n- jeżeli ta jednostka ma [Agility], nakłada o 1 więcej [EagleClawWound]\n\nza każde nałożone 4 [EagleClawWound] zyskuje 1 [Agility] w następnej turze (2 razy na turę)

867. [AI · flavor] “자신만의 고유한 정체성을 드러내는 하나의 야수. 저희는 그 야수를 예술의 기본으로 삼고 자부심을 품습니다. 그러니 야수파 안에서 특정 짐승이 유행한다고 해서, 자신의 정체성이 되는 야수를 바꾸진 않죠.”\n”하지만 간혹 그 정체성을 휙휙 바꿔가며 줏대 없이 야수를 갈아타는 놈들도 있다던데… 흠.”
   źródło: Passives_Enemy-twth.json :: dataList[id=9104502].flavor
   EN: "There are beasts that fall in and out of vogue within the School of Fauvism, yes—but a true artist must take fierce pride in that single animal as the underdrawing which best represents their unique self."\n\n"Despite this wisdom, however, there are some who flit from beast to beast, as though the self is nothing more than a costume to be worn and discarded... Hm"
   PL: „Są bestie, które wchodzą i wychodzą z mody w Szkole Fauwizmu — ale prawdziwy artysta musi z fierecką dumą traktować to pojedyncze zwierzę jako szkic podstawowy najlepiej oddający jego unikatowe ja."\n\n„Mimo tej mądrości są jednak tacy, którzy przeskakują z bestii na bestię, jakby ja była niczym więcej niż kostiumem do założenia i zdjęcia... Hm"

868. [AI · name] 야수파 - 마스크 드 셰브르-이부
   źródło: Passives_Enemy-twth.json :: dataList[id=9104502].name
   EN: Le Fauvisme - Masque de Chèvre-Hibou
   PL: Le Fauvisme - Masque de Chèvre-Hibou

869. [AI · desc] 대상보다 속도가 빠르면, 합 위력 +1
   źródło: Passives_Enemy-twth.json :: dataList[id=9104503].desc
   EN: If this unit's Speed is faster than the target's, Clash Power +1
   PL: jeżeli Szybkość tej jednostki jest większa od Szybkości celu, Moc Starcia +1

870. [AI · name] 재빠른 표현
   źródło: Passives_Enemy-twth.json :: dataList[id=9104503].name
   EN: Alacritous Expression
   PL: Alacritous Expression

871. [AI · desc] 사망 시, 무작위 적 2명에게 [EagleClawWound] 3 부여
   źródło: Passives_Enemy-twth.json :: dataList[id=9104504].desc
   EN: When this unit is killed, inflict 3 [EagleClawWound] on 2 random enemies
   PL: gdy ta jednostka ginie, nakłada 3 [EagleClawWound] na 2 losowych wrogów

872. [AI · desc] 자신에게 있는 [Smoke]의 효과로 받는 피해량이 증가하지 않고 대신 가하는 피해량이 증가함.
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017801].desc
   EN: Instead of taking more damage due to [Smoke] on self, inflict more damage.
   PL: zamiast otrzymywać większe obrażenia z powodu [Smoke] na sobie, zadaje większe obrażenia.

873. [AI · name] 뭉게뭉게
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017801].name
   EN: Puffy Brume
   PL: Puffy Brume

874. [AI · desc] [Smoke]를 얻을 때, 추가로 1 얻음
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017802].desc
   EN: When gaining [Smoke], gain 1 additional [Smoke]
   PL: przy zdobywaniu [Smoke] zyskuje dodatkowo 1 [Smoke]

875. [AI · name] 내연기관
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017802].name
   EN: Internal Combustion Engine
   PL: Internal Combustion Engine

876. [AI · desc] 전투 중 가장 먼저 적중하는 코인의 피해량 +10%
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017803].desc
   EN: The first Coin to connect in an Encounter deals +10% damage
   PL: pierwsza moneta trafiająca w walce zadaje +10% obrażeń

877. [AI · name] 고기 톱니
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017803].name
   EN: Meat Gear
   PL: Meat Gear

878. [AI · desc] 회피 스킬 사용시 기본 위력 +1
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017804].desc
   EN: On Evade Skill Use: Base Power +1
   PL: przy użyciu Umiejętności Uniku: Moc Bazowa +1

879. [AI · name] 생각 톱니
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017804].name
   EN: Thought Gear
   PL: Thought Gear

880. [AI · desc] 흐트러짐 상태가 되면, 자신의 [Smoke] 전부 소모
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017805].desc
   EN: When Staggered, lose all [Smoke] on self
   PL: po wpadnięciu w Oszołamienie traci wszystkie [Smoke] na sobie

881. [AI · name] 내연기관 이상
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9017805].name
   EN: Internal Combustion Engine Malfunction
   PL: Internal Combustion Engine Malfunction

882. [AI · desc] 자신을 제외한 아군이 있다면, 턴 시작 시 모든 아군에게 [ParryingResultUp] 1, [AttackDmgUp] 2 부여 (대상당 최대 2번 적용)\n자신을 제외한 아군이 없다면, 턴 시작 시 [Smoke] 8 얻음
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018001].desc
   EN: If there are other surviving allies, apply 1 [ParryingResultUp] and 2 [AttackDmgUp] to all allies (2 times for each ally)\nIf ther eare no other surviving allies, gain 8 [Smoke] at Turn Start
   PL: jeżeli są inni żyjący sojusznicy, na początku tury nakłada wszystkim sojusznikom 1 [ParryingResultUp] i 2 [AttackDmgUp] (maks. 2 razy na cel)\njeżeli nie ma innych żyjących sojuszników, na początku tury zyskuje 8 [Smoke]

883. [AI · name] 고기 톱니: 강화
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018001].name
   EN: Meat Gear: Enhance
   PL: Meat Gear: Enhance

884. [AI · desc] 이 캐릭터가 살아있으면 턴 종료 시 적이 생성되지 않는다.
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018002].desc
   EN: If this unit is alive, no enemies are generated at Turn End.
   PL: jeżeli ta jednostka żyje, na koniec tury nie generowani są wrogowie.

885. [AI · name] 생각 톱니: 지연
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018002].name
   EN: Thought Gear: Delay
   PL: Thought Gear: Delay

886. [AI · desc] 수비 스킬 사용시 수비 스킬의 기본 위력 +1
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018003].desc
   EN: On Defensive Skill Use: Defensive Skill Base Power +1
   PL: przy użyciu Umiejętności obronnej: Moc Bazowa Umiejętności obronnej +1

887. [AI · name] 생각 톱니: 위해
   źródło: Passives_Enemy-walpu5.json :: dataList[id=9018003].name
   EN: Thought Gear: Risk
   PL: Thought Gear: Risk

888. [AI · desc] 피격 시 [LeakedOutSauce] 1 얻음 (전투당 6회)
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9103901].desc
   EN: When Hit: Gain 1 [LeakedOutSauce] (6 times per Encounter)
   PL: przy otrzymaniu trafienia: zyskuje 1 [LeakedOutSauce] (6 razy na walkę)

889. [AI · name] 삐져나온닭
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9103901].name
   EN: Bulging Chicken
   PL: Bulging Chicken

890. [AI · desc] 양념장이 모두 빠져나갔다면, 턴 시작 시 [Vulnerable] 2 얻음
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9103902].desc
   EN: Turn Start: Gain 2 [Vulnerable] if this unit has no Marinade
   PL: jeżeli cała Marynata wyciekła, na początku tury zyskuje 2 [Vulnerable]

891. [AI · name] 비어버린닭
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9103902].name
   EN: Hollowed Chicken
   PL: Hollowed Chicken

892. [AI · desc] 턴 시작시 체력 15 회복\n체력이 50% 미만이면 체력 15 추가 회복
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9104101].desc
   EN: Turn Start: Heal 15 HP\nAt less than 50% HP, heal 15 additional HP
   PL: na początku tury przywraca 15 HP\nprzy poniżej 50% HP przywraca dodatkowe 15 HP

893. [AI · name] HP 앰플
   źródło: Passives_Enemy-x1p1c1.json :: dataList[id=9104101].name
   EN: HP Ampule
   PL: HP Ampule

894. [AI · desc] 체력이 50% 미만일 때 턴 시작 시 체력 1 회복
   źródło: Passives_Enemy.json :: dataList[id=9000101].desc
   EN: At the start of the turn, if at less than 50% HP, heal 1 HP.
   PL: na początku tury, jeżeli ma mniej niż 50% HP, przywraca 1 HP.

895. [AI · name] 부상당한 강화 육체
   źródło: Passives_Enemy.json :: dataList[id=9000101].name
   EN: Injured Augmentation
   PL: Injured Augmentation

896. [AI · desc] 체력이 50% 미만일 때 턴 시작 시 체력 2 회복
   źródło: Passives_Enemy.json :: dataList[id=9000102].desc
   EN: At the start of the turn, if at less than 50% HP, heal 2 HP.
   PL: na początku tury, jeżeli ma mniej niż 50% HP, przywraca 2 HP.

897. [AI · name] 강화 육체
   źródło: Passives_Enemy.json :: dataList[id=9000102].name
   EN: Augmented Body
   PL: Augmented Body

898. [AI · desc] 체력이 50% 미만일 때 턴 시작 시 체력 4 회복
   źródło: Passives_Enemy.json :: dataList[id=9000103].desc
   EN: At the start of the turn, if at less than 50% HP, heal 4 HP.
   PL: na początku tury, jeżeli ma mniej niż 50% HP, przywraca 4 HP.

899. [AI · name] 침식된 강화 육체
   źródło: Passives_Enemy.json :: dataList[id=9000103].name
   EN: Corroded Augmentation
   PL: Corroded Augmentation

900. [AI · desc] 턴 종료 시 체력 5 회복
   źródło: Passives_Enemy.json :: dataList[id=90001].desc
   EN: At the end of the turn, heal 5 HP.
   PL: na koniec tury przywraca 5 HP.

901. [AI · name] 벌레 육체
   źródło: Passives_Enemy.json :: dataList[id=90001].name
   EN: Verminous Body
   PL: Verminous Body

902. [AI · desc] 적 처치 시 체력 20 회복, 다음 턴에 수비 위력 증가 5를 얻음
   źródło: Passives_Enemy.json :: dataList[id=90002].desc
   EN: After defeating an enemy, heal 20 HP, and gain 5 Defense Power Up next turn.
   PL: po pokonaniu wroga przywraca 20 HP i zyskuje 5 Wzrost Mocy Obrony w następnej turze.

903. [AI · name] 영양분 보충
   źródło: Passives_Enemy.json :: dataList[id=90002].name
   EN: Nutritive Reinforcements
   PL: Nutritive Reinforcements

904. [AI · desc] 공격 적중 시 출혈 1-2 부여\n턴 시작 시 표적이 있는 캐릭터가 있으면, 해당 캐릭터를 공격함
   źródło: Passives_Enemy.json :: dataList[id=90003].desc
   EN: On hit, inflict 1-2 Bleed.\nIf a unit is Marked, attack them first.
   PL: przy trafieniu nakłada 1-2 Krwawienia.\njeżeli jednostka jest Oznaczona, atakuje ją w pierwszej kolejności.

905. [AI · name] 날카로운 칼
   źródło: Passives_Enemy.json :: dataList[id=90003].name
   EN: Sharp Edge
   PL: Sharp Edge

906. [AI · desc] 아군이 사망할 때마다 영구적으로 취약 1을 얻음
   źródło: Passives_Enemy.json :: dataList[id=90004].desc
   EN: Whenever an ally dies, permanently gain 1 Fragile.
   PL: za każdym razem, gdy ginie sojusznik, zyskuje 1 Wrażliwości na stałe.

907. [AI · name] 사기 하락
   źródło: Passives_Enemy.json :: dataList[id=90004].name
   EN: Weak Morale
   PL: Weak Morale

908. [AI · desc] 체력이 50% 이하가 되면 다음 턴에 공격 위력 증가 5를 얻음
   źródło: Passives_Enemy.json :: dataList[id=90005].desc
   EN: When HP drops below 50%, gain 5 Attack Power Up next turn.
   PL: gdy HP spadnie poniżej 50%, zyskuje 5 Wzrost Mocy Ataku w następnej turze.

909. [AI · name] 응징
   źródło: Passives_Enemy.json :: dataList[id=90005].name
   EN: Retribution
   PL: Retribution

910. [AI · desc] 공격 적중 시 대상의 정신력 -10
   źródło: Passives_Enemy.json :: dataList[id=90006].desc
   EN: On hit, target loses 10 SP.
   PL: przy trafieniu cel traci 10 Poczytalności.

911. [AI · name] 정신 파동
   źródło: Passives_Enemy.json :: dataList[id=90006].name
   EN: Mind Wave
   PL: Mind Wave

912. [AI · desc] 턴 시작 시 체력 15 회복\n체력이 50%미만이면 체력 15 추가 회복
   źródło: Passives_Enemy.json :: dataList[id=9002801].desc
   EN: At the start of the turn, heal 15 HP.\nAt less than 50% HP, heal 15 additional HP.
   PL: na początku tury przywraca 15 HP\nprzy mniej niż 50% HP, dodatkowo przywraca 15 HP.

913. [AI · name] HP탄
   źródło: Passives_Enemy.json :: dataList[id=9002801].name
   EN: HP Bullets
   PL: HP Bullets

914. [AI · desc] 아군이 사망하면 다음 턴 시작 시 공격 위력 증가 1을 얻는다.
   źródło: Passives_Enemy.json :: dataList[id=9003201].desc
   EN: When an ally is defeated, gain 1 Attack Power Up next turn.
   PL: gdy sojusznik zostaje pokonany, zyskuje 1 Wzrost Mocy Ataku w następnej turze.

915. [AI · name] 고귀한 희생있도다
   źródło: Passives_Enemy.json :: dataList[id=9003201].name
   EN: Noble be Thy Sacrifice
   PL: Noble be Thy Sacrifice

916. [AI · desc] 적을 처치하면 다음 턴 시작 시 피해량 증가 2를 얻는다.
   źródło: Passives_Enemy.json :: dataList[id=9003801].desc
   EN: After defeating an enemy, gain 2 Damage Up next turn.
   PL: po pokonaniu wroga zyskuje 2 Wzrost Obrażeń w następnej turze.

917. [AI · name] 처단의 기쁨
   źródło: Passives_Enemy.json :: dataList[id=9003801].name
   EN: Joy of Execution
   PL: Joy of Execution

918. [AI · desc] 정신력이 0에 고정됨.
   źródło: Passives_Enemy.json :: dataList[id=9004601].desc
   EN: Sanity is fixed at 0.
   PL: Poczytalność jest ustalona na 0.

919. [AI · name] 기계 정신
   źródło: Passives_Enemy.json :: dataList[id=9004601].name
   EN: Mechanical Mentality
   PL: Mechanical Mentality

920. [AI · desc] <sprite name="Laceration"><color=#f8c200><u><link="Laceration">출혈</color></link></u>과 <sprite name="Combustion"><color=#f8c200><u><link="Combustion">화상</color></link></u>에 입는 피해 반감.
   źródło: Passives_Enemy.json :: dataList[id=9004602].desc
   EN: Take half as much damage from <sprite name="Laceration"><color=#f8c200><u><link="Laceration">Bleed</color></link></u> and <sprite name="Combustion"><color=#f8c200><u><link="Combustion">Burn</color></link></u>.
   PL: Otrzymuje połowę obrażeń od <sprite name="Laceration"><color=#f8c200><u><link="Laceration">Krwawienia</link></u></color> i <sprite name="Combustion"><color=#f8c200><u><link="Combustion">Podpalenia</link></u></color>.

921. [AI · name] 단단한 외피
   źródło: Passives_Enemy.json :: dataList[id=9004602].name
   EN: Solid Exterior
   PL: Solid Exterior

922. [AI · desc] 자신이 받는 진동 폭발에 의한 흐트러짐 손상 +50%
   źródło: Passives_Enemy.json :: dataList[id=9004603].desc
   EN: This unit's stagger threshold rises by 50% more when affected by Tremor Burst
   PL: Próg Oszołomienia tej jednostki rośnie o 50% bardziej, gdy jest objęta efektem Tremor Burst

923. [AI · name] 흔들림 주의
   źródło: Passives_Enemy.json :: dataList[id=9004603].name
   EN: Caution: Unsteady
   PL: Caution: Unsteady

924. [AI · desc] 자신이 받는 <sprite name="Burst"><color=#f8c200><u><link="Burst">파열</color></link></u>에 의한 피해 +30% (소수점 버림)
   źródło: Passives_Enemy.json :: dataList[id=9004604].desc
   EN: Take +30% damage from <sprite name="Burst"><color=#f8c200><u><link="Burst">Rupture</color></link></u> (Rounded down)
   PL: Otrzymuje +30% obrażeń od <sprite name="Burst"><color=#f8c200><u><link="Burst">Rozdarcia</link></u></color> (zaokrąglone w dół)

925. [AI · name] 파손 주의
   źródło: Passives_Enemy.json :: dataList[id=9004604].name
   EN: Caution: Delicate
   PL: Caution: Delicate

926. [AI · desc] 흐트러짐 상태가 된다면, 이후로 부여하는 파열, 파열 횟수 1 감소
   źródło: Passives_Enemy.json :: dataList[id=9004901].desc
   EN: After being staggered, inflict 1 less Rupture and Rupture Count
   PL: po przejściu w stan Oszołamienia, nakłada o 1 mniej Rozdarcia i Liczników Rozdarcia

927. [AI · name] 파손 기능 손상
   źródło: Passives_Enemy.json :: dataList[id=9004901].name
   EN: Damageable Disuniter
   PL: Damageable Disuniter

928. [AI · desc] 흐트러짐 상태가 된다면, 이후로 부여하는 진동, 진동 횟수 1 감소
   źródło: Passives_Enemy.json :: dataList[id=9005001].desc
   EN: After being staggered, inflict 1 less Tremor and Tremor Count
   PL: po przejściu w stan Oszołamienia, nakłada o 1 mniej Wstrząsu i Liczników Wstrząsu

929. [AI · name] 흔들림 기능 손상
   źródło: Passives_Enemy.json :: dataList[id=9005001].name
   EN: Damageable Thumper
   PL: Damageable Thumper

930. [AI · desc] 아군이 아군에게 공격할 때, 정신력 3 피해
   źródło: Passives_Enemy.json :: dataList[id=9005401].desc
   EN: When an ally attacks another ally, deal 3 SP damage
   PL: gdy sojusznik atakuje innego sojusznika, zadaje 3 obrażeń Poczytalności

931. [AI · name] 공포 장치
   źródło: Passives_Enemy.json :: dataList[id=9005401].name
   EN: Terror Device
   PL: Terror Device

932. [AI · desc] 가지고 있는 고양이 5일 때, 취기를 5 얻음.
   źródło: Passives_Enemy.json :: dataList[id=9006101].desc
   EN: At 5 Morale Boost, gain 5 Tipsy.
   PL: przy 5 Uniesienia, zyskuje 5 Pijackiego Nastroju.

933. [AI · name] 취기
   źródło: Passives_Enemy.json :: dataList[id=9006101].name
   EN: Intoxication
   PL: Intoxication

934. [AI · desc] 가지고 있는 취기가 5일 때, 수비 스킬을 사용함.
   źródło: Passives_Enemy.json :: dataList[id=9006102].desc
   EN: At 5 Tipsy, uses a defense skill.
   PL: przy 5 Pijackiego Nastroju, używa Umiejętności obrony.

935. [AI · name] 숙취 해소
   źródło: Passives_Enemy.json :: dataList[id=9006102].name
   EN: Hangover Cure
   PL: Hangover Cure

936. [AI · desc] 뒷면 적중 시 침잠 2 부여
   źródło: Passives_Enemy.json :: dataList[id=9006201].desc
   EN: Tails Coins inflict 2 Sinking
   PL: przy trafieniu Rewersem, nakłada 2 Zatonięcia

937. [AI · name] 흘러오는 우울
   źródło: Passives_Enemy.json :: dataList[id=9006201].name
   EN: Floods of Sorrow
   PL: Floods of Sorrow

938. [AI · desc] 턴 종료 시, 자신의 정신력 5 감소
   źródło: Passives_Enemy.json :: dataList[id=9006202].desc
   EN: At the end of the turn, lose 5 SP
   PL: na koniec tury, traci 5 Poczytalności

939. [AI · name] 넘쳐흐르는 슬픔
   źródło: Passives_Enemy.json :: dataList[id=9006202].name
   EN: Overflowing Sorrow
   PL: Overflowing Sorrow

940. [AI · desc] 턴 시작 시 체력 20 회복
   źródło: Passives_Enemy.json :: dataList[id=9006801].desc ; dataList[id=9006901].desc
   EN: At the start of the turn, heal 20 HP.
   PL: na początku tury przywraca 20 HP.

941. [AI · name] 회복 앰플 주입
   źródło: Passives_Enemy.json :: dataList[id=9006801].name ; dataList[id=9006901].name
   EN: Healing Ampule Injection
   PL: Healing Ampule Injection

942. [AI · desc] 체력이 25%미만이면 전체 체력의 40%까지 회복 (최대 1회)
   źródło: Passives_Enemy.json :: dataList[id=9006802].desc ; dataList[id=9006902].desc
   EN: At less than 25% HP, heal up to 40% of Max HP (One-time only)
   PL: przy mniej niż 25% HP, przywraca do 40% Maks. HP (maks. 1 raz)

943. [AI · name] 긴급 앰플 투약
   źródło: Passives_Enemy.json :: dataList[id=9006802].name ; dataList[id=9006902].name
   EN: Emergency Ampule Administration
   PL: Emergency Ampule Administration

944. [AI · desc] 체력이 1 이하로 떨어지지 않음.\n턴 시작 시 체력이 60 이하라면, 강화 상태가 된다.
   źródło: Passives_Enemy.json :: dataList[id=9006803].desc
   EN: HP does not drop below 1;\nIf at 60- HP at the start of the turn, enter a powered-up state.
   PL: HP nie spada poniżej 1;\njeżeli na początku tury HP wynosi 60 lub mniej, wchodzi w stan wzmocnienia.

945. [AI · name] 긴급 앰플 과부하
   źródło: Passives_Enemy.json :: dataList[id=9006803].name
   EN: Emergency Ampule Overdose
   PL: Emergency Ampule Overdose

946. [AI · desc] 턴 종료 시 체력이 12% ~ 24%사이로 남았을 때, 전체 체력의 65%만큼 즉시 회복. 흐트러짐 상태 해제. (최대 1회)
   źródło: Passives_Enemy.json :: dataList[id=9007001].desc
   EN: At the end of the turn, if the HP is between 12% and 24%, instantly heal up to 65% of Max HP, and recover from stagger. (One-time only)
   PL: na koniec tury, jeżeli HP wynosi między 12% a 24%, natychmiast przywraca do 65% Maks. HP i dochodzi do siebie z Oszołamienia. (tylko 1 raz)

947. [AI · name] 황금 시간
   źródło: Passives_Enemy.json :: dataList[id=9007001].name
   EN: Golden Time
   PL: Golden Time

948. [AI · desc] 황금 시간 발동 이후, 턴 종료 시 취약 3 얻음
   źródło: Passives_Enemy.json :: dataList[id=9007002].desc
   EN: After activating Golden Time, gain 3 Fragile at turn end.
   PL: po uaktywnieniu Golden Time, zyskuje 3 Wrażliwości na koniec tury.

949. [AI · name] 시간 역행 반동
   źródło: Passives_Enemy.json :: dataList[id=9007002].name
   EN: Time Reversion Retroaction
   PL: Time Reversion Retroaction

950. [AI · desc] 이 캐릭터가 사망하면 모든 아군 정신력 -45
   źródło: Passives_Enemy.json :: dataList[id=9100301].desc ; dataList[id=9100402].desc
   EN: When this unit is defeated, all its allies lose 45 SP.
   PL: gdy ta jednostka zostaje pokonana, wszyscy jej sojusznicy tracą 45 Poczytalności.

951. [AI · name] 큰형님
   źródło: Passives_Enemy.json :: dataList[id=9100301].name
   EN: Big Boss
   PL: Big Boss

952. [AI · desc] 아군이 사망할 때마다 이 캐릭터의 정신력 -15
   źródło: Passives_Enemy.json :: dataList[id=9100302].desc
   EN: This unit loses 15 SP whenever an ally is defeated.
   PL: ta jednostka traci 15 Poczytalności za każdym razem, gdy zostaje pokonany sojusznik.

953. [AI · name] 아그들아!
   źródło: Passives_Enemy.json :: dataList[id=9100302].name
   EN: Not Me Boys!
   PL: Not Me Boys!

954. [AI · desc] 매 턴마다 자신 포함 모든 아군 정신력 10 회복\n자신의 정신력 20 이상이면 턴 시작 시 공격 위력 증가, 수비 위력 증가 1 얻음
   źródło: Passives_Enemy.json :: dataList[id=9100401].desc
   EN: At the start of the turn, all allies heal 10 SP.\nAt 20+ SP, gain 1 Attack Power Up and 1 Defense Power Up at turn start.
   PL: na początku tury wszyscy sojusznicy przywracają 10 Poczytalności\nprzy 20+ Poczytalności, zyskuje 1 Wzrost Mocy Ataku i 1 Wzrost Mocy Obrony na początku tury.

955. [AI · name] 파티 타임
   źródło: Passives_Enemy.json :: dataList[id=9100401].name
   EN: Hora de Fiesta
   PL: Hora de Fiesta

956. [AI · name] 파티 종료
   źródło: Passives_Enemy.json :: dataList[id=9100402].name
   EN: Se Acabó la Fiesta
   PL: Se Acabó la Fiesta

957. [AI · desc] 이 캐릭터가 살아있는동안 모든 아군이 턴 시작 시 정신력 10 회복\n이 캐릭터가 사망하면 모든 아군 정신력 -45
   źródło: Passives_Enemy.json :: dataList[id=9100501].desc
   EN: At the start of the turn, all allies heal 10 SP.\nWhen this unit is defeated, all its allies lose 45 SP.
   PL: gdy ta jednostka żyje, sojusznicy przywracają 10 Poczytalności na początku tury\ngdy zostaje pokonana, sojusznicy tracą 45 Poczytalności.

958. [AI · name] 쥐는 자의 망치
   źródło: Passives_Enemy.json :: dataList[id=9100501].name
   EN: Hammer of the One Who Grips
   PL: Hammer of the One Who Grips

959. [AI · desc] 자신에게 광신이 있을 때 피해량 +50%
   źródło: Passives_Enemy.json :: dataList[id=9100502].desc
   EN: If this unit is Fanatic, deal +50% damage.
   PL: jeżeli ta jednostka ma Fanatyzm, zadaje +50% obrażeń.

960. [AI · name] 두드릴지라
   źródło: Passives_Enemy.json :: dataList[id=9100502].name
   EN: Thou Shalt Hammer
   PL: Thou Shalt Hammer

961. [AI · desc] 체력이 50% 미만이 되면, 다음 턴 시작 시 자신에게 부여된 부정적인 효과를 제거하고, 매 턴마다 광신 4, 공격 위력 증가 1, 수비 위력 증가 1을 얻는다.
   źródło: Passives_Enemy.json :: dataList[id=9100601].desc
   EN: When HP drops below 50%, remove all negative status effects next turn, and gain 4 Fanatic, 1 Attack Power Up, and 1 Defense Power Up each turn.
   PL: gdy HP spadnie poniżej 50%, w następnej turze usuwa wszystkie negatywne efekty statusowe, a następnie co turę zyskuje 4 Fanatyzmu, 1 Wzrost Mocy Ataku i 1 Wzrost Mocy Obrony.

962. [AI · name] 집념
   źródło: Passives_Enemy.json :: dataList[id=9100601].name
   EN: Persistence
   PL: Persistence

963. [AI · desc] 자신의 공격으로 흐트러짐 상태를 만들었다면, 다음 턴에 피해량 증가 3 얻음
   źródło: Passives_Enemy.json :: dataList[id=9100701].desc
   EN: When staggering a unit with an attack, gain 3 Damage Up next turn.
   PL: gdy oszołomi jednostkę atakiem, zyskuje 3 Wzrost Obrażeń w następnej turze.

964. [AI · name] 공격 기능 과열
   źródło: Passives_Enemy.json :: dataList[id=9100701].name
   EN: Overheating Attack Function
   PL: Overheating Attack Function

965. [AI · desc] 흐트러짐 상태가 된다면, 이후로 부여하는 파열, 파열 횟수 3 감소
   źródło: Passives_Enemy.json :: dataList[id=9100702].desc
   EN: After being staggered, inflict 3 less Rupture and Rupture Count
   PL: po przejściu w stan Oszołamienia, nakłada o 3 mniej Rozdarcia i Liczników Rozdarcia

966. [AI · name] 파손 기능 완전 손상
   źródło: Passives_Enemy.json :: dataList[id=9100702].name
   EN: Breakable Disuniter
   PL: Breakable Disuniter

967. [AI · desc] 흐트러짐 상태가 된다면, 이후로 부여하는 진동, 진동 횟수 3 감소
   źródło: Passives_Enemy.json :: dataList[id=9100703].desc
   EN: After being staggered, inflict 3 less Tremor and Tremor Count
   PL: po przejściu w stan Oszołamienia, nakłada o 3 mniej Wstrząsu i Liczników Wstrząsu

968. [AI · name] 흔들림 기능 완전 손상
   źródło: Passives_Enemy.json :: dataList[id=9100703].name
   EN: Breakable Thumper
   PL: Breakable Thumper

969. [AI · desc] 턴동안 앞면 적중한 코인 수만큼 공진을 얻음. (최대 10)
   źródło: Passives_Enemy.json :: dataList[id=9100801].desc
   EN: Gain Resonant by the number of heads Coins that successfully hit during a turn. (Max 10)
   PL: zyskuje Resonant w liczbie równej liczbie monet, które trafiły jako Awers w ciągu tury. (maks. 10)

970. [AI · name] 스패너 가동
   źródło: Passives_Enemy.json :: dataList[id=9100801].name
   EN: Spanner Up
   PL: Spanner Up

971. [AI · desc] 웨이브동안 죽은 아군 수만큼 진동을 추가 부여
   źródło: Passives_Enemy.json :: dataList[id=9100802].desc
   EN: Inflict more Tremor by the number of allies that have died this wave
   PL: nakłada o więcej Wstrząsu w zależności od liczby sojuszników, którzy zginęli w tej fali

972. [AI · name] 장미스패너 공방 대표
   źródło: Passives_Enemy.json :: dataList[id=9100802].name
   EN: Rosespanner Workshop Rep
   PL: Rosespanner Workshop Rep

973. [AI · desc] 혼자 남으면 매 턴마다 공진 1, 진동 동화 1 얻음.
   źródło: Passives_Enemy.json :: dataList[id=9100803].desc
   EN: When alone, gain 1 Resonant and 1 Tremor Sync every turn.
   PL: gdy zostanie sam, co turę zyskuje 1 Resonant i 1 Synchronizację Wstrząsu.

974. [AI · name] 마지막인건가요
   źródło: Passives_Enemy.json :: dataList[id=9100803].name
   EN: Guess I'm the Last
   PL: Guess I'm the Last

975. [AI · desc] 혼자 남았을 때, 자신을 마지막으로 공격한 사람을 다음 턴에 지정함.
   źródło: Passives_Enemy.json :: dataList[id=9100804].desc
   EN: When alone, marks the last unit that attacked this character as a target next turn.
   PL: gdy zostanie sam, oznacza jako cel jednostkę, która ostatnia zaatakowała tę jednostkę, w następnej turze.

976. [AI · name] 어쩔 수 없네요
   źródło: Passives_Enemy.json :: dataList[id=9100804].name
   EN: I've Got No Choice
   PL: I've Got No Choice

977. [AI · desc] 턴동안 진행한 합만큼 얽혀온 저주 부적을 얻음.
   źródło: Passives_Enemy.json :: dataList[id=9100901].desc
   EN: Gain Entangled Curse Talismans by the number of clashes the unit engaged in during a turn.
   PL: zyskuje Splątane Talizmany Przekleństwa w liczbie równej liczbie starań przeprowadzonych przez jednostkę w ciągu tury.

978. [AI · name] 얽혀오는 저주 부적
   źródło: Passives_Enemy.json :: dataList[id=9100901].name
   EN: Entangling Curse Talisman
   PL: Entangling Curse Talisman

979. [AI · desc] 얽혀온 저주 부적이 10이라면, 10만큼 흐트러짐 손상. 전부 소멸.
   źródło: Passives_Enemy.json :: dataList[id=9100902].desc
   EN: At 10 Entangled Curse Talismans, raise stagger threshold by 10, then remove the status.
   PL: przy 10 Splątanych Talizmanach Przekleństwa, podnosi Próg Oszołomienia o 10, a następnie usuwa ten status.

980. [AI · name] 옭아매인 저주 부적
   źródło: Passives_Enemy.json :: dataList[id=9100902].name
   EN: Strangling Curse Talisman
   PL: Strangling Curse Talisman

981. [AI · desc] 체력이 30%이하일 때, 부여하는 다시 붙여진 저주 부적 +1
   źródło: Passives_Enemy.json :: dataList[id=9100903].desc
   EN: At 30% or less HP, inflict +1 Reattached Curse Talisman
   PL: przy 30% HP lub mniej, nakłada o 1 więcej Ponownie Przymocowany Talizman Przekleństwa

982. [AI · name] 증식하는 저주 부적
   źródło: Passives_Enemy.json :: dataList[id=9100903].name
   EN: Multiplying Curse Talisman
   PL: Multiplying Curse Talisman

983. [AI · desc] 체력이 30%이하일 때, 공격 종료 시 대상에게 다시 붙여진 저주 부적이 5이상이라면 다음 턴에 마비 2 부여
   źródło: Passives_Enemy.json :: dataList[id=9100904].desc
   EN: At 30% or less HP, if the target has 5+ Reattached Curse Talisman after an attack is finished, inflict 2 Paralyze next turn.
   PL: przy 30% HP lub mniej, jeżeli po zakończeniu ataku cel ma 5+ Ponownie Przymocowanego Talizmanu Przekleństwa, nakłada 2 Paraliżu w następnej turze.

984. [AI · name] 침식하는 저주 부적
   źródło: Passives_Enemy.json :: dataList[id=9100904].name
   EN: Encroaching Curse Talisman
   PL: Encroaching Curse Talisman

985. [AI · desc] 자신이 체력이 70% 미만이면, 현재 체력이 자신을 제외하고 가장 낮은 아군을 지정함\n아군 공격 시 피해량만큼 체력 회복.\n아군 처치 시 피해량의 2배만큼 체력 회복.
   źródło: Passives_Enemy91-4.json :: dataList[id=9007701].desc ; dataList[id=9007801].desc ; dataList[id=9007901].desc ; dataList[id=9008001].desc ; dataList[id=9008101].desc
   EN: At less than 70% HP, targets another ally with the least current HP.\nWhen attacking an ally, heals HP by the damage dealt.\nWhen defeating an ally, heals HP by double the damage dealt.
   PL: przy mniej niż 70% HP, wskazuje innego sojusznika z najniższym aktualnym HP.\natakując sojusznika, przywraca HP równe zadanym obrażeniom.\nzabijając sojusznika, przywraca HP równe podwojonym zadanym obrażeniom.

986. [AI · name] 게판
   źródło: Passives_Enemy91-4.json :: dataList[id=9007701].name ; dataList[id=9007801].name ; dataList[id=9007901].name ; dataList[id=9008001].name ; dataList[id=9008101].name
   EN: A Crab-eat-crab World
   PL: A Crab-eat-crab World

987. [AI · desc] 스테이지 시작 시, 오래된 게딱지 탄을 1 얻음
   źródło: Passives_Enemy91-4.json :: dataList[id=9008102].desc
   EN: Encounter Start: Gain 1 Molted Shell Shot
   PL: na początku walki: zyskuje 1 Molted Shell Shot

988. [AI · name] 오래된 게딱지 탄
   źródło: Passives_Enemy91-4.json :: dataList[id=9008102].name
   EN: Molted Shell Shot
   PL: Molted Shell Shot

989. [AI · desc] 합 승리 시 호흡 횟수 1 증가\n호흡 횟수 5당 코인 위력 +1 (최대 3)
   źródło: Passives_check4.json :: dataList[id=1010311].desc
   EN: On Clash Win, gain +1 [Breath] Count\nCoin Power +1 for every 5 [Breath] Count (max 3)
   PL: po wygranej w Starciu, zyskuje +1 Licznik [Breath]\nMoc Monet +1 za każde 5 Liczników [Breath] (maks. 3)

990. [AI · name] 냉정
   źródło: Passives_check4.json :: dataList[id=1010311].name
   EN: Poised
   PL: Poised

991. [AI · desc] 공격 종료 시 충전 횟수 1 증가\n공격 종료 시 무작위 아군의 충전 횟수 1 증가
   źródło: Passives_check4.json :: dataList[id=1020211].desc
   EN: Gain +1 [Charge] Count at Attack End\nA random ally gains +1 [Charge] Count at Attack End
   PL: po zakończeniu ataku, zyskuje +1 Licznik [Charge]\npo zakończeniu ataku, losowy sojusznik zyskuje +1 Licznik [Charge]

992. [AI · name] 자가충전
   źródło: Passives_check4.json :: dataList[id=1020211].name
   EN: Self-charging
   PL: Self-charging

993. [AI · desc] 전투 시작 시 정신력이 가장 낮은 아군 2명의 정신력 15 회복.\n대상이 N사 광신도면 광신 2 부여
   źródło: Passives_check4.json :: dataList[id=1020411].desc
   EN: Combat Start: Heal 15 SP for 2 allies that have the lowest SP\nIf the ally is an "N Corp. Fanatic", also apply 2 [AssemblePersonality]
   PL: na początku walki: przywraca 15 Poczytalności 2 sojusznikom z najniższą Poczytalnością.\njeżeli sojusznik jest Fanatykiem Korp. N, nakłada dodatkowo 2 [AssemblePersonality]

994. [AI · name] 휘파람
   źródło: Passives_check4.json :: dataList[id=1020411].name
   EN: Whistles
   PL: Whistles

995. [AI · desc] 전투 시작 시 정신력이 가장 낮은 아군 1명의 정신력 15 회복.\n대상이 N사 광신도면 광신 2 부여
   źródło: Passives_check4.json :: dataList[id=1020431].desc
   EN: Combat Start: Heal 15 SP for 1 ally that has the lowest SP\nIf the ally is an "N Corp. Fanatic", also apply 2 [AssemblePersonality]
   PL: na początku walki: przywraca 15 Poczytalności 1 sojusznikowi z najniższą Poczytalnością.\njeżeli sojusznik jest Fanatykiem Korp. N, nakłada 2 [AssemblePersonality]

996. [AI · name] 속삭임
   źródło: Passives_check4.json :: dataList[id=1020431].name
   EN: Whispers
   PL: Whispers

997. [AI · desc] 적 처치 시 충전 횟수 3 증가 (턴 당 최대 3회 발동)
   źródło: Passives_check4.json :: dataList[id=1040511].desc
   EN: Upon defeating an enemy, gain +3 Charge Count (3 times per turn)
   PL: po pokonaniu wroga zyskuje +3 Liczniki Ładowania (uruchamia się maks. 3 razy na turę)

998. [AI · name] 차원 마검
   źródło: Passives_check4.json :: dataList[id=1040511].name
   EN: Dimensional Demon Edge
   PL: Dimensional Demon Edge

999. [AI · desc] 최대 체력이 가장 낮은 아군 1명이 적 처치 시 충전 횟수 3 증가 (턴 당 최대 1회 발동)
   źródło: Passives_check4.json :: dataList[id=1040531].desc
   EN: When an ally with the lowest Max HP defeats an enemy, they gain +3 Charge Count (Once per turn)
   PL: gdy sojusznik z najniższym Maks. HP pokona wroga, zyskuje on +3 Liczniki Ładowania (uruchamia się 1 raz na turę)

1000. [AI · name] 차원 굴절 칼날 - Type: Blade Mk7
   źródło: Passives_check4.json :: dataList[id=1040531].name
   EN: Dimensional Refraction Edge - Type: Blade Mk7
   PL: Dimensional Refraction Edge - Type: Blade Mk7

1001. [AI · desc] 피격 시 충전 횟수 1 증가 (최대 6회)\n합 패배 시 충전 횟수 1 증가 (최대 6회, 피격 시 조건과 별도로 판정)
   źródło: Passives_check4.json :: dataList[id=1050311].desc
   EN: When attacked, gain +1 Charge Count. (Up to 6 times)\nAfter losing a clash, gain +1 Charge Count. (Up 6 times, counted independently of hits taken)
   PL: przy trafieniu, zyskuje +1 Licznik Ładowania. (do 6 razy)\npo przegranej w Starciu, zyskuje +1 Licznik Ładowania. (do 6 razy, liczone niezależnie od otrzymanych trafień)

1002. [AI · name] 견뎌내기
   źródło: Passives_check4.json :: dataList[id=1050311].name
   EN: Enduring Spirit
   PL: Enduring Spirit

1003. [AI · desc] 턴 종료 시 충전 횟수 5당 다음 턴의 속도 최대 값 +2 (최대 6)\n턴 시작 시 충전 횟수가 5 이상 있으면 자신의 가장 오른쪽 슬롯 1개에 도발치 3 상승.
   źródło: Passives_check4.json :: dataList[id=1050611].desc
   EN: At the end of the turn, gain +2 Max Speed per 5 Charge Count next turn. (Max 6)\nAt the start of the turn, if at 5+ Charge Count, gain 3 Aggro to this unit's rightmost slot.
   PL: na koniec tury, za każde 5 Liczników Ładowania, Maks. Szybkość +2 w następnej turze. (maks. 6)\nna początku tury, przy 5+ Licznikach Ładowania, zyskuje 3 Aggro na najbardziej wysuniętym na prawo slocie tej jednostki.

1004. [AI · name] rrR-#4 슈트 가압 가동
   źródło: Passives_check4.json :: dataList[id=1050611].name
   EN: Activate rrR-#4 Suit Pressurization
   PL: Activate rrR-#4 Suit Pressurization

1005. [AI · desc] 전투 시작 시 충전 횟수가 5 이상 있으면, 다음 턴에 신속 2를 얻음.<style="highlight">충전 횟수가 10 이상 있으면, 신속 1을 추가로 얻음.</style>
   źródło: Passives_check4.json :: dataList[id=1060611].desc
   EN: If at 5+ Charge Count at the start of the combat phase, gain 2 Haste. <style="highlight">At 10+ Charge Count, gain 1 additional Haste.</style>
   PL: jeżeli na początku fazy walki ma 5+ Liczników Ładowania, zyskuje 2 Pośpiechu. <style="highlight">przy 10+ Licznikach Ładowania, dodatkowo zyskuje 1 Pośpiechu.</style>

1006. [AI · name] 익숙해진 정리 업무
   źródło: Passives_check4.json :: dataList[id=1060611].name
   EN: Cleanup Mastery
   PL: Cleanup Mastery

1007. [AI · desc] 다음 턴 시작 시 (분노 공명 수)만큼 충전 횟수 증가.\n충전 횟수가 5 이상이면 신속 1, 공격 위력 증가 1을 얻음\n상시 발동: 스테이지 시작 시 탄환 +3
   źródło: Passives_check4.json :: dataList[id=1070311].desc
   EN: Gain (Wrath Reson.) Charge Count next turn.\nAt 5+ Charge Count, gain 1 Haste and Attack Power Up.\nAlways Activate: At the start of the stage, gain +3 Ammo.
   PL: w następnej turze zyskuje Liczniki Ładowania równe (Rezonansowi Gniewu).\nprzy 5+ Licznikach Ładowania, zyskuje 1 Pośpiechu i Wzrost Mocy Ataku.\nZawsze aktywne: na początku etapu, zyskuje +3 Amunicji.

1008. [AI · name] 풀 뜯을 준비
   źródło: Passives_check4.json :: dataList[id=1070311].name
   EN: Raring to Graze
   PL: Raring to Graze

1009. [AI · desc] 아군이 사망하면 다음 턴 시작 시 정신력이 10 감소하고, 타격 위력 증가 1을 얻음\n생존한 N사 광신도가 파티에 자신 포함 4명 이상 있을 때 코인 위력 +1
   źródło: Passives_check4.json :: dataList[id=1070411].desc
   EN: When an ally is defeated, lose 10 SP and gain 1 Blunt Power Up next turn.\nIf 4 or more surviving units in the team, including this unit, are 'N Corp. Fanatics', Coin Power +1.
   PL: gdy ginie sojusznik, na początku następnej tury traci 10 Poczytalności i zyskuje 1 Wzrost Mocy Uderzenia\njeżeli w drużynie, włącznie z tą jednostką, przetrwa 4 lub więcej Fanatyków Korp. N, Moc Monet +1.

1010. [AI · name] 젠장...
   źródło: Passives_check4.json :: dataList[id=1070411].name
   EN: Bugger…
   PL: Bugger…

1011. [AI · desc] 전투 시작 시 공격 위력 증가를 (우울 공명 수/3)만큼 얻음\n턴 종료 시 이번 턴에 피해를 주지 못한 경우 정신력 -15
   źródło: Passives_check4.json :: dataList[id=1080211].desc
   EN: At the start of the combat phase, gain (Gloom Reson. / 3) Attack Power Up.\nIf this unit fails to deal damage this turn, lose 15 SP at the end of the turn.
   PL: na początku fazy walki zyskuje Wzrost Mocy Ataku w liczbie równej (Rezonans Posępności / 3)\njeżeli jednostka nie zada obrażeń w tej turze, traci 15 Poczytalności na koniec tury.

1012. [AI · name] 뇌파집속
   źródło: Passives_check4.json :: dataList[id=1080211].name
   EN: Brainwave Focus
   PL: Brainwave Focus

1013. [AI · desc] 공격 스킬로 대상의 체력에 피해를 주지 못한 경우, 다음 턴에 최대 체력의 10%만큼 보호막을 얻음 (최대 30)
   źródło: Passives_check4.json :: dataList[id=1080511].desc
   EN: If this unit fails to deal HP damage using attack skills in a turn, gain a Shield equal to 10% of Max HP next turn. (Max 30)
   PL: jeżeli jednostka nie zada obrażeń HP Umiejętnościami ataku w turze, zyskuje Tarczę równą 10% Maks. HP w następnej turze. (maks. 30)

1014. [AI · name] 차오르는 액체
   źródło: Passives_check4.json :: dataList[id=1080511].name
   EN: Filling Fluid
   PL: Filling Fluid

1015. [AI · desc] 연결한 죄 중 마지막 죄의 마지막 코인의 피해량 +20%\n자신을 제외한 아군의 스킬로 호흡 횟수가 증가할 때 50% 확률로 자신의 호흡 횟수 1 증가
   źródło: Passives_check4.json :: dataList[id=1100211].desc
   EN: The last Coin on the last skill in the chain deals +20% damage.\nWhenever an ally other than this unit gains Poise Count, this unit gains +1 Poise Count at a 50% chance.
   PL: ostatnia Moneta ostatniej Umiejętności w łańcuchu zadaje +20% obrażeń.\nza każdym razem, gdy sojusznik inny niż ta jednostka zyskuje Licznik Poise, ta jednostka zyskuje +1 Licznik Poise z szansą 50%.

1016. [AI · name] 살수
   źródło: Passives_check4.json :: dataList[id=1100211].name
   EN: Slayer
   PL: Slayer

1017. [AI · summary] 연결한 죄 중 마지막 죄의 마지막 코인의 피해량 +20%. 호흡 횟수 추가 증가
   źródło: Passives_check4.json :: dataList[id=1100211].summary
   EN: The last Coin on the last Skill in the chain deals +20% damage. Gain additional Poise Count
   PL: ostatnia Moneta ostatniej Umiejętności w łańcuchu zadaje +20% obrażeń. zyskuje dodatkowe Liczniki Poise

1018. [AI · desc] 합 승리, 적 처치 시 회복하는 정신력 50% 감소\n생존한 N사 광신도가 자신을 포함하여 5명 이상 있을 때, N사 광신도들의 피해량 +10%
   źródło: Passives_check4.json :: dataList[id=1100511].desc
   EN: Heal 50% less SP from winning a clash or defeating an enemy.\nIf 5 or more surviving units, including this unit, are 'N Corp. Fanatics', they deal +10% damage.
   PL: przywraca o 50% mniej Poczytalności za wygraną w Starciu lub pokonanie wroga.\njeżeli 5 lub więcej żywych jednostek, włącznie z tą jednostką, to Fanatyków Korp. N, zadają one +10% obrażeń.

1019. [AI · name] 광염
   źródło: Passives_check4.json :: dataList[id=1100511].name
   EN: Mad Flame
   PL: Mad Flame

1020. [AI · desc] 편성 순서가 가장 빠른 인격 순서로 [CandyForCharon]이 없는 적 1명에게 턴 시작 시 [CandyForCharon]을 부여함
   źródło: Passives_fools.json :: dataList[id=899901].desc
   EN: Turn Start: in Deployment Order, inflict [CandyForCharon] against 1 enemy without [CandyForCharon]
   PL: na Początku tury nakłada [CandyForCharon] na 1 wroga bez [CandyForCharon], według kolejności rozmieszczenia

1021. [AI · name] 사탕 있어?
   źródło: Passives_fools.json :: dataList[id=899901].name
   EN: Got Candy?
   PL: Got Candy?

1022. [AI · desc] 스테이지 시작 시, 베르길리우스가 스테이지동안 유지되는 보호막 일정량 얻음\n보호막이 사라지면, 해당 턴 종료됨
   źródło: Passives_fools.json :: dataList[id=899902].desc
   EN: Encounter Start: Vergilius gains a certain amount of Shield that lasts for the duration of the Encounter\nTurn ends when the Shield is broken
   PL: Początek walki: Vergilius zyskuje pewną ilość Tarczy utrzymującej się przez tę walkę\ntura kończy się, gdy Tarcza zostaje złamana

1023. [AI · name] 붉은 기운
   źródło: Passives_fools.json :: dataList[id=899902].name
   EN: The Red Aura
   PL: The Red Aura

1024. [AI · desc] 보호막이 소모되면, 패턴 변경됨\n- 속도가 20으로 고정됨\n- 체력 피해를 더 이상 받지 않음
   źródło: Passives_fools.json :: dataList[id=899903].desc
   EN: When the Shield is depleted, gains a new pattern\n- Fix Speed to 20\n- No longer takes any HP damage
   PL: po zużyciu Tarczy przybiera nowy wzorzec\n- Szybkość zostaje ustalona na 20\n- nie otrzymuje już żadnych obrażeń HP

1025. [AI · name] 부릉부릉. 화났어
   źródło: Passives_fools.json :: dataList[id=899903].name
   EN: Vroom-vroom. Angry now
   PL: Vroom-vroom. Angry now
