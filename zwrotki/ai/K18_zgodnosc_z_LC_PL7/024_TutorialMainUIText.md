# Zwrotka AI K18 — formy Tłumacza z LC_PL7 i tytułów Tożsamości w tekstach AI

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K18_spojnosc_reczne.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `TutorialMainUIText` · elementów: 2

1. [AI · content] 전투 편성에서 1번으로 선택한 수감자에게 ‘지휘팀 팀장’ 효과가 부여됩니다. ‘지휘팀 팀장’ 효과를 받은 수감자는 녹빛 여명의 시련 전투에서 행동 수가 증가하고, 스킬 수량이 변경되며, 이로운 효과를 얻습니다
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_25_walpu2_04_desc_02].content
   EN: The #1 Sinner to be deployed in the Teams menu will be imbued with the 'Control Team Captain' effect. The Sinner with the 'Control Team Captain' effect will gain more Slots, their Skill composition will change, and will gain more beneficial effects.
   PL: Grzesznik wybrany jako nr 1 w ustawieniu drużyny otrzymuje efekt „Szefa Zespołu Kontroli”. W walce Próby Zielonego Świtu zyskuje on dodatkowe sloty akcji, zmienioną pulę umiejętności oraz korzystne wzmocnienia.

2. [AI · content] 지휘팀 팀장 효과
   źródło: TutorialMainUIText.json :: dataList[id=tutorial_mainui_25_walpu2_04_title_02].content
   EN: Control Team Captain Effects
   PL: Efekty Szefa Zespołu Kontroli
