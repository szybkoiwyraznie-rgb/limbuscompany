# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `AnnouncerVoiceType` · elementów: 2

1. [AI · content] 전투 패배
   źródło: AnnouncerVoiceType.json :: dataList[id=Defeat].content
   EN: Defeat Wail
   PL: Porażka

2. [AI · content] 전투 승리
   źródło: AnnouncerVoiceType.json :: dataList[id=Win].content
   EN: Victory Cry
   PL: Zwycięstwo
