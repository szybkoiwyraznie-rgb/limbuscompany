# Zwrotka AI B05 — Aktualizacja 27283367: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `Skills` · elementów: 277

1. [AI · desc] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163801].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] nakłada 1 [Burst]


2. [AI · desc] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163801].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] nakłada 1 Licznika [Burst]


3. [AI · desc] [WhenUse] 대상의 [Burst]과 [Vibration]의 합이 6 이상이라면, 기본 위력 +3\n[DefeatDuel] 대상의 [Vibration] 위력 2 감소
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163801].levelList[level=1].desc
   limit: do 160 znaków
   EN: [WhenUse] If target has 6+ ([Burst] + [Vibration]), Base Power +3\n[DefeatDuel] Reduce target's [Vibration] Potency by 2
   PL: [WhenUse] jeżeli cel ma 6+ (suma [Burst] i [Vibration]), Moc Bazowa +3\n[DefeatDuel] zmniejsza Siłę [Vibration] celu o 2


4. [AI · name] 철마쇄(鐵馬碎)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163801].levelList[level=1].name
   limit: do 40 znaków
   EN: Ironsteed Trample
   PL: Żelazny rumak tratuje


5. [AI · desc] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] nakłada 3 Licznika [Burst]


6. [AI · desc] [OnSucceedAttack] [Vibration] 3 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 3 [Vibration]
   PL: [OnSucceedAttack] nakłada 3 [Vibration]


7. [AI · desc] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=163804].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] nakłada 2 [Burst]


8. [AI · desc] [OnSucceedAttack] [Vibration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +2 [Vibration] Count
   PL: [OnSucceedAttack] nakłada +2 Licznika [Vibration]


9. [AI · desc] [WhenUse] 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 4)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].desc
   limit: do 120 znaków
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on target (max 4)
   PL: [WhenUse] Moc Bazowa +2 za każde 4 (suma [Burst] i [Vibration] celu) (maks. 4)


10. [AI · name] 파도쇄(破蹈碎)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163802].levelList[level=1].name
   limit: do 40 znaków
   EN: Rupturing Trample
   PL: Tratujące kopyto


11. [AI · desc] [OnSucceedAttack] [Burst] 8 부여, [Burst] 횟수 5 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163803].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 8 [Burst] and +5 [Burst] Count
   PL: [OnSucceedAttack] nakłada 8 [Burst] i zwiększa Licznik [Burst] o 5


12. [AI · desc] [WhenUse] 대상의 [Burst]과 [Vibration]의 합이 6 이상이라면, 기본 위력 +2\n[WhenUse] 자신의 정신력이 -30 이하라면 코인이 뒷면으로 고정됨\n[DefeatDuel] 대상의 [Vibration] 위력 2 감소
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163803].levelList[level=1].desc
   limit: do 240 znaków
   EN: [WhenUse] If target has 6+ ([Burst] + [Vibration]), Base Power +2\n[WhenUse] At -30 or lower SP, this unit's Coins always flip Tails\n[DefeatDuel] Reduce target's [Vibration] Potency by 2
   PL: [WhenUse] jeżeli cel ma 6+ (suma [Burst] i [Vibration]), Moc Bazowa +2\n[WhenUse] przy SP równym -30 lub niższym wszystkie Monety tej jednostki zawsze wypadają jako Rewers\n[DefeatDuel] zmniejsza Siłę [Vibration] celu o 2


13. [AI · name] 마진분쇄(馬陣粉碎)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163803].levelList[level=1].name
   limit: do 40 znaków
   EN: Line-Crushing Cavalry Charge
   PL: Szarża miażdżąca szyki


14. [AI · desc] [OnSucceedAttack] [Vibration] 횟수 1 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +1 [Vibration] Count
   PL: [OnSucceedAttack] zwiększa Licznik [Vibration] o 1


15. [AI · desc] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] nakłada 2 Licznika [Burst]


16. [AI · desc] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] nakłada 2 [Vibration]


17. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=163805].levelList[level=1].coinlist[#3].coindescs[#1].desc ; dataList[id=163806].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=163807].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=163807].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=163807].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=163807].levelList[level=1].coinlist[#3].coindescs[#1].desc ; dataList[id=163808].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=163808].levelList[level=1].coinlist[#3].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion], po czym zmniejsza Licznik [Vibration] celu o 1.


18. [AI · desc] [WhenUse] 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 4)\n- 대상의 [Burst]과 [Vibration]의 합이 15 이상이라면 빼기 코인 위력 +1
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].desc
   limit: do 190 znaków
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on target (max 4)\n- At 15+ ([Burst] + [Vibration]) on target, Minus Coin Power +1
   PL: [WhenUse] Moc Bazowa +2 za każde 4 (suma [Burst] i [Vibration] celu) (maks. 4)\n- jeżeli cel ma 15+ (suma [Burst] i [Vibration]), Moc Monet Minus +1


19. [AI · name] 격쇄참(擊碎斬)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163804].levelList[level=1].name
   limit: do 40 znaków
   EN: Trample and Decapitate
   PL: Stratować i ściąć


20. [AI · desc] [SuperCoin]
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163805].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=163805].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=163805].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=163806].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163806].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=163807].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163807].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=163807].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=163807].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=163808].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163808].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=163808].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=163808].levelList[level=1].coinlist[#3].coindescs[#0].desc ; dataList[id=163903].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163903].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=163903].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=163908].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [SuperCoin]
   PL: [SuperCoin]


21. [AI · desc] [UnBrokenCoinOnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=163805].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Burst]
   PL: [UnBrokenCoinOnSucceedAttack] nakłada 2 [Burst]


22. [AI · desc] [UnBrokenCoinOnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 2 [Vibration]
   PL: [UnBrokenCoinOnSucceedAttack] nakłada 2 [Vibration]


23. [AI · desc] [OnSucceedAttack] 서브 타겟에게 다음 턴에 [SweptAwayWei] 1 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict [SweptAwayWei] against sub-targets next turn
   PL: [OnSucceedAttack] nakłada [SweptAwayWei] celom drugorzędnym w następnej turze


24. [AI · desc] [WhenUse] 메인 타겟 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 4)\n- 메인 타겟 대상의 [Burst]과 [Vibration]의 합이 10 이상이라면 빼기 코인 위력 +1\n[DefeatDuel] 기본 위력 8 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].desc
   limit: do 350 znaków
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on the main target (max 4)\n- At 10+ ([Burst] + [Vibration]) on the main target, Minus Coin Power +1\n[DefeatDuel] Base Power -8\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Bazowa +2 za każde 4 (suma [Burst] i [Vibration] głównego celu) (maks. 4)\n- Jeżeli suma [Burst] i [Vibration] głównego celu wynosi 10 lub więcej, Moc Monet minus +1\n[DefeatDuel] Moc Bazowa -8\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu


25. [AI · name] 더러운 뱀들이… 뭉개주지…
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163805].levelList[level=1].name
   limit: do 60 znaków
   EN: Filthy snakes... I'll crush you all...
   PL: Plugawe węże… Zmiażdżę was…


26. [AI · desc] [OnSucceedAttack] 메인 타겟이라면 [Vibration] 5 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] If it's the main target, inflict +5 [Vibration]
   PL: [OnSucceedAttack] jeżeli to główny cel, nakłada +5 [Vibration]


27. [AI · desc] [UnBrokenCoinOnSucceedAttack] 서브 타겟 1명에게 [Vibration] 3 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 3 [Vibration] against 1 sub-target
   PL: [UnBrokenCoinOnSucceedAttack] nakłada 3 [Vibration] 1 celowi drugorzędnemu


28. [AI · desc] [UnBrokenCoinOnSucceedAttack] 서브 타겟에게 다음 턴에 [SweptAwayWei] 1 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict [SweptAwayWei] against sub-targets next turn
   PL: [UnBrokenCoinOnSucceedAttack] nakłada [SweptAwayWei] celom drugorzędnym w następnej turze


29. [AI · desc] [WhenUse] 메인 타겟 대상의 [Burst]과 [Vibration]의 합 4 당, 기본 위력 +2 (최대 6)\n[DefeatDuel] 기본 위력 5 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].desc
   limit: do 260 znaków
   EN: [WhenUse] Base Power +2 for every 4 ([Burst] + [Vibration]) on the main target (max 6)\n[DefeatDuel] Base Power -5\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Bazowa +2 za każde 4 (suma [Burst] i [Vibration] głównego celu) (maks. 6)\n[DefeatDuel] Moc Bazowa -5\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu


30. [AI · name] 분마천진(奔馬穿陣)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163806].levelList[level=1].name
   limit: do 40 znaków
   EN: Swiftsteed Linebreaker
   PL: Rącza szarża przez szyki


31. [AI · desc] [Vibration] 위력이 가장 적은 적을 타겟팅 함\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>대상에게 [Vibration]이 없으면,</color></mark></b></u> 기본 위력 -5\n[WhenUse] 대상의 [Vibration] 2당 기본 위력 +1 (최대 5)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>대상에게 [Vibration]이 없으면,</color></mark></b></u> 피해량 90% 감소\n[DefeatDuel] 기본 위력 4 감소\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].desc
   limit: do 440 znaków
   EN: Prioritizes the target with the least [Vibration] Potency\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>If target does not have [Vibration],</color></mark></b></u> Base Power -5\n[WhenUse] Base Power +1 for every 2 [Vibration] on target (max 5)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>If target does not have [Vibration],</color></mark></b></u> deal -90% damage\n[DefeatDuel] Base Power -4\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Celuje we wroga z najmniejszą Siłą [Vibration]\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>Jeżeli cel nie ma [Vibration],</color></mark></b></u> Moc Bazowa -5\n[WhenUse] Moc Bazowa +1 za każde 2 [Vibration] celu (maks. 5)\n[BeforeAttack] <color=#ff6000><mark color=#ff000040><b><u>Jeżeli cel nie ma [Vibration],</color></mark></b></u> zadaje o 90% mniej obrażeń\n[DefeatDuel] Moc Bazowa -4\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu


32. [AI · name] 이 앞을 지나갈 순 없다…!
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163807].levelList[level=1].name
   limit: do 40 znaków
   EN: You Shall Not Pass...!
   PL: Tędy nie przejdziesz…!


33. [AI · desc] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] nakłada 5 [Burst]


34. [AI · desc] [UnBrokenCoinOnSucceedAttack] [Burst] 5 부여, [Burst] 횟수 5 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Burst] and +5 [Burst] Count
   PL: [UnBrokenCoinOnSucceedAttack] nakłada 5 [Burst] i zwiększa Licznik [Burst] o 5


35. [AI · desc] [OnSucceedAttack] [Vibration] 5 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 5 [Vibration]
   PL: [OnSucceedAttack] nakłada 5 [Vibration]


36. [AI · desc] [UnBrokenCoinOnSucceedAttack] [Vibration] 5 부여, [Vibration] 횟수 5 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 5 [Vibration] and +5 [Vibration] Count
   PL: [UnBrokenCoinOnSucceedAttack] nakłada 5 [Vibration] i zwiększa Licznik [Vibration] o 5


37. [AI · desc] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소.
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].coinlist[#3].coindescs[#2].desc
   limit: do 140 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1.
   PL: [UnBrokenCoinOnSucceedAttack] uruchamia [VibrationExplosion], po czym zmniejsza Licznik [Vibration] celu o 1.


38. [AI · desc] 자신의 잃은 HP 1% 당 피해량 +1% (최대 80%)\n[BeforeAttack] 자신의 체력이 50% 이하라면 가중치 추가로 2 증가\n[BeforeAttack] 자신에게 [LegStrengthHorse]가 없다면, 이 스킬의 피해량 + 120%, 다음 턴에 [Vulnerable] 2를 얻음\n[DefeatDuel] 기본 위력 12 감소\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].desc
   limit: do 460 znaków
   EN: Deal +1% damage for every 1% missing HP on self (max 80%)\n[BeforeAttack] At 50% or less HP, gain +2 more Atk Weight\n[BeforeAttack] If this unit does not have [LegStrengthHorse], this Skill deals +120% damage; then, gain 2 [Vulnerable] next turn\n[DefeatDuel] Base Power -12\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: zadaje +1% obrażeń za każde 1% brakującego HP jednostki (maks. 80%)\n[BeforeAttack] przy HP równym 50% lub mniej dodatkowo Waga Ataku +2\n[BeforeAttack] jeżeli jednostka nie ma [LegStrengthHorse], ta Umiejętność zadaje +120% obrażeń, a następnie zyskuje 2 [Vulnerable] w następnej turze\n[DefeatDuel] Moc Bazowa -12\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu


39. [AI · name] 광마열공충(狂馬裂空衝)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163808].levelList[level=1].name
   limit: do 40 znaków
   EN: Mad Steed's Voidrender
   PL: Szalony rumak rozdziera pustkę


40. [AI · desc] [OnSucceedAttack] [Laceration] 3 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163901].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163903].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=163903].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=163903].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 3 [Laceration]
   PL: [OnSucceedAttack] nakłada 3 [Laceration]


41. [AI · desc] [OnSucceedAttack] [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163901].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=163902].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163904].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] zwiększa Licznik [Laceration] o 2


42. [AI · desc] [WhenUse] 대상의 [Laceration] 5 당, 코인 위력 +1 (최대 2)\n[WhenUse] [SipOfAlcoholJin] 1 얻음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163901].levelList[level=1].desc ; dataList[id=163902].levelList[level=1].desc
   limit: do 140 znaków
   EN: [WhenUse] Coin Power +1 for every 5 [Laceration] on target (max 2)\n[WhenUse] Gain 1 [SipOfAlcoholJin]
   PL: [WhenUse] Moc Monety +1 za każde 5 [Laceration] celu (maks. 2)\n[WhenUse] zyskuje 1 [SipOfAlcoholJin]


43. [AI · name] 전선참(前旋斬)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163901].levelList[level=1].name
   limit: do 40 znaków
   EN: Frontal Swirl (前旋斬)
   PL: Cięcie z obrotu


44. [AI · desc] [OnSucceedAttack] [Laceration] 4 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163902].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=163904].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 4 [Laceration]
   PL: [OnSucceedAttack] nakłada 4 [Laceration]


45. [AI · desc] [OnSucceedAttack] 대상의 [Laceration]이 5 이상이면, [Laceration] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163902].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] If target has 5+ [Laceration], inflict +2 [Laceration] Count
   PL: [OnSucceedAttack] jeżeli cel ma 5+ [Laceration], nakłada +2 Licznika [Laceration]


46. [AI · name] 인도주(咽道酒)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163902].levelList[level=1].name
   limit: do 60 znaków
   EN: Way of the Open-throat Chugging (咽道酒)
   PL: Picie na rozwartą gardziel


47. [AI · desc] [UnBrokenCoinOnSucceedAttack] [Laceration] 횟수 3 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Laceration] Count
   PL: [UnBrokenCoinOnSucceedAttack] nakłada 3 Licznika [Laceration]


48. [AI · desc] [WhenUse] 대상의 [Laceration]이 5 이상이면, 코인 위력 +1\n[WhenUse] 대상의 [DrunkBlood] 당, 기본 위력 +1 (최대 2)\n[WinDuel] [SipOfAlcoholJin] 1 얻음\n[DefeatDuel] [SipOfAlcoholJin] 2 감소
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].desc
   limit: do 260 znaków
   EN: [WhenUse] If target has 5+ [Laceration], Coin Power +1\n[WhenUse] Base Power +1 for every [DrunkBlood] Count on target (max 2)\n[WinDuel] Gain 1 [SipOfAlcoholJin]\n[DefeatDuel] Lose 2 [SipOfAlcoholJin]
   PL: [WhenUse] jeżeli cel ma 5+ [Laceration], Moc Monety +1\n[WhenUse] Moc Bazowa +1 za każdy Licznik [DrunkBlood] celu (maks. 2)\n[WinDuel] zyskuje 1 [SipOfAlcoholJin]\n[DefeatDuel] traci 2 [SipOfAlcoholJin]


49. [AI · name] 낙주(落酒)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163903].levelList[level=1].name
   limit: do 40 znaków
   EN: Waterfall (落酒)
   PL: Wodospad trunku


50. [AI · desc] 대상의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 20%)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163904].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +1% damage for every ([Laceration] + [Laceration] Count) on the target (max 20%)
   PL: zadaje +1% obrażeń za każde ([Laceration] + Licznik [Laceration]) celu (maks. 20%)


51. [AI · desc] [OnSucceedAttack] 자신의 [SipOfAlcoholJin]이 3 이상이면, 이 코인 1회 재사용 (스킬당 1회)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163904].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 130 znaków
   EN: [OnSucceedAttack] If this unit has 3+ [SipOfAlcoholJin], reuse this Skill once (once per Skill)
   PL: [OnSucceedAttack] jeżeli jednostka ma 3+ [SipOfAlcoholJin], używa tej Umiejętności ponownie 1 raz (1 raz na Umiejętność)


52. [AI · desc] [WhenUse] 대상의 [Laceration] 5 당, 코인 위력 +1 (최대 2)\n[WhenUse] 대상의 [DrunkBlood] 당, 기본 위력 +1 (최대 2)\n[WhenUse] [SipOfAlcoholJin]이 3 이상이면, 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163904].levelList[level=1].desc
   limit: do 370 znaków
   EN: [WhenUse] Coin Power +1 for every 5 [Laceration] on target (max 2)\n[WhenUse] Base Power +1 for every [DrunkBlood] on target (max 2)\n[WhenUse] At 3+ [SipOfAlcoholJin], convert all Coins to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Monety +1 za każde 5 [Laceration] celu (maks. 2)\n[WhenUse] Moc Bazowa +1 za każde [DrunkBlood] celu (maks. 2)\n[WhenUse] przy 3+ [SipOfAlcoholJin] wszystkie Monety zmieniają się w [SuperCoin]y\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu


53. [AI · name] 취(取)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163904].levelList[level=1].name
   limit: do 40 znaków
   EN: Drunklaim (取)
   PL: Pochwycenie


54. [AI · desc] 대상의 ([Laceration] + [Laceration] 횟수)당 피해량 +1% (최대 100%)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163908].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: Deal +1% damage for every ([Laceration] + [Laceration] Count) on the target (max 100%)
   PL: zadaje +1% obrażeń za każde ([Laceration] + Licznik [Laceration]) celu (maks. 100%)


55. [AI · desc] 대상의 [DrunkBlood] 당 피해량 +10% (최대 50%)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=163908].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   EN: Deal +10% damage for every [DrunkBlood] on target (max 50%)
   PL: zadaje +10% obrażeń za każde [DrunkBlood] celu (maks. 50%)


56. [AI · desc] [OnSucceedAttack] [SipOfAlcoholJin] 2 얻음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Gain 2 [SipOfAlcoholJin]
   PL: [OnSucceedAttack] zyskuje 2 [SipOfAlcoholJin]


57. [AI · desc] [OnSucceedAttack] 이 코인 최종 피해량의 (대상의 [DrunkBlood] 수치 x 5)%만큼 색욕 피해
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].coinlist[#0].coindescs[#3].desc ; dataList[id=163907].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 130 znaków
   EN: [OnSucceedAttack] Deal (([DrunkBlood] on target x 5)% of this Coin's final damage) Lust damage
   PL: [OnSucceedAttack] zadaje obrażenia Żądzy równe (wartość [DrunkBlood] celu x 5)% końcowych obrażeń tej Monety


58. [AI · desc] [WhenUse] 대상의 [Laceration] 6 당, 코인 위력 +5 (최대 10)\n[WhenUse] 메인 대상에게 [DrunkBlood]가 있으면, 모든 코인이 [SuperCoin]으로 변경됨\n[DefeatDuel] 피해량이 80%만큼 감소하고 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].desc
   limit: do 290 znaków
   EN: [WhenUse] Coin Power +5 for every 6 [Laceration] on target (max 10)\n[WhenUse] If target has [DrunkBlood], convert all Coins to [SuperCoin]s\n[DefeatDuel] Deal -80% damage and damage dealt by this Skill cannot Stagger the target
   PL: [WhenUse] Moc Monety +5 za każde 6 [Laceration] celu (maks. 10)\n[WhenUse] jeżeli główny cel ma [DrunkBlood], wszystkie Monety zmieniają się w [SuperCoin]y\n[DefeatDuel] zadaje o 80% mniej obrażeń, a obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu


59. [AI · name] 진진종참(眞鎭終斬)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163905].levelList[level=1].name
   limit: do 50 znaków
   EN: True Decapitation Deathblow (眞鎭終斬)
   PL: Prawdziwe cięcie ostateczne


60. [AI · desc] [WhenUse] 자신의 [SipOfAlcoholJin]당 보호막 100 얻음 (최대 500)\n[WhenUse] 대상에게 [DrunkBlood] 가 있으면 [Laceration] 5 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163906].levelList[level=1].desc
   limit: do 170 znaków
   EN: [WhenUse] Gain 100 Shield for every [SipOfAlcoholJin] on self (max 500)\n[WhenUse] If target has [DrunkBlood], inflict 5 [Laceration]
   PL: [WhenUse] zyskuje 100 Tarczy za każde [SipOfAlcoholJin] jednostki (maks. 500)\n[WhenUse] jeżeli cel ma [DrunkBlood], nakłada 5 [Laceration]


61. [AI · name] 취고(醉靠)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163906].levelList[level=1].name
   limit: do 40 znaków
   EN: Intoxicated Leaning (醉靠)
   PL: Pijackie oparcie


62. [AI · desc] [OnSucceedAttack] 다음 턴에 [SlashResistDown] 2 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163907].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [SlashResistDown] next turn
   PL: [OnSucceedAttack] nakłada 2 [SlashResistDown] w następnej turze


63. [AI · desc] [DuelCounter]\n[WhenUse] 자신의 [SipOfAlcoholJin]당 피해량 +20% (최대 100%)\n[WhenUse] 대상에게 [DrunkBlood]가 있으면, 피해량 +50%
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163907].levelList[level=1].desc
   limit: do 190 znaków
   EN: [DuelCounter]\n[WhenUse] Deal +20% damage for every [SipOfAlcoholJin] on self (max 100%)\n[WhenUse] If target has [DrunkBlood], deal +50% damage
   PL: [DuelCounter]\n[WhenUse] zadaje +20% obrażeń za każde [SipOfAlcoholJin] jednostki (maks. 100%)\n[WhenUse] jeżeli cel ma [DrunkBlood], zadaje +50% obrażeń


64. [AI · name] 취회공(醉回攻)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163907].levelList[level=1].name
   limit: do 50 znaków
   EN: Drunken Returning Strike (醉回攻)
   PL: Pijacki kontratak z obrotu


65. [AI · desc] [UnBrokenCoinOnSucceedAttack] [Laceration] 10 부여
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163908].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Laceration]
   PL: [UnBrokenCoinOnSucceedAttack] nakłada 10 [Laceration]


66. [AI · desc] [UnBrokenCoinOnSucceedAttack] 이 코인 최종 피해량의 (대상의 [DrunkBlood] 수치 x 10)%만큼 색욕 피해
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163908].levelList[level=1].coinlist[#0].coindescs[#4].desc
   limit: do 140 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Deal (([DrunkBlood] on target x 10)% of this Coin's final damage) Lust damage
   PL: [UnBrokenCoinOnSucceedAttack] zadaje obrażenia Żądzy równe (wartość [DrunkBlood] celu x 10)% końcowych obrażeń tej Monety


67. [AI · desc] 가시춘을 타겟으로 함\n[CantChangeTarget]\n[WhenUse] 자신의 속도가 대상보다 높으면 코인 위력 +1\n[WhenUse] 자신의 [SipOfAlcoholJin] 당, 다음 턴에 [AttackUp] 1, [Agility] 1 획득 (최대 3)\n[WinDuel] 공격 가중치 7 증가
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163908].levelList[level=1].desc
   limit: do 310 znaków
   EN: Prioritizes Jia Xichun\n[CantChangeTarget]\n[WhenUse] If this unit's Speed is faster than the target's, Coin Power +1\n[WhenUse] Gain 1 [AttackUp] and 1 [Agility] next turn for every [SipOfAlcoholJin] on self (max 3)\n[WinDuel] Gain +7 Atk Weight
   PL: priorytet: Jia Xichun\n[CantChangeTarget]\n[WhenUse] jeżeli Szybkość jednostki jest wyższa niż Szybkość celu, Moc Monety +1\n[WhenUse] zyskuje 1 [AttackUp] i 1 [Agility] w następnej turze za każde [SipOfAlcoholJin] jednostki (maks. 3)\n[WinDuel] Waga Ataku +7


68. [AI · name] 진 - 진진종참(眞-眞鎭終斬)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163908].levelList[level=1].name
   limit: do 70 znaków
   EN: Ultimate True Decapitation Deathblow (眞-眞鎭終斬)
   PL: Prawda - Prawdziwe cięcie ostateczne


69. [AI · desc] 진 - 진진종참(眞-眞鎭終斬)의 피해량 + 20%
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163909].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: Ultimate True Decapitation Deathblow (眞-眞鎭終斬) deals +20% damage
   PL: Prawda - Prawdziwe cięcie ostateczne zadaje +20% obrażeń


70. [AI · desc] [CriticalOnSucceedAttack] 이 코인 재사용 (최대 5회)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163909].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [CriticalOnSucceedAttack] Reuse this Coin (5 times max)
   PL: [CriticalOnSucceedAttack] używa Monety ponownie (maks. 5 razy)


71. [AI · desc] [WhenUse] 자신의 [Breath] 5 당, 기본 위력 +1 (최대 2)\n[WhenUse] 자신의 속도가 대상보다 높으면 코인 위력 +1
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163909].levelList[level=1].desc
   limit: do 180 znaków
   EN: [WhenUse] Base Power +1 for every 5 [Breath] on self (max 2)\n[WhenUse] If this unit's Speed is faster than the target's, Coin Power +1
   PL: [WhenUse] Moc Bazowa +1 za każde 5 [Breath] jednostki (maks. 2)\n[WhenUse] jeżeli Szybkość jednostki jest wyższa niż Szybkość celu, Moc Monety +1


72. [AI · name] 낙취참(落醉斬)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163909].levelList[level=1].name
   limit: do 50 znaków
   EN: Drunken Decapitation Bladefall (落醉斬)
   PL: Pijackie cięcie z góry


73. [AI · desc] [WhenUse] 현재 생존한 아군 2명 당 기본 위력 +6 (최대 12)\n[OnSucceedEvade] [Breath] 3 얻음\n[EndBattle] [Breath] 횟수 2 얻음
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163910].levelList[level=1].desc
   limit: do 170 znaków
   EN: [WhenUse] Base Power +6 for every 2 surviving ally (max 12)\n[OnSucceedEvade] Gain 3 [Breath]\n[EndBattle] Gain +2 [Breath] Count
   PL: [WhenUse] Moc Bazowa +6 za każde 2 żyjące sojuszniki (maks. 12)\n[OnSucceedEvade] zyskuje 3 [Breath]\n[EndBattle] zyskuje +2 Licznika [Breath]


74. [AI · name] 취영보(醉影步)
   źródło: Skills_Abnormality-cultivation-re.json :: dataList[id=163910].levelList[level=1].name
   limit: do 40 znaków
   EN: Drunken Shadowwalking (醉影步)
   PL: Pijacki krok cienia


75. [AI · desc] [Vibration] 위력이 가장 적은 적을 타겟팅 함\n[WhenUse] 대상에게 [Vibration]이 없으면, 기본 위력 -5\n[WhenUse] 대상의 [Vibration] 2당 기본 위력 +1 (최대 5)\n[BeforeAttack] 대상에게 [Vibration]이 없으면, 피해량 90% 감소\n[DefeatDuel] 기본 위력 4 감소\n[DefeatDuel] 이 스킬의 피해로 대상이 흐트러지지 않음
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=124707].levelList[level=1].desc
   limit: do 440 znaków
   EN: Prioritizes the target with the least [Vibration] Potency\n[WhenUse] If target does not have [Vibration], Base Power -5\n[WhenUse] Base Power +1 for every 2 [Vibration] on target (max 5)\n[BeforeAttack] If target does not have [Vibration], deal -90% damage\n[DefeatDuel] Base Power -4\n[DefeatDuel] Damage dealt by this Skill cannot Stagger the target
   PL: Celuje we wroga z najmniejszą Siłą [Vibration]\n[WhenUse] jeżeli cel nie ma [Vibration], Moc Bazowa -5\n[WhenUse] Moc Bazowa +1 za każde 2 [Vibration] celu (maks. 5)\n[BeforeAttack] jeżeli cel nie ma [Vibration], zadaje o 90% mniej obrażeń\n[DefeatDuel] Moc Bazowa -4\n[DefeatDuel] obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu


76. [AI · desc] [UnBrokenCoinOnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +2 [Burst] Count
   PL: [UnBrokenCoinOnSucceedAttack] nakłada 2 Licznika [Burst]


77. [AI · desc] [UnBrokenCoinOnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Abnormality-cultivation.json :: dataList[id=9102605].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict +3 [Burst] Count
   PL: [UnBrokenCoinOnSucceedAttack] nakłada 3 Licznika [Burst]


78. [AI · desc] [SuperCoin]
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163501].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163501].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=163504].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163504].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=163504].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=163505].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163506].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163508].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163603].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [SuperCoin]
   PL: [SuperCoin]


79. [AI · desc] [OnSucceedAttack] [Sinking] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163501].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +3 [Sinking] Count
   PL: [OnSucceedAttack] nakłada 3 Licznika [Sinking]


80. [AI · desc] [OnSucceedAttack] [Vibration] 횟수 3 증가
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163501].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +3 [Vibration] Count
   PL: [OnSucceedAttack] nakłada +3 Licznika [Vibration]


81. [AI · desc] [EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상의 정신력 -5</color></mark></b></u>\n- [FlowerLaurelWreathMirror]을 보유한 대상은 제외
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163501].levelList[level=1].desc ; dataList[id=163502].levelList[level=1].desc
   limit: do 120 znaków
   EN: [EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Target loses 5 SP</color></mark></b></u>\n- Except targets that have [FlowerLaurelWreathMirror]
   PL: [EndSkill] <color=#ff6000><mark color=#ff000040><b><u>cel traci 5 SP</color></mark></b></u>\n- z wyjątkiem celów mających [FlowerLaurelWreathMirror]


82. [AI · name] 봄의 탄생
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163501].levelList[level=1].name
   limit: do 40 znaków
   EN: Spring's Genesis
   PL: Narodziny wiosny


83. [AI · desc] [OnSucceedAttack] [Sinking] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163502].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [Sinking]
   PL: [OnSucceedAttack] nakłada 2 [Sinking]


84. [AI · desc] [OnSucceedAttack] [Vibration] 2 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [Vibration]
   PL: [OnSucceedAttack] nakłada 2 [Vibration]


85. [AI · name] 가을의 저뭄
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163502].levelList[level=1].name
   limit: do 40 znaków
   EN: Autumn's Passing
   PL: Zmierzch jesieni


86. [AI · desc] [OnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163503].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163504].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [OnSucceedAttack] uruchamia [VibrationExplosion], po czym zmniejsza Licznik [Vibration] celu o 1


87. [AI · desc] [OnSucceedAttack] 대상의 [Sinking] 위력만큼 정신력 피해
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163503].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Deal SP damage equal to [Sinking] Potency on target
   PL: [OnSucceedAttack] zadaje obrażenia SP równe Siły [Sinking] celu


88. [AI · desc] [WhenUse] 대상의 [Vibration] 위력과 [Sinking] 위력의 합 3당 최종 위력 +1 (최대 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상의 정신력 -10</color></mark></b></u>\n- [FlowerLaurelWreathMirror]을 보유한 대상은 제외
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163503].levelList[level=1].desc
   limit: do 250 znaków
   EN: [WhenUse] Final Power +1 for every 3 ([Vibration] Potency + [Sinking] Potency) on target (max 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Target loses 10 SP</color></mark></b></u>\n- Does not activate for targets that have [FlowerLaurelWreathMirror]
   PL: [WhenUse] Moc Końcowa +1 za każde 3 (Siła [Vibration] + Siła [Sinking]) celu (maks. 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>cel traci 10 SP</color></mark></b></u>\n- z wyjątkiem celów mających [FlowerLaurelWreathMirror]


89. [AI · name] 사람이 되고 싶었던 인형
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163503].levelList[level=1].name
   limit: do 50 znaków
   EN: A Doll Who Yearned to be Human
   PL: Lalka, która chciała być człowiekiem


90. [AI · desc] [OnSucceedAttack] [AlriuneSillageMirror] 5 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=163504].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 5 [AlriuneSillageMirror]
   PL: [OnSucceedAttack] nakłada 5 [AlriuneSillageMirror]


91. [AI · desc] 이 코인은 모든 공격 대상에게 적중함
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin hits all targets of the attack
   PL: ta Moneta trafia wszystkie cele ataku


92. [AI · desc] [OnSucceedAttack] [Vibration] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [Vibration]
   PL: [OnSucceedAttack] nakłada 1 [Vibration]


93. [AI · desc] [WideAreaRampage]\n[WhenUse] 메인 타겟의 [Vibration] 위력과 [Sinking] 위력의 합 3당 최종 위력 +1 (최대 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>모든 대상의 정신력 -10</color></mark></b></u>\n- [FlowerLaurelWreathMirror]을 보유한 대상은 제외
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].desc
   limit: do 290 znaków
   EN: [WideAreaRampage]\n[WhenUse] Final Power +1 for every 3 ([Vibration] Potency + [Sinking] Potency) on the main target (max 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>All targets lose 10 SP</color></mark></b></u>\n- Does not activate for targets that have [FlowerLaurelWreathMirror]
   PL: [WideAreaRampage]\n[WhenUse] Moc Końcowa +1 za każde 3 (Siła [Vibration] + Siła [Sinking]) głównego celu (maks. 2)\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>wszystkie cele tracą 10 SP</color></mark></b></u>\n- z wyjątkiem celów mających [FlowerLaurelWreathMirror]


94. [AI · name] 인형이 되고 싶었던 사람
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163504].levelList[level=1].name
   limit: do 50 znaków
   EN: A Human Who Yearned to be a Doll
   PL: Człowiek, który chciał być lalką


95. [AI · desc] [OnSucceedAttack] 대상의 정신력 20 회복
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163505].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Target heals 20 SP
   PL: [OnSucceedAttack] cel przywraca 20 SP


96. [AI · desc] <color=#ff6000><mark color=#ff000040><b><u>속도에 상관없이 이 스킬과 합을 할 수 있음</color></mark></b></u>\n이 스킬은 피해를 주지 않고, 대상의 [Sinking]을 발동 시키지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상에게 [FlowerLaurelWreathMirror]을 부여함 (턴당 1회)</color></mark></b></u>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163505].levelList[level=1].desc
   limit: do 250 znaków
   EN: <color=#ff6000><mark color=#ff000040><b><u>Can Clash with this Skill regardless of Speed</color></mark></b></u>\nThis Skill does not deal damage and does not activate [Sinking] on target\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Apply [FlowerLaurelWreathMirror] on target (once per turn)</color></mark></b></u>
   PL: <color=#ff6000><mark color=#ff000040><b><u>Z tą Umiejętnością można stoczyć Starcie niezależnie od Szybkości</color></mark></b></u>\nTa Umiejętność nie zadaje obrażeń i nie uruchamia [Sinking] celu\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>nakłada [FlowerLaurelWreathMirror] na cel (raz na turę)</color></mark></b></u>


97. [AI · name] 좋은 향기가 나는 월계관
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163505].levelList[level=1].name
   limit: do 40 znaków
   EN: Fragrant Laurel Wreath
   PL: Wonny wieniec laurowy


98. [AI · desc] [UnBrokenCoinOnSucceedAttack] 대상의 [AlriuneSillageMirror]만큼 [Vibration] 위력 부여 (각자 적용)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163506].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 160 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict [Vibration] Potency equal to [AlriuneSillageMirror] on target (calculated per-target)
   PL: [UnBrokenCoinOnSucceedAttack] nakłada Siłę [Vibration] równą wartości [AlriuneSillageMirror] celu (osobno dla każdego celu)


99. [AI · desc] [UnBrokenCoinOnSucceedAttack] 대상의 [AlriuneSillageMirror]만큼 [Sinking] 위력 부여 (각자 적용)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163506].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 160 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict [Sinking] Potency equal to [AlriuneSillageMirror] on target (calculated per-target)
   PL: [UnBrokenCoinOnSucceedAttack] nakłada Siłę [Sinking] równą wartości [AlriuneSillageMirror] celu (osobno dla każdego celu)


100. [AI · desc] [UnBrokenCoinOnSucceedAttack] [VibrationExplosion]. 대상의 [Vibration] 횟수 1 감소
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163506].levelList[level=1].coinlist[#0].coindescs[#3].desc ; dataList[id=163603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 140 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Trigger [VibrationExplosion]; then, reduce target's [Vibration] Count by 1
   PL: [UnBrokenCoinOnSucceedAttack] wywołuje [VibrationExplosion], po czym zmniejsza Licznik [Vibration] celu o 1


101. [AI · desc] [WhenUse] 메인 타겟의 [Vibration] 위력과 [Sinking] 위력의 합 3당 최종 위력 +1 (최대 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>메인 타겟에게 [FlowerLaurelWreathMirror]이 없으면, 최종 위력 +5</color></mark></b></u>\n[DefeatDuel]\n- 피해량 80%만큼 감소\n- 이 스킬의 피해로 대상이 흐트러지지 않음\n- 대상의 [Sinking]을 발동 시키지 않음\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>모든 대상의 정신력 -10</color></mark></b></u>\n- [FlowerLaurelWreathMirror]을 보유한 대상은 제외\n[EndSkillAll] 자신의 [AlriunePetal]을 0으로 초기화
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163506].levelList[level=1].desc
   limit: do 600 znaków
   EN: [WhenUse] Final Power +1 for every 3 ([Vibration] Potency + [Sinking] Potency) on the main target (max 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>If the main target does not have [FlowerLaurelWreathMirror], Final Power +5</color></mark></b></u>\n[DefeatDuel]\n- Deal -80% damage\n- Damage dealt by this Skill cannot Stagger the target\n- Does not activate [Sinking] on target\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>All targets lose 10 SP</color></mark></b></u>\n- Does not activate for targets that have [FlowerLaurelWreathMirror]\n[EndSkillAll] Reset [AlriunePetal] on self to 0 Stack
   PL: [WhenUse] Moc Końcowa +1 za każde 3 (Siła [Vibration] + Siła [Sinking]) głównego celu (maks. 8)\n[WhenUse] <color=#ff6000><mark color=#ff000040><b><u>jeżeli główny cel nie ma [FlowerLaurelWreathMirror], Moc Końcowa +5</color></mark></b></u>\n[DefeatDuel]\n- zadaje o 80% mniej obrażeń\n- obrażenia zadawane tą Umiejętnością nie mogą Przełamać celu\n- nie uruchamia [Sinking] celu\n\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>wszystkie cele tracą 10 SP</color></mark></b></u>\n- z wyjątkiem celów mających [FlowerLaurelWreathMirror]\n[EndSkillAll] zeruje [AlriunePetal] tej jednostki


102. [AI · name] 흙으로 돌아가고자 하는 소망을 품고
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163506].levelList[level=1].name
   limit: do 60 znaków
   EN: Bearing the hope to return to dust...
   PL: W nadziei powrotu do prochu…


103. [AI · desc] [OnSucceedAttack] 대상 최대 체력의 120%만큼 고정 피해
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163507].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Deal fixed damage equal to 120% of target's max HP
   PL: [OnSucceedAttack] zadaje obrażenia stałe równe 120% Maks. HP celu


104. [AI · desc] [CantDuel] [CantChangeTarget]\n이 스킬은 대상의 수비 스킬을 발동 시키지 않음\n대상이 패닉 또는 침식 상태가 아니면 공격이 취소됨
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163507].levelList[level=1].desc
   limit: do 190 znaków
   EN: [CantDuel] [CantChangeTarget]\nThis Skill does not trigger the target's Defense Skill\nIf target is not Panicked or Corroded, cancel this attack
   PL: [CantDuel] [CantChangeTarget]\nta Umiejętność nie uruchamia Umiejętności obrony celu\njeżeli cel nie jest w Panice ani w Korozji, atak zostaje anulowany


105. [AI · name] 살고자 하는 모든 것들과 무덤으로 돌아가리
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163507].levelList[level=1].name
   limit: do 90 znaków
   EN: ... It shall go back to the grave with all that desires to live
   PL: …wróci do grobu ze wszystkim, co pragnie żyć


106. [AI · desc] [UnBrokenCoinOnSucceedAttack] 침잠 10 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163508].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] Inflict 10 [Sinking]
   PL: [UnBrokenCoinOnSucceedAttack] nakłada 10 [Sinking]


107. [AI · desc] 속도에 상관없이 이 스킬과 합을 할 수 있음\n이 스킬은 피해를 주지 않음\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>대상의 정신력 -25</color></mark></b></u>\n- [FlowerLaurelWreathMirror]을 보유한 대상은 제외
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163508].levelList[level=1].desc
   limit: do 210 znaków
   EN: Can Clash with this Skill regardless of Speed\nThis Skill does not deal damage\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>Target loses 25 SP</color></mark></b></u>\n- Except targets that have [FlowerLaurelWreathMirror]
   PL: Z tą Umiejętnością można stoczyć Starcie niezależnie od Szybkości\nTa Umiejętność nie zadaje obrażeń\n[EndSkill] <color=#ff6000><mark color=#ff000040><b><u>cel traci 25 SP</color></mark></b></u>\n- z wyjątkiem celów mających [FlowerLaurelWreathMirror]


108. [AI · name] 모두의 마음 속 욕망이 꽃으로 대체될 때가 온다면...
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163508].levelList[level=1].name
   limit: do 90 znaków
   EN: When flowers substitute all the desire in everyone's hearts...
   PL: Gdy kwiaty zastąpią żądze we wszystkich sercach…


109. [AI · desc] [OnSucceedAttack] [AlriuneSillageMirror] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=163601].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [AlriuneSillageMirror]
   PL: [OnSucceedAttack] nakłada 1 [AlriuneSillageMirror]


110. [AI · desc] 이 스킬의 피해는 0으로 고정됨
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163601].levelList[level=1].desc
   limit: do 120 znaków
   EN: This Skill's damage is fixed to 0
   PL: obrażenia tej Umiejętności są ustalone na 0


111. [AI · name] 꽃무더기
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163601].levelList[level=1].name
   limit: do 40 znaków
   EN: Flower Mound
   PL: Kopiec kwiatów


112. [AI · desc] [OnSucceedAttack] [Sinking] 4 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 4 [Sinking]
   PL: [OnSucceedAttack] nakłada 4 [Sinking]


113. [AI · desc] [OnSucceedAttack] [Vibration] 4 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 4 [Vibration]
   PL: [OnSucceedAttack] nakłada 4 [Vibration]


114. [AI · desc] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] nakłada 1 [Vulnerable] w następnej turze


115. [AI · desc] 이 스킬의 피해는 0으로 고정됨\n[WhenUse] 대상의 부정적인 효과의 위력 합 3개당 최종 위력 +1 (최대 2)
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163602].levelList[level=1].desc
   limit: do 170 znaków
   EN: This Skill's damage is fixed to 0\n[WhenUse] Final Power +1 for every 3 (sum of Potency of negative effects on target) (max 2)
   PL: obrażenia tej Umiejętności są ustalone na 0\n[WhenUse] Moc Końcowa +1 za każde 3 (suma Siły negatywnych efektów celu) (maks. 2)


116. [AI · name] 마음의 균열
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163602].levelList[level=1].name
   limit: do 40 znaków
   EN: A Crack in the Heart
   PL: Pęknięcie w sercu


117. [AI · desc] [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>대상의 [Sinking] 위력만큼 정신력 피해</color></mark></b></u>
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163603].levelList[level=1].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   EN: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>Deal SP damage equal to [Sinking] Potency on target</color></mark></b></u>
   PL: [UnBrokenCoinOnSucceedAttack] <color=#ff6000><mark color=#ff000040><b><u>zadaje obrażenia SP równe Siły [Sinking] celu</u></b></mark></color>


118. [AI · desc] 이 스킬의 피해는 0으로 고정됨\n[WhenUse] 대상의 부정적인 효과의 합 3개당 최종 위력 +1 (최대 3)\n[DefeatDuel]\n- 대상의 [Sinking]을 발동 시키지 않음
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163603].levelList[level=1].desc
   limit: do 220 znaków
   EN: This Skill's damage is fixed to 0\n[WhenUse] Final Power +1 for every 3 types of negative effects on target (max 3)\n[DefeatDuel]\n- Does not activate [Sinking] on target
   PL: obrażenia tej Umiejętności są ustalone na 0\n[WhenUse] Moc Końcowa +1 za każde 3 rodzaje negatywnych efektów celu (maks. 3)\n[DefeatDuel]\n- nie uruchamia [Sinking] celu


119. [AI · name] 휘감아드는 절망
   źródło: Skills_Abnormality_Mirror8-extreme.json :: dataList[id=163603].levelList[level=1].name
   limit: do 40 znaków
   EN: Entangling Despair
   PL: Oplatająca rozpacz


120. [AI · desc] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_Abnormality_Refraction6.json :: dataList[id=957001].levelList[level=1].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] nakłada 2 Licznika [Burst]


121. [AI · desc] 속도에 상관없이 공격 대상을 자신으로 변경할 수 있음\n[WhenUse] [Breath] 3당, 코인 위력 +1 (최대 3)\n[WhenUse] 대상의 부정적인 효과 1개당, 기본 위력 +3 (최대 9)\n[WhenUse] 다음 턴에 [Agility] 5 얻음 (턴 당 1회)\n[WhenUse] [Breath] 10 얻음,[Breath] 횟수 2 증가
   źródło: Skills_Assist-Cultivation.json :: dataList[id=40000502].levelList[level=1].desc
   limit: do 360 znaków
   EN: Can draw any attack to this unit regardless of Speed\n[WhenUse] Coin Power +1 for every 3 [Breath] (max 3)\n[WhenUse] Base Power +3 for every type of negative effect on target (max 9)\n[WhenUse] Gain 5 [Agility] next turn (once per turn)\n[WhenUse] Gain 10 [Breath] and +2 [Breath] Count
   PL: Może przekierować atak na siebie niezależnie od Szybkości\n[WhenUse] Moc Monet +1 za każde 3 [Breath] (maks. 3)\n[WhenUse] Moc Bazowa +3 za każdy negatywny efekt celu (maks. 9)\n[WhenUse] zyskuje 5 [Agility] w następnej turze (raz na turę)\n[WhenUse] zyskuje 10 [Breath], a Licznik [Breath] rośnie o 2


122. [AI · desc] [OnSucceedAttack] 다음 턴에 [Binding] 3 부여
   źródło: Skills_Assist.json :: dataList[id=40000101].levelList[level=5].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 3 [Binding] next turn
   PL: [OnSucceedAttack] nakłada 3 [Binding] w następnej turze


123. [AI · name] 오혈읍루 - 시[汚血泣淚 - 始]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060811].levelList[level=1].name ; dataList[id=2060811].levelList[level=3].name ; dataList[id=2060811].levelList[level=4].name ; dataList[id=2060821].levelList[level=1].name ; dataList[id=2060821].levelList[level=3].name ; dataList[id=2060821].levelList[level=4].name
   limit: do 70 znaków
   EN: Tears of the Tarnished Blood - Inception [汚血泣淚 - 始]
   PL: Łzy Skażonej Krwi - Początek [汚血泣淚 - 始]


124. [AI · name] 오혈읍루 - 종[汚血泣淚 - 終]
   źródło: Skills_Ego_Personality-06.json :: dataList[id=2060812].levelList[level=1].name ; dataList[id=2060812].levelList[level=3].name ; dataList[id=2060812].levelList[level=4].name
   limit: do 70 znaków
   EN: Tears of the Tarnished Blood - The End [汚血泣淚 - 終]
   PL: Łzy Skażonej Krwi - Koniec [汚血泣淚 - 終]


125. [AI · abName] 응룡
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].abName ; dataList[id=2081111].levelList[level=3].abName ; dataList[id=2081111].levelList[level=4].abName ; dataList[id=2081121].levelList[level=1].abName ; dataList[id=2081121].levelList[level=3].abName ; dataList[id=2081121].levelList[level=4].abName
   limit: do 40 znaków
   EN: Yinglong
   PL: Yinglong


126. [AI · desc] [SuperCoin]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2081111].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2081121].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=2081121].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=2081121].levelList[level=1].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: [SuperCoin]
   PL: [SuperCoin]


127. [AI · desc] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2081121].levelList[level=1].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] nakłada 3 Licznika [Burst]


128. [AI · desc] [OnStartCoin] 자신에게 [YesdragonHarpoon]이 있으면, 이 코인 최종 위력 +3
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnStartCoin] If this unit has [YesdragonHarpoon], this Coin gains Final Power +3
   PL: [OnStartCoin] jeżeli ta jednostka ma [YesdragonHarpoon], ta Moneta zyskuje Moc Końcową +3


129. [AI · desc] [OnStartCoin] 자신의 최대 체력의 10%를 소모하여 피해량 +30% (보호막 피해 포함. 이 효과로 인해 흐트러지거나 사망하지 않음)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].coinlist[#1].coindescs[#2].desc
   limit: do 160 znaków
   EN: [OnStartCoin] Consume 10% HP (including Shield HP) and deal +30% damage (cannot be Staggered or defeated due to this effect)
   PL: [OnStartCoin] zużywa 10% Maks. HP tej jednostki, by zadawać +30% obrażeń (wliczając obrażenia Tarczy; ten efekt nie może Przełamać ani zabić)


130. [AI · desc] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].coinlist[#1].coindescs[#3].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] nakłada 2 [Burst]


131. [AI · desc] 전투에서 처음 사용 시 정신력 소모량이 10 감소하고, 필요한 E.G.O 자원이 탐식 2, 우울 2, 질투 2 감소\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 최종 위력 +2\n[EndSkill] [YesdragonHarpoon] 1 얻음\n[EndSkill] 3턴 동안 턴 종료시 정신력 10 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].desc
   limit: do 450 znaków
   EN: When used for the first time in an Encounter, consume 10 less SP, 2 fewer Gluttony, 2 fewer Gloom, and 2 fewer Envy E.G.O Resources\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], Final Power +2\n[EndSkill] Gain 1 [YesdragonHarpoon]\n[EndSkill] Lose 10 SP at Turn End for 3 turns
   PL: Przy pierwszym użyciu w walce koszt Poczytalności maleje o 10, a wymagane zasoby E.G.O maleją o 2 Obżarstwa, 2 Przygnębienia i 2 Zazdrości\n[BeforeAttack] zyskuje 5 [Breath]\n[BeforeAttack] Licznik [Breath] rośnie o 3\n[BeforeAttack] jeżeli ta jednostka ma [YesdragonHarpoon], Moc Końcowa +2\n[EndSkill] zyskuje 1 [YesdragonHarpoon]\n[EndSkill] przez 3 tury na koniec tury traci 10 Poczytalności


132. [AI · name] 오혈읍루[汚血泣淚]
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=1].name ; dataList[id=2081111].levelList[level=3].name ; dataList[id=2081111].levelList[level=4].name ; dataList[id=2081121].levelList[level=1].name ; dataList[id=2081121].levelList[level=3].name ; dataList[id=2081121].levelList[level=4].name
   limit: do 50 znaków
   EN: Tears of the Tarnished Blood [汚血泣淚]
   PL: Łzy Skażonej Krwi [汚血泣淚]


133. [AI · desc] [SuperCoin]<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2081111].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2081111].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=2081121].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=2081121].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=2081121].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=2081121].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>


134. [AI · desc] [OnSucceedAttack] [Burst] 횟수 3 증가<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=2081111].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] nakłada +3 Licznika [Burst]<style="highlight"></style>


135. [AI · desc] <style="highlight">[OnSucceedAttack] 다음 턴에 [ShamrockTakeDamageUp] 1, [AttackDmgDown] 1 부여</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2081121].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [ShamrockTakeDamageUp] and 1 [AttackDmgDown] next turn</style>
   PL: <style="highlight">[OnSucceedAttack] w następnej turze nakłada 1 [ShamrockTakeDamageUp] i 1 [AttackDmgDown]</style>


136. [AI · desc] [OnStartCoin] 자신에게 [YesdragonHarpoon]이 있으면, 이 코인 최종 위력 +3<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnStartCoin] If this unit has [YesdragonHarpoon], this Coin gains Final Power +3<style="highlight"></style>
   PL: [OnStartCoin] jeżeli ta jednostka ma [YesdragonHarpoon], ta Moneta zyskuje Moc Końcową +3<style="highlight"></style>


137. [AI · desc] [OnStartCoin] 자신의 최대 체력의 10%를 소모하여 피해량 +30% (보호막 피해 포함. 이 효과로 인해 흐트러지거나 사망하지 않음)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#1].coindescs[#2].desc
   limit: do 160 znaków
   EN: [OnStartCoin] Consume 10% HP (including Shield HP) and deal +30% damage (cannot be Staggered or defeated due to this effect)<style="highlight"></style>
   PL: [OnStartCoin] zużywa 10% Maks. HP tej jednostki, by zadawać +30% obrażeń (wliczając obrażenia Tarczy; ten efekt nie może Przełamać ani zabić)<style="highlight"></style>


138. [AI · desc] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#1].coindescs[#3].desc ; dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#4].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada 2 [Burst]<style="highlight"></style>


139. [AI · desc] <style="highlight">[OnSucceedAttack] [YesdragonBlood] 5 부여</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].coinlist[#1].coindescs[#4].desc ; dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#5].desc
   limit: do 120 znaków
   EN: <style="highlight">[OnSucceedAttack] Inflict 5 [YesdragonBlood]</style>
   PL: <style="highlight">[OnSucceedAttack] nakłada 5 [YesdragonBlood]</style>


140. [AI · desc] 전투에서 처음 사용 시 정신력 소모량이 10 감소하고, 필요한 E.G.O 자원이 탐식 2, 우울 2, 질투 2 감소\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 최종 위력 +2\n<style="highlight">[BeforeAttack] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +10% (집중 전투면, 부위로 판정)</style>\n[EndSkill] [YesdragonHarpoon] 1 얻음\n[EndSkill] 3턴 동안 턴 종료시 정신력 10 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=3].desc
   limit: do 600 znaków
   EN: When used for the first time in an Encounter, consume 10 less SP, 2 fewer Gluttony, 2 fewer Gloom, and 2 fewer Envy E.G.O Resources\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], Final Power +2\n<style="highlight">[BeforeAttack] Deal +10% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)</style>\n[EndSkill] Gain 1 [YesdragonHarpoon]\n[EndSkill] Lose 10 SP at Turn End for 3 turns
   PL: Przy pierwszym użyciu w walce koszt Poczytalności maleje o 10, a wymagane zasoby E.G.O maleją o 2 Obżarstwa, 2 Przygnębienia i 2 Zazdrości\n[BeforeAttack] zyskuje 5 [Breath]\n[BeforeAttack] Licznik [Breath] rośnie o 3\n[BeforeAttack] jeżeli ta jednostka ma [YesdragonHarpoon], Moc Końcowa +2\n<style="highlight">[BeforeAttack] zadawane obrażenia +10% za każdy cel ataku mniej niż Waga Ataku tej Umiejętności (w walce skupionej: części)</style>\n[EndSkill] zyskuje 1 [YesdragonHarpoon]\n[EndSkill] przez 3 tury na koniec tury traci 10 Poczytalności


141. [AI · desc] [OnSucceedAttack] 다음 턴에 [ShamrockTakeDamageUp] 1, [AttackDmgDown] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].coinlist[#0].coindescs[#2].desc ; dataList[id=2081121].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [ShamrockTakeDamageUp] and 1 [AttackDmgDown] next turn<style="highlight"></style>
   PL: [OnSucceedAttack] w następnej turze nakłada 1 [ShamrockTakeDamageUp] i 1 [AttackDmgDown]<style="highlight"></style>


142. [AI · desc] <style="highlight">크리티컬 피해량 +50%</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: <style="highlight">Deal +50% Damage on Critical Hit</style>
   PL: <style="highlight">Zadaje +50% obrażeń przy trafieniu krytycznym</style>


143. [AI · desc] [OnStartCoin] 자신의 최대 체력의 10%를 소모하여 피해량 +<style="highlight">50</style>% (보호막 피해 포함. 이 효과로 인해 흐트러지거나 사망하지 않음)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#3].desc
   limit: do 160 znaków
   EN: [OnStartCoin] Consume 10% HP (including Shield HP) and deal +<style="highlight">50</style>% damage (cannot be Staggered or defeated due to this effect)
   PL: [OnStartCoin] zużywa 10% Maks. HP tej jednostki, by zadawać +<style="highlight">50</style>% obrażeń (wliczając obrażenia Tarczy; ten efekt nie może Przełamać ani zabić)


144. [AI · desc] [OnSucceedAttack] [YesdragonBlood] 5 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].coinlist[#1].coindescs[#5].desc ; dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#6].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 5 [YesdragonBlood]<style="highlight"></style>
   PL: [OnSucceedAttack] nakłada 5 [YesdragonBlood]<style="highlight"></style>


145. [AI · desc] 전투에서 처음 사용 시 정신력 소모량이 10 감소하고, 필요한 E.G.O 자원이 탐식 2, 우울 2, 질투 2 감소\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 최종 위력 +2\n[BeforeAttack] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +<style="highlight">15</style>% (집중 전투면, 부위로 판정)\n[EndSkill] [YesdragonHarpoon] 1 얻음\n[EndSkill] 3턴 동안 턴 종료시 정신력 10 감소
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081111].levelList[level=4].desc
   limit: do 600 znaków
   EN: When used for the first time in an Encounter, consume 10 less SP, 2 fewer Gluttony, 2 fewer Gloom, and 2 fewer Envy E.G.O Resources\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], Final Power +2\n[BeforeAttack] Deal +<style="highlight">15%</style> damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)\n[EndSkill] Gain 1 [YesdragonHarpoon]\n[EndSkill] Lose 10 SP at Turn End for 3 turns
   PL: Przy pierwszym użyciu w walce koszt Poczytalności maleje o 10, a wymagane zasoby E.G.O maleją o 2 Obżarstwa, 2 Przygnębienia i 2 Zazdrości\n[BeforeAttack] zyskuje 5 [Breath]\n[BeforeAttack] Licznik [Breath] rośnie o 3\n[BeforeAttack] jeżeli ta jednostka ma [YesdragonHarpoon], Moc Końcowa +2\n[BeforeAttack] zadawane obrażenia +<style="highlight">15</style>% za każdy cel ataku mniej niż Waga Ataku tej Umiejętności (w walce skupionej: części)\n[EndSkill] zyskuje 1 [YesdragonHarpoon]\n[EndSkill] przez 3 tury na koniec tury traci 10 Poczytalności


146. [AI · desc] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].coinlist[#0].coindescs[#1].desc ; dataList[id=2081121].levelList[level=1].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] nakłada 1 [Burst]


147. [AI · desc] 이 코인 최종 위력 +5
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin gains Final Power +5
   PL: Ta Moneta zyskuje Moc Końcową +5


148. [AI · desc] [OnStartCoin] 자신의 현재 체력의 51%를 소모 (보호막 피해 포함. 이 효과로 인해 흐트러지거나 사망하지 않음)\n- [OnSucceedAttack] 이 코인 최종 피해량의 (소모한 체력 / 10)%만큼 탐식 피해 (최대 20%)
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 300 znaków
   EN: [OnStartCoin] Consume 51% of this unit's current HP (including Shield HP; cannot be Staggered or defeated due to this effect)\n- [OnSucceedAttack] Deal Gluttony damage equal to (HP consumed / 10)% of this Coin's final damage (max 20%)
   PL: [OnStartCoin] zużywa 51% obecnego HP tej jednostki (wliczając obrażenia Tarczy; ten efekt nie może Przełamać ani zabić)\n- [OnSucceedAttack] zadaje obrażenia Obżarstwa równe (zużyte HP/10)% końcowych obrażeń tej Monety (maks. 20%)


149. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[WinDuel] 모든 대상의 [Burst] 횟수 1 증가\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 이 스킬 공격 가중치 +3, 최종 위력 +2\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 -9)\n[EndSkill] [YesdragonHarpoon] 1 얻음
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=1].desc
   limit: do 430 znaków
   EN: [CantIdentify]\nTargets randomly\n[WinDuel] Inflict +1 [Burst] Count on all targets\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], gain +3 Atk Weight and Final Power +2\n[BeforeAttack] Base Power -3 for every Cracked Coin (max -9)\n[EndSkill] Gain 1 [YesdragonHarpoon]
   PL: [CantIdentify]\nAtakuje losowe cele\n[WinDuel] Licznik [Burst] wszystkich celów rośnie o 1\n[BeforeAttack] zyskuje 5 [Breath]\n[BeforeAttack] Licznik [Breath] rośnie o 3\n[BeforeAttack] jeżeli ta jednostka ma [YesdragonHarpoon], Waga Ataku tej Umiejętności +3, Moc Końcowa +2\n[BeforeAttack] Moc Bazowa -3 za każdą zniszczoną Monetę (maks. -9)\n[EndSkill] zyskuje 1 [YesdragonHarpoon]


150. [AI · desc] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=2081121].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=2081121].levelList[level=4].coinlist[#0].coindescs[#2].desc ; dataList[id=2081121].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada 1 [Burst]<style="highlight"></style>


151. [AI · desc] 이 코인 최종 위력 +5<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: This Coin gains Final Power +5<style="highlight"></style>
   PL: Ta Moneta zyskuje Moc Końcową +5<style="highlight"></style>


152. [AI · desc] [OnStartCoin] 자신의 현재 체력의 51%를 소모 (보호막 피해 포함. 이 효과로 인해 흐트러지거나 사망하지 않음)\n- [OnSucceedAttack] 이 코인 최종 피해량의 (소모한 체력 / 10)%만큼 탐식 피해 (최대 20%)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 300 znaków
   EN: [OnStartCoin] Consume 51% of this unit's current HP (including Shield HP; cannot be Staggered or defeated due to this effect)\n- [OnSucceedAttack] Deal Gluttony damage equal to (HP consumed / 10)% of this Coin's final damage (max 20%)<style="highlight"></style>
   PL: [OnStartCoin] zużywa 51% obecnego HP tej jednostki (wliczając obrażenia Tarczy; ten efekt nie może Przełamać ani zabić)\n- [OnSucceedAttack] zadaje obrażenia Obżarstwa równe (zużyte HP/10)% końcowych obrażeń tej Monety (maks. 20%)<style="highlight"></style>


153. [AI · desc] <style="highlight">[OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음 (턴당 1회)</style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   EN: <style="highlight">[OnSucceedAttack] Gain 1 [AttackUp] next turn (once per turn)</style>
   PL: <style="highlight">[OnSucceedAttack] zyskuje 1 [AttackUp] w następnej turze (raz na turę)</style>


154. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[WinDuel] 모든 대상의 [Burst] 횟수 1 증가\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 이 스킬 공격 가중치 +3, 최종 위력 +2\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 -9)\n<style="highlight">[BeforeAttack] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +10% (집중 전투면, 부위로 판정)</style>\n[EndSkill] [YesdragonHarpoon] 1 얻음
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=3].desc
   limit: do 580 znaków
   EN: [CantIdentify]\nTargets randomly\n[WinDuel] Inflict +1 [Burst] Count on all targets\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], gain +3 Atk Weight and Final Power +2\n[BeforeAttack] Base Power -3 for every Cracked Coin (max -9)\n<style="highlight">[BeforeAttack] Deal +10% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)</style>\n[EndSkill] Gain 1 [YesdragonHarpoon]
   PL: [CantIdentify]\nAtakuje losowe cele\n[WinDuel] Licznik [Burst] wszystkich celów rośnie o 1\n[BeforeAttack] zyskuje 5 [Breath]\n[BeforeAttack] Licznik [Breath] rośnie o 3\n[BeforeAttack] jeżeli ta jednostka ma [YesdragonHarpoon], Waga Ataku tej Umiejętności +3, Moc Końcowa +2\n[BeforeAttack] Moc Bazowa -3 za każdą zniszczoną Monetę (maks. -9)\n<style="highlight">[BeforeAttack] zadawane obrażenia +10% za każdy cel ataku mniej niż Waga Ataku tej Umiejętności (w walce skupionej: części)</style>\n[EndSkill] zyskuje 1 [YesdragonHarpoon]


155. [AI · desc] [OnSucceedAttack] 다음 턴에 [AttackUp] 1 얻음 (턴당 1회)<style="highlight"></style>
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=4].coinlist[#2].coindescs[#5].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Gain 1 [AttackUp] next turn (once per turn)<style="highlight"></style>
   PL: [OnSucceedAttack] zyskuje 1 [AttackUp] w następnej turze (raz na turę)<style="highlight"></style>


156. [AI · desc] [CantIdentify]\n무작위 대상 공격\n[WinDuel] 모든 대상의 [Burst] 횟수 1 증가\n[BeforeAttack] [Breath] 5 얻음\n[BeforeAttack] 자신의 [Breath] 횟수 3 증가\n[BeforeAttack] 자신에게 [YesdragonHarpoon]이 있으면, 이 스킬 공격 가중치 +3, 최종 위력 +2\n[BeforeAttack] 파괴된 코인 수당 기본 위력 -3 (최대 -9)\n[BeforeAttack] 이 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +<style="highlight">15</style>% (집중 전투면, 부위로 판정)\n[EndSkill] [YesdragonHarpoon] 1 얻음
   źródło: Skills_Ego_Personality-08.json :: dataList[id=2081121].levelList[level=4].desc
   limit: do 580 znaków
   EN: [CantIdentify]\nTargets randomly\n[WinDuel] Inflict +1 [Burst] Count on all targets\n[BeforeAttack] Gain 5 [Breath]\n[BeforeAttack] Gain +3 [Breath] Count\n[BeforeAttack] If this unit has [YesdragonHarpoon], gain +3 Atk Weight and Final Power +2\n[BeforeAttack] Base Power -3 for every Cracked Coin (max -9)\n[BeforeAttack] Deal +<style="highlight">15</style>% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)\n[EndSkill] Gain 1 [YesdragonHarpoon]
   PL: [CantIdentify]\nAtakuje losowe cele\n[WinDuel] Licznik [Burst] wszystkich celów rośnie o 1\n[BeforeAttack] zyskuje 5 [Breath]\n[BeforeAttack] Licznik [Breath] rośnie o 3\n[BeforeAttack] jeżeli ta jednostka ma [YesdragonHarpoon], Waga Ataku tej Umiejętności +3, Moc Końcowa +2\n[BeforeAttack] Moc Bazowa -3 za każdą zniszczoną Monetę (maks. -9)\n[BeforeAttack] zadawane obrażenia +<style="highlight">15</style>% za każdy cel ataku mniej niż Waga Ataku tej Umiejętności (w walce skupionej: części)\n[EndSkill] zyskuje 1 [YesdragonHarpoon]


157. [AI · name] 오혈읍루[汚血泣淚]
   źródło: Skills_Ego_Personality-10.json :: dataList[id=2100811].levelList[level=1].name ; dataList[id=2100811].levelList[level=3].name ; dataList[id=2100811].levelList[level=4].name ; dataList[id=2100821].levelList[level=1].name ; dataList[id=2100821].levelList[level=3].name ; dataList[id=2100821].levelList[level=4].name
   limit: do 50 znaków
   EN: Tears of the Tarnished Blood [汚血泣淚]
   PL: Łzy Skażonej Krwi [汚血泣淚]


158. [AI · desc] [OnSucceedAttack] [BurstPoison] 부여
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021503].levelList[level=1].coinlist[#0].coindescs[#3].desc ; dataList[id=9102303].levelList[level=1].coinlist[#0].coindescs[#3].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict [BurstPoison]
   PL: [OnSucceedAttack] Nakłada [BurstPoison]


159. [AI · desc] [OnSucceedAttack] [BurstPoison] 부여 (스킬당 1회)
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9021603].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict [BurstPoison] (once per Skill)
   PL: [OnSucceedAttack] nakłada [BurstPoison] (raz na Umiejętność)


160. [AI · desc] [WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 8 당 코인 위력 +1 (최대 3)\n[BeforeAttack] 자신에게 [SnakeStance]이 있으면, 공격 가중치 2 증가\n- [WideAreaRampage] 스킬이 됨.\n- 같은 대상을 공격했을 경우, 대상의 [Burst] 횟수가 1 이하면, [Burst] 횟수 1 증가, [BurstPoison] 1 소모\n[WinDuel] 모든 대상에게 [Burst] 횟수 1 증가
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102302].levelList[level=1].desc
   limit: do 460 znaków
   EN: [WhenUse] Coin Power +1 for every 8 ([Breath] on self + [Burst] on target) (max 3)\n[BeforeAttack] If this unit has [SnakeStance], gain +2 Atk Weight\n- Becomes a [WideAreaRampage] Skill\n- When attacking the same target, if target has 2 or fewer [Burst] Count, inflict +1 [Burst] Count and consume 1 [BurstPoison]\n[WinDuel] Inflict +1 [Burst] Count on all targets
   PL: [WhenUse] Moc Monet +1 za każde 8 (suma [Breath] jednostki i [Burst] celu) (maks. 3)\n[BeforeAttack] jeżeli jednostka ma [SnakeStance], Waga Ataku +2\n- staje się Umiejętnością [WideAreaRampage].\n- przy atakowaniu tego samego celu, jeżeli cel ma 1 lub mniej Licznika [Burst], Licznik [Burst] rośnie o 1 i zużywa 1 [BurstPoison]\n[WinDuel] Licznik [Burst] wszystkich celów rośnie o 1


161. [AI · desc] [OnSucceedAttack] 자신에게 [SnakeStance]이 있으면, [BurstPoison] 5 소모
   źródło: Skills_Enemy-cultivation.json :: dataList[id=9102303].levelList[level=1].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Consume 5 [BurstPoison] for every [SnakeStance] on self (once per turn)
   PL: [OnSucceedAttack] jeżeli jednostka ma [SnakeStance], zużywa 5 [BurstPoison]


162. [AI · desc] [StartBattle] 다음 턴에 아군 2명 소환 (턴당 1회)
   źródło: Skills_Enemy-schema.json :: dataList[id=600501].levelList[level=1].desc
   limit: do 120 znaków
   EN: [StartBattle] Summon 2 allies next turn (once per turn)
   PL: [StartBattle] w następnej turze przywołuje 2 sojuszników (raz na turę)


163. [AI · name] 다들 집합
   źródło: Skills_Enemy-schema.json :: dataList[id=600501].levelList[level=1].name
   limit: do 40 znaków
   EN: Assemble
   PL: Wszyscy na zbiórkę


164. [AI · name] 선봉주파[先鋒走破]
   źródło: Skills_personality-01.json :: dataList[id=1011403].levelList[level=3].name ; dataList[id=1011403].levelList[level=4].name
   limit: do 40 znaków
   EN: Cavalry's Vanguard Charge
   PL: Szarża awangardy [先鋒走破]


165. [AI · name] 순보[瞬步]
   źródło: Skills_personality-02.json :: dataList[id=1021201].levelList[level=1].name ; dataList[id=1021201].levelList[level=2].name ; dataList[id=1021201].levelList[level=4].name
   limit: do 40 znaków
   EN: Blinkstep [瞬步]
   PL: Błyskawiczny krok [瞬步]


166. [AI · name] 흑수 묘 오의 - 운해현현[雲解顯現]
   źródło: Skills_personality-02.json :: dataList[id=1021205].levelList[level=3].name ; dataList[id=1021205].levelList[level=4].name
   limit: do 100 znaków
   EN: Ascendant Heishou - Mao Technique: Cloudsplitting Manifestation [雲解顯現]
   PL: Sekretna technika Gałęzi Mao Heishou: Objawienie Morza Chmur [雲解顯現]


167. [AI · name] 초속호위[超速護衛]
   źródło: Skills_personality-02.json :: dataList[id=1021206].levelList[level=1].name ; dataList[id=1021206].levelList[level=4].name
   limit: do 40 znaków
   EN: Swiftfeet Protection [超速護衛]
   PL: Błyskawiczna osłona [超速護衛]


168. [AI · name] 돌파[突破]
   źródło: Skills_personality-03.json :: dataList[id=1031301].levelList[level=1].name ; dataList[id=1031301].levelList[level=2].name ; dataList[id=1031301].levelList[level=4].name
   limit: do 40 znaków
   EN: Breakthrough [突破]
   PL: Przełamanie [突破]


169. [AI · name] 파죽지세[破竹之勢]
   źródło: Skills_personality-03.json :: dataList[id=1031302].levelList[level=1].name ; dataList[id=1031302].levelList[level=2].name ; dataList[id=1031302].levelList[level=4].name
   limit: do 60 znaków
   EN: Seize the Momentum, Shatter the Wall [破竹之勢]
   PL: Niepowstrzymany impet [破竹之勢]


170. [AI · name] 순보[瞬步]
   źródło: Skills_personality-04.json :: dataList[id=1041101].levelList[level=1].name ; dataList[id=1041101].levelList[level=2].name ; dataList[id=1041101].levelList[level=4].name
   limit: do 40 znaków
   EN: Blinkstep [瞬步]
   PL: Błyskawiczny krok [瞬步]


171. [AI · desc] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1051601].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1051602].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1051602].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1051603].levelList[level=3].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] nakłada 1 [Burst]


172. [AI · desc] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=1].coinlist[#1].coindescs[#1].desc ; dataList[id=1051602].levelList[level=1].coinlist[#2].coindescs[#3].desc ; dataList[id=1051603].levelList[level=3].coinlist[#2].coindescs[#1].desc ; dataList[id=1051603].levelList[level=3].coinlist[#3].coindescs[#3].desc ; dataList[id=1051605].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1051605].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=1051605].levelList[level=3].coinlist[#4].coindescs[#2].desc
   limit: do 120 znaków
   EN: [CriticalOnSucceedAttack] Reduce [BurstPoison] on target by 1
   PL: [CriticalOnSucceedAttack] Zmniejsza [BurstPoison] celu o 1


173. [AI · desc] [WhenUse] 자신의 [Breath] 횟수 2 증가\n[WhenUse] 자신을 제외한 편성 순서가 가장 빠른 <흑수 - 사> 소속 아군 인격 2명의 [Breath] 횟수 2 증가 (턴당 2회)\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=1].desc
   limit: do 270 znaków
   EN: [WhenUse] Gain +2 [Breath] Count\n[WhenUse] Apply +2 [Breath] Count on 2 other allied <Heishou Pack - Si Branch> Identities with the earliest Deployment orders (2 times per turn)\n[WinDuel] Inflict +1 [Burst] Count
   PL: [WhenUse] Licznik [Breath] tej jednostki rośnie o 2\n[WhenUse] Licznik [Breath] 2 innych sojuszniczych Tożsamości z <Wataha Heishou - Gałąź Si> przydzielonych najwcześniej rośnie o 2 (2 razy na turę)\n[WinDuel] Licznik [Burst] rośnie o 1


174. [AI · name] 사모[巳募]
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=1].name ; dataList[id=1051601].levelList[level=2].name ; dataList[id=1051601].levelList[level=4].name
   limit: do 40 znaków
   EN: Serpent Summons [巳募]
   PL: Wężowy Zaciąg [巳募]


175. [AI · desc] [OnSucceedAttack] [Burst] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1051601].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1051601].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1051601].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1051602].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1051602].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1051602].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#0].desc ; dataList[id=1051603].levelList[level=4].coinlist[#3].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada 1 [Burst]<style="highlight"></style>


176. [AI · desc] <style="highlight">[OnSucceedAttack] [SnakePoison] 1 부여</style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=2].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [SnakePoison]</style>
   PL: <style="highlight">[OnSucceedAttack] nakłada 1 [SnakePoison]</style>


177. [AI · desc] [CriticalOnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=2].coinlist[#1].coindescs[#2].desc ; dataList[id=1051601].levelList[level=4].coinlist[#1].coindescs[#3].desc ; dataList[id=1051602].levelList[level=2].coinlist[#2].coindescs[#4].desc ; dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#4].desc ; dataList[id=1051603].levelList[level=4].coinlist[#2].coindescs[#1].desc ; dataList[id=1051603].levelList[level=4].coinlist[#3].coindescs[#3].desc ; dataList[id=1051605].levelList[level=4].coinlist[#2].coindescs[#3].desc ; dataList[id=1051605].levelList[level=4].coinlist[#3].coindescs[#2].desc ; dataList[id=1051605].levelList[level=4].coinlist[#4].coindescs[#2].desc
   limit: do 120 znaków
   EN: [CriticalOnSucceedAttack] Reduce [BurstPoison] on target by 1<style="highlight"></style>
   PL: [CriticalOnSucceedAttack] Zmniejsza [BurstPoison] celu o 1<style="highlight"></style>


178. [AI · desc] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[WhenUse] 자신을 제외한 편성 순서가 가장 빠른 <흑수 - 사> 소속 아군 인격 2명의 [Breath] 횟수 2 증가 (턴당 2회)\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=2].desc
   limit: do 380 znaków
   EN: <style="highlight">[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1</style>\n[WhenUse] Gain +2 [Breath] Count\n[WhenUse] Apply +2 [Breath] Count on 2 other allied <Heishou Pack - Si Branch> Identities with the earliest Deployment orders (2 times per turn)\n[WinDuel] Inflict +1 [Burst] Count
   PL: <style="highlight">[WhenUse] jeżeli suma Siły [Breath] tej jednostki i Siły [Burst] celu wynosi 6 lub więcej, Moc Monet +1</style>\n[WhenUse] Licznik [Breath] tej jednostki rośnie o 2\n[WhenUse] Licznik [Breath] 2 innych sojuszniczych Tożsamości z <Wataha Heishou - Gałąź Si> przydzielonych najwcześniej rośnie o 2 (2 razy na turę)\n[WinDuel] Licznik [Burst] rośnie o 1


179. [AI · desc] [OnSucceedAttack] [SnakePoison] 1 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [SnakePoison]<style="highlight"></style>
   PL: [OnSucceedAttack] nakłada 1 [SnakePoison]<style="highlight"></style>


180. [AI · desc] <style="highlight">[OnSucceedAttack] 다음 턴에 [ParryingResultDown] 1 부여</style>
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=4].coinlist[#1].coindescs[#2].desc
   limit: do 120 znaków
   EN: <style="highlight">[OnSucceedAttack] Inflict 1 [ParryingResultDown] next turn</style>
   PL: <style="highlight">[OnSucceedAttack] w następnej turze nakłada 1 [ParryingResultDown]</style>


181. [AI · desc] <style="highlight">[WhenUse] 자신에게 [SnakeStance]이 있으면, 최종 위력 +1\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 6당 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[WhenUse] 자신을 제외한 편성 순서가 가장 빠른 <흑수 - 사> 소속 아군 인격 2명의 [Breath] 횟수 2 증가 (턴당 2회)\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051601].levelList[level=4].desc
   limit: do 470 znaków
   EN: <style="highlight">[WhenUse] If this unit has [SnakeStance], Final Power +1\n[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 2)</style>\n[WhenUse] Gain +2 [Breath] Count\n[WhenUse] Apply +2 [Breath] Count on 2 other allied <Heishou Pack - Si Branch> Identities with the earliest Deployment orders (2 times per turn)\n[WinDuel] Inflict +1 [Burst] Count
   PL: <style="highlight">[WhenUse] jeżeli ta jednostka ma [SnakeStance], Moc Końcowa +1\n[WhenUse] Moc Monet +1 za każde 6 (suma Siły [Breath] tej jednostki i Siły [Burst] celu) (maks. 2)</style>\n[WhenUse] Licznik [Breath] tej jednostki rośnie o 2\n[WhenUse] Licznik [Breath] 2 innych sojuszniczych Tożsamości z <Wataha Heishou - Gałąź Si> przydzielonych najwcześniej rośnie o 2 (2 razy na turę)\n[WinDuel] Licznik [Burst] rośnie o 1


182. [AI · desc] [OnSucceedAttack] [Burst] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [Burst]
   PL: [OnSucceedAttack] nakłada 2 [Burst]


183. [AI · desc] [OnSucceedAttack] [BurstPoison] 부여
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1051603].levelList[level=3].coinlist[#3].coindescs[#2].desc ; dataList[id=1051605].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict [BurstPoison]
   PL: [OnSucceedAttack] Nakłada [BurstPoison]


184. [AI · desc] [OnSucceedAttack] [SnakeStance] 1 얻음
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Gain 1 [SnakeStance]
   PL: [OnSucceedAttack] zyskuje 1 [SnakeStance]


185. [AI · desc] [WhenUse] 자신의 [Breath] 횟수 2 증가\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].desc
   limit: do 120 znaków
   EN: [WhenUse] Gain +2 [Breath] Count\n[WinDuel] Inflict +1 [Burst] Count
   PL: [WhenUse] Licznik [Breath] tej jednostki rośnie o 2\n[WinDuel] Licznik [Burst] rośnie o 1


186. [AI · name] 뱀 송곳니
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=1].name ; dataList[id=1051602].levelList[level=2].name ; dataList[id=1051602].levelList[level=4].name
   limit: do 40 znaków
   EN: Snake Fang
   PL: Wężowy kieł


187. [AI · desc] [OnSucceedAttack] [Burst] 2 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].coinlist[#1].coindescs[#0].desc ; dataList[id=1051602].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada 2 [Burst]<style="highlight"></style>


188. [AI · desc] <style="highlight">[OnSucceedAttack] 자신의 [Breath] 위력이 30 이상이면, [Breath] 위력을 10 소모하여 코인 1회 재사용 (스킬당 1회)</style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].coinlist[#2].coindescs[#1].desc
   limit: do 160 znaków
   EN: <style="highlight">[OnSucceedAttack] At 30+ [Breath] Potency, consume 10 [Breath] Potency on self to Reuse this Coin once (once per Skill)</style>
   PL: <style="highlight">[OnSucceedAttack] jeżeli Siła [Breath] tej jednostki wynosi 30 lub więcej, zużywa 10 Siły [Breath], by ponownie użyć tej Monety 1 raz (raz na Umiejętność)</style>


189. [AI · desc] [OnSucceedAttack] [BurstPoison] 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].coinlist[#2].coindescs[#2].desc ; dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#2].desc ; dataList[id=1051603].levelList[level=4].coinlist[#3].coindescs[#2].desc ; dataList[id=1051605].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict [BurstPoison]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada [BurstPoison]<style="highlight"></style>


190. [AI · desc] [OnSucceedAttack] [SnakeStance] 1 얻음<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].coinlist[#2].coindescs[#3].desc ; dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Gain 1 [SnakeStance]<style="highlight"></style>
   PL: [OnSucceedAttack] zyskuje 1 [SnakeStance]<style="highlight"></style>


191. [AI · desc] <style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] 자신의 [Breath] 횟수 2 증가\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=2].desc
   limit: do 200 znaków
   EN: <style="highlight">[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1</style>\n[WhenUse] Gain +2 [Breath] Count\n[WinDuel] Inflict +1 [Burst] Count
   PL: <style="highlight">[WhenUse] jeżeli suma Siły [Breath] tej jednostki i Siły [Burst] celu wynosi 6 lub więcej, Moc Monet +1</style>\n[WhenUse] Licznik [Breath] tej jednostki rośnie o 2\n[WinDuel] Licznik [Burst] rośnie o 1


192. [AI · desc] <style="highlight">[CriticalOnSucceedAttack] 다음 턴에 [DefenseDown] 1 부여</style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: <style="highlight">[CriticalOnSucceedAttack] Inflict 1 [DefenseDown] next turn</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] w następnej turze nakłada 1 [DefenseDown]</style>


193. [AI · desc] [OnSucceedAttack] 자신의 [Breath] 위력이 30 이상이면, [Breath] 위력을 10 소모하여 코인 1회 재사용 (스킬당 1회)<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 160 znaków
   EN: [OnSucceedAttack] At 30+ [Breath] Potency, consume 10 [Breath] Potency on self to Reuse this Coin once (once per Skill)<style="highlight"></style>
   PL: [OnSucceedAttack] jeżeli Siła [Breath] tej jednostki wynosi 30 lub więcej, zużywa 10 Siły [Breath], by ponownie użyć tej Monety 1 raz (raz na Umiejętność)<style="highlight"></style>


194. [AI · desc] <style="highlight">[CriticalOnSucceedAttack] 이 코인 최종 피해량의 10%만큼 관통 피해</style>
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=4].coinlist[#2].coindescs[#5].desc ; dataList[id=1051603].levelList[level=4].coinlist[#2].coindescs[#2].desc ; dataList[id=1051605].levelList[level=4].coinlist[#2].coindescs[#4].desc
   limit: do 120 znaków
   EN: <style="highlight">[CriticalOnSucceedAttack] Deal Pierce damage equal to 10% of this Coin's final damage</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] zadaje obrażenia Przebicia równe 10% końcowych obrażeń tej Monety</style>


195. [AI · desc] <style="highlight">[WhenUse] 자신에게 [SnakeStance]이 있으면, 최종 위력 +1\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 6당 코인 위력 +1 (최대 2)</style>\n[WhenUse] 자신의 [Breath] 횟수 <style="highlight">3</style> 증가\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051602].levelList[level=4].desc
   limit: do 290 znaków
   EN: <style="highlight">[WhenUse] If this unit has [SnakeStance], Final Power +1\n[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 2)</style>\n[WhenUse] Gain +<style="highlight">3</style> [Breath] Count\n[WinDuel] Inflict +1 [Burst] Count
   PL: <style="highlight">[WhenUse] jeżeli ta jednostka ma [SnakeStance], Moc Końcowa +1\n[WhenUse] Moc Monet +1 za każde 6 (suma Siły [Breath] tej jednostki i Siły [Burst] celu) (maks. 2)</style>\n[WhenUse] Licznik [Breath] tej jednostki rośnie o <style="highlight">3</style>\n[WinDuel] Licznik [Burst] rośnie o 1


196. [AI · desc] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1051603].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1051605].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] zyskuje 2 [Breath]


197. [AI · desc] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#0].coindescs[#1].desc ; dataList[id=1051605].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1051605].levelList[level=3].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] nakłada 1 Licznika [Burst]


198. [AI · desc] [OnSucceedAttack] [SnakePoison] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [SnakePoison]
   PL: [OnSucceedAttack] nakłada 2 [SnakePoison]


199. [AI · desc] [OnSucceedAttack] 대상의 [BurstPoison] 1 감소
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].coinlist[#3].coindescs[#1].desc ; dataList[id=1051605].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Reduce [BurstPoison] on target by 1
   PL: [OnSucceedAttack] zmniejsza [BurstPoison] celu o 1


200. [AI · desc] [BeforeUse] [SnakeHeatMeursault]가 15 이상이면, '패사절명사난'으로 발동됨\n[WhenUse] 자신에게 [SnakeStance]이 있으면, 최종 위력 +1\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] [SnakeStance] 3 얻음\n[WhenUse] 대상에게 [BurstPoison]이 있으면, 최종 위력 +1\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].desc
   limit: do 490 znaków
   EN: [BeforeUse] At 15+ [SnakeHeatMeursault], activate "Headserpent's Mortal Flurry" instead\n[WhenUse] If this unit has [SnakeStance], Final Power +1\n[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1\n[WhenUse] Gain +3 [Breath] Count\n[WhenUse] Gain 3 [SnakeStance]\n[WhenUse] If target has [BurstPoison], Final Power +1\n[WinDuel] Inflict +1 [Burst] Count
   PL: [BeforeUse] przy co najmniej 15 [SnakeHeatMeursault] aktywuje się jako „Śmiertelna nawała Głowy Węży”\n[WhenUse] jeżeli ta jednostka ma [SnakeStance], Moc Końcowa +1\n[WhenUse] jeżeli suma Siły [Breath] tej jednostki i Siły [Burst] celu wynosi 6 lub więcej, Moc Monet +1\n[WhenUse] Licznik [Breath] tej jednostki rośnie o 3\n[WhenUse] zyskuje 3 [SnakeStance]\n[WhenUse] jeżeli cel ma [BurstPoison], Moc Końcowa +1\n[WinDuel] Licznik [Burst] rośnie o 1


201. [AI · name] 절사교살[絶巳絞殺]
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=3].name ; dataList[id=1051603].levelList[level=4].name
   limit: do 40 znaków
   EN: Garroting Serpentcoil [絶巳絞殺]
   PL: Duszący splot węża [絶巳絞殺]


202. [AI · desc] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1051603].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1051605].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Gain 2 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje 2 [Breath]<style="highlight"></style>


203. [AI · desc] [OnSucceedAttack] [Burst] 횟수 1 증가<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#0].coindescs[#1].desc ; dataList[id=1051605].levelList[level=4].coinlist[#3].coindescs[#1].desc ; dataList[id=1051605].levelList[level=4].coinlist[#4].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada +1 Licznika [Burst]<style="highlight"></style>


204. [AI · desc] [OnSucceedAttack] [SnakePoison] 2 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 2 [SnakePoison]<style="highlight"></style>
   PL: [OnSucceedAttack] nakłada 2 [SnakePoison]<style="highlight"></style>


205. [AI · desc] [OnSucceedAttack] 대상의 [BurstPoison] 1 감소<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#3].coindescs[#1].desc ; dataList[id=1051605].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Reduce [BurstPoison] on target by 1<style="highlight"></style>
   PL: [OnSucceedAttack] zmniejsza [BurstPoison] celu o 1<style="highlight"></style>


206. [AI · desc] <style="highlight">[CriticalOnSucceedAttack] 이 코인 최종 피해량의 20%만큼 관통 피해</style>
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].coinlist[#3].coindescs[#4].desc ; dataList[id=1051605].levelList[level=4].coinlist[#3].coindescs[#3].desc
   limit: do 120 znaków
   EN: <style="highlight">[CriticalOnSucceedAttack] Deal Pierce damage equal to 20% of this Coin's final damage</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] zadaje obrażenia Przebicia równe 20% końcowych obrażeń tej Monety</style>


207. [AI · desc] [BeforeUse] [SnakeHeatMeursault]가 15 이상이면, '패사절명사난'으로 발동됨\n[WhenUse] 자신에게 [SnakeStance]이 있으면, 최종 위력 +<style="highlight">2</style>\n<style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 6당 코인 위력 +1 (최대 2)</style>\n<style="highlight">[WhenUse] 피해량 +(자신의 [Breath] 위력)% (최대 30%)</style>\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] [SnakeStance] 3 얻음\n[WhenUse] 대상에게 [BurstPoison]이 있으면, 최종 위력 +1\n[WinDuel] [Burst] 횟수 1 증가
   źródło: Skills_personality-05.json :: dataList[id=1051603].levelList[level=4].desc
   limit: do 580 znaków
   EN: [BeforeUse] At 15+ [SnakeHeatMeursault], activate "Headserpent's Mortal Flurry" instead\n[WhenUse] If this unit has [SnakeStance], Final Power +<style="highlight">2</style>\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 2)</style>\n<style="highlight">[WhenUse] Deal +([Breath] Potency on self)% damage (max 30%)</style>\n[WhenUse] Gain +3 [Breath] Count\n[WhenUse] Gain 3 [SnakeStance]\n[WhenUse] If target has [BurstPoison], Final Power +1\n[WinDuel] Inflict +1 [Burst] Count
   PL: [BeforeUse] przy co najmniej 15 [SnakeHeatMeursault] aktywuje się jako „Śmiertelna nawała Głowy Węży”\n[WhenUse] jeżeli ta jednostka ma [SnakeStance], Moc Końcowa +<style="highlight">2</style>\n<style="highlight">[WhenUse] Moc Monet +1 za każde 6 (suma Siły [Breath] tej jednostki i Siły [Burst] celu) (maks. 2)</style>\n<style="highlight">[WhenUse] zadawane obrażenia +(Siła [Breath] tej jednostki)% (maks. 30%)</style>\n[WhenUse] Licznik [Breath] tej jednostki rośnie o 3\n[WhenUse] zyskuje 3 [SnakeStance]\n[WhenUse] jeżeli cel ma [BurstPoison], Moc Końcowa +1\n[WinDuel] Licznik [Burst] rośnie o 1


208. [AI · desc] [SuperCoin]
   źródło: Skills_personality-05.json :: dataList[id=1051604].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1051605].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1051605].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1051605].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1051605].levelList[level=3].coinlist[#3].coindescs[#0].desc ; dataList[id=1051605].levelList[level=3].coinlist[#4].coindescs[#0].desc
   limit: do 120 znaków
   EN: [SuperCoin]
   PL: [SuperCoin]


209. [AI · desc] [CanDuelGuard]\n[StartBattle] 다음 턴에 [SnakeStance] 3 얻음\n[StartBattle] 자신의 [Breath] 횟수 2 증가 (턴당 2회)
   źródło: Skills_personality-05.json :: dataList[id=1051604].levelList[level=1].desc
   limit: do 150 znaków
   EN: [CanDuelGuard]\n[StartBattle] Gain 3 [SnakeStance] next turn\n[StartBattle] Gain +2 [Breath] Count (2 times per turn)
   PL: [CanDuelGuard]\n[StartBattle] zyskuje 3 [SnakeStance] w następnej turze\n[StartBattle] Licznik [Breath] tej jednostki rośnie o 2 (2 razy na turę)


210. [AI · name] 반축[反蹴]
   źródło: Skills_personality-05.json :: dataList[id=1051604].levelList[level=1].name ; dataList[id=1051604].levelList[level=4].name
   limit: do 40 znaków
   EN: Reversal Kick [反蹴]
   PL: Kopnięcie z obrotu [反蹴]


211. [AI · desc] [SuperCoin]<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051604].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1051605].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1051605].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1051605].levelList[level=4].coinlist[#2].coindescs[#0].desc ; dataList[id=1051605].levelList[level=4].coinlist[#3].coindescs[#0].desc ; dataList[id=1051605].levelList[level=4].coinlist[#4].coindescs[#0].desc
   limit: do 120 znaków
   EN: [SuperCoin]<style="highlight"></style>
   PL: [SuperCoin]<style="highlight"></style>


212. [AI · desc] [CanDuelGuard]\n[StartBattle] 다음 턴에 [SnakeStance] 3 얻음\n[StartBattle] 자신의 [Breath] 횟수 2 증가 (턴당 2회)\n<style="highlight">[StartBattle] [Breath] 4 얻음 (턴당 2회)\n[WhenUse] 자신의 [Breath] 위력이 10 이상이면, 코인 위력 +1</style>
   źródło: Skills_personality-05.json :: dataList[id=1051604].levelList[level=4].desc
   limit: do 280 znaków
   EN: [CanDuelGuard]\n[StartBattle] Gain 3 [SnakeStance] next turn\n[StartBattle] Gain +2 [Breath] Count (2 times per turn)\n<style="highlight">[StartBattle] Gain 4 [Breath] (2 times per turn)\n[WhenUse] At 10+ [Breath] Potency, Coin Power +1</style>
   PL: [CanDuelGuard]\n[StartBattle] zyskuje 3 [SnakeStance] w następnej turze\n[StartBattle] Licznik [Breath] tej jednostki rośnie o 2 (2 razy na turę)\n<style="highlight">[StartBattle] zyskuje 4 [Breath] (2 razy na turę)\n[WhenUse] jeżeli Siła [Breath] tej jednostki wynosi 10 lub więcej, Moc Monet +1</style>


213. [AI · desc] [OnSucceedAttack] [Burst] 횟수 2 증가
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count
   PL: [OnSucceedAttack] nakłada 2 Licznika [Burst]


214. [AI · desc] [OnSucceedAttack] [Burst] 4 부여
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 4 [Burst]
   PL: [OnSucceedAttack] nakłada 4 [Burst]


215. [AI · desc] [WideAreaRampage]\n[WhenUse] 자신에게 [SnakeStance]이 있으면, 피해량 +15%\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] [SnakeStance] 3 얻음\n[WinDuel] 모든 대상의 [Burst] 횟수 1 증가\n[EndSkill] [SnakeHeatMeursault] 15 소모\n[EndSkill] 공격이 적중한 모든 대상에게 [SnakePoison] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].desc
   limit: do 500 znaków
   EN: [WideAreaRampage]\n[WhenUse] If this unit has [SnakeStance], deal +15% damage\n[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1\n[WhenUse] Gain +3 [Breath] Count\n[WhenUse] Gain 3 [SnakeStance]\n[WinDuel] Inflict +1 [Burst] Count on all targets\n[EndSkill] Consume 15 [SnakeHeatMeursault] on self\n[EndSkill] Inflict 2 [SnakePoison] on all targets this unit hit
   PL: [WideAreaRampage]\n[WhenUse] jeżeli ta jednostka ma [SnakeStance], zadaje +15% obrażeń\n[WhenUse] jeżeli suma Siły [Breath] tej jednostki i Siły [Burst] celu wynosi 6 lub więcej, Moc Monet +1\n[WhenUse] Licznik [Breath] tej jednostki rośnie o 3\n[WhenUse] zyskuje 3 [SnakeStance]\n[WinDuel] Licznik [Burst] wszystkich celów rośnie o 1\n[EndSkill] zużywa 15 [SnakeHeatMeursault]\n[EndSkill] nakłada 2 [SnakePoison] na wszystkie trafione cele


216. [AI · name] 패사절명사난[伯巳絶命巳亂]
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=3].name ; dataList[id=1051605].levelList[level=4].name
   limit: do 50 znaków
   EN: Headserpent's Mortal Flurry [伯巳絶命巳亂]
   PL: Śmiertelna nawała Głowy Węży [伯巳絶命巳亂]


217. [AI · desc] [OnSucceedAttack] [Burst] 횟수 2 증가<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +2 [Burst] Count<style="highlight"></style>
   PL: [OnSucceedAttack] Zwiększa Licznik [Burst] celu o 2<style="highlight"></style>


218. [AI · desc] [OnSucceedAttack] [Burst] 4 부여<style="highlight"></style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 4 [Burst]<style="highlight"></style>
   PL: [OnSucceedAttack] Nakłada 4 [Burst]<style="highlight"></style>


219. [AI · desc] <style="highlight">[CriticalOnSucceedAttack] 이 코인 최종 피해량의 30%만큼 관통 피해</style>
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].coinlist[#4].coindescs[#3].desc
   limit: do 120 znaków
   EN: <style="highlight">[CriticalOnSucceedAttack] Deal Pierce damage equal to 30% of this Coin's final damage</style>
   PL: <style="highlight">[CriticalOnSucceedAttack] zadaje obrażenia Przebicia równe 30% końcowych obrażeń tej Monety</style>


220. [AI · desc] [WideAreaRampage]\n[WhenUse] 자신에게 [SnakeStance]이 있으면, 피해량 +<style="highlight">30%</style>\n<style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 6당 코인 위력 +1 (최대 2)</style>\n<style="highlight">[WhenUse] 피해량 +(자신의 [Breath] 위력)% (최대 30%)</style>\n[WhenUse] 자신의 [Breath] 횟수 3 증가\n[WhenUse] [SnakeStance] 3 얻음\n[WinDuel] 모든 대상의 [Burst] 횟수 1 증가\n[EndSkill] [SnakeHeatMeursault] 15 소모\n[EndSkill] 공격이 적중한 모든 대상에게 [SnakePoison] 2 부여
   źródło: Skills_personality-05.json :: dataList[id=1051605].levelList[level=4].desc
   limit: do 590 znaków
   EN: [WideAreaRampage]\n[WhenUse] If this unit has [SnakeStance], deal +<style="highlight">30</style>% damage\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 2)</style>\n<style="highlight">[WhenUse] Deal +([Breath] Potency on self)% damage (max 30%)</style>\n[WhenUse] Gain +3 [Breath] Count\n[WhenUse] Gain 3 [SnakeStance]\n[WinDuel] Inflict +1 [Burst] Count on all targets\n[EndSkill] Consume 15 [SnakeHeatMeursault] on self\n[EndSkill] Inflict 2 [SnakePoison] on all targets this unit hit
   PL: [WideAreaRampage]\n[WhenUse] jeżeli ta jednostka ma [SnakeStance], zadaje +<style="highlight">30%</style> obrażeń\n<style="highlight">[WhenUse] Moc Monet +1 za każde 6 (suma Siły [Breath] tej jednostki i Siły [Burst] celu) (maks. 2)</style>\n<style="highlight">[WhenUse] zadawane obrażenia +(Siła [Breath] tej jednostki)% (maks. 30%)</style>\n[WhenUse] Licznik [Breath] tej jednostki rośnie o 3\n[WhenUse] zyskuje 3 [SnakeStance]\n[WinDuel] Licznik [Burst] wszystkich celów rośnie o 1\n[EndSkill] zużywa 15 [SnakeHeatMeursault]\n[EndSkill] nakłada 2 [SnakePoison] na wszystkie trafione cele


221. [AI · name] 사섬[巳閃]
   źródło: Skills_personality-09.json :: dataList[id=1091201].levelList[level=1].name ; dataList[id=1091201].levelList[level=2].name ; dataList[id=1091201].levelList[level=4].name
   limit: do 40 znaków
   EN: Serpent Glint [巳閃]
   PL: Wężowy błysk [巳閃]


222. [AI · name] 절명사난[絶命巳亂]
   źródło: Skills_personality-09.json :: dataList[id=1091203].levelList[level=3].name ; dataList[id=1091203].levelList[level=4].name
   limit: do 50 znaków
   EN: Serpent's Mortal Flurry [絶命巳亂]
   PL: Śmiertelna nawała węża [絶命巳亂]


223. [AI · name] 반축[反蹴]
   źródło: Skills_personality-09.json :: dataList[id=1091204].levelList[level=1].name ; dataList[id=1091204].levelList[level=4].name
   limit: do 40 znaków
   EN: Reversal Kick [反蹴]
   PL: Kopnięcie z obrotu [反蹴]


224. [AI · desc] [OnSucceedAttack] [Breath] 2 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=1101803].levelList[level=3].coinlist[#2].coindescs[#2].desc ; dataList[id=1101803].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Gain 2 [Breath]
   PL: [OnSucceedAttack] zyskuje 2 [Breath]


225. [AI · desc] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [Breath] 2, [SipOfAlcoholAlly] 3 얻음 (턴당 1회)\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=1].desc
   limit: do 260 znaków
   EN: When this Skill is Discarded from the leftmost Slot, gain 2 [Breath] and 3 [SipOfAlcoholAlly] (once per turn)\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n[WhenUse] Gain +1 [Breath] Count
   PL: Gdy ta Umiejętność zostanie odrzucona ze skrajnie lewego slotu, zyskuje 2 [Breath] i 3 [SipOfAlcoholAlly] (raz na turę)\n\n[WhenUse] [Discard] drugą, niewyposażoną Umiejętność z tego slotu\n[WhenUse] Licznik [Breath] tej jednostki rośnie o 1


226. [AI · name] 전선참[前旋斬]
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=1].name ; dataList[id=1101801].levelList[level=2].name ; dataList[id=1101801].levelList[level=4].name
   limit: do 40 znaków
   EN: Frontal Swirl [前旋斬]
   PL: Wirujące cięcie z frontu [前旋斬]


227. [AI · desc] <style="highlight">[OnSucceedAttack] [Burst] 횟수 1 증가</style>
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=2].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: <style="highlight">[OnSucceedAttack] Inflict +1 [Burst] Count</style>
   PL: <style="highlight">[OnSucceedAttack] Nakłada +1 Licznika [Burst]</style>


228. [AI · desc] <style="highlight">[OnStartCoin] 피해량 +(자신의 [Breath] 위력 x 자신의 [Breath] 횟수)% (최대 10%)</style>
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: <style="highlight">[OnStartCoin] Deal +([Breath] Potency on self x [Breath] Count on self)% damage (max 10%)</style>
   PL: <style="highlight">[OnStartCoin] zadawane obrażenia +(Siła [Breath] tej jednostki x Licznik [Breath] tej jednostki)% (maks. 10%)</style>


229. [AI · desc] [OnSucceedAttack] [Breath] 2 얻음<style="highlight"></style>
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=2].coinlist[#1].coindescs[#1].desc ; dataList[id=1101801].levelList[level=4].coinlist[#1].coindescs[#1].desc ; dataList[id=1101802].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Gain 2 [Breath]<style="highlight"></style>
   PL: [OnSucceedAttack] Zyskuje 2 [Breath]<style="highlight"></style>


230. [AI · desc] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [Breath] 2, [SipOfAlcoholAlly] 3 얻음 (턴당 1회)\n<style="highlight">자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1</style>\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=2].desc
   limit: do 360 znaków
   EN: When this Skill is Discarded from the leftmost Slot, gain 2 [Breath] and 3 [SipOfAlcoholAlly] (once per turn)\n<style="highlight">If this unit's Speed is faster than the target's by 2 or more, Coin Power +1</style>\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n[WhenUse] Gain +1 [Breath] Count
   PL: Gdy ta Umiejętność zostanie odrzucona ze skrajnie lewego slotu, zyskuje 2 [Breath] i 3 [SipOfAlcoholAlly] (raz na turę)\n<style="highlight">Jeżeli Szybkość tej jednostki jest wyższa od celu o 2 lub więcej, Moc Monet +1</style>\n\n[WhenUse] [Discard] drugą, niewyposażoną Umiejętność z tego slotu\n[WhenUse] Licznik [Breath] tej jednostki rośnie o 1


231. [AI · desc] [OnSucceedAttack] [Burst] 횟수 <style="highlight">2</style> 증가
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1101802].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1101803].levelList[level=4].coinlist[#0].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict <style="highlight">+2</style> [Burst] Count
   PL: [OnSucceedAttack] Zwiększa Licznik [Burst] celu o <style="highlight">2</style>


232. [AI · desc] [OnStartCoin] 피해량 +(자신의 [Breath] 위력 x 자신의 [Breath] 횟수)% (최대 <style="highlight">20%</style>)
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnStartCoin] Deal +([Breath] Potency on self x [Breath] Count on self)% damage (max <style="highlight">20%</style>)
   PL: [OnStartCoin] zadawane obrażenia +(Siła [Breath] tej jednostki x Licznik [Breath] tej jednostki)% (maks. <style="highlight">20%</style>)


233. [AI · desc] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [Breath] 2, [SipOfAlcoholAlly] 3 얻음 (턴당 1회)\n자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n<style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 4당, 최종 위력 +1 (최대 3)</style>\n[WhenUse] 자신의 [Breath] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101801].levelList[level=4].desc
   limit: do 480 znaków
   EN: When this Skill is Discarded from the leftmost Slot, gain 2 [Breath] and 3 [SipOfAlcoholAlly] (once per turn)\nIf this unit's Speed is faster than the target's by 2 or more, Coin Power +1\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n<style="highlight">[WhenUse] Final Power +1 for every 4 ([Breath] Potency on self + [Burst] Potency on target) (max 3)</style>\n[WhenUse] Gain +1 [Breath] Count
   PL: Gdy ta Umiejętność zostanie odrzucona ze skrajnie lewego slotu, zyskuje 2 [Breath] i 3 [SipOfAlcoholAlly] (raz na turę)\nJeżeli Szybkość tej jednostki jest wyższa od celu o 2 lub więcej, Moc Monet +1\n\n[WhenUse] [Discard] drugą, niewyposażoną Umiejętność z tego slotu\n<style="highlight">[WhenUse] Moc Końcowa +1 za każde 4 (suma Siły [Breath] tej jednostki i Siły [Burst] celu) (maks. 3)</style>\n[WhenUse] Licznik [Breath] tej jednostki rośnie o 1


234. [AI · desc] [OnSucceedAttack] [Burst] 횟수 1 증가
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=1101802].levelList[level=2].coinlist[#0].coindescs[#0].desc ; dataList[id=1101803].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101803].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101803].levelList[level=4].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +1 [Burst] Count
   PL: [OnSucceedAttack] nakłada 1 Licznika [Burst]


235. [AI · desc] [OnSucceedAttack] [Breath] 1 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Gain 1 [Breath]
   PL: [OnSucceedAttack] zyskuje 1 [Breath]


236. [AI · desc] [OnSucceedAttack] [Burst] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].coinlist[#2].coindescs[#0].desc ; dataList[id=1101802].levelList[level=2].coinlist[#2].coindescs[#0].desc ; dataList[id=1101802].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [Burst]
   PL: [OnSucceedAttack] nakłada 1 [Burst]


237. [AI · desc] [OnSucceedAttack] 자신의 [SipOfAlcoholAlly]이 4 이상이면, 이 코인 재사용 (스킬당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].coinlist[#2].coindescs[#1].desc ; dataList[id=1101802].levelList[level=2].coinlist[#2].coindescs[#1].desc ; dataList[id=1101802].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] At 4+ [SipOfAlcoholAlly], Reuse this Coin (once per Skill)
   PL: [OnSucceedAttack] przy co najmniej 4 [SipOfAlcoholAlly] używa tej Monety ponownie (raz na Umiejętność)


238. [AI · desc] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [SipOfAlcoholAlly] 4 얻고, 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].desc
   limit: do 270 znaków
   EN: When this Skill is Discarded from the leftmost Slot, gain 4 [SipOfAlcoholAlly]; and gain 1 [Agility] next turn (once per turn)\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n[WhenUse] Gain 2 [Breath]
   PL: Gdy ta Umiejętność zostanie odrzucona ze skrajnie lewego slotu, zyskuje 4 [SipOfAlcoholAlly] i 1 [Agility] w następnej turze (raz na turę)\n\n[WhenUse] [Discard] drugą, niewyposażoną Umiejętność z tego slotu\n[WhenUse] zyskuje 2 [Breath]


239. [AI · name] 취[取]
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=1].name ; dataList[id=1101802].levelList[level=2].name ; dataList[id=1101802].levelList[level=4].name
   limit: do 40 znaków
   EN: Drunklaim [取]
   PL: Upojenie [取]


240. [AI · desc] [OnSucceedAttack] [Breath] <style="highlight">2</style> 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=2].coinlist[#1].coindescs[#0].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Gain <style="highlight">2</style> [Breath]
   PL: [OnSucceedAttack] Zyskuje <style="highlight">2</style> [Breath]


241. [AI · desc] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [SipOfAlcoholAlly] 4 얻고, 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n<style="highlight">자신의 속도가 대상보다 높으면, 합 위력 +(속도 차이) (최대 4)</style>\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=2].desc
   limit: do 390 znaków
   EN: When this Skill is Discarded from the leftmost Slot, gain 4 [SipOfAlcoholAlly]; and gain 1 [Agility] next turn (once per turn)\n<style="highlight">If this unit's Speed is higher than the target's, Clash Power +(Speed difference) (max 4)</style>\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n[WhenUse] Gain 2 [Breath]
   PL: Gdy ta Umiejętność zostanie odrzucona ze skrajnie lewego slotu, zyskuje 4 [SipOfAlcoholAlly] i 1 [Agility] w następnej turze (raz na turę)\n<style="highlight">Jeżeli Szybkość tej jednostki przewyższa cel, Moc Starcia +(różnica Szybkości) (maks. 4)</style>\n\n[WhenUse] [Discard] drugą, niewyposażoną Umiejętność z tego slotu\n[WhenUse] zyskuje 2 [Breath]


242. [AI · desc] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [SipOfAlcoholAlly] 4 얻고, 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n자신의 속도가 대상보다 높으면, 합 위력 +(속도 차이) (최대 4)\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n<style="highlight">[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1</style>\n[WhenUse] [Breath] 2 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101802].levelList[level=4].desc
   limit: do 490 znaków
   EN: When this Skill is Discarded from the leftmost Slot, gain 4 [SipOfAlcoholAlly]; and gain 1 [Agility] next turn (once per turn)\nIf this unit's Speed is higher than the target's, Clash Power +(Speed difference) (max 4)\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n<style="highlight">[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1</style>\n[WhenUse] Gain 2 [Breath]
   PL: Gdy ta Umiejętność zostanie odrzucona ze skrajnie lewego slotu, zyskuje 4 [SipOfAlcoholAlly] i 1 [Agility] w następnej turze (raz na turę)\nJeżeli Szybkość tej jednostki przewyższa cel, Moc Starcia +(różnica Szybkości) (maks. 4)\n\n[WhenUse] [Discard] drugą, niewyposażoną Umiejętność z tego slotu\n<style="highlight">[WhenUse] jeżeli suma Siły [Breath] tej jednostki i Siły [Burst] celu wynosi 6 lub więcej, Moc Monet +1</style>\n[WhenUse] zyskuje 2 [Breath]


243. [AI · desc] 피해량 +30%
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +30% damage
   PL: zadaje +30% obrażeń


244. [AI · desc] [OnStartCoin] 피해량 +(자신의 [Breath] 위력 x 자신의 [Breath] 횟수)% (최대 60%)
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnStartCoin] Deal +([Breath] Potency on self x [Breath] Count on self)% damage (max 60%)
   PL: [OnStartCoin] zadawane obrażenia +(Siła [Breath] tej jednostki x Licznik [Breath] tej jednostki)% (maks. 60%)


245. [AI · desc] [OnSucceedAttack] 이 코인 최종 피해량의 10%만큼 오만 피해
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1101805].levelList[level=3].coinlist[#0].coindescs[#3].desc ; dataList[id=1101806].levelList[level=3].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Deal Pride damage equal to 10% of this Coin's final damage
   PL: [OnSucceedAttack] zadaje obrażenia Pychy równe 10% końcowych obrażeń tej Monety


246. [AI · desc] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [ResultEnhancement] 2, [SipOfAlcoholAlly] 6 얻음 (턴당 1회)\n자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n\n[TurnStartBattle] 모든 스킬 슬롯에서 ‘취수낭랑’이 없고, [Hoegwangbanjo]과 [DrunkAwakeningAlly]가 있으면, ‘취수낭랑’으로 변경됨 (턴당 1회, 가장 왼쪽 슬롯의 아래 스킬 우선 변경)\n[BeforeUse] [DrunkAwakeningAlly]가 있으면, ‘진 - 진진종참’으로 발동됨 (턴당 1회)\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합이 6 이상이면, 코인 위력 +1\n[WhenUse] 자신에게 [SamjaeGeombeop]이 있으면, 최종 위력 +1, 모든 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].desc
   limit: do 1120 znaków
   EN: When this Skill is Discarded from the leftmost Slot, gain 2 [ResultEnhancement] and 6 [SipOfAlcoholAlly] (once per turn)\nIf this unit's Speed is higher than the target's by 2 or more, Coin Power +1\n\n[TurnStartBattle] If no Skill Slot has "Plastered Sleep, Unrestrained Ripples" and this unit has both [Hoegwangbanjo] and [DrunkAwakeningAlly], replace this Skill with "Plastered Sleep, Unrestrained Ripples" (once per turn; prioritizes the Skill on the leftmost Slot's bottom row on the Dashboard)\n[BeforeUse] If this unit has [DrunkAwakeningAlly], use "Ultimate True Decapitation Deathblow" instead (once per turn)\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n[WhenUse] At 6+ ([Breath] Potency on self + [Burst] Potency on target), Coin Power +1\n[WhenUse] If this unit has [SamjaeGeombeop], Final Power +1 and convert all Coins into [SuperCoin]s\n[WhenUse] Gain 3 [Breath]
   PL: Gdy ta Umiejętność zostanie odrzucona ze skrajnie lewego slotu, zyskuje 2 [ResultEnhancement] i 6 [SipOfAlcoholAlly] (raz na turę)\nJeżeli Szybkość tej jednostki jest wyższa od celu o 2 lub więcej, Moc Monet +1\n\n[TurnStartBattle] jeżeli w żadnym slocie nie ma „Pijacki sen, rozkołysane fale”, a ta jednostka ma [Hoegwangbanjo] i [DrunkAwakeningAlly], zmienia się w „Pijacki sen, rozkołysane fale” (raz na turę; najpierw zmienia dolną Umiejętność skrajnie lewego slotu)\n[BeforeUse] jeżeli ta jednostka ma [DrunkAwakeningAlly], aktywuje się jako „Prawdziwe - Ostateczne ścięcie” (raz na turę)\n\n[WhenUse] [Discard] drugą, niewyposażoną Umiejętność z tego slotu\n[WhenUse] jeżeli suma Siły [Breath] tej jednostki i Siły [Burst] celu wynosi 6 lub więcej, Moc Monet +1\n[WhenUse] jeżeli ta jednostka ma [SamjaeGeombeop], Moc Końcowa +1, a wszystkie Monety stają się [SuperCoin]\n[WhenUse] zyskuje 3 [Breath]


247. [AI · name] 진진종참[眞鎭終斬]
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=3].name ; dataList[id=1101803].levelList[level=4].name
   limit: do 50 znaków
   EN: True Decapitation Deathblow [眞鎭終斬]
   PL: Ostateczne ścięcie [眞鎭終斬]


248. [AI · desc] 피해량 +<style="highlight">40%</style>
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: Deal +<style="highlight">40</style>% damage
   PL: Zadawane obrażenia +<style="highlight">40%</style>


249. [AI · desc] [OnStartCoin] 피해량 +(자신의 [Breath] 위력 x 자신의 [Breath] 횟수)% (최대 <style="highlight">100%</style>)
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnStartCoin] Deal +([Breath] Potency on self x [Breath] Count on self)% damage (max <style="highlight">100%</style>)
   PL: [OnStartCoin] zadawane obrażenia +(Siła [Breath] tej jednostki x Licznik [Breath] tej jednostki)% (maks. <style="highlight">100%</style>)


250. [AI · desc] [OnSucceedAttack] 이 코인 최종 피해량의 <style="highlight">20%</style>만큼 오만 피해
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=4].coinlist[#2].coindescs[#3].desc ; dataList[id=1101805].levelList[level=4].coinlist[#0].coindescs[#3].desc ; dataList[id=1101806].levelList[level=4].coinlist[#2].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Deal Pride damage equal to <style="highlight">20</style>% of this Coin's final damage
   PL: [OnSucceedAttack] zadaje obrażenia Pychy równe <style="highlight">20%</style> końcowych obrażeń tej Monety


251. [AI · desc] 이 스킬이 가장 왼쪽 슬롯에서 버려지면 [ResultEnhancement] 2, [SipOfAlcoholAlly] 6 얻음 (턴당 1회)\n자신의 속도가 대상보다 2 이상 높으면, 코인 위력 +1\n\n[TurnStartBattle] 모든 스킬 슬롯에서 ‘취수낭랑’이 없고, [Hoegwangbanjo]과 [DrunkAwakeningAlly]가 있으면, ‘취수낭랑’으로 변경됨 (턴당 1회, 가장 왼쪽 슬롯의 아래 스킬 우선 변경)\n[BeforeUse] [DrunkAwakeningAlly]가 있으면, ‘진 - 진진종참’으로 발동됨 (턴당 1회)\n\n[WhenUse] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n[WhenUse] 자신의 [Breath] 위력과 대상의 [Burst] 위력의 합 <style="highlight">6당</style>, 코인 위력 +1 <style="highlight">(최대 2)</style>\n[WhenUse] 자신에게 [SamjaeGeombeop]이 있으면, 최종 위력 +1, 모든 코인이 [SuperCoin]이 됨\n[WhenUse] [Breath] 3 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101803].levelList[level=4].desc
   limit: do 1130 znaków
   EN: When this Skill is Discarded from the leftmost Slot, gain 2 [ResultEnhancement] and 6 [SipOfAlcoholAlly] (once per turn)\nIf this unit's Speed is higher than the target's by 2 or more, Coin Power +1\n\n[TurnStartBattle] If no Skill Slot has "Plastered Sleep, Unrestrained Ripples" and this unit has both [Hoegwangbanjo] and [DrunkAwakeningAlly], replace this Skill with "Plastered Sleep, Unrestrained Ripples" (once per turn; prioritizes the Skill on the leftmost Slot's bottom row on the Dashboard)\n[BeforeUse] If this unit has [DrunkAwakeningAlly], use "Ultimate True Decapitation Deathblow" instead (once per turn)\n\n[WhenUse] [Discard] the other Skill in the same Skill Slot\n<style="highlight">[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on target) (max 2)</style>\n[WhenUse] If this unit has [SamjaeGeombeop], Final Power +1 and convert all Coins into [SuperCoin]s\n[WhenUse] Gain 3 [Breath]
   PL: Gdy ta Umiejętność zostanie odrzucona ze skrajnie lewego slotu, zyskuje 2 [ResultEnhancement] i 6 [SipOfAlcoholAlly] (raz na turę)\nJeżeli Szybkość tej jednostki jest wyższa od celu o 2 lub więcej, Moc Monet +1\n\n[TurnStartBattle] jeżeli w żadnym slocie nie ma „Pijacki sen, rozkołysane fale”, a ta jednostka ma [Hoegwangbanjo] i [DrunkAwakeningAlly], zmienia się w „Pijacki sen, rozkołysane fale” (raz na turę; najpierw zmienia dolną Umiejętność skrajnie lewego slotu)\n[BeforeUse] jeżeli ta jednostka ma [DrunkAwakeningAlly], aktywuje się jako „Prawdziwe - Ostateczne ścięcie” (raz na turę)\n\n[WhenUse] [Discard] drugą, niewyposażoną Umiejętność z tego slotu\n[WhenUse] Moc Monet +1 <style="highlight">za każde 6</style> (suma Siły [Breath] tej jednostki i Siły [Burst] celu) <style="highlight">(maks. 2)</style>\n[WhenUse] jeżeli ta jednostka ma [SamjaeGeombeop], Moc Końcowa +1, a wszystkie Monety stają się [SuperCoin]\n[WhenUse] zyskuje 3 [Breath]


252. [AI · desc] [StartBattle] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n\n[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n\n[OnBattleEnd] 자신의 [SamjaeGeombeop]을 소모하여, 자신의 정신력 8 회복 (턴당 1회)\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면, 다음 턴에 [SlashResultUp] 1 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101804].levelList[level=1].desc
   limit: do 380 znaków
   EN: [StartBattle] [Discard] the other Skill in the same Skill Slot\n\n[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)\n\n[OnBattleEnd] Consume [SamjaeGeombeop] to heal 8 SP (once per turn)\n- If this unit was already at max SP when healing SP due to this effect, gain 1 [SlashResultUp] next turn
   PL: [StartBattle] [Discard] drugą, niewyposażoną Umiejętność z tego slotu\n\n[OnSucceedEvade] zyskuje 1 [Agility] w następnej turze (raz na turę)\n\n[OnBattleEnd] zużywa [SamjaeGeombeop], by odzyskać 8 Poczytalności (raz na turę)\n- jeżeli przy odzyskiwaniu Poczytalności tym efektem ma Maks. Poczytalność, zyskuje 1 [SlashResultUp] w następnej turze


253. [AI · name] 취영보[醉影步]
   źródło: Skills_personality-10.json :: dataList[id=1101804].levelList[level=1].name ; dataList[id=1101804].levelList[level=4].name
   limit: do 40 znaków
   EN: Drunken Shadowwalking [醉影步]
   PL: Pijany Krok Cienia [醉影步]


254. [AI · desc] <style="highlight">자신의 속도가 공격자보다 2 이상 높으면, 코인 위력 +1</style>\n[StartBattle] 이 스킬 슬롯의 장착하지 않은 스킬 [Discard]\n\n[OnSucceedEvade] 다음 턴에 [Agility] 1 얻음 (턴당 1회)\n\n[OnBattleEnd] 자신의 [SamjaeGeombeop]을 소모하여, 자신의 정신력 8 회복 (턴당 1회)\n- 이 효과로 정신력 회복 시 자신의 정신력이 최대면, 다음 턴에 [SlashResultUp] 1 얻음
   źródło: Skills_personality-10.json :: dataList[id=1101804].levelList[level=4].desc
   limit: do 480 znaków
   EN: <style="highlight">If this unit's Speed is faster than the attacker's by 2 or more, Coin Power +1</style>\n[StartBattle] [Discard] the other Skill in the same Skill Slot\n\n[OnSucceedEvade] Gain 1 [Agility] next turn (once per turn)\n\n[OnBattleEnd] Consume [SamjaeGeombeop] to heal 8 SP (once per turn)\n- If this unit was already at max SP when healing SP due to this effect, gain 1 [SlashResultUp] next turn
   PL: <style="highlight">Jeżeli Szybkość tej jednostki jest wyższa od atakującego o 2 lub więcej, Moc Monet +1</style>\n[StartBattle] [Discard] drugą, niewyposażoną Umiejętność z tego slotu\n\n[OnSucceedEvade] zyskuje 1 [Agility] w następnej turze (raz na turę)\n\n[OnBattleEnd] zużywa [SamjaeGeombeop], by odzyskać 8 Poczytalności (raz na turę)\n- jeżeli przy odzyskiwaniu Poczytalności tym efektem ma Maks. Poczytalność, zyskuje 1 [SlashResultUp] w następnej turze


255. [AI · desc] [SuperCoin]
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101805].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1101806].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=1101806].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=1101806].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=1101806].levelList[level=4].coinlist[#0].coindescs[#0].desc ; dataList[id=1101806].levelList[level=4].coinlist[#1].coindescs[#0].desc ; dataList[id=1101806].levelList[level=4].coinlist[#2].coindescs[#0].desc
   limit: do 120 znaków
   EN: [SuperCoin]
   PL: [SuperCoin]


256. [AI · desc] [OnStartCoin] 자신에게\n- [Agility]이 있으면, 메인 타겟에게 가하는 피해량 +(자신의 [Agility] x 20)% (최대 60%)\n- [SamjaeGeombeop]이 있으면, 이 코인 최종 위력 +3\n- [DrunkAwakeningAlly]가 있으면, 공격 종료 시까지 메인 타겟의 참격 내성 +0.3
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 310 znaków
   EN: [OnStartCoin] If this unit has:\n- [Agility]: Deal +([Agility] on self x 20)% damage to the main target (max 60%)\n- [SamjaeGeombeop]: This Coin gains Final Power +3\n- [DrunkAwakeningAlly]: +0.3 to the main target's Slash Resist. until Attack End
   PL: [OnStartCoin] Jeżeli ta jednostka ma:\n- [Agility]: zadaje głównemu celowi +([Agility] tej jednostki x 20)% obrażeń (maks. 60%)\n- [SamjaeGeombeop]: ta Moneta zyskuje Moc Końcową +3\n- [DrunkAwakeningAlly]: do końca ataku odporność głównego celu na Cięcie +0,3


257. [AI · summary] [OnStartCoin] [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly]가 있으면, 피해량, 최종 위력, 메인 타겟의 참격 내성 증가
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].coinlist[#0].coindescs[#1].summary ; dataList[id=1101805].levelList[level=4].coinlist[#0].coindescs[#1].summary
   limit: do 230 znaków
   EN: [OnStartCoin] If this unit has [Agility], [SamjaeGeombeop], and [DrunkAwakeningAlly], deal more damage, gain Final Power, and weaken the main target against Slash, respectively
   PL: [OnStartCoin] zależnie od posiadanych [Agility], [SamjaeGeombeop] i [DrunkAwakeningAlly]: więcej obrażeń, Moc Końcowa, wyższa odporność głównego celu na Cięcie


258. [AI · desc] [OnSucceedAttack] [Burst] 5 부여, [Burst] 횟수 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].coinlist[#0].coindescs[#2].desc ; dataList[id=1101805].levelList[level=4].coinlist[#0].coindescs[#2].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 5 [Burst] and +3 [Burst] Count
   PL: [OnSucceedAttack] nakłada 5 [Burst] i zwiększa Licznik [Burst] o 3


259. [AI · desc] 이 스킬은 외부 효과로 재사용할 수 없음\n\n[WhenUse] 자신의 [Breath] 위력과 모든 공격 대상의 [Burst] 위력의 합 6당, 최종 위력 +1 (최대 2)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 메인 타겟에게 가하는 피해량 +50% (집중 전투면, 부위로 판정)\n[WhenUse] [Breath] 4 얻음\n\n[EndSkill] [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly] 전부 소모\n[EndSkill] [Hoegwangbanjo] 얻음 (전투당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].desc
   limit: do 600 znaków
   EN: External effects cannot trigger this Skill to be Reused\n\n[WhenUse] Final Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on all targets of this attack) (max 2)\n[WhenUse] Deal +50% damage to the main target for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[WhenUse] Gain 4 [Breath]\n\n[EndSkill] Consume all [Agility], [SamjaeGeombeop], and [DrunkAwakeningAlly]\n[EndSkill] Gain [Hoegwangbanjo] (once per Encounter)
   PL: Tej Umiejętności nie można ponownie użyć dzięki efektom zewnętrznym\n\n[WhenUse] Moc Końcowa +1 za każde 6 (suma Siły [Breath] tej jednostki i Siły [Burst] wszystkich atakowanych celów) (maks. 2)\n[WhenUse] zadaje głównemu celowi +50% obrażeń za każdy cel ataku mniej niż Waga Ataku tej Umiejętności (w walce skupionej: części)\n[WhenUse] zyskuje 4 [Breath]\n\n[EndSkill] zużywa całe [Agility], [SamjaeGeombeop] i [DrunkAwakeningAlly]\n[EndSkill] zyskuje [Hoegwangbanjo] (raz na walkę)


260. [AI · name] 진 - 진진종참[眞-眞鎭終斬]
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=3].name ; dataList[id=1101805].levelList[level=4].name
   limit: do 70 znaków
   EN: Ultimate True Decapitation Deathblow [眞-眞鎭終斬]
   PL: Prawdziwe - Ostateczne ścięcie [眞-眞鎭終斬]


261. [AI · desc] [OnStartCoin] 자신에게\n- [Agility]이 있으면, 메인 타겟에게 가하는 피해량 +(자신의 [Agility] x <style="highlight">30</style>)% (최대 60%)\n- [SamjaeGeombeop]이 있으면, 이 코인 최종 위력 +<style="highlight">4</style>\n- [DrunkAwakeningAlly]가 있으면, 공격 종료 시까지 메인 타겟의 참격 내성 +<style="highlight">0.5</style>
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 310 znaków
   EN: [OnStartCoin] If this unit has:\n- [Agility]: Deal +([Agility] on self x <style="highlight">30</style>)% damage to the main target (max 60%)\n- [SamjaeGeombeop]: This Coin gains Final Power +<style="highlight">4</style>\n- [DrunkAwakeningAlly]: +<style="highlight">0.5</style> to the main target's Slash Resist. until Attack End
   PL: [OnStartCoin] Jeżeli ta jednostka ma:\n- [Agility]: zadaje głównemu celowi +([Agility] tej jednostki x <style="highlight">30</style>)% obrażeń (maks. 60%)\n- [SamjaeGeombeop]: ta Moneta zyskuje Moc Końcową +<style="highlight">4</style>\n- [DrunkAwakeningAlly]: do końca ataku odporność głównego celu na Cięcie +<style="highlight">0,5</style>


262. [AI · desc] 이 스킬은 외부 효과로 재사용할 수 없음\n\n[WhenUse] 자신의 [Breath] 위력과 모든 공격 대상의 [Burst] 위력의 합 6당, 최종 위력 +1 (최대 <style="highlight">4</style>)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 메인 타겟에게 가하는 피해량 +50% (집중 전투면, 부위로 판정)\n[WhenUse] [Breath] 4 얻음\n\n[EndSkill] [Agility], [SamjaeGeombeop], [DrunkAwakeningAlly] 전부 소모\n[EndSkill] [Hoegwangbanjo] 얻음 (전투당 1회)
   źródło: Skills_personality-10.json :: dataList[id=1101805].levelList[level=4].desc
   limit: do 600 znaków
   EN: External effects cannot trigger this Skill to be Reused\n\n[WhenUse] Final Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on all targets of this attack) (max <style="highlight">4</style>)\n[WhenUse] Deal +50% damage to the main target for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[WhenUse] Gain 4 [Breath]\n\n[EndSkill] Consume all [Agility], [SamjaeGeombeop], and [DrunkAwakeningAlly]\n[EndSkill] Gain [Hoegwangbanjo] (once per Encounter)
   PL: Tej Umiejętności nie można ponownie użyć dzięki efektom zewnętrznym\n\n[WhenUse] Moc Końcowa +1 za każde 6 (suma Siły [Breath] tej jednostki i Siły [Burst] wszystkich atakowanych celów) (maks. <style="highlight">4</style>)\n[WhenUse] zadaje głównemu celowi +50% obrażeń za każdy cel ataku mniej niż Waga Ataku tej Umiejętności (w walce skupionej: części)\n[WhenUse] zyskuje 4 [Breath]\n\n[EndSkill] zużywa całe [Agility], [SamjaeGeombeop] i [DrunkAwakeningAlly]\n[EndSkill] zyskuje [Hoegwangbanjo] (raz na walkę)


263. [AI · desc] [OnSucceedAttack] [Burst] 횟수 3 증가
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict +3 [Burst] Count
   PL: [OnSucceedAttack] nakłada 3 Licznika [Burst]


264. [AI · desc] [OnSucceedAttack] [Burst] 5 부여
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#1].coindescs[#1].desc ; dataList[id=1101806].levelList[level=4].coinlist[#1].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 5 [Burst]
   PL: [OnSucceedAttack] nakłada 5 [Burst]


265. [AI · desc] [OnStartCoin]\n- 메인 타겟에게 가하는 피해량 +40%\n- 이 코인 최종 위력 +3\n- 공격 종료 시까지 메인 타겟의 참격 내성 +0.3
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#2].coindescs[#1].desc
   limit: do 190 znaków
   EN: [OnStartCoin]\n- Deal +40% damage to the main target\n- This Coin gains Final Power +3\n- +0.3 to the main target's Slash Resist. until Attack End
   PL: [OnStartCoin]\n- zadaje głównemu celowi +40% obrażeń\n- ta Moneta zyskuje Moc Końcową +3\n- do końca ataku odporność głównego celu na Cięcie +0,3


266. [AI · desc] [OnSucceedAttack] 다음 턴에 [Vulnerable] 1 부여
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].coinlist[#2].coindescs[#3].desc ; dataList[id=1101806].levelList[level=4].coinlist[#2].coindescs[#3].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict 1 [Vulnerable] next turn
   PL: [OnSucceedAttack] nakłada 1 [Vulnerable] w następnej turze


267. [AI · desc] 이 스킬은 [Discard] 효과의 대상이 되지 않음\n\n[BeforeUse] [DrunkAwakeningAlly]가 없으면, 대신 ‘진진종참’으로 변경됨\n\n[WhenUse] 합 위력 +(메인 타겟의 부정적인 효과 수/2) (최대 2)\n[WhenUse] 자신의 [Breath] 위력과 모든 공격 대상의 [Burst] 위력의 합 6당, 코인 위력 +1 (최대 3)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 메인 타겟에게 가하는 피해량 +20% (집중 전투면, 부위로 판정)\n[WhenUse] [Breath] 6 얻음\n[WhenUse] 다음 턴에 [Agility] 1 얻음\n\n[EndSkill] [Hoegwangbanjo], [DrunkAwakeningAlly] 전부 소모
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].desc
   limit: do 800 znaków
   EN: This Skill cannot be affected by [Discard]\n\n[BeforeUse] If this unit does not have [DrunkAwakeningAlly], replace this Skill with "True Decapitation Deathblow"\n\n[WhenUse] Clash Power +(# of types of negative effects on the main target / 2) (max 2)\n[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on all targets of this attack) (max 3)\n[WhenUse] Deal +20% damage to the main target for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[WhenUse] Gain 6 [Breath]\n[WhenUse] Gain 1 [Agility] next turn\n\n[EndSkill] Consume all [Hoegwangbanjo] and [DrunkAwakeningAlly]
   PL: Ta Umiejętność nie podlega efektowi [Discard]\n\n[BeforeUse] jeżeli ta jednostka nie ma [DrunkAwakeningAlly], zmienia się w „Ostateczne ścięcie”\n\n[WhenUse] Moc Starcia +(liczba negatywnych efektów głównego celu/2) (maks. 2)\n[WhenUse] Moc Monet +1 za każde 6 (suma Siły [Breath] tej jednostki i Siły [Burst] wszystkich atakowanych celów) (maks. 3)\n[WhenUse] zadaje głównemu celowi +20% obrażeń za każdy cel ataku mniej niż Waga Ataku tej Umiejętności (w walce skupionej: części)\n[WhenUse] zyskuje 6 [Breath]\n[WhenUse] zyskuje 1 [Agility] w następnej turze\n\n[EndSkill] zużywa całe [Hoegwangbanjo] i [DrunkAwakeningAlly]


268. [AI · flavor] 취수의 비기이자 절기. 이 기술을 계승받은 자는 도시에 단 2명뿐이라고 알려져 있다.
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].flavor ; dataList[id=1101806].levelList[level=4].flavor
   limit: do 150 znaków
   EN: The Drunken Palm's secret art and crowning technique. Only two souls in the City are said to have inherited it.
   PL: Tajna i mistrzowska technika Pijanej Dłoni. Mówi się, że w Mieście odziedziczyły ją tylko 2 osoby.


269. [AI · name] 취수낭랑[醉睡浪浪]
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=3].name ; dataList[id=1101806].levelList[level=4].name
   limit: do 60 znaków
   EN: Plastered Sleep, Unrestrained Ripples [醉睡浪浪]
   PL: Pijacki sen, rozkołysane fale [醉睡浪浪]


270. [AI · desc] [OnSucceedAttack] [Burst] 횟수 <style="highlight">4</style> 증가
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=4].coinlist[#0].coindescs[#1].desc
   limit: do 120 znaków
   EN: [OnSucceedAttack] Inflict <style="highlight">+4</style> [Burst] Count
   PL: [OnSucceedAttack] Licznik [Burst] rośnie o <style="highlight">4</style>


271. [AI · desc] [OnStartCoin]\n- 메인 타겟에게 가하는 피해량 +<style="highlight">60%</style>\n- 이 코인 최종 위력 +<style="highlight">4</style>\n- 공격 종료 시까지 메인 타겟의 참격 내성 +<style="highlight">0.5</style>
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=4].coinlist[#2].coindescs[#1].desc
   limit: do 190 znaków
   EN: [OnStartCoin]\n- Deal +<style="highlight">60%</style> damage to the main target\n- This Coin gains Final Power +<style="highlight">4</style>\n- +<style="highlight">0.5</style> to the main target's Slash Resist. until Attack End
   PL: [OnStartCoin]\n- zadaje głównemu celowi +<style="highlight">60%</style> obrażeń\n- ta Moneta zyskuje Moc Końcową +<style="highlight">4</style>\n- do końca ataku odporność głównego celu na Cięcie +<style="highlight">0,5</style>


272. [AI · desc] 이 스킬은 [Discard] 효과의 대상이 되지 않음\n\n[BeforeUse] [DrunkAwakeningAlly]가 없으면, 대신 ‘진진종참’으로 변경됨\n\n[WhenUse] 합 위력 +(<style="highlight">메인 타겟의 부정적인 효과 수</style>) (최대 2)\n[WhenUse] 자신의 [Breath] 위력과 모든 공격 대상의 [Burst] 위력의 합 6당, 코인 위력 +1 (최대 <style="highlight">4</style>)\n[WhenUse] 이 스킬 공격 가중치보다 낮은 공격 대상 1당, 메인 타겟에게 가하는 피해량 +<style="highlight">40%</style> (집중 전투면, 부위로 판정)\n[WhenUse] [Breath] 6 얻음\n[WhenUse] 다음 턴에 [Agility] <style="highlight">2</style> 얻음\n\n[EndSkill] [Hoegwangbanjo], [DrunkAwakeningAlly] 전부 소모
   źródło: Skills_personality-10.json :: dataList[id=1101806].levelList[level=4].desc
   limit: do 800 znaków
   EN: This Skill cannot be affected by [Discard]\n\n[BeforeUse] If this unit does not have [DrunkAwakeningAlly], replace this Skill with "True Decapitation Deathblow"\n\n[WhenUse] Clash Power +(<style="highlight"># of types of negative effects on the main target</style>) (max 2)\n[WhenUse] Coin Power +1 for every 6 ([Breath] Potency on self + [Burst] Potency on all targets of this attack) (max <style="highlight">4</style>)\n[WhenUse] Deal +<style="highlight">40%</style> damage to the main target for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, the Parts)\n[WhenUse] Gain 6 [Breath]\n[WhenUse] Gain <style="highlight">2</style> [Agility] next turn\n\n[EndSkill] Consume all [Hoegwangbanjo] and [DrunkAwakeningAlly]
   PL: Ta Umiejętność nie podlega efektowi [Discard]\n\n[BeforeUse] jeżeli ta jednostka nie ma [DrunkAwakeningAlly], zmienia się w „Ostateczne ścięcie”\n\n[WhenUse] Moc Starcia +(<style="highlight">liczba negatywnych efektów głównego celu</style>) (maks. 2)\n[WhenUse] Moc Monet +1 za każde 6 (suma Siły [Breath] tej jednostki i Siły [Burst] wszystkich atakowanych celów) (maks. <style="highlight">4</style>)\n[WhenUse] zadaje głównemu celowi +<style="highlight">40%</style> obrażeń za każdy cel ataku mniej niż Waga Ataku tej Umiejętności (w walce skupionej: części)\n[WhenUse] zyskuje 6 [Breath]\n[WhenUse] zyskuje <style="highlight">2</style> [Agility] w następnej turze\n\n[EndSkill] zużywa całe [Hoegwangbanjo] i [DrunkAwakeningAlly]


273. [AI · name] 순보[瞬步]
   źródło: Skills_personality-11.json :: dataList[id=1111201].levelList[level=1].name ; dataList[id=1111201].levelList[level=2].name ; dataList[id=1111201].levelList[level=4].name
   limit: do 40 znaków
   EN: Blinkstep [瞬步]
   PL: Błyskawiczny krok [瞬步]


274. [AI · name] 척살[刺殺]
   źródło: Skills_personality-11.json :: dataList[id=1111202].levelList[level=1].name ; dataList[id=1111202].levelList[level=2].name ; dataList[id=1111202].levelList[level=4].name
   limit: do 40 znaków
   EN: Perforating Kill [刺殺]
   PL: Zabójcze pchnięcie [刺殺]


275. [AI · name] 각주살검[刻呪殺劍]
   źródło: Skills_personality-11.json :: dataList[id=1111203].levelList[level=3].name ; dataList[id=1111203].levelList[level=4].name
   limit: do 50 znaków
   EN: Cursewrit Butcherblade [刻呪殺劍]
   PL: Rzeźnicze ostrze z wyrytą klątwą [刻呪殺劍]


276. [AI · name] 절사완철[絶巳捥徹]
   źródło: Skills_personality-12.json :: dataList[id=1121203].levelList[level=3].name ; dataList[id=1121203].levelList[level=4].name
   limit: do 50 znaków
   EN: Serpentshear Puncturing Arm [絶巳捥徹]
   PL: Przebijające ramię wężowych nożyc [絶巳捥徹]


277. [AI · name] 반축[反蹴]
   źródło: Skills_personality-12.json :: dataList[id=1121204].levelList[level=1].name ; dataList[id=1121204].levelList[level=4].name
   limit: do 40 znaków
   EN: Reversal Kick [反蹴]
   PL: Kopnięcie z obrotu [反蹴]
