# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `TutorialMainUIText` · elementów: 30

1. [AI · content] 스킬 아이콘 하단에는 공격 유형이 표시됩니다. 공격 유형은 각각 참격, 관통, 타격으로 구분합니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_03_identityinfo_page_08_desc_01].content ; dataList[id=tutorial_mainui_04_egoinfo_page_08_desc_01].content
   EN: On the bottom of a Skill Icon is its Attack Type. These are the following Attack Types: Slash, Pierce, and Blunt.
   PL: U dołu ikony umiejętności widnieje jej typ ataku: Cięcie, Przebicie lub Uderzenie.

2. [AI · content] 던전을 진행하며 E.G.O 기프트를 획득합니다. E.G.O 기프트는 획득한 던전 안에서만 적용되는 강력한 효과를 주는 아이템입니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_09_stagedungeon_page_04_desc_01].content ; dataList[id=tutorial_mainui_10_mirrordungeon_page_08_desc_01].content
   EN: As you explore the dungeon, you may acquire E.G.O Gifts; these items offer powerful effects that last until the end of the exploration.
   PL: W trakcie eksploracji lochu zdobywasz E.G.O Gift — przedmioty zapewniające potężne efekty obowiązujące wyłącznie wewnątrz danego lochu.

3. [AI · content] E.G.O 기프트
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_09_stagedungeon_page_04_title_01].content ; dataList[id=tutorial_mainui_10_mirrordungeon_page_08_title_01].content ; dataList[id=tutorial_mainui_19_mirrordungeon_title_14].content ; dataList[id=tutorial_mirrordungeon03_page_10_title_01].content
   EN: E.G.O Gifts
   PL: E.G.O Gift

4. [AI · content] 거울 던전에 등장하는 E.G.O 기프트를 확인할 수 있습니다. 일부 E.G.O 기프트는 특별한 해금 조건이 필요합니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_10_mirrordungeon_page_02_desc_01].content
   EN: You can check the list of E.G.O Gifts that appear in the Mirror Dungeon. Certain E.G.O Gifts need to be unlocked by fulfilling specific conditions.
   PL: Sprawdzisz tu E.G.O Gift pojawiające się w Lochach Lustra. Niektóre z nich wymagają spełnienia specjalnych warunków odblokowania.

5. [AI · content] E.G.O 기프트 목록
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_10_mirrordungeon_page_02_title_01].content
   EN: E.G.O Gift Compendium
   PL: Kompendium E.G.O Gift

6. [AI · content] 거울 던전 입장 시, E.G.O 기프트가 무작위로 제시됩니다. 이 중 하나를 선택하여 거울 던전을 진행하는 동안 특별한 효과를 누릴 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_10_mirrordungeon_page_03_desc_01].content ; dataList[id=tutorial_mainui_19_mirrordungeon_desc_05].content
   EN: When you enter a Mirror Dungeon, you’ll be offered a random selection of E.G.O Gifts to help the exploration. Choose one to take with you.
   PL: Przy wejściu do Lochu Lustra losowane są początkowe E.G.O Gift — wybierz jeden, by korzystać z jego efektu przez całą wyprawę.

7. [AI · content] 최초 E.G.O 기프트 선택
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_10_mirrordungeon_page_03_title_01].content ; dataList[id=tutorial_mainui_19_mirrordungeon_title_05].content
   EN: Starting E.G.O Gift
   PL: Wybór początkowego E.G.O Gift

8. [AI · content] 거울 던전 E.G.O 기프트 중 일부가 헬스 치킨 던전에서 등장합니다.\n이 E.G.O 기프트들은 이벤트 인격과 E.G.O를 효과적으로 활용할 수 있도록 돕습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_18_hells_chicken_08_desc_01].content
   EN: Several E.G.O Gifts from the Mirror Dungeon will appear in the Hell’s Chicken Dungeon.\nThese E.G.O Gifts will assist event Identities and E.G.O to shine in their respective specialties.
   PL: W lochach Hell’s Chicken pojawia się wybrana pula E.G.O Gift z Lochów Lustra.\nWspierają one mocne strony Tożsamości i E.G.O powiązanych z wydarzeniem.

9. [AI · content] E.G.O 기프트 선택
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_18_hells_chicken_08_title_01].content
   EN: Selecting E.G.O Gifts
   PL: Wybór E.G.O Gift

10. [AI · content] 헬스 치킨 던전에서만 만날 수 있는 특별한 이벤트와 E.G.O 기프트가 있습니다.\n헬스 치킨 던전 전용 이벤트는 방 아래에 별도의 아이콘이 표시되므로 쉽게 구분할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_18_hells_chicken_11_desc_01].content
   EN: There are special encounters and E.G.O Gifts unique to the Hell’s Chicken dungeons.\nThese specialties are marked with a unique icon below the node in the dungeon for easier identification.
   PL: W lochach Hell’s Chicken występują unikalne wydarzenia oraz E.G.O Gift.\nWęzły z wydarzeniami specjalnymi mają osobną ikonę pod komnatą, dzięki czemu łatwo je rozpoznać.

11. [AI · content] 거울 던전에 등장하는 E.G.O 기프트를 확인할 수 있습니다.\n기록집에서 「획득 정보 없음」으로 표시되는 E.G.O 기프트는 거울 던전을 진행하며 획득하였을 때, 기록집에 표시됩니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_19_mirrordungeon_desc_04].content
   EN: You can check the list of E.G.O Gifts that appear in Mirror Dungeons.\nThe ones you haven't obtained yet in Mirror Dungeon expeditions will be marked with "No Data".
   PL: Sprawdzisz tu E.G.O Gift pojawiające się w Lochach Lustra.\nPozycje oznaczone jako „Brak danych” zostaną odsłonięte po pierwszym zdobyciu ich podczas wyprawy.

12. [AI · content] 현재 보유하고 있는 E.G.O 기프트의 목록을 확인할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_19_mirrordungeon_desc_07].content
   EN: You can view the E.G.O Gifts you currently have.
   PL: Wyświetla listę aktualnie posiadanych E.G.O Gift.

13. [AI · content] 현재 보유하고 있는 코스트 수량을 확인할 수 있습니다.\n코스트는 상점에서 E.G.O 기프트를 구입하거나 상점, 쉼터에서 인격 또는 E.G.O를 새롭게 편성할 때 사용됩니다.\n일반 난이도에서는 시작 시 코스트를 제공하지 않으나, 최초 편성하는 과정에서 코스트를 소모하지 않습니다.\n어려움 난이도에서는 시작 시 코스트를 일정량만큼 제공하지만 최초 편성하는 과정에서도 코스트를 소모하게 됩니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_19_mirrordungeon_desc_09].content
   EN: You can view the Cost in your possession here.\nCost is used when purchasing E.G.O Gifts from the shop, or when acquiring new Identities or E.G.O to have on your team at the shop or the rest stop.\nOn Normal difficulty, you are not given any starting Cost, but the initial team setup doesn't require any Cost.\nOn Hard difficulty, you're given a set amount of Cost to build your initial team with.
   PL: Pokazuje aktualnie posiadany Koszt.\nKoszt służy do kupowania E.G.O Gift w Sklepie oraz dobierania nowych Tożsamości i E.G.O w Sklepach i Przystankach Odpoczynku.\nNa poziomie Normalnym zaczynasz bez Kosztu, lecz wybór początkowego składu jest bezpłatny.\nNa poziomie Trudnym otrzymujesz określoną pulę początkowego Kosztu, z której opłacasz również początkowy skład.

14. [AI · content] 던전을 진행하며 E.G.O 기프트를 획득합니다.\nE.G.O 기프트는 획득한 던전 안에서만 적용되는 강력한 효과를 주는 아이템입니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_19_mirrordungeon_desc_14].content
   EN: As you explore the dungeon, you may acquire E.G.O Gifts.\nThese items offer powerful effects that last until the end of the exploration.
   PL: Podczas wyprawy zdobywasz E.G.O Gift.\nTo przedmioty zapewniające potężne efekty obowiązujące wyłącznie do końca bieżącego lochu.

15. [AI · content] 거울 던전 내 상점에서는 전투를 진행하며 획득한 코스트를 소모하여 E.G.O 기프트를 구입하거나 아군 회복, 인격과 E.G.O 추가 편성, 제시된 인격을 강화시킬 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_19_mirrordungeon_desc_18].content
   EN: At Shops, you can purchase E.G.O Gifts, heal allies, recruit Identities or E.G.O, or power up selected allies using the Cost you earned from combat encounters.
   PL: W Sklepie wydasz Koszt zdobyty w walkach na zakup E.G.O Gift, leczenie sojuszników, dobranie Tożsamości i E.G.O lub wzmocnienie wskazanych Tożsamości.

16. [AI · content] E.G.O 기프트 기록집
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_19_mirrordungeon_title_04].content ; dataList[id=tutorial_mirrordungeon03_page_03_title_03].content
   EN: E.G.O Gift Compendium
   PL: Kompendium E.G.O Gift

17. [AI · content] 보유 E.G.O 기프트 목록
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_19_mirrordungeon_title_07].content
   EN: E.G.O Gifts Owned
   PL: Posiadane E.G.O Gift

18. [AI · content] 거울 던전에 등장하는 E.G.O 기프트를 확인할 수 있습니다. 거울 던전을 진행하며 E.G.O 기프트를 획득하면 기록집에 해당 E.G.O 기프트의 기록이 추가됩니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_03_desc_03].content
   EN: You can view the list of E.G.O Gifts that appear in the Mirror Dungeon. Obtaining an E.G.O Gift in the Mirror Dungeon will add an entry to your E.G.O Gift Compendium.
   PL: Tutaj przejrzysz E.G.O Gift występujące w Lochach Lustra. Zdobycie E.G.O Gift podczas wyprawy dodaje jego wpis do Kompendium.

19. [AI · content] 호수의 거울에서는 시작 버프를 많이 활성화할수록, 진행 과정에서 좋은 등급의 E.G.O 기프트를 획득할 기회가 많아집니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_04_desc_01].content
   EN: In Mirror of the Lake, you can increase your chances of obtaining higher Tier E.G.O Gifts during your Mirror Dungeon run by activating more Starter Buffs.
   PL: W Lustrze Jeziora im więcej wzmocnień startowych aktywujesz, tym większa szansa na zdobycie E.G.O Gift wyższej rangi w trakcie wyprawy.

20. [AI · content] 거울 던전 입장 시, 총 8개의 E.G.O 기프트 카테고리가 제시됩니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_05_desc_01].content
   EN: Upon Mirror Dungeon entry, you will be given 8 E.G.O Gift categories to choose from.
   PL: Przy wejściu do Lochów Lustra prezentowanych jest łącznie 8 kategorii E.G.O Gift.

21. [AI · content] 선택한 카테고리 내에 있는 E.G.O 기프트를 선택 가능한 수만큼 획득할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_05_desc_02].content
   EN: You can choose as many E.G.O Gifts as it is available to you from the same category.
   PL: Z wybranej kategorii możesz odebrać tyle E.G.O Gift, na ile pozwala twój limit wyboru.

22. [AI · content] 거울 던전 전투를 진행하는 과정에서 E.G.O 기프트의 특별한 효과를 통해 도움을 받을 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_05_desc_03].content
   EN: E.G.O Gifts provide special effects in the Mirror Dungeon to assist you in your journey.
   PL: Specjalne efekty E.G.O Gift wspomogą twoją drużynę podczas walk w Lochach Lustra.

23. [AI · content] 만약 이전 클리어 시 선택하지 않은 E.G.O 기프트 카테고리를 선택하여 거울 던전을 클리어한다면 별빛을 추가로 획득할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_05_desc_04].content
   EN: You can obtain extra Starlight by choosing an E.G.O Gift category that you did not use in your immediately preceding run.
   PL: Ukończenie Lochów Lustra z kategorią E.G.O Gift niewybraną w poprzedniej wyprawie zapewnia dodatkowy Gwiezdny Blask.

24. [AI · content] 최초 E.G.O 기프트 선택
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_05_title_01].content
   EN: Starting E.G.O Gift Choice
   PL: Wybór początkowego E.G.O Gift

25. [AI · content] 획득한 E.G.O 기프트가 표시됩니다. E.G.O 기프트는 던전 안에서 적용되는 강력한 효과를 주는 아이템입니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_10_desc_01].content
   EN: Acquired E.G.O Gifts are displayed here. E.G.O Gifts are items that offer powerful effects that last until the end of the Dungeon.
   PL: Tutaj widnieją zdobyte E.G.O Gift — przedmioty zapewniające potężne efekty działające wewnątrz lochu.

26. [AI · content] 코스트를 소모하여 E.G.O 기프트를 구입하거나 아군 회복, 추가 편성, 제시된 인격 강화를 진행할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_11_desc_01].content
   EN: At Shops, you can spend your 'Cost' to purchase E.G.O Gifts, heal allies, deploy/swap out additional Identities or power up selected Identities.
   PL: W Sklepie możesz wydawać Koszt, aby kupować E.G.O Gift, leczyć sojuszników, dobierać skład lub wzmacniać wskazane Tożsamości.

27. [AI · content] 사용하지 않는 E.G.O 기프트를 상점에서 판매하여 코스트를 획득할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_11_desc_02].content
   EN: At Shops, you can sell E.G.O Gifts you don't use to obtain 'Cost'.
   PL: W Sklepie możesz sprzedawać nieużywane E.G.O Gift, aby zyskać Koszt.

28. [AI · content] 코스트를 소모하여 아군 회복, 추가 편성, E.G.O 기프트 강화를 진행할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_12_desc_01].content
   EN: At Rest Stops, you can spend your 'Cost' to heal allies, deploy/swap out additional Identities or enhance E.G.O Gifts.
   PL: Na Przystanku Odpoczynku możesz wydać Koszt na leczenie sojuszników, dobór składu oraz ulepszanie E.G.O Gift.

29. [AI · content] E.G.O 기프트를 합성하여 다른 E.G.O 기프트를 노려볼 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_12_desc_02].content
   EN: You can Fuse E.G.O Gifts to obtain different E.G.O Gifts.
   PL: Możesz też syntezować E.G.O Gift, aby spróbować zdobyć inny E.G.O Gift.

30. [AI · content] 층을 클리어할 경우, E.G.O 기프트와 함께 연결된 무작위 적 버프를 획득하게 됩니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mirrordungeon03_page_13_desc_01].content
   EN: Upon clearing a floor, you will obtain random enemy buffs tied to each E.G.O Gifts.
   PL: Po ukończeniu piętra wraz z E.G.O Gift nakładane jest powiązane z nim losowe wzmocnienie wrogów.
