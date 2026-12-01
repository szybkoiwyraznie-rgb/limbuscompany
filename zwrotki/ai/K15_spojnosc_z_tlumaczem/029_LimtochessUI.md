# Zwrotka AI K15 — K15 — teksty AI zgodne z Tłumaczem (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K15_spojnosc_z_tlumaczem.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `LimtochessUI` · elementów: 10

1. [AI · content] 미끼 요정이 3 미만일 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10111].content
   EN: Use a Defense Skill instead of Skill 1 at fewer than 3 Fairy Lure
   PL: Użyj Umiejętności obrony zamiast Umiejętności 1 przy Wróżkowej przynęcie poniżej 3

2. [AI · content] 시간 대여를 시작할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10309].content ; dataList[id=limtochess_defense_identity_condition_10909].content ; dataList[id=limtochess_defense_identity_condition_11113].content
   EN: Use a Defense Skill when Borrowed Time can be activated
   PL: Użyj Umiejętności obrony, gdy można rozpocząć Pożyczony czas

3. [AI · content] 혈찬이 10 이상이고 경혈이 10 미만이며 체력이 60% 이상일 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10310].content
   EN: Use a Defense Skill instead of Skill 1 if this unit has 10+ Bloodfeast, fewer than 10 Hardblood, and 60%+ HP
   PL: Użyj Umiejętności obrony zamiast Umiejętności 1, gdy masz 10+ Krwawej uczty, mniej niż 10 Twardej Krwi i 60%+ HP

4. [AI · content] 체력 40% 미만이고 혈찬이 있으면 수비 사용. 그 외에는 닳아버린 마음이 3 미만이고 출혈 비용을 낸 뒤 체력이 60% 이상이면 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11210].content
   EN: Use a Defense Skill if HP is at 40% or less and Bloodfeast is available. Otherwise, use a Defense Skill instead of Skill 1 if Ailing Heart is fewer than 3 and this unit has 60%+ HP after paying the Bleed cost
   PL: Użyj Umiejętności obrony przy HP 40% lub mniej, jeśli masz Krwawą ucztę. W przeciwnym razie użyj Umiejętności obrony zamiast Umiejętności 1 przy Zużytym sercu poniżej 3 i HP 60%+ po zapłacie kosztu Krwawienia

5. [AI · content] 환상 해석
   źródło: LimtochessUI.json :: dataList[id=limtochess_egoreplace_sync_label].content
   EN: Threadspinning
   PL: Interpretacja Anomalii

6. [AI · content] 인격 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_head_recruit].content
   EN: Recruit Identity
   PL: Wybór do składu

7. [AI · content] 아군 사망
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_detail_ally_death].content
   EN: Ally Death
   PL: Śmierć sojusznika

8. [AI · content] 새벽 사무소
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_dawn_office].content
   EN: Dawn Office
   PL: Biuro Jutrzenka

9. [AI · content] 쐐기 + 새벽 사무소
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_wedge_dawn_office].content
   EN: Wedge + Dawn Office
   PL: Klin + Biuro Jutrzenka

10. [AI · content] 쐐기 사무소
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_wedge_office].content
   EN: Wedge Office
   PL: Biuro Klin
