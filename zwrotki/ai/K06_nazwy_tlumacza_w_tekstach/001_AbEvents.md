# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `AbEvents` · elementów: 5

1. [AI · eventDesc] 올가미는 우리를 정확히 겨누고 있다.\n\n그 순간, 힘을 잔뜩 받은 올가미가 수감자들을 향해 휘둘러진다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=837601].eventDesc
   EN: The lasso is aiming straight for us...\n\nThe lasso, powered on by the hunter's movements, flies right at us.
   PL: Pętla celuje prosto w nas...\n\nPętla, napędzana ruchami łowcy, pędzi prosto na nas.

2. [AI · prevDesc] 장미사냥꾼은 가시 올가미를 능숙하게 원형으로 돌리고 있다.
   źródło: AbEvents-a1c7p3.json :: dataList[id=837601].prevDesc
   EN: The Rose Hunter expertly swings the Barbed Lasso over his head.
   PL: Łowca Róż mistrzowsko kręci Kolczastą Pętlą nad własną głową.

3. [AI · eventDesc] 올가미는 우리를 정확히 겨누고 있다.\n\n그 순간, 힘을 잔뜩 받은 올가미가 수감자들을 향해 휘둘러진다.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876301].eventDesc
   EN: The lasso is aiming straight for us...\n\nThe lasso, powered on by the hunter's movements, flies right at us.
   PL: Pętla celuje prosto w nas...\n\nPętla, napędzana ruchami łowcy, pędzi prosto na nas.

4. [AI · prevDesc] 장미사냥꾼은 가시 올가미를 능숙하게 원형으로 돌리고 있다.
   źródło: AbEvents-a1c9p2.json :: dataList[id=876301].prevDesc
   EN: The Rose Hunter expertly swings the Barbed Lasso over his head.
   PL: Łowca Róż mistrzowsko kręci Kolczastą Pętlą nad własną głową.

5. [AI · successDesc] 전혀 다른 방향을 가리키자, 그것이 천천히 다가온다.\n머리가 있을 곳에 장미가 피어 있음에도 쏘아지는 시선이 느껴진다.\n\n"그런 이야기를 바라는가. 그 말에 책임질 수 있기를 바라지."\n"…혹시라도 사과를 발견한다면, 이 올가미로 묶어라."\n\n그것은 올가미 하나를 던져주곤, 거대한 덩굴로 이루어진 말을 타고 알려준 방향으로 떠났다.\n다리 뒤에 있던 사과는 발굽 소리가 멀어지고 나서야  몸을 떨며 앞으로 나왔다.\n\n"오, 올가미를 버려주시면 안 되나요? 제발… 너무 무서워요."\n\n사과가 부탁했지만, 수감자들에게서 반대 의견이 나왔다.\n올가미를 가지고 가면 도움이 될 것 같다.\n부탁을 거절하고 팔에 휘감긴 올가미와 함께 앞으로 나아갔다.
   źródło: AbEvents_Mirror.json :: dataList[id=90104703].successDesc[#0]
   EN: When I point to some random, incorrect direction, the entity approaches and looms over me.\nIn place of its head was but an eyeless rose, but... I could still feel its piercing gaze.\n\n"Such tale is your wish? Then I hope you have it within you to be responsible for your own words."\n"Should you come across the apple in your journey, I bid you to bind it with this lasso."\n\nThe entity tossed a lasso at us before gallopping off astride the great steed of vines.\nOnly when could we no longer hear the sound of galloping hooves did the apple slowly emerge from behind my leg, shuddering.\n\n"C-can you please get rid of that lasso? Please... I'm scared."\n\nThe apple pleaded, but some Sinners disagreed.\nThe lasso may come in handy.\nI denied the apple's request, wound the lasso on my arm, and continued onward.
   PL: Kiedy wskazuję całkiem losowy, niewłaściwy kierunek, istota podchodzi i wyrasta nade mną.\nZamiast głowy ma jedynie różę bez oczu, a jednak... czuję jej przenikliwe spojrzenie.\n\n"Takiej opowieści pragniesz? Wtedy mam nadzieję, że masz w sobie dość, by ponosić odpowiedzialność za własne słowa."\n"Jeśli w swojej wędrówce napotkasz jabłko, kazuję ci związać je tą lasso."\n\nIstota rzuciła nam lasso i galopem odjechała na wielkim koniu z pnączy we wskazaną stronę.\nDopiero gdy wygasł odgłos galopujących kopyt, jabłko nieśmiało wyjrzało zza mojej nogi, dygocząc.\n\n"C-czy nie da się pozbyć tej lasso? Proszę... boję się."\n\nJabłko błagało, lecz niektórzy Grzesznicy byli przeciwni.\nPętla może się przydać.\nOdrzuciłem prośbę jabłka, owinąłem lasso na ramieniu i ruszyłem naprzód.
