# Zwrotka AI K11 — formy Tłumacza w tekstach AI według K11_zasady_kr_nazwy.tsv

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K11_zasady_kr_nazwy.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `ChoiceEventKeyword` · elementów: 2

1. [AI · content] [ATTRIBUTES] 속성 공격 스킬을 보유한
   źródło: ChoiceEventKeyword.json :: dataList[id=IncludeSkillAttribute].content
   EN: with the [ATTRIBUTES] Sin Affinity Attack Skill
   PL: z Umiejętnością ataku o Atrybucie [ATTRIBUTES]

2. [AI · content] [ATTRIBUTES] 속성 공격 스킬을 보유하지 않은
   źródło: ChoiceEventKeyword.json :: dataList[id=NotIncludeSkillAttribute].content
   EN: without the [ATTRIBUTES] Sin Affinity Attack Skill
   PL: bez Umiejętności ataku o Atrybucie [ATTRIBUTES]
