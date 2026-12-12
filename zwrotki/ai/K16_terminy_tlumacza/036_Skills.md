# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Skills` · elementów: 595

1. [AI · desc] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills.json :: dataList[id=1010201].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1020301].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 [Burst]
   PL: [OnSucceedAttackHead] Nakłada 1 Rozerwania

2. [AI · desc] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills.json :: dataList[id=1010201].levelList[level=2].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 [Burst]
   PL: [OnSucceedAttackHead] Nakłada 2 Rozerwania

3. [AI · desc] [OnSucceedAttack] 다음 턴에 관통 취약 1 부여
   źródło: Skills.json :: dataList[id=1010202].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1010202].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 [PenetrateTakeDamageUp] next turn
   PL: [OnSucceedAttack] Nakłada w następnej turze 1 Wrażliwości na Przebicie

4. [AI · desc] [OnSucceedAttack] 파열 1 부여
   źródło: Skills.json :: dataList[id=1010202].levelList[level=4].coinlist[#2].coindescs[#1].desc ; dataList[id=1010203].levelList[level=4].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] Nakłada 1 Rozerwania

5. [AI · desc] [WinDuel] 다음 턴에 마비 3 부여\n[WinDuel] 파열 횟수 1 부여
   źródło: Skills.json :: dataList[id=1010203].levelList[level=4].desc
   EN: [WinDuel] Inflict 3 [Paralysis] next turn\n[WinDuel] Inflict +1 [Burst] Count
   PL: [WinDuel] Nakłada w następnej turze 3 Paraliżu\n[WinDuel] Nakłada +1 Licznika Rozerwania

6. [AI · desc] [WhenUse] 진동 횟수 2를 얻음
   źródło: Skills.json :: dataList[id=1010401].levelList[level=1].desc
   EN: [WhenUse] Gain +2 [Vibration] Count
   PL: [WhenUse] Zyskuje +2 Licznika Drżenia

7. [AI · desc] [WhenUse] 진동 횟수 3을 얻음
   źródło: Skills.json :: dataList[id=1010401].levelList[level=2].desc ; dataList[id=1010401].levelList[level=4].desc
   EN: [WhenUse] Gain +3 [Vibration] Count
   PL: [WhenUse] Zyskuje +3 Licznika Drżenia

8. [AI · desc] [StartBattle] 자신의 진동 횟수를 6 소모하여 공격 가중치 3 스킬로 변경
   źródło: Skills.json :: dataList[id=1010402].levelList[level=1].desc ; dataList[id=1010402].levelList[level=2].desc
   EN: [StartBattle] Consume 6 [Vibration] Count on self to turn this into an AoE skill with 3 Atk Weight
   PL: [StartBattle] Zużywa 6 Licznika Drżenia, by zamienić tę Umiejętność w atak obszarowy o wadze ataku 3

9. [AI · desc] [StartBattle] 자신의 진동 횟수를 6 소모하여 공격 가중치 3 스킬로 변경\n메인 타겟의 침잠 횟수가 6 이상이면, 코인 위력 +1
   źródło: Skills.json :: dataList[id=1010402].levelList[level=4].desc
   EN: [StartBattle] Consume 6 [Vibration] Count on self to turn this into an AoE skill with 3 Atk Weight\nIf main target has 6+ [Sinking] Count, Coin Power +1
   PL: [StartBattle] Zużywa 6 Licznika Drżenia, by zamienić tę Umiejętność w atak obszarowy o wadze ataku 3\nJeżeli główny cel ma 6+ Licznika Zatonięcia, Moc Monet +1

10. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수가 10 이상이면, 피해량의 30%만큼 추가 피해
   źródło: Skills.json :: dataList[id=1010403].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If this unit has 10+ [Vibration] Count, deal 30% of damage dealt as bonus damage
   PL: [OnSucceedAttack] Jeżeli ta jednostka ma 10+ Licznika Drżenia, zadaje dodatkowe obrażenia równe 30% zadanych obrażeń

11. [AI · desc] [DefeatDuel] 정신력 20 감소\n[WhenUse] 진동 횟수 6을 얻음
   źródło: Skills.json :: dataList[id=1010403].levelList[level=1].desc ; dataList[id=1010403].levelList[level=4].desc
   EN: [DefeatDuel] Lose 20 SP\n[WhenUse] Gain +6 [Vibration] Count
   PL: [DefeatDuel] Traci 20 Poczytalności\n[WhenUse] Zyskuje +6 Licznika Drżenia

12. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수가 10 이상이면, 피해량의 40%만큼 추가 피해
   źródło: Skills.json :: dataList[id=1010403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If this unit has 10+ [Vibration] Count, deal 40% of damage dealt as bonus damage
   PL: [OnSucceedAttack] Jeżeli ta jednostka ma 10+ Licznika Drżenia, zadaje dodatkowe obrażenia równe 40% zadanych obrażeń

13. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 1 증가
   źródło: Skills.json :: dataList[id=1020201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +1 [Charge] Count
   PL: [OnSucceedAttack] Zwiększa własny Licznik Ładunku o 1

14. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 2 증가
   źródło: Skills.json :: dataList[id=1020201].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1020201].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +2 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje +2 Licznika Ładunku

15. [AI · desc] [WhenUse] 자신의 충전 횟수 2 증가
   źródło: Skills.json :: dataList[id=1020201].levelList[level=4].desc
   EN: [WhenUse] Gain +2 [Charge] Count
   PL: [WhenUse] Zyskuje +2 Licznika Ładunku

16. [AI · desc] [OnSucceedAttack] 충전 횟수를 3 소모하여 다음 턴에 속박 4 부여
   źródło: Skills.json :: dataList[id=1020202].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1020202].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1020202].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Consume 3 [Charge] Count to inflict 4 [Binding] next turn
   PL: [OnSucceedAttack] Zużywa 3 Licznika Ładunku, aby w następnej turze nałożyć 4 Spętania

17. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 3 증가
   źródło: Skills.json :: dataList[id=1020202].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +3 [Charge] Count
   PL: [OnSucceedAttack] Zwiększa własny Licznik Ładunku o 3

18. [AI · desc] [WhenUse] 자신의 충전 횟수 3 증가
   źródło: Skills.json :: dataList[id=1020202].levelList[level=4].desc
   EN: [WhenUse] Gain +3 [Charge] Count
   PL: [WhenUse] Zwiększa własny Licznik Ładunku o 3

19. [AI · desc] [OnSucceedAttack] 충전 횟수를 5 소모하여 다음 턴에 공격 위력 감소 2 부여. 마비 3 부여
   źródło: Skills.json :: dataList[id=1020203].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1020203].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Consume 5 [Charge] Count to inflict 2 [Reduction] and 3 [Paralysis] next turn
   PL: [OnSucceedAttack] Zużywa 5 Licznika Ładunku, aby w następnej turze nałożyć 2 Spadku Mocy Ataku. Nakłada 3 Paraliżu

20. [AI · desc] 충전 횟수가 5 이상이면, 합 위력 +2
   źródło: Skills.json :: dataList[id=1020203].levelList[level=4].desc
   EN: At 5+ [Charge] Count, Clash Power +2
   PL: Przy 5+ Licznikach Ładunku Moc Starcia +2

21. [AI · desc] [OnSucceedAttack] 파열 2 부여
   źródło: Skills.json :: dataList[id=1020301].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1020301].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada 2 Rozerwania

22. [AI · desc] [OnSucceedAttackHead] 파열 5 부여
   źródło: Skills.json :: dataList[id=1020303].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 5 [Burst]
   PL: [OnSucceedAttackHead] Nakłada 5 Rozerwania

23. [AI · desc] 이 스킬로 적 처치 시 모든 아군의 정신력을 10 회복시키고, 모든 아군에게 관통 피해량 증가, 타격 피해량 증가 1 부여
   źródło: Skills.json :: dataList[id=1020403].levelList[level=3].desc ; dataList[id=1020403].levelList[level=4].desc
   EN: On kill, heal 10 SP for all allies and apply 1 [PenetrateDamageUp] and [HitDamageUp]
   PL: Po zabiciu wroga tą Umiejętnością sojusznicy odzyskują 10 Poczytalności i zyskują 1 Wzrost Obrażeń Przebicia i Uderzenia

24. [AI · desc] [OnSucceedAttack] 파열 3 부여
   źródło: Skills.json :: dataList[id=1020601].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1020601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1020601].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1020602].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1020602].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1020603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada 3 Rozerwania

25. [AI · desc] 대상의 <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>이 3 이상이면 코인 위력 +1
   źródło: Skills.json :: dataList[id=1020601].levelList[level=2].desc
   EN: If target has 3+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u>, Coin Power +1
   PL: Jeżeli cel ma 3+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwania</link></u></color>, Moc Monet +1

26. [AI · desc] 대상의 파열 3 당 코인 위력 +1 (최대 2)
   źródło: Skills.json :: dataList[id=1020601].levelList[level=4].desc
   EN: Coin Power +1 for every 3 [Burst] on target (max 2)
   PL: Moc Monet +1 za każde 3 Rozerwania na celu (maks. 2)

27. [AI · desc] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills.json :: dataList[id=1020602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 [Burst]
   PL: [OnSucceedAttackHead] Nakłada 3 Rozerwania

28. [AI · desc] [OnSucceedAttack] 대상에게 <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>이 6 이상 있으면, 다음 턴에 약점 분석 부여
   źródło: Skills.json :: dataList[id=1020602].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1020602].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1020602].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 6+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u>, inflict [WeaknessAnalysis] next turn
   PL: [OnSucceedAttack] Jeżeli cel ma 6+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwania</link></u></color>, nakłada w następnej turze Analizę Słabości

29. [AI · desc] 대상에게 <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>이 6 이상 있으면 코인 위력 +1\n[WinDuel] 파열 횟수 3 증가
   źródło: Skills.json :: dataList[id=1020602].levelList[level=2].desc
   EN: If target has 6+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u>, Coin Power +1\n[WinDuel] Inflict +3 [Burst] Count
   PL: Jeżeli cel ma 6+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwania</link></u></color>, Moc Monet +1\n[WinDuel] Zwiększa Licznik Rozerwania celu o 3

30. [AI · desc] 대상의 파열 6 당 코인 위력 +1 (최대 2)\n[WinDuel] 파열 횟수 3 증가
   źródło: Skills.json :: dataList[id=1020602].levelList[level=4].desc
   EN: Coin Power +1 for every 6 [Burst] on target (max 2)\n[WinDuel] Inflict +3 [Burst] Count
   PL: Moc Monet +1 za każde 6 Rozerwania na celu (maks. 2)\n[WinDuel] Zwiększa Licznik Rozerwania celu o 3

31. [AI · desc] [OnSucceedAttack] 파열 3 부여
   źródło: Skills.json :: dataList[id=1020603].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1050302].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1050302].levelList[level=4].coinlist[#2].coindescs[#0].desc ; dataList[id=1070303].levelList[level=1].coinlist[#4].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Rupture
   PL: [OnSucceedAttack] Nakłada 3 Rozerwania

32. [AI · desc] 대상의 파열 3 당 피해량 +10% (최대 20%)
   źródło: Skills.json :: dataList[id=1020603].levelList[level=3].desc
   EN: Deal +10% damage for every 3 [Burst] on target (max 20%)
   PL: Zadaje +10% obrażeń za każde 3 Rozerwania na celu (maks. 20%)

33. [AI · desc] 대상의 파열 3 당 피해량 +10% (최대 50%)\n[WinDuel] 파열 횟수 2 증가
   źródło: Skills.json :: dataList[id=1020603].levelList[level=4].desc
   EN: Deal +10% damage for every 3 [Burst] on target (max 50%)\n[WinDuel] Inflict +2 [Burst] Count
   PL: Zadaje +10% obrażeń za każde 3 Rozerwania na celu (maks. 50%)\n[WinDuel] Zwiększa Licznik Rozerwania celu o 2

34. [AI · desc] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills.json :: dataList[id=1030201].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1050302].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1050302].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1050302].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1050302].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1070601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1070601].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1070601].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1070601].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=1070603].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1070603].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1070603].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1070603].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1070603].levelList[level=4].coinlist[#2].coindescs[#0].desc ; dataList[id=1070603].levelList[level=4].coinlist[#3].coindescs[#0].desc ; dataList[id=1100103].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1100103].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1100103].levelList[level=4].coinlist[#2].coindescs[#0].desc ; dataList[id=1110101].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 Rupture
   PL: [OnSucceedAttackHead] Nakłada 1 Rozerwania

35. [AI · desc] [OnSucceedAttack] 파열 1 부여
   źródło: Skills.json :: dataList[id=1030201].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1030201].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1070303].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1070601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1070601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1070601].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1070601].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1110401].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1120503].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1120503].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1120503].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1120503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Rupture
   PL: [OnSucceedAttack] Nakłada 1 Rozerwania

36. [AI · desc] [OnSucceedAttackHead] 자신의 충전 횟수 2 증가
   źródło: Skills.json :: dataList[id=1030201].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1080201].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1080201].levelList[level=2].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Gain +2 Charge Count
   PL: [OnSucceedAttackHead] Zyskuje +2 Licznika Ładunku

37. [AI · desc] [OnSucceedAttackHead] 자신의 충전 횟수 4 증가
   źródło: Skills.json :: dataList[id=1030201].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Gain +4 Charge Count
   PL: [OnSucceedAttackHead] Zyskuje +4 Licznika Ładunku

38. [AI · desc] 충전 횟수가 5 이상이면, 코인 위력 +2
   źródło: Skills.json :: dataList[id=1030201].levelList[level=4].desc
   EN: At 5+ Charge Count, Coin Power +2
   PL: Przy 5+ Licznikach Ładunku Moc Monet +2

39. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 4 증가
   źródło: Skills.json :: dataList[id=1030202].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1030202].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1030202].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1030202].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1090501].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1090501].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1090501].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Gain +4 Charge Count
   PL: [OnSucceedAttack] Zyskuje +4 Licznika Ładunku

40. [AI · desc] 충전 횟수가 7 이상이면, 코인 위력 +1
   źródło: Skills.json :: dataList[id=1030202].levelList[level=4].desc
   EN: At 7+ Charge Count, Coin Power +1
   PL: Przy 7+ Licznikach Ładunku Moc Monet +1

41. [AI · desc] [OnSucceedAttackHead] 파열 5 부여
   źródło: Skills.json :: dataList[id=1030203].levelList[level=3].coinlist[#4].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 5 Rupture
   PL: [OnSucceedAttackHead] Nakłada 5 Rozerwania

42. [AI · desc] [WhenUse] 충전 횟수 10을 소모하여 코인 위력 +4\n충전 횟수가 10미만인 경우 체력 20% 감소
   źródło: Skills.json :: dataList[id=1030203].levelList[level=3].desc
   EN: [WhenUse] Spend 10 Charge Count to gain +4 Coin Power\nAt less than 10 Charge Count, lose 20% HP
   PL: [WhenUse] Zużywa 10 Licznika Ładunku, aby zyskać Moc Monet +4\nJeżeli Licznik Ładunku jest poniżej 10, traci 20% HP

43. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills.json :: dataList[id=1030402].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1030402].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1030402].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1050102].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1050102].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1080403].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1080403].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1100303].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1100303].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL: [OnSucceedAttack] Wybuch Drżenia

44. [AI · desc] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills.json :: dataList[id=1040201].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1050302].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1050302].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1060102].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1100101].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1110101].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1120101].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1120102].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] Nakłada 2 Rozerwania

45. [AI · desc] [OnSucceedAttack] 파열 2 부여
   źródło: Skills.json :: dataList[id=1040201].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1050302].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1060102].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1060102].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1060103].levelList[level=4].coinlist[#1].coindescs[#2].desc ; dataList[id=1070303].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=1100101].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1100601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1100601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1100601].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1110101].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1110101].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1120501].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1120501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1120501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] Nakłada 2 Rozerwania

46. [AI · desc] [OnSucceedAttackHead] 진동 횟수 2 증가
   źródło: Skills.json :: dataList[id=1050103].levelList[level=3].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttackHead] Nakłada +2 Licznika Drżenia

47. [AI · desc] [OnSucceedAttack] 진동 횟수 2 증가
   źródło: Skills.json :: dataList[id=1050103].levelList[level=4].coinlist[#3].coindescs[#0].desc ; dataList[id=1090503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1120502].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1120502].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1120502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada +2 Licznika Drżenia

48. [AI · desc] [OnSucceedAttackHead] 화상 1 부여
   źródło: Skills.json :: dataList[id=1050201].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1050201].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1050202].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1120201].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1120201].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1120201].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1120201].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=1120202].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1120202].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1120203].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1120203].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1120203].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 Burn
   PL: [OnSucceedAttackHead] Nakłada 1 Oparzenia

49. [AI · desc] [OnSucceedAttack] 화상 1 부여
   źródło: Skills.json :: dataList[id=1050201].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1050201].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1050201].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1050202].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1050202].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1060401].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1060401].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1080601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1080601].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1080601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1080601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1080601].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1080601].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1080602].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1080602].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1080602].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1080602].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1080602].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1080602].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1080603].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1080603].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1080603].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1080603].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1100502].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1100502].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1120201].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1120201].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1120201].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1120201].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1120202].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1120202].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1120203].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1120203].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1120203].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Burn
   PL: [OnSucceedAttack] Nakłada 1 Oparzenia

50. [AI · desc] [OnSucceedAttack] 화상 2 부여
   źródło: Skills.json :: dataList[id=1050201].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1050202].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1050202].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1050202].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1100501].levelList[level=2].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 2 Burn
   PL: [OnSucceedAttack] Nakłada 2 Oparzenia

51. [AI · desc] [OnSucceedAttack] 대상의 [Combustion]이 6 이상이면, 무작위 적 2명에게 화상 2 부여
   źródło: Skills.json :: dataList[id=1050202].levelList[level=2].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] If target has 6+ [Combustion], inflict 2 Burn on 2 random enemies
   PL: [OnSucceedAttack] Jeżeli cel ma 6+ [Combustion], nakłada 2 Oparzenia na 2 losowych wrogów

52. [AI · desc] [OnSucceedAttack] 대상의 [Combustion]이 6 이상이면, 무작위 적 2명에게 화상 3 부여
   źródło: Skills.json :: dataList[id=1050202].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1050203].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1050203].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If target has 6+ [Combustion], inflict 3 Burn on 2 random enemies
   PL: [OnSucceedAttack] Jeżeli cel ma 6+ [Combustion], nakłada 3 Oparzenia na 2 losowych wrogów

53. [AI · desc] [OnSucceedAttackHead] 화상 3 부여
   źródło: Skills.json :: dataList[id=1050203].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1050203].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 Burn
   PL: [OnSucceedAttackHead] Nakłada 3 Oparzenia

54. [AI · desc] [OnSucceedAttack] 화상 횟수 3 증가
   źródło: Skills.json :: dataList[id=1050203].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1050203].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Burn Count
   PL: [OnSucceedAttack] Zwiększa Licznik Oparzenia o 3

55. [AI · desc] 대상의 화상 위력이 5 이상이면, 코인 위력 +1
   źródło: Skills.json :: dataList[id=1050203].levelList[level=4].desc
   EN: If target has 5+ Burn, Coin Power +1
   PL: Jeżeli cel ma 5+ Oparzenia, Moc Monet +1

56. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 3 증가
   źródło: Skills.json :: dataList[id=1050301].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1050301].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1070301].levelList[level=2].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +3 Charge Count
   PL: [OnSucceedAttack] Zwiększa własny Licznik Ładunku o 3

57. [AI · desc] [WhenUse] 참격 보호 2 얻음\n자신의 충전 횟수 3 증가
   źródło: Skills.json :: dataList[id=1050301].levelList[level=4].desc
   EN: [WhenUse] Gain 2 Slash Protection\nGain +3 Charge Count
   PL: [WhenUse] Zyskuje 2 Ochrony przed Cięciem\nZwiększa własny Licznik Ładunku o 3

58. [AI · desc] [OnSucceedAttack] 충전 횟수 3을 소모하여 참격 취약 2 부여
   źródło: Skills.json :: dataList[id=1050302].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1050302].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Spend 3 Charge Count to inflict 2 Slash Fragility
   PL: [OnSucceedAttack] Zużywa 3 Licznika Ładunku, aby nakładać 2 Wrażliwości na Cięcie

59. [AI · desc] 자신의 충전 횟수가 5 이상이면, 코인 위력 +1
   źródło: Skills.json :: dataList[id=1050302].levelList[level=4].desc ; dataList[id=1050303].levelList[level=4].desc
   EN: If at 5+ Charge Count, Coin Power +1
   PL: Przy 5+ Liczniku Ładunku Moc Monet +1

60. [AI · desc] [OnSucceedAttack] 충전 횟수 2를 소모하여 방어 레벨 감소 2 부여
   źródło: Skills.json :: dataList[id=1050303].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1050303].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1050303].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1050303].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1050303].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1050303].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1050303].levelList[level=4].coinlist[#2].coindescs[#0].desc ; dataList[id=1050303].levelList[level=4].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Spend 2 Charge Count to inflict 2 Defense Level Down
   PL: [OnSucceedAttack] Zużywa 2 Licznika Ładunku, aby nakładać 2 Spadku Poziomu Obrony

61. [AI · desc] [StartBattle] 자신의 충전 횟수 2 증가
   źródło: Skills.json :: dataList[id=1050304].levelList[level=4].desc ; dataList[id=1090504].levelList[level=1].desc
   EN: [StartBattle] Gain +2 Charge Count
   PL: [StartBattle] Zwiększa własny Licznik Ładunku o 2

62. [AI · desc] [OnSucceedAttackHead] 자신의 충전 횟수 1 증가
   źródło: Skills.json :: dataList[id=1050503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1050503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Gain +1 Charge Count
   PL: [OnSucceedAttackHead] Zwiększa własny Licznik Ładunku o 1

63. [AI · desc] [OnSucceedAttackHead] 자신의 충전 횟수 2 증가
   źródło: Skills.json :: dataList[id=1050503].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1050503].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1050503].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1050503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Gain +2 Charge Count
   PL: [OnSucceedAttackHead] Zwiększa własny Licznik Ładunku o 2

64. [AI · desc] [OnSucceedAttack] [VibrationExplosion]\n[VibrationExplosion] 시 진동 횟수 3 감소, 충전 횟수를 전부 소모하여 (소모한 충전 횟수 X 5)% 만큼 [VibrationExplosion]의 흐트러짐 피해량이 증가함 (최대 50%)
   źródło: Skills.json :: dataList[id=1050503].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1050503].levelList[level=4].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nWhen triggering [VibrationExplosion], reduce [Vibration] Count by 3, then spend all Charge Count to further raise Stagger Threshold by (Charge Count x 5)% (Max 50%)
   PL: [OnSucceedAttack] Wywołuje [VibrationExplosion]\nPrzy wywołaniu [VibrationExplosion] zmniejsza Licznik [Vibration] o 3, po czym zużywa cały Ładunek, dodatkowo podnosząc Próg Przełamania o (zużyty Ładunek x 5)% (maks. 50%)

65. [AI · summary] [OnSucceedAttack] [VibrationExplosion]. 진동 횟수 3 감소. 충전 횟수를 소모하여 흐트러짐 피해량이 증가
   źródło: Skills.json :: dataList[id=1050503].levelList[level=3].coinlist[#3].coindescs[#0].summary ; dataList[id=1050503].levelList[level=4].coinlist[#3].coindescs[#0].summary
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 3; Spend Charge Count to further raise Stagger Threshold
   PL: [OnSucceedAttack] Wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] o 3. Zużywa Ładunek, aby podnieść Próg Przełamania

66. [AI · desc] [OnSucceedAttackHead] 충전 횟수 2 증가
   źródło: Skills.json :: dataList[id=1050601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Gain +2 Charge Count
   PL: [OnSucceedAttackHead] Zwiększa Licznik Ładunku o 2

67. [AI · desc] 충전 횟수가 10 이상이면, 최종 위력 + 1
   źródło: Skills.json :: dataList[id=1050601].levelList[level=1].desc
   EN: At 10+ Charge Count, Final Power +1
   PL: Przy 10+ Liczniku Ładunku Moc Końcowa +1

68. [AI · desc] [OnSucceedAttack] 충전 횟수 2 증가
   źródło: Skills.json :: dataList[id=1050601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1050601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +2 Charge Count
   PL: [OnSucceedAttack] Zwiększa Licznik Ładunku o 2

69. [AI · desc] 충전 횟수가 10 이상이면, 최종 위력 + 1\n속도가 7 이상이면, 피해량 +25%
   źródło: Skills.json :: dataList[id=1050601].levelList[level=2].desc
   EN: At 10+ Charge Count, Final Power +1\nAt 7+ Speed, deal +25% Damage
   PL: Przy 10+ Liczniku Ładunku Moc Końcowa +1\nPrzy 7+ Szybkości zadaje +25% obrażeń

70. [AI · desc] 충전 횟수가 10 이상이면, 최종 위력 + 2\n속도가 7 이상이면, 피해량 +25%\n[WhenUse] 자신의 충전 횟수 2 증가
   źródło: Skills.json :: dataList[id=1050601].levelList[level=4].desc
   EN: At 10+ Charge Count, Final Power +2\nAt 7+ Speed, deal +25% Damage\n[WhenUse] Gain +2 Charge Count
   PL: Przy 10+ Liczniku Ładunku Moc Końcowa +2\nPrzy 7+ Szybkości zadaje +25% obrażeń\n[WhenUse] Zwiększa własny Licznik Ładunku o 2

71. [AI · desc] [OnSucceedAttack] 충전 횟수 4 증가
   źródło: Skills.json :: dataList[id=1050602].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1050602].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1050602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +4 Charge Count
   PL: [OnSucceedAttack] Zwiększa Licznik Ładunku o 4

72. [AI · desc] 속도가 7 이상이면, 이 스킬에서 증가시키는 출혈 횟수 +1\n[WhenUse] 자신의 충전 횟수 4 증가
   źródło: Skills.json :: dataList[id=1050602].levelList[level=4].desc
   EN: At 7+ Speed, inflict +1 Bleed Count with this Skill\n[WhenUse] Gain +4 Charge Count
   PL: Przy 7+ Szybkości ta Umiejętność zwiększa Licznik Krwawienia o 1 więcej\n[WhenUse] Zwiększa własny Licznik Ładunku o 4

73. [AI · desc] [OnSucceedAttack] 충전 횟수 2 소모. 출혈 횟수 1 증가
   źródło: Skills.json :: dataList[id=1050603].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1050603].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1050603].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1050603].levelList[level=4].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Spend 2 Charge Count; Inflict +1 Bleed Count
   PL: [OnSucceedAttack] Zużywa 2 Licznika Ładunku; Zwiększa Licznik Krwawienia o 1

74. [AI · desc] [OnSucceedAttack] 충전 횟수 3 소모. 출혈 횟수 1 증가
   źródło: Skills.json :: dataList[id=1050603].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=1050603].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=1050603].levelList[level=4].coinlist[#0].coindescs[#2].desc ; dataList[id=1050603].levelList[level=4].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttack] Spend 3 Charge Count; Inflict +1 Bleed Count
   PL: [OnSucceedAttack] Zużywa 3 Licznika Ładunku; Zwiększa Licznik Krwawienia o 1

75. [AI · desc] [WhenUse] 충전 횟수가 10 이상이면, 코인 위력 +1
   źródło: Skills.json :: dataList[id=1050603].levelList[level=1].desc
   EN: [WhenUse] At 10+ Charge Count, Coin Power +1
   PL: [WhenUse] Przy 10+ Liczniku Ładunku Moc Monet +1

76. [AI · desc] [WhenUse] 충전 횟수가 10 이상이면, 코인 위력 +2
   źródło: Skills.json :: dataList[id=1050603].levelList[level=4].desc
   EN: [WhenUse] At 10+ Charge Count, Coin Power +2
   PL: [WhenUse] Przy 10+ Liczniku Ładunku Moc Monet +2

77. [AI · desc] [WhenUse] 보호막이 있는동안 피격 시 충전 횟수 1 증가 (턴 당 최대 10)
   źródło: Skills.json :: dataList[id=1050604].levelList[level=1].desc
   EN: [WhenUse] If attacked while shielded, gain +1 Charge Count (Max 10 per turn)
   PL: [WhenUse] Przy trafieniu w posiadaniu Tarczy zyskuje +1 Licznika Ładunku (maks. 10 na turę)

78. [AI · desc] [WhenUse] 보호막이 있는동안 피격 시 충전 횟수 2 증가 (턴 당 최대 10)
   źródło: Skills.json :: dataList[id=1050604].levelList[level=4].desc
   EN: [WhenUse] If attacked while shielded, gain +2 Charge Count (Max 10 per turn)
   PL: [WhenUse] Przy trafieniu w posiadaniu Tarczy zyskuje +2 Licznika Ładunku (maks. 10 na turę)

79. [AI · desc] [OnSucceedAttack] 파열 2 부여\n대상에게 [Burst]이 10 이상 있으면 피해량의 20%만큼 체력 회복
   źródło: Skills.json :: dataList[id=1060502].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1060502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture\nIf target has 10+ [Burst], heal by 20% of damage dealt
   PL: [OnSucceedAttack] Nakłada 2 Rozerwania\nJeżeli cel ma 10+ [Burst], odzyskuje HP równe 20% zadanych obrażeń

80. [AI · desc] [OnSucceedAttack] 파열 2 부여\n대상에게 [Burst]이 10 이상 있으면 피해량의 50%만큼 체력 회복
   źródło: Skills.json :: dataList[id=1060502].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1060502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1060502].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1060502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture\nIf target has 10+ [Burst], heal by 50% of damage dealt
   PL: [OnSucceedAttack] Nakłada 2 Rozerwania\nJeżeli cel ma 10+ [Burst], odzyskuje HP równe 50% zadanych obrażeń

81. [AI · desc] [OnSucceedAttack] 파열 4 부여
   źródło: Skills.json :: dataList[id=1060503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1060503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 4 Rupture
   PL: [OnSucceedAttack] Nakłada 4 Rozerwania

82. [AI · desc] [OnSucceedAttack] K사 앰플 만큼 파열 횟수 증가. (K사 앰플 x 5)% 만큼 피해량이 증가함
   źródło: Skills.json :: dataList[id=1060503].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1060503].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Rupture Count by the amount of K Corp Ampule; Deal +5% damage per K Corp Ampule
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o liczbę Ampułek K Corp.; Zadaje +5% obrażeń za każdą Ampułkę K Corp.

83. [AI · desc] [WhenUse] 다음 턴에 K사 앰플 1 얻음
   źródło: Skills.json :: dataList[id=1060504].levelList[level=1].desc
   EN: [WhenUse] Gain 1 K Corp Ampule next turn
   PL: [WhenUse] Zyskuje w następnej turze 1 Ampułkę K Corp.

84. [AI · desc] [WhenUse] 다음 턴에 K사 앰플 1 얻음\n[WhenUse] 다음 턴에 이 스킬 슬롯의 도발치 5 증가
   źródło: Skills.json :: dataList[id=1060504].levelList[level=4].desc
   EN: [WhenUse] Gain 1 K Corp Ampule next turn\n[WhenUse] Gain +5 Aggro to this Skill Slot next turn
   PL: [WhenUse] Zyskuje w następnej turze 1 Ampułkę K Corp.\n[WhenUse] Prowokacja tego slotu Umiejętności +5 w następnej turze

85. [AI · desc] [OnSucceedAttackHead] 진동 3 부여
   źródło: Skills.json :: dataList[id=1070101].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1100302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 [Vibration]
   PL: [OnSucceedAttackHead] Nakłada 3 Drżenia

86. [AI · desc] [OnSucceedAttack] 진동 3 부여
   źródło: Skills.json :: dataList[id=1070101].levelList[level=2].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] Nakłada 3 Drżenia

87. [AI · desc] [OnSucceedAttackHead] 진동 2 부여
   źródło: Skills.json :: dataList[id=1070102].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 [Vibration]
   PL: [OnSucceedAttackHead] Nakłada 2 Drżenia

88. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 1 증가
   źródło: Skills.json :: dataList[id=1070301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +1 Charge Count
   PL: [OnSucceedAttack] Zwiększa własny Licznik Ładunku o 1

89. [AI · desc] [WhenUse] 자신의 충전 횟수 1 증가
   źródło: Skills.json :: dataList[id=1070304].levelList[level=4].desc
   EN: [WhenUse] Gain +1 Charge Count
   PL: [WhenUse] Zwiększa własny Licznik Ładunku o 1

90. [AI · desc] [OnSucceedAttackTail] 파열 2 부여
   źródło: Skills.json :: dataList[id=1070502].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1070502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackTail] Inflict 2 Rupture
   PL: [OnSucceedAttackTail] Nakłada 2 Rozerwania

91. [AI · desc] [OnSucceedAttackTail] 파열 3 부여
   źródło: Skills.json :: dataList[id=1070502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1070502].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1070502].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1070502].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackTail] Inflict 3 Rupture
   PL: [OnSucceedAttackTail] Nakłada 3 Rozerwania

92. [AI · desc] [OnSucceedAttack] 파열 5 부여
   źródło: Skills.json :: dataList[id=1070503].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1070504].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1070504].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=1120302].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1120302].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1120302].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Rupture
   PL: [OnSucceedAttack] Nakłada 5 Rozerwania

93. [AI · desc] 대상의 <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>이 6  이상일 때 코인 위력 +1
   źródło: Skills.json :: dataList[id=1070601].levelList[level=4].desc
   EN: If target has 6+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u>, Coin Power +1
   PL: Jeżeli cel ma 6+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwania</link></u></color>, Moc Monet +1

94. [AI · desc] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills.json :: dataList[id=1070602].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1070602].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1070602].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1110402].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1120502].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 2

95. [AI · desc] [WinDuel] 파열 횟수 1 증가
   źródło: Skills.json :: dataList[id=1070602].levelList[level=2].desc ; dataList[id=1070602].levelList[level=4].desc
   EN: [WinDuel] Inflict +1 Rupture Count
   PL: [WinDuel] Zwiększa Licznik Rozerwania o 1

96. [AI · desc] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills.json :: dataList[id=1070603].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1070603].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 3

97. [AI · desc] [EnemyKill] 현재 파열 횟수가 가장 낮은 적 1명의 파열 횟수 2 증가
   źródło: Skills.json :: dataList[id=1070603].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1070603].levelList[level=4].coinlist[#3].coindescs[#1].desc
   EN: [EnemyKill] Inflict +2 Rupture Count against the enemy that has the least Rupture Count
   PL: [EnemyKill] Zwiększa Licznik Rozerwania o 2 u 1 wroga z najniższym Licznikiem Rozerwania

98. [AI · desc] 대상의 <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>이 6 이상일 때 코인 위력 +1
   źródło: Skills.json :: dataList[id=1070603].levelList[level=4].desc
   EN: If target has 6+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u>, Coin Power +1
   PL: Jeżeli cel ma 6+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwania</link></u></color>, Moc Monet +1

99. [AI · desc] [OnSucceedAttackHead] 진동 횟수 1 증가
   źródło: Skills.json :: dataList[id=1080101].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1080501].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1090501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttackHead] Nakłada +1 Licznika Drżenia

100. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 2 증가
   źródło: Skills.json :: dataList[id=1080201].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1080201].levelList[level=4].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Gain +2 Charge Count
   PL: [OnSucceedAttack] Zyskuje +2 Licznika Ładunku

101. [AI · desc] [WhenUse] 자신의 충전 횟수 2 증가
   źródło: Skills.json :: dataList[id=1080201].levelList[level=4].desc ; dataList[id=1090501].levelList[level=4].desc ; dataList[id=1120501].levelList[level=2].desc ; dataList[id=1120501].levelList[level=4].desc
   EN: [WhenUse] Gain +2 Charge Count
   PL: [WhenUse] Zyskuje +2 Licznika Ładunku

102. [AI · desc] [WhenUse] 자신의 충전 횟수 5 증가
   źródło: Skills.json :: dataList[id=1080202].levelList[level=2].desc
   EN: [WhenUse] Gain +5 Charge Count
   PL: [WhenUse] Zyskuje +5 Licznika Ładunku

103. [AI · desc] [WhenUse] 자신의 충전 횟수 7 증가
   źródło: Skills.json :: dataList[id=1080202].levelList[level=4].desc
   EN: [WhenUse] Gain +7 Charge Count
   PL: [WhenUse] Zwiększa własny Licznik Ładunku o 7

104. [AI · desc] [StartBattle] 충전 횟수 전부 소모.\n전투 시작 시 충전 횟수가 10 미만이면 무작위 대상 일방 공격
   źródło: Skills.json :: dataList[id=1080203].levelList[level=3].desc
   EN: [StartBattle] Spend all Charge Count\nIf at less than 10 Charge Count at Combat Start, target a random unit for an unopposed attack
   PL: [StartBattle] Zużywa cały Licznik Ładunku.\nJeżeli na początku walki ma mniej niż 10 Licznika Ładunku, atakuje nieoparciego losowego celu

105. [AI · desc] [StartBattle] 충전 횟수 8 소모.\n전투 시작 시 충전 횟수가 8 미만이면 무작위 대상 일방 공격
   źródło: Skills.json :: dataList[id=1080203].levelList[level=4].desc
   EN: [StartBattle] Spend 8 Charge Count\nIf at less than 8 Charge Count at Combat Start, target a random unit for an unopposed attack
   PL: [StartBattle] Zużywa 8 Licznika Ładunku.\nJeżeli na początku walki ma mniej niż 8 Licznika Ładunku, atakuje nieoparciego losowego celu

106. [AI · desc] [OnSucceedEvade] 자신의 충전 횟수 1 증가
   źródło: Skills.json :: dataList[id=1080204].levelList[level=4].desc
   EN: [OnSucceedEvade] Gain +1 Charge Count
   PL: [OnSucceedEvade] Zwiększa własny Licznik Ładunku o 1

107. [AI · desc] 탄환 1 소모. [OnSucceedAttack] 진동 4 부여
   źródło: Skills.json :: dataList[id=1080402].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1080402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: Spend 1 Ammo\n[OnSucceedAttack] Inflict 4 [Vibration]
   PL: Zużywa 1 amunicji.\n[OnSucceedAttack] Nakłada 4 Drżenia

108. [AI · desc] 탄환 1 소모. [OnSucceedAttack] 진동 8 부여. 진동 횟수 2 증가
   źródło: Skills.json :: dataList[id=1080402].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1080402].levelList[level=2].coinlist[#2].coindescs[#0].desc
   EN: Spend 1 Ammo\n[OnSucceedAttack] Inflict 8 [Vibration]; Inflict +2 [Vibration] Count
   PL: Zużywa 1 amunicji.\n[OnSucceedAttack] Nakłada 8 Drżenia i zwiększa Licznik Drżenia o 2

109. [AI · desc] 탄환 1 소모. [OnSucceedAttack] 파열 4 부여. 파열 횟수 2 증가
   źródło: Skills.json :: dataList[id=1080403].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1080403].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1080403].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1080403].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: Spend 1 Ammo\n[OnSucceedAttack] Inflict 4 Rupture; Inflict +2 Rupture Count
   PL: Zużywa 1 amunicji.\n[OnSucceedAttack] Nakłada 4 Rozerwania i zwiększa Licznik Rozerwania o 2

110. [AI · desc] 대상의 진동 횟수가 5 이상이면, 코인 위력 +1
   źródło: Skills.json :: dataList[id=1080403].levelList[level=4].desc ; dataList[id=1120503].levelList[level=4].desc
   EN: If target has 5+ [Vibration] Count, Coin Power +1
   PL: Jeżeli cel ma 5+ Licznika Drżenia, Moc Monet +1

111. [AI · desc] [WhenUse] 다음 턴에 이 스킬 슬롯의 도발치 4 증가\n[DefeatDuel] 진동 2, 파열 2 부여
   źródło: Skills.json :: dataList[id=1080501].levelList[level=4].desc
   EN: [WhenUse] Gain +4 Aggro to this Skill Slot next turn\n[DefeatDuel] Inflict 2 [Vibration] and 2 Rupture
   PL: [WhenUse] Zwiększa Prowokację tego slotu Umiejętności o 4 w następnej turze\n[DefeatDuel] Nakłada 2 Drżenia i 2 Rozerwania

112. [AI · desc] [WhenUse] 다음 턴에 이 스킬 슬롯의 도발치 4 증가\n[DefeatDuel] 진동 3, 파열 3 부여
   źródło: Skills.json :: dataList[id=1080502].levelList[level=4].desc
   EN: [WhenUse] Gain +4 Aggro to this Skill Slot next turn\n[DefeatDuel] Inflict 3 [Vibration] and 3 Rupture
   PL: [WhenUse] Zwiększa Prowokację tego slotu Umiejętności o 4 w następnej turze\n[DefeatDuel] Nakłada 3 Drżenia i 3 Rozerwania

113. [AI · desc] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 진동 횟수 4 감소. 파열 5 부여
   źródło: Skills.json :: dataList[id=1080503].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1080503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nAfter triggering [VibrationExplosion], reduce [Vibration] Count by 4. Inflict 5 Rupture
   PL: [OnSucceedAttack] Wywołuje [VibrationExplosion]\nPo wywołaniu [VibrationExplosion] zmniejsza Licznik Drżenia o 4. Nakłada 5 Rozerwania

114. [AI · desc] [WhenUse] 다음 턴에 이 스킬 슬롯의 도발치 4 증가\n[DefeatDuel] 진동 5, 파열 5 부여
   źródło: Skills.json :: dataList[id=1080503].levelList[level=4].desc
   EN: [WhenUse] Gain +4 Aggro to this Skill Slot next turn\n[DefeatDuel] Inflict 5 [Vibration] and 5 Rupture
   PL: [WhenUse] Zwiększa Prowokację tego slotu Umiejętności o 4 w następnej turze\n[DefeatDuel] Nakłada 5 Drżenia i 5 Rozerwania

115. [AI · desc] 대상의 화상 3당, 코인 위력 +1 (최대 2)
   źródło: Skills.json :: dataList[id=1080601].levelList[level=4].desc
   EN: Coin Power +1 for every 3 Burn on target (Max 2)
   PL: Moc Monet +1 za każde 3 Oparzenia celu (maks. 2)

116. [AI · desc] [OnSucceedAttack] 대상의 [Combustion]이 6 이상이면, 화상 횟수 2 부여
   źródło: Skills.json :: dataList[id=1080602].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1080602].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1080602].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 6+ [Combustion], inflict 2 Burn Count
   PL: [OnSucceedAttack] Jeżeli cel ma 6+ [Combustion], nakłada 2 Licznika Oparzenia

117. [AI · desc] 대상의 화상 6 당, 코인 위력 +1 (최대 2)
   źródło: Skills.json :: dataList[id=1080602].levelList[level=4].desc
   EN: Coin Power +1 for every 6 Burn on target (Max 2)
   PL: Moc Monet +1 za każde 6 Oparzenia celu (maks. 2)

118. [AI · desc] [OnSucceedAttack] 화상 횟수 2 증가
   źródło: Skills.json :: dataList[id=1080603].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1080603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Burn Count
   PL: [OnSucceedAttack] Nakłada +2 Licznika Oparzenia

119. [AI · desc] 대상의 화상과 화상 횟수가 6 이상이면, 피해량 +30%
   źródło: Skills.json :: dataList[id=1080603].levelList[level=1].desc
   EN: If target has 6+ Burn and Burn Count, deal +30% damage
   PL: Przy 6+ (suma Oparzenia i Licznika Oparzenia celu) zadaje +30% obrażeń

120. [AI · desc] 대상의 화상과 화상 횟수가 6 이상이면, 피해량 +50%
   źródło: Skills.json :: dataList[id=1080603].levelList[level=4].desc
   EN: If target has 6+ Burn and Burn Count, deal +50% damage
   PL: Przy 6+ (suma Oparzenia i Licznika Oparzenia celu) zadaje +50% obrażeń

121. [AI · desc] [OnSucceedAttack] 화상 횟수 1 증가
   źródło: Skills.json :: dataList[id=1080604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +1 Burn Count
   PL: [OnSucceedAttack] Nakłada +1 Licznika Oparzenia

122. [AI · desc] 자신에게 광신이 있으면 피해량 +15%\n파티의 생존한 N사 광신도 수당 피해량 +5%
   źródło: Skills.json :: dataList[id=1090403].levelList[level=4].desc
   EN: If this unit is Fanatic, deal +15% damage\nDeal +5% damage for each 'N Corp. Fanatic' present in the party
   PL: Przy posiadaniu Fanatyzmu zadaje +15% obrażeń\nZadaje +5% obrażeń za każdego przeżywającego Fanatyka N Corp. w drużynie

123. [AI · desc] [OnSucceedAttack] 진동 2 부여\n자신의 충전 횟수가 3 이상이면, 앞면이 나올 때마다 이 코인 재사용 (최대 2회)\n이 코인이 2회 재사용된 경우, 진동 부여 후 진동 폭발\n진동 폭발 시 진동 횟수 1 감소
   źródło: Skills.json :: dataList[id=1090502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 [Vibration]\nAt 3+ Charge Count, reuse this Coin if it lands Heads (Up to 2 times)\nIf the Coin is reused twice, inflict [Vibration], then trigger [VibrationExplosion]\nAfter [VibrationExplosion], reduce [Vibration] Count by 1
   PL: [OnSucceedAttack] Nakłada 2 [Vibration]\nPrzy 3+ Licznika Ładunku, przy każdym awersie ponownie używa tę monetę (maks. 2 razy)\nJeżeli moneta została użyta ponownie 2 razy, nakłada [Vibration], po czym wywołuje [VibrationExplosion]\nPo [VibrationExplosion] zmniejsza Licznik Drżenia o 1

124. [AI · summary] [OnSucceedAttack] 진동 폭발.\n조건 만족 시 코인 재사용. 재사용 시 부여 진동 +2.\n2회 재사용 시 진동 폭발 후 진동 횟수 감소
   źródło: Skills.json :: dataList[id=1090502].levelList[level=1].coinlist[#1].coindescs[#0].summary ; dataList[id=1090502].levelList[level=2].coinlist[#1].coindescs[#0].summary
   EN: [OnSucceedAttack] Trigger [VibrationExplosion].\nReuse Coin if conditions are met; Inflict +2 [Vibration] if reused.\nIf the Coin is reused twice, trigger [VibrationExplosion], then reduce [Vibration] Count
   PL: [OnSucceedAttack] Wywołuje [VibrationExplosion].\nPrzy spełnieniu warunków ponownie używa monetę; przy ponownym użyciu nakłada +2 [Vibration].\nPrzy 2-krotnym ponownym użyciu wywołuje [VibrationExplosion], po czym zmniejsza Licznik Drżenia

125. [AI · desc] [OnSucceedAttack] 진동 2 부여\n자신의 충전 횟수가 3 이상이면, 앞면이 나올 때마다 이 코인 재사용 (최대 2회)\n재사용 시마다 부여하는 진동 + 2\n이 코인이 2회 재사용된 경우, 진동 부여 후 진동 폭발\n진동 폭발 시 진동 횟수 1 감소
   źródło: Skills.json :: dataList[id=1090502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1090502].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 [Vibration]\nAt 3+ Charge Count, reuse this Coin if it lands Heads (Up to 2 times)\nInflict 2 more [Vibration] each time the Coin is reused\nIf the Coin is reused twice, inflict [Vibration], then trigger [VibrationExplosion]\nAfter [VibrationExplosion], reduce [Vibration] Count by 1
   PL: [OnSucceedAttack] Nakłada 2 [Vibration]\nPrzy 3+ Licznika Ładunku, przy każdym awersie ponownie używa tę monetę (maks. 2 razy)\nZa każdy ponowny użytek nakłada o 2 więcej [Vibration]\nJeżeli moneta została użyta ponownie 2 razy, nakłada [Vibration], po czym wywołuje [VibrationExplosion]\nPo [VibrationExplosion] zmniejsza Licznik Drżenia o 1

126. [AI · summary] [OnSucceedAttack] 진동 폭발.\n조건 만족 시 코인 재사용. 재사용 시 부여 진동 +2.\n2회 재사용 시 진동 폭발 후 진동 횟수 감소
   źródło: Skills.json :: dataList[id=1090502].levelList[level=4].coinlist[#1].coindescs[#0].summary
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nReuse Coin if conditions are met; Inflict +2 [Vibration] if reused.\nIf the Coin is reused twice, trigger [VibrationExplosion], then reduce [Vibration] Count
   PL: [OnSucceedAttack] Wywołuje [VibrationExplosion]\nPrzy spełnieniu warunków ponownie używa monetę; przy ponownym użyciu nakłada +2 [Vibration].\nPrzy 2-krotnym ponownym użyciu wywołuje [VibrationExplosion], po czym zmniejsza Licznik Drżenia

127. [AI · desc] [OnSucceedAttack] 진동 폭발.\n진동 폭발 시 진동 횟수 1 감소
   źródło: Skills.json :: dataList[id=1090503].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1090503].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion].\nAfter [VibrationExplosion], reduce [Vibration] Count by 1
   PL: [OnSucceedAttack] Wywołuje [VibrationExplosion].\nPo [VibrationExplosion] zmniejsza Licznik Drżenia o 1

128. [AI · desc] [WhenUse] 자신의 충전 횟수 6 증가
   źródło: Skills.json :: dataList[id=1090503].levelList[level=3].desc
   EN: [WhenUse] Gain +6 Charge Count
   PL: [WhenUse] Zwiększa własny Licznik Ładunku o 6

129. [AI · desc] [OnSucceedAttackTail] 화상 2 부여
   źródło: Skills.json :: dataList[id=1100501].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1100502].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1100502].levelList[level=2].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackTail] Inflict 2 Burn
   PL: [OnSucceedAttackTail] Nakłada 2 Oparzenia

130. [AI · desc] [OnSucceedAttack] 화상 3 부여
   źródło: Skills.json :: dataList[id=1100501].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=1120202].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1120202].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1120202].levelList[level=4].coinlist[#2].coindescs[#0].desc ; dataList[id=1120203].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1120203].levelList[level=4].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Burn
   PL: [OnSucceedAttack] Nakłada 3 Oparzenia

131. [AI · desc] [OnSucceedAttackTail] 화상 1 부여
   źródło: Skills.json :: dataList[id=1100502].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1100502].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackTail] Inflict 1 Burn
   PL: [OnSucceedAttackTail] Nakłada 1 Oparzenia

132. [AI · desc] [OnSucceedAttackTail] 화상 횟수 1 증가
   źródło: Skills.json :: dataList[id=1100502].levelList[level=2].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttackTail] Inflict +1 Burn Count
   PL: [OnSucceedAttackTail] Zwiększa Licznik Oparzenia o 1

133. [AI · desc] [OnSucceedAttack] 대상에게 출혈 이 5 이상 있으면, 화상 5 부여
   źródło: Skills.json :: dataList[id=1100503].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 5+ Bleed, inflict 5 Burn
   PL: [OnSucceedAttack] Jeżeli cel ma 5+ Krwawienia, nakłada 5 Oparzenia

134. [AI · desc] [OnSucceedAttack] 대상에게 출혈 이 5 이상 있으면, 화상 7 부여
   źródło: Skills.json :: dataList[id=1100503].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 5+ Bleed, inflict 7 Burn
   PL: [OnSucceedAttack] Jeżeli cel ma 5+ Krwawienia, nakłada 7 Oparzenia

135. [AI · desc] [OnSucceedAttack] 대상에게 [Talisman]이 있으면 파열 횟수 1 증가
   źródło: Skills.json :: dataList[id=1100603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has [Talisman], inflict +1 [Burst] Count
   PL: [OnSucceedAttack] Jeżeli cel ma [Talisman], zwiększa Licznik Rozerwania o 1

136. [AI · desc] [OnSucceedAttack] 대상에게 [Talisman]이 있으면 파열 횟수 3 증가
   źródło: Skills.json :: dataList[id=1100603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has [Talisman], inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Jeżeli cel ma [Talisman], zwiększa Licznik Rozerwania o 3

137. [AI · desc] [OnSucceedAttack] 파열 횟수 1 증가
   źródło: Skills.json :: dataList[id=1110103].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1110402].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1110402].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1110402].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1120102].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1120102].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1120502].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=1120502].levelList[level=2].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict +1 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 1

138. [AI · desc] [OnSucceedAttackHead] 파열 횟수 1 증가
   źródło: Skills.json :: dataList[id=1110402].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1110402].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1120102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict +1 Rupture Count
   PL: [OnSucceedAttackHead] Zwiększa Licznik Rozerwania o 1

139. [AI · desc] [OnSucceedAttackHead] 파열 4 부여
   źródło: Skills.json :: dataList[id=1120101].levelList[level=2].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 4 Rupture
   PL: [OnSucceedAttackHead] Nakłada 4 Rozerwania

140. [AI · desc] [OnSucceedAttack] 대상의 진동 횟수가 5 이상이면, 파열 3 부여
   źródło: Skills.json :: dataList[id=1120501].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=1120503].levelList[level=4].coinlist[#1].coindescs[#2].desc ; dataList[id=1120503].levelList[level=4].coinlist[#2].coindescs[#2].desc
   EN: [OnSucceedAttack] If target has 5+ [Vibration] Count, inflict 3 Rupture
   PL: [OnSucceedAttack] Jeżeli cel ma 5+ Licznika [Vibration], nakłada 3 Rozerwania

141. [AI · desc] [WhenUse] 자신의 충전 횟수 3 증가
   źródło: Skills.json :: dataList[id=1120502].levelList[level=2].desc ; dataList[id=1120502].levelList[level=4].desc
   EN: [WhenUse] Gain +3 Charge Count
   PL: [WhenUse] Zwiększa własny Licznik Ładunku o 3

142. [AI · desc] [OnSucceedAttack] 진동 폭발. 진동 폭발 시 진동 횟수가 2 감소하고,\n충전 횟수를 최대 4 소모하여 소모한 충전 횟수만큼 파열 횟수 증가
   źródło: Skills.json :: dataList[id=1120503].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1120503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 2 and consume up to 4 Charge Count on self to inflict Rupture Count equal to Charge Count consumed
   PL: [OnSucceedAttack] Wywołuje Wybuch Drżenia. Po Wybuchu Drżenia zmniejsza Licznik Drżenia o 2 i\nzużywa do 4 Licznika [Charge], zwiększając Licznik Rozerwania o zużyte Liczniki [Charge]

143. [AI · desc] [UnBrokenCoinOnSucceedAttack] 이 코인 최종 피해량의 20%만큼 관통 피해
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148305].levelList[level=1].coinlist[#3].coindescs[#3].desc
   EN: [UnBrokenCoinOnSucceedAttack] Deal (20% of this Coin's final damage) Pierce damage
   PL: [UnBrokenCoinOnSucceedAttack] zadaje obrażenia Przebicia równe 20% końcowych obrażeń tej Monety

144. [AI · desc] [WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] 대상에게 [Laceration]이 없다면, 피해량 -80%, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨</u></b></mark></color>\n[WinDuel] 대상의 긍정적인 효과 무작위 1개 제거 (충전, 호흡 제외), 자신이 [Nutrition] 1 얻음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148401].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] If target does not have [Laceration], deal -80% damage and convert all Coins on this Skill to [SuperCoin]s</u></b></mark></color>\n[WinDuel] Remove 1 random positive effect on target (excluding Charge and Poise); then, gain 1 [Nutrition]
   PL: [WhenUse] Moc Końcowa +1 za każde 4 [Laceration] celu (maks. 2)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] jeżeli cel nie ma [Laceration], zadaje -80% obrażeń, a wszystkie Monety tej Umiejętności zamieniają się w [SuperCoin]y</u></b></mark></color>\n[WinDuel] usuwa 1 losowy pozytywny efekt celu (poza Ładunkiem i Równowagą), po czym zyskuje 1 [Nutrition]

145. [AI · desc] [OnSucceedAttack] 대상의 긍정적인 효과 무작위 1개 제거 (충전, 호흡 제외), 자신이 [Nutrition] 1 얻음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148402].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=148403].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Remove 1 random positive effect on target (excluding Charge and Poise) to gain 1 [Nutrition]
   PL: [OnSucceedAttack] usuwa 1 losowy pozytywny efekt celu (poza Ładunkiem i Równowagą), aby zyskać 1 [Nutrition]

146. [AI · desc] 체력이 가장 낮은 대상을 우선으로 지정\n대상의 잃은 체력 1%당, 피해량 +5% (최대 250%)\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +2 (최대 4)\n[WhenUse] 대상의 현재 체력이 50% 미만이면, 기본 위력 +3\n[WinDuel] 대상의 긍정적인 효과 무작위 1개 제거 (충전, 호흡 제외), 자신이 [Nutrition] 2 얻음\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148404].levelList[level=1].desc
   EN: Prioritize targets that have the lowest current HP\nDeal +5% damage for every 1% missing HP on target (max 250%)\n[WhenUse] Final Power +2 for every 4 [Laceration] on target (max 4)\n[WhenUse] If target has lower than 50% HP, Base Power +3\n[WinDuel] Remove 1 random positive effect on target (excluding Charge and Poise) to gain 2 [Nutrition]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cel z najniższym aktualnym HP\nzadaje +5% obrażeń za każde 1% utraconego HP celu (maks. 250%)\n[WhenUse] Moc Końcowa +2 za każde 4 [Laceration] celu (maks. 4)\n[WhenUse] jeżeli aktualne HP celu jest niższe niż 50%, Moc Bazowa +3\n[WinDuel] usuwa 1 losowy pozytywny efekt celu (poza Ładunkiem i Równowagą), aby zyskać 2 [Nutrition]\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

147. [AI · desc] 체력이 가장 낮은 대상을 메인 타겟으로 우선 지정\n대상의 잃은 체력 3%당, 피해량 +5% (최대 50%)\n[WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +2 (최대 4)\n[WhenUse] 메인 타겟의 현재 체력이 50% 미만이면, 기본 위력 +2\n[WinDuel] 메인 타겟의 긍정적인 효과 무작위 1개 제거 (충전, 호흡 제외), 자신이 [Nutrition] 2 얻음\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148405].levelList[level=1].desc
   EN: Prioritize targets that have the lowest current HP as the main target\nDeal +5% damage for every 3% missing HP on target (max 50%)\n[WhenUse] Final Power +2 for every 4 [Laceration] on the main target (max 4)\n[WhenUse] If the main target has lower than 50% HP, Base Power +2\n[WinDuel] Remove 1 random positive effect on the main target (excluding Charge and Poise) to gain 2 [Nutrition]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cel z najniższym aktualnym HP jako główny cel\nzadaje +5% obrażeń za każde 3% utraconego HP celu (maks. 50%)\n[WhenUse] Moc Końcowa +2 za każde 4 [Laceration] głównego celu (maks. 4)\n[WhenUse] jeżeli aktualne HP głównego celu jest niższe niż 50%, Moc Bazowa +2\n[WinDuel] usuwa 1 losowy pozytywny efekt głównego celu (poza Ładunkiem i Równowagą), aby zyskać 2 [Nutrition]\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

148. [AI · desc] - 이 코인 최종 피해량의 20%만큼 색욕 피해
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#3].coindescs[#6].desc
   EN: - Take (20% of this Coin's final damage) Lust damage
   PL: - otrzymuje obrażenia Żądzy równe (20% końcowych obrażeń tej Monety)

149. [AI · desc] [OnSucceedAttack] 대상에게 [Combustion]이 있다면, 화상 4 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810002].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=810002].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] If target has [Combustion], inflict 4 Burn
   PL: [OnSucceedAttack] jeżeli cel ma [Combustion], nakłada 4 Oparzenia

150. [AI · desc] [OnSucceedAttack] 화상 5 부여, 화상 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810003].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=810003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 5 Burn and +2 Burn Count
   PL: [OnSucceedAttack] nakłada 5 Oparzenia i 2 Licznika Oparzenia

151. [AI · desc] 다음 턴에 모든 촛불을 끔.\n[AaCePcBa]이 있는 대상에게 적중 시 최대 체력의 5%만큼 추가 감소.\n[DefeatDuel] 화상 10 부여. 대상에게 다음 턴에 표식 부여.\n[EndBattle] 모든 촛불 체력 최대치까지 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810003].levelList[level=1].desc
   EN: Snuffs out all Candles next turn.\nUpon hitting targets with [AaCePcBa], target loses additional 5% of its max HP.\n[DefeatDuel] Inflict 10 Burn. Inflict target with Marked next turn.\n[EndBattle] All Candles heal to max HP.
   PL: gaśnie wszystkie Candle w następnej turze.\nprzy trafieniu celu z [AaCePcBa] odbiera mu dodatkowo 5% Maks. HP.\n[DefeatDuel] nakłada 10 Oparzenia. Nakłada na cel w następnej turze Oznaczenie.\n[EndBattle] przywraca wszystkie Candle do Maks. HP

152. [AI · desc] [OnSucceedAttack] 자신에게 화상 10 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810004].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=810004].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 10 Burn on self
   PL: [OnSucceedAttack] nakłada 10 Oparzenia na siebie

153. [AI · desc] [OnSucceedAttack] 대상에게 [Combustion]이 있다면, 화상 3 부여.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810006].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has [Combustion], inflict 3 Burn.
   PL: [OnSucceedAttack] jeżeli cel ma [Combustion], nakłada 3 Oparzenia.

154. [AI · desc] [OnSucceedAttack] 대상의 출혈만큼 화상 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810505].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Burn by Bleed on target
   PL: [OnSucceedAttack] nakłada celowi Oparzenie równe Krwawieniu celu

155. [AI · desc] [OnSucceedAttack] 화상 횟수 1 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810508].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=810508].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=810508].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +1 Burn Count
   PL: [OnSucceedAttack] nakłada 1 Licznika Oparzenia

156. [AI · desc] [OnSucceedAttack] 화상 6 부여, 화상 횟수 2 증가
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 6 Burn and +2 Burn Count
   PL: [OnSucceedAttack] nakłada 6 Oparzenia i 2 Licznika Oparzenia

157. [AI · desc] [OnSucceedAttack] 화상 1, 화상 횟수 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Burn and +1 Burn Count
   PL: [OnSucceedAttack] nakłada 1 Oparzenia i 1 Licznika Oparzenia

158. [AI · desc] [OnSucceedAttack] 화상 5 부여
   źródło: Skills_Abnormality-tkt.json :: dataList[id=827903].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 5 Burn
   PL: [OnSucceedAttack] nakłada 5 Oparzenia

159. [AI · desc] [OnSucceedAttack] 다음 턴에 화상 1 부여
   źródło: Skills_Abnormality.json :: dataList[id=800401].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Burn next turn
   PL: [OnSucceedAttack] nakłada 1 Oparzenia w następnej turze

160. [AI · desc] [OnSucceedAttackHead] 다음 턴에 화상 횟수 1 증가
   źródło: Skills_Abnormality.json :: dataList[id=800402].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=800403].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict +1 Burn Count next turn
   PL: [OnSucceedAttackHead] Zwiększa Licznik Oparzenia o 1 w następnej turze

161. [AI · desc] [OnSucceedAttackHead] 다음 턴에 화상 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=800702].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=806602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 Burn next turn
   PL: [OnSucceedAttackHead] nakłada 2 Oparzenia w następnej turze

162. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 횟수 6 증가
   źródło: Skills_Abnormality.json :: dataList[id=802504].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict +6 Rupture Count next turn
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 6 w następnej turze

163. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 1 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803202].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=803203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Rupture next turn
   PL: [OnSucceedAttack] nakłada 1 Rozerwania w następnej turze.

164. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 4 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 4 Rupture next turn
   PL: [OnSucceedAttackHead] nakłada 4 Rozerwania w następnej turze.

165. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 3 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803205].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 Rupture next turn
   PL: [OnSucceedAttackHead] nakłada 3 Rozerwania w następnej turze.

166. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 2 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803206].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture next turn
   PL: [OnSucceedAttack] nakłada 2 Rozerwania w następnej turze.

167. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 5 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803206].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 5 Rupture next turn
   PL: [OnSucceedAttackHead] nakłada 5 Rozerwania w następnej turze.

168. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 10 부여.
   źródło: Skills_Abnormality.json :: dataList[id=803207].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 10 Rupture next turn
   PL: [OnSucceedAttack] nakłada 10 Rozerwania w następnej turze.

169. [AI · desc] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803801].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=804304].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=804604].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=805804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Rupture
   PL: [OnSucceedAttack] Nakłada 3 Rozerwania

170. [AI · desc] [OnSucceedAttackHead] 진동 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=803901].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=803902].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=805803].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 3 Tremor
   PL: [OnSucceedAttackHead] Nakłada 3 Drżenia

171. [AI · desc] [OnSucceedAttackHead] 마비 1, 진동 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=803902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 Paralyze and 5 Tremor
   PL: [OnSucceedAttackHead] nakłada 1 Paraliżu i 5 Drżenia

172. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Abnormality.json :: dataList[id=803902].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=803904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wybuch Drżenia

173. [AI · desc] [OnSucceedAttack] 화상 3 부여
   źródło: Skills_Abnormality.json :: dataList[id=804101].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=804101].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Burn
   PL: [OnSucceedAttack] Nakłada 3 Oparzenia

174. [AI · desc] [OnSucceedAttack] 화상 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=804102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Burn Count
   PL: [OnSucceedAttack] Zwiększa Licznik Oparzenia o 3

175. [AI · desc] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804103].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=804103].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=804103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Burn
   PL: [OnSucceedAttack] Nakłada 2 Oparzenia

176. [AI · desc] [OnSucceedAttack] 침잠 2, 파열 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804301].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=804301].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=804301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Sinking and 2 Rupture
   PL: [OnSucceedAttack] nakłada 2 Zatonięcia i 2 Rozerwania

177. [AI · desc] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804302].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=804604].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 2

178. [AI · desc] [OnSucceedAttack] 파열 횟수 3 증가.
   źródło: Skills_Abnormality.json :: dataList[id=804304].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Rupture Count.
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 3.

179. [AI · desc] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804401].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=804401].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=804603].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=805802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] Nakłada 2 Rozerwania

180. [AI · desc] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=804403].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=804603].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=804902].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=804903].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=805801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 3

181. [AI · desc] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=804409].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=804902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Rupture
   PL: [OnSucceedAttack] Nakłada 5 Rozerwania

182. [AI · desc] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Abnormality.json :: dataList[id=804409].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict +5 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 5

183. [AI · desc] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Abnormality.json :: dataList[id=804604].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] Nakłada 2 Rozerwania

184. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 2 부여. 파열 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttack] nakłada 2 Rozerwania i +2 Licznika Rozerwania w następnej turze

185. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 5 부여
   źródło: Skills_Abnormality.json :: dataList[id=804702].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 5 Rupture next turn
   PL: [OnSucceedAttackHead] nakłada 5 Rozerwania w następnej turze

186. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 2 부여. 다음 턴에 파열 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804702].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttackHead] nakłada 2 Rozerwania i +2 Licznika Rozerwania w następnej turze

187. [AI · desc] [OnSucceedAttack] 진동 5 부여, 진동 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=804801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Tremor and +2 Tremor Count
   PL: [OnSucceedAttack] nakłada 5 Drżenia i zwiększa Licznik Drżenia o 2

188. [AI · desc] [OnSucceedAttack] 대상의 진동 횟수만큼 진동 폭발
   źródło: Skills_Abnormality.json :: dataList[id=804803].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst by target's Tremor Count
   PL: [OnSucceedAttack] uruchamia Wyładowanie Drżenia tyle razy, ile wynosi Licznik Drżenia celu

189. [AI · desc] 합 진행 시 고양 2 부여\n진동을 가진 대상 우선 공격
   źródło: Skills_Abnormality.json :: dataList[id=804803].levelList[level=1].desc
   EN: In a Clash, give 2 Morale Boost\nPrioritizes enemies with Tremor
   PL: podczas Starcia nakłada 2 Uniesienia\npriorytet: wrogowie z Drżeniem

190. [AI · desc] [OnSucceedAttack] 파열 10 부여
   źródło: Skills_Abnormality.json :: dataList[id=804901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 10 Rupture
   PL: [OnSucceedAttack] nakłada 10 Rozerwania

191. [AI · desc] [DefeatDuel] 파열 10을 얻음
   źródło: Skills_Abnormality.json :: dataList[id=804908].levelList[level=1].desc
   EN: [DefeatDuel] Gain 10 Rupture
   PL: [DefeatDuel] zyskuje 10 Rozerwania

192. [AI · desc] [OnSucceedAttack] 취약 2, 파열 5, 출혈 5 부여. 피해량의 10%만큼 체력 회복
   źródło: Skills_Abnormality.json :: dataList[id=804910].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Fragile, 5 Rupture, and 5 Bleed; Heal by 10% of damage dealt
   PL: [OnSucceedAttack] nakłada 2 Wrażliwości, 5 Rozerwania i 5 Krwawienia; przywraca HP równe 10% zadanych obrażeń

193. [AI · desc] [EndSkill] 모든 적의 파열 횟수 2, 침잠 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=805201].levelList[level=1].desc
   EN: [EndSkill] Inflict +2 Rupture Count and +2 Sinking Count to all enemies
   PL: [EndSkill] nakłada +2 Licznika Rozerwania i +2 Licznika Zatonięcia wszystkim wrogom

194. [AI · desc] [OnSucceedAttackHead] 진동 횟수 2 증가
   źródło: Skills_Abnormality.json :: dataList[id=805801].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=805802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict +2 Tremor Count
   PL: [OnSucceedAttackHead] Nakłada +2 Licznika Drżenia

195. [AI · desc] [OnSucceedAttack] 진동 횟수 3 증가
   źródło: Skills_Abnormality.json :: dataList[id=805803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Tremor Count
   PL: [OnSucceedAttack] Zwiększa Licznik Drżenia o 3

196. [AI · desc] [WinDuel] 대상에게 파열이 있다면, 파열 횟수 +2
   źródło: Skills_Abnormality.json :: dataList[id=805804].levelList[level=1].desc
   EN: [WinDuel] If target has Rupture, inflict +2 Rupture Count
   PL: [WinDuel] jeżeli cel ma Rozerwanie, zwiększa Licznik Rozerwania o 2

197. [AI · desc] [OnSucceedAttack] 대상이 가지고 있는 파열만큼 진동 부여
   źródło: Skills_Abnormality.json :: dataList[id=805805].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Tremor by target's Rupture
   PL: [OnSucceedAttack] nakłada tyle Drżenia, ile Rozerwania posiada cel

198. [AI · desc] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality91-4.json :: dataList[id=806301].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=806301].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=806301].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] Nakłada 2 Rozerwania

199. [AI · desc] [OnSucceedAttack] 파열 횟수 4 증가
   źródło: Skills_Abnormality91-4.json :: dataList[id=806302].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +4 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 4

200. [AI · desc] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Abnormality91-4.json :: dataList[id=806303].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=806303].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=806304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict +5 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 5

201. [AI · desc] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Abnormality91-4.json :: dataList[id=806304].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=806305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Rupture
   PL: [OnSucceedAttack] Nakłada 5 Rozerwania

202. [AI · desc] [CantIdentify]\n대상의 파열 횟수 5마다 피해량 +20%
   źródło: Skills_Abnormality91-4.json :: dataList[id=806304].levelList[level=1].desc
   EN: [CantIdentify] \nDeal +20% damage per 5 Rupture Count on target
   PL: [CantIdentify] \nzadaje +20% obrażeń za każde 5 Licznika Rozerwania celu

203. [AI · desc] [CantIdentify]\n대상의 파열 횟수 5마다 피해량 +20%\n[EndSkill] 턴 종료 시 자신 제외 5마리 이하인 경우, 게 3마리를 불러옴 (최대 5마리)
   źródło: Skills_Abnormality91-4.json :: dataList[id=806305].levelList[level=1].desc
   EN: [CantIdentify] Damage +20% per 5 Rupture Count on Target\n[EndSkill] Summon 3 Crabs if there are less than 5 other Crabs on field at the end of the turn (Max 5)
   PL: [CantIdentify] zadaje +20% obrażeń za każde 5 Licznika Rozerwania celu\n[EndSkill] przywołuje 3 Kraby, jeżeli na koniec tury jest na polu mniej niż 5 innych Krabów (maks. 5)

204. [AI · desc] [StartBattle] 보호막 체력이 있는 상태에서 피격시 피해 7 반사.\n파열 1 부여
   źródło: Skills_Abnormality91-4.json :: dataList[id=806306].levelList[level=1].desc ; dataList[id=806307].levelList[level=1].desc
   EN: [StartBattle] When attacked while this unit has Shield HP, deal 7 damage back to the attacker, and inflict 1 Rupture
   PL: [StartBattle] przy trafieniu, gdy jednostka ma Tarczę, odbija 7 obrażeń na atakującego\nnakłada 1 Rozerwania

205. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 1 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808502].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=808503].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Rupture next turn
   PL: [OnSucceedAttack] nakłada 1 Rozerwania w następnej turze.

206. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 4 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 4 Rupture next turn
   PL: [OnSucceedAttackHead] nakłada 4 Rozerwania w następnej turze.

207. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 3 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 Rupture next turn
   PL: [OnSucceedAttackHead] nakłada 3 Rozerwania w następnej turze.

208. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 2 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808506].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture next turn
   PL: [OnSucceedAttack] nakłada 2 Rozerwania w następnej turze.

209. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 5 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808506].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 5 Rupture next turn
   PL: [OnSucceedAttackHead] nakłada 5 Rozerwania w następnej turze.

210. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 10 부여.
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808507].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 10 Rupture next turn
   PL: [OnSucceedAttack] nakłada 10 Rozerwania w następnej turze.

211. [AI · desc] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Rupture Count
   PL: [OnSucceedAttack] nakłada +3 Licznika Rozerwania

212. [AI · desc] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] nakłada 2 Rozerwania

213. [AI · desc] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] nakłada +2 Licznika Rozerwania

214. [AI · desc] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808704].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Rupture
   PL: [OnSucceedAttack] nakłada 3 Rozerwania

215. [AI · desc] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808704].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] nakłada 2 Rozerwania

216. [AI · desc] [EndSkill] 모든 적의 파열 횟수 2, 침잠 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808801].levelList[level=1].desc
   EN: [EndSkill] Inflict +2 Rupture Count and +2 Sinking Count to all enemies
   PL: [EndSkill] nakłada +2 Licznika Rozerwania i +2 Licznika Zatonięcia wszystkim wrogom

217. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 2 부여. 파열 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttack] nakłada 2 Rozerwania i +2 Licznika Rozerwania w następnej turze

218. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 5 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808902].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 5 Rupture next turn
   PL: [OnSucceedAttackHead] nakłada 5 Rozerwania w następnej turze

219. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 2 부여. 다음 턴에 파열 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808902].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttackHead] nakłada 2 Rozerwania i +2 Licznika Rozerwania w następnej turze

220. [AI · desc] [OnSucceedAttack] 진동 5 부여, 진동 횟수 2 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Tremor and +2 Tremor Count
   PL: [OnSucceedAttack] nakłada 5 Drżenia i zwiększa Licznik Drżenia o 2

221. [AI · desc] [OnSucceedAttack] 대상의 진동 횟수만큼 진동 폭발
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst by target's Tremor Count
   PL: [OnSucceedAttack] uruchamia Wyładowanie Drżenia tyle razy, ile wynosi Licznik Drżenia celu

222. [AI · desc] 합 진행 시 고양 2 부여\n진동을 가진 대상 우선 공격
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809003].levelList[level=1].desc
   EN: In a clash, give 2 Morale Boost\nPrioritizes enemies with Tremor
   PL: podczas Starcia nakłada 2 Uniesienia\npriorytet: wrogowie z Drżeniem

223. [AI · desc] [OnSucceedAttack] 화상 3 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=809601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Burn
   PL: [OnSucceedAttack] nakłada 3 Oparzenia

224. [AI · desc] [OnSucceedAttack] 화상 횟수 3 증가
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Burn Count
   PL: [OnSucceedAttack] nakłada +3 Licznika Oparzenia

225. [AI · desc] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809603].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=809603].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=809603].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Burn
   PL: [OnSucceedAttack] nakłada 2 Oparzenia

226. [AI · desc] [WhenUse] 충전 횟수 4 증가
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851901].levelList[level=1].desc
   EN: [WhenUse] Gain +4 Charge Count
   PL: [WhenUse] zyskuje +4 Liczniki Ładunku

227. [AI · desc] [WhenUse] 충전 횟수 전부 소모
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851904].levelList[level=1].desc
   EN: [WhenUse] Spend all Charge Count
   PL: [WhenUse] zużywa wszystkie Liczniki Ładunku

228. [AI · desc] [OnSucceedAttack] 화상 10 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851905].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 10 Burn
   PL: [OnSucceedAttack] nakłada 10 Oparzenia

229. [AI · desc] [OnSucceedAttack] 충전 횟수 2소모하여, 화상 5 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851906].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=851906].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Spend 2 Charge to inflict 5 Burn
   PL: [OnSucceedAttack] zużywa 2 Ładunku, by nałożyć 5 Oparzenia

230. [AI · desc] [CantDuel]\n[CantChangeTarget]\n체력이 가장 많은 대상 공격\n[WhenUse] 충전 전부 소모
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851909].levelList[level=1].desc
   EN: [CantDuel]\n[CantChangeTarget]\nTargets unit with most HP\n[WhenUse] Spend all Charge
   PL: [CantDuel]\n[CantChangeTarget]\nceluje w jednostkę z największym HP\n[WhenUse] zużywa cały Ładunek

231. [AI · desc] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 Rupture
   PL: [OnSucceedAttackHead] nakłada 1 Rozerwania

232. [AI · desc] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852102].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=852301].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=852302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 Rupture
   PL: [OnSucceedAttackHead] nakłada 3 Rozerwania

233. [AI · desc] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Rupture Count
   PL: [OnSucceedAttack] nakłada +3 Licznik Rozerwania

234. [AI · desc] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] nakłada +2 Licznik Rozerwania

235. [AI · desc] [OnSucceedAttackHead] 파열 위력만큼 체력 피해\n상대 파열 전부 소모.
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=852103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Deal HP damage equal to Rupture Potency\nRemove all Rupture from target
   PL: [OnSucceedAttackHead] zadaje obrażenia HP równe Sile Rozerwania\nusuwa całe Rozerwanie z celu.

236. [AI · desc] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853903].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=854902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Rupture Count
   PL: [OnSucceedAttack] nakłada +3 Licznik Rozerwania

237. [AI · desc] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853903].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=855005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] nakłada 2 Rozerwania

238. [AI · desc] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853904].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=854901].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=855005].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] nakłada +2 Licznik Rozerwania

239. [AI · desc] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853904].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=855001].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=855007].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Rupture
   PL: [OnSucceedAttack] nakłada 3 Rozerwania

240. [AI · desc] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=853904].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] nakłada 2 Rozerwania

241. [AI · desc] [EndSkill] 모든 적의 파열 횟수 3, 침잠 횟수 3 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854001].levelList[level=1].desc
   EN: [EndSkill] Inflict +3 Rupture Count and +3 Sinking Count to all enemies
   PL: [EndSkill] nakłada +3 Licznik Rozerwania i +3 Licznik Zatonięcia wszystkim wrogom

242. [AI · desc] [OnSucceedAttack] 진동 5 부여, 진동 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854201].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=854701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Tremor and +2 Tremor Count
   PL: [OnSucceedAttack] nakłada 5 Drżenia i +2 Licznik Drżenia

243. [AI · desc] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854203].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=854206].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=854703].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=854706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Tremor
   PL: [OnSucceedAttack] nakłada 5 Drżenia

244. [AI · desc] [OnSucceedAttack] 대상의 진동 횟수만큼 [VibrationExplosion]
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854203].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=854703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion] by target's Tremor Count
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion] w liczbie równej Licznikowi Drżenia celu

245. [AI · desc] [OnSucceedAttack] 대상의 진동 횟수 전부 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854203].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=854703].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Spend all of target's Tremor Count
   PL: [OnSucceedAttack] zużywa cały Licznik Drżenia celu

246. [AI · desc] <sprite name="Vibration"><color=#e30000><u><link="Vibration">진동</color></link></u>을 가진 대상 우선 공격
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854203].levelList[level=1].desc ; dataList[id=854703].levelList[level=1].desc
   EN: Prioritizes enemies with <sprite name="Vibration"><color=#e30000><u><link="Vibration">Tremor</color></link></u>
   PL: priorytet: wrogowie z <sprite name="Vibration"><color=#e30000><u><link="Vibration">Drżeniem</link></u></color>

247. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854206].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=854706].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] wybuch Drżenia

248. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 2 부여. 파열 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854401].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=854402].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttack] nakłada 2 Rozerwania i +2 Licznik Rozerwania w następnej turze

249. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 5 부여. 파열 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Rupture and +2 Rupture Count next turn
   PL: [OnSucceedAttack] nakłada 5 Rozerwania i +2 Licznik Rozerwania w następnej turze

250. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854403].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=854403].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=854403].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=854403].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=854406].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=854406].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=854406].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=854406].levelList[level=1].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture next turn
   PL: [OnSucceedAttack] nakłada 2 Rozerwania w następnej turze

251. [AI · desc] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854903].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=855003].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=856701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Rupture
   PL: [OnSucceedAttack] nakłada 5 Rozerwania

252. [AI · desc] [OnSucceedAttack] 대상의 파열 수치당 피해량 +5%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Deal +5% damage for every Rupture on target
   PL: [OnSucceedAttack] zadaje +5% obrażeń za każde Rozerwanie celu

253. [AI · desc] 대상에게 <sprite name="Burst"><color=#e30000><u><link="Burst">파열</color></link></u>이 5이상 있다면 피해량 +100%
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854905].levelList[level=1].desc
   EN: Deal +100% damage to targets with 5+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rupture</color></link></u>
   PL: zadaje +100% obrażeń celom z 5+ <sprite name="Burst"><color=#e30000><u><link="Burst">Rozerwaniami</link></u></color>

254. [AI · desc] [WhenUse] 자신의 충전 횟수 3 증가\n[DefeatDuel] 자신의 충전 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855001].levelList[level=1].desc ; dataList[id=855002].levelList[level=1].desc
   EN: [WhenUse] Gain +3 Charge Count\n[DefeatDuel] Spend 2 Charge Count
   PL: [WhenUse] zyskuje +3 Liczniki Ładunku\n[DefeatDuel] zużywa 2 Liczniki Ładunku

255. [AI · desc] [DefeatDuel] 자신의 충전 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855003].levelList[level=1].desc ; dataList[id=855101].levelList[level=1].desc
   EN: [DefeatDuel] Spend 2 Charge Count
   PL: [DefeatDuel] zużywa 2 Liczniki Ładunku

256. [AI · desc] [OnSucceedAttackHead] 자신의 충전 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855004].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=855004].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Gain +2 Charge Count
   PL: [OnSucceedAttackHead] zyskuje +2 Liczniki Ładunku

257. [AI · desc] 충전 횟수가 10 이상이면, 충전 횟수 10을 소모하고 합 위력 +5, 피해량 +100%\n충전 횟수가 10 미만이면, 본체 체력 100을 소모함. 피해량 +80%\n이 스킬로는 체력이 0이 되지 않음.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855004].levelList[level=1].desc
   EN: At 10+ Charge Count, spend 10 Charge Count and gain Clash Power +5 and deal +100% damage\nAt 10- Charge Count, spend 100 Core HP and deal +80% damage\nThis skill does not reduce the unit's HP to 0.
   PL: przy 10+ Licznikach Ładunku, zużywa 10 Liczników Ładunku, zyskuje Moc Starcia +5 i zadaje +100% obrażeń\nprzy mniej niż 10 Licznikach Ładunku, zużywa 100 HP Core i zadaje +80% obrażeń\nta Umiejętność nie obniża HP jednostki do 0.

258. [AI · desc] [WhenUse] 자신의 충전 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855005].levelList[level=1].desc
   EN: [WhenUse] Gain +1 Charge Count
   PL: [WhenUse] zyskuje +1 Licznik Ładunku

259. [AI · desc] [WhenUse] 대상에게 차원 균열이 있다면, 피해량 +10%\n[DefeatDuel] 자신의 충전 횟수 2 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855006].levelList[level=1].desc
   EN: [WhenUse] If target has Dimensional Rift, deal +10% damage\n[DefeatDuel] Spend 2 Charge Count
   PL: [WhenUse] jeżeli cel ma Dimensional Rift, zadaje +10% obrażeń\n[DefeatDuel] zużywa 2 Liczniki Ładunku

260. [AI · desc] 충전 횟수가 3당 스킬 위력 +1\n[WhenUse] 자신의 충전 횟수 4 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855102].levelList[level=1].desc
   EN: Skill Power +1 for every 3 Charge Count\n[WhenUse] Gain +4 Charge Count
   PL: Moc Umiejętności +1 za każde 3 Liczniki Ładunku\n[WhenUse] zyskuje +4 Liczniki Ładunku

261. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 4 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855103].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Gain +4 Charge Count
   PL: [OnSucceedAttack] zyskuje +4 Liczniki Ładunku

262. [AI · desc] <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">시간 대여</color></link></u>당 스킬 위력 +1\n[DefeatDuel] 자신의 충전 횟수 3 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855103].levelList[level=1].desc
   EN: Skill Power +1 for every <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">Borrowed Time</color></link></u>\n[DefeatDuel] Spend 3 Charge Count
   PL: Moc Umiejętności +1 za każdy <sprite name="TimeRental"><color=#f8c200><u><link="TimeRental">Pożyczony czas</link></u></color>\n[DefeatDuel] zużywa 3 Liczniki Ładunku

263. [AI · desc] [StartBattle] 자신의 충전 횟수 1 얻음
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855104].levelList[level=1].desc
   EN: [StartBattle] Gain +1 Charge Count
   PL: [StartBattle] zyskuje +1 Licznik Ładunku

264. [AI · desc] [OnSucceedAttack] 화상 2, 진동 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855602].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=855602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Burn and 2 Tremor
   PL: [OnSucceedAttack] nakłada 2 Oparzenia i 2 Drżenia

265. [AI · desc] [OnSucceedAttack] 출혈 3, 파열 3 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855603].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Bleed and 3 Rupture
   PL: [OnSucceedAttack] nakłada 3 Krwawienia i 3 Rozerwania

266. [AI · desc] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856401].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=856401].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=856401].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Burn
   PL: [OnSucceedAttack] nakłada 2 Oparzenia

267. [AI · desc] [OnSucceedAttack] 화상 횟수 2 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856402].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=856402].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Burn Count
   PL: [OnSucceedAttack] nakłada +2 Licznik Oparzenia

268. [AI · desc] [OnSucceedAttack] 진동 8 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=856602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 8 Tremor
   PL: [OnSucceedAttack] nakłada 8 Drżenia

269. [AI · desc] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Trigger Tremor Burst
   PL: [OnSucceedAttackHead] wybuch Drżenia

270. [AI · desc] 보호막이 있는동안 피격 시 자신과 대상에게 진동 폭발
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856603].levelList[level=1].desc
   EN: If attacked while Shielded, trigger Tremor Burst on self and the attacker
   PL: przy trafieniu, gdy jednostka ma Tarczę, uruchamia wybuch Drżenia na sobie i atakującym

271. [AI · desc] [OnSucceedAttack] 파열 횟수 4 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +4 Rupture Count
   PL: [OnSucceedAttack] nakłada +4 Licznik Rozerwania

272. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 1 증가
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=857001].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=857001].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +1 Charge Count
   PL: [OnSucceedAttack] zyskuje +1 Licznik Ładunku

273. [AI · desc] [WhenUse] 자신의 충전 횟수 3 증가\n[DefeatDuel] 자신의 충전 횟수 3 소모
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=857001].levelList[level=1].desc
   EN: [WhenUse] Gain +3 Charge Count\n[DefeatDuel] Spend 3 Charge Count
   PL: [WhenUse] zyskuje +3 Liczniki Ładunku\n[DefeatDuel] zużywa 3 Liczniki Ładunku

274. [AI · desc] [WhenUse] 충전 횟수를 10 소모하여 코인 위력 +4
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=857002].levelList[level=1].desc
   EN: [WhenUse] Spend 10 Charge to gain +4 Coin Power
   PL: [WhenUse] zużywa 10 Ładunku, by zyskać +4 Moc Monet

275. [AI · desc] [OnSucceedAttack] 자신에게 화상 10 부여
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857101].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=857101].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 10 Burn on self
   PL: [OnSucceedAttack] nakłada 10 Oparzenia na siebie

276. [AI · desc] 일방 공격 종료시까지 자신은 체력 피해를 입지 않고, 부정적인 효과가 부여되지 않음\n대상의 속도가 자신보다 높으면 속도 차이 1당, 코인 위력 +1 (최대 6)\n- 자신의 속도가 1이면, 대신 코인 위력 +6\n적에게 [DelusionHohenheimBigBird]이 있으면, 공격 종료 전까지 대상의 관통 내성 +0.5\n[EndSkill] 대상의 [DelusionHohenheimBigBird] 제거
   źródło: Skills_Assist-a1c9p3.json :: dataList[id=40000804].levelList[level=1].desc
   EN: Until the end of the Unopposed Attack, this unit does not take HP damage and does not gain negative effects\nIf the target's Speed is faster than this unit's, Coin Power +1 for every 1 Speed difference (max 6)\n- At 1 Speed, Coin Power +6 instead\nIf target has [DelusionHohenheimBigBird], +0.5 to target's Pierce Resist. until Attack End\n[EndSkill] Remove [DelusionHohenheimBigBird] from target
   PL: do końca ataku bez oporu ta jednostka nie otrzymuje obrażeń HP i nie zyskuje negatywnych efektów\njeżeli Szybkość celu jest wyższa niż Szybkość tej jednostki, Moc Monety +1 za każde 1 różnicy Szybkości (maks. 6)\n- przy Szybkości 1 zamiast tego Moc Monety +6\njeżeli cel ma [DelusionHohenheimBigBird], do końca ataku Odporność celu na Przebicie +0.5\n[EndSkill] usuwa [DelusionHohenheimBigBird] z celu

277. [AI · desc] 대상의 부정적인 효과 종류 당 피해량 +50% (최대 100%)\n[WhenUse] 대상의 [Vibration] 위력 10당 피해량 +20%\n[BeforeAttack] 대상의 체력이 50% 미만이면, 이 스킬에서 [VibrationExplosion] 적중시 진동 횟수가 감소하지 않음\n[WhenUse] 정신력이 0 이상이면, 망(望) 하나를 생성함\n- 코인 위력 +1, 피해량 +50%\n[WhenUse] 다음 턴에 [CriticalDmgUpVespa] 3 얻음\n[EndSkill] 망(望)을 생성했으면, 정신력 2만큼 감소
   źródło: Skills_Assist-a1c9p3.json :: dataList[id=40000909].levelList[level=1].desc
   EN: Deal +50% damage for every type of negative effect on target (max 100%)\n[WhenUse] Deal +20% damage for every 10 [Vibration] Potency on target\n[BeforeAttack] If target is at less than 50% HP, [VibrationExplosion] triggered by this Skill does not consume Tremor Count\n[WhenUse] At 0+ SP, generate 1 Mang (望)\n- Coin Power +1, deal +50% damage\n[WhenUse] Gain 3 [CriticalDmgUpVespa] next turn\n[EndSkill] If this Skill generated Mang (望), lose 2 SP
   PL: zadaje +50% obrażeń za każdy rodzaj negatywnego efektu celu (maks. 100%)\n[WhenUse] zadaje +20% obrażeń za każde 10 Siły [Vibration] celu\n[BeforeAttack] jeżeli cel ma mniej niż 50% HP, wywołane przez tę Umiejętność [VibrationExplosion] nie zużywa Licznika Drżenia\n[WhenUse] przy 0+ SP generuje 1 Mang (望)\n- Moc Monety +1, zadaje +50% obrażeń\n[WhenUse] zyskuje 3 [CriticalDmgUpVespa] w następnej turze\n[EndSkill] jeżeli ta Umiejętność wygenerowała Mang (望), traci 2 SP

278. [AI · desc] [OnSucceedAttackHead] 화상 2 부여
   źródło: Skills_Ego.json :: dataList[id=2010211].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 [Combustion]
   PL: [OnSucceedAttackHead] nakłada 2 Oparzenia

279. [AI · desc] [OnSucceedAttackHead] 화상 4 부여
   źródło: Skills_Ego.json :: dataList[id=2010211].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2040111].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 4 [Combustion]
   PL: [OnSucceedAttackHead] nakłada 4 Oparzenia

280. [AI · desc] [OnSucceedAttack] 화상 4 부여
   źródło: Skills_Ego.json :: dataList[id=2010211].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2010221].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2010221].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2040211].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2040211].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2040211].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2040221].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2040221].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2040221].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2050411].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2080411].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090211].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2090221].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 4 [Combustion]
   PL: [OnSucceedAttack] nakłada 4 Oparzenia

281. [AI · desc] [OnSucceedAttackHead] 화상 6 부여
   źródło: Skills_Ego.json :: dataList[id=2010211].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=2010221].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 6 [Combustion]
   PL: [OnSucceedAttackHead] nakłada 6 Oparzeń

282. [AI · desc] [OnSucceedAttack] 화상 2 부여
   źródło: Skills_Ego.json :: dataList[id=2010221].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 [Combustion]
   PL: [OnSucceedAttack] Nakłada 2 Oparzenia

283. [AI · desc] [OnSucceedAttack] 피해량의 (대상의 파열 X 7.5)% 만큼 오만 추가 피해를 주고, 파열 횟수 5 소모 (최대 75%)
   źródło: Skills_Ego.json :: dataList[id=2010411].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2010421].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Deal bonus Pride damage by (Target’s [Burst] x 7.5)% of the damage dealt, and reduce [Burst] Count by 5 (Max 75%)
   PL: [OnSucceedAttack] zadaje dodatkowe obrażenia Pychy równe (Rozerwanie celu x 7,5)% zadanych obrażeń i zużywa 5 Licznika Rozerwania (maks. 75%)

284. [AI · desc] [OnSucceedAttack] 피해량의 (대상의 파열 X <style="highlight">10</style>)% 만큼 오만 추가 피해를 주고, 파열 횟수 5 소모 (최대 <style="highlight">100</style>%)
   źródło: Skills_Ego.json :: dataList[id=2010411].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2010421].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Deal bonus Pride damage by (Target’s [Burst] x <style="highlight">10</style>)% of the damage dealt, and reduce [Burst] Count by 5 (Max <style="highlight">100</style>%)
   PL: [OnSucceedAttack] zadaje dodatkowe obrażenia Pychy równe (Rozerwanie celu x <style="highlight">10</style>)% zadanych obrażeń i zużywa 5 Licznika Rozerwania (maks. <style="highlight">100</style>%)

285. [AI · desc] [OnSucceedAttack] 피해량의 (대상의 파열 X 10)% 만큼 오만 추가 피해를 주고, 파열 횟수 5 소모 (최대 100%)<style="highlight"></style>
   źródło: Skills_Ego.json :: dataList[id=2010411].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=2010421].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Deal bonus Pride damage by (Target’s [Burst] x 10)% of the damage dealt, and reduce [Burst] Count by 5 (Max 100)<style="highlight"></style>
   PL: [OnSucceedAttack] zadaje dodatkowe obrażenia Pychy równe (Rozerwanie celu x 10)% zadanych obrażeń i zużywa 5 Licznika Rozerwania (maks. 100%)<style="highlight"></style>

286. [AI · desc] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Ego.json :: dataList[id=2010421].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2110221].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada 3 Rozerwania

287. [AI · desc] [OnSucceedAttack] 파열 <style="highlight">6</style> 부여
   źródło: Skills_Ego.json :: dataList[id=2010421].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict <style="highlight">6</style> [Burst]
   PL: [OnSucceedAttack] nakłada <style="highlight">6</style> Rozerwania

288. [AI · desc] [OnSucceedAttack] 파열 6 부여<style="highlight"></style>
   źródło: Skills_Ego.json :: dataList[id=2010421].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 6 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] nakłada 6 Rozerwania<style="highlight"></style>

289. [AI · desc] [OnSucceedAttack] 이번 턴, 다음 턴 동안 나태 취약, 관통 취약 1 부여
   źródło: Skills_Ego.json :: dataList[id=2010521].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 [AmberTakeDamageUp] and 1 [PenetrateTakeDamageUp] this turn and next turn
   PL: [OnSucceedAttack] nakłada w tej i następnej turze 1 Wrażliwości na Lenistwo i 1 Wrażliwości na Przebicie

290. [AI · desc] [OnSucceedAttack] 이번 턴, 다음 턴 동안 나태 취약, 관통 취약 2 부여
   źródło: Skills_Ego.json :: dataList[id=2010521].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 [AmberTakeDamageUp] and 2 [PenetrateTakeDamageUp] this turn and next turn
   PL: [OnSucceedAttack] nakłada w tej i następnej turze 2 Wrażliwości na Lenistwo i 2 Wrażliwości na Przebicie

291. [AI · desc] [OnSucceedAttack] 관통 취약 1 부여
   źródło: Skills_Ego.json :: dataList[id=2020311].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2020321].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2020321].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2020321].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 [PenetrateTakeDamageUp]
   PL: [OnSucceedAttack] nakłada 1 Wrażliwości na Przebicie

292. [AI · desc] [OnSucceedAttack] 관통 취약 3 부여
   źródło: Skills_Ego.json :: dataList[id=2020311].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2020311].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 [PenetrateTakeDamageUp]
   PL: [OnSucceedAttack] nakłada 3 Wrażliwości na Przebicie

293. [AI · desc] [OnSucceedAttack] 출혈 6 부여
   źródło: Skills_Ego.json :: dataList[id=2030111].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 6 [Laceration]
   PL: [OnSucceedAttack] nakłada 6 Krwawienia

294. [AI · desc] [OnSucceedAttack] 출혈 8 부여
   źródło: Skills_Ego.json :: dataList[id=2030111].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 8 [Laceration]
   PL: [OnSucceedAttack] nakłada 8 Krwawienia

295. [AI · desc] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2030211].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2050311].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2050321].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2090311].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2090321].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Trigger [VibrationExplosion]
   PL: [OnSucceedAttackHead] Wybuch Drżenia

296. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego.json :: dataList[id=2030211].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2030211].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2050311].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2050321].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2080111].levelList[level=4].coinlist[#0].coindescs[#2].desc ; dataList[id=2090311].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090311].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2090321].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090321].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2120211].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2120211].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL: [OnSucceedAttack] Wybuch Drżenia

297. [AI · desc] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_Ego.json :: dataList[id=2030221].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada 5 Drżenia

298. [AI · desc] [OnSucceedAttack] 화상 횟수 1 증가
   źródło: Skills_Ego.json :: dataList[id=2030411].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +1 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada +1 Licznika Oparzenia

299. [AI · desc] [OnSucceedAttack] 화상 횟수 3 증가
   źródło: Skills_Ego.json :: dataList[id=2030411].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2030411].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 [Combustion] Count
   PL: [OnSucceedAttack] Zwiększa Licznik Oparzenia o 3

300. [AI · desc] [OnSucceedAttack] 화상 횟수 2 증가
   źródło: Skills_Ego.json :: dataList[id=2030421].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100321].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100321].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100321].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 [Combustion] Count
   PL: [OnSucceedAttack] Nakłada +2 Licznika Oparzenia

301. [AI · desc] [OnSucceedAttack] 화상 6 부여
   źródło: Skills_Ego.json :: dataList[id=2040111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2040111].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2050421].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2090211].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090221].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 6 [Combustion]
   PL: [OnSucceedAttack] nakłada 6 Oparzenia

302. [AI · desc] [OnSucceedAttack] 화상 7 부여
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 7 [Combustion]
   PL: [OnSucceedAttack] nakłada 7 Oparzenia

303. [AI · desc] [OnSucceedAttack] 무작위 적 5명에게 화상 2 부여
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Inflict 2 [Combustion] on 5 random enemies
   PL: [OnSucceedAttack] nakłada 2 Oparzenia na 5 losowych wrogów

304. [AI · desc] [OnSucceedAttack] 화상 10 부여
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2050421].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 10 [Combustion]
   PL: [OnSucceedAttack] nakłada 10 Oparzenia

305. [AI · desc] [OnSucceedAttack] 무작위 적 5명에게 화상 3 부여
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Inflict 3 [Combustion] on 5 random enemies
   PL: [OnSucceedAttack] nakłada 3 Oparzenia na 5 losowych wrogów

306. [AI · desc] [OnSucceedAttack] 무작위 캐릭터 5명에게 화상 2 부여
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Inflict 2 [Combustion] on 5 random units
   PL: [OnSucceedAttack] nakłada 2 Oparzenia na 5 losowych jednostek

307. [AI · desc] [OnSucceedAttack] 화상 12 부여
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 12 [Combustion]
   PL: [OnSucceedAttack] nakłada 12 Oparzenia

308. [AI · desc] [OnSucceedAttack] 무작위 캐릭터 5명에게 화상 3 부여
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Inflict 3 [Combustion] on 5 random units
   PL: [OnSucceedAttack] nakłada 3 Oparzenia na 5 losowych jednostek

309. [AI · desc] (분노 공명 수/2)만큼 화상 부여
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: Inflict [Combustion] by half of Wrath Reson.
   PL: nakłada Oparzenie równe (Rezonansu Gniewu / 2)

310. [AI · desc] [OnSucceedAttackHead] 무작위 적 3명에게 화상 3 부여
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2080311].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttackHead] Inflict 3 [Combustion] on 3 random enemies
   PL: [OnSucceedAttackHead] nakłada 3 Oparzenia na 3 losowych wrogów

311. [AI · desc] [OnSucceedAttack] 분노 공명 수만큼 화상 부여
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2080311].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict [Combustion] by Wrath Reson.
   PL: [OnSucceedAttack] nakłada Oparzenie równe Rezonansowi Gniewu

312. [AI · desc] [EndSkillHead] 무작위 적 3명에게 화상 5 부여
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [EndSkillHead] Inflict 5 [Combustion] on 3 random enemies
   PL: [EndSkillHead] nakłada 5 Oparzenia na 3 losowych wrogów

313. [AI · desc] [OnSucceedAttack] 모든 캐릭터에게 분노 공명 수만큼 화상 부여
   źródło: Skills_Ego.json :: dataList[id=2080321].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict [Combustion] by Wrath Reson. on all units
   PL: [OnSucceedAttack] nakłada Oparzenie równe Rezonansowi Gniewu na wszystkich jednostek

314. [AI · desc] [OnSucceedAttack] 모든 캐릭터에게 (분노 공명 수 *2)만큼 화상 부여
   źródło: Skills_Ego.json :: dataList[id=2080321].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict [Combustion] by (2x) Wrath Reson. on all units
   PL: [OnSucceedAttack] nakłada Oparzenie równe (Rezonansu Gniewu x 2) na wszystkich jednostek

315. [AI · desc] [EndSkill] 모든 캐릭터에게 (분노 공명 수 *2)만큼 화상 부여
   źródło: Skills_Ego.json :: dataList[id=2080321].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [EndSkill] Inflict [Combustion] by (2 * Wrath Reson.) on all units
   PL: [EndSkill] nakłada Oparzenie równe (Rezonansu Gniewu x 2) na wszystkich jednostek

316. [AI · desc] [OnSucceedAttack] 화상 3 부여
   źródło: Skills_Ego.json :: dataList[id=2080411].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2080421].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 [Combustion]
   PL: [OnSucceedAttack] Nakłada 3 Oparzenia

317. [AI · desc] [OnSucceedAttack] 화상 5 부여
   źródło: Skills_Ego.json :: dataList[id=2080421].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 [Combustion]
   PL: [OnSucceedAttack] nakłada 5 Oparzenia

318. [AI · desc] <style="highlight">[UnBrokenCoinOnSucceedAttack]</style> [Combustion] 6 부여
   źródło: Skills_Ego.json :: dataList[id=2090211].levelList[level=5].coinlist[#0].coindescs[#1].desc
   EN: <style="highlight">[UnBrokenCoinOnSucceedAttack]</style> Inflict 6 [Combustion]
   PL: <style="highlight">[UnBrokenCoinOnSucceedAttack]</style> [Combustion] 6 Oparzenia

319. [AI · desc] [OnSucceedAttack] [Combustion] <style="highlight">10</style> 부여
   źródło: Skills_Ego.json :: dataList[id=2090221].levelList[level=5].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict <style="highlight">10</style> [Combustion]
   PL: [OnSucceedAttack] [Combustion] <style="highlight">10</style> Oparzenia

320. [AI · desc] [OnSucceedAttackTail] 화상 7 부여. 대상이 아군인 경우, 다음 턴에 신속 2 부여
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackTail] Inflict 7 [Combustion]; if target is an ally, give 2 [Agility] next turn
   PL: [OnSucceedAttackTail] nakłada 7 Oparzenia; jeżeli celem jest sojusznik, następnej tury nakłada 2 [Agility]

321. [AI · desc] [OnSucceedAttackTail] 화상 7 부여. 대상이 아군인 경우, 다음 턴에 <sprite name="GainSinStockAdder"><color=#f8c200><u><link="GainSinStockAdder">E.G.O 자원 획득량 +</color></link></u> 1, 신속 2 부여
   źródło: Skills_Ego.json :: dataList[id=2100311].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2100311].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackTail] Inflict 7 [Combustion]; if target is an ally, give 2 [Agility] and 1 <sprite name="GainSinStockAdder"><color=#f8c200><u><link="GainSinStockAdder">E.G.O Resource Amp</color></link></u> next turn
   PL: [OnSucceedAttackTail] nakłada 7 Oparzenia; jeżeli celem jest sojusznik, następnej tury nakłada 2 [Agility] i 1 <sprite name="GainSinStockAdder"><color=#f8c200><u><link="GainSinStockAdder">Wzmocnienia Zasobów E.G.O</link></u></color>

322. [AI · desc] <style="highlight">[OnSucceedAttack] [Combustion] 2 부여</style>
   źródło: Skills_Ego.json :: dataList[id=2100321].levelList[level=5].coinlist[#0].coindescs[#1].desc
   EN: <style="highlight">[OnSucceedAttack] Inflict 2 [Combustion]</style>
   PL: <style="highlight">[OnSucceedAttack] [Combustion] 2 Oparzenia</style>

323. [AI · desc] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Ego.json :: dataList[id=2110111].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2110211].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2110211].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada 2 Rozerwania

324. [AI · desc] [OnSucceedAttack] 파열 4 부여
   źródło: Skills_Ego.json :: dataList[id=2110111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2110111].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2110421].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 4 [Burst]
   PL: [OnSucceedAttack] Nakłada 4 Rozerwania

325. [AI · desc] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Ego.json :: dataList[id=2110221].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] Nakłada 5 Rozerwania

326. [AI · desc] [OnSucceedAttack] 진동 4 부여
   źródło: Skills_Ego.json :: dataList[id=2120211].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] Nakłada 4 Drżenia

327. [AI · desc] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Ego.json :: dataList[id=2120321].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 3 [Burst]
   PL: [OnSucceedAttackHead] Nakłada 3 Rozerwania

328. [AI · desc] [OnSucceedAttackHead] 파열 5 부여
   źródło: Skills_Ego.json :: dataList[id=2120321].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 5 [Burst]
   PL: [OnSucceedAttackHead] Nakłada 5 Rozerwania

329. [AI · desc] [OnSucceedAttack] 충전 횟수 2 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040611].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2040611].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2040611].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +2 Charge Count
   PL: [OnSucceedAttack] Zwiększa Licznik Ładunku o 2

330. [AI · desc] [CriticalOnSucceedAttack] 자신의 충전 횟수 2 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040611].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2040611].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2040611].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [CriticalOnSucceedAttack] Gain +2 Charge Count
   PL: [CriticalOnSucceedAttack] zyskuje +2 Licznika Ładunku

331. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 호흡 4 얻음. 자신의 충전 횟수를 2씩 소모하여, 호흡 1을 얻음 (최대 10)\n[EndSkill] 이 스킬이 적중한 대상 중 사망한 캐릭터 수만큼 자신의 충전 횟수 4 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040621].levelList[level=1].desc ; dataList[id=2040621].levelList[level=3].desc ; dataList[id=2040621].levelList[level=4].desc
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain 4 Poise. Consume 2 Charge Count to gain 1 Poise (Max 10)\n[EndSkill] Gain +4 Charge Count for every unit defeated by this Skill
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje 4 Równowagi. Zużywa 2 Liczników Ładunku, by zyskać 1 Równowagę (maks. 10)\n[EndSkill] zyskuje +4 Licznika Ładunku za każdą jednostkę pokonaną przez tę Umiejętność

332. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]
   PL: [OnSucceedAttack] Wybuch Drżenia

333. [AI · desc] 처음 사용한 코인이면,\n- 피해량 +(자신의 [Charge] 횟수 x 5)% (최대 100%)\n- 크리티컬 피해량 +(자신의 [Breath] 위력 x 횟수)% (최대 100%)\n- 해당 코인에 한해 대상의 관통 속성 내성을 취약으로 변경함
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=1].coinlist[#0].coindescs[#4].desc
   EN: If this is the first Coin:\n- Deal +([Charge] Count x 5)% damage (max 100%)\n- Deal +([Breath] Potency x Count)% damage on Critical Hit (max 100%)\n- For this Coin, change target's Pierce Resist. to Fatal
   PL: jeżeli to pierwsza Moneta,\n- zadaje +((Licznik [Charge] x 5)% obrażeń (maks. 100%)\n- przy trafieniu krytycznym +(Siła [Breath] x Licznik [Breath])% obrażeń (maks. 100%)\n- tylko dla tej Monety zmienia Odporność celu na Przebicie na Kruchość

334. [AI · desc] 처음 사용한 코인이면,\n- 피해량 +(자신의 [Charge] 횟수 x 5)% (최대 100%)\n- 크리티컬 피해량 +(자신의 [Breath] 위력 x 횟수)% (최대 100%)\n- 해당 코인에 한해 대상의 관통 속성 내성을 취약으로 변경함<style="highlight"></style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051011].levelList[level=3].coinlist[#0].coindescs[#4].desc ; dataList[id=2051011].levelList[level=4].coinlist[#0].coindescs[#4].desc
   EN: If this is the first Coin:\n- Deal +([Charge] Count x 5)% damage (max 100%)\n- Deal +([Breath] Potency x Count)% damage on Critical Hit (max 100%)\n- For this Coin, change target's Pierce Resist. to Fatal<style="highlight"></style>
   PL: jeżeli to pierwsza Moneta,\n- zadaje +((Licznik [Charge] x 5)% obrażeń (maks. 100%)\n- przy trafieniu krytycznym +(Siła [Breath] x Licznik [Breath])% obrażeń (maks. 100%)\n- tylko dla tej Monety zmienia Odporność celu na Przebicie na Kruchość<style="highlight"></style>

335. [AI · desc] - [OnSucceedAttack] 이 코인 최종 피해량의 10%만큼 관통 피해
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=1].coinlist[#1].coindescs[#9].desc
   EN: - [OnSucceedAttack] Deal Pierce damage equal to 10% of this Coin's final damage
   PL: - [OnSucceedAttack] zadaje obrażenia Przebicia równe 10% końcowych obrażeń tej Monety

336. [AI · desc] - [OnSucceedAttack] 이 코인 최종 피해량의 <style="highlight">15%</style>만큼 관통 피해
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=3].coinlist[#1].coindescs[#9].desc
   EN: - [OnSucceedAttack] Deal Pierce damage equal to <style="highlight">15</style>% of this Coin's final damage
   PL: - [OnSucceedAttack] zadaje obrażenia Przebicia równe <style="highlight">15</style>% końcowych obrażeń tej Monety

337. [AI · desc] - [OnSucceedAttack] 이 코인 최종 피해량의 <style="highlight">20%</style>만큼 관통 피해
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2051021].levelList[level=4].coinlist[#1].coindescs[#10].desc
   EN: - [OnSucceedAttack] Deal Pierce damage equal to <style="highlight">20</style>% of this Coin's final damage
   PL: - [OnSucceedAttack] zadaje obrażenia Przebicia równe <style="highlight">20</style>% końcowych obrażeń tej Monety

338. [AI · desc] [OnSucceedAttack] 진동 4 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060421].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 4 Tremor
   PL: [OnSucceedAttack] Nakłada 4 Drżenia

339. [AI · desc] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060421].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 5 Tremor
   PL: [OnSucceedAttack] Nakłada 5 Drżenia

340. [AI · desc] [OnSucceedAttack] (탐식 공명 수/2)만큼 파열 부여
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060511].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2060511].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060511].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Rupture by (Gluttony Reson. /2)
   PL: [OnSucceedAttack] nakłada (Rezonans Obżarstwa / 2) Rozerwania

341. [AI · desc] [OnSucceedAttack] (탐식 공명 수/3)만큼 파열 횟수 증가
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060521].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2060521].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Rupture Count by (Gluttony Reson. /3)
   PL: [OnSucceedAttack] nakłada (Rezonans Obżarstwa / 3) Licznika Rozerwania

342. [AI · desc] [OnSucceedAttackHead] 다음 턴에 화상, 출혈, 진동, 파열, 침잠 중 무작위 1개 효과의 위력을 2 + (최대 탐식 완전 공명의 수)회 부여 (최대 5)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070511].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2070511].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Randomly select one of the following effects: Burn, Bleed, Tremor, Rupture, or Sinking. Then, inflict 1 Potency of the selected effect next turn.\nRepeat the above process (2 + (Highest Glut. A-Reson.)) times. (5 times max)
   PL: [OnSucceedAttackHead] następnej tury nakłada po 1 Siły losowo wybranego z efektów: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie (2 + (Absolutnego Rezonansu Obżarstwa)) razy. (maks. 5 razy)

343. [AI · desc] [OnSucceedAttack] 다음 턴에 화상, 출혈, 진동, 파열, 침잠 중 무작위 1개 효과의 위력을 2 + (최대 탐식 완전 공명의 수)회 부여 (최대 7)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070511].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2070521].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2070521].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Randomly select one of the following effects: Burn, Bleed, Tremor, Rupture, or Sinking. Then, inflict 1 Potency of the selected effect next turn.\nRepeat the above process (2 + (Highest Glut. A-Reson.)) times. (7 times max)
   PL: [OnSucceedAttack] następnej tury nakłada po 1 Siły losowo wybranego z efektów: Oparzenie, Krwawienie, Drżenie, Rozerwanie lub Zatonięcie (2 + (Absolutnego Rezonansu Obżarstwa)) razy. (maks. 7 razy)

344. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 1 부여\n- 최대 공명이 나태 완전 공명 4 이상이면, 다음 턴에도 [AmberTakeDamageUp] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 1 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a 4+ Sloth A-Reson., inflict 1 [AmberTakeDamageUp] next turn as well
   PL: [OnSucceedAttack] wyzwala [VibrationExplosion]. zmniejsza Licznik [Vibration] celu o 1.\n- przy wyzwoleniu Drżenia nakłada 1 [AmberTakeDamageUp] w tej turze\n- jeżeli najwyższy Rezonans był Rezonansem Absolutnym Nieczułości 4+, nakłada 1 [AmberTakeDamageUp] także następnej tury

345. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 1 부여\n- 최대 공명이 <style="highlight">나태 완전 공명</style>이면, 다음 턴에도 [AmberTakeDamageUp] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 1 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a <style="highlight">Sloth A-Reson.</style>, inflict 1 [AmberTakeDamageUp] next turn as well
   PL: [OnSucceedAttack] wyzwala [VibrationExplosion]. zmniejsza Licznik [Vibration] celu o 1.\n- przy wyzwoleniu Drżenia nakłada 1 [AmberTakeDamageUp] w tej turze\n- jeżeli najwyższy Rezonans był <style="highlight">Rezonansem Absolutnym Nieczułości</style>, nakłada 1 [AmberTakeDamageUp] także następnej tury

346. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 1 부여\n- 최대 공명이 <style="highlight">나태 공명 3 이상</style>이면, 다음 턴에도 [AmberTakeDamageUp] 1 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070811].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 1 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a <style="highlight">3+ Sloth Reson.</style>, inflict 1 [AmberTakeDamageUp] next turn as well
   PL: [OnSucceedAttack] wyzwala [VibrationExplosion]. zmniejsza Licznik [Vibration] celu o 1.\n- przy wyzwoleniu Drżenia nakłada 1 [AmberTakeDamageUp] w tej turze\n- jeżeli najwyższy Rezonans był <style="highlight">Rezonansem Nieczułości 3+</style>, nakłada 1 [AmberTakeDamageUp] także następnej tury

347. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 2 부여\n- 최대 공명이 나태 완전 공명 4 이상이면, 다음 턴에도 [AmberTakeDamageUp] 2 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 2 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a 4+ Sloth A-Reson, inflict 2 [AmberTakeDamageUp] next turn as well
   PL: [OnSucceedAttack] wyzwala [VibrationExplosion]. zmniejsza Licznik [Vibration] celu o 1.\n- przy wyzwoleniu Drżenia nakłada 2 [AmberTakeDamageUp] w tej turze\n- jeżeli najwyższy Rezonans był Rezonansem Absolutnym Nieczułości 4+, nakłada 2 [AmberTakeDamageUp] także następnej tury

348. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 2 부여\n- 최대 공명이 <style="highlight">나태 완전 공명</style>이면, 다음 턴에도 [AmberTakeDamageUp] 2 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=3].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 2 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a <style="highlight">Sloth A-Reson</style>, inflict 2 [AmberTakeDamageUp] next turn as well
   PL: [OnSucceedAttack] wyzwala [VibrationExplosion]. zmniejsza Licznik [Vibration] celu o 1.\n- przy wyzwoleniu Drżenia nakłada 2 [AmberTakeDamageUp] w tej turze\n- jeżeli najwyższy Rezonans był <style="highlight">Rezonansem Absolutnym Nieczułości</style>, nakłada 2 [AmberTakeDamageUp] także następnej tury

349. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.\n- 진동 폭발 시 이번 턴에 [AmberTakeDamageUp] 2 부여\n- 최대 공명이 <style="highlight">나태 공명 3 이상</style>이면, 다음 턴에도 [AmberTakeDamageUp] 2 부여
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070821].levelList[level=4].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1\n- When triggering Tremor Burst, inflict 2 [AmberTakeDamageUp] this turn\n- If the highest Reson. was a <style="highlight">3+ Sloth Reson.</style>, inflict 2 [AmberTakeDamageUp] next turn as well
   PL: [OnSucceedAttack] wyzwala [VibrationExplosion]. zmniejsza Licznik [Vibration] celu o 1.\n- przy wyzwoleniu Drżenia nakłada 2 [AmberTakeDamageUp] w tej turze\n- jeżeli najwyższy Rezonans był <style="highlight">Rezonansem Nieczułości 3+</style>, nakłada 2 [AmberTakeDamageUp] także następnej tury

350. [AI · desc] [OnSucceedAttackHead] 자신의 충전 횟수 4 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080511].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Gain +4 Charge Count
   PL: [OnSucceedAttackHead] Zyskuje +4 Licznika Ładunku

351. [AI · desc] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttackHead] Trigger Tremor Burst
   PL: [OnSucceedAttackHead] Wybuch Drżenia

352. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090411].levelList[level=4].coinlist[#0].coindescs[#2].desc ; dataList[id=2090421].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2090421].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2090421].levelList[level=4].coinlist[#0].coindescs[#2].desc ; dataList[id=2090521].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2090521].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2090521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wybuch Drżenia

353. [AI · desc] [OnSucceedAttack] [Combustion] 6 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 6 [Combustion]
   PL: [OnSucceedAttack] [Combustion] 6 Oparzenia

354. [AI · desc] [OnSucceedAttack] [Combustion] <style="highlight">8</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict <style="highlight">8</style> [Combustion]
   PL: [OnSucceedAttack] [Combustion] <style="highlight">8</style> Oparzenia

355. [AI · desc] [OnSucceedAttack] [Combustion] 8 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090811].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 8 [Combustion]<style="highlight"></style>
   PL: [OnSucceedAttack] [Combustion] 8 Oparzenia<style="highlight"></style>

356. [AI · desc] [UnBrokenCoinOnSucceedAttack] [Combustion] 6 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 6 [Combustion]
   PL: [UnBrokenCoinOnSucceedAttack] [Combustion] 6 Oparzenia

357. [AI · desc] [UnBrokenCoinOnSucceedAttack] [Combustion] <style="highlight">8</style> 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090821].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [UnBrokenCoinOnSucceedAttack] Inflict <style="highlight">8</style> [Combustion]
   PL: [UnBrokenCoinOnSucceedAttack] [Combustion] <style="highlight">8</style> Oparzenia

358. [AI · desc] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100411].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100411].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 [Burst]
   PL: [OnSucceedAttackHead] Nakłada 3 Rozerwania

359. [AI · desc] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100411].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada 3 Rozerwania

360. [AI · desc] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100421].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 3

361. [AI · desc] [OnSucceedAttack] 대상에게 [Combustion]이 없으면 화상 4 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100511].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100511].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100511].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has no [Combustion], inflict 4 Burn
   PL: [OnSucceedAttack] jeżeli cel nie ma [Combustion], nakłada 4 Oparzenia

362. [AI · desc] [OnSucceedAttack] 화상 4 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100511].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2100511].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2100511].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=2100521].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2100521].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2100521].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 4 Burn
   PL: [OnSucceedAttack] nakłada 4 Oparzenia

363. [AI · desc] [OnSucceedAttack] 대상에게 [Combustion]이 없으면 화상 6 부여
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100521].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2100521].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2100521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has no [Combustion], inflict 6 Burn
   PL: [OnSucceedAttack] jeżeli cel nie ma [Combustion], nakłada 6 Oparzenia

364. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110511].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2110511].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2110511].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2110521].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2110521].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2110521].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wybuch Drżenia

365. [AI · desc] [EndSkill] 본인과 아군의 정신력 15 회복\n[EndSkill] 본인과 아군의 화상 제거
   źródło: Skills_Ego_Personality-a1c9p3.json :: dataList[id=2060112].levelList[level=4].desc
   EN: [EndSkill] Heal 15 SP for this unit and all allies\n[EndSkill] Remove Burn from this unit and all allies
   PL: [EndSkill] odzyskuje 15 SP dla tej jednostki i wszystkich sojuszników\n[EndSkill] usuwa Oparzenie od tej jednostki i wszystkich sojuszników

366. [AI · desc] [UnBrokenCoinOnSucceedAttack] 대상의 [Laceration] 위력만큼 관통 피해 (최대 30)
   źródło: Skills_Enemy-a1c10p1.json :: dataList[id=9106303].levelList[level=1].coinlist[#0].coindescs[#3].desc ; dataList[id=9106403].levelList[level=1].coinlist[#0].coindescs[#3].desc
   EN: [UnBrokenCoinOnSucceedAttack] Deal Pierce damage equal to [Laceration] Potency on target (max 30)
   PL: [UnBrokenCoinOnSucceedAttack] zadaje obrażenia Przebicia równe Siły [Laceration] celu (maks. 30)

367. [AI · desc] [OnSucceedAttack] 진동 3 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009201].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9009201].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Tremor
   PL: [OnSucceedAttack] nakłada 3 Drżenia

368. [AI · desc] [OnSucceedAttack] 진동 횟수 4 증가
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +4 Tremor Count
   PL: [OnSucceedAttack] nakłada 4 Licznika Drżenia

369. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009203].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] uruchamia Wyładowanie Drżenia

370. [AI · desc] [OnSucceedAttack] 진동 횟수 2 감소
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009203].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Reduce Tremor Count by 2
   PL: [OnSucceedAttack] zmniejsza Licznik Drżenia o 2

371. [AI · desc] [OnSucceedAttack] 파열 10 부여, 파열 횟수 4 증가
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009203].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 10 Rupture and +4 Rupture Count
   PL: [OnSucceedAttack] nakłada 10 Rozerwania i 4 Licznika Rozerwania

372. [AI · desc] [StartBattle] 다음 턴에 자신을 제외한 백화 상태의 아군 2명당 보호 1 얻음\n보호막이 있는 동안 피격 시 공격자에게 진동 1 부여
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009204].levelList[level=1].desc
   EN: [StartBattle] Gain 1 Protection for every 2 Pallidified ally (not counting this unit)\nWhen attacked while this unit has Shield, inflict 1 Tremor to the attacker
   PL: [StartBattle] zyskuje 1 Ochrony za każde 2 Zbielałych sojuszników (nie licząc tej jednostki)\nprzy trafieniu, gdy ta jednostka ma Tarczę, nakłada 1 Drżenia na atakującego

373. [AI · desc] [OnSucceedAttack] 다음 턴에 진동 1 부여
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104101].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9104101].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9104101].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Tremor next turn
   PL: [OnSucceedAttack] nakłada 1 Drżenia w następnej turze

374. [AI · desc] [OnSucceedAttack] 다음 턴에 진동 횟수 1 증가
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +1 Tremor Count next turn
   PL: [OnSucceedAttack] zwiększa Licznik Drżenia o 1 w następnej turze

375. [AI · desc] [OnSucceedAttackHead] 다음 턴에 진동 3 부여
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104103].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 Tremor next turn
   PL: [OnSucceedAttackHead] nakłada 3 Drżenia w następnej turze

376. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy-x1p1c1.json :: dataList[id=9104103].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wybuch Drżenia

377. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9000304].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9001302].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9001602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict +3 Rupture Count next turn
   PL: [OnSucceedAttackHead] zwiększa Licznik Rozerwania o 3 w następnej turze

378. [AI · desc] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9001902].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9004202].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9005301].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] Nakłada 2 Rozerwania

379. [AI · desc] [OnSucceedAttack] 다음 턴에 진동 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9002801].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9002801].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9002801].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Tremor next turn
   PL: [OnSucceedAttack] nakłada 1 Drżenia w następnej turze

380. [AI · desc] [OnSucceedAttackHead] 다음 턴에 진동 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9002803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 Tremor next turn
   PL: [OnSucceedAttackHead] nakłada 3 Drżenia w następnej turze

381. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9002803].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=9004503].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9005003].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9005103].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9005103].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9005203].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=9005503].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9005802].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9006002].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9100704].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9100708].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=9100805].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wybuch Drżenia

382. [AI · desc] [OnSucceedAttack] 다음 턴에 진동 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9002901].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +1 Tremor Count next turn
   PL: [OnSucceedAttack] zwiększa Licznik Drżenia o 1 w następnej turze

383. [AI · desc] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_Enemy.json :: dataList[id=9003002].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9004802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Trigger Tremor Burst
   PL: [OnSucceedAttackHead] Wybuch Drżenia

384. [AI · desc] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9004201].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9004301].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9005301].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=9005302].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=9008201].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9008202].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 Rupture
   PL: [OnSucceedAttackHead] Nakłada 3 Rozerwania

385. [AI · desc] [OnSucceedAttackHead] 파열 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9004202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict +3 Rupture Count
   PL: [OnSucceedAttackHead] zwiększa Licznik Rozerwania o 3

386. [AI · desc] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9004302].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9004901].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9005903].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9100904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Rupture
   PL: [OnSucceedAttack] Nakłada 3 Rozerwania

387. [AI · desc] [OnSucceedAttackHead] 진동 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9004501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 5 Tremor
   PL: [OnSucceedAttackHead] nakłada 5 Drżenia

388. [AI · desc] [OnSucceedAttack] 파열 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9004701].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9005401].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9005901].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9006101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 3

389. [AI · desc] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Enemy.json :: dataList[id=9004901].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9004903].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +5 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 5

390. [AI · desc] [OnSucceedAttackHead] 파열 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9004903].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9006104].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 5 Rupture
   PL: [OnSucceedAttackHead] Nakłada 5 Rozerwania

391. [AI · desc] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9005001].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9100703].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Tremor
   PL: [OnSucceedAttack] Nakłada 5 Drżenia

392. [AI · desc] [OnSucceedAttackHead] 진동 횟수 2 증가
   źródło: Skills_Enemy.json :: dataList[id=9005001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict +2 Tremor Count
   PL: [OnSucceedAttackHead] Nakłada +2 Licznika Drżenia

393. [AI · desc] [OnSucceedAttack] 대상의 진동 횟수만큼 진동 횟수 증가
   źródło: Skills_Enemy.json :: dataList[id=9005102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Double target’s Tremor Count
   PL: [OnSucceedAttack] podwaja Licznik Drżenia celu

394. [AI · desc] [WhenUse] 다음 턴에 진동 동화 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9005104].levelList[level=1].desc ; dataList[id=9005204].levelList[level=1].desc ; dataList[id=9005304].levelList[level=1].desc
   EN: [WhenUse] Gain 1 Tremor Sync next turn
   PL: [WhenUse] zyskuje 1 Synchronizację Drżenia w następnej turze

395. [AI · desc] [OnSucceedAttack] 대상의 진동만큼 진동 부여
   źródło: Skills_Enemy.json :: dataList[id=9005202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Tremor by target's Tremor
   PL: [OnSucceedAttack] nakłada Drżenie w liczbie równej Drżeniu celu

396. [AI · desc] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills_Enemy.json :: dataList[id=9005301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 1 Rupture
   PL: [OnSucceedAttackHead] Nakłada 1 Rozerwania

397. [AI · desc] [OnSucceedAttack] 코인 1, 2가 앞면이라면, 대상의 진동만큼 진동 부여
   źródło: Skills_Enemy.json :: dataList[id=9005303].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] If Coins 1 & 2 land Heads, inflict Tremor by target's Tremor
   PL: [OnSucceedAttack] jeżeli Monety 1 i 2 wypadną jako Awers, nakłada Drżenie w liczbie równej Drżeniu celu

398. [AI · desc] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9005402].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] Nakłada 2 Rozerwania

399. [AI · desc] [OnSucceedAttackHead] 진동 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9005502].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 3 Tremor
   PL: [OnSucceedAttackHead] Nakłada 3 Drżenia

400. [AI · desc] 진동이 있는 대상 우선 공격
   źródło: Skills_Enemy.json :: dataList[id=9005503].levelList[level=1].desc ; dataList[id=9100704].levelList[level=1].desc ; dataList[id=9100705].levelList[level=1].desc
   EN: Prioritizes enemies with Tremor
   PL: priorytet: wrogowie z Drżeniem

401. [AI · desc] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy.json :: dataList[id=9005902].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9005902].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9006102].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9006102].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9006104].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9006104].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 2

402. [AI · desc] [OnSucceedAttack] 진동 4 부여
   źródło: Skills_Enemy.json :: dataList[id=9006003].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 4 Tremor
   PL: [OnSucceedAttack] Nakłada 4 Drżenia

403. [AI · desc] [OnSucceedAttackTail] 파열 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9006801].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9006802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackTail] Inflict 3 Rupture
   PL: [OnSucceedAttackTail] Nakłada 3 Rozerwania

404. [AI · desc] [OnSucceedAttack] 충전 횟수 2 소모 시, 마비 3 부여
   źródło: Skills_Enemy.json :: dataList[id=9007001].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Spend 2 Charge Count to inflict 3 Paralyze
   PL: [OnSucceedAttack] zużywa 2 Liczniki Ładunku, by nałożyć 3 Paraliżu

405. [AI · desc] [WhenUse] 자신의 충전 횟수 1 증가
   źródło: Skills_Enemy.json :: dataList[id=9007001].levelList[level=1].desc ; dataList[id=9007002].levelList[level=1].desc
   EN: [WhenUse] Gain +1 Charge Count
   PL: [WhenUse] Zwiększa własny Licznik Ładunku o 1

406. [AI · desc] [OnSucceedAttack] 가지고 있는 충전 횟수가 5 이상이면, 충전 횟수만큼 가하는 피해량 +10%. 전부 소모.
   źródło: Skills_Enemy.json :: dataList[id=9007003].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] At 5+ Charge Count, spend all Charge Count to deal +10% damage for each Count
   PL: [OnSucceedAttack] przy 5+ Licznikach Ładunku, zużywa wszystkie Liczniki Ładunku, by zadać +10% obrażeń za każdy Licznik

407. [AI · desc] [StartBattle] 자신의 충전 횟수 3 증가\n[WhenUse] 충전 횟수가 5이상 이라면, 합 위력+2.\n다음 턴에 행동 불가 상태가 됨.
   źródło: Skills_Enemy.json :: dataList[id=9007003].levelList[level=1].desc
   EN: [StartBattle] Gain +3 Charge Count\n[WhenUse] At 5+ Charge Count, Clash Power +2\nBecome immobilized next turn
   PL: [StartBattle] zyskuje +3 Liczników Ładunku\n[WhenUse] przy 5+ Licznikach Ładunku, Moc Starcia +2\nw następnej turze nie może działać

408. [AI · desc] [StartBattle] [TimeRental] 3 얻음. 자신의 충전 횟수 1 얻음
   źródło: Skills_Enemy.json :: dataList[id=9007004].levelList[level=1].desc
   EN: [StartBattle] Gain 3 [TimeRental] and +1 Charge Count
   PL: [StartBattle] zyskuje 3 [TimeRental] i +1 Licznika Ładunku

409. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 횟수 5 증가
   źródło: Skills_Enemy.json :: dataList[id=9100109].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9100202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict +5 Rupture Count next turn
   PL: [OnSucceedAttackHead] zwiększa Licznik Rozerwania o 5 w następnej turze

410. [AI · desc] [OnSucceedAttackHead] 다음 턴에 파열 2 부여
   źródło: Skills_Enemy.json :: dataList[id=9100302].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9100302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 Rupture next turn
   PL: [OnSucceedAttackHead] nakłada 2 Rozerwania w następnej turze

411. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 10 부여
   źródło: Skills_Enemy.json :: dataList[id=9100605].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 10 Rupture next turn
   PL: [OnSucceedAttack] nakłada 10 Rozerwania w następnej turze

412. [AI · desc] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Enemy.json :: dataList[id=9100701].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Rupture
   PL: [OnSucceedAttack] Nakłada 5 Rozerwania

413. [AI · desc] [OnSucceedAttackHead] 파열 횟수 5 증가
   źródło: Skills_Enemy.json :: dataList[id=9100701].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict +5 Rupture Count
   PL: [OnSucceedAttackHead] zwiększa Licznik Rozerwania o 5

414. [AI · desc] [OnSucceedAttack] 파열 횟수만큼 추가 고정 피해
   źródło: Skills_Enemy.json :: dataList[id=9100702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Deal fixed damage equal to target's Rupture Count
   PL: [OnSucceedAttack] zadaje stałe obrażenia równe Licznikowi Rozerwania celu

415. [AI · desc] 파열이 있는 대상 우선 공격
   źródło: Skills_Enemy.json :: dataList[id=9100702].levelList[level=1].desc
   EN: Prioritizes enemies with Rupture
   PL: priorytet: wrogowie z Rozerwaniem

416. [AI · desc] [OnSucceedAttackHead] 진동 횟수 3 증가
   źródło: Skills_Enemy.json :: dataList[id=9100703].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict +3 Tremor Count
   PL: [OnSucceedAttackHead] zwiększa Licznik Drżenia o 3

417. [AI · desc] [OnSucceedAttack] 이전 턴에 맞은 코인 수만큼 진동 부여.
   źródło: Skills_Enemy.json :: dataList[id=9100708].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Tremor by the number of Coins that hit last turn
   PL: [OnSucceedAttack] nakłada Drżenie w liczbie równej liczbie Monet, które trafiły w poprzedniej turze

418. [AI · desc] [OnSucceedAttackHead] 다음 턴에 대상이 가지고 있는 진동만큼 마비 부여
   źródło: Skills_Enemy.json :: dataList[id=9100802].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=9100804].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict Paralyze by target's Tremor next turn
   PL: [OnSucceedAttackHead] nakłada Paraliż w liczbie równej Drżeniu celu w następnej turze

419. [AI · desc] [OnSucceedAttack] 대상이 가지고 있는 진동만큼 진동 부여
   źródło: Skills_Enemy.json :: dataList[id=9100803].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9100804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Tremor by target's Tremor
   PL: [OnSucceedAttack] nakłada Drżenie w liczbie równej Drżeniu celu

420. [AI · desc] [OnSucceedAttack] 다시 붙여진 저주 부적만큼 파열 부여
   źródło: Skills_Enemy.json :: dataList[id=9100903].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Rupture by the amount of Reattached Curse Talisman on target
   PL: [OnSucceedAttack] nakłada Rozerwanie w liczbie równej liczbie Ponownie Przyklejonych Talizmanów Przekleństwa celu

421. [AI · desc] 파열이 가장 많은 대상 우선 공격
   źródło: Skills_Enemy.json :: dataList[id=9100903].levelList[level=1].desc
   EN: Targets the enemy with the most Rupture
   PL: priorytet: wrogowie z największą liczbą Rozerwania

422. [AI · desc] [OnSucceedAttackHead] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007701].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9007701].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9007801].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9007801].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9007901].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9007901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 3 Rupture
   PL: [OnSucceedAttackHead] Nakłada 3 Rozerwania

423. [AI · desc] [OnSucceedAttack] 다음 턴에 파열 횟수 2 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9007702].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9007802].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9007902].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Rupture Count next turn
   PL: [OnSucceedAttack] zwiększa Licznik Rozerwania o 2 w następnej turze

424. [AI · desc] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007703].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9007703].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9007703].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=9007803].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9007803].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9007803].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=9007903].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9007903].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9007903].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Rupture
   PL: [OnSucceedAttack] Nakłada 3 Rozerwania

425. [AI · desc] [OnSucceedAttack] 파열 횟수 5 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9007704].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9007804].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9007904].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9008003].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9008003].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9008103].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9008103].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +5 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 5

426. [AI · desc] [OnSucceedAttack] 다음 턴에 관통 취약 1 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9007802].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 1 Pierce Fragility next turn
   PL: [OnSucceedAttack] Nakłada w następnej turze 1 Wrażliwości na Przebicie

427. [AI · desc] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008001].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9008101].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Rupture
   PL: [OnSucceedAttack] Nakłada 5 Rozerwania

428. [AI · desc] [OnSucceedAttack] 파열 횟수 2 증가
   źródło: Skills_Enemy91-4.json :: dataList[id=9008002].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9008002].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9008002].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=9008102].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9008102].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9008102].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 2

429. [AI · desc] [OnSucceedAttack] 파열 10 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008004].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 10 Rupture
   PL: [OnSucceedAttack] nakłada 10 Rozerwania

430. [AI · desc] [CantIdentify]\n대상의 파열 위력 5 마다 피해량 +15%\n[EndSkill] 최대 체력의 8%만큼 본체 체력 감소
   źródło: Skills_Enemy91-4.json :: dataList[id=9008004].levelList[level=1].desc
   EN: [CantIdentify] \nDeal +15% damage per 5 Rupture on target\n[EndSkill] Lose HP by 8% of Max HP
   PL: [CantIdentify] \nzadaje +15% obrażeń za każde 5 Rozerwania celu\n[EndSkill] traci HP równe 8% Maks. HP

431. [AI · desc] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_Enemy91-4.json :: dataList[id=9008005].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9008005].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9008005].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=9008106].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9008106].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9008106].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] Nakłada 2 Rozerwania

432. [AI · desc] [CantIdentify]\n대상의 파열 위력 5마다 피해량 +15%
   źródło: Skills_Enemy91-4.json :: dataList[id=9008105].levelList[level=1].desc
   EN: [CantIdentify]\nDeal +15% damage per 5 Rupture on target
   PL: [CantIdentify]\nzadaje +15% obrażeń za każde 5 Rozerwania celu

433. [AI · desc] [OnSucceedAttackHead] 진동 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1010501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttackHead] Nakłada +2 Licznika Drżenia

434. [AI · desc] 이 스킬이 버려지면 자신의 진동 횟수 3 증가
   źródło: Skills_personality-01.json :: dataList[id=1010501].levelList[level=1].desc
   EN: If this Skill is Discarded, gain +3 [Vibration] Count
   PL: Jeżeli ta Umiejętność zostanie odrzucona, zyskuje +3 Licznika Drżenia

435. [AI · desc] [OnSucceedAttack] 진동 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1010501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1010501].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1010502].levelList[level=2].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada +2 Licznika Drżenia

436. [AI · desc] 이 스킬이 버려지면 자신의 진동 횟수 4 증가\n[WhenUse] 자신의 진동 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1010501].levelList[level=2].desc
   EN: If this Skill is Discarded, gain +4 [Vibration] Count\n[WhenUse] Gain +2 [Vibration] Count
   PL: Jeżeli ta Umiejętność zostanie odrzucona, zyskuje +4 Licznika Drżenia\n[WhenUse] Zyskuje +2 Licznika Drżenia

437. [AI · desc] 이 스킬이 버려지면 자신의 진동 횟수 4 증가\n[WhenUse] 자신의 진동 횟수 2 증가\n자신의 진동 횟수가 5 이상일 때 코인 위력 +1
   źródło: Skills_personality-01.json :: dataList[id=1010501].levelList[level=4].desc
   EN: If this Skill is Discarded, gain +4 [Vibration] Count\n[WhenUse] Gain +2 [Vibration] Count\nAt 5+ [Vibration] Count, gain Coin Power +1
   PL: Jeżeli ta Umiejętność zostanie odrzucona, zyskuje +4 Licznika Drżenia\n[WhenUse] Zyskuje +2 Licznika Drżenia\nPrzy 5+ Licznika Drżenia Moc Monet +1

438. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수가 5 이상일 때, 진동 폭발. 대상의 진동 횟수 2 감소
   źródło: Skills_personality-01.json :: dataList[id=1010502].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1010502].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1010502].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] At 5+ [Vibration] Count, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 2
   PL: [OnSucceedAttack] Przy 5+ Licznika Drżenia wywołuje Wybuch Drżenia; następnie zmniejsza Licznik Drżenia celu o 2

439. [AI · desc] 이 스킬이 버려지면 자신의 진동 횟수 3 증가\n[WhenUse] 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림
   źródło: Skills_personality-01.json :: dataList[id=1010502].levelList[level=1].desc
   EN: If this Skill is Discarded, gain +3 [Vibration] Count\n[WhenUse] Discard 1 Skill of the lowest rank in all of this unit's Skill Slots
   PL: Jeżeli ta Umiejętność zostanie odrzucona, zyskuje +3 Licznika Drżenia\n[WhenUse] Odrzuca 1 Umiejętność najniższej Rangi ze wszystkich swoich slotów

440. [AI · desc] 이 스킬이 버려지면 자신의 진동 횟수 4 증가\n[WhenUse] 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림
   źródło: Skills_personality-01.json :: dataList[id=1010502].levelList[level=2].desc ; dataList[id=1010502].levelList[level=4].desc
   EN: If this Skill is Discarded, gain +4 [Vibration] Count\n[WhenUse] Discard 1 Skill of the lowest rank in all of this unit's Skill Slots
   PL: Jeżeli ta Umiejętność zostanie odrzucona, zyskuje +4 Licznika Drżenia\n[WhenUse] Odrzuca 1 Umiejętność najniższej Rangi ze wszystkich swoich slotów

441. [AI · desc] [OnSucceedAttack] 진동 횟수 3 증가
   źródło: Skills_personality-01.json :: dataList[id=1010502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada +3 Licznika Drżenia

442. [AI · desc] [OnSucceedAttack] 진동 4 부여
   źródło: Skills_personality-01.json :: dataList[id=1010503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1010503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] Nakłada 4 Drżenia

443. [AI · desc] [OnSucceedAttack] 스킬 사용 시 진동 횟수를 소모했으면, 진동 폭발
   źródło: Skills_personality-01.json :: dataList[id=1010503].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1010503].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1010503].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1010503].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If the Skill consumed [Vibration] Count, trigger [VibrationExplosion]
   PL: [OnSucceedAttack] Jeżeli Umiejętność zużyła Licznik Drżenia, wywołuje Wybuch Drżenia

444. [AI · desc] [WhenUse] 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림.\n[WhenUse] 자신의 진동 횟수 10을 소모하여 코인 위력 +1
   źródło: Skills_personality-01.json :: dataList[id=1010503].levelList[level=3].desc
   EN: [WhenUse] Discard 1 Skill of the lowest rank in all of this unit's Skill Slots\n[WhenUse] Consume 10 [Vibration] Count on self to gain Coin Power +1
   PL: [WhenUse] Odrzuca 1 Umiejętność najniższej Rangi ze wszystkich swoich slotów.\n[WhenUse] Zużywa 10 Licznika Drżenia, by zyskać Moc Monet +1

445. [AI · desc] [WhenUse] 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림.\n[WhenUse] 자신의 진동 횟수 10을 소모하여 코인 위력 +2
   źródło: Skills_personality-01.json :: dataList[id=1010503].levelList[level=4].desc
   EN: [WhenUse] Discard 1 Skill of the lowest rank in all of this unit's Skill Slots\n[WhenUse] Consume 10 [Vibration] Count on self to gain Coin Power +2
   PL: [WhenUse] Odrzuca 1 Umiejętność najniższej Rangi ze wszystkich swoich slotów.\n[WhenUse] Zużywa 10 Licznika Drżenia, by zyskać Moc Monet +2

446. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1010601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1010601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1010601].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +2 [Charge] Count
   PL: [OnSucceedAttack] Zyskuje +2 Licznika Ładunku

447. [AI · desc] [WhenUse] 자신의 충전 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1010601].levelList[level=1].desc ; dataList[id=1010601].levelList[level=2].desc
   EN: [WhenUse] Gain +2 [Charge] Count
   PL: [WhenUse] Zyskuje +2 Licznika Ładunku

448. [AI · desc] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1010601].levelList[level=2].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 2 [Burst]
   PL: [OnSucceedAttackHead] Nakłada 2 Rozerwania

449. [AI · desc] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1010601].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] Nakłada 2 Rozerwania

450. [AI · desc] [WhenUse] 자신의 충전 횟수 2 증가\n충전 횟수가 10 이상이면, 코인 위력 +2
   źródło: Skills_personality-01.json :: dataList[id=1010601].levelList[level=4].desc
   EN: [WhenUse] Gain +2 [Charge] Count\nAt 10+ [Charge] Count, Coin Power +2
   PL: [WhenUse] Zyskuje +2 Licznika Ładunku\nPrzy 10+ Licznika Ładunku Moc Monet +2

451. [AI · desc] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_personality-01.json :: dataList[id=1010602].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1010602].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1010602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 [Burst]
   PL: [OnSucceedAttack] Nakłada 3 Rozerwania

452. [AI · desc] [WhenUse] 자신의 충전 횟수 5 증가
   źródło: Skills_personality-01.json :: dataList[id=1010602].levelList[level=1].desc
   EN: [WhenUse] Gain +5 [Charge] Count
   PL: [WhenUse] Zyskuje +5 Licznika Ładunku

453. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수가 10 이상이면, 파열 3 부여
   źródło: Skills_personality-01.json :: dataList[id=1010602].levelList[level=2].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] At 10+ [Charge] Count, inflict 3 [Burst]
   PL: [OnSucceedAttack] Przy 10+ Licznika Ładunku nakłada 3 Rozerwania

454. [AI · desc] [WhenUse] 자신의 충전 횟수 6 증가\n충전 횟수가 10 이상이면, 코인 위력 +1
   źródło: Skills_personality-01.json :: dataList[id=1010602].levelList[level=2].desc
   EN: [WhenUse] Gain +6 [Charge] Count\nAt 10+ [Charge] Count, Coin Power +1
   PL: [WhenUse] Zyskuje +6 Licznika Ładunku\nPrzy 10+ Licznika Ładunku Moc Monet +1

455. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수가 10 이상이면,  파열 3 부여, 파열 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1010602].levelList[level=4].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] At 10+ [Charge] Count, inflict 3 [Burst] and +2 [Burst] Count
   PL: [OnSucceedAttack] Przy 10+ Licznika Ładunku nakłada 3 Rozerwania i +2 Licznika Rozerwania

456. [AI · desc] [WhenUse] 자신의 충전 횟수 7 증가\n충전 횟수가 10 이상이면, 코인 위력 +1
   źródło: Skills_personality-01.json :: dataList[id=1010602].levelList[level=4].desc
   EN: [WhenUse] Gain +7 [Charge] Count\nAt 10+ [Charge] Count, Coin Power +1
   PL: [WhenUse] Zyskuje +7 Licznika Ładunku\nPrzy 10+ Licznika Ładunku Moc Monet +1

457. [AI · desc] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills_personality-01.json :: dataList[id=1010603].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1010603].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1010603].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1010603].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 [Burst]
   PL: [OnSucceedAttackHead] Nakłada 1 Rozerwania

458. [AI · desc] [OnSucceedAttack] 스킬 사용시 소모한 충전 횟수 5 당 파열 2 부여 (최대 6)
   źródło: Skills_personality-01.json :: dataList[id=1010603].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 [Burst] for every 5 [Charge] Count consumed by the Skill (max 6)
   PL: [OnSucceedAttack] Nakłada 2 Rozerwania za każde 5 Licznika Ładunku zużytego przez Umiejętność (maks. 6)

459. [AI · desc] [OnSucceedAttack] 스킬 사용시 충전 횟수를 15 소모하였으면, 차원 균열 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1010603].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1010603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If the Skill consumed 15 [Charge] Count upon use, inflict 2 [DimensionRift]
   PL: [OnSucceedAttack] Jeżeli Umiejętność zużyła przy użyciu 15 Licznika Ładunku, nakłada 2 Pęknięcia Wymiaru

460. [AI · desc] [WhenUse] 충전 횟수가 15 미만이면, 충전 횟수를 10 소모하여 코인 위력 +1\n[WhenUse] 충전 횟수를 15 소모하여 코인 위력 +2
   źródło: Skills_personality-01.json :: dataList[id=1010603].levelList[level=3].desc
   EN: [WhenUse] At less than 15 [Charge] Count, consume 10 [Charge] Count to gain Coin Power +1\n[WhenUse] Consume 15 [Charge] Count to gain Coin Power +2
   PL: [WhenUse] Przy mniej niż 15 Licznika Ładunku zużywa 10 Licznika Ładunku, by zyskać Moc Monet +1\n[WhenUse] Zużywa 15 Licznika Ładunku, by zyskać Moc Monet +2

461. [AI · desc] [OnSucceedAttack] 스킬 사용시 소모한 충전 횟수 5 당 파열 3 부여 (최대 9)
   źródło: Skills_personality-01.json :: dataList[id=1010603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 [Burst] for every 5 [Charge] Count consumed by the Skill (max 9)
   PL: [OnSucceedAttack] Nakłada 3 Rozerwania za każde 5 Licznika Ładunku zużytego przez Umiejętność (maks. 9)

462. [AI · desc] [WhenUse] 충전 횟수가 15 미만이면, 충전 횟수를 10 소모하여 코인 위력 +1\n[WhenUse] 충전 횟수를 15 소모하여 코인 위력 +2\n[BeforeAttack] 충전 횟수를 15 소모했다면, 파열 횟수 3 증가
   źródło: Skills_personality-01.json :: dataList[id=1010603].levelList[level=4].desc
   EN: [WhenUse] At less than 15 [Charge] Count, consume 10 [Charge] Count to gain Coin Power +1\n[WhenUse] Consume 15 [Charge] Count to gain Coin Power +2\n[BeforeAttack] If 15 [Charge] Count has been consumed, inflict +3 [Burst] Count
   PL: [WhenUse] Przy mniej niż 15 Licznika Ładunku zużywa 10 Licznika Ładunku, by zyskać Moc Monet +1\n[WhenUse] Zużywa 15 Licznika Ładunku, by zyskać Moc Monet +2\n[BeforeAttack] Jeżeli zużyto 15 Licznika Ładunku, nakłada +3 Licznika Rozerwania

463. [AI · desc] 충전 횟수 5당 기본 위력 +1 (최대 2)
   źródło: Skills_personality-01.json :: dataList[id=1010604].levelList[level=1].desc
   EN: Base Power +1 for every 5 [Charge] Count (max 2)
   PL: Moc Bazowa +1 za każde 5 Licznika Ładunku (maks. 2)

464. [AI · desc] 충전 횟수 5당 기본 위력 +1 (최대 2)\n[OnSucceedEvade] 다음 턴에 처음으로 스킬로 부여하는 파열 +1 (턴 당 최대 증가량 : 3)
   źródło: Skills_personality-01.json :: dataList[id=1010604].levelList[level=4].desc
   EN: Base Power +1 for every 5 [Charge] Count (max 2)\n[OnSucceedEvade] Next turn, when inflicting [Burst] with a Skill for the first time, inflict +1 more [Burst] (max +3 per turn)
   PL: Moc Bazowa +1 za każde 5 Licznika Ładunku (maks. 2)\n[OnSucceedEvade] W następnej turze, gdy Umiejętność po raz pierwszy nadaje Rozerwanie, nadaje o 1 więcej Rozerwania (maks. +3 na turę)

465. [AI · desc] 메인 타겟이 아군이면, 아래 효과가 적용됨\n- 이 공격에 한해 관통 속성 내성을 취약으로 변경함
   źródło: Skills_personality-01.json :: dataList[id=1011303].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1011303].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: If the main target is an ally, activate the following effects:\n- The main target's Pierce Resistance becomes Fatal against this attack
   PL: Jeżeli głównym celem jest sojusznik, aktywują się następujące efekty:\n- Odporność głównego celu na Przebicie staje się Zabójcza dla tego ataku

466. [AI · desc] (75-[KarmaOfIndexAlly]/2)% 확률로 타격 무기가 등장\n- 타격 무기 코인 피해량 +10%\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +15%\n[WhenUse] ([UnlockBuff_Base] 단계-1)만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=1].desc
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Blunt weapon\n- Coins using Blunt weapons deal +10% damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +15% damage\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage - 1) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain +1 [Breath] Count
   PL: (75-[KarmaOfIndexAlly]/2)% szans na pojawienie się broni obuchowej\n- Monety broni obuchowej zadają +10% obrażeń\nJeżeli ta Umiejętność jest oznaczona [IndexPrescriptTargetMarkToEnemy], zadaje +15% obrażeń\n[WhenUse] Zamienia w [SuperCoin] tyle monet, ile wynosi ([UnlockBuff_Base] stopień - 1), zaczynając od ostatniej\n[WhenUse] Zyskuje +1 Licznika [Breath]

467. [AI · desc] (75-[KarmaOfIndexAlly]/2)% 확률로 타격 무기가 등장\n- 타격 무기 코인 피해량 +10%\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 피해량 +15%\n<style="highlight">자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] ([UnlockBuff_Base] 단계-1)만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=2].desc
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Blunt weapon\n- Coins using Blunt weapons deal +10% damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], deal +15% damage\n<style="highlight">At 6+ ([Breath] on self + [Sinking] on target), Coin Power +1</style>\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage - 1) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain +<style="highlight">2</style> [Breath] Count
   PL: (75-[KarmaOfIndexAlly]/2)% szans na pojawienie się broni obuchowej\n- Monety broni obuchowej zadają +10% obrażeń\nJeżeli ta Umiejętność jest oznaczona [IndexPrescriptTargetMarkToEnemy], zadaje +15% obrażeń\n<style="highlight">Przy 6+ sumy [Breath] tej jednostki i [Sinking] celu, Moc Monet +1</style>\n[WhenUse] Zamienia w [SuperCoin] tyle monet, ile wynosi ([UnlockBuff_Base] stopień - 1), zaczynając od ostatniej\n[WhenUse] Zyskuje +<style="highlight">2</style> Licznika [Breath]

468. [AI · desc] (75-[KarmaOfIndexAlly]/2)% 확률로 타격 무기가 등장\n- 타격 무기 코인 피해량 <style="highlight">+15%</style>\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, <style="highlight">합 위력 +1</style>, 피해량 <style="highlight">+20%</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] ([UnlockBuff_Base] 단계-1)만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] 자신의 [Breath] 횟수 2 증가
   źródło: Skills_personality-01.json :: dataList[id=1011501].levelList[level=4].desc
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Blunt weapon\n- Coins using Blunt weapons deal <style="highlight">+15%</style> damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], <style="highlight">Clash Power +1</style> and deal <style="highlight">+20%</style> damage\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage - 1) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain + 2 [Breath] Count
   PL: (75-[KarmaOfIndexAlly]/2)% szans na pojawienie się broni obuchowej\n- Monety broni obuchowej zadają <style="highlight">+15%</style> obrażeń\nJeżeli ta Umiejętność jest oznaczona [IndexPrescriptTargetMarkToEnemy], <style="highlight">Moc Starcia +1</style> i zadaje <style="highlight">+20%</style> obrażeń\n<style="highlight">Moc Monet +1 za każde 6 sumy [Breath] tej jednostki i [Sinking] celu (maks. 2)</style>\n[WhenUse] Zamienia w [SuperCoin] tyle monet, ile wynosi ([UnlockBuff_Base] stopień - 1), zaczynając od ostatniej\n[WhenUse] Zyskuje + 2 Licznika [Breath]

469. [AI · desc] (75-[KarmaOfIndexAlly]/2)% 확률로 관통 무기가 등장\n- 관통 무기 코인 피해량 +10%\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 합 위력 +1\n[WhenUse] [UnlockBuff_Base] 단계만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=1].desc
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Pierce weapon\n- Coins using Pierce weapons deal +10% damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], Clash Power +1\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain 3 [Breath]
   PL: (75-[KarmaOfIndexAlly]/2)% szans na pojawienie się broni przebijającej\n- Monety broni przebijającej zadają +10% obrażeń\nJeżeli ta Umiejętność jest oznaczona [IndexPrescriptTargetMarkToEnemy], Moc Starcia +1\n[WhenUse] Zamienia w [SuperCoin] tyle monet, ile wynosi [UnlockBuff_Base] stopień, zaczynając od ostatniej\n[WhenUse] Zyskuje 3 [Breath]

470. [AI · desc] (75-[KarmaOfIndexAlly]/2)% 확률로 관통 무기가 등장\n- 관통 무기 코인 피해량 +10%\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, 합 위력 +1\n<style="highlight">자신의 [Breath]과 대상의 [Sinking]의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [UnlockBuff_Base] 단계만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=2].desc
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Pierce weapon\n- Coins using Pierce weapons deal +10% damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], Clash Power +1\n<style="highlight">At 6+ ([Breath] on self + [Sinking] on target), Coin Power +1</style>\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain 3 [Breath]
   PL: (75-[KarmaOfIndexAlly]/2)% szans na pojawienie się broni przebijającej\n- Monety broni przebijającej zadają +10% obrażeń\nJeżeli ta Umiejętność jest oznaczona [IndexPrescriptTargetMarkToEnemy], Moc Starcia +1\n<style="highlight">Przy 6+ sumy [Breath] tej jednostki i [Sinking] celu, Moc Monet +1</style>\n[WhenUse] Zamienia w [SuperCoin] tyle monet, ile wynosi [UnlockBuff_Base] stopień, zaczynając od ostatniej\n[WhenUse] Zyskuje 3 [Breath]

471. [AI · desc] (75-[KarmaOfIndexAlly]/2)% 확률로 관통 무기가 등장\n- 관통 무기 코인 피해량 <style="highlight">+15%</style>\n이 스킬에 [IndexPrescriptTargetMarkToEnemy]이 새겨졌으면, <style="highlight">최종 위력 +1</style>\n자신의 [Breath]과 대상의 [Sinking]의 합 <style="highlight">6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] [UnlockBuff_Base] 단계만큼 마지막 코인부터 [SuperCoin]으로 변경됨\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-01.json :: dataList[id=1011502].levelList[level=4].desc
   EN: (75 - ([KarmaOfIndexAlly] / 2))% chance to produce a Pierce weapon\n- Coins using Pierce weapons deal <style="highlight">+15%</style> damage\nIf this Skill is marked with [IndexPrescriptTargetMarkToEnemy], <style="highlight">Final Power +1</style>\n<style="highlight">Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)</style>\n[WhenUse] Convert Coins equal to ([UnlockBuff_Base] stage) into [SuperCoin]s, beginning with the final Coin\n[WhenUse] Gain 3 [Breath]
   PL: (75-[KarmaOfIndexAlly]/2)% szans na pojawienie się broni przebijającej\n- Monety broni przebijającej zadają <style="highlight">+15%</style> obrażeń\nJeżeli ta Umiejętność jest oznaczona [IndexPrescriptTargetMarkToEnemy], <style="highlight">Moc Końcowa +1</style>\n<style="highlight">Moc Monet +1 za każde 6 sumy [Breath] tej jednostki i [Sinking] celu (maks. 2)</style>\n[WhenUse] Zamienia w [SuperCoin] tyle monet, ile wynosi [UnlockBuff_Base] stopień, zaczynając od ostatniej\n[WhenUse] Zyskuje 3 [Breath]

472. [AI · desc] [OnSucceedAttack] 이 코인 최종 피해량의 ([MoodooJoesu] x 4)%만큼 타격 피해 (최대 16%, 소수점 버림)
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=3].coinlist[#0].coindescs[#4].desc
   EN: [OnSucceedAttack] Deal Blunt damage equal to ([MoodooJoesu] x 4)% of this Coin's final damage (max 16%; rounded down)
   PL: [OnSucceedAttack] Zadaje obrażenia Uderzeniem równe ([MoodooJoesu] × 4)% ostatecznych obrażeń tej monety (maks. 16%; zaokrąglone w dół)

473. [AI · desc] [OnSucceedAttack] 이 코인 최종 피해량의 ([MoodooJoesu] x <style="highlight">5</style>)%만큼 타격 피해 (최대 <style="highlight">20%</style>, 소수점 버림)
   źródło: Skills_personality-01.json :: dataList[id=1011705].levelList[level=4].coinlist[#0].coindescs[#4].desc
   EN: [OnSucceedAttack] Deal Blunt damage equal to ([MoodooJoesu] x <style="highlight">5</style>)% of this Coin's final damage (max <style="highlight">20%</style>; rounded down)
   PL: [OnSucceedAttack] Zadaje obrażenia Uderzeniem równe ([MoodooJoesu] × <style="highlight">5</style>)% ostatecznych obrażeń tej monety (maks. <style="highlight">20%</style>; zaokrąglone w dół)

474. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수 3 증가
   źródło: Skills_personality-02.json :: dataList[id=1020701].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1020701].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1020701].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +3 [Vibration] Count
   PL: [OnSucceedAttack] Zwiększa własny Licznik Drżenia o 3

475. [AI · desc] [OnSucceedAttack] 진동 횟수 2 증가
   źródło: Skills_personality-02.json :: dataList[id=1020701].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada +2 Licznika Drżenia

476. [AI · desc] [WhenUse] 자신의 진동 횟수 3 증가
   źródło: Skills_personality-02.json :: dataList[id=1020701].levelList[level=1].desc ; dataList[id=1020701].levelList[level=2].desc ; dataList[id=1020704].levelList[level=1].desc
   EN: [WhenUse] Gain +3 [Vibration] Count
   PL: [WhenUse] Zwiększa własny Licznik Drżenia o 3

477. [AI · desc] [OnSucceedAttack] 진동 횟수 3 증가
   źródło: Skills_personality-02.json :: dataList[id=1020701].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1020701].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] Nakłada +3 Licznika Drżenia

478. [AI · desc] [WhenUse] 자신의 진동 횟수 3 증가\n[DefeatDuel] 자신의 진동 횟수 3 증가
   źródło: Skills_personality-02.json :: dataList[id=1020701].levelList[level=4].desc
   EN: [WhenUse] Gain +3 [Vibration] Count\n[DefeatDuel] Gain +3 [Vibration] Count
   PL: [WhenUse] Zwiększa własny Licznik Drżenia o 3\n[DefeatDuel] Zwiększa własny Licznik Drżenia o 3

479. [AI · desc] [OnSucceedAttack] 진동 4 부여
   źródło: Skills_personality-02.json :: dataList[id=1020702].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] Nakłada 4 Drżenia

480. [AI · desc] [WhenUse] 자신의 진동 횟수 4 증가
   źródło: Skills_personality-02.json :: dataList[id=1020702].levelList[level=1].desc
   EN: [WhenUse] Gain +4 [Vibration] Count
   PL: [WhenUse] Zwiększa własny Licznik Drżenia o 4

481. [AI · desc] [OnSucceedAttackHead] 자신의 진동 횟수 1 증가
   źródło: Skills_personality-02.json :: dataList[id=1020702].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1020702].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Gain +1 [Vibration] Count
   PL: [OnSucceedAttackHead] Zwiększa własny Licznik Drżenia o 1

482. [AI · desc] [OnSucceedAttack] 진동 5 부여
   źródło: Skills_personality-02.json :: dataList[id=1020702].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1020702].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] Nakłada 5 Drżenia

483. [AI · desc] [StartBattle] 자신의 진동 횟수 5를 소모하여 이 스킬의 공격 가중치 +1\n[WhenUse] 자신의 진동 횟수 4 증가
   źródło: Skills_personality-02.json :: dataList[id=1020702].levelList[level=2].desc ; dataList[id=1020702].levelList[level=4].desc
   EN: [StartBattle] Consume 5 [Vibration] Count on self and gain +1 Atk Weight for this Skill\n[WhenUse] Gain +4 [Vibration] Count
   PL: [StartBattle] Zużywa 5 własnego Licznika Drżenia, aby zwiększyć wagę ataku tej Umiejętności o 1\n[WhenUse] Zwiększa własny Licznik Drżenia o 4

484. [AI · desc] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 최종 흐트러짐 손상의 20%만큼 분노 피해를 줌.(최대 13)
   źródło: Skills_personality-02.json :: dataList[id=1020703].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1020703].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion],\nthen deal Wrath damage equal to 20% of the final Stagger Threshold raised by [VibrationExplosion] (max 13)
   PL: [OnSucceedAttack] Wybuch Drżenia\nPrzy Wybuchu Drżenia zadaje obrażenia Gniewu równe 20% końcowego podniesienia Progu Przełamania (maks. 13)

485. [AI · desc] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 최종 흐트러짐 손상의 20%만큼 분노 피해를 줌.(최대 13)\n진동 횟수 3 감소
   źródło: Skills_personality-02.json :: dataList[id=1020703].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion],\nthen deal Wrath damage equal to 20% of the final Stagger Threshold raised by [VibrationExplosion] (max 13)\nReduce [Vibration] Count by 3
   PL: [OnSucceedAttack] Wybuch Drżenia\nPrzy Wybuchu Drżenia zadaje obrażenia Gniewu równe 20% końcowego podniesienia Progu Przełamania (maks. 13)\nZmniejsza Licznik Drżenia o 3

486. [AI · desc] [StartBattle] 자신의 진동 횟수 5를 소모하여 이 스킬의 공격 가중치 +1 (최대 +2)\n[DefeatDuel] 정신력 20 감소\n대상이 보유한 부정적인 효과 1개당 피해량이 3% 증가(최대 15%)\n[EnemyKill] 자신의 진동 횟수 2 증가
   źródło: Skills_personality-02.json :: dataList[id=1020703].levelList[level=3].desc
   EN: [StartBattle] Consume 5 [Vibration] Count on self and gain +1 Atk Weight for this Skill (max +2)\n[DefeatDuel] Lose 20 SP\nDeal +3% damage for every type of negative effect on target (max 15%)\n[EnemyKill] Gain +2 [Vibration] Count
   PL: [StartBattle] Zużywa 5 własnego Licznika Drżenia, aby zwiększyć wagę ataku tej Umiejętności o 1 (maks. +2)\n[DefeatDuel] Traci 20 Poczytalności\nZadaje +3% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 15%)\n[EnemyKill] Zwiększa własny Licznik Drżenia o 2

487. [AI · desc] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 최종 흐트러짐 손상의 30%만큼 분노 피해를 줌.(최대 20)
   źródło: Skills_personality-02.json :: dataList[id=1020703].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1020703].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion],\nthen deal Wrath damage equal to 30% of the final Stagger Threshold raised by [VibrationExplosion] (max 20)
   PL: [OnSucceedAttack] Wybuch Drżenia\nPrzy Wybuchu Drżenia zadaje obrażenia Gniewu równe 30% końcowego podniesienia Progu Przełamania (maks. 20)

488. [AI · desc] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 최종 흐트러짐 손상의 30%만큼 분노 피해를 줌.(최대 20)\n진동 횟수 3 감소
   źródło: Skills_personality-02.json :: dataList[id=1020703].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion],\nthen deal Wrath damage equal to 30% of the final Stagger Threshold raised by [VibrationExplosion] (max 20)\nReduce [Vibration] Count by 3
   PL: [OnSucceedAttack] Wybuch Drżenia\nPrzy Wybuchu Drżenia zadaje obrażenia Gniewu równe 30% końcowego podniesienia Progu Przełamania (maks. 20)\nZmniejsza Licznik Drżenia o 3

489. [AI · desc] [StartBattle] 자신의 진동 횟수 5를 소모하여 이 스킬의 공격 가중치 +1 (최대 +2)\n[DefeatDuel] 정신력 20 감소\n대상이 보유한 부정적인 효과 1개당 피해량이 6% 증가(최대 30%)\n[EnemyKill] 자신의 진동 횟수 2 증가
   źródło: Skills_personality-02.json :: dataList[id=1020703].levelList[level=4].desc
   EN: [StartBattle] Consume 5 [Vibration] Count on self and gain +1 Atk Weight for this Skill (max +2)\n[DefeatDuel] Lose 20 SP\nDeal +6% damage for every type of negative effect on target (max 30%)\n[EnemyKill] Gain +2 [Vibration] Count
   PL: [StartBattle] Zużywa 5 własnego Licznika Drżenia, aby zwiększyć wagę ataku tej Umiejętności o 1 (maks. +2)\n[DefeatDuel] Traci 20 Poczytalności\nZadaje +6% obrażeń za każdy 1 rodzaj negatywnych efektów na celu (maks. 30%)\n[EnemyKill] Zwiększa własny Licznik Drżenia o 2

490. [AI · desc] [WhenUse] 자신의 진동 횟수 6 증가
   źródło: Skills_personality-02.json :: dataList[id=1020704].levelList[level=4].desc
   EN: [WhenUse] Gain +6 [Vibration] Count
   PL: [WhenUse] Zwiększa własny Licznik Drżenia o 6

491. [AI · desc] [CanDuelGuard]\n[IronMaidenPersonality] 전용 스킬\n[WinDuel] 공격자의 [Laceration] 횟수 1 증가 (턴당 최대 2회)\n[WinDuel] 공격자에게 공격자의 [Laceration] 위력만큼 관통 피해를 입힘 (최대 피해 20)
   źródło: Skills_personality-02.json :: dataList[id=1021504].levelList[level=1].desc
   EN: [CanDuelGuard]\n[IronMaidenPersonality] exclusive Skill\n[WinDuel] Inflict +1 [Laceration] Count on the attacker (2 times per turn)\n[WinDuel] Deal Pierce damage equal to [Laceration] Potency on the attacker (max damage: 20)
   PL: [CanDuelGuard]\nUmiejętność wyłącznie dla [IronMaidenPersonality]\n[WinDuel] Zwiększa Licznik [Laceration] atakującego o 1 (maks. 2 razy na turę)\n[WinDuel] Zadaje atakującemu obrażenia Przebicia równe jego Mocy [Laceration] (maks. 20 obrażeń)

492. [AI · desc] [CanDuelGuard]\n[IronMaidenPersonality] 전용 스킬\n[WinDuel] 공격자의 [Laceration] 횟수 2 증가 (턴당 최대 2회)\n[WinDuel] 공격자에게 <style="highlight">(공격자의 [Laceration] 위력 x 2)</style>만큼 관통 피해를 입힘 (최대 피해 <style="highlight">30</style>)
   źródło: Skills_personality-02.json :: dataList[id=1021504].levelList[level=4].desc
   EN: [CanDuelGuard]\n[IronMaidenPersonality] exclusive Skill\n[WinDuel] Inflict +2 [Laceration] Count on the attacker (2 times per turn)\n[WinDuel] Deal Pierce damage equal to <style="highlight">([Laceration] Potency on the attacker x 2)</style> (max damage: <style="highlight">30</style>)
   PL: [CanDuelGuard]\nUmiejętność wyłącznie dla [IronMaidenPersonality]\n[WinDuel] Zwiększa Licznik [Laceration] atakującego o 2 (maks. 2 razy na turę)\n[WinDuel] Zadaje atakującemu obrażenia Przebicia równe <style="highlight">(Moc [Laceration] atakującego x 2)</style> (maks. <style="highlight">30</style> obrażeń)

493. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. 대상의 진동 횟수 1 감소 (스킬당 2회)
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1021607].levelList[level=3].coinlist[#2].coindescs[#2].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (2 times per Skill)
   PL: [OnSucceedAttack] [VibrationExplosion]. Zmniejsza Licznik Drżenia celu o 1 (2 razy na Umiejętność)

494. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. 대상의 진동 횟수 1 감소 (스킬당 <style="highlight">3</style>회)
   źródło: Skills_personality-02.json :: dataList[id=1021606].levelList[level=4].coinlist[#2].coindescs[#3].desc ; dataList[id=1021607].levelList[level=4].coinlist[#2].coindescs[#3].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1 (<style="highlight">3</style> times per Skill)
   PL: [OnSucceedAttack] [VibrationExplosion]. Zmniejsza Licznik Drżenia celu o 1 (<style="highlight">3</style> razy na Umiejętność)

495. [AI · desc] 피해량 +(40/대상의 관통 내성)% (최대 80%, 소수점 버림)
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#2].desc
   EN: Deal +(40 / target's Pierce Resist.)% damage (max 80%; rounded down)
   PL: Zadaje +(40 / odporność celu na Przebicie)% obrażeń (maks. 80%, zaokrąglone w dół)

496. [AI · summary] 대상의 관통 내성이 낮을수록 피해량이 증가
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#2].summary ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#2].summary
   EN: Deal more damage the lower the target's Pierce Resist. is
   PL: Zadaje więcej obrażeń im niższa jest odporność celu na Przebicie

497. [AI · desc] [OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [WedgeMarkGreen] x 7)%만큼 관통 피해 (최대 56%)
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#6].desc ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#6].desc
   EN: [OnSucceedAttack] Deal Pierce damage equal to ([WedgeMarkGreen] on target x 7)% of this Coin's final damage (max 56%)
   PL: [OnSucceedAttack] Zadaje obrażenia Przebicia równe ([WedgeMarkGreen] celu x 7)% końcowych obrażeń tej monety (maks. 56%)

498. [AI · summary] [OnSucceedAttack] 대상의 [WedgeMarkGreen]에 비례하여 관통 피해
   źródło: Skills_personality-03.json :: dataList[id=1031605].levelList[level=3].coinlist[#2].coindescs[#6].summary ; dataList[id=1031605].levelList[level=4].coinlist[#2].coindescs[#6].summary
   EN: [OnSucceedAttack] Deal Pierce damage based on [WedgeMarkGreen] on target
   PL: [OnSucceedAttack] Zadaje obrażenia Przebicia proporcjonalnie do [WedgeMarkGreen] celu

499. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1040501].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1040501].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1040501].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1040501].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1040501].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1040501].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +2 Charge Count
   PL: [OnSucceedAttack] Zyskuje +2 Licznika Ładunku

500. [AI · desc] 충전 횟수가 10 이상이면, 피해량 +10%
   źródło: Skills_personality-04.json :: dataList[id=1040501].levelList[level=2].desc
   EN: At 10+ Charge Count, deal +10% damage
   PL: Przy 10+ Licznikach Ładunku zadaje +10% obrażeń

501. [AI · desc] 충전 횟수가 10 이상이면, 피해량 +10%\n충전 횟수가 15 이상이면, 추가로 피해량 +10%
   źródło: Skills_personality-04.json :: dataList[id=1040501].levelList[level=4].desc
   EN: At 10+ Charge Count, deal +10% damage\nAt 15+ Charge Count, deal additional +10% damage
   PL: Przy 10+ Licznikach Ładunku zadaje +10% obrażeń\nPrzy 15+ Licznikach Ładunku zadaje dodatkowo +10% obrażeń

502. [AI · desc] [OnSucceedAttackHead] 충전 횟수가 10 이상이면, 참격 취약 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1040502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] At 10+ Charge Count, inflict 1 Slash Fragility
   PL: [OnSucceedAttackHead] Przy 10+ Licznikach Ładunku nakłada 1 Wrażliwości na Cięcie

503. [AI · desc] [WhenUse] 자신의 충전 횟수 5 증가
   źródło: Skills_personality-04.json :: dataList[id=1040502].levelList[level=1].desc
   EN: [WhenUse] Gain +5 Charge Count
   PL: [WhenUse] Zyskuje +5 Licznika Ładunku

504. [AI · desc] [OnSucceedAttack] 충전 횟수가 10 이상이면, 참격 취약 1 부여
   źródło: Skills_personality-04.json :: dataList[id=1040502].levelList[level=2].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] At 10+ Charge Count, inflict 1 Slash Fragility
   PL: [OnSucceedAttack] Przy 10+ Licznikach Ładunku nakłada 1 Wrażliwości na Cięcie

505. [AI · desc] [WhenUse] 자신의 충전 횟수 6 증가\n충전 횟수가 10 이상이면, 코인 위력 +1
   źródło: Skills_personality-04.json :: dataList[id=1040502].levelList[level=2].desc
   EN: [WhenUse] Gain +6 Charge Count\nAt 10+ Charge Count, gain +1 Coin Power
   PL: [WhenUse] Zyskuje +6 Licznika Ładunku\nPrzy 10+ Licznika Ładunku Moc Monet +1

506. [AI · desc] [OnSucceedAttack] 충전 횟수가 10 이상이면, 참격 취약 2 부여
   źródło: Skills_personality-04.json :: dataList[id=1040502].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] At 10+ Charge Count, inflict 2 Slash Fragility
   PL: [OnSucceedAttack] Przy 10+ Licznikach Ładunku nakłada 2 Wrażliwości na Cięcie

507. [AI · desc] [WhenUse] 자신의 충전 횟수 7 증가\n충전 횟수가 10 이상이면, 코인 위력 +1\n충전 횟수가 15 이상이면, 추가로 코인 위력 +1
   źródło: Skills_personality-04.json :: dataList[id=1040502].levelList[level=4].desc
   EN: [WhenUse] Gain +7 Charge Count\nAt 10+ Charge Count, gain +1 Coin Power\nAt 15+ Charge Count, gain additional +1 Coin Power
   PL: [WhenUse] Zyskuje +7 Licznika Ładunku\nPrzy 10+ Licznikach Ładunku Moc Monet +1\nPrzy 15+ Licznikach Ładunku dodatkowo Moc Monet +1

508. [AI · desc] [EnemyKill] 스킬 사용시 충전 횟수를 15 소모했다면, 자신과 자신을 제외한 무작위 아군 1명에게 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">충전 역장</color></link></u> 5 부여
   źródło: Skills_personality-04.json :: dataList[id=1040503].levelList[level=3].coinlist[#3].coindescs[#0].desc
   EN: [EnemyKill] If the skill consumed 15 Charge Count upon use, apply 5 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Charge Barrier</color></link></u> to self and 1 other ally
   PL: [EnemyKill] Jeżeli Umiejętność zużyła przy użyciu 15 Licznika Ładunku, nakłada 5 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Barier Ładunku</link></u></color> na siebie i 1 losowego sojusznika

509. [AI · desc] [WhenUse] 충전 횟수가 7 이상, 15 미만이면,\n보유한 충전 횟수를 전부 소모하고,\n최대 체력의 3 x (15 - 소모한 충전 횟수)%만큼 체력을 소모하여 코인 위력 +3\n[WhenUse] 충전 횟수를 15 소모하여 코인 위력 +3
   źródło: Skills_personality-04.json :: dataList[id=1040503].levelList[level=3].desc
   EN: [WhenUse] At 7~14 Charge Count\nConsume all Charge Count,\nAnd consume 3 x (15 - Charge Count Consumed)% HP to gain +3 Coin Power\n[WhenUse] Consume 15 Charge Count to gain +3 Coin Power
   PL: [WhenUse] Przy 7–14 Licznikach Ładunku\nzużywa całe posiadany Ładunek,\npo czym zużywa HP równe 3 x (15 - zużyty Ładunek)% Maks. HP, aby zyskać Moc Monet +3\n[WhenUse] Zużywa 15 Licznika Ładunku, aby zyskać Moc Monet +3

510. [AI · desc] [EnemyKill] 스킬 사용시 충전 횟수를 15 소모했다면, 자신과 자신을 제외한 무작위 아군 1명에게 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">충전 역장</color></link></u> 7 부여
   źródło: Skills_personality-04.json :: dataList[id=1040503].levelList[level=4].coinlist[#3].coindescs[#0].desc
   EN: [EnemyKill] If the skill consumed 15 Charge Count upon use, apply 7 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Charge Barrier</color></link></u> to self and 1 other ally
   PL: [EnemyKill] Jeżeli Umiejętność zużyła przy użyciu 15 Licznika Ładunku, nakłada 7 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Barier Ładunku</link></u></color> na siebie i 1 losowego sojusznika

511. [AI · desc] [WhenUse] 충전 횟수가 7 이상, 15 미만이면,\n보유한 충전 횟수를 전부 소모하고,\n최대 체력의 3 x (15 - 소모한 충전 횟수)%만큼 체력을 소모하여 코인 위력 +5\n[WhenUse] 충전 횟수를 15 소모하여 코인 위력 +5
   źródło: Skills_personality-04.json :: dataList[id=1040503].levelList[level=4].desc
   EN: [WhenUse] At 7~14 Charge Count\nConsume all Charge Count,\nAnd consume 3 x (15 - Charge Count Consumed)% HP to gain +5 Coin Power\n[WhenUse] Consume 15 Charge Count to gain +5 Coin Power
   PL: [WhenUse] Przy 7–14 Licznikach Ładunku\nzużywa całe posiadany Ładunek,\npo czym zużywa HP równe 3 x (15 - zużyty Ładunek)% Maks. HP, aby zyskać Moc Monet +5\n[WhenUse] Zużywa 15 Licznika Ładunku, aby zyskać Moc Monet +5

512. [AI · desc] 충전 횟수 5당 기본 위력 +1 (최대 2)
   źródło: Skills_personality-04.json :: dataList[id=1040504].levelList[level=1].desc
   EN: Base Power +1 per 5 Charge Count (max 2)
   PL: Moc Bazowa +1 za każde 5 Licznika Ładunku (maks. 2)

513. [AI · desc] 충전 횟수 5당 기본 위력 +1 (최대 3)
   źródło: Skills_personality-04.json :: dataList[id=1040504].levelList[level=4].desc
   EN: Base Power +1 per 5 Charge Count (max 3)
   PL: Moc Bazowa +1 za każde 5 Licznika Ładunku (maks. 3)

514. [AI · desc] [CriticalOnSucceedAttack] 진동, 파열 의 위력과 횟수가 2배로 부여됨
   źródło: Skills_personality-04.json :: dataList[id=1040603].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1040603].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [CriticalOnSucceedAttack] Double the application of Tremor & Rupture Potency and Count
   PL: [CriticalOnSucceedAttack] Podwaja nakładane Mocy i Liczników Drżenia oraz Rozerwania (x 2)

515. [AI · desc] [OnSucceedAttack] 진동 3 부여, 진동 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1040603].levelList[level=3].coinlist[#2].coindescs[#2].desc
   EN: [OnSucceedAttack] Inflict 3 Tremor and +1 Tremor Count
   PL: [OnSucceedAttack] Nakłada 3 Drżenia i zwiększa Licznik Drżenia o 1

516. [AI · desc] [OnSucceedAttack] 파열 3 부여, 파열 횟수 1 증가
   źródło: Skills_personality-04.json :: dataList[id=1040603].levelList[level=3].coinlist[#2].coindescs[#3].desc
   EN: [OnSucceedAttack] Inflict 3 Rupture and +1 Rupture Count
   PL: [OnSucceedAttack] Nakłada 3 Rozerwania i zwiększa Licznik Rozerwania o 1

517. [AI · desc] [OnSucceedAttackHead] 진동 폭발
   źródło: Skills_personality-04.json :: dataList[id=1040603].levelList[level=3].coinlist[#2].coindescs[#4].desc
   EN: [OnSucceedAttackHead] Trigger Tremor Burst
   PL: [OnSucceedAttackHead] Wybuch Drżenia

518. [AI · desc] [OnSucceedAttack] 진동 4 부여, 진동 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1040603].levelList[level=4].coinlist[#2].coindescs[#2].desc
   EN: [OnSucceedAttack] Inflict 4 Tremor and +2 Tremor Count
   PL: [OnSucceedAttack] Nakłada 4 Drżenia i zwiększa Licznik Drżenia o 2

519. [AI · desc] [OnSucceedAttack] 파열 4 부여, 파열 횟수 2 증가
   źródło: Skills_personality-04.json :: dataList[id=1040603].levelList[level=4].coinlist[#2].coindescs[#3].desc
   EN: [OnSucceedAttack] Inflict 4 Rupture and +2 Rupture Count
   PL: [OnSucceedAttack] Nakłada 4 Rozerwania i zwiększa Licznik Rozerwania o 2

520. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_personality-04.json :: dataList[id=1040603].levelList[level=4].coinlist[#2].coindescs[#4].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wybuch Drżenia

521. [AI · desc] [OnSucceedAttack] 이 코인 최종 피해량의 10%만큼 관통 피해
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=3].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttack] Deal Pierce damage equal to 10% of this Coin's final damage
   PL: [OnSucceedAttack] Zadaje obrażenia Przebicia równe 10% końcowych obrażeń tej monety

522. [AI · desc] <style="highlight">[OnSucceedAttack] 이 코인 최종 피해량의 10%만큼 관통 피해</style>
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: <style="highlight">[OnSucceedAttack] Deal Pierce damage equal to 10% of this Coin's final damage</style>
   PL: <style="highlight">[OnSucceedAttack] Zadaje obrażenia Przebicia równe 10% końcowych obrażeń tej monety</style>

523. [AI · desc] [OnSucceedAttack] 이 코인 최종 피해량의 <style="highlight">15%</style>만큼 관통 피해
   źródło: Skills_personality-04.json :: dataList[id=1041605].levelList[level=4].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttack] Deal Pierce damage equal to <style="highlight">15</style>% of this Coin's final damage
   PL: [OnSucceedAttack] Zadaje obrażenia Przebicia równe <style="highlight">15</style>% końcowych obrażeń tej monety

524. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 1 증가
   źródło: Skills_personality-06.json :: dataList[id=1060601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1060601].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1060601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1060601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1060601].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1060601].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +1 Charge Count
   PL: [OnSucceedAttack] Zwiększa własny Licznik Ładunku o 1

525. [AI · desc] [WhenUse] 자신의 충전 횟수 2 증가
   źródło: Skills_personality-06.json :: dataList[id=1060601].levelList[level=1].desc
   EN: [WhenUse] Gain +2 Charge Count
   PL: [WhenUse] Zyskuje +2 Licznika Ładunku

526. [AI · desc] [WhenUse] 자신의 충전 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1060601].levelList[level=2].desc
   EN: [WhenUse] Gain +3 Charge Count
   PL: [WhenUse] Zwiększa własny Licznik Ładunku o 3

527. [AI · desc] [WhenUse] 자신의 충전 횟수 4 증가
   źródło: Skills_personality-06.json :: dataList[id=1060601].levelList[level=4].desc
   EN: [WhenUse] Gain +4 Charge Count
   PL: [WhenUse] Zwiększa własny Licznik Ładunku o 4

528. [AI · desc] [OnSucceedAttackHead] 자신의 충전 횟수가 10 이상이면, 다음 턴에 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">충전 역장</color></link></u> 2를 얻음
   źródło: Skills_personality-06.json :: dataList[id=1060602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] At 10+ Charge Count, gain 2 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Charge Barrier</color></link></u> next turn
   PL: [OnSucceedAttackHead] Przy 10+ Liczniku Ładunku zyskuje w następnej turze 2 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Barier Ładunku</link></u></color>

529. [AI · desc] [WhenUse] 자신의 충전 횟수 2 증가\n자신에게 보호막이 있을 때 합 위력 +1
   źródło: Skills_personality-06.json :: dataList[id=1060602].levelList[level=1].desc
   EN: [WhenUse] Gain +2 Charge Count\nClash Power +1 when Shielded
   PL: [WhenUse] Zwiększa własny Licznik Ładunku o 2\nMoc Starcia +1 w posiadaniu Tarczy

530. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수 3 증가
   źródło: Skills_personality-06.json :: dataList[id=1060602].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1060602].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +3 Charge Count
   PL: [OnSucceedAttack] Zwiększa własny Licznik Ładunku o 3

531. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수가 10 이상이면, 다음 턴에 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">충전 역장</color></link></u> 2를 얻음
   źródło: Skills_personality-06.json :: dataList[id=1060602].levelList[level=2].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] At 10+ Charge Count, gain 2 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Charge Barrier</color></link></u> next turn
   PL: [OnSucceedAttack] Przy 10+ Liczniku Ładunku zyskuje w następnej turze 2 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Barier Ładunku</link></u></color>

532. [AI · desc] [WhenUse] 자신의 충전 횟수 3 증가\n자신에게 보호막이 있을 때 합 위력 +2
   źródło: Skills_personality-06.json :: dataList[id=1060602].levelList[level=2].desc ; dataList[id=1060602].levelList[level=4].desc
   EN: [WhenUse] Gain +3 Charge Count\nClash Power +2 when Shielded
   PL: [WhenUse] Zwiększa własny Licznik Ładunku o 3\nMoc Starcia +2 w posiadaniu Tarczy

533. [AI · desc] [OnSucceedAttack] 자신의 충전 횟수가 5 이상이면, 다음 턴에 충전 횟수 5 당 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">충전 역장</color></link></u> 1을 얻음 (최대 4)
   źródło: Skills_personality-06.json :: dataList[id=1060602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] At 5+ Charge Count, gain 1 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Charge Barrier</color></link></u> for every 5 Charge Count next turn (Max 4)
   PL: [OnSucceedAttack] Przy 5+ Liczniku Ładunku zyskuje w następnej turze 1 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Barier Ładunku</link></u></color> za każde 5 Licznika Ładunku (maks. 4)

534. [AI · desc] [OnSucceedAttack] 파열 3 부여
   źródło: Skills_personality-06.json :: dataList[id=1060603].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Rupture
   PL: [OnSucceedAttack] Nakłada 3 Rozerwania

535. [AI · desc] [WhenUse] 자신의 충전 횟수가 10 이상이면, 충전 횟수를 전부 소모하여 자신을 포함하여 현재 체력 비율이 낮은 아군 2명에게 (소모한 충전 횟수/2)만큼 <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">충전 역장</color></link></u> 부여 (소수점 버림)
   źródło: Skills_personality-06.json :: dataList[id=1060603].levelList[level=3].desc ; dataList[id=1060603].levelList[level=4].desc
   EN: [WhenUse] At 10+ Charge Count, consume all Charge Count to apply (Consumed Charge Count / 2) <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Charge Barrier</color></link></u> (Rounded Down) to 2 allies with the lowest HP percentage
   PL: [WhenUse] Przy 10+ Liczniku Ładunku zużywa cały Ładunek, aby nakładać (zużyty Ładunek / 2) <sprite name="ChargeForceField"><color=#f8c200><u><link="ChargeForceField">Barier Ładunku</link></u></color> na 2 sojuszników, łącznie z tą jednostką, z najniższym procentem HP (zaokrąglone w dół)

536. [AI · desc] [OnSucceedAttack] 파열 5 부여
   źródło: Skills_personality-06.json :: dataList[id=1060603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 5 Rupture
   PL: [OnSucceedAttack] Nakłada 5 Rozerwania

537. [AI · desc] <style="highlight">[OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1071701].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1071701].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1071702].levelList[level=2].coinlist[#0].coindescs[#2].desc ; dataList[id=1071702].levelList[level=2].coinlist[#1].coindescs[#2].desc ; dataList[id=1071702].levelList[level=2].coinlist[#2].coindescs[#2].desc ; dataList[id=1071702].levelList[level=2].coinlist[#3].coindescs[#2].desc
   EN: <style="highlight">[OnSucceedAttack] Deal Pierce damage equal to 1% of this Coin's final damage for every [NeedlekinAlly] Stack on self (min 1)</style>
   PL: <style="highlight">[OnSucceedAttack] Zadaje obrażenia Przebiciem równe 1% końcowych obrażeń tej monety za każdy 1 stosu [NeedlekinAlly] (min. 1)</style>

538. [AI · desc] [OnSucceedAttack] 자신의 [NeedlekinAlly] 수치 1당 이 코인 최종 피해량의 1%만큼 관통 피해 (최소 1)<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071701].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1071701].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=1071701].levelList[level=4].coinlist[#2].coindescs[#1].desc ; dataList[id=1071702].levelList[level=4].coinlist[#0].coindescs[#2].desc ; dataList[id=1071702].levelList[level=4].coinlist[#1].coindescs[#2].desc ; dataList[id=1071702].levelList[level=4].coinlist[#2].coindescs[#2].desc ; dataList[id=1071702].levelList[level=4].coinlist[#3].coindescs[#2].desc
   EN: [OnSucceedAttack] Deal Pierce damage equal to 1% of this Coin's final damage for every [NeedlekinAlly] Stack on self (min 1)<style="highlight"></style>
   PL: [OnSucceedAttack] Zadaje obrażenia Przebiciem równe 1% końcowych obrażeń tej monety za każdy 1 stosu [NeedlekinAlly] (min. 1)<style="highlight"></style>

539. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수 3 증가
   źródło: Skills_personality-08.json :: dataList[id=1080701].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1080701].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1080701].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +3 Tremor Count
   PL: [OnSucceedAttack] Zwiększa własny Licznik Drżenia o 3

540. [AI · desc] [WhenUse] 자신의 진동 횟수 3 증가
   źródło: Skills_personality-08.json :: dataList[id=1080701].levelList[level=2].desc ; dataList[id=1080701].levelList[level=4].desc
   EN: [WhenUse] Gain +3 Tremor Count
   PL: [WhenUse] Zwiększa własny Licznik Drżenia o 3

541. [AI · desc] [OnSucceedAttack] 진동 횟수 2 증가
   źródło: Skills_personality-08.json :: dataList[id=1080702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Tremor Count
   PL: [OnSucceedAttack] Nakłada +2 Licznika Drżenia

542. [AI · desc] [OnSucceedAttack] 진동 횟수 3 증가
   źródło: Skills_personality-08.json :: dataList[id=1080702].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1080702].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +3 Tremor Count
   PL: [OnSucceedAttack] Nakłada +3 Licznika Drżenia

543. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수 2 증가
   źródło: Skills_personality-08.json :: dataList[id=1080702].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1080702].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Gain +2 Tremor Count
   PL: [OnSucceedAttack] Zwiększa własny Licznik Drżenia o 2

544. [AI · desc] 자신의 진동 횟수가 5 이상이면, 코인 위력 +1
   źródło: Skills_personality-08.json :: dataList[id=1080702].levelList[level=2].desc ; dataList[id=1080702].levelList[level=4].desc
   EN: At 5+ Tremor Count, Coin Power +1
   PL: Przy 5+ Liczniku Drżenia Moc Monet +1

545. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수 5를 소모하여 다음 턴에 취약 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1080703].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1080703].levelList[level=4].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Spend 5 Tremor Count to inflict 1 Fragile next turn
   PL: [OnSucceedAttack] Zużywa 5 Licznika Drżenia, aby nakładać w następnej turze 1 Wrażliwość

546. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수 5를 소모하여 다음 턴에 취약 2 부여
   źródło: Skills_personality-08.json :: dataList[id=1080703].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1080703].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Spend 5 Tremor Count to inflict 2 Fragile next turn
   PL: [OnSucceedAttack] Zużywa 5 Licznika Drżenia, aby nakładać w następnej turze 2 Wrażliwości

547. [AI · desc] 자신의 진동 횟수가 5 이상이면, 코인 위력 +1\n대상의 침잠이 6 이상이면, 피해량 +20%
   źródło: Skills_personality-08.json :: dataList[id=1080703].levelList[level=3].desc
   EN: At 5+ Tremor Count, Coin Power +1\nIf target has 6+ Sinking, deal +20% damage
   PL: Przy 5+ Liczniku Drżenia Moc Monet +1\nJeżeli cel ma 6+ Zatonięcia, zadaje +20% obrażeń

548. [AI · desc] 자신의 진동 횟수가 5 당, 코인 위력 +1(최대 2)\n대상의 침잠이 6 이상이면, 피해량 +40%
   źródło: Skills_personality-08.json :: dataList[id=1080703].levelList[level=4].desc
   EN: Coin Power +1 for every 5 Tremor Count on self (Max 2)\nIf target has 6+ Sinking, deal +40% damage
   PL: Moc Monet +1 za każde 5 Licznika Drżenia (maks. 2)\nJeżeli cel ma 6+ Zatonięcia, zadaje +40% obrażeń

549. [AI · desc] [WhenUse] 파열 보호 2를 얻음 (턴 당 최대 6)
   źródło: Skills_personality-08.json :: dataList[id=1080704].levelList[level=1].desc
   EN: [WhenUse] Gain 2 Rupture Protection (6 times per turn)
   PL: [WhenUse] Zyskuje 2 Ochrony przed Rozerwaniami (maks. 6 na turę)

550. [AI · desc] [OnSucceedAttackHead] 화상 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1080802].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 Burn
   PL: [OnSucceedAttackHead] Nakłada 1 Oparzenia

551. [AI · desc] [OnSucceedAttack] 화상 1 부여
   źródło: Skills_personality-08.json :: dataList[id=1080802].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1080802].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Burn
   PL: [OnSucceedAttack] Nakłada 1 Oparzenia

552. [AI · desc] [OnSucceedAttack] 화상 횟수 1 증가
   źródło: Skills_personality-08.json :: dataList[id=1080803].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1080803].levelList[level=4].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +1 Burn Count
   PL: [OnSucceedAttack] Nakłada +1 Licznika Oparzenia

553. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1100701].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1100701].levelList[level=1].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +1 Tremor Count
   PL: [OnSucceedAttack] Zwiększa własny Licznik Drżenia o 1

554. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수 2 증가
   źródło: Skills_personality-10.json :: dataList[id=1100701].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1100701].levelList[level=2].coinlist[#3].coindescs[#0].desc ; dataList[id=1100701].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1100701].levelList[level=4].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain +2 Tremor Count
   PL: [OnSucceedAttack] Zwiększa własny Licznik Drżenia o 2

555. [AI · desc] [OnSucceedAttackHead] 진동 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1100701].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1100701].levelList[level=2].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict +1 Tremor Count
   PL: [OnSucceedAttackHead] Nakłada +1 Licznika Drżenia

556. [AI · desc] 자신의 진동 횟수가 10 이상이면 코인 위력 +1
   źródło: Skills_personality-10.json :: dataList[id=1100701].levelList[level=2].desc ; dataList[id=1100701].levelList[level=4].desc
   EN: At 10+ Tremor Count, Coin Power +1
   PL: Przy 10+ Licznika Drżenia Moc Monet +1

557. [AI · desc] [WhenUse] 자신의 진동 횟수 2 증가
   źródło: Skills_personality-10.json :: dataList[id=1100702].levelList[level=1].desc
   EN: [WhenUse] Gain +2 Tremor Count
   PL: [WhenUse] Zwiększa własny Licznik Drżenia o 2

558. [AI · desc] [OnSucceedAttack] 진동 4 부여
   źródło: Skills_personality-10.json :: dataList[id=1100702].levelList[level=2].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 4 Tremor
   PL: [OnSucceedAttack] Nakłada 4 Drżenia

559. [AI · desc] [WhenUse] 자신의 진동 횟수 4 증가
   źródło: Skills_personality-10.json :: dataList[id=1100702].levelList[level=2].desc
   EN: [WhenUse] Gain +4 Tremor Count
   PL: [WhenUse] Zwiększa własny Licznik Drżenia o 4

560. [AI · desc] [OnSucceedAttack] 진동 6 부여
   źródło: Skills_personality-10.json :: dataList[id=1100702].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 6 Tremor
   PL: [OnSucceedAttack] Nakłada 6 Drżenia

561. [AI · desc] [WhenUse] 자신의 진동 횟수 6 증가
   źródło: Skills_personality-10.json :: dataList[id=1100702].levelList[level=4].desc
   EN: [WhenUse] Gain +6 Tremor Count
   PL: [WhenUse] Zwiększa własny Licznik Drżenia o 6

562. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수가 10 이상이면, 진동 횟수를 전부 소모하여 대상에게 동일한 값의 진동 횟수 부여\n[OnSucceedAttack] 자신의 진동 횟수가 10 미만이면, 진동 6을 얻고, 자신에게 진동 폭발 발생\n대상에게 진동 폭발 피해만큼 타격 피해를 입힘
   źródło: Skills_personality-10.json :: dataList[id=1100703].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] At 10+ Tremor Count, consume all Tremor Count on self to inflict the same amount of Tremor Count on target\n[OnSucceedAttack] At less than 10 Tremor Count, gain 6 Tremor and trigger Tremor Burst on self\nDeal Blunt damage equal to Tremor Burst damage
   PL: [OnSucceedAttack] Przy 10+ Licznika Drżenia zużywa cały Licznik Drżenia, aby nakładać na cel tyle samo Licznika Drżenia\n[OnSucceedAttack] Przy mniej niż 10 Licznika Drżenia zyskuje 6 Drżenia i wywołuje na sobie [VibrationExplosion]\nZadaje celowi obrażenia Uderzenia równe obrażeniom [VibrationExplosion]

563. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수가 10 이상이면, 진동 횟수를 전부 소모하여 대상에게 동일한 값의 진동 횟수 부여\n[OnSucceedAttack] 자신의 진동 횟수가 10 미만이면, 진동 10을 얻고, 자신에게 진동 폭발 발생\n대상에게 진동 폭발 피해만큼 타격 피해를 입힘
   źródło: Skills_personality-10.json :: dataList[id=1100703].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] At 10+ Tremor Count, consume all Tremor Count on self to inflict the same amount of Tremor Count on target\n[OnSucceedAttack] At less than 10 Tremor Count, gain 10 Tremor and trigger Tremor Burst on self\nDeal Blunt damage equal to Tremor Burst damage
   PL: [OnSucceedAttack] Przy 10+ Licznika Drżenia zużywa cały Licznik Drżenia, aby nakładać na cel tyle samo Licznika Drżenia\n[OnSucceedAttack] Przy mniej niż 10 Licznika Drżenia zyskuje 10 Drżenia i wywołuje na sobie [VibrationExplosion]\nZadaje celowi obrażenia Uderzenia równe obrażeniom [VibrationExplosion]

564. [AI · desc] 자신의 진동 횟수 10 당 코인 위력 +1 (최대 2)
   źródło: Skills_personality-10.json :: dataList[id=1100703].levelList[level=4].desc
   EN: Coin Power +1 for every 10 Tremor Count on self (Max 2)
   PL: Moc Monet +1 za każde 10 Licznika Drżenia (maks. 2)

565. [AI · desc] [WhenUse] 파열 보호 1을 얻음 (턴 당 최대 3)
   źródło: Skills_personality-10.json :: dataList[id=1100704].levelList[level=1].desc
   EN: [WhenUse] Gain 1 Rupture Protection (3 times per turn)
   PL: [WhenUse] Zyskuje 1 Ochrony przed Rozerwaniami (maks. 3 razy na turę)

566. [AI · desc] [WhenUse] 대상의 [Combustion]과 [Vibration]의 합 6당 코인 위력 +1 (최대 2)\n<style="highlight">[WhenUse] 대상의 [Vibration]이 특수 진동이면, 합 위력 +1</style>
   źródło: Skills_personality-10.json :: dataList[id=1101301].levelList[level=4].desc
   EN: [WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)\n<style="highlight">[WhenUse] If target has 'Unique Tremor' as [Vibration], Clash Power +1</style>
   PL: [WhenUse] Moc Monet +1 za każde 6 (suma [Combustion] i [Vibration] celu) (maks. 2)\n<style="highlight">[WhenUse] Jeżeli [Vibration] celu jest „Drżeniem Specjalnym”, Moc Starcia +1</style>

567. [AI · desc] [WhenUse] 대상의 [Combustion]과 [Vibration]의 합 6당 코인 위력 +1 (최대 2)\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 4당 피해량 +10% (최대 30%)\n[WhenUse] 대상의 특수 진동이 10 이상이면, 기본 위력 +2</style>
   źródło: Skills_personality-10.json :: dataList[id=1101302].levelList[level=4].desc
   EN: [WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)\n<style="highlight">[WhenUse] Deal +10% damage for every 4 ([Combustion] + [Vibration]) on target (max 30%)\n[WhenUse] If target has 10+ 'Unique Tremor', Base Power +2</style>
   PL: [WhenUse] Moc Monet +1 za każde 6 (suma [Combustion] i [Vibration] celu) (maks. 2)\n<style="highlight">[WhenUse] Zadaje +10% obrażeń za każde 4 (suma [Combustion] i [Vibration] celu) (maks. 30%)\n[WhenUse] Jeżeli cel ma 10+ „Drżenia Specjalnego”, Moc Bazowa +2</style>

568. [AI · desc] [OnSucceedAttackHead] 자신의 진동 횟수만큼 흐트러짐 회복 (최대 10)
   źródło: Skills_personality-11.json :: dataList[id=1110501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Lower user's Stagger Threshold for every Tremor Count on self (Max 10)
   PL: [OnSucceedAttackHead] Obniża Próg Przełamania o Licznik Drżenia (maks. 10)

569. [AI · desc] 이 스킬이 버려지면 자신의 진동 횟수 3 증가
   źródło: Skills_personality-11.json :: dataList[id=1110501].levelList[level=1].desc
   EN: If this Skill is Discarded, gain +3 Tremor Count
   PL: Jeżeli ta Umiejętność zostanie odrzucona, zyskuje +3 Licznika Drżenia

570. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수만큼 흐트러짐 회복 (최대 10)
   źródło: Skills_personality-11.json :: dataList[id=1110501].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1110501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold for every Tremor Count on self (Max 10)
   PL: [OnSucceedAttack] Obniża Próg Przełamania o Licznik Drżenia (maks. 10)

571. [AI · desc] 이 스킬이 버려지면 자신의 진동 횟수 4 증가\n[WhenUse] 자신의 진동 횟수 2 증가\n자신의 진동 횟수가 6 이상이면 최종 위력 +1
   źródło: Skills_personality-11.json :: dataList[id=1110501].levelList[level=2].desc
   EN: If this Skill is Discarded, gain +4 Tremor Count\n[WhenUse] Gain +2 Tremor Count\nAt 6+ Tremor Count, gain Final Power +1
   PL: Gdy Umiejętność odrzucona, Zwiększa Licznik Drżenia o 4\n[WhenUse] Zwiększa własny Licznik Drżenia o 2\nPrzy Liczniku Drżenia 6 lub wyższym Moc Końcowa +1

572. [AI · desc] 이 스킬이 버려지면 자신의 진동 횟수 4 증가\n[WhenUse] 자신의 진동 횟수 2 증가\n자신의 진동 횟수가 6 이상이면 최종 위력 +2
   źródło: Skills_personality-11.json :: dataList[id=1110501].levelList[level=4].desc
   EN: If this Skill is Discarded, gain +4 Tremor Count\n[WhenUse] Gain +2 Tremor Count\nAt 6+ Tremor Count, gain Final Power +2
   PL: Gdy Umiejętność odrzucona, Zwiększa Licznik Drżenia o 4\n[WhenUse] Zwiększa własny Licznik Drżenia o 2\nPrzy Liczniku Drżenia 6 lub wyższym Moc Końcowa +2

573. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수가 6 이상일 때, 진동 폭발. 대상의 진동 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1110502].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1110502].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1110502].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] At 6+ Tremor Count, trigger Tremor Burst. Reduce target's Tremor Count by 1
   PL: [OnSucceedAttack] Przy Liczniku Drżenia 6 lub wyższym wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1

574. [AI · desc] [OnSucceedAttack] 진동 4 부여
   źródło: Skills_personality-11.json :: dataList[id=1110503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1110503].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 4 Tremor
   PL: [OnSucceedAttack] Nakłada 4 Drżenia

575. [AI · desc] [OnSucceedAttack] 스킬 사용 시 진동 횟수를 소모했으면, 진동 횟수 3 증가
   źródło: Skills_personality-11.json :: dataList[id=1110503].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1110503].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] If the Skill spent Tremor Count, inflict +3 Tremor Count
   PL: [OnSucceedAttack] Jeżeli Umiejętność zużyła Licznik Drżenia, zwiększa Licznik Drżenia o 3

576. [AI · desc] [OnSucceedAttackHead] 진동 폭발. 대상의 진동 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1110503].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1110503].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1110503].levelList[level=3].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Trigger Tremor Burst; after Tremor Burst, reduce target's Tremor Count by 1
   PL: [OnSucceedAttackHead] Wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1

577. [AI · desc] [WhenUse] 자신의 모든 스킬 슬롯의 스킬을 등급이 높은 순으로 버림.\n자신의 진동 횟수 10을 소모하여 코인 위력 +1
   źródło: Skills_personality-11.json :: dataList[id=1110503].levelList[level=3].desc
   EN: [WhenUse] Discard this unit's Skills in descending order of ranks from all of its Skill Slots\nSpend 10 Tremor Count to gain Coin Power +1
   PL: [WhenUse] Odrzuca Umiejętności ze wszystkich slotów, według malejącej rangi\nZużywa 10 Licznika Drżenia, aby zyskać Moc Monet +1

578. [AI · desc] [OnSucceedAttack] 진동 폭발. 대상의 진동 횟수 1 감소
   źródło: Skills_personality-11.json :: dataList[id=1110503].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1110503].levelList[level=4].coinlist[#2].coindescs[#0].desc ; dataList[id=1110503].levelList[level=4].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst; after Tremor Burst, reduce target's Tremor Count by 1
   PL: [OnSucceedAttack] Wywołuje Wybuch Drżenia. Zmniejsza Licznik Drżenia celu o 1

579. [AI · desc] [WhenUse] 자신의 모든 스킬 슬롯의 스킬을 등급이 높은 순으로 버림.\n자신의 진동 횟수 10을 소모하여 코인 위력 +2
   źródło: Skills_personality-11.json :: dataList[id=1110503].levelList[level=4].desc
   EN: [WhenUse] Discard this unit's Skills in descending order of ranks from all of its Skill Slots\nSpend 10 Tremor Count to gain Coin Power +2
   PL: [WhenUse] Odrzuca Umiejętności ze wszystkich slotów, według malejącej rangi\nZużywa 10 Licznika Drżenia, aby zyskać Moc Monet +2

580. [AI · desc] [OnSucceedAttack] 대상의 [Vibration]을 최대 3 소모\n- (소모한 [Vibration] x 2)만큼 자신의 진동 횟수 증가\n- 다음 턴에 (소모한 [Vibration] - 1)만큼 [Binding] 부여
   źródło: Skills_personality-11.json :: dataList[id=1111303].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Consume up to 3 [Vibration] on target\n- Gain +([Vibration] consumed x 2) [Vibration] Count\n- Inflict ([Vibration] consumed - 1) [Binding] next turn
   PL: [OnSucceedAttack] Zużywa do 3 [Vibration] celu\n- Zwiększa własny Licznik Drżenia o (zużyte [Vibration] x 2)\n- Nakłada ([Vibration] zużyte - 1) [Binding] w następnej turze

581. [AI · desc] [OnSucceedAttack] 대상의 [Vibration]을 최대 3 소모<style="highlight"></style>\n- (소모한 [Vibration] x 2)만큼 자신의 진동 횟수 증가<style="highlight"></style>\n- 다음 턴에 (소모한 [Vibration] - 1)만큼 [Binding] 부여<style="highlight"></style>
   źródło: Skills_personality-11.json :: dataList[id=1111303].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Consume up to 3 [Vibration] on target<style="highlight"></style>\n- Gain +([Vibration] consumed x 2) [Vibration] Count<style="highlight"></style>\n- Inflict ([Vibration] consumed - 1) [Binding] next turn<style="highlight"></style>
   PL: [OnSucceedAttack] Zużywa do 3 [Vibration] celu<style="highlight"></style>\n- Zwiększa własny Licznik Drżenia o (zużyte [Vibration] x 2)<style="highlight"></style>\n- Nakłada ([Vibration] zużyte - 1) [Binding] w następnej turze<style="highlight"></style>

582. [AI · desc] 대상의 화상 <style="highlight">3 당</style>, 코인 위력 +1 (최대 2)
   źródło: Skills_personality-12.json :: dataList[id=1121101].levelList[level=4].desc
   EN: <style="highlight">Coin Power +1 for every 3 Burn on target (max 2)</style>
   PL: <style="highlight">Moc Monet +1 za każde 3 Oparzenia celu (maks. 2)</style>

583. [AI · desc] <style="highlight">피해량 +(자신과 대상이 보유한 [Combustion] 위력)% (최대 30%)</style>\n[StartBattle] 자신을 제외한 무작위 아군 2명에게 [Protection] 2 부여\n([Protection]가 없는 아군 중 새벽 사무소[TabExplain] 소속 아군에게 우선 부여. 턴당 1회)\n[BeforeUse] [StigmaWorkshopHandStep1]이 30이면, ‘새벽녘’으로 발동됨 (턴당 1회)\n<style="highlight">[WhenUse] 대상의 [Combustion]과 [Vibration]의 합 6당, 코인 위력 +1 (최대 2)</style>\n[WhenUse] [StigmaWorkshopHandStep1]이 20 이상이면, 다음 효과가 적용됨\n- 최종 위력 +1\n- 이 스킬의 모든 코인이 [SuperCoin]이 됨\n<style="highlight">- 마지막 코인 적중 시, 대상의 화상 발동. 대상의 화상 횟수 1 감소</style>\n[EndSkill] 다음 턴에 모든 아군에게 [DawnLight] 1 부여\n- [StigmaWorkshopHandStep1]이 20 이상이면, [DawnLight] 1 추가 부여
   źródło: Skills_personality-12.json :: dataList[id=1121603].levelList[level=4].desc
   EN: <style="highlight"> Deal +([Combustion] on self + [Combustion] on target)% damage (max 30%)</style>\n[StartBattle] Apply 2 [Protection] on 2 random other allies\n(prioritize allies that do not have [Protection]; among them, prioritize Dawn Office[TabExplain] allies)\n[BeforeUse] At 30 [StigmaWorkshopHandStep1], activate "Crack of Dawn" instead (once per turn)\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Combustion] + [Vibration]) on target (max 2)</style>\n[WhenUse] At 20+ [StigmaWorkshopHandStep1], activate the following effects:\n- Final Power +1\n- Convert all Coins in this Skill into [SuperCoin]s\n<style="highlight">- On final Coin Hit, activate [Combustion] on target; then, reduce target's [Combustion] Count by 1</style>\n[EndSkill] Apply 1 [DawnLight] next turn on all allies\n- At 20+ [StigmaWorkshopHandStep1], apply 1 additional [DawnLight]
   PL: <style="highlight">Zadaje +(suma Mocy [Combustion] własnej i celu)% obrażeń (maks. 30%)</style>\n[StartBattle] Nakłada 2 [Protection] na 2 losowych sojuszników poza tą jednostką\n(najpierw sojusznicy bez [Protection]; wśród nich sojusznicy Biura Jutrzenka[TabExplain]; 1 raz na turę)\n[BeforeUse] Przy 30 stosach [StigmaWorkshopHandStep1] stosuje „Brzask” zamiast tego (1 raz na turę)\n<style="highlight">[WhenUse] Moc Monet +1 za każde 6 (suma [Combustion] i [Vibration] celu) (maks. 2)</style>\n[WhenUse] Przy 20+ stosach [StigmaWorkshopHandStep1] uruchamia poniższe efekty\n- Moc Końcowa +1\n- Wszystkie monety tej Umiejętności stają się [SuperCoin]ami\n<style="highlight">- Przy trafieniu ostatnią monetą uruchamia [Combustion] celu. Zmniejsza Licznik Oparzenia celu o 1</style>\n[EndSkill] Nakłada 1 [DawnLight] w następnej turze na wszystkich Sojuszników\n- Przy 20+ stosach [StigmaWorkshopHandStep1] nakłada dodatkowo 1 [DawnLight]

584. [AI · desc] [OnSucceedAttack] 진동 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002901].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40002901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Tremor
   PL: [OnSucceedAttack] Nakłada 1 Drżenia

585. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002902].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40003103].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wywołuje Wybuch Drżenia

586. [AI · desc] [OnSucceedAttack] 진동 횟수 2 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002903].levelList[level=3].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Tremor Count
   PL: [OnSucceedAttack] Zwiększa Licznik Drżenia o 2

587. [AI · desc] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003002].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=40003003].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=40003401].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40003501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] Nakłada 2 Rozerwania

588. [AI · desc] [OnSucceedAttack] 진동 3 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003101].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40003202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Tremor
   PL: [OnSucceedAttack] Nakłada 3 Drżenia

589. [AI · desc] [OnSucceedAttackHead] 진동 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 Tremor
   PL: [OnSucceedAttackHead] Nakłada 2 Drżenia

590. [AI · desc] [OnSucceedAttack] 진동 횟수 1 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +1 Tremor Count
   PL: [OnSucceedAttack] Zwiększa Licznik Drżenia o 1

591. [AI · desc] [OnSucceedAttack] 진동 폭발. 타격 취약 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003203].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst; inflict 1 Blunt Fragility
   PL: [OnSucceedAttack] Wywołuje Wybuch Drżenia. Nakłada 1 Kruchość Uderzenia

592. [AI · desc] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003403].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=40003403].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=40003403].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=40003501].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 Rupture
   PL: [OnSucceedAttackHead] Nakłada 1 Rozerwanie

593. [AI · desc] [OnSucceedAttack] 파열 횟수 1 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=40003602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +1 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozerwania o 1

594. [AI · desc] [OnSucceedAttackHead] 파열 4 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 4 Rupture
   PL: [OnSucceedAttackHead] Nakłada 4 Rozerwania

595. [AI · desc] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003602].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] Nakłada 2 Rozerwania
