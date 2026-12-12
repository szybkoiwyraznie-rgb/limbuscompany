# Zwrotka AI K18 — formy Tłumacza z LC_PL7 i tytułów Tożsamości w tekstach AI

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K18_spojnosc_reczne.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `IntroductionPreset` · elementów: 2

1. [AI · content] 불주먹 사무소
   źródło: IntroductionPreset.json :: dataList[id=introduce_word_186].content
   EN: Firefist Office
   PL: Biuro Ognista Pięść

2. [AI · content] 워프 열차
   źródło: IntroductionPreset.json :: dataList[id=introduce_word_76].content
   EN: Those WARP Trains
   PL: Pociągi Warp
