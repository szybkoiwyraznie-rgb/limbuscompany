# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `ChoiceEventEffect` · elementów: 2

1. [AI · content] 전투 승리 시, E.G.O 기프트 "여우비", "해진 우산" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901011].content
   EN: Win the battle to gain E.G.O Gifts "Sunshower" & "Ragged Umbrella"
   PL: Wygraj walkę, aby zdobyć Dary E.G.O „Ślepy Deszcz” i „Zniszczony Parasol”

2. [AI · content] 전투 승리 시, E.G.O 기프트 "미니어처 전봇대" 획득
   źródło: ChoiceEventEffect.json :: dataList[id=Choice_EGO901101].content
   EN: Win the battle to gain E.G.O Gifts "Miniature Telepole"
   PL: Wygraj walkę, aby zdobyć Dar E.G.O „Miniaturowy Słup Telegraficzny”
