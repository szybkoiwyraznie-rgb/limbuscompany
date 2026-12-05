# Zwrotka AI K18 — formy Tłumacza z LC_PL7 i tytułów Tożsamości w tekstach AI

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K18_spojnosc_reczne.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BuffAbilities` · elementów: 2

1. [AI · desc] 흑수 - 오 필두 이상 : 기본 스킬의 마지막 코인 적중 시, 진동 폭발 1회 (턴 당 1회)
   źródło: BuffAbilities.json :: dataList[id=Heishou10114].desc
   EN: Heishou Pack - Wu Branch Adept Yi Sang: On Hit with a Base Skill's Final Coin, trigger Tremor Burst once (once per turn)
   PL: Wataha Heishou - Przodownik Gałęzi Wu Yi Sang: przy trafieniu ostatnią monetą Umiejętności bazowej wywołuje Wybuch Drżenia (raz na turę)

2. [AI · desc] - 최댓값 : 4\n- 사망한 아군 거미집 아비 인격 1명당 수치 1 증가\n- 사망한 아군 거미집 인격에 따라 고유 효과 얻음\n- 수치당 받는 피해 -7.5%
   źródło: BuffAbilities.json :: dataList[id=SojiRyoshuEntangle].desc
   EN: - Max Stack: 4\n- Gain 1 Stack for every defeated The House of Spiders Nursefather Identity\n- Gain a different unique effect based on which of The House of Spiders ally was defeated\n- Take -7.5% damage for every Stack
   PL: - Maks.: 4\n- Zyskuje 1 wartości za każdą pokonaną Tożsamość sojuszniczego Ojca Domu Pająków\n- Zyskuje unikalny efekt zależnie od tego, która sojusznicza Tożsamość Domu Pająków poległa\n- Otrzymuje -7,5% obrażeń za każdą wartość
