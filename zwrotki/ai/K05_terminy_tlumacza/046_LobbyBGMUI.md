# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `LobbyBGMUI` · elementów: 3

1. [AI · content] BGM 설정을 위한 수감자 지정이 필요합니다
   źródło: LobbyBGMUI.json :: dataList[id=ui_lobby_bgm_add_failed_by_empty_character].content
   EN: Select a Sinner before setting BGM.
   PL: Aby ustawić BGM, wybierz najpierw Grzesznika

2. [AI · content] 수감자 별 BGM 설정
   źródło: LobbyBGMUI.json :: dataList[id=ui_lobby_bgm_title].content ; dataList[id=ui_setting_character_bgm_button].content
   EN: Set Sinner BGM
   PL: Ustawienia BGM Grzesznika

3. [AI · content] 수감자 지정 BGM 재생 중
   źródło: LobbyBGMUI.json :: dataList[id=ui_playing_character_bgm].content
   EN: Playing: Selected Sinner BGM
   PL: Odtwarzanie: BGM wybranego Grzesznika
