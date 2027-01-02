# Sezony, Przepustka Limbus (Battle Pass), Noc Walpurgii i wydarzenia specjalne — Limbus Company

Teksty wydarzeń sezonowych, misji Nocy Walpurgii, wydarzeń Intervallo, trybów specjalnych oraz nagród logowania.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Wydarzenia i Przepustka: LimtochessUI
- plik gry: `LimtochessUI.json`

1. [Wydarzenia i Przepustka [limtochess_entrance_auto_select_bonus] — tekst] 이번 플레이 시 자동 편성 새로고침 기회 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_entrance_auto_select_bonus].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Reshuffle Randomized Team +{0} more times for this run
   PL: Odświeżenia składu automatycznego w tej rozgrywce: +{0}
2. [Wydarzenia i Przepustka [limtochess_roominfo_bonus_mp_risk] — tekst] 정신력 손실 위험 -{0} (방에 들어올 때 적용됨)
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_bonus_mp_risk].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: SP Loss Risk -{0} (activates upon entering the room)
   PL: Ryzyko utraty Poczytalności -{0} (działa po wejściu do pokoju)
3. [Wydarzenia i Przepustka [limtochess_roominfo_list_event_skip] — tekst] 고르지 않고 나가면 효과와 고난을 모두 받지 않습니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_event_skip].content
   limit: do 120 znaków
   EN: Leave without choosing to receive neither effects nor Obstacles
   PL: Wyjście bez wyboru: żadnych efektów ani trudów
4. [Wydarzenia i Przepustka [limtochess_defense_preset_name_11] — tekst] 대기 스킬 중 같은 속성 {0}개 이상
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_name_11].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}+ Same-Affinity Skills Queued
   PL: Umiejętności jednego typu w kolejce: {0}+
5. [Wydarzenia i Przepustka [limtochess_packselect_swap_cost] — tekst] 팩 교체 · 기회 소모량 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_swap_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Reshuffle Pack · Uses {0} Reshuffles
   PL: Wymiana pakietu · koszt odświeżeń: {0}
6. [Wydarzenia i Przepustka [limtochess_packselect_confirm_count] — tekst] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_confirm_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}/{1}
   PL: {0}/{1}
7. [Wydarzenia i Przepustka [limtochess_packselect_toggle_fragment_count] — tekst] 조각 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_fragment_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Sliver +{0}
   PL: Odłamki +{0}
8. [Wydarzenia i Przepustka [limtochess_packselect_toggle_fragment_generic_count] — tekst] 범용 조각 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_fragment_generic_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Univ. Sliver +{0}
   PL: Uniwersalne odłamki +{0}
9. [Wydarzenia i Przepustka [limtochess_packselect_summary_replace] — tekst] {0} 인격 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_replace].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Replace {0}'s Identity
   PL: Wymiana Tożsamości: {0}
10. [Wydarzenia i Przepustka [limtochess_packselect_summary_fragment] — tekst] {0} 조각 획득 (동기화에 필요한 조각 {2}개 중 {1}개)
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_fragment].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {2}, {1}
   EN: Obtain {0}'s Slivers ({1} out of {2} Slivers required for Uptying)
   PL: Odłamki zdobyte: {0} ({1} z {2} potrzebnych do synchronizacji)
11. [Wydarzenia i Przepustka [limtochess_packselect_summary_fragment_gain] — tekst] {0} 조각 +{1} ({2}/{3})
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_fragment_gain].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}
   EN: {0}'s Sliver +{1} ({2} / {3})
   PL: {0}: odłamki +{1} ({2}/{3})
12. [Wydarzenia i Przepustka [limtochess_packselect_summary_fragment_syncup] — tekst] {0} 조각 +{1} → 동기화 {2}단계 ({3}/{4})
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_fragment_syncup].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}
   EN: {0}'s Sliver +{1} → Upties to {2} ({3}/{4})
   PL: {0}: odłamki +{1} → synchronizacja {2}. stopnia ({3}/{4})
13. [Wydarzenia i Przepustka [limtochess_packselect_summary_fragment_synccap] — tekst] {0} 조각 +{1} → 동기화 {2}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_fragment_synccap].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0}'s Sliver +{1} → Upties to {2}
   PL: {0}: odłamki +{1} → synchronizacja {2}. stopnia
14. [Wydarzenia i Przepustka [limtochess_packselect_summary_fragment_synccap_generic] — tekst] {0} 조각 +{1} → 동기화 {2}단계 · 범용 조각 +{3}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_fragment_synccap_generic].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}
   EN: {0}'s Sliver +{1} → Upties to {2} & Universal Sliver +{3}
   PL: {0}: odłamki +{1} → synchronizacja {2}. stopnia · uniwersalne odłamki +{3}
15. [Wydarzenia i Przepustka [limtochess_packselect_summary_fragment_keep_gain] — tekst] {0} 조각 +{1} (보관 {2}개)
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_fragment_keep_gain].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0}'s Sliver +{1} (Storing: {2})
   PL: {0}: odłamki +{1} (zachowane: {2})
16. [Wydarzenia i Przepustka [limtochess_packselect_summary_ego_equip] — tekst] {0} E.G.O 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_equip].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} equips E.G.O
   PL: Załóż E.G.O: {0}
17. [Wydarzenia i Przepustka [limtochess_packselect_summary_ego_replace] — tekst] {0} E.G.O 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_replace].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Replace {0}'s E.G.O
   PL: Wymiana E.G.O: {0}
18. [Wydarzenia i Przepustka [limtochess_map_extra_roll_warning] — tekst] 초과 굴림 시, 도상 왜곡
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_extra_roll_warning].content
   limit: do 120 znaków
   EN: Excess Rolling triggers Schema Deformation
   PL: Rzut ponad limit: wypaczenie schematu
19. [Wydarzenia i Przepustka [limtochess_map_unreachable_room] — tekst] 현재 갈 수 없는 표상입니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_unreachable_room].content
   limit: do 120 znaków
   EN: Cannot reach this Representation at the moment.
   PL: Do tego wyobrażenia nie można teraz przejść.
20. [Wydarzenia i Przepustka [limtochess_report_retry_button] — tekst] 재도전 (남은 횟수 <color=#6F87FF>{2}</color>)
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_retry_button].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#6F87FF>, </color>, {2}
   EN: Retry (Remaining: <color=#6F87FF>{2}</color>)
   PL: Spróbuj ponownie (pozostało: <color=#6F87FF>{2}</color>)
21. [Wydarzenia i Przepustka [limtochess_report_p0_death_more] — tekst] {0} 외 {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_p0_death_more].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} and {1} other(s)
   PL: {0} i inni: {1}
22. [Wydarzenia i Przepustka [limtochess_final_count] — tekst] {0}<color=#a16a3b>/{1}</color>
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#a16a3b>, </color>, {0}, {1}
   EN: {0}<color=#a16a3b>/{1}</color>
   PL: {0}<color=#a16a3b>/{1}</color>
23. [Wydarzenia i Przepustka [limtochess_tempt_roll_cost] — tekst] 주사위 굴림 {1}회 차감
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_roll_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {1}
   EN: Lose {1} Dice Roll(s)
   PL: Utracone rzuty kością: {1}
24. [Wydarzenia i Przepustka [limtochess_tempt_roll_free] — tekst] 주사위 굴림 차감 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_roll_free].content
   limit: do 120 znaków
   EN: No Dice Roll losses
   PL: Rzuty kością bez zmian
25. [Wydarzenia i Przepustka [limtochess_egobar_waiting_target] — tekst] 발동 대기 → {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_waiting_target].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Activation Standby → {0}
   PL: Czeka na użycie → {0}
26. [Wydarzenia i Przepustka [limtochess_egobar_notice_lack] — tekst] 자원 부족 — {0} 더 필요
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_notice_lack].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Missing Resources — Need {0}
   PL: Brak zasobów - potrzeba jeszcze {0}
27. [Wydarzenia i Przepustka [limtochess_gauge_onesided] — tekst] 일방 공격
   źródło: LimtochessUI.json :: dataList[id=limtochess_gauge_onesided].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unopp.\nAtk
   PL: Atak\njednostr.
28. [Wydarzenia i Przepustka [limtochess_elite_fx_boss_desc] — tekst] 스테이지 시작 시 최대 체력이 가장 높은 적 1명의 최대 체력 +{0}%, 가하는 피해량 +{1}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_boss_desc].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Encounter Start: 1 enemy with the highest Max HP gains Max HP +{0}% and deals +{1}% more damage
   PL: Na początku etapu 1 wróg z najwyższym maks. HP: maks. HP +{0}%, zadawane obrażenia +{1}%
29. [Wydarzenia i Przepustka [limtochess_elite_fx_companion_desc] — tekst] 적이 받는 스킬 피해 +{0}% 대신, 받은 최종 피해량의 {1}%를 공격한 수감자에게 되돌림
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_companion_desc].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Enemies take +{0}% Skill damage; reflect {1}% of the final damage taken to the attacking Sinner
   PL: Obrażenia umiejętności na wrogach +{0}%, lecz {1}% końcowych obrażeń wraca do atakującego Grzesznika
30. [Wydarzenia i Przepustka [limtochess_event_deck_title] — tekst] 선택지 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_deck_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Choice Event {0}
   PL: Wybór {0}
31. [Wydarzenia i Przepustka [limtochess_event_effect_pack_random_grade] — tekst] 무작위 {0}등급 팩 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_pack_random_grade].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Obtain a random Tier {0} Pack
   PL: Otrzymujesz losowy pakiet rangi {0}
32. [Wydarzenia i Przepustka [limtochess_event_effect_reroll_to_generic] — tekst] 남은 새로고침 기회 {0}개당 범용 조각 1개로 교환
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_reroll_to_generic].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Obtain 1 Universal Sliver for every {0} remaining Reshuffles
   PL: Wymień pozostałe odświeżenia: za każde {0} - 1 uniwersalny odłamek
33. [Wydarzenia i Przepustka [limtochess_event_effect_swap_all_cost_up] — tekst] 편성 전원을 무작위 인격으로 교체\n동기화 유지 · {0}% 확률로 코스트 +1
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_swap_all_cost_up].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Replace the entire Team with different, random Identities\nUptie Tier carries over; {0}% chance for Cost +1
   PL: Cały skład wymieniony na losowe Tożsamości\nSynchronizacja zostaje · {0}% szans na Cost +1
34. [Wydarzenia i Przepustka [limtochess_event_effect_pack_grade_open] — tekst] 새로고침 기회 {0}회 소모 · 무작위 {1}등급 팩 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_pack_grade_open].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Spend {0} Reshuffles · Obtain a random Tier {1} Pack
   PL: Zużywasz odświeżenia ({0}) · losowy pakiet rangi {1}
35. [Wydarzenia i Przepustka [limtochess_event_effect_segment_pool] — tekst] 제 {0}도상 추가
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_segment_pool].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Schema {0} Added
   PL: Dodano schemat {0}
36. [Wydarzenia i Przepustka [limtochess_event_boss_name_leruse] — tekst] 르루주 브랜드 디렉터
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_name_leruse].content
   limit: do 120 znaków
   EN: Le Rouge Brand Director
   PL: Dyrektor marki Le Rouge
37. [Wydarzenia i Przepustka [limtochess_affiliation_name_L_CORP] — tekst] L사
   źródło: LimtochessUI.json :: dataList[id=limtochess_affiliation_name_L_CORP].content
   limit: do 120 znaków
   EN: L Corp.
   PL: L Corp.
38. [Wydarzenia i Przepustka [limtochess_reward_why_generic_cost] — tekst] 동기화 {0}단계 · 범용 {1}개 필요
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_why_generic_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Uptie {0} · Need {1} Universal Sliver(s)
   PL: Synchronizacja {0}. stopnia · wymaga uniwersalnych: {1}
39. [Wydarzenia i Przepustka [limtochess_duration_minutes] — tekst] {0}분 {1}초
   źródło: LimtochessUI.json :: dataList[id=limtochess_duration_minutes].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} mins, {1} secs
   PL: {0} min {1} s
40. [Wydarzenia i Przepustka [limtochess_final_damage_row] — tekst] 가한 피해 {0}({1}%) · 받은 피해 {2} · 처치 {3} · 출전 {4}회
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_damage_row].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}
   EN: Dmg Dealt {0} ({1}%) · Dmg Taken {2} · Kills {3} · Deployed {4} times
   PL: Zadane {0} ({1}%) · otrzymane {2} · pokonani {3} · wystawienia {4}
41. [Wydarzenia i Przepustka [limtochess_event_hardship_stacked] — tekst] 받은 고난 {0}개 — {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_hardship_stacked].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Obstacles Received {0} — {1}
   PL: Przyjęte trudy: {0} - {1}
42. [Wydarzenia i Przepustka [limtochess_event_roster_note] — tekst] 편성 {0}/{1}명 — 영입하면 편성된 인격 1명과 교체됩니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_roster_note].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Team: {0}/{1} — Recruiting will replace 1 Identity in the team
   PL: Skład {0}/{1} - werbunek zastępuje 1 Tożsamość ze składu
43. [Wydarzenia i Przepustka [limtochess_confirm_personality_replace_title] — tekst] 인격 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_personality_replace_title].content
   limit: do 120 znaków
   EN: Replace Identity
   PL: Wymiana Tożsamości
44. [Wydarzenia i Przepustka [limtochess_confirm_personality_replace_desc] — tekst] {0}의 인격을 교체하시겠습니까?
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_personality_replace_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Replace {0}'s Identity?
   PL: Wymienić Tożsamość: {0}?
45. [Wydarzenia i Przepustka [limtochess_final_generic_shards] — tekst] 범용 조각 개수
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_generic_shards].content
   limit: do 120 znaków
   EN: Universal Slivers
   PL: Uniwersalne odłamki
46. [Wydarzenia i Przepustka [limtochess_gauge_cycle_state_extended] — tekst] 공통주기 연장중
   źródło: LimtochessUI.json :: dataList[id=limtochess_gauge_cycle_state_extended].content
   limit: do 120 znaków
   EN: Shared Turn Extended
   PL: Wspólne tury przedłużane
47. [Wydarzenia i Przepustka [limtochess_option_retry_left] — tekst] 남은 횟수 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_option_retry_left].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Retries: {0}
   PL: Pozostałe próby: {0}
48. [Wydarzenia i Przepustka [limtochess_roominfo_merit_elite] — tekst] 정예 보상 1개 선택 (인격 및 E.G.O 교체·편성·동기화)
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_merit_elite].content
   limit: do 120 znaków
   EN: Choose 1 Elite Reward (Identity/E.G.O Swap, Recruit, or Uptie)
   PL: Wybierz 1 nagrodę elitarną (wymiana, skład i synchronizacja Tożsamości oraz E.G.O)
49. [Wydarzenia i Przepustka [limtochess_packselect_summary_ego_keep] — tekst] {0} E.G.O 보관
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_keep].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Store {0}'s E.G.O
   PL: Zachowujesz E.G.O: {0}
50. [Wydarzenia i Przepustka [limtochess_roominfo_choice_1] — tekst] 선택지 1
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_1].content
   limit: do 120 znaków
   EN: Choice Event 1
   PL: Wybór 1
51. [Wydarzenia i Przepustka [limtochess_roominfo_choice_2] — tekst] 선택지 2
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_2].content
   limit: do 120 znaków
   EN: Choice Event 2
   PL: Wybór 2
52. [Wydarzenia i Przepustka [limtochess_roominfo_choice_3] — tekst] 선택지 3
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_3].content
   limit: do 120 znaków
   EN: Choice Event 3
   PL: Wybór 3
53. [Wydarzenia i Przepustka [limtochess_roominfo_choice_4] — tekst] 선택지 4
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_4].content
   limit: do 120 znaków
   EN: Choice Event 4
   PL: Wybór 4
54. [Wydarzenia i Przepustka [limtochess_roominfo_choice_5] — tekst] 선택지 5
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_5].content
   limit: do 120 znaków
   EN: Choice Event 5
   PL: Wybór 5
55. [Wydarzenia i Przepustka [limtochess_roominfo_choice_6] — tekst] 선택지 6
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_6].content
   limit: do 120 znaków
   EN: Choice Event 6
   PL: Wybór 6
56. [Wydarzenia i Przepustka [limtochess_roominfo_choice_7] — tekst] 선택지 7
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_7].content
   limit: do 120 znaków
   EN: Choice Event 7
   PL: Wybór 7
57. [Wydarzenia i Przepustka [limtochess_roominfo_choice_8] — tekst] 선택지 8
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_8].content
   limit: do 120 znaków
   EN: Choice Event 8
   PL: Wybór 8
58. [Wydarzenia i Przepustka [limtochess_ego_badge_oneside] — tekst] 일방
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_badge_oneside].content
   limit: do 120 znaków
   EN: Unopp.
   PL: Jednostr.
59. [Wydarzenia i Przepustka [limtochess_notice_roster_cap_up] — tekst] 편성 가능한 인격 수가 {0}명에서 {1}명으로 증가했습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_roster_cap_up].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Maximum Team size increased from {0} to {1}
   PL: Limit Tożsamości w składzie wzrósł z {0} do {1}.
60. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10116] — tekst] 충전 횟수가 7 미만이고 체력 비용을 낸 뒤 체력이 60% 이상이면 스킬 1을 사용할 차례에 수비 사용. 충전 횟수 15 초과·체력 85% 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10116].content
   limit: do 250 znaków
   EN: Use a Defense Skill instead of Skill 1 if Charge Count is fewer than 7 and HP is at 60%+ after paying the HP cost. Also use a Defense Skill if Charge Count is higher than 15 and HP is below 85%
   PL: Gdy licznik Ładunku jest poniżej 7, a po zapłaceniu HP zostaje co najmniej 60%, używa obrony zamiast Umiejętności 1. Używa obrony także, gdy licznik Ładunku przekracza 15 i HP jest poniżej 85%
61. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10705] — tekst] 공격받을 때, 체력이 60% 이상이고 정신력이 -20 이상 0 이하이며 자기 침잠이 5 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10705].content
   limit: do 180 znaków
   EN: When targeted by an attack, use a Defense Skill if HP is at 60% or higher, SP is between -20 ~ 0, and Sinking on self is fewer than 5
   PL: Używa obrony, gdy jest atakowany, HP to co najmniej 60%, Poczytalność mieści się od -20 do 0, a Zatonięcie na sobie jest poniżej 5
62. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11210] — tekst] 체력 40% 미만이고 혈찬이 있으면 수비 사용. 그 외에는 닳아버린 마음이 3 미만이고 출혈 비용을 낸 뒤 체력이 60% 이상이면 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11210].content
   limit: do 260 znaków
   EN: Use a Defense Skill if HP is below 40% and Bloodfeast is available. Otherwise, use a Defense Skill instead of Skill 1 if Ailing Heart is fewer than 3 and this unit has 60%+ HP after paying the Bleed cost
   PL: Używa obrony, gdy HP jest poniżej 40% i ma Krwawą Ucztę. Poza tym używa obrony zamiast Umiejętności 1, gdy Zużyte Serce jest poniżej 3, a po opłacie Krwawienia zostaje co najmniej 60% HP
63. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10811] — tekst] 속도가 가장 빠른 흑운회 아군 2명 중 체력 70% 이하이고 수비 위력 증가가 없는 아군이 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10811].content
   limit: do 160 znaków
   EN: Use a Defense Skill if either of the 2 fastest Kurokumo Clan allies has 70% or less HP and does not have Defense Power Up
   PL: Używa obrony, gdy wśród 2 najszybszych sojuszników z Klanu Kurokumo jest ktoś z HP najwyżej 70% i bez Wzrostu Mocy Obrony
64. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10911] — tekst] 공격받을 때, 출혈이 3 이상인 다른 아군이 있으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10911].content
   limit: do 120 znaków
   EN: When targeted by an attack, use a Defense Skill if another ally has 3+ Bleed
   PL: Używa obrony, gdy jest atakowany, a inny sojusznik ma co najmniej 3 Krwawienia
65. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10410] — tekst] 공격받을 때, 반격으로 얻을 적안 또는 참회가 7 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10410].content
   limit: do 170 znaków
   EN: When targeted by an attack, use a Defense Skill if this unit will gain fewer than 7 Red Eyes or Penitence its Counter will grant
   PL: Używa obrony, gdy jest atakowany, a Czerwone Oczy lub Skrucha zyskiwane kontratakiem są poniżej 7
66. [Wydarzenia i Przepustka [limtochess_egoreplace_sync_label] — tekst] 환상 해석
   źródło: LimtochessUI.json :: dataList[id=limtochess_egoreplace_sync_label].content
   limit: do 120 znaków
   EN: T.Spinning
   PL: Interpretacja Anomalii
67. [Wydarzenia i Przepustka [limtochess_packselect_toggle_replace_identity] — tekst] 인격 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_replace_identity].content
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Wydarzenia i Przepustka [limtochess_event_boss_weakness_leruse] — tekst] [권장 속성 : 참격·탐식]
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_weakness_leruse].content
   limit: do 120 znaków
   EN: [Recommended: Slash · Gluttony]
   PL: [Zalecane: Cięcie · Obżarstwo]
69. [Wydarzenia i Przepustka [limtochess_egoaim_part_hold] — tekst] 머무르면 부위 선택
   źródło: LimtochessUI.json :: dataList[id=limtochess_egoaim_part_hold].content
   limit: do 120 znaków
   EN: Hover to open Part Selection
   PL: Zatrzymaj kursor, by wybrać część
70. [Wydarzenia i Przepustka [limtochess_egoaim_part_picking] — tekst] 부위 선택 중
   źródło: LimtochessUI.json :: dataList[id=limtochess_egoaim_part_picking].content
   limit: do 120 znaków
   EN: Selecting Part
   PL: Wybór części
71. [Wydarzenia i Przepustka [limtochess_egoaim_part_closing] — tekst] 부위 선택 닫는 중
   źródło: LimtochessUI.json :: dataList[id=limtochess_egoaim_part_closing].content
   limit: do 120 znaków
   EN: Exiting Part Selection
   PL: Zamykanie wyboru części
72. [Wydarzenia i Przepustka [limtochess_egoaim_part_cancel] — tekst] 닫기
   źródło: LimtochessUI.json :: dataList[id=limtochess_egoaim_part_cancel].content
   limit: do 120 znaków
   EN: Close
   PL: Zamknij
73. [Wydarzenia i Przepustka [limtochess_mission_category_title_SCHEMA_CRAFT_CLEAR] — tekst] 클리어
   źródło: LimtochessUI.json :: dataList[id=limtochess_mission_category_title_SCHEMA_CRAFT_CLEAR].content
   limit: do 120 znaków
   EN: Clears
   PL: Ukończenia
74. [Wydarzenia i Przepustka [limtochess_mission_category_title_SCHEMA_CRAFT_BOSS] — tekst] 보스
   źródło: LimtochessUI.json :: dataList[id=limtochess_mission_category_title_SCHEMA_CRAFT_BOSS].content
   limit: do 120 znaków
   EN: Bosses
   PL: Boss
75. [Wydarzenia i Przepustka [limtochess_mission_category_title_SCHEMA_CRAFT_DECK] — tekst] 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_mission_category_title_SCHEMA_CRAFT_DECK].content
   limit: do 120 znaków
   EN: Loadout
   PL: Skład
76. [Wydarzenia i Przepustka [limtochess_mission_category_title_SCHEMA_CRAFT_COMPLETION] — tekst] 완성
   źródło: LimtochessUI.json :: dataList[id=limtochess_mission_category_title_SCHEMA_CRAFT_COMPLETION].content
   limit: do 120 znaków
   EN: Cohesion
   PL: Ukończone
77. [Wydarzenia i Przepustka [limtochess_mission_category_title_SCHEMA_CRAFT_DECK_BUILDING] — tekst] 구축
   źródło: LimtochessUI.json :: dataList[id=limtochess_mission_category_title_SCHEMA_CRAFT_DECK_BUILDING].content
   limit: do 120 znaków
   EN: Crafting
   PL: Budowa
78. [Wydarzenia i Przepustka [limtochess_mission_category_title_SCHEMA_CRAFT_HARDSHIP] — tekst] 고난
   źródło: LimtochessUI.json :: dataList[id=limtochess_mission_category_title_SCHEMA_CRAFT_HARDSHIP].content
   limit: do 120 znaków
   EN: Obstacles
   PL: Trudy
79. [Wydarzenia i Przepustka [mission_ui_condition_tags_401001001] — tekst] 제 1도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401001001].content
   limit: do 120 znaków
   EN: Clear Schema 1 Boss Encounter
   PL: Ukończ walkę z bossem schematu 1
80. [Wydarzenia i Przepustka [mission_ui_condition_tags_401001002] — tekst] 제 2도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401001002].content
   limit: do 120 znaków
   EN: Clear Schema 2 Boss Encounter
   PL: Ukończ walkę z bossem schematu 2
81. [Wydarzenia i Przepustka [mission_ui_condition_tags_401001003] — tekst] 제 3도상 보스 전투 {0}회 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401001003].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Schema 3 Boss Encounter {0} time(s) (cumulative)
   PL: Ukończ walkę z bossem schematu 3 ({0} raz(y))
82. [Wydarzenia i Przepustka [mission_ui_condition_tags_401001005] — tekst] 제 4도상 보스 전투 {0}회 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401001005].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Schema 4 Boss Encounter {0} time(s) (cumulative)
   PL: Ukończ walkę z bossem schematu 4 ({0} raz(y))
83. [Wydarzenia i Przepustka [mission_ui_condition_tags_401001008] — tekst] 제 5도상 보스 전투 {0}회 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401001008].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Schema 5 Boss Encounter {0} time(s) (cumulative)
   PL: Ukończ walkę z bossem schematu 5 ({0} raz(y))
84. [Wydarzenia i Przepustka [mission_ui_condition_tags_401001012] — tekst] 정예 전투 누적 {0}회 승리
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401001012].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Elite Encounter {0} time(s) (cumulative)
   PL: Wygraj walki elitarne (łącznie {0} razy)
85. [Wydarzenia i Przepustka [mission_ui_condition_tags_401001013] — tekst] 도상 보스 전투 누적 {0}회 승리
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401001013].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Schema Boss Encounter {0} time(s) (cumulative)
   PL: Wygraj walki z bossem schematu (łącznie {0} razy)
86. [Wydarzenia i Przepustka [mission_ui_condition_tags_401002001] — tekst] 최종 보스 쥰 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401002001].content
   limit: do 120 znaków
   EN: Clear with Jun as the Final Boss
   PL: Ukończ z Jun jako ostatnim bossem
87. [Wydarzenia i Przepustka [mission_ui_condition_tags_401002002] — tekst] 선택지에서 "어딘가에서 나는 음악소리였다. 흥겨운 박자다." 선택으로 등장한 최종 보스 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401002002].content
   limit: do 160 znaków
   EN: Clear the Final Boss that spawns from choosing "Music drifting from somewhere. It's got a catchy beat." in a Choice Event
   PL: Pokonaj ostatniego bossa przywołanego wyborem: “Muzyka dobiegająca skądś z oddali. Skoczny rytm.”
88. [Wydarzenia i Przepustka [mission_ui_condition_tags_401002003] — tekst] 선택지에서 "어두워진 주변이다. 단말기를 꺼내 시간을 살펴보자." 선택으로 등장한 최종 보스 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401002003].content
   limit: do 190 znaków
   EN: Clear the Final Boss that spawns from choosing "The darkness closing in around me. Better take out my PDA and check the time." in a Choice Event
   PL: Pokonaj ostatniego bossa przywołanego wyborem: “Ściemniało się wokoło. Wyciągasz terminal i sprawdzasz godzinę.”
89. [Wydarzenia i Przepustka [mission_ui_condition_tags_401002004] — tekst] 선택지에서 "무언가가 짖고 있는 소리였다." 선택으로 등장한 최종 보스 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401002004].content
   limit: do 130 znaków
   EN: Clear the Final Boss that spawns from choosing "The sound of something barking..." in a Choice Event
   PL: Pokonaj ostatniego bossa przywołanego wyborem: “Coś szczekało.”
90. [Wydarzenia i Przepustka [mission_ui_condition_tags_401002005] — tekst] 선택지에서 "구름을 벤다." 선택으로 등장한 최종 보스 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401002005].content
   limit: do 120 znaków
   EN: Clear the Final Boss that spawns from choosing "Cut through the cumulus." in a Choice Event
   PL: Pokonaj ostatniego bossa przywołanego wyborem: “Rozcinasz chmurę.”
91. [Wydarzenia i Przepustka [mission_ui_condition_tags_401002006] — tekst] 선택지에서 "자장가가 들리는 쪽으로 따라간다." 선택으로 등장한 최종 보스 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401002006].content
   limit: do 120 znaków
   EN: Clear the Final Boss that spawns from choosing "Follow the lullaby." in a Choice Event
   PL: Pokonaj ostatniego bossa przywołanego wyborem: “Idziesz tam, skąd dobiega kołysanka.”
92. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003001] — tekst] 화상 키워드 인격 8명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003001].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 8+ Burn Keyword IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 8 Tożsamości ze słowem kluczowym Oparzenie
93. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003002] — tekst] 출혈 키워드 인격 8명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003002].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 8+ Bleed Keyword IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 8 Tożsamości ze słowem kluczowym Krwawienie
94. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003003] — tekst] 진동 키워드 인격 8명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003003].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 8+ Tremor Keyword IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 8 Tożsamości ze słowem kluczowym Drżenie
95. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003004] — tekst] 파열 키워드 인격 8명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003004].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 8+ Rupture Keyword IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 8 Tożsamości ze słowem kluczowym Rozerwanie
96. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003005] — tekst] 침잠 키워드 인격 8명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003005].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 8+ Sinking Keyword IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 8 Tożsamości ze słowem kluczowym Zatonięcie
97. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003006] — tekst] 호흡 키워드 인격 8명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003006].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 8+ Poise Keyword IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 8 Tożsamości ze słowem kluczowym Oddech
98. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003007] — tekst] 충전 키워드 인격 8명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003007].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 8+ Charge Keyword IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 8 Tożsamości ze słowem kluczowym Ładunek
99. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003008] — tekst] 참격 스킬을 둘 이상 보유한 인격 8명을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003008].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 8+ IDs that have 2+ Slash Skills
   PL: Ukończ walkę z bossem schematu 5, mając w składzie 8 Tożsamości z co najmniej 2 umiejętnościami Cięcia
100. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003009] — tekst] 관통 스킬을 둘 이상 보유한 인격 8명을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003009].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 8+ IDs that have 2+ Pierce Skills
   PL: Ukończ walkę z bossem schematu 5, mając w składzie 8 Tożsamości z co najmniej 2 umiejętnościami Przebicia
101. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003010] — tekst] 타격 스킬을 둘 이상 보유한 인격 8명을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003010].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 8+ IDs that have 2+ Blunt Skills
   PL: Ukończ walkę z bossem schematu 5, mając w składzie 8 Tożsamości z co najmniej 2 umiejętnościami Uderzenia
102. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003011] — tekst] H사 소속 인격 6명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003011].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 6+ "H Corp." IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 6 Tożsamości z H Corp.
103. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003012] — tekst] 거미집 소속 인격 6명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003012].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 6+ "The House of Spiders" IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 6 Tożsamości z Domu Pająków
104. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003013] — tekst] 검계 소속 인격 6명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003013].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 6+ "Blade Lineage" IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 6 Tożsamości Rodu Ostrza
105. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003014] — tekst] 시지프 소속 인격 6명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003014].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 6+ "Sisyphe" IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 6 Tożsamości z Sisyphe
106. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003015] — tekst] 라만차랜드 소속 인격 4명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003015].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 4+ "La Manchaland" IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 4 Tożsamości z La Manchaland
107. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003016] — tekst] 엄지 소속 인격 4명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003016].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 4+ "The Thumb" IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 4 Tożsamości Kciuka
108. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003017] — tekst] 검지 소속 인격 3명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003017].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 3+ "The Index" IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 3 Tożsamości Wskaziciela
109. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003018] — tekst] 중지 소속 인격 6명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003018].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 6+ "The Middle" IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 6 Tożsamości Środkowego Palca
110. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003019] — tekst] 약지 소속 인격 4명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003019].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 4+ "The Ring" IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 4 Tożsamości Serdecznego Palca
111. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003020] — tekst] 새벽 사무소 소속 인격 3명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003020].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 3+ "Dawn Office" IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 3 Tożsamości Biura Jutrzenka
112. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003021] — tekst] 쐐기 사무소 소속 인격 3명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003021].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 3+ "Wedge Office" IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 3 Tożsamości Biura Klin
113. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003022] — tekst] 자동 편성으로 시작한 판으로 제 5도상 보스 전투 클리어 {0}회
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003022].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Schema 5 Boss Encounter {0} time(s) in runs started as Randomized Team
   PL: Ukończ walkę z bossem schematu 5 w rozgrywce rozpoczętej składem automatycznym ({0} raz(y))
114. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003025] — tekst] 직접 편성에서 3코스트 이하 인격만 편성하고 시작하여 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003025].content
   limit: do 140 znaków
   EN: Clear Schema 5 Boss Encounter as a Manual Team with none of the starting IDs having Cost higher than 3
   PL: Ukończ walkę z bossem schematu 5, zaczynając składem ręcznym tylko z Tożsamościami o Cost 3 lub niższym
115. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003026] — tekst] 권장 구축력보다 낮은 구축력으로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003026].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss at Craftpower lower than the Recommended Craftpower
   PL: Ukończ walkę z bossem schematu 5, z siłą budowy niższą niż zalecana
116. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003027] — tekst] 구축력 800 이상으로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003027].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter at 800+ Craftpower
   PL: Ukończ walkę z bossem schematu 5, mając siłę budowy co najmniej 800
117. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003028] — tekst] 구축력 1,200 이상으로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003028].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter at 1,200+ Craftpower
   PL: Ukończ walkę z bossem schematu 5, mając siłę budowy co najmniej 1200
118. [Wydarzenia i Przepustka [mission_ui_condition_tags_401003029] — tekst] 구축력 1,500 이상으로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401003029].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter at 1,500+ Craftpower
   PL: Ukończ walkę z bossem schematu 5, mając siłę budowy co najmniej 1500
119. [Wydarzenia i Przepustka [mission_ui_condition_tags_401004001] — tekst] 동기화 4단계 인격 4명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401004001].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 4+ Uptie 4 IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 4 Tożsamości z synchronizacją 4. stopnia
120. [Wydarzenia i Przepustka [mission_ui_condition_tags_401004002] — tekst] 동기화 4단계 인격 6명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401004002].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 6+ Uptie 4 IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 6 Tożsamości z synchronizacją 4. stopnia
121. [Wydarzenia i Przepustka [mission_ui_condition_tags_401004003] — tekst] 동기화 4단계 인격 7명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401004003].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 7+ Uptie 4 IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 7 Tożsamości z synchronizacją 4. stopnia
122. [Wydarzenia i Przepustka [mission_ui_condition_tags_401004004] — tekst] 동기화 4단계 인격 8명 이상을 편성한 채로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401004004].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter with 8+ Uptie 4 IDs in the Team
   PL: Ukończ walkę z bossem schematu 5, mając w składzie co najmniej 8 Tożsamości z synchronizacją 4. stopnia
123. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005001] — tekst] 이상의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005001].content
   limit: do 150 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Yi Sang ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Yi Sanga (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
124. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005002] — tekst] 파우스트의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005002].content
   limit: do 150 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Faust ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Faust (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
125. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005003] — tekst] 돈키호테의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005003].content
   limit: do 160 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Don Quixote ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Don Quixote (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
126. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005004] — tekst] 료슈의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005004].content
   limit: do 150 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Ryōshū ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Ryōshū (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
127. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005005] — tekst] 뫼르소의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005005].content
   limit: do 160 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Meursault ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Meursaulta (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
128. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005006] — tekst] 홍루의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005006].content
   limit: do 150 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Hong Lu ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Hong Lu (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
129. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005007] — tekst] 히스클리프의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005007].content
   limit: do 160 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Heathcliff ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Heathcliffa (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
130. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005008] — tekst] 이스마엘의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005008].content
   limit: do 150 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Ishmael ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Ishmael (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
131. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005009] — tekst] 로쟈의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005009].content
   limit: do 150 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Rodion ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Rodion (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
132. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005010] — tekst] 싱클레어의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005010].content
   limit: do 150 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Sinclair ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Sinclaira (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
133. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005011] — tekst] 오티스의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005011].content
   limit: do 150 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Outis ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Outis (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
134. [Wydarzenia i Przepustka [mission_ui_condition_tags_401005012] — tekst] 그레고르의 인격을 동기화 4단계로 만들고 ZAYIN~WAW E.G.O를 모두 장착한 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005012].content
   limit: do 150 znaków
   EN: Clear Schema 5 Boss Encounter with an Uptie 4 Gregor ID who has an E.G.O equipped in each of the ZAYIN ~ WAW slots
   PL: Ukończ walkę z bossem schematu 5 z Tożsamością Gregora (synchronizacja 4. stopnia) i E.G.O w każdym slocie ZAYIN~WAW
135. [Wydarzenia i Przepustka [mission_ui_condition_tags_401006001] — tekst] 고난을 얻은 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401006001].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter while with Obstacle(s)
   PL: Ukończ walkę z bossem schematu 5, mając trudy
136. [Wydarzenia i Przepustka [mission_ui_condition_tags_401006002] — tekst] 제 5도상의 도상 왜곡을 얻은 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401006002].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter while with Schema 5's Schema Deformation
   PL: Ukończ walkę z bossem schematu 5, mając wypaczenie schematu 5
137. [Wydarzenia i Przepustka [mission_ui_condition_tags_401006003] — tekst] 고난과 제 5도상의 도상 왜곡을 얻은 상태로 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401006003].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter while with Obstacle(s) and Schema 5's Schema Deformation
   PL: Ukończ walkę z bossem schematu 5, mając trudy i wypaczenie schematu 5
138. [Wydarzenia i Przepustka [mission_ui_condition_tags_401006004] — tekst] 재도전 없이 제 5도상 보스 전투까지 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401006004].content
   limit: do 120 znaków
   EN: Clear up to Schema 5 Boss Encounter without Retries
   PL: Dojdź do walki z bossem schematu 5 i ukończ ją bez ponownych prób
139. [Wydarzenia i Przepustka [limtochess_egobar_hint_duel] — tekst] 합
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_hint_duel].content
   limit: do 120 znaków
   EN: Clash
   PL: Starcie
140. [Wydarzenia i Przepustka [limtochess_egobar_hint_duel_rate] — tekst] 합 {0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_hint_duel_rate].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clash {0}%
   PL: Starcie {0}%
141. [Wydarzenia i Przepustka [limtochess_egobar_hint_duel_predicted] — tekst] 합 예상
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_hint_duel_predicted].content
   limit: do 120 znaków
   EN: May Clash
   PL: Możliwe starcie
142. [Wydarzenia i Przepustka [limtochess_egobar_hint_onesided] — tekst] 일방
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_hint_onesided].content
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Wydarzenia i Przepustka [limtochess_egobar_hint_auto_target] — tekst] 자동
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_hint_auto_target].content
   limit: do 120 znaków
   EN: Auto
   PL: Auto
144. [Wydarzenia i Przepustka [limtochess_ink_pass_tab_mission] — tekst] 업적
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_tab_mission].content
   limit: do 120 znaków
   EN: Achievements
   PL: Osiągnięcia
145. [Wydarzenia i Przepustka [limtochess_egobar_notice_lack_item] — tekst] {0} {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_notice_lack_item].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: +{1} {0}
   PL: {0} {1}
146. [Wydarzenia i Przepustka [limtochess_roominfo_retry_label] — tekst] 재도전 기회
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_retry_label].content
   limit: do 120 znaków
   EN: Retries
   PL: Ponowne próby
147. [Wydarzenia i Przepustka [limtochess_roominfo_retry_count] — tekst] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_retry_count].content
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
148. [Wydarzenia i Przepustka [limtochess_bossreward_pack_grade_badge] — tekst] {0}-{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_pack_grade_badge].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}-{1}
   PL: {0}-{1}
149. [Wydarzenia i Przepustka [limtochess_bossreward_pack_sinner_joined] — tekst] 현재 편성 중
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_pack_sinner_joined].content
   limit: do 120 znaków
   EN: In Team
   PL: W składzie
150. [Wydarzenia i Przepustka [limtochess_ending_skip] — tekst] SKIP
   źródło: LimtochessUI.json :: dataList[id=limtochess_ending_skip].content
   limit: do 120 znaków
   EN: SKIP
   PL: SKIP
151. [Wydarzenia i Przepustka [limtochess_rerollrate_title] — tekst] 새로고침 확률
   źródło: LimtochessUI.json :: dataList[id=limtochess_rerollrate_title].content
   limit: do 120 znaków
   EN: Reshuffle Rates
   PL: Szanse przy odświeżaniu
152. [Wydarzenia i Przepustka [limtochess_rerollrate_desc] — tekst] 카드를 새로고침하면 아래 확률로 인격 · E.G.O가 등장합니다.\n등장 확률은 소수점 3번째 자리에서 버림한 수치이며, 실제 합산 확률은 100%에 맞추어 적용됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rerollrate_desc].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The following are the rates for Identity & E.G.O Reshuffling.\nThe rates have been rounded down to the 2nd decimal point; the actual sum of all rates is 100%.
   PL: Po odświeżeniu kart Tożsamości i E.G.O pojawiają się z poniższymi szansami.\nSzanse zaokrąglono w dół do 3. miejsca po przecinku; faktyczna suma wynosi 100%.
153. [Wydarzenia i Przepustka [limtochess_rerollrate_head_rate] — tekst] 확률
   źródło: LimtochessUI.json :: dataList[id=limtochess_rerollrate_head_rate].content
   limit: do 120 znaków
   EN: Rates
   PL: Szansa
154. [Wydarzenia i Przepustka [limtochess_map_hardship_run_notice] — tekst] ※ 고난은 이번 도상구축의 모든 전투에 적용됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_hardship_run_notice].content
   limit: do 120 znaków
   EN: ※ Obstacles will apply to all Encounters in this Schemacraft run.
   PL: ※ Trudy obowiązują we wszystkich walkach tej budowy schematu.
155. [Wydarzenia i Przepustka [limtochess_map_levelup_title] — tekst] LEVEL UP
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_levelup_title].content
   limit: do 120 znaków
   EN: LEVEL UP
   PL: LEVEL UP
156. [Wydarzenia i Przepustka [limtochess_map_levelup_card_gain] — tekst] Lv +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_levelup_card_gain].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Lv +{0}
   PL: Poz. +{0}
157. [Wydarzenia i Przepustka [limtochess_rerollrate_head_ego] — tekst] E.G.O 등급
   źródło: LimtochessUI.json :: dataList[id=limtochess_rerollrate_head_ego].content
   limit: do 120 znaków
   EN: E.G.O Tier
   PL: Ranga E.G.O
158. [Wydarzenia i Przepustka [limtochess_rerollrate_head_cost] — tekst] 인격 코스트
   źródło: LimtochessUI.json :: dataList[id=limtochess_rerollrate_head_cost].content
   limit: do 120 znaków
   EN: Identity Cost
   PL: Cost Tożsamości
159. [Wydarzenia i Przepustka [limtochess_report_attempt_no] — tekst] #{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_attempt_no].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: #{0}
   PL: #{0}
160. [Wydarzenia i Przepustka [limtochess_report_attempt_title] — tekst] 재시도
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_attempt_title].content
   limit: do 120 znaków
   EN: Retry
   PL: Ponów
161. [Wydarzenia i Przepustka [limtochess_battle_dealmeter_title] — tekst — tylko EN w danych gry] Display Damage Dealt Bar
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_dealmeter_title].content
   limit: do 120 znaków
   EN: Display Damage Dealt Bar
   PL: Pokaż pasek zadanych obrażeń
162. [Wydarzenia i Przepustka [limtochess_battleprep_exit] — tekst — tylko EN w danych gry] Exit
   źródło: LimtochessUI.json :: dataList[id=limtochess_battleprep_exit].content
   limit: do 120 znaków
   EN: Exit
   PL: Wyjdź
163. [Wydarzenia i Przepustka [limtochess_confirm_replace_accept] — tekst — tylko EN w danych gry] Replace
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_replace_accept].content
   limit: do 120 znaków
   EN: Replace
   PL: Wymień
164. [Wydarzenia i Przepustka [limtochess_confirm_replace_decline] — tekst — tylko EN w danych gry] Don't Replace
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_replace_decline].content
   limit: do 120 znaków
   EN: Don't Replace
   PL: Nie wymieniaj
165. [Wydarzenia i Przepustka [limtochess_tempt_roll_count] — tekst — tylko EN w danych gry] Die Rolls
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_roll_count].content
   limit: do 120 znaków
   EN: Die Rolls
   PL: Rzuty kością

## Wydarzenia i Przepustka: SchemaCraftChoice
- plik gry: `SchemaCraftChoice.json`

166. [Wydarzenia i Przepustka [schemacraft_choice_6_text] — tekst] 인적이 끊긴 정류장. 어디로 가는지도 어디서 왔는지도 모를 버스가 당신 앞에 멈춰섰어. 기다려온 시간에 보답하듯, 버스는 경적 한 번 울리지 않고 당신을 기다리지. 그러나 기다림은 오래지 않을 거야. 밤이 온 뒤에도, 뒷골목에는 한 번 더 밤이 찾아오기에… 서둘러 귀로를 정해야만 하겠지.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_6_text].content
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You find yourself at a bus stop, and there's not a soul in sight.\nA bus from nowhere pulls up in front of you; you have no idea where it's going.\nAs though returning the favor for all the time you've spent waiting, it waits patiently without so much as a honk.\nBut it won't wait for you forever.\nEven after night has fallen, the Backstreets have another night in store, after all...\nYou'd better decide how you're getting home, and quickly.
   PL: Przystanek, na którym nie ma żywej duszy. Autobus, o którym nie wiadomo, dokąd jedzie ani skąd przybył, zatrzymał się przed tobą. Jakby chciał wynagrodzić długie czekanie, czeka na ciebie, ani razu nie trąbiąc. Nie będzie jednak czekał długo. Bo w Zaułkach po nocy przychodzi jeszcze jedna noc… Trzeba czym prędzej wybrać drogę powrotną.
167. [Wydarzenia i Przepustka [schemacraft_choice_201_option_b_desc] — tekst] 잘그락거리는 사슬 소리. 과시하는 듯한 웃음 소리. 그래. 중지는 잊는 법이 없다. 그들에게 원한을 산 이상, 언제까지나 도망자 신세일 수밖에 없다. 결국은 어느 골목 어귀에서 그들과 마주치고 말 테니까.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_option_b_desc].content
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The clinking of chains. Laughter that wants to be heard.\nRight. The Middle never forgets.\nOnce you've earned their grudge, you can spend the rest of your life running...\nUntil one day, you find them waiting at the mouth of an alley you've stumbled into.
   PL: Brzęk łańcuchów. Śmiech jakby na pokaz. Tak. Środkowy Palec nie zapomina. Kto raz ściągnął na siebie ich urazę, na zawsze zostaje zbiegiem. Bo w końcu i tak natknie się na nich u wylotu któregoś zaułka.
168. [Wydarzenia i Przepustka [schemacraft_choice_202_option_b] — tekst] 구름을 흩어낸다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_202_option_b].content
   limit: do 120 znaków
   EN: Scatter away the cumulus.
   PL: Rozpraszasz chmurę.
169. [Wydarzenia i Przepustka [schemacraft_choice_202_option_b_desc] — tekst] 상상한 것이 마음에 들지 않는다면, 새로운 상상을 시작하면 될 뿐이다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_202_option_b_desc].content
   limit: do 120 znaków
   EN: Unpleasant imaginations are as easily dissipated as they are conceived.
   PL: Jeśli to, co sobie wyobrażasz, ci się nie podoba, wystarczy zacząć wyobrażać od nowa.
170. [Wydarzenia i Przepustka [schemacraft_choice_203_text] — tekst] 골목의 막다른 곳으로 왔네. 즉, 이번 훈련도 거의 끝나간다는 소리지. 이 골목의 끝에서 당신을 기다리고 있는 것이 무엇인지에 대해 떠올려봐. …들려? 자장가를 흥얼거리는 소리네. 기분 좋은 일을 앞두고 있는 듯한 콧노래야. 그리고 당신은 이 멜로디를 들어본 적이 있어. 자, 어떻게 하고 싶어?
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_203_text].content
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Finding yourself at a dead end of the alleyways could only mean one thing: this training, too, is nearing its end.\nTry to imagine what awaits you at the end of this street. ... Do you hear it? Someone's humming a lullaby, as though they're expecting something pleasant.\nIt's a tune you recognize.\nNow, what would you like to do?
   PL: Koniec ślepej uliczki. A więc i to szkolenie dobiega końca. Pomyśl, co czeka na ciebie u kresu tej uliczki. …Słyszysz? Ktoś nuci kołysankę. To nucenie kogoś, kto szykuje się na coś przyjemnego. A ty znasz już tę melodię. No więc, co chcesz zrobić?
171. [Wydarzenia i Przepustka [schemacraft_choice_203_option_a] — tekst] 자장가가 들리는 쪽으로 따라간다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_203_option_a].content
   limit: do 120 znaków
   EN: Follow the lullaby.
   PL: Idziesz tam, skąd dobiega kołysanka.
172. [Wydarzenia i Przepustka [schemacraft_choice_203_option_a_desc] — tekst] “아아, 오셨군요. 발밑 조심하세요. 공사를 시작하고 있거든요. 머지않아 저희들의 잃어버린 목소리를 만날 준비를 해야 하니까요.” 들뜬 목소리가 속삭이는 소리가 들린다. 머지않아 이 일대는 이들이 그토록 바라오던 명품관의 모습을 갖출지도 모른다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_203_option_a_desc].content
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Ah, so you've come. Please watch your step—the construction project for the renovation is soon to begin. We must prepare ourselves, for our lost Voice shall soon grace us with their presence."\nSomeone whispers excitedly. Perhaps this area will soon come to resemble the Luxury Hall they have coveted so.
   PL: “Ach, już tu jesteście. Proszę patrzeć pod nogi. Zaczynamy budowę. Niedługo musimy być gotowi na spotkanie z naszym utraconym głosem”. Słychać szept pełen ekscytacji. Być może wkrótce cała okolica przybierze kształt Działu luksusowego, o którym tak marzyli.
173. [Wydarzenia i Przepustka [schemacraft_choice_203_option_b] — tekst] 따라가지 않는다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_203_option_b].content
   limit: do 120 znaków
   EN: Don't follow the lullaby.
   PL: Nie idziesz za nią.
174. [Wydarzenia i Przepustka [schemacraft_choice_203_option_b_desc] — tekst] ‘당신이 마주하길 원하지 않는다면, 아직 끝에 다다를 필요는 없지.’ 이건 어차피 나를 부르는 노랫소리가 아니므로, 따라갈 필요는 없을 것이다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_203_option_b_desc].content
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'No need to reach the end yet if you would rather not face it.'\nI'm not the one this song is calling home. There shouldn't be any need for me to follow it.
   PL: ‘Skoro nie chcesz się z tym mierzyć, nie musisz jeszcze docierać do końca’. To i tak nie jest pieśń, która mnie woła, więc nie ma potrzeby za nią iść.
175. [Wydarzenia i Przepustka [schemacraft_ending_leruse_1] — tekst] “이방인들, 제 다리들을 꺾어 주저앉힌다고 하여… 붉은 신을 향한 우리의 기다림까지 잘라갈 수는 없답니다.”\n“이 요람이 완성된다면… 비로소…”
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_ending_leruse_1].content
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "You may break my legs and cast me into the dirt, strangers... But our collective longing for the Crimson God will not be yours to harvest."\n"Once this cradle is completed... we will... finally..."
   PL: “Obcy, możecie połamać mi nogi i powalić mnie na ziemię… ale naszego oczekiwania na Szkarłatnego Boga nie zdołacie nam odciąć”.\n“Gdy ta kołyska zostanie ukończona… wreszcie…”
176. [Wydarzenia i Przepustka [schemacraft_ending_leruse_2] — tekst] 숨소리가 멎어가면서도 그 자의 은은한 미소엔 흐트러짐이 없다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_ending_leruse_2].content
   limit: do 120 znaków
   EN: Her smile remains a steady arc even as she takes her final breaths.
   PL: Nawet gdy oddech już gaśnie, łagodny uśmiech na tej twarzy ani drgnie.
177. [Wydarzenia i Przepustka [schemacraft_ending_leruse_3] — tekst] “자, 이번 훈련은, 여기까지 하는 걸로 할까?”
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_ending_leruse_3].content
   limit: do 120 znaków
   EN: "That should be enough for today's training, hm?"
   PL: “No to jak, na tym kończymy dzisiejsze szkolenie?”
178. [Wydarzenia i Przepustka [schemacraft_ending_leruse_4] — tekst] 곧 뒷골목이 일렁이더니 눈 앞의 풍경은 흐려지기 시작했다. 이내 피로감이 몰려온다.\n나조차도 완벽히 몰랐던 내 머릿속을 도식화한다는 것은 쉬운 일은 아니었다.\n째깍임 소리에서 내 피로를 읽었는지 그자는 위로가 섞여 있는 말을 건넨다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_ending_leruse_4].content
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The Backstreets begin warping and shimmering before my eyes, turning hazy and unrecognizable. Then, exhaustion rushes in. Diagramming the inside of my own head was more taxing than I had thought; after all, not even I knew everything that's going on upstairs.\nMy tick-tocks must've been particularly sluggish, because she decided to chip in a few words of encouragement.
   PL: Wkrótce Zaułki zaczęły falować, a widok przed oczami się rozmywać. Zaraz potem ogarnęło mnie znużenie.\nNanieść na schemat wnętrze własnej głowy, której sam do końca nie znałem, nie było łatwo.\nWyczytawszy zmęczenie z mojego tykania, rzuca kilka słów pocieszenia.
179. [Wydarzenia i Przepustka [schemacraft_ending_leruse_5] — tekst] “처음에는 나도 쉽지 않았어, 한 번은 말이야, 잠깐 다른 딴 생각에 빠지느라고 등산로를 만들어 버렸지 뭐야? 백화점 안에 말이야, 후훗. 곧바로 다른 층 아래에 덮어놓았지만…”
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_ending_leruse_5].content
   limit: do 410 znaków
   EN: "It was pretty tough for me too, especially when I was just starting out. There was this one time I'd gotten so distracted that I accidentally manifested a mountain trail, fuhu. Imagine that, a mountain trail inside a department store! Of course, I buried it under another floor the moment I realized what I'd done..."
   PL: “Mnie też na początku nie było łatwo. Raz, wiesz, tak się zamyśliłam o czymś innym, że wyrósł mi górski szlak. W środku domu towarowego, hihi. Od razu przykryłam go innym piętrem…”
180. [Wydarzenia i Przepustka [schemacraft_ending_leruse_6] — tekst] “당신도 이젠 알잖아, 이건… 단순히 상상력만으로 이뤄지는 게 아니야. 세계에 대한 불안감, 상실감, 소외감이 우리를 이끌어가지. 그래도 이 정도면 준수한 성과였어. 이만 쉬도록 해.”
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_ending_leruse_6].content
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You must've learned enough by now to know that this place is more than just... a manifestation of your imagination. Anxiety, the sense of loss, of alienation about the world we live in... They're the kinds of things that lead us on. You've made decent progress, though.\nNow, get your rest in.
   PL: “Teraz już wiesz, że to… nie dzieje się z samej wyobraźni. Prowadzi nas niepokój o świat, poczucie straty, wyobcowanie. Mimo to poszło ci całkiem przyzwoicie. A teraz odpocznij”.
181. [Wydarzenia i Przepustka [schemacraft_ending_leruse_7] — tekst] 내 머릿속이 헤집어지는 경험은 썩 유쾌하진 않았다. 하지만 이것은 앞으로를, 그리고 언젠가를 위한 훈련일 것이다.\n또 있을지도 모르는 도상구축 훈련은 이렇게 마무리가 되었다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_ending_leruse_7].content
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I would be lying if I said the sensation of metaphorically tearing through my head made for an enjoyable experience. But I have a feeling that this is training for the days to come—for the future.\nWith that, this round of Schemacrafting training came to an end.\nUntil next time, if there is one.
   PL: Grzebanie w mojej głowie nie było szczególnie przyjemnym przeżyciem. Ale to pewnie szkolenie na przyszłość, na kiedyś.\nTak zakończyło się szkolenie z budowy schematu, które być może jeszcze się powtórzy.
