# Zwrotka AI K18 — formy Tłumacza z LC_PL7 i tytułów Tożsamości w tekstach AI

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K18_spojnosc_reczne.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `PersonalityVoiceDlg` · elementów: 2

1. [AI · dlg] 부선장이 필요한가?
   źródło: PersonalityVoiceDlg/Voice_Gregor_Hook_11207.json :: dataList[id=formation_11207_1].dlg
   EN: Need a first mate?
   PL: Potrzebujesz Zastępcy kapitana?

2. [AI · dlg] 푸하… 그래, 내가 쌍갈고리 해적단 부선장, 그레고르다. 사인이라도 해줘?
   źródło: PersonalityVoiceDlg/Voice_Gregor_Hook_11207.json :: dataList[id=get_11207_1].dlg
   EN: Hooh... Yeah, that's me. The first mate of the Twinhook Pirates. What, want an autograph?
   PL: Hooh... Tak, to ja. Zastępca kapitana Piratów Dwóch Haków. Co, chcesz autograf?
