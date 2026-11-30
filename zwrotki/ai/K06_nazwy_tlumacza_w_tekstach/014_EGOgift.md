# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `EGOgift` · elementów: 902

1. [AI · simpleDesc] 스킬로 [Combustion] 부여 시 [Combustion] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9701].simpleDesc[abilityID=9701].simpleDesc
   EN: When inflicting [Combustion] with a Skill, inflict +3 [Combustion] Count
   PL: Przy nakładaniu [Combustion] Umiejętnością, nakłada +3 Licznika [Combustion]

2. [AI · simpleDesc] 스킬로 [Burst] 부여 시 [Burst] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9702].simpleDesc[abilityID=9702].simpleDesc
   EN: When inflicting [Burst] with a Skill, inflict +3 [Burst] Count
   PL: Przy nakładaniu [Burst] Umiejętnością, nakłada +3 Licznika [Burst]

3. [AI · simpleDesc] 합 위력 (속도/3)만큼 증가
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9703].simpleDesc[abilityID=9703].simpleDesc
   EN: Gain +(Speed/3) Clash Power.
   PL: Zyskuje Moc Starcia +(Szybkość/3)

4. [AI · simpleDesc] (피해량/3)만큼 [Laceration] 위력을 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9704].simpleDesc[abilityID=9704].simpleDesc
   EN: Inflict (damage dealt/3) [Laceration] Potency
   PL: Nakłada Moc [Laceration] równą (zadanych obrażeń/3)

5. [AI · simpleDesc] (피해량/2)만큼 추가 고정 피해를 입힘
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9705].simpleDesc[abilityID=9705].simpleDesc
   EN: Deal (damage dealt/2) bonus fixed damage
   PL: Zadaje dodatkowe obrażenia stałe równe (zadanych obrażeń/2)

6. [AI · simpleDesc] 적에게 [Vibration] 위력 2 부여.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9706].simpleDesc[abilityID=97061].simpleDesc
   EN: Inflict 2 [Vibration] Potency against the enemy.
   PL: Nakłada na wroga Moc [Vibration] 2.

7. [AI · simpleDesc] 타격 스킬의 피해량 +10%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9706].simpleDesc[abilityID=9706].simpleDesc
   EN: Blunt Skills deal +10% damage
   PL: Umiejętności Obuchowe zadają +10% obrażeń

8. [AI · simpleDesc] 고정 피해 3을 반사하여 입힘
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9707].simpleDesc[abilityID=9707].simpleDesc
   EN: Reflect 3 fixed damage
   PL: Odbija 3 obrażeń stałych

9. [AI · simpleDesc] 최대 체력의 20%만큼 체력을 회복
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9708].simpleDesc[abilityID=97081].simpleDesc
   EN: Heal 20% of Max HP
   PL: Odzyskuje 20% Maks. HP

10. [AI · simpleDesc] 대상의 [Burst] 횟수에 비례하여 입히는 피해량 +(대상의 [Burst] 횟수x1.25, 최대 50)%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9708].simpleDesc[abilityID=9708].simpleDesc
   EN: Deal +([Burst] Count x 1.25)% damage (max 50%)
   PL: Zadaje +(Licznik [Burst] celu x 1.25, maks. 50)% obrażeń

11. [AI · simpleDesc] [Breath] 위력 3 획득
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9709].simpleDesc[abilityID=97091].simpleDesc
   EN: Gain 3 [Breath] Potency
   PL: Zyskuje 3 Moc [Breath]

12. [AI · simpleDesc] [Breath] 위력 1 획득
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9709].simpleDesc[abilityID=9709].simpleDesc
   EN: Gain 1 [Breath] Potency
   PL: Zyskuje 1 Moc [Breath]

13. [AI · simpleDesc] [Breath] 2, [Breath] 횟수 2, [Protection] 2 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9710].simpleDesc[abilityID=9710].simpleDesc
   EN: Apply 2 [Breath], 2 [Breath] Count, and 2 [Protection]
   PL: Nakłada 2 [Breath], 2 Licznika [Breath] i 2 [Protection]

14. [AI · simpleDesc] 흐트러짐 상태에서 풀려날 때 정신력 최대로 회복
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9711].simpleDesc[abilityID=97111].simpleDesc
   EN: When recovering from Stagger, fully heal SP
   PL: Gdy dochodzi do siebie z Przełamania, odzyskuje całą Poczytalność

15. [AI · simpleDesc] 턴 시작 시 [Paralysis] 3 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9711].simpleDesc[abilityID=97112].simpleDesc
   EN: Gain 3 [Paralysis] at Turn Start
   PL: Zyskuje 3 [Paralysis] na początku tury

16. [AI · simpleDesc] 입히는 피해량 +(정신력 절댓값/1.5, 최소 0)%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9711].simpleDesc[abilityID=9711].simpleDesc
   EN: Deal +(absolute value of SP/1.5)% damage. (min 0%)
   PL: Zadaje +(wartość bezwzględna Poczytalności/1.5, min. 0)% obrażeń

17. [AI · simpleDesc] 제일 적게 보유한 E.G.O 자원 획득
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9712].simpleDesc[abilityID=97121].simpleDesc
   EN: Gain the least-owned E.G.O resources
   PL: Zyskuje najmniej posiadane zasoby E.G.O

18. [AI · simpleDesc] 무작위 E.G.O 자원 획득
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9712].simpleDesc[abilityID=9712].simpleDesc
   EN: Gain random E.G.O resources
   PL: Zyskuje losowe zasoby E.G.O

19. [AI · simpleDesc] 참격 위력 증가 2 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9713].simpleDesc[abilityID=97131].simpleDesc
   EN: Gain 2 Slash Power Up
   PL: Zyskuje 2 Wzrost Mocy Cięcia

20. [AI · simpleDesc] 참격 위력 증가 1 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9713].simpleDesc[abilityID=9713].simpleDesc
   EN: Gain 1 Slash Power Up
   PL: Zyskuje 1 Wzrost Mocy Cięcia

21. [AI · simpleDesc] [Laceration] 위력 4, [Laceration] 횟수 4 추가로 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9714].simpleDesc[abilityID=97141].simpleDesc ; dataList[id=9717].simpleDesc[abilityID=97171].simpleDesc
   EN: Inflict additional 4 [Laceration] Potency and +4 [Laceration] Count
   PL: Nakłada dodatkowo 4 Moc [Laceration] i +4 Licznika [Laceration]

22. [AI · simpleDesc] [Laceration] 횟수 2 추가로 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9714].simpleDesc[abilityID=9714].simpleDesc
   EN: Inflict additional 2 [Laceration] Count
   PL: Nakłada dodatkowo +2 Licznika [Laceration]

23. [AI · simpleDesc] ([Breath] 위력/2)만큼 추가 오만 피해
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9715].simpleDesc[abilityID=97151].simpleDesc
   EN: Deal an additional ([Breath] Potency/2) Pride damage.
   PL: Zadaje dodatkowe obrażenia Pychy równe (Moc [Breath]/2)

24. [AI · simpleDesc] ([Breath] 위력/3)만큼 추가 오만 피해
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9715].simpleDesc[abilityID=9715].simpleDesc
   EN: Deal an additional ([Breath] Potency/3) Pride damage.
   PL: Zadaje dodatkowe obrażenia Pychy równe (Moc [Breath]/3)

25. [AI · simpleDesc] 참격 내성 +0.3
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9716].simpleDesc[abilityID=9716].simpleDesc
   EN: Slash Resistance +0.3
   PL: Odporność na Cięcie +0.3

26. [AI · simpleDesc] 참격 위력 증가 2 얻음, 가하는 참격 피해량 +35%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9717].simpleDesc[abilityID=9717].simpleDesc ; dataList[id=9718].simpleDesc[abilityID=9718].simpleDesc
   EN: Gain 2 Slash Power Up and deal +35% more Slash Damage
   PL: Zyskuje 2 Wzrost Mocy Cięcia i zadaje +35% obrażeń Cięcia

27. [AI · simpleDesc] [Breath] 위력만큼 추가 오만 피해
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9718].simpleDesc[abilityID=97181].simpleDesc
   EN: Deal additional Pride damage equal to [Breath] Potency on self
   PL: Zadaje dodatkowe obrażenia Pychy w wysokości posiadanej Mocy [Breath]

28. [AI · simpleDesc] 치명타 발동 확률 100%로 고정
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9719].simpleDesc[abilityID=97191].simpleDesc
   EN: Fix Critical rate to 100%
   PL: Szansa na Krytykę wynosi 100%

29. [AI · simpleDesc] 치명타로 가하는 피해량이 1.5배 증가
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9719].simpleDesc[abilityID=97192].simpleDesc
   EN: Deal 1.5 times more damage on Crit
   PL: Zadaje 1.5 razy więcej obrażeń przy Krytyce

30. [AI · simpleDesc] 가하는 참격 피해량 +50%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9719].simpleDesc[abilityID=9719].simpleDesc ; dataList[id=9720].simpleDesc[abilityID=9720].simpleDesc
   EN: Deal +50% Slash Damage
   PL: Zadaje +50% obrażeń Cięcia

31. [AI · simpleDesc] 스킬 1 코인 위력 증가
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9720].simpleDesc[abilityID=97201].simpleDesc
   EN: Skill 1 Coin Power Up
   PL: Umiejętność 1 zyskuje Moc Monet

32. [AI · simpleDesc] '육참' 스킬 합 최종 위력 -24,'골단' 스킬의 가하는 피해량 +50%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9720].simpleDesc[abilityID=97202].simpleDesc
   EN: 'Yield My Flesh' Skill Final Clash Power -24; 'To Claim Your Bones' deals +50% damage
   PL: Umiejętność „Oddam Ciało” zyskuje Moc Końcową Starcia -24, „Łamanie Kości” zadaje +50% obrażeń

33. [AI · simpleDesc] 다음 턴에 [Vibration] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9721].simpleDesc[abilityID=97211].simpleDesc
   EN: Inflict +2 [Vibration] Count next turn
   PL: Nakłada w następnej turze +2 Licznika [Vibration]

34. [AI · simpleDesc] 가하는 피해량 +10%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9721].simpleDesc[abilityID=9721].simpleDesc
   EN: Deal +10% damage
   PL: Zadaje +10% obrażeń

35. [AI · simpleDesc] 다음 턴에 [Vibration] 위력 3, [Vibration] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9722].simpleDesc[abilityID=97221].simpleDesc
   EN: Inflict 3 [Vibration] Potency and +2 [Vibration] Count next turn
   PL: Nakłada w następnej turze 3 Moc [Vibration] i +2 Licznika [Vibration]

36. [AI · simpleDesc] 합 위력 +1
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9722].simpleDesc[abilityID=9722].simpleDesc
   EN: Clash Power +1
   PL: Moc Starcia +1

37. [AI · simpleDesc] 가하는 피해량 +(5 + [[Binding] 수치x2.5])%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9723].simpleDesc[abilityID=97231].simpleDesc
   EN: Deal +(5 + (2.5 x [Binding] value)) more damage
   PL: Zadaje +(5 + (2.5 x wartość [Binding]))% obrażeń

38. [AI · simpleDesc] 다음 턴에 [Binding] 1 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9723].simpleDesc[abilityID=9723].simpleDesc
   EN: Apply 1 [Binding] next turn
   PL: Nakłada 1 [Binding] w następnej turze

39. [AI · simpleDesc] 가하는 피해량 +10%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9724].simpleDesc[abilityID=97241].simpleDesc
   EN: Deal +10% damage
   PL: Zadaje +10% obrażeń.

40. [AI · simpleDesc] (9-현재 속도)만큼 [Vibration] 위력 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9724].simpleDesc[abilityID=9724].simpleDesc
   EN: Inflict (9 - current Speed) [Vibration] Potency
   PL: Nakłada Moc [Vibration] równą (9-bieżąca Szybkość)

41. [AI · simpleDesc] 받는 피해량 -10%.
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9725].simpleDesc[abilityID=97251].simpleDesc
   EN: Damage Taken -10%.
   PL: Otrzymuje -10% obrażeń.

42. [AI · simpleDesc] (9-현재 속도)만큼 [Vibration] 위력과 그 수치의 절반만큼 [Vibration] 횟수 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9725].simpleDesc[abilityID=9725].simpleDesc
   EN: Inflict (9 - current Speed) [Vibration] Potency (min. 3) and (9 - current Speed)/2 [Vibration] Count
   PL: Nakłada (9-bieżąca Szybkość) Moc [Vibration] i połowę tej wartości Licznika [Vibration]

43. [AI · simpleDesc] [Vibration] 위력 3, [Vibration] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9726].simpleDesc[abilityID=97261].simpleDesc
   EN: Inflict 3 [Vibration] Potency and +3 [Vibration] Count
   PL: Nakłada 3 Moc [Vibration] i +3 Licznika [Vibration]

44. [AI · simpleDesc] 합 위력+2, 가하는 피해량 +20%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9726].simpleDesc[abilityID=97262].simpleDesc
   EN: Clash Power +2, deal +20% damage
   PL: Moc Starcia +2, zadaje +20% obrażeń

45. [AI · simpleDesc] [Vibration] 위력 2, [Vibration] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9726].simpleDesc[abilityID=9726].simpleDesc
   EN: Inflict 2 [Vibration] Potency and +2 [Vibration] Count
   PL: Nakłada 2 Moc [Vibration] i +2 Licznika [Vibration]

46. [AI · simpleDesc] 다음 턴에 [Binding] 2, [ResultReduction] 1을 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9727].simpleDesc[abilityID=97271].simpleDesc
   EN: Inflict 2 [Binding] and 1 [ResultReduction] to the enemy next turn
   PL: Nakłada w następnej turze 2 [Binding] i 1 [ResultReduction] na wroga

47. [AI · simpleDesc] 가하는 피해량 +(5 + 속도 차이x2.5)%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9727].simpleDesc[abilityID=9727].simpleDesc
   EN: Deal +(5 + (2.5 x Speed difference))% damage
   PL: Zadaje +(5 + różnica Szybkości x 2.5)% obrażeń

48. [AI · simpleDesc] 변환되는 [Vibration] 위력과 [Vibration] 횟수 값이 1.5배로 적용
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9728].simpleDesc[abilityID=97281].simpleDesc
   EN: Multiply [Vibration] Potency and Count by 1.5 when triggering Amplitude Conversion
   PL: Przekształcana Moc [Vibration] i Licznik [Vibration] są mnożone x 1.5

49. [AI · simpleDesc] (12-현재 속도)만큼 [Vibration] 위력 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9728].simpleDesc[abilityID=97282].simpleDesc
   EN: Inflict (12 - current Speed) [Vibration] Potency
   PL: Nakłada (12-bieżąca Szybkość) Moc [Vibration]

50. [AI · simpleDesc] 스킬 3의 코인/기본 위력 증가, 피해량 +25%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9728].simpleDesc[abilityID=9728].simpleDesc ; dataList[id=9729].simpleDesc[abilityID=9729].simpleDesc ; dataList[id=9730].simpleDesc[abilityID=9730].simpleDesc ; dataList[id=9731].simpleDesc[abilityID=9731].simpleDesc
   EN: Skill 3 gains Coin/Base Power and deals +25% damage
   PL: Umiejętność 3 zyskuje Moc Monet/Moc Bazową i zadaje +25% obrażeń

51. [AI · simpleDesc] 가하는 피해량 +(대상이 보유한 [Vibration] 위력)%, 피해를 입힐 때마다 [DefenseDown] 2 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9729].simpleDesc[abilityID=97291].simpleDesc
   EN: Deal +([Vibration] Potency on target)% damage; inflict 2 [DefenseDown] every time the ally deals damage
   PL: Zadaje +(Moc [Vibration] celu)% obrażeń i nakłada 2 [DefenseDown] za każdym razem, gdy zadaje obrażenia

52. [AI · simpleDesc] (12-현재 속도)만큼 [Vibration] 위력과 그 수치의 절반만큼 [Vibration] 횟수 부여
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9729].simpleDesc[abilityID=97292].simpleDesc
   EN: Inflict (12 - current Speed) [Vibration] Potency (min. 3) and (9 - current Speed)/2 [Vibration] Count
   PL: Nakłada (12-bieżąca Szybkość) Moc [Vibration] i połowę tej wartości Licznika [Vibration]

53. [AI · simpleDesc] 스킬 3의 코인 위력 +2, 피해량 +(25 + 대상이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합)%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9730].simpleDesc[abilityID=97301].simpleDesc
   EN: Skill 3 gains Coin Power +2 and deal +(25 + (sum of [Vibration] Potency and Count on target))% damage.
   PL: Umiejętność 3 zyskuje Moc Monet +2 i zadaje +(25 + suma Mocy [Vibration] i Licznika [Vibration] celu)% obrażeń

54. [AI · simpleDesc] [Vibration] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9730].simpleDesc[abilityID=97302].simpleDesc
   EN: Gain +3 [Vibration] Count
   PL: Zyskuje +3 Licznika [Vibration]

55. [AI · simpleDesc] 합 위력 +2, 가하는 피해량 +(대상이 보유한 [Vibration] 위력)%
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9731].simpleDesc[abilityID=97311].simpleDesc
   EN: Clash Power +2 and deal +([Vibration] Potency on target)% damage
   PL: Zyskuje Moc Starcia +2 i zadaje +(Moc [Vibration] celu)% obrażeń

56. [AI · simpleDesc] [AttackUp] 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme.json :: dataList[id=9731].simpleDesc[abilityID=97312].simpleDesc
   EN: Gain [AttackUp]
   PL: Zyskuje [AttackUp]

57. [AI · simpleDesc] 모든 아군이 [DefenseUp]를 얻고, 공격 레벨 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19751].simpleDesc[abilityID=19751].simpleDesc ; dataList[id=29751].simpleDesc[abilityID=29751].simpleDesc ; dataList[id=9751].simpleDesc[abilityID=9751].simpleDesc
   EN: All allies gain [DefenseUp] and Offense Level
   PL: Wszyscy sojusznicy zyskują [DefenseUp] i Poziom Ataku

58. [AI · simpleDesc] 공격 적중시마다 [Zazen] 1 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19752].simpleDesc[abilityID=19752].simpleDesc ; dataList[id=9752].simpleDesc[abilityID=9752].simpleDesc
   EN: On Hit, gain 1 [Zazen]
   PL: Zyskuje 1 [Zazen] przy każdym trafieniu

59. [AI · simpleDesc] 턴에 따라 모든 아군의 공격 또는 방어가 강화됨
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19753].simpleDesc[abilityID=19753].simpleDesc ; dataList[id=29753].simpleDesc[abilityID=29753].simpleDesc ; dataList[id=9753].simpleDesc[abilityID=9753].simpleDesc
   EN: Enhance allies' attack or defense based on the turn number
   PL: Wzmacnia atak lub obronę sojuszników w zależności od numeru tury

60. [AI · simpleDesc] 현재 층에 비례하여 모든 아군의 최대 체력 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19754].simpleDesc[abilityID=19754].simpleDesc ; dataList[id=29754].simpleDesc[abilityID=29754].simpleDesc ; dataList[id=9754].simpleDesc[abilityID=9754].simpleDesc
   EN: All allies gain max HP based on the current Floor
   PL: Maks. HP wszystkich sojuszników rośnie wraz z bieżącym piętrem

61. [AI · simpleDesc] 타겟팅한 적의 공격 스킬에 비례하여 피해량 증가, 고정 피해를 줌
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19755].simpleDesc[abilityID=19755].simpleDesc ; dataList[id=29755].simpleDesc[abilityID=29755].simpleDesc ; dataList[id=9755].simpleDesc[abilityID=9755].simpleDesc
   EN: Deal more damage based on # of enemy Skills targeting this unit; deals fixed damage
   PL: Zadaje więcej obrażeń zależnie od liczby namierzających Umiejętności wroga oraz obrażenia stałe

62. [AI · simpleDesc] 사망할 정도의 피해를 받을 때 사망하지 않고, 이후 체력 회복
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19756].simpleDesc[abilityID=19756].simpleDesc ; dataList[id=29756].simpleDesc[abilityID=29756].simpleDesc ; dataList[id=9756].simpleDesc[abilityID=9756].simpleDesc
   EN: When taking mortal damage, defy death and heal HP
   PL: Nie umiera, gdy otrzymuje obrażenia śmiertelne, i odzyskuje HP

63. [AI · simpleDesc] 전투 시작 시, 피격 시 다음 턴에 [Paralysis] 1 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=19757].simpleDesc[abilityID=19757].simpleDesc
   EN: Combat Start: when hit, inflict 1 [Paralysis] next turn
   PL: Na początku walki, gdy zostanie trafiona, nakłada w następnej turze 1 [Paralysis]

64. [AI · simpleDesc] 색욕 위력 증가, 참격 위력 증가 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2080].simpleDesc[abilityID=20801].simpleDesc ; dataList[id=2081].simpleDesc[abilityID=2081].simpleDesc ; dataList[id=9782].simpleDesc[abilityID=97821].simpleDesc ; dataList[id=9783].simpleDesc[abilityID=9783].simpleDesc
   EN: Gain Lust Power Up and Slash Power Up
   PL: Zyskuje Wzrost Mocy Żądzy i Wzrost Mocy Cięcia

65. [AI · simpleDesc] 색욕 위력 증가 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2080].simpleDesc[abilityID=2080].simpleDesc ; dataList[id=9782].simpleDesc[abilityID=9782].simpleDesc
   EN: Gain Lust Power Up
   PL: Zyskuje Wzrost Mocy Żądzy

66. [AI · simpleDesc] 코인 위력, 출혈 부여량, 출혈 횟수 부여량, 피해량 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2081].simpleDesc[abilityID=20811].simpleDesc ; dataList[id=9783].simpleDesc[abilityID=97831].simpleDesc
   EN: Gain Coin Power, inflict more Bleed and Bleed Count, and deal more damage
   PL: Zyskuje Moc Monet, nakłada więcej Krwawienia i Licznika Krwawienia oraz zadaje więcej obrażeń

67. [AI · simpleDesc] 첫 흐트러짐 구간 무효, 체력이 일정 이하면 보호 얻음, 피해 받을 시 신속 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2081].simpleDesc[abilityID=20812].simpleDesc ; dataList[id=9783].simpleDesc[abilityID=97832].simpleDesc
   EN: Nullify the first Stagger Threshold; gain Protection at under certain HP; gain Haste after taking damage
   PL: Unieważnia pierwszy Próg Przełamania; zyskuje Ochronę przy HP poniżej progu; zyskuje Pośpiech po otrzymaniu obrażeń

68. [AI · simpleDesc] ([Breath] 위력/2)만큼 추가 오만 피해
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2082].simpleDesc[abilityID=20821].simpleDesc ; dataList[id=9784].simpleDesc[abilityID=97841].simpleDesc
   EN: Deal an additional ([Breath] Potency/2) Pride damage.
   PL: Zadaje dodatkowe obrażenia Pychy równe (Moc [Breath]/2)

69. [AI · simpleDesc] 참격 피해량 증가 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2082].simpleDesc[abilityID=20822].simpleDesc ; dataList[id=9784].simpleDesc[abilityID=97842].simpleDesc
   EN: Gain Slash DMG Up
   PL: Zyskuje Wzrost Obrażeń Cięcia

70. [AI · simpleDesc] 참격 위력 증가 얻음, 피해량 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=2082].simpleDesc[abilityID=2082].simpleDesc ; dataList[id=9784].simpleDesc[abilityID=9784].simpleDesc
   EN: Gain Slash Power Up and deal more damage
   PL: Zyskuje Wzrost Mocy Cięcia i zadaje więcej obrażeń

71. [AI · simpleDesc] 공격 적중시마다 [Zazen] 2 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=29752].simpleDesc[abilityID=29752].simpleDesc
   EN: On Hit, gain 2 [Zazen]
   PL: Zyskuje 2 [Zazen] przy każdym trafieniu

72. [AI · simpleDesc] 피격 시 다음 턴에 [Paralysis] 1 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9757].simpleDesc[abilityID=9757].simpleDesc
   EN: When hit, inflict 1 [Paralysis] next turn
   PL: Gdy zostanie trafiona, nakłada w następnej turze 1 [Paralysis]

73. [AI · simpleDesc] 대기 해제 시 정신력 회복, 합 위력 증가, E.G.O 자원 획득
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9758].simpleDesc[abilityID=9758].simpleDesc
   EN: Heal SP, gain Clash Power Up, and E.G.O resources when substituting in
   PL: Po wejściu z rezerwy odzyskuje Poczytalność, zyskuje Wzrost Mocy Starcia i zasoby E.G.O

74. [AI · simpleDesc] 스킬, 코인 효과로 얻는 [Vibration] 횟수 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9759].simpleDesc[abilityID=9759].simpleDesc ; dataList[id=9761].simpleDesc[abilityID=9761].simpleDesc
   EN: Gain more [Vibration] Count with Skill or Coin effects
   PL: Zyskuje więcej Licznika [Vibration] z efektów Umiejętności i monet

75. [AI · simpleDesc] [AttackDown] 또는 [DefenseDown] 1 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9760].simpleDesc[abilityID=97601].simpleDesc ; dataList[id=9760].simpleDesc[abilityID=9760].simpleDesc ; dataList[id=9761].simpleDesc[abilityID=97611].simpleDesc ; dataList[id=9761].simpleDesc[abilityID=97612].simpleDesc
   EN: Inflict 1 [AttackDown] or 1 [DefenseDown]
   PL: Nakłada 1 [AttackDown] lub 1 [DefenseDown]

76. [AI · simpleDesc] 무작위 버프 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9762].simpleDesc[abilityID=97621].simpleDesc ; dataList[id=9764].simpleDesc[abilityID=97641].simpleDesc
   EN: Gain a random buff
   PL: Zyskuje losowy buff

77. [AI · simpleDesc] 무작위 디버프 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9762].simpleDesc[abilityID=9762].simpleDesc ; dataList[id=9764].simpleDesc[abilityID=9764].simpleDesc
   EN: Inflict a random debuff
   PL: Nakłada losowy debuff

78. [AI · simpleDesc] 무작위 속성 취약 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9763].simpleDesc[abilityID=97631].simpleDesc
   EN: Inflict 'Fragility' against a random Affinity
   PL: Nakłada Wrażliwość na losowy Atrybut

79. [AI · simpleDesc] 무작위 속성 피해량 증가 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9763].simpleDesc[abilityID=9763].simpleDesc ; dataList[id=9764].simpleDesc[abilityID=97642].simpleDesc
   EN: Gain a random Affinity DMG Up effect
   PL: Zyskuje losowy Wzrost Obrażeń Atrybutu

80. [AI · simpleDesc] 무작위 버프 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9765].simpleDesc[abilityID=97651].simpleDesc
   EN: Apply a random buff
   PL: Nakłada losowy buff

81. [AI · simpleDesc] [Breath], [Protection] 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9765].simpleDesc[abilityID=97652].simpleDesc
   EN: Apply [Breath] and [Protection]
   PL: Nakłada [Breath] i [Protection]

82. [AI · simpleDesc] 정신력 최대 회복
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9765].simpleDesc[abilityID=97654].simpleDesc
   EN: Fully heal SP
   PL: Odzyskuje całą Poczytalność

83. [AI · simpleDesc] [Paralysis] 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9765].simpleDesc[abilityID=97655].simpleDesc
   EN: Gain [Paralysis]
   PL: Zyskuje [Paralysis]

84. [AI · simpleDesc] 호흡 위력 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9765].simpleDesc[abilityID=9765].simpleDesc
   EN: Gain Poise Potency
   PL: Zyskuje Moc Oddechu

85. [AI · simpleDesc] [RequestedTarget] 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9766].simpleDesc[abilityID=9766].simpleDesc
   EN: Inflict [RequestedTarget]
   PL: Nakłada [RequestedTarget]

86. [AI · simpleDesc] [Breath] 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9767].simpleDesc[abilityID=97671].simpleDesc
   EN: Gain [Breath]
   PL: Zyskuje [Breath]

87. [AI · simpleDesc] 관통 스킬의 피해량이 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9767].simpleDesc[abilityID=97672].simpleDesc
   EN: Pierce Skills deal more damage
   PL: Umiejętności Kłucia zadają więcej obrażeń

88. [AI · simpleDesc] [Enhancement], [Vulnerable] 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9767].simpleDesc[abilityID=9767].simpleDesc
   EN: Gain [Enhancement] and [Vulnerable]
   PL: Zyskuje [Enhancement] i [Vulnerable]

89. [AI · simpleDesc] [Enhancement], [Endurance] 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9769].simpleDesc[abilityID=97691].simpleDesc
   EN: Gain [Enhancement] and [Endurance]
   PL: Zyskuje [Enhancement] i [Endurance]

90. [AI · simpleDesc] [Enhancement], [AttackDmgUp] 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9769].simpleDesc[abilityID=9769].simpleDesc
   EN: Gain [Enhancement] and [AttackDmgUp]
   PL: Zyskuje [Enhancement] i [AttackDmgUp]

91. [AI · simpleDesc] 처음으로 적중하는 코인의 피해량이 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9770].simpleDesc[abilityID=97701].simpleDesc
   EN: Deal more damage with the first Coin that hits
   PL: Zadaje więcej obrażeń pierwszą trafiającą monetą

92. [AI · simpleDesc] [DefenseUp], [Endurance] 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9770].simpleDesc[abilityID=9770].simpleDesc
   EN: Gain [DefenseUp] and [Endurance]
   PL: Zyskuje [DefenseUp] i [Endurance]

93. [AI · simpleDesc] 3스킬의 피해량이 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9771].simpleDesc[abilityID=97711].simpleDesc
   EN: Skill 3 deals more damage
   PL: Umiejętność 3 zadaje więcej obrażeń

94. [AI · simpleDesc] [Breath] 위력, 횟수 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9771].simpleDesc[abilityID=97712].simpleDesc
   EN: Gain [Breath] Potency and Count
   PL: Zyskuje Moc i Licznik [Breath]

95. [AI · simpleDesc] [Enhancement] 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9771].simpleDesc[abilityID=9771].simpleDesc
   EN: Gain [Enhancement]
   PL: Zyskuje [Enhancement]

96. [AI · simpleDesc] [Conbustion] 횟수 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9772].simpleDesc[abilityID=97721].simpleDesc
   EN: Inflict [Combustion] Count
   PL: Zwiększa Licznik [Conbustion]

97. [AI · simpleDesc] [Conbustion] 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9772].simpleDesc[abilityID=9772].simpleDesc
   EN: Inflict [Combustion]
   PL: Nakłada [Conbustion]

98. [AI · simpleDesc] [Burst] 횟수 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9773].simpleDesc[abilityID=97731].simpleDesc ; dataList[id=9773].simpleDesc[abilityID=9773].simpleDesc ; dataList[id=9775].simpleDesc[abilityID=9775].simpleDesc ; dataList[id=9777].simpleDesc[abilityID=97771].simpleDesc
   EN: Inflict [Burst] Count
   PL: Zwiększa Licznik [Burst]

99. [AI · simpleDesc] [AttackUp] 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9774].simpleDesc[abilityID=97741].simpleDesc
   EN: Gain [AttackUp]
   PL: Zyskuje [AttackUp]

100. [AI · simpleDesc] [DefenseDown] 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9774].simpleDesc[abilityID=9774].simpleDesc
   EN: Inflict [DefenseDown]
   PL: Nakłada [DefenseDown]

101. [AI · simpleDesc] 합 위력, 피해량 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9775].simpleDesc[abilityID=97751].simpleDesc
   EN: Gain Clash Power and deal more damage
   PL: Zyskuje Moc Starcia i zadaje więcej obrażeń

102. [AI · simpleDesc] [Combustion] 발동
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9776].simpleDesc[abilityID=97761].simpleDesc
   EN: Activate [Combustion]
   PL: Wywołuje [Combustion]

103. [AI · simpleDesc] [Combustion] 횟수 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9776].simpleDesc[abilityID=9776].simpleDesc
   EN: Inflict [Combustion] Count
   PL: Zwiększa Licznik [Combustion]

104. [AI · simpleDesc] [AttackDown] 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9777].simpleDesc[abilityID=9777].simpleDesc
   EN: Inflict [AttackDown]
   PL: Nakłada [AttackDown]

105. [AI · simpleDesc] 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9778].simpleDesc[abilityID=97781].simpleDesc ; dataList[id=9779].simpleDesc[abilityID=9779].simpleDesc
   EN: Gain Offense Level Up
   PL: Zyskuje Wzrost Poziomu Ataku

106. [AI · simpleDesc] 공격 레벨, 피해량 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9778].simpleDesc[abilityID=9778].simpleDesc ; dataList[id=9780].simpleDesc[abilityID=9780].simpleDesc
   EN: Gain Offense Level and deal more damage
   PL: Zyskuje Poziom Ataku i zadaje więcej obrażeń

107. [AI · simpleDesc] 공격 레벨 증가를 무작위로 나누어 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9780].simpleDesc[abilityID=97801].simpleDesc ; dataList[id=9780].simpleDesc[abilityID=97802].simpleDesc
   EN: Randomly apply Offense Level Up between allies
   PL: Losowo dzieli Wzrost Poziomu Ataku między sojuszników

108. [AI · simpleDesc] 코인 위력, 피해량 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9781].simpleDesc[abilityID=97811].simpleDesc
   EN: Gain Coin Power and deal more damage
   PL: Zyskuje Moc Monet i zadaje więcej obrażeń

109. [AI · simpleDesc] 보호 얻음, 정신력 회복
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9781].simpleDesc[abilityID=9781].simpleDesc
   EN: Gain Protection and heal SP
   PL: Zyskuje Ochronę i odzyskuje Poczytalność

110. [AI · simpleDesc] 참격 피해량 증가, 공격 레벨 증가, 방어 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9785].simpleDesc[abilityID=97851].simpleDesc
   EN: Gain Slash DMG Up, Offense Level Up, and Defense Level Up
   PL: Zyskuje Wzrost Obrażeń Cięcia, Wzrost Poziomu Ataku i Wzrost Poziomu Obrony

111. [AI · simpleDesc] 피해량 증가 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9785].simpleDesc[abilityID=97852].simpleDesc
   EN: Gain Damage Up
   PL: Zyskuje Wzrost Obrażeń

112. [AI · simpleDesc] 합 위력 증가. 중지 소속이면 코인 위력과 피해량도 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9786].simpleDesc[abilityID=9786].simpleDesc
   EN: Gain Clash Power. The Middle Identities gain Coin Power and deal more damage as well
   PL: Zyskuje Moc Starcia. Tożsamości Środkowego zyskują dodatkowo Moc Monet i zadają więcej obrażeń

113. [AI · simpleDesc] 파열 위력, 횟수 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9787].simpleDesc[abilityID=97871].simpleDesc
   EN: Inflict Rupture Potency and Count
   PL: Nakłada Moc Rozdarcia i Licznik Rozdarcia

114. [AI · simpleDesc] 파열 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9787].simpleDesc[abilityID=9787].simpleDesc ; dataList[id=9793].simpleDesc[abilityID=97931].simpleDesc ; dataList[id=9793].simpleDesc[abilityID=9793].simpleDesc
   EN: Inflict Rupture
   PL: Nakłada Rozdarcie

115. [AI · simpleDesc] 파열 또는 파열 횟수 부여
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9788].simpleDesc[abilityID=9788].simpleDesc
   EN: Inflict Rupture or Rupture Count
   PL: Nakłada Rozdarcie lub Licznik Rozdarcia

116. [AI · simpleDesc] 타격 피해량 증가. 중지 소속이면 공격 레벨 증가도 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9789].simpleDesc[abilityID=9789].simpleDesc
   EN: Deal more Blunt damage. The Middle Identities gain Offense Level Up as well
   PL: Zadaje więcej obrażeń Uderzenia. Tożsamości Środkowego zyskują dodatkowo Wzrost Poziomu Ataku

117. [AI · simpleDesc] 흑수 - 묘 부적으로 피해 줄 시, 추가 피해
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9790].simpleDesc[abilityID=97901].simpleDesc ; dataList[id=9793].simpleDesc[abilityID=97933].simpleDesc
   EN: Deal additional damage when dealing damage with Heishou - Mao Talisman
   PL: Zadaje dodatkowe obrażenia, gdy zadaje obrażenia Talizmanem Sfory Heishou - Mao

118. [AI · simpleDesc] 받는 피해량 감소
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9791].simpleDesc[abilityID=97912].simpleDesc
   EN: Take less damage
   PL: Otrzymuje mniej obrażeń

119. [AI · simpleDesc] 신속 얻음
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9791].simpleDesc[abilityID=9791].simpleDesc
   EN: Gain Haste
   PL: Zyskuje Pośpiech

120. [AI · simpleDesc] 타격 스킬 위력 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9792].simpleDesc[abilityID=97921].simpleDesc
   EN: Blunt Skill Power Up
   PL: Wzrost Mocy Umiejętności Obuchowych

121. [AI · simpleDesc] 속도 최솟값, 최댓값 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9792].simpleDesc[abilityID=97922].simpleDesc
   EN: Gain Min and Max Speed
   PL: Zyskuje minimalną i Maks. Szybkość

122. [AI · simpleDesc] 타격 피해량 증가. 중지 소속이면 공격 레벨도 증가
   źródło: EGOgift_MirrorDungeon-EventTheme_2.json :: dataList[id=9792].simpleDesc[abilityID=9792].simpleDesc
   EN: Deal more Blunt damage. The Middle Identities gain Offense Level Up as well
   PL: Zadaje więcej obrażeń Uderzenia. Tożsamości Środkowego zyskują dodatkowo Poziom Ataku

123. [AI · simpleDesc] 모든 적에게 [Binding] 2 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9403].simpleDesc[abilityID=94031].simpleDesc
   EN: Inflict 2 [Binding] on all enemies
   PL: Nakłada 2 [Binding] na wszystkich wrogów

124. [AI · simpleDesc] 모든 적에게 [Burst] 위력 2, [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9403].simpleDesc[abilityID=9403].simpleDesc
   EN: Inflict 2 [Burst] Potency and +2 [Burst] Count on all enemies
   PL: Nakłada 2 Moc [Burst] i 2 Licznika [Burst] na wszystkich wrogów

125. [AI · simpleDesc] [Muckworm] 3 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9404].simpleDesc[abilityID=94041].simpleDesc
   EN: Inflict 3 [Muckworm]
   PL: Nakłada 3 [Muckworm]

126. [AI · simpleDesc] [Muckworm] 2 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9404].simpleDesc[abilityID=9404].simpleDesc
   EN: Inflict 2 [Muckworm]
   PL: Nakłada 2 [Muckworm]

127. [AI · simpleDesc] [Protection] 1, [AttackDmgUp] 1, [ResultEnhancement] 1 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9407].simpleDesc[abilityID=94071].simpleDesc ; dataList[id=9408].simpleDesc[abilityID=94081].simpleDesc
   EN: Gain 1 [Protection], 1 [AttackDmgUp], and 1 [ResultEnhancement]
   PL: Zyskuje 1 [Protection], 1 [AttackDmgUp] i 1 [ResultEnhancement]

128. [AI · simpleDesc] [Vibration] 횟수 3을 획득
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9407].simpleDesc[abilityID=9407].simpleDesc
   EN: Gain +3 [Vibration] Count
   PL: Zyskuje 3 Licznika [Vibration]

129. [AI · simpleDesc] [Sinking] 횟수 3을 획득
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9408].simpleDesc[abilityID=9408].simpleDesc
   EN: Gain +3 [Sinking] Count
   PL: Zyskuje 3 Licznika [Sinking]

130. [AI · simpleDesc] 적에게 [Sinking] 위력 3 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9409].simpleDesc[abilityID=9409].simpleDesc
   EN: Inflict 3 [Sinking] against the enemy
   PL: Nakłada 3 Moc [Sinking] na wroga

131. [AI · simpleDesc] [Sinking] 상태인 적의 합 위력이 2만큼 감소
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9410].simpleDesc[abilityID=94101].simpleDesc
   EN: Enemies with [Sinking] lose 2 Clash Power
   PL: Wrogowie w stanie [Sinking] tracą 2 Moc Starcia

132. [AI · simpleDesc] 적 전체에게 [Sinking] 위력 4, [Sinking] 횟수 8 부여.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9410].simpleDesc[abilityID=9410].simpleDesc
   EN: Inflict 4 [Sinking] Potency and +8 [Sinking] Count against all enemies.
   PL: Nakłada 4 Moc [Sinking] i 8 Licznika [Sinking] na wszystkich wrogów.

133. [AI · simpleDesc] N사 광신도 소속일 경우, 턴 시작 시 광신 1 얻음.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9413].simpleDesc[abilityID=94131].simpleDesc
   EN: If the unit is an 'N Corp. Fanatic', gain 1 Fanatic at Turn Start.
   PL: Fanatyk Korporacji N: na początku tury zyskuje 1 Fanatyzmu.

134. [AI · simpleDesc] [NailPersonality] 1 ~ 2 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9413].simpleDesc[abilityID=9413].simpleDesc
   EN: Inflict 1~2 [NailPersonality]
   PL: Nakłada 1~2 [NailPersonality]

135. [AI · simpleDesc] 다음 턴에 [Binding] 2 얻고 합 위력 + 2
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9414].simpleDesc[abilityID=94141].simpleDesc
   EN: Gain 2 [Binding] and Clash Power +2 next turn
   PL: Zyskuje w następnej turze 2 [Binding] i Moc Starcia +2

136. [AI · simpleDesc] 다음 턴에 [Agility] 2, [Endurance] 2 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9414].simpleDesc[abilityID=9414].simpleDesc
   EN: Gain 2 [Agility] and 2 [Endurance] next turn
   PL: Zyskuje w następnej turze 2 [Agility] i 2 [Endurance]

137. [AI · simpleDesc] 입히는 피해량 +25%
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9415].simpleDesc[abilityID=94151].simpleDesc
   EN: Deal +25% damage
   PL: Zadaje +25% obrażeń

138. [AI · simpleDesc] 입히는 피해량 +15%
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9415].simpleDesc[abilityID=9415].simpleDesc
   EN: Deal +15% damage
   PL: Zadaje +15% obrażeń

139. [AI · simpleDesc] 피해량 +25%, 광신 1 얻음. 조건 만족 시 [AttackDmgUp] 3 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9416].simpleDesc[abilityID=94161].simpleDesc
   EN: Deal +25% damage and gain 1 Fanatic. If conditions are met, gain 3 [AttackDmgUp]
   PL: Zadaje +25% obrażeń i zyskuje 1 Fanatyzmu. Przy spełnionych warunkach zyskuje 3 [AttackDmgUp]

140. [AI · simpleDesc] 최종 위력 +2, 더하기 코인 위력 +1, 빼기 코인 위력 -1, 공격 스킬의 [NailPersonality] 부여량 +1
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9416].simpleDesc[abilityID=94162].simpleDesc
   EN: Final Power +2, Plus Coin Power +1, Minus Coin Power -1, Attack Skills inflict +1 more [NailPersonality]
   PL: Zyskuje Moc Końcową +2, Moc Monet Plus +1, Moc Monet Minus -1, Umiejętności ataku nakładają +1 [NailPersonality]

141. [AI · simpleDesc] 기본 스킬 피해량 +50%
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9416].simpleDesc[abilityID=94163].simpleDesc
   EN: Base Skills deal +50% damage
   PL: Podstawowe Umiejętności zadają +50% obrażeń

142. [AI · simpleDesc] 합 승리 시, [NailPersonality] 2 ~ 3 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9416].simpleDesc[abilityID=9416].simpleDesc
   EN: Clash Win: inflict 2~3 [NailPersonality]
   PL: Przy wygranej w starciu nakłada 2~3 [NailPersonality]

143. [AI · simpleDesc] 턴 시작 시, [Agility] 1, [SkillPowerUp] 1 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9419].simpleDesc[abilityID=9419].simpleDesc
   EN: Turn Start: gain 1 [Agility] and 1 [SkillPowerUp].
   PL: Na początku tury zyskuje 1 [Agility] i 1 [SkillPowerUp].

144. [AI · simpleDesc] 합 위력 +1
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9420].simpleDesc[abilityID=94201].simpleDesc ; dataList[id=9423].simpleDesc[abilityID=9423].simpleDesc
   EN: Clash Power +1
   PL: Moc Starcia +1

145. [AI · simpleDesc] [AttackUp]를 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9420].simpleDesc[abilityID=9420].simpleDesc
   EN: Gain [AttackUp]
   PL: Zyskuje [AttackUp]

146. [AI · simpleDesc] 다음 턴에 [AttackUp] 2 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9423].simpleDesc[abilityID=94231].simpleDesc
   EN: Gain 2 [AttackUp] next turn
   PL: Zyskuje w następnej turze 2 [AttackUp]

147. [AI · simpleDesc] 최종 위력 +1, 피해량 +25%.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9424].simpleDesc[abilityID=94241].simpleDesc
   EN: Final Power +1, deal +25% damage
   PL: Zyskuje Moc Końcową +1 i zadaje +25% obrażeń.

148. [AI · simpleDesc] 합에서 패배한 적에게는 [AttackDown] 3 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9424].simpleDesc[abilityID=94242].simpleDesc
   EN: Inflict 3 [AttackDown] against the enemy that lost the Clash
   PL: Nakłada 3 [AttackDown] na wroga, który przegrał starcie

149. [AI · simpleDesc] 합 승리 시, 대상 적에게 [Burst] 위력 5, [Burst] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9424].simpleDesc[abilityID=9424].simpleDesc
   EN: Clash Win: inflict 5 [Burst] Power and +3 [Burst] Count against the target
   PL: Przy wygranej w starciu nakłada 5 Moc [Burst] i 3 Licznika [Burst] na wroga

150. [AI · simpleDesc] 피쿼드호 소속 인격의 최대 속도값 +1.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9429].simpleDesc[abilityID=94291].simpleDesc
   EN: The Pequod Identities gain Max Speed +1.
   PL: Tożsamości Pequodu zyskują Maks. Szybkość +1.

151. [AI · simpleDesc] 다음 턴에 [Agility] 2, [AttackUp] 2, [AttackDmgUp] 2 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9429].simpleDesc[abilityID=9429].simpleDesc
   EN: Apply 2 [Agility], 2 [AttackUp], and 2 [AttackDmgUp] next turn
   PL: Nakłada w następnej turze 2 [Agility], 2 [AttackUp] i 2 [AttackDmgUp]

152. [AI · simpleDesc] 다음 턴에 [Agility] 2, [AttackUp] 3, [AttackDmgUp] 3 부여.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9430].simpleDesc[abilityID=94301].simpleDesc
   EN: Apply 2 [Agility], 3 [AttackUp], and 3 [AttackDmgUp] next turn.
   PL: Nakłada w następnej turze 2 [Agility], 3 [AttackUp] i 3 [AttackDmgUp].

153. [AI · simpleDesc] 스킬 위력 +2, 최대 속도값 +2.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9430].simpleDesc[abilityID=94302].simpleDesc
   EN: Skill Power +2, Max Speed +2.
   PL: Moc Umiejętności +2, Maks. Szybkość +2.

154. [AI · simpleDesc] 모든 아군이 [Breath] 5 얻고 [Breath] 횟수 5 증가.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9430].simpleDesc[abilityID=9430].simpleDesc
   EN: All allies gain 5 [Breath] and +5 [Breath] Count.
   PL: Wszyscy sojusznicy zyskują 5 [Breath] i +5 Licznika [Breath].

155. [AI · simpleDesc] 정신력을 회복하고 그 수치의 절반만큼 공격 레벨이 증가
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9433].simpleDesc[abilityID=94331].simpleDesc
   EN: Heal SP, and gain Offense Level equal to the amount of SP healed
   PL: Odzyskuje Poczytalność i zyskuje Poziom Ataku równy połowie tej wartości

156. [AI · simpleDesc] 다음 턴부터 5턴 동안 [Binding] 5를 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9433].simpleDesc[abilityID=9433].simpleDesc
   EN: Inflict 5 [Binding] for 5 turns starting next turn
   PL: Nakłada 5 [Binding] przez 5 tur od następnej tury

157. [AI · simpleDesc] 현재 체력 기준 66%에 새로운 흐트러짐 구간 추가
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9434].simpleDesc[abilityID=94331].simpleDesc
   EN: Create a new Stagger Threshold at 66% mark of the target's current HP
   PL: Dodaje nowy Próg Przełamania przy 66% bieżącego HP celu

158. [AI · simpleDesc] 흐트러진 대상은 보유한 진동 위력이 2배로 증가
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9434].simpleDesc[abilityID=94332].simpleDesc
   EN: [Vibration] Potency on the Staggered target increases by x2
   PL: Moc Wstrząsu przełamanego celu rośnie 2 razy

159. [AI · simpleDesc] 턴 시작 시 속박 5, 방어 레벨 감소 3을 부여.
   źródło: EGOgift_MirrorDungeon-StoryTheme.json :: dataList[id=9434].simpleDesc[abilityID=9433].simpleDesc
   EN: Turn Start: Gain 5 Bind and 3 Defense Level Down.
   PL: Na początku tury nakłada 5 Spętania i 3 Spadku Poziomu Obrony.

160. [AI · simpleDesc] 다음 턴에 도발치 6, 방어 레벨 증가 4 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19427].simpleDesc[abilityID=194271].simpleDesc ; dataList[id=29427].simpleDesc[abilityID=294271].simpleDesc
   EN: Gain +6 Aggro and 4 Defense Level Up next turn
   PL: Zyskuje w następnej turze Wartość Prowokacji 6 i Wzrost Poziomu Obrony 4

161. [AI · simpleDesc] 다음 턴에 공격 위력 증가 1 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19427].simpleDesc[abilityID=19427].simpleDesc ; dataList[id=29427].simpleDesc[abilityID=29427].simpleDesc ; dataList[id=9427].simpleDesc[abilityID=9427].simpleDesc
   EN: Gain 1 Attack Power Up next turn
   PL: Zyskuje 1 Wzrost Mocy Ataku w następnej turze

162. [AI · simpleDesc] 공격 레벨 증가, 체력 회복 증가 1 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19431].simpleDesc[abilityID=194311].simpleDesc ; dataList[id=19431].simpleDesc[abilityID=19431].simpleDesc ; dataList[id=29431].simpleDesc[abilityID=294311].simpleDesc ; dataList[id=29431].simpleDesc[abilityID=29431].simpleDesc ; dataList[id=9431].simpleDesc[abilityID=94311].simpleDesc ; dataList[id=9431].simpleDesc[abilityID=9431].simpleDesc
   EN: Gain 1 Offense Level Up & 1 HP Healing Boost
   PL: Zyskuje 1 Wzrost Poziomu Ataku i 1 Wzrost Leczenia HP

163. [AI · simpleDesc] 합 횟수에 비례하여 피해량 증가
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19431].simpleDesc[abilityID=194312].simpleDesc ; dataList[id=29431].simpleDesc[abilityID=294312].simpleDesc
   EN: Deal more damage based on number of Clashes
   PL: Zadaje więcej obrażeń w zależności od liczby Starć

164. [AI · simpleDesc] 대상의 흐트러짐 단계에 따라 피해량 증가
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19435].simpleDesc[abilityID=194351].simpleDesc ; dataList[id=29435].simpleDesc[abilityID=294351].simpleDesc ; dataList[id=9435].simpleDesc[abilityID=94351].simpleDesc
   EN: Deal more damage based on the target's Stagger LV
   PL: Zadaje więcej obrażeń w zależności od poziomu Przełamania celu

165. [AI · simpleDesc] 흐트러짐에서 회복한 적에게 속박 2 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19435].simpleDesc[abilityID=19435].simpleDesc
   EN: Inflict 2 Bind on the enemy that recovered from Stagger
   PL: Nakłada 2 Spętania na wroga, który doszedł do siebie z Przełamania

166. [AI · simpleDesc] 모든 적의 출혈 1회 발동 (출혈 횟수 1 감소)
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19440].simpleDesc[abilityID=1944051].simpleDesc ; dataList[id=9440].simpleDesc[abilityID=94401].simpleDesc
   EN: Activate Bleed once on all enemies (reduce their Bleed Count by 1)
   PL: Wywołuje Krwawienie na wszystkich wrogach raz (zmniejsza ich Licznik Krwawienia o 1)

167. [AI · simpleDesc] 증원되는 적에게 출혈 5, 출혈 횟수 3 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19440].simpleDesc[abilityID=194405].simpleDesc
   EN: Inflict 5 Bleed and +3 Bleed Count against backup enemies entering battle
   PL: Nakłada 5 Krwawień i 3 Licznika Krwawienia na wrogów z posiłkami

168. [AI · simpleDesc] 기본 스킬 코인 위력 +1
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=19440].simpleDesc[abilityID=94402].simpleDesc ; dataList[id=9440].simpleDesc[abilityID=94402].simpleDesc
   EN: Base Skill Coin Power +1
   PL: Moc Monet Podstawowych Umiejętności +1

169. [AI · simpleDesc] 흐트러짐에서 회복한 적에게 속박 3 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=29435].simpleDesc[abilityID=29435].simpleDesc
   EN: Inflict 3 Bind on the enemy that recovered from Stagger
   PL: Nakłada 3 Spętania na wroga, który doszedł do siebie z Przełamania

170. [AI · simpleDesc] 확률적으로 다음 턴에 [PenetrateResultUp] 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9428].simpleDesc[abilityID=94281].simpleDesc
   EN: Chance to gain [PenetrateResultUp] next turn
   PL: Szansa na zyskanie [PenetrateResultUp] w następnej turze

171. [AI · simpleDesc] 부정적인 효과의 수치가 1 증가
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9428].simpleDesc[abilityID=94282].simpleDesc
   EN: Inflict 1 more of the negative effect
   PL: Nakłada o 1 więcej wartości negatywnego efektu

172. [AI · simpleDesc] 호흡 1 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9428].simpleDesc[abilityID=9428].simpleDesc
   EN: Gain 1 Poise
   PL: Zyskuje 1 Oddechu

173. [AI · simpleDesc] 침잠 횟수가 가장 낮은 적 침잠 횟수 2 증가
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9432].simpleDesc[abilityID=94321].simpleDesc
   EN: The enemy with the least Sinking Count gains +2 Sinking Count
   PL: Zwiększa Licznik Zatonięcia o 2 wroga z najmniejszym Licznikiem Zatonięcia

174. [AI · simpleDesc] 다음 턴에 모든 적에게 침잠 위력, 횟수 4 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9432].simpleDesc[abilityID=9432].simpleDesc
   EN: Inflict 4 Sinking Potency and Count against all enemies
   PL: Nakłada w następnej turze 4 Moc Zatonięcia i 4 Licznika Zatonięcia na wszystkich wrogów

175. [AI · simpleDesc] 흐트러짐에서 회복한 적에게 속박 1 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9435].simpleDesc[abilityID=9435].simpleDesc
   EN: Inflict 1 Bind on the enemy that recovered from Stagger
   PL: Nakłada 1 Spętania na wroga, który doszedł do siebie z Przełamania

176. [AI · simpleDesc] 대상의 침잠에 비례해 우울 피해
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9436].simpleDesc[abilityID=94361].simpleDesc ; dataList[id=9436].simpleDesc[abilityID=9436].simpleDesc
   EN: Deal Gloom damage based on Sinking on the target
   PL: Zadaje obrażenia Przygnębienia w zależności od Zatonięcia celu

177. [AI · simpleDesc] 호흡 위력, 횟수 1 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9437].simpleDesc[abilityID=9437].simpleDesc
   EN: Gain 1 Poise Potency and Count
   PL: Zyskuje 1 Moc Oddechu i Licznik Oddechu

178. [AI · simpleDesc] 다음 턴에 무작위 아군 공격 레벨 증가 2 얻음
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9438].simpleDesc[abilityID=9438#2].simpleDesc
   EN: A random ally gains 2 Offense Level Up next turn
   PL: Losowy sojusznik zyskuje w następnej turze 2 Wzrostu Poziomu Ataku

179. [AI · simpleDesc] 정신력 3 회복
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9438].simpleDesc[abilityID=9438].simpleDesc
   EN: Heal 3 SP
   PL: Odzyskuje 3 Poczytalności

180. [AI · simpleDesc] 무작위 E.G.O 자원 1개 획득
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9439].simpleDesc[abilityID=9439].simpleDesc
   EN: Gain 1 random E.G.O resource
   PL: Zyskuje 1 losowy zasób E.G.O

181. [AI · simpleDesc] 증원되는 적에게 출혈 3, 출혈 횟수 3 부여
   źródło: EGOgift_MirrorDungeon-StoryTheme_2.json :: dataList[id=9440].simpleDesc[abilityID=9440].simpleDesc
   EN: Inflict 3 Bleed and +3 Bleed Count against backup enemies entering battle
   PL: Nakłada 3 Krwawienia i 3 Licznika Krwawienia na wrogów z posiłkami

182. [AI · simpleDesc] 스킬 최종 위력 감소 후 적중 시 방어 레벨 감소 부여
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=19817].simpleDesc[abilityID=19817].simpleDesc ; dataList[id=29817].simpleDesc[abilityID=29817].simpleDesc ; dataList[id=9817].simpleDesc[abilityID=9817].simpleDesc
   EN: Reduce target's Final Power; On Hit, inflict Defense Level Down
   PL: Obniża Moc Końcową celu; przy trafieniu nakłada Spadek Poziomu Obrony

183. [AI · simpleDesc] 물리 내성 중 가장 낮은 값 증가
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=19818].simpleDesc[abilityID=19818].simpleDesc ; dataList[id=29818].simpleDesc[abilityID=29818].simpleDesc ; dataList[id=9818].simpleDesc[abilityID=9818].simpleDesc
   EN: Raise the lowest Attack Type Resistance
   PL: Podnosi najniższą Odporność na Typy Ataku

184. [AI · simpleDesc] 공격 위력 증가 얻음
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9205].simpleDesc[abilityID=92051].simpleDesc
   EN: Gain Attack Power Up
   PL: Zyskuje Wzrost Mocy Ataku

185. [AI · simpleDesc] 혈찬 생성
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9205].simpleDesc[abilityID=9205].simpleDesc
   EN: Increase Bloodfeast
   PL: Wytwarza Krwawą Ucztę

186. [AI · simpleDesc] 합 위력 또는 피해량 증가
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9206].simpleDesc[abilityID=92061].simpleDesc
   EN: Gain Clash Power or deal more damage
   PL: Zyskuje Moc Starcia lub zadaje więcej obrażeń

187. [AI · simpleDesc] 비상용 역장 배터리 얻음
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9840].simpleDesc[abilityID=9840].simpleDesc ; dataList[id=9841].simpleDesc[abilityID=9841].simpleDesc
   EN: Gain Emergency Barrier Battery
   PL: Zyskuje Awaryjną Baterię Bariery

188. [AI · simpleDesc] 충전을 소모하는 스킬의 피해량 증가
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].simpleDesc[abilityID=98411].simpleDesc
   EN: Skills that consume Charge Count deal more damage
   PL: Umiejętności zużywające Ładowanie zadają więcej obrażeń

189. [AI · simpleDesc] 스킬 1의 합 위력, 피해량 증가하고 충전 횟수, 충전 역장 얻음
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].simpleDesc[abilityID=98412].simpleDesc
   EN: Skill 1 gains Clash Power and deals more damage; gain Charge Count and Charge Barrier
   PL: Umiejętność 1 zyskuje Moc Starcia i zadaje więcej obrażeń; zyskuje Licznik Ładowania i Bariery Ładunku

190. [AI · simpleDesc] 체력 회복 감소 부여
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].simpleDesc[abilityID=98413].simpleDesc
   EN: Inflict HP Healing Down
   PL: Nakłada Spadek Leczenia HP

191. [AI · simpleDesc] 충전 역장 얻음
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].simpleDesc[abilityID=98414].simpleDesc
   EN: Gain Charge Barrier
   PL: Zyskuje Bariery Ładunku

192. [AI · simpleDesc] 스킬 2의 합 위력, 피해량 증가
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].simpleDesc[abilityID=98415].simpleDesc
   EN: Skill 2 gains Clash Power and deals more damage
   PL: Umiejętność 2 zyskuje Moc Starcia i zadaje więcej obrażeń

193. [AI · simpleDesc] 스킬 3의 피해량 증가
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].simpleDesc[abilityID=98416].simpleDesc
   EN: Skill 3 deals more damage
   PL: Umiejętność 3 zadaje więcej obrażeń

194. [AI · simpleDesc] 더하기 코인 위력 강화 부여
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].simpleDesc[abilityID=98417].simpleDesc
   EN: Apply Plus Coin Boost
   PL: Nakłada Wzmocnienie Monet Plus

195. [AI · simpleDesc] 부하 얻음
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9841].simpleDesc[abilityID=98418].simpleDesc
   EN: Gain Load
   PL: Zyskuje Obciążenie

196. [AI · simpleDesc] 출혈 피해량 감소
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9842].simpleDesc[abilityID=98421].simpleDesc
   EN: Take less Bleed damage
   PL: Otrzymuje mniej obrażeń Krwawienia

197. [AI · simpleDesc] 출혈 피해량 증가
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9842].simpleDesc[abilityID=98422].simpleDesc
   EN: Deal more Bleed damage
   PL: Zadaje więcej obrażeń Krwawienia

198. [AI · simpleDesc] 혈찬 생성하고 출혈, 출혈 횟수 부여
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9842].simpleDesc[abilityID=9842].simpleDesc
   EN: Increase Bloodfeast and inflict Bleed & Bleed Count
   PL: Wytwarza Krwawą Ucztę i nakłada Krwawienie oraz Licznik Krwawienia

199. [AI · simpleDesc] 주조된 경혈 얻음
   źródło: EGOgift_MirrorDungeon-mowe-re.json :: dataList[id=9843].simpleDesc[abilityID=9843].simpleDesc
   EN: Gain Hardblood Cast
   PL: Zyskuje Odlew Twardej Krwi

200. [AI · simpleDesc] 다음 턴에 신속 +1
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9732].simpleDesc[abilityID=9732].simpleDesc
   EN: Gain 1 Haste next turn
   PL: Zyskuje +1 Pośpiechu w następnej turze

201. [AI · simpleDesc] E.G.O 체력 회복 효과 증가
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9733].simpleDesc[abilityID=97331].simpleDesc
   EN: Enhance E.G.O HP Heal effects
   PL: Wzmacnia efekt Leczenia HP Umiejętności E.G.O

202. [AI · simpleDesc] 다음 턴 시작 시, 체력 회복
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9733].simpleDesc[abilityID=9733].simpleDesc
   EN: Heal HP at the next Turn Start
   PL: Odzyskuje HP na początku następnej tury

203. [AI · simpleDesc] 스킬 1 합 위력과 피해량 증가
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9734].simpleDesc[abilityID=97341].simpleDesc
   EN: Skill 1 gains Clash Power and deals more damage
   PL: Umiejętność 1 zyskuje Moc Starcia i zadaje więcej obrażeń

204. [AI · simpleDesc] 체력 회복 감소 2 부여
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9734].simpleDesc[abilityID=97342].simpleDesc
   EN: Inflict 2 HP Healing Down
   PL: Nakłada 2 Spadku Leczenia HP

205. [AI · simpleDesc] 스킬 1 합 위력, 피해량 증가
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9734].simpleDesc[abilityID=9734].simpleDesc
   EN: Skill 1 gains Clash Power and deals more damage
   PL: Umiejętność 1 zyskuje Moc Starcia i zadaje więcej obrażeń

206. [AI · simpleDesc] 충전 역장 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9735].simpleDesc[abilityID=97351].simpleDesc
   EN: Gain Charge Barrier
   PL: Zyskuje Bariery Ładunku

207. [AI · simpleDesc] 스킬 1 합 위력과 충전 횟수 증가, 충전 역장 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9735].simpleDesc[abilityID=9735].simpleDesc
   EN: Skill 1 gains Clash Power, Charge Count, and Charge Barrier
   PL: Umiejętność 1 zyskuje Moc Starcia i Licznik Ładowania oraz Bariery Ładunku

208. [AI · simpleDesc] 신속 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9736].simpleDesc[abilityID=97361].simpleDesc
   EN: Gain Haste
   PL: Zyskuje Pośpiech

209. [AI · simpleDesc] 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9736].simpleDesc[abilityID=97362].simpleDesc
   EN: Gain Offense Level Up
   PL: Zyskuje Wzrost Poziomu Ataku

210. [AI · simpleDesc] 이전 턴 동안 잃은 체력 비례로 회복
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9737].simpleDesc[abilityID=97371].simpleDesc
   EN: Heal HP based on HP lost last turn
   PL: Odzyskuje HP proporcjonalnie do HP straconego w poprzedniej turze

211. [AI · simpleDesc] 충전 횟수 추가로 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9738].simpleDesc[abilityID=97381].simpleDesc
   EN: Gain more Charge Count
   PL: Zyskuje dodatkowo Licznika Ładowania

212. [AI · simpleDesc] 신속과 충전 횟수 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9738].simpleDesc[abilityID=9738].simpleDesc
   EN: Gain Haste and Charge Count
   PL: Zyskuje Pośpiech i Licznik Ładowania

213. [AI · simpleDesc] 자신의 출혈 위력 절반으로 감소, 체력 회복
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9739].simpleDesc[abilityID=9739].simpleDesc
   EN: Halve Bleed Potency on self, heal HP
   PL: Zmniejsza Moc Krwawienia o połowę i odzyskuje HP

214. [AI · simpleDesc] 다음 턴에 신속과 피해량 증가 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9740].simpleDesc[abilityID=97401].simpleDesc
   EN: Gain Haste and Damage Up next turn
   PL: Zyskuje Pośpiech i Wzrost Obrażeń w następnej turze

215. [AI · simpleDesc] 코인 위력 증가
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9740].simpleDesc[abilityID=97402].simpleDesc
   EN: Gain Coin Power
   PL: Zyskuje Moc Monet

216. [AI · simpleDesc] 코인/기본 위력과 피해량 증가
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9740].simpleDesc[abilityID=9740].simpleDesc ; dataList[id=9741].simpleDesc[abilityID=9741].simpleDesc ; dataList[id=9742].simpleDesc[abilityID=9742].simpleDesc ; dataList[id=9743].simpleDesc[abilityID=9743].simpleDesc
   EN: Gain Coin/Base Power and deal more damage
   PL: Zyskuje Moc Monet/Moc Bazową i zadaje więcej obrażeń

217. [AI · simpleDesc] 합 위력 증가, 합 승리 시 충전 횟수 증가, 합 패배 시 충전 횟수 감소
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9741].simpleDesc[abilityID=97411].simpleDesc
   EN: Gain Clash Power; gain Charge Count upon Clash Win, lose Charge Count upon Clash Lose
   PL: Zyskuje Moc Starcia; zyskuje Licznik Ładowania przy wygranej w starciu, traci przy przegranej

218. [AI · simpleDesc] 질투 취약 부여
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9741].simpleDesc[abilityID=97412].simpleDesc
   EN: Inflict Envy Fragility
   PL: Nakłada Wrażliwość Żądzy

219. [AI · simpleDesc] 합 위력 증가, 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9742].simpleDesc[abilityID=97421].simpleDesc
   EN: Gain Clash Power and Offense Level Up
   PL: Zyskuje Moc Starcia i Wzrost Poziomu Ataku

220. [AI · simpleDesc] 사망 직전에 충전 횟수를 소모하여 즉시 회복, 보호 얻음
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9742].simpleDesc[abilityID=97422].simpleDesc
   EN: Immediately before death, consume Charge Count to instantly heal and gain Protection
   PL: Tuż przed śmiercią zużywa Licznik Ładowania, by natychmiast odzyskać HP i Ochronę

221. [AI · simpleDesc] 충전 횟수를 추가로 소모하여 추가 피해
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9743].simpleDesc[abilityID=97431].simpleDesc
   EN: Spend additional Charge Count to deal bonus damage
   PL: Zużywa dodatkowo Licznik Ładowania, by zadać dodatkowe obrażenia

222. [AI · simpleDesc] 충전 횟수 최대치 +5
   źródło: EGOgift_MirrorDungeon-mowe.json :: dataList[id=9743].simpleDesc[abilityID=97432].simpleDesc
   EN: Max Charge Count +5
   PL: Maks. Licznik Ładowania +5

223. [AI · simpleDesc] 제일 적게 보유한 E.G.O 자원 획득
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2027].simpleDesc[abilityID=20271].simpleDesc
   EN: Gain the least-owned E.G.O resources
   PL: Zyskuje najmniej posiadane zasoby E.G.O

224. [AI · simpleDesc] 무작위 E.G.O 자원 획득
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2027].simpleDesc[abilityID=2027].simpleDesc
   EN: Gain random E.G.O resources
   PL: Zyskuje losowe zasoby E.G.O

225. [AI · simpleDesc] 참격 위력 증가 2 얻음
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2028].simpleDesc[abilityID=20281].simpleDesc
   EN: Gain 2 Slash Power Up
   PL: Zyskuje 2 Wzrost Mocy Cięcia

226. [AI · simpleDesc] 참격 위력 증가 1 얻음
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2028].simpleDesc[abilityID=2028].simpleDesc
   EN: Gain 1 Slash Power Up
   PL: Zyskuje 1 Wzrost Mocy Cięcia

227. [AI · simpleDesc] [Laceration] 위력 4, [Laceration] 횟수 4 추가로 부여
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2029].simpleDesc[abilityID=20291].simpleDesc
   EN: Inflict additional 4 [Laceration] Potency and +4 [Laceration] Count
   PL: Nakłada dodatkowo 4 Moc [Laceration] i +4 Licznika [Laceration]

228. [AI · simpleDesc] [Laceration] 횟수 2 추가로 부여
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2029].simpleDesc[abilityID=2029].simpleDesc
   EN: Inflict additional 2 [Laceration] Count
   PL: Nakłada dodatkowo +2 Licznika [Laceration]

229. [AI · simpleDesc] ([Breath] 위력/2)만큼 추가 오만 피해
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2030].simpleDesc[abilityID=20301].simpleDesc
   EN: Deal an additional ([Breath] Potency/2) Pride damage.
   PL: Zadaje dodatkowe obrażenia Pychy równe (Moc [Breath]/2)

230. [AI · simpleDesc] ([Breath] 위력/3)만큼 추가 오만 피해
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2030].simpleDesc[abilityID=2030].simpleDesc
   EN: Deal an additional ([Breath] Potency/3) Pride damage.
   PL: Zadaje dodatkowe obrażenia Pychy równe (Moc [Breath]/3)

231. [AI · simpleDesc] 참격 내성 +0.3
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2031].simpleDesc[abilityID=2031].simpleDesc
   EN: Slash Resistance +0.3
   PL: Odporność na Cięcie +0.3

232. [AI · simpleDesc] 출혈 위력 4, 츨혈 횟수 4 추가로 부여
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2032].simpleDesc[abilityID=20321].simpleDesc
   EN: Inflict additional 4 Bleed Potency and +4 Bleed Count
   PL: Nakłada dodatkowo 4 Moc Krwawienia i +4 Licznika Krwawienia

233. [AI · simpleDesc] 참격 위력 증가 2 얻음, 가하는 참격 피해량 +35%
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2032].simpleDesc[abilityID=2032].simpleDesc ; dataList[id=2033].simpleDesc[abilityID=2033].simpleDesc
   EN: Gain 2 Slash Power Up and deal +35% more Slash Damage
   PL: Zyskuje 2 Wzrost Mocy Cięcia i zadaje +35% obrażeń Cięcia

234. [AI · simpleDesc] 호흡 위력만큼 추가 오만 피해
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2033].simpleDesc[abilityID=20331].simpleDesc
   EN: Deal additional Pride damage equal to Poise Potency on self
   PL: Zadaje dodatkowe obrażenia Pychy w wysokości posiadanej Mocy Oddechu

235. [AI · simpleDesc] 치명타 발동 확률 100%로 고정
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2034].simpleDesc[abilityID=20341].simpleDesc
   EN: Fix Critical rate to 100%
   PL: Szansa na Krytykę wynosi 100%

236. [AI · simpleDesc] 치명타로 가하는 피해량이 1.5배 증가
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2034].simpleDesc[abilityID=20342].simpleDesc
   EN: Deal 1.5 times more damage on Crit
   PL: Zadaje 1.5 razy więcej obrażeń przy Krytyce

237. [AI · simpleDesc] 가하는 참격 피해량 +50%
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2034].simpleDesc[abilityID=2034].simpleDesc ; dataList[id=2035].simpleDesc[abilityID=2035].simpleDesc
   EN: Deal +50% Slash Damage
   PL: Zadaje +50% obrażeń Cięcia

238. [AI · simpleDesc] 스킬 1 코인 위력 증가
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2035].simpleDesc[abilityID=20351].simpleDesc
   EN: Skill 1 Coin Power Up
   PL: Umiejętność 1 zyskuje Moc Monet

239. [AI · simpleDesc] '육참' 스킬 합 최종 위력 -12,'골단' 스킬의 가하는 피해량 +50%
   źródło: EGOgift_MirrorDungeon-ycgd.json :: dataList[id=2035].simpleDesc[abilityID=20352].simpleDesc
   EN: 'Yield My Flesh' Skill Final Clash Power -12; 'To Claim Your Bones' deals +50% damage
   PL: Umiejętność „Oddam Ciało” zyskuje Moc Końcową Starcia -12, „Łamanie Kości” zadaje +50% obrażeń

240. [AI · simpleDesc] [Combustion] 위력 6 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19001].simpleDesc[abilityID=190011].simpleDesc
   EN: Randomly inflict 6 [Combustion] Potency
   PL: Losowo dzieli 6 Moc [Combustion] między wszystkich wrogów

241. [AI · simpleDesc] [Combustion] 위력 4 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19001].simpleDesc[abilityID=19001].simpleDesc
   EN: Randomly inflict 4 [Combustion] Potency
   PL: Losowo dzieli 4 Moc [Combustion] między wszystkich wrogów

242. [AI · simpleDesc] [Combustion] 위력 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19003].simpleDesc[abilityID=19003].simpleDesc ; dataList[id=9003].simpleDesc[abilityID=9003].simpleDesc
   EN: Inflict 2 [Combustion] Potency
   PL: Nakłada 2 Moc [Combustion]

243. [AI · simpleDesc] [Laceration] 위력 5 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19005].simpleDesc[abilityID=19005].simpleDesc ; dataList[id=19089].simpleDesc[abilityID=19089#2].simpleDesc
   EN: Inflict 5 [Laceration] Potency
   PL: Nakłada 5 Moc [Laceration]

244. [AI · simpleDesc] 대상의 [Combustion] 위력이 2배로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19009].simpleDesc[abilityID=190091].simpleDesc ; dataList[id=9009].simpleDesc[abilityID=90091].simpleDesc
   EN: [Combustion] Potency on target x2
   PL: Moc [Combustion] celu rośnie 2 razy

245. [AI · simpleDesc] [Combustion] 위력 4 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19009].simpleDesc[abilityID=19009].simpleDesc ; dataList[id=29009].simpleDesc[abilityID=29009].simpleDesc
   EN: Inflict 4 [Combustion] Potency
   PL: Nakłada 4 Moc [Combustion]

246. [AI · simpleDesc] [AttackDmgUp] 4 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19010].simpleDesc[abilityID=190101].simpleDesc ; dataList[id=29010].simpleDesc[abilityID=290101].simpleDesc
   EN: Gain 4 [AttackDmgUp]
   PL: Zyskuje 4 [AttackDmgUp]

247. [AI · simpleDesc] [AttackDmgUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19010].simpleDesc[abilityID=19010].simpleDesc ; dataList[id=19069].simpleDesc[abilityID=190691].simpleDesc ; dataList[id=19087].simpleDesc[abilityID=19087].simpleDesc ; dataList[id=29010].simpleDesc[abilityID=29010].simpleDesc ; dataList[id=29069].simpleDesc[abilityID=29069].simpleDesc ; dataList[id=29087].simpleDesc[abilityID=29087].simpleDesc ; dataList[id=9010].simpleDesc[abilityID=9010].simpleDesc ; dataList[id=9069].simpleDesc[abilityID=90691].simpleDesc
   EN: Gain 2 [AttackDmgUp]
   PL: Zyskuje 2 [AttackDmgUp]

248. [AI · simpleDesc] [Burst] 위력 5 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19013].simpleDesc[abilityID=190131].simpleDesc ; dataList[id=9033].simpleDesc[abilityID=90331].simpleDesc ; dataList[id=9094].simpleDesc[abilityID=9094].simpleDesc
   EN: Inflict 5 [Burst] Potency
   PL: Nakłada 5 Moc [Burst]

249. [AI · simpleDesc] [Burst] 위력 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19013].simpleDesc[abilityID=19013].simpleDesc ; dataList[id=19018].simpleDesc[abilityID=190181].simpleDesc ; dataList[id=29013].simpleDesc[abilityID=9013].simpleDesc ; dataList[id=9033].simpleDesc[abilityID=9033].simpleDesc
   EN: Inflict 3 [Burst] Potency
   PL: Nakłada 3 Moc [Burst]

250. [AI · simpleDesc] 피해량 25% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19015].simpleDesc[abilityID=190151].simpleDesc
   EN: Deal +25% damage
   PL: Zadaje +25% obrażeń

251. [AI · simpleDesc] 피해량 12.5% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19015].simpleDesc[abilityID=19015].simpleDesc
   EN: Deal +12.5% damage
   PL: Zadaje +12.5% obrażeń

252. [AI · simpleDesc] [Vibration] 위력 6 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19016].simpleDesc[abilityID=19016].simpleDesc
   EN: Randomly inflict 6 [Vibration] Potency
   PL: Losowo dzieli 6 Moc [Vibration] między wszystkich wrogów

253. [AI · simpleDesc] [Burst] 위력 4 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19018].simpleDesc[abilityID=19018].simpleDesc ; dataList[id=29018].simpleDesc[abilityID=290181].simpleDesc ; dataList[id=29018].simpleDesc[abilityID=29018].simpleDesc ; dataList[id=9013].simpleDesc[abilityID=90131].simpleDesc ; dataList[id=9018].simpleDesc[abilityID=9018].simpleDesc
   EN: Inflict 4 [Burst] Potency
   PL: Nakłada 4 Moc [Burst]

254. [AI · simpleDesc] [Laceration] 위력 (10+흐트러짐 단계x5) 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19020].simpleDesc[abilityID=19020].simpleDesc
   EN: Inflict (10 + Stagger Level x 5) [Laceration] Potency
   PL: Nakłada (10+poziom Przełamania x 5) Moc [Laceration]

255. [AI · simpleDesc] [Burst] 위력 2, [Burst] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19023].simpleDesc[abilityID=19023].simpleDesc
   EN: Inflict 2 [Burst] Potency and +1 [Burst] Count
   PL: Nakłada 2 Moc [Burst] i +1 Licznika [Burst]

256. [AI · simpleDesc] 가하는 피해량 15% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19027].simpleDesc[abilityID=190271].simpleDesc ; dataList[id=9022].simpleDesc[abilityID=9022].simpleDesc
   EN: Deal +15% damage
   PL: Zadaje +15% obrażeń

257. [AI · simpleDesc] 3만큼 정신력 피해
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19027].simpleDesc[abilityID=19027].simpleDesc
   EN: Deal 3 SP damage
   PL: Zadaje 3 obrażeń Poczytalności

258. [AI · simpleDesc] [Vibration] 위력 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19031].simpleDesc[abilityID=190311].simpleDesc ; dataList[id=29044].simpleDesc[abilityID=29044].simpleDesc ; dataList[id=9031].simpleDesc[abilityID=90311].simpleDesc ; dataList[id=9044].simpleDesc[abilityID=90441].simpleDesc
   EN: Inflict 2 [Vibration] Potency
   PL: Nakłada 2 Moc [Vibration]

259. [AI · simpleDesc] [Vibration] 위력 4, [Vibration] 횟수 4 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19031].simpleDesc[abilityID=19031].simpleDesc ; dataList[id=9031].simpleDesc[abilityID=9031].simpleDesc
   EN: Inflict 4 [Vibration] Potency and +4 [Vibration] Count.
   PL: Nakłada 4 Moc [Vibration] i +4 Liczniki [Vibration].

260. [AI · simpleDesc] 4만큼 질투 피해, [ResultReduction] 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19035].simpleDesc[abilityID=190351].simpleDesc
   EN: Inflict 4 Envy damage. Inflict 1 [ResultReduction].
   PL: Zadaje 4 obrażeń Zazdrości, nakłada 1 [ResultReduction]

261. [AI · simpleDesc] 4만큼 질투 피해 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19035].simpleDesc[abilityID=19035].simpleDesc
   EN: Inflict 4 Envy damage
   PL: Zadaje 4 obrażeń Zazdrości

262. [AI · simpleDesc] 최대 체력 25%만큼 고정 피해
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19036].simpleDesc[abilityID=19036].simpleDesc
   EN: Deal 25% of Max HP as fixed damage
   PL: Zadaje obrażenia stałe równe 25% Maks. HP

263. [AI · simpleDesc] 공격 레벨 2 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19041].simpleDesc[abilityID=190411].simpleDesc ; dataList[id=29041].simpleDesc[abilityID=29041].simpleDesc ; dataList[id=9041].simpleDesc[abilityID=90411].simpleDesc
   EN: Offense Level +2
   PL: Poziom Ataku +2

264. [AI · simpleDesc] 속도 3 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19042].simpleDesc[abilityID=190421].simpleDesc ; dataList[id=29042].simpleDesc[abilityID=290421].simpleDesc
   EN: Lower Speed by 3
   PL: Zmniejsza Szybkość o 3

265. [AI · simpleDesc] [Laceration] 위력 수치 2배로 적용
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19042].simpleDesc[abilityID=19042].simpleDesc ; dataList[id=9042].simpleDesc[abilityID=9042].simpleDesc
   EN: Inflict x2 [Laceration] Potency
   PL: Nakłada 2 razy mocniej Moc [Laceration]

266. [AI · simpleDesc] [Charge] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19043].simpleDesc[abilityID=19043].simpleDesc ; dataList[id=19052].simpleDesc[abilityID=190521].simpleDesc ; dataList[id=19052].simpleDesc[abilityID=19052].simpleDesc ; dataList[id=29052].simpleDesc[abilityID=29052].simpleDesc ; dataList[id=9043].simpleDesc[abilityID=9043].simpleDesc ; dataList[id=9052].simpleDesc[abilityID=90521].simpleDesc ; dataList[id=9072].simpleDesc[abilityID=9072].simpleDesc
   EN: Gain +3 [Charge] Count
   PL: Zyskuje +3 Liczniki [Charge]

267. [AI · simpleDesc] [Vibration] 위력 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19044].simpleDesc[abilityID=190441].simpleDesc ; dataList[id=29031].simpleDesc[abilityID=290311].simpleDesc
   EN: Inflict 3 [Vibration] Potency
   PL: Nakłada 3 Moc [Vibration]

268. [AI · simpleDesc] [Vibration] 위력 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19044].simpleDesc[abilityID=19044].simpleDesc ; dataList[id=9044].simpleDesc[abilityID=9044].simpleDesc
   EN: Inflict 1 [Vibration] Potency
   PL: Nakłada 1 Moc [Vibration]

269. [AI · simpleDesc] [DefenseDown]
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19045].simpleDesc[abilityID=190451].simpleDesc ; dataList[id=29045].simpleDesc[abilityID=290451].simpleDesc ; dataList[id=9045].simpleDesc[abilityID=90451].simpleDesc
   EN: [DefenseDown]
   PL: [DefenseDown]

270. [AI · simpleDesc] [Combustion] 비례 분노 피해
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19045].simpleDesc[abilityID=19045].simpleDesc ; dataList[id=29045].simpleDesc[abilityID=29045].simpleDesc ; dataList[id=9045].simpleDesc[abilityID=9045].simpleDesc
   EN: Deal [Combustion] based Wrath damage
   PL: Zadaje obrażenia Gniewu zależne od [Combustion]

271. [AI · name] 가시 올가미+
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19047].name
   EN: Barbed Lasso+
   PL: Kolczasta Pętla+

272. [AI · simpleDesc] [Burst] 위력 4, [Burst] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19047].simpleDesc[abilityID=190471].simpleDesc ; dataList[id=19060].simpleDesc[abilityID=19060].simpleDesc
   EN: Inflict 4 [Burst] Potency and +3 [Burst] Count
   PL: Nakłada 4 Moc [Burst] i +3 Liczniki [Burst]

273. [AI · simpleDesc] (현재 속도 +1)만큼 [Burst] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19047].simpleDesc[abilityID=19047].simpleDesc
   EN: Inflict [Burst] Potency by (Speed + 1)
   PL: Nakłada Moc [Burst] równą (Szybkości + 1)

274. [AI · simpleDesc] [Laceration] 위력 3, [Laceration] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19048].simpleDesc[abilityID=190481].simpleDesc ; dataList[id=29048].simpleDesc[abilityID=29048].simpleDesc ; dataList[id=9048].simpleDesc[abilityID=90481].simpleDesc
   EN: Inflict 3 [Laceration] Potency and +1 [Laceration] Count
   PL: Nakłada 3 Moc [Laceration] i +1 Licznika [Laceration]

275. [AI · simpleDesc] [Laceration] 위력 2, [Laceration] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19048].simpleDesc[abilityID=19048].simpleDesc
   EN: Inflict 2 [Laceration] Potency and +1 [Laceration] Count
   PL: Nakłada 2 Moc [Laceration] i +1 Licznika [Laceration]

276. [AI · simpleDesc] [Sinking] 위력 2, [Sinking] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19049].simpleDesc[abilityID=190491].simpleDesc ; dataList[id=9049].simpleDesc[abilityID=90491].simpleDesc
   EN: Inflict 2 [Sinking] Potency and +3 [Sinking] Count
   PL: Nakłada 2 Moc [Sinking] i +3 Liczniki [Sinking]

277. [AI · simpleDesc] [Sinking] 위력 3, [Sinking] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19049].simpleDesc[abilityID=19049].simpleDesc ; dataList[id=9049].simpleDesc[abilityID=9049].simpleDesc
   EN: Inflict 3 [Sinking] Potency and +2 [Sinking] Count
   PL: Nakłada 3 Moc [Sinking] i +2 Liczniki [Sinking]

278. [AI · simpleDesc] 공격 레벨과 방어 레벨이 이번 턴 동안 ([Laceration] 위력 / 3)만큼 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19050].simpleDesc[abilityID=190501].simpleDesc ; dataList[id=9050].simpleDesc[abilityID=90501].simpleDesc
   EN: Offense Level and Defense Level reduced by ([Laceration] Potency/3) for the turn
   PL: Traci Poziom Ataku i Poziom Obrony równy (Moc [Laceration]/3) w tej turze

279. [AI · simpleDesc] [Laceration] 위력 2, [Laceration] 횟수 15 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19050].simpleDesc[abilityID=19050].simpleDesc
   EN: Inflict 2 [Laceration] Potency and +15 [Laceration] Count
   PL: Nakłada 2 Moc [Laceration] i +15 Liczników [Laceration]

280. [AI · simpleDesc] [Breath] 위력 3, [Breath] 횟수 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19051].simpleDesc[abilityID=190511].simpleDesc
   EN: Gain 3 [Breath] Potency and +2 [Breath] Count
   PL: Zyskuje 3 Moc [Breath] i +2 Liczniki [Breath]

281. [AI · simpleDesc] [Breath] 위력 수치 1.5배로 적용
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19051].simpleDesc[abilityID=19051].simpleDesc ; dataList[id=9051].simpleDesc[abilityID=9051].simpleDesc
   EN: [Breath] Potency gained x1.5
   PL: Zyskuje 1.5 razy mocniej Moc [Breath]

282. [AI · simpleDesc] [Combustion] 위력 4, [Combustion] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19053].simpleDesc[abilityID=190531].simpleDesc
   EN: Inflict 4 [Combustion] Potency and +2 [Combustion] Count
   PL: Nakłada 4 Moc [Combustion] i +2 Liczniki [Combustion]

283. [AI · simpleDesc] [Combustion] 위력 6, [Combustion] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19053].simpleDesc[abilityID=19053].simpleDesc
   EN: Inflict 6 [Combustion] Potency and +3 [Combustion] Count
   PL: Nakłada 6 Moc [Combustion] i +3 Liczniki [Combustion]

284. [AI · simpleDesc] [VibrationExplosion] 효과 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19055].simpleDesc[abilityID=190551].simpleDesc ; dataList[id=9055].simpleDesc[abilityID=90551].simpleDesc
   EN: Trigger [VibrationExplosion]
   PL: Wywołuje [VibrationExplosion]

285. [AI · simpleDesc] [Vibration] 위력 (3 + 현재 턴 x 2), [Vibration] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19055].simpleDesc[abilityID=19055].simpleDesc
   EN: Inflict (3 + Current Turn Count x 2) [Vibration] Potency and +3 [Vibration] Count
   PL: Nakłada (3 + bieżąca tura x 2) Moc [Vibration] i 3 Liczniki [Vibration]

286. [AI · simpleDesc] ([Burst] 위력 x [Burst] 횟수)만큼 탐식 체력 피해, 대상의 [Burst] 횟수 1 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19060].simpleDesc[abilityID=190601].simpleDesc
   EN: Inflict ([Burst] Potency x [Burst] Count) Gluttony HP damage, then reduce [Burst] Count by 1
   PL: Zadaje (Moc Rozdarcia x Liczniki Rozdarcia) obrażeń Obżarstwa HP, zmniejsza Liczniki [Burst] celu o 1

287. [AI · simpleDesc] [Agility] 3, [ResultEnhancement] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19062].simpleDesc[abilityID=190621].simpleDesc
   EN: Gain 3 [Agility] and 1 [ResultEnhancement]
   PL: Zyskuje 3 [Agility] i 1 [ResultEnhancement]

288. [AI · simpleDesc] [Agility] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19062].simpleDesc[abilityID=19062].simpleDesc
   EN: Gain 2 [Agility]
   PL: Zyskuje 2 [Agility]

289. [AI · simpleDesc] [Breath] 위력 4 얻음, [Breath] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19063].simpleDesc[abilityID=190631].simpleDesc ; dataList[id=29063].simpleDesc[abilityID=290631].simpleDesc
   EN: Gain 4 [Breath] Potency and +3 [Breath] Count
   PL: Zyskuje 4 Moc [Breath], +3 Liczniki [Breath]

290. [AI · simpleDesc] [Breath] 위력 4 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19063].simpleDesc[abilityID=19063].simpleDesc ; dataList[id=29063].simpleDesc[abilityID=29063].simpleDesc
   EN: Gain 4 [Breath] Potency
   PL: Zyskuje 4 Moc [Breath]

291. [AI · simpleDesc] 입히는 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19065].simpleDesc[abilityID=19065].simpleDesc ; dataList[id=29065].simpleDesc[abilityID=29065].simpleDesc ; dataList[id=9065].simpleDesc[abilityID=9065].simpleDesc
   EN: Deal more damage
   PL: Zadaje więcej obrażeń

292. [AI · simpleDesc] 죄악 속성 중 가장 효과적인 속성 피해로 변경
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19065].simpleDesc[abilityID=90651].simpleDesc ; dataList[id=29065].simpleDesc[abilityID=90651].simpleDesc ; dataList[id=9065].simpleDesc[abilityID=90651].simpleDesc
   EN: Damage Affinity changes to the most effective one
   PL: Zmienia atrybut obrażeń na najbardziej efektywny

293. [AI · desc] <style="upgradeHighlight">웨이브 첫 턴 시작 시</style>, 모든 아군이 <style="upgradeHighlight">[Breath] 위력 5</style> 얻고 [Breath] 횟수 4 증가.\n\n오만 완전 공명을 발동하였다면 전투 시작 시, 모든 아군이 <style="upgradeHighlight">[Breath] 위력 3 얻고</style> [Breath] 횟수 2 증가.\n- [중첩 발동 불가] 흉통 료슈 E.G.O의 패시브 「숨」 발동 시, 이 효과가 발동하지 않음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19066].desc
   EN: <style="upgradeHighlight">First Turn Start of a wave</style>: All allies gain <style="upgradeHighlight">5 [Breath] Potency</style> and +4 [Breath] Count.\n\nWhen activating Pride Absolute Resonance, all allies gain <style="upgradeHighlight">3 [Breath] Potency</style> and +2 [Breath] Count.\n- [Cannot Stack] When Thoracalgia Ryōshū E.G.O Passive 「Breath」 activates, this effect does not activate
   PL: <style="upgradeHighlight">Na pierwszym początku tury fali</style> wszyscy sojusznicy zyskują <style="upgradeHighlight">5 Moc [Breath]</style> i +4 Liczniki [Breath].\n\nPrzy wywołaniu Pełnego Rezonansu Pychy, na początku walki wszyscy sojusznicy zyskują <style="upgradeHighlight">3 Moc [Breath]</style> i +2 Liczniki [Breath].\n- [Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O 「Oddech」 Tożsamości Ból w Piersi Ryōshū

294. [AI · simpleDesc] [Breath] 위력 3 얻음, [Breath] 횟수 2 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19066].simpleDesc[abilityID=190661].simpleDesc ; dataList[id=9063].simpleDesc[abilityID=90631].simpleDesc
   EN: Gain 3 [Breath] Potency and +2 [Breath] Count
   PL: Zyskuje 3 Moc [Breath], +2 Liczniki [Breath]

295. [AI · simpleDesc] [Breath] 위력 5 얻음, [Breath] 횟수 4 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19066].simpleDesc[abilityID=19066].simpleDesc
   EN: Gain 5 [Breath] Potency and +4 [Breath] Count
   PL: Zyskuje 5 Moc [Breath], +4 Liczniki [Breath]

296. [AI · simpleDesc] [AttackDmgUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19069].simpleDesc[abilityID=19069].simpleDesc ; dataList[id=9069].simpleDesc[abilityID=9069].simpleDesc ; dataList[id=9087].simpleDesc[abilityID=9087].simpleDesc
   EN: Gain 1 [AttackDmgUp]
   PL: Zyskuje 1 [AttackDmgUp]

297. [AI · simpleDesc] [AttackUp] 12 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19070].simpleDesc[abilityID=19070].simpleDesc
   EN: Gain 12 [AttackUp]
   PL: Zyskuje 12 [AttackUp]

298. [AI · simpleDesc] [Charge] 횟수 6 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19072].simpleDesc[abilityID=190721].simpleDesc ; dataList[id=19075].simpleDesc[abilityID=190751].simpleDesc
   EN: Gain +6 [Charge] Count
   PL: Zyskuje +6 Liczniki [Charge]

299. [AI · simpleDesc] [Charge] 횟수 4 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19072].simpleDesc[abilityID=19072].simpleDesc ; dataList[id=29043].simpleDesc[abilityID=29043].simpleDesc
   EN: Gain +4 [Charge] Count
   PL: Zyskuje +4 Liczniki [Charge]

300. [AI · simpleDesc] [Breath] 위력 3, [Breath] 횟수 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19073].simpleDesc[abilityID=190731].simpleDesc ; dataList[id=29073].simpleDesc[abilityID=29073].simpleDesc
   EN: Gain 3 [Breath] Potency and +3 [Breath] Count
   PL: Zyskuje 3 Moc [Breath], +3 Liczniki [Breath]

301. [AI · simpleDesc] [Breath] 위력 2, [Breath] 횟수 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19073].simpleDesc[abilityID=19073].simpleDesc ; dataList[id=9051].simpleDesc[abilityID=90511].simpleDesc ; dataList[id=9073].simpleDesc[abilityID=90731].simpleDesc
   EN: Gain 2 [Breath] Potency and +2 [Breath] Count
   PL: Zyskuje 2 Moc [Breath] i +2 Liczniki [Breath]

302. [AI · simpleDesc] [Sinking] 위력 2 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19074].simpleDesc[abilityID=190741].simpleDesc
   EN: Inflict 2 [Sinking] Potency between all enemies
   PL: Losowo dzieli 2 Moc [Sinking] między wszystkich wrogów

303. [AI · simpleDesc] [Sinking] 위력 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19074].simpleDesc[abilityID=19074].simpleDesc ; dataList[id=9059].simpleDesc[abilityID=9059].simpleDesc
   EN: Inflict 3 [Sinking] Potency
   PL: Nakłada 3 Moc [Sinking]

304. [AI · simpleDesc] 턴 시작 시, 모든 아군의 [Charge] 횟수 3 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19075].simpleDesc[abilityID=190752].simpleDesc ; dataList[id=29075].simpleDesc[abilityID=290752].simpleDesc
   EN: Turn Start: All allies gain +3 [Charge] Count
   PL: Na początku tury wszyscy sojusznicy zyskują +3 Liczniki [Charge].

305. [AI · simpleDesc] [Charge] 횟수 최대치 +10
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19075].simpleDesc[abilityID=19075].simpleDesc ; dataList[id=29075].simpleDesc[abilityID=29075].simpleDesc ; dataList[id=9075].simpleDesc[abilityID=9075].simpleDesc
   EN: Max [Charge] Count +10
   PL: Maksymalne Liczniki [Charge] +10

306. [AI · simpleDesc] 인격 레벨 7 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19082].simpleDesc[abilityID=19082].simpleDesc
   EN: Identity Level +7
   PL: Poziom Tożsamości +7

307. [AI · simpleDesc] [Binding] 2, [Paralysis] 1. [DefenseDown] 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19086].simpleDesc[abilityID=190861].simpleDesc
   EN: Inflict 2 [Binding], 1 [Paralysis], and 2 [DefenseDown].
   PL: Nakłada 2 [Binding], 1 [Paralysis] i 2 [DefenseDown].

308. [AI · simpleDesc] [Binding] 2, [DefenseDown] 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19086].simpleDesc[abilityID=19086].simpleDesc
   EN: Inflict 2 [Binding] and 2 [DefenseDown].
   PL: Nakłada 2 [Binding] i 2 [DefenseDown].

309. [AI · simpleDesc] [Laceration] 위력 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19089].simpleDesc[abilityID=19089].simpleDesc ; dataList[id=29089].simpleDesc[abilityID=29089].simpleDesc ; dataList[id=9008].simpleDesc[abilityID=90081].simpleDesc
   EN: Inflict 3 [Laceration] Potency
   PL: Nakłada 3 Moc [Laceration]

310. [AI · simpleDesc] [Vulnerable] 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19091].simpleDesc[abilityID=19091].simpleDesc ; dataList[id=9091].simpleDesc[abilityID=9091].simpleDesc
   EN: Inflict 1 [Vulnerable]
   PL: Nakłada 1 [Vulnerable].

311. [AI · simpleDesc] [AttackDmgUp] 1, [Agility] 1 효과 중 하나 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19093].simpleDesc[abilityID=19093].simpleDesc ; dataList[id=9093].simpleDesc[abilityID=9093].simpleDesc
   EN: Apply 1 [AttackDmgUp] or 1 [Agility]
   PL: Nakłada 1 [AttackDmgUp] albo 1 [Agility].

312. [AI · simpleDesc] [Sinking] 횟수 (10+등장한 적의 수x3)만큼 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19095].simpleDesc[abilityID=19095].simpleDesc
   EN: Randomly inflict (10 + (# of enemies x 3)) [Sinking] Count
   PL: Losowo dzieli (10+liczba wrogów x 3) Liczniki [Sinking]

313. [AI · simpleDesc] [Breath] 횟수 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19097].simpleDesc[abilityID=190971].simpleDesc
   EN: Apply 2 [Breath]
   PL: Nakłada 2 Liczniki [Breath].

314. [AI · simpleDesc] [Breath] 위력 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19097].simpleDesc[abilityID=19097].simpleDesc
   EN: Apply 3 [Breath] Potency
   PL: Nakłada 3 Moc [Breath].

315. [AI · simpleDesc] [ChargeForceField] 5 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19099].simpleDesc[abilityID=19099].simpleDesc
   EN: Gain 5 [ChargeForceField].
   PL: Zyskuje 5 [ChargeForceField].

316. [AI · simpleDesc] 합 승리 시, (남은 코인 수/2+1)만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19101].simpleDesc[abilityID=19101].simpleDesc
   EN: Clash Win: Inflict (# of remaining Coins/2 + 1) [Combustion] Potency on the target
   PL: Wygrane Starcie: nakłada (pozostałe monety/2+1) Moc [Combustion] na wroga

317. [AI · simpleDesc] [Combustion] 부여하는 스킬로 입히는 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19102].simpleDesc[abilityID=19102].simpleDesc
   EN: Deal +12.5% damage with Skills that inflict [Combustion]
   PL: Zadaje +12.5% obrażeń Umiejętnościami z [Combustion]

318. [AI · simpleDesc] 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19103].simpleDesc[abilityID=19103].simpleDesc ; dataList[id=9103].simpleDesc[abilityID=9103].simpleDesc
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect, gain 1 [Agility] next turn.
   PL: Przy nakładaniu Moc/Licznika [Combustion] lub Szczególnego Podpalenia Umiejętnością zyskuje 1 [Agility] na następną turę.

319. [AI · simpleDesc] 모든 적이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] 1, [AttackDmgUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19106].simpleDesc[abilityID=19106].simpleDesc
   EN: If all enemies have [Laceration], all allies gain 1 [Agility] and 1 [AttackDmgUp] next turn.
   PL: Gdy wszyscy wrogowie mają [Laceration], sojusznicy zyskują 1 [Agility] i 1 [AttackDmgUp].

320. [AI · simpleDesc] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19107].simpleDesc[abilityID=19107].simpleDesc
   EN: When dealing damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal +15% damage
   PL: Gdy zadaje obrażenia Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie, zadaje +15% obrażeń

321. [AI · simpleDesc] 조건 만족시, 메인 공격 대상의 [Laceration] 횟수가 5 이상이면 피해량 +15
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19108].simpleDesc[abilityID=19108].simpleDesc
   EN: If conditions are met: deal +15% damage if the main target has 5+ [Laceration] Count
   PL: Przy spełnionych warunkach: +15% obrażeń gdy główny cel ma co najmniej 5 Liczników [Laceration]

322. [AI · simpleDesc] 조건 만족시, 다음 턴에 무작위 적 하나에게 나태 피해를 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19111].simpleDesc[abilityID=19110].simpleDesc ; dataList[id=29111].simpleDesc[abilityID=29110].simpleDesc ; dataList[id=9111].simpleDesc[abilityID=9110].simpleDesc
   EN: If conditions are met: inflict Sloth damage to a random enemy next turn
   PL: Przy spełnionych warunkach: zadaje obrażenia Lenistwa losowemu wrogowi na następną turę

323. [AI · simpleDesc] 합 승리 시, 남은 코인 수만큼 [Vibration] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19112].simpleDesc[abilityID=19110].simpleDesc
   EN: Clash Win: Inflict (# of remaining Coins) [Vibration] Potency on the target
   PL: Wygrane Starcie: nakłada (pozostałe monety) Moc [Vibration] na wroga

324. [AI · simpleDesc] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x10)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].simpleDesc[abilityID=191131].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 10)% damage with the Skill
   PL: Przy spełnionych warunkach: zadaje +(poziom Przełamania x 10)% obrażeń Umiejętnością

325. [AI · simpleDesc] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x20)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].simpleDesc[abilityID=191132].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 20)% damage with the Skill
   PL: Przy spełnionych warunkach: zadaje +(poziom Przełamania x 20)% obrażeń Umiejętnością

326. [AI · simpleDesc] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬의 공격 레벨 +2.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19113].simpleDesc[abilityID=19113].simpleDesc ; dataList[id=9113].simpleDesc[abilityID=9113].simpleDesc
   EN: Skills that apply [Vibration] Potency or Count gains Offense Level +2
   PL: Umiejętności nakładające Moc [Vibration] lub Licznik [Vibration] zyskują Poziom Ataku +2.

327. [AI · simpleDesc] 조건 만족시, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19117].simpleDesc[abilityID=191171].simpleDesc
   EN: If conditions are met: deal +15% damage
   PL: Przy spełnionych warunkach: zadaje +15% obrażeń

328. [AI · simpleDesc] 조건 만족시, 다음 턴에 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19117].simpleDesc[abilityID=19117].simpleDesc ; dataList[id=9117].simpleDesc[abilityID=9117].simpleDesc
   EN: If conditions are met: gain 1 [Agility] next turn.
   PL: Przy spełnionych warunkach: zyskuje 1 [Agility] na następną turę.

329. [AI · simpleDesc] [Burst] 위력 4, [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19119].simpleDesc[abilityID=191191].simpleDesc
   EN: Inflict 4 [Burst] Potency and +2 [Burst] Count
   PL: Nakłada 4 Moc [Burst] i 2 Liczniki [Burst]

330. [AI · simpleDesc] 대상 적에게 [Burst] 위력 2, [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19119].simpleDesc[abilityID=19119].simpleDesc
   EN: Inflict 2 [Burst] Potency and +2 [Burst] Count on the target
   PL: Nakłada 2 Moc [Burst] i 2 Liczniki [Burst] na wroga

331. [AI · simpleDesc] 효과가 강화되어 합 위력 +1, 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19122].simpleDesc[abilityID=191221].simpleDesc
   EN: Gain Clash Power +1 and deal +12.5% damage instead
   PL: Efekt wzmocniony: Moc Starcia +1, zadaje +12.5% obrażeń

332. [AI · simpleDesc] 공격 스킬의 피해량 +7.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19122].simpleDesc[abilityID=19122].simpleDesc
   EN: Attack Skills deal +7.5% damage
   PL: Umiejętności ataku zadają +7.5% obrażeń

333. [AI · simpleDesc] 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치+5)%, 정신력이 -15 미만일 경우에는 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19123].simpleDesc[abilityID=191231].simpleDesc
   EN: At -15 or higher SP, reduce SP to -15 and deal +(amount of lost SP + 5)% damage; if already at less than -15 SP, deal +20% damage
   PL: Przy Poczytalności -15 lub wyższej Poczytalność spada do -15 i zadaje +(utrata Poczytalności+5)% obrażeń; poniżej -15 zadaje +20% obrażeń

334. [AI · simpleDesc] 정신력이 최대일 경우에는 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19123].simpleDesc[abilityID=19123].simpleDesc
   EN: At max SP, deal +10% damage
   PL: Przy maksymalnej Poczytalności zadaje +10% obrażeń

335. [AI · simpleDesc] 정신력이 제일 낮은 무작위 적 하나에게 [Sinking] 3, [Sinking] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19124].simpleDesc[abilityID=19124].simpleDesc
   EN: Inflict 3 [Sinking] Potency and +2 [Sinking] Count against 1 random enemy with the least SP
   PL: Nakłała 3 Moc [Sinking] i 2 Liczniki [Sinking] na 1 losowego wroga z najniższą Poczytalnością

336. [AI · simpleDesc] 다음 턴에 [Agility] 1, [AttackDmgUp] 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19127].simpleDesc[abilityID=19127].simpleDesc
   EN: Apply 1 [Agility] and 1 [AttackDmgUp] next turn.
   PL: Nakłada 1 [Agility] i 1 [AttackDmgUp] na następną turę.

337. [AI · simpleDesc] 속도가 제일 빠른 아군 하나가 [Breath] 위력 4, [Breath] 횟수 4 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19128].simpleDesc[abilityID=19128].simpleDesc
   EN: 1 fastest ally gains 4 [Breath] Potency and 4 [Breath] Count.
   PL: 1 sojusznik z największą Szybkością zyskuje 4 Moc [Breath] i 4 Liczniki [Breath]

338. [AI · simpleDesc] 다음 턴에 [DefenseDown] 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19129].simpleDesc[abilityID=19129].simpleDesc ; dataList[id=9129].simpleDesc[abilityID=9129].simpleDesc
   EN: Inflict 1 [DefenseDown] next turn
   PL: Nakłada 1 [DefenseDown] na następną turę

339. [AI · simpleDesc] 다음 턴 시작 시 [AttackDmgUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19132].simpleDesc[abilityID=191321].simpleDesc ; dataList[id=9132].simpleDesc[abilityID=91321].simpleDesc
   EN: Gain 1 [AttackDmgUp] next Turn Start
   PL: Zyskuje 1 [AttackDmgUp] na początku następnej tury

340. [AI · simpleDesc] 다음 턴 시작 시 [Charge] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19132].simpleDesc[abilityID=19132].simpleDesc ; dataList[id=9132].simpleDesc[abilityID=9132].simpleDesc
   EN: Gain +3 [Charge] Count next Turn Start
   PL: Zyskuje +3 Liczniki [Charge] na początku następnej tury

341. [AI · simpleDesc] 소모한 ([Charge] 횟수+1)만큼 체력과 정신력을 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19133].simpleDesc[abilityID=19133].simpleDesc
   EN: Heal HP and SP equal to (the amount of [Charge] Count consumed + 1)
   PL: Odzyskuje HP i Poczytalność równe (zużyte Liczniki [Charge]+1)

342. [AI · simpleDesc] 다음 턴에 [ChargeForceField] 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19134].simpleDesc[abilityID=191341].simpleDesc
   EN: Apply 3 [ChargeForceField] next turn
   PL: Nakłała 3 [ChargeForceField] na następną turę

343. [AI · simpleDesc] 스킬 1 합 위력 +1, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19134].simpleDesc[abilityID=19134].simpleDesc
   EN: Skill 1 gains Clash Power +1 and deals +15% damage
   PL: Umiejętność 1 zyskuje Moc Starcia +1 i zadaje +15% obrażeń

344. [AI · simpleDesc] 다음 턴에 [Agility]을 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19137].simpleDesc[abilityID=19137].simpleDesc ; dataList[id=29137].simpleDesc[abilityID=29137].simpleDesc ; dataList[id=9137].simpleDesc[abilityID=9137].simpleDesc
   EN: Gain [Agility] next turn
   PL: Zyskuje [Agility] na następną turę

345. [AI · simpleDesc] 참격 스킬 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19138].simpleDesc[abilityID=19138].simpleDesc ; dataList[id=29138].simpleDesc[abilityID=29138].simpleDesc
   EN: Slash Skills deal +20% damage
   PL: Umiejętności Cięcia zadają +20% obrażeń

346. [AI · simpleDesc] 참격 스킬의 합 위력 +1, 피해량 +25%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19139].simpleDesc[abilityID=191391].simpleDesc
   EN: Slash Skills gain Clash Power +1 and deal +25% damage
   PL: Umiejętności Cięcia zyskują Moc Starcia +1 i zadają +25% obrażeń

347. [AI · simpleDesc] 참격 스킬의 합 위력 +1, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19139].simpleDesc[abilityID=19139].simpleDesc
   EN: Slash Skills gain Clash Power +1 and deal +15% damage
   PL: Umiejętności Cięcia zyskują Moc Starcia +1 i zadają +15% obrażeń

348. [AI · simpleDesc] 최대 체력의 상한선이 50%로 고정되는 대신 받는 피해량과 회복량 75% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19140].simpleDesc[abilityID=191401].simpleDesc
   EN: HP gets capped to 50% of Max HP. In return, take 75% less damage and receive 75% reduced heal.
   PL: Maks. HP ograniczone do 50%; w zamian 75% mniej otrzymywanych obrażeń i 75% mniej leczenia

349. [AI · simpleDesc] 참격 스킬을 2개 이상 보유한 모든 아군 합 위력 상승
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19140].simpleDesc[abilityID=19140].simpleDesc ; dataList[id=29140].simpleDesc[abilityID=29140].simpleDesc ; dataList[id=9140].simpleDesc[abilityID=9140].simpleDesc
   EN: All allies with 2 or more Slash Skills gain Clash Power
   PL: Wszyscy sojusznicy z co najmniej 2 Umiejętnościami Cięcia zyskują Moc Starcia

350. [AI · simpleDesc] 참격 스킬의 피해량 +(40/남은 코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19141].simpleDesc[abilityID=191411].simpleDesc ; dataList[id=9141].simpleDesc[abilityID=91411].simpleDesc
   EN: Slash Skills deal +(40/# of remaining Coins)% damage
   PL: Umiejętności Cięcia zadają +(40/pozostałe monety)% obrażeń

351. [AI · simpleDesc] 참격 스킬의 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19141].simpleDesc[abilityID=19141].simpleDesc ; dataList[id=9141].simpleDesc[abilityID=9141].simpleDesc
   EN: Slash Skills deal +10% damage
   PL: Umiejętności Cięcia zadają +10% obrażeń

352. [AI · simpleDesc] [PenetrateDamageUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19143].simpleDesc[abilityID=19143].simpleDesc ; dataList[id=29143].simpleDesc[abilityID=29143].simpleDesc
   EN: Gain 2 [PenetrateDamageUp]
   PL: Zyskuje 2 [PenetrateDamageUp]

353. [AI · simpleDesc] 다음 턴에 [Agility] , [PenetrateDamageUp] 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19144].simpleDesc[abilityID=19144].simpleDesc ; dataList[id=29144].simpleDesc[abilityID=29144].simpleDesc ; dataList[id=9144].simpleDesc[abilityID=9144].simpleDesc
   EN: Gain [Agility] and [PenetrateDamageUp] next turn
   PL: Zyskuje [Agility] i [PenetrateDamageUp] na następną turę

354. [AI · simpleDesc] 스킬의 피해량 +(40/코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].simpleDesc[abilityID=191451].simpleDesc ; dataList[id=29145].simpleDesc[abilityID=291451].simpleDesc ; dataList[id=9145].simpleDesc[abilityID=91451].simpleDesc
   EN: Skills deal +(40/# of Coins)% damage
   PL: Umiejętności zadają +(40/liczba monet)% obrażeń

355. [AI · simpleDesc] 다음 턴 시작 시, [Bullet] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].simpleDesc[abilityID=191452].simpleDesc ; dataList[id=29145].simpleDesc[abilityID=291452].simpleDesc ; dataList[id=9145].simpleDesc[abilityID=91452].simpleDesc
   EN: Next Turn Start: gain 2 [Bullet]
   PL: Na początku następnej tury zyskuje 2 [Bullet]

356. [AI · simpleDesc] 관통 스킬의 합 위력 +1, 피해량 +5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19145].simpleDesc[abilityID=19145].simpleDesc
   EN: Pierce Skills gain Clash Power +1 and deal +5% damage
   PL: Umiejętności Kłucia zyskują Moc Starcia +1 i zadają +5% obrażeń

357. [AI · simpleDesc] 일방 공격 진행 시 관통 스킬의 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19146].simpleDesc[abilityID=191461].simpleDesc ; dataList[id=9146].simpleDesc[abilityID=91461].simpleDesc
   EN: In an unopposed attack, Pierce Skills deal +10% damage.
   PL: Przy ataku bez sprzeciwu Umiejętności Kłucia zadają +10% obrażeń.

358. [AI · simpleDesc] 합 진행 시 합 위력 +1, 관통 스킬의 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19146].simpleDesc[abilityID=19146].simpleDesc ; dataList[id=9146].simpleDesc[abilityID=9146].simpleDesc
   EN: In a Clash, Clash Power +1; Pierce Skills deal +20% damage
   PL: Podczas Starcia Moc Starcia +1; Umiejętności Kłucia zadają +20% obrażeń

359. [AI · simpleDesc] 다음 턴에 [Agility] 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19148].simpleDesc[abilityID=191481].simpleDesc ; dataList[id=9148].simpleDesc[abilityID=91481].simpleDesc
   EN: Gain 3 [Agility] next turn
   PL: Zyskuje 3 [Agility] na następną turę

360. [AI · simpleDesc] 다음 턴에 [Agility] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19148].simpleDesc[abilityID=19148].simpleDesc ; dataList[id=9148].simpleDesc[abilityID=9148].simpleDesc
   EN: Gain 1 [Agility] next turn
   PL: Zyskuje 1 [Agility] na następną turę

361. [AI · simpleDesc] 추가로 4만큼 체력을 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19149].simpleDesc[abilityID=191491].simpleDesc
   EN: Heal additional 4 HP
   PL: Dodatkowo odzyskuje 4 HP

362. [AI · simpleDesc] 3 ~ 5만큼 타격 피해를 추가로 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19149].simpleDesc[abilityID=19149].simpleDesc
   EN: Inflict 3~5 bonus Blunt damage
   PL: Zadaje dodatkowo 3 ~ 5 obrażeń Uderzenia

363. [AI · simpleDesc] [AttackUp] 2, [HitDamageUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19150].simpleDesc[abilityID=191501].simpleDesc ; dataList[id=29150].simpleDesc[abilityID=29150].simpleDesc
   EN: Gain 2 [AttackUp] and 1 [HitDamageUp]
   PL: Zyskuje 2 [AttackUp] i 1 [HitDamageUp]

364. [AI · simpleDesc] [AttackUp] 3, [HitDamageUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19150].simpleDesc[abilityID=191502].simpleDesc
   EN: Gain 3 [AttackUp] and 2 [HitDamageUp]
   PL: Zyskuje 3 [AttackUp] i 2 [HitDamageUp]

365. [AI · simpleDesc] [AttackUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19150].simpleDesc[abilityID=19150].simpleDesc ; dataList[id=9022].simpleDesc[abilityID=90221].simpleDesc
   EN: Gain 2 [AttackUp]
   PL: Zyskuje 2 [AttackUp]

366. [AI · simpleDesc] 조건에 따라 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19151].simpleDesc[abilityID=19151].simpleDesc ; dataList[id=29151].simpleDesc[abilityID=29151].simpleDesc ; dataList[id=9151].simpleDesc[abilityID=9151].simpleDesc
   EN: Conditional damage increase
   PL: Wzrost obrażeń zależnie od warunków

367. [AI · simpleDesc] 출혈 보유 아군 2명 체력 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19192].simpleDesc[abilityID=19192].simpleDesc
   EN: Heal 2 allies with Bleed
   PL: Odzyskuje HP 2 sojuszników z Krwawieniem

368. [AI · simpleDesc] 적에게 방어 레벨 감소 부여. 세븐 협회 인격은 자신의 합 위력 증가, 약점 분석 추가로 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19194].simpleDesc[abilityID=19193].simpleDesc ; dataList[id=29194].simpleDesc[abilityID=29193].simpleDesc
   EN: Inflict Defense Level Down. Seven Association Identities gain Clash Power and inflict Weakness Analyzed as well
   PL: Nakłada Spadek Poziomu Obrony na wroga. Tożsamości Stowarzyszenia Seven zyskują Wzrost Mocy Starcia i nakładają Analizę Słabości

369. [AI · simpleDesc] 위력 증가 1 얻음, 출혈을 부여할 때마다 호흡 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19195].simpleDesc[abilityID=191951].simpleDesc ; dataList[id=29195].simpleDesc[abilityID=291951].simpleDesc ; dataList[id=9195].simpleDesc[abilityID=91951].simpleDesc
   EN: Gain 1 Power Up; gain Poise when inflicting Bleed
   PL: Zyskuje Wzrost Mocy 1; zyskuje Oddech przy nakładaniu Krwawienia

370. [AI · simpleDesc] 합 위력 +1, 적중시 공격 레벨 감소 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19195].simpleDesc[abilityID=19195].simpleDesc ; dataList[id=29195].simpleDesc[abilityID=29195].simpleDesc ; dataList[id=9195].simpleDesc[abilityID=9195].simpleDesc
   EN: Clash Power +1, inflict Offense Level Down On Hit
   PL: Moc Starcia +1, nakłada Spadek Poziomu Ataku przy trafieniu

371. [AI · simpleDesc] 호흡 위력 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19198].simpleDesc[abilityID=191981].simpleDesc ; dataList[id=29198].simpleDesc[abilityID=291981].simpleDesc ; dataList[id=9198].simpleDesc[abilityID=91981].simpleDesc
   EN: Gain Poise Potency
   PL: Zyskuje Moc Oddechu

372. [AI · simpleDesc] 속박 부여, 섕크 인격은 추가로 신속 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19198].simpleDesc[abilityID=19198].simpleDesc ; dataList[id=29198].simpleDesc[abilityID=29198].simpleDesc ; dataList[id=9198].simpleDesc[abilityID=9198].simpleDesc
   EN: Inflict Bind; Cinq Assoc. Identities gain Haste as well
   PL: Nakłada Spętanie; Tożsamości Stowarzyszenia Cinq dodatkowo zyskują Pośpiech

373. [AI · simpleDesc] 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19199].simpleDesc[abilityID=191991].simpleDesc ; dataList[id=9196].simpleDesc[abilityID=9196].simpleDesc ; dataList[id=9199].simpleDesc[abilityID=91991].simpleDesc
   EN: Gain Offense Level Up
   PL: Zyskuje Wzrost Poziomu Ataku

374. [AI · simpleDesc] 공격 레벨 증가, 코인 수 2개 이하의 스킬은 추가로 합 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19199].simpleDesc[abilityID=19199].simpleDesc ; dataList[id=29199].simpleDesc[abilityID=29199].simpleDesc ; dataList[id=9199].simpleDesc[abilityID=9199].simpleDesc
   EN: Offense Level Up; Skills with 2 Coins or fewer gain Clash Power
   PL: Wzrost Poziomu Ataku; Umiejętności z 2 monetami lub mniej zyskują dodatkowo Moc Starcia

375. [AI · simpleDesc] 다음 턴에 버린 스킬의 등급만큼 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19202].simpleDesc[abilityID=192021].simpleDesc ; dataList[id=29202].simpleDesc[abilityID=292021].simpleDesc ; dataList[id=9202].simpleDesc[abilityID=92021].simpleDesc
   EN: Gain (rank of the Discarded Skill) Offense Level Up
   PL: Zyskuje Wzrost Poziomu Ataku równy Rangi odrzuconej Umiejętności

376. [AI · simpleDesc] 다음 턴에 방어 레벨 감소 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=19202].simpleDesc[abilityID=19202].simpleDesc ; dataList[id=29202].simpleDesc[abilityID=29202].simpleDesc ; dataList[id=9202].simpleDesc[abilityID=9202].simpleDesc
   EN: Inflict Defense Level Down next turn
   PL: Nakłada Spadek Poziomu Obrony na następną turę

377. [AI · simpleDesc] [Combustion] 위력 8 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29001].simpleDesc[abilityID=290011].simpleDesc
   EN: Randomly inflict 8 [Combustion] Potency
   PL: Losowo dzieli 8 Moc [Combustion] między wszystkich wrogów

378. [AI · simpleDesc] [Combustion] 위력 5 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29001].simpleDesc[abilityID=29001].simpleDesc ; dataList[id=9001].simpleDesc[abilityID=90011].simpleDesc
   EN: Randomly inflict 5 [Combustion] Potency
   PL: Losowo dzieli 5 Moc [Combustion] między wszystkich wrogów

379. [AI · simpleDesc] [Combustion] 위력 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29003].simpleDesc[abilityID=29003].simpleDesc ; dataList[id=9009].simpleDesc[abilityID=9009].simpleDesc
   EN: Inflict 3 [Combustion] Potency
   PL: Nakłada 3 Moc [Combustion]

380. [AI · simpleDesc] [Laceration] 위력 5, [Laceration] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29005].simpleDesc[abilityID=29005].simpleDesc ; dataList[id=29089].simpleDesc[abilityID=29089#2].simpleDesc
   EN: Inflict 5 [Laceration] Potency and +1 [Laceration] Count
   PL: Nakłada 5 Moc [Laceration] i +1 Licznika [Laceration]

381. [AI · simpleDesc] 대상의 [Combustion] 위력이 2.5배로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29009].simpleDesc[abilityID=290091].simpleDesc
   EN: [Combustion] Potency on target x2.5
   PL: Moc [Combustion] celu rośnie 2.5 razy

382. [AI · simpleDesc] [Burst] 위력 5 부여, [Burst] 횟수 1 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29013].simpleDesc[abilityID=90131].simpleDesc
   EN: Inflict 5 [Burst] Potency and +1 [Burst] Count
   PL: Nakłada 5 Moc [Burst] i +1 Licznika [Burst]

383. [AI · simpleDesc] 피해량 30% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29015].simpleDesc[abilityID=290151].simpleDesc
   EN: Deal +30% damage
   PL: Zadaje +30% obrażeń

384. [AI · simpleDesc] 피해량 15% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29015].simpleDesc[abilityID=29015].simpleDesc
   EN: Deal +15% damage
   PL: Zadaje +15% obrażeń

385. [AI · simpleDesc] [Vibration] 위력 8 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29016].simpleDesc[abilityID=29016].simpleDesc
   EN: Randomly inflict 8 [Vibration] Potency
   PL: Losowo dzieli 8 Moc [Vibration] między wszystkich wrogów

386. [AI · simpleDesc] [Laceration] 위력 (12+흐트러짐 단계x6) 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29020].simpleDesc[abilityID=29020].simpleDesc
   EN: Inflict (12 + Stagger Level x 6) [Laceration] Potency
   PL: Nakłada (12+poziom Przełamania x 6) Moc [Laceration]

387. [AI · simpleDesc] [Burst] 위력 3, [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29023].simpleDesc[abilityID=290231].simpleDesc
   EN: Inflict 3 [Burst] Potency and +2 [Burst] Count
   PL: Nakłada 3 Moc [Burst] i +2 Liczniki [Burst]

388. [AI · simpleDesc] [Burst] 위력 3, [Burst] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29023].simpleDesc[abilityID=29023].simpleDesc
   EN: Inflict 3 [Burst] Potency and +1 [Burst] Count
   PL: Nakłada 3 Moc [Burst] i +1 Licznika [Burst]

389. [AI · simpleDesc] 가하는 피해량 25% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29027].simpleDesc[abilityID=290271].simpleDesc
   EN: Deal +25% damage
   PL: Zadaje +25% obrażeń

390. [AI · simpleDesc] 5만큼 정신력 피해
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29027].simpleDesc[abilityID=29027].simpleDesc
   EN: Deal 5 SP damage
   PL: Zadaje 5 obrażeń Poczytalności

391. [AI · simpleDesc] [Vibration] 위력 5, [Vibration] 횟수 5 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29031].simpleDesc[abilityID=29031].simpleDesc
   EN: Inflict 5 [Vibration] Potency and +5 [Vibration] Count.
   PL: Nakłada 5 Moc [Vibration] i +5 Liczniki [Vibration].

392. [AI · simpleDesc] 5만큼 질투 피해, [ResultReduction] 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29035].simpleDesc[abilityID=290351].simpleDesc
   EN: Inflict 5 Envy damage. Inflict 2 [ResultReduction].
   PL: Zadaje 5 obrażeń Zazdrości, nakłada 2 [ResultReduction]

393. [AI · simpleDesc] 5만큼 질투 피해
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29035].simpleDesc[abilityID=29035].simpleDesc
   EN: Inflict 5 Envy damage
   PL: Zadaje 5 obrażeń Zazdrości

394. [AI · simpleDesc] 최대 체력 30%만큼 고정 피해
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29036].simpleDesc[abilityID=29036].simpleDesc
   EN: Deal 30% of Max HP as fixed damage
   PL: Zadaje obrażenia stałe równe 30% Maks. HP

395. [AI · simpleDesc] 공격 레벨 3 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29041].simpleDesc[abilityID=290411].simpleDesc
   EN: Offense Level +3
   PL: Poziom Ataku +3

396. [AI · simpleDesc] [Laceration] 위력 수치 2.5배로 적용
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29042].simpleDesc[abilityID=29042].simpleDesc
   EN: Inflict x2.5 [Laceration] Potency
   PL: Nakłada 2.5 razy mocniej Moc [Laceration]

397. [AI · simpleDesc] [Vibration] 위력 4 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29044].simpleDesc[abilityID=290441].simpleDesc
   EN: Inflict 4 [Vibration] Potency
   PL: Nakłada 4 Moc [Vibration]

398. [AI · name] 가시 올가미++
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29047].name
   EN: Barbed Lasso++
   PL: Kolczasta Pętla++

399. [AI · simpleDesc] [Burst] 위력 5, [Burst] 횟수 4 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29047].simpleDesc[abilityID=290471].simpleDesc
   EN: Inflict 5 [Burst] Potency and +4 [Burst] Count
   PL: Nakłada 5 Moc [Burst] i +4 Liczniki [Burst]

400. [AI · simpleDesc] (현재 속도 +2)만큼 [Burst] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29047].simpleDesc[abilityID=29047].simpleDesc
   EN: Inflict [Burst] Potency by (Speed + 2)
   PL: Nakłada Moc [Burst] równą (Szybkości + 2)

401. [AI · simpleDesc] [Laceration] 위력 3, [Laceration] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29048].simpleDesc[abilityID=290481].simpleDesc
   EN: Inflict 3 [Laceration] Potency and +2 [Laceration] Count
   PL: Nakłada 3 Moc [Laceration] i +2 Liczniki [Laceration]

402. [AI · simpleDesc] [Sinking] 위력 3, [Sinking] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29049].simpleDesc[abilityID=290491].simpleDesc
   EN: Inflict 3 [Sinking] Potency and +3 [Sinking] Count
   PL: Nakłada 3 Moc [Sinking] i +3 Liczniki [Sinking]

403. [AI · simpleDesc] [Sinking] 위력 4, [Sinking] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29049].simpleDesc[abilityID=29049].simpleDesc
   EN: Inflict 4 [Sinking] Potency and +3 [Sinking] Count
   PL: Nakłada 4 Moc [Sinking] i +3 Liczniki [Sinking]

404. [AI · simpleDesc] 공격 레벨과 방어 레벨이 이번 턴 동안 ([Laceration] 위력 / 2)만큼 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29050].simpleDesc[abilityID=290501].simpleDesc
   EN: Offense Level and Defense Level reduced by ([Laceration] Potency/2) for the turn
   PL: Traci Poziom Ataku i Poziom Obrony równy (Moc [Laceration]/2) w tej turze

405. [AI · simpleDesc] [Laceration] 위력 4, [Laceration] 횟수 20 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29050].simpleDesc[abilityID=29050].simpleDesc
   EN: Inflict 4 [Laceration] Potency and +20 [Laceration] Count
   PL: Nakłada 4 Moc [Laceration] i +20 Liczników [Laceration]

406. [AI · simpleDesc] [Breath] 위력 4, [Breath] 횟수 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29051].simpleDesc[abilityID=290511].simpleDesc
   EN: Gain 4 [Breath] Potency and +2 [Breath] Count
   PL: Zyskuje 4 Moc [Breath] i +2 Liczniki [Breath]

407. [AI · simpleDesc] [Breath] 위력 수치 2배로 적용
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29051].simpleDesc[abilityID=29051].simpleDesc
   EN: [Breath] Potency gained x2
   PL: Zyskuje 2 razy mocniej Moc [Breath]

408. [AI · simpleDesc] [Charge] 횟수 5 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29052].simpleDesc[abilityID=290521].simpleDesc ; dataList[id=29072].simpleDesc[abilityID=29072].simpleDesc ; dataList[id=9072].simpleDesc[abilityID=90721].simpleDesc ; dataList[id=9075].simpleDesc[abilityID=90751].simpleDesc
   EN: Gain +5 [Charge] Count
   PL: Zyskuje +5 Liczniki [Charge]

409. [AI · simpleDesc] [Combustion] 위력 4, [Combustion] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29053].simpleDesc[abilityID=290531].simpleDesc
   EN: Inflict 4 [Combustion] Potency and +3 [Combustion] Count
   PL: Nakłada 4 Moc [Combustion] i +3 Liczniki [Combustion]

410. [AI · simpleDesc] [Combustion] 위력 8, [Combustion] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29053].simpleDesc[abilityID=29053].simpleDesc
   EN: Inflict 8 [Combustion] Potency and +3 [Combustion] Count
   PL: Nakłada 8 Moc [Combustion] i +3 Liczniki [Combustion]

411. [AI · simpleDesc] [VibrationExplosion] 효과 2회 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29055].simpleDesc[abilityID=290551].simpleDesc
   EN: Trigger 2 [VibrationExplosion]
   PL: Wywołuje [VibrationExplosion] 2 razy

412. [AI · simpleDesc] [Vibration] 위력 (5 + 현재 턴 x 2), [Vibration] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29055].simpleDesc[abilityID=29055].simpleDesc
   EN: Inflict (5 + Current Turn Count x 2) [Vibration] Potency and +3 [Vibration] Count
   PL: Nakłada (5 + bieżąca tura x 2) Moc [Vibration] i 3 Liczniki [Vibration]

413. [AI · simpleDesc] ([Burst] 위력 x [Burst] 횟수)만큼 탐식 체력 피해
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29060].simpleDesc[abilityID=290601].simpleDesc
   EN: Inflict ([Burst] Potency x [Burst] Count) Gluttony HP damage
   PL: Zadaje (Moc [Burst] x Liczniki [Burst]) obrażeń Obżarstwa HP

414. [AI · simpleDesc] [Burst] 위력 6, [Burst] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29060].simpleDesc[abilityID=29060].simpleDesc
   EN: Inflict 6 [Burst] Potency and +3 [Burst] Count
   PL: Nakłada 6 Moc [Burst] i +3 Liczniki [Burst]

415. [AI · simpleDesc] [Agility] 4, [ResultEnhancement] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29062].simpleDesc[abilityID=290621].simpleDesc
   EN: Gain 4 [Agility] and 1 [ResultEnhancement]
   PL: Zyskuje 4 [Agility] i 1 [ResultEnhancement]

416. [AI · simpleDesc] [Agility] 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29062].simpleDesc[abilityID=29062].simpleDesc
   EN: Gain 3 [Agility]
   PL: Zyskuje 3 [Agility]

417. [AI · desc] 웨이브 첫 턴 시작 시, 모든 아군이 [Breath] 위력 5 얻고 <style="upgradeHighlight">[Breath] 횟수 5 증가.</style>\n\n<style="upgradeHighlight">오만 공명을 발동하였다면</style> 전투 시작 시, 모든 아군이 [Breath] 위력 3 얻고 <style="upgradeHighlight">[Breath] 횟수 3 증가.</style>\n- [중첩 발동 불가] 흉통 료슈 E.G.O의 패시브 「숨」 발동 시, 이 효과가 발동하지 않음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29066].desc
   EN: First Turn Start of a wave: all allies gain 5 [Breath] Potency and <style="upgradeHighlight">+5 [Breath] Count</style>.\n\nWhen activating <style="upgradeHighlight">Pride Resonance</style>, all allies gain 3 [Breath] Potency and <style="upgradeHighlight">+3 [Breath] Count</style> at Combat Start.\n- [Cannot Stack] When Thoracalgia Ryōshū E.G.O Passive 「Breath」 activates, this effect does not activate
   PL: Na pierwszym początku tury fali wszyscy sojusznicy zyskują 5 Moc [Breath] i <style="upgradeHighlight">+5 Liczniki [Breath].</style>\n\n<style="upgradeHighlight">Przy wywołaniu Rezonansu Pychy</style>, na początku walki wszyscy sojusznicy zyskują 3 Moc [Breath] i <style="upgradeHighlight">+3 Liczniki [Breath].</style>\n- [Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O 「Oddech」 Tożsamości Ból w Piersi Ryōshū

418. [AI · simpleDesc] [Breath] 위력 3 얻음, [Breath] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29066].simpleDesc[abilityID=290661].simpleDesc
   EN: Gain 3 [Breath] Potency and +3 [Breath] Count
   PL: Zyskuje 3 Moc [Breath], +3 Liczniki [Breath]

419. [AI · simpleDesc] [Breath] 위력 5 얻음, [Breath] 횟수 5 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29066].simpleDesc[abilityID=29066].simpleDesc
   EN: Gain 5 [Breath] Potency and +5 [Breath] Count
   PL: Zyskuje 5 Moc [Breath], +5 Liczniki [Breath]

420. [AI · simpleDesc] [AttackDmgUp] 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29069].simpleDesc[abilityID=290691].simpleDesc ; dataList[id=9010].simpleDesc[abilityID=90101].simpleDesc
   EN: Gain 3 [AttackDmgUp]
   PL: Zyskuje 3 [AttackDmgUp]

421. [AI · simpleDesc] [AttackUp] 15 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29070].simpleDesc[abilityID=29070].simpleDesc
   EN: Gain 15 [AttackUp]
   PL: Zyskuje 15 [AttackUp]

422. [AI · simpleDesc] [Charge] 횟수 7 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29072].simpleDesc[abilityID=290721].simpleDesc
   EN: Gain +7 [Charge] Count
   PL: Zyskuje +7 Liczniki [Charge]

423. [AI · simpleDesc] [Breath] 위력 4, [Breath] 횟수 4 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29073].simpleDesc[abilityID=290731].simpleDesc
   EN: Gain 4 [Breath] Potency and +4 [Breath] Count
   PL: Zyskuje 4 Moc [Breath], +4 Liczniki [Breath]

424. [AI · simpleDesc] [Sinking] 위력 3 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29074].simpleDesc[abilityID=290741].simpleDesc
   EN: Inflict 3 [Sinking] Potency between all enemies
   PL: Losowo dzieli 3 Moc [Sinking] między wszystkich wrogów

425. [AI · simpleDesc] [Sinking] 위력 4, [Sinking] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29074].simpleDesc[abilityID=29074].simpleDesc
   EN: Inflict 4 [Sinking] Potency and +1 [Sinking] Count
   PL: Nakłada 4 Moc [Sinking] i +1 Licznika [Sinking]

426. [AI · simpleDesc] [Charge] 횟수 8 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29075].simpleDesc[abilityID=290751].simpleDesc
   EN: Gain +8 [Charge] Count
   PL: Zyskuje +8 Liczniki [Charge]

427. [AI · simpleDesc] 인격 레벨 10 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29082].simpleDesc[abilityID=29082].simpleDesc
   EN: Identity Level +10
   PL: Poziom Tożsamości +10

428. [AI · simpleDesc] [Binding] 2, [Paralysis] 1, [DefenseDown] 4 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29086].simpleDesc[abilityID=290861].simpleDesc
   EN: Inflict 2 [Binding], 1 [Paralysis], and 4 [DefenseDown].
   PL: Nakłada 2 [Binding], 1 [Paralysis] i 4 [DefenseDown].

429. [AI · simpleDesc] [Binding] 2, [DefenseDown] 3 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29086].simpleDesc[abilityID=29086].simpleDesc
   EN: Inflict 2 [Binding] and 3 [DefenseDown].
   PL: Nakłada 2 [Binding] i 3 [DefenseDown].

430. [AI · simpleDesc] [Vulnerable] 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29091].simpleDesc[abilityID=29091].simpleDesc
   EN: Inflict 2 [Vulnerable]
   PL: Nakłada 2 [Vulnerable].

431. [AI · simpleDesc] [AttackDmgUp] 1, [Agility] 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29093].simpleDesc[abilityID=29093].simpleDesc
   EN: Apply 1 [AttackDmgUp] and 1 [Agility]
   PL: Nakłada 1 [AttackDmgUp] i 1 [Agility].

432. [AI · simpleDesc] [Sinking] 횟수 (10+등장한 적의 수x4)만큼 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29095].simpleDesc[abilityID=29095].simpleDesc
   EN: Randomly inflict (10 + (# of enemies x 4)) [Sinking] Count
   PL: Losowo dzieli (10+liczba wrogów x 4) Liczniki [Sinking]

433. [AI · simpleDesc] [Breath] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29097].simpleDesc[abilityID=290971].simpleDesc
   EN: Apply 3 [Breath]
   PL: Nakłada 3 Liczniki [Breath]

434. [AI · simpleDesc] [Breath] 위력 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29097].simpleDesc[abilityID=29097].simpleDesc
   EN: Apply 3 [Breath] Potency
   PL: Nakłada 3 Moc [Breath]

435. [AI · simpleDesc] [ChargeForceField] 7 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29099].simpleDesc[abilityID=29099].simpleDesc
   EN: Gain 7 [ChargeForceField].
   PL: Zyskuje 7 [ChargeForceField].

436. [AI · simpleDesc] 합 승리 시, (남은 코인 수+1)만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29101].simpleDesc[abilityID=29101].simpleDesc
   EN: Clash Win: Inflict (# of remaining Coins + 1) [Combustion] Potency on the target
   PL: Wygrane Starcie: nakłada (pozostałe monety+1) Moc [Combustion] na wroga

437. [AI · simpleDesc] [Combustion] 부여하는 스킬로 입히는 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29102].simpleDesc[abilityID=29102].simpleDesc
   EN: Deal +20% damage with Skills that inflict [Combustion]
   PL: Zadaje +20% obrażeń Umiejętnościami z [Combustion]

438. [AI · simpleDesc] [Combustion] 또는 특수 화상에 걸린 적에게 스킬 효과로 [Combustion] 위력이나 횟수 또는 특수 화상을 부여할 경우, 다음 턴에 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29103].simpleDesc[abilityID=29103].simpleDesc
   EN: When inflicting [Combustion] Potency, Count, or 'Unique Burn' with a Skill effect to an enemy that has [Combustion] or 'Unique Burn', gain 1 [Agility] next turn.
   PL: Przy nakładaniu Moc/Licznika [Combustion] lub Szczególnego Podpalenia Umiejętnością wrogowi w stanie [Combustion] lub Szczególnego Podpalenia zyskuje 1 [Agility] na następną turę.

439. [AI · simpleDesc] 모든 적이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] 2, [AttackDmgUp] 1, [AttackUp] 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29106].simpleDesc[abilityID=29106].simpleDesc
   EN: If all enemies have [Laceration], all allies gain 2 [Agility], 1 [AttackDmgUp], and 2 [AttackUp] next turn.
   PL: Gdy wszyscy wrogowie mają [Laceration], sojusznicy zyskują 2 [Agility], 1 [AttackDmgUp] i 2 [AttackUp] na następną turę.

440. [AI · simpleDesc] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29107].simpleDesc[abilityID=29107].simpleDesc
   EN: When dealing damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal +20% damage
   PL: Gdy zadaje obrażenia Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie, zadaje +20% obrażeń

441. [AI · simpleDesc] 조건 만족시, 메인 공격 대상의 [Laceration] 횟수가 3 이상이면 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29108].simpleDesc[abilityID=29108].simpleDesc
   EN: If conditions are met: deal +20% damage if the main target has 3+ [Laceration] Count
   PL: Przy spełnionych warunkach: +20% obrażeń gdy główny cel ma co najmniej 3 Liczników [Laceration]

442. [AI · simpleDesc] 합 승리 시, 남은 코인 수만큼 [Vibration] 위력과 (남은 코인 수/2)만큼 [Vibration] 횟수 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29112].simpleDesc[abilityID=29110].simpleDesc
   EN: Clash Win: Inflict (# of remaining Coins) [Vibration] Potency and (# of remaining Coins/2) [Vibration] Count on the target.
   PL: Wygrane Starcie: nakłada (pozostałe monety) Moc [Vibration] i (pozostałe monety/2) Liczniki [Vibration] na wroga.

443. [AI · simpleDesc] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x12.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].simpleDesc[abilityID=291131].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 12.5)% damage with the Skill
   PL: Przy spełnionych warunkach: zadaje +(poziom Przełamania x 12.5)% obrażeń Umiejętnością

444. [AI · simpleDesc] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x25)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].simpleDesc[abilityID=291132].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 25)% damage with the Skill
   PL: Przy spełnionych warunkach: zadaje +(poziom Przełamania x 25)% obrażeń Umiejętnością

445. [AI · simpleDesc] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬의 공격 레벨 +3.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29113].simpleDesc[abilityID=29113].simpleDesc
   EN: Skills that apply [Vibration] Potency or Count gain Offense Level +3
   PL: Umiejętności nakładające Moc [Vibration] lub Licznik [Vibration] zyskują Poziom Ataku +3.

446. [AI · simpleDesc] 조건 만족시, 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29117].simpleDesc[abilityID=291171].simpleDesc
   EN: If conditions are met: deal +20% damage
   PL: Przy spełnionych warunkach: zadaje +20% obrażeń

447. [AI · simpleDesc] 조건 만족시, 다음 턴에 [Agility] 1 ~ 2 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29117].simpleDesc[abilityID=29117].simpleDesc
   EN: If conditions are met: gain 1~2 [Agility] next turn.
   PL: Przy spełnionych warunkach: zyskuje 1 ~ 2 [Agility] na następną turę.

448. [AI · simpleDesc] [Burst] 위력 6, [Burst] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29119].simpleDesc[abilityID=291191].simpleDesc
   EN: Inflict 6 [Burst] Potency and +3 [Burst] Count
   PL: Nakłada 6 Moc [Burst] i 3 Liczniki [Burst]

449. [AI · simpleDesc] 대상 적에게 [Burst] 위력 4, [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29119].simpleDesc[abilityID=29119].simpleDesc
   EN: Inflict 4 [Burst] Potency and +2 [Burst] Count on the target
   PL: Nakłada 4 Moc [Burst] i 2 Liczniki [Burst] na wroga

450. [AI · simpleDesc] 효과가 강화되어 합 위력 +1, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29122].simpleDesc[abilityID=291221].simpleDesc
   EN: Gain Clash Power +1 and deal +15% damage instead
   PL: Efekt wzmocniony: Moc Starcia +1, zadaje +15% obrażeń

451. [AI · simpleDesc] 공격 스킬의 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29122].simpleDesc[abilityID=29122].simpleDesc
   EN: Attack Skills deal +10% damage
   PL: Umiejętności ataku zadają +10% obrażeń

452. [AI · simpleDesc] 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치+10)%, 정신력이 -15 미만일 경우에는 피해량 +25%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29123].simpleDesc[abilityID=291231].simpleDesc
   EN: At -15 or higher SP, reduce SP to -15 and deal +(amount of lost SP + 10)% damage; if already at less than -15 SP, deal +25% damage
   PL: Przy Poczytalności -15 lub wyższej Poczytalność spada do -15 i zadaje +(utrata Poczytalności+10)% obrażeń; poniżej -15 zadaje +25% obrażeń

453. [AI · simpleDesc] 정신력이 최대일 경우에는 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29123].simpleDesc[abilityID=29123].simpleDesc
   EN: At max SP, deal +12.5% damage
   PL: Przy maksymalnej Poczytalności zadaje +12.5% obrażeń

454. [AI · simpleDesc] 정신력이 제일 낮은 무작위 적 하나에게 [Sinking] 4, [Sinking] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29124].simpleDesc[abilityID=29124].simpleDesc
   EN: Inflict 4 [Sinking] Potency and +3 [Sinking] Count against 1 random enemy with the least SP
   PL: Nakłada 4 Moc [Sinking] i 3 Liczniki [Sinking] na 1 losowego wroga z najniższą Poczytalnością

455. [AI · simpleDesc] 다음 턴에 [Agility] 2, [AttackDmgUp] 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29127].simpleDesc[abilityID=29127].simpleDesc
   EN: Apply 2 [Agility] and 1 [AttackDmgUp] next turn
   PL: Nakłada 2 [Agility] i 1 [AttackDmgUp] na następną turę

456. [AI · simpleDesc] 속도가 제일 빠른 아군 하나가 [Breath] 위력 4, [Breath] 횟수 4 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29128].simpleDesc[abilityID=29128].simpleDesc
   EN: 1 fastest ally gains 4 [Breath] Potency and 4 [Breath] Count
   PL: 1 sojusznik z największą Szybkością zyskuje 4 Moc [Breath] i 4 Liczniki [Breath]

457. [AI · simpleDesc] 다음 턴에 방어 레벨 감소 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29129].simpleDesc[abilityID=29129].simpleDesc
   EN: Inflict 1 Defense Level Down next turn
   PL: Nakłada Spadek Poziomu Obrony 1 na następną turę

458. [AI · simpleDesc] 다음 턴 시작 시 [AttackDmgUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29132].simpleDesc[abilityID=291321].simpleDesc
   EN: Gain 2 [AttackDmgUp] next Turn Start
   PL: Zyskuje 2 [AttackDmgUp] na początku następnej tury

459. [AI · simpleDesc] 다음 턴 시작 시 [Charge] 횟수 4 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29132].simpleDesc[abilityID=29132].simpleDesc
   EN: Gain +4 [Charge] Count next Turn Start
   PL: Zyskuje +4 Liczniki [Charge] na początku następnej tury

460. [AI · simpleDesc] 소모한 ([Charge] 횟수+2)만큼 체력과 정신력을 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29133].simpleDesc[abilityID=29133].simpleDesc
   EN: Heal HP and SP equal to (the amount of [Charge] Count consumed + 2)
   PL: Odzyskuje HP i Poczytalność równe (zużyte Liczniki [Charge]+2)

461. [AI · simpleDesc] 다음 턴에 [ChargeForceField] 4 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29134].simpleDesc[abilityID=291341].simpleDesc
   EN: Apply 4 [ChargeForceField] next turn
   PL: Nakłała 4 [ChargeForceField] na następną turę

462. [AI · simpleDesc] 스킬 1 합 위력 +1, 피해량 +25%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29134].simpleDesc[abilityID=29134].simpleDesc
   EN: Skill 1 gains Clash Power +1 and deals +25% damage
   PL: Umiejętność 1 zyskuje Moc Starcia +1 i zadaje +25% obrażeń

463. [AI · simpleDesc] 참격 스킬의 합 위력 +1, 피해량 +30%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29139].simpleDesc[abilityID=29139#2].simpleDesc
   EN: Slash Skills gain Clash Power +1 and deal +30% damage
   PL: Umiejętności Cięcia zyskują Moc Starcia +1 i zadają +30% obrażeń

464. [AI · simpleDesc] 참격 스킬의 합 위력 +1, 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29139].simpleDesc[abilityID=29139].simpleDesc ; dataList[id=9139].simpleDesc[abilityID=91391].simpleDesc
   EN: Slash Skills gain Clash Power +1 and deal +20% damage
   PL: Umiejętności Cięcia zyskują Moc Starcia +1 i zadają +20% obrażeń

465. [AI · simpleDesc] 최대 체력의 상한선이 49%로 고정되는 대신 받는 피해량과 회복량 75% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29140].simpleDesc[abilityID=291401].simpleDesc
   EN: HP gets capped to 49% of Max HP. In return, take 75% less damage and receive 75% reduced heal.
   PL: Maks. HP ograniczone do 49%; w zamian 75% mniej otrzymywanych obrażeń i 75% mniej leczenia

466. [AI · simpleDesc] 참격 스킬의 피해량 +(50/남은 코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29141].simpleDesc[abilityID=291411].simpleDesc
   EN: Slash Skills deal +(50/# of remaining Coins)% damage
   PL: Umiejętności Cięcia zadają +(50/pozostałe monety)% obrażeń

467. [AI · simpleDesc] 참격 스킬의 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29141].simpleDesc[abilityID=29141].simpleDesc
   EN: Slash Skills deal +12.5% damage
   PL: Umiejętności Cięcia zadają +12.5% obrażeń

468. [AI · simpleDesc] 관통 스킬의 합 위력 +1, 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29145].simpleDesc[abilityID=29145].simpleDesc
   EN: Pierce Skills gain Clash Power +1 and deal +10% damage
   PL: Umiejętności Kłucia zyskują Moc Starcia +1 i zadają +10% obrażeń

469. [AI · simpleDesc] 일방 공격 진행 시 관통 스킬의 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29146].simpleDesc[abilityID=291461].simpleDesc
   EN: In an unopposed attack, Pierce Skills deal +12.5% damage.
   PL: Przy ataku bez sprzeciwu Umiejętności Kłucia zadają +12.5% obrażeń.

470. [AI · simpleDesc] 합 진행 시 합 위력 +1, 관통 스킬의 피해량 +25%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29146].simpleDesc[abilityID=29146].simpleDesc
   EN: In a Clash, Clash Power +1; Pierce Skills deal +25% damage
   PL: Podczas Starcia Moc Starcia +1; Umiejętności Kłucia zadają +25% obrażeń

471. [AI · simpleDesc] 다음 턴에 [Agility] 3, [HitDamageUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29148].simpleDesc[abilityID=291481].simpleDesc
   EN: Gain 3 [Agility] and 2 [HitDamageUp] next turn
   PL: Zyskuje 3 [Agility] i 2 [HitDamageUp] na następną turę

472. [AI · simpleDesc] 다음 턴에 [Agility] 1, [HitDamageUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29148].simpleDesc[abilityID=29148].simpleDesc
   EN: Gain 1 [Agility] and 1 [HitDamageUp] next turn
   PL: Zyskuje 1 [Agility] i 1 [HitDamageUp] na następną turę

473. [AI · simpleDesc] 6만큼 체력을 회복.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29149].simpleDesc[abilityID=291491].simpleDesc
   EN: Heal additional 6 HP.
   PL: Odzyskuje 6 HP.

474. [AI · simpleDesc] 5 ~ 7만큼 타격 피해를 추가로 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29149].simpleDesc[abilityID=29149].simpleDesc
   EN: Inflict 5~7 bonus Blunt damage
   PL: Zadaje dodatkowo 5 ~ 7 obrażeń Uderzenia

475. [AI · simpleDesc] [AttackUp] 2, [HitDamageUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29150].simpleDesc[abilityID=291501].simpleDesc ; dataList[id=9150].simpleDesc[abilityID=91502].simpleDesc
   EN: Gain 2 [AttackUp] and 2 [HitDamageUp]
   PL: Zyskuje 2 [AttackUp] i 2 [HitDamageUp]

476. [AI · simpleDesc] [AttackUp] 3, [HitDamageUp] 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29150].simpleDesc[abilityID=291502].simpleDesc
   EN: Gain 3 [AttackUp] and 3 [HitDamageUp]
   PL: Zyskuje 3 [AttackUp] i 3 [HitDamageUp]

477. [AI · simpleDesc] 합 위력 증가, 스킬 피해량 +20%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29194].simpleDesc[abilityID=291931].simpleDesc
   EN: Clash Power Up, deal +20% damage
   PL: Wzrost Mocy Starcia, zadaje +20% obrażeń

478. [AI · simpleDesc] 합 위력 증가, 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=29199].simpleDesc[abilityID=291991].simpleDesc
   EN: Gain Clash Power and Offense Level Up
   PL: Zyskuje Moc Starcia i Wzrost Poziomu Ataku

479. [AI · simpleDesc] [Combustion] 위력 3 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9001].simpleDesc[abilityID=9001].simpleDesc
   EN: Randomly inflict 3 [Combustion] Potency
   PL: Losowo dzieli 3 Moc [Combustion] między wszystkich wrogów

480. [AI · simpleDesc] 보유한 모든 스킬 속성 E.G.O 자원 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9002].simpleDesc[abilityID=90021].simpleDesc
   EN: +1 E.G.O resource for all Skill Affinities of the user
   PL: +1 zasób E.G.O wszystkich atrybutów Umiejętności posiadacza

481. [AI · simpleDesc] 사용한 스킬 속성 E.G.O 자원 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9002].simpleDesc[abilityID=9002].simpleDesc
   EN: +1 E.G.O resource of the used Skill’s Affinity
   PL: +1 zasób E.G.O atrybutu użytej Umiejętności

482. [AI · simpleDesc] 잃은 체력 25%만큼 체력 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9004].simpleDesc[abilityID=90041].simpleDesc
   EN: Heal 25% of missing HP
   PL: Odzyskuje HP równy 25% brakującego HP

483. [AI · simpleDesc] 잃은 체력 12.5%만큼 체력을 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9004].simpleDesc[abilityID=9004].simpleDesc
   EN: Heal 12.5% of missing HP
   PL: Odzyskuje HP równy 12.5% brakującego HP

484. [AI · simpleDesc] [Laceration] 위력 4 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9005].simpleDesc[abilityID=9005].simpleDesc ; dataList[id=9089].simpleDesc[abilityID=9089#2].simpleDesc
   EN: Inflict 4 [Laceration] Potency
   PL: Nakłada 4 Moc [Laceration]

485. [AI · simpleDesc] 직전 턴에 사용하지 않은 모든 속성 E.G.O 자원 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9006].simpleDesc[abilityID=90061].simpleDesc
   EN: +1 E.G.O resource to all Affinities not used in the previous turn
   PL: +1 zasobów E.G.O wszystkich atrybutów nieużytych w poprzedniej turze

486. [AI · simpleDesc] 직전 턴에 사용하지 않은 무작위 속성 E.G.O 자원 중 하나 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9006].simpleDesc[abilityID=9006].simpleDesc
   EN: +1 E.G.O resource of a random Affinity not used in the previous turn
   PL: +1 losowego zasobu E.G.O atrybutu nieużytego w poprzedniej turze

487. [AI · simpleDesc] 처음으로 적에게 피해를 입힌 공격 스킬의 피해량 절반만큼 고정 피해
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9007].simpleDesc[abilityID=90071].simpleDesc ; dataList[id=9007].simpleDesc[abilityID=9007].simpleDesc
   EN: The first Attack Skill to deal damage to an enemy deals fixed damage by half of the damage dealt
   PL: Zadaje obrażenia stałe równe połowie obrażeń pierwszej Umiejętności ataku, która trafiła wroga

488. [AI · simpleDesc] [Laceration] 위력 1 부여. 다음 턴까지 [DefenseDown] 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9008].simpleDesc[abilityID=9008].simpleDesc
   EN: Inflict 1 [Laceration] Potency. Inflict 2 [DefenseDown] until the end of the next turn
   PL: Nakłada 1 Moc [Laceration]. Nakłada 2 [DefenseDown] do końca następnej tury

489. [AI · simpleDesc] 스킬 위력 +2
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9011].simpleDesc[abilityID=9011].simpleDesc
   EN: Skill Power +2
   PL: Moc Umiejętności +2

490. [AI · simpleDesc] 타격 스킬 위력 +2
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9012].simpleDesc[abilityID=9012].simpleDesc
   EN: Blunt Skill Power +2
   PL: Moc Umiejętności Obuchowych +2

491. [AI · simpleDesc] [Burst] 위력 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9013].simpleDesc[abilityID=9013].simpleDesc ; dataList[id=9018].simpleDesc[abilityID=90181].simpleDesc
   EN: Inflict 2 [Burst] Potency
   PL: Nakłada 2 Moc [Burst]

492. [AI · simpleDesc] 스킬 재사용
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9014].simpleDesc[abilityID=9014].simpleDesc
   EN: Reuse Skill
   PL: Używa Umiejętności ponownie

493. [AI · simpleDesc] 피해량 20% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9015].simpleDesc[abilityID=90151].simpleDesc ; dataList[id=9025].simpleDesc[abilityID=9025].simpleDesc
   EN: Deal +20% damage
   PL: Zadaje +20% obrażeń

494. [AI · simpleDesc] 피해량 10% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9015].simpleDesc[abilityID=9015].simpleDesc
   EN: Deal +10% damage
   PL: Zadaje +10% obrażeń

495. [AI · simpleDesc] [Vibration] 위력 4 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9016].simpleDesc[abilityID=9016].simpleDesc
   EN: Randomly inflict 4 [Vibration] Potency
   PL: Losowo dzieli 4 Moc [Vibration] między wszystkich wrogów

496. [AI · simpleDesc] 최대 체력 10%만큼 체력 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9017].simpleDesc[abilityID=90171].simpleDesc
   EN: Heal 10% of Max HP
   PL: Odzyskuje 10% Maks. HP

497. [AI · simpleDesc] 최대 체력 5%만큼 체력 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9017].simpleDesc[abilityID=9017].simpleDesc
   EN: Heal 5% of Max HP
   PL: Odzyskuje 5% Maks. HP

498. [AI · simpleDesc] [DefenseDown] 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9019].simpleDesc[abilityID=9019].simpleDesc
   EN: Inflict 2 [DefenseDown]
   PL: Nakłada 2 [DefenseDown]

499. [AI · simpleDesc] [Laceration] 위력 (8+흐트러짐 단계x4) 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9020].simpleDesc[abilityID=9020].simpleDesc
   EN: Inflict (8 + Stagger Level x 4) [Laceration] Potency
   PL: Nakłada (8+poziom Przełamania x 4) Moc [Laceration]

500. [AI · simpleDesc] 우울 속성 E.G.O 자원 +1, 나머지 속성의 E.G.O 자원 중 무작위 2종 +1.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9021].simpleDesc[abilityID=9021].simpleDesc
   EN: Gain +1 Gloom E.G.O resource and +1 E.G.O resource of 2 other random Affinities.
   PL: Zyskuje +1 zasobu E.G.O atrybutu Przygnębienia oraz +1 zasobów E.G.O 2 innych losowych atrybutów.

501. [AI · simpleDesc] [Burst] 위력 1, [Burst] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9023].simpleDesc[abilityID=9023].simpleDesc
   EN: Inflict 1 [Burst] Potency and +1 [Burst] Count
   PL: Nakłada 1 Moc [Burst] i +1 Licznika [Burst]

502. [AI · simpleDesc] [AttackDown] 5, [DefenseDown] 5 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9024].simpleDesc[abilityID=9024].simpleDesc
   EN: Inflict 5 [AttackDown] and 5 [DefenseDown]
   PL: Nakłada 5 [AttackDown] i 5 [DefenseDown]

503. [AI · simpleDesc] 입힌 피해량 20%만큼 체력 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9025].simpleDesc[abilityID=90251].simpleDesc
   EN: Heal 20% of damage dealt
   PL: Odzyskuje HP równe 20% zadanych obrażeń

504. [AI · simpleDesc] [AttackUp] 2, [DefenseUp] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9026].simpleDesc[abilityID=9026].simpleDesc ; dataList[id=9032].simpleDesc[abilityID=90321].simpleDesc
   EN: Gain 2 [AttackUp] and 2 [DefenseUp]
   PL: Zyskuje 2 [AttackUp] i 2 [DefenseUp]

505. [AI · simpleDesc] 가하는 피해량 10% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9027].simpleDesc[abilityID=90271].simpleDesc ; dataList[id=9029].simpleDesc[abilityID=9029].simpleDesc
   EN: Deal +10% damage
   PL: Zadaje +10% obrażeń

506. [AI · simpleDesc] 2만큼 정신력 피해
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9027].simpleDesc[abilityID=9027].simpleDesc
   EN: Deal 2 SP damage
   PL: Zadaje 2 obrażeń Poczytalności

507. [AI · simpleDesc] 잃은 체력의 12.5%만큼 체력 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9028].simpleDesc[abilityID=90281].simpleDesc
   EN: Heal 12.5% of missing HP
   PL: Odzyskuje 12.5% brakującego HP

508. [AI · simpleDesc] 최대 체력의 15%만큼 체력 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9028].simpleDesc[abilityID=9028].simpleDesc
   EN: Heal 15% of Max HP
   PL: Odzyskuje 15% Maks. HP

509. [AI · simpleDesc] 받는 피해량 20% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9029].simpleDesc[abilityID=90291].simpleDesc ; dataList[id=9061].simpleDesc[abilityID=90613].simpleDesc
   EN: Take -20% damage
   PL: Otrzymuje -20% obrażeń

510. [AI · simpleDesc] 가하는 피해량 20% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9029].simpleDesc[abilityID=90292].simpleDesc ; dataList[id=9061].simpleDesc[abilityID=90612].simpleDesc
   EN: Deal +20% damage
   PL: Zadaje +20% obrażeń

511. [AI · simpleDesc] 받는 피해량 30% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9029].simpleDesc[abilityID=90293].simpleDesc
   EN: Take -30% damage
   PL: Otrzymuje -30% obrażeń

512. [AI · simpleDesc] 관통 스킬 위력 +2
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9030].simpleDesc[abilityID=9030].simpleDesc
   EN: Pierce Skill Power +2
   PL: Moc Umiejętności Kłucia +2

513. [AI · simpleDesc] 참격 스킬 위력 +2
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9032].simpleDesc[abilityID=9032].simpleDesc
   EN: Slash Skill Power +2
   PL: Moc Umiejętności Cięcia +2

514. [AI · simpleDesc] 스킬 코인 수 절반만큼 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9034].simpleDesc[abilityID=9034].simpleDesc
   EN: Inflict [Combustion] Potency by half the Skill's total Coins
   PL: Nakłada Moc [Combustion] równą połowie liczby monet Umiejętności

515. [AI · simpleDesc] 3만큼 질투 피해, [ResultReduction] 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9035].simpleDesc[abilityID=90351].simpleDesc
   EN: Inflict 3 Envy damage. Inflict 1 [ResultReduction].
   PL: Zadaje 3 obrażeń Zazdrości, nakłada 1 [ResultReduction]

516. [AI · simpleDesc] 3만큼 질투 피해
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9035].simpleDesc[abilityID=9035].simpleDesc
   EN: Inflict 3 Envy damage
   PL: Zadaje 3 obrażeń Zazdrości

517. [AI · simpleDesc] 최대 체력 20%만큼 고정 피해
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9036].simpleDesc[abilityID=9036].simpleDesc
   EN: Deal 20% of Max HP as fixed damage
   PL: Zadaje obrażenia stałe równe 20% Maks. HP

518. [AI · simpleDesc] [AttackDmgUp] 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9038].simpleDesc[abilityID=9038].simpleDesc
   EN: Apply 2 [AttackDmgUp]
   PL: Nakłada 2 [AttackDmgUp]

519. [AI · simpleDesc] 최대 체력 12%만큼 체력 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9039].simpleDesc[abilityID=9039].simpleDesc
   EN: Heal 12% of Max HP
   PL: Odzyskuje 12% Maks. HP

520. [AI · simpleDesc] 전투 보상 카드의 첫 번째 카드가 등장할 수 있는 가장 높은 등급으로 변경
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9040].simpleDesc[abilityID=9040].simpleDesc
   EN: Upgrade the first Encounter Reward Card to the highest tier it could spawn as
   PL: Pierwsza karta nagrody potyczki zmienia się na najwyższy możliwy dla niej poziom

521. [AI · simpleDesc] 속도 2 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9042].simpleDesc[abilityID=90421].simpleDesc
   EN: Lower Speed by 2
   PL: Zmniejsza Szybkość o 2

522. [AI · simpleDesc] [ResultEnhancement] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9046].simpleDesc[abilityID=90461].simpleDesc
   EN: Gain 2 [ResultEnhancement]
   PL: Zyskuje 2 [ResultEnhancement]

523. [AI · simpleDesc] [ResultEnhancement] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9046].simpleDesc[abilityID=9046].simpleDesc
   EN: Gain 1 [ResultEnhancement]
   PL: Zyskuje 1 [ResultEnhancement]

524. [AI · name] 가시 올가미
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9047].name
   EN: Barbed Lasso
   PL: Kolczasta Pętla

525. [AI · simpleDesc] [Burst] 위력 3, [Burst] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9047].simpleDesc[abilityID=90471].simpleDesc ; dataList[id=9060].simpleDesc[abilityID=9060].simpleDesc
   EN: Inflict 3 [Burst] Potency and +3 [Burst] Count
   PL: Nakłada 3 Moc [Burst] i +3 Liczniki [Burst]

526. [AI · simpleDesc] 현재 속도만큼 [Burst] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9047].simpleDesc[abilityID=9047].simpleDesc
   EN: Inflict [Burst] Potency by Speed
   PL: Nakłada Moc [Burst] równą Szybkości

527. [AI · simpleDesc] [Laceration] 위력 1, [Laceration] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9048].simpleDesc[abilityID=9048].simpleDesc
   EN: Inflict 1 [Laceration] Potency and +1 [Laceration] Count
   PL: Nakłada 1 Moc [Laceration] i +1 Licznika [Laceration]

528. [AI · simpleDesc] [Laceration] 위력 1, [Laceration] 횟수 15 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9050].simpleDesc[abilityID=9050].simpleDesc
   EN: Inflict 1 [Laceration] Potency and +15 [Laceration] Count
   PL: Nakłada 1 Moc [Laceration] i +15 Liczników [Laceration]

529. [AI · simpleDesc] [Charge] 횟수 2 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9052].simpleDesc[abilityID=9052].simpleDesc
   EN: Gain +2 [Charge] Count
   PL: Zyskuje +2 Liczniki [Charge]

530. [AI · simpleDesc] [Combustion] 위력 3, [Combustion] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9053].simpleDesc[abilityID=90531].simpleDesc
   EN: Inflict 3 [Combustion] Potency and +2 [Combustion] Count
   PL: Nakłada 3 Moc [Combustion] i +2 Liczniki [Combustion]

531. [AI · simpleDesc] [Combustion] 위력 5, [Combustion] 횟수 3 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9053].simpleDesc[abilityID=9053].simpleDesc
   EN: Inflict 5 [Combustion] Potency and +3 [Combustion] Count
   PL: Nakłada 5 Moc [Combustion] i +3 Liczniki [Combustion]

532. [AI · simpleDesc] 공격 레벨, 방어 레벨 3만큼 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9054].simpleDesc[abilityID=9054].simpleDesc
   EN: Offense Level and Defense Level reduced by 3
   PL: Traci 3 Poziomu Ataku i Poziomu Obrony

533. [AI · simpleDesc] [Vibration] 위력 (현재 턴 x 2), [Vibration] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9055].simpleDesc[abilityID=9055].simpleDesc
   EN: Inflict (Current Turn Count x 2) [Vibration] Potency and +2 [Vibration] Count
   PL: Nakłada (bieżąca tura x 2) Moc [Vibration] i 2 Liczniki [Vibration]

534. [AI · simpleDesc] [Breath] 위력 7 얻음, [Breath] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9056].simpleDesc[abilityID=90561].simpleDesc
   EN: Gain 7 [Breath] Potency and +3 [Breath] Count
   PL: Zyskuje 7 Moc [Breath], +3 Liczniki [Breath]

535. [AI · simpleDesc] [Breath] 위력 5 얻음, [Breath] 횟수 2 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9056].simpleDesc[abilityID=9056].simpleDesc
   EN: Gain 5 [Breath] Potency and +2 [Breath] Count
   PL: Zyskuje 5 Moc [Breath], +2 Liczniki [Breath]

536. [AI · simpleDesc] 공격 레벨 5 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9057].simpleDesc[abilityID=9057].simpleDesc
   EN: Offense Level +5
   PL: Poziom Ataku +5

537. [AI · simpleDesc] 무작위 E.G.O 자원 +3
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9058].simpleDesc[abilityID=90581].simpleDesc
   EN: E.G.O resource +3 for a random Affinity
   PL: +3 losowych zasobów E.G.O

538. [AI · simpleDesc] 무작위 E.G.O 자원 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9058].simpleDesc[abilityID=9058].simpleDesc
   EN: E.G.O resource +1 for a random Affinity
   PL: +1 losowego zasobu E.G.O

539. [AI · simpleDesc] [Sinking] 위력 5 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9059].simpleDesc[abilityID=90591].simpleDesc ; dataList[id=9096].simpleDesc[abilityID=9096].simpleDesc
   EN: Inflict 5 [Sinking] Potency
   PL: Nakłada 5 Moc [Sinking]

540. [AI · simpleDesc] ([Burst] 위력 x [Burst] 횟수)만큼 탐식 체력 피해, 대상의 [Burst] 횟수 2 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9060].simpleDesc[abilityID=90601].simpleDesc
   EN: Inflict ([Burst] Potency x [Burst] Count) Gluttony HP damage, then reduce [Burst] Count by 2
   PL: Zadaje (Moc Rozdarcia x Liczniki Rozdarcia) obrażeń Obżarstwa HP, zmniejsza Liczniki [Burst] celu o 2

541. [AI · simpleDesc] 받는 피해량 12.5% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9061].simpleDesc[abilityID=90611].simpleDesc
   EN: Take -12.5% damage
   PL: Otrzymuje -12.5% obrażeń

542. [AI · simpleDesc] 가하는 피해량 12.5% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9061].simpleDesc[abilityID=9061].simpleDesc
   EN: Deal +12.5% damage
   PL: Zadaje +12.5% obrażeń

543. [AI · simpleDesc] [Agility] 2, [ResultEnhancement] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9062].simpleDesc[abilityID=90621].simpleDesc
   EN: Gain 2 [Agility] and 1 [ResultEnhancement]
   PL: Zyskuje 2 [Agility] i 1 [ResultEnhancement]

544. [AI · simpleDesc] [Agility] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9062].simpleDesc[abilityID=9062].simpleDesc
   EN: Gain 1 [Agility]
   PL: Zyskuje 1 [Agility]

545. [AI · simpleDesc] [Breath] 위력 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9063].simpleDesc[abilityID=9063].simpleDesc
   EN: Gain 3 [Breath] Potency
   PL: Zyskuje 3 Moc [Breath]

546. [AI · simpleDesc] 공격 레벨과 방어 레벨 2만큼 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9064].simpleDesc[abilityID=9064].simpleDesc
   EN: Offense Level and Defense Level reduced by 2
   PL: Traci 2 Poziomu Ataku i Poziomu Obrony

547. [AI · desc] 스테이지 첫 턴 시작 시, 모든 아군이 [Breath] 위력 4 얻고 [Breath] 횟수 4 증가.\n\n오만 완전 공명을 발동하였다면 전투 시작 시, 모든 아군이 [Breath] 위력 2 얻고 [Breath] 횟수 2 증가.\n- [중첩 발동 불가] 흉통 료슈 E.G.O의 패시브 「숨」 발동 시, 이 효과가 발동하지 않음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9066].desc
   EN: First Turn Start of an Encounter: all allies gain 4 [Breath] Potency and +4 [Breath] Count.\n\nWhen activating Pride Absolute Resonance, all allies gain 2 [Breath] Potency and +2 [Breath] Count at Combat Start.\n- [Cannot Stack] When Thoracalgia Ryōshū E.G.O Passive 「Breath」 activates, this effect does not activate
   PL: Na pierwszym początku tury spotkania wszyscy sojusznicy zyskują 4 Moc [Breath] i +4 Liczniki [Breath].\n\nPrzy wywołaniu Pełnego Rezonansu Pychy, na początku walki wszyscy sojusznicy zyskują 2 Moc [Breath] i +2 Liczniki [Breath].\n- [Efekty się nie nakładają] Nie uruchamia się przy wywołaniu Pasywnego E.G.O 「Oddech」 Tożsamości Ból w Piersi Ryōshū

548. [AI · simpleDesc] [Breath] 위력 2 얻음, [Breath] 횟수 2 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9066].simpleDesc[abilityID=90661].simpleDesc
   EN: Gain 2 [Breath] Potency and +2 [Breath] Count
   PL: Zyskuje 2 Moc [Breath], +2 Liczniki [Breath]

549. [AI · simpleDesc] [Breath] 위력 4 얻음, [Breath] 횟수 4 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9066].simpleDesc[abilityID=9066].simpleDesc
   EN: Gain 4 [Breath] Potency and +4 [Breath] Count
   PL: Zyskuje 4 Moc [Breath], +4 Liczniki [Breath]

550. [AI · simpleDesc] 최대 체력 33%만큼 고정 피해, 다음 턴 [Vulnerable] 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9067].simpleDesc[abilityID=9067].simpleDesc
   EN: Deal 33% of Max HP as fixed damage; Inflict 2 [Vulnerable] next turn
   PL: Zadaje obrażenia stałe równe 33% Maks. HP, nakłada 2 [Vulnerable] na następną turę

551. [AI · simpleDesc] 오만 속성 E.G.O 자원 +2, 나머지 속성 E.G.O 자원 중 무작위 2종 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9068].simpleDesc[abilityID=90681].simpleDesc
   EN: Gain +2 Pride E.G.O resources and +1 E.G.O resource of 2 other random Affinities
   PL: Zyskuje +2 zasobów E.G.O atrybutu Pychy i +1 zasobów E.G.O 2 innych losowych atrybutów

552. [AI · simpleDesc] 오만 속성 E.G.O 자원 +5
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9068].simpleDesc[abilityID=9068].simpleDesc
   EN: Gain +5 Pride E.G.O resources
   PL: Zyskuje +5 zasobów E.G.O atrybutu Pychy

553. [AI · simpleDesc] [AttackUp] 10 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9070].simpleDesc[abilityID=9070].simpleDesc
   EN: Gain 10 [AttackUp]
   PL: Zyskuje 10 [AttackUp]

554. [AI · simpleDesc] 공격 레벨 감소 4 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9071].simpleDesc[abilityID=90711].simpleDesc
   EN: Inflict 4 Offense Level Down
   PL: Nakłada Spadek Poziomu Ataku 4

555. [AI · simpleDesc] 사망한 적의 남은 [Combustion] 위력 수치 절반만큼 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9071].simpleDesc[abilityID=9071].simpleDesc
   EN: Inflict ([Combustion] Potency on defeated enemy)/2 [Combustion] Potency
   PL: Nakłada Moc [Combustion] równą połowie pozostałej Mocy [Combustion] pokonanego wroga

556. [AI · simpleDesc] [Breath] 위력 1, [Breath] 횟수 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9073].simpleDesc[abilityID=9073].simpleDesc
   EN: Gain 1 [Breath] Potency and +1 [Breath] Count
   PL: Zyskuje 1 Moc [Breath], +1 Licznika [Breath]

557. [AI · simpleDesc] [Sinking] 위력 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9074].simpleDesc[abilityID=90741].simpleDesc
   EN: Inflict 1 [Sinking] Potency
   PL: Nakłada 1 Moc [Sinking]

558. [AI · simpleDesc] [Sinking] 위력 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9074].simpleDesc[abilityID=9074].simpleDesc
   EN: Inflict 2 [Sinking] Potency
   PL: Nakłada 2 Moc [Sinking]

559. [AI · simpleDesc] 턴 시작 시, 모든 아군의 [Charge] 횟수 2 증가.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9075].simpleDesc[abilityID=90752].simpleDesc
   EN: Turn Start: All allies gain +2 [Charge] Count
   PL: Na początku tury wszyscy sojusznicy zyskują +2 Liczniki [Charge].

560. [AI · simpleDesc] 최대 체력의 25%만큼 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9076].simpleDesc[abilityID=9076].simpleDesc
   EN: Heal 25% of Max HP
   PL: Odzyskuje 25% Maks. HP

561. [AI · simpleDesc] 최대 체력 12.5%만큼 회복, [Protection] 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9077].simpleDesc[abilityID=9077].simpleDesc
   EN: Heal by 12.5% of Max HP; Gain 3 [Protection]
   PL: Odzyskuje 12.5% Maks. HP, zyskuje 3 [Protection]

562. [AI · simpleDesc] (사망한 적의 수 x 3)만큼 코스트 획득
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9078].simpleDesc[abilityID=9078].simpleDesc
   EN: Gain 3 Cost for each enemy defeated
   PL: Zyskuje (liczba pokonanych wrogów x 3) Punktu

563. [AI · simpleDesc] 획득 코스트 20% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9079].simpleDesc[abilityID=9079].simpleDesc
   EN: Gain +20% Cost
   PL: Zyskuje +20% Punktu

564. [AI · simpleDesc] 코스트 획득
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9080].simpleDesc[abilityID=9080].simpleDesc
   EN: Gain Cost
   PL: Zyskuje Punkt

565. [AI · simpleDesc] 정신력이 최댓값으로 적용
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9081].simpleDesc[abilityID=9036].simpleDesc
   EN: Fully heal SP
   PL: Poczytalność ustawia się na maksimum

566. [AI · simpleDesc] 인격 레벨 5 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9082].simpleDesc[abilityID=9082].simpleDesc
   EN: Identity Level +5
   PL: Poziom Tożsamości +5

567. [AI · simpleDesc] 물리 내성, 속성 내성 취약으로 변경
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9083].simpleDesc[abilityID=9083].simpleDesc
   EN: Change Type and Affinity resistances to 'Fatal'
   PL: Zmienia Odporność na Typy Ataku i atrybuty na Wrażliwość

568. [AI · simpleDesc] 대상과의 (속도 차이/2)만큼 공격 레벨 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9084].simpleDesc[abilityID=90841].simpleDesc
   EN: Gain (Speed difference with the target / 2) Offense Level
   PL: Zyskuje (różnica Szybkości z celem/2) Poziomu Ataku

569. [AI · simpleDesc] [Agility] 5 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9084].simpleDesc[abilityID=9084].simpleDesc
   EN: Gain 5 [Agility]
   PL: Nakłada 5 [Agility]

570. [AI · simpleDesc] 피해량 10% 증가, 최대 체력의 49%만큼의 보호막 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9085].simpleDesc[abilityID=9085].simpleDesc
   EN: Deal +10% damage; gain Shield equal to 49% of max HP
   PL: Zadaje +10% obrażeń, zyskuje Tarczę równą 49% Maks. HP

571. [AI · simpleDesc] [Binding] 2, [Paralysis] 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9086].simpleDesc[abilityID=90861].simpleDesc
   EN: Inflict 2 [Binding] and 1 [Paralysis]
   PL: Nakłada 2 [Binding] i 1 [Paralysis].

572. [AI · simpleDesc] [Binding] 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9086].simpleDesc[abilityID=9086].simpleDesc
   EN: Inflict 2 [Binding]
   PL: Nakłada 2 [Binding].

573. [AI · simpleDesc] 스킬 최종 위력 +1, 코인/기본 위력 증가, [Combustion] 위력 부여 값 +1, [Combustion] 횟수 부여 값 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9088].simpleDesc[abilityID=90881].simpleDesc
   EN: Skill Final Power +1, gain Coin/Base Power, inflicted [Combustion] Potency +1, inflicted [Combustion] Count +1.
   PL: Moc Końcowa Umiejętności +1, wzrost Moc Monet/Bazowej, nakładana Moc [Combustion] +1, nakładany Licznik [Combustion] +1

574. [AI · simpleDesc] (남은 코인 수 + 1)만큼 [Combustion] 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9088].simpleDesc[abilityID=90882].simpleDesc
   EN: Inflict (# of remaining Coins + 1) [Combustion] Potency
   PL: Nakłada (liczba pozostałych monet + 1) Moc [Combustion]

575. [AI · simpleDesc] [Combustion] 횟수 6 부여, [Combustion] 위력 15 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9088].simpleDesc[abilityID=9088].simpleDesc
   EN: Inflict +6 [Combustion] Count; randomly inflict 15 [Combustion] Potency between all enemies
   PL: Nakłada +6 Liczniki [Combustion], losowo dzieli 15 Moc [Combustion] między wszystkich wrogów

576. [AI · simpleDesc] [Laceration] 위력 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9089].simpleDesc[abilityID=9089].simpleDesc
   EN: Inflict 2 [Laceration] Potency
   PL: Nakłada 2 Moc [Laceration]

577. [AI · simpleDesc] 스킬 코인/기본 위력 증가, 피해량 100% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9090].simpleDesc[abilityID=90901].simpleDesc
   EN: Skills gain Coin/Base Power and deal +100% damage
   PL: Wzrost Moc Monet/Bazowej Umiejętności, zadaje +100% obrażeń

578. [AI · simpleDesc] [Laceration] 위력, 횟수 또는 특수 출혈을 부여하는 스킬의 코인/기본 위력 증가, 피해량 30% 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9090].simpleDesc[abilityID=90902].simpleDesc
   EN: Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed' gain Coin/Base Power and deal +30% damage
   PL: Umiejętności z Moc [Laceration], Licznik [Laceration] lub Szczególnym Krwawieniem: wzrost Moc Monet/Bazowej, +30% obrażeń

579. [AI · simpleDesc] 사망한 적의 남은 [Laceration] 위력을 모든 적에게 무작위로 나눠서 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9090].simpleDesc[abilityID=90903].simpleDesc
   EN: Inflict [Laceration] Potency on the defeated enemy randomly between all enemies
   PL: Losowo dzieli pozostałą Moc [Laceration] pokonanego wroga między wszystkich wrogów

580. [AI · simpleDesc] [Laceration] 위력, [Laceration] 횟수 2배로 적용
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9090].simpleDesc[abilityID=9090].simpleDesc
   EN: Inflict double the amount of [Laceration] Potency and [Laceration] Count
   PL: Nakłada 2 razy mocniej Moc [Laceration] i Licznik [Laceration]

581. [AI · simpleDesc] 대상을 흐트러짐 상태로 만듦
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9092].simpleDesc[abilityID=90921].simpleDesc
   EN: Staggers target
   PL: Przełamuje cel

582. [AI · simpleDesc] [Vulnerable] 1 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9092].simpleDesc[abilityID=90922].simpleDesc ; dataList[id=9165].simpleDesc[abilityID=91651].simpleDesc
   EN: Inflict 1 [Vulnerable]
   PL: Nakłada 1 [Vulnerable]

583. [AI · simpleDesc] [Vibration] 위력 5, [Vulnerable] 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9092].simpleDesc[abilityID=9092].simpleDesc
   EN: Inflict 5 [Vibration] Potency and 2 [Vulnerable]
   PL: Nakłada 5 Moc [Vibration] i 2 [Vulnerable]

584. [AI · simpleDesc] [Burst] 횟수 대신 [Burst] 위력 10 소모
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9094].simpleDesc[abilityID=90941].simpleDesc
   EN: Consume 10 [Burst] Potency instead of [Burst] Count
   PL: Zużywa 10 Moc [Burst] zamiast Liczników [Burst]

585. [AI · simpleDesc] [Burst] 횟수 부여량 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9094].simpleDesc[abilityID=90942].simpleDesc
   EN: Inflicted [Burst] Count +1
   PL: Nakładany Licznik [Burst] +1

586. [AI · simpleDesc] [Sinking] 횟수 (5+등장한 적의 수x3)만큼 무작위로 나누어 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9095].simpleDesc[abilityID=9095].simpleDesc
   EN: Randomly inflict (5 + (# of enemies x 3)) [Sinking] Count
   PL: Losowo dzieli (5+liczba wrogów x 3) Liczniki [Sinking]

587. [AI · simpleDesc] [Sinking] 횟수 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9096].simpleDesc[abilityID=90961].simpleDesc
   EN: Inflict [Sinking] Count
   PL: Odzyskuje Liczniki [Sinking]

588. [AI · simpleDesc] 우울 속성 피해 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9096].simpleDesc[abilityID=90962].simpleDesc ; dataList[id=9174].simpleDesc[abilityID=91741].simpleDesc
   EN: Inflict Gloom Affinity damage
   PL: Zadaje obrażenia Przygnębienia

589. [AI · simpleDesc] 스킬 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9096].simpleDesc[abilityID=90963].simpleDesc
   EN: Skills deal more damage
   PL: Zadaje więcej obrażeń Umiejętności

590. [AI · simpleDesc] [Breath] 횟수 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9097].simpleDesc[abilityID=90971].simpleDesc
   EN: Apply 1 [Breath]
   PL: Nakłada 1 Licznika [Breath].

591. [AI · simpleDesc] [Breath] 위력 2 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9097].simpleDesc[abilityID=9097].simpleDesc
   EN: Apply 2 [Breath] Potency
   PL: Nakłada 2 Moc [Breath].

592. [AI · simpleDesc] 최종 위력 +3, 코인/최종 위력 증가, 피해량 +(50/코인 수)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].simpleDesc[abilityID=90981].simpleDesc
   EN: Final Power +3, gain Coin/Final Power, and deal +(50 / # of Coins)% damage
   PL: Moc Końcowa +3, wzrost Moc Monet/Końcowej, obrażenia +(50/liczba monet)%

593. [AI · simpleDesc] [Breath] 위력 3 얻음. 우울 속성 공격 스킬 보유 시, [Breath] 횟수 2 추가로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].simpleDesc[abilityID=90982].simpleDesc ; dataList[id=9179].simpleDesc[abilityID=91791].simpleDesc
   EN: Gain 3 [Breath] Potency. Allies with Gloom Affinity Attack Skills gain an additional +2 [Breath] Count
   PL: Zyskuje 3 Moc [Breath]. Z Umiejętnościami ataku Przygnębienia dodatkowo +2 Liczniki [Breath]

594. [AI · simpleDesc] [Breath] 위력 7 얻음, [Breath] 횟수 7 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9098].simpleDesc[abilityID=9098].simpleDesc
   EN: Gain 7 [Breath] Potency and +7 [Breath] Count
   PL: Zyskuje 7 Moc [Breath], +7 Liczniki [Breath]

595. [AI · simpleDesc] [ChargeForceField] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9099].simpleDesc[abilityID=9099].simpleDesc
   EN: Gain 3 [ChargeForceField].
   PL: Zyskuje 3 [ChargeForceField].

596. [AI · simpleDesc] [ChargeForceField] 3 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].simpleDesc[abilityID=91001].simpleDesc
   EN: Gain 3 [ChargeForceField]
   PL: Zyskuje 3 [ChargeForceField]

597. [AI · simpleDesc] [AttackDmgUp] 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].simpleDesc[abilityID=91002].simpleDesc
   EN: Gain [AttackDmgUp]
   PL: Zyskuje [AttackDmgUp]

598. [AI · simpleDesc] [Charge] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].simpleDesc[abilityID=91003].simpleDesc
   EN: Gain 1 [Charge]
   PL: Zyskuje 1 [Charge]

599. [AI · simpleDesc] ([Charge]-1)만큼 [DefenseDown] 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].simpleDesc[abilityID=91004].simpleDesc
   EN: Inflict ([Charge] - 1) [DefenseDown]
   PL: Nakłada ([Charge]-1) [DefenseDown]

600. [AI · simpleDesc] [ChargeForceField] 7 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9100].simpleDesc[abilityID=9100].simpleDesc
   EN: Gain 7 [ChargeForceField]
   PL: Zyskuje 7 [ChargeForceField]

601. [AI · simpleDesc] 합 승리 시, (남은 코인 수/2)만큼 대상 적에게 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9101].simpleDesc[abilityID=9101].simpleDesc
   EN: Clash Win: Inflict (# of remaining Coins/2) [Combustion] Potency on the target
   PL: Wygrane Starcie: nakłada (pozostałe monety/2) Moc [Combustion] na wroga

602. [AI · simpleDesc] [Combustion] 부여하는 스킬로 입히는 피해량 +7.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9102].simpleDesc[abilityID=9102].simpleDesc
   EN: Deal +7.5% damage with Skills that inflict [Combustion]
   PL: Zadaje +7.5% obrażeń Umiejętnościami z [Combustion]

603. [AI · simpleDesc] 조건 만족시, [Combustion] 위력 또는 [Combustion] 횟수 또는 특수 화상을 부여하는 공격 스킬로 입히는 피해량 +50%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9104].simpleDesc[abilityID=9104].simpleDesc
   EN: If conditions are met: deal +50% damage with Attack Skills that inflict [Combustion] Potency, Count, or 'Unique Burn'
   PL: Przy spełnionych warunkach: +50% obrażeń Umiejętnościami ataku nakładającymi [Combustion]

604. [AI · simpleDesc] 공격 시작 전에 [Combustion] 횟수를 추가로 부여 및 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9105].simpleDesc[abilityID=91051].simpleDesc
   EN: Before Attack, inflict additional [Combustion] Count and deal more damage
   PL: Nakłada dodatkowe Liczniki [Combustion] przed atakiem i zadaje więcej obrażeń

605. [AI · simpleDesc] 소모하는 (분노 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9105].simpleDesc[abilityID=9105].simpleDesc
   EN: Gain Final Power equal to (Wrath E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Zyskuje Moc Końcową równą (zasoby E.G.O Gniewu + suma pozostałych/3), zadaje więcej obrażeń

606. [AI · simpleDesc] 모든 적이 [Laceration]에 걸린 경우, 다음 턴에 모든 아군이 [Agility] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9106].simpleDesc[abilityID=9106].simpleDesc
   EN: If all enemies have [Laceration], all allies gain 1 [Agility] next turn.
   PL: Gdy wszyscy wrogowie są w stanie [Laceration], wszyscy sojusznicy zyskują 1 [Agility] na następną turę.

607. [AI · simpleDesc] [Laceration] 위력, [Laceration] 횟수 또는 특수 출혈을 부여하는 스킬을 사용하여 적에게 피해를 입힐 경우, 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9107].simpleDesc[abilityID=9107].simpleDesc
   EN: When dealing damage to an enemy with a Skill that inflicts [Laceration] Potency, Count, or 'Unique Bleed', deal +12.5% damage
   PL: Gdy zadaje obrażenia Umiejętnością nakładającą Moc [Laceration], Licznik [Laceration] lub Szczególne Krwawienie, zadaje +12.5% obrażeń

608. [AI · simpleDesc] 조건 만족시, 메인 공격 대상의 [Laceration] 횟수가 7 이상이면 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9108].simpleDesc[abilityID=9108].simpleDesc
   EN: If conditions are met: deal +10% damage if the main target has 7+ [Laceration] Count
   PL: Przy spełnionych warunkach: +10% obrażeń gdy główny cel ma co najmniej 7 Liczników [Laceration]

609. [AI · simpleDesc] 코인 수가 2 이하인 스킬의 경우, 효과가 강화되어 그 수치가 (남은 코인 수+3)로 적용됨.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9109].simpleDesc[abilityID=91091].simpleDesc
   EN: For Skills with 2- Coins, use (# of remaining Coins+3) to calculate instead
   PL: Umiejętności z maksymalnie 2 monetami: efekt jest wzmocniony i wartość wynosi (pozostałe monety+3).

610. [AI · simpleDesc] (남은 코인 수/2)만큼 대상에게 [Laceration] 횟수를 부여하고 다음 턴에 그 수치만큼 [AttackUp] 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9109].simpleDesc[abilityID=9109].simpleDesc
   EN: Inflict +(# of remaining Coins/2) [Laceration] Count to the target, and gain [AttackUp] equal to that value next turn
   PL: Nakłada (pozostałe monety/2) Liczniki [Laceration] na cel i zyskuje tyle samo [AttackUp] na następną turę

611. [AI · simpleDesc] 조건 만족시, [Laceration] 횟수를 추가로 부여하고 대상이 보유한 [Laceration] 위력만큼 색욕 피해 추가로 입힘.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9110].simpleDesc[abilityID=91101].simpleDesc
   EN: If conditions are met: inflict additional [Laceration] Count and deal Lust damage equal to [Laceration] Potency on target.
   PL: Przy spełnionych warunkach: nakłada dodatkowe Liczniki [Laceration] i zadaje dodatkowo obrażenia Żądzy równe Mocy [Laceration] celu.

612. [AI · simpleDesc] 소모하는 (색욕 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9110].simpleDesc[abilityID=9110].simpleDesc
   EN: Gain Final Power equal to (Sloth E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Zyskuje Moc Końcową równą (zasoby E.G.O Żądzy + suma pozostałych/3), zadaje więcej obrażeń

613. [AI · simpleDesc] 합 승리 시, (남은 코인 수/2)만큼 [Vibration] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9112].simpleDesc[abilityID=9110].simpleDesc
   EN: Clash Win: Inflict (# of remaining Coins/2) [Vibration] Potency on the target
   PL: Wygrane Starcie: nakłada (pozostałe monety/2) Moc [Vibration] na wroga

614. [AI · simpleDesc] 조건 만족시, 스킬로 가하는 피해량 +(흐트러짐 단계x7.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].simpleDesc[abilityID=91131].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 7.5)% damage with the Skill
   PL: Przy spełnionych warunkach: zadaje +(poziom Przełamania x 7.5)% obrażeń Umiejętnością

615. [AI · simpleDesc] 조건 만족시, 효과가 강화되어 피해량 +(흐트러짐 단계x15)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9113].simpleDesc[abilityID=91132].simpleDesc
   EN: If conditions are met: deal +(Stagger Level x 15)% damage with the Skill instead
   PL: Przy spełnionych warunkach: zadaje +(poziom Przełamania x 15)% obrażeń Umiejętnością

616. [AI · simpleDesc] 해당 효과를 부여할 다른 적들이 없는 경우, 효과가 변경되어 다음 턴에 대상이 보유한 [Vibration] 위력이 1.5배로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9114].simpleDesc[abilityID=91141].simpleDesc
   EN: If there are no other enemies to apply the above effect to, multiply [Vibration] Potency on target by 1.5 next turn.
   PL: Gdy nie ma innych wrogów do nałożenia efektu, Moc [Vibration] celu rośnie 1.5 razy na następną turę

617. [AI · simpleDesc] 조건 만족시, 다음 턴에 대상이 보유한 [Vibration] 위력의 1/3만큼을 다른 무작위 적들에게 [Vibration] 위력을 나누어 부여함
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9114].simpleDesc[abilityID=9114].simpleDesc
   EN: If conditions are met: randomly apply 1/3 of the [Vibration] Potency on target between other enemies next turn.
   PL: Przy spełnionych warunkach: dzieli 1/3 Mocy [Vibration] celu między innych losowych wrogów na następną turę

618. [AI · simpleDesc] 조건 만족시, 피해량 +(적이 보유한 [Vibration] 위력+5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9115].simpleDesc[abilityID=91151].simpleDesc
   EN: If conditions are met: deal +([Vibration] Potency on target + 5)% damage
   PL: Przy spełnionych warunkach: zadaje +(Moc [Vibration] wroga+5)% obrażeń

619. [AI · simpleDesc] 조건 만족시, 효과가 강화되어 피해량 +(적이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합+5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9115].simpleDesc[abilityID=91152].simpleDesc
   EN: If conditions are met: deal +(sum of [Vibration] Potency and Count on target +5)% damage
   PL: Przy spełnionych warunkach: zadaje +(suma Mocy [Vibration] i Liczników [Vibration] wroga+5)% obrażeń

620. [AI · simpleDesc] [Vibration] 위력 또는 [Vibration] 횟수를 부여하는 스킬의 합 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9115].simpleDesc[abilityID=9115].simpleDesc
   EN: Skills that apply(including on self) [Vibration] Potency or Count gain Clash Power +1
   PL: Umiejętności nakładające Moc [Vibration] lub Licznik [Vibration] zyskują Moc Starcia +1

621. [AI · simpleDesc] 조건 만족시, 효과가 강화되어 공격 시작 전에 [Vibration] 횟수를 추가로 부여(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(대상이 보유한 [Vibration] 위력 x1.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9116].simpleDesc[abilityID=91161].simpleDesc
   EN: If conditions are met: Inflict additional [Vibration] Count Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +([Vibration] Potency on target x 1.5)% damage
   PL: Przy spełnionych warunkach: nakłada dodatkowe Liczniki [Vibration] przed atakiem (ZAYIN 2, każda wyższa ranga +1) i zadaje +(Moc [Vibration] celu x 1.5)% obrażeń

622. [AI · simpleDesc] 소모하는 (나태 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9116].simpleDesc[abilityID=9116].simpleDesc
   EN: Gain Final Power equal to (Sloth E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Zyskuje Moc Końcową równą (zasoby E.G.O Lenistwa + suma pozostałych/3), zadaje więcej obrażeń

623. [AI · simpleDesc] 조건 만족시, 피해량 +12.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9117].simpleDesc[abilityID=91171].simpleDesc
   EN: If conditions are met: deal +12.5% damage
   PL: Przy spełnionych warunkach: zadaje +12.5% obrażeń

624. [AI · simpleDesc] [Burst] 위력 3, [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9119].simpleDesc[abilityID=91191].simpleDesc
   EN: Inflict 3 [Burst] Potency and +2 [Burst] Count
   PL: Nakłada 3 Moc [Burst] i 2 Liczniki [Burst]

625. [AI · simpleDesc] 대상 적에게 [Burst] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9119].simpleDesc[abilityID=9119].simpleDesc
   EN: Inflict 2 [Burst] on the target
   PL: Nakłada 2 Liczniki [Burst] na wroga

626. [AI · simpleDesc] 합 위력 +2, 공격 레벨 +2, 피해량 +40%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9120].simpleDesc[abilityID=91201].simpleDesc
   EN: Clash Power +2, Offense Level +2, and deal +40% damage
   PL: Moc Starcia +2, Poziom Ataku +2, zadaje +40% obrażeń

627. [AI · simpleDesc] 합 위력 +1, 공격 레벨 +2, 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9120].simpleDesc[abilityID=9120].simpleDesc
   EN: Clash Power +1, Offense Level +2, and deal +15% damage
   PL: Moc Starcia +1, Poziom Ataku +2, zadaje +15% obrażeń

628. [AI · simpleDesc] E.G.O 등급에 비례하여 [Burst] 횟수를 추가로 부여하고 피해량 +(사용한 E.G.O 자원 종류의 수x15)% (ZAYIN의 경우 2, 등급이 오를수록 +1)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9121].simpleDesc[abilityID=91211].simpleDesc
   EN: Inflict additional [Burst] Count based on E.G.O grades (ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +(# of different E.G.O resource used x 15)% damage
   PL: Nakłada dodatkowe Liczniki [Burst] zależnie od rangi E.G.O (ZAYIN 2, każda wyższa ranga +1) i zadaje +(liczba rodzajów zużytych zasobów E.G.O x 15)% obrażeń

629. [AI · simpleDesc] 소모하는 (탐식 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9121].simpleDesc[abilityID=9121].simpleDesc
   EN: Gain Final Power equal to (Gluttony E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Zyskuje Moc Końcową równą (zasoby E.G.O Obżarstwa + suma pozostałych/3), zadaje więcej obrażeń

630. [AI · simpleDesc] 효과가 강화되어 합 위력 +1, 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9122].simpleDesc[abilityID=91221].simpleDesc
   EN: Gain Clash Power +1 and deal +10% damage instead
   PL: Efekt wzmocniony: Moc Starcia +1, zadaje +10% obrażeń

631. [AI · simpleDesc] 공격 스킬의 피해량 +5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9122].simpleDesc[abilityID=9122].simpleDesc
   EN: Attack Skills deal +5% damage
   PL: Umiejętności ataku zadają +5% obrażeń

632. [AI · simpleDesc] 정신력이 -15 이상일 경우에는 정신력이 -15로 감소하고 피해량 +(정신력 감소한 수치)%, 정신력이 -15 미만일 경우에는 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9123].simpleDesc[abilityID=91231].simpleDesc
   EN: At -15 or higher SP, reduce SP to -15 and deal +(amount of lost SP)% damage; if already at less than -15 SP, deal +15% damage
   PL: Przy Poczytalności -15 lub wyższej Poczytalność spada do -15 i zadaje +(utrata Poczytalności)% obrażeń; poniżej -15 zadaje +15% obrażeń

633. [AI · simpleDesc] 정신력이 최대일 경우에는 피해량 +7.5%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9123].simpleDesc[abilityID=9123].simpleDesc
   EN: At max SP, deal +7.5% damage
   PL: Przy maksymalnej Poczytalności zadaje +7.5% obrażeń

634. [AI · simpleDesc] 정신력이 제일 낮은 무작위 적 하나에게 [Sinking] 2, [Sinking] 횟수 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9124].simpleDesc[abilityID=9124].simpleDesc
   EN: Inflict 2 [Sinking] Potency and +2 [Sinking] Count against 1 random enemy with the least SP
   PL: Nakłada 2 Moc [Sinking] i 2 Liczniki [Sinking] na 1 losowego wroga z najniższą Poczytalnością

635. [AI · simpleDesc] 침잠 횟수 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9125].simpleDesc[abilityID=9124].simpleDesc
   EN: Inflict Sinking Count
   PL: Nakłada Liczniki Zatonięcia

636. [AI · simpleDesc] 조건 만족시, 공격 시작 전에 [Sinking] 횟수를 추가로 부여(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(E.G.O 스킬 사용 시 소모한 정신력x2.5)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9126].simpleDesc[abilityID=91261].simpleDesc
   EN: If conditions are met: Inflict additional [Sinking] Count based on E.G.O grades Before Attack(ZAYIN inflicts +2 Count, TETH inflicts +3 Count, HE inflicts +4 Count, and so on), and deal +(SP consumed to activate E.G.O Skill x 2.5)% damage
   PL: Przy spełnionych warunkach: nakłada dodatkowe Liczniki [Sinking] przed atakiem (ZAYIN 2, każda wyższa ranga +1) i zadaje +(Poczytalność zużyta przy Umiejętności E.G.O x 2.5)% obrażeń

637. [AI · simpleDesc] 소모하는 (우울 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9126].simpleDesc[abilityID=9126].simpleDesc
   EN: Gain Final Power equal to (Gloom E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Zyskuje Moc Końcową równą (zasoby E.G.O Przygnębieniu + suma pozostałych/3), zadaje więcej obrażeń

638. [AI · simpleDesc] 다음 턴에 [Agility] 1 부여.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9127].simpleDesc[abilityID=9127].simpleDesc
   EN: Apply 1 [Agility] next turn.
   PL: Nakłada 1 [Agility] na następną turę.

639. [AI · simpleDesc] 속도가 제일 빠른 아군 하나가 [Breath] 위력 3, [Breath] 횟수 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9128].simpleDesc[abilityID=9128].simpleDesc
   EN: 1 fastest ally gains 3 [Breath] Potency and 2 [Breath] Count.
   PL: 1 sojusznik z największą Szybkością zyskuje 3 Moc [Breath] i 2 Liczniki [Breath]

640. [AI · simpleDesc] 합 위력 +1, [AttackDmgUp] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9130].simpleDesc[abilityID=91301].simpleDesc
   EN: Gain Clash Power +1 and 3 [AttackDmgUp].
   PL: Zyskuje Moc Starcia +1 i 3 [AttackDmgUp].

641. [AI · simpleDesc] 합 위력 +2, [AttackDmgUp] 3 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9130].simpleDesc[abilityID=91302].simpleDesc
   EN: Gain Clash Power +2 and 3 [AttackDmgUp].
   PL: Zyskuje Moc Starcia +2 i 3 [AttackDmgUp].

642. [AI · simpleDesc] 아군이 합 위력 +1, [AttackDmgUp] 1 얻음.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9130].simpleDesc[abilityID=9130].simpleDesc
   EN: Ally gains Clash Power +1 and 1 [AttackDmgUp].
   PL: Sojusznik zyskuje Moc Starcia +1 i 1 [AttackDmgUp].

643. [AI · simpleDesc] 오만 속성 E.G.O 각성 스킬의 경우, 효과가 강화되어 공격 시작 전에 [Breath] 횟수를 추가로 획득(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(소모한 E.G.O 자원의 합x8)%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9131].simpleDesc[abilityID=91311].simpleDesc
   EN: Pride E.G.O Awakening Skills: gain additional [Breath] Count Before Attack(ZAYIN gains +2 Count, TETH gains +3 Count, HE gains +4 Count, and so on), and deal +(sum of all E.G.O resources consumed x 8)% damage.
   PL: Umiejętności Przebudzenia E.G.O atrybutu Pychy: efekt wzmocniony — przed atakiem zyskuje dodatkowe Liczniki [Breath] (ZAYIN 2, każda wyższa ranga +1) i zadaje +(suma zużytych zasobów E.G.O x 8)% obrażeń

644. [AI · simpleDesc] 소모하는 (오만 E.G.O 자원 +나머지 E.G.O 자원의 합/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9131].simpleDesc[abilityID=9131].simpleDesc
   EN: Gain Final Power equal to (Pride E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Zyskuje Moc Końcową równą (zasoby E.G.O Pychy + suma pozostałych/3), zadaje więcej obrażeń

645. [AI · simpleDesc] 소모한 [Charge] 횟수만큼 체력과 정신력을 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9133].simpleDesc[abilityID=9133].simpleDesc
   EN: Heal HP and SP equal to the amount of [Charge] Count consumed
   PL: Odzyskuje HP i Poczytalność równe zużytym Licznikom [Charge]

646. [AI · simpleDesc] 다음 턴에 [ChargeForceField] 2 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9134].simpleDesc[abilityID=91341].simpleDesc
   EN: Apply 2 [ChargeForceField] next turn
   PL: Nakłada 2 [ChargeForceField] na następną turę

647. [AI · simpleDesc] 스킬 1 합 위력 +1, 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9134].simpleDesc[abilityID=9134].simpleDesc
   EN: Skill 1 gains Clash Power +1 and deals +10% damage
   PL: Umiejętność 1 zyskuje Moc Starcia +1 i zadaje +10% obrażeń

648. [AI · simpleDesc] 피해량 +25% 혹은 코인/기본 위력 추가로 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9135].simpleDesc[abilityID=91351].simpleDesc
   EN: Deal +25% damage or gain additional Coin/Base Power
   PL: Zadaje +25% obrażeń albo dodatkowo zyskuje Moc Monet/Bazowej

649. [AI · simpleDesc] [Charge] 횟수 또는 특수 충전을 소모하는 스킬 3의 코인/기본 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9135].simpleDesc[abilityID=9135].simpleDesc
   EN: Skill 3 that consumes [Charge] Count or 'Unique Charge' gain Coin/Base Power
   PL: Umiejętność 3 zużywająca Licznik [Charge] lub Szczególne Ładowanie zyskuje Moc Monet/Bazowej

650. [AI · simpleDesc] [Charge] 횟수를 추가로 획득(ZAYIN의 경우 2, 등급이 오를수록 +1)하고 피해량 +(보유한 [Charge] 횟수x5)%.
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9136].simpleDesc[abilityID=91361].simpleDesc
   EN: Gain additional [Charge] Count (ZAYIN gains +2 Count, TETH gains +3 Count, HE gains +4 Count, and so on), and deal +([Charge] Count on self x 5)% damage.
   PL: Zyskuje dodatkowe Liczniki [Charge] (ZAYIN 2, każda wyższa ranga +1) i zadaje +(posiadane Liczniki [Charge] x 5)% obrażeń.

651. [AI · simpleDesc] 소모하는 (질투 E.G.O 자원 +나머지 E.G.O 자원/3)만큼 최종 위력이 증가, 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9136].simpleDesc[abilityID=9136].simpleDesc
   EN: Gain Final Power equal to (Envy E.G.O resource + sum of other E.G.O resources/3) consumed, and deal more damage
   PL: Zyskuje Moc Końcową równą (zasoby E.G.O Zazdrości + suma pozostałych/3), zadaje więcej obrażeń

652. [AI · simpleDesc] 참격 스킬 피해량 +15%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9138].simpleDesc[abilityID=9138].simpleDesc
   EN: Slash Skills deal +15% damage
   PL: Umiejętności Cięcia zadają +15% obrażeń

653. [AI · simpleDesc] 참격 스킬의 합 위력 +1, 피해량 +10%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9139].simpleDesc[abilityID=9139].simpleDesc
   EN: Slash Skills gain Clash Power +1 and deal +10% damage
   PL: Umiejętności Cięcia zyskują Moc Starcia +1 i zadają +10% obrażeń

654. [AI · simpleDesc] 최대 체력의 상한선이 75%로 고정되는 대신 받는 피해량과 회복량 50% 감소
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9140].simpleDesc[abilityID=91401].simpleDesc
   EN: HP gets capped to 75% of Max HP. In return, take 50% less damage and receive 50% reduced heal.
   PL: Maks. HP ograniczone do 75%; w zamian 50% mniej otrzymywanych obrażeń i 50% mniej leczenia

655. [AI · simpleDesc] 참격 스킬 피해량 증가, 잃은 체력 비례 피해량 추가 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9142].simpleDesc[abilityID=91421].simpleDesc
   EN: Slash Skills deal more damage; deal more damage based on missing HP
   PL: Umiejętności Cięcia zadają więcej obrażeń; dodatkowo więcej obrażeń zależnie od brakującego HP

656. [AI · simpleDesc] 참격 스킬 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9142].simpleDesc[abilityID=9142].simpleDesc
   EN: Slash Skill Power Up
   PL: Wzrost Mocy Umiejętności Cięcia

657. [AI · simpleDesc] [PenetrateDamageUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9143].simpleDesc[abilityID=9143].simpleDesc
   EN: Gain 1 [PenetrateDamageUp]
   PL: Zyskuje 1 [PenetrateDamageUp]

658. [AI · simpleDesc] 관통 공격 스킬의 합 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9145].simpleDesc[abilityID=9145].simpleDesc
   EN: Pierce Skills gain Clash Power +1
   PL: Umiejętności ataku Kłucia zyskują Moc Starcia +1

659. [AI · simpleDesc] 관통 공격 스킬 피해량 증가, 속도 차이에 비례하여 피해량 추가 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9147].simpleDesc[abilityID=91471].simpleDesc
   EN: Pierce Attack Skills deal more damage; deal more damage based on the Speed difference
   PL: Umiejętności ataku Kłucia zadają więcej obrażeń; dodatkowo więcej obrażeń zależnie od różnicy Szybkości

660. [AI · simpleDesc] 관통 공격 스킬 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9147].simpleDesc[abilityID=9147].simpleDesc
   EN: Pierce Attack Skill Power Up
   PL: Wzrost Mocy Umiejętności ataku Kłucia

661. [AI · simpleDesc] 추가로 3만큼 체력을 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9149].simpleDesc[abilityID=91491].simpleDesc
   EN: Heal additional 3 HP
   PL: Dodatkowo odzyskuje 3 HP

662. [AI · simpleDesc] 3만큼 타격 피해를 추가로 입힘
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9149].simpleDesc[abilityID=9149].simpleDesc
   EN: Inflict 3 bonus Blunt damage
   PL: Zadaje dodatkowo 3 obrażeń Uderzenia

663. [AI · simpleDesc] [AttackUp] 1, [HitDamageUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9150].simpleDesc[abilityID=91501].simpleDesc
   EN: Gain 1 [AttackUp] and 1 [HitDamageUp]
   PL: Zyskuje 1 [AttackUp] i 1 [HitDamageUp]

664. [AI · simpleDesc] [AttackUp] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9150].simpleDesc[abilityID=9150].simpleDesc
   EN: Gain 1 [AttackUp]
   PL: Zyskuje 1 [AttackUp]

665. [AI · simpleDesc] 타격 스킬 피해량 증가, 코인 수가 적을수록 피해량 추가 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9152].simpleDesc[abilityID=91521].simpleDesc
   EN: Blunt Skills deal more damage; the fewer coins they have, the more damage they deal
   PL: Umiejętności Uderzenia zadają więcej obrażeń; im mniej monet, tym więcej obrażeń

666. [AI · simpleDesc] 타격 스킬 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9152].simpleDesc[abilityID=9152].simpleDesc
   EN: Blunt Skill Power Up
   PL: Wzrost Mocy Umiejętności Uderzenia

667. [AI · simpleDesc] 무작위 E.G.O 자원 하나로 변경
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9153].simpleDesc[abilityID=9153].simpleDesc
   EN: Convert to 1 random E.G.O resource
   PL: Zamienia na 1 losowy zasób E.G.O

668. [AI · simpleDesc] 남은 체력의 5%를 소모하여 [Enhancement] 2 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9154].simpleDesc[abilityID=9154].simpleDesc
   EN: Consume 5% of the remaining HP next turn to gain 2 [Enhancement]
   PL: Zużywa 5% aktualnego HP i zyskuje 2 [Enhancement]

669. [AI · simpleDesc] 합 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9155].simpleDesc[abilityID=9155].simpleDesc ; dataList[id=9159].simpleDesc[abilityID=9159].simpleDesc
   EN: Clash Power +1
   PL: Moc Starcia +1

670. [AI · simpleDesc] (남은 코인 수/2+1)만큼 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9157].simpleDesc[abilityID=91571].simpleDesc
   EN: Inflict ((# of remaining Coins / 2) +1) [Combustion] Potency
   PL: Nakłada (pozostałe monety/2+1) Moc [Combustion]

671. [AI · simpleDesc] 스킬 최종 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9157].simpleDesc[abilityID=9157].simpleDesc
   EN: Skill Final Power +1
   PL: Moc Końcowa Umiejętności +1

672. [AI · simpleDesc] [Laceration] 위력, 횟수 또는 특수 출혈을 부여하는 스킬의 최종 위력 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9161].simpleDesc[abilityID=91611].simpleDesc
   EN: Skills that inflict [Laceration] Potency, Count, or 'Unique Bleed' gain Final Power +1.
   PL: Umiejętności nakładające Moc/Licznik [Laceration] lub Szczególne Krwawienie: Moc Końcowa +1

673. [AI · simpleDesc] 코인/기본 위력 증가, 피해량 +50%
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9161].simpleDesc[abilityID=9161].simpleDesc
   EN: Gain Coin/Base Power and deals +50% damage
   PL: Zyskuje Moc Monet/Bazową i zadaje +50% obrażeń

674. [AI · simpleDesc] 흐트러짐 구간 추가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9165].simpleDesc[abilityID=9165].simpleDesc
   EN: Add a new Stagger Threshold
   PL: Dodaje nowy próg Przełamania

675. [AI · simpleDesc] 파열 횟수 부여량 +1
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9169].simpleDesc[abilityID=91691].simpleDesc
   EN: Inflict +1 more Rupture Count
   PL: Nakłada +1 więcej Liczników Rozdarcia

676. [AI · simpleDesc] 파열 횟수 대신 파열 위력 소모
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9169].simpleDesc[abilityID=9169].simpleDesc
   EN: Consume Rupture Potency in place of Count
   PL: Zużywa Moc Rozdarcia zamiast Liczników Rozdarcia

677. [AI · simpleDesc] [Sinking] 횟수 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9174].simpleDesc[abilityID=9174].simpleDesc
   EN: Inflict [Sinking] Count
   PL: Nakłada Liczniki [Sinking]

678. [AI · simpleDesc] 최종 위력 +2
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9177].simpleDesc[abilityID=9177].simpleDesc
   EN: Final Power +2
   PL: Moc Końcowa +2

679. [AI · simpleDesc] 코인/기본 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9179].simpleDesc[abilityID=9179].simpleDesc
   EN: Gain Coin/Base Power
   PL: Zyskuje Moc Monet/Bazową

680. [AI · simpleDesc] [ChargeForceField] 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9182].simpleDesc[abilityID=91821].simpleDesc
   EN: Gain 1 [ChargeForceField]
   PL: Zyskuje 1 [ChargeForceField]

681. [AI · simpleDesc] [Charge] 위력 1 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9182].simpleDesc[abilityID=91822].simpleDesc
   EN: Gain 1 [Charge] Potency
   PL: Zyskuje 1 Moc [Charge]

682. [AI · simpleDesc] ([Charge] 횟수/10)만큼 [AttackDmgUp]를 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9182].simpleDesc[abilityID=9182].simpleDesc
   EN: Gain ([Charge] Count / 10) [AttackDmgUp]
   PL: Zyskuje (Liczniki [Charge]/10) [AttackDmgUp]

683. [AI · simpleDesc] 출혈 보유 아군 체력 회복
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9192].simpleDesc[abilityID=9192].simpleDesc
   EN: Heal 1 ally with Bleed
   PL: Odzyskuje HP sojusznika z Krwawieniem

684. [AI · simpleDesc] 참격 스킬 공격 레벨 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9193].simpleDesc[abilityID=9193].simpleDesc
   EN: Slash Skills gain Offense Level
   PL: Umiejętności Cięcia zyskują Poziom Ataku

685. [AI · simpleDesc] 적에게 방어 레벨 감소 부여. 세븐 협회 인격은 자신의 합 위력 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9194].simpleDesc[abilityID=9193].simpleDesc
   EN: Inflict Defense Level Down. Seven Association Identities gain Clash Power
   PL: Nakłada Spadek Poziomu Obrony na wroga. Tożsamości Stowarzyszenia Seven zyskują Wzrost Mocy Starcia

686. [AI · simpleDesc] 방어 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9196].simpleDesc[abilityID=91961].simpleDesc
   EN: Gain Defense Level Up
   PL: Zyskuje Wzrost Poziomu Obrony

687. [AI · simpleDesc] 공격 위력 증가, 방어 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9196].simpleDesc[abilityID=91962].simpleDesc
   EN: Gain Attack Power Up & Defense Level Up
   PL: Zyskuje Wzrost Mocy Ataku i Wzrost Poziomu Obrony

688. [AI · simpleDesc] 신속을 3 이상 보유한 상태에서 적 공격 시, 관통 피해량 +(10+보유한 신속 값 x 3)% (최대 25%)
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9197].simpleDesc[abilityID=91971].simpleDesc
   EN: At 3+ Haste: when attacking an enemy, deal +(10 + (Haste on self x 3))% more Pierce damage (max 25%).
   PL: Przy Pośpiechu co najmniej 3 zadaje +(10+wartość Pośpiechu x 3)% więcej obrażeń Kłucia (maks. 25%)

689. [AI · simpleDesc] 관통 스킬 공격 레벨 +(보유한 관통 기본 공격 스킬 수) (동일한 스킬은 하나로 계산, 최대 3).
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9197].simpleDesc[abilityID=9197].simpleDesc
   EN: Pierce Skills gain +(# of Pierce Base Attack Skills) Offense Level. (same Skills don't count twice; max 3)
   PL: Umiejętności Kłucia: Poziom Ataku +(liczba Umiejętności podstawowych ataku Kłucia) (identyczne jako jedna; maks. 3).

690. [AI · simpleDesc] 회피 스킬 위력 증가. 회피 3회 성공시마다 관통 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].simpleDesc[abilityID=92002].simpleDesc
   EN: Gain Evade Skill Power. Gain Pierce DMG Up after every 3 successful Evade
   PL: Wzrost Mocy Umiejętności Uniku. Za każde 3 udane Uniki Wzrost Obrażeń Kłucia

691. [AI · simpleDesc] 관통 위력 증가, 관통 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9200].simpleDesc[abilityID=92003].simpleDesc
   EN: Gain Pierce Power Up and deal more Pierce damage
   PL: Wzrost Mocy Kłucia i Wzrost Obrażeń Kłucia

692. [AI · simpleDesc] 타격 스킬의 공격 레벨 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9201].simpleDesc[abilityID=9201].simpleDesc
   EN: Blunt Skills gain Offense Level
   PL: Wzrost Poziomu Ataku Umiejętności Uderzenia

693. [AI · simpleDesc] 피해량 증가, 공격 레벨 증가 얻음. 타격 스킬을 버렸다면 타격 피해량 증가 추가로 얻음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9203].simpleDesc[abilityID=92031].simpleDesc
   EN: Gain Damage Up and Offense Level Up. If a Blunt Skill was Discarded, gain Blunt DMG Up as well
   PL: Wzrost Obrażeń i Poziomu Ataku. Jeżeli odrzucono Umiejętność Uderzenia, dodatkowo Wzrost Obrażeń Uderzenia

694. [AI · simpleDesc] 타격 위력 증가, 수비 위력 증가, 반격 피해량 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].simpleDesc[abilityID=92042#2].simpleDesc
   EN: Gain Blunt DMG Up, Defense Power Up, and deal more damage with Counterattacks
   PL: Wzrost Mocy Uderzenia, Wzrost Mocy Obrony, Wzrost Obrażeń Kontry

695. [AI · simpleDesc] 반격 스킬 사용시 피해로 흐트러지지 않음
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].simpleDesc[abilityID=92042].simpleDesc
   EN: Cannot be Staggered from damage when counterattacking
   PL: Nie ulega Przełamaniu od obrażeń przy użyciu Umiejętności Kontry

696. [AI · simpleDesc] 합 위력, 공격 레벨 증가
   źródło: EGOgift_MirrorDungeon.json :: dataList[id=9204].simpleDesc[abilityID=9204].simpleDesc
   EN: Gain Clash Power and Offense Level Up
   PL: Wzrost Mocy Starcia i Poziomu Ataku

697. [AI · simpleDesc] [Combustion] 1회 추가 발동
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].simpleDesc[abilityID=91581].simpleDesc
   EN: Activate [Combustion] 1 more time
   PL: Wywołuje [Combustion] 1 dodatkowy raz

698. [AI · simpleDesc] 사망한 적의 남은 화상 위력 수치만큼 [Combustion] 위력 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].simpleDesc[abilityID=91582].simpleDesc
   EN: Inflict [Combustion] Potency equal to (remaining [Combustion] Stack on defeated enemy)
   PL: Nakłada Moc [Combustion] równą pozostałej Mocy Podpalenia pokonanego wroga

699. [AI · simpleDesc] [AttackDmgUp] 2 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].simpleDesc[abilityID=91583#2].simpleDesc
   EN: Gain 2 [AttackDmgUp]
   PL: Zyskuje 2 [AttackDmgUp]

700. [AI · simpleDesc] [AttackDown] 4 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].simpleDesc[abilityID=91583].simpleDesc
   EN: Inflict 4 [AttackDown]
   PL: Nakłada 4 [AttackDown]

701. [AI · simpleDesc] [Combustion] 1회 발동
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9158].simpleDesc[abilityID=9158].simpleDesc
   EN: Activate [Combustion] once
   PL: Wywołuje [Combustion] 1 raz

702. [AI · simpleDesc] 출혈 1회 발동 (출혈 횟수 1 감소)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9160].simpleDesc[abilityID=9160].simpleDesc
   EN: Activate Bleed once (reduce Bleed Count by 1)
   PL: Wywołuje Krwawienie 1 raz (Liczniki Krwawienia maleją o 1)

703. [AI · simpleDesc] 합 종료 후 남은 코인 수만큼 적의 출혈 발동 (발동한 횟수 만큼 출혈 횟수 감소)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].simpleDesc[abilityID=91621].simpleDesc
   EN: After Clashing, activate the enemy's [Laceration] (# of remaining Coins on self) times and reduce [Laceration] Count by (# of [Laceration] activations)
   PL: Po zakończeniu Starcia wywołuje Krwawienie wroga tyle razy, ile wynosi liczba pozostałych monet (Liczniki Krwawienia maleją o liczbę wywołań)

704. [AI · simpleDesc] (출혈이 발동한 횟수 X 2)만큼 방어 레벨 감소 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].simpleDesc[abilityID=91622].simpleDesc
   EN: Inflict (# of [Laceration] activations x 2) [DefenseDown] (max 20)
   PL: Zyskuje (liczba wywołanych Krwawień x 2) Spadek Poziomu Obrony

705. [AI · simpleDesc] 출혈 위력 3, 출혈 횟수 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].simpleDesc[abilityID=91623].simpleDesc
   EN: Inflict 3 Bleed Potency and +1 Bleed Count
   PL: Nakłada 3 Moc Krwawienia i 1 Licznik Krwawienia

706. [AI · simpleDesc] 합 승리 시, 적의 출혈 1회 발동 (출혈 횟수 1 감소)
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9162].simpleDesc[abilityID=9162].simpleDesc
   EN: On Clash Win, activate Bleed on the target once (reduce Bleed Count by 1)
   PL: Przy wygranej Starciu wywołuje Krwawienie wroga 1 raz (Liczniki Krwawienia maleją o 1)

707. [AI · simpleDesc] 진동 횟수를 소모하는 스킬 포함 나태 공명 3 이상으로 합 승리 시, 대상의 [Vibration] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9163].simpleDesc[abilityID=91631].simpleDesc
   EN: When winning a Clash with a Skill that consumed [Vibration] Count and is a part of a 3+ Sloth Reson.: inflict +3 [Vibration] Count
   PL: Przy wygranej Starciu Umiejętnością zużywającą Liczniki Wstrząsu i Rezonansie Lenistwa 3 lub wyższym, zwiększa Liczniki [Vibration] celu o 3

708. [AI · simpleDesc] 진동 횟수를 소모하는 스킬로 합 승리 시, 대상의 [Vibration] 횟수 2 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9163].simpleDesc[abilityID=9163].simpleDesc
   EN: When winning a Clash with a Skill that consumed [Vibration] Count, inflict +2 [Vibration] Count
   PL: Przy wygranej Starciu Umiejętnością zużywającą Liczniki Wstrząsu, zwiększa Liczniki [Vibration] celu o 2

709. [AI · simpleDesc] 진동 횟수를 소모하는 스킬로 적을 처치하거나 흐트러트리면, 자신의 진동 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].simpleDesc[abilityID=91641].simpleDesc ; dataList[id=9166].simpleDesc[abilityID=91662].simpleDesc ; dataList[id=9167].simpleDesc[abilityID=91672].simpleDesc
   EN: When winning a Clash with a Skill that consumes [Vibration] Count: gain [Vibration] Count
   PL: Gdy pokona wroga lub przełamie go Umiejętnością zużywającą Liczniki Wstrząsu, zwiększa Liczniki Wstrząsu

710. [AI · simpleDesc] 자신의 진동 횟수가 8 이상이면, 합 위력 +1
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9164].simpleDesc[abilityID=9164].simpleDesc
   EN: At 8+ Tremor Count, Clash Power +1
   PL: Przy co najmniej 8 własnych Licznikach Wstrząsu Moc Starcia +1

711. [AI · simpleDesc] 턴 시작 시 합 위력이 (자신의 [Vibration] 횟수/5)만큼 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9166].simpleDesc[abilityID=91661].simpleDesc
   EN: Turn Start: gain ([Vibration] Count on self / 5) Clash Power
   PL: Na początku tury Moc Starcia rośnie o (własne Liczniki [Vibration]/5)

712. [AI · simpleDesc] 자신의 [Vibration] 횟수를 소모한 스킬로 합 승리시, 대상에게 [Vibration] 이 없다면 대상의 [Vibration] 횟수 3 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9166].simpleDesc[abilityID=9166].simpleDesc
   EN: When winning a Clash with a Skill that consumed [Vibration] Count on self: if the target does not have [Vibration], inflict +3 [Vibration] Count
   PL: Przy wygranej Starciu Umiejętnością zużywającą własne Liczniki [Vibration], jeżeli cel nie ma [Vibration], zwiększa Liczniki [Vibration] celu o 3

713. [AI · simpleDesc] 턴 시작 시 합 위력 증가를 자신의 진동 횟수에 비례하여 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=91671].simpleDesc
   EN: Turm Start: gain Clash Power Up based on Tremor Count on self
   PL: Na początku tury zyskuje Wzrost Mocy Starcia proporcjonalny do Liczników Wstrząsu

714. [AI · simpleDesc] 자신의 진동 횟수를 소모하는 스킬의 피해량 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=91673].simpleDesc
   EN: Skills that consume [Tremor] Count deal more damage
   PL: Umiejętności zużywające własne Liczniki Wstrząsu zadają więcej obrażeń

715. [AI · simpleDesc] 턴 종료 시 대상이 보유한 진동 - 중첩을 다음 턴까지 연장함
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=91674].simpleDesc
   EN: Extends the Tremor - Superposition on target at Turn End until next turn
   PL: Na koniec tury przedłuża Wstrząs - Superpozycja celu na następną turę

716. [AI · simpleDesc] 합 승리 시, 남은 코인만큼 진동 부여. 대상에게 [Vibration]이 없으면, 진동 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9167].simpleDesc[abilityID=9167].simpleDesc
   EN: On Clash Win, inflict Tremor equal to the # of remaining Coins. If the target does not have [Vibration], inflict Tremor Count
   PL: Przy wygranej Starciu nakłada Wstrząs równy pozostałym monetom. Jeżeli cel nie ma [Vibration], zwiększa Liczniki Wstrząsu

717. [AI · simpleDesc] [Burst] 위력 부여 시 추가 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9168].simpleDesc[abilityID=9168].simpleDesc
   EN: Inflict 1 additional [Burst] Potency
   PL: Przy nakładaniu Mocy [Burst] nakłada dodatkowo 1 Moc [Burst]

718. [AI · simpleDesc] [Burst] 위력 부여 시 추가 2 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9170].simpleDesc[abilityID=91701].simpleDesc
   EN: Inflict 2 additional [Burst] Potency
   PL: Przy nakładaniu Mocy [Burst] nakłada dodatkowo 2 Moc [Burst]

719. [AI · simpleDesc] 스킬 효과로 인해 [Burst]을 부여하지 못하는 경우 코인/기본 위력 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9170].simpleDesc[abilityID=91702].simpleDesc
   EN: If [Burst] cannot be applied due to Skill effects, gain Coin/Base Power instead
   PL: Gdy [Burst] nie może być nałożony z powodu efektów Umiejętności, zyskuje Moc Monet/Bazową

720. [AI · simpleDesc] 파열 효과가 보호막에 입히는 피해량 +100%
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9170].simpleDesc[abilityID=9170].simpleDesc
   EN: Rupture effects deal +100% damage against Shields
   PL: Efekty Rozdarcia zadają +100% obrażeń Tarczom

721. [AI · simpleDesc] [Burst]이 부여된 적의 공격 레벨과 방어 레벨 감소
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].simpleDesc[abilityID=91711].simpleDesc
   EN: Enemies with [Burst] lose Offense and Defense Levels
   PL: Wrogowie z nałożonym [Burst] mają obniżony Poziom Ataku i Obrony

722. [AI · simpleDesc] 스킬 효과로 [Burst] 위력을 부여할 때마다 대상에게 [Burst] 위력 2, [Burst] 횟수 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].simpleDesc[abilityID=91712].simpleDesc
   EN: When inflicting [Burst] Potency with Skill effects, Inflict 2 [Burst] Potency and +1 [Burst] Count on target
   PL: Za każde nałożenie Mocy [Burst] efektem Umiejętności nakłada na cel 2 Moc [Burst] i 1 Licznik [Burst]

723. [AI · simpleDesc] 코인 위력 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].simpleDesc[abilityID=91713].simpleDesc ; dataList[id=9176].simpleDesc[abilityID=91765].simpleDesc
   EN: Gain Coin Power
   PL: Zyskuje Moc Monet

724. [AI · simpleDesc] [Burst] 효과가 보호막에 입히는 피해량 +150%
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9171].simpleDesc[abilityID=9171].simpleDesc
   EN: [Burst] effects deal +150% damage against Shields
   PL: Efekty [Burst] zadają +150% obrażeń Tarczom

725. [AI · simpleDesc] 대상의 침잠에 비례하여 정신력 회복
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9172].simpleDesc[abilityID=9172].simpleDesc ; dataList[id=9175].simpleDesc[abilityID=9175].simpleDesc
   EN: Heal SP based on Sinking on the target
   PL: Odzyskuje Poczytalność proporcjonalnie do Zatonięcia celu

726. [AI · simpleDesc] 모든 아군이 [AttackUp] 2 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9173].simpleDesc[abilityID=9173].simpleDesc
   EN: All allies gain 2 [AttackUp]
   PL: Wszyscy sojusznicy zyskują 2 [AttackUp]

727. [AI · simpleDesc] 정신력이 -45인 적의 수만큼 모든 아군이 [AttackUp] 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9175].simpleDesc[abilityID=91751].simpleDesc
   EN: All allies gain [AttackUp] equal to the number of enemies with -45 SP (max 3)
   PL: Wszyscy sojusznicy zyskują [AttackUp] w liczbie równej liczbie wrogów z Poczytalnością -45

728. [AI · simpleDesc] 방어 레벨 감소 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91761].simpleDesc
   EN: Inflict Defense Level Down
   PL: Nakłada Spadek Poziomu Obrony

729. [AI · simpleDesc] 공격 레벨 증가 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91762].simpleDesc
   EN: Apply Offense Level Up
   PL: Nakłada Wzrost Poziomu Ataku

730. [AI · simpleDesc] 침잠 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91764].simpleDesc ; dataList[id=9176].simpleDesc[abilityID=9176].simpleDesc
   EN: Inflict Sinking
   PL: Nakłada Zatonięcie

731. [AI · simpleDesc] 역류 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9176].simpleDesc[abilityID=91767].simpleDesc ; dataList[id=9176].simpleDesc[abilityID=91768].simpleDesc
   EN: Inflict Reflux
   PL: Nakłada Refluks

732. [AI · simpleDesc] 호흡 위력 1 소모, 호흡 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9178].simpleDesc[abilityID=9178].simpleDesc
   EN: Consume 1 Poise Potency to gain 1 Poise Count
   PL: Zużywa 1 Moc Oddechu, by zwiększyć Liczniki Oddechu o 1

733. [AI · simpleDesc] 신속 2, 공격 레벨 증가 1, 피해량 증가 1 부여
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].simpleDesc[abilityID=91801].simpleDesc
   EN: Apply 2 Haste, 1 Offense Level Up, and 1 Damage Up
   PL: Nakłada 2 Pośpiech, 1 Wzrost Poziomu Ataku i 1 Wzrost Obrażeń

734. [AI · simpleDesc] 스킬 효과로 호흡 위력을 획득할 때마다 위력, 횟수를 추가로 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].simpleDesc[abilityID=91802].simpleDesc
   EN: When gaining [Breath] Potency with Skill effects, gain additional Potency and Count
   PL: Za każde zyskanie Mocy Oddechu efektem Umiejętności zyskuje dodatkowo Moc i Liczniki

735. [AI · simpleDesc] 자신의 스킬 슬롯에서 등급이 가장 낮은 스킬 버림
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].simpleDesc[abilityID=91803].simpleDesc
   EN: Discard a Skill of the lowest rank in this unit's Skill Slot
   PL: Odrzuca Umiejętność o najniższej Randze ze slotów Umiejętności

736. [AI · simpleDesc] 호흡 횟수 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9180].simpleDesc[abilityID=9180].simpleDesc
   EN: Gain Poise Count
   PL: Zyskuje Liczniki Oddechu

737. [AI · name] 미니어처 전봇대
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9181].name
   EN: Miniature Telepole
   PL: Miniaturowy Słup Telegraficzny

738. [AI · simpleDesc] 소모한 [Charge] 횟수에 비례해서 자신의 [Charge] 횟수 증가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9181].simpleDesc[abilityID=9181].simpleDesc ; dataList[id=9183].simpleDesc[abilityID=9183].simpleDesc
   EN: Gain [Charge] Count based on [Charge] Count consumed
   PL: Zwiększa własne Liczniki [Charge] proporcjonalnie do zużytych Liczników [Charge]

739. [AI · simpleDesc] [Charge] 횟수에 따라 [Charge] 횟수 또는 [AttackDmgUp] 1 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9183].simpleDesc[abilityID=91831].simpleDesc ; dataList[id=9184].simpleDesc[abilityID=9184].simpleDesc
   EN: Gain 1 [AttackDmgUp] or [Charge] Count based on [Charge] Count
   PL: Zyskuje Liczniki [Charge] lub 1 [AttackDmgUp] zależnie od Liczników [Charge]

740. [AI · simpleDesc] 소모한 [Charge] 횟수에 비례해서 자신의 [Charge] 횟수 증가. 다음 턴에 [PlusCoinValueUp] 얻음
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9184].simpleDesc[abilityID=91841].simpleDesc
   EN: Gain [Charge] Count based on [Charge] Count consumed. Next turn, gain [PlusCoinValueUp]
   PL: Zwiększa Liczniki [Charge] proporcjonalnie do zużytych; na następną turę zyskuje [PlusCoinValueUp]

741. [AI · simpleDesc] [Charge] 횟수를 소모한 스킬 3 공격 종료 시 스킬 3 1개를 스킬 목록에 추가
   źródło: EGOgift_MirrorDungeon_2.json :: dataList[id=9184].simpleDesc[abilityID=91842].simpleDesc
   EN: Attack End with a Skill 3 that consumed [Charge] Count: Add 1 Skill 3 to the Skill list
   PL: Na koniec ataku Umiejętnością 3 zużywającą [Charge] dodaje 1 Umiejętność 3 do listy Umiejętności

742. [AI · simpleDesc] 위력 증가, 피해량 증가 부여
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9795].simpleDesc[abilityID=979501].simpleDesc
   EN: Apply Power Up and Damage Up
   PL: Nakłada Wzrost Mocy i Wzrost Obrażeń

743. [AI · simpleDesc] 출혈 위력 감소, 혈찬 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9795].simpleDesc[abilityID=9795].simpleDesc
   EN: Reduce Bleed Potency and increase Bloodfeast
   PL: Zmniejsza Moc Krwawienia i zwiększa Krwawą Ucztę

744. [AI · simpleDesc] 화력, 연약 얻음
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9797].simpleDesc[abilityID=9797].simpleDesc
   EN: Gain Firepower and Delicateness
   PL: Zyskuje Siłę Ognia i Delikatność

745. [AI · simpleDesc] 탐식극(貪食棘) 부여
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9798].simpleDesc[abilityID=979801].simpleDesc ; dataList[id=9798].simpleDesc[abilityID=9798].simpleDesc
   EN: Inflict Gluttonous Thorn (貪食棘)
   PL: Nakłada Kolec Obżarstwa (貪食棘)

746. [AI · simpleDesc] 공격 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9800].simpleDesc[abilityID=980001].simpleDesc
   EN: Gain Offense Level Up
   PL: Zyskuje Wzrost Poziomu Ataku

747. [AI · simpleDesc] 방어 레벨 증가 얻음
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9801].simpleDesc[abilityID=9801].simpleDesc
   EN: Gain Defense Level Up
   PL: Zyskuje Wzrost Poziomu Obrony

748. [AI · simpleDesc] 충전 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].simpleDesc[abilityID=980202].simpleDesc
   EN: Gain +1 Charge Count
   PL: Zwiększa Liczniki Ładowania o 1

749. [AI · simpleDesc] 파열 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].simpleDesc[abilityID=980203].simpleDesc ; dataList[id=9803].simpleDesc[abilityID=980303].simpleDesc
   EN: Inflict +1 Rupture Count
   PL: Zwiększa Liczniki Rozdarcia o 1

750. [AI · simpleDesc] 파열 1 부여
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9802].simpleDesc[abilityID=9802].simpleDesc
   EN: Inflict 1 Rupture
   PL: Nakłada 1 Rozdarcie

751. [AI · simpleDesc] 호흡 횟수 1 얻음
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9803].simpleDesc[abilityID=980302].simpleDesc
   EN: Gain +1 Poise Count
   PL: Zyskuje 1 Licznik Oddechu

752. [AI · simpleDesc] 파열 위력 3 부여, 파열 횟수 1 증가
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9803].simpleDesc[abilityID=9803].simpleDesc
   EN: Inflict 3 Rupture Potency and +1 Rupture Count
   PL: Nakłada 3 Moc Rozdarcia i zwiększa Liczniki Rozdarcia o 1

753. [AI · simpleDesc] 부정적인 효과 무작위 제거
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9804].simpleDesc[abilityID=980403].simpleDesc
   EN: Remove a random negative effect
   PL: Usuwa 1 losowy ujemny efekt

754. [AI · simpleDesc] 호흡 위력, 횟수 얻음
   źródło: EGOgift_MirrorDungeon_6.json :: dataList[id=9804].simpleDesc[abilityID=9804].simpleDesc
   EN: Gain Poise Potency and Count
   PL: Zyskuje Moc Oddechu i Liczniki Oddechu

755. [AI · simpleDesc] [ParryingResultUp] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19210].simpleDesc[abilityID=19210].simpleDesc ; dataList[id=29210].simpleDesc[abilityID=29210].simpleDesc ; dataList[id=9210].simpleDesc[abilityID=9210].simpleDesc
   EN: Gain [ParryingResultUp]
   PL: Zyskuje [ParryingResultUp]

756. [AI · simpleDesc] 물리 내성 약화
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19219].simpleDesc[abilityID=19219].simpleDesc ; dataList[id=29219].simpleDesc[abilityID=29219].simpleDesc ; dataList[id=9219].simpleDesc[abilityID=9219].simpleDesc
   EN: Target becomes more vulnerable to an Attack Type
   PL: Cel staje się podatniejszy na dany typ ataku

757. [AI · simpleDesc] 스킬 3 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=19225].simpleDesc[abilityID=19225].simpleDesc ; dataList[id=29225].simpleDesc[abilityID=29225].simpleDesc ; dataList[id=9225].simpleDesc[abilityID=9225].simpleDesc
   EN: Skill 3 deals more damage
   PL: Umiejętność 3 zadaje więcej obrażeń

758. [AI · simpleDesc] E.G.O 스킬의 피해량 증가 또는 감소
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9207].simpleDesc[abilityID=9207].simpleDesc
   EN: E.G.O Skills deal more(or less) damage
   PL: Umiejętności E.G.O zadają więcej (lub mniej) obrażeń

759. [AI · simpleDesc] 최종 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9208].simpleDesc[abilityID=9208].simpleDesc
   EN: Gain Final Power
   PL: Zyskuje Moc Końcową

760. [AI · simpleDesc] 침잠 스킬의 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9211].simpleDesc[abilityID=92111].simpleDesc
   EN: Sinking Skills deal more damage
   PL: Umiejętności Zatonięcia zadają więcej obrażeń

761. [AI · simpleDesc] 침잠 스킬의 코인/기본 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9211].simpleDesc[abilityID=92112].simpleDesc
   EN: Sinking Skills gain Coin/Base Power
   PL: Umiejętności Zatonięcia zyskują Moc Monet/Bazową

762. [AI · simpleDesc] 침잠 스킬의 최종 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9211].simpleDesc[abilityID=9211].simpleDesc
   EN: Sinking Skills gain Final Power
   PL: Umiejętności Zatonięcia zyskują Moc Końcową

763. [AI · simpleDesc] 크리티컬 적중시 일정 확률로 다음 턴에 [PenetrateResultUp] 얻음, 조건 만족 시 다음 턴에 [PlusCoinValueUp] 얻음, 부정적인 효과 부여량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9212].simpleDesc[abilityID=92121].simpleDesc
   EN: On Crit: Chance to gain [PenetrateResultUp] next turn; gain [PlusCoinValueUp] and increase the amount of negative effect inflicted when conditions are met
   PL: Przy Trafieniu Krytycznym z pewną szansą zyskuje [PenetrateResultUp] na następną turę; gdy warunek spełniony, zyskuje [PlusCoinValueUp] i zwiększa wartość ujemnych efektów

764. [AI · simpleDesc] [PenetrateResultUp], [Protection], [CriticalDamageUp] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9212].simpleDesc[abilityID=92122].simpleDesc
   EN: Gain [PenetrateResultUp], [Protection], and [CriticalDamageUp]
   PL: Zyskuje [PenetrateResultUp], [Protection] i [CriticalDamageUp]

765. [AI · simpleDesc] 호흡 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9212].simpleDesc[abilityID=9212].simpleDesc
   EN: Gain Poise
   PL: Zyskuje Oddech

766. [AI · simpleDesc] 체력을 회복하고, [SwirlingBloodPersonality] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].simpleDesc[abilityID=92131].simpleDesc
   EN: Heal HP and gain [SwirlingBloodPersonality]
   PL: Odzyskuje HP i zyskuje [SwirlingBloodPersonality]

767. [AI · simpleDesc] 공격 위력 증가 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].simpleDesc[abilityID=92132].simpleDesc
   EN: Gain Attack Power Up
   PL: Zyskuje Wzrost Mocy Ataku

768. [AI · simpleDesc] 출혈 위력, 횟수 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].simpleDesc[abilityID=92133].simpleDesc
   EN: Inflict Bleed Potency and Count
   PL: Nakłada Moc Krwawienia i Liczniki Krwawienia

769. [AI · simpleDesc] 기본 스킬 코인 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9213].simpleDesc[abilityID=9213].simpleDesc
   EN: Gain Base Skill Coin Power
   PL: Zyskuje Moc Monet podstawowych Umiejętności

770. [AI · simpleDesc] 진동 폭발 피해 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].simpleDesc[abilityID=92141].simpleDesc
   EN: Tremor Burst increases Stagger threshold further
   PL: Wybuch Wstrząsu dodatkowo podnosi Próg Przełamania

771. [AI · simpleDesc] 화상 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9214].simpleDesc[abilityID=9214].simpleDesc
   EN: Inflict Burn
   PL: Nakłada Podpalenie

772. [AI · simpleDesc] 합 위력, 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9215].simpleDesc[abilityID=9215].simpleDesc
   EN: Gain Clash Power and deal more damage
   PL: Zyskuje Moc Starcia i zadaje więcej obrażeń

773. [AI · simpleDesc] 스킬 위력, 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9216].simpleDesc[abilityID=9216].simpleDesc
   EN: Gain Skill Power and deal more damage
   PL: Umiejętności zyskują Moc i zadają więcej obrażeń

774. [AI · simpleDesc] 검지 소속이면 피해를 입고, 다음 턴에 위력 증가 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9217].simpleDesc[abilityID=92171].simpleDesc
   EN: The Index Identities take damage and gain Power Up next turn
   PL: Tożsamości Wskaziciela otrzymują obrażenia i zyskują Wzrost Mocy na następną turę

775. [AI · simpleDesc] 우울 위력 증가 얻음. 검지 소속이면 공격 위력 증가 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9217].simpleDesc[abilityID=9217].simpleDesc
   EN: Gain Gloom Power Up. The Index Identities gain Attack Power Up instead
   PL: Zyskuje Wzrost Mocy Przygnębienia. Jeżeli Tożsamość jest z Wskaziciela, zamiast tego Wzrost Mocy Ataku

776. [AI · simpleDesc] 호흡 위력, 횟수 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9218].simpleDesc[abilityID=9218].simpleDesc
   EN: Gain Poise Potency and Count
   PL: Zyskuje Moc Oddechu i Liczniki Oddechu

777. [AI · simpleDesc] 화상 횟수 감소
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9221].simpleDesc[abilityID=92211].simpleDesc
   EN: Reduce Burn Count
   PL: Zmniejsza Liczniki Podpalenia

778. [AI · simpleDesc] 출혈, 화상 횟수 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9221].simpleDesc[abilityID=9221].simpleDesc
   EN: Inflict Bleed Count and Burn Count
   PL: Zwiększa Liczniki Krwawienia i Podpalenia

779. [AI · simpleDesc] [PlusCoinValueUp] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9223].simpleDesc[abilityID=92231].simpleDesc
   EN: Gain [PlusCoinValueUp]
   PL: Zyskuje [PlusCoinValueUp]

780. [AI · simpleDesc] [ObjectOfExploration] 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9223].simpleDesc[abilityID=9223].simpleDesc ; dataList[id=9224].simpleDesc[abilityID=92241].simpleDesc
   EN: Inflict [ObjectOfExploration]
   PL: Nakłada [ObjectOfExploration]

781. [AI · simpleDesc] [GreatAesthetics] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9224].simpleDesc[abilityID=92242].simpleDesc
   EN: Gain [GreatAesthetics]
   PL: Zyskuje [GreatAesthetics]

782. [AI · simpleDesc] [Inspire] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9224].simpleDesc[abilityID=9224].simpleDesc
   EN: Gain [Inspire]
   PL: Zyskuje [Inspire]

783. [AI · desc] 전투 시작 시 보호막이 있으면, [CriticalDamageUp] 1 얻음\n아군의 스킬이 크리티컬 적중 시, 다음 턴에 해당 아군이 ([Breath] 수치/5)만큼 보호막을 얻음 (최대 15)\n\n[거미집 소지 제자 싱클레어 전용 효과]\n전투 종료 시, 자신의 [Breath] 횟수가 30을 초과하면, [Breath] 횟수를 10 소모하여 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림 (턴당 1회)\nE.G.O 기프트 ‘캐스크 스피리츠’의 효과 중 전투 종료 시, 자신의 [Breath] 위력이 40을 초과하면, [Breath] 위력을 15 소모하여 자신의 모든 스킬 슬롯에서 등급이 가장 낮은 스킬 1개를 버림 효과를 적용 받지 않음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9226].desc
   EN: Combat Start: Allies with Shield gain 1 [CriticalDamageUp]\nOn Crit with ally Skill, said ally gains Shield equal to ([Breath] / 5) for the next turn (max 15)\n\n[The House of Spiders: The Pinky Apprentice Sinclair exclusive effect]\nCombat End: At more than 30 [Breath] Count, consume 10 [Breath] Count to Discard 1 Skill of the lowest Rank in all of this unit's Skill Slots (once per turn)\n\nAmong the E.G.O Gift "Cask Spirits" effects, the following does not apply to this unit:\n"Combat End: at more than 40 [Breath] Potency, consume 15 [Breath] Potency to Discard 1 Skill of the lowest rank in all of that unit's Skill Slots (once per turn for each character)"
   PL: Na początku walki sojusznicy z Tarczą zyskują 1 [CriticalDamageUp]\nPrzy trafieniu Umiejętnością sojusznika z Trafieniem Krytycznym, ta Tożsamość zyskuje Tarczę równą (wartość [Breath]/5) na następną turę (maks. 15)\n\n[Efekt wyłącznie dla Domu Pająków: Ucznia z Małego Palca Sinclaira]\nNa koniec walki, jeżeli Liczniki [Breath] przekraczają 30, zużywa 10 Liczników [Breath], by odrzucić 1 Umiejętność o najniższej Randze ze wszystkich swoich slotów Umiejętności (1 raz na turę)\nNie stosuje efektu Daru E.G.O „Trunek z Beczki”: na koniec walki, jeżeli Moc [Breath] przekracza 40, zużycia 15 Mocy [Breath], by odrzucić 1 Umiejętność o najniższej Randze ze wszystkich swoich slotów Umiejętności

784. [AI · simpleDesc] 거미집 소지 제자 싱클레어 전용 효과
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9226].simpleDesc[abilityID=92262].simpleDesc
   EN: The House of Spiders: The Pinky Apprentice Sinclair exclusive effect
   PL: Efekt wyłącznie dla Domu Pająków: Ucznia z Małego Palca Sinclaira

785. [AI · simpleDesc] [CriticalDamageUp] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9226].simpleDesc[abilityID=9226].simpleDesc
   EN: Gain [CriticalDamageUp]
   PL: Zyskuje [CriticalDamageUp]

786. [AI · simpleDesc] 받는 피해 증가, 합위력 감소
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9227].simpleDesc[abilityID=9227].simpleDesc
   EN: Take more damage and lose Clash Power
   PL: Otrzymuje więcej obrażeń i traci Moc Starcia

787. [AI · simpleDesc] 가하는 피해 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9228].simpleDesc[abilityID=9228].simpleDesc
   EN: Deal more damage
   PL: Zadaje więcej obrażeń

788. [AI · simpleDesc] 속도 감소
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9229].simpleDesc[abilityID=9229].simpleDesc
   EN: Reduce Speed
   PL: Zmniejsza Szybkość

789. [AI · simpleDesc] 속도 증가, 최종 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9230].simpleDesc[abilityID=9230].simpleDesc
   EN: Gain Speed and Final Power
   PL: Zwiększa Szybkość i Moc Końcową

790. [AI · simpleDesc] 흐트러짐 상태 해제, 부정적인 효과 제거
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9232].simpleDesc[abilityID=9232].simpleDesc
   EN: Recover from Stagger; remove negative effect
   PL: Wychodzi z Przełamania; usuwa ujemny efekt

791. [AI · name] 봉이 인형
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9242].name
   EN: Bongy Plush
   PL: Pluszak Bongi

792. [AI · simpleDesc] [Enhancement] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9242].simpleDesc[abilityID=92421].simpleDesc
   EN: Gain [Enhancement]
   PL: Zyskuje [Enhancement]

793. [AI · simpleDesc] 파괴 불가 코인의 피해량 +25%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].simpleDesc[abilityID=92571].simpleDesc
   EN: Deal +25% damage with Unbreakable Coins
   PL: Zadaje +25% obrażeń Niezniszczalnymi Monetami

794. [AI · simpleDesc] 지령 대상을 보유한 적에게 가하는 피해량 +50%
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].simpleDesc[abilityID=92572].simpleDesc
   EN: Deal +50% damage against The Prescript's Target
   PL: Zadaje +50% obrażeń wrogom z Celem Nakazu

795. [AI · simpleDesc] 대상의 침잠과 자신의 호흡의 합에 비례하여 합 위력 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].simpleDesc[abilityID=9257].simpleDesc
   EN: Gain Clash Power based on the sum of Sinking on target and Poise on self
   PL: Zyskuje Moc Starcia proporcjonalnie do sumy Zatonięcia celu i Oddechu jednostki

796. [AI · simpleDesc] 아군의 코인 위력 또는 최종 위력이 크게 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9257].simpleDesc[abilityID=98270].simpleDesc
   EN: Allies gain a significant amount of Coin Power or Final Power
   PL: Sojusznicy znacząco zyskują Moc Monet lub Moc Końcową

797. [AI · desc] 사망한 아군 인격 1명당, 모든 아군의 공격 레벨 1, 방어 레벨 1 증가 (최대 10)\n\n거미집의 검 료슈가 덱에 편성되어 있으면, 거미집의 검 료슈 이외의 인격이 사망할 시 전투 종료 후 부활이 발동하지 않음 (보스층, 히든 노드 클리어)\n\n[편성 1번 인격 전용 효과]\n\n턴 시작 시 자신을 제외한 모든 아군이 사망했을 경우, [RedButterfly] 얻음\n\n[거미집의 검 료슈 전용 효과]\n\n스테이지에 첫 등장 시 사망한 거미집 소속 아군 인격 1명당, [PhantomIncisionTotalID] 5 얻음\n사망한 거미집 소속 아군 인격 2명당, 최종 위력 +1, 코인 위력 +1, 가하는 피해량 10% (각각 최대 3, 30%)\n거미집의 검 료슈 외에 생존한 아군이 없으면, 모든 선택지 보정 +12
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].desc
   EN: All allies gain 1 Offense Level and 1 Defense Level for every defeated ally (max 10)\n\nIf Blade of the House of Spiders Ryōshū is in the Team loadout, any defeated Identities excluding Blade of the House of Spiders Ryōshū will not be revived after clearing an Encounter (Floor final boss nodes and Hidden nodes)\n\n[Effects apply only to #1 Deployed Identity]\n\nTurn Start: If there are no surviving allies apart from this unit, gain [RedButterfly]\n\n[Effects apply only to Blade of the House of Spiders Ryōshū]\n\nUpon entering the Encounter for the first time, for every The House of Spiders allied Identity that is defeated, gain 5 [PhantomIncisionTotalID]\nFor every 2 defeated The House of Spiders allies, Final Power +1, Coin Power +1, and deal +10% damage (max 3 and 30%, respectively)\nIf there are no surviving allies apart from Blade of the House of Spiders Ryōshū, gain +12 modifier for all Choice Event Skill checks
   PL: Za każdą pokonaną Tożsamość sojusznika Poziom Ataku i Poziom Obrony wszystkich sojuszników rośnie o 1 (maks. 10)\n\nJeżeli Ostrze Domu Pająków Ryōshū jest w składzie decku, po śmierci Tożsamości innej niż Ostrze Domu Pająków Ryōshū nie następuje wskrzeszenie po zakończeniu walki (piętra bossów, ukończenie Ukrytego Węzła)\n\n[Efekt wyłącznie dla Tożsamości na Przydziale #1]\n\nNa początku tury, jeżeli wszyscy sojusznicy poza jednostką są pokonani, zyskuje [RedButterfly]\n\n[Efekt wyłącznie dla Ostrza Domu Pająków Ryōshū]\n\nPrzy pierwszym pojawieniu się na polu spotkania zyskuje 5 [PhantomIncisionTotalID] za każdą pokonaną Tożsamość sojusznika frakcji Domu Pająków\nZa każde 2 pokonane Tożsamości sojusznika frakcji Domu Pająków zyskuje Moc Końcową +1, Moc Monet +1 i +10% zadawanych obrażeń (każdy maks. 3, 30%)\nJeżeli nie ma żywych sojuszników poza Ostrzem Domu Pająków Ryōshū, wszystkie korekty wyborów +12

798. [AI · simpleDesc] [RedButterfly] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].simpleDesc[abilityID=92731].simpleDesc
   EN: Gain [RedButterfly]
   PL: Zyskuje [RedButterfly]

799. [AI · simpleDesc] [PhantomIncisionTotalID] 얻음
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].simpleDesc[abilityID=92732].simpleDesc
   EN: Gain [PhantomIncisionTotalID]
   PL: Zyskuje [PhantomIncisionTotalID]

800. [AI · simpleDesc] 최종 위력, 코인 위력, 가하는 피해량 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].simpleDesc[abilityID=92733].simpleDesc
   EN: Gain Final Power, Coin Power, deal more damage
   PL: Zyskuje Moc Końcową, Moc Monet i zadaje więcej obrażeń

801. [AI · simpleDesc] 공격 레벨, 방어 레벨 증가
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9273].simpleDesc[abilityID=9273].simpleDesc
   EN: Gain Offense Level and Defense Level
   PL: Zwiększa Poziom Ataku i Poziom Obrony

802. [AI · desc] 턴 시작시, <noparse>새벽 사무소</noparse> 소속 인격이 3인 이상일 때 발동 (대기 인원 포함)\n첫 턴이면, 모든 아군에게 [DawnLight] 2 부여\n<noparse>새벽 사무소</noparse> 해결사 싱클레어가 전투 시작시 정신력을 10 회복하고, '불안정한 자아의 껍질' 패시브 효과로 불안정 E.G.O 밀랍날개 상태가 되는 정신력 조건이 25로 감소\n\n[<noparse>새벽 사무소</noparse> 소속 인격 전용 효과]\n기본 스킬의 공격 적중 시 대상에게 [Combustion] 2, [Vibration] 2 부여 (스킬당 1회)\n<noparse>새벽 사무소</noparse> 소속 인격을 [Combustion], [Vibration]을 부여하는 인격으로 취급됨\n- 이 효과로 인해서 기본 스킬이 [Combustion], [Vibration]을 부여하는 스킬로 취급됨\n스테이지 시작시 <noparse>새벽 사무소</noparse> 해결사 파우스트 인격이 전투에 등장해 있으면, [Firstlight] 1 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9282].desc
   EN: Turn Start: Activates when there are 3 or more <noparse>Dawn Office</noparse> Identities (counts Backup Identities)\n\nTurn 1: Apply 2 [DawnLight] on all allies\nCombat Start: <noparse>Dawn Office</noparse> Fixer Sinclair heals 10 SP, and the said Identity may enter the "<noparse>Volatile E.G.O::Waxen Pinion</noparse>" state via the Passive effect of "Unstable Shell of Ego" at 25+ SP instead of 40+ SP\n\n[<noparse>Dawn Office</noparse> Identities Exclusive Effect]\nOn Hit using Base Skills, inflict 2 [Combustion] and 2 [Vibration] on target (once per Skill)\n<noparse>Dawn Office</noparse> Identities are considered "Identities that inflict [Combustion] and [Vibration]"\n- <noparse>Dawn Office</noparse> Identities' Base Skills count as "Skills that inflict [Combustion] and [Vibration]"\nEncounter Start: If <noparse>Dawn Office</noparse> Faust is on the field, apply 1 [Firstlight] on the said Identity
   PL: Na początku tury uruchamia się, gdy są co najmniej 3 Tożsamości <noparse>Biura Świtu</noparse> (wliczając jednostki zapasowe)\nJeżeli to pierwsza tura, nakłada 2 [DawnLight] na wszystkich sojuszników\nNa początku walki Fikser Biura Jutrzenka Sinclair odzyskuje 10 Poczytalności, a próg Poczytalności wejścia w stan Niestabilne E.G.O::Woskowe Skrzydło przez efekt pasywki „Niestabilna Skorupa Ego” maleje do 25\n\n[Efekt wyłącznie dla Tożsamości <noparse>Biura Świtu</noparse>]\nPrzy trafieniu atakiem podstawową Umiejętnością nakłada na cel 2 [Combustion] i 2 [Vibration] (1 raz na Umiejętność)\nTożsamości <noparse>Biura Świtu</noparse> są traktowane jako Tożsamości nakładające [Combustion] i [Vibration]\n- Dzięki temu efektowi podstawowe Umiejętności są traktowane jako Umiejętności nakładające [Combustion] i [Vibration]\nJeżeli na początku spotkania Tożsamość Fikser Biura Jutrzenka Faust jest na polu, nakłada 1 [Firstlight]

803. [AI · desc] 턴 시작시, 엄지 소속 인격이 3인 이상일 때 발동 (출격 인원을 기준으로 함)\n엄지 소속 인격이 턴 시작 시 [PlusCoinValueUp] 1, [AttackDmgUp] 2 얻음\n엄지 소속 인격 1명당 엄지 소속 인격이 [AttackUp] 1 얻음 (최대 4)\n대상이 보유한 [VibrationIgnition] 1당 피해량 +1% (최대 20%)\n- [Bullet]을 소모하는 스킬이면, 추가로 +1% (최대 20%)\n- 엄지 소속이면, 추가로 +1% (최대 20%)\n\n자신의 스킬 효과로 [VibrationExplosion]이 발동되었다면, 다음 턴에 [AttackUp] 2 얻음 (턴당 3회)\n\n거미집 엄지 아비 로쟈의 스킬 3 공격 종료시 거미집 엄지 제자 히스클리프에게 [EvolvingManual] 1 부여
   źródło: EGOgift_MirrorDungeon_7.json :: dataList[id=9283].desc
   EN: Turn Start: Activates when there are 3 or more "The Thumb" Identities (only counts Identities on the field)\nTurn Start: "The Thumb" Identities gain 1 [PlusCoinValueUp] and 2 [AttackDmgUp]\n"The Thumb" Identities gain 1 [AttackUp] for every "The Thumb" Identity on the field (max 4)\nDeal +1% damage for every [VibrationIgnition] on target (max 20%)\n- Skills that spend [Bullet] deal an additional +1% damage (max 20%)\n- "The Thumb" Identities deal an additional +1% damage (max 20%)\n\nUnits that triggered [VibrationExplosion] with their Skill effects gain 2 [AttackUp] next turn (3 times per turn)\n\nAt Attack End of The House of Spiders: The Thumb Nursefather Rodion's Skill 3, apply 1 [EvolvingManual] on The House of Spiders: The Thumb Apprentice Heathcliff
   PL: Na początku tury uruchamia się, gdy są co najmniej 3 Tożsamości Kciuka (liczone na polu)\nTożsamości Kciuka zyskują na początku tury 1 [PlusCoinValueUp] i 2 [AttackDmgUp]\nTożsamości Kciuka zyskują 1 [AttackUp] za każdą Tożsamość Kciuka na polu (maks. 4)\nZadaje +1% obrażeń za każdą wartość [VibrationIgnition] celu (maks. 20%)\n- Jeżeli Umiejętność zużywa [Bullet], dodatkowo +1% (maks. 20%)\n- Jeżeli Tożsamość należy do Kciuka, dodatkowo +1% (maks. 20%)\n\nJeżeli [VibrationExplosion] zostało wywołane efektem Umiejętności jednostki, zyskuje 2 [AttackUp] na następną turę (3 razy na turę)\n\nNa koniec ataku Umiejętnością 3 Dom Pająków: Piastun z Kciuka Rodion nakłada 1 [EvolvingManual] na Dom Pająków: Ucznia z Kciuka Heathcliff

804. [AI · simpleDesc] 메인 타겟에게 참격 피해[TabExplain]
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=19291].simpleDesc[abilityID=19291].simpleDesc ; dataList[id=29291].simpleDesc[abilityID=29291].simpleDesc ; dataList[id=9291].simpleDesc[abilityID=9291].simpleDesc
   EN: Deal Slash Damage on the main target
   PL: Zadaje obrażenia Cięcia[TabExplain] na głównym celu

805. [AI · simpleDesc] 체력 추가 회복
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9284].simpleDesc[abilityID=92841].simpleDesc
   EN: Heal more HP
   PL: Odzyskuje dodatkowe HP

806. [AI · simpleDesc] 즉시 [RougeIshmaelCocoon] 상태가 됨
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9284].simpleDesc[abilityID=9284].simpleDesc
   EN: Immediately enter [RougeIshmaelCocoon]
   PL: Natychmiast wchodzi w stan [RougeIshmaelCocoon]

807. [AI · simpleDesc] 피해량 증가[TabExplain], [AttackUp] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9285].simpleDesc[abilityID=9285].simpleDesc
   EN: Deal more damage and gain [AttackUp]
   PL: Zadaje więcej obrażeń[TabExplain], zyskuje [AttackUp]

808. [AI · simpleDesc] [AttackUp] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9286].simpleDesc[abilityID=92861].simpleDesc
   EN: Gain [AttackUp]
   PL: Zyskuje [AttackUp]

809. [AI · simpleDesc] 질투 피해를 주고 [Binding] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9286].simpleDesc[abilityID=9286].simpleDesc
   EN: Deal Envy Damage and inflict [Binding]
   PL: Zadaje obrażenia Żądzy i nakłada [Binding]

810. [AI · simpleDesc] 보호막에 비례해 나태 피해를 줌
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9287].simpleDesc[abilityID=9287].simpleDesc
   EN: Deal Sloth Damage based on Shield
   PL: Zadaje obrażenia Lenistwa proporcjonalnie do Tarczy

811. [AI · simpleDesc] [SewingKingMark] 부여, 사망 시 고정 피해를 줌
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9288].simpleDesc[abilityID=9288].simpleDesc
   EN: Inflict [SewingKingMark]; deal fixed damage on death
   PL: Nakłada [SewingKingMark]; zadaje stałe obrażenia po śmierci

812. [AI · simpleDesc] 피해량, 합 위력 또는 최종 위력 증가[TabExplain], [Agility] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9289].simpleDesc[abilityID=9289].simpleDesc
   EN: Deal more damage, gain [Agility], and gain Clash/Final Power
   PL: Zadaje więcej obrażeń, zyskuje Moc Starcia lub Moc Końcową[TabExplain], zyskuje [Agility]

813. [AI · simpleDesc] 받는 피해량 감소[TabExplain], [AttackUp] 또는 [ResultEnhancement] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9290].simpleDesc[abilityID=9290].simpleDesc
   EN: Take less damage and gain [AttackUp]/[ResultEnhancement]
   PL: Otrzymuje mniej obrażeń[TabExplain], zyskuje [AttackUp] lub [ResultEnhancement]

814. [AI · simpleDesc] [NightPathfinding] 얻음, 특정 소속 인격에게 [SoundOfStorm] 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93011].simpleDesc
   EN: Gain [NightPathfinding]; apply [SoundOfStorm] to Identities of certain trait keywords
   PL: Zyskuje [NightPathfinding], nakłada [SoundOfStorm] na Tożsamości określonych frakcji

815. [AI · simpleDesc] [Coffin]을 획득할 때 2배로 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93012].simpleDesc
   EN: Double the amount of [Coffin] gained
   PL: Za każde zyskanie [Coffin] zyskuje 2 razy więcej

816. [AI · simpleDesc] 특정 소속 인격이 적 처치 시 [Coffin] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93013].simpleDesc
   EN: Gain [Coffin] when Identities of certain trait keywords defeat an enemy
   PL: Tożsamości określonych frakcji zyskują [Coffin] przy zabiciu wroga

817. [AI · simpleDesc] ‘비탄하고, 애탄하며, 파탄하라’ 사용시 감소하는 정신력 증가
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93014].simpleDesc
   EN: "Lament, Mourn, and Despair" loses more SP On Use
   PL: Użycie „Zalujcie, Opłakujcie, Rozpaczajcie” kosztuje więcej Poczytalności

818. [AI · simpleDesc] ‘비탄하고, 애탄하며, 파탄하라’ 마지막 코인 적중시 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=93015].simpleDesc
   EN: "Lament, Mourn, and Despair" deals Gloom damage on final Coin Hit
   PL: „Zalujcie, Opłakujcie, Rozpaczajcie” zadaje obrażenia Przygnębienia przy trafieniu ostatnią monetą

819. [AI · simpleDesc] [Sinking] 횟수가 가장 낮은 적 [Sinking] 횟수 2 증가
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=94321].simpleDesc
   EN: The enemy with the least [Sinking] Count gains +2 [Sinking] Count
   PL: Wróg o najniższych Licznikach [Sinking] zyskuje +2 Liczniki [Sinking]

820. [AI · simpleDesc] 다음 턴에 모든 적에게 [Sinking] 위력, 횟수 4 부여
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=9432].simpleDesc
   EN: Inflict 4 [Sinking] Potency and Count against all enemies next turn
   PL: Nakłada 4 Moc [Sinking] i 4 Liczniki [Sinking] na wszystkich wrogach na następną turę

821. [AI · simpleDesc] 대상의 [Sinking]에 비례해 우울 피해
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9301].simpleDesc[abilityID=94361].simpleDesc ; dataList[id=9301].simpleDesc[abilityID=9436].simpleDesc
   EN: Deal Gloom damage based on [Sinking] on target
   PL: Zadaje obrażenia Przygnębienia proporcjonalnie do [Sinking] celu

822. [AI · simpleDesc] 턴 시작시 정신력 감소
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].simpleDesc[abilityID=93021].simpleDesc
   EN: Turn Start: Lose SP
   PL: Na początku tury traci Poczytalność

823. [AI · simpleDesc] 정신력이 -45 되는 피해를 받으면 1회 버팀
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].simpleDesc[abilityID=93022].simpleDesc
   EN: Maintain SP at -44 once when taking SP damage that would reduce SP to -45
   PL: Utrzymuje Poczytalność na -44, gdy otrzyma obrażenia obniżające ją do -45 (1 raz)

824. [AI · simpleDesc] E.G.O 자원을 소모해 스킬 3, E.G.O 스킬 <noparse>피해량 증가</noparse>
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].simpleDesc[abilityID=93023].simpleDesc
   EN: Consume E.G.O Resources to deal more damage using Skill 3 and E.G.O Skills
   PL: Zużywa Zasoby E.G.O, by zadawać więcej obrażeń Umiejętnością 3 i Umiejętnościami E.G.O

825. [AI · simpleDesc] 정신력 조건 만족 시 [GainSinStockAdder] 얻음
   źródło: EGOgift_MirrorDungeon_8.json :: dataList[id=9302].simpleDesc[abilityID=9302].simpleDesc
   EN: Gain [GainSinStockAdder] when SP conditions are met
   PL: Zyskuje [GainSinStockAdder] przy spełnieniu warunku Poczytalności

826. [AI · simpleDesc] 돈키호테 인격의 동기화 단계, E.G.O의 환상해석 단계가 4단계로 상승
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].simpleDesc[abilityID=204701].simpleDesc
   EN: Don Quixote's Uptie and Threadspin Tiers rise to Tier 4
   PL: Etap Synchronizacji Tożsamości Don Quixote i etap Interpretacji Anomalii E.G.O rosną do 4. etapu

827. [AI · simpleDesc] 돈키호테의 레벨이 50레벨로 상승
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2047].simpleDesc[abilityID=2047].simpleDesc
   EN: Don Quixote's level rises to 50
   PL: Poziom Don Quixote rośnie do 50

828. [AI · simpleDesc] [Laceration], 특수 출혈과 [Burst]의 합이 10 이상 부여된 적에게 공격 적중 시, [Breath] 위력 1을 얻고, 자신의 [Breath] 횟수 1 증가
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2048].simpleDesc[abilityID=2048].simpleDesc
   EN: On Hit against targets with 10+ (sum of [Laceration], 'Unique Bleed', and [Burst]): gain 1 [Breath] Potency and Count
   PL: Przy trafieniu celu z sumą [Laceration], Szczególnego Krwawienia i [Burst] co najmniej 10, zyskuje 1 Moc [Breath] i Liczniki [Breath] +1

829. [AI · simpleDesc] 공격 종료 시 [Laceration], 특수 출혈과 [Burst]의 총합이 10 이상 부여된 적이 사망한 경우, 다음 턴에 처치한 캐릭터가 [AttackUp] 2 얻음.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2050].simpleDesc[abilityID=205001].simpleDesc
   EN: Attack End: If an enemy with 10+ (sum of [Laceration], 'Unique Bleed', and [Burst]) is defeated, the unit who killed that enemy gains 2 [AttackUp] next turn.
   PL: Na koniec ataku, jeżeli ginie wróg z sumą [Laceration], Szczególnego Krwawienia i [Burst] co najmniej 10, pokonująca go Postać zyskuje 2 [AttackUp] na następną turę.

830. [AI · simpleDesc] 적 처치 시 현재 정신력이 가장 낮은 아군 1명의 정신력 8 회복.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2050].simpleDesc[abilityID=2050].simpleDesc
   EN: On Kill, 1 ally with the least SP heals 8 SP.
   PL: Przy zabiciu wroga, 1 sojusznik o najniższej obecnej Poczytalności odzyskuje 8 Poczytalności.

831. [AI · simpleDesc] 현재 체력 비율이 가장 높은 아군 1명이 공격 스킬 사용 시 [Laceration]을 10 얻고, [AttackUp] 3, [DefenseUp] 3 얻음.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2051].simpleDesc[abilityID=2051].simpleDesc
   EN: When 1 ally with currently the highest HP percentage uses an Attack Skill, gain 10 [Laceration], 3 [AttackUp], and 3 [DefenseUp].
   PL: Gdy 1 sojusznik o najwyższym aktualnym HP% użyje Umiejętności ataku, zyskuje 10 [Laceration], 3 [AttackUp] i 3 [DefenseUp].

832. [AI · simpleDesc] 공격 종료 시 적이 사망했다면, 무작위 E.G.O 자원 1개 획득
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2053].simpleDesc[abilityID=205301].simpleDesc
   EN: Attack End: If the enemy is killed, gain 1 random E.G.O resource (once per Skill)
   PL: Na koniec ataku, jeżeli wróg ginie, zyskuje 1 losowy Zasób E.G.O

833. [AI · simpleDesc] 아군 사망 시 해당 아군의 1,2,3스킬 속성의 E.G.O 자원 1개씩과 무작위 E.G.O 자원 1개 획득
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2053].simpleDesc[abilityID=2053].simpleDesc
   EN: When an ally dies, gain 1 E.G.O resource for each of that ally's Skills 1, 2, and 3 and 1 random E.G.O resource
   PL: Gdy ginie sojusznik, zyskuje po 1 Zasobie E.G.O Grzechu Umiejętności 1, 2 i 3 tego sojusznika oraz 1 losowy Zasób E.G.O

834. [AI · simpleDesc] 혈귀 인격인 경우, 정신력 10 감소하고, 3턴동안 [Enhancement] 2를 얻고, 스킬, 코인의 효과로 부여하는 [Laceration] 위력, 횟수 +1
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2054].simpleDesc[abilityID=205401].simpleDesc
   EN: If the said Identity is a Bloodfiend, lose 10 SP, gain 2 [Enhancement] for 3 turns, and inflict +1 more [Laceration] Potency and Count with its Skill & Coin effects
   PL: Jeżeli Tożsamość jest Krwiożercą, traci 10 Poczytalności; zyskuje 2 [Enhancement] na 3 tury, a przy nakładaniu Mocy i Liczników [Laceration] efektem Umiejętności lub Monety nakłada o 1 więcej

835. [AI · simpleDesc] 스테이지 1턴 시작 시 전투에 배치된 인격의 정신력이 5 감소하고, 해당 인격이 3턴동안 [Enhancement] 1 얻음.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2054].simpleDesc[abilityID=2054].simpleDesc
   EN: First Turn Start of an Encounter: every Identity on the field loses 5 SP and gains 1 [Enhancement] for 3 turns.
   PL: Na początku 1. tury spotkania Poczytalność Tożsamości na polu maleje o 5, a ta Tożsamość zyskuje 1 [Enhancement] na 3 tury.

836. [AI · simpleDesc] 오만 속성의 스킬로 합 승리 시 정신력 5 회복하고, 합 승리 후 적중시 대상의 [Laceration] 횟수, [Burst] 횟수 1 증가
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2055].simpleDesc[abilityID=2055].simpleDesc
   EN: On Clash Win with a Pride Skill: heal 5 SP, and On Hit after Clash Win with the said Skill, inflict +1 [Laceration] Count and +1 [Burst] Count
   PL: Przy wygranej Starciu Umiejętnością Grzechu Pychy odzyskuje 5 Poczytalności, a przy trafieniu po wygranej Starciu zwiększa Liczniki [Laceration] i Liczniki [Burst] celu o 1

837. [AI · simpleDesc] [BloodDinner]을 소모하는 스킬의 코인 위력 +1
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2056].simpleDesc[abilityID=205601].simpleDesc
   EN: Skills that consume [BloodDinner]: Coin Power +1
   PL: Umiejętności zużywające [BloodDinner] zyskują Moc Monet +1

838. [AI · simpleDesc] [Laceration] 또는 특수 출혈이 부여된 대상에게 공격 적중 시 체력 회복.
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2056].simpleDesc[abilityID=2056].simpleDesc
   EN: Heal HP On Hit against targets with [Laceration] or 'Unique Bleed'.
   PL: Odzyskuje HP przy trafieniu atakiem celu z nałożonym [Laceration] lub Szczególnym Krwawieniem.

839. [AI · simpleDesc] 아군이 사망한 경우, 남은 아군이 정신력을 15 회복하고, 턴 종료 시 다음 턴에 [Enhancement] 1을 얻음
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2057].simpleDesc[abilityID=205701].simpleDesc
   EN: When an ally dies, the remaining allies heal 15 SP, and at Turn End, gain 1 [Enhancement] next turn
   PL: Gdy ginie sojusznik, sojusznicy odzyskują 15 Poczytalności i zyskują 1 [Enhancement] na następną turę

840. [AI · simpleDesc] 돈키호테의 모든 스킬의 최종 위력 +2
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2057].simpleDesc[abilityID=2057].simpleDesc
   EN: Don Quixote's Skill Final Power +2
   PL: Wszystkie Umiejętności Don Quixote zyskują Moc Końcową +2

841. [AI · simpleDesc] [Laceration] 위력 3 부여
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2058].simpleDesc[abilityID=205801].simpleDesc
   EN: Inflict 3 [Laceration] Potency
   PL: Nakłada 3 Moc [Laceration]

842. [AI · simpleDesc] [Laceration] 위력 1 부여. 다음 턴까지 [DefenseDown] 2 부여
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2058].simpleDesc[abilityID=2058].simpleDesc
   EN: Inflict 1 [Laceration] Potency. Inflict 2 [DefenseDown] until the end of the next turn
   PL: Nakłada 1 Moc [Laceration]. Nakłada 2 [DefenseDown] do końca następnej tury

843. [AI · name] 가시 올가미
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2059].name
   EN: Barbed Lasso
   PL: Kolczasta Pętla

844. [AI · simpleDesc] [Burst] 위력 3, [Burst] 횟수 3 부여
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2059].simpleDesc[abilityID=205901].simpleDesc
   EN: Inflict 3 [Burst] Potency and +3 [Burst] Count
   PL: Nakłada 3 Moc [Burst] i +3 Liczniki [Burst]

845. [AI · simpleDesc] 현재 속도만큼 [Burst] 위력 부여
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2059].simpleDesc[abilityID=2059].simpleDesc
   EN: Inflict [Burst] Potency by Speed
   PL: Nakłada Moc [Burst] równą Szybkości

846. [AI · simpleDesc] 최대 체력 20%만큼 고정 피해
   źródło: EGOgift_StoryDungeon-a1c7p3.json :: dataList[id=2060].simpleDesc[abilityID=2060].simpleDesc
   EN: Deal 20% of Max HP as fixed damage
   PL: Zadaje obrażenia stałe równe 20% Maks. HP

847. [AI · simpleDesc] 다음 턴에 [Vibration] 횟수 2 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2036].simpleDesc[abilityID=20361].simpleDesc
   EN: Inflict +2 [Vibration] Count next turn
   PL: Nakłada w następnej turze +2 Licznika [Vibration]

848. [AI · simpleDesc] 가하는 피해량 +10%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2036].simpleDesc[abilityID=2036].simpleDesc
   EN: Deal +10% damage
   PL: Zadaje +10% obrażeń

849. [AI · simpleDesc] 다음 턴에 [Vibration] 위력 3, [Vibration] 횟수 2 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2037].simpleDesc[abilityID=20371].simpleDesc
   EN: Inflict 3 [Vibration] Potency and +2 [Vibration] Count next turn
   PL: Nakłada w następnej turze 3 Moc [Vibration] i +2 Licznika [Vibration]

850. [AI · simpleDesc] 합 위력 +1
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2037].simpleDesc[abilityID=2037].simpleDesc
   EN: Clash Power +1
   PL: Moc Starcia +1

851. [AI · simpleDesc] 가하는 피해량 +(5 + [[Binding] 수치x2.5])%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2038].simpleDesc[abilityID=20381].simpleDesc
   EN: Deal +(5 + (2.5 x [Binding] value)) more damage
   PL: Zadaje +(5 + (2.5 x wartość [Binding]))% obrażeń

852. [AI · simpleDesc] 다음 턴에 [Binding] 1 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2038].simpleDesc[abilityID=2038].simpleDesc
   EN: Apply 1 [Binding] next turn
   PL: Nakłada 1 [Binding] w następnej turze

853. [AI · simpleDesc] 가하는 피해량 +10%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2039].simpleDesc[abilityID=20391].simpleDesc
   EN: Deal +10% damage
   PL: Zadaje +10% obrażeń.

854. [AI · simpleDesc] (9-현재 속도)만큼 [Vibration] 위력 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2039].simpleDesc[abilityID=2039].simpleDesc
   EN: Inflict (9 - current Speed) [Vibration] Potency
   PL: Nakłada Moc [Vibration] równą (9-bieżąca Szybkość)

855. [AI · simpleDesc] 받는 피해량 -10%.
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2040].simpleDesc[abilityID=20401].simpleDesc
   EN: Damage Taken -10%.
   PL: Otrzymuje -10% obrażeń.

856. [AI · simpleDesc] (9-현재 속도)만큼 [Vibration] 위력과 그 수치의 절반만큼 [Vibration] 횟수 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2040].simpleDesc[abilityID=2040].simpleDesc
   EN: Inflict (9 - current Speed) [Vibration] Potency (min. 3) and (9 - current Speed)/2 [Vibration] Count
   PL: Nakłada (9-bieżąca Szybkość) Moc [Vibration] i połowę tej wartości Licznika [Vibration]

857. [AI · simpleDesc] [Vibration] 위력 3, [Vibration] 횟수 3 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2041].simpleDesc[abilityID=20411].simpleDesc
   EN: Inflict 3 [Vibration] Potency and +3 [Vibration] Count
   PL: Nakłada 3 Moc [Vibration] i +3 Licznika [Vibration]

858. [AI · simpleDesc] 합 위력+2, 가하는 피해량 +20%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2041].simpleDesc[abilityID=20412].simpleDesc
   EN: Clash Power +2, deal +20% damage
   PL: Moc Starcia +2, zadaje +20% obrażeń

859. [AI · simpleDesc] [Vibration] 위력 2, [Vibration] 횟수 2 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2041].simpleDesc[abilityID=2041].simpleDesc
   EN: Inflict 2 [Vibration] Potency and +2 [Vibration] Count
   PL: Nakłada 2 Moc [Vibration] i +2 Licznika [Vibration]

860. [AI · simpleDesc] 다음 턴에 [Binding] 2, [ResultReduction] 1을 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2042].simpleDesc[abilityID=20421].simpleDesc
   EN: Inflict 2 [Binding] and 1 [ResultReduction] to the enemy next turn
   PL: Nakłada w następnej turze 2 [Binding] i 1 [ResultReduction] na wroga

861. [AI · simpleDesc] 가하는 피해량 +(5 + 속도 차이x2.5)%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2042].simpleDesc[abilityID=2042].simpleDesc
   EN: Deal +(5 + (2.5 x Speed difference))% damage against
   PL: Zadaje +(5 + różnica Szybkości x 2.5)% obrażeń

862. [AI · simpleDesc] 변환되는 [Vibration] 위력과 [Vibration] 횟수 값이 1.5배로 적용
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2043].simpleDesc[abilityID=20431].simpleDesc
   EN: Multiply [Vibration] Potency and Count by 1.5 when triggering Amplitude Conversion
   PL: Przekształcana Moc [Vibration] i Licznik [Vibration] są mnożone x 1.5

863. [AI · simpleDesc] (12-현재 속도)만큼 [Vibration] 위력 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2043].simpleDesc[abilityID=20432].simpleDesc
   EN: Inflict (12 - current Speed) [Vibration] Potency
   PL: Nakłada (12-bieżąca Szybkość) Moc [Vibration]

864. [AI · simpleDesc] 스킬 3의 코인 위력 +2, 피해량 +25%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2043].simpleDesc[abilityID=2043].simpleDesc ; dataList[id=2044].simpleDesc[abilityID=2044].simpleDesc ; dataList[id=2045].simpleDesc[abilityID=2045].simpleDesc ; dataList[id=2046].simpleDesc[abilityID=2046].simpleDesc
   EN: Skill 3 gains Coin Power +2 and deals +25% damage
   PL: Umiejętność 3 zyskuje Moc Monet +2 i zadaje +25% obrażeń

865. [AI · simpleDesc] 가하는 피해량 +(대상이 보유한 [Vibration] 위력)%, 피해를 입힐 때마다 [DefenseDown] 2 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2044].simpleDesc[abilityID=20441].simpleDesc
   EN: Deal +([Vibration] Potency on target)% damage; inflict 2 [DefenseDown] every time the ally deals damage
   PL: Zadaje +(Moc [Vibration] celu)% obrażeń i nakłada 2 [DefenseDown] za każdym razem, gdy zadaje obrażenia

866. [AI · simpleDesc] (12-현재 속도)만큼 [Vibration] 위력과 그 수치의 절반만큼 [Vibration] 횟수 부여
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2044].simpleDesc[abilityID=20442].simpleDesc
   EN: Inflict (12 - current Speed) [Vibration] Potency (min. 3) and (9 - current Speed)/2 [Vibration] Count
   PL: Nakłada (12-bieżąca Szybkość) Moc [Vibration] i połowę tej wartości Licznika [Vibration]

867. [AI · simpleDesc] 스킬 3의 코인 위력 +2, 피해량 +(25 + 대상이 보유한 [Vibration] 위력과 [Vibration] 횟수의 합)%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2045].simpleDesc[abilityID=20451].simpleDesc
   EN: Skill 3 gains Coin Power +2 and deal +(25 + (sum of [Vibration] Potency and Count on target))% damage.
   PL: Umiejętność 3 zyskuje Moc Monet +2 i zadaje +(25 + suma Mocy [Vibration] i Licznika [Vibration] celu)% obrażeń

868. [AI · simpleDesc] [Vibration] 횟수 3 증가
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2045].simpleDesc[abilityID=20452].simpleDesc
   EN: Gain +3 [Vibration] Count
   PL: Zyskuje +3 Licznika [Vibration]

869. [AI · simpleDesc] 합 위력 +2, 가하는 피해량 +(대상이 보유한 [Vibration] 위력)%
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2046].simpleDesc[abilityID=20461].simpleDesc
   EN: Clash Power +2 and deal +([Vibration] Potency on target)% damage
   PL: Zyskuje Moc Starcia +2 i zadaje +(Moc [Vibration] celu)% obrażeń

870. [AI · simpleDesc] [AttackUp] 얻음
   źródło: EGOgift_StoryDungeon-tkt.json :: dataList[id=2046].simpleDesc[abilityID=20462].simpleDesc
   EN: Gain [AttackUp]
   PL: Zyskuje [AttackUp]

871. [AI · simpleDesc] 방어 레벨 +5
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1001].simpleDesc[abilityID=1001].simpleDesc
   EN: Defense Level +5
   PL: Poziom Obrony +5

872. [AI · simpleDesc] 체력 50%미만 아군 체력 5 회복
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1003].simpleDesc[abilityID=1003].simpleDesc
   EN: Allies at <50% health heal 5 HP
   PL: Sojusznicy z HP poniżej 50% odzyskują 5 HP

873. [AI · simpleDesc] 속박 2 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1005].simpleDesc[abilityID=1005].simpleDesc
   EN: Inflict 2 Bind
   PL: Nakłada 2 Spętania

874. [AI · simpleDesc] 화상 1 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1006].simpleDesc[abilityID=1006].simpleDesc
   EN: Inflict 1 Burn
   PL: Nakłada 1 Podpalenie

875. [AI · simpleDesc] 가하는 피해량 +10%
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1011].simpleDesc[abilityID=1011].simpleDesc ; dataList[id=1042].simpleDesc[abilityID=1042].simpleDesc
   EN: Damage +10%
   PL: Zadaje +10% obrażeń

876. [AI · abnormalityName] 강화 인간
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1013].abnormalityName
   EN: Cyborg
   PL: Cyborg

877. [AI · simpleDesc] 보호 2 얻음
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1014].simpleDesc[abilityID=1014].simpleDesc
   EN: Gain 2 Protection
   PL: Zyskuje 2 Ochrony

878. [AI · simpleDesc] 보호 1 얻음
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1015].simpleDesc[abilityID=1015].simpleDesc
   EN: Gain 1 Protection
   PL: Zyskuje 1 Ochrony

879. [AI · simpleDesc] 시술 3 얻음
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1016].simpleDesc[abilityID=10161].simpleDesc
   EN: Gain 3 Surgery
   PL: Zyskuje 3 Zabiegów

880. [AI · simpleDesc] 체력 전부 회복
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1016].simpleDesc[abilityID=1016].simpleDesc
   EN: Fully heal HP
   PL: Odzyskuje pełne HP

881. [AI · simpleDesc] 취약 1 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1018].simpleDesc[abilityID=10181].simpleDesc
   EN: Inflict 1 Fragile
   PL: Nakłada 1 Wrażliwości

882. [AI · simpleDesc] 속박 1 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1018].simpleDesc[abilityID=1018].simpleDesc
   EN: Inflict 1 Bind
   PL: Nakłada 1 Spętania

883. [AI · simpleDesc] 신속 3 얻음
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1032].simpleDesc[abilityID=1032].simpleDesc
   EN: Gain 3 Haste
   PL: Zyskuje 3 Pośpiechu

884. [AI · simpleDesc] 선택지에 사용
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1033].simpleDesc[abilityID=1033].simpleDesc ; dataList[id=1037].simpleDesc[abilityID=1037].simpleDesc
   EN: Used in events
   PL: Używa w wydarzeniach

885. [AI · simpleDesc] 속박 2, 공격 위력 증가 2 얻음
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1034].simpleDesc[abilityID=10341].simpleDesc
   EN: Gain 2 Bind and Attack Power Up
   PL: Zyskuje 2 Spętania i 2 Wzrostu Mocy Ataku

886. [AI · simpleDesc] 신속 2, 수비 위력 증가 2 얻음
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1034].simpleDesc[abilityID=1034].simpleDesc
   EN: Gain 2 Haste and Defense Power Up
   PL: Zyskuje 2 Pośpiechu i 2 Wzrostu Mocy Obrony

887. [AI · simpleDesc] 분노 속성 스킬 위력 +2
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1038].simpleDesc[abilityID=1038].simpleDesc
   EN: Wrath Skill Power +2
   PL: Moc Umiejętności Grzechu Gniewu +2

888. [AI · simpleDesc] 우울 속성 스킬 위력 +2
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1039].simpleDesc[abilityID=1039].simpleDesc
   EN: Gloom Skill Power +2
   PL: Moc Umiejętności Grzechu Przygnębienia +2

889. [AI · simpleDesc] 체력 5 - 15 회복
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1040].simpleDesc[abilityID=1040].simpleDesc
   EN: Heal 5-15 HP
   PL: Odzyskuje 5-15 HP

890. [AI · simpleDesc] 색욕 속성 스킬 위력 +2
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1043].simpleDesc[abilityID=1043].simpleDesc
   EN: Lust Skill Power +2
   PL: Moc Umiejętności Grzechu Żądzy +2

891. [AI · simpleDesc] 받는 피해량 -20%
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1044].simpleDesc[abilityID=1044].simpleDesc
   EN: Damage Taken -20%
   PL: Otrzymywane obrażenia -20%

892. [AI · simpleDesc] 최대 체력의 50%만큼 회복
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1046].simpleDesc[abilityID=1046].simpleDesc
   EN: Heal 50% of max HP
   PL: Odzyskuje 50% Maks. HP

893. [AI · simpleDesc] 수비 스킬 위력 +1
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1048].simpleDesc[abilityID=1048].simpleDesc
   EN: Defense Skill Power +1
   PL: Moc Umiejętności obronnych +1

894. [AI · simpleDesc] 진동 1 추가 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1049].simpleDesc[abilityID=1049].simpleDesc
   EN: Inflict 1 additional Tremor
   PL: Nakłada 1 dodatkowy Wstrząs

895. [AI · simpleDesc] 출혈 1 추가 부여
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1050].simpleDesc[abilityID=1050].simpleDesc
   EN: Inflict 1 additional Bleed
   PL: Nakłada 1 dodatkowe Krwawienie

896. [AI · simpleDesc] 조건 충족한 가하는 피해량 +5%
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1051].simpleDesc[abilityID=10511].simpleDesc
   EN: Pride skill damage +5%
   PL: Umiejętności Pychy zadają +5% obrażeń

897. [AI · simpleDesc] 조건 충족한 정신력 -5
   źródło: EGOgift_StoryDungeon.json :: dataList[id=1051].simpleDesc[abilityID=1051].simpleDesc
   EN: Pride skills cost 5 SP
   PL: Umiejętności Pychy kosztują 5 Poczytalności

898. [AI · name] 시험 추출 : 홍염살
   źródło: EGOgift_lcbcheckup-re.json :: dataList[id=9243].name
   EN: Trial Extraction : A.B.S
   PL: Ekstrakcja : Gwiazda Płomiennego Kwiatu

899. [AI · desc] 턴 시작 시, 모든 아군이 [TakeHpHealIncrease] 2 얻음.\n[Burst] 위력 또는 [Burst] 횟수를 부여하는 공격 스킬을 보유한 인격이면 효과가 강화되어, 대신 [TakeHpHealIncrease] 4 얻음.\n\n[명령 : 용해 파우스트  E.G.O 전용 효과]\n이 E.G.O 스킬의 효과, 패시브로 회복한 체력 회복 수치의 초과량이 보호막으로 전환됨
   źródło: EGOgift_pilgrimage.json :: dataList[id=9837].desc
   EN: Turn Start: all allies gain 2 [TakeHpHealIncrease]\nFor Identities with Attack Skills that inflict [Burst] Potency or [Burst] Count: gain 4 [TakeHpHealIncrease] instead\n\n[Command : Meltdown Faust E.G.O Exclusive Effect]\nAny excess HP healing due to this E.G.O Skill or its Passive’s effects is converted to Shield
   PL: Na początku tury: wszyscy sojusznicy zyskują 2 [TakeHpHealIncrease].\nTożsamości z Umiejętnościami ataku nakładającymi Siłę lub Licznik [Burst] zyskują zamiast tego 4 [TakeHpHealIncrease].\n\n[Efekt wyłącznie dla E.G.O Faust — Rozkaz: Stopienie]\nNadwyżka HP wyleczona efektem lub Pasywką tej Umiejętności E.G.O zamienia się w Tarczę

900. [AI · simpleDesc] 명령 : 용해 파우스트 E.G.O 효과 강화
   źródło: EGOgift_pilgrimage.json :: dataList[id=9837].simpleDesc[abilityID=98372].simpleDesc
   EN: Empower Command : Meltdown Faust E.G.O
   PL: Wzmacnia E.G.O Faust — Rozkaz: Stopienie

901. [AI · desc] 공격 가중치가 2 이상인 스킬의 피해량 +15%.\n[Vibration] 위력, [Vibration] 횟수 또는 특수 진동을 부여하는 스킬이면 효과가 강화되어, 대신 피해량 +(15 + 공격 가중치 x 5)% (최대 50%).\n\n[눈부시지 않은 영광 그레고르 E.G.O 전용 효과]\n- 각성 : E.G.O 스킬의 코인을 재사용할 때마다 피해량 +20% (최대 60%)\n- 침식 : 공격 시작 전, 소모한 [MlynarWaiting] 10당 [AttackDmgUp] 1 얻음 (최대 4)
   źródło: EGOgift_pilgrimage.json :: dataList[id=9839].desc
   EN: Skills with 2+ Atk Weight deal +15% damage\nSkills that inflict [Vibration] Potency, [Vibration] Count, or ‘Unique Tremor’ deal +(15 + Atk Weight x 5)% damage instead (max 50%)\n\n[Unbrilliant Glory Gregor E.G.O Exclusive Effect]\nAwakening Skill : Deal +20% damage with every E.G.O Skill Coin Reuse (max 60%)\nCorrosion : Before attacking, gain [AttackDmgUp] for every 10 [MlynarWaiting] consumed (max 4)
   PL: Umiejętności o Wadze Ataku 2+ zadają +15% obrażeń.\nUmiejętności nakładające Siłę, Licznik [Vibration] lub Szczególny Wstrząs zadają zamiast tego +(15 + Waga Ataku x 5)% obrażeń (maks. 50%).\n\n[Efekt wyłącznie dla E.G.O Gregor — Nieolśniewająca Chwała]\n- Przebudzenie: za każde ponowne użycie Monety Umiejętności E.G.O zadaje +20% obrażeń (maks. 60%)\n- Korozja: przed atakiem zyskuje 1 [AttackDmgUp] za każde zużyte 10 [MlynarWaiting] (maks. 4)

902. [AI · simpleDesc] 눈부시지 않은 영광 그레고르 E.G.O 효과 강화
   źródło: EGOgift_pilgrimage.json :: dataList[id=9839].simpleDesc[abilityID=98392].simpleDesc
   EN: Empower Unbrilliant Glory Gregor E.G.O
   PL: Wzmacnia E.G.O Gregor — Nieolśniewająca Chwała
