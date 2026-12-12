# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleKeywords` · elementów: 54

1. [AI · desc] - 최댓값: 3\n- 턴 종료 시 파열 2, 파열 횟수 2 증가\n- 턴 종료 시 수치가 1 이상이면, 다음 턴에 속도가 1로 고정됨.\n- 턴 종료 시 수치가 2가 되면, 20의 탐식 피해를 입음.\n- 턴 종료 시 수치가 3이 되면, 다음 턴에 강제 흐트러짐 상태가 됨.  버프 제거 및 연결된 가시 올가미 제거됨.\n- 턴 시작 시 1 증가
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=ThornNoose].desc
   EN: - Max Stack: 3\n- Turn End: gain 2 Rupture and +2 Rupture Count\n- Turn End: at 1+ Stack, fix this unit's Speed to 1.\n- Turn End: at 2 Stack, take 20 Gluttony damage.\n- Turn End: at 3 Stack, become forcibly Staggered next turn. This effect and the connected Barbed Lasso both expire.\n- Gain 1 at Turn Start
   PL: - Maks. 3 stosów\n- Na koniec tury zyskuje 2 Siły Rozdarcia i 2 Licznika Rozdarcia\n- Na koniec tury przy 1+ stosach Szybkość w następnej turze wynosi 1.\n- Na koniec tury przy 2 stosach otrzymuje 20 obrażeń Obżarstwa.\n- Na koniec tury przy 3 stosach przechodzi w wymuszone Przełamanie w następnej turze; efekt i połączona Kolczasta Pętla znikają.\n- Na początku tury rośnie o 1

2. [AI · name] 가시 올가미
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=ThornNoose].name
   EN: Barbed Lasso
   PL: Kolczasta Pętla

3. [AI · desc] - 최댓값: 20\n- '엄지 제자 - 루치오'와 합을 진행할 시 '엄지 제자 - 루치오'의 스킬 위력과 피해량 증가\n- 매 턴마다 '엄지 제자 - 루치오'와 합을 하지 않으면 턴 종료 시 소멸
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=DuelEdge].desc
   EN: - Max Stack: 20\n- 'The Thumb Apprentice - Lucio' gains Skill Power and deals more damage with every Clash with this unit\n- Expires at Turn End if this unit did not Clash with 'The Thumb Apprentice - Lucio' this turn
   PL: - Maks. wartości: 20\n- W Starciu z „Uczniem z Kciuka - Lucio” Umiejętności tego wroga zyskują Siłę i zadają więcej obrażeń\n- Znika na koniec tury, jeżeli w tej turze nie odbyło się Starcie z „Uczniem z Kciuka - Lucio"

4. [AI · desc] - '엄지 제자 - 루치오'와 합을 진행할 시 합 위력 -1\n- '엄지 제자 - 루치오'에게 가하는 피해량 -20%
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=HostageCharon].desc
   EN: - When Clashing with 'The Thumb Apprentice - Lucio', Clash Power -1\n- Deal -20% damage to 'The Thumb Apprentice - Lucio'
   PL: - W Starciu z „Uczniem z Kciuka - Lucio” Moc Starcia -1\n- Zadaje -20% obrażeń „Uczniowi z Kciuka - Lucio"

5. [AI · desc] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=RyoshuSlotPlusA1C9].desc
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)\n- Cannot Retreat
   PL: - Liczba Slotów Umiejętności +1\n- Zadaje +10% obrażeń wrogom z Domu Pająków\n- Po Przełamaniu wychodzi z Przełamania na początku następnej tury i zyskuje 1 Wzrost Mocy Ataku (1 raz na walkę)\n- Wycofanie niemożliwe

6. [AI · summary] 거미집 소속 적에게 가하는 피해량 증가
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=RyoshuSlotPlusA1C9].summary
   EN: Deal more damage to The House of Spiders enemies
   PL: Zadaje więcej obrażeń wrogom z Domu Pająków

7. [AI · desc] - 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=RyoshuStartA1C9].desc
   EN: - Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)
   PL: - Zadaje +10% obrażeń wrogom z Domu Pająków\n- Po Przełamaniu wychodzi z Przełamania na początku następnej tury i zyskuje 1 Wzrost Mocy Ataku (1 raz na walkę)

8. [AI · name] 엄지 아비의 명령
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=TeachersCommand].name
   EN: The Thumb Nursefather's Command
   PL: Rozkaz Piastuna z Kciuka

9. [AI · desc] - 스킬 슬롯 수 +1\n- 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (턴당 1회)\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=RyoshuParrySoji].desc
   EN: - Skill Slot +1\n- Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn (once per turn)\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Liczba Slotów Umiejętności +1\n- Zadaje i otrzymuje +20% obrażeń od i wobec Piastuna z Małego Palca; po wygranym Starciu zadaje Piastunowi z Małego Palca 5 obrażeń Poczytalności\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku (1 raz na turę)\n- W tej walce po użyciu Umiejętności zyskuje +1 Zasób E.G.O Grzechu tej Umiejętności i +1 losowy Zasób E.G.O najmniej posiadanego Grzechu (2 razy na turę)\n- Wycofanie niemożliwe

10. [AI · desc] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작 시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=RyoshuStartA1C9P2].desc
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)
   PL: - Liczba Slotów Umiejętności +1\n- Zadaje +10% obrażeń wrogom z Domu Pająków\n- Po Przełamaniu wychodzi z Przełamania na początku następnej tury i zyskuje 1 Wzrost Mocy Ataku (1 raz na walkę)

11. [AI · desc] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (턴당 1회)\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Ryoshu_IndexFightBuff].desc
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn (once per turn)\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Liczba Slotów Umiejętności +1\n- Zadaje +10% obrażeń wrogom z Domu Pająków\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku (1 raz na turę)\n- W tej walce po użyciu Umiejętności zyskuje +1 Zasób E.G.O Grzechu tej Umiejętności i +1 losowy Zasób E.G.O najmniej posiadanego Grzechu (2 razy na turę)\n- Wycofanie niemożliwe

12. [AI · flavor] ‘그러니 칼날을 아낀다. 준비가 되었을 때, 다시 거미집으로 들어간다.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=CutbondRyoshu].flavor
   EN: 'So I must hold back on using the blade. And once I'm ready, I will return to that House.'
   PL: „Dlatego muszę oszczędzać ostrze. A gdy będę gotowa, wrócę do Domu Pająków.”

13. [AI · desc] - 기본 공격 레벨 20 감소\n- 기본 방어 레벨 20 감소\n- 수감자 및 조력자의 퇴각 관련 기능이 작동하지 않음\n- 약지 제자가 전투 가능 상태면, 턴 시작 시 보호 7 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObservationTheRings].desc
   EN: - Base Offense Level -20\n- Base Defense Level -20\n- The Sinners & Assist Units' Retreat-related abilities do not activate\n- Turn Start: Gain 7 Protection if The Ring Apprentice has not retreated from this Encounter
   PL: - Podstawowy Poziom Ataku -20\n- Podstawowy Poziom Obrony -20\n- Funkcje wycofania Grzeszników i jednostek wsparcia nie działają\n- Jeżeli Uczeń z Serdecznego Palca jest gotów do walki, na początku tury zyskuje 7 Ochrony

14. [AI · name] 중지 - 원한 문신 [<s>큰 형님</s>]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ReinforcedTattooSpider].name
   EN: The Middle - Vengeance Tattoo [<s>Great Brother</s>]
   PL: Środkowy - Tatuaż urazy [<s>Wielki Brat</s>]

15. [AI · desc] - 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능 (아군 포함)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiThree].desc
   EN: - Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat (including allies)
   PL: - Zadaje i otrzymuje +20% obrażeń od i wobec Piastuna z Małego Palca; po wygranym Starciu zadaje Piastunowi z Małego Palca 5 obrażeń Poczytalności\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku\n- W tej walce po użyciu Umiejętności zyskuje +1 Zasób E.G.O Grzechu tej Umiejętności i +1 losowy Zasób E.G.O najmniej posiadanego Grzechu (2 razy na turę)\n- Wycofanie niemożliwe (w tym sojuszników)

16. [AI · desc] - 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiTwo].desc
   EN: - Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn\n- Cannot Retreat
   PL: - Zadaje i otrzymuje +20% obrażeń od i wobec Piastuna z Małego Palca; po wygranym Starciu zadaje Piastunowi z Małego Palca 5 obrażeń Poczytalności\n- Przy otrzymaniu obrażeń, które przełamałyby ją, nie zostaje przełamana i usuwa dany Próg Przełamania; w następnej turze zyskuje 1 Wzrost Mocy Ataku\n- Wycofanie niemożliwe

17. [AI · desc] - 스킬 슬롯 수 +3\n소지 아비에게 가하는 피해량 +50%\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiWe].desc
   EN: - Skill Slot +3\n- Deal +50% damage to The Pinky Nursefather\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Liczba Slotów Umiejętności +3\nZadaje +50% obrażeń Piastunowi z Małego Palca\n- W tej walce po użyciu Umiejętności zyskuje +1 Zasób E.G.O Grzechu tej Umiejętności i +1 losowy Zasób E.G.O najmniej posiadanego Grzechu (2 razy na turę)\n- Wycofanie niemożliwe

18. [AI · desc] 속도가 1로 고정되며, ‘엄지 아비 - 발렌치나’ 모든 공격 스킬의 타겟으로 지정됨
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=TeachersPrey].desc
   EN: Fix this unit's Speed to 1; all Attack Skills of "The Thumb Nursefather - Valencina" targets this unit
   PL: Szybkość zostaje zablokowana na 1; wszystkie Umiejętności ataku „Piastuna z Kciuka - Valenciny” celują w tę jednostkę

19. [AI · desc] 중지 아비 - 마티아스나 중지 제자 - 키라가 이 효과를 보유한 대상에게 스킬 적중시 정신력 회복 7 (스킬당 1회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=VengeanceBookSpider].desc
   EN: When The Middle Nursefather - Matthias or The Middle Apprentice - Kira uses a Skill to hit a target who has this effect, they heal 7 SP (once per Skill)
   PL: Gdy Piastun ze Środkowego Palca - Matthias albo Uczeń ze Środkowego Palca - Kira trafi Umiejętnością cel z tym efektem, odzyskuje 7 Poczytalności (1 raz na Umiejętność)

20. [AI · desc] - 적에게 공격 적중 시, (50/스킬의 코인 수)% 확률로 사용한 스킬 속성의 E.G.O 자원 1개 얻음\n- 아군의 스킬 공격 종료 시 적이 사망했다면, 가장 적게 보유한 무작위 E.G.O 자원 2개 얻음\n- 이번 전투에서 다음 E.G.O 스킬 사용 시, 소모한 자원을 종류 별로 1개씩 획득 (오버클록 시, 2개씩 획득)\n· 영작오 홍루\n· 명령 : 용해 파우스트\n· 눈부시지 않은 영광 그레고르\n· 파도의 만가 이스마엘
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=BitOfEmotion].desc
   EN: - On Hit against enemies: (50 / # of Coins)% chance to gain 1 E.G.O resource corresponding to the used Skill's Affinity\n- When an enemy dies after an allied unit's Skill attack ends, gain 2 least-owned E.G.O Resources\n- In an Encounter, gain 1 E.G.O resource of each Affinity consumed when using the following E.G.O Skills (2 of each when using Overclocked Skills)\n· To Remain Oneself Hong Lu\n· Command : Meltdown Faust\n· Unbrilliant Glory Gregor\n· Tidal Elegy Ishmael
   PL: - Przy trafieniu wrogów: (50 / liczba Monet Umiejętności)% szans na 1 Zasób E.G.O Grzechu użytej Umiejętności\n- Gdy po zakończeniu ataku Umiejętnością sojusznika ginie wrog, zyskuje 2 najmniej posiadanych Zasobów E.G.O\n- W tej walce przy użyciu następujących Umiejętności E.G.O odzyskuje po 1 Zasobie E.G.O każdego zużytego Grzechu (2 sztuki przy Przeciążeniu)\n· Pozostać Sobą Hong Lu\n· Rozkaz: Stopienie Faust\n· Nieolśniewająca Chwała Gregor\n· Elegia Fal Ishmael

21. [AI · desc] - 적안과 참회를 보유할 수 없음\n- 기본 스킬 효과로 적안 획득 시, 자신과 현재 체력 비율이 가장 낮은 아군의 체력을 자신의 최대 체력의 (적안 획득량)%만큼 회복 (턴 당 2회)\n- 기본 스킬 효과로 참회 획득 시, 자신과 현재 정신력이 가장 낮은 아군의 정신력을 (참회 획득량/2)만큼 회복 (턴 당 2회)\n- 턴 종료 시 효과 소멸됨
   źródło: BattleKeywords-walpu4.json :: dataList[id=Emptiness].desc
   EN: - Cannot maintain Red Eyes & Penitence\n- When gaining Red Eyes with Base Skill effects, heal self and 1 ally with the lowest HP percentage by (Red Eyes gained)% of this unit's max HP (2 times per turn)\n- When gaining Penitence with Base Skill effects, heal self and 1 ally with the least SP by ((Penitence gained)/2) SP (2 times per turn)\n- Turn End: this effect expires
   PL: - Nie może posiadać Czerwonych Oczu ani Skruchy\n- Gdy efektem podstawowej Umiejętności zyskuje Czerwone Oczy, leczy siebie i sojusznika z najniższym procentem HP o (uzyskane Czerwone Oczy)% własnego Maks. HP (2 na turę)\n- Gdy efektem podstawowej Umiejętności zyskuje Skruchę, leczy siebie i sojusznika z najniższą Poczytalnością o (uzyskana Skrucha/2) Poczytalności (2 na turę)\n- Na koniec tury efekt znika

22. [AI · desc] - 기본 스킬 코인 효과의 출혈 부여 값 +1\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 적안\n· 2단계 (8~15) : 적안 - 경계\n· 3단계 (16~20) : 적안 - 포식\n- 버프를 강화하면 기본 스킬 코인 효과의 출혈 부여량이 강화 단계만큼 증가 (최대 3)
   źródło: BattleKeywords-walpu4.json :: dataList[id=RedEyeFirst].desc
   EN: - Base Skill Coin effects inflict +1 more Bleed\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Resource used by certain Skills for additional effects\n- Enhances the buff based on Value\n· Stage 1 (1~7) : Red Eyes\n· Stage 2 (8~15) : Red Eyes - Alert\n· Stage 3 (16~20) : Red Eyes - Devouring\n- The amount of additional bleed inflicted by the first line of this buff is equal to the buff enhancement Stage (max 3)
   PL: - Podstawowe monety Umiejętności ataku nadają +1 więcej Krwawienia\n- Maks. wartość: 20\n- Szczególne ładowanie (stała moc)\n- Zasób zużywany przez określone Umiejętności dla dodatkowych efektów\n- Według wartości wzmocnienie przechodzi przez etapy:\n · Etap 1 (1–7): Czerwone Oczy\n · Etap 2 (8–15): Czerwone Oczy - Czujność\n · Etap 3 (16–20): Czerwone Oczy - Pożeranie\n- Pierwsza linia tego wzmocnienia nadaje dodatkowe Krwawienie równe etapowi wzmocnienia (maks. 3)

23. [AI · desc] - 기본 스킬 코인 효과의 출혈 부여 값 +2\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 적안\n· 2단계 (8~15) : 적안 - 경계\n· 3단계 (16~20) : 적안 - 포식\n- 버프를 강화하면 기본 스킬 코인 효과의 출혈 부여량이 강화 단계만큼 증가 (최대 3)
   źródło: BattleKeywords-walpu4.json :: dataList[id=RedEyeSecond].desc
   EN: - Base Skill Coin effects inflict +2 more Bleed\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Resource used by certain Skills for additional effects\n- Enhances the buff based on Value\n· Stage 1 (1~7) : Red Eyes\n· Stage 2 (8~15) : Red Eyes - Alert\n· Stage 3 (16~20) : Red Eyes - Devouring\n- The amount of additional bleed inflicted by the first line of this buff is equal to the buff enhancement Stage (max 3)
   PL: - Podstawowe monety Umiejętności ataku nadają +2 więcej Krwawienia\n- Maks. wartość: 20\n- Szczególne ładowanie (stała moc)\n- Zasób zużywany przez określone Umiejętności dla dodatkowych efektów\n- Według wartości wzmocnienie przechodzi przez etapy:\n · Etap 1 (1–7): Czerwone Oczy\n · Etap 2 (8–15): Czerwone Oczy - Czujność\n · Etap 3 (16–20): Czerwone Oczy - Pożeranie\n- Pierwsza linia tego wzmocnienia nadaje dodatkowe Krwawienie równe etapowi wzmocnienia (maks. 3)

24. [AI · name] 적안 - 경계
   źródło: BattleKeywords-walpu4.json :: dataList[id=RedEyeSecond].name
   EN: Red Eyes - Alert
   PL: Czerwone Oczy - Czujność

25. [AI · desc] - 기본 스킬 코인 효과의 출혈 부여 값 +3\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 적안\n· 2단계 (8~15) : 적안 - 경계\n· 3단계 (16~20) : 적안 - 포식\n- 버프를 강화하면 기본 스킬 코인 효과의 출혈 부여량이 강화 단계만큼 증가 (최대 3)
   źródło: BattleKeywords-walpu4.json :: dataList[id=RedEyeThird].desc
   EN: - Base Skill Coin effects inflict +3 more Bleed\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Resource used by certain Skills for additional effects\n- Enhances the buff based on Value\n· Stage 1 (1~7) : Red Eyes\n· Stage 2 (8~15) : Red Eyes - Alert\n· Stage 3 (16~20) : Red Eyes - Devouring\n- The amount of additional bleed inflicted by the first line of this buff is equal to the buff enhancement Stage (max 3)
   PL: - Podstawowe monety Umiejętności ataku nadają +3 więcej Krwawienia\n- Maks. wartość: 20\n- Szczególne ładowanie (stała moc)\n- Zasób zużywany przez określone Umiejętności dla dodatkowych efektów\n- Według wartości wzmocnienie przechodzi przez etapy:\n · Etap 1 (1–7): Czerwone Oczy\n · Etap 2 (8–15): Czerwone Oczy - Czujność\n · Etap 3 (16–20): Czerwone Oczy - Pożeranie\n- Pierwsza linia tego wzmocnienia nadaje dodatkowe Krwawienie równe etapowi wzmocnienia (maks. 3)

26. [AI · name] 적안 - 포식
   źródło: BattleKeywords-walpu4.json :: dataList[id=RedEyeThird].name
   EN: Red Eyes - Devouring
   PL: Czerwone Oczy - Pożeranie

27. [AI · desc] - 스킬 슬롯 수 +1\n- 스킬 3 수량 +1, 대신 스킬 1 수량 -1\n- 사용하는 기본 공격 스킬에서 탄환을 소모하는 수만큼 피해량 +10%\n- 사용하는 공격 스킬에서 탄환을 얻는 스킬은 현재 보유한 마탄만큼 피해량 +10% (가장 높은 피해량 증가가 반영됨)\n- 스킬로 적 처치 시 자신을 포함하여 정신력이 가장 낮은 아군 2명 정신력 25 회복, 적을 처치한 스킬 속성의 E.G.O 자원 +2, 나머지 속성의 E.G.O 자원 +1
   źródło: BattleKeywords-walpu5.json :: dataList[id=AllSetForShooting].desc
   EN: - Skill Slot +1\n- Modify Skill pool: Gain 1 use of Skill 3, but lose 1 use of Skill 1\n- Deal +10% damage for every Ammo the Base Attack Skill spends\n- Attack Skills that gain Ammo deal +10% damage for every Magic Bullet (applies whichever that has the highest damage gain)\n- On Kill with a Skill: heal 25 SP for 2 allies(including self) with the least SP; +2 E.G.O resources for the Affinity of the Skill that defeated the target; +1 E.G.O resource for all other Affinities
   PL: - Liczba slotów Umiejętności +1\n- Liczba Umiejętności 3: +1, w zamian liczba Umiejętności 1: -1\n- Zadaje +10% obrażeń za każdą Amunicję zużytą przez użytą podstawową Umiejętność ataku\n- Podstawowe Umiejętności ataku, które zyskują Amunicję, zadają +10% obrażeń za każdą Zaczarowaną Kulę (liczy się wariant dający najwyższy wzrost obrażeń)\n- Przy zabiciu wroga Umiejętnością leczy 25 Poczytalności u 2 sojuszników (w tym siebie) z najniższą Poczytalnością; +2 zasobu E.G.O atrybutu zabijającej Umiejętności, +1 zasobu każdego pozostałego atrybutu

28. [AI · name] 오혈
   źródło: BattleKeywords.json :: dataList[id=CondensedBlood].name
   EN: Tarnished Blood
   PL: Skażona Krew

29. [AI · name] 쥐는 자의 주시
   źródło: BattleKeywords.json :: dataList[id=Cromer_Target].name
   EN: Gaze of the One Who Grips
   PL: Spojrzenie Dzierżącej

30. [AI · desc] 기본값: 0\n최댓값: 3\n- 자신의 조작 패널에서 가장 왼쪽의 기본 공격 스킬이 파괴 불가 코인이 됨\n- 턴 시작 시 수치당 공격 레벨 증가 2, 방어 레벨 감소 2 얻음\n- 턴 시작 시 수치가 3 이상이면, 오혈 1 얻음 (전투당 1회)\n- 턴 종료 시 1 증가\n※ 위 효과만으로 증가할 수 있음\n- 사망, 퇴각 시 제거됨\n\n- 이번 턴에 체력이 0이 되는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함.\n이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 '오혈읍루 - 종'스킬을 사용함. 해당 스킬 종료 시 매화첨 제거.\n턴 종료시 체력이 1이 되는 피해를 받은 경우, 다음 턴에 속도에 따라 '오혈읍루 - 종'스킬 사용.
   źródło: BattleKeywords.json :: dataList[id=DragonLance].desc
   EN: Base Stack: 0\nMax Stack: 3\n- All Coins on this unit's leftmost Base Attack Skill on the Dashboard become Unbreakable Coins\n- Turn Start: gain 2 Offense Level Up and 2 Defense Level Down for every Stack\n- Turn Start: at 3+ Stack, gain 1 Tarnished Blood (once per Encounter)\n- Turn End: gain 1 Stack\n※ Cannot raise the effect's Stack by any other means than the ones above\n- Expires upon death or Retreat\n\n- When this unit takes damage that brings their HP down to 0: instead of letting this unit's HP drop below 1, or becoming Staggered or Defeated, use the 'Tears of the Tarnished Blood - The End' Skill at the very end of that turn. Remove the Flower-burying Wedge when the Skill ends.\nWhen this unit takes damage that brings their HP down to 1 at Turn End, use 'Tears of the Tarnished Blood - The End' Skill based on this unit's Speed next turn
   PL: Wartość bazowa: 0\nMaks.: 3\n- Wszystkie monety skrajnie lewej bazowej Umiejętności ataku na panelu stają się Monetami Niezniszczalnymi\n- Na początku tury za każdą wartość: 2 Wzrosty Poziomu Ataku i 2 Spadki Poziomu Obrony\n- Na początku tury, przy wartości 3 lub wyższej, zyskuje 1 Skażonej Krwi (raz na walkę)\n- Na koniec tury wartość rośnie o 1\n※ Efekt rośnie wyłącznie dzięki powyższym regułom\n- Znika po śmierci lub Odwrócie\n\n- Gdy jednostka otrzyma obrażenia redukujące HP do 0: zamiast utraty HP poniżej 1, przełamania lub śmierci, używa na samym końcu tej tury Umiejętności „Łzy Skażonej Krwi - Kres”. Po zakończeniu Umiejętności Klin Pogrzebania Kwiatów znika.\nGdy na koniec tury jednostka otrzyma obrażenia redukujące HP do 1, w następnej turze użyje Umiejętności „Łzy Skażonej Krwi - Kres” według własnej Szybkości

31. [AI · desc] - 거미집 엄지 제자 히스클리프의 스킬, 패시브 효과에 영향을 끼침\n- 턴당 최대 3까지 얻을 수 있음\n- 최댓값 : 5
   źródło: BattleKeywords.json :: dataList[id=DuelEdgeAlly].desc
   EN: - Affects The House of Spiders: The Thumb Apprentice Heathcliff's Skills and Passive effects\n- Can gain up to 3 Stacks per turn\n- Max Stack: 5
   PL: - Wpływa na Umiejętności i efekty pasywów Dom Pająków: Uczeń z Kciuka Heathcliff\n- Można zyskać do 3 wartości na turę\n- Maks.: 5

32. [AI · summary] 거미집 엄지 제자 히스클리프의 스킬, 패시브 효과에 영향을 끼침
   źródło: BattleKeywords.json :: dataList[id=DuelEdgeAlly].summary
   EN: Affects The House of Spiders: The Thumb Apprentice Heathcliff's Skills and Passive effects
   PL: Wpływa na Umiejętności i efekty pasywów Dom Pająków: Uczeń z Kciuka Heathcliff

33. [AI · desc] - 최댓값: 7\n- 특정 스킬 효과에 따라 수치가 변경됨.\n- [로보토미 E.G.O::마탄 오티스 인격 전용 효과]\n· 수치가 증가할수록 스킬 3의 기본 위력, 코인 위력 증가
   źródło: BattleKeywords.json :: dataList[id=FreischutzShotCount].desc
   EN: - Max: 7\n- Value changes depending on certain Skill effects.\n- [Lobotomy E.G.O::Magic Bullet Outis Only]\n· The higher the value, the higher the Base Power and Coin Power of Skill 3
   PL: - Maks.: 7\n- Wartość zmienia się pod wpływem określonych efektów Umiejętności.\n- [Lobotomy E.G.O::Zaczarowana Kula — tylko dla osobowości Outis]\n· Im wyższa wartość, tym wyższe Moc Bazowa i moc monet Umiejętności 3

34. [AI · name] 첫번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_1st].name
   EN: The First Magic Bullet
   PL: Pierwsza Zaczarowana Kula

35. [AI · name] 두번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_2nd].name
   EN: The Second Magic Bullet
   PL: Druga Zaczarowana Kula

36. [AI · name] 세번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_3rd].name
   EN: The Third Magic Bullet
   PL: Trzecia Zaczarowana Kula

37. [AI · name] 네번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_4th].name
   EN: The Fourth Magic Bullet
   PL: Czwarta Zaczarowana Kula

38. [AI · name] 다섯번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_5th].name
   EN: The Fifth Magic Bullet
   PL: Piąta Zaczarowana Kula

39. [AI · name] 여섯번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_6th].name
   EN: The Sixth Magic Bullet
   PL: Szósta Zaczarowana Kula

40. [AI · name] 일곱번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_7th].name
   EN: The Seventh Magic Bullet
   PL: Siódma Zaczarowana Kula

41. [AI · desc] - 전장에 거미집 약지 제자 파우스트가 있으면, 턴 시작 시 보호 2 얻음\n- 턴 종료 시 수치 2 감소
   źródło: BattleKeywords.json :: dataList[id=GoldenOpportunity].desc
   EN: - If The House of Spiders: The Ring Apprentice Faust is on the field, gain 2 Protection at Turn Start\n- Turn End: Lose 2 Stack
   PL: - Jeśli na polu jest Dom Pająków: Uczeń z Serdecznego Palca Faust, na początku tury zyskuje 2 Ochrony\n- Na koniec tury wartość maleje o 2

42. [AI · desc] - 최댓값: 3\n- 자신의 보통(1.0)을 초과하는 물리 내성을 보통(1.0)으로 변경 (흐트러진 경우 제외)\n- 스킬로 받는 피해량 30 + (중지 - 원한 문신 [<s>큰 누님</s>] 수치 x 4)%만큼 감소 (최대 50%, 소수점 버림)\n- 합 승리시 (합 횟수 x 5)만큼 정신력 추가로 오름 (최대 15)\n- 턴 종료시 자신의 스킬 효과로 이번 턴 정신력이 감소했으면, 다음 턴에 기본 스킬로 가하는 피해량 +10% (턴당 1회)\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=MiddleFatherGutsOutis].desc
   EN: - Max Stack: 3\n- Fix any Attack Type Resistances that exceed Normal (1.0) to Normal (unless Staggered)\n- Take -(30 + (The Middle - Vengeance Tattoo [<s>Great Sister</s>] Stack x 4))% damage from Skills (max 50%; rounded down)\n- On Clash Win, heal an additional (Clash count x 5) SP (max 15)\n- Turn End: If this unit lost SP this turn due to its Skill effects, deal +10% damage next turn using Base Skills (once per turn)\n- Turn End: Lose 1 Stack
   PL: - Maks.: 3\n- Przywraca każdą Odporność na Typy Ataku powyżej Normalnej (1.0) do Normalnej (1.0) (poza Stanem Przełamania)\n- Otrzymuje -(30 + (wartość Środkowy - Tatuaż urazy [<s>Wielka Siostra</s>] x 4))% obrażeń od Umiejętności (maks. 50%, zaokrąglona w dół)\n- Przy wygranej Starciu regeneruje dodatkowo (liczba Starć x 5) Poczytalności (maks. 15)\n- Na koniec tury, jeśli w tej turze Poczytalność tej jednostki spadła z powodu jej własnych Umiejętności, zadaje w następnej turze +10% obrażeń bazowymi Umiejętnościami (raz na turę)\n- Na koniec tury maleje o 1

43. [AI · name] 중지 - 원한 문신 [<s>큰 누님</s>]
   źródło: BattleKeywords.json :: dataList[id=ReinforcedTattooSpiderOutis].name
   EN: The Middle - Vengeance Tattoo [<s>Great Sister</s>]
   PL: Środkowy - Tatuaż urazy [<s>Wielka Siostra</s>]

44. [AI · desc] - 거미집 중지 아비 오티스나 거미집 중지 제자 이스마엘이 이 효과를 보유한 대상에게 스킬 적중시 정신력 회복 5 (스킬당 1회, 턴당 2회)\n- 거미집 중지 아비 오티스나 거미집 중지 제자 이스마엘에게 스킬 적중시 대상이 중지 - 원한 1 추가로 얻음 (스킬당 1회, 턴당 2회,각 인격 별로 적용)\n- 턴 종료 시 사라짐
   źródło: BattleKeywords.json :: dataList[id=RetaliationBookSpiderOutis].desc
   EN: - Against units that have this effect, The House of Spiders: The Middle Nursefather Outis and The House of Spiders: The Middle Apprentice Ishmael heal 5 SP On Hit using a Skill (once per Skill, 2 times per turn)\n- On Hit using a Skill against The House of Spiders: The Middle Nursefather Outis, gain 1 additional Stack of The Middle - Grudge (once per Skill, 2 times per turn for each Identity)\n- On Hit using a Skill against The House of Spiders: The Middle Apprentice Ishmael, gain 1 additional Stack of The Middle - Grudge (once per Skill, 2 times per turn for each Identity)\n- Expires at Turn End
   PL: - Gdy Dom Pająków: Piastun ze Środkowego Palca Outis lub Dom Pająków: Uczeń ze Środkowego Palca Ishmael trafi Umiejętnością jednostkę z tym efektem, regeneruje 5 Poczytalności (raz na Umiejętność, 2 razy na turę)\n- Gdy ta jednostka trafi Umiejętnością Dom Pająków: Piastun ze Środkowego Palca Outis, zyskuje ona dodatkowo 1 wartości Środkowy - Uraza (raz na Umiejętność, 2 razy na turę, osobno dla każdej osobowości)\n- Gdy ta jednostka trafi Umiejętnością Dom Pająków: Uczeń ze Środkowego Palca Ishmael, zyskuje ona dodatkowo 1 wartości Środkowy - Uraza (raz na Umiejętność, 2 razy na turę, osobno dla każdej osobowości)\n- Znika na koniec tury

45. [AI · name] 앙갚음 장부 [거미집]
   źródło: BattleKeywords.json :: dataList[id=RetaliationBookSpiderOutis].name
   EN: Book of Vengeance [The House of Spiders]
   PL: Rejestr Odwetu [Dom Pająków]

46. [AI · desc] 자신을 제외한 르루주 소속 아군이 조건 만족 시 다음 효과 발동\n- 해당 캐릭터가 사망한 상태여도 효과 유지\n\n오트쿠튀르::르루주 부티크 이스마엘\n- 해당 캐릭터가 새단장 상태이면, 자신의 최대 체력 10% 증가. 기본 공격 적중 시 자신의 최대 체력의 5%만큼 체력 회복 (소수점 올림, 턴당 5회)\n\n오트쿠튀르::르루주 바느질의 왕 히스클리프\n- '라 드망드(la demande)'스킬 코인 적중 시 맥동 횟수를 1 얻고, 자신의 최대 체력의 5%만큼 회복\n\n오트쿠튀르::르루주 B2F 타래둥지 그레고르\n- 맥동 횟수 최대치 +5\n‘라 보라시테’, ‘라 카스트라시옹’ 스킬 사용 전 맥동 횟수 5 얻음
   źródło: BattleKeywords.json :: dataList[id=RougeFamilySinclair].desc
   EN: When conditions are met by other "Le Rouge" allies, activate corresponding effects for Haute Couture::The Crimson God of Le Rouge Sinclair\n- Effects remain active even if the corresponding ally is defeated\n\nHaute Couture::Boutique du Rouge Ishmael\n- If Ishmael is in "Full Makeover" state, Sinclair's max HP +10%; Sinclair heals 5% max HP On Base Attack Hit (rounded up, 5 times per turn)\n\nHaute Couture::Le Rouge King of Needleworks Heathcliff\n- On Hit using the "La Demande" Skill's Coins, gain +1 Pulsation Count and heal 5% HP\n\nHaute Couture::Le Rouge B2F Skein Nest Gregor\n- Pulsation Count max cap +5\nGain +5 Pulsation Count before using the "La Voracité" and "La Castration" Skills
   PL: Gdy sojusznicy Le Rouge poza tą jednostką spełnią warunki, aktywują następujące efekty\n- Efekty pozostają aktywne nawet, jeśli dany sojusznik polegnie\n\nHaute Couture::Boutique du Rouge Ishmael\n- Jeśli Ishmael jest w stanie Nowych Szat, maks. HP Sinclaira rośnie o 10%. Przy trafieniu bazową Umiejętnością ataku Sinclair regeneruje HP równe 5% swojego maks. HP (zaokrąglona w górę, 5 razy na turę)\n\nHaute Couture::Król Szycia Le Rouge Heathcliff\n- Przy trafieniu monetami Umiejętności „La Demande” zyskuje 1 Licznik Pulsacji i regeneruje 5% HP\n\nHaute Couture::Le Rouge B2F Gniazdo Klębu Gregor\n- Maksimum Liczników Pulsacji +5\nZyskuje 5 Liczników Pulsacji przed użyciem Umiejętności „La Voracité” i „La Castration”

47. [AI · desc] - 최댓값 : 1\n- 거미집의 검 료슈의 기본 공격 스킬로 받는 피해 +5%
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEchoFuture].desc
   EN: - Max Stack: 1\n- Take +5% damage from Blade of the House of Spiders Ryōshū's Base Attack Skills
   PL: - Maks.: 1\n- Otrzymuje +5% obrażeń od bazowych Umiejętności ataku Ostrza Domu Pająków Ryośu

48. [AI · desc] - 최댓값 : 4\n- 사망한 아군 거미집 아비 인격 1명당 수치 1 증가\n- 사망한 아군 거미집 인격에 따라 고유 효과 얻음\n- 수치당 받는 피해 -7.5%
   źródło: BattleKeywords.json :: dataList[id=SojiRyoshuEntangle].desc
   EN: - Max Stack: 4\n- Gain 1 Stack for every defeated The House of Spiders Nursefather Identity\n- Gain a different unique effect based on which of The House of Spiders ally was defeated\n- Take -7.5% damage for every Stack
   PL: - Maks.: 4\n- Zyskuje 1 wartości za każdą pokonaną osobowość sojuszniczego Ojca Domu Pająków\n- Zyskuje unikalny efekt zależnie od tego, która sojusznicza osobowość Domu Pająków poległa\n- Otrzymuje -7,5% obrażeń za każdą wartość

49. [AI · desc] - 거미집 엄지 아비 로쟈에게 기본 스킬로 받는 피해량 +15%
   źródło: BattleKeywords.json :: dataList[id=TeachersPreyRodion].desc
   EN: - Take +15% damage from Base Skills used by The House of Spiders: The Thumb Nursefather Rodion
   PL: - Otrzymuje +15% obrażeń od bazowych Umiejętności Dom Pająków: Piastun z Kciuka Rodion

50. [AI · desc] - 기본 공격 레벨 20 감소\n- 기본 방어 레벨 20 감소\n- 약지 제자가 전투 가능 상태면, 받는 최종 피해량 -70% (소수점 버림, 최솟값 없음)
   źródło: BattleKeywords_Mirror7.json :: dataList[id=ObservationTheRingsHidden].desc
   EN: - Base Offense Level -20\n- Base Defense Level -20\n- Turn Start: Take -70% final damage if The Ring Apprentice has not retreated from this Encounter (rounded down; no min. value)
   PL: - Bazowy Poziom Ataku -20\n- Bazowy Poziom Obrony -20\n- Jeśli Uczeń z Serdecznego Palca może walczyć, otrzymuje -70% obrażeń końcowych (bez części dziesiętnych, bez minimum)

51. [AI · desc] 속도가 1로 고정되며, ‘엄지 아비 - 발렌치나’의 공격 스킬 '처분'의 메인 타겟으로 지정됨
   źródło: BattleKeywords_Mirror7.json :: dataList[id=TeachersPreyMirror].desc
   EN: Fix this unit's Speed to 1; become the main target of the Attack Skill "Disposal" used by "The Thumb Nursefather - Valencina"
   PL: Szybkość zostaje zablokowana na wartości 1; jednostka zostaje głównym celem Umiejętności ataku 'Likwidacja' używanej przez 'Piastuna z Kciuka - Valencinę'

52. [AI · name] 흉탄 쇄도
   źródło: BattleKeywords_Refraction5.json :: dataList[id=MRR520].name
   EN: Fell Bullet Deluge
   PL: Powódź Złowieszczych Kul

53. [AI · desc] - 기본 공격 레벨 20 감소\n- 기본 방어 레벨 20 감소\n- 약지 제자가 전투 가능 상태면, 턴 시작 시 보호 7 얻음
   źródło: BattleKeywords_Refraction6.json :: dataList[id=ObservationTheRingsRail].desc
   EN: - Base Offense Level -20\n- Base Defense Level -20\n- Turn Start: Gain 7 Protection if The Ring Apprentice has not retreated from this Encounter
   PL: - Bazowy Poziom Ataku -20\n- Bazowy Poziom Obrony -20\n- Jeśli Uczeń z Serdecznego Palca może walczyć, na początek tury zyskuje 7 Ochrony

54. [AI · desc] - [4번째 성냥불] 이상 : 환상 해석 5단계\n- [4번째 성냥불] 료슈 : 환상 해석 5단계\n- [4번째 성냥불] 로쟈 : 환상 해석 5단계
   źródło: BattleKeywords_Synergy.json :: dataList[id=SynergyActivationConditions_ForthMatchFlame].desc
   EN: - [4th Match Flame] Yi Sang: Threadspin Tier 5\n- [4th Match Flame] Ryōshū: Threadspin Tier 5\n- [4th Match Flame] Rodion: Threadspin Tier 5
   PL: - [Płomień Czwartej Zapałki] Yi Sang: Interpretacja Anomalii na 5. stopniu\n- [Płomień Czwartej Zapałki] Ryōshū: Interpretacja Anomalii na 5. stopniu\n- [Płomień Czwartej Zapałki] Rodion: Interpretacja Anomalii na 5. stopniu
