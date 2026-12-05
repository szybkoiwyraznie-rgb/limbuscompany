# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Announcer` · elementów: 4

1. [AI · name] LCCB 과장 소드
   źródło: Announcer-a1c9p3.json :: dataList[id=90003].name
   EN: LCCB Manager Saude
   PL: Kierownik działu LCCB Saude

2. [AI · name] 새벽 사무소
   źródło: Announcer.json :: dataList[id=19].name
   EN: Dawn Office
   PL: Biuro Jutrzenka

3. [AI · name] 베르길리우스
   źródło: Announcer.json :: dataList[id=28].name
   EN: Vergilius
   PL: Vergilius

4. [AI · name] 김삿갓/앵두
   źródło: Announcer.json :: dataList[id=49].name
   EN: Bamboo-hatted Kim\n& Aeng-Du
   PL: Kim w Bambusowym Kapeluszu i Aeng-du
