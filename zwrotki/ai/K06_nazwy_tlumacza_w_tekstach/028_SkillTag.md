# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `SkillTag` · elementów: 2

1. [AI · name] [로보토미 E.G.O::엄숙한 애도 이상 전용 상시 효과]
   źródło: SkillTag.json :: dataList[id=AlwaysUseEGOPassive2010911].name
   EN: [Always Active - Lobotomy E.G.O::Solemn Lament Yi Sang Exclusive Effect]
   PL: [Efekt Stały - Wyłącznie dla Lobotomy E.G.O::Uroczysta Żałoba Yi Sanga]

2. [AI · name] [로보토미 E.G.O::엄숙한 애도 이상 전용 사용 효과]
   źródło: SkillTag.json :: dataList[id=WhenUseEGOPassive2010911].name
   EN: [Effect on Use - Lobotomy E.G.O::Solemn Lament Yi Sang Exclusive Effect]
   PL: [Efekt Użycia - Wyłącznie dla Lobotomy E.G.O::Uroczysta Żałoba Yi Sanga]
