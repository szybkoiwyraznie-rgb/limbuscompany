# Sezony, Przepustka Limbus (Battle Pass), Noc Walpurgii i wydarzenia specjalne — Limbus Company

Teksty wydarzeń sezonowych, misji Nocy Walpurgii, wydarzeń Intervallo, trybów specjalnych oraz nagród logowania.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Wydarzenia i Przepustka: CultivationEvent
- plik gry: `CultivationEvent.json`

1. [Wydarzenia i Przepustka [cultivation_class_lock_normal] — tekst] 아직 수업 전입니다.\n스테이지 8.5-3을 클리어하면 진행할 수 있습니다.
   źródło: CultivationEvent.json :: dataList[id=cultivation_class_lock_normal].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The classes haven't started yet.\nClear Stage 8.5-3 to proceed.
   PL: Lekcje jeszcze się nie zaczęły.\nAby przejść dalej, ukończ etap 8.5-3.
2. [Wydarzenia i Przepustka [cultivation_class_lock_hard] — tekst] 아직 수업 전입니다.\n하드 스테이지 8.5-3을 클리어하면 진행할 수 있습니다.
   źródło: CultivationEvent.json :: dataList[id=cultivation_class_lock_hard].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The classes haven't started yet.\nClear Stage 8.5-3 in Hard difficulty to proceed.
   PL: Lekcje jeszcze się nie zaczęły.\nAby przejść dalej, ukończ etap 8.5-3 na poziomie trudnym.
3. [Wydarzenia i Przepustka [cultivation_class_no_lesson_normal] — tekst] 진행 중인 수업이 없습니다.\n스테이지 8.5-4에서 수업을 시작해 주세요.
   źródło: CultivationEvent.json :: dataList[id=cultivation_class_no_lesson_normal].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: No class in progress.\nPlease begin a class from Stage 8.5-4.
   PL: Nie trwa żadna lekcja.\nRozpocznij lekcję na etapie 8.5-4.
4. [Wydarzenia i Przepustka [cultivation_class_no_lesson_hard] — tekst] 진행 중인 수업이 없습니다.\n하드 스테이지 8.5-4에서 수업을 시작해 주세요.
   źródło: CultivationEvent.json :: dataList[id=cultivation_class_no_lesson_hard].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: No class in progress.\nPlease begin a class from Stage 8.5-4 in Hard difficulty.
   PL: Nie trwa żadna lekcja.\nRozpocznij lekcję na etapie 8.5-4 (poziom trudny).
5. [Wydarzenia i Przepustka [cultivation_class_hard_open_hint] — tekst] 9장을 클리어하면 하드 수업을 진행할 수 있습니다.
   źródło: CultivationEvent.json :: dataList[id=cultivation_class_hard_open_hint].content
   limit: do 120 znaków
   EN: Clear Canto IX to take classes in the Hard difficulty.
   PL: Po ukończeniu Canto IX możesz prowadzić lekcje na poziomie trudnym.
6. [Wydarzenia i Przepustka [not_playing_xichun_class_node_retry_hard] — tekst] 수업이 종료되었습니다.\n다시 수업을 진행하려면 하드 스테이지 8.5-4로 입장해주시기 바랍니다.
   źródło: CultivationEvent.json :: dataList[id=not_playing_xichun_class_node_retry_hard].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Classes are over.\nPlease enter Stage 8.5-4 in Hard difficulty if you would like to take those Classes again.
   PL: Lekcje dobiegły końca.\nAby rozpocząć je od nowa, wejdź na etap 8.5-4 (poziom trudny).

## Wydarzenia i Przepustka: LimtochessUI
- plik gry: `LimtochessUI.json`

7. [Wydarzenia i Przepustka [limtochess_packselect_rest_desc] — tekst] 팩 새로고침 시 아래 팩 중 하나로 바뀝니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_rest_desc].content
   limit: do 120 znaków
   EN: Reshuffle to replace the current pack with one of the packs below
   PL: Po wymianie trafisz na jeden z poniższych pakietów
8. [Wydarzenia i Przepustka [limtochess_roster_replace_note] — tekst] 현재 도상의 편성 최대 인원({0}명)에 도달하여 {1}명을 제외해야 합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_note].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Current Schema team size limit ({0}) reached. Remove {1} Sinner(s).
   PL: Osiągnięto limit składu w tym schemacie ({0}). Trzeba usunąć: {1}.
9. [Wydarzenia i Przepustka [limtochess_confirm_reward_rest_generic] — tekst] 사용할 수 있는 범용 조각이 남았습니다.\n휴식 보상을 받으면 휴식이 끝나 더 사용할 수 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_reward_rest_generic].content
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You still have Universal Sliver(s) to spend.\nClaiming a Respite reward ends to respite, so you won't be able to spend them here afterward.
   PL: Zostały ci uniwersalne odłamki, których można użyć.\nOdebranie nagrody za odpoczynek kończy go i nie będzie można ich już użyć.
10. [Wydarzenia i Przepustka [limtochess_sync_card_name] — tekst] {0} 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_card_name].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} Uptie {1}
   PL: {0}: synchronizacja {1}. stopnia
11. [Wydarzenia i Przepustka [limtochess_sync_generic_cost] — tekst] · 범용 {0}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_generic_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: · {0} Univ. Sliver(s)
   PL: · Uniwersalne: {0}
12. [Wydarzenia i Przepustka [limtochess_pack_outcome_fill] — tekst] 편성되지 않음 → 동기화 {0}단계로 영입
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_outcome_fill].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unrecruited → Recruit at Uptie {0}
   PL: Spoza składu → werbunek z synchronizacją {0}. stopnia
13. [Wydarzenia i Przepustka [limtochess_pack_outcome_syncup] — tekst] 같은 인격 동기화 {0}단계 → 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_outcome_syncup].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Same ID; Uptie {0} → Uptie {1}
   PL: Ta sama Tożsamość: synchronizacja {0}. stopnia → {1}. stopnia
14. [Wydarzenia i Przepustka [limtochess_pack_outcome_fragment_up] — tekst] 조각 +{0} {1}/{2} → 동기화 {3}단계 → 동기화 {4}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_outcome_fragment_up].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}
   EN: Sliver +{0} {1}/{2} → Uptie {3} → Uptie {4}
   PL: Odłamki +{0} {1}/{2} → synchronizacja {3}. stopnia → {4}. stopnia
15. [Wydarzenia i Przepustka [limtochess_reward_fragment_up] — tekst] 조각 +{0} → 동기화 {1}단계 → 동기화 {2}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_fragment_up].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Sliver +{0} → Uptie {1} → Uptie {2}
   PL: Odłamki +{0} → synchronizacja {1}. stopnia → {2}. stopnia
16. [Wydarzenia i Przepustka [limtochess_start_topcost_block_hint] — tekst] · 코스트 {0} 인격은 {1}명까지
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_topcost_block_hint].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: · Can have up to {1} Cost {0} Identities
   PL: · Tożsamości o Cost {0}: maks. {1}
17. [Wydarzenia i Przepustka [limtochess_start_topcost_hint] — tekst] · 직접 편성은 코스트 {0} 인격 {1}명까지(자동 편성은 제한 없음)
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_topcost_hint].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: · Manual Team can have up to {1} Cost {0} Identities (unlimited for Random Team)
   PL: · W ręcznym składzie Tożsamości o Cost {0}: maks. {1} (skład automatyczny bez limitu)
18. [Wydarzenia i Przepustka [limtochess_sync_cap_unowned_tail] — tekst] · 미보유(동기화 {0}단계 상한)
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_cap_unowned_tail].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: · Not Owned (Uptie Capped at Tier {0})
   PL: · Spoza konta (synchronizacja maks. {0}. stopnia)
19. [Wydarzenia i Przepustka [limtochess_pack_hover_replace] — tekst] 지금 {0} 동기화 {1}단계\n→ 이 카드 동기화 {2}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_hover_replace].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, \n
   EN: {0} at Uptie {1}\n→ Uptie this card to {2}
   PL: Teraz: {0}, synchronizacja {1}. stopnia\n→ ta karta: {2}. stopień
20. [Wydarzenia i Przepustka [limtochess_pack_hover_syncup] — tekst] 지금 같은 인격 동기화 {0}단계\n→ 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_hover_syncup].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n
   EN: Same ID; Uptie {0}\n→ Uptie {1}
   PL: Teraz: ta sama Tożsamość, synchronizacja {0}. stopnia\n→ {1}. stopień
21. [Wydarzenia i Przepustka [limtochess_generic_rule_tail] — tekst] 동기화 {0}단계까지 +1
   źródło: LimtochessUI.json :: dataList[id=limtochess_generic_rule_tail].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: +1 to Uptie {0}
   PL: Do {0}. stopnia synchronizacji: +1
22. [Wydarzenia i Przepustka [limtochess_roster_replace_desc] — tekst] 이번 도상의 편성 상한은 {0}명이며, 영입하면 편성 인격이 총 {1}명이 됩니다.\n제외된 인격은 동기화 단계에 따라 조각 일부가 보관됩니다. 다시 영입하면 보관된 조각이 적용됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_desc].content
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n
   EN: This Schema allows up to {0} Identities on your team. Recruiting will bring your team to {1} Identities.\nRemoved Identities' Slivers are saved based on their Uptie Tier. The saved Slivers will be applied if you recruit the Sinner again.
   PL: Limit składu w tym schemacie: {0}. Po werbunku liczba Tożsamości w składzie wyniesie {1}.\nCzęść odłamków usuniętych Tożsamości, zależnie od stopnia synchronizacji, zostanie zachowana. Po ponownym werbunku zachowane odłamki zostaną zastosowane.
23. [Wydarzenia i Przepustka [limtochess_roominfo_section_packs] — tekst] 승리 보상 : 등장 팩 목록
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_section_packs].content
   limit: do 120 znaków
   EN: Victory Rewards: Available Packs
   PL: Nagroda za wygraną: dostępne pakiety
24. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10516] — tekst] 사완이 없고 다음 턴에 얻을 예정도 없을 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10516].content
   limit: do 150 znaków
   EN: Use a Defense Skill in place of Skill 1 if this unit does not have Serpent Arm and is not set to gain it next turn
   PL: Używa obrony zamiast Umiejętności 1, gdy nie ma Wężowego Ramienia i nie zyska go w następnej turze
25. [Wydarzenia i Przepustka [limtochess_lobby_run_level] — tekst] 인격 레벨 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_lobby_run_level].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: ID Lvl. {0}
   PL: Poziom Tożsamości {0}
26. [Wydarzenia i Przepustka [limtochess_mission_category_title_SCHEMA_CRAFT_BATTLE] — tekst] 전투
   źródło: LimtochessUI.json :: dataList[id=limtochess_mission_category_title_SCHEMA_CRAFT_BATTLE].content
   limit: do 120 znaków
   EN: Combat
   PL: Walka
27. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005013] — tekst] 도상구축 1회 플레이에서 팩 새로고침 5회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005013].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Packs 5 times or more
   PL: Ukończ walkę z bossem schematu 5, odświeżając pakiety co najmniej 5 razy w jednej rozgrywce
28. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005014] — tekst] 도상구축 1회 플레이에서 팩 새로고침 10회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005014].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Packs 10 times or more
   PL: Ukończ walkę z bossem schematu 5, odświeżając pakiety co najmniej 10 razy w jednej rozgrywce
29. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005015] — tekst] 도상구축 1회 플레이에서 팩 새로고침 15회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005015].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Packs 15 times or more
   PL: Ukończ walkę z bossem schematu 5, odświeżając pakiety co najmniej 15 razy w jednej rozgrywce
30. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005017] — tekst] 도상구축 1회 플레이에서 인격 새로고침 5회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005017].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Identities 5 times or more
   PL: Ukończ walkę z bossem schematu 5, odświeżając Tożsamości co najmniej 5 razy w jednej rozgrywce
31. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005018] — tekst] 도상구축 1회 플레이에서 인격 새로고침 10회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005018].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Identities 10 times or more
   PL: Ukończ walkę z bossem schematu 5, odświeżając Tożsamości co najmniej 10 razy w jednej rozgrywce
32. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005019] — tekst] 도상구축 1회 플레이에서 인격 새로고침 15회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005019].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Identities 15 times or more
   PL: Ukończ walkę z bossem schematu 5, odświeżając Tożsamości co najmniej 15 razy w jednej rozgrywce
33. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005020] — tekst] 도상구축 1회 플레이에서 인격 새로고침을 한 번도 하지 않고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005020].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter without Reshuffling Identities even once
   PL: Ukończ walkę z bossem schematu 5, ani razu nie odświeżając Tożsamości w jednej rozgrywce
34. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005025] — tekst] 자동 편성으로 시작한 인격을 교체하지 않고 모두 출전 인원으로 편성하여 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005025].content
   limit: do 180 znaków
   EN: Clear Schema 5 Boss Encounter with the Identities from the starting Randomized Team (not counting Backup Units; incompletable if replaced)
   PL: Ukończ walkę z bossem schematu 5, wystawiając wszystkie Tożsamości z początkowego składu automatycznego, bez ich wymiany
35. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005026] — tekst] [아무도 없는 정류장] 이벤트에서 [버스에 탑승한다.] 선택지를 고르고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005026].content
   limit: do 150 znaków
   EN: Clear Schema 5 Boss Encounter after choosing [Get on the bus.] choice at the [An Empty Bus Stop] Choice Event
   PL: Ukończ walkę z bossem schematu 5 po wyborze [Wsiadasz do autobusu.] w wydarzeniu [Przystanek bez nikogo]
36. [Wydarzenia i Przepustka [mission_ui_condition_tags_401007002] — tekst] 도상구축 1회 플레이에서 인격 1명이 적 30명 이상 처치
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007002].content
   limit: do 120 znaków
   EN: In a single run, defeat at least 30 enemies with the same Identity
   PL: W jednej rozgrywce pokonaj co najmniej 30 wrogów 1 Tożsamością
37. [Wydarzenia i Przepustka [mission_ui_condition_tags_401007003] — tekst] 제 5도상 보스 전투에서 인격 1명이 가한 피해가 아군 전체의 50% 이상인 상태로 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007003].content
   limit: do 170 znaków
   EN: Clear Schema 5 Boss Encounter with a single Identity dealing 50% or more of the total ally damage dealt in the said Encounter
   PL: Ukończ walkę z bossem schematu 5, w której 1 Tożsamość zada co najmniej 50% obrażeń całej drużyny
38. [Wydarzenia i Przepustka [mission_ui_condition_tags_401007004] — tekst] E.G.O 1회 사용으로 적 3명 이상 처치
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007004].content
   limit: do 120 znaków
   EN: Defeat 3 or more enemies with a single E.G.O use
   PL: Pokonaj co najmniej 3 wrogów jednym użyciem E.G.O
39. [Wydarzenia i Przepustka [mission_ui_condition_tags_401007005] — tekst] 제 5도상 보스 전투에서 E.G.O를 5회 이상 사용하고 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007005].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter after using E.G.O 5 or more times
   PL: Ukończ walkę z bossem schematu 5, używając E.G.O co najmniej 5 razy
40. [Wydarzenia i Przepustka [limtochess_card_season] — tekst] SEASON {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_card_season].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: SEASON {0}
   PL: SEASON {0}
41. [Wydarzenia i Przepustka [limtochess_battle_dealmeter_title] — tekst] 가한 피해량
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_dealmeter_title].content
   limit: do 120 znaków
   EN: Damage Tally
   PL: Zadane obrażenia
42. [Wydarzenia i Przepustka [limtochess_battleprep_exit] — tekst] 나가기
   źródło: LimtochessUI.json :: dataList[id=limtochess_battleprep_exit].content
   limit: do 120 znaków
   EN: Exit
   PL: Wyjdź
43. [Wydarzenia i Przepustka [limtochess_confirm_replace_accept] — tekst] 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_replace_accept].content
   limit: do 120 znaków
   EN: Replace
   PL: Wymień
44. [Wydarzenia i Przepustka [limtochess_confirm_replace_decline] — tekst] 취소
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_replace_decline].content
   limit: do 120 znaków
   EN: Cancel
   PL: Anuluj
45. [Wydarzenia i Przepustka [limtochess_tempt_roll_count] — tekst] 주사위 굴림 횟수
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_roll_count].content
   limit: do 120 znaków
   EN: Die Rolls
   PL: Rzuty kością
46. [Wydarzenia i Przepustka [limtochess_option_retry_left_label] — tekst] 남은 횟수
   źródło: LimtochessUI.json :: dataList[id=limtochess_option_retry_left_label].content
   limit: do 120 znaków
   EN: Retries:
   PL: Pozostałe kontynuacje
47. [Wydarzenia i Przepustka [limtochess_packselect_toggle_ego_fragment] — tekst] 조각으로 받기
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_ego_fragment].content
   limit: do 120 znaków
   EN: Receive Slivers
   PL: Weź jako odłamki
48. [Wydarzenia i Przepustka [limtochess_packselect_summary_ego_replace_gain] — tekst] {0} E.G.O 교체 · E.G.O 범용 조각 +{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_replace_gain].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Replace {0}'s E.G.O · Universal E.G.O Sliver +{1}
   PL: {0}: wymiana E.G.O · uniwersalne odłamki E.G.O +{1}
49. [Wydarzenia i Przepustka [limtochess_packselect_summary_ego_fragment] — tekst] {0} E.G.O 유지 · E.G.O 범용 조각 +{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_fragment].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} keeps current E.G.O · Universal E.G.O Sliver +{1}
   PL: {0}: E.G.O bez zmian · uniwersalne odłamki E.G.O +{1}
50. [Wydarzenia i Przepustka [limtochess_confirm_ego_swap_replace] — tekst] 교체하기
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_replace].content
   limit: do 120 znaków
   EN: Replace
   PL: Wymień
51. [Wydarzenia i Przepustka [limtochess_confirm_ego_swap_fragment] — tekst] 조각으로 받기
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_fragment].content
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Wydarzenia i Przepustka [limtochess_confirm_ego_swap_fragment_desc] — tekst] {0}의 E.G.O를 교체하시겠습니까?\n어느 쪽을 골라도 E.G.O 범용 조각 {1}개를 받습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_fragment_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n
   EN: Replace {0}'s E.G.O?\nYou will receive {1} Univ. E.G.O Sliver(s) regardless of your choice.
   PL: Wymienić E.G.O: {0}?\nCokolwiek wybierzesz, otrzymasz uniwersalne odłamki E.G.O: {1}.
53. [Wydarzenia i Przepustka [limtochess_ego_choice_warning_fragment] — tekst] 고르지 않은 E.G.O는 E.G.O 범용 조각으로 받습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_choice_warning_fragment].content
   limit: do 120 znaków
   EN: Unselected E.G.O will be obtained as Univ. E.G.O Sliver(s).
   PL: Niewybrane E.G.O otrzymasz jako uniwersalne odłamki E.G.O.
54. [Wydarzenia i Przepustka [limtochess_notice_ego_fragment_gain] — tekst] E.G.O 범용 조각을 {0}개 얻었습니다. (보유 {1}개)
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_ego_fragment_gain].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Obtained {0} Universal E.G.O Sliver(s). (Owned: {1})
   PL: Uniwersalne odłamki E.G.O: +{0}. (Posiadane: {1})
55. [Wydarzenia i Przepustka [limtochess_rest_egofragment_use] — tekst] E.G.O 환상 해석
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egofragment_use].content
   limit: do 120 znaków
   EN: Threadspin E.G.O
   PL: Interpretacja Anomalii
56. [Wydarzenia i Przepustka [limtochess_rest_egofragment_count] — tekst] E.G.O 범용 조각 {0}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egofragment_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Univ. E.G.O Sliver(s)
   PL: Uniwersalne odłamki E.G.O: {0}
57. [Wydarzenia i Przepustka [limtochess_egogrowth_title] — tekst] E.G.O 환상 해석
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_title].content
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Wydarzenia i Przepustka [limtochess_egogrowth_desc] — tekst] 장착한 E.G.O를 골라 E.G.O 범용 조각으로 환상 해석 단계를 올립니다. 올린 단계는 이번 구축에서만 유지됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_desc].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Select an equipped E.G.O and use Universal E.G.O Slivers to Threadspin it to a higher Tier.\nThreadspun Tier will last only for the duration of this Schemacraft run.
   PL: Wybierz założone E.G.O i podnieś jego etap interpretacji uniwersalnymi odłamkami E.G.O. Podniesiony etap obowiązuje tylko w tej budowie schematu.
59. [Wydarzenia i Przepustka [limtochess_egogrowth_slot_change] — tekst] 환상 해석 {0}단계 ▶ {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_slot_change].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: T.Spin {0} ▶ T. Spin {1}
   PL: Etap interpretacji {0} ▶ {1}
60. [Wydarzenia i Przepustka [limtochess_egogrowth_slot_max] — tekst] 환상 해석 {0}단계 (최고 단계)
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_slot_max].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: T.Spin {0} (Max)
   PL: Etap interpretacji {0} (maksymalny)
61. [Wydarzenia i Przepustka [limtochess_egogrowth_slot_cost] — tekst] E.G.O 범용 조각 {0}개 필요
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_slot_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Need {0} Univ. E.G.O Sliver(s)
   PL: Potrzeba uniwersalnych odłamków E.G.O: {0}
62. [Wydarzenia i Przepustka [limtochess_egogrowth_slot_cost_short] — tekst] E.G.O 범용 조각 {0}개 필요 (부족)
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_slot_cost_short].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Need {0} Univ. E.G.O Sliver(s) (insufficient)
   PL: Potrzeba uniwersalnych odłamków E.G.O: {0} (za mało)
63. [Wydarzenia i Przepustka [limtochess_egogrowth_notice_max] — tekst] 이미 최고 단계입니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_notice_max].content
   limit: do 120 znaków
   EN: Already at max Threadspin.
   PL: Osiągnięto już najwyższy etap.
64. [Wydarzenia i Przepustka [limtochess_egogrowth_notice_short] — tekst] E.G.O 범용 조각이 부족합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_notice_short].content
   limit: do 120 znaków
   EN: Not enough Universal E.G.O Slivers.
   PL: Za mało uniwersalnych odłamków E.G.O.
65. [Wydarzenia i Przepustka [limtochess_egogrowth_confirm] — tekst] 환상 해석
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_confirm].content
   limit: do 120 znaków
   EN: Threadspin
   PL: Interpretacja Anomalii
66. [Wydarzenia i Przepustka [limtochess_egogrowth_close] — tekst] 닫기
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_close].content
   limit: do 120 znaków
   EN: Close
   PL: Zamknij
67. [Wydarzenia i Przepustka [limtochess_notice_ego_rolls_used_up] — tekst] E.G.O 편성 새로고침 횟수를 전부 소모했습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_ego_rolls_used_up].content
   limit: do 120 znaków
   EN: No more E.G.O Reshuffles.
   PL: Wykorzystano wszystkie odświeżenia składu E.G.O.
68. [Wydarzenia i Przepustka [limtochess_ink_start_ego_title] — tekst] E.G.O 자동편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_title].content
   limit: do 120 znaków
   EN: Randomized E.G.O Loadout
   PL: Automatyczny skład E.G.O
69. [Wydarzenia i Przepustka [limtochess_ink_start_ego_cost] — tekst] 코스트 {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Cost {0}/{1}
   PL: Cost {0}/{1}
70. [Wydarzenia i Przepustka [limtochess_ink_start_ego_sub] — tekst] {0} · {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_sub].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} · {1}
   PL: {0} · {1}
71. [Wydarzenia i Przepustka [limtochess_ink_start_ego_kept] — tekst] 영입 시 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_kept].content
   limit: do 120 znaków
   EN: Recruit to Equip
   PL: Założy się po werbunku
72. [Wydarzenia i Przepustka [limtochess_ink_start_ego_reroll] — tekst] E.G.O 새로고침
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_reroll].content
   limit: do 120 znaków
   EN: E.G.O Reshuffle
   PL: Odśwież E.G.O
73. [Wydarzenia i Przepustka [limtochess_ink_start_ego_resource_demand] — tekst] 자원 생성/요구
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_resource_demand].content
   limit: do 120 znaków
   EN: Resource Gen. / Req.
   PL: Zasoby: zysk/koszt
74. [Wydarzenia i Przepustka [limtochess_ink_start_ego_info] — tekst] · E.G.O 자동편성은 {0}코스트 안에서 무작위로 E.G.O가 선택됩니다.\n· E.G.O 새로고침은 첫 편성을 포함해 {1}회까지 할 수 있습니다.\n· 편성하지 않은 수감자의 E.G.O는 해당 수감자를 영입하면 장착됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_info].content
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n
   EN: · Randomized E.G.O Loadout picks E.G.O at random within a Cost limit of {0}.\n· You can hold up to {1} Randomized E.G.O Loadouts, including the first Reshuffle.\n· E.G.O for Sinners not in the Team will be equipped upon recruitment.
   PL: · Automatyczny skład E.G.O losuje E.G.O w ramach limitu Cost {0}.\n· E.G.O można odświeżać maks. {1} razy, licząc pierwszy skład.\n· E.G.O Grzeszników spoza składu zostaną założone po ich zwerbowaniu.
75. [Wydarzenia i Przepustka [limtochess_reward_fragment_syncup] — tekst] 동기화 가능
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_fragment_syncup].content
   limit: do 120 znaków
   EN: Select to Uptie
   PL: Można synchronizować
76. [Wydarzenia i Przepustka [limtochess_ink_start_cost_bonus_info] — tekst] · 제 {0}도상 보너스로, 다음 자동 편성 새로고침은 {1}코스트 안에서 인격이 선택됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_cost_bonus_info].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: · Schema {0} Bonus: Your next Randomized Team Reshuffle will pick Identities at random within a Cost limit of {1}.
   PL: · Premia za schemat {0}: przy następnym odświeżeniu składu automatycznego Tożsamości są losowane w ramach limitu Cost {1}.
77. [Wydarzenia i Przepustka [limtochess_packselect_ego_fragments_label] — tekst] 보유 E.G.O 범용 조각
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_ego_fragments_label].content
   limit: do 120 znaków
   EN: Univ. E.G.O Slivers
   PL: Posiadane uniwersalne odłamki E.G.O
78. [Wydarzenia i Przepustka [limtochess_event_effect_ego_sinner_pick] — tekst] 편성된 인격 1명을 고르고, 그 인격에 맞는 E.G.O 최대 {0}개 중 1개 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_ego_sinner_pick].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Select an Identity in the Team. Then, from up to {0} E.G.O that matches the Identity, select one to equip.
   PL: Wybierz 1 Tożsamość w składzie, a potem załóż 1 z maks. {0} pasujących do niej E.G.O
79. [Wydarzenia i Przepustka [limtochess_event_effect_ego_any_sinner_pick] — tekst] 수감자 1명을 고르고, 해당 수감자의 무작위 E.G.O 최대 {0}개 중 1개 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_ego_any_sinner_pick].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Select a Sinner. Then, from up to {0} randomly selected E.G.O of the Sinner, select one to equip.
   PL: Wybierz 1 Grzesznika, a potem załóż 1 z maks. {0} jego losowych E.G.O
80. [Wydarzenia i Przepustka [limtochess_event_pick_ego_sinner] — tekst] E.G.O를 장착할 인격을 고르세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_ego_sinner].content
   limit: do 120 znaków
   EN: Select the Sinner to equip E.G.O.
   PL: Wybierz Tożsamość, której założyć E.G.O.
81. [Wydarzenia i Przepustka [limtochess_event_pick_ego_any_sinner] — tekst] E.G.O를 받을 수감자를 고르세요. 영입하지 않은 수감자의 E.G.O는 보관했다가 영입하면 장착됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_ego_any_sinner].content
   limit: do 170 znaków
   EN: Select the Sinner to receive the E.G.O. E.G.O for unrecruited Sinners will be stored, and will be equipped once they are recruited.
   PL: Wybierz Grzesznika, który otrzyma E.G.O. E.G.O niezwerbowanych Grzeszników zostanie zachowane i założone po ich werbunku.
82. [Wydarzenia i Przepustka [limtochess_event_pick_ego_store] — tekst] 보관할 E.G.O를 고르세요. 이 수감자를 영입하면 장착됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_ego_store].content
   limit: do 120 znaków
   EN: Select E.G.O to store. Recruiting the respective Sinner will automatically equip it.
   PL: Wybierz E.G.O do zachowania. Założy się po zwerbowaniu tego Grzesznika.
83. [Wydarzenia i Przepustka [limtochess_event_unrecruited_sinner] — tekst] {0} · 미영입
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_unrecruited_sinner].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} · Unrecruited
   PL: {0} · niezwerbowany
84. [Wydarzenia i Przepustka [limtochess_event_unrecruited] — tekst] 미영입
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_unrecruited].content
   limit: do 120 znaków
   EN: Unrecruited
   PL: Niezwerbowany
85. [Wydarzenia i Przepustka [limtochess_event_ego_sinner_desc] — tekst] 이 인격의 키워드에 맞는 E.G.O를 먼저 제시합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_sinner_desc].content
   limit: do 120 znaków
   EN: Suggests the E.G.O that matches this Identity's Keyword(s).
   PL: Najpierw proponuje E.G.O pasujące do słów kluczowych tej Tożsamości.
86. [Wydarzenia i Przepustka [limtochess_event_ego_equip_now_desc] — tekst] 선택한 E.G.O를 바로 장착합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_equip_now_desc].content
   limit: do 120 znaków
   EN: Immediately equips the selected E.G.O.
   PL: Od razu zakłada wybrane E.G.O.
87. [Wydarzenia i Przepustka [limtochess_event_ego_store_desc] — tekst] {0} · 미영입\n영입할 때 장착합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_store_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0} Unrecruited\nEquips upon recruitment.
   PL: {0} · niezwerbowany\nZałoży się po werbunku.
88. [Wydarzenia i Przepustka [limtochess_event_ego_store_equip_desc] — tekst] 선택 시 보관하고, 이 수감자를 영입하면 {0} 칸에 장착합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_store_equip_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Select to store. Recruit the Sinner to equip it in the {0} slot.
   PL: Po wybraniu E.G.O zostanie zachowane, a po zwerbowaniu Grzesznika trafi do slotu {0}.
89. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_ego_sinner_pick] — tekst] 인격 맞춤 E.G.O 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_ego_sinner_pick].content
   limit: do 120 znaków
   EN: Equip E.G.O that matches the Identity
   PL: Załóż E.G.O pasujące do Tożsamości
90. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_ego_any_sinner_pick] — tekst] 수감자 지정 E.G.O 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_ego_any_sinner_pick].content
   limit: do 120 znaków
   EN: Select Sinner to equip E.G.O
   PL: Załóż E.G.O wybranemu Grzesznikowi
91. [Wydarzenia i Przepustka [limtochess_rest_egoexchange_use] — tekst] 인격 범용 조각 교환
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_use].content
   limit: do 120 znaków
   EN: Exchange for Univ. ID Slivers
   PL: Wymień na uniwersalne odłamki Tożsamości
92. [Wydarzenia i Przepustka [limtochess_rest_egoexchange_rate] — tekst] E.G.O 조각 {0}개 → 인격 1개
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_rate].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} E.G.O Sliver(s) → 1 ID Sliver
   PL: Odłamki E.G.O: {0} → 1 odłamek Tożsamości
93. [Wydarzenia i Przepustka [limtochess_rest_egoexchange_title] — tekst] 인격 범용 조각 교환
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_title].content
   limit: do 120 znaków
   EN: Exchange for Universal ID Slivers
   PL: Wymiana na uniwersalne odłamki Tożsamości
94. [Wydarzenia i Przepustka [limtochess_rest_egoexchange_confirm] — tekst] E.G.O 범용 조각 {0}개를 인격 범용 조각 {1}개로 바꿉니다.\nE.G.O 범용 조각 {2} → {3}\n인격 범용 조각 {4} → {5}\n바꾼 조각은 되돌릴 수 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_confirm].content
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}, {5}, \n
   EN: Convert {0} Universal E.G.O Slivers into {1} Universal ID Slivers.\nUniversal E.G.O Slivers {2} → {3}\nUniversal ID Slivers {4} → {5}\nSlivers, once converted, cannot be converted back.
   PL: Wymienisz uniwersalne odłamki E.G.O ({0}) na uniwersalne odłamki Tożsamości ({1}).\nUniwersalne odłamki E.G.O {2} → {3}\nUniwersalne odłamki Tożsamości {4} → {5}\nWymiany nie można cofnąć.
95. [Wydarzenia i Przepustka [limtochess_rest_egoexchange_short] — tekst] E.G.O 범용 조각이 {0}개 이상 있어야 교환할 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_short].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Need {0}+ Universal E.G.O Slivers to exchange.
   PL: Do wymiany potrzeba co najmniej {0} uniwersalnych odłamków E.G.O.
96. [Wydarzenia i Przepustka [limtochess_rest_egoexchange_unavailable] — tekst] 지금은 교환할 수 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_unavailable].content
   limit: do 120 znaków
   EN: Cannot be exchanged at this moment.
   PL: Teraz nie można dokonać wymiany.
97. [Wydarzenia i Przepustka [limtochess_rest_egoexchange_count] — tekst] {0} / {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} / {1}
   PL: {0} / {1}
98. [Wydarzenia i Przepustka [limtochess_rest_egoexchange_minus] — tekst] −
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_minus].content
   limit: do 120 znaków
   EN: −
   PL: -
99. [Wydarzenia i Przepustka [limtochess_rest_egoexchange_plus] — tekst] +
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_plus].content
   limit: do 120 znaków
   EN: +
   PL: +
100. [Wydarzenia i Przepustka [limtochess_egogrowth_desc_stored] — tekst] 장착하거나 보관 중인 E.G.O를 골라 E.G.O 범용 조각으로 환상 해석 단계를 올립니다. 보관 중인 E.G.O는 그 수감자를 영입하면 올린 단계로 장착됩니다. 올린 단계는 이번 구축에서만 유지됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_desc_stored].content
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Select an equipped or stored E.G.O, and use Universal E.G.O Slivers to Threadspin it to a higher Tier. Upon recruitment, the respective Sinner will equip the E.G.O at the Threadspun Tier.\nThreadspun Tier will last only for the duration of this Schemacraft run.
   PL: Wybierz założone lub zachowane E.G.O i podnieś jego etap interpretacji uniwersalnymi odłamkami E.G.O. Zachowane E.G.O zostanie założone z podniesionym etapem po zwerbowaniu Grzesznika. Podniesiony etap obowiązuje tylko w tej budowie schematu.
101. [Wydarzenia i Przepustka [limtochess_egogrowth_slot_stored] — tekst] {0} · 보관 중
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_slot_stored].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} · Stored
   PL: {0} · zachowane
102. [Wydarzenia i Przepustka [limtochess_report_retry_button_label] — tekst] 재도전
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_retry_button_label].content
   limit: do 120 znaków
   EN: Retry
   PL: Spróbuj ponownie
103. [Wydarzenia i Przepustka [limtochess_report_retry_button_count] — tekst] (남은 횟수 <color=#6F87FF>{0}</color>)
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_retry_button_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#6F87FF>, </color>, {0}
   EN: (Remaining: <color=#6F87FF>{0}</color>)
   PL: (pozostało: <color=#6F87FF>{0}</color>)
104. [Wydarzenia i Przepustka [limtochess_event_ego_full_slot_desc] — tekst] {0} 칸이 차 있습니다.\nE.G.O 범용 조각 {1}개를 받습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_full_slot_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n
   EN: {0} slot already filled.\nSelect to receive {1} Universal E.G.O Sliver.
   PL: Slot {0} jest zajęty.\nOtrzymujesz uniwersalne odłamki E.G.O: {1}.
105. [Wydarzenia i Przepustka [limtochess_event_ego_full_store_desc] — tekst] {0} 보관 칸이 차 있습니다.\nE.G.O 범용 조각 {1}개를 받습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_full_store_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n
   EN: {0} storage slot already filled.\nSelect to receive {1} Universal E.G.O Sliver.
   PL: Slot przechowywania {0} jest zajęty.\nOtrzymujesz uniwersalne odłamki E.G.O: {1}.
106. [Wydarzenia i Przepustka [limtochess_event_ego_held_tier_up_desc] — tekst] 이미 가진 E.G.O입니다.\n환상 해석 단계가 1 오릅니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_held_tier_up_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You already have this E.G.O.\nSelect to Threadspin by 1 Tier.
   PL: Masz już to E.G.O.\nEtap interpretacji wzrasta o 1.
107. [Wydarzenia i Przepustka [limtochess_event_ego_held_max_desc] — tekst] 이미 가진 E.G.O이고 최고 단계입니다.\nE.G.O 범용 조각 {0}개를 받습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_held_max_desc].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n
   EN: You already have this E.G.O, and it is at max Threadspin.\nSelect to receive {1} Universal E.G.O Sliver.
   PL: Masz już to E.G.O na najwyższym etapie.\nOtrzymujesz uniwersalne odłamki E.G.O: {0}.
108. [Wydarzenia i Przepustka [limtochess_event_ego_held_max_none_desc] — tekst] 이미 가진 E.G.O이고 최고 단계입니다.\n받는 것이 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_held_max_none_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You already have this E.G.O, and it is at max Threadspin.\nSelect to receive nothing.
   PL: Masz już to E.G.O na najwyższym etapie.\nNic nie otrzymujesz.
109. [Wydarzenia i Przepustka [limtochess_confirm_ego_kept_equip] — tekst] 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_kept_equip].content
   limit: do 120 znaków
   EN: Equip
   PL: Załóż
110. [Wydarzenia i Przepustka [limtochess_confirm_ego_kept_store] — tekst] 보관
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_kept_store].content
   limit: do 120 znaków
   EN: Store
   PL: Zachowaj
111. [Wydarzenia i Przepustka [limtochess_confirm_ego_swap_choice_desc] — tekst] {0}의 E.G.O를 교체하시겠습니까?\n· 교체하기 : {1} '{2}' · '{3}' → E.G.O 범용 조각 {4}개\n· 조각으로 받기 : {1} '{3}' · '{2}' → E.G.O 범용 조각 {4}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_choice_desc].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}, \n
   EN: Replace {0}'s E.G.O?\n · Replacing: {1} "{2}", convert "{3}" into {4} Universal E.G.O Sliver(s)\n · Receive
   PL: Wymienić E.G.O: {0}?\n· Wymiana: {1} ‘{2}’ · ‘{3}’ → odłamki E.G.O: {4}\n· Odłamki: {1} ‘{3}’ · ‘{2}’ → odłamki E.G.O: {4}
112. [Wydarzenia i Przepustka [limtochess_ink_start_reroll_cost] — tekst] 보너스 COST +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_reroll_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Bonus COST +{0}
   PL: Premia COST +{0}
113. [Wydarzenia i Przepustka [limtochess_packselect_summary_ego_extra_fragment] — tekst] {0} E.G.O 조각으로 받기 · E.G.O 범용 조각 +{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_extra_fragment].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Receive as {0}'s E.G.O Slivers · Universal E.G.O Sliver +{1}
   PL: {0}: weź jako odłamki E.G.O · uniwersalne odłamki E.G.O +{1}
114. [Wydarzenia i Przepustka [limtochess_ink_start_ego_cost_label] — tekst] 코스트
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_cost_label].content
   limit: do 120 znaków
   EN: Cost
   PL: Cost
115. [Wydarzenia i Przepustka [limtochess_ink_start_ego_cost_value] — tekst] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_cost_value].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}/{1}
   PL: {0}/{1}
116. [Wydarzenia i Przepustka [limtochess_rest_egofragment_label] — tekst] E.G.O 범용 조각
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egofragment_label].content
   limit: do 120 znaków
   EN: Univ. E.G.O Sliver
   PL: Uniwersalne odłamki E.G.O
117. [Wydarzenia i Przepustka [limtochess_confirm_ego_swap_keep] — tekst] 취소
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_keep].content
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Wydarzenia i Przepustka [limtochess_confirm_ego_swap_pack_desc] — tekst] {0}의 E.G.O를 교체하시겠습니까?\n· 교체하기 : {1} '{2}' · '{3}' → E.G.O 범용 조각 {4}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_pack_desc].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}, \n
   EN: Replace {0}'s E.G.O?\n · Replacing: {1} "{2}", convert "{3}" into {4} Universal E.G.O Sliver(s)
   PL: Wymienić E.G.O: {0}?\n· Wymień: {1} ‘{2}’ · ‘{3}’ → uniwersalne odłamki E.G.O: {4}
119. [Wydarzenia i Przepustka [limtochess_elite_fragments_label_generic] — tekst] 보유 범용 조각
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fragments_label_generic].content
   limit: do 120 znaków
   EN: Univ. Slivers
   PL: Posiadane uniwersalne odłamki
120. [Wydarzenia i Przepustka [limtochess_notice_generic_fragment_gain] — tekst] 범용 조각을 {0}개 얻었습니다. (보유 {1}개)
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_generic_fragment_gain].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Obtained {0} Universal Slivers. (Owned: {1})
   PL: Uniwersalne odłamki: +{0}. (Posiadane: {1})
121. [Wydarzenia i Przepustka [limtochess_packselect_ego_fragments_gain] — tekst] +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_ego_fragments_gain].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: +{0}
   PL: +{0}
122. [Wydarzenia i Przepustka [limtochess_packselect_toggle_ego_fragment_count] — tekst] E.G.O 조각 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_ego_fragment_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: E.G.O Sliver +{0}
   PL: Odłamki E.G.O +{0}
123. [Wydarzenia i Przepustka [limtochess_rest_egoexchange_generic_label] — tekst] 인격 범용 조각
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_generic_label].content
   limit: do 120 znaków
   EN: Univ. ID Sliver
   PL: Uniwersalne odłamki Tożsamości
124. [Wydarzenia i Przepustka [limtochess_rest_egoexchange_notice] — tekst] ※ 바꾼 조각은 되돌릴 수 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_notice].content
   limit: do 120 znaków
   EN: ※ Converted Sliver cannot be reverted.
   PL: ※ Wymiany odłamków nie można cofnąć.
125. [Wydarzenia i Przepustka [limtochess_ink_pass_claim_all] — tekst] 일괄 수령
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_claim_all].content
   limit: do 120 znaków
   EN: Claim All
   PL: Odbierz wszystko
126. [Wydarzenia i Przepustka [limtochess_egogrowth_desc_sinner] — tekst] E.G.O 환상해석을 진행할 수감자를 선택해 주세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_desc_sinner].content
   limit: do 120 znaków
   EN: Select a Sinner for E.G.O Threadspin.
   PL: Wybierz Grzesznika do interpretacji Anomalii.
127. [Wydarzenia i Przepustka [limtochess_egogrowth_back] — tekst] 수감자 선택으로
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_back].content
   limit: do 120 znaków
   EN: To Sinner Selection
   PL: Do wyboru Grzesznika
128. [Wydarzenia i Przepustka [limtochess_egogrowth_sinner_head] — tekst] {0}의 E.G.O 환상해석을 진행합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_sinner_head].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Threadspin {0}'s E.G.O.
   PL: Interpretacja Anomalii: {0}.
129. [Wydarzenia i Przepustka [limtochess_egogrowth_cancel] — tekst] 취소
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_cancel].content
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [Wydarzenia i Przepustka [limtochess_egogrowth_ok] — tekst] 확인
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_ok].content
   limit: do 120 znaków
   EN: Confirm
   PL: Potwierdź
131. [Wydarzenia i Przepustka [limtochess_egogrowth_current_deck] — tekst] 현재 편성 확인
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_current_deck].content
   limit: do 120 znaków
   EN: Review Current Team
   PL: Sprawdź obecny skład
132. [Wydarzenia i Przepustka [limtochess_sideview_focus_badge] — tekst] 포커스: {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_sideview_focus_badge].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Focusing: {0}
   PL: Fokus: {0}

## Wydarzenia i Przepustka: ProjectGSSpeech
- plik gry: `ProjectGSSpeech.json`

133. [Wydarzenia i Przepustka [project_gs_speech_lesson_start_1] — tekst] 시작하자.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_start_1].content
   limit: do 120 znaków
   EN: <size=38>Let's get started.</size>
   PL: Zaczynajmy.
134. [Wydarzenia i Przepustka [project_gs_speech_lesson_start_2] — tekst] 뭐해? 나 먼저 간다?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_start_2].content
   limit: do 120 znaków
   EN: <size=38>What are you waiting for? I'm going on ahead.</size>
   PL: No co jest? Idę bez ciebie!
135. [Wydarzenia i Przepustka [project_gs_speech_lesson_start_3] — tekst] ... 준비됐어.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_start_3].content
   limit: do 120 znaków
   EN: <size=38>... I'm ready.</size>
   PL: … Jestem gotowa.
136. [Wydarzenia i Przepustka [project_gs_speech_middle_test_start] — tekst] ...이젠 증명해야 할 시간이야.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_middle_test_start].content
   limit: do 120 znaków
   EN: <size=38>... Time to prove myself.</size>
   PL: …Teraz pora się sprawdzić.
137. [Wydarzenia i Przepustka [project_gs_speech_condition_highest] — tekst] 머리가 맑네...! 뭔가 집중이 잘 될 것 같아.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_condition_highest].content
   limit: do 120 znaków
   EN: <size=38>I'm feeling pretty clear-headed today... So ready to get learning!</size>
   PL: Ale mam dziś jasno w głowie…! Czuję, że dobrze się skupię.
138. [Wydarzenia i Przepustka [project_gs_speech_condition_medium] — tekst] 오늘 수업은 뭐야?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_condition_medium].content
   limit: do 120 znaków
   EN: <size=38>Yeah, what's on the agenda?</size>
   PL: Jaka dziś lekcja?
139. [Wydarzenia i Przepustka [project_gs_speech_condition_low] — tekst] 좀 피곤한데... 빨리 빨리 하자.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_condition_low].content
   limit: do 120 znaków
   EN: <size=38>I'm pooped... Let's get this over with.</size>
   PL: Trochę jestem zmęczona… Szybciutko, szybciutko.
140. [Wydarzenia i Przepustka [project_gs_speech_condition_lowest] — tekst] ...꼭 해야 해?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_condition_lowest].content
   limit: do 120 znaków
   EN: <size=38>... Do I <i>have</i> to go to class?</size>
   PL: …Czy to naprawdę konieczne?
141. [Wydarzenia i Przepustka [project_gs_speech_condition_forced_lowest] — tekst] ...수업 들을 기분 아니야.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_condition_forced_lowest].content
   limit: do 120 znaków
   EN: <size=38>... I'm not in the mood for classes.</size>
   PL: …Nie mam nastroju na lekcje.
142. [Wydarzenia i Przepustka [project_gs_speech_chat_1] — tekst] 어렸을 때 스승 중 한명은 흰 수염 지긋한 노인이었어. 가끔 문제를 다 맞추면 계피사탕을 하나씩 줬는데 그땐 먹기 싫어서 베개 아래에 숨겼지. 진짜 눅눅하고 맛없었거든. 근데 요즘은... 가끔 그 맛이 생각나네.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_chat_1].content
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <size=28>Among my childhood tutors was a master so old that his beard was all wispy and white. He sometimes gave me a cinnamon candy as a treat for getting a perfect score on one of his quizzes, but I'd hide it under my pillow instead of eating it. It didn't taste any good, and it was always melty, too.\nBut lately... I don't know. I find myself thinking back to that candy.</size>
   PL: Jednym z moich nauczycieli w dzieciństwie był staruszek z długą białą brodą. Czasem, gdy rozwiązałam wszystkie zadania, dawał mi cynamonowego cukierka. Wtedy nie chciałam go jeść i chowałam pod poduszką. Był naprawdę rozmiękły i niedobry. Ale ostatnio… czasem przypomina mi się ten smak.
143. [Wydarzenia i Przepustka [project_gs_speech_chat_2] — tekst] 진짜 학교는 어떤 느낌일까? ...아, 지금이 별로라는 얘기는 아니야.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_chat_2].content
   limit: do 120 znaków
   EN: <size=38>I wonder what the real schools are like. ... Ah, that wasn't a knock against you guys.</size>
   PL: Ciekawe, jak to jest w prawdziwej szkole? …A, nie mówię, że teraz jest źle.
144. [Wydarzenia i Przepustka [project_gs_speech_chat_3] — tekst] 수업이 마무리되면 너희는 다음 목적지로 떠나는거지? 아... 아쉽기는 무슨! 이 빈대들 언제 떠나려나 싶어서 물어본 거야! 다른 뜻 없어!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_chat_3].content
   limit: do 230 znaków
   EN: <size=30>You'll be moving on to your next destination once the classes are over, aren't you? Sad—sad to see you go? Nonsense! I can't <i>wait</i> for you stubborn bedbugs to get out of my hair!</size>
   PL: Kiedy skończą się lekcje, ruszacie w dalszą drogę? Ach… jaka tam szkoda! Pytam, bo zastanawiam się, kiedy wy, pluskwy, wreszcie się stąd wyniesiecie! Nic więcej!
145. [Wydarzenia i Przepustka [project_gs_speech_neglect] — tekst] ...이따가 말해. 차 마시는 중이니까.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_neglect].content
   limit: do 120 znaków
   EN: <size=38>... Not now. It's my tea time.</size>
   PL: …Powiesz później. Piję herbatę.
146. [Wydarzenia i Przepustka [project_gs_speech_continuous_click] — tekst] 야! 그만 귀찮게 해! 스승이면 스승답게 굴어야 하는 거 아냐??
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_continuous_click].content
   limit: do 120 znaków
   EN: <size=38>Stop that! Quit bugging me, okay?! Aren't teachers supposed to be more mature than this?!</size>
   PL: Ej! Przestań mi zawracać głowę! Jak się jest nauczycielem, to wypada się zachowywać jak nauczyciel, nie??
147. [Wydarzenia i Przepustka [project_gs_speech_stats_wisdom_800] — tekst] 지혜로운 사람은 흔들리지 않아.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_stats_wisdom_800].content
   limit: do 120 znaków
   EN: <size=38>The wise are unshaken.</size>
   PL: Mądry się nie chwieje.
148. [Wydarzenia i Przepustka [project_gs_speech_stats_courage_800] — tekst] 용기 있는 자는 두려워하지 않지.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_stats_courage_800].content
   limit: do 120 znaków
   EN: <size=38>The brave are unafraid.</size>
   PL: Odważny się nie lęka.
149. [Wydarzenia i Przepustka [project_gs_speech_stats_benevolence_800] — tekst] 어진 사람은 근심이 없어.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_stats_benevolence_800].content
   limit: do 120 znaków
   EN: <size=38>The benevolent are untroubled.</size>
   PL: Kto ma w sobie człowieczeństwo, nie zna trosk.
150. [Wydarzenia i Przepustka [project_gs_speech_stats_all_800] — tekst] ...나쁘지 않은 스승들이네.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_stats_all_800].content
   limit: do 120 znaków
   EN: <size=38>... You're not half bad as teachers, you know that?</size>
   PL: …Nie najgorsi z was nauczyciele.
151. [Wydarzenia i Przepustka [project_gs_speech_stats_all_850] — tekst] 기대도 안 했는데 덕분에 많이 배웠어. ...고마워.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_stats_all_850].content
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <size=30>I'd be lying if I said I was expecting anything substantial to come of this, but I really learned a lot from you guys.\n... Thanks.</size>
   PL: Nawet się tego nie spodziewałam, a tyle się dzięki wam nauczyłam. …Dziękuję.
152. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_start_1] — tekst] 주, 준비됐어요!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_start_1].content
   limit: do 120 znaków
   EN: <size=38>R-ready!</size>
   PL: J-jestem gotowy!
153. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_start_2] — tekst] 자... 잠깐만요! 같이 가요!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_start_2].content
   limit: do 120 znaków
   EN: <size=38>W-wait up! Wait for me!</size>
   PL: Z-zaraz! Idźmy razem!
154. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_start_3] — tekst] 후. 해볼게요...!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_start_3].content
   limit: do 120 znaków
   EN: <size=38>Phew. Okay... I'll try!</size>
   PL: Uff. Spróbuję…!
155. [Wydarzenia i Przepustka [project_gs_speech_sinclair_middle_test_start] — tekst] 함께할 순 없지만... 응원할게요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_middle_test_start].content
   limit: do 120 znaków
   EN: <size=38>I can't go with you, but... I'll be cheering you on.</size>
   PL: Nie mogę iść z państwem… ale będę kibicować.
156. [Wydarzenia i Przepustka [project_gs_speech_sinclair_condition_highest] — tekst] 오늘따라 몸이 가벼운데요?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_condition_highest].content
   limit: do 120 znaków
   EN: <size=38>Huh. I feel really light on my feet today.</size>
   PL: Dziś czuję się jakoś wyjątkowo lekko!
157. [Wydarzenia i Przepustka [project_gs_speech_sinclair_condition_medium] — tekst] 오늘 수업은 어떤 건가요?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_condition_medium].content
   limit: do 120 znaków
   EN: <size=38>So, what are we learning today?</size>
   PL: Jaka dziś będzie lekcja?
158. [Wydarzenia i Przepustka [project_gs_speech_sinclair_condition_low] — tekst] 피로가 좀 쌓였나봐요... 하하...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_condition_low].content
   limit: do 120 znaków
   EN: <size=38>I guess all those classes are catching up with me... Haha...</size>
   PL: Chyba trochę się nazbierało zmęczenia… Cha, cha…
159. [Wydarzenia i Przepustka [project_gs_speech_sinclair_condition_lowest] — tekst] 오늘은... 쉬는 게 어떨까요...?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_condition_lowest].content
   limit: do 120 znaków
   EN: <size=38>Do you think... maybe we could take today off?</size>
   PL: Może… dzisiaj odpoczniemy…?
160. [Wydarzenia i Przepustka [project_gs_speech_sinclair_chat_1] — tekst] 복도에서 가끔 웨이 씨와 자공 씨를 마주치는데, 그건... 살아있는 사람의 얼굴이 아니었어요... 대체 무슨 일이길래 그런 표정이 나온 걸까요...?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_chat_1].content
   limit: do 270 znaków
   EN: <size=30>I run into Mister Wei and Miss Zigong in the hall sometimes. And every time I do, they have this faraway look on their faces... almost like dead men walking. What do you think's going on with those two...?</size>
   PL: Czasem mijam na korytarzu pana Weia i panią Zigong, a to… to nie były twarze żywych ludzi… Co takiego mogło się stać, że mają takie miny…?
161. [Wydarzenia i Przepustka [project_gs_speech_sinclair_chat_2] — tekst] 학교에 다닐 때는 공부가 재밌다고 생각해 본 적은 없는데... 이번엔 꽤 재밌는 것 같아요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_chat_2].content
   limit: do 160 znaków
   EN: <size=38>Back in school, I don't think I ever once thought studying was fun... but I'm actually having a pretty good time here.</size>
   PL: W szkole nigdy nie myślałem, że nauka może być ciekawa… ale tym razem jest całkiem ciekawie.
162. [Wydarzenia i Przepustka [project_gs_speech_sinclair_chat_3] — tekst] 그러고보니 수업 순서는 무슨 기준으로 정해지는 걸까요? ...관리자 님은 혹시 아세요?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_chat_3].content
   limit: do 130 znaków
   EN: <size=38>Come to think of it, how do they decide which class we take next? ... Do you know how, Manager?</size>
   PL: Swoją drogą, według czego ustala się kolejność lekcji? …Może pan wie, Kierowniku?
163. [Wydarzenia i Przepustka [project_gs_speech_sinclair_neglect] — tekst] ...! 아... 안 졸았어요! 그냥 좀 생각할 게... 있어서.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_neglect].content
   limit: do 120 znaków
   EN: <size=38>Ah! I wasn't dozing off! I just... had something on my mind.</size>
   PL: …! A… Nie spałem! Po prostu… miałem coś do przemyślenia.
164. [Wydarzenia i Przepustka [project_gs_speech_sinclair_continuous_click] — tekst] 이... 이것도 학교 폭력이에요...!  어... 생각해보니 엄밀히 따지면 여긴 회사니까... 사내 폭력이 맞을까요...?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_continuous_click].content
   limit: do 160 znaków
   EN: <size=38>H-hey, that counts as school bullying...! Oh, but... we're at work, technically... Does that make it workplace bullying?</size>
   PL: T… to też jest przemoc w szkole…! Hm… chociaż właściwie jesteśmy w firmie… więc to chyba przemoc w pracy…?
165. [Wydarzenia i Przepustka [project_gs_speech_sinclair_stats_wisdom_800] — tekst] 알고 있다면 흔들리지 않을 거예요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_stats_wisdom_800].content
   limit: do 120 znaków
   EN: <size=38>If I understand what I'm doing, I can stop second-guessing myself.</size>
   PL: Kiedy się wie, człowiek się nie chwieje.
166. [Wydarzenia i Przepustka [project_gs_speech_sinclair_stats_courage_800] — tekst] 이제는 두려워도... 한걸음 나아갈 수 있어요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_stats_courage_800].content
   limit: do 120 znaków
   EN: <size=38>I know I can take a step forward now... Even when I'm scared.</size>
   PL: Teraz, nawet gdy się boję… potrafię zrobić krok naprzód.
167. [Wydarzenia i Przepustka [project_gs_speech_sinclair_stats_benevolence_800] — tekst] 앎과 어짐은 다르니까...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_stats_benevolence_800].content
   limit: do 120 znaków
   EN: <size=38>To be knowledgeable and to be virtuous are different things, so...</size>
   PL: Bo wiedzieć to nie to samo, co być prawym…
168. [Wydarzenia i Przepustka [project_gs_speech_sinclair_stats_all_800] — tekst] 확실히... 전과는 달라진 것 같아요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_stats_all_800].content
   limit: do 120 znaków
   EN: <size=38>I think I really have changed... I can tell now.</size>
   PL: Naprawdę… chyba jestem inny niż przedtem.
169. [Wydarzenia i Przepustka [project_gs_speech_sinclair_stats_all_850] — tekst] 여기까지 온 건... 역시 여러분들 덕분이겠죠... 감사합니다.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_stats_all_850].content
   limit: do 120 znaków
   EN: <size=38>I wouldn't have made it this far without all of you, would I...? Thank you, everyone.</size>
   PL: Dotarłem aż tu… to jednak na pewno zasługa państwa… Dziękuję.
170. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_1_critical_success] — tekst] 이제 외면하지 않겠어.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_1_critical_success].content
   limit: do 120 znaków
   EN: <size=38>I won't keep my inner self buried anymore.</size>
   PL: Nie będę już odwracać wzroku.
171. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_1_success] — tekst] 그래, 할 말은 해야해.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_1_success].content
   limit: do 120 znaków
   EN: <size=38>Yeah. When something needs to be said, I'll speak up.</size>
   PL: No właśnie, co trzeba powiedzieć, to trzeba powiedzieć.
172. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_1_normal] — tekst] 그때는 그랬었지...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_1_normal].content
   limit: do 120 znaków
   EN: <size=38>Guess I used to be like that, back then...</size>
   PL: Wtedy tak właśnie było…
173. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_1_failure] — tekst] ...내가 이렇게 생겼다고?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_1_failure].content
   limit: do 120 znaków
   EN: <size=38>... <i>This</i> is how my reflection's supposed to look?</size>
   PL: …To ja tak wyglądam?
174. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_1_critical_failure] — tekst] 이건... 누구일까...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_1_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>I don't... recognize you...</size>
   PL: Kto to… jest…
175. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_2_critical_success] — tekst] 이게 진짜 되네?!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_2_critical_success].content
   limit: do 120 znaków
   EN: <size=38>Huh! Didn't think that'd actually work!</size>
   PL: To naprawdę działa?!
176. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_2_success] — tekst] 이런 방식이구나.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_2_success].content
   limit: do 120 znaków
   EN: <size=38>So that's the mechanism.</size>
   PL: A więc to tak się robi.
177. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_2_normal] — tekst] 흠, 알 것 같아.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_2_normal].content
   limit: do 120 znaków
   EN: <size=38>Hmm, I think I get it.</size>
   PL: Hm, chyba rozumiem.
178. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_2_failure] — tekst] 다시 봐야겠어.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_2_failure].content
   limit: do 120 znaków
   EN: <size=38>I'm... going to have to get another look at that.</size>
   PL: Muszę to jeszcze raz obejrzeć.
179. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_2_critical_failure] — tekst] 무슨 말인지...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_2_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>I... what...?</size>
   PL: O czym to…
180. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_3_critical_success] — tekst] 판타지아!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_3_critical_success].content
   limit: do 120 znaków
   EN: <size=38>FANTASIA!</size>
   PL: Fantasia!
181. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_3_success] — tekst] 여기서 끊는 게 어딨어!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_3_success].content
   limit: do 120 znaków
   EN: <size=38>The heck? You can't leave us hanging like this!</size>
   PL: Kto to widział przerywać w takim miejscu!
182. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_3_normal] — tekst] 그래서 그랬구나...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_3_normal].content
   limit: do 120 znaków
   EN: <size=38>I get it now...</size>
   PL: Aha, więc to dlatego…
183. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_3_failure] — tekst] 뭐, 다 재미있을 순 없지.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_3_failure].content
   limit: do 120 znaków
   EN: <size=38>Eh, can't be all exciting.</size>
   PL: No cóż, nie wszystko może być ciekawe.
184. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_3_critical_failure] — tekst] 애들 구연동화도 아니고.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_3_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>What is this, a children's theater production?</size>
   PL: To nie bajeczki dla dzieci.
185. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_4_critical_success] — tekst] 응, 잊지 못할 모험이었어.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_4_critical_success].content
   limit: do 120 znaków
   EN: <size=38>Same. I'll never forget this adventure.</size>
   PL: Tak, to była niezapomniana przygoda.
186. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_4_success] — tekst] ...! 됐다! 판정 통과!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_4_success].content
   limit: do 120 znaków
   EN: <size=38>...! Got it! Passed the check!</size>
   PL: …! Jest! Test zdany!
187. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_4_normal] — tekst] 큼...나쁘지 않네.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_4_normal].content
   limit: do 120 znaków
   EN: <size=38>*cough* It was... a decent session.</size>
   PL: Khm… Nie najgorzej.
188. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_4_failure] — tekst] 뭐야! 이게 왜 여기서 나와!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_4_failure].content
   limit: do 120 znaków
   EN: <size=38>Agh! What the hell, why is it here?!</size>
   PL: Co jest! Skąd to się tu wzięło!
189. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_4_critical_failure] — tekst] 차라리 산책이나 할 걸.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_4_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>Going for a walk would've been more interesting.</size>
   PL: Już lepiej było iść na spacer.
190. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_5_critical_success] — tekst] 이제 이해가 되네.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_5_critical_success].content
   limit: do 120 znaków
   EN: <size=38>I understand now.</size>
   PL: Teraz rozumiem.
191. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_5_success] — tekst] 잘 판단해야겠어.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_5_success].content
   limit: do 120 znaków
   EN: <size=38>I'll have to be careful with my judgments.</size>
   PL: Trzeba będzie dobrze ocenić sytuację.
192. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_5_normal] — tekst] 어떻게 해야 했을까...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_5_normal].content
   limit: do 120 znaków
   EN: <size=38>I wonder what they could've done...</size>
   PL: Jak należało postąpić…
193. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_5_failure] — tekst] 뭐? 그런 걸 어떻게 먹어?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_5_failure].content
   limit: do 120 znaków
   EN: <size=38>What? How could anyone eat something like that?</size>
   PL: Co? Jak można coś takiego jeść?
194. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_5_critical_failure] — tekst] ...안울거든.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_5_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>... I'm not crying.</size>
   PL: …Wcale nie płaczę.
195. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_6_critical_success] — tekst] 이정도는 뻔하지.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_6_critical_success].content
   limit: do 120 znaków
   EN: <size=38>Easy-peasy.</size>
   PL: To przecież oczywiste.
196. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_6_success] — tekst] 꽤 어려웠어.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_6_success].content
   limit: do 120 znaków
   EN: <size=38>That was pretty tough.</size>
   PL: Całkiem trudne to było.
197. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_6_normal] — tekst] 둘... 아니 세 가지를 섞은 건가?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_6_normal].content
   limit: do 120 znaków
   EN: <size=38>Two...? Maybe there are three of them?</size>
   PL: Zmieszali dwa… nie, trzy?
198. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_6_failure] — tekst] 알듯 말듯 하네...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_6_failure].content
   limit: do 120 znaków
   EN: <size=38>I'm not completely lost, but... hmm...</size>
   PL: Niby wiem, a nie wiem…
199. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_6_critical_failure] — tekst] 이걸 어떻게 맞춰...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_6_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>How's anyone supposed to identify these...?</size>
   PL: Jak to niby trafić…
200. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_7_critical_success] — tekst] ...음.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_7_critical_success].content
   limit: do 120 znaków
   EN: <size=38>... Mm.</size>
   PL: …Hm.
201. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_7_success] — tekst] ...후우, 해냈네.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_7_success].content
   limit: do 120 znaków
   EN: <size=38>... Whew, I did it.</size>
   PL: …Uff, udało się.
202. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_7_normal] — tekst] 이제 좀 할만 해졌어.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_7_normal].content
   limit: do 120 znaków
   EN: <size=38>It's not as daunting as it used to be.</size>
   PL: Teraz już da się z tym wytrzymać.
203. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_7_failure] — tekst] 뭐? 정말?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_7_failure].content
   limit: do 120 znaków
   EN: <size=38>Whoa, really?</size>
   PL: Co? Naprawdę?
204. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_7_critical_failure] — tekst] 야!!! 그런 건 왜 기억하고 있는 거야!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_7_critical_failure].content
   limit: do 120 znaków
   EN: <size=38><i>Hey!!!</i> Did you really have to bring that up again?!</size>
   PL: Ej!!! Po co ty w ogóle pamiętasz takie rzeczy!
205. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_8_critical_success] — tekst] 후후. 방금 표정 봤어?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_8_critical_success].content
   limit: do 120 znaków
   EN: <size=38>Heh heh, how's that for a scary face?</size>
   PL: Hihi. Widziałeś tę minę?
206. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_8_success] — tekst] 이정도면 될 것 같네.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_8_success].content
   limit: do 120 znaków
   EN: <size=38>That should be enough.</size>
   PL: Tyle chyba wystarczy.
207. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_8_normal] — tekst] 그래도 얻을 건 얻었네.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_8_normal].content
   limit: do 120 znaków
   EN: <size=38>Hey, at least we got what we came for.</size>
   PL: Ale przynajmniej coś zyskaliśmy.
208. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_8_failure] — tekst] ...굳이 이렇게까지?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_8_failure].content
   limit: do 120 znaków
   EN: <size=38>... Do we really have to go this far?</size>
   PL: …Aż do tego stopnia?
209. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_8_critical_failure] — tekst] ...멍청했어.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_8_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>... I was dumb.</size>
   PL: …Głupio wyszło.
210. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_9_critical_success] — tekst] 응, 수업 완수야!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_9_critical_success].content
   limit: do 120 znaków
   EN: <size=38>Yep! Did it with flying colors!</size>
   PL: Tak, lekcja zaliczona!
211. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_9_success] — tekst] 이랬던 때가 있었지.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_9_success].content
   limit: do 120 znaków
   EN: <size=38>I used to be just like that kid.</size>
   PL: Kiedyś i ja taka byłam.
212. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_9_normal] — tekst] 그건 이 가주... 아니, 누나가...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_9_normal].content
   limit: do 120 znaków
   EN: <size=38>Your Hierar—I mean, your big sis here'll take care of...</size>
   PL: Tym zajmie się głowa ro… znaczy, starsza siostra…
213. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_9_failure] — tekst] 너는... 안 지치니...?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_9_failure].content
   limit: do 120 znaków
   EN: <size=38>How do you... still have... so much energy...?</size>
   PL: Czy ty się… nie męczysz…?
214. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_9_critical_failure] — tekst] 지... 지렁이가 어때서!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_9_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>H-hey, it's just a worm! Don't freak out!</size>
   PL: A co ci przeszkadza dż… dżdżownica!
215. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_10_critical_success] — tekst] 그거... 후, 후야!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_10_critical_success].content
   limit: do 120 znaków
   EN: <size=38>Hey, that's— That's Hu(胡)! HU(胡)!</size>
   PL: To… Hu, Hu!
216. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_10_success] — tekst] ...좋아, 피했어!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_10_success].content
   limit: do 120 znaków
   EN: <size=38>... Nice, dodged a bullet there!</size>
   PL: …Dobra, uniknęłam!
217. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_10_normal] — tekst] 3 순 뒤에 버리면...!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_10_normal].content
   limit: do 120 znaków
   EN: <size=38>I'll discard this after three turns...!</size>
   PL: Jak odrzucę to za trzy kolejki…!
218. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_10_failure] — tekst] 후후...엥?! 이거 펑이라고?!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_10_failure].content
   limit: do 120 znaków
   EN: <size=38>Hu hu... Eh?! Wait, this makes a Peng(碰)?!</size>
   PL: Hu, hu… co?! To można wziąć na Peng?!
219. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_10_critical_failure] — tekst] 들통이 났네... 에휴.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_10_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>The jig is up...! Damn.</size>
   PL: Wydało się… Ech.
220. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_11_critical_success] — tekst] 훗, 해볼까?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_11_critical_success].content
   limit: do 120 znaków
   EN: <size=38>Heh, let's do this, then.</size>
   PL: Ha, spróbujemy?
221. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_11_success] — tekst] 하!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_11_success].content
   limit: do 120 znaków
   EN: <size=38>Ha!</size>
   PL: Ha!
222. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_11_normal] — tekst] 나쁘지 않네.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_11_normal].content
   limit: do 120 znaków
   EN: <size=38>That wasn't so bad.</size>
   PL: Nie najgorzej.
223. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_11_failure] — tekst] 파, 팔이 빠질 것 같아.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_11_failure].content
   limit: do 120 znaków
   EN: <size=38>M-my arms are so sore.</size>
   PL: R-ręce mi zaraz odpadną.
224. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_11_critical_failure] — tekst] 어?! 미, 미안...!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_11_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>Ah!! S-sorry...!</size>
   PL: O?! P-przepraszam…!
225. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_12_critical_success] — tekst] ...후우.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_12_critical_success].content
   limit: do 120 znaków
   EN: <size=38>... *exhale*</size>
   PL: …Uff.
226. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_12_success] — tekst] ...무형.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_12_success].content
   limit: do 120 znaków
   EN: <size=38>... Emptiness of form.</size>
   PL: …Bezkształt.
227. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_12_normal] — tekst] 알 것 같기도...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_12_normal].content
   limit: do 120 znaków
   EN: <size=38>I'm <i>this</i> close to getting it...</size>
   PL: Chyba zaraz to zrozumiem…
228. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_12_failure] — tekst] 헉... 콜록!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_12_failure].content
   limit: do 120 znaków
   EN: <size=38>Gah... *cough*</size>
   PL: Hh… kch, kch!
229. [Wydarzenia i Przepustka [project_gs_speech_lesson_result_12_critical_failure] — tekst] 안주업서~?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_lesson_result_12_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>Got annny baarrr shnaaacks~?</size>
   PL: Nie ma żadnej zagryyyzki~?
230. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_1_critical_success] — tekst] 맞아, 내가 원하던 건...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_1_critical_success].content
   limit: do 120 znaków
   EN: <size=38>Right, what I'd wanted was...</size>
   PL: Tak, to, czego pragnąłem…
231. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_1_success] — tekst] 한결... 가벼워졌어요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_1_success].content
   limit: do 120 znaków
   EN: <size=38>I feel... lighter somehow.</size>
   PL: Jakoś… lżej mi.
232. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_1_normal] — tekst] 조금... 부끄럽네요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_1_normal].content
   limit: do 120 znaków
   EN: <size=38>It's a bit embarrassing.</size>
   PL: Trochę… mi wstyd.
233. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_1_failure] — tekst] 마주보기 힘드네요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_1_failure].content
   limit: do 120 znaków
   EN: <size=38>It's kinda hard to face it.</size>
   PL: Trudno spojrzeć temu w twarz.
234. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_1_critical_failure] — tekst] 나, 나는... 나는...?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_1_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>I, uh, I—I'm...</size>
   PL: J-ja… ja…?
235. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_2_critical_success] — tekst] ...어! 움직여요!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_2_critical_success].content
   limit: do 120 znaków
   EN: <size=38>... Oh! Look, it's moving!</size>
   PL: …O! Rusza się!
236. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_2_success] — tekst] 이런 원리군요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_2_success].content
   limit: do 120 znaków
   EN: <size=38>Oh, so that's how it works.</size>
   PL: A więc tak to działa.
237. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_2_normal] — tekst] 아하...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_2_normal].content
   limit: do 120 znaków
   EN: <size=38>Aha...</size>
   PL: Aha…
238. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_2_failure] — tekst] 역시... 어렵네요. 하하...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_2_failure].content
   limit: do 120 znaków
   EN: <size=38>Yeah, I thought this might be hard... Haha...</size>
   PL: Jednak… to trudne. Cha, cha…
239. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_2_critical_failure] — tekst] 어...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_2_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>Uh...</size>
   PL: Eee…
240. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_3_critical_success] — tekst] 서머, 나이트~
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_3_critical_success].content
   limit: do 120 znaków
   EN: <size=38>SUMMER, NIGHT~</size>
   PL: Summer, Night~
241. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_3_success] — tekst] 자... 잠깐! 결말은!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_3_success].content
   limit: do 120 znaków
   EN: <size=38>W-wait! What about the ending?!</size>
   PL: Z-zaraz! A zakończenie!
242. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_3_normal] — tekst] 그런 사정이...!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_3_normal].content
   limit: do 120 znaków
   EN: <size=38>Oh! So that's what was going on...!</size>
   PL: Aha, więc to o to chodziło…!
243. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_3_failure] — tekst] 조금 지루하네요...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_3_failure].content
   limit: do 120 znaków
   EN: <size=38>This one's a little... boring.</size>
   PL: Trochę nudne…
244. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_3_critical_failure] — tekst] 어... 다른 이야기는 없나요?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_3_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>Um... do you maybe have another story?</size>
   PL: Eee… a jakiejś innej historii nie ma?
245. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_4_critical_success] — tekst] ...감동적인 결말이에요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_4_critical_success].content
   limit: do 120 znaków
   EN: <size=38>... That ending really got to me.</size>
   PL: …Co za wzruszający finał.
246. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_4_success] — tekst] 아! 여기선...!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_4_success].content
   limit: do 120 znaków
   EN: <size=38>Oh! This is the part where...!</size>
   PL: A! Tutaj…!
247. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_4_normal] — tekst] 나름 재밌었어요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_4_normal].content
   limit: do 120 znaków
   EN: <size=38>I had fun, actually.</size>
   PL: Było na swój sposób fajnie.
248. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_4_failure] — tekst] 어... 주사위 하나가 어디갔죠?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_4_failure].content
   limit: do 120 znaków
   EN: <size=38>Um... where'd one of the dice go?</size>
   PL: Eee… gdzie się podziała jedna kość?
249. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_4_critical_failure] — tekst] ...뭘 해보지도 못했네요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_4_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>... I didn't even get to do anything.</size>
   PL: …Nawet nie zdążyłem nic zrobić.
250. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_5_critical_success] — tekst] 고생이었겠어요...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_5_critical_success].content
   limit: do 120 znaków
   EN: <size=38>That must've been really hard on you...</size>
   PL: Musiało być panu ciężko…
251. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_5_success] — tekst] 아! 알 것 같아요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_5_success].content
   limit: do 120 znaków
   EN: <size=38>Oh! I think I get what you mean.</size>
   PL: A! Chyba rozumiem.
252. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_5_normal] — tekst] 그런 이유였을 줄은...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_5_normal].content
   limit: do 120 znaków
   EN: <size=38>So that's why... I never would've guessed.</size>
   PL: Nie sądziłem, że to z takiego powodu…
253. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_5_failure] — tekst] 아... 담배를 그때부터...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_5_failure].content
   limit: do 120 znaków
   EN: <size=38>Oh... so that's when you started smoking...</size>
   PL: Aa… to od tamtej pory pan pali…
254. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_5_critical_failure] — tekst] 저... 잠시 화장실 좀...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_5_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>Um... gimme a minute, I need the bathroom...</size>
   PL: Ja… na chwilę do łazienki…
255. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_6_critical_success] — tekst] 다 찾았어요!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_6_critical_success].content
   limit: do 120 znaków
   EN: <size=38>There! I found them all!</size>
   PL: Znalazłem wszystkie!
256. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_6_success] — tekst] 휴... 아슬아슬했네요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_6_success].content
   limit: do 120 znaków
   EN: <size=38>Whew... that was close.</size>
   PL: Uff… było o włos.
257. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_6_normal] — tekst] 확실히 두 개는 맞는데...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_6_normal].content
   limit: do 120 znaków
   EN: <size=38>I know I got these two right, at least...</size>
   PL: Te dwa na pewno się zgadzają…
258. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_6_failure] — tekst] 이... 이거? 아니면... 이건가...요?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_6_failure].content
   limit: do 120 znaków
   EN: <size=38>Th-this one? Or... wait, is it this one?</size>
   PL: T… to? Czy może… ten… chyba…?
259. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_6_critical_failure] — tekst] 우... 우웁...!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_6_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>Urk... mmph...!</size>
   PL: U… uuk…!
260. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_7_critical_success] — tekst] ...음.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_7_critical_success].content
   (powtórzenie elementu 200 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
261. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_7_success] — tekst] ...푸하, 됐어요!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_7_success].content
   limit: do 120 znaków
   EN: <size=38>... Phew! All done!</size>
   PL: …Puhaa, udało się!
262. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_7_normal] — tekst] 전보단 오래 참았네요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_7_normal].content
   limit: do 120 znaków
   EN: <size=38>I held out a little longer this time.</size>
   PL: Wytrzymałem dłużej niż przedtem.
263. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_7_failure] — tekst] 그게 진짜에요?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_7_failure].content
   limit: do 120 znaków
   EN: <size=38>Wait, is that really true?</size>
   PL: To naprawdę prawda?
264. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_7_critical_failure] — tekst] 뫼... 뫼르소 씨! 그게 언젠데요!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_7_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>M-Meursault! You're really bringing up the incident <i>now</i>?!</size>
   PL: P… panie Meursault! Przecież to było dawno!
265. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_8_critical_success] — tekst] 이제 좀 잘하지 않나요?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_8_critical_success].content
   limit: do 120 znaków
   EN: <size=38>I'm getting better at this, aren't I?</size>
   PL: Chyba już całkiem nieźle mi idzie, prawda?
266. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_8_success] — tekst] 아...!  해, 해볼게요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_8_success].content
   limit: do 120 znaków
   EN: <size=38>Oh...! O-okay, I'll try.</size>
   PL: A…! S-spróbuję.
267. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_8_normal] — tekst] 오히려 쉽지 않은 걸요...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_8_normal].content
   limit: do 120 znaków
   EN: <size=38>This is actually harder than it sounds...</size>
   PL: To wcale nie jest takie łatwe…
268. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_8_failure] — tekst] 서...설득할 수 있지 않을까요...?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_8_failure].content
   limit: do 120 znaków
   EN: <size=38>C-couldn't we just... talk them into it?</size>
   PL: M… może da się ich przekonać…?
269. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_8_critical_failure] — tekst] ...죄송해요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_8_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>... I'm sorry.</size>
   PL: …Przepraszam.
270. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_9_critical_success] — tekst] 완벽한 수업...!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_9_critical_success].content
   limit: do 120 znaków
   EN: <size=38>That was a flawless class...!</size>
   PL: Lekcja idealna…!
271. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_9_success] — tekst] 옛날 생각이 나네요.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_9_success].content
   limit: do 120 znaków
   EN: <size=38>That takes me back.</size>
   PL: Przypominają mi się dawne czasy.
272. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_9_normal] — tekst] 봤지? 형은 말이야...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_9_normal].content
   limit: do 120 znaków
   EN: <size=38>See that? Your big bro here's...</size>
   PL: Widziałeś? Bo widzisz, starszy brat…
273. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_9_failure] — tekst] 또, 또 뛰어 다닌다고...?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_9_failure].content
   limit: do 120 znaków
   EN: <size=38>W-wait, you're off running again...?</size>
   PL: Z-znowu będziesz biegać…?
274. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_9_critical_failure] — tekst] 어... 어어...! 울지마!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_9_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>Uh... oh, no! Hey, don't cry!</size>
   PL: Eee… ojej…! Nie płacz!
275. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_10_critical_success] — tekst] ...후! 쓰안커...!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_10_critical_success].content
   limit: do 120 znaków
   EN: <size=38>... Hu(胡)! Four Concealed Triplets!</size>
   PL: …Hu! Si An Ke…!
276. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_10_success] — tekst] 후우... 그걸 기다렸죠!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_10_success].content
   limit: do 120 znaków
   EN: <size=38>Whew... that's the tile I was waiting for!</size>
   PL: Uff… Właśnie na to czekałem!
277. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_10_normal] — tekst] 안 들켰지...?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_10_normal].content
   limit: do 120 znaków
   EN: <size=38>I didn't give anything away, did I...?</size>
   PL: Nie zauważyli, co…?
278. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_10_failure] — tekst] 훗... 어, 그건?!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_10_failure].content
   limit: do 120 znaków
   EN: <size=38>Heh... Wait, is that...?!</size>
   PL: Ha… ej, czy to…?!
279. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_10_critical_failure] — tekst] 꼴찌... 라니...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_10_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>I... lost...?</size>
   PL: Ostatnie… miejsce…
280. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_11_critical_success] — tekst] ...덤벼!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_11_critical_success].content
   limit: do 120 znaków
   EN: <size=38>... Bring it on!</size>
   PL: …Dawaj!
281. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_11_success] — tekst] 핫!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_11_success].content
   limit: do 120 znaków
   EN: <size=38>Hah!</size>
   PL: Ha!
282. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_11_normal] — tekst] 후우... 끝났나요?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_11_normal].content
   limit: do 120 znaków
   EN: <size=38>Phew... are we done?</size>
   PL: Uff… To już koniec?
283. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_11_failure] — tekst] 으... 근육통이...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_11_failure].content
   limit: do 120 znaków
   EN: <size=38>Oww... I'm sore all over...</size>
   PL: Uch… ale zakwasy…
284. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_11_critical_failure] — tekst] 죄, 죄송해요...!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_11_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>I-I'm sorry...!</size>
   PL: P-przepraszam…!
285. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_12_critical_success] — tekst] ...음!
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_12_critical_success].content
   limit: do 120 znaków
   EN: <size=38>... Mm!</size>
   PL: …Mm!
286. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_12_success] — tekst] ...무형.
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_12_success].content
   (powtórzenie elementu 226 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_12_normal] — tekst] 아... 하?
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_12_normal].content
   limit: do 120 znaków
   EN: <size=38>Uh... huh...</size>
   PL: A… ha?
288. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_12_failure] — tekst] 으으...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_12_failure].content
   limit: do 120 znaków
   EN: <size=38>Nngh...</size>
   PL: Yyy…
289. [Wydarzenia i Przepustka [project_gs_speech_sinclair_lesson_result_12_critical_failure] — tekst] 으... 치한다...
   źródło: ProjectGSSpeech.json :: dataList[id=project_gs_speech_sinclair_lesson_result_12_critical_failure].content
   limit: do 120 znaków
   EN: <size=38>*hic* Ugh... gettin' a bit tipshiie...</size>
   PL: Uch… upijam szię…

## Wydarzenia i Przepustka: SchemaCraftChoice
- plik gry: `SchemaCraftChoice.json`

290. [Wydarzenia i Przepustka [schemacraft_choice_5_option_c] — tekst] 잘 찾아본다면 누군가에게 딱 맞는 옷이 있을지도. 언덕을 파헤치며 옷을 골라본다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_5_option_c].content
   limit: do 170 znaków
   EN: Maybe we'll find an outfit that'll fit one of us like a glove. Dig through the pile of laundry and try to fish something out.
   PL: Może jak dobrze poszukać, znajdzie się ubranie w sam raz dla kogoś. Rozgrzebujesz stertę i wybierasz ubranie.
291. [Wydarzenia i Przepustka [schemacraft_choice_7_option_c] — tekst] 빛 너머로 보이는 누군가의 그림자를 바라본다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_7_option_c].content
   limit: do 120 znaków
   EN: Look toward the shadow of a figure standing beyond the veil of light.
   PL: Patrzysz na cień kogoś za poświatą.
