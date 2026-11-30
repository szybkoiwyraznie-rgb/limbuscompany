# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `LimtochessUI` · elementów: 17

1. [AI · content] 공격받을 때, 반격으로 얻을 적안 또는 참회가 7 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10410].content
   EN: When targeted by an attack, use a Defense Skill if this unit will gain fewer than 7 Red Eyes or Penitence this unit's Counter will grant
   PL: Gdy jesteś celem ataku, użyj Umiejętności obrony, jeśli Kontra da ci mniej niż 7 Czerwonych Oczu lub Skruchy

2. [AI · content] 천살을 준비할 거미집 아군이 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10415].content
   EN: Use a Defense Skill when Slay the Heavens - Tiansha can be readied against "The House of Spiders" ally on the field
   PL: Użyj Umiejętności obrony, gdy można przygotować Cięcie Ostrzem Gwiazdy Tiansha przeciw sojusznikowi Domu Pająków na polu

3. [AI · content] 공격받을 때, 마탄이 6 미만이고 정신력 비용을 낸 뒤 정신력이 -20 이상이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11107].content
   EN: When targeted by an attack, use a Defense Skill if Magic Bullet is fewer than 6 and this unit has -20+ SP after paying the SP cost
   PL: Gdy jesteś celem ataku, użyj Umiejętności obrony, gdy Zaczarowanych Kul masz mniej niż 6, a Poczytalność po zapłacie kosztu wynosi -20 lub więcej

4. [AI · content] 전봇대 우선 공격
   źródło: LimtochessUI.json :: dataList[id=limtochess_part_focus_6011_pole].content
   EN: Prioritize Telepole
   PL: Atakuj najpierw Słup Telegraficzny

5. [AI · content] 전봇대 파괴
   źródło: LimtochessUI.json :: dataList[id=limtochess_part_focus_6011_pole_broken].content
   EN: Telepole Destroyed
   PL: Zniszczono Słup Telegraficzny

6. [AI · content] 전봇대 파괴 실패
   źródło: LimtochessUI.json :: dataList[id=limtochess_part_focus_6011_pole_failed].content
   EN: Failed to Destroy Telepole
   PL: Nie zniszczono Słupa Telegraficznego

7. [AI · content] 경멸, 경외
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_gyeongmyeol_gyeongoe].content
   EN: Contempt, Awe
   PL: Pogarda, Bojaźń

8. [AI · content] 홍염살
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_hongyeomsal].content
   EN: Ardor Blossom Star
   PL: Gwiazda Płomiennego Kwiatu

9. [AI · content] 마탄
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_matan].content
   EN: Magic Bullet
   PL: Zaczarowana Kula

10. [AI · content] 오혈읍루
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_ohyeol_eupru].content
   EN: Tears of the Tarnished Blood
   PL: Łzy Skażonej Krwi

11. [AI · content] 엄숙한 애도
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_solemn_lament].content
   EN: Solemn Lament
   PL: Uroczysta Żałoba

12. [AI · content] 라만차랜드 + 갈망-미르칼라
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_la_mancha_land_mircalla].content
   EN: La Manchaland + Yearning-Mircalla
   PL: La Manchaland + Pragnienie-Mircalla

13. [AI · content] 중지·거미집
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_middle_finger_spider_house].content
   EN: The Middle & The House of Spiders
   PL: Środkowy i Dom Pająków

14. [AI · content] 거미집
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_spider_house].content
   EN: The House of Spiders
   PL: Dom Pająków

15. [AI · content] 거미집 중지
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_spider_house_middle].content
   EN: The House of Spiders: The Middle
   PL: Dom Pająków: Środkowy

16. [AI · content] 거미집 약지
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_spider_house_ring].content
   EN: The House of Spiders: The Ring
   PL: Dom Pająków: Serdeczny

17. [AI · content] 거미집 엄지
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_spider_house_thumb].content
   EN: The House of Spiders: The Thumb
   PL: Dom Pająków: Kciuk
