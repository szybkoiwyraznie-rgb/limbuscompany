# Zwrotka AI K17 — formy Tłumacza w tekstach AI według K17_spojnosc_z_tlumaczem.tsv

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K17_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `TutorialMainUIText` · elementów: 6

1. [AI · content] 전투에서 승리할 경우, 낮은 확률로 [빛나는 시테러 표본]를 획득할 수 있습니다. 획득한 [빛나는 시테러 표본]는 [시테러 표본] 20개로 자동 전환됩니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P11_D1].content
   EN: Rarely, you may obtain [Luminous Sea Terror Sample] from clearing Encounters. [Luminous Sea Terror Sample] is automatically converted to 20 [Sea Terror Sample] upon acquisition.
   PL: Po zwycięstwie w walce masz niewielką szansę na zdobycie [Lśniącej Próbki Sea Terror], która automatycznie zamienia się na 20 [Próbek Sea Terror].

2. [AI · content] 빛나는 시테러 표본
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P11_T1].content
   EN: Luminous Sea Terror Sample
   PL: Lśniąca Próbka Sea Terror

3. [AI · content] 선의의 순례 이벤트 기간이 표시됩니다. 이벤트 기간 동안 선의의 순례 스테이지, 거울 던전을 클리어하거나 주요 이야기 스테이지를 이벤트 시작 후 처음으로 클리어할 경우, [시테러 표본]을 획득할 수 있습니다.\n※ 단, 채광과 거울굴절철도에서는 [시테러 표본]을 획득할 수 없습니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P2_D1].content
   EN: The duration of the Pilgrimage of Compassion event is shown here.\n\nDuring the event, you can earn [Sea Terror Sample] by clearing Event Stages. You can also earn [Sea Terror Sample] by clearing the Mirror Dungeons or clearing Main Story Stages for the first time.\n\n※ However, [Sea Terror Sample] cannot be obtained in Luxcavations and Refraction Railways.
   PL: Tutaj widnieje czas trwania wydarzenia Pielgrzymka dobrej woli. W trakcie wydarzenia ukończenie etapów wydarzenia, Lochów Lustra lub pierwsze od startu wydarzenia ukończenie etapów Głównej Opowieści zapewnia [Próbki Sea Terror].\n※ [Próbek Sea Terror] nie można zdobyć w Lochach Wydobywczych ani w Lustrzanej Kolei Refrakcyjnej.

4. [AI · content] 선의의 순례 이벤트는 스토리 스테이지를 포함하여 총 14개의 스테이지로 구성됩니다. 이벤트 전투에서는 클리어 보상과 별개로 초회 보상으로 [시테러 표본]을 획득할 수 있습니다 (전투당 최초 1회 한정).
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P3_D1].content
   EN: Pilgrimage of Compassion Event consists of 14 stages, including story stages.\nSaid stages also offer batches of [Sea Terror Sample] as a first-time Clear bonus. (only for first-time clears of each Stage)
   PL: Wydarzenie Pielgrzymka dobrej woli obejmuje łącznie 14 etapów wraz z fabularnymi.\nWalki wydarzenia zapewniają dodatkowo [Próbki Sea Terror] za pierwsze ukończenie każdego etapu (1 raz na walkę).

5. [AI · content] 이벤트 기간 동안 이벤트 특화 대상 E.G.O를 편성하여 스테이지와 거울 던전을 클리어하면 [시테러 표본]의 획득량이 상승합니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P4_D1].content
   EN: Having E.G.O from the event on your team increases the amount of [Sea Terror Sample] earned from Stages and Mirror Dungeons.
   PL: Wystawienie premiowanych E.G.O wydarzenia zwiększa liczbę [Próbek Sea Terror] zdobywanych na etapach i w Lochach Lustra.

6. [AI · content] 획득한 [시테러 표본]를 소모하여 [보상 교환]에서 다양한 보상을 얻을 수 있습니다.
   źródło: TutorialMainUIText.json :: dataList[id=TutoEvent8502_P5_D1].content
   EN: You can redeem various rewards from the [Reward Exchange] based on the number of [Sea Terror Sample] you have.
   PL: Wydawaj zdobyte [Próbki Sea Terror] w [Wymianie nagród], aby odbierać rozmaite nagrody.
