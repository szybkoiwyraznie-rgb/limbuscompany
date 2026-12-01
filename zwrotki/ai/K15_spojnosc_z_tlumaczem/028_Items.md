# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Items` · elementów: 5

1. [AI · name] 한 서린 검집
   źródło: Items.json :: dataList[id=20013].name
   EN: Resentful Scabbard
   PL: Pochwa przesiąknięta żalem

2. [AI · desc] 보상 교환 창에서 다양한 보상을 구입할 때 사용한다.\n\n<color=#a16a3b>연구를 위해 채취된 시테러의 파편. 불길하게 번지는 푸른빛 너머로, 잔잔한 파도 소리가 아득히 스며든다.</color>
   źródło: Items.json :: dataList[id=20036].desc
   EN: Used to purchase various rewards from the Reward Exchange menu.\n\n<color=#a16a3b>Chunks of Sea Terror flesh, collected for research purposes. The calm noise of waves crest faintly through the insidious blue light.</color>
   PL: Służy do zakupu różnorodnych nagród w oknie wymiany.\n\n<color=#a16a3b>Odrywki ciała Morskiego Postrachu, pobrane do badań. Przez złowieszcze, rozlewające się błękitne światło ledwo dochodzi szum spokojnych fal.</color>

3. [AI · name] 시테러 표본
   źródło: Items.json :: dataList[id=20036].name
   EN: Sea Terror Sample
   PL: Próbka Morskiego Postrachu

4. [AI · desc] 낮은 확률로 얻을 수 있으며, 획득 즉시 시테러 표본 20개로 전환된다.\n\n<color=#a16a3b>연구를 위해 채취된 시테러. 경외하던 생명을 가르는 손끝에 망설임은 없었다. 꺼지지 않는 생명을 파헤치는 것은 진화를 위해 거쳐야 할 필연이기에.</color>
   źródło: Items.json :: dataList[id=20037].desc
   EN: Spawns rarely. Converted to 20 Sea Terror Sample immediately upon acquisition.\n\n<color=#a16a3b>A Sea Terror specimen, collected for research purposes. There was no hesitation in the hand that clove through the life its owner had once beheld with awe. One must delve into the undying light to evolve. It is an inevitable step.</color>
   PL: Występuje rzadko; tuż po zdobyciu zamienia się w 20 Próbek Morskiego Postrachu.\n\n<color=#a16a3b>Okaz Morskiego Postrachu, pobrany do badań. W dłoni, co rozcięła życie, na które jej właściciel kiedyś patrzył z bojaźnią, nie było zawahania. Głębić niegasnące światło trzeba, by ewoluować. To nieunikniony krok.</color>

5. [AI · name] 빛나는 시테러 표본
   źródło: Items.json :: dataList[id=20037].name
   EN: Luminous Sea Terror Sample
   PL: Lśniąca Próbka Morskiego Postrachu
