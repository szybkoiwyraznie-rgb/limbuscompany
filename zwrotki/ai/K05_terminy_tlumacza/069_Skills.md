# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Skills` · elementów: 754

1. [AI · desc] 합 승리 시 상대의 흐트러짐 구간 상승
   źródło: Skills.json :: dataList[id=0].levelList[level=1].desc
   EN: On clash win, raise opponent’s Stagger Threshold
   PL: Po wygranej w starciu podnosi Próg Przełamania przeciwnika

2. [AI · desc] [EndSkill] 대상이 흐트러짐 상태가 되거나 사망하면, 다음 턴에 신속 1, 참격 위력 증가 1을 얻음
   źródło: Skills.json :: dataList[id=1020603].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1020603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [EndSkill] If target is Staggered or defeated, gain 1 [Agility], 1 [SlashResultUp] next turn
   PL: [EndSkill] Jeżeli cel zostanie Przełamany lub zginie, zyskuje w następnej turze 1 Pośpiechu i 1 Wzrost Mocy Cięcia

3. [AI · name] 뒷처리
   źródło: Skills.json :: dataList[id=1040302].levelList[level=1].name ; dataList[id=1040302].levelList[level=2].name ; dataList[id=1040302].levelList[level=4].name
   EN: Clean Up
   PL: Sprzątanie

4. [AI · desc] [OnSucceedAttack] 피해량의 30%만큼 흐트러짐 회복
   źródło: Skills.json :: dataList[id=1050401].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1050401].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user’s Stagger Threshold by 30% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje Przełamanie równe 30% zadanych obrażeń

5. [AI · desc] [OnSucceedAttack] 피해량의 60%만큼 흐트러짐 회복
   źródło: Skills.json :: dataList[id=1050401].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1050401].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1050401].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1050401].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user’s Stagger Threshold by 60% of damage dealt
   PL: [OnSucceedAttack] Odzyskuje Przełamanie równe 60% zadanych obrażeń

6. [AI · desc] [OnSucceedAttack] [VibrationExplosion]\n[VibrationExplosion] 시 진동 횟수 3 감소, 충전 횟수를 전부 소모하여 (소모한 충전 횟수 X 5)% 만큼 [VibrationExplosion]의 흐트러짐 피해량이 증가함 (최대 50%)
   źródło: Skills.json :: dataList[id=1050503].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1050503].levelList[level=4].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nWhen triggering [VibrationExplosion], reduce [Vibration] Count by 3, then spend all Charge Count to further raise Stagger Threshold by (Charge Count x 5)% (Max 50%)
   PL: [OnSucceedAttack] Wywołuje [VibrationExplosion]\nPrzy wywołaniu [VibrationExplosion] zmniejsza Licznik [Vibration] o 3, po czym zużywa całe Ładowanie, dodatkowo podnosząc Próg Przełamania o (zużyte Ładowanie x 5)% (maks. 50%)

7. [AI · summary] [OnSucceedAttack] [VibrationExplosion]. 진동 횟수 3 감소. 충전 횟수를 소모하여 흐트러짐 피해량이 증가
   źródło: Skills.json :: dataList[id=1050503].levelList[level=3].coinlist[#3].coindescs[#0].summary ; dataList[id=1050503].levelList[level=4].coinlist[#3].coindescs[#0].summary
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 3; Spend Charge Count to further raise Stagger Threshold
   PL: [OnSucceedAttack] Wywołuje [VibrationExplosion]. Zmniejsza Licznik [Vibration] o 3. Zużywa Ładowanie, aby podnieść Próg Przełamania

8. [AI · desc] [OnSucceedAttack] 대상의 [Combustion] 횟수가 6 이상이면, 피해량의 30%만큼 흐트러짐 손상을 입힘
   źródło: Skills.json :: dataList[id=1060403].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1060403].levelList[level=4].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] If target has 6+ [Combustion] Count, raise Stagger Threshold by 30% of damage dealt
   PL: [OnSucceedAttack] Jeżeli cel ma 6+ Licznika [Combustion], podnosi Próg Przełamania o 30% zadanych obrażeń

9. [AI · desc] [OnSucceedAttack] 피해량의 40%만큼 흐트러짐 손상을 입힘
   źródło: Skills.json :: dataList[id=1080203].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1080203].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 40% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 40% zadanych obrażeń

10. [AI · desc] [OnSucceedAttack] 피해량의 30%만큼 흐트러짐 손상을 입힘
   źródło: Skills.json :: dataList[id=1080203].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1080203].levelList[level=4].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 30% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 30% zadanych obrażeń

11. [AI · desc] [OnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상을 입힘
   źródło: Skills.json :: dataList[id=1080203].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1080203].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 20% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 20% zadanych obrażeń

12. [AI · desc] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상을 입힘
   źródło: Skills.json :: dataList[id=1080203].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1080203].levelList[level=4].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 10% zadanych obrażeń

13. [AI · desc] [EndSkill] 대상이 흐트러짐 상태가 되거나 사망하면, 다음 턴에 더하기 코인 강화 1을 얻음
   źródło: Skills.json :: dataList[id=1080603].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=1080603].levelList[level=4].coinlist[#3].coindescs[#0].desc
   EN: [EndSkill] If target is Staggered or defeated, gain 1 Plus Coin Boost next turn
   PL: [EndSkill] Jeżeli cel zostaje Przełamany albo ginie, zyskuje 1 Wzmocnienie Monet Plus w następnej turze

14. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐 상태면 피해량의 25%만큼 추가 피해
   źródło: Skills.json :: dataList[id=1090503].levelList[level=3].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If target is Staggered, deal 25% of damage dealt as bonus damage
   PL: [OnSucceedAttack] Jeżeli cel jest Przełamany, zadaje dodatkowe obrażenia równe 25% zadanych obrażeń

15. [AI · desc] [OnSucceedAttackHead] 피해량의 50%만큼 흐트러짐 회복
   źródło: Skills.json :: dataList[id=1100403].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Lower user’s Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttackHead] Obniża Próg Przełamania o 50% zadanych obrażeń

16. [AI · desc] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 회복
   źródło: Skills.json :: dataList[id=1100403].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user’s Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Obniża Próg Przełamania o 50% zadanych obrażeń

17. [AI · desc] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 손상을 입힘
   źródło: Skills.json :: dataList[id=1100503].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1100503].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 50% zadanych obrażeń

18. [AI · desc] [CriticalOnSucceedAttack] 피해량의 20%만큼 첫번째 흐트러짐 구간을 손상시킴
   źródło: Skills.json :: dataList[id=1110203].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1110203].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [CriticalOnSucceedAttack] Raise first Stagger Threshold by 20% of damage dealt
   PL: [CriticalOnSucceedAttack] Podnosi pierwszy Próg Przełamania o 20% zadanych obrażeń

19. [AI · desc] [OnSucceedAttack] 대상이 흐트러진 상태면 피해량 +10%
   źródło: Skills.json :: dataList[id=1120503].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1120503].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1120503].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=1120503].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If target is Staggered, deal +10% damage
   PL: [OnSucceedAttack] Jeżeli cel jest Przełamany, zadaje +10% obrażeń

20. [AI · desc] 합 승리 시 자신의 흐트러짐 구간 하락
   źródło: Skills.json :: dataList[id=1].levelList[level=1].desc
   EN: On clash win, lower user’s Stagger Threshold
   PL: Po wygranej w starciu obniża własny Próg Przełamania

21. [AI · desc] [UnBrokenCoinOnSucceedAttack] 흐트러짐 손상 30
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500107].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [UnBrokenCoinOnSucceedAttack] Raise Stagger Threshold by 30
   PL: [UnBrokenCoinOnSucceedAttack] podnosi Próg Przełamania o 30

22. [AI · desc] [DefeatDuel] 최종 피해량이 30%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500107].levelList[level=1].desc ; dataList[id=500110].levelList[level=1].desc
   EN: [DefeatDuel] Deal -30% final damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 30% mniej końcowych obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

23. [AI · name] 장난이 길었군
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500109].levelList[level=1].name
   EN: Enough Games
   PL: Dość tych zabaw

24. [AI · desc] [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>대상을 흐트러짐 상태로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500116].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Stagger target</u></b></mark></color>
   PL: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>Przełamie cel</u></b></mark></color>

25. [AI · name] 기회 잡기
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=500301].levelList[level=1].name
   EN: Seize ya Chance
   PL: Łap okazję

26. [AI · desc] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 7 이상이면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +100%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501203].levelList[level=1].desc
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 7+ [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +100% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] przy 8+ [Breath] zadaje +40% obrażeń przy trafieniu krytycznym\n[WhenUse] Końcowa Moc +1 za każde 4 [Laceration] celu (maks. 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>przy 7+ [ChoiSwordsmanship] wszystkie Monety zmieniają się w [SuperCoin]y i zadaje +100% obrażeń przy trafieniu krytycznym</u></b></mark></color>\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- nie trafia krytycznie\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

27. [AI · desc] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 3 이하면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +100%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501207].levelList[level=1].desc ; dataList[id=501307].levelList[level=1].desc
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 3 or fewer [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +100% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] przy 8+ [Breath] zadaje +40% obrażeń przy trafieniu krytycznym\n[WhenUse] Końcowa Moc +1 za każde 4 [Laceration] celu (maks. 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>przy 3 lub mniej [ChoiSwordsmanship] wszystkie Monety zmieniają się w [SuperCoin]y i zadaje +100% obrażeń przy trafieniu krytycznym</u></b></mark></color>\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- nie trafia krytycznie\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

28. [AI · desc] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChoiSwordsmanship]이 6을 초과하면, 초과하는 값만큼 <noparse>최종 위력 증가</noparse> (최대 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 7 이상이면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +100%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501303].levelList[level=1].desc
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] At more than 6 [ChoiSwordsmanship], gain Final Power for every excess [ChoiSwordsmanship] Stack (max 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 7+ [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +100% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] przy 8+ [Breath] zadaje +40% obrażeń przy trafieniu krytycznym\n[WhenUse] Końcowa Moc +1 za każde 4 [Laceration] celu (maks. 2)\n[WhenUse] przy więcej niż 6 [ChoiSwordsmanship] zyskuje Końcową Moc za każdy nadmiarowy Licznik [ChoiSwordsmanship] (maks. 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>przy 7+ [ChoiSwordsmanship] wszystkie Monety zmieniają się w [SuperCoin]y i zadaje +100% obrażeń przy trafieniu krytycznym</u></b></mark></color>\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- nie trafia krytycznie\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

29. [AI · desc] [Laceration]이 가장 많은 적을 대상으로 함\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [ChoiSwordsmanship]이 6을 초과하면, 초과하는 값당 최종 위력 +2 (최대 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>이 스킬은 [Breath] 횟수를 소모하지 않고 반드시 스킬 코인이 앞면으로 결정되고 크리티컬로 적중함</color></mark></b></u>\n[BeforeAttack] 자신의 [ChoiSwordsmanship] 2당 크리티컬 피해량 +30% (최대 120%)\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501304].levelList[level=1].desc
   EN: Targets the enemy that has the most [Laceration]\n[WhenUse] Cannot be Staggered from taking damage until this Skill ends\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)\n[WhenUse] At more than 6 [ChoiSwordsmanship], gain Final Power +2 for every excess [ChoiSwordsmanship] Stack (max 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>This Skill always flips Head, hits Critically, and does not consume [Breath] Count</color></mark></b></u>\n[BeforeAttack] Deal +30% damage on Critical Hit for every 2 [ChoiSwordsmanship] on self (max 120%)\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: cel: wróg z największą liczbą [Laceration]\n[WhenUse] nie przechodzi w Przełamanie od otrzymanych obrażeń do zakończenia tej Umiejętności\n[WhenUse] Końcowa Moc +1 za każde 4 [Laceration] celu (maks. 3)\n[WhenUse] przy więcej niż 6 [ChoiSwordsmanship] zyskuje Końcową Moc +2 za każdy nadmiarowy Licznik [ChoiSwordsmanship] (maks. 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>ta Umiejętność zawsze wyrzuca Awers, trafia krytycznie i nie zużywa Licznika [Breath]</u></b></mark></color>\n[BeforeAttack] zadaje +30% obrażeń przy trafieniu krytycznym za każde 2 [ChoiSwordsmanship] tej jednostki (maks. 120%)\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- nie trafia krytycznie\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

30. [AI · desc] [Laceration]이 가장 많은 적을 대상으로 함\n<color=#ff6000><mark color=#ff000040><b><u>속도와 상관없이 이 스킬과 합을 할 수 있음</color></mark></b></u>\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>이 스킬은 [Breath]을 소모하지 않고 반드시 스킬 코인이 앞면으로 결정되고 크리티컬로 적중함</color></mark></b></u>\n[BeforeAttack] 자신의 [Breath] 2당 크리티컬 피해량 +30% (최대 120%)\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501308].levelList[level=1].desc
   EN: Targets the enemy that has the most [Laceration]\n<color=#ff6000><mark color=#ff000040><b><u>Can Clash with this Skill regardless of Speed</color></mark></b></u>\n[WhenUse] Cannot be Staggered from taking damage until this Skill ends\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>This Skill always flips Head, hits Critically, and does not consume [Breath] Count</color></mark></b></u>\n[BeforeAttack] Deal +30% damage on Critical Hit for every 2 [Breath] on self (max 120%)\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: cel: wróg z największą liczbą [Laceration]\n<color=#ff6000><mark color=#ff000040><b><u>może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości</u></b></mark></color>\n[WhenUse] nie przechodzi w Przełamanie od otrzymanych obrażeń do zakończenia tej Umiejętności\n[WhenUse] Końcowa Moc +1 za każde 4 [Laceration] celu (maks. 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>ta Umiejętność zawsze wyrzuca Awers, trafia krytycznie i nie zużywa Licznika [Breath]</u></b></mark></color>\n[BeforeAttack] zadaje +30% obrażeń przy trafieniu krytycznym za każde 2 [Breath] tej jednostki (maks. 120%)\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- nie trafia krytycznie\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

31. [AI · desc] [Prey_leiheng]을 보유한 대상을 우선으로 지정\n<color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음</u></b></mark></color>\n[WhenUse] [BattleSense]을 전부 소모. 소모한 수치가\n- 10 이상이면, 10당 공격 가중치 +1 (최대 2)\n- 25일 경우, 메인 타겟의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 5)\n[DefeatDuel] [Paralysis] 1 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않으며, <color=#ff6000><mark=#ff000040><b><u>[Combustion] 위력과 횟수, [Vibration] 위력과 횟수 부여량이 절반으로 감소</u></b></mark></color> (다른 효과로 증가되는 수치 제외)\n[EndSkill] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501906].levelList[level=1].desc
   EN: Prioritizes targets that have [Prey_leiheng]\n<color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed; this unit does not become Staggered before it uses this Skill</u></b></mark></color>\n[WhenUse] Consume all [BattleSense] Stack on self. If this unit consumed...\n- ... 10+ Stacks, gain Atk Weight +1 for every 10 Stack consumed (max 2)\n- ... 25 Stacks, Final Power +1 for every 4 (sum of [Combustion] and [Vibration] on the main target) (max 5)\n[DefeatDuel] Gain 1 [Paralysis]\n[DefeatDuel] Deal -80% damage; this Skill's damage cannot Stagger the target; <color=#ff6000><mark=#ff000040><b><u>inflict only half the Potency and Count for both [Combustion] and [Vibration] inflicted by this Skill</u></b></mark></color> (unless raised by other effects)\n[EndSkill] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)\n[EndSkill] Ends this turn
   PL: priorytet: cele z [Prey_leiheng]\n<color=#ff6000><mark=#ff000040><b><u>może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie przed użyciem tej Umiejętności</u></b></mark></color>\n[WhenUse] zużywa wszystkie Liczniki [BattleSense] jednostki. jeżeli zużyto...\n- ...10+ Liczników, Waga Ataku +1 za każde 10 zużytych Liczników (maks. 2)\n- ...25 Liczników, Końcowa Moc +1 za każde 4 (suma [Combustion] i [Vibration] głównego celu) (maks. 5)\n[DefeatDuel] zyskuje 1 [Paralysis]\n[DefeatDuel] zadaje o 80% mniej obrażeń; obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; <color=#ff6000><mark=#ff000040><b><u>nakłada tylko połowę Siły i Liczników [Combustion] oraz [Vibration] nakładanych tą Umiejętnością</u></b></mark></color> (poza wartościami zwiększonymi przez inne efekty)\n[EndSkill] [FullReload] (1 raz na turę)\n- jeżeli jednostka ma [BulletPropellantSpecial], zamiast tego [ReloadKeepAmmo] (1 raz na turę)\n[EndSkill] kończy tę turę

32. [AI · desc] [Prey_leiheng]을 보유한 대상을 우선으로 지정\n<color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음</u></b></mark></color>\n[WhenUse] [BattleSense]을 전부 소모. 소모한 수치가\n- 10 이상이면, 10당 공격 가중치 +1 (최대 4)\n- 25 이상이면, 메인 타겟의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 6)\n- 50일 경우, 코인 위력 +1, 피해량 +50%\n[DefeatDuel] [Paralysis] 6 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않으며, <color=#ff6000><mark=#ff000040><b><u>[Combustion] 위력과 횟수, [Vibration] 위력과 횟수 부여량이 절반으로 감소</u></b></mark></color> (다른 효과로 증가되는 수치 제외)\n[EndSkill] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=501907].levelList[level=1].desc
   EN: Prioritizes targets that have [Prey_leiheng]\n<color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed; this unit does not become Staggered before it uses this Skill</u></b></mark></color>\n[WhenUse] Consume all [BattleSense] Stack on self. If this unit consumed...\n- ... 10+ Stacks, gain Atk Weight +1 for every 10 Stack consumed (max 4)\n- ... 25+ Stacks, Final Power +1 for every 4 (sum of [Combustion] and [Vibration] on the main target) (max 6)\n- ... 50 Stacks, Coin Power +1 and deal +50% damage\n[DefeatDuel] Gain 6 [Paralysis]\n[DefeatDuel] Deal -80% damage; this Skill's damage cannot Stagger the target; <color=#ff6000><mark=#ff000040><b><u>inflict only half the Potency and Count for both [Combustion] and [Vibration] inflicted by this Skill</u></b></mark></color> (unless raised by other effects)\n[EndSkill] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)\n[EndSkill] Ends this turn
   PL: priorytet: cele z [Prey_leiheng]\n<color=#ff6000><mark=#ff000040><b><u>może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie przed użyciem tej Umiejętności</u></b></mark></color>\n[WhenUse] zużywa wszystkie Liczniki [BattleSense] jednostki. jeżeli zużyto...\n- ...10+ Liczników, Waga Ataku +1 za każde 10 zużytych Liczników (maks. 4)\n- ...25+ Liczników, Końcowa Moc +1 za każde 4 (suma [Combustion] i [Vibration] głównego celu) (maks. 6)\n- ...50 Liczników, Moc Monety +1 i zadaje +50% obrażeń\n[DefeatDuel] zyskuje 6 [Paralysis]\n[DefeatDuel] zadaje o 80% mniej obrażeń; obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; <color=#ff6000><mark=#ff000040><b><u>nakłada tylko połowę Siły i Liczników [Combustion] oraz [Vibration] nakładanych tą Umiejętnością</u></b></mark></color> (poza wartościami zwiększonymi przez inne efekty)\n[EndSkill] [FullReload] (1 raz na turę)\n- jeżeli jednostka ma [BulletPropellantSpecial], zamiast tego [ReloadKeepAmmo] (1 raz na turę)\n[EndSkill] kończy tę turę

33. [AI · name] 맹호표탄 지원
   źródło: Skills_Abnormality-BossRaid.json :: dataList[id=502001].levelList[level=1].name
   EN: Savage Tigermark Support
   PL: Wsparcie dzikim tygrysim pociskiem

34. [AI · desc] [DuelCounter]\n[RougeThreeCocoon] 전용 스킬\n\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 흐트러짐 상태가 되지 않음.
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=146607].levelList[level=1].desc
   EN: [DuelCounter]\n[RougeThreeCocoon] exclusive Skill\n\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DuelCounter]\n[RougeThreeCocoon] Umiejętność wyłącznie dla tego stanu\n\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

35. [AI · desc] [WhenUse] 자신의 [SapsareeYammi] 2당, 코인 위력 +1\n[WhenUse] 메인 타겟에게 [SapsareeSpices]가 있으면, 최종 위력 +3\n[DefeatDuel] 피해량이 80%만큼 감소하고, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 보유한 [SapsareeYammi] 모두 소모
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=147404].levelList[level=1].desc
   EN: [WhenUse] Coin Power +1 for every 2 [SapsareeYammi] on self\n[WhenUse] If the main target has [SapsareeSpices], Final Power +3\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Consume all [SapsareeYammi] on self
   PL: [WhenUse] Moc Monety +1 za każde 2 [SapsareeYammi] tej jednostki\n[WhenUse] jeżeli główny cel ma [SapsareeSpices], Moc Końcowa +3\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] zużywa wszystkie [SapsareeYammi] tej jednostki

36. [AI · desc] [SupportProtect] 전용 스킬\n[DefeatDuel] [Vulnerable] 5 얻음\n<color=#ff6000><mark=#ff000040><b><u>[EndSkillAll] 자신이 살아있다면, 수셰프가 자신에게 '재료를 얻는 거예요' 사용</u></b></mark></color>\n(수셰프가 흐트러짐 상태이면, 발동하지 않음)
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=147505].levelList[level=1].desc
   EN: [SupportProtect] exclusive Skill\n[DefeatDuel] Gain 5 [Vulnerable]\n<color=#ff6000><mark=#ff000040><b><u>[EndSkillAll] If this unit is alive, Sous Chef uses "I'm collecting ingredients, you hear?" on self</u></b></mark></color>\n(Does not trigger if Sous Chef is Staggered)
   PL: Umiejętność wyłącznie dla [SupportProtect]\n[DefeatDuel] zyskuje 5 [Vulnerable]\n<color=#ff6000><mark=#ff000040><b><u>[EndSkillAll] jeżeli ta jednostka żyje, Sous Chef używa „I'm collecting ingredients, you hear?” na tej jednostce</u></b></mark></color>\n(nie uruchamia się, jeżeli Sous Chef jest w stanie Przełamania)

37. [AI · desc] [CantChangeTarget]\n패닉 상태인 대상을 우선으로 지정\n[ReliefSense]를 보유한 수감자일 경우, 대상 변경 가능\n[WhenUse] 대상에게 [ReliefSense]가 없으면, 공격 가중치 +2\n[WhenUse] 메인 타겟의 [Vibration]과 [Sinking]의 합 4당, 최종 위력 +1 (최대 4)\n[DefeatDuel] 다음 효과가 적용됨\n- 피해량 -50%\n- 이 스킬의 피해로 대상이 흐트러지지 않고, 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148106].levelList[level=1].desc
   EN: [CantChangeTarget]\nPrioritizes targets that are in Panic\nSinners that have [ReliefSense] can draw this Skill to itself\n[WhenUse] If target does not have [ReliefSense], gain +2 Atk Weight\n[WhenUse] Final Power +1 for every 4 ([Vibration] + [Sinking]) on the main target (max 4)\n[DefeatDuel] Gain the Following effects:\n- Deal -50% damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] effect on target
   PL: [CantChangeTarget]\npriorytet: cele w Panice\nGrzesznicy z [ReliefSense] mogą przyciągnąć tę Umiejętność na siebie\n[WhenUse] jeżeli cel nie ma [ReliefSense], Waga Ataku +2\n[WhenUse] Moc Końcowa +1 za każde 4 ([Vibration] + [Sinking]) głównego celu (maks. 4)\n[DefeatDuel] zyskuje następujące efekty:\n- zadaje -50% obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu, a przy trafieniu nie aktywuje efektu [Sinking] celu

38. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[StartBattle] 보호막 100 얻음\n- 잃은 체력 1%당, 보호막 4 추가로 얻음 (최대 200)\n- 공격 시작 전에 보호막이 파괴되지 않았을 때, 남은 보호막 수치 100당 마지막 코인 1회 재사용 (최대 2회)\n[WhenUse] 메인 타겟의 [Vibration]과 [Sinking]의 합 6당, 최종 위력 +1, 코인 위력 +1 (각각 최대 4)\n[DefeatDuel] 다음 효과가 적용됨\n- 피해량 -75%\n- 이 스킬의 피해로 대상이 흐트러지지 않고, 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148107].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[StartBattle] Gain 100 Shield\n- Gain 4 more Shield for every 1% missing HP (max 200)\n- Before Attack, if Shield is not broken, Reuse final Coin once for every 100 remaining Shield (max 2 times)\n[WhenUse] Final Power +1 and Coin Power +1 for every 6 ([Vibration] + [Sinking]) on the main target (max 4 each)\n[DefeatDuel] Gain the following effects:\n- Deal -75% damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] effect on target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[StartBattle] zyskuje 100 Tarczy\n- zyskuje 4 dodatkowej Tarczy za każde 1% utraconego HP (maks. 200)\n- przed atakiem, jeżeli Tarcza nie została zniszczona, używa ostatniej Monety ponownie 1 raz za każde 100 pozostałej Tarczy (maks. 2 razy)\n[WhenUse] Moc Końcowa +1 i Moc Monety +1 za każde 6 ([Vibration] + [Sinking]) głównego celu (maks. 4 każdy)\n[DefeatDuel] zyskuje następujące efekty:\n- zadaje -75% obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu, a przy trafieniu nie aktywuje efektu [Sinking] celu

39. [AI · desc] [CantChangeTarget]\n패닉 상태인 대상을 우선으로 지정\n[ReliefSense]를 보유한 수감자일 경우, 대상 변경 가능\n이 스킬은 대상의 수비 스킬을 발동시키지 않음\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] 공격 가중치 +3\n- 메인 타겟의 [ReliefSense] 1당, 증가하는 공격 가중치가 1씩 감소\n[WhenUse] 다음 효과가 적용됨\n- 메인 타겟의 [Vibration]과 [Sinking]의 합 4당, 최종 위력 +1 (최대 4)\n- 메인 타겟의 [Wariness] 3당, 합 위력 +1 (최대 3)\n- 피해량 +(대상의 [Wariness] x 10)% (최대 100%, 타겟별로 적용)\n[DefeatDuel] 다음 효과가 적용됨\n- 피해량 -50%\n- 이 스킬의 피해로 대상이 흐트러지지 않고, 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148108].levelList[level=1].desc
   EN: [CantChangeTarget]\nPrioritizes targets that are in Panic\nSinners that have [ReliefSense] can draw this Skill to itself\nThis Skill does not trigger the target's Defense Skill\nCan Clash with this Skill regardless of Speed\n[WhenUse] Gain +3 Atk Weight\n- Reduce Atk Weight gain by 1 for every 1 [ReliefSense] on the main target\n[WhenUse] Gain the following effects:\n- Final Power +1 for every 4 ([Vibration] + [Sinking]) on the main target (max 4)\n- Clash Power +1 for every 3 [Wariness] on the main target (max 3)\n- Deal +([Wariness] on target x 10)% damage (max 100%; calculated separately for each target)\n[DefeatDuel] Gain the following effects:\n- Deal -50% damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] effect on target
   PL: [CantChangeTarget]\npriorytet: cele w Panice\nGrzesznicy z [ReliefSense] mogą przyciągnąć tę Umiejętność na siebie\nta Umiejętność nie uruchamia Umiejętności obrony celu\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse] Waga Ataku +3\n- za każde 1 [ReliefSense] głównego celu Wzrost Wagi Ataku maleje o 1\n[WhenUse] zyskuje następujące efekty:\n- Moc Końcowa +1 za każde 4 ([Vibration] + [Sinking]) głównego celu (maks. 4)\n- Moc Starcia +1 za każde 3 [Wariness] głównego celu (maks. 3)\n- zadaje +(Wartość [Wariness] celu x 10)% obrażeń (maks. 100%, rozpatrywane osobno dla każdego celu)\n[DefeatDuel] zyskuje następujące efekty:\n- zadaje -50% obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu, a przy trafieniu nie aktywuje efektu [Sinking] celu

40. [AI · desc] 이 스킬은 대상의 수비 스킬을 발동시키지 않음\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[StartBattle] 보호막 100 얻음\n- 잃은 체력 1%당, 보호막 4 추가로 얻음 (최대 400)\n- 공격 시작 전에 보호막이 파괴되지 않았을 때, 남은 보호막 수치 100당 마지막 코인 1회 재사용 (최대 3회)\n[WhenUse] 다음 효과가 적용됨\n- 메인 타겟의 [Vibration]과 [Sinking]의 합 6당, 최종 위력 +1, 코인 위력 +1 (각각 최대 4)\n- 메인 타겟의 [Wariness] 2당, 합 위력 +1 (최대 5)\n- 피해량 +(대상의 [Wariness] x 10)% (최대 100%, 타겟별로 적용)\n[DefeatDuel] 다음 효과가 적용됨\n- 피해량 -75%\n- 이 스킬의 피해로 대상이 흐트러지지 않고, 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148109].levelList[level=1].desc
   EN: This Skill does not trigger the target's Defense Skill\nCan Clash with this Skill regardless of Speed\n[StartBattle] Gain 100 Shield\n- Gain 4 more Shield for every 1% missing HP (max 400)\n- Before Attack, if Shield is not broken, Reuse final Coin once for every 100 remaining Shield (max 3 times)\n[WhenUse] Gain the following effects:\n- Final Power +1 and Coin Power +1 for every 6 ([Vibration] + [Sinking]) on the main target (max 4 each)\n- Clash Power +1 for every 2 [Wariness] on the main target (max 5)\n- Deal +([Wariness] on target x 10)% damage (max 100%; calculated separately for each target)\n[DefeatDuel] Gain the following effects:\n- Deal -75% damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] effect on target
   PL: ta Umiejętność nie uruchamia Umiejętności obrony celu\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[StartBattle] zyskuje 100 Tarczy\n- zyskuje 4 dodatkowej Tarczy za każde 1% utraconego HP (maks. 400)\n- przed atakiem, jeżeli Tarcza nie została zniszczona, używa ostatniej Monety ponownie 1 raz za każde 100 pozostałej Tarczy (maks. 3 razy)\n[WhenUse] zyskuje następujące efekty:\n- Moc Końcowa +1 i Moc Monety +1 za każde 6 ([Vibration] + [Sinking]) głównego celu (maks. 4 każdy)\n- Moc Starcia +1 za każde 2 [Wariness] głównego celu (maks. 5)\n- zadaje +(Wartość [Wariness] celu x 10)% obrażeń (maks. 100%, rozpatrywane osobno dla każdego celu)\n[DefeatDuel] zyskuje następujące efekty:\n- zadaje -75% obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu, a przy trafieniu nie aktywuje efektu [Sinking] celu

41. [AI · desc] [WideAreaRampage]\n자신의 [ChargeNoir]당 피해량 +3% (최대 15%)\n이 스킬 적중 시마다 대상에게 [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소\n[StartBattle] (자신의 [ChargeNoir] - 2)만큼 [NoirBindArmor] 얻음 (최대 3)\n[WhenUse]\n- 모든 타겟에게 [Vibration] 3 부여, [Vibration] 횟수 3 증가\n- 자신의 [ChargeNoir] 횟수가 10 이상이면, [ChargeNoir] 횟수 10을 소모하여 기본 위력 +2, 코인 위력 +2\n[DefeatDuel]\n- 피해량 -50%\n- 이 스킬의 피해와 효과로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148204].levelList[level=1].desc
   EN: [WideAreaRampage]\nDeal +3% damage for every [ChargeNoir] on self (max 15%)\nOn Hit, trigger [VibrationExplosion]; then, reduce target's [Vibration] Count\n[StartBattle] Gain ([ChargeNoir] on self - 2) [NoirBindArmor] (max 3)\n[WhenUse]\n- Inflict 3 [Vibration] and +3 [Vibration] Count on all targets\n- At 10+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Base Power +2 and Coin Power +2\n[DefeatDuel]\n- Deal -50% damage\n- Damage and effects caused by this Skill cannot Stagger the target
   PL: [WideAreaRampage]\nzadaje +3% obrażeń za każde 1 [ChargeNoir] tej jednostki (maks. 15%)\nprzy każdym trafieniu wywołuje [VibrationExplosion], po czym zmniejsza Licznik [Vibration] celu o 1\n[StartBattle] zyskuje (Licznik [ChargeNoir] tej jednostki - 2) [NoirBindArmor] (maks. 3)\n[WhenUse]\n- nakłada 3 [Vibration] i zwiększa Licznik [Vibration] o 3 na wszystkich celach\n- przy 10+ Licznika [ChargeNoir] zużywa 10 Licznika [ChargeNoir], aby zyskać Moc Bazową +2 i Moc Monety +2\n[DefeatDuel]\n- zadaje -50% obrażeń\n- obrażenia i efekty tej Umiejętności nie Przełamują celu

42. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] [NoirSuit]가 있으면, 수치 30당 합 위력 +1 (최대 3)\n[WhenUse] [Realisation]가 있으면, 수치 2당 피해량 +1% (최대 50%)\n[WhenUse]\n- 자신의 [ChargeNoir] 횟수가 10 이상이면, [ChargeNoir] 횟수 10을 소모하여 코인 위력 +2\n- 자신의 [ChargeNoir] 횟수가 10 미만이면, [ChargeNoir] 횟수 5 증가\n[DefeatDuel]\n- 피해량 -50%\n- 자신의 [DefenseUp] 수치만큼, 자신에게 흐트러짐 피해
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148303].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse] If this unit has [NoirSuit], Clash Power +1 for every 30 Stack (max 3)\n[WhenUse] If this unit has [Realisation], deal +1% damage for every 2 Stack (max 50%)\n[WhenUse]\n- At 10+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Coin Power +2\n- At fewer than 10 [ChargeNoir] Count, gain +5 [ChargeNoir] Count\n[DefeatDuel]\n- Deal -50% damage\n- Raise this unit's Stagger Threshold equal to its [DefenseUp] Stack
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse] jeżeli ta jednostka ma [NoirSuit], Moc Starcia +1 za każde 30 Stosów (maks. 3)\n[WhenUse] jeżeli ta jednostka ma [Realisation], zadaje +1% obrażeń za każde 2 Stosy (maks. 50%)\n[WhenUse]\n- przy 10+ Licznika [ChargeNoir] zużywa 10 Licznika [ChargeNoir], aby zyskać Moc Monety +2\n- przy mniej niż 10 Licznika [ChargeNoir] zyskuje 5 Licznika [ChargeNoir]\n[DefeatDuel]\n- zadaje -50% obrażeń\n- podnosi Próg Przełamania tej jednostki o wartość jej Stosów [DefenseUp]

43. [AI · desc] [WhenUse] [NoirSuit]가 있으면,\n- 수치 3당, 피해량 +1% (최대 30%)\n- 수치 15당, [DefenseUp] 1 얻음 (최대 5)\n[WhenUse] 자신의 [ChargeNoir] 횟수가 10 이상이면,\n[ChargeNoir] 횟수를 10 소모하여 코인 위력 +2\n- 체력이 50% 이하면, 남은 [ChargeNoir] 횟수를 최대 10까지 추가로 소모하여 피해량 +(추가 소모한 [ChargeNoir] 횟수 x 2.5)% (최대 25%)\n[WhenUse] 자신의 [ChargeNoir] 위력이 3/5 이상이면, 코인 위력 +1/+2\n[DefeatDuel]\n- 피해량 -75%\n- 이 스킬의 피해와 효과로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148304].levelList[level=1].desc
   EN: [WhenUse] If this unit has [NoirSuit]:\n- Deal +1% damage for every 3 Stack (max 30%)\n- Gain 1 [DefenseUp] for every 15 Stack (max 5)\n[WhenUse] At 10+ [ChargeNoir], consume 10 [ChargeNoir] Count to gain Coin Power +2\n- At 50% or lower HP, additionally consume up to 10 remaining [ChargeNoir] Count and deal +(additionally consumed [ChargeNoir] Count x 2.5)% damage (max 25%)\n[WhenUse] At 3+/5+ [ChargeNoir] Potency, Coin Power +1/+2\n[DefeatDuel]\n- Deal -75% damage\n- Damage and effects caused by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli ta jednostka ma [NoirSuit]:\n- zadaje +1% obrażeń za każde 3 Stosy (maks. 30%)\n- zyskuje 1 [DefenseUp] za każde 15 Stosów (maks. 5)\n[WhenUse] przy 10+ Licznika [ChargeNoir] zużywa 10 Licznika [ChargeNoir], aby zyskać Moc Monety +2\n- przy HP 50% lub mniej dodatkowo zużywa do 10 pozostałych Liczników [ChargeNoir], zadając +(dodatkowo zużyte Liczniki [ChargeNoir] x 2.5)% obrażeń (maks. 25%)\n[WhenUse] przy 3+/5+ Siły [ChargeNoir] Moc Monety +1/+2\n[DefeatDuel]\n- zadaje -75% obrażeń\n- obrażenia i efekty tej Umiejętności nie Przełamują celu

44. [AI · desc] [WhenUse] [Realisation]가 있으면,\n- 수치 2당, 피해량 +1% (최대 50%)\n- 피해량 +(자신의 [ChargeNoir] 위력 x 6)% (최대 30%)\n- [Realisation] 15 소모\n[WhenUse] 자신의 [ChargeNoir] 횟수가 10 이상이면,\n[ChargeNoir] 횟수를 10 소모하여 최종 위력 +2, 코인 위력 +1\n[WhenUse] 자신의 [ChargeNoir] 위력이 3/5 이상이면, 코인 위력 +1/+2\n[DefeatDuel]\n- 피해량 -75%\n- 이 스킬의 피해와 효과로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148305].levelList[level=1].desc
   EN: [WhenUse] If this unit has [Realisation]:\n- Deal +1% damage for every 2 Stack (max 50%)\n- Deal +([ChargeNoir] Potency on self x 6)% damage (max 30%)\n- Consume 15 [Realisation]\n[WhenUse] At 10+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Final Power +2 and Coin Power +1\n[WhenUse] At 3+/5+ [ChargeNoir] Potency, Coin Power +1/+2\n[DefeatDuel]\n- Deal -75% damage\n- Damage and effects caused by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli ta jednostka ma [Realisation]:\n- zadaje +1% obrażeń za każde 2 Stosy (maks. 50%)\n- zadaje +(Siła [ChargeNoir] tej jednostki x 6)% obrażeń (maks. 30%)\n- zużywa 15 [Realisation]\n[WhenUse] przy 10+ Licznika [ChargeNoir] zużywa 10 Licznika [ChargeNoir], aby zyskać Moc Końcową +2 i Moc Monety +1\n[WhenUse] przy 3+/5+ Siły [ChargeNoir] Moc Monety +1/+2\n[DefeatDuel]\n- zadaje -75% obrażeń\n- obrażenia i efekty tej Umiejętności nie Przełamują celu

45. [AI · desc] 체력이 가장 낮은 대상을 우선으로 지정\n대상의 잃은 체력 1%당, 피해량 +5% (최대 250%)\n[WhenUse] 대상의 [Laceration] 4당, 최종 위력 +2 (최대 4)\n[WhenUse] 대상의 현재 체력이 50% 미만이면, 기본 위력 +3\n[WinDuel] 대상의 긍정적인 효과 무작위 1개 제거 (충전, 호흡 제외), 자신이 [Nutrition] 2 얻음\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148404].levelList[level=1].desc
   EN: Prioritize targets that have the lowest current HP\nDeal +5% damage for every 1% missing HP on target (max 250%)\n[WhenUse] Final Power +2 for every 4 [Laceration] on target (max 4)\n[WhenUse] If target has lower than 50% HP, Base Power +3\n[WinDuel] Remove 1 random positive effect on target (excluding Charge and Poise) to gain 2 [Nutrition]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cel z najniższym aktualnym HP\nzadaje +5% obrażeń za każde 1% utraconego HP celu (maks. 250%)\n[WhenUse] Moc Końcowa +2 za każde 4 [Laceration] celu (maks. 4)\n[WhenUse] jeżeli aktualne HP celu jest niższe niż 50%, Moc Bazowa +3\n[WinDuel] usuwa 1 losowy pozytywny efekt celu (poza Ładowaniem i Równowagą), aby zyskać 2 [Nutrition]\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

46. [AI · desc] 체력이 가장 낮은 대상을 메인 타겟으로 우선 지정\n대상의 잃은 체력 3%당, 피해량 +5% (최대 50%)\n[WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +2 (최대 4)\n[WhenUse] 메인 타겟의 현재 체력이 50% 미만이면, 기본 위력 +2\n[WinDuel] 메인 타겟의 긍정적인 효과 무작위 1개 제거 (충전, 호흡 제외), 자신이 [Nutrition] 2 얻음\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148405].levelList[level=1].desc
   EN: Prioritize targets that have the lowest current HP as the main target\nDeal +5% damage for every 3% missing HP on target (max 50%)\n[WhenUse] Final Power +2 for every 4 [Laceration] on the main target (max 4)\n[WhenUse] If the main target has lower than 50% HP, Base Power +2\n[WinDuel] Remove 1 random positive effect on the main target (excluding Charge and Poise) to gain 2 [Nutrition]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cel z najniższym aktualnym HP jako główny cel\nzadaje +5% obrażeń za każde 3% utraconego HP celu (maks. 50%)\n[WhenUse] Moc Końcowa +2 za każde 4 [Laceration] głównego celu (maks. 4)\n[WhenUse] jeżeli aktualne HP głównego celu jest niższe niż 50%, Moc Bazowa +2\n[WinDuel] usuwa 1 losowy pozytywny efekt głównego celu (poza Ładowaniem i Równowagą), aby zyskać 2 [Nutrition]\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

47. [AI · desc] 체력이 가장 낮은 대상을 메인 타겟으로 우선 지정\n대상의 잃은 체력 1%당, 피해량 +1% (최대 30%)\n[WhenUse] 메인 타겟의 [Laceration] 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 메인 타겟의 현재 체력이 50% 미만이면, 기본 위력 +2\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 모두 소모하고 코인 위력 +2, 가중치 +2\n[DefeatDuel] 피해량 -95%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148406].levelList[level=1].desc
   EN: Prioritize targets that have the lowest current HP as the main target\nDeal +1% damage for every 1% missing HP on target (max 30%)\n[WhenUse] Coin Power +1 for every 6 [Laceration] on the main target (max 2)\n[WhenUse] If the main target has lower than 50% HP, Base Power +2\n[WhenUse] At 10+ [ChargeRouge] Count, consume all [ChargeRouge] on self and gain Coin Power +2 and +2 Atk Weight\n[DefeatDuel] Deal -95% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cel z najniższym aktualnym HP jako główny cel\nzadaje +1% obrażeń za każde 1% utraconego HP celu (maks. 30%)\n[WhenUse] Moc Monety +1 za każde 6 [Laceration] głównego celu (maks. 2)\n[WhenUse] jeżeli aktualne HP głównego celu jest niższe niż 50%, Moc Bazowa +2\n[WhenUse] przy 10+ Licznika [ChargeRouge] zużywa wszystkie Liczniki [ChargeRouge] i zyskuje Moc Monety +2 oraz Wagę Ataku +2\n[DefeatDuel] zadaje -95% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

48. [AI · desc] [WhenUse] 메인 타겟의 [Laceration] 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChargeRouge] 횟수가 15 미만이면, 15까지 증가하고 증가한 수치 5당 다음 턴에 [BuffetFailed] 1 얻음\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148410].levelList[level=1].desc
   EN: [WhenUse] Coin Power +1 for every 6 [Laceration] on the main target (max 2)\n[WhenUse] At fewer than 15 [ChargeRouge] Count, gain up to 15 [ChargeRouge] Count and gain 1 [BuffetFailed] next turn for every 5 [ChargeRouge] Count gained from this effect\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Monety +1 za każde 6 [Laceration] głównego celu (maks. 2)\n[WhenUse] przy mniej niż 15 Licznika [ChargeRouge] zyskuje Liczniki [ChargeRouge] do 15 i 1 [BuffetFailed] w następnej turze za każde 5 zyskanych Liczników [ChargeRouge] z tego efektu\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

49. [AI · desc] 자신의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +2 (최대 4)\n[DefeatDuel] 자신의 [ChargeRouge] 횟수 2 감소\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148412].levelList[level=1].desc
   EN: At 6+ [Laceration], Coin Power +1\n[WhenUse] Final Power +2 for every 4 [Laceration] on the main target (max 4)\n[DefeatDuel] Lose 2 [ChargeRouge] Count\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: przy 6+ wartości [Laceration] tej jednostki Moc Monety +1\n[WhenUse] Moc Końcowa +2 za każde 4 [Laceration] głównego celu (maks. 4)\n[DefeatDuel] traci 2 Licznika [ChargeRouge]\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

50. [AI · desc] [WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하고 코인 위력 +2\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=148413].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 4 [Laceration] on the main target (max 3)\n[WhenUse] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count to gain Coin Power +2\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Końcowa +1 za każde 4 [Laceration] głównego celu (maks. 3)\n[WhenUse] przy 10+ Licznika [ChargeRouge] zużywa 10 Licznika [ChargeRouge], aby zyskać Moc Monety +2\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

51. [AI · desc] [StartBattle] 자신의 현재 체력이 최대 체력의 50% 미만이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [ChargeRouge] 횟수를 3 소모하여, 체력 30 회복
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=149403].levelList[level=1].desc
   EN: [StartBattle] At lower than 50% HP, convert all Coins in this Skill to [SuperCoin]s\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[EndSkill] Consume 3 [ChargeRouge] Count on self to heal 30 HP
   PL: [StartBattle] przy HP tej jednostki poniżej 50% Maks. HP wszystkie Monety tej Umiejętności zamieniają się w [SuperCoin]y\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] zużywa 3 Licznika [ChargeRouge], aby przywrócić 30 HP

52. [AI · desc] [StartBattle] 자신의 현재 체력이 최대 체력의 50% 미만이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경되고, [DefenseDown] 3, [ChargeRouge] 횟수 6 얻음\n[DefeatDuel] 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[WhenUse] 자신의 [ChargeRouge] 1당 이 스킬 피해량 +10% (최대 30%)
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=149404].levelList[level=1].desc
   EN: [StartBattle] At lower than 50% HP, convert all Coins in this Skill to [SuperCoin]s, gain 3 [DefenseDown], and +6 [ChargeRouge] Count\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[WhenUse] This Skill deals +10% damage for every [ChargeRouge] on self (max 30%)
   PL: [StartBattle] przy HP tej jednostki poniżej 50% Maks. HP wszystkie Monety tej Umiejętności zamieniają się w [SuperCoin]y, zyskuje 3 [DefenseDown] i 6 Licznika [ChargeRouge]\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[WhenUse] ta Umiejętność zadaje +10% obrażeń za każde 1 [ChargeRouge] tej jednostki (maks. 30%)

53. [AI · desc] [WideAreaRampage]\n\n대상의 [NiddlePin] 1당 피해량 +5% (최대 25%)\n\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=149602].levelList[level=1].desc
   EN: [WideAreaRampage]\n\nDeal +5% damage for every [NiddlePin] on target (max 25%)\n\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WideAreaRampage]\n\nzadaje +5% obrażeń za każde 1 [NiddlePin] celu (maks. 25%)\n\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

54. [AI · desc] [DefeatDuel] 피해량 -80%, 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=149604].levelList[level=1].desc
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

55. [AI · desc] 흐트러지지 않은 아군을 우선으로 지정하며, 피해량이 항상 0으로 고정\n대상의 수비 스킬을 발동시키지 않음\n\n[EndSkill] 대상 바늘이가 무작위 공격 스킬 발동 (흐트러짐 무시)
   źródło: Skills_Abnormality-a1c10p1.json :: dataList[id=149606].levelList[level=1].desc
   EN: Prioritizes allies that are not Staggered; deals 0 damage\nDoes not trigger the target's Defense Skill\n\n[EndSkill] Targeted Needlekin[TabExplain] activates a random Attack Skill (ignores Stagger)
   PL: priorytet: sojusznicy spoza Przełamania; obrażenia zawsze wynoszą 0\nta Umiejętność nie uruchamia Umiejętności obrony celu\n\n[EndSkill] wskazany Needlekin[TabExplain] używa losowej Umiejętności ataku (ignoruje Przełamanie)

56. [AI · desc] 전장에 <color=#ff6000><mark=#ff000040><b><u>생존한 무두질된 죄수 1명당 피해량 +10%</u></b></mark></color>\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148802].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>Deal +10% damage for every surviving Tanned Prisoner</u></b></mark></color> on the field\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: zadaje <color=#ff6000><mark=#ff000040><b><u>+10% obrażeń za każdego żywego Tanned Prisoner</u></b></mark></color> na polu\n[DefeatDuel] ta Umiejętność zadaje -80% obrażeń, a jej obrażenia nie Przełamują celu

57. [AI · desc] 전장에 <color=#ff6000><mark=#ff000040><b><u>생존한 무두질된 죄수 1명당 피해량 +10%</u></b></mark></color>\n[StartBattle] 자신을 제외한 모든 아군에게 [Enhancement] 2 부여\n[WhenUse] 자신의 현재 체력이 최대 체력의 50% 미만이면, 전장에 존재하는 무두질된 죄수 1명당 최종 위력 +1\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148806].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>Deal +10% damage for every surviving Tanned Prisoner</u></b></mark></color> on the field\n[StartBattle] Apply 2 [Enhancement] on all other allies\n[WhenUse] If this unit has lower than 50% HP, gain Final Power +1 for every Tanned Prisoner on the field\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: zadaje <color=#ff6000><mark color=#ff000040><b><u>+10% obrażeń za każdego żywego Tanned Prisoner</u></b></mark></color> na polu\n[StartBattle] nakłada 2 [Enhancement] na wszystkich innych sojuszników\n[WhenUse] jeżeli aktualne HP tej jednostki jest niższe niż 50% Maks. HP, Moc Końcowa +1 za każdego Tanned Prisoner na polu\n[DefeatDuel] ta Umiejętność zadaje -80% obrażeń, a jej obrażenia nie Przełamują celu

58. [AI · desc] [CantDuel]\n이 스킬은 수비 스킬을 발동시키지 않음 (합 가능 수비 포함)\n\n[EndSkill] 무작위 무두질된 죄수 3명이 대상에게 무작위 스킬을 사용하도록 명령 (흐트러지지 않은 아군 우선)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=148807].levelList[level=1].desc
   EN: [CantDuel]\nThis Skill does not trigger Defense Skills (including Clashable Defense Skills)\n\n[EndSkill] Order 3 random Tanned Prisoners to use random Skills against the target (prioritizes allies that are not Staggered)
   PL: [CantDuel]\nta Umiejętność nie uruchamia Umiejętności obrony (łącznie z Obronami zdolnymi do Starcia)\n\n[EndSkill] rozkazuje 3 losowym Tanned Prisoner użycie losowych Umiejętności na celu (priorytet: sojusznicy spoza Przełamania)

59. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[WhenUse]\n- 자신의 [ChargeKhaki] 횟수가 10 이상이면, [ChargeKhaki] 횟수 10을 소모하여 코인 위력 +2\n· 자신의 남은 [ChargeKhaki] 횟수를 최대 20까지 소모하여, 소모한 수치 1당 피해량 +1% (최대 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- 자신의 [FinishedFabric] 3 감소\n- 피해량 -75%\n- [Paralysis] 4 얻음</u></b></mark></color>\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149503].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[WhenUse]\n- At 10+ [ChargeKhaki] Count, consume 10 [ChargeKhaki] Count to gain Coin Power +2\n- Consume up to 20 remaining [ChargeKhaki] Count to deal +1% damage for every Count consumed (max 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- Lose 3 [FinishedFabric]\n- Deal -75% damage\n- Gain 4 [Paralysis]</u></b></mark></color>\n- Damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości</u></b></mark></color>\n[WhenUse]\n- przy 10+ Licznika [ChargeKhaki] zużywa 10 Licznika [ChargeKhaki], aby zyskać Moc Monety +2\n· zużywa do 20 pozostałych Liczników [ChargeKhaki], zadając +1% obrażeń za każde 1 zużytego Licznika (maks. 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- traci 3 [FinishedFabric]\n- zadaje -75% obrażeń\n- zyskuje 4 [Paralysis]</u></b></mark></color>\n- obrażenia z tej Umiejętności nie Przełamują celu

60. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[WhenUse]\n- [LargeTailoringShears] 수치만큼 공격 가중치 증가 (최대 3)\n- 자신의 [ChargeKhaki] 횟수가 10 이상이면, [ChargeKhaki] 횟수 10을 소모하여 코인 위력 +2\n- 자신의 남은 [ChargeKhaki] 횟수를 최대 20까지 소모하여, 소모한 수치 1당 피해량 +1% (최대 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- 자신의 [FinishedFabric] 3 감소\n- 피해량 -90%\n- [Paralysis] 4 얻음</u></b></mark></color>\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149504].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[WhenUse]\n- Gain +([LargeTailoringShears] Stack) Atk Weight (max 3)\n- At 10+ [ChargeKhaki] Count, consume 10 [ChargeKhaki] Count to gain Coin Power +2\n- Consume up to 20 remaining [ChargeKhaki] Count to deal +1% damage for every Count consumed (max 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- Lose 3 [FinishedFabric]\n- Deal -90% damage\n- Gain 4 [Paralysis]</u></b></mark></color>\n- Damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości</u></b></mark></color>\n[WhenUse]\n- zyskuje +(Stosy [LargeTailoringShears]) Wagi Ataku (maks. 3)\n- przy 10+ Licznika [ChargeKhaki] zużywa 10 Licznika [ChargeKhaki], aby zyskać Moc Monety +2\n· zużywa do 20 pozostałych Liczników [ChargeKhaki], zadając +1% obrażeń za każde 1 zużytego Licznika (maks. 20%)\n<color=#ff6000><mark=#ff000040><b><u>[DefeatDuel]\n- traci 3 [FinishedFabric]\n- zadaje -90% obrażeń\n- zyskuje 4 [Paralysis]</u></b></mark></color>\n- obrażenia z tej Umiejętności nie Przełamują celu

61. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]\n[TailoringTarget]을 타겟함</u></b></mark></color>\n자신의 [LargeTailoringShears] 1당,\n최종 위력 +1, 피해량  +20% (각각 최대 3, 60%)\n자신의 [ChargeKhaki] 위력 1당,\n피해량 +4% (최대 20%)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] 대상 수감자가 수비 스킬을\n- 장착했으면, [Paralysis] 4 얻고 이 스킬의 피해로 대상이 흐트러지지 않음\n- 장착하지 않았으면, 다음 턴에 [FinishedFabric] 10 얻음</u></b></mark></color>\n[EndSkill]\n- <color=#ff6000><mark=#ff000040><b><u>합을 진행했으면,</u></b></mark></color> 해당 수감자 스킬의 최종 합 위력 수치의 절반만큼 대상에게 [DamagedFabric] 부여 (최대 20)\n<color=#ff6000><mark=#ff000040><b><u>- 대상의 [ScissorsMark] 전부 소모</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>[EndBattle] 다음 턴에 [LargeTailoringShears] 1 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=149506].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]\nTargets [TailoringTarget]</u></b></mark></color>\nFinal Power +1 and deal +20% damage for every [LargeTailoringShears] on self (max 3, 60 respectively)\nDeal +4% damage for every [ChargeKhaki] Potency (max 20%)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] If the targeted Sinner...\n- ... has equipped Defense Skills, gain 4 [Paralysis]; damage dealt by this Skill cannot Stagger the target\n- ... has not equipped Defense Skills, gain 10 [FinishedFabric] next turn</u></b></mark></color>\n[EndSkill]\n- <color=#ff6000><mark=#ff000040><b><u>After a Clash,</u></b></mark></color> inflict (Clashing Sinner's final Clash Power / 2) [DamagedFabric] on target (max 20)\n<color=#ff6000><mark=#ff000040><b><u>- Consume all [ScissorsMark] on target</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>[EndBattle] Gain 1 [LargeTailoringShears] next turn</u></b></mark></color>
   PL: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]\nceluje w [TailoringTarget]</u></b></mark></color>\nMoc Końcowa +1 i zadaje +20% obrażeń za każde 1 [LargeTailoringShears] tej jednostki (maks. 3, maks. 60%)\nzadaje +4% obrażeń za każde 1 Siły [ChargeKhaki] tej jednostki (maks. 20%)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] jeżeli wskazany Grzesznik...\n- ... ma założoną Umiejętność obrony, zyskuje 4 [Paralysis], a obrażenia z tej Umiejętności nie Przełamują celu\n- ... nie ma założonej Umiejętności obrony, zyskuje 10 [FinishedFabric] w następnej turze</u></b></mark></color>\n[EndSkill]\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli stoczono Starcie,</u></b></mark></color> nakłada na cel (końcowa Moc Starcia Grzesznika staczającego Starcie / 2) [DamagedFabric] (maks. 20)\n<color=#ff6000><mark=#ff000040><b><u>- zużywa wszystkie [ScissorsMark] celu</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>[EndBattle] zyskuje 1 [LargeTailoringShears] w następnej turze</u></b></mark></color>

62. [AI · desc] [WhenUse] 메인 타겟의 [Vibration] 위력과 [Sinking] 위력의 합 3당 최종 위력 +1 (최대 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>메인 타겟에게 [FlowerLaurelWreath]이 없으면, 최종 위력 +5</color></mark></b></u>\n[DefeatDuel]\n- 피해량 80%만큼 감소\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Sinking]을 발동 시키지 않음\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>모든 대상의 정신력 -10</color></mark></b></u>\n- [FlowerLaurelWreath]을 보유한 대상은 제외\n[EndSkillAll] 자신의 [AlriunePetal]을 0으로 초기화
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150106].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 3 ([Vibration] Potency + [Sinking] Potency) on the main target (max 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>If the main target does not have [FlowerLaurelWreath], Final Power +5</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Sinking] on target\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>All targets lose 10 SP</color></mark></b></u>\n- Does not activate for targets that have [FlowerLaurelWreath]\n[EndSkillAll] Reset [AlriunePetal] on self to 0 Stack
   PL: [WhenUse] Moc Końcowa +1 za każde 3 (Siła [Vibration] + Siła [Sinking]) głównego celu (maks. 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>jeżeli główny cel nie ma [FlowerLaurelWreath], Moc Końcowa +5</u></b></mark></color>\n[DefeatDuel]\n- zadaje -80% obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu\n- nie uruchamia [Sinking] celu\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>wszystkie cele tracą 10 SP</u></b></mark></color>\n- nie uruchamia się na celach mających [FlowerLaurelWreath]\n[EndSkillAll] zeruje Stosy [AlriunePetal] tej jednostki do 0

63. [AI · desc] [UnBrokenCoinOnSucceedAttack] 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]이 15 이상이면, 대상을 흐트러짐 상태로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150302].levelList[level=1].coinlist[#1].coindescs[#2].desc ; dataList[id=150304].levelList[level=1].coinlist[#2].coindescs[#2].desc ; dataList[id=150305].levelList[level=1].coinlist[#1].coindescs[#2].desc
   EN: [UnBrokenCoinOnSucceedAttack] If target <color=#ff6000><mark=#ff000040><b><u>has 15+ [TangleBlackYarn], Stagger target</u></b></mark></color>
   PL: [UnBrokenCoinOnSucceedAttack] jeżeli cel ma <color=#ff6000><mark=#ff000040><b><u>15+ [TangleBlackYarn], Przełamuje cel</u></b></mark></color>

64. [AI · desc] [OnSucceedAttack] 대상이 <color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태</u></b></mark></color>이거나 대상의 <color=#ff6000><mark=#ff000040><b><u>[TangleBlackYarn]이 20 이상</u></b></mark></color>이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150307].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] If target is <color=#ff6000><mark=#ff000040><b><u>Staggered</u></b></mark></color> or if target <color=#ff6000><mark=#ff000040><b><u>has 20+ [TangleBlackYarn]</u></b></mark></color>, Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] jeżeli cel jest <color=#ff6000><mark=#ff000040><b><u>Przełamany</u></b></mark></color> albo cel ma <color=#ff6000><mark=#ff000040><b><u>20+ [TangleBlackYarn]</u></b></mark></color>, używa tej Monety ponownie (1 raz na Umiejętność)

65. [AI · desc] [WhenUse] 자신의 [ChargeNoir] 위력 3당 코인 위력 +1 (최대 3)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150602].levelList[level=1].desc
   EN: [WhenUse] Coin Power +1 for every 3 [ChargeNoir] Potency on self (max 3)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Monety +1 za każde 3 Siły [ChargeNoir] tej jednostki (maks. 3)\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

66. [AI · desc] - 이 코인 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].coinlist[#0].coindescs[#3].desc ; dataList[id=150609].levelList[level=1].coinlist[#1].coindescs[#3].desc
   EN: - This Coin's damage cannot Stagger the target
   PL: - obrażenia tej Monety nie Przełamują celu

67. [AI · desc] [OnSucceedAttack] 이 코인 최종 피해량만큼 흐트러짐 손상
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].coinlist[#0].coindescs[#7].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold equal to this Coin's final damage
   PL: [OnSucceedAttack] podnosi Próg Przełamania o wartość końcowych obrażeń tej Monety

68. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음. 이 스킬을 사용하기 전까지 흐트러지지 않음\n\n[StartBattle] 적이 장착한 수비 스킬 1개당 합 위력 -2 (최대 -10)\n\n[WhenUse] 메인 타겟이 <color=#ff6000><mark=#ff000040><b><u>[NoirShieldPiece]이 없으면, 이 스킬 최종 위력 +5</u></b></mark></color>\n[WhenUse] 자신의 [ChargeNoir] 횟수를 모두 소모\n- 소모값 3당 최종 위력 +1\n- 피해량 +(소모값 x5)%\n<color=#ff6000><mark=#ff000040><b><u>- [NoirField] 1 얻음</u></b></mark></color>\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150605].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered before using this Skill\n\n[StartBattle] Clash Power -2 for every Defense Skill equipped by enemies (-10 max)\n\n[WhenUse] If the main target <color=#ff6000><mark=#ff000040><b><u>does not have [NoirShieldPiece], Final Power +5 for this Skill</u></b></mark></color>\n[WhenUse] Consume all [ChargeNoir] Count on self\n- Final Power +1 for every 3 [ChargeNoir] Count consumed\n- Deal +([ChargeNoir] Count consumed x 5)% damage\n<color=#ff6000><mark=#ff000040><b><u>- Gain 1 [NoirField]</u></b></mark></color>\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n\n[StartBattle] Moc Starcia -2 za każdą założoną wrogom Umiejętność obrony (maks. -10)\n\n[WhenUse] jeżeli główny cel <color=#ff6000><mark=#ff000040><b><u>nie ma [NoirShieldPiece], Moc Końcowa tej Umiejętności +5</u></b></mark></color>\n[WhenUse] zużywa wszystkie Liczniki [ChargeNoir] tej jednostki\n- Moc Końcowa +1 za każde 3 zużytego Licznika [ChargeNoir]\n- zadaje +(zużyte Liczniki [ChargeNoir] x 5)% obrażeń\n<color=#ff6000><mark=#ff000040><b><u>- zyskuje 1 [NoirField]</u></b></mark></color>\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

69. [AI · desc] 이 스킬을 사용하기 전까지 흐트러지지 않음\n<color=#ff6000><mark=#ff000040><b><u>[StartBattle] [NoirShieldUp] 999 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150606].levelList[level=1].desc
   EN: Cannot be Staggered before using this Skill\n<color=#ff6000><mark=#ff000040><b><u>[StartBattle] Gain 999 [NoirShieldUp]</u></b></mark></color>
   PL: nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n<color=#ff6000><mark=#ff000040><b><u>[StartBattle] zyskuje 999 [NoirShieldUp]</u></b></mark></color>

70. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음. 이 스킬을 사용하기 전까지 흐트러지지 않음\n[WhenUse] 자신의 [NoirShieldUp] 100당 최종 위력 +1\n[WhenUse] 대상이 [NoirShieldPiece]을 보유하고 있으면, 합 위력 -5\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150608].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed; Cannot be Staggered before using this Skill\n[WhenUse] Final Power +1 for every 100 [NoirShieldUp] on self\n[WhenUse] If target has [NoirShieldPiece], Clash Power -5\n[DefeatDuel] This Skill deals -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] End this turn
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[WhenUse] Moc Końcowa +1 za każde 100 [NoirShieldUp] tej jednostki\n[WhenUse] jeżeli cel ma [NoirShieldPiece], Moc Starcia -5\n[DefeatDuel] ta Umiejętność zadaje -80% obrażeń, a jej obrażenia nie Przełamują celu\n[EndSkill] kończy tę turę

71. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음. 이 스킬을 사용하기 전까지 흐트러지지 않음\n\n[WhenUse] 자신의 [ChargeNoir] 횟수를 모두 소모\n- 소모값 3당 최종 위력 +1\n- 피해량 +(소모값 x5)%\n\n[WhenUse] 메인 타겟이 [NoirShieldPiece]을 보유하고 있으면, 합 위력 -5\n[WhenUse] 메인 타겟이 [NoirShieldPiece]이 없으면, 이 스킬 최종 위력 +5\n[DefeatDuel] 이 스킬 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150609].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed; Cannot be Staggered before using this Skill\n\n[WhenUse] Consume all [ChargeNoir] Count on self\n- Final Power -1 for every 3 [ChargeNoir] Count consumed\n- Deal +([ChargeNoir] Count consumed x 5)% damage\n\n[WhenUse] If the main target has [NoirShieldPiece], Clash Power -5\n[WhenUse] If the main target does not have [NoirShieldPiece], Final Power +5 for this Skill\n[DefeatDuel] This Skill deals -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] End this turn
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n\n[WhenUse] zużywa wszystkie Liczniki [ChargeNoir] tej jednostki\n- Moc Końcowa -1 za każde 3 zużytego Licznika [ChargeNoir]\n- zadaje +(zużyte Liczniki [ChargeNoir] x 5)% obrażeń\n\n[WhenUse] jeżeli główny cel ma [NoirShieldPiece], Moc Starcia -5\n[WhenUse] jeżeli główny cel nie ma [NoirShieldPiece], Moc Końcowa tej Umiejętności +5\n[DefeatDuel] ta Umiejętność zadaje -80% obrażeń, a jej obrażenia nie Przełamują celu\n[EndSkill] kończy tę turę

72. [AI · desc] [StartBattle] 다음 턴에 르누아르 아군 5명 소환 (자신을 제외한 전장의 아군 수는 5명을 초과할 수 없음)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=150610].levelList[level=1].desc
   EN: [StartBattle] Summon 5 Le Noir allies next turn (the number of other allies on the field cannot exceed 5)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] przywołuje w następnej turze 5 sojuszników Le Noir (łączna liczba pozostałych sojuszników na polu nie może przekroczyć 5)\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

73. [AI · desc] - 다음 턴에 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].coinlist[#3].coindescs[#5].desc
   EN: - Become Staggered next turn
   PL: - w następnej turze Przełamuje cel

74. [AI · desc] [WideAreaRampage]\n속도와 상관없이 이 스킬과 합을 할 수 있음\n자신의 [ChargeKhaki] 위력 2당 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [ChargeKhaki] 횟수 전부 소모하여, 소모한 [ChargeKhaki] 횟수 1당 피해량 +5%\n[WhenUse] 메인 타겟의 [Laceration] 위력과 [Laceration] 횟수의 합 3당 코인 위력 +1 (최대 3)\n[DefeatDuel]\n- [AttackDmgDown] 10, [Paralysis] 4 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkillAll] <color=#ff6000><mark color=#ff000040><b><u>이번 턴 종료</color></mark></b></u>
   źródło: Skills_Abnormality-a1c10p2.json :: dataList[id=151905].levelList[level=1].desc
   EN: [WideAreaRampage]\nCan Clash with this Skill regardless of Speed\nFinal Power +1 for every 2 [ChargeKhaki] Potency on self (max 3)\n[WhenUse] Consume all [ChargeKhaki] Count on self and deal +5% damage for every [ChargeKhaki] Count consumed\n[WhenUse] Coin Power +1 for every 3 ([Laceration] Potency + [Laceration] Count) on the main target (max 3)\n[DefeatDuel]\n- Gain 10 [AttackDmgDown] and 4 [Paralysis]\n- This Skill cannot Stagger the target\n[EndSkillAll] <color=#ff6000><mark color=#ff000040><b><u>End this turn</color></mark></b></u>
   PL: [WideAreaRampage]\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\nMoc Końcowa +1 za każde 2 Siły [ChargeKhaki] tej jednostki (maks. 3)\n[WhenUse] zużywa wszystkie Liczniki [ChargeKhaki] tej jednostki i zadaje +5% obrażeń za każde 1 zużytego Licznika [ChargeKhaki]\n[WhenUse] Moc Monety +1 za każde 3 (Siła [Laceration] + Licznik [Laceration]) głównego celu (maks. 3)\n[DefeatDuel]\n- zyskuje 10 [AttackDmgDown] i 4 [Paralysis]\n- obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkillAll] <color=#ff6000><mark color=#ff000040><b><u>kończy tę turę</u></b></mark></color>

75. [AI · desc] [WhenUse]\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +1 (최대 4)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 10 이상이면, 합 위력 +1\n[WhenUse] 자신의 [ChargeNoir] 횟수 3 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148501].levelList[level=1].desc
   EN: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +1 for every Candle of Retribution on the field</u></b></mark></color> (max 4)\n- At 10+ [ChargeNoir] Count, Clash Power +1\n[WhenUse] Gain +3 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +1 za każdą 1 Candle of Retribution na polu</u></b></mark></color> (maks. 4)\n- przy 10+ Licznika [ChargeNoir] Moc Starcia +1\n[WhenUse] zyskuje 3 Licznika [ChargeNoir]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

76. [AI · desc] [WhenUse]\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 5 소모하여 최종 위력 +2\n[WhenUse] 자신의 [ChargeNoir] 횟수 5 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148502].levelList[level=1].desc
   EN: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field</u></b></mark></color> (max 8)\n- At 15+ [ChargeNoir] Count, consume 5 [ChargeNoir] Count to gain Final Power +2\n[WhenUse] Gain +5 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse]\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Candle of Retribution na polu</u></b></mark></color> (maks. 8)\n- przy 15+ Licznika [ChargeNoir] zużywa 5 Licznika [ChargeNoir], aby zyskać Moc Końcową +2\n[WhenUse] zyskuje 5 Licznika [ChargeNoir]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

77. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BeforeAttack] 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 수만큼 공격 가중치 증가 (최대 2)</u></b></mark></color>\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +50%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 10 소모하여 코인 위력 +1\n[DefeatDuel] [Paralysis] 3 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148503].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>Gain +(# of Candle of Retribution on the field) Atk Weight (max 2)</u></b></mark></color>\n[WhenUse]\n- If the main target <color=#ff6000><mark=#ff000040><b><u>has 1 Speed</u></b></mark></color>, deal +50% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- At 15+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Coin Power +1\n[DefeatDuel] Gain 3 [Paralysis], deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>zyskuje Wagę Ataku równą liczbie Candle of Retribution na polu (maks. 2)</u></b></mark></color>\n[WhenUse]\n- jeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>Szybkość 1</u></b></mark></color>, zadaje +50% obrażeń\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Candle of Retribution na polu (maks. 8)</u></b></mark></color>\n- przy 15+ Licznika [ChargeNoir] zużywa 10 Licznika [ChargeNoir], aby zyskać Moc Monety +1\n[DefeatDuel] zyskuje 3 [Paralysis], zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

78. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BeforeAttack] 전장의 형벌 촛대 수만큼 공격 가중치 증가 (최대 4)\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +100%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -3\n- 자신의 [ChargeNoir] 횟수가 15 이상이면, 10 소모하여 최종 위력 +1, 코인 위력 +1\n[DefeatDuel] [Paralysis] 4 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148504].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[BeforeAttack] Gain +(# of Candle of Retribution on the field) Atk Weight (max 4)\n[WhenUse]\n- If the main target <color=#ff6000><mark=#ff000040><b><u>has 1 Speed</u></b></mark></color>, deal +100% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- If there are no Candle of Retribution on the field, Clash Power -3\n- At 15+ [ChargeNoir] Count, consume 10 [ChargeNoir] Count to gain Final Power +1 and Coin Power +1\n[DefeatDuel] Gain 4 [Paralysis], deal -50% damage, and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[BeforeAttack] zyskuje Wagę Ataku równą liczbie Candle of Retribution na polu (maks. 4)\n[WhenUse]\n- jeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>Szybkość 1</u></b></mark></color>, zadaje +100% obrażeń\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Candle of Retribution na polu (maks. 8)</u></b></mark></color>\n- jeżeli na polu nie ma Candle of Retribution, Moc Starcia -3\n- przy 15+ Licznika [ChargeNoir] zużywa 10 Licznika [ChargeNoir], aby zyskać Moc Końcową +1 i Moc Monety +1\n[DefeatDuel] zyskuje 4 [Paralysis], zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

79. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>속도가 1</u></b></mark></color>이면, 피해량 +100%\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>형벌 촛대 1당, 최종 위력 +2 (최대 8)</u></b></mark></color>\n- 전장에 형벌 촛대가 없으면, 합 위력 -5\n- 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 4 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148505].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- If the main target has <color=#ff6000><mark=#ff000040><b><u>1 Speed</u></b></mark></color>, deal +100% damage\n- <color=#ff6000><mark=#ff000040><b><u>Final Power +2 for every Candle of Retribution on the field (max 8)</u></b></mark></color>\n- If there are no Candle of Retribution on the field, Clash Power -5\n- If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 4 [Paralysis], deal -50% damage, and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- jeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>Szybkość 1</u></b></mark></color>, zadaje +100% obrażeń\n- <color=#ff6000><mark=#ff000040><b><u>Moc Końcowa +2 za każdą 1 Candle of Retribution na polu (maks. 8)</u></b></mark></color>\n- jeżeli na polu nie ma Candle of Retribution, Moc Starcia -5\n- jeżeli ta jednostka ma Liczniki [ChargeNoir], zużywa wszystkie [ChargeNoir] tej jednostki, aby zyskać Moc Monety +2\n[DefeatDuel] zyskuje 4 [Paralysis], zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

80. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>간수의 체력이 50% 이하</u></b></mark></color>면,\n이 스킬의 <color=#ff6000><mark=#ff000040><b><u>첫 번째 코인이 [SuperCoin]</u></b></mark></color>으로 변경됨\n대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 9</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2</u></b></mark></color>\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[WhenUse] [Breath] 1 얻음, 자신의 [Breath] 횟수 1 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148601].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>If the Warden is at 50% or lower HP</u></b></mark></color>, convert the <color=#ff6000><mark=#ff000040><b><u>first Coin of this Skill into an [SuperCoin]</u></b></mark></color>\nIf target has <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionSecondPhase], Final Power +2</u></b></mark></color>\n[WhenUse] Gain +4 [ChargeNoir] Count\n[WhenUse] Gain 1 [Breath] and +1 [Breath] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>jeżeli HP The Warden wynosi 50% lub mniej</u></b></mark></color>, pierwsza <color=#ff6000><mark=#ff000040><b><u>Moneta tej Umiejętności zamienia się w [SuperCoin]</u></b></mark></color>\njeżeli cel ma <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionSecondPhase], Moc Końcowa +2</u></b></mark></color>\n[WhenUse] zyskuje 4 Licznika [ChargeNoir]\n[WhenUse] zyskuje 1 [Breath] i 1 Licznika [Breath]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

81. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>간수의 체력이 50% 이하</u></b></mark></color>면,\n이 스킬의 <color=#ff6000><mark=#ff000040><b><u>첫 번째 코인이 [SuperCoin]</u></b></mark></color>으로 변경됨\n대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3</u></b></mark></color>\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 2 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148602].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>If the Warden is at 50% or lower HP</u></b></mark></color>, convert the <color=#ff6000><mark=#ff000040><b><u>first Coin of this Skill into an [SuperCoin]</u></b></mark></color>\nIf target has <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionSecondPhase], Final Power +2/+3</u></b></mark></color>\n[WhenUse] Gain +4 [ChargeNoir] Count\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: <color=#ff6000><mark=#ff000040><b><u>jeżeli HP The Warden wynosi 50% lub mniej</u></b></mark></color>, pierwsza <color=#ff6000><mark=#ff000040><b><u>Moneta tej Umiejętności zamienia się w [SuperCoin]</u></b></mark></color>\njeżeli cel ma <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionSecondPhase], Moc Końcowa +2/+3</u></b></mark></color>\n[WhenUse] zyskuje 4 Licznika [ChargeNoir]\n[WhenUse] zyskuje 2 [Breath] i 2 Licznika [Breath]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

82. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[BeforeAttack] 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 5/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>공격 가중치 +1/+3</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 3 얻음, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148603].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf the main target has <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionSecondPhase], Final Power +2/+3/+5</u></b></mark></color>\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>If the main target has 5+/9+ [ConfessionSecondPhase], gain +1/+3 Atk Weight</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 3 [Paralysis], deal -50% damage, and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionSecondPhase], Moc Końcowa +2/+3/+5</u></b></mark></color>\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>jeżeli główny cel ma 5+/9+ [ConfessionSecondPhase], zyskuje +1/+3 Wagi Ataku</u></b></mark></color>\n[WhenUse] jeżeli ta jednostka ma Liczniki [ChargeNoir], zużywa wszystkie [ChargeNoir] tej jednostki, aby zyskać Moc Monety +2\n[DefeatDuel] zyskuje 3 [Paralysis], zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

83. [AI · desc] 대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 9</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2</u></b></mark></color>\n[WhenUse] [SpreadingVoiceSecondPhase] 최대 15 소모\n- 최종 위력 +1, 피해량 +15%\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148605].levelList[level=1].desc
   EN: If target has <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionSecondPhase], Final Power +2</u></b></mark></color>\n[WhenUse] Consume up to 15 [SpreadingVoiceSecondPhase]\n- Final Power +1, deal +15% damage\n[WhenUse] Gain +4 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: jeżeli cel ma <color=#ff6000><mark=#ff000040><b><u>9 [ConfessionSecondPhase], Moc Końcowa +2</u></b></mark></color>\n[WhenUse] zużywa do 15 [SpreadingVoiceSecondPhase]\n- Moc Końcowa +1, zadaje +15% obrażeń\n[WhenUse] zyskuje 4 Licznika [ChargeNoir]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

84. [AI · desc] 대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3</u></b></mark></color>\n[WhenUse] [SpreadingVoiceSecondPhase] 최대 15 소모\n- 최종 위력 +2, 피해량 +30%\n[WhenUse] 자신의 [ChargeNoir] 횟수 4 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148606].levelList[level=1].desc
   EN: If target has <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionSecondPhase], Final Power +2/+3</u></b></mark></color>\n[WhenUse] Consume up to 15 [SpreadingVoiceSecondPhase]\n- Final Power +2, deal +30% damage\n[WhenUse] Gain +4 [ChargeNoir] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: jeżeli cel ma <color=#ff6000><mark=#ff000040><b><u>6+/9+ [ConfessionSecondPhase], Moc Końcowa +2/+3</u></b></mark></color>\n[WhenUse] zużywa do 15 [SpreadingVoiceSecondPhase]\n- Moc Końcowa +2, zadaje +30% obrażeń\n[WhenUse] zyskuje 4 Licznika [ChargeNoir]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

85. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n대상의 수비 스킬을 발동시키지 않음\n이 스킬을 사용하기 전까지 흐트러지지 않음\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionSecondPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [GoldenFabricWarderSecondPhase]가 있으면,</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- 최종 위력 -5, 합 위력 -5</u></b></mark></color>\n[WhenUse] [SpreadingVoiceSecondPhase] 최대 40 소모\n- 최종 위력 +3, 피해량 +50%\n[WhenUse] 피해량 +(보유한 [SpreadingVoiceSecondPhase])%. 공격 종료 시, 보유한 [SpreadingVoiceSecondPhase] 전부 소모\n- <color=#ff6000><mark=#ff000040><b><u>합 패배 시, 이 효과가 발동하지 않음</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 5 얻음, 피해량 -75%, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill]\n- 다음 턴에 [Vulnerable] 2 얻음\n- 이번 턴 종료
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148607].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nThis Skill does not trigger the target's Defense Skill\nCannot be Staggered before using this Skill\nIf the main target has <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionSecondPhase], Final Power +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [GoldenFabricWarderSecondPhase]:</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- Final Power -5, Clash Power -5</u></b></mark></color>\n[WhenUse] Consume up to 40 [SpreadingVoiceSecondPhase] to:\n- Gain Final Power +3\n- Deal +50% damage\n[WhenUse] Deal +([SpreadingVoiceSecondPhase] Stack)% damage; at Attack End, consume all [SpreadingVoiceSecondPhase] on self\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose, this effect does not activate</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 5 [Paralysis], deal -75% damage, and damage dealt by this Skill cannot Stagger the target\n[EndSkill]\n- Gain 2 [Vulnerable] next turn\n- End this turn
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\nta Umiejętność nie uruchamia Umiejętności obrony celu\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\njeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionSecondPhase], Moc Końcowa +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>jeżeli główny cel ma [GoldenFabricWarderSecondPhase]:</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>- Moc Końcowa -5, Moc Starcia -5</u></b></mark></color>\n[WhenUse] zużywa do 40 [SpreadingVoiceSecondPhase]:\n- zyskuje Moc Końcową +3\n- zadaje +50% obrażeń\n[WhenUse] zadaje +(Stosy [SpreadingVoiceSecondPhase])% obrażeń; po zakończeniu ataku zużywa wszystkie [SpreadingVoiceSecondPhase] tej jednostki\n- <color=#ff6000><mark=#ff000040><b><u>po przegranej w Starciu ten efekt się nie uruchamia</u></b></mark></color>\n[WhenUse] jeżeli ta jednostka ma Liczniki [ChargeNoir], zużywa wszystkie [ChargeNoir] tej jednostki, aby zyskać Moc Monety +2\n[DefeatDuel] zyskuje 5 [Paralysis], zadaje -75% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill]\n- zyskuje 2 [Vulnerable] w następnej turze\n- kończy tę turę

86. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderSecondPhase]을 보유한 수감자</u></b></mark></color>는 속도에 상관없이 <color=#ff6000><mark=#ff000040><b><u>이 스킬과 합을 진행</u></b></mark></color>할 수 있음\n[RestrainingNailSecondPhase]를 보유한 수감자를 우선으로 지정\n대상의 수비 스킬을 발동시키지 않음\n이 스킬을 사용하기 전까지 흐트러지지 않음\n[WhenUse] 대상에게 <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderSecondPhase]이 있으면, 합 위력 -15</u></b></mark></color>\n[DefeatDuel] 다음 턴에 [Vulnerable] 5 얻음\n[EndBattle] [SpreadingVoiceSecondPhase] 전부 소모
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148608].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Sinners that have [GoldenHideWarderSecondPhase] can Clash with this Skill</u></b></mark></color> regardless of Speed\nPrioritizes Sinners that have [RestrainingNailSecondPhase]\nDoes not trigger the target's Defense Skill\nCannot be Staggered before using this Skill\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If target has [GoldenHideWarderSecondPhase], Clash Power -15</u></b></mark></color>\n[DefeatDuel] Gain 5 [Vulnerable] next turn\n[EndBattle] Consume all [SpreadingVoiceSecondPhase] on self
   PL: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Grzesznicy mający [GoldenHideWarderSecondPhase] mogą stoczyć Starcie z tą Umiejętnością</u></b></mark></color> niezależnie od Szybkości\npriorytet: Grzesznicy mający [RestrainingNailSecondPhase]\nta Umiejętność nie uruchamia Umiejętności obrony celu\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[WhenUse] jeżeli cel ma <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderSecondPhase], Moc Starcia -15</u></b></mark></color>\n[DefeatDuel] zyskuje 5 [Vulnerable] w następnej turze\n[EndBattle] zużywa wszystkie [SpreadingVoiceSecondPhase] tej jednostki

87. [AI · desc] [WhenUse] 자신의 [ChargeNoir] 횟수 2 증가\n[WhenUse] [Breath] 1 얻음, 자신의 [Breath] 횟수 2 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148609].levelList[level=1].desc
   EN: [WhenUse] Gain +2 [ChargeNoir] Count\n[WhenUse] Gain 1 [Breath] and +2 [Breath] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] zyskuje 2 Licznika [ChargeNoir]\n[WhenUse] zyskuje 1 [Breath] i 2 Licznika [Breath]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

88. [AI · desc] [WhenUse] 자신의 [ChargeNoir] 횟수 2 증가\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 1 증가\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148610].levelList[level=1].desc
   EN: [WhenUse] Gain +2 [ChargeNoir] Count\n[WhenUse] Gain 2 [Breath] and +1 [Breath] Count\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] zyskuje 2 Licznika [ChargeNoir]\n[WhenUse] zyskuje 2 [Breath] i 1 Licznika [Breath]\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

89. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[BeforeAttack] 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 5/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>공격 가중치 +1/+3</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 3 얻음, 피해량 -75%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148703].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf the main target has <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionThirdPhase], Final Power +2/+3/+5</u></b></mark></color>\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>If the main target has 5+/9+ [ConfessionThirdPhase], gain +1/+3 Atk Weight</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 3 [Paralysis], deal -75% damage, and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionThirdPhase], Moc Końcowa +2/+3/+5</u></b></mark></color>\n[BeforeAttack] <color=#ff6000><mark=#ff000040><b><u>jeżeli główny cel ma 5+/9+ [ConfessionThirdPhase], zyskuje +1/+3 Wagi Ataku</u></b></mark></color>\n[WhenUse] jeżeli ta jednostka ma Liczniki [ChargeNoir], zużywa wszystkie [ChargeNoir] tej jednostki, aby zyskać Moc Monety +2\n[DefeatDuel] zyskuje 3 [Paralysis], zadaje -75% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

90. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n대상의 수비 스킬을 발동시키지 않음\n이 스킬을 사용하기 전까지 흐트러지지 않음\n대상의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase] 1당, 피해량 +5%</u></b></mark></color> (대상 별로 판정)\n메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>[ConfessionThirdPhase]가 3/6/9 이상</u></b></mark></color>이면, <color=#ff6000><mark=#ff000040><b><u>최종 위력 +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [GoldenFabricWarderThirdPhase]가 있으면,\n- 최종 위력 -5, 합 위력 -5</u></b></mark></color>\n- 이 스킬로 타겟된 모든 대상이 <color=#ff6000><mark=#ff000040><b><u>최대 체력 50%만큼 보호막 얻음.</u></b></mark></color> 공격 종료 시, 이 효과로 얻은 보호막 수치만큼 수감자가 보유한 보호막에서 차감함\n[WhenUse] [SpreadingVoiceThirdPhase] 최대 40 소모\n- 최종 위력 +3, 피해량 +50%\n[WhenUse] 피해량 +(보유한 [SpreadingVoiceThirdPhase])%. 공격 종료 시, 보유한 [SpreadingVoiceThirdPhase] 전부 소모\n- <color=#ff6000><mark=#ff000040><b><u>합 패배 시, 이 효과가 발동하지 않음</u></b></mark></color>\n[WhenUse] 자신에게 [ChargeNoir] 횟수가 있으면, 전부 소모하여 코인 위력 +2\n[DefeatDuel] [Paralysis] 5 얻음, 피해량 -90%, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill]\n- 다음 턴에 [Vulnerable] 2 얻음\n- 이번 턴 종료
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148707].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nThis Skill does not trigger the target's Defense Skill\nCannot be Staggered before using this Skill\nDeal +5% damage for every [ConfessionThirdPhase] on target (against each target separately)\n<color=#ff6000><mark=#ff000040><b><u>If the main target has 3+/6+/9+ [ConfessionThirdPhase], Final Power +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [GoldenFabricWarderThirdPhase]:\n- Final Power -5\n- Clash Power -5</u></b></mark></color>\n- All targets of this Skill <color=#ff6000><mark=#ff000040><b><u>gain Shield equal to 50% of their max HP, respectively</u></b></mark></color>; Shield gained from this effect is removed from the Sinner's total Shield at Attack End\n[WhenUse] Consume up to 40 [SpreadingVoiceThirdPhase] to:\n- Gain Final Power +3\n- Deal +50% damage\n[WhenUse] Deal +([SpreadingVoiceThirdPhase] Stack)% damage; at Attack End, consume all [SpreadingVoiceThirdPhase] on self\n- <color=#ff6000><mark=#ff000040><b><u>On Clash Lose, this effect does not activate</u></b></mark></color>\n[WhenUse] If this unit has [ChargeNoir] Count, consume all [ChargeNoir] Count on self to gain Coin Power +2\n[DefeatDuel] Gain 5 [Paralysis], deal -90% damage, and damage dealt by this Skill cannot Stagger the target\n[EndSkill]\n- Gain 2 [Vulnerable] next turn\n- End this turn
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\nta Umiejętność nie uruchamia Umiejętności obrony celu\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\nzadaje +5% obrażeń za każdą 1 [ConfessionThirdPhase] celu (rozpatrywane osobno dla każdego celu)\njeżeli główny cel ma <color=#ff6000><mark=#ff000040><b><u>3+/6+/9+ [ConfessionThirdPhase], Moc Końcowa +2/+3/+5</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>jeżeli główny cel ma [GoldenFabricWarderThirdPhase]:\n- Moc Końcowa -5\n- Moc Starcia -5</u></b></mark></color>\n- wszystkie cele tej Umiejętności <color=#ff6000><mark=#ff000040><b><u>zyskują Tarczę równą 50% ich Maks. HP, każdy osobno</u></b></mark></color>; po zakończeniu ataku Tarcza zyskana tym efektem zostaje odjęta od Tarczy Grzesznika\n[WhenUse] zużywa do 40 [SpreadingVoiceThirdPhase]:\n- zyskuje Moc Końcową +3\n- zadaje +50% obrażeń\n[WhenUse] zadaje +(Stosy [SpreadingVoiceThirdPhase])% obrażeń; po zakończeniu ataku zużywa wszystkie [SpreadingVoiceThirdPhase] tej jednostki\n- <color=#ff6000><mark=#ff000040><b><u>po przegranej w Starciu ten efekt się nie uruchamia</u></b></mark></color>\n[WhenUse] jeżeli ta jednostka ma Liczniki [ChargeNoir], zużywa wszystkie [ChargeNoir] tej jednostki, aby zyskać Moc Monety +2\n[DefeatDuel] zyskuje 5 [Paralysis], zadaje -90% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill]\n- zyskuje 2 [Vulnerable] w następnej turze\n- kończy tę turę

91. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderThirdPhase]을 보유한 수감자</u></b></mark></color>는 속도에 상관없이 <color=#ff6000><mark=#ff000040><b><u>이 스킬과 합을 진행</u></b></mark></color>할 수 있음\n[RestrainingNailThirdPhase]을 보유한 수감자를 우선으로 지정\n대상의 수비 스킬을 발동시키지 않음\n이 스킬을 사용하기 전까지 흐트러지지 않음\n[WhenUse] 대상에게 <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderThirdPhase]이 있으면, 합 위력 -15</u></b></mark></color>\n[DefeatDuel] 다음 턴에 [Vulnerable] 5 얻음\n[EndBattle] [SpreadingVoiceThirdPhase] 전부 소모
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148708].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Sinners that have [GoldenHideWarderThirdPhase] can Clash with this Skill</u></b></mark></color> regardless of Speed\nPrioritizes Sinners that have [RestrainingNailThirdPhase]\nDoes not trigger the target's Defense Skill\nCannot be Staggered before using this Skill\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If target has [GoldenHideWarderThirdPhase], Clash Power -15</u></b></mark></color>\n[DefeatDuel] Gain 5 [Vulnerable] next turn\n[EndBattle] Consume all [SpreadingVoiceThirdPhase] on self
   PL: <color=#ff6000><mark=#ff000040><b><u>[CantChangeTarget]</u></b></mark></color>\n- <color=#ff6000><mark=#ff000040><b><u>Grzesznicy mający [GoldenHideWarderThirdPhase] mogą stoczyć Starcie z tą Umiejętnością</u></b></mark></color> niezależnie od Szybkości\npriorytet: Grzesznicy mający [RestrainingNailThirdPhase]\nta Umiejętność nie uruchamia Umiejętności obrony celu\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[WhenUse] jeżeli cel ma <color=#ff6000><mark=#ff000040><b><u>[GoldenHideWarderThirdPhase], Moc Starcia -15</u></b></mark></color>\n[DefeatDuel] zyskuje 5 [Vulnerable] w następnej turze\n[EndBattle] zużywa wszystkie [SpreadingVoiceThirdPhase] tej jednostki

92. [AI · desc] 대상의 수비 스킬을 발동시키지 않음\n뫼르소 이외의 수감자를 우선으로 지정\n<color=#ff6000><mark=#ff000040><b><u>뫼르소와 합 진행 시,</u></b></mark></color> 합 위력 -20\n이 스킬을 사용하기 전까지 흐트러지지 않음\n[DefeatDuel] 이번 턴과 다음 턴에 [Vulnerable] 10 얻음\n[EndSkill] 신부가 합에서 패배했으면, <color=#ff6000><mark=#ff000040><b><u>신부가 현재 보유한 보호막이 50%만큼 감소</u></b></mark></color> (최소 0)
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=148709].levelList[level=1].desc
   EN: Does not trigger the target's Defense Skill\nPrioritizes Sinners other than Meursault\n<color=#ff6000><mark=#ff000040><b><u>In a Clash against Meursault</u></b></mark></color>, Clash Power -20\nCannot be Staggered before using this Skill\n[DefeatDuel] Gain 10 [Vulnerable] this turn and next turn\n[EndSkill] If the Chaplain lost the Clash, <color=#ff6000><mark=#ff000040><b><u>the Chaplain loses 50% of its current Shield</u></b></mark></color> (min 0)
   PL: ta Umiejętność nie uruchamia Umiejętności obrony celu\npriorytet: Grzesznicy inni niż Meursault\n<color=#ff6000><mark=#ff000040><b><u>w Starciu z Meursaultem</u></b></mark></color> Moc Starcia -20\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[DefeatDuel] zyskuje 10 [Vulnerable] w tej turze i następnej\n[EndSkill] jeżeli The Chaplain przegrał Starcie, <color=#ff6000><mark=#ff000040><b><u>The Chaplain traci 50% swojej aktualnej Tarczy</u></b></mark></color> (min. 0)

93. [AI · desc] [WhenUse] 메인 타겟의 [Laceration]이 6 이상이면, 코인 위력 +1\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] 메인 타겟에게 [Laceration]이 없다면,</u></b></mark></color> 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151701].levelList[level=1].desc
   EN: [WhenUse] If the main target has 6+ [Laceration], Coin Power +1\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] If the main target does not have [Laceration]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli główny cel ma 6+ [Laceration], Moc Monety +1\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] jeżeli główny cel nie ma [Laceration],</u></b></mark></color> wszystkie Monety tej Umiejętności zamieniają się w [SuperCoin]y\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

94. [AI · desc] [EndCoin] 대상의 흐트러짐 상태 해제
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151705].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [EndCoin] Recover target from Stagger
   PL: [EndCoin] przywraca cel z Przełamania

95. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>전장의 르루주 고위 스태프 1명당, 정신력 15 회복, 합 위력 +2</u></b></mark></color>\n[WhenUse] 르루주 고위 스태프가 <color=#ff6000><mark=#ff000040><b><u>모두 사망한 상태</u></b></mark></color>이면, 합 위력 -3\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] 1 얻음.</u></b></mark></color> 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 메인 타겟의 [BuffetScruple]을 [BuffetResolve]으로 변경
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151706].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Heal 15 SP and gain Clash Power +2 for every Le Rouge Senior Staff</u></b></mark></color> on the field\n[WhenUse] If <color=#ff6000><mark=#ff000040><b><u>all Le Rouge Senior Staff are defeated</u></b></mark></color>, Clash Power -3\n[DefeatDuel] \n- <color=#ff6000><mark=#ff000040><b><u>Gain 1 [BuffetDream].</u></b></mark></color>\n- Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Convert [BuffetScruple] on the main target into [BuffetResolve]
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>przywraca 15 SP i zyskuje Moc Starcia +2 za każdego Le Rouge Senior Staff na polu</u></b></mark></color>\n[WhenUse] jeżeli <color=#ff6000><mark=#ff000040><b><u>wszyscy Le Rouge Senior Staff zostali pokonani</u></b></mark></color>, Moc Starcia -3\n[DefeatDuel]\n- <color=#ff6000><mark=#ff000040><b><u>zyskuje 1 [BuffetDream].</u></b></mark></color>\n- zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] zamienia [BuffetScruple] głównego celu w [BuffetResolve]

96. [AI · desc] [StartBattle] <color=#ff6000><mark=#ff000040><b><u>[BuffetRouge]가 있으면</u></b></mark></color>, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 메인 타겟의 [Laceration] 4당, 코인 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [BuffetScruple]이 있으면</u></b></mark></color>, 가중치 -2\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 메인 타겟의 [BuffetScruple] 제거
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151708].levelList[level=1].desc
   EN: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [BuffetRouge]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse] Coin Power +1 for every 4 [Laceration] on the main target (max 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [BuffetScruple], lose 2 Atk Weight</u></b></mark></color>\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Remove [BuffetScruple] on the main target
   PL: [StartBattle] <color=#ff6000><mark=#ff000040><b><u>jeżeli ta jednostka ma [BuffetRouge],</u></b></mark></color> wszystkie Monety tej Umiejętności zamieniają się w [SuperCoin]y\n[WhenUse] Moc Monety +1 za każde 4 [Laceration] na głównym celu (maks. 2)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>jeżeli główny cel ma [BuffetScruple],</u></b></mark></color> traci 2 Wagi Ataku\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] usuwa [BuffetScruple] głównego celu

97. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[BuffetDream]이 5 미만이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [BuffetScruple]이 있으면</u></b></mark></color>, 코인 위력 -3\n[WhenUse] 메인 타겟의 [Laceration] 4당, 최종 위력 +1 (최대 3)\n[DefeatDuel] 피해량 -95%, 이 스킬 피해로 대상이 흐트러지지 않고 <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] 1 얻음</u></b></mark></color>
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151709].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nCannot be Staggered before using this Skill\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If this unit has fewer than 5 [BuffetDream], convert all Coins on this Skill to [SuperCoin]</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the main target has [BuffetScruple]</u></b></mark></color>, Coin Power -3\n[WhenUse] Final Power +1 for every 4 [Laceration] on the main target (max 3)\n[DefeatDuel] Deal -95% damage, damage dealt by this Skill cannot Stagger the target, <color=#ff6000><mark=#ff000040><b><u>and gain 1 [BuffetDream]</u></b></mark></color>
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>jeżeli ta jednostka ma mniej niż 5 [BuffetDream], wszystkie Monety tej Umiejętności zamieniają się w [SuperCoin]</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>jeżeli główny cel ma [BuffetScruple],</u></b></mark></color> Moc Monety -3\n[WhenUse] Moc Końcowa +1 za każde 4 [Laceration] na głównym celu (maks. 3)\n[DefeatDuel] zadaje -95% obrażeń, obrażenia z tej Umiejętności nie Przełamują celu, <color=#ff6000><mark=#ff000040><b><u>a zyskuje 1 [BuffetDream]</u></b></mark></color>

98. [AI · desc] [DuelCounter]\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WhenUse] 모든 적이 보유한 <color=#ff6000><mark=#ff000040><b><u>[BoneNail]의 합 5당, 가중치 +1</u></b></mark></color> (최대 3)\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151710].levelList[level=1].desc
   EN: [DuelCounter]\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Gain +1 Atk Weight for every 5 total sum of [BoneNail] on all enemies</u></b></mark></color> (max 3)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DuelCounter]\n[WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>zyskuje Wagę Ataku +1 za każde 5 łącznej sumy [BoneNail] wszystkich wrogów</u></b></mark></color> (maks. 3)\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

99. [AI · desc] [WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 2)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] 대상에게 [Laceration]이 없다면,</u></b></mark></color> 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151711].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] If target does not have [Laceration]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Końcowa +1 za każde 4 [Laceration] celu (maks. 2)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] jeżeli cel nie ma [Laceration],</u></b></mark></color> wszystkie Monety tej Umiejętności zamieniają się w [SuperCoin]y\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

100. [AI · desc] [WhenUse] 대상의 [Laceration] 4당, 최종 위력 +1 (최대 3)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] 대상에게 [Laceration]이 없다면,</u></b></mark></color> 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151712].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] If target does not have [Laceration]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Końcowa +1 za każde 4 [Laceration] celu (maks. 3)\n<color=#ff6000><mark=#ff000040><b><u>[WhenUse] jeżeli cel nie ma [Laceration],</u></b></mark></color> wszystkie Monety tej Umiejętności zamieniają się w [SuperCoin]y\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

101. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>메인 타겟에게 [BuffetScruple]이 있으면</u></b></mark></color>, 자신의 정신력 20 감소, 코인 위력 -3\n[DefeatDuel] <color=#ff6000><mark=#ff000040><b><u>[BuffetDream] 1 얻음</u></b></mark></color>. 피해량 -80%, 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 메인 타겟의 [BuffetScruple]을 [BuffetResolve]으로 변경
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=151713].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n\n[WhenUse] If <color=#ff6000><mark=#ff000040><b><u>the main target has [BuffetScruple]</u></b></mark></color>, lose 20 SP and Coin Power -3\n[DefeatDuel] \n- <color=#ff6000><mark=#ff000040><b><u>Gain 1 [BuffetDream].</u></b></mark></color>\n- Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Convert [BuffetScruple] on the main target into [BuffetResolve]
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n\n[WhenUse] jeżeli <color=#ff6000><mark=#ff000040><b><u>główny cel ma [BuffetScruple]</u></b></mark></color>, traci 20 SP i Moc Monety -3\n[DefeatDuel]\n- <color=#ff6000><mark=#ff000040><b><u>zyskuje 1 [BuffetDream].</u></b></mark></color>\n- zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] zamienia [BuffetScruple] głównego celu w [BuffetResolve]

102. [AI · desc] [StartBattle] 자신의 현재 체력이 최대 체력의 50% 미만이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하여 코인 위력 +1\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152103].levelList[level=1].desc
   EN: [StartBattle] If this unit has less than 50% HP, convert all Coins on this Skill to [SuperCoin]\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[WhenUse] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count to gain Coin Power +1\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] przy HP tej jednostki poniżej 50% Maks. HP, wszystkie Monety tej Umiejętności zamieniają się w [SuperCoin]\n[WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1\n[WhenUse] przy 10+ Licznika [ChargeRouge] zużywa 10 Licznika [ChargeRouge], aby zyskać Moc Monety +1\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

103. [AI · desc] [StartBattle] 자신의 현재 체력이 최대 체력의 50% 미만이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [ChargeRouge] 횟수가 10 이상이면, [ChargeRouge] 횟수를 10 소모하여 코인 위력 +1\n[WinDuel] 자신의 [ChargeRouge] 횟수 10 증가\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152104].levelList[level=1].desc
   EN: [StartBattle] If this unit has less than 50% HP, convert all Coins on this Skill to [SuperCoin]\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[WhenUse] At 10+ [ChargeRouge] Count, consume 10 [ChargeRouge] Count to gain Coin Power +1\n[WinDuel] Gain +10 [ChargeRouge] Count\n[DefeatDuel] Deal -80% damage; damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] przy HP tej jednostki poniżej 50% Maks. HP, wszystkie Monety tej Umiejętności zamieniają się w [SuperCoin]\n[WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1\n[WhenUse] przy 10+ Licznika [ChargeRouge] zużywa 10 Licznika [ChargeRouge], aby zyskać Moc Monety +1\n[WinDuel] zyskuje 10 Licznika [ChargeRouge]\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

104. [AI · desc] [WhenUse] 자신의 [ChargeKhaki] 횟수 3 증가\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152202].levelList[level=1].desc
   EN: [WhenUse] Gain +3 [ChargeKhaki] Count\n[WhenUse] Gain +2 [Breath] Count\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] zyskuje 3 Licznika [ChargeKhaki]\n[WhenUse] zyskuje 2 Licznika [Breath]\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

105. [AI · desc] [WhenUse] 자신의 [ChargeKhaki] 횟수를 전부 소모하여, 소모한 횟수 3당 피해량 +25% (최대 50%)\n[WhenUse] 자신의 [ChargeKhaki] 횟수 3 증가\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152203].levelList[level=1].desc
   EN: [WhenUse] Consume all [ChargeKhaki] Count on self to deal +25% damage for every 3 [ChargeKhaki] Count consumed (max 50%)\n[WhenUse] Gain +3 [ChargeKhaki] Count\n[WhenUse] Gain +2 [Breath] Count\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] zużywa wszystkie [ChargeKhaki] tej jednostki, zadając +25% obrażeń za każde 3 zużyte Liczniki [ChargeKhaki] (maks. 50%)\n[WhenUse] zyskuje 3 Licznika [ChargeKhaki]\n[WhenUse] zyskuje 2 Licznika [Breath]\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

106. [AI · desc] [WhenUse] 자신의 특수 [Charge] (위력 + 횟수) 합 4당 최종 위력 +1 (최대 3)\n[WhenUse] 모든 대상의 부정적인 효과 종류 합 2개당 피해량 +10% (최대 50%, 대상마다 중복되는 효과는 별개로 취급)\n<color=#ff6000><mark color=#ff000040><b><u>[WinDuel] 다음 턴에 [JeanneCheat] 1 부여</color></mark></b></u>\n[DefeatDuel] 피해량 -80%, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c10p3.json :: dataList[id=152406].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 4 Unique [Charge] (Potency + Count) on self (max 3)\n[WhenUse] Deal +10% damage for every 2 types of negative effects on all targets (max 50%; overlapping effects between units are counted separately)\n<color=#ff6000><mark color=#ff000040><b><u>[WinDuel] Inflict 1 [JeanneCheat] next turn</color></mark></b></u>\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Końcowa +1 za każde 4 Unikalnego [Charge] (Siła + Licznik) tej jednostki (maks. 3)\n[WhenUse] zadaje +10% obrażeń za każde 2 rodzaje negatywnych efektów na wszystkich celach (maks. 50%; nakładające się efekty między jednostkami rozpatrywane są osobno)\n<color=#ff6000><mark color=#ff000040><b><u>[WinDuel] nakłada 1 [JeanneCheat] w następnej turze</u></b></mark></color>\n[DefeatDuel] zadaje -80% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

107. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 30
   źródło: Skills_Abnormality-a1c5p2.json :: dataList[id=809909].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 30
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 30

108. [AI · desc] [CantDuel][CantChangeTarget]\n대상의 피해를 자신이 받음. 다음 턴에 흐트러짐.\n[AaCePcBa]이 없는 무작위 적에게 다음 턴에 표식 부여.\n[EndBattle] 모든 촛불 체력 최대치까지 회복
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810004].levelList[level=1].desc
   EN: [CantDuel][CantChangeTarget]\nTake damage in the target's place. Get staggered next turn.\nInflict Marked on a random enemy without [AaCePcBa].\n[EndBattle] All Candles heal to max HP
   PL: [CantDuel][CantChangeTarget]\nprzyjmuje obrażenia zamiast celu. Przechodzi w Przełamanie w następnej turze.\nnakłada w następnej turze Oznaczenie na losowego wroga bez [AaCePcBa].\n[EndBattle] przywraca wszystkie Candle do Maks. HP

109. [AI · name] 맹목
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810204].levelList[level=1].name
   EN: Blind Obsession
   PL: Ślepa Obsesja

110. [AI · desc] [CriticalOnSucceedAttack] 피해량의 50%만큼 대상의 첫번째 흐트러짐 구간을 손상
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810306].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=810404].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=810407].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [CriticalOnSucceedAttack] Raise target's first Stagger Threshold by 50% of damage dealt
   PL: [CriticalOnSucceedAttack] podnosi pierwszy Próg Przełamania celu o 50% zadanych obrażeń

111. [AI · desc] [OnSucceedAttack] 다음 턴에 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810307].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Stagger target next turn
   PL: [OnSucceedAttack] powoduje Przełamanie celu w następnej turze

112. [AI · desc] 이 스킬에서 크리티컬이 발생하면 호흡 횟수가 감소하지 않음.\n대상의 [Laceration]당 피해량 +5%\n[WhenUse] 자신에게 호흡이 없는 경우, 턴 종료 시 흐트러짐 상태가 됨.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810307].levelList[level=1].desc
   EN: This Skill does not consume Poise Count upon Critical Hit.\nDeal +5% damage for every [Laceration] on target\n[WhenUse] Staggered at Turn End if this unit does not have Poise on self.
   PL: przy trafieniu krytycznym tą Umiejętnością Licznik Oddechu nie maleje.\nzadaje +5% obrażeń za każde [Laceration] celu\n[WhenUse] jeżeli ta jednostka nie ma Oddechu, na koniec tury przechodzi w Przełamanie.

113. [AI · desc] [OnSucceedAttack] 다음 턴에 대상을 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810312].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Stagger target next turn
   PL: [OnSucceedAttack] powoduje Przełamanie celu w następnej turze

114. [AI · desc] [StartBattle] 퀴케그에게 다음 턴에 원호 방어 명령을 내림. 자신이 흐트러짐 상태가 되면 명령이 취소됨.
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810502].levelList[level=1].desc
   EN: [StartBattle] Order Queequeg to activate Assist Defense next turn. Order is canceled when this unit is Staggered.
   PL: [StartBattle] wydaje Queequeg rozkaz Obrony Wsparcia na następną turę. Rozkaz jest anulowany, gdy ta jednostka przechodzi w Przełamanie.

115. [AI · desc] [StartBattle] 스타벅에게 다음 턴에 원호 공격 명령을 내림. 자신이 흐트러짐 상태가 되면 명령이 취소됨.\n[WhenUse] 다음 턴에 사냥감의 징표 1 부여
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810503].levelList[level=1].desc
   EN: [StartBattle] Order Starbuck to activate Assist Attack next turn. Order is canceled when this unit is Staggered.\n[WhenUse] Apply 1 Prey Mark next turn
   PL: [StartBattle] wydaje Starbuck rozkaz uruchomienia Ataku Wsparcia w następnej turze. Rozkaz jest anulowany, gdy ta jednostka przechodzi w Przełamanie.\n[WhenUse] nakłada w następnej turze 1 Znak Ofiary

116. [AI · desc] [WhenUse] 정신력이 가장 낮은 아군 1명에게 거역할 수 없는 명령 을 내림\n[DefeatDuel] 정신력이 가장 낮은 아군 1명 흐트러짐 손상 20
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810509].levelList[level=1].desc
   EN: [WhenUse] Apply Undefiable Command to 1 ally with the lowest SP\n[DefeatDuel] Raise Stagger Threshold by 20 for 1 ally with the lowest SP
   PL: [WhenUse] wydaje Rozkaz Bez Dyskusji 1 sojusznikowi z najniższym SP\n[DefeatDuel] podnosi Próg Przełamania o 20 u 1 sojusznika z najniższym SP

117. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 30
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 30
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 30

118. [AI · desc] [OnSucceedAttack] 대상을 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality-a1c5p3.json :: dataList[id=810611].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Stagger target
   PL: [OnSucceedAttack] powoduje Przełamanie celu

119. [AI · name] 시체자루
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816605].levelList[level=1].name
   EN: Bodysack
   PL: Worek na Zwłoki

120. [AI · desc] [WhenUse] 대상의 [Laceration] 5당, 기본 위력 +1 (최대 4)\n[WhenUse] 대상의 부정적인 효과 수당 합 위력 +1 (최대 2)\n[DefeatDuel] 대상이 [AaCfPcBg]을 가지고 있다면, 다음 턴에 100만큼 흐트러짐 손상. 흐트러짐 수치가 없을 경우 0에 흐트러짐 수치를 만듦.
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=816606].levelList[level=1].desc
   EN: [WhenUse] Base Power +1 for every 5 [Laceration] on target (max 4)\n[WhenUse] Clash Power +1 for every negative effect on target (max 2)\n[DefeatDuel] If target has [AaCfPcBg], raise this unit's Stagger Threshold by 100 next turn. If this unit does not have a Stagger threshold, create a new Stagger threshold at 0.
   PL: [WhenUse] Moc Bazowa +1 za każde 5 [Laceration] celu (maks. 4)\n[WhenUse] Moc Starcia +1 za każdy negatywny efekt celu (maks. 2)\n[DefeatDuel] jeżeli cel ma [AaCfPcBg], zadaje celowi 100 obrażeń Przełamaniem w następnej turze. jeżeli cel nie ma Progu Przełamania, tworzy go na poziomie 0.

121. [AI · desc] [OnSucceedAttack] 대상에게 흐트러짐 바가 없다면, 200만큼 체력 피해를 줌.
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817105].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If the target does not have a Stagger Threshold, deal 200 HP damage.
   PL: [OnSucceedAttack] jeżeli cel nie ma Progu Przełamania, zadaje 200 obrażeń HP.

122. [AI · desc] [OnSucceedAttack] 200만큼 흐트러짐 손상
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817105].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 200
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 200

123. [AI · desc] [OnSucceedAttack] 흐트러짐 상태로 만듦.
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817110].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Stagger target.
   PL: [OnSucceedAttack] Przełamuje cel.

124. [AI · desc] [CantDuel]\n[StartBattle] 이번 턴에 [VibrationExplosion], 흐트러짐 손상 효과로 받는 흐트러짐 피해 + 100%\n[WhenUse] 다음 턴에 자신을 포함한 모든 아군에게 [Enhancement] 3, [AttackDmgUp] 3 부여
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817304].levelList[level=1].desc
   EN: [CantDuel]\n[StartBattle] +100% to the amount of Stagger Threshold raised from [VibrationExplosion] and any other Stagger Threshold raising effects\n[WhenUse] Apply 3 [Enhancement] and 3 [AttackDmgUp] to all allies, including this unit next turn
   PL: [CantDuel]\n[StartBattle] kwota podnoszenia Progu Przełamania przez [VibrationExplosion] i inne efekty podnoszące Próg Przełamania rośnie o 100%\n[WhenUse] nakłada 3 [Enhancement] i 3 [AttackDmgUp] wszystkim sojusznikom (łącznie z tą jednostką) w następnej turze

125. [AI · desc] [CantChangeTarget]\n[CantDuel]\n이번 턴동안 흐트러짐 상태가 되지 않음
   źródło: Skills_Abnormality-a1c6p3.json :: dataList[id=817310].levelList[level=1].desc
   EN: [CantChangeTarget]\n[CantDuel]\nDoes not get Staggered this turn
   PL: [CantChangeTarget]\n[CantDuel]\nnie przechodzi w Przełamanie w tej turze

126. [AI · desc] 흐트러지지 않은 아군을 우선으로 지정하며, 대상이 아군이면 합 위력 +10, 피해량이 항상 0으로 고정\n대상의 [Laceration] 3당 합 위력 +1 (최대 3)
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838101].levelList[level=1].desc ; dataList[id=838102].levelList[level=1].desc
   EN: Prioritize an unstaggered ally. If the target is an ally, gain Clash Power +10, and fix the damage to 0 at all times\nClash Power +1 for every 3 [Laceration] on the target (max 3)
   PL: priorytet: sojusznik niebędący w Przełamaniu; jeżeli celem jest sojusznik, Moc Starcia +10, a obrażenia są zawsze zerowe\nMoc Starcia +1 za każde 3 [Laceration] celu (maks. 3)

127. [AI · desc] [WhenUse] [BloodDinner]을 절반만큼 소모\n[WinDuel] 피해량이 (이 스킬로 소모한 [BloodDinner])%만큼 증가 (최대 150%)\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 정신력 -45로 감소
   źródło: Skills_Abnormality-a1c7p2.json :: dataList[id=838107].levelList[level=1].desc
   EN: [WhenUse] Consume half of [BloodDinner]\n[WinDuel] Deal +([BloodDinner] consumed by this Skill)% damage (max 150%)\n[DefeatDuel] Deal -50% damage, and the damage from this Skill does not Stagger the target\n[EndSkill] This unit's SP drops to -45
   PL: [WhenUse] zużywa połowę [BloodDinner]\n[WinDuel] zadaje +([BloodDinner] zużyte przez tę Umiejętność)% obrażeń (maks. 150%)\n[DefeatDuel] zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] SP tej jednostki spada do -45

128. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐 상태이거나 [ThornNoose]가 있으면, 피해량 +30%
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837605].levelList[level=1].coinlist[#3].coindescs[#2].desc
   EN: [OnSucceedAttack] If target is Staggered or has [ThornNoose], deal +30% damage
   PL: [OnSucceedAttack] jeżeli cel jest w Przełamaniu lub ma [ThornNoose], zadaje +30% obrażeń

129. [AI · desc] [StartBattle] 자신의 현재 체력이 최대 체력의 50% 이상이면, 자신의 [Laceration]을 발동시킴 (최대 3회. 발동된 횟수만큼 출혈 횟수 감소. 이 피해로 흐트러지지 않음)\n[StartBattle] 모든 아군의 정신력 5 회복 (자신 포함)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837807].levelList[level=1].desc
   EN: [StartBattle] At 50%+ HP, activate [Laceration] on self (max 3 times; reduce Bleed Count every time it is activated; cannot be Staggered from this damage)\n[StartBattle] All allies heal 5 SP (including self)
   PL: [StartBattle] przy 50%+ HP uruchamia własne [Laceration] (do 3 razy; za każdym uruchomieniem traci Licznik Krwawienia; nie Przełamuje się od tych obrażeń)\n[StartBattle] wszyscy sojusznicy (łącznie z tą jednostką) przywracają 5 SP

130. [AI · desc] [CantChangeTarget]\n직전 턴에 '애정 표현'으로 합을 한 대상을 지정\n대상에게 입히는 피해량이 0으로 고정\n[StartBattle] 다음 턴까지 [Vulnerable] 2 얻음\n[EndBattle] 흐트러짐
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837906].levelList[level=1].desc
   EN: [CantChangeTarget]\nTargets the target this unit Clashed with 'Expression of Love' last turn\nFix the damage dealt against that target to 0\n[StartBattle] Gain 2 [Vulnerable] until next turn\n[EndBattle] Enter Staggered state
   PL: [CantChangeTarget]\nwskazuje cel ze Starcia „Expression of Love” z poprzedniej tury\nobrażenia zadawane temu celowi są zerowe\n[StartBattle] zyskuje 2 [Vulnerable] do następnej tury\n[EndBattle] przechodzi w Przełamanie

131. [AI · desc] [OnSucceedAttack] 대상의 [AffectionTeddy]을 전부 소모\n- 합에서 승리하였다면 (소모한 [AffectionTeddy] x 10)만큼 흐트러짐 피해를 입힘
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=837907].levelList[level=1].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttack] Consume all [AffectionTeddy] on the target\n- If this unit won the Clash, raise the target's Stagger Threshold by ([AffectionTeddy] consumed x 10)
   PL: [OnSucceedAttack] zużywa całe [AffectionTeddy] celu\n- jeżeli jednostka wygrała Starcie, podnosi Próg Przełamania celu o (zużyte [AffectionTeddy] x 10)

132. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[StartBattle] [BloodDinner]을 200 소모하여, 500만큼 보호막 체력 얻고 [BloodArmor] 5, [SwirlingBlood] 1 얻음\n- [BloodDinner]이 부족할 경우, [Laceration] 50을 얻고 발동시킴. [Laceration] 횟수 2 감소. 500만큼 보호막 체력을 얻고 [BloodArmor] 5, [SwirlingBlood] 1 얻음 (이 피해로 체력이 1미만이 되지 않음)\n[WinDuel] 200만큼 보호막 체력을 얻음\n[DefeatDuel] 이 스킬로 얻은 보호막 효과가 있는 동안 [Vulnerable]을 3 얻음\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=838007].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[StartBattle] Consume 200 [BloodDinner], gain 500 Shield HP, 5 [BloodArmor], and 1 [SwirlingBlood]\n- If this unit doesn't have enough [BloodDinner], gain 50 [Laceration], and activate [Laceration] immediately. Lose 2 [Laceration] Count. Gain 500 Shield HP and 1 [SwirlingBlood] (this damage does not reduce this unit's HP to 1)\n[WinDuel] Gain 200 Shield HP\n[DefeatDuel] Gain 3 [Vulnerable] as long as the Shield gained due to this Skill is active\n[DefeatDuel] Deal -50% damage, and the damage from this Skill does not Stagger the target\n[EndSkill] Ends this turn
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[StartBattle] zużywa 200 [BloodDinner], zyskuje 500 HP Tarczy, 5 [BloodArmor] i 1 [SwirlingBlood]\n- jeżeli brakuje [BloodDinner], zyskuje 50 [Laceration] i natychmiast uruchamia [Laceration]. traci 2 Licznika [Laceration]. zyskuje 500 HP Tarczy oraz 5 [BloodArmor] i 1 [SwirlingBlood] (te obrażenia nie obniżają HP jednostki poniżej 1)\n[WinDuel] zyskuje 200 HP Tarczy\n[DefeatDuel] zyskuje 3 [Vulnerable], dopóki aktywna jest Tarcza zdobyta dzięki tej Umiejętności\n[DefeatDuel] zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] kończy tę turę

133. [AI · desc] 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음.\n[WhenUse] [BloodDinner]을 최대 100 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻고 정신력 15 회복\n[WhenUse] 자신의 [BloodDinner_Accumulation] 수치 30당 합 위력 +1 (최대 15)\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음.\n[EndSkill] 증가한 합 위력만큼 이번 턴과 다음 턴에 [AttackDown], [DefenseDown]를 얻음. (최대 15)
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841007].levelList[level=1].desc
   EN: Cannot be Staggered until he uses this Skill.\n[WhenUse] Consume up to 100 [BloodDinner]: gain 1 [RegainedStrength] and heal 15 SP for every 10 [BloodDinner] consumed\n[WhenUse] Clash Power +1 for every [BloodDinner_Accumulation] by this unit (max 15)\n[DefeatDuel] Deal -50% damage, and the damage from this Skill does not Stagger the target.\n[EndSkill] For this turn and next turn, gain [AttackDown] and [DefenseDown] equal to the Clash Power gained with this Skill. (max 15)
   PL: nie może przejść w Przełamanie, dopóki nie użyje tej Umiejętności.\n[WhenUse] zużywa do 100 [BloodDinner]: zyskuje 1 [RegainedStrength] i przywraca 15 SP za każde 10 zużytych [BloodDinner]\n[WhenUse] Moc Starcia +1 za każde 30 [BloodDinner_Accumulation] tej jednostki (maks. 15)\n[DefeatDuel] zadaje -50% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu.\n[EndSkill] w tej turze i następnej zyskuje [AttackDown] i [DefenseDown] równe zdobytej Mocy Starcia. (maks. 15)

134. [AI · desc] [OnSucceedAttack] 흐트러짐 상태가 되고, 다음 턴에 [Penetration] 상태가 됨
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841011].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] The target becomes staggered, then becomes [Penetration] next turn
   PL: [OnSucceedAttack] cel przechodzi w Przełamanie, a w następnej turze w stan [Penetration]

135. [AI · desc] 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음.\n[BloodDinner_Common_Accumulation]만큼 피해량이 증가함.(최대 300%)\n[WhenUse] 정신력 30 회복\n[WhenUse] [RegainedStrength] 10당 합 위력 +1\n[EndSkill] [RegainedStrength] 모두 소모. 이번 턴과 다음 턴에 [Vulnerable] 5 얻음. 다음 턴에 [Binding] 2 얻음.
   źródło: Skills_Abnormality-a1c7p3.json :: dataList[id=841012].levelList[level=1].desc
   EN: Cannot be Staggered until he uses this Skill.\nDeal more damage equal to [BloodDinner_Common_Accumulation]. (max 300%)\n[WhenUse] Heal 30 SP\n[WhenUse] Clash Power +1 for every 10 [RegainedStrength]\n[EndSkill] Consume all [RegainedStrength]. Gain 5 [Vulnerable] this turn and next turn. Gain 2 [Binding] next turn.
   PL: nie może przejść w Przełamanie, dopóki nie użyje tej Umiejętności.\nzadaje więcej obrażeń równe [BloodDinner_Common_Accumulation]. (maks. 300%)\n[WhenUse] przywraca 30 SP\n[WhenUse] Moc Starcia +1 za każde 10 [RegainedStrength]\n[EndSkill] zużywa całe [RegainedStrength]. zyskuje 5 [Vulnerable] w tej turze i następnej. zyskuje 2 [Binding] w następnej turze.

136. [AI · desc] [CanDuelGuard]\n[BeforeUse] [SupportProtect]가 2 이상이면, 흑수 묘 오의 - 운해현현으로 발동됨\n[WhenUse] 자신이 이번 전투에서 잃은 체력 누적 5% 당, 이 스킬의 방어 레벨이 1 증가 (최대 10)\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=113307].levelList[level=1].desc
   EN: [CanDuelGuard]\n[BeforeUse] At 2+ [SupportProtect], activates 'Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation' instead\n[WhenUse] Gain 1 Defense Level for every 5% HP this unit cumulatively lost in this Encounter (max 10)\n[WhenUse] Cannot be Staggered by damage until this Skill ends
   PL: [CanDuelGuard]\n[BeforeUse] przy 2+ [SupportProtect], uruchamia zamiast tego „Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation”\n[WhenUse] zyskuje 1 Poziomu Obrony za każde 5% HP łącznie utracone przez jednostkę w tej walce (maks. 10)\n[WhenUse] do zakończenia tej Umiejętności nie może przejść w Przełamanie od obrażeń

137. [AI · desc] 홍루를 우선 공격함\n대상의 [Teaching]당, 코인 위력 -2\n[DefeatDuel] 이 공격으로 흐트러짐 상태가 되지 않음. 이번 전투동안 [DefenseDown] 24 얻음\n[DefeatDuel] 피해량이 50%만큼 감소함
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=114109].levelList[level=1].desc
   EN: Prioritizes Hong Lu\nCoin Power -2 for every [Teaching] on target\n[DefeatDuel] Cannot Stagger with this attack. Gain 24 [DefenseDown] for this Encounter\n[DefeatDuel] Deal -50% damage
   PL: priorytet: Hong Lu\nMoc Monety -2 za każdy [Teaching] celu\n[DefeatDuel] tym atakiem nie może doprowadzić do Przełamania. na czas tej walki zyskuje 24 [DefenseDown]\n[DefeatDuel] zadaje o 50% mniej obrażeń

138. [AI · desc] [CantDuel]\n[CantChangeTarget]\n이 스킬은 홍루를 제외한 인원을 공격함\n다음 턴에 홍루를 제외한 다른 인격들을 흑수 - 묘를 이용해 흐트러짐 상태로 만듦, 자신의 흐트러짐 상태를 해제함\n[EndSkill] 턴이 종료함
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=114110].levelList[level=1].desc
   EN: [CantDuel]\n[CantChangeTarget]\nThis Skill attacks targets that aren't Hong Lu\nUses the Heishou Pack - Mao Branch to Stagger every Identity except for Hong Lu next turn; this unit recovers from Stagger\n[EndSkill] Ends turn
   PL: [CantDuel]\n[CantChangeTarget]\nta Umiejętność atakuje cele inne niż Hong Lu\nw następnej turze używa Heishou Pack - Mao Branch, by Przełamać wszystkie Tożsamości poza Hong Lu; ta jednostka dochodzi do siebie z Przełamania\n[EndSkill] kończy turę

139. [AI · desc] [WhenUse] 정신력 15 회복\n[WhenUse] 대상의 부정적인 효과가 3개 이상이면, 기본 위력 +1\n[EndSkill] 현재 체력이 가장 낮은 항아리 1개가 대상에게 ‘뛰어드는 금 간 항아리’ 스킬 발동 (흐트러짐 무시)
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=115704].levelList[level=1].desc
   EN: [WhenUse] Heal 15 SP\n[WhenUse] If target has 3+ types of negative effects, Base Power +1\n[EndSkill] 1 Jar with the least current HP uses the Skill 'Leaping Cracked Jar' at the target (ignores Stagger)
   PL: [WhenUse] przywraca 15 SP\n[WhenUse] jeżeli cel ma 3+ typy negatywnych efektów, Moc Bazowa +1\n[EndSkill] 1 Słoik z najniższym aktualnym HP używa wobec celu Umiejętności „Leaping Cracked Jar” (ignoruje Przełamanie)

140. [AI · desc] [StartBattle] 자신의 잃은 체력 20%당 가중치 +1 (최대 4)\n[WhenUse] 대상의 [Burst] 4당, 최종 위력 +1 (최대 4)\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해, 효과로 대상이 흐트러지지 않음\n[EndSkill] 이 스킬로 사망한 적이 있다면, 자신을 포함한 모든 아군에게 다음 턴에 [ResultEnhancement] 2, [AttackDmgUp] 2 부여 (턴당 1회)
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=115904].levelList[level=1].desc
   EN: [StartBattle] Atk Weight +1 for every 20% missing HP on self (max 4)\n[WhenUse] Final Power +1 for every 4 [Burst] on target (max 4\n[DefeatDuel] Deal -50% damage; this Skill cannot Stagger the target with damage or effect\n[EndSkill] If this Skill has defeated an enemy, apply 2 [ResultEnhancement] and 2 [AttackDmgUp] to all allies, including this unit, next turn (once per turn)
   PL: [StartBattle] Waga Ataku +1 za każde 20% brakującego HP jednostki (maks. 4)\n[WhenUse] Moc Końcowa +1 za każde 4 [Burst] celu (maks. 4)\n[DefeatDuel] zadaje o 50% mniej obrażeń; ta Umiejętność nie może Przełamać celu ani obrażeniami, ani efektem\n[EndSkill] jeżeli ta Umiejętność pokonała wroga, nakłada 2 [ResultEnhancement] i 2 [AttackDmgUp] wszystkim sojusznikom, wliczając tę jednostkę, w następnej turze (1 raz na turę)

141. [AI · desc] [WhenUse] 대상의 [Burst] 6당, 최종 위력 +1 (최대 2) \n[WhenUse] [Charge] 횟수를 5 소모하여, 코인 위력 + 1 (최대 3)\n[WhenUse] [Charge] 횟수를 5 이상 소모했다면, [Burst] 부여량 +2\n[WhenUse] [Charge] 횟수를 10 이상 소모했다면, 대상의 [Burst] 횟수 3 증가\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=116003].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 6 [Burst] on target (max 2)\n[WhenUse] Consume 5 [Charge] Count to gain Coin Power +1 (max 3)\n[WhenUse] If this unit consumed 5+ [Charge] Count, inflict +2 more [Burst]\n[WhenUse] If this unit consumed 10+ [Charge] Count, inflict +3 [Burst] Count\n[DefeatDuel] Deal -80% damage; damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Końcowa +1 za każde 6 [Burst] celu (maks. 2)\n[WhenUse] zużywa 5 Licznika [Charge], by zyskać Moc Monety +1 (maks. 3)\n[WhenUse] jeżeli zużyto 5+ Licznika [Charge], nakłada o 2 więcej [Burst]\n[WhenUse] jeżeli zużyto 10+ Licznika [Charge], nakłada 3 Licznika [Burst] celowi\n[DefeatDuel] zadaje o 80% mniej obrażeń; obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

142. [AI · desc] [WhenUse] [Charge] 횟수를 5 소모하여, 코인 위력 + 1 (최대 2)\n[WhenUse] [Charge] 횟수를 5 이상 소모했다면, [Burst] 부여량 +2\n[WhenUse] [Charge] 횟수를 10 소모했다면, [Burst] 횟수 3 증가\n[WhenUse] [Charge] 횟수가 5 이상 10 미만이면, [Burst] 위력을 2 × (13 - 현재 [Charge] 횟수)만큼 획득하여 [Charge] 횟수가 10으로 증가\n[DefeatDuel] 피해량이 75%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c8p2.json :: dataList[id=116703].levelList[level=1].desc
   EN: [WhenUse] Consume 5 [Charge] Count to gain Coin Power +1 (max 2)\n[WhenUse] If this unit consumed 5+ [Charge] Count, inflict +2 more [Burst]\n[WhenUse] If this unit consumed 10+ [Charge] Count, inflict +3 [Burst] Count\n[WhenUse] At 5~9 [Charge] Count, gain 2(13 - current [Charge] Count) [Burst] to raise this unit's [Charge] Count to 10\n[DefeatDuel] Deal -75% damage; damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] zużywa 5 Licznika [Charge], by zyskać Moc Monety +1 (maks. 2)\n[WhenUse] jeżeli zużyto 5+ Licznika [Charge], nakłada o 2 więcej [Burst]\n[WhenUse] jeżeli zużyto 10+ Licznika [Charge], nakłada 3 Licznika [Burst]\n[WhenUse] przy 5–9 Licznika [Charge], zyskuje 2(13 - aktualny Licznik [Charge]) Siły [Burst], podnosząc Licznik [Charge] jednostki do 10\n[DefeatDuel] zadaje o 75% mniej obrażeń; obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

143. [AI · desc] [OnSucceedAttack] (대상의 [GazeReplica] x 5)만큼 흐트러짐 손상
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=113503].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold equal to ([GazeReplica] on target x 5)
   PL: [OnSucceedAttack] podnosi Próg Przełamania o wartość ([GazeReplica] celu x 5)

144. [AI · desc] [Prey]을 보유한 대상을 우선으로 지정\n속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [BattleSense]을 전부 소모. 소모한 수치가\n- 10 이상이면, 10당 공격 가중치 +1 (최대 2)\n- 25일 경우, 메인 타겟의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 5)\n[DefeatDuel] [ResultReduction] 4 얻음\n[DefeatDuel] [Paralysis] 1 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않으며, [Combustion] 위력과 횟수, [Vibration] 위력과 횟수 부여량이 절반으로 감소 (다른 효과로 증가되는 수치 제외)\n[EndSkill] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=114506].levelList[level=1].desc
   EN: Prioritizes targets with [Prey]\nCan Clash with this Skill regardless of Speed; this unit does not become Staggered before it uses this Skill\n[WhenUse] Consume all [BattleSense] Stack on self. If this unit consumed...\n- ... 10+ Stack , gain Atk Weight +1 for every 10 Stack consumed (max 2)\n- ... 25 Stack, Final Power +1 for every 4 ([Combustion] + [Vibration]) on the main target (max 5)\n[DefeatDuel] Gain 4 [ResultReduction]\n[DefeatDuel] Gain 1 [Paralysis]\n[DefeatDuel] Deal -80% damage; this Skill's damage cannot Stagger the target; inflict only half the Potency and Count for both [Combustion] and [Vibration] inflicted by this Skill (unless raised by other effects)\n[EndSkill] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)\n[EndSkill] Ends this turn
   PL: priorytet: cele z [Prey]\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; ta jednostka nie przechodzi w Przełamanie, dopóki nie użyje tej Umiejętności\n[WhenUse] zużywa wszystkie Liczniki [BattleSense] jednostki. jeżeli zużyto...\n- ...10+ Liczników, Waga Ataku +1 za każde 10 zużytych Liczników (maks. 2)\n- ...25 Liczników, Moc Końcowa +1 za każde 4 łącznie ([Combustion] + [Vibration]) głównego celu (maks. 5)\n[DefeatDuel] zyskuje 4 [ResultReduction]\n[DefeatDuel] zyskuje 1 [Paralysis]\n[DefeatDuel] zadaje o 80% mniej obrażeń; obrażenia tej Umiejętności nie mogą Przełamać celu; ta Umiejętność nakłada o połowę mniejszą Siłę i Licznik [Combustion] oraz Siłę i Licznik [Vibration] (poza wartościami zwiększanymi przez inne efekty)\n[EndSkill] [FullReload] (1 raz na turę)\n- jeżeli jednostka ma [BulletPropellantSpecial], zamiast tego [ReloadKeepAmmo] (1 raz na turę)\n[EndSkill] kończy tę turę

145. [AI · desc] [Prey]을 보유한 대상을 우선으로 지정\n속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [BattleSense]을 전부 소모. 소모한 수치가\n- 10 이상이면, 10당 공격 가중치 +1 (최대 4)\n- 25 이상이면, 메인 타겟의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 6)\n- 50일 경우, 코인 위력 +1, 피해량 +50%\n[DefeatDuel] [ResultReduction] 2 얻음\n[DefeatDuel] [Paralysis] 6 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않으며, [Combustion] 위력과 횟수, [Vibration] 위력과 횟수 부여량이 절반으로 감소 (다른 효과로 증가되는 수치 제외)\n[EndSkill] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=114507].levelList[level=1].desc
   EN: Prioritizes targets with [Prey]\nCan Clash with this Skill regardless of Speed; this unit does not become Staggered before it uses this Skill\n[WhenUse] Consume all [BattleSense] Stack on self. If this unit consumed...\n- ... 10+ Stack , gain Atk Weight +1 for every 10 Stack consumed (max 4)\n- ... 25 Stack, Final Power +1 for every 4 ([Combustion] + [Vibration]) on the main target (max 6)\n- ... 50 Stack, Coin Power +1 and deal +50% damage\n[DefeatDuel] Gain 2 [ResultReduction]\n[DefeatDuel] Gain 6 [Paralysis]\n[DefeatDuel] Deal -80% damage; this Skill's damage cannot Stagger the target; inflict only half the Potency and Count for both [Combustion] and [Vibration] inflicted by this Skill (unless raised by other effects)\n[EndSkill] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)\n[EndSkill] Ends this turn
   PL: priorytet: cele z [Prey]\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; ta jednostka nie przechodzi w Przełamanie, dopóki nie użyje tej Umiejętności\n[WhenUse] zużywa wszystkie Liczniki [BattleSense] jednostki. jeżeli zużyto...\n- ...10+ Liczników, Waga Ataku +1 za każde 10 zużytych Liczników (maks. 4)\n- ...25 Liczników, Moc Końcowa +1 za każde 4 łącznie ([Combustion] + [Vibration]) głównego celu (maks. 6)\n- ...50 Liczników, Moc Monety +1 i zadaje +50% obrażeń\n[DefeatDuel] zyskuje 2 [ResultReduction]\n[DefeatDuel] zyskuje 6 [Paralysis]\n[DefeatDuel] zadaje o 80% mniej obrażeń; obrażenia tej Umiejętności nie mogą Przełamać celu; ta Umiejętność nakłada o połowę mniejszą Siłę i Licznik [Combustion] oraz Siłę i Licznik [Vibration] (poza wartościami zwiększanymi przez inne efekty)\n[EndSkill] [FullReload] (1 raz na turę)\n- jeżeli jednostka ma [BulletPropellantSpecial], zamiast tego [ReloadKeepAmmo] (1 raz na turę)\n[EndSkill] kończy tę turę

146. [AI · desc] [WhenUse] 메인 공격 대상에게 부여된 부정적인 효과 수 1개당 코인 위력 +1 (최대 2)\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 다음 턴에 [Binding] 2, [DefenseDown] 6 얻음
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=114605].levelList[level=1].desc
   EN: [WhenUse] Coin Power +1 for every type of negative effect on the main target (max 2)\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Gain 2 [Binding] and 6 [DefenseDown] next turn
   PL: [WhenUse] Moc Monety +1 za każdy typ negatywnego efektu głównego celu (maks. 2)\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] zyskuje 2 [Binding] i 6 [DefenseDown] w następnej turze

147. [AI · desc] [CantChangeTarget]\n홍루 우선 공격\n대상이 홍루면 피해량이 0으로 고정됨\n[EndSkill] 대상이 홍루면, 흐트러짐 상태로 만들고 다음 턴에 [ExpensiveJade]으로 만듦. 이후 턴 종료
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115201].levelList[level=1].desc
   EN: [CantChangeTarget]\nPrioritizes Hong Lu\nWhen this Skill targets Hong Lu, deal 0 damage\n[EndSkill] When this Skill targets Hong Lu, Stagger him, then turn him into [ExpensiveJade] next turn; then, end the turn
   PL: [CantChangeTarget]\npriorytet: Hong Lu\njeżeli ta Umiejętność wskazuje Hong Lu, zadaje 0 obrażeń\n[EndSkill] jeżeli ta Umiejętność wskazuje Hong Lu, Przełamuje go, a w następnej turze zamienia go w [ExpensiveJade]; następnie kończy turę

148. [AI · desc] [WhenUse] 정신력 25 회복\n[DefeatDuel] 피해량이 50%만큼 감소하고, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115205].levelList[level=1].desc
   EN: [WhenUse] Heal 25 SP\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] przywraca 25 SP\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

149. [AI · desc] [OnSucceedAttack] 정신력 피해 10, 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115207].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Deal 10 SP damage and raise target's Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] zadaje 10 obrażeń SP i podnosi Próg Przełamania o 50% zadanych obrażeń

150. [AI · desc] [WhenUse] 본체의 체력이 30% 이하면, 코인 위력 +3, 피해량 +30%\n[WhenUse] 본체의 체력이 50% 미만이면 이 스킬의 코인이 [SuperCoin]이 됨\n[DefeatDuel] 피해량이 50%만큼 감소하고, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115208].levelList[level=1].desc
   EN: [WhenUse] At 30% or less Core HP: Coin Power +3, deal +30% damage\n[WhenUse] At less than 50% Core HP: convert this Skill's Coins to [SuperCoin]s\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] przy HP Korpusu równym 30% lub mniej: Moc Monety +3, zadaje +30% obrażeń\n[WhenUse] przy HP Korpusu niższym niż 50%: zmienia Monety tej Umiejętności w [SuperCoin]y\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

151. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] 다음 턴에 몸통 부위에 [Enhancement] 2, [Endurance] 2, [AttackDmgUp] 2 부여\n[WhenUse] 자신의 정신력을 30까지 회복\n[DefeatDuel] 피해량이 50%만큼 감소하고, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115209].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered before using this Skill\n[WhenUse] Gain 2 [Enhancement], 2 [Endurance], and 2 [AttackDmgUp] to the Body Part next turn\n[WhenUse] Heal this unit's SP up to 30 SP\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[WhenUse] nakłada 2 [Enhancement], 2 [Endurance] i 2 [AttackDmgUp] na Część Korpusu w następnej turze\n[WhenUse] przywraca SP jednostki do 30 SP\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

152. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[StartBattle] 다음 턴에 어르신 나무 5개 생성\n[DefeatDuel] 피해량이 50%만큼 감소하고, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 턴 종료
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115211].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered before using this Skill\n[StartBattle] Generate 5 Elder Trees next turn\n[DefeatDuel] Deal -50% damage and this damage dealt by this Skill cannot Stagger the target\n[EndSkill] Ends turn
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[StartBattle] tworzy 5 Elder Trees w następnej turze\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] kończy turę

153. [AI · desc] [CantIdentify]\n이 스킬은 아군에게 피해를 주지 않음\n속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [SupremeEternalLife]를 보유한 아군 1명당 코인 위력 +2, 피해량 +20%\n[WhenUse] [SupremeEternalLife]를 가진 아군이 없는 경우 대신 모든 대상에게 보호막 200 부여\n[EndSkill] 턴 종료
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115213].levelList[level=1].desc
   EN: [CantIdentify]\nThis Skill cannot deal damage to allies\nCan Clash with this Skill regardless of Speed; cannot be Staggered before using this Skill\n[WhenUse] Coin Power +2 and deal +20% damage for every 1 ally with [SupremeEternalLife]\n[WhenUse] If there aren't any allies with [SupremeEternalLife], apply 200 Shield to all targets\n[EndSkill] Ends turn
   PL: [CantIdentify]\nta Umiejętność nie może zadawać obrażeń sojusznikom\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[WhenUse] Moc Monety +2 i zadaje +20% obrażeń za każdego 1 sojusznika z [SupremeEternalLife]\n[WhenUse] jeżeli nie ma sojuszników z [SupremeEternalLife], zamiast tego nakłada 200 Tarczy wszystkim celom\n[EndSkill] kończy turę

154. [AI · desc] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=115303].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 50% zadanych obrażeń

155. [AI · name] 맹호표탄 지원
   źródło: Skills_Abnormality-a1c8p3.json :: dataList[id=117101].levelList[level=1].name
   EN: Savage Tigermark Support
   PL: Wsparcie dzikim tygrysim pociskiem

156. [AI · name] 장난이 길었군
   źródło: Skills_Abnormality-a1c9116.json :: dataList[id=112703].levelList[level=1].name
   EN: Enough Games
   PL: Dość tych zabaw

157. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n메인 타겟의 [MiddleFingerBook] 수치가 5 이상이면, 최종 위력 +5\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 공격 당한 모든 대상의 [MiddleFingerBook] 제거
   źródło: Skills_Abnormality-a1c9116.json :: dataList[id=112704].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf the main target has 5+ [MiddleFingerBook], Final Power +5\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Remove [MiddleFingerBook] from all targets that were hit
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli główny cel ma 5+ [MiddleFingerBook], Moc Końcowa +5\n[DefeatDuel] zadaje o 80% mniej obrażeń końcowych, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] usuwa [MiddleFingerBook] wszystkich trafionych celów

158. [AI · desc] 보호막 체력이 전부 소모되었다면, 다음 턴에 흐트러짐.\n보호막 체력이 남아있다면, 다음 턴에 [Enhancement] 2 얻음
   źródło: Skills_Abnormality-a1c951.json :: dataList[id=811305].levelList[level=1].desc
   EN: If Shield HP is completely depleted, get Staggered next turn.\nIf there is remaining Shield HP, gain 2 [Enhancement] next turn
   PL: jeżeli HP Tarczy zostało w całości zużyte, przechodzi w Przełamanie w następnej turze.\njeżeli pozostało HP Tarczy, zyskuje 2 [Enhancement] w następnej turze

159. [AI · name] 쏟아지는 우울
   źródło: Skills_Abnormality-a1c971.json :: dataList[id=108103].levelList[level=1].name
   EN: Cascading Gloom
   PL: Kaskada Przygnębienia

160. [AI · desc] [CantChangeTarget]\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n\n이번 턴동안 <color=#ff6000><mark color=#ff000040><b><u>합 패배한 공격 스킬</color></mark></b></u> 1당, 최종 위력 -2, 가중치 -1\n(가중치 최소 1 이하로 내려가지 않음)\n\n[DefeatDuel] 피해량 90% 감소, 해당 피해로 흐트러짐이 발생하지 않음\n[DefeatDuel] 정신력 15 감소, 다음 턴 공격 레벨 감소 6 얻음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130604].levelList[level=1].desc
   EN: [CantChangeTarget]\nCannot be Staggered before using this Skill\n\nFor <color=#ff6000><mark color=#ff000040><b><u>every Attack Skill of this unit that lost a Clash this turn</color></mark></b></u>, Final Power -2 and Atk Weight -1\n(Min. Atk Weight: 1)\n\n[DefeatDuel] Deal -90% damage and damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] Lose 15 SP; next turn, gain 6 Offense Level Down
   PL: [CantChangeTarget]\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\n\nza każdą w tej turze <color=#ff6000><mark color=#ff000040><b><u>Umiejętność ataku, która przegrała Starcie</u></b></mark></color>, Moc Końcowa -2 i Waga Ataku -1\n(Waga Ataku nie spada poniżej 1)\n\n[DefeatDuel] zadaje o 90% mniej obrażeń, a zadawane obrażenia nie powodują Przełamania\n[DefeatDuel] traci 15 SP; w następnej turze zyskuje 6 Spadku Poziomu Ataku

161. [AI · desc] [WhenUse] 대상의 [Laceration]과 [Burst]의 합 4당 코인 위력 +2 (최대 4)\n[WhenUse] 자신이 [HowDareYouApple]를 보유 중이면, 공격 가중치 +2\n[DefeatDuel] 아래 효과 적용\n- [Paralysis] 2 얻음\n- 피해량이 80%만큼 감소함\n- 이 스킬로 대상이 흐트러지지 않음\n- 대상의 [Burst] 효과를 발동시키지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130703].levelList[level=1].desc
   EN: [WhenUse] Coin Power +2 for every 4 ([Laceration] + [Burst]) on target (max 4)\n[WhenUse] If this unit has [HowDareYouApple], gain +2 Atk Weight\n[DefeatDuel] Gain the following effects:\n- Gain 2 [Paralysis]\n- Deal -80% damage\n- This Skill cannot Stagger the target\n- Does not activate [Burst] on target
   PL: [WhenUse] Moc Monety +2 za każde 4 łącznie ([Laceration] + [Burst]) celu (maks. 4)\n[WhenUse] jeżeli ta jednostka ma [HowDareYouApple], zyskuje Wagę Ataku +2\n[DefeatDuel] zyskuje następujące efekty:\n- zyskuje 2 [Paralysis]\n- zadaje o 80% mniej obrażeń\n- ta Umiejętność nie może Przełamać celu\n- nie uruchamia [Burst] celu

162. [AI · desc] [DefeatDuel] 아래 효과 적용\n- [Paralysis] 1 얻음\n- 피해량이 80%만큼 감소함\n- 이 스킬로 대상이 흐트러지지 않음\n- 대상의 [Burst] 효과를 발동시키지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130709].levelList[level=1].desc
   EN: [DefeatDuel] Gain the following effects:\n- Gain 1 [Paralysis]\n- Deal -80% damage\n- This Skill cannot Stagger the target\n- Does not activate [Burst] on target
   PL: [DefeatDuel] zyskuje następujące efekty:\n- zyskuje 1 [Paralysis]\n- zadaje o 80% mniej obrażeń\n- ta Umiejętność nie może Przełamać celu\n- nie uruchamia [Burst] celu

163. [AI · desc] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130804].levelList[level=1].desc ; dataList[id=131904].levelList[level=1].desc
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

164. [AI · desc] 대상의 [Burst]이 5이상이면, 피해량 +100%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130805].levelList[level=1].desc
   EN: If target has 5+ [Burst], deal +100% damage\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: jeżeli cel ma 5+ [Burst], zadaje +100% obrażeń\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

165. [AI · desc] [CantDuel]\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[FairyCharm]에 걸린 수감자를 우선으로 지정\n공격 가중치가 [FairyCharm]에 걸린 수감자 수만큼 적용됨
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130807].levelList[level=1].desc
   EN: [CantDuel]\nCannot be Staggered before using this Skill\nPrioritizes Sinners who are [FairyCharm]\nThis Skill's Atk Weight = Number of Sinners who are [FairyCharm]
   PL: [CantDuel]\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\npriorytet: Grzesznicy z [FairyCharm]\nWaga Ataku tej Umiejętności = liczba Grzeszników z [FairyCharm]

166. [AI · desc] [Charge] 횟수가 10 이상이면, [Charge] 횟수 10을 소모하고 합 위력 +5, 피해량 +100%\n[Charge] 횟수가 10 미만이면, 본체 체력 100을 소모함. 피해량 +80%\n이 스킬의 효과로 자신의 체력이 0이 되지 않음.\n[DefeatDuel] 아래 효과 적용\n- [Paralysis] 2 얻음\n- 피해량이 80%만큼 감소함\n- 이 스킬로 대상이 흐트러지지 않음\n- 대상의 [Burst] 효과를 발동시키지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130904].levelList[level=1].desc
   EN: At 10+ [Charge] Count, consume 10 [Charge] Count to gain Clash Power +5 and deal +100% damage\nAt less than 10 [Charge] Count, consume 100 Core HP. Deal +80% damage\nThis unit's HP cannot drop to 0 due to this Skill's effect\n[DefeatDuel] Gain the following effects:\n- Gain 2 [Paralysis]\n- Deal -80% damage\n- This Skill cannot Stagger the target\n- Does not activate [Burst] on target
   PL: przy 10+ Licznika [Charge], zużywa 10 Licznika [Charge], by zyskać Moc Starcia +5 i zadać +100% obrażeń\nprzy mniej niż 10 Licznika [Charge], zużywa 100 HP Korpusu. zadaje +80% obrażeń\ndzięki efektowi tej Umiejętności HP jednostki nie spada do 0.\n[DefeatDuel] zyskuje następujące efekty:\n- zyskuje 2 [Paralysis]\n- zadaje o 80% mniej obrażeń\n- ta Umiejętność nie może Przełamać celu\n- nie uruchamia [Burst] celu

167. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[DefeatDuel]\n- [ResultReduction] 2, [Paralysis] 1 얻음\n- 피해량이 90%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n가장 많이 가지고 있는 포탈 효과만큼 합 위력 증가\n자신이 가지고 있는 포탈 효과만큼 피해량 +10%
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=130907].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered before using this Skill\n[DefeatDuel]\n- Gain 2 [ResultReduction] and 1 [Paralysis]\n- Deal -90% damage and damage dealt by this Skill cannot Stagger the target\nGain 1 Clash Power for every Dimension effect on self\nDeal +10% for every Dimension effect on self
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[DefeatDuel]\n- zyskuje 2 [ResultReduction] i 1 [Paralysis]\n- zadaje o 90% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\nzyskuje Moc Starcia +1 za każdy posiadany efekt Wymiaru\nzadaje +10% obrażeń za każdy posiadany efekt Wymiaru

168. [AI · desc] 속도에 관계없이 이 스킬과 합을 할 수 있음\n자신의 [DicipleLittleFinger] 1 당 피해량 +1%\n[WhenUse] 자신의 [DicipleLittleFinger] 10 당 코인 위력 +1\n[DefeatDuel] 피해량이 80% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131807].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nDeal +1% damage for every [DicipleLittleFinger] on self\n[WhenUse] Coin Power +1 for every 10 [DicipleLittleFinger] on self\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\nzadaje +1% obrażeń za każdy [DicipleLittleFinger] jednostki\n[WhenUse] Moc Monety +1 za każde 10 [DicipleLittleFinger] jednostki\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

169. [AI · desc] 이 스킬을 장착한 턴에 아래의 효과가 적용됨\n- 이 스킬 사용 전까지 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [UnsteadyTheRings] 1 얻음 (적 스킬당 1회, E.G.O 스킬 포함)\n- ‘아이언메이든[TabExplain]- 가시’ 효과가 발동되지 않음\n- 이 스킬 사용 전까지 흐트러짐 상태가 되지 않음\n\n이 스킬로 대상 처치 시, 정신력 15 회복\n[WhenUse] 대상의 [Laceration] 4당 코인 위력 +1 (최대 4)\n[WhenUse] 대상의 [Laceration] 2당 피해량 +10% (최대 100%)\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [BoneBladeTheRings] 소멸
   źródło: Skills_Abnormality-a1c9p1.json :: dataList[id=131905].levelList[level=1].desc
   EN: During the turn this unit has this Skill equipped, gain the following effects:\n- <color=#ff6000><mark=#ff000040><b><u>When hit by Attack Skills</u></b></mark></color> before using this Skill, gain 1 [UnsteadyTheRings] (once per enemy Skill; including E.G.O Skills)\n- Does not trigger the effects of "Iron Maiden[TabExplain] - Spikes" Passive\n- This unit cannot be Staggered before using this Skill\n\nOn Kill with this Skill: heal 15 SP\n[WhenUse] Coin Power +1 for every 4 [Laceration] on target (max 4)\n[WhenUse] Deal +10% damage for every 2 [Laceration] on target (max 100%)\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[EndSkill] Lose [BoneBladeTheRings]
   PL: w turze, w której ta jednostka ma wyposażoną tę Umiejętność, obowiązują następujące efekty:\n- przed użyciem tej Umiejętności, <color=#ff6000><mark=#ff000040><b><u>przy otrzymaniu trafienia od Umiejętności ataku</u></b></mark></color>, zyskuje 1 [UnsteadyTheRings] (1 raz na wrogą Umiejętność, włącznie z Umiejętnościami E.G.O)\n- nie uruchamia efektu Pasywu „Iron Maiden[TabExplain] - Spikes”\n- ta jednostka nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n\nprzy pokonaniu celu tą Umiejętnością przywraca 15 SP\n[WhenUse] Moc Monety +1 za każde 4 [Laceration] celu (maks. 4)\n[WhenUse] zadaje +10% obrażeń za każde 2 [Laceration] celu (maks. 100%)\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] traci [BoneBladeTheRings]

170. [AI · desc] [WhenUse] 대상의 [Combustion] 횟수 2 증가\n[WinDuel] 대상의 [Combustion]만큼 [Combustion] 부여\n[DefeatDuel] 아래 효과 적용\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 이 스킬이 분노 속성 스킬이면, 대상의 [Combustion] 제거\n- [Combustion], [Combustion] 횟수 부여량이 절반으로 감소함
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132003].levelList[level=1].desc
   EN: [WhenUse] Inflict +2 [Combustion] Count\n[WinDuel] Inflict [Combustion] equal to [Combustion] on target\n[DefeatDuel] Gain the following effects:\n- Damage dealt by this Skill cannot Stagger the target\n- If this is a Wrath Skill, remove [Combustion] on the target\n- Halve the amount of [Combustion] and [Combustion] Count this Skill inflicts
   PL: [WhenUse] nakłada 2 Licznika [Combustion]\n[WinDuel] nakłada [Combustion] równy [Combustion] celu\n[DefeatDuel] zyskuje następujące efekty:\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n- jeżeli to Umiejętność Gniewu, usuwa [Combustion] celu\n- ilość nakładanych [Combustion] i Liczników [Combustion] maleje o połowę

171. [AI · desc] [UnBrokenCoinOnSucceedAttack] 피해량의 70%만큼 흐트러짐 손상 입힘
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=877205].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [UnBrokenCoinOnSucceedAttack] Raise the target's Stagger Threshold by 70% of damage dealt
   PL: [UnBrokenCoinOnSucceedAttack] podnosi Próg Przełamania celu o 70% zadanych obrażeń

172. [AI · desc] - 이 피해로 흐트러짐 상태가 된 적에게 [Combustion] 10 부여
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].coinlist[#2].coindescs[#2].desc ; dataList[id=877205].levelList[level=1].coinlist[#2].coindescs[#2].desc
   EN: - Inflict 10 [Combustion] against targets that have been Staggered by this
   PL: - nakłada 10 [Combustion] wrogom, którzy przeszli w Przełamanie od tych obrażeń

173. [AI · name] 홍염살
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132005].levelList[level=1].name ; dataList[id=877205].levelList[level=1].name
   EN: Ardor Blossom Star
   PL: Gwiazda Płomiennego Kwiatu

174. [AI · desc] [WideAreaRampage]\n속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬 종료시까지 흐트러짐 상태가 되지 않음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132204].levelList[level=1].desc
   EN: [WideAreaRampage]\nCan Clash with this Skill regardless of Speed; cannot be Staggered until this Skill ends\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WideAreaRampage]\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie do końca tej Umiejętności\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

175. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬 종료시까지 흐트러짐 상태가 되지 않음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132205].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered until this Skill ends\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] End this turn
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie do końca tej Umiejętności\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] kończy tę turę

176. [AI · desc] [WhenUse] 자신의 정신력이 10 이상이면 망을 1개 생성. 최종 위력 +5\n속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 이 스킬에서 망을 생성했으면, 정신력 -10\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132209].levelList[level=1].desc
   EN: [WhenUse] At 10+ SP, generate 1 Mang. Final Power +5\nCan Clash with this Skill regardless of Speed; cannot be Staggered until this Skill ends\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] If this skill generated 1 Mang, lose 10 SP\n[EndSkill] End this turn
   PL: [WhenUse] przy SP równym 10 lub więcej tworzy 1 Mang. Moc Końcowa +5\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] jeżeli ta Umiejętność utworzyła 1 Mang, traci 10 SP\n[EndSkill] kończy tę turę

177. [AI · desc] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 마지막 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -50%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132502].levelList[level=1].desc
   EN: Final Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert the final Coin to [SuperCoin]\n[DefeatDuel] Deal -50% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[WhenUse] Gain 2 [Breath]
   PL: Moc Końcowa +1 za każde 6 łącznie ([Breath] jednostki + [Sinking] celu) (maks. 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>jeżeli jednostka ma [PressureOfPrescript] albo cel ma [IndexPrescriptTargetToPersonality]</u></b></mark></color>, ostatnia Moneta zmienia się w [SuperCoin]\n[DefeatDuel] zadaje o 50% mniej obrażeń; przy trafieniu nie Przełamie celu i nie uruchamia [Sinking] celu\n[WhenUse] zyskuje 2 [Breath]

178. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 2이면, 대상 변경 불가</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>수비 스킬 발동 불가</u></b></mark></color>\n자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 3)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -80%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132503].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>At 2 [PressureOfPrescript], cannot change target</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>Does not trigger Defense Skills</u></b></mark></color>\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 3)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert all Coins to [SuperCoin]s\n[DefeatDuel] Deal -80% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count
   PL: <color=#ff6000><mark=#ff000040><b><u>przy 2 [PressureOfPrescript] nie może zmienić celu</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>nie uruchamia Umiejętności obrony</u></b></mark></color>\nMoc Końcowa +1 za każde 6 łącznie ([Breath] jednostki + [Sinking] celu) (maks. 3)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>jeżeli jednostka ma [PressureOfPrescript] albo cel ma [IndexPrescriptTargetToPersonality]</u></b></mark></color>, wszystkie Monety zmieniają się w [SuperCoin]y\n[DefeatDuel] zadaje o 80% mniej obrażeń; przy trafieniu nie Przełamie celu i nie uruchamia [Sinking] celu\n[WhenUse] zyskuje 2 [Breath] i 2 Licznika [Breath]

179. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>속도와 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[DefeatDuel] [ResultReduction] 3, [Paralysis] 4 얻음\n[DefeatDuel] 피해량 -90%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[EndSkill] [PressureOfPrescript] 전부 소모
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132504].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[DefeatDuel] Gain 3 [ResultReduction] and 4 [Paralysis]\n[DefeatDuel] Deal -90% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] Consume all [PressureOfPrescript]
   PL: <color=#ff6000><mark=#ff000040><b><u>może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości</u></b></mark></color>\n[DefeatDuel] zyskuje 3 [ResultReduction] i 4 [Paralysis]\n[DefeatDuel] zadaje o 90% mniej obrażeń; przy trafieniu nie Przełamie celu i nie uruchamia [Sinking] celu\n[EndSkill] zużywa wszystkie [PressureOfPrescript]

180. [AI · desc] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 마지막 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -50%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[WhenUse] [Breath] 2 얻음\n[EndSkill] 정신력 3 감소
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132506].levelList[level=1].desc
   EN: Final Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert the final Coin to [SuperCoin]\n[DefeatDuel] Deal -50% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[WhenUse] Gain 2 [Breath]\n[EndSkill] Lose 3 SP
   PL: Moc Końcowa +1 za każde 6 łącznie ([Breath] jednostki + [Sinking] celu) (maks. 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>jeżeli jednostka ma [PressureOfPrescript] albo cel ma [IndexPrescriptTargetToPersonality]</u></b></mark></color>, ostatnia Moneta zmienia się w [SuperCoin]\n[DefeatDuel] zadaje o 50% mniej obrażeń; przy trafieniu nie Przełamie celu i nie uruchamia [Sinking] celu\n[WhenUse] zyskuje 2 [Breath]\n[EndSkill] traci 3 SP

181. [AI · desc] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[IndexPrescriptTargetToPersonality]이면, 피해량 +50%</u></b></mark></color>\n[WhenUse] [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n[DefeatDuel] 피해량 -80%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[EndSkill] 정신력 6 감소
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132507].levelList[level=1].desc
   EN: Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse]<color=#ff6000><mark=#ff000040><b><u>If the target has [IndexPrescriptTargetToPersonality], deal +50% damage</u></b></mark></color>\n[WhenUse] Gain 3 [Breath] and +3 [Breath] Count\n[DefeatDuel] Deal -80% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] Lose 6 SP
   PL: Moc Monety +1 za każde 6 łącznie ([Breath] jednostki + [Sinking] celu) (maks. 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>jeżeli jednostka ma [PressureOfPrescript] albo cel ma [IndexPrescriptTargetToPersonality]</u></b></mark></color>, wszystkie Monety tej Umiejętności zmieniają się w [SuperCoin]y\n[WhenUse]<color=#ff6000><mark=#ff000040><b><u>jeżeli cel ma [IndexPrescriptTargetToPersonality], zadaje +50% obrażeń</u></b></mark></color>\n[WhenUse] zyskuje 3 [Breath] i 3 Licznika [Breath]\n[DefeatDuel] zadaje o 80% mniej obrażeń; przy trafieniu nie Przełamie celu i nie uruchamia [Sinking] celu\n[EndSkill] traci 6 SP

182. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>속도와 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[IndexPrescriptTargetToPersonality]이면, 피해량 +100%</u></b></mark></color>\n[DefeatDuel] [ResultReduction] 3, [Paralysis] 4 얻음\n[DefeatDuel] 피해량 -90%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[EndSkill] 정신력 15 감소\n[EndSkill] [PressureOfPrescript] 전부 소모
   źródło: Skills_Abnormality-a1c9p2.json :: dataList[id=132508].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the target has [IndexPrescriptTargetToPersonality], deal +100% damage</u></b></mark></color>\n[DefeatDuel] Gain 3 [ResultReduction] and 4 [Paralysis]\n[DefeatDuel] Deal -90% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] Lose 15 SP\n[EndSkill] Consume all [PressureOfPrescript]
   PL: <color=#ff6000><mark=#ff000040><b><u>może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>jeżeli cel ma [IndexPrescriptTargetToPersonality], zadaje +100% obrażeń</u></b></mark></color>\n[DefeatDuel] zyskuje 3 [ResultReduction] i 4 [Paralysis]\n[DefeatDuel] zadaje o 90% mniej obrażeń; przy trafieniu nie Przełamie celu i nie uruchamia [Sinking] celu\n[EndSkill] traci 15 SP\n[EndSkill] zużywa wszystkie [PressureOfPrescript]

183. [AI · desc] 자신의 [Breath]이 6 이상이면, 코인 위력 + 1\n대상의 [Combustion]과 [Vibration]의 합 4당, 코인 위력 + 1 (최대 2)\n[WhenUse] [Breath] 횟수 3 증가\n[DefeatDuel] 최종 피해량이 50%만큼 감소하고, 크리티컬이 발동하지 않음.\n이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131406].levelList[level=1].desc
   EN: At 6+ [Breath], Coin Power +1\nCoin Power +1 for every 4 ([Combustion] + [Vibration]) on target (max 2)\n[WhenUse] Gain +3 [Breath] Count\n[DefeatDuel] Deal -50% final damage and does not hit Critically.\nDamage dealt by this Skill cannot Stagger the target
   PL: przy 6+ [Breath], Moc Monety +1\nMoc Monety +1 za każde 4 łącznie ([Combustion] + [Vibration]) celu (maks. 2)\n[WhenUse] zyskuje 3 Licznika [Breath]\n[DefeatDuel] zadaje o 50% mniej końcowych obrażeń i nie zadaje trafienia krytycznego.\nobrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

184. [AI · desc] [CantChangeTarget]\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n<color=#ff6000><mark color=#ff000040><b><u>[FutureEyeOn] 수치 1당, 기본 위력 + 1, 피해량 + 10%</color></mark></b></u>\n[WhenUse] 대상의 현재 체력이 50% 이하면, 피해량 + 100%\n[WhenUse] 정신력이 0 이상이면, 망(望) 하나를 생성함\n- 기본 위력 + 4\n[WhenUse] [Breath] 횟수 3 증가\n[WinDuel] [Breath] 5 얻음\n[DefeatDuel] 최종 피해량이 50%만큼 감소하고, 크리티컬이 발동하지 않음.\n이 스킬의 피해로 대상이 흐트러지지 않음\n[EnemyKill] 다음 턴에 무작위 수감자 1명에게 [TeachersPrey] 부여\n[EndSkill] [FullReload] (턴당 1회)\n[EndSkill] 망을 생성했으면, 정신력 10만큼 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=131407].levelList[level=1].desc
   EN: [CantChangeTarget]\nCannot be Staggered before using this Skill\n<color=#ff6000><mark color=#ff000040><b><u>Base Power +1 and deal +10% damage for every [FutureEyeOn] Stack</color></mark></b></u>\n[WhenUse] If target has 50% or less HP, deal +100% damage\n[WhenUse] At 0+ SP, generate 1 Mang (望)\n- Base Power +4\n[WhenUse] Gain +3 [Breath] Count\n[WinDuel] Gain 5 [Breath]\n[DefeatDuel] Deal -50% final damage and does not hit Critically.\nDamage dealt by this Skill cannot Stagger the target\n[EnemyKill] Inflict [TeachersPrey] against a random Sinner next turn\n[EndSkill] [FullReload] (once per turn)\n[EndSkill] If this Skill generated Mang, lose 10 SP
   PL: [CantChangeTarget]\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\n<color=#ff6000><mark color=#ff000040><b><u>Moc Bazowa +1 i zadaje +10% obrażeń za każdy Licznik [FutureEyeOn]</u></b></mark></color>\n[WhenUse] jeżeli aktualne HP celu wynosi 50% lub mniej, zadaje +100% obrażeń\n[WhenUse] przy SP równym 0 lub więcej tworzy 1 Mang (望)\n- Moc Bazowa +4\n[WhenUse] zyskuje 3 Licznika [Breath]\n[WinDuel] zyskuje 5 [Breath]\n[DefeatDuel] zadaje o 50% mniej końcowych obrażeń i nie zadaje trafienia krytycznego.\nobrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EnemyKill] nakłada [TeachersPrey] losowemu Grzesznikowi w następnej turze\n[EndSkill] [FullReload] (1 raz na turę)\n[EndSkill] jeżeli ta Umiejętność utworzyła Mang, traci 10 SP

185. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬 종료시까지 흐트러짐 상태가 되지 않음\n[WhenUse] 자신의 정신력이 20 이상이면 망을 3개 생성, 최종 위력 +10\n[EndSkill] 이 스킬에서 망을 생성했으면, 정신력 -20\n[WinDuel] [SlashDamageUp] 2 얻음\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132210].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed; this unit cannot be Staggered until this Skill ends\n[WhenUse] At 20+ SP, generate 3 Mang. Final Power +10\n[EndSkill] If this Skill generated Mang, lose 20 SP\n[WinDuel] Gain 2 [SlashDamageUp]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie do końca tej Umiejętności\n[WhenUse] przy SP równym 20 lub więcej tworzy 3 Mang. Moc Końcowa +10\n[EndSkill] jeżeli ta Umiejętność utworzyła Mang, traci 20 SP\n[WinDuel] zyskuje 2 [SlashDamageUp]\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

186. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬 종료시까지 흐트러짐 상태가 되지 않음\n[StartBattle] 이번 턴에 수비 스킬을 장착한 적 1명당 [AttackDmgDown] 1 얻음 (최대 5)\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132212].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered until this Skill ends\n[StartBattle] Gain 1 [AttackDmgDown] for every enemy that has equipped Defense Skill this turn (max 5)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; nie przechodzi w Przełamanie do końca tej Umiejętności\n[StartBattle] zyskuje 1 [AttackDmgDown] za każdego wroga, który w tej turze wyposażył Umiejętność obrony (maks. 5)\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

187. [AI · desc] [DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132213].levelList[level=1].desc
   EN: [DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 80% mniej końcowych obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

188. [AI · desc] [EndSkill] 대상이 사망했거나 흐트러지면 이 스킬 재사용 (턴 당 3회)
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132214].levelList[level=1].desc
   EN: [EndSkill] Reuse this Skill if target is defeated or Staggered (3 times per turn)
   PL: [EndSkill] jeżeli cel zginął albo przeszedł w Przełamanie, używa tej Umiejętności ponownie (3 razy na turę)

189. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132702].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=132702].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=132802].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=132802].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 5
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 5

190. [AI · desc] [OnSucceedAttack] 흐트러짐 회복 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132705].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=132711].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=132806].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=134105].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 10
   PL: [OnSucceedAttack] obniża Próg Przełamania użytkownika o 10

191. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132708].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=132708].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 10

192. [AI · desc] 대상의 [Laceration]이 5 이상이면 기본 위력 +2\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132801].levelList[level=1].desc
   EN: If target has 5+ [Laceration], Base Power +2\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: jeżeli cel ma 5+ [Laceration], Moc Bazowa +2\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

193. [AI · desc] 이 스킬은 [HeatingWireOnSpider] 상태일 때 열선[TabExplain] 효과가 적용됨\n대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, 코인 적중시 대상의 [Laceration] 횟수 1 증가\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132804].levelList[level=1].desc
   EN: Thermal Blade Skill. \nWhen in [HeatingWireOnSpider] state, this Skill activates its Thermal Blade effects\nIf target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpiderDaughter], inflict +1 [Laceration] Count On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Umiejętność termicznego ostrza.\nw stanie [HeatingWireOnSpider] ta Umiejętność uruchamia swoje efekty termicznego ostrza\njeżeli cel ma 4+ [Laceration], Moc Monety +1\n[WhenUse] jeżeli ta jednostka ma [ReinforcedTattooSpiderDaughter], przy trafieniu Monety nakłada 1 Licznika [Laceration]\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

194. [AI · desc] [UnBrokenCoinOnSucceedAttack] 흐트러짐 손상 5
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].coinlist[#3].coindescs[#2].desc
   EN: [UnBrokenCoinOnSucceedAttack] Raise Stagger Threshold by 5
   PL: [UnBrokenCoinOnSucceedAttack] podnosi Próg Przełamania o 5

195. [AI · desc] 이 스킬은 [HeatingWireOnSpider] 상태일 때 열선[TabExplain] 효과가 적용됨\n[WhenUse] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, 코인 적중시 대상의 [Laceration] 횟수 1 증가\n[WhenUse] 자신의 체력이 40% 이하일 때, 피해량 +60%\n[WhenUse] 자신의 [GotACompliment]가 5 이상이면, 코인 적중시 50% 확률로 [Paralysis] 1 부여\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [ResentmentSpiderDaughter]을 전부 소모하고, [GotACompliment] 1 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=132805].levelList[level=1].desc
   EN: Thermal Blade Skill. \nWhen in [HeatingWireOnSpider] state, this Skill activates its Thermal Blade effects\n[WhenUse] If this unit has [ReinforcedTattooSpiderDaughter], inflict +1 [Laceration] Count On Coin Hit\n[WhenUse] At 40% or less HP, deal +60% damage\n[WhenUse] At 5+ [GotACompliment], 50% chance to inflict 1 [Paralysis] On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[EndSkill] Consume all [ResentmentSpiderDaughter] on self and gain 1 [GotACompliment]
   PL: Umiejętność termicznego ostrza.\nw stanie [HeatingWireOnSpider] ta Umiejętność uruchamia swoje efekty termicznego ostrza\n[WhenUse] jeżeli ta jednostka ma [ReinforcedTattooSpiderDaughter], przy trafieniu Monety nakłada 1 Licznika [Laceration]\n[WhenUse] przy HP równym 40% lub mniej zadaje +60% obrażeń\n[WhenUse] przy 5+ [GotACompliment], przy trafieniu Monety nakłada 1 [Paralysis] z szansą 50%\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] zużywa wszystkie [ResentmentSpiderDaughter] jednostki i zyskuje 1 [GotACompliment]

196. [AI · desc] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태로 만들고 다음 턴에 [LivingSpecimenTheRings]으로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133101].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=133108].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack]\n<color=#ff6000><mark=#ff000040><b><u>Stagger target and turn target into [LivingSpecimenTheRings] next turn</u></b></mark></color>
   PL: [OnSucceedAttack]\n<color=#ff6000><mark=#ff000040><b><u>Przełamie cel i przekształci go w [LivingSpecimenTheRings] w następnej turze</u></b></mark></color>

197. [AI · desc] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133102].levelList[level=1].desc
   EN: [WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

198. [AI · desc] 신체관극을 대상으로 우선 지정함\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133103].levelList[level=1].desc
   EN: Prioritizes Corpus Theaters\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: Corpus Theaters\n[WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

199. [AI · desc] 이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 피해량이 60%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [MineTheRings] 소멸
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133104].levelList[level=1].desc
   EN: During the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -60% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] [MineTheRings] expires
   PL: w turze, w której ta jednostka ma wyposażoną tę Umiejętność, zyskuje 1 [PlusCoinValueDown] i 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>przy otrzymaniu trafienia od Umiejętności ataku</u></b></mark></color> (1 raz na Umiejętność; maks. 3 razy na turę)\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\nza każdego celu zabitego tą Umiejętnością przywraca 15 SP\n[StartBattle] zyskuje 4 [Protection]\n[WhenUse] zadaje +3% obrażeń za każde 6 łącznie ([Laceration] głównego celu + [Laceration] celu dodatkowego) (maks. 30%)\n[DefeatDuel] zadaje o 60% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] [MineTheRings] wygasa

200. [AI · desc] [DuelCounter]\n[SupportProtect] 전용 스킬\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [Protection] 1 얻음\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133107].levelList[level=1].desc ; dataList[id=133607].levelList[level=1].desc
   EN: [DuelCounter]\n[SupportProtect] exclusive Skill\nCannot be Staggered before using this Skill\n[WhenUse] Gain 1 [Protection]\n[WhenUse] If target has 6+ [Laceration], Coin Power +1
   PL: [DuelCounter]\nUmiejętność wyłącznie dla [SupportProtect]\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[WhenUse] zyskuje 1 [Protection]\n[WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1

201. [AI · desc] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133604].levelList[level=1].desc
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

202. [AI · desc] 이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 피해량이 60%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [BoneBladeTheRings] 소멸
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133605].levelList[level=1].desc
   EN: During the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -60% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] [BoneBladeTheRings] expires
   PL: w turze, w której ta jednostka ma wyposażoną tę Umiejętność, zyskuje 1 [PlusCoinValueDown] i 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>przy otrzymaniu trafienia od Umiejętności ataku</u></b></mark></color> (1 raz na Umiejętność; maks. 3 razy na turę)\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\nza każdego celu zabitego tą Umiejętnością przywraca 15 SP\n[StartBattle] zyskuje 4 [Protection]\n[WhenUse] zadaje +3% obrażeń za każde 6 łącznie ([Laceration] głównego celu + [Laceration] celu dodatkowego) (maks. 30%)\n[DefeatDuel] zadaje o 60% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] [BoneBladeTheRings] wygasa

203. [AI · desc] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 마지막 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량 -50%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[WhenUse] [Breath] 2 얻음\n[EndSkill] 정신력 3 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133702].levelList[level=1].desc
   EN: Final Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert the final Coin to [SuperCoin]\n[DefeatDuel] Deal -50% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[WhenUse] Gain 2 [Breath]\n[EndSkill] Lose 3 SP
   PL: Moc Końcowa +1 za każde 6 łącznie ([Breath] jednostki + [Sinking] celu) (maks. 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>jeżeli jednostka ma [PressureOfPrescript] albo cel ma [IndexPrescriptTargetToPersonality]</u></b></mark></color>, ostatnia Moneta zmienia się w [SuperCoin]\n[DefeatDuel] zadaje o 50% mniej obrażeń; przy trafieniu nie Przełamie celu i nie uruchamia [Sinking] celu\n[WhenUse] zyskuje 2 [Breath]\n[EndSkill] traci 3 SP

204. [AI · desc] 자신의 [Breath]과 대상의 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>[PressureOfPrescript]이 있거나, [IndexPrescriptTargetToPersonality]이면,</u></b></mark></color> 모든 코인이 [SuperCoin]으로 변경됨\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[IndexPrescriptTargetToPersonality]이면, 피해량 +50%</u></b></mark></color>\n[WhenUse] [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n[DefeatDuel] 피해량 -80%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[EndSkill] 정신력 6 감소
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133703].levelList[level=1].desc
   EN: Coin Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit has [PressureOfPrescript], or if target has [IndexPrescriptTargetToPersonality]</u></b></mark></color>, convert all Coins on this Skill to [SuperCoin]s\n[WhenUse]<color=#ff6000><mark=#ff000040><b><u>If the target has [IndexPrescriptTargetToPersonality], deal +50% damage</u></b></mark></color>\n[WhenUse] Gain 3 [Breath] and +3 [Breath] Count\n[DefeatDuel] Deal -80% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] Lose 6 SP
   PL: Moc Monety +1 za każde 6 łącznie ([Breath] jednostki + [Sinking] celu) (maks. 2)\n[StartBattle] <color=#ff6000><mark=#ff000040><b><u>jeżeli jednostka ma [PressureOfPrescript] albo cel ma [IndexPrescriptTargetToPersonality]</u></b></mark></color>, wszystkie Monety tej Umiejętności zmieniają się w [SuperCoin]y\n[WhenUse]<color=#ff6000><mark=#ff000040><b><u>jeżeli cel ma [IndexPrescriptTargetToPersonality], zadaje +50% obrażeń</u></b></mark></color>\n[WhenUse] zyskuje 3 [Breath] i 3 Licznika [Breath]\n[DefeatDuel] zadaje o 80% mniej obrażeń; przy trafieniu nie Przełamie celu i nie uruchamia [Sinking] celu\n[EndSkill] traci 6 SP

205. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>속도와 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>[IndexPrescriptTargetToPersonality]이면, 피해량 +100%</u></b></mark></color>\n[DefeatDuel] [ResultReduction] 3, [Paralysis] 4 얻음\n[DefeatDuel] 피해량 -90%, 적중시 대상을 흐트러뜨리지 않고 [Sinking] 효과를 발동하지 않음\n[EndSkill] 정신력 15 감소\n[EndSkill] [PressureOfPrescript] 전부 소모
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133704].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>Can Clash with this Skill regardless of Speed</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If the target has [IndexPrescriptTargetToPersonality], deal +100% damage</u></b></mark></color>\n[DefeatDuel] Gain 3 [ResultReduction] and 4 [Paralysis]\n[DefeatDuel] Deal -90% damage; On Hit, does not Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] Lose 15 SP\n[EndSkill] Consume all [PressureOfPrescript]
   PL: <color=#ff6000><mark=#ff000040><b><u>może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości</u></b></mark></color>\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>jeżeli cel ma [IndexPrescriptTargetToPersonality], zadaje +100% obrażeń</u></b></mark></color>\n[DefeatDuel] zyskuje 3 [ResultReduction] i 4 [Paralysis]\n[DefeatDuel] zadaje o 90% mniej obrażeń; przy trafieniu nie Przełamie celu i nie uruchamia [Sinking] celu\n[EndSkill] traci 15 SP\n[EndSkill] zużywa wszystkie [PressureOfPrescript]

206. [AI · desc] 속도에 관계없이 이 스킬과 합을 할 수 있음\n자신의 [DicipleLittleFinger] 1 당 피해량 +1%\n[WhenUse] 자신의 [DicipleLittleFinger] 10 당 코인 위력 +1\n[DefeatDuel] 피해량이 80% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133807].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nDeal +1% damage for every [DicipleLittleFinger] on self\n[WhenUse] Coin Power +1 for every 10 [DicipleLittleFinger] on self\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\nzadaje +1% obrażeń za każdy [DicipleLittleFinger] jednostki\n[WhenUse] Moc Monety +1 za każde 10 [DicipleLittleFinger] jednostki\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

207. [AI · desc] 대상의 부정적인 효과 종류 1개당, 피해량 +20% (최대 100%)\n대상의 [OffenseBug] 2당, 피해량 +10%\n[DefeatDuel] 피해량 80% 감소, 해당 피해로 흐트러짐이 발생하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133902].levelList[level=1].desc
   EN: Deal +20% damage for every type of negative effect on target (max 100%)\nDeal +10% damage for every 2 [OffenseBug] on target\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: zadaje +20% obrażeń za każdy typ negatywnych efektów celu (maks. 100%)\nzadaje +10% obrażeń za każde 2 [OffenseBug] celu\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

208. [AI · desc] 대상의 부정적인 효과 종류 1개당, 피해량 +20% (최대 100%)\n대상의 [OffenseBug] 2당, 피해량 +10%\n[WhenUse] 자신의 [Charge] 횟수 10 증가\n[StartDuel] 자신의 [Charge] 횟수 5 감소\n[DefeatDuel] 피해량 80% 감소, 해당 피해로 흐트러짐이 발생하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133904].levelList[level=1].desc
   EN: Deal +20% damage for every type of negative effect on target (max 100%)\nDeal +10% damage for every 2 [OffenseBug] on target\n[WhenUse] Gain +10 [Charge] Count\n[StartDuel] Lose 5 [Charge] Count\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: zadaje +20% obrażeń za każdy typ negatywnych efektów celu (maks. 100%)\nzadaje +10% obrażeń za każde 2 [OffenseBug] celu\n[WhenUse] zyskuje 10 Licznika [Charge]\n[StartDuel] traci 5 Licznika [Charge]\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

209. [AI · desc] 대상의 부정적인 효과 종류 1개당, 피해량 +20% (최대 100%)\n대상의 [OffenseBug] 2당, 피해량 +10%\n[WhenUse] 합을 진행한 스킬의 <color=#ff6000><mark color=#ff000040><b><u>[SuperCoin] 1개당, 기본 위력 + 20</color></mark></b></u>\n[DefeatDuel] 피해량 80% 감소, 해당 피해로 흐트러짐이 발생하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133907].levelList[level=1].desc ; dataList[id=133908].levelList[level=1].desc
   EN: Deal +20% damage for every type of negative effect on target (max 100%)\nDeal +10% damage for every 2 [OffenseBug] on target\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Base Power +20 for every [SuperCoin] on the Skill</color></mark></b></u> this unit Clashed with\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: zadaje +20% obrażeń za każdy typ negatywnych efektów celu (maks. 100%)\nzadaje +10% obrażeń za każde 2 [OffenseBug] celu\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Moc Bazowa +20 za każdy [SuperCoin] Umiejętności</u></b></mark></color>, z którą stoczono Starcie\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

210. [AI · desc] [CantChangeTarget]\n[WhenUse] [Breath] 10 얻음, 자신의 [Breath] 횟수 4 증가\n[WinDuel] [Breath] 10 얻음\n[DefeatDuel] 피해량 80% 감소하고, 크리티컬이 발동하지 않음.\n해당 피해로 흐트러짐이 발생하지 않음\n[DefeatDuel] 다음 턴에 [Vulnerable] 5 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=133909].levelList[level=1].desc
   EN: [CantChangeTarget]\n[WhenUse] Gain 10 [Breath] and +4 [Breath] Count\n[WinDuel] Gain 10 [Breath]\n[DefeatDuel] Deal -80% damage and does not hit Critically\nDamage dealt by this Skill cannot Stagger the target\n[DefeatDuel] Gain 5 [Vulnerable] next turn
   PL: [CantChangeTarget]\n[WhenUse] zyskuje 10 [Breath] i 4 Licznika [Breath]\n[WinDuel] zyskuje 10 [Breath]\n[DefeatDuel] zadaje o 80% mniej obrażeń i nie zadaje trafienia krytycznego.\nobrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[DefeatDuel] zyskuje 5 [Vulnerable] w następnej turze

211. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 15
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134102].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=134102].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 15
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 15

212. [AI · desc] [UnBrokenCoinOnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134107].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [UnBrokenCoinOnSucceedAttack] Raise Stagger Threshold by 10
   PL: [UnBrokenCoinOnSucceedAttack] podnosi Próg Przełamania o 10

213. [AI · desc] [BeforeUse] 자신의 정신력 10 감소\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[DefeatDuel] 다음 턴에 [SkillPowerUp] 1 얻음 (턴당 2회)\n[BeforeAttack] (이 스킬의 코인 수 x 2)만큼 [Combustion] 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134107].levelList[level=1].desc
   EN: [BeforeUse] Lose 10 SP\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] Gain 1 [SkillPowerUp] next turn (2 times per turn)\n[BeforeAttack] Gain (# of Coins in this Skill x 2) [Combustion]
   PL: [BeforeUse] traci 10 SP\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[DefeatDuel] zyskuje 1 [SkillPowerUp] w następnej turze (2 razy na turę)\n[BeforeAttack] zyskuje (liczba Monet tej Umiejętności x 2) [Combustion]

214. [AI · desc] [BeforeUse] 자신의 정신력 10 감소\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%\n[BeforeAttack] (이 스킬의 코인 수 x 2)만큼 [Combustion] 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134108].levelList[level=1].desc
   EN: [BeforeUse] Lose 10 SP\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 50%- HP, deal +40% damage\n[BeforeAttack] Gain (# of Coins in this Skill x 2) [Combustion]
   PL: [BeforeUse] traci 10 SP\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[BeforeAttack] przy HP równym 50% lub mniej zadaje +40% obrażeń\n[BeforeAttack] zyskuje (liczba Monet tej Umiejętności x 2) [Combustion]

215. [AI · desc] [BeforeUse] 자신의 정신력 10 감소\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +60%\n[BeforeAttack] (이 스킬의 코인 수 x 2)만큼 [Combustion] 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134109].levelList[level=1].desc
   EN: [BeforeUse] Lose 10 SP\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 50%- HP, deal +60% damage\n[BeforeAttack] Gain (# of Coins in this Skill x 2) [Combustion]
   PL: [BeforeUse] traci 10 SP\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[BeforeAttack] przy HP równym 50% lub mniej zadaje +60% obrażeń\n[BeforeAttack] zyskuje (liczba Monet tej Umiejętności x 2) [Combustion]

216. [AI · desc] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134502].levelList[level=1].desc ; dataList[id=134503].levelList[level=1].desc
   EN: [WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

217. [AI · desc] [CantChangeTarget]\n이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 피해량이 60%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[DefeatDuel] [MineTheRings] 소멸\n[EndSkill] [MineTheRings] 소멸
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134504].levelList[level=1].desc
   EN: [CantChangeTarget]\nDuring the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -60% damage and damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] [MineTheRings] expires\n[EndSkill] [MineTheRings] expires
   PL: [CantChangeTarget]\nw turze, w której ta jednostka ma wyposażoną tę Umiejętność, zyskuje 1 [PlusCoinValueDown] i 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>przy otrzymaniu trafienia od Umiejętności ataku</u></b></mark></color> (1 raz na Umiejętność; maks. 3 razy na turę)\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\nza każdego celu zabitego tą Umiejętnością przywraca 15 SP\n[StartBattle] zyskuje 4 [Protection]\n[WhenUse] zadaje +3% obrażeń za każde 6 łącznie ([Laceration] głównego celu + [Laceration] celu dodatkowego) (maks. 30%)\n[DefeatDuel] zadaje o 60% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[DefeatDuel] [MineTheRings] wygasa\n[EndSkill] [MineTheRings] wygasa

218. [AI · desc] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태로 만들고 [LivingSpecimenTheRings]으로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134508].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack]\n<color=#ff6000><mark=#ff000040><b><u>Stagger target and turn target into [LivingSpecimenTheRings]</u></b></mark></color>
   PL: [OnSucceedAttack]\n<color=#ff6000><mark=#ff000040><b><u>Przełamie cel i przekształci go w [LivingSpecimenTheRings]</u></b></mark></color>

219. [AI · desc] [CantChangeTarget]\n이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 피해량이 60%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[DefeatDuel] [BoneBladeTheRings] 소멸\n[EndSkill] [BoneBladeTheRings] 소멸
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134605].levelList[level=1].desc
   EN: [CantChangeTarget]\nDuring the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -60% damage and damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] [BoneBladeTheRings] expires\n[EndSkill] [BoneBladeTheRings] expires
   PL: [CantChangeTarget]\nw turze, w której ta jednostka ma wyposażoną tę Umiejętność, zyskuje 1 [PlusCoinValueDown] i 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>przy otrzymaniu trafienia od Umiejętności ataku</u></b></mark></color> (1 raz na Umiejętność; maks. 3 razy na turę)\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\nza każdego celu zabitego tą Umiejętnością przywraca 15 SP\n[StartBattle] zyskuje 4 [Protection]\n[WhenUse] zadaje +3% obrażeń za każde 6 łącznie ([Laceration] głównego celu + [Laceration] celu dodatkowego) (maks. 30%)\n[DefeatDuel] zadaje o 60% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[DefeatDuel] [BoneBladeTheRings] wygasa\n[EndSkill] [BoneBladeTheRings] wygasa

220. [AI · desc] [UnlockBuff_Base] 단계 1당 최종 위력 +1 (최대 2)\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +30%\n- 타격 무기가 아닐 경우, 피해량 -15%\n[StartBattle] 다음 효과 누적 적용\n- [UnlockBuff_Rien2]면, 마지막 코인이 [SuperCoin]으로 변경됨\n- [UnlockBuff_Rien3]면, 이 스킬로 합 승리 시 10만큼 흐트러짐 회복\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134704].levelList[level=1].desc
   EN: Final Power +1 for every [UnlockBuff_Base] stage (max 2)\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +30% damage\n- Non-Blunt weapons deal -15% damage\n[StartBattle] Gain the following effects (effects are cumulative)\n- At [UnlockBuff_Rien2], convert the final Coin to [SuperCoin]\n- At [UnlockBuff_Rien3], on Clash Win with this Skill, lower user's Stagger Threshold by 10\n[WhenUse] Gain 2 [Breath]
   PL: Moc Końcowa +1 za każdy Etap [UnlockBuff_Base] (maks. 2)\nefekty zależą od typu ataku używanej broni\n- broń Uderzenia zadaje +30% obrażeń\n- broń niebędąca Uderzeniem zadaje o 15% mniej obrażeń\n[StartBattle] zyskuje następujące efekty (efekty się kumulują)\n- jeżeli jednostka ma [UnlockBuff_Rien2], ostatnia Moneta zmienia się w [SuperCoin]\n- jeżeli jednostka ma [UnlockBuff_Rien3], po wygranej w Starciu tą Umiejętnością obniża Próg Przełamania użytkownika o 10\n[WhenUse] zyskuje 2 [Breath]

221. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +50%\n- 타격 무기가 아닐 경우, 피해량 -25%\n[StartBattle] 다음 효과 누적 적용\n- [UnlockBuff_Rien2]면, 3,4번째 코인이 [SuperCoin]으로 변경됨\n- [UnlockBuff_Rien3]면, 이 스킬로 합 승리 시 15만큼 흐트러짐 피해\n[WhenUse] [Breath] 2 얻음, [Breath] 횟수 2 증가
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134707].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +50% damage\n- Non-Blunt weapons deal -25% damage\n[StartBattle] Gain the following effects (effects are cumulative)\n- At [UnlockBuff_Rien2], convert the 3rd and 4th Coins to [SuperCoin]s\n- At [UnlockBuff_Rien3], on Clash Win with this Skill, raise target's Stagger Threshold by 15\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\nefekty zależą od typu ataku używanej broni\n- broń Uderzenia zadaje +50% obrażeń\n- broń niebędąca Uderzeniem zadaje o 25% mniej obrażeń\n[StartBattle] zyskuje następujące efekty (efekty się kumulują)\n- jeżeli jednostka ma [UnlockBuff_Rien2], 3. i 4. Moneta zmieniają się w [SuperCoin]y\n- jeżeli jednostka ma [UnlockBuff_Rien3], po wygranej w Starciu tą Umiejętnością podnosi Próg Przełamania celu o 15\n[WhenUse] zyskuje 2 [Breath] i 2 Licznika [Breath]

222. [AI · desc] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n- 합 위력 +5 (<color=#ff6000><mark=#ff000040><b><u>자신의 [KarmaOfIndexRien] 10당 1씩 감소, 최소 0</u></b></mark></color>)\n[WhenUse] 정신력이 0 이상이면, 망 1개 생성\n- 피해량이 40%만큼 증가하고 최종 위력 +4\n[WinDuel] \n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 3, [Binding] 1, [Vulnerable] 1 부여\n[DefeatDuel] \n- [AttackDmgDown] 4, [Paralysis] 9 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 20만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134711].levelList[level=1].desc
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 3 [Breath] and +3 [Breath] Count\n- Clash Power +5 (<color=#ff6000><mark=#ff000040><b><u>Clash Power gained is reduced by 1 for every 10 [KarmaOfIndexRien] on self, down to 0</u></b></mark></color>)\n[WhenUse] At 0+ SP, generate 1 Mang\n- Deal +40% damage; Final Power +4\n\n[WinDuel]\n- Gain 3 [Breath] and +3 [Breath] Count\n- Attack End: Inflict 3 [Laceration], 1 [Binding], and 1 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Gain 4 [AttackDmgDown] and 9 [Paralysis]\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 20 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>ta Umiejętność nie uruchamia Umiejętności obrony celu</u></b></mark></color>\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- zyskuje 3 [Breath] i 3 Licznika [Breath]\n- Moc Starcia +5 (<color=#ff6000><mark=#ff000040><b><u>zyskiwana Moc Starcia maleje o 1 za każde 10 [KarmaOfIndexRien] jednostki, do 0</u></b></mark></color>)\n[WhenUse] przy SP równym 0 lub więcej tworzy 1 Mang\n- zadaje +40% obrażeń; Moc Końcowa +4\n\n[WinDuel]\n- zyskuje 3 [Breath] i 3 Licznika [Breath]\n- na koniec Ataku nakłada 3 [Laceration], 1 [Binding] i 1 [Vulnerable] w następnej turze wszystkim celom trafionym przez tę jednostkę\n[DefeatDuel]\n- zyskuje 4 [AttackDmgDown] i 9 [Paralysis]\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n[EndSkill] jeżeli ta Umiejętność utworzyła Mang, traci 20 SP\n[EndSkill] kończy tę turę

223. [AI · desc] 타격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +40%\n- 타격 무기가 아닐 경우, 피해량 -20%\n[WhenUse] [Breath] 2 얻음, [Breath] 횟수 1 증가\n[WinDuel] 15만큼 흐트러짐 회복\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 발동하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134804].levelList[level=1].desc
   EN: Blunt weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Blunt weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Blunt weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +40% damage\n- Non-Blunt weapons deal -20% damage\n[WhenUse] Gain 2 [Breath] and +1 [Breath] Count\n[WinDuel] Lower user's Stagger Threshold by 15\n- At 75+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: broń Uderzenia pojawia się częściej\n- przy 75+ [KarmaOfIndexRien_2Phase], częstotliwość maleje\n- przy 150+ [KarmaOfIndexRien_2Phase], częstotliwość maleje dodatkowo\nefekty zależą od typu ataku używanej broni\n- broń Uderzenia zadaje +40% obrażeń\n- broń niebędąca Uderzeniem zadaje o 20% mniej obrażeń\n[WhenUse] zyskuje 2 [Breath] i 1 Licznika [Breath]\n[WinDuel] obniża Próg Przełamania użytkownika o 15\n- przy 75+ [KarmaOfIndexRien_2Phase], ten efekt nie uruchamia się

224. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 타격 스킬 또는 료슈가 아니면</u></b></mark></color>, 코인 위력 +2, 피해량 +50%\n- 타격 스킬 또는 료슈에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n타격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +60%\n- 타격 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 25만큼 흐트러짐 피해\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134807].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Blunt Skill or a non-Ryōshū unit</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Blunt Skill or Ryōshū:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nBlunt weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Blunt weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Blunt weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +60% damage\n- Non-Blunt weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Raise target's Stagger Threshold by 25\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli ta jednostka ma [BlackNightmare]:\n- wszystkie Monety zmieniają się w [SuperCoin]y\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli przeciwnik w Starciu nie używa Umiejętności Uderzenia i nie jest Ryōshū</u></b></mark></color>, Moc Monety +2 i zadaje +50% obrażeń\n- po przegranej w Starciu z Umiejętnością Uderzenia albo z Ryōshū:\n  - Moc Monety -2 i zadaje o 50% mniej obrażeń\n  - obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n\nbroń Uderzenia pojawia się częściej\n- przy 75+ [KarmaOfIndexRien_2Phase], częstotliwość maleje\n- przy 150+ [KarmaOfIndexRien_2Phase], częstotliwość maleje dodatkowo\nefekty zależą od typu ataku używanej broni\n- broń Uderzenia zadaje +60% obrażeń\n- broń niebędąca Uderzeniem zadaje o 30% mniej obrażeń\n[WhenUse] zyskuje 3 [Breath] i 2 Licznika [Breath]\n[WinDuel] podnosi Próg Przełamania celu o 25\n- przy 150+ [KarmaOfIndexRien_2Phase], ten efekt nie uruchamia się

225. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 관통 스킬 또는 료슈가 아니면</u></b></mark></color>, 코인 위력 +2, 피해량 +50%\n- 관통 스킬 또는 료슈에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n관통 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 관통 무기일 경우, 피해량 +60%\n- 관통 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 다음 턴에 [AttackDmgUp] 2 얻음\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134808].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Pierce Skill or a non-Ryōshū unit</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Pierce Skill or Ryōshū:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nPierce weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Pierce weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Pierce weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Pierce weapons deal +60% damage\n- Non-Pierce weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Gain 2 [AttackDmgUp] next turn\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli ta jednostka ma [BlackNightmare]:\n- wszystkie Monety zmieniają się w [SuperCoin]y\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli przeciwnik w Starciu nie używa Umiejętności Przebicia i nie jest Ryōshū</u></b></mark></color>, Moc Monety +2 i zadaje +50% obrażeń\n- po przegranej w Starciu z Umiejętnością Przebicia albo z Ryōshū:\n  - Moc Monety -2 i zadaje o 50% mniej obrażeń\n  - obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n\nbroń Przebicia pojawia się częściej\n- przy 75+ [KarmaOfIndexRien_2Phase], częstotliwość maleje\n- przy 150+ [KarmaOfIndexRien_2Phase], częstotliwość maleje dodatkowo\nefekty zależą od typu ataku używanej broni\n- broń Przebicia zadaje +60% obrażeń\n- broń niebędąca Przebiciem zadaje o 30% mniej obrażeń\n[WhenUse] zyskuje 3 [Breath] i 2 Licznika [Breath]\n[WinDuel] zyskuje 2 [AttackDmgUp] w następnej turze\n- przy 150+ [KarmaOfIndexRien_2Phase], ten efekt nie uruchamia się

226. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 참격 스킬 또는 료슈가 아니면,</u></b></mark></color> 코인 위력 +2, 피해량 +50%\n- 참격 스킬 또는 료슈에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n참격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 참격 무기일 경우, 피해량 +60%\n- 참격 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 최종 위력 +3\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134809].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Slash Skill or a non-Ryōshū unit</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Slash Skill or Ryōshū:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nSlash weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Slash weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Slash weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Slash weapons deal +60% damage\n- Non-Slash weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Final Power +3\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli ta jednostka ma [BlackNightmare]:\n- wszystkie Monety zmieniają się w [SuperCoin]y\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli przeciwnik w Starciu nie używa Umiejętności Cięcia i nie jest Ryōshū</u></b></mark></color>, Moc Monety +2 i zadaje +50% obrażeń\n- po przegranej w Starciu z Umiejętnością Cięcia albo z Ryōshū:\n  - Moc Monety -2 i zadaje o 50% mniej obrażeń\n  - obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n\nbroń Cięcia pojawia się częściej\n- przy 75+ [KarmaOfIndexRien_2Phase], częstotliwość maleje\n- przy 150+ [KarmaOfIndexRien_2Phase], częstotliwość maleje dodatkowo\nefekty zależą od typu ataku używanej broni\n- broń Cięcia zadaje +60% obrażeń\n- broń niebędąca Cięciem zadaje o 30% mniej obrażeń\n[WhenUse] zyskuje 3 [Breath] i 2 Licznika [Breath]\n[WinDuel] Moc Końcowa +3\n- przy 150+ [KarmaOfIndexRien_2Phase], ten efekt nie uruchamia się

227. [AI · desc] <color=#ff6000><mark=#ff000040><b><u>료슈 이외의 대상이 합 불가능\n- 료슈는 속도와 상관없이 이 스킬과 합을 할 수 있음</u></b></mark></color>\n일방 공격 시, 코인 위력 +2, 피해량 +50%\n[DefeatDuel]\n- 코인 위력 -2, 피해량 -50%\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndBattle] <color=#ff6000><mark=#ff000040><b><u>합에서 패배했으면, [BurningWoundRien] 1 얻음</u></b></mark></color>\n- [BlackNightmare] 관련 특수 효과가 있는 스킬 3종이 이번 턴 동안 전부 합에서 패배했으면, 대신 2 얻음
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134810].levelList[level=1].desc
   EN: <color=#ff6000><mark=#ff000040><b><u>Only Ryōshū can Clash against this Skill</u></b></mark></color>\n- Ryōshū can Clash with this Skill regardless of Speed\nOn Unopposed Attack, Coin Power +2 and deal +50% damage\n\n[DefeatDuel]\n- Coin Power -2 and deal -50% damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\n[EndBattle] <color=#ff6000><mark=#ff000040><b><u>If this unit lost the Clash, gain 1 [BurningWoundRien]</u></b></mark></color>\n- If all 3 Skills with [BlackNightmare]-related unique effects lost the Clash this turn, gain 2 [BurningWoundRien] instead
   PL: <color=#ff6000><mark=#ff000040><b><u>tylko Ryōshū może stoczyć Starcie z tą Umiejętnością\n- Ryōshū może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości</u></b></mark></color>\nprzy nieprzeciwstawianym ataku Moc Monety +2 i zadaje +50% obrażeń\n\n[DefeatDuel]\n- Moc Monety -2 i zadaje o 50% mniej obrażeń\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n\n[EndBattle] <color=#ff6000><mark=#ff000040><b><u>jeżeli jednostka przegrała Starcie, zyskuje 1 [BurningWoundRien]</u></b></mark></color>\n- jeżeli wszystkie 3 Umiejętności ze specjalnymi efektami [BlackNightmare] przegrały Starcie w tej turze, zamiast tego zyskuje 2 [BurningWoundRien]

228. [AI · desc] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 6 얻음, 자신의 [Breath] 횟수 6 증가\n- 합 위력 +10 (<color=#ff6000><mark=#ff000040><b><u>자신의 [KarmaOfIndexRien_2Phase] 20당 1씩 감소</u></b></mark></color>)\n[WhenUse] 정신력이 0 이상이면, 망 2개 생성\n- 피해량이 70%만큼 증가하고 최종 위력 +6\n[WinDuel]\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 4, [Binding] 2, [Vulnerable] 2 부여\n[DefeatDuel] \n- [AttackDmgDown] 6, [Paralysis] 9 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 25만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134811].levelList[level=1].desc
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 6 [Breath] and +6 [Breath] Count\n- Clash Power +10 (<color=#ff6000><mark=#ff000040><b><u>Clash Power gained is reduced by 1 for every 20 [KarmaOfIndexRien_2Phase] on self</u></b></mark></color>)\n[WhenUse] At 0+ SP, generate 2 Mangs\n- Deal +70% damage; Final Power +6\n\n[WinDuel]\n- Attack End: Inflict 4 [Laceration], 2 [Binding], and 2 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Gain 6 [AttackDmgDown] and 9 [Paralysis]\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 25 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>ta Umiejętność nie uruchamia Umiejętności obrony celu</u></b></mark></color>\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- zyskuje 6 [Breath] i 6 Licznika [Breath]\n- Moc Starcia +10 (<color=#ff6000><mark=#ff000040><b><u>zyskiwana Moc Starcia maleje o 1 za każde 20 [KarmaOfIndexRien_2Phase] jednostki</u></b></mark></color>)\n[WhenUse] przy SP równym 0 lub więcej tworzy 2 Mang\n- zadaje +70% obrażeń; Moc Końcowa +6\n\n[WinDuel]\n- na koniec Ataku nakłada 4 [Laceration], 2 [Binding] i 2 [Vulnerable] w następnej turze wszystkim celom trafionym przez tę jednostkę\n[DefeatDuel]\n- zyskuje 6 [AttackDmgDown] i 9 [Paralysis]\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n[EndSkill] jeżeli ta Umiejętność utworzyła Mang, traci 25 SP\n[EndSkill] kończy tę turę

229. [AI · desc] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n<color=#ff6000><mark=#ff000040><b><u>- 료슈의 기본 E.G.O와 합 진행 시, 합 위력 -20</u></b></mark></color>\n[WhenUse]\n- [Breath] 9 얻음, 자신의 [Breath] 횟수 9 증가\n- 합 위력 +15 (자신의 [KarmaOfIndexRien_2Phase] 20당 1씩 감소)\n[WhenUse] 정신력이 0 이상이면, 망 3개 생성\n- 피해량이 100%만큼 증가하고 최종 위력 +12\n[WinDuel]\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 5, [Binding] 3, [Vulnerable] 3 부여\n[DefeatDuel] \n- [AttackDmgDown] 8, [Paralysis] 9 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음  \n[EndSkill] 망을 생성했으면, 정신력 30만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-a1c9p3.json :: dataList[id=134812].levelList[level=1].desc
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n<color=#ff6000><mark=#ff000040><b><u>- When Clashing against Ryōshū's base E.G.O, Clash Power -20</u></b></mark></color>\n\n[WhenUse]\n- Gain 9 [Breath] and +9 [Breath] Count\n- Clash Power +15 (Clash Power gained is reduced by 1 for every 20 [KarmaOfIndexRien_2Phase] on self)\n[WhenUse] At 0+ SP, generate 3 Mangs\n- Deal +100% damage; Final Power +12\n\n[WinDuel]\n- Attack End: Inflict 5 [Laceration], 3 [Binding], and 3 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Gain 8 [AttackDmgDown] and 9 [Paralysis]\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 30 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>ta Umiejętność nie uruchamia Umiejętności obrony celu</u></b></mark></color>\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n<color=#ff6000><mark=#ff000040><b><u>- podczas Starcia z bazowym E.G.O Ryōshū Moc Starcia -20</u></b></mark></color>\n\n[WhenUse]\n- zyskuje 9 [Breath] i 9 Licznika [Breath]\n- Moc Starcia +15 (zyskiwana Moc Starcia maleje o 1 za każde 20 [KarmaOfIndexRien_2Phase] jednostki)\n[WhenUse] przy SP równym 0 lub więcej tworzy 3 Mang\n- zadaje +100% obrażeń; Moc Końcowa +12\n\n[WinDuel]\n- na koniec Ataku nakłada 5 [Laceration], 3 [Binding] i 3 [Vulnerable] w następnej turze wszystkim celom trafionym przez tę jednostkę\n[DefeatDuel]\n- zyskuje 8 [AttackDmgDown] i 9 [Paralysis]\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n[EndSkill] jeżeli ta Umiejętność utworzyła Mang, traci 30 SP\n[EndSkill] kończy tę turę

230. [AI · desc] [WhenUse] 대상의 [Burst] 4당, 최종 위력 +1 (최대 4)\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해, 효과로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=115905].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 4 [Burst] on target (max 4)\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Końcowa Moc +1 za każde 4 [Burst] celu (maks. 4)\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

231. [AI · desc] [WhenUse] 메인 타겟 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 4)\n[DefeatDuel] 기본 위력 8 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124705].levelList[level=1].desc
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on the main target (max 4)\n[DefeatDuel] Base Power -8\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Bazowa +2 za każde 4 (suma [Burst] i [Vibration] głównego celu) (maks. 4)\n[DefeatDuel] Moc Bazowa -8\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

232. [AI · desc] [WhenUse] 메인 타겟 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 6)\n[DefeatDuel] 기본 위력 5 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124706].levelList[level=1].desc
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on the main target (max 6)\n[DefeatDuel] Base Power -5\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Bazowa +2 za każde 4 (suma [Burst] i [Vibration] głównego celu) (maks. 6)\n[DefeatDuel] Moc Bazowa -5\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

233. [AI · desc] [Vibration] 위력이 가장 적은 적을 타겟팅 함\n[WhenUse] 대상에게 [Vibration]이 없으면, 기본 위력 -5\n[BeforeAttack] 대상에게 [Vibration]이 없으면, 피해량 90% 감소\n[DefeatDuel] 기본 위력 4 감소\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].desc
   EN: Prioritizes the target with the least [Vibration] Potency\n[WhenUse] If target does not have [Vibration], Base Power -5\n[BeforeAttack] If target does not have [Vibration], deal -90% damage\n[DefeatDuel] Base Power -4\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cel z najniższą Siłą [Vibration]\n[WhenUse] jeżeli cel nie ma [Vibration], Moc Bazowa -5\n[BeforeAttack] jeżeli cel nie ma [Vibration], zadaje o 90% mniej obrażeń\n[DefeatDuel] Moc Bazowa -4\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

234. [AI · desc] 자신의 잃은 HP 1% 당 피해량 +1% (최대 80%)\n[BeforeAttack] 자신의 체력이 50% 이하라면 가중치 추가로 2 증가\n[BeforeAttack] 자신에게 [LegStrengthHorse]가 없다면, 이 스킬의 피해량 + 120%, 다음 턴에 [Vulnerable] 2를 얻음\n[DefeatDuel] 기본 위력 12 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124708].levelList[level=1].desc
   EN: Deal +1% damage for every 1% missing HP on self (max 80%)\n[BeforeAttack] At 50% or less HP, gain +2 more Atk Weight\n[BeforeAttack] If this unit does not have [LegStrengthHorse], this Skill deals +120% damage; then, gain 2 [Vulnerable] next turn\n[DefeatDuel] Base Power -12\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: zadaje +1% obrażeń za każde 1% brakującego HP jednostki (maks. 80%)\n[BeforeAttack] przy HP równym 50% lub mniej dodatkowo Waga Ataku +2\n[BeforeAttack] jeżeli jednostka nie ma [LegStrengthHorse], ta Umiejętność zadaje +120% obrażeń, a następnie zyskuje 2 [Vulnerable] w następnej turze\n[DefeatDuel] Moc Bazowa -12\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

235. [AI · desc] [WhenUse] 대상의 [Laceration] 5 당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [DrunkBlood] 당, 기본 위력 +1 (최대 2)\n[WhenUse] [SipOfAlcoholJin]이 3 이상이면, 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127204].levelList[level=1].desc
   EN: [WhenUse] Coin Power +1 for every 5 [Laceration] on target (max 2)\n[WhenUse] Base Power +1 for every [DrunkBlood] on target (max 2)\n[WhenUse] At 3+ [SipOfAlcoholJin], convert all Coins to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Monety +1 za każde 5 [Laceration] celu (maks. 2)\n[WhenUse] Moc Bazowa +1 za każde [DrunkBlood] celu (maks. 2)\n[WhenUse] przy 3+ [SipOfAlcoholJin] wszystkie Monety zmieniają się w [SuperCoin]y\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

236. [AI · desc] [WhenUse] 대상의 [Laceration] 6 당, 코인 위력 +5 (최대 10)\n[WhenUse] 메인 대상에게 [DrunkBlood]가 있으면, 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=127205].levelList[level=1].desc
   EN: [WhenUse] Coin Power +5 for every 6 [Laceration] on target (max 10)\n[WhenUse] If target has [DrunkBlood], convert all Coins to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Monety +5 za każde 6 [Laceration] celu (maks. 10)\n[WhenUse] jeżeli główny cel ma [DrunkBlood], wszystkie Monety zmieniają się w [SuperCoin]y\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

237. [AI · desc] [StartBattle] 이 스킬이 종료되기 전까지 체력이 1 이하가 되지 않음.\n[WhenUse] [AttackUp] 10 얻음\n[WhenUse] [Enhancement] 5 얻음\n[WhenUse] [AttackDmgUp] 10 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102506].levelList[level=1].desc
   EN: [StartBattle] HP does not drop below 1 before this Skill ends.\n[WhenUse] Gain 10 [AttackUp]\n[WhenUse] Gain 5 [Enhancement]\n[WhenUse] Gain 10 [AttackDmgUp]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] HP nie spada poniżej 1 do zakończenia tej Umiejętności.\n[WhenUse] zyskuje 10 [AttackUp]\n[WhenUse] zyskuje 5 [Enhancement]\n[WhenUse] zyskuje 10 [AttackDmgUp]\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

238. [AI · desc] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].desc
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

239. [AI · desc] [OnSucceedAttack] ([Binding] 수치 x 20)% 확률로 [TiedRope] 부여\n- 대상이 흐트러짐 상태라면, 확정 부여
   źródło: Skills_Abnormality-exme.json :: dataList[id=144903].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] ([Binding] x 20)% chance to inflict [TiedRope]\n- If target is Staggered, this effect is inflicted without fail
   PL: [OnSucceedAttack] nakłada [TiedRope] z szansą ([Binding] x 20)%\n- jeżeli cel jest w Przełamaniu, nakłada bezwarunkowo

240. [AI · desc] [WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [Breath]이 6 이상이면, 모든 코인이 [SuperCoin]이 됨\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145002].levelList[level=1].desc ; dataList[id=145006].levelList[level=1].desc ; dataList[id=145102].levelList[level=1].desc ; dataList[id=145106].levelList[level=1].desc
   EN: [WhenUse] Gain +3 [Breath] Count\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] At 6+ [Breath], convert all Coins into [SuperCoin]s\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] nakłada +3 Licznika [Breath]\n[WhenUse] Końcowa Moc +1 za każde 4 [Laceration] celu (maks. 2)\n[WhenUse] przy 6+ [Breath] wszystkie Monety zmieniają się w [SuperCoin]y\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- nie trafia krytycznie\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

241. [AI · desc] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 7 이상이면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +20%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145003].levelList[level=1].desc
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 7+ [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +20% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] przy 8+ [Breath] zadaje +40% obrażeń przy trafieniu krytycznym\n[WhenUse] Końcowa Moc +1 za każde 4 [Laceration] celu (maks. 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>przy 7+ [ChoiSwordsmanship] wszystkie Monety zmieniają się w [SuperCoin]y i zadaje +20% obrażeń przy trafieniu krytycznym</u></b></mark></color>\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- nie trafia krytycznie\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

242. [AI · desc] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 3 이하면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +20%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145007].levelList[level=1].desc ; dataList[id=145107].levelList[level=1].desc
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 3 or fewer [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +20% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] przy 8+ [Breath] zadaje +40% obrażeń przy trafieniu krytycznym\n[WhenUse] Końcowa Moc +1 za każde 4 [Laceration] celu (maks. 2)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>przy 3 lub mniej [ChoiSwordsmanship] wszystkie Monety zmieniają się w [SuperCoin]y i zadaje +20% obrażeń przy trafieniu krytycznym</u></b></mark></color>\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- nie trafia krytycznie\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

243. [AI · desc] [UnBrokenCoinOnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality-exme.json :: dataList[id=145011].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=145111].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [UnBrokenCoinOnSucceedAttack] Raise Stagger Threshold by 10
   PL: [UnBrokenCoinOnSucceedAttack] podnosi Próg Przełamania o 10

244. [AI · desc] [WhenUse] 자신의 [Breath]이 8 이상이면, 크리티컬 피해량 +40%\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 2)\n[WhenUse] 자신의 [ChoiSwordsmanship]이 6을 초과하면, 초과하는 값만큼 <noparse>최종 위력 증가</noparse> (최대 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>자신의 [ChoiSwordsmanship]이 7 이상이면, 모든 코인이 [SuperCoin]으로 변경되고 크리티컬 피해량 +20%</color></mark></b></u>\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145103].levelList[level=1].desc
   EN: [WhenUse] At 8+ [Breath], deal +40% damage on Critical Hit\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 2)\n[WhenUse] At more than 6 [ChoiSwordsmanship], gain Final Power for every excess [ChoiSwordsmanship] Stack (max 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>At 7+ [ChoiSwordsmanship], convert all Coins into [SuperCoin]s and deal +20% damage on Critical Hit</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] przy 8+ [Breath] zadaje +40% obrażeń przy trafieniu krytycznym\n[WhenUse] Końcowa Moc +1 za każde 4 [Laceration] celu (maks. 2)\n[WhenUse] przy więcej niż 6 [ChoiSwordsmanship] zyskuje Końcową Moc za każdy nadmiarowy Licznik [ChoiSwordsmanship] (maks. 3)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>przy 7+ [ChoiSwordsmanship] wszystkie Monety zmieniają się w [SuperCoin]y i zadaje +20% obrażeń przy trafieniu krytycznym</u></b></mark></color>\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- nie trafia krytycznie\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

245. [AI · desc] [Laceration]이 가장 많은 적을 대상으로 함\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 3)\n[WhenUse] 자신의 [ChoiSwordsmanship]이 6을 초과하면, 초과하는 값당 최종 위력 +2 (최대 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>이 스킬은 [Breath] 횟수를 소모하지 않고 반드시 스킬 코인이 앞면으로 결정되고 크리티컬로 적중함</color></mark></b></u>\n[BeforeAttack] 자신의 [ChoiSwordsmanship] 2당 크리티컬 피해량 +20% (최대 80%)\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145104].levelList[level=1].desc
   EN: Targets the enemy that has the most [Laceration]\n[WhenUse] Cannot be Staggered from taking damage until this Skill ends\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)\n[WhenUse] At more than 6 [ChoiSwordsmanship], gain Final Power +2 for every excess [ChoiSwordsmanship] Stack (max 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>This Skill always flips Head, hits Critically, and does not consume [Breath] Count</color></mark></b></u>\n[BeforeAttack] Deal +20% damage on Critical Hit for every 2 [ChoiSwordsmanship] on self (max 80%)\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: cel: wróg z największą liczbą [Laceration]\n[WhenUse] nie przechodzi w Przełamanie od otrzymanych obrażeń do zakończenia tej Umiejętności\n[WhenUse] Końcowa Moc +1 za każde 4 [Laceration] celu (maks. 3)\n[WhenUse] przy więcej niż 6 [ChoiSwordsmanship] zyskuje Końcową Moc +2 za każdy nadmiarowy Licznik [ChoiSwordsmanship] (maks. 6)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>ta Umiejętność zawsze wyrzuca Awers, trafia krytycznie i nie zużywa Licznika [Breath]</u></b></mark></color>\n[BeforeAttack] zadaje +20% obrażeń przy trafieniu krytycznym za każde 2 [ChoiSwordsmanship] tej jednostki (maks. 80%)\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- nie trafia krytycznie\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

246. [AI · desc] [Laceration]이 가장 많은 적을 대상으로 함\n<color=#ff6000><mark color=#ff000040><b><u>속도와 상관없이 이 스킬과 합을 할 수 있음</color></mark></b></u>\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] 대상의 [Laceration] 4당 최종 위력 +1 (최대 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>이 스킬은 [Breath]을 소모하지 않고 반드시 스킬 코인이 앞면으로 결정되고 크리티컬로 적중함</color></mark></b></u>\n[BeforeAttack] 자신의 [Breath] 2당 크리티컬 피해량 +20% (최대 80%)\n[DefeatDuel]\n- 피해량 -80%\n- 크리티컬이 발동하지 않음\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-exme.json :: dataList[id=145108].levelList[level=1].desc
   EN: Targets the enemy that has the most [Laceration]\n<color=#ff6000><mark color=#ff000040><b><u>Can Clash with this Skill regardless of Speed</color></mark></b></u>\n[WhenUse] Cannot be Staggered from taking damage until this Skill ends\n[WhenUse] Final Power +1 for every 4 [Laceration] on target (max 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>This Skill always flips Head, hits Critically, and does not consume [Breath] Count</color></mark></b></u>\n[BeforeAttack] Deal +20% damage on Critical Hit for every 2 [Breath] on self (max 80%)\n[DefeatDuel]\n- Deal -80% damage\n- Does not hit Critically\n- Damage dealt by this Skill cannot Stagger the target
   PL: cel: wróg z największą liczbą [Laceration]\n<color=#ff6000><mark color=#ff000040><b><u>może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości</u></b></mark></color>\n[WhenUse] nie przechodzi w Przełamanie od otrzymanych obrażeń do zakończenia tej Umiejętności\n[WhenUse] Końcowa Moc +1 za każde 4 [Laceration] celu (maks. 3)\n[WinDuel] <color=#ff6000><mark color=#ff000040><b><u>ta Umiejętność zawsze wyrzuca Awers, trafia krytycznie i nie zużywa Licznika [Breath]</u></b></mark></color>\n[BeforeAttack] zadaje +20% obrażeń przy trafieniu krytycznym za każde 2 [Breath] tej jednostki (maks. 80%)\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- nie trafia krytycznie\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

247. [AI · desc] [CantDuel]\n[WhenUse] [Paralysis] 4 얻음\n[WhenUse] <noparse>경혈식 글레이브</noparse>의 회복 효과가 2배로 적용됨\n[WhenUse] 정신력이 0이 됨\n[EndSkill] [KeptBlood] 10 얻음\n이번 턴 동안 흐트러짐 상태가 되지 않고 이 스킬 사용 후 턴 종료함
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123807].levelList[level=1].desc
   EN: [CantDuel]\n[WhenUse] Gain 4 [Paralysis]\n[WhenUse] Double Hardblood[TabExplain] Glaive's heal effect\n[WhenUse] Reset SP to 0\n[EndSkill] Gain [KeptBlood] 10\nDoes not get Staggered this turn; ends turn after using this Skill.
   PL: [CantDuel]\n[WhenUse] zyskuje 4 [Paralysis]\n[WhenUse] podwaja efekt przywracania przez Hardblood[TabExplain] Glaive\n[WhenUse] SP wraca do 0\n[EndSkill] zyskuje 10 [KeptBlood]\nnie przechodzi w Przełamanie w tej turze; kończy turę po użyciu tej Umiejętności

248. [AI · desc] [WhenUse] 메인 타겟의 [Laceration] 5당, 합 위력 +1 (최대 3)\n[WhenUse] 메인 타겟의 [Laceration] 횟수 4 이상이면, 코인 위력 +1\n[WhenUse] 메인 타겟의 [Laceration] 횟수당, 피해량 +5% (최대 20%)\n[WinDuel] <noparse>경혈식 글레이브</noparse>의 회복 효과가 2배로 적용됨\n[DefeatDuel] <noparse>경혈식 글레이브</noparse>의 회복 효과가 발동하지 않음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [KeptBlood] 10 얻음
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=123808].levelList[level=1].desc
   EN: [WhenUse] Clash Power +1 for every 5 [Laceration] on the main target (max 3)\n[WhenUse] At 4+ [Laceration] Count on the main target, Coin Power +1\n[WhenUse] Deal +5% damage for every [Laceration] Count on the main target (max 20%)\n[WinDuel] Double Hardblood[TabExplain] Glaive's heal effect\n[DefeatDuel] Hardblood[TabExplain] Glaive's heal effect does not activate\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Gain [KeptBlood] 10
   PL: [WhenUse] Moc Starcia +1 za każde 5 [Laceration] głównego celu (maks. 3)\n[WhenUse] przy 4+ Licznikach [Laceration] głównego celu, Moc Monety +1\n[WhenUse] zadaje +5% obrażeń za każdy Licznik [Laceration] głównego celu (maks. 20%)\n[WinDuel] podwaja efekt przywracania przez Hardblood[TabExplain] Glaive\n[DefeatDuel] efekt przywracania Hardblood[TabExplain] Glaive nie uruchamia się\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] zyskuje 10 [KeptBlood]

249. [AI · desc] [WhenUse] 자신의 체력을 최대 체력의 10% 만큼 소모하여 [Charge] 횟수 15 증가\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-mowe-re.json :: dataList[id=130503].levelList[level=1].desc ; dataList[id=130506].levelList[level=1].desc
   EN: [WhenUse] Consume 10% HP on self to gain +15 [Charge] Count\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] zużywa HP równe 10% Maks. HP, by zyskać +15 Liczników [Charge]\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

250. [AI · desc] [CantDuel]\n[WhenUse] 경혈[TabExplain]식 글레이브의 회복 효과가 2배로 적용됨\n[WhenUse] 정신력이 0이 됨\n[EndSkill] [KeptBlood] 10 얻음\n이번 턴동안 흐트러짐 상태가 되지 않고 이 스킬 사용 후 턴 종료함.
   źródło: Skills_Abnormality-mowe.json :: dataList[id=835007].levelList[level=1].desc
   EN: [CantDuel]\n[WhenUse] Double the amount healed by Hardblood[TabExplain] Glaive\n[WhenUse] Reset SP to 0\n[EndSkill] Gain 10 [KeptBlood]\nDoes not get Staggered this turn; ends turn after using this Skill.
   PL: [CantDuel]\n[WhenUse] podwaja efekt przywracania przez Hardblood[TabExplain] Glaive\n[WhenUse] SP wraca do 0\n[EndSkill] zyskuje 10 [KeptBlood]\nnie przechodzi w Przełamanie w tej turze; kończy turę po użyciu tej Umiejętności.

251. [AI · desc] [WhenUse] [ColdAirDOQ]를 보유한 적 2명 당, 기본 위력 +1 (최대 2)\n[WhenUse] 메인 타겟에게 [ColdAirDOQ]가 존재할 시 가중치 + 1\n[WhenUse] 메인 타겟의 [ColdAirDOQ] 1당 최종 위력 +1 (최대 2)\n[DefeatDuel] 피해량이 50% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128802].levelList[level=1].desc
   EN: [WhenUse] Base Power +1 for every 2 enemies with [ColdAirDOQ] (max 2)\n[WhenUse] If the main target has [ColdAirDOQ], gain +1 Atk Weight\n[WhenUse] Final Power +1 for every [ColdAirDOQ] on the main target (max 2)\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Bazowa +1 za każdych 2 wrogów z [ColdAirDOQ] (maks. 2)\n[WhenUse] jeżeli główny cel ma [ColdAirDOQ], Waga Ataku +1\n[WhenUse] Moc Końcowa +1 za każdy [ColdAirDOQ] głównego celu (maks. 2)\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

252. [AI · desc] [FreezingDOQ]을 보유한 대상을 우선으로 지정\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] [FreezingDOQ]을 보유한 대상을 공격할 시 공격 가중치 + 2\n[WhenUse] [ColdAirDOQ]를 보유한 적 2명당, 코인 위력 +1 (최대 2)\n[DefeatDuel] 피해량이 50% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128803].levelList[level=1].desc
   EN: Prioritizes targets with [FreezingDOQ]\nCan Clash with this Skill regardless of Speed\n[WhenUse] When attacking targets with [FreezingDOQ], gain +2 Atk Weight\n[WhenUse] Coin Power +1 for every 2 enemies with [ColdAirDOQ] (max 2)\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cele z [FreezingDOQ]\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse] atakując cele z [FreezingDOQ], zyskuje Wagę Ataku +2\n[WhenUse] Moc Monety +1 za każdych 2 wrogów z [ColdAirDOQ] (maks. 2)\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

253. [AI · desc] [OnSucceedAttack] (1 + 대상의 [ColdAirDOQ] 수치) x 10 만큼 추가 우울 피해
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128804].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 10(1 + [ColdAirDOQ] on target) bonus Gloom damage
   PL: [OnSucceedAttack] zadaje dodatkowe obrażenia Przygnębienia równe 10(1 + Licznik [ColdAirDOQ] celu)

254. [AI · desc] [UnBrokenCoinOnSucceedAttack] (1 + 대상의 [ColdAirDOQ] 수치) x 10 만큼 추가 우울 피해
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10(1 + [ColdAirDOQ] on target) bonus Gloom damage
   PL: [UnBrokenCoinOnSucceedAttack] zadaje dodatkowe obrażenia Przygnębienia równe 10(1 + Licznik [ColdAirDOQ] celu)

255. [AI · desc] [FreezingDOQ]을 보유한 대상을 우선으로 지정\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] [ColdAirDOQ]를 보유한 걸린 적 1명 당, 피해량 +5% (최대 30%)\n[WhenUse] [ColdAirDOQ]를 보유한 적 2명 당, 코인 위력 +1 (최대 3)\n[DefeatDuel] 피해량이 80% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128805].levelList[level=1].desc
   EN: Prioritizes targets with [FreezingDOQ]\nCan Clash with this Skill regardless of Speed\n[WhenUse] Deal +5% damage for every enemy with [ColdAirDOQ] (max 30%)\n[WhenUse] Coin Power +1 for every 2 enemies with [ColdAirDOQ] (max 3)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cele z [FreezingDOQ]\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse] zadaje +5% obrażeń za każdego wroga z [ColdAirDOQ] (maks. 30%)\n[WhenUse] Moc Monety +1 za każdych 2 wrogów z [ColdAirDOQ] (maks. 3)\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

256. [AI · desc] [OnSucceedAttack] 대상의 [NervousImpairment]만큼 우울 피해
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=128904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Gloom damage equal to [NervousImpairment] on target
   PL: [OnSucceedAttack] zadaje obrażenia Przygnębienia równe [NervousImpairment] celu

257. [AI · desc] [CantIdentify]\n메인 타겟 대상의 [NervousImpairment] 3당 기본 위력 +1 (최대 9)\n대상이 아군이면 피해량이 0으로 고정\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[DefeatDuel]\n- [ResultReduction] 3, [Paralysis] 3 얻음\n- 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n- 이 스킬로 부여하는 [NervousImpairment] 부여량이 절반으로 감소하고 [Sinking], [Sinking] 횟수를 부여하지 않음\n- 이 스킬로 얻는 [AbyssalVitality]이 절반으로 감소\n[EndSkill] [AbyssalVitality] 100 얻음\n[EndBattle] 다음 턴 시작 시 아군 전장에 [NetherseaBrandUnit] 생성
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129705].levelList[level=1].desc ; dataList[id=130305].levelList[level=1].desc
   EN: [CantIdentify]\nBase Power +1 for every 3 [NervousImpairment] on the main target (max 9)\nWhen targeting allies, deal 0 damage\nCan Clash with this Skill regardless of Speed\n\n[DefeatDuel]\n- Gain 3 [ResultReduction] and 3 [Paralysis]\n- Deal -80% damage, and damage dealt by this Skill cannot Stagger the target\n- Halve the amount of [NervousImpairment] inflicted by this Skill, and does not inflict [Sinking] or [Sinking] Count\n- Halve the amount of [AbyssalVitality] gained from this Skill\n[EndSkill] Gain 100 [AbyssalVitality]\n[EndBattle] At the start of the next turn, generate [NetherseaBrandUnit] in the ally territory
   PL: [CantIdentify]\nMoc Bazowa +1 za każde 3 [NervousImpairment] głównego celu (maks. 9)\njeżeli Umiejętność celuje w sojusznika, zadaje 0 obrażeń\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n\n[DefeatDuel]\n- zyskuje 3 [ResultReduction] i 3 [Paralysis]\n- zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n- nakłada o połowę mniejszą wartość [NervousImpairment] tą Umiejętnością i nie nakłada [Sinking] ani Licznika [Sinking]\n- zyskiwane [AbyssalVitality] z tej Umiejętności jest zmniejszone o połowę\n[EndSkill] zyskuje 100 [AbyssalVitality]\n[EndBattle] na początku następnej tury, tworzy [NetherseaBrandUnit] na terenie sojuszników

258. [AI · desc] [NervousImpairment]이 제일 높은 대상을 우선으로 지정\n메인 타겟 대상의 [NervousImpairment] 3당 기본 위력 +1 (최대 9)\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[DefeatDuel] \n- [ResultReduction] 3, [Paralysis] 3 얻음\n- 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n- 이 스킬로 부여하는 [NervousImpairment] 부여량이 절반으로 감소하고 [Sinking], [Sinking] 횟수를 부여하지 않음\n- 이 스킬로 얻는 [AbyssalVitality], 보호막이 절반으로 감소\n[EndSkill]\n- [AbyssalVitality] 100 얻음\n- 최대 체력의 20%만큼 보호막 얻음\n- 이번 턴 종료\n[EndBattle] 다음 턴 시작 시 전장 전체에 [NetherseaBrandUnit] 생성
   źródło: Skills_Abnormality-pilgrimage.json :: dataList[id=129709].levelList[level=1].desc
   EN: Prioritizes targets with the most [NervousImpairment]\nBase Power +1 for every 3 [NervousImpairment] on the main target (max 9)\nCan Clash with this Skill regardless of Speed\n\n[DefeatDuel]\n- Gain 3 [ResultReduction] and 3 [Paralysis]\n- Deal -80% damage, and damage dealt by this Skill cannot Stagger the target\n- Halve the amount of [NervousImpairment] inflicted by this Skill, and does not inflict [Sinking] or [Sinking] Count\n- Halve the amount of [AbyssalVitality] and Shield gained from this Skill\n[EndSkill]\n- Gain 100 [AbyssalVitality]\n- Gain Shield equal to 20% of this unit's max HP\n- Ends this turn\n[EndBattle] At the start of the next turn, generate [NetherseaBrandUnit] in the ally territory
   PL: priorytet: cele z największą liczbą [NervousImpairment]\nMoc Bazowa +1 za każde 3 [NervousImpairment] głównego celu (maks. 9)\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n\n[DefeatDuel]\n- zyskuje 3 [ResultReduction] i 3 [Paralysis]\n- zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n- nakłada o połowę mniejszą wartość [NervousImpairment] tą Umiejętnością i nie nakłada [Sinking] ani Licznika [Sinking]\n- zyskiwane [AbyssalVitality] i Tarcza z tej Umiejętności są zmniejszone o połowę\n[EndSkill]\n- zyskuje 100 [AbyssalVitality]\n- zyskuje Tarczę równą 20% Maks. HP jednostki\n- kończy tę turę\n[EndBattle] na początku następnej tury, tworzy [NetherseaBrandUnit] na terenie sojuszników

259. [AI · desc] [TimeAcceleration] 상태면, 코인 위력 +1\n[WhenUse] 자신의 체력이 75% 미만이면, [LimitedTime]을 40 소모하여, 합 위력 +2\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122803].levelList[level=1].desc
   EN: When in [TimeAcceleration] state, Coin Power +1\n[WhenUse] At 75%- HP, consume 40 [LimitedTime] and gain Clash Power +2\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: w stanie [TimeAcceleration], Moc Monet +1\n[WhenUse] przy 75% HP lub mniej, zużywa 40 [LimitedTime] i zyskuje Moc Starcia +2\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

260. [AI · desc] [TimeAcceleration] 상태면, 코인 위력 +1\n[WhenUse] 자신의 체력이 75% 미만이면, [OwnTime]을 40 소모하여, 합 위력 +2\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122903].levelList[level=1].desc
   EN: When in [TimeAcceleration] state, Coin Power +1\n[WhenUse] At 75%- HP, consume 40 [OwnTime] and gain Clash Power +2\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: w stanie [TimeAcceleration], Moc Monet +1\n[WhenUse] przy 75% HP lub mniej, zużywa 40 [OwnTime] i zyskuje Moc Starcia +2\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

261. [AI · desc] [CantDuel]\n자신의 속도를 24로 고정함.\n이번 턴동안 흐트러짐 상태가 되지 않음.\n[WhenUse] 모두의 마지막 남은 [OwnTime] 400 획득 후 소모.
   źródło: Skills_Abnormality-tkt-re.json :: dataList[id=122907].levelList[level=1].desc
   EN: [CantDuel]\nThis unit's Speed is fixed at 24.\nCannot be Staggered this turn.\n[WhenUse] Takes a total of 400 [OwnTime] from everyone, then consumes it.
   PL: [CantDuel]\nSzybkość tej jednostki jest stała (24).\nw tej turze nie może przejść w Przełamanie.\n[WhenUse] zabiera łącznie 400 [OwnTime] od wszystkich, po czym je zużywa.

262. [AI · desc] [CantDuel]\n자신의 속도를 24로 고정함.\n이번 턴동안 흐트러짐 상태가 되지 않음.\n[WhenUse] 모두의 마지막 남은 [OwnTime] 400 획득 후 소모.
   źródło: Skills_Abnormality-tkt.json :: dataList[id=827807].levelList[level=1].desc
   EN: [CantDuel]\nThis unit's Speed is fixed at 24.\nCannot be Staggered this turn.\n[WhenUse] Takes a total of 400 [OwnTime] from everyone, then consumes it.
   PL: [CantDuel]\nSzybkość tej jednostki jest stała (24).\nw tej turze nie może przejść w Przełamanie.\n[WhenUse] zabiera łącznie 400 [OwnTime] od wszystkich, po czym je zużywa.

263. [AI · desc] 대상의 [Laceration]과 [Sinking]의 합 6당, 최종 위력 +1 (최대 3)\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142203].levelList[level=1].desc ; dataList[id=142302].levelList[level=1].desc
   EN: Final Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 3)\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Moc Końcowa +1 za każde 6 (suma [Laceration] + [Sinking]) na celu (maks. 3)\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

264. [AI · desc] [CantChangeTarget]\n[WhenUse]\n- 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 합 위력 +2 (최대 12)\n- 대상에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 합 위력 +6, 피해량 +100%\n· 대상이 [IntenseColors]를 보유한 상태에서 <color=#ff6000><mark=#ff000040><b><u>수비 스킬을 장착했으면,</u></b></mark></color> 대신 합 위력 +6, 피해량 -90%\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142204].levelList[level=1].desc
   EN: [CantChangeTarget]\n[WhenUse]\n- Clash Power +2 <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on target (max 12)\n- <color=#ff6000><mark=#ff000040><b><u>If target has [IntenseColors], </u></b></mark></color>Clash Power +6 and deal +100% damage\n· <color=#ff6000><mark=#ff000040><b><u>If target has equipped Defense Skills</u></b></mark></color> while having [IntenseColors], Clash Power +6 and deal -90% damage instead\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: [CantChangeTarget]\n[WhenUse]\n- Moc Starcia +2 <color=#ff6000><mark=#ff000040><b><u>za każdy rodzaj negatywnego efektu</u></b></mark></color> na celu (maks. 12)\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli cel ma [IntenseColors], </u></b></mark></color>Moc Starcia +6 i zadaje +100% obrażeń\n· <color=#ff6000><mark=#ff000040><b><u>jeżeli cel wyposażył Umiejętności obronne</u></b></mark></color> mając [IntenseColors], zamiast tego Moc Starcia +6 i zadaje -90% obrażeń\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

265. [AI · desc] 대상의 [Laceration]과 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142301].levelList[level=1].desc
   EN: Final Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 2)\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Moc Końcowa +1 za każde 6 (suma [Laceration] + [Sinking]) na celu (maks. 2)\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

266. [AI · desc] 대상의 [Laceration]과 [Sinking]의 합 6당, 최종 위력 +1 (최대 4)\n[WhenUse] 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 수가 3개 이상이면,</u></b></mark></color> 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 피해량 -75%\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142303].levelList[level=1].desc
   EN: Final Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 4)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>If target has 3+ types of negative effect,</u></b></mark></color> convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel]\n- Deal -75% damage\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: Moc Końcowa +1 za każde 6 (suma [Laceration] + [Sinking]) na celu (maks. 4)\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>jeżeli cel ma 3+ rodzaje negatywnych efektów,</u></b></mark></color> wszystkie monety tej Umiejętności zmieniają się w [SuperCoin]y\n[DefeatDuel]\n- zadaje o 75% mniej obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

267. [AI · desc] 속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 최종 위력 +1, 피해량 +10% (각각 최대 6, 60%)\n[WinDuel]\n- 각 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 피해량 +10% (최대 60%, 대상 별로 판정)\n[DefeatDuel]\n- 피해량 -75%\n- 이 스킬의 효과로 부여하는 [BearClawWound], [EagleClawWound] 수치가 1/3으로 감소 (소수점 올림)\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=142304].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse] Final Power +1 and deal +10% damage <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on the main target (max 6 and 60% respectively)\n[WinDuel]\n- Deal +10% damage <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on each target (max 60% against each target)\n[DefeatDuel]\n- Deal -75% damage\n- Inflict 2/3 less Stacks of [BearClawWound] and [EagleClawWound] with this Skill's effect (rounded up)\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse] Moc Końcowa +1 i zadaje +10% obrażeń <color=#ff6000><mark=#ff000040><b><u>za każdy rodzaj negatywnego efektu</u></b></mark></color> na głównym celu (maks. odpowiednio 6 i 60%)\n[WinDuel]\n- zadaje +10% obrażeń <color=#ff6000><mark=#ff000040><b><u>za każdy rodzaj negatywnego efektu</u></b></mark></color> na każdym celu (maks. 60% na cel)\n[DefeatDuel]\n- zadaje o 75% mniej obrażeń\n- efekty tej Umiejętności nakładają o 1/3 mniej Stosów [BearClawWound] i [EagleClawWound] (zaokrąglone w górę)\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

268. [AI · desc] [WideAreaRampage]\n[IntenseColors]를 보유한 대상을 우선으로 지정\n대상의 수비 스킬을 발동시키지 않음 (합 가능 수비 제외)\n속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 최종 위력 +1 (최대 6)\n- 메인 타겟에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 합 위력 +6\n- 대상에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 피해량 +100%\n(대상 별로 판정)\n· 타겟 중 [IntenseColors]를 보유한 상태에서 <color=#ff6000><mark=#ff000040><b><u>수비 스킬을 장착한 대상</u></b></mark></color>에게는, 대신 피해량 -90%\n[WinDuel]\n- 각 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 피해량 +10% (최대 60%, 대상 별로 판정)\n[DefeatDuel]\n- [AttackDmgDown] 5, [Paralysis] 5 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-twth.json :: dataList[id=142305].levelList[level=1].desc
   EN: [WideAreaRampage]\nPrioritizes targets that have [IntenseColors]\nThis Skill does not trigger Defense Skills (excluding Clashable Guard)\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Final Power +1 <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on the main target (max 6)\n- <color=#ff6000><mark=#ff000040><b><u>If the main target has [IntenseColors],</u></b></mark></color> Clash Power +6\n- <color=#ff6000><mark=#ff000040><b><u>If target has [IntenseColors],</u></b></mark></color> deal +100% damage (against each target separately)\n· <color=#ff6000><mark=#ff000040><b><u>If target has equipped Defense Skills</u></b></mark></color> while having [IntenseColors], deal -90% damage instead\n[WinDuel]\n- Deal +10% damage <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect on target</u></b></mark></color> (max 60%, against each target separately)\n[DefeatDuel]\n- Gain 5 [AttackDmgDown] and 5 [Paralysis]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target\n[EndSkill] End this turn
   PL: [WideAreaRampage]\npriorytet: cele z [IntenseColors]\nta Umiejętność nie aktywuje Umiejętności obronnych (poza obroną z możliwością Starcia)\nmoże przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- Moc Końcowa +1 <color=#ff6000><mark=#ff000040><b><u>za każdy rodzaj negatywnego efektu</u></b></mark></color> na głównym celu (maks. 6)\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli główny cel ma [IntenseColors],</u></b></mark></color> Moc Starcia +6\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli cel ma [IntenseColors],</u></b></mark></color> zadaje +100% obrażeń (osobno dla każdego celu)\n· <color=#ff6000><mark=#ff000040><b><u>jeżeli cel wyposażył Umiejętności obronne</u></b></mark></color> mając [IntenseColors], zamiast tego zadaje -90% obrażeń\n[WinDuel]\n- zadaje +10% obrażeń <color=#ff6000><mark=#ff000040><b><u>za każdy rodzaj negatywnego efektu celu</u></b></mark></color> (maks. 60%, osobno dla każdego celu)\n[DefeatDuel]\n- zyskuje 5 [AttackDmgDown] i 5 [Paralysis]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu\n[EndSkill] kończy tę turę

269. [AI · desc] [CantChangeTarget]\n[WhenUse]\n- 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 합 위력 +2 (최대 12)\n- 전장의 <color=#ff6000><mark=#ff000040><b><u>아군 야수파 스튜던트 1명당</u></b></mark></color> 피해량 +12.5% (최대 50%)\n- 대상에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 합 위력 +6, 피해량 +200%\n· 대상이 [IntenseColors]를 보유한 상태에서 <color=#ff6000><mark=#ff000040><b><u>수비 스킬을 장착했으면,</u></b></mark></color> 대신 합 위력 +6, 피해량 -90%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=500604].levelList[level=1].desc
   EN: [CantChangeTarget]\n[WhenUse]\n- Clash Power +2 <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on target (max 12)\n- Deal +12.5% damage <color=#ff6000><mark=#ff000040><b><u>for every allied Fauvist Student of the Ring</u></b></mark></color> on the field (max 50%)\n- <color=#ff6000><mark=#ff000040><b><u>If target has [IntenseColors], </u></b></mark></color>Clash Power +6 and deal +200% damage\n· <color=#ff6000><mark=#ff000040><b><u>If target has equipped Defense Skills</u></b></mark></color> while having [IntenseColors], Clash Power +6 and deal -90% damage; instead. Damage from this Skill does not Stagger the target; On Hit, does not trigger [Sinking] effects on the target\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: [CantChangeTarget]\n[WhenUse]\n- Moc Starcia +2 <color=#ff6000><mark=#ff000040><b><u>za każdy rodzaj negatywnego efektu</u></b></mark></color> na celu (maks. 12)\n- zadaje +12.5% obrażeń <color=#ff6000><mark=#ff000040><b><u>za każdego sojusznika Fauvist Student of the Ring</u></b></mark></color> na polu (maks. 50%)\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli cel ma [IntenseColors], </u></b></mark></color>Moc Starcia +6 i zadaje +200% obrażeń\n· <color=#ff6000><mark=#ff000040><b><u>jeżeli cel wyposażył Umiejętności obronne</u></b></mark></color> mając [IntenseColors], zamiast tego Moc Starcia +6, zadaje -90% obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu i przy trafieniu nie aktywują efektów [Sinking] celu\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

270. [AI · desc] 속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 최종 위력 +1, 피해량 +10% (각각 최대 6, 60%)\n[WinDuel]\n- 각 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 피해량 +10% (최대 60%, 대상 별로 판정)\n[DefeatDuel]\n- 피해량 -75%\n- 이 스킬의 효과로 부여하는 [BearClawWound], [EagleClawWound] 수치가 1/3으로 감소 (소수점 올림)\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Abnormality-twth.json :: dataList[id=500704].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse] Final Power +1 and deal +10% damage <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on the main target (max 6 and 60% respectively)\n[WinDuel]\n- Deal +10% damage <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on each target (max 60% against each target)\n[DefeatDuel]\n- Deal -75% damage\n- Inflict 2/3 less Stacks of [BearClawWound] and [EagleClawWound] with this Skill's effect (rounded up)\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse] Moc Końcowa +1 i zadaje +10% obrażeń <color=#ff6000><mark=#ff000040><b><u>za każdy rodzaj negatywnego efektu</u></b></mark></color> na głównym celu (maks. odpowiednio 6 i 60%)\n[WinDuel]\n- zadaje +10% obrażeń <color=#ff6000><mark=#ff000040><b><u>za każdy rodzaj negatywnego efektu</u></b></mark></color> na każdym celu (maks. 60% na cel)\n[DefeatDuel]\n- zadaje o 75% mniej obrażeń\n- ilość nakładanych tą Umiejętnością [BearClawWound] i [EagleClawWound] zmniejsza się do 1/3 (zaokrąglone w górę)\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

271. [AI · desc] [WideAreaRampage]\n[IntenseColors]를 보유한 대상을 우선으로 지정\n대상의 수비 스킬을 발동시키지 않음 (합 가능 수비 제외)\n속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 메인 타겟의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 최종 위력 +1 (최대 6)\n- 메인 타겟에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 합 위력 +6\n- 대상에게 <color=#ff6000><mark=#ff000040><b><u>[IntenseColors]가 있으면,</u></b></mark></color> 피해량 +200%\n(대상 별로 판정)\n· 타겟 중 [IntenseColors]를 보유한 상태에서 <color=#ff6000><mark=#ff000040><b><u>수비 스킬을 장착한 대상</u></b></mark></color>에게는, 대신 피해량 -90%\n[WinDuel]\n- 각 대상의 <color=#ff6000><mark=#ff000040><b><u>부정적인 효과 1개당</u></b></mark></color> 피해량 +10% (최대 60%, 대상 별로 판정)\n[DefeatDuel]\n- [AttackDmgDown] 5, [Paralysis] 5 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-twth.json :: dataList[id=500705].levelList[level=1].desc
   EN: [WideAreaRampage]\nPrioritizes targets that have [IntenseColors]\nThis Skill does not trigger Defense Skills (excluding Clashable Guard)\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Final Power +1 <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect</u></b></mark></color> on the main target (max 6)\n- <color=#ff6000><mark=#ff000040><b><u>If the main target has [IntenseColors],</u></b></mark></color> Clash Power +6\n- <color=#ff6000><mark=#ff000040><b><u>If target has [IntenseColors],</u></b></mark></color> deal +200% damage (against each target separately)\n· <color=#ff6000><mark=#ff000040><b><u>If target has equipped Defense Skills</u></b></mark></color> while having [IntenseColors], deal -90% damage instead\n[WinDuel]\n- Deal +10% damage <color=#ff6000><mark=#ff000040><b><u>for every type of negative effect on target</u></b></mark></color> (max 60%, against each target separately)\n[DefeatDuel]\n- Gain 5 [AttackDmgDown] and 5 [Paralysis]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target\n[EndSkill] End this turn
   PL: [WideAreaRampage]\npriorytet: cele z [IntenseColors]\nta Umiejętność nie aktywuje Umiejętności obronnych (poza obroną z możliwością Starcia)\nmoże przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- Moc Końcowa +1 <color=#ff6000><mark=#ff000040><b><u>za każdy rodzaj negatywnego efektu</u></b></mark></color> na głównym celu (maks. 6)\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli główny cel ma [IntenseColors],</u></b></mark></color> Moc Starcia +6\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli cel ma [IntenseColors],</u></b></mark></color> zadaje +200% obrażeń (osobno dla każdego celu)\n· <color=#ff6000><mark=#ff000040><b><u>jeżeli cel wyposażył Umiejętności obronne</u></b></mark></color> mając [IntenseColors], zamiast tego zadaje -90% obrażeń\n[WinDuel]\n- zadaje +10% obrażeń <color=#ff6000><mark=#ff000040><b><u>za każdy rodzaj negatywnego efektu celu</u></b></mark></color> (maks. 60%, osobno dla każdego celu)\n[DefeatDuel]\n- zyskuje 5 [AttackDmgDown] i 5 [Paralysis]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu\n[EndSkill] kończy tę turę

272. [AI · desc] [BeforeAttack] 정신력 10 회복\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158001].levelList[level=1].desc ; dataList[id=158101].levelList[level=1].desc
   EN: [BeforeAttack] Heal 10 SP\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [BeforeAttack] przywraca 10 Poczytalności\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu

273. [AI · desc] [WhenUse] 자신의 [DawnOfficeStigmaSOne] 10당 최종 위력 +1, 피해량 +10%\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158004].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 and deal +10% damage for every 10 [DawnOfficeStigmaSOne] on self\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Końcowa +1 i zadaje +10% obrażeń za każde 10 [DawnOfficeStigmaSOne] na sobie\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu

274. [AI · desc] [WhenUse] 지정된 대상 수 1명당 피해량 +20% (최대 60%)\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 최대 체력의 (모든 타겟의 [Combustion] 위력의 합 x 2)% 만큼 체력 회복 (최대 30%)\n[EndSkill] 자신의 [DawnOfficeStigmaSOne]과 [Combustion] 전부 소모
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158005].levelList[level=1].desc
   EN: [WhenUse] Deal +20% damage for every target (max 60%)\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n[EndSkill] Heal (total sum of [Combustion] Potency on all targets x 2)% HP (max 30%)\n[EndSkill] Consume all [DawnOfficeStigmaSOne] and [Combustion] on self
   PL: [WhenUse] zadaje +20% obrażeń za każdego wskazanego celu (maks. 60%)\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] przywraca HP równe (suma Mocy [Combustion] wszystkich celów x 2)% Maks. HP (maks. 30%)\n[EndSkill] zużywa wszystkie [DawnOfficeStigmaSOne] i [Combustion] na sobie

275. [AI · desc] [WhenUse] [DawnOfficeStigmaYOne] 8 얻음\n[WhenUse] 자신의 [DawnOfficeStigmaYOne] 10당 최종 위력 +1\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158103].levelList[level=1].desc
   EN: [WhenUse] Gain 8 [DawnOfficeStigmaYOne]\n[WhenUse] Final Power +1 for every 10 [DawnOfficeStigmaYOne] on self\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] zyskuje 8 [DawnOfficeStigmaYOne]\n[WhenUse] Moc Końcowa +1 za każde 10 [DawnOfficeStigmaYOne] na sobie\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu

276. [AI · desc] [WideAreaRampage]\n[WhenUse] 지정된 타겟수 1명당 피해량 +20% (최대 60%)\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 모든 대상에게 [VibrationIgnition]로 [Switch_Vibration]\n[EndSkill] 최대 체력의 모든 타겟의 [Combustion] 위력의 합만큼 체력 회복 (최대 15%)\n[EndSkill] 최대 체력의 자신의 [Combustion] 위력만큼 체력 회복 (최대 15%)\n[EndSkill] 자신의 [DawnOfficeStigmaYOne]과 [Combustion] 전부 소모
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158104].levelList[level=1].desc
   EN: [WideAreaRampage]\n[WhenUse] Deal +20% damage for every target (max 60%)\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] Trigger [Switch_Vibration] on all targets into [VibrationIgnition]\n[EndSkill] Heal (total sum of [Combustion] Potency on all targets)% HP (max 15%)\n[EndSkill] Heal ([Combustion] Potency on self)% HP (max 15%)\n[EndSkill] Consume all [DawnOfficeStigmaYOne] and [Combustion] on self
   PL: [WideAreaRampage]\n[WhenUse] zadaje +20% obrażeń za każdego wskazanego celu (maks. 60%)\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu\n[BeforeAttack] uruchamia [Switch_Vibration] u wszystkich celów w [VibrationIgnition]\n[EndSkill] przywraca HP równe (suma Mocy [Combustion] wszystkich celów)% Maks. HP (maks. 15%)\n[EndSkill] przywraca HP równe (Moc [Combustion] na sobie)% Maks. HP (maks. 15%)\n[EndSkill] zużywa wszystkie [DawnOfficeStigmaYOne] i [Combustion] na sobie

277. [AI · desc] [BeforeAttack] 자신의 정신력 20 회복\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158201].levelList[level=1].desc
   EN: [BeforeAttack] Heal 20 SP\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [BeforeAttack] przywraca 20 Poczytalności\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu

278. [AI · desc] [WhenUse] 대상의 [Combustion] 4당 최종 위력 +1 (최대 2)\n[BeforeAttack] 정신력 15 회복\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158203].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 4 [Combustion] on target (max 2)\n[BeforeAttack] Heal 15 SP\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Końcowa +1 za każde 4 [Combustion] na celu (maks. 2)\n[BeforeAttack] przywraca 15 Poczytalności\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu

279. [AI · desc] [WhenUse] 대상의 [Combustion] 4당 최종 위력 +2 (최대 4)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>자신의 정신력이 20/40 이상이면</color></mark></b></u>, 피해량 +50%/+100%\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158601].levelList[level=1].desc
   EN: [WhenUse] Final Power +2 for every 4 [Combustion] on target (max 4)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>At 20+/40+ SP,</color></mark></b></u> deal +50%/+100% damage\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Końcowa +2 za każde 4 [Combustion] na celu (maks. 4)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>przy 20+/40+ Poczytalności</color></mark></b></u>, zadaje +50%/+100% obrażeń\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu

280. [AI · name] 후회
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158601].levelList[level=1].name
   EN: Rue
   PL: Żal

281. [AI · desc] [WhenUse] 대상의 [Combustion] 6당 최종 위력 +1 (최대 2)\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 정신력이 40/45 이상이면, 공격 가중치 +1/+2
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158703].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 6 [Combustion] on target (max 2)\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 40+/45+ SP, gain +1/+2 Atk Weight
   PL: [WhenUse] Moc Końcowa +1 za każde 6 [Combustion] na celu (maks. 2)\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu\n[BeforeAttack] przy 40+/45+ Poczytalności, Waga Ataku +1/+2

282. [AI · desc] <color=#ff6000><mark color=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</color></mark></b></u>\n이 스킬을 장착한 턴에 <color=#ff6000><mark color=#ff000040><b><u>공격 스킬로 피격 시, [ResultReduction] 2 얻음</color></mark></b></u> (스킬당 1회. 턴당 최대 3회)\n[WhenUse] 메인 타겟의 [Combustion] 4당 최종 위력 +2 (최대 4)\n[BeforeAttack] 자신의 정신력이 20/40 이상이면, 피해량 +50%/+100%\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality-walpu10.json :: dataList[id=158705].levelList[level=1].desc
   EN: <color=#ff6000><mark color=#ff000040><b><u>Can Clash with this Skill regardless of Speed</color></mark></b></u>\nDuring the turn this unit has this Skill equipped, <color=#ff6000><mark color=#ff000040><b><u>gain 2 [ResultReduction] when hit by Attack Skills</color></mark></b></u> (once per Skill; 3 times per turn)\n[WhenUse] Final Power +2 for every 4 [Combustion] on the main target (max 4)\n[BeforeAttack] At 20+/40+ SP, deal +50%/+100% damage\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n[EndSkill] End this turn
   PL: <color=#ff6000><mark color=#ff000040><b><u>niezależnie od Szybkości może przeprowadzić Starcie z tą Umiejętnością</color></mark></b></u>\nw turze, w której jednostka ma tę Umiejętność wyposażoną, <color=#ff6000><mark color=#ff000040><b><u>przy trafieniu Umiejętnością ataku zyskuje 2 [ResultReduction]</color></mark></b></u> (1 raz na Umiejętność; maks. 3 razy na turę)\n[WhenUse] Moc Końcowa +2 za każde 4 [Combustion] na głównym celu (maks. 4)\n[BeforeAttack] przy 20+/40+ Poczytalności, zadaje +50%/+100% obrażeń\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] kończy tę turę

283. [AI · desc] [WhenUse] 대상의 [Sinking] 4 당 기본 위력 +1 (최대 2)\n[WhenUse] 대상에게 [ColdBlackTear]이 1 이상 있다면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122303].levelList[level=1].desc
   EN: [WhenUse] Base Power +1 for every 4 [Sinking] on target (max 2)\n[WhenUse] If target has 1+ [ColdBlackTear], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Bazowa +1 za każde 4 [Sinking] na celu (maks. 2)\n[WhenUse] jeżeli cel ma 1+ [ColdBlackTear], Moc Monet +1\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

284. [AI · name] 눈물로 벼려낸 검
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122404].levelList[level=1].name ; dataList[id=122504].levelList[level=1].name ; dataList[id=122604].levelList[level=1].name ; dataList[id=122704].levelList[level=1].name
   EN: Sword Sharpened with Tears
   PL: Miecz Hartowany Łzami

285. [AI · desc] [UnBrokenCoinOnSucceedAttack] 최대 체력의 (스킬 위력)%만큼 추가 우울 피해를 줌 (최대 30)\n- 대상에게 [ColdBlackTear]이 2 이상 있을 경우 한번 더 추가 우울 피해를 줌
   źródło: Skills_Abnormality-walpu6.json :: dataList[id=122405].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=122505].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=122605].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=122705].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [UnBrokenCoinOnSucceedAttack] Deal bonus Gloom damage equal to (Skill Power)% of target's max HP (max 30)\n- If target has 2+ [ColdBlackTear], deal bonus Gloom damage again
   PL: [UnBrokenCoinOnSucceedAttack] zadaje dodatkowe obrażenia Przygnębienia równe (Moc Umiejętności)% Maks. HP celu (maks. 30)\n- jeżeli cel ma 2+ [ColdBlackTear], zadaje dodatkowe obrażenia Przygnębienia ponownie

286. [AI · desc] [DefeatDuel] 피해량이 50% 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-x1p1c1.json :: dataList[id=136505].levelList[level=1].desc
   EN: [DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

287. [AI · name] 터져나오는 우울
   źródło: Skills_Abnormality.json :: dataList[id=801602].levelList[level=1].name ; dataList[id=806702].levelList[level=1].name
   EN: Bursting Gloom
   PL: Wybuchająca Przygnębienie

288. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 10. 다음 턴에 속박 5 부여.
   źródło: Skills_Abnormality.json :: dataList[id=802804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10; Inflict 5 Bind next turn
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 10; nakłada 5 Spętania w następnej turze.

289. [AI · desc] [OnSucceedAttack] 대상에게 N사의 못이 5이상 있으면, 흐트러짐 상태로 만들고 N사의 못을 없앰
   źródło: Skills_Abnormality.json :: dataList[id=802906].levelList[level=1].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 5+ N Corp’s Nails, Stagger them and remove the Nails
   PL: [OnSucceedAttack] jeżeli cel ma 5+ N Corp's Nails, Przełamie go i je usuwa

290. [AI · desc] [OnSucceedAttack] 대상에게 못이 5이상 있으면, 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality.json :: dataList[id=802907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 5+ Nails, Stagger them
   PL: [OnSucceedAttack] jeżeli cel ma 5+ N Corp's Nails, Przełamie go

291. [AI · desc] [OnSucceedAttack] 대상을 흐트러짐 상태로 만들고, 다음 턴에 취약 10 부여
   źródło: Skills_Abnormality.json :: dataList[id=802908].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Stagger target and inflict 10 Fragile next turn
   PL: [OnSucceedAttack] Przełamie cel i nakłada 10 Wrażliwości w następnej turze

292. [AI · desc] [DefeatDuel] 흐트러짐 상태가 됨
   źródło: Skills_Abnormality.json :: dataList[id=802908].levelList[level=1].desc
   EN: [DefeatDuel] User becomes Staggered
   PL: [DefeatDuel] użytkownik wpada w Przełamanie

293. [AI · desc] [OnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상
   źródło: Skills_Abnormality.json :: dataList[id=804103].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=804103].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=804103].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 20% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 20% zadanych obrażeń

294. [AI · desc] [OnSucceedAttack] 피해량의 50%만큼 대상의 흐트러짐 손상
   źródło: Skills_Abnormality.json :: dataList[id=804104].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=804304].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania celu o 50% zadanych obrażeń

295. [AI · desc] [OnSucceedAttack] 대상이 만개 상태면, 대상을 흐트러짐 상태로 만들고 만개 상태를 해제시킴.
   źródło: Skills_Abnormality.json :: dataList[id=804409].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If target is Fully Bloomed, stagger them and remove the effect
   PL: [OnSucceedAttack] jeżeli cel ma Pełen Rozkwit, Przełamie go i usuwa ten efekt.

296. [AI · name] 날갯짓
   źródło: Skills_Abnormality.json :: dataList[id=826302].levelList[level=1].name
   EN: Wingbeat
   PL: Trzepot Skrzydeł

297. [AI · desc] [OnSucceedAttack] 대상에게 N사의 못이 5이상 있으면, 흐트러짐 상태로 만들고 N사의 못을 없앰
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808206].levelList[level=1].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 5+ N Corp’s Nails, Stagger them and remove the Nails
   PL: [OnSucceedAttack] jeżeli cel ma 5+ N Corp's Nails, Przełamie go i je usuwa

298. [AI · desc] [OnSucceedAttack] 대상을 흐트러짐 상태로 만들고, 다음 턴에 취약 10 부여
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808208].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Stagger target and inflict 10 Fragile next turn
   PL: [OnSucceedAttack] Przełamie cel i nakłada 10 Wrażliwości w następnej turze

299. [AI · desc] [DefeatDuel] 흐트러짐 상태가 됨
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=808208].levelList[level=1].desc
   EN: [DefeatDuel] User becomes Staggered
   PL: [DefeatDuel] użytkownik wpada w Przełamanie

300. [AI · desc] [OnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809603].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=809603].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=809603].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 20% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 20% zadanych obrażeń

301. [AI · desc] [OnSucceedAttack] 피해량의 50%만큼 대상의 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror.json :: dataList[id=809604].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania celu o 50% zadanych obrażeń

302. [AI · desc] 편성 순서가 가장 빠른 대상 우선 공격\n대상의 [Teaching]당, 코인 위력 -2\n[DefeatDuel] 이 공격으로 흐트러짐 상태가 되지 않음. 이번 전투동안 [DefenseDown] 24 얻음\n[DefeatDuel] 피해량이 50%만큼 감소함
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118309].levelList[level=1].desc
   EN: Prioritizes the target with the earliest Deployment order\nCoin Power -2 for every [Teaching] on target\n[DefeatDuel] Cannot Stagger with this attack. Gain 24 [DefenseDown] for this Encounter\n[DefeatDuel] Deal -50% damage
   PL: priorytet: cel z najwcześniejszą kolejnością rozmieszczenia\nMoc Monety -2 za każdy [Teaching] celu\n[DefeatDuel] nie Przełamuje tym atakiem. zyskuje 24 [DefenseDown] na tę walkę\n[DefeatDuel] zadaje o 50% mniej obrażeń

303. [AI · desc] [CantDuel]\n[CantChangeTarget]\n이 스킬은 편성 순서가 가장 빠른 대상 인격을 제외한 인원을 공격함\n다음 턴에 편성 순서가 가장 빠른 대상 인격을 제외한 다른 인격들을 흑수 - 묘를 이용해 흐트러짐 상태로 만듦, 자신의 흐트러짐 상태를 해제함\n[EndSkill] 턴이 종료함
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118310].levelList[level=1].desc
   EN: [CantDuel]\n[CantChangeTarget]\nThis Skill attacks targets that are not the earliest in the Deployment order\nUses the Heishou Pack - Mao Branch to Stagger every Identity except for the Identity with the earliest Deployment order next turn; this unit recovers from Stagger\n[EndSkill] Ends turn
   PL: [CantDuel]\n[CantChangeTarget]\nta Umiejętność atakuje jednostki inne niż Identyfikacja z najwcześniejszą kolejnością rozmieszczenia\nw następnej turze przełamuje za pomocą Watahy Heishou - Gałęzi Mao wszystkie Identyfikacje poza Identyfikacją z najwcześniejszą kolejnością rozmieszczenia, a sama dochodzi do siebie z Przełamania\n[EndSkill] kończy turę

304. [AI · desc] [CantChangeTarget]\n편성 순서가 가장 빠른 대상 우선 공격\n대상이 편성 순서가 빠른 대상이면 피해량이 0으로 고정됨\n[EndSkill] 대상이 편성 순서가 빠른 대상이면, 흐트러짐 상태로 만들고 다음 턴에 [ExpensiveJade]으로 만듦. 이후 턴 종료
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118701].levelList[level=1].desc
   EN: [CantChangeTarget]\nPrioritizes the target with the earliest Deployment order\nWhen this Skill targets the target with the earliest Deployment order, deal 0 damage\n[EndSkill] When this Skill targets the unit with the earliest Deployment order, Stagger them, then turn them into [ExpensiveJade] next turn; then, end the turn
   PL: [CantChangeTarget]\npriorytet: cel z najwcześniejszą kolejnością rozmieszczenia\njeżeli Umiejętność celuje w cel z najwcześniejszą kolejnością rozmieszczenia, zadaje 0 obrażeń\n[EndSkill] jeżeli Umiejętność celuje w jednostkę z najwcześniejszą kolejnością rozmieszczenia, Przełamuje ją, a w następnej turze zamienia ją w [ExpensiveJade]; następnie kończy turę

305. [AI · desc] [OnSucceedAttack] 정신력 피해 10, 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=118707].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Deal 10 SP damage and raise target's Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] zadaje 10 obrażeń SP i podnosi Próg Przełamania celu o 50% zadanych obrażeń

306. [AI · desc] 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음.\n[WhenUse] [BloodDinner]을 최대 100 소모하여 소모한 [BloodDinner] 10당 [RegainedStrength] 1 얻고 정신력 15 회복\n[WhenUse] 자신의 [BloodDinner_Accumulation] 수치 30당 합 위력 +1 (최대 15)\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음.\n[EndSkill] 증가한 합 위력만큼 이번 턴과 다음 턴에 [AttackDown], [DefenseDown]를 얻음. (최대 15)\n[DefeatDuel] 최종 피해량 -80%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124007].levelList[level=1].desc
   EN: Cannot be Staggered until he uses this Skill.\n[WhenUse] Consume up to 100 [BloodDinner]: gain 1 [RegainedStrength] and heal 15 SP for every 10 [BloodDinner] consumed\n[WhenUse] Clash Power +1 for every 30 [BloodDinner_Accumulation] by this unit (max 15)\n[DefeatDuel] Deal -50% damage, and the damage from this Skill does not Stagger the target.\n[EndSkill] For this turn and next turn, gain [AttackDown] and [DefenseDown] equal to the Clash Power gained with this Skill. (max 15)\n[DefeatDuel] Deal -80% final damage
   PL: nie przechodzi w Przełamanie przed użyciem tej Umiejętności.\n[WhenUse] zużywa do 100 [BloodDinner]: zyskuje 1 [RegainedStrength] i przywraca 15 SP za każde 10 zużytego [BloodDinner]\n[WhenUse] Moc Starcia +1 za każde 30 Liczników [BloodDinner_Accumulation] jednostki (maks. 15)\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu.\n[EndSkill] w tej i następnej turze zyskuje [AttackDown] i [DefenseDown] równe Mocy Starcia zyskanej tą Umiejętnością. (maks. 15)\n[DefeatDuel] zadaje o 80% mniej końcowych obrażeń

307. [AI · desc] [OnSucceedAttack] 흐트러짐 상태가 되고, 다음 턴에 [Penetration] 상태가 됨
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124011].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] The target becomes staggered, then becomes [Penetration] next turn
   PL: [OnSucceedAttack] cel wpada w Przełamanie, a w następnej turze w stan [Penetration]

308. [AI · desc] 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음.\n[BloodDinner_Common_Accumulation]만큼 피해량이 증가함.(최대 300%)\n[WhenUse] 정신력 30 회복\n[WhenUse] [RegainedStrength] 10당 합 위력 +1\n[EndSkill] [RegainedStrength] 모두 소모. 이번 턴과 다음 턴에 [Vulnerable] 5 얻음. 다음 턴에 [Binding] 2 얻음.\n[DefeatDuel] 최종 피해량 -80%
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124012].levelList[level=1].desc
   EN: Cannot be Staggered until he uses this Skill.\nDeal more damage equal to [BloodDinner_Common_Accumulation]. (max 300%)\n[WhenUse] Heal 30 SP\n[WhenUse] Clash Power +1 for every 10 [RegainedStrength]\n[EndSkill] Consume all [RegainedStrength]. Gain 5 [Vulnerable] this turn and next turn. Gain 2 [Binding] next turn.\n[DefeatDuel] Deal -80% final damage
   PL: nie przechodzi w Przełamanie przed użyciem tej Umiejętności.\nzadaje więcej obrażeń równe wartości [BloodDinner_Common_Accumulation]. (maks. 300%)\n[WhenUse] przywraca 30 SP\n[WhenUse] Moc Starcia +1 za każde 10 [RegainedStrength]\n[EndSkill] zużywa całe [RegainedStrength]. zyskuje 5 [Vulnerable] w tej i następnej turze. zyskuje 2 [Binding] w następnej turze.\n[DefeatDuel] zadaje o 80% mniej końcowych obrażeń

309. [AI · desc] [Prey]을 보유한 대상을 우선으로 지정\n속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [BattleSense]을 전부 소모. 소모한 수치가\n- 10 이상이면, 10당 공격 가중치 +1 (최대 2)\n- 25일 경우, 메인 타겟의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 5)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않으며, [Combustion] 위력과 횟수, [Vibration] 위력과 횟수 부여량이 절반으로 감소 (다른 효과로 증가되는 수치 제외)\n[EndSkill] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)\n[DefeatDuel] 최종 피해량 -50%\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124106].levelList[level=1].desc
   EN: Prioritizes targets with [Prey]\nCan Clash with this Skill regardless of Speed; this unit does not become Staggered before it uses this Skill\n[WhenUse] Consume all [BattleSense] Stack on self. If this unit consumed...\n- ... 10+ Stack , gain Atk Weight +1 for every 10 Stack consumed (max 2)\n- ... 25 Stack, Final Power +1 for every 4 (sum of [Combustion] and [Vibration] on the main target) (max 5)\n[DefeatDuel] Deal -80% damage; this Skill's damage cannot Stagger the target; inflict only half the Potency and Count for both [Combustion] and [Vibration] inflicted by this Skill (unless raised by other effects)\n[EndSkill] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)\n[DefeatDuel] Deal -50% final damage\n[EndSkill] Ends this turn
   PL: priorytet: cele z [Prey]\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; ta jednostka nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[WhenUse] zużywa wszystkie Liczniki [BattleSense] jednostki. jeżeli zużyto...\n- ...10+ Liczników, Waga Ataku +1 za każde 10 zużytych Liczników (maks. 2)\n- ...25 Liczników, Moc Końcowa +1 za każde 4 łącznie ([Combustion] + [Vibration]) głównego celu (maks. 5)\n[DefeatDuel] zadaje o 80% mniej obrażeń; obrażenia tej Umiejętności nie mogą Przełamać celu; ta Umiejętność nakłada o połowę mniejszą Siłę i Licznik [Combustion] oraz Siłę i Licznik [Vibration] (poza wartościami zwiększanymi przez inne efekty)\n[EndSkill] [FullReload] (1 raz na turę)\n- jeżeli jednostka ma [BulletPropellantSpecial], zamiast tego [ReloadKeepAmmo] (1 raz na turę)\n[DefeatDuel] zadaje o 50% mniej końcowych obrażeń\n[EndSkill] kończy tę turę

310. [AI · desc] [Prey]을 보유한 대상을 우선으로 지정\n속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [BattleSense]을 전부 소모. 소모한 수치가\n- 10 이상이면, 10당 공격 가중치 +1 (최대 4)\n- 25 이상이면, 메인 타겟의 [Combustion]과 [Vibration]의 합 4당 최종 위력 +1 (최대 6)\n- 50일 경우, 코인 위력 +1, 피해량 +50%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않으며, [Combustion] 위력과 횟수, [Vibration] 위력과 횟수 부여량이 절반으로 감소 (다른 효과로 증가되는 수치 제외)\n[EndSkill] [FullReload] (턴당 1회)\n- [BulletPropellantSpecial]을 보유하였다면, 대신 [ReloadKeepAmmo] (턴당 1회)\n[DefeatDuel] 최종 피해량 -50%\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124107].levelList[level=1].desc
   EN: Prioritizes targets with [Prey]\nCan Clash with this Skill regardless of Speed; this unit does not become Staggered before it uses this Skill\n[WhenUse] Consume all [BattleSense] Stack on self. If this unit consumed...\n- ... 10+ Stack , gain Atk Weight +1 for every 10 Stack consumed (max 4)\n- ... 25 Stack, Final Power +1 for every 4 (sum of [Combustion] and [Vibration] on the main target) (max 6)\n- ... 50 Stack, Coin Power +1 and deal +50% damage\n[DefeatDuel] Deal -80% damage; this Skill's damage cannot Stagger the target; inflict only half the Potency and Count for both [Combustion] and [Vibration] inflicted by this Skill (unless raised by other effects)\n[EndSkill] [FullReload] (once per turn)\n- If this unit has [BulletPropellantSpecial], [ReloadKeepAmmo] instead (once per turn)\n[DefeatDuel] Deal -50% final damage\n[EndSkill] Ends this turn
   PL: priorytet: cele z [Prey]\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości; ta jednostka nie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[WhenUse] zużywa wszystkie Liczniki [BattleSense] jednostki. jeżeli zużyto...\n- ...10+ Liczników, Waga Ataku +1 za każde 10 zużytych Liczników (maks. 4)\n- ...25+ Liczników, Moc Końcowa +1 za każde 4 łącznie ([Combustion] + [Vibration]) głównego celu (maks. 6)\n- ...50 Liczników, Moc Monety +1 i zadaje +50% obrażeń\n[DefeatDuel] zadaje o 80% mniej obrażeń; obrażenia tej Umiejętności nie mogą Przełamać celu; ta Umiejętność nakłada o połowę mniejszą Siłę i Licznik [Combustion] oraz Siłę i Licznik [Vibration] (poza wartościami zwiększanymi przez inne efekty)\n[EndSkill] [FullReload] (1 raz na turę)\n- jeżeli jednostka ma [BulletPropellantSpecial], zamiast tego [ReloadKeepAmmo] (1 raz na turę)\n[DefeatDuel] zadaje o 50% mniej końcowych obrażeń\n[EndSkill] kończy tę turę

311. [AI · name] 장난이 길었군
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124208].levelList[level=1].name
   EN: Enough games
   PL: Dość tych zabaw

312. [AI · desc] [WinDuelAttack] 대상에게 [GiveMeCandy]이 있으면, 대상은 다음 턴 흐트러짐 상태가 됨.
   źródło: Skills_Abnormality_Mirror6.json :: dataList[id=124301].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [WinDuelAttack] If target has [GiveMeCandy], the target becomes Staggered next turn.
   PL: [WinDuelAttack] jeżeli cel ma [GiveMeCandy], cel wpada w Przełamanie w następnej turze.

313. [AI · desc] [OnSucceedAttack] 피해량의 50% 만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 50% zadanych obrażeń

314. [AI · desc] [OnSucceedAttack] [Breath]만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139304].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold equal to [Breath]
   PL: [OnSucceedAttack] podnosi Próg Przełamania o wartość [Breath]

315. [AI · desc] [OnSucceedAttack] [Breath]이 5 이상이면, 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139305].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] At 5+ [Breath], raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] przy 5+ [Breath], podnosi Próg Przełamania o 50% zadanych obrażeń

316. [AI · name] 몰아치는 우울
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139804].levelList[level=1].name
   EN: Gushing Gloom
   PL: Nawał Przygnębienia

317. [AI · desc] [DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=139905].levelList[level=1].desc ; dataList[id=139906].levelList[level=1].desc
   EN: [DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

318. [AI · desc] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140004].levelList[level=1].desc ; dataList[id=140005].levelList[level=1].desc ; dataList[id=140008].levelList[level=1].desc
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

319. [AI · desc] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [Aggressive] 5 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140103].levelList[level=1].desc ; dataList[id=140203].levelList[level=1].desc
   EN: [WhenUse] If target has less than 0 SP, Base Power +2\n[WhenUse] Gain 5 [Aggressive]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli SP celu poniżej 0, Moc Bazowa +2\n[WhenUse] zyskuje 5 [Aggressive]\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

320. [AI · desc] 체력이 가장 낮은 적 공격\n[WhenUse] 대상의 [Laceration]이 3 이상이면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140303].levelList[level=1].desc
   EN: Targets the unit that has the lowest HP\n[WhenUse] If target has 3+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: celuje w jednostkę z najniższym HP\n[WhenUse] jeżeli cel ma 3+ [Laceration], Moc Monety +1\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

321. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 10

322. [AI · desc] [WhenUse] 대상에게 부정적인 효과가 있으면, 기본 위력 +3\n[WhenUse] 체력 12 소모. 다음 턴에 [Laceration] 5를 얻음\n[DefeatDuel] 기본 위력 -5\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140406].levelList[level=1].desc
   EN: [WhenUse] If target has a negative effect, Base Power +3\n[WhenUse] Lose 12 HP; gain 5 [Laceration] next turn\n[DefeatDuel] Base Power -5\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli cel ma negatywny efekt, Moc Bazowa +3\n[WhenUse] traci 12 HP; zyskuje 5 [Laceration] w następnej turze\n[DefeatDuel] Moc Bazowa -5\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

323. [AI · desc] [CantDuel]\n[WhenUse] [Paralysis] 4 얻음\n[WhenUse] <noparse>경혈식 글레이브</noparse>의 회복 효과가 2배로 적용됨\n[WhenUse] 정신력이 0이 됨\n[EndSkill] [KeptBlood] 10 얻음\n이번 턴 동안 흐트러짐 상태가 되지 않고 이 스킬 사용 후 턴 종료함
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140507].levelList[level=1].desc
   EN: [CantDuel]\n[WhenUse] Gain 4 [Paralysis]\n[WhenUse] Double Hardblood[TabExplain] Glaive's heal effect\n[WhenUse] Reset SP to 0\n[EndSkill] Gain [KeptBlood] 10\nDoes not get Staggered this turn; ends turn after using this Skill.
   PL: [CantDuel]\n[WhenUse] zyskuje 4 [Paralysis]\n[WhenUse] podwaja efekt przywracania przez Hardblood[TabExplain] Glaive\n[WhenUse] SP wraca do 0\n[EndSkill] zyskuje 10 [KeptBlood]\nW tej turze nie przechodzi w stan Przełamania; po użyciu tej Umiejętności kończy turę.

324. [AI · desc] [WhenUse] 메인 타겟의 [Laceration] 5당, 합 위력 +1 (최대 3)\n[WhenUse] 메인 타겟의 [Laceration] 횟수 4 이상이면, 코인 위력 +1\n[WhenUse] 메인 타겟의 [Laceration] 횟수당, 피해량 +5% (최대 20%)\n[WinDuel] <noparse>경혈식 글레이브</noparse>의 회복 효과가 2배로 적용됨\n[DefeatDuel] <noparse>경혈식 글레이브</noparse>의 회복 효과가 발동하지 않음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [KeptBlood] 10 얻음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140508].levelList[level=1].desc
   EN: [WhenUse] Clash Power +1 for every 5 [Laceration] on the main target (max 3)\n[WhenUse] At 4+ [Laceration] Count on the main target, Coin Power +1\n[WhenUse] Deal +5% damage for every [Laceration] Count on the main target (max 20%)\n[WinDuel] Double Hardblood[TabExplain] Glaive's heal effect\n[DefeatDuel] Hardblood[TabExplain] Glaive's heal effect does not activate\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Gain [KeptBlood] 10
   PL: [WhenUse] Moc Starcia +1 za każde 5 [Laceration] głównego celu (maks. 3)\n[WhenUse] przy 4+ Licznikach [Laceration] głównego celu, Moc Monet +1\n[WhenUse] zadaje +5% obrażeń za każdy Licznik [Laceration] głównego celu (maks. 20%)\n[WinDuel] podwaja efekt przywracania przez Hardblood[TabExplain] Glaive\n[DefeatDuel] efekt przywracania przez Hardblood[TabExplain] Glaive nie uaktywnia się\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu\n[EndSkill] zyskuje 10 [KeptBlood]

325. [AI · desc] [WhenUse] 자신의 체력을 최대 체력의 10% 만큼 소모하여 [Charge] 횟수 15 증가\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7-extreme.json :: dataList[id=140603].levelList[level=1].desc ; dataList[id=140606].levelList[level=1].desc
   EN: [WhenUse] Consume 10% HP on self to gain +15 [Charge] Count\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] zużywa 10% swojego HP, by zyskać +15 Liczników [Charge]\n[DefeatDuel] zadaje o 50% mniej obrażeń, a te obrażenia nie Przełamują celu

326. [AI · desc] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n- 합 위력 +5 (<color=#ff6000><mark=#ff000040><b><u>자신의 [KarmaOfIndexRien] 5당 1씩 감소, 최소 0</u></b></mark></color>)\n[WhenUse] 정신력이 0 이상이면, 망 1개 생성\n- 피해량이 20%만큼 증가하고 최종 위력 +3\n[WinDuel] \n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 3, [Binding] 1, [Vulnerable] 1 부여\n[DefeatDuel]\n- 최종 피해량이 80%만큼 감소\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 20만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138010].levelList[level=1].desc
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 3 [Breath] and +3 [Breath] Count\n- Clash Power +5 (<color=#ff6000><mark=#ff000040><b><u>Clash Power gained is reduced by 1 for every 5 [KarmaOfIndexRien] on self, down to 0</u></b></mark></color>)\n[WhenUse] At 0+ SP, generate 1 Mang\n- Deal +20% damage; Final Power +3\n\n[WinDuel]\n- Gain 3 [Breath] and +3 [Breath] Count\n- Attack End: Inflict 3 [Laceration], 1 [Binding], and 1 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Deal -80% final damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 20 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>ta Umiejętność nie uruchamia Umiejętności obrony celu</u></b></mark></color>\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- zyskuje 3 [Breath] i 3 Licznika [Breath]\n- Moc Starcia +5 (<color=#ff6000><mark=#ff000040><b><u>zmniejsza się o 1 za każde 5 [KarmaOfIndexRien] jednostki, do minimum 0</u></b></mark></color>)\n[WhenUse] przy SP 0 lub więcej, tworzy 1 Mang\n- zadaje +20% obrażeń; Moc Końcowa +3\n\n[WinDuel]\n- zyskuje 3 [Breath] i 3 Licznika [Breath]\n- po zakończeniu Ataku nakłada 3 [Laceration], 1 [Binding] i 1 [Vulnerable] w następnej turze wszystkim celom trafionym tym atakiem\n[DefeatDuel]\n- zadaje o 80% mniej końcowych obrażeń\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n[EndSkill] jeżeli wygenerowano Mang, traci 20 SP\n[EndSkill] kończy tę turę

327. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 타격 스킬이 아니면</u></b></mark></color>, 코인 위력 +2, 피해량 +50%\n- 타격 스킬에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n타격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +60%\n- 타격 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 25만큼 흐트러짐 피해\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138107].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Blunt Skill</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Blunt Skill:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nBlunt weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Blunt weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Blunt weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +60% damage\n- Non-Blunt weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Raise target's Stagger Threshold by 25\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli ta jednostka ma [BlackNightmare]:\n- wszystkie Monety zmieniają się w [SuperCoin]y\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli przeciwnik w Starciu nie używa Umiejętności Uderzenia</u></b></mark></color>, Moc Monety +2 i zadaje +50% obrażeń\n- po przegranej w Starciu z Umiejętnością Uderzenia:\n  - Moc Monety -2 i zadaje o 50% mniej obrażeń\n  - obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n\nbroń Uderzenia pojawia się częściej\n- przy 75+ [KarmaOfIndexRien_2Phase], częstotliwość maleje\n- przy 150+ [KarmaOfIndexRien_2Phase], częstotliwość maleje dodatkowo\nefekty zależą od typu ataku używanej broni\n- broń Uderzenia zadaje +60% obrażeń\n- broń niebędąca Uderzeniem zadaje o 30% mniej obrażeń\n[WhenUse] zyskuje 3 [Breath] i 2 Licznika [Breath]\n[WinDuel] podnosi Próg Przełamania celu o 25\n- przy 150+ [KarmaOfIndexRien_2Phase], ten efekt nie uruchamia się

328. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 관통 스킬이 아니면</u></b></mark></color>, 코인 위력 +2, 피해량 +50%\n- 관통 스킬에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n관통 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 관통 무기일 경우, 피해량 +60%\n- 관통 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 다음 턴에 [AttackDmgUp] 2 얻음\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138108].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Pierce Skill</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Pierce Skill:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nPierce weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Pierce weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Pierce weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Pierce weapons deal +60% damage\n- Non-Pierce weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Gain 2 [AttackDmgUp] next turn\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli ta jednostka ma [BlackNightmare]:\n- wszystkie Monety zmieniają się w [SuperCoin]y\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli przeciwnik w Starciu nie używa Umiejętności Przebicia</u></b></mark></color>, Moc Monety +2 i zadaje +50% obrażeń\n- po przegranej w Starciu z Umiejętnością Przebicia:\n  - Moc Monety -2 i zadaje o 50% mniej obrażeń\n  - obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n\nbroń Przebicia pojawia się częściej\n- przy 75+ [KarmaOfIndexRien_2Phase], częstotliwość maleje\n- przy 150+ [KarmaOfIndexRien_2Phase], częstotliwość maleje dodatkowo\nefekty zależą od typu ataku używanej broni\n- broń Przebicia zadaje +60% obrażeń\n- broń niebędąca Przebiciem zadaje o 30% mniej obrażeń\n[WhenUse] zyskuje 3 [Breath] i 2 Licznika [Breath]\n[WinDuel] zyskuje 2 [AttackDmgUp] w następnej turze\n- przy 150+ [KarmaOfIndexRien_2Phase], ten efekt nie uruchamia się

329. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 참격 스킬이 아니면,</u></b></mark></color> 코인 위력 +2, 피해량 +50%\n- 참격 스킬에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n\n참격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 참격 무기일 경우, 피해량 +60%\n- 참격 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 최종 위력 +3\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138109].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Slash Skill</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Slash Skill:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nSlash weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Slash weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Slash weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Slash weapons deal +60% damage\n- Non-Slash weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Final Power +3\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: może stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli ta jednostka ma [BlackNightmare]:\n- wszystkie Monety zmieniają się w [SuperCoin]y\n- <color=#ff6000><mark=#ff000040><b><u>jeżeli przeciwnik w Starciu nie używa Umiejętności Cięcia,</u></b></mark></color> Moc Monety +2 i zadaje +50% obrażeń\n- po przegranej w Starciu z Umiejętnością Cięcia:\n  - Moc Monety -2 i zadaje o 50% mniej obrażeń\n  - obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n\nbroń Cięcia pojawia się częściej\n- przy 75+ [KarmaOfIndexRien_2Phase], częstotliwość maleje\n- przy 150+ [KarmaOfIndexRien_2Phase], częstotliwość maleje dodatkowo\nefekty zależą od typu ataku używanej broni\n- broń Cięcia zadaje +60% obrażeń\n- broń niebędąca Cięciem zadaje o 30% mniej obrażeń\n[WhenUse] zyskuje 3 [Breath] i 2 Licznika [Breath]\n[WinDuel] Moc Końcowa +3\n- przy 150+ [KarmaOfIndexRien_2Phase], ten efekt nie uruchamia się

330. [AI · desc] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 6 얻음, 자신의 [Breath] 횟수 6 증가\n- 합 위력 +10 (<color=#ff6000><mark=#ff000040><b><u>자신의 [KarmaOfIndexRien_2Phase] 5당 1씩 감소</u></b></mark></color>)\n[WhenUse] 정신력이 0 이상이면, 망 2개 생성\n- 피해량이 40%만큼 증가하고 최종 위력 +5\n[WinDuel]\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 4, [Binding] 2, [Vulnerable] 2 부여\n[DefeatDuel]\n- 최종 피해량이 80%만큼 감소\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 25만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138110].levelList[level=1].desc
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 6 [Breath] and +6 [Breath] Count\n- Clash Power +10 (<color=#ff6000><mark=#ff000040><b><u>Clash Power gained is reduced by 1 for every 5 [KarmaOfIndexRien_2Phase] on self</u></b></mark></color>)\n[WhenUse] At 0+ SP, generate 2 Mangs\n- Deal +40% damage; Final Power +5\n\n[WinDuel]\n- Attack End: Inflict 4 [Laceration], 2 [Binding], and 2 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Deal -80% final damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 25 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>ta Umiejętność nie uruchamia Umiejętności obrony celu</u></b></mark></color>\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- zyskuje 6 [Breath] i 6 Liczników [Breath]\n- Moc Starcia +10 (<color=#ff6000><mark=#ff000040><b><u>zmniejsza się o 1 za każde 5 [KarmaOfIndexRien_2Phase] jednostki</u></b></mark></color>)\n[WhenUse] przy SP 0 lub więcej, tworzy 2 Mangi\n- zadaje +40% obrażeń; Moc Końcowa +5\n\n[WinDuel]\n- po zakończeniu Ataku nakłada 4 [Laceration], 2 [Binding] i 2 [Vulnerable] w następnej turze wszystkim celom trafionym tym atakiem\n[DefeatDuel]\n- zadaje o 80% mniej końcowych obrażeń\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n[EndSkill] jeżeli wygenerowano Mang, traci 25 SP\n[EndSkill] kończy tę turę

331. [AI · desc] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 9 얻음, 자신의 [Breath] 횟수 9 증가\n- 합 위력 +15 (자신의 [KarmaOfIndexRien_2Phase] 5당 1씩 감소)\n[WhenUse] 정신력이 0 이상이면, 망 3개 생성\n- 피해량이 60%만큼 증가하고 최종 위력 +8\n[WinDuel]\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 5, [Binding] 3, [Vulnerable] 3 부여\n[DefeatDuel]\n- 최종 피해량이 80%만큼 감소\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 30만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138111].levelList[level=1].desc
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 9 [Breath] and +9 [Breath] Count\n- Clash Power +15 (Clash Power gained is reduced by 1 for every 5 [KarmaOfIndexRien_2Phase] on self)\n[WhenUse] At 0+ SP, generate 3 Mangs\n- Deal +60% damage; Final Power +8\n\n[WinDuel]\n- Attack End: Inflict 5 [Laceration], 3 [Binding], and 3 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Deal -80% final damage\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 30 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>ta Umiejętność nie uruchamia Umiejętności obrony celu</u></b></mark></color>\nmoże stoczyć Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- zyskuje 9 [Breath] i 9 Liczników [Breath]\n- Moc Starcia +15 (zmniejsza się o 1 za każde 5 [KarmaOfIndexRien_2Phase] jednostki)\n[WhenUse] przy SP 0 lub więcej, tworzy 3 Mangi\n- zadaje +60% obrażeń; Moc Końcowa +8\n\n[WinDuel]\n- po zakończeniu Ataku nakłada 5 [Laceration], 3 [Binding] i 3 [Vulnerable] w następnej turze wszystkim celom trafionym tym atakiem\n[DefeatDuel]\n- zadaje o 80% mniej końcowych obrażeń\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu; przy trafieniu nie uruchamia [Sinking] celu\n[EndSkill] jeżeli wygenerowano Mang, traci 30 SP\n[EndSkill] kończy tę turę

332. [AI · desc] 대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138201].levelList[level=1].desc
   EN: If target has 4+ [Laceration], Coin Power +1\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: jeżeli cel ma 4+ [Laceration], Moc Monety +1\n[DefeatDuel] obrażenia tej Umiejętności nie mogą Przełamać celu

333. [AI · desc] 대상의 [Laceration] 3당 기본 위력 +1 (최대 3)\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [ResentmentSpider]을 전부 소모하고, [DaughterEducationSpider] 1 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138203].levelList[level=1].desc
   EN: Base Power +1 for every 3 [Laceration] on target (max 3)\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[EndSkill] Consume all [ResentmentSpider] on self and gain 1 [DaughterEducationSpider]
   PL: Moc Bazowa +1 za każde 3 [Laceration] celu (maks. 3)\n[DefeatDuel] obrażenia tej Umiejętności nie mogą Przełamać celu\n[EndSkill] zużywa całe [ResentmentSpider] jednostki i zyskuje 1 [DaughterEducationSpider]

334. [AI · desc] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 파괴되지 않은 코인 적중시 추가 타격 피해 5\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138204].levelList[level=1].desc
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 5 Blunt bonus damage On Hit with Unbroken Coin\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli jednostka ma [ReinforcedTattooSpider], zadaje 5 dodatkowych obrażeń Uderzeniem przy trafieniu Niezniszczalną Monetą\n[DefeatDuel] obrażenia tej Umiejętności nie mogą Przełamać celu

335. [AI · desc] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 파괴되지 않은 코인 적중시 추가 타격 피해 10\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] [MiddleFatherSwordOne]이 [MiddleFatherSwordTwo] 상태가 됨
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138206].levelList[level=1].desc
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Blunt bonus damage On Hit with Unbroken Coin\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[EndSkill] [MiddleFatherSwordOne] becomes [MiddleFatherSwordTwo]
   PL: [WhenUse] jeżeli jednostka ma [ReinforcedTattooSpider], zadaje 10 dodatkowych obrażeń Uderzeniem przy trafieniu Niezniszczalną Monetą\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] [MiddleFatherSwordOne] staje się [MiddleFatherSwordTwo]

336. [AI · desc] 대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[DefeatDuel] 다음 턴에 [ParryingResultUp] 1 얻음 (턴당 2회)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138207].levelList[level=1].desc
   EN: If target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpider], inflict 1 [Laceration] On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] Gain 1 [ParryingResultUp] next turn (2 times per turn)
   PL: jeżeli cel ma 4+ [Laceration], Moc Monety +1\n[WhenUse] jeżeli jednostka ma [ReinforcedTattooSpider], nakłada 1 [Laceration] przy trafieniu Monetą\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[DefeatDuel] zyskuje 1 [ParryingResultUp] w następnej turze (2 razy na turę)

337. [AI · desc] 대상의 [Laceration] 3당 기본 위력 +1 (최대 3)\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [ResentmentSpider]을 전부 소모하고, [DaughterEducationSpider] 1 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138209].levelList[level=1].desc ; dataList[id=138215].levelList[level=1].desc
   EN: Base Power +1 for every 3 [Laceration] on target (max 3)\n[WhenUse] If this unit has [ReinforcedTattooSpider], inflict 1 [Laceration] On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[EndSkill] Consume all [ResentmentSpider] on self and gain 1 [DaughterEducationSpider]
   PL: Moc Bazowa +1 za każde 3 [Laceration] celu (maks. 3)\n[WhenUse] jeżeli jednostka ma [ReinforcedTattooSpider], nakłada 1 [Laceration] przy trafieniu Monetą\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] zużywa całe [ResentmentSpider] jednostki i zyskuje 1 [DaughterEducationSpider]

338. [AI · desc] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 파괴되지 않은 코인 적중시 추가 타격 피해 10\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138210].levelList[level=1].desc
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Blunt bonus damage On Hit with Unbroken Coin\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 50%- HP, deal +40% damage
   PL: [WhenUse] jeżeli jednostka ma [ReinforcedTattooSpider], zadaje 10 dodatkowych obrażeń Uderzeniem przy trafieniu Niezniszczalną Monetą\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[BeforeAttack] przy HP 50% lub mniej, zadaje +40% obrażeń

339. [AI · desc] 대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 코인 적중시 [Laceration] 1 추가 부여\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[DefeatDuel] 다음 턴에 [SkillPowerUp] 1 얻음 (턴당 2회)
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138213].levelList[level=1].desc
   EN: If target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpider], inflict 1 [Laceration] On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] Gain 1 [SkillPowerUp] next turn (2 times per turn)
   PL: jeżeli cel ma 4+ [Laceration], Moc Monety +1\n[WhenUse] jeżeli jednostka ma [ReinforcedTattooSpider], nakłada 1 [Laceration] przy trafieniu Monetą\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[DefeatDuel] zyskuje 1 [SkillPowerUp] w następnej turze (2 razy na turę)

340. [AI · desc] [WhenUse] 자신에게 [ReinforcedTattooSpider]이 있으면, 파괴되지 않은 코인 적중시 추가 참격 피해 10\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138216].levelList[level=1].desc
   EN: [WhenUse] If this unit has [ReinforcedTattooSpider], deal 10 Slash bonus damage On Hit with Unbroken Coin\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 50%- HP, deal +40% damage
   PL: [WhenUse] jeżeli jednostka ma [ReinforcedTattooSpider], zadaje 10 dodatkowych obrażeń Cięciem przy trafieniu Niezniszczalną Monetą\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[BeforeAttack] przy HP 50% lub mniej, zadaje +40% obrażeń

341. [AI · desc] [BeforeUse] 자신의 정신력 10 감소\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음\n[BeforeAttack] 자신의 체력이 50% 이하일 때, 피해량 +40%\n[BeforeAttack] (이 스킬의 코인 수 x 2)만큼 [Combustion] 얻음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138220].levelList[level=1].desc
   EN: [BeforeUse] Lose 10 SP\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target\n[BeforeAttack] At 50%- HP, deal +40% damage\n[BeforeAttack] Gain (# of Coins in this Skill x 2) [Combustion]
   PL: [BeforeUse] traci 10 SP\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[BeforeAttack] przy HP 50% lub mniej, zadaje +40% obrażeń\n[BeforeAttack] zyskuje (Liczba Monet tej Umiejętności x 2) [Combustion]

342. [AI · desc] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태로 만들고 다음 턴에 [LivingSpecimenTheRings]으로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138301].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack]\n<color=#ff6000><mark=#ff000040><b><u>Stagger target and turn target into [LivingSpecimenTheRings] next turn</u></b></mark></color>
   PL: [OnSucceedAttack]\n<color=#ff6000><mark=#ff000040><b><u>Przełamuje cel i zamienia cel w [LivingSpecimenTheRings] w następnej turze</u></b></mark></color>

343. [AI · desc] [WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138302].levelList[level=1].desc
   EN: [WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1\n[DefeatDuel] zadaje o 80% mniej końcowych obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

344. [AI · desc] 신체관극을 대상으로 우선 지정함\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138303].levelList[level=1].desc
   EN: Prioritizes Corpus Theaters\n[WhenUse] If target has 6+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: Corpus Theaters\n[WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1\n[DefeatDuel] zadaje o 80% mniej końcowych obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

345. [AI · desc] 이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [MineTheRings] 소멸
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138304].levelList[level=1].desc
   EN: During the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] [MineTheRings] expires
   PL: w turze, gdy jednostka ma tę Umiejętność wyposażoną, zyskuje 1 [PlusCoinValueDown] i 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>przy trafieniu Umiejętnością ataku</u></b></mark></color> (1 raz na Umiejętność; maks. 3 razy na turę)\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\nprzy zabiciu celów tą Umiejętnością: przywraca 15 SP za każdego zabitego celu\n[StartBattle] zyskuje 4 [Protection]\n[WhenUse] zadaje +3% obrażeń za każde 6 (suma [Laceration] głównego celu + [Laceration] celu drugorzędnego) (maks. 30%)\n[DefeatDuel] zadaje o 80% mniej końcowych obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] [MineTheRings] wygasa

346. [AI · desc] [DuelCounter]\n[SupportProtect] 전용 스킬\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[WhenUse] [Protection] 1 얻음\n[WhenUse] 대상의 [Laceration]이 6 이상이면, 코인 위력 +1
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138307].levelList[level=1].desc
   EN: [DuelCounter]\n[SupportProtect] exclusive Skill\nCannot be Staggered before using this Skill\n[WhenUse] Gain 1 [Protection]\n[WhenUse] If target has 6+ [Laceration], Coin Power +1
   PL: [DuelCounter]\nUmiejętność zarezerwowana dla [SupportProtect]\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\n[WhenUse] zyskuje 1 [Protection]\n[WhenUse] jeżeli cel ma 6+ [Laceration], Moc Monety +1

347. [AI · desc] 대상의 [Laceration]이 5 이상이면 기본 위력 +2\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138801].levelList[level=1].desc
   EN: If target has 5+ [Laceration], Base Power +2\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: jeżeli cel ma 5+ [Laceration], Moc Bazowa +2\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

348. [AI · desc] 이 스킬은 [HeatingWireOnSpider] 상태일 때 열선 효과가 적용됨\n대상의 [Laceration]이 4 이상이면 코인 위력 +1\n[WhenUse] 자신에게 [ReinforcedTattooSpiderDaughter]이 있으면, 코인 적중시 대상의 [Laceration] 횟수 1 증가\n[DefeatDuel] 이 스킬 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=138804].levelList[level=1].desc
   EN: Thermal Blade Skill. \nWhen in [HeatingWireOnSpider] state, this Skill activates its Thermal Blade effects\nIf target has 4+ [Laceration], Coin Power +1\n[WhenUse] If this unit has [ReinforcedTattooSpiderDaughter], inflict +1 [Laceration] Count On Coin Hit\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Umiejętność Termicznego Ostrza. \nprzy stanie [HeatingWireOnSpider] ta Umiejętność aktywuje swoje efekty Termicznego Ostrza\njeżeli cel ma 4+ [Laceration], Moc Monety +1\n[WhenUse] jeżeli jednostka ma [ReinforcedTattooSpiderDaughter], zwiększa Licznik [Laceration] celu o 1 przy trafieniu Monetą\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

349. [AI · desc] [DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141704].levelList[level=1].desc
   EN: [DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 80% mniej końcowych obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

350. [AI · desc] 이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 최종 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [BoneBladeTheRings] 소멸
   źródło: Skills_Abnormality_Mirror7.json :: dataList[id=141705].levelList[level=1].desc
   EN: During the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -80% final damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] [BoneBladeTheRings] expires
   PL: w turze, gdy jednostka ma tę Umiejętność wyposażoną, zyskuje 1 [PlusCoinValueDown] i 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>przy trafieniu Umiejętnością ataku</u></b></mark></color> (1 raz na Umiejętność; maks. 3 razy na turę)\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\nprzy zabiciu celów tą Umiejętnością: przywraca 15 SP za każdego zabitego celu\n[StartBattle] zyskuje 4 [Protection]\n[WhenUse] zadaje +3% obrażeń za każde 6 (suma [Laceration] głównego celu + [Laceration] celu drugorzędnego) (maks. 30%)\n[DefeatDuel] zadaje o 80% mniej końcowych obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[EndSkill] [BoneBladeTheRings] wygasa

351. [AI · name] 몰아치는 우울
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851004].levelList[level=1].name
   EN: Gushing Gloom
   PL: Nawał Przygnębienia

352. [AI · desc] 다음 턴에 흐트러짐 상태가 됨
   źródło: Skills_Abnormality_Refraction.json :: dataList[id=851906].levelList[level=1].desc
   EN: Become Staggered next turn
   PL: w następnej turze przechodzi w stan Przełamania

353. [AI · desc] [OnSucceedEvade] 흐트러짐 회복 5. 대상에게 정신력 피해 5
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950903].levelList[level=1].desc
   EN: [OnSucceedEvade] Lower this unit's Stagger Threshold by 5; Deal 5 SP damage
   PL: [OnSucceedEvade] obniża swój Próg Przełamania o 5; zadaje 5 obrażeń Poczytalności

354. [AI · desc] [OnSucceedAttackHead] 피해량의 50% 만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=950906].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=950906].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=950906].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=950906].levelList[level=1].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Lower this unit’s Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttackHead] obniża swój Próg Przełamania o 50% zadanych obrażeń

355. [AI · name] 몰아치는 우울
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951004].levelList[level=1].name
   EN: Gushing Gloom
   PL: Nawał Przygnębienia

356. [AI · desc] [OnSucceedAttack] 대상의 [Nail]이 5 이상이면, 흐트러짐 상태로 만듦
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951705].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 5+ [Nail], Stagger target.
   PL: [OnSucceedAttack] jeżeli cel ma 5+ [Nail], Przełamuje cel.

357. [AI · desc] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951804].levelList[level=1].desc ; dataList[id=951805].levelList[level=1].desc ; dataList[id=951808].levelList[level=1].desc
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

358. [AI · desc] [WhenUse] 다음 턴에 흐트러짐 상태가 됨
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951906].levelList[level=1].desc
   EN: [WhenUse] Become Staggered next turn
   PL: [WhenUse] w następnej turze przechodzi w stan Przełamania

359. [AI · desc] [WhenUse] [Protection] 5 얻음\n[WhenUse] 다음 턴에 [HitDamageUp] 10 얻음\n[EndBattle] 흐트러짐 상태가 아니면, 다음 턴에 [Vulnerable] 5 얻음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=951907].levelList[level=1].desc
   EN: [WhenUse] Gain 5 [Protection]\n[WhenUse] Gain 10 [HitDamageUp] next turn\n[EndBattle] Gain 5 [Vulnerable] next turn unless Staggered
   PL: [WhenUse] zyskuje 5 [Protection]\n[WhenUse] zyskuje 10 [HitDamageUp] w następnej turze\n[EndBattle] jeżeli nie jest Przełamana, zyskuje 5 [Vulnerable] w następnej turze

360. [AI · desc] [DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952105].levelList[level=1].desc ; dataList[id=952106].levelList[level=1].desc
   EN: [DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 50% mniej obrażeń, a te obrażenia nie Przełamują celu

361. [AI · desc] [WhenUse] 대상의 정신력이 0미만이면, 기본 위력 +2\n[WhenUse] [AggressiveBokgak] 5 얻음\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952203].levelList[level=1].desc ; dataList[id=952303].levelList[level=1].desc
   EN: [WhenUse] If target has less than 0 SP, Base Power +2\n[WhenUse] Gain 5 [AggressiveBokgak]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli Poczytalność celu jest poniżej 0, Moc Bazowa +2\n[WhenUse] zyskuje 5 [AggressiveBokgak]\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

362. [AI · desc] 체력이 가장 높은 대상 우선 공격\n[WhenUse] 대상에게 [Burst]이 있다면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952703].levelList[level=1].desc
   EN: Targets the unit with the most HP\n[WhenUse] If target has [Burst], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: celuje w jednostkę z największym HP\n[WhenUse] jeżeli cel ma [Burst], Moc Monet +1\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

363. [AI · desc] 체력이 가장 낮은 적 공격\n[WhenUse] 대상의 [Laceration]이 3 이상이면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952803].levelList[level=1].desc
   EN: Targets the unit with the least HP\n[WhenUse] If target has 3+ [Laceration], Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: celuje w jednostkę z najniższym HP\n[WhenUse] jeżeli cel ma 3+ [Laceration], Moc Monet +1\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

364. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 10

365. [AI · desc] [WhenUse] 대상에게 부정적인 효과가 있으면, 기본 위력 +3\n[WhenUse] 체력 12 소모. 다음 턴에 [Laceration] 5를 얻음\n[DefeatDuel] 기본 위력 -5\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=952906].levelList[level=1].desc
   EN: [WhenUse] If target has a negative effect, Base Power +3\n[WhenUse] Lose 12 HP; gain 5 [Laceration] next turn\n[DefeatDuel] Base Power -5\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli cel ma negatywny efekt, Moc Bazowa +3\n[WhenUse] traci 12 HP; zyskuje 5 [Laceration] w następnej turze\n[DefeatDuel] Moc Bazowa -5\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

366. [AI · desc] [OnSucceedAttack] 대상에게 [Nail]이 5이상 있으면, 흐트러짐 상태로 만들고 [Nail]을 없앰
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttack] If target has 5+ [Nail], Stagger them and remove the [Nail]
   PL: [OnSucceedAttack] jeżeli cel ma 5+ [Nail], Przełamuje go i usuwa [Nail]

367. [AI · desc] [WhenUse] 대상 체력이 60% 미만이면 기본 위력 +2\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953205].levelList[level=1].desc
   EN: [WhenUse] If target has less than 60% HP, Base Power +2\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli HP celu wynosi mniej niż 60%, Moc Bazowa +2\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

368. [AI · desc] [OnSucceedAttack] 대상을 흐트러짐 상태로 만들고, 다음 턴에 취약 10 부여
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953206].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Stagger target and inflict 10 Fragile next turn
   PL: [OnSucceedAttack] Przełamuje cel i nakłada 10 Wrażliwości w następnej turze

369. [AI · desc] [DefeatDuel] 흐트러짐 상태가 됨
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953206].levelList[level=1].desc
   EN: [DefeatDuel] Become Staggered
   PL: [DefeatDuel] przechodzi w stan Przełamania

370. [AI · desc] [WhenUse] 대상에게 부정적인 효과가 2개 이상 있으면, 기본 위력 +3\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953306].levelList[level=1].desc
   EN: [WhenUse] If target has 2+ types of negative effects, Base Power +3\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli cel ma 2+ rodzaje negatywnych efektów, Moc Bazowa +3\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

371. [AI · desc] [WhenUse] 대상에게 부정적인 효과가 있으면, 코인 위력 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953307].levelList[level=1].desc
   EN: [WhenUse] If target has a negative effect, Coin Power +1\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli cel ma negatywny efekt, Moc Monet +1\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

372. [AI · desc] [WhenUse] 대상의 체력이 닳아있으면, 기본 위력 +2\n[WhenUse] 대상의 체력이 60% 미만이면 피해량 +80%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction1_bokgak.json :: dataList[id=953308].levelList[level=1].desc ; dataList[id=953309].levelList[level=1].desc
   EN: [WhenUse] If target isn't at full HP, Base Power +2\n[WhenUse] If target has less than 60% HP, deal +80% damage\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli HP celu nie jest pełne, Moc Bazowa +2\n[WhenUse] jeżeli HP celu wynosi mniej niż 60%, zadaje +80% obrażeń\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

373. [AI · desc] [OnSucceedAttack] 대상의 <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">취기</color></link></u>가 5 이상이라면, 가하는 피해가 0이 됨.\n신사 요정이 다음 턴에 흐트러짐 상태가 됨.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854204].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=854704].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 5+ <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Tipsy</color></link></u>, deal 0 damage.\nFairy Gentleman will be Staggered next turn.
   PL: [OnSucceedAttack] jeżeli cel ma 5+ <sprite name="Tipsiness"><color=#a16a3b><u><link="TipsinessRail">Pijackiego Nastroju</link></u></color>, zadaje 0 obrażeń.\nFairy Gentleman przechodzi w stan Przełamania w następnej turze.

374. [AI · desc] 인격에게 죽었을 때, 모든 인격에게 다음 턴에 취기 5 부여
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854301].levelList[level=1].desc ; dataList[id=854801].levelList[level=1].desc
   EN: When killed by an Identity, apply 5 Tipsy to all Identities next turn
   PL: gdy zabite przez Tożsamość, nakłada 5 Pijackiego Nastroju wszystkim Tożsamościom w następnej turze

375. [AI · desc] [CantDuel] 요정이 살아있는 턴만큼 공격 가중치가 증가함.\n<sprite name="FairyCharm"><color=#a16a3b><u><link="FairyCharm">매혹</color></link></u>에 걸린 인격 우선 공격.
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=854901].levelList[level=1].desc
   EN: [CantDuel] +1 Atk Weight for every turn Fairy is alive.\nPrioritizes Identities with <sprite name="FairyCharm"><color=#a16a3b><u><link="FairyCharm">Charmed</color></link></u>.
   PL: [CantDuel] +1 Wagi Ataku za każdą turę, w której Wróżka żyje.\npriorytet: Tożsamości z <sprite name="FairyCharm"><color=#a16a3b><u><link="FairyCharm">Charmed</link></u></color>.

376. [AI · desc] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 50% zadanych obrażeń

377. [AI · desc] [OnSucceedAttack] [Breath]만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855504].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold equal to [Breath]
   PL: [OnSucceedAttack] podnosi Próg Przełamania równy [Breath]

378. [AI · desc] [OnSucceedAttack] [Breath]이 5이상이면, 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855505].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] At 5+ [Breath], raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] przy 5+ [Breath], podnosi Próg Przełamania o 50% zadanych obrażeń

379. [AI · name] 구속
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=855603].levelList[level=1].name
   EN: Captivity
   PL: Więzy

380. [AI · desc] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856501].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=856501].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=856501].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Lower user’s Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] obniża swój Próg Przełamania o 50% zadanych obrażeń

381. [AI · name] 넘치는 우울
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856801].levelList[level=1].name
   EN: Overflowing Gloom
   PL: Rozlewająca się Przygnębienie

382. [AI · name] 차오르는 우울
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856802].levelList[level=1].name
   EN: Rising Gloom
   PL: Nabierająca Przygnębienie

383. [AI · name] 감싼 우울
   źródło: Skills_Abnormality_Refraction2.json :: dataList[id=856803].levelList[level=1].name
   EN: Embracing Gloom
   PL: Osłaniająca Przygnębienie

384. [AI · desc] 신사 요정이 다음 턴에 흐트러짐 상태가 됨
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960104].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: Fairy Gentleman becomes Staggered next turn
   PL: Fairy Gentleman przechodzi w stan Przełamania w następnej turze

385. [AI · desc] [TipsinessRail]가 없는 대상 우선 공격\n대상에게 [TipsinessRail]가 없다면, 합 위력 +8\n[WhenUse] 대상이 [TipsinessRail]가 없다면, 피해량 +200%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960104].levelList[level=1].desc
   EN: Prioritizes targets that do not have [TipsinessRail]\nIf target does not have [TipsinessRail], Clash Power +8\n[WhenUse] If target does not have [TipsinessRail], deal +200% damage\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cele bez [TipsinessRail]\njeżeli cel nie ma [TipsinessRail], Moc Starcia +8\n[WhenUse] jeżeli cel nie ma [TipsinessRail], zadaje +200% obrażeń\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

386. [AI · desc] [StartBattle] 다음 턴에 굴절된 요정주 소환\n[DefeatDuel] 굴절된 요정주 체력 50%로 소환됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960106].levelList[level=1].desc
   EN: [StartBattle] Summon Refracted Fairy Wine next turn\n[DefeatDuel] Refracted Fairy Wine summoned at 50% HP\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] przywołuje Refracted Fairy Wine w następnej turze\n[DefeatDuel] Refracted Fairy Wine zostaje przywołane z 50% HP\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

387. [AI · desc] [Laceration] 위력이 가장 높은 대상 우선 공격\n[StartBattle] 다음 턴에 굴절된 클로버 생성\n[DefeatDuel] 굴절된 클로버의 체력이 50%인 상태로 생성됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960304].levelList[level=1].desc
   EN: Prioritizes target that has the most [Laceration] Potency\n[StartBattle] Summon Refracted Clover next turn\n[DefeatDuel] Refracted Clover summoned at 50% HP\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cel z największą Siłą [Laceration]\n[StartBattle] przywołuje Refracted Clover w następnej turze\n[DefeatDuel] Refracted Clover zostaje przywołane z 50% HP\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

388. [AI · desc] [Charge] 횟수가 10 이상이면, [Charge] 횟수 10을 소모하고 합 위력 +5, 피해량 +100%\n[Charge] 횟수가 10 미만이면, 본체 체력 100을 소모함. 피해량 +80% (이 효과로 자신의 체력이 1 미만으로 감소하지 않음)\n[DefeatDuel] 아래 효과 적용\n- [Paralysis] 2 얻음\n- 피해량이 80%만큼 감소함\n- 이 스킬로 대상이 흐트러지지 않음\n- 대상의 [Burst] 효과를 발동시키지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960504].levelList[level=1].desc
   EN: At 10+ [Charge] Count, consume 10 [Charge] Count to gain Clash Power +5 and deal +100% damage\nAt less than 10 [Charge] Count, consume 100 Core HP. Deal +80% damage (This unit's HP cannot drop below 1 due to this Skill's effect)\n\n[DefeatDuel] Gain the following effects:\n- Gain 2 [Paralysis]\n- Deal -80% damage\n- This Skill cannot Stagger the target\n- Does not activate [Burst] on target
   PL: przy 10+ Licznikach [Charge], zużywa 10 Liczników [Charge], by zyskać Moc Starcia +5 i zadać +100% obrażeń\nprzy mniej niż 10 Licznikach [Charge], zużywa 100 HP Core. zadaje +80% obrażeń (HP tej jednostki nie może spaść poniżej 1 z powodu efektu tej Umiejętności)\n\n[DefeatDuel] zyskuje następujące efekty:\n- zyskuje 2 [Paralysis]\n- zadaje o 80% mniej obrażeń\n- ta Umiejętność nie Przełamuje celu\n- nie uruchamia [Burst] celu

389. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있으며, 이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n[DefeatDuel]\n- [Reduction] 2, [Paralysis] 1 얻음\n- 피해량이 90%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n가장 많이 가지고 있는 포탈 효과만큼 합 위력 증가[TabExplain]\n자신이 가지고 있는 포탈 효과만큼 피해량 +10%
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=960507].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed; cannot be Staggered before using this Skill\n[DefeatDuel]\n- Gain 2 [Reduction] and 1 [Paralysis]\n- Deal -90% damage and damage dealt by this Skill cannot Stagger the target\nGain Clash Power +1 for every most-owned Dimension effect on self\nDeal +10% damage for every Dimension effect on self
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości; nie może być Przełamana przed użyciem tej Umiejętności\n[DefeatDuel]\n- zyskuje 2 [Reduction] i 1 [Paralysis]\n- zadaje o 90% mniej obrażeń, a te obrażenia nie Przełamują celu\nzyskuje Moc Starcia +1 za każdy posiadany najliczniejszy efekt Wymiaru\nzadaje +10% obrażeń za każdy efekt Wymiaru tej jednostki

390. [AI · desc] 이번 전투에서 사망한 수감자 1명당, 최종 위력 +1\n[WhenUse] 대상의 부정적인 효과 2개당, 최종 위력 +1 (최대 3)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961002].levelList[level=1].desc ; dataList[id=961003].levelList[level=1].desc
   EN: Final Power +1 for every Sinner defeated in this Encounter\n[WhenUse] Final Power +1 for every 2 types of negative effects on target (max 3)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: Moc Końcowa +1 za każdego Grzesznika pokonanego w tej walce\n[WhenUse] Moc Końcowa +1 za każde 2 rodzaje negatywnych efektów celu (maks. 3)\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

391. [AI · name] 구속
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961003].levelList[level=1].name
   EN: Captivity
   PL: Więzy

392. [AI · desc] [PrepareSinRose]이 없는 대상 우선 공격\n이번 전투에서 사망한 수감자 1명당, 최종 위력 +1\n[WhenUse] 대상의 부정적인 효과 2개당, 최종 위력 +1 (최대 3)\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961004].levelList[level=1].desc
   EN: Prioritizes targets that do not have [PrepareSinRose]\nFinal Power +1 for every Sinner defeated in this Encounter\n[WhenUse] Final Power +1 for every 2 types of negative effects on target (max 3)\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cele bez [PrepareSinRose]\nMoc Końcowa +1 za każdego Grzesznika pokonanego w tej walce\n[WhenUse] Moc Końcowa +1 za każde 2 rodzaje negatywnych efektów celu (maks. 3)\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

393. [AI · desc] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 회복
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961201].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=961201].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=961201].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Lower user’s Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] obniża swój Próg Przełamania o 50% zadanych obrażeń

394. [AI · name] 넘치는 우울
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961501].levelList[level=1].name
   EN: Overflowing Gloom
   PL: Rozlewająca się Przygnębienie

395. [AI · name] 차오르는 우울
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961502].levelList[level=1].name
   EN: Rising Gloom
   PL: Nabierająca Przygnębienie

396. [AI · name] 감싼 우울
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961503].levelList[level=1].name
   EN: Embracing Gloom
   PL: Osłaniająca Przygnębienie

397. [AI · desc] [TimeRental_Re]당 기본 위력 +1\n[DefeatDuel]\n- 자신의 [Charge] 횟수 3 소모\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=961803].levelList[level=1].desc
   EN: Base Power +1 for every [TimeRental_Re]\n\n[DefeatDuel]\n- Consume 3 [Charge] Count\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: Moc Bazowa +1 za każdy [TimeRental_Re]\n\n[DefeatDuel]\n- zużywa 3 Liczniki [Charge]\n- zadaje o 80% mniej obrażeń\n- te obrażenia nie Przełamują celu

398. [AI · desc] [DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962004].levelList[level=1].desc
   EN: [DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

399. [AI · desc] 대상의 [Burst]이 5이상이면, 피해량 +100%\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962005].levelList[level=1].desc
   EN: If target has 5+ [Burst], deal +100% damage\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: jeżeli cel ma 5+ [Burst], zadaje +100% obrażeń\n[DefeatDuel] zadaje o 80% mniej obrażeń, a te obrażenia nie Przełamują celu

400. [AI · desc] [WhenUse] 대상에게 [WrappedCurseTagRe] 3 부여\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Burst]을 발동 시키지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962201].levelList[level=1].desc
   EN: [WhenUse] Inflict 3 [WrappedCurseTagRe] on target\n\n[DefeatDuel]\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Burst] on target
   PL: [WhenUse] nakłada 3 [WrappedCurseTagRe] na cel\n\n[DefeatDuel]\n- te obrażenia nie Przełamują celu\n- nie uruchamia [Burst] celu

401. [AI · desc] [WhenUse] 가지고 있는 [ReattachedCurseTag_Re]이 10개 이상이면, 코인 위력 -1\n[WhenUse] 대상의 [WrappedCurseTagRe]이 3 이상이면, 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 최종 위력 -10, 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Burst]을 발동 시키지 않음\n[EndBattle] [ReattachedCurseTag_Re] 전부 소멸
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962203].levelList[level=1].desc ; dataList[id=962206].levelList[level=1].desc
   EN: [WhenUse] At 10+ [ReattachedCurseTag_Re], Coin Power -1\n[WhenUse] If target has 3+ [WrappedCurseTagRe], convert all Coins on this Skill into [SuperCoin]s\n\n[DefeatDuel]\n- Final Power -10, deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Burst] on target\n[EndBattle] All [ReattachedCurseTag_Re] expires
   PL: [WhenUse] przy 10+ [ReattachedCurseTag_Re], Moc Monet -1\n[WhenUse] jeżeli cel ma 3+ [WrappedCurseTagRe], zamienia wszystkie Monety tej Umiejętności w [SuperCoin]y\n\n[DefeatDuel]\n- Moc Końcowa -10, zadaje o 80% mniej obrażeń\n- te obrażenia nie Przełamują celu\n- nie uruchamia [Burst] celu\n[EndBattle] wszystkie [ReattachedCurseTag_Re] wygasają

402. [AI · desc] [AccumulatedPast] 50당 피해량 +10%\n[WhenUse] 자신의 [AccumulatedPast]가 홀수이면, 이 스킬의 피해량 +30%\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962301].levelList[level=1].desc
   EN: Deal +10% damage for every 50 [AccumulatedPast] on self\n[WhenUse] If this unit's [AccumulatedPast] is an odd number, this Skill deals +30% damage\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: zadaje +10% obrażeń za każde 50 [AccumulatedPast] tej jednostki\n[WhenUse] jeżeli [AccumulatedPast] tej jednostki jest liczbą nieparzystą, ta Umiejętność zadaje +30% obrażeń\n[DefeatDuel] te obrażenia nie Przełamują celu

403. [AI · desc] [OnSucceedAttack] 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962303].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 50% zadanych obrażeń

404. [AI · desc] [OnSucceedAttack] 자신의 [Breath]만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962304].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold equal to [Breath] on self
   PL: [OnSucceedAttack] podnosi swój Próg Przełamania równy [Breath]

405. [AI · desc] [WhenUse] 모든 부위에 [Breath] 3, [Breath] 횟수 3을 얻음\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962304].levelList[level=1].desc
   EN: [WhenUse] All Parts gain 3 [Breath] and +3 [Breath] Count\n\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] wszystkie Części zyskują 3 [Breath] i +3 Licznik [Breath]\n\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- te obrażenia nie Przełamują celu

406. [AI · desc] [OnSucceedAttack] 자신의 [Breath]이 5이상이면, 피해량의 50%만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962305].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] At 5+ [Breath], raise Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttack] przy 5+ [Breath], podnosi Próg Przełamania o 50% zadanych obrażeń

407. [AI · desc] 자신의 [Breath]이 7이상이면, 코인 위력 +1\n[DefeatDuel]\n- 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962305].levelList[level=1].desc
   EN: At 7+ [Breath], Coin Power +1\n\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target
   PL: przy 7+ [Breath], Moc Monet +1\n\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- te obrażenia nie Przełamują celu

408. [AI · desc] [WhenUse] 대상의 [Burst]과 [Sinking]의 합 3당 최종 위력 +1 (최대 2)\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962401].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 3 ([Burst] + [Sinking]) on target (max 2)\n\n[DefeatDuel]\n- Damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Końcowa +1 za każde 3 (suma [Burst] + [Sinking]) celu (maks. 2)\n\n[DefeatDuel]\n- te obrażenia nie Przełamują celu

409. [AI · desc] 낡은 우산당 피해량 +25%\n[WhenUse] 살아있는 낡은 우산당 합 위력 +2\n[DefeatDuel]\n- 최종 위력 -10, 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Burst]과 [Sinking]을 발동 시키지 않음\n[EndBattle] 낡은 우산 모두 소멸\n[EndBattle] 1턴에 얻은 [WaveFoxUmbrella]만큼 [WaveFoxUmbrella]을 얻음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962405].levelList[level=1].desc
   EN: Deal +25% damage for every Old Umbrella\n[WhenUse] Clash Power +2 for every surviving Old Umbrella\n\n[DefeatDuel]\n- Final Power -10, deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Burst] and [Sinking] on target\n\n[EndBattle] All Old Umbrella expires\n[EndBattle] Gain [WaveFoxUmbrella] equal to the [WaveFoxUmbrella] Stack gained in the first turn
   PL: zadaje +25% obrażeń za każdy Stary Parasol\n[WhenUse] Moc Starcia +2 za każdy żywy Stary Parasol\n\n[DefeatDuel]\n- Moc Końcowa -10, zadaje o 80% mniej obrażeń\n- te obrażenia nie Przełamują celu\n- nie uruchamia [Burst] i [Sinking] celu\n\n[EndBattle] wszystkie Stare Parasole wygasają\n[EndBattle] zyskuje [WaveFoxUmbrella] w liczbie Stosów [WaveFoxUmbrella] zyskanych w pierwszej turze

410. [AI · desc] 합 진행 시 살아있는 낡은 우산당 합 위력 +2\n낡은 우산당 피해량 +25%\n[DefeatDuel]\n- 최종 위력 -10, 피해량 -80%\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Burst]과 [Sinking]을 발동 시키지 않음
   źródło: Skills_Abnormality_Refraction2_bokgak.json :: dataList[id=962409].levelList[level=1].desc
   EN: In a Clash, Clash Power +2 for every surviving Old Umbrella\nDeal +25% damage for every Old Umbrella\n\n[DefeatDuel]\n- Final Power -10, deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Burst] and [Sinking] on target
   PL: w Starciu, Moc Starcia +2 za każdy żywy Stary Parasol\nzadaje +25% obrażeń za każdy Stary Parasol\n\n[DefeatDuel]\n- Moc Końcowa -10, zadaje o 80% mniej obrażeń\n- te obrażenia nie Przełamują celu\n- nie uruchamia [Burst] i [Sinking] celu

411. [AI · desc] [CantDuel][CantChangeTarget]\n대상의 피해를 자신이 받음. 다음 턴에 흐트러짐.\n[AaCePcBa]이 없는 무작위 적에게 다음 턴에 표식 부여.\n[EndBattle] 모든 촛불 체력 최대치까지 회복
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857101].levelList[level=1].desc
   EN: [CantDuel][CantChangeTarget]\nTake damage in the target's place. Get staggered next turn.\nInflict Marked on a random enemy without [AaCePcBa].\n[EndBattle] All Candles heal to Max HP
   PL: [CantDuel][CantChangeTarget]\nprzyjmuje obrażenia w miejsce celu. w następnej turze przechodzi w Przełamanie.\nnakłada Oznaczone na losowego wroga bez [AaCePcBa] w następnej turze.\n[EndBattle] leczy wszystkie Świece do Maks. HP

412. [AI · desc] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상 입힘
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 10% zadanych obrażeń

413. [AI · desc] [EndSkill] 이 피해로 흐트러짐 상태가 된 적에게 [Combustion] 10 부여.
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [EndSkill] Inflict 10 [Combustion] against targets that have been Staggered by this
   PL: [EndSkill] nakłada 10 [Combustion] celom Przełamanym przez tę Umiejętność.

414. [AI · name] 홍염살
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=857705].levelList[level=1].name
   EN: Ardor Blossom Star
   PL: Gwiazda Płomiennego Kwiatu

415. [AI · desc] [OnSucceedAttackHead] 20만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858505].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Raise Stagger Threshold by 20
   PL: [OnSucceedAttackHead] podnosi Próg Przełamania o 20

416. [AI · desc] [OnSucceedAttackHead] 30만큼 흐트러짐 손상
   źródło: Skills_Abnormality_Refraction3.json :: dataList[id=858506].levelList[level=1].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttackHead] Raise Stagger Threshold by 30
   PL: [OnSucceedAttackHead] podnosi Próg Przełamania o 30

417. [AI · desc] 이 코인에는 서브 타겟만 피해를 입음\n- 첫번째 코인에서 대상이 흐트러짐 상태가 아니거나 처치하지 못했다면, 서브 타겟 중 무작위 1명이 피해를 입음
   źródło: Skills_Abnormality_Refraction5.json :: dataList[id=863003].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: This Coin deals damage only against the sub-targets\n- If the first Coin failed to kill the ally or if the target wasn't Staggered, 1 random sub-target takes damage
   PL: ta Moneta zadaje obrażenia tylko celom drugorzędnym\n- jeżeli po pierwszej Monecie cel nie jest Przełamany albo nie został zabity, obrażenia przyjmuje 1 losowy cel drugorzędny

418. [AI · desc] [WhenUse] 자신의 [Breath] 위력 8당 최종 위력 +1 (최대 5)\n[WhenUse] 자신의 [Breath] 횟수 8당 코인 위력 +1 (최대 5)\n[DefeatDuel] 피해량이 75%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [Breath] 위력과 [Breath] 횟수가 절반으로 감소
   źródło: Skills_Abnormality_Refraction5.json :: dataList[id=863213].levelList[level=1].desc
   EN: [WhenUse] Final Power +1 for every 8 [Breath] Potency on self (max 5)\n[WhenUse] Coin Power +1 for every 8 [Breath] Count on self (max 5)\n[DefeatDuel] Deal -75% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] Halve [Breath] Potency and Count on self
   PL: [WhenUse] Moc Końcowa +1 za każde 8 Siły [Breath] (maks. 5)\n[WhenUse] Moc Monet +1 za każde 8 Liczników [Breath] (maks. 5)\n[DefeatDuel] zadaje o 75% mniej obrażeń, a te obrażenia nie Przełamują celu\n[EndSkill] zmniejsza Siłę i Licznik [Breath] o połowę

419. [AI · desc] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n- 합 위력 +5 (<color=#ff6000><mark=#ff000040><b><u>자신의 [KarmaOfIndexRien] 8당 1씩 감소, 최소 0</u></b></mark></color>)\n[WhenUse] 정신력이 0 이상이면, 망 1개 생성\n- 피해량이 20%만큼 증가하고 최종 위력 +3\n[WinDuel] \n- [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 3, [Binding] 1, [Vulnerable] 1 부여\n[DefeatDuel]\n- [AttackDmgDown] 4, [Paralysis] 9 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 20만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955110].levelList[level=1].desc
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 3 [Breath] and +3 [Breath] Count\n- Clash Power +5 (<color=#ff6000><mark=#ff000040><b><u>Clash Power gained is reduced by 1 for every 8 [KarmaOfIndexRien] on self, down to 0</u></b></mark></color>)\n[WhenUse] At 0+ SP, generate 1 Mang\n- Deal +20% damage; Final Power +3\n[WinDuel]\n- Gain 3 [Breath] and +3 [Breath] Count\n- Attack End: Inflict 3 [Laceration], 1 [Binding], and 1 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Gain 4 [AttackDmgDown] and 9 [Paralysis]\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 20 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>ta Umiejętność nie aktywuje Umiejętności obronnych celu</u></b></mark></color>\nmoże przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- zyskuje 3 [Breath] i zwiększa Licznik [Breath] o 3\n- Moc Starcia +5 (<color=#ff6000><mark=#ff000040><b><u>maleje o 1 za każde 8 [KarmaOfIndexRien] na tej jednostce, do minimum 0</u></b></mark></color>)\n[WhenUse] przy Poczytalności 0 lub wyższej, tworzy 1 Mang\n- zadaje +20% obrażeń; Moc Końcowa +3\n[WinDuel]\n- zyskuje 3 [Breath] i zwiększa Licznik [Breath] o 3\n- po zakończeniu ataku nakłada na wszystkie trafione cele, w następnej turze, 3 [Laceration], 1 [Binding] i 1 [Vulnerable]\n[DefeatDuel]\n- zyskuje 4 [AttackDmgDown] i 9 [Paralysis]\n- obrażenia z tej Umiejętności nie Przełamują celu; przy trafieniu nie aktywuje [Sinking] na celu\n[EndSkill] jeżeli ta Umiejętność utworzyła Mang, traci 20 Poczytalności\n[EndSkill] kończy tę turę

420. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 타격 스킬이 아니면</u></b></mark></color>, 코인 위력 +2, 피해량 +50%\n- 타격 스킬에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중시 대상의 [Sinking] 효과가 발동하지 않음\n\n타격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 타격 무기일 경우, 피해량 +60%\n- 타격 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 25만큼 흐트러짐 피해\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955207].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Blunt Skill</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Blunt Skill:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nBlunt weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Blunt weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Blunt weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Blunt weapons deal +60% damage\n- Non-Blunt weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Raise target's Stagger Threshold by 25\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli ta jednostka ma [BlackNightmare]:\n- wszystkie monety zmieniają się w [SuperCoin]y\n- <color=#ff6000><mark=#ff000040><b><u>gdy toczy Starcie z Umiejętnością inną niż Uderzenie</u></b></mark></color>, Moc Monet +2 i zadaje +50% obrażeń\n- przy przegranej Starcia z Umiejętnością Uderzenia:\n  - Moc Monet -2 i zadaje -50% obrażeń\n  - obrażenia z tej Umiejętności nie Przełamują celu; przy trafieniu nie aktywuje [Sinking] na celu\n\nbroń Uderzenia pojawia się częściej\n- przy 75+ [KarmaOfIndexRien_2Phase], broń Uderzenia pojawia się rzadziej\n- przy 150+ [KarmaOfIndexRien_2Phase], broń Uderzenia pojawia się jeszcze rzadziej\nefekty zależą od typu ataku używanej broni\n- broń Uderzenia zadaje +60% obrażeń\n- broń innego typu zadaje -30% obrażeń\n[WhenUse] zyskuje 3 [Breath] i zwiększa Licznik [Breath] o 2\n[WinDuel] podnosi Próg Przełamania celu o 25\n- przy 150+ [KarmaOfIndexRien_2Phase], ten efekt nie aktywuje się

421. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 관통 스킬이 아니면</u></b></mark></color>, 코인 위력 +2, 피해량 +50%\n- 관통 스킬에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중시 대상의 [Sinking] 효과가 발동하지 않음\n\n관통 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 관통 무기일 경우, 피해량 +60%\n- 관통 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 다음 턴에 [AttackDmgUp] 2 얻음\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955208].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Pierce Skill</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Pierce Skill:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nPierce weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Pierce weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Pierce weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Pierce weapons deal +60% damage\n- Non-Pierce weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Gain 2 [AttackDmgUp] next turn\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli ta jednostka ma [BlackNightmare]:\n- wszystkie monety zmieniają się w [SuperCoin]y\n- <color=#ff6000><mark=#ff000040><b><u>gdy toczy Starcie z Umiejętnością inną niż Przebicie</u></b></mark></color>, Moc Monet +2 i zadaje +50% obrażeń\n- przy przegranej Starcia z Umiejętnością Przebicia:\n  - Moc Monet -2 i zadaje -50% obrażeń\n  - obrażenia z tej Umiejętności nie Przełamują celu; przy trafieniu nie aktywuje [Sinking] na celu\n\nbroń Przebicia pojawia się częściej\n- przy 75+ [KarmaOfIndexRien_2Phase], broń Przebicia pojawia się rzadziej\n- przy 150+ [KarmaOfIndexRien_2Phase], broń Przebicia pojawia się jeszcze rzadziej\nefekty zależą od typu ataku używanej broni\n- broń Przebicia zadaje +60% obrażeń\n- broń innego typu zadaje -30% obrażeń\n[WhenUse] zyskuje 3 [Breath] i zwiększa Licznik [Breath] o 2\n[WinDuel] zyskuje 2 [AttackDmgUp] w następnej turze\n- przy 150+ [KarmaOfIndexRien_2Phase], ten efekt nie aktywuje się

422. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[BlackNightmare]이 있으면,\n- 모든 코인이 [SuperCoin]으로 변경됨\n- <color=#ff6000><mark=#ff000040><b><u>합을 지정한 대상이 참격 스킬이 아니면,</u></b></mark></color> 코인 위력 +2, 피해량 +50%\n- 참격 스킬에게 합 패배 시, 코인 위력 -2, 피해량 -50%, 이 스킬의 피해로 대상이 흐트러지지 않고 적중시 대상의 [Sinking] 효과가 발동하지 않음\n\n참격 무기가 더욱 자주 등장\n- [KarmaOfIndexRien_2Phase]가 75 이상이면, 등장 확률 감소\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 등장 확률 추가로 감소\n사용하는 무기의 공격 유형에 따라 효과 적용\n- 참격 무기일 경우, 피해량 +60%\n- 참격 무기가 아닐 경우, 피해량 -30%\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[WinDuel] 최종 위력 +3\n- [KarmaOfIndexRien_2Phase]가 150 이상이면, 발동하지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955209].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nIf this unit has [BlackNightmare]:\n- Convert all Coins to [SuperCoin]s\n- <color=#ff6000><mark=#ff000040><b><u>When clashing against a non-Slash Skill</u></b></mark></color>, Coin Power +2 and deal +50% damage\n- On Clash Lose against a Slash Skill:\n  - Coin Power -2 and deal -50% damage\n  - Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n\nSlash weapons appear more frequently\n- At 75+ [KarmaOfIndexRien_2Phase], Slash weapons appear less frequently\n- At 150+ [KarmaOfIndexRien_2Phase], Slash weapons appear even less frequently\nThe following effects activate depending on the weapon's Attack Type\n- Slash weapons deal +60% damage\n- Non-Slash weapons deal -30% damage\n[WhenUse] Gain 3 [Breath] and +2 [Breath] Count\n[WinDuel] Final Power +3\n- At 150+ [KarmaOfIndexRien_2Phase], this effect does not activate
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\njeżeli ta jednostka ma [BlackNightmare]:\n- wszystkie monety zmieniają się w [SuperCoin]y\n- <color=#ff6000><mark=#ff000040><b><u>gdy toczy Starcie z Umiejętnością inną niż Ścięcie</u></b></mark></color>, Moc Monet +2 i zadaje +50% obrażeń\n- przy przegranej Starcia z Umiejętnością Ścięcia:\n  - Moc Monet -2 i zadaje -50% obrażeń\n  - obrażenia z tej Umiejętności nie Przełamują celu; przy trafieniu nie aktywuje [Sinking] na celu\n\nbroń Ścięcia pojawia się częściej\n- przy 75+ [KarmaOfIndexRien_2Phase], broń Ścięcia pojawia się rzadziej\n- przy 150+ [KarmaOfIndexRien_2Phase], broń Ścięcia pojawia się jeszcze rzadziej\nefekty zależą od typu ataku używanej broni\n- broń Ścięcia zadaje +60% obrażeń\n- broń innego typu zadaje -30% obrażeń\n[WhenUse] zyskuje 3 [Breath] i zwiększa Licznik [Breath] o 2\n[WinDuel] Moc Końcowa +3\n- przy 150+ [KarmaOfIndexRien_2Phase], ten efekt nie aktywuje się

423. [AI · desc] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 6 얻음, 자신의 [Breath] 횟수 6 증가\n- 합 위력 +10 (<color=#ff6000><mark=#ff000040><b><u>자신의 [KarmaOfIndexRien_2Phase] 8당 1씩 감소</u></b></mark></color>)\n[WhenUse] 정신력이 0 이상이면, 망 2개 생성\n- 피해량이 40%만큼 증가하고 최종 위력 +5\n[WinDuel]\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 4, [Binding] 2, [Vulnerable] 2 부여\n[DefeatDuel]\n- [AttackDmgDown] 6, [Paralysis] 9 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중시 대상의 [Sinking] 효과가 발동하지 않음\n[EndSkill] 망을 생성했으면, 정신력 25만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955210].levelList[level=1].desc
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 6 [Breath] and +6 [Breath] Count\n- Clash Power +10 (<color=#ff6000><mark=#ff000040><b><u>Clash Power gained is reduced by 1 for every 8 [KarmaOfIndexRien_2Phase] on self</u></b></mark></color>)\n[WhenUse] At 0+ SP, generate 2 Mangs\n- Deal +40% damage; Final Power +5\n[WinDuel]\n- Attack End: Inflict 4 [Laceration], 2 [Binding], and 2 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Gain 6 [AttackDmgDown] and 9 [Paralysis]\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 25 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>ta Umiejętność nie aktywuje Umiejętności obronnych celu</u></b></mark></color>\nmoże przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- zyskuje 6 [Breath] i zwiększa Licznik [Breath] o 6\n- Moc Starcia +10 (<color=#ff6000><mark=#ff000040><b><u>maleje o 1 za każde 8 [KarmaOfIndexRien_2Phase] na tej jednostce</u></b></mark></color>)\n[WhenUse] przy Poczytalności 0 lub wyższej, tworzy 2 Mangi\n- zadaje +40% obrażeń; Moc Końcowa +5\n[WinDuel]\n- po zakończeniu ataku nakłada na wszystkie trafione cele, w następnej turze, 4 [Laceration], 2 [Binding] i 2 [Vulnerable]\n[DefeatDuel]\n- zyskuje 6 [AttackDmgDown] i 9 [Paralysis]\n- obrażenia z tej Umiejętności nie Przełamują celu; przy trafieniu nie aktywuje [Sinking] na celu\n[EndSkill] jeżeli ta Umiejętność utworzyła Mang, traci 25 Poczytalności\n[EndSkill] kończy tę turę

424. [AI · desc] [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>이 스킬은 대상의 수비 스킬을 발동시키지 않음</u></b></mark></color>\n속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- [Breath] 9 얻음, 자신의 [Breath] 횟수 9 증가\n- 합 위력 +15 (자신의 [KarmaOfIndexRien_2Phase] 8당 1씩 감소)\n[WhenUse] 정신력이 0 이상이면, 망 3개 생성\n- 피해량이 60%만큼 증가하고 최종 위력 +8\n[WinDuel]\n- 공격 종료 시 공격이 적중한 모든 대상에게 다음 턴에 [Laceration] 5, [Binding] 3, [Vulnerable] 3 부여\n[DefeatDuel]\n- [AttackDmgDown] 8, [Paralysis] 9 얻음\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중시 대상의 [Sinking] 효과가 발동하지 않음  \n[EndSkill] 망을 생성했으면, 정신력 30만큼 감소\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955211].levelList[level=1].desc
   EN: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>This Skill does not trigger the target's Defense Skills</u></b></mark></color>\nCan Clash with this Skill regardless of Speed\n[WhenUse]\n- Gain 9 [Breath] and +9 [Breath] Count\n- Clash Power +15 (Clash Power gained is reduced by 1 for every 8 [KarmaOfIndexRien_2Phase] on self)\n[WhenUse] At 0+ SP, generate 3 Mangs\n- Deal +60% damage; Final Power +8\n[WinDuel]\n- Attack End: Inflict 5 [Laceration], 3 [Binding], and 3 [Vulnerable] next turn to all targets this unit hit\n[DefeatDuel]\n- Gain 8 [AttackDmgDown] and 9 [Paralysis]\n- Damage dealt by this Skill cannot Stagger the target; On Hit, does not activate [Sinking] on target\n[EndSkill] If this Skill generated Mang, lose 30 SP\n[EndSkill] End this turn
   PL: [WideAreaRampage]\n<color=#ff6000><mark=#ff000040><b><u>ta Umiejętność nie aktywuje Umiejętności obronnych celu</u></b></mark></color>\nmoże przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- zyskuje 9 [Breath] i zwiększa Licznik [Breath] o 9\n- Moc Starcia +15 (maleje o 1 za każde 8 [KarmaOfIndexRien_2Phase] na tej jednostce)\n[WhenUse] przy Poczytalności 0 lub wyższej, tworzy 3 Mangi\n- zadaje +60% obrażeń; Moc Końcowa +8\n[WinDuel]\n- po zakończeniu ataku nakłada na wszystkie trafione cele, w następnej turze, 5 [Laceration], 3 [Binding] i 3 [Vulnerable]\n[DefeatDuel]\n- zyskuje 8 [AttackDmgDown] i 9 [Paralysis]\n- obrażenia z tej Umiejętności nie Przełamują celu; przy trafieniu nie aktywuje [Sinking] na celu\n[EndSkill] jeżeli ta Umiejętność utworzyła Mang, traci 30 Poczytalności\n[EndSkill] kończy tę turę

425. [AI · desc] [OnSucceedAttack] <color=#ff6000><mark=#ff000040><b><u>흐트러짐 상태로 만들고 다음 턴에 [LivingSpecimenTheRings]으로 만듦</u></b></mark></color>
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955401].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack]\n<color=#ff6000><mark=#ff000040><b><u>Stagger target and turn target into [LivingSpecimenTheRings] next turn</u></b></mark></color>
   PL: [OnSucceedAttack]\n<color=#ff6000><mark=#ff000040><b><u>przełamuje cel i w następnej turze zamienia go w [LivingSpecimenTheRings]</u></b></mark></color>

426. [AI · desc] 이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 피해량이 90%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [MineTheRings] 소멸
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955404].levelList[level=1].desc
   EN: During the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: Heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -90% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] [MineTheRings] expires
   PL: w turze, w której ta jednostka ma wyposażoną tę Umiejętność, zyskuje 1 [PlusCoinValueDown] i 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>przy trafieniu Umiejętnością ataku</u></b></mark></color> (1 raz na Umiejętność; maks. 3 razy na turę)\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\nza każdego celu zabitego tą Umiejętnością przywraca 15 Poczytalności\n[StartBattle] zyskuje 4 [Protection]\n[WhenUse] zadaje +3% obrażeń za każde 6 ([Laceration] na głównym celu + [Laceration] na celu drugorzędnym) (maks. 30%)\n[DefeatDuel] zadaje o 90% mniej obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] [MineTheRings] wygasa

427. [AI · desc] 이 스킬을 장착한 턴에 <color=#ff6000><mark=#ff000040><b><u>공격 스킬로 피격 시</u></b></mark></color>, [PlusCoinValueDown] 1, [ResultReduction] 1 얻음 (스킬당 1회. 턴당 최대 3회)\n이 스킬을 사용하기 전까지 흐트러짐 상태가 되지 않음\n이 스킬로 처치한 대상 하나당 정신력 15 회복\n[StartBattle] [Protection] 4 얻음\n[WhenUse] 메인 타겟과 서브 타겟의 [Laceration]의 합 6당, 피해량 +3% (최대 30%)\n[DefeatDuel] 피해량이 90%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [BoneBladeTheRings] 소멸
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955505].levelList[level=1].desc
   EN: During the turn this unit has this Skill equipped, gain 1 [PlusCoinValueDown] and 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>when hit by Attack Skills</u></b></mark></color> (once per Skill; max 3 times per turn)\nCannot be Staggered before using this Skill\nOn Kill with this Skill: Heal 15 SP for every target killed\n[StartBattle] Gain 4 [Protection]\n[WhenUse] Deal +3% damage for every 6 ([Laceration] on main target + [Laceration] on sub-target) (max 30%)\n[DefeatDuel] Deal -90% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] [BoneBladeTheRings] expires
   PL: w turze, w której ta jednostka ma wyposażoną tę Umiejętność, zyskuje 1 [PlusCoinValueDown] i 1 [ResultReduction] <color=#ff6000><mark=#ff000040><b><u>przy trafieniu Umiejętnością ataku</u></b></mark></color> (1 raz na Umiejętność; maks. 3 razy na turę)\nnie przechodzi w Przełamanie przed użyciem tej Umiejętności\nza każdego celu zabitego tą Umiejętnością przywraca 15 Poczytalności\n[StartBattle] zyskuje 4 [Protection]\n[WhenUse] zadaje +3% obrażeń za każde 6 ([Laceration] na głównym celu + [Laceration] na celu drugorzędnym) (maks. 30%)\n[DefeatDuel] zadaje o 90% mniej obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[EndSkill] [BoneBladeTheRings] wygasa

428. [AI · desc] 이번 전투에서 사망한 아군 1명당, 최종 위력 +1, 피해량 +5%\n[DefeatDuel] 기본 위력 7 감소\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955602].levelList[level=1].desc
   EN: Final Power +1 and deal +5% damage for every ally defeated in this Encounter\n[DefeatDuel] Base Power -7\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Moc Końcowa +1 i zadaje +5% obrażeń za każdego pokonanego sojusznika w tej walce\n[DefeatDuel] Moc Bazowa -7\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

429. [AI · desc] 이번 전투에서 사망한 아군 1명당, 최종 위력 +1, 피해량 +10%\n[DefeatDuel] 기본 위력 8 감소\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955603].levelList[level=1].desc
   EN: Final Power +1 and deal +10% damage for every ally defeated in this Encounter\n[DefeatDuel] Base Power -8\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Moc Końcowa +1 i zadaje +10% obrażeń za każdego pokonanego sojusznika w tej walce\n[DefeatDuel] Moc Bazowa -8\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

430. [AI · desc] 이번 전투에서 사망한 아군 1명당, 최종 위력 +1, 피해량 +5%\n[DefeatDuel] 기본 위력 10 감소\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955604].levelList[level=1].desc
   EN: Final Power +1 and deal +5% damage for every ally defeated in this Encounter\n[DefeatDuel] Base Power -10\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Moc Końcowa +1 i zadaje +5% obrażeń za każdego pokonanego sojusznika w tej walce\n[DefeatDuel] Moc Bazowa -10\n[DefeatDuel] obrażenia z tej Umiejętności nie Przełamują celu

431. [AI · name] 난 가위를 낼게, 너는?
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955605].levelList[level=1].name
   EN: I'll Go fer Scissors. How 'Bout You?
   PL: Ja pokażę nożyce, a ty?

432. [AI · desc] 이 스킬은 수비 스킬을 발동시키지 않고, 속도와 상관없이 합을 할 수 있음\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>수비 스킬을 장착한 대상에게는 피해량 -90%</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>[StartDuel] 최종 위력 +20</u></b></mark></color>\n[WinDuel] 피해량 +100%\n[DefeatDuel] 피해량이 90%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[DefeatDuel] 다음 턴에 모든 부위가 흐트러짐 상태가 됨\n[EndSkill] 이번 턴 종료
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=955607].levelList[level=1].desc
   EN: This Skill does not trigger Defense Skills, and can be Clashed with regardless of Speed\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>Deal -90% damage against targets that have equipped Defense Skills</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>[StartDuel] Final Power +20</u></b></mark></color>\n[WinDuel] Deal +100% damage\n[DefeatDuel] Deal -90% damage and damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] All Parts become Staggered next turn\n[EndSkill] End this turn
   PL: ta Umiejętność nie aktywuje Umiejętności obronnych i można ją przeprowadzić w Starcie niezależnie od Szybkości\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>zadaje o 90% mniej obrażeń celom z wyposażoną Umiejętnością obronną</u></b></mark></color>\n<color=#ff6000><mark=#ff000040><b><u>[StartDuel] Moc Końcowa +20</u></b></mark></color>\n[WinDuel] zadaje +100% obrażeń\n[DefeatDuel] zadaje o 90% mniej obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu\n[DefeatDuel] w następnej turze wszystkie Części przechodzą w Przełamanie\n[EndSkill] kończy tę turę

433. [AI · desc] 속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 대상의 [Combustion] 6당 합 위력 +1 (최대 6)\n- 체력이 66%/33% 미만이면, 두 번째/모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 이 스킬의 공격 종료시까지 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956704].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- Clash Power +1 for every 6 [Combustion] on target (max 6)\n- At less than 66% HP, convert the second Coin into [SuperCoin]\n- At less than 33% HP, convert all Coins into [SuperCoin]s\n[DefeatDuel] Target cannot be Staggered until this Skill's Attack End
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- Moc Starcia +1 za każde 6 [Combustion] na celu (maks. 6)\n- przy poniżej 66% HP druga moneta zmienia się w [SuperCoin]\n- przy poniżej 33% HP wszystkie monety zmieniają się w [SuperCoin]y\n[DefeatDuel] do końca Ataku tą Umiejętnością cel nie może być Przełamany

434. [AI · desc] 속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 메인 타겟의 [Combustion] 6당 합 위력 +1 (최대 6)\n- <color=#ff6000><mark=#ff000040><b><u>피해량 +([StackPastActivate] x 2)%</u></b></mark></color> (최대 60%)\n- 체력이 66%/33% 미만이면, 두 번째/모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 이 스킬의 공격 종료시까지 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956705].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- Clash Power +1 for every 6 [Combustion] on the main target (max 6)\n- <color=#ff6000><mark=#ff000040><b><u>Deal +([StackPastActivate] x 2)% damage</u></b></mark></color> (max 60%)\n- At less than 66% HP, convert the second Coin into [SuperCoin]\n- At less than 33% HP, convert all Coins into [SuperCoin]s\n[DefeatDuel] Target cannot be Staggered until this Skill's Attack End
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- Moc Starcia +1 za każde 6 [Combustion] na głównym celu (maks. 6)\n- zadaje <color=#ff6000><mark=#ff000040><b><u>+([StackPastActivate] x 2)% obrażeń</u></b></mark></color> (maks. 60%)\n- przy poniżej 66% HP druga moneta zmienia się w [SuperCoin]\n- przy poniżej 33% HP wszystkie monety zmieniają się w [SuperCoin]y\n[DefeatDuel] do końca Ataku tą Umiejętnością cel nie może być Przełamany

435. [AI · desc] 속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 메인 타겟의 [Combustion] 6당 최종 위력 +1 (최대 6)\n- <color=#ff6000><mark=#ff000040><b><u>피해량 +([StackPastActivate] x 4)%</u></b></mark></color> (최대 120%)\n[WinDuel] [StackPastActivate] 5 얻음\n[DefeatDuel]\n- [StackPastActivate] 절반으로 감소 (소수점 버림)\n- [AttackDmgDown] 2, [Paralysis] 4 얻음\n- 이 스킬의 공격 종료시까지 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956706].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- Final Power +1 for every 6 [Combustion] on the main target (max 6)\n- <color=#ff6000><mark=#ff000040><b><u>Deal +([StackPastActivate] x 4)% damage</u></b></mark></color> (max 120%)\n[WinDuel] Gain 5 [StackPastActivate]\n[DefeatDuel]\n- Halve [StackPastActivate] (rounded down)\n- Gain 2 [AttackDmgDown] and 4 [Paralysis] \n- Target cannot be Staggered until this Skill's Attack End
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- Moc Końcowa +1 za każde 6 [Combustion] na głównym celu (maks. 6)\n- zadaje <color=#ff6000><mark=#ff000040><b><u>+([StackPastActivate] x 4)% obrażeń</u></b></mark></color> (maks. 120%)\n[WinDuel] zyskuje 5 [StackPastActivate]\n[DefeatDuel]\n- zmniejsza [StackPastActivate] o połowę (zaokrąglone w dół)\n- zyskuje 2 [AttackDmgDown] i 4 [Paralysis]\n- do końca Ataku tą Umiejętnością cel nie może być Przełamany

436. [AI · desc] 속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 자신의 [Breath] 6당 합 위력 +1, 피해량 +10% (각각 최대 6, 60%)\n- 체력이 66%/33% 미만이면, 두 번째/모든 코인이 [SuperCoin]으로 변경됨\n[BeforeAttack] [Breath] 2 얻음, [Breath] 횟수 2 증가\n[DefeatDuel] 이 스킬의 공격 종료시까지 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956707].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- Clash Power +1 and deal +10% damage for every 6 [Breath] on self (max 6 and 60%, respectively)\n- At less than 66% HP, convert the second Coin into [SuperCoin]\n- At less than 33% HP, convert all Coins into [SuperCoin]s\n[BeforeAttack] Gain 2 [Breath] and +2 [Breath] Count\n[DefeatDuel] Target cannot be Staggered until this Skill's Attack End
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- Moc Starcia +1 i zadaje +10% obrażeń za każde 6 [Breath] na sobie (maks. odpowiednio 6 i 60%)\n- przy poniżej 66% HP druga moneta zmienia się w [SuperCoin]\n- przy poniżej 33% HP wszystkie monety zmieniają się w [SuperCoin]y\n[BeforeAttack] zyskuje 2 [Breath] i zwiększa Licznik [Breath] o 2\n[DefeatDuel] do końca Ataku tą Umiejętnością cel nie może być Przełamany

437. [AI · desc] 속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 자신의 [Breath] 6당 합 위력 +1, 피해량 +10% (각각 최대 6, 60%)\n- <color=#ff6000><mark=#ff000040><b><u>피해량 +([StackPresentActivate] x 2)%</u></b></mark></color> (최대 60%)\n- 체력이 66%/33% 미만이면, 두 번째/모든 코인이 [SuperCoin]으로 변경됨\n[BeforeAttack] [Breath] 3 얻음, [Breath] 횟수 2 증가\n[DefeatDuel] 이 스킬의 공격 종료시까지 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956708].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- Clash Power +1 and deal +10% damage for every 6 [Breath] on self (max 6 and 60%, respectively)\n- <color=#ff6000><mark=#ff000040><b><u>Deal +([StackPresentActivate] x 2)% damage</u></b></mark></color> (max 60%)\n- At less than 66% HP, convert the second Coin into [SuperCoin]\n- At less than 33% HP, convert all Coins into [SuperCoin]s\n[BeforeAttack] Gain 3 [Breath] and +2 [Breath] Count\n[DefeatDuel] Target cannot be Staggered until this Skill's Attack End
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- Moc Starcia +1 i zadaje +10% obrażeń za każde 6 [Breath] na sobie (maks. odpowiednio 6 i 60%)\n- zadaje <color=#ff6000><mark=#ff000040><b><u>+([StackPresentActivate] x 2)% obrażeń</u></b></mark></color> (maks. 60%)\n- przy poniżej 66% HP druga moneta zmienia się w [SuperCoin]\n- przy poniżej 33% HP wszystkie monety zmieniają się w [SuperCoin]y\n[BeforeAttack] zyskuje 3 [Breath] i zwiększa Licznik [Breath] o 2\n[DefeatDuel] do końca Ataku tą Umiejętnością cel nie może być Przełamany

438. [AI · desc] 속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 자신의 [Breath] 6당 최종 위력 +1, 피해량 +20% (각각 최대 6, 120%)\n- [Breath] 4 얻음, [Breath] 횟수 4 증가\n- <color=#ff6000><mark=#ff000040><b><u>피해량 +([StackPresentActivate] x 4)% (최대 120%)</u></b></mark></color>\n[BeforeAttack] 자신의 [Breath] 위력이 20을 초과하면 초과되는 [Breath]을 최대 20까지 소모하여, 피해량 +(소모한 수치 x 5)% (최대 100%)\n- 합 패배 시, 발동하지 않음\n[WinDuel] [StackPresentActivate] 5 얻음\n[DefeatDuel]\n- [StackPresentActivate] 절반으로 감소 (소수점 버림)\n- [AttackDmgDown] 2, [Paralysis] 1 얻음\n- 이 스킬의 공격 종료시까지 대상이 흐트러지지 않음\n[EndSkill] 대상이 사망하였다면, 이 스킬을 체력이 가장 높은 대상에게 재사용 (턴당 1회)\n- 합 패배 시, 발동하지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956709].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- Final Power +1 and deal +20% damage for every 6 [Breath] on self (max 6 and 120%, respectively)\n- Gain 4 [Breath] and +4 [Breath] Count\n- <color=#ff6000><mark=#ff000040><b><u>Deal +([StackPresentActivate] x 4)% damage (max 120%)</u></b></mark></color>\n[BeforeAttack] If this unit has 20+ [Breath] Potency, consume up to 20 surplus [Breath] Potency past 20 to deal +([Breath] consumed x 5)% damage (max 100%)\n- On Clash Lose, this effect does not activate\n[WinDuel] Gain 5 [StackPresentActivate]\n[DefeatDuel]\n- Halve [StackPresentActivate] (rounded down)\n- Gain 2 [AttackDmgDown] and 1 [Paralysis]\n- Target cannot be Staggered until this Skill's Attack End\n[EndSkill] If target is killed, Reuse this Skill on the target that has the highest HP (once per turn)\n- On Clash Lose, this effect does not activate
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- Moc Końcowa +1 i zadaje +20% obrażeń za każde 6 [Breath] na sobie (maks. odpowiednio 6 i 120%)\n- zyskuje 4 [Breath] i zwiększa Licznik [Breath] o 4\n- zadaje <color=#ff6000><mark=#ff000040><b><u>+([StackPresentActivate] x 4)% obrażeń (maks. 120%)</u></b></mark></color>\n[BeforeAttack] jeżeli Siła [Breath] tej jednostki przekracza 20, zużywa nadwyżkową Siłę [Breath] ponad 20 (do maks. 20), zadając +(zużyte [Breath] x 5)% obrażeń (maks. 100%)\n- nie aktywuje się w razie przegranej Starcia\n[WinDuel] zyskuje 5 [StackPresentActivate]\n[DefeatDuel]\n- zmniejsza [StackPresentActivate] o połowę (zaokrąglone w dół)\n- zyskuje 2 [AttackDmgDown] i 1 [Paralysis]\n- do końca Ataku tą Umiejętnością cel nie może być Przełamany\n[EndSkill] jeżeli cel zginął, ponownie używa tej Umiejętności na celu z najwyższym HP (1 raz na turę)\n- nie aktywuje się w razie przegranej Starcia

439. [AI · desc] 속도와 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse]\n- 대상의 [Laceration] 6당 합 위력 +1 (최대 6)\n- 체력이 66%/33% 미만이면, 두 번째/모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 이 스킬의 공격 종료시까지 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956710].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse]\n- Clash Power +1 for every 6 [Laceration] on target (max 6)\n- At less than 66% HP, convert the second Coin into [SuperCoin]\n- At less than 33% HP, convert all Coins into [SuperCoin]s\n[DefeatDuel] Target cannot be Staggered until this Skill's Attack End
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse]\n- Moc Starcia +1 za każde 6 [Laceration] na celu (maks. 6)\n- przy poniżej 66% HP druga moneta zmienia się w [SuperCoin]\n- przy poniżej 33% HP wszystkie monety zmieniają się w [SuperCoin]y\n[DefeatDuel] do końca Ataku tą Umiejętnością cel nie może być Przełamany

440. [AI · desc] 속도와 상관없이 이 스킬과 합을 할 수 있음\n이 스킬과 합을 진행하는 동안 <color=#ff6000><mark=#ff000040><b><u>메인 타겟의 [Laceration] 횟수가 1 미만으로 내려가지 않음</u></b></mark></color>\n[WhenUse]\n- 메인 타겟의 [Laceration] 6당 합 위력 +1 (최대 6)\n- 피해량 +([StackFutureActivate] x 2)% (최대 60%)\n- 체력이 66%/33% 미만이면, 두 번째/모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 이 스킬의 공격 종료시까지 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956711].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nWhile Clashing with this Skill, <color=#ff6000><mark=#ff000040><b><u>the main target's [Laceration] Count does not drop below 1</u></b></mark></color>\n[WhenUse]\n- Clash Power +1 for every 6 [Laceration] on the main target (max 6)\n- Deal +([StackFutureActivate] x 2)% damage (max 60%)\n- At less than 66% HP, convert the second Coin into [SuperCoin]\n- At less than 33% HP, convert all Coins into [SuperCoin]s\n[DefeatDuel] Target cannot be Staggered until this Skill's Attack End
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\ndopóki toczy Starcie z tą Umiejętnością, <color=#ff6000><mark=#ff000040><b><u>Licznik [Laceration] głównego celu nie spada poniżej 1</u></b></mark></color>\n[WhenUse]\n- Moc Starcia +1 za każde 6 [Laceration] na głównym celu (maks. 6)\n- zadaje +([StackFutureActivate] x 2)% obrażeń (maks. 60%)\n- przy poniżej 66% HP druga moneta zmienia się w [SuperCoin]\n- przy poniżej 33% HP wszystkie monety zmieniają się w [SuperCoin]y\n[DefeatDuel] do końca Ataku tą Umiejętnością cel nie może być Przełamany

441. [AI · desc] 속도와 상관없이 이 스킬과 합을 할 수 있음\n이 스킬과 합을 진행하는 동안 <color=#ff6000><mark=#ff000040><b><u>메인 타겟의 [Laceration] 횟수가 1 미만으로 내려가지 않음</u></b></mark></color>\n[WhenUse]\n- 메인 타겟의 [Laceration] 6당 최종 위력 +1 (최대 6)\n- 피해량 +([StackFutureActivate] x 4)% (최대 120%)\n[WinDuel] [StackFutureActivate] 5 얻음\n[DefeatDuel]\n- [StackFutureActivate] 절반으로 감소 (소수점 버림)\n- [AttackDmgDown] 2, [Paralysis] 2 얻음\n- 이 스킬의 공격 종료시까지 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956712].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\nWhile Clashing with this Skill, <color=#ff6000><mark=#ff000040><b><u>the main target's [Laceration] Count does not drop below 1</u></b></mark></color>\n[WhenUse]\n- Final Power +1 for every 6 [Laceration] on the main target (max 6)\n- Deal +([StackFutureActivate] x 4)% damage (max 120%)\n[WinDuel] Gain 5 [StackFutureActivate]\n[DefeatDuel]\n- Halve [StackFutureActivate] (rounded down)\n- Gain 2 [AttackDmgDown] and 2 [Paralysis]\n- Target cannot be Staggered until this Skill's Attack End
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\ndopóki toczy Starcie z tą Umiejętnością, <color=#ff6000><mark=#ff000040><b><u>Licznik [Laceration] głównego celu nie spada poniżej 1</u></b></mark></color>\n[WhenUse]\n- Moc Końcowa +1 za każde 6 [Laceration] na głównym celu (maks. 6)\n- zadaje +([StackFutureActivate] x 4)% obrażeń (maks. 120%)\n[WinDuel] zyskuje 5 [StackFutureActivate]\n[DefeatDuel]\n- zmniejsza [StackFutureActivate] o połowę (zaokrąglone w dół)\n- zyskuje 2 [AttackDmgDown] i 2 [Paralysis]\n- do końca Ataku tą Umiejętnością cel nie może być Przełamany

442. [AI · desc] [WhenUse] 자신의 <color=#ff6000><mark=#ff000040><b><u>[YesdragonSelfRefraction] 1당</u></b></mark></color>, 기본 위력 +1\n[WhenUse] 자신의 <color=#ff6000><mark=#ff000040><b><u>[YesdragonSelfRefraction] 5 이상이면</u></b></mark></color>, 코인 위력 +1, 가중치 +1\n[DefeatDuel] 피해량이 80%만큼 감소하고, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956806].levelList[level=1].desc ; dataList[id=956907].levelList[level=1].desc
   EN: [WhenUse] Base Power +1 <color=#ff6000><mark=#ff000040><b><u>for every [YesdragonSelfRefraction]</u></b></mark></color> on self\n[WhenUse] If this unit has <color=#ff6000><mark=#ff000040><b><u>5+ [YesdragonSelfRefraction]</u></b></mark></color>, Coin Power +1 and gain +1 Atk Weight\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Bazowa +1 <color=#ff6000><mark=#ff000040><b><u>za każdy [YesdragonSelfRefraction]</u></b></mark></color> na sobie\n[WhenUse] jeżeli ta jednostka ma <color=#ff6000><mark=#ff000040><b><u>5+ [YesdragonSelfRefraction]</u></b></mark></color>, Moc Monet +1 i Waga Ataku +1\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

443. [AI · desc] [WhenUse] 자신이 보유한 <color=#ff6000><mark=#ff000040><b><u>[YesdragonSelfRefraction] 모두 소모</u></b></mark></color>. 소모한 만큼 마지막 코인 재사용 (최대 5회)\n[DefeatDuel] 피해량이 50%만큼 감소하고, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956902].levelList[level=1].desc
   EN: [WhenUse] <color=#ff6000><mark=#ff000040><b><u>Consume all [YesdragonSelfRefraction]</u></b></mark></color> on self and Reuse the final Coin (# of Stacks consumed) times (max 5 times)\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] zużywa <color=#ff6000><mark=#ff000040><b><u>wszystkie własne [YesdragonSelfRefraction]</u></b></mark></color> i ponownie używa ostatniej monety (liczba zużytych Stosów) razy (maks. 5)\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

444. [AI · desc] [WhenUse] 메인 타겟의 정신력이 35 미만이면, 기본 위력 +1\n[DefeatDuel] 피해량이 50%만큼 감소하고, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956903].levelList[level=1].desc
   EN: [WhenUse] If the main target has less than 35 SP, Base Power +1\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli główny cel ma poniżej 35 Poczytalności, Moc Bazowa +1\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

445. [AI · desc] [WhenUse] 메인 타겟의 정신력이 35 미만이면, 코인 위력 +1\n[DefeatDuel] 피해량이 50%만큼 감소하고, 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956904].levelList[level=1].desc
   EN: [WhenUse] If the main target has less than 35 SP, Coin Power +1\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] jeżeli główny cel ma poniżej 35 Poczytalności, Moc Monet +1\n[DefeatDuel] zadaje o 50% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

446. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] 자신의 <color=#ff6000><mark=#ff000040><b><u>[DragonLanceRefraction] 수치 1당</u></b></mark></color>, 코인 위력 +1, 가중치 +1\n- [DragonLanceRefraction]이 최댓값이면, 추가로 피해량 +100%\n[DefeatDuel] 피해량이 80%만큼 감소하고, 이 스킬의 피해로 대상이 흐트러지지 않음\n[DefeatDuel] 다음 턴까지 [Vulnerable] 3 얻음\n[EndSkillAll] [DragonLanceRefraction] 수치가 1로 감소함
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=956909].levelList[level=1].desc
   EN: Can Clash with this Skill regardless of Speed\n[WhenUse] Until this Skill ends, this unit cannot be Staggered from taking damage\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>For every [DragonLanceRefraction] on self</u></b></mark></color>, Coin Power +1 and gain +1 Atk Weight\n- If [DragonLanceRefraction] is at max Stack, deal +100% additional damage\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target\n[DefeatDuel] Gain 3 [Vulnerable] until the next Turn End\n[EndSkillAll] Reduce [DragonLanceRefraction] Stack to 1
   PL: może przeprowadzić Starcie z tą Umiejętnością niezależnie od Szybkości\n[WhenUse] do końca tej Umiejętności ta jednostka nie może być Przełamana obrażeniami\n[WhenUse] <color=#ff6000><mark=#ff000040><b><u>za każdy własny [DragonLanceRefraction]</u></b></mark></color>, Moc Monet +1 i Waga Ataku +1\n- jeżeli [DragonLanceRefraction] osiągnie maks. Stosów, zadaje dodatkowo +100% obrażeń\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n[DefeatDuel] zyskuje 3 [Vulnerable] do końca następnej tury\n[EndSkillAll] zmniejsza Stosy [DragonLanceRefraction] do 1

447. [AI · desc] [EndCoin] (이 스킬 최종 위력 x 2)만큼 대상의 체력 회복\n- 르루주 소속이면, 대신 체력을 감소시키고, 그 수치만큼 자신의 체력 회복 (해당 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음)
   źródło: Skills_Assist-a1c10p2.json :: dataList[id=40004104].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40004104].levelList[level=2].coinlist[#0].coindescs[#0].desc
   EN: [EndCoin] Heal (Skill Final Power x 2) HP on target\n- If target is a "Le Rouge" unit, consume their HP instead and heal self by the same amount (damage dealt by this effect does not Stagger or reduce the target's HP below 1)
   PL: [EndCoin] przywraca celowi HP równe (Moc Końcowa tej Umiejętności x 2)\n- jeżeli cel należy do frakcji Le Rouge, zamiast tego obniża jego HP i przywraca sobie tyle samo HP (obrażenia z tego efektu nie Przełamują i nie obniżają HP celu poniżej 1)

448. [AI · desc] [EndCoin] (이 스킬 최종 위력 x 2)만큼 대상의 체력 회복\n- 대상의 최대 체력의 (자신의 [ChargeRouge] 위력 x 2)%만큼 추가로 체력 회복\n- 르루주 소속이면, 대신 체력을 감소시키고, 그 수치만큼 자신의 체력 회복 (해당 효과로 흐트러지거나 체력이 1 미만으로 감소하지 않음)
   źródło: Skills_Assist-a1c10p2.json :: dataList[id=40004104].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [EndCoin] Heal (Skill Final Power x 2) HP on target\n- Additionally heal ([ChargeRouge] Potency on self x 2)% HP on target\n- If target is a "Le Rouge" unit, consume their HP instead and heal self by the same amount (damage dealt by this effect does not Stagger or reduce the target's HP below 1)
   PL: [EndCoin] przywraca celowi HP równe (Moc Końcowa tej Umiejętności x 2)\n- dodatkowo przywraca HP równe (Siła [ChargeRouge] tej jednostki x 2)% Maks. HP celu\n- jeżeli cel należy do frakcji Le Rouge, zamiast tego obniża jego HP i przywraca sobie tyle samo HP (obrażenia z tego efektu nie Przełamują i nie obniżają HP celu poniżej 1)

449. [AI · desc] [EndCoin] 대상의 흐트러짐 상태 해제
   źródło: Skills_Assist-a1c10p2.json :: dataList[id=40004105].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40004105].levelList[level=2].coinlist[#0].coindescs[#0].desc
   EN: [EndCoin] Recover target from Stagger
   PL: [EndCoin] przywraca cel ze stanu Przełamania

450. [AI · desc] [OnSucceedAttack] 피해량의 80%만큼 흐트러짐 손상을 입힘
   źródło: Skills_Assist-a1c9p2.json :: dataList[id=40000603].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 80% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania o wartość 80% zadanych obrażeń

451. [AI · desc] [OnSucceedAttack] 대상을 흐트러짐 상태로 만듦
   źródło: Skills_Assist-a1c9p2.json :: dataList[id=40000604].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Stagger target
   PL: [OnSucceedAttack] Przełamuje cel

452. [AI · desc] [OnSucceedAttack] 피해량의 40%만큼 흐트러짐 손상을 입힘
   źródło: Skills_Assist-a1c9p3.json :: dataList[id=40000903].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 40% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania o wartość 40% zadanych obrażeń

453. [AI · desc] [OnSucceedAttack] 피해량의 60%만큼 흐트러짐 손상을 입힘
   źródło: Skills_Assist-a1c9p3.json :: dataList[id=40000904].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 60% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania o wartość 60% zadanych obrażeń

454. [AI · desc] [OnSucceedAttack] 대상을 흐트러짐 상태로 만듦
   źródło: Skills_Assist-a1c9p3.json :: dataList[id=40000910].levelList[level=1].coinlist[#4].coindescs[#1].desc
   EN: [OnSucceedAttack] Stagger target
   PL: [OnSucceedAttack] Przełamuje cel

455. [AI · desc] 최대 위력이 가장 높은 스킬 슬롯을 우선 지정함\n[WhenUse] 이 스킬 종료 시까지\n- 자신의 [Breath] 1당, 공격으로 받는 피해량 -2% (최소 -80%)\n- 자신의 [Breath] 1당, 합 위력 -1 (최소 -30)\n- 피해로 인해 흐트러짐 상태가 되지 않음\n[WinDuel] [Breath] 5 얻음\n[DefeatDuel] 피격 후 ‘골단’ 사용\n[EndBattle] 다음 턴까지 ‘육참’ 사용 불가능
   źródło: Skills_Assist-exme.json :: dataList[id=40004004].levelList[level=1].desc
   EN: Targets the Skill Slot that has the highest max Power\n[WhenUse] Until this Skill ends:\n- Take -2% damage from Attacks for every [Breath] on self (min -80%)\n- Clash Power -1 for every [Breath] on self (min -30)\n- Cannot be Staggered from taking damage\n[WinDuel] Gain 5 [Breath]\n[DefeatDuel] Use "To Claim Their Bones" after being hit\n[EndBattle] Cannot use "Yield My Flesh" until next turn
   PL: celuje w Slot Umiejętności z najwyższą maksymalną Mocą\n[WhenUse] do końca tej Umiejętności:\n- otrzymuje o 2% mniej obrażeń z Ataków za każde 1 [Breath] tej jednostki (min. -80%)\n- Moc Starcia -1 za każde 1 [Breath] tej jednostki (min. -30)\n- nie przechodzi w Przełamanie od otrzymywanych obrażeń\n[WinDuel] zyskuje 5 [Breath]\n[DefeatDuel] po otrzymaniu trafienia używa „To Claim Their Bones”\n[EndBattle] do następnej tury nie może użyć „Yield My Flesh”

456. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 5
   źródło: Skills_Assist-twth.json :: dataList[id=40003702].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=40003702].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=40003705].levelList[level=1].coinlist[#3].coindescs[#2].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 5
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 5

457. [AI · desc] [OnSucceedAttack] 흐트러짐 회복 10
   źródło: Skills_Assist-twth.json :: dataList[id=40003706].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 10
   PL: [OnSucceedAttack] obniża Próg Przełamania użytkownika o 10

458. [AI · desc] [OnSucceedAttackHead] 다음 턴에 무작위 아군 2명에게 질투 위력 증가 1, 신속 1 부여
   źródło: Skills_Ego.json :: dataList[id=2020411].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttackHead] Apply 1 Envy Power Up and 1 [Agility] to 2 random allies next turn
   PL: [OnSucceedAttackHead] następnej tury nakłada na 2 losowych sojuszników 1 Wzrostu Mocy Zazdrości i 1 Pośpiechu

459. [AI · desc] [EndSkillHead] 다음 턴에 무작위 아군 2명에게 질투 위력 증가 1, 신속 1 부여, 자신의 충전 횟수 3 증가
   źródło: Skills_Ego.json :: dataList[id=2020411].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [EndSkillHead] Apply 1 Envy Power Up and 1 [Agility] to 2 random allies next turn, and this unit gains +3 [Charge] Count
   PL: [EndSkillHead] następnej tury nakłada na 2 losowych sojuszników 1 Wzrostu Mocy Zazdrości i 1 Pośpiechu, a ta jednostka zyskuje +3 Licznika [Charge]

460. [AI · desc] 대상이 흐트러짐, 사기저하, 패닉 상태라면 피해량의 30%만큼 추가 피해
   źródło: Skills_Ego.json :: dataList[id=2030211].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2030211].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: If target is Staggered, in Low Morale, or in Panic, deal 30% of damage dealt as bonus damage
   PL: jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, zadaje dodatkowe obrażenia równe 30% zadanych obrażeń

461. [AI · desc] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면 피해량의 50%만큼 추가 피해
   źródło: Skills_Ego.json :: dataList[id=2030221].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2030221].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: If target is NOT Staggered, in Low Morale, nor in Panic, deal 50% of damage dealt as bonus damage
   PL: jeżeli cel NIE jest Przełamany, w Niskim Moralu ani w Panice, zadaje dodatkowe obrażenia równe 50% zadanych obrażeń

462. [AI · desc] [OnSucceedAttackHead] 질투 공명 수에 비례하여 모든 아군에게 충전 횟수 부여.
   źródło: Skills_Ego.json :: dataList[id=2030311].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Give [Charge] Count to all allies by Envy Reson.
   PL: [OnSucceedAttackHead] daje wszystkim sojusznikom Liczniki [Charge] proporcjonalnie do Rezonansu Zazdrości.

463. [AI · desc] [EndSkill] 질투 공명 수에 비례하여 모든 아군에게 충전 횟수 부여.
   źródło: Skills_Ego.json :: dataList[id=2030311].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [EndSkill] Give [Charge] Count to all allies by Envy Reson.
   PL: [EndSkill] daje wszystkim sojusznikom Liczniki [Charge] proporcjonalnie do Rezonansu Zazdrości.

464. [AI · desc] [OnSucceedAttack] 이 스킬로 대상을 흐트러짐 상태로 만들거나 처치하면, 체력이 가장 낮은 아군 1명과 자신의 체력을 최대 체력의 10%만큼 회복
   źródło: Skills_Ego.json :: dataList[id=2040411].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2040411].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=2040421].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2040421].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] If this skill staggers or defeats a target, heal user and the ally with the least HP by 10% of Max HP
   PL: [OnSucceedAttack] jeżeli ta Umiejętność Przełamie lub pokona cel, użytkownik i 1 sojusznik z najniższym HP odzyskują 10% Maks. HP

465. [AI · desc] 피해량의 30%만큼 흐트러짐 손상 입힘
   źródło: Skills_Ego.json :: dataList[id=2050221].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: Raise Stagger Threshold by 30% of damage dealt
   PL: podnosi Próg Przełamania o wartość 30% zadanych obrażeń

466. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 3 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 적 5명의 화상 횟수 1 증가
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 3; if the [VibrationExplosion] Staggered the target, inflict +1 [Combustion] Count on 5 random enemies
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion], po czym zmniejsza Licznik [Vibration] o 3; jeżeli [VibrationExplosion] Przełamał cel, nakłada +1 Licznika [Combustion] na 5 losowych wrogów

467. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 2 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 적 5명의 화상 횟수 2 증가
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=3].coinlist[#0].coindescs[#3].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 2; if the [VibrationExplosion] Staggered the target, inflict +2 [Combustion] Count on 5 random enemies
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion], po czym zmniejsza Licznik [Vibration] o 2; jeżeli [VibrationExplosion] Przełamał cel, nakłada +2 Licznika [Combustion] na 5 losowych wrogów

468. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 2 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 적 5명의 화상 횟수 3 증가
   źródło: Skills_Ego.json :: dataList[id=2050411].levelList[level=4].coinlist[#0].coindescs[#3].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 2; if the [VibrationExplosion] Staggered the target, inflict +3 [Combustion] Count on 5 random enemies
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion], po czym zmniejsza Licznik [Vibration] o 2; jeżeli [VibrationExplosion] Przełamał cel, nakłada +3 Licznika [Combustion] na 5 losowych wrogów

469. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 3 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 캐릭터 5명의 화상 횟수 2 증가
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 3; if the [VibrationExplosion] Staggered the target, inflict +2 [Combustion] Count on 5 random units
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion], po czym zmniejsza Licznik [Vibration] o 3; jeżeli [VibrationExplosion] Przełamał cel, nakłada +2 Licznika [Combustion] na 5 losowych jednostek

470. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 2 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 캐릭터 5명의 화상 횟수 3 증가
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=3].coinlist[#0].coindescs[#3].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 2; if the [VibrationExplosion] Staggered the target, inflict +3 [Combustion] Count on 5 random units
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion], po czym zmniejsza Licznik [Vibration] o 2; jeżeli [VibrationExplosion] Przełamał cel, nakłada +3 Licznika [Combustion] na 5 losowych jednostek

471. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 2 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 캐릭터 5명의 화상 횟수 4 증가
   źródło: Skills_Ego.json :: dataList[id=2050421].levelList[level=4].coinlist[#0].coindescs[#3].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 2; if the [VibrationExplosion] Staggered the target, inflict +4 [Combustion] Count on 5 random units
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion], po czym zmniejsza Licznik [Vibration] o 2; jeżeli [VibrationExplosion] Przełamał cel, nakłada +4 Licznika [Combustion] na 5 losowych jednostek

472. [AI · desc] [WhenUse] 질투 공명 수만큼 자신의 충전 횟수 증가\n충전 횟수 5를 소모하여 스킬 위력 +3
   źródło: Skills_Ego.json :: dataList[id=2070211].levelList[level=3].desc
   EN: [WhenUse] Gain [Charge] Count by Envy Reson.\nSpend 5 [Charge] Count to gain +3 Skill Power
   PL: [WhenUse] zyskuje Licznika [Charge] równe Rezonansowi Zazdrości\nzużywa 5 Licznika [Charge], by zyskać +3 Mocy Umiejętności

473. [AI · desc] [WhenUse] 질투 공명 수만큼 자신의 충전 횟수 증가\n충전 횟수 5를 소모할때마다 스킬 위력 +3 (최대 12)
   źródło: Skills_Ego.json :: dataList[id=2070211].levelList[level=4].desc
   EN: [WhenUse] Gain [Charge] Count by Envy Reson.\nSpend 5 [Charge] Count to gain +3 Skill Power (Max 12)
   PL: [WhenUse] zyskuje Licznik [Charge] równy Rezonansowi Zazdrości\nza każde 5 zużytych Licznika [Charge] +3 Mocy Umiejętności (maks. 12)

474. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[WhenUse]질투 공명 수만큼 자신의 충전 횟수 증가\n충전 횟수 전부 소모하여 스킬 위력 +10
   źródło: Skills_Ego.json :: dataList[id=2070221].levelList[level=3].desc
   EN: [CantIdentify] Targets randomly\n[WhenUse] Gain [Charge] Count by Envy Reson.\nSpend all [Charge] Count to gain +10 Skill Power
   PL: [CantIdentify]\nAtakuje losowy cel\n[WhenUse] zyskuje Licznika [Charge] równe Rezonansowi Zazdrości\nzużywa wszystkie Liczniki [Charge], by zyskać +10 Mocy Umiejętności

475. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[WhenUse]질투 공명 수만큼 자신의 충전 횟수 증가\n충전 횟수 전부 소모하여 스킬 위력 +15
   źródło: Skills_Ego.json :: dataList[id=2070221].levelList[level=4].desc
   EN: [CantIdentify] Targets randomly\n[WhenUse] Gain [Charge] Count by Envy Reson.\nSpend all [Charge] Count to gain +15 Skill Power
   PL: [CantIdentify]\nAtakuje losowy cel\n[WhenUse] zyskuje Licznika [Charge] równe Rezonansowi Zazdrości\nzużywa wszystkie Liczniki [Charge], by zyskać +15 Mocy Umiejętności

476. [AI · desc] [OnSucceedAttack] 마비 3, 우울 취약 1 부여
   źródło: Skills_Ego.json :: dataList[id=2070311].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 [Paralysis] and 1 Gloom Fragility
   PL: [OnSucceedAttack] nakłada 3 [Paralysis] i 1 Kruchości Przygnębienia

477. [AI · desc] [OnSucceedAttack] 충전 횟수를 전부 소모하여 피해량의 (소모한 충전 횟수 x 1.5)% 만큼 우울 속성 추가 피해를 줌 (최대 30%)
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Spend all [Charge] Count to deal bonus Gloom damage by ([Charge] Count * 1.5)% of damage dealt (Max 30%)
   PL: [OnSucceedAttack] zużywa wszystkie Liczniki [Charge], zadając dodatkowe obrażenia Przygnębienia równe (zużyty Licznik [Charge] x 1,5)% zadanych obrażeń (maks. 30%)

478. [AI · desc] [OnSucceedAttack] 충전 횟수를 전부 소모하여 피해량의 (소모한 충전 횟수 x 2.5)% 만큼 우울 속성 추가 피해를 줌 (최대 50%)
   źródło: Skills_Ego.json :: dataList[id=2070321].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2070321].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Spend all [Charge] Count to deal bonus Gloom damage by ([Charge] Count * 2.5)% of damage dealt (Max 50%)
   PL: [OnSucceedAttack] zużywa wszystkie Liczniki [Charge], zadając dodatkowe obrażenia Przygnębienia równe (zużyty Licznik [Charge] x 2,5)% zadanych obrażeń (maks. 50%)

479. [AI · desc] [OnSucceedAttackHead] 피해량의 40%만큼 흐트러짐 손상 입힘
   źródło: Skills_Ego.json :: dataList[id=2080311].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2080311].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Raise Stagger Threshold by 40% of damage dealt
   PL: [OnSucceedAttackHead] podnosi Próg Przełamania o wartość 40% zadanych obrażeń

480. [AI · desc] [OnSucceedAttack] 피해량의 60%만큼 흐트러짐 손상 입힘
   źródło: Skills_Ego.json :: dataList[id=2080321].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2080321].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 60% of damage dealt
   PL: [OnSucceedAttack] podnosi Próg Przełamania o wartość 60% zadanych obrażeń

481. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. [VibrationExplosion] 시 진동 횟수 2 감소. [VibrationExplosion]로 대상이 흐트러진 경우, 무작위 캐릭터 3명에게 화상 2 부여
   źródło: Skills_Ego.json :: dataList[id=2080421].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion], then reduce [Vibration] Count by 2; if the [VibrationExplosion] Staggered the target, inflict +2 [Combustion] Count on 3 random units
   PL: [OnSucceedAttack] wyzwala [VibrationExplosion], po czym zmniejsza Licznik [Vibration] o 2; jeżeli [VibrationExplosion] Przełamał cel, nakłada +2 Licznika [Combustion] na 3 losowych jednostek

482. [AI · desc] [EndSkill] [Sinking] 6 + (우울 공명 수)을 무작위로 공격 대상에게 나눠서 부여
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010611].levelList[level=1].desc ; dataList[id=2010611].levelList[level=3].desc
   EN: [EndSkill] Randomly inflict (6 + Gloom Reson.) [Sinking] between targets
   PL: [EndSkill] losowo nakłada (6 + Rezonansu Przygnębienia) [Sinking] między cele ataku

483. [AI · desc] [EndSkill] [Sinking] 6 + (우울 공명 수 <style="highlight">x 1.5</style>)을 무작위로 공격 대상에게 나눠서 부여
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010611].levelList[level=4].desc
   EN: [EndSkill] Randomly inflict (6 + (<style="highlight">Gloom Reson. x1.5</style>)) [Sinking] between targets
   PL: [EndSkill] losowo nakłada (6 + (<style="highlight">Rezonans Przygnębienia x 1,5</style>)) [Sinking] między cele ataku

484. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 우울 공명 수가 3 이상이면 공격 가중치 +1
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010621].levelList[level=3].desc
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At 3+ (Gloom Reson.), Atk Weight +1
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] przy Rezonansie Przygnębienia 3+ Waga Ataku +1

485. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 우울 공명 수가 3 이상이면 공격 가중치 +1\n[BeforeAttack] 우울 공명 수가 5 이상이면 공격 가중치 +1
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010621].levelList[level=4].desc
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] At 3+ (Gloom Reson.), Atk Weight +1\n[BeforeAttack] At 5+ (Gloom Reson.), additional Atk Weight +1
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] przy Rezonansie Przygnębienia 3+ Waga Ataku +1\n[BeforeAttack] przy Rezonansie Przygnębienia 5+ dodatkowo Waga Ataku +1

486. [AI · desc] [WideAreaRampage]\n이 스킬의 효과로 무작위 [SinkingWhite] 부여시 앞면이 나올 확률로 죽은나비를 부여. 부여하지 않은 경우, 산나비를 부여. (나비 1당 개별 판정)\n\n로보토미 E.G.O::엄숙한 애도 이상이면,\n- [BeforeAttack] (우울 공명 수 + 1)만큼 무작위 [BulletLament]를 얻음 (최대 7)\n- [EndSkill] [ReloadLament]
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010911].levelList[level=1].desc ; dataList[id=2010911].levelList[level=3].desc
   EN: [WideAreaRampage]\nWhen inflicting [SinkingWhite] using this Skill's effects: (Chance to flip Heads)% chance to inflict The Departed. If this unit did not inflict The Departed, inflict The Living instead. (calculates every [SinkingWhite] Stack independently)\n\nIf Lobotomy E.G.O::Solemn Lament Yi Sang used this Skill:\n- [BeforeAttack] Gain a random assortment of (Gloom Reson. + 1) [BulletLament] (max 7)\n- [EndSkill] [ReloadLament]
   PL: [WideAreaRampage]\nPrzy nakładaniu [SinkingWhite] efektami tej Umiejętności: (szansa na wypadnięcie awersu)% szansy na nałożenie Zmarłego. Jeżeli ta jednostka nie nałożyła Zmarłego, nakłada Żyjącego. (każdy stos [SinkingWhite] liczony osobno)\n\nJeżeli tej Umiejętności użyło Lobotomy E.G.O::Solemn Lament Yi Sang:\n- [BeforeAttack] zyskuje losowy zestaw (Rezonansu Przygnębienia + 1) [BulletLament] (maks. 7)\n- [EndSkill] [ReloadLament]

487. [AI · desc] <style="highlight">[OnSucceedAttack] 대상의 모든 [SinkingWhite]만큼 우울 피해</style>
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010911].levelList[level=3].coinlist[#4].coindescs[#7].desc ; dataList[id=2010921].levelList[level=3].coinlist[#2].coindescs[#4].desc
   EN: <style="highlight">[OnSucceedAttack] Deal Gloom damage equal to the sum of both [SinkingWhite] on target</style>
   PL: <style="highlight">[OnSucceedAttack] zadaje obrażenia Przygnębienia równe sumie wszystkich [SinkingWhite] celu</style>

488. [AI · desc] <style="highlight">[OnSucceedAttack] 이 코인 최종 피해량의 (이 코인에서 소모한 [BulletLament] x 2)%만큼 우울 피해</style>
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010911].levelList[level=3].coinlist[#4].coindescs[#8].desc
   EN: <style="highlight">[OnSucceedAttack] Deal Gloom damage equal to ([BulletLament] spent by this Coin x 2)% of this Coin's final damage</style>
   PL: <style="highlight">[OnSucceedAttack] zadaje obrażenia Przygnębienia równe ([BulletLament] zużyte przez tę Monetę x 2)% końcowych obrażeń tej Monety</style>

489. [AI · desc] [OnSucceedAttack] 대상의 모든 [SinkingWhite]만큼 우울 피해<style="highlight"></style>
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010911].levelList[level=4].coinlist[#4].coindescs[#7].desc ; dataList[id=2010921].levelList[level=4].coinlist[#2].coindescs[#4].desc
   EN: [OnSucceedAttack] Deal Gloom damage equal to the sum of both [SinkingWhite] on target<style="highlight"></style>
   PL: [OnSucceedAttack] zadaje obrażenia Przygnębienia równe sumie wszystkich [SinkingWhite] celu<style="highlight"></style>

490. [AI · desc] [OnSucceedAttack] 이 코인 최종 피해량의 (이 코인에서 소모한 [BulletLament] x 2)%만큼 우울 피해<style="highlight"></style>
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010911].levelList[level=4].coinlist[#4].coindescs[#8].desc
   EN: [OnSucceedAttack] Deal Gloom damage equal to ([BulletLament] spent by this Coin x 2)% of this Coin's final damage<style="highlight"></style>
   PL: [OnSucceedAttack] zadaje obrażenia Przygnębienia równe ([BulletLament] zużyte przez tę Monetę x 2)% końcowych obrażeń tej Monety<style="highlight"></style>

491. [AI · desc] [WideAreaRampage]\n이 스킬의 효과로 무작위 [SinkingWhite] 부여시 앞면이 나올 확률로 죽은나비를 부여. 부여하지 않은 경우, 산나비를 부여. (나비 1당 개별 판정)\n<style="highlight">메인 타겟의 [Sinking]과 모든 [SinkingWhite]의 합 4당 합 위력 +1 (최대 4)</style>\n\n로보토미 E.G.O::엄숙한 애도 이상이면,\n- [BeforeAttack] (우울 공명 수 + 1)만큼 무작위 [BulletLament]를 얻음 (최대 7)\n- [EndSkill] [ReloadLament]
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010911].levelList[level=4].desc
   EN: [WideAreaRampage]\nWhen inflicting [SinkingWhite] using this Skill's effects: (Chance to flip Heads)% chance to inflict The Departed. If this unit did not inflict The Departed, inflict The Living instead. (calculates every [SinkingWhite] Stack independently)\n<style="highlight">Clash Power +1 for every 4 ([Sinking] + both [SinkingWhite]) on the main target (max 4)</style>\n\nIf Lobotomy E.G.O::Solemn Lament Yi Sang used this Skill:\n- [BeforeAttack] Gain a random assortment of (Gloom Reson. + 1) [BulletLament] (max 7)\n- [EndSkill] [ReloadLament]
   PL: [WideAreaRampage]\nPrzy nakładaniu [SinkingWhite] efektami tej Umiejętności: (szansa na wypadnięcie awersu)% szansy na nałożenie Zmarłego. Jeżeli ta jednostka nie nałożyła Zmarłego, nakłada Żyjącego. (każdy stos [SinkingWhite] liczony osobno)\n<style="highlight">+1 do Mocy Starcia za każde 4 (sumy [Sinking] i obu [SinkingWhite]) na celu głównym (maks. 4)</style>\n\nJeżeli tej Umiejętności użyło Lobotomy E.G.O::Solemn Lament Yi Sang:\n- [BeforeAttack] zyskuje losowy zestaw (Rezonansu Przygnębienia + 1) [BulletLament] (maks. 7)\n- [EndSkill] [ReloadLament]

492. [AI · desc] <style="highlight">[OnSucceedAttack] 대상의 [Sinking] 위력만큼 우울 피해</style>
   źródło: Skills_Ego_Personality-01.json :: dataList[id=2010921].levelList[level=4].coinlist[#2].coindescs[#5].desc
   EN: <style="highlight">[OnSucceedAttack] Deal Gloom damage equal to [Sinking] on target</style>
   PL: <style="highlight">[OnSucceedAttack] zadaje obrażenia Przygnębienia równe Siły [Sinking] celu</style>

493. [AI · desc] [CantIdentify]\n무작위 대상 공격\n자신과 대상의 속도의 합이 6 이상이면, 코인 위력 +1\n대상의 [Burst] 7 당 코인 위력 +1 (최대 2)\n[BeforeAttack] 다음 턴에 [Agility] 2 얻음\n<style="highlight">[EndSkill] 대상이 흐트러지거나 사망한 경우, 다음 턴에 [ShamrockResultUp] 1 얻음</style>
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2020721].levelList[level=4].desc
   EN: [CantIdentify]\nTargets randomly\nIf the sum of this unit and the target's Speed is 6 or greater, Coin Power +1\nCoin Power +1 for every 7 [Burst] on target (max 2)\n[BeforeAttack] Gain 2 [Agility] next turn\n<style="highlight">[EndSkill] If target is Staggered or defeated, gain 1 [ShamrockResultUp] next turn</style>
   PL: [CantIdentify]\nAtakuje losowy cel\njeżeli suma Prędkości tej jednostki i celu wynosi 6+, +1 do Mocy Monety\n+1 do Mocy Monety za każde 7 [Burst] celu (maks. 2)\n[BeforeAttack] następnej tury zyskuje 2 [Agility]\n<style="highlight">[EndSkill] jeżeli cel zostaje Przełamany lub pokonany, następnej tury zyskuje 1 [ShamrockResultUp]</style>

494. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 [Breath] 위력이 20 미만이면, [Breath] 위력을 20 까지 얻고 최대 체력의 (얻은 [Breath] 위력 x 2)%만큼 체력 소모\n- 이 효과로 흐트러지거나 사망하지 않음\n[BeforeAttack] 모든 아군에게 [Breath] 위력을 (최대 공명 수)만큼 부여 (최대 부여량 : 4)\n- 오만 공명 3 이상이면, 부여 대상의 [Breath] 횟수 1 증가, 부여 대상에게 다음 턴에 [ReleaseBreath] 1, [IndigoDamageUp] 1 부여
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2020821].levelList[level=1].desc
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] At less than 20 [Breath] Potency, gain up to 20 [Breath] Potency and consume ([Breath] Potency gained x 2)% HP on self\n- Cannot be Staggered or defeated due to this effect\n[BeforeAttack] Apply (highest Reson.) [Breath] Potency to all allies (max 4)\n- At 3+ Pride Reson., apply +1 [Breath] Count to the affected units, and apply 1 [ReleaseBreath] and 1 [IndigoDamageUp] as well next turn
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] przy Sile [Breath] poniżej 20 zyskuje Siłę [Breath] do 20 i traci HP równe (zyskana Siła [Breath] x 2)% Maks. HP\n- ten efekt nie powoduje Przełamania ani śmierci\n[BeforeAttack] nakłada wszystkim sojusznikom Siłę [Breath] równą (najwyższemu Rezonansowi) (maks. 4)\n- przy Rezonansie Pychy 3+ zwiększa o 1 Licznika [Breath] jednostkom objętym i nakłada na nie 1 [ReleaseBreath] oraz 1 [IndigoDamageUp] następnej tury

495. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 [Breath] 위력이 20 미만이면, [Breath] 위력을 20 까지 얻고 최대 체력의 (얻은 [Breath] 위력 x 2)%만큼 체력 소모\n- 이 효과로 흐트러지거나 사망하지 않음\n[BeforeAttack] 모든 아군에게 [Breath] 위력을 (최대 공명 수)만큼 부여 (최대 부여량 : <style="highlight">6</style>)\n- 오만 공명 3 이상이면, 부여 대상의 [Breath] 횟수 1 증가, 부여 대상에게 다음 턴에 [ReleaseBreath] 1, [IndigoDamageUp] 1 부여
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2020821].levelList[level=3].desc
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] At less than 20 [Breath] Potency, gain up to 20 [Breath] Potency and consume ([Breath] Potency gained x 2)% HP on self\n- Cannot be Staggered or defeated due to this effect\n[BeforeAttack] Apply (highest Reson.) [Breath] Potency to all allies (max <style="highlight">6</style>)\n- At 3+ Pride Reson., apply +1 [Breath] Count to the affected units, and apply 1 [ReleaseBreath] and 1 [IndigoDamageUp] as well next turn
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] przy Sile [Breath] poniżej 20 zyskuje Siłę [Breath] do 20 i traci HP równe (zyskana Siła [Breath] x 2)% Maks. HP\n- ten efekt nie powoduje Przełamania ani śmierci\n[BeforeAttack] nakłada wszystkim sojusznikom Siłę [Breath] równą (najwyższemu Rezonansowi) (maks. <style="highlight">6</style>)\n- przy Rezonansie Pychy 3+ zwiększa o 1 Licznika [Breath] jednostkom objętym i nakłada na nie 1 [ReleaseBreath] oraz 1 [IndigoDamageUp] następnej tury

496. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 자신의 [Breath] 위력이 20 미만이면, [Breath] 위력을 20 까지 얻고 최대 체력의 (얻은 [Breath] 위력 x 2)%만큼 체력 소모\n- 이 효과로 흐트러지거나 사망하지 않음\n[BeforeAttack] 모든 아군에게 [Breath] 위력을 (최대 공명 수)만큼 부여 (최대 부여량 : 6)\n- 오만 공명 3 이상이면, 부여 대상의 [Breath] 횟수 1 증가, 부여 대상에게 다음 턴에 [ReleaseBreath] 1, [IndigoDamageUp] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2020821].levelList[level=4].desc
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] At less than 20 [Breath] Potency, gain up to 20 [Breath] Potency and consume ([Breath] Potency gained x 2)% HP on self\n- Cannot be Staggered or defeated due to this effect\n[BeforeAttack] Apply (highest Reson.) [Breath] Potency to all allies (max 6)\n- At 3+ Pride Reson., apply +1 [Breath] Count to the affected units, and apply 1 [ReleaseBreath] and 1 [IndigoDamageUp] as well next turn<style="highlight"></style>
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] przy Sile [Breath] poniżej 20 zyskuje Siłę [Breath] do 20 i traci HP równe (zyskana Siła [Breath] x 2)% Maks. HP\n- ten efekt nie powoduje Przełamania ani śmierci\n[BeforeAttack] nakłada wszystkim sojusznikom Siłę [Breath] równą (najwyższemu Rezonansowi) (maks. 6)\n- przy Rezonansie Pychy 3+ zwiększa o 1 Licznika [Breath] jednostkom objętym i nakłada na nie 1 [ReleaseBreath] oraz 1 [IndigoDamageUp] następnej tury<style="highlight"></style>

497. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] 최대 공명 수가 4 이상이면, 공격 가중치 +1\n[EndSkill] [CuredFilm] 4 얻음\n[EndSkill] 이 스킬 피해로 흐트러지거나 사망한 대상이 없으면, 최대 체력의 20%만큼 체력 피해를 입고 그 수치만큼 보호막 얻음\n- 이 효과로 사망하지 않으며, 이후 턴 종료 시 [CuredFilm] 수치가 최대가 되고 다음 턴에 [AttackDmgUp] 2 얻음 (턴당 1회)
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2020921].levelList[level=1].desc
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n[EndSkill] Gain 4 [CuredFilm]\n[EndSkill] If this Skill's damage did not Stagger or kill any target, take HP damage equal to 20% of this unit's max HP, and gain Shield equal to HP damage taken due to this effect\n- This damage does not kill this unit. Max out the [CuredFilm] Stack at Turn End and gain 2 [AttackDmgUp] next turn (once per turn)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] przy 4+ najwyższego Rezonansu zyskuje +1 Wagi Ataku\n[EndSkill] zyskuje 4 [CuredFilm]\n[EndSkill] jeżeli obrażenia tej Umiejętności nie Przełamały ani nie zabiły żadnego celu, otrzymuje obrażenia HP równe 20% Maks. HP tej jednostki i zyskuje Tarczę równą otrzymanym obrażeniom HP z tego efektu\n- te obrażenia nie zabijają tej jednostki. Na koniec tury Licznik [CuredFilm] zostaje zmaksymalizowany, a następnej tury zyskuje 2 [AttackDmgUp] (1 raz na turę)

498. [AI · desc] [CantIdentify]\n무작위 대상 공격\n<style="highlight">메인 타겟의 [Burst] 위력과 [Burst] 횟수의 합이 6 이상이면, 기본 위력 +1</style>\n[BeforeAttack] 최대 공명 수가 <style="highlight">3</style> 이상이면, 공격 가중치 +1\n[EndSkill] [CuredFilm] <style="highlight">7</style> 얻음\n[EndSkill] 이 스킬 피해로 흐트러지거나 사망한 대상이 없으면, 최대 체력의 20%만큼 체력 피해를 입고 그 수치만큼 보호막 얻음\n- 이 효과로 사망하지 않으며, 이후 턴 종료 시 [CuredFilm] 수치가 최대가 되고 다음 턴에 [AttackDmgUp] 2 얻음 (턴당 1회)
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2020921].levelList[level=3].desc
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">If main target has 6+ ([Burst] Potency + [Burst] Count), Base Power +1</style>\n[BeforeAttack] At <style="highlight">3</style>+ highest Reson., gain +1 Atk Weight\n[EndSkill] Gain <style="highlight">7</style> [CuredFilm]\n[EndSkill] If this Skill's damage did not Stagger or kill any target, take HP damage equal to 20% of this unit's max HP, and gain Shield equal to HP damage taken due to this effect\n- This damage does not kill this unit. Max out the [CuredFilm] Stack at Turn End and gain 2 [AttackDmgUp] next turn (once per turn)
   PL: [CantIdentify]\nAtakuje losowy cel\n<style="highlight">jeżeli cel główny ma 6+ (Siła [Burst] + Licznik [Burst]), +1 do Mocy Bazowej</style>\n[BeforeAttack] przy <style="highlight">3</style>+ najwyższego Rezonansu zyskuje +1 Wagi Ataku\n[EndSkill] zyskuje <style="highlight">7</style> [CuredFilm]\n[EndSkill] jeżeli obrażenia tej Umiejętności nie Przełamały ani nie zabiły żadnego celu, otrzymuje obrażenia HP równe 20% Maks. HP tej jednostki i zyskuje Tarczę równą otrzymanym obrażeniom HP z tego efektu\n- te obrażenia nie zabijają tej jednostki. Na koniec tury Licznik [CuredFilm] zostaje zmaksymalizowany, a następnej tury zyskuje 2 [AttackDmgUp] (1 raz na turę)

499. [AI · desc] <style="highlight">[OnStartCoin] 이 스킬 피해로 흐트러지거나 사망한 대상이 없으면, 피해량 +30%</style>
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2020921].levelList[level=4].coinlist[#3].coindescs[#1].desc
   EN: <style="highlight">[OnStartCoin] If this Skill's damage did not Stagger or kill any target, deal +30% damage</style>
   PL: <style="highlight">[OnStartCoin] jeżeli obrażenia tej Umiejętności nie Przełamały ani nie zabiły żadnego celu, zadaje +30% obrażeń</style>

500. [AI · desc] [CantIdentify]\n무작위 대상 공격\n메인 타겟의 [Burst] 위력과 [Burst] 횟수의 <style="highlight">합 6당, 기본 위력 +1 (최대 2)</style>\n<style="highlight">[BeforeAttack] 최대 공명 수 3당 공격 가중치 +1 (최대 2)</style>\n[EndSkill] [CuredFilm] <style="highlight">10</style> 얻음\n[EndSkill] 이 스킬 피해로 흐트러지거나 사망한 대상이 없으면, 최대 체력의 20%만큼 체력 피해를 입고 그 <style="highlight">(수치 x 2)</style>만큼 보호막 얻음\n- 이 효과로 사망하지 않으며, 이후 턴 종료 시 [CuredFilm] 수치가 최대가 되고 다음 턴에 [AttackDmgUp] 2 얻음 (턴당 1회)
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2020921].levelList[level=4].desc
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">Base Power +1 for every 6 ([Burst] Potency + [Burst] Count) on the main target (max 2)</style>\n<style="highlight">[BeforeAttack] Gain +1 Atk Weight for every 3 highest Reson. (max 2)</style>\n[EndSkill] Gain <style="highlight">10</style> [CuredFilm]\n[EndSkill] If this Skill's damage did not Stagger or kill any target, take HP damage equal to 20% of this unit's max HP, and gain Shield equal to <style="highlight">(HP damage taken due to this effect x 2)</style>\n- This damage does not kill this unit. Max out the [CuredFilm] Stack at Turn End and gain 2 [AttackDmgUp] next turn (once per turn)
   PL: [CantIdentify]\nAtakuje losowy cel\n<style="highlight">+1 do Mocy Bazowej za każde 6 (Siła [Burst] + Licznik [Burst]) na celu głównym (maks. 2)</style>\n<style="highlight">[BeforeAttack] zyskuje +1 Wagi Ataku za każde 3 najwyższego Rezonansu (maks. 2)</style>\n[EndSkill] zyskuje <style="highlight">10</style> [CuredFilm]\n[EndSkill] jeżeli obrażenia tej Umiejętności nie Przełamały ani nie zabiły żadnego celu, otrzymuje obrażenia HP równe 20% Maks. HP tej jednostki i zyskuje Tarczę równą <style="highlight">(otrzymanym obrażeniom HP z tego efektu x 2)</style>\n- te obrażenia nie zabijają tej jednostki. Na koniec tury Licznik [CuredFilm] zostaje zmaksymalizowany, a następnej tury zyskuje 2 [AttackDmgUp] (1 raz na turę)

501. [AI · desc] [CantDuel]\n전투에서 처음 사용 시 정신력 소모량이 5 감소하고, 필요한 E.G.O 자원이 우울 2, 오만 2, 질투 2 감소\n[BulletHole]이 1 이상이면, ‘부셰’로 발동됨\n이 스킬은 적에게 적중하지 않고, 수비 스킬을 발동시키지 않으며, 외부 효과로 재사용이 불가능함\n[EndSkill] [BulletHole] 5 얻음\n[EndSkill] [Breath] 위력 5 얻음\n[EndSkill] [Breath] 횟수 3 얻음\n[EndSkill] [Charge] 횟수 5 얻음\n[EndSkill] [BlackWingHole] 4 얻음
   źródło: Skills_Ego_Personality-02.json :: dataList[id=2021111].levelList[level=1].desc ; dataList[id=2021111].levelList[level=3].desc ; dataList[id=2021111].levelList[level=4].desc
   EN: [CantDuel]\nWhen used for the first time in an Encounter, consume 5 less SP, 2 fewer Gloom, 2 fewer Pride, and 2 fewer Envy E.G.O Resources\nAt 1+ [BulletHole], activate as "Boucher un trou" instead\nThis Skill does not hit an enemy, does not trigger Defense Skills, and external effects cannot trigger this Skill to be Reused\n[EndSkill] Gain 5 [BulletHole]\n[EndSkill] Gain 5 [Breath] Potency\n[EndSkill] Gain +3 [Breath] Count\n[EndSkill] Gain +5 [Charge] Count\n[EndSkill] Gain 4 [BlackWingHole]
   PL: [CantDuel]\nPrzy pierwszym użyciu w walce zużywa o 5 mniej SP oraz o 2 mniej zasobów E.G.O: Przygnębienia, Pychy i Zazdrości\nprzy 1+ [BulletHole] uruchamia się zamiast tego jako „Boucher un trou”\nTa Umiejętność nie trafia wroga, nie wyzwala Umiejętności Obrony, a efekty zewnętrzne nie mogą wyzwolić jej ponownego użycia\n[EndSkill] zyskuje 5 [BulletHole]\n[EndSkill] zyskuje 5 Siły [Breath]\n[EndSkill] zyskuje +3 Licznika [Breath]\n[EndSkill] zyskuje +5 Licznika [Charge]\n[EndSkill] zyskuje 4 [BlackWingHole]

502. [AI · desc] [BeforeAttack] (질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 1)\n[BeforeAttack] 자신의 [Charge] 횟수가 20 이상이면, [Charge] 횟수를 20 소모하여 피해량 +30%
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030611].levelList[level=1].desc
   EN: [BeforeAttack] Gain (Envy Reson. - 2) Atk Weight (max 1)\n[BeforeAttack] If this unit has 20+ [Charge] Count, Spend 20 [Charge] Count to deal +30% damage
   PL: [BeforeAttack] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. 1)\n[BeforeAttack] jeżeli ta jednostka ma 20+ Licznika [Charge], zużywa 20 Liczników [Charge], zadając +30% obrażeń

503. [AI · desc] [BeforeAttack] (질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[BeforeAttack] (질투 공명 수 - 3) x 5%만큼 피해량이 증가 (최대 15%)\n[BeforeAttack] 자신의 [Charge] 횟수가 20 이상이면, [Charge] 횟수를 20 소모하여 피해량 +35%
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030611].levelList[level=3].desc
   EN: [BeforeAttack] Gain (Envy Reson. - 2) Atk Weight (max 2)\n[BeforeAttack] Deal +((Envy Reson. - 3) x 5)% damage (max 15%)\n[BeforeAttack] If this unit has 20+ [Charge] Count, Spend 20 [Charge] Count to deal +35% damage
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. 2)\n[BeforeAttack] zadaje +((Rezonans Zazdrości - 3) x 5)% obrażeń (maks. 15)\n[BeforeAttack] przy 20+ Licznika [Charge] zużywa 20, zadając +35% obrażeń

504. [AI · desc] [BeforeAttack] (질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 3)\n[BeforeAttack] (질투 공명 수 - 3) x 10%만큼 피해량이 증가 (최대 30%)\n[BeforeAttack] 자신의 [Charge] 횟수가 20 이상이면, [Charge] 횟수를 20 소모하여 피해량 +40%
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030611].levelList[level=4].desc
   EN: [BeforeAttack] Gain (Envy Reson. - 2) Atk Weight (max 3)\n[BeforeAttack] Deal +((Envy Reson. - 3) x 10)% damage (max 30%)\n[BeforeAttack] If this unit has 20+ [Charge] Count, Spend 20 [Charge] Count to deal +40% damage
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. 3)\n[BeforeAttack] zadaje +((Rezonans Zazdrości - 3) x 10)% obrażeń (maks. 30)\n[BeforeAttack] przy 20+ Licznika [Charge] zużywa 20, zadając +40% obrażeń

505. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 1)\n[BeforeAttack] (질투 공명 수 - 3) x 5%만큼 피해량이 증가 (최대 15%)\n[BeforeAttack] 자신의 [Charge] 횟수가 20 미만이면, 부족한 [Charge] 횟수 1 당 최대 체력의 1.5%를 소모하여 [Charge] 횟수를 20까지 증가시킴\n[BeforeAttack] [Charge] 횟수를 최대 20 소모하여 소모한 [Charge] 횟수 1 당 피해량 +2.5% (최대 50%)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030621].levelList[level=1].desc
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain (Envy Reson. - 2) Atk Weight (max 1)\n[BeforeAttack] Deal +((Envy Reson. - 3) x 5)% damage (max 15%)\n[BeforeAttack] At less than 20 [Charge] Count, spend 1.5% of this unit's max HP per missing [Charge] Count to raise [Charge] Count to 20\n[BeforeAttack] Spend up to 20 [Charge] Count to deal +2.5% damage for every spent [Charge] Count (max 50%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. 1)\n[BeforeAttack] zadaje +((Rezonans Zazdrości - 3) x 5)% obrażeń (maks. 15%)\n[BeforeAttack] przy Liczniku [Charge] niższym niż 20 zużywa 1,5% Maks. HP za każdy brakujący Licznik [Charge], podnosząc Licznik [Charge] do 20\n[BeforeAttack] zużywa do 20 Liczników [Charge], zadając +2,5% obrażeń za każdy zużyty Licznik [Charge] (maks. 50%)

506. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 <style="highlight">2</style>)\n[BeforeAttack] (질투 공명 수 - 3) x <style="highlight">8</style>%만큼 피해량이 증가 (최대 <style="highlight">24</style>%)\n[BeforeAttack] 자신의 [Charge] 횟수가 20 미만이면, 부족한 [Charge] 횟수 1 당 최대 체력의 1.5%를 소모하여 [Charge] 횟수를 20까지 증가시킴\n[BeforeAttack] [Charge] 횟수를 최대 20 소모하여 소모한 [Charge] 횟수 1 당 피해량 +<style="highlight">3.5</style>% (최대 <style="highlight">70</style>%)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030621].levelList[level=3].desc
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain (Envy Reson. - 2) Atk Weight (max <style="highlight">2</style>)\n[BeforeAttack] Deal +((Envy Reson. - 3) x <style="highlight">8</style>)% damage (max <style="highlight">24</style>%)\n[BeforeAttack] At less than 20 [Charge] Count, spend 1.5% of this unit's max HP per missing [Charge] Count to raise [Charge] Count to 20\n[BeforeAttack] Spend up to 20 [Charge] Count to deal +<style="highlight">3.5</style>% damage for every spent [Charge] Count (max <style="highlight">70</style>%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. <style="highlight">2</style>)\n[BeforeAttack] zadaje +((Rezonans Zazdrości - 3) x <style="highlight">8</style>)% obrażeń (maks. <style="highlight">24</style>%)\n[BeforeAttack] przy Liczniku [Charge] niższym niż 20 zużywa 1,5% Maks. HP za każdy brakujący Licznik [Charge], podnosząc Licznik [Charge] do 20\n[BeforeAttack] zużywa do 20 Liczników [Charge], zadając +<style="highlight">3,5</style>% obrażeń za każdy zużyty Licznik [Charge] (maks. <style="highlight">70</style>%)

507. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 <style="highlight">3</style>)\n[BeforeAttack] (질투 공명 수 - 3) x <style="highlight">12</style>%만큼 피해량이 증가 (최대 <style="highlight">36</style>%)\n[BeforeAttack] 자신의 [Charge] 횟수가 20 미만이면, 부족한 [Charge] 횟수 1 당 최대 체력의 <style="highlight">1</style>%를 소모하여 [Charge] 횟수를 20까지 증가시킴\n[BeforeAttack] [Charge] 횟수를 최대 20 소모하여 소모한 [Charge] 횟수 1 당 피해량 +<style="highlight">5</style>% (최대 <style="highlight">100</style>%)
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030621].levelList[level=4].desc
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain (Envy Reson. - 2) Atk Weight (max <style="highlight">3</style>)\n[BeforeAttack] Deal +((Envy Reson. - 3) x <style="highlight">12</style>)% damage (max <style="highlight">36</style>%)\n[BeforeAttack] At less than 20 [Charge] Count, spend <style="highlight">1</style>% of this unit's max HP per missing [Charge] Count to raise [Charge] Count to 20\n[BeforeAttack] Spend up to 20 [Charge] Count to deal +<style="highlight">5</style>% damage for every spent [Charge] Count (max <style="highlight">100</style>%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje (Rezonans Zazdrości - 2) Wagi Ataku (maks. <style="highlight">3</style>)\n[BeforeAttack] zadaje +((Rezonans Zazdrości - 3) x <style="highlight">12</style>)% obrażeń (maks. <style="highlight">36</style>%)\n[BeforeAttack] przy Liczniku [Charge] niższym niż 20 zużywa <style="highlight">1</style>%% Maks. HP za każdy brakujący Licznik [Charge], podnosząc Licznik [Charge] do 20\n[BeforeAttack] zużywa do 20 Liczników [Charge], zadając +<style="highlight">5</style>% obrażeń za każdy zużyty Licznik [Charge] (maks. <style="highlight">100</style>%)

508. [AI · desc] [BeforeAttack] 자신을 제외한 무작위 아군 1 + (질투 공명 수 / 3)명에게 [MagicalGirlResponse] 1 부여 (최대 3명)\n\n[BeforeAttack] ([Charge] - 1)만큼 공격 가중치 증가 (최대 3)\n\n[EndSkill]  자신의 [Charge] 횟수를 전부 소모하여 체력 비율이 가장 낮은 아군 2 + (질투 공명 수 / 2)명의 체력을 (소모한 [Charge] 횟수)%만큼 회복  (최대 5명, 최대 5%)\n\n[EndSkill] 로보토미 E.G.O::사랑과 증오의 이름으로 돈키호테이면, [ArcanaQueenOfHate] 1 얻음
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030911].levelList[level=1].desc
   EN: [BeforeAttack] Apply 1 [MagicalGirlResponse] to (1 + (Envy Reson. / 3)) random other allies (max 3 allies)\n\n[BeforeAttack] Gain +([Charge] - 1) Atk Weight (max 3)\n\n[EndSkill] Consume all [Charge] Count on self to heal (2 + (Envy Reson. / 2)) allies with the least HP percentages by ([Charge] Count consumed)% HP (max 5 allies, max 5%)\n\n[EndSkill] If this unit is Lobotomy E.G.O::In the Name of Love and Hate Don Quixote, gain 1 [ArcanaQueenOfHate]
   PL: [BeforeAttack] nakłada 1 [MagicalGirlResponse] na (1 + (Rezonans Zazdrości / 3)) losowych innych sojuszników (maks. 3 sojuszników)\n\n[BeforeAttack] zyskuje +([Charge] - 1) Wagi Ataku (maks. 3)\n\n[EndSkill]  zużywa wszystkie Liczniki [Charge] tej jednostki, lecąc (2 + (Rezonans Zazdrości / 2)) sojuszników z najniższym procentem HP o (zużyte Liczniki [Charge])% HP  (maks. 5 sojuszników, maks. 5%)\n\n[EndSkill] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [ArcanaQueenOfHate]

509. [AI · desc] [BeforeAttack] 자신을 제외한 무작위 아군 1 + (질투 공명 수 / 3)명에게 [MagicalGirlResponse] 1 부여 (최대 3명)\n<style="highlight">- 자신에게 [MagicalGirlAppear]이 있으면, 대신하여 무작위 아군 1 + (질투 공명 수 / 3)에게 [MagicalGirlResponse] 2 부여 (최대 3명)</style>\n\n[BeforeAttack] ([Charge] - 1)만큼 공격 가중치 증가 (최대 <style="highlight">5</style>)\n[EndSkill]  자신의 [Charge] 횟수를 전부 소모하여 체력 비율이 가장 낮은 아군 2 + (질투 공명 수 / 2)명의 체력을 (소모한 [Charge] 횟수)%만큼 회복  (최대 5명, 최대 <style="highlight">8</style>%)\n\n[EndSkill] 로보토미 E.G.O::사랑과 증오의 이름으로 돈키호테이면, [ArcanaQueenOfHate] 1 얻음
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030911].levelList[level=3].desc
   EN: [BeforeAttack] Apply 1 [MagicalGirlResponse] to (1 + (Envy Reson. / 3)) random other allies (max 3 allies)\n<style="highlight">- If this unit has [MagicalGirlAppear], apply 2 [MagicalGirlResponse] to (1 + (Envy Reson. / 3)) random other allies instead (max 3 allies)</style>\n\n[BeforeAttack] Gain +([Charge] - 1) Atk Weight (max <style="highlight">5</style>)\n[EndSkill] Consume all [Charge] Count on self to heal (2 + (Envy Reson. / 2)) allies with the least HP percentages by ([Charge] Count consumed)% HP (max 5 allies, max <style="highlight">8</style>%)\n\n[EndSkill] If this unit is Lobotomy E.G.O::In the Name of Love and Hate Don Quixote, gain 1 [ArcanaQueenOfHate]
   PL: [BeforeAttack] nakłada 1 [MagicalGirlResponse] na (1 + (Rezonans Zazdrości / 3)) losowych innych sojuszników (maks. 3 sojuszników)\n<style="highlight">- jeżeli ta jednostka ma [MagicalGirlAppear], zamiast tego nakłada 2 [MagicalGirlResponse] na (1 + (Rezonans Zazdrości / 3)) losowych innych sojuszników (maks. 3 sojuszników)</style>\n\n[BeforeAttack] zyskuje +([Charge] - 1) Wagi Ataku (maks. <style="highlight">5</style>)\n\n[EndSkill] zużywa wszystkie Liczniki [Charge] tej jednostki, lecąc (2 + (Rezonans Zazdrości / 2)) sojuszników z najniższym procentem HP o (zużyte Liczniki [Charge])% HP (maks. 5 sojuszników, maks. <style="highlight">8</style>%)\n\n[EndSkill] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [ArcanaQueenOfHate]

510. [AI · desc] [BeforeAttack] 자신을 제외한 무작위 아군 1 + (질투 공명 수 / <style="highlight">2</style>)명에게 [MagicalGirlResponse] 1 부여 (최대 <style="highlight">4</style>명)\n- 자신에게 [MagicalGirlAppear]이 있으면, 대신하여 무작위 아군 1 + (질투 공명 수 /<style="highlight"> 2</style>)에게 [MagicalGirlResponse] 2 부여 (최대 <style="highlight">4</style>명)\n\n[BeforeAttack] ([Charge] - 1)만큼 공격 가중치 증가 (최대 5)\n<style="highlight">- 자신에게 [MagicalGirlAppear]이 있으면, 대신하여 [Charge]만큼 공격 가중치 증가 (최대 5)</style>\n\n[EndSkill]  자신의 [Charge] 횟수를 전부 소모하여 체력 비율이 가장 낮은 아군 2 + (질투 공명 수 / 2)명의 체력을 (소모한 [Charge] 횟수)%만큼 회복  (최대 5명, 최대 <style="highlight">10</style>%)\n\n[EndSkill] 로보토미 E.G.O::사랑과 증오의 이름으로 돈키호테이면, [ArcanaQueenOfHate] 1 얻음
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030911].levelList[level=4].desc
   EN: [BeforeAttack] Apply 1 [MagicalGirlResponse] to (1 + (Envy Reson. / <style="highlight">2</style>)) random other allies (max <style="highlight">4</style> allies)\n- If this unit has [MagicalGirlAppear], apply 2 [MagicalGirlResponse] to (1 + (Envy Reson. / <style="highlight">2</style>)) random other allies instead (max <style="highlight">4</style> allies)\n\n[BeforeAttack] Gain +([Charge] - 1) Atk Weight (max 5)\n<style="highlight">- If this unit has [MagicalGirlAppear], gain +([Charge]) Atk Weight instead (max 5)</style>\n\n[EndSkill] Consume all [Charge] Count on self to heal (2 + (Envy Reson. / 2)) allies with the least HP percentages by ([Charge] Count consumed)% HP (max 5 allies, max <style="highlight">10</style>%)\n\n[EndSkill] If this unit is Lobotomy E.G.O::In the Name of Love and Hate Don Quixote, gain 1 [ArcanaQueenOfHate]
   PL: [BeforeAttack] nakłada 1 [MagicalGirlResponse] na (1 + (Rezonans Zazdrości / <style="highlight">2</style>)) losowych innych sojuszników (maks. <style="highlight">4</style> sojuszników)\n- jeżeli ta jednostka ma [MagicalGirlAppear], zamiast tego nakłada 2 [MagicalGirlResponse] na (1 + (Rezonans Zazdrości / <style="highlight">2</style>)) losowych innych sojuszników (maks. <style="highlight">4</style> sojuszników)\n\n[BeforeAttack] zyskuje +([Charge] - 1) Wagi Ataku (maks. 5)\n<style="highlight">- jeżeli ta jednostka ma [MagicalGirlAppear], zamiast tego zyskuje +([Charge]) Wagi Ataku (maks. 5)</style>\n\n[EndSkill] zużywa wszystkie Liczniki [Charge] tej jednostki, lecąc (2 + (Rezonans Zazdrości / 2)) sojuszników z najniższym procentem HP o (zużyte Liczniki [Charge])% HP (maks. 5 sojuszników, maks. <style="highlight">10</style>%)\n\n[EndSkill] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [ArcanaQueenOfHate]

511. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] [Charge]만큼 공격 가중치 증가 (최대 5)\n\n[BeforeAttack] 자신의 [Charge] 횟수를 전부 소모하여 소모한 [Charge] 횟수당 피해량 +1% (최대 20%)\n\n[BeforeAttack] 메인 타겟에게 [VillainMark]이 있으면, [Charge]당 피해량 +3% (최대 15%)\n\n[BeforeAttack] 질투 공명 수 3당, 피해량 +5% (최대 10%, 소수점 버림)\n\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -12 (최대 -24)\n\n[EndSkill] 로보토미 E.G.O::사랑과 증오의 이름으로 돈키호테이면, [HystericGauge] 1 얻음
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030921].levelList[level=1].desc
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain +([Charge]) Atk Weight (max 5)\n\n[BeforeAttack] Consume all [Charge] Count and deal +1% more damage for every [Charge] Count consumed (max 20%)\n\n[BeforeAttack] If the main target has [VillainMark], deal +3% damage for every [Charge] (max 15%)\n\n[BeforeAttack] Deal +5% damage for every 3 Envy Reson. (max 10%, rounded down)\n\n[BeforeAttack] Base Power -12 for every Cracked Coin (max -24)\n\n[EndSkill] If this unit is a Lobotomy E.G.O::In the Name of Love and Hate Don Quixote, gain 1 [HystericGauge]
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje +([Charge]) Wagi Ataku (maks. 5)\n\n[BeforeAttack] zużywa wszystkie Liczniki [Charge], zadając +1% więcej obrażeń za każdy zużyty Licznik [Charge] (maks. 20%)\n\n[BeforeAttack] jeżeli cel główny ma [VillainMark], zadaje +3% obrażeń za każde [Charge] (maks. 15%)\n\n[BeforeAttack] +5% obrażeń za każde 3 Rezonansu Zazdrości (maks. 10%, zaokrąglone w dół)\n\n[BeforeAttack] -12 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -24)\n\n[EndSkill] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [HystericGauge]

512. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] [Charge]만큼 공격 가중치 증가 (최대 5)\n<style="highlight">- 자신에게 [NoVillain]가 있으면, 대신하여 ([Charge] + 1)만큼 공격 가중치 증가 (최대 5)</style>\n\n[BeforeAttack] 자신의 [Charge] 횟수를 전부 소모하여 소모한 [Charge] 횟수당 피해량 +<style="highlight">2</style>% (최대 <style="highlight">40</style>%)\n\n[BeforeAttack] 메인 타겟에게 [VillainMark]이 있으면, [Charge]당 피해량 +<style="highlight">5</style>% (최대 <style="highlight">25</style>%)\n<style="highlight">-  자신에게 [HystericGauge]가 있으면, 대신하여 [Charge]당 피해량 +7% (최대 35%)</style>\n\n[BeforeAttack] 질투 공명 수 2당, 피해량 +<style="highlight">7</style>% (최대 <style="highlight">21</style>%, 소수점 버림)\n\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -12 (최대 -24)\n\n[EndSkill] 로보토미 E.G.O::사랑과 증오의 이름으로 돈키호테이면, [HystericGauge] 1 얻음
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030921].levelList[level=3].desc
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain +([Charge]) Atk Weight (max 5)\n<style="highlight">- If this unit has [NoVillain], gain +([Charge] + 1) Atk Weight instead (max 5)</style>\n\n[BeforeAttack] Consume all [Charge] Count and deal +<style="highlight">2</style>% more damage for every [Charge] Count consumed (max <style="highlight">40</style>%)\n\n[BeforeAttack] If the main target has [VillainMark], deal +<style="highlight">5</style>% damage for every [Charge] (max <style="highlight">25</style>%)\n<style="highlight">- If this unit has [HystericGauge], deal +7% damage for every [Charge] instead (max 35%)</style>\n\n[BeforeAttack] Deal +<style="highlight">7</style>% damage for every 2 Envy Reson. (max <style="highlight">21</style>%, rounded down)\n\n[BeforeAttack] Base Power -12 for every Cracked Coin (max -24)\n\n[EndSkill] If this unit is a Lobotomy E.G.O::In the Name of Love and Hate Don Quixote, gain 1 [HystericGauge]
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje +([Charge]) Wagi Ataku (maks. 5)\n<style="highlight">- jeżeli ta jednostka ma [NoVillain], zamiast tego zyskuje +([Charge] + 1) Wagi Ataku (maks. 5)</style>\n\n[BeforeAttack] zużywa wszystkie Liczniki [Charge], zadając +<style="highlight">2</style>% więcej obrażeń za każdy zużyty Licznik [Charge] (maks. <style="highlight">40</style>%)\n\n[BeforeAttack] jeżeli cel główny ma [VillainMark], zadaje +<style="highlight">5</style>% obrażeń za każde [Charge] (maks. <style="highlight">25</style>%)\n<style="highlight">- jeżeli ta jednostka ma [HystericGauge], zamiast tego zadaje +7% obrażeń za każde [Charge] (maks. 35%)</style>\n\n[BeforeAttack] +<style="highlight">7</style>% obrażeń za każde 2 Rezonansu Zazdrości (maks. <style="highlight">21</style>%, zaokrąglone w dół)\n\n[BeforeAttack] -12 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -24)\n\n[EndSkill] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [HystericGauge]

513. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] [Charge]만큼 공격 가중치 증가 (최대 5)\n- 자신에게 [NoVillain]가 있으면, 대신하여 ([Charge] + 1)만큼 공격 가중치 증가 (최대 5)\n\n[BeforeAttack] 자신의 [Charge] 횟수를 전부 소모하여 소모한 [Charge] 횟수당 피해량 <style="highlight">+2.5</style>% (최대 <style="highlight">50</style>%)\n\n[BeforeAttack] 메인 타겟에게 [VillainMark]이 있으면, [Charge]당 피해량 +5% (최대 25%)\n-  자신에게 [HystericGauge]가 있으면, 대신하여 [Charge]당 피해량 +<style="highlight">10</style>% (최대 <style="highlight">50</style>%)\n\n[BeforeAttack] 질투 공명 수 2당, 피해량 <style="highlight">+10%</style> (최대 <style="highlight">30%</style>, 소수점 버림)\n\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -12 (최대 -24)\n\n[EndSkill] 로보토미 E.G.O::사랑과 증오의 이름으로 돈키호테이면, [HystericGauge] 1 얻음
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2030921].levelList[level=4].desc
   EN: [CantIdentify]\nTargets randomly\n[BeforeAttack] Gain +([Charge]) Atk Weight (max 5)\n- If this unit has [NoVillain], gain +([Charge] + 1) Atk Weight instead (max 5)\n\n[BeforeAttack] Consume all [Charge] Count and deal <style="highlight">+2.5%</style> more damage for every [Charge] Count consumed (max <style="highlight">50</style>%)\n\n[BeforeAttack] If the main target has [VillainMark], deal +5% damage for every [Charge] (max 25%)\n- If this unit has [HystericGauge], deal +<style="highlight">10</style>% damage for every [Charge] instead (max <style="highlight">50</style>%)\n\n[BeforeAttack] Deal+<style="highlight">10</style>% damage for every 2 Envy Reson. (max <style="highlight">30</style>%, rounded down)\n\n[BeforeAttack] Base Power -12 for every Cracked Coin (max -24)\n\n[EndSkill] If this unit is a Lobotomy E.G.O::In the Name of Love and Hate Don Quixote, gain 1 [HystericGauge]
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje +([Charge]) Wagi Ataku (maks. 5)\n- jeżeli ta jednostka ma [NoVillain], zamiast tego zyskuje +([Charge] + 1) Wagi Ataku (maks. 5)\n\n[BeforeAttack] zużywa wszystkie Liczniki [Charge], zadając +<style="highlight">2,5</style>% więcej obrażeń za każdy zużyty Licznik [Charge] (maks. <style="highlight">50</style>%)\n\n[BeforeAttack] jeżeli cel główny ma [VillainMark], zadaje +5% obrażeń za każde [Charge] (maks. 25%)\n- jeżeli ta jednostka ma [HystericGauge], zamiast tego zadaje +<style="highlight">10</style>% obrażeń za każde [Charge] (maks. <style="highlight">50</style>%)\n\n[BeforeAttack] +<style="highlight">10%</style> obrażeń za każde 2 Rezonansu Zazdrości (maks. <style="highlight">30%</style>, zaokrąglone w dół)\n\n[BeforeAttack] -12 do Mocy Bazowej za każdą zniszczoną Monetę (maks. -24)\n\n[EndSkill] jeżeli ta jednostka to Lobotomy E.G.O::W Imię Miłości i Nienawiści Don Quixote, zyskuje 1 [HystericGauge]

514. [AI · desc] [WinDuelEndSkill] 현재 체력 비율이 가장 낮은 아군 (2 + 질투 공명 수 / 2)명의 체력을 각자의 최대 체력 2%만큼 회복하고 정신력 5 회복 (최대 3명)\n[DefeatDuel] (질투 공명 수 x 5)만큼 보호막 얻음 (최대 20)\n[DefeatDuel] 메인 타겟에게 가하는 피해량 +100%
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031011].levelList[level=1].desc
   EN: [WinDuelEndSkill] Heal 2% HP and 5 SP each for (2 + Envy Reson. / 2) allies that have the lowest current HP percentages (max 3 units)\n[DefeatDuel] Gain (Envy Reson. x 5) Shield (max 20)\n[DefeatDuel] Deal +100% damage to the main target
   PL: [WinDuelEndSkill] leczy (2 + Rezonans Zazdrości / 2) sojuszników z najniższym aktualnym procentem HP po 2% HP i 5 SP każdego (maks. 3 jednostek)\n[DefeatDuel] zyskuje (Rezonans Zazdrości x 5) Tarczy (maks. 20)\n[DefeatDuel] zadaje +100% obrażeń celowi głównemu

515. [AI · desc] [WinDuelEndSkill] 현재 체력 비율이 가장 낮은 아군 (2 + 질투 공명 수 / 2)명의 체력을 각자의 최대 체력 <style="highlight">4</style>%만큼 회복하고 정신력 5 회복 (최대 <style="highlight">4</style>명)\n[DefeatDuel] (질투 공명 수 x 5)만큼 보호막 얻음 (최대 <style="highlight">25</style>)\n[DefeatDuel] 메인 타겟에게 가하는 피해량 +<style="highlight">150</style>%
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031011].levelList[level=3].desc
   EN: [WinDuelEndSkill] Heal <style="highlight">4</style>% HP and 5 SP each for (2 + Envy Reson. / 2) allies that have the lowest current HP percentages (max <style="highlight">4</style> units)\n[DefeatDuel] Gain (Envy Reson. x 5) Shield (max <style="highlight">25</style>)\n[DefeatDuel] Deal +<style="highlight">150</style>% damage to the main target
   PL: [WinDuelEndSkill] leczy (2 + Rezonans Zazdrości / 2) sojuszników z najniższym aktualnym procentem HP po <style="highlight">4</style>% HP i 5 SP każdego (maks. <style="highlight">4</style> jednostek)\n[DefeatDuel] zyskuje (Rezonans Zazdrości x 5) Tarczy (maks. <style="highlight">25</style>)\n[DefeatDuel] zadaje +<style="highlight">150</style>% obrażeń celowi głównemu

516. [AI · desc] [WinDuelEndSkill] 현재 체력 비율이 가장 낮은 아군 (2 + 질투 공명 수 / 2)명의 체력을 각자의 최대 체력 <style="highlight">6</style>%만큼 회복하고 정신력 5 회복 (최대 4명)\n[DefeatDuel] (질투 공명 수 x 5)만큼 보호막 얻음 (최대 <style="highlight">30</style>)\n[DefeatDuel] 메인 타겟에게 가하는 피해량 +<style="highlight">200</style>%
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031011].levelList[level=4].desc
   EN: [WinDuelEndSkill] Heal <style="highlight">6</style>% HP and 5 SP each for (2 + Envy Reson. / 2) allies that have the lowest current HP percentages (max 4 units)\n[DefeatDuel] Gain (Envy Reson. x 5) Shield (max <style="highlight">30</style>)\n[DefeatDuel] Deal +<style="highlight">200</style>% damage to the main target
   PL: [WinDuelEndSkill] leczy (2 + Rezonans Zazdrości / 2) sojuszników z najniższym aktualnym procentem HP po <style="highlight">6</style>% HP i 5 SP każdego (maks. 4 jednostek)\n[DefeatDuel] zyskuje (Rezonans Zazdrości x 5) Tarczy (maks. <style="highlight">30</style>)\n[DefeatDuel] zadaje +<style="highlight">200</style>% obrażeń celowi głównemu

517. [AI · desc] [CantIdentify]\n무작위 대상 공격\n질투 공명 수가 2 이상이면, 최종 위력 +1\n[WinDuel] 메인 타겟에게 가하는 피해량 +60%\n[DefeatDuel] (질투 공명 수 x 5)만큼 보호막 얻음 (최대 20)\n[DefeatDuel] 이 스킬의 [ResultReduction] 부여량 +1
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031021].levelList[level=1].desc
   EN: [CantIdentify]\nTargets randomly\nAt 2+ Envy Reson., Final Power +1\n[WinDuel] Deal +60% damage to the main target\n[DefeatDuel] Gain Shield equal to (Envy Reson. x 5) (max 20)\n[DefeatDuel] This Skill inflicts +1 more [ResultReduction]
   PL: [CantIdentify]\nAtakuje losowy cel\nprzy Rezonansie Zazdrości 2+ +1 do Mocy Końcowej\n[WinDuel] zadaje +60% obrażeń celowi głównemu\n[DefeatDuel] zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. 20)\n[DefeatDuel] ta Umiejętność nakłada +1 więcej [ResultReduction]

518. [AI · desc] [CantIdentify]\n무작위 대상 공격\n질투 공명 수 2<style="highlight">당</style>, 최종 위력 +1 <style="highlight">(최대 2)</style>\n[WinDuel] 메인 타겟에게 가하는 피해량 +<style="highlight">80</style>%\n[DefeatDuel] (질투 공명 수 x 5)만큼 보호막 얻음 (최대 <style="highlight">25</style>)\n[DefeatDuel] 이 스킬의 [ResultReduction] 부여량 +1
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031021].levelList[level=3].desc
   EN: [CantIdentify]\nTargets randomly\nFinal Power +1 <style="highlight">for every 2 Envy Reson. (max 2)</style>\n[WinDuel] Deal +<style="highlight">80</style>% damage to the main target\n[DefeatDuel] Gain Shield equal to (Envy Reson. x 5) (max <style="highlight">25</style>)\n[DefeatDuel] This Skill inflicts +1 more [ResultReduction]
   PL: [CantIdentify]\nAtakuje losowy cel\n+1 do Mocy Końcowej <style="highlight">za każde 2 Rezonansu Zazdrości</style> <style="highlight">(maks. 2)</style>\n[WinDuel] zadaje +<style="highlight">80</style>% obrażeń celowi głównemu\n[DefeatDuel] zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. <style="highlight">25</style>)\n[DefeatDuel] ta Umiejętność nakłada +1 więcej [ResultReduction]

519. [AI · desc] [CantIdentify]\n무작위 대상 공격\n질투 공명 수 2당, 최종 위력 +1 (최대 <style="highlight">3</style>)\n[WinDuel] 메인 타겟에게 가하는 피해량 +<style="highlight">100</style>%\n[DefeatDuel] (질투 공명 수 x 5)만큼 보호막 얻음 (최대 <style="highlight">30</style>)\n[DefeatDuel] 이 스킬의 [ResultReduction] 부여량 +1
   źródło: Skills_Ego_Personality-03.json :: dataList[id=2031021].levelList[level=4].desc
   EN: [CantIdentify]\nTargets randomly\nFinal Power +1 for every 2 Envy Reson. (max <style="highlight">3</style>)\n[WinDuel] Deal +<style="highlight">100</style>% damage to the main target\n[DefeatDuel] Gain Shield equal to (Envy Reson. x 5) (max <style="highlight">30</style>)\n[DefeatDuel] This Skill inflicts +1 more [ResultReduction]
   PL: [CantIdentify]\nAtakuje losowy cel\n+1 do Mocy Końcowej za każde 2 Rezonansu Zazdrości (maks. <style="highlight">3</style>)\n[WinDuel] zadaje +<style="highlight">100</style>% obrażeń celowi głównemu\n[DefeatDuel] zyskuje Tarczę równą (Rezonans Zazdrości x 5) (maks. <style="highlight">30</style>)\n[DefeatDuel] ta Umiejętność nakłada +1 więcej [ResultReduction]

520. [AI · desc] <style="highlight">대상의 현재 체력이 최대 체력의 25% 미만이면, 피해량 +40%\n[BeforeAttack] 최대 공명수가 4 이상이면, 공격 가중치 +1\n\n[EndSkill] 다음 턴에 자신을 포함한 무작위 아군 2+ (최대 공명 수)명에게 [GainSinStockAdder] 1 부여 (최대 7명)\n[EndSkill] 공격 대상 중 흐트러짐이나 패닉 상태인 대상이 있으면, 가장 적게 보유한 E.G.O 자원 1개를 얻음. 자신의 정신력 3 회복</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040511].levelList[level=5].desc
   EN: <style="highlight">If target has less than 25% HP, deal +40% damage\n[BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n\n[EndSkill] Apply 1 [GainSinStockAdder] next turn to (2 + highest Reson.) random allies, including this unit (max 7)\n[EndSkill] If there are Staggered or Panicked units among targets, gain 1 E.G.O resource for the least-owned Affinity; heal 3 SP</style>
   PL: <style="highlight">jeżeli cel ma mniej niż 25% HP, zadaje +40% obrażeń\n[BeforeAttack] przy 4+ najwyższego Rezonansu zyskuje +1 Wagi Ataku\n\n[EndSkill] nakłada 1 [GainSinStockAdder] następnej tury na (2 + najwyższy Rezonans) losowych sojuszników, wliczając tę jednostkę (maks. 7)\n[EndSkill] jeżeli wśród celów są jednostki Przełamane lub w Panice, zyskuje 1 zasób E.G.O najmniej posiadanego Grzechu; odzyskuje 3 SP</style>

521. [AI · desc] [CantIdentify]\n무작위 대상 공격\n\n<style="highlight">대상의 현재 체력이 최대 체력의 25% 미만이면, 피해량 +40%\n[DefeatDuel] 기본 위력 -12\n[BeforeAttack] 최대 공명수가 4 이상이면, 공격 가중치 +1\n[EndSkill] 공격 대상 중 흐트러짐이나 패닉 상태인 대상이 있으면, 가장 적게 보유한 E.G.O 자원 1개를 얻음. 자신의 정신력 3 회복</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040521].levelList[level=5].desc
   EN: [CantIdentify]\nTargets randomly\n\n<style="highlight">If target has less than 25% HP, deal +40% damage\n[DefeatDuel] Base Power -12\n[BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n[EndSkill] If there are Staggered or Panicked units among targets, gain 1 E.G.O resource for the least-owned Affinity; heal 3 SP</style>
   PL: [CantIdentify]\nAtakuje losowy cel\n\n<style="highlight">jeżeli cel ma mniej niż 25% HP, zadaje +40% obrażeń\n[DefeatDuel] Moc Bazowa -12\n[BeforeAttack] przy 4+ najwyższego Rezonansu zyskuje +1 Wagi Ataku\n[EndSkill] jeżeli wśród celów są jednostki Przełamane lub w Panice, zyskuje 1 zasób E.G.O najmniej posiadanego Grzechu; odzyskuje 3 SP</style>

522. [AI · desc] [CantIdentify]\n체력이 가장 낮은 대상 우선 공격 (아군 우선 지정)\n공격 대상에 아군이 포함되어 있으면 피해량 +30%\n\n[BeforeAttack] [Breath]이 15 미만이면, 최대 체력의 10%만큼 체력을 소모하여 [Breath] 5 얻고, [Breath] 횟수 5 증가\n- 이 효과로 흐트러지거나 사망하지 않음\n\n[EndSkill] 대상이 사망했으면, 다음 턴에 [HoldingBreath] 2 얻음 (턴 당 1회). 대상이 아군이면 아래 효과 추가 발동\n- 처치된 아군으로 인해 대기 해제되거나 전투에 참여하는 아군이 [Breath] 2 얻고, [Breath] 횟수 2 증가
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=1].desc
   EN: [CantIdentify]\nPrioritizes targets with the least HP (prioritizes allies)\nIf an ally is one of this Skill's targets, deal +30% damage\n\n[BeforeAttack] At less than 15 [Breath], consume 10% HP to gain 5 [Breath] and +5 [Breath] Count\n- Cannot be Staggered or defeated due to this effect\n\n[EndSkill] If target is defeated, gain 2 [HoldingBreath] next turn. (once per turn) If the said target was an ally, activate the following as well:\n- Allies that are made to participate or are Substituted into this Encounter due to the defeated allies gain 2 [Breath] and +2 [Breath] Count
   PL: [CantIdentify]\nPriorytet ataku: cele z najniższym HP (najpierw sojusznicy)\njeżeli w celach tej Umiejętności jest sojusznik, zadaje +30% obrażeń\n\n[BeforeAttack] przy [Breath] niższym niż 15 zużywa 10% HP, by zyskać 5 [Breath] i +5 Licznika [Breath]\n- ten efekt nie powoduje Przełamania ani śmierci\n\n[EndSkill] jeżeli cel ginie, następnej tury zyskuje 2 [HoldingBreath]. (1 raz na turę) Jeżeli tym celem był sojusznik, dodatkowo uruchamia poniższe:\n- sojusznicy, którzy z powodu pokonanych sojuszników wstępują do walki lub są odsuwani do Rezerwy, zyskują 2 [Breath] i +2 Licznika [Breath]

523. [AI · desc] [CantIdentify]\n체력이 가장 낮은 대상 우선 공격 (아군 우선 지정)\n공격 대상에 아군이 포함되어 있으면 피해량 +30%\n\n[BeforeAttack] [Breath]이 15 미만이면, 최대 체력의 10%만큼 체력을 소모하여 [Breath] 5 얻고, [Breath] 횟수 5 증가\n- 이 효과로 흐트러지거나 사망하지 않음\n<style="highlight">- 공격 대상에 포함된 아군 1명당 [Breath] 1 얻음 (최대 2)</style>\n\n[EndSkill] 대상이 사망했으면, 다음 턴에 [HoldingBreath] 2 얻음 (턴 당 1회). 대상이 아군이면 아래 효과 추가 발동\n- 처치된 아군으로 인해 대기 해제되거나 전투에 참여하는 아군이 [Breath] <style="highlight">4</style> 얻고, [Breath] 횟수 2 증가\n<style="highlight">- 이 스킬로 소모한 정신력의 절반만큼 회복</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=3].desc
   EN: [CantIdentify]\nPrioritizes targets with the least HP (prioritizes allies)\nIf an ally is one of this Skill's targets, deal +30% damage\n\n[BeforeAttack] At less than 15 [Breath], consume 10% HP to gain 5 [Breath] and +5 [Breath] Count\n- Cannot be Staggered or defeated due to this effect\n<style="highlight">- Gain 1 [Breath] for every ally targeted by this Skill (max 2)</style>\n\n[EndSkill] If target is defeated, gain 2 [HoldingBreath] next turn. (once per turn) If the said target was an ally, activate the following as well:\n- Allies that are made to participate or are Substituted into this Encounter due to the defeated allies gain <style="highlight">4</style> [Breath] and +2 [Breath] Count\n<style="highlight">- Recover half of SP used by this Skill</style>
   PL: [CantIdentify]\nPriorytet ataku: cele z najniższym HP (najpierw sojusznicy)\njeżeli w celach tej Umiejętności jest sojusznik, zadaje +30% obrażeń\n\n[BeforeAttack] przy [Breath] niższym niż 15 zużywa 10% HP, by zyskać 5 [Breath] i +5 Licznika [Breath]\n- ten efekt nie powoduje Przełamania ani śmierci\n<style="highlight">- za każdego sojusznika w celach tej Umiejętności zyskuje 1 [Breath] (maks. 2)</style>\n\n[EndSkill] jeżeli cel ginie, następnej tury zyskuje 2 [HoldingBreath]. (1 raz na turę) Jeżeli tym celem był sojusznik, dodatkowo uruchamia poniższe:\n- sojusznicy, którzy z powodu pokonanych sojuszników wstępują do walki lub są odsuwani do Rezerwy, zyskują <style="highlight">4</style> [Breath] i +2 Licznika [Breath]\n<style="highlight">- odzyskuje połowę SP zużytego przez tę Umiejętność</style>

524. [AI · desc] [CantIdentify]\n체력이 가장 낮은 대상 우선 공격 (아군 우선 지정)\n공격 대상에 아군이 포함되어 있으면 피해량 +30%\n\n[BeforeAttack] [Breath]이 15 미만이면, 최대 체력의 10%만큼 체력을 소모하여 [Breath] 5 얻고, [Breath] 횟수 5 증가\n- 이 효과로 흐트러지거나 사망하지 않음\n- 공격 대상에 포함된 아군 1명당 [Breath] <style="highlight">2</style> 얻음 (최대 <style="highlight">4</style>)\n\n[EndSkill] 대상이 사망했으면, 다음 턴에 [HoldingBreath] 3 얻음 (턴 당 1회). 대상이 아군이면 아래 효과 추가 발동\n- 처치된 아군으로 인해 대기 해제되거나 전투에 참여하는 아군이 [Breath] 4 얻고, [Breath] 횟수 <style="highlight">4</style> 증가\n<style="highlight">- 이 스킬로 소모한 정신력을 회복하고, 소모한 E.G.O 자원을 속성 별로 1개씩 얻음</style>
   źródło: Skills_Ego_Personality-04.json :: dataList[id=2040821].levelList[level=4].desc
   EN: [CantIdentify]\nPrioritizes targets with the least HP (prioritizes allies)\nIf an ally is one of this Skill's targets, deal +30% damage\n\n[BeforeAttack] At less than 15 [Breath], consume 10% HP to gain 5 [Breath] and +5 [Breath] Count\n- Cannot be Staggered or defeated due to this effect\n- Gain <style="highlight">2</style> [Breath] for every ally targeted by this Skill (max <style="highlight">4</style>)\n\n[EndSkill] If target is defeated, gain 3 [HoldingBreath] next turn. (once per turn) If the said target was an ally, activate the following as well:\n- Allies that are made to participate or are Substituted into this Encounter due to the defeated allies gain 4 [Breath] and +<style="highlight">4</style> [Breath] Count\n<style="highlight">- Recover SP used by this Skill and regain 1 of each E.G.O resources consumed</style>
   PL: [CantIdentify]\nPriorytet ataku: cele z najniższym HP (najpierw sojusznicy)\njeżeli w celach tej Umiejętności jest sojusznik, zadaje +30% obrażeń\n\n[BeforeAttack] przy [Breath] niższym niż 15 zużywa 10% HP, by zyskać 5 [Breath] i +5 Licznika [Breath]\n- ten efekt nie powoduje Przełamania ani śmierci\n- za każdego sojusznika w celach tej Umiejętności zyskuje <style="highlight">2</style> [Breath] (maks. <style="highlight">4</style>)\n\n[EndSkill] jeżeli cel ginie, następnej tury zyskuje 3 [HoldingBreath]. (1 raz na turę) Jeżeli tym celem był sojusznik, dodatkowo uruchamia poniższe:\n- sojusznicy, którzy z powodu pokonanych sojuszników wstępują do walki lub są odsuwani do Rezerwy, zyskują 4 [Breath] i +<style="highlight">4</style> Licznika [Breath]\n<style="highlight">- odzyskuje SP zużyte przez tę Umiejętność i odzyskuje po 1 każdym zużytym zasobie E.G.O</style>

525. [AI · desc] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 대상에게 흐트러짐 구간이 없는 경우,\n최종 흐트러짐 손상의 (6 + 2x(분노 완전 공명 수))%만큼 분노 피해를 줌
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nIf target does not have a Stagger Threshold upon [VibrationExplosion],\nDeal Wrath Damage by (6 + 2x(Wrath A-Reson.))% of the final Stagger Threshold raised
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion]\njeżeli cel nie ma Progu Przełamania podczas [VibrationExplosion],\nzadaje obrażenia Gniewu równe (6 + 2x(Absolutnego Rezonansu Gniewu))% podniesionego Progu Przełamania

526. [AI · desc] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 대상에게 흐트러짐 구간이 없는 경우,\n최종 흐트러짐 손상의 (12 + 3x(분노 완전 공명 수))%만큼 분노 피해를 줌.
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050511].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nIf target does not have a Stagger Threshold upon [VibrationExplosion],\nDeal Wrath Damage by (12 + 3x(Wrath A-Reson.))% of the final Stagger Threshold raised.
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion]\njeżeli cel nie ma Progu Przełamania podczas [VibrationExplosion],\nzadaje obrażenia Gniewu równe (12 + 3x(Absolutnego Rezonansu Gniewu))% podniesionego Progu Przełamania.

527. [AI · desc] [OnSucceedAttack] 진동 폭발.\n진동 폭발 시 진동 수치의 30%만큼 흐트러짐 손상 증가.\n진동 횟수 1 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050521].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion].\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 30% of [Vibration] on target.\nReduce [Vibration] Count by 1
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion].\npodniesienie Progu Przełamania przez [VibrationExplosion] zwiększa się o 30% [Vibration] celu.\nzmniejsza Licznik [Vibration] o 1

528. [AI · desc] [OnSucceedAttack] 진동 폭발.\n진동 폭발 시 진동 수치의 40%만큼 흐트러짐 손상 증가.\n진동 폭발 시 대상에게 흐트러짐 구간이 없는 경우,\n최종 흐트러짐 손상의 (6 + 2x(분노 완전 공명 수))%만큼 분노 피해를 줌.\n진동 횟수 1 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050521].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 40% of [Vibration] on target.\nIf target does not have a Stagger Threshold upon [VibrationExplosion],\nDeal Wrath Damage by (6 + 2x(Wrath A-Reson.))% of the final Stagger Threshold raised\nReduce [Vibration] Count by 1
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion]\npodniesienie Progu Przełamania przez [VibrationExplosion] zwiększa się o 40% [Vibration] celu.\njeżeli cel nie ma Progu Przełamania podczas [VibrationExplosion],\nzadaje obrażenia Gniewu równe (6 + 2x(Absolutnego Rezonansu Gniewu))% podniesionego Progu Przełamania\nzmniejsza Licznik [Vibration] o 1

529. [AI · desc] [OnSucceedAttack] 진동 폭발.\n진동 폭발 시 진동 수치의 50%만큼 흐트러짐 손상 증가.\n진동 폭발 시 대상에게 흐트러짐 구간이 없는 경우,\n최종 흐트러짐 손상의 (12 + 3x(분노 완전 공명 수))%만큼 분노 피해를 줌.\n진동 횟수 1 감소
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050521].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 50% of [Vibration] on target.\nIf target does not have a Stagger Threshold upon [VibrationExplosion],\nDeal Wrath Damage by (12 + 3x(Wrath A-Reson.))% of the final Stagger Threshold raised\nReduce [Vibration] Count by 1
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion]\npodniesienie Progu Przełamania przez [VibrationExplosion] zwiększa się o 50% [Vibration] celu.\njeżeli cel nie ma Progu Przełamania podczas [VibrationExplosion],\nzadaje obrażenia Gniewu równe (12 + 3x(Absolutnego Rezonansu Gniewu))% podniesionego Progu Przełamania\nzmniejsza Licznik [Vibration] o 1

530. [AI · desc] [BeforeAttack] 자신의 [Charge] 횟수 8 증가\n[EndSkill] 자신을 제외하고 [Charge] 횟수가 가장 낮은 아군 1명의 [Charge] 횟수 8 증가\n- (최대 질투 공명 수 - 2)만큼 부여 대상 수 증가 (최대 3)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050611].levelList[level=1].desc
   EN: [BeforeAttack] Gain +8 [Charge] Count\n[EndSkill] Apply +8 [Charge] Count to 1 other ally that has the least [Charge] Count\n- Number of affected allies grows by (highest Envy Reson. - 2) (max 3)
   PL: [BeforeAttack] zyskuje +8 Licznika [Charge]\n[EndSkill] nakłada +8 Licznika [Charge] na 1 innego sojusznika z najniższym Licznikiem [Charge]\n- liczba objętych sojuszników rośnie o (Absolutnego Rezonansu Zazdrości - 2) (maks. 3)

531. [AI · desc] [BeforeAttack] 자신의 [Charge] 횟수 8 증가\n[EndSkill] 자신을 제외하고 [Charge] 횟수가 가장 낮은 아군 1명의 [Charge] 횟수 8 증가\n- (최대 질투 공명 수 - 2)만큼 부여 대상 수 증가 (최대 4)\n- 최대 질투 공명 수가 4 이상이면, 자신과 부여 대상에게 [VioletDamageUp] 1 부여
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050611].levelList[level=3].desc
   EN: [BeforeAttack] Gain +8 [Charge] Count\n[EndSkill] Apply +8 [Charge] Count to 1 other ally that has the least [Charge] Count\n- Number of affected allies grows by (highest Envy Reson. - 2) (max 4)\n- At 4+ (highest Envy Reson.), apply 1 [VioletDamageUp] to self and all affected allies
   PL: [BeforeAttack] zyskuje +8 Licznika [Charge]\n[EndSkill] nakłada +8 Licznika [Charge] na 1 innego sojusznika z najniższym Licznikiem [Charge]\n- liczba objętych sojuszników rośnie o (Absolutnego Rezonansu Zazdrości - 2) (maks. 4)\n- przy Absolutnym Rezonansie Zazdrości 4+ nakłada 1 [VioletDamageUp] na tę jednostkę i objętych sojuszników

532. [AI · desc] [BeforeAttack] 자신의 [Charge] 횟수 12 증가\n[EndSkill] 자신을 제외하고 [Charge] 횟수가 가장 낮은 아군 1명의 [Charge] 횟수 8 증가\n- (최대 질투 공명 수 - 2)만큼 부여 대상 수 증가 (최대 <style="highlight">5</style>)\n- 최대 질투 공명 수가 4 이상이면, 자신과 부여 대상에게 [VioletDamageUp] 1 부여\n<style="highlight">- 최대 질투 공명 수가 6 이상이면, 자신과 부여 대상에게 [VioletDamageUp] 1 부여</style>
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050611].levelList[level=4].desc
   EN: [BeforeAttack] Gain +12 [Charge] Count\n[EndSkill] Apply +8 [Charge] Count to 1 other ally that has the least [Charge] Count\n- Number of affected allies grows by (highest Envy Reson. - 2) (max <style="highlight">5</style>)\n- At 4+ (highest Envy Reson.), apply 1 [VioletDamageUp] to self and all affected allies\n<style="highlight">- At 6+ (highest Envy Reson.), apply 1 [VioletDamageUp] to self and all affected allies</style>
   PL: [BeforeAttack] zyskuje +12 Licznika [Charge]\n[EndSkill] nakłada +8 Licznika [Charge] na 1 innego sojusznika z najniższym Licznikiem [Charge]\n- liczba objętych sojuszników rośnie o (Absolutnego Rezonansu Zazdrości - 2) (maks. <style="highlight">5</style>)\n- przy Absolutnym Rezonansie Zazdrości 4+ nakłada 1 [VioletDamageUp] na tę jednostkę i objętych sojuszników\n<style="highlight">- przy Absolutnym Rezonansie Zazdrości 6+ nakłada 1 [VioletDamageUp] na tę jednostkę i objętych sojuszników</style>

533. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[BeforeAttack] 자신의 [Charge] 횟수가 10이상이면, [Charge] 횟수를 최대 20 소모하여 소모한 [Charge] 횟수 1 당 피해량 +2% (최대 40%)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050621].levelList[level=1].desc
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain Atk Weight equal to (highest Envy Reson. - 2) (max 2)\n[BeforeAttack] If this unit has 10+ [Charge] Count, spend up to 20 [Charge] Count; deal +2% damage for every [Charge] Count consumed (max 40%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje Wagi Ataku równą (Absolutnego Rezonansu Zazdrości - 2) (maks. 2)\n[BeforeAttack] przy 10+ Licznika [Charge] zużywa do 20 Licznika [Charge], zadając +2% obrażeń za każdy 1 zużyty Licznik [Charge] (maks. 40%)

534. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 <style="highlight">3</style>)\n[BeforeAttack] 자신의 [Charge] 횟수가 10이상이면, [Charge] 횟수를 최대 20 소모하여 소모한 [Charge] 횟수 1 당 피해량 +<style="highlight">2.5</style>% (최대 <style="highlight">50</style>%)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050621].levelList[level=3].desc
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain Atk Weight equal to (highest Envy Reson. - 2) (max <style="highlight">3</style>)\n[BeforeAttack] If this unit has 10+ [Charge] Count, spend up to 20 [Charge] Count; deal +<style="highlight">2.5</style>% damage for every [Charge] Count consumed (max <style="highlight">50</style>%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje Wagi Ataku równą (Absolutnego Rezonansu Zazdrości - 2) (maks. <style="highlight">3</style>)\n[BeforeAttack] przy 10+ Licznika [Charge] zużywa do 20 Licznika [Charge], zadając +<style="highlight">2,5</style>% obrażeń za każdy 1 zużyty Licznik [Charge] (maks. <style="highlight">50</style>%)

535. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (최대 질투 공명 수 - 2)만큼 공격 가중치 증가 (최대 3)\n<style="highlight">[BeforeAttack] 자신의 충전 횟수가 10 이상이면, 적중시 효과로 부여하는 효과가 2회 부여됨</style>\n[BeforeAttack] 자신의 [Charge] 횟수가 10이상이면, [Charge] 횟수를 최대 20 소모하여 소모한 [Charge] 횟수 1 당 피해량 +<style="highlight">3</style>% (최대 <style="highlight">60</style>%)
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050621].levelList[level=4].desc
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain Atk Weight equal to (highest Envy Reson. - 2) (max 3)\n<style="highlight">[BeforeAttack] At 10+ [Charge] Count, apply the effects applied from 'On Hit' twice</style>\n[BeforeAttack] If this unit has 10+ [Charge] Count, spend up to 20 [Charge] Count; deal +<style="highlight">3</style>% damage for every [Charge] Count consumed (max <style="highlight">60</style>%)
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje Wagi Ataku równą (Absolutnego Rezonansu Zazdrości - 2) (maks. 3)\n<style="highlight">[BeforeAttack] przy 10+ Licznika [Charge] efekty nakładane przy trafieniu są nakładane dwukrotnie</style>\n[BeforeAttack] przy 10+ Licznika [Charge] zużywa do 20 Licznika [Charge], zadając +<style="highlight">3</style>% obrażeń za każdy 1 zużyty Licznik [Charge] (maks. <style="highlight">60</style>%)

536. [AI · desc] 전투에서 처음 사용 시 정신력 소모량 15 감소\n- 검계 우두머리 뫼르소면, 필요한 E.G.O 자원이 분노 1, 오만 1, 질투 1 감소\n자신의 [Breath] 4당, 합 위력 +1, 피해량 +6% (각각 최대 4, 최대 12%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +60%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +120%로 적용\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 편성 순서가 가장 빠른 아군 (3 + 최대 공명 수)명의 [Breath] 횟수 4 증가\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=1].desc
   EN: When used for the first time in an Encounter, consume 15 less SP\n- If Blade Lineage Mentor Meursault used this Skill, also consume 1 fewer Wrath, Pride, and Envy E.G.O resources\n\nClash Power +1 and deal +6% damage for every 4 [Breath] on self (max 4, max 12% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +60% damage against the main target\n- Blade Lineage Mentor Meursault deals +120% damage against the main target instead\n\n[BeforeAttack] Gain +(highest Reson. / 2) Atk Weight (max 2, rounded down)\n[BeforeAttack] (3 + highest Reson.) allies with the earliest Deployment orders gain +4 [Breath] Count\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: pierwsze użycie w walce zużywa 15 mniej SP\n- jeżeli to Mentor Rodu Ostrza Meursault, wymaga odpowiednio o 1 mniej zasobów E.G.O Gniewu, Pychy i Zazdrości\nMoc Walce +1 i zadaje +6% obrażeń za każde 4 [Breath] na tej jednostce (odpowiednio maks. 4, maks. 12%)\njeżeli ta jednostka zyskała [AlcoholKimPersonal] w tej walce, zadaje +60% obrażeń głównemu celowi\n- Mentor Rodu Ostrza Meursault zadaje zamiast tego +120% obrażeń głównemu celowi\n[BeforeAttack] zyskuje (Absolutny Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)\n[BeforeAttack] (3 + Absolutny Rezonans) sojuszników z najwcześniejszą kolejnością depozyzu zyskuje +4 Licznika [Breath]\n[EndSkill] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP\n[EndSkill] zyskuje 4 [AlcoholKimPersonal] następnej tury

537. [AI · desc] 전투에서 처음 사용 시 정신력 소모량 15 감소\n- 검계 우두머리 뫼르소면, 필요한 E.G.O 자원이 분노 1, 오만 1, 질투 1 감소\n자신의 [Breath] 4당, 합 위력 +1, 피해량 +6% (각각 최대 <style="highlight">6</style>, 최대 <style="highlight">24</style>%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +<style="highlight">80</style>%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +<style="highlight">160</style>%로 적용\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 편성 순서가 가장 빠른 아군 (3 + 최대 공명 수)명의 [Breath] 횟수 4 증가\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=3].desc
   EN: When used for the first time in an Encounter, consume 15 less SP\n- If Blade Lineage Mentor Meursault used this Skill, also consume 1 fewer Wrath, Pride, and Envy E.G.O resources\n\nClash Power +1 and deal +6% damage for every 4 [Breath] on self (max <style="highlight">6</style>, max <style="highlight">24</style>% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +<style="highlight">80</style>% damage against the main target\n- Blade Lineage Mentor Meursault deals +<style="highlight">160</style>% damage against the main target instead\n\n[BeforeAttack] Gain +(highest Reson. / 2) Atk Weight (max 2, rounded down)\n[BeforeAttack] (3 + highest Reson.) allies with the earliest Deployment orders gain +4 [Breath] Count\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: pierwsze użycie w walce zużywa 15 mniej SP\n- jeżeli to Mentor Rodu Ostrza Meursault, wymaga odpowiednio o 1 mniej zasobów E.G.O Gniewu, Pychy i Zazdrości\nMoc Walce +1 i zadaje +6% obrażeń za każde 4 [Breath] na tej jednostce (odpowiednio maks. <style="highlight">6</style>, maks. <style="highlight">24</style>%)\njeżeli ta jednostka zyskała [AlcoholKimPersonal] w tej walce, zadaje +<style="highlight">80</style>% obrażeń głównemu celowi\n- Mentor Rodu Ostrza Meursault zadaje zamiast tego +<style="highlight">160</style>% obrażeń głównemu celowi\n[BeforeAttack] zyskuje (Absolutny Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)\n[BeforeAttack] (3 + Absolutny Rezonans) sojuszników z najwcześniejszą kolejnością depozyzu zyskuje +4 Licznika [Breath]\n[EndSkill] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP\n[EndSkill] zyskuje 4 [AlcoholKimPersonal] następnej tury

538. [AI · desc] 전투에서 처음 사용 시 정신력 소모량 15 감소\n- 검계 우두머리 뫼르소면, 필요한 E.G.O 자원이 분노 1, 오만 1, 질투 1 감소\n자신의 [Breath] 4당, 합 위력 +1, 피해량 +6% (각각 최대 <style="highlight">8</style>, 최대 <style="highlight">30</style>%)\n이번 전투에서 [AlcoholKimPersonal]를 얻었으면, 메인 타겟에게 가하는 피해량 +<style="highlight">100</style>%\n- 검계 우두머리 뫼르소면, 해당 효과가 피해량 +<style="highlight">200</style>%로 적용\n[BeforeAttack] (최대 공명 수 / 2)만큼 공격 가중치 증가 (최대 2, 소수점 버림)\n[BeforeAttack] 편성 순서가 가장 빠른 아군 (3 + 최대 공명 수)명의 [Breath] 횟수 4 증가\n[EndSkill] 자신을 제외한 정신력이 가장 낮은 검계 소속 아군 인격 4명의 정신력 10 회복\n[EndSkill] 다음 턴에 [AlcoholKimPersonal] 4 얻음
   źródło: Skills_Ego_Personality-05.json :: dataList[id=2050911].levelList[level=4].desc
   EN: When used for the first time in an Encounter, consume 15 less SP\n- If Blade Lineage Mentor Meursault used this Skill, also consume 1 fewer Wrath, Pride, and Envy E.G.O resources\n\nClash Power +1 and deal +6% damage for every 4 [Breath] on self (max <style="highlight">8</style>, max <style="highlight">30</style>% respectively)\n\nIf this unit gained [AlcoholKimPersonal] during this Encounter, deal +<style="highlight">100</style>% damage against the main target\n- Blade Lineage Mentor Meursault deals +<style="highlight">200</style>% damage against the main target instead\n\n[BeforeAttack] Gain +(highest Reson. / 2) Atk Weight (max 2, rounded down)\n[BeforeAttack] (3 + highest Reson.) allies with the earliest Deployment orders gain +4 [Breath] Count\n[EndSkill] 4 other allied Blade Lineage Identities that have the lowest SP heal 10 SP\n[EndSkill] Gain 4 [AlcoholKimPersonal] next turn
   PL: pierwsze użycie w walce zużywa 15 mniej SP\n- jeżeli to Mentor Rodu Ostrza Meursault, wymaga odpowiednio o 1 mniej zasobów E.G.O Gniewu, Pychy i Zazdrości\nMoc Walce +1 i zadaje +6% obrażeń za każde 4 [Breath] na tej jednostce (odpowiednio maks. <style="highlight">8</style>, maks. <style="highlight">30</style>%)\njeżeli ta jednostka zyskała [AlcoholKimPersonal] w tej walce, zadaje +<style="highlight">100</style>% obrażeń głównemu celowi\n- Mentor Rodu Ostrza Meursault zadaje zamiast tego +<style="highlight">200</style>% obrażeń głównemu celowi\n[BeforeAttack] zyskuje (Absolutny Rezonans / 2) Wagi Ataku (maks. 2, zaokrąglone w dół)\n[BeforeAttack] (3 + Absolutny Rezonans) sojuszników z najwcześniejszą kolejnością depozyzu zyskuje +4 Licznika [Breath]\n[EndSkill] 4 innych sojuszników Tożsamości Rodu Ostrza z najniższym SP odzyskuje 10 SP\n[EndSkill] zyskuje 4 [AlcoholKimPersonal] następnej tury

539. [AI · desc] 이 스킬의 최종 위력만큼 자신이 고정 피해를 받음\n- 이 피해로 흐트러지거나 체력이 1 미만으로 감소하지 않음
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060811].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: This unit takes fixed damage by this Skill's Final Power\n- This damage does not Stagger or reduce this unit's HP below 1
   PL: ta jednostka otrzymuje obrażenia stałe równe Mocy Końcowej tej Umiejętności\n- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1

540. [AI · desc] 이 스킬의 최종 위력만큼 자신이 고정 피해를 받음\n- 이 피해로 흐트러지거나 체력이 1 미만으로 감소하지 않음<style="highlight"></style>
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060811].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2060811].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: This unit takes fixed damage by this Skill's Final Power\n- This damage does not Stagger or reduce this unit's HP below 1<style="highlight"></style>
   PL: ta jednostka otrzymuje obrażenia stałe równe Mocy Końcowej tej Umiejętności\n- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1<style="highlight"></style>

541. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 다음 턴에 [Binding] 20, [ForwardToTheKing] 1, [Enhancement] 2 얻음\n[EndSkill] 다음 턴에 편성 순으로 자신을 제외한 아군 2명에게 [Binding] 20, [Enhancement] 3 부여\n- (우울 또는 오만 중 높은 공명 수 - 2)만큼 부여 대상 수 증가 (최대 2명)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=1].desc
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Next turn, gain 20 [Binding], 1 [ForwardToTheKing], and 2 [Enhancement]\n[EndSkill] Next turn, apply 20 [Binding] and 3 [Enhancement] to 2 other allies in the order of Deployment\n- The number of affected allies grows by (highest Gloom or Pride Reson. - 2) (max 2)
   PL: [CantIdentify]\nAtakuje losowy cel\n[EndSkill] następnej tury zyskuje 20 [Binding], 1 [ForwardToTheKing] i 2 [Enhancement]\n[EndSkill] następnej tury nakłada 20 [Binding] i 3 [Enhancement] na 2 innych sojuszników według kolejności depozyzu\n- liczba objętych sojuszników rośnie o (wyższego z Rezonansów Przygnębienia lub Pychy - 2) (maks. 2 sojuszników)

542. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 다음 턴에 [Binding] 20, [ForwardToTheKing] 1, [Enhancement] 2 얻음\n[EndSkill] 다음 턴에 편성 순으로 자신을 제외한 아군 2명에게 [Binding] 20, [Enhancement] 3, <style="highlight">[AzureDamageUp]</style> 1 부여\n- (우울 또는 오만 중 높은 공명 수 - 2)만큼 부여 대상 수 증가 (최대 <style="highlight">3</style>명)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=3].desc
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Next turn, gain 20 [Binding], 1 [ForwardToTheKing], and 2 [Enhancement]\n[EndSkill] Next turn, apply 20 [Binding], 3 [Enhancement], and 1 <style="highlight">[AzureDamageUp]</style> to 2 other allies in the order of Deployment\n- The number of affected allies grows by (highest Gloom or Pride Reson. - 2) (max <style="highlight">3</style>)
   PL: [CantIdentify]\nAtakuje losowy cel\n[EndSkill] następnej tury zyskuje 20 [Binding], 1 [ForwardToTheKing] i 2 [Enhancement]\n[EndSkill] następnej tury nakłada 20 [Binding], 3 [Enhancement] i 1 <style="highlight">[AzureDamageUp]</style> na 2 innych sojuszników według kolejności depozyzu\n- liczba objętych sojuszników rośnie o (wyższego z Rezonansów Przygnębienia lub Pychy - 2) (maks. <style="highlight">3</style> sojuszników)

543. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 다음 턴에 [Binding] 20, [ForwardToTheKing] 1, [Enhancement] 3 얻음\n[EndSkill] 다음 턴에 편성 순으로 자신을 제외한 아군 2명에게 [Binding] 20, [Enhancement] 3, [AzureDamageUp] <style="highlight">2</style> 부여\n- (우울 또는 오만 중 높은 공명 수 - 2)만큼 부여 대상 수 증가 (최대 <style="highlight">4</style>명)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070621].levelList[level=4].desc
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Next turn, gain 20 [Binding], 1 [ForwardToTheKing], and 3 [Enhancement]\n[EndSkill] Next turn, apply 20 [Binding], 3 [Enhancement], and <style="highlight">2</style> [AzureDamageUp] to 2 other allies in the order of Deployment\n- The number of affected allies grows by (highest Gloom or Pride Reson. - 2) (max <style="highlight">4</style>)
   PL: [CantIdentify]\nAtakuje losowy cel\n[EndSkill] następnej tury zyskuje 20 [Binding], 1 [ForwardToTheKing] i 3 [Enhancement]\n[EndSkill] następnej tury nakłada 20 [Binding], 3 [Enhancement] i <style="highlight">2</style> [AzureDamageUp] na 2 innych sojuszników według kolejności depozyzu\n- liczba objętych sojuszników rośnie o (wyższego z Rezonansów Przygnębienia lub Pychy - 2) (maks. <style="highlight">4</style> sojuszników)

544. [AI · desc] [BeforeAttack] (최대 공명 수 + 1)만큼 자신의 [Charge] 횟수 증가 (최대 7)\n- 질투 공명이 4 이상이면, 대신 자신의 [Charge] 횟수 7 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 충전 횟수 1당, 피해량 +2% (최대 30%)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=1].desc
   EN: [BeforeAttack] Gain +(highest Reson. + 1) [Charge] Count (max 7)\n- At 4+ Envy Reson., gain +7 [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +2% damage for every [Charge] Count consumed (max 30%)
   PL: [BeforeAttack] zyskuje (najwyższy Rezonans + 1) Licznika [Charge] (maks. 7)\n- przy Rezonansie Zazdrości 4+ zamiast tego zyskuje +7 Licznika [Charge]\n[BeforeAttack] zużywa wszystkie Liczniki [Charge] tej jednostki. zadaje +2% obrażeń za każde 1 zużyty Licznik [Charge] (maks. 30%)

545. [AI · desc] [BeforeAttack] (최대 공명 수 + 1)만큼 자신의 [Charge] 횟수 증가 (최대 7)\n- 질투 공명이 4 이상이면, 대신 자신의 [Charge] 횟수 7 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 충전 횟수 1당, 피해량 +3% (최대 45%)\n<style="highlight">- [Charge] 횟수를 5 이상 소모했다면, 기본 위력 +1</style>
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=3].desc
   EN: [BeforeAttack] Gain +(highest Reson. + 1) [Charge] Count (max 7)\n- At 4+ Envy Reson., gain +7 [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +3% damage for every [Charge] Count consumed (max 45%)\n<style="highlight">- If this consumed 5+ [Charge] Count, Base Power +1</style>
   PL: [BeforeAttack] zyskuje (najwyższy Rezonans + 1) Licznika [Charge] (maks. 7)\n- przy Rezonansie Zazdrości 4+ zamiast tego zyskuje +7 Licznika [Charge]\n[BeforeAttack] zużywa wszystkie Liczniki [Charge] tej jednostki. zadaje +3% obrażeń za każde 1 zużyty Licznik [Charge] (maks. 45%)\n<style="highlight">- przy zużyciu 5+ Licznika [Charge] Moc Bazowa +1</style>

546. [AI · desc] <style="highlight">메인 타겟의 [Combustion] 6당, 코인 위력 +1 (최대 3)</style>\n[BeforeAttack] (최대 공명 수 + 1)만큼 자신의 [Charge] 횟수 증가 (최대 7)\n- 질투 공명이 4 이상이면, 대신 자신의 [Charge] 횟수 7 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 충전 횟수 1당, 피해량 +3% (최대 45%)\n- [Charge] 횟수를 5 이상 소모했다면, 기본 위력 +1
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070911].levelList[level=4].desc
   EN: <style="highlight">Coin Power +1 for every 6 [Combustion] on the main target (max 3)</style>\n[BeforeAttack] Gain +(highest Reson. + 1) [Charge] Count (max 7)\n- At 4+ Envy Reson., gain +7 [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +3% damage for every [Charge] Count consumed (max 45%)\n- If this consumed 5+ [Charge] Count, Base Power +1
   PL: <style="highlight">Moc Monety +1 za każde 6 [Combustion] głównego celu (maks. 3)</style>\n[BeforeAttack] zyskuje (najwyższy Rezonans + 1) Licznika [Charge] (maks. 7)\n- przy Rezonansie Zazdrości 4+ zamiast tego zyskuje +7 Licznika [Charge]\n[BeforeAttack] zużywa wszystkie Liczniki [Charge] tej jednostki. zadaje +3% obrażeń za każde 1 zużyty Licznik [Charge] (maks. 45%)\n- przy zużyciu 5+ Licznika [Charge] Moc Bazowa +1

547. [AI · desc] [CantIdentify]\n체력이 가장 높은 대상 우선 공격\n[BeforeAttack] 자신의 [Charge] 횟수가 10 미만이면, 최대 체력의 10%만큼 피해를 입고 자신의 [Charge] 횟수 10 증가\n(이 효과로 사망하거나 흐트러짐이 발생하지 않음)\n[BeforeAttack] (최대 공명 수 + 1)만큼 자신의 [Charge] 횟수 증가 (최대 8)\n- 질투 공명이 5 이상이면, 대신 자신의 [Charge] 횟수 8 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 [Charge] 횟수 1당, 피해량 +3% (최대 50%)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=1].desc
   EN: [CantIdentify]\nPrioritizes targets with the most HP\n[BeforeAttack] At less than 10 [Charge] Count, take 10% HP damage and gain +10 [Charge] Count\n(this effect does not kill or Stagger this unit)\n[BeforeAttack] Gain +(highest Reson. + 1) [Charge] Count (max 8)\n- At 5+ Envy Reson., gain +8 [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +3% damage for every [Charge] Count consumed (max 50%)
   PL: [CantIdentify]\nPriorytet ataku: cele z najwyższym HP\n[BeforeAttack] przy Liczniku [Charge] niższym niż 10 otrzymuje obrażenia równe 10% Maks. HP i zyskuje +10 Licznika [Charge]\n(ten efekt nie powoduje śmierci ani Przełamania)\n[BeforeAttack] zyskuje (najwyższy Rezonans + 1) Licznika [Charge] (maks. 8)\n- przy Rezonansie Zazdrości 5+ zamiast tego zyskuje +8 Licznika [Charge]\n[BeforeAttack] zużywa wszystkie Liczniki [Charge] tej jednostki. zadaje +3% obrażeń za każde 1 zużyty Licznik [Charge] (maks. 50%)

548. [AI · desc] [CantIdentify]\n체력이 가장 높은 대상 우선 공격\n[BeforeAttack] 자신의 [Charge] 횟수가 10 미만이면, 최대 체력의 10%만큼 피해를 입고 자신의 [Charge] 횟수 10 증가\n(이 효과로 사망하거나 흐트러짐이 발생하지 않음)\n[BeforeAttack] (최대 공명 수 + <style="highlight">2</style>)만큼 자신의 [Charge] 횟수 증가 (최대 8)\n- 질투 공명이 5 이상이면, 대신 자신의 [Charge] 횟수 8 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 [Charge] 횟수 1당, 피해량 +3% (최대 <style="highlight">55%</style>)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=3].desc
   EN: [CantIdentify]\nPrioritizes targets with the most HP\n[BeforeAttack] At less than 10 [Charge] Count, take 10% HP damage and gain +10 [Charge] Count\n(this effect does not kill or Stagger this unit)\n[BeforeAttack] Gain +(highest Reson. + <style="highlight">2</style>) [Charge] Count (max 8)\n- At 5+ Envy Reson., gain +8 [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +3% damage for every [Charge] Count consumed (max <style="highlight">55</style>%)
   PL: [CantIdentify]\nPriorytet ataku: cele z najwyższym HP\n[BeforeAttack] przy Liczniku [Charge] niższym niż 10 otrzymuje obrażenia równe 10% Maks. HP i zyskuje +10 Licznika [Charge]\n(ten efekt nie powoduje śmierci ani Przełamania)\n[BeforeAttack] zyskuje (najwyższy Rezonans + <style="highlight">2</style>) Licznika [Charge] (maks. 8)\n- przy Rezonansie Zazdrości 5+ zamiast tego zyskuje +8 Licznika [Charge]\n[BeforeAttack] zużywa wszystkie Liczniki [Charge] tej jednostki. zadaje +3% obrażeń za każde 1 zużyty Licznik [Charge] (maks. <style="highlight">55%</style>)

549. [AI · desc] [CantIdentify]\n체력이 가장 높은 대상 우선 공격\n<style="highlight">메인 타겟의 [Combustion] 6당, 코인 위력 +1 (최대 3)</style>\n[BeforeAttack] 자신의 [Charge] 횟수가 10 미만이면, 최대 체력의 10%만큼 피해를 입고 자신의 [Charge] 횟수 10 증가\n(이 효과로 사망하거나 흐트러짐이 발생하지 않음)\n[BeforeAttack] (최대 공명 수 + <style="highlight">3</style>)만큼 자신의 [Charge] 횟수 증가 (최대 <style="highlight">10</style>)\n- 질투 공명이 5 이상이면, 대신 자신의 [Charge] 횟수 <style="highlight">10</style> 증가\n[BeforeAttack] 자신의 [Charge] 횟수를 모두 소모. 소모한 [Charge] 횟수 1당, 피해량 +3% (최대 <style="highlight">60%</style>)
   źródło: Skills_Ego_Personality-07.json :: dataList[id=2070921].levelList[level=4].desc
   EN: [CantIdentify]\nPrioritizes targets with the most HP\n<style="highlight">Coin Power +1 for every 6 [Combustion] on the main target (max 3)</style>\n[BeforeAttack] At less than 10 [Charge] Count, take 10% HP damage and gain +10 [Charge] Count\n(this effect does not kill or Stagger this unit)\n[BeforeAttack] Gain +(highest Reson. + <style="highlight">3</style>) [Charge] Count (max <style="highlight">10</style>)\n- At 5+ Envy Reson., gain +<style="highlight">10</style> [Charge] Count instead\n[BeforeAttack] Consume all [Charge] Count on self. Deal +3% damage for every [Charge] Count consumed (max <style="highlight">60</style>%)
   PL: [CantIdentify]\nPriorytet ataku: cele z najwyższym HP\n<style="highlight">Moc Monety +1 za każde 6 [Combustion] głównego celu (maks. 3)</style>\n[BeforeAttack] przy Liczniku [Charge] niższym niż 10 otrzymuje obrażenia równe 10% Maks. HP i zyskuje +10 Licznika [Charge]\n(ten efekt nie powoduje śmierci ani Przełamania)\n[BeforeAttack] zyskuje (najwyższy Rezonans + <style="highlight">3</style>) Licznika [Charge] (maks. <style="highlight">10</style>)\n- przy Rezonansie Zazdrości 5+ zamiast tego zyskuje <style="highlight">+10</style> Licznika [Charge]\n[BeforeAttack] zużywa wszystkie Liczniki [Charge] tej jednostki. zadaje +3% obrażeń za każde 1 zużyty Licznik [Charge] (maks. <style="highlight">60</style>%)

550. [AI · desc] <style="highlight">[OnSucceedAttack] 우울 공명 4 이상이면, [AzureTakeDamageUp] 1 부여</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: <style="highlight">[OnSucceedAttack] At 4+ Gloom Reson., inflict 1 [AzureTakeDamageUp]</style>
   PL: <style="highlight">[OnSucceedAttack] przy Rezonansie Przygnębienia 4+ nakłada 1 [AzureTakeDamageUp]</style>

551. [AI · desc] [BeforeAttack] 최대 공명이 4 이상이면, 공격 가중치 +1\n<style="highlight">- 해당 공명이 우울 공명이면, 공격 가중치 +1</style>\n[EndSkill] 현재 체력 비율이 가장 낮은 아군 2명이 최대 체력의 (<style="highlight">10</style> + (메인 공격 대상의 [Sinking]과 [Sinking] 횟수의 합) / 3)%만큼 체력 회복 (최대 15% 회복)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=3].desc
   EN: [BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n<style="highlight">- If the said Reson. was a Gloom Reson., gain +1 Atk Weight</style>\n[EndSkill] Heal 2 allies with the lowest HP percentages by (<style="highlight">10</style> + ([Sinking] on the main target + [Sinking] Count on the main target)/3)% HP (max 15%)
   PL: [BeforeAttack] przy najwyższym Rezonansie 4+ Waga Ataku +1\n<style="highlight">- jeżeli ten Rezonans był Rezonansem Przygnębienia, Waga Ataku +1</style>\n[EndSkill] leczy 2 sojuszników z najniższym aktualnym procentem HP o (<style="highlight">10</style> + (Siła [Sinking] głównego celu ataku + Licznik [Sinking] głównego celu ataku) / 3)% Maks. HP (maks. 15% leczenia)

552. [AI · desc] [OnSucceedAttack] 우울 공명 4 이상이면, [AzureTakeDamageUp] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] At 4+ Gloom Reson., inflict 1 [AzureTakeDamageUp]<style="highlight"></style>
   PL: [OnSucceedAttack] przy Rezonansie Przygnębienia 4+ nakłada 1 [AzureTakeDamageUp]<style="highlight"></style>

553. [AI · desc] [BeforeAttack] 최대 공명이 4 이상이면, 공격 가중치 +1\n- 해당 공명이 우울 공명이면, 공격 가중치 +1\n[EndSkill] 현재 체력 비율이 가장 낮은 아군 2명이 최대 체력의 (10 + (메인 공격 대상의 [Sinking]과 [Sinking] 횟수의 합) / 3)%만큼 체력 회복 (최대 <style="highlight">20</style>% 회복)\n<style="highlight">- 최대 공명이 우울 공명 4 이상이면, 회복량이 최대 체력의 10%만큼 증가</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080711].levelList[level=4].desc
   EN: [BeforeAttack] At 4+ highest Reson., gain +1 Atk Weight\n- If the said Reson. was a Gloom Reson., gain +1 Atk Weight\n[EndSkill] Heal 2 allies with the lowest HP percentages by (10 + ([Sinking] on the main target + [Sinking] Count on the main target)/3)% HP (max <style="highlight">20</style>%)\n<style="highlight">- If the highest Reson. was a 4+ Gloom Reson., heal 10% more of the max HP</style>
   PL: [BeforeAttack] przy najwyższym Rezonansie 4+ Waga Ataku +1\n- jeżeli ten Rezonans był Rezonansem Przygnębienia, Waga Ataku +1\n[EndSkill] leczy 2 sojuszników z najniższym aktualnym procentem HP o (10 + (Siła [Sinking] głównego celu ataku + Licznik [Sinking] głównego celu ataku) / 3)% Maks. HP (maks. <style="highlight">20</style>% leczenia)\n<style="highlight">- jeżeli najwyższy Rezonans był Rezonansem Przygnębienia 4+, leczenie rośnie o 10% Maks. HP</style>

554. [AI · desc] [OnSucceedAttack] 우울 공명 3 이상이면, [AzureTakeDamageUp] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=1].coinlist[#0].coindescs[#2].desc ; dataList[id=2080721].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] At 3+ Gloom Reson., inflict 1 [AzureTakeDamageUp]
   PL: [OnSucceedAttack] przy Rezonansie Przygnębienia 3+ nakłada 1 [AzureTakeDamageUp]

555. [AI · desc] [CantIdentify]\n[Sinking]이 가장 많은 대상 우선 공격\n[BeforeAttack] 최대 체력의 10%만큼 체력 감소 (이 효과로 흐트러짐 상태가 되지 않음)\n[EndSkill] 자신을 제외하고 현재 체력 비율이 가장 낮은 아군 3명이 최대 체력의 (5 + (메인 공격 대상의 [Sinking]과 [Sinking] 횟수의 합) / 3)%만큼 체력 회복 (최대 10% 회복)\n- 최대 공명 수가 4 이상이면 , 회복 대상 +1
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=1].desc
   EN: [CantIdentify]\nPrioritizes targets that have the most [Sinking]\n[BeforeAttack] Lose HP by 10% of Max HP (does not get Staggered due to this effect)\n[EndSkill] Heal 3 other allies with the lowest HP percentages by (5 + (([Sinking] on the main target + [Sinking] Count on the main target))/3)% HP (max 10%)\n- At 4+ highest Reson., heal 1 additional ally
   PL: [CantIdentify]\nPriorytet ataku: cel z najwyższą wartością [Sinking]\n[BeforeAttack] traci HP równe 10% Maks. HP (ten efekt nie powoduje Przełamania)\n[EndSkill] leczy 3 innych sojuszników z najniższym aktualnym procentem HP o (5 + (Siła [Sinking] głównego celu ataku + Licznik [Sinking] głównego celu ataku) / 3)% Maks. HP (maks. 10% leczenia)\n- przy najwyższym Rezonansie 4+ liczba leczonych sojuszników +1

556. [AI · desc] [CantIdentify]\n[Sinking]이 가장 많은 대상 우선 공격\n[BeforeAttack] 최대 체력의 10%만큼 체력 감소 (이 효과로 흐트러짐 상태가 되지 않음)\n[EndSkill] 자신을 제외하고 현재 체력 비율이 가장 낮은 아군 3명이 최대 체력의 (<style="highlight">10</style> + (메인 공격 대상의 [Sinking]과 [Sinking] 횟수의 합) / 3)%만큼 체력 회복 (최대 <style="highlight">15</style>% 회복)\n- 최대 공명 수가 4 이상이면 , 회복 대상 +1
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=3].desc
   EN: [CantIdentify]\nPrioritizes targets that have the most [Sinking]\n[BeforeAttack] Lose HP by 10% of Max HP (does not get Staggered due to this effect)\n[EndSkill] Heal 3 other allies with the lowest HP percentages by (<style="highlight">10</style> + ([Sinking] on the main target + [Sinking] Count on the main target)/3)% HP (max <style="highlight">15</style>%)\n- At 4+ highest Reson., heal 1 additional ally
   PL: [CantIdentify]\nPriorytet ataku: cel z najwyższą wartością [Sinking]\n[BeforeAttack] traci HP równe 10% Maks. HP (ten efekt nie powoduje Przełamania)\n[EndSkill] leczy 3 innych sojuszników z najniższym aktualnym procentem HP o (<style="highlight">10</style> + (Siła [Sinking] głównego celu ataku + Licznik [Sinking] głównego celu ataku) / 3)% Maks. HP (maks. <style="highlight">15</style>% leczenia)\n- przy najwyższym Rezonansie 4+ liczba leczonych sojuszników +1

557. [AI · desc] [OnSucceedAttack] 우울 공명 <style="highlight">3 당</style>, [AzureTakeDamageUp] 1 부여 <style="highlight">(최대 2)</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] <style="highlight">For every 3</style> Gloom Reson., inflict 1 [AzureTakeDamageUp] <style="highlight">(max 2)</style>
   PL: [OnSucceedAttack] <style="highlight">za każde 3</style> Rezonansu Przygnębienia nakłada 1 [AzureTakeDamageUp] <style="highlight">(maks. 2)</style>

558. [AI · desc] [CantIdentify]\n[Sinking]이 가장 많은 대상 우선 공격\n[BeforeAttack] 최대 체력의 10%만큼 체력 감소 (이 효과로 흐트러짐 상태가 되지 않음)\n[EndSkill] 자신을 제외하고 현재 체력 비율이 가장 낮은 아군 3명이 최대 체력의 (10 + (메인 공격 대상의 [Sinking]과 [Sinking] 횟수의 합) / 3)%만큼 체력 회복 (최대 15% 회복)\n- 최대 공명 수가 4 이상이면 , 회복 대상 +1\n<style="highlight">- 해당 공명이 우울 공명이면, 회복량이 최대 체력의 5%만큼 증가</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080721].levelList[level=4].desc
   EN: [CantIdentify]\nPrioritizes targets that have the most [Sinking]\n[BeforeAttack] Lose HP by 10% of Max HP (does not get Staggered due to this effect)\n[EndSkill] Heal 3 other allies with the lowest HP percentages by (10 + ([Sinking] on the main target + [Sinking] Count on the main target)/3)% HP (max 15%)\n- At 4+ highest Reson., heal 1 additional ally\n<style="highlight">- If the said Reson. was a Gloom Reson., heal an additional 5% HP</style>
   PL: [CantIdentify]\nPriorytet ataku: cel z najwyższą wartością [Sinking]\n[BeforeAttack] traci HP równe 10% Maks. HP (ten efekt nie powoduje Przełamania)\n[EndSkill] leczy 3 innych sojuszników z najniższym aktualnym procentem HP o (10 + (Siła [Sinking] głównego celu ataku + Licznik [Sinking] głównego celu ataku) / 3)% Maks. HP (maks. 15% leczenia)\n- przy najwyższym Rezonansie 4+ liczba leczonych sojuszników +1\n<style="highlight">- jeżeli ten Rezonans był Rezonansem Przygnębienia, leczenie rośnie dodatkowo o 5% Maks. HP</style>

559. [AI · desc] [BeforeAttack] (최대 공명 수 + 5) 만큼 자신의 [Vibration] 횟수 증가 (최대 10)\n[EndSkill] 공격 대상 중 흐트러짐, 사기저하, 패닉 상태인 대상이 있으면, 정신력 10 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=1].desc
   EN: [BeforeAttack] Gain (highest Reson. + 5) [Vibration] Count (max 10)\n[EndSkill] If there are any targets in Staggered, Low Morale, or Panic states, heal 10 SP
   PL: [BeforeAttack] zyskuje (najwyższy Rezonans + 5) Licznika [Vibration] (maks. 10)\n[EndSkill] jeżeli wśród celów ataku są jednostki Przełamane, z Niskim Moral lub w Panice, odzyskuje 10 SP

560. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [Sinking] 5 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, inflict 5 [Sinking]
   PL: [OnSucceedAttack] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, nakłada 5 [Sinking]

561. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [VibrationExplosion]. 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, trigger [VibrationExplosion]; then, reduce the target's [Vibration] Count by 2
   PL: [OnSucceedAttack] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, wyzwala [VibrationExplosion], po czym zmniejsza Licznik [Vibration] celu o 2

562. [AI · desc] <style="highlight">대상의 정신력이 0 미만이면, 0 미만의 정신력 1 당 피해량 +1% (최대 45%)</style>\n[BeforeAttack] (최대 공명 수 + 5) 만큼 자신의 [Vibration] 횟수 증가 (최대 10)\n[EndSkill] 공격 대상 중 흐트러짐, 사기저하, 패닉 상태인 대상이 있으면, 정신력 10 회복
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=3].desc
   EN: <style="highlight">If target has less than 0 SP, deal +1% damage for every SP value below 0 (max 45%)</style>\n[BeforeAttack] Gain (highest Reson. + 5) [Vibration] Count (max 10)\n[EndSkill] If there are any targets in Staggered, Low Morale, or Panic states, heal 10 SP
   PL: <style="highlight">jeżeli SP celu jest niższy niż 0, zadaje +1% obrażeń za każdy 1 punktu SP poniżej 0 (maks. 45%)</style>\n[BeforeAttack] zyskuje (najwyższy Rezonans + 5) Licznika [Vibration] (maks. 10)\n[EndSkill] jeżeli wśród celów ataku są jednostki Przełamane, z Niskim Moral lub w Panice, odzyskuje 10 SP

563. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [Sinking] 5 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, inflict 5 [Sinking]<style="highlight"></style>
   PL: [OnSucceedAttack] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, nakłada 5 [Sinking]<style="highlight"></style>

564. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [VibrationExplosion] <style="highlight">2회.</style> 대상의 [Vibration] 횟수 2 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, trigger [VibrationExplosion] <style="highlight">twice</style>; then, reduce the target's [Vibration] Count by 2
   PL: [OnSucceedAttack] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, wyzwala [VibrationExplosion] <style="highlight">2 razy.</style> po czym zmniejsza Licznik [Vibration] celu o 2

565. [AI · desc] 대상의 정신력이 0 미만이면, 0 미만의 정신력 1 당 피해량 +1% (최대 45%)\n[BeforeAttack] (최대 공명 수 + 5) 만큼 자신의 [Vibration] 횟수 증가 (최대 10)\n[EndSkill] 공격 대상 중 흐트러짐, 사기저하, 패닉 상태인 대상이 있으면, 정신력 10 회복<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080811].levelList[level=4].desc
   EN: If target has less than 0 SP, deal +1% damage for every SP value below 0 (max 45%)\n[BeforeAttack] Gain (highest Reson. + 5) [Vibration] Count (max 10)\n[EndSkill] If there are any targets in Staggered, Low Morale, or Panic states, heal 10 SP<style="highlight"></style>
   PL: jeżeli SP celu jest niższy niż 0, zadaje +1% obrażeń za każdy 1 punktu SP poniżej 0 (maks. 45%)\n[BeforeAttack] zyskuje (najwyższy Rezonans + 5) Licznika [Vibration] (maks. 10)\n[EndSkill] jeżeli wśród celów ataku są jednostki Przełamane, z Niskim Moral lub w Panice, odzyskuje 10 SP<style="highlight"></style>

566. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [Sinking] 5 부여, [Sinking] 횟수 2 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2080821].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, inflict 5 [Sinking] and +2 [Sinking] Count
   PL: [OnSucceedAttack] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, nakłada 5 [Sinking] i +2 Licznika [Sinking]

567. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2080821].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, trigger [VibrationExplosion]; then, reduce the target's [Vibration] Count by 1
   PL: [OnSucceedAttack] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, wyzwala [VibrationExplosion], po czym zmniejsza Licznik [Vibration] celu o 1

568. [AI · desc] [CantIdentify]\n무작위 대상 공격\n<style="highlight">메인 공격 대상이 흐트러짐, 사기저하, 패닉 상태면, 기본 위력 +1</style>\n[BeforeAttack] (최대 공명 수 + 5) 만큼 자신의 [Vibration] 횟수 증가 (최대 10)\n[BeforeAttack] 자신의 체력 10 회복\n<style="highlight">[EndSkill] 흐트러짐, 사기저하, 패닉 상태인 적 1명 당 정신력 5 회복</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=3].desc
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">If the main target is in Staggered, Low Morale, or Panic states, Base Power +1</style>\n[BeforeAttack] Gain (highest Reson. + 5) [Vibration] Count (max 10)\n[BeforeAttack] Heal 10 HP\n<style="highlight">[EndSkill] Heal 5 SP for every enemy that is in Staggered, Low Morale, or Panic states</style>
   PL: [CantIdentify]\nAtakuje losowy cel\n<style="highlight">jeżeli główny cel ataku jest Przełamany, z Niskim Moral lub w Panice, Moc Bazowa +1</style>\n[BeforeAttack] zyskuje (najwyższy Rezonans + 5) Licznika [Vibration] (maks. 10)\n[BeforeAttack] odzyskuje 10 HP\n<style="highlight">[EndSkill] odzyskuje 5 SP za każdego 1 wroga Przełamanego, z Niskim Moral lub w Panice</style>

569. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태가 아니면, [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] If target isn't in Staggered, Low Morale, or Panic states, trigger [VibrationExplosion]; then, reduce the target's [Vibration] Count by 1<style="highlight"></style>
   PL: [OnSucceedAttack] jeżeli cel nie jest Przełamany, z Niskim Moral ani w Panice, wyzwala [VibrationExplosion], po czym zmniejsza Licznik [Vibration] celu o 1<style="highlight"></style>

570. [AI · desc] [CantIdentify]\n무작위 대상 공격\n메인 공격 대상이 흐트러짐, 사기저하, 패닉 상태면, 기본 위력 +<style="highlight">2</style>\n[BeforeAttack] (최대 공명 수 + 5) 만큼 자신의 [Vibration] 횟수 증가 (최대 10)\n[BeforeAttack] 자신의 체력 10 회복\n[EndSkill] 흐트러짐, 사기저하, 패닉 상태인 적 1명 당 정신력 5 회복<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080821].levelList[level=4].desc
   EN: [CantIdentify]\nTargets randomly\nIf the main target is in Staggered, Low Morale, or Panic states, Base Power +<style="highlight">2</style>\n[BeforeAttack] Gain (highest Reson. + 5) [Vibration] Count (max 10)\n[BeforeAttack] Heal 10 HP\n[EndSkill] Heal 5 SP for every enemy that is in Staggered, Low Morale, or Panic states<style="highlight"></style>
   PL: [CantIdentify]\nAtakuje losowy cel\njeżeli główny cel ataku jest Przełamany, z Niskim Moral lub w Panice, Moc Bazowa +<style="highlight">2</style>\n[BeforeAttack] zyskuje (najwyższy Rezonans + 5) Licznika [Vibration] (maks. 10)\n[BeforeAttack] odzyskuje 10 HP\n[EndSkill] odzyskuje 5 SP za każdego 1 wroga Przełamanego, z Niskim Moral lub w Panice<style="highlight"></style>

571. [AI · desc] [OnSucceedAttack] 탐식 또는 우울 공명이 4 이상이면, 해당 공명 수만큼 [CentipedePoison]을 부여 (최대 4)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2080911].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2080921].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2080921].levelList[level=3].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] At 4+ Gluttony or Gloom Reson., inflict [CentipedePoison] by Reson. (max 4)
   PL: [OnSucceedAttack] przy Rezonansie Obżarstwa lub Przygnębienia 4+ nakłada [CentipedePoison] równe wartości tego Rezonansu (maks. 4)

572. [AI · desc] [OnSucceedAttack] 탐식 또는 우울 공명이 4 이상이면, 해당 공명 수만큼 [CentipedePoison]을 부여 (최대 <style="highlight">5</style>)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2080911].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=2080921].levelList[level=4].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] At 4+ Gluttony or Gloom Reson., inflict [CentipedePoison] by Reson. (max <style="highlight">5</style>)
   PL: [OnSucceedAttack] przy Rezonansie Obżarstwa lub Przygnębienia 4+ nakłada [CentipedePoison] równe wartości tego Rezonansu (maks. <style="highlight">5</style>)

573. [AI · desc] [OnSucceedAttack] 공격 대상 중 흐트러지거나 부위 파괴 또는 사망한 대상이 있으면, 공격 대상이 아닌 무작위 적 1명에게 [Sinking] 2 부여 (턴당 1회, 집중 전투인 경우, 부위를 대상 1명으로 취급)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If there are Staggered, Part broken, or killed units among the targets, inflict 2 [Sinking] against a random non-targeted enemy (once per turn; in Focused Encounters, each Part count as 1 target)
   PL: [OnSucceedAttack] jeżeli wśród celów ataku są jednostki Przełamane, ze Zniszczoną Częścią lub pokonane, nakłada 2 [Sinking] na 1 losowego wroga, który nie jest celem ataku (1 raz na turę; w walkach skupionych każda Część liczy się jako 1 cel)

574. [AI · desc] 공격 대상이 1명이면, 코인 위력 +2, 피해량 +100% (집중 전투인 경우, 본체를 기준으로 판정)\n[WhenUse] 메인 타겟의 [Sinking] 4 이상이면, 합 위력 +1\n[BeforeAttack] 메인 타겟의 우울 내성이 1을 초과하면, 초과하는 값 0.1 당 피해량 +2% (최대 10%)\n[BeforeAttack] 우울 공명이 2 이상이면, 우울 공명 1당 피해량 +5% (최대 20%)\n[EndSkill] 공격 대상이 1명 이상 사망했으면, 무작위 적 2명에게 (각 대상의 [Sinking] 위력/2)만큼 우울 피해를 줌. (최대 15. 공격 대상이고, [Sinking] 위력을 많이 보유한 순으로 적용)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=1].desc
   EN: When attacking just a single target(in Focused Encounters, a Core and its connected Parts count as a single target), Coin Power +2 and deal +100% damage\n[WhenUse] If the main target has 4+ [Sinking], Clash Power +1\n[BeforeAttack] If the main target has higher than 1 Gloom Resist., deal +2% damage for every 0.1 excess Resist. (max 10%)\n[BeforeAttack] At 2+ Gloom Reson., deal +5% damage for every Gloom Reson. (max 20%)\n[EndSkill] If 1 or more targets are killed, deal ([Sinking] Potency on each target / 2) Gloom damage against 2 random enemies (max 15; prioritizes targeted enemies with the most [Sinking] Potency)
   PL: jeżeli liczba celów ataku wynosi 1, Moc Monety +2, +100% obrażeń (w walkach skupionych ocenia się względem Rdzenia)\n[WhenUse] jeżeli główny cel ma [Sinking] 4+, Moc Walce +1\n[BeforeAttack] jeżeli Odporność na Przygnębienie głównego celu przekracza 1, zadaje +2% obrażeń za każde 0.1 nadwyżki (maks. 10%)\n[BeforeAttack] przy Rezonansie Przygnębienia 2+ zadaje +5% obrażeń za każdy 1 Rezonansu Przygnębienia (maks. 20%)\n[EndSkill] jeżeli zginął co najmniej 1 cel ataku, zadaje (Siła [Sinking] każdego celu / 2) obrażeń od Przygnębienia 2 losowym wrogom (maks. 15; priorytet celom ataku z najwyższą Siłą [Sinking])

575. [AI · desc] [OnSucceedAttack] 공격 대상 중 흐트러지거나 부위 파괴 또는 사망한 대상이 있으면, 공격 대상이 아닌 무작위 적 1명에게 [Sinking] 2 부여 (턴당 1회, 집중 전투인 경우, 부위를 대상 1명으로 취급)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=3].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If there are Staggered, Part broken, or killed units among the targets, inflict 2 [Sinking] against a random non-targeted enemy (once per turn; for Focused Encounters, each Part count as 1 target)<style="highlight"></style>
   PL: [OnSucceedAttack] jeżeli wśród celów ataku są jednostki Przełamane, ze Zniszczoną Częścią lub pokonane, nakłada 2 [Sinking] na 1 losowego wroga, który nie jest celem ataku (1 raz na turę; w walkach skupionych każda Część liczy się jako 1 cel)<style="highlight"></style>

576. [AI · desc] 공격 대상이 1명이면, 코인 위력 +2, 피해량 +100% (집중 전투인 경우, 본체를 기준으로 판정)\n[WhenUse] 메인 타겟의 [Sinking] 4 이상이면, 합 위력 +1\n[BeforeAttack] 메인 타겟의 우울 내성이 1을 초과하면, 초과하는 값 0.1 당 피해량 +<style="highlight">3</style>% (최대 <style="highlight">15</style>%)\n[BeforeAttack] 우울 공명이 2 이상이면, 우울 공명 1당 피해량 +<style="highlight">8</style>% (최대 <style="highlight">32</style>%)\n[EndSkill] 공격 대상이 1명 이상 사망했으면, 무작위 적 2명에게 (각 대상의 [Sinking] 위력/2)만큼 우울 피해를 줌. (최대 15. 공격 대상이고, [Sinking] 위력을 많이 보유한 순으로 적용)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=3].desc
   EN: When attacking just a single target(in Focused Encounters, a Core and its connected Parts count as a single target), Coin Power +2 and deal +100% damage\n[WhenUse] If the main target has 4+ [Sinking], Clash Power +1\n[BeforeAttack] If the main target has higher than 1 Gloom Resist., deal +<style="highlight">3</style>% damage for every 0.1 excess Resist. (max <style="highlight">15</style>%)\n[BeforeAttack] At 2+ Gloom Reson., deal +<style="highlight">8</style>% damage for every Gloom Reson. (max <style="highlight">32</style>%)\n[EndSkill] If 1 or more targets are killed, deal ([Sinking] Potency on each target / 2) Gloom damage against 2 random enemies (max 15; prioritizes targeted enemies with the most [Sinking] Potency)
   PL: jeżeli liczba celów ataku wynosi 1, Moc Monety +2, +100% obrażeń (w walkach skupionych ocenia się względem Rdzenia)\n[WhenUse] jeżeli główny cel ma [Sinking] 4+, Moc Walce +1\n[BeforeAttack] jeżeli Odporność na Przygnębienie głównego celu przekracza 1, zadaje +<style="highlight">3</style>% obrażeń za każde 0.1 nadwyżki (maks. <style="highlight">15</style>%)\n[BeforeAttack] przy Rezonansie Przygnębienia 2+ zadaje +<style="highlight">8</style>% obrażeń za każdy 1 Rezonansu Przygnębienia (maks. <style="highlight">32</style>%)\n[EndSkill] jeżeli zginął co najmniej 1 cel ataku, zadaje (Siła [Sinking] każdego celu / 2) obrażeń od Przygnębienia 2 losowym wrogom (maks. 15; priorytet celom ataku z najwyższą Siłą [Sinking])

577. [AI · desc] [OnSucceedAttack] 공격 대상 중 흐트러지거나 부위 파괴 또는 사망한 대상이 있으면, 공격 대상이 아닌 무작위 적 1명에게 [Sinking] 2 부여 (턴당 1회, 집중 전투인 경우, 부위를 대상 1명으로 취급)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If there are Staggered, Part broken, or killed units among the targets, inflict 2 [Sinking] against a random non-targeted enemy (once per turn; in Focused Encounters, each Part count as 1 target)<style="highlight"></style>
   PL: [OnSucceedAttack] jeżeli wśród celów ataku są jednostki Przełamane, ze Zniszczoną Częścią lub pokonane, nakłada 2 [Sinking] na 1 losowego wroga, który nie jest celem ataku (1 raz na turę; w walkach skupionych każda Część liczy się jako 1 cel)<style="highlight"></style>

578. [AI · desc] 공격 대상이 1명이면, 코인 위력 +2, 피해량 +100% (집중 전투인 경우, 본체를 기준으로 판정)\n[WhenUse] 메인 타겟의 [Sinking] 4 <style="highlight">당 합 위력 +1 (최대 2)</style>\n[BeforeAttack] 메인 타겟의 우울 내성이 1을 초과하면, 초과하는 값 0.1 당 피해량 +<style="highlight">5</style>% (최대 <style="highlight">20</style>%)\n[BeforeAttack] 우울 공명이 2 이상이면, 우울 공명 1당 피해량 +<style="highlight">10</style>% (최대 <style="highlight">40</style>%)\n[EndSkill] 공격 대상이 1명 이상 사망했으면, 무작위 적 2명에게 (각 대상의 [Sinking] 위력/2)만큼 우울 피해를 줌. (최대 15. 공격 대상이고, [Sinking] 위력을 많이 보유한 순으로 적용)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081011].levelList[level=4].desc
   EN: When attacking just a single target(in Focused Encounters, a Core and its connected Parts count as a single target), Coin Power +2 and deal +100% damage\n[WhenUse] <style="highlight">Clash Power +1 for every 4 [Sinking] on the main target (max 2)</style>\n[BeforeAttack] If the main target has higher than 1 Gloom Resist., deal +<style="highlight">5</style>% damage for every 0.1 excess Resist. (max <style="highlight">20</style>%)\n[BeforeAttack] At 2+ Gloom Reson., deal +<style="highlight">10</style>% damage for every Gloom Reson. (max <style="highlight">40</style>%)\n[EndSkill] If 1 or more targets are killed, deal ([Sinking] Potency on each target / 2) Gloom damage against 2 random enemies (max 15; prioritizes targeted enemies with the most [Sinking] Potency)
   PL: jeżeli liczba celów ataku wynosi 1, Moc Monety +2, +100% obrażeń (w walkach skupionych ocenia się względem Rdzenia)\n[WhenUse] Moc Walce +1 za każde 4 [Sinking] głównego celu <style="highlight">(maks. 2)</style>\n[BeforeAttack] jeżeli Odporność na Przygnębienie głównego celu przekracza 1, zadaje +<style="highlight">5</style>% obrażeń za każde 0.1 nadwyżki (maks. <style="highlight">20</style>%)\n[BeforeAttack] przy Rezonansie Przygnębienia 2+ zadaje +<style="highlight">10</style>% obrażeń za każdy 1 Rezonansu Przygnębienia (maks. <style="highlight">40</style>%)\n[EndSkill] jeżeli zginął co najmniej 1 cel ataku, zadaje (Siła [Sinking] każdego celu / 2) obrażeń od Przygnębienia 2 losowym wrogom (maks. 15; priorytet celom ataku z najwyższą Siłą [Sinking])

579. [AI · desc] <style="highlight">[OnSucceedAttack] 공격 대상 중 흐트러지거나 부위 파괴 또는 사망한 대상이 있으면, 공격 대상이 아닌 무작위 적 1명에게 다음 턴에 [AzureTakeDamageUp] 1 부여 (턴당 1회, 집중 전투인 경우, 부위를 대상 1명으로 취급)</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=3].coinlist[#3].coindescs[#1].desc
   EN: <style="highlight">[OnSucceedAttack] If there are Staggered, Part broken, or killed units among the targets, inflict 1 [AzureTakeDamageUp] next turn against a random non-targeted enemy (once per turn; for Focused Encounters, each Part counts as 1 target)</style>
   PL: <style="highlight">[OnSucceedAttack] jeżeli wśród celów ataku są jednostki Przełamane, ze Zniszczoną Częścią lub pokonane, następnej tury nakłada 1 [AzureTakeDamageUp] na 1 losowego wroga, który nie jest celem ataku (1 raz na turę; w walkach skupionych każda Część liczy się jako 1 cel)</style>

580. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[WhenUse] 메인 타겟의 [Sinking] 5 <style="highlight">당 합 위력 +1 (최대 2)</style>\n[BeforeAttack] 가장 높은 공명 수 3당 아래 효과 적용\n- 가중치 1 증가 (최대 2)\n- 피해량 +15% (최대 30%)\n[EndSkill] 다음 턴에 무작위 아군 (최대 공명 수)명에게 [HitDamageUp] 1 부여 (본인 포함, 최대 4명, 턴당 1회)\n<style="highlight">- 해당 공명이 우울 공명이거나 완전 공명이면, [AzureDamageUp] 1 추가 부여</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=3].desc
   EN: [CantIdentify]\nTargets randomly\n[WhenUse] <style="highlight">Clash Power +1 for every 5 [Sinking] on the main target (max 2)</style>\n[BeforeAttack] Gain the following effects for every 3 highest Reson.\n- Gain +1 Atk Weight (max 2)\n- Deal +15% damage (max 30%)\n[EndSkill] Apply 1 [HitDamageUp] next turn to (highest Reson.) random allies (including this unit; max 4 allies; once per turn)\n<style="highlight">- If the said Reson. was a Gloom Reson. or an A-Reson., apply 1 [AzureDamageUp] as well</style>
   PL: [CantIdentify]\nAtakuje losowy cel\n[WhenUse] Moc Walce +1 za każde 5 [Sinking] głównego celu <style="highlight">(maks. 2)</style>\n[BeforeAttack] zyskuje poniższe efekty za każde 3 najwyższego Rezonansu\n- Waga Ataku +1 (maks. 2)\n- +15% obrażeń (maks. 30%)\n[EndSkill] następnej tury nakłada 1 [HitDamageUp] na (liczba najwyższego Rezonansu) losowych sojuszników (wliczając tę jednostkę, maks. 4 sojuszników, 1 raz na turę)\n<style="highlight">- jeżeli ten Rezonans był Rezonansem Przygnębienia lub Rezonansem Absolutnym, dodatkowo nakłada 1 [AzureDamageUp]</style>

581. [AI · desc] [OnSucceedAttack] 공격 대상 중 흐트러지거나 부위 파괴 또는 사망한 대상이 있으면, 공격 대상이 아닌 무작위 적 1명에게 다음 턴에 [AzureTakeDamageUp] 1 부여 (턴당 1회, 집중 전투인 경우, 부위를 대상 1명으로 취급)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=4].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttack] If there are Staggered, Part broken, or killed units among the targets, inflict 1 [AzureTakeDamageUp] next turn against a random non-targeted enemy (once per turn; for Focused Encounters, each Part counts as 1 target)<style="highlight"></style>
   PL: [OnSucceedAttack] jeżeli wśród celów ataku są jednostki Przełamane, ze Zniszczoną Częścią lub pokonane, następnej tury nakłada 1 [AzureTakeDamageUp] na 1 losowego wroga, który nie jest celem ataku (1 raz na turę; w walkach skupionych każda Część liczy się jako 1 cel)<style="highlight"></style>

582. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[WhenUse] 메인 타겟의 [Sinking] 5 당 합 위력 +1 (최대 <style="highlight">3</style>)\n[BeforeAttack] 가장 높은 공명 수 3당 아래 효과 적용 <style="highlight">(우울 공명이면 공명 요구 값 2로 감소)</style>\n- 가중치 1 증가 (최대 2)\n- 피해량 +15% (최대 30%)\n[EndSkill] 다음 턴에 무작위 아군 (최대 공명 수)명에게 [HitDamageUp] 1 부여 (본인 포함, 최대 4명, 턴당 1회)\n- 해당 공명이 우울 공명이거나 완전 공명이면, [AzureDamageUp] 1 추가 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081021].levelList[level=4].desc
   EN: [CantIdentify]\nTargets randomly\n[WhenUse] Clash Power +1 for every 5 [Sinking] on the main target (max <style="highlight">3</style>)\n[BeforeAttack] Gain the following effects for every 3 highest Reson. <style="highlight">(if it was a Gloom Reson., for every 2 highest Reson.)</style>\n- Gain +1 Atk Weight (max 2)\n- Deal +15% damage (max 30%)\n[EndSkill] Apply 1 [HitDamageUp] next turn to (highest Reson.) random allies (including this unit; max 4 allies; once per turn)\n- If the said Reson. was a Gloom Reson. or an A-Reson., apply 1 [AzureDamageUp] as well
   PL: [CantIdentify]\nAtakuje losowy cel\n[WhenUse] Moc Walce +1 za każde 5 [Sinking] głównego celu (maks. <style="highlight">3</style>)\n[BeforeAttack] zyskuje poniższe efekty za każde 3 najwyższego Rezonansu <style="highlight">(przy Rezonansie Przygnębienia wymagana wartość Rezonansu zmniejsza się do 2)</style>\n- Waga Ataku +1 (maks. 2)\n- +15% obrażeń (maks. 30%)\n[EndSkill] następnej tury nakłada 1 [HitDamageUp] na (liczba najwyższego Rezonansu) losowych sojuszników (wliczając tę jednostkę, maks. 4 sojuszników, 1 raz na turę)\n- jeżeli ten Rezonans był Rezonansem Przygnębienia lub Rezonansem Absolutnym, dodatkowo nakłada 1 [AzureDamageUp]

583. [AI · desc] [EndSkillHead] 대상이 흐트러지거나 사망한 경우, 체력을 회복시킨 캐릭터들에게 자신의 최대 체력의 10%만큼 보호막 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090511].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [EndSkillHead] If target is Staggered or defeated, apply 10% of this unit's Max HP as Shield to allies that this unit healed
   PL: [EndSkillHead] jeżeli cel jest Przełamany lub pokonany, nakłada Tarczę równą 10% Maks. HP tej jednostki na sojuszników, których ta jednostka leczyła

584. [AI · desc] [EndSkillHead] 대상이 흐트러지거나 사망한 경우, 체력을 회복시킨 캐릭터들에게 자신의 최대 체력의 15%만큼 보호막 부여
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090511].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [EndSkillHead] If target is Staggered or defeated, apply 15% of this unit's Max HP as Shield to allies that this unit healed
   PL: [EndSkillHead] jeżeli cel jest Przełamany lub pokonany, nakłada Tarczę równą 15% Maks. HP tej jednostki na sojuszników, których ta jednostka leczyła

585. [AI · desc] [OnSucceedAttackTail] 대상이 흐트러지거나 사망한 경우 자신의 정신력 5 회복
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttackTail] If target is Staggered or defeated, heal 5 SP on self
   PL: [OnSucceedAttackTail] jeżeli cel jest Przełamany lub pokonany, odzyskuje 5 SP

586. [AI · desc] [OnSucceedAttack] 대상이 흐트러지거나 사망한 경우 자신의 정신력 7 회복
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090521].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] If target is Staggered or defeated, heal 7 SP on self
   PL: [OnSucceedAttack] jeżeli cel jest Przełamany lub pokonany, odzyskuje 7 SP

587. [AI · desc] [EndSkill] 자신과 현재 체력 비율이 가장 낮은 아군 2명의 체력을 자신의 최대 체력의 <style="highlight">15%</style>만큼 회복\n- 회복받는 대상이 보유한 부정적인 효과 종류 <style="highlight">1</style>개당 최대 체력의 2.5%만큼 회복량이 증가 (최대 <style="highlight">10%</style>)\n<style="highlight">- 이 스킬을 포함하여 질투 공명이 4 이상이면, 회복 대상 수 +1</style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090711].levelList[level=4].desc
   EN: [EndSkill] Heal self and 2 other allies with the least HP percentage for <style="highlight">15%</style> of this unit's max HP\n- Each heal-receiving unit heals +2.5% more HP for <style="highlight">every</style> negative effect on themselves (max <style="highlight">10%</style>)\n<style="highlight">- At 4+ Envy Reson. including this Skill, heal 1 additional ally</style>
   PL: [EndSkill] odzyskuje HP równe <style="highlight">15%</style> Maks. HP tej jednostki dla siebie i 2 innych sojuszników z najniższym aktualnym procentem HP\n- leczenie każdego leczonego celu rośnie o 2.5% HP za <style="highlight">każdy 1</style> negatywny efekt, jaki ten cel posiada (maks. <style="highlight">10%</style>)\n<style="highlight">- przy Rezonansie Zazdrości 4+ wliczając tę Umiejętność, liczba leczonych sojuszników +1</style>

588. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[EndSkill] 자신을 제외하고 현재 체력 비율이 가장 낮은 아군 3명의 체력을 자신의 최대 체력의 <style="highlight">20%</style>만큼 회복\n- 회복받는 대상이 보유한 부정적인 효과 종류 <style="highlight">1</style>개당 다음 턴까지 [AttackUp] 1 부여 (최대 <style="highlight">3</style>)\n<style="highlight">- 이 스킬을 포함하여 질투 공명이 4 이상이면, 회복 대상 수 +1</style>
   źródło: Skills_Ego_Personality-09.json :: dataList[id=2090721].levelList[level=4].desc
   EN: [CantIdentify]\nTargets randomly\n[EndSkill] Heal 3 other allies with the least HP percentage for <style="highlight">20%</style> of this unit's max HP\n- Each heal-receiving unit gains 1 [AttackUp] until next turn for <style="highlight">every</style> negative effect on themselves (max <style="highlight">3</style>)\n<style="highlight">- At 4+ Envy Reson. including this Skill, heal 1 additional ally</style>
   PL: [CantIdentify]\nAtakuje losowy cel\n[EndSkill] odzyskuje HP równe <style="highlight">20%</style> Maks. HP tej jednostki dla 3 innych sojuszników z najniższym aktualnym procentem HP\n- każdy leczony cel zyskuje 1 [AttackUp] do następnej tury za <style="highlight">każdy 1</style> negatywny efekt, jaki ten cel posiada (maks. <style="highlight">3</style>)\n<style="highlight">- przy Rezonansie Zazdrości 4+ wliczając tę Umiejętność, liczba leczonych sojuszników +1</style>

589. [AI · desc] - 최대 우울 완전 공명 수가 4 이상이면, 이 스킬의 [ShieldManagerCryingToad] 수치가 3으로 부여, 적용됨
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=1].coinlist[#0].coindescs[#3].desc
   EN: - At 4+ highest Gloom A-Reson., this Skill's above effects change to 'apply 3 [ShieldManagerCryingToad]' and 'change the [ShieldManagerCryingToad] value to 3' instead.
   PL: - przy 4+ (najwyższym Rezonansie Absolutnym Przygnębienia) powyższe efekty tej Umiejętności zmieniają się odpowiednio na „nakłada 3 [ShieldManagerCryingToad]" i „zmienia wartość [ShieldManagerCryingToad] na 3"

590. [AI · desc] - 최대 우울 완전 공명 수가 4 이상이면, 이 스킬의 [ShieldManagerCryingToad] 수치가 3으로 부여, 적용됨<style="highlight"></style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100611].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2100611].levelList[level=4].coinlist[#0].coindescs[#2].desc ; dataList[id=2100621].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=2100621].levelList[level=4].coinlist[#0].coindescs[#3].desc
   EN: - At 4+ highest Gloom A-Reson., this Skill's above effects change to 'apply 3 [ShieldManagerCryingToad]' and 'change the [ShieldManagerCryingToad] value to 3' instead.<style="highlight"></style>
   PL: - przy 4+ (najwyższym Rezonansie Absolutnym Przygnębienia) powyższe efekty tej Umiejętności zmieniają się odpowiednio na „nakłada 3 [ShieldManagerCryingToad]" i „zmienia wartość [ShieldManagerCryingToad] na 3"<style="highlight"></style>

591. [AI · desc] - 최대 우울 완전 공명 수가 4 이상이면, 이 스킬의 [ShieldManagerCryingToad] 수치가 3으로 부여, 적용됨
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=1].coinlist[#0].coindescs[#3].desc
   EN: - At 4+ highest Gloom A-Reson., this Skill's above effects change to 'gain 3 [ShieldManagerCryingToad]' and 'change the [ShieldManagerCryingToad] value to 3' instead.
   PL: - przy 4+ (najwyższym Rezonansie Absolutnym Przygnębienia) powyższe efekty tej Umiejętności zmieniają się odpowiednio na „zyskuje 3 [ShieldManagerCryingToad]" i „zmienia wartość [ShieldManagerCryingToad] na 3"

592. [AI · desc] <style="highlight">- 우울 공명이 4 이상이면, 자신에게 자신의 최대 체력 10%만큼 보호막 추가 부여</style>
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100621].levelList[level=4].coinlist[#0].coindescs[#4].desc
   EN: <style="highlight">- At 4+ Gloom Reson., gain additional Shield equal to 10% of this unit's max HP</style>
   PL: <style="highlight">- przy Rezonansie Przygnębienia 4+ dodatkowo nakłada na siebie Tarczę równą 10% Maks. HP tej jednostki</style>

593. [AI · desc] [StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] 탐식 공명 수만큼 [YesdragonSelf] 얻음 (최대 5)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=1].desc
   EN: [StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain [YesdragonSelf] equal to Gluttony Reson. (max 5)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\n- Does not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL: [StartBattle] zyskuje [YesdragonNodie]\n[BeforeAttack] zyskuje tyle [YesdragonSelf], ile wynosi Rezonans Obżarstwa (maks. 5)\n[BeforeAttack] otrzymuje (posiadane [YesdragonSelf] x 2) obrażeń HP\n- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP\n[EndSkill] przez 3 tury traci 10 SP na koniec tury

594. [AI · desc] <style="highlight">자신의 [YesdragonSelf]이 6 이상이면, 코인 위력 +1</style>\n[StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] 탐식 공명 수만큼 [YesdragonSelf] 얻음 (최대 5)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=3].desc
   EN: <style="highlight">At 6+ [YesdragonSelf], Coin Power +1</style>\n[StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain [YesdragonSelf] equal to Gluttony Reson. (max 5)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\n- Does not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL: <style="highlight">przy 6+ [YesdragonSelf] Moc Monety +1</style>\n[StartBattle] zyskuje [YesdragonNodie]\n[BeforeAttack] zyskuje tyle [YesdragonSelf], ile wynosi Rezonans Obżarstwa (maks. 5)\n[BeforeAttack] otrzymuje (posiadane [YesdragonSelf] x 2) obrażeń HP\n- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP\n[EndSkill] przez 3 tury traci 10 SP na koniec tury

595. [AI · desc] <style="highlight">자신의 [YesdragonSelf] 6 당 코인 위력 +1 (최대 3)</style>\n[StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] 탐식 공명 수만큼 [YesdragonSelf] 얻음 (최대 5)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거\n[EndSkill] 3턴 동안 턴 종료 시 정신력 10 감소
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=4].desc
   EN: <style="highlight">Coin Power +1 for every 6 [YesdragonSelf] on self (max 3)</style>\n[StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain [YesdragonSelf] equal to Gluttony Reson. (max 5)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\n- Does not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP\n[EndSkill] For 3 turns, lose 10 SP at Turn End
   PL: <style="highlight">Moc Monety +1 za każde 6 [YesdragonSelf] na tej jednostce (maks. 3)</style>\n[StartBattle] zyskuje [YesdragonNodie]\n[BeforeAttack] zyskuje tyle [YesdragonSelf], ile wynosi Rezonans Obżarstwa (maks. 5)\n[BeforeAttack] otrzymuje (posiadane [YesdragonSelf] x 2) obrażeń HP\n- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP\n[EndSkill] przez 3 tury traci 10 SP na koniec tury

596. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] (탐식 공명 수+4)만큼 [YesdragonSelf] 얻음 (최대 10)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=1].desc
   EN: [CantIdentify]\nTargets randomly\n[StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain (Gluttony Reson. + 4) [YesdragonSelf] (max 10)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\nDoes not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP
   PL: [CantIdentify]\nAtakuje losowy cel\n[StartBattle] zyskuje [YesdragonNodie]\n[BeforeAttack] zyskuje (Rezonans Obżarstwa + 4) [YesdragonSelf] (maks. 10)\n[BeforeAttack] otrzymuje (posiadane [YesdragonSelf] x 2) obrażeń HP\n- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP

597. [AI · desc] [CantIdentify]\n무작위 대상 공격\n<style="highlight">자신의 [YesdragonSelf]이 10 이상이면, 기본 위력 +1</style>\n[StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] (탐식 공명 수+4)만큼 [YesdragonSelf] 얻음 (최대 10)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=3].desc
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">At 10+ [YesdragonSelf], Base Power +1</style>\n[StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain (Gluttony Reson. + 4) [YesdragonSelf] (max 10)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\nDoes not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP
   PL: [CantIdentify]\nAtakuje losowy cel\n<style="highlight">przy 10+ [YesdragonSelf] Moc Bazowa +1</style>\n[StartBattle] zyskuje [YesdragonNodie]\n[BeforeAttack] zyskuje (Rezonans Obżarstwa + 4) [YesdragonSelf] (maks. 10)\n[BeforeAttack] otrzymuje (posiadane [YesdragonSelf] x 2) obrażeń HP\n- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP

598. [AI · desc] [CantIdentify]\n무작위 대상 공격\n<style="highlight">자신의 [YesdragonSelf] 10 당 기본 위력 +1 (최대 2)</style>\n[StartBattle] [YesdragonNodie] 얻음\n[BeforeAttack] (탐식 공명 수+4)만큼 [YesdragonSelf] 얻음 (최대 10)\n[BeforeAttack] (자신의 [YesdragonSelf] x 2) 만큼 체력 피해 받음\n- 이 효과로 체력이 흐트러짐 구간 이하가 되면 흐트러지지 않고, 자신의 현재 체력보다 높은 흐트러짐 구간 제거
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100821].levelList[level=4].desc
   EN: [CantIdentify]\nTargets randomly\n<style="highlight">Base Power +1 for every 10 [YesdragonSelf] on self (max 2)</style>\n[StartBattle] Gain [YesdragonNodie]\n[BeforeAttack] Gain (Gluttony Reson. + 4) [YesdragonSelf] (max 10)\n[BeforeAttack] Take ([YesdragonSelf] on self x 2) HP damage\nDoes not get Staggered if this lowers this unit's HP below a Stagger Threshold; instead, remove the Stagger Threshold higher than this unit's current HP
   PL: [CantIdentify]\nAtakuje losowy cel\n<style="highlight">Moc Bazowa +1 za każde 10 [YesdragonSelf] na tej jednostce (maks. 2)</style>\n[StartBattle] zyskuje [YesdragonNodie]\n[BeforeAttack] zyskuje (Rezonans Obżarstwa + 4) [YesdragonSelf] (maks. 10)\n[BeforeAttack] otrzymuje (posiadane [YesdragonSelf] x 2) obrażeń HP\n- jeżeli przez ten efekt HP spadłoby poniżej progu Przełamania, ta jednostka nie zostaje Przełamana; zamiast tego usuwa próg Przełamania wyższy niż jej aktualne HP

599. [AI · desc] [OnSucceedAttackHead] 자신의 체력이 10% 이상이면, 4 ~ 8 만큼 체력 피해 입음 (코인당 1회)\n- 이후 이 코인 재사용 (스킬당 최대 4회)\n- 이 효과로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100911].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=2100911].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2100911].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] At 10%+ HP, take 4 ~ 8 HP damage (once per Coin)\n- Then, Reuse this Coin (4 times per Skill)\n- This damage does not Stagger or reduce this unit's HP below 1
   PL: [OnSucceedAttackHead] przy HP 10% lub wyższym, otrzymuje 4 ~ 8 obrażeń HP (1 raz na Monetę)\n- po czym ponownie używa tej Monety (maks. 4 razy na Umiejętność)\n- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1

600. [AI · desc] [OnSucceedAttack] 자신의 체력이 10% 이상이면, 10 ~ 20 만큼 체력 피해 입음 (코인당 1회)\n- 이후 이 효과로 소모된 체력의 합이 50미만이면, 이 코인 재사용 (스킬당 최대 4회)\n- 이 효과로 흐트러짐 상태가 되거나 체력이 1 미만으로 감소하지 않음
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100921].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=2100921].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2100921].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] At 10%+ HP, take 10 ~ 20 HP damage (once per Coin)\n- Then, Reuse this Coin if the sum of HP lost due to this effect is less than 50 (4 times per Skill)\n- This damage does not Stagger or reduce this unit's HP below 1
   PL: [OnSucceedAttack] przy HP 10% lub wyższym, otrzymuje 10 ~ 20 obrażeń HP (1 raz na Monetę)\n- po czym ponownie używa tej Monety, jeżeli suma HP zużytego przez ten efekt jest niższa niż 50 (maks. 4 razy na Umiejętność)\n- te obrażenia nie Przełamują i nie obniżają HP tej jednostki poniżej 1

601. [AI · desc] [BeforeAttack] (오만 또는 나태 공명 중 가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[VibrationExplosion] 시 흐트러짐 손상 50% 증가\n[EndSkill] 3턴 동안 턴 종료 시 정신력 9 감소
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=3].desc
   EN: [BeforeAttack] Gain (highest Pride or Sloth Reson. - 2) Atk Weight (max 2)\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 50%\n[EndSkill] For 3 turns, lose 9 SP at Turn End
   PL: [BeforeAttack] zyskuje (najwyższy Rezonans Pychy lub Lenistwa - 2) Wagi Ataku (maks. 2)\nilość progu Przełamania podnoszona przez [VibrationExplosion] rośnie o 50%\n[EndSkill] przez 3 tury traci 9 SP na koniec tury

602. [AI · desc] [BeforeAttack] (오만 또는 나태 공명 중 가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[VibrationExplosion] 시 흐트러짐 손상 100% 증가\n[EndSkill] 3턴 동안 턴 종료 시 정신력 8 감소
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110611].levelList[level=4].desc
   EN: [BeforeAttack] Gain (highest Pride or Sloth Reson. - 2) Atk Weight (max 2)\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 100%\n[EndSkill] For 3 turns, lose 8 SP at Turn End
   PL: [BeforeAttack] zyskuje (najwyższy Rezonans Pychy lub Lenistwa - 2) Wagi Ataku (maks. 2)\nilość progu Przełamania podnoszona przez [VibrationExplosion] rośnie o 100%\n[EndSkill] przez 3 tury traci 8 SP na koniec tury

603. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[BeforeAttack] (오만 또는 나태 공명 중 가장 높은 공명 수 - 2)만큼 공격 가중치 증가 (최대 2)\n[VibrationExplosion] 시 흐트러짐 손상 50% 증가
   źródło: Skills_Ego_Personality-11.json :: dataList[id=2110621].levelList[level=3].desc ; dataList[id=2110621].levelList[level=4].desc
   EN: [CantIdentify]\nTargets Randomly\n[BeforeAttack] Gain (highest Pride or Sloth Reson. - 2) Atk Weight (max 2)\nAmount of Stagger Threshold raised by [VibrationExplosion] increases by 50%
   PL: [CantIdentify]\nAtakuje losowy cel\n[BeforeAttack] zyskuje (najwyższy Rezonans Pychy lub Lenistwa - 2) Wagi Ataku (maks. 2)\nilość progu Przełamania podnoszona przez [VibrationExplosion] rośnie o 50%

604. [AI · desc] [OnSucceedAttack] [AzureTakeDamageUp] 2 부여. 우울 공명이 3 이상이면 추가 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 [AzureTakeDamageUp]. At 3+ Gloom Reson., inflict 1 additional [AzureTakeDamageUp]
   PL: [OnSucceedAttack] nakłada 2 [AzureTakeDamageUp]. przy Rezonansie Przygnębienia 3+ dodatkowo nakłada 1 [AzureTakeDamageUp]

605. [AI · desc] [OnSucceedAttack] [AzureTakeDamageUp] 2 부여. 우울 공명 3 당 추가 1 부여 (최대 2)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 [AzureTakeDamageUp]. Inflict 1 additional [AzureTakeDamageUp] for every 3 Gloom Reson. (max 2)
   PL: [OnSucceedAttack] nakłada 2 [AzureTakeDamageUp]. dodatkowo nakłada 1 [AzureTakeDamageUp] za każde 3 Rezonansu Przygnębienia (maks. 2)

606. [AI · desc] [OnSucceedAttack] [AzureTakeDamageUp] 2 부여. 우울 공명 2 당 추가 1 부여 (최대 2)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120621].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 [AzureTakeDamageUp]. Inflict 1 additional [AzureTakeDamageUp] for every 2 Gloom Reson. (max 2)
   PL: [OnSucceedAttack] nakłada 2 [AzureTakeDamageUp]. dodatkowo nakłada 1 [AzureTakeDamageUp] za każde 2 Rezonansu Przygnębienia (maks. 2)

607. [AI · desc] <style="highlight">[OnSucceedAttack] 대상의 체력이 50% 이하면, 대상의 모든 [SinkingWhite]만큼 우울 피해\n- 산나비와 죽은나비의 합으로 계산</style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120721].levelList[level=4].coinlist[#0].coindescs[#3].desc
   EN: <style="highlight">[OnSucceedAttack] If target has 50%- HP, inflict Gloom Damage equal to "All" [SinkingWhite] values on target\n- "All" = the sum of both The Living and The Departed on target</style>
   PL: <style="highlight">[OnSucceedAttack] jeżeli HP celu wynosi 50% lub mniej, zadaje obrażenia Przygnębienia równe wszystkim wartościom [SinkingWhite] na celu\n- obliczane jako suma Żywych i Odeszłych</style>

608. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=2120821].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] If target is in Staggered, Low Morale, or Panic states, inflict 1 [Reduction] next turn
   PL: [OnSucceedAttack] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Reduction]

609. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=2120821].levelList[level=3].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttack] If target is in Staggered, Low Morale, or Panic states, inflict 1 [Reduction] next turn<style="highlight"></style>
   PL: [OnSucceedAttack] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Reduction]<style="highlight"></style>

610. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1, <style="highlight">가장 높은 공명 속성의 취약을 1</style> 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120811].levelList[level=4].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttack] If target is in Staggered, Low Morale, or Panic states, inflict 1 [Reduction] <style="highlight">and Fragility[TabExplain] against the Affinity of the highest Reson.</style> next turn
   PL: [OnSucceedAttack] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Reduction] <style="highlight">i 1 Kruchości[TabExplain] odpowiadającej Afiniczności z najwyższym Rezonansem</style>

611. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐, 사기저하, 패닉 상태면 다음 턴에 [Reduction] 1, <style="highlight">가장 높은 공명 속성의 취약을 2</style> 부여
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120821].levelList[level=4].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttack] If target is in Staggered, Low Morale, or Panic states, inflict 1 [Reduction] <style="highlight">and 2 Fragility[TabExplain] against the Affinity of the highest Reson.</style> next turn
   PL: [OnSucceedAttack] jeżeli cel jest Przełamany, w Niskim Moralu lub w Panice, następnej tury nakłada 1 [Reduction] <style="highlight">i 2 Kruchości[TabExplain] odpowiadającej Afiniczności z najwyższym Rezonansem</style>

612. [AI · desc] [CantDuel]\n이 스킬은 외부 효과로 재사용이 불가능함\n[MlynarWaiting]이 40이면, 합 가능으로 변경됨\n[WhenUse] [MlynarWaiting]이 40이면, 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않고 합 위력 +20\n\n[BeforeAttack] [MlynarWaiting]을 전부 소모하고 아래 효과 적용 (모든 수치는 소수점 버림)\n- (소모한 수치 / 20) 만큼 사용한 E.G.O 자원을 1개씩 반환 (오만, 분노 순으로 반환)\n- (소모한 수치 / 10) 만큼 가중치 증가 (최대 4)\n- (소모한 수치 / 10) 만큼 [DefenseUp] 얻음 (턴당 1회)\n- 40 소모했다면, 4번째로 사용할 코인의 피해량 +50%, [Protection] 2 얻음 (턴당 1회)\n\n[BeforeAttack] 메인 타겟의 [Combustion]과 [Vibration]의 합 8 당 피해량 +5% (최대 25%)\n[EndSkill] 이 스킬의 피해로 흐트러졌거나 사망한 대상 1명당 정신력 5 회복 (최대 25)\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndBattle] 이 스킬로 [MlynarWaiting]을 40 소모하지 못했다면, 다음 턴에 조작 패널에서 가장 왼쪽의 스킬 슬롯 [Aggro] 4 증가 (턴당 1회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=1].desc
   EN: [CantDuel]\nExternal effects cannot trigger this Skill to be Reused\nAt 40 [MlynarWaiting], becomes Clashable\n[WhenUse] At 40 [MlynarWaiting], until this Skill ends, this unit cannot be Staggered from taking damage, and gains Clash Power +20\n\n[BeforeAttack] Consume all [MlynarWaiting] and gain the following effects(all of them rounded down):\n- For every (Stack consumed / 20), recuperate 1 E.G.O resource (in the following order: Pride, then Wrath)\n- For every (Stack consumed / 10), gain +1 Atk Weight (max 4)\n- For every (Stack consumed / 10), gain [DefenseUp] (once per turn)\n- If 40 Stack was consumed, the 4th Coin deals +50% damage, and this unit gains 2 [Protection] (once per turn)\n\n[BeforeAttack] Deal +5% damage for every 8 ([Combustion] + [Vibration]) on the main target (max 25%)\n[EndSkill] Heal 5 SP for every target that was Staggered or killed due to this Skill's damage (max 25)\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndBattle] If this Skill did not consume 40 [MlynarWaiting], the leftmost Skill Slot on the Dashboard gains +4 [Aggro] next turn (once per turn)
   PL: [CantDuel]\nzewnętrzne efekty nie mogą ponownie użyć tej Umiejętności\nprzy 40 [MlynarWaiting] staje się zdolna do Starcia\n[WhenUse] przy 40 [MlynarWaiting], do końca tej Umiejętności ta jednostka nie zostaje Przełamana przez obrażenia i zyskuje Moc Walki +20\n\n[BeforeAttack] zużywa całe [MlynarWaiting] i zyskuje następujące efekty (wszystkie wartości zaokrąglone w dół)\n- za każde (zużyta wartość / 20) odzyskuje po 1 zasobu E.G.O (w kolejności: Pycha, potem Gniew)\n- za każde (zużyta wartość / 10) zyskuje +1 Wagi Ataku (maks. 4)\n- za każde (zużyta wartość / 10) zyskuje [DefenseUp] (1 raz na turę)\n- jeżeli zużyto 40, 4. użyta Moneta zadaje +50% obrażeń, a ta jednostka zyskuje 2 [Protection] (1 raz na turę)\n\n[BeforeAttack] zadaje +5% obrażeń za każde 8 (suma [Combustion] i [Vibration]) na celu głównym (maks. 25%)\n[EndSkill] odzyskuje 5 SP za każdego celu Przełamanego lub pokonanego obrażeniami tej Umiejętności (maks. 25)\n[EndSkill] zyskuje 1 [MlynarWaiting]\n[EndBattle] jeżeli ta Umiejętność nie zużyła 40 [MlynarWaiting], następnej tury skrajna lewa Umiejętność na Pulpicie zyskuje 4 [Aggro] (1 raz na turę)

613. [AI · desc] [CantDuel]\n이 스킬은 외부 효과로 재사용이 불가능함\n[MlynarWaiting]이 40이면, 합 가능으로 변경됨\n[WhenUse] [MlynarWaiting]이 40이면, 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않고 합 위력 +20\n\n[BeforeAttack] [MlynarWaiting]을 전부 소모하고 아래 효과 적용 (모든 수치는 소수점 버림)\n- (소모한 수치 / 20) 만큼 사용한 E.G.O 자원을 1개씩 반환 (오만, 분노 순으로 반환)\n- (소모한 수치 / 10) 만큼 가중치 증가 (최대 4)\n- (소모한 수치 / 10) 만큼 [DefenseUp] 얻음 (턴당 1회)\n- 40 소모했다면, 4번째로 사용할 코인의 피해량 +<style="highlight">80</style>%, [Protection] 2 얻음 (턴당 1회)\n\n[BeforeAttack] 메인 타겟의 [Combustion]과 [Vibration]의 합 8 당 피해량 +5% (최대 25%)\n[EndSkill] 이 스킬의 피해로 흐트러졌거나 사망한 대상 1명당 정신력 5 회복 (최대 25)\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndBattle] 이 스킬로 [MlynarWaiting]을 40 소모하지 못했다면, 다음 턴에 조작 패널에서 가장 왼쪽의 스킬 슬롯 [Aggro] 4 증가 (턴당 1회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=3].desc
   EN: [CantDuel]\nExternal effects cannot trigger this Skill to be Reused\nAt 40 [MlynarWaiting], becomes Clashable\n[WhenUse] At 40 [MlynarWaiting], until this Skill ends, this unit cannot be Staggered from taking damage, and gains Clash Power +20\n\n[BeforeAttack] Consume all [MlynarWaiting] and gain the following effects(all of them rounded down):\n- For every (Stack consumed / 20), recuperate 1 E.G.O resource (in the following order: Pride, then Wrath)\n- For every (Stack consumed / 10), gain +1 Atk Weight (max 4)\n- For every (Stack consumed / 10), gain [DefenseUp] (once per turn)\n- If 40 Stack was consumed, the 4th Coin deals +<style="highlight">80</style>% damage, and this unit gains 2 [Protection] (once per turn)\n\n[BeforeAttack] Deal +5% damage for every 8 ([Combustion] + [Vibration]) on the main target (max 25%)\n[EndSkill] Heal 5 SP for every target that was Staggered or killed due to this Skill's damage (max 25)\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndBattle] If this Skill did not consume 40 [MlynarWaiting], the leftmost Skill Slot on the Dashboard gains +4 [Aggro] next turn (once per turn)
   PL: [CantDuel]\nzewnętrzne efekty nie mogą ponownie użyć tej Umiejętności\nprzy 40 [MlynarWaiting] staje się zdolna do Starcia\n[WhenUse] przy 40 [MlynarWaiting], do końca tej Umiejętności ta jednostka nie zostaje Przełamana przez obrażenia i zyskuje Moc Walki +20\n\n[BeforeAttack] zużywa całe [MlynarWaiting] i zyskuje następujące efekty (wszystkie wartości zaokrąglone w dół)\n- za każde (zużyta wartość / 20) odzyskuje po 1 zasobu E.G.O (w kolejności: Pycha, potem Gniew)\n- za każde (zużyta wartość / 10) zyskuje +1 Wagi Ataku (maks. 4)\n- za każde (zużyta wartość / 10) zyskuje [DefenseUp] (1 raz na turę)\n- jeżeli zużyto 40, 4. użyta Moneta zadaje +<style="highlight">80</style>% obrażeń, a ta jednostka zyskuje 2 [Protection] (1 raz na turę)\n\n[BeforeAttack] zadaje +5% obrażeń za każde 8 (suma [Combustion] i [Vibration]) na celu głównym (maks. 25%)\n[EndSkill] odzyskuje 5 SP za każdego celu Przełamanego lub pokonanego obrażeniami tej Umiejętności (maks. 25)\n[EndSkill] zyskuje 1 [MlynarWaiting]\n[EndBattle] jeżeli ta Umiejętność nie zużyła 40 [MlynarWaiting], następnej tury skrajna lewa Umiejętność na Pulpicie zyskuje 4 [Aggro] (1 raz na turę)

614. [AI · desc] [CantDuel]\n이 스킬은 외부 효과로 재사용이 불가능함\n[MlynarWaiting]이 40이면, 합 가능으로 변경됨\n[WhenUse] [MlynarWaiting]이 40이면, 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않고 합 위력 +20\n\n[BeforeAttack] [MlynarWaiting]을 전부 소모하고 아래 효과 적용 (모든 수치는 소수점 버림)\n- (소모한 수치 / 20) 만큼 사용한 E.G.O 자원을 1개씩 반환 (오만, 분노 순으로 반환)\n- (소모한 수치 / 10) 만큼 가중치 증가 (최대 4)\n- (소모한 수치 / 10) 만큼 [DefenseUp] 얻음 (턴당 1회)\n- 40 소모했다면, 4번째로 사용할 코인의 피해량 +<style="highlight">100</style>%, [Protection] 2 얻음 (턴당 1회)\n\n[BeforeAttack] 메인 타겟의 [Combustion]과 [Vibration]의 합 8 당 피해량 +5% (최대 25%)\n[EndSkill] 이 스킬의 피해로 흐트러졌거나 사망한 대상 1명당 정신력 5 회복 (최대 25)\n[EndSkill] [MlynarWaiting] 1 얻음\n[EndBattle] 이 스킬로 [MlynarWaiting]을 40 소모하지 못했다면, 다음 턴에 조작 패널에서 가장 왼쪽의 스킬 슬롯 [Aggro] 4 증가 (턴당 1회)
   źródło: Skills_Ego_Personality-12.json :: dataList[id=2120912].levelList[level=4].desc
   EN: [CantDuel]\nExternal effects cannot trigger this Skill to be Reused\nAt 40 [MlynarWaiting], becomes Clashable\n[WhenUse] At 40 [MlynarWaiting], until this Skill ends, this unit cannot be Staggered from taking damage, and gains Clash Power +20\n\n[BeforeAttack] Consume all [MlynarWaiting] and gain the following effects(all of them rounded down):\n- For every (Stack consumed / 20), recuperate 1 E.G.O resource (in the following order: Pride, then Wrath)\n- For every (Stack consumed / 10), gain +1 Atk Weight (max 4)\n- For every (Stack consumed / 10), gain [DefenseUp] (once per turn)\n- If 40 Stack was consumed, the 4th Coin deals +<style="highlight">100</style>% damage, and this unit gains 2 [Protection] (once per turn)\n\n[BeforeAttack] Deal +5% damage for every 8 ([Combustion] + [Vibration]) on the main target (max 25%)\n[EndSkill] Heal 5 SP for every target that was Staggered or killed due to this Skill's damage (max 25)\n[EndSkill] Gain 1 [MlynarWaiting]\n[EndBattle] If this Skill did not consume 40 [MlynarWaiting], the leftmost Skill Slot on the Dashboard gains +4 [Aggro] next turn (once per turn)
   PL: [CantDuel]\nzewnętrzne efekty nie mogą ponownie użyć tej Umiejętności\nprzy 40 [MlynarWaiting] staje się zdolna do Starcia\n[WhenUse] przy 40 [MlynarWaiting], do końca tej Umiejętności ta jednostka nie zostaje Przełamana przez obrażenia i zyskuje Moc Walki +20\n\n[BeforeAttack] zużywa całe [MlynarWaiting] i zyskuje następujące efekty (wszystkie wartości zaokrąglone w dół)\n- za każde (zużyta wartość / 20) odzyskuje po 1 zasobu E.G.O (w kolejności: Pycha, potem Gniew)\n- za każde (zużyta wartość / 10) zyskuje +1 Wagi Ataku (maks. 4)\n- za każde (zużyta wartość / 10) zyskuje [DefenseUp] (1 raz na turę)\n- jeżeli zużyto 40, 4. użyta Moneta zadaje +<style="highlight">100</style>% obrażeń, a ta jednostka zyskuje 2 [Protection] (1 raz na turę)\n\n[BeforeAttack] zadaje +5% obrażeń za każde 8 (suma [Combustion] i [Vibration]) na celu głównym (maks. 25%)\n[EndSkill] odzyskuje 5 SP za każdego celu Przełamanego lub pokonanego obrażeniami tej Umiejętności (maks. 25)\n[EndSkill] zyskuje 1 [MlynarWaiting]\n[EndBattle] jeżeli ta Umiejętność nie zużyła 40 [MlynarWaiting], następnej tury skrajna lewa Umiejętność na Pulpicie zyskuje 4 [Aggro] (1 raz na turę)

615. [AI · desc] [OnSucceedAttackTail] 8만큼 흐트러짐 손상
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009605].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=9009705].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackTail] Raise Stagger Threshold by 8
   PL: [OnSucceedAttackTail] podnosi Próg Przełamania o 8

616. [AI · desc] [OnSucceedAttack] 30만큼 흐트러짐 손상
   źródło: Skills_Enemy-a1c5p2.json :: dataList[id=9009606].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9009706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 30
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 30

617. [AI · desc] [VibrationExplosion]로 대상이 흐트러졌다면, 코인 재사용
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9011403].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=9011503].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: If the target is Staggered by [VibrationExplosion], reuse Coin
   PL: jeżeli [VibrationExplosion] przełamie cel, używa Monety ponownie

618. [AI · desc] [OnSucceedAttack] 대상의 [Laceration] 위력만큼 흐트러짐 손상을 입힘
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise target's Stagger Threshold by value equal to [Laceration] on target
   PL: [OnSucceedAttack] podnosi Próg Przełamania celu o wartość [Laceration] celu

619. [AI · desc] 턴 종료 시 보호막이 남아있다면, 10만큼 흐트러짐 회복\n보호막 체력을 전부 소모했다면, 마지막 공격자 정신력 10 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9012604].levelList[level=1].desc ; dataList[id=9012704].levelList[level=1].desc
   EN: If this unit has remaining Shield HP at Turn End, lower Stagger threshold by 10\nIf this unit's Shield HP is depleted, the last attacker heals 10 SP
   PL: Koniec tury: jeżeli ta jednostka ma pozostałe HP Tarczy, obniża Próg Przełamania o 10\njeżeli HP Tarczy zostało całkowicie zużyte, ostatni atakujący przywraca 10 SP

620. [AI · desc] [OnSucceedAttack] 대상의 [Sinking] 위력만큼 우울 속성 추가 피해 입힘. [Sinking] 횟수 1 감소
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101404].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9101404].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9101404].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Gloom Affinity bonus damage equal to [Sinking] Potency on target. Reduce [Sinking] Count on target by 1
   PL: [OnSucceedAttack] zadaje celowi dodatkowe obrażenia Przygnębienia równe Siły [Sinking] celu. Zmniejsza Licznik [Sinking] celu o 1

621. [AI · desc] 턴 종료 시 보호막이 남아있다면, 50만큼 흐트러짐 회복\n보호막 체력을 전부 소모했다면, 모든 적의 정신력 10 회복
   źródło: Skills_Enemy-a1c6p1.json :: dataList[id=9101405].levelList[level=1].desc
   EN: If this unit has remaining Shield HP at Turn End, lower Stagger threshold by 50\nIf this unit's Shield HP is depleted, all enemies heal 10 SP
   PL: Koniec tury: jeżeli ta jednostka ma pozostałe HP Tarczy, obniża Próg Przełamania o 50\njeżeli HP Tarczy zostało całkowicie zużyte, wszyscy wrogowie przywracają 10 SP

622. [AI · desc] [OnSucceedAttack] 대상의 [Sinking]만큼 우울 속성 추가 피해 입힘. [Sinking] 횟수 1 감소
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013604].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9013604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Gloom Affinity bonus damage equal to [Sinking] on target. Reduce [Sinking] Count on target by 1
   PL: [OnSucceedAttack] zadaje celowi dodatkowe obrażenia Przygnębienia równe [Sinking] celu. Zmniejsza Licznik [Sinking] celu o 1

623. [AI · desc] [OnSucceedAttack] 대상의 [Sinking]만큼 우울 속성 추가 피해 입힘
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013604].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Gloom Affinity bonus damage equal to [Sinking] on target.
   PL: [OnSucceedAttack] zadaje celowi dodatkowe obrażenia Przygnębienia równe [Sinking] celu.

624. [AI · desc] 턴 종료 시 보호막이 남아있다면, 50만큼 흐트러짐 회복
   źródło: Skills_Enemy-a1c6p3.json :: dataList[id=9013605].levelList[level=1].desc
   EN: If this unit has remaining Shield HP at Turn End, lower Stagger threshold by 50
   PL: Koniec tury: jeżeli ta jednostka ma pozostałe HP Tarczy, obniża Próg Przełamania o 50

625. [AI · desc] [StartBattle] 정신력 -10당 최종 위력 +1 (최대 3)\n[DefeatDuel] 이 스킬의 기본 위력이 75%만큼 감소(소수점 버림)하고 피해, 효과로 대상이 흐트러지지 않음\n[EndSkill] 정신력이 0으로 초기화
   źródło: Skills_Enemy-a1c8p2.json :: dataList[id=9020904].levelList[level=1].desc
   EN: [StartBattle] Final Power +1 for every 10 SP below 0 (max 3)\n[DefeatDuel] Reduce this Skill's Base Power by 75% (rounded down); also, this Skill's damage or effect cannot stagger the target(s)\n[EndSkill] Reset SP to 0
   PL: [StartBattle] Moc Końcowa +1 za każde 10 SP poniżej 0 (maks. 3)\n[DefeatDuel] zmniejsza Moc Bazową tej Umiejętności o 75% (zaokrąglając w dół); dodatkowo obrażenia lub efekt tej Umiejętności nie mogą Przełamać celów\n[EndSkill] SP wraca do 0

626. [AI · desc] [WhenUse] 대상의 [Combustion]과 [Vibration]의 합 7 당, 코인 위력 +1 (최대 2)\n[DefeatDuel] 피해량이 75%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Enemy-a1c8p3.json :: dataList[id=9021703].levelList[level=1].desc ; dataList[id=9021803].levelList[level=1].desc
   EN: [WhenUse] Coin Power +1 for every 7 ([Combustion] + [Vibration]) on target (max 2)\n[DefeatDuel] Deal -75% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Monety +1 za każde 7 łącznie ([Combustion] + [Vibration]) celu (maks. 2)\n[DefeatDuel] zadaje o 75% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu

627. [AI · desc] [OnSucceedAttack] 흐트러짐 5 회복
   źródło: Skills_Enemy-a1c9116.json :: dataList[id=9018704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 5
   PL: [OnSucceedAttack] obniża Próg Przełamania użytkownika o 5

628. [AI · name] 가족을 위하여
   źródło: Skills_Enemy-a1c9116.json :: dataList[id=9018705].levelList[level=1].name
   EN: For the Family
   PL: Dla rodziny

629. [AI · desc] [OnSucceedAttack] 흐트러짐 8 회복
   źródło: Skills_Enemy-a1c9116.json :: dataList[id=9018706].levelList[level=1].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 8
   PL: [OnSucceedAttack] obniża Próg Przełamania użytkownika o 8

630. [AI · desc] [OnSucceedAttack] 20만큼 흐트러짐 손상
   źródło: Skills_Enemy-a1c9116.json :: dataList[id=9102005].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=9102005].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 20
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 20

631. [AI · name] 기회 잡기
   źródło: Skills_Enemy-a1c9116.json :: dataList[id=9102005].levelList[level=1].name
   EN: Seize ya Chance
   PL: Łap okazję

632. [AI · desc] [OnSucceedEvade] 다음 턴에 [Breath] 5얻음. 자신의 [Breath] 횟수 2 증가.\n[OnDefeatEvade] 10만큼 흐트러짐 손상
   źródło: Skills_Enemy-a1c951.json :: dataList[id=9010303].levelList[level=1].desc
   EN: [OnSucceedEvade] Gain 5 [Breath] and +2 [Breath] Count.\n[OnDefeatEvade] Raise Stagger Threshold by 10
   PL: [OnSucceedEvade] zyskuje 5 [Breath] i 2 Licznika [Breath] w następnej turze.\n[OnDefeatEvade] podnosi Próg Przełamania o 10

633. [AI · desc] [OnStartCoin] 현재 본체 체력의 30%만큼 체력 감소 (이 효과로 흐트러짐 상태가 되지 않음, 소수점 버림)
   źródło: Skills_Enemy-a1c9p1.json :: dataList[id=9103603].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=9103703].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=9103803].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [OnStartCoin] Lose 30% of this unit's current Core HP (does not get Staggered due to this effect; rounded down)
   PL: [OnStartCoin] traci 30% aktualnego HP Korpusu (nie przechodzi w Przełamanie dzięki temu efektowi; zaokrąglając w dół)

634. [AI · desc] [WhenUse] 자신의 [Breath] 4당, 기본 위력 +1 (최대 5)\n[DefeatDuel] 기본 위력 13 감소\n[DefeatDuel] 이 스킬로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [Breath] 전부 소모
   źródło: Skills_Enemy-exme.json :: dataList[id=9105703].levelList[level=1].desc
   EN: [WhenUse] Base Power +1 for every 4 [Breath] on self (max 5)\n[DefeatDuel] Base Power -13\n[DefeatDuel] This Skill cannot Stagger the target\n[EndSkill] Consume all [Breath] on self
   PL: [WhenUse] Moc Bazowa +1 za każde 4 [Breath] jednostki (maks. 5)\n[DefeatDuel] Moc Bazowa -13\n[DefeatDuel] ta Umiejętność nie Przełamie celu\n[EndSkill] zużywa cały [Breath] jednostki

635. [AI · desc] [CriticalOnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상
   źródło: Skills_Enemy-exme.json :: dataList[id=9105803].levelList[level=1].coinlist[#2].coindescs[#1].desc
   EN: [CriticalOnSucceedAttack] Raise Stagger Threshold by 20% of damage dealt
   PL: [CriticalOnSucceedAttack] podnosi Próg Przełamania o 20% zadanych obrażeń

636. [AI · desc] 대상의 체력이 50% 미만이면, 최종 위력 +2\n[WhenUse] 자신의 [Breath] 4당, 기본 위력 +1 (최대 5)\n[DefeatDuel] 기본 위력 13 감소\n[DefeatDuel] 이 스킬로 대상이 흐트러지지 않음\n[EndSkill] 자신의 [Breath] 전부 소모
   źródło: Skills_Enemy-exme.json :: dataList[id=9105803].levelList[level=1].desc
   EN: If target is at less than 50% HP, Final Power +2\n[WhenUse] Base Power +1 for every 4 [Breath] on self (max 5)\n[DefeatDuel] Base Power -13\n[DefeatDuel] This Skill cannot Stagger the target\n[EndSkill] Consume all [Breath] on self
   PL: jeżeli HP celu jest niższe niż 50%, Końcowa Moc +2\n[WhenUse] Moc Bazowa +1 za każde 4 [Breath] jednostki (maks. 5)\n[DefeatDuel] Moc Bazowa -13\n[DefeatDuel] ta Umiejętność nie Przełamie celu\n[EndSkill] zużywa cały [Breath] jednostki

637. [AI · desc] [Laceration] 위력이 제일 높은 대상을 우선으로 타겟\n[WhenUse]\n- [SharpSensibility] 50당, 공격 가중치 +1, 코인 위력 +1\n- 피해량 +([SharpSensibility] 수치)%\n[WhenUse] 피해량 +(메인 타겟의 [Laceration] 위력)% (최대 50%)\n[DefeatDuel] [Paralysis] 3 얻음, 피해량 -75%, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkillAll] [SharpSensibility] 전부 소모
   źródło: Skills_Enemy-schema.json :: dataList[id=600204].levelList[level=1].desc
   EN: Prioritize the target that has the highest [Laceration] Potency\n[WhenUse]\n- Gain +1 Atk Weight and Coin Power +1 for every 50 [SharpSensibility]\n- Deal +([SharpSensibility] Stack)% damage\n[WhenUse] Deal +([Laceration] Potency on the main target)% damage (max 50%)\n[DefeatDuel] Gain 3 [Paralysis], deal -75% damage, and damage dealt by this Skill cannot Stagger the target\n[EndSkillAll] Consume all [SharpSensibility]
   PL: priorytet: cel z największą Siłą [Laceration]\n[WhenUse]\n- zyskuje +1 Wagi Ataku i Moc Monet +1 za każde 50 [SharpSensibility]\n- zadaje +(Siła [SharpSensibility])% obrażeń\n[WhenUse] zadaje +(Siła [Laceration] głównego celu)% obrażeń (maks. 50%)\n[DefeatDuel] zyskuje 3 [Paralysis], zadaje o 75% mniej obrażeń, a te obrażenia nie Przełamują celu\n[EndSkillAll] zużywa cały [SharpSensibility]

638. [AI · desc] [Laceration] 위력이 제일 높은 대상을 우선으로 타겟\n[WhenUse]\n- [SharpSensibility] 25당, 공격 가중치 +1\n- [SharpSensibility] 50당, 코인 위력 +1\n- 피해량 +([SharpSensibility] 수치)%\n[WhenUse] 피해량 +(메인 타겟의 [Laceration] 위력과 횟수의 합)% (최대 100%)\n[DefeatDuel] [Paralysis] 4 얻음, 피해량 -75%, 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkillAll] [SharpSensibility] 전부 소모
   źródło: Skills_Enemy-schema.json :: dataList[id=600207].levelList[level=1].desc
   EN: Prioritize the target that has the highest [Laceration] Potency\n[WhenUse]\n- Gain +1 Atk Weight for every 25 [SharpSensibility]\n- Coin Power +1 for every 50 [SharpSensibility]\n- Deal +([SharpSensibility] Stack)% damage\n[WhenUse] Deal +([Laceration] Potency + [Laceration] Count on the main target)% damage (max 100%)\n[DefeatDuel] Gain 4 [Paralysis], deal -75% damage, and damage dealt by this Skill cannot Stagger the target\n[EndSkillAll] Consume all [SharpSensibility]
   PL: priorytet: cel z największą Siłą [Laceration]\n[WhenUse]\n- zyskuje +1 Wagi Ataku za każde 25 [SharpSensibility]\n- Moc Monet +1 za każde 50 [SharpSensibility]\n- zadaje +(Siła [SharpSensibility])% obrażeń\n[WhenUse] zadaje +(Siła [Laceration] + Licznik [Laceration] głównego celu)% obrażeń (maks. 100%)\n[DefeatDuel] zyskuje 4 [Paralysis], zadaje o 75% mniej obrażeń, a te obrażenia nie Przełamują celu\n[EndSkillAll] zużywa cały [SharpSensibility]

639. [AI · desc] 대상의 [Laceration]이 4 이상이면, 코인 위력 +1\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Enemy-schema.json :: dataList[id=600703].levelList[level=1].desc
   EN: If target has 4+ [Laceration], Coin Power +1\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: jeżeli cel ma 4+ [Laceration], Moc Monet +1\n[DefeatDuel] obrażenia tej Umiejętności nie Przełamują celu

640. [AI · desc] [OnSucceedAttack] 흐트러짐 5 회복
   źródło: Skills_Enemy-schema.json :: dataList[id=600704].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 5
   PL: [OnSucceedAttack] obniża Próg Przełamania użytkownika o 5

641. [AI · desc] [StartBattle] [Persistent] 4 얻음\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Enemy-schema.json :: dataList[id=600704].levelList[level=1].desc
   EN: [StartBattle] Gain 4 [Persistent]\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: [StartBattle] zyskuje 4 [Persistent]\n[DefeatDuel] obrażenia tej Umiejętności nie Przełamują celu

642. [AI · desc] [OnSucceedAttack] 흐트러짐 8 회복
   źródło: Skills_Enemy-schema.json :: dataList[id=600706].levelList[level=1].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 8
   PL: [OnSucceedAttack] obniża Próg Przełamania użytkownika o 8

643. [AI · desc] 대상의 [Laceration]이 2 이상이면, 코인 위력 +1\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Enemy-schema.json :: dataList[id=600706].levelList[level=1].desc
   EN: If target has 2+ [Laceration], Coin Power +1\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: jeżeli cel ma 2+ [Laceration], Moc Monet +1\n[DefeatDuel] obrażenia tej Umiejętności nie Przełamują celu

644. [AI · desc] [WhenUse] 자신의 [DogThunder] 1당, 코인 위력 +1 (최대 3)\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +15% (최대 60%)\n[WhenUse] 대상의 [ElectricShock]이 3 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Enemy-schema.json :: dataList[id=601101].levelList[level=1].desc
   EN: [WhenUse] Coin Power +1 for every [DogThunder] on self (max 3)\n[WhenUse] Deal +15% damage for every 5 ([Laceration] + [Burst]) on target (max 60%)\n[WhenUse] If target has 3+ [ElectricShock], convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Monet +1 za każdy [DogThunder] (maks. 3)\n[WhenUse] zadaje +15% obrażeń za każde 5 (suma [Laceration] + [Burst]) celu (maks. 60%)\n[WhenUse] jeżeli cel ma 3+ [ElectricShock], zamienia wszystkie Monety tej Umiejętności w [SuperCoin]y\n[DefeatDuel] zadaje o 50% mniej obrażeń, a te obrażenia nie Przełamują celu

645. [AI · desc] [WhenUse] 자신의 [DogThunder] 1당, 코인 위력 +1 (최대 3)\n[WhenUse] 대상의 [Laceration]과 [Burst]의 합 5당, 피해량 +20% (최대 80%)\n[WhenUse] 대상의 [ElectricShock]이 3 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Enemy-schema.json :: dataList[id=601102].levelList[level=1].desc
   EN: [WhenUse] Coin Power +1 for every [DogThunder] on self (max 3)\n[WhenUse] Deal +20% damage for every 5 ([Laceration] + [Burst]) on target (max 80%)\n[WhenUse] If target has 3+ [ElectricShock], convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Monet +1 za każdy [DogThunder] (maks. 3)\n[WhenUse] zadaje +20% obrażeń za każde 5 (suma [Laceration] + [Burst]) celu (maks. 80%)\n[WhenUse] jeżeli cel ma 3+ [ElectricShock], zamienia wszystkie Monety tej Umiejętności w [SuperCoin]y\n[DefeatDuel] zadaje o 50% mniej obrażeń, a te obrażenia nie Przełamują celu

646. [AI · desc] [WhenUse] 자신의 [ElectricPolePower] 2당, 공격 가중치 +1 (최대 5)\n[WhenUse] 자신의 [ElectricPolePower] 1당, 최종 위력 +1, 피해량 +10% (최대 10, 100%)\n[WhenUse] 메인 타겟의 [Laceration]과 [Burst]의 합 5당, 피해량 +15% (최대 60%)\n[DefeatDuel] 피해량이 50%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음\n[EndSkill] [ElectricPolePower] 소멸
   źródło: Skills_Enemy-schema.json :: dataList[id=601103].levelList[level=1].desc
   EN: [WhenUse] Gain +1 Atk Weight for every 2 [ElectricPolePower] on self (max 5)\n[WhenUse] Final Power +1 and deal +10% damage for every [ElectricPolePower] on self (max 10, max 100% respectively)\n[WhenUse] Deal +15% damage for every 5 ([Laceration] + [Burst]) on the main target (max 60%)\n[DefeatDuel] Deal -50% damage and damage dealt by this Skill cannot Stagger the target\n[EndSkill] [ElectricPolePower] expires
   PL: [WhenUse] zyskuje +1 Wagi Ataku za każde 2 [ElectricPolePower] (maks. 5)\n[WhenUse] Moc Końcowa +1 i zadaje +10% obrażeń za każdy [ElectricPolePower] (maks. 10, odpowiednio maks. 100%)\n[WhenUse] zadaje +15% obrażeń za każde 5 (suma [Laceration] + [Burst]) głównego celu (maks. 60%)\n[DefeatDuel] zadaje o 50% mniej obrażeń, a te obrażenia nie Przełamują celu\n[EndSkill] [ElectricPolePower] wygasa

647. [AI · desc] [VibrationCollapse]가 있는 대상 우선 공격\n[WhenUse] 자신을 제외한 모든 아군에게 자신의 [Vibration] 횟수만큼 [Vibration] 횟수 부여\n[WhenUse] 자신을 포함한 모든 아군의 [Vibration]을 [VibrationDistribution]로 [Switch_Vibration]\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Enemy-tkt-re.json :: dataList[id=9102405].levelList[level=1].desc
   EN: Prioritizes targets with [VibrationCollapse]\n[WhenUse] Apply [Vibration] Count equal to [Vibration] Count on self to all other allies\n[WhenUse] Trigger [Switch_Vibration] on all allies(including this unit) to convert their [Vibration] to [VibrationDistribution]\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: priorytet: cele z [VibrationCollapse]\n[WhenUse] nakłada Licznik [Vibration] równy Licznikowi [Vibration] na sobie wszystkim pozostałym sojusznikom\n[WhenUse] uruchamia [Switch_Vibration] na wszystkich sojusznikach (łącznie z tą jednostką), zamieniając ich [Vibration] w [VibrationDistribution]\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia z tej Umiejętności nie Przełamują celu

648. [AI · desc] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +1, 피해량 +10%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 이 스킬의 마지막 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 2 얻음, 자신의 [Breath] 횟수 2 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103401].levelList[level=1].desc
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +1 and deal +10% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert the final Coin of this Skill into [SuperCoin]\n[WhenUse] Gain 2 [Breath] and +2 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: jeżeli cel ma [IndexPrescriptTargetToPersonality], Moc Starcia +1 i zadaje +10% obrażeń\nMoc Końcowa +1 za każde 6 (suma [Breath] na sobie + [Sinking] na celu) (maks. 2)\n[WhenUse] przy 6+ [BlessingOfIndexPrescriptEnemy] lub gdy cel ma [IndexPrescriptTargetToPersonality], ostatnia moneta tej Umiejętności zmienia się w [SuperCoin]\n[WhenUse] zyskuje 2 [Breath] i zwiększa Licznik [Breath] o 2\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

649. [AI · desc] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +1, 피해량 +20%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 3)\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 이 스킬의 마지막 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 3 얻음, 자신의 [Breath] 횟수 3 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103402].levelList[level=1].desc
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +1 and deal +20% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 3)\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert the final Coin of this Skill into [SuperCoin]\n[WhenUse] Gain 3 [Breath] and +3 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: jeżeli cel ma [IndexPrescriptTargetToPersonality], Moc Starcia +1 i zadaje +20% obrażeń\nMoc Końcowa +1 za każde 6 (suma [Breath] na sobie + [Sinking] na celu) (maks. 3)\n[WhenUse] przy 6+ [BlessingOfIndexPrescriptEnemy] lub gdy cel ma [IndexPrescriptTargetToPersonality], ostatnia moneta tej Umiejętności zmienia się w [SuperCoin]\n[WhenUse] zyskuje 3 [Breath] i zwiększa Licznik [Breath] o 3\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

650. [AI · desc] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +2, 피해량 +25%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당 최종 위력 +1 (최대 3)\n[WhenUse] [BlessingOfIndexPrescriptEnemy]가 3 이상이면, 코인 위력 +1\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 모든 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 4 얻음, 자신의 [Breath] 횟수 3 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103403].levelList[level=1].desc
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +2 and deal +25% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 3)\n[WhenUse] At 3+ [BlessingOfIndexPrescriptEnemy], Coin Power +1\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert all Coins of this Skill into [SuperCoin]\n[WhenUse] Gain 4 [Breath] and +3 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: jeżeli cel ma [IndexPrescriptTargetToPersonality], Moc Starcia +2 i zadaje +25% obrażeń\nMoc Końcowa +1 za każde 6 (suma [Breath] na sobie + [Sinking] na celu) (maks. 3)\n[WhenUse] przy 3+ [BlessingOfIndexPrescriptEnemy], Moc Monet +1\n[WhenUse] przy 6+ [BlessingOfIndexPrescriptEnemy] lub gdy cel ma [IndexPrescriptTargetToPersonality], wszystkie monety tej Umiejętności zmieniają się w [SuperCoin]\n[WhenUse] zyskuje 4 [Breath] i zwiększa Licznik [Breath] o 3\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

651. [AI · desc] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +1, 피해량 +10%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 2)\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 이 스킬의 마지막 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 1 얻음, 자신의 [Breath] 횟수 3 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103501].levelList[level=1].desc
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +1 and deal +10% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 2)\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert the final Coin of this Skill into [SuperCoin]\n[WhenUse] Gain 1 [Breath] and +3 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: jeżeli cel ma [IndexPrescriptTargetToPersonality], Moc Starcia +1 i zadaje +10% obrażeń\nMoc Końcowa +1 za każde 6 (suma [Breath] na sobie + [Sinking] na celu) (maks. 2)\n[WhenUse] przy 6+ [BlessingOfIndexPrescriptEnemy] lub gdy cel ma [IndexPrescriptTargetToPersonality], ostatnia moneta tej Umiejętności zmienia się w [SuperCoin]\n[WhenUse] zyskuje 1 [Breath] i zwiększa Licznik [Breath] o 3\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

652. [AI · desc] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +1, 피해량 +20%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당, 최종 위력 +1 (최대 3)\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 이 스킬의 마지막 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 4 얻음, 자신의 [Breath] 횟수 2 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103502].levelList[level=1].desc
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +1 and deal +20% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 3)\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert the final Coin of this Skill into [SuperCoin]\n[WhenUse] Gain 4 [Breath] and +2 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: jeżeli cel ma [IndexPrescriptTargetToPersonality], Moc Starcia +1 i zadaje +20% obrażeń\nMoc Końcowa +1 za każde 6 (suma [Breath] na sobie + [Sinking] na celu) (maks. 3)\n[WhenUse] przy 6+ [BlessingOfIndexPrescriptEnemy] lub gdy cel ma [IndexPrescriptTargetToPersonality], ostatnia moneta tej Umiejętności zmienia się w [SuperCoin]\n[WhenUse] zyskuje 4 [Breath] i zwiększa Licznik [Breath] o 2\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

653. [AI · desc] 대상에게 [IndexPrescriptTargetToPersonality]이 있으면, 합 위력 +2, 피해량 +25%\n자신의 [Breath]과 대상의 [Sinking]의 합 6당 최종 위력 +1 (최대 3)\n[WhenUse] [BlessingOfIndexPrescriptEnemy]가 3 이상이면, 코인 위력 +1\n[WhenUse] 대상에게 [IndexPrescriptTargetToPersonality]이 있거나 [BlessingOfIndexPrescriptEnemy]가 6 이상이면, 모든 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 3 얻음, 자신의 [Breath] 횟수 4 증가\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9103503].levelList[level=1].desc
   EN: If target has [IndexPrescriptTargetToPersonality], Clash Power +2 and deal +25% damage\nFinal Power +1 for every 6 ([Breath] on self + [Sinking] on target) (max 3)\n[WhenUse] At 3+ [BlessingOfIndexPrescriptEnemy], Coin Power +1\n[WhenUse] At 6+ [BlessingOfIndexPrescriptEnemy], or if target has [IndexPrescriptTargetToPersonality], convert all Coins of this Skill into [SuperCoin]\n[WhenUse] Gain 3 [Breath] and +4 [Breath] Count\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: jeżeli cel ma [IndexPrescriptTargetToPersonality], Moc Starcia +2 i zadaje +25% obrażeń\nMoc Końcowa +1 za każde 6 (suma [Breath] na sobie + [Sinking] na celu) (maks. 3)\n[WhenUse] przy 3+ [BlessingOfIndexPrescriptEnemy], Moc Monet +1\n[WhenUse] przy 6+ [BlessingOfIndexPrescriptEnemy] lub gdy cel ma [IndexPrescriptTargetToPersonality], wszystkie monety tej Umiejętności zmieniają się w [SuperCoin]\n[WhenUse] zyskuje 3 [Breath] i zwiększa Licznik [Breath] o 4\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

654. [AI · desc] [WhenUse] 대상에게 [BearClawWound]가 없으면 합 위력 +1\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1\n[WhenUse] 대상의 찢긴 색채가 5 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104302].levelList[level=1].desc ; dataList[id=9104402].levelList[level=1].desc
   EN: [WhenUse] If target does not have [BearClawWound], Clash Power +1\n[WhenUse] If target has 6+ ([Laceration] + [Sinking]), Coin Power +1\n[WhenUse] If target has 5+ Mauled Color, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: [WhenUse] jeżeli cel nie ma [BearClawWound], Moc Starcia +1\n[WhenUse] jeżeli cel ma 6+ (suma [Laceration] + [Sinking]), Moc Monet +1\n[WhenUse] jeżeli cel ma 5+ Poszarpanych Barw, wszystkie monety tej Umiejętności zmieniają się w [SuperCoin]y\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

655. [AI · desc] 대상의 찢긴 색채 3당, 피해량 +10% (최대 30%)\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 체력이 50% 미만이거나, 대상의 찢긴 색채가 5 이상이면, 3코인이 추가되며 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104303].levelList[level=1].desc ; dataList[id=9104403].levelList[level=1].desc
   EN: Deal +10% damage for every 3 Mauled Color on target (max 30%)\n[WhenUse] If target has 6+ ([Laceration] + [Sinking]), Coin Power +1\n[WhenUse] At less than 50% HP, or if target has 5+ Mauled Color, use Coin 3 an additional time and convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: zadaje +10% obrażeń za każde 3 Poszarpane Barwy na celu (maks. 30%)\n[WhenUse] jeżeli cel ma 6+ (suma [Laceration] + [Sinking]), Moc Monet +1\n[WhenUse] przy poniżej 50% HP lub gdy cel ma 5+ Poszarpanych Barw, dodatkowo używa monety 3 ponownie, a wszystkie monety tej Umiejętności zmieniają się w [SuperCoin]y\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

656. [AI · desc] [WhenUse] 대상에게 [EagleClawWound]가 없으면 합 위력 +1\n[WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6 이상이면, 코인 위력 +1\n[WhenUse] 대상의 찢긴 색채가 5 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104502].levelList[level=1].desc ; dataList[id=9104602].levelList[level=1].desc
   EN: [WhenUse] If target does not have [EagleClawWound], Clash Power +1\n[WhenUse] If target has 6+ ([Laceration] + [Sinking]), Coin Power +1\n[WhenUse] If target has 5+ Mauled Color, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: [WhenUse] jeżeli cel nie ma [EagleClawWound], Moc Starcia +1\n[WhenUse] jeżeli cel ma 6+ (suma [Laceration] + [Sinking]), Moc Monet +1\n[WhenUse] jeżeli cel ma 5+ Poszarpanych Barw, wszystkie monety tej Umiejętności zmieniają się w [SuperCoin]y\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

657. [AI · desc] [WhenUse] 대상의 [Laceration]과 [Sinking]의 합 6당, 코인 위력 +1 (최대 2)\n[WhenUse] 자신의 체력이 50% 미만이거나 대상의 찢긴 색채가 5 이상이면, 이 스킬의 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel]\n- 이 스킬의 피해로 대상이 흐트러지지 않고 적중 시 대상의 [Sinking] 효과가 발동하지 않음
   źródło: Skills_Enemy-twth.json :: dataList[id=9104503].levelList[level=1].desc ; dataList[id=9104603].levelList[level=1].desc
   EN: [WhenUse] Coin Power +1 for every 6 ([Laceration] + [Sinking]) on target (max 2)\n[WhenUse] At less than 50% HP, or if target has 5+ Mauled Color, convert all Coins on this Skill to [SuperCoin]s\n[DefeatDuel]\n- Damage from this Skill does not Stagger the target\n- On Hit, does not trigger [Sinking] effects on the target
   PL: [WhenUse] Moc Monet +1 za każde 6 (suma [Laceration] + [Sinking]) na celu (maks. 2)\n[WhenUse] jeżeli cel ma 5+ Poszarpanych Barw, wszystkie monety tej Umiejętności zmieniają się w [SuperCoin]y\n[DefeatDuel]\n- obrażenia z tej Umiejętności nie Przełamują celu\n- przy trafieniu nie aktywuje efektów [Sinking] celu

658. [AI · name] 예리한 일격
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9011302].levelList[level=1].name
   EN: Keen Strike
   PL: Precyzyjny cios

659. [AI · name] 뒷처리
   źródło: Skills_Enemy-ycgd.json :: dataList[id=9101302].levelList[level=1].name
   EN: Clean Up
   PL: Sprzątanie

660. [AI · desc] [OnSucceedAttackHead] 피해량의 50% 만큼 흐트러짐 회복
   źródło: Skills_Enemy.json :: dataList[id=9100405].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Lower user’s Stagger Threshold by 50% of damage dealt
   PL: [OnSucceedAttackHead] obniża swój Próg Przełamania o 50% zadanych obrażeń

661. [AI · desc] [OnSucceedEvade] 흐트러짐 회복 5. 대상에게 정신 피해 5
   źródło: Skills_Enemy.json :: dataList[id=9100406].levelList[level=1].desc
   EN: [OnSucceedEvade] Lower user’s Stagger Threshold by 5; Deal 5 SP damage
   PL: [OnSucceedEvade] obniża swój Próg Przełamania o 5; zadaje 5 obrażeń Poczytalności

662. [AI · desc] [OnSucceedAttack] 대상에게 N사의 못이 5 이상 있으면 흐트러짐 상태로 만듦
   źródło: Skills_Enemy.json :: dataList[id=9100504].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=9100604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 5+ N Corp’s Nails, Stagger them
   PL: [OnSucceedAttack] jeżeli cel ma 5+ N Corp's Nails, Przełamuje go

663. [AI · desc] [OnSucceedAttack] 피해량 -50%.\n대상을 흐트러짐 상태로 만듦.
   źródło: Skills_Enemy.json :: dataList[id=9100706].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Damage -50%\nStagger target
   PL: [OnSucceedAttack] zadaje o 50% mniej obrażeń\nPrzełamuje cel

664. [AI · desc] [OnSucceedAttack] 10만큼 흐트러짐 손상
   źródło: Skills_Enemy.json :: dataList[id=9100806].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10
   PL: [OnSucceedAttack] podnosi Próg Przełamania o 10

665. [AI · desc] [OnSucceedAttackHead] 20만큼 흐트러짐 손상
   źródło: Skills_Enemy.json :: dataList[id=9100806].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Raise Stagger Threshold by 20
   PL: [OnSucceedAttackHead] podnosi Próg Przełamania o 20

666. [AI · desc] [OnSucceedAttack] 대상의 [Sinking] 위력만큼 우울 피해. 대상의 [Sinking] 횟수 1 감소
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105703].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Deal Gloom damage equal to [Sinking] Potency on target and reduce target's [Sinking] Count by 1
   PL: [OnSucceedAttack] zadaje obrażenia Przygnębienia równe Sile [Sinking] celu i zmniejsza Licznik [Sinking] celu o 1

667. [AI · desc] [OnSucceedAttack] 대상의 [Sinking] 위력 x [Sinking] 횟수만큼 우울 피해. 대상의 [Sinking] 횟수 1 감소
   źródło: Skills_Enemy_Mirror7-extreme.json :: dataList[id=7105803].levelList[level=1].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttack] Deal Gloom damage equal to ([Sinking] Potency x [Sinking] Count) on target and reduce target's [Sinking] Count by 1
   PL: [OnSucceedAttack] zadaje obrażenia Przygnębienia równe (Siła [Sinking] x Licznik [Sinking]) celu i zmniejsza Licznik [Sinking] celu o 1

668. [AI · desc] [OnSucceedAttack] 대상에게 [CandyForCharon]이 있으면, 대상은 다음 턴 흐트러짐 상태가 됨.
   źródło: Skills_fools.json :: dataList[id=899901].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] If target has [CandyForCharon], the target becomes Staggered next turn.
   PL: [OnSucceedAttack] jeżeli cel ma [CandyForCharon], w następnej turze wpada w Przełamanie.

669. [AI · desc] [OnSucceedAttackHead] [KnowledgeExplored]만큼 흐트러짐 회복
   źródło: Skills_personality-01.json :: dataList[id=1010801].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1010801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Lower user’s Stagger Threshold by [KnowledgeExplored]
   PL: [OnSucceedAttackHead] Odzyskuje [KnowledgeExplored] Przełamania

670. [AI · desc] [OnSucceedAttack] [KnowledgeExplored]만큼 흐트러짐 회복
   źródło: Skills_personality-01.json :: dataList[id=1010801].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1010801].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1010801].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1010801].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by [KnowledgeExplored]
   PL: [OnSucceedAttack] Odzyskuje [KnowledgeExplored] Przełamania

671. [AI · desc] [EndSkill] 대상이 흐트러졌거나 사망했으면, 부정적인 효과를 가장 적게 보유한 적 1명에게 [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1010903].levelList[level=3].coinlist[#3].coindescs[#1].desc
   EN: [EndSkill] If target is Staggered or Defeated, inflict 2 Potency of a random status, chosen from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking], on 1 enemy that has the fewest types of negative effects
   PL: [EndSkill] Jeżeli cel został Przełamany lub zginął, nakłada 2 Mocy losowego statusu spośród [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] na 1 wroga z najmniejszą liczbą rodzajów negatywnych efektów

672. [AI · desc] [EndSkill] 대상이 흐트러졌거나 사망했으면, 부정적인 효과를 가장 적게 보유한 적 2명에게 [Combustion], [Laceration], [Vibration], [Burst], [Sinking] 중 무작위 1개 효과 2 부여
   źródło: Skills_personality-01.json :: dataList[id=1010903].levelList[level=4].coinlist[#3].coindescs[#1].desc
   EN: [EndSkill] If target is Staggered or Defeated, inflict 2 Potency of a random status, chosen from [Combustion], [Laceration], [Vibration], [Burst], and [Sinking], on 2 enemies that have the fewest types of negative effects
   PL: [EndSkill] Jeżeli cel został Przełamany lub zginął, wybiera 1 losowy efekt spośród [Combustion], [Laceration], [Vibration], [Burst] i [Sinking] i nakłada 2 jego Mocy na 2 wrogów z najmniejszą liczbą rodzajów negatywnych efektów

673. [AI · desc] [OnSucceedAttack] 대상의 모든 [SinkingWhite]만큼 우울 피해\n- 산나비와 죽은나비의 합으로 계산
   źródło: Skills_personality-01.json :: dataList[id=1011003].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1011003].levelList[level=4].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Gloom damage equal to "All" [SinkingWhite] on target\n- "All" = the sum of both The Living and The Departed on target
   PL: [OnSucceedAttack] Zadaje obrażenia Przygnębieniem równe "wszystkim" [SinkingWhite] na celu\n- "Wszystkie" = suma Żywych i Zmarłych Motyli na celu

674. [AI · name] 로보토미때의 E.G.O보다 환상체와의 감응 정도에 따라
   źródło: Skills_personality-01.json :: dataList[id=1011102].levelList[level=1].name ; dataList[id=1011102].levelList[level=2].name ; dataList[id=1011102].levelList[level=4].name
   EN: when juxtaposed with E.G.O gear from L Corp., depending on the degree of attunement to the Abnormality,
   PL: w porównaniu z ekwipunkiem E.G.O z czasów L Corp., zależnie od stopnia dostrojenia do Anomalii,

675. [AI · desc] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 최종 흐트러짐 손상의 20%만큼 분노 피해를 줌.(최대 13)
   źródło: Skills_personality-02.json :: dataList[id=1020703].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1020703].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion],\nthen deal Wrath damage equal to 20% of the final Stagger Threshold raised by [VibrationExplosion] (max 13)
   PL: [OnSucceedAttack] Wybuch Wstrząsu\nPrzy Wybuchu Wstrząsu zadaje obrażenia Gniewu równe 20% końcowego podniesienia Progu Przełamania (maks. 13)

676. [AI · desc] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 최종 흐트러짐 손상의 20%만큼 분노 피해를 줌.(최대 13)\n진동 횟수 3 감소
   źródło: Skills_personality-02.json :: dataList[id=1020703].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion],\nthen deal Wrath damage equal to 20% of the final Stagger Threshold raised by [VibrationExplosion] (max 13)\nReduce [Vibration] Count by 3
   PL: [OnSucceedAttack] Wybuch Wstrząsu\nPrzy Wybuchu Wstrząsu zadaje obrażenia Gniewu równe 20% końcowego podniesienia Progu Przełamania (maks. 13)\nZmniejsza Licznik Wstrząsu o 3

677. [AI · desc] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 최종 흐트러짐 손상의 30%만큼 분노 피해를 줌.(최대 20)
   źródło: Skills_personality-02.json :: dataList[id=1020703].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1020703].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion],\nthen deal Wrath damage equal to 30% of the final Stagger Threshold raised by [VibrationExplosion] (max 20)
   PL: [OnSucceedAttack] Wybuch Wstrząsu\nPrzy Wybuchu Wstrząsu zadaje obrażenia Gniewu równe 30% końcowego podniesienia Progu Przełamania (maks. 20)

678. [AI · desc] [OnSucceedAttack] 진동 폭발\n진동 폭발 시 최종 흐트러짐 손상의 30%만큼 분노 피해를 줌.(최대 20)\n진동 횟수 3 감소
   źródło: Skills_personality-02.json :: dataList[id=1020703].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger [VibrationExplosion],\nthen deal Wrath damage equal to 30% of the final Stagger Threshold raised by [VibrationExplosion] (max 20)\nReduce [Vibration] Count by 3
   PL: [OnSucceedAttack] Wybuch Wstrząsu\nPrzy Wybuchu Wstrząsu zadaje obrażenia Gniewu równe 30% końcowego podniesienia Progu Przełamania (maks. 20)\nZmniejsza Licznik Wstrząsu o 3

679. [AI · desc] [CanDuelGuard]\n[SupportProtect] 전용 스킬\n[BeforeUse] [EnhanceZilu]가 10 이상이면, '흑수 묘 오의 - 운해현현'으로 발동됨\n[WhenUse] 자신이 이번 전투에서 잃은 체력 누적 10% 당, 이 스킬의 방어 레벨 +1 (최대 6. 발동 시점 최대 체력 기준)\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] [Protection] 2 얻음 (턴 당 1회)
   źródło: Skills_personality-02.json :: dataList[id=1021206].levelList[level=1].desc
   EN: [CanDuelGuard]\nExclusive Skill for [SupportProtect]\n[BeforeUse] At 10+ [EnhanceZilu], activates "Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation" instead\n[WhenUse] This Skill gains +1 Defense Level for every 10% HP this unit has cumulatively lost in this Encounter (max 6; based on max HP at the time of activation)\n[WhenUse] Cannot be Staggered by damage until this Skill ends\n[WhenUse] Gain 2 [Protection] (once per turn)
   PL: [CanDuelGuard]\nUmiejętność wyłącznie dla [SupportProtect]\n[BeforeUse] Przy 10+ [EnhanceZilu] zamiast tego uruchamia „Wyższy Heishou - Technika Mao: Objawienie Morza Chmur”\n[WhenUse] Ta Umiejętność zyskuje +1 Poziomu Obrony za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)\n[WhenUse] Do końca działania tej Umiejętności nie zostaje Przełamana przez obrażenia\n[WhenUse] Zyskuje 2 [Protection] (1 raz na turę)

680. [AI · desc] [CanDuelGuard]\n[SupportProtect] 전용 스킬\n[BeforeUse] [EnhanceZilu]가 10 이상이면, '흑수 묘 오의 - 운해현현'으로 발동됨\n[WhenUse] 자신이 이번 전투에서 잃은 체력 누적 10% 당, 이 스킬의 방어 레벨 +1 (최대 6. 발동 시점 최대 체력 기준)\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] [Protection] 2 얻음 (턴 당 1회)<style="highlight"></style>
   źródło: Skills_personality-02.json :: dataList[id=1021206].levelList[level=4].desc
   EN: [CanDuelGuard]\nExclusive Skill for [SupportProtect]\n[BeforeUse] At 10+ [EnhanceZilu], activates "Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation" instead\n[WhenUse] This Skill gains +1 Defense Level for every 10% HP this unit has cumulatively lost in this Encounter (max 6; based on max HP at the time of activation)\n[WhenUse] Cannot be Staggered by damage until this Skill ends\n[WhenUse] Gain 2 [Protection] (once per turn)<style="highlight"></style>
   PL: [CanDuelGuard]\nUmiejętność wyłącznie dla [SupportProtect]\n[BeforeUse] Przy 10+ [EnhanceZilu] zamiast tego uruchamia „Wyższy Heishou - Technika Mao: Objawienie Morza Chmur”\n[WhenUse] Ta Umiejętność zyskuje +1 Poziomu Obrony za każde 10% łącznie utraconego HP tej jednostki podczas tej potyczki (maks. 6; według Maks. HP z chwili uruchomienia)\n[WhenUse] Do końca działania tej Umiejętności nie zostaje Przełamana przez obrażenia\n[WhenUse] Zyskuje 2 [Protection] (1 raz na turę)<style="highlight"></style>

681. [AI · desc] [OnSucceedAttack] 흐트러짐 3 회복
   źródło: Skills_personality-03.json :: dataList[id=1030604].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1030604].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 3
   PL: [OnSucceedAttack] Odzyskuje 3 Przełamania

682. [AI · desc] [OnSucceedAttack] 흐트러짐 5 회복
   źródło: Skills_personality-03.json :: dataList[id=1030604].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1030604].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 5
   PL: [OnSucceedAttack] Odzyskuje 5 Przełamania

683. [AI · desc] [OnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상
   źródło: Skills_personality-04.json :: dataList[id=1040803].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 20% of damage dealt
   PL: [OnSucceedAttack] podniesienie Progu Przełamania o 20% zadanych obrażeń

684. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐 상태면, 크리티컬 피해량 +20%
   źródło: Skills_personality-04.json :: dataList[id=1040803].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] If target is Staggered, deal +20% Damage on Critical Hit
   PL: [OnSucceedAttack] Jeżeli cel jest Przełamany, zadaje +20% obrażeń przy trafieniu krytycznym

685. [AI · desc] [OnSucceedAttack] 피해량의 30%만큼 흐트러짐 손상
   źródło: Skills_personality-04.json :: dataList[id=1040803].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 30% of damage dealt
   PL: [OnSucceedAttack] podniesienie Progu Przełamania o 30% zadanych obrażeń

686. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐 상태면, 크리티컬 피해량 +40%
   źródło: Skills_personality-04.json :: dataList[id=1040803].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] If target is Staggered, deal +40% Damage on Critical Hit
   PL: [OnSucceedAttack] Jeżeli cel jest Przełamany, zadaje +40% obrażeń przy trafieniu krytycznym

687. [AI · desc] [OnSucceedAttack] 대상의 [Sinking]만큼 우울 피해
   źródło: Skills_personality-04.json :: dataList[id=1041403].levelList[level=4].coinlist[#2].coindescs[#3].desc ; dataList[id=1041406].levelList[level=3].coinlist[#0].coindescs[#4].desc
   EN: [OnSucceedAttack] Deal Gloom damage equal to [Sinking] on target
   PL: [OnSucceedAttack] Zadaje obrażenia Przygnębienia równe [Sinking] celu

688. [AI · desc] [StartBattle] 출전 인원 중 편성 순서가 가장 느린 아군 거미집 소속 인격 1명을 지정 (턴당 2회)\n- 자신의 [SojiRyoshuEntangle]이 1 이상이면. 1명 추가 지정\n- 대상이 이번 턴에 장착한 모든 스킬이 종료되거나, 흐트러졌거나, 사용할 스킬이 없으면, 대상을 ‘천살’로 일방공격 (인격당 1회)\n- 거미집 소지 제자 싱클레어는 가장 낮은 지정 우선순위를 가짐\n[StartBattle] 자신의 [Breath] 횟수 3 증가 (턴당 1회)
   źródło: Skills_personality-04.json :: dataList[id=1041504].levelList[level=1].desc
   EN: [StartBattle] Targets 1 The House of Spiders ally with the lattermost Deployment order (2 times per turn)\n- At 1+ [SojiRyoshuEntangle], target 1 additional ally\n- At Skill End of all of the Skills equipped by target this turn, or if target is Staggered, or if target does not have any Skills remaining to be used, use "Slay the Heavens - Tiansha" against target as an Unopposed Attack (once per Identity)\n - Prioritizes The House of Spiders: The Pinky Apprentice Sinclair last\n[StartBattle] Gain +3 [Breath] Count (once per turn)
   PL: [StartBattle] Namierza 1 sojuszniczą Tożsamość Domu Pajęczyn przydzieloną najpóźniej (2 razy na turę)\n- Przy 1+ [SojiRyoshuEntangle] namierza 1 dodatkowego sojusznika\n- Na koniec wszystkich Umiejętności wyposażonych przez cel w tej turze, albo gdy cel jest Przełamany albo nie ma więcej Umiejętności do użycia, używa „Zabicie Niebios - Tiansha” na celu jako ataku nieopartego (1 raz na Tożsamość)\n- Namierza Wyroczni Mały Palec Ucznia Sinclaira Domu Pajęczyn jako ostatniego\n[StartBattle] Zwiększa własny Licznik [Breath] o 3 (1 raz na turę)

689. [AI · desc] [StartBattle] 출전 인원 중 편성 순서가 가장 느린 아군 거미집 소속 인격 1명을 지정 (턴당 2회)\n- 자신의 [SojiRyoshuEntangle]이 1 이상이면. 1명 추가 지정\n- 대상이 이번 턴에 장착한 모든 스킬이 종료되거나, 흐트러졌거나, 사용할 스킬이 없으면, 대상을 ‘천살’로 일방공격 (인격당 1회)\n- 거미집 소지 제자 싱클레어는 가장 낮은 지정 우선순위를 가짐\n[StartBattle] 자신의 [Breath] 횟수 3 증가 (턴당 1회)\n<style="highlight">[OnSucceedEvade] [Breath] 1 얻음 (턴당 3회)</style>
   źródło: Skills_personality-04.json :: dataList[id=1041504].levelList[level=4].desc
   EN: [StartBattle] Targets 1 The House of Spiders ally with the lattermost Deployment order (2 times per turn)\n- At 1+ [SojiRyoshuEntangle], target 1 additional ally\n- At Skill End of all of the Skills equipped by target this turn, or if target is Staggered, or if target does not have any Skills remaining to be used, use "Slay the Heavens - Tiansha" against target as an Unopposed Attack (once per Identity)\n - Prioritizes The House of Spiders: The Pinky Apprentice Sinclair last\n[StartBattle] Gain +3 [Breath] Count (once per turn)\n<style="highlight">[OnSucceedEvade] Gain 1 [Breath] (3 times per turn)</style>
   PL: [StartBattle] Namierza 1 sojuszniczą Tożsamość Domu Pajęczyn przydzieloną najpóźniej (2 razy na turę)\n- Przy 1+ [SojiRyoshuEntangle] namierza 1 dodatkowego sojusznika\n- Na koniec wszystkich Umiejętności wyposażonych przez cel w tej turze, albo gdy cel jest Przełamany albo nie ma więcej Umiejętności do użycia, używa „Zabicie Niebios - Tiansha” na celu jako ataku nieopartego (1 raz na Tożsamość)\n- Namierza Wyroczni Mały Palec Ucznia Sinclaira Domu Pajęczyn jako ostatniego\n[StartBattle] Zwiększa własny Licznik [Breath] o 3 (1 raz na turę)\n<style="highlight">[OnSucceedEvade] Zyskuje 1 [Breath] (3 razy na turę)</style>

690. [AI · desc] [CantDuel]\n이 스킬은 대상의 수비 스킬을 발동시키지 않음\n[WhenUse] [Breath] 5 얻음\n[WhenUse] [SojiRyoshuShin] 얻음\n[EndSkill] 자신의 가장 높은 흐트러짐 구간 1개 제거 (전투당 1회)
   źródło: Skills_personality-04.json :: dataList[id=1041508].levelList[level=3].desc
   EN: [CantDuel]\nThis Skill does not trigger the target's Defense Skills\n[WhenUse] Gain 5 [Breath]\n[WhenUse] Gain [SojiRyoshuShin]\n[EndSkill] Remove this unit's first Stagger Threshold (once per Encounter)
   PL: [CantDuel]\nTa Umiejętność nie uruchamia Umiejętności obrony celu\n[WhenUse] Zyskuje 5 [Breath]\n[WhenUse] Zyskuje [SojiRyoshuShin]\n[EndSkill] Usuwa pierwszy Próg Przełamania tej jednostki (1 raz na spotkanie)

691. [AI · name] 의리 사슬
   źródło: Skills_personality-05.json :: dataList[id=1050702].levelList[level=1].name ; dataList[id=1050702].levelList[level=2].name ; dataList[id=1050702].levelList[level=4].name
   EN: Chains of Loyalty
   PL: Łańcuch lojalności

692. [AI · desc] [WhenUse] 다음 턴에 이 슬롯이 도발치 3 얻음\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WinDuel] [Breath] 5 얻음\n[DefeatDuel] 피격 후 골단 스킬 사용\n[CriticalActivated] 호흡 위력 1당 크리티컬 피해량 +2% (최대 50%)\n크리티컬 피해량 +15%\n 잃은 체력 1%당 피해량 0.5% 증가 (최대 25%)
   źródło: Skills_personality-05.json :: dataList[id=1050803].levelList[level=3].desc
   EN: [WhenUse] Gain +3 Aggro to this Skill Slot next turn\n[WhenUse] Until this Skill ends, this unit cannot be Staggered from taking damage\n[WinDuel] Gain 5 [Breath]\n[DefeatDuel] After getting hit, use 'To Claim Their Bones' Skill\n[CriticalActivated] Deal +2% damage on Critical Hit for every Poise Potency on self (Max 50%)\n+15% Damage on Critical Hit\nDeal +0.5% damage per 1% missing HP on self (Max 25%)
   PL: [WhenUse] Prowokacja tego slotu +3 w następnej turze\n[WhenUse] Do końca działania tej Umiejętności nie może zostać Przełamana przez obrażenia\n[WinDuel] Zyskuje 5 [Breath]\n[DefeatDuel] Po otrzymaniu trafienia używa Umiejętności „Łamanie Kości”\n[CriticalActivated] Zadaje +2% obrażeń przy trafieniu krytycznym za każde 1 Mocy Oddechu (maks. 50%)\n+15% obrażeń przy trafieniu krytycznym\nZadaje +0.5% obrażeń za każde 1% brakującego HP (maks. 25%)

693. [AI · desc] [WhenUse] 다음 턴에 이 슬롯이 도발치 3 얻음\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WinDuel] [Breath] 5 얻음\n[DefeatDuel] 피격 후 골단 스킬 사용\n[CriticalActivated] 호흡 위력 1당 크리티컬 피해량 +3% (최대 75%)\n크리티컬 피해량 +30%\n 잃은 체력 1%당 피해량 0.5% 증가 (최대 25%)
   źródło: Skills_personality-05.json :: dataList[id=1050803].levelList[level=4].desc
   EN: [WhenUse] Gain +3 Aggro to this Skill Slot next turn\n[WhenUse] Until this Skill ends, this unit cannot be Staggered from taking damage\n[WinDuel] Gain 5 [Breath]\n[DefeatDuel] After getting hit, use 'To Claim Their Bones' Skill\n[CriticalActivated] Deal +3% damage on Critical Hit for every Poise Potency on self (Max 75%)\n+30% Damage on Critical Hit\nDeal +0.5% damage per 1% missing HP on self (Max 25%)
   PL: [WhenUse] Prowokacja tego slotu +3 w następnej turze\n[WhenUse] Do końca działania tej Umiejętności nie może zostać Przełamana przez obrażenia\n[WinDuel] Zyskuje 5 [Breath]\n[DefeatDuel] Po otrzymaniu trafienia używa Umiejętności „Łamanie Kości”\n[CriticalActivated] Zadaje +3% obrażeń przy trafieniu krytycznym za każde 1 Mocy Oddechu (maks. 75%)\n+30% obrażeń przy trafieniu krytycznym\nZadaje +0.5% obrażeń za każde 1% brakującego HP (maks. 25%)

694. [AI · desc] [BeforeAttack] 자신의 [Breath]이 10 이상이면 공격 가중치 +1\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] 호흡 위력 1당  크리티컬 피해량 + 2% (최대 50%)\n크리티컬 피해량 +20%\n자신의 잃은 체력 1%당 피해량 0.5% 증가 (최대 25%)
   źródło: Skills_personality-05.json :: dataList[id=1050805].levelList[level=1].desc
   EN: [BeforeAttack] At 10+ [Breath], Atk Weight +1\n[WhenUse] Until this Skill ends, this unit cannot be Staggered from taking damage\n[WhenUse] Deal +2% damage on Critical Hit for every Poise Potency on self (Max 50%)\n+20% Damage on Critical Hit\nDeal +0.5% damage per 1% missing HP on self (Max 25%)
   PL: [BeforeAttack] Przy 10+ [Breath] Waga ataku +1\n[WhenUse] Do końca działania tej Umiejętności nie może zostać Przełamana przez obrażenia\n[WhenUse] Zadaje +2% obrażeń przy trafieniu krytycznym za każde 1 Mocy Oddechu (maks. 50%)\n+20% obrażeń przy trafieniu krytycznym\nZadaje +0.5% obrażeń za każde 1% własnego brakującego HP (maks. 25%)

695. [AI · desc] <style="highlight">[BeforeAttack] 자신의 [Breath] 7당 공격 가중치 +1 (최대 2)</style>\n[WhenUse] 이 스킬 종료 시까지 피해로 인해 흐트러짐 상태가 되지 않음\n[WhenUse] 호흡 위력 1당  크리티컬 피해량 + 2% (최대 50%)\n크리티컬 피해량 +<style="highlight">30</style>%\n자신의 잃은 체력 1%당 피해량 0.5% 증가 (최대 25%)\n<style="highlight">타겟이 1명이면, 피해량 +100% (집중 전투에서는 부위로 판정)</style>
   źródło: Skills_personality-05.json :: dataList[id=1050805].levelList[level=4].desc
   EN: <style="highlight">[BeforeAttack] For every 7 [Breath] on self, Atk Weight +1 (Max +2)</style>\n[WhenUse] Until this Skill ends, this unit cannot be Staggered from taking damage\n[WhenUse] Deal +2% damage on Critical Hit for every Poise Potency on self (Max 50%)\n+<style="highlight">30</style>% Damage on Critical Hit\nDeal +0.5% damage for every 1% missing HP on self (Max 25%)\n<style="highlight">If this Skill targets only a single enemy, deal +100% damage (In Focused Encounters, a single Part)</style>
   PL: <style="highlight">[BeforeAttack] Waga ataku +1 za każde 7 [Breath] (maks. 2)</style>\n[WhenUse] Do końca działania tej Umiejętności nie może zostać Przełamana przez obrażenia\n[WhenUse] Zadaje +2% obrażeń przy trafieniu krytycznym za każde 1 Mocy Oddechu (maks. 50%)\n+<style="highlight">30</style>% obrażeń przy trafieniu krytycznym\nZadaje +0.5% obrażeń za każde 1% własnego brakującego HP (maks. 25%)\n<style="highlight">Jeżeli ta Umiejętność namierza tylko 1 wroga, zadaje +100% obrażeń (w walce skupionej: pojedynczą część ciała)</style>

696. [AI · desc] [UnBrokenCoinOnSucceedAttack] 이 스킬 피해로 대상을 흐트러짐, 부위 파괴, 처치했다면, 대상 1명당 다음 턴에 [BloodArmorMeursault] 1 얻음 (최대 3)
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=3].coinlist[#3].coindescs[#2].desc
   EN: [UnBrokenCoinOnSucceedAttack] Gain 1 [BloodArmorMeursault] next turn for every target this Skill's damage Staggered, Part Broke, or defeated (max 3)
   PL: [UnBrokenCoinOnSucceedAttack] Jeżeli obrażenia tej Umiejętności Przełamały cel, zniszczyły część ciała albo go pokonały, zyskuje w nast. turze 1 [BloodArmorMeursault] za taki cel (maks. 3)

697. [AI · desc] [UnBrokenCoinOnSucceedAttack] 이 스킬 피해로 대상을 흐트러짐, 부위 파괴, 처치했다면, 대상 1명당 다음 턴에 [BloodArmorMeursault] 1 얻음 (최대 3)<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051305].levelList[level=4].coinlist[#3].coindescs[#3].desc
   EN: [UnBrokenCoinOnSucceedAttack] Gain 1 [BloodArmorMeursault] next turn for every target this Skill's damage Staggered, Part Broke, or defeated (max 3)<style="highlight"></style>
   PL: [UnBrokenCoinOnSucceedAttack] Jeżeli obrażenia tej Umiejętności Przełamały cel, zniszczyły część ciała albo go pokonały, zyskuje w nast. turze 1 [BloodArmorMeursault] za taki cel (maks. 3)<style="highlight"></style>

698. [AI · desc] [EndSkill] 대상이 흐트러짐 상태가 되거나 사망하면, 정신력 10 회복
   źródło: Skills_personality-06.json :: dataList[id=1060803].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1060803].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [EndSkill] If target is Staggered or defeated, heal 10 SP
   PL: [EndSkill] Jeżeli cel zostanie Przełamany albo pokonany, odzyskuje 10 Poczytalności

699. [AI · desc] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상
   źródło: Skills_personality-06.json :: dataList[id=1061103].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1061103].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=1061106].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1061106].levelList[level=3].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttack] Raise the target's Stagger Threshold by 10% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania celu o 10% zadanych obrażeń

700. [AI · desc] 대상이 흐트러짐 상태면 크리티컬 피해량 +30%
   źródło: Skills_personality-06.json :: dataList[id=1061103].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1061106].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: If target is Staggered, +30% Damage on Critical Hit
   PL: Jeżeli cel jest Przełamany, zadaje +30% obrażeń przy trafieniu krytycznym

701. [AI · desc] [OnSucceedAttack] 피해량의 <style="highlight">15</style>%만큼 흐트러짐 손상
   źródło: Skills_personality-06.json :: dataList[id=1061103].levelList[level=4].coinlist[#0].coindescs[#2].desc ; dataList[id=1061103].levelList[level=4].coinlist[#1].coindescs[#2].desc ; dataList[id=1061106].levelList[level=4].coinlist[#0].coindescs[#2].desc ; dataList[id=1061106].levelList[level=4].coinlist[#1].coindescs[#2].desc
   EN: [OnSucceedAttack] Raise the target's Stagger Threshold by <style="highlight">15</style>% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania celu o <style="highlight">15</style>% zadanych obrażeń

702. [AI · desc] 대상이 흐트러짐 상태면 크리티컬 피해량 +30%<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061103].levelList[level=4].coinlist[#2].coindescs[#0].desc ; dataList[id=1061106].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: If target is Staggered, +30% Damage on Critical Hit<style="highlight"></style>
   PL: Jeżeli cel jest Przełamany, zadaje +30% obrażeń przy trafieniu krytycznym<style="highlight"></style>

703. [AI · desc] <style="highlight">[OnSucceedAttack] 피해량의 5%만큼 흐트러짐 손상을 입힘</style>
   źródło: Skills_personality-06.json :: dataList[id=1061202].levelList[level=2].coinlist[#0].coindescs[#1].desc ; dataList[id=1061202].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1061202].levelList[level=2].coinlist[#2].coindescs[#1].desc
   EN: <style="highlight">[OnSucceedAttack] Raise Stagger Threshold by 5% of damage dealt</style>
   PL: <style="highlight">[OnSucceedAttack] Podnosi Próg Przełamania o 5% zadanych obrażeń</style>

704. [AI · desc] <style="highlight">[OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상을 입힘</style>
   źródło: Skills_personality-06.json :: dataList[id=1061202].levelList[level=2].coinlist[#3].coindescs[#1].desc
   EN: <style="highlight">[OnSucceedAttack] Raise Stagger Threshold by 10% of damage dealt</style>
   PL: <style="highlight">[OnSucceedAttack] Podnosi Próg Przełamania o 10% zadanych obrażeń</style>

705. [AI · desc] [OnSucceedAttack] 피해량의 5%만큼 흐트러짐 손상을 입힘<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061202].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1061202].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=1061202].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 5% of damage dealt<style="highlight"></style>
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 5% zadanych obrażeń<style="highlight"></style>

706. [AI · desc] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상을 입힘<style="highlight"></style>
   źródło: Skills_personality-06.json :: dataList[id=1061202].levelList[level=4].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10% of damage dealt<style="highlight"></style>
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 10% zadanych obrażeń<style="highlight"></style>

707. [AI · desc] 이 스킬은 수비 스킬을 발동시키지 않음\n\n[WhenUse] [Breath] 3 얻음, [Breath] 횟수 1 증가\n\n[EndSkill] 현재 행동 가능한 [HeishouComboCount]이 가장 낮은 아군 흑수에게 [HeishouComboCount] 1 부여하고, [HeishouCombo] 명령. (턴 당 1회)\n- [HeishouCombo]이 종료되면, '군주의 길을 열겠다' 사용\n- [HeishouCombo]이 발동하지 않았거나, [HeishouCombo] 종료 전 연계 중인 인격이 흐트러졌거나 사망한 경우, 대신 '혈혈단신, 사생취원' 사용
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=3].desc
   EN: This Skill does not trigger Defense Skills\n\n[WhenUse] Gain 3 [Breath] and +1 [Breath] Count\n\n[EndSkill] Among ally Heishou Pack units that can act, choose 1 unit that has the least [HeishouComboCount] Stack and apply [HeishouComboCount]; then, bestow [HeishouCombo]. (once per turn)\n- After [HeishouCombo] is complete, The Lord of Hongyuan Hong Lu activates 'I Carve the Path of a Lord'\n- If [HeishouCombo] did not activate, or if the combo Identity is Staggered or defeated before [HeishouCombo] is complete, use 'Lonesome Stand: Sacrifice to Claim the Garden' instead
   PL: Ta Umiejętność nie uruchamia Umiejętności obrony\n\n[WhenUse] Zyskuje 3 [Breath] i zwiększa Licznik [Breath] o 1\n\n[EndSkill] Wśród sojuszniczych Watah Heishou zdolnych do działania wybiera 1 jednostkę z najmniejszym stosem [HeishouComboCount], nakłada [HeishouComboCount], po czym rozkazuje [HeishouCombo]. (1 raz na turę)\n- Po zakończeniu [HeishouCombo] Władca Hongyuan Hong Lu uruchamia „Wytyczam Drogę Władcy”\n- Jeżeli [HeishouCombo] się nie uruchomiło albo Tożsamość wykonująca kombinację zostanie Przełamana albo pokonana przed jego zakończeniem, zamiast tego używa „Samotny Stand: Poświęcenie, by Zdobyć Ogród”

708. [AI · desc] 이 스킬은 수비 스킬을 발동시키지 않음\n\n<style="highlight">[WhenUse] 대상의 [Burst]과 자신의 [Breath] 합 4 당, 코인 위력 +1 (최대 3)</style>\n[WhenUse] [Breath] <style="highlight">5</style> 얻음, [Breath] 횟수 <style="highlight">3</style> 증가\n\n[EndSkill] 현재 행동 가능한 [HeishouComboCount]이 가장 낮은 아군 흑수에게 [HeishouComboCount] 1 부여하고, [HeishouCombo] 명령. (턴 당 1회)\n- [HeishouCombo]이 종료되면, '군주의 길을 열겠다' 사용\n- [HeishouCombo]이 발동하지 않았거나, [HeishouCombo] 종료 전 연계 중인 인격이 흐트러졌거나 사망한 경우, 대신 '혈혈단신, 사생취원' 사용
   źródło: Skills_personality-06.json :: dataList[id=1061303].levelList[level=4].desc
   EN: This Skill does not trigger Defense Skills\n\n<style="highlight">[WhenUse] Coin Power +1 for every 4 ([Burst] on target + [Breath] on self) (max 3)</style>\n[WhenUse] Gain <style="highlight">5</style> [Breath] and +<style="highlight">3</style> [Breath] Count\n\n[EndSkill] Among ally Heishou Pack units that can act, choose 1 unit that has the least [HeishouComboCount] Stack and apply [HeishouComboCount]; then, bestow [HeishouCombo]. (once per turn)\n- After [HeishouCombo] is complete, The Lord of Hongyuan Hong Lu activates 'I Carve the Path of a Lord'\n- If [HeishouCombo] did not activate, or if the combo Identity is Staggered or defeated before [HeishouCombo] is complete, use 'Lonesome Stand: Sacrifice to Claim the Garden' instead
   PL: Ta Umiejętność nie uruchamia Umiejętności obrony\n\n<style="highlight">[WhenUse] Moc Monet +1 za każde 4 (suma [Burst] celu i własnego [Breath]) (maks. 3)</style>\n[WhenUse] Zyskuje <style="highlight">5</style> [Breath] i zwiększa Licznik [Breath] o <style="highlight">3</style>\n\n[EndSkill] Wśród sojuszniczych Watah Heishou zdolnych do działania wybiera 1 jednostkę z najmniejszym stosem [HeishouComboCount], nakłada [HeishouComboCount], po czym rozkazuje [HeishouCombo]. (1 raz na turę)\n- Po zakończeniu [HeishouCombo] Władca Hongyuan Hong Lu uruchamia „Wytyczam Drogę Władcy”\n- Jeżeli [HeishouCombo] się nie uruchomiło albo Tożsamość wykonująca kombinację zostanie Przełamana albo pokonana przed jego zakończeniem, zamiast tego używa „Samotny Stand: Poświęcenie, by Zdobyć Ogród”

709. [AI · name] 작살박이
   źródło: Skills_personality-07.json :: dataList[id=1070702].levelList[level=1].name ; dataList[id=1070702].levelList[level=2].name ; dataList[id=1070702].levelList[level=4].name
   EN: Snagharpoon
   PL: Wbity Harpun

710. [AI · desc] [OnSucceedAttack] 피해량의 20%만큼 흐트러짐 손상 입힘
   źródło: Skills_personality-07.json :: dataList[id=1071005].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1071006].levelList[level=3].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise the target's Stagger Threshold by 20% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania celu o 20% zadanych obrażeń

711. [AI · desc] [OnSucceedAttack] 대상의 [Sinking]만큼 우울 속성 피해를 줌 (최대 15)
   źródło: Skills_personality-07.json :: dataList[id=1071005].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1071006].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Gloom Affinity damage equal to [Sinking] on target (max 15)
   PL: [OnSucceedAttack] Zadaje obrażenia atrybutu Przygnębienia równe wartości [Sinking] celu (maks. 15)

712. [AI · desc] [OnSucceedAttack] 피해량의 <style="highlight">30</style>%만큼 흐트러짐 손상 입힘
   źródło: Skills_personality-07.json :: dataList[id=1071005].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1071006].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise the target's Stagger Threshold by <style="highlight">30</style>% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania celu o <style="highlight">30</style>% zadanych obrażeń

713. [AI · desc] [OnSucceedAttack] 대상의 [Sinking]만큼 우울 속성 피해를 줌 (최대 <style="highlight">30</style>)
   źródło: Skills_personality-07.json :: dataList[id=1071005].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1071006].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict Gloom Affinity damage equal to [Sinking] on target (max <style="highlight">30</style>)
   PL: [OnSucceedAttack] Zadaje obrażenia atrybutu Przygnębienia równe wartości [Sinking] celu (maks. <style="highlight">30</style>)

714. [AI · desc] [CanDuelGuard]\n[StartBattle] 자신의 [Charge] 횟수가 15 미만이면, 아래 효과 발동\n- 다음 턴에 [WOverCharge] 얻음 (턴당 1회)\n- 턴 종료 시 자신의 가장 높은 흐트러짐 구간 1개 제거 (전투당 1회)
   źródło: Skills_personality-07.json :: dataList[id=1071304].levelList[level=1].desc
   EN: [CanDuelGuard]\n[StartBattle] At less than 15 [Charge] Count, gain the following effects:\n- Gain [WOverCharge] next turn (max 1 per turn)\n- Turn End: Remove this unit's first Stagger Threshold (once per Encounter)
   PL: [CanDuelGuard]\n[StartBattle] Przy mniej niż 15 Licznika [Charge] uruchamia poniższe efekty:\n- Zyskuje [WOverCharge] w następnej turze (maks. 1 na turę)\n- Na koniec tury usuwa pierwszy Próg Przełamania tej jednostki (1 raz na spotkanie)

715. [AI · desc] [CanDuelGuard]\n[StartBattle] 자신의 [Charge] 횟수가 15 미만이면, 아래 효과 발동\n- 다음 턴에 [WOverCharge] 얻음 (턴당 1회)\n- 턴 종료 시 자신의 가장 높은 흐트러짐 구간 1개 제거 (전투 당 1회)\n<style="highlight">- 턴 종료 시 '공간 절단 - CCA 오버드라이브' 1개를 다음 턴에 사용할 스킬 목록에 추가함 (턴당 1회)</style>
   źródło: Skills_personality-07.json :: dataList[id=1071304].levelList[level=4].desc
   EN: [CanDuelGuard]\n[StartBattle] At less than 15 [Charge] Count, gain the following effects:\n- Gain [WOverCharge] next turn (max 1 per turn)\n- Turn End: Remove this unit's first Stagger Threshold (once per Encounter)\n<style="highlight">- Turn End: Add 1 Rip Space - CCA Overdrive to the list of Skills for the next upcoming turn (once per turn)</style>
   PL: [CanDuelGuard]\n[StartBattle] Przy mniej niż 15 Licznika [Charge] uruchamia poniższe efekty:\n- Zyskuje [WOverCharge] w następnej turze (maks. 1 na turę)\n- Na koniec tury usuwa pierwszy Próg Przełamania tej jednostki (1 raz na spotkanie)\n<style="highlight">- Na koniec tury dodaje 1 „Rozcięcie Przestrzeni - CCA Overdrive” do listy Umiejętności na następną turę (1 raz na turę)</style>

716. [AI · desc] <style="highlight">[OnSucceedAttack] 흐트러짐 5 회복</style>
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=2].coinlist[#0].coindescs[#0].desc
   EN: <style="highlight">[OnSucceedAttack] Lower user's Stagger Threshold by 5</style>
   PL: <style="highlight">[OnSucceedAttack] Obniża Próg Przełamania o 5</style>

717. [AI · desc] [OnSucceedAttack] 흐트러짐 5 회복<style="highlight"></style>
   źródło: Skills_personality-07.json :: dataList[id=1071501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 5<style="highlight"></style>
   PL: [OnSucceedAttack] Obniża Próg Przełamania o 5<style="highlight"></style>

718. [AI · desc] 대상이 흐트러짐 상태면, 피해량 +20%
   źródło: Skills_personality-07.json :: dataList[id=1071505].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: If target is Staggered, deal +20% damage
   PL: Jeżeli cel jest Przełamany, zadaje +20% obrażeń

719. [AI · desc] 대상의 잃은 체력 1% 당 피해량 +0.2% (최대 20%)\n[EndSkill] 적이 흐트러짐 상태가 되거나 사망하면, 정신력이 가장 낮은 아군 1 + (가장 높은 완전 공명 수/2)명의 정신력 10 회복, 호흡 2 호흡 횟수 4 부여 (최대 2회. 최대 회복 인원 수: 4명)
   źródło: Skills_personality-08.json :: dataList[id=1080803].levelList[level=3].desc
   EN: Deal more damage based on target's missing HP (+0.2% damage per 1% missing HP, max +20%)\n[EndSkill] If target is Staggered or defeated, (1+(highest A-Reson./2)) allies with the least SP heal 10 SP, gain 2 Poise, and +4 Poise Count. (2 times max. Max # of allies that can be healed: 4)
   PL: Zadaje +0.2% obrażeń za każde 1% brakującego HP celu (maks. 20%)\n[EndSkill] Jeżeli wróg zostaje Przełamany albo ginie, 1 + (najwyższy Pełny Rezonans/2) Sojuszników z najniższą Poczytalnością odzyskuje 10 Poczytalności, zyskuje 2 Oddechu i +4 Licznika Oddechu (maks. 2 razy. Maks. liczba leczonych sojuszników: 4)

720. [AI · desc] 대상의 잃은 체력 1% 당 피해량 +0.3% (최대 30%)\n대상의 [Laceration] 5 당 코인 위력 +1 (최대 2)\n[EndSkill] 적이 흐트러짐 상태가 되거나 사망하면, 정신력이 가장 낮은 아군 1 + (가장 높은 완전 공명 수/2)명의 정신력 10 회복, 호흡 2 호흡 횟수 4 부여 (최대 4회. 최대 회복 인원 수: 4명)
   źródło: Skills_personality-08.json :: dataList[id=1080803].levelList[level=4].desc
   EN: Deal more damage based on target's missing HP (+0.3% damage per 1% missing HP, max +30%)\nCoin Power +1 for every 5 [Laceration] on target (Max 2)\n[EndSkill] If target is Staggered or defeated, (1+(highest A-Reson./2)) allies with the least SP heal 10 SP, gain 2 Poise, and gain +4 Poise Count. (4 times max. Max # of allies that can be healed: 4)
   PL: Zadaje +0.3% obrażeń za każde 1% brakującego HP celu (maks. 30%)\nMoc Monet +1 za każde 5 [Laceration] celu (maks. 2)\n[EndSkill] Jeżeli wróg zostaje Przełamany albo ginie, 1 + (najwyższy Pełny Rezonans/2) Sojuszników z najniższą Poczytalnością odzyskuje 10 Poczytalności, zyskuje 2 Oddechu i +4 Licznika Oddechu (maks. 4 razy. Maks. liczba leczonych sojuszników: 4)

721. [AI · name] 뒷처리
   źródło: Skills_personality-08.json :: dataList[id=1081101].levelList[level=1].name ; dataList[id=1081101].levelList[level=2].name ; dataList[id=1081101].levelList[level=4].name
   EN: Clean Up
   PL: Sprzątanie

722. [AI · desc] [OnSucceedAttack] 흐트러짐 6 회복
   źródło: Skills_personality-08.json :: dataList[id=1081404].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 6
   PL: [OnSucceedAttack] Obniża Próg Przełamania o 6

723. [AI · desc] [OnSucceedAttack] 흐트러짐 6 회복<style="highlight"></style>
   źródło: Skills_personality-08.json :: dataList[id=1081404].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 6<style="highlight"></style>
   PL: [OnSucceedAttack] Obniża Próg Przełamania o 6<style="highlight"></style>

724. [AI · desc] [OnSucceedAttack] 흐트러짐 5 회복
   źródło: Skills_personality-09.json :: dataList[id=1090701].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 5
   PL: [OnSucceedAttack] Odzyskuje 5 Przełamania

725. [AI · desc] [OnSucceedAttack] 흐트러짐 8 회복
   źródło: Skills_personality-09.json :: dataList[id=1090701].levelList[level=2].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 8
   PL: [OnSucceedAttack] Obniża Próg Przełamania o 8

726. [AI · desc] [OnSucceedAttack] 흐트러짐 10 회복
   źródło: Skills_personality-09.json :: dataList[id=1090701].levelList[level=4].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 10
   PL: [OnSucceedAttack] Obniża Próg Przełamania o 10

727. [AI · desc] [EndSkill] 대상이 흐트러짐 상태가 되거나 사망하면, 다음 턴에 [Agility] 1 얻음 (턴 당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091003].levelList[level=3].coinlist[#2].coindescs[#1].desc
   EN: [EndSkill] If target is Staggered or defeated, gain 1 [Agility] next turn (once per turn)
   PL: [EndSkill] Jeżeli cel zostaje Przełamany albo ginie, zyskuje 1 [Agility] w następnej turze (1 raz na turę)

728. [AI · desc] [EndSkill] 대상이 흐트러짐 상태가 되거나 사망하면, 다음 턴에 [Agility] <style="highlight">2</style> 얻음 (턴 당 1회)
   źródło: Skills_personality-09.json :: dataList[id=1091003].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [EndSkill] If target is Staggered or defeated, gain <style="highlight">2</style> [Agility] next turn (once per turn)
   PL: [EndSkill] Jeżeli cel zostaje Przełamany albo ginie, zyskuje <style="highlight">2</style> [Agility] w następnej turze (1 raz na turę)

729. [AI · desc] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상을 입힘
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1091403].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1091403].levelList[level=3].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 10% zadanych obrażeń

730. [AI · desc] [OnSucceedAttack] 피해량의 5%만큼 흐트러짐 손상을 입힘
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=3].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 5% of damage dealt
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 5% zadanych obrażeń

731. [AI · desc] [OnSucceedAttack] 피해량의 10%만큼 흐트러짐 손상을 입힘<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1091403].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=1091403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10% of damage dealt<style="highlight"></style>
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 10% zadanych obrażeń<style="highlight"></style>

732. [AI · desc] <style="highlight">- 자신의 [Charge]이 3 이상이면, 대신 피해량의 20%만큼 흐트러짐 손상을 입힘</style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: <style="highlight">- At 3+ [Charge], raise Stagger Threshold by 20% of damage dealt instead</style>
   PL: <style="highlight">- Przy 3+ [Charge] zamiast tego Podnosi Próg Przełamania o 20% zadanych obrażeń</style>

733. [AI · desc] [OnSucceedAttack] 피해량의 5%만큼 흐트러짐 손상을 입힘<style="highlight"></style>
   źródło: Skills_personality-09.json :: dataList[id=1091403].levelList[level=4].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 5% of damage dealt<style="highlight"></style>
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 5% zadanych obrażeń<style="highlight"></style>

734. [AI · name] 후회
   źródło: Skills_personality-10.json :: dataList[id=1100904].levelList[level=3].name ; dataList[id=1100904].levelList[level=4].name
   EN: Rue
   PL: Żal

735. [AI · desc] [EndCoin] 대상의 흐트러짐 상태 해제
   źródło: Skills_personality-10.json :: dataList[id=1101609].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101609].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [EndCoin] Recover target from Stagger
   PL: [EndCoin] Dochodzi z Przełamania celu

736. [AI · desc] [OnSucceedAttackHead] 자신의 진동 횟수만큼 흐트러짐 회복 (최대 10)
   źródło: Skills_personality-11.json :: dataList[id=1110501].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Lower user's Stagger Threshold for every Tremor Count on self (Max 10)
   PL: [OnSucceedAttackHead] Obniża Próg Przełamania o Licznik Wstrząsu (maks. 10)

737. [AI · desc] [OnSucceedAttack] 자신의 진동 횟수만큼 흐트러짐 회복 (최대 10)
   źródło: Skills_personality-11.json :: dataList[id=1110501].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1110501].levelList[level=4].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold for every Tremor Count on self (Max 10)
   PL: [OnSucceedAttack] Obniża Próg Przełamania o Licznik Wstrząsu (maks. 10)

738. [AI · desc] [OnSucceedAttack] 대상에게 [EchoOfMansion]가 있으면, 대상의 [Sinking] 위력의 절반만큼 우울 속성 피해를 줌 (최대 20)
   źródło: Skills_personality-11.json :: dataList[id=1110803].levelList[level=3].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttack] If target has [EchoOfMansion], inflict Gloom Affinity damage equal to half of [Sinking] Potency on target (max 20)
   PL: [OnSucceedAttack] Jeżeli cel ma [EchoOfMansion], zadaje obrażenia Przygnębienia równe połowie Mocy [Sinking] celu (maks. 20)

739. [AI · desc] [OnSucceedAttack] 대상에게 [EchoOfMansion]가 있으면, 대상의 [Sinking] 위력만큼 우울 속성 피해를 줌 (최대 30)
   źródło: Skills_personality-11.json :: dataList[id=1110803].levelList[level=4].coinlist[#3].coindescs[#1].desc
   EN: [OnSucceedAttack] If target has [EchoOfMansion], inflict Gloom Affinity damage equal to [Sinking] Potency on target (max 30)
   PL: [OnSucceedAttack] Jeżeli cel ma [EchoOfMansion], zadaje obrażenia Przygnębienia równe Mocy [Sinking] celu (maks. 30)

740. [AI · desc] [EndSkill] 대상이 흐트러짐 상태가 되거나 사망했으면, 자신을 제외하고 정신력이 가장 높은 아군 1명에게 다음 턴에 [PenetrateDamageUp] 1 부여
   źródło: Skills_personality-11.json :: dataList[id=1110903].levelList[level=3].coinlist[#1].coindescs[#2].desc
   EN: [EndSkill] If target is Staggered or defeated, apply 1 [PenetrateDamageUp] next turn to 1 other ally with the highest SP
   PL: [EndSkill] Jeżeli cel zostaje Przełamany albo ginie, nakłada 1 [PenetrateDamageUp] w następnej turze na 1 innego Sojusznika z najwyższą Poczytalnością

741. [AI · desc] [EndSkill] 대상이 흐트러짐 상태가 되거나 사망했으면, 자신을 제외하고 정신력이 가장 높은 아군 1명에게 다음 턴에 [PenetrateDamageUp] 1 부여. <style="highlight">대상이 약지 소속 조직원이면 [PenetrateResultUp] 1 추가 부여</style>
   źródło: Skills_personality-11.json :: dataList[id=1110903].levelList[level=4].coinlist[#1].coindescs[#2].desc
   EN: [EndSkill] If target is Staggered or defeated, apply 1 [PenetrateDamageUp] next turn to 1 other ally with the highest SP. <style="highlight">If the affected ally is a member of the Ring, apply 1 [PenetrateResultUp] as well</style>
   PL: [EndSkill] Jeżeli cel zostaje Przełamany albo ginie, nakłada 1 [PenetrateDamageUp] w następnej turze na 1 innego Sojusznika z najwyższą Poczytalnością. <style="highlight">Jeżeli ten sojusznik należy do Pierścienia, nakłada dodatkowo 1 [PenetrateResultUp]</style>

742. [AI · desc] <style="highlight">[OnSucceedAttack] 흐트러짐 손상 5</style>
   źródło: Skills_personality-11.json :: dataList[id=1111501].levelList[level=4].coinlist[#0].coindescs[#1].desc
   EN: <style="highlight">[OnSucceedAttack] Raise Stagger Threshold by 5</style>
   PL: <style="highlight">[OnSucceedAttack] Podnosi Próg Przełamania o 5</style>

743. [AI · desc] [OnSucceedAttack] 흐트러짐 회복 5
   źródło: Skills_personality-11.json :: dataList[id=1111504].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by 5
   PL: [OnSucceedAttack] Obniża Próg Przełamania o 5

744. [AI · desc] [OnSucceedAttack] 흐트러짐 회복 <style="highlight">10</style>
   źródło: Skills_personality-11.json :: dataList[id=1111504].levelList[level=4].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Lower user's Stagger Threshold by <style="highlight">10</style>
   PL: [OnSucceedAttack] Obniża Próg Przełamania o <style="highlight">10</style>

745. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 5
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=3].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 5
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 5

746. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 <style="highlight">10</style>
   źródło: Skills_personality-11.json :: dataList[id=1111505].levelList[level=4].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by <style="highlight">10</style>
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o <style="highlight">10</style>

747. [AI · desc] [OnSucceedAttack] 흐트러짐 손상 10
   źródło: Skills_personality-11.json :: dataList[id=1111508].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1111508].levelList[level=3].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] Raise Stagger Threshold by 10
   PL: [OnSucceedAttack] Podnosi Próg Przełamania o 10

748. [AI · desc] [WhenUse] 대상의 [Sinking] 횟수 3 당 합 위력 +1 (최대 2)\n[EndSkill] 대상이 흐트러짐 상태면, [Sinking] 횟수 3 증가\n[EndSkill] 대상이 사망했으면, 무작위 적 1명의 [Sinking] 횟수 3 증가
   źródło: Skills_personality-12.json :: dataList[id=1120903].levelList[level=3].desc
   EN: [WhenUse] Clash Power +1 for every 3 [Sinking] Count on target (max 2)\n[EndSkill] If target is Staggered, inflict +3 [Sinking] Count\n[EndSkill] If target is defeated, inflict +3 [Sinking] Count on 1 random enemy
   PL: [WhenUse] Moc Starcia +1 za każde 3 Licznika [Sinking] celu (maks. 2)\n[EndSkill] Jeżeli cel jest Przełamany, zwiększa Licznik [Sinking] o 3\n[EndSkill] Jeżeli cel ginie, zwiększa Licznik [Sinking] o 3 u 1 losowego wroga

749. [AI · desc] [WhenUse] 대상의 [Sinking] 횟수 3 당 합 위력 +1 (최대 3)\n[EndSkill] 대상이 흐트러짐 상태면, [Sinking] 횟수 3 증가\n[EndSkill] 대상이 사망했으면, 무작위 적 2명의 [Sinking] 횟수 3 증가
   źródło: Skills_personality-12.json :: dataList[id=1120903].levelList[level=4].desc
   EN: [WhenUse] Clash Power +1 for every 3 [Sinking] Count on target (max 3)\n[EndSkill] If target is Staggered, inflict +3 [Sinking] Count\n[EndSkill] If target is defeated, inflict +3 [Sinking] Count on 2 random enemies
   PL: [WhenUse] Moc Starcia +1 za każde 3 Licznika [Sinking] celu (maks. 3)\n[EndSkill] Jeżeli cel jest Przełamany, zwiększa Licznik [Sinking] o 3\n[EndSkill] Jeżeli cel ginie, zwiększa Licznik [Sinking] o 3 u 2 losowych wrogów

750. [AI · desc] [OnSucceedAttack] 대상이 흐트러짐 상태이거나, 적(본체)의 체력이 20% 이하이거나, 대상에게 [HorrHurtNightStiletto]가 있으면, ‘메르체’ 사용
   źródło: Skills_personality-12.json :: dataList[id=1121303].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=1121303].levelList[level=4].coinlist[#3].coindescs[#2].desc
   EN: [OnSucceedAttack] If target is Staggered, or has [HorrHurtNightStiletto], or if the enemy(Core) has 20%- HP, use 'Mercé'
   PL: [OnSucceedAttack] Jeżeli cel jest Przełamany, ma [HorrHurtNightStiletto] albo wróg (Rdzeń) ma 20% HP lub mniej, stosuje „Mercé”

751. [AI · desc] [OnSucceedAttack] 대상에게 [DelusionGregBigBird]이 있으면, 이 코인 최종 피해량의 60%만큼 우울 피해
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=3].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If target has [DelusionGregBigBird], deal Gloom damage equal to 60% of this Coin's final damage
   PL: [OnSucceedAttack] Jeżeli cel ma [DelusionGregBigBird], zadaje obrażenia Przygnębienia równe 60% końcowych obrażeń tej monety

752. [AI · summary] [OnSucceedAttack] 이 코인 최종 피해량의 60%만큼 우울 피해
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=3].coinlist[#2].coindescs[#1].summary
   EN: [OnSucceedAttack] Deal (60% of this Coin's final damage) Gloom damage
   PL: [OnSucceedAttack] Zadaje obrażenia Przygnębienia równe 60% końcowych obrażeń tej monety

753. [AI · desc] [OnSucceedAttack] 대상에게 [DelusionGregBigBird]이 있으면, 이 코인 최종 피해량의 80%만큼 우울 피해
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=4].coinlist[#2].coindescs[#1].desc
   EN: [OnSucceedAttack] If target has [DelusionGregBigBird], deal Gloom damage equal to 80% of this Coin's final damage
   PL: [OnSucceedAttack] Jeżeli cel ma [DelusionGregBigBird], zadaje obrażenia Przygnębienia równe 80% końcowych obrażeń tej monety

754. [AI · summary] [OnSucceedAttack] 이 코인 최종 피해량의 80%만큼 우울 피해
   źródło: Skills_personality-12.json :: dataList[id=1121403].levelList[level=4].coinlist[#2].coindescs[#1].summary
   EN: [OnSucceedAttack] Deal (80% of this Coin's final damage) Gloom damage
   PL: [OnSucceedAttack] Zadaje obrażenia Przygnębienia równe 80% końcowych obrażeń tej monety
