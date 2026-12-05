# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `LimtochessUI` · elementów: 11

1. [AI · content] 도상 왜곡
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_distortion_row].content ; dataList[id=limtochess_roll_penalty_title].content
   EN: Schema Deformation
   PL: Zniekształcenie Schematu

2. [AI · content] [권장 속성 : 타격·나태·질투]
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_weakness_ricardo].content
   EN: [Recommended: Blunt · Sloth · Envy]
   PL: [Zalecane Grzechy: Obuch · Lenistwo · Zazdrość]

3. [AI · content] 도상 왜곡은 이번 도상의 모든 전투에 적용됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_penalty_target_all].content
   EN: Schema Deformation affects all Encounters in this Schema.
   PL: Zniekształcenie Schematu dotyczy wszystkich walk tego Schematu.

4. [AI · content] 도상 왜곡은 이번 도상의 보스 전투에 적용됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_penalty_target_boss].content
   EN: Schema Deformation affects the Boss Encounter in this Schema.
   PL: Zniekształcenie Schematu dotyczy walki z bossem tego Schematu.

5. [AI · content] 도상 왜곡 : {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_segment_penalty].content
   EN: Schema Deformation: {0}
   PL: Zniekształcenie Schematu: {0}

6. [AI · content] 초과 굴림 시, 도상 왜곡
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_extra_roll_warning].content
   EN: Excess reroll triggers Schema Deformation
   PL: Nadmiarowe rzuty wywołują Zniekształcenie Schematu

7. [AI · content] 환상 해석 {0}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_ego_tier].content
   EN: Threadspin Tier {0}
   PL: Stopień Interpretacji Anomalii {0}

8. [AI · content] 도상 왜곡 {0}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_count].content
   EN: {0} Schema Deformation(s)
   PL: Zniekształcenia Schematu: {0}

9. [AI · content] 무작위 왜곡 1개 (후보 {0})
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_next].content
   EN: 1 Random Deformation (out of {0})
   PL: 1 losowe Zniekształcenie (z {0})

10. [AI · content] 검지
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_index_finger].content
   EN: The Index
   PL: Wskaziciel

11. [AI · content] 남은 굴림 개수가 부족하여 도상 왜곡 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_roll_penalty].content
   EN: Not enough Rerolls. Schema Deformation +{0}
   PL: Za mało rzutów — Zniekształcenie Schematu +{0}
