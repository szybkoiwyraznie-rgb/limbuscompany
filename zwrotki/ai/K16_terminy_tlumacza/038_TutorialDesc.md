# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `TutorialDesc` · elementów: 1

1. [AI · content] 스킬에는 공격 유형으로 <참격>, <관통>, <타격>과\n죄악 속성으로 <분노>, <색욕>, <나태>, <탐식>, <우울>, <오만>, <질투>이 있습니다.\n대상의 공격 유형과 죄악 속성 내성에 따라 대미지가 결정되죠.
   źródło: TutorialDesc.json :: dataList[id=tutorial_301_02].content
   EN: Skills have two major properties:\nTheir <Attack Type> and <Sin Affinity>.\nThe Attack Types are Slash, Pierce, and Blunt.\nThe Sin Affinities are Wrath, Lust, Sloth, Gluttony, Gloom, Pride, and Envy.\nCombined with Resistances, Attack Types and Affinities determine the damage of skills.
   PL: Umiejętności dzielą się pod względem typu ataku na „Cięcie”, „Przebicie” i „Uderzenie”\noraz pod względem Grzechu na „Gniew”, „Żądzę”, „Lenistwo”, „Obżarstwo”, „Przygnębienie”, „Pychę” i „Zazdrość”.\nOstateczne obrażenia zależą od odporności celu na dany typ ataku oraz Grzech.
