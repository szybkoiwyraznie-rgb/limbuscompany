# Zwrotka AI K18 — formy Tłumacza z LC_PL7 i tytułów Tożsamości w tekstach AI

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K18_spojnosc_reczne.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `LimtochessUI` · elementów: 5

1. [AI · content] 공격받을 때, 원호 가능한 마침표 홍루가 있고 집중【저격】이 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10711].content
   EN: When targeted by an attack, use a Defense Skill if Full-Stop Office Hong Lu is available for Assist and this unit has no Concentration【Sniper】
   PL: Gdy jesteś celem ataku, użyj Umiejętności obrony, gdy do Wsparcia dostępny jest Hong Lu z Biura Kropka, a nie masz Skupienia【Snajper】

2. [AI · content] 흑운회 부조장 쥰
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_name_jun].content
   EN: Kurokumo Clan Captain Jun
   PL: Jun, Wicedowódca Klanu Kurokumo

3. [AI · content] 흑수 - 오 필두 이상 + 가주 후보 이스마엘
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_black_beast_horse_family_ga].content
   EN: Heishou Pack - Wu Branch Adept Yi Sang + Family Hierarch Candidate Ishmael
   PL: Wataha Heishou - Przodownik Gałęzi Wu Yi Sang + Kandydatka na Głowę Rodu Ishmael

4. [AI · content] 마침표 사무소
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_full_stop_office].content
   EN: Full-Stop Office
   PL: Biuro Kropka

5. [AI · content] 워더링하이츠
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_wuthering_heights].content
   EN: Wuthering Heights
   PL: Wuthering Heights
