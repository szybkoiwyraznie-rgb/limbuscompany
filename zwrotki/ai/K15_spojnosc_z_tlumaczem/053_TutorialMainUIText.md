# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `TutorialMainUIText` · elementów: 26

1. [AI · content] 전투에서 승리할 경우, 낮은 확률로 [한 서린 검집]을 획득할 수 있습니다. 획득한 [한 서린 검집]은 [피에 절은 검집] 20개로 자동 전환됩니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent5502_P7_D1].content
   EN: Rarely, you may obtain [Resentful Scabbard] from clearing Encounters.\n\n[Resentful Scabbard] is automatically converted to 20 [Bloodied Scabbard] upon acquisition.
   PL: Po zwycięstwie w walce masz niewielką szansę na zdobycie [Przepełnionej Żalem Pochwy].\nZdobyta [Pochwa przesiąknięta żalem] zamienia się automatycznie na 20 [Zakrwawionych Pochew].

2. [AI · content] 유리창이나 운전석에 있는 이벤트 배너를 통해 [워프특급 살인사건 BokGak 이벤트 창]으로 입장할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent6512_P1_D1].content
   EN: Select the Event banner from either the Window or the Drive menu to enter the [Murder on the WARP Express BokGak Event] menu.
   PL: Wybierz baner wydarzenia w Oknie lub Jeździe, aby przejść do [okna wydarzenia Morderstwo w Warp Expressie BokGak].

3. [AI · content] 워프특급 살인사건 BokGak 이벤트 기간이 표시됩니다. 이벤트 기간 동안 워프특급 살인사건 스테이지, 거울 던전을 클리어하거나 주요 이야기 스테이지를 이벤트 시작 후 처음으로 클리어할 경우, [일반 승객 복구팩]를 획득할 수 있습니다.\n※ 단, 채광과 거울굴절철도에서는 [일반 승객 복구팩]를 획득할 수 없습니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent6512_P2_D1].content
   EN: The duration of the Murder on the WARP Express BokGak event is shown here.\n\nDuring the event, you can earn [Civilian Recov. Pack] by clearing Event Stages. You can also earn [Civilian Recov. Pack] by clearing the Mirror Dungeons or clearing Main Story Stages for the first time.\n\n※ However, [Civilian Recov. Pack] cannot be obtained in Luxcavations and Refraction Railways.
   PL: Tutaj widnieje czas trwania wydarzenia Morderstwo w Warp Expressie BokGak. W trakcie wydarzenia ukończenie etapów wydarzenia, Lochów Lustra lub pierwsze od startu wydarzenia ukończenie etapów Głównej Opowieści zapewnia [Pakiety Rekonstrukcyjne Pasażera].\n※ [Pakietów Rekonstrukcyjnych Pasażera] nie można zdobyć w Lochach Wydobywczych ani w Lustrzanej Kolei Refrakcyjnej.

4. [AI · content] 워프특급 살인사건 BokGak 이벤트는 스토리 스테이지를 포함하여 총 15개의 스테이지로 구성됩니다. 이벤트 전투에서는 클리어 보상과 별개로 초회 보상으로 [일반 승객 복구팩]를 획득할 수 있습니다 (전투당 최초 1회 한정).
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent6512_P3_D1].content
   EN: Murder on the WARP Express BokGak Event consists of 15 stages, including story stages.\n\nSaid stages also offer batches of [Civilian Recov. Pack] as a First-time Clear bonus in addition to clear rewards. (only for first-time clears of each Stage)
   PL: Wydarzenie Morderstwo w Warp Expressie BokGak obejmuje łącznie 15 etapów wraz z fabularnymi.\nWalki wydarzenia zapewniają dodatkowo [Pakiety Rekonstrukcyjne Pasażera] za pierwsze ukończenie każdego etapu (1 raz na walkę).

5. [AI · content] 이벤트 기간 동안 워프특급 살인사건 Hard 난이도를 진행할 수 있습니다. 주요 이야기 7-36 클리어 시 이벤트 스테이지 Hard 난이도가 개방됩니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent6512_P8_D1].content
   EN: Murder on the WARP Express Hard Difficulty will be unlocked during the Event period. The Hard Difficulty is unlocked upon clearing the Main Story Stage 7-36.
   PL: W trakcie wydarzenia dostępny jest poziom Hard Morderstwa w Warp Expressie. Odblokowuje się on po ukończeniu etapu 7-36 Głównej Opowieści.

6. [AI · content] 이벤트가 종료된 이후에도 운전석 - [외전]과 상영관 - [그 밖의 이야기]를 통해 워프특급 살인사건 전투를 다시 즐기거나 스토리를 감상할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent6512_P9_D1].content
   EN: Even after the event fully ends, you will be able to experience the Murder on the WARP Express combat Encounters and view its story at any time at the Driverside - [Deviazione] and Theater - [Detour Tales].
   PL: Nawet po zakończeniu wydarzenia walki oraz fabułę Morderstwa w Warp Expressie możesz w każdej chwili odtworzyć w menu Jazda — [Deviazione] oraz Teatr — [Opowieści Poboczne].

7. [AI · content] 워프특급 살인사건 BokGak
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent6512_Title].content
   EN: Murder on the WARP Express BokGak
   PL: Morderstwo w Warp Expressie BokGak

8. [AI · content] 전투에서 승리할 경우, 낮은 확률로 [빛나는 시테러 표본]를 획득할 수 있습니다. 획득한 [빛나는 시테러 표본]는 [시테러 표본] 20개로 자동 전환됩니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P11_D1].content
   EN: Rarely, you may obtain [Luminous Sea Terror Sample] from clearing Encounters. [Luminous Sea Terror Sample] is automatically converted to 20 [Sea Terror Sample] upon acquisition.
   PL: Po zwycięstwie w walce masz niewielką szansę na zdobycie [Lśniącej Próbki Morskiego Postrachu], która automatycznie zamienia się na 20 [Próbek Morskiego Postrachu].

9. [AI · content] 빛나는 시테러 표본
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P11_T1].content
   EN: Luminous Sea Terror Sample
   PL: Lśniąca Próbka Morskiego Postrachu

10. [AI · content] 선의의 순례 이벤트 기간이 표시됩니다. 이벤트 기간 동안 선의의 순례 스테이지, 거울 던전을 클리어하거나 주요 이야기 스테이지를 이벤트 시작 후 처음으로 클리어할 경우, [시테러 표본]을 획득할 수 있습니다.\n※ 단, 채광과 거울굴절철도에서는 [시테러 표본]을 획득할 수 없습니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P2_D1].content
   EN: The duration of the Pilgrimage of Compassion event is shown here.\n\nDuring the event, you can earn [Sea Terror Sample] by clearing Event Stages. You can also earn [Sea Terror Sample] by clearing the Mirror Dungeons or clearing Main Story Stages for the first time.\n\n※ However, [Sea Terror Sample] cannot be obtained in Luxcavations and Refraction Railways.
   PL: Tutaj widnieje czas trwania wydarzenia Pielgrzymka dobrej woli. W trakcie wydarzenia ukończenie etapów wydarzenia, Lochów Lustra lub pierwsze od startu wydarzenia ukończenie etapów Głównej Opowieści zapewnia [Próbki Morskiego Postrachu].\n※ [Próbek Morskiego Postrachu] nie można zdobyć w Lochach Wydobywczych ani w Lustrzanej Kolei Refrakcyjnej.

11. [AI · content] 선의의 순례 이벤트는 스토리 스테이지를 포함하여 총 14개의 스테이지로 구성됩니다. 이벤트 전투에서는 클리어 보상과 별개로 초회 보상으로 [시테러 표본]을 획득할 수 있습니다 (전투당 최초 1회 한정).
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P3_D1].content
   EN: Pilgrimage of Compassion Event consists of 14 stages, including story stages.\nSaid stages also offer batches of [Sea Terror Sample] as a first-time Clear bonus. (only for first-time clears of each Stage)
   PL: Wydarzenie Pielgrzymka dobrej woli obejmuje łącznie 14 etapów wraz z fabularnymi.\nWalki wydarzenia zapewniają dodatkowo [Próbki Morskiego Postrachu] za pierwsze ukończenie każdego etapu (1 raz na walkę).

12. [AI · content] 이벤트 기간 동안 이벤트 특화 대상 E.G.O를 편성하여 스테이지와 거울 던전을 클리어하면 [시테러 표본]의 획득량이 상승합니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P4_D1].content
   EN: Having E.G.O from the event on your team increases the amount of [Sea Terror Sample] earned from Stages and Mirror Dungeons.
   PL: Wystawienie premiowanych E.G.O wydarzenia zwiększa liczbę [Próbek Morskiego Postrachu] zdobywanych na etapach i w Lochach Lustra.

13. [AI · content] 획득한 [시테러 표본]를 소모하여 [보상 교환]에서 다양한 보상을 얻을 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P5_D1].content
   EN: You can redeem various rewards from the [Reward Exchange] based on the number of [Sea Terror Sample] you have.
   PL: Wydawaj zdobyte [Próbki Morskiego Postrachu] w [Wymianie nagród], aby odbierać rozmaite nagrody.

14. [AI · content] 전투에서 승리할 경우, 낮은 확률로 [한 서린 검집]을 획득할 수 있습니다.\n\n[한 서린 검집]은 획득 시, 피에 절은 검집 20개로 자동 변환됩니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_26_ycgd_08_desc_01].content
   EN: Rarely, you may obtain [Resentful Scabbard] from clearing Encounters.\n\n[Resentful Scabbard] is automatically converted to 20 [Bloodied Scabbard] upon acquisition.
   PL: Po zwycięstwie w walce masz niewielką szansę na zdobycie [Przepełnionej Żalem Pochwy].\n\nZdobyta [Pochwa przesiąknięta żalem] jest automatycznie zamieniana na 20 [Zakrwawionych Pochew].

15. [AI · content] [워프특급 살인사건 이벤트 페이지]는 주요 이야기의 0-4를 클리어한 경우 개방됩니다. 유리창이나 운전석에 있는 이벤트 배너를 통해 입장할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_29_mowe_01_desc_01].content
   EN: The [Murder on the WARP Express Event Page] opens after clearing Stage 0-4 of the Main Story. You may enter the event page via the banner on the Window or the Driverside.
   PL: [Strona wydarzenia Morderstwo w Warp Expressie] odblokowuje się po ukończeniu etapu 0-4 Głównej Opowieści. Wejdziesz na nią przez baner wydarzenia w Oknie lub Jeździe.

16. [AI · content] 워프특급 살인사건
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_29_mowe_01_title].content
   EN: Murder on the WARP Express
   PL: Morderstwo w Warp Expressie

17. [AI · content] 워프특급 살인사건 개방
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_29_mowe_01_title_01].content
   EN: Unlocking Murder on the WARP Express
   PL: Odblokowanie Morderstwa w Warp Expressie

18. [AI · content] 워프특급 살인사건 이벤트 기간이 표시됩니다. 이벤트 기간 동안 워프특급 살인사건 스테이지, 거울 던전을 클리어하거나 주요 이야기 스테이지를 이벤트 시작 후 처음으로 클리어할 경우, [일반 승객 복구팩]을 획득할 수 있습니다. ※ 단, 채광과 거울굴절철도에서는 [일반 승객 복구팩]을 획득할 수 없습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_29_mowe_02_desc_01].content
   EN: The duration of the Murder on the WARP Express event is shown here.\n\nDuring the event, you can earn [Civilian Recov. Pack] by clearing Event Stages. You can also earn [Civilian Recov. Pack] by clearing the Mirror Dungeons or clearing Main Story Stages for the first time.\n\n※ However, [Civilian Recov. Pack] cannot be obtained in Luxcavations and Refraction Railways.
   PL: Tutaj widnieje czas trwania wydarzenia Morderstwo w Warp Expressie. W trakcie wydarzenia ukończenie etapów wydarzenia, Lochów Lustra lub pierwsze od startu wydarzenia ukończenie etapów Głównej Opowieści zapewnia [Pakiety Rekonstrukcyjne Pasażera]. ※ [Pakietów Rekonstrukcyjnych Pasażera] nie można zdobyć w Lochach Wydobywczych ani w Lustrzanej Kolei Refrakcyjnej.

19. [AI · content] 워프특급 살인사건 스테이지는 스토리 스테이지를 포함하여 총 15개의 스테이지로 구성됩니다. 워프특급 살인사건 전투에서는 클리어 보상과 별개로 초회 보상으로 [일반 승객 복구팩]을 획득할 수 있습니다. (1회 한정)
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_29_mowe_03_desc_01].content
   EN: Murder on the WARP Express consists of 15 stages, including story stages.\nSaid stages also offer batches of [Civilian Recov. Pack] as a first-time EX Clear bonus.
   PL: Morderstwo w Warp Expressie obejmuje łącznie 15 etapów wraz z fabularnymi.\nWalki wydarzenia zapewniają dodatkowo [Pakiety Rekonstrukcyjne Pasażera] za pierwsze ukończenie (1 raz).

20. [AI · content] 워프특급 살인사건 스테이지에서는 주요 이야기의 스테이지보다 훨씬 많은 [일반 승객 복구팩]을 획득할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_29_mowe_03_desc_02].content
   EN: You can earn considerably more [Civilian Recov. Pack] from Murder on the WARP Express Stages compared to Main Story Stages.
   PL: Etapy Morderstwa w Warp Expressie zapewniają znacznie więcej [Pakietów Rekonstrukcyjnych Pasażera] niż etapy Głównej Opowieści.

21. [AI · content] 워프특급 살인사건 기간 동안 이벤트 인격, E.G.O 편성하여 스테이지를 클리어하면 [일반 승객 복구팩]의 획득량이 상승합니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_29_mowe_04_desc_01].content
   EN: Having Event Identities and E.G.O from the Murder on the WARP Express event on your team increases the amount of [Civilian Recov. Pack] earned from Stages and Dungeons.
   PL: Wystawienie w drużynie Tożsamości i E.G.O wydarzenia Morderstwo w Warp Expressie zwiększa liczbę zdobywanych [Pakietów Rekonstrukcyjnych Pasażera].

22. [AI · content] 워프특급 살인사건의 일부 전투는 연속 전투 방식으로 진행됩니다. 연속 전투에서는 아군이 죽더라도 정신력이 소모되지 않습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_29_mowe_07_desc_01].content
   EN: Certain Encounters in the Murder on the WARP Express event are Chain Battles. In Chain Battles, the Sinners will not lose their Sanity(SP) even if their allies are defeated.
   PL: Część walk Morderstwa w Warp Expressie to Walki Seryjne. W Walkach Seryjnych śmierć sojusznika nie obniża Poczytalności (PP) pozostałych.

23. [AI · content] 이벤트가 종료된 이후에도 운전석과 상영관 - [그 밖의 이야기]를 통해 워프특급 살인사건 전투를 다시 즐기거나 스토리를 감상할 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_29_mowe_09_desc_01].content
   EN: Even after the event fully ends, you will be able to experience the Murder on the WARP Express combat Encounters and view its story at any time at the Driverside and Theater - [Detour Tales].
   PL: Nawet po zakończeniu wydarzenia walki oraz fabułę Morderstwa w Warp Expressie możesz w każdej chwili odtworzyć w menu Jazda oraz Teatr — [Opowieści Poboczne].

24. [AI · content] 거울굴절철도 2호선
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_railway2_mainTitle].content
   EN: Refraction Railway Line 2
   PL: Lustrzana Kolej Refrakcyjna, linia 2

25. [AI · content] 거울굴절철도 3호선
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_railway3_title_01].content
   EN: Refraction Railway Line 3
   PL: Lustrzana Kolej Refrakcyjna, linia 3

26. [AI · content] 거울굴절철도 4호선
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_railway4_title_01].content
   EN: Refraction Railway Line 4
   PL: Lustrzana Kolej Refrakcyjna, linia 4
