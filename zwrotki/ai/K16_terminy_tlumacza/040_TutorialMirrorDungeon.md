# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `TutorialMirrorDungeon` · elementów: 46

1. [AI · content] 획득한 E.G.O 기프트가 표시됩니다. E.G.O 기프트는 던전 안에서 적용되는 강력한 효과를 주는 아이템입니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P10_D1].content ; dataList[id=TutoMD06_P11_D1].content ; dataList[id=TutoMD07_P12_D3].content ; dataList[id=TutoMD08_P12_D3].content ; dataList[id=tutorial_mirrordungeon04_page_11_desc_01].content
   EN: Acquired E.G.O Gifts are displayed here. E.G.O Gifts are items that offer powerful effects that last until the end of the Dungeon.
   PL: Tutaj widnieją zdobyte E.G.O Gift — przedmioty zapewniające potężne efekty działające wewnątrz lochu.

2. [AI · content] E.G.O 기프트
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P10_T1].content ; dataList[id=TutoMD06_P11_T1].content ; dataList[id=TutoMD07_P12_T3].content ; dataList[id=TutoMD08_P12_T3].content ; dataList[id=tutorial_mirrordungeon04_page_11_title_01].content
   EN: E.G.O Gifts
   PL: E.G.O Gift

3. [AI · content] 코스트를 소모하여 E.G.O 기프트를 구입하거나 회복과 부활, 편성 교체, 인격 스킬 교체를 진행할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P11_D2].content
   EN: At Shops, you can spend your 'Cost' to purchase E.G.O Gifts, heal or revive allies, deploy/swap out additional Identities, or replace Identity Skills.
   PL: W Sklepie wydasz Koszt na zakup E.G.O Gift, leczenie i wskrzeszanie, zmianę składu lub wymianę umiejętności Tożsamości.

4. [AI · content] 또한 E.G.O 기프트를 상점에서 판매하여 코스트를 획득하거나, E.G.O 기프트를 합성하여 더욱 유용한 E.G.O 기프트를 획득할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P11_D3].content ; dataList[id=TutoMD06_P12_D3].content ; dataList[id=TutoMD07_P13_D3].content ; dataList[id=TutoMD08_P13_D3].content
   EN: Also, you can sell your E.G.O Gifts at Shops to gain more Cost or Fuse your E.G.O Gifts to gain even more useful E.G.O Gifts.
   PL: Możesz też sprzedawać E.G.O Gift za Koszt albo syntezować je, aby zdobyć jeszcze bardziej przydatne E.G.O Gift.

5. [AI · content] 전투 보상 카드를 통해 코스트,E.G.O 기프트 또는 E.G.O 자원을 획득할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P12_D2].content
   EN: You can obtain various resources such as Cost, E.G.O Gifts, or E.G.O Resources from the Encounter Reward Cards.
   PL: Z Kart Nagród za Walkę zdobędziesz Koszt, E.G.O Gift lub zasoby E.G.O.

6. [AI · content] 층을 클리어할 경우, E.G.O 기프트와 함께 연결된 고난 효과를 선택하여 획득합니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P13_D1].content ; dataList[id=TutoMD06_P15_D1].content ; dataList[id=TutoMD07_P17_D1].content ; dataList[id=TutoMD08_P17_D1].content
   EN: Upon clearing a floor, you will obtain random enemy buffs linked to each E.G.O Gift.
   PL: Po ukończeniu piętra wybierasz E.G.O Gift wraz z powiązanym z nim efektem Próby.

7. [AI · content] Hard 난이도로 진행 시, E.G.O 기프트를 2개 선택할 수 있습니다. 대신 고난 효과도 2개를 선택하게 됩니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P13_D3].content ; dataList[id=TutoMD06_P15_D3].content ; dataList[id=TutoMD07_P17_D3].content ; dataList[id=TutoMD08_P17_D3].content
   EN: In Hard difficulty, you can select 2 E.G.O Gifts. However, this means that you will be selecting 2 Mounting Trials in the process as well.
   PL: Na poziomie Hard możesz wybrać 2 E.G.O Gift, lecz wiąże się to również z wyborem 2 efektów Prób.

8. [AI · content] E.G.O 기프트와 추가되는 고난
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P13_T1].content ; dataList[id=TutoMD06_P15_T1].content ; dataList[id=TutoMD07_P17_T1].content ; dataList[id=TutoMD08_P17_T1].content
   EN: E.G.O Gifts & Mounting Trials
   PL: E.G.O Gift i dodawane Próby

9. [AI · content] 거울 던전에 등장하는 E.G.O 기프트를 확인할 수 있습니다. 거울 던전 진행 중에 획득한 E.G.O 기프트의 기록이 수집됩니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P3_D3].content
   EN: You can view the list of E.G.O Gifts that appear in the Mirror Dungeon. Obtaining an E.G.O Gift in the Mirror Dungeon will add an entry to your E.G.O Gift Compendium.
   PL: Tutaj przejrzysz E.G.O Gift występujące w Lochach Lustra. Zdobycie E.G.O Gift podczas wyprawy dodaje jego wpis do Kompendium.

10. [AI · content] E.G.O 기프트 기록집
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P3_T3].content ; dataList[id=TutoMD06_P3_T3].content ; dataList[id=TutoMD07_P3_T3].content ; dataList[id=TutoMD08_P3_T3].content ; dataList[id=tutorial_mirrordungeon04_page_03_title_04].content
   EN: E.G.O Gift Compendium
   PL: Kompendium E.G.O Gift

11. [AI · content] 거울 던전 입장 시, E.G.O 기프트의 키워드별 항목이 제시됩니다
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P7_D1].content ; dataList[id=TutoMD06_P7_D1].content ; dataList[id=TutoMD07_P7_D1].content ; dataList[id=TutoMD08_P7_D1].content
   EN: Upon Mirror Dungeon entry, you will be given Keyword categories to choose E.G.O Gifts from.
   PL: Przy wejściu do Lochów Lustra prezentowane są kategorie E.G.O Gift według słów kluczowych.

12. [AI · content] 각 키워드별 항목의 등장 E.G.O 기프트는 고정이며, 선택한 카테고리 내에 있는 E.G.O 기프트를 선택 가능한 수만큼 획득할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P7_D2].content ; dataList[id=TutoMD06_P7_D2].content ; dataList[id=TutoMD07_P7_D2].content ; dataList[id=TutoMD08_P7_D2].content ; dataList[id=tutorial_mirrordungeon04_page_05_desc_02].content
   EN: E.G.O Gifts appearing in each category are fixed. You can choose as many E.G.O Gifts as it is available to you from the same category.
   PL: Pula E.G.O Gift w każdej kategorii słowa kluczowego jest stała; z wybranej kategorii możesz dobrać tyle E.G.O Gift, na ile pozwala twój limit.

13. [AI · content] 이 단계에서 선택한 키워드에 해당하는 E.G.O 기프트가 던전 진행 중에 더욱 자주 등장합니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P7_D3].content ; dataList[id=TutoMD06_P7_D3].content ; dataList[id=TutoMD07_P7_D3].content ; dataList[id=TutoMD08_P7_D3].content
   EN: Through your Mirror Dungeon run, E.G.O Gifts in the category you selected here will appear more frequently.
   PL: E.G.O Gift odpowiadające wybranemu na tym etapie słowu kluczowemu będą pojawiać się częściej podczas wyprawy.

14. [AI · content] 시작 E.G.O 기프트 선택
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P7_T1].content ; dataList[id=TutoMD06_P7_T1].content ; dataList[id=TutoMD07_P7_T1].content ; dataList[id=TutoMD08_P7_T1].content ; dataList[id=tutorial_mirrordungeon04_page_05_title_01].content
   EN: Starting E.G.O Gift Choice
   PL: Wybór początkowego E.G.O Gift

15. [AI · content] 각각의 테마팩 우상단 버튼을 통해 해당 팩에서 등장할 수 있는 보스와 전투 보상으로 얻을 수 있는 E.G.O 기프트를 확인할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P8_D2].content ; dataList[id=TutoMD06_P8_D2].content ; dataList[id=TutoMD07_P9_D2].content ; dataList[id=TutoMD08_P9_D2].content
   EN: You can view the available Bosses and E.G.O Gifts(obtainable as Encounter rewards) from the Theme Pack by pressing this button in the top right corner of each Theme Pack.
   PL: Przycisk w prawym górnym rogu każdego Pakietu Tematycznego pozwala sprawdzić możliwych bossów oraz E.G.O Gift dostępne jako nagrody za walki.

16. [AI · content] 테마팩 하단에는 해당 테마팩의 보스 클리어 시 제시되는 E.G.O 기프트의 목록이 표시됩니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P8_D3].content
   EN: At the bottom of the Theme Packs, you can view the list of E.G.O Gifts that you can choose from after defeating the boss of this Theme Pack.
   PL: U dołu Pakietu Tematycznego widnieje lista E.G.O Gift proponowanych po pokonaniu bossa tego pakietu.

17. [AI · content] Hard 난이도 테마팩에서는 보스 클리어 시 제시되는 E.G.O 기프트의 목록이 3개에서 4개로 증가하며, 어떤 E.G.O 기프트는 Hard 난이도에서만 얻을 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P8_D6].content
   EN: In Hard Theme Packs, you will be able to choose 4 instead of 3 E.G.O Gifts upon clearing the Floor Boss. Also, some E.G.O Gifts are exclusive to Hard difficulty.
   PL: W Pakietach Tematycznych Hard po pokonaniu bossa piętra pula proponowanych E.G.O Gift rośnie z 3 do 4, a niektóre E.G.O Gift dostępne są wyłącznie na poziomie Hard.

18. [AI · content] 또한 Hard 난이도에서는 E.G.O 기프트와 고난을 2개씩 선택해야 하며, 특별한 상점이 등장할 수도 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD05_P8_D7].content
   EN: Also, you must select 2 E.G.O Gifts and 2 Mounting Trials in Hard difficulty, and there's a chance for a Super Shop to spawn.
   PL: Ponadto na poziomie Hard musisz wybrać po 2 E.G.O Gift i 2 Próby, a po drodze może pojawić się Wzmocniony Sklep.

19. [AI · content] 코스트를 소모하여 E.G.O 기프트를 구입하거나 수감자 회복과 부활, 편성 교체, 인격 스킬 교체를 진행할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD06_P12_D2].content ; dataList[id=TutoMD07_P13_D2].content ; dataList[id=TutoMD08_P13_D2].content
   EN: At Shops, you can spend your 'Cost' to purchase E.G.O Gifts, heal or revive Sinners, deploy/swap out additional Identities, or replace Identity Skills.
   PL: W Sklepie wydasz Koszt na zakup E.G.O Gift, leczenie i wskrzeszanie Grzeszników, zmianę składu lub wymianę umiejętności Tożsamości.

20. [AI · content] 소원 빌기는 새롭게 등장한 기능으로, 이를 사용하면 별빛을 추가로 소모하여 E.G.O 기프트 합성 확률을 증가시킬 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD06_P13_D1].content
   EN: Wishmaking is a new option; spend additional Starlight to improve the E.G.O Gift Fusion success rate.
   PL: Życzenie Gwiazd to nowa funkcja pozwalająca wydać dodatkowy Gwiezdny Blask, aby zwiększyć szansę powodzenia Syntezy E.G.O Gift.

21. [AI · content] 전투 보상 카드를 통해 코스트, 별빛, E.G.O 기프트, E.G.O 자원을 획득할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD06_P14_D2].content ; dataList[id=TutoMD07_P16_D2].content ; dataList[id=TutoMD08_P16_D2].content
   EN: You can obtain various resources such as Cost, Starlight, E.G.O Gifts, or E.G.O Resources from the Encounter Reward Cards.
   PL: Z Kart Nagród za Walkę zdobędziesz Koszt, Gwiezdny Blask, E.G.O Gift lub zasoby E.G.O.

22. [AI · content] E.G.O 기프트 관측은 별빛을 소모하여 리스트에 있는 E.G.O 기프트를 추가로 획득하는 신규 기능입니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD06_P21_D1].content
   EN: Use E.G.O Gift Search to select and obtain an E.G.O Gift from the list.
   PL: Obserwacja E.G.O Gift to nowa funkcja pozwalająca za Gwiezdny Blask dobrać dodatkowy E.G.O Gift z listy.

23. [AI · content] E.G.O 기프트 관측 기능은 토글 방식으로 ON/OFF를 할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD06_P21_D2].content ; dataList[id=TutoMD07_P8_D2].content
   EN: You can toggle ON/OFF the E.G.O Gift Search function
   PL: Funkcję Obserwacji E.G.O Gift możesz przełączać (WŁ./WYŁ.).

24. [AI · content] 보유 중인 E.G.O 기프트는 선택하지 못하며, 선택한 E.G.O 기프트의 수에 따라 지불해야 하는 가격이 증가합니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD06_P21_D3].content ; dataList[id=TutoMD07_P8_D3].content ; dataList[id=TutoMD08_P8_D3].content
   EN: You cannot select an E.G.O Gift you already own, and the cost of selecting E.G.O Gifts grows more expensive the more E.G.O Gifts you select.
   PL: Nie możesz wybrać posiadanego już E.G.O Gift, a wraz z liczbą wybranych E.G.O Gift rośnie koszt do zapłaty.

25. [AI · content] E.G.O 기프트 관측
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD06_P21_T1].content ; dataList[id=TutoMD07_P8_T1].content ; dataList[id=TutoMD08_P8_T1].content
   EN: E.G.O Gift Search
   PL: Obserwacja E.G.O Gift

26. [AI · content] 거울 던전에 등장하는 E.G.O 기프트를 확인할 수 있습니다.\n거울 던전 진행 중에 획득한 E.G.O 기프트의 기록이 수집됩니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD06_P3_D3].content ; dataList[id=TutoMD07_P3_D3].content ; dataList[id=TutoMD08_P3_D3].content
   EN: You can view the list of E.G.O Gifts that appear in the Mirror Dungeon.\nObtaining an E.G.O Gift in the Mirror Dungeon will add an entry to your E.G.O Gift Compendium.
   PL: Tutaj przejrzysz E.G.O Gift występujące w Lochach Lustra.\nZdobycie E.G.O Gift podczas wyprawy dodaje jego wpis do Kompendium.

27. [AI · content] 테마팩 하단에는 해당 테마팩의 보스 클리어 시 선택 가능한 E.G.O 기프트의 목록이 표시됩니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD06_P8_D3].content ; dataList[id=TutoMD07_P9_D3].content ; dataList[id=TutoMD08_P9_D3].content
   EN: At the bottom of the Theme Packs, you can view the list of E.G.O Gifts that you can choose from after defeating the boss of this Theme Pack.
   PL: U dołu Pakietu Tematycznego widnieje lista E.G.O Gift możliwych do wyboru po pokonaniu bossa tego pakietu.

28. [AI · content] Hard 난이도 테마팩에서는 보스 클리어 시 제시되는 E.G.O 기프트의 목록이 3개에서 4개로 증가합니다. 또한 해당 목록에 있는 E.G.O 기프트를 2개 고를 수 있는 대신, 추가되는 고난도 2개가 선택됩니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD06_P8_D6].content ; dataList[id=TutoMD07_P9_D6].content ; dataList[id=TutoMD08_P9_D6].content
   EN: In Hard Theme Packs, you will be able to choose 4 instead of 3 E.G.O Gifts upon clearing the Floor Boss. Also, while you can pick two E.G.O Gifts from the said pool, you will also be selecting two Mounting Trials.
   PL: W Pakietach Tematycznych Hard po pokonaniu bossa piętra lista proponowanych E.G.O Gift rośnie z 3 do 4. Możesz wybrać z niej 2 E.G.O Gift, lecz nałożone zostaną także 2 Próby.

29. [AI · content] Hard 난이도에서는 특별한 상점이 등장할 수 있으며, 특정 E.G.O 기프트는 Hard 난이도에서만 획득할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD06_P8_D7].content ; dataList[id=TutoMD07_P9_D7].content ; dataList[id=TutoMD08_P9_D7].content
   EN: In Hard Difficulty, you might come across certain special Shops.\nAlso, certain E.G.O Gifts are exclusive to the Hard Difficulty.
   PL: Na poziomie Hard może pojawić się Wzmocniony Sklep,\na niektóre E.G.O Gift dostępne są wyłącznie na poziomie Hard.

30. [AI · content] 특정 조합식이 필요한 기프트의 조합식을 확인할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD07_P14_D1].content ; dataList[id=TutoMD08_P14_D1].content
   EN: Some E.G.O Gifts require specific recipes to fuse. View them here.
   PL: Sprawdzisz tu receptury E.G.O Gift wymagających określonych składników.

31. [AI · content] 소원 빌기는 별빛을 추가로 소모하여 E.G.O 기프트 합성 확률을 증가시킬 수 있는 기능입니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD07_P15_D1].content ; dataList[id=TutoMD08_P15_D1].content
   EN: By using the Wishmaking function, you can spend additional Starlight to improve the E.G.O Gift Fusion success rate.
   PL: Życzenie Gwiazd pozwala wydać dodatkowy Gwiezdny Blask, aby zwiększyć szansę powodzenia Syntezy E.G.O Gift.

32. [AI · content] E.G.O 기프트 관측은 별빛을 소모하여 리스트에 있는 E.G.O 기프트를 추가로 획득하는 기능입니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD07_P8_D1].content ; dataList[id=TutoMD08_P8_D1].content
   EN: Use E.G.O Gift Search to select and obtain an E.G.O Gift from the list.
   PL: Obserwacja E.G.O Gift pozwala wydać Gwiezdny Blask, aby dobrać dodatkowy E.G.O Gift z listy.

33. [AI · content] E.G.O 기프트 관측 기능은 토글 방식으로 ON/OFF를 할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=TutoMD08_P8_D2].content
   EN: You can toggle ON/OFF the E.G.O Gift Search function,
   PL: Funkcję Obserwacji E.G.O Gift możesz przełączać (WŁ./WYŁ.).

34. [AI · content] 거울 던전에 등장하는 E.G.O 기프트를 확인할 수 있습니다. 거울 던전 진행 중에 획득한 E.G.O 기프트의 기록이 추가됩니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_03_desc_04].content
   EN: You can view the list of E.G.O Gifts that appear in the Mirror Dungeon. Obtaining an E.G.O Gift in the Mirror Dungeon will add an entry to your E.G.O Gift Compendium.
   PL: Tutaj przejrzysz E.G.O Gift występujące w Lochach Lustra. Zdobycie E.G.O Gift podczas wyprawy dodaje jego wpis do Kompendium.

35. [AI · content] 시작 버프를 많이 활성화할수록 진행 과정에서 도움이 되는 E.G.O 기프트를 획득할 기회가 많아집니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_04_desc_01].content
   EN: You can increase your chances of obtaining helpful E.G.O Gifts during your Mirror Dungeon run by activating more Starter Buffs.
   PL: Im więcej wzmocnień startowych aktywujesz, tym większa szansa na zdobycie pomocnych E.G.O Gift w trakcie wyprawy.

36. [AI · content] 거울 던전 입장 시, E.G.O 기프트의 키워드별 항목이 제시됩니다. 처음에는 무작위만 표시되지만 시작 버프를 통해 키워드별 항목을 추가로 개방할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_05_desc_01].content
   EN: When you enter a Mirror Dungeon, you’ll be offered a selection of Keyword-based categories of E.G.O Gifts. At first, you will only have access to the Random category. However, you can unlock more Keyword categories as you activate more Starter Buffs.
   PL: Przy wejściu do Lochów Lustra prezentowane są kategorie E.G.O Gift według słów kluczowych. Początkowo dostępna jest tylko kategoria losowa, lecz kolejne odblokujesz poprzez wzmocnienia startowe.

37. [AI · content] 직전 클리어 시 선택하지 않은 E.G.O 기프트 항목을 선택하여 거울 던전을 클리어한다면 별빛을 추가로 획득할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_05_desc_03].content
   EN: You can obtain extra Starlight by choosing an E.G.O Gift category that you did not use in your immediately preceding run.
   PL: Ukończenie Lochów Lustra z kategorią E.G.O Gift niewybraną w bezpośrednio poprzedzającej wyprawie zapewnia dodatkowy Gwiezdny Blask.

38. [AI · content] 각각의 층 테마팩 우상단 버튼을 통해 해당 팩에서 등장할 수 있는 보스와 E.G.O 기프트를 확인할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_09_desc_02].content
   EN: You can view the available Bosses and E.G.O Gifts from the Theme Pack by pressing this button in the top right corner of each Theme Pack.
   PL: Przycisk w prawym górnym rogu każdego Pakietu Tematycznego pozwala sprawdzić możliwych bossów oraz E.G.O Gift z tego pakietu.

39. [AI · content] 층 테마팩 하단에는 해당 층 테마의 보스 클리어 시 제시되는 E.G.O 기프트의 목록이 표시됩니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_09_desc_03].content
   EN: At the bottom of the Floor Theme Packs, you can view the E.G.O Gifts that you can choose from after defeating the boss of the Floor Theme.
   PL: U dołu Pakietu Tematycznego widnieje lista E.G.O Gift do wyboru po pokonaniu bossa danego piętra.

40. [AI · content] 층 테마마다 각각 적, E.G.O 기프트, 선택지의 등장 범위가 정해져 있기 때문에, 현재 편성으로 상대하기 유리한 적들이나 편성에 도움이 되는 E.G.O 기프트가 존재하는 층 테마팩을 선택하는 것이 효율적입니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_09_desc_04].content
   EN: Because each Floor Theme has a set range of E.G.O Gifts and Choices, it would be most effective to choose the Floor Theme Pack that has enemies that are weak to your current Team composition, or Floor Theme Packs with E.G.O Gifts that you need.
   PL: Każdy motyw piętra ma określoną pulę wrogów, E.G.O Gift oraz wydarzeń — najkorzystniej wybierać Pakiety Tematyczne z przeciwnikami podatnymi na twój obecny skład lub zawierające potrzebne drużynie E.G.O Gift.

41. [AI · content] 코스트를 소모하여 E.G.O 기프트를 구입하거나 아군 회복, 추가 편성, 제시된 인격 강화를 진행할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_12_desc_01].content
   EN: At Shops, you can spend your 'Cost' to purchase E.G.O Gifts, heal allies, deploy/swap out additional Identities or power up selected Identities.
   PL: W Sklepie możesz wydawać Koszt, aby kupować E.G.O Gift, leczyć sojuszników, dobierać skład lub wzmacniać wskazane Tożsamości.

42. [AI · content] 사용하지 않는 E.G.O 기프트를 상점에서 판매하여 코스트를 획득할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_12_desc_02].content
   EN: At Shops, you can sell E.G.O Gifts you don't use to obtain 'Cost'.
   PL: W Sklepie możesz sprzedawać nieużywane E.G.O Gift, aby zyskać Koszt.

43. [AI · content] 코스트를 소모하여 아군 회복, 추가 편성, E.G.O 기프트 강화를 진행할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_13_desc_01].content
   EN: At Rest Stops, you can spend your 'Cost' to heal allies, deploy/swap out additional Identities or enhance E.G.O Gifts.
   PL: Na Przystanku Odpoczynku możesz wydać Koszt na leczenie sojuszników, dobór składu oraz ulepszanie E.G.O Gift.

44. [AI · content] E.G.O 기프트를 합성하여 다른 E.G.O 기프트를 노려볼 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_13_desc_02].content
   EN: You can Fuse E.G.O Gifts to obtain different E.G.O Gifts.
   PL: Możesz też syntezować E.G.O Gift, aby spróbować zdobyć inny E.G.O Gift.

45. [AI · content] 전투 보상 카드를 통해 코스트, 별빛, E.G.O 기프트 또는 E.G.O 자원을 획득할 수 있습니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_14_desc_02].content
   EN: You can obtain various resources such as Cost, Starlight, E.G.O Gifts, or E.G.O Resources from the Encounter Reward Cards.
   PL: Z Kart Nagród za Walkę zdobędziesz Koszt, Gwiezdny Blask, E.G.O Gift lub zasoby E.G.O.

46. [AI · content] 층을 클리어할 경우, E.G.O 기프트와 함께 연결된 무작위 적 버프를 획득하게 됩니다.
   źródło: TutorialMirrorDungeon.json :: dataList[id=tutorial_mirrordungeon04_page_15_desc_01].content
   EN: Upon clearing a floor, you will obtain random enemy buffs tied to each E.G.O Gifts.
   PL: Po ukończeniu piętra wraz z E.G.O Gift nakładane jest powiązane z nim losowe wzmocnienie wrogów.
