# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `reward` · elementów: 4

1. [AI · add] {0}의 관통 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATK_PENETRATE_RESIST_UPGRADE].add
   EN: {0}'s Pierce Resist.: {1}
   PL: Odporność na Przebicie {0}: {1}

2. [AI · min] {0}의 관통 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATK_PENETRATE_RESIST_UPGRADE].min
   EN: {0}'s Pierce Resist.: +{1}
   PL: Odporność na Przebicie {0}: +{1}

3. [AI · add] {0}의 우울 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_AZURE_RESIST_UPGRADE].add
   EN: {0}'s Gloom Resist.: {1}
   PL: Odporność na Przygnębienie {0}: {1}

4. [AI · min] {0}의 우울 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_AZURE_RESIST_UPGRADE].min
   EN: {0}'s Gloom Resist.: +{1}
   PL: Odporność na Przygnębienie {0}: +{1}
