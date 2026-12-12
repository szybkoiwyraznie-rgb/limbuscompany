# Zwrotka AI K18 — formy Tłumacza z LC_PL7 i tytułów Tożsamości w tekstach AI

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K18_spojnosc_reczne.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Announcer` · elementów: 3

1. [AI · name] 어금니 사무소
   źródło: Announcer.json :: dataList[id=17].name
   EN: Molar Office
   PL: Biuro Trzonowiec

2. [AI · name] 마침표 사무소
   źródło: Announcer.json :: dataList[id=25].name
   EN: Full-Stop\nOffice
   PL: Biuro Kropka

3. [AI · name] W사 워프 열차 방송
   źródło: Announcer.json :: dataList[id=38].name
   EN: W Corp. WARP\nTrain PA System
   PL: System Nagłośnienia Pociągu Warp W Corp.
