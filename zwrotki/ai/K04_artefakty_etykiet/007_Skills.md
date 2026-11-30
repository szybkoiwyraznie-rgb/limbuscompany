# Zwrotka AI K04 — usunięcie przecieków etykiet pakietu z tekstów AI

Korekta: z tekstów AI usunięto przecieki etykiet elementów pakietu (`— nazwa] `, `— opis] `, `(ulepszenie N) — moneta N, efekt N — opis] `), które trafiały do gry. Pozostała treść bez zmian. Wygenerowano `tools/korekta_ai.py artefakty`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Skills` · elementów: 112

1. [AI · desc] 합 승리 시 상대의 흐트러짐 구간 상승
   źródło: Skills.json :: dataList[id=0].levelList[level=1].desc
   EN: On clash win, raise opponent’s Stagger Threshold
   PL: Po wygranej w starciu podnosi Próg Oszołomienia przeciwnika

2. [AI · name] 방어
   źródło: Skills.json :: dataList[id=0].levelList[level=1].name ; dataList[id=1000101].levelList[level=1].name
   EN: Guard
   PL: Garda

3. [AI · name] 회피
   źródło: Skills.json :: dataList[id=1000102].levelList[level=1].name ; dataList[id=1].levelList[level=1].name
   EN: Evade
   PL: Unik

4. [AI · name] 반격
   źródło: Skills.json :: dataList[id=1000103].levelList[level=1].name ; dataList[id=2].levelList[level=1].name
   EN: Counter
   PL: Kontra

5. [AI · name] E.G.O 침식
   źródło: Skills.json :: dataList[id=1000104].levelList[level=1].name
   EN: E.G.O Corrosion
   PL: Korozja E.G.O

6. [AI · desc] 합 승리 시 자신의 흐트러짐 구간 하락
   źródło: Skills.json :: dataList[id=1].levelList[level=1].desc
   EN: On clash win, lower user’s Stagger Threshold
   PL: Po wygranej w starciu obniża własny Próg Oszołomienia

7. [AI · desc] 일방공격 당할 때 반격
   źródło: Skills.json :: dataList[id=2].levelList[level=1].desc
   EN: Launched against an unopposed attack
   PL: Stosowana przy otrzymaniu ataku bez kontr

8. [AI · desc] 관측 불가
   źródło: Skills.json :: dataList[id=999901].levelList[level=1].desc ; dataList[id=999902].levelList[level=1].desc ; dataList[id=999903].levelList[level=1].desc ; dataList[id=999904].levelList[level=1].desc ; dataList[id=999905].levelList[level=1].desc ; dataList[id=999906].levelList[level=1].desc ; dataList[id=999907].levelList[level=1].desc ; dataList[id=999908].levelList[level=1].desc ; dataList[id=999909].levelList[level=1].desc
   EN: Unobservable
   PL: Poza Obserwacją

9. [AI · name] 달구어 꿰뚫기
   źródło: Skills.json :: dataList[id=999901].levelList[level=1].name
   EN: Heated Puncture
   PL: Rozżarzony Cios

10. [AI · name] 작열절삭
   źródło: Skills.json :: dataList[id=999902].levelList[level=1].name
   EN: Scorching Incision
   PL: Płonące Nacięcie

11. [AI · name] 흐름을 따라
   źródło: Skills.json :: dataList[id=999903].levelList[level=1].name
   EN: Following the Flow
   PL: Za Prądem

12. [AI · name] 길을 열도록 하지
   źródło: Skills.json :: dataList[id=999904].levelList[level=1].name
   EN: I Shall Open the Path
   PL: Otworzę Drogę

13. [AI · name] 닥치도록
   źródło: Skills.json :: dataList[id=999905].levelList[level=1].name
   EN: Silence
   PL: Milczenie

14. [AI · name] ?
   źródło: Skills.json :: dataList[id=999906].levelList[level=1].name ; dataList[id=999907].levelList[level=1].name ; dataList[id=999908].levelList[level=1].name ; dataList[id=999909].levelList[level=1].name
   EN: ?
   PL: ?

15. [AI · desc] [OnSucceedAttack] 침잠 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002501].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40002503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=40003001].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40003002].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40003003].levelList[level=3].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttack] Inflict 2 Sinking
   PL: [OnSucceedAttack] Nakłada 2 Zatonięcia

16. [AI · name] 다듬겠쏘
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002501].levelList[level=1].name
   EN: I Shell Trim
   PL: Podszlifoję

17. [AI · desc] [OnSucceedAttack] 침잠 2 부여, 침잠 횟수 1 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Sinking; Inflict +1 Sinking Count
   PL: [OnSucceedAttack] Nakłada 2 Zatonięcia i zwiększa Licznik Zatonięcia o 1

18. [AI · name] 내가 하게쏘!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002502].levelList[level=1].name
   EN: I Shell Do It!
   PL: Zrobię Zybie!

19. [AI · desc] [OnSucceedAttack] 침잠 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002503].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Sinking
   PL: [OnSucceedAttack] Nakłada 1 Zatonięcie

20. [AI · desc] [OnSucceedAttack] 대상의 정신력이 0미만이면 다음 턴에 취약 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002503].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] If target’s SP is below 0, inflict 1 Fragile next turn
   PL: [OnSucceedAttack] Przy Poczytalności <0 nakłada w nast. turze 1 Wrażliwość

21. [AI · name] 이상쩍이구료..
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002503].levelList[level=3].name
   EN: Is Ideal...
   PL: Idealneńko..

22. [AI · name] 이상은 없쏘
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002504].levelList[level=1].name
   EN: Is Nuthin' Unideal
   PL: Idealnkio Tu Nic

23. [AI · desc] [OnSucceedAttack] 마비 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Paralyze
   PL: [OnSucceedAttack] Nakłada 1 Paraliż

24. [AI · name] 흠.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002601].levelList[level=1].name
   EN: Hm.
   PL: Hm.

25. [AI · desc] [OnSucceedAttack] 다음 턴에 공격 레벨 감소 3 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002602].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Offense Level Down next turn
   PL: [OnSucceedAttack] Nakłada w następnej turze 3 Spadek Poziomu Ataku

26. [AI · name] 빠우스트가 나서죠.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002602].levelList[level=1].name
   EN: Paus will do dis.
   PL: Paus zrobzi to.

27. [AI · desc] [OnSucceedAttackHead] 다음 턴에 공격 위력 감소 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002603].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 Attack Power Down next turn
   PL: [OnSucceedAttackHead] Nakłada w następnej turze 1 Spadek Mocy Ataku

28. [AI · desc] [OnSucceedAttack] 다음 턴에 공격 위력 감소 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Attack Power Down next turn
   PL: [OnSucceedAttack] Nakłada w następnej turze 1 Spadek Mocy Ataku

29. [AI · name] 무게쭝심을 개선해야게써요.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002603].levelList[level=3].name
   EN: I Muss Impwove My Balance.
   PL: Muss Wywagę.

30. [AI · name] 무럭.. 무럭..
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002604].levelList[level=1].name
   EN: Bigger and Bigger...
   PL: Rośnie.. Rośnie.

31. [AI · desc] [WinDuel] 다음 턴에 신속 2 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002701].levelList[level=1].desc
   EN: [WinDuel] Gain 2 Haste next turn
   PL: [WinDuel] Zyskuje 2 Pośpiechu w następnej turze

32. [AI · name] 쩡이!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002701].levelList[level=1].name
   EN: Jussis!
   PL: Dzengi!

33. [AI · desc] [OnSucceedAttackHead] 출혈 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002702].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 Bleed
   PL: [OnSucceedAttackHead] Nakłada 2 Krwawienia

34. [AI · desc] [WinDuel] 다음 턴에 공격 위력 증가 2 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002702].levelList[level=1].desc
   EN: [WinDuel] Gain 2 Attack Power Up next turn
   PL: [WinDuel] Zyskuje 2 Wzrost Mocy Ataku w następnej turze

35. [AI · name] 쩡이!!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002702].levelList[level=1].name
   EN: Jussis!!
   PL: Dzengi!!

36. [AI · desc] [OnSucceedAttackHead] 출혈 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002703].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=40002703].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 Bleed
   PL: [OnSucceedAttackHead] Nakłada 1 Krwawienie

37. [AI · desc] [OnSucceedAttack] 출혈 횟수 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002703].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Bleed count
   PL: [OnSucceedAttack] Nakłada +2 Licznika Krwawienia

38. [AI · desc] 속도가 10 이상일 때 코인 위력 +2
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002703].levelList[level=3].desc
   EN: At 10+ Speed, Coin Power +2
   PL: Przy Szybkości 10 lub wyższej Moc Monet +2

39. [AI · name] 쩡이!!!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002703].levelList[level=3].name
   EN: Jussis!!!
   PL: Dzengi!!!

40. [AI · name] 쩡이?
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002704].levelList[level=1].name
   EN: Jussis?
   PL: Dzengi?

41. [AI · desc] [OnSucceedAttack] 다음 턴에 호흡 2 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002801].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40002803].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Gain 2 Poise next turn
   PL: [OnSucceedAttack] Zyskuje 2 Oddechu w następnej turze

42. [AI · name] 훗.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002801].levelList[level=1].name
   EN: Heh.
   PL: Heh.

43. [AI · desc] 대상이 이번 턴에 피해를 받은 상태면 피해량 +30%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002802].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40002802].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: If target took damage this turn, deal +30% damage
   PL: Jeżeli cel otrzymał obrażenia w tej turze, zadaje +30% obrażeń

44. [AI · name] 단쭉.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002802].levelList[level=1].name
   EN: Shotening.
   PL: Skrócence.

45. [AI · desc] [StartBattle] [SlashDamageUp] 2 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002803].levelList[level=3].desc
   EN: [StartBattle] Gain 2 [SlashDamageUp]
   PL: [StartBattle] Zyskuje 2 [SlashDamageUp]

46. [AI · name] 닭. 모. 분.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002803].levelList[level=3].name
   EN: S.C.N.C.
   PL: S.C.N.C.

47. [AI · name] 개. 판.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002804].levelList[level=1].name
   EN: F.U.
   PL: Cha. Os.

48. [AI · desc] [OnSucceedAttack] 진동 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002901].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40002901].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 1 Tremor
   PL: [OnSucceedAttack] Nakłada 1 Wstrząsu

49. [AI · name] 맡겨주십쇼.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002901].levelList[level=1].name
   EN: Leave this to me.
   PL: Powierz Zybie.

50. [AI · desc] [OnSucceedAttack] 진동 폭발
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002902].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40003103].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst
   PL: [OnSucceedAttack] Wywołuje Wybuch Wstrząsu

51. [AI · desc] [WhenUse] 다음 턴에 수비 위력 증가 3 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002902].levelList[level=1].desc
   EN: [WhenUse] Gain 3 Defense Power Up next turn
   PL: [WhenUse] Zyskuje 3 Wzrost Mocy Obrony w następnej turze

52. [AI · name] 메잉 요리 준비.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002902].levelList[level=1].name
   EN: Prepare le Plat-doo-joor.
   PL: Plat-doo-joor.

53. [AI · desc] [OnSucceedAttackHead] [Vibration] 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002903].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=40002903].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=40002903].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 [Vibration]
   PL: [OnSucceedAttackHead] Nakłada 1 [Vibration]

54. [AI · desc] [OnSucceedAttack] 진동 횟수 2 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002903].levelList[level=3].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +2 Tremor Count
   PL: [OnSucceedAttack] Zwiększa Licznik Wstrząsu o 2

55. [AI · desc] 다음 턴에 [Protection] 3 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002903].levelList[level=3].desc
   EN: Gain 3 [Protection] next turn
   PL: Zyskuje 3 [Protection] w następnej turze

56. [AI · name] 미장쁠라쓰.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002903].levelList[level=3].name
   EN: Mizanplas.
   PL: Mizanplas.

57. [AI · name] 음.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40002904].levelList[level=1].name
   EN: Mm.
   PL: Mm.

58. [AI · name] 잘해보짜꾸요~
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003001].levelList[level=1].name
   EN: Lets Get Dis~
   PL: Zoba się~

59. [AI · desc] [OnSucceedAttack] 파열 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003002].levelList[level=1].coinlist[#1].coindescs[#0].desc ; dataList[id=40003003].levelList[level=3].coinlist[#1].coindescs[#2].desc ; dataList[id=40003401].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40003501].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Rupture
   PL: [OnSucceedAttack] Nakłada 2 Rozdarcia

60. [AI · desc] 이전 턴에 피해를 받지 않은 경우 코인 위력 +1
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003002].levelList[level=1].desc
   EN: If this unit did not take damage in the previous turn, Coin Power +1
   PL: Jeżeli w poprzedniej turze nie otrzymała obrażeń, Moc Monet +1

61. [AI · name] 싱기하네요~
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003002].levelList[level=1].name
   EN: That's Weally Cool~
   PL: Zaskakujoce~

62. [AI · desc] [OnSucceedAttackHead] 공격 위력 감소 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003003].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 Attack Power Down
   PL: [OnSucceedAttackHead] Nakłada 2 Spadek Mocy Ataku

63. [AI · desc] 이전 턴에 피해를 받지 않았다면 코인 위력 +2
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003003].levelList[level=3].desc
   EN: If this unit did not take damage in the previous turn, Coin Power +2
   PL: Jeżeli w poprzedniej turze nie otrzymała obrażeń, Moc Monet +2

64. [AI · name] 쩨 취향은 아니네요!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003003].levelList[level=3].name
   EN: Not My Taste!
   PL: To nie moj gust!

65. [AI · name] 맛있쓸까요?
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003004].levelList[level=1].name
   EN: Is Yummy?
   PL: Zasmakuje Wam?

66. [AI · desc] [OnSucceedAttack] 진동 3 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003101].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40003202].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 3 Tremor
   PL: [OnSucceedAttack] Nakłada 3 Wstrząsu

67. [AI · name] 히히히!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003101].levelList[level=1].name
   EN: Hehehe!
   PL: Hihihi!

68. [AI · desc] [OnSucceedAttackHead] 진동 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003102].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 2 Tremor
   PL: [OnSucceedAttackHead] Nakłada 2 Wstrząsu

69. [AI · desc] [WhenUse] 다음 턴에 공격 위력 증가, 피해량 증가 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003102].levelList[level=1].desc
   EN: [WhenUse] Gain Attack Power Up and Damage Up next turn
   PL: [WhenUse] Zyskuje Wzrost Mocy Ataku i Wzrost Obrażeń w następnej turze

70. [AI · name] 따리 몽뚱이!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003102].levelList[level=1].name
   EN: Brek Your Leg Wib Leg!
   PL: Zlamzy Nożyzko!

71. [AI · desc] [OnSucceedAttackHead] 다음 코인 위력 +2
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003103].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Next Coin has +2 Power
   PL: [OnSucceedAttackHead] Następna moneta zyskuje Moc +2

72. [AI · name] 쭉어!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003103].levelList[level=3].name
   EN: Dye!!
   PL: Zdziesz!

73. [AI · name] 멀빠!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003104].levelList[level=1].name
   EN: ... Wacha Lookin' at?!
   PL: Cego Patrzysz?!

74. [AI · desc] [OnSucceedAttack] 진동 횟수 1 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003201].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +1 Tremor Count
   PL: [OnSucceedAttack] Zwiększa Licznik Wstrząsu o 1

75. [AI · name] 야아!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003201].levelList[level=1].name
   EN: Heeey!
   PL: Heeej!

76. [AI · desc] [WinDuel] 수비 위력 감소 3 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003202].levelList[level=1].desc
   EN: [WinDuel] Inflict 3 Defense Power Down
   PL: [WinDuel] Nakłada 3 Spadek Mocy Obrony

77. [AI · name] 잘했쪼?
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003202].levelList[level=1].name
   EN: Did I Do Good?
   PL: Zrobiłam dobrze?

78. [AI · desc] [OnSucceedAttack] 진동 폭발. 타격 취약 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003203].levelList[level=3].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Trigger Tremor Burst; inflict 1 Blunt Fragility
   PL: [OnSucceedAttack] Wywołuje Wybuch Wstrząsu. Nakłada 1 Kruchość Uderzenia

79. [AI · name] 째료 내놔!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003203].levelList[level=3].name
   EN: Gimme Yer Meats!
   PL: Dawaj Mięsko!

80. [AI · name] 혼내쭈세요!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003204].levelList[level=1].name
   EN: Kick Its Butt, Plis!
   PL: Oskargaj To!

81. [AI · desc] [OnSucceedAttack] 출혈 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003301].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40003302].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40003302].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict 2 Bleed
   PL: [OnSucceedAttack] Nakłada 2 Krwawienia

82. [AI · name] 응흥흥~
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003301].levelList[level=1].name
   EN: Hm Hm Hm~
   PL: Hm Hm Hm~

83. [AI · desc] [OnSucceedAttackHead] 출혈 횟수 1 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003302].levelList[level=1].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict +1 Bleed Count
   PL: [OnSucceedAttackHead] Zwiększa Licznik Krwawienia o 1

84. [AI · name] 마시께따.
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003302].levelList[level=1].name
   EN: Sho Tashty!
   PL: Pyszo!

85. [AI · desc] [OnSucceedAttackHead] [Laceration] 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003303].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=40003303].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=40003303].levelList[level=3].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 [Laceration]
   PL: [OnSucceedAttackHead] Nakłada 1 [Laceration]

86. [AI · desc] [OnSucceedAttack] 대상의 [Laceration]이 6 이상이면, 피해량 +20%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003303].levelList[level=3].coinlist[#3].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has 6+ [Laceration], deal +20% damage
   PL: [OnSucceedAttack] Jeżeli cel ma 6+ [Laceration], zadaje +20% obrażeń

87. [AI · desc] 자신의 정신력이 0 미만이면 스킬 위력 +1
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003303].levelList[level=3].desc
   EN: At 0- SP, Skill Power +1
   PL: Przy Poczytalności poniżej 0 Moc Umiejętności +1

88. [AI · name] 먹을 꺼가 생겼따!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003303].levelList[level=3].name
   EN: Sumthing to Eat!
   PL: Mam Co Jeść!

89. [AI · name] 먹을 꺼 줄까?
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003304].levelList[level=1].name
   EN: Wan Tasty Food?
   PL: Daccie Coś?

90. [AI · name] 이리 와!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003401].levelList[level=1].name
   EN: C'mere!
   PL: Chodź Tu!

91. [AI · desc] [WinDuel] 피해량 +30%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003402].levelList[level=1].desc
   EN: [WinDuel] Deal +30% damage
   PL: [WinDuel] Zadaje +30% obrażeń

92. [AI · name] 용기내써!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003402].levelList[level=1].name
   EN: I'm Gonna be Bwave, too...!
   PL: Odwago!

93. [AI · desc] [OnSucceedAttackHead] 파열 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003403].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=40003403].levelList[level=3].coinlist[#1].coindescs[#0].desc ; dataList[id=40003403].levelList[level=3].coinlist[#2].coindescs[#0].desc ; dataList[id=40003501].levelList[level=1].coinlist[#2].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 1 Rupture
   PL: [OnSucceedAttackHead] Nakłada 1 Rozdarcie

94. [AI · desc] [WinDuel] 공격 위력 증가 1 얻음
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003403].levelList[level=3].desc
   EN: [WinDuel] Gain 1 Attack Power Up
   PL: [WinDuel] Zyskuje 1 Wzrost Mocy Ataku

95. [AI · name] 그... 양념을..!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003403].levelList[level=3].name
   EN: Your Marinade...! I'll Puwge—
   PL: Tę... Marynatę..!

96. [AI · name] 엉님! 엉님!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003404].levelList[level=1].name
   EN: Bwo! Bwo!
   PL: Bwo! Bwo!

97. [AI · name] 째료 조달!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003501].levelList[level=1].name
   EN: Pwocure Ingwedient!
   PL: Składniqa!

98. [AI · desc] 대상보다 속도가 빠르면 피해량 +20%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003502].levelList[level=1].coinlist[#0].coindescs[#0].desc ; dataList[id=40003502].levelList[level=1].coinlist[#1].coindescs[#0].desc
   EN: If this unit's Speed is faster than target’s, deal +20% damage
   PL: Jeżeli Szybkość jest wyższa niż celu, zadaje +20% obrażeń

99. [AI · name] 짝쩐 개시!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003502].levelList[level=1].name
   EN: Commewce Opewation!
   PL: Opeqacja!

100. [AI · desc] [OnSucceedAttack] 파열 횟수 1 증가
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003503].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=40003602].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttack] Inflict +1 Rupture Count
   PL: [OnSucceedAttack] Zwiększa Licznik Rozdarcia o 1

101. [AI · desc] 대상의 체력이 50% 이상이면, 피해량 +20%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003503].levelList[level=3].desc
   EN: If target is at 50%+ HP, deal +20% damage
   PL: Jeżeli cel ma 50% HP lub więcej, zadaje +20% obrażeń

102. [AI · name] 꼬스 요리 준비!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003503].levelList[level=3].name
   EN: Gaswonomical Experrance!
   PL: Gastwonomia!

103. [AI · name] 혼내쭈십쇼!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003504].levelList[level=1].name
   EN: Teach Dem a Lesson, Executive Teach!
   PL: Oskargaj Ich!

104. [AI · desc] [OnSucceedAttackHead] 파열 4 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003601].levelList[level=1].coinlist[#0].coindescs[#0].desc
   EN: [OnSucceedAttackHead] Inflict 4 Rupture
   PL: [OnSucceedAttackHead] Nakłada 4 Rozdarcia

105. [AI · name] 찝게!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003601].levelList[level=1].name
   EN: Clo Grabber!
   PL: Chwytacz Klopka!

106. [AI · desc] [OnSucceedAttackHead] 관통 취약 1 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003602].levelList[level=1].coinlist[#0].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Inflict 1 Pierce Fragility
   PL: [OnSucceedAttackHead] Nakłada 1 Kruchość Przebijania

107. [AI · desc] [OnSucceedAttackHead] 파열 2 부여
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003602].levelList[level=1].coinlist[#0].coindescs[#2].desc
   EN: [OnSucceedAttackHead] Inflict 2 Rupture
   PL: [OnSucceedAttackHead] Nakłada 2 Rozdarcia

108. [AI · name] 싸울 쑤 바께..
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003602].levelList[level=1].name
   EN: Havta Faight...
   PL: Wawalczyć..

109. [AI · desc] [OnSucceedAttack] 대상에게 [Burst]이 있을 때 피해량 +10%
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003603].levelList[level=3].coinlist[#0].coindescs[#0].desc ; dataList[id=40003603].levelList[level=3].coinlist[#1].coindescs[#0].desc
   EN: [OnSucceedAttack] If target has [Burst], deal +10% damage
   PL: [OnSucceedAttack] Jeżeli cel ma [Burst], zadaje +10% obrażeń

110. [AI · desc] [OnSucceedAttackHead] 피해량의 30%만큼 체력 회복
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003603].levelList[level=3].coinlist[#1].coindescs[#1].desc
   EN: [OnSucceedAttackHead] Heal HP equal to 30% damage dealt
   PL: [OnSucceedAttackHead] Odzyskuje HP równy 30% zadanych obrażeń

111. [AI · name] 이야아!!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003603].levelList[level=3].name
   EN: Hiyah!!
   PL: Hija!!

112. [AI · name] 벌레, 아냐!
   źródło: Skills_personality-x1p1c1.json :: dataList[id=40003604].levelList[level=1].name
   EN: Am Not Buggy!
   PL: Nie Robak!
