# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `PilgrimageUIText` · elementów: 3

1. [AI · content] 이벤트 기간 동안 해당 E.G.O 편성 시, <color=#acb2ff>[시테러 표본]</color>의 획득량이 상승합니다.\n획득량 상승치 합계는 최대 <color=#acb2ff>120%</color>까지 적용됩니다.
   źródło: PilgrimageUIText.json :: dataList[id=pilgrimage_bonusUI_Desc].content
   EN: During the event period, deploying the following E.G.O on your team will\nboost the amount of <color=#acb2ff>[Sea Terror Sample]</color> earned.\nYou can earn a maximum of <color=#acb2ff>120%</color> boost to the amount of event currency earned.
   PL: W okresie wydarzenia, mając w składzie wskazane E.G.O, zwiększasz zdobywanie <color=#acb2ff>[Próbek Morskiego Postrachu]</color>.\nSuma wzrostu zdobyczy może osiągnąć maksymalnie <color=#acb2ff>120%</color>.

2. [AI · content] 이벤트 스테이지와 던전, 주요 이야기\n최초 클리어, 거울 던전 클리어를 통해\n<color=#acb2ff>[시테러 표본]</color>을 획득할 수 있습니다.\n\n<color=#acb2ff>[보상 교환]</color> 창에서 <color=#acb2ff>[시테러 표본]</color>을\n지불하여 다양한 보상을 얻을 수 있습니다.
   źródło: PilgrimageUIText.json :: dataList[id=pilgrimage_reward_popup_desc].content
   EN: Earn <color=#acb2ff>[Sea Terror Sample]</color> via the following methods:\nEvent Stage & Dungeon clears, Mirror Dungeon clears,\nand Main Story Stage & Dungeon first-time clears.\n\nIn the <color=#acb2ff>[Reward Exchange]</color> window, you can purchase various rewards\nby spending <color=#acb2ff>[Sea Terror Sample]</color> you have collected.
   PL: Zdobądź <color=#acb2ff>[Próbkę Morskiego Postrachu]</color> przez:\npierwsze ukończenia etapów i lochów wydarzenia,\netapów Głównej Opowieści oraz Lochy Lustra.\n\nW oknie <color=#acb2ff>[Wymiany nagród]</color> możesz kupić różne nagrody\nza zebrane <color=#acb2ff>[Próbki Morskiego Postrachu]</color>.

3. [AI · content] 이벤트 스테이지를 클리어할 때마다 <color=#acb2ff>[시테러 표본]</color>을 획득할 수 있습니다. 이외에도 주요 이야기\n스테이지를 최초로 클리어하거나 거울 던전 클리어 시, <color=#acb2ff>[시테러 표본]</color>을 획득할 수 있습니다.\n\n이벤트와 주요 이야기의 스테이지 또는 거울 던전을 클리어하면 낮은 확률로 <color=#acb2ff>[빛나는 시테러 표본]</color>을 획득할 수 있으며, <color=#acb2ff>[빛나는 시테러 표본]</color>은 획득 즉시 <color=#acb2ff>[시테러 표본]</color> 20개로 전환됩니다.\n\n<color=#acb2ff>[보상 교환]</color> 창에서 <color=#acb2ff>[시테러 표본]</color>을 지불하여 다양한 보상을 얻을 수 있습니다.
   źródło: PilgrimageUIText.json :: dataList[id=pilgrimage_rewardpage_desc].content
   EN: During the event, you can earn <color=#acb2ff>[Sea Terror Sample]</color> by clearing event Stages. You can also obtain <color=#acb2ff>[Sea Terror Sample]</color> by clearing Main Story Stages for the first time, or by clearing the Mirror Dungeon.\n\nRarely, you may obtain <color=#acb2ff>[Luminous Sea Terror Sample]</color> from clearing Event Stages, Main Story Stages, or Mirror Dungeons,\nand <color=#acb2ff>[Luminous Sea Terror Sample]</color> is automatically converted to 20 <color=#acb2ff>[Sea Terror Sample]</color> upon acquisition.\n\nIn the <color=#acb2ff>[Reward Exchange]</color> window, you can purchase various rewards by spending <color=#acb2ff>[Sea Terror Sample]</color> you have collected.
   PL: Ukończoną każdą etap wydarzenia, zdobywasz <color=#acb2ff>[Próbkę Morskiego Postrachu]</color>. Zdobędziesz ją także za pierwsze ukończenia etapów Głównej Opowieści albo Lochy Lustra.\n\nUkończywszy etapy wydarzenia lub Głównej Opowieści albo Lochy Lustra, z pewnym prawdopodobieństwem zdobędziesz <color=#acb2ff>[Lśniącą Próbkę Morskiego Postrachu]</color>, która od razu zamienia się na 20 <color=#acb2ff>[Próbek Morskiego Postrachu]</color>.\n\nW oknie <color=#acb2ff>[Wymiany nagród]</color> możesz kupić różne nagrody za zebrane <color=#acb2ff>[Próbki Morskiego Postrachu]</color>.
