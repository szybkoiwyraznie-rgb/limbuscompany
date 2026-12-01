# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `ActionEvents` · elementów: 243

1. [AI · messageDesc] 이스마엘의 정신력 -10, 50%확률로 전투 발생. 승리 시 E.G.O GIFT 획득
   źródło: ActionEvents-a1c5p3.json :: dataList[id=10501].options[#1].messageDesc
   EN: Ishmael loses 10 SP. 50% chance for a Combat Encounter. Gain an E.G.O Gift upon victory
   PL: Poczytalność Ishmael -10. 50% szansy na Spotkanie bojowe. Po zwycięstwie zdobądź E.G.O Gift

2. [AI · messageDesc] 전투 발생. 전투 클리어 시 E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070101].options[#0].messageDesc
   EN: Begin a combat encounter. Win to gain an E.G.O Gift
   PL: Rozpoczyna Spotkanie bojowe. Zwycięstwo daje E.G.O Gift

3. [AI · messageDesc] 오만 판정 진행. 판정 성공 시 E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070101].options[#1].messageDesc
   EN: Run a Pride check. Pass to gain an E.G.O Gift.
   PL: Wykonaj test Pychy. Zaliczenie daje E.G.O Gift.

4. [AI · messageDesc] E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070101].options[#2].messageDesc
   EN: Gain an E.G.O Gift
   PL: Otrzymujesz E.G.O Gift

5. [AI · messageDesc] 일부 수감자 체력 감소. E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070103].options[#0].messageDesc
   EN: Some Sinners lose HP. Gain an E.G.O Gift
   PL: Niektórzy Grzesznicy tracą PŻ. Zdobądź E.G.O Gift

6. [AI · messageDesc] 모든 아군의 체력 감소. E.G.O 기프트 획득.
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10701].options[#0].messageDesc
   EN: All allies lose HP. Gain an E.G.O Gift.
   PL: Wszyscy sojusznicy tracą PŻ. Zdobądź E.G.O Gift.

7. [AI · messageDesc] 모든 캐릭터가 출혈을 얻는 E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10701].options[#1].messageDesc
   EN: All allies gain E.G.O Gifts that gain Bleed
   PL: Wszyscy sojusznicy zdobywają E.G.O Gift dające Krwawienie

8. [AI · messageDesc] 무작위 수감자 1명의 체력 감소. 일정 확률로 E.G.O 기프트 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070201].options[#0].messageDesc ; dataList[id=10702].options[#0].messageDesc
   EN: A random Sinner loses HP. Random chance to gain an E.G.O Gift
   PL: Losowy Grzesznik traci PŻ. Losowa szansa na E.G.O Gift

9. [AI · messageDesc] 주의) 계속 먹을 경우 패널티가 있는 E.G.O GIFT 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070302].options[#0].messageDesc ; dataList[id=1070302].options[#1].messageDesc ; dataList[id=1070302].options[#2].messageDesc
   EN: WARNING) Continuing to eat will result in gaining an E.G.O Gift with a downside
   PL: OSTRZEŻENIE) Dalsze jedzenie skutkuje zdobyciem E.G.O Gift z wadą

10. [AI · messageDesc] 패널티가 있는 E.G.O GIFT 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=1070303].options[#0].messageDesc ; dataList[id=1070303].options[#1].messageDesc ; dataList[id=1070303].options[#2].messageDesc ; dataList[id=1070303].options[#3].messageDesc
   EN: Gain an E.G.O Gift with downsides
   PL: Zdobądź E.G.O Gift z wadami

11. [AI · messageDesc] 분노, 오만 속성 E.G.O 자원 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#0].messageDesc
   EN: Gain Wrath and Pride E.G.O resources
   PL: Zyskaj zasoby E.G.O Gniewu i Pychy

12. [AI · messageDesc] 색욕, 탐식 속성 E.G.O 자원 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#1].messageDesc
   EN: Gain Lust and Gluttony E.G.O resources
   PL: Zyskaj zasoby E.G.O Żądzy i Obżarstwa

13. [AI · messageDesc] 우울, 질투 속성 E.G.O 자원 획득
   źródło: ActionEvents-a1c7p3.json :: dataList[id=10704].options[#2].messageDesc
   EN: Gain Gloom and Envy E.G.O resources
   PL: Zyskaj zasoby E.G.O Przygnębienia i Zazdrości

14. [AI · messageDesc] 색욕, 탐식, 질투 유리 판정 진행. 판정 성공 시 동전 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10806].options[#0].messageDesc
   EN: Run a Lust, Gluttony, and Envy Advantage check. Pass to gain coin(s).
   PL: Test z Przewagą Żądzy, Obżarstwa i Zazdrości. Sukces daje monety.

15. [AI · messageDesc] 탐식, 오만 유리 판정 진행. 판정 성공 시 동전 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10807].options[#0].messageDesc
   EN: Run a Gluttony and Pride Advantage check. Pass to gain coin(s).
   PL: Test z Przewagą Obżarstwa i Pychy. Sukces daje monety.

16. [AI · messageDesc] 우울 유리 판정 진행. 판정 성공 시 기물 획득
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10808].options[#0].messageDesc
   EN: Run a Gloom Advantage check. Pass to gain an Artifact.
   PL: Test z Przewagą Przygnębienia. Sukces daje Artefakt.

17. [AI · messageDesc] 색욕, 탐식 유리 판정 진행. 판정 성공 시 동전 획득. 판정 실패 시 동전 소실
   źródło: ActionEvents-a1c8p2.json :: dataList[id=10813].options[#1].messageDesc
   EN: Run a Lust and Gluttony Advantage check. Pass to gain coin(s), fail to lose coin(s).
   PL: Test z Przewagą Żądzy i Obżarstwa. Sukces daje monety, porażka je zabiera.

18. [AI · messageDesc] 분노 · 탐식 유리 판정 성공 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971068].options[#0].messageDesc
   EN: Wrath & Gluttony Advantage check. Pass to gain a Burn E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Oparzenie)

19. [AI · messageDesc] 오만 · 탐식 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971069].options[#0].messageDesc
   EN: Pride & Gluttony Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Cięcie)

20. [AI · messageDesc] 선택 시, 지(智)와 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#0].messageDesc ; dataList[id=971071].options[#0].messageDesc ; dataList[id=971072].options[#0].messageDesc
   EN: Select to gain a Zhi (智) related E.G.O Gift
   PL: Wybierz, by zdobyć E.G.O Gift związany z Zhi (智)

21. [AI · messageDesc] 선택 시, 용(勇)과 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#1].messageDesc ; dataList[id=971071].options[#1].messageDesc ; dataList[id=971072].options[#1].messageDesc
   EN: Select to gain a Yong (勇) related E.G.O Gift
   PL: Wybierz, by zdobyć E.G.O Gift związany z Yong (勇)

22. [AI · messageDesc] 선택 시, 인(仁)과 관련된 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971070].options[#2].messageDesc ; dataList[id=971071].options[#2].messageDesc ; dataList[id=971072].options[#2].messageDesc
   EN: Select to gain a Ren (仁) related E.G.O Gift
   PL: Wybierz, by zdobyć E.G.O Gift związany z Ren (仁)

23. [AI · messageDesc] 나태 · 탐식 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-cultivation.json :: dataList[id=971073].options[#0].messageDesc
   EN: Sloth & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

24. [AI · messageDesc] 우울 · 질투 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107401].options[#0].messageDesc
   EN: Gloom & Envy Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Zazdrość). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

25. [AI · messageDesc] 선택 시, 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971074].options[#1].messageDesc ; dataList[id=971076].options[#0].messageDesc
   EN: Gain a Keywordless E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (uniwersalny)

26. [AI · messageDesc] 탐식 · 우울 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971075].options[#1].messageDesc
   EN: Gluttony & Gloom Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

27. [AI · messageDesc] 나태 · 우울 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=97107601].options[#1].messageDesc
   EN: Sloth & Gloom Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

28. [AI · messageDesc] 우울 · 오만 유리 판정 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-pilgrimage.json :: dataList[id=971077].options[#1].messageDesc
   EN: Run a Gloom & Pride Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z Przewagą Przygnębienia i Pychy — E.G.O Gift bez atrybutu.

29. [AI · messageDesc] 색욕 · 나태 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-tktRe.json :: dataList[id=10814].options[#0].messageDesc
   EN: Run a Lust & Sloth Advantage check to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo): otrzymujesz E.G.O Gift (Drżenie)

30. [AI · messageDesc] 전투 발생. 승리 시 범용 E.G.O GIFT 획득
   źródło: ActionEvents-tktRe.json :: dataList[id=10815].options[#1].messageDesc ; dataList[id=10815].options[#2].messageDesc
   EN: Begin a combat encounter. Win to gain a Keywordless E.G.O Gift.
   PL: Rozpoczyna się walka. Po zwycięstwie otrzymujesz E.G.O Gift (uniwersalny)

31. [AI · messageDesc] 색욕 · 나태 · 탐식 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-tktRe.json :: dataList[id=10816].options[#0].messageDesc
   EN: Run a Lust, Sloth, and Gluttony Advantage check to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo · Obżarstwo): otrzymujesz E.G.O Gift (Drżenie)

32. [AI · messageDesc] 나태 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971121].options[#0].messageDesc
   EN: Sloth Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

33. [AI · messageDesc] 분노 유리 판정 성공 시, 관통 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971122].options[#1].messageDesc
   EN: Wrath Advantage check. Pass to gain a Pierce E.G.O Gift.
   PL: Test z ułatwieniem (Gniew). Sukces: otrzymujesz E.G.O Gift (Przebicie)

34. [AI · messageDesc] 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=97112302].options[#0].messageDesc ; dataList[id=971123].options[#0].messageDesc
   EN: Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

35. [AI · message] 눈물로 벼려낸 검을 내민다.\n<size=75%><color=#a16a3b>E.G.O 기프트「눈물로 벼려낸 검」보유 시 선택 가능</color></size>
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].options[#2].message
   EN: Offer the Sword Sharpened with Tears.\n<size=75%><color=#a16a3b>Choice unlocked with the E.G.O Gift "Sword Sharpened with Tears"</color></size>
   PL: Ofiarujemy Miecz Hartowany Łzami.\n<size=75%><color=#a16a3b>Wybór odblokowany z E.G.O Gift "Miecz Hartowany Łzami"</color></size>

36. [AI · messageDesc] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971123].options[#2].messageDesc
   EN: Select to gain a Sinking E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Zatonięcie)

37. [AI · messageDesc] 선택 시, 관통 E.G.O GIFT 획득
   źródło: ActionEvents-walpu10.json :: dataList[id=971124].options[#0].messageDesc ; dataList[id=971125].options[#1].messageDesc
   EN: Select to gain a Pierce E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Przebicie)

38. [AI · messageDesc] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].options[#1].messageDesc
   EN: Select to gain a Charge E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Ładunek)

39. [AI · messageDesc] 질투 · 색욕 유리 판정 진행 시, 출혈 E.G.O GIFT · 충전 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971032].options[#2].messageDesc
   EN: Envy & Lust Advantage check. Pass to gain a Bleed & Charge E.G.O Gift.
   PL: Test z Przewagą Zazdrości i Żądzy. Sukces daje E.G.O Gift (Krwawienie) i Charge.

40. [AI · messageDesc] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].options[#0].messageDesc ; dataList[id=971033].options[#1].messageDesc ; dataList[id=971035].options[#1].messageDesc
   EN: Select to gain a Sinking E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Zatonięcie)

41. [AI · messageDesc] 색욕 · 나태 유리 판정 진행 시, 결과에 따라 침잠 E.G.O GIFT 2종 획득 (판정 실패 시, 전투 발생)
   źródło: ActionEvents-walpu4.json :: dataList[id=971033].options[#2].messageDesc
   EN: Lust & Sloth Advantage check. Pass to gain 2 Sinking E.G.O Gifts (failing begins a combat Encounter)
   PL: Test z Przewagą Żądzy i Lenistwa — 2 E.G.O Gift (Zatonięcie) (porażka rozpoczyna Spotkanie bojowe)

42. [AI · name] 단악수선 정신력 회복용 E.G.O 기프트 보급
   źródło: ActionEvents-walpu4.json :: dataList[id=971034].name
   EN: One Sin SP Healing E.G.O Gift Giveaway
   PL: E.G.O Gift od Jeden Grzech i Setki Dobrych Uczynków

43. [AI · messageDesc] 나태 · 우울 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971034].options[#0].messageDesc ; dataList[id=971034].options[#1].messageDesc
   EN: Sloth & Gloom Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Przygnębienie): otrzymujesz E.G.O Gift (uniwersalny)

44. [AI · messageDesc] 나태 · 탐식 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971036].options[#0].messageDesc
   EN: Run a Sloth & Gluttony Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Obżarstwo): otrzymujesz E.G.O Gift (uniwersalny)

45. [AI · messageDesc] 나태 · 탐식 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents-walpu4.json :: dataList[id=971037].options[#0].messageDesc
   EN: Run a Sloth & Gluttony Advantage check to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Obżarstwo): otrzymujesz E.G.O Gift (Drżenie)

46. [AI · messageDesc] 오만 · 질투 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971038].options[#0].messageDesc
   EN: Run a Pride & Envy Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość): otrzymujesz E.G.O Gift (uniwersalny)

47. [AI · messageDesc] 분노 · 오만 유리 판정 진행 시, 관통 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971038].options[#1].messageDesc
   EN: Run a Wrath & Pride Advantage check to gain a Pierce E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Pycha): otrzymujesz E.G.O Gift (Przebicie)

48. [AI · messageDesc] 오만 · 질투 유리 판정 진행 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971039].options[#0].messageDesc
   EN: Run a Pride & Envy Advantage check to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość): otrzymujesz E.G.O Gift (Oddech)

49. [AI · messageDesc] 오만 · 질투 유리 판정 진행 시, 관통 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971040].options[#0].messageDesc
   EN: Run a Pride & Envy Advantage check to gain a Pierce E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość): otrzymujesz E.G.O Gift (Przebicie)

50. [AI · messageDesc] 분노 · 색욕 유리 판정 진행 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971041].options[#0].messageDesc
   EN: Run a Wrath & Lust Advantage check to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza): otrzymujesz E.G.O Gift (Oddech)

51. [AI · messageDesc] 분노 · 질투 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents-walpu5.json :: dataList[id=971041].options[#1].messageDesc
   EN: Run a Wrath & Envy Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Zazdrość): otrzymujesz E.G.O Gift (uniwersalny)

52. [AI · messageDesc] 우울 · 오만 · 질투 유리 판정 진행 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu6.json :: dataList[id=971060].options[#0].messageDesc
   EN: Run a Gloom, Pride, & Envy Advantage check to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha · Zazdrość): otrzymujesz E.G.O Gift (Zatonięcie)

53. [AI · messageDesc] 우울 · 오만 · 질투 유리 판정 진행 시, E.G.O GIFT 획득
   źródło: ActionEvents-walpu6.json :: dataList[id=971060].options[#1].messageDesc
   EN: Run a Gloom, Pride, & Envy Advantage check to gain an E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha · Zazdrość): otrzymujesz E.G.O Gift

54. [AI · messageDesc] 분노 · 오만 · 질투 유리 판정 진행 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents-walpu6.json :: dataList[id=971061].options[#0].messageDesc
   EN: Run a Wrath, Pride, & Envy Advantage check to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Pycha · Zazdrość): otrzymujesz E.G.O Gift (Ładunek)

55. [AI · messageDesc] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents-walpu6.json :: dataList[id=971061].options[#1].messageDesc
   EN: Select to gain a Charge E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Ładunek)

56. [AI · message] 잿빛 별자리의 가호를 가진 수감자에게 통찰 작업을 지시한다.\n<size=75%><color=#a16a3b>E.G.O 기프트「잿빛 별자리의 가호」보유 시 선택 가능</color></size>
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].options[#0].message
   EN: Order the Sinner with Ashen Constellation's Blessing to conduct "Insight Work" on the Abnormality.\n<size=75%><color=#a16a3b>Choice unlocked with the E.G.O Gift "Ashen Constellation's Blessing"</color></size>
   PL: Nakazujemy Grzesznikowi z Ashen Constellation's Blessing przeprowadzenie "Insight Work" nad Anomalią.\n<size=75%><color=#a16a3b>Wybór odblokowany z E.G.O Gift "Ashen Constellation's Blessing"</color></size>

57. [AI · messageDesc] 나태 · 분노 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971090].options[#1].messageDesc
   EN: Sloth & Wrath Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Gniew). Sukces: otrzymujesz E.G.O Gift (Krwawienie)

58. [AI · message] 트라우마 방지장을 가진 수감자에게 억압 작업을 지시한다.\n<size=75%><color=#a16a3b>E.G.O 기프트「트라우마 방지장」보유 시 선택 가능</color></size>
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].options[#0].message
   EN: Order the Sinner with Trauma Shield to conduct "Insight Work" on the Abnormality.\n<size=75%><color=#a16a3b>Choice unlocked with the E.G.O Gift "Trauma Shield"</color></size>
   PL: Nakazujemy Grzesznikowi z Trauma Shield przeprowadzenie "Insight Work" nad Anomalią.\n<size=75%><color=#a16a3b>Wybór odblokowany z E.G.O Gift "Trauma Shield"</color></size>

59. [AI · messageDesc] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].options[#0].messageDesc ; dataList[id=971094].options[#1].messageDesc ; dataList[id=971095].options[#0].messageDesc ; dataList[id=971095].options[#1].messageDesc
   EN: Select to gain a Sinking E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Zatonięcie)

60. [AI · messageDesc] 색욕 · 우울 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971091].options[#1].messageDesc
   EN: Lust & Gloom Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)

61. [AI · message] 상층에서 내려왔다고 말하며, E.G.O 기프트를 보여준다.\n<size=75%><color=#a16a3b>「자색 정오의 시련」,「증오와 절망」\n테마팩 전용 E.G.O 기프트 5종 이상 있을 시 선택 가능</color></size>
   źródło: ActionEvents-walpu8.json :: dataList[id=971092].options[#0].message
   EN: Tell them that we're from the Upper Layer, and present our E.G.O Gifts.\n<size=75%><color=#a16a3b>Choice unlocked by carrying 5+ Theme Pack-exclusive E.G.O Gifts from "The Noon of Violet" and "Hatred and Despair" Packs</color></size>
   PL: Mówimy, że przybyliśmy z Górnej Warstwy, i prezentujemy nasze E.G.O Gift.\n<size=75%><color=#a16a3b>Wybór odblokowany przy posiadaniu 5+ E.G.O Gift wyłącznych dla Theme Pack z pakietów "The Noon of Violet" i "Hatred and Despair"</color></size>

62. [AI · result] 다양한 기프트를 본 직원들은 일제히 안쓰러운 눈빛으로 수감자를 바라보기 시작했다.\n\n"용케도 멀쩡하네."\n"상층은 어때? 거기 작업량이 그렇게 많다면서?"\n\n연신 위로의 말을 건네던 직원 중 한 명이 잠시 자리를 비우더니, 커피가 담긴 머그잔을 내밀었다.\n\n"정신 똑바로 차리고 오늘도 힘내보자."
   źródło: ActionEvents-walpu8.json :: dataList[id=971092].options[#0].result[#0]
   EN: A look of pity passes over their eyes when they lay upon the variety of E.G.O Gifts we're carrying.\n\n"And yet, you're still in one piece."\n"How are things in the Upper Layer? Heard workload's pretty heavy up there."\n\nOne of the employees briefly leaves the circle of condolences before returning with a mug of coffee.\n\n"C'mon, chin up. Let's survive another day, huh?"
   PL: Gdy ich oczy padają na różnorodność E.G.O Gift, które nosimy, przemija spojrzenie pełne litości.\n\n"A jednak wciąż w jednym kawałku."\n"Jak tam w Górnej Warstwie? Podobno obciążenie pracą jest tam dość ciężkie."\n\nJeden z pracowników rzucających słowa otuchy na chwilę znika, po czym wraca, podając kubek z kawą.\n\n"No dawaj, łeb do góry. Przeżyjemy i ten dzień, co?"

63. [AI · messageDesc] 다음 선택지의 선택에 따라 침잠 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971093].options[#0].messageDesc ; dataList[id=971094].options[#0].messageDesc
   EN: Gain a Sinking E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Zatonięcie)

64. [AI · messageDesc] 분노 · 나태 유리 판정 성공 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971096].options[#0].messageDesc
   EN: Wrath & Sloth Advantage check. Pass to gain a Burn E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Oparzenie)

65. [AI · messageDesc] 분노 · 색욕 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents-walpu8.json :: dataList[id=971097].options[#0].messageDesc ; dataList[id=971097].options[#1].messageDesc ; dataList[id=971098].options[#0].messageDesc ; dataList[id=971099].options[#0].messageDesc
   EN: Wrath & Lust Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift (Krwawienie)

66. [AI · messageDesc] 모든 아군 정신력 감소. E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10100101].options[#0].messageDesc ; dataList[id=101001].options[#0].messageDesc
   EN: All allies lose SP. Gain an E.G.O Gift.
   PL: Wszyscy sojusznicy tracą Poczytalność. Zdobądź E.G.O Gift.

67. [AI · messageDesc] 전투 발생. 승리 시 더욱 강한 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10100101].options[#1].messageDesc ; dataList[id=101001].options[#1].messageDesc
   EN: Begin a combat encounter. Win to gain a stronger E.G.O Gift.
   PL: Rozpoczyna Spotkanie bojowe. Zwycięstwo daje mocniejszy E.G.O Gift.

68. [AI · messageDesc] 오만 판정 진행. 판정 진행 후 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=101002].options[#0].messageDesc
   EN: Run a Pride check. Gain an E.G.O Gift.
   PL: Test Pychy. Po nim zdobądź E.G.O Gift.

69. [AI · messageDesc] 그레고르 정신력 크게 감소. 전투 발생. 승리 시 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=101003].options[#1].messageDesc
   EN: Gregor loses a lot of SP. Begin a combat encounter. Win to gain an E.G.O Gift.
   PL: Gregor traci dużą ilość Poczytalności. Rozpoczyna Spotkanie bojowe. Zwycięstwo daje E.G.O Gift.

70. [AI · messageDesc] E.G.O GIFT 3종 획득. 다만...
   źródło: ActionEvents.json :: dataList[id=102001].options[#3].messageDesc
   EN: Gain 3 E.G.O Gifts. But…
   PL: Zdobądź 3 E.G.O Gift. A jednak…

71. [AI · messageDesc] 로쟈의 정신력 회복. 분노, 나태, 우울 판정 진행. 판정 성공 시 모든 아군의 정신력 회복, E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=102002].options[#0].messageDesc
   EN: Rodion gains SP. Run Wrath, Sloth, and Gloom checks. Pass to heal all allies’ SP and gain an E.G.O Gift.
   PL: Rodion odzyskuje Poczytalność. Test z Przewagą Gniewu, Lenistwa i Przygnębienia. Sukces leczy Poczytalność wszystkich i daje E.G.O Gift.

72. [AI · messageDesc] 로쟈의 정신력 감소. 전투 발생. 승리 시 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=102002].options[#1].messageDesc
   EN: Rodion loses SP. Begin a combat encounter. Win to gain an E.G.O Gift.
   PL: Rodion traci Poczytalność. Rozpoczyna Spotkanie bojowe. Zwycięstwo daje E.G.O Gift.

73. [AI · messageDesc] 50% 확률로 E.G.O GIFT 획득. 판정 실패 시 체력, 정신력 피해를 받음
   źródło: ActionEvents.json :: dataList[id=1030101].options[#0].messageDesc
   EN: 50% chance to gain an E.G.O Gift. Failure results in HP and SP damage.
   PL: 50% szans na E.G.O Gift. Porażka oznacza obrażenia PŻ i Poczytalności.

74. [AI · messageDesc] 오만 판정 진행 후 전투 발생. 판정 성공 시 모든 아군이 강화를 얻고, 적의 웨이브가 1 감소.
   źródło: ActionEvents.json :: dataList[id=10303].options[#0].messageDesc
   EN: Run a Pride check, then begin a combat encounter. Pass to buff all allies and reduce the number of waves by 1.
   PL: Test Pychy, po nim Spotkanie bojowe. Sukces wzmacnia wszystkich sojuszników i zmniejsza liczbę fal o 1.

75. [AI · messageDesc] 수비를 강화하는 E.G.O GIFT 획득.
   źródło: ActionEvents.json :: dataList[id=10304].options[#0].messageDesc
   EN: Gain an E.G.O Gift that boosts defense.
   PL: Zdobądź E.G.O Gift wzmacniający obronę.

76. [AI · messageDesc] 50% 확률로 진동을 강화하는 E.G.O GIFT 획득.
   źródło: ActionEvents.json :: dataList[id=10304].options[#1].messageDesc
   EN: 50% chance to gain an E.G.O Gift that boosts Tremor attacks.
   PL: 50% szans na E.G.O Gift wzmacniający ataki Drgania.

77. [AI · messageDesc] 50% 확률로 출혈을 강화하는 E.G.O GIFT 획득.
   źródło: ActionEvents.json :: dataList[id=10304].options[#2].messageDesc
   EN: 50% chance to gain an E.G.O Gift that boosts Bleed attacks.
   PL: 50% szans na E.G.O Gift wzmacniający ataki Krwawienie.

78. [AI · messageDesc] 탐식 판정 진행. 판정 성공 시 에고 기프트 획득. 판정 실패 시 체력, 정신력 감소.
   źródło: ActionEvents.json :: dataList[id=10306].options[#0].messageDesc
   EN: Run a Gluttony check. Pass to gain an E.G.O Gift. Fail to lose HP and SP.
   PL: Test Obżarstwa. Sukces daje E.G.O Gift. Porażka odbiera PŻ i Poczytalność.

79. [AI · messageDesc] 싱클레어의 정신력 회복. 전투 발생. 승리 시 E.G.O GIFT 획득.
   źródło: ActionEvents.json :: dataList[id=10307].options[#0].messageDesc
   EN: Sinclair heals SP. Begin a combat encounter. Win to gain an E.G.O Gift.
   PL: Sinclair odzyskuje Poczytalność. Rozpoczyna Spotkanie bojowe. Zwycięstwo daje E.G.O Gift.

80. [AI · messageDesc] E.G.O GIFT N사의 인장이 있는 경우에만 선택 가능.
   źródło: ActionEvents.json :: dataList[id=10308].options[#0].messageDesc
   EN: Only available if the E.G.O Gift [N Corp. Seal] is in possession.
   PL: Wybór dostępny tylko przy posiadaniu E.G.O Gift [Pieczęć N Corp.]

81. [AI · messageDesc] 분노 판정 진행. 판정 성공 시 E.G.O GIFT 획득. 판정 실패 시 3웨이브 전투 발생.
   źródło: ActionEvents.json :: dataList[id=10308].options[#1].messageDesc
   EN: Run a Wrath check. Pass to gain an E.G.O Gift. Failing begins a 3-wave combat encounter.
   PL: Test Gniewu. Sukces daje E.G.O Gift. Porażka rozpoczyna Spotkanie bojowe z 3 falami.

82. [AI · messageDesc] 우울 판정 진행. 선택한 인격 정신력 감소. 판정 성공 시 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10310].options[#0].messageDesc
   EN: Run a Gloom check. Selected Identity loses SP. Pass to gain an E.G.O Gift.
   PL: Test Przygnębienia. Wybrana Persona traci Poczytalność. Sukces daje E.G.O Gift

83. [AI · messageDesc] 체력이 낮을 때 회복 효과를 주는 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10311].options[#0].messageDesc
   EN: Gain an E.G.O Gift that provides healing at low health.
   PL: Zdobądź E.G.O Gift dający odzysk przy niskim zdrowiu.

84. [AI · messageDesc] 체력이 낮을 때 강화 효과를 주는 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10311].options[#1].messageDesc
   EN: Gain an E.G.O Gift that provides power-ups at low health.
   PL: Zdobądź E.G.O Gift dający wzmocnienia przy niskim zdrowiu.

85. [AI · messageDesc] 합 승리 시 효과를 주는 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10311].options[#2].messageDesc
   EN: Gain an E.G.O Gift that provides benefits after winning a Clash.
   PL: Zdobądź E.G.O Gift dający korzyści po wygraniu Pojedynku.

86. [AI · messageDesc] 분노 판정 진행. 선택한 인격 체력 감소. 판정 성공 시 E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=10312].options[#0].messageDesc
   EN: Run a Wrath check. Selected Identity loses HP. Pass to gain an E.G.O Gift.
   PL: Test Gniewu. Wybrana Persona traci PŻ. Sukces daje E.G.O Gift

87. [AI · messageDesc] E.G.O GIFT 순수함의 증표, 눈물의 증표, 속죄의 증표가 전부 있는 경우에만 선택 가능.
   źródło: ActionEvents.json :: dataList[id=10314].options[#0].messageDesc
   EN: Only available if the E.G.O Gift [N Corp. Seal] or all three Tokens of Innocence, Tears, and Atonement are in possession.
   PL: Wybór dostępny tylko przy posiadaniu E.G.O Gift [Pieczęć N Corp.] albo wszystkich trzech Znaków Innocence, Tears i Atonement.

88. [AI · messageDesc] 색욕 판정 성공 시, E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=910302].options[#0].messageDesc
   EN: Run a Lust check. Pass to gain an E.G.O Gift.
   PL: Test Żądzy. Sukces daje E.G.O Gift

89. [AI · messageDesc] 선택 시, E.G.O GIFT 획득
   źródło: ActionEvents.json :: dataList[id=910302].options[#1].messageDesc
   EN: Select to gain an E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift

90. [AI · messageDesc] 50% 확률로 E.G.O GIFT 획득.
   źródło: ActionEvents.json :: dataList[id=910302].options[#2].messageDesc
   EN: 50% chance to gain an E.G.O Gift.
   PL: 50% szans na E.G.O Gift

91. [AI · messageDesc] 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901039].options[#0].messageDesc
   EN: Gain a Keywordless E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (uniwersalny)

92. [AI · messageDesc] 분노 · 탐식 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901041].options[#1].messageDesc
   EN: Run a Wrath & Gluttony Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)

93. [AI · messageDesc] 분노 · 오만 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901042].options[#0].messageDesc
   EN: Wrath & Pride Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Pycha). Sukces: otrzymujesz E.G.O Gift (Krwawienie)

94. [AI · messageDesc] 우울 · 질투 유리 판정 진행 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901043].options[#0].messageDesc
   EN: Run a Gloom & Envy Advantage check to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Zazdrość): otrzymujesz E.G.O Gift (Ładunek)

95. [AI · messageDesc] 전투 승리 시, 파열 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901047].options[#1].messageDesc
   EN: Win the battle to earn 2 Rupture E.G.O Gifts
   PL: Po wygranej walce otrzymujesz 2 różne E.G.O Gift (Rozerwanie)

96. [AI · messageDesc] 오만 · 질투 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901047].options[#2].messageDesc
   EN: Pride & Envy Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)

97. [AI · messageDesc] 우울 · 오만 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901049].options[#2].messageDesc ; dataList[id=901062].options[#2].messageDesc
   EN: Gloom & Pride Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)

98. [AI · messageDesc] 나태 · 우울 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901051].options[#0].messageDesc
   EN: Sloth & Gloom Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Oddech)

99. [AI · messageDesc] 전투 승리 시, 호흡 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901056].options[#0].messageDesc
   EN: Win the battle to earn 2 Poise E.G.O Gifts
   PL: Po wygranej walce otrzymujesz 2 różne E.G.O Gift (Oddech)

100. [AI · messageDesc] 탐식 · 우울 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901056].options[#1].messageDesc
   EN: Gluttony & Gloom Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Oddech)

101. [AI · messageDesc] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=90105701].options[#1].messageDesc ; dataList[id=901062].options[#0].messageDesc ; dataList[id=901102].options[#0].messageDesc
   EN: Select to gain a Charge E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Ładunek)

102. [AI · messageDesc] 다음 선택지의 선택에 따라 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901057].options[#0].messageDesc
   EN: Gain a Charge E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Ładunek)

103. [AI · messageDesc] 전투 승리 시, 침잠 E.G.O GIFT 2종 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=90105901].options[#0].messageDesc
   EN: Win the battle to earn 2 Sinking E.G.O Gifts
   PL: Po wygranej walce otrzymujesz 2 różne E.G.O Gift (Zatonięcie)

104. [AI · messageDesc] 다음 선택지의 선택에 따라 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].options[#0].messageDesc
   EN: Gain a Sinking E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Zatonięcie)

105. [AI · messageDesc] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901059].options[#1].messageDesc ; dataList[id=901059].options[#2].messageDesc
   EN: Select to gain a Sinking E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Zatonięcie)

106. [AI · messageDesc] 우울 · 오만 유리 판정 성공 시, 관통 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901063].options[#1].messageDesc
   EN: Gloom & Pride Advantage check. Pass to gain a Pierce E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha). Sukces: otrzymujesz E.G.O Gift (Przebicie)

107. [AI · messageDesc] 전투 승리 시, 호흡 E.G.O GIFT · 관통 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901063].options[#2].messageDesc
   EN: Win the battle to earn a Poise E.G.O Gift and a Pierce E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Oddech) i E.G.O Gift (Przebicie)

108. [AI · messageDesc] 분노 · 색욕 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901076].options[#0].messageDesc
   EN: Wrath & Lust Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

109. [AI · messageDesc] 나태 · 우울 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901077].options[#0].messageDesc
   EN: Run a Sloth & Gloom Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Przygnębienie): otrzymujesz E.G.O Gift (uniwersalny)

110. [AI · messageDesc] 색욕 · 우울 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901078].options[#0].messageDesc
   EN: Run a Lust & Gloom Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Przygnębienie): otrzymujesz E.G.O Gift (uniwersalny)

111. [AI · messageDesc] 탐식 · 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901079].options[#1].messageDesc
   EN: Gluttony & Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

112. [AI · messageDesc] 분노 · 색욕 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901100].options[#0].messageDesc
   EN: Wrath & Lust Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)

113. [AI · messageDesc] 오만 · 질투 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901101].options[#0].messageDesc
   EN: Pride & Envy Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Ładunek)

114. [AI · messageDesc] 전투 승리 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901101].options[#1].messageDesc
   EN: Win the battle to earn a Charge E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Ładunek)

115. [AI · messageDesc] 전투 승리 시, 충전 E.G.O GIFT · 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901102].options[#2].messageDesc
   EN: Win the battle to earn a Charge E.G.O Gift and a Tremor E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Ładunek) i E.G.O Gift (Drżenie)

116. [AI · messageDesc] 분노 · 색욕 유리 판정 진행 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901103].options[#1].messageDesc
   EN: Run a Wrath & Lust Advantage check to gain a Burn E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza): otrzymujesz E.G.O Gift (Oparzenie)

117. [AI · messageDesc] 전투 승리 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=901104].options[#1].messageDesc
   EN: Win the battle to earn a Bleed E.G.O Gift
   PL: Po wygranej walce otrzymujesz E.G.O Gift (Krwawienie)

118. [AI · messageDesc] 분노 · 색욕 유리 판정 성공 시, E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=902003].options[#0].messageDesc
   EN: Run a Wrath & Lust Advantage check. Pass to gain an E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza). Sukces: otrzymujesz E.G.O Gift

119. [AI · messageDesc] 분노 · 탐식 유리 판정 성공 시, E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=902005].options[#0].messageDesc
   EN: Run a Wrath & Gluttony Advantage check. Pass to gain an E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Obżarstwo). Sukces: otrzymujesz E.G.O Gift

120. [AI · messageDesc] 색욕 · 나태 유리 판정 성공 시, E.G.O GIFT 획득
   źródło: ActionEvents_Mirror.json :: dataList[id=902006].options[#1].messageDesc
   EN: Run a Lust & Sloth Advantage check. Pass to gain an E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo). Sukces: otrzymujesz E.G.O Gift

121. [AI · messageDesc] 나태 · 질투 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901054].options[#1].messageDesc
   EN: Sloth & Envy Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)

122. [AI · messageDesc] 탐식 · 분노 유리 판정 성공 시, 편성 인격 레벨 증가
   źródło: ActionEvents_Mirror3.json :: dataList[id=901058].options[#0].messageDesc
   EN: Gluttony & Wrath Advantage check. Pass to level up currently deployed Identities
   PL: Test z Przewagą Obżarstwa i Gniewu. Sukces podnosi poziomy Tożsamości na Przydziale

123. [AI · messageDesc] 탐식 · 질투 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901058].options[#1].messageDesc
   EN: Gluttony & Envy Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Zazdrość). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

124. [AI · messageDesc] 우울 · 탐식 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901061].options[#0].messageDesc
   EN: Gloom & Gluttony Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)

125. [AI · messageDesc] 오만 · 우울 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901066].options[#0].messageDesc
   EN: Pride & Gloom Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Oddech)

126. [AI · messageDesc] 오만 · 분노 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901068].options[#0].messageDesc
   EN: Pride & Wrath Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Gniew). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

127. [AI · messageDesc] 오만 · 질투 유리 판정 성공 시, 편성 인격 레벨 증가
   źródło: ActionEvents_Mirror3.json :: dataList[id=901068].options[#1].messageDesc
   EN: Pride & Envy Advantage check. Pass to level up currently deployed Identities.
   PL: Test z Przewagą Pychy i Zazdrości. Sukces podnosi poziomy Tożsamości na Przydziale.

128. [AI · messageDesc] 오만 · 질투 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901069].options[#1].messageDesc
   EN: Pride & Envy Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Ładunek)

129. [AI · messageDesc] 나태 · 우울 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901073].options[#0].messageDesc
   EN: Sloth & Gloom Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)

130. [AI · messageDesc] 나태 · 질투 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901073].options[#1].messageDesc
   EN: Sloth & Envy Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Oddech)

131. [AI · messageDesc] 질투 · 오만 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901074].options[#0].messageDesc
   EN: Envy & Pride Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Pycha). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)

132. [AI · messageDesc] 우울 · 나태 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901074].options[#2].messageDesc
   EN: Gloom & Sloth Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Oddech)

133. [AI · messageDesc] 탐식 · 색욕 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901084].options[#0].messageDesc
   EN: Gluttony & Lust Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Żądza). Sukces: otrzymujesz E.G.O Gift (Cięcie)

134. [AI · messageDesc] 탐식 · 분노 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901084].options[#1].messageDesc
   EN: Gluttony & Wrath Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Gniew). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

135. [AI · messageDesc] 우울 · 색욕 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901085].options[#0].messageDesc
   EN: Gloom & Lust Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Żądza). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

136. [AI · messageDesc] 우울 · 나태 유리 판정 성공 시, 타격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901085].options[#1].messageDesc
   EN: Gloom & Sloth Advantage check. Pass to gain a Blunt E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Uderzenie)

137. [AI · messageDesc] 질투 · 탐식 유리 판정 성공 시, 편성 인격 레벨 증가
   źródło: ActionEvents_Mirror3.json :: dataList[id=901091].options[#0].messageDesc
   EN: Envy & Gluttony Advantage check. Pass to level up currently deployed Identities.
   PL: Test z Przewagą Zazdrości i Obżarstwa. Sukces podnosi poziomy Tożsamości na Przydziale.

138. [AI · messageDesc] 질투 · 나태 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901091].options[#1].messageDesc
   EN: Envy & Sloth Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

139. [AI · messageDesc] 선택 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109506].options[#0].messageDesc
   EN: Select to gain a Sinking E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Zatonięcie)

140. [AI · messageDesc] 다음 선택지의 선택에 따라 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901095].options[#1].messageDesc
   EN: Gain a Sinking E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Zatonięcie)

141. [AI · messageDesc] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=90109904].options[#0].messageDesc
   EN: Select to gain a Charge E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Ładunek)

142. [AI · messageDesc] 다음 선택지의 선택에 따라 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror3.json :: dataList[id=901099].options[#1].messageDesc
   EN: Gain a Charge E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Ładunek)

143. [AI · messageDesc] 선택 시, 화상 E.G.O GIFT · 파열 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971001].options[#0].messageDesc
   EN: Select to gain a Burn E.G.O Gift and a Rupture E.G.O Gift
   PL: Wybierz, by zdobyć E.G.O Gift (Oparzenie) i E.G.O Gift (Rozerwanie)

144. [AI · messageDesc] 선택 시, 다음 선택지의 선택에 따라 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].options[#0].messageDesc
   EN: Gain a Bleed E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Krwawienie)

145. [AI · messageDesc] 선택 시, 50% 확률로 범용 E.G.O GIFT 획득.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971003].options[#2].messageDesc
   EN: Select for a 50% chance to gain a Keywordless E.G.O Gift.
   PL: Wybierz, by mieć 50% szansy na E.G.O Gift bez atrybutu.

146. [AI · messageDesc] 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=97101202].options[#1].messageDesc
   EN: Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

147. [AI · messageDesc] 선택 시, 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971012].options[#0].messageDesc
   EN: Gain a Keywordless E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (uniwersalny)

148. [AI · messageDesc] 색욕 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971013].options[#0].messageDesc
   EN: Lust & Pride Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha). Sukces: otrzymujesz E.G.O Gift (Cięcie)

149. [AI · message] 그렇지 않다. 참격도, 관통도, 타격도 모두 쓰임새가 있다.
   źródło: ActionEvents_Mirror4.json :: dataList[id=971013].options[#1].message
   EN: Not true. Slash, Pierce, and Blunt all have their uses.
   PL: Nieprawda. Cięcie, Przebicie i Uderzenie — każde ma swoje zastosowanie.

150. [AI · messageDesc] 오만 · 분노 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971014].options[#1].messageDesc
   EN: Pride & Wrath Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Gniew). Sukces: otrzymujesz E.G.O Gift (Oddech)

151. [AI · messageDesc] 우울 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971016].options[#0].messageDesc ; dataList[id=971017].options[#1].messageDesc
   EN: Gloom & Pride Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha). Sukces: otrzymujesz E.G.O Gift (Cięcie)

152. [AI · messageDesc] 색욕 · 오만 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971017].options[#0].messageDesc
   EN: Lust & Pride Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha). Sukces: otrzymujesz E.G.O Gift (Oddech)

153. [AI · messageDesc] 탐식 · 오만 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971021].options[#0].messageDesc
   EN: Gluttony & Pride Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (Drżenie)

154. [AI · messageDesc] 우울 · 나태 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971021].options[#1].messageDesc
   EN: Gloom & Sloth Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

155. [AI · messageDesc] 오만 · 탐식 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971023].options[#0].messageDesc
   EN: Pride & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

156. [AI · messageDesc] 나태 · 색욕 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971023].options[#1].messageDesc
   EN: Sloth & Lust Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Żądza). Sukces: otrzymujesz E.G.O Gift (Drżenie)

157. [AI · messageDesc] 분노 · 질투 · 탐식 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971024].options[#0].messageDesc
   EN: Wrath & Envy & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Zazdrość · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

158. [AI · messageDesc] 나태 · 탐식 · 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror4.json :: dataList[id=971025].options[#0].messageDesc
   EN: Sloth & Gluttony & Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

159. [AI · messageDesc] 색욕 · 나태 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971056].options[#0].messageDesc
   EN: Lust & Sloth Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Krwawienie)

160. [AI · messageDesc] 오만 · 질투 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971058].options[#0].messageDesc
   EN: Run a Pride & Envy Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Oddech)

161. [AI · messageDesc] 색욕 · 질투 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971059].options[#0].messageDesc
   EN: Lust & Envy Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Krwawienie)

162. [AI · messageDesc] 색욕 · 나태 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971064].options[#0].messageDesc
   EN: Run a Lust & Sloth Advantage check to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo): otrzymujesz E.G.O Gift (Drżenie)

163. [AI · messageDesc] 전투 발생. 승리 시 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971065].options[#1].messageDesc ; dataList[id=971065].options[#2].messageDesc
   EN: Begin a combat encounter. Win to gain a Keywordless E.G.O Gift.
   PL: Rozpoczyna się walka. Po zwycięstwie otrzymujesz E.G.O Gift (uniwersalny)

164. [AI · messageDesc] 색욕 · 나태 · 탐식 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror6.json :: dataList[id=971066].options[#0].messageDesc
   EN: Run a Lust, Sloth, and Gluttony Advantage check to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Lenistwo · Obżarstwo): otrzymujesz E.G.O Gift (Drżenie)

165. [AI · messageDesc] 선택 시, 저주 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=971085].options[#0].messageDesc ; dataList[id=971086].options[#0].messageDesc ; dataList[id=971087].options[#0].messageDesc
   EN: Select to gain a Cursed E.G.O Gift
   PL: Wybierz, by zdobyć E.G.O Gift Przeklęte

166. [AI · messageDesc] 선택 시, E.G.O GIFT 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=97108801].options[#2].messageDesc
   EN: Select to gain an E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift

167. [AI · messageDesc] 선택 시, 참격 E.G.O 기프트 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=971111].options[#0].messageDesc
   EN: Select to gain a Slash E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Cięcie)

168. [AI · messageDesc] 나태 · 오만 유리 판정 진행 시, 선택한 인격 체력 회복
   źródło: ActionEvents_Mirror7.json :: dataList[id=971111].options[#1].messageDesc
   EN: Run a Sloth & Pride Advantage check to heal the selected Identity.
   PL: Test z Przewagą Lenistwa i Pychy — uzdrawia wybraną Tożsamość.

169. [AI · messageDesc] 색욕 · 오만 유리 판정 진행 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=97111201].options[#1].messageDesc
   EN: Run a Lust & Pride Advantage check to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha): otrzymujesz E.G.O Gift (Cięcie)

170. [AI · messageDesc] 선택 시, 다음 선택지의 선택에 따라 참격 E.G.O 기프트 획득
   źródło: ActionEvents_Mirror7.json :: dataList[id=971112].options[#1].messageDesc
   EN: Gain a Slash E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Cięcie)

171. [AI · messageDesc] 색욕 · 탐식 유리 판정 진행 시, 범용 E.G.O GIFT 획득 (판정 실패 시, 전투 발생)
   źródło: ActionEvents_Mirror8.json :: dataList[id=971115].options[#0].messageDesc
   EN: Lust & Gluttony Advantage check. Pass to gain a Keywordless E.G.O Gift (failing begins a combat Encounter)
   PL: Test z Przewagą Żądzy i Obżarstwa. Sukces daje E.G.O Gift bez atrybutu (porażka rozpoczyna Spotkanie bojowe)

172. [AI · messageDesc] 색욕 · 탐식 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror8.json :: dataList[id=971116].options[#0].messageDesc
   EN: Lust & Gluttony Advantage check. Pass to gain a Keywordless E.G.O Gift
   PL: Test z ułatwieniem (Żądza · Obżarstwo): otrzymujesz E.G.O Gift (uniwersalny)

173. [AI · messageDesc] 나태 · 질투 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror8.json :: dataList[id=971117].options[#0].messageDesc
   EN: Sloth & Envy Advantage check. Pass to gain a Tremor E.G.O Gift
   PL: Test z ułatwieniem (Lenistwo · Zazdrość): otrzymujesz E.G.O Gift (Drżenie)

174. [AI · messageDesc] 색욕 · 탐식 유리 판정 진행 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror8.json :: dataList[id=971117].options[#2].messageDesc
   EN: Lust & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift
   PL: Test z ułatwieniem (Żądza · Obżarstwo): otrzymujesz E.G.O Gift (Drżenie)

175. [AI · messageDesc] 나태 · 질투 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror8.json :: dataList[id=971118].options[#0].messageDesc
   EN: Sloth & Envy Advantage check. Pass to gain a Keywordless E.G.O Gift
   PL: Test z ułatwieniem (Lenistwo · Zazdrość): otrzymujesz E.G.O Gift (uniwersalny)

176. [AI · messageDesc] 질투 유리 판정 진행 시, 충전 E.G.O GIFT 획득 (판정 실패 시, 전투 발생)
   źródło: ActionEvents_Mirror8.json :: dataList[id=971119].options[#0].messageDesc
   EN: Envy Advantage check. Pass to gain a Charge E.G.O Gift (failing begins a combat Encounter)
   PL: Test z Przewagą Zazdrości. Sukces daje E.G.O Gift (Ładunek) (porażka rozpoczyna Spotkanie bojowe)

177. [AI · messageDesc] 질투 유리 판정 진행 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_Mirror8.json :: dataList[id=971120].options[#0].messageDesc
   EN: Envy Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość): otrzymujesz E.G.O Gift (Ładunek)

178. [AI · messageDesc] 제5구간 나생접::나비의 ‘과거’ 패시브 중 첫 번째 효과\n‘나생접을 공격할 때마다 수감자의 화상 위력과 횟수 증가’ 효과 무력화
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].options[#0].messageDesc
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the first effect of the "Past" Passive:\n"When hit by a Sinner, Butterfly of Entangled Lives inflicts Burn and Burn Count on the said Sinner"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Motyl w Sekcji 5 wyłączony zostaje pierwszy efekt Pasywu „Przeszłość”:\n„Gdy Motyl Splątanych Żywotów zostaje trafiony przez Grzesznika, nakłada na niego Oparzenie i Licznik Oparzenia”

179. [AI · messageDesc] 제5구간 나생접::나비의 ‘과거’ 패시브 중 세 번째 효과\n‘화상이 일정 수치 이상인 수감자에게 체력 회복량 감소, 분노 취약 부여’ 효과 무력화
   źródło: ActionEvents_Refraction6.json :: dataList[id=956401].options[#2].messageDesc
   EN: In the Encounter against Butterfly of Entangled Lives::Imago in Section 5, disable the third effect of the "Past" Passive:\n"Butterfly of Entangled Lives inflicts HP Healing Down and Wrath Fragility on Sinners who have enough Burn"
   PL: W Spotkaniu z Motylem Splątanych Żywotów::Motyl w Sekcji 5 wyłączony zostaje trzeci efekt Pasywu „Przeszłość”:\n„Motyl Splątanych Żywotów nakłada Spadek Wydajności Leczenia PŻ i Kruchość Gniewu na Grzeszników z dostatecznym Oparzeniem”

180. [AI · messageDesc] 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=1050602].options[#1].messageDesc
   EN: Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

181. [AI · messageDesc] 선택 시, 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10506].options[#0].messageDesc
   EN: Gain a Keywordless E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (uniwersalny)

182. [AI · messageDesc] 색욕 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10507].options[#0].messageDesc ; dataList[id=911502].options[#1].messageDesc ; dataList[id=971049].options[#1].messageDesc
   EN: Lust & Pride Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha). Sukces: otrzymujesz E.G.O Gift (Cięcie)

183. [AI · message] 그렇지 않다. 참격도, 관통도, 타격도 모두 쓰임새가 있다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=10507].options[#1].message
   EN: Not true. Slash, Pierce, and Blunt all have their uses.
   PL: Nieprawda. Cięcie, Przebicie i Uderzenie — każde ma swoje zastosowanie.

184. [AI · messageDesc] 오만 · 분노 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10508].options[#1].messageDesc
   EN: Pride & Wrath Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Gniew). Sukces: otrzymujesz E.G.O Gift (Oddech)

185. [AI · messageDesc] 우울 · 오만 유리 판정 성공 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10509].options[#0].messageDesc ; dataList[id=10510].options[#1].messageDesc
   EN: Gloom & Pride Advantage check. Pass to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha). Sukces: otrzymujesz E.G.O Gift (Cięcie)

186. [AI · messageDesc] 색욕 · 오만 유리 판정 성공 시, 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=10510].options[#0].messageDesc
   EN: Lust & Pride Advantage check. Pass to gain a Poise E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha). Sukces: otrzymujesz E.G.O Gift (Oddech)

187. [AI · messageDesc] 호흡 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#0].messageDesc
   EN: Gain a Poise E.G.O Gift
   PL: Otrzymujesz E.G.O Gift (Oddech)

188. [AI · result] 덜컹 소리와 함께 자판기에서 나온 E.G.O 기프트를 집어들었다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#0].result[#0] ; dataList[id=910701].options[#1].result[#0] ; dataList[id=910701].options[#2].result[#0]
   EN: We pick up the E.G.O Gift that dropped from the vending machine with a clunk.
   PL: Podnosimy E.G.O Gift, który z głuchym stuknięciem wypadł z automatu.

189. [AI · messageDesc] 참격 E.G.O GIFT 획득
   źródło: ActionEvents_Ycgd.json :: dataList[id=910701].options[#1].messageDesc
   EN: Gain a Slash E.G.O Gift
   PL: Otrzymujesz E.G.O Gift (Cięcie)

190. [AI · result] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_Ycgd.json :: dataList[id=910702].options[#0].result[#0] ; dataList[id=910702].options[#1].result[#0] ; dataList[id=911501].options[#0].result[#0] ; dataList[id=911501].options[#1].result[#0] ; dataList[id=911501].options[#2].result[#0] ; dataList[id=911501].options[#3].result[#0]
   EN: After a drawn-out rattling, an E.G.O Gift drops from the device.
   PL: Po długiej serii chrzęstów, po chwili z urządzenia wypada E.G.O Gift.

191. [AI · messageDesc] 선택 시, 참격 E.G.O 기프트 획득
   źródło: ActionEvents_exme.json :: dataList[id=10903].options[#0].messageDesc
   EN: Select to gain a Slash E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Cięcie)

192. [AI · messageDesc] 나태 · 오만 유리 판정 진행 시, 선택한 인격 체력 회복
   źródło: ActionEvents_exme.json :: dataList[id=10903].options[#1].messageDesc
   EN: Run a Sloth & Pride Advantage check to heal the selected Identity.
   PL: Test z Przewagą Lenistwa i Pychy — uzdrawia wybraną Tożsamość.

193. [AI · messageDesc] 색욕 · 오만 유리 판정 진행 시, 참격 E.G.O GIFT 획득
   źródło: ActionEvents_exme.json :: dataList[id=1090401].options[#1].messageDesc
   EN: Run a Lust & Pride Advantage check to gain a Slash E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Pycha): otrzymujesz E.G.O Gift (Cięcie)

194. [AI · messageDesc] 선택 시, 다음 선택지의 선택에 따라 참격 E.G.O 기프트 획득
   źródło: ActionEvents_exme.json :: dataList[id=10904].options[#1].messageDesc
   EN: Gain a Slash E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (Cięcie)

195. [AI · messageDesc] 오만 · 질투 유리 판정 진행 시, 모든 인격 체력과 정신력 회복
   źródło: ActionEvents_exme.json :: dataList[id=10905].options[#1].messageDesc
   EN: Run a Pride & Envy Advantage check to heal HP and SP for all Identities.
   PL: Test z Przewagą Pychy i Zazdrości — uzdrawia PŻ i Poczytalność wszystkich Tożsamości.

196. [AI · messageDesc] 분노 · 오만 유리 판정 진행 시, 모든 인격 체력 회복
   źródło: ActionEvents_exme.json :: dataList[id=10906].options[#0].messageDesc
   EN: Run a Wrath & Pride Advantage check to heal HP for all Identities.
   PL: Test z Przewagą Gniewu i Pychy — uzdrawia PŻ wszystkich Tożsamości.

197. [AI · messageDesc] 분노 유리 판정 성공 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10711].options[#0].messageDesc ; dataList[id=971100].options[#0].messageDesc
   EN: Wrath Advantage check. Pass to gain a Burn E.G.O Gift.
   PL: Test z ułatwieniem (Gniew). Sukces: otrzymujesz E.G.O Gift (Oparzenie)

198. [AI · messageDesc] 탐식 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10712].options[#0].messageDesc ; dataList[id=971101].options[#0].messageDesc
   EN: Gluttony Advantage check. Pass to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)

199. [AI · desc] 격리실의 유리창 너머로 충격지네가 보인다.\n"아, 마침 충격지네의 제압 직전 불사 현상에 대한 실험이 진행중입니다."\n\n"저희 연구팀에서 진행하는 논문 주제가, 효율 좋은 충전 장비를 추출해 낼 수 있는 근원을 찾는 것이거든요."\n\n"잘 알고 계시죠? 이 환상체에게서 추출되는 E.G.O 기프트의 이름."\n\n...뭐였을까?
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10713].desc ; dataList[id=971102].desc
   EN: We can see the Shock Centipede beyond the glass of the containment unit.\n\n"Ah, we're in the middle of studying how the Shock Centipede becomes effectively 'immortal' for a short while right before suppression."\n\n"You see, our team's research paper focuses on discovering potential energy sources that allow for highly efficient charging gears."\n\n"I trust you're all aware of the name of the E.G.O Gift extracted from this Abnormality?"\n\n... What was it again?
   PL: Po szkle jednostki izolacyjnej widzimy Skolopendrę Porażającą.\n\n„Ah, pośrodku badania jest, jak Skolopendra Porażająca staje się efektywnie „nieśmiertelna” na krótką chwilę tuż przed stłumieniem.”\n\n„Zobaczcie, praca naukowa naszego zespołu skupia się na odkrywaniu potencjalnych źródeł energii, pozwalających na wysoce wydajne sprzęty ładujące.”\n\n„Wierzę, że wszyscy jesteście świadomi nazwy E.G.O Gift wydobywanego z tej Anomalii?”\n\n... Co to było znowu?

200. [AI · messageDesc] 정답 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10713].options[#0].messageDesc ; dataList[id=10713].options[#1].messageDesc ; dataList[id=971102].options[#0].messageDesc ; dataList[id=971102].options[#1].messageDesc
   EN: Select the right answer to gain a Charge E.G.O Gift
   PL: Po wyborze poprawnej odpowiedzi otrzymujesz E.G.O Gift (Ładunek)

201. [AI · result] "맞습니다! 일시적인 과충전도 안전하게 보존되고, 출력도 손실이 거의 없죠! 정말 신비하죠..."\n\n즐거운듯 빠른 속도로 말하던 연구원은 뒤에 있던 캐비닛에서 무언가를 꺼냈다.\n\n"마침 이번에 새로운 방식으로 추출값을 바꿔서요. 특이한 형태의 E.G.O 기프트가 추출되었답니다."\n\n"한 번 써보시겠어요? 괜찮으시면 사용감에 대한 후기도..."
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10713].options[#0].result[#0] ; dataList[id=971102].options[#0].result[#0]
   EN: "Correct! On top of safely containing temporary overcharges, there's barely any loss in the output as well! It is indeed a most remarkable phenomenon..."\n\nThe researcher chattered away happily before pulling something out from the cabinet behind.\n\n"We recently implemented a new mechanism for calibrating Extractions—it produced quite an unusual form of E.G.O Gift."\n\n"Maybe you'd be willing to try it out? Oh, we'd also appreciate any feedback on its performance..."
   PL: „Zgadza się! Ponadto bezpiecznie zatrzymują tymczasowe przeładowania, jest też praktycznie żadnej straty w wyjściu! To rzeczywiście najbardziej niezwykłe zjawisko...”\n\nBadacz gawędził z radością szybkim tempem, po czym wyciągnął coś z szafki za nim.\n\n„Niedawno wdrożyliśmy nowy mechanizm kalibrowania Ekstrakcji—wyprodukował całkiem niezwykłą formę E.G.O Gift.”\n\n„Może bylibyście gotowi wypróbować go? Och, docenilibyśmy też jakiekolwiek uwagi o jego działaniu...”

202. [AI · messageDesc] 분노 · 질투 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup-re.json :: dataList[id=10714].options[#1].messageDesc ; dataList[id=971103].options[#1].messageDesc
   EN: Wrath & Envy Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Zazdrość). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

203. [AI · desc] 심상 던전의 시작점.\n\nE.G.O 장비를 받을 수 있는 정비소 형태의 방에 들어왔다.\n\n'적성 검사 결과, 동화율 100% 미만인 경우 하나의 E.G.O만을 가져가시오.'\n\n살벌한 경고판과 함께 스피커에서 위험을 경고하는 녹음된 말을 끊임없이 되풀이 하고 있다.\n\nE.G.O라는 말에 수감자들이 다 같이 살펴보았지만, 그곳에 있는 건… E.G.O 기프트다.\n\n"뭐야. 에고가 아니라, 그 선물인가 뭔가하는 거잖아?"\n\n"아무래도, E.G.O를 기프트의 형태로 투영하는 것 같네요."\n\n"음. 다 가져갈 순 없는 건가요?"\n\n"이곳은 심상 던전. 일반적인 거울 던전과 달리, 이 심상의 법칙을 따르는 편이 좋을 테죠."\n\n어떻게 할까?
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].desc
   EN: We're at the starting point of the Dungeon of the Fathoms.\n\nWe found ourselves in a room that appears to be a workshop of E.G.O gears.\n\n'If you have scored below 100% synchronization rate in the aptitude test, take only a single E.G.O from here.'\n\nAn ominous warning sign greets us all, and the same words repeat ceaselessly from the speaker.\n\nThe Sinners all go to take a look, enticed by the sign telling us that we can pick up E.G.O gears here... but what we find there are E.G.O Gifts.\n\n"Wha? These ain't E.G.O gears. These are... them gifts or something, right?"\n\n"It appears that E.G.O are manifest here in the shape of E.G.O Gifts."\n\n"Hm. Can't we just take them all?"\n\n"This is a Dungeon of the Fathoms. As it differs from the usual Mirror Dungeons, it is highly advisable that its rules are followed.\n\nWhat should we do?
   PL: Jesteśmy na punkcie startowym Lochu Umysłu.\n\nZnaleźliśmy się w pokoju, który wygląda na warsztat sprzętów E.G.O.\n\n„Jeżeli w teście zdolności uzyskano poniżej 100% wskaźnika synchronizacji, weźcie stąd tylko jedno E.G.O.”\n\nGroźny znak ostrzegawczy wita nas wszystkich, a te same słowa powtarzają się bez końca z głośnika.\n\nGrzesznicy wszyscy ruszają, by się przyjrzeć, kuszeni znakiem, że możemy tu zabrać sprzęty E.G.O... lecz to, co tam znajdujemy, to E.G.O Gift.\n\n„Co? To nie są sprzęty E.G.O. To są... te podarunki albo coś, prawda?”\n\n„Wygląda na to, że E.G.O manifestują się tu w kształcie E.G.O Gift.”\n\n„Hm. Nie możemy zabrać ich wszystkich?”\n\n„To Loch Umysłu. Ponieważ różni się od zwyczajnych Lochów Lustra, wysoce zalecane jest, by trzymać się jego praw.\n\nCo robimy?

204. [AI · result] 지금 가장 필요한 E.G.O 기프트는 이게 아닐까?\n\n점화 장갑이라는 이름의 E.G.O 기프트를 챙겼다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#0].result[#0]
   EN: This one seems best suited for the situation we're in.\n\nWe take the 'Combustion Gloves' E.G.O Gift.
   PL: To wydaje się najlepiej pasować do sytuacji, w której się znajdujemy.\n\nBierzemy E.G.O Gift „Zapalające Rękawice”.

205. [AI · result] 지금 가장 필요한 E.G.O 기프트는 이게 아닐까?\n\n가시 전투화라는 이름의 E.G.O 기프트를 챙겼다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#1].result[#0]
   EN: This one seems best suited for the situation we're in.\n\nWe take the 'Spiked Combat Boots' E.G.O Gift.
   PL: To wydaje się najlepiej pasować do sytuacji, w której się znajdujemy.\n\nBierzemy E.G.O Gift „Kolczaste Buty Bojowe”.

206. [AI · result] 지금 가장 필요한 E.G.O 기프트는 이게 아닐까?\n\n환상 사냥이라는 이름의 E.G.O 기프트를 챙겼다.
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971042].options[#2].result[#0]
   EN: This one seems best suited for the situation we're in.\n\nWe take the 'Illusory Hunt' E.G.O Gift.
   PL: To wydaje się najlepiej pasować do sytuacji, w której się znajdujemy.\n\nBierzemy E.G.O Gift „Iluzoryczne Polowanie”.

207. [AI · messageDesc] 분노 · 색욕 유리 판정 진행 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971043].options[#1].messageDesc
   EN: Run a Wrath & Lust Advantage check to gain a Burn E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Żądza): otrzymujesz E.G.O Gift (Oparzenie)

208. [AI · messageDesc] 탐식 · 우울 유리 판정 진행 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971044].options[#0].messageDesc
   EN: Run a Gluttony & Gloom Advantage check to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Przygnębienie): otrzymujesz E.G.O Gift (Rozerwanie)

209. [AI · desc] 격리실 내부로 홍염나방이 보인다.\n\n그것의 주변에는 붉은 불꽃이 분진처럼 흩뿌려져있다.\n\n날개는 불현듯 꺼졌다가도, 금새 다시 타오르고…\n\n끊임없이 주변에 닿는 모든 것에 불을 붙이려 든다.\n\n"홍염나방은 멋진 환상체죠. 관찰은 끝나셨나요?"\n\n"여기서 저희는 홍염나방에 대한 많은 정보를 얻었답니다."\n\n"물론 아직 모르는 것도 많지만요."\n\n"그러고 보니, 홍염나방에게서 얻을 수 있는 E.G.O 기프트의 이름을 알고 계신가요?"
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971045].desc
   EN: We see the Ardor Blossom Moth within the containment unit.\n\nSmall, crimson particles of flame surround it like an aura.\n\nThe flaming wings die out one moment, only to roar vigorously in the next.\n\nAn incessant attempt to set fire to everything around it.\n\n"What a beautiful specimen, this Ardor Blossom Moth. Have you finished your observations?"\n\n"We've been learning a lot about the Abnormality recently."\n\n"There's still a lot of unknowns, but still."\n\n"Speaking of which, here's a pop quiz. What E.G.O Gift can you get from the Ardor Blossom Moth?"
   PL: Wewnątrz jednostki izolacyjnej widzimy Ćmę Płomiennego Kwiatu.\n\nMałe, karmazynowe cząstki płomienia otaczają ją jak aura.\n\nPłonące skrzydła gasną na jedną chwilę, by w następnej wrzać z pełną siłą...\n\nNieustająca próba podpalenia wszystkiego wokół niej.\n\n„Cóż za piękny okaz, ta Ćma Płomiennego Kwiatu. Skończyliście obserwacje?”\n\n„Niedawno nauczyliśmy się bardzo dużo o tej Anomalii.”\n\n„Wciąż jest wiele nieznajomych, lecz i tak.”\n\n„Nawiasem mówiąc, pytanie na gorąco. Jaki E.G.O Gift można zdobyć z Ćmy Płomiennego Kwiatu?”

210. [AI · messageDesc] 정답 선택 시, 화상 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971045].options[#0].messageDesc ; dataList[id=971045].options[#1].messageDesc
   EN: Select the right answer to gain a Burn E.G.O Gift
   PL: Po wyborze poprawnej odpowiedzi otrzymujesz E.G.O Gift (Oparzenie)

211. [AI · desc] 격리실 내부로 요정초롱이 보인다.\n\n고목이 얽힌 것 같은 가지 위로 푸른빛을 품은 요정 한 마리가 날아든다.\n\n요정이 앉은 가지는 마치 가까이 오라는 듯 흔들리고…\n\n뿌리와 맞닿은 곳에서는 수많은 샛노란 눈이 우리를 바라본다.\n\n"요정초롱은 멋진 환상체죠. 관찰은 끝나셨나요?"\n\n"여기서 저희는 요정초롱에 대한 많은 정보를 얻었답니다."\n\n"물론 아직 모르는 것도 많지만요."\n\n"그러고보니, 요정초롱에게서 얻을 수 있는 E.G.O 기프트의 이름을 알고 계신가요?"
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971046].desc
   EN: We see the Faelantern within the containment unit.\n\nA cyan-hued fairy flutters toward the wiry, ancient branches of the tree and softly lands on one of them.\n\nThe branch seating the fairy sways, as though to entice us to get closer to them...\n\nBright, countless yellow eyes glimmer from the shadows beneath its roots.\n\n"What a beautiful specimen, this Faelantern. Have you finished your observations?"\n\n"We've been learning a lot about the Abnormality recently."\n\n"There's still a lot of unknowns, but still."\n\n"Speaking of which, here's a pop quiz. What E.G.O Gift can you get from the Faelantern?"
   PL: Wewnątrz jednostki izolacyjnej widzimy Faelantern.\n\nWróżka o cyjanowym odcieniu leci ku powykręcanym, starożytnym gałęziom drzewa i mięko siada na jednej z nich.\n\nGałąź, na której siedzi wróżka, kołysze się, jakby kusiła nas, byśmy podeszli bliżej...\n\nJasne, niezliczone żółte oczy lśnią z cieni pod jej korzeniami.\n\n„Cóż za piękny okaz, ten Faelantern. Skończyliście obserwacje?”\n\n„Niedawno nauczyliśmy się bardzo dużo o tej Anomalii.”\n\n„Wciąż jest wiele nieznajomych, lecz i tak.”\n\n„Nawiasem mówiąc, pytanie na gorąco. Jaki E.G.O Gift można zdobyć z Faelantern?”

212. [AI · messageDesc] 정답 선택 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971046].options[#0].messageDesc ; dataList[id=971046].options[#1].messageDesc
   EN: Select the right answer to gain a Rupture E.G.O Gift
   PL: Po wyborze poprawnej odpowiedzi otrzymujesz E.G.O Gift (Rozerwanie)

213. [AI · messageDesc] 모든 아군의 체력 회복\n오만 · 질투 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971047].options[#0].messageDesc
   EN: Heal all allies\nRun a Pride & Envy Advantage check to gain a Keywordless E.G.O Gift.
   PL: Uzdrawia wszystkich sojuszników\nTest z Przewagą Pychy i Zazdrości. Sukces daje E.G.O Gift bez atrybutu.

214. [AI · messageDesc] 분노 · 우울 유리 판정 진행 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_lcbcheckup.json :: dataList[id=971048].options[#1].messageDesc
   EN: Run a Wrath & Gloom Advantage check to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Przygnębienie): otrzymujesz E.G.O Gift (uniwersalny)

215. [AI · messageDesc] 분노 · 우울 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_mowe-re.json :: dataList[id=971081].options[#0].messageDesc
   EN: Wrath & Gloom Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Krwawienie)

216. [AI · messageDesc] 색욕 · 질투 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe-re.json :: dataList[id=971082].options[#0].messageDesc
   EN: Lust & Envy Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Ładunek)

217. [AI · messageDesc] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe-re.json :: dataList[id=971084].options[#0].messageDesc
   EN: Select to gain a Charge E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Ładunek)

218. [AI · messageDesc] 질투 · 나태 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=97102701].options[#0].messageDesc
   EN: Envy & Sloth Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Lenistwo). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

219. [AI · messageDesc] 선택 시, 다음 선택지의 선택에 따라, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971027].options[#0].messageDesc
   EN: Gain a Keywordless E.G.O Gift depending on the result of the following choice
   PL: Zdobądź E.G.O Gift bez atrybutu zależnie od następnego wyboru

220. [AI · messageDesc] 선택 시, 다음 선택지의 선택에 따라 범용 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971028].options[#0].messageDesc ; dataList[id=971028].options[#1].messageDesc
   EN: Gain a Keywordless E.G.O Gift depending on the result of the following choice
   PL: Zależnie od kolejnego wyboru otrzymujesz E.G.O Gift (uniwersalny)

221. [AI · messageDesc] 선택 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=97102902].options[#0].messageDesc ; dataList[id=97102902].options[#1].messageDesc ; dataList[id=971030].options[#1].messageDesc
   EN: Select to gain a Charge E.G.O Gift
   PL: Po wyborze otrzymujesz E.G.O Gift (Ładunek)

222. [AI · messageDesc] 질투 · 탐식 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971029].options[#1].messageDesc
   EN: Envy & Gluttony Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Ładunek)

223. [AI · messageDesc] 전투 발생. 승리 시 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971029].options[#2].messageDesc
   EN: Begin a combat encounter. Win to gain a Charge E.G.O Gift.
   PL: Rozpoczyna się walka. Po zwycięstwie otrzymujesz E.G.O Gift (Ładunek)

224. [AI · messageDesc] 우울 · 오만 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971030].options[#0].messageDesc
   EN: Gloom & Pride Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Pycha). Sukces: otrzymujesz E.G.O Gift (Ładunek)

225. [AI · messageDesc] 오만 · 질투 · 우울 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_mowe.json :: dataList[id=971031].options[#0].messageDesc
   EN: Pride & Envy & Gloom Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Zazdrość · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Ładunek)

226. [AI · messageDesc] 탐식 · 오만 유리 판정 성공 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971108].options[#1].messageDesc
   EN: Run a Gluttony & Pride Advantage check to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (Rozerwanie)

227. [AI · messageDesc] 탐식 유리 판정 성공 시, 타격 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up-re.json :: dataList[id=971109].options[#0].messageDesc
   EN: Gluttony Advantage check. Pass to gain a Blunt E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Uderzenie)

228. [AI · messageDesc] 탐식 · 오만 유리 판정 진행 시, 파열 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971051].options[#0].messageDesc ; dataList[id=971053].options[#0].messageDesc ; dataList[id=971053].options[#1].messageDesc
   EN: Run a Gluttony & Pride Advantage check to gain a Rupture E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha): otrzymujesz E.G.O Gift (Rozerwanie)

229. [AI · messageDesc] 탐식 · 오만 · 질투 유리 판정 진행 시, 타격 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971052].options[#0].messageDesc
   EN: Run a Gluttony, Pride, & Envy Advantage check to gain a Blunt E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha · Zazdrość): otrzymujesz E.G.O Gift (Uderzenie)

230. [AI · messageDesc] 50% 확률로 전투 발생. 승리 시 범용 E.G.O GIFT 획득
   źródło: ActionEvents_night-clean-up.json :: dataList[id=971054].options[#1].messageDesc
   EN: 50% chance to begin a combat encounter. Win to gain a Keywordless E.G.O Gift.
   PL: Szansa 50%, że rozpocznie się Spotkanie bojowe. Zwycięstwo daje E.G.O Gift bez atrybutu

231. [AI · messageDesc] 탐식 · 오만 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10511].options[#0].messageDesc
   EN: Gluttony & Pride Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (Drżenie)

232. [AI · messageDesc] 우울 · 나태 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10511].options[#1].messageDesc
   EN: Gloom & Sloth Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Przygnębienie · Lenistwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

233. [AI · messageDesc] 오만 · 탐식 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10513].options[#0].messageDesc
   EN: Pride & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Pycha · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

234. [AI · messageDesc] 나태 · 색욕 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10513].options[#1].messageDesc
   EN: Sloth & Lust Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Żądza). Sukces: otrzymujesz E.G.O Gift (Drżenie)

235. [AI · messageDesc] 분노 · 질투 · 탐식 유리 판정 성공 시, 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10514].options[#0].messageDesc
   EN: Wrath & Envy & Gluttony Advantage check. Pass to gain a Tremor E.G.O Gift.
   PL: Test z ułatwieniem (Gniew · Zazdrość · Obżarstwo). Sukces: otrzymujesz E.G.O Gift (Drżenie)

236. [AI · messageDesc] 나태 · 탐식 · 오만 유리 판정 성공 시, 범용 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=10515].options[#0].messageDesc
   EN: Sloth & Gluttony & Pride Advantage check. Pass to gain a Keywordless E.G.O Gift.
   PL: Test z ułatwieniem (Lenistwo · Obżarstwo · Pycha). Sukces: otrzymujesz E.G.O Gift (uniwersalny)

237. [AI · messageDesc] 진동 E.G.O GIFT 획득
   źródło: ActionEvents_tkt.json :: dataList[id=910901].options[#0].messageDesc ; dataList[id=910901].options[#1].messageDesc
   EN: Gain a Tremor E.G.O Gift
   PL: Otrzymujesz E.G.O Gift (Drżenie)

238. [AI · result] 덜컹 소리와 함께 자판기에서 나온 E.G.O 기프트를 집어들었다.\n\n시간 살인 시간의 진실까지 얼마 남지 않았다.\n\n이 사건이 어떤 끝을 맺게 될지 아직 모르지만,\n\n우리는 충만한 빛을 이정표 삼아 앞으로 향하기로 했다.
   źródło: ActionEvents_tkt.json :: dataList[id=910901].options[#0].result[#0] ; dataList[id=910901].options[#1].result[#0] ; dataList[id=910901].options[#2].result[#0]
   EN: We pick up the E.G.O Gift that dropped from the vending machine with a clunk.\n\nWe're <i>this</i> close to unveiling the truth of the Timekilling Time.\n\nWe don't exactly know how this case will end...\n\n... but we decide to forge on, the brilliance our guiding light.
   PL: Podnosimy E.G.O Gift, który z głuchym stuknięciem wypadł z automatu.\n\nJesteśmy <i>tak</i> blisko odsłonięcia prawdy Czasu zabijania czasu.\n\nDokładnie nie wiemy, jak ta sprawa się zakończy...\n\n... ale postanawiamy ruszać naprzód, mając ten blask za przewodnika.

239. [AI · result] 한참을 덜컹거리더니, 잠시 뒤 장치에서 E.G.O 기프트가 나왔다.
   źródło: ActionEvents_tkt.json :: dataList[id=910902].options[#0].result[#0] ; dataList[id=910902].options[#1].result[#0] ; dataList[id=910902].options[#2].result[#0] ; dataList[id=910902].options[#3].result[#0]
   EN: After a drawn-out rattling, an E.G.O Gift drops from the device.
   PL: Po długiej serii chrzęstów, po chwili z urządzenia wypada E.G.O Gift.

240. [AI · messageDesc] 색욕 · 질투 유리 판정 성공 시, 충전 E.G.O GIFT 획득
   źródło: ActionEvents_twth.json :: dataList[id=971104].options[#0].messageDesc
   EN: Lust & Envy Advantage check. Pass to gain a Charge E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Zazdrość). Sukces: otrzymujesz E.G.O Gift (Ładunek)

241. [AI · messageDesc] 색욕 · 우울 유리 판정 성공 시, 침잠 E.G.O GIFT 획득
   źródło: ActionEvents_twth.json :: dataList[id=971104].options[#1].messageDesc
   EN: Lust & Gloom Advantage check. Pass to gain a Sinking E.G.O Gift.
   PL: Test z ułatwieniem (Żądza · Przygnębienie). Sukces: otrzymujesz E.G.O Gift (Zatonięcie)

242. [AI · messageDesc] 색욕 유리 판정 성공 시, 출혈 E.G.O GIFT 획득
   źródło: ActionEvents_twth.json :: dataList[id=971105].options[#0].messageDesc ; dataList[id=971107].options[#0].messageDesc
   EN: Lust Advantage check. Pass to gain a Bleed E.G.O Gift.
   PL: Test z ułatwieniem (Żądza). Sukces: otrzymujesz E.G.O Gift (Krwawienie)

243. [AI · messageDesc] 질투 유리 판정 성공 시, 타격 E.G.O GIFT 획득
   źródło: ActionEvents_twth.json :: dataList[id=971106].options[#0].messageDesc
   EN: Envy Advantage check. Pass to gain a Blunt E.G.O Gift.
   PL: Test z ułatwieniem (Zazdrość). Sukces: otrzymujesz E.G.O Gift (Uderzenie)
