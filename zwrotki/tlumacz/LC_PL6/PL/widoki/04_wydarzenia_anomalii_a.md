# Wydarzenia spotkań z Anomaliami i komunikaty wyników (AbEvents) (część a) — Limbus Company

Opisy spotkań z Anomaliami w lochach, pytania testowe, opisy sukcesu i porażki oraz komunikaty efektów.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Mechanika wydarzeń wyboru: ChoiceEventEffect-a1c7p3
- plik gry: `ChoiceEventEffect-a1c7p3.json`

1. [Mechanika wydarzeń wyboru [LoseRatioHpOnly] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#e30000>{amount}%만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=LoseRatioHpOnly].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>
   EN: <color=#ebcaa2>{conditions}{targets}</color> takes <color=#e30000>{amount}% HP</color> <color=#ebcaa2>Damage!</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#e30000>HP -{amount}%</color><color=#ebcaa2>!</color>
2. [Mechanika wydarzeń wyboru [Choice_901070401] — tekst] <color=#f8c200>분노 속성 E.G.O 자원을 2개</color> 획득\n<color=#f8c200>오만 속성 E.G.O 자원을 2개</color> 획득
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=Choice_901070401].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: Gain <color=#f8c200>2 Wrath E.G.O resources</color>\nGain <color=#f8c200>2 Pride E.G.O resources</color>
   PL: Otrzymujesz <color=#f8c200>2 zasoby E.G.O: Gniew</color>\nOtrzymujesz <color=#f8c200>2 zasoby E.G.O: Pycha</color>
3. [Mechanika wydarzeń wyboru [Choice_901070402] — tekst] <color=#f8c200>색욕 속성 E.G.O 자원을 2개</color> 획득\n<color=#f8c200>탐식 속성 E.G.O 자원을 2개</color> 획득
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=Choice_901070402].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: Gain <color=#f8c200>2 Lust E.G.O resources</color>\nGain <color=#f8c200>2 Gluttony E.G.O resources</color>
   PL: Otrzymujesz <color=#f8c200>2 zasoby E.G.O: Żądza</color>\nOtrzymujesz <color=#f8c200>2 zasoby E.G.O: Obżarstwo</color>
4. [Mechanika wydarzeń wyboru [Choice_901070403] — tekst] <color=#f8c200>우울 속성 E.G.O 자원을 2개</color> 획득\n<color=#f8c200>질투 속성 E.G.O 자원을 2개</color> 획득
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=Choice_901070403].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: Gain <color=#f8c200>2 Gloom E.G.O resources</color>\nGain <color=#f8c200>2 Envy E.G.O resources</color>
   PL: Otrzymujesz <color=#f8c200>2 zasoby E.G.O: Przygnębienie</color>\nOtrzymujesz <color=#f8c200>2 zasoby E.G.O: Zazdrość</color>
5. [Mechanika wydarzeń wyboru [Choice_901070404] — tekst] 모든 수감자가 다음 전투 시작 시 <color=#e30000>파열 횟수 4</color> 얻음
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=Choice_901070404].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#e30000>, </color>
   EN: All sinners gain <color=#e30000>+4 Rupture Count</color> at the next Combat Start
   PL: Na początku następnej walki wszyscy Grzesznicy otrzymują <color=#e30000>+4 do liczby Rozerwania</color>
6. [Mechanika wydarzeń wyboru [Choice_901070405] — tekst] 모든 수감자가 다음 전투 시작 시 <color=#e30000>파열 4, 파열 횟수 4</color> 얻음
   źródło: ChoiceEventEffect-a1c7p3.json :: dataList[id=Choice_901070405].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#e30000>, </color>
   EN: All sinners gain <color=#e30000>4 Rupture and +4 Rupture Count</color> at the next Combat Start
   PL: Na początku następnej walki wszyscy Grzesznicy otrzymują <color=#e30000>Rozerwanie 4 i +4 do liczby Rozerwania</color>

## Mechanika wydarzeń wyboru: ChoiceEventEffect-a1c8p2
- plik gry: `ChoiceEventEffect-a1c8p2.json`

7. [Mechanika wydarzeń wyboru [GetConfirmedObject] — tekst] <color=#ebcaa2>기물 {reward} 획득!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=GetConfirmedObject].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>{reward} Artifact obtained!</color>
   PL: <color=#ebcaa2>Otrzymujesz artefakt {reward}!</color>
8. [Mechanika wydarzeń wyboru [GetConfirmedCoin] — tekst] <color=#ebcaa2>기물 {reward} {stack}개 획득!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=GetConfirmedCoin].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>{stack} {reward} Artifact(s) obtained!</color>
   PL: <color=#ebcaa2>Otrzymujesz artefakt {reward} ({stack} szt.)!</color>
9. [Mechanika wydarzeń wyboru [LoseConfirmedCoin] — tekst] <color=#ebcaa2>기물 {reward} {stack}개 잃음!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=LoseConfirmedCoin].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>{stack} {reward} Artifact(s) lost!</color>
   PL: <color=#ebcaa2>Tracisz artefakt {reward} ({stack} szt.)!</color>
10. [Mechanika wydarzeń wyboru [DestroyObject] — tekst] <color=#ebcaa2>기물 {reward}</color> <color=#e30000>소멸!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=DestroyObject].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>
   EN: <color=#ebcaa2>{reward} Artifact</color> <color=#e30000>lost!</color>
   PL: <color=#ebcaa2>Artefakt {reward}</color> <color=#e30000>przepada!</color>
11. [Mechanika wydarzeń wyboru [GetConfirmedObjectOnWinBattle] — tekst] <color=#ebcaa2>다음 전투 승리 시 기물 {reward} 획득!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=GetConfirmedObjectOnWinBattle].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Win the next battle to gain {reward} Artifact!</color>
   PL: <color=#ebcaa2>Po zwycięstwie w następnej walce otrzymujesz artefakt {reward}!</color>
12. [Mechanika wydarzeń wyboru [HiddenGiftUnlockHiddenRoute] — tekst] <color=#ebcaa2>새로운 길이 지도에 추가됨!</color>
   źródło: ChoiceEventEffect-a1c8p2.json :: dataList[id=HiddenGiftUnlockHiddenRoute].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>A new path opened up on the map!</color>
   PL: <color=#ebcaa2>Na mapie pojawiła się nowa ścieżka!</color>

## Mechanika wydarzeń wyboru: ChoiceEventEffect
- plik gry: `ChoiceEventEffect.json`

13. [Mechanika wydarzeń wyboru [Nothing] — tekst] <color=#ebcaa2>아무 일도 일어나지 않았다.</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Nothing].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Nothing happened.</color>
   PL: <color=#ebcaa2>Nic się nie wydarzyło.</color>
14. [Mechanika wydarzeń wyboru [LevelupPersonality] — tekst] <color=#ebcaa2>수감자 강화 이벤트 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LevelupPersonality].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Event: Sinner Power-up!</color>
   PL: <color=#ebcaa2>Wydarzenie: wzmocnienie Grzesznika!</color>
15. [Mechanika wydarzeń wyboru [GetEgogift] — tekst] <color=#ebcaa2>랜덤 에고기프트 획득 이벤트 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetEgogift].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Event: Random E.G.O Gift!</color>
   PL: <color=#ebcaa2>Wydarzenie: losowy E.G.O Gift!</color>
16. [Mechanika wydarzeń wyboru [GetCharacter] — tekst] <color=#ebcaa2>수감자 추가 이벤트 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetCharacter].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Event: Sinner Recruitment!</color>
   PL: <color=#ebcaa2>Wydarzenie: nowy Grzesznik!</color>
17. [Mechanika wydarzeń wyboru [LevelupPersonalityOnWinBattle] — tekst] <color=#ebcaa2>다음 전투 승리 시 수감자 추가 이벤트 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LevelupPersonalityOnWinBattle].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Win the next battle to recruit a Sinner!</color>
   PL: <color=#ebcaa2>Po zwycięstwie w następnej walce: wydarzenie z nowym Grzesznikiem!</color>
18. [Mechanika wydarzeń wyboru [GetConfirmedEgogiftOnWinBattle] — tekst] <color=#ebcaa2>다음 전투 승리 시 E.G.O 기프트 {reward} 획득!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetConfirmedEgogiftOnWinBattle].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Win the next battle to gain E.G.O Gift {reward}!</color>
   PL: <color=#ebcaa2>Po zwycięstwie w następnej walce otrzymujesz E.G.O Gift {reward}!</color>
19. [Mechanika wydarzeń wyboru [StartBattle] — tekst] <color=#ff0000>전투 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=StartBattle].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>
   EN: <color=#ff0000>Combat Encounter!</color>
   PL: <color=#ff0000>Walka!</color>
20. [Mechanika wydarzeń wyboru [StartBattle_Normal] — tekst] <color=#ff0000>일반 전투 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=StartBattle_Normal].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>
   EN: <color=#ff0000>Regular Encounter!</color>
   PL: <color=#ff0000>Zwykła walka!</color>
21. [Mechanika wydarzeń wyboru [StartBattle_Danger] — tekst] <color=#ff0000>위험 전투 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=StartBattle_Danger].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>
   EN: <color=#ff0000>Risky Encounter!</color>
   PL: <color=#ff0000>Ryzykowna walka!</color>
22. [Mechanika wydarzeń wyboru [StartBattle_Abnormality] — tekst] <color=#ff0000>집중 전투 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=StartBattle_Abnormality].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>
   EN: <color=#ff0000>Focused Encounter!</color>
   PL: <color=#ff0000>Skupiona walka!</color>
23. [Mechanika wydarzeń wyboru [StartBattle_FloorBoss] — tekst] <color=#ff0000>층 보스 전투 발생!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=StartBattle_FloorBoss].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>
   EN: <color=#ff0000>Floor Boss Encounter!</color>
   PL: <color=#ff0000>Walka z bossem piętra!</color>
24. [Mechanika wydarzeń wyboru [RecoverHpOnly] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#00ff9c>{amount}만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverHpOnly].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#00ff9c>
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed for</color> <color=#00ff9c>{amount} HP.</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#ebcaa2>leczenie</color> <color=#00ff9c>HP +{amount}</color>
25. [Mechanika wydarzeń wyboru [RecoverMpOnly] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#80c9ff>{amount}만큼 정신력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverMpOnly].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#80c9ff>
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed for</color> <color=#80c9ff>{amount} SP.</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#ebcaa2>leczenie</color> <color=#80c9ff>Poczytalność +{amount}</color>
26. [Mechanika wydarzeń wyboru [RecoverHpOnlyUntilMax] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#00ff9c>체력 최대로</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverHpOnlyUntilMax].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#00ff9c>
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed back to</color> <color=#00ff9c>Full HP.</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#ebcaa2>leczenie</color> <color=#00ff9c>HP do maksimum</color>
27. [Mechanika wydarzeń wyboru [RecoverMpOnlyUntilMax] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#80c9ff>정신력 최대로</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverMpOnlyUntilMax].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#80c9ff>
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed back to</color> <color=#80c9ff>Full SP.</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#ebcaa2>leczenie</color> <color=#80c9ff>Poczytalność do maksimum</color>
28. [Mechanika wydarzeń wyboru [LoseHpOnly] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#e30000>{amount}만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseHpOnly].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>took</color> <color=#e30000>{amount} HP Damage!</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#e30000>HP -{amount}</color><color=#ebcaa2>!</color>
29. [Mechanika wydarzeń wyboru [LoseMpOnly] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#fe4b48>{amount}만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseMpOnly].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#fe4b48>
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>lost</color> <color=#fe4b48>{amount} SP!</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#fe4b48>Poczytalność -{amount}</color><color=#ebcaa2>!</color>
30. [Mechanika wydarzeń wyboru [RecoverHpMpSameAmount] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#00ff9c>{amount}만큼 체력</color>, <color=#80c9ff>정신력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverHpMpSameAmount].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#00ff9c>, <color=#80c9ff>
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed for</color> <color=#00ff9c>{amount} HP</color> and <color=#80c9ff>SP.</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#ebcaa2>leczenie</color> <color=#00ff9c>HP +{amount}</color>, <color=#80c9ff>Poczytalność</color>
31. [Mechanika wydarzeń wyboru [RecoverHpMpDifferentAmount] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#00ff9c>{hpAmount}만큼 체력</color> <color=#ebcaa2>회복</color>, <color=#80c9ff>{mpAmount}만큼 정신력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverHpMpDifferentAmount].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#00ff9c>, <color=#80c9ff>
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed for</color> <color=#00ff9c>{hpAmount} HP</color> and <color=#80c9ff>{mpAmount} SP.</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#00ff9c>HP +{hpAmount}</color><color=#ebcaa2>,</color> <color=#80c9ff>Poczytalność +{mpAmount}</color><color=#ebcaa2></color>
32. [Mechanika wydarzeń wyboru [LoseHpMpSameAmount] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#e30000>{amount}만큼 체력</color>, <color=#fe4b48>정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseHpMpSameAmount].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, <color=#fe4b48>
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>took</color> <color=#e30000>{amount} HP</color> and <color=#fe4b48>SP damage!</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#e30000>HP -{amount}</color>, <color=#fe4b48>Poczytalność</color><color=#ebcaa2>!</color>
33. [Mechanika wydarzeń wyboru [LoseHpMpDifferentAmount] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#e30000>{hpAmount}만큼 체력</color> <color=#ebcaa2>피해</color>, <color=#fe4b48>{mpAmount}만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseHpMpDifferentAmount].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, <color=#fe4b48>
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>took</color> <color=#e30000>{hpAmount} HP</color> and <color=#fe4b48>{mpAmount} SP damage!</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#e30000>HP -{hpAmount}</color><color=#ebcaa2>,</color> <color=#fe4b48>Poczytalność -{mpAmount}</color><color=#ebcaa2>!</color>
34. [Mechanika wydarzeń wyboru [GetConfirmedEgogift] — tekst] <color=#ebcaa2>E.G.O 기프트 {reward} 획득!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetConfirmedEgogift].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>E.G.O Gift {reward} obtained!</color>
   PL: <color=#ebcaa2>Otrzymujesz E.G.O Gift {reward}!</color>
35. [Mechanika wydarzeń wyboru [GetConfirmedStackableEgogift] — tekst] <color=#ebcaa2>E.G.O 기프트 {reward} {stack}개 획득!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetConfirmedStackableEgogift].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>E.G.O Gift {stack} {reward} obtained!</color>
   PL: <color=#ebcaa2>Otrzymujesz E.G.O Gift {reward} ({stack} szt.)!</color>
36. [Mechanika wydarzeń wyboru [LoseConfirmedStackableEgogift] — tekst] <color=#ebcaa2>E.G.O 기프트 {reward} {stack}개 잃음!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseConfirmedStackableEgogift].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>E.G.O Gift {stack} {reward} lost!</color>
   PL: <color=#ebcaa2>Tracisz E.G.O Gift {reward} ({stack} szt.)!</color>
37. [Mechanika wydarzeń wyboru [GetBuff_OnStageStart] — tekst] <color=#ebcaa2>다음 전투에서 스테이지 진입 시 {conditional}{target} {buffName} {stack} 획득</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetBuff_OnStageStart].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>{target} {conditional} will enter the next combat encounter with {stack} {buffName}.</color>
   PL: <color=#ebcaa2>{target} {conditional}: {buffName} {stack} przy wejściu na etap w następnej walce</color>
38. [Mechanika wydarzeń wyboru [UnlockHiddenRoute] — tekst] <color=#ebcaa2>새로운 길이 지도에 추가됨!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=UnlockHiddenRoute].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>There’s a new path on the map!</color>
   PL: <color=#ebcaa2>Na mapie pojawiła się nowa ścieżka!</color>
39. [Mechanika wydarzeń wyboru [ReduceEnemyWave] — tekst] <color=#ebcaa2>다음 전투에서 적 웨이브 {waveNum} 감소</color>
   źródło: ChoiceEventEffect.json :: dataList[id=ReduceEnemyWave].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Enemy waves reduced by {waveNum} for the next battle</color>
   PL: <color=#ebcaa2>W następnej walce liczba fal wroga spada o {waveNum}</color>
40. [Mechanika wydarzeń wyboru [DestroyEgogift] — tekst] <color=#ebcaa2>E.G.O 기프트 {reward}</color> <color=#e30000>소멸!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=DestroyEgogift].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>
   EN: <color=#ebcaa2>E.G.O Gift {reward}</color> <color=#e30000>destroyed!</color>
   PL: <color=#ebcaa2>E.G.O Gift {reward}</color> <color=#e30000>zniszczony!</color>
41. [Mechanika wydarzeń wyboru [Choice_90103301] — tekst] <color=#ebcaa2>이번 전투 동안</color> <color=#f8c200>속도 +1</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90103301].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#f8c200>
   EN: <color=#f8c200>Speed +1</color> <color=#ebcaa2>for this battle</color>
   PL: <color=#ebcaa2>W tej walce</color> <color=#f8c200>Szybkość +1</color>
42. [Mechanika wydarzeń wyboru [Choice_901001] — tekst] <color=#ebcaa2>전투 시작 시</color> <color=#a0392b>분노 속성 공격 스킬</color>을 보유하지 않은 인격이 <color=#e30000>분노 피해 5</color> <color=#ebcaa2>입음</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901001].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#a0392b>, <color=#e30000>
   EN: <color=#ebcaa2>At the start of the combat phase,</color> allies without <color=#a0392b>Wrath Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#e30000>5 Wrath damage</color>
   PL: <color=#ebcaa2>Na początku walki</color> Tożsamości bez <color=#a0392b>ataku Gniewu</color> <color=#ebcaa2>otrzymują</color> <color=#e30000>5 obrażeń typu Gniew</color>
43. [Mechanika wydarzeń wyboru [Choice_901007] — tekst] <color=#ebcaa2>턴 시작 시</color> <color=#00ff9c>10만큼 체력</color>, <color=#80c9ff>정신력</color> </color=#ebcaa2>회복</color> (최대 3턴)
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901007].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#00ff9c>, <color=#80c9ff>, </color=#ebcaa2>
   EN: <color=#ebcaa2>At the start of the turn,</color> </color=#ebcaa2>heal</color> <color=#00ff9c>10 HP</color> and <color=#80c9ff>10 SP</color> (Up to 3 turns)
   PL: <color=#ebcaa2>Na początku tury</color> </color=#ebcaa2>leczenie</color> <color=#00ff9c>HP +10</color>, <color=#80c9ff>Poczytalność</color> (maks. 3 tury)
44. [Mechanika wydarzeń wyboru [Choice_901009] — tekst] <color=#ebcaa2>전투 시작 시</color> <color=#e30000>스킬 최종 위력 -1</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901009].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>
   EN: <color=#e30000>Skill Final Power -1</color> <color=#ebcaa2>at the start of the combat phase.</color>
   PL: <color=#ebcaa2>Na początku walki</color> <color=#e30000>moc końcowa umiejętności -1</color>
45. [Mechanika wydarzeń wyboru [Choice_901010] — tekst] <color=#ebcaa2>전투 시작 시</color> <color=#bb521f>색욕 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격이 흐트러짐 상태로 시작함</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901010].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#bb521f>
   EN: <color=#ebcaa2>At the start of the next battle,</color> <color=#ebcaa2>Ally Units without</color> <color=#bb521f>Lust Affinity Attack Skill</color> <color=#ebcaa2>are Staggered</color>
   PL: <color=#ebcaa2>Na początku walki</color> <color=#bb521f>Tożsamości bez ataku Żądzy</color> <color=#ebcaa2>zaczynają w stanie przełamania</color>
46. [Mechanika wydarzeń wyboru [Choice_901019] — tekst] <color=#ebcaa2>전투 시작 시</color> <color=#e30000>속도 -2</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901019].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>
   EN: <color=#e30000>Speed -2</color> <color=#ebcaa2>at the start of the combat phase.</color>
   PL: <color=#ebcaa2>Na początku walki</color> <color=#e30000>Szybkość -2</color>
47. [Mechanika wydarzeń wyboru [Choice_90103402] — tekst] <color=#ebcaa2>이번 전투 동안</color> <color=#f8c200>속도 +2</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90103402].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#f8c200>
   EN: <color=#f8c200>Speed +2</color> <color=#ebcaa2>for this battle</color>
   PL: <color=#ebcaa2>W tej walce</color> <color=#f8c200>Szybkość +2</color>
48. [Mechanika wydarzeń wyboru [Choice_1030301] — tekst] <color=#ebcaa2>다음 전투 시작 시 모든 아군이</color> <color=#f8c200>공격 위력 증가 3</color><color=#ebcaa2>을 얻음</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_1030301].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#f8c200>
   EN: <color=#ebcaa2>At the start of the next battle, All Ally Units</color> <color=#ebcaa2>gain</color> <color=#f8c200>3 Attack Power Up.</color>
   PL: <color=#ebcaa2>Na początku następnej walki wszyscy sojusznicy otrzymują</color> <color=#f8c200>Wzrost Mocy Ataku 3</color><color=#ebcaa2>.</color>
49. [Mechanika wydarzeń wyboru [Choice_1030501] — tekst] <color=#ff0000>전투 발생!</color>\n<color=#ebcaa2>모든 적에게</color> <color=#e30000>공격 위력 감소 5</color> <color=#ebcaa2>부여됨!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_1030501].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, <color=#ebcaa2>, <color=#e30000>, \n
   EN: <color=#ff0000>Combat Encounter!</color>\n<color=#ebcaa2>All enemies</color> <color=#ebcaa2>are inflicted with</color> <color=#e30000>5 Attack Power Down!</color>
   PL: <color=#ff0000>Walka!</color>\n<color=#ebcaa2>Wszyscy wrogowie otrzymują</color> <color=#e30000>Spadek Mocy Ataku 5</color><color=#ebcaa2>!</color>
50. [Mechanika wydarzeń wyboru [Choice_1031001] — tekst] <color=#ebcaa2>선택한 인격이 다음 전투 2회동안</color> <color=#e30000>피해량 감소 3</color><color=#ebcaa2>을 얻음</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_1031001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>
   EN: <color=#ebcaa2>The chosen Sinner</color> <color=#ebcaa2>gains</color> <color=#e30000>3 Damage Down</color> <color=#ebcaa2>for the next 2 battles.</color>
   PL: <color=#ebcaa2>Wybrana Tożsamość w 2 następnych walkach otrzymuje</color> <color=#e30000>Spadek Obrażeń 3</color><color=#ebcaa2>.</color>
51. [Mechanika wydarzeń wyboru [Choice_90100201] — tekst] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#e30000>12만큼 체력</color> <color=#ebcaa2>피해</color>, <color=#fe4b48>8만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90100201].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, <color=#fe4b48>
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#e30000>12 HP</color> <color=#ebcaa2>damage and</color> <color=#fe4b48>8 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Test nieudany:</color> <color=#e30000>HP -12</color><color=#ebcaa2>,</color> <color=#fe4b48>Poczytalność -8</color><color=#ebcaa2>!</color>
52. [Mechanika wydarzeń wyboru [Choice_90100502] — tekst] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#e30000>15만큼 체력</color> <color=#ebcaa2>피해</color>, <color=#fe4b48>12만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90100502].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, <color=#fe4b48>
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#e30000>15 HP</color> <color=#ebcaa2>damage and</color> <color=#fe4b48>12 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Test nieudany:</color> <color=#e30000>HP -15</color><color=#ebcaa2>,</color> <color=#fe4b48>Poczytalność -12</color><color=#ebcaa2>!</color>
53. [Mechanika wydarzeń wyboru [Choice_90101001] — tekst] <color=#bb521f>색욕 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>10만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#bb521f>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#bb521f>Lust Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>10 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#bb521f>ataku Żądzy</color><color=#ebcaa2>:</color> <color=#fe4b48>Poczytalność -10</color>!
54. [Mechanika wydarzeń wyboru [Choice_90101101] — tekst] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#fe4b48>15만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101101].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#fe4b48>
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#fe4b48>15 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Test nieudany:</color> <color=#fe4b48>Poczytalność -15</color><color=#ebcaa2>!</color>
55. [Mechanika wydarzeń wyboru [Choice_90101701] — tekst] <color=#ebcaa2>판정에 성공한 수감자</color> <color=#fe4b48>5만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101701].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#fe4b48>
   EN: <color=#ebcaa2>The Sinner who passed the check takes</color> <color=#fe4b48>5 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Test udany:</color> <color=#fe4b48>Poczytalność -5</color><color=#ebcaa2>!</color>
56. [Mechanika wydarzeń wyboru [Choice_90101702] — tekst] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#fe4b48>25만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101702].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#fe4b48>
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#fe4b48>25 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Test nieudany:</color> <color=#fe4b48>Poczytalność -25</color><color=#ebcaa2>!</color>
57. [Mechanika wydarzeń wyboru [Choice_90101801] — tekst] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#fe4b48>12만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101801].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#fe4b48>
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#fe4b48>12 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Test nieudany:</color> <color=#fe4b48>Poczytalność -12</color><color=#ebcaa2>!</color>
58. [Mechanika wydarzeń wyboru [Choice_90101901] — tekst] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#fe4b48>10만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101901].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#fe4b48>
   EN: <color=#ebcaa2>The Sinner who failed the check takes</color> <color=#fe4b48>10 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Test nieudany:</color> <color=#fe4b48>Poczytalność -10</color><color=#ebcaa2>!</color>
59. [Mechanika wydarzeń wyboru [Choice_90102001] — tekst] <color=#61822b>탐식 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>5만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#61822b>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#61822b>Gluttony Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>5 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#61822b>ataku Obżarstwa</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -5</color>!
60. [Mechanika wydarzeń wyboru [Choice_90102002] — tekst] <color=#61822b>탐식 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>10만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102002].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#61822b>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#61822b>Gluttony Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#61822b>ataku Obżarstwa</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -10</color>!
61. [Mechanika wydarzeń wyboru [Choice_90102201] — tekst] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>13만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102201].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#306471>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>13 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#306471>ataku Przygnębienia</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -13</color>!
62. [Mechanika wydarzeń wyboru [Choice_90103302] — tekst] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#e30000>15만큼 체력</color>, <color=#fe4b48>정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90103302].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d4e94>, </color>, <color=#ebcaa2>, <color=#e30000>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#fe4b48>take</color> <color=#e30000>15 HP</color> <color=#ebcaa2>damage and</color> <color=#fe4b48>15 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Bez</color> <color=#7d4e94>ataku Zazdrości</color><color=#ebcaa2>:</color> <color=#e30000>HP</color>/<color=#fe4b48>Poczytalność</color> -15
63. [Mechanika wydarzeń wyboru [Choice_90100101] — tekst] <color=#a0392b>분노 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>16만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90100101].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#a0392b>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#a0392b>Wrath Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>16 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#a0392b>ataku Gniewu</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -16</color>!
64. [Mechanika wydarzeń wyboru [Choice_901004] — tekst] <color=#a0392b>분노 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>15만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901004].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#a0392b>, </color>, <color=#ebcaa2>, <color=#f8c200>
   EN: <color=#ebcaa2>Identities with</color> <color=#a0392b>Wrath Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>15 HP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> <color=#a0392b>atakiem Gniewu</color><color=#ebcaa2>:</color> <color=#f8c200>HP +15</color>
65. [Mechanika wydarzeń wyboru [Choice_90100701] — tekst] <color=#bb521f>색욕 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#80c9ff>정신력</color> </color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90100701].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#bb521f>, </color>, <color=#ebcaa2>, <color=#80c9ff>, </color=#ebcaa2>
   EN: <color=#ebcaa2>Identities with</color> <color=#bb521f>Lust Affinity Attack Skill</color> </color=#ebcaa2>heal</color> <color=#80c9ff>SP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> <color=#bb521f>atakiem Żądzy</color> </color=#ebcaa2>odzyskują</color> <color=#80c9ff>Poczytalność</color>
66. [Mechanika wydarzeń wyboru [Choice_901008] — tekst] <color=#bb521f>색욕 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>10만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901008].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#bb521f>, </color>, <color=#ebcaa2>, <color=#f8c200>
   EN: <color=#ebcaa2>Identities with</color> <color=#bb521f>Lust Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>10 HP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> <color=#bb521f>atakiem Żądzy</color><color=#ebcaa2>:</color> <color=#f8c200>HP +10</color>
67. [Mechanika wydarzeń wyboru [Choice_90100901] — tekst] <color=#bb521f>색욕 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>20만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90100901].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#bb521f>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#bb521f>Lust Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>20 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#bb521f>ataku Żądzy</color><color=#ebcaa2>:</color> <color=#fe4b48>Poczytalność -20</color>!
68. [Mechanika wydarzeń wyboru [Choice_901014] — tekst] <color=#e48801>나태 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>20만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901014].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#e48801>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#e48801>Sloth Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>20 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#e48801>ataku Lenistwa</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -20</color>!
69. [Mechanika wydarzeń wyboru [Choice_90101401] — tekst] <color=#e48801>나태 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>12만큼 체력</color>과 <color=#fe4b48>정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101401].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#e48801>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#e48801>Sloth Affinity Attack Skill</color> <color=#fe4b48>take</color> <color=#fe4b48>12 HP</color> <color=#ebcaa2>damage and</color> <color=#fe4b48>12 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Bez</color> <color=#e48801>ataku Lenistwa</color><color=#ebcaa2>:</color> <color=#fe4b48>HP</color>/<color=#fe4b48>Poczytalność</color> -12
70. [Mechanika wydarzeń wyboru [Choice_90101601] — tekst] <color=#61822b>탐식 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#80c9ff>정신력</color> </color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90101601].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#61822b>, </color>, <color=#ebcaa2>, <color=#80c9ff>, </color=#ebcaa2>
   EN: <color=#ebcaa2>Identities with</color> <color=#61822b>Gluttony Affinity Attack Skill</color> </color=#ebcaa2>heal</color> <color=#80c9ff>SP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> <color=#61822b>atakiem Obżarstwa</color> </color=#ebcaa2>odzyskują</color> <color=#80c9ff>Poczytalność</color>
71. [Mechanika wydarzeń wyboru [Choice_901018] — tekst] <color=#a0392b>분노 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 무작위 인격 1명</color> <color=#fe4b48>10만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901018].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#a0392b>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>One random Identity without</color> <color=#a0392b>Wrath Affinity Attack Skill</color> <color=#ebcaa2>takes</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Losowa Tożsamość bez</color> <color=#a0392b>ataku Gniewu</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -10</color>!
72. [Mechanika wydarzeń wyboru [Choice_901021] — tekst] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>10만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901021].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#306471>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#306471>ataku Przygnębienia</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -10</color>!
73. [Mechanika wydarzeń wyboru [Choice_901023] — tekst] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>9만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901023].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#306471>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>9 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#306471>ataku Przygnębienia</color><color=#ebcaa2>:</color> <color=#fe4b48>Poczytalność -9</color>!
74. [Mechanika wydarzeń wyboru [Choice_90102301] — tekst] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 무작위 인격 1명</color> <color=#fe4b48>10만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102301].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#306471>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>One random Identity without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>takes</color> <color=#fe4b48>10 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Losowa Tożsamość bez</color> <color=#306471>ataku Przygnębienia</color><color=#ebcaa2>:</color> <color=#fe4b48>Poczytalność -10</color>!
75. [Mechanika wydarzeń wyboru [Choice_901024] — tekst] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 정신력이 가장 낮은 인격</color> <color=#f8c200>체력 최대로</color> </color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901024].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#306471>, </color>, <color=#ebcaa2>, <color=#f8c200>, </color=#ebcaa2>
   EN: <color=#ebcaa2>The Identity with the lowest Sanity who possesses</color> <color=#306471>Gloom Affinity Attack Skill</color> </color=#ebcaa2>fully heals their</color> <color=#f8c200>HP.</color>
   PL: <color=#ebcaa2>Tożsamość z</color> <color=#306471>atakiem Przygnębienia</color> </color=#ebcaa2>i najniższą Poczytalnością:</color> <color=#f8c200>HP do maksimum</color>
76. [Mechanika wydarzeń wyboru [Choice_901025] — tekst] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>20만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901025].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#306471>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>20 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#306471>ataku Przygnębienia</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -20</color>!
77. [Mechanika wydarzeń wyboru [Choice_90102501] — tekst] <color=#306471>우울 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>20만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102501].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#306471>, </color>, <color=#ebcaa2>, <color=#f8c200>
   EN: <color=#ebcaa2>Identities with</color> <color=#306471>Gloom Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>20 HP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> <color=#306471>atakiem Przygnębienia</color><color=#ebcaa2>:</color> <color=#f8c200>HP +20</color>
78. [Mechanika wydarzeń wyboru [Choice_901026] — tekst] <color=#185188>오만 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>10만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901026].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#185188>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#185188>Pride Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>10 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#185188>ataku Pychy</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -10</color>!
79. [Mechanika wydarzeń wyboru [Choice_90102601] — tekst] <color=#185188>오만 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>10만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102601].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#185188>, </color>, <color=#ebcaa2>, <color=#f8c200>
   EN: <color=#ebcaa2>Identities with</color> <color=#185188>Pride Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>10 HP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> <color=#185188>atakiem Pychy</color><color=#ebcaa2>:</color> <color=#f8c200>HP +10</color>
80. [Mechanika wydarzeń wyboru [Choice_901027] — tekst] <color=#185188>오만 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>25만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901027].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#185188>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#185188>Pride Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>25 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#185188>ataku Pychy</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -25</color>!
81. [Mechanika wydarzeń wyboru [Choice_90102701] — tekst] <color=#185188>오만 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>25만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102701].content
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
82. [Mechanika wydarzeń wyboru [Choice_901028] — tekst] <color=#185188>오만 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>5만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901028].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#185188>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#185188>Pride Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>5 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#185188>ataku Pychy</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -5</color>!
83. [Mechanika wydarzeń wyboru [Choice_90102801] — tekst] <color=#185188>오만 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>15만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90102801].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#185188>, </color>, <color=#ebcaa2>, <color=#f8c200>
   EN: <color=#ebcaa2>Identities with</color> <color=#185188>Pride Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>15 HP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> <color=#185188>atakiem Pychy</color><color=#ebcaa2>:</color> <color=#f8c200>HP +15</color>
84. [Mechanika wydarzeń wyboru [Choice_901032] — tekst] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>20만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901032].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d4e94>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>20 SP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#7d4e94>ataku Zazdrości</color><color=#ebcaa2>:</color> <color=#fe4b48>Poczytalność -20</color>!
85. [Mechanika wydarzeń wyboru [Choice_901034] — tekst] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#e30000>15만큼 체력</color>, <color=#fe4b48>정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901034].content
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
86. [Mechanika wydarzeń wyboru [Choice_901035] — tekst] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하지 않은 인격</color> <color=#fe4b48>12만큼 체력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_901035].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d4e94>, </color>, <color=#ebcaa2>, <color=#fe4b48>
   EN: <color=#ebcaa2>Identities without</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#ebcaa2>take</color> <color=#fe4b48>12 HP</color> <color=#ebcaa2>damage!</color>
   PL: <color=#ebcaa2>Tożsamości bez</color> <color=#7d4e94>ataku Zazdrości</color><color=#ebcaa2>:</color> <color=#fe4b48>HP -12</color>!
87. [Mechanika wydarzeń wyboru [Choice_90103501] — tekst] <color=#7d4e94>질투 속성 공격 스킬</color><color=#ebcaa2>을 보유하고 있는 인격</color> <color=#f8c200>15만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90103501].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d4e94>, </color>, <color=#ebcaa2>, <color=#f8c200>
   EN: <color=#ebcaa2>Identities with</color> <color=#7d4e94>Envy Affinity Attack Skill</color> <color=#ebcaa2>heal</color> <color=#f8c200>15 HP.</color>
   PL: <color=#ebcaa2>Tożsamości z</color> <color=#7d4e94>atakiem Zazdrości</color><color=#ebcaa2>:</color> <color=#f8c200>HP +15</color>
88. [Mechanika wydarzeń wyboru [Choice_1040301] — tekst] <color=#ebcaa2>선택한 인격 다음 전투에서 1턴 동안</color> <color=#e30000>파열 10</color><color=#ebcaa2>을 얻음</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_1040301].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>
   EN: <color=#ebcaa2>The chosen Sinner</color> <color=#ebcaa2>has</color> <color=#e30000>10 Rupture</color> <color=#ebcaa2>for 1 turn in the next battle.</color>
   PL: <color=#ebcaa2>Wybrana Tożsamość: w następnej walce na 1 turę</color> <color=#e30000>Rozerwanie 10</color><color=#ebcaa2>.</color>
89. [Mechanika wydarzeń wyboru [MirrorDungeonAcquireCost] — tekst] <color=#ebcaa2>코스트 {amount} 획득 </color>
   źródło: ChoiceEventEffect.json :: dataList[id=MirrorDungeonAcquireCost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Cost {amount} gained</color>
   PL: <color=#ebcaa2>Otrzymujesz Cost: {amount}</color>
90. [Mechanika wydarzeń wyboru [MirrorDungeonLossCost] — tekst] <color=#ebcaa2>코스트 {amount} 소멸 </color>
   źródło: ChoiceEventEffect.json :: dataList[id=MirrorDungeonLossCost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Cost {amount} lost</color>
   PL: <color=#ebcaa2>Tracisz Cost: {amount}</color>
91. [Mechanika wydarzeń wyboru [Choice_90104001] — tekst] <color=#ebcaa2>다음 전투에서 모든 속성의 <color=#f8c200>E.G.O 자원을 2</color> <color=#ebcaa2>얻고 시작함</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90104001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, <color=#f8c200>, </color>
   EN: <color=#ebcaa2>Start the next battle with</color> <color=#f8c200>+2 E.G.O resources</color> <color=#ebcaa2>of all affinities</color>
   PL: <color=#ebcaa2>Następną walkę zaczynasz z <color=#f8c200>+2 zasobami E.G.O</color> <color=#ebcaa2>każdego typu</color>
92. [Mechanika wydarzeń wyboru [Choice_9010400101] — tekst] <color=#ebcaa2>다음 전투에서 모든 인격이 <color=#f8c200>최종 스킬 위력 2</color> <color=#ebcaa2>증가</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_9010400101].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, <color=#f8c200>, </color>
   EN: <color=#ebcaa2>All allies have</color> <color=#f8c200>+2 Skill Final Power</color> <color=#ebcaa2>for the next battle</color>
   PL: <color=#ebcaa2>Następna walka: wszystkie Tożsamości mają <color=#f8c200>moc końcową +2</color> <color=#ebcaa2>(umiejętności)</color>
93. [Mechanika wydarzeń wyboru [Choice_90104002] — tekst] <color=#ebcaa2>다음 전투에서 모든 인격이 <color=#f8c200>스킬 위력 1</color> <color=#ebcaa2>증가</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90104002].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, <color=#f8c200>, </color>
   EN: <color=#ebcaa2>All allies have</color> <color=#f8c200>+1 Skill Power</color> <color=#ebcaa2>for the next battle</color>
   PL: <color=#ebcaa2>Następna walka: wszystkie Tożsamości mają <color=#f8c200>moc +1</color> <color=#ebcaa2>(umiejętności)</color>
94. [Mechanika wydarzeń wyboru [Choice_90105801] — tekst] 편성한 모든 인격 레벨 2 증가
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90105801].content
   limit: do 120 znaków
   EN: All Deployed Identities gain 2 Levels
   PL: Poziom wszystkich Tożsamości w składzie rośnie o 2
95. [Mechanika wydarzeń wyboru [Choice_90106802] — tekst] 편성한 모든 인격 레벨 3 증가
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90106802].content
   limit: do 120 znaków
   EN: All Deployed Identities gain 3 Levels
   PL: Poziom wszystkich Tożsamości w składzie rośnie o 3
96. [Mechanika wydarzeń wyboru [Choice_90107402] — tekst] 편성한 모든 인격 레벨 2 증가
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90107402].content
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Mechanika wydarzeń wyboru [Choice_90109101] — tekst] 편성한 모든 인격 레벨 2 증가
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90109101].content
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [Mechanika wydarzeń wyboru [Choice_90200502] — tekst] <color=#ebcaa2>판정에 실패한 수감자</color> <color=#e30000>15만큼 체력</color> <color=#ebcaa2>피해</color>, <color=#fe4b48>12만큼 정신력</color> <color=#ebcaa2>피해!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_90200502].content
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
99. [Mechanika wydarzeń wyboru [Choice_LoseBattle] — tekst] <color=#ff0000>전투 패배 시, 보상 없음</color>
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_LoseBattle].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>
   EN: <color=#ff0000>No rewards upon Defeat</color>
   PL: <color=#ff0000>Porażka w walce: brak nagród</color>
100. [Mechanika wydarzeń wyboru [Choice_EGO901001] — tekst] 전투 승리 시, E.G.O 기프트 "지옥나비의 꿈", "불빛꽃" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901001].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Hellterfly's Dream" & "Ardent Flower"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Sen Piekielnego Motyla” i “Płomienny Kwiat”
101. [Mechanika wydarzeń wyboru [Choice_EGO901002] — tekst] 전투 승리 시, E.G.O 기프트 "도착증", "경외심" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901002].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Perversion" & "Awe"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Perwersja” i “Nabożny Lęk”
102. [Mechanika wydarzeń wyboru [Choice_EGO901009] — tekst] 전투 승리 시, E.G.O 기프트 "작열우모", "융해된 파라핀" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901009].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Fiery Down" & "Melted Paraffin"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Rozżarzony Puch” i “Stopiona Parafina”
103. [Mechanika wydarzeń wyboru [Choice_EGO901010] — tekst] 전투 승리 시, E.G.O 기프트 "블러디 가젯", "장엄" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901010].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Bloody Gadget" & "Grandeur"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Bloody Gadget” i “Majestat”
104. [Mechanika wydarzeń wyboru [Choice_EGO901011] — tekst] 전투 승리 시, E.G.O 기프트 "여우비", "해진 우산" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901011].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Sunshower" & "Ragged Umbrella"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Ślepy Deszcz” i “Postrzępiony Parasol”
105. [Mechanika wydarzeń wyboru [Choice_EGO901013] — tekst] 전투 승리 시, E.G.O 기프트 "부적 묶음", "낡은 목각 인형" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901013].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Talisman Bundle" & "Old Wooden Doll"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Pęk Talizmanów” i “Stara Drewniana Lalka”
106. [Mechanika wydarzeń wyboru [Choice_EGO901014] — tekst] 전투 승리 시, E.G.O 기프트 "녹슨 기념 주화", "울화통" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901014].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Rusty Commemorative Coin" & "Pain of Stifled Rage"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Zardzewiała Moneta Pamiątkowa” i “Zduszona Złość”
107. [Mechanika wydarzeń wyboru [Choice_EGO901016] — tekst] 전투 승리 시, E.G.O 기프트 "초록빛 결실", "시큼한 주향" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901016].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Green Spirit" & "Sour Liquor Aroma"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Zielony Plon” i “Kwaśna Woń Trunku”
108. [Mechanika wydarzeń wyboru [Choice_EGO901018] — tekst] 전투 승리 시, E.G.O 기프트 "장미 면류관", "안식처" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901018].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Crown of Roses" & "Respite"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Korona z Róż” i “Przystań”
109. [Mechanika wydarzeń wyboru [Choice_EGO901019] — tekst] 전투 승리 시, E.G.O 기프트 "끈적거리는 진액", "생체 맹독 바이알" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901019].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Sticky Muck" & "Bio-venom Vial"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Lepka Maź” i “Fiolka Biotoksyny”
110. [Mechanika wydarzeń wyboru [Choice_EGO901020] — tekst] 전투 승리 시, E.G.O 기프트 "흰 목화", "옭아맨 타래" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901020].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "White Gossypium" & "Tangled Bundle"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Biała Bawełna” i “Splątany Motek”
111. [Mechanika wydarzeń wyboru [Choice_EGO901021] — tekst] 전투 승리 시, E.G.O 기프트 "쪽빛 지포라이터", "순찰용 손전등" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901021].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Blue Zippo Lighter" & "Patrolling Flashlight"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Indygowa Zapalniczka Zippo” i “Latarka Patrolowa”
112. [Mechanika wydarzeń wyboru [Choice_EGO901024] — tekst] 전투 승리 시, E.G.O 기프트 "녹아내린 눈알", "극독성 외피" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901024].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Melted Eyeball" & "Venomous Skin"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Roztopiona Gałka Oczna” i “Skrajnie Jadowita Powłoka”
113. [Mechanika wydarzeń wyboru [Choice_EGO901031] — tekst] 전투 승리 시, E.G.O 기프트 "닉시 다이버전스", "톱니바퀴 태엽" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901031].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Nixie Divergence" & "Clockwork Spring"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Nixie Divergence” i “Zębata Sprężyna”
114. [Mechanika wydarzeń wyboru [Choice_EGO901033] — tekst] 전투 승리 시, E.G.O 기프트 "근무용 통상 배터리", "제한 풀린 제세동기" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901033].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Standard-duty Battery" & "Uncapped Defibrilator"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Służbowa Bateria Standardowa” i “Defibrylator bez Ograniczników”
115. [Mechanika wydarzeń wyboru [Choice_EGO901034] — tekst] 전투 승리 시, E.G.O 기프트 "일점타격논리회로", "무정전 전원장치" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901034].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Pinpoint Logic Circuit" & "UPS System"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Obwód Logiczny Punktowego Uderzenia” i “Zasilacz Bezprzerwowy”
116. [Mechanika wydarzeń wyboru [Choice_EGO901056] — tekst] 전투 승리 시, E.G.O 기프트 "네잎클로버", "녹빛 겉날개" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901056].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Four-leaf Clover" & "Emerald Elytra"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Czterolistna Koniczyna” i “Zielone Pokrywy Skrzydeł”
117. [Mechanika wydarzeń wyboru [Choice_EGO901059] — tekst] 전투 승리 시, E.G.O 기프트 "한겨울 밤의 악몽", "고목 함정" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901059].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Midwinter Nightmare" & "Eldtree Snare"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Koszmar Nocy Zimowej” i “Sidła Starodrzewu”
118. [Mechanika wydarzeń wyboru [Choice_EGO901073] — tekst] 전투 승리 시, E.G.O 기프트 "엔도르핀 키트", "형광색 램프" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901073].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Endorphin Kit" & "Fluorescent Lamp"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Zestaw Endorfinowy” i “Fluorescencyjna Lampa”
119. [Mechanika wydarzeń wyboru [Choice_EGO971029] — tekst] 전투 승리 시, E.G.O 기프트 "E식 차원 단검", "휴대용 역장 배터리" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO971029].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "E-Type Dimensional Dagger" & "Portable Barrier Battery"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Sztylet Wymiarowy Typu E” i “Przenośna Bateria Pola Siłowego”
120. [Mechanika wydarzeń wyboru [GetImmediateConfirmedEgogifts] — tekst] <color=#ebcaa2>E.G.O 기프트 {reward} 획득!</color>
   źródło: ChoiceEventEffect.json :: dataList[id=GetImmediateConfirmedEgogifts].content
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
121. [Mechanika wydarzeń wyboru [Choice_EGO901101] — tekst] 전투 승리 시, E.G.O 기프트 "미니어처 전봇대" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901101].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gifts "Miniature Telepole"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Miniaturowy Słup Elektryczny”
122. [Mechanika wydarzeń wyboru [Choice_EGO901104] — tekst] 전투 승리 시, E.G.O 기프트 "찢어진 피주머니" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901104].content
   limit: do 120 znaków
   EN: Win the battle to earn the E.G.O Gift "Ruptured Blood Sac"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Rozdarty Bukłak Krwi”
123. [Mechanika wydarzeń wyboru [Choice_EGO971054] — tekst] 전투 승리 시, E.G.O 기프트 "찰랑이는 연료통" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO971054].content
   limit: do 120 znaków
   EN: Win the battle to gain E.G.O Gift "Swishing Fuel Tank"
   PL: Po zwycięstwie w walce otrzymujesz E.G.O Gift “Chlupoczący Kanister”
124. [Mechanika wydarzeń wyboru [LoseMpOnlyUntilMin] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#fe4b48>정신력 최소치로</color> <color=#ebcaa2>감소</color>
   źródło: ChoiceEventEffect.json :: dataList[id=LoseMpOnlyUntilMin].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#fe4b48>
   EN: <color=#ebcaa2>Reduce</color> <color=#fe4b48>SP to minimum value for</color> <color=#ebcaa2>{conditions}{targets}</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#fe4b48>Poczytalność</color> <color=#ebcaa2>do minimum</color>
125. [Mechanika wydarzeń wyboru [ReviveOutOfBattleAndRecoverHpAll] — tekst] 사망한 수감자 부활 및 모든 수감자 <color=#00ff9c>체력 최대로</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=ReviveOutOfBattleAndRecoverHpAll].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#00ff9c>, </color>, <color=#ebcaa2>
   EN: Revive all dead Sinners and <color=#ebcaa2>heal</color> any surviving Sinners <color=#00ff9c>to max HP</color>
   PL: Polegli Grzesznicy wracają do życia, a wszyscy <color=#ebcaa2>odzyskują</color> <color=#00ff9c>pełne HP</color>
126. [Mechanika wydarzeń wyboru [RecoverRatioHpOnly] — tekst] <color=#ebcaa2>{conditions}{targets}</color> <color=#00ff9c>최대 체력의 {amount}%만큼 체력</color> <color=#ebcaa2>회복</color>
   źródło: ChoiceEventEffect.json :: dataList[id=RecoverRatioHpOnly].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#00ff9c>
   EN: <color=#ebcaa2>{targets} {conditions}</color> <color=#ebcaa2>healed for</color> <color=#00ff9c>{amount}% of max HP.</color>
   PL: <color=#ebcaa2>{targets} {conditions}:</color> <color=#ebcaa2>leczenie</color> <color=#00ff9c>{amount}% maks. HP</color>

## Mechanika wydarzeń wyboru: ChoiceEventKeyword
- plik gry: `ChoiceEventKeyword.json`

127. [Mechanika wydarzeń wyboru [EGO_GIFT] — tekst] E.G.O 기프트
   źródło: ChoiceEventKeyword.json :: dataList[id=EGO_GIFT].content
   limit: do 120 znaków
   EN: E.G.O Gift
   PL: E.G.O Gift
128. [Mechanika wydarzeń wyboru [OnStageStart] — tekst] 스테이지 진입 시
   źródło: ChoiceEventKeyword.json :: dataList[id=OnStageStart].content
   limit: do 120 znaków
   EN: Upon Stage Entry
   PL: przy wejściu na etap
129. [Mechanika wydarzeń wyboru [IncludeSkillAttribute] — tekst] [ATTRIBUTES] 속성 공격 스킬을 보유한
   źródło: ChoiceEventKeyword.json :: dataList[id=IncludeSkillAttribute].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ATTRIBUTES]
   EN: with the [ATTRIBUTES] Sin Affinity Attack Skill
   PL: z umiejętnością ataku typu [ATTRIBUTES]
130. [Mechanika wydarzeń wyboru [NotIncludeSkillAttribute] — tekst] [ATTRIBUTES] 속성 공격 스킬을 보유하지 않은
   źródło: ChoiceEventKeyword.json :: dataList[id=NotIncludeSkillAttribute].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [ATTRIBUTES]
   EN: without the [ATTRIBUTES] Sin Affinity Attack Skill
   PL: bez umiejętności ataku typu [ATTRIBUTES]
131. [Mechanika wydarzeń wyboru [NextBattle] — tekst] 다음 전투에 참여하는
   źródło: ChoiceEventKeyword.json :: dataList[id=NextBattle].content
   limit: do 120 znaków
   EN: participating in the next battle
   PL: w składzie na następną walkę
132. [Mechanika wydarzeń wyboru [LowestMp] — tekst] 가장 정신력이 낮은
   źródło: ChoiceEventKeyword.json :: dataList[id=LowestMp].content
   limit: do 120 znaków
   EN: with the lowest SP
   PL: z najniższą Poczytalnością
133. [Mechanika wydarzeń wyboru [FAILURE] — tekst] 판정에 실패한
   źródło: ChoiceEventKeyword.json :: dataList[id=FAILURE].content
   limit: do 120 znaków
   EN: that failed the Check
   PL: po nieudanym teście
134. [Mechanika wydarzeń wyboru [SUCCESS] — tekst] 판정에 성공한
   źródło: ChoiceEventKeyword.json :: dataList[id=SUCCESS].content
   limit: do 120 znaków
   EN: that passed the Check
   PL: po udanym teście
135. [Mechanika wydarzeń wyboru [ADD] — tekst] 더하기
   źródło: ChoiceEventKeyword.json :: dataList[id=ADD].content
   limit: do 120 znaków
   EN: Add
   PL: Dodaj
136. [Mechanika wydarzeń wyboru [SUB] — tekst] 빼기
   źródło: ChoiceEventKeyword.json :: dataList[id=SUB].content
   limit: do 120 znaków
   EN: Subtract
   PL: Odejmij
137. [Mechanika wydarzeń wyboru [85560101CRIMSON] — tekst] 붉은
   źródło: ChoiceEventKeyword.json :: dataList[id=85560101CRIMSON].content
   limit: do 120 znaków
   EN: Crimson
   PL: Czerwień
138. [Mechanika wydarzeń wyboru [85560101SCARLET] — tekst] 주홍
   źródło: ChoiceEventKeyword.json :: dataList[id=85560101SCARLET].content
   limit: do 120 znaków
   EN: Scarlet
   PL: Cynober
139. [Mechanika wydarzeń wyboru [85560101AMBER] — tekst] 노란
   źródło: ChoiceEventKeyword.json :: dataList[id=85560101AMBER].content
   limit: do 120 znaków
   EN: Amber
   PL: Żółć
140. [Mechanika wydarzeń wyboru [85560101SHAMROCK] — tekst] 푸른
   źródło: ChoiceEventKeyword.json :: dataList[id=85560101SHAMROCK].content
   limit: do 120 znaków
   EN: Shamrock
   PL: Zieleń
141. [Mechanika wydarzeń wyboru [85560101AZURE] — tekst] 새파란
   źródło: ChoiceEventKeyword.json :: dataList[id=85560101AZURE].content
   limit: do 120 znaków
   EN: Azure
   PL: Błękit
142. [Mechanika wydarzeń wyboru [85560101INDIGO] — tekst] 쪽빛
   źródło: ChoiceEventKeyword.json :: dataList[id=85560101INDIGO].content
   limit: do 120 znaków
   EN: Indigo?
   PL: Indygo
143. [Mechanika wydarzeń wyboru [85560101VIOLET] — tekst] 보랏빛
   źródło: ChoiceEventKeyword.json :: dataList[id=85560101VIOLET].content
   limit: do 120 znaków
   EN: Violet
   PL: Fiolet

## Mechanika wydarzeń wyboru: ChoiceEventTarget
- plik gry: `ChoiceEventTarget.json`

144. [Mechanika wydarzeń wyboru [Ally] — tekst] 아군
   źródło: ChoiceEventTarget.json :: dataList[id=Ally].content
   limit: do 120 znaków
   EN: Friendly Units
   PL: Sojusznicy
145. [Mechanika wydarzeń wyboru [RandomAlly] — tekst] 무작위 아군
   źródło: ChoiceEventTarget.json :: dataList[id=RandomAlly].content
   limit: do 120 znaków
   EN: Random Friendly Units
   PL: Losowy sojusznik
146. [Mechanika wydarzeń wyboru [EveryAlly] — tekst] 모든 아군
   źródło: ChoiceEventTarget.json :: dataList[id=EveryAlly].content
   limit: do 120 znaków
   EN: All Allies
   PL: Wszyscy sojusznicy
147. [Mechanika wydarzeń wyboru [EveryEnemy] — tekst] 모든 적군
   źródło: ChoiceEventTarget.json :: dataList[id=EveryEnemy].content
   limit: do 120 znaków
   EN: All Enemies
   PL: Wszyscy wrogowie
148. [Mechanika wydarzeń wyboru [ChosenPersonality] — tekst] 선택한 인격
   źródło: ChoiceEventTarget.json :: dataList[id=ChosenPersonality].content
   limit: do 120 znaków
   EN: The Selected Identity
   PL: Wybrana Tożsamość
149. [Mechanika wydarzeń wyboru [HighestHpAlly] — tekst] 체력이 높은 아군
   źródło: ChoiceEventTarget.json :: dataList[id=HighestHpAlly].content
   limit: do 120 znaków
   EN: Friendly Units with the most HP
   PL: Sojusznicy z najwyższym HP
150. [Mechanika wydarzeń wyboru [LowestHpAlly] — tekst] 체력이 낮은 아군
   źródło: ChoiceEventTarget.json :: dataList[id=LowestHpAlly].content
   limit: do 120 znaków
   EN: Friendly Units with the least HP
   PL: Sojusznicy z najniższym HP
151. [Mechanika wydarzeń wyboru [HighestMpAlly] — tekst] 정신력이 높은 아군
   źródło: ChoiceEventTarget.json :: dataList[id=HighestMpAlly].content
   limit: do 120 znaków
   EN: Friendly Units with the highest SP
   PL: Sojusznicy z najwyższą Poczytalnością
152. [Mechanika wydarzeń wyboru [LowestMpAlly] — tekst] 정신력이 낮은 아군
   źródło: ChoiceEventTarget.json :: dataList[id=LowestMpAlly].content
   limit: do 120 znaków
   EN: Friendly Units with the lowest SP
   PL: Sojusznicy z najniższą Poczytalnością
153. [Mechanika wydarzeń wyboru [NotFullHpAlly] — tekst] 최대 체력이 아닌 아군
   źródło: ChoiceEventTarget.json :: dataList[id=NotFullHpAlly].content
   limit: do 120 znaków
   EN: Friendly Units whose HP is not full
   PL: Sojusznicy bez pełnego HP
154. [Mechanika wydarzeń wyboru [NotAffectedAlly] — tekst] 이전 효과들의 영향을 받지 않은 아군
   źródło: ChoiceEventTarget.json :: dataList[id=NotAffectedAlly].content
   limit: do 120 znaków
   EN: Allies unaffected by previous effects
   PL: Sojusznicy nieobjęci poprzednimi efektami
155. [Mechanika wydarzeń wyboru [LowestHpRatioAlly] — tekst] 현재 체력 비율이 가장 낮은 아군
   źródło: ChoiceEventTarget.json :: dataList[id=LowestHpRatioAlly].content
   limit: do 120 znaków
   EN: Ally with the lowest HP percentage
   PL: Sojusznik z najniższym procentem HP
156. [Mechanika wydarzeń wyboru [Every] — tekst] 모든
   źródło: ChoiceEventTarget.json :: dataList[id=Every].content
   limit: do 120 znaków
   EN: All
   PL: Wszyscy

## Mechanika wydarzeń wyboru: ChoiceEventUI
- plik gry: `ChoiceEventUI.json`

157. [Mechanika wydarzeń wyboru [event_judgement_above] — tekst] <color=#f8c200>유리</color> 판정
   źródło: ChoiceEventUI.json :: dataList[id=event_judgement_above].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>
   EN: <color=#f8c200>Advantage</color>
   PL: Test z <color=#f8c200>ułatwieniem</color>
158. [Mechanika wydarzeń wyboru [event_judgement_below] — tekst] <color=#e30000>불리</color> 판정
   źródło: ChoiceEventUI.json :: dataList[id=event_judgement_below].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#e30000>, </color>
   EN: <color=#e30000>Disadvantage</color>
   PL: Test z <color=#e30000>utrudnieniem</color>
159. [Mechanika wydarzeń wyboru [event_select_personality_to_proceed_judgement] — tekst] 판정을 진행할 인격을 선택하세요.
   źródło: ChoiceEventUI.json :: dataList[id=event_select_personality_to_proceed_judgement].content
   limit: do 120 znaków
   EN: Choose an Identity to perform the check with:
   PL: Wybierz Tożsamość, która przeprowadzi test.
160. [Mechanika wydarzeń wyboru [event_expected_success_rate_format] — tekst] 예상 확률 : {0}
   źródło: ChoiceEventUI.json :: dataList[id=event_expected_success_rate_format].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Predicted Odds: {0}
   PL: Przewidywana szansa: {0}
161. [Mechanika wydarzeń wyboru [all_attribute] — tekst] 모든 속성
   źródło: ChoiceEventUI.json :: dataList[id=all_attribute].content
   limit: do 120 znaków
   EN: All Affinities
   PL: Wszystkie typy

## Spotkanie z Anomalią [810001]: Skin Prophet (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

162. [Wydarzenie Anomalii [810001] — tytuł] 살갗 예언자
   źródło: AbEvents-a1c5p3.json :: dataList[id=810001].title
   limit: do 40 znaków
   EN: Skin Prophet
   PL: Prorok ze Skóry
163. [Wydarzenie Anomalii [810001] — wstęp] 끝 모를 글을 써내려 가고 있어.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810001].prevDesc
   limit: do 120 znaków
   EN: The prophet records endlessly.
   PL: Pisze i pisze, a końca nie widać.
164. [Wydarzenie Anomalii [810001] — opis wydarzenia] 타오르는 깃털로 써내려가는 그 글의 끝은 분명 없을 거야.\n\n하지만 쓸 수 밖에 없지.\n\n끝없이 새로운 미래가 넘쳐나고 있으니까.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810001].eventDesc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The records, inscribed with that burning quill, are endless.\n\nYet the prophet must write.\n\nBecause the future is also endless.
   PL: Tekst spisywany płonącym piórem z pewnością nie ma końca.\n\nA jednak musi pisać.\n\nBo wciąż wylewają się nowe, nieskończone przyszłości.
165. [Wydarzenie Anomalii [810001] — pytanie / działanie] 어떤 수감자가 그 글을 읽어내릴까?
   źródło: AbEvents-a1c5p3.json :: dataList[id=810001].behaveDesc
   limit: do 120 znaków
   EN: Who will read the records?
   PL: Który Grzesznik odczyta te zapiski?
166. [Wydarzenie Anomalii [810001] — wariant 1 — wynik — sukces] [{0}] 수감자가 타오르는 불꽃을 잠재우고 글귀를 들여다 봤어.\n\n@#$!@%!!@%!@%!@%\n\n그 뜻은 한 톨도 해석할 수 없었지만, 곧 그럴 필요가 없었다는 것을 느꼈지.\n\n[{0}] 수감자는, 마치 흘러 들어오는 듯한 감각으로 그 글을 받아들였어.\n\n머리 속이 강하게 죄여오는 기분이 들었지만, 무기를 쥔 손에 힘이 넘치는 기분도 들었지.\n\n문득, 고개를 들어보니 그것의 머리 중 하나가 수감자를 노려보고 있었어.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810001].successDesc[#0]
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] snuffed the burning flames and looked into the records.\n\n@#$!@%!!@%!@%!@%\n\nThe Sinner could not understand a single word of it... but soon realized that reading it was unnecessary.\n\n[{0}] merely accepted the records as they naturally came to them.\n\nThe Sinner felt as though something was constricting around their head, but... their weapon arm felt empowered.\n\n... One of its heads was glaring in their direction.
   PL: Grzesznik {0} gasi buzujące płomienie i wpatruje się w pismo.\n\n@#$!@%!!@%!@%!@%\n\nNie da się rozszyfrować ani okruszyny sensu, ale wkrótce staje się jasne, że wcale nie trzeba.\n\nGrzesznik {0} przyjmuje te słowa tak, jakby same w niego wpływały.\n\nGłowę ściska coś z całej siły, ale dłoń zaciśnięta na broni wzbiera mocą.\n\nGdy nagle podnosi wzrok, jedna z głów tamtego czegoś mierzy Grzesznika spojrzeniem.
167. [Wydarzenie Anomalii [810001] — wariant 1 — wynik — porażka] 불꽃을 전부 잠재울 수는 없었던 걸까.\n\n어정쩡한 분위기 속에서, [{0}] 수감자가 글귀를 들여다 보았어.\n\n@#$!@%!!@%!@%!@%\n\n부정하고 두려운 감각이 수감자의 온몸을 타고 올라왔지.\n\n반사적으로 뒷걸음을 치는 것도, 너무 당연한 일인 것 같아.\n\n손사래를 쳤던 것이 잘못되었던 것일까.\n\n글귀가 가득 들어가 있는 예언의 책이 바닥에 굴러 떨어졌어.\n\n그 책은 모두에게 보란 듯 펼쳐진 채 땅에 자리했고…\n\n수감자들은 모두 그 글귀에 형언 할 수 없는 충격을 얻은 것만 같아.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810001].failureDesc[#0]
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Not all of its flames could be snuffed out.\n\n[{0}] awkwardly looked into the records.\n\n@#$!@%!!@%!@%!@%\n\nAn impure, terrifying sensation climbed the Sinner's body.\n\nThe Sinner could not help but stumble a few steps back.\n\nIn doing so, [{0}] instinctively raised their hands...\n\n... and dropped the book of Prophecy, full of writing, on the ground.\n\nThe book dropped with its contents visible for all Sinners to see...\n\nStriking all those who gazed upon it with an ineffable terror.
   PL: Może nie udało się zgasić wszystkich płomieni?\n\nW niezręcznej atmosferze Grzesznik {0} wpatruje się w pismo.\n\n@#$!@%!!@%!@%!@%\n\nPo całym ciele pełznie w górę nieczyste, przerażające wrażenie.\n\nCofnąć się odruchowo to chyba najnaturalniejsza rzecz pod słońcem.\n\nMoże błędem było to machnięcie ręką?\n\nKsięga proroctw, zapisana od deski do deski, spada na ziemię.\n\nLeży otwarta, jakby na pokaz dla wszystkich…\n\na wszyscy Grzesznicy przeżywają na widok tych słów wstrząs nie do opisania.
168. [Dziennik wyniku [810001_skinPredector_success_1_1] — tekst] {0} <color=#fe4b48>정신력 {1} 소모</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810001_skinPredector_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#fe4b48>, </color>, {0}, {1}
   EN: {0} <color=#fe4b48>loses {1} SP</color>
   PL: {0}: <color=#fe4b48>Poczytalność -{1}</color>
169. [Dziennik wyniku [810001_skinPredector_success_1_2] — tekst] 스테이지 동안 {0} %{1} {2}/% 얻음.
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810001_skinPredector_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0} gains %{2} {1}/% for the encounter.
   PL: Na czas etapu {0} otrzymuje %{1} {2}/%.
170. [Dziennik wyniku [810001_skinPredector_success_1_3] — tekst] 스테이지 동안 {0} %{1} {2}/%, %{3} {4}/% 얻음.
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810001_skinPredector_success_1_3].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}
   EN: {0} gains %{2} {1}/% and %{4} {3}/% for the encounter.
   PL: Na czas etapu {0} otrzymuje %{1} {2}/% i %{3} {4}/%.
171. [Dziennik wyniku [810001_skinPredector_success_1_4] — tekst] 체력이 가장 많은 {0} 중 하나의 <color=#ebcaa2>체력을 1로 만듦</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810001_skinPredector_success_1_4].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}
   EN: Reduces the HP of {0} with <color=#ebcaa2>the most HP to 1</color>
   PL: {0} z najwyższym HP (jeden cel): <color=#ebcaa2>HP spada do 1</color>
172. [Dziennik wyniku [810001_skinPredector_failure_1_1] — tekst] 스테이지 동안 {0} %{1} {2}/%, %{3} {4}/% 얻음.
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810001_skinPredector_failure_1_1].content
   (powtórzenie elementu 170 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
173. [Dziennik wyniku [810001_skinPredector_failure_1_2] — tekst] 모든 인격이 %{0} {1}/%, %{2} {3}/% 얻음.
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810001_skinPredector_failure_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}
   EN: All Identities gain %{1} {0}/% and %{3} {2}/%.
   PL: Wszystkie Tożsamości otrzymują %{0} {1}/% i %{2} {3}/%.

## Spotkanie z Anomalią [810101]: Ambling Pearl (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

174. [Wydarzenie Anomalii [810101] — tytuł] 걷는 진주
   źródło: AbEvents-a1c5p3.json :: dataList[id=810101].title
   limit: do 40 znaków
   EN: Ambling Pearl
   PL: Wędrowna Perła
175. [Wydarzenie Anomalii [810101] — wstęp] 저 끓는 듯한 오물 속에 빛나는 것은 대체 뭘까?
   źródło: AbEvents-a1c5p3.json :: dataList[id=810101].prevDesc
   limit: do 120 znaków
   EN: What is that twinkling thing in that effervescent filth?
   PL: Co tak lśni w tym bulgoczącym plugastwie?
176. [Wydarzenie Anomalii [810101] — opis wydarzenia] 자세히 들여다보았더니, 그건 어떤 보석과도 같은 물건 인 것 같아.\n\n그건 오랜 시간 동안의 기다림 끝에…\n\n저것이 움직일 때 마다 토해내고 다시 들어차는 오물 속에서 마침내 탄생한 것이겠지.\n\n그렇다면 그 보석을 앗아간다면, 존재 의의를 잃고 무너질 지도 모르겠어.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810101].eventDesc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Looking closely at it... it appears to be a gem of sorts.\n\nBorn after a long, long time of waiting...\n\nBorn in the ebb and flow of the filth that fills and leaves that thing with its every movement.\n\nTaking its gem would be equivalent to taking its reason for existence away. It may fall apart without it.
   PL: Gdy się przyjrzeć, wygląda to na coś w rodzaju klejnotu.\n\nPo długim, długim czekaniu…\n\nnarodził się wreszcie w plugastwie, które to coś przy każdym ruchu wypluwa i na nowo w siebie wciąga.\n\nA jeśli ten klejnot mu odebrać, może straci sens istnienia i się rozpadnie.
177. [Wydarzenie Anomalii [810101] — pytanie / działanie] 어떤 수감자가 저것의 의미를 앗아갈까?
   źródło: AbEvents-a1c5p3.json :: dataList[id=810101].behaveDesc
   limit: do 120 znaków
   EN: Who will take its meaning away?
   PL: Który Grzesznik odbierze temu czemuś sens?
178. [Wydarzenie Anomalii [810101] — wariant 1 — wynik — sukces] [{0}] 수감자가 하얀 빛을 향해 손을 뻗었어.\n\n손을 타고 올라오는 끈덕진 녹색 오물, 타오르는 작열감, 꿈지럭 거리는 유충들에 수감자의 몸과 마음이 불안정해 가고 있어.\n\n하지만 그 끔찍한 상황에서도, [{0}] 수감자는 보석을 빼앗아 집어 올렸어.\n\n!!!\n\n알아들을 수 없는 괴성이 짧게 울려 퍼졌어.\n\n그것이 금방 새로운 물건을 제 입속에 만들어 내긴 했지만…\n\n그건 분명히, 방금 전의 것과는 다른 것일 거야.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810101].successDesc[#0]
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] reaches toward the twinkling light.\n\nThe green slime... the acidic, burning sensation... the writhing larva... all of it unnerves the Sinner.\n\nBut despite all that, [{0}] prevails, claiming the gem with their hand.\n\n!!!\n\nAn incomprehensible roar echoes.\n\nIt quickly regenerated something new in its maws...\n\nBut it won't be the same.
   PL: Grzesznik {0} wyciąga rękę ku białemu blaskowi.\n\nLepkie zielone plugastwo pełznie po ręce, pali żar, wiercą się larwy, a ciało i umysł Grzesznika coraz bardziej tracą równowagę.\n\nA jednak nawet w tak okropnym położeniu Grzesznik {0} wyrywa klejnot i unosi go w górę.\n\n!!!\n\nRozlega się krótki, niezrozumiały ryk.\n\nTo coś szybko wytwarza w paszczy nowy przedmiot, ale…\n\nna pewno nie jest już tym samym, co przed chwilą.
179. [Wydarzenie Anomalii [810101] — wariant 1 — wynik — porażka] [{0}] 수감자가 하얀 빛을 향해 손을 뻗었어.\n\n손을 타고 올라오는 끈덕진 녹색 오물, 타오르는 작열감, 꿈지럭 거리는 유충들에 수감자의 몸과 마음이 불안정해 가고 있어.\n\n…그런 끔찍한 상황에서 무언가를 찾는다는 건 결코 쉬운 일은 아닐 거야.\n\n[{0}] 수감자도 그랬어.\n\n인내에는 어느 순간 한계점이 있었고, 결국 아무런 성과 없이 손을 다시 뽑아야만 했지.\n\n저것이나, [{0}] 수감자나. 상처 밖에 남지 않았을 거야.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810101].failureDesc[#0]
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] reaches toward the twinkling light.\n\nThe green slime... the acidic, burning sensation... the writhing larva... all of it unnerves the Sinner.\n\n... It is no easy task, rummaging through all that in search of that light.\n\n[{0}] could not stand it anymore.\n\nPatience and perseverence does not last forever. The Sinner had to free their hand from its maws.\n\nThis experience left nothing but wounds for both [{0}] and the thing.
   PL: Grzesznik {0} wyciąga rękę ku białemu blaskowi.\n\nLepkie zielone plugastwo pełznie po ręce, pali żar, wiercą się larwy, a ciało i umysł Grzesznika coraz bardziej tracą równowagę.\n\n…W takim okropnym położeniu niełatwo czegoś szukać.\n\nGrzesznik {0} też się o tym przekonuje.\n\nCierpliwość w pewnej chwili się kończy i w końcu trzeba cofnąć rękę z niczym.\n\nTamtemu czemuś i Grzesznikowi {0} zostają tylko rany.
180. [Dziennik wyniku [810101_walkingPearl_success_1_1] — tekst] {0} <color=#fe4b48>정신력 {1} 감소</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810101_walkingPearl_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#fe4b48>, </color>, {0}, {1}
   EN: {0} <color=#fe4b48>loses {1} SP</color>
   PL: {0}: <color=#fe4b48>Poczytalność -{1}</color>
181. [Dziennik wyniku [810101_walkingPearl_success_1_2] — tekst] {0} <color=#e30000>체력 {1} 감소</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810101_walkingPearl_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#e30000>, </color>, {0}, {1}
   EN: {0} <color=#e30000>loses {1} HP</color>
   PL: {0}: <color=#e30000>HP -{1}</color>
182. [Dziennik wyniku [810101_walkingPearl_success_1_3] — tekst] {0} %{1} -{2}/%
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810101_walkingPearl_success_1_3].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0} %loses {2} {1}/%
   PL: {0} %{1} -{2}/%
183. [Dziennik wyniku [810101_walkingPearl_failure_1_1] — tekst] {0} <color=#fe4b48>정신력 {1} 소모</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810101_walkingPearl_failure_1_1].content
   (powtórzenie elementu 168 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Dziennik wyniku [810101_walkingPearl_failure_1_2] — tekst] {0} <color=#e30000>체력 {1} 감소</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810101_walkingPearl_failure_1_2].content
   (powtórzenie elementu 181 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [810201]: Dream-Devouring Siltcurrent (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

185. [Wydarzenie Anomalii [810201] — tytuł] 꿈먹는 탁류
   źródło: AbEvents-a1c5p3.json :: dataList[id=810201].title
   limit: do 40 znaków
   EN: Dream-Devouring Siltcurrent
   PL: Mętny Nurt Pożerający Sny
186. [Wydarzenie Anomalii [810201] — wstęp] 일렁이는 파도 가운데에, 무언가가 넘실 거려.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810201].prevDesc
   limit: do 120 znaków
   EN: Something sways in the rolling waves.
   PL: Pośród falujących bałwanów coś się kołysze.
187. [Wydarzenie Anomalii [810201] — opis wydarzenia] 저건 어딘가에서 부터 표류해 온 유실물일까.\n\n어디서부터, 어떻게 흘러들어 이 곳에 박혀있는 것일까.\n\n유실물 스스로도 잊었을 법한 시간이 지났을 테지.\n\n그저, 잃어버렸던 물건을 통해 저 환상체의 공격을 막아낼 수만 있다면.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810201].eventDesc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Where did that flotsam float from?\n\nFrom where, and how did it end up here?\n\nAfter so many years, even that flotsam may no longer recall from whence it came.\n\n... As long as it can be used to stop that Abnormality's attack.
   PL: Czy to coś zagubionego, co przydryfowało tu skądś?\n\nSkąd i jak tu dopłynęło, żeby utknąć w tym miejscu?\n\nMinęło pewnie tyle czasu, że i ono samo już nie pamięta.\n\nGdyby tylko tą zgubą dało się odeprzeć atak tamtej Anomalii.
188. [Wydarzenie Anomalii [810201] — pytanie / działanie] 어떤 수감자가 유실물에게 다가갈 수 있을까?
   źródło: AbEvents-a1c5p3.json :: dataList[id=810201].behaveDesc
   limit: do 120 znaków
   EN: Who will approach the flotsam?
   PL: Który Grzesznik zdoła dopłynąć do zguby?
189. [Wydarzenie Anomalii [810201] — wariant 1 — wynik — sukces] [{0}] 수감자의 헤엄이 마침내 유실물에게 닿았어.\n\n다른 수감자들이 필사적으로 환상체의 시선을 끌어준 덕도 있을지 모르겠네.\n\n[{0}] 수감자는 유실물을 끌어안고 이리저리 힘을 쓰다가, 무기를 한 차례 휘둘러 쳤어.\n\n이제 그 물건에는 날카롭고 뾰족한 모양새가 여기저기에 생겼지.\n\n이 유실물을 향해 무언가가 부딪혀 온다면, 자신의 몸뚱이가 찔려 더 이상 앞으로 나아가지 못하게 될 거야.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810201].successDesc[#0]
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] eventually managed to reach the flotsam.\n\nThis was possible because the other Sinners tried their best to draw the Abnormality's attention.\n\n[{0}] grabbed onto the flotsam, tried to move it out of the way... before slamming their weapon down upon it.\n\nThis ended up leaving several, sharp edges on the flotsam.\n\nIf something were to charge into this flotsam... it would be impaled, unable to progress further.
   PL: Grzesznik {0} wreszcie dopływa do zguby.\n\nMoże pomogło też to, że reszta Grzeszników rozpaczliwie ściągała na siebie wzrok Anomalii.\n\nGrzesznik {0} obejmuje zgubę, szarpie się z nią to tu, to tam, a potem raz wymierza cios bronią.\n\nTeraz tu i ówdzie sterczą z niej ostre szpikulce.\n\nJeśli coś na nią natrze, samo się nadzieje i nie popłynie dalej.
190. [Wydarzenie Anomalii [810201] — wariant 1 — wynik — porażka] [{0}] 수감자의 헤엄이 마침내 유실물에게 닿았어.\n\n다른 수감자들이 필사적으로 환상체의 시선을 끌어준 덕도 있을지 모르겠네.\n\n[{0}] 수감자는 유실물을 끌어안고 이리저리 힘을 쓰다가, 무기를 한차례 휘둘러 쳤어.\n\n…하지만 출렁이는 파도 위에서 무기를 쉽게 다룰 수는 없는 일이었던 거겠지.\n\n그 유실물은 꽤 단단했고, 심지어 무기까지 빗겨 맞아…\n\n크고 둔탁한 소리를 내는 것 밖에 할 수 없었어.\n\n그 소리에 이끌린 환상체가 [{0}] 수감자에게 시선을 돌리고 돌진하기 까진, 그리 긴 시간이 필요하진 않았지.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810201].failureDesc[#0]
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] eventually managed to reach the flotsam.\n\nThis was possible because the other Sinners tried their best to draw the Abnormality's attention.\n\n[{0}] grabbed onto the flotsam, tried to move it out of the way... before slamming their weapon down upon it.\n\nBut it's no easy thing, trying to swing one's weapon in midst of the swaying waters.\n\nEven worse, the flotsam was sturdier than it appeared.\n\nAll that the Sinner managed to do was to make a loud noise.\n\n... Which drew the Abnormality's attention to [{0}]. It did not take long before the Abnormality began charging at [{0}].
   PL: Grzesznik {0} wreszcie dopływa do zguby.\n\nMoże pomogło też to, że reszta Grzeszników rozpaczliwie ściągała na siebie wzrok Anomalii.\n\nGrzesznik {0} obejmuje zgubę, szarpie się z nią to tu, to tam, a potem raz wymierza cios bronią.\n\n…Tyle że na rozkołysanych falach niełatwo władać bronią.\n\nZguba okazuje się twarda, a cios do tego idzie bokiem…\n\ni kończy się tylko głośnym, głuchym łoskotem.\n\nAnomalia, zwabiona tym dźwiękiem, zwraca się ku Grzesznikowi {0} i rzuca się na Grzesznika, nim ktokolwiek zdąży mrugnąć.
191. [Dziennik wyniku [810201_nk_success_1_1] — tekst] {0} 하나의 <color=#e30000>체력 {1} 감소</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810201_nk_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#e30000>, </color>, {0}, {1}
   EN: 1 {0} <color=#e30000>loses {1} HP</color>
   PL: {0} (jeden cel): <color=#e30000>HP -{1}</color>
192. [Dziennik wyniku [810201_nk_success_1_2] — tekst] {0} %{1} {2}/% 얻음.
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810201_nk_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0} gains %{2} {1}/%
   PL: {0} otrzymuje %{1} {2}/%.
193. [Dziennik wyniku [810201_nk_failure_1_1] — tekst] {0} 하나의 <color=#e30000>체력 {1} 감소</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810201_nk_failure_1_1].content
   (powtórzenie elementu 191 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Dziennik wyniku [810201_nk_failure_1_2] — tekst] {0} <color=#e30000>체력 {1} 감소</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810201_nk_failure_1_2].content
   (powtórzenie elementu 181 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [1050101]: Check underneath the ship (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

195. [Wydarzenie Anomalii [1050101] — tytuł] 배 하부 확인하기
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050101].title
   limit: do 40 znaków
   EN: Check underneath the ship
   PL: Sprawdzenie spodu statku
196. [Wydarzenie Anomalii [1050101] — opis wydarzenia] "당연히 그래야죠."\n\n배 아래를 확인하기로 결정하자마자, 강한 충격이 배의 꼬리 부분에서 터져올라왔다.\n\n"인어다! 밑에서부터 올라오려고 하는군…"\n\n"한 명이 나서서 전부 올라오기 전에 저들을 떨쳐내면, 손실을 최소화 할 수 있겠군요."\n\n그 말을 듣자 마자, 두 수감자가 자리에서 일어나 내게 다가왔다.\n\n"제가 가겠습니다, 관리자님!"\n\n"아니, 이럴 땐 제가 가는 게 나아요."\n\n두 수감자는 자기가 더 효과적으로 해결할 수 있다며 으르렁 댄다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050101].eventDesc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Yeah, of course we should."\n\nAs soon as we decided to check underneath the boat, a powerful shock rocked the stern of the boat.\n\n"Mermaids! Hostiles are climbing from the bottom of the ship..."\n\n"We can minimize our losses by having one of us go push them off the ship before they latch on."\n\nAs soon as that was decided, two Sinners jumped from their seats and approached me.\n\n"I will go, Executive Manager!"\n\n"No. I am better suited for this task."\n\nThe two Sinners begin bickering.
   PL: “Oczywiście, że trzeba.”\n\nLedwie postanowiliśmy sprawdzić spód statku, rufą wstrząsnęło potężne uderzenie.\n\n“Syreny! Chcą wejść od spodu…”\n\n“Jeśli ktoś je strąci, zanim wszystkie wejdą na pokład, ograniczymy straty.”\n\nLedwie to padło, dwójka Grzeszników zerwała się z miejsc i podeszła do mnie.\n\n“Ja pójdę, Kierowniku!”\n\n“Nie, w takiej chwili lepiej sprawdzę się ja.”\n\nWarczą na siebie nawzajem, przekonując, że to właśnie oni załatwią sprawę skuteczniej.
197. [Wydarzenie Anomalii [1050101] — pytanie / działanie] …무슨 일이 일어날지 모르니, 두려움이 더 적은 수감자가 가는게 좋겠지.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050101].behaveDesc
   limit: do 120 znaków
   EN: ... We don't know what'll happen down there. Let's choose someone fearless.
   PL: …Nie wiadomo, co się stanie, więc lepiej posłać kogoś, kto mniej się boi.
198. [Wydarzenie Anomalii [1050101] — wariant 1 — wynik — sukces] [{0}] 수감자가 물 아래에서 올라오려는 인어를 힘겹게 쳐냈다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050101].successDesc[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: [{0}] struck at a Mermaid crawling up from the waters.
   PL: Grzesznik {0} z trudem strąca syrenę, która próbuje wydostać się spod wody.
199. [Wydarzenie Anomalii [1050101] — wariant 2 — wynik — sukces] [{0}] 수감자는 내 대답을 듣자마자 쏜살같이 뛰쳐나가더니, 이제 막 배 안으로 넘어 들어오려는 인어의 머리통을 박살내버렸다.\n\n"이런 인어 따위에 시간 낭비를 하고 있을 순 없죠."\n\n그렇게 말하는 수감자의 뒤로, 무언가 익숙한 모양의 조각이 떨어져 나왔다.\n\n"……."\n\n그건 파일럿을 구출했을 때도 보았던 LCCB의 사원증 이었다.\n\n…마음이 좋지 않지만 계속 나아가야겠지.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050101].successDesc[#1]
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: As soon as I chose [{0}] for the task, the Sinner ran and smashed the Mermaid's head in.\n\n"We can't let these Mermaids waste any more of our time."\n\nThe impact of the strike caused something to fall from the Mermaid.\n\n"……."\n\nThat's an LCCB employee badge... just like the one Pilot was wearing.\n\nThis is awful. ...But we have to keep moving.
   PL: Ledwie słyszy moją odpowiedź, Grzesznik {0} wypada jak strzała i rozbija łeb syreny, która właśnie przełazi przez burtę.\n\n“Nie możemy marnować czasu na takie syreny.”\n\nZa plecami Grzesznika odpada coś o dziwnie znajomym kształcie.\n\n“…”\n\nTo identyfikator pracowniczy LCCB, taki sam, jaki widzieliśmy, ratując Pilota.\n\n…Ciężko na sercu, ale trzeba płynąć dalej.
200. [Wydarzenie Anomalii [1050101] — wariant 1 — wynik — porażka] [{0}] 수감자가 물 아래에서 올라오려는 인어와 눈이 마주쳤다.\n\n"……."\n\n아니면 눈이 아닌 다른 무언가를 보고 마음이 흔들렸다던가.\n\n"뭐하고 서 있는 거야?!"\n\n"저것들이 이제 무더기로 올라와요!"\n\n…우선 올라온 인어들을 상대해야 할 것 같다.\n\n이유는 나중에 찾을 수 있겠지.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050101].failureDesc[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] froze upon seeing the Mermaid crawling up the side of our ship.\n\n"……."\n\nSomething on that Mermaid must've caused them to hesitate.\n\n"What the hell are you doing?!"\n\n"They're climbing onto our ship!"\n\n…We have to fight off the mermaids first.\n\nWe'll ask them what happened later.
   PL: Grzesznik {0} spotyka się wzrokiem z syreną wyłażącą spod wody.\n\n“…”\n\nA może to nie oczy, tylko coś innego wytrąciło Grzesznika z równowagi.\n\n“Czemu tak stoisz?!”\n\n“Teraz włażą całą chmarą!”\n\n…Najpierw trzeba się rozprawić z syrenami, które wdrapały się na pokład.\n\nPowody wyjaśnimy później.

## Spotkanie z Anomalią [10502]: Left or Right (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

201. [Wydarzenie Anomalii [10502] — tytuł] 우회전과 좌회전
   źródło: AbEvents-a1c5p3.json :: dataList[id=10502].title
   limit: do 40 znaków
   EN: Left or Right
   PL: Skręt w prawo i w lewo
202. [Wydarzenie Anomalii [10502] — opis wydarzenia] 좁은 수로 안으로 들어온 것 같다.\n\n"…관리자님."\n\n수면 아래에는 인어들이 보인다.\n\n벽에 붙어있는 인어도 우리를 노려보고 있다.\n\n"험해, 이곳. 운전, 방향 잡기. 힘들어, 동시에는."\n\n누군가가 배의 항해를 돕기 위해 나아갈 길을 골라줘야 할 것 같다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=10502].eventDesc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We entered a narrow waterway of sorts.\n\n"... Executive Manager."\n\nI see Mermaids swimming under the ship.\n\nMermaids latched onto the walls are glaring at us as well.\n\n"This place, hard to steer. Steer and keep track of directions, hard to do at once."\n\nSomeone'll have to keep track of the directions.
   PL: Chyba wpłynęliśmy do wąskiego kanału.\n\n“…Kierowniku.”\n\nPod powierzchnią widać syreny.\n\nSyreny przyczepione do ścian też nas obserwują.\n\n“Trudno, tutaj. Sterować, kurs wyznaczać. Ciężko, naraz.”\n\nKtoś musi wskazywać drogę, żeby pomóc w nawigacji.
203. [Wydarzenie Anomalii [10502] — pytanie / działanie] 어떤 수감자가 적합할까.
   źródło: AbEvents-a1c5p3.json :: dataList[id=10502].behaveDesc
   limit: do 120 znaków
   EN: Who should keep track of the directions?
   PL: Który Grzesznik się do tego nada?
204. [Wydarzenie Anomalii [10502] — wariant 1 — wynik — sukces] "왼쪽!"\n\n"…세 갈래길? 아, 2시 방향이 비었다!"\n\n[{0}] 수감자가 명확하게 방향을 알려준 덕에, 우리는 빠른 속도로 수로를 지나고 있었다.\n\n"…이것들, 끝이 없이 달려드는구만."\n\n하지만 인어들은 계속 기어나오고, 수로의 끝은 아직 보이지 않는다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=10502].successDesc[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Left!"\n\n"... The road splits to three? Wait, look! Opening at 2 O' clock!"\n\nThanks to [{0}]'s quick and clear directions, we were making quick work of the waterways.\n\n"... There's no end to them, huh?"\n\nBut the horde of Mermaids attacking our ship doesn't seem any smaller than it did when we first entered.
   PL: “W lewo!”\n\n“…Rozwidlenie na trzy? Ach, na drugiej jest czysto!”\n\nDzięki jasnym wskazówkom Grzesznika {0} pędzimy przez kanał.\n\n“…Ale się pchają, cholerstwa, końca nie widać.”\n\nSyreny jednak wciąż wyłażą, a końca kanału nadal nie widać.
205. [Wydarzenie Anomalii [10502] — wariant 2 — wynik — sukces] "왼쪽!"\n\n"…세 갈래길? 아, 2시 방향이 비었다!"\n\n[{0}] 수감자가 명확하게 방향을 알려준 덕에, 우리는 빠른 속도로 수로를 지나고 있었다.\n\n"…오랜만이네, 이러는 것도."\n\n"잦았어. 스타벅, 키 붙잡고. 너와 나, 소리 지르고…"\n\n"그랬지…"\n\n"…이것들, 끝이 없이 달려드는구만."\n\n하지만 인어들은 계속 기어나오고, 수로의 끝은 아직 보이지 않는다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=10502].successDesc[#1]
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Left!"\n\n"... The road splits to three? Wait, look! Opening at 2 O' clock!"\n\nThanks to [{0}]'s quick and clear directions, we were making quick work of the waterways.\n\n"... Been a while, since we've done something like this together."\n\n"Yes. Remember? Starbuck, on helm. You, me, shouting at Starbuck..."\n\n"Yeah..."\n\n"... Man, there's no end to them."\n\nBut the horde of Mermaids attacking our ship doesn't seem any smaller than it did when we first entered.
   PL: “W lewo!”\n\n“…Rozwidlenie na trzy? Ach, na drugiej jest czysto!”\n\nDzięki jasnym wskazówkom Grzesznika {0} pędzimy przez kanał.\n\n“…Dawno już tak nie było.”\n\n“Często, było. Starbuck, ster trzyma. Ty i ja, krzyczymy…”\n\n“No tak…”\n\n“…Ale się pchają, cholerstwa, końca nie widać.”\n\nSyreny jednak wciąż wyłażą, a końca kanału nadal nie widać.
206. [Wydarzenie Anomalii [10502] — wariant 1 — wynik — porażka] "오른… 아니야, 왼쪽! 왼쪽이 빈 것 같은데…"\n\n"…세 갈래길이잖아. 어… 그러면…"\n\n[{0}] 수감자는 길 눈이 어두웠던 것인지, 방향을 빠르게 전달해주지 못했고…"\n\n쳇, 전투 준비…!"\n\n그 결과는 뻔했다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=10502].failureDesc[#0]
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Go ri— I mean, left! I-I think left is open...?"\n\n"There are three paths... Uh... What do I do here...?"\n\n[{0}] had some trouble telling directions...\n\n"Tsk, prepare for battle...!"\n\n... and the consequences were swift.
   PL: “W pra… nie, w lewo! W lewo chyba czysto…”\n\n“…Przecież to rozwidlenie na trzy. Eee… to…”\n\nGrzesznik {0} chyba kiepsko się orientuje w terenie, bo nie wskazuje drogi dość szybko…\n\n“Tsk, do walki…!”\n\nSkutek był łatwy do przewidzenia.

## Spotkanie z Anomalią [1050201]: Right or Left (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

207. [Wydarzenie Anomalii [1050201] — tytuł] 우회전과 좌회전
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050201].title
   limit: do 40 znaków
   EN: Right or Left
   PL: Skręt w prawo i w lewo
208. [Wydarzenie Anomalii [1050201] — opis wydarzenia] "아직. 출구. 멀어."
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050201].eventDesc
   limit: do 120 znaków
   EN: "Exit. Still far."
   PL: “Jeszcze. Wyjście. Daleko.”
209. [Wydarzenie Anomalii [1050201] — pytanie / działanie] 방향을 계속 잡아줘야만 할 것 같다. 이번에도 같은 방식이 좋을까?
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050201].behaveDesc
   limit: do 140 znaków
   EN: Someone'll have to continue to keep track of our directions. Should we continue using the same method?
   PL: Trzeba dalej wskazywać kurs. Zrobić to tak samo jak poprzednio?
210. [Wydarzenie Anomalii [1050201] — wariant 1 — wynik — sukces] "여기서는 쭉 직진!"\n\n"…지금! 오른 방향으로 최대 타각!"\n\n[{0}] 수감자가 명확하게 방향을 알려준 덕에, 우리는 빠른 속도로 수로를 지나고 있었다.\n\n"…이것들, 끝이 없이 달려드는구만."\n\n하지만 인어들은 계속 기어나오고, 수로의 끝은 아직 보이지 않는다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050201].successDesc[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Go straight!\n\n"... Now! Right hard rudder!"\n\nThanks to [{0}]'s quick and clear directions, we were making quick work of the waterways.\n\n"... There's no end to them, huh?"\n\nBut the horde of Mermaids attacking our ship doesn't seem any smaller than it did when we first entered.
   PL: “Tu cały czas prosto!”\n\n“…Teraz! Ster prawo na burt!”\n\nDzięki jasnym wskazówkom Grzesznika {0} pędzimy przez kanał.\n\n“…Ale się pchają, cholerstwa, końca nie widać.”\n\nSyreny jednak wciąż wyłażą, a końca kanału nadal nie widać.
211. [Wydarzenie Anomalii [1050201] — wariant 2 — wynik — sukces] "여기서는 쭉 직진!"\n\n"…지금! 오른 방향으로 최대 타각!"\n\n[{0}] 수감자가 명확하게 방향을 알려준 덕에, 우리는 빠른 속도로 수로를 지나고 있었다.\n\n"…오랜만이네, 이러는 것도."\n\n"잦았어. 스타벅, 키 붙잡고. 너와 나, 소리 지르고…"\n\n"그랬지…"\n\n"…이것들, 끝이 없이 달려드는구만."\n\n하지만 인어들은 계속 기어나오고, 수로의 끝은 아직 보이지 않는다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050201].successDesc[#1]
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Steady as she goes!"\n\n"... Now! Right hard rudder!"\n\nThanks to [{0}]'s quick and clear directions, we were making quick work of the waterways.\n\n"... Been a while, since we've done something like this together."\n\n"Yes. Remember? Starbuck, on helm. You, me, shouting at Starbuck..."\n\n"Yeah..."\n\n"... Man, there's no end to them."\n\nBut the horde of Mermaids attacking our ship doesn't seem any smaller than it did when we first entered the waterways.
   PL: “Tu cały czas prosto!”\n\n“…Teraz! Ster prawo na burt!”\n\nDzięki jasnym wskazówkom Grzesznika {0} pędzimy przez kanał.\n\n“…Dawno już tak nie było.”\n\n“Często, było. Starbuck, ster trzyma. Ty i ja, krzyczymy…”\n\n“No tak…”\n\n“…Ale się pchają, cholerstwa, końca nie widać.”\n\nSyreny jednak wciąż wyłażą, a końca kanału nadal nie widać.
212. [Wydarzenie Anomalii [1050201] — wariant 1 — wynik — porażka] "…직진 밖에 못하는 길인가?"\n\n"아, 앗! 방금 다른 길이 있었던 것 같은데 놓쳤어…"\n\n[{0}] 수감자는 길 눈이 어두웠던 것인지, 방향을 빠르게 전달해주지 못했고…\n\n"쳇, 전투 준비…!"\n\n그 결과는 뻔했다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050201].failureDesc[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "… Is moving forward our only option?"\n\n"W-wait! There was another path! ... Looks like we missed it, though…"\n\n[{0}] must be having some trouble telling directions...\n\n"Tsk, prepare for battle...!"\n\n... and the consequences were swift.
   PL: “…Tu da się tylko prosto?”\n\n“A, ach! Chyba była inna droga, ale przegapiliśmy…”\n\nGrzesznik {0} chyba kiepsko się orientuje w terenie, bo nie wskazuje drogi dość szybko…\n\n“Tsk, do walki…!”\n\nSkutek był łatwy do przewidzenia.

## Spotkanie z Anomalią [1050202]: Right or Left (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

213. [Wydarzenie Anomalii [1050202] — tytuł] 우회전과 좌회전
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050202].title
   (powtórzenie elementu 207 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [Wydarzenie Anomalii [1050202] — opis wydarzenia] "막바지. 곧, 나가. 다음 공간으로."\n\n곧 출구가 나타나는 것 같다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050202].eventDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Almost there. We escape soon. To next area."\n\nWe're almost there.
   PL: “Końcówka. Zaraz, wypływamy. Do następnej przestrzeni.”\n\nWyjście chyba już niedaleko.
215. [Wydarzenie Anomalii [1050202] — pytanie / działanie] 마지막까지, 방향을 잘 제시해야 할 것이다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050202].behaveDesc
   limit: do 120 znaków
   EN: We're almost out, but let's not get complacent just yet.
   PL: Do samego końca trzeba dobrze wskazywać kurs.
216. [Wydarzenie Anomalii [1050202] — wariant 1 — wynik — sukces] "확 트여… 아! 밑으로 떨어지는 폭포! 수면에 확 붙여야 해!"\n\n"후… 아! 계속해서 암초가! 왼쪽, 왼쪽 유지… 그리고 오른쪽으로!"\n\n[{0}] 수감자의 확실한 지시 덕에, 달려드는 모든 인어를 제치고 수로를 빠져나올 수 있었다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050202].successDesc[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "It's opening up—wait! It's a waterfall! Steady as you go!"\n\n"Phew... Oh! Rocks ahoy! Keep left, keep left... And right full rudder!"\n\nThanks to [{0}]'s quick and straightforward directions, we managed to lose the Mermaids and escape the waterway.
   PL: “Robi się szeroko… Ach! Wodospad w dół! Trzymać się tuż przy wodzie!”\n\n“Uff… Ach! Rafa za rafą! W lewo, trzymać lewo… a teraz w prawo!”\n\nDzięki pewnym poleceniom Grzesznika {0} zostawiamy w tyle wszystkie syreny i wypływamy z kanału.
217. [Wydarzenie Anomalii [1050202] — wariant 2 — wynik — sukces] "확 트여… 아! 밑으로 떨어지는 폭포! 수면에 확 붙여야 해!"\n\n"후… 아! 계속해서 암초가! 왼쪽, 왼쪽 유지… 그리고 오른쪽으로!"\n\n[{0}] 수감자의 확실한 지시 덕에, 달려드는 모든 인어를 제치고 수로를 빠져나올 수 있었다.\n\n"…오랜만이네, 이러는 것도."\n\n"잦았어. 스타벅, 키 붙잡고. 너와 나, 소리 지르고…"\n\n"그랬지…"\n\n배 곳곳에는 여기까지 지나오면서 묻은 인어의 피와 기름이 잔뜩 배어있다.\n\n"써먹을 수 있다. 이것들. 통에 넣어서."\n\n찰랑거릴 정도로 흘러다니는 기름을 통에 집어넣는 동안, 배는 자연스레 다음 구역으로 흘러갔다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050202].successDesc[#1]
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "It's opening up—wait! There's a drop! Steady as you go!"\n\n"Phew... Oh! More rocks ahoy! Left 10 degrees rudder, steady... And right full rudder!"\n\nThanks to [{0}]'s quick and straightforward directions, we managed to lose the Mermaids and escape the waterway.\n\n"... Been a while, since we've done something like this together."\n\n"Yes. Remember? Starbuck, on helm. You, me, shouting at Starbuck..."\n\n"Yeah..."\n\nThe ship was covered with blood and oil of Mermaids we killed in the waterway.\n\n"These, useful. Put them in barrel."\n\nThe boat smooth-sailed to the next area as we spent our time collecting Mermaid oil from the ship. There was so much of it that the deck was almost flooded with it.
   PL: “Robi się szeroko… Ach! Wodospad w dół! Trzymać się tuż przy wodzie!”\n\n“Uff… Ach! Rafa za rafą! W lewo, trzymać lewo… a teraz w prawo!”\n\nDzięki pewnym poleceniom Grzesznika {0} zostawiamy w tyle wszystkie syreny i wypływamy z kanału.\n\n“…Dawno już tak nie było.”\n\n“Często, było. Starbuck, ster trzyma. Ty i ja, krzyczymy…”\n\n“No tak…”\n\nStatek jest cały przesiąknięty krwią i tłuszczem syren, które oblepiły go po drodze.\n\n“Przydadzą się. Te. Do beczki włożyć.”\n\nGdy przelewamy do beczek tłuszcz, który chlupie po pokładzie, statek sam spływa do następnego obszaru.
218. [Wydarzenie Anomalii [1050202] — wariant 1 — wynik — porażka] "…? 앗! 폭포…?! 그, 그럼…"\n\n"헉, 허억… 아, 앞이 잘 안 보여…"\n\n[{0}] 수감자는 나름 최선을 다하는 것 같았지만, 지쳤던 탓일까, 효과적인 지시는 내리지 못했던 것 같다.\n\n"큭… 이제 끝이 보이는데…!"\n\n결국, 마지막 까지 전투를 준비할 수 밖에 없는 건가.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050202].failureDesc[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "...? W-wait! There's a drop?! U-uh, what do we do...?"\n\n"Haah, haah... I-I can't see too well in here..."\n\n[{0}] was trying their best, but exhaustion seems to have gotten the better of them; their directions were very muddled.\n\n"Agh... And we were so close to the exit...!"\n\nWe'll have to fight our way to the end, then...
   PL: “…? Ach! Wodospad…?! T-to…”\n\n“Uch, uff… N-nic nie widać…”\n\nGrzesznik {0} chyba robi, co może, ale może przez zmęczenie nie potrafi wydawać skutecznych poleceń.\n\n“Kh… Już widać koniec…!”\n\nCzyli do samego końca trzeba szykować się do walki.

## Spotkanie z Anomalią [10503]: To the Arteries (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

219. [Wydarzenie Anomalii [10503] — tytuł] 동맥으로 향하기
   źródło: AbEvents-a1c5p3.json :: dataList[id=10503].title
   limit: do 40 znaków
   EN: To the Arteries
   PL: Ku tętnicy
220. [Wydarzenie Anomalii [10503] — opis wydarzenia] 환상체와의 전투 후, 한참을 나아갔다고 생각할 때 즈음…\n\n"벽인가…"\n\n엄청난 두께의 벽이 나타났다.\n\n"이 너머, 있어. 동맥이."\n\n"열리고 닫히는 때, 따로 있어. 짧아. 그 순간. 인어에게 붙잡히면, 부숴져. 두 동강."\n\n그 말이 끝날 때 즈음, 갑자기 거대한 진동과 함께 눈 앞의 벽이 열렸다.\n\n"인어, 떼어내. 속도, 느리면. 동강."\n\n진동을 감지해서일까, 한 동안 잠잠했던 인어들이 득달같이 달려든다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=10503].eventDesc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: After defeating the Abnormality, we sailed for a while without much incident. That was when...\n\n"A wall..."\n\n... a thick, solid wall appeared before us.\n\n"Artery. Beyond this wall."\n\n"Wall opens. Closes. Opening is very short. Don't get grabbed by Mermaid there. Chopped in half, if grabbed by mermaid."\n\nAnd with a heavy rumble, the wall immediately started to open.\n\n"Keep Mermaids off ship. They slow us down, we get cut in half."\n\nThe Mermaids must've sensed the rumbling. They begin rushing at our ship.
   PL: Po walce z Anomalią płynęliśmy dłuższą chwilę, aż w końcu…\n\n“Ściana…?”\n\nPrzed nami wyrosła ściana niesamowitej grubości.\n\n“Za tym, jest. Tętnica.”\n\n“Otwiera, zamyka, w swoim czasie. Krótko. Ta chwila. Syrena złapie, roztrzaska. Na dwoje.”\n\nLedwie to wybrzmiało, ściana przed nami z ogromnym wstrząsem nagle się rozwarła.\n\n“Syreny, strącać. Wolno płyniemy, to. Na dwoje.”\n\nMoże wyczuły drgania, bo syreny, przez chwilę spokojne, rzucają się na nas jak jeden mąż.
221. [Wydarzenie Anomalii [10503] — pytanie / działanie] 어떤 수감자를 앞장 세워 인어를 떼야할까?
   źródło: AbEvents-a1c5p3.json :: dataList[id=10503].behaveDesc
   limit: do 120 znaków
   EN: Who will take vanguard in keeping the Mermaids off our ship?
   PL: Który Grzesznik ma stanąć na czele i strącać syreny?
222. [Wydarzenie Anomalii [10503] — wariant 1 — wynik — sukces] [{0}] 수감자가 나서서 인어들을 떨쳐낸다.\n\n"됐어, 이 정도면."\n\n"무사 통과해서 다행이네요…"\n\n"후, 저 벽이 움찔움찔대는게 금방이라도 닫힐…"\n\n말을 다 끝마칠 새도 없이, 우리의 배가 벽을 전부 건너자마자 그 벽은 엄청난 기세로 닫혀버렸다.\n\n…동맥으로 계속 나아가자.
   źródło: AbEvents-a1c5p3.json :: dataList[id=10503].successDesc[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] takes vanguard, knocking Mermaids off the boat.\n\n"Good enough."\n\n"Nice, we made it through..."\n\n"Phew. Huh, the wall is twitching. Like it's about to—"\n\nNot a second after the stern of our boat made it past the wall, the door slammed shut.\n\n... Let's keep moving to the artery.
   PL: Grzesznik {0} występuje naprzód i strąca syreny.\n\n“Dobra, wystarczy.”\n\n“Całe szczęście, że przeszliśmy bez szwanku…”\n\n“Uff, ta ściana tak drga, że zaraz się zamk…”\n\nNim te słowa wybrzmiały, ledwie nasz statek przepłynął, ściana zatrzasnęła się z niesamowitą siłą.\n\n…Płyńmy dalej do tętnicy.
223. [Wydarzenie Anomalii [10503] — wariant 2 — wynik — sukces] [{0}] 수감자가 나서서 인어들을 떨쳐낸다.\n\n"됐어, 이 정도면."\n\n"무사 통과해서 다행이네요…"\n\n"한 숨 돌릴 시간 없어요. 계속 집중하죠."\n\n"후, 저 벽이 움찔움찔대는게 금방이라도 닫힐…"\n\n말을 다 끝마칠 새도 없이, 우리의 배가 벽을 전부 건너자마자 그 벽은 엄청난 기세로 닫혀버렸다.\n\n…동맥으로 계속 나아가자.
   źródło: AbEvents-a1c5p3.json :: dataList[id=10503].successDesc[#1]
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] takes vanguard, knocking Mermaids off the boat.\n\n"Good enough."\n\n"Nice, we made it through..."\n\n"Don't get complacent. We have to remain alert."\n\n"Phew. Huh, the wall is twitching. Like it's about to—"\n\nNot a second after the stern of our boat made it past the wall, the door slammed shut.\n\n... Let's keep moving to the artery.
   PL: Grzesznik {0} występuje naprzód i strąca syreny.\n\n“Dobra, wystarczy.”\n\n“Całe szczęście, że przeszliśmy bez szwanku…”\n\n“Nie ma czasu na oddech. Skupmy się dalej.”\n\n“Uff, ta ściana tak drga, że zaraz się zamk…”\n\nNim te słowa wybrzmiały, ledwie nasz statek przepłynął, ściana zatrzasnęła się z niesamowitą siłą.\n\n…Płyńmy dalej do tętnicy.
224. [Wydarzenie Anomalii [10503] — wariant 1 — wynik — porażka] [{0}] 수감자가 나서서 인어들을 떨쳐낸다.\n\n하지만…\n\n"생각보다 수가 많은 것 같은데…?"\n\n"야! 도와줘 봐!"\n\n"으으, 자 잠깐…"\n\n상황의 중함을 느낀 수감자들이 서로 뒤엉켜가며 인어에게로 달려들었다.\n\n덕분에, 인어를 어떻게든 쫓아내고, 구멍이 닫히기 전에 빠져나올 수도 있었지만…\n\n"하아…"\n\n다들 지쳐버리고, 예상치 못한 부상도 얻은 것 같다.\n\n…우선은 동맥으로 계속 나아가는 수 밖에.
   źródło: AbEvents-a1c5p3.json :: dataList[id=10503].failureDesc[#0]
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] takes vanguard, knocking Mermaids off the boat.\n\nBut...\n\n"I-I think there's more of them than we expected..."\n\n"Oi! Help 'em out!"\n\n"Aagh, w-wait...!"\n\nWe eventually managed to shake the Mermaids off and made it past the opening, but...\n\n"Haah..."\n\nThis kerfuffle exhausted everyone and left some of us wounded.\n\n... We have no choice but to continue on our way to the artery.
   PL: Grzesznik {0} występuje naprzód i strąca syreny.\n\nAle…\n\n“Chyba jest ich więcej, niż myśleliśmy…?”\n\n“Hej! Pomóż!”\n\n“Uuu, ch-chwila…”\n\nCzując powagę sytuacji, Grzesznicy rzucili się na syreny, plącząc się nawzajem.\n\nDzięki temu jakoś przegnaliśmy syreny i zdążyliśmy przepłynąć, zanim przejście się zamknęło, ale…\n\n“Haa…”\n\nWszyscy są wyczerpani, a niektórzy odnieśli niespodziewane rany.\n\n…Na razie pozostaje płynąć dalej do tętnicy.

## Spotkanie z Anomalią [1050401]: The Artery (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

225. [Wydarzenie Anomalii [1050401] — tytuł] 모비딕 동맥 절단
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050401].title
   limit: do 40 znaków
   EN: The Artery
   PL: Przecięcie tętnicy Moby Dicka
226. [Wydarzenie Anomalii [1050401] — opis wydarzenia] "생각보다 두껍군…"\n\n그 말대로, 동맥이라는 말에서 연상되는 여리고 얄팍한 느낌은 아닌 것 같다.\n\n한 번에 자르기는 어려울 것이고, 여기서 시간을 쏟는 것도 예정된 합류 시간에 맞추기 어려워 질 것이다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050401].eventDesc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "This is much tougher than I expected..."\n\nThe artery appeared much sturdier than we had initially assumed.\n\nCutting it open with a single strike won't be an easy task... but if we delay too much here, we won't be able to arrive at the rendezvous area in time.
   PL: “Grubsza, niż się zdawało…”\n\nRzeczywiście, nie ma w niej nic z delikatności i cienkości, jakie przywodzi na myśl słowo “tętnica”.\n\nTrudno będzie przeciąć ją za jednym razem, a jeśli zmarnujemy tu czas, trudno będzie zdążyć na umówione spotkanie.
227. [Wydarzenie Anomalii [1050401] — pytanie / działanie] 한 번에 할 수 있는 수감자가… 있을까?
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050401].behaveDesc
   limit: do 120 znaków
   EN: Who can possibly cut it open with a single strike?
   PL: Czy… któryś Grzesznik zdoła to zrobić jednym cięciem?
228. [Wydarzenie Anomalii [1050401] — wariant 1 — wynik — sukces] [{0}] 수감자는 호흡을 가다듬고 집중하더니…\n\n"오오!"\n\n단번에 동맥을 깊게 잘라냈다.\n\n"무서운 기세로 뿜어져나오는구료."\n\n피가 뿜어져나오는가 싶더니, 벽처럼 굳게 닫혀있던 길이 천천히 트여왔다.\n\n…심장으로 나아가자.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050401].successDesc[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] slowed their breathing and steadied their poise...\n\n"Ooh!"\n\n... before striking the artery, slicing it clean open.\n\n"Sanguine fluid gushes at a terrifying rate."\n\nAs bloodflow from the opening begins to slow, the path begins to open.\n\n... Let's make our way to the heart.
   PL: Grzesznik {0} wyrównuje oddech i skupia się…\n\n“Ooo!”\n\nI jednym ciosem przecina tętnicę głęboko.\n\n“Tryska z przeraźliwą siłą, zaiste.”\n\nKrew bucha, a droga, zamknięta szczelnie jak ściana, powoli się otwiera.\n\n…Płyńmy do serca.
229. [Wydarzenie Anomalii [1050401] — wariant 1 — wynik — porażka] [{0}] 수감자가 동맥을 강하게 내리쳤지만…\n\n"흠집 정도 인가…"\n\n동맥은 미동도 하지 않았다.\n\n"시간이 없는데…"\n\n당황한 [{0}] 수감자는 과장되어 보일 정도로 격하게 몇번이고 동맥을 내려쳤다.\n\n…다행히 생각보다 짧은 시간 안에 동맥을 잘라낼 수 있었지만, [{0}] 수감자는 제법 지친 것 같았다.\n\n"무서운 기세로 뿜어져나오는구료."\n\n피가 뿜어져나오는가 싶더니, 벽처럼 굳게 닫혀있던 길이 천천히 트여왔다.\n\n…심장으로 나아가자.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050401].failureDesc[#0]
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] struck the artery with all their might, but...\n\n"Just a little gash, huh..."\n\n... failed to slice it open.\n\n"We don't have time for this...!"\n\nFlustered, [{0}] began repeatedly slamming their weapon into the artery, trying to hack it open.\n\n... Luckily, we were able to cut open the artery in time. But this clearly left [{0}] exhausted from the effort.\n\n"Sanguine fluid gushes at a terrifying rate."\n\nAs bloodflow from the opening begins to slow, the path begins to open.\n\n... Let's make our way to the heart.
   PL: Grzesznik {0} wali w tętnicę z całych sił, ale…\n\n“Ledwie draśnięcie…”\n\nTętnica nawet nie drgnęła.\n\n“Nie ma czasu…”\n\nZdenerwowany Grzesznik {0} rąbie tętnicę raz po raz, aż przesadnie gwałtownie.\n\n…Na szczęście udaje się ją przeciąć szybciej, niż się spodziewałem, ale Grzesznik {0} jest wyraźnie zmęczony.\n\n“Tryska z przeraźliwą siłą, zaiste.”\n\nKrew bucha, a droga, zamknięta szczelnie jak ściana, powoli się otwiera.\n\n…Płyńmy do serca.

## Spotkanie z Anomalią [1050501]: Supply Crate 1 (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

230. [Wydarzenie Anomalii [1050501] — tytuł] 보급품 1
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050501].title
   limit: do 40 znaków
   EN: Supply Crate 1
   PL: Zaopatrzenie 1
231. [Wydarzenie Anomalii [1050501] — opis wydarzenia] 쌍갈고리 해적단의 문양이 그려진 상자 앞에 멈춰섰다.\n\n"잠금 장치가 되어 있는 것 같구료."\n\n"녹이 슬어서… 이걸 해체하는 건 힘들어 보이네요."\n\n"이럴 땐 깨부숴버리는게 도움이 되지!"\n\n…하지만 상자 자체는 약해보여, 힘 조절을 잘못하면 내용물까지 부숴버릴 지도 모른다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050501].eventDesc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We stopped before a crate with the Twinhook Pirates' logo on it.\n\n"This crate appears to be locked."\n\n"It's all rusted... I don't think we can even try to pick the lock."\n\n"Then let's smash it open!"\n\n... But the box itself looks pretty flimsy. We risk smashing its contents as well.
   PL: Zatrzymaliśmy się przed skrzynią z godłem Piratów Dwóch Haków.\n\n“Zda się, że jest zamknięta na zamek, zaiste.”\n\n“Zardzewiała… Rozebrać to będzie ciężko.”\n\n“W takich chwilach najlepiej po prostu rozwalić!”\n\n…Ale sama skrzynia wygląda na kruchą. Przy źle wymierzonej sile można rozbić i zawartość.
232. [Wydarzenie Anomalii [1050501] — pytanie / działanie] 조절을 잘 할 수 있는 수감자라면 누가 있을까?
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050501].behaveDesc
   limit: do 120 znaków
   EN: Who can strike the crate with just the right amount of force?
   PL: Który Grzesznik najlepiej wyczuje siłę ciosu?
233. [Wydarzenie Anomalii [1050501] — wariant 1 — wynik — sukces] [{0}] 수감자가 상자의 이곳저곳을 만져보더니, 절제 된 한 번의 타격으로 상자의 윗면을 부숴냈다.\n\n상자 안에는 인어를 잡아 죽이는데 쓴 것인지, 흰 점막과 핏물이 어지럽게 엮여 녹슨 갈고리가 튀어나왔다.\n\n이걸 어디에 쓸 수 있을지는 모르겠지만… 챙겨두는 것도 나쁘진 않겠지.\n\n다른 상자도 살펴볼까.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050501].successDesc[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] observed the crate closely, then took a step back. Then, with a controlled strike, smashed only the lid of the crate.\n\nWhat we found inside the box was a rusted hook covered in blood and white membrane. It was probably used to kill Mermaids.\n\nI don't know what use this could possibly have... but it might come in useful.\n\nShould we check the other boxes, too?
   PL: Grzesznik {0} obmacuje skrzynię tu i tam, po czym jednym oszczędnym ciosem rozbija wieko.\n\nZ wnętrza wystaje zardzewiały hak, oblepiony w nieładzie białą błoną i krwią; pewnie łowiono nim i zabijano syreny.\n\nNie wiem, do czego mógłby się przydać… ale zabrać go nie zaszkodzi.\n\nObejrzyjmy też inną skrzynię.
234. [Wydarzenie Anomalii [1050501] — wariant 1 — wynik — porażka] "앗…"\n\n힘조절을 실패했던 걸까, 아니면 그럴 생각도 없었던 걸까.\n\n상자는 처참하게 박살나, 안에 들어있었을 무언가는 형체도 알아볼 수 없게 망가져 버렸다.\n\n다른 상자를 살펴보는 수 밖에…
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050501].failureDesc[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Oop..."\n\nThat was not a controlled strike at all. I wasn't sure if they even tried.\n\nThe crate was smashed to bits, so much so that we couldn't tell its contents apart from its crushed remains.\n\nWell, no choice but to check what other crates we have...
   PL: “Oj…”\n\nNie udało się wyczuć siły? A może nawet nie było takiego zamiaru?\n\nSkrzynia rozleciała się w drzazgi, a to, co było w środku, zostało zniszczone nie do poznania.\n\nPozostaje obejrzeć inną skrzynię…

## Spotkanie z Anomalią [1050502]: Supply Crate 2 (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

235. [Wydarzenie Anomalii [1050502] — tytuł] 보급품 2
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050502].title
   limit: do 40 znaków
   EN: Supply Crate 2
   PL: Zaopatrzenie 2
236. [Wydarzenie Anomalii [1050502] — opis wydarzenia] 이건 LCCB의 문양이 그려져있다.\n\n간단하게는 부숴질 것 같진 않아보인다.\n\n "정교한 전자식 잠금 장치인 것 같습니다."\n\n"그냥 뚝딱 열릴 것 같진 않아보이는데…"\n\n"뭔가 기억이 날 것 같기도…"\n\n그러고보니, LCCB의 인격을 겪었던 수감자라면 뭔가 힌트를 갖고 있을지도 모른다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050502].eventDesc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This crate has the LCCB logo on it.\n\nThis one looks sturdy enough... we probably can't smash it open.\n\n"This appears to have been sealed by an intricate locking mechanism."\n\n"Doubt I'll be able to just smash this open..."\n\n"Wait, I think I remember something..."\n\nMaybe a Sinner who's used an LCCB Identity in the past may know something about this.
   PL: Na tej widnieje logo LCCB.\n\nNie wygląda na to, żeby dało się ją łatwo rozbić.\n\n“To chyba precyzyjny zamek elektroniczny.”\n\n“Raczej tak po prostu się nie otworzy…”\n\n“Coś mi się chyba przypomina…”\n\nNo tak: Grzesznik, który przywdział kiedyś Tożsamość z LCCB, może znać jakąś wskazówkę.
237. [Wydarzenie Anomalii [1050502] — pytanie / działanie] 어떤 수감자가 가장 적합할까?
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050502].behaveDesc
   limit: do 120 znaków
   EN: Who will attempt to crack open the lock?
   PL: Który Grzesznik nada się najlepiej?
238. [Wydarzenie Anomalii [1050502] — wariant 1 — wynik — sukces] "이렇게 했었나…"\n\n[{0}] 수감자가 특수 장치를 해제하고 상자를 열었다.\n\n"탄알집 인 것 같구료."\n\n그 말대로, 상자 안에는 탄약이 가득 들어간 탄창이 있었다.\n\n챙겨두면 어딘가에 활용할 수 있을 것이다.\n\n더 이상 둘러볼 만한 상자는 없는 것 같아, 다음 구역으로 이동하기로 했다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050502].successDesc[#0]
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "I think this was how they did it..."\n\n[{0}] fiddles with the lock and opens the crate.\n\n"I see. In this crate was a magazine for a firearm."\n\nIndeed, what we found inside the crate was a magazine full of bullets.\n\nWe can definitely find a good use for this.\n\nThere aren't any more useful boxes around... We decided to move on to the next area.
   PL: “Chyba tak się to robiło…”\n\nGrzesznik {0} rozbraja specjalny mechanizm i otwiera skrzynię.\n\n“Magazynki, zaiste.”\n\nRzeczywiście, w skrzyni leżą magazynki pełne amunicji.\n\nJeśli je zabierzemy, gdzieś się przydadzą.\n\nWięcej skrzyń wartych obejrzenia chyba nie ma, więc postanowiliśmy ruszyć do następnego obszaru.
239. [Wydarzenie Anomalii [1050502] — wariant 2 — wynik — sukces] [{0}] 수감자가 특수 장치를 해제하고 상자를 열었다.\n\n"탄알집 인 것 같구료."\n\n그 말대로, 상자 안에는 탄약이 가득 들어간 탄창이 있었다.\n\n챙겨두면 어딘가에 활용할 수 있을 것이다.\n\n더 이상 둘러볼 만한 상자는 없는 것 같아, 다음 구역으로 이동하기로 했다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050502].successDesc[#1]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] fiddles with the lock and opens the crate.\n\n"I see. In this crate was a magazine for a firearm."\n\nIndeed, what we found inside the crate was a magazine full of bullets.\n\nWe can definitely find a good use for this.\n\nThere aren't any more useful boxes around... We decided to move on to the next area.
   PL: Grzesznik {0} rozbraja specjalny mechanizm i otwiera skrzynię.\n\n“Magazynki, zaiste.”\n\nRzeczywiście, w skrzyni leżą magazynki pełne amunicji.\n\nJeśli je zabierzemy, gdzieś się przydadzą.\n\nWięcej skrzyń wartych obejrzenia chyba nie ma, więc postanowiliśmy ruszyć do następnego obszaru.
240. [Wydarzenie Anomalii [1050502] — wariant 1 — wynik — porażka] [{0}] 수감자가 특수 장치를 만져보았지만, 아무런 반응이 없었다.\n\n"흠…"\n\n몇 번 더 장치를 조작해보았지만, 이내 상자가 완전히 잠겨버렸다.\n\n"뭐, 이럴 수도 있는 법이지."\n\n아쉽기는 하지만, 부숴서 꺼낼 수 있는 상자로는 보이지 않는다. 이 상자는 포기해야 할 것 같다.\n\n더 이상 둘러볼 만한 상자는 없는 것 같아, 다음 구역으로 이동하기로 했다.
   źródło: AbEvents-a1c5p3.json :: dataList[id=1050502].failureDesc[#0]
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] fiddled with the lock, but failed to make any progress.\n\n"Hmm..."\n\nAfter a few more adjustments, the crate seemed to reinforce itself with an additional locking mechanism.\n\n"Well, what can we do."\n\nThere probably was something useful in there... but we don't have any means to break it open. We have no choice but to leave it behind.\n\nThere aren't any more useful boxes around... We decided to move on to the next area.
   PL: Grzesznik {0} majstruje przy mechanizmie, ale nic się nie dzieje.\n\n“Hm…”\n\nPo kilku kolejnych próbach skrzynia zablokowała się na dobre.\n\n“No cóż, bywa i tak.”\n\nSzkoda, ale nie wygląda na skrzynię, którą dałoby się rozbić. Trzeba ją chyba odpuścić.\n\nWięcej skrzyń wartych obejrzenia chyba nie ma, więc postanowiliśmy ruszyć do następnego obszaru.

## Spotkanie z Anomalią [810602]: Ahab 2 (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

241. [Wydarzenie Anomalii [810602] — tytuł] 에이해브 2
   źródło: AbEvents-a1c5p3.json :: dataList[id=810602].title
   limit: do 40 znaków
   EN: Ahab 2
   PL: Ahab 2
242. [Wydarzenie Anomalii [810602] — opis wydarzenia] 그렇게 말할 수도 있겠지.\n\n하지만… 결국, 본인이 그렇게 생각하는 지가 제일 중요한 것 아니겠어?\n\n"……."\n\n호흡이 떨리고 있네. 고민하고 있어.\n\n고민의 끝은 무엇일까. 네가 내리는 결론은 무엇일까.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810602].eventDesc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Sure, you could say that.\n\nBut... her own answers matter the most here, no?\n\n"......"\n\nHer breathing is quick and shaking. She deliberates.\n\nWhat answer awaits you at the end of this deliberation?
   PL: Można i tak powiedzieć.\n\nAle… w końcu najważniejsze chyba, czy ona sama tak myśli, prawda?\n\n“…”\n\nOddech jej drży. Waha się.\n\nCo będzie na końcu tych wahań? Do jakiego wniosku dojdziesz?
243. [Wydarzenie Anomalii [810602] — pytanie / działanie] 과거를, 이겨낼 수 있을까?
   źródło: AbEvents-a1c5p3.json :: dataList[id=810602].behaveDesc
   limit: do 120 znaków
   EN: Can she endure her own past?
   PL: Czy zdoła przezwyciężyć przeszłość?
244. [Wydarzenie Anomalii [810602] — wariant 1 — wynik — sukces] "…크윽!"\n\n둔하지만, 어떻게든 잡념을 떨치려는 듯이… 이스마엘이 손을 휘둘렀어.\n\n"아직도 같잖은 소리를… 그 입부터 찢어주겠어!"\n\n"하도록, 그렇게."\n\n"그걸 못하고 있으니 내가 이렇게… 나불거리고 있지 않은가? 하하하!"\n\n선장의 도발에, 이스마엘은 악에 받힌 눈빛으로 달려들었어.\n\n결론을 얻지는 못한 것 같지만… 잠깐 동안은 분노가 생각을 대체하는 경우도 있는 법이겠지, 그렇지?
   źródło: AbEvents-a1c5p3.json :: dataList[id=810602].successDesc[#0]
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... Akh!"\n\nIshmael swings her arm with determination. She tries to focus.\n\n"Still with your bullshit... I'll tear your mouth from ear to ear!"\n\n"Fine. Go ahead."\n\n"What are you waiting for? Is it because you are too weak to do it? ... Hahaha!"\n\nAt the Captain's provocation, Ishmael's eyes begin to burn with hatred. She rushes at the Captain.\n\nLooks like she's still searching for an answer. And sometimes, wrath may draw one off course. Isn't that right?
   PL: “…Kh!”\n\nNiezdarnie, ale jakby chciała za wszelką cenę odpędzić natrętne myśli… Ishmael macha ręką.\n\n“Wciąż te brednie… Najpierw rozedrę ci tę gębę!”\n\n“Uczyń tak, zatem.”\n\n“A że nie potrafisz, to ja sobie tak… mielę ozorem, czyż nie? Ha, ha, ha!”\n\nSłysząc tę prowokację, Ishmael z zawziętością w oczach rzuca się na kapitan.\n\nWniosku chyba nie znalazła… ale czasem gniew na chwilę zastępuje myślenie, prawda?
245. [Wydarzenie Anomalii [810602] — wariant 1 — wynik — porażka] "……."\n\n관리자의 말에 대한 대답은 그저 끝 없는 공백이야.\n\n고민을 마치지 못한 걸까? 아니면 그 말이 틀렸다고 생각한 걸까.\n\n역시… 아직은 무리인 걸지도 모르겠지.\n결론을 내기에는.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810602].failureDesc[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "……."\n\nHer answer to the Manager's question is... endless silence.\n\nIs she still contemplating? Or does she think they're wrong?\n\nIndeed... it may be too early for her.\nTo decide, that is.
   PL: “…”\n\nNa słowa Kierownika odpowiada tylko niekończąca się pustka.\n\nNie skończyła się wahać? A może uznała, że to nieprawda?\n\nCóż… może jeszcze za wcześnie.\nNa wnioski.
246. [Dziennik wyniku [810602_success_1_1] — tekst] {0} %[{1}] {2}/%, %[{3}] {4}/% 얻음
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810602_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}
   EN: {0} gains %{2} [{1}]/% and %{4} [{3}]/%
   PL: {0} otrzymuje %[{1}] {2}/% i %[{3}] {4}/%
247. [Dziennik wyniku [810602_success_1_2] — tekst] {0} <color=#80c9ff>정신력 최대로 회복</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810602_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#80c9ff>, </color>, {0}
   EN: {0} <color=#80c9ff>fully heals SP</color>
   PL: {0}: <color=#80c9ff>Poczytalność w pełni odnowiona</color>
248. [Dziennik wyniku [810602_success_1_3] — tekst] 모든 아군이 %[{0}] {1}/% 얻음
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810602_success_1_3].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: All allies gain %{1} [{0}]/%
   PL: Wszyscy sojusznicy otrzymują %[{0}] {1}/%
249. [Dziennik wyniku [810602_success_1_4] — tekst] 모든 아군의 <color=#80c9ff>정신력 {0} 회복</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810602_success_1_4].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#80c9ff>, </color>, {0}
   EN: All allies <color=#80c9ff>heal {0} SP</color>
   PL: Wszyscy sojusznicy <color=#80c9ff>odzyskują {0} Poczytalności</color>
250. [Dziennik wyniku [810602_success_1_5] — tekst] {0} %[{1}] {2}/% 얻음
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810602_success_1_5].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0} gains %{2} [{1}]/%
   PL: {0} otrzymuje %[{1}] {2}/%

## Spotkanie z Anomalią [810603]: Ahab 3 (AbEvents-a1c5p3)
- plik wydarzenia: `AbEvents-a1c5p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

251. [Wydarzenie Anomalii [810603] — tytuł] 에이해브 3
   źródło: AbEvents-a1c5p3.json :: dataList[id=810603].title
   limit: do 40 znaków
   EN: Ahab 3
   PL: Ahab 3
252. [Wydarzenie Anomalii [810603] — opis wydarzenia] "<이스마엘.>"\n\n"<아직 끝나지 않았어.>"\n\n"<결론을 내리기엔 아무것도 끝난 게 없어.>"\n\n"<그리고 그 결론은… 누구도 내려주지 않아.>"\n\n"<나도, 에이해브도.>"\n\n"<네 스스로 생각할 수 있을 때, 그 결론도 찾을 수 있을 거야.>"\n\n"……."\n\n이스마엘은 대답 대신, 무기를 고쳐 잡았어.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810603].eventDesc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "<Ishmael.>"\n\n"<It's not over yet.>"\n\n"<It's too early to decide. There's still time.>"\n\n"<And when the time comes... no one will make that decision in your stead.>"\n\n"<Not me. Not Ahab.>"\n\n"<I know that you can reach your own answers. Find your own way.>"\n\n"……."\n\nIshmael does not reply. Instead, she tightens the grip on her weapon arm.
   PL: “<Ishmael.>”\n\n“<To jeszcze nie koniec.>”\n\n“<Nic się nie skończyło, żeby wyciągać wnioski.>”\n\n“<A ten wniosek… nikt za ciebie nie wyciągnie.>”\n\n“<Ani ja, ani Ahab.>”\n\n“<Kiedy zaczniesz myśleć sama, znajdziesz i odpowiedź.>”\n\n“…”\n\nZamiast odpowiedzi Ishmael poprawia chwyt na broni.
253. [Wydarzenie Anomalii [810603] — pytanie / działanie] 잠시 판단을 유보하는 것도,\n나쁘지는 않겠지.
   źródło: AbEvents-a1c5p3.json :: dataList[id=810603].behaveDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A delayed answer...\n... is not a bad idea.
   PL: Wstrzymać się na chwilę z osądem…\nto chyba nie najgorsze wyjście.
254. [Wydarzenie Anomalii [810603] — wariant 1 — wynik — sukces] "…크윽!"\n\n둔하지만, 어떻게든 잡념을 떨치려는 듯이… 이스마엘이 손을 휘둘렀어.\n\n"아직도 같잖은 소리를… 그 입부터 찢어주겠어!"\n\n"하도록, 그렇게."\n\n"그걸 못하고 있으니 내가 이렇게… 나불거리고 있지 않은가? 하하하!"\n\n선장의 도발에, 이스마엘은 악에 받힌 눈빛으로 달려들었어.\n\n결론을 얻지는 못한 것 같지만… 잠깐 동안은 분노가 생각을 대체하는 경우도 있는 법이겠지, 그렇지?
   źródło: AbEvents-a1c5p3.json :: dataList[id=810603].successDesc[#0]
   (powtórzenie elementu 244 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
255. [Dziennik wyniku [810603_failure_1_1] — tekst] {0} %[{1}] {2}/%, %[{3}] {4}/% 얻음
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810603_failure_1_1].content
   (powtórzenie elementu 246 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Dziennik wyniku [810603_failure_1_2] — tekst] {0} <color=#80c9ff>정신력 최대로 회복</color>
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810603_failure_1_2].content
   (powtórzenie elementu 247 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
257. [Dziennik wyniku [810603_failure_1_3] — tekst] {0} %[{1}] {2}/% 얻음
   źródło: AbEventsResultLog-a1c5p3.json :: dataList[id=810603_failure_1_3].content
   (powtórzenie elementu 250 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [816401]: Erlking Heathcliff (AbEvents-a1c6p2)
- plik wydarzenia: `AbEvents-a1c6p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

258. [Wydarzenie Anomalii [816401] — tytuł] 마왕 히스클리프
   źródło: AbEvents-a1c6p2.json :: dataList[id=816401].title
   limit: do 40 znaków
   EN: Erlking Heathcliff
   PL: Król Olch Heathcliff
259. [Wydarzenie Anomalii [816401] — opis wydarzenia] 또 다른 세계의 히스클리프가 히스클리프를 노려본다.\n\n새겨졌다고 착각할 정도로 새빨간 눈알의 핏줄은 하나 하나가 증오를 담고 있는 듯 하다.\n\n”네 시답잖은 모험도 여기서 종착이다.”\n\n”고통의 나락으로 몸을 던지고, 떨어져 죽을 때까지 끊임 없이 괴로워해라.”\n\n”그게, 히스클리프로 인해 죽어버린 캐시에게 할 수 있는 작디 작은 속죄일테니.”\n\n”이 새끼가 끝까지…!”\n\n히스클리프는 더는 들어줄 수 없다는 듯, 땅을 박차고 뛰어나갔다.
   źródło: AbEvents-a1c6p2.json :: dataList[id=816401].eventDesc
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heathcliff from another world glares at Heathcliff.\n\nEvery strand of vein in his bloodshot eyes are pulsating with burning hatred.\n\n"Your puerile adventure... ends here."\n\n"Cast yourself off the cliffside of suffering. Let the sorrow agonise you until your body strikes the earth cold."\n\n"That is the smallest atonement you could pay to Cathy, as her murderer."\n\n"Bastard, even now...?!"\n\nHeathcliff bolts forward, unable to stop himself.
   PL: Heathcliff z innego świata mierzy Heathcliffa wściekłym wzrokiem.\n\nW jego przekrwionych oczach każda żyłka, tak czerwona, jakby ją tam wyryto, zdaje się nabrzmiewać nienawiścią.\n\n“Twoja żałosna przygoda kończy się tutaj.”\n\n“Rzuć się w otchłań cierpienia i męcz się bez końca, aż roztrzaskasz się na dnie.”\n\n“To najmniejsze zadośćuczynienie, jakie możesz dać Cathy, która zginęła przez Heathcliffa.”\n\n“Ty sukinsynu, do samego końca…!”\n\nJakby nie mógł już tego dłużej słuchać, Heathcliff odbił się od ziemi i rzucił naprzód.
260. [Wydarzenie Anomalii [816401] — pytanie / działanie] 히스클리프의 공격은…
   źródło: AbEvents-a1c6p2.json :: dataList[id=816401].behaveDesc
   limit: do 120 znaków
   EN: Heathcliff's assault...
   PL: Atak Heathcliffa…
261. [Wydarzenie Anomalii [816401] — wariant 1 — wynik — sukces] “크윽…”\n\n분노를 담은 히스클리프의 돌격이 마치 빨려들어가듯 다른 세계의 히스클리프의 머리통에 꽂혔다.\n\n”그래… 네가 말한 대로, 내가 개새끼일지도 모르지…”\n\n”하지만… 그 전에 네 놈부터 처죽여주마…”\n\n공격에 당해 무릎을 꿇은 쪽이 피식 웃는다.\n\n”좋아, 차라리 좋지. 히스클리프!”\n\n”나를 원망하고 증오하면서 때려죽여라. 그게 곧 너를, 모든 히스클리프를 죽이는 출발점이니까!”\n\n”우리 모두! 나락의 가장 밑바닥까지 함께 떨어지는 거다!”\n\n끓어오르는 피거품을 물고 외쳐 대며 히스클리프를 노려보는 그자는, 마치 무언가에 씌기라도 한 듯 광기에 빠진 얼굴로 천천히 몸을 일으켰다.\n\n아직 끝이 나지 않았다… 수감자들도 그 사실을 잘 알고 있는 듯, 무기를 고쳐 쥐었다.
   źródło: AbEvents-a1c6p2.json :: dataList[id=816401].successDesc[#0]
   limit: do 1020 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Gaah...!"\n\nHeathcliff charges forward, screaming with wrath, and smites Heathcliff from the other world in his forehead.\n\n"Yeah... You might be right. I might just be a bloody wretch like you said..."\n\n"But... I'll kill you first anyway...!"\n\nThe other Heathcliff lets out a small laughter.\n\n"Good! Very good, Heathcliff! I like that."\n\n"Resent me, hate me! Strike me down again and again until I am nothing but a puddle of blood! I will be but one of many, many Heathcliffs you will slay in your path to your own demise!"\n\n"Together! We shall all plummet to the bed of this abyss!"\n\nHe slowly rises, as though compelled by an aura of madness. Blood foams from his mouth with every word spat from his mouth.\n\nThis isn't over yet... The Sinners knew that, too. They stood ready for the battle to continue.
   PL: “Khh…”\n\nPełna furii szarża Heathcliffa trafiła prosto w łeb Heathcliffa z innego świata, jakby ten sam ją wciągnął.\n\n“Taa… Może i jestem sukinsynem, jak mówisz…”\n\n“Ale… najpierw zatłukę ciebie…”\n\nTen, który od ciosu padł na kolana, parska śmiechem.\n\n“Dobrze, tym lepiej. Heathcliff!”\n\n“Zatłucz mnie, przeklinając mnie i nienawidząc. Od tego właśnie zacznie się zabijanie ciebie, wszystkich Heathcliffów!”\n\n“Wszyscy razem! Spadniemy na samo dno otchłani!”\n\nZ kipiącą na ustach krwawą pianą wykrzykuje to, wpatrzony w Heathcliffa, i powoli się podnosi, z twarzą obłąkaną, jakby coś go opętało.\n\nTo jeszcze nie koniec… Grzesznicy też to wiedzą, bo poprawiają chwyt na broni.
262. [Wydarzenie Anomalii [816401] — wariant 1 — wynik — porażka] 분노에 삼켜질 듯한 함성과 함께 달려 나간 히스클리프였지만, 그 분노가 문제였을까.\n\n“하…”\n\n다른 세계의 히스클리프에게 그 공격은 쉽게 읽혀버렸고, 오히려 치명적인 반격이 히스클리프에게 내려 꽂혔다.\n\n”받아들이고 죽어라, 히스클리프.”\n\n무릎을 꿇은 히스클리프에게, 다른 세계의 히스클리프가 그렇게 말했다.\n\n”그래… 네가 말한 대로, 내가 개새끼일지도 모르지…”\n\n”하지만… 그 전에 네 놈부터 처죽여주마…”\n\n…히스클리프는 아직 포기하지 않았다.\n\n수감자들도 무기를 고쳐든다. 아직 끝이 나지 않았으니까.\n\n”…그래, 차라리 잘 됐지 않나. 히스클리프.”\n\n”나를 원망하고 증오하면서 덤벼들어 봐라. 그게 곧 너를, 모든 히스클리프를 죽이는 출발점이니까!”\n\n”우리 모두… 나락의 가장 밑바닥까지 함께 떨어지는 거다!”\n\n악에 받힌 그 외침과 함께, 다시 무기는 부딪히기 시작했다.
   źródło: AbEvents-a1c6p2.json :: dataList[id=816401].failureDesc[#0]
   limit: do 1220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heathcliff rushes forward, screaming, consumed with wrath... but perhaps the wrath got in the way of sound judgment.\n\n"Haah..."\n\nHeathcliff from the other world was able to read his moves like an open book; a fatal counterattack smote Heathcliff.\n\n"Accept your fate, Heathcliff. Welcome the embrace of death."\n\nHeathcliff from the other world mutters to our Heathcliff, who is reeling, kneeling from shock.\n\n"Yeah... You might be right. I might just be a bloody wretch like you said..."\n\n"But... I'll kill you first anyway...!"\n\n... Heathcliff hasn't given up yet.\n\nThe other Sinners stand ready for the battle as well. This is far from over.\n\n"... Very well. This is good, Heathcliff. Isn't it?"\n\n"Resent me, hate me. Do not relent. Because this will be the start of your journey to kill every Heathcliff... a journey that ends in your demise!"\n\n"Together... we shall all plummet to the bed of this abyss!"\n\nHe bellows once again with anguish. The battle rages on.
   PL: Heathcliff ruszył z rykiem, jakby miał go pochłonąć gniew, ale może to właśnie gniew był problemem.\n\n“Ha…”\n\nHeathcliff z innego świata z łatwością przejrzał ten atak, a na Heathcliffa spadł za to zabójczy kontratak.\n\n“Pogódź się z tym i zdychaj, Heathcliff.”\n\nTak powiedział Heathcliff z innego świata do Heathcliffa, który osunął się na kolana.\n\n“Taa… Może i jestem sukinsynem, jak mówisz…”\n\n“Ale… najpierw zatłukę ciebie…”\n\n…Heathcliff jeszcze się nie poddał.\n\nGrzesznicy też poprawiają chwyt na broni. Bo to jeszcze nie koniec.\n\n“…Dobrze, czyż to nie lepiej? Heathcliff.”\n\n“Rzuć się na mnie, przeklinając mnie i nienawidząc. Od tego właśnie zacznie się zabijanie ciebie, wszystkich Heathcliffów!”\n\n“Wszyscy razem… spadniemy na samo dno otchłani!”\n\nWraz z tym zajadłym okrzykiem broń znów zaczęła się ścierać.
263. [Dziennik wyniku [816401_success_1] — tekst] <color=#ebcaa2>[{0}]</color>가 남은 전투 동안 %{1} {2}/%, %{3} {4}/% 얻음
   źródło: AbEventsResultLog-a1c6p2.json :: dataList[id=816401_success_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}, {3}, {4}, \n
   EN: <color=#ebcaa2>[{0}]</color> gains %{2} {1}/% and %{4} {3}/% for the rest of the Encounter
   PL: <color=#ebcaa2>[{0}]</color> do końca walki zyskuje %{1} {2}/% i %{3} {4}/%
264. [Dziennik wyniku [816401_success_2] — tekst] <color=#ebcaa2>모든 아군이 남은 전투 동안</color> %{0} {1}/% 얻음
   źródło: AbEventsResultLog-a1c6p2.json :: dataList[id=816401_success_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, \n
   EN: <color=#ebcaa2>All allies gain %{1} {0}/% for the rest of the Encounter</color>
   PL: <color=#ebcaa2>Wszyscy sojusznicy do końca walki zyskują</color> %{0} {1}/%
265. [Dziennik wyniku [816401_success_3] — tekst] <color=#ebcaa2>[{0}]</color>가 흐트러짐 손상, 진동 폭발로 받는 흐트러짐을 2배로 받음
   źródło: AbEventsResultLog-a1c6p2.json :: dataList[id=816401_success_3].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}
   EN: Double the amount of Stagger threshold raised, including the said effect from Tremor Burst, for <color=#ebcaa2>[{0}]</color>
   PL: <color=#ebcaa2>[{0}]</color> otrzymuje podwójne obrażenia przełamania, także od Wybuchu Drżenia
266. [Dziennik wyniku [816401_failure_1] — tekst] <color=#ebcaa2>[{0}]</color>가 남은 전투동안 %{1} {2}/%, %{3} {4}/% 얻음
   źródło: AbEventsResultLog-a1c6p2.json :: dataList[id=816401_failure_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}, {3}, {4}, \n
   EN: <color=#ebcaa2>[{0}]</color> gains %{2} {1}/% and %{4} {3}/% for the rest of the Encounter
   PL: <color=#ebcaa2>[{0}]</color> do końca walki zyskuje %{1} {2}/% i %{3} {4}/%
267. [Dziennik wyniku [816401_failure_2] — tekst] <color=#ebcaa2>모든 아군이 남은 전투동안</color> %{0} {1}/% 얻음
   źródło: AbEventsResultLog-a1c6p2.json :: dataList[id=816401_failure_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, \n
   EN: <color=#ebcaa2>All allies gain %{1} {0}/% for the rest of the Encounter</color>
   PL: <color=#ebcaa2>Wszyscy sojusznicy do końca walki zyskują</color> %{0} {1}/%
268. [Dziennik wyniku [816401_failure_3] — tekst] <color=#ebcaa2>[{0}]</color>가 흐트러짐 손상, 진동 폭발로 받는 흐트러짐을 2배로 받음
   źródło: AbEventsResultLog-a1c6p2.json :: dataList[id=816401_failure_3].content
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [816601]: Heathcliff, The Heartbroken (AbEvents-a1c6p3)
- plik wydarzenia: `AbEvents-a1c6p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

269. [Wydarzenie Anomalii [816601] — tytuł] 마음이 찢겨진 히스클리프
   źródło: AbEvents-a1c6p3.json :: dataList[id=816601].title
   limit: do 40 znaków
   EN: Heathcliff, The Heartbroken
   PL: Heathcliff o Rozdartym Sercu
270. [Wydarzenie Anomalii [816601] — opis wydarzenia] 마음이 찢겨진 히스클리프는 몸을 푸르륵 털어대며 비틀대고 있다.\n입에서부터 흘러내리는 저 액체는 피일까, 아니면 슬픔을 담은 눈물일까.\n지금이라면, 히스클리프에게 무언가를 전할 수 있을지도 모른다.
   źródło: AbEvents-a1c6p3.json :: dataList[id=816601].eventDesc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heathcliff the Heartbroken is shaking and stumbling.\nWhat is that fluid dribbling from his mouth? Is it blood... or tears of sorrow?\n... This might be our chance to convey something to Heathcliff.
   PL: Heathcliff o Rozdartym Sercu otrząsa się z parsknięciem i chwieje na nogach.\nCiecz, która spływa mu z pyska… to krew czy łzy pełne smutku?\nMoże teraz uda się coś Heathcliffowi przekazać.
271. [Wydarzenie Anomalii [816601] — pytanie / działanie] 누구와 함께 가는게 도움이 될까?
   źródło: AbEvents-a1c6p3.json :: dataList[id=816601].behaveDesc
   limit: do 120 znaków
   EN: Who should I go with?
   PL: Z kim pójść, żeby to coś dało?
272. [Wydarzenie Anomalii [816601] — wariant 1 — wynik — sukces] [{0}] 수감자와 함께 마음이 찢겨진 히스클리프에게 다가간다.\n\n“<히스클리프.>”\n\n조심스럽게 말을 걸어보지만, 그는 마치 무서운 무언가를 앞에 둔 것처럼 고개를 움츠러뜨린다.\n\n…내 목소리가 닿지 않는 것일지도 모른다.\n\n{0} 수감자에게 내가 전하고자 하는 말을 대신 전해 달라고 부탁한다.\n\n“<내가 너의 모든 과거를 공감해줄 수는 없지만…>”\n\n“<적어도 이 행동들이 네 아픔을 해소해 주지는 못할 거라는 건 알아.>”\n\n전달된 말이 영향을 준 걸까.\n\n마음이 찢겨진 히스클리프는 속이 시큰거리는 듯 몸을 꿈틀거리고 크륵거리는 소리를 낸다.\n\n이 말이 그에게 도움이 되었을지… 그저 상처만 벌려 놓은 일이 된 것일지는, 모르겠지만…\n\n다시 몸을 일으키는 것을 보니, 아직 끝이 난 건 아니라는 게 확실하다.
   źródło: AbEvents-a1c6p3.json :: dataList[id=816601].successDesc[#0]
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: I approached Heathcliff with [{0}] by my side.\n\n"<Heathcliff.>"\n\nI carefully try talking to him, but he shrinks back as though he's afraid of something.\n\n... Maybe my voice can't reach him.\n\nI ask {0} to relay my words to Heathcliff.\n\n"<I can't empathize with everything you've gone through. I haven't the experience...>"\n\n"<... But I do know that these actions won't do anything to lessen your pain.>"\n\nMaybe the words had an effect on him.\n\nHeathcliff the Heartbroken writhes and growls lightly, as though something inside hurts.\n\nI don't know if this helped him, or if all we did was pouring salt on his wounds, but...\n\n... he's getting back up to his feet. I'm certain that this is far from over.
   PL: Razem z Grzesznikiem {0} podchodzę do Heathcliffa o Rozdartym Sercu.\n\n“<Heathcliff.>”\n\nOstrożnie się odzywam, ale on kuli głowę, jakby stał przed czymś strasznym.\n\n…Może mój głos do niego nie dociera.\n\nProszę Grzesznika {0} o przekazanie mu w moim imieniu tego, co chcę powiedzieć.\n\n“<Nie umiem wczuć się w całą twoją przeszłość…>”\n\n“<ale wiem przynajmniej, że to, co robisz, nie ukoi twojego bólu.>”\n\nCzy te słowa coś zmieniły?\n\nHeathcliff o Rozdartym Sercu wije się, jakby coś go w środku kłuło, i charczy.\n\nCzy mu to pomogło… czy tylko rozdrapało ranę, nie wiem…\n\nale skoro znów się podnosi, to na pewno jeszcze nie koniec.
273. [Wydarzenie Anomalii [816601] — wariant 1 — wynik — porażka] [{0}] 수감자와 함께 마음이 찢겨진 히스클리프에게 다가간다.\n\n“<히스클리프.>”\n\n조심스럽게 말을 걸어보지만, 그는 마치 무서운 무언가를 앞에 둔 것처럼 고개를 움츠러뜨린다.\n\n…내 목소리가 닿지 않는 것일지도 모른다.\n\n{0} 수감자에게 내가 전하고자 하는 말을 대신 전해 달라고 부탁한다.\n\n“<내가 너의 모든 과거를 공감해줄 수는 없지만…>”\n\n“<적어도 이 행동들이 네 아픔을 해소해 주지는 못할 거라는 건 알아.>”\n\n“…!!!!”\n\n갑작스레 구슬픈 울음소리가 그에게서부터 터져나온다.\n\n내 이야기가 제대로 전달되지 못한 걸까, 아니면 그저 그의 상처만을 억지로 벌려 놓은 꼴이 된 것일까.\n\n가슴 아플 정도로 이어지는 그 울음이 나와 수감자들에게 절절하게 박혀드는 듯 하다…
   źródło: AbEvents-a1c6p3.json :: dataList[id=816601].failureDesc[#0]
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: I approached Heathcliff with [{0}] by my side.\n\n"<Heathcliff.>"\n\nI carefully try talking to him, but he shrinks back as though he's afraid of something.\n\n... Maybe my voice can't reach him.\n\nI ask {0} to relay my words to Heathcliff.\n\n"<I can't empathize with everything you've gone through. I haven't the experience...>"\n\n"<... But I do know that these actions won't do anything to lessen your pain.>"\n\n"...!!!!"\n\nHe suddenly lets out a mournful howl.\n\nMaybe my words couldn't get through to him, or maybe I just poured salt in his wounds.\n\nThe painful cry pierces all of our hearts. Mine, and the Sinners'...
   PL: Razem z Grzesznikiem {0} podchodzę do Heathcliffa o Rozdartym Sercu.\n\n“<Heathcliff.>”\n\nOstrożnie się odzywam, ale on kuli głowę, jakby stał przed czymś strasznym.\n\n…Może mój głos do niego nie dociera.\n\nProszę Grzesznika {0} o przekazanie mu moich słów.\n\n“<Nie umiem wczuć się w całą twoją przeszłość…>”\n\n“<ale wiem przynajmniej, że to, co robisz, nie ukoi twojego bólu.>”\n\n“…!!!!”\n\nNagle wyrywa się z niego żałosny płacz.\n\nNie dotarło, co mówiłem? Czy tylko na siłę rozdrapałem mu ranę?\n\nTen rozdzierający płacz wbija się boleśnie we mnie i w Grzeszników…
274. [Dziennik wyniku [816601_success_1] — tekst] <color=#ebcaa2>[{0}]</color> %[{1}] {2}/% 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=816601_success_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}]</color> gains %{2} [{1}]/%
   PL: <color=#ebcaa2>[{0}]</color> zyskuje %[{1}] {2}/%
275. [Dziennik wyniku [816601_success_2] — tekst] <color=#ebcaa2>[{0}]</color> 다음 턴에 %[{1}] {2}/% 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=816601_success_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}]</color> gains %{2} [{1}]/% next turn
   PL: <color=#ebcaa2>[{0}]</color> w następnej turze zyskuje %[{1}] {2}/%
276. [Dziennik wyniku [816601_failure_1] — tekst] <color=#ebcaa2>[{0}]</color>에게 다음 턴에 %[{1}] {2}/% 부여
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=816601_failure_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}]</color> gains %{2} [{1}]/% next turn
   PL: <color=#ebcaa2>[{0}]</color> w następnej turze otrzymuje %[{1}] {2}/%
277. [Dziennik wyniku [816601_failure_2] — tekst] <color=#ebcaa2>[{0}]</color> 정신력 {1} 피해
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=816601_failure_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> takes {1} SP damage
   PL: <color=#ebcaa2>[{0}]</color> otrzymuje {1} obrażeń Poczytalności

## Spotkanie z Anomalią [816602]: Heathcliff, The Heartbroken (AbEvents-a1c6p3)
- plik wydarzenia: `AbEvents-a1c6p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

278. [Wydarzenie Anomalii [816602] — tytuł] 마음이 찢겨진 히스클리프
   źródło: AbEvents-a1c6p3.json :: dataList[id=816602].title
   (powtórzenie elementu 269 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Wydarzenie Anomalii [816602] — opis wydarzenia] 마음이 찢겨진 히스클리프는 다시 중심을 잃고 바닥에 주저앉았다.\n\n거친 숨을 몰아쉬며 고개를 어지럽게 흔들거리는 모습이 안타깝기 그지 없다.\n\n바닥에 떨어지던 액체는 이미 고일 대로 고여 웅덩이가 되었다.
   źródło: AbEvents-a1c6p3.json :: dataList[id=816602].eventDesc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Once again, Heathcliff the Heartbroken falls to the ground.\n\nHe is hyperventilating and shaking his head wildly. It is a difficult sight to bear.\n\nThe fluid pooled and pooled on the ground until it became a small puddle.
   PL: Heathcliff o Rozdartym Sercu znów traci równowagę i osuwa się na ziemię.\n\nDyszy ciężko i bezładnie kręci głową; aż żal patrzeć.\n\nCiecz kapiąca na ziemię zebrała się już w kałużę.
280. [Wydarzenie Anomalii [816602] — pytanie / działanie] 이제는 히스클리프의 슬픔을 담아주어야 한다. 누구와 함께 나아갈까?
   źródło: AbEvents-a1c6p3.json :: dataList[id=816602].behaveDesc
   limit: do 120 znaków
   EN: I must now carry Heathcliff's sorrow. Who will accompany me?
   PL: Teraz trzeba przyjąć smutek Heathcliffa. Z kim pójść?
281. [Wydarzenie Anomalii [816602] — wariant 1 — wynik — sukces] [{0}] 수감자와 함께, 다시 한 번 마음이 찢겨진 히스클리프에게 다가간다.\n\n“<그 증오에 네가 먹혀서는 안 돼, 히스클리프.>”\n\n아, 아니야…\n\n좀 더 히스클리프에게 와닿을 수 있는 말을…\n\n“<지금의 너와, 네 곁에 있는 사람들은 과거와는 달라.>”\n\n“<기회도, 할 수 있는 것도… 그걸 도울 사람도 있지.>\n\n“<시계는, 내가 얼마든지 되돌려 줄테니까.>”\n\n“<네가 원래 가야 할 길을 볼 수 있을 때까지…>”\n\n…전달되고는 있는 걸까.\n\n가만히 그륵거리는 소리가, 긍정의 신호이기를 바랄 뿐이다…
   źródło: AbEvents-a1c6p3.json :: dataList[id=816602].successDesc[#0]
   limit: do 800 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Once again, I approached Heathcliff with [{0}] by my side.\n\n"<Don't let that hatred consume you, Heathcliff.>"\n\nAh, no. This isn't it...\n\nI have to say something that can actually reach into his heart.\n\n"<Everything's changed. You, people around you... it's not like the past, not anymore.>"\n\n"<You can still change, and you have the capability to do so. And there are those who can help you along the way, too.>"\n\n"<I'll turn the clock as many times as you need.>"\n\n"<Until you can finally see the path you're meant to walk...>"\n\n... I wonder if he can hear us.\n\nI'll just have to hope that the quiet growl is a positive sign...
   PL: Razem z Grzesznikiem {0} raz jeszcze podchodzę do Heathcliffa o Rozdartym Sercu.\n\n“<Nie daj się pożreć tej nienawiści, Heathcliff.>”\n\nNie, nie tak…\n\nTrzeba czegoś, co naprawdę do niego trafi…\n\n“<Ty i ludzie wokół ciebie to już nie to samo, co kiedyś.>”\n\n“<Masz szanse, masz możliwości… i są ludzie, którzy ci pomogą.>”\n\n“<A zegar cofnę tyle razy, ile będzie trzeba.>”\n\n“<Aż zobaczysz drogę, którą masz iść…>”\n\n…Czy to w ogóle do niego dociera?\n\nPozostaje mieć nadzieję, że to ciche charczenie to dobry znak…
282. [Wydarzenie Anomalii [816602] — wariant 1 — wynik — porażka] [{0}] 수감자와 함께, 다시 한 번 마음이 찢겨진 히스클리프에게 다가간다.\n\n“<그 증오에 네가 먹혀서는 안 돼, 히스클리프.>”\n\n이런 말 정도는 싱클레어가 녹기 직전에 외쳤을 때도 했었다.\n\n좀 더 히스클리프에게 와닿을 수 있는 말을…\n\n“…!”\n\n고민을 너무 오래했던 것일까.\n\n아니면 혹시나 모를 상황을 위해 무기를 겨누고 기다리던 옆의 수감자에 자극을 받은 것일까.\n\n마음이 찢겨진 히스클리프는 순간적으로 펄쩍 튀어올라 다시 긴장감 어린 자세를 취했다.\n\n더 이상 말로는 설득할 수 없는 건가…
   źródło: AbEvents-a1c6p3.json :: dataList[id=816602].failureDesc[#0]
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: I approached Heathcliff with [{0}] by my side.\n\n"<Don't let that hatred consume you, Heathcliff.>"\n\nNo, I said something like this when Sinclair was about to melt away, too.\n\nI must say something that can actually reach into Heathcliff's heart...\n\n"...!"\n\nMaybe I was too hesitant.\n\nOr maybe he felt threatened by the Sinner next to me, who was standing ready with their weapon drawn.\n\nHeathcliff the Heartbroken suddenly leaped and assumed a tense, aggressive posture.\n\nMaybe trying to talk him down is no longer an option...
   PL: Razem z Grzesznikiem {0} raz jeszcze podchodzę do Heathcliffa o Rozdartym Sercu.\n\n“<Nie daj się pożreć tej nienawiści, Heathcliff.>”\n\nCoś podobnego wykrzyczałem już, gdy Sinclair miał się roztopić.\n\nTrzeba czegoś, co naprawdę do niego trafi…\n\n“…!”\n\nZa długo się zastanawiałem?\n\nA może sprowokował go Grzesznik obok, który na wszelki wypadek czekał z wymierzoną bronią?\n\nHeathcliff o Rozdartym Sercu nagle podskoczył i znów przyjął napiętą postawę.\n\nCzyżby słowami nie dało się go już przekonać…
283. [Dziennik wyniku [816602_success_1] — tekst] <color=#ebcaa2>[{0}]</color> %[{1}] {2}/% 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=816602_success_1].content
   (powtórzenie elementu 274 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
284. [Dziennik wyniku [816602_success_2] — tekst] <color=#ebcaa2>[{0}]</color> 체력 {1}, 정신력 {2} 회복
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=816602_success_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}]</color> heals {1} HP and {2} SP
   PL: <color=#ebcaa2>[{0}]</color> odzyskuje {1} HP i {2} Poczytalności
285. [Dziennik wyniku [816602_failure_1] — tekst] <color=#ebcaa2>[{0}]</color> 본체 및 부위 체력 {1} 회복
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=816602_failure_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> heals {1} HP to Core and Part
   PL: <color=#ebcaa2>[{0}]</color>: rdzeń i części odzyskują {1} HP
286. [Dziennik wyniku [816602_failure_2] — tekst] <color=#ebcaa2>[{0}]</color> 정신력 {1} 피해
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=816602_failure_2].content
   (powtórzenie elementu 277 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [817101]: Nelly (AbEvents-a1c6p3)
- plik wydarzenia: `AbEvents-a1c6p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

287. [Wydarzenie Anomalii [817101] — tytuł] 넬리
   źródło: AbEvents-a1c6p3.json :: dataList[id=817101].title
   limit: do 40 znaków
   EN: Nelly
   PL: Nelly
288. [Wydarzenie Anomalii [817101] — opis wydarzenia] 몸과 마음이 피폐해져, 세월에 잠겨가는 이가 우두커니 서있다.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817101].eventDesc
   limit: do 140 znaków
   EN: A woman stands before us. Her body and mind are spent, weighed down, and sinking into the oblivion of time.
   PL: Nieruchomo stoi tu ktoś wyniszczony na ciele i duszy, tonący w upływie lat.
289. [Wydarzenie Anomalii [817101] — pytanie / działanie] 누가 넬리에게 말을 걸까?
   źródło: AbEvents-a1c6p3.json :: dataList[id=817101].behaveDesc
   limit: do 120 znaków
   EN: Who will talk to Nelly?
   PL: Kto zagada do Nelly?
290. [Wydarzenie Anomalii [817101] — wariant 1 — wynik — sukces] {0} 수감자가 넬리에게 다가갔다.\n\n가까이 다가가 살펴본 넬리의 눈에는 기이한 열망이 가득했다.\n\n그건 질투처럼도 보였고, 동시에 무언가를 향한 기대감 같기도 해서…\n\n ”그 사람이…”\n\n“손톱의 화려한 매니큐어만큼이나, 매혹적인 거울을 내게 줬어.”\n\n알 수 없는 감정에 휩싸인 넬리가 몸을 작게 떨며, 서늘한 목소리로 중얼거렸다.\n\n“거기서 봐버린 거야. 내가… 앞으로 어떤 삶을 살게 되는지.”\n\n스산한 쇳소리에 {0} 수감자가 재빨리 뒤로 물러났지만, 조금 늦은 걸까.\n\n넬리의 가방에서 나온 쇠사슬이 {0} 수감자의 팔을 휘감았다.\n\n행동은 제한되었지만, 팔에 묶인 쇠사슬을 반대로 이용할 수 있을지도 모른다.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817101].successDesc[#0]
   limit: do 790 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} approached Nelly.\n\nThere was an odd desire in Nelly's eyes.\n\nPerhaps it was envy, or perhaps it was anticipation...\n\n"She..."\n\n"Gave me a mirror most beautiful, most alluring. It was as gorgeous as a lovely manicure."\n\nNelly shuddered, caught by an ineffable emotion. She mutters in a cold, detached voice.\n\n"There, I saw. The... the kind of life that was laid out before me."\n\n{0} leaped backward, away from the sudden metallic noise, but it was too late.\n\nThe chains that exploded from Nelly's suitcase wrapped around {0}'s arm.\n\nThough {0}'s movements may be restricted... maybe there's a way to use that against Nelly.
   PL: Grzesznik {0} podszedł do Nelly.\n\nZ bliska widać, że jej oczy wypełnia dziwne pragnienie.\n\nWyglądało jak zazdrość, a zarazem jak jakieś wyczekiwanie…\n\n “Ona…”\n\n“Dała mi lustro urzekające jak wymyślny lakier na paznokciach.”\n\nNelly, owładnięta niepojętym uczuciem, zadrżała lekko i wymamrotała chłodnym głosem:\n\n“Zobaczyłam w nim… jakie życie mnie czeka.”\n\nNa złowieszczy szczęk żelaza Grzesznik {0} błyskawicznie odskoczył, ale chyba odrobinę za późno.\n\nŁańcuch, który wysunął się z torby Nelly, oplótł ramię Grzesznika {0}.\n\nRuchy są skrępowane, ale może ten łańcuch na ramieniu da się obrócić przeciw niej.
291. [Wydarzenie Anomalii [817101] — wariant 2 — wynik — sukces] {0} 수감자가 넬리에게 다가갔다.\n\n가까이 다가가 살펴본 넬리의 눈에는 기이한 열망이 가득했다.\n\n그건 질투처럼도 보였고, 동시에 무언가를 향한 기대감 같기도 해서…\n\n ”그 사람이…”\n\n“손톱의 화려한 매니큐어만큼이나, 매혹적인 거울을 내게 줬어.”\n\n알 수 없는 감정에 휩싸인 넬리가 몸을 작게 떨며, 서늘한 목소리로 중얼거렸다.\n\n“거기서 봐버린 거야. 내가… 앞으로 어떤 삶을 살게 되는지.”\n\n스산한 쇳소리에 {0} 수감자가 재빨리 뒤로 물러났지만, 조금 늦은 걸까.\n\n넬리의 가방에서 나온 쇠사슬이 {0} 수감자의 팔을 휘감았다.\n\n“더 이상… 너와 아가씨에게 묶여있지 않을 거야.”\n\n행동은 제한되었지만, 팔에 묶인 쇠사슬을 반대로 이용할 수 있을지도 모른다.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817101].successDesc[#1]
   limit: do 870 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} approached Nelly.\n\nThere was an odd desire in Nelly's eyes.\n\nPerhaps it was envy, or perhaps it was anticipation...\n\n"She..."\n\n"Gave me a mirror most beautiful, most alluring. It was as gorgeous as a lovely manicure."\n\nNelly shuddered, caught by an ineffable emotion. She mutters in a cold, detached voice.\n\n"There, I saw. The... the kind of life that was laid out before me."\n\n{0} leaped backward, away from the sudden metallic noise, but it was too late.\n\nThe chains that exploded from Nelly's suitcase wrapped around {0}'s arm.\n\n"I refuse to be bound by you... and the Miss. It's done."\n\nThough {0}'s movements may be restricted... maybe there's a way to use that against Nelly.
   PL: Grzesznik {0} podszedł do Nelly.\n\nZ bliska widać, że jej oczy wypełnia dziwne pragnienie.\n\nWyglądało jak zazdrość, a zarazem jak jakieś wyczekiwanie…\n\n “Ona…”\n\n“Dała mi lustro urzekające jak wymyślny lakier na paznokciach.”\n\nNelly, owładnięta niepojętym uczuciem, zadrżała lekko i wymamrotała chłodnym głosem:\n\n“Zobaczyłam w nim… jakie życie mnie czeka.”\n\nNa złowieszczy szczęk żelaza Grzesznik {0} błyskawicznie odskoczył, ale chyba odrobinę za późno.\n\nŁańcuch, który wysunął się z torby Nelly, oplótł ramię Grzesznika {0}.\n\n“Już nigdy… nie będę uwiązana do ciebie ani do panienki.”\n\nRuchy są skrępowane, ale może ten łańcuch na ramieniu da się obrócić przeciw niej.
292. [Wydarzenie Anomalii [817101] — wariant 1 — wynik — porażka] {0} 수감자가 넬리에게 다가갔다.\n\n가까이 다가가 살펴본 넬리의 눈에는 기이한 열망이 가득했다.\n\n그건 질투처럼도 보였고, 동시에 무언가를 향한 기대감 같기도 해서…\n\n“그 사람이…”\n\n“손톱의 화려한 매니큐어만큼이나, 매혹적인 거울을 내게 줬어.”\n\n알 수 없는 감정에 휩싸인 넬리가 몸을 작게 떨며, 서늘한 목소리로 중얼거렸다.\n\n“거기서 봐버린 거야. 내가… 앞으로 어떤 삶을 살게 되는지.”\n\n서글픈 목소리에 {0} 수감자도 망설임이 생긴 걸까.\n\n넬리의 가방에서 나온 쇠사슬이 {0} 수감자의 전신을 휘감았다.\n\n{0} 수감자가 급소를 훤히 드러낸 채로 난간에 묶였다.\n\n…일단 계속하는 수밖에 없는 걸까.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817101].failureDesc[#0]
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} approached Nelly.\n\nThere was an odd desire in Nelly's eyes.\n\nPerhaps it was envy, or perhaps it was anticipation...\n\n"She..."\n\n"Gave me a mirror most beautiful, most alluring. It was as gorgeous as a lovely manicure."\n\nNelly shuddered, caught by an ineffable emotion. She mutters in a cold, detached voice.\n\n"There, I saw. The... the kind of life that was laid out before me."\n\nPerhaps the sorrow in her voice distracted {0}.\n\nThe chains that exploded from Nelly's suitcase wrapped around {0}'s entire body.\n\n{0} was immediately chained down to the railings, their vitals clearly exposed.\n\n... We have no choice but to continue this fight.
   PL: Grzesznik {0} podszedł do Nelly.\n\nZ bliska widać, że jej oczy wypełnia dziwne pragnienie.\n\nWyglądało jak zazdrość, a zarazem jak jakieś wyczekiwanie…\n\n“Ona…”\n\n“Dała mi lustro urzekające jak wymyślny lakier na paznokciach.”\n\nNelly, owładnięta niepojętym uczuciem, zadrżała lekko i wymamrotała chłodnym głosem:\n\n“Zobaczyłam w nim… jakie życie mnie czeka.”\n\nMoże ten żałosny głos sprawił, że i Grzesznik {0} się zawahał.\n\nŁańcuch z torby Nelly oplótł całe ciało Grzesznika {0}.\n\nGrzesznik {0} został przykuty do balustrady, z odsłoniętymi czułymi punktami.\n\n…Chyba nie pozostaje nic innego, jak walczyć dalej.
293. [Wydarzenie Anomalii [817101] — wariant 2 — wynik — porażka] {0} 수감자가 넬리에게 다가갔다.\n\n가까이 다가가 살펴본 넬리의 눈에는 기이한 열망이 가득했다.\n\n그건 질투처럼도 보였고, 동시에 무언가를 향한 기대감 같기도 해서…\n\n“그 사람이…”\n\n“손톱의 화려한 매니큐어만큼이나, 매혹적인 거울을 내게 줬어.”\n\n알 수 없는 감정에 휩싸인 넬리가 몸을 작게 떨며, 서늘한 목소리로 중얼거렸다.\n\n“거기서 봐버린 거야. 내가… 앞으로 어떤 삶을 살게 되는지.”\n\n서글픈 목소리에 {0} 수감자도 망설임이 생긴 걸까.\n\n넬리의 가방에서 나온 쇠사슬이 {0} 수감자의 전신을 휘감았다.\n\n“더 이상… 너와 아가씨에게 묶여있지 않을 거야.”\n\n{0} 수감자가 급소를 훤히 드러낸 채로 난간에 묶였다.\n\n…일단 계속하는 수밖에 없는 걸까.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817101].failureDesc[#1]
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} approached Nelly.\n\nThere was an odd desire in Nelly's eyes.\n\nPerhaps it was envy, or perhaps it was anticipation...\n\n"She..."\n\n"Gave me a mirror most beautiful, most alluring. It was as gorgeous as a lovely manicure."\n\nNelly shuddered, caught by an ineffable emotion. She mutters in a cold, detached voice.\n\n"There, I saw. The... the kind of life that was laid out before me."\n\nPerhaps the sorrow in her voice distracted {0}.\n\nThe chains that exploded from Nelly's suitcase wrapped around {0}'s entire body.\n\n"I refuse to be bound by you... and the Miss. It's done."\n\n{0} was immediately chained down to the railings, their vitals clearly exposed.\n\n... We have no choice but to continue this fight.
   PL: Grzesznik {0} podszedł do Nelly.\n\nZ bliska widać, że jej oczy wypełnia dziwne pragnienie.\n\nWyglądało jak zazdrość, a zarazem jak jakieś wyczekiwanie…\n\n“Ona…”\n\n“Dała mi lustro urzekające jak wymyślny lakier na paznokciach.”\n\nNelly, owładnięta niepojętym uczuciem, zadrżała lekko i wymamrotała chłodnym głosem:\n\n“Zobaczyłam w nim… jakie życie mnie czeka.”\n\nMoże ten żałosny głos sprawił, że i Grzesznik {0} się zawahał.\n\nŁańcuch z torby Nelly oplótł całe ciało Grzesznika {0}.\n\n“Już nigdy… nie będę uwiązana do ciebie ani do panienki.”\n\nGrzesznik {0} został przykuty do balustrady, z odsłoniętymi czułymi punktami.\n\n…Chyba nie pozostaje nic innego, jak walczyć dalej.
294. [Dziennik wyniku [817101_log_1_1] — tekst] <color=#ebcaa2>[{0}]</color>에게 %[{1}] {2}/% 부여
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817101_log_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}]</color> gains %{2} [{1}]/%
   PL: <color=#ebcaa2>[{0}]</color> otrzymuje %[{1}] {2}/%
295. [Dziennik wyniku [817101_log_1_2] — tekst] <color=#ebcaa2>[{0}]</color>에게 다음 턴에 %[{1}] {2}/% 부여
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817101_log_1_2].content
   (powtórzenie elementu 276 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [817302]: 817302 (AbEvents-a1c6p3)
- plik wydarzenia: `AbEvents-a1c6p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

296. [Wydarzenie Anomalii [817302] — opis wydarzenia] “대체… 어떻게 된 거야…”\n\n가냘프고 애처로운 목소리가 떨림을 가득 안은 채 울려대고 있다.\n\n“내가 바란 건 이런게 아니였어…”\n\n무척 혼란스러운 듯한 그 목소리에게 조심스럽게 말을 건네 본다.\n\n“<그럼 역시, 이 일들이 벌어진 게…>”\n\n“나만을 위한 히스클리프 같은 건 애초에 바란 적 없었어…”\n\n…우리의 목소리가 닿는 것 같지는 않았다.\n\n“난 그저, 모든 히스클리프의 행복을 바랐을 뿐인데.”\n\n“단지… 그걸 위해 나라는 존재를 전부 죽이고 싶었을 뿐이라고…”\n\n“제발… 누군가 도와줘.”\n\n“아무도 들을 수 없는 거야?!”
   źródło: AbEvents-a1c6p3.json :: dataList[id=817302].eventDesc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "What is... happening...?"\n\nA frail, desperate voice echoes. The voice shudders so terribly.\n\n"This is not at all what I wished for, no..."\n\nI carefully ask the voice a question.\n\n"<So all of this is...>"\n\n"I never wanted a Heathcliff who exists for Catherine and only Catherine..."\n\n... I don't think she can hear our voices.\n\n"All I wanted... was for every Heathcliff to be happy..."\n\n"All I wanted... was to kill every existence of myself..."\n\n"Please, someone... help me."\n\n"Can anyone hear me?!"
   PL: “Co… co się stało…”\n\nWątły, żałosny głos rozbrzmiewa, cały drżący.\n\n“Nie tego chciałam…”\n\nOstrożnie odzywam się do tego głosu, który brzmi na okropnie zagubiony.\n\n“<Czyli jednak to wszystko…>”\n\n“Nigdy nie chciałam Heathcliffa, który istniałby tylko dla mnie…”\n\n…Nasze głosy chyba do niej nie docierały.\n\n“Chciałam tylko, żeby każdy Heathcliff był szczęśliwy.”\n\n“Dlatego… chciałam tylko zabić każde wcielenie siebie…”\n\n“Proszę… niech ktoś mi pomoże.”\n\n“Nikt mnie nie słyszy?!”
297. [Wydarzenie Anomalii [817302] — pytanie / działanie] 우리가 듣고 있다고, 소리내어 외친다.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817302].behaveDesc
   limit: do 120 znaków
   EN: Shout. Shout that we can hear her.
   PL: Krzyknąć na głos, że ją słyszymy.
298. [Wydarzenie Anomalii [817302] — wariant 1 — wynik — sukces] “이건…”\n\n어디선가 황금가지의 따스한 빛이 뿜어져 나온다.\n\n“히스클리프, 너니? 네가 있는 거야?”\n\n“그, 그래! 캐시! 내가 왔어! 내가…”\n\n설움, 기쁨, 분노, 애착… 많은 감정이 히스클리프에게서 느껴진다.\n\n“아아… 들리지 않아…”\n\n그리고 그 감정은, 캐서린의 목소리에서도 느껴진다.\n\n“젠장…”\n\n따뜻한 기운이 천천히 힘을 잃어가는 것이 느껴진다.\n\n…더는 캐서린의 목소리가 들리진 않는다.\n\n“쯧, 순탄하게 흘러갈 거라곤 기대도 안 했다고.”\n\n히스클리프는 실망 대신 의지를 다지며, 앞을 향해 나아갔다.\n\n…수감자들도 그런 그의 뒤로, 하나 둘 무기를 고쳐 쥐며 천천히 나아간다.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817302].successDesc[#0]
   limit: do 840 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "This is..."\n\nThe warm light of the Golden Bough begins emanating from somewhere.\n\n"Heathcliff?! Is that you?"\n\n"Y-yeah, Cathy! I'm back! I'm..."\n\nSorrow. Joy. Wrath. Obsession... I can feel the storm of emotions raging within Heathcliff.\n\n"Oh... Yet all is silent... I cannot hear his voice..."\n\nThe same emotions can be felt from Catherine's voice.\n\n"Bloody hell..."\n\nCold slowly takes over the warmth as it grows weaker.\n\nI can no longer hear Catherine's voice.\n\n"Tsk. I knew that it won't be this easy."\n\nBut Heathcliff refuses to let disappointment hold him back. Instead, he forges on with determination.\n\n... The other Sinners follow suit, prepared for battle.
   PL: “To…”\n\nSkądś wylewa się ciepłe światło Złotej Gałęzi.\n\n“Heathcliff, to ty? Jesteś tu?”\n\n“T-tak! Cathy! Przyszedłem! To ja…”\n\nŻal, radość, gniew, przywiązanie… od Heathcliffa bije mnóstwo uczuć.\n\n“Ach… nie słyszę…”\n\nI te same uczucia słychać w głosie Catherine.\n\n“Cholera…”\n\nCzuję, jak ciepło powoli słabnie.\n\n…Głosu Catherine już nie słychać.\n\n“Tsk, wcale nie liczyłem, że pójdzie gładko.”\n\nZamiast się zniechęcić, Heathcliff zebrał się w sobie i ruszył naprzód.\n\n…Za nim, jeden po drugim, poprawiając chwyt na broni, powoli ruszają Grzesznicy.
299. [Wydarzenie Anomalii [817302] — wariant 1 — wynik — porażka] “<들리지 않는 건가…>”\n\n히스클리프와 함께 소리쳐보았지만, 닿지는 않는 듯…\n\n숨죽여 우는 캐서린의 목소리만이 자그맣게 들릴 뿐이다.\n\n“…괜찮아. 순탄하게 흘러갈 거라곤 기대도 안했어.”\n\n“저건… 분명히 캐시의 목소리니까.”\n\n“들을 때까지 외쳐주겠어. 더는 도망치지 않을 거라고.”\n\n아드득 이를 갈며 의지를 다지는 히스클리프의 옆으로, 기운을 얻은 듯한 수감자들이 나란히 선다.\n\n그래, 아직 기회는 남아있을 거야.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817302].failureDesc[#0]
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "<I don't think she can hear us...>"\n\nHeathcliff and I shouted as hard as we could, but none of our words reached her.\n\nIt is complete silence, save for Catherine's quiet weeping.\n\n"... That's okay. I didn't think it'd be this easy."\n\n"But that... that is her voice. I'm certain of it."\n\n"I'll shout and shout until she hears me. I'll shout that I'll never run again."\n\nHeathcliff grits his teeth, determined. The other Sinners form a line alongside him, invigorated by his resolve.\n\nYeah. We can still do this.
   PL: “<Nie słyszy nas…?>”\n\nKrzyczałem razem z Heathcliffem, ale chyba nie dotarło…\n\nSłychać tylko cichutki, tłumiony płacz Catherine.\n\n“…Nieważne. Wcale nie liczyłem, że pójdzie gładko.”\n\n“To… to na pewno głos Cathy.”\n\n“Będę krzyczał, aż usłyszy. Że już nigdy nie ucieknę.”\n\nObok Heathcliffa, który zgrzyta zębami, zbierając się w sobie, stają w szeregu Grzesznicy, jakby nabrali otuchy.\n\nTak, jeszcze mamy szansę.
300. [Dziennik wyniku [817302_success_1] — tekst] <color=#ebcaa2>모든 아군의</color> 정신력 {0} 회복
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817302_success_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}
   EN: <color=#ebcaa2>All Sinners</color> heal {0} SP
   PL: <color=#ebcaa2>Wszyscy sojusznicy</color> odzyskują {0} Poczytalności
301. [Dziennik wyniku [817302_success_2] — tekst] <color=#ebcaa2>[{0}]</color>가 이번 전투동안 %{1} {2}/% 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817302_success_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}]</color> gains %{2} {1}/% for the rest of the Encounter
   PL: <color=#ebcaa2>[{0}]</color> w tej walce zyskuje %{1} {2}/%
302. [Dziennik wyniku [817302_success_3] — tekst] <color=#ebcaa2>모든 수감자가 이번 전투동안</color> %{0} {1}/% 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817302_success_3].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}
   EN: <color=#ebcaa2>All Sinners gain</color> %{1} {0}/% for the rest of the Encounter
   PL: <color=#ebcaa2>Wszyscy Grzesznicy w tej walce zyskują</color> %{0} {1}/%
303. [Dziennik wyniku [817302_failure_1] — tekst] <color=#ebcaa2>[{0}]</color>가 이번 전투동안 %{1} {2}/% 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817302_failure_1].content
   (powtórzenie elementu 301 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Dziennik wyniku [817302_failure_2] — tekst] <color=#ebcaa2>모든 수감자가 이번 전투동안</color> {0} {1} 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817302_failure_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}
   EN: <color=#ebcaa2>All Sinners gain</color> {1} {0} for the rest of the Encounter
   PL: <color=#ebcaa2>Wszyscy Grzesznicy w tej walce zyskują</color> {0} {1}

## Spotkanie z Anomalią [817304]: 817304 (AbEvents-a1c6p3)
- plik wydarzenia: `AbEvents-a1c6p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

305. [Wydarzenie Anomalii [817304] — opis wydarzenia] “캐시! 나는…!”\n\n히스클리프가 무어라 소리치려 하자, 새된 비명소리가 머리가 터질 것처럼 쩌렁쩌렁 울린다.\n\n“캐서린!!! 이제 와서 방해하지 마!!!”\n\n“모든 히스클리프를 행복하게 만들기 위해서 전부 죽이기로 약속한 거잖아!!!”\n\n높고 날카로운 목소리 사이에는, 따스한 온기 같은 목소리가 맺혀온다.\n\n“아니… 나는…”\n\n두 캐서린이 서로 싸우고 있는 것일까.\n\n캐서린은 거대한 손을 움찔거리며 비틀대고 있다.\n\n이 틈을 타서 저 손을 무력화시킬 수 있지 않을까?
   źródło: AbEvents-a1c6p3.json :: dataList[id=817304].eventDesc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Cathy, I...!"\n\nJust as Heathcliff began to speak, a shrill cry tears through our heads.\n\n"Catherine!!! Do not obstruct me now!!!"\n\n"We promised, didn't we? We promised to kill all of us so that Heathcliff may find happiness!!!"\n\nThat cutting voice is tinged with an odd warmth, like a different voice.\n\n"No, I..."\n\nMaybe the two Catherines are vying for control.\n\nOne of her colossal hands is twitching and stumbling.\n\n... Maybe this is our chance to neutralize that hand.
   PL: “Cathy! Ja…!”\n\nGdy Heathcliff próbuje coś wykrzyczeć, rozlega się przenikliwy wrzask, od którego zdaje się pękać głowa.\n\n“Catherine!!! Nie przeszkadzaj mi teraz!!!”\n\n“Przecież obiecałyśmy, że zabijemy wszystkich Heathcliffów, żeby wszyscy byli szczęśliwi!!!”\n\nSpośród wysokich, ostrych tonów przebija się głos ciepły jak żywe ciepło.\n\n“Nie… ja…”\n\nCzy to dwie Catherine walczą ze sobą?\n\nCatherine chwieje się, a jej ogromne dłonie drgają.\n\nMoże wykorzystać tę chwilę, by unieszkodliwić te dłonie?
306. [Wydarzenie Anomalii [817304] — pytanie / działanie] 어떤 수감자를 보낼까?
   źródło: AbEvents-a1c6p3.json :: dataList[id=817304].behaveDesc
   limit: do 120 znaków
   EN: Who will step forth?
   PL: Którego Grzesznika wysłać?
307. [Wydarzenie Anomalii [817304] — wariant 1 — wynik — sukces] [{0}] 수감자는 금방 내 의도를 파악하고, 순식간에 그 거대한 손을 향해 뛰쳐나갔다.\n\n“이, 이럴 수가…!”\n\n역시 예상할 수 없었던 건지, 거대한 손은 순식간에 무력화되었다.\n\n직감적으로 알 수 있었다.\n\n이제, 얼마 남지 않았다는 것을.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817304].successDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] immediately knew what I was going for, and leapt toward the hand.\n\n"T-this can't be...!"\n\nGood. We caught her off guard... and neutralized the hand.\n\nI instinctively knew...\n\n... that we were so, so close.
   PL: Grzesznik {0} od razu pojął mój zamiar i rzucił się ku ogromnej dłoni.\n\n“N-niemożliwe…!”\n\nTego się nie spodziewała, bo dłoń w mgnieniu oka została unieszkodliwiona.\n\nWyczułem to instynktownie.\n\nJuż niewiele zostało.
308. [Wydarzenie Anomalii [817304] — wariant 2 — wynik — sukces] “말 안해도 알아…!”\n\n히스클리프는 그 어느 때 보다 진지한 표정으로 거대한 손을 향해 달려나갔다.\n\n“큭, 히스클리프…!”\n\n“내 캐시를 내놔… 아직 전해야 할 말이 남았다고…!”\n\n히스클리프의 돌발적인 공격에 당황한 듯, 거대한 손은 별다른 저항도 못하고 무력화 되었다.\n\n직감적으로 알 수 있었다.\n\n이제, 얼마 남지 않았다는 것을.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817304].successDesc[#1]
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "I know exactly what you mean...!"\n\nHeathcliff wears the most serious expression I've seen from him as he rushes toward the great hand.\n\n"Agh, Heathcliff...!"\n\n"Give my Cathy back... There's so much that I have to tell her...!"\n\nHeathcliff's sudden assault took the hand completely off guard, successfully neutralizing it.\n\nI instinctively knew...\n\n... that we were so, so close.
   PL: “Nie musisz mówić, wiem…!”\n\nHeathcliff z poważniejszą niż kiedykolwiek miną rzucił się ku ogromnej dłoni.\n\n“Kh, Heathcliff…!”\n\n“Oddawaj moją Cathy… Muszę jej jeszcze coś powiedzieć…!”\n\nZaskoczona nagłym atakiem Heathcliffa ogromna dłoń, niezdolna do większego oporu, została unieszkodliwiona.\n\nWyczułem to instynktownie.\n\nJuż niewiele zostało.
309. [Wydarzenie Anomalii [817304] — wariant 1 — wynik — porażka] [{0}] 수감자는 금방 내 의도를 파악하고, 순식간에 그 거대한 손을 향해 뛰쳐나갔다.\n\n“저리 꺼져!!!”\n\n하지만 그 혼란 속에서, 오히려 상관 없는 자가 달려드는 것이 더 신경 쓰였던 모양이다.\n\n{0} 수감자는 간발의 차이로 휘둘러 쳐지는 손을 피할 수 있었다.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817304].failureDesc[#0]
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] immediately knew what I was going for, and leapt toward the hand.\n\n"BEGONE!!!"\n\nPerhaps someone she deemed to be irrelevant stood out even more in that chaos.\n\n{0} barely managed to duck under the swinging hand.
   PL: Grzesznik {0} od razu pojął mój zamiar i rzucił się ku ogromnej dłoni.\n\n“Precz!!!”\n\nAle w tym zamęcie bardziej ją chyba rozdrażnił obcy, który na nią natarł.\n\nGrzesznik {0} o włos uniknął zamachu dłoni.
310. [Wydarzenie Anomalii [817304] — wariant 2 — wynik — porażka] “말 안해도 알아…!”\n\n히스클리프는 그 어느 때 보다 진지한 표정으로 거대한 손을 향해 달려나갔다.\n\n“히스클리프?! 어떻게 이런…”\n\n하지만 그 혼란 속에서, 히스클리프가 움직이는 건 정확하게 알아차릴 수 있었던 걸까.\n\n“젠장!”\n\n히스클리프는 간발의 차이로 휘둘러 쳐지는 손을 피할 수 있었다.\n\n“<히스클리프…>”\n\n“기어 들어가는 목소리로 말하지 마라, 시계 대가리…”\n\n“난 이제 절대 포기 안하니까.”
   źródło: AbEvents-a1c6p3.json :: dataList[id=817304].failureDesc[#1]
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "I know exactly what you're trying to do...!"\n\nHeathcliff wears the most serious expression I've seen from him as he rushes toward the great hand.\n\n"Heathcliff?! How could...!"\n\nShe immediately recognized Heathcliff, even amidst all this chaos.\n\n"Shite!"\n\nHeathcliff barely managed to duck under the swinging hand.\n\n"<Heathcliff...>"\n\n"Don't look so down, Clockhead. Be bold."\n\n"I ain't giving up again. I'll never give up."
   PL: “Nie musisz mówić, wiem…!”\n\nHeathcliff z poważniejszą niż kiedykolwiek miną rzucił się ku ogromnej dłoni.\n\n“Heathcliff?! Jak to…”\n\nAle nawet w tym zamęcie ruchy Heathcliffa najwyraźniej dało się bezbłędnie wyczuć.\n\n“Cholera!”\n\nHeathcliff o włos uniknął zamachu dłoni.\n\n“<Heathcliff…>”\n\n“Nie mamrocz tak pod nosem, Zegarowy Łbie…”\n\n“Ja już nigdy się nie poddam.”
311. [Dziennik wyniku [817304_success_1] — tekst] <color=#ebcaa2>[{0}] 수감자의</color> 정신력 {1} 회복
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817304_success_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> heals {1} SP
   PL: <color=#ebcaa2>Grzesznik [{0}]</color> odzyskuje {1} Poczytalności
312. [Dziennik wyniku [817304_success_2] — tekst] [{0}]가 {1}턴 동안 %{2} {3}/%을 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817304_success_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}
   EN: [{0}] gains %{3} {2}/% for {1} turn(s)
   PL: [{0}] zyskuje %{2} {3}/% (tury: {1})
313. [Dziennik wyniku [817304_success_3] — tekst] 모든 캐서린의 양손이 {0}턴동안 %{1} {2}/%를 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817304_success_3].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Every Catherine's both hands gain %{2} {1}/% for {0} turn(s)
   PL: Obie dłonie każdej Catherine zyskują %{1} {2}/% (tury: {0})
314. [Dziennik wyniku [817304_success_4] — tekst] 모든 캐서린의 양손이 {0}턴동안 %{1} {2}/%를 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817304_success_4].content
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
315. [Dziennik wyniku [817304_failure_2] — tekst] 모든 캐서린의 양손이 {0}턴동안 %{1} {2}/%를 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817304_failure_2].content
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
316. [Dziennik wyniku [817304_failure_1] — tekst] [{0}]가 {1}턴 동안 %{2} {3}/%을 얻음
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817304_failure_1].content
   (powtórzenie elementu 312 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [817305]: 817305 (AbEvents-a1c6p3)
- plik wydarzenia: `AbEvents-a1c6p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

317. [Wydarzenie Anomalii [817305] — opis wydarzenia] 젠장… 여긴…\n\n캐시가 갇혀있던… 관인가.\n\n차갑고… 너무 어두워.\n\n…이딴 곳에서 줄곧…\n\n나의… 행복을 위해서…\n\n어두운 곳을 그렇게 싫어하던 네가…
   źródło: AbEvents-a1c6p3.json :: dataList[id=817305].eventDesc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Dammit, this is...\n\n... Cathy's coffin.\n\nIt's so cold... and dark inside.\n\n... You remained trapped here all along...\n\nJust for... my happiness...\n\nYou, who hated the dark so, so much...
   PL: Cholera… Tutaj…\n\nTo trumna… w której zamknięta była Cathy?\n\nZimno… i tak ciemno.\n\n…Przez cały czas w takim miejscu…\n\nDla mojego… szczęścia…\n\nTy, która tak nienawidziłaś ciemności…
318. [Wydarzenie Anomalii [817305] — pytanie / działanie] 관을 박차고 나온다.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817305].behaveDesc
   limit: do 120 znaków
   EN: Burst forth from the coffin.
   PL: Wykopać wieko i wyjść z trumny.
319. [Wydarzenie Anomalii [817305] — wariant 1 — wynik — sukces] 내가… 끝까지 들을 수 있었다면 얼마나 좋았을까.\n\n내가… 도망치지 않고 네게 말할 수 있었다면 얼마나 좋았을까.\n\n한심하고… 거지같네.\n\n하지만!\n\n“…!”\n\n“관을 박차고 나온 거냐. 히스클리프!”\n\n“쓸모 없는 짓거리군... 차라리 거기서 평생의 후회만을 떠올리며 죽는게 나았을 것을!”\n\n“닥쳐.”\n\n마지막까지 도망가진 않을 거다.\n\n너무 늦어버렸지만, 영영 늦기 전에… 나는 이 기회를 잡겠어.\n\n비록 내가 행복해지는 미래는 아니더라도.\n\n네가 행복해지는 결말은 아니더라도.\n\n우리가 나누지 못한 대화가 마무리되지 않는 한…\n\n그 누구도 행복할 수 없다는 건 확실하니까.\n\n“…그렇구나.”\n\n“맞아. 두려워서 말을 꺼내지 못한 채로 네 행복을 바랐던 것부터… 틀렸던 건데.”\n\n얼핏.\n\n캐시의 목소리가 들린 것 같았다.
   źródło: AbEvents-a1c6p3.json :: dataList[id=817305].successDesc[#0]
   limit: do 1140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If... if only I waited to hear your words to the end.\n\nIf only I... didn't run away. If only I approached you to talk to you first.\n\nWhat a witless mess I am.\n\nBUT...!\n\n“…!”\n\n"So you've broken free from the coffin, Heathcliff?"\n\n"Pointless. It's all pointless...! You should have remained in there, suffocating in the worst regret of your life!"\n\n“Shut your trap.”\n\nI won't run anymore. Not here, at the end of all things.\n\nI know it's too late. But... I will take this chance before even this passes forever.\n\nEven if this chance won't lead me to my happiness.\n\nEven if this path won't end with your happiness.\n\nBecause I know for certain that, as long as our words are left unsaid...\n\n... no one will ever be happy.\n\n“…I see.”\n\n"You're right. To wish for your happiness without even talking to you first, out of fear... I... should never have done that. I was wrong."\n\nI think...\n\nI heard Cathy's voice.
   PL: Gdybym tylko… mógł wysłuchać cię do końca.\n\nGdybym tylko… nie uciekł i zdołał ci powiedzieć.\n\nŻałosne… i parszywe.\n\nAle!\n\n“…!”\n\n“Wyrwałeś się z trumny, Heathcliff!”\n\n“Daremny trud… Lepiej było tam zdechnąć, rozpamiętując żal całego życia!”\n\n“Zamknij się.”\n\nTym razem nie ucieknę. Do samego końca.\n\nJest już za późno, ale zanim będzie za późno na zawsze… chwycę tę szansę.\n\nNawet jeśli to nie przyszłość, w której ja będę szczęśliwy.\n\nNawet jeśli to nie zakończenie, w którym ty będziesz szczęśliwa.\n\nDopóki nie dokończymy rozmowy, której nie zdołaliśmy odbyć…\n\nnikt nie będzie szczęśliwy, to pewne.\n\n“…Rozumiem.”\n\n“Tak. Błąd zaczął się już wtedy, gdy ze strachu milczałam i tylko życzyłam ci szczęścia.”\n\nPrzez moment.\n\nWydało mi się, że słyszę głos Cathy.
320. [Dziennik wyniku [817305_1] — tekst] [{0}]의 <color=#80c9ff>정신력 최대로 회복</color>
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817305_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#80c9ff>, </color>, {0}
   EN: [{0}] <color=#80c9ff>fully heals SP</color>
   PL: [{0}]: <color=#80c9ff>Poczytalność w pełni odnowiona</color>
321. [Dziennik wyniku [817305_2] — tekst] <color=#ebcaa2>모든 수감자의</color> <color=#80c9ff>정신력 {0} 회복</color>
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817305_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#80c9ff>, {0}
   EN: <color=#ebcaa2>All Sinners</color> <color=#80c9ff>heal {0} SP.</color>
   PL: <color=#ebcaa2>Wszyscy Grzesznicy</color> <color=#80c9ff>odzyskują {0} Poczytalności</color>
322. [Dziennik wyniku [817305_3] — tekst] [{0}]의 {1}가 {2}로 변경됨
   źródło: AbEventsResultLog-a1c6p3.json :: dataList[id=817305_3].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: [{0}]'s {1} changes to {2}
   PL: [{0}]: {1} zmienia się na {2}

## Spotkanie z Anomalią [837901]: 837901 (AbEvents-a1c7p3)
- plik wydarzenia: `AbEvents-a1c7p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

323. [Wydarzenie Anomalii [837901] — wstęp] 뾰족한 못이 잔뜩 박힌 곰 인형이 아련한 기색으로 우리를 바라본다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=837901].prevDesc
   limit: do 120 znaków
   EN: A bear plush looks at us with a sad expression. Several sharp nails are impaling its body.
   PL: Pluszowy miś, cały najeżony ostrymi gwoździami, patrzy na nas tęsknie.

## Spotkanie z Anomalią [837902]: 837902 (AbEvents-a1c7p3)
- plik wydarzenia: `AbEvents-a1c7p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

324. [Wydarzenie Anomalii [837902] — pytanie / działanie] 어떻게 할까?
   źródło: AbEvents-a1c7p3.json :: dataList[id=837902].behaveDesc
   limit: do 120 znaków
   EN: What will you do?
   PL: Co robimy?
325. [Wydarzenie Anomalii [837902] — wariant 1 — wynik — sukces] {0} 수감자가 곰 인형을 안아주었다.\n\n뾰족한 못에 전신을 찔리고 있지만…\n\n그럼에도 {0} 수감자는 행복한 곰 인형의 몸짓에 기분이 한결 좋아진 것 같다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=837902].successDesc[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} gave the bear plush a hug.\n\nEven as its nails dig into {0}'s skin...\n\n... the happily bouncing bear plush seemed to have soothed the Sinner's feelings.
   PL: Grzesznik {0} przytulił pluszowego misia.\n\nOstre gwoździe kłują całe ciało, a jednak…\n\nszczęśliwe podrygi misia chyba wyraźnie poprawiły Grzesznikowi {0} nastrój.
326. [Wydarzenie Anomalii [837902] — wariant 1 — wynik — porażka] {0} 수감자가 곰 인형을 안아주었다.\n\n유독 뭉툭 튀어나온 못이 {0} 수감자의 어깨를 찔렀다.\n\n그럼에도 {0} 수감자는 행복한 곰 인형의 몸짓에 기분이 한결 나아진 것 같다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=837902].failureDesc[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} gave the bear plush a hug.\n\nA particularly blunt nail digs into {0}'s skin...\n\n... the happily bouncing bear plush seemed to have soothed the Sinner's feelings.
   PL: Grzesznik {0} przytulił pluszowego misia.\n\nWyjątkowo tępy, sterczący gwóźdź wbił się Grzesznikowi {0} w ramię.\n\nA jednak szczęśliwe podrygi misia chyba wyraźnie poprawiły Grzesznikowi {0} nastrój.
327. [Dziennik wyniku [837902_1] — tekst] <color=#ebcaa2>[{0}] 수감자</color>가 <color=#e30000>{1}만큼 체력 피해</color>, <color=#80c9ff>{2}만큼 정신력 회복</color>
   źródło: AbEventsResultLog-a1c7p3.json :: dataList[id=837902_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, <color=#80c9ff>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}]</color> <color=#e30000>takes {1} HP damage</color>, and <color=#80c9ff>heals {2} SP</color>
   PL: <color=#ebcaa2>Grzesznik [{0}]</color>: <color=#e30000>{1} obrażeń HP</color>, <color=#80c9ff>+{2} Poczytalności</color>
328. [Dziennik wyniku [837902_2] — tekst] <color=#ebcaa2>[{0}]</color>가 매턴 %[{1}] {2}/% 얻음
   źródło: AbEventsResultLog-a1c7p3.json :: dataList[id=837902_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}]</color> gains %{2} [{1}]/% every turn
   PL: <color=#ebcaa2>[{0}]</color> co turę otrzymuje %[{1}] {2}/%

## Spotkanie z Anomalią [837601]: Rose Hunter (AbEvents-a1c7p3)
- plik wydarzenia: `AbEvents-a1c7p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

329. [Wydarzenie Anomalii [837601] — tytuł] 장미 사냥꾼
   źródło: AbEvents-a1c7p3.json :: dataList[id=837601].title
   limit: do 40 znaków
   EN: Rose Hunter
   PL: Łowczyni Róż
330. [Wydarzenie Anomalii [837601] — wstęp] 장미사냥꾼은 가시 올가미를 능숙하게 원형으로 돌리고 있다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=837601].prevDesc
   limit: do 120 znaków
   EN: The Rose Hunter expertly swings the Barbed Lasso over his head.
   PL: Łowczyni Róż wprawnie kręci młynka kolczastą pętlą.
331. [Wydarzenie Anomalii [837601] — opis wydarzenia] 올가미는 우리를 정확히 겨누고 있다.\n\n그 순간, 힘을 잔뜩 받은 올가미가 수감자들을 향해 휘둘러진다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=837601].eventDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The lasso is aiming straight for us...\n\nThe lasso, powered on by the hunter's movements, flies right at us.
   PL: Pętla mierzy prosto w nas.\n\nI nagle, ciśnięta z całej siły, mknie w stronę Grzeszników.
332. [Wydarzenie Anomalii [837601] — pytanie / działanie] 누가 앞으로 나설까?
   źródło: AbEvents-a1c7p3.json :: dataList[id=837601].behaveDesc
   limit: do 120 znaków
   EN: Who will step forth?
   PL: Kto wystąpi naprzód?
333. [Wydarzenie Anomalii [837601] — wariant 1 — wynik — sukces] 가시 올가미를 {0} 수감자가 정확히 쳐냈다.\n\n날아온 올가미는 빠른 속도로 반대방향으로 날아갔다.\n\n장미 사냥꾼은 당황한 듯 주춤거린다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=837601].successDesc[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: With lightning-fast reflexes, {0} deflects the barbed lasso to the side.\n\nThe lasso, deflected, flies in the other direction.\n\nThe Rose Hunter hesitates, surprised by the turn of events.
   PL: Grzesznik {0} celnie odbija kolczastą pętlę.\n\nPętla z impetem odlatuje w przeciwną stronę.\n\nŁowczyni Róż waha się, jakby zbita z tropu.
334. [Wydarzenie Anomalii [837601] — wariant 1 — wynik — porażka] 가시 올가미가 정확히 {0} 수감자를 후려쳤다.\n\n고통에 신음하는 수감자를 보며, 장미 사냥꾼은 더욱 기세를 올린다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=837601].failureDesc[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The barbed lasso struck {0} hard.\n\nWatching the Sinner writhing in pain seems to have invigorated the Rose Hunter.
   PL: Kolczasta pętla smaga Grzesznika {0} z całej siły.\n\nNa widok Grzesznika jęczącego z bólu Łowczyni Róż nabiera jeszcze większego animuszu.
335. [Dziennik wyniku [837601_success_1_1] — tekst] 장미 사냥꾼 <color=#e30000>공격 레벨 감소 3, 방어 레벨 감소 3</color> 얻음
   źródło: AbEventsResultLog-a1c7p3.json :: dataList[id=837601_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#e30000>, </color>
   EN: The Rose Hunter gains <color=#e30000>3 Offense Level Down and 3 Defense Level Down</color>
   PL: Łowczyni Róż otrzymuje <color=#e30000>3 Spadku Poziomu Ataku i 3 Spadku Poziomu Obrony</color>
336. [Dziennik wyniku [837601_success_1_2] — tekst] 장미 사냥꾼 <color=#e30000>공격 레벨 감소 3, 방어 레벨 감소 3</color> 얻음
   źródło: AbEventsResultLog-a1c7p3.json :: dataList[id=837601_success_1_2].content
   (powtórzenie elementu 335 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Dziennik wyniku [837601_failure_1_1] — tekst] {0} 수감자 <color=#e30000>최대 체력의 15%만큼 피해</color> 입음
   źródło: AbEventsResultLog-a1c7p3.json :: dataList[id=837601_failure_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#e30000>, </color>, {0}
   EN: {0} takes <color=#e30000>damage equal to 15% of their max HP</color>
   PL: Grzesznik {0} otrzymuje <color=#e30000>obrażenia równe 15% maks. HP</color>
338. [Dziennik wyniku [837601_failure_1_2] — tekst] 장미 사냥꾼 <color=#f8c200>공격 레벨 증가 3, 방어 레벨 증가 3</color> 얻음
   źródło: AbEventsResultLog-a1c7p3.json :: dataList[id=837601_failure_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>
   EN: The Rose Hunter gains <color=#f8c200>3 Offense Level Up and 3 Defense Level Up</color>
   PL: Łowczyni Róż otrzymuje <color=#f8c200>3 Wzrostu Poziomu Ataku i 3 Wzrostu Poziomu Obrony</color>

## Spotkanie z Anomalią [1070102]: 1070102 (AbEvents-a1c7p3)
- plik wydarzenia: `AbEvents-a1c7p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

339. [Wydarzenie Anomalii [1070102] — opis wydarzenia] 따로 해야하는 일이 없던 고해소로 다시 가는 건 어떨까?\n\n몇몇 수감자의 의견에 따라 고해소에 다시 가보기로 했다.\n\n죄를 고백하고, 상담을 받으실 분은 이쪽으로 와주세요.\n\n안쪽에서 목소리가 들려온다.\n\n그 말에 따라 죄를 고백하면 나갈 수 있는 길이 열릴지도 모른다.\n\n어떤 수감자가 진솔한 마음을 내보일 수 있을까?
   źródło: AbEvents-a1c7p3.json :: dataList[id=1070102].eventDesc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Maybe we can visit the Confessional again; we didn't do much there earlier.\n\nWe decided to head to the Confessional, as advised by some of the Sinners.\n\n<i>Please come here, should you wish to confess your sins and partake in a consultation.</i>\n\nA voice echoes from inside the confessional.\n\nMaybe, if we were to confess our sins, the path will open before us.\n\nWhich Sinner can bare their honest heart?
   PL: Może wrócić do konfesjonału, w którym wcześniej nie mieliśmy nic do zrobienia?\n\nZa radą kilku Grzeszników postanowiliśmy tam zajrzeć jeszcze raz.\n\n“Kto pragnie wyznać grzechy i zasięgnąć rady, niech podejdzie tutaj.”\n\nZ wnętrza dobiega głos.\n\nMoże jeśli posłuchamy go i wyznamy grzechy, otworzy się droga wyjścia.\n\nKtóry z Grzeszników zdoła szczerze otworzyć serce?
340. [Wydarzenie Anomalii [1070102] — wariant 1 — wynik — sukces] {0} 수감자의 진솔한 이야기에 고해창 너머에 있는 존재가 안타까움을 표한다.\n\n성찰이 필요한 죄로군요.\n\n이 채찍으로 당신의 죄를 다스리면 도움이 될겁니다.\n\n고해창으로 가시가 돋아난 채찍을 받았다.\n\n채찍을 품에 넣자, 공간이 일렁이며 새로운 길이 열렸다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=1070102].successDesc[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The entity past the divider of the Confessional expresses sorrow at {0}'s confession.\n\n<i>Your sin requires heavy introspection.</i>\n\n<i>Discipline your sin with this whip; it will help.</i>\n\nA thorny whip slides under the Confessional divider.\n\nAs we pick up the whip, the space around us warps as a new path opens.
   PL: Po szczerej spowiedzi Grzesznika {0} istota za kratką konfesjonału wyraża współczucie.\n\n“Ten grzech wymaga rachunku sumienia.”\n\n“Okiełznaj swój grzech tym biczem, a wyjdzie ci to na dobre.”\n\nPrzez kratkę podano nam bicz najeżony cierniami.\n\nGdy go schowaliśmy, przestrzeń zafalowała i otworzyła się nowa droga.
341. [Wydarzenie Anomalii [1070102] — wariant 1 — wynik — porażka] {0} 수감자가 이야기를 시작했지만, 표정이 점점 가라앉는다.\n\n진솔한 자신의 이야기를 모르는 이에게 말하는 것이 거북한 듯하다.\n\n수감자의 이야기가 끝나자, 고해창 너머에서 위로와 조언을 건네었다.\n\n이 채찍으로 당신의 죄를 다스리면 도움이 될겁니다.\n\n고해창으로 가시가 돋아난 채찍을 받았다.\n\n죄를 고백해서일까, 공간이 일렁이며 새로운 길이 열렸다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=1070102].failureDesc[#0]
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} stepped up to confess, but their expression becomes increasingly uncomfortable.\n\nIt must be unpleasant, to have to tell an honest story about themselves to a complete stranger.\n\nWhen the Sinner's tale ends, the figure past the divider shares words of consolation and advice.\n\n<i>Perhaps disciplining your sins with this whip may help.</i>\n\nA thorny whip slides gently under the Confessional divider.\n\nPerhaps the confession was the key; the space around us warps, and a new path opens before us.
   PL: Grzesznik {0} zaczął opowiadać, ale z każdą chwilą coraz bardziej posępniał.\n\nChyba niezręcznie jest zwierzać się szczerze komuś zupełnie obcemu.\n\nGdy Grzesznik skończył, zza kratki konfesjonału popłynęły słowa pociechy i rady.\n\n“Okiełznaj swój grzech tym biczem, a wyjdzie ci to na dobre.”\n\nPrzez kratkę podano nam bicz najeżony cierniami.\n\nMoże to dzięki spowiedzi przestrzeń zafalowała i otworzyła się nowa droga.

## Spotkanie z Anomalią [1070401]: 1070401 (AbEvents-a1c7p3)
- plik wydarzenia: `AbEvents-a1c7p3.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

342. [Wydarzenie Anomalii [1070401] — opis wydarzenia] “아쉽지만 기다리고 있는 모험 같은 건 이제 남지 않았습니다.”\n\n”기사도, 종자도 집으로 돌아갈 시간이죠.”\n\n”버티고, 또 버티던 가족의 곁으로.”\n\n”다음 이야기가 궁금하다면, 가시덤불을 헤치고 앞으로 나아가주시죠.”
   źródło: AbEvents-a1c7p3.json :: dataList[id=1070401].eventDesc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "How unfortunate; there were no more adventures waiting for them."\n\n"It was time for the Knight and the Squire to return home."\n\n"To home, where their Family has been enduring and waiting for their return."\n\n"If you would like to know what came to pass thereafter, please make your way through the brambles."
   PL: “Niestety, żadne przygody już na nich nie czekały.”\n\n“Rycerz i giermek musieli wracać do domu.”\n\n“Do rodziny, która trwała i trwała, czekając na nich.”\n\n“Jeśli ciekawi was dalszy ciąg tej historii, przedzierajcie się, proszę, przez cierniste zarośla.”
343. [Wydarzenie Anomalii [1070401] — pytanie / działanie] 어떤 수감자가 앞장 서 덤불 속을 나아갈까?
   źródło: AbEvents-a1c7p3.json :: dataList[id=1070401].behaveDesc
   limit: do 120 znaków
   EN: Who will make a path through the brambles?
   PL: Który Grzesznik poprowadzi nas przez zarośla?
344. [Wydarzenie Anomalii [1070401] — wariant 1 — wynik — sukces] {0} 수감자가 가시덤불을 헤치고 앞으로 나아갔다.\n\n앞서 간 수감자 덕분에 다른 수감자들은 약간의 상처만 입고 무사히 길을 지나갈 수 있었다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=1070401].successDesc[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} walked into the brambles, cutting open a path for us to cross.\n\nThanks to {0}, the other Sinners were able to make their way through the brambles with only a few scratches.
   PL: Grzesznik {0} ruszył przodem, torując drogę przez cierniste zarośla.\n\nDzięki temu pozostali Grzesznicy przeszli bezpiecznie, z ledwie kilkoma zadrapaniami.
345. [Wydarzenie Anomalii [1070401] — wariant 1 — wynik — porażka] {0} 수감자가 가시덤불을 헤치고 앞으로 나아갔다.\n\n앞서 간 수감자가 길을 만드려 했지만, 덤불이 너무 무성하다.\n\n가시덤불을 빠져나왔을 때, 모든 수감자의 몸에 가시가 잔뜩 박혀있었다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=1070401].failureDesc[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} walked into the brambles, trying to cut open a path for the rest of us.\n\nTry as they might, however, the brambles were simply too thick to cross without bloodshed.\n\nEvery Sinner was riddled with thorns by the time we made it through the brambles.
   PL: Grzesznik {0} ruszył przodem, torując drogę przez cierniste zarośla.\n\nPróbował przetrzeć szlak, ale zarośla były zbyt gęste.\n\nGdy wreszcie się z nich wydostaliśmy, wszyscy Grzesznicy byli naszpikowani cierniami.

## Spotkanie z Anomalią [1080101]: 막힌_길_장치_조작 (AbEvents-a1c8p2)
- plik wydarzenia: `AbEvents-a1c8p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

346. [Wydarzenie Anomalii [1080101] — tytuł] 막힌_길_장치_조작
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080101].title
   limit: do 40 znaków
   EN: 막힌_길_장치_조작
   PL: Zablokowana_droga_obsługa_urządzenia
347. [Wydarzenie Anomalii [1080101] — pytanie / działanie] 어떤 수감자가 다이얼을 조작하면 좋을까?
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080101].behaveDesc
   limit: do 120 znaków
   EN: Who will interface with the dial?
   PL: Który Grzesznik zajmie się pokrętłem?
348. [Wydarzenie Anomalii [1080101] — wariant 1 — wynik — sukces] {0} 수감자가 얼마간 다이얼을 움직이자, 쿠구구구하는 굉음과 함께 장치가 작동하기 시작되었다.\n\n‘승인이 완료되었습니다. 곧 출입 허가증이 발급됩니다.’\n\n장치에서 출입증이 나왔다.\n출입증이 있다면… 다른 곳으로 갈 수 있을 것 같다.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080101].successDesc[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} fiddles with the dial for a bit, then with the loud noise of stone grinding against stone, the device activates.\n\n'Authorization granted. Printing entry authorization card...'\n\nAn entry card slipped out of the machine.\nThis should open up a new path for us... probably.
   PL: Grzesznik {0} przez chwilę kręci pokrętłem, aż z głuchym łoskotem urządzenie rusza.\n\n“Autoryzacja zakończona. Za chwilę zostanie wydana przepustka.”\n\nZ urządzenia wysunęła się przepustka.\nZ przepustką… chyba da się dostać gdzie indziej.
349. [Wydarzenie Anomalii [1080101] — wariant 1 — wynik — porażka] {0} 수감자가 한참을 다이얼을 돌렸지만, 아무 일도 일어나지 않는다.\n\n더 이상 앞으로 갈 수 없을 것 같아, 되돌아가기로 했다.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080101].failureDesc[#0]
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} fiddles with the dial for a good while, but nothing happens.\n\nWe decide to turn around; this seems to be a dead end for us.
   PL: Grzesznik {0} długo kręci pokrętłem, ale nic się nie dzieje.\n\nWygląda na to, że dalej nie przejdziemy, więc postanowiliśmy zawrócić.

## Spotkanie z Anomalią [1080601]: 낭떠러지_도전 (AbEvents-a1c8p2)
- plik wydarzenia: `AbEvents-a1c8p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

350. [Wydarzenie Anomalii [1080601] — tytuł] 낭떠러지_도전
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080601].title
   limit: do 40 znaków
   EN: 낭떠러지_도전
   PL: Urwisko_wyzwanie
351. [Wydarzenie Anomalii [1080601] — opis wydarzenia] 2등을 하기 위해선, 동전 하나도 소홀히 여길 수 없다.\n위험하지만… 시도해 보는 수밖에.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080601].eventDesc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We need every single coin we can get to come in second place.\nIt looks dangerous, but... we have to take the risk.
   PL: Żeby zająć drugie miejsce, nie możemy lekceważyć ani jednej monety.\nTo niebezpieczne, ale… trzeba spróbować.
352. [Wydarzenie Anomalii [1080601] — pytanie / działanie] 어떤 수감자가 무사히 다녀올 수 있을까?
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080601].behaveDesc
   limit: do 120 znaków
   EN: Who can we trust to descend and return safely?
   PL: Który Grzesznik zejdzie na dół i wróci cały?
353. [Wydarzenie Anomalii [1080601] — wariant 1 — wynik — sukces] {0} 수감자가 다른 세가들을 제치고 재빠르게 아래로 내려갔다.\n\n‘자, 도전자들이 출발했습니다!’\n‘과연 가장 먼저 동전을 쟁취할 자는 누구일까요!?’\n\n어두컴컴한 잔해 아래서 시끄러운 소리가 계속되었다.\n그러던 중 무언가 무너져 내리는 소리와 함께 비명이 함께 들려왔다.\n\n혹시… 무언가 문제가 생긴 걸까?\n걱정스러운 마음이 들던 찰나, {0} 수감자가 홀로 잔해에서 올라왔다.\n나머지 도전자들은 무사히 돌아오지 못한 듯하다.\n{0} 수감자가 가져온 동전을 챙기고 다음 장소로 향했다.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080601].successDesc[#0]
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} runs past the other clans and begins to rapidly descend.\n\n'Alright, looks like everyone's rushing ahead!'\n'Let's see which of the contestants will manage to grab the coins!'\n\nLoud noises echo from the dark.\nThen, something large crumbles; we can only hear the contestants' screaming.\n\nDid... something go wrong down there?\nJust as I begin to worry, {0} crawls out of the hole, alone.\nThe other candidates didn't make it.\nWe take the coins {0} picked up from the hole and continue on.
   PL: Grzesznik {0}, wyprzedzając inne klany, błyskawicznie schodzi w dół.\n\n“No i śmiałkowie wyruszyli!”\n“Kto pierwszy zdobędzie monety?!”\n\nSpod ciemnego rumowiska wciąż dobiegał hałas.\nAż nagle rozległ się łoskot czegoś walącego się, a wraz z nim krzyki.\n\nCzyżby… coś poszło nie tak?\nGdy zaczynałem się martwić, z rumowiska wyłania się Grzesznik {0}, sam.\nPozostali śmiałkowie chyba nie wrócili cali.\nZabraliśmy monety przyniesione przez Grzesznika {0} i ruszyliśmy dalej.
354. [Wydarzenie Anomalii [1080601] — wariant 1 — wynik — porażka] {0} 수감자가 다른 세가들을 제치고 재빠르게 아래로 내려갔다.\n\n‘자, 도전자들이 출발했습니다!’\n‘과연 가장 먼저 동전을 쟁취할 자는 누구일까요!?’\n\n어두컴컴한 잔해 아래서 시끄러운 소리가 계속되었다.\n그러던 중 무언가 무너져 내리는 소리와 함께 비명이 함께 들려왔다.\n\n혹시… 무언가 문제가 생긴 걸까?\n걱정스러운 마음이 들던 찰나, 다른 도전자가 홀로 잔해에서 올라왔다.\n{0} 수감자는 무사히 돌아오지 못한 듯하다.\n시체를 챙겨 시계를 돌리기 위해….\n다른 수감자들과 함께 {0} 수감자가 내려간 아래로 바삐 떠났다.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080601].failureDesc[#0]
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} runs past the other clans and begins to rapidly descend.\n\n'Alright, looks like everyone's rushing ahead!'\n'Let's see which of the contestants will manage to grab the coins!'\n\nLoud noises echo from the dark.\nThen, something large crumbles; we can only hear the contestants' screaming.\n\nDid... something go wrong down there?\nJust as I begin to worry, a candidate crawls out of the hole, alone.\n{0} didn't return...\nWe need to find their remains and turn the clock...\n... So we hurriedly descend down the hole to look for {0}'s body.
   PL: Grzesznik {0}, wyprzedzając inne klany, błyskawicznie schodzi w dół.\n\n“No i śmiałkowie wyruszyli!”\n“Kto pierwszy zdobędzie monety?!”\n\nSpod ciemnego rumowiska wciąż dobiegał hałas.\nAż nagle rozległ się łoskot czegoś walącego się, a wraz z nim krzyki.\n\nCzyżby… coś poszło nie tak?\nGdy zaczynałem się martwić, z rumowiska wyłania się inny śmiałek, sam.\nGrzesznikowi {0} chyba nie udało się wrócić.\nŻeby zabrać ciało i nakręcić zegar…\npospieszyliśmy z resztą Grzeszników w dół, śladem Grzesznika {0}.

## Spotkanie z Anomalią [1080701]: 죄인_벌주기_1차 (AbEvents-a1c8p2)
- plik wydarzenia: `AbEvents-a1c8p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

355. [Wydarzenie Anomalii [1080701] — tytuł] 죄인_벌주기_1차
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080701].title
   limit: do 40 znaków
   EN: 죄인_벌주기_1차
   PL: Skazaniec_kara_runda_1
356. [Wydarzenie Anomalii [1080701] — opis wydarzenia] 조금이라도 더 동전을 모아야 한다.\n죄수에겐 미안한 일이지만… \n수감자에게 부탁해 벌을 주기로 했다.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080701].eventDesc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We need to collect as many coins as we can, no matter what it takes.\nI feel sorry for the prisoner, but...\n... I ask the Sinners to punish him anyway.
   PL: Musimy zebrać choć trochę więcej monet.\nPrzykro mi z powodu więźnia, ale…\npostanowiłem poprosić Grzesznika o wymierzenie kary.
357. [Wydarzenie Anomalii [1080701] — pytanie / działanie] 어떤 수감자에게 처벌을 맡길까?
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080701].behaveDesc
   limit: do 120 znaków
   EN: Who will punish the condemned?
   PL: Któremu Grzesznikowi powierzyć karę?
358. [Wydarzenie Anomalii [1080701] — wariant 1 — wynik — sukces] {0} 수감자는 힘껏 무기를 휘둘렀다.\n죄수의 고통스러운 목소리에 몇몇 수감자는 귀를 막으며 괴로워했다.\n\n‘훌륭합니다!’\n‘벌을 제대로 내렸으니, 동전을 하나 더 지급해야겠죠?’\n\n동전은 받았지만…\n벌을 준 {0} 수감자의 표정이 좋지 않아 보인다.\n\n‘설령 악행을 저지른 자라고 해도, 이건… 옳지 않은 것 같다네.’\n‘…동감이야. 기분이 더러워졌어.’
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080701].successDesc[#0]
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} swings their weapon with all their might.\nSome Sinners place their hands over their ears, trying to block out the prisoner's pained sobbing.\n\n'Wonderfully done!'\n'Now that's what I call a proper punishment. Here's an extra coin for you!'\n\nWe pick up the coin, but...\n{0} doesn't seem very happy about it.\n\n'He may be a sinner who hath done wrong, yet this... is no justice.'\n'... Yeah. This doesn't feel good at all.'
   PL: Grzesznik {0} zamachuje się bronią z całej siły.\nNa dźwięk jęków więźnia kilku Grzeszników z udręką zatyka uszy.\n\n“Wspaniale!”\n“Kara wymierzona należycie, więc należy się dodatkowa moneta, prawda?”\n\nMonety dostaliśmy, ale…\nGrzesznik {0}, który wymierzył karę, nie ma najlepszej miny.\n\n“Choćby i złoczyńca to był, rzecz to… niegodziwa, zaiste.”\n“…Zgadzam się. Aż mnie zemdliło.”
359. [Wydarzenie Anomalii [1080701] — wariant 1 — wynik — porażka] {0} 수감자는 어설프게 무기를 몇 번 휘두르다 멈춰 섰다.\n더 이상은 하기 싫은 듯 무기를 내려놓자, 소량의 동전을 받을 수 있었다.\n\n동전은 받았지만…\n벌을 준 {0} 수감자의 표정이 좋지 않아 보인다.\n\n‘설령 악행을 저지른 자라고 해도, 이건… 옳지 않은 것 같다네.’\n‘…동감이야. 기분이 더러워졌어.’
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080701].failureDesc[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} swings their weapon, but they can't seem to put much force behind it.\n{0} puts down the weapon, unwilling to continue punishing the condemned. We receive a small bundle of coins as a reward.\n\nWe accepted it, but...\n{0} doesn't seem very happy about it.\n\n'He may be a sinner who hath done wrong, yet this... is no justice.'\n'... Yeah. This doesn't feel good at all.'
   PL: Grzesznik {0} kilka razy niezdarnie macha bronią i staje.\nNajwyraźniej nie chce ciągnąć tego dalej i odkłada broń; dostajemy za to garstkę monet.\n\nMonety dostaliśmy, ale…\nGrzesznik {0}, który wymierzył karę, nie ma najlepszej miny.\n\n“Choćby i złoczyńca to był, rzecz to… niegodziwa, zaiste.”\n“…Zgadzam się. Aż mnie zemdliło.”

## Spotkanie z Anomalią [1080702]: 죄인_벌주기_2차 (AbEvents-a1c8p2)
- plik wydarzenia: `AbEvents-a1c8p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

360. [Wydarzenie Anomalii [1080702] — tytuł] 죄인_벌주기_2차
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080702].title
   limit: do 40 znaków
   EN: 죄인_벌주기_2차
   PL: Skazaniec_kara_runda_2
361. [Wydarzenie Anomalii [1080702] — opis wydarzenia] ‘여기서 끝낼 순 없죠!’\n‘이 죄수는 죄의 무게가 무거운 만큼, 더 많은 벌을 받아야 합니다!’\n‘준비되셨나요?’
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080702].eventDesc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Oho, but we're not stopping here!'\n'This prisoner has committed a very, very serious crime! He deserves more punishment, more!'\n'Are ya ready?!'
   PL: “Na tym nie koniec!”\n“Wina tego więźnia jest tak ciężka, że zasługuje na surowszą karę!”\n“Gotowi?”
362. [Wydarzenie Anomalii [1080702] — pytanie / działanie] 어떤 수감자에게 처벌을 맡길까?
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080702].behaveDesc
   (powtórzenie elementu 357 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
363. [Wydarzenie Anomalii [1080702] — wariant 1 — wynik — sukces] {0} 수감자는 힘껏 무기를 휘둘렀다.\n죄수의 고통스러운 목소리에 몇몇 수감자는 귀를 막으며 괴로워했다.\n\n‘훌륭합니다!’\n‘벌을 제대로 내렸으니, 동전을 하나 더 지급해야겠죠?’\n\n동전은 받았지만…\n벌을 준 {0} 수감자의 표정이 좋지 않아 보인다.\n\n‘그만… 그만하시게. 더는 이 방에 한발짝도 있기 싫다네.’\n‘지금 위에 있는 놈들 길 가다 마주치면… 뒤질 때까지 패버릴 거다.’\n\n죄수가 쓰러져 더 이상 움직이지 않는다.\n…다른 방으로 가자.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080702].successDesc[#0]
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} swings their weapon with all their might.\nSome Sinners place their hands over their ears, trying to block out the prisoner's pained sobbing.\n\n'Wonderfully done!'\n'Now that's what I call a proper punishment. Here's an extra coin for you!'\n\nWe pick up the coin, but...\n{0} doesn't seem very happy about it.\n\n'Cease... cease this, I beseech thee. I wish not to linger in this room for even a moment more.'\n'Those bastards watching us from above... I'm going to beat 'em to death if I ever run into 'em.'\n\nThe condemned collapses to the ground. He no longer moves.\n... Let's move on.
   PL: Grzesznik {0} zamachuje się bronią z całej siły.\nNa dźwięk jęków więźnia kilku Grzeszników z udręką zatyka uszy.\n\n“Wspaniale!”\n“Kara wymierzona należycie, więc należy się dodatkowa moneta, prawda?”\n\nMonety dostaliśmy, ale…\nGrzesznik {0}, który wymierzył karę, nie ma najlepszej miny.\n\n“Dość… dość już, proszę cię. Nie chcę tu bawić ani chwili dłużej.”\n“Jak spotkam na ulicy tych drani, co tam na górze siedzą… będę ich tłukł, aż zdechną.”\n\nWięzień pada i już się nie rusza.\n…Chodźmy do innego pokoju.
364. [Wydarzenie Anomalii [1080702] — wariant 1 — wynik — porażka] {0} 수감자는 어설프게 무기를 몇 번 휘두르다 멈춰 섰다.\n더 이상은 하기 싫은 듯 무기를 내려놓자, 소량의 동전을 받을 수 있었다.\n\n동전은 받았지만…\n벌을 준 {0} 수감자의 표정이 좋지 않아 보인다.\n\n‘그만… 그만하시게. 더는 이 방에 한발짝도 있기 싫다네.’\n‘지금 위에 있는 놈들 길 가다 마주치면… 뒤질 때까지 패버릴 거다.’\n\n죄수가 쓰러져 더 이상 움직이지 않는다.\n…다른 방으로 가자.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080702].failureDesc[#0]
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} swings their weapon, but they can't seem to put much force behind it.\n{0} puts down the weapon, unwilling to continue punishing the condemned. We receive a small bundle of coins as a reward.\n\nWe pick up the coin, but...\n{0} doesn't seem very happy about it.\n\n'Stop... stop this, I beseech thee. I wish not to linger in this room for even a moment more.'\n'Those bastards watching us from above... I'm going to beat 'em to death if I ever run into 'em.'\n\nThe prisoner collapses to the ground. He no longer moves.\n... Let's move on.
   PL: Grzesznik {0} kilka razy niezdarnie macha bronią i staje.\nNajwyraźniej nie chce ciągnąć tego dalej i odkłada broń; dostajemy za to garstkę monet.\n\nMonety dostaliśmy, ale…\nGrzesznik {0}, który wymierzył karę, nie ma najlepszej miny.\n\n“Dość… dość już, proszę cię. Nie chcę tu bawić ani chwili dłużej.”\n“Jak spotkam na ulicy tych drani, co tam na górze siedzą… będę ich tłukł, aż zdechną.”\n\nWięzień pada i już się nie rusza.\n…Chodźmy do innego pokoju.

## Spotkanie z Anomalią [1080801]: 항아리_보기 (AbEvents-a1c8p2)
- plik wydarzenia: `AbEvents-a1c8p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

365. [Wydarzenie Anomalii [1080801] — tytuł] 항아리_보기
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080801].title
   limit: do 40 znaków
   EN: 항아리_보기
   PL: Dzban_zajrzeć
366. [Wydarzenie Anomalii [1080801] — opis wydarzenia] 항아리 안을 살피기 위해 조심스레 다가서자...\n열린 뚜껑 너머로 불길한 기운이 새어 나온다.\n가까이 다가갈수록, 항아리 깊은 곳에서 기묘한 소리가 기어올라 점점 더 커져간다.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080801].eventDesc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We carefully approach the jar to inspect what's inside...\nA potent, ominous energy is seeping from the opening.\nThe closer we get, the louder becomes the eldritch noise crawling out of the depths of the jar.
   PL: Gdy ostrożnie podchodzimy, żeby zajrzeć do dzbana…\nspod uchylonej pokrywy sączy się złowroga aura.\nIm bliżej, tym głośniej z głębi dzbana wypełza dziwny dźwięk.
367. [Wydarzenie Anomalii [1080801] — pytanie / działanie] 누가 항아리 안을 들여다볼까?
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080801].behaveDesc
   limit: do 120 znaków
   EN: Who will peer into the jar?
   PL: Kto zajrzy do dzbana?
368. [Wydarzenie Anomalii [1080801] — wariant 1 — wynik — sukces] {0} 수감자가 항아리 안을 들여다보았다.\n\n‘…!’\n‘…….’\n‘…?’\n\n{0} 수감자가 항아리 안을 보고 알 수 없는 소리를 내뱉기 시작했다.\n다행히 안에 사람이 갇혀있지는 않은 것 같지만…\n더 들여다보게 만들면 위험할 것 같다는 생각이 들었다.\n\n계속 항아리 안을 들여다보는 {0} 수감자를 겨우 떼어냈다.\n떼어낸 수감자의 손에는 어느샌가 낡은 두루마리가 쥐어져 있었다.\n앞으로의 대전에 도움이 될지도 모르니 챙겨가기로 했다.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080801].successDesc[#0]
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} looks into the jar.\n\n‘…!’\n‘…….’\n‘…?’\n\n{0} begins to babble incomprehensibly.\nI don't think there's a person inside the jar, which is good, but...\n... whatever it is, looking at it for too long is clearly dangerous.\n\nWith some effort, we manage to peel {0} away from the jar.\n{0} is holding an old, tattered scroll.\nIt might prove to be useful in the coming battles, so I decide to take it with us.
   PL: Grzesznik {0} zagląda do dzbana.\n\n“…!”\n“…”\n“…?”\n\nPatrząc w dzban, Grzesznik {0} zaczyna wydawać niezrozumiałe dźwięki.\nNa szczęście w środku chyba nikt nie jest uwięziony, ale…\nprzyszło mi do głowy, że dalsze patrzenie może być niebezpieczne.\n\nLedwo odciągnęliśmy Grzesznika {0}, który nie przestawał wpatrywać się w dzban.\nW dłoni odciągniętego Grzesznika nie wiadomo kiedy znalazł się stary zwój.\nMoże przydać się w nadchodzących pojedynkach, więc postanowiliśmy go zabrać.
369. [Wydarzenie Anomalii [1080801] — wariant 1 — wynik — porażka] {0} 수감자가 항아리 안을 들여다 보았다.\n\n‘!?#*$!’\n‘…*!&@^?!’\n‘@%#&…’\n\n{0} 수감자가 항아리 안을 보고 알 수 없는 소리를 내뱉기 시작했다.\n다행히 안에 사람이 갇혀있지는 않은 것 같지만…\n더 들여다보게 만들면 위험할 것 같다는 생각이 들었다.\n\n항아리 안으로 들어가려는 {0} 수감자를 겨우 떼어냈다.\n떼어낸 수감자의 손에는 어느샌가 낡은 두루마리가 쥐어져 있었다.\n앞으로의 대전에 도움이 될지도 모르니 챙겨가기로 했다.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1080801].failureDesc[#0]
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} looks into the jar.\n\n‘!?#*$!’\n‘…*!&@^?!’\n‘@%#&…’\n\n{0} begins to babble incomprehensibly.\nI don't think there's a person inside the jar, which is good, but...\n... whatever it is, looking at it for too long is clearly dangerous.\n\nWith some effort, we barely manage to stop {0} from crawling into the jar.\n{0} is holding an old, tattered scroll.\nIt might come in useful for the coming battles, so I decide to take it with us.
   PL: Grzesznik {0} zagląda do dzbana.\n\n“?!#*$!”\n“…*!&@^?!”\n“@%#&…”\n\nPatrząc w dzban, Grzesznik {0} zaczyna wydawać niezrozumiałe dźwięki.\nNa szczęście w środku chyba nikt nie jest uwięziony, ale…\nprzyszło mi do głowy, że dalsze patrzenie może być niebezpieczne.\n\nLedwo odciągnęliśmy Grzesznika {0}, który próbował wejść do dzbana.\nW dłoni odciągniętego Grzesznika nie wiadomo kiedy znalazł się stary zwój.\nMoże przydać się w nadchodzących pojedynkach, więc postanowiliśmy go zabrać.

## Spotkanie z Anomalią [1081001]: 공포_견디기 (AbEvents-a1c8p2)
- plik wydarzenia: `AbEvents-a1c8p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

370. [Wydarzenie Anomalii [1081001] — tytuł] 공포_견디기
   źródło: AbEvents-a1c8p2.json :: dataList[id=1081001].title
   limit: do 40 znaków
   EN: 공포_견디기
   PL: Strach_wytrzymać
371. [Wydarzenie Anomalii [1081001] — pytanie / działanie] 누가 공포를 잘 견딜 수 있을까?
   źródło: AbEvents-a1c8p2.json :: dataList[id=1081001].behaveDesc
   limit: do 120 znaków
   EN: Who has the highest resistance to fear?
   PL: Kto najlepiej zniesie strach?
372. [Wydarzenie Anomalii [1081001] — wariant 1 — wynik — sukces] {0} 수감자를 비롯한 몇몇 후보자의 세가가 항아리 안으로 들어갔다.\n잠시 후, 장치가 작동되자 항아리 안으로 온갖 벌레들이 꿈틀거리며 떨어졌다.\n{0} 수감자는 혐오감을 견디고 끝까지 버텨냈지만…\n다른 세가들은 비명을 지르며 항아리 밖으로 도망쳐 나왔다.\n\n‘관중 분들이 즐거워하신다니 다행이군요.’\n‘그럼… 안타깝지만, 동전은 용감하게 견뎌내신 분에게만 전달해 드리겠습니다!’\n\n스피커가 위치한 곳에서 동전 몇 개가 떨어졌다.\n뒤늦게 {0} 수감자도 좋지 못한 표정으로 항아리에서 나왔다.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1081001].successDesc[#0]
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} and some other candidates' clan members crawl into the jars.\nThe device activates, and all kinds of creepy, crawly bugs pour out of the device and into the jar.\n{0} manages to stay inside, despite the horror...\n... but everyone else jumps out of the jars, screaming.\n\n'Looks like our dear audience really enjoyed that.'\n'Well... It's too bad, but the coins are only for the brave ones who managed to stay inside the jar!'\n\nCoins fall out from near the speaker.\n{0} crawls out of the jar as well with a look that cannot be described as anything positive.
   PL: Do dzbanów weszli członkowie klanów kilku kandydatów, w tym Grzesznik {0}.\nPo chwili urządzenia ruszyły i do dzbanów posypało się wijące się robactwo.\nGrzesznikowi {0} udało się przemóc obrzydzenie i wytrwać do końca…\nale pozostali z krzykiem uciekli z dzbanów.\n\n“Cieszymy się, że widzowie dobrze się bawią.”\n“A zatem… niestety monety otrzymuje tylko ten, kto dzielnie wytrwał!”\n\nOd strony głośnika spadło kilka monet.\nPo chwili z dzbana wyłania się także Grzesznik {0}, z nietęgą miną.
373. [Wydarzenie Anomalii [1081001] — wariant 1 — wynik — porażka] {0} 수감자를 비롯한 몇몇 후보자의 세가가 항아리 안으로 들어갔다.\n잠시 후, 장치가 작동되자 항아리 안으로 온갖 벌레들이 꿈틀거리며 떨어졌다.\n{0} 수감자는 혐오감을 견디지 못하고 항아리 밖으로 도망쳐 나왔다.\n\n‘관중 분들이 즐거워하신다니 다행이군요.’\n‘그럼… 안타깝지만, 동전은 용감하게 견뎌내신 분에게만 전달해 드리겠습니다!’\n\n스피커가 위치한 곳에서 떨어진 동전을 다른 후보자가 가져갔다.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1081001].failureDesc[#0]
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} and some other candidates' clan members crawl into the jars.\nThe device activates, and all kinds of creepy, crawly bugs pour out of the device and into the jar.\n{0} leaps out of the jar, unable to stand the sensation of crawling insects.\n\n'Looks like our dear audience really enjoyed that.'\n'Well... It's too bad, but the coins are only for the brave ones who managed to stay inside the jar!'\n\nCoins fall out from near the speaker, but another candidate picks them up.
   PL: Do dzbanów weszli członkowie klanów kilku kandydatów, w tym Grzesznik {0}.\nPo chwili urządzenia ruszyły i do dzbanów posypało się wijące się robactwo.\nGrzesznik {0} nie wytrzymuje obrzydzenia i ucieka z dzbana.\n\n“Cieszymy się, że widzowie dobrze się bawią.”\n“A zatem… niestety monety otrzymuje tylko ten, kto dzielnie wytrwał!”\n\nMonety, które spadły od strony głośnika, zabrał inny kandydat.

## Spotkanie z Anomalią [1081301]: 막바지_보너스_내기 (AbEvents-a1c8p2)
- plik wydarzenia: `AbEvents-a1c8p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

374. [Wydarzenie Anomalii [1081301] — tytuł] 막바지_보너스_내기
   źródło: AbEvents-a1c8p2.json :: dataList[id=1081301].title
   limit: do 40 znaków
   EN: 막바지_보너스_내기
   PL: Na_finiszu_bonus_zakład
375. [Wydarzenie Anomalii [1081301] — opis wydarzenia] ‘양측 후보자 모두 ‘내기’를 원하시는군요?’\n\n‘좋습니다! 그럼 모두 동전 다섯개를 아래에 내려두시고…’\n\n‘각 후보자의 세가 한 명이 앞으로 나와 자신의 ‘후보자’가 가주가 되어야 하는 이유를 말씀해 주셔야 합니다!’\n\n‘상대의 말을 논파하고, 자신의 의견을 굳히면… 관중분들이 승패를 결정지어주실 예정이죠.’\n\n‘그럼 각 후보자! 화술에 자신 있는 세가를 내보내 주세요!’
   źródło: AbEvents-a1c8p2.json :: dataList[id=1081301].eventDesc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Ah, so there's a mutual agreement between the two candidates! The <i>wager</i> it is, then!'\n\n'Very well! Place five of your coins in front of you, and...'\n\n'... send out a member of your clan, and have them give a presentation on why their 'candidate' is more deserving of the Family Hierarch seat!'\n\n'Refute your opponent's argument while reinforcing your own, and... our dear audience will choose the winner.'\n\n'Alright, then! Send out your most articulate and persuasive representatives!'
   PL: “Obaj kandydaci chcą ‘zakładu’, tak?”\n\n“Świetnie! W takim razie każdy kładzie przed sobą pięć monet i…”\n\n“Jeden członek klanu każdego z kandydatów wychodzi naprzód i przedstawia, dlaczego to jego ‘kandydat’ powinien zostać głową rodu!”\n\n“Kto obali argumenty przeciwnika i utwierdzi własne… o zwycięstwie rozstrzygną widzowie.”\n\n“A zatem, kandydaci! Wyślijcie członków klanu, którzy najlepiej władają słowem!”
376. [Wydarzenie Anomalii [1081301] — pytanie / działanie] 누가 화술에 능할까?
   źródło: AbEvents-a1c8p2.json :: dataList[id=1081301].behaveDesc
   limit: do 120 znaków
   EN: Which one of us is the best debater?
   PL: Kto najlepiej włada słowem?
377. [Wydarzenie Anomalii [1081301] — wariant 1 — wynik — sukces] {0} 수감자가 엄청난 말솜씨로 상대를 압살했다.\n\n논파 당한 상대 후보자의 세가가 혼란에 빠진 듯 바닥에 주저앉았다.\n\n‘축하드립니다!’\n\n{0} 수감자가 바닥에 놓인 동전을 모두 가져왔다.
   źródło: AbEvents-a1c8p2.json :: dataList[id=1081301].successDesc[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} crushes the opponent's argument with ease.\n\nThe opposing candidate's representative falls to their knees, clearly devastated by their loss.\n\n'Congratulations to the winner!'\n\n{0} gathers all the coins from the ground.
   PL: Grzesznik {0} miażdży przeciwnika niesamowitą elokwencją.\n\nPokonany w dyspucie członek klanu przeciwnika, najwyraźniej zbity z tropu, osuwa się na podłogę.\n\n“Gratulacje!”\n\nGrzesznik {0} zgarnia wszystkie monety z podłogi.
378. [Wydarzenie Anomalii [1081301] — wariant 1 — wynik — porażka] 상대 세가가 엄청난 말솜씨로 {0} 수감자를 압살했다…\n\n당혹스러운 표정의 수감자를 뒤로하고 상대 세가가 동전을 가져가려 한다.\n\n어떻게 할까?
   źródło: AbEvents-a1c8p2.json :: dataList[id=1081301].failureDesc[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The opposing representative crushes {0}'s argument with ease...\n\nThey walk up to us triumphantly to take the coins we've placed on the ground as {0} just stands there, overwhelmed.\n\n... What should we do?
   PL: Członek klanu przeciwnika miażdży Grzesznika {0} niesamowitą elokwencją…\n\nZostawiając za sobą osłupiałego Grzesznika, przeciwnik sięga po monety.\n\nCo robić?

## Spotkanie z Anomalią [130801]: Faelantern (AbEvents-a1c9p1)
- plik wydarzenia: `AbEvents-a1c9p1.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

379. [Wydarzenie Anomalii [130801] — tytuł] 요정초롱
   źródło: AbEvents-a1c9p1.json :: dataList[id=130801].title
   limit: do 40 znaków
   EN: Faelantern
   PL: Wróżkowa Latarnia
380. [Wydarzenie Anomalii [130801] — wstęp] 가지 끝에 앉은 청록빛 요정이 다시 나타났어.\n이제는 모두가, 그저 미끼라는 것을 알고 있지.
   źródło: AbEvents-a1c9p1.json :: dataList[id=130801].prevDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The teal-colored fairy appeared again at the tip of the branch.\nBy now everyone knew that it was nothing more than bait.
   PL: Na końcu gałęzi znów pojawia się turkusowa wróżka.\nTeraz już wszyscy wiedzą, że to tylko przynęta.
381. [Wydarzenie Anomalii [130801] — opis wydarzenia] 저 요정을 다시 공격한다면, 그것의 진짜 모습이 드러나겠지.\n\n이미 한 번 마주 했던 것이니, 처음 보다는 수월하게 싸울 수 있을 거야.\n\n수감자들도, 그렇게 생각한 것 같네.\n\n자신을 향해 다가오는 걸 아는 것처럼, 요정은 그들을 바라보듯 가만히 앉아 간간히 날개만 파르르 떨 뿐이야.
   źródło: AbEvents-a1c9p1.json :: dataList[id=130801].eventDesc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attacking that fairy again will reveal its true form.\n\nThis isn’t your first time facing this entity. It won’t be as hard as the first time.\n\nThe Sinners seem to agree.\n\nThe fairy simply sat there in near complete stillness, only interrupted by its intermittently vibrating wings. It was as though the fairy knew you were coming.
   PL: Jeśli znów zaatakujemy tę wróżkę, odsłoni się prawdziwa postać tego czegoś.\n\nRaz już się z tym zmierzyliśmy, więc walka pójdzie łatwiej niż za pierwszym razem.\n\nGrzesznicy chyba myślą tak samo.\n\nJakby wiedziała, że idą w jej stronę, wróżka siedzi nieruchomo, zda się, że im się przygląda, i tylko co jakiś czas drżą jej skrzydełka.
382. [Wydarzenie Anomalii [130801] — pytanie / działanie] 어느 수감자가 스스로 미끼에 걸려들까?
   źródło: AbEvents-a1c9p1.json :: dataList[id=130801].behaveDesc
   limit: do 120 znaków
   EN: Who will answer the bait?
   PL: Który Grzesznik sam da się złapać na przynętę?
383. [Wydarzenie Anomalii [130801] — wariant 1 — wynik — sukces] [{0}] 수감자는 요정을 향해 달려나갔어.\n\n살짝 발을 공중에 띄운 수감자는, 가볍게 요정을 향해 무기를 휘둘렀지.\n\n"!!!"\n\n요정은 무언가 소리치는 것 같았지만, 그게 공기를 진동시켜 소리로서 만들어지진 않았어.\n\n그러니 어쩌면, 그 휘청임은 요정의 단말마가 아니라 그저 가지가 흔들린 것 뿐일지도 모르지.\n\n"눈이 튀어나왔군…"\n\n"거기서 나와! 또 시작이다."\n\n바닥에는 검은 음영과 수많은 눈이 하나 둘 씩 눈을 뜨고.\n\n금방이라도 튀어나올 듯 흔들거리고 있어.\n\n자, 이제 어떻게 해야할까?
   źródło: AbEvents-a1c9p1.json :: dataList[id=130801].successDesc[#0]
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] charged toward the fairy.\n\nAfter a light leap into the air, the Sinner swung the weapon toward the fairy.\n\n”!!!”\n\nThe fairy appeared to scream, but no sound came from its mouth.\n\nMaybe it wasn’t screaming at all. Perhaps it was just the swaying of branches.\n\n”The eyes are coming out…”\n\n”Get outta there! Here we go again.”\n\nNumerous eyes open one by one, gleaming from the shadows.\n\nThey oscillate as though they’ll jump out at us at any minute.\n\nSo… What now?
   PL: Grzesznik {0} rzuca się biegiem w stronę wróżki.\n\nOdbija się lekko od ziemi i z rozmachem zamierza się na nią bronią.\n\n“!!!”\n\nWróżka chyba coś krzyczy, ale ten krzyk nie porusza powietrza i nie staje się dźwiękiem.\n\nWięc może to chwianie się wcale nie jest jej agonią, tylko po prostu kołysze się gałąź.\n\n“Oczy wyszły na wierzch…”\n\n“Wynoś się stamtąd! Znowu się zaczyna.”\n\nW czarnym cieniu na ziemi jedno po drugim otwierają się niezliczone oczy.\n\nKołyszą się, jakby lada chwila miały wyskoczyć.\n\nNo i co teraz?
384. [Wydarzenie Anomalii [130801] — wariant 1 — wynik — porażka] [{0}] 수감자는 요정을 향해 달려나갔어.\n\n살짝 발을 공중에 띄운 수감자는, 가볍게 요정을 향해 무기를 휘둘렀지.\n\n하지만…\n\n"저거… 피하기도 하는 거였어?"\n\n미끼는 움직이지 않을 것이라는 생각은 너무 안일했던 것 아닐까?\n\n수감자가 발을 띄운 만큼, 요정도 가지에서 사뿐히 날아올라 자신을 공격한 수감자를 노려보고 있었어.\n\n"이, 일단 나와! 또 시작한다고!"\n\n{0} 수감자는 최선을 다해 그 자리를 벗어나보려 했지만, 이미 드러나기 시작한 본체는 그 다리를 휘감아 버렸어.\n\n자… 이제 어떻게 해야할까?
   źródło: AbEvents-a1c9p1.json :: dataList[id=130801].failureDesc[#0]
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] charged toward the fairy.\n\nAfter lightly leaping into the air, the Sinner swung the weapon toward the fairy.\n\nBut…\n\n”That thing can dodge…?!”\n\nOf course, it wasn’t going to be that easy. Assuming that a bait would remain stationary is a complacent thought.\n\nThe fairy had also lightly flown up into the air and glared at the Sinner, who dared to attack it.\n\n”G-get out of there! It’s starting to move again!”\n\n[{0}] tried to get away, but its main body had already tightened around the Sinner's legs.\n\nSo… What now?
   PL: Grzesznik {0} rzuca się biegiem w stronę wróżki.\n\nOdbija się lekko od ziemi i z rozmachem zamierza się na nią bronią.\n\nAle…\n\n“To… to potrafi robić uniki?”\n\nMoże myśl, że przynęta nie będzie się ruszać, była zbyt naiwna?\n\nGdy Grzesznik oderwał się od ziemi, wróżka też lekko sfrunęła z gałęzi i teraz mierzy wzrokiem tego, kto ją zaatakował.\n\n“N-na razie wyłaź stamtąd! Znowu się zaczyna!”\n\nGrzesznik {0} ze wszystkich sił próbuje się stamtąd wyrwać, ale odsłaniające się już cielsko owija się wokół nóg.\n\nNo i… co teraz?
385. [Dziennik wyniku [130801_success_1] — tekst] <color=#ebcaa2>요정 부위가 흐트러짐 상태가 됨</color>
   źródło: AbEventsResultLog-a1c9p1.json :: dataList[id=130801_success_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, \n
   EN: <color=#ebcaa2>Fairy is Staggered!</color>
   PL: <color=#ebcaa2>Wróżka wpada w stan przełamania</color>
386. [Dziennik wyniku [130801_success_2] — tekst] <color=#ebcaa2>요정 부위가 영구적으로 {0} {1} 얻음</color>
   źródło: AbEventsResultLog-a1c9p1.json :: dataList[id=130801_success_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}
   EN: <color=#ebcaa2>Fairy permanently gains {1} {0}</color>
   PL: <color=#ebcaa2>Wróżka trwale zyskuje: {0} {1}</color>
387. [Dziennik wyniku [130801_failure_1] — tekst] <color=#ebcaa2>[{0}] 수감자</color> <color=#e30000>{1} {2}</color><color=#ebcaa2>얻음</color>
   źródło: AbEventsResultLog-a1c9p1.json :: dataList[id=130801_failure_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}, {1}, {2}, \n
   EN: <color=#ebcaa2>[{0}]</color> <color=#ebcaa2>gains</color> <color=#e30000>{2} {1}</color>
   PL: <color=#ebcaa2>Grzesznik [{0}]</color> <color=#e30000>{1} {2}</color><color=#ebcaa2> (otrzymano)</color>
388. [Dziennik wyniku [130801_failure_2] — tekst] <color=#ebcaa2>[{0}] 수감자</color> <color=#e30000>{1} {2}</color><color=#ebcaa2>얻음</color>
   źródło: AbEventsResultLog-a1c9p1.json :: dataList[id=130801_failure_2].content
   (powtórzenie elementu 387 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [132001]: Ardor Blossom Moth (AbEvents-a1c9p2)
- plik wydarzenia: `AbEvents-a1c9p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

389. [Wydarzenie Anomalii [132001] — tytuł] 홍염나방
   źródło: AbEvents-a1c9p2.json :: dataList[id=132001].title
   limit: do 40 znaków
   EN: Ardor Blossom Moth
   PL: Ćma Szkarłatnego Płomienia
390. [Wydarzenie Anomalii [132001] — wstęp] 발갛게 타고 있는 그 불꽃 속엔 어두운 그림자가 있어.
   źródło: AbEvents-a1c9p2.json :: dataList[id=132001].prevDesc
   limit: do 120 znaków
   EN: A dark shadow lingers amidst the licking tongues of the crimson flame.
   PL: W tym czerwono płonącym ogniu kryje się ciemny cień.
391. [Wydarzenie Anomalii [132001] — opis wydarzenia] 불꽃의 형상을 한 나방, 그 가운데엔 어두운 그림자가 있어.\n\n그 형태가 정확하게 보이지는 않았지만… 어쩐지 그 그림자가 나방의 핵심이라는 걸 알 수 있었지.\n\n그걸 떼어낼 수 있다면, 잠시나마 불꽃을 사그라뜨릴 수 있지는 않을까.
   źródło: AbEvents-a1c9p2.json :: dataList[id=132001].eventDesc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A dark shadow lingers at the center of the flaming moth.\n\nIts form was vague and mercurial, yet... somehow, you can tell that the shadow is the very core of the moth.\n\nIf that shadow could be separated from the flames, perhaps its heat may momentarily subside.
   PL: Pośrodku ćmy o kształcie płomienia tkwi ciemny cień.\n\nNie widać dokładnie jego kształtu… a jednak jakoś wiadomo, że ten cień to rdzeń ćmy.\n\nGdyby udało się go wyrwać, może choć na chwilę ogień by przygasł.
392. [Wydarzenie Anomalii [132001] — pytanie / działanie] 어떤 수감자가 저것에 닿을 수 있을까?
   źródło: AbEvents-a1c9p2.json :: dataList[id=132001].behaveDesc
   limit: do 120 znaków
   EN: Who will reach out for the shadow?
   PL: Który Grzesznik zdoła tego dosięgnąć?
393. [Wydarzenie Anomalii [132001] — wariant 1 — wynik — sukces] [{0}] 수감자는 타들어 가는 고통을 참으며, 불꽃을 향해 손을 뻗었어.\n\n손끝부터 짓물러 가고 있지만, [{0}] 수감자의 정신력이 더욱 뜨거웠던 걸까.\n\n나방이 무얼 해보기도 전에, [{0}] 수감자는 그 속의 까만 것을 잡아 밖으로 집어 던졌지.\n\n그 순간, 나방과 수감자들에게 붙어있던 불꽃과 불씨가 사그라들었어.\n\n마치, 불꽃이 처음부터 그곳에 없었던 것처럼.
   źródło: AbEvents-a1c9p2.json :: dataList[id=132001].successDesc[#0]
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] reaches out toward the flames, enduring through the burning fire.\n\nTheir fingertips begin to blister and bubble, but perhaps [{0}]'s passion burned hotter than the flames itself.\n\nBefore the moth could do anything, [{0}] wrested the dark thing from the flames and hurled it away from the fire.\n\nThe fire and the embers on both the moth and the Sinners immediately subsided.\n\nAs though the flames had never burned.
   PL: Grzesznik {0}, znosząc palący ból, wyciąga rękę w głąb płomieni.\n\nSkóra łuszczy się już od koniuszków palców, ale może Poczytalność Grzesznika {0} płonie jeszcze goręcej?\n\nZanim ćma zdąży cokolwiek zrobić, Grzesznik {0} chwyta tkwiącą w środku czerń i ciska ją precz.\n\nW tej samej chwili ogień i iskry, które oblepiały ćmę i Grzeszników, gasną.\n\nJakby tego ognia nigdy tam nie było.
394. [Wydarzenie Anomalii [132001] — wariant 1 — wynik — porażka] [{0}] 수감자는 타들어 가는 고통을 참으며, 불꽃을 향해 손을 뻗었어.\n\n하지만 피부가 짓물러가는 그 고통을 오래 참기는 어려웠는지, 결국 그림자에 닿지 못하고 팔을 빼고 말았지.\n\n한 번 주어진 기회를 놓친 대가는 참담할 수밖에 없는 법이야.\n\n나방의 날갯짓이 점점 커지기 시작하더니, 불꽃이 그에 화답하듯이 크고 강하게 타올랐어.\n\n그 불꽃이 수감자들을 덮쳤다는 건 당연한 인과겠지.
   źródło: AbEvents-a1c9p2.json :: dataList[id=132001].failureDesc[#0]
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] reaches out toward the flames, enduring through the burning fire.\n\nBut the pain of their very skin blistering and bubbling from the heat was far too much for them to bear. [{0}] pulled away from the flames before they reached the shadow.\n\nThe price of letting this opportunity fall through their fingers was devastating.\n\nThe moth begins to beat its wings faster and with unforeseen vigor; and the flames began rising higher and higher in return.\n\nIt need not be said that a world of fire soon descended upon the Sinners.
   PL: Grzesznik {0}, znosząc palący ból, wyciąga rękę w głąb płomieni.\n\nAle długo znosić bólu łuszczącej się skóry nie sposób i w końcu, nie sięgnąwszy cienia, trzeba cofnąć rękę.\n\nZaprzepaszczona szansa zawsze kosztuje drogo.\n\nSkrzydła ćmy zaczynają bić coraz mocniej, a ogień, jakby w odpowiedzi, wybucha wysoko i potężnie.\n\nNic dziwnego, że ten ogień spada na Grzeszników.

## Spotkanie z Anomalią [876301]: Rose Hunter (AbEvents-a1c9p2)
- plik wydarzenia: `AbEvents-a1c9p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

395. [Wydarzenie Anomalii [876301] — tytuł] 장미 사냥꾼
   źródło: AbEvents-a1c9p2.json :: dataList[id=876301].title
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
396. [Wydarzenie Anomalii [876301] — wstęp] 장미사냥꾼은 가시 올가미를 능숙하게 원형으로 돌리고 있다.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876301].prevDesc
   (powtórzenie elementu 330 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
397. [Wydarzenie Anomalii [876301] — opis wydarzenia] 올가미는 우리를 정확히 겨누고 있다.\n\n그 순간, 힘을 잔뜩 받은 올가미가 수감자들을 향해 휘둘러진다.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876301].eventDesc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [Wydarzenie Anomalii [876301] — pytanie / działanie] 누가 앞으로 나설까?
   źródło: AbEvents-a1c9p2.json :: dataList[id=876301].behaveDesc
   (powtórzenie elementu 332 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
399. [Wydarzenie Anomalii [876301] — wariant 1 — wynik — sukces] 가시 올가미를 {0} 수감자가 정확히 쳐냈다.\n\n날아온 올가미는 빠른 속도로 반대방향으로 날아갔다.\n\n장미 사냥꾼은 당황한 듯 주춤거린다.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876301].successDesc[#0]
   (powtórzenie elementu 333 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [Wydarzenie Anomalii [876301] — wariant 1 — wynik — porażka] 가시 올가미가 정확히 {0} 수감자를 후려쳤다.\n\n고통에 신음하는 수감자를 보며, 장미 사냥꾼은 더욱 기세를 올린다.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876301].failureDesc[#0]
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [876501]: Faelantern (AbEvents-a1c9p2)
- plik wydarzenia: `AbEvents-a1c9p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

401. [Wydarzenie Anomalii [876501] — tytuł] 요정초롱
   źródło: AbEvents-a1c9p2.json :: dataList[id=876501].title
   (powtórzenie elementu 379 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Wydarzenie Anomalii [876501] — wstęp] 가지 끝에 앉은 청록빛 요정이 다시 나타났어.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876501].prevDesc
   limit: do 120 znaków
   EN: The teal-colored fairy appeared again at the tip of the branch.
   PL: Na końcu gałęzi znów pojawia się turkusowa wróżka.
403. [Wydarzenie Anomalii [876501] — opis wydarzenia] 저 요정을 다시 공격한다면, 그것의 진짜 모습이 드러나겠지.\n\n이미 한 번 마주 했던 것이니, 처음 보다는 수월하게 싸울 수 있을 거야.\n\n수감자들도, 그렇게 생각한 것 같네.\n\n자신을 향해 다가오는 걸 아는 것처럼, 요정은 그들을 바라보듯 가만히 앉아 간간히 날개만 파르르 떨 뿐이야.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876501].eventDesc
   (powtórzenie elementu 381 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [Wydarzenie Anomalii [876501] — pytanie / działanie] 어느 수감자가 스스로 미끼에 걸려들까?
   źródło: AbEvents-a1c9p2.json :: dataList[id=876501].behaveDesc
   (powtórzenie elementu 382 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
405. [Wydarzenie Anomalii [876501] — wariant 1 — wynik — sukces] [{0}] 수감자는 요정을 향해 달려나갔어.\n\n살짝 발을 공중에 띄운 수감자는, 가볍게 요정을 향해 무기를 휘둘렀지.\n\n"!!!"\n\n요정은 무언가 소리치는 것 같았지만, 그게 공기를 진동시켜 소리로서 만들어지진 않았어.\n\n그러니 어쩌면, 그 휘청임은 요정의 단말마가 아니라 그저 가지가 흔들린 것 뿐일지도 모르지.\n\n"눈이 튀어나왔군…"\n\n"거기서 나와! 또 시작이다."\n\n바닥에는 검은 음영과 수많은 눈이 하나 둘 씩 눈을 뜨고.\n\n금방이라도 튀어나올 듯 흔들거리고 있어.\n\n자, 이제 어떻게 해야할까?
   źródło: AbEvents-a1c9p2.json :: dataList[id=876501].successDesc[#0]
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [Wydarzenie Anomalii [876501] — wariant 1 — wynik — porażka] [{0}] 수감자는 요정을 향해 달려나갔어.\n\n살짝 발을 공중에 띄운 수감자는, 가볍게 요정을 향해 무기를 휘둘렀지.\n\n하지만…\n\n"저거… 피하기도 하는 거였어?"\n\n미끼는 움직이지 않을 것이라는 생각은 너무 안일했던 것 아닐까?\n\n수감자가 발을 띄운 만큼, 요정도 가지에서 사뿐히 날아올라 자신을 공격한 수감자를 노려보고 있었어.\n\n"이, 일단 나와! 또 시작한다고!"\n\n{0} 수감자는 최선을 다해 그 자리를 벗어나보려 했지만, 이미 드러나기 시작한 본체는 그 다리를 휘감아 버렸어.\n\n자… 이제 어떻게 해야할까?
   źródło: AbEvents-a1c9p2.json :: dataList[id=876501].failureDesc[#0]
   (powtórzenie elementu 384 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [876701]: Wayward Passenger (AbEvents-a1c9p2)
- plik wydarzenia: `AbEvents-a1c9p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

407. [Wydarzenie Anomalii [876701] — tytuł] 길 잃은 승객
   źródło: AbEvents-a1c9p2.json :: dataList[id=876701].title
   limit: do 40 znaków
   EN: Wayward Passenger
   PL: Zabłąkany Pasażer
408. [Wydarzenie Anomalii [876701] — wstęp] 또 다시 다른 차원으로 숨어들어 간걸까?
   źródło: AbEvents-a1c9p2.json :: dataList[id=876701].prevDesc
   limit: do 120 znaków
   EN: Is it hiding in another dimension again?
   PL: Czy znowu schowało się w innym wymiarze?
409. [Wydarzenie Anomalii [876701] — opis wydarzenia] 이전과 같다면, 그것은 잠시 후에 찢어진 차원의 틈새 속에서 뛰쳐나오게 될 거야.\n\n어디서 나오게 될지 직감적으로 알 수만 있다면, 차원의 틈에서 완전히 빠져나오기 전에 덮쳐 치명타를 안겨줄 수 있을지도 몰라.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876701].eventDesc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If this fight’s been anything to go by, it’ll soon emerge from one of the dimensional rifts.\n\nIf we can intuit its next point of emergence, maybe we can deal a fatal blow against it before it fully emerges from the dimensional rift.
   PL: Jeśli wszystko będzie jak przedtem, za chwilę to coś wyskoczy z rozdartej szczeliny wymiaru.\n\nGdyby wyczuć, skąd się wynurzy, może udałoby się dopaść je i zadać mu śmiertelny cios, zanim całkiem wydostanie się ze szczeliny.
410. [Wydarzenie Anomalii [876701] — pytanie / działanie] 누가 그 기척을 알아낼 수 있을까?
   źródło: AbEvents-a1c9p2.json :: dataList[id=876701].behaveDesc
   limit: do 120 znaków
   EN: Who can intuit its next point of emergence?
   PL: Kto zdoła wyczuć jego obecność?
411. [Wydarzenie Anomalii [876701] — wariant 1 — wynik — sukces] 얼마 지나지 않아, [{0}] 수감자가 선택한 차원의 틈에서 그것이 튀어나오기 시작했어.\n\n"!"\n\n그것이 전부 빠져나오기 전에, 그것도 수감자의 존재를 깨닫긴 했지만,\n\n그것보다 [{0}] 수감자의 무기가 더 빠르게 날아들었어.\n\n그 반동일까, 차원의 틈은 급하게 닫혔고, 그 때문인지 그것도 불안정해 보이는 것 같아.\n\n이건 분명 기회일 테지.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876701].successDesc[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Soon, the entity began crawling out of the dimensional rift that [{0}] selected.\n\n"!"\n\nThough it sensed the Sinner’s presence before it emerged,\n\nIt didn’t have enough time to act before [{0}] swung their weapon at it.\n\nThe entity hurriedly closed the dimensional rift as it fled back into its safety. That seems to have destabilized the dimensional rift.\n\nOpportunity.
   PL: Niedługo potem to coś zaczyna wyskakiwać ze szczeliny wymiaru, którą wybrał Grzesznik {0}.\n\n“!”\n\nZanim zdążyło się całkiem wydostać, wyczuło obecność Grzesznika,\n\nale broń Grzesznika {0} była szybsza.\n\nMoże od tego wstrząsu szczelina wymiaru gwałtownie się zamyka, a to coś też wydaje się przez to niestabilne.\n\nTo z pewnością okazja.
412. [Wydarzenie Anomalii [876701] — wariant 1 — wynik — porażka] 얼마 지나지 않아, 차원의 틈에서 그것이 튀어나오기 시작했어.\n\n아쉽게도… [{0}] 수감자가 선택한 틈새의 반대에 있는 곳에서, 말이지.\n\n[{0}] 수감자는 황급히 뒤를 돌아 무기를 겨눴지만, 그것이 공격하는 것이 더욱 빨랐어.\n\n강력한 공격이 수감자를 파고들었다는 건 두 말할 것 없겠지.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876701].failureDesc[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Soon, the entity began to crawl out of the dimensional rift.\n\n… From the rift opposite to the one that [{0}] had selected, unfortunately.\n\n[{0}] quickly turned around, brandishing their weapon… but the entity was faster.\n\nIt goes without saying that a powerful attack soon struck the Sinner.
   PL: Niedługo potem to coś zaczyna wyskakiwać ze szczeliny wymiaru.\n\nNiestety… po przeciwnej stronie niż szczelina, którą wybrał Grzesznik {0}.\n\nGrzesznik {0} w pośpiechu odwraca się i mierzy bronią, ale to coś atakuje szybciej.\n\nNie trzeba mówić, że potężny cios wbija się w Grzesznika.

## Spotkanie z Anomalią [877401]: 877401 (AbEvents-a1c9p2)
- plik wydarzenia: `AbEvents-a1c9p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

413. [Wydarzenie Anomalii [877401] — wstęp] 뾰족한 못이 잔뜩 박힌 곰 인형이 아련한 기색으로 우리를 바라본다.
   źródło: AbEvents-a1c9p2.json :: dataList[id=877401].prevDesc
   (powtórzenie elementu 323 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [877402]: 877402 (AbEvents-a1c9p2)
- plik wydarzenia: `AbEvents-a1c9p2.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

414. [Wydarzenie Anomalii [877402] — pytanie / działanie] 어떻게 할까?
   źródło: AbEvents-a1c9p2.json :: dataList[id=877402].behaveDesc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
415. [Wydarzenie Anomalii [877402] — wariant 1 — wynik — sukces] {0} 수감자가 곰 인형을 안아주었다.\n\n뾰족한 못에 전신을 찔리고 있지만…\n\n그럼에도 {0} 수감자는 행복한 곰 인형의 몸짓에 기분이 한결 좋아진 것 같다.
   źródło: AbEvents-a1c9p2.json :: dataList[id=877402].successDesc[#0]
   (powtórzenie elementu 325 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [Wydarzenie Anomalii [877402] — wariant 1 — wynik — porażka] {0} 수감자가 곰 인형을 안아주었다.\n\n유독 뭉툭 튀어나온 못이 {0} 수감자의 어깨를 찔렀다.\n\n그럼에도 {0} 수감자는 행복한 곰 인형의 몸짓에 기분이 한결 나아진 것 같다.
   źródło: AbEvents-a1c9p2.json :: dataList[id=877402].failureDesc[#0]
   (powtórzenie elementu 326 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [97106801]: Punish the You branch Heishou. (AbEvents-cultivation)
- plik wydarzenia: `AbEvents-cultivation.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

417. [Wydarzenie Anomalii [97106801] — tytuł] 흑수-유에게 벌을 내린다.
   źródło: AbEvents-cultivation.json :: dataList[id=97106801].title
   limit: do 50 znaków
   EN: Punish the You branch Heishou.
   PL: Ukarać Heishou z Gałęzi You.
418. [Wydarzenie Anomalii [97106801] — pytanie / działanie] 어느 수감자의 조언을 전할까?
   źródło: AbEvents-cultivation.json :: dataList[id=97106801].behaveDesc
   limit: do 120 znaków
   EN: Who will share their advice?
   PL: Radę którego Grzesznika przekazać?
419. [Wydarzenie Anomalii [97106801] — wariant 1 — wynik — sukces] "그래, 분별을 못하고 싸우니까 저 앞발을 뺏으란 말이지."\n\n{0} 수감자의 조언에 따라, 시춘은 그의 단검을 압수했다.\n\n"뜻을 따르겠나이다..."\n\n흑수-유는 중요한 무언가를 잃은 듯한 표정을 지으며 자신의 무기를 건넸다.\n\n"제대로 반성하고 나면 돌려주겠어."\n\n시춘은 만족한 것 같다.
   źródło: AbEvents-cultivation.json :: dataList[id=97106801].successDesc[#0]
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "So I should take the Heishou's talons because they couldn't be responsible with them, huh?"\n\nAs per {0}'s advice, Xichun took the Heishou's dagger.\n\n"Your will is my command, my lord..."\n\nThe Heishou of the You branch handed over the dagger, looking like they were giving up a very important part of themselves.\n\n"I'll give 'em back to you after you think long and hard about what you've done wrong."\n\nXichun seems satisfied.
   PL: “No tak, skoro bije się bez opamiętania, to mam mu odebrać tę łapę.”\n\nZgodnie z radą Grzesznika {0} Xichun skonfiskowała mu sztylet.\n\n“Poddaję się twej woli…”\n\nHeishou z Gałęzi You oddał broń z miną, jakby tracił coś bardzo ważnego.\n\n“Oddam, jak się porządnie zastanowisz nad swoim zachowaniem.”\n\nXichun wygląda na zadowoloną.
420. [Wydarzenie Anomalii [97106801] — wariant 1 — wynik — porażka] "...뭐? 그게 말이 돼?"\n\n{0} 수감자의 조언이 마음에 안 들었는지, 시춘은 그에게 근신 처분을 내렸다.\n\n"뜻을 따르겠습니다. 두 번 다시 이런 일은 없게... 하겠습니다."\n\n흑수-유는  기꺼이 자신의 양팔을 결박했다.\n\n...시춘은 만족스럽지 못한 것 같다.
   źródło: AbEvents-cultivation.json :: dataList[id=97106801].failureDesc[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "... What? That's stupid."\n\nXichun, clearly dissatisfied with {0}'s advice, commands the Heishou to... detention.\n\n"Your will is my command. No same incident shall ever occur again, I promise."\n\nThe Heishou of the You branch gladly tied their own arms together.\n\n... Xichun doesn't seem to find this resolution satisfying.
   PL: “…Co? To ma jakiś sens?”\n\nRada Grzesznika {0} chyba jej się nie spodobała, bo Xichun skazała Heishou na odosobnienie.\n\n“Poddaję się twej woli. Coś takiego już nigdy… się nie powtórzy.”\n\nHeishou z Gałęzi You sam ochoczo skrępował sobie obie ręce.\n\n…Xichun nie wygląda na zadowoloną.

## Spotkanie z Anomalią [97106901]: Suspicious Red Cloth (AbEvents-cultivation)
- plik wydarzenia: `AbEvents-cultivation.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

421. [Wydarzenie Anomalii [97106901] — tytuł] 수상한 붉은 천
   źródło: AbEvents-cultivation.json :: dataList[id=97106901].title
   limit: do 40 znaków
   EN: Suspicious Red Cloth
   PL: Podejrzana czerwona tkanina
422. [Wydarzenie Anomalii [97106901] — pytanie / działanie] 어떤 수감자가 말할까?
   źródło: AbEvents-cultivation.json :: dataList[id=97106901].behaveDesc
   limit: do 120 znaków
   EN: Who will speak?
   PL: Który Grzesznik się wypowie?
423. [Wydarzenie Anomalii [97106901] — wariant 1 — wynik — sukces] "엥...? 그걸? 더럽지 않아...? 뭐, 필요하다면 줄 수는 있는데..."\n\n{0} 수감자가 부탁하자 시춘은 그 천을 순순히 양보했다.\n\n"그런 기분 나쁜 천 말고도 다른 게 필요하면 언제든지 말해."\n\n...그 한 마디에 수많은 부탁을 요구하려던 수감자들을 간신히 말렸다.\n\n붉은 천은 어느새 {0} 수감자의 손목에 묶여있었다.
   źródło: AbEvents-cultivation.json :: dataList[id=97106901].successDesc[#0]
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Really...? That dirty thing...? Well, I mean, I'll give it to you if you want, but..."\n\nXichun gladly handed the piece of cloth over to {0} upon their request.\n\n"Well, if you need anything other than that creepy red cloth, don't hesitate."\n\n... Some Sinners immediately perked up as though they were about to hound her with a list of demands, so I had put my foot down. ... Which I barely managed.\n\nThe red cloth was already tied around {0}'s wrist.
   PL: “Hę…? To? Nie brzydzisz się…? No, jak potrzebujesz, to mogę dać…”\n\nNa prośbę Grzesznika {0} Xichun bez oporu oddała tkaninę.\n\n“Jakbyście oprócz tej odrażającej szmaty potrzebowali czegoś jeszcze, to mówcie śmiało.”\n\n…Ledwo powstrzymałem Grzeszników, którzy na te słowa chcieli zasypać ją prośbami.\n\nCzerwona tkanina nie wiadomo kiedy znalazła się na nadgarstku Grzesznika {0}.
424. [Wydarzenie Anomalii [97106901] — wariant 1 — wynik — porażka] "엥...? 그걸? 더럽지 않아...? 뭐, 필요하다면 줄 수는 있는데..."\n\n{0} 수감자가 부탁하자 시춘은 그 천을 순순히 양보했다.\n\n"어...?"\n\n하지만 이상하게도, {0} 수감자가 천을 받아들자, 천은 그대로 스르르 녹아서 사라져버렸다.\n\n뭐였던 걸까?
   źródło: AbEvents-cultivation.json :: dataList[id=97106901].failureDesc[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Really...? That dirty thing...? Well, I mean, I'll give it to you if you want, but..."\n\nXichun gladly handed the piece of cloth over to {0} upon their request.\n\n"Huh...?"\n\nBud oddly enough, the piece of cloth melted away to nothingness the moment {0} grabbed it.\n\nWhat was that about?
   PL: “Hę…? To? Nie brzydzisz się…? No, jak potrzebujesz, to mogę dać…”\n\nNa prośbę Grzesznika {0} Xichun bez oporu oddała tkaninę.\n\n“Co…?”\n\nAle, o dziwo, gdy tylko tkanina trafiła w ręce Grzesznika {0}, rozpłynęła się bez śladu.\n\nCo to było?

## Spotkanie z Anomalią [97107301]: Someone fenced Heishou Pack - Wu Branch gear (AbEvents-cultivation)
- plik wydarzenia: `AbEvents-cultivation.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

425. [Wydarzenie Anomalii [97107301] — tytuł] 장물로 나온 흑수 - 오의 장비
   źródło: AbEvents-cultivation.json :: dataList[id=97107301].title
   limit: do 60 znaków
   EN: Someone fenced Heishou Pack - Wu Branch gear
   PL: Sprzęt Heishou z Gałęzi Wu u pasera
426. [Wydarzenie Anomalii [97107301] — pytanie / działanie] 어느 수감자가 나설까?
   źródło: AbEvents-cultivation.json :: dataList[id=97107301].behaveDesc
   limit: do 120 znaków
   EN: Who will step forth?
   PL: Który Grzesznik wystąpi?
427. [Wydarzenie Anomalii [97107301] — wariant 1 — wynik — sukces] "부, 분명 주인이 없을 거라고 생각했는... 아니, 아닙니다."\n\n{0} 수감자의 말에 깜빡 속아넘어간 상인은 흑수의 장비를 공짜로 넘겼다.\n\n"이건... 확인한 정보에 따르면 '오'의 것과 흡사하군요."\n\n아무래도 우리는 흑수 - 오의 유실 장비를 얻은 것 같다.
   źródło: AbEvents-cultivation.json :: dataList[id=97107301].successDesc[#0]
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: B-but I was sure these gear didn't belong to anyone—agh, forget it."\n\nThe merchant, who was completely fooled by {0}'s words, handed over the Heishou gear to us for free.\n\n"These... according to confirmed information, bear a resemblance to the gear of the "Wu" branch.\n\nLooks like we just got ourselves some lost Heishou Pack - Wu Branch gear.
   PL: “B-byłem pewien, że nie ma właściciela… Nie, nic.”\n\nHandlarz, nabrany przez Grzesznika {0}, oddał sprzęt Heishou za darmo.\n\n“To… według sprawdzonych informacji przypomina wyposażenie ‘Wu’.”\n\nWygląda na to, że zdobyliśmy zaginiony sprzęt Heishou z Gałęzi Wu.
428. [Wydarzenie Anomalii [97107301] — wariant 1 — wynik — porażka] "네 이놈! 내가 그런 거짓말에 속을 것 같으냐!"\n\n"아, 아니 진짜로..."\n\n{0} 수감자의 거짓말을 간파한 상인이 불 같이 성낸다.\n\n우리는 문제가 더 커지기 전에 자리를 빠져나왔다.
   źródło: AbEvents-cultivation.json :: dataList[id=97107301].failureDesc[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "You scoundrels! Did you really think you'd be able to convince me with a lie like that?!"\n\n"W-wait, listen. You listen here, fella—"\n\nThe merchant saw right through {0}'s lies, and grew furious.\n\nWe quickly made ourselves scarce before things got out of hand.
   PL: “Ty łotrze! Myślisz, że dam się nabrać na takie kłamstwo?!”\n\n“A-ale naprawdę…”\n\nHandlarz przejrzał kłamstwo Grzesznika {0} i wpadł w furię.\n\nUlotniliśmy się, zanim sprawa zrobiła się poważniejsza.

## Spotkanie z Anomalią [12880101]: Enter The Last Knight (AbEvents-pilgrimage)
- plik wydarzenia: `AbEvents-pilgrimage.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

429. [Wydarzenie Anomalii [12880101] — tytuł] 마지막 기사의 등장
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880101].title
   limit: do 40 znaków
   EN: Enter The Last Knight
   PL: Wejście Ostatniego Rycerza
430. [Wydarzenie Anomalii [12880101] — pytanie / działanie] 광포한 포효를 뚫고, 누가 기사에게 말을 걸까?
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880101].behaveDesc
   limit: do 120 znaków
   EN: Who will overcome the bellowing roar and try to talk to the knight?
   PL: Kto przebije się przez wściekły ryk i przemówi do rycerza?
431. [Wydarzenie Anomalii [12880101] — wariant 1 — wynik — sukces] "……."\n\n<i>우리는 바다가 아니다.\n우리는 파도가 아니다.</i>\n\n<i>기사의 장창에 미혹이 서린다.\n그에게 있어, 파도가 아닌 것은 아무 의미도 없다.</i>
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880101].successDesc[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: "……."\n\n<i>We are not the sea.\nWe are not its waves.</i>\n\n<i>The knight's great lance falters with doubt.\nWaves are the only things that hold any meaning for him.</i>
   PL: “…”\n\n<i>Nie jesteśmy morzem.\nNie jesteśmy falami.</i>\n\n<i>Na kopii rycerza osiada zwątpienie.\nDla niego nic, co nie jest falą, nie ma znaczenia.</i>
432. [Wydarzenie Anomalii [12880101] — wariant 1 — wynik — porażka] 창에 찔린 {0} 수감자가 다급히 뒤로 물러선다.\n\n<i>안개가 그의 눈을 가렸다. 언어 또한 그의 귓가에 닿지 않는다.\n그저 돌아간 태엽을 풀어가듯, 기사는 창을 들어 올린다.\n그 창은 가로막는 모든 것을 꿰뚫는다.</i>
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880101].failureDesc[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, {0}, \n
   EN: Pierced by the Lance, Sinner {0} retreats with haste.\n\n<i>His eyes are blinded by the fog, and his ears bar our words.\nLike a wound-up clockwork, the Knight once again raises his lance.\nIt punches through everything in its path.</i>
   PL: Kopia dosięga Grzesznika {0}, który w pośpiechu się cofa.\n\n<i>Mgła przesłoniła mu oczy. Słowa nie docierają do jego uszu.\nJak nakręcony mechanizm, który się rozkręca, rycerz unosi kopię.\nTa kopia przeszywa wszystko, co staje jej na drodze.</i>
433. [Dziennik wyniku [12880101_succeed_1] — tekst] <color=#ebcaa2>{0}가</color> %[{1} {2}]/% 얻음
   źródło: AbEventsResultLog-pilgrimage.json :: dataList[id=12880101_succeed_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>{0}</color> gains % [{2} {1}]/%
   PL: <color=#ebcaa2>{0}</color> zyskuje %[{1} {2}]/%
434. [Dziennik wyniku [12880101_failure_1] — tekst] <color=#ebcaa2>{0}의</color> <color=#e30000>체력 - {1}</color>
   źródło: AbEventsResultLog-pilgrimage.json :: dataList[id=12880101_failure_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}, {1}
   EN: <color=#ebcaa2>{0}</color> <color=#e30000>loses {1} HP.</color>
   PL: <color=#ebcaa2>{0}:</color> <color=#e30000>HP - {1}</color>

## Spotkanie z Anomalią [12880201]: Frozen Sinners (AbEvents-pilgrimage)
- plik wydarzenia: `AbEvents-pilgrimage.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

435. [Wydarzenie Anomalii [12880201] — tytuł] 빙결에 걸린 수감자
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880201].title
   limit: do 40 znaków
   EN: Frozen Sinners
   PL: Zamrożeni Grzesznicy
436. [Wydarzenie Anomalii [12880201] — pytanie / działanie] 누구에게 곁을 지키도록 할까?
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880201].behaveDesc
   limit: do 120 znaków
   EN: Who will stand their ground next to the petrified Sinners?
   PL: Kto ma przy nich czuwać?
437. [Wydarzenie Anomalii [12880201] — wariant 1 — wynik — sukces] 곁으로 다가온 {0} 수감자의 온기에 모든 수감자들이 의지를 다진다.\n\n그 순간, 아이린이 치켜든 등불이 타오르듯 기사를 비춘다.\n이베리아의 불꽃이 나아갈 길을 가리키고 있다.\n\n<i>우리는 그와 달리 혼자가 아니기에.\n싸늘한 고독을 홀로 견디지 않았다.</i>
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880201].successDesc[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, {0}, \n
   EN: Sinner {0}'s warmth reignites the fire of determination in the rest of the Sinners.\n\nIn that moment, Irene raises her lamp, showering the knight with its light.\nIberia's flame illuminates our path.\n\n<i>Unlike the knight, we're not alone.\nSo, we did not have to endure the chilling loneliness by ourselves.</i>
   PL: Ciepło Grzesznika {0}, który staje u ich boku, dodaje otuchy wszystkim Grzesznikom.\n\nW tej samej chwili uniesiona przez Irene latarnia rozbłyska i oświetla rycerza.\nPłomień Iberii wskazuje drogę naprzód.\n\n<i>Bo w odróżnieniu od niego nie jesteśmy sami.\nNie musieliśmy w pojedynkę znosić lodowatej samotności.</i>
438. [Wydarzenie Anomalii [12880201] — wariant 1 — wynik — porażka] <i>몰아치는 광풍 속에 파도처럼 기사의 창이 밀려온다.\n고독은 나누어지지 않았다.</i>
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880201].failureDesc[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: <i>The knight's lance charge breaks through the gale like an unstoppable wave.\nLoneliness could not be shared.</i>
   PL: <i>W szalejącej wichurze niczym fala nadciąga kopia rycerza.\nSamotności nie udało się podzielić.</i>
439. [Dziennik wyniku [12880201_succeed_1] — tekst] <color=#ebcaa2>모든 아군의</color> <color=#16849f>[{0}]</color> 해제
   źródło: AbEventsResultLog-pilgrimage.json :: dataList[id=12880201_succeed_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#16849f>, {0}
   EN: Remove <color=#16849f>[{0}]</color> from <color=#ebcaa2>all allies</color>
   PL: <color=#ebcaa2>Wszyscy sojusznicy</color> tracą <color=#16849f>[{0}]</color>

## Spotkanie z Anomalią [12880301]: The Last Knight and Rocinante (AbEvents-pilgrimage)
- plik wydarzenia: `AbEvents-pilgrimage.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

440. [Wydarzenie Anomalii [12880301] — tytuł] 마지막 기사와 로시난테
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880301].title
   limit: do 50 znaków
   EN: The Last Knight and Rocinante
   PL: Ostatni Rycerz i Rosynant
441. [Wydarzenie Anomalii [12880301] — pytanie / działanie] 누가 기사의 질주를 멈출 수 있을까?
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880301].behaveDesc
   limit: do 120 znaków
   EN: Who can put a stop to the knight's charge?
   PL: Kto zdoła powstrzymać szarżę rycerza?
442. [Wydarzenie Anomalii [12880301] — wariant 1 — wynik — sukces] {0} 수감자가 기사의 길에 난입하자, 일순 그 맹렬한 질주가 멈춘다.\n\n재판관은, 아이린은 그 틈을 놓치지 않았다.\n핸드캐논이 불을 뿜으면, 그 충격에 기사가 낙마한다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880301].successDesc[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The knight's fierce charge briefly wavers when Sinner {0} jumps in his path.\n\nThe Inquisitor quickly capitalizes on this momentary opening—\nA blinding spark flies from her hand cannon, and the knight is thrown off his steed.
   PL: Gdy Grzesznik {0} wkracza rycerzowi w drogę, wściekła szarża na moment ustaje.\n\nSędzia, Irene, nie przepuszcza tej szansy.\nHand cannon pluje ogniem, a wstrząs zrzuca rycerza z siodła.
443. [Wydarzenie Anomalii [12880301] — wariant 1 — wynik — porażka] {0} 수감자는 기사의 길에 난입했고, 그 대가를 치뤘다.\n\n<i>어디로 꺾어도, 시야의 종착은 바다다.\n바다가 보이는 한, 기사는 그저 질주할 뿐이다.\n질주하는 한, 기사는 멈출 수 없다.</i>
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880301].failureDesc[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, {0}, \n
   EN: Sinner {0} jumps in the Knight's path, and pay the price dearly.\n\n<i>Wherever we turn, we are beset in all directions by endless horizons of the sea.\nAnd where there is sea, the Knight races.\nThe Knight's gallop is unstoppable.</i>
   PL: Grzesznik {0} wkracza rycerzowi w drogę i płaci za to.\n\n<i>Dokądkolwiek skręcić, kres spojrzenia to morze.\nDopóki widać morze, rycerz tylko gna.\nDopóki gna, rycerz nie może się zatrzymać.</i>
444. [Dziennik wyniku [12880301_succeed_1] — tekst] <color=#ebcaa2>스킬</color> <color=#185188>[{0}]</color>와 합을 할 수 있음
   źródło: AbEventsResultLog-pilgrimage.json :: dataList[id=12880301_succeed_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#185188>, {0}
   EN: <color=#185188>[{0}]</color> <color=#ebcaa2>Skill</color> becomes Clashable
   PL: <color=#ebcaa2>Z umiejętnością</color> <color=#185188>[{0}]</color> można wejść w starcie

## Spotkanie z Anomalią [12880302]: The Last Knight and Rocinante (AbEvents-pilgrimage)
- plik wydarzenia: `AbEvents-pilgrimage.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

445. [Wydarzenie Anomalii [12880302] — tytuł] 마지막 기사와 로시난테
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880302].title
   (powtórzenie elementu 440 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Wydarzenie Anomalii [12880302] — opis wydarzenia] 홀로 선 기사 아래, 짙은 그림자가 드리운다.\n그곳에선 사르륵, 살갗 부딪히는 소리가 번진다.\n\n"…저 기사를 상대하려고 저렇게나 모여든 것인겐가?"\n\n"처음에는 동족이라 생각하고 살펴보았을 거야. 그러다 깨달은 거지."\n"저 기사가, 거대한 의지를 거스른 배신자라는 걸."\n\n기사가 수면을 짓밟고 도약하면, 바다는 그를 붙잡으려 거세게 몰아친다.\n파도는 높이 들이쳐 기사를 물어뜯고, 짓눌러, 아래로  끌어낸다.\n\n그럼에도 기사는 다시 한번 파도를 발판 삼아 뛰어오른다.\n바다는 그가 있을 곳이 아니다.\n\n<i>거대한 의지에 맞서, 머리를 꼿꼿이 치켜들고.\n굴복하지 않는 기사가 바다를 넘어, 이곳으로 온다.</i>
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880302].eventDesc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, \n
   EN: Dense shadow pools under the lone Knight.\nSusurrus of teeming flesh sliding against flesh can be heard from beneath.\n\n"... Art they gathered to defeat the knight?"\n"They must've first gathered there, believing him to be one of them, until they came to a realization..."\n"... that the knight is a traitor to the great will."\n\nThe knight leaps off from the surface, but the sea rises violently in response to drag him back down.\nThe waves crest high, gnawing upon the knight, crashing him back down to the water's surface.\n\nBut he leaps once again, the cresting waves as his stepping stones.\nHe belongs not to the sea.\n\n<i>He stands tall against the great will, his head held high in eternal defiance.\nThe unremittent Knight rides across the watery mountains, and charges at us.</i>
   PL: Pod samotnym rycerzem gęstnieje ciemny cień.\nRozchodzi się stamtąd szelest, odgłos ocierającej się o siebie skóry.\n\n“…Azaliż zebrały się tak tłumnie, by stawić czoła temu rycerzowi?”\n\n“Z początku pewnie wzięły go za swojego i przyglądały mu się. Aż w końcu zrozumiały.”\n“Że ten rycerz to zdrajca, który sprzeciwił się wielkiej woli.”\n\nGdy rycerz odbija się od tafli i wzbija w górę, morze rzuca się wściekle, by go pochwycić.\nFale wspinają się wysoko, kąsają rycerza, przygniatają go i ściągają w dół.\n\nA jednak rycerz raz jeszcze wybija się, biorąc fale za stopnie.\nMorze to nie jego miejsce.\n\n<i>Stawia czoło wielkiej woli, z głową dumnie uniesioną.\nNieugięty rycerz przebywa morze i nadciąga tutaj.</i>
447. [Wydarzenie Anomalii [12880302] — pytanie / działanie] 높고 강한 울음소리가 울려퍼진다.\n기사의 말은 무언가를 경고하고 있다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880302].behaveDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A high-pitched and powerful cry resonates.\nThe knight's steed is sending out a warning for something.
   PL: Rozlega się wysokie, potężne rżenie.\nKoń rycerza przed czymś ostrzega.
448. [Wydarzenie Anomalii [12880302] — wariant 1 — wynik — sukces] {0} 수감자가 기사의 걸음을 멈춰세웠다.\n그리고... 파도가 들이친다.\n\n한번, 두번, 세번.\n뒷골목의 밤과 달리, 이 주기는 세번에서 멈추지 않는다.\n\n<i>그는 파도에 저항해왔고, 앞으로도 저항할 운명이므로.\n그가 가라앉을 때까지 바다에는 파도가 칠 것이다.</i>
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880302].successDesc[#0]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, {0}, \n
   EN: Sinner {0} brings the knight's charge to a stop.\nThen... the waves begin to crash in.\n\nOnce, twice, thrice...\nBut unlike the Night in the Backstreets, the waves don't stop coming.\n\n<i>He has always challenged the waves, and is fated to do so for eternity.\nThe waves will always shake the sea, until the day of the knight's sinking.</i>
   PL: Grzesznik {0} zatrzymuje rycerza w pół kroku.\nA wtedy… nadciągają fale.\n\nRaz, drugi, trzeci.\nInaczej niż w Nocy w Zaułkach ten rytm nie kończy się na trzech.\n\n<i>Bo zawsze opierał się falom i takie jest jego przeznaczenie.\nFale będą bić o morze, dopóki rycerz nie zatonie.</i>
449. [Wydarzenie Anomalii [12880302] — wariant 1 — wynik — porażka] {0} 수감자는 기사의 길에 난입했고, 그 대가를 치뤘다.\n\n<i>기사는 파도를 거슬러 육지를 밟는다.\n육지의 고향. 자라지 못한 이삭. 반짝이는, 아니. 높디높은.</i>\n\n<i>그의 길에는 이미 지나쳐 버린 전설만이 남았으니.\n파도가 몇 번을 들이쳐도, 그는 속박되지 않을 것이다.</i>
   źródło: AbEvents-pilgrimage.json :: dataList[id=12880302].failureDesc[#0]
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, {0}, \n
   EN: Sinner {0} jumps in the knight's path, and pays the price dearly.\n\n<i>The knight rides against the waves, and reaches land.\nThe land-home. The grains that never sprouted. His path is twinkling—no, unfathomably tall.</i>\n\n<i>In that path, there remains but a legend of a bygone era.\nHe will never be bound, no matter how many times the waves would crash unto him.</i>
   PL: Grzesznik {0} wdziera się rycerzowi w drogę i płaci za to.\n\n<i>Rycerz pod prąd fal wstępuje na ląd.\nLądowy dom. Kłos, który nie wyrósł. Lśniąca, nie. Najwyższa z wysokich.</i>\n\n<i>Na jego drodze została już tylko minona legenda.\nIleż razy by fale nie uderzały, nic go nie spęta.</i>
450. [Dziennik wyniku [12880302_succeed_1] — tekst] <color=#ebcaa2>패시브</color> <color=#e46324>[{0}]</color> 비활성화
   źródło: AbEventsResultLog-pilgrimage.json :: dataList[id=12880302_succeed_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e46324>, {0}
   EN: <color=#e46324>[{0}]</color> <color=#ebcaa2>Passive</color> deactivated
   PL: <color=#ebcaa2>Pasywka</color> <color=#e46324>[{0}]</color> wyłączona
451. [Dziennik wyniku [12880302_succeed_2] — tekst] <color=#ebcaa2>{0}가</color> %[{1}]/% 얻음
   źródło: AbEventsResultLog-pilgrimage.json :: dataList[id=12880302_succeed_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}
   EN: <color=#ebcaa2>{0}</color> gains %[{1}]/%
   PL: <color=#ebcaa2>{0}</color> zyskuje %[{1}]/%
452. [Dziennik wyniku [12880302_failure_2] — tekst] <color=#ebcaa2>{0}에게</color> %[{1} {2}]/% 부여
   źródło: AbEventsResultLog-pilgrimage.json :: dataList[id=12880302_failure_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: Apply %[{2} {1}]/% on <color=#ebcaa2>{0}</color>
   PL: <color=#ebcaa2>{0}</color> otrzymuje %[{1} {2}]/%

## Spotkanie z Anomalią [97107402]: Iberians and the Ægir - #3 (AbEvents-pilgrimage)
- plik wydarzenia: `AbEvents-pilgrimage.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

453. [Wydarzenie Anomalii [97107402] — tytuł] 이베리아인과 에기르인 3차
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107402].title
   limit: do 40 znaków
   EN: Iberians and the Ægir - #3
   PL: Iberyjczycy i Ægirczycy, część 3
454. [Wydarzenie Anomalii [97107402] — opis wydarzenia] 저들이 바라지 않을 뿐, 누군가는 간절히 바랄지도 모른다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107402].eventDesc
   limit: do 120 znaków
   EN: They might not, but there has to be someone who needs your help.
   PL: Oni może tego nie chcą, ale ktoś inny może tego rozpaczliwie potrzebować.
455. [Wydarzenie Anomalii [97107402] — pytanie / działanie] 어떤 수감자가 나설까?
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107402].behaveDesc
   limit: do 120 znaków
   EN: Who will speak?
   PL: Który Grzesznik wystąpi?
456. [Wydarzenie Anomalii [97107402] — wariant 1 — wynik — sukces] "…그렇네요. 그저 바라는 게 다를 뿐이었을지도."\n\n"시간을 더 갖고 접근해야겠어요. 그리고 연구의 방향성도… 조금 다르게 잡는 편이 좋겠네요."\n\n"소금으로 인해 황폐해진 땅을 되돌릴 방법이라든가…"\n\n"아, 혹시 바다로 가실 예정이면 이걸 받아주시겠어요?"\n\n"오랜 시간 연구한 시테러에 관한 연구 자료예요. 당장은 저도, 육지 사람들도 쓸 곳이 없는 것 같으니, 여러분이 써주세요."\n\n연구 자료를 넘겨준 그는 홀가분한 표정으로 어딘가를 향해 떠나갔다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107402].successDesc[#0]
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... Maybe so. Maybe it was just a matter of what they actually want."\n\n"I should approach this more carefully, and... possibly find a different research angle."\n\n"Maybe it should be about trying to find a way to restore the soil from all the salt that destroyed it."\n\n"Oh, if you're headed out to sea, would you take this with you?"\n\n"These are years' worth of Sea Terror research notes. Take them, maybe you'll find more use for them than I or the land-dwellers did."\n\nAfter handing over his research notes, the Ægir walks away with an unburdened expression.
   PL: “…Rzeczywiście. Może po prostu chcieli czegoś innego.”\n\n“Muszę podejść do tego cierpliwiej. A kierunek badań… też lepiej będzie nieco zmienić.”\n\n“Choćby szukać sposobu, jak odzyskać ziemię zniszczoną przez sól…”\n\n“Ach, jeśli wybieracie się na morze, czy moglibyście to wziąć?”\n\n“To materiały z moich wieloletnich badań nad Sea Terrorami. Na razie ani mnie, ani ludziom z lądu na nic się nie zdadzą, więc niech wam posłużą.”\n\nOddawszy nam materiały, ruszył gdzieś przed siebie z wyraźną ulgą na twarzy.
457. [Wydarzenie Anomalii [97107402] — wariant 1 — wynik — porażka] "그럴지도 모르겠네요."\n\n"하지만… 바다의 위협은 사라지지 않을 거예요."\n\n"당장 눈앞에 보이지 않는다고 해서, 멀리할 수는 없어요."\n\n연구 자료를 품에 안은 그는 비장한 표정으로 어딘가를 향해 떠나갔다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107402].failureDesc[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Maybe so."\n\n"But... the threat of the sea won't disappear just because you looked away from it."\n\n"You shouldn't ignore it, even when it's not here right now."\n\n"The Ægir tightly clutches the research notes and walk away, determined."
   PL: “Może i tak.”\n\n“Ale… zagrożenie z morza nie zniknie.”\n\n“Nie można go od siebie odsuwać tylko dlatego, że nie widać go tuż przed oczami.”\n\nPrzyciskając materiały do piersi, ruszył gdzieś przed siebie z zaciętym wyrazem twarzy.

## Spotkanie z Anomalią [97107501]: The Glorious Past of Iberia (AbEvents-pilgrimage)
- plik wydarzenia: `AbEvents-pilgrimage.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

458. [Wydarzenie Anomalii [97107501] — tytuł] 이베리아의 과거 찬란한 영광
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107501].title
   limit: do 40 znaków
   EN: The Glorious Past of Iberia
   PL: Dawna świetność Iberii
459. [Wydarzenie Anomalii [97107501] — pytanie / działanie] 어느 수감자가 나서볼까?
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107501].behaveDesc
   limit: do 120 znaków
   EN: Who will step forth?
   PL: Który Grzesznik się zgłosi?
460. [Wydarzenie Anomalii [97107501] — wariant 1 — wynik — sukces] {0} 수감자가 낡은 가방 안에서 황금빛 나침반을 하나 찾아냈다.\n\n대개척의 시대에 만들어진 유물이라 적힌 나침반에는 기이한 힘이 서려 있다.\n\n"이런 유물이 이렇게 멀쩡한 상태로 보존되기는 어려울 텐데…"\n\n"이 공간은 관리자 단테가 집단의 무의식과 표상에서 심상과 어울리는 것을 모아 만든 다리에 불과합니다."\n\n"어딘가 존재할 수 있지만, 동시에 실재하지 않을 수도 있죠."\n\n아이린은 탐이 나는 듯, 나침반을 바라보다가…\n\n이내 그것이 실재하는 유물이 아니라는 것을 납득한 듯 고개를 돌렸다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107501].successDesc[#0]
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Sinner {0} picked out a golden compass from inside a weathered bag.\n\nThe inscription on the compass indicates that it is an artifact created during the era of grand expeditions.\n\n"How is this artifact still so intact...?"\n\n"This place is only a bridge, made of items pulled from the group unconscious that are most appropriate for the fathoms."\n\n"It may truly exist, but it may not be reality."\n\nIrene stares at the compass for a moment, tempted...\n\n... before turning around, having accepted the fact that it probably isn't a real artifact.
   PL: W starej torbie Grzesznik {0} znajduje złoty kompas.\n\nWedług napisu to pamiątka z epoki Wielkiej Ekspansji i rzeczywiście bije od niej dziwna moc.\n\n“Trudno o tak dobrze zachowany zabytek…”\n\n“To miejsce jest jedynie mostem, który Kierownik Dante zbudował z tego, co w zbiorowej nieświadomości i jej wyobrażeniach współbrzmi z obrazami duszy.”\n\n“To może gdzieś istnieć, a zarazem może nie być rzeczywiste.”\n\nIrene wpatrywała się w kompas z wyraźną chęcią…\n\nale wkrótce, pogodzona z tym, że to nie prawdziwy zabytek, odwróciła wzrok.
461. [Wydarzenie Anomalii [97107501] — wariant 1 — wynik — porażka] {0} 수감자가 한참을 살펴보았지만, 별다른 것은 나오지 않았다.\n\n"뭐… 더 없는 것 같은데요."\n\n"슬슬 나가는 게 좋을 것 같소."\n\n수감자들의 말을 따라 서둘러 다른 곳으로 이동하기로 했다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107501].failureDesc[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} looked around for a while, but it was to no avail.\n\n"Huh... I don't think we'll find anything else in here."\n\n"We best depart anon, then."\n\nSo, we decided to move on.
   PL: Grzesznik {0} przeszukuje torbę dłuższą chwilę, ale nic ciekawego nie znajduje.\n\n“No… chyba nic więcej tu nie ma.”\n\n“Czas już stąd ruszać, zda się.”\n\nZa radą Grzeszników pospiesznie ruszyliśmy gdzie indziej.

## Spotkanie z Anomalią [97107602]: A Story of Lighthouse Keepers and The Profound Silence - #3 (AbEvents-pilgrimage)
- plik wydarzenia: `AbEvents-pilgrimage.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

462. [Wydarzenie Anomalii [97107602] — tytuł] 등대지기, 고요함(대침묵)에 대한 이야기 3차
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107602].title
   limit: do 80 znaków
   EN: A Story of Lighthouse Keepers and The Profound Silence - #3
   PL: Opowieść o latarnikach i ciszy (Wielkim Milczeniu), część 3
463. [Wydarzenie Anomalii [97107602] — wariant 1 — wynik — sukces] "…이건 그 빛이 분명 저 바다에 존재했다는 마지막 증거라네."\n\n"등대지기는 언제나 세 개의 열쇠를 지녀야 했지. 하나로 문을 열고, 둘로 연락을 보내고, 셋으로 빛을 비추었으니."\n\n"하지만 이제는 그 무엇도 할 수 없군."\n\n"…자네들이 가지게."\n\n"어디로 나아가는지는 모르겠지만, 세 열쇠 중 하나는 쓸 날이 올지도 모른다네."\n\n거절하려 했지만, 노인은 끝까지 열쇠를 손에 쥐여주었다.\n\n"이곳에 등대가 있었다는 것을."\n\n"바다가… 어둡지만은 않았다는 것을 기억해 주게."\n\n노인과 작별하고 절벽에서 내려왔을 때쯤, 뒤에서 파도치는 소리가 들렸다.\n\n더 이상, 절벽 위에는 노인의 모습이 보이지 않는다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107602].successDesc[#0]
   limit: do 890 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "This is the last evidence in this world that light ever existed out there, at sea."\n\n"A lighthouse keeper always had to carry three keys on them—one to open doors, one to send messages, and one to light the sea."\n\n"I don't suppose they'll do any of that now."\n\n"... Take it."\n\n"I don't know where you're going, but one of these keys may come in handy."\n\nWe tried to refuse, but the old man was insistent as he placed the key in my hand.\n\n"Remember."\n\n"Remember that there once was a lighthouse here. That the sea wasn't always dark."\n\nAs we were descending the cliffs after bidding the old man farewell, I heard the splash of waves coming from behind us.\n\nThe old man was nowhere to be seen on the cliff.
   PL: “…Oto ostatni dowód, że tamto światło naprawdę istniało na tym morzu.”\n\n“Latarnik zawsze musiał nosić przy sobie trzy klucze. Pierwszym otwierał drzwi, drugim wysyłał wiadomości, trzecim zapalał światło.”\n\n“Ale teraz żaden z nich już niczego nie zdziała.”\n\n“…Weźcie go.”\n\n“Nie wiem, dokąd zmierzacie, ale może przyjdzie dzień, kiedy jeden z trzech kluczy się przyda.”\n\nPróbowałem odmówić, ale starzec uparcie wcisnął mi klucz do ręki.\n\n“Pamiętajcie, że stała tu latarnia.”\n\n“Że morze… nie zawsze było tylko ciemne.”\n\nKiedy pożegnaliśmy się ze starcem i zeszliśmy z urwiska, za plecami usłyszałem szum fal.\n\nNa urwisku nie było już starca.
464. [Wydarzenie Anomalii [97107602] — wariant 1 — wynik — porażka] "…이건 그 빛이 분명 저 바다에 존재했다는 마지막 증거지."\n\n"허허… 굳이 그렇게까지 관심 가져줄 필요는 없다네."\n\n"얼굴에 별로 궁금하지 않다고 다 쓰여있으니."\n\n"날이 어두워졌군. 어서 가보시게."\n\n노인과 작별하고 절벽에서 내려왔을 때쯤, 뒤에서 파도치는 소리가 들렸다.\n더 이상, 절벽 위에는 노인의 모습이 보이지 않는다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107602].failureDesc[#0]
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "This is the last evidence in this world that the light ever existed out there, at sea."\n\n"Ha ha... but don't force yourselves to listen to this old man's ramblings."\n\n"I can tell from your looks that none of you are very interested anyhow."\n\n"It's getting late. Hurry you home, or to wherever you were going."\n\nAs we were descending the cliffs after bidding the old man farewell, I heard the splash of waves coming from behind us.\n\nThe old man was nowhere to be seen on the cliff.
   PL: “…Oto ostatni dowód, że tamto światło naprawdę istniało na tym morzu.”\n\n“He, he… Nie musicie aż tak udawać zainteresowania.”\n\n“Na twarzach macie wypisane, że nic was to nie obchodzi.”\n\n“Ściemniło się. Idźcie już.”\n\nKiedy pożegnaliśmy się ze starcem i zeszliśmy z urwiska, za plecami usłyszałem szum fal.\nNa urwisku nie było już starca.

## Spotkanie z Anomalią [97107701]: Here, the Church of the Deep is giving out food made of Sea Terrors under the guise of relief to turn Iberians into Sea Terrors (AbEvents-pilgrimage)
- plik wydarzenia: `AbEvents-pilgrimage.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

465. [Wydarzenie Anomalii [97107701] — tytuł] 심해 교단이 이베리아인들을 시테러화하기 위해, 굶주린 자들을 돕는 척하며 시테러 음식을 나누는 모습
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107701].title
   limit: do 170 znaków
   EN: Here, the Church of the Deep is giving out food made of Sea Terrors under the guise of relief to turn Iberians into Sea Terrors
   PL: Kościół Głębin rozdaje głodnym jedzenie z Sea Terrorów pod pozorem pomocy, by zmienić Iberyjczyków w Sea Terrory
466. [Wydarzenie Anomalii [97107701] — pytanie / działanie] 어느 수감자가 나서볼까?
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107701].behaveDesc
   (powtórzenie elementu 459 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
467. [Wydarzenie Anomalii [97107701] — wariant 1 — wynik — sukces] "잘 드신 것 같아 다행입니다."\n\n"그런데… 정말로 잘 드셨는지 궁금하군요."\n\n{0} 수감자가 침착하게 맛이 독특하긴 했지만, 잘 먹었다고 말했다.\n\n그러자 음식을 내어준 이는 의심을 거두고 고개를 돌렸다.\n\n"입맛에 맞았다니 다행이군요."\n\n"다음에 오시면 더 드리겠습니다."\n\n이곳에 더 머물 이유가 없어 밖으로 나왔다.\n그 순간, 두건 쓴 자들의 시선이 이쪽을 향하는 듯한 기분이 들었지만…"\n어수선한 틈을 타 자리에서 벗어날 수 있었다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107701].successDesc[#0]
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "We're so glad you enjoyed the food."\n\n"But... did you actually eat it, or...?"\n\n{0} replies calmly: while the flavor was certainly unique, we did like it.\n\nAt that, they seemed to withdraw their suspicion and turned away.\n\n"Glad to hear it."\n\n"Please, come back any time, and we'll share some more."\n\nWithout any reason to stay, we left the building.\n\nI felt a little prick on the back of my head, as though the hooded people were staring at us as we walked away, but...\n\n... we managed to quicken our pace and disappear.
   PL: “Cieszę się, że smakowało.”\n\n“Ale… ciekawe, czy naprawdę państwo zjedli.”\n\nGrzesznik {0} spokojnie odpowiada, że smak był co prawda osobliwy, ale bardzo nam smakowało.\n\nWtedy ten, który nas poczęstował, porzucił podejrzenia i się odwrócił.\n\n“Miło mi, że przypadło państwu do gustu.”\n\n“Następnym razem dam więcej.”\n\nNie mieliśmy powodu dłużej tam zostawać, więc wyszliśmy.\nW tej chwili poczułem, że zakapturzone postacie kierują na nas wzrok…\nale w panującym zamieszaniu udało się nam wymknąć.
468. [Wydarzenie Anomalii [97107701] — wariant 1 — wynik — porażka] "잘 드신 것 같아 다행입니다."\n\n"그런데… 정말로 잘 드셨는지 궁금하군요."\n\n{0} 수감자가 다급히 맛이 독특하긴 했지만, 잘 먹었다고 말했다.\n\n그러자 음식을 내어준 이는 의심을 거두고 고개를 돌린 듯하다가.\n\n"…아무래도 입맛에 안 맞았던 모양이군요."\n\n"먹지 않고 숨겨두시다니."\n\n두건 쓴 자들을 비롯해, 북적거리던 모든 이들의 시선이 우리를 향한다.\n\n그 괴기스러운 분위기에 얼어붙은 것도 잠시.\n\n칼을 꺼내 들고 달려오는 두건 쓴 자들을 피해, 재빨리 자리에서 벗어났다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107701].failureDesc[#0]
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "We're so glad you enjoyed the food."\n\n"But... did you actually eat it, or...?"\n\n{0} replies almost instantly: while the flavor was certainly unique, we did like it.\n\nAt that, they seemed to withdraw their suspicion and turned away...\n\n"You didn't quite enjoy the food, did you?"\n\n"Hiding it away instead of eating..."\n\nEveryone turns around and looks at us, the hubbub instantly coming to a stop.\n\nWe momentarily froze up, but...\n\n... the moment the hooded people began to run after us, we quickly got up and got away.
   PL: “Cieszę się, że smakowało.”\n\n“Ale… ciekawe, czy naprawdę państwo zjedli.”\n\nGrzesznik {0} pospiesznie zapewnia, że smak był co prawda osobliwy, ale bardzo nam smakowało.\n\nTen, który nas poczęstował, już niby porzucił podejrzenia i się odwrócił, gdy nagle…\n\n“…Najwyraźniej jednak nie przypadło państwu do gustu.”\n\n“Schowali to państwo, zamiast zjeść.”\n\nWzrok zakapturzonych postaci, a za nimi całego tłumu, zwraca się ku nam.\n\nTa upiorna atmosfera zmroziła nas tylko na chwilę.\n\nZakapturzeni dobyli noży i rzucili się na nas, a my czym prędzej czmychnęliśmy.

## Spotkanie z Anomalią [97107801]: 97107801 (AbEvents-pilgrimage)
- plik wydarzenia: `AbEvents-pilgrimage.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

469. [Wydarzenie Anomalii [97107801] — pytanie / działanie] 어느 수감자가 나서볼까?
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107801].behaveDesc
   (powtórzenie elementu 459 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Wydarzenie Anomalii [97107801] — wariant 1 — wynik — sukces] "아하… 재판관에게 인도받아 피난 중이었나 보군."\n\n"보아하니 재판관이 된 지 얼마 되지 않은 것 같은데, 조금만 더 힘써주게."\n\n"…아, 부탁 하나만 하지."\n\n"이 등불을 재판소로 가져가 줄 수 있겠나?"\n\n"전해주게, 한 재판관이 안개를 걷고, 고난을 헤쳐 나가다… 국가를 위해 그 운명을 바쳤다고."\n\n밝고 따스한 등불.\n\n이베리아의 재판관들은 이 불빛을 이어 나가기 위해, 바다와 맞서는 듯하다.\n\n작지만 무거운 등불을 받아 들고, 우리는 걸음을 옮겼다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107801].successDesc[#0]
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Aha... the Inquisitor must've been leading you out of here."\n\n"You seem quite new, Inquisitor. Do keep up the good work."\n\n"... Ah, but before you go..."\n\n"Would you please take this lamp to the Inquisition?"\n\n"Please tell them that there was an Inquisitor who walked through the mists, its trials, and... eventually, made his country his fate."\n\nThe lamp is bright and warm.\n\nThis must be what the Inquisitors of Iberia are fighting the ocean to keep lit.\n\nWe take the small but weighty lamp and continue.
   PL: “Aha… Sędzia wyprowadzała was w bezpieczne miejsce.”\n\n“Widzę, że niedawno zostałaś sędzią. Wytrwaj jeszcze trochę.”\n\n“…Ach, jeszcze jedna prośba.”\n\n“Zaniesiesz tę latarnię do Inkwizycji?”\n\n“Przekaż im, że pewien sędzia rozwiewał mgłę, przedzierał się przez trudy… i oddał swój los ojczyźnie.”\n\nJasna, ciepła latarnia.\n\nIberyjscy sędziowie chyba właśnie po to stawiają czoła morzu, by ten płomień nie zgasł.\n\nWzięliśmy małą, lecz ciężką latarnię i ruszyliśmy dalej.
471. [Wydarzenie Anomalii [97107801] — wariant 1 — wynik — porażka] "못 보던 얼굴이군."\n\n"어디서 재판관의 옷을 구해 입은 건진 모르겠지만… 우선 여기서 도망치게나."\n\n"시민의 역할은 무사히 돌아가 이베리아의 부흥을 돕는 일이다."\n\n"이곳, 최전선에서 바다의 침략을 막아내는 것은… 국가를 위해 모든 것을 바치기로 한 우리 재판관들로 충분하다네."\n\n재판관은 그 말을 끝으로 우리를 빠르게 피난시켰다.
   źródło: AbEvents-pilgrimage.json :: dataList[id=97107801].failureDesc[#0]
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "I haven't seen her before."\n\n"No idea where you found yourself an Inquisitor's garb, but... do evacuate quickly from here."\n\n"But the role of a civilian is to survive and contribute to Iberia's revival."\n\n"You needn't sacrifice yourselves on the front lines to hold the line against the very sea... for that is the Inquisitors' role.\n\nWith that, the Inquisitor quickly saw us away from here.
   PL: “Nie znam tej twarzy.”\n\n“Nie wiem, skąd ta panna wzięła strój sędziego… ale na razie uciekajcie stąd.”\n\n“Zadaniem obywateli jest wrócić cało i pomóc w odrodzeniu Iberii.”\n\n“Tu, na pierwszej linii, odpieranie najazdu morza… to sprawa dla nas, sędziów, którzy przysięgli oddać ojczyźnie wszystko.”\n\nPo tych słowach sędzia szybko odprowadził nas w bezpieczne miejsce.

## Spotkanie z Anomalią [1081401]: Daily Life (AbEvents-tktRe)
- plik wydarzenia: `AbEvents-tktRe.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

472. [Wydarzenie Anomalii [1081401] — tytuł] 일상 생활
   źródło: AbEvents-tktRe.json :: dataList[id=1081401].title
   limit: do 40 znaków
   EN: Daily Life
   PL: Życie codzienne
473. [Wydarzenie Anomalii [1081401] — pytanie / działanie] 어떤 수감자가 쿠션을 찾아볼까?
   źródło: AbEvents-tktRe.json :: dataList[id=1081401].behaveDesc
   limit: do 120 znaków
   EN: Who will look for a cushion?
   PL: Który Grzesznik poszuka poduszki?
474. [Wydarzenie Anomalii [1081401] — wariant 1 — wynik — sukces] {0} 수감자가 무언가를 찾아 들고 돌아왔다.\n\n푹신해 보이는 쿠션이다.\n\n"직접 받는 것 보다 이 위로 떨어지게 유도하면..."\n\n다른 수감자들은 낙하 예상 지점에서 주변에서 위험해 보이는 것들을 빠르게 치워냈다.\n\n그리고, {0} 수감자는 그 쿠션을 넓게 펼쳐 주민이 떨어질 장소를 안전하게 만들었다.\n\n...마침내, 그 자는 푹신하고 안락한 소리를 천천히 내어놓으며 쿠션 위로 떨어졌다.
   źródło: AbEvents-tktRe.json :: dataList[id=1081401].successDesc[#0]
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} returned, carrying something in their hands.\n\nIt's a plush cusion.\n\n"Let's try to make sure that the person falls on top of this thing, instead of trying to catch them ourselves..."\n\nThe other Sinners moved quickly, removing any dangerous objects from the area.\n\nFinally, {0} moved the cushion to just the right spot to break the civilian's fall.\n\n... Eventually, the falling civilian gently hit the cushion. It sounded rather comfy.
   PL: Grzesznik {0} wraca, niosąc coś w rękach.\n\nTo poduszka, wygląda na miękką.\n\n“Zamiast łapać, lepiej sprawić, żeby spadł prosto na nią…”\n\nPozostali Grzesznicy szybko uprzątnęli z miejsca, gdzie miał spaść, wszystko, co wyglądało groźnie.\n\nA Grzesznik {0} rozłożył szeroko poduszkę, żeby mieszkaniec bezpiecznie wylądował.\n\n…W końcu spadający z miękkim, przytulnym odgłosem opadł na poduszkę.
475. [Wydarzenie Anomalii [1081401] — wariant 1 — wynik — porażka] {0} 수감자가 무언가를 찾은 것 같다.\n\n푹신해 보이는 쿠션이다.\n\n하지만...\n\n"아니, 야. 이거 작잖아."\n\n상반신도 간신히 가릴 법한 작은 쿠션이었다.\n\n"어, 없는 것 보다는 낫지 않겠는가!"\n\n다른 것을 구할 시간이 없어, 수감자들이 최대한 둥글게 모여, 다함께 그 자를 받아내기로 했다.\n\n...마침내, 그 자는 수감자들의 위로 떨어졌다.\n\n무게가 분산되고, 작달막한 그 쿠션이 허리를 받쳐주어 그 자는 안전하게 추락했으나...\n\n수감자들은 팔이 부러지거나 허리에 금이 간 것 같았다.
   źródło: AbEvents-tktRe.json :: dataList[id=1081401].failureDesc[#0]
   limit: do 880 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} returned, carrying something in their hand.\n\nIt's a plush cushion.\n\nBut...\n\n"Oi, what's wrong with you? This thing's way too small!"\n\nIt's barely large enough to cover someone's torso.\n\n"W-well, 'tis better than having naught to break their fall!"\n\nEither way, there wasn't enough time for us to go out and look for an alternative. The Sinners decided to stand around in a circle to use their bodies to break their fall.\n\n... Who, eventually, did.\n\nThe shock absorption was distributed amongst several bodies, and the tiny cushion at least managed to protect the person's back, but...\n\n... once it was over, most of the Sinners were stumbling around with either broken arms or cracked spines.
   PL: Grzesznik {0} chyba coś znalazł.\n\nTo poduszka, wygląda na miękką.\n\nAle…\n\n“Ej, no weź. Przecież to jest malutkie.”\n\nPoduszeczka ledwie zakryłaby komuś tułów.\n\n“E-e, wszak lepszy rydz niż nic!”\n\nNie było czasu szukać czegoś innego, więc Grzesznicy stanęli możliwie ciasnym kręgiem, żeby złapać go wspólnie.\n\n…I w końcu spadł prosto na Grzeszników.\n\nCiężar się rozłożył, a mała poduszka podparła mu plecy, więc wylądował bezpiecznie, ale…\n\nGrzesznicy mieli chyba połamane ręce albo popękane kręgosłupy.

## Spotkanie z Anomalią [1081501]: T Corp. Collector (AbEvents-tktRe)
- plik wydarzenia: `AbEvents-tktRe.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

476. [Wydarzenie Anomalii [1081501] — tytuł] T사 징수관
   źródło: AbEvents-tktRe.json :: dataList[id=1081501].title
   limit: do 40 znaków
   EN: T Corp. Collector
   PL: Poborca T Corp.
477. [Wydarzenie Anomalii [1081501] — pytanie / działanie] 어떤 수감자가 허가를 받으러 다녀올까?
   źródło: AbEvents-tktRe.json :: dataList[id=1081501].behaveDesc
   limit: do 120 znaków
   EN: Who will go receive a pass?
   PL: Który Grzesznik pójdzie po przepustkę?
478. [Wydarzenie Anomalii [1081501] — wariant 1 — wynik — sukces] "통행 허가원은 이쪽에 있습니다."\n\n접수원이 안내하는 대로, {0} 수감자는 한쪽에 있는 허가원을 작성했다.\n\n"이곳과 이곳 그리고 이곳도 채워주셔야합니다."\n\n{0} 수감자는 당연하다는 듯이 채워냈다.\n\n"이 목적이시라면, 이정도의 안을 내야합니다."\n\n"어..."\n\n{0} 수감자는 당황하듯 이쪽을 바라보았다.\n\n"그런데, 이번에 시간 로또에 당첨되신 분이 통행 목적의 시민에게 써 달라고 기부를 해주셨죠. 참 고마운 분이죠."\n\n"자, 이 배지를 패용해주세요. 용무가 끝나시면 직접 반납 부탁드립니다."\n\n다행히 안을 쓰지 않고도 허가를 얻을 수 있었다.
   źródło: AbEvents-tktRe.json :: dataList[id=1081501].successDesc[#0]
   limit: do 820 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "You can receive the pass permit here."\n\nAs instructed by the receptionist, {0} filled out the pass issuance form without question.\n\n"Please fill in the blanks here, and here as well."\n\n{0} carried out the task valiantly.\n\n"And for your specific visitation purposes, the pass fee is listed right here."\n\n"Uhh..."\n\n{0} look at us with consternation.\n\n"Buuut, the Time Lottery winner this time around donated their winnings to pay for civilians' pass permits. What a generous soul, that one."\n\n"Now, please wear this badge. Don't forget to return it once your task here is done."\n\nWe were able to obtain ourselves a pass without paying a single Ahn.
   PL: “Wnioski o przepustkę są tutaj.”\n\nZgodnie ze wskazówkami recepcjonisty Grzesznik {0} wypełnia wniosek leżący z boku.\n\n“Proszę jeszcze uzupełnić tu, tu i tu.”\n\nGrzesznik {0} uzupełnia wszystko jak gdyby nigdy nic.\n\n“W tym celu należy uiścić taką kwotę w ahn.”\n\n“Eee…”\n\nGrzesznik {0} zerka na nas skonsternowany.\n\n“Ale tak się składa, że ostatni zwycięzca Loterii Czasu przekazał darowiznę na przepustki dla obywateli w celach przejazdu. Cóż za wspaniałomyślna osoba.”\n\n“Proszę, oto plakietka. Po załatwieniu sprawy proszę ją osobiście zwrócić.”\n\nNa szczęście dostaliśmy przepustkę, nie wydając ani jednego ahn.
479. [Wydarzenie Anomalii [1081501] — wariant 1 — wynik — porażka] 허가를 받아 오기로 했지만, 이미 문이 닫혀있다.\n\n"시간은 안보다 중요하답니다. 다음에는 닫을 시간보다 일찍 방문해주세요."\n\n건성으로 흘려적은 듯한 팻말이 접수처 앞에 붙어있을 뿐이었다.
   źródło: AbEvents-tktRe.json :: dataList[id=1081501].failureDesc[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We decided to grab a pass, but the door was already shut.\n\n"Time is more precious than Ahn. Do arrive earlier than our closing hours next time."\n\nOnly the haphazardly scribbled and tacked on sign greeted us at the receptionist's desk.
   PL: Mieliśmy pójść po przepustkę, ale drzwi były już zamknięte.\n\n“Czas jest cenniejszy niż ahn. Następnym razem prosimy przyjść przed zamknięciem.”\n\nPrzed recepcją wisiała tylko ta niedbale nabazgrana tabliczka.

## Spotkanie z Anomalią [1081601]: Yurodiviye (AbEvents-tktRe)
- plik wydarzenia: `AbEvents-tktRe.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

480. [Wydarzenie Anomalii [1081601] — tytuł] 유로지비
   źródło: AbEvents-tktRe.json :: dataList[id=1081601].title
   limit: do 40 znaków
   EN: Yurodiviye
   PL: Jurodiwi
481. [Wydarzenie Anomalii [1081601] — pytanie / działanie] 어떤 수감자를 지정된 장소로 보낼 것인가?
   źródło: AbEvents-tktRe.json :: dataList[id=1081601].behaveDesc
   limit: do 120 znaków
   EN: Who will read the meetup directions?
   PL: Którego Grzesznika wysłać we wskazane miejsce?
482. [Wydarzenie Anomalii [1081601] — wariant 1 — wynik — sukces] 우리가 숨어 있는 동안, {0} 수감자가 암호 같은 포스터의 내용을 풀고서 지정된 장소로 나아갔다.\n\n잠시 후 {0} 수감자는 누군가와 잠시 대화를 하더니 기계 장치처럼 보이는 것을 받아들고 돌아왔다.
   źródło: AbEvents-tktRe.json :: dataList[id=1081601].successDesc[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: We remained in hiding while {0} sorted out the directions on the poster and made it to the meeting spot.\n\nSometime later, {0} conversed briefly with a stranger before returning to us with what appears to be a mechanical gear of sorts.
   PL: Kiedy się ukrywaliśmy, Grzesznik {0} rozszyfrował treść plakatu przypominającego szyfr i udał się we wskazane miejsce.\n\nPo chwili Grzesznik {0} krótko z kimś porozmawiał i wrócił z czymś, co wyglądało na mechaniczne urządzenie.
483. [Wydarzenie Anomalii [1081601] — wariant 1 — wynik — porażka] 우리가 숨어 있는 동안, {0} 수감자가 암호 같은 포스터의 내용을 풀고서 지정된 장소로 나아갔다.\n\n그러나...\n\n그 장소에는 아무도 나타나지 않았다.\n\n오히려 숨어있는 우리에게, 기묘한 스카프를 두른 자들이 나타났다.\n\n"분명 혼자서 움직이라고 적어두었을 텐데... T사의 개들이냐?"\n\n...싸움을 피할 수는 없을 것 같다.
   źródło: AbEvents-tktRe.json :: dataList[id=1081601].failureDesc[#0]
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: We remained in hiding while {0} sorted out the directions on the poster and made it to the meeting spot.\n\nBut...\n\n... no one came to meet {0}.\n\nThat's when we sensed a group of scarved people approaching from behind us.\n\n"I'm quite certain we asked any hopefuls to come alone... what are you lot, hounds of T Corp.?"\n\n... Looks like a fight is inevitable.
   PL: Kiedy się ukrywaliśmy, Grzesznik {0} rozszyfrował treść plakatu przypominającego szyfr i udał się we wskazane miejsce.\n\nAle…\n\nNikt się tam nie zjawił.\n\nZamiast tego to do nas, w kryjówce, przyszli ludzie w dziwnych szalikach.\n\n“Przecież wyraźnie napisaliśmy, że trzeba przyjść samemu… Psy T Corp.?”\n\n…Chyba nie unikniemy walki.

## Spotkanie z Anomalią [1081701]: Yurodiviye (AbEvents-tktRe)
- plik wydarzenia: `AbEvents-tktRe.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

484. [Wydarzenie Anomalii [1081701] — tytuł] 유로지비
   źródło: AbEvents-tktRe.json :: dataList[id=1081701].title
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
485. [Wydarzenie Anomalii [1081701] — pytanie / działanie] 어떤 수감자가 합류하는 척 할까?
   źródło: AbEvents-tktRe.json :: dataList[id=1081701].behaveDesc
   limit: do 120 znaków
   EN: Who will pretend to join them?
   PL: Który Grzesznik uda, że się przyłącza?
486. [Wydarzenie Anomalii [1081701] — wariant 1 — wynik — sukces] {0} 수감자가 내게 신호를 보내듯 고개를 끄덕거린 뒤, 앞으로 나아갔다.\n\n"현명한 선택이야! 금방 네 뇌를 적출해서 우리와 함께 할 수 있도록 하지."\n\n"지금은 상황이 급박하네. 우선은 이것을 제공해 줄테니..."\n\n{0} 수감자는 그들이 건네는 것을 잡자 마자, 뒤도 보지 않고 우리를 향해 터벅터벅 걸어온다.\n\n"...어?"\n\n"마, 말을 끝까지 들어야 한다네! 자네는..."\n\n"바보 같은 것들아! 모르겠어? 우린 속았다고!"\n\n우리는 아랑곳 하지 않고, 원래 가야할 곳으로 나아갔다.
   źródło: AbEvents-tktRe.json :: dataList[id=1081701].successDesc[#0]
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} signals me with a nod before walking forward.\n\n"A very wise decision! Let us remove your brain and bring you into our fold."\n\n"Now, while we do not have the luxury of time, take this, and—"\n\n{0} snatches the thing in their hands and begins striding back toward the rest of us.\n\n"... Huh?"\n\n"Y-you must let us finish! You're..."\n\n"What are you all, daft?! We've been tricked!"\n\nWe forged onward, ignoring the sounds coming from behind us.
   PL: Grzesznik {0} kiwa do mnie głową, jakby dawał znak, i wychodzi naprzód.\n\n“Mądry wybór! Zaraz wyjmiemy ci mózg i będziesz mógł być z nami.”\n\n“W tej chwili sytuacja jest napięta. Na razie dostaniesz to…”\n\nLedwie Grzesznik {0} chwyta to, co mu podają, rusza ciężkim krokiem prosto do nas, nie oglądając się za siebie.\n\n“…Hę?”\n\n“M-musisz wysłuchać do końca! Ty…”\n\n“Wy głupki! Nie rozumiecie? Nabrali nas!”\n\nNie zważając na nic, ruszyliśmy tam, dokąd mieliśmy iść.
487. [Wydarzenie Anomalii [1081701] — wariant 1 — wynik — porażka] {0} 수감자가 내게 신호를 보내듯 고개를 끄덕거린 뒤, 앞으로 나아갔다.\n\n그 때, 아까 들려왔던 것과 다른 목소리들이 들려왔다.\n\n"잠깐, 저것들을 어떻게 믿지?"\n\n"그냥 무시하고 지나가자고! 애초에 검증되지 않은 자는..."\n\n"미안하다. 아직 우리끼리도 합의되지 않았는데 제안 해버렸군. 방금 까지의 이야기는 전부 잊어라."\n\n{0} 수감자는 억울하다는 듯 말을 몇 마디 더 얹었지만...\n\n"잊지 않는다면, 너희의 시간을 가져가야할지도 모르니까."\n\n그 자는 마음을 바꿀 생각이 없는지, 그대로 우리를 스쳐 지나갔다.
   źródło: AbEvents-tktRe.json :: dataList[id=1081701].failureDesc[#0]
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} signals me with a nod before walking forward.\n\nA different set of voices began to echo.\n\n"Hold on, how do we trust them?"\n\n"Let's just move on! We're not just letting any sod join us willy-nilly..."\n\n"I'm sorry; forget we ever had this conversation. It seems that our offer was made in haste, without a proper agreement made even amongst us."\n\n{0} contines to argue their case, but...\n\n"If you won't forget us... we may have to take your time."\n\nThey seem quite determined to leave us; they walk past us without hesitation.
   PL: Grzesznik {0} kiwa do mnie głową, jakby dawał znak, i wychodzi naprzód.\n\nWtedy rozległy się inne głosy niż przedtem.\n\n“Chwila, jak możemy im ufać?”\n\n“Zignorujmy ich i chodźmy! Ktoś niesprawdzony z założenia…”\n\n“Przepraszam. Złożyliśmy propozycję, choć sami jeszcze się nie porozumieliśmy. Zapomnijcie o wszystkim, co właśnie mówiliśmy.”\n\nGrzesznik {0} z żalem dorzuca jeszcze kilka słów, ale…\n\n“Bo jeśli nie zapomnicie, być może będziemy musieli zabrać wam czas.”\n\nNajwyraźniej nie zamierzał zmieniać zdania; minął nas i poszedł dalej.

## Spotkanie z Anomalią [97112101]: The Exemplar Fixer (AbEvents-walpu10)
- plik wydarzenia: `AbEvents-walpu10.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

488. [Wydarzenie Anomalii [97112101] — tytuł] 해결사의 본보기
   źródło: AbEvents-walpu10.json :: dataList[id=97112101].title
   limit: do 40 znaków
   EN: The Exemplar Fixer
   PL: Wzorzec Fiksera
489. [Wydarzenie Anomalii [97112101] — opis wydarzenia] “여기, 여기 좀 보세요.”\n“‘포인트 3, 코트 깃을 올리면 상대에게 위압감을 줄 수 있다.’”\n\n코트를 입은 해결사가 잡지에 실린 인터뷰 글귀를 손으로 훑으며 말했다.\n\n“저는 이대로 해봤는데...”\n\n“어때요. 위압감이 좀 느껴지나요?”\n\n...이걸 누가 어디서부터 얘기해줘야 할까.
   źródło: AbEvents-walpu10.json :: dataList[id=97112101].eventDesc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Hey, hey. Look at this part over here."\n"Point #3: Popping your collar will have an intimidating effect on your opponent."\n\nThe Fixer in the ill-fitting coat explained, tracing a line from the interview in the magazine with his fingertip.\n\n"So I followed the advice right here... just like this."\n\n"How's that? Feeling intimidated?"\n\n... Where should we even begin? More importantly, who's going to tell him?
   PL: “Tu, proszę tu spojrzeć.”\n“‘Punkt 3: postawiony kołnierz płaszcza budzi u przeciwnika respekt’.”\n\nFikser w płaszczu przesunął palcem po linijce wywiadu wydrukowanego w czasopiśmie.\n\n“Zrobiłem dokładnie tak…”\n\n“No i jak? Czujecie respekt?”\n\n…Kto mu to powie i od czego w ogóle zacząć?
490. [Wydarzenie Anomalii [97112101] — pytanie / działanie] 본받을 만한 점을 짚어줄 수감자는?
   źródło: AbEvents-walpu10.json :: dataList[id=97112101].behaveDesc
   limit: do 120 znaków
   EN: Who's going to tell him?
   PL: Który Grzesznik wskaże, co warto naśladować?
491. [Wydarzenie Anomalii [97112101] — wariant 1 — wynik — sukces] “그, 좀 더 위쪽을 보자면...”\n\n{0} 수감자는 인터뷰 구석의 한 구절을 짚었다.\n\n‘훌륭한 해결사가 반드시 지켜야할 두 개의 수칙.’\n\n‘첫째, 절대 남을 따라하지 마라.’\n\n‘둘째, 어떤 상황에서도 첫번째 수칙을 지켜라.’\n\n“.......”\n\n“...봐봐. 결국 중요한 건 오리지널리티라니까?”\n\n“하긴... 그 사람처럼 되고 싶은거지, 그 사람이 되려는 건 아니니까요...”\n\n코트를 입은 해결사는 글귀를 한참 바라보더니, 치렁치렁하던 코트 소매를 팔길이에 맞게 접어 올렸다.\n\n“감사해요. 제일 중요한 걸 잊고 있었던 것 같아요...”\n\n두 해결사는 한결 홀가분해진 표정으로 길을 떠났다.\n\n“앗, 이건 챙겨가야...”\n\n얼마나 꼼꼼히 읽었는지 밑줄에 형광펜 칠까지 되어있는 잡지였지만, 그에게는 더이상 필요 없어 보였다.
   źródło: AbEvents-walpu10.json :: dataList[id=97112101].successDesc[#0]
   limit: do 1060 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Uh, but here, it says..."\n\n{0} pointed out another phrase from the interview.\n\n"Two rules all excellent Fixers must abide by:"\n\n"First, don't be a copycat."\n\n"Second, follow the first rule no matter what."\n\n"......."\n\n"... Look, it's all about being original, see?"\n\n"I guess you have a point... I want to be <i>like</i> him, not actually be the same person..."\n\nThe Fixer in the ill-fitting coat gravely contemplated the two rules for a moment, then rolled up the sleeves of the oversized coat.\n\n"Thanks. It seems that I've been neglecting what's really important all along."\n\nThe two Fixers walked away, smiling like a weight had been lifted from their shoulders.\n\n"Wait, you forgot the mag—"\n\nThe magazine was well-worn with pages upon pages of underlined and highlighted phrases, but it seemed that the young Fixer no longer had any need for it.
   PL: “No, a jak spojrzeć trochę wyżej…”\n\nGrzesznik {0} wskazuje zdanie w rogu wywiadu.\n\n‘Dwie zasady, których dobry Fikser musi przestrzegać.’\n\n‘Po pierwsze: nigdy nikogo nie naśladuj.’\n\n‘Po drugie: w każdej sytuacji przestrzegaj zasady pierwszej.’\n\n“…”\n\n“…No widzisz. Koniec końców liczy się oryginalność.”\n\n“W sumie… chcę być jak on, a nie być nim…”\n\nFikser w płaszczu długo wpatrywał się w te słowa, po czym podwinął zwisające rękawy do długości ramion.\n\n“Dziękuję. Chyba zapomniałem o tym, co najważniejsze…”\n\nObaj Fikserzy ruszyli w drogę z wyraźnie lżejszymi minami.\n\n“Ach, to trzeba zabrać…”\n\nCzasopismo było czytane tak uważnie, że podkreślenia pokrywał jeszcze zakreślacz, ale jemu najwyraźniej nie było już potrzebne.
492. [Wydarzenie Anomalii [97112101] — wariant 1 — wynik — porażka] {0} 수감자가 사진을 한참 들여다보다 입을 열었다.\n\n“우선 코트 깃을 조금 더 올리고...”\n\n“이렇게요?”\n\n“애매한데? 소매를 좀 접어야하나...”\n\n“이것 때문 아니야? 봐봐. 무기를 오른손에 들었잖아.”\n\n“하지만 전 왼손잡이인걸요...”\n\n“음! 두 손을 다 써보기 위해 연습해보는 것은 어떤가?”\n\n모두가 머리를 맞대고 한참을 고민했지만 결국 다시 처음 모양새로 돌아왔다.\n\n“뭔가... 이야기가 자꾸 산으로 가네요. 제가 혼자 고민해볼게요. 도와주셔서 감사합니다.”\n\n“하여간 저 친구 고집은 알아줘야 해... 이런, 귀한 시간을 뺏어 미안하군.”\n\n...코트를 입은 해결사는 걸어가는 와중에도 잡지에서 눈을 떼지 못했다.
   źródło: AbEvents-walpu10.json :: dataList[id=97112101].failureDesc[#0]
   limit: do 1170 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} stared at the photo for a long, long time, then began.\n\n"First, pop your collar some more..."\n\n"Like this?"\n\n"Ehh, I ain't seein' the vision. Maybe try rollin' up those sleeves."\n\n"Are ya sure that's the problem here? Look, he's holding the weapon in his right hand."\n\n"But I'm left-handed."\n\n"Hm! Then I daresay 'tis an opportunity most wonderful to cultivate thy skill in the field of ambidextrousness!"\n\nThe young Fixer and the Sinners all came together to contemplate what to do, but no matter which direction we tackled it from, the discussion seemed to return to square one.\n\n"So... I appreciate you trying to help, I really do, but... this really isn't working out, guys. I'll just try to figure it out on my own. Thanks for trying."\n\n"Stubborn bastard, isn't he? ... Ah, I'm sorry. I've wasted your time for nothing."\n\n... The Fixer in the ill-fitting coat walked away, his face buried in that magazine all the way.
   PL: Grzesznik {0} długo przygląda się zdjęciu, aż w końcu się odzywa.\n\n“Najpierw postaw kołnierz trochę wyżej…”\n\n“Tak?”\n\n“Coś nie tak… Może podwinąć rękawy…”\n\n“A może chodzi o to? Patrz, on trzyma broń w prawej ręce.”\n\n“Ale ja jestem leworęczny…”\n\n“Hm! A gdybyś tak ćwiczył władanie obiema rękami?”\n\nWszyscy długo łamali sobie nad tym głowy, ale w końcu wrócili do punktu wyjścia.\n\n“Jakoś… ta rozmowa idzie w złą stronę. Sam to przemyślę. Dzięki za pomoc.”\n\n“Uparty z niego gość, trzeba przyznać… Ech, przepraszam, że zabraliśmy wam cenny czas.”\n\n…Fikser w płaszczu nawet idąc, nie mógł oderwać wzroku od czasopisma.

## Spotkanie z Anomalią [97112201]: Dawn Office (AbEvents-walpu10)
- plik wydarzenia: `AbEvents-walpu10.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

493. [Wydarzenie Anomalii [97112201] — tytuł] 새벽 사무소
   źródło: AbEvents-walpu10.json :: dataList[id=97112201].title
   limit: do 40 znaków
   EN: Dawn Office
   PL: Biuro Jutrzenka
494. [Wydarzenie Anomalii [97112201] — opis wydarzenia] 멋대로 들어와서 차까지 대접받으려니 자리가 여간 불편한게 아니다.\n우리 머릿수가 좀 적은 것도 아니고...\n조심스럽게 우리가 마실 것은 직접 끓여보겠다며 제안해보았다.\n\n“직접 끓여보고 싶으시다고요?”\n\n안경을 쓴 해결사는 주전자와 우리를 번갈아 보더니,\n\n“어려운 건 아닙니다만... 네, 뭐... 한번 해보시죠.”\n\n옆으로 살짝 비켜서 자리를 내주었다.
   źródło: AbEvents-walpu10.json :: dataList[id=97112201].eventDesc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There was no way we could be comfortable sitting around and sipping from teacups when we'd just barged into this guy's office without an explanation.\nBesides, there were about a dozen of us, and the teapot was nowhere near large enough to hold enough tea for so many guests.\nWe gingerly suggested brewing our own batch of ssanghwa-cha.\n\n"You want to brew your own batch...?"\n\nThe glasses-wearing Fixer looked back and forth between us and the teapot, then...\n\n"I don't really mind doing it myself, but... sure. Give it a try."\n\n... moved to the side, gesturing us toward the pot.
   PL: Głupio tak wpaść bez zaproszenia i jeszcze dać się częstować herbatą.\nA jest nas przecież niemało…\nOstrożnie zaproponowałem, że sami zaparzymy sobie coś do picia.\n\n“Chcecie sami zaparzyć?”\n\nFikser w okularach popatrzył to na czajnik, to na nas,\n\n“To nic trudnego… No cóż… Proszę spróbować.”\n\npo czym odsunął się lekko i zrobił nam miejsce.
495. [Wydarzenie Anomalii [97112201] — pytanie / działanie] 어떤 수감자가 쌍화차를 끓여볼까?
   źródło: AbEvents-walpu10.json :: dataList[id=97112201].behaveDesc
   limit: do 120 znaków
   EN: Who will try brewing a cup of ssanghwa-cha?
   PL: Który Grzesznik spróbuje zaparzyć ziołową herbatę?
496. [Wydarzenie Anomalii [97112201] — wariant 1 — wynik — sukces] 우리는 그가 알려준 순서대로 재료를 넣었다.\n머지않아 물이 끓기 시작하자, 약불로 내려 뭉근하게 달여냈다.\n그러는 동안 그가 몇 번씩 입을 달싹거렸지만, 이내 조용히 우리가 하는 모습을 지켜보았다.\n\n마침내 완성된 쌍화차에 노른자 한 알을 조심스럽게 띄워 마무리했다.\n\n“오호... 모양새는 꽤 그럴듯하군.”\n\n완성된 쌍화차를 한 모금 마신 노인이 부드러운 미소를 지으며 고개를 끄덕였다.\n\n“자네, 오늘 처음 끓여본 게 맞나? 허허.”\n\n안경을 쓴 해결사의 표정이 조금 굳어진 것 같았다.\n\n“...남은 재료를 나눠드릴게요. 비율도 적어둘 테니, 나중에 직접 끓여보시죠.”\n\n정성껏 포장된 꾸러미 안에는 재료의 양, 불을 줄일 타이밍, 잔에 따를 때 방법까지 꼼꼼히 적힌 메모와 말끔하게 손질된 재료가 함께 들어있었다.
   źródło: AbEvents-walpu10.json :: dataList[id=97112201].successDesc[#0]
   limit: do 1450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We added the ingredients in the order explained to us by the young Fixer.\nWhen the water came to a rolling boil, we reduced the heat, letting the ingredients simmer gently.\nOur impromptu tea instructor opened his mouth a few times as if to interject, but he eventually settled into quiet observation.\n\nWith the batch of ssanghwa-cha completed, we poured it into a cup and carefully placed a bright yellow egg yolk on top.\n\n"Ohh... I must say, this does look the part."\n\nAfter that brief compliment, the old man took a sip of our ssanghwa-cha... and nodded, his lips drawn into a kindly smile.\n\n"Are you sure this is the first batch you've ever brewed? Haha."\n\nPerhaps it was a trick of the light, but I think I saw the slightest hint of a frown on the glasses-wearing Fixer.\n\n"... Why don't you take some of our leftover ingredients with you? I'll give you a note with the mixing ratio on it, so try making some at home."\n\nHe handed us a meticulously packaged bag, complete with expertly prepared ingredients and detailed instructions on every step of the brewing process, from the mixing ratio and heat controls, all the way down to pouring it into a cup.
   PL: Dodawaliśmy składniki w kolejności, którą nam podał.\nGdy woda się zagotowała, zmniejszyliśmy ogień i pozwoliliśmy jej powoli się parzyć.\nPrzez ten czas kilka razy otwierał usta, jakby chciał coś wtrącić, ale w końcu w milczeniu patrzył, co robimy.\n\nNa koniec ostrożnie położyliśmy na gotowej herbacie jedno żółtko.\n\n“Oho… Wygląda całkiem jak należy.”\n\nStaruszek upił łyk gotowej herbaty, łagodnie się uśmiechnął i pokiwał głową.\n\n“Na pewno parzyliście ją dziś pierwszy raz? Ho, ho.”\n\nTwarz Fiksera w okularach jakby lekko stężała.\n\n“…Dam wam resztę składników. Zapiszę też proporcje, to zaparzycie sobie kiedyś sami.”\n\nW starannie zapakowanym zawiniątku były porządnie przygotowane składniki i notatka, w której skrupulatnie spisano ilości, moment zmniejszenia ognia, a nawet sposób nalewania do filiżanki.
497. [Wydarzenie Anomalii [97112201] — wariant 1 — wynik — porażka] 잠깐 한눈을 판 사이, 주전자에서 매캐한 냄새가 올라왔다.\n\n“아, 불부터 줄여주세요!”\n\n서둘러 약불로 줄였지만, 사무소 안은 어느새 탄내로 가득찼다.\n\n“어우, 이놈의 지긋지긋한 쌍화... 뭐야 이건. 사무소에 불이라도 난거야?”\n\n그 사이 커다란 가방을 메고 들어온 또 다른 해결사가 창문을 열고 환기를 시켰다.\n\n“허허허. 괜히 일만 더 벌이지 말고. 편히 손님 대접 받으시게.”\n\n노인은 괘념치 않는다는 듯 우리에게 앉기를 권했다.\n정말 괘념치 않은 지는 모르겠지만...\n\n잠시 뒤, 우리 앞에 새 잔이 놓였다.\n이번에는 그가 직접 끓인 쌍화차였다.
   źródło: AbEvents-walpu10.json :: dataList[id=97112201].failureDesc[#0]
   limit: do 1050 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We only looked away for a few seconds, but a few seconds was all it needed for an acrid smell of something burning to rise from the teapot.\n\n"Ahh, you've got to reduce the heat!"\n\nDespite our mad scramble to lower the heat, the Office was already filled with an unpleasant, burning stench.\n\n"Eugh, I'm sick of this smell of ssanghwa— What the hell? Did something catch fire?"\n\nA Fixer carrying a large trunk on her back walked into the Office and opened the windows to get the smell out.\n\n"Ha ha ha. Why don't you all stop while you're ahead and let us treat you as guests?"\n\nThe old man gestured for us to sit, seemingly unconcerned about the mess we'd brought upon his office.\n... Though we'll never know if he truly was unconcerned...\n\nA little while later, a fresh cup of tea was set before us. The old man had brewed it himself.
   PL: Wystarczyła chwila nieuwagi, a z czajnika buchnął gryzący swąd.\n\n“Ach, proszę najpierw zmniejszyć ogień!”\n\nPospiesznie skręciliśmy ogień, ale biuro i tak wypełnił zapach spalenizny.\n\n“Uch, ta przeklęta ziołowa… Co jest? W biurze się pali, czy co?”\n\nW tym czasie weszła kolejna Fikserka z wielką torbą na plecach i otworzyła okno, żeby przewietrzyć.\n\n“Ho, ho, ho. Nie róbcie sobie niepotrzebnie kłopotu. Dajcie się po prostu ugościć.”\n\nStaruszek, jakby nic się nie stało, poprosił, żebyśmy usiedli.\nCzy naprawdę nic sobie z tego nie robił, tego nie wiem…\n\nChwilę później postawiono przed nami nowe filiżanki.\nTym razem z herbatą, którą zaparzył on sam.

## Spotkanie z Anomalią [97112301]: The Knight of Despair (AbEvents-walpu10)
- plik wydarzenia: `AbEvents-walpu10.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

498. [Wydarzenie Anomalii [97112301] — tytuł] 절망의 기사
   źródło: AbEvents-walpu10.json :: dataList[id=97112301].title
   limit: do 40 znaków
   EN: The Knight of Despair
   PL: Rycerz Rozpaczy
499. [Wydarzenie Anomalii [97112301] — opis wydarzenia] 기사가 손을 내밀자, 차가운 손길 너머 감당할 수 없는 슬픔이 파도처럼 다가온다.
   źródło: AbEvents-walpu10.json :: dataList[id=97112301].eventDesc
   limit: do 130 znaków
   EN: The knight extends a hand. Beneath the chill of her touch comes a wave of sorrow too great to bear.
   PL: Gdy rycerka wyciąga dłoń, poza chłodem jej dotyku napływa falą smutek nie do udźwignięcia.
500. [Wydarzenie Anomalii [97112301] — pytanie / działanie] 기사의 가호를 받을 수감자는?
   źródło: AbEvents-walpu10.json :: dataList[id=97112301].behaveDesc
   limit: do 120 znaków
   EN: Which Sinner should receive the knight's blessing?
   PL: Który Grzesznik przyjmie błogosławieństwo rycerki?
501. [Wydarzenie Anomalii [97112301] — wariant 1 — wynik — sukces] 서서히 밀려드는 슬픔이 {0} 수감자를 덮쳤다.\n기사의 손이 닿았던 자리에는 깊은 한기가 서려있었다.\n이것이 긍지로 남을지 절망을 남길 지는 아직 알 수 없을 것 같다.
   źródło: AbEvents-walpu10.json :: dataList[id=97112301].successDesc[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: A wave of sorrow slowly washes over {0}.\nA deep chill lingers where the knight's hand touched them.\nWhether this will leave them with pride or despair remains to be seen.
   PL: Powoli napływający smutek zalewa Grzesznika {0}.\nW miejscu, którego dotknęła dłoń rycerki, osiadł głęboki chłód.\nCzy zostanie po nim duma, czy rozpacz, tego jeszcze nie wiadomo.
502. [Wydarzenie Anomalii [97112301] — wariant 1 — wynik — porażka] “차라리... 아무것도 남지 않았더라면...”\n살을 에는 한기가 {0} 수감자의 살갗을 타고 올라온다.\n이윽고 한기는 검은 슬픔이 되어 마음을 뒤덮었다.
   źródło: AbEvents-walpu10.json :: dataList[id=97112301].failureDesc[#0]
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "If only... nothing had been left behind..."\nA biting cold creeps across {0}'s skin.\nBefore long, it becomes a dark sorrow and engulfs their heart.
   PL: “Gdyby tylko… nic nie zostało…”\nPrzenikliwy chłód pełznie po skórze Grzesznika {0}.\nWkrótce staje się czarnym smutkiem i zalewa serce.

## Spotkanie z Anomalią [836601]: 836601 (AbEvents-walpu4)
- plik wydarzenia: `AbEvents-walpu4.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

503. [Wydarzenie Anomalii [836601] — opis wydarzenia] 다시 교육팀 복도에 도착했다.\n\n자색 정오의 충격파를 견디기 위해서는 직무 교육 안내서에 적혀있는 물리 간섭 보호장이 필요하다.\n\n교육팀 세피라, 호드의 말을 떠올리며 복도에 모여있자, 이전과 똑같이 어디선가 탄환이 날아왔다.\n\n그것을 맞은 수감자들에게 붉은 역장이 아른거린다.\n\n’일정표를 살펴보면, 다음 정오까지 여유가 있네요.’\n\n로비에 들어가기 전, 잠시 복도를 살피던 중 수감자 한 명이 벽면에 붙은 긴급 대응 매뉴얼을 발견했다.\n\n그곳에는 복도의 콘솔을 통해 안전팀과 연결된 재생로 시스템을 활성화하는 방법이 적혀있다.\n\n’이거 해볼만 한 것 같아요.’\n\n서두르면 정오가 오기 전에 재생로를 작동시킬 수 있을지도 모른다.
   źródło: AbEvents-walpu4.json :: dataList[id=836601].eventDesc
   limit: do 1100 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We returned to the Training Team hallways again.\n\nAccording to the Work Education manual, we're going to need the Physical Intervention Shield to survive the Noon of Violet's shockwave.\n\nWe stood huddled together at the hallway, remembering what Hod, the Sephirah of the Training Team told us. It wasn't long before the same bullets from earlier struck us.\n\nRed barriers began to form around the Sinners who were struck by the bullets.\n\n'Let's see... According to the schedule, we have some time until the next Noon arrives.'\n\nOne of the Sinners noticed an Emergency Response manual posted on the hallway walls.\n\nOn it were instructions on how to use a console installed in the hallways to activate the Regenerator systems connected to the Safety Team.\n\n'This seems like it'd be worth a try.'\n\nIf we hurry, we might be able to activate the Regenerator before the Noon arrives.
   PL: Znów dotarliśmy do korytarza Zespołu Szkoleniowego.\n\nŻeby przetrwać falę uderzeniową Fioletowego Południa, potrzebujemy Osłony przed Ingerencją Fizyczną, opisanej w podręczniku szkolenia zawodowego.\n\nGdy zebraliśmy się w korytarzu, pamiętając słowa Hod, Sephirah Zespołu Szkoleniowego, znikąd, tak jak poprzednio, nadleciały pociski.\n\nWokół trafionych Grzeszników zamigotało czerwone pole siłowe.\n\n“Według harmonogramu mamy jeszcze trochę czasu do następnego Południa.”\n\nZanim weszliśmy do holu, jeden z Grzeszników, rozglądając się po korytarzu, wypatrzył na ścianie instrukcję postępowania w sytuacjach awaryjnych.\n\nOpisano w niej, jak przez konsolę w korytarzu uruchomić system regeneratorów połączony z Zespołem Bezpieczeństwa.\n\n“Chyba warto spróbować.”\n\nJeśli się pospieszymy, może zdążymy uruchomić regenerator przed nadejściem Południa.
504. [Wydarzenie Anomalii [836601] — pytanie / działanie] 어떤 수감자가 재생로를 작동시킬할까?
   źródło: AbEvents-walpu4.json :: dataList[id=836601].behaveDesc
   limit: do 120 znaków
   EN: Who will activate the Regenerator?
   PL: Który Grzesznik uruchomi regenerator?
505. [Wydarzenie Anomalii [836601] — wariant 1 — wynik — sukces] 매뉴얼을 열심히 읽던 {0} 수감자의 표정이 밝아졌다.\n\n얼마 지나지 않아, 재생로 판별식이 수정되었다는 안내음과 함께 재생로의 기능 대부분이 복구되었다.
   źródło: AbEvents-walpu4.json :: dataList[id=836601].successDesc[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0}'s face lights up as they read the manual.\n\nSoon, an announcement lets us know that the Regenerator Distinguisher has been modified, reactivating most functionalities of the Regenerator.
   PL: Grzesznik {0} pilnie studiuje instrukcję, aż w końcu się rozpromienia.\n\nWkrótce komunikat oznajmia, że zmodyfikowano algorytm rozpoznawania regeneratora, i większość jego funkcji wraca do działania.
506. [Wydarzenie Anomalii [836601] — wariant 1 — wynik — porażka] 매뉴얼을 열심히 읽던 {0} 수감자의 표정이 조금 어둡다.\n\n잘 해결되지 않는지 꽤 긴 시간을 붙잡고 있던 끝에…\n\n{0} 수감자가 기본적인 재생로의 기능을 활성화하는 것에 성공했다.\n\n다음 시련까지 시간이 얼마 남지 않았다.\n\n더 이상 콘솔과 씨름할 여유는 없을 것 같아, 수감자들과 함께 로비로 들어갔다.
   źródło: AbEvents-walpu4.json :: dataList[id=836601].failureDesc[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0}'s face grows darker as they read and reread the manual.\n\nThey must've hit a wall; they kept squinting at the paper for a while...\n\n... and eventually, {0} managed to reactivate the basic functionalities of the Regenerator.\n\nThere isn't much time until the next Ordeal.\n\nThere isn't any more time for us to struggle with this console. We hurried back to the lobby.
   PL: Grzesznik {0} pilnie studiuje instrukcję, ale minę ma nietęgą.\n\nCoś najwyraźniej nie wychodzi. Ślęczy nad tym dość długo, aż w końcu…\n\nGrzesznikowi {0} udaje się uruchomić podstawowe funkcje regeneratora.\n\nDo następnej Próby zostało niewiele czasu.\n\nNie mamy już chwili na mocowanie się z konsolą, więc razem z Grzesznikami wchodzę do holu.
507. [Dziennik wyniku [836601_succeed_1] — tekst] 물리 간섭 보호장 기능 활성화
   źródło: AbEventsResultLog_walpu4.json :: dataList[id=836601_succeed_1].content
   limit: do 120 znaków
   EN: Physical Intervention Shield Activated
   PL: Osłona przed Ingerencją Fizyczną aktywna
508. [Dziennik wyniku [836601_failed_1] — tekst] 물리 간섭 보호장 기능 활성화
   źródło: AbEventsResultLog_walpu4.json :: dataList[id=836601_failed_1].content
   (powtórzenie elementu 507 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [97103201]: 97103201 (AbEvents-walpu4)
- plik wydarzenia: `AbEvents-walpu4.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

509. [Wydarzenie Anomalii [97103201] — pytanie / działanie] 누구에게 발전기를 확인시킬까?
   źródło: AbEvents-walpu4.json :: dataList[id=97103201].behaveDesc
   limit: do 120 znaków
   EN: Who will examine the Generator?
   PL: Kogo poprosić o sprawdzenie generatora?
510. [Wydarzenie Anomalii [97103201] — wariant 1 — wynik — sukces] 거미줄을 응시하니 사이사이 거미들이 보인다.\n\n거미줄만이 아니다.\n\n바닥을 가득 채운 어둠이 붉은 눈을 빛내며 바글거리는 것이 보인다.\n\n애써 고개를 돌린 [{0}] 수감자가 스파크가 튀는 발전기를 살피던 중, 고장난 부품을 어렵지 않게 발견했다.\n\n부품을 조심스럽게 빼내었다.\n\n그러자 모든 연결이 끊긴 듯, 스파크가 멎고 격리실 문이 순식간에 닫혔다.\n\n그 순간 거미 몇마리가 [{0}] 수감자에게 달라붙었다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103201].successDesc[#0]
   limit: do 710 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Looking through the webs reveals... small spiders crawling within.\n\nAnd that they were no mere spiderweb.\n\nThe darkness that devoured the floor lights up, red eyes glowing and teeming.\n\n[{0}] manages to tear their eyes away from the red eyes and begin observing the fizzling generator. Thankfully, it doesn't take much time before a malfunctioning part is identified.\n\n[{0}] carefully removes the malfunctioning part...\n\n... and all of a sudden, the generator stops fizzling, and the door of the containment unit slams shut.\n\nSpiders begin crawling onto [{0}].
   PL: Gdy wpatruję się w pajęczyny, dostrzegam między nimi pająki.\n\nI nie tylko w pajęczynach.\n\nCiemność zalegająca całą podłogę roi się i błyska czerwonymi oczami.\n\nGrzesznik [{0}] z trudem odwraca od niej wzrok, ogląda iskrzący generator i bez większego trudu znajduje uszkodzoną część.\n\nOstrożnie ją wyjmuje.\n\nWszystkie połączenia jakby się urywają: iskrzenie ustaje, a drzwi izolatki w mgnieniu oka się zatrzaskują.\n\nW tej samej chwili kilka pająków przywiera do Grzesznika [{0}].
511. [Wydarzenie Anomalii [97103201] — wariant 1 — wynik — porażka] 거미줄을 응시하니 사이사이 거미들이 보인다.\n\n거미줄만이 아니다.\n\n바닥을 가득 채운 어둠이 붉은 눈을 빛내며 바글거리는 것이 보인다.\n\n애써 고개를 돌린 [{0}] 수감자가 스파크가 튀는 발전기를 살피던 중, 고장난 부품을 어렵지 않게 발견했다.\n\n부품을 단번에 빼내자, 굉음이 격리실을 울렸다.\n\n그러자 놀란 거미 몇 마리가 수감자들을 물어뜯으며 달려들었다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103201].failureDesc[#0]
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Looking through the webs reveals... small spiders crawling within.\n\nAnd that they were no mere spiderweb.\n\nThe darkness that devoured the floor lights up, red eyes glowing and teeming.\n\n[{0}] manages to tear their eyes away from the red eyes and begin observing the fizzling generator. Thankfully, it doesn't take much time before a malfunctioning part is identified.\n\n[{0}] yanks out the malfunctioning part, and the containment unit echoes with a heavy, resounding noise.\n\nA few spiders, spooked by the noise, lunge and bite at the Sinners.
   PL: Gdy wpatruję się w pajęczyny, dostrzegam między nimi pająki.\n\nI nie tylko w pajęczynach.\n\nCiemność zalegająca całą podłogę roi się i błyska czerwonymi oczami.\n\nGrzesznik [{0}] z trudem odwraca od niej wzrok, ogląda iskrzący generator i bez większego trudu znajduje uszkodzoną część.\n\nWyrywa ją jednym szarpnięciem i izolatkę wypełnia ogłuszający huk.\n\nSpłoszone pająki rzucają się na Grzeszników i zaczynają gryźć.

## Spotkanie z Anomalią [97103301]: 97103301 (AbEvents-walpu4)
- plik wydarzenia: `AbEvents-walpu4.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

512. [Wydarzenie Anomalii [97103301] — pytanie / działanie] 어떤 수감자에게 재빠르게 물건들을 챙기라 말할까?
   źródło: AbEvents-walpu4.json :: dataList[id=97103301].behaveDesc
   limit: do 120 znaków
   EN: Who will collect the items?
   PL: Komu kazać szybko zabrać rzeczy?
513. [Wydarzenie Anomalii [97103301] — wariant 1 — wynik — sukces] '정체를 알 수 없는 가스는 위험하다! 엔케팔린만 담아서 나가는 것이 낫겠군.'\n\n'흥, 아무것도 모르는 소리.'\n\n수감자들은 이내 파벌이 나뉘듯 두갈래로 갈라져 논쟁을 벌이기 시작했다.\n\n논쟁이 길어지자 [{0}] 수감자가 엔케팔린과 가스를 모두 챙겼다.\n\n'…진작 이럴 걸 그랬네요.'\n\n너무 오랜 시간을 방에서 보낸 탓일까.\n\n복도로 나가니, 지나왔던 통로에서 커다란 무언가 몰려온다.\n\n우리는 재빠르게 반대 방향으로 달려갔다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103301].successDesc[#0]
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: 'It is a terrible strategy to mess with gas you don't know the effects of! I say that we leave the gas and take only the Enkephalin.'\n\n'Hmph, you don't know what you're blathering about.'\n\nThe Sinners soon split into two parties and begin arguing with one another.\n\nWhen the argument began to turn into an extended debate, [{0}] picked up both the Enkephalin and the gas canister.\n\n'I should've just done that from the get-go instead of letting you guys waste time at loggerheads.'\n\nWe must've wasted too much time in there.\n\nUpon exiting the corridor, we're greeted by a giant something rushing in our direction from where we were earlier.\n\nWe quickly ran the other way.
   PL: “Gaz nieznanego pochodzenia jest niebezpieczny! Lepiej zabrać samą Enkefalinę i wyjść.”\n\n“Hmf, gadanie kogoś, kto nie ma o niczym pojęcia.”\n\nGrzesznicy szybko podzielili się na dwa obozy i zaczęli się kłócić.\n\nKłótnia się przeciągała, więc Grzesznik [{0}] zabrał i Enkefalinę, i gaz.\n\n“…Trzeba było tak od razu.”\n\nMoże za długo siedzieliśmy w tym pomieszczeniu.\n\nKiedy wyszliśmy na korytarz, od strony, z której przyszliśmy, nadciągało coś wielkiego.\n\nCzym prędzej rzuciliśmy się w przeciwną stronę.
514. [Wydarzenie Anomalii [97103301] — wariant 1 — wynik — porażka] '정체를 알 수 없는 가스는 위험하다! 엔케팔린만 담아서 나가는 것이 낫겠군.'\n\n'흥, 아무것도 모르는 소리.'\n\n수감자들은 이내 파벌이 나뉘듯 두갈래로 갈라져 논쟁을 벌이기 시작했다.\n\n논쟁이 길어지자 [{0}] 수감자가 엔케팔린과 가스를 모두 챙겼다.\n\n'음. 시간이 너무 지체되었다.'\n\n너무 오랜 시간을 방에서 보낸 탓일까.\n\n복도로 나가니, 지나왔던 통로에서 커다란 무언가 몰려온다.\n\n도망치기엔 이미 늦었다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103301].failureDesc[#0]
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: 'It is a terrible strategy to mess with gas you don't know the effects of! I say that we leave the gas and take only the Enkephalin.'\n\n'Hmph, you don't know what you're blathering about.'\n\nThe Sinners soon split into two parties and begin arguing with one another.\n\nWhen the argument began to turn into an extended debate, [{0}] picked up both the Enkephalin and the gas canister.\n\n'Mm. Our departure was overly delayed.'\n\nWe must've wasted too much time in there.\n\nUpon exiting the corridor, we're greeted by a giant something rushing in our direction from where we were earlier.\n\nIt's too late to run.
   PL: “Gaz nieznanego pochodzenia jest niebezpieczny! Lepiej zabrać samą Enkefalinę i wyjść.”\n\n“Hmf, gadanie kogoś, kto nie ma o niczym pojęcia.”\n\nGrzesznicy szybko podzielili się na dwa obozy i zaczęli się kłócić.\n\nKłótnia się przeciągała, więc Grzesznik [{0}] zabrał i Enkefalinę, i gaz.\n\n“Hm. Straciliśmy za dużo czasu.”\n\nMoże za długo siedzieliśmy w tym pomieszczeniu.\n\nKiedy wyszliśmy na korytarz, od strony, z której przyszliśmy, nadciągało coś wielkiego.\n\nNa ucieczkę było już za późno.

## Spotkanie z Anomalią [97103401]: 97103401 (AbEvents-walpu4)
- plik wydarzenia: `AbEvents-walpu4.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

515. [Wydarzenie Anomalii [97103401] — pytanie / działanie] 기도를 올릴 정직한 수감자는 누구인가?
   źródło: AbEvents-walpu4.json :: dataList[id=97103401].behaveDesc
   limit: do 120 znaków
   EN: Which earnest Sinner will pray?
   PL: Który szczery Grzesznik zmówi modlitwę?
516. [Wydarzenie Anomalii [97103401] — wariant 1 — wynik — sukces] [{0}] 수감자는 해골의 앞에 서서 기도했다.\n\n무엇을 향해서 기도하는지 들리지 않는다.\n\n무엇을 위해서 기도하는지 들리지 않는다.\n\n무엇 하나 신성하지 않은 이 공간에서 그것이 기도였는지조차 알 수 없다.\n\n공허한 눈구멍 사이로 단죄자와 같은 시선이 쏟아져내린다.\n\n이따금씩 이빨을 맞부딪히며 위협적인 소리를 내지만, [{0}] 수감자는 해골이 자신을 해치지 않으리라 여기는 듯 침착하다.\n\n경건한 의식이 끝난 뒤, 정체불명의 빛이 쏟아지는 장소에 해골과 닮은 허수아비 하나가 초라하게 서 있다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103401].successDesc[#0]
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] prays before the skull.\n\nTo whom they pray, we cannot hear.\n\nFor what they pray, we cannot hear.\n\nWe cannot know if that even was a prayer, in this place of unholiness.\n\nGaze of judgment cascades from the hollows of the Skull's eyes.\n\nIt makes a threatening noise from time to time, snapping its teeth together, but [{0}] remains calm, certain that the Skull will not hurt them.\n\nOnce the pious ritual was over, a solitary scarecrow stands in the place of the great Skull, showering in the mysterious light.
   PL: Grzesznik [{0}] stanął przed czaszką i zaczął się modlić.\n\nNie słychać, do kogo kieruje modlitwę.\n\nNie słychać, o co się modli.\n\nW tym miejscu, w którym nie ma nic świętego, nie wiadomo nawet, czy to w ogóle była modlitwa.\n\nZ pustych oczodołów spływa spojrzenie niczym wzrok sędziego wymierzającego karę.\n\nCzaszka co jakiś czas szczęka groźnie zębami, ale Grzesznik [{0}] zachowuje spokój, jakby był pewien, że czaszka nie zrobi krzywdy.\n\nGdy pobożny obrzęd dobiega końca, w miejscu skąpanym w nieznanym świetle stoi żałośnie strach na wróble, podobny do czaszki.
517. [Wydarzenie Anomalii [97103401] — wariant 1 — wynik — porażka] [{0}] 수감자는 해골의 앞에 서서 기도했다.\n\n무엇을 향해서 기도하는지 들리지 않는다.\n\n무엇을 위해서 기도하는지 들리지 않는다.\n\n무엇 하나 신성하지 않은 이 공간에서 그것이 기도였는지조차 알 수 없다.\n\n공허한 눈구멍 사이로 단죄자와 같은 시선이 쏟아져내린다.\n\n이따금씩 이빨을 맞부딪히며 위협적인 소리를 내자, [{0}] 수감자는 해골의 동세를 살피며 불안한 듯 몸을 떤다.\n\n경건한 의식이 끝난 뒤, 정체불명의 빛이 쏟아지는 장소에 해골과 닮은 허수아비 하나가 초라하게 서 있다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103401].failureDesc[#0]
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] prays before the skull.\n\nTo whom they pray, we cannot hear.\n\nFor what they pray, we cannot hear.\n\nWe cannot know if that even was a prayer, in this place of unholiness.\n\nGaze of judgment cascades from the hollows of the Skull's eyes.\n\nIt makes a threatening noise from time to time, snapping its teeth together. [{0}] nervously glances at the skull, shuddering lightly from worry.\n\nOnce the pious ritual was over, a solitary scarecrow stands in the place of the great Skull, showering in the mysterious light.
   PL: Grzesznik [{0}] stanął przed czaszką i zaczął się modlić.\n\nNie słychać, do kogo kieruje modlitwę.\n\nNie słychać, o co się modli.\n\nW tym miejscu, w którym nie ma nic świętego, nie wiadomo nawet, czy to w ogóle była modlitwa.\n\nZ pustych oczodołów spływa spojrzenie niczym wzrok sędziego wymierzającego karę.\n\nGdy czaszka zaczyna groźnie szczękać zębami, Grzesznik [{0}] śledzi każdy jej ruch i drży z niepokoju.\n\nGdy pobożny obrzęd dobiega końca, w miejscu skąpanym w nieznanym świetle stoi żałośnie strach na wróble, podobny do czaszki.

## Spotkanie z Anomalią [97103402]: 97103402 (AbEvents-walpu4)
- plik wydarzenia: `AbEvents-walpu4.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

518. [Wydarzenie Anomalii [97103402] — pytanie / działanie] 자신의 뜻을 입에 담을 수감자는 누구인가?
   źródło: AbEvents-walpu4.json :: dataList[id=97103402].behaveDesc
   limit: do 120 znaków
   EN: Which Sinner will loudly convey their will?
   PL: Który Grzesznik wypowie na głos swoją wolę?
519. [Wydarzenie Anomalii [97103402] — wariant 1 — wynik — sukces] [{0}] 수감자는 해골의 앞에 서서 낭송을 시작했다.\n\n그 내용은 들리지 않았지만, 마치 죄를 고백하는 듯 담백한 분위기다.\n\n뚫리지 않은 천장에서 [{0}] 수감자를 향해 빛이 내려온다.\n\n빛이 닿자, 해골과 같은 가시나무 왕관이 [{0}] 수감자의 머리에도 씌워졌다.\n\n[{0}] 수감자의 읊조림이 끝난 직후, 모든 수감자가 한결 편안한 표정으로 지그시 눈을 감았다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103402].successDesc[#0]
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] begins to recite before the skull.\n\nWe cannot hear the contents of their recital, but it is calm and honest, as though they are confessing their sins.\n\nA ray of light showers over [{0}], though there is no opening in the ceiling.\n\nWhen the light hits [{0}], a crown of thorns, the same crown worn by the skull, lands itself above their head.\n\nWhen [{0}]'s recital ends, every Sinner closes their eyes with a peaceful expression.
   PL: Grzesznik [{0}] stanął przed czaszką i zaczął recytować.\n\nSłów nie słychać, ale brzmi to prosto i szczerze, jak wyznanie grzechów.\n\nChoć sufit jest nienaruszony, na Grzesznika [{0}] spływa z niego światło.\n\nW blasku tego światła na głowie Grzesznika [{0}] pojawia się taka sama cierniowa korona jak na czaszce.\n\nGdy tylko Grzesznik [{0}] kończy recytację, wszyscy Grzesznicy z ulgą na twarzach powoli przymykają oczy.
520. [Wydarzenie Anomalii [97103402] — wariant 1 — wynik — porażka] [{0}] 수감자는 해골의 앞에 서서 낭송을 시작했다.\n\n그 내용은 들리지 않았지만, 마치 죄를 고백하는 듯 담백한 분위기다.\n\n순간 희미한 빛이 번쩍였다.\n\n빛이 사그라들자, 해골과 같은 가시나무 왕관이 [{0}] 수감자의 머리에도 씌워졌다.\n\n가시의 아픔에 [{0}] 수감자가 괴로워했지만, 그것은 아주 잠깐이었다.\n\n이내 [{0}] 수감자는 무언가 일깨운 듯 밝아진 표정으로 지그시 눈을 감았다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103402].failureDesc[#0]
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] begins to recite before the skull.\n\nWe cannot hear the contents of their recital, but it is calm and honest, as though they are confessing their sins.\n\nA ray of light showers over [{0}], though there is no opening in the ceiling.\n\nWhen the light hits [{0}], a crown of thorns, the same crown worn by the skull, lands itself above their head.\n\n[{0}] briefly writhes in pain as the thorns of the crown begin digging into their scalp; but the pain is transient.\n\nAfter a moment passes, [{0}] closes their eyes as their expression lightens, as though they came to a certain realization.
   PL: Grzesznik [{0}] stanął przed czaszką i zaczął recytować.\n\nSłów nie słychać, ale brzmi to prosto i szczerze, jak wyznanie grzechów.\n\nNagle błyska nikłe światło.\n\nGdy przygasa, na głowie Grzesznika [{0}] tkwi taka sama cierniowa korona jak na czaszce.\n\nCiernie sprawiają Grzesznikowi [{0}] ból, ale trwa to tylko chwilę.\n\nZaraz potem Grzesznik [{0}] z rozjaśnioną twarzą powoli przymyka oczy, jakby coś zrozumiał.

## Spotkanie z Anomalią [97103601]: 97103601 (AbEvents-walpu4)
- plik wydarzenia: `AbEvents-walpu4.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

521. [Wydarzenie Anomalii [97103601] — pytanie / działanie] 어떤 수감자에게 선물을 가져오라 말할까?
   źródło: AbEvents-walpu4.json :: dataList[id=97103601].behaveDesc
   limit: do 120 znaków
   EN: Who will retrieve the gifts?
   PL: Komu kazać przynieść prezenty?
522. [Wydarzenie Anomalii [97103601] — wariant 1 — wynik — sukces] [{0}] 수감자가 선물을 만드는 노움들에게 다가갔다.\n\n노움들은 멍하니 [{0}] 수감자를 바라보더니, 신이 난 듯 공구를 하늘 높이 치켜올렸다.\n\n'인간이다움!!'\n\n'인간이 부족했는데 잘됐움!!'\n\n'당장 데려가는 것이움!!'\n\n[{0}] 수감자를 노움이 재빨리 데려가 포장하기 시작했다.\n\n다급히 다른 수감자들과 [{0}] 수감자를 상자째로 데리고 탈출했다.\n\n[{0}] 수감자는 선물이 될 뻔했다는 것 때문인지 지쳐 보인다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103601].successDesc[#0]
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} approached the gnomes who were busily packing away at the gifts.\n\nThey stared at {0} with blank expressions for a moment, before raising their tools sky-high in unison.\n\n'Human-ome!!'\n\n'We were runnin' pretty low on human supply-ome! How timely-ome!!'\n\n'Let's take 'em-ome!'\n\nThe gnomes surrounded {0} and quickly began packing the Sinner into a gift box before we had the chance to do anything.\n\nWe quickly grabbed the box {0} was presently getting stuffed into and escaped the scene.\n\n{0} seems pretty shaken up, which seems like a reasonable response given that they were almost turned into a gift.
   PL: Grzesznik [{0}] podszedł do gnomów robiących prezenty.\n\nGnomy gapiły się na Grzesznika [{0}] tępo, po czym radośnie wzniosły narzędzia wysoko w górę.\n\n“Człowiek-um!!”\n\n“Brakowało nam ludzi, ale się trafiło-um!!”\n\n“Bierzemy natychmiast-um!!”\n\nGnomy błyskawicznie porwały Grzesznika [{0}] i zaczęły pakować.\n\nCzym prędzej wraz z pozostałymi Grzesznikami chwyciliśmy Grzesznika [{0}] razem z pudłem i uciekliśmy.\n\nGrzesznik [{0}] wygląda na wykończonego, może dlatego, że o mało nie został prezentem.
523. [Wydarzenie Anomalii [97103601] — wariant 2 — wynik — sukces] [{0}] 수감자가 선물을 만드는 노움들에게 다가갔다.\n\n노움들은 멍하니 [{0}] 수감자를 바라보더니, 신이 난 듯 공구를 하늘 높이 치켜올렸다.\n\n'인간이다움!!'\n\n'인간이 부족했는데 잘됐움!!'\n\n'당장 데려가는 것이움!!'\n\n[{0}] 수감자를 노움이 재빨리 데려가 포장하기 시작했다.\n\n다급히 다른 수감자들과 [{0}] 수감자를 상자째로 데리고 탈출했다.\n\n[{0}] 수감자는 선물이 될 뻔했다는 것 때문인지 지쳐 보인다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103601].successDesc[#1]
   (powtórzenie elementu 522 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
524. [Wydarzenie Anomalii [97103601] — wariant 1 — wynik — porażka] [{0}] 수감자가 선물을 만드는 노움들에게 다가갔다.\n\n노움들은 멍하니 [{0}] 수감자를 바라보더니, 신이 난 듯 공구를 하늘 높이 치켜올렸다.\n\n'인간이다움!!'\n\n'인간이 부족했는데 잘됐움!!'\n\n'당장 데려가는 것이움!!'\n\n[{0}] 수감자를 노움이 재빨리 데려가 포장하기 시작했다.\n\n다급히 다른 수감자들과 [{0}] 수감자를 구출하러 갔지만...\n\n이미 [{0}] 수감자는 선물이 되어버렸다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103601].failureDesc[#0]
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} approached the gnomes who were busily packing away at the gifts.\n\nThey stared at {0} with blank expressions for a moment, before raising their tools sky-high in unison.\n\n'Human-ome!!'\n\n'We were runnin' pretty low on human supply-ome! How timely-ome!!'\n\n'Let's take 'em-ome!'\n\nThe gnomes surrounded {0} and quickly began packing the Sinner into a gift box before we had the chance to do anything.\n\nWe immediately rushed toward the gnomes, trying to rescue {0}, but...\n\n{0} was already turned into a gift...
   PL: Grzesznik [{0}] podszedł do gnomów robiących prezenty.\n\nGnomy gapiły się na Grzesznika [{0}] tępo, po czym radośnie wzniosły narzędzia wysoko w górę.\n\n“Człowiek-um!!”\n\n“Brakowało nam ludzi, ale się trafiło-um!!”\n\n“Bierzemy natychmiast-um!!”\n\nGnomy błyskawicznie porwały Grzesznika [{0}] i zaczęły pakować.\n\nRazem z pozostałymi Grzesznikami pospieszyliśmy Grzesznikowi [{0}] na ratunek, ale…\n\nGrzesznik [{0}] zdążył już zostać prezentem.

## Spotkanie z Anomalią [97103701]: 97103701 (AbEvents-walpu4)
- plik wydarzenia: `AbEvents-walpu4.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

525. [Wydarzenie Anomalii [97103701] — pytanie / działanie] 어떤 수감자가 다가갈 것인가?
   źródło: AbEvents-walpu4.json :: dataList[id=97103701].behaveDesc
   limit: do 120 znaków
   EN: Who will approach?
   PL: Który Grzesznik podejdzie?
526. [Wydarzenie Anomalii [97103701] — wariant 1 — wynik — sukces] [{0}] 수감자가 발을 내디딜 때마다, 나무 바닥이 끼릭거린다.\n\n주변의 불빛은 경고를 보내듯 불안하게 흔들린다.\n\n[{0}] 수감자가 천천히 허리를 숙여, 침대 밑을 바라보았다.\n\n그곳에는 타오르지 않는 랜턴과 촛대가 쓰러져있다.\n\n걱정하던 것은 보이지 않는다.\n\n침대 밑에는 그 무엇도 살고 있지 않다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103701].successDesc[#0]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The wooden floorboards creak with {0}'s every step.\n\nLights surrounding the bed dance ominously, as though to warn us to not approach it.\n\n{0} carefully leans down to take a look under the bed.\n\nThere's a snuffed lantern and a candlestick, both toppled over.\n\nOur worst fears are nowhere to be seen.\n\nNothing lives under the bed.
   PL: Przy każdym kroku Grzesznika [{0}] drewniana podłoga skrzypi.\n\nŚwiatła dookoła migoczą niespokojnie, jakby ostrzegały.\n\nGrzesznik [{0}] powoli się schyla i zagląda pod łóżko.\n\nLeżą tam przewrócone: zgaszona latarnia i świecznik.\n\nTego, czego się obawialiśmy, nie widać.\n\nPod łóżkiem nic nie mieszka.
527. [Wydarzenie Anomalii [97103701] — wariant 2 — wynik — sukces] [{0}] 수감자가 발을 내디딜 때마다, 나무 바닥이 끼릭거린다.\n\n주변의 불빛은 경고를 보내듯 불안하게 흔들린다.\n\n[{0}] 수감자가 천천히 허리를 숙여, 침대 밑을 바라보았다.\n\n그곳에는 타오르지 않는 랜턴과 촛대가 쓰러져있다.\n\n걱정하던 것은 보이지 않는다.\n\n침대 밑에는 그 무엇도 살고 있지 않다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103701].successDesc[#1]
   (powtórzenie elementu 526 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
528. [Wydarzenie Anomalii [97103701] — wariant 1 — wynik — porażka] [{0}] 수감자가 발을 내디딜 때마다, 나무 바닥이 끼릭거린다.\n\n주변의 불빛은 경고를 보내듯 불안하게 흔들린다.\n\n[{0}] 수감자가 천천히 허리를 숙여, 침대 밑을 바라보았다.\n\n호기심에 들여다본 어둠은 깊고, 숨 막힐 정도로 고요하다.\n\n[{0}] 수감자는 한참을 굳어있다가, 천천히 뒷걸음질 친다.\n\n바닥을 긁는 소리가 들리고, 뒤를 돌아볼 새도 없이 수감자들과 방에서 뛰쳐나갔다.\n\n침대 밑에는 괴물이 살고 있다.
   źródło: AbEvents-walpu4.json :: dataList[id=97103701].failureDesc[#0]
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The wooden floorboards creak with {0}'s every step.\n\nLights surrounding the bed dance ominously, as though to warn us to not approach it.\n\n{0} carefully leans down to take a look under the bed.\n\nThe darkness there, which we were convinced by our curiosity to peer into, is a suffocating quiet.\n\n{0} sits there, complefely frozen in their hunched posture, before slowly stepping away from the bed.\n\nSomething scratches the floorboards. As if on cue, we immediately turn around and scramble out of that room.\n\nA monster lives under the bed.
   PL: Przy każdym kroku Grzesznika [{0}] drewniana podłoga skrzypi.\n\nŚwiatła dookoła migoczą niespokojnie, jakby ostrzegały.\n\nGrzesznik [{0}] powoli się schyla i zagląda pod łóżko.\n\nCiemność, w którą zajrzał z ciekawości, jest głęboka i cicha aż do zadławienia.\n\nGrzesznik [{0}] długo trwa w bezruchu, po czym powoli się cofa.\n\nRozlega się drapanie o podłogę i nie oglądając się za siebie, wybiegamy z Grzesznikami z pokoju.\n\nPod łóżkiem mieszka potwór.

## Spotkanie z Anomalią [97103801]: 97103801 (AbEvents-walpu5)
- plik wydarzenia: `AbEvents-walpu5.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

529. [Wydarzenie Anomalii [97103801] — pytanie / działanie] 누가 확인할까?
   źródło: AbEvents-walpu5.json :: dataList[id=97103801].behaveDesc
   limit: do 120 znaków
   EN: Who will approach?
   PL: Kto to sprawdzi?
530. [Wydarzenie Anomalii [97103801] — wariant 1 — wynik — sukces] '가끔은, 그런 의심도 나쁘지 않군.'\n'좋아. 한 발 정도는 대가 없이 쏘아주는 걸로 계약을 추가하지.'
   źródło: AbEvents-walpu5.json :: dataList[id=97103801].successDesc[#0]
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Hm. Suspicious, are you? How refreshing.'\n'Fine. Then allow me to alter my offer. I will grant you an extra shot, free of price.
   PL: “Czasem taka podejrzliwość nie zaszkodzi.”\n“Niech będzie. Dopiszę do kontraktu jeden strzał, za który nie zażądam zapłaty.”
531. [Wydarzenie Anomalii [97103801] — wariant 1 — wynik — porażka] 그것은 불쾌한 듯 침묵을 지키다, 총구를  {0} 수감자에게 겨누었다.\n\n그러고는, 그대로 방아쇠를 당겼다.\n\n{0} 수감자는 재빨리 몸을 숨겼지만, 어느샌가 탄환은 {0} 수감자를 꿰뚫었다.\n\n'말했지 않나.'\n\n'어떤 사람이라도 맞출 수 있는 마법의 탄환이라고.'
   źródło: AbEvents-walpu5.json :: dataList[id=97103801].failureDesc[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: He remained quiet for a moment, as though he found this suggestion rather insulting, before aiming the barrel straight at {0}.\n\nAnd pulled the trigger.\n\n{0} quickly took cover, but the bullet pierced through them anyway.\n\n'Don't you remember?'\n\n'This is a magic bullet that will never miss, no matter what.'
   PL: To coś, jakby urażone, przez chwilę milczało, po czym wymierzyło lufę w Grzesznika {0}.\n\nI bez wahania pociągnęło za spust.\n\nGrzesznik {0} błyskawicznie się ukrył, ale kula, nie wiadomo kiedy, i tak przeszyła Grzesznika {0} na wylot.\n\n“Czyż nie mówiłem?”\n\n“To zaczarowana kula, która trafi każdego.”

## Spotkanie z Anomalią [97103802]: 97103802 (AbEvents-walpu5)
- plik wydarzenia: `AbEvents-walpu5.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

532. [Wydarzenie Anomalii [97103802] — pytanie / działanie] 누가 사용해볼까?
   źródło: AbEvents-walpu5.json :: dataList[id=97103802].behaveDesc
   limit: do 120 znaków
   EN: Who will use it?
   PL: Kto spróbuje użyć tej broni?
533. [Wydarzenie Anomalii [97103802] — wariant 1 — wynik — sukces] '최후에 어떤 일이 벌어질지 알려주었음에도 직접 쏘고 싶다는 건가.'\n\n'갸륵한 마음이나, 아직은 이른 것 같군.'\n\n'대신… 이걸 빌려주지.'
   źródło: AbEvents-walpu5.json :: dataList[id=97103802].successDesc[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'You wish to fire the gun yourself, knowing what the final bullet does?'\n\n'I find that attitude quite commendable, yet you are... early.'\n\n'Allow me to lend you this instead.'
   PL: “Chcesz strzelać sam, choć wiesz, co stanie się na samym końcu?”\n\n“Chwalebny zapał, lecz chyba jeszcze za wcześnie.”\n\n“W zamian… pożyczę ci to.”
534. [Wydarzenie Anomalii [97103802] — wariant 1 — wynik — porażka] '최후에 어떤 일이 벌어질지 알려주었음에도 직접 쏘고 싶다는 건가.'\n\n'그래, 다음은 너일지도 모르겠군.'\n\n'이 총을 쏘고 싶다면... 그 거추장스러운 것들은 떼어놓고 오는 편이 좋을 거다.'\n\n그것은 곧바로 방아쇠를 당겨, {0} 수감자를 제외한 다른 수감자들을 탄환으로 꿰뚫었다.
   źródło: AbEvents-walpu5.json :: dataList[id=97103802].failureDesc[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: 'You wish to fire the gun yourself, knowing what the final bullet does?'\n\n'Indeed, perhaps you shall be next.'\n\n'If you truly wish to wield this rifle, then... you would be much better off without those cumbersome things tagging along.'\n\nHe promptly pulled the trigger, piercing every Sinner save for {0}.
   PL: “Chcesz strzelać sam, choć wiesz, co stanie się na samym końcu?”\n\n“Cóż, może następny będziesz ty.”\n\n“Jeśli chcesz strzelać z tej broni… lepiej zostaw gdzieś ten zawadzający ci balast.”\n\nTo coś natychmiast pociągnęło za spust i przeszyło kulami wszystkich Grzeszników poza Grzesznikiem {0}.

## Spotkanie z Anomalią [97103901]: 97103901 (AbEvents-walpu5)
- plik wydarzenia: `AbEvents-walpu5.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

535. [Wydarzenie Anomalii [97103901] — pytanie / działanie] 어떤 수감자가 앉을까?
   źródło: AbEvents-walpu5.json :: dataList[id=97103901].behaveDesc
   limit: do 120 znaków
   EN: Who will take a seat?
   PL: Który Grzesznik usiądzie?
536. [Wydarzenie Anomalii [97103901] — wariant 1 — wynik — sukces] 의자에 앉으려 다가가자, 의자에 달려 돌아가는 톱니가 눈에 띄었다.\n\n{0} 수감자가 손을 뻗어 톱니를 빼내는 순간, 의자가 부르르 떨리며 진동을 일으켰다.\n\n짧은 진동이 채 끝나기도 전에 의자는 제 모습을 잃은 듯 부서져 버렸다.
   źródło: AbEvents-walpu5.json :: dataList[id=97103901].successDesc[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} noticed a gear attached to the chair, still turning.\n\n{0} reached out and removed the gear, and the chair suddenly began to vibrate.\n\nThe chair soon crumbled to pieces, having lost its form.
   PL: Gdy podeszliśmy, by usiąść, zauważyliśmy obracającą się w krześle zębatkę.\n\nGdy tylko Grzesznik {0} sięgnął i ją wyjął, krzesło zadygotało.\n\nNim drgania ucichły, rozpadło się, jakby straciło własny kształt.
537. [Wydarzenie Anomalii [97103901] — wariant 1 — wynik — porażka] 의자에 앉으려 다가가자, 의자에 달려 돌아가는 톱니가 눈에 띄었다.\n\n{0} 수감자는 의심스러워하면서도 의자에 앉았고...\n\n곧 톱니가 {0} 수감자의 뇌를 헤집으며 돌아가기 시작했다.\n\n다른 수감자들이 급하게 {0} 수감자를 빼내었지만, 이미 늦어버린 것 같다.
   źródło: AbEvents-walpu5.json :: dataList[id=97103901].failureDesc[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} noticed a gear attached to the chair, still turning.\n\n{0} took a seat on the chair, despite their suspicions...\n\nAnd the gear immediately began grinding their brain to splatters.\n\nThe other Sinners quickly removed {0} from the seat, but it was too late.
   PL: Gdy podeszliśmy, by usiąść, zauważyliśmy obracającą się w krześle zębatkę.\n\nGrzesznik {0}, choć pełen podejrzeń, usiadł…\n\ni zębatka zaczęła się obracać, rozgrzebując mózg Grzesznika {0}.\n\nPozostali Grzesznicy w pośpiechu wyciągnęli Grzesznika {0} z krzesła, ale chyba było już za późno.

## Spotkanie z Anomalią [97104001]: 97104001 (AbEvents-walpu5)
- plik wydarzenia: `AbEvents-walpu5.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

538. [Wydarzenie Anomalii [97104001] — opis wydarzenia] 테이블에는 남은 짐이 보인다.
   źródło: AbEvents-walpu5.json :: dataList[id=97104001].eventDesc
   limit: do 120 znaków
   EN: There are some leftover items on the desk.
   PL: Na stole zostały jakieś rzeczy.
539. [Wydarzenie Anomalii [97104001] — pytanie / działanie] 어떤 수감자가 살펴볼까?
   źródło: AbEvents-walpu5.json :: dataList[id=97104001].behaveDesc
   limit: do 120 znaków
   EN: Who will observe it?
   PL: Który Grzesznik je przejrzy?
540. [Wydarzenie Anomalii [97104001] — wariant 1 — wynik — sukces] {0} 수감자는 테이블에서 총으로 보이는 것을 하나 발견했다.\n\n예비용으로도 들고 가지 않았으니, 우리가 써도 괜찮을 것 같다.
   źródło: AbEvents-walpu5.json :: dataList[id=97104001].successDesc[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} came across what looked like a firearm on the desk.\n\nSeeing as they didn't need this gun even for a backup, perhaps it'll be put to better use in our hands.
   PL: Grzesznik {0} znalazł na stole coś, co wygląda na broń palną.\n\nSkoro nie zabrano jej nawet na zapas, chyba możemy z niej skorzystać.
541. [Wydarzenie Anomalii [97104001] — wariant 1 — wynik — porażka] 테이블에는 마땅히 쓸만한 게 남아있지 않아 보인다.\n\n{0} 수감자가 몇몇 물품을 발견했으나, 우리가 쓰기엔 사용법이 복잡한 것 뿐이다.
   źródło: AbEvents-walpu5.json :: dataList[id=97104001].failureDesc[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: There doesn't seem to be anything useful on the desk.\n\n{0} showed us some items they found, but they all looked too complicated to us to be of any use.
   PL: Na stole nie zostało chyba nic przydatnego.\n\nGrzesznik {0} znalazł kilka przedmiotów, ale wszystkie są dla nas zbyt skomplikowane w obsłudze.

## Spotkanie z Anomalią [97104101]: 97104101 (AbEvents-walpu5)
- plik wydarzenia: `AbEvents-walpu5.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

542. [Wydarzenie Anomalii [97104101] — pytanie / działanie] 누가 CQB를 익힐까?
   źródło: AbEvents-walpu5.json :: dataList[id=97104101].behaveDesc
   limit: do 120 znaków
   EN: Who will try to learn the basics of CQB?
   PL: Kto przejdzie szkolenie z CQB?
543. [Wydarzenie Anomalii [97104101] — wariant 1 — wynik — sukces] {0} 수감자는 집중해서 교육을 들었다.\n\n대부분은 아는 내용이지만, 생소한 개념도 있는 듯 보인다.\n\n교육을 잘 따라와 온 것이 기뻐서일까.\n\n교관처럼 보이는 사람이 {0} 수감자에게 교본 하나를 건네주었다.
   źródło: AbEvents-walpu5.json :: dataList[id=97104101].successDesc[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} paid attention to the class.\n\nWe knew most of it, of course, but there were some techniques we weren't aware of before.\n\nPerhaps they found {0}'s dedication admirable.\n\nSomeone who looked like a drill instructor walked up to {0} and handed them an instruction manual of sorts.
   PL: Grzesznik {0} uważnie słuchał wykładu.\n\nWiększość treści znał, ale trafiło się też chyba kilka nowych pojęć.\n\nMoże ucieszyło go, że tak dobrze nadąża.\n\nKtoś, kto wyglądał na instruktora, wręczył Grzesznikowi {0} podręcznik.
544. [Wydarzenie Anomalii [97104101] — wariant 1 — wynik — porażka] 생각보다 어려운 내용이었을까.\n\n{0} 수감자는 어느새 숙면을 취하고 있다.
   źródło: AbEvents-walpu5.json :: dataList[id=97104101].failureDesc[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The material must've been harder than expected.\n\n{0} was already taking a nice nap in the middle of the class.
   PL: Może materiał okazał się trudniejszy, niż się wydawało.\n\nGrzesznik {0} niepostrzeżenie zapadł w głęboki sen.

## Spotkanie z Anomalią [97104102]: 97104102 (AbEvents-walpu5)
- plik wydarzenia: `AbEvents-walpu5.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

545. [Wydarzenie Anomalii [97104102] — pytanie / działanie] 누가 지휘술을 익힐까?
   źródło: AbEvents-walpu5.json :: dataList[id=97104102].behaveDesc
   limit: do 120 znaków
   EN: Who will learn the art of war?
   PL: Kto nauczy się sztuki dowodzenia?
546. [Wydarzenie Anomalii [97104102] — wariant 1 — wynik — sukces] 생각보다 기초적인 내용이었다.\n\n{0} 수감자에게도 마찬가지였는지, 적당히 흘려 듣는 듯 보인다.
   źródło: AbEvents-walpu5.json :: dataList[id=97104102].successDesc[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The contents of the class were rather rudimentary, actually.\n\n{0} was apparently in agreement, as they seemed to be barely paying attention to the class.
   PL: Materiał okazał się bardziej podstawowy, niż sądziłem.\n\nGrzesznik {0} chyba uważał tak samo, bo słuchał jednym uchem.
547. [Wydarzenie Anomalii [97104102] — wariant 1 — wynik — porażka] 생각보다 기초적인 내용이었다.\n\n하지만 {0} 수감자에겐 지루한 내용이었을까.\n\n배움에 집중하지 못하는 모습에 교관처럼 보이는 사람이 다가왔다.\n\n간단한 지휘부터 다시 배워보자며, 그는 {0} 수감자에게 통신기 하나를 건넸다.
   źródło: AbEvents-walpu5.json :: dataList[id=97104102].failureDesc[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The contents of the class were rather rudimentary, actually.\n\nHowever, {0} must've found it rather dreary.\n\nSomeone who appeared to be a drill instructor approached {0}, noticing their lack of focus.\n\nThe instructor handed a communication device of sorts to {0}, suggesting that they start from the basics again.
   PL: Materiał okazał się bardziej podstawowy, niż sądziłem.\n\nAle Grzesznika {0} chyba po prostu nudził.\n\nWidząc, że nie potrafi skupić się na nauce, podszedł do niego ktoś, kto wyglądał na instruktora.\n\nZaproponował, by zacząć od nowa od prostego dowodzenia, i wręczył Grzesznikowi {0} radiostację.

## Spotkanie z Anomalią [97106001]: 97106001 (AbEvents-walpu6)
- plik wydarzenia: `AbEvents-walpu6.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

548. [Wydarzenie Anomalii [97106001] — pytanie / działanie] 누군가 한 마디를 꺼낼 수 있을까?
   źródło: AbEvents-walpu6.json :: dataList[id=97106001].behaveDesc
   limit: do 120 znaków
   EN: Who will speak up?
   PL: Czy ktoś zdoła się odezwać?
549. [Wydarzenie Anomalii [97106001] — wariant 1 — wynik — sukces] 변화라는 것은 필연적이고 당연한 흐름이다.\n\n진실에 의해 변화하는 사람들 또한 그러했다.\n\n선의 자리에 있고자 한 어떤 이는 더 이상 이 세계에 악이 없음을 깨닫고 스스로 악이 되었으며,\n\n지킬 것이라고 다짐했던 것이 결국 전부 바스라져버려 절망한 자도 이곳에 있다.\n\n그러니 모든 것은 변화할 뿐이다.\n\n흘러내리는 눈물을 어찌할 재간이 없으니, 변화를 받아들이려면 그 눈물을 모아 날카롭게 벼려내는 수 밖에.
   źródło: AbEvents-walpu6.json :: dataList[id=97106001].successDesc[#0]
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Change is inevitable; it is simply a part of the natural flow.\n\nSo are those who are changed by truth.\n\nOne who sought to remain on the side of good, upon realizing that there was no evil left in the world, came to fill its absence herself.\n\nAnd here is the one who despaired upon seeing all that she swore to protect turn to dust.\n\nChange comes for everything, eventually.\n\nTo accept the changes, gather the falling tears and whet the sword keen, for the flow cannot be stemmed.
   PL: Zmiana to nieuchronny i naturalny bieg rzeczy.\n\nTak samo było z ludźmi, których zmieniła prawda.\n\nKtoś, kto chciał stać po stronie dobra, pojął, że na świecie nie ma już zła, i sam stał się złem,\n\na jest tu także ta, która popadła w rozpacz, gdy wszystko, co przysięgała chronić, rozsypało się w proch.\n\nWszystko więc po prostu się zmienia.\n\nŁez, które płyną, nie sposób powstrzymać; by przyjąć zmianę, pozostaje tylko je zebrać i wykuć z nich ostrze.
550. [Wydarzenie Anomalii [97106001] — wariant 1 — wynik — porażka] 어줍잖은 공감은 어둠에 휩싸인 자를 더욱 깊고, 새까만 바다에 가라앉게 만들 뿐이다.\n\n한톨의 희망도 얻지 못했던 그 기사는, 이제 절망의 멍에를 뒤집어 쓴 채 가라앉아.\n\n다른 이들과 마찬가지로, 사람들의 기억 속에서 잊혀져 가리라.
   źródło: AbEvents-walpu6.json :: dataList[id=97106001].failureDesc[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This half-hearted attempt at sympathy only serves to plunge the dark-dipped one deeper into the abyssal black sea.\n\nThe knight who failed to scour even a crumb of hope will now plummet to the depths with the heavy yoke of despair,\n\nfading from people's memory, just like the others.
   PL: Nieudolne współczucie tylko pogrąża spowitą mrokiem istotę jeszcze głębiej w czarnym morzu.\n\nRycerka, która nie zaznała ani okruchu nadziei, tonie teraz przygnieciona jarzmem rozpaczy.\n\nI tak jak inne, zatrze się w ludzkiej pamięci.

## Spotkanie z Anomalią [97106002]: 97106002 (AbEvents-walpu6)
- plik wydarzenia: `AbEvents-walpu6.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

551. [Wydarzenie Anomalii [97106002] — pytanie / działanie] 누군가 한 마디를 꺼낼 수 있을까?
   źródło: AbEvents-walpu6.json :: dataList[id=97106002].behaveDesc
   (powtórzenie elementu 548 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
552. [Wydarzenie Anomalii [97106002] — wariant 1 — wynik — sukces] 지킨다는 말에, 얼마 만큼의 집착과 한이 있었던 걸까.\n\n그저 한 마디 건넸을 뿐인데도, 그 기사는 크게 요동하며 반응한다.\n\n닳아 빠진 몽당연필 마냥 이제 더는 쓸 수 없을 것만 같은데도,\n\n기사는 자신과 같은 아픔을 지니고 있다 말하는 그 수감자가 못 내 애처로웠는지.\n\n새까맣게 빛나는 가호를 내어준다.
   źródło: AbEvents-walpu6.json :: dataList[id=97106002].successDesc[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Just how much weight did she carry in that lone word, 'protect'?\n\nThe knight reacts, shaken by what was conveyed.\n\nShe must have pitied the Sinner, who expressed that they carry the same pain that she does;\n\nthough it has now fallen out of use, like the tip of a shorn pencil that has seen too many papers...\n\n... she bestows upon them a blessing, its shadows radiant.
   PL: Ile uporu i żalu kryło się w słowie “chronić”?\n\nWystarczyło jedno słowo, a rycerka zareagowała gwałtownym wstrząsem.\n\nChoć wydaje się już do niczego, jak starty ogryzek ołówka,\n\nrycerka chyba bardzo się ulitowała nad Grzesznikiem, który mówi, że nosi w sobie ten sam ból.\n\nUdziela mu błogosławieństwa, lśniącego czernią.
553. [Wydarzenie Anomalii [97106002] — wariant 1 — wynik — porażka] 어줍잖은 공감은 어둠에 휩싸인 자를 더욱 깊고, 새까만 바다에 가라앉게 만들 뿐이다.\n\n한톨의 희망도 얻지 못했던 그 기사는, 이제 절망의 멍에를 뒤집어 쓴 채 가라앉아.\n\n다른 이들과 마찬가지로, 사람들의 기억 속에서 잊혀져 가리라.
   źródło: AbEvents-walpu6.json :: dataList[id=97106002].failureDesc[#0]
   (powtórzenie elementu 550 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [97106101]: 97106101 (AbEvents-walpu6)
- plik wydarzenia: `AbEvents-walpu6.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

554. [Wydarzenie Anomalii [97106101] — pytanie / działanie] 누가 그 생각을 전달할 수 있을까.
   źródło: AbEvents-walpu6.json :: dataList[id=97106101].behaveDesc
   limit: do 120 znaków
   EN: Who can convey the thought?
   PL: Kto zdoła przekazać tę myśl?
555. [Wydarzenie Anomalii [97106101] — wariant 1 — wynik — sukces] "정말… 그런걸까?"\n\n{0} 수감자의 말에 완전히 동의한 것 같진 않았지만, 어느 정도의 불안감은 지워줄 수 있었던 것 같다.\n\n"고마워. 내가 좀… 나쁘게 생각했나 봐."\n\n소녀는 밝은 표정으로 웃으며, {0} 수감자에게 무언가를 건네 주었다.\n\n"이건 우정의 증표야. 꼭 받아줘!"\n\n"그리고 악이 나타나면 꼭 내게 연락해야 해, 알겠지?"\n\n…하지만 얼마나 이 상태를 유지할 지는 모르겠다.
   źródło: AbEvents-walpu6.json :: dataList[id=97106101].successDesc[#0]
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Is that... true?"\n\nWhile she didn't seem to fully agree to what {0} said, it seems that it managed to alleviate some of her anxiety.\n\n"Thanks. I must've been... thinking about it too negatively."\n\nThe girl smiles brightly as she hands something to {0}.\n\n"This is a token of our friendship. Please take it!"\n\n"And don't forget to call me when there's evil afoot, okay?"\n\n... But I'm not sure how much longer this chipper attitude will last.
   PL: “Naprawdę… tak jest?”\n\nNie wyglądała, jakby całkiem zgodziła się z Grzesznikiem {0}, ale chyba choć trochę udało się rozwiać jej niepokój.\n\n“Dzięki. Chyba myślałam o tym… zbyt źle.”\n\nDziewczynka uśmiechnęła się promiennie i coś wręczyła Grzesznikowi {0}.\n\n“To dowód naszej przyjaźni. Weź koniecznie!”\n\n“A jak pojawi się zło, od razu daj mi znać, dobrze?”\n\n…Nie wiem tylko, jak długo to potrwa.
556. [Wydarzenie Anomalii [97106101] — wariant 1 — wynik — porażka] “…헛소리.”\n\n설득 되지는 못한 것 같다.\n\n오히려 소녀는 무언가 깨달았다는 듯, 불안에 떨던 모습을 뚝하고 멈추더니…\n\n"역시… 이게 맞아. 내가 악이 되면, 또 다시 선인 내가 존재할 수 있어…"\n\n공중으로 천천히 부유해, 어디서 생겼는지 모를 푸르른 창 여럿에 꿰여진다.\n\n이윽고 그 안에서는 새로이 부화하듯, 기괴한 뱀의 형태를 한 것이 나타나 격리실 바깥으로 빠르게 기어나갔다.
   źródło: AbEvents-walpu6.json :: dataList[id=97106101].failureDesc[#0]
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... You're full of it."\n\nThat didn't work.\n\nThe shuddering comes to a sudden stop. The girl seems to have reached a conclusion.\n\n"That's how it's supposed to be... The good me can exist again, if I become evil."\n\nShe levitates slowly into the air, before azure spears appear from somewhere and skewer her.\n\nAn unsettling, serpentine creature manifests from within like it's breaking out of an egg before rapidly crawling out of the Containment Unit.
   PL: “…Bzdura.”\n\nChyba nie dała się przekonać.\n\nPrzeciwnie, dziewczynka, jakby coś zrozumiała, nagle przestała drżeć z niepokoju…\n\n“Tak… tak właśnie ma być. Jeśli stanę się złem, znów będę mogła istnieć jako dobro…”\n\nPowoli unosi się w powietrze i zostaje przebita kilkoma błękitnymi włóczniami, które pojawiły się nie wiadomo skąd.\n\nPo chwili, jakby wykluwając się na nowo, wyłoniło się z niej coś w kształcie groteskowego węża i szybko wypełzło z izolatki.

## Spotkanie z Anomalią [97109002]: Punishing Bird (AbEvents-walpu8)
- plik wydarzenia: `AbEvents-walpu8.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

557. [Wydarzenie Anomalii [97109002] — tytuł] 징벌 새
   źródło: AbEvents-walpu8.json :: dataList[id=97109002].title
   limit: do 40 znaków
   EN: Punishing Bird
   PL: Karzący Ptak
558. [Wydarzenie Anomalii [97109002] — pytanie / działanie] 어느 수감자가 나설까?
   źródło: AbEvents-walpu8.json :: dataList[id=97109002].behaveDesc
   (powtórzenie elementu 426 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Wydarzenie Anomalii [97109002] — wariant 1 — wynik — sukces] 작은 새는 {0} 수감자가 횃대를 손봐주는 사이, 얌전히 격리실 안을 돌아다닌다.\n{0} 수감자가 마음에 들었던 걸까?\n작은 새는 횃대에 걸려있는 목걸이를 수감자에게 걸어주었다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109002].successDesc[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The small, tiny bird skips and flits around the containment unit as {0} works on the perch.\nCould it be that the entity has taken a liking to {0}?\nThe small bird picks up the necklace hanging from the perch and slings it around the Sinner's neck.
   PL: Gdy Grzesznik {0} naprawia grzędę, ptaszek grzecznie krąży po izolatce.\nCzyżby ptaszek polubił Grzesznika {0}?\nPtaszek zawiesza Grzesznikowi na szyi naszyjnik, który wisiał na grzędzie.
560. [Wydarzenie Anomalii [97109002] — wariant 1 — wynik — porażka] 작은 새는 {0} 수감자가 횃대를 손봐주는 사이, 얌전히 격리실 안을 돌아다닌다.\n{0} 수감자는 무사히 작업을 마치고 나왔지만, 갑자기 작은 새의 클리포트 카운터가 감소하기 시작했다.\n\n"…작업이 잘 끝났는데도 저 숫자가 내려가는 거였어?"\n"지금 그게 중요한 게 아니에요! 저 새 탈출했어요!"\n"귀엽게 생기긴 했는데… 아, 아얏! 잠깐만 왜 저를 자꾸 쪼아대는…"\n\n탈출한 작은 새가 수감자들을 마구 쪼기 시작했다.\n우리는 작은 새를 피해 복도에서 재빨리 벗어났다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109002].failureDesc[#0]
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The small, tiny bird skips and flits around the containment unit as {0} works on the perch.\nHaving successfully completed the work, {0} leaves the containment unit, but the small bird's Qliphoth Counter suddenly starts to drop.\n\n"... Is that supposed to happen even when the Work Result is Good?"\n"That's not the issue right now! The bird's breached containment!"\n"It's really cute, but... Oww! Why's it pecking at me?!"\n\nThe escaped small bird starts pecking away at the Sinners without rest.\nWe quickly fled the hallway, away from it.
   PL: Gdy Grzesznik {0} naprawia grzędę, ptaszek grzecznie krąży po izolatce.\nPraca kończy się bez przeszkód i Grzesznik {0} wychodzi, ale licznik Qliphoth ptaszka nagle zaczyna spadać.\n\n“…Ten licznik spada nawet po udanej pracy?”\n“To teraz nieważne! Ten ptak uciekł!”\n“Niby uroczy… Au, au! Chwila, czemu on ciągle mnie dziobie…”\n\nZbiegły ptaszek zaczął zajadle dziobać Grzeszników.\nCzym prędzej uciekliśmy przed nim z korytarza.

## Spotkanie z Anomalią [97109102]: 1.76 MHz (AbEvents-walpu8)
- plik wydarzenia: `AbEvents-walpu8.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

561. [Wydarzenie Anomalii [97109102] — tytuł] 1.76 MHz
   źródło: AbEvents-walpu8.json :: dataList[id=97109102].title
   limit: do 40 znaków
   EN: 1.76 MHz
   PL: 1.76 MHz
562. [Wydarzenie Anomalii [97109102] — pytanie / działanie] 어느 수감자가 나설까?
   źródło: AbEvents-walpu8.json :: dataList[id=97109102].behaveDesc
   (powtórzenie elementu 426 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
563. [Wydarzenie Anomalii [97109102] — wariant 1 — wynik — sukces] {0} 수감자가 좋은 결과로 작업을 마쳤다.\n빠져나온 수감자의 가슴 한쪽에는 격리실 안쪽에서 들리는 것과 비슷한 잡음을 내는 무전기가 부착되어 있었다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109102].successDesc[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} exited the containment unit with the "Good" Work Result.\nA radio, crackling with static akin to the noise heard from within the containment unit, was affixed on the Sinner's chest.
   PL: Grzesznik {0} kończy pracę z dobrym wynikiem.\nNa piersi wychodzącego Grzesznika przypięte jest radio, które trzeszczy podobnie jak to, co słychać z wnętrza izolatki.
564. [Wydarzenie Anomalii [97109102] — wariant 1 — wynik — porażka] {0} 수감자가 작업을 그럭저럭 마치고 나오자, 갑자기 1.76 MHz의 클리포트 카운터가 감소했다.\n\n"왜, 왜 내려가는 거야 저거?"\n"잠시만요 복도에서 이상한 소리가…"\n\n혼잡한 노이즈가 복도를 채우며 시야를 가리기 시작했다.\n이어지는 잡음과 폭발음에 몇몇 수감자가 불안한 듯 주변을 두리번거린다.\n상태가 더 심해지기 전에 수감자들과 함께 복도에서 재빨리 벗어났다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109102].failureDesc[#0]
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: 1.76 Mhz's Qliphoth Counter suddenly started dropping when {0} left the containment unit, even though the work was concluded successfully.\n\n"W-why is the counter going down?"\n"Hold on. I hear something strange from the hallway..."\n\nA mass of distorted static started to fill the hallway, shrouding our vision.\nMore chaotic zaps and loud explosions followed, and the Sinners began casting nervous glances around in obvious unease.\nI took the Sinners and hurried out of the hallway before things could get worse.
   PL: Gdy Grzesznik {0} wychodzi po jako tako zakończonej pracy, licznik Qliphoth 1.76 MHz nagle spada.\n\n“C-czemu to spada?”\n“Chwileczkę, na korytarzu słychać coś dziwnego…”\n\nKorytarz wypełnia chaotyczny szum, który zaczyna przesłaniać widok.\nTrzaski i wybuchy nie ustają, a kilku Grzeszników niespokojnie się rozgląda.\nZanim zrobiło się gorzej, razem z Grzesznikami czym prędzej opuściłem korytarz.

## Spotkanie z Anomalią [97109601]: Queen Bee Gift Options (AbEvents-walpu8)
- plik wydarzenia: `AbEvents-walpu8.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

565. [Wydarzenie Anomalii [97109601] — tytuł] 여왕벌 기프트 선택지
   źródło: AbEvents-walpu8.json :: dataList[id=97109601].title
   limit: do 40 znaków
   EN: Queen Bee Gift Options
   PL: Królowa Pszczół: wybór Gifta
566. [Wydarzenie Anomalii [97109601] — pytanie / działanie] 어떤 수감자가 들어갈까?
   źródło: AbEvents-walpu8.json :: dataList[id=97109601].behaveDesc
   limit: do 120 znaków
   EN: Who will enter?
   PL: Który Grzesznik wejdzie do środka?
567. [Wydarzenie Anomalii [97109601] — wariant 1 — wynik — sukces] {0} 수감자는 여왕벌에게 먹이를 주고 나왔다.\n밖으로 나온 {0} 수감자의 손에 달콤한 향이 나는 무언가가 쥐여져 있다.\n고기가 마음에 들어 준 선물일지, 아니면 먹잇감에 남겨둔 표식일지는 모르겠지만…\n당장 도움이 될 것 같아 챙겨가기로 했다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109601].successDesc[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} came back out of the containment unit after feeding the Queen Bee.\nSomething sweet-smelling was nestled in {0}'s grasp.\nWe had no way of telling whether it was a token of favor given in return for the chunk of meat, or a mark left on future prey...\nBut we decided to keep it in case it proved helpful.
   PL: Grzesznik {0} karmi Królową Pszczół i wychodzi.\nPo wyjściu Grzesznik {0} trzyma w dłoni coś, co słodko pachnie.\nCzy to podarunek, bo mięso przypadło jej do gustu, czy znak zostawiony na przyszłej ofierze, nie wiadomo…\nAle to może się zaraz przydać, więc postanowiliśmy to zabrać.
568. [Wydarzenie Anomalii [97109601] — wariant 1 — wynik — porażka] {0} 수감자는 여왕벌에게 먹이를 주고 나왔다.\n밖으로 나온 {0} 수감자는 두통을 호소하며 머리를 부여잡았다.\n\n"음... 숨은 잘 참으셨나요? 샘플을 채취할 필요가 있겠네요."\n\n연구원이 포자를 챙기곤 연구실을 떠나버렸다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109601].failureDesc[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} came back out of the containment unit after feeding the Queen Bee.\nThe Sinner clutched their head, wincing from a pounding headache.\n\n"Hmm... You did hold your breath properly, didn't you? In any case, we'll have to collect a sample."\n\nThe researcher gathered the spores and promptly rushed out of the room.
   PL: Grzesznik {0} karmi Królową Pszczół i wychodzi.\nPo wyjściu Grzesznik {0} skarży się na ból głowy i trzyma się za nią.\n\n“Hm… Udało się wstrzymać oddech? Trzeba będzie pobrać próbkę.”\n\nBadacz zebrał zarodniki i wyszedł z laboratorium.

## Spotkanie z Anomalią [97109701]: Singing Machine Gift Options (AbEvents-walpu8)
- plik wydarzenia: `AbEvents-walpu8.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

569. [Wydarzenie Anomalii [97109701] — tytuł] 노래하는 기계 기프트 선택지
   źródło: AbEvents-walpu8.json :: dataList[id=97109701].title
   limit: do 40 znaków
   EN: Singing Machine Gift Options
   PL: Śpiewająca Maszyna: wybór Gifta
570. [Wydarzenie Anomalii [97109701] — pytanie / działanie] 어떤 수감자가 해볼까?
   źródło: AbEvents-walpu8.json :: dataList[id=97109701].behaveDesc
   limit: do 120 znaków
   EN: Who will give it a try?
   PL: Który Grzesznik spróbuje?
571. [Wydarzenie Anomalii [97109701] — wariant 1 — wynik — sukces] 수상한 기계에 {0} 수감자의 손을 넣었다.\n고통스러운 듯 {0} 수감자의 표정이 일그러졌지만, 이내 견딜만 하다는 듯 괜찮다는 손짓을 보냈다.\n그러자 기계에서 기묘하면서도 아름다운 노래가 짧게 흘러나왔다.\n\n"까먹기 전에 빨리 조, 조율을 끝내야 해."\n\n도움을 요청한 자는 그 음에 맞춰 악기를 조율하기 시작했고\n{0} 수감자는 기계에서 손을 빼고 옆에 있던 기타를 챙겼다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109701].successDesc[#0]
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} slipped a hand into the suspicious machine.\nA flicker of pain crossed the Sinner's face, but after a moment, they gave a small gesture to show that it was bearable.\nIn response, the machine released a hauntingly beautiful melody.\n\n"I... I need to finish the tuning... before I forget the melody."\n\nThe stranger who asked for help started tuning the instrument to match the pitch and tune of the machine.\n{0} pulled their hand out and took up the guitar resting nearby.
   PL: Grzesznik {0} wkłada rękę do podejrzanej maszyny.\nTwarz Grzesznika {0} wykrzywia ból, ale po chwili gest dłoni daje znać, że da się wytrzymać.\nWtedy z maszyny płynie krótka pieśń, dziwna i piękna zarazem.\n\n“Muszę szybko skończyć s-strojenie, zanim zapomnę.”\n\nProszący o pomoc zaczął stroić instrument do tej melodii,\na Grzesznik {0} wyjął rękę z maszyny i wziął leżącą obok gitarę.
572. [Wydarzenie Anomalii [97109701] — wariant 1 — wynik — porażka] 수상한 기계에 {0} 수감자의 손을 넣었다.\n고통스러운 듯 {0} 수감자의 표정이 일그러졌지만, 이내 견딜만 하다는 듯 괜찮다는 손짓을 보냈다.\n그러자 기계에서 기묘하면서도 아름다운 노래가 짧게 흘러나왔다.\n\n"아… 너, 너무 짧았어. 더, 더 들려줘!"\n\n도움을 요청한 자가 {0} 수감자의 팔을 기계 안까지 강제로 밀어 넣었다.\n그는 고통스러워하는 {0} 수감자에게 기타를 쥐여주곤, 제 악기를 조율하기 시작했다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109701].failureDesc[#0]
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} slipped a hand into the suspicious machine.\nA flicker of pain crossed the Sinner's face, but after a moment, they gave a small gesture to show that it was bearable.\nIn response, the machine released a hauntingly beautiful melody.\n\n"Ah... Th-that was way too short. More... Let me hear some more!"\n\nThe stranger who asked for help pushed the Sinner's arm deeper into the machine.\nThey handed the guitar to {0}, who was writhing in pain, and started tuning their own instrument.
   PL: Grzesznik {0} wkłada rękę do podejrzanej maszyny.\nTwarz Grzesznika {0} wykrzywia ból, ale po chwili gest dłoni daje znać, że da się wytrzymać.\nWtedy z maszyny płynie krótka pieśń, dziwna i piękna zarazem.\n\n“Ach… Z-za krótko. J-jeszcze, chcę więcej!”\n\nProszący o pomoc siłą wepchnął rękę Grzesznika {0} głęboko w maszynę.\nCierpiącemu Grzesznikowi {0} wcisnął gitarę i zaczął stroić własny instrument.

## Spotkanie z Anomalią [97109702]: Singing Machine Gift Options (AbEvents-walpu8)
- plik wydarzenia: `AbEvents-walpu8.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

573. [Wydarzenie Anomalii [97109702] — tytuł] 노래하는 기계 기프트 선택지
   źródło: AbEvents-walpu8.json :: dataList[id=97109702].title
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
574. [Wydarzenie Anomalii [97109702] — pytanie / działanie] 어떤 수감자가 해볼까?
   źródło: AbEvents-walpu8.json :: dataList[id=97109702].behaveDesc
   (powtórzenie elementu 570 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
575. [Wydarzenie Anomalii [97109702] — wariant 1 — wynik — sukces] 수상한 기계에 {0} 수감자의 손을 넣었다.\n고통스러운 듯 {0} 수감자의 표정이 일그러졌지만, 이내 견딜만 하다는 듯 괜찮다는 손짓을 보냈다.\n그러자 기계에서 기묘하면서도 아름다운 노래가 짧게 흘러나왔다.\n\n"까먹기 전에 빨리 조, 조율을 끝내야 해."\n\n도움을 요청한 자는 그 음에 맞춰 악기를 조율하기 시작했고\n{0} 수감자는 기계에서 손을 빼고 옆에 있던 베이스를 챙겼다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109702].successDesc[#0]
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} slipped a hand into the suspicious machine.\nA flicker of pain crossed the Sinner's face, but after a moment, they gave a small gesture to show that it was bearable.\nIn response, the machine released a hauntingly beautiful melody.\n\n"I... I need to finish the tuning... before I forget."\n\nThe stranger who asked for help started tuning the instrument to match the pitch and tune of the machine.\n{0} pulled their hand out and took up the bass guitar resting nearby.
   PL: Grzesznik {0} wkłada rękę do podejrzanej maszyny.\nTwarz Grzesznika {0} wykrzywia ból, ale po chwili gest dłoni daje znać, że da się wytrzymać.\nWtedy z maszyny płynie krótka pieśń, dziwna i piękna zarazem.\n\n“Muszę szybko skończyć s-strojenie, zanim zapomnę.”\n\nProszący o pomoc zaczął stroić instrument do tej melodii,\na Grzesznik {0} wyjął rękę z maszyny i wziął leżący obok bas.
576. [Wydarzenie Anomalii [97109702] — wariant 1 — wynik — porażka] 수상한 기계에 {0} 수감자의 손을 넣었다.\n고통스러운 듯 {0} 수감자의 표정이 일그러졌지만, 이내 견딜만 하다는 듯 괜찮다는 손짓을 보냈다.\n그러자 기계에서 기묘하면서도 아름다운 노래가 짧게 흘러나왔다.\n\n"아… 너, 너무 짧았어. 더, 더 들려줘!"\n\n도움을 요청한 자가 {0} 수감자의 팔을 기계 안까지 강제로 밀어 넣었다.\n그는 고통스러워하는 {0} 수감자에게 베이스를 쥐여주곤, 제 악기를 조율하기 시작했다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109702].failureDesc[#0]
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} slipped a hand into the suspicious machine.\nA flicker of pain crossed the Sinner's face, but after a moment, they gave a small gesture to show that it was bearable.\nIn response, the machine released a hauntingly beautiful melody.\n\n"Ah... Th-that was way too short. More... Let me hear some more!"\n\nThe stranger who asked for help pushed the Sinner's arm deeper into the machine.\nThey handed the bass guitar to {0}, who was writhing in pain, and started tuning their own instrument.
   PL: Grzesznik {0} wkłada rękę do podejrzanej maszyny.\nTwarz Grzesznika {0} wykrzywia ból, ale po chwili gest dłoni daje znać, że da się wytrzymać.\nWtedy z maszyny płynie krótka pieśń, dziwna i piękna zarazem.\n\n“Ach… Z-za krótko. J-jeszcze, chcę więcej!”\n\nProszący o pomoc siłą wepchnął rękę Grzesznika {0} głęboko w maszynę.\nCierpiącemu Grzesznikowi {0} wcisnął bas i zaczął stroić własny instrument.

## Spotkanie z Anomalią [97109801]: Singing Machine Gift Option 2 - Harmony Guitar (AbEvents-walpu8)
- plik wydarzenia: `AbEvents-walpu8.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

577. [Wydarzenie Anomalii [97109801] — tytuł] 노래하는 기계 기프트 2차 선택지 - 하모니 기타를 획득한 경우
   źródło: AbEvents-walpu8.json :: dataList[id=97109801].title
   limit: do 70 znaków
   EN: Singing Machine Gift Option 2 - Harmony Guitar
   PL: Śpiewająca Maszyna, drugi wybór: z Gitarą Harmony
578. [Wydarzenie Anomalii [97109801] — pytanie / działanie] 어떤 수감자가 해볼까?
   źródło: AbEvents-walpu8.json :: dataList[id=97109801].behaveDesc
   (powtórzenie elementu 570 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
579. [Wydarzenie Anomalii [97109801] — wariant 1 — wynik — sukces] {0} 수감자가 기계에 팔을 넣자, 아름다운 노랫소리가 흘러나온다.\n\n꽤 오랜 시간 동안 노래를 감상한 그는 무언가 고민하다 이내 만족했다며 남은 악기까지 건네주었다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109801].successDesc[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} slipped an arm into the machine. In response, the machine let out a beautiful song.\n\nAfter listening for a long while in thoughtful silence, the stranger gave a satisfied nod and handed the remaining instrument to {0}.
   PL: Gdy Grzesznik {0} wkłada rękę do maszyny, płynie z niej piękny śpiew.\n\nNieznajomy długo się w niego wsłuchiwał, po czym coś rozważył i oznajmił, że jest zadowolony, i oddał nam także drugi instrument.
580. [Wydarzenie Anomalii [97109801] — wariant 1 — wynik — porażka] {0} 수감자가 기계에 팔을 넣자, 아름다운 노랫소리가 흘러나온다.\n\n"…아니야. 아, 악기가 없어진다면 더 완벽한 리듬을 들어야 해."\n"역시… 사람만큼 훌륭한 음악은 없는 거였어."\n\n그때 악기를 쥐여주듯 우리에게 던진 그가 {0} 수감자를 기계 안으로 밀어 넣었다.\n우리가 손쓸 틈조차 없이 기계는 {0}를 삼켜가기 시작했고…\n{0} 수감자가 으깨지고 잘리는 소리가 음악처럼 격리실에 울려 퍼졌다.\n그 리듬에 중독된 듯, 수상한 자는 다른 수감자들까지 노리기 시작했다.\n우리는 재빨리 격리실에서 도망쳤다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109801].failureDesc[#0]
   limit: do 810 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} slipped an arm into the machine. In response, the machine let out a beautiful song.\n\n"... N-no, no. If there's no instrument, then I'll need to hear even a more flawless rhythm."\n"Yes... Nothing could make as fascinating music as a human can."\n\nThe man tossed us the instrument, and without warning, shoved {0} into the machine.\nBefore we could even react, the contraption began chewing and devouring {0}...\nThe wet tear and sickening crunch of {0}'s flesh and bone echoed through the containment unit in grotesque harmony.\nEntranced by the rhythm, the stranger set his sights on the other Sinners.\nWe escaped the containment unit in haste.
   PL: Gdy Grzesznik {0} wkłada rękę do maszyny, płynie z niej piękny śpiew.\n\n“…Nie. S-skoro nie będzie instrumentu, muszę usłyszeć jeszcze doskonalszy rytm.”\n“Jednak… nie ma piękniejszej muzyki niż człowiek.”\n\nRzucił nam instrument, jakby go wciskał nam w ręce, i wepchnął Grzesznika {0} do maszyny.\nZanim zdążyliśmy cokolwiek zrobić, maszyna zaczęła wciągać Grzesznika {0}…\na odgłosy miażdżenia i rozcinania Grzesznika {0} rozbrzmiały w izolatce jak muzyka.\nJakby uzależniony od tego rytmu, podejrzany typ wziął na cel pozostałych Grzeszników.\nCzym prędzej uciekliśmy z izolatki.

## Spotkanie z Anomalią [97109901]: Singing Machine Gift Option 2 - Self-playing Bass (AbEvents-walpu8)
- plik wydarzenia: `AbEvents-walpu8.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

581. [Wydarzenie Anomalii [97109901] — tytuł] 노래하는 기계 기프트 2차 선택지 - 저절로 울리는 베이스를 획득한 경우
   źródło: AbEvents-walpu8.json :: dataList[id=97109901].title
   limit: do 70 znaków
   EN: Singing Machine Gift Option 2 - Self-playing Bass
   PL: Śpiewająca Maszyna, drugi wybór: z Samograjem Basowym
582. [Wydarzenie Anomalii [97109901] — pytanie / działanie] 어떤 수감자가 해볼까?
   źródło: AbEvents-walpu8.json :: dataList[id=97109901].behaveDesc
   (powtórzenie elementu 570 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Wydarzenie Anomalii [97109901] — wariant 1 — wynik — sukces] {0} 수감자가 기계에 팔을 넣자, 아름다운 노랫소리가 흘러나온다.\n\n꽤 오랜 시간 동안 노래를 감상한 그는 무언가 고민하다 이내 만족했다며 남은 악기까지 건네주었다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109901].successDesc[#0]
   (powtórzenie elementu 579 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
584. [Wydarzenie Anomalii [97109901] — wariant 1 — wynik — porażka] {0} 수감자가 기계에 팔을 넣자, 아름다운 노랫소리가 흘러나온다.\n\n"…아니야. 아, 악기가 없어진다면 더 완벽한 리듬을 들어야 해."\n"역시… 사람만큼 훌륭한 음악은 없는 거였어."\n\n그때 악기를 쥐여주듯 우리에게 던진 그가 {0} 수감자를 기계 안으로 밀어 넣었다.\n우리가 손쓸 틈조차 없이 기계는 {0}를 삼켜가기 시작했고…\n{0} 수감자가 으깨지고 잘리는 소리가 음악처럼 격리실에 울려 퍼졌다.\n그 리듬에 중독된 듯, 수상한 자는 다른 수감자들까지 노리기 시작했다.\n우리는 재빨리 격리실에서 도망쳤다.
   źródło: AbEvents-walpu8.json :: dataList[id=97109901].failureDesc[#0]
   (powtórzenie elementu 580 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [800101]: 백설선택지1 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

585. [Wydarzenie Anomalii [800101] — tytuł] 백설선택지1
   źródło: AbEvents.json :: dataList[id=800101].title
   limit: do 40 znaków
   EN: 백설선택지1
   PL: Śnieżka: wybór 1
586. [Wydarzenie Anomalii [800101] — opis wydarzenia] 만갈래로 찢어진 마음은 누구도 몰라야 하기에 땅 속에 파고들어 단단히 엉켜버렸어.\n\n그래도 누군가는 이 뿌리가시들을 움켜잡아서 밖으로 꺼내야 해,\n파헤쳐질 수 없는 상처는 없듯이.\n\n수감자들은 서로를 마주보았지.\n온 몸에 낱낱이 파고들 고통은 꿈속에서라도 사양이었으니까.
   źródło: AbEvents.json :: dataList[id=800101].eventDesc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A heart torn into thousands of pieces must be kept from all eyes, thus it burrowed into the ground and tangled itself.\n\nYet, someone has to pull up these thorny roots,\nas there is no wound that can remain unearthed.\n\nThe Sinners gave each other looks.\nBeing coiled in piercing, sharp pain was something to avoid even in one’s dreams.
   PL: Serce rozdarte na tysiąc kawałków musiało pozostać przed wszystkimi ukryte, więc wryło się w ziemię i splątało w ciasny węzeł.\n\nA jednak ktoś musi chwycić te ciernie korzeni i wyrwać je na wierzch,\nbo nie ma rany, której nie dałoby się rozdrapać.\n\nGrzesznicy spojrzeli po sobie.\nBólu, który wwierca się w każdy skrawek ciała, nikt nie chciał, nawet we śnie.
587. [Wydarzenie Anomalii [800101] — wstęp] 바닥의 덩굴이 방해되네.\n덩굴을 처리할 수 있는 방법이 없을까?
   źródło: AbEvents.json :: dataList[id=800101].prevDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The vines growing on the ground are a hassle.\nMaybe there’ll be a chance to get rid of them?
   PL: Pnącza na ziemi przeszkadzają.\nCzy nie ma sposobu, by się ich pozbyć?
588. [Wydarzenie Anomalii [800101] — pytanie / działanie] 메마른 땅을 파헤쳐야 해.\n어떤 수감자가 땅을 파헤쳤을까?
   źródło: AbEvents.json :: dataList[id=800101].behaveDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The dry earth must be upturned.\nWhich Sinner was up to the task?
   PL: Trzeba rozkopać suchą ziemię.\nKtóry Grzesznik ją rozkopał?
589. [Wydarzenie Anomalii [800101] — wariant 1 — wynik — sukces] {0} 수감자가 비틀비틀 걸어나왔어.\n맨 손으로 뿌리들이 파헤쳐졌지.\n\n손에 움켜쥔 것은 타인에 대한 의심.\n수감자는 직감했어.\n\n상처는 아물겠지만 마음 속에 뿌리박힌 불신은 영원히 파고들지도 모른다고.
   źródło: AbEvents.json :: dataList[id=800101].successDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} walked with shaky steps.\nWith bare hands, they dug up the roots.\n\nIn their hands were the doubts of others.\nThe Sinner realized…\n\nThat while the injury may heal, distrust might take deep root in their heart.
   PL: Grzesznik {0} wyszedł chwiejnym krokiem.\nKorzenie zostały wykopane gołymi rękami.\n\nW garści została podejrzliwość wobec innych.\nGrzesznik przeczuł,\n\nże rana się zagoi, ale nieufność zakorzeniona w sercu może drążyć je już zawsze.
590. [Wydarzenie Anomalii [800101] — wariant 1 — wynik — porażka] {0} 수감자는 뿌리들을 파헤치지 못했어.\n처음과 끝이 구분이 안 될정도로 단단히 뭉쳐있던 탓일거야.\n\n단단한 거미줄들은 서로만을 의지하며 영역을 넓히기 시작했고,\n수감자들을 계속해서 아프게 할거야.
   źródło: AbEvents.json :: dataList[id=800101].failureDesc[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} could not uproot anything.\nIt was no easy task, after all—entangled so tightly together, one couldn’t make heads or tails of it.\n\nClutching itself, the durable web of fiber continued to expand,\nand the Sinners will continue to suffer.
   PL: Grzesznikowi {0} nie udało się wykopać korzeni.\nPewnie dlatego, że splątały się tak ciasno, że nie sposób było odróżnić początku od końca.\n\nTwarde pajęcze nici, wsparte tylko na sobie nawzajem, zaczęły poszerzać swoje terytorium\ni jeszcze nie raz zadadzą Grzesznikom ból.
591. [Dziennik wyniku [800101_whitesnow_success_1_1] — tekst] <color=#ebcaa2>[{0}] 효과</color> <color=#e30000>소멸</color>
   źródło: AbEventsResultLog.json :: dataList[id=800101_whitesnow_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}
   EN: <color=#ebcaa2>The effects of [{0}]</color> <color=#e30000>expired.</color>
   PL: <color=#ebcaa2>Efekt [{0}]</color> <color=#e30000>wygasł</color>
592. [Dziennik wyniku [800101_whitesnow_failure_1_1] — tekst] <color=#ebcaa2>아무 일도 일어나지 않았다.</color>
   źródło: AbEventsResultLog.json :: dataList[id=800101_whitesnow_failure_1_1].content
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [800102]: 백설선택지2 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

593. [Wydarzenie Anomalii [800102] — tytuł] 백설선택지2
   źródło: AbEvents.json :: dataList[id=800102].title
   limit: do 40 znaków
   EN: 백설선택지2
   PL: Śnieżka: wybór 2
594. [Wydarzenie Anomalii [800102] — opis wydarzenia] 불현듯 땅이 미세하게 요동치기 시작했다.\n 말은 오가지 않았어도 수감자들은 서로의 눈빛을 읽을 수 있었다.\n 단 한 명의 고통이 모두의 아픔보다는 낫지 않을까?
   źródło: AbEvents.json :: dataList[id=800102].eventDesc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The ground began to tremor ever so slightly.\nThe Sinners remained quiet, but they could read from each other’s glances the single thought they shared:\n“Shouldn’t one of us step up to endure the pain so that the rest will be spared from suffering?”
   PL: Nagle ziemia zaczęła lekko drżeć.\n Choć nikt nic nie powiedział, Grzesznicy umieli wyczytać sobie z oczu tę samą myśl:\n czy cierpienie jednego nie jest lepsze niż ból wszystkich?
595. [Wydarzenie Anomalii [800102] — wstęp] 백설 선택지 2 뜰 예정
   źródło: AbEvents.json :: dataList[id=800102].prevDesc
   limit: do 120 znaków
   EN: 백설 선택지 2 뜰 예정
   PL: Śnieżka: tu pojawi się wybór 2
596. [Wydarzenie Anomalii [800102] — pytanie / działanie] 땅에 미세한 금을 발견했다.\n어떤 수감자가 금을 메꿀 것인가?
   źródło: AbEvents.json :: dataList[id=800102].behaveDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A small crack was found in the ground.\nWho will be the one to seal it?
   PL: W ziemi widać drobne pęknięcie.\nKtóry Grzesznik je zasklepi?
597. [Wydarzenie Anomalii [800102] — wariant 1 — wynik — sukces] {0} 수감자의 가슴을 꿰뚫고 하늘을 향해 뿌리가 치솟는다.\n수감자가 가쁘게 숨을 토해내지만 그런 것 따윈 잊어도 좋다.
   źródło: AbEvents.json :: dataList[id=800102].successDesc[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The root impales {0}’s chest and extends skyward.\nThe Sinner gasps for air, but that’s none of your business.
   PL: Korzeń przebija pierś Grzesznika {0} i wystrzela ku niebu.\nGrzesznik z trudem łapie powietrze, ale możesz o tym zapomnieć.
598. [Wydarzenie Anomalii [800102] — wariant 1 — wynik — porażka] 모든 수감자들의 가슴을 꿰뚫은 뿌리가 속삭인다.\n우리들은 모두가 아파야 해.\n네가 슬프면 나도 슬프듯이 고통은 평등해야 해.\n모두의 몸을 파고드는 수만개이자 단 하나의 뿌리들.
   źródło: AbEvents.json :: dataList[id=800102].failureDesc[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The roots whisper as they skewer each Sinner:\n“All of us should feel the pain.”\n“Just as your sadness throws gloom over me, so should pain be felt equally.”\nThe thousands of roots, a unified whole, piercing into everyone’s flesh.
   PL: Korzenie, które przebiły piersi wszystkich Grzeszników, szepczą:\nWszyscy musimy cierpieć.\nJak twój smutek jest i moim smutkiem, tak ból musi być równy dla wszystkich.\nDziesiątki tysięcy korzeni, a zarazem jeden jedyny, wdzierają się w każde ciało.

## Spotkanie z Anomalią [800104]: 백설선택지4 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

599. [Wydarzenie Anomalii [800104] — tytuł] 백설선택지4
   źródło: AbEvents.json :: dataList[id=800104].title
   limit: do 40 znaków
   EN: 백설선택지4
   PL: Śnieżka: wybór 4
600. [Wydarzenie Anomalii [800104] — opis wydarzenia] 삶이란 게 그렇듯이 그 많은 고통을 감내했음에도, 시체에선 한 송이의 꽃조차 보이지 않는다.\n다만 수감자들은 꽃 대신 피어난 열매들을 발견한다.\n\n누군가 침을 꿀꺽 삼키는 소리가 들렸다.\n불현듯 수감자의 양분으로 피어난 열매에 어떤 과즙이 나올지에 대한 갈망이 생긴다.
   źródło: AbEvents.json :: dataList[id=800104].eventDesc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As if to demonstrate the unrewarding harshness of life, and in spite of enduring so much pain, not a single flower seemed to bloom from the corpse.\nInstead, the Sinners discover fruits borne on it.\n\nOne audibly swallows to drain their salivations.\nAn urge to know the taste of a fruit made fertile with a Sinner starts to grow.
   PL: Jak to w życiu bywa, mimo tak wielkiego cierpienia na trupie nie widać ani jednego kwiatu.\nZamiast kwiatów Grzesznicy znajdują jednak owoce.\n\nKtoś głośno przełknął ślinę.\nNagle budzi się pragnienie, by poznać sok owocu, który wyrósł, karmiąc się Grzesznikiem.
601. [Wydarzenie Anomalii [800104] — wstęp] 백설 선택지 4 뜰 예정
   źródło: AbEvents.json :: dataList[id=800104].prevDesc
   limit: do 120 znaków
   EN: 백설 선택지 4 뜰 예정
   PL: Śnieżka: tu pojawi się wybór 4
602. [Wydarzenie Anomalii [800104] — pytanie / działanie] 결국 열매를 향해 손을 뻗은 수감자가 있었다.\n어떤 수감자가 열매를 먹었는가?
   źródło: AbEvents.json :: dataList[id=800104].behaveDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A Sinner eventually reached for the fruit.\nWho among them took the bite?
   PL: W końcu jeden z Grzeszników sięgnął po owoc.\nKtóry Grzesznik go zjadł?
603. [Wydarzenie Anomalii [800104] — wariant 1 — wynik — sukces] {0} 수감자가 열매를 베어먹었다.\n혓바닥에 황홀경이 펼쳐진다.\n\n이제 다른 맛은 무미하게 느껴질 뿐이니 저주와 다를 바 없다.
   źródło: AbEvents.json :: dataList[id=800104].successDesc[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} took a bite out of the fruit.\nTheir tongue is doused in pure delight.\n\nYet it’s more of a curse, as no other flavor will ever again be able to rouse them.
   PL: Grzesznik {0} wgryzł się w owoc.\nNa języku rozlewa się ekstaza.\n\nOdtąd każdy inny smak wyda się mdły, więc to nic innego jak klątwa.
604. [Wydarzenie Anomalii [800104] — wariant 1 — wynik — porażka] 내부에서 수감자를 갉아먹기 시작한 것이 있었다.\n기껏해야 단내를 탐내는 벌레였을까 싶었지만 그보다는 좀 더 굴욕적인, 비열한 감정이었다.\n\n수감자는 주위를 둘러보았다.\n이제 수감자는 주위의 모든 것을 시기하고 스스로를 사랑하지 않게 되었다.
   źródło: AbEvents.json :: dataList[id=800104].failureDesc[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Something was eating away at the Sinner from the inside.\nIt was something more humiliating than a bug craving sweetness, no; it was an emotion, an ignoble feeling.\n\nThe Sinner looked around.\nThey were now envious of everything, no longer able to love themself.
   PL: Coś zaczęło toczyć Grzesznika od środka.\nMożna by pomyśleć, że to najwyżej robak łasy na słodycz, ale było to coś bardziej upokarzającego: nikczemne uczucie.\n\nGrzesznik rozejrzał się dookoła.\nOd tej pory zazdrości wszystkiemu wokół i nie potrafi już kochać samego siebie.

## Spotkanie z Anomalią [800105]: 백설선택지5 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

605. [Wydarzenie Anomalii [800105] — tytuł] 백설선택지5
   źródło: AbEvents.json :: dataList[id=800105].title
   limit: do 40 znaków
   EN: 백설선택지5
   PL: Śnieżka: wybór 5
606. [Wydarzenie Anomalii [800105] — opis wydarzenia] 수감자들은 그것의 얼굴을 쳐다보았어.\n그 속에 풍화된 기억을 쳐다보았지.\n\n벌레들이 좀 먹었던 구멍을 바라보았어.\n\n사과가 가장 절정일 때는 새빨갛게 익었을 때가 아니야.\n산화되고 갈라지고 쪼그라들어 주위에 보잘것 없는 생명체들을 끌어당길 때,\n그 때 사과는 황홀기야.\n\n수감자들은 지금이 사과를 떨어뜨릴 시기라는 걸 알았어.
   źródło: AbEvents.json :: dataList[id=800105].eventDesc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Sinners peered at its face.\nThey gazed upon the weathered memories within…\n\nDown to the holes left by pests.\n\nAn apple does not culminate when it ripens to a glossy red.\nWhen the apple browns, cracks, shrivels, and attracts lowly creatures…\nThat is when it has met its golden bliss.\n\nThe Sinners knew now was the time to bring the apple to the earth.
   PL: Grzesznicy wpatrywali się w jego oblicze.\nW zwietrzałe w nim wspomnienia.\n\nW dziury wygryzione przez robaki.\n\nJabłko nie osiąga szczytu wtedy, gdy dojrzeje do szkarłatu.\nGdy brązowieje, pęka i marszczy się, wabiąc nędzne stworzenia,\nwtedy jabłko przeżywa swoją ekstazę.\n\nGrzesznicy wiedzieli, że nadeszła pora, by strącić jabłko.
607. [Wydarzenie Anomalii [800105] — wstęp] 사과가 다시 생겨났어.\n완전히 파괴할 수 있는 방법은 없을까?
   źródło: AbEvents.json :: dataList[id=800105].prevDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The fruit was borne again.\nMaybe this is a chance to destroy it once and for all?
   PL: Jabłko odrosło.\nCzy nie ma sposobu, by zniszczyć je doszczętnie?
608. [Wydarzenie Anomalii [800105] — pytanie / działanie] 사과를 노리기 쉬워졌어.\n황홀기를 맞이한 사과를 떨어뜨릴 수감자는 누구일까?
   źródło: AbEvents.json :: dataList[id=800105].behaveDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The apple is open for attack.\nWho was the Sinner to bring down the apple in its moment of bliss?
   PL: Jabłko łatwiej teraz trafić.\nKtóry Grzesznik strąci jabłko w chwili jego ekstazy?
609. [Wydarzenie Anomalii [800105] — wariant 1 — wynik — sukces] {0} 수감자가 사과를 떨어뜨렸어.\n추락하는 소리는 둔탁했지.\n\n열매 안에 과즙이 아닌 허무가 채워진 건 오래전이기 때문이야.\n이 공격으로나마 수감자들은 순간이나마 한숨 돌릴 수 있게 되었어.
   źródło: AbEvents.json :: dataList[id=800105].successDesc[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} brought the apple to the ground.\nThe fall left a dull thud.\n\nThe fruit was emptied of its lifeblood long ago; only futility remained.\nThis attack allowed the Sinners a brief moment of respite.
   PL: Grzesznik {0} strącił jabłko.\nUpadło z głuchym łoskotem.\n\nBo owoc od dawna wypełnia nie sok, lecz pustka.\nDzięki temu ciosowi Grzesznicy choć na chwilę mogą odetchnąć.
610. [Wydarzenie Anomalii [800105] — wariant 1 — wynik — porażka] {0} 수감자는 사과를 떨어뜨리지 못했어.\n빗나간 건 수감자의 흔들렸던 마음 탓일게 분명해.\n\n마음이란 건 얄팍하지.\n누구나 어느 한 구석엔 스스로를 보잘 것 없는 것으로 생각하는 열등감이 있기 마련.
   źródło: AbEvents.json :: dataList[id=800105].failureDesc[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} could not strike the apple.\nIt must have been the Sinner’s wavering heart that caused them to falter.\n\nThe mind is such a superficial thing.\nIn any mind, you will find a sense of inferiority that likes to belittle the self.
   PL: Grzesznikowi {0} nie udało się strącić jabłka.\nChybił, bez wątpienia przez rozchwiane serce.\n\nSerce to rzecz płytka.\nKażdy w jakimś zakątku duszy nosi poczucie niższości, które każe mu uważać się za nic niewartego.
611. [Dziennik wyniku [800105_whitesnow_success_1_1] — tekst] <color=#ebcaa2>[{0}]</color> <color=#f8c200>부위 파괴!</color>
   źródło: AbEventsResultLog.json :: dataList[id=800105_whitesnow_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#f8c200>, {0}
   EN: The <color=#ebcaa2>[{0}]</color> <color=#f8c200>got broken!</color>
   PL: <color=#ebcaa2>[{0}]:</color> <color=#f8c200>część zniszczona!</color>
612. [Dziennik wyniku [800105_whitesnow_success_1_2] — tekst] <color=#ebcaa2>[{0}]가 흐트러짐</color>
   źródło: AbEventsResultLog.json :: dataList[id=800105_whitesnow_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}
   EN: <color=#ebcaa2>[{0}] got Staggered!</color>
   PL: <color=#ebcaa2>[{0}] wpada w stan przełamania</color>
613. [Dziennik wyniku [800105_whitesnow_failure_1_1] — tekst] <color=#ebcaa2>아무 일도 일어나지 않았다.</color>
   źródło: AbEventsResultLog.json :: dataList[id=800105_whitesnow_failure_1_1].content
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [800801]: 구더기사과선택지1 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

614. [Wydarzenie Anomalii [800801] — tytuł] 구더기사과선택지1
   źródło: AbEvents.json :: dataList[id=800801].title
   limit: do 40 znaków
   EN: 구더기사과선택지1
   PL: Robaczywe Jabłko: wybór 1
615. [Wydarzenie Anomalii [800801] — opis wydarzenia] 사과의 몸통이 부서지고, 날뛰던 과실은 잠잠해졌어.\n정말 황금 가지가 저 안에 있을까?\n\n'제가 가서 확인해 볼게요!'\n\n유리가 말했어.\n벌레 팔을 가진 수감자는 무언가 안절부절한 모양이야.\n자신도 가야 한다고 말하고 싶은 걸까?
   źródło: AbEvents.json :: dataList[id=800801].eventDesc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The apple’s body broke, and the raging fruit still grew.\nCould the Golden Bough really be in there?\n\n“I’ll go check it out!”\nYuri said to the others.\n\nThe Sinner with a bug’s arm seems nervous about this.\nDoes he want to go with her, perhaps?
   PL: Korpus jabłka pękł, a szalejący owoc ucichł.\nCzy naprawdę jest w nim Złota Gałąź?\n\n‘Pójdę sprawdzić!’\n\npowiedziała Yuri.\nGrzesznik z robaczą ręką wygląda na czymś zaniepokojonego.\nCzyżby chciał powiedzieć, że też musi iść?
616. [Wydarzenie Anomalii [800801] — wstęp] 황금가지는 사과의 몸통 안에 숨어있지 않을까?
   źródło: AbEvents.json :: dataList[id=800801].prevDesc
   limit: do 120 znaków
   EN: Maybe the Golden Bough lies inside the apple?
   PL: Może Złota Gałąź ukrywa się w korpusie jabłka?
617. [Wydarzenie Anomalii [800801] — pytanie / działanie] 유리 혼자 저 안으로 보낼 수는 없어.\n어떤 수감자가 유리를 지켜낼 수 있을까?
   źródło: AbEvents.json :: dataList[id=800801].behaveDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can’t just send Yuri out there alone.\nWhat Sinner will be able to keep her safe?
   PL: Nie można posłać tam Yuri samej.\nKtóry Grzesznik zdoła ją ochronić?
618. [Wydarzenie Anomalii [800801] — wariant 1 — wynik — sukces] 잠잠했던 과실의 균열이 금방이라도 덮칠 듯이 들썩였어.\n\n{0} 수감자는 도망쳤지만, 같이 간 유리는 그러지 못했던 것 같아.\n과육은 순식간에 녹아서 새로운 몸통을 만들어 버렸어.\n\n너무 죄책감을 가지지는 마. 두 명 보다는 한 명이 낫잖아.
   źródło: AbEvents.json :: dataList[id=800801].successDesc[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The fruit’s cracked shell suddenly began to rattle as if it would jump at any moment.\n\n{0} managed to escape, but it seems Yuri couldn’t.\nThe fruit’s flesh melted to form a new body.\n\nDon’t feel too guilty about it. One lost life is better than two.
   PL: Pęknięcia uciszonego owocu zadrgały, jakby lada chwila miały się na nich rzucić.\n\nGrzesznik {0} zdołał uciec, ale Yuri chyba już nie.\nMiąższ w mgnieniu oka się roztopił i utworzył nowy korpus.\n\nNie obwiniaj się za bardzo. Lepiej stracić jedną osobę niż dwie.
619. [Wydarzenie Anomalii [800801] — wariant 1 — wynik — porażka] 잠잠했던 과실의 균열이 금방이라도 덮칠 듯이 들썩였어.\n\n{0} 수감자는 조사에 집중한 나머지 눈치채는 게 늦었던 것 같아.\n다행히 도망은 쳤지만, 큰 상처를 입을 수 밖에 없었어.\n\n같이 간 유리는 그 보다 더 늦었어. 이미 과육은 그녀와 함께 순식간에 녹아서 새로운 몸통을 만들어 버렸지.\n\n안타깝지만 어쩔 수 없어. 우리도 다친 사람이 생겼는 걸.
   źródło: AbEvents.json :: dataList[id=800801].failureDesc[#0]
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The fruit’s cracked shell suddenly began to rattle as if it would jump at any moment.\n\n{0} was too occupied to notice it in time.\nThey managed to get away but ended up injured.\n\nYuri was even later to notice. The fruit’s flesh had already melted with her to form a new body.\n\nIt’s unfortunate, but there’s nothing we can do about it. One of our own got hurt, too.
   PL: Pęknięcia uciszonego owocu zadrgały, jakby lada chwila miały się na nich rzucić.\n\nGrzesznik {0} chyba tak się skupił na oględzinach, że zauważył to za późno.\nNa szczęście zdołał uciec, ale nie obeszło się bez poważnych ran.\n\nYuri, która poszła razem z Grzesznikiem, spóźniła się jeszcze bardziej. Miąższ w mgnieniu oka roztopił się razem z nią i utworzył nowy korpus.\n\nSzkoda, ale nic się nie da zrobić. U nas też ktoś został ranny.
620. [Dziennik wyniku [800801_muckwormedapple_success_1_1] — tekst] <color=#ebcaa2>황금빛의 사과가 새로운 몸통을 만들었다!</color>
   źródło: AbEventsResultLog.json :: dataList[id=800801_muckwormedapple_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>The Golden Apple formed a new body!</color>
   PL: <color=#ebcaa2>Złote Jabłko utworzyło nowy korpus!</color>
621. [Dziennik wyniku [800801_muckwormedapple_failure_1_1] — tekst] {0}의</color> <color=#e30000>체력 - {1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800801_muckwormedapple_failure_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: </color>, <color=#e30000>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> <color=#e30000>loses [{1}] HP.</color>
   PL: {0}:</color> <color=#e30000>HP - {1}</color>
622. [Dziennik wyniku [800801_muckwormedapple_failure_1_2] — tekst] {0}의 모든 부위가</color> %{1}턴 동안 {2} {3}/%를 얻음.</color>
   źródło: AbEventsResultLog.json :: dataList[id=800801_muckwormedapple_failure_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: </color>, {0}, {1}, {2}, {3}
   EN: All of [{0}]’s parts gain %{3} {2} for {1} turn(s)/%.
   PL: Wszystkie części {0} zyskują</color> %{2} {3} (tury: {1})/%.</color>
623. [Dziennik wyniku [800801_muckwormedapple_failure_1_3] — tekst] <color=#ebcaa2>황금빛의 사과가 새로운 몸통을 만들었다!</color>
   źródło: AbEventsResultLog.json :: dataList[id=800801_muckwormedapple_failure_1_3].content
   (powtórzenie elementu 620 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [800201]: 800201 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

624. [Wydarzenie Anomalii [800201] — wstęp] 환상체가 많이 화난 것 같아.\n무언가를 바라는 것 같은데, 무얼 주어야 할까?
   źródło: AbEvents.json :: dataList[id=800201].prevDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Abnormality looks upset.\nIt seems to want something, but what should we give?
   PL: Anomalia chyba bardzo się rozgniewała.\nWygląda, jakby czegoś chciała. Co by jej dać?
625. [Dziennik wyniku [800201_aztec_circle_1_1] — tekst] <color=#ebcaa2>[{0}]의 모든 부위가</color> %[{1}] {2}/%<color=#ebcaa2>을 얻음.</color>
   źródło: AbEventsResultLog.json :: dataList[id=800201_aztec_circle_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>All of [{0}]’s parts</color> <color=#ebcaa2>gain</color> %{2} [{1}]/%.
   PL: <color=#ebcaa2>Wszystkie części [{0}] zyskują</color> %[{1}] {2}/%<color=#ebcaa2>.</color>

## Spotkanie z Anomalią [800202]: 아즈텍원판선택지2 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

626. [Wydarzenie Anomalii [800202] — tytuł] 아즈텍원판선택지2
   źródło: AbEvents.json :: dataList[id=800202].title
   limit: do 40 znaków
   EN: 아즈텍원판선택지2
   PL: Aztecki dysk: wybór 2
627. [Wydarzenie Anomalii [800202] — opis wydarzenia] 토우 대신에 수감자를 보내야 할 것 같아.
   źródło: AbEvents.json :: dataList[id=800202].eventDesc
   limit: do 120 znaków
   EN: It looks like one of the Sinners will have to do a clay doll’s job.
   PL: Chyba zamiast glinianej lalki trzeba będzie posłać Grzesznika.
628. [Wydarzenie Anomalii [800202] — pytanie / działanie] 환상체가 좋아할 만한 사람이 있을까?
   źródło: AbEvents.json :: dataList[id=800202].behaveDesc
   limit: do 120 znaków
   EN: Who would appease the Abnormality?
   PL: Czy jest tu ktoś, kto przypadnie Anomalii do gustu?
629. [Wydarzenie Anomalii [800202] — wariant 1 — wynik — sukces] {0} 수감자의 피는 신선했던 것 같아.\n만족한 환상체가 잠시 나마 온순해졌어.
   źródło: AbEvents.json :: dataList[id=800202].successDesc[#0]
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: It appears that {0}’s blood was fresh enough.\nSatiated, the Abnormality calmed down for a moment.
   PL: Krew Grzesznika {0} była chyba świeża.\nZadowolona Anomalia choć na chwilę się uspokoiła.
630. [Wydarzenie Anomalii [800202] — wariant 1 — wynik — porażka] {0} 수감자의 피가 마음에 들지 않았나 봐.\n환상체는 화가 더 심해진 것 같아.
   źródło: AbEvents.json :: dataList[id=800202].failureDesc[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: It didn’t seem to like {0}’s blood.\nThe Abnormality looks even madder than before.
   PL: Krew Grzesznika {0} chyba jej nie zasmakowała.\nAnomalia rozgniewała się jeszcze bardziej.
631. [Dziennik wyniku [800202_aztec_circle_success_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 - {1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800202_aztec_circle_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> <color=#e30000>loses {1} HP.</color>
   PL: <color=#ebcaa2>[{0}]:</color> <color=#e30000>HP - {1}</color>
632. [Dziennik wyniku [800202_aztec_circle_success_1_2] — tekst] <color=#ebcaa2>[{0}]의 모든 부위가</color> %[{1}] {2}/%<color=#ebcaa2>을 얻음.</color>
   źródło: AbEventsResultLog.json :: dataList[id=800202_aztec_circle_success_1_2].content
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
633. [Dziennik wyniku [800202_aztec_circle_failure_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800202_aztec_circle_failure_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> <color=#e30000>loses {1} HP.</color>
   PL: <color=#ebcaa2>[{0}]:</color> <color=#e30000>HP -{1}</color>
634. [Dziennik wyniku [800202_aztec_circle_failure_1_2] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#fe4b48>정신력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800202_aztec_circle_failure_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#fe4b48>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> <color=#fe4b48>loses {1} SP.</color>
   PL: <color=#ebcaa2>[{0}]:</color> <color=#fe4b48>Poczytalność -{1}</color>
635. [Dziennik wyniku [800202_aztec_circle_failure_1_3] — tekst] <color=#ebcaa2>[{0}]의 모든 부위가</color> %[{1}] {2}, [{3}] {4}/%<color=#ebcaa2>을 얻음.</color>
   źródło: AbEventsResultLog.json :: dataList[id=800202_aztec_circle_failure_1_3].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}, {3}, {4}
   EN: <color=#ebcaa2>All of [{0}]’s parts</color> <color=#ebcaa2>gain</color> %{2} [{1}] and {4} [{3}]/%.
   PL: <color=#ebcaa2>Wszystkie części [{0}] zyskują</color> %[{1}] {2}, [{3}] {4}/%<color=#ebcaa2>.</color>

## Spotkanie z Anomalią [800203]: 800203 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

636. [Wydarzenie Anomalii [800203] — wstęp] 환상체의 불꽃이 모두를 힘들게 만들고 있어.\n화를 잠재우기 위해선, 역시 무언가를 주어야만 할 것 같아.
   źródło: AbEvents.json :: dataList[id=800203].prevDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The heat of the Abnormality is wearing everyone down.\nWe’ll have to make an offering to calm its wrath.
   PL: Płomienie Anomalii wszystkich wyczerpują.\nŻeby uśmierzyć jej gniew, chyba jednak trzeba będzie coś jej dać.
637. [Dziennik wyniku [800203_aztec_circle_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800203_aztec_circle_1_1].content
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
638. [Dziennik wyniku [800203_aztec_circle_1_2] — tekst] <color=#ebcaa2>[{0}]의 [{1}]</color> <color=#e30000>효과 소멸</color>
   źródło: AbEventsResultLog.json :: dataList[id=800203_aztec_circle_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}, {1}
   EN: <color=#ebcaa2>[{1}] of [{0}]</color> <color=#e30000>expired.</color>
   PL: <color=#ebcaa2>[{0}]: efekt [{1}]</color> <color=#e30000>wygasł</color>

## Spotkanie z Anomalią [800204]: 아즈텍원판선택지4 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

639. [Wydarzenie Anomalii [800204] — tytuł] 아즈텍원판선택지4
   źródło: AbEvents.json :: dataList[id=800204].title
   limit: do 40 znaków
   EN: 아즈텍원판선택지4
   PL: Aztecki dysk: wybór 4
640. [Wydarzenie Anomalii [800204] — opis wydarzenia] 토우 대신에 수감자를 보내야 할 것 같아.
   źródło: AbEvents.json :: dataList[id=800204].eventDesc
   (powtórzenie elementu 627 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [Wydarzenie Anomalii [800204] — pytanie / działanie] 이 중 가장 얼어붙은 마음을 가진 사람은 누구일까?
   źródło: AbEvents.json :: dataList[id=800204].behaveDesc
   limit: do 120 znaków
   EN: Whose heart would be the coldest among them?
   PL: Kto z nich ma najbardziej skute lodem serce?
642. [Wydarzenie Anomalii [800204] — wariant 1 — wynik — sukces] {0} 수감자가 환상체의 불꽃을 식혀주었어.\n불꽃이 자그맣게 사그라들었어.
   źródło: AbEvents.json :: dataList[id=800204].successDesc[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} was able to cool the Abnormality’s fervor.\nThe flame shrunk to a flicker.
   PL: Grzesznik {0} ostudził płomienie Anomalii.\nOgień przygasł do małego płomyka.
643. [Wydarzenie Anomalii [800204] — wariant 1 — wynik — porażka] {0} 수감자는 우리의 생각보다 따뜻한 사람이었나 봐.\n환상체는 아까보다 뜨거운 불꽃을 내뿜고 있어.
   źródło: AbEvents.json :: dataList[id=800204].failureDesc[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Maybe {0} was warmer than we thought.\nThe Abnormality’s belching an even fiercer flame now.
   PL: Grzesznik {0} był chyba cieplejszy, niż myśleliśmy.\nAnomalia bucha teraz jeszcze gorętszym płomieniem.
644. [Dziennik wyniku [800204_aztec_circle_success_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800204_aztec_circle_success_1_1].content
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [Dziennik wyniku [800204_aztec_circle_success_1_2] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800204_aztec_circle_success_1_2].content
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
646. [Dziennik wyniku [800204_aztec_circle_success_1_3] — tekst] <color=#ebcaa2>[{0}]의 [{1}]</color> <color=#e30000>효과 소멸</color>
   źródło: AbEventsResultLog.json :: dataList[id=800204_aztec_circle_success_1_3].content
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [Dziennik wyniku [800204_aztec_circle_failure_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800204_aztec_circle_failure_1_1].content
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
648. [Dziennik wyniku [800204_aztec_circle_failure_1_2] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#fe4b48>정신력 - {1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800204_aztec_circle_failure_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#fe4b48>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> <color=#fe4b48>loses {1} SP.</color>
   PL: <color=#ebcaa2>[{0}]:</color> <color=#fe4b48>Poczytalność - {1}</color>
649. [Dziennik wyniku [800204_aztec_circle_failure_1_3] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800204_aztec_circle_failure_1_3].content
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
650. [Dziennik wyniku [800204_aztec_circle_failure_1_4] — tekst] <color=#ebcaa2>모든 수감자들에게</color> %[{0}] {1}/% <color=#ebcaa2>부여</color>
   źródło: AbEventsResultLog.json :: dataList[id=800204_aztec_circle_failure_1_4].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}
   EN: %{1} [{0}]/% <color=#ebcaa2>applied</color> to <color=#ebcaa2>all Sinners.</color>
   PL: <color=#ebcaa2>Wszystkim Grzesznikom</color> <color=#ebcaa2>nadano</color> %[{0}] {1}/%

## Spotkanie z Anomalią [800205]: 800205 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

651. [Wydarzenie Anomalii [800205] — wstęp] 위험한 빛이 느껴져.
   źródło: AbEvents.json :: dataList[id=800205].prevDesc
   limit: do 120 znaków
   EN: You sense a dangerous glow.
   PL: Wyczuwasz niebezpieczny blask.
652. [Wydarzenie Anomalii [800205] — pytanie / działanie] 별들이 반짝이고 있어.\n별빛이 반짝이면 모두의 눈을 앗아가 버릴 거야.\n별들은 어떤 선물을 좋아할까?
   źródło: AbEvents.json :: dataList[id=800205].behaveDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The stars are twinkling.\nWhen they shine, they’ll rob us all of our sight.\nWhat gift would the stars like?
   PL: Gwiazdy migoczą.\nGdy rozbłysną, odbiorą wszystkim wzrok.\nJaki prezent spodobałby się gwiazdom?

## Spotkanie z Anomalią [800206]: 아즈텍원판선택지6 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

653. [Wydarzenie Anomalii [800206] — tytuł] 아즈텍원판선택지6
   źródło: AbEvents.json :: dataList[id=800206].title
   limit: do 40 znaków
   EN: 아즈텍원판선택지6
   PL: Aztecki dysk: wybór 6
654. [Wydarzenie Anomalii [800206] — opis wydarzenia] 토우 대신에 수감자를 보내야 할 것 같아.
   źródło: AbEvents.json :: dataList[id=800206].eventDesc
   (powtórzenie elementu 627 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
655. [Wydarzenie Anomalii [800206] — pytanie / działanie] 별들을 재울 수 있는 목소리를 가진 사람이 있을까?
   źródło: AbEvents.json :: dataList[id=800206].behaveDesc
   limit: do 120 znaków
   EN: Whose voice could lull the stars to sleep?
   PL: Czy ktoś ma głos, który ukołysze gwiazdy do snu?
656. [Wydarzenie Anomalii [800206] — wariant 1 — wynik — sukces] {0} 수감자의 자장가에 별들이 깊은 잠에 빠진 것 같아.\n당분간은 별빛이 우리에게 관심을 두진 않을 거야.
   źródło: AbEvents.json :: dataList[id=800206].successDesc[#0]
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0}’s lullaby brought the stars into a deep slumber.\nTheir starlight will leave us be for a while.
   PL: Przy kołysance Grzesznika {0} gwiazdy chyba zapadły w głęboki sen.\nPrzez jakiś czas ich blask nie będzie się nami interesował.
657. [Wydarzenie Anomalii [800206] — wariant 1 — wynik — porażka] {0} 수감자의 자장가는 오히려 별을 깨우고 말았어.\n별들은 우리에게 벌을 내리려는 것 같아.\n\n상상할 수도 없이 눈부신 빛이 모두의 눈을 태워버리겠지.\n어쩌면 타버린 눈 앞에 우주가 펼쳐져 있을지도 모르겠네.
   źródło: AbEvents.json :: dataList[id=800206].failureDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0}’s lullaby ended up waking the stars.\nIt appears that they are about to punish us.\n\nAn unimaginably bright flash will burn all of our eyes.\nPerhaps the cosmos will reveal itself before our scorched sockets.
   PL: Kołysanka Grzesznika {0} zamiast uśpić, obudziła gwiazdy.\nChyba chcą nas ukarać.\n\nNiewyobrażalnie oślepiający blask wypali wszystkim oczy.\nKto wie, może przed wypalonymi oczami roztoczy się kosmos.
658. [Dziennik wyniku [800206_aztec_circle_success_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800206_aztec_circle_success_1_1].content
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
659. [Dziennik wyniku [800206_aztec_circle_success_1_2] — tekst] <color=#ebcaa2>모든 수감자의</color> <color=#fe4b48>정신력 -{0}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800206_aztec_circle_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#fe4b48>, {0}
   EN: <color=#ebcaa2>All Sinners</color> <color=#fe4b48>lose {0} SP.</color>
   PL: <color=#ebcaa2>Wszyscy Grzesznicy:</color> <color=#fe4b48>Poczytalność -{0}</color>
660. [Dziennik wyniku [800206_aztec_circle_success_1_3] — tekst] <color=#ebcaa2>환상체 제압 완료</color>
   źródło: AbEventsResultLog.json :: dataList[id=800206_aztec_circle_success_1_3].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Abnormality Suppressed!</color>
   PL: <color=#ebcaa2>Anomalia stłumiona</color>
661. [Dziennik wyniku [800206_aztec_circle_failure_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800206_aztec_circle_failure_1_1].content
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
662. [Dziennik wyniku [800206_aztec_circle_failure_1_2] — tekst] <color=#ebcaa2>모든 수감자의</color> <color=#fe4b48>정신력 -{0}</color>
   źródło: AbEventsResultLog.json :: dataList[id=800206_aztec_circle_failure_1_2].content
   (powtórzenie elementu 659 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [Dziennik wyniku [800206_aztec_circle_failure_1_3] — tekst] <color=#ebcaa2>[{0}]의 모든 부위가</color> %[{1}] {2}, [{3}] {4}/%<color=#ebcaa2>을 얻음.</color>
   źródło: AbEventsResultLog.json :: dataList[id=800206_aztec_circle_failure_1_3].content
   (powtórzenie elementu 635 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [801201]: 801201 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

664. [Wydarzenie Anomalii [801201] — wstęp] 놈을 쓰러뜨렸는데 다시 살아났어. 이게 어떻게 된 일이지?
   źródło: AbEvents.json :: dataList[id=801201].prevDesc
   limit: do 120 znaków
   EN: You defeated the enemy, but now it’s back up. What’s going on?
   PL: Powaliliśmy drania, a on znów wstał. Jak to możliwe?
665. [Dziennik wyniku [801201_reinforcedHuman_1_1] — tekst] <color=#ebcaa2>공장을 조사하기로 했다.</color>
   źródło: AbEventsResultLog.json :: dataList[id=801201_reinforcedHuman_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Investigating the factory…</color>
   PL: <color=#ebcaa2>Postanowiliśmy zbadać fabrykę.</color>
666. [Dziennik wyniku [801201_reinforcedHuman_1_2] — tekst] <color=#ebcaa2>공장을 조사하지 않기로 했다.</color>
   źródło: AbEventsResultLog.json :: dataList[id=801201_reinforcedHuman_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>We decided against investigating the factory.</color>
   PL: <color=#ebcaa2>Postanowiliśmy nie badać fabryki.</color>

## Spotkanie z Anomalią [801202]: 801202 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

667. [Wydarzenie Anomalii [801202] — wstęp] 제일 큰 놈을 노려!
   źródło: AbEvents.json :: dataList[id=801202].prevDesc
   limit: do 120 znaków
   EN: Go for the Big One!
   PL: Celujcie w największego!
668. [Dziennik wyniku [801202_reinforcedHuman_1_1] — tekst] <color=#ebcaa2>'그렇다'버튼을 눌렀다.</color>
   źródło: AbEventsResultLog.json :: dataList[id=801202_reinforcedHuman_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Pressed “Yes”.</color>
   PL: <color=#ebcaa2>Naciśnięto przycisk ‘Tak’.</color>
669. [Dziennik wyniku [801202_reinforcedHuman_2_1] — tekst] <color=#ebcaa2>'아니다'버튼을 눌렀다.</color>
   źródło: AbEventsResultLog.json :: dataList[id=801202_reinforcedHuman_2_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>Pressed “No”.</color>
   PL: <color=#ebcaa2>Naciśnięto przycisk ‘Nie’.</color>
670. [Dziennik wyniku [801202_reinforcedHuman_1_2_1] — tekst] <color=#ebcaa2>모든 인격의</color> <color=#e30000>체력 -{0}</color>
   źródło: AbEventsResultLog.json :: dataList[id=801202_reinforcedHuman_1_2_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}
   EN: <color=#ebcaa2>All Identities</color> <color=#e30000>lose {0} HP.</color>
   PL: <color=#ebcaa2>Wszystkie Tożsamości:</color> <color=#e30000>HP -{0}</color>
671. [Dziennik wyniku [801202_reinforcedHuman_1_2_2] — tekst] <color=#ebcaa2>모든 적의 강화공장가동 패시브</color> <color=#e30000>소멸</color>
   źródło: AbEventsResultLog.json :: dataList[id=801202_reinforcedHuman_1_2_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>
   EN: <color=#ebcaa2>All the Cyborgs</color> <color=#e30000>have lost</color> <color=#ebcaa2>their [Upgrade Factory at Work] Passives!</color>
   PL: <color=#ebcaa2>Wszyscy wrogowie: pasywka ‘Fabryka ulepszeń w ruchu’</color> <color=#e30000>znika</color>
672. [Dziennik wyniku [801202_reinforcedHuman_2_2] — tekst] <color=#ebcaa2>모든 적의 강화공장가동 패시브</color> <color=#e30000>소멸</color>
   źródło: AbEventsResultLog.json :: dataList[id=801202_reinforcedHuman_2_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>
   EN: <color=#ebcaa2>All enemies</color> <color=#e30000>have lost</color> <color=#ebcaa2>their [Upgrade Factory at Work] Passives!</color>
   PL: <color=#ebcaa2>Wszyscy wrogowie: pasywka ‘Fabryka ulepszeń w ruchu’</color> <color=#e30000>znika</color>

## Spotkanie z Anomalią [801501]: 801501 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

673. [Wydarzenie Anomalii [801501] — wstęp] 분홍빛 리본이 둥실거리며 다가오고 있어.
   źródło: AbEvents.json :: dataList[id=801501].prevDesc
   limit: do 120 znaków
   EN: Strips of pink ribbons float this way.
   PL: Różowe wstążki unoszą się i płyną w naszą stronę.

## Spotkanie z Anomalią [801502]: 분홍신선택지2 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

674. [Wydarzenie Anomalii [801502] — tytuł] 분홍신선택지2
   źródło: AbEvents.json :: dataList[id=801502].title
   limit: do 40 znaków
   EN: 분홍신선택지2
   PL: Różowe Trzewiki: wybór 2
675. [Wydarzenie Anomalii [801502] — opis wydarzenia] 욕망으로 얽힌 매듭을 풀어야해.
   źródło: AbEvents.json :: dataList[id=801502].eventDesc
   limit: do 120 znaków
   EN: The knot of desires must be undone.
   PL: Trzeba rozsupłać węzeł splątany z żądz.
676. [Wydarzenie Anomalii [801502] — wstęp] ‘정신을 차려! 그게 하는 말은 전부 거짓말이야!'\n\n누군가가 외쳤어.\n\n그 덕에 그 리본 사이사이에 매달려있던 건 탐욕이었다는 걸 알 수 있었지.\n욕망으로 얽힌 저 매듭을 풀어야만 해.
   źródło: AbEvents.json :: dataList[id=801502].prevDesc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Snap out of it! Whatever it’s telling you, it’s all lies!”\n\nSomeone shouted.\n\nThanks to that warning, you realized that baubles of greed adorned the ribbons.\nYou have to untie the desire-laden knot.
   PL: ‘Opamiętaj się! Wszystko, co to mówi, to kłamstwa!’\n\nktoś krzyknął.\n\nDzięki temu można było dostrzec, że między wstążkami wisiała chciwość.\nTrzeba rozsupłać ten węzeł splątany z żądz.
677. [Wydarzenie Anomalii [801502] — pytanie / działanie] 누가 매듭을 풀어낼 수 있을까?
   źródło: AbEvents.json :: dataList[id=801502].behaveDesc
   limit: do 120 znaków
   EN: Who can undo the knot?
   PL: Kto zdoła rozsupłać węzeł?
678. [Wydarzenie Anomalii [801502] — wariant 1 — wynik — sukces] '아아…'\n\n'머리가 깨질 듯이 아파요.'\n\n'으… 좋았는데.'\n\n모두를 휘감고 있던 리본이 마치 녹아내리듯 흩어져 사라졌어.\n\n'자유야! 자유!'\n\n들어본 적 없는 소리가 어디선가 들리는 것 같지만, 우선은 수감자들의 관리에 집중해야 해.
   źródło: AbEvents.json :: dataList[id=801502].successDesc[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Aargh…”\n\n“My head is pounding.”\n\n“Nnh… Was just getting good.”\n\nThe ribbons binding the team scattered and melted away.\n\n“Freedom! Freeness!”\n\nAn unfamiliar voice reaches your ears, but for now, you should help the Sinners recover first.
   PL: ‘Aaach…’\n\n‘Głowa mi pęka.’\n\n‘Uch… a było tak przyjemnie.’\n\nWstążki, które oplatały wszystkich, rozpierzchły się i zniknęły, jakby się rozpuściły.\n\n‘Wolność! Wolność!’\n\nSkądś chyba dobiega nieznajomy głos, ale najpierw trzeba zająć się Grzesznikami.
679. [Wydarzenie Anomalii [801502] — wariant 1 — wynik — porażka] 분홍색 리본은, 결국 모두를 옭아맸어.\n이제는 아무런 생각도, 저항도 할 수 없을 것만 같아.\n\n아마도…\n\n영원히, 벗어날 수 없을 것 같아.
   źródło: AbEvents.json :: dataList[id=801502].failureDesc[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The pink ribbons ended up enshrouding everyone.\nYou can’t find the strength to resist, or even think.\n\nIt seems…\n\nYou’ll be forever unable to escape.
   PL: Różowe wstążki w końcu oplotły wszystkich.\nChyba nie da się już ani myśleć, ani stawiać oporu.\n\nPewnie…\n\nnie uda się z nich wyrwać już nigdy.
680. [Dziennik wyniku [801502_pinkshoe_success_1_1] — tekst] <color=#ebcaa2>남은 턴동안 모든 적에게</color> %[{0}] {1} , [{2}] {3}/% <color=#ebcaa2>부여</color>
   źródło: AbEventsResultLog.json :: dataList[id=801502_pinkshoe_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}, {3}
   EN: <color=#ebcaa2>For the remaining turns, all enemies</color> <color=#ebcaa2>gain</color> %{1} [{0}] and {3} [{2}]/%.
   PL: <color=#ebcaa2>Przez pozostałe tury wszystkim wrogom</color> <color=#ebcaa2>nadano</color> %[{0}] {1}, [{2}] {3}/%
681. [Dziennik wyniku [801502_pinkshoe_success_1_2] — tekst] <color=#ebcaa2>모든 적이 더이상 [{0}]가 되지 않음</color>
   źródło: AbEventsResultLog.json :: dataList[id=801502_pinkshoe_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}
   EN: <color=#ebcaa2>All enemies will no longer become [{0}].</color>
   PL: <color=#ebcaa2>Wrogowie nie mogą już wejść w stan [{0}]</color>
682. [Dziennik wyniku [801502_pinkshoe_failure_1_1] — tekst] <color=#ebcaa2>모든 아군의</color> <color=#e30000>체력 -{0}</color>
   źródło: AbEventsResultLog.json :: dataList[id=801502_pinkshoe_failure_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}
   EN: <color=#ebcaa2>All allies</color> <color=#e30000>lose {0} HP.</color>
   PL: <color=#ebcaa2>Wszyscy sojusznicy:</color> <color=#e30000>HP -{0}</color>
683. [Dziennik wyniku [801502_pinkshoe_failure_1_2] — tekst] <color=#ebcaa2>모든 아군이</color> %[{0}] {1}/%<color=#ebcaa2>를 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=801502_pinkshoe_failure_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}
   EN: <color=#ebcaa2>All allies</color> <color=#ebcaa2>gain</color> %{1} [{0}]/%.
   PL: <color=#ebcaa2>Wszyscy sojusznicy zyskują</color> %[{0}] {1}/%<color=#ebcaa2>.</color>
684. [Dziennik wyniku [801502_pinkshoe_failure_1_3] — tekst] <color=#ebcaa2>모든 적이 %[{0}]/%가 됨</color>
   źródło: AbEventsResultLog.json :: dataList[id=801502_pinkshoe_failure_1_3].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}
   EN: <color=#ebcaa2>All enemies become %[{0}]/%.</color>
   PL: <color=#ebcaa2>Wszyscy wrogowie wchodzą w stan %[{0}]/%</color>

## Spotkanie z Anomalią [10100201]: Eternal Rest (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

685. [Wydarzenie Anomalii [10100201] — tytuł] 영원한 해방
   źródło: AbEvents.json :: dataList[id=10100201].title
   limit: do 40 znaków
   EN: Eternal Rest
   PL: Wieczne wyzwolenie
686. [Wydarzenie Anomalii [10100201] — opis wydarzenia] 군인 한 명이 폭발한 잔해에 깔려서 신음 하고 있다.\n\n'제발 죽여주세요… 너무 아파요.'\n\n이자를 그냥 두고 갈 수는 없을 것 같다.
   źródło: AbEvents.json :: dataList[id=10100201].eventDesc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A soldier was crushed under rubble, gasping in agony.\n\n“Please just kill me… It hurts too much.”\n\nYou can’t ignore this person.
   PL: Przygnieciony gruzem po wybuchu żołnierz jęczy z bólu.\n\n“Błagam, zabijcie mnie… Tak bardzo boli.”\n\nNie możemy go tak po prostu zostawić.
687. [Wydarzenie Anomalii [10100201] — pytanie / działanie] 어떤 수감자가 그에게 안식을 전해줄 수 있을까?
   źródło: AbEvents.json :: dataList[id=10100201].behaveDesc
   limit: do 120 znaków
   EN: Who will undertake bringing this soldier to peace?
   PL: Który z Grzeszników da mu ukojenie?
688. [Wydarzenie Anomalii [10100201] — wariant 1 — wynik — sukces] '고맙… 습니다…'\n\n단검은 순식간에 군인의 심장을 꿰뚫었다.\n칼끝으로부터 느껴지던 박동감은 금방 멎어 들었고, 군인은 편안한 표정으로 잠들었다.
   źródło: AbEvents.json :: dataList[id=10100201].successDesc[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Thank… you…”\n\nThe soldier’s life was delivered a coup de grâce by the knife.\nThe human rhythm that rose through the blade soon ceased, and the soldier was eased into eternal rest.
   PL: “Dzię… kuję…”\n\nSztylet w jednej chwili przebił serce żołnierza.\nTętno wyczuwalne w ostrzu szybko ustało, a żołnierz zasnął ze spokojem na twarzy.
689. [Wydarzenie Anomalii [10100201] — wariant 1 — wynik — porażka] '끄아악…!'\n\n단검을 찔러야 할 방향을 잘못 잡았다.\n군인의 피가래 끓는 목소리와 경악하는 표정이 길어져만 갔다.\n\n시간이 지나자 고통스러워 하던 군인이 숨을 거뒀다.\n후회와 증오를 담은 눈동자만 그 자리에 남았다.
   źródło: AbEvents.json :: dataList[id=10100201].failureDesc[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Gyaagh…!”\n\nThe knife came down upon the wrong spot.\nThe soldier’s bloody coughs and face full of terror felt like they endured for an eternity.\n\nIt took a while for that suffering soldier to pass away.\nRegret and hate were the final things in those eyes.
   PL: “Aaaagh…!”\n\nSztylet poszedł w złą stronę.\nCharczenie krwi w gardle żołnierza i przerażenie na jego twarzy ciągnęły się w nieskończoność.\n\nW końcu umęczony żołnierz wyzionął ducha.\nZostały po nim tylko oczy pełne żalu i nienawiści.

## Spotkanie z Anomalią [10200201]: Exhilarating Edutainment Featuring Excess Violence! (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

690. [Wydarzenie Anomalii [10200201] — tytuł] 맞으면서 배우는 재미난 게임!
   źródło: AbEvents.json :: dataList[id=10200201].title
   limit: do 70 znaków
   EN: Exhilarating Edutainment Featuring Excess Violence!
   PL: Wesoła gierka, w której uczysz się przez bęcki!
691. [Wydarzenie Anomalii [10200201] — opis wydarzenia] '빨강이 좋아! 빨강이 좋아! 좋아! 좋아!'\n\n강화 인간 무리가 기묘한 리듬을 타면서 함성을 질렀다.\n\n'빨강 4!!!'\n\n숫자를 부르자 마자 그들은 세차게 룰렛을 돌렸다.\n그러고는 수감자의 손에 룰렛 구슬을 쥐여주었다.
   źródło: AbEvents.json :: dataList[id=10200201].eventDesc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Liking red color! Liking red color! Like it! Like it!”\n\nA group of cyborgs yelled along to a strange rhythm.\n\n“Red 4!!!”\n\nExulting the number high, they spun the roulette.\nThen they handed a roulette ball to one of the Sinners.
   PL: “Czerwony lubię! Czerwony lubię! Lubię! Lubię!”\n\nGromada wzmocnionych ludzi wrzeszczy w dziwacznym rytmie.\n\n“Czerwone 4!!!”\n\nLedwie wykrzyczeli liczbę, z rozmachem zakręcili ruletką.\nA potem wcisnęli jednemu z Grzeszników kulkę do ręki.
692. [Wydarzenie Anomalii [10200201] — pytanie / działanie] 4보다 높은 숫자가 빨강에 들어가야만 하는 것 같다.\n누가 굴리는 게 좋을까?
   źródło: AbEvents.json :: dataList[id=10200201].behaveDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It seems the ball has to enter a red pocket with a number higher than 4.\nWho should spin the ball?
   PL: Kulka musi chyba wpaść na czerwone pole z liczbą wyższą niż 4.\nKto ma ją puścić?
693. [Wydarzenie Anomalii [10200201] — wariant 1 — wynik — sukces] '졌다! 졌어!! 으악!'\n\n룰렛을 돌렸던 강화 인간이 파지직 거리며 쓰러졌다.\n마지막 단말마까지 리듬감이 느껴지는 것만 같았다.
   źródło: AbEvents.json :: dataList[id=10200201].successDesc[#0]
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Losing! Defeat!! Urgh-ack!”\n\nThe “upgraded” croupier fell to the ground, buzzing and sparking.\nEven its final throes felt rhythmic.
   PL: “Przegrana! Przegrana!! Aaagh!”\n\nWzmocniony krupier pada, sypiąc iskrami.\nNawet jego agonia zdaje się trzymać rytm.
694. [Wydarzenie Anomalii [10200201] — wariant 1 — wynik — porażka] '맞아라! 맞아라, 맞아라!'\n\n구슬이 다른 곳에 들어간 걸 확인하자마자, 룰렛을 돌렸던 강화 인간이 거대한 팔로 수감자를 후려쳤다.\n\n도전한 수감자가 그대로 쓰러져 버려, 더 이상 게임을 진행할 수가 없게 되었다…
   źródło: AbEvents.json :: dataList[id=10200201].failureDesc[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Get beaten! Get all thrashed, real pulped!”\n\nAs soon as the cyborg saw the ball roll into the wrong pocket, it swung its massive arm to smack the Sinner.\n\nWith the Sinner crumpled on the floor, the game had to come to a stop…
   PL: “Bęcki! Bęcki, bęcki!”\n\nGdy tylko widać, że kulka wpadła gdzie indziej, krupier wali Grzesznika potężnym ramieniem.\n\nŚmiałek pada jak długi i gry nie da się dalej prowadzić…

## Spotkanie z Anomalią [10200202]: Exhilarating Edutainment Featuring Excess Violence! (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

695. [Wydarzenie Anomalii [10200202] — tytuł] 맞으면서 배우는 재미난 게임!
   źródło: AbEvents.json :: dataList[id=10200202].title
   (powtórzenie elementu 690 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
696. [Wydarzenie Anomalii [10200202] — opis wydarzenia] '아파할~ 시간이~ 없. 어. 요!'\n\n강화 인간 무리는 깔깔대며 다시 룰렛을 돌렸다.\n\n'노랑이 좋아! 노랑이 좋아! 노랑! 노랑! 노랑!'\n\n'노랑 6!!!'
   źródło: AbEvents.json :: dataList[id=10200202].eventDesc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “No time now~ To stay all~ H. U. R. T!”\n\nThe chuckling cyborgs went back to the roulette.\n\n“Like yellow color! Like yellow color! Yellow! Yellow! Yellow!”\n\n“Yellow 6!!!”
   PL: “Na bo~lenie~ nie. ma. czasu!”\n\nWzmocnieni ludzie, rechocząc, znów kręcą ruletką.\n\n“Żółty lubię! Żółty lubię! Żółty! Żółty! Żółty!”\n\n“Żółte 6!!!”
697. [Wydarzenie Anomalii [10200202] — pytanie / działanie] 이번엔 6보다 높은 숫자가 노랑에 들어가야만 한다.\n누가 굴리는 게 좋을까?
   źródło: AbEvents.json :: dataList[id=10200202].behaveDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This time, the ball has to enter a yellow pocket with a number higher than 6.\nWho should spin the ball?
   PL: Tym razem kulka musi wpaść na żółte pole z liczbą wyższą niż 6.\nKto ma ją puścić?
698. [Wydarzenie Anomalii [10200202] — wariant 1 — wynik — sukces] '졌다! 또 졌어!! 으아악!'\n\n룰렛을 돌렸던 강화 인간이 파지직 거리며 쓰러졌다.
   źródło: AbEvents.json :: dataList[id=10200202].successDesc[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “All lost! Foil again!! Ya-aaa-argh!”\n\nThe “upgraded” croupier fell to the ground, buzzing and sparking.
   PL: “Przegrana! Znowu przegrana!! Aaaagh!”\n\nWzmocniony krupier pada, sypiąc iskrami.
699. [Wydarzenie Anomalii [10200202] — wariant 1 — wynik — porażka] '꿀밤 들어간다~ 쭉. 쭉쭉쭉!'\n\n룰렛을 돌렸던 강화 인간이 거대한 팔로 수감자를 후려쳤다.\n\n도전한 수감자가 그대로 쓰러져 버려, 더 이상 게임을 진행할 수가 없게 되었다…
   źródło: AbEvents.json :: dataList[id=10200202].failureDesc[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Here comes the fist to you~! Ready? Bready-tready-steady!”\n\nThe cyborg swung its massive arm to smack the Sinner.\n\nWith the Sinner crumpled on the floor, the game had to come to a stop…
   PL: “Kuksaniec leci~ Szuu. Szu-szu-szu!”\n\nKrupier wali Grzesznika potężnym ramieniem.\n\nŚmiałek pada jak długi i gry nie da się dalej prowadzić…

## Spotkanie z Anomalią [10200203]: Exhilarating Edutainment Featuring Excess Violence! (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

700. [Wydarzenie Anomalii [10200203] — tytuł] 맞으면서 배우는 재미난 게임!
   źródło: AbEvents.json :: dataList[id=10200203].title
   (powtórzenie elementu 690 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
701. [Wydarzenie Anomalii [10200203] — opis wydarzenia] '재밌는 건 정. 말. 참을 수 없어!'\n\n강화 인간 무리가 노래를 부르며 룰렛을 돌린다.\n\n'파랑이 좋아! 파랑이 좋아! 파랑! 파랑! 파랑!'\n\n'파랑 8!!!'
   źródło: AbEvents.json :: dataList[id=10200203].eventDesc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Can’t say no to fun! Not. One. Little tiny bit!”\n\nThe singing group of cyborgs spins the wheel.\n\n“Liking blue color! Liking blue color! Bluey! Bluey! Bluey!”\n\n“Blue 8!!!”
   PL: “Na zabawę nie. ma. mocnych!”\n\nWzmocnieni ludzie śpiewają i kręcą ruletką.\n\n“Niebieski lubię! Niebieski lubię! Niebieski! Niebieski! Niebieski!”\n\n“Niebieskie 8!!!”
702. [Wydarzenie Anomalii [10200203] — pytanie / działanie] 이번엔 8보다 높은 숫자가 파랑에 들어가야만 한다.\n누가 굴리는 게 좋을까?
   źródło: AbEvents.json :: dataList[id=10200203].behaveDesc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This time, the ball has to enter a blue pocket with a number higher than 8.\nWho should spin the ball?
   PL: Tym razem kulka musi wpaść na niebieskie pole z liczbą wyższą niż 8.\nKto ma ją puścić?
703. [Wydarzenie Anomalii [10200203] — wariant 1 — wynik — sukces] '다 졌다! 다 졌어!! 젠장!'\n\n룰렛을 돌렸던 강화 인간이 파지직 거리며 쓰러졌다.\n\n모든 강화 인간 무리가 함께 부서져 내려 버렸다.\n승리한 걸까…?\n\n순간, 잔해들 속에서 반짝이는 무언가가 있다는 걸 깨달았다.\n조심스럽게 주워들었다.
   źródło: AbEvents.json :: dataList[id=10200203].successDesc[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Everything! Gone up bust!! Dammit!”\n\nThe “upgraded” croupier fell to the ground, buzzing and sparking.\n\nAll the other cyborgs broke down with it at the same time.\nHave we won…?\n\nYou noticed something glowing in their pile of tin rubble.\nYou carefully picked it up.
   PL: “Wszystko przegrane! Wszystko!! Cholera!”\n\nWzmocniony krupier pada, sypiąc iskrami.\n\nRazem z nim rozsypuje się cała gromada wzmocnionych ludzi.\nCzyżby wygrana…?\n\nNagle dostrzegam wśród szczątków coś błyszczącego.\nOstrożnie to podnoszę.
704. [Wydarzenie Anomalii [10200203] — wariant 1 — wynik — porażka] '빵!'\n\n룰렛을 돌렸던 강화 인간이 거대한 팔로 수감자를 후려쳤다.\n\n'게임 끝! 이건 선물이다!'\n강화 인간 무리들은 무언가를 던지곤 어디론 가로 사라졌다.
   źródło: AbEvents.json :: dataList[id=10200203].failureDesc[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: BAP!\n\nThe cyborg swung its massive arm to smack the Sinner.\n\n“GAME OVER! Consolation prize time!”\nThe group of cyborgs tossed something at us, then walked away.
   PL: “Bęc!”\n\nKrupier wali Grzesznika potężnym ramieniem.\n\n“Koniec gry! Masz prezent!”\nGromada wzmocnionych ludzi rzuca nam coś i znika nie wiadomo dokąd.

## Spotkanie z Anomalią [1030201]: Before a Sealed Door (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

705. [Wydarzenie Anomalii [1030201] — tytuł] 굳게 닫힌 문의 앞에서
   źródło: AbEvents.json :: dataList[id=1030201].title
   limit: do 40 znaków
   EN: Before a Sealed Door
   PL: Przed szczelnie zamkniętymi drzwiami
706. [Wydarzenie Anomalii [1030201] — opis wydarzenia] 아무리 두꺼운 강철이라지만, 수감자들의 힘이라면 시도하지 못할 정도는 아닐 것이다.\n누가 이 일에 가장 적합할까?
   źródło: AbEvents.json :: dataList[id=1030201].eventDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The steel is thick, but it might not be impossible for a Sinner to move it ajar.\nWho would be the right person to do that?
   PL: Stal jest bardzo gruba, ale przy sile Grzeszników można chyba spróbować.\nKto najlepiej się do tego nada?
707. [Wydarzenie Anomalii [1030201] — pytanie / działanie] 누가 문을 열 수 있을까?
   źródło: AbEvents.json :: dataList[id=1030201].behaveDesc
   limit: do 120 znaków
   EN: Who could open this door?
   PL: Kto zdoła otworzyć drzwi?
708. [Wydarzenie Anomalii [1030201] — wariant 1 — wynik — sukces] [{0}] 수감자가 힘껏 문을 밀었다.\n\n'크윽…'\n\n문이 조금씩 흔들리지만 열리기에는 힘이 부족한 모양이다.\n\n'됐어, 이제 그만…'\n\n수감자에게 그만두라고 말하려고 했지만, [{0}] 수감자는 주변 소리에는 관심도 없다는 듯, 어마어마한 집중력으로 문을 밀어냈다.\n\n시간이 흐르고…\n\n'됐다!'\n\n이윽고, 문이 열렸다.\n문 뒤에는, 숨겨진 길이 있었다.
   źródło: AbEvents.json :: dataList[id=1030201].successDesc[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} pushed at the door with all their might.\n\n“Hnngh…”\n\nThe door shook little by little but refused to give way.\n\n“All right, you’ve done enough…”\n\nI tried to get the Sinner to stop, but {0} kept on pushing, fully focused on the door.\n\nAfter some time…\n\n“There!”\n\nThe door was opened.\nA path was hidden behind it.
   PL: Grzesznik {0} z całych sił napiera na drzwi.\n\n“Kgh…”\n\nDrzwi lekko drżą, ale siły chyba za mało, żeby je otworzyć.\n\n“Dobra, wystarczy…”\n\nChcę powiedzieć, żeby przestać, ale Grzesznik {0}, jakby nie słysząc nic wokół, z niesamowitym skupieniem pcha dalej.\n\nMija chwila…\n\n“Jest!”\n\nW końcu drzwi ustępują.\nZa nimi kryje się tajne przejście.
709. [Wydarzenie Anomalii [1030201] — wariant 1 — wynik — porażka] [{0}] 수감자가 힘껏 문을 밀었다.\n\n'…안되겠다.'\n\n문은 꿈쩍도 하지 않았다.\n\n문 뒤에 있는 것이 무엇인지 정말 궁금하지만…\n아쉬움을 뒤로 한 채 방을 나올 수 밖에 없었다.
   źródło: AbEvents.json :: dataList[id=1030201].failureDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} pushed at the door with all their might.\n\n“…It won’t work.”\n\nThe door didn’t so much as budge.\n\nAs much as you wanted to know what was behind that door…\nThere was no choice but to leave the room for now.
   PL: Grzesznik {0} z całych sił napiera na drzwi.\n\n“…Nic z tego.”\n\nDrzwi ani drgną.\n\nBardzo chciałbym wiedzieć, co jest po drugiej stronie, ale…\nNie pozostaje nic innego, jak z żalem opuścić komnatę.

## Spotkanie z Anomalią [1030202]: Before a Sealed Door (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

710. [Wydarzenie Anomalii [1030202] — tytuł] 굳게 닫힌 문의 앞에서
   źródło: AbEvents.json :: dataList[id=1030202].title
   (powtórzenie elementu 705 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
711. [Wydarzenie Anomalii [1030202] — opis wydarzenia] 무식하게 정면으로 맞부딪히는 것 말고도 방법이 분명 있을 것이다.\n면밀하게 주변을 조사하면 무언가를 건질 수 있을지도 모른다.
   źródło: AbEvents.json :: dataList[id=1030202].eventDesc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There’s got to be some way through other than brute force.\nPerhaps a thorough look around could reveal something.
   PL: Musi być jakiś sposób poza tępym waleniem głową w mur.\nJeśli dokładnie przeszukamy okolicę, może coś znajdziemy.
712. [Wydarzenie Anomalii [1030202] — pytanie / działanie] 꼼꼼한 수감자에게 부탁하면 좋을 것 같은데…
   źródło: AbEvents.json :: dataList[id=1030202].behaveDesc
   limit: do 120 znaków
   EN: An attentive Sinner would be good at this…
   PL: Przydałby się ktoś skrupulatny…
713. [Wydarzenie Anomalii [1030202] — wariant 1 — wynik — sukces] [{0}] 수감자가 문의 주변을 조사했다.\n\n'…….'\n\n문 옆의 무언가를 슥슥 쓰다듬는 것 같더니,\n[{0}] 수감자는 잠시 힘을 주는 소리를 냈다.\n\n'뭐야?!'\n\n그러자 문이 열렸다.\n\n문 옆에 혼자서 튀어나온 벽돌이 있었던 모양이다.\n그걸 원래 방향대로 돌려놓으니 문이 열렸다며,\n[{0}] 수감자는 아무렇지 않다는 듯 말하고는 문 안으로 지나갔다.\n\n문 뒤에는, 숨겨진 길이 있었다.
   źródło: AbEvents.json :: dataList[id=1030202].successDesc[#0]
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} looked around the door.\n\n“……”\n\nAfter tinkering with something on the wall,\n{0} let out a triumphant grunt.\n\n“Huh?!”\n\nThe door was open.\n\nApparently, there was a protruding brick next to the door.\n{0} explained that sliding it back into place got the door to open, then proceeded through.\n\nThere was a hidden path behind the door.
   PL: Grzesznik {0} przeszukuje okolice drzwi.\n\n“…”\n\nPrzez chwilę coś obmacuje przy ścianie,\naż w końcu Grzesznik {0} stęka z wysiłku.\n\n“Co jest?!”\n\nI wtedy drzwi się otwierają.\n\nNajwyraźniej obok drzwi z muru wystawała jedna cegła.\nWystarczyło ją obrócić z powrotem na miejsce - wyjaśnia Grzesznik {0}, jakby nigdy nic, i przechodzi na drugą stronę.\n\nZa drzwiami kryje się tajne przejście.
714. [Wydarzenie Anomalii [1030202] — wariant 1 — wynik — porażka] [{0}] 수감자가 문의 주변을 조사했다.\n\n하지만, 시간이 아무리 흘러도 아무 것도 찾을 수 없었다.\n\n'어쩔 수 없지…'\n\n아쉽지만, 방을 나설 수 밖에 없었다.
   źródło: AbEvents.json :: dataList[id=1030202].failureDesc[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} looked around the door.\n\nBut, they were unable to find anything even after having a good crack at it.\n\n“Oh well…”\n\nWe had no choice but to leave the room behind.
   PL: Grzesznik {0} przeszukuje okolice drzwi.\n\nAle choć czas płynie, niczego nie udaje się znaleźć.\n\n“Trudno…”\n\nZ żalem musimy opuścić komnatę.

## Spotkanie z Anomalią [1030301]: The First Gate (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

715. [Wydarzenie Anomalii [1030301] — tytuł] 제 1의 관문
   źródło: AbEvents.json :: dataList[id=1030301].title
   limit: do 40 znaków
   EN: The First Gate
   PL: Brama 1
716. [Wydarzenie Anomalii [1030301] — opis wydarzenia] 꽤 빽빽한 숲이지만, 틈이 없는 것은 아니다.\n\n저 숲을 잘 이용하면 심문관들의 시야에서 벗어나 뒤를 칠 수도 있을 것이다.\n성공만 한다면, 전투 자체가 꽤 유리해지겠지.
   źródło: AbEvents.json :: dataList[id=1030301].eventDesc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The forest is dense, but there are still gaps within it.\n\nIf we tread carefully, we might be able to strike the Inquisitors from behind.\nIt’d give us a considerable advantage in the upcoming battle.
   PL: Las jest dość gęsty, ale nie brak w nim prześwitów.\n\nUmiejętnie korzystając z lasu, można by zniknąć Inkwizytorom z oczu i zajść ich od tyłu.\nJeśli się uda, walka stanie się o wiele łatwiejsza.
717. [Wydarzenie Anomalii [1030301] — pytanie / działanie] 어떤 수감자가 숲을 지나 심문관들의 뒤를 칠 수 있을까?
   źródło: AbEvents.json :: dataList[id=1030301].behaveDesc
   limit: do 120 znaków
   EN: Who’s best suited for sneaking about the forest for an ambush?
   PL: Który Grzesznik zdoła przejść przez las i zajść Inkwizytorów od tyłu?
718. [Wydarzenie Anomalii [1030301] — wariant 1 — wynik — sukces] [{0}] 수감자는 숲을 향해 천천히 걸어 들어갔다.\n얼마 지나지 않아, 심문관 둘 셋이 순식간에 바닥에 나뒹굴었다.\n\n'이단! 이단이다!'\n\n모든 심문관을 처리할 수는 없었지만, 이미 저들의 전열은 무너졌다.\n다가오는 남은 심문관만 처리하면, 지나갈 수 있을 것이다.
   źródło: AbEvents.json :: dataList[id=1030301].successDesc[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} slowly walked into the woods.\nSoon enough, a few Inquisitors fell to the ground.\n\n“Heretics! The heretics are here!”\n\nThough we couldn’t take them all down at once, it was enough to break their formation.\nWe’ll be able to pass through once we take the rest down.
   PL: Grzesznik {0} powoli zagłębia się w las.\nNiedługo potem dwóch, trzech Inkwizytorów w mgnieniu oka ląduje na ziemi.\n\n“Herezja! Heretycy!”\n\nWszystkich nie dało się załatwić, ale ich szyk już się rozsypał.\nWystarczy rozprawić się z resztą, która nadciąga, i przejdziemy.
719. [Wydarzenie Anomalii [1030301] — wariant 1 — wynik — porażka] [{0}] 수감자는 숲을 향해 천천히 걸어 들어갔다.\n얼마 지나지 않아, 관문 앞에 소란이 일어났다.\n\n'뭔가?'\n\n'이단인 것 같은데, 여기서 뭘 하고 있는 거지?'\n\n'넘어진 것 같군.'\n\n…기습은 실패한 모양이다.
   źródło: AbEvents.json :: dataList[id=1030301].failureDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} slowly walked into the woods.\nSoon enough, a commotion broke out at the gate.\n\n“What is it?”\n\n“Looks to be a heretic; what are they doing here?”\n\n“Must’ve tripped.”\n\n…Sounds like the ambush was unsuccessful.
   PL: Grzesznik {0} powoli zagłębia się w las.\nNiedługo potem przed bramą wybucha zamieszanie.\n\n“Co jest?”\n\n“Chyba heretyk. Czego tu szuka?”\n\n“Potknięcie, jak widać.”\n\n…Zasadzka chyba się nie udała.

## Spotkanie z Anomalią [1030302]: The First Gate (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

720. [Wydarzenie Anomalii [1030302] — tytuł] 제 1의 관문
   źródło: AbEvents.json :: dataList[id=1030302].title
   (powtórzenie elementu 715 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
721. [Wydarzenie Anomalii [1030302] — opis wydarzenia] 다른 곳에서 소란을 일으키면 주의를 돌릴 수 있을지도 모른다.\n문제는 어떻게 소란을 일으키느냐 인데…\n\n'본인에게 계획이 있소!'\n\n수감자의 의견을 들어보도록 할까.\n\n…정말 좋은 생각인지는 모르겠지만, 나쁘지 않을 것 같기도 하다.
   źródło: AbEvents.json :: dataList[id=1030302].eventDesc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We might be able to distract them by making some noise.\nThe problem is how to go about it…\n\n“Hear ye, hear ye—for I have a plan!”\n\nMight as well hear her out.\n\n…You’re not sure if it’s the best idea exactly, but it might not hurt, either.
   PL: Gdyby narobić hałasu gdzie indziej, może udałoby się odwrócić ich uwagę.\nTylko jak to zrobić…\n\n“Mam plan, zaiste!”\n\nMoże posłuchać, co Grzesznik ma do powiedzenia?\n\n…Czy to naprawdę dobry pomysł, nie wiem, ale może i nie najgorszy.
722. [Wydarzenie Anomalii [1030302] — pytanie / działanie] 그럼, 이 계획을 어떤 수감자가 실행해야 할까?
   źródło: AbEvents.json :: dataList[id=1030302].behaveDesc
   limit: do 120 znaków
   EN: Then, who will be in charge of putting it into action?
   PL: Który Grzesznik ma więc wcielić ten plan w życie?
723. [Wydarzenie Anomalii [1030302] — wariant 1 — wynik — sukces] [{0}]수감자가 그 계획을 시작했다.\n\n'저, 저건…'\n'이봐, 저쪽으로 가보지.'\n\n관문 앞의 여러 심문관은 [{0}] 수감자가 있는 곳으로 이동했다.\n\n'돌아왔나! 본인이 말하지 않았소! 복귀까지 생각한 완벽한 계획이라고!'\n\n수감자가 의기양양하게 말한다.\n\n이렇게 잘 먹힐 줄은 몰랐는데…\n얼마 안 남은 심문관을 조금 처리하기만 하면, 지나갈 수 있을 것이다.
   źródło: AbEvents.json :: dataList[id=1030302].successDesc[#0]
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} made their move.\n\n“Wait, is that…”\n“Hey, we should check it out.”\n\nThe Inquisitors guarding the gate left their post to investigate the source of the noise.\n\n“So doth the diversion return! ‘Tis exactly as I spake! A plan without flaw, from conception to conclusion!”\n\nThe mastermind proudly exclaims.\n\nHonestly didn’t expect it to work this well…\nWe’ll be able to pass once we’ve dealt with the remaining Inquisitors.
   PL: Grzesznik {0} wciela plan w życie.\n\n“T-to przecież…”\n“Hej, sprawdźmy tam.”\n\nKilku Inkwizytorów sprzed bramy rusza tam, gdzie jest Grzesznik {0}.\n\n“Powrót! Czyż nie mówiłam? Plan doskonały, obmyślony aż po sam odwrót!”\n\nRozlega się triumfalny głos.\n\nNie sądziłem, że to tak dobrze zadziała…\nWystarczy rozprawić się z garstką pozostałych Inkwizytorów i przejdziemy.
724. [Wydarzenie Anomalii [1030302] — wariant 1 — wynik — porażka] [{0}]수감자가 그 계획을 시작했다.\n\n'…! 이단이다! 못을 던져라!'\n\n'저쪽에서 오더군, 저기에 이단이 한 무리나 있어.'\n\n…이렇게 될 줄 알았지.\n어쩔 수 없다. 이대로 돌파하는 수 밖에.
   źródło: AbEvents.json :: dataList[id=1030302].failureDesc[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} made their move.\n\n“…A heretic! Throw the nails!”\n\n“They were coming from that direction, saw a dozen other heretics there.”\n\n…Of course this would happen.\nNo choice but to fight them head-on now.
   PL: Grzesznik {0} wciela plan w życie.\n\n“…! Heretyk! Rzucać gwoździe!”\n\n“Szli od tamtej strony. Tam jest cała banda heretyków.”\n\n…Tak czułem, że tak będzie.\nTrudno. Trzeba się przebić siłą.

## Spotkanie z Anomalią [1030501]: Who Judges the Judge (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

725. [Wydarzenie Anomalii [1030501] — tytuł] 심판하는 자를 심판하는 자
   źródło: AbEvents.json :: dataList[id=1030501].title
   limit: do 40 znaków
   EN: Who Judges the Judge
   PL: Ten, kto sądzi sędziów
726. [Wydarzenie Anomalii [1030501] — opis wydarzenia] '이단! 이단이다!'\n\n수감자들이 다가서자, 심문관은 고문하던 인간을 내팽겨치고 달려들었다.\n\n'이 개새끼들!'\n\n싱클레어는 가장 앞에서서 심문관에게 맞섰다.\n하지만, 싱클레어의 무기로는 저 커다란 망치를 막아내기는 어려워 보인다.
   źródło: AbEvents.json :: dataList[id=1030501].eventDesc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Heretics! The heretics have appeared!”\n\nAs the Sinners approached, the Inquisitors cast their victims aside to charge at us.\n\n“You bastards!”\n\nSinclair stood against them at the forefront.\nBut, that hammer might be too big for Sinclair’s weapon to stop.
   PL: “Herezja! Heretycy!”\n\nGdy Grzesznicy podeszli, Inkwizytor porzucił torturowanego człowieka i natarł na nas.\n\n“Wy sukinsyny!”\n\nSinclair stanął na czele i zastąpił mu drogę.\nAle jego bronią chyba trudno będzie zatrzymać ten wielki młot.
727. [Wydarzenie Anomalii [1030501] — pytanie / działanie] 싱클레어를 그대로 둘까?\n아니면, 막아낼 다른 수감자를 불러야 할까?
   źródło: AbEvents.json :: dataList[id=1030501].behaveDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Should Sinclair really deal with it?\nOr, should you order another Sinner to repel the attack?
   PL: Zostawić to Sinclairowi?\nCzy raczej wezwać innego Grzesznika, żeby odparł cios?
728. [Wydarzenie Anomalii [1030501] — wariant 1 — wynik — sukces] [{0}] 수감자에게 부탁하는 편이 나을 것이다.\n망치가 튕겨져 나가고, 심문관들은 당황했는지 저마다 술렁거렸다.\n\n지금 흐름을 가져오면, 전투도 손쉽게 해낼 수 있을 것이다.
   źródło: AbEvents.json :: dataList[id=1030501].successDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: You figured it’d be best to ask {0} to do it.\nThe hammer bounced off, and the Inquisitors were perturbed by the retaliation.\n\nWe’ll be able to keep the flow of the battle in our favor by taking the lead now.
   PL: Lepiej będzie poprosić o to Grzesznika {0}.\nMłot odbija się, a skonsternowani Inkwizytorzy zaczynają szemrać między sobą.\n\nJeśli przejmiemy teraz inicjatywę, walka pójdzie gładko.
729. [Wydarzenie Anomalii [1030501] — wariant 2 — wynik — sukces] 그럼에도, 그를 믿어보기로 했다.\n\n'으아아아!!'\n\n싱클레어는 망치의 손잡이 부분에 할버드를 갖다대어 날아오는 망치를 옆으로 미끄러뜨려 냈다.\n\n망치가 튕겨져 나가고, 심문관들은 당황했는지 저마다 술렁거렸다.\n지금 흐름을 가져오면, 전투도 손쉽게 해낼 수 있을 것이다.
   źródło: AbEvents.json :: dataList[id=1030501].successDesc[#1]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: After all, this is his fight first and foremost.\n\n“Raaaah!!”\n\nSinclair locked his halberd against the handle of the hammer and parried it to the side.\n\nWith their leader’s attack thwarted, the Inquisitors were thrown into disarray.\nWe’ll be able to keep the flow of the battle in our favor by taking the lead now.
   PL: Mimo to postanowiłem mu zaufać.\n\n“Aaaaa!!”\n\nSinclair przyłożył halabardę do trzonka młota i zepchnął nadlatujący cios w bok.\n\nMłot odskoczył, a skonsternowani Inkwizytorzy zaczęli szemrać między sobą.\nJeśli przejmiemy teraz inicjatywę, walka pójdzie gładko.
730. [Wydarzenie Anomalii [1030501] — wariant 1 — wynik — porażka] [{0}] 수감자에게 부탁해보았지만…\n거대한 망치가 휘둘러지는 것을 막기에는 역부족이었던 모양이다.\n\n비틀거리는 [{0}] 수감자의 주위로 심문관이 몰려들기 시작했다.\n불리해졌지만, 전투를 계속해야만 한다.
   źródło: AbEvents.json :: dataList[id=1030501].failureDesc[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: You asked {0} to deflect the attack, but…\nThe motion of the giant hammer couldn’t be stopped.\n\nThe Inquisitors surrounded {0}, who was now on the back foot.\nWe have to fight on with this disadvantage.
   PL: Poprosiłem o to Grzesznika {0}, ale…\nzatrzymanie zamachu ogromnym młotem to chyba za wiele.\n\nWokół zataczającego się Grzesznika {0} zaczynają gromadzić się Inkwizytorzy.\nJesteśmy w gorszym położeniu, ale trzeba walczyć dalej.

## Spotkanie z Anomalią [1030601]: A Rotting Corpse’s Memento (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

731. [Wydarzenie Anomalii [1030601] — tytuł] 썩은 시체가 남긴 것은
   źródło: AbEvents.json :: dataList[id=1030601].title
   limit: do 40 znaków
   EN: A Rotting Corpse’s Memento
   PL: Co zostawił gnijący trup
732. [Wydarzenie Anomalii [1030601] — opis wydarzenia] 반짝거리는 것에 혹할만한 수감자라면 저 끔찍한 몰골을 직접 헤치고서 물건을 구해올 것이다.\n반대로, 이런 것에 관심이 없는 수감자를 굳이 시키는 건 역효과가 나겠지.
   źródło: AbEvents.json :: dataList[id=1030601].eventDesc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A Sinner easily enticed by trinkets and baubles would probably be willing to dig through this morbid mess to take the item.\nOn the other hand, someone uninterested in such things will not be happy to do this order.
   PL: Grzesznik łasy na błyskotki sam przekopie się przez to okropieństwo i wydobędzie przedmiot.\nZa to zmuszanie kogoś, kogo takie rzeczy nie obchodzą, przyniesie odwrotny skutek.
733. [Wydarzenie Anomalii [1030601] — pytanie / działanie] 어떤 수감자에게 부탁할까?
   źródło: AbEvents.json :: dataList[id=1030601].behaveDesc
   limit: do 120 znaków
   EN: Who should go in and retrieve the item?
   PL: Kogo o to poprosić?
734. [Wydarzenie Anomalii [1030601] — wariant 1 — wynik — sukces] [{0}] 수감자는 갈기 속에서 비틀려진 N사의 인장을 발견했다.\n\n시체를 파헤칠 정도로 대단한 보상은 아닌 것 같지만, 그래도 어딘가에 쓰일 수는 있을 것 같다.\n\n인장을 챙기고, 헛구역질을 하는 몇 수감자들을 다독이며 방을 떠났다.
   źródło: AbEvents.json :: dataList[id=1030601].successDesc[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} found a bent sigil of N Corp. between the manes.\n\nIt might not have been worth reaching into a corpse for, but it has to prove useful somewhere down the line.\n\nYou took the sigil and left the room, comforting the Sinners who were retching at the sight.
   PL: Grzesznik {0} znajduje wśród grzywy wygiętą pieczęć N Corp.\n\nChyba nie była to nagroda warta grzebania w trupie, ale może się jeszcze do czegoś przydać.\n\nZabraliśmy pieczęć i, uspokajając kilku Grzeszników, którzy dostali torsji, opuściliśmy komnatę.
735. [Wydarzenie Anomalii [1030601] — wariant 1 — wynik — porażka] [{0}] 수감자는 갈기 속을 열심히 뒤졌지만, 아무것도 찾지 못한 듯 하다.\n\n'우웁… 윽…'\n\n시체를 계속 움직일수록, [{0}] 수감자의 헛구역질이 늘어갔다.\n…이대로 계속 하게 만들어봐야 좋을 건 없을 것이다.\n\n[{0}] 수감자에게 그만하면 됐다고 말하고, 우리는 방을 떠났다.\n잃은 것만 있을 뿐이었다.
   źródło: AbEvents.json :: dataList[id=1030601].failureDesc[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} rifled and dug through the manes, but ultimately found nothing.\n\n“Hrk… Geh…”\n\nThe more the corpse was ransacked, the more {0} retched.\n…This won’t be worth pursuing further.\n\nTelling {0} that they did their best, we left the room.\nWe lost something and gained nothing.
   PL: Grzesznik {0} zawzięcie przetrząsa grzywę, ale chyba nic nie znajduje.\n\n“Uech… ugh…”\n\nIm dłużej porusza trupem, tym częściej Grzesznik {0} dostaje torsji.\n…Ciągnięcie tego dalej nic dobrego nie da.\n\nMówię Grzesznikowi {0}, że wystarczy, i opuszczamy komnatę.\nTylko straciliśmy, nic nie zyskując.
736. [Wydarzenie Anomalii [1030601] — wariant 2 — wynik — porażka] [{0}] 수감자는 갈기 속을 열심히 뒤졌지만, 아무것도 찾지 못한 듯 하다.\n\n'우웁… 윽…'\n\n시체를 계속 움직일수록, [{0}] 수감자의 헛구역질이 늘어갔다.\n…이대로 계속 하게 만들어봐야 좋을 건 없을 것이다.\n\n[{0}] 수감자에게 그만하면 됐다고 말하고, 우리는 방을 떠났다.\n잃은 것만 있을 뿐이었다.
   źródło: AbEvents.json :: dataList[id=1030601].failureDesc[#1]
   (powtórzenie elementu 735 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [1030801]: Rite of Suppuration (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

737. [Wydarzenie Anomalii [1030801] — tytuł] 짓무름의 의식
   źródło: AbEvents.json :: dataList[id=1030801].title
   limit: do 40 znaków
   EN: Rite of Suppuration
   PL: Obrzęd ropienia
738. [Wydarzenie Anomalii [1030801] — opis wydarzenia] '…안되겠네. 다른 길에는 다른 심문관이 너무 많소.'\n\n수감자 하나를 보내 주변을 정찰했지만, 피해를 줄이려면 역시 이 길로 갈 수 밖에 없는 듯 하다.\n그나마, 뜨거운 의지를 가진 자라면, 이 타는 고통도 참아볼 수 있지 않을까.
   źródło: AbEvents.json :: dataList[id=1030801].eventDesc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “…It won’t work. Too many Inquisitors are guarding the other route.”\n\nWe had a Sinner scout the perimeter, and it looks like this is the path of least resistance.\nSomeone with a burning will might be able to bear this pain.
   PL: “…Nic z tego. Inne drogi strzeże zbyt wielu Inkwizytorów, zaiste.”\n\nWysłaliśmy jednego Grzesznika na zwiad, ale żeby ograniczyć straty, chyba trzeba iść tędy.\nKtoś o gorącej woli może zdoła znieść ten palący ból.
739. [Wydarzenie Anomalii [1030801] — pytanie / działanie] 누구를 선택해야할까?
   źródło: AbEvents.json :: dataList[id=1030801].behaveDesc
   limit: do 120 znaków
   EN: Who should be sent to tread the path?
   PL: Kogo wybrać?
740. [Wydarzenie Anomalii [1030801] — wariant 1 — wynik — sukces] [{0}] 수감자가 맨발로 달궈진 길을 달려갔다.\n기분 나쁜 냄새가 나는 것인지, 수감자들은 한껏 얼굴을 찌푸렸다.\n\n[{0}] 수감자는 고통스러운 신음을 흘리며 끝까지 건너갔고…\n\n그 앞에 붉은 인장과 레버 장치로 이루어진 제단이 솟아났다.\n[{0}] 수감자가 장치를 조작하자, 길이 빠르게 식어갔다.\n나머지 수감자들은 차가워진 길을 무사히 건너갈 수 있었다.
   źródło: AbEvents.json :: dataList[id=1030801].successDesc[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} ran across the heated road on bare feet.\nThe others frowned at the rancid stench of burning flesh.\n\nGroaning with agony, {0} made it to the other side…\n\nAn altar with a red seal and a lever rose before them.\nWhen {0} pulled the lever, the road quickly cooled.\nThe rest of us were able to tread the path safely.
   PL: Grzesznik {0} biegnie boso po rozpalonej drodze.\nGrzesznicy krzywią się mocno, jakby poczuli paskudny zapach.\n\nJęcząc z bólu, Grzesznik {0} dociera do samego końca…\n\ni wtedy z ziemi wyrasta ołtarz z czerwoną pieczęcią i dźwignią.\nGdy Grzesznik {0} porusza mechanizmem, droga szybko stygnie.\nReszta Grzeszników bezpiecznie przechodzi po ostygłej drodze.
741. [Wydarzenie Anomalii [1030801] — wariant 1 — wynik — porażka] [{0}] 수감자가 맨발로 달궈진 길을 달려갔다.\n기분 나쁜 냄새가 나는 것인지, 수감자들은 한껏 얼굴을 찌푸렸다.\n\n[{0}] 수감자는 고통스럽다는 듯이 중간까지 달려나갔지만…\n\n더는 안된다는 듯 다시 돌아오고 말았다.\n결국 이 길로 갈 수는 없을 것 같다.\n심문관들이 있지만, 다른 길로 돌아가는 수 밖에.
   źródło: AbEvents.json :: dataList[id=1030801].failureDesc[#0]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} ran across the heated road on bare feet.\nThe others frowned at the rancid stench of burning flesh.\n\n{0} almost made that painful advance midway…\n\nBut they couldn’t bear it any longer and hurried back.\nIt looks like we’re not taking this route.\nWe’ll have to follow the other path and deal with the many Inquisitors there.
   PL: Grzesznik {0} biegnie boso po rozpalonej drodze.\nGrzesznicy krzywią się mocno, jakby poczuli paskudny zapach.\n\nGrzesznik {0} z bólem dobiega do połowy…\n\nale nie daje rady i zawraca.\nTą drogą chyba jednak nie pójdziemy.\nTrzeba ruszyć inną, choć tam czekają Inkwizytorzy.
742. [Wydarzenie Anomalii [1030801] — wariant 2 — wynik — porażka] 돈키호테 수감자가 말했다.\n\n'맨발로 걸어갈 수는 없소!'
   źródło: AbEvents.json :: dataList[id=1030801].failureDesc[#1]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Don Quixote declares:\n\n'I shan't walk bare of feet!'
   PL: Don Quixote oznajmiła:\n\n“Boso nie pójdę, zaiste!”

## Spotkanie z Anomalią [1031001]: Rite of Confrontation (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

743. [Wydarzenie Anomalii [1031001] — tytuł] 직면의 의식
   źródło: AbEvents.json :: dataList[id=1031001].title
   limit: do 40 znaków
   EN: Rite of Confrontation
   PL: Obrzęd konfrontacji
744. [Wydarzenie Anomalii [1031001] — opis wydarzenia] 저 의자에 앉으면 의식이 시작되는 걸까.\n어떤 방식일지는 잘 모르겠지만… 문을 열어보려면 방법이 없다.
   źródło: AbEvents.json :: dataList[id=1031001].eventDesc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It appears that sitting on the chair is how you begin the rite.\nWhat kind of rite it may be is unclear… but it’s the only way to open the gate.
   PL: Czy obrzęd zacznie się, gdy ktoś usiądzie na tym krześle?\nNie wiem, jak będzie przebiegał… ale innego sposobu na otwarcie drzwi nie ma.
745. [Wydarzenie Anomalii [1031001] — pytanie / działanie] 어떤 수감자를 앉혀야 할까?
   źródło: AbEvents.json :: dataList[id=1031001].behaveDesc
   limit: do 120 znaków
   EN: What Sinner will be made to sit?
   PL: Którego Grzesznika posadzić?
746. [Wydarzenie Anomalii [1031001] — wariant 1 — wynik — sukces] [{0}] 수감자가 의자에 앉았다.\n…형언할 수 없는 비명소리가 방 안을 가득 메웠다.\n[{0}]수감자는 쉴새 없이 눈물을 흘려내고 있었다.\n\n이윽고, 그릇은 눈물로 가득 찼다.\n그릇을 문 옆의 제단에 놓자, 아래로 스르륵 내려가더니 문이 열렸다.\n\n'허억, 헉… 헉.'\n\n[{0}] 수감자의 눈동자가 계속해서 떨리고 있었다.\n굳이 무엇을 보았는지는 묻지 않기로 했다.\n\n'…문 안쪽에 인장이 있다.'\n\n문 안의 푸른색 인장을 챙기고, 우리는 방을 떠났다.
   źródło: AbEvents.json :: dataList[id=1031001].successDesc[#0]
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} sat on the chair.\n…Dreadful screams filled the room.\nA constant stream of tears ran down {0}’s face.\n\nSoon enough, the bowl was full of tears.\nWhen it was placed on the altar at the door, the altar slid down, opening things up.\n\n“Gasp, huff… Hic.”\n\n{0}’s eyes were shaking.\nIt’s probably best not to ask what they saw.\n\n“…There’s a sigil beyond the door.”\n\nTaking the blue sigil, we left the room.
   PL: Grzesznik {0} siada na krześle.\n…Komnatę wypełnia nieopisany krzyk.\nZ oczu Grzesznika {0} bez ustanku płyną łzy.\n\nW końcu misa napełnia się łzami.\nGdy stawiamy ją na ołtarzu przy drzwiach, ołtarz z szelestem się zapada, a drzwi się otwierają.\n\n“Haa, hah… hah.”\n\nŹrenice Grzesznika {0} wciąż drżą.\nPostanawiam nie pytać, co się tam ukazało.\n\n“…Za drzwiami jest pieczęć.”\n\nZabieramy zza drzwi niebieską pieczęć i opuszczamy komnatę.
747. [Wydarzenie Anomalii [1031001] — wariant 1 — wynik — porażka] [{0}] 수감자가 의자에 앉았다.\n…형언할 수 없는 비명소리가 방 안을 가득 메웠다.\n[{0}] 수감자는 쉴새 없이 눈물을 흘려내고 있었다.\n\n그러나 그릇을 모두 찰 만큼 눈물이 나오지는 않았다.\n정확히는, 눈물을 흘린다는 행동을 하기 힘들 정도로 정신에 충격이 간 모양이었다.\n커다란 슬픔에 빠진 [{0}] 수감자를 데리고, 우리는 방을 떠났다.
   źródło: AbEvents.json :: dataList[id=1031001].failureDesc[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} sat on the chair.\n…Dreadful screams filled the room.\nA constant stream of tears ran down {0}’s face.\n\nBut it wasn’t enough to fill the bowl.\nIt seems the Sinner was so shocked that tears struggled to even wring themselves out.\nWe left the room, helping {0}, stricken with sorrow, to their feet.
   PL: Grzesznik {0} siada na krześle.\n…Komnatę wypełnia nieopisany krzyk.\nZ oczu Grzesznika {0} bez ustanku płyną łzy.\n\nŁez nie starcza jednak, by napełnić misę.\nŚciślej mówiąc, wstrząs był tak silny, że nawet płacz przychodzi z trudem.\nZabieramy pogrążonego w rozpaczy Grzesznika {0} i opuszczamy komnatę.

## Spotkanie z Anomalią [1031201]: Rite of Penance (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

748. [Wydarzenie Anomalii [1031201] — tytuł] 참회의 의식
   źródło: AbEvents.json :: dataList[id=1031201].title
   limit: do 40 znaków
   EN: Rite of Penance
   PL: Obrzęd skruchy
749. [Wydarzenie Anomalii [1031201] — opis wydarzenia] 누군가는 가시의 위에 서서 스스로 팔다리를 찔러야 될 것이다.
   źródło: AbEvents.json :: dataList[id=1031201].eventDesc
   limit: do 120 znaków
   EN: Someone must step on the spikes and impale their own limbs.
   PL: Ktoś będzie musiał stanąć na kolcach i sam przebić sobie ręce i nogi.
750. [Wydarzenie Anomalii [1031201] — pytanie / działanie] 누구를 저 가시 위로 올려야 할까?
   źródło: AbEvents.json :: dataList[id=1031201].behaveDesc
   limit: do 120 znaków
   EN: Who should be sent to the spikes?
   PL: Kogo postawić na tych kolcach?
751. [Wydarzenie Anomalii [1031201] — wariant 1 — wynik — sukces] [{0}] 수감자가 가시로 가득 찬 기구 위에 올라섰다.\n[{0}] 수감자가 떨리는 눈동자로 나를 쳐다보았고, 나는 조용히 고개를 끄덕였다.\n\n…비명 소리가 홀 안을 가득 메웠다.\n\n얼마 지나지 않아, 문이 둔중한 소리를 내며 열렸다.\n열린 문 안에는 주황색 인장이 있었다.\n우리는 인장과, 가시 위에 꽂힌 [{0}] 수감자를 들쳐 메고 홀을 떠났다.
   źródło: AbEvents.json :: dataList[id=1031201].successDesc[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} stood on the spike-laden device.\nYou quietly nodded when the Sinner looked back with trembling eyes.\n\n…A terrible scream echoed through the hall.\n\nSoon enough, the door rumbled open.\nInside, an orange sigil was waiting to be picked up.\nWe took the sigil and ushered the impaled {0} out of the hall.
   PL: Grzesznik {0} wchodzi na urządzenie najeżone kolcami.\nGrzesznik {0} patrzy na mnie drżącymi oczami, a ja w milczeniu kiwam głową.\n\n…Salę wypełnia krzyk.\n\nNiedługo potem drzwi otwierają się z głuchym łoskotem.\nW środku leży pomarańczowa pieczęć.\nZabieramy pieczęć oraz nadzianego na kolce Grzesznika {0} i opuszczamy salę.
752. [Wydarzenie Anomalii [1031201] — wariant 1 — wynik — porażka] [{0}] 수감자가 가시로 가득 찬 기구 위에 올라섰다.\n[{0}] 수감자가 떨리는 눈동자로 나를 쳐다보았고, 나는 조용히 고개를 끄덕였다.\n\n…비명 소리가 홀 안을 가득 메웠다.\n\n하지만 그 무엇도 반응을 하지 않았다.\n고통에 휩싸였던 시간이 부족했던 걸까,\n[{0}] 수감자에게 여러번 의식을 시도하게 해보았지만, 문은 열리지 않았다.
   źródło: AbEvents.json :: dataList[id=1031201].failureDesc[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} stood on the spike-laden device.\nYou quietly nodded when the Sinner looked back with trembling eyes.\n\n…A terrible scream echoed through the hall.\n\nBut there was no response.\nMaybe the Sinner hadn’t suffered enough?\nWe made sure to have {0} try the rite several times, but the door still didn’t open.
   PL: Grzesznik {0} wchodzi na urządzenie najeżone kolcami.\nGrzesznik {0} patrzy na mnie drżącymi oczami, a ja w milczeniu kiwam głową.\n\n…Salę wypełnia krzyk.\n\nAle nic nie reaguje.\nMoże męka trwała za krótko?\nKażemy Grzesznikowi {0} kilka razy powtórzyć obrzęd, ale drzwi się nie otwierają.

## Spotkanie z Anomalią [1031401]: Rite of Conclusion (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

753. [Wydarzenie Anomalii [1031401] — tytuł] 최종 의식
   źródło: AbEvents.json :: dataList[id=1031401].title
   limit: do 40 znaków
   EN: Rite of Conclusion
   PL: Obrzęd ostateczny
754. [Wydarzenie Anomalii [1031401] — opis wydarzenia] 특별한 방도가 떠오르지 않았다. 역시 대화 밖에는 방법이 없는 건가.
   źródło: AbEvents.json :: dataList[id=1031401].eventDesc
   limit: do 120 znaków
   EN: There doesn’t seem to be any other way; conversation is our only option.
   PL: Nic szczególnego nie przychodzi mi do głowy. Chyba zostaje tylko rozmowa.
755. [Wydarzenie Anomalii [1031401] — pytanie / działanie] 가장 말을 잘하는 수감자는 누구일까?
   źródło: AbEvents.json :: dataList[id=1031401].behaveDesc
   limit: do 120 znaków
   EN: Who’s the best speaker among us all?
   PL: Który Grzesznik jest najbardziej elokwentny?
756. [Wydarzenie Anomalii [1031401] — wariant 1 — wynik — sukces] [{0}] 수감자는 심문관의 앞으로 나아갔다.\n\n'…그대, 말. 설득력이, 있었다.'\n\n얼마간 대화가 이어지더니, 심문관은 납득한 듯 문을 열어주었다.
   źródło: AbEvents.json :: dataList[id=1031401].successDesc[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} approached the Inquisitor.\n\n“…You, well-spoken one. Your words, they were persuasive.”\n\nAfter a while of parlance, the Inquisitor opened the gate for us.
   PL: Grzesznik {0} występuje przed Inkwizytora.\n\n“…Twoje słowa. Przekonujące, były.”\n\nPo dłuższej rozmowie Inkwizytor, najwyraźniej przekonany, otwiera drzwi.
757. [Wydarzenie Anomalii [1031401] — wariant 1 — wynik — porażka] [{0}] 수감자는 심문관의 앞으로 나아갔다.\n\n'…….'\n\n심문관은 대답하지 않는다.\n\n'…불허한다.'\n\n간간히 부정의 뜻을 내비친 말만 내놓을 뿐이었다.\n결국 [{0}] 수감자는 대화를 포기하고 돌아올 수 밖에 없었다.\n…힘으로 뚫어내는 수 밖에 없는 건가.
   źródło: AbEvents.json :: dataList[id=1031401].failureDesc[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} approached the Inquisitor.\n\n“……”\n\nYet the Inquisitor remains silent.\n\n“…Rejected.”\n\nWe could only hear refusals from time to time.\n{0} eventually had to give up on talking and returned to us.\n…Looks like we’ll have to speak with our fists.
   PL: Grzesznik {0} występuje przed Inkwizytora.\n\n“…”\n\nInkwizytor nie odpowiada.\n\n“…Nie zezwalam.”\n\nOd czasu do czasu pada tylko odmowa.\nW końcu Grzesznik {0} musi porzucić rozmowę i wrócić.\n…Zostaje chyba tylko przebić się siłą.

## Spotkanie z Anomalią [103003]: 던전 103003 선택지 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

758. [Wydarzenie Anomalii [103003] — tytuł] 던전 103003 선택지
   źródło: AbEvents.json :: dataList[id=103003].title
   limit: do 40 znaków
   EN: 던전 103003 선택지
   PL: Loch 103003: wybór
759. [Wydarzenie Anomalii [103003] — opis wydarzenia] 굳게 닫힌 문 위에 문구가 적혀있다.\n\n'두려움과 공포를 증명하라.\n눈물로 그릇을 채워라.'
   źródło: AbEvents.json :: dataList[id=103003].eventDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An inscription above the closed gate reads:\n\nProve your terror and fears\nFill this vessel with tears
   PL: Nad szczelnie zamkniętymi drzwiami widnieje napis:\n\n“Dowiedź swego lęku i trwogi.\nNapełnij misę łzami.”
760. [Wydarzenie Anomalii [103003] — pytanie / działanie] 누가 가장 눈물을 잘 흘릴 수 있을까?
   źródło: AbEvents.json :: dataList[id=103003].behaveDesc
   limit: do 120 znaków
   EN: Who among us can spill the most tears?
   PL: Kto potrafi wylać najwięcej łez?
761. [Wydarzenie Anomalii [103003] — wariant 1 — wynik — sukces] [{0}] 수감자의 눈물이 그릇을 채웠다.\n눈물로 가득 찬 그릇이 제단 아래로 사라지며 문이 열렸다.
   źródło: AbEvents.json :: dataList[id=103003].successDesc[#0]
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0}’s tears filled the bowl.\nThe pedestal lowered into the ground, and the gate opened.
   PL: Łzy Grzesznika {0} napełniają misę.\nMisa pełna łez znika pod ołtarzem, a drzwi się otwierają.
762. [Wydarzenie Anomalii [103003] — wariant 1 — wynik — porażka] [{0}] 수감자는 그릇을 채울 만큼 눈물을 흘리지 못했다.\n열리지 않는 문을 모두가 밀어서 겨우 열었다.
   źródło: AbEvents.json :: dataList[id=103003].failureDesc[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} couldn’t shed enough to fill the bowl.\nThe door had to be pushed open with everyone’s combined strength.
   PL: Grzesznikowi {0} nie starcza łez, by napełnić misę.\nOporne drzwi z trudem otwieramy, napierając wszyscy razem.

## Spotkanie z Anomalią [103004]: 던전 103004 선택지 : 짓무름의 의식 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

763. [Wydarzenie Anomalii [103004] — tytuł] 던전 103004 선택지 : 짓무름의 의식
   źródło: AbEvents.json :: dataList[id=103004].title
   limit: do 40 znaków
   EN: 던전 103004 선택지 : 짓무름의 의식
   PL: Loch 103004, wybór: Obrzęd ropienia
764. [Wydarzenie Anomalii [103004] — opis wydarzenia] 붉게 달궈진 길의 끝에 문이 보인다.\n길 앞에 문구가 적혀있다.\n\n'나약함과 짓무름을 증명하라.\n그을린 발자국으로 길을 만들어라.'
   źródło: AbEvents.json :: dataList[id=103004].eventDesc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You see a door on the other side of a red-hot passage.\nThe sign next to it reads:\n\nProve your weakness and suppuration\nSear a path with mobilization
   PL: Na końcu rozżarzonej do czerwoności drogi widać drzwi.\nPrzed drogą widnieje napis:\n\n“Dowiedź swej słabości i ropienia.\nWytycz drogę osmalonymi śladami stóp.”
765. [Wydarzenie Anomalii [103004] — pytanie / działanie] 누가 뜨거운 길을 건너갈 수 있을까?
   źródło: AbEvents.json :: dataList[id=103004].behaveDesc
   limit: do 120 znaków
   EN: Who can cross this heated passage?
   PL: Kto zdoła przejść po rozpalonej drodze?
766. [Wydarzenie Anomalii [103004] — wariant 1 — wynik — sukces] [{0}] 수감자가 맨발로 달궈진 길을 걸어갔다.\n길을 끝까지 건너자 문 옆에 장치가 솟아났다.\n\n장치를 건드리자, 길이 점차 식어갔다.\n차가워진 길을 무사히 건너갔다.
   źródło: AbEvents.json :: dataList[id=103004].successDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} walked across the burning road on bare feet.\nWhen the Sinner made it to the other side, a panel rose next to the door.\n\nWhen {0} used it, the passage cooled.\nThe rest of us were able to tread through safely.
   PL: Grzesznik {0} idzie boso po rozpalonej drodze.\nGdy dociera do końca, obok drzwi wyrasta mechanizm.\n\nPo jego uruchomieniu droga stopniowo stygnie.\nBezpiecznie przechodzimy po ostygłej drodze.
767. [Wydarzenie Anomalii [103004] — wariant 1 — wynik — porażka] [{0}] 수감자가 맨발로 달궈진 길을 걸어갔다.\n하지만 뜨거움을 견디지 못하고 다시 돌아오고 말았다.\n어쩔 수 없이 모두가 달궈진 길을 건너갔다.
   źródło: AbEvents.json :: dataList[id=103004].failureDesc[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} set foot on the burning road with bare feet.\nHowever, the Sinner turned around and came back, unable to bear the heat.\nWe all had to cross the searing passage together.
   PL: Grzesznik {0} idzie boso po rozpalonej drodze.\nNie znosi jednak żaru i zawraca.\nNie ma rady, wszyscy musimy przejść po rozpalonej drodze.

## Spotkanie z Anomalią [103005]: 던전 103004 선택지 : 속죄의 의식 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

768. [Wydarzenie Anomalii [103005] — tytuł] 던전 103004 선택지 : 속죄의 의식
   źródło: AbEvents.json :: dataList[id=103005].title
   limit: do 40 znaków
   EN: 던전 103004 선택지 : 속죄의 의식
   PL: Loch 103004, wybór: Obrzęd pokuty
769. [Wydarzenie Anomalii [103005] — opis wydarzenia] 거대한 문 위에 문구가 적혀있다.\n'참회한 자만이 지나갈 수 있다.\n가시로 몸을 찔러 고통으로 속죄하라.'
   źródło: AbEvents.json :: dataList[id=103005].eventDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A passage is written above the large gate.\n\nOnly those who repent may find motion\nThorn yourself, atone through flagellation
   PL: Nad ogromnymi drzwiami widnieje napis:\n“Przejdzie tylko ten, kto okazał skruchę.\nPrzebij ciało kolcami i odpokutuj bólem.”
770. [Wydarzenie Anomalii [103005] — pytanie / działanie] 누가 죄를 잘 뉘우칠 수 있을까?
   źródło: AbEvents.json :: dataList[id=103005].behaveDesc
   limit: do 120 znaków
   EN: Who would be best at repentance?
   PL: Kto najszczerzej okaże skruchę?
771. [Wydarzenie Anomalii [103005] — wariant 1 — wynik — sukces] [{0}] 수감자가 가시로 가득 찬 기구 위에 올라갔다.\n고통에 가득 찬 비명 소리가 홀을 울렸다.\n\n이윽고 문이 무거운 소리를 내며 열렸다.\n[{0}] 수감자는 어딘가 후련해 보인다.
   źródło: AbEvents.json :: dataList[id=103005].successDesc[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} stood on the spike-laden device.\nA painful scream echoed through the hall.\n\nSoon enough, the door rumbled open.\nLooks like {0} has been rid of emotional baggage.
   PL: Grzesznik {0} wchodzi na urządzenie najeżone kolcami.\nSalą wstrząsa krzyk pełen bólu.\n\nW końcu drzwi otwierają się z ciężkim łoskotem.\nNa twarzy Grzesznika {0} maluje się dziwna ulga.
772. [Wydarzenie Anomalii [103005] — wariant 1 — wynik — porażka] [{0}] 수감자가 가시로 가득 찬 기구 위에 올라갔다.\n비명 소리가 홀을 울렸다.\n하지만 그 무엇도 반응을 하지 않았다.\n\n결국 여러 번 의식을 시도한 끝에 겨우 문을 열 수 있었다.
   źródło: AbEvents.json :: dataList[id=103005].failureDesc[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} stood on the spike-laden device.\nA scream echoed through the hall.\nBut there was no response.\n\nWe only got through after trying the rite several times.
   PL: Grzesznik {0} wchodzi na urządzenie najeżone kolcami.\nSalą wstrząsa krzyk.\nAle nic nie reaguje.\n\nDopiero po kilku próbach obrzędu drzwi w końcu się otwierają.

## Spotkanie z Anomalią [10300601]: 던전 103006 2차 선택지 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

773. [Wydarzenie Anomalii [10300601] — tytuł] 던전 103006 2차 선택지
   źródło: AbEvents.json :: dataList[id=10300601].title
   limit: do 40 znaków
   EN: 던전 103006 2차 선택지
   PL: Loch 103006, drugi wybór
774. [Wydarzenie Anomalii [10300601] — opis wydarzenia] 전투보다는 화술로 해결하자.
   źródło: AbEvents.json :: dataList[id=10300601].eventDesc
   limit: do 120 znaków
   EN: Let’s try to talk things out first.
   PL: Rozwiążmy to raczej słowem niż walką.
775. [Wydarzenie Anomalii [10300601] — pytanie / działanie] 어떤 수감자가 심문관들을 잘 설득할 수 있을까?
   źródło: AbEvents.json :: dataList[id=10300601].behaveDesc
   limit: do 120 znaków
   EN: Which Sinner would be able to sway the Inquisitors?
   PL: Który Grzesznik zdoła przekonać Inkwizytorów?
776. [Wydarzenie Anomalii [10300601] — wariant 1 — wynik — sukces] [{0}] 수감자가 심문관에게 다가가 유창하게 말을 했다.\n얼마 간의 대화 끝에 심문관들이 길을 열어주었다.
   źródło: AbEvents.json :: dataList[id=10300601].successDesc[#0]
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} approached an Inquisitor and delivered a captivating speech.\nAfter some discussion, they opened the way for us.
   PL: Grzesznik {0} podchodzi do Inkwizytora i przemawia ze swadą.\nPo dłuższej rozmowie Inkwizytorzy ustępują nam z drogi.
777. [Wydarzenie Anomalii [10300601] — wariant 1 — wynik — porażka] [{0}] 수감자가 심문관에게 말을 걸었다.\n하지만 몇 마디도 나누지 못하고 쫒겨나고 말았다.\n\n결국 무력으로 해결할 수 밖에 없는 것인가.
   źródło: AbEvents.json :: dataList[id=10300601].failureDesc[#0]
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} approached an Inquisitor to try and hold some dialogue.\nAfter a few short exchanges, the Inquisitor kicked out our Sinner.\n\nSeems today the sword is mightier than the pen.
   PL: Grzesznik {0} zagaduje Inkwizytora.\nAle już po kilku słowach zostaje przegnany.\n\nCzyli jednak zostaje tylko siła?

## Spotkanie z Anomalią [802501]: 늑대선택지1 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

778. [Wydarzenie Anomalii [802501] — tytuł] 늑대선택지1
   źródło: AbEvents.json :: dataList[id=802501].title
   limit: do 40 znaków
   EN: 늑대선택지1
   PL: Wilk: wybór 1
779. [Wydarzenie Anomalii [802501] — opis wydarzenia] 준비 동작을 끝마쳤는지 달려든다.\n생각보다 더 빠른 속도로 간격이 좁혀들고 있다.
   źródło: AbEvents.json :: dataList[id=802501].eventDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: After getting in position, it leaps for us.\nIt’s approaching faster than expected.
   PL: Wilk chyba skończył się przygotowywać, bo rzuca się na nas.\nDystans maleje szybciej, niż się spodziewaliśmy.
780. [Wydarzenie Anomalii [802501] — wstęp] 늑대가 몸을 더 움츠리고 있어!\n뛰어들 준비를 하고 있는 것일까?
   źródło: AbEvents.json :: dataList[id=802501].prevDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The wolf is crouching!\nIs it preparing to pounce?
   PL: Wilk kuli się jeszcze bardziej!\nMoże szykuje się do skoku?
781. [Wydarzenie Anomalii [802501] — pytanie / działanie] 누가 질주하는 짐승을 끊어낼 것인가?
   źródło: AbEvents.json :: dataList[id=802501].behaveDesc
   limit: do 120 znaków
   EN: Who might halt the flurried beast?
   PL: Kto powstrzyma pędzącą bestię?
782. [Wydarzenie Anomalii [802501] — wariant 1 — wynik — sukces] 날렵한 짐승을 저지했다.\n이제 저 짐승은 경계를 하며 지켜본다.\n\n다만, 지켜본 상태만을 유지하지는 않을 것이다.\n되려 더 아픈 상처가 각인될지도...
   źródło: AbEvents.json :: dataList[id=802501].successDesc[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The swift beast was stopped in its tracks.\nNow it glares at us in a wary stance.\n\nIt won’t stay that way for long, though.\nPerhaps that’ll remind it of the pain that left those scars…
   PL: Zwinna bestia została powstrzymana.\nTeraz czujnie nas obserwuje.\n\nTyle że nie poprzestanie na obserwowaniu.\nKto wie, czy nie zostawi nam jeszcze boleśniejszych ran…
783. [Wydarzenie Anomalii [802501] — wariant 1 — wynik — porażka] 빠른 속도로 간격을 좁힌 늑대에게 공격 당했다.\n눈으로 따라가지 못하는 공격은 저지할 수 없던게 아닐까?\n\n저지하지 못한 공격에 상처를 입고 상처까지 났다.
   źródło: AbEvents.json :: dataList[id=802501].failureDesc[#0]
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The wolf’s advance and subsequent assault were unhindered.\nWas there ever a chance to deter what’s too fast for the eyes?\n\nThe attack left a serious wound.
   PL: Wilk błyskawicznie skrócił dystans i zaatakował.\nCzy dało się w ogóle odeprzeć atak, za którym nie nadąża wzrok?\n\nNieodparty cios zostawił głęboką ranę.

## Spotkanie z Anomalią [802801]: 뱀선택지1 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

784. [Wydarzenie Anomalii [802801] — tytuł] 뱀선택지1
   źródło: AbEvents.json :: dataList[id=802801].title
   limit: do 40 znaków
   EN: 뱀선택지1
   PL: Wąż: wybór 1
785. [Wydarzenie Anomalii [802801] — opis wydarzenia] 끊임 없는 분노가 계속된다.\n생각보다 한계점에 빠르게 도달할지도 모르겠다.
   źródło: AbEvents.json :: dataList[id=802801].eventDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The rampage continues.\nIt might reach a critical point faster than expected.
   PL: Gniew nie słabnie.\nMoże szybciej, niż sądziliśmy, dojdzie do punktu krytycznego.
786. [Wydarzenie Anomalii [802801] — wstęp] 놈에게서 나오는 기류가 달라!\n분노가 극에 달하고 있는게 아닐까?
   źródło: AbEvents.json :: dataList[id=802801].prevDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Something’s different about its aura!\nHas its anger boiled over?
   PL: Bije od niego jakaś inna aura!\nCzyżby jego gniew sięgał zenitu?
787. [Wydarzenie Anomalii [802801] — pytanie / działanie] 누가 저 괴물의 분노를 막아낼 것인가?
   źródło: AbEvents.json :: dataList[id=802801].behaveDesc
   limit: do 120 znaków
   EN: Who will stop the monster’s wrath?
   PL: Kto powstrzyma gniew tego potwora?
788. [Wydarzenie Anomalii [802801] — wariant 1 — wynik — sukces] 분노하는 괴물에게 강한 공격을 했다.\n분노하던 괴물은 예상치 못한 공격에 당황하는 듯 하다.\n\n지금이 기회일지도 모른다.\n혹은 위기일지도..
   źródło: AbEvents.json :: dataList[id=802801].successDesc[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Sinner delivered a powerful attack to the raging foe.\nIt seems to be thrown into confusion by this unexpected move.\n\nThis could be our chance.\nOr a greater threat…
   PL: Rozjuszony potwór oberwał potężnym ciosem.\nWygląda na zbitego z tropu tym niespodziewanym atakiem.\n\nTo może być nasza szansa.\nAlbo nasza zguba…
789. [Wydarzenie Anomalii [802801] — wariant 1 — wynik — porażka] 괴물을 향해 공격을 강행했다.\n\n그러나, 늘 그러하듯 공격은 비나갔고 오히려 상대를 자극만 하게되었다.
   źródło: AbEvents.json :: dataList[id=802801].failureDesc[#0]
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An attempt to counter the monster was made.\n\nHowever, it missed as expected, angering our foe further.
   PL: Mimo wszystko ruszyliśmy na potwora.\n\nAle jak zwykle cios chybił i tylko go rozdrażnił.

## Spotkanie z Anomalią [802901]: 크로머선택지1 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

790. [Wydarzenie Anomalii [802901] — tytuł] 크로머선택지1
   źródło: AbEvents.json :: dataList[id=802901].title
   limit: do 40 znaków
   EN: 크로머선택지1
   PL: Kromer: wybór 1
791. [Wydarzenie Anomalii [802901] — opis wydarzenia] 크로머는 생각을 정리했는지 이내 차분해져보인다.\n그러나 손에 들린 못은 차분한척하는 비수처럼 보인다.
   źródło: AbEvents.json :: dataList[id=802901].eventDesc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Kromer feigns the appearance of being calm and collected.\nBut the nail in her hand gleams like a poniard, waiting to tear through the facade of calm.
   PL: Kromer chyba uporządkowała myśli, bo wkrótce wygląda na spokojną.\nAle gwóźdź w jej dłoni przypomina sztylet, który tylko udaje spokój.
792. [Wydarzenie Anomalii [802901] — wstęp] 크로머의 눈빛이 예사롭지않아.\n뭔가를 증오하고 갈망하는 눈빛이야!
   źródło: AbEvents.json :: dataList[id=802901].prevDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There’s something foreboding about Kromer’s gaze.\nHer eyes are filled with hatred and yearning!
   PL: Spojrzenie Kromer nie wróży nic dobrego.\nTo spojrzenie pełne nienawiści i pragnienia!
793. [Wydarzenie Anomalii [802901] — pytanie / działanie] 크로머의 비수를 정면으로 받아낼 자는 누구인가?
   źródło: AbEvents.json :: dataList[id=802901].behaveDesc
   limit: do 120 znaków
   EN: Who will take Kromer’s pointed implement head-on?
   PL: Kto przyjmie na siebie sztylet Kromer?
794. [Wydarzenie Anomalii [802901] — wariant 1 — wynik — sukces] 크로머는 예상치 못한 공격에 당했다.\n증오와 갈망을 내뿜던 눈은 한순간 초점을 잃었다.\n\n차분한 척하던 비수는 아무에게도 닿지 못했다.\n그 비수는 차분히 떨어져 침묵했다.
   źródło: AbEvents.json :: dataList[id=802901].successDesc[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Kromer was struck by the unexpected counterattack.\nHer hateful eyes lost focus for a moment.\n\nThe sharp weapon in her hands failed to pierce anyone.\nIt fell to the ground in tranquilizing silence.
   PL: Kromer dała się zaskoczyć atakowi.\nOczy, z których biły nienawiść i pragnienie, na moment straciły ostrość.\n\nSztylet, który udawał spokój, nie dosięgnął nikogo.\nSpokojnie upadł i zamilkł.
795. [Wydarzenie Anomalii [802901] — wariant 1 — wynik — porażka] 크로머는 주춤했을 뿐 여유롭게 공격을 피했다.\n예상했다는 듯 뒤로 빠져 먹잇감을 찾는 눈빛으로 응시한다.\n\n어쩔 수 없이 누군가는 저 증오와 갈망을 받아내야한다.
   źródło: AbEvents.json :: dataList[id=802901].failureDesc[#0]
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Kromer stumbled for a moment, but deftly dodged the counterattack.\nShe backs down as if she expected this and glares into our group like a hunter seeking prey.\n\nSomeone has to be the victim of that hatred and yearning.
   PL: Kromer tylko się zachwiała i bez trudu uniknęła ataku.\nCofa się, jakby tego się spodziewała, i wpatruje się w nas wzrokiem szukającym ofiary.\n\nNie ma wyjścia - ktoś musi przyjąć na siebie tę nienawiść i to pragnienie.

## Spotkanie z Anomalią [803001]: 크로머선택지2 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

796. [Wydarzenie Anomalii [803001] — tytuł] 크로머선택지2
   źródło: AbEvents.json :: dataList[id=803001].title
   limit: do 40 znaków
   EN: 크로머선택지2
   PL: Kromer: wybór 2
797. [Wydarzenie Anomalii [803001] — opis wydarzenia] 크로머가 숨을 몰아쉬고 있어. 저렇게 변한 부작용인 걸까.\n\n자세는 흐트러졌고, 시선은 다른 어딘 가를 바라보고 있어.\n\n집중이 흐트러진 지금이라면, 크로머를 쓰러트릴 강력한 일격을 이뤄낼 수 있을지도 몰라.
   źródło: AbEvents.json :: dataList[id=803001].eventDesc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Kromer is breathing heavily. Perhaps it’s a side effect of the transformation.\n\nHer posture is unstable, and her eyes are looking elsewhere.\n\nWith her focus disrupted, we might be able to land a critical strike.
   PL: Kromer ciężko dyszy. Może to skutek uboczny tej przemiany.\n\nJej postawa się rozchwiała, a wzrok błądzi gdzieś indziej.\n\nTeraz, gdy jest rozkojarzona, może uda się zadać potężny cios, który ją powali.
798. [Wydarzenie Anomalii [803001] — wstęp] 크로머는 지쳤어. 곧 약점을 드러내겠지.
   źródło: AbEvents.json :: dataList[id=803001].prevDesc
   limit: do 120 znaków
   EN: Kromer’s getting fatigued. She’ll expose a vulnerability soon.
   PL: Kromer jest wyczerpana. Zaraz odsłoni słaby punkt.
799. [Wydarzenie Anomalii [803001] — pytanie / działanie] 어떤 수감자가 이 기회를 놓치지 않을 수 있을까?
   źródło: AbEvents.json :: dataList[id=803001].behaveDesc
   limit: do 120 znaków
   EN: Who will be able to seize that opportunity?
   PL: Który Grzesznik nie przepuści tej okazji?
800. [Wydarzenie Anomalii [803001] — wariant 1 — wynik — sukces] [{0}] 수감자는 크로머의 살덩이 주변을 배회하며 그 아이를 어지럽게 만들었어.\n\n곧, 빈틈이 확실하게 나타났지.\n[{0}] 수감자는  그걸 놓치지 않고 치명적인 공격을 찔러 넣었어.\n\n꽤 효과적이었던 것 같아. 크로머에게는 사라지지 않는 깊은 상처가 남았어.\n이제 끝인걸까?
   źródło: AbEvents.json :: dataList[id=803001].successDesc[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} circled around Kromer’s fleshy mass to disorient her.\n\nSoon enough, she let her guard down.\n{0} didn’t miss this chance to deliver a devastating blow.\n\nThat seemed pretty effective. A deep, indelible wound was left on Kromer’s body.\nCould this be it?
   PL: Grzesznik {0} krążył wokół mięsistego cielska Kromer, mącąc temu dziecku w głowie.\n\nWkrótce pojawiła się wyraźna luka.\nGrzesznik {0} nie przepuścił okazji i zadał śmiertelny cios.\n\nChyba był całkiem skuteczny. Na ciele Kromer została głęboka, niezatarta rana.\nCzy to już koniec?
801. [Wydarzenie Anomalii [803001] — wariant 1 — wynik — porażka] [{0}] 수감자는 크로머의 살덩이 주변을 배회하며 그 아이를 어지럽게 만들었어.\n\n'…아.'\n\n하지만 어쩐 일인 걸까. [{0}] 수감자는 갑자기 그 자리에서 돌처럼 굳어버렸어.\n\n꿀럭거리는 불쾌한 살점을 눈 앞에서 직접 보았기 때문일까, 아니면 하필이면 운 없이 마주친 크로머의 눈이 공포스러웠을까.\n\n아이는 칼 한 번 뽑아보지 못하고 다시 돌아왔어. 정신적으로 많이 지쳐보이는 것 같아.\n\n어쩔 수 없지. 하던 대로 싸워보는 수 밖에 없을 거야.
   źródło: AbEvents.json :: dataList[id=803001].failureDesc[#0]
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} circled around Kromer’s fleshy mass to disorient her.\n\n“…Ah.”\n\nHowever, for some unknown reason, {0} froze stiff on the spot.\n\nWas it the perturbation of witnessing her writhing flesh up close, or was it the fear that Kromer’s eyes struck?\n\nThe child couldn’t so much as try drawing their weapon before returning to your side. They seem mentally exhausted.\n\nThere’s little you can do about it. Just fight her the usual way.
   PL: Grzesznik {0} krążył wokół mięsistego cielska Kromer, mącąc temu dziecku w głowie.\n\n“…Ach.”\n\nAle co się stało? Grzesznik {0} nagle zastygł w miejscu jak kamień.\n\nCzy to dlatego, że zobaczył z bliska te bulgoczące, odrażające ochłapy mięsa, czy może na nieszczęście napotkał przerażające spojrzenie Kromer?\n\nBiedak wrócił, nie zdążywszy nawet dobyć broni. Wygląda na mocno wyczerpanego psychicznie.\n\nTrudno. Trzeba będzie walczyć jak dotąd.
802. [Dziennik wyniku [803001_cromer_success_1_1] — tekst] <color=#ebcaa2>[{0}]가 흐트러짐</color>
   źródło: AbEventsResultLog.json :: dataList[id=803001_cromer_success_1_1].content
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
803. [Dziennik wyniku [803001_cromer_failure_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#fe4b48>정신력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=803001_cromer_failure_1_1].content
   (powtórzenie elementu 634 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [803101]: 단수어선택지1 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

804. [Wydarzenie Anomalii [803101] — tytuł] 단수어선택지1
   źródło: AbEvents.json :: dataList[id=803101].title
   limit: do 40 znaków
   EN: 단수어선택지1
   PL: Bezgłowa Ryba: wybór 1
805. [Wydarzenie Anomalii [803101] — wstęp] 머리 없는 것의 배가 한계까지 커진 것 같아.
   źródło: AbEvents.json :: dataList[id=803101].prevDesc
   limit: do 120 znaków
   EN: That headless thing’s belly seems to have stretched to its limit.
   PL: Brzuch tego bezgłowego stwora chyba nabrzmiał do granic.
806. [Wydarzenie Anomalii [803101] — opis wydarzenia] 그것의 배에 새빨간 액체가 가득 채워졌어.\n금방이라도 쏟아낼 것만 같아.\n잘려나간 목 근처에 부글 거리는 피보라가 보여.
   źródło: AbEvents.json :: dataList[id=803101].eventDesc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Its abdomen has filled with red liquid.\nIt looks like it might expel it at any moment.\nA bubbling splash of blood can be seen around its severed neck.
   PL: Jego brzuch wypełnił się szkarłatnym płynem.\nChyba zaraz go z siebie wyrzuci.\nPrzy odciętej szyi kipi krwawa piana.
807. [Wydarzenie Anomalii [803101] — pytanie / działanie] 누가 저 목을 틀어 막을 수 있을까?
   źródło: AbEvents.json :: dataList[id=803101].behaveDesc
   limit: do 120 znaków
   EN: Who could jam its throat shut?
   PL: Kto zdoła zatkać tę szyję?
808. [Wydarzenie Anomalii [803101] — wariant 1 — wynik — sukces] [{0}] 수감자가 다급하게 달려가 목 근처를 올려다 보았어.\n이미 잘려나간 목을 틀어 막을 수단은 없었지.\n[{0}] 수감자가 생각 끝에 무기를 들어 뱃가죽을 반으로 갈라 버렸어.\n강하게 뿜어져 나올 액체는 힘없이 바닥으로 주륵, 흘러내려 버렸지.
   źródło: AbEvents.json :: dataList[id=803101].successDesc[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} quickly ran over and looked up at its neck.\nThe Sinner had no means to seal a severed throat.\nAfter a quick brainstorm, {0} used their weapon to cut its belly open.\nLiquid spilled out onto the ground, losing all of its built-up pressure.
   PL: Grzesznik {0} podbiegł w pośpiechu i spojrzał w górę, na szyję.\nNie było czym zatkać szyi, która już była odcięta.\nPo namyśle Grzesznik {0} uniósł broń i rozpłatał skórę brzucha na pół.\nPłyn, który miał trysnąć z impetem, bezsilnie pociekł na ziemię.
809. [Wydarzenie Anomalii [803101] — wariant 1 — wynik — porażka] [{0}] 수감자는 다급하게 달려가 목을 베어내었어.\n 하지만 이미 잘려나간 목이 조금 짧아져 봐야, 터져 나올 피분수를 막아낼 리 만무하지.\n\n”실수했군.”\n\n어느 수감자가 읊조렸지만, 이미 주워 담을 수 없게 되었어.\n기회는 한 번 뿐이었거든.
   źródło: AbEvents.json :: dataList[id=803101].failureDesc[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} quickly ran over and cut its neck.\nHowever, shortening an already sliced throat wasn’t going to weaken that bloody stream.\n\n“A mistake.”\n\nOne Sinner commented, but what is done is done.\nThere was only one chance, and it has been squandered.
   PL: Grzesznik {0} podbiegł w pośpiechu i ciął szyję.\nAle skrócenie odciętej już szyi o kawałek w żaden sposób nie powstrzyma fontanny krwi, która zaraz tryśnie.\n\n“Pomyłka.”\n\nmruknął któryś z Grzeszników, ale tego nie dało się już cofnąć.\nSzansa była tylko jedna.
810. [Dziennik wyniku [803101_waterFish_success_1_1] — tekst] <color=#ebcaa2>[{0}]의 몸통</color> <color=#e30000>체력 - {1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=803101_waterFish_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]’s body</color> <color=#e30000>loses {1} HP.</color>
   PL: <color=#ebcaa2>Tułów [{0}]:</color> <color=#e30000>HP -{1}</color>
811. [Dziennik wyniku [803101_waterFish_failure_1_1] — tekst] <color=#ebcaa2>[{0}]가 스킬</color> <color=#e30000>[{1}]</color><color=#ebcaa2>을 사용</color>
   źródło: AbEventsResultLog.json :: dataList[id=803101_waterFish_failure_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}, {1}
   EN: <color=#ebcaa2>[{0}] uses the skill</color> <color=#e30000>[{1}]</color>!
   PL: <color=#ebcaa2>[{0}] używa umiejętności</color> <color=#e30000>[{1}]</color><color=#ebcaa2>.</color>

## Spotkanie z Anomalią [803201]: 골목파수견선택지1 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

812. [Wydarzenie Anomalii [803201] — tytuł] 골목파수견선택지1
   źródło: AbEvents.json :: dataList[id=803201].title
   limit: do 40 znaków
   EN: 골목파수견선택지1
   PL: Zaułkowy Pies Stróżujący: wybór 1
813. [Wydarzenie Anomalii [803201] — wstęp] 우렛 소리가 모여들고 자색 섬광이 잦아오네.그것들은 어디로 향해야 할까?
   źródło: AbEvents.json :: dataList[id=803201].prevDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Thunderous roars gather and violet sparks grow restless.\nWhere should they go?
   PL: Zbierają się gromy, fioletowe błyski gęstnieją.\nDokąd powinny trafić?
814. [Wydarzenie Anomalii [803201] — opis wydarzenia] 전봇대 사이 사이로 보랏빛 불꽃이 이리저리 뛰어다니고 있어.\n잡아 가두지 않으면, 불길한 일이 벌어지겠지.
   źródło: AbEvents.json :: dataList[id=803201].eventDesc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Purple flashes are jumping between the poles.\nIf they aren’t captured, something bad will happen.
   PL: Między słupami elektrycznymi skaczą tu i tam fioletowe iskry.\nJeśli ich nie złapiemy i nie zamkniemy, stanie się coś złego.
815. [Wydarzenie Anomalii [803201] — pytanie / działanie] 누가 저 악동들을 잡아 가둘 수 있을까?
   źródło: AbEvents.json :: dataList[id=803201].behaveDesc
   limit: do 120 znaków
   EN: Who will nab those pesky bolts?
   PL: Kto zdoła złapać i zamknąć te urwisy?
816. [Wydarzenie Anomalii [803201] — wariant 1 — wynik — sukces] [{0}] 수감자는 자신의 무기를 땅에 박아 넣었어.\n”미친 건가?”\n외마디 탄식이 터져나왔지만, 이내 그 말이 틀렸음을 모두가 알 수 있었지.\n굵다란 낙뢰는 [{0}] 수감자의 무기에 빨려 들 듯 들어가 땅 속에 녹아들었어.\n”…그리고 전도 되겠군요.”\n그 말대로, 무기 가까이에 서 있던 전봇대에는 수용되지 못한 불꽃이 뛰어들어갔어.\n골목의 주인은 우습게도 도리어 감전되어 버렸지.
   źródło: AbEvents.json :: dataList[id=803201].successDesc[#0]
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} lodged their weapon into the ground.\n“Did you fry your brains?”\nSomeone outcried, but it took little time for that concern to be proven wrong.\nThe bulky bolt of lightning gravitated toward the Sinner’s weapon and was sucked into the ground.\n“…It will then be conducted.”\nIndeed, the rejected sparks jumped into the utility pole near the weapon.\nIronically enough, the king of the alleyway was struck by electricity.
   PL: Grzesznik {0} wbił broń w ziemię.\n“Zwariowałeś?”\nWyrwał się czyjś okrzyk, ale wkrótce wszyscy zrozumieli, że to nieprawda.\nGruby piorun wpadł w broń Grzesznika {0}, jakby został wessany, i rozpłynął się w ziemi.\n“…A zatem prąd zostanie odprowadzony.”\nI rzeczywiście, iskry, których ziemia nie zdołała przyjąć, wskoczyły do słupa stojącego tuż przy broni.\nPana zaułka, o ironio, poraził prąd.
817. [Wydarzenie Anomalii [803201] — wariant 1 — wynik — porażka] [{0}] 수감자는 자신의 무기를 땅에 박아 넣으려 했어.\n노린 것은 날뛰는 불꽃을 땅 속으로 숨어들게 하는 것.\n”…너무 낮아요. 여기로 오지 않을 거예요.”\n정말 그 말대로, 굵다란 낙뢰는 뒤도 돌아보지 않고 전봇대 쪽으로 흘러 들어갔어.\n”야, 위험해 보이는데… 저거?”\n안타깝게도, 골목의 주인은 붉은 빛의 번개도 다루는 능력이 생겨버렸어.
   źródło: AbEvents.json :: dataList[id=803201].failureDesc[#0]
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} lodged their weapon into the ground.\nThe Sinner was trying to guide the rampaging sparks to the earth.\n“…It’s too low. It won’t strike here.”\nIndeed, the bulky bolt of lightning directly headed for the utility poles without hesitation.\n“Oi, doesn’t that look… grim?”\nUnfortunately, the king of the alleyway now had red lightning under its command.
   PL: Grzesznik {0} próbował wbić broń w ziemię.\nChodziło o to, by szalejące iskry schowały się pod ziemię.\n“…Za nisko. Tutaj nie uderzy.”\nI rzeczywiście, gruby piorun, nie oglądając się, popłynął prosto w stronę słupów.\n“Ej, to chyba… groźnie wygląda?”\nNiestety pan zaułka zyskał moc władania także czerwonymi błyskawicami.
818. [Dziennik wyniku [803201_lightningBeast_success_1_1] — tekst] <color=#ebcaa2>[{0}]이</color> <color=#e30000>[{1}]</color> {2}<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=803201_lightningBeast_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}] gains</color> {2} <color=#e30000>[{1}]</color>.
   PL: <color=#ebcaa2>[{0}] zyskuje</color> <color=#e30000>[{1}]</color> {2}<color=#ebcaa2>.</color>
819. [Dziennik wyniku [803201_lightningBeast_failure_1_1] — tekst] <color=#ebcaa2>[{0}]이</color> 스킬 <color=#e30000>[{1}]</color><color=#ebcaa2>를 사용</color>
   źródło: AbEventsResultLog.json :: dataList[id=803201_lightningBeast_failure_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}, {1}
   EN: <color=#ebcaa2>[{0}] uses</color> the skill <color=#e30000>[{1}]</color>!
   PL: <color=#ebcaa2>[{0}] używa</color> umiejętności <color=#e30000>[{1}]</color><color=#ebcaa2>.</color>

## Spotkanie z Anomalią [851001]: Blubbering Toad (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

820. [Wydarzenie Anomalii [851001] — tytuł] 울음 두꺼비
   źródło: AbEvents.json :: dataList[id=851001].title
   limit: do 40 znaków
   EN: Blubbering Toad
   PL: Zapłakana Ropucha
821. [Wydarzenie Anomalii [851001] — wstęp] 두꺼비가 숨을 크게 들이마시는 것 같아.
   źródło: AbEvents.json :: dataList[id=851001].prevDesc
   limit: do 120 znaków
   EN: The toad seems to be taking a huge breath.
   PL: Ropucha chyba nabiera głęboko powietrza.
822. [Wydarzenie Anomalii [851001] — opis wydarzenia] 두꺼비는 한껏 배를 부풀리면서 숨을 들이켰지.\n왕방울 만한 그 두 눈에는 푸른 눈물이 그렁그렁 맺혀있었어.\n아마 두꺼비가 입을 열어버리는 순간 동굴의 온 사방으로 음울한 감정이 퍼져나가겠지.\n울지 못하도록 하는 게 좋을 거야.
   źródło: AbEvents.json :: dataList[id=851001].eventDesc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The toad had taken a deep breath, inflating its belly.\nA blue teardrop or two welled in its huge, round eyes.\nThis cavern will be filled with an air of gloom once its mouth opens.\nIt would be best to knock the wind out of it.
   PL: Ropucha nabrała powietrza, wydymając brzuch do granic.\nW jej wyłupiastych oczach wielkich jak spodki wezbrały niebieskie łzy.\nGdy tylko otworzy pysk, całą jaskinię wypełni posępny nastrój.\nLepiej nie dać jej się rozpłakać.
823. [Wydarzenie Anomalii [851001] — pytanie / działanie] 어떤 수감자가 그 울음을 멈출 수 있을까?
   źródło: AbEvents.json :: dataList[id=851001].behaveDesc
   limit: do 120 znaków
   EN: Who will stop its cry from coming forth?
   PL: Który Grzesznik zdoła powstrzymać jej płacz?
824. [Wydarzenie Anomalii [851001] — wariant 1 — wynik — sukces] “이건 좀 너무한 처사가 아닐까 하네만…”\n\n[{0}] 수감자는 부풀어 있는 울음 주머니를 힘차게 내리쳤어.\n\n”파핫!”\n\n맥 빠지는 소리가 한 차례 울려퍼졌어.\n\n”꾸앙…”\n\n도로 홀쭉해진 두꺼비는 훌쩍훌쩍 울고만 있어. 자기 뜻대로 크게 울고만 싶었지만, 그러지조차 못한게 원망스러웠겠지.\n\n”음울하군.”\n\n영 찝찝하겠지만… 좋은 기회인 건 부정할 수 없을 거야.
   źródło: AbEvents.json :: dataList[id=851001].successDesc[#0]
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: “I do worry that this might be a little cruel…”\n\n{0} gut-punched the inflated vocal sac.\n\n“Pfarhk!”\n\nA deflating sound rang out in the cave.\n\n“Croough…”\n\nShrunk back to a slim shape, the toad sniffled. It must have been frustrated that it couldn’t cry out loud like it wanted to.\n\n“How gloomy.”\n\nThough it might have left a bad taste… an opportunity is still an opportunity.
   PL: “Zda się, iż to postępek nazbyt okrutny, wszak…”\n\nGrzesznik {0} z całej siły uderzył w nabrzmiały worek głosowy.\n\n“Pfff!”\n\nRozległ się żałosny odgłos uchodzącego powietrza.\n\n“Kłaaa…”\n\nRopucha, znów chuda, tylko pochlipuje. Chciała zapłakać głośno, po swojemu, a nawet tego jej odmówiono - musi czuć żal.\n\n“Posępnie.”\n\nNiesmak pozostaje… ale nie da się zaprzeczyć, że to dobra okazja.
825. [Wydarzenie Anomalii [851001] — wariant 1 — wynik — porażka] [{0}] 수감자는 두꺼비에게 다가갔어.\n\n”꾸악!”\n\n안타깝게도, [{0}] 수감자가 너무 조심스러웠던 탓이었을까.\n다가갔을 때는 이미, 한껏 부푼 입이 열리며 끝없이 우울한 소리가 울려 퍼지고 있었어.\n\n”꾸엥… 꾸엥… 꾸엥…”\n\n[{0}] 수감자는 울음 속에 갇혀 자신의 정신을 잃어버렸어.\n그저, 두꺼비와 똑같은 울음만 반복할 뿐이야.
   źródło: AbEvents.json :: dataList[id=851001].failureDesc[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} approached the toad.\n\n“Croak!”\n\nPerhaps the Sinner was a bit too careful.\n\nWhen {0} got to the toad, its mouth had already begun to open, exhaling a staggeringly gloomy sound.\n\n“Croohoo… Croohic… Croohoo…”\n\n{0} lost consciousness, trapped in sorrow.\nNow they merely cry, just as the toad does.
   PL: Grzesznik {0} podszedł do ropuchy.\n\n“Kłak!”\n\nNiestety, może Grzesznik {0} był zbyt ostrożny?\nGdy podszedł, nadęty pysk już się otwierał, a wokół rozbrzmiewał bezbrzeżnie smętny dźwięk.\n\n“Kłeee… kłeee… kłeee…”\n\nGrzesznik {0}, uwięziony w płaczu, postradał zmysły.\nTeraz tylko powtarza ten sam płacz co ropucha.
826. [Dziennik wyniku [851001_cryingtoad_success_1_1] — tekst] <color=#ebcaa2>[{0}] 흐트러짐</color>
   źródło: AbEventsResultLog.json :: dataList[id=851001_cryingtoad_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}
   EN: <color=#ebcaa2>[{0}] got Staggered!</color>
   PL: <color=#ebcaa2>[{0}] wpada w stan przełamania</color>
827. [Dziennik wyniku [851001_cryingtoad_success_1_2] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#80c9ff>정신력 +{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=851001_cryingtoad_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#80c9ff>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> <color=#80c9ff>heals {1} SP.</color>
   PL: <color=#ebcaa2>[{0}]:</color> <color=#80c9ff>Poczytalność +{1}</color>
828. [Dziennik wyniku [851001_cryingtoad_failure_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#fe4b48>정신력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=851001_cryingtoad_failure_1_1].content
   (powtórzenie elementu 634 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [851901]: Kqe-1j-23 (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

829. [Wydarzenie Anomalii [851901] — tytuł] kqe-1j-23
   źródło: AbEvents.json :: dataList[id=851901].title
   limit: do 40 znaków
   EN: Kqe-1j-23
   PL: Kqe-1j-23
830. [Wydarzenie Anomalii [851901] — wstęp] 기계팔은 땅을 향해 손을 벌리고 있어. 무얼 하려는 걸까?
   źródło: AbEvents.json :: dataList[id=851901].prevDesc
   limit: do 120 znaków
   EN: The mechanical arm is reaching for the ground. What is it up to?
   PL: Mechaniczne ramię wyciąga dłoń ku ziemi. Co zamierza?
831. [Wydarzenie Anomalii [851901] — opis wydarzenia] 기계 인형은 땅 위로 전선을 뻗었어.\n그러곤 마치 뿌리처럼 전선을 땅 속으로 꽂아 넣었지.\n부족한 전력을 충전이라도 하려는 걸까?\n\n‘협조하십시오!’\n\n가슴에 달린 화면에는 그런 말이 띄워져 있었지.\n\n”…저거, 그러니까 지금은 아무런 행동을 못한다는 거 아닌가요?”\n\n수감자들은 전혀 협조할 생각이 없어보이네.
   źródło: AbEvents.json :: dataList[id=851901].eventDesc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The mechanical puppet stretched its wires onto the ground.\nThose wires then dug underneath like roots.\nIs it trying to get electricity from the floor?\n\nThe robot’s terminal printed out:\n\n<Please Cooperate!>\n\n“…Hold on, doesn’t that mean it can’t do anything while it’s charging?”\n\nThe Sinners seem rather unwilling to listen to its request.
   PL: Mechaniczna lalka rozciągnęła przewody po ziemi.\nA potem wbiła je w głąb niczym korzenie.\nCzyżby chciała uzupełnić brakujący prąd?\n\n‘Proszę o współpracę!’\n\nTaki napis wyświetlił się na ekranie na jej piersi.\n\n“…To znaczy, że teraz nic nie może zrobić, prawda?”\n\nGrzesznicy chyba wcale nie zamierzają współpracować.
832. [Wydarzenie Anomalii [851901] — pytanie / działanie] 어떤 수감자가 충전을 방해할 수 있을까?
   źródło: AbEvents.json :: dataList[id=851901].behaveDesc
   limit: do 120 znaków
   EN: Who can sabotage its attempts to charge up?
   PL: Który Grzesznik zdoła przeszkodzić w ładowaniu?
833. [Wydarzenie Anomalii [851901] — wariant 1 — wynik — sukces] [{0}] 수감자는 재빠르게 다가갔어.\n기계 인형은 어떠한 움직임도 보이지 않아. 완벽한 기회인 셈이지.\n맑고 청명한 소리가 공간 안에 울려 퍼졌어.\n[{0}] 수감자가 휘두른 일격이 깨끗하게 기계 인형의 축전기 부분을 날려버렸지.\n\n’협조… 혀…ㅂ…@#@%!%^#$’\n\n곧이어 화면에는 알 수 없는 글자만 가득하게 되더니, 이내 툭 하고 꺼져 버렸어.\n완벽한 일격이었어. 그렇지?
   źródło: AbEvents.json :: dataList[id=851901].successDesc[#0]
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} moved quickly.\nThe mechanical puppet remained still—a perfect opportunity.\nA clear sound soon rang in the area.\nThe Sinner delivered a powerful attack that shattered the puppet’s capacitor.\n\n<Please Cooperrr… Csdk…ppra…@#@%!%^#$>\n\nThe terminal was filled with random letters shortly before turning off.\nWhat a perfect strike, wasn’t it?
   PL: Grzesznik {0} błyskawicznie podbiegł.\nMechaniczna lalka ani drgnie. Idealna okazja.\nPrzestrzeń wypełnił czysty, dźwięczny odgłos.\nCios Grzesznika {0} gładko strącił kondensator mechanicznej lalki.\n\n‘Współpra… pro…sz…@#@%!%^#$’\n\nZaraz potem ekran zapełnił się niezrozumiałymi znakami, aż w końcu cicho pyknął i zgasł.\nIdealny cios. Prawda?
834. [Wydarzenie Anomalii [851901] — wariant 1 — wynik — porażka] [{0}] 수감자는 재빠르게 다가갔어.\n기계 인형은 어떠한 움직임도 보이지 않아. 완벽한 기회인 셈이지.\n하지만.\n\n”자, 잠깐!”\n\n다른 수감자들이 말릴 새도 없이, [{0}] 수감자의 공격은 기계 인형이 꽂아 넣고 있는 전선을 향해 날아들었어.\n고압의 전류가 흐르는 곳에 무기를 가져다 대면, 어떻게 될지는 굳이 말하지 않아도 뻔하지.\n[{0}] 수감자는 그 자리에서 감전 당한 채로 굳어버렸어.\n다행히 죽지는 않았지만, 반대로 죽기를 바랬던 기계 인형은 아랑곳 않고 전선을 뽑아 움직이기 시작했지.\n어쩔 수 없어.\n항상 뜻대로만 되진 않잖아?
   źródło: AbEvents.json :: dataList[id=851901].failureDesc[#0]
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} moved quickly.\nThe mechanical puppet remained still—a perfect opportunity.\nBut alas…\n\n“W-Wait!”\n\nBefore the others could warn them, {0}’s weapon struck the wires that the puppet had plugged into the floor.\nIt should go without saying that touching a high-voltage current with anything remotely conductive has its consequences.\n{0} was zapped stiff by the electricity.\nFortunately, the shock wasn’t deadly, but the machine began to move… now pulling its wires off the ground.\nSuch as it is.\nThings don’t always go as planned, do they?
   PL: Grzesznik {0} błyskawicznie podbiegł.\nMechaniczna lalka ani drgnie. Idealna okazja.\nAle…\n\n“Cz-czekaj!”\n\nZanim inni Grzesznicy zdążyli zareagować, cios Grzesznika {0} poleciał w przewody, które lalka wbijała w ziemię.\nCo się dzieje, gdy przyłożyć broń do czegoś, przez co płynie prąd wysokiego napięcia, nie trzeba chyba mówić.\nPorażony Grzesznik {0} zastygł w miejscu.\nNa szczęście przeżył, za to mechaniczna lalka, której życzyliśmy śmierci, jak gdyby nigdy nic wyrwała przewody i ruszyła.\nTrudno.\nNie zawsze wszystko idzie po naszej myśli, prawda?
835. [Dziennik wyniku [851901_kqe_success_1_1] — tekst] <color=#ebcaa2>[{0}]</color> [{1}] <color=#ebcaa2>전부 소모</color>
   źródło: AbEventsResultLog.json :: dataList[id=851901_kqe_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> <color=#ebcaa2>expends all</color> [{1}].
   PL: <color=#ebcaa2>[{0}]:</color> [{1}] <color=#ebcaa2>(zużyto w całości)</color>
836. [Dziennik wyniku [851901_kqe_success_1_2] — tekst] <color=#ebcaa2>[{0}] 흐트러짐</color>
   źródło: AbEventsResultLog.json :: dataList[id=851901_kqe_success_1_2].content
   (powtórzenie elementu 826 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
837. [Dziennik wyniku [851901_kqe_success_1_3] — tekst] <color=#ebcaa2>[{0}]</color> %[{1}] {2}/%<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=851901_kqe_success_1_3].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}]</color> <color=#ebcaa2>gains</color> %{2} [{1}]/%.
   PL: <color=#ebcaa2>[{0}] zyskuje</color> %[{1}] {2}/%<color=#ebcaa2>.</color>
838. [Dziennik wyniku [851901_kqe_failure_1_1] — tekst] <color=#ebcaa2>[{0}]</color> %[{1}] {2}, [{3}] {4}/%<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=851901_kqe_failure_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}, {3}, {4}
   EN: <color=#ebcaa2>[{0}]</color> <color=#ebcaa2>gains</color> %{2} [{1}] and {4} [{3}]/%.
   PL: <color=#ebcaa2>[{0}] zyskuje</color> %[{1}] {2}, [{3}] {4}/%<color=#ebcaa2>.</color>
839. [Dziennik wyniku [851901_kqe_failure_1_2] — tekst] <color=#ebcaa2>[{0}]</color> %[{1}] {2}/%<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=851901_kqe_failure_1_2].content
   (powtórzenie elementu 837 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [852701]: My Form Empties (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

840. [Wydarzenie Anomalii [852701] — tytuł] 나는 비워내느니
   źródło: AbEvents.json :: dataList[id=852701].title
   limit: do 40 znaków
   EN: My Form Empties
   PL: Moja Postać Się Opróżnia
841. [Wydarzenie Anomalii [852701] — wstęp] 조각상은 여전히 평온한 것만 같아. 무슨 생각을 하고 있는 걸까?
   źródło: AbEvents.json :: dataList[id=852701].prevDesc
   limit: do 120 znaków
   EN: The statue looks as tranquil as ever. What could it be thinking?
   PL: Posąg wciąż wydaje się spokojny. O czym myśli?
842. [Wydarzenie Anomalii [852701] — opis wydarzenia] 저건, 바라보는 것 만으로도 마음이 평안해지는 기분이 들어.\n조각상은 만인의 고통과 번뇌를 스스로 대신 끌어 안아 속에 삼키는 듯해.\n그 속에 자신은 없는 거야. 모두가 있을 뿐이지.\n모두가 조각상을 바라보며 전의를 상실하고 있는 것도 당연한 일일 지도 몰라.\n하지만 그 누구도 타인의 고뇌를 대신 할 수는 없는 법이야.\n가짜 연민에 모두 홀리기 전에, 누군가는 저 조각상을 부숴야만 해.
   źródło: AbEvents.json :: dataList[id=852701].eventDesc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It feels as though you find peace in merely looking at it.\nThe statue seems to be embracing the agony and anguish of all.\nThere is no self within—only everyone.\nIt can only make sense that one would lose the will to fight.\nHowever, no man can wholly shoulder another’s suffering in their stead.\nBefore we all are allured by its false compassion, someone has to break the statue.
   PL: Na sam jego widok w sercu zapada spokój.\nPosąg zdaje się brać na siebie cierpienia i udręki wszystkich i połykać je w głębi.\nNie ma w nim jego samego. Są tylko wszyscy.\nNic dziwnego, że patrząc na posąg, wszyscy tracą wolę walki.\nAle nikt nie może wziąć na siebie cudzej udręki.\nZanim fałszywe współczucie omami wszystkich, ktoś musi rozbić ten posąg.
843. [Wydarzenie Anomalii [852701] — pytanie / działanie] 어떤 수감자가 거짓말쟁이를 조각 내버릴 수 있을까?
   źródło: AbEvents.json :: dataList[id=852701].behaveDesc
   limit: do 120 znaków
   EN: Who will be able to break this deceitful statue?
   PL: Który Grzesznik zdoła roztrzaskać tego kłamcę?
844. [Wydarzenie Anomalii [852701] — wariant 1 — wynik — sukces] [{0}] 수감자는 고개를 절레 절레 흔들었어.\n주변을 둘러보니 모두들 조각상 아래에 고개를 조아리고 있었어. 어떤 이는 독경 비슷한 것을 하기도 했지.\n[{0}] 수감자는 느꼈던 평온함이 그저 세뇌에 당하고 있었다는 걸 깨달았어.\n진실을 알게 된 신도들이 그 우두머리에게 갖는 감정이 어떤 것인지는, 말을 하지 않아도 알겠지.\n강력한 공격이 조각상을 흩뜨렸고, 모두들 제정신을 차리게 되었어.
   źródło: AbEvents.json :: dataList[id=852701].successDesc[#0]
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} shook their head.\nAs they looked around, the Sinner saw that everyone else was bowing to the statue. Some were uttering odd mantras as well.\n{0} realized that such tranquility was the result of brainwashing.\nThere is no need to describe how the worshippers would have felt upon realizing this truth.\nA powerful attack shattered the statue, and everybody returned to their senses.
   PL: Grzesznik {0} pokręcił głową.\nRozejrzał się: wszyscy kłaniali się nisko u stóp posągu. Ktoś nawet recytował coś jakby sutry.\nGrzesznik {0} zrozumiał, że spokój, który czuł, był po prostu praniem mózgu.\nCo czują wyznawcy wobec przywódcy, gdy poznają prawdę - nie trzeba mówić.\nPotężny cios rozbił posąg, a wszyscy odzyskali zmysły.
845. [Wydarzenie Anomalii [852701] — wariant 1 — wynik — porażka] [{0}] 수감자는 터벅, 터벅 조각상을 향해 걸어갔어.\n그 누구도 저지할 수가 없었지. 모두가 조각상 아래에 고개를 조아리고 있었으니.\n[{0}] 수감자의 입에서는 독경 같은 것이 시종일관 흘러나오고 있었지.\n그건 자세히 들어보니 고해였어. 자신이 갖고 있던 온갖 부정적인 과거와 생각들을 읊고 있을 뿐이었지.\n[{0}] 수감자는 그럴 수록 마음이 가벼워지고 모든 것을 용서 받는 것만 같은 기분이 들었지만, 당연히 그럴 리는 없어.\n가짜 신부는 그 고해를 듣는 둥 마는 둥, 자신의 힘을 원상복구할 시간을 벌고 있었을 뿐이니까.\n이제…\n시간이 되었구나.
   źródło: AbEvents.json :: dataList[id=852701].failureDesc[#0]
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} trudged their way to the statue, feet heavy like its stone.\nNo one could stop the Sinner, as all were busy lowering their heads and bowing to it.\n{0} murmured some sort of mantra along the way.\nListening closely, it was a confession. The Sinner was uttering all the negative pasts and thoughts in their mind.\n{0} felt that their heart grew lighter and forgiveness grew closer as they divulged, but it was not to come.\nThe fake bodhisattva was only biding its time to restore its strength, paying little attention to the confession.\nAnd now…\nTime is up.
   PL: Grzesznik {0} człapał noga za nogą w stronę posągu.\nNikt nie mógł go zatrzymać, bo wszyscy kłaniali się nisko u stóp posągu.\nZ ust Grzesznika {0} przez cały czas płynęło coś na kształt sutry.\nGdy się wsłuchać, była to spowiedź. Wyliczał całą swoją złą przeszłość i wszystkie ciemne myśli.\nGrzesznik {0} czuł, że im dłużej mówi, tym lżej mu na sercu, jakby wszystko zostało mu wybaczone - ale oczywiście tak nie było.\nFałszywy kapłan ledwie słuchał tej spowiedzi, zyskując tylko czas na odzyskanie sił.\nA teraz…\nnadszedł czas.
846. [Dziennik wyniku [852701_statue_success_1_1] — tekst] <color=#ebcaa2>[{0}] 흐트러짐</color>
   źródło: AbEventsResultLog.json :: dataList[id=852701_statue_success_1_1].content
   (powtórzenie elementu 826 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
847. [Dziennik wyniku [852701_statue_failure_1_1] — tekst] <color=#ebcaa2>[{0}] 업보 제거</color>
   źródło: AbEventsResultLog.json :: dataList[id=852701_statue_failure_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}
   EN: <color=#ebcaa2>[{0}]’s Karma was resolved.</color>
   PL: <color=#ebcaa2>[{0}]: karma usunięta</color>
848. [Dziennik wyniku [852701_statue_failure_1_2] — tekst] 모든 인격에게 무작위로 업보가 내림
   źródło: AbEventsResultLog.json :: dataList[id=852701_statue_failure_1_2].content
   limit: do 120 znaków
   EN: Karma strikes every Sinner randomly!
   PL: Karma spada losowo na wszystkie Tożsamości
849. [Dziennik wyniku [852701_statue_failure_1_3] — tekst] <color=#ebcaa2>[{0}] 흐트러짐</color>
   źródło: AbEventsResultLog.json :: dataList[id=852701_statue_failure_1_3].content
   (powtórzenie elementu 826 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [91030201]: Tango of Poultry Passion (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

850. [Wydarzenie Anomalii [91030201] — tytuł] 닭의 열정적인 탱고
   źródło: AbEvents.json :: dataList[id=91030201].title
   limit: do 40 znaków
   EN: Tango of Poultry Passion
   PL: Namiętne Tango Kurczęcia
851. [Wydarzenie Anomalii [91030201] — opis wydarzenia] 실과 바늘을 든 닭이 똘망거리는 눈으로 수감자들을 바라본다.\n어차피 누군가는 해야 한다. 저 눈망울을 무시할 수 있을리 없다.
   źródło: AbEvents.json :: dataList[id=91030201].eventDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The chicken holding some stitching supplies pleads with chicky eyes.\nSomeone has to do this. Those eyes cannot be ignored.
   PL: Kurczę z igłą i nicią patrzy na Grzeszników błyszczącymi oczkami.\nKtoś i tak musi to zrobić. Nie sposób zignorować tych oczek.
852. [Wydarzenie Anomalii [91030201] — pytanie / działanie] 가장 손기술이 좋은 수감자는 누구일까?
   źródło: AbEvents.json :: dataList[id=91030201].behaveDesc
   limit: do 120 znaków
   EN: Who has the hands for this task?
   PL: Który Grzesznik ma najzręczniejsze ręce?
853. [Wydarzenie Anomalii [91030201] — wariant 1 — wynik — sukces] [{0}] 수감자는 어쩔 수 없다는 듯 쭈뼛거리며 나섰다.\n"음..."\n실과 바늘을 받아들고 닭의 등 뒤에 앉았다.\n그리고는 서툴지만 정석적인 방법으로 봉합해 나갔다.\n"끼엡."\n다행히 그것은 봉합의 고통까지 느끼지는 않는 것 같다.\n봉합을 마친 순간, 그것은 고맙다는 듯 [{0}] 수감자에게 안겨들었다.\n"기에에!"\n[{0}] 수감자는 당혹스러워했다.
   źródło: AbEvents.json :: dataList[id=91030201].successDesc[#0]
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} hesitantly stepped forward.\n“Mmh…”\nTaking the needle and thread, the Sinner sat behind the chicken.\nWith awkward but careful hands, they began to stitch the seam with a standard method.\n“Kieph.”\nFortunately, it doesn’t seem to feel the pain of the needle.\nOnce the sewing was done, it hopped into {0}’s lap as if to thank them.\n“Kieeh!”\n{0} was pleasantly perplexed.
   PL: Grzesznik [{0}] wystąpił naprzód niepewnie, jakby nie miał wyjścia.\n“Hm…”\nWziął igłę i nić, po czym usiadł za kurczęciem.\nI zaczął zszywać, niezgrabnie, ale jak należy.\n“Kiep.”\nNa szczęście to coś chyba nie czuje bólu zszywania.\nGdy tylko skończył, to coś wskoczyło w ramiona Grzesznika [{0}], jakby chciało podziękować.\n“Kieee!”\nGrzesznik [{0}] był zakłopotany.
854. [Wydarzenie Anomalii [91030201] — wariant 1 — wynik — porażka] [{0}] 수감자는 의기양양하게 다가갔다.\n"어디..."\n실과 바늘을 받아들고 닭의 등 뒤에 앉았다.\n하지만 기세와는 달리, 점점 삐뚤빼뚤하게 실이 그어져 간다.\n"기에엑!"\n봉합을 채 다 마치기도 전에, 닭은 [{0}] 수감자를 밀쳐냈다.\n"...이럴거면 혼자 하면 됐잖아?"\n그러고는 실과 바늘을 빼앗아 자신이 직접 봉합하더니, 어디론가로 사라졌다.\n[{0}] 수감자는 당혹스러울 뿐이다.
   źródło: AbEvents.json :: dataList[id=91030201].failureDesc[#0]
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} confidently stepped forward.\n“Let’s see…”\nTaking the needle and thread, the Sinner sat behind the chicken.\nIn spite of the initial confidence, however, their stitches became gradually wry.\n“Kieerh!”\nBefore {0} could finish, the chicken pushed the Sinner away.\n“…Why didn’t you do it yourself in the first place?”\nIt snatched the supplies back to sew itself up, then walked out of sight.\n{0} was left perplexed.
   PL: Grzesznik [{0}] podszedł pewnym krokiem.\n“No to…”\nWziął igłę i nić, po czym usiadł za kurczęciem.\nAle wbrew tej pewności szew wychodził coraz bardziej krzywy.\n“Kieeek!”\nNim skończył zszywać, kurczę odepchnęło Grzesznika [{0}].\n“…To mogłem od razu zrobić to sam, nie?”\nPo czym wyrwało mu igłę i nić, samo się zszyło i gdzieś zniknęło.\nGrzesznikowi [{0}] pozostało tylko zakłopotanie.

## Spotkanie z Anomalią [804501]: Shock Centipede (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

855. [Wydarzenie Anomalii [804501] — tytuł] 충격 지네
   źródło: AbEvents.json :: dataList[id=804501].title
   limit: do 40 znaków
   EN: Shock Centipede
   PL: Skolopendra Porażająca
856. [Wydarzenie Anomalii [804501] — wstęp] 지네가 또아리를 틀려는 듯 몸을 꿈틀대고 있어.
   źródło: AbEvents.json :: dataList[id=804501].prevDesc
   limit: do 120 znaków
   EN: The centipede writhes as if to coil up.
   PL: Skolopendra wije się, jakby chciała zwinąć się w kłębek.
857. [Wydarzenie Anomalii [804501] — opis wydarzenia] 충격 지네의 몸이 점점 한 곳을 향해 말려들어 가고 있어.\n"전류가 모여들고 있는 것 같군."\n그 말대로, 말려든 몸에 중심으로부터 파직거리는 불꽃이 보이는 것 같아.\n모으지 못하게 하는 편이, 좋을 것 같은데.
   źródło: AbEvents.json :: dataList[id=804501].eventDesc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Shock Centipede's body is starting to coil up into one spot.\n"It seems electricity is gathering."\nAs the Sinner pointed out, sparks are flying from the center of its coiled body.\nIt might be a good idea to stop it.
   PL: Ciało Skolopendry Porażającej coraz ciaśniej zwija się wokół jednego punktu.\n“Wygląda na to, że zbiera się prąd.”\nI rzeczywiście, ze środka zwiniętego ciała chyba sypią się trzaskające iskry.\nLepiej nie pozwolić jej go zebrać.
858. [Wydarzenie Anomalii [804501] — pytanie / działanie] 어떤 수감자가 멈춰 세울 수 있을까?
   źródło: AbEvents.json :: dataList[id=804501].behaveDesc
   limit: do 120 znaków
   EN: Who will be able to stop it?
   PL: Który Grzesznik zdoła ją powstrzymać?
859. [Wydarzenie Anomalii [804501] — wariant 1 — wynik — sukces] [{0}] 수감자는 있는 힘껏 지네를 내려 찍었어.\n"오오…!"\n단단해 보이던 그 철판에 커다란 균열이 생겼어.\n정말 지네를 멈춰 세운 걸까?\n흔치 않은 기회를 잡은 것일지도 모르겠네.
   źródło: AbEvents.json :: dataList[id=804501].successDesc[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] struck at the Shock Centipede's carapace.\n"Ohh...!"\nA crack opened up in its hard-looking armor.\nCould it really have stopped the centipede?\nThis ought to be a rare opportunity.
   PL: Grzesznik {0} z całej siły uderzył w skolopendrę.\n“Ooo…!”\nW pancerzu, który wyglądał na tak twardy, pojawiło się duże pęknięcie.\nCzy naprawdę udało się ją zatrzymać?\nMoże to rzadka okazja.
860. [Wydarzenie Anomalii [804501] — wariant 1 — wynik — porażka] [{0}] 수감자는 있는 힘껏 지네를 내려 찍었어.\n하지만…\n저장된 힘이 바깥으로 마구 뛰쳐나온 것일까?\n지네의 중심으로 부터 커다란 소리와 함께 엄청난 불꽃이 튀어올랐어.\n당연하게도, [{0}] 수감자는 그 충격에 휩싸여버렸지.\n다행일까, [{0}] 수감자는 그저 바깥으로 밀려나갔을 뿐 큰 상처는 없었지만…\n지네는 단단히 화가 난 것 같네.\n대비하는게 좋겠지?
   źródło: AbEvents.json :: dataList[id=804501].failureDesc[#0]
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] struck at the Shock Centipede's carapace.\nAlas...\nCould the stored power have sprung forth?\nTremendous showers of sparks popped out of the Centipede's center along with a thunderous boom.\nNaturally, [{0}] was knocked away by the shockwave.\nFortunately enough, it only pushed the Sinner away and did little harm...\nBut the Centipede looks quite angry.\nIt'd be a good idea to brace up, right?
   PL: Grzesznik {0} z całej siły uderzył w skolopendrę.\nAle…\nCzyżby nagromadzona moc wyrwała się na zewnątrz?\nZe środka skolopendry z ogłuszającym hukiem trysnęła potężna fontanna iskier.\nOczywiście fala uderzeniowa pochłonęła Grzesznika {0}.\nNa szczęście, jeśli można tak powiedzieć, Grzesznika {0} tylko odrzuciło i obyło się bez poważnych ran…\nAle skolopendra chyba porządnie się wściekła.\nLepiej się przygotować, prawda?
861. [Dziennik wyniku [804501_electriccentipede_success_1_1] — tekst] <color=#ebcaa2>[{0}] %[{1}] {2}/%<color=#ebcaa2> 감소</color>
   źródło: AbEventsResultLog.json :: dataList[id=804501_electriccentipede_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}] loses %{2} [{1}]/%</color>
   PL: <color=#ebcaa2>[{0}]: %[{1}] {2}/%<color=#ebcaa2> mniej</color>
862. [Dziennik wyniku [804501_electriccentipede_success_1_2] — tekst] <color=#ebcaa2>[{0}]의 모든 부위가</color> %[{1}] {2}/%<color=#ebcaa2>을 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=804501_electriccentipede_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>All of [{0}]’s parts</color> <color=#ebcaa2>gain</color> %{2} [{1}]/%
   PL: <color=#ebcaa2>Wszystkie części [{0}] zyskują</color> %[{1}] {2}/%<color=#ebcaa2>.</color>
863. [Dziennik wyniku [804501_electriccentipede_failure_1_1] — tekst] <color=#ebcaa2>[{0}] %[{1}] {2}/%<color=#ebcaa2> 증가</color>
   źródło: AbEventsResultLog.json :: dataList[id=804501_electriccentipede_failure_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}] gains %{2} [{1}]/%</color>
   PL: <color=#ebcaa2>[{0}]: %[{1}] {2}/%<color=#ebcaa2> więcej</color>
864. [Dziennik wyniku [804501_electriccentipede_failure_1_2] — tekst] <color=#ebcaa2>[{0}]</color> %[{1}] {2}/%<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=804501_electriccentipede_failure_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}]</color> <color=#ebcaa2>gains</color> %{2} [{1}]/%
   PL: <color=#ebcaa2>[{0}] zyskuje</color> %[{1}] {2}/%<color=#ebcaa2>.</color>

## Spotkanie z Anomalią [804601]: Drifting Fox (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

865. [Wydarzenie Anomalii [804601] — tytuł] 떠돌이 여우
   źródło: AbEvents.json :: dataList[id=804601].title
   limit: do 40 znaków
   EN: Drifting Fox
   PL: Włóczęga Lis
866. [Wydarzenie Anomalii [804601] — wstęp] 저 낡아 빠진 우산이, 저 여우의 몸을 보호해 줄 수나 있을까.
   źródło: AbEvents.json :: dataList[id=804601].prevDesc
   limit: do 120 znaków
   EN: Could those ragged umbrellas protect that fox, really?
   PL: Czy te podarte parasole w ogóle zdołają osłonić tego lisa?
867. [Wydarzenie Anomalii [804601] — opis wydarzenia] 떠돌이 여우의 근처에는 우산들이 세워져 있었지.\n낡고, 헤지고, 구멍 뚫린 낡은 우산 말이야.\n언제부터 있었을지 모를 그 우산은 여우를 보호하려고 하는 것 같기는 했지만, 정작 그 기능을 제대로 하고 있진 않는 것 같아.\n"……."\n수감자 중 하나가 여우의 앞으로 천천히 걸어나갔어.\n여우도 누군가 다가옴을 알아챘지만, 소리내어 그르렁거리지도, 기쁘다는 듯 표정을 풀고 있지도 않아.\n그저 항상 그 곳에 있었다는 듯, 자신의 자리를 지킬 뿐이었지.
   źródło: AbEvents.json :: dataList[id=804601].eventDesc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Old umbrellas are lined up around the Drifting Fox.\nOld, worn, holed umbrellas.\nThe umbrellas look like they've been standing there for Wings know how long trying to protect the fox, but it certainly doesn't seem like they're doing a good job at it.\n"……."\nThen, a Sinner slowly walked toward it.\nThe fox noticed the Sinner approaching, but it doesn't growl, nor does it happily relax.\nIt stays still, keeping its ever-constant place.
   PL: Wokół Włóczęgi Lisa stały parasole.\nStare, zniszczone, dziurawe parasole.\nNie wiadomo, od kiedy tu stoją; chyba miały chronić lisa, ale wcale dobrze tego nie robią.\n“…”\nJeden z Grzeszników powoli podszedł do lisa.\nLis zauważył, że ktoś się zbliża, ale ani nie warczy, ani nie rozpogadza się z radości.\nPo prostu trwa na swoim miejscu, jakby był tu od zawsze.
868. [Wydarzenie Anomalii [804601] — pytanie / działanie] 어떤 수감자가 여우의 앞으로 나아갔을까?
   źródło: AbEvents.json :: dataList[id=804601].behaveDesc
   limit: do 120 znaków
   EN: Who approached the fox?
   PL: Który Grzesznik podszedł do lisa?
869. [Wydarzenie Anomalii [804601] — wariant 1 — wynik — sukces] [{0}] 수감자는 여우를 향해 나아가다, 어느 낡은 우산 안에 들어섰어.\n우산이라는 이름이 무색하게도, 그 안에는 바깥으로부터 내리는 빗물이 뚝뚝 흘러넘치고 있었고.\n춥디 추운 바람과 습한 감각이 우산 아래에 있는 수감자에게 밀려 들어왔지.\n"……."\n하지만 [{0}] 수감자는 알 수 없는 미소를 지으며 하늘을 향해 고개를 들었어.\n언젠가는 이 비 또한 그칠 거라는 걸 알듯이.
   źródło: AbEvents.json :: dataList[id=804601].successDesc[#0]
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] walked toward the fox before getting under a worn umbrella.\nDespite being an umbrella, it allowed numerous drops of rain to fall through it.\nChilling winds and damp air brush against the Sinner under the umbrella.\n"……."\nBut [{0}] raised their head up to see the sky, making a profound smile.\nAs if the Sinner knew the rain will stop someday.
   PL: Grzesznik {0} szedł w stronę lisa, aż wszedł pod jeden ze starych parasoli.\nWbrew nazwie parasola przez materiał kapała deszczówka.\nGrzesznika pod parasolem owiał przenikliwie zimny wiatr i wilgoć.\n“…”\nAle Grzesznik {0} uśmiechnął się zagadkowo i uniósł głowę ku niebu.\nJakby wiedział, że i ten deszcz kiedyś ustanie.
870. [Wydarzenie Anomalii [804601] — wariant 1 — wynik — porażka] [{0}] 수감자는 여우를 향해 나아가다, 어느 낡은 우산 안에 들어섰어.\n우산이라는 이름이 무색하게도, 그 안에는 바깥으로부터 내리는 빗물이 뚝뚝 흘러넘치고 있었고.\n춥디 추운 바람과 습한 감각이 우산 아래에 있는 수감자에게 밀려 들어왔지.\n"…하아."\n[{0}] 수감자는 커다란 한숨과 함께 고개를 떨궜어.\n멀찍이서 바라보고 있는 사람은 모르겠지만,\n그 아래에 있는 자가 느끼고 있을 우울과 침잠, 그 자체 였을 거야.
   źródło: AbEvents.json :: dataList[id=804601].failureDesc[#0]
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] walked toward the fox before getting under a worn umbrella.\nDespite being an umbrella, it allowed numerous drops of rain to fall through it.\nChilling winds and damp air brush against the Sinner under the umbrella.\n"…Haah."\n[{0}] drooped down with a large sigh.\nIt may not be easy to notice from afar,\nbut it must have been the cumulation of gloom and dampening the person under the umbrella felt.
   PL: Grzesznik {0} szedł w stronę lisa, aż wszedł pod jeden ze starych parasoli.\nWbrew nazwie parasola przez materiał kapała deszczówka.\nGrzesznika pod parasolem owiał przenikliwie zimny wiatr i wilgoć.\n“…Haa.”\nGrzesznik {0} z ciężkim westchnieniem zwiesił głowę.\nKto patrzy z daleka, może tego nie dostrzec,\nale ten pod parasolem musiał czuć samo przygnębienie i zapadanie się w sobie.
871. [Dziennik wyniku [804601_umbrellafox_success_1_1] — tekst] <color=#ebcaa2>모든 [{0}]이</color> <color=#00ff9c>최대 체력의 {1}만큼 피해</color>
   źródło: AbEventsResultLog.json :: dataList[id=804601_umbrellafox_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#00ff9c>, {0}, {1}
   EN: <color=#ebcaa2>All [{0}]</color> <color=#00ff9c>take damage by {1} of Max HP</color>
   PL: <color=#ebcaa2>Wszyscy [{0}]</color> <color=#00ff9c>otrzymują obrażenia równe {1} maks. HP</color>
872. [Dziennik wyniku [804601_umbrellafox_success_1_2] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#00ff9c>정신력 {1} 소모</color>
   źródło: AbEventsResultLog.json :: dataList[id=804601_umbrellafox_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#00ff9c>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> <color=#00ff9c>loses {1} SP</color>
   PL: <color=#ebcaa2>[{0}]:</color> <color=#00ff9c>Poczytalność -{1}</color>
873. [Dziennik wyniku [804601_umbrellafox_failure_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#00ff9c>정신력 {1} 소모</color>
   źródło: AbEventsResultLog.json :: dataList[id=804601_umbrellafox_failure_1_1].content
   (powtórzenie elementu 872 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [804701]: So That No One Will Cry (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

874. [Wydarzenie Anomalii [804701] — tytuł] 누구도 울지 않도록
   źródło: AbEvents.json :: dataList[id=804701].title
   limit: do 40 znaków
   EN: So That No One Will Cry
   PL: Aby Nikt Nie Płakał
875. [Wydarzenie Anomalii [804701] — wstęp] 저주 받은 나무 인형의 움직임이 멈춰버렸어.\n무슨 일일까?
   źródło: AbEvents.json :: dataList[id=804701].prevDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The cursed wooden doll has stopped moving.\nWhat could be going on?
   PL: Przeklęta drewniana lalka znieruchomiała.\nCo się dzieje?
876. [Wydarzenie Anomalii [804701] — opis wydarzenia] 그 나무 인형은 마치 아무 일도 없다는 듯 꼿꼿하게 멈춰 서있어.\n고개는 살짝 떨군 채, 가만히 자신의 몸에 붙은 부적들을 살피기라도 하는 것처럼…\n아님, 수감자들에게 붙은 부적을 살펴보기라도 하는 것 처럼.\n"……."\n그러자 수감자들은 홀리기라도 한 듯 멈춰선 나무 인형을 향해 천천히 걸어갔어.\n방금 전 까지만 해도 싸우고 있었던 사실을 잊은 것 처럼.\n그러고는, 자신들의 몸에 있던 부적을 하나, 둘 떼어내기 시작했어.\n대체 무슨 일이 일어나고 있는 걸까?
   źródło: AbEvents.json :: dataList[id=804701].eventDesc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The wooden doll stopped in place as if nothing was happening.\nIts head was tilted slightly downward like it was examining its talismans...\nOr perhaps it could have been looking at the Sinners' talismans.\n"……."\nAs if possessed, the Sinners began to walk toward the wooden doll.\nIt was like they forgot they were fighting just moments ago.\nAnd they started removing the talismans entangled on their bodies.\nJust what could be going on?
   PL: Drewniana lalka stoi sztywno i nieruchomo, jakby nic się nie działo.\nZ lekko pochyloną głową, jakby przyglądała się talizmanom na własnym ciele…\nalbo jakby przyglądała się talizmanom na Grzesznikach.\n“…”\nWtedy Grzesznicy, jak urzeczeni, zaczęli powoli iść w stronę znieruchomiałej lalki.\nJakby zapomnieli, że jeszcze przed chwilą walczyli.\nA potem zaczęli odklejać z siebie talizmany, jeden po drugim.\nCo tu się właściwie dzieje?
877. [Wydarzenie Anomalii [804701] — pytanie / działanie] 누가 저 부적들을 그러 모아 돌려줄 수 있을까?
   źródło: AbEvents.json :: dataList[id=804701].behaveDesc
   limit: do 120 znaków
   EN: Who will gather the talismans and return them?
   PL: Kto zbierze te talizmany i je odda?
878. [Wydarzenie Anomalii [804701] — wariant 1 — wynik — sukces] [{0}] 수감자는 떼어낸 부적들을 모아 나무 인형 앞에 섰어.\n그것은 그저 물끄러미 바라보는 것 같아.\n아니, 어쩌면 그건 착각일 뿐이고 수감자의 마음이 동했던 것 뿐일지도 모르지.\n본래 있던 곳에 돌려두어야겠다는 마음 말이야.\n[{0}] 수감자는 그대로 손을 뻗어 부적 다발을 건넸고…\n부적들은 마치 끌어 당겨지듯, 인형에게로 돌아갔어.\n"누구도 울지 않도록…"\n[{0}] 수감자는 가볍게 읊조리고선, 자리로 돌아왔어.
   źródło: AbEvents.json :: dataList[id=804701].successDesc[#0]
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] gathered the detached talismans and stood before the wooden doll.\nIt seems to be gazing silently.\nOr, maybe it was just the Sinner's conscience making it seem that way.\nThe eagerness to return the talismans to where they were.\n[{0}] extended their arm to hand over the stack of talismans...\nAs if drawn by a magnet, the talismans flew toward the doll.\n"So that no one will cry..."\nAfter muttering the phrase, [{0}] came back to their position.
   PL: Grzesznik {0} zebrał odklejone talizmany i stanął przed drewnianą lalką.\nTa chyba tylko się w niego wpatruje.\nA może to złudzenie i po prostu coś poruszyło się w sercu Grzesznika.\nChęć, by oddać je tam, gdzie było ich miejsce.\nGrzesznik {0} wyciągnął rękę i podał plik talizmanów…\na talizmany, jakby coś je przyciągało, wróciły do lalki.\n“Aby nikt nie płakał…”\nwyszeptał Grzesznik {0} i wrócił na miejsce.
879. [Wydarzenie Anomalii [804701] — wariant 1 — wynik — porażka] [{0}] 수감자는 떼어낸 부적들을 모아 나무 인형 앞에 섰어.\n"……."\n그것은 조금 삐걱거리더니, [{0}] 수감자를 향해 손을 뻗었어.\n[{0}] 수감자는 부적을 가져가려는 것이라고 생각했는지, 부적 묶음을 내밀었지만,\n"앗!"\n나무로 이루어진 손은 그대로 궤도를 바꾸어 수감자의 몸에 닿고 말았지.\n그 순간, [{0}] 수감자의 몸에 붙어 있던 부적이 전부 꾸물럭거리더니, 질척한 핏물로 변해 사라지고 말았어.\n…좋은 느낌은 아닌 것 같아. 그렇지?
   źródło: AbEvents.json :: dataList[id=804701].failureDesc[#0]
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] gathered the detached talismans and stood before the wooden doll.\n"……."\nIt creaked a little, then stretched a hand at [{0}].\nThinking it's to retrieve the talismans, [{0}] handed over the stack,\n"Ah!"\nThe wooden hand changed its trajectory and touched the Sinner's body.\nAt that moment, all the talismans on [{0}] began writhing before melting into sticky blood.\n…That doesn't bode well, does it?
   PL: Grzesznik {0} zebrał odklejone talizmany i stanął przed drewnianą lalką.\n“…”\nLalka lekko zaskrzypiała i wyciągnęła rękę ku Grzesznikowi {0}.\nGrzesznik {0} chyba pomyślał, że chce zabrać talizmany, bo podał jej plik,\n“Ach!”\nale drewniana dłoń zmieniła kierunek i dotknęła jego ciała.\nW tej chwili wszystkie talizmany na ciele Grzesznika {0} zaczęły się wić, po czym zmieniły się w lepką, krwawą ciecz i zniknęły.\n…To chyba nie wróży nic dobrego, prawda?
880. [Dziennik wyniku [804701_nobodygonnacry_success_1_1] — tekst] <color=#ebcaa2>누구도 울지 않도록</color>에게 다시 붙여진 저주 부적 5 <color=#ebcaa2>부여</color>
   źródło: AbEventsResultLog.json :: dataList[id=804701_nobodygonnacry_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>
   EN: <color=#ebcaa2>So That No One Will Cry gains</color> 5 Reattached Curse Talisman
   PL: <color=#ebcaa2>Aby Nikt Nie Płakał:</color> Ponownie przyklejony talizman klątwy 5 <color=#ebcaa2>(nałożono)</color>
881. [Dziennik wyniku [804701_nobodygonnacry_success_1_2] — tekst] [{0}] 수감자에게 다음 턴에 <color=#00ff9c>{1} {2}</color> 부여
   źródło: AbEventsResultLog.json :: dataList[id=804701_nobodygonnacry_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#00ff9c>, </color>, {0}, {1}, {2}
   EN: [{0}] gains <color=#00ff9c>{2} {1}</color> next turn
   PL: Grzesznik [{0}] w następnej turze otrzymuje <color=#00ff9c>{1} {2}</color>
882. [Dziennik wyniku [804701_nobodygonnacry_failure_1_1] — tekst] <color=#ebcaa2>[{0}]</color> 수감자가 가지고 있는 <color=#ebcaa2>{1} 전부 소멸</color>
   źródło: AbEventsResultLog.json :: dataList[id=804701_nobodygonnacry_failure_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}
   EN: <color=#ebcaa2>All {1} removed</color> from <color=#ebcaa2>[{0}]</color>
   PL: <color=#ebcaa2>Grzesznik [{0}]</color> traci <color=#ebcaa2>cały efekt {1}</color>

## Spotkanie z Anomalią [804801]: Fairy Gentleman (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

883. [Wydarzenie Anomalii [804801] — tytuł] 신사 요정
   źródło: AbEvents.json :: dataList[id=804801].title
   limit: do 40 znaków
   EN: Fairy Gentleman
   PL: Wróżkowy Dżentelmen
884. [Wydarzenie Anomalii [804801] — wstęp] 코가 비뚤어질 것만 같은 술기운이 퍼져오고 있어.
   źródło: AbEvents.json :: dataList[id=804801].prevDesc
   limit: do 120 znaków
   EN: An intoxicating smell fills the air, it could almost get you drunk.
   PL: Unosi się woń trunku tak mocna, że aż w nosie kręci.
885. [Wydarzenie Anomalii [804801] — opis wydarzenia] 신사 요정은 즐겁다는 듯 웃으며 말했어.\n"후후… 이렇게나 많이 들이켰을 줄이야."\n짧게 딸꾹거리는 소리도 올라왔지.\n"아주 살짝… 당황 했지 뭔가."\n요정은 그렇게 말하면서 손에 들고 있던 잔을 입가로 가져다 대.\n"앗! 저거, 해장 하려는 거 아냐?"\n"계속 정신을 못차리게 해야하오!"\n…요정이 잔을 기울이지 못하게 해야만 할 것 같아.
   źródło: AbEvents.json :: dataList[id=804801].eventDesc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Fairy Gentleman spoke with a jolly laugh.\n"Huhu... Didn't think this much would be gulped down."\nA short hiccup could also be heard.\n"I admit, it caught me off guard a tiny bit... Just a tiny bit."\nThe fairy then puts the cup in his hand to his mouth.\n"Hey! Is that thing trying to sober up?"\n"We must keep the blackguard disoriented!"\n…It seems the fairy must be stopped from drinking from the cup.
   PL: Wróżkowy Dżentelmen roześmiał się wesoło i rzekł:\n“Hu, hu… Kto by pomyślał, że tyle w siebie wleję.”\nWyrwała mu się też krótka czkawka.\n“Odrobinkę… mnie to zaskoczyło, przyznaję.”\nMówiąc to, Dżentelmen podnosi do ust kielich, który trzyma w dłoni.\n“Ej! On chyba chce wytrzeźwieć?”\n“Nie wolno nam dać mu oprzytomnieć!”\n…Chyba trzeba nie dopuścić, żeby przechylił kielich.
886. [Wydarzenie Anomalii [804801] — pytanie / działanie] 누가 저 잔을 빼앗아 올 수 있을까?
   źródło: AbEvents.json :: dataList[id=804801].behaveDesc
   limit: do 120 znaków
   EN: Who will take the cup from the gentleman?
   PL: Kto zdoła odebrać mu ten kielich?
887. [Wydarzenie Anomalii [804801] — wariant 1 — wynik — sukces] [{0}] 수감자는 배를 높이 쳐들고 있는 요정의 앞에 섰어.\n"아, 아무리 자네라고 해도, 이것까지 나눌 수는 없지 않겠나?"\n[{0}]  수감자는 아무런 말도 하지 않아, 그저 물끄러미 쳐다볼 뿐이야.\n"…크흠."\n미동도, 하지 않아.\n"…아, 알겠네! 조금이라면… 나누어 주지."\n[{0}] 수감자는 고개를 가로 저었어.\n"설마, 전부 내놓으라는 건가?"\n[{0}] 수감자는 고개를 끄덕였어.\n"자넨…"\n"후, 하하. 알겠네. 내가 졌군. 가져가시게나."\n[{0}] 수감자는 그제야 엷게 웃으며 잔을 받았어.
   źródło: AbEvents.json :: dataList[id=804801].successDesc[#0]
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] stood before the gentleman's mountainous belly.\n"Ah, I couldn't share this with you, even if you're a privileged guest."\nInstead of demanding it, [{0}] just stares into the fairy.\n"...Ahem."\nCompletely still, not moving a muscle.\n"...A-Alright, alright! I can give you... a little bit."\n[{0}] shook their head.\n"Are you... telling me to give you all of it?"\nThe Sinner nodded.\n"You..."\n"Fuu, haha. Fine, I've lost. You can have this."\n[{0}] finally made a light smile as they claimed the cup.
   PL: Grzesznik {0} stanął przed Dżentelmenem, który dumnie wypinał brzuch.\n“Ach, nawet tobie, mój drogi, tego nie oddam, nie sądzisz?”\nGrzesznik {0} nic nie mówi, tylko patrzy na niego bez słowa.\n“…Ehem.”\nAni drgnie.\n“…N-no dobrze! Odrobinką… mogę się podzielić.”\nGrzesznik {0} pokręcił głową.\n“Chyba nie chcesz, żebym oddał wszystko?”\nGrzesznik {0} skinął głową.\n“Ty…”\n“Hu, ha, ha. Dobrze. Przegrałem. Bierz.”\nDopiero wtedy Grzesznik {0} uśmiechnął się blado i przyjął kielich.
888. [Wydarzenie Anomalii [804801] — wariant 1 — wynik — porażka] [{0}] 수감자는 배를 높이 쳐들고 있는 요정의 앞에 섰어.\n"아, 아무리 자네라고 해도, 이것까지 나눌 수는 없지 않겠나?"\n[{0}] 수감자는 아무런 말도 하지 않아, 그저 물끄러미 쳐다볼 뿐이야.\n"…크흠."\n미동도, 하지 않아.\n"…그렇게 있어보아야 내 대답이 바뀌지는 않네만?"\n요정은 호탕하게 웃더니, 잔에 든 것을 그대로 뱃속에 털어 넣어 버렸지.\n"아무리 그대라지만, 내 간이며 쓸개를 다 내줄 수는 없지 않겠나? 하하."\n[{0}] 수감자는 풀이 죽은 채로 돌아왔어.
   źródło: AbEvents.json :: dataList[id=804801].failureDesc[#0]
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] stood before the gentleman's mountainous belly.\n"Ah, I couldn't share this with you, even if you're a privileged guest."\nInstead of demanding it, [{0}] just stares into the fairy.\n"...Ahem."\nCompletely still, not moving a muscle.\n"...Standing like that won't change my answer, you know?"\nAfter vigorous laughter, the fairy gulped down all of the cup's content into his stomach.\n"As much as I care about you, I couldn't give you everything I have, could I? Haha."\nDefeated, [{0}] returned.
   PL: Grzesznik {0} stanął przed Dżentelmenem, który dumnie wypinał brzuch.\n“Ach, nawet tobie, mój drogi, tego nie oddam, nie sądzisz?”\nGrzesznik {0} nic nie mówi, tylko patrzy na niego bez słowa.\n“…Ehem.”\nAni drgnie.\n“…Takie sterczenie nie zmieni mojej odpowiedzi, wiesz?”\nDżentelmen roześmiał się tubalnie i wlał całą zawartość kielicha prosto do brzucha.\n“Choćbyś był mi nie wiem jak drogi, własnej wątroby ci przecież nie oddam, prawda? Ha, ha.”\nGrzesznik {0} wrócił z opuszczoną głową.
889. [Dziennik wyniku [804801_gentlefairy_success_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#00ff9c>체력 +{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=804801_gentlefairy_success_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#00ff9c>, {0}, {1}
   EN: <color=#ebcaa2>[{0}]</color> <color=#00ff9c>heals {1} HP</color>
   PL: <color=#ebcaa2>[{0}]:</color> <color=#00ff9c>HP +{1}</color>
890. [Dziennik wyniku [804801_gentlefairy_success_1_2] — tekst] <color=#ebcaa2>[{0}]</color> %[{1}] {2}, [{3}] {4}, [{5}], {6}/%<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=804801_gentlefairy_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, {0}, {1}, {2}, {3}, {4}, {5}, {6}
   EN: <color=#ebcaa2>[{0}]</color> <color=#ebcaa2>gains</color> %{2} [{1}], {4} [{3}], and {6} [{5}]/%
   PL: <color=#ebcaa2>[{0}] zyskuje</color> %[{1}] {2}, [{3}] {4}, [{5}], {6}/%<color=#ebcaa2>.</color>
891. [Dziennik wyniku [804801_gentlefairy_failure_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#00ff9c>체력 +{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=804801_gentlefairy_failure_1_1].content
   (powtórzenie elementu 889 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
892. [Dziennik wyniku [804801_gentlefairy_failure_1_2] — tekst] <color=#ebcaa2>[{0}]</color> %[{1}] {2}, [{3}] {4}, [{5}], {6}/%<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=804801_gentlefairy_failure_1_2].content
   (powtórzenie elementu 890 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [1040101]: Looking for a Drone (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

893. [Wydarzenie Anomalii [1040101] — tytuł] 드론을 찾다.
   źródło: AbEvents.json :: dataList[id=1040101].title
   limit: do 40 znaków
   EN: Looking for a Drone
   PL: Szukanie drona.
894. [Wydarzenie Anomalii [1040101] — opis wydarzenia] 탐색을 잘할 수 있는 수감자가 도움이 될 거 같다.
   źródło: AbEvents.json :: dataList[id=1040101].eventDesc
   limit: do 120 znaków
   EN: A Sinner good at searching should be able to help.
   PL: Przyda się Grzesznik, który umie dobrze szukać.
895. [Wydarzenie Anomalii [1040101] — pytanie / działanie] 어느 수감자가 하는 게 효율적일까?
   źródło: AbEvents.json :: dataList[id=1040101].behaveDesc
   limit: do 120 znaków
   EN: Who will be the most efficient at the job?
   PL: Który Grzesznik zrobi to najsprawniej?
896. [Wydarzenie Anomalii [1040101] — wariant 1 — wynik — sukces] [{0}] 수감자는 잔해를 뒤적거리다가 이곳 저곳에 상처가 날 수 밖에 없었다.\n다행이라고 해야할까, 우리는 그 속에서 작은 앰플 하나를 발견할 수 있었다.\n"기껏 얻었는데…"\n다른 수감자들은 병 주고 약 주냐며 탄식을 토로했다.\n…다음에 시계를 돌려주리라 약속하고서 방을 나서는 수 밖에 없었다.
   źródło: AbEvents.json :: dataList[id=1040101].successDesc[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Several wounds were left on [{0}]'s hands while rummaging through the wreckage.\nFortunately, we were able to find a small ampule in it.\n"After going through that trouble..."\nThe other Sinners sighed at the ultimately pointless haul.\n...We had to leave the room with my promise that I'll turn the clock for them next time.
   PL: Grzebiąc w szczątkach, Grzesznik {0} nieuchronnie kaleczy się tu i ówdzie.\nCzy to szczęście? Wśród nich znaleźliśmy małą ampułkę.\n“Wreszcie coś, a tu…”\nPozostali Grzesznicy wzdychali, że najpierw rany, potem lekarstwo.\n…Musiałem obiecać, że następnym razem nakręcę dla nich zegar, i pozostało nam tylko opuścić pokój.
897. [Wydarzenie Anomalii [1040101] — wariant 1 — wynik — porażka] 부서진 부품 조각들은 생각보다 날카로웠다.\n"…!"\n[{0}] 수감자는 잔해를 뒤적거리다가 이곳 저곳에 상처가 날 수 밖에 없었다.\n"없나 본데."그러고도 몇 분이나 찾아보았지만, 특별히 건질 수 있을만한 것은 찾지 못했다.\n"……."\n수감자들의 눈빛에 뒤통수가 따끔거린다.
   źródło: AbEvents.json :: dataList[id=1040101].failureDesc[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The broken debris was sharper than expected.\n"…!"\nSeveral wounds were left on [{0}]'s hands while rummaging through the wreckage.\n"Guess there's nothing."\nNothing useful could be found after several more minutes of searching.\n"……."\nI feel the resentful glares of the Sinners on my back.
   PL: Odłamki części były ostrzejsze, niż się wydawało.\n“…!”\nGrzebiąc w szczątkach, Grzesznik {0} nieuchronnie kaleczy się tu i ówdzie.\n“Chyba nic tu nie ma.”Szukaliśmy jeszcze kilka minut, ale nie znalazło się nic wartego zabrania.\n“…”\nCzuję na karku kłujące spojrzenia Grzeszników.

## Spotkanie z Anomalią [1040301]: Poking at the Egg (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

898. [Wydarzenie Anomalii [1040301] — tytuł] 알 건드리기
   źródło: AbEvents.json :: dataList[id=1040301].title
   limit: do 40 znaków
   EN: Poking at the Egg
   PL: Trącanie jaja
899. [Wydarzenie Anomalii [1040301] — opis wydarzenia] 그동안 환상체에게서 선물을 얻어왔던 걸 떠올려 보면,\n이 던전을 헤쳐나갈 유용한 무언가를 얻게 될 지도 모르는 일이다.
   źródło: AbEvents.json :: dataList[id=1040301].eventDesc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Considering our experiences with receiving gifts from Abnormalities,\nwe might just be able to get something to help with exploring the dungeon here.
   PL: Skoro dotąd dostawaliśmy od Anomalii prezenty,\nmoże i teraz zdobędziemy coś, co pomoże przebrnąć przez ten loch.
900. [Wydarzenie Anomalii [1040301] — pytanie / działanie] 어느 수감자가 하는게 효과적일까?\n섬세한 쪽이 다루기 편하겠지.
   źródło: AbEvents.json :: dataList[id=1040301].behaveDesc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Who will be the most effective at the job?\nA delicate hand will have an easier time.
   PL: Który Grzesznik zrobi to najskuteczniej?\nNajłatwiej pójdzie komuś delikatnemu.
901. [Wydarzenie Anomalii [1040301] — wariant 1 — wynik — sukces] "우와!"\n[{0}] 수감자가 알을 만지자, 알에서 빛이 나기 시작했다.\n그러더니, 알은 순식간에 결정의 형태로 굳어서 보석과 같은 모습으로 변해 버렸다.\n"이건 가져갈만 할 것 같은데."\n[{0}] 수감자는 뭔가 지친듯한 표정이었지만, 특별히 몸에 문제는 없는 듯 했다.\n우리는 보석 같은 그 무언가를 들고 방을 떠났다.
   źródło: AbEvents.json :: dataList[id=1040301].successDesc[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Whoa!"\n[{0}] touched the egg. It started glowing.\nSoon afterwards, it hardened and turned into a uniquely shaped gem.\n"This looks worth taking."\n[{0}] seemed rather tired, but there wasn't anything off about the body as far as we could see.\nWe left the place with the gem in our possession.
   PL: “Rany!”\nGdy Grzesznik {0} dotyka jaja, to zaczyna świecić.\nPo chwili jajo w mgnieniu oka krzepnie w kryształ i zmienia się w coś na kształt klejnotu.\n“To chyba warto zabrać.”\nGrzesznik {0} wygląda na jakby wyczerpanego, ale z ciałem chyba wszystko w porządku.\nZabraliśmy to coś podobnego do klejnotu i opuściliśmy pokój.
902. [Wydarzenie Anomalii [1040301] — wariant 1 — wynik — porażka] "우와!"\n[{0}] 수감자가 알을 만지자, 알에서 빛이 나기 시작했다.\n하지만 알은 이내 바스라지며 사라져버렸다.\n"윽…"\n[{0}] 수감자 만이 손에 알 수 없는 상처를 입었을 뿐이었다.\n게다가, 뭔가 지친듯 표정이 썩 좋지 않았다.\n…[{0}] 수감자를 다독이며, 우리는 방을 떠났다.
   źródło: AbEvents.json :: dataList[id=1040301].failureDesc[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Whoa!"\n[{0}] touched the egg. It started glowing.\nHowever, the egg soon crumbled into dust.\n"Ugh..."\nA mysterious wound was left on [{0}]'s hand.\nAnd the Sinner seemed tired as well.\n...We left the room, consoling [{0}].
   PL: “Rany!”\nGdy Grzesznik {0} dotyka jaja, to zaczyna świecić.\nAle jajo zaraz kruszy się i znika.\n“Ugh…”\nZostaje tylko tajemnicza rana na dłoni Grzesznika {0}.\nDo tego mina nietęga, jakby z wyczerpania.\n…Pocieszając Grzesznika {0}, opuściliśmy pokój.

## Spotkanie z Anomalią [1040401]: PickingRowAndColumn (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

903. [Wydarzenie Anomalii [1040401] — tytuł] 줄과칸고르기
   źródło: AbEvents.json :: dataList[id=1040401].title
   limit: do 40 znaków
   EN: PickingRowAndColumn
   PL: Wybór rzędu i przegródki
904. [Wydarzenie Anomalii [1040401] — opis wydarzenia] 좀 더 자세히 들여다 보면, 그 안에 또 다른 것이 보이는 것만 같기도 하다.\n관찰력이 뛰어난 수감자라면, 더 좋은 걸 얻을 수 있을지도 모르겠다.
   źródło: AbEvents.json :: dataList[id=1040401].eventDesc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When you look closer, you can almost see something else in there.\nA Sinner with keen eyes might be able to get something good.
   PL: Gdy przyjrzeć się dokładniej, wydaje się, że w środku widać jeszcze coś innego.\nGrzesznik o bystrym oku może zdobędzie coś lepszego.
905. [Wydarzenie Anomalii [1040401] — pytanie / działanie] 누가 살펴볼까?
   źródło: AbEvents.json :: dataList[id=1040401].behaveDesc
   limit: do 120 znaków
   EN: Who will take a look?
   PL: Kto się przyjrzy?
906. [Wydarzenie Anomalii [1040401] — wariant 1 — wynik — sukces] [{0}] 수감자가 선반을 살펴봤다.\n[{0}] 수감자가 선반의 숨겨진 칸을 발견했다. 숨겨진 칸에서 여러 물건들을 한번에 챙길 수 있었다.\n이윽고 공간이 흐려지며 선반이 사라졌다.
   źródło: AbEvents.json :: dataList[id=1040401].successDesc[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] looked at the cabinet.\nThe Sinner discovered a hidden drawer. The drawer contained a number of useful items.\nSoon afterward, the area began to blur, and the cabinet disappeared.
   PL: Grzesznik {0} przygląda się szafce.\nGrzesznik {0} znajduje w szafce ukrytą przegródkę. Z ukrytej przegródki można zabrać naraz wiele przedmiotów.\nWkrótce przestrzeń się rozmywa, a szafka znika.
907. [Wydarzenie Anomalii [1040401] — wariant 1 — wynik — porażka] [{0}] 수감자가 선반을 살펴봤다.\n하지만 너무 고민을 오래한 탓일까, 공간이 흐려지며 선반이 사라졌다.
   źródło: AbEvents.json :: dataList[id=1040401].failureDesc[#0]
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] looked at the cabinet.\nPerhaps the Sinner spent too long pondering; the area began to blur, and the cabinet disappeared.
   PL: Grzesznik {0} przygląda się szafce.\nAle może za długo się namyśla, bo przestrzeń się rozmywa, a szafka znika.

## Spotkanie z Anomalią [1040801]: Try Talking (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

908. [Wydarzenie Anomalii [1040801] — tytuł] 말을 건네본다
   źródło: AbEvents.json :: dataList[id=1040801].title
   limit: do 40 znaków
   EN: Try Talking
   PL: Zagadać
909. [Wydarzenie Anomalii [1040801] — opis wydarzenia] 모든 수감자가 창문을 향했다.
   źródło: AbEvents.json :: dataList[id=1040801].eventDesc
   limit: do 120 znaków
   EN: All the Sinners faced the window.
   PL: Wszyscy Grzesznicy zwrócili się ku oknu.
910. [Wydarzenie Anomalii [1040801] — pytanie / działanie] 누가 저것에게 말을 걸 것인가?
   źródło: AbEvents.json :: dataList[id=1040801].behaveDesc
   limit: do 120 znaków
   EN: Who will talk to the figures?
   PL: Kto zagada do tego czegoś?
911. [Wydarzenie Anomalii [1040801] — wariant 1 — wynik — sukces] <i>나는하는수없이울었다.\n▽이여 ! 나는괴롭다.\n나는유희한다.\n어떻게나는울어야할것인가.\n\n[{0}] 수감자가 말을 걸자 창문에 비친 형체들이 꾸물텅 거리며 사라진다.\n이윽고 창문에서 파편 하나가 떨어졌다.\n우리는 그것을 들고 방을 떠났다.</i>
   źródło: AbEvents.json :: dataList[id=1040801].successDesc[#0]
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: <i>, </i>, {0}, \n
   EN: <i>Icriedwithoutachoice.\nOh ▽ ! Iaminpain.\nIentertainthethought:\nHowmustIcry.\n\nWhen [{0}] talked to the figures in the window, they writhed and disappeared.\nThen a fragment fell from the window.\nWe took it and left the room.</i>
   PL: <i>Płakałemniemającinnegowyjścia.\n▽o ! Cierpię.\nIgram.\nJakżemamjapłakać.\n\nGdy Grzesznik {0} się odzywa, postaci odbite w oknie wiją się i znikają.\nPo chwili z okna odpada jeden odłamek.\nZabraliśmy go i opuściliśmy pokój.</i>
912. [Wydarzenie Anomalii [1040801] — wariant 2 — wynik — sukces] <i>나는하는수없이울었다.\n▽이여 ! 나는괴롭다.\n나는유희한다.\n어떻게나는울어야할것인가.\n\n[{0}] 수감자가 말을 걸자 창문에 비친 형체들이 꾸물텅 거리며 사라진다.\n이윽고 창문에서 파편 하나가 떨어졌다.\n우리는 그것을 들고 방을 떠났다.</i>
   źródło: AbEvents.json :: dataList[id=1040801].successDesc[#1]
   (powtórzenie elementu 911 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
913. [Wydarzenie Anomalii [1040801] — wariant 1 — wynik — porażka] …………..\n[{0}] 수감자가 무어라 말을 건네보았지만 아무런 반응이 없었다.\n이윽고, 형체는 꾸물텅 거리며 사라졌다.\n"뭐, 같이 노래라도 불러야 했나?"\n수감자들이 투덜거리는 소리와 함께, 우리는 방을 떠났다.
   źródło: AbEvents.json :: dataList[id=1040801].failureDesc[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: …………..\n[{0}] tried talking, but there was no response.\nSoon enough, the figures writhed and disappeared.\n"What, did they want us to sing or something?"\nWe left the room with the Sinners complaining.
   PL: …\nGrzesznik {0} coś mówi, ale nie ma żadnej reakcji.\nWkrótce postać wije się i znika.\n“Co, mieliśmy może razem zaśpiewać?”\nPrzy narzekaniach Grzeszników opuściliśmy pokój.

## Spotkanie z Anomalią [805002]: Stand in his way. (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

914. [Wydarzenie Anomalii [805002] — tytuł] 막아선다.
   źródło: AbEvents.json :: dataList[id=805002].title
   limit: do 40 znaków
   EN: Stand in his way.
   PL: Zastąpić mu drogę.
915. [Wydarzenie Anomalii [805002] — pytanie / działanie] 동랑을 막을 거야?
   źródło: AbEvents.json :: dataList[id=805002].behaveDesc
   limit: do 120 znaków
   EN: Will you stop Dongrang?
   PL: Powstrzymasz Dongranga?
916. [Wydarzenie Anomalii [805002] — wariant 1 — wynik — sukces] [{0}] 수감자가 가까스로 동랑의 공격을 받아냈어.\n\n"하아… 걸리적거리네요, 당신들."\n\n무기가 튕겨져 나간 동랑이 비틀대며 말했어.\n비릿한 웃음 뒤에는, 서늘한 분노가 숨어있었지.
   źródło: AbEvents.json :: dataList[id=805002].successDesc[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] managed to block Dongrang's attack.\n\n"Haah... You're being a nuisance."\n\nDongrang muttered as his weapon bounced off.\nBeneath his bitter chuckle was a cold fury.
   PL: Grzesznik {0} z trudem przyjął na siebie atak Dongranga.\n\n“Ha… Zawadzają mi państwo.”\n\nwycedził Dongrang, chwiejąc się, gdy broń odbiła mu się z rąk.\nZa jego krzywym uśmieszkiem kryła się zimna wściekłość.
917. [Wydarzenie Anomalii [805002] — wariant 1 — wynik — porażka] [{0}]수감자가 동랑을 막아서려 했지만…\n\n"하하, 쓸데 없는 짓을 하시는군요."\n\n생각보다 강력했던 탓일까, [{0}] 수감자는 반대로 튕겨져나가 버렸어.\n\n"하아… 걸리적거리네요, 당신들."\n"제 성과의 씨앗이… 되어줘야겠어요."\n\n가소로운 듯한 미소 뒤에는, 서늘한 분노가 숨어있었지.
   źródło: AbEvents.json :: dataList[id=805002].failureDesc[#0]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] tried to stop Dongrang, but alas...\n\n"Haha, what a futile thing you're doing."\n\nPerhaps the attack was more powerful than anticipated. The Sinner was the one that got knocked away.\n\n"Haah... You're being a nuisance."\n"I'd much prefer if you served as seeds... for my accomplishment."\n\nBeneath his mocking grin was a cold fury.
   PL: Grzesznik {0} próbował zastąpić drogę Dongrangowi, ale…\n\n“Ha, ha, cóż za daremny wysiłek.”\n\nMoże atak był silniejszy, niż się zdawało - to Grzesznika {0} odrzuciło.\n\n“Ha… Zawadzają mi państwo.”\n“Muszą mi państwo posłużyć… za ziarno moich osiągnięć.”\n\nZa jego drwiącym uśmiechem kryła się zimna wściekłość.
918. [Dziennik wyniku [805002_egoawakendongrang_success_1_1] — tekst] <color=#ebcaa2>[{0}]이</color> <color=#e30000>[{1}]</color> {2}<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=805002_egoawakendongrang_success_1_1].content
   (powtórzenie elementu 818 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
919. [Dziennik wyniku [805002_egoawakendongrang_success_1_2] — tekst] <color=#ebcaa2>[{0}]이</color> <color=#e30000>[{1}]</color> {2}<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=805002_egoawakendongrang_success_1_2].content
   (powtórzenie elementu 818 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
920. [Dziennik wyniku [805002_egoawakendongrang_failure_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>, <color=#fe4b48>정신력 -{2}</color>
   źródło: AbEventsResultLog.json :: dataList[id=805002_egoawakendongrang_failure_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, <color=#fe4b48>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}] loses</color> <color=#e30000>{1} HP</color> and <color=#fe4b48>{2} SP</color>
   PL: <color=#ebcaa2>[{0}]:</color> <color=#e30000>HP -{1}</color>, <color=#fe4b48>Poczytalność -{2}</color>
921. [Dziennik wyniku [805002_egoawakendongrang_failure_1_2] — tekst] <color=#ebcaa2>모든 아군이</color> <color=#e30000>[{0}]</color> {1}<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=805002_egoawakendongrang_failure_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}, {1}
   EN: <color=#ebcaa2>All allies gain</color> {1} <color=#e30000>[{0}]</color>
   PL: <color=#ebcaa2>Wszyscy sojusznicy zyskują</color> <color=#e30000>[{0}]</color> {1}<color=#ebcaa2>.</color>

## Spotkanie z Anomalią [805004]: Stand in his way. (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

922. [Wydarzenie Anomalii [805004] — tytuł] 막아선다.
   źródło: AbEvents.json :: dataList[id=805004].title
   (powtórzenie elementu 914 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
923. [Wydarzenie Anomalii [805004] — pytanie / działanie] 이번에도 동랑을 막을 거야?
   źródło: AbEvents.json :: dataList[id=805004].behaveDesc
   limit: do 120 znaków
   EN: Will you stop Dongrang again?
   PL: Znów powstrzymasz Dongranga?
924. [Wydarzenie Anomalii [805004] — wariant 1 — wynik — sukces] [{0}] 수감자가 집중하고 있는 동랑의 빈틈 속으로 깊숙이 무기를 찔러 넣었어.\n\n"크윽…"\n\n공격은 성공적이었던 모양이야.\n동랑이 준비하던 공격도, 결국 물거품이 되었지.\n\n"뜻은 알겠군…"\n\n"그냥, 당신들도 이상 째로 사라지게 만들겠어."
   źródło: AbEvents.json :: dataList[id=805004].successDesc[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: [{0}] drove their weapon into Dongrang while his focus was elsewhere.\n\n"Kgh..."\n\nIt looks like the attack was successful.\nThe move Dongrang was preparing didn't come through.\n\n"I see where you stand..."\n\n"Then I'll just get rid of you all along with Yi Sang and his ideal."
   PL: Grzesznik {0} wbił broń głęboko w lukę w obronie skupionego Dongranga.\n\n“Kh…”\n\nAtak chyba się powiódł.\nCios, który szykował Dongrang, spełzł na niczym.\n\n“Rozumiem, o co wam chodzi…”\n\n“No to po prostu sprawię, że znikniecie razem z Yi Sangiem.”
925. [Wydarzenie Anomalii [805004] — wariant 1 — wynik — porażka] 수감자가 집중하고 있는 동랑의 빈틈 속으로 깊숙이 무기를 찔러 넣었어.\n\n"무능하긴."\n\n하지만, 그 빈틈은 동랑이 파놓은 함정에 불과했지.\n[{0}] 수감자는 공격을 맞고 튕겨나갔어.\n\n"하, 뜻은 알겠군."\n\n"어쩔 수 없지. 당신들도 이상 째로 사라지게 만들겠어."
   źródło: AbEvents.json :: dataList[id=805004].failureDesc[#0]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0}] drove their weapon into Dongrang while his focus was elsewhere.\n\n"Such incompetence."\n\nHowever, what seemed to be the gap in his defense was merely his trap.\nThe Sinner was knocked away by his attack.\n\n"Hah, I see where you stand..."\n\n"You leave me with no choice. I'll get rid of you all along with Yi Sang and his ideal."
   PL: Grzesznik wbił broń głęboko w lukę w obronie skupionego Dongranga.\n\n“Nieudolność.”\n\nAle ta luka była tylko pułapką zastawioną przez Dongranga.\nGrzesznik {0} oberwał i został odrzucony.\n\n“Ha, rozumiem, o co wam chodzi.”\n\n“Trudno. Sprawię, że znikniecie razem z Yi Sangiem.”
926. [Dziennik wyniku [805004_egoawakendongrang_success_2_1] — tekst] <color=#ebcaa2>[{0}]이</color> <color=#e30000>[{1}]</color> {2}<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=805004_egoawakendongrang_success_2_1].content
   (powtórzenie elementu 818 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
927. [Dziennik wyniku [805004_egoawakendongrang_success_2_2] — tekst] <color=#ebcaa2>모든 아군이</color> <color=#e30000>[{0}]</color> {1}<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=805004_egoawakendongrang_success_2_2].content
   (powtórzenie elementu 921 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
928. [Dziennik wyniku [805004_egoawakendongrang_success_2_3] — tekst] <color=#ebcaa2>[{0}]이</color> <color=#e30000>[{1}]</color> {2}<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=805004_egoawakendongrang_success_2_3].content
   (powtórzenie elementu 818 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
929. [Dziennik wyniku [805004_egoawakendongrang_failure_2_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>, <color=#fe4b48>정신력 -{2}</color>
   źródło: AbEventsResultLog.json :: dataList[id=805004_egoawakendongrang_failure_2_1].content
   (powtórzenie elementu 920 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
930. [Dziennik wyniku [805004_egoawakendongrang_failure_2_2] — tekst] <color=#ebcaa2>[{0}]이</color> <color=#e30000>[{1}]</color> {2}<color=#ebcaa2> 얻음</color>
   źródło: AbEventsResultLog.json :: dataList[id=805004_egoawakendongrang_failure_2_2].content
   (powtórzenie elementu 818 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [805006]: Stand in his way. (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

931. [Wydarzenie Anomalii [805006] — tytuł] 막아선다.
   źródło: AbEvents.json :: dataList[id=805006].title
   (powtórzenie elementu 914 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
932. [Wydarzenie Anomalii [805006] — opis wydarzenia] "……."\n\n이상 수감자가 앞으로 나아갔어.\n\n"동랑의 끝은… 내가 맺어야 할 것이오."\n\n"…그것이 이상적이기에."
   źródło: AbEvents.json :: dataList[id=805006].eventDesc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "……."\n\nYi Sang walked ahead.\n\n"I must insist... that I mark the end for Dongrang."\n\n"...For that would be most ideal."
   PL: “…”\n\nYi Sang wystąpił naprzód.\n\n“Kres Dongranga… to ja winienem mu zgotować.”\n\n“…Bo tak byłoby idealnie.”
933. [Wydarzenie Anomalii [805006] — pytanie / działanie] ……
   źródło: AbEvents.json :: dataList[id=805006].behaveDesc
   limit: do 120 znaków
   EN: ……
   PL: …
934. [Wydarzenie Anomalii [805006] — wariant 1 — wynik — sukces] 이상 수감자가 기어코 동랑을 막아냈어.\n\n"이상…"\n\n"이제, 그만 두시오… 동랑."\n\n"하하… 어떻게 그러겠어?"\n\n"결국 누군 가는… 눈물을… 흘려야 하는 거잖아…?"\n\n동랑은 자신에게 찔러진 무기를 스스로, 더욱 깊게 밀어 넣었어.\n\n"…!"\n\n"이렇게 끝맺기로 하자… 이상…"
   źródło: AbEvents.json :: dataList[id=805006].successDesc[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Yi Sang managed to stop Dongrang in his path.\n\n"Yi Sang..."\n\n"I plead you, end this now... Dongrang."\n\n"Haha... How can I?"\n\n"In the end, someone... has to... cry tears, isn't that right...?"\n\nDongrang pulled the weapon lodged into himself deeper inside.\n\n"…!"\n\n"Let's end it this way... Yi Sang..."
   PL: Yi Sang w końcu zatrzymał Dongranga.\n\n“Yi Sang…”\n\n“Przestań już… Dongrang.”\n\n“Ha, ha… Jakże miałbym przestać?”\n\n“Koniec końców ktoś… musi… wylewać łzy, prawda…?”\n\nDongrang sam wepchnął w siebie jeszcze głębiej wbitą w niego broń.\n\n“…!”\n\n“Niech to się tak skończy… Yi Sang…”
935. [Dziennik wyniku [805006_egoawakendongrang_success_3_1] — tekst] 동랑을 막아섰다
   źródło: AbEventsResultLog.json :: dataList[id=805006_egoawakendongrang_success_3_1].content
   limit: do 120 znaków
   EN: Dongrang has been confronted
   PL: Dongrangowi zastąpiono drogę
936. [Dziennik wyniku [805006_egoawakendongrang_failure_3_1] — tekst] 동랑을 막아섰다
   źródło: AbEventsResultLog.json :: dataList[id=805006_egoawakendongrang_failure_3_1].content
   (powtórzenie elementu 935 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [805901]: Fairy Longlegs (AbEvents)
- plik wydarzenia: `AbEvents.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

937. [Wydarzenie Anomalii [805901] — tytuł] 키다리 요정
   źródło: AbEvents.json :: dataList[id=805901].title
   limit: do 40 znaków
   EN: Fairy Longlegs
   PL: Wróżka-Długonóżka
938. [Wydarzenie Anomalii [805901] — wstęp] 또 하늘이 가려진 것 같아. 자꾸 저 그늘을 만드는 이유는 뭘까?
   źródło: AbEvents.json :: dataList[id=805901].prevDesc
   limit: do 120 znaków
   EN: The sky seems to have been covered again. Why does it keep casting that shade?
   PL: Znów zasłoniło niebo. Czemu wciąż rzuca ten cień?
939. [Wydarzenie Anomalii [805901] — opis wydarzenia] 요정이 만들어 내는 거대한 식물은 커다란 높이 만큼이나 두꺼웠어.\n\n그 덕일까.\n\n마치 건물의 기둥 뒤에 숨듯, 한 명의 수감자가 요정의 시야에서 벗어날 수 있었어.\n\n그 수감자는 시야의 사각에서 조심스럽게 줄기를 내려찍었지.
   źródło: AbEvents.json :: dataList[id=805901].eventDesc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The giant plant that the fairy made grow was as thick as it was tall.\n\nIt did have its perks.\n\nLike hiding behind a building's column, one Sinner managed to escape the fairy's view.\n\nThe Sinner then carefully struck at the stem.
   PL: Ogromna roślina, którą wyczarowuje wróżka, była równie gruba, co wysoka.\n\nMoże właśnie dzięki temu…\n\njednemu z Grzeszników udało się zniknąć wróżce z oczu niczym za kolumną budynku.\n\nI ten Grzesznik, z martwego pola widzenia, ostrożnie wbił broń w łodygę.
940. [Wydarzenie Anomalii [805901] — pytanie / działanie] 어떤 수감자가 줄기를 내려찍은 걸까?
   źródło: AbEvents.json :: dataList[id=805901].behaveDesc
   limit: do 120 znaków
   EN: Who struck at the stem?
   PL: Który Grzesznik wbił broń w łodygę?
941. [Wydarzenie Anomalii [805901] — wariant 1 — wynik — sukces] [{0}] 수감자는 줄기를 계속 내려찍어 가며 한 칸 씩, 한 칸 씩 식물을 타고 올라갔어.\n\n이젠 다른 수감자나 요정이 쌀알 만큼 작아보이는 위치까지 올랐지.\n\n끝이 없어보이는 그 식물에도 끝은 존재했어.\n\n마침내 [{0}] 수감자는 그 위, 거대한 잎사귀 위로 올라섰어.\n\n그리고 조심스레 잎의 끝 부분으로 다가가…\n\n잎에 구멍을 내, 요정 위로 고여있던 물이 죄다 쏟아지게 만들었지.\n\n요정은 깜짝놀랐는지 야단법석이야.
   źródło: AbEvents.json :: dataList[id=805901].successDesc[#0]
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Striking at the stem, [{0}] climbed up the plant, hand over foot over hand.\n\nThe Sinner climbed so high, the others and the fairy appeared as tiny dots.\n\nThe plant seemed endlessly tall, but it had its end.\n\nAt last, [{0}] climbed onto the massive leaf at the top.\n\nThen the Sinner carefully walked up to the edge...\n\nAnd poked a hole in the leaf, causing the pool of water to fall on the fairy's head.\n\nThe fairy is making quite a fuss, looking surprised.
   PL: Grzesznik {0}, raz po raz wbijając broń w łodygę, wspina się po roślinie krok po kroku.\n\nW końcu dociera tak wysoko, że inni Grzesznicy i wróżka wyglądają jak ziarenka ryżu.\n\nNawet ta roślina bez końca ma jednak koniec.\n\nWreszcie Grzesznik {0} staje na samej górze, na ogromnym liściu.\n\nI ostrożnie podchodzi na sam skraj liścia…\n\nprzebija go, a cała zebrana woda spada na wróżkę.\n\nWróżka, zaskoczona, wpada w popłoch.
942. [Wydarzenie Anomalii [805901] — wariant 1 — wynik — porażka] [{0}] 수감자는 줄기를 계속 내려찍어 가며 한 칸 씩, 한 칸 씩 식물을 타고 올라갔어.\n\n이젠 다른 수감자나 요정이 쌀알 만큼 작아보이는 위치까지 올랐지.\n\n끝이 없어보이는 그 식물에도 끝은 존재했어.\n\n마침내 [{0}] 수감자는 그 위, 거대한 잎사귀 위로 올라섰어.\n\n하지만 고여있던 빗물의 양 까지는 생각하지 못한 걸까…\n\n[{0}] 수감자는 올라서자마자 발을 미끌리더니, 그대로 바닥으로 추락했어.\n\n…죽지 않은게 다행이라면, 다행이겠네.
   źródło: AbEvents.json :: dataList[id=805901].failureDesc[#0]
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Striking at the stem, [{0}] climbed up the plant, hand over foot over hand.\n\nThe Sinner climbed so high, the others and the fairy appeared as tiny dots.\n\nThe plant seemed endlessly tall, but it had its end.\n\nAt last, [{0}] climbed onto the massive leaf at the top.\n\nBut perhaps the Sinner failed to consider the amount of water that ponded on the leaf...\n\nAs soon as [{0}] stepped on the leaf, they slipped and fell right to the ground.\n\n...It might be fortunate that the Sinner didn't die.
   PL: Grzesznik {0}, raz po raz wbijając broń w łodygę, wspina się po roślinie krok po kroku.\n\nW końcu dociera tak wysoko, że inni Grzesznicy i wróżka wyglądają jak ziarenka ryżu.\n\nNawet ta roślina bez końca ma jednak koniec.\n\nWreszcie Grzesznik {0} staje na samej górze, na ogromnym liściu.\n\nTylko że nikt nie pomyślał, ile deszczówki się tam zebrało…\n\nLedwie stanąwszy, Grzesznik {0} poślizguje się i spada prosto na ziemię.\n\n…Jeśli to szczęście, że obyło się bez śmierci, to niech będzie szczęście.
943. [Dziennik wyniku [805901_success_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=805901_success_1_1].content
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
944. [Dziennik wyniku [805901_success_1_2] — tekst] <color=#ebcaa2>[{0}]에게</color> <color=#e30000>[{1}]</color> {2}<color=#ebcaa2> 부여</color>
   źródło: AbEventsResultLog.json :: dataList[id=805901_success_1_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ebcaa2>, </color>, <color=#e30000>, {0}, {1}, {2}
   EN: <color=#ebcaa2>[{0}] gains</color> {2} <color=#e30000>[{1}]</color>.
   PL: <color=#ebcaa2>[{0}]:</color> <color=#e30000>[{1}]</color> {2}<color=#ebcaa2> (nałożono)</color>
945. [Dziennik wyniku [805901_failure_1_1] — tekst] <color=#ebcaa2>[{0}]의</color> <color=#e30000>체력 -{1}</color>
   źródło: AbEventsResultLog.json :: dataList[id=805901_failure_1_1].content
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Spotkanie z Anomalią [90100201]: 90100201 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

946. [Wydarzenie Anomalii [90100201] — pytanie / działanie] 누구를 앞세워야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90100201].behaveDesc
   limit: do 120 znaków
   EN: Who should go forth?
   PL: Kogo wysłać przodem?
947. [Wydarzenie Anomalii [90100201] — wariant 1 — wynik — sukces] 그제야 나를 용서한다는 듯\n나선의 소용돌이가 누그러진다.\n\n무엇도 아닌 것을 경외하며 눈을 돌림에\n옅게 느껴지는 스스로에 대한 옅은 경멸.\n\n그러는 중 나선은 서서히 아래로 모습을 감추었다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100201].successDesc[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The whirling spiral slows down,\nshowing forgiveness.\n\nReverence for a being of no significance\nis followed by a slight self-contempt.\n\nThe spiral descended out of sight in the meantime.
   PL: Jakby wreszcie mi przebaczył,\nwir spirali łagodnieje.\n\nZa to, że odwróciłem wzrok, czcząc coś, co jest niczym,\nczuję do siebie lekką, ledwie wyczuwalną pogardę.\n\nTymczasem spirala z wolna skryła się w głębi.
948. [Wydarzenie Anomalii [90100201] — wariant 1 — wynik — porażka] 눈을 돌렸지만, 그것은 끊임없이 나를 끌어들인다.\n마치 자석에 이끌리는 쇳조각과 같이,\n눈동자는 자꾸만 그것을 향해 간다.\n\n소용돌이는 용서하지 않았다.\n마주하지 않는다는 용기를 연기한 나를 경멸한다.\n\n서서히 나선이 잠식해 오는 것을 느낀다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100201].failureDesc[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Though you turned away, it keeps pulling you in.\nAs if drawn by a magnet,\nall eyes are pulled toward it.\n\nThe spiral has not forgiven.\nContempt for your hesitation to show the courage not to face it takes over.\n\nYou feel the encroaching spiral slowly dig its way in.
   PL: Odwróciłem wzrok, ale to coś bez ustanku mnie wciąga.\nJak opiłek żelaza przyciągany przez magnes,\noczy same wciąż do niego wracają.\n\nWir nie przebaczył.\nGardzi mną za to, że udawałem odwagę, by nie patrzeć.\n\nCzuję, jak spirala z wolna mnie pochłania.

## Spotkanie z Anomalią [90100301]: 90100301 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

949. [Wydarzenie Anomalii [90100301] — pytanie / działanie] 누구를 앞세워야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90100301].behaveDesc
   (powtórzenie elementu 946 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
950. [Wydarzenie Anomalii [90100301] — wariant 1 — wynik — sukces] 짙은 안개 속으로 천천히 걸어 들어 갔다.\n괴이한 울음소리가 사방에서 들려온다.\n\n어디가 앞인지, 뒤인지 분간이 되지 않았다.\n그저 걷던 대로 걷는 것만이 우리가 할 수 있는 일이었다.\n\n안개는 어느새 사라졌고,\n앞에는 끝없이 흐르는 재의 장식품이 놓여 있었다.\n\n그제야 우리는 안개가 아님을 알 수 있었다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100301].successDesc[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We carefully walked into the dense fog.\nEerie howls surround us.\n\nIt was no longer possible to tell which way was forward.\nAll we could do was keep walking.\n\nThe fog cleared at one point,\nand a trinket of endless ashen flow awaited us.\n\nWe then realized it wasn’t fog we walked through.
   PL: Powoli weszliśmy w gęstą mgłę.\nZe wszystkich stron dobiega upiorne zawodzenie.\n\nNie dało się odróżnić, gdzie przód, a gdzie tył.\nMogliśmy tylko iść dalej tak, jak szliśmy.\n\nW pewnej chwili mgła zniknęła,\na przed nami leżała ozdoba z bez końca przesypującego się popiołu.\n\nDopiero wtedy zrozumieliśmy, że to nie była mgła.
951. [Wydarzenie Anomalii [90100301] — wariant 1 — wynik — porażka] 짙은 안개 속으로 천천히 걸어 들어 갔다.\n괴이한 울음소리가 사방에서 들려온다.\n\n어디가 앞인지, 뒤인지 분간이 되지 않았다.\n점점 방향감각은 혼란스러워져 버려,\n어느 순간 걸음을 내딛는 것조차 두려워졌다.\n\n안개는 점점 짙어져 간다.\n마치 다시는 벗어날 수 없을 것처럼.
   źródło: AbEvents_Mirror.json :: dataList[id=90100301].failureDesc[#0]
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We carefully walked into the dense fog.\nEerie howls surround us.\n\nIt was no longer possible to tell which way was forward.\nAll we could do was keep walking.\nAfter a while, even advancing began to feel terrifying.\n\nThe fog grows thicker.\nIt feels as though you will no longer be able to escape.
   PL: Powoli weszliśmy w gęstą mgłę.\nZe wszystkich stron dobiega upiorne zawodzenie.\n\nNie dało się odróżnić, gdzie przód, a gdzie tył.\nZmysł kierunku coraz bardziej się mącił,\naż w pewnej chwili baliśmy się nawet postawić krok.\n\nMgła gęstnieje coraz bardziej.\nJakbyśmy już nigdy nie mieli się z niej wydostać.

## Spotkanie z Anomalią [90100302]: 90100302 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

952. [Wydarzenie Anomalii [90100302] — pytanie / działanie] 누구를 앞세워야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90100302].behaveDesc
   (powtórzenie elementu 946 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
953. [Wydarzenie Anomalii [90100302] — wariant 1 — wynik — sukces] 눈처럼 보이는 그것을 응시했다.\n그것이 부르고 있는 끝없는 절망의\n노래와 통곡의 눈을 뚫어지게 쏘아보았다.\n\n그제야 그것이 안개가 아닌 것을 알 수 있었다.\n이어서 그것의 눈도, 입도 그저 착각 뿐임을 알 수 있었다.\n그저 음영이 사람과 같아 보였을 뿐.\n\n울음소리가 강한 바람의 소리였을\n뿐이라는 걸 깨닫자, 모든 것이 사라졌다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100302].successDesc[#0]
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You stared into the eye-like things.\nYour piercing gaze met the song\nof endless despair and wailing sockets.\n\nYou then realized that it wasn’t fog you were facing.\nWhat you thought were its eyes and mouth\nall turned out to be tricks played by shadows.\n\nWhen you figured out that its howl was merely whistling wind,\nall of it vanished.
   PL: Wpatrzyłem się w to coś, co wyglądało jak oczy.\nWbiłem wzrok w jego oczy pełne płaczu\ni w pieśń bezkresnej rozpaczy, którą śpiewa.\n\nDopiero wtedy zrozumiałem, że to nie mgła.\nA potem, że i oczy, i usta były tylko złudzeniem.\nTo tylko cienie układały się w ludzki kształt.\n\nGdy pojąłem, że płacz był tylko\nwyciem silnego wiatru, wszystko zniknęło.
954. [Wydarzenie Anomalii [90100302] — wariant 1 — wynik — porażka] 눈처럼 보이는 그것을 응시했다.\n그것은 끝없는 절망을 노래하며 눈을 마주했다.\n\n그 형상이 아까보다 커진 것 같다는 생각이 들었을 때,\n우리는 안개에 집어삼켜졌다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100302].failureDesc[#0]
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You stared into the eye-like things.\nIt returned the gaze, singing endless despair.\n\nJust as you felt that the figure seemed to have grown,\nwe were engulfed by the fog.
   PL: Wpatrzyłem się w to coś, co wyglądało jak oczy.\nSpojrzało mi w oczy, śpiewając o bezkresnej rozpaczy.\n\nGdy pomyślałem, że chyba urosło,\nmgła nas pochłonęła.

## Spotkanie z Anomalią [90100501]: 90100501 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

955. [Wydarzenie Anomalii [90100501] — pytanie / działanie] 누가 해야할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90100501].behaveDesc
   limit: do 120 znaków
   EN: Who should do it?
   PL: Kto ma to zrobić?
956. [Wydarzenie Anomalii [90100501] — wariant 1 — wynik — sukces] 끈을 하나둘 풀 때마다 곡소리는 커져만 간다.\n\n문득 그 안에 있는 것에 마음이 동한다.\n\n끈을 하나씩 풀어갈 때마다\n그들의 곡소리에 맞추어 나 역시 흐느낀다.\n\n끈 하나에 슬픔을,\n끈 하나에 애탄을.\n\n기어코 끈을 전부 풀어 헤쳤을 때,\n그 안에는 아무것도 없음을 알 수 있었다.\n\n어찌 된 일일까 안을 둘러보니,\n붉은빛의 보석 벌레 하나만이 남아있었다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100501].successDesc[#0]
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: With each rope that’s untied, the wail grows louder.\n\nYou feel sympathy for the trapped being.\n\nUndoing the ropes, you begin to weep\nalong with their wailing.\n\nOne undone knot accompanies sorrow.\nOne undone knot accompanies lamentation.\n\nWhen the last is released,\nyou discover that there is no one inside.\n\nPerplexed, you examine the interior,\nand find a single, red-jeweled beetle.
   PL: Z każdym rozwiązanym sznurem lament przybiera na sile.\n\nNagle wzruszam się nad tym, co jest w środku.\n\nRozwiązując sznur za sznurem,\nłkam razem z ich lamentem.\n\nJeden sznur dla smutku,\njeden sznur dla żałości.\n\nGdy w końcu rozwiązałem wszystkie,\nokazało się, że w środku nic nie ma.\n\nCo się stało? Rozejrzałem się po wnętrzu:\nzostał tylko jeden czerwony żuk, lśniący jak klejnot.
957. [Wydarzenie Anomalii [90100501] — wariant 1 — wynik — porażka] 끈을 하나둘 풀 때마다 곡소리는 커져만 간다.\n\n이 안에는 하나만 있는 것이 아니다.\n여러 명이 관 안에 서로 부둥켜 울고 있다.\n\n관이 터지며 그것들이 쏟아져 나온다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100501].failureDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: With each rope that’s untied, the wail grows louder.\n\nThere’s more than one individual occupying the coffin.\nSeveral people are clinging to each other, all crying.\n\nThe coffin bursts open, letting them out.
   PL: Z każdym rozwiązanym sznurem lament przybiera na sile.\n\nW środku nie ma tylko jednej istoty.\nW trumnie wiele osób płacze, kurczowo do siebie przywartych.\n\nTrumna pęka, a one wylewają się na zewnątrz.

## Spotkanie z Anomalią [90100502]: 90100502 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

958. [Wydarzenie Anomalii [90100502] — pytanie / działanie] 돌아가자. 누구를 앞세워야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90100502].behaveDesc
   limit: do 120 znaków
   EN: Let’s just go back. Who should lead the way?
   PL: Wracajmy. Kogo wysłać przodem?
959. [Wydarzenie Anomalii [90100502] — wariant 1 — wynik — sukces] 자신을 이대로 두고 가지 말아 달라는 듯\n붉은 팔을 허공에서 휘적인다.\n\n하지만 그 모습은 이대로\n두어주어 고맙다는 뜻 같기도 하다.\n\n곡소리는 사라지진 않았지만\n흐느낌은 조금 사그라든 것 같기도 하다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100502].successDesc[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The red arms wave in the air,\nas if pleading not to be left behind.\n\nBut, after another look,\nit also seems as if they’re thankful for being left as they are.\n\nThough the wailing hasn’t ceased,\nthe weeping seems to have softened, just a little.
   PL: Wymachuje w powietrzu czerwonymi ramionami,\njakby prosiło, żeby go tak nie zostawiać.\n\nAle można to też odczytać\njako podziękowanie, że zostawiamy je w spokoju.\n\nLament nie ucichł,\nale szloch chyba trochę przygasł.
960. [Wydarzenie Anomalii [90100502] — wariant 1 — wynik — porażka] 서늘한 감각을 뒤로 하고 걸음을 재촉했다.\n\n하지만 그 감각은 한참을 움직여도\n사라지지 않고 끈덕지게 달라붙었다.\n\n어느 시점에 멈추어 뒤를 바라보았더니,\n그곳에 손이 있었다.\n\n손과 이어지는 기이하게 말라붙은 붉은 팔도 보였다.\n\n말문이 막혔을 때, 그것은 움켜쥐었다.\n관의 곡소리에 익숙한 음정이 늘어났다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100502].failureDesc[#0]
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You disregard the chilling sensation and move on.\n\nHowever, that feeling would linger,\neven after a while of walking.\n\nAt one point, you stopped and turned around\nto find a hand.\n\nIt was attached to an unnaturally scrawny red arm.\n\nIt grabbed its speechless victim.\nA familiar note was added to the coffin’s wailing.
   PL: Zostawiwszy za sobą chłodne mrowienie, przyspieszyłem kroku.\n\nAle to uczucie nie mijało,\nlepiło się do mnie uparcie, choć szliśmy już długo.\n\nW pewnej chwili przystanąłem i obejrzałem się:\nbyła tam dłoń.\n\nI połączone z nią dziwnie wyschnięte czerwone ramię.\n\nGdy zaniemówiłem, dłoń chwyciła.\nW lamencie trumny przybył znajomy głos.

## Spotkanie z Anomalią [90100503]: 90100503 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

961. [Wydarzenie Anomalii [90100503] — pytanie / działanie] 누가 해야할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90100503].behaveDesc
   (powtórzenie elementu 955 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
962. [Wydarzenie Anomalii [90100503] — wariant 1 — wynik — sukces] {0} 수감자가 바닥에 놓인 칼을 주워 손바닥을 베어 가른다.\n\n살이 얇게 갈라지며 검붉은 피가 관 위로 방울져 떨어진다.\n\n떨어진 피가 동여매진 끈을 타고 흐른다.\n\n덜컹거리던 관의 움직임이 서서히 멎고, 곡소리조차 그친다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100503].successDesc[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} picks up a knife from the ground and slides it across their hand.\n\nThe flesh splits open, and dark blood gushes out of the wound onto the coffin.\n\nRed fluid trickles along the bound rope...\n\nThe rattling coffin eventually comes to a slow stop, and the wailings fade.
   PL: {0} podnosi z ziemi nóż i rozcina sobie dłoń.\n\nSkóra cienko się rozchodzi, a ciemnoczerwona krew kapie na trumnę.\n\nKrew spływa po zaciśniętych sznurach.\n\nTrumna z wolna przestaje się trząść, a lament milknie.
963. [Wydarzenie Anomalii [90100503] — wariant 1 — wynik — porażka] {0} 수감자가 바닥에 놓인 칼을 주워 손바닥을 베어 가른다.\n\n살이 얇게 갈라지며 검붉은 피가 관 위로 방울져 떨어진다.\n\n떨어진 피가 동여매진 끈을 타고 흐른다.\n\n벽을 긁는 소리가 들리고, 관이 흔들린다.\n\n바스락거리는 흙소리가 들리고, 매듭이 나풀거린다.\n\n어느샌가 관에서 나온 말라비틀어진 팔이 {0} 수감자에게 달라붙는다.\n\n그러다, 풀린 매듭도 마른 팔도 헛것처럼 사라진다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100503].failureDesc[#0]
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} picks up a knife from the ground and slides it across their hand.\n\nThe flesh splits open, and dark blood gushes out of the wound onto the coffin.\n\nRed fluid trickles along the bound rope...\n\nThe coffin begins to shake. Something scratches at its walls.\n\nIt sounds as though something is stepping across the soil; the knot dances in the wind.\n\nA dessiccated arm emerges from the coffin and grabs onto {0}.\n\nYet, the undone knot and the dessiccated arm soon fades into nothingness like mirages.
   PL: {0} podnosi z ziemi nóż i rozcina sobie dłoń.\n\nSkóra cienko się rozchodzi, a ciemnoczerwona krew kapie na trumnę.\n\nKrew spływa po zaciśniętych sznurach.\n\nSłychać drapanie po ściankach, trumna się trzęsie.\n\nSłychać szelest ziemi, węzły łopoczą.\n\nNagle wyschnięte ramię wysuwa się z trumny i czepia się Grzesznika {0}.\n\nPo czym i rozwiązane węzły, i wyschnięte ramię znikają jak przywidzenie.

## Spotkanie z Anomalią [90100601]: 90100601 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

964. [Wydarzenie Anomalii [90100601] — pytanie / działanie] 누구에게 대답하게 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90100601].behaveDesc
   limit: do 120 znaków
   EN: Who will give our answer?
   PL: Kto ma odpowiedzieć?
965. [Wydarzenie Anomalii [90100601] — wariant 1 — wynik — sukces] '그것을 알아보았다고?'\n\n종이는 이해할 수 없다는 듯 팔락거렸다.\n\n'뭐, 알고도 그렇게 하고자 한다면…'\n\n종이는 커피를 적시며 뒤로 살짝 물러났다.\n그러고는, 옆에 있던 종이 병사가\n느닷없이 달려들기 시작했다.\n\n'종이를 연약하게 보아서는 안 될 것이오.'\n\n야릇한 목소리에 신경 쓸 틈도 없이,\n그것의 공격이 덮쳐왔다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100601].successDesc[#0]
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “You kent that?”\n\nThe paper flapped in disbelief.\n\n“Well, if you really insist, knowing what’s coming…”\n\nIt took a step back, dousing itself with coffee.\nJust then, a paper soldier\nsuddenly rushed at you.\n\n“You shouldn’t underestimate paper’s integrity.”\n\nBefore you could respond to the peculiar voice,\nthe soldier attacked you.
   PL: “Rozpoznałeś to?”\n\nPapier załopotał, jakby nie mógł tego pojąć.\n\n“No cóż, skoro wiesz i dalej chcesz…”\n\nPapier, nasiąkając kawą, cofnął się odrobinę.\nI wtedy papierowy żołnierz, który stał obok,\nnagle rzucił się na nas.\n\n“Nie należy uważać papieru za kruchy.”\n\nNie było czasu zastanawiać się nad tym dziwnym głosem,\nbo jego atak już na nas spadał.
966. [Wydarzenie Anomalii [90100601] — wariant 1 — wynik — porażka] '제대로 확인한 건 맞소?\n\n'당신의 몸으로는 여기에 적힌 약속을 이뤄낼 수 없소!'\n\n종이는 커피를 바닥에 뿌려버리며\n욕지거리를 퍼부었다.\n\n무어라 변명할 새도 없이,\n우리는 밖으로 튕겨 나갔다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100601].failureDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “You sure you read it right?”\n\n“With a body like that, you can’t fulfill the contract written here!”\n\nThe paper sprayed coffee on the floor,\nspewing insults.\n\nBefore we could make any excuses,\nwe got kicked out.
   PL: “Na pewno dobrze to sprawdziłeś?”\n\n“Z takim ciałem nie dotrzymasz umowy, która tu stoi!”\n\nPapier chlusnął kawą na podłogę\ni zasypał nas wyzwiskami.\n\nNim zdążyliśmy się jakoś wytłumaczyć,\nwylecieliśmy za drzwi.

## Spotkanie z Anomalią [90100602]: 90100602 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

967. [Wydarzenie Anomalii [90100602] — pytanie / działanie] 누구에게 대답하게 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90100602].behaveDesc
   (powtórzenie elementu 964 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
968. [Wydarzenie Anomalii [90100602] — wariant 1 — wynik — sukces] '고맙소. 덕분에 일이 수월해졌소.'\n\n옆에 있던 종이 병사들이\n서로를 공격하며 싸우기 시작한다.\n\n얼마 후 패배한 종이 병사의\n몸이 찢기며 종이학이 터져 나왔다.\n\n널브러진 종이학 중 하나가 나에게 기어 온다.\n\n'그 종이를 잘 부탁하오.'\n\n종이는 흡족하다는 듯 커피를 적셨다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100602].successDesc[#0]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “‘Preciate it. You made the job easier.”\n\nThe paper soldiers nearby\nstart fighting each other.\n\nSometime later, the defeated soldiers’ bodies are torn,\nexploding into paper cranes.\n\nOne of the cranes crawls your way.\n\n“Take good care of that piece.”\n\nThe satisfied sheet of paper drenched itself in coffee.
   PL: “Dziękuję. Dzięki wam robota poszła gładko.”\n\nPapierowi żołnierze, którzy stali obok,\nzaczynają atakować i bić się nawzajem.\n\nPo chwili ciało pokonanego papierowego żołnierza\nrozdziera się, a z niego wysypują się papierowe żurawie.\n\nJeden z porozrzucanych żurawi pełznie w moją stronę.\n\n“Dbaj dobrze o ten papierek.”\n\nPapier z zadowoleniem nasiąknął kawą.
969. [Wydarzenie Anomalii [90100602] — wariant 1 — wynik — porażka] '그게 거절하는 방식이오?'\n\n종이는 짜증이라도 난 듯 구깃거리는 소리를 냈다.\n\n'말을 하는 방식에도 정도가 있소.\n그러한 기본이 되지 않은 자와\n이야기를 끌고 가고 싶진 않소.'\n\n무어라 변명할 새도 없이,\n우리는 밖으로 튕겨 나갔다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100602].failureDesc[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “That your way of turning someone down?”\n\nAnnoyed, the paper crumpled.\n\n“There are basics to proper conversation.\nI don’t wish to speak with someone\nwho can’t respect those basics.”\n\nBefore we could make any excuses,\nwe got kicked out.
   PL: “Tak się teraz odmawia?”\n\nPapier zaszeleścił gniewnie, jakby się zmiął z irytacji.\n\n“Nawet mówienie ma swoje zasady.\nNie mam ochoty ciągnąć rozmowy\nz kimś, kto nie zna takich podstaw.”\n\nNim zdążyliśmy się jakoś wytłumaczyć,\nwylecieliśmy za drzwi.

## Spotkanie z Anomalią [90100801]: 90100801 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

970. [Wydarzenie Anomalii [90100801] — pytanie / działanie] 누가 해야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90100801].behaveDesc
   limit: do 120 znaków
   EN: Who should do it?
   PL: Kto ma to zrobić?
971. [Wydarzenie Anomalii [90100801] — wariant 1 — wynik — sukces] 인형의 가슴에 박혀있는 못을 빼내었다.\n\n뚫린 구멍에서는 피고름이 쏟아져나온다.\n\n언제까지고 흘러나올 것만 같았던 피고름이 멈추자,\n그 안에는 검은 공간만이 남았다.\n\n텅 빈 검은 공간은, 공허하다.
   źródło: AbEvents_Mirror.json :: dataList[id=90100801].successDesc[#0]
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You removed the nails from the teddy bear.\n\nBloody pus pours out of the holes.\n\nOnce the plush had finished its copious exudation,\nonly a dark cavity remained within.\n\nIt is an empty void.
   PL: Wyciągnąłem gwoździe wbite w pierś misia.\n\nZ otworów wylewa się krwawa ropa.\n\nGdy ustała, choć zdawało się, że będzie płynąć bez końca,\nw środku została tylko czarna przestrzeń.\n\nPusta, czarna przestrzeń. Pustka.
972. [Wydarzenie Anomalii [90100801] — wariant 1 — wynik — porażka] 인형의 가슴에 박힌 못은 생각보다 깊고 질겼다.\n\n몇 번을 힘주어 끄집어 내려 하지만,\n못은 그 자리에 깊게 뿌리박은 듯\n미동을 하지 않는다.\n\n인형은 아무렇지 않다는 듯\n내려다보고 있다.\n\n고통을 느낄 수 없는 걸까.
   źródło: AbEvents_Mirror.json :: dataList[id=90100801].failureDesc[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The nails plunged into its chest were buried deep.\n\nNothing would budge even after several tugs and pulls.\nIt’s all firmly lodged in the cotton base.\n\nThe plush looks down at it\nas if nothing is happening.\n\nPerhaps it’s unable to feel pain.
   PL: Gwoździe wbite w pierś misia siedzą głębiej i mocniej, niż myślałem.\n\nCiągnę z całej siły raz za razem,\nale gwoździe ani drgną,\njakby zapuściły tam korzenie.\n\nMiś patrzy na mnie z góry,\njakby nic się nie działo.\n\nMoże nie potrafi czuć bólu?

## Spotkanie z Anomalią [90101001]: 90101001 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

973. [Wydarzenie Anomalii [90101001] — pytanie / działanie] 누가 해야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90101001].behaveDesc
   (powtórzenie elementu 970 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
974. [Wydarzenie Anomalii [90101001] — wariant 1 — wynik — sukces] 손에 쥐고 있는 반지를 집었다.\n미동조차 하지 않고 말하는 것을 쉬지도 않는다.\n\n눈앞에서 무슨 일이 일어나더라도\n이것은 움직이지 않을 것이다.\n\n불상은 움직이지 않지만,\n말의 세기조차 변하지 않았지만.\n\n알 수 있었다.\n\n이것이 읊는 것에 저주가 담겨있다는걸.
   źródło: AbEvents_Mirror.json :: dataList[id=90101001].successDesc[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You picked up the ring in its hand.\nIt remains perfectly still, maintaining its chant.\n\nThis statue won’t move,\nno matter what happens around it.\n\nThough it stays forever still,\nand the tone of its mantra remains consistent…\n\nYou knew one thing.\n\nIts chants are imbued with a curse.
   PL: Wziąłem pierścień, który posąg ściskał w dłoni.\nNie drgnął nawet, ani na chwilę nie przestał mówić.\n\nCokolwiek by się działo przed jego oczami,\nnie poruszy się.\n\nPosąg Buddy się nie rusza,\nnawet siła jego głosu się nie zmieniła.\n\nA jednak wiedziałem.\n\nW tym, co recytuje, kryje się klątwa.
975. [Wydarzenie Anomalii [90101001] — wariant 1 — wynik — porażka] 손에 쥐고 있는 반지를 집었다.\n순간, 그 손목이 원을 그리듯 빙그르 돌았다.\n\n다시 반지를 향해 손을 뻗지만,\n손목이 또다시 돌면서 앗아감을 방해한다.\n\n마치, 내게는 그럴 자격이 없다는 듯.
   źródło: AbEvents_Mirror.json :: dataList[id=90101001].failureDesc[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You tried to pick up the ring in its hand.\nIts wrist suddenly spun in a circle.\n\nYou reach for the ring again,\nbut that wrist keeps moving, denying you.\n\nIt could be conveying that you are unworthy.
   PL: Sięgnąłem po pierścień, który posąg ściskał w dłoni.\nW tej samej chwili jego nadgarstek obrócił się, zataczając koło.\n\nZnów wyciągam rękę po pierścień,\nale nadgarstek obraca się ponownie i nie daje go zabrać.\n\nJakbym nie był tego godzien.

## Spotkanie z Anomalią [90101101]: 90101101 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

976. [Wydarzenie Anomalii [90101101] — pytanie / działanie] 누가 해야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90101101].behaveDesc
   (powtórzenie elementu 970 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
977. [Wydarzenie Anomalii [90101101] — wariant 1 — wynik — sukces] 그르렁대는 소리가 사그라든다.\n\n한 번 더 쓰다듬으니,\n기분이 좋은 듯 눈을 살며시 감는다.\n\n한 번 더 쓰다듬으니,\n마음이 포근한 듯 자리에 천천히 앉는다.\n\n한 번 더 쓰다듬으니,\n그대로 그것은 작아져 하나의 조각상이 되어 있었다.
   źródło: AbEvents_Mirror.json :: dataList[id=90101101].successDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Its growl recedes.\n\nYou stroke it once more,\nand it closes its eyes, pleased.\n\nYou stroke it once more,\nand it settles on the ground, comforted.\n\nYou stroke it once more,\nand it shrinks to become a statue.
   PL: Warczenie cichnie.\n\nGłaszczę go jeszcze raz:\nz zadowoleniem przymyka oczy.\n\nGłaszczę go jeszcze raz:\nukojony, powoli siada.\n\nGłaszczę go jeszcze raz:\na on maleje i zamienia się w figurkę.
978. [Wydarzenie Anomalii [90101101] — wariant 1 — wynik — porażka] 쓰다듬으려 손을 내밀자,\n그르렁대는 소리가 높아진다.\n\n뻣뻣한 그 털에 닿자,\n여우는 사납게 캥캥거리면서 튀어 올랐다.\n\n노려보는 그것을 향해 천천히 걸음했지만,\n여우는 그대로 뒤도 돌아보지 않고 달려 사라졌다.\n\n무얼 해야 했던 것일까?
   źródło: AbEvents_Mirror.json :: dataList[id=90101101].failureDesc[#0]
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When you reach out to pet it,\nit growls louder.\n\nWhen your finger touched its bristled fur,\nit jumped, yelping violently.\n\nYou try to approach it as it gives you a fierce glare,\nbut it runs off without turning back.\n\nWhat else should you have done?
   PL: Gdy wyciągam rękę, żeby go pogłaskać,\nwarczenie przybiera na sile.\n\nLedwie dotknąłem szorstkiej sierści,\nlis podskoczył, wściekle skomląc.\n\nPowoli podszedłem do łypiącego na mnie zwierzęcia,\nale lis uciekł i zniknął, nie oglądając się za siebie.\n\nCo powinienem był zrobić?

## Spotkanie z Anomalią [90101301]: 90101301 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

979. [Wydarzenie Anomalii [90101301] — pytanie / działanie] 누가 해야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90101301].behaveDesc
   (powtórzenie elementu 970 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
980. [Wydarzenie Anomalii [90101301] — wariant 1 — wynik — sukces] 부적을 하나 떼니,\n별안간 방 안의 촛불이 화륵하고 일었다.\n\n하나 더 떼어내니,\n촛불이 더욱 크게 불타올랐다.\n\n가운데에 서 있는 나무 인형은\n조금씩 몸을 떨어대기 시작한다.\n\n이대로 계속하는 것이 옳은 일일까.\n\n그것이 바라는 것이 이걸까.
   źródło: AbEvents_Mirror.json :: dataList[id=90101301].successDesc[#0]
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When you detached one,\na candle in the room suddenly began to burn.\n\nWith another detached,\nthe fire burns even brighter.\n\nThe wooden doll begins\nto tremble ever so slightly.\n\nIs it right to continue?\n\nIs this what it wishes for?
   PL: Gdy zerwałem jeden talizman,\nświece w pokoju nagle buchnęły płomieniem.\n\nGdy zerwałem kolejny,\npłomienie zapłonęły jeszcze jaśniej.\n\nDrewniana lalka pośrodku\npowoli zaczyna drżeć.\n\nCzy słusznie robię, ciągnąc to dalej?\n\nCzy tego właśnie pragnie?
981. [Wydarzenie Anomalii [90101301] — wariant 1 — wynik — porażka] 아무 일도 일어나지 않았다.\n인형은 그저 그곳에서 삐걱일 뿐이다.\n\n손에 쥔 부적은 어느새 끈적한\n피가 되어 손가락 사이로 흘러내렸다.
   źródło: AbEvents_Mirror.json :: dataList[id=90101301].failureDesc[#0]
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Nothing happened.\nThe doll would simply stand there, producing small noises.\n\nThe talismans in hand have turned into sticky blood,\nslipping between your fingers.
   PL: Nic się nie stało.\nLalka tylko skrzypi w miejscu.\n\nTalizmany w dłoni zamieniły się w lepką\nkrew i spłynęły między palcami.

## Spotkanie z Anomalią [90101701]: 90101701 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

982. [Wydarzenie Anomalii [90101701] — pytanie / działanie] 누가 읽어야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90101701].behaveDesc
   limit: do 120 znaków
   EN: Who should read it?
   PL: Kto ma przeczytać?
983. [Wydarzenie Anomalii [90101701] — wariant 1 — wynik — sukces] 이해할 수 없는 문자들이 나열된 판이다.\n\n완벽히 이해할 수는 없지만,\n몇 가지 단어가 눈에 들어왔다.\n\n심판, 단죄, 처단…\n\n그리고 이해를 시도하면 치명적일\n것만 같은 단어들의 연결도 보인다.\n\n석판에서 눈을 돌리자, 보좌는 짧게\n고개를 끄덕이더니 하늘로 솟구쳐 사라졌다.
   źródło: AbEvents_Mirror.json :: dataList[id=90101701].successDesc[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It’s a tablet of unknown letters.\n\nWhile you’re unable to fully grasp it,\na few words stand out.\n\nJudgement…\nRetribution…\nPunishment…\n\nYou also see some combinations of words\nthat might have deadly consequences if you try to understand them.\n\nWhen you look back up, the scribe gives a short nod\nbefore soaring into the sky.
   PL: To tablica pokryta rzędami niezrozumiałych znaków.\n\nNie rozumiem jej w pełni,\nale kilka słów rzuca mi się w oczy.\n\nSąd, potępienie, kaźń…\n\nWidzę też zestawienia słów, których próba\nzrozumienia byłaby chyba zabójcza.\n\nGdy oderwałem wzrok od tablicy, pomocnik\nkrótko skinął głową i wzbił się w niebo.
984. [Wydarzenie Anomalii [90101701] — wariant 1 — wynik — porażka] 이해할 수 없는 문자들이 나열된 판이다.\n\n어쩌면 이해를 할 수 있을 것도 같아 보인다.\n조금만 더 이해하면 될 것 같다.\n\n조금만… 조금만 더…\n\n정신을 차리자, 그것은 사라졌고\n손에 쥔 석판만이 남아 있었다.
   źródło: AbEvents_Mirror.json :: dataList[id=90101701].failureDesc[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It’s a tablet of unknown letters.\n\nYou feel you might be able to understand it.\nIt just needs a little more effort.\n\nA little more… Just a little more…\n\nWhen you come to your senses, the being has disappeared.\nYou were left alone with the tablet in your hands.
   PL: To tablica pokryta rzędami niezrozumiałych znaków.\n\nChyba mógłbym ją jednak zrozumieć.\nJeszcze tylko odrobinę.\n\nOdrobinę… jeszcze odrobinę…\n\nGdy się ocknąłem, tamtego już nie było,\na w dłoni została mi tylko kamienna tablica.

## Spotkanie z Anomalią [90101801]: 90101801 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

985. [Wydarzenie Anomalii [90101801] — pytanie / działanie] 누가 해야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90101801].behaveDesc
   (powtórzenie elementu 970 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
986. [Wydarzenie Anomalii [90101801] — wariant 1 — wynik — sukces] 붙어있는 장미 한 송이를 떼어낸다.\n\n떼어내고 보니 꽃인 줄 알았던 것은\n내장과 같은 질감이다.\n\n꽃의 모습을 한 장기는 무엇을 위한 걸까.
   źródło: AbEvents_Mirror.json :: dataList[id=90101801].successDesc[#0]
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You pick a rose out of it.\n\nWith closer examination, you notice\nthat it has an intestinal texture.\n\nWhat is a flower-shaped organ for?
   PL: Odrywam jedną z róż.\n\nGdy ją oderwałem, okazało się, że to, co wziąłem za kwiat,\nw dotyku przypomina wnętrzności.\n\nCzemu ma służyć narząd w kształcie kwiatu?
987. [Wydarzenie Anomalii [90101801] — wariant 1 — wynik — porażka] 붙어있는 장미 한 송이를 떼어낸다.\n\n떼어 내는 방법이 잘못된 것인지,\n그 꽃은 독특한 질감으로 망그러져 버렸다.\n\n표지판은 여전히 아무런 변화가 없다.
   źródło: AbEvents_Mirror.json :: dataList[id=90101801].failureDesc[#0]
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You pick a rose out of it.\n\nYour careless removal\nhas crushed the uniquely textured flower.\n\nThe sign shows no change.
   PL: Odrywam jedną z róż.\n\nMoże zrobiłem to nie tak,\nbo kwiat zgniótł się w osobliwą maź.\n\nDrogowskaz wciąż ani drgnie.
988. [Wydarzenie Anomalii [90101801] — wariant 2 — wynik — porażka] 분명 눈 앞에는 장미 꽃잎이 흐드러지게 피어있는 것 같지만,\n어째서인지 더 이상 떼어낼 수 있는 장미가 보이지 않는 것만 같다.\n\n손을 뻗어 그 앞을 휘적여 보지만,\n손에는 어떠한 촉감도 느껴지질 않는다.\n\n무언의 거절이란 이런 것일까.\n잠시간 복잡한 마음을 느끼다 떠났다.
   źródło: AbEvents_Mirror.json :: dataList[id=90101801].failureDesc[#1]
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A riot of roses unfolds in full bloom before your eyes,\nyet somehow, you see not a single one that can be plucked.\n\nYou sweep your hand through the tangle of flowers\nbut feel no touch on your hand.\n\nIs this how a rejection speaks without words?\nAfter a brief moment of inner turmoil, you decide to move on.
   PL: Przede mną z pewnością kwitną bujnie płatki róż,\nale z jakiegoś powodu nie widzę już ani jednej róży, którą dałoby się zerwać.\n\nWyciągam rękę i wodzę nią w powietrzu,\nale dłoń niczego nie wyczuwa.\n\nCzy tak wygląda milcząca odmowa?\nZ mętlikiem w głowie postałem chwilę i odszedłem.

## Spotkanie z Anomalią [90101901]: 90101901 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

989. [Wydarzenie Anomalii [90101901] — pytanie / działanie] 누가 해야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90101901].behaveDesc
   (powtórzenie elementu 970 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
990. [Wydarzenie Anomalii [90101901] — wariant 1 — wynik — sukces] 유리병에 녹색 물질을 담는다.\n\n이 물질은 그저 덩어리진 오물이 아니다.\n\n이 안에는 수많은 유충이 헤엄치고 있다.\n\n서로를 잡아먹고 있는 이 유충은\n아마 조개가 낳은 것이 아닐까.
   źródło: AbEvents_Mirror.json :: dataList[id=90101901].successDesc[#0]
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You contain some of the slime in a glass jar.\n\nThis isn’t simply a mass of filth.\n\nNumerous hatchlings swim inside.\n\nThese tiny creatures are feeding on each other;\ncould they be the clam’s offspring?
   PL: Nabieram zielonej substancji do szklanej butelki.\n\nTo nie jest zwykła grudka brudu.\n\nW środku pływa mnóstwo larw.\n\nTe larwy, pożerające się nawzajem,\nzłożył pewnie małż.
991. [Wydarzenie Anomalii [90101901] — wariant 1 — wynik — porażka] 유리병을 들고 그것에게 다가간다.\n\n하지만 내내 고민하다가 이내 돌아선다.\n\n도저히 저것이 지닌 오물은\n손을 내밀어 담지 못할 것만 같다.\n\n오히려, 담아서는 안 될 것이라는 생각이 든다.
   źródło: AbEvents_Mirror.json :: dataList[id=90101901].failureDesc[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You approach with a glass jar in hand.\n\nHowever, hesitation takes hold, and you eventually turn around.\n\nYou couldn’t stand the thought\nof reaching out to contain that filth.\n\nIn fact, you get the feeling that it’s something you mustn’t hold.
   PL: Podchodzę do niego ze szklaną butelką.\n\nAle po długim wahaniu w końcu zawracam.\n\nZa nic nie potrafię wyciągnąć ręki\ni nabrać tego brudu, który z niego cieknie.\n\nCo więcej, mam wrażenie, że nie wolno tego nabierać.

## Spotkanie z Anomalią [90102001]: 90102001 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

992. [Wydarzenie Anomalii [90102001] — pytanie / działanie] 누구를 보내야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90102001].behaveDesc
   limit: do 120 znaków
   EN: Who should be sent?
   PL: Kogo wysłać?
993. [Wydarzenie Anomalii [90102001] — wariant 1 — wynik — sukces] 큰 꽃으로 발걸음을 향하자\n작은 꽃들이 열리며 길을 만든다.\n\n가운데로 나아 갈 때마다\n작은 꽃들이 조아리듯 오므린다.\n\n이윽고 도착하니,\n큰 꽃은 고개를 숙이며 선물을 주었다.
   źródło: AbEvents_Mirror.json :: dataList[id=90102001].successDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As you head for the giant flower,\nthe smaller ones make way.\n\nThey close up their petals as you pass,\nas if to bow down in respect.\n\nOnce you arrived at the end,\nthe giant flower drooped low to offer a present.
   PL: Gdy ruszyłem ku wielkiemu kwiatu,\nmałe kwiaty rozchyliły się, robiąc mi przejście.\n\nZ każdym krokiem w głąb\nmałe kwiaty zamykały się, jakby się kłaniały.\n\nGdy wreszcie dotarłem,\nwielki kwiat pochylił głowę i wręczył mi dar.
994. [Wydarzenie Anomalii [90102001] — wariant 1 — wynik — porażka] 큰 꽃으로 발걸음을 옮긴다.\n\n주변에 흐드러져 있는 작은 꽃들이 어지러이 움직인다.\n\n그 꽃들이 여기저기에서 나를\n쳐다보는 듯 해, 길을 잃을 듯하다.\n\n다시 쳐다보니,\n큰 꽃은 아직도 내게 손짓하고 있다.
   źródło: AbEvents_Mirror.json :: dataList[id=90102001].failureDesc[#0]
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You head for the giant flower.\n\nThe small blooming ones scuttle and shuffle.\n\nThey seem to be staring from all directions.\nYou feel like you might get lost.\n\nLooking back up,\nthe giant flower still waves to you.
   PL: Ruszam w stronę wielkiego kwiatu.\n\nMałe kwiaty, gęsto rozsiane dokoła, poruszają się chaotycznie.\n\nZewsząd zdają się na mnie patrzeć,\naż mam wrażenie, że zabłądzę.\n\nGdy znów spoglądam przed siebie,\nwielki kwiat wciąż przywołuje mnie gestem.
995. [Wydarzenie Anomalii [90102001] — wariant 2 — wynik — porażka] 어떻게 해도 꽃에 다가갈 수 없었다.\n\n그저 나는 멀찍이 보이는 꽃을\n바라보기만 할 뿐이었다.\n\n문득, 그리운 마음이 들어 손을 흔들었다.\n\n그러자 모든 꽃이 순식간에\n붉게 물들며 이쪽으로 고개를 돌렸다.\n\n우리를 바라보는 것만 같던\n붉은 꽃잎은, 이윽고 우리를 덮쳤다.\n\n마치 어중간한 마음으로 나에게 손을 내밀지 말라는 듯이.
   źródło: AbEvents_Mirror.json :: dataList[id=90102001].failureDesc[#1]
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You couldn’t approach the flower no matter what you tried.\n\nAll you could do was gaze at it from a distance.\n\nA sudden wave of nostalgia prompts you to wave.\n\nIn an instant, all the flowers went awash with red,\nsimultaneously turning to face you.\n\nAfter staring into us for a little while,\ntheir red petals flew at us.\n\nIt was like a punishment for making a half-hearted gesture.
   PL: Choćbym nie wiem co robił, nie mogłem zbliżyć się do kwiatu.\n\nMogłem tylko patrzeć na niego\nz daleka.\n\nNagle ogarnęła mnie tęsknota i pomachałem.\n\nW jednej chwili wszystkie kwiaty\nzabarwiły się na czerwono i zwróciły ku nam.\n\nCzerwone płatki, które zdawały się\nnam przyglądać, w końcu rzuciły się na nas.\n\nJakby mówiły: nie wyciągaj do mnie ręki, jeśli nie jesteś pewien.

## Spotkanie z Anomalią [90102101]: 90102101 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

996. [Wydarzenie Anomalii [90102101] — pytanie / działanie] 어떻게 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90102101].behaveDesc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
997. [Wydarzenie Anomalii [90102101] — wariant 1 — wynik — sukces] 방향을 알려주길 기다렸다는 듯\n손짓과 동시에 그곳으로 달려간다.\n\n그것이 달려가고 남은 빈자리에 무언가 떨어져 있다.\n\n어느 날개를 상징하는 그림이 그려진 푸른 라이터.\n\n직원에게 전달하는 지급품 중에\n그런 것이 있다는 소문을 들은 적이 있다.\n\n저것은, 승객이 아니라 운송회사의 직원이었던 것 같다.
   źródło: AbEvents_Mirror.json :: dataList[id=90102101].successDesc[#0]
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As soon as it’s shown where to go,\nit runs in that direction.\n\nYou notice it dropped something as it began to sprint.\n\nA blue lighter with a Wing’s logo on it.\n\nYou heard stories of that Wing\nproviding its employees with supplies like this.\n\nIt would seem that it was an employee of the transport company, not a passenger.
   PL: Jakby tylko czekało, aż ktoś wskaże mu kierunek,\nledwie machnąłem ręką, pobiegło w tamtą stronę.\n\nNa miejscu, gdzie przed chwilą stało, coś leży.\n\nNiebieska zapalniczka z symbolem jednego ze Skrzydeł.\n\nSłyszałem plotki, że takie rzeczy\nwydaje się pracownikom.\n\nWychodzi na to, że to nie był pasażer, tylko pracownik firmy przewozowej.
998. [Wydarzenie Anomalii [90102101] — wariant 1 — wynik — porażka] 방향을 알려야 한다는 생각하는 사이,\n그것은 천천히 다가오기 시작했다.\n\n얼떨결에 아무 곳을 향해서 손짓하자,\n그곳으로 천천히 걸어 나간다.\n\n그리고 얼마 지나지 않아,\n철판이 구겨지고 무언가 찢어지는 듯한 소리가 들려 왔다.
   źródło: AbEvents_Mirror.json :: dataList[id=90102101].failureDesc[#0]
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: While you were in contemplation,\nit slowly shambled your way.\n\nWhen you point in a random direction out of panic,\nit changes course to follow the instruction.\n\nMoments later,\nyou heard the noise of metal plates crumpling, and something else ripping apart.
   PL: Gdy zastanawiałem się, jak wskazać mu kierunek,\nto coś powoli ruszyło w naszą stronę.\n\nW popłochu machnąłem ręką byle gdzie,\na ono powoli tam poszło.\n\nNiedługo potem\nrozległ się zgrzyt gniecionej blachy i odgłos, jakby coś się rozdzierało.

## Spotkanie z Anomalią [90102102]: 90102102 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

999. [Wydarzenie Anomalii [90102102] — pytanie / działanie] 누구를 앞세워야 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90102102].behaveDesc
   (powtórzenie elementu 946 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1000. [Wydarzenie Anomalii [90102102] — wariant 1 — wynik — sukces] {0} 수감자가 앞서 걸어가면, 멀뚱히 서 있던 승객이 뒤따른다.\n\n빠져나갈 만한 장소에 도착하면 승객은 감사를 표하듯 고개를 숙인다.\n\n무언가 떨어지는 소리가 들린 자리에 순찰용으로 보이는 손전등 하나가 남아있다.\n\n아무래도 길을 잃었던 것이 아니라, 주변을 순찰하던 운송회사의 직원이었던 모양이다.\n\n우리가 그것을 안내해준 게 아니라, 그것이 우리가 잘 나가는지 확인한 걸지도 모르겠다.
   źródło: AbEvents_Mirror.json :: dataList[id=90102102].successDesc[#0]
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} takes a few steps, and the passenger follows.\n\nAs we draw closer to what appears to be an exit, the passenger bows down as though to show us gratitude.\n\nWe heard something fall; it left behind what appears to be a patrol flashlight.\n\nLooks like it wasn't lost after all. It may have been an employee of a transport company that happened to be patrolling the area.\n\nMaybe we didn't guide it—maybe it was merely following us to make sure that we found the right exit.
   PL: Gdy {0} rusza przodem, pasażer, który dotąd stał bezradnie, podąża z tyłu.\n\nGdy docieramy do miejsca, którędy da się wyjść, pasażer pochyla głowę, jakby dziękował.\n\nTam, gdzie coś upadło z łoskotem, została latarka, chyba patrolowa.\n\nWygląda na to, że wcale się nie zgubił, tylko był pracownikiem firmy przewozowej, który patrolował okolicę.\n\nMoże to nie my go prowadziliśmy, tylko on pilnował, czy na pewno trafimy do wyjścia.
1001. [Wydarzenie Anomalii [90102102] — wariant 1 — wynik — porażka] {0} 수감자가 앞서 걸어가면, 멀뚱히 서 있던 승객이 뒤따른다.\n\n걸어가다보니 제자리로 돌아왔다.\n\n승객은 의아한 듯 양팔을 흔들다가 자신이 앞장서서 어딘가로 걸어가기 시작했다.\n\n따라가니 이곳에서 나가는 출구가 보인다.
   źródło: AbEvents_Mirror.json :: dataList[id=90102102].failureDesc[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} takes a few steps, and the passenger follows.\n\nAfter a while, {0} accidentally leads us back to where we started.\n\nThe passenger stands there, somewhat confused and awkwardly waving its arms, before striding forth and beckoning us to follow.\n\nIt led us to the exit.
   PL: Gdy {0} rusza przodem, pasażer, który dotąd stał bezradnie, podąża z tyłu.\n\nPo chwili marszu wróciliśmy w to samo miejsce.\n\nPasażer, jakby zdziwiony, pomachał oboma ramionami, po czym sam ruszył przodem.\n\nIdąc za nim, dostrzegamy wyjście.

## Spotkanie z Anomalią [90102201]: 90102201 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

1002. [Wydarzenie Anomalii [90102201] — pytanie / działanie] 어떻게 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90102201].behaveDesc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1003. [Wydarzenie Anomalii [90102201] — wariant 1 — wynik — sukces] 다가오는 팔을 피해 몸을 비틀었다.\n\n집착스레 다가오는 팔 중 유독 작은 팔이 보인다.\n\n그 팔을 향해 손을 뻗어 잡아당기면, 석상의 움직임이 완전히 멎는다.\n\n손에는 이때껏 보지 못한 대칭된 조각상이 남아있다.
   źródło: AbEvents_Mirror.json :: dataList[id=90102201].successDesc[#0]
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You quickly ducked out of its path.\n\nAmong the onslaught of the obsessively encroaching hands is a particularly small hand.\n\nYou reach out and pull on that hand. The statue ceases to move.\n\nIn your hands is an unforeseen, symmetrical figurine.
   PL: Wykręciłem się, unikając zbliżających się ramion.\n\nWśród ramion, które z obsesyjnym uporem sięgają ku mnie, jedno jest wyjątkowo małe.\n\nGdy chwytam je i ciągnę, posąg zupełnie nieruchomieje.\n\nW dłoni zostaje mi symetryczna figurka, jakiej jeszcze nie widziałem.
1004. [Wydarzenie Anomalii [90102201] — wariant 1 — wynik — porażka] 다가오는 팔을 피해 몸을 비틀었다.\n\n하지만 집착스레 다가오는 팔을\n전부 피하는 것은 쉬운 일이 아니었다.\n\n몇몇 팔들이 우리를 잡아 뜯었다.\n\n빠져나올 수는 있었지만, 잃은 것도 많았다.
   źródło: AbEvents_Mirror.json :: dataList[id=90102201].failureDesc[#0]
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You quickly ducked out of its path.\n\nHowever, it was no easy task\nto avoid its obsessive hands.\n\nA few of them managed to grab and scratch at us.\n\nThough we managed to escape, we suffered a lot.
   PL: Wykręciłem się, unikając zbliżających się ramion.\n\nAle uniknąć wszystkich ramion,\nktóre z uporem sięgały ku nam, nie było łatwo.\n\nKilka z nich nas pochwyciło i poszarpało.\n\nUdało się wyrwać, ale wiele straciliśmy.

## Spotkanie z Anomalią [90103101]: 90103101 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

1005. [Wydarzenie Anomalii [90103101] — pytanie / działanie] 어떻게 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90103101].behaveDesc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1006. [Wydarzenie Anomalii [90103101] — wariant 1 — wynik — sukces] 근처에 있는 짐을 들어\n왼쪽에서 오른쪽으로 옮긴다.\n\n그리고는 몸통에 쓰여있는 숫자가 하나 올랐다.\n\n그저 그것뿐이었나? 그런 생각이 들 때쯤,\n기계는 팔을 들어 진공관을 다른 것으로 교체하였다.\n\n원래 달려있던 것을 내밀기에,\n그대로 받아들었다.
   źródło: AbEvents_Mirror.json :: dataList[id=90103101].successDesc[#0]
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It lifts a nearby object\nto carry it from left to right.\n\nThe count on its body went up by 1.\n\nJust as you started to wonder if that was it,\nthe machine replaced one of its vacuum tubes with a new one.\n\nIt presented the old one to you,\nand naturally, you accepted.
   PL: Maszyna podnosi leżący nieopodal bagaż\ni przenosi go z lewej na prawo.\n\nPo czym liczba wypisana na jej korpusie wzrasta o jeden.\n\nCzy to wszystko? Akurat gdy tak pomyślałem,\nmaszyna uniosła ramię i wymieniła jedną z lamp próżniowych.\n\nPodała mi tę, która była w niej wcześniej,\nwięc po prostu ją przyjąłem.
1007. [Wydarzenie Anomalii [90103101] — wariant 1 — wynik — porażka] 근처에 있는 짐을 들어\n오른쪽에서 왼쪽으로 옮긴다.\n\n그러던 중에, 무언가에 걸린 듯이\n짐을 든 채로 덜컥 멈추어 버린다.\n\n몸통에 들어있는 진공관이 갑작스럽게 번쩍인다.\n\n온갖 숫자와 문자가 어지러이\n오르내리더니, 이내 꺼져버렸다.\n\n동시에, 손에 든 커다란 짐이 바닥으로 떨어지고…\n몇몇이 그 아래에 위치하게 되었다.
   źródło: AbEvents_Mirror.json :: dataList[id=90103101].failureDesc[#0]
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It lifts a nearby object\nto carry it from right to left.\n\nWhile it was moving the object,\nit suddenly came to a halt.\n\nThe vacuum tubes in its body suddenly flicker.\n\nAfter flashing random letters and numbers,\neverything shut off.\n\nWith its power gone, the object slipped from its hands and fell.\n…A few of us were standing in the impact zone.
   PL: Maszyna podnosi leżący nieopodal bagaż\ni przenosi go z prawej na lewo.\n\nW pewnej chwili staje jak wryta,\nz bagażem w rękach, jakby się o coś zacięła.\n\nLampy próżniowe w jej korpusie nagle rozbłyskują.\n\nWszelkie cyfry i litery skaczą w górę i w dół\nw zawrotnym tempie, po czym wszystko gaśnie.\n\nW tej samej chwili ogromny bagaż leci na podłogę…\na kilka osób znalazło się akurat pod nim.

## Spotkanie z Anomalią [90103301]: 90103301 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

1008. [Wydarzenie Anomalii [90103301] — pytanie / działanie] 어떻게 할까?
   źródło: AbEvents_Mirror.json :: dataList[id=90103301].behaveDesc
   (powtórzenie elementu 324 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1009. [Wydarzenie Anomalii [90103301] — wariant 1 — wynik — sukces] '지네에게 자극과 고통을 주면\n방출하는 전기의 강도가 더 강해집니다.'\n\n버튼 위의 안내문은 그렇게 적혀있다.\n\n물방울 모양의 버튼을 누르자, 수조에 물이 가득 찼다.\n\n지네는 그 수조 속에서 춤을 추듯 이리저리 몸을 꼰다.\n\n즐거워서 주는 춤은 아닌 것 같았다.
   źródło: AbEvents_Mirror.json :: dataList[id=90103301].successDesc[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Apply stimulation and pain to the centipede\nto increase the discharge intensity.”\n\nSo writes a message above the buttons.\n\nWhen you pressed the drop-shaped button, the tank was filled with water.\n\nThe centipede twists its body as if in some sort of dance.\n\nIt didn’t seem to be out of joy.
   PL: “Bodźce i ból zadawane skolopendrze\nzwiększają natężenie wyładowań.”\n\nTak głosi napis nad przyciskiem.\n\nGdy nacisnąłem przycisk w kształcie kropli, akwarium wypełniło się wodą.\n\nSkolopendra wije się w wodzie na wszystkie strony, jakby tańczyła.\n\nNie wyglądało jednak na taniec z radości.
1010. [Wydarzenie Anomalii [90103301] — wariant 1 — wynik — porażka] '지네에게 자극과 고통을 주면\n방출하는 전기의 강도가 더 강해집니다.\n\n버튼 위의 안내문은 그렇게 적혀있다.\n\n물방울 모양의 버튼을 누르자, 수조에 물이 가득 찼다.\n\n지네는 그 수조 속에서 춤을 추듯 이리저리 몸을 꼰다.\n\n순간, 지네의 꼬리 부근이 수조를\n긁었다는 생각이 들었을 때, 수조의 유리가\n수많은 갈래가 사라지면서 물이 쏟아져 내려왔다.\n\n고압 전기가 담긴 물이 모두에게 쏟아져 내렸다.
   źródło: AbEvents_Mirror.json :: dataList[id=90103301].failureDesc[#0]
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: “Apply stimulation and pain to the centipede\nto increase the discharge intensity.”\n\nSo writes a message above the buttons.\n\nWhen you pressed the drop-shaped button, the tank was filled with water.\n\nThe centipede twists its body as if in some sort of dance.\n\nYou watched the centipede’s tail scratch the tank’s surface. \nThe glass cracked and shattered to pieces immediately afterward.\n\nThe electrified water cascaded all over us.
   PL: “Bodźce i ból zadawane skolopendrze\nzwiększają natężenie wyładowań.\n\nTak głosi napis nad przyciskiem.\n\nGdy nacisnąłem przycisk w kształcie kropli, akwarium wypełniło się wodą.\n\nSkolopendra wije się w wodzie na wszystkie strony, jakby tańczyła.\n\nLedwie pomyślałem, że jej ogon zarysował\nszybę, szkło rozprysło się na tysiąc\nkawałków, a woda chlusnęła na zewnątrz.\n\nWoda naładowana prądem wysokiego napięcia zalała wszystkich.

## Spotkanie z Anomalią [90101501]: 90101501 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

1011. [Wydarzenie Anomalii [90101501] — pytanie / działanie] 누가 나설까?
   źródło: AbEvents_Mirror.json :: dataList[id=90101501].behaveDesc
   limit: do 120 znaków
   EN: Who will step forth?
   PL: Kto wystąpi?
1012. [Wydarzenie Anomalii [90101501] — wariant 1 — wynik — sukces] "아하, 좋아! 여기, 한 잔 받게."\n\n독하고도 뜨거운 액체가 몸 속을 이리저리 헤집는 듯한 기분이 든다.\n\n"음, 마시는 모습이 썩 맘에 드는 걸!"\n\n몸이 뭉근하게 떠오르는 듯한 기분이 들더니, 어딘가 컨디션이 좋아진 것만 같은 느낌이 든다.\n\n"효능이 느껴져? 이게 약주라고, 약주! 자, 한 잔 더 받아!"\n\n몇 잔을 더 얻어 마시고, 기분 좋은 걸음으로 그 곳을 벗어 났다.
   źródło: AbEvents_Mirror.json :: dataList[id=90101501].successDesc[#0]
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Aha, good! Here, have a drink."\n\nIt feels as though a hard, burning liquid is rampaging around the body.\n\n"Mmm, I like the way you drink it!"\n\nA steadily floating sensation is followed by the feeling that you're in better shape somehow.\n\n"Feeling the magic at work? This is what we call medicinal booze! Go on then, go for another shot!"\n\nAfter a few more shots of the liquor, we left the place with gleeful steps.
   PL: “Aha, świetnie! Masz, wypij kieliszek.”\n\nMocny, palący płyn rozchodzi się po ciele, jakby buszował we wnętrznościach.\n\n“Hm, podoba mi się, jak pijesz!”\n\nCiało jakby leciutko się unosi, a samopoczucie jakoś się poprawia.\n\n“Czujesz, jak działa? To jest trunek leczniczy, leczniczy! No, jeszcze jeden!”\n\nPo kilku kolejnych kieliszkach na koszt gospodarza wyszliśmy stamtąd raźnym krokiem.
1013. [Wydarzenie Anomalii [90101501] — wariant 1 — wynik — porażka] "아하, 좋아! 여기, 한 잔 받게."\n\n독하고도 뜨거운 액체가 몸 속을 이리저리 헤집는 듯한 기분이 든다.\n\n"어이... 괜찮아?"\n\n별안간 속이 메슥거리더니, 눈 앞이 천천히 오른쪽으로 돌아가기 시작한다.\n\n"에잉... 이 좋은 걸... 안 맞는가 보군 그래. 더 마시진 말게."\n\n시야가 점점 더 빠르게 돌아가는 것만 같아, 서둘러 그 곳을 벗어났다.\n\n이리저리 부딪힌 것 같았지만, 어느 순간 부터 그 조차 기억이 나지 않게 되었다.
   źródło: AbEvents_Mirror.json :: dataList[id=90101501].failureDesc[#0]
   limit: do 650 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Aha, good! Here, have a drink."\n\nIt feels as though a hard, burning liquid is rampaging around the body.\n\n"Hey... You alright?"\n\nA sudden nausea is followed by the view slowly turning to the right.\n\n"A real shame... It's such a good drink... but I guess your body doesn't agree with it. You should stop drinking it."\n\nTrying to hold the eyes and head that were starting to spin faster, we left in a hurry.\n\nThe way out might have been accompanied by bumps and slams into walls, but even that blurred out of memory.
   PL: “Aha, świetnie! Masz, wypij kieliszek.”\n\nMocny, palący płyn rozchodzi się po ciele, jakby buszował we wnętrznościach.\n\n“Ej… wszystko w porządku?”\n\nNagle żołądek podchodzi do gardła, a świat przed oczami zaczyna powoli obracać się w prawo.\n\n“Ech… taki dobry trunek… a widać ci nie służy. Więcej nie pij.”\n\nŚwiat zdawał się wirować coraz szybciej, więc czym prędzej wynieśliśmy się stamtąd.\n\nChyba obijaliśmy się o wszystko po drodze, ale od pewnej chwili nawet tego nie pamiętam.

## Spotkanie z Anomalią [90101503]: 90101503 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

1014. [Wydarzenie Anomalii [90101503] — pytanie / działanie] 누가 나설까?
   źródło: AbEvents_Mirror.json :: dataList[id=90101503].behaveDesc
   (powtórzenie elementu 1011 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1015. [Wydarzenie Anomalii [90101503] — wariant 1 — wynik — sukces] "오호! 그럼 여기 한 잔 받게."\n\n{0} 수감자는 정말 술을 좋아하는 건지, 아니면 맞춰주려는 건지.\n열심히 독한 술을 들이켰다.\n\n"이거 아무래도 이 술이 임자를 만난 모양이군!"\n"사실 술을 병으로 마시는 것보다 맛있게 먹는 방법이 하나 있지."\n\n자욱한 증기 너머에서 큰 술통이 날아왔다.\n위태롭게 술통을 받아들면, 호탕한 목소리가 들려온다.\n\n"그건 바로 술통 째로 마시는 거라네."
   źródło: AbEvents_Mirror.json :: dataList[id=90101503].successDesc[#0]
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Oho! Then here, have a drink."\n\n{0} began chugging the strong liquor.\nIt's uncertain whether {0} really likes to drink, or is simply trying to indulge the entity.\n\n"Hot damn, looks like the hooch's finally found its match!"\n"Y'know what's better than neckin' the whole bottle?"\n\nSomething chucks a huge barrel of liquor toward us from beyond the thick miasma of steam.\nWe barely managed to catch the barrel. A lively voice booms in our direction.\n\n"A keg stand!"
   PL: “Oho! To masz, wypij kieliszek.”\n\nCzy {0} naprawdę lubi wypić, czy tylko chce mu dogodzić?\nW każdym razie z zapałem wychyla mocny trunek.\n\n“No proszę, ten trunek wreszcie trafił na godnego siebie!”\n“Ale wiesz, jest sposób, żeby pić smaczniej niż z butelki.”\n\nZza gęstych kłębów pary nadlatuje wielka beczka.\nGdy ledwo-ledwo ją łapiemy, rozlega się tubalny głos:\n\n“Pić prosto z beczki!”
1016. [Wydarzenie Anomalii [90101503] — wariant 1 — wynik — porażka] "오호! 그럼 여기 한 잔 받게."\n\n{0} 수감자는 정말 술을 좋아하는 건지, 아니면 맞춰주려는 건지.\n열심히 독한 술을 들이켰다.\n\n"이거 아무래도 이 술이 임자를 만난 모양이군!"\n"사실 술을 병으로 마시는 것보다 맛있게 먹는 방법이 하나 있지."\n\n자욱한 증기 너머에서 큰 술통이 날아왔다.\n너무 갑작스럽게 던져진 술통은 그대로 바닥에 떨어져 박살났다.\n\n"그건 바로 술통 째로… 아, 아니 그 귀한 걸 왜 받지도 않고!"\n"에잉! 술통 파편이라도 가져가게. 거기 스며든 향도 일품이니까."
   źródło: AbEvents_Mirror.json :: dataList[id=90101503].failureDesc[#0]
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: "Oho! Then here, have a drink."\n\n{0} began chugging the strong liquor.\nIt's uncertain whether {0} really likes to drink, or is simply trying to indulge the entity.\n\n"Hot damn, looks like the hooch's finally found its match!"\n"Y'know what's better than neckin' the whole bottle?"\n\nSomething chucks a huge barrel of liquor toward us from beyond the steam.\nThe abruptness of that aggressive throw completely caught us off guard; without a soft landing spot, the barrel shatters against the ground.\n\n"A keg sta— Aw, what the heck! Y'know how precious that barrel was?!"\n"Bah! At least take the barrel splinters with you. It's got a pretty strong, top-notch aroma of its own."
   PL: “Oho! To masz, wypij kieliszek.”\n\nCzy {0} naprawdę lubi wypić, czy tylko chce mu dogodzić?\nW każdym razie z zapałem wychyla mocny trunek.\n\n“No proszę, ten trunek wreszcie trafił na godnego siebie!”\n“Ale wiesz, jest sposób, żeby pić smaczniej niż z butelki.”\n\nZza gęstych kłębów pary nadlatuje wielka beczka.\nRzucona tak znienacka, spada prosto na ziemię i roztrzaskuje się w drzazgi.\n\n“Pić prosto z bec… Ach, czemu nikt nie złapał takiego skarbu!”\n“Ech! Weź chociaż drzazgi z beczki. Zapach, który w nie wsiąkł, też jest przedni.”

## Spotkanie z Anomalią [90103001]: 90103001 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

1017. [Wydarzenie Anomalii [90103001] — pytanie / działanie] 누가 나설까?
   źródło: AbEvents_Mirror.json :: dataList[id=90103001].behaveDesc
   limit: do 120 znaków
   EN: Who will lift the skull?
   PL: Kto wystąpi?
1018. [Wydarzenie Anomalii [90103001] — wariant 1 — wynik — sukces] 웃고 있는 해골을 들어올렸다.\n\n무엇이 즐거운 것인지, 그것은 연신 치아를 따각거리며 손 안에서 움직인다.\n\n그러다 문득, 몸이 가벼워짐을 느낀다.\n\n주변을 둘러보니, 모두가 그런듯 하다.\n\n신기함을 느끼며 두 손을 바라보니, 어느새 해골은 사라져 있는 후 였다.
   źródło: AbEvents_Mirror.json :: dataList[id=90103001].successDesc[#0]
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The laughing skull was lifted.\n\nElated for whatever reason, it keeps clattering its teeth and wobbling on the hands.\n\nAll of a sudden, you feel your body getting lighter.\n\nLooking around, you notice that everyone seems to be experiencing the same thing.\n\nWhen you looked back at the hands, the skull disappeared before you could notice.
   PL: Podniosłem roześmianą czaszkę.\n\nCzymkolwiek tak się cieszy, bez przerwy kłapie zębami i podskakuje mi w dłoniach.\n\nAż nagle czuję, że ciało mi lżeje.\n\nRozglądam się: wszyscy chyba czują to samo.\n\nZdumiony spoglądam na swoje dłonie, a czaszki już w nich nie ma.
1019. [Wydarzenie Anomalii [90103001] — wariant 1 — wynik — porażka] 웃고 있는 해골을 들어올렸다.\n\n그러자, 이상하게도 방금까지 웃고있던 해골의 모습이 돌연 무표정하게 변해버렸다.\n\n무슨 문제일까 궁금해, 해골을 향해 고개를 들어올렸더니...\n\n"?!"\n\n그 해골은 커다랗게 턱을 벌려, {0} 수감자를 깨물고 사라져 버렸다.
   źródło: AbEvents_Mirror.json :: dataList[id=90103001].failureDesc[#0]
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The laughing skull was lifted.\n\nStrangely enough, the skull's expression suddenly turned blank as soon as it was held.\n\nWondering what might be the problem, the Sinner moved their head closer to the skull, and...\n\n"?!"\n\nThe skull opened its jaws wide and bit {0} before disappearing.
   PL: Podniosłem roześmianą czaszkę.\n\nI wtedy, o dziwo, czaszka, która dopiero co się śmiała, nagle traci wszelki wyraz.\n\nCo jest nie tak? Gdy uniosłem głowę, by na nią spojrzeć…\n\n“?!”\n\nCzaszka rozwiera szeroko szczęki, kąsa Grzesznika {0} i znika.

## Spotkanie z Anomalią [90103002]: 90103002 (AbEvents_Mirror)
- plik wydarzenia: `AbEvents_Mirror.json` (wraz z komunikatami wyniku `AbEventsResultLog`)

1020. [Wydarzenie Anomalii [90103002] — pytanie / działanie] 누가 나설까?
   źródło: AbEvents_Mirror.json :: dataList[id=90103002].behaveDesc
   (powtórzenie elementu 1017 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1021. [Wydarzenie Anomalii [90103002] — wariant 1 — wynik — sukces] 화가 난 듯한 해골을 들어올렸다.\n\n대체 무엇에 기분이 나빠진 것인지, 그것은 허공에 존재하는 무언가를 물어 뜯기라도 하려는 듯 치아를 딱딱 거렸다.\n\n그러다 문득, 손아귀가 가벼워짐을 느꼈다.\n\n"이건..."\n\n방금 까지 덜그럭 거렸던 해골은 온데간데 없고, 빛나는 무언가가 손바닥에 남아 있었다.
   źródło: AbEvents_Mirror.json :: dataList[id=90103002].successDesc[#0]
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The angry-looking skull was lifted.\n\nUpset for whatever reason, it clattered its teeth as if it was trying to bite something in the air.\n\nAll of a sudden, the hands felt lighter.\n\n"Is this..."\n\nThe skull vanished into thin air, and a glowing object was left on the hands.
   PL: Podniosłem rozgniewaną czaszkę.\n\nCo ją tak rozzłościło? Kłapie zębami, jakby chciała rozszarpać coś, co wisi w powietrzu.\n\nAż nagle poczułem, że w dłoniach zrobiło się lżej.\n\n“To jest…”\n\nCzaszki, która przed chwilą klekotała, ani śladu, a na dłoni zostało coś lśniącego.
1022. [Wydarzenie Anomalii [90103002] — wariant 1 — wynik — porażka] 화가 난 듯한 해골을 들어올렸다.\n\n그러자, 이상하게도 방금까지 기분이 나빠보였던 해골의 모습이 돌연 무표정하게 변해버렸다.\n\n무슨 문제일까 궁금해, 해골을 향해 고개를 들어올렸더니...\n\n"?!"\n\n그 해골은 커다랗게 턱을 벌려, {0} 수감자를 깨물고 사라져 버렸다.
   źródło: AbEvents_Mirror.json :: dataList[id=90103002].failureDesc[#0]
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: The angry-looking skull was lifted.\n\nStrangely enough, the skull's expression suddenly turned blank as soon as it was held.\n\nWondering what might be the problem, the Sinner moved their head closer to the skull, and...\n\n"?!"\n\nThe skull opened its jaws wide and bit {0} before disappearing.
   PL: Podniosłem rozgniewaną czaszkę.\n\nI wtedy, o dziwo, czaszka, która przed chwilą wydawała się rozzłoszczona, nagle traci wszelki wyraz.\n\nCo jest nie tak? Gdy uniosłem głowę, by na nią spojrzeć…\n\n“?!”\n\nCzaszka rozwiera szeroko szczęki, kąsa Grzesznika {0} i znika.
