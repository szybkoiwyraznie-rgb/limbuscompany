# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `MirrorDungeonUI` · elementów: 20

1. [AI · content] 거울 세계 진입
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_select_start_character].content
   EN: Enter Mirror World
   PL: Wejdź do lustrzanego świata

2. [AI · content] 기회 잡기
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_2].content
   EN: Seize the Opportunity
   PL: Łap okazję

3. [AI · content] - E.G.O 환상 해석 3 단계
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_hard_require_condition_ego_gacksung].content
   EN: - E.G.O Threadspin Tier 3
   PL: - Interpretacja Anomalii E.G.O poz. 3

4. [AI · content] 유리창으로 이동하시겠습니까?\n탐사 종료 보상 창은 이후 거울 던전에 다시 입장할 때 재등장합니다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_rewards_back_to_lobby_desc].content
   EN: Would you like to move to the Window?\nThe expedition rewards popup will reappear when you return to the Mirror Dungeons menu.
   PL: Przejść do Okna?\nOkno odbioru nagród za wyprawę pojawi się ponownie przy kolejnym wejściu do Lochów Lustra.

5. [AI · content] 거울 던전 {0}
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_with_number].content
   EN: Mirror Dungeon {0}
   PL: Loch Lustra {0}

6. [AI · content] 보유한 별빛을 소모하여 이번 거울 던전 탐사 과정에서 특별한 효과를 적용할 수 있습니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_select_chip_effect_desc_not_selected].content
   EN: Spend Starlight to activate special effects for this Mirror Dungeon run.
   PL: Zużyj posiadany Gwiezdny Blask, aby aktywować specjalne efekty w tej wyprawie do Lochu Lustra.

7. [AI · content] 별빛 {0}을 소모하여 이번 거울 던전 탐사 과정에서 선택한 효과를 적용합니다.\n선택을 해제하거나 별빛을 모두 소모하기 전까지는 선택한 효과가 시작 시 자동으로 적용됩니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_select_chip_effect_desc_selected].content
   EN: Spend {0} Starlight to activate the selected effect for this Mirror Dungeon run.\nUnless you deactivate the effect, or unless you deplete your Starlight, the selected effect will be automatically applied upon starting a new Mirror Dungeon run.
   PL: Zużyj {0} Gwiezdnego Blasku, aby aktywować wybrany efekt w tej wyprawie do Lochu Lustra.\nDopóki nie wyłączysz efektu lub nie wyczerpiesz Gwiezdnego Blasku, pozostanie on automatycznie zaznaczony przy kolejnych wejściach.

8. [AI · content] 거울 던전 진행 중에는 시작 버프 활성화 여부를 변경할 수 없습니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_unable_to_modify_activation_of_start_buff_during_running].content ; dataList[id=mirrordungeon_unable_to_change_activation_buffs_when_running_dungeon].content
   EN: You cannot activate or deactivate your Starter Buffs while a Mirror Dungeon run is in progress.
   PL: Nie można zmieniać aktywacji wzmocnień początkowych podczas trwającej wyprawy do Lochu Lustra.

9. [AI · content] 거울 던전 시뮬레이션
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_0_1].content
   EN: Mirror Dungeon Simulation
   PL: Loch Lustra — Symulacja

10. [AI · content] 거울 던전 리토르넬로
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_0_2].content
   EN: Mirror Dungeon Ritornello
   PL: Loch Lustra — Ritornello

11. [AI · content] 전투 클리어 시, 거울 던전 난이도와 진행 중인 층에 따라 전투 보상 카드를 획득할 수 있습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_text_1].content
   EN: You may have a chance to obtain an Encounter Reward Card upon clearing an Encounter. Variables such as Mirror Dungeon Difficulty and your Current floor affect which Encounter Reward Cards you can get.
   PL: Po ukończeniu walki możesz otrzymać kartę nagrody za walkę w zależności od trudności Lochu Lustra oraz bieżącego piętra.

12. [AI · content] 별빛 보너스 보존 기간 동안 해당 인격으로 거울 던전 클리어 시 별빛 보너스가 소모되지 않습니다.
   źródło: MirrorDungeonUI_5.json :: dataList[id=mirrordungeon_start_bonus_personality_desc].content
   EN: For the retention duration, these units' Starlight Bonuses will not be spent upon clearing a Mirror Dungeon run.
   PL: W okresie zachowania Premii ukończenie Lochu Lustra tymi Tożsamościami nie zużywa ich Premii Gwiezdnego Blasku.

13. [AI · content] 거울 던전 6 업데이트 전까지 보상을 수령할 수 있습니다.
   źródło: MirrorDungeonUI_5_InfinityFloor.json :: dataList[id=mirrordungeon_mission_date].content
   EN: The rewards can be claimed until before the Mirror Dungeon #6 Update.
   PL: Nagrody można odebrać do aktualizacji Lochu Lustra #6.

14. [AI · content] 거울굴절철도 테마팩 클리어 수
   źródło: MirrorDungeonUI_6.json :: dataList[id=mirror_cleared_railway_theme_pack_count].content
   EN: Refraction Railway Packs Cleared
   PL: Ukończone pakiety Lustrzanej Kolei Refrakcyjnej

15. [AI · content] 거울 던전 전투 편성 순서 자동 조정
   źródło: MirrorDungeonUI_6.json :: dataList[id=mirror_dungeon_option_participation_modification].content
   EN: Auto-Restore MD Deployment Order
   PL: Automatyczne przywracanie kolejności składu w Lochach Lustra

16. [AI · content] 거울굴절철도 테마팩
   źródło: MirrorDungeonUI_6.json :: dataList[id=mirror_starlight_result_dungeon_play_point_tooltip_item_railway_theme_pack].content
   EN: Refraction Railway Theme Pack
   PL: Pakiet Lustrzanej Kolei Refrakcyjnej

17. [AI · content] 별빛 보존 기간 동안 해당 인격으로 거울 던전 클리어 시 별빛 보너스가 소모되지 않습니다.
   źródło: MirrorDungeonUI_6.json :: dataList[id=mirrordungeon_starlight_personality_desc].content
   EN: For the retention duration, these units' Starlight Bonuses will not be spent upon clearing a Mirror Dungeon run.
   PL: W okresie zachowania ukończenie Lochu Lustra tymi Tożsamościami nie zużywa ich Premii Gwiezdnego Blasku.

18. [AI · content] 거울 던전 7 업데이트 전까지 보상을 수령할 수 있습니다.
   źródło: MirrorDungeonUI_6_Achievement.json :: dataList[id=mirrordungeon6_mission_date].content
   EN: The rewards can be claimed until before the Mirror Dungeon #7 Update.
   PL: Nagrody można odebrać do aktualizacji Lochu Lustra #7.

19. [AI · content] 거울 던전 8 업데이트 전까지 보상을 수령할 수 있습니다.
   źródło: MirrorDungeonUI_7_Achievement.json :: dataList[id=mirrordungeon7_mission_date].content
   EN: The rewards can be claimed until before the Mirror Dungeon #8 Update.
   PL: Nagrody można odebrać do aktualizacji Lochu Lustra #8.

20. [AI · content] 거울 던전 9 업데이트 전까지 보상을 수령할 수 있습니다.
   źródło: MirrorDungeonUI_8_Achievement.json :: dataList[id=mirrordungeon8_mission_date].content
   EN: The rewards can be claimed until before the Mirror Dungeon #9 Update.
   PL: Nagrody można odebrać do aktualizacji Lochu Lustra #9.
