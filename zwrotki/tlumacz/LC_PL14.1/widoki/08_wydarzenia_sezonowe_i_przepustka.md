# Sezony, Przepustka Limbus (Battle Pass), Noc Walpurgii i wydarzenia specjalne — Limbus Company

Teksty wydarzeń sezonowych, misji Nocy Walpurgii, wydarzeń Intervallo, trybów specjalnych oraz nagród logowania.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Wydarzenia i Przepustka: LimtochessUI (część 1/2)
- plik gry: `LimtochessUI.json`

1. [Wydarzenia i Przepustka [limtochess_entrance_continue] — tekst] 이어하기
   źródło: LimtochessUI.json :: dataList[id=limtochess_entrance_continue].content
   limit: do 120 znaków
   EN: Continue
   PL: Kontynuuj
2. [Wydarzenia i Przepustka [limtochess_entrance_new_game] — tekst] 새로하기
   źródło: LimtochessUI.json :: dataList[id=limtochess_entrance_new_game].content
   limit: do 120 znaków
   EN: Fresh Start
   PL: Od nowa
3. [Wydarzenia i Przepustka [limtochess_entrance_pass] — tekst] 도상구축 패스
   źródło: LimtochessUI.json :: dataList[id=limtochess_entrance_pass].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Schemacraft\nPass
   PL: Przepustka\nBudowy schematu
4. [Wydarzenia i Przepustka [limtochess_entrance_overwrite_title] — tekst] 새로하기
   źródło: LimtochessUI.json :: dataList[id=limtochess_entrance_overwrite_title].content
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
5. [Wydarzenia i Przepustka [limtochess_entrance_overwrite_desc] — tekst] 진행 중인 도상구축을 종료하고 새로 시작하시겠습니까?\n확인 선택 시, 지금까지의 진행도에 따라 보상을 받은 다음 새롭게 시작합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_entrance_overwrite_desc].content
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Forfeit the Schemacraft run in progress and start a new run?\nSelecting "Confirm" will yield rewards based on your current Schemacraft progress first before the new run starts.
   PL: Zakończyć trwającą budowę schematu i zacząć od nowa?\nPo potwierdzeniu otrzymasz nagrody za dotychczasowy postęp i zaczniesz od początku.
6. [Wydarzenia i Przepustka [limtochess_mode_name] — tekst] 도상구축
   źródło: LimtochessUI.json :: dataList[id=limtochess_mode_name].content
   limit: do 120 znaków
   EN: Schemacraft
   PL: Budowa schematu
7. [Wydarzenia i Przepustka [limtochess_mode_title] — tekst] 도상구축 (베타)
   źródło: LimtochessUI.json :: dataList[id=limtochess_mode_title].content
   limit: do 120 znaków
   EN: Schemacraft (Beta)
   PL: Budowa schematu (beta)
8. [Wydarzenia i Przepustka [limtochess_entrance_enter] — tekst] 입장하기
   źródło: LimtochessUI.json :: dataList[id=limtochess_entrance_enter].content
   limit: do 120 znaków
   EN: Enter
   PL: Wejdź
9. [Wydarzenia i Przepustka [limtochess_entrance_auto_select_bonus] — tekst] 이번 플레이 시 자동 편성 새로고침 기회 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_entrance_auto_select_bonus].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Reshuffle Random Team +{0} more times for this run
   PL: Odświeżenia składu automatycznego w tej rozgrywce: +{0}
10. [Wydarzenia i Przepustka [limtochess_entrance_locked] — tekst] {0} 후 입장할 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_entrance_locked].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: May enter after {0}.
   PL: Wejście możliwe za: {0}.
11. [Wydarzenia i Przepustka [limtochess_room_type_start] — tekst] 시작 방
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_type_start].content
   limit: do 120 znaków
   EN: Starting Room
   PL: Pokój startowy
12. [Wydarzenia i Przepustka [limtochess_room_type_empty] — tekst] 빈 방
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_type_empty].content
   limit: do 120 znaków
   EN: Empty Room
   PL: Pusty pokój
13. [Wydarzenia i Przepustka [limtochess_room_type_normal] — tekst] 일반
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_type_normal].content
   limit: do 120 znaków
   EN: Regular
   PL: Normal
14. [Wydarzenia i Przepustka [limtochess_room_type_elite] — tekst] 정예
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_type_elite].content
   limit: do 120 znaków
   EN: Elite
   PL: Elita
15. [Wydarzenia i Przepustka [limtochess_room_type_rest] — tekst] 휴식
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_type_rest].content
   limit: do 120 znaków
   EN: Respite
   PL: Odpoczynek
16. [Wydarzenia i Przepustka [limtochess_room_type_temptation] — tekst] 유혹
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_type_temptation].content
   limit: do 120 znaków
   EN: Temptation
   PL: Pokusa
17. [Wydarzenia i Przepustka [limtochess_room_type_event] — tekst] 이벤트
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_type_event].content
   limit: do 120 znaków
   EN: Event
   PL: Wydarzenie
18. [Wydarzenia i Przepustka [limtochess_room_type_segment_boss] — tekst] 보스
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_type_segment_boss].content
   limit: do 120 znaków
   EN: Boss
   PL: Boss
19. [Wydarzenia i Przepustka [limtochess_room_type_final_boss] — tekst] 최종 보스
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_type_final_boss].content
   limit: do 120 znaków
   EN: Final Boss
   PL: Ostatni boss
20. [Wydarzenia i Przepustka [limtochess_roominfo_title_room] — tekst] 제 {0}도상 {1} #{2}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_title_room].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Schema {0} {1} #{2}
   PL: Schemat {0}: {1} #{2}
21. [Wydarzenia i Przepustka [limtochess_roominfo_bonus_none] — tekst] -
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_bonus_none].content
   limit: do 120 znaków
   EN: -
   PL: -
22. [Wydarzenia i Przepustka [limtochess_roominfo_bonus_mp_recover] — tekst] 정신력 회복 +{0} (방에 들어올 때 적용됨)
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_bonus_mp_recover].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: SP Healed +{0} (activates upon entering the room)
   PL: Odzysk Poczytalności +{0} (działa po wejściu do pokoju)
23. [Wydarzenia i Przepustka [limtochess_roominfo_bonus_mp_risk] — tekst] 정신력 손실 위험 -{0} (방에 들어올 때 적용됨)
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_bonus_mp_risk].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: SP Loss ={0} (activates upon entering the room)
   PL: Ryzyko utraty Poczytalności -{0} (działa po wejściu do pokoju)
24. [Wydarzenia i Przepustka [limtochess_roominfo_list_effect] — tekst] 효과
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_effect].content
   limit: do 120 znaków
   EN: Effects
   PL: Efekty
25. [Wydarzenia i Przepustka [limtochess_roominfo_list_penalty] — tekst] 패널티
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_penalty].content
   limit: do 120 znaków
   EN: Penalties
   PL: Kary
26. [Wydarzenia i Przepustka [limtochess_roominfo_list_event_boss] — tekst] 이번 도상구축의 끝에서 마주할 것을 그립니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_event_boss].content
   limit: do 120 znaków
   EN: Schematize what is to be encountered at the end of this Schemacraft.
   PL: Naszkicuj to, z czym przyjdzie się zmierzyć na końcu tej budowy schematu
27. [Wydarzenia i Przepustka [limtochess_roominfo_list_event_skip] — tekst] 고르지 않고 나가면 효과와 고난을 모두 받지 않습니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_event_skip].content
   limit: do 120 znaków
   EN: Leave without choosing to receive neither effects nor penalties
   PL: Wyjście bez wyboru: żadnych efektów ani trudów
28. [Wydarzenia i Przepustka [limtochess_roominfo_list_tempt_offer] — tekst] 입장 시, 인격 또는 E.G.O를 선택하여 받을 수 있습니다. (단, 선택하지 않아도 됩니다.)
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_tempt_offer].content
   limit: do 120 znaków
   EN: Upon entry, you may select an Identity or E.G.O to receive (you may also choose neither).
   PL: Po wejściu możesz wybrać i przyjąć Tożsamość lub E.G.O (nie musisz niczego wybierać).
29. [Wydarzenia i Przepustka [limtochess_roominfo_list_tempt_mp] — tekst] 제안에 따라 편성 인격 전원 정신력 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_tempt_mp].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Depending on the offer, SP {0} for all Identities in the team
   PL: Zależnie od oferty: Poczytalność wszystkich Tożsamości w składzie {0}
30. [Wydarzenia i Przepustka [limtochess_roominfo_list_rest_pick] — tekst] 들어가면 아래 휴식 효과 중 하나를 고릅니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_rest_pick].content
   limit: do 120 znaków
   EN: Upon entry, choose one of the Respite effects below
   PL: Po wejściu wybierasz jeden z poniższych efektów odpoczynku
31. [Wydarzenia i Przepustka [limtochess_roominfo_list_rest_mp] — tekst] 정신력 회복
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_rest_mp].content
   limit: do 120 znaków
   EN: Heal SP
   PL: Odzyskuje Poczytalność
32. [Wydarzenia i Przepustka [limtochess_roominfo_list_rest_reroll] — tekst] 새로고침 기회
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_rest_reroll].content
   limit: do 120 znaków
   EN: Reshuffles
   PL: Odświeżenia
33. [Wydarzenia i Przepustka [limtochess_roominfo_list_rest_syncup] — tekst] 편성 인격 1명 동기화 +1단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_rest_syncup].content
   limit: do 120 znaków
   EN: Uptie +1 for 1 Identity in the team
   PL: 1 Tożsamość w składzie: synchronizacja +1 stopień
34. [Wydarzenia i Przepustka [limtochess_roominfo_list_rest_freeroll_carry] — tekst] 추가 굴림 (쓰지 않은 추가 굴림은 다음 도상으로 이어집니다)
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_rest_freeroll_carry].content
   limit: do 120 znaków
   EN: Bonus Rolls (unused Bonus Rolls carry over to the next Schema)
   PL: Dodatkowe rzuty (niewykorzystane przechodzą do następnego schematu)
35. [Wydarzenia i Przepustka [limtochess_roominfo_list_event_pool] — tekst] 들어가면 아래 이벤트 중 하나가 나오며, 선택지 하나를 골라 효과를 받습니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_event_pool].content
   limit: do 120 znaków
   EN: Upon entry, one of the events below appears. Choose one of its options to receive its effect
   PL: Po wejściu trafiasz na jedno z poniższych wydarzeń; wybierz jedną opcję, by otrzymać jej efekt
36. [Wydarzenia i Przepustka [limtochess_roominfo_to_formation] — tekst] 편성 시작
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_to_formation].content
   limit: do 120 znaków
   EN: Deploy Team
   PL: Ustaw skład
37. [Wydarzenia i Przepustka [limtochess_roominfo_move] — tekst] 표상 진입
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_move].content
   limit: do 120 znaków
   EN: Enter Representation
   PL: Wejdź w wyobrażenie
38. [Wydarzenia i Przepustka [limtochess_roominfo_cannot_move] — tekst] 갈 수 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_cannot_move].content
   limit: do 120 znaków
   EN: Unreachable
   PL: Przejście niemożliwe
39. [Wydarzenia i Przepustka [limtochess_battleprep_step_formation] — tekst] 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_battleprep_step_formation].content
   limit: do 120 znaków
   EN: Team
   PL: Skład
40. [Wydarzenia i Przepustka [limtochess_battleprep_step_defense] — tekst] 방어 정책
   źródło: LimtochessUI.json :: dataList[id=limtochess_battleprep_step_defense].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Defense\nStrat.
   PL: Zasady\nobrony
41. [Wydarzenia i Przepustka [limtochess_battleprep_step_briefing] — tekst] 브리핑
   źródło: LimtochessUI.json :: dataList[id=limtochess_battleprep_step_briefing].content
   limit: do 120 znaków
   EN: Briefing
   PL: Odprawa
42. [Wydarzenia i Przepustka [limtochess_battleprep_back] — tekst] 뒤로
   źródło: LimtochessUI.json :: dataList[id=limtochess_battleprep_back].content
   limit: do 120 znaków
   EN: Back
   PL: Wstecz
43. [Wydarzenia i Przepustka [limtochess_packpreview_grade] — tekst] {0}등급
   źródło: LimtochessUI.json :: dataList[id=limtochess_packpreview_grade].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Tier {0}
   PL: Ranga {0}
44. [Wydarzenia i Przepustka [limtochess_packpreview_label_random] — tekst] 무작위
   źródło: LimtochessUI.json :: dataList[id=limtochess_packpreview_label_random].content
   limit: do 120 znaków
   EN: Random
   PL: Losowy
45. [Wydarzenia i Przepustka [limtochess_pack_mix_identity] — tekst] 인격 {0}개 중 {1}개 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_mix_identity].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Obtain {1} of {0} Identities
   PL: Tożsamości: otrzymujesz {1} z {0}
46. [Wydarzenia i Przepustka [limtochess_pack_mix_ego] — tekst] E.G.O {0}개 중 {1}개 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_mix_ego].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Obtain {1} of {0} E.G.O
   PL: E.G.O: otrzymujesz {1} z {0}
47. [Wydarzenia i Przepustka [limtochess_pack_keep_identity] — tekst] 인격 {0}명
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_keep_identity].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Identities
   PL: Tożsamości: {0}
48. [Wydarzenia i Przepustka [limtochess_pack_keep_ego] — tekst] E.G.O {0}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_keep_ego].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: E.G.O: {0}
   PL: E.G.O: {0}
49. [Wydarzenia i Przepustka [limtochess_pack_keep_suffix] — tekst] 획득 가능
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_keep_suffix].content
   limit: do 120 znaków
   EN: Available
   PL: do zdobycia
50. [Wydarzenia i Przepustka [limtochess_pack_mix_identity_none] — tekst] 인격 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_mix_identity_none].content
   limit: do 120 znaków
   EN: No Identities
   PL: Brak Tożsamości
51. [Wydarzenia i Przepustka [limtochess_pack_mix_ego_none] — tekst] E.G.O 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_mix_ego_none].content
   limit: do 120 znaków
   EN: No E.G.O
   PL: Brak E.G.O
52. [Wydarzenia i Przepustka [limtochess_pack_cost] — tekst] COST {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: COST {0}
   PL: COST {0}
53. [Wydarzenia i Przepustka [limtochess_packpreview_tier_line] — tekst] {0} / {1}명
   źródło: LimtochessUI.json :: dataList[id=limtochess_packpreview_tier_line].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} / {1} Identities
   PL: {0} / Tożsamości: {1}
54. [Wydarzenia i Przepustka [limtochess_personality_name] — tekst] {0} {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_personality_name].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} {1}
   PL: {0} {1}
55. [Wydarzenia i Przepustka [limtochess_level] — tekst] Lv {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_level].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Lv {0}
   PL: Poz. {0}
56. [Wydarzenia i Przepustka [limtochess_battleprep_start] — tekst] 전투 시작
   źródło: LimtochessUI.json :: dataList[id=limtochess_battleprep_start].content
   limit: do 120 znaków
   EN: To Battle!
   PL: Rozpocznij walkę
57. [Wydarzenia i Przepustka [limtochess_defense_option_placeholder] — tekst] N
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_option_placeholder].content
   limit: do 120 znaków
   EN: N
   PL: N
58. [Wydarzenia i Przepustka [limtochess_defense_option_queue] — tekst] {0}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_option_queue].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: x{0}
   PL: x{0}
59. [Wydarzenia i Przepustka [limtochess_defense_type_guard] — tekst] 방어
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_type_guard].content
   limit: do 120 znaków
   EN: Guard
   PL: Obrona
60. [Wydarzenia i Przepustka [limtochess_defense_type_evade] — tekst] 회피
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_type_evade].content
   limit: do 120 znaków
   EN: Evade
   PL: Unik
61. [Wydarzenia i Przepustka [limtochess_defense_type_counter] — tekst] 반격
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_type_counter].content
   limit: do 120 znaków
   EN: Counter
   PL: Kontra
62. [Wydarzenia i Przepustka [limtochess_defense_preset_name_0] — tekst] 쓰지 않음
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_name_0].content
   limit: do 120 znaków
   EN: Don't defend
   PL: Nie używaj
63. [Wydarzenia i Przepustka [limtochess_defense_preset_name_4] — tekst] 공격받을 때
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_name_4].content
   limit: do 120 znaków
   EN: When under attack
   PL: Przy ataku na siebie
64. [Wydarzenia i Przepustka [limtochess_defense_preset_name_6] — tekst] 사망 위험
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_name_6].content
   limit: do 120 znaków
   EN: Deadly premonition
   PL: Śmiertelne zagrożenie
65. [Wydarzenia i Przepustka [limtochess_defense_preset_name_7] — tekst] 강한 공격을 받을 때
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_name_7].content
   limit: do 120 znaków
   EN: When under powerful attack
   PL: Przy silnym ataku
66. [Wydarzenia i Przepustka [limtochess_defense_preset_name_11] — tekst] 대기 스킬 중 같은 속성 {0}개 이상
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_name_11].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}+ Reson. with Def. Skill Affinity
   PL: Umiejętności jednego typu w kolejce: {0}+
67. [Wydarzenia i Przepustka [limtochess_defense_preset_name_12] — tekst] 고유 조건
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_name_12].content
   limit: do 120 znaków
   EN: Unique conditions
   PL: Warunek własny
68. [Wydarzenia i Przepustka [limtochess_defense_preset_desc_0] — tekst] 수비 스킬을 쓰지 않습니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_desc_0].content
   limit: do 120 znaków
   EN: Does not use Defense Skills
   PL: Nie używa umiejętności obronnych
69. [Wydarzenia i Przepustka [limtochess_defense_preset_desc_4] — tekst] 자신에게 공격 스킬을 사용하려는 적이 있을 때
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_desc_4].content
   limit: do 120 znaków
   EN: When an enemy is about to use an Attack Skill on this unit
   PL: Gdy wróg zamierza użyć na tej jednostce umiejętności ataku
70. [Wydarzenia i Przepustka [limtochess_defense_preset_desc_6] — tekst] 사망할 정도의 피해를 받을 것 같을 때
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_desc_6].content
   limit: do 120 znaków
   EN: When this unit is about to take mortal damage
   PL: Gdy grożą śmiertelne obrażenia
71. [Wydarzenia i Przepustka [limtochess_defense_preset_desc_7] — tekst] 자신에게 스킬 3 또는 강화 스킬 3을 사용하려는 적이 있을 때
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_desc_7].content
   limit: do 120 znaków
   EN: When an enemy is about to use its Skill 3 or Empowered Skill 3 on this unit
   PL: Gdy wróg zamierza użyć na tej jednostce umiejętności 3 lub wzmocnionej umiejętności 3
72. [Wydarzenia i Przepustka [limtochess_defense_preset_desc_11] — tekst] 대기 중인 스킬에 같은 속성이 {0}개 이상일 때
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_desc_11].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: When there are {0} or more Skills of the same Affinity in the queue
   PL: Gdy w kolejce są umiejętności tego samego typu w liczbie co najmniej {0}
73. [Wydarzenia i Przepustka [limtochess_defense_preset_desc_12] — tekst] 이 인격의 고유 조건이 충족될 때
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_preset_desc_12].content
   limit: do 120 znaków
   EN: When Identity-specific conditions are filled
   PL: Gdy spełniony jest własny warunek tej Tożsamości
74. [Wydarzenia i Przepustka [limtochess_defense_default] — tekst] 기본 설정
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_default].content
   limit: do 120 znaków
   EN: Default
   PL: Ustawienia ogólne
75. [Wydarzenia i Przepustka [limtochess_defense_all_default] — tekst] 전원 기본값으로
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_all_default].content
   limit: do 120 znaków
   EN: Set All to Default
   PL: Wszystkim domyślne
76. [Wydarzenia i Przepustka [limtochess_defense_all_selected] — tekst] 선택한 인격 설정을 전원에 적용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_all_selected].content
   limit: do 120 znaków
   EN: Apply Selected Identity's Settings to All
   PL: Zastosuj ustawienia wybranej Tożsamości do wszystkich
77. [Wydarzenia i Przepustka [limtochess_defense_all_none] — tekst] 전원 쓰지 않음
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_all_none].content
   limit: do 120 znaków
   EN: No One Defends
   PL: Nikt się nie broni
78. [Wydarzenia i Przepustka [limtochess_briefing_average_level] — tekst] 평균 레벨
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_average_level].content
   limit: do 120 znaków
   EN: Avg. Lvl
   PL: Średni poziom
79. [Wydarzenia i Przepustka [limtochess_briefing_enemy_status] — tekst] 적 스테이터스
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_enemy_status].content
   limit: do 120 znaków
   EN: Enemy Status
   PL: Statystyki wroga
80. [Wydarzenia i Przepustka [limtochess_briefing_speed] — tekst] 속도
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_speed].content
   limit: do 120 znaków
   EN: Speed
   PL: Szybkość
81. [Wydarzenia i Przepustka [limtochess_briefing_ally] — tekst] 아군
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_ally].content
   limit: do 120 znaków
   EN: Allies
   PL: Sojusznicy
82. [Wydarzenia i Przepustka [limtochess_briefing_enemy] — tekst] 적
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_enemy].content
   limit: do 120 znaków
   EN: Enemies
   PL: Wróg
83. [Wydarzenia i Przepustka [limtochess_briefing_headcount] — tekst] 인원
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_headcount].content
   limit: do 120 znaków
   EN: Unit Count
   PL: Liczebność
84. [Wydarzenia i Przepustka [limtochess_briefing_threat_0] — tekst] 여유
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_threat_0].content
   limit: do 120 znaków
   EN: Low
   PL: Niskie
85. [Wydarzenia i Przepustka [limtochess_briefing_threat_1] — tekst] 보통
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_threat_1].content
   limit: do 120 znaków
   EN: Moderate
   PL: Norma
86. [Wydarzenia i Przepustka [limtochess_briefing_threat_2] — tekst] 위험
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_threat_2].content
   limit: do 120 znaków
   EN: High
   PL: Wysokie
87. [Wydarzenia i Przepustka [limtochess_briefing_threat_3] — tekst] 절망
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_threat_3].content
   limit: do 120 znaków
   EN: Dire
   PL: Rozpacz
88. [Wydarzenia i Przepustka [limtochess_briefing_script_0] — tekst] 일반
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_script_0].content
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
89. [Wydarzenia i Przepustka [limtochess_briefing_script_1] — tekst] 정예
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_script_1].content
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
90. [Wydarzenia i Przepustka [limtochess_briefing_script_2] — tekst] 보스
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_script_2].content
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
91. [Wydarzenia i Przepustka [limtochess_briefing_wave_tag] — tekst] 웨이브 x{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_wave_tag].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Wave x{0}
   PL: Fala x{0}
92. [Wydarzenia i Przepustka [limtochess_briefing_enemy_count] — tekst] x{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_enemy_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: x{0}
   PL: x{0}
93. [Wydarzenia i Przepustka [limtochess_briefing_refill] — tekst] 전투 중 적 {0}명이 추가로 등장합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_refill].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} enemy reinforcement units will appear.
   PL: W trakcie walki pojawią się dodatkowi wrogowie: {0}.
94. [Wydarzenia i Przepustka [limtochess_briefing_no_refill] — tekst] 추가로 등장하는 적이 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_no_refill].content
   limit: do 120 znaków
   EN: No additional enemies will appear.
   PL: Nie pojawią się dodatkowi wrogowie.
95. [Wydarzenia i Przepustka [limtochess_briefing_speed_faster] — tekst] 아군이 대체로 먼저 움직입니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_speed_faster].content
   limit: do 120 znaków
   EN: Allies generally act first.
   PL: Sojusznicy zwykle ruszają się pierwsi.
96. [Wydarzenia i Przepustka [limtochess_briefing_speed_slower] — tekst] 적이 대체로 먼저 움직입니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_speed_slower].content
   limit: do 120 znaków
   EN: Enemies generally act first.
   PL: Wrogowie zwykle ruszają się pierwsi.
97. [Wydarzenia i Przepustka [limtochess_briefing_speed_similar] — tekst] 아군과 적의 속도가 비슷합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_speed_similar].content
   limit: do 120 znaków
   EN: Allies and enemies have similar Speed.
   PL: Szybkość sojuszników i wrogów jest podobna.
98. [Wydarzenia i Przepustka [limtochess_briefing_multi_action_tag] — tekst] 연속 행동 x{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_multi_action_tag].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Consecutive Actions x{0}
   PL: Ciągłe działania x{0}
99. [Wydarzenia i Przepustka [limtochess_briefing_multi_action_grow_tag] — tekst] 연속 행동 x{0}→x{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_multi_action_grow_tag].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Consecutive Actions x{0}→x{1}
   PL: Ciągłe działania x{0}→x{1}
100. [Wydarzenia i Przepustka [limtochess_packselect_my_deck] — tekst] 편성 확인
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_my_deck].content
   limit: do 120 znaków
   EN: View Team
   PL: Sprawdź skład
101. [Wydarzenia i Przepustka [limtochess_packselect_deck_tag] — tekst] {0} {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_deck_tag].content
   (powtórzenie elementu 54 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Wydarzenia i Przepustka [limtochess_packselect_reroll] — tekst] 새로고침 기회
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_reroll].content
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
103. [Wydarzenia i Przepustka [limtochess_packselect_deck_count] — tekst] 전투 편성에 {0}명
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_deck_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} in Team
   PL: W składzie do walki: {0}
104. [Wydarzenia i Przepustka [limtochess_packselect_swap] — tekst] 팩 새로고침
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_swap].content
   limit: do 120 znaków
   EN: Reshuffle Pack
   PL: Odśwież pakiet
105. [Wydarzenia i Przepustka [limtochess_packselect_swap_cost] — tekst] 팩 교체 · 기회 소모량 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_swap_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Reroll Pack · Uses {0} Rerolls
   PL: Wymiana pakietu · koszt odświeżeń: {0}
106. [Wydarzenia i Przepustka [limtochess_packselect_swap_done] — tekst] 새로고침 완료
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_swap_done].content
   limit: do 120 znaków
   EN: Reshuffled
   PL: Odświeżono
107. [Wydarzenia i Przepustka [limtochess_packselect_card_reroll] — tekst] 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_card_reroll].content
   limit: do 120 znaków
   EN: Replace
   PL: Wymień
108. [Wydarzenia i Przepustka [limtochess_packselect_rest_title] — tekst] 이 방의 팩 목록
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_rest_title].content
   limit: do 120 znaków
   EN: Packs in This Room
   PL: Pakiety w tym pokoju
109. [Wydarzenia i Przepustka [limtochess_packselect_rest_desc] — tekst] 팩 교체 시 아래 팩 중 하나로 바뀝니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_rest_desc].content
   limit: do 120 znaków
   EN: Reshuffle to replace the current pack with one of the packs below
   PL: Po wymianie trafisz na jeden z poniższych pakietów
110. [Wydarzenia i Przepustka [limtochess_packselect_open_pack] — tekst] 팩 열기
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_open_pack].content
   limit: do 120 znaków
   EN: Open Pack
   PL: Otwórz pakiet
111. [Wydarzenia i Przepustka [limtochess_packselect_open_pack_mix] — tekst] 팩 열기 · 인격 {0} · E.G.O {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_open_pack_mix].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Open Pack · {0} Identities · {1} E.G.O
   PL: Otwórz pakiet · Tożsamości: {0} · E.G.O: {1}
112. [Wydarzenia i Przepustka [limtochess_packselect_open_pack_step] — tekst] {0} ({1}/{2})
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_open_pack_step].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0} ({1}/{2})
   PL: {0} ({1}/{2})
113. [Wydarzenia i Przepustka [limtochess_packselect_odds_cost] — tekst] 인격 코스트
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_odds_cost].content
   limit: do 120 znaków
   EN: Identity Cost
   PL: Cost Tożsamości
114. [Wydarzenia i Przepustka [limtochess_packselect_odds_ego] — tekst] E.G.O 등급
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_odds_ego].content
   limit: do 120 znaków
   EN: E.G.O Tier
   PL: Ranga E.G.O
115. [Wydarzenia i Przepustka [limtochess_packselect_odds_sync] — tekst] 카드 동기화
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_odds_sync].content
   limit: do 120 znaków
   EN: Uptie Card
   PL: Karta synchronizacji
116. [Wydarzenia i Przepustka [limtochess_packselect_odds_item_cost] — tekst] COST {0} {1}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_odds_item_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: COST {0} {1}%
   PL: COST {0} {1}%
117. [Wydarzenia i Przepustka [limtochess_packselect_odds_item_sync] — tekst] 동기화 {0}단계 {1}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_odds_item_sync].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Uptie {0} {1}%
   PL: Synchronizacja {0}. stopnia {1}%
118. [Wydarzenia i Przepustka [limtochess_packselect_odds_item] — tekst] {0} {1}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_odds_item].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} {1}%
   PL: {0} {1}%
119. [Wydarzenia i Przepustka [limtochess_packselect_pack_title] — tekst] [ {0} ] 팩
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_pack_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: [ {0} ] Pack
   PL: Pakiet [ {0} ]
120. [Wydarzenia i Przepustka [limtochess_packselect_confirm] — tekst] 확정
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_confirm].content
   limit: do 120 znaków
   EN: Confirm
   PL: Pewne
121. [Wydarzenia i Przepustka [limtochess_packselect_confirm_count] — tekst] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_confirm_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}/{1}%
   PL: {0}/{1}
122. [Wydarzenia i Przepustka [limtochess_packselect_confirm_preview] — tekst] 선택 항목
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_confirm_preview].content
   limit: do 120 znaków
   EN: Selected:
   PL: Wybrane pozycje
123. [Wydarzenia i Przepustka [limtochess_packselect_toggle_recruit] — tekst] 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_recruit].content
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
124. [Wydarzenia i Przepustka [limtochess_packselect_toggle_replace] — tekst] 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_replace].content
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Wydarzenia i Przepustka [limtochess_packselect_toggle_fragment] — tekst] 조각
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_fragment].content
   limit: do 120 znaków
   EN: Sliver
   PL: Odłamek
126. [Wydarzenia i Przepustka [limtochess_packselect_toggle_syncup] — tekst] 동기화
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_syncup].content
   limit: do 120 znaków
   EN: Uptie
   PL: Synchronizacja
127. [Wydarzenia i Przepustka [limtochess_packselect_desc_recruit] — tekst] 편성에 추가됩니다.\n동기화 {0}단계로 시작
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_desc_recruit].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Add to the team.\nStarts at Uptie {0}.
   PL: Dołącza do składu.\nZaczyna z synchronizacją {0}. stopnia
128. [Wydarzenia i Przepustka [limtochess_packselect_desc_replace] — tekst] 선택 시 현재 인격\n[{0}](과/와) 교체됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_desc_replace].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Replaces the current Identity, [{0}].
   PL: Po wybraniu zastąpi obecną Tożsamość\n[{0}].
129. [Wydarzenia i Przepustka [limtochess_packselect_desc_ego_equip] — tekst] 선택 시 빈 {0} 칸에 장착합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_desc_ego_equip].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Equip in the empty {0} slot.
   PL: Po wybraniu zajmie pusty slot {0}.
130. [Wydarzenia i Przepustka [limtochess_packselect_ego_tier] — tekst] 환상 해석 {0}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_ego_tier].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Threadspin Tier {0}
   PL: Interpretacja Anomalii: etap {0}
131. [Wydarzenia i Przepustka [limtochess_packselect_sync_change] — tekst] 동기화 {0}단계 → 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_sync_change].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Uptie {0} → Uptie {1}
   PL: Synchronizacja {0}. stopnia → {1}. stopnia
132. [Wydarzenia i Przepustka [limtochess_packselect_summary_recruit] — tekst] {0} 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_recruit].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Recruit {0}
   PL: Do składu: {0}
133. [Wydarzenia i Przepustka [limtochess_packselect_summary_replace] — tekst] {0} 인격 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_replace].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Replace {0} Identity
   PL: Wymiana Tożsamości: {0}
134. [Wydarzenia i Przepustka [limtochess_packselect_summary_syncup] — tekst] {0} 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_syncup].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} Uptie {1}
   PL: {0}: synchronizacja {1}. stopnia
135. [Wydarzenia i Przepustka [limtochess_packselect_summary_fragment] — tekst] {0} 조각 획득 (동기화에 필요한 조각 {2}개 중 {1}개)
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_fragment].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {2}, {1}
   EN: {0}'s Slivers obtained ({1} out of {2} Slivers required for Uptying)
   PL: Odłamki zdobyte: {0} ({1} z {2} potrzebnych do synchronizacji)
136. [Wydarzenia i Przepustka [limtochess_packselect_summary_fragment_keep] — tekst] {0} 조각 보관 {1}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_fragment_keep].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Obtain {1} {0} Sliver(s)
   PL: Zachowane odłamki {0}: {1}
137. [Wydarzenia i Przepustka [limtochess_packselect_summary_fragment_generic] — tekst] {0} 범용 조각 +{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_fragment_generic].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Universal Sliver +{1} obtained by {0}
   PL: {0}: uniwersalne odłamki +{1}
138. [Wydarzenia i Przepustka [limtochess_packselect_summary_none] — tekst] 선택한 인격 · E.G.O가 없습니다.\n※ 인격 동기화 필요 조각 (동기화 1/2/3단계) : 2/3/3개
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_none].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: No Identity / E.G.O Selected.\n※ Need 2/3/3 Slivers for ID Uptie 1/2/3, respectively
   PL: Nie wybrano Tożsamości ani E.G.O.\n※ Odłamki potrzebne do synchronizacji (stopień 1/2/3): 2/3/3
139. [Wydarzenia i Przepustka [limtochess_packselect_summary_ego_equip] — tekst] {0} E.G.O 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_equip].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Equip {0} E.G.O
   PL: Załóż E.G.O: {0}
140. [Wydarzenia i Przepustka [limtochess_packselect_summary_ego_replace] — tekst] {0} E.G.O 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_replace].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Replace {0} E.G.O
   PL: Wymiana E.G.O: {0}
141. [Wydarzenia i Przepustka [limtochess_packselect_full] — tekst] 고를 수 있는 카드는 {0}장까지입니다. 고른 카드를 눌러 뺄 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_full].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: You can select up to {0} cards. Select a chosen card again to remove it.
   PL: Możesz wybrać maksymalnie kart: {0}. Kliknij wybraną kartę, aby ją usunąć.
142. [Wydarzenia i Przepustka [limtochess_packselect_full_identity] — tekst] 인격은 {0}장까지 고를 수 있습니다. 고른 카드를 눌러 뺄 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_full_identity].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: You can select up to {0} Identities. Select a chosen card again to remove it.
   PL: Możesz wybrać maksymalnie kart Tożsamości: {0}. Kliknij wybraną kartę, aby ją usunąć.
143. [Wydarzenia i Przepustka [limtochess_packselect_full_ego] — tekst] E.G.O는 {0}장까지 고를 수 있습니다. 고른 카드를 눌러 뺄 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_full_ego].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: You can select up to {0} E.G.O cards. Select a chosen card again to remove it.
   PL: Możesz wybrać maksymalnie kart E.G.O: {0}. Kliknij wybraną kartę, aby ją usunąć.
144. [Wydarzenia i Przepustka [limtochess_packselect_count_identity] — tekst] 인격 {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_count_identity].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: ID {0}/{1}
   PL: Tożsamości {0}/{1}
145. [Wydarzenia i Przepustka [limtochess_packselect_count_ego] — tekst] E.G.O {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_count_ego].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: E.G.O {0}/{1}
   PL: E.G.O {0}/{1}
146. [Wydarzenia i Przepustka [limtochess_packselect_need_identity] — tekst] 인격을 {0}장 더 골라야 확정할 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_need_identity].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Select {0} more Identity card(s) to confirm.
   PL: Aby potwierdzić, wybierz jeszcze karty Tożsamości: {0}.
147. [Wydarzenia i Przepustka [limtochess_packselect_need_ego] — tekst] E.G.O를 {0}장 더 골라야 확정할 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_need_ego].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Select {0} more E.G.O card(s) to confirm.
   PL: Aby potwierdzić, wybierz jeszcze karty E.G.O: {0}.
148. [Wydarzenia i Przepustka [limtochess_packselect_need_both] — tekst] 인격 {0}장, E.G.O {1}장을 더 골라야 확정할 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_need_both].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Select {0} more Identity card(s) and {1} more E.G.O card(s) to confirm.
   PL: Aby potwierdzić, wybierz jeszcze karty: Tożsamości {0}, E.G.O {1}.
149. [Wydarzenia i Przepustka [limtochess_roster_count] — tekst] 편성 {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Team {0}/{1}
   PL: Skład {0}/{1}
150. [Wydarzenia i Przepustka [limtochess_roster_replace_note] — tekst] 현재 도상의 편성 최대 인원({0}명)에 도달하여 {1}명을 제외해야 합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_note].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: The team size limit for this Schema ({0}) has been reached. Remove {1} member(s).
   PL: Osiągnięto limit składu w tym schemacie ({0}). Trzeba usunąć: {1}.
151. [Wydarzenia i Przepustka [limtochess_confirm_unclaimed_title] — tekst] 받지 않은 보상이 있습니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_unclaimed_title].content
   limit: do 120 znaków
   EN: You have unclaimed rewards.
   PL: Masz nieodebrane nagrody
152. [Wydarzenia i Przepustka [limtochess_confirm_unclaimed_desc] — tekst] {0}\n이대로 진행하시겠습니까?
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_unclaimed_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0}\nProceed anyway?
   PL: {0}\nKontynuować?
153. [Wydarzenia i Przepustka [limtochess_confirm_overwrite_title] — tekst] 새 판 시작
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_overwrite_title].content
   limit: do 120 znaków
   EN: Fresh Start
   PL: Nowa rozgrywka
154. [Wydarzenia i Przepustka [limtochess_packselect_reroll_bonus_title] — tekst] 새로고침 기회 보너스
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_reroll_bonus_title].content
   limit: do 120 znaków
   EN: Bonus Reshuffle
   PL: Premia odświeżeń
155. [Wydarzenia i Przepustka [limtochess_packselect_reroll_count] — tekst] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_reroll_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}/{1}
   PL: {0}/{1}
156. [Wydarzenia i Przepustka [limtochess_elite_swap_title] — tekst] 인격 교체 : {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_swap_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Identity Replacement: {0}
   PL: Wymiana Tożsamości: {0}
157. [Wydarzenia i Przepustka [limtochess_elite_swap_head] — tekst] 바꿀 대상
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_swap_head].content
   limit: do 120 znaków
   EN: Identity to Replace
   PL: Kogo wymienić
158. [Wydarzenia i Przepustka [limtochess_elite_personality_sync] — tekst] {0} 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_personality_sync].content
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
159. [Wydarzenia i Przepustka [limtochess_elite_recruit_title] — tekst] 편성 : {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_recruit_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Recruit: {0}
   PL: Do składu: {0}
160. [Wydarzenia i Przepustka [limtochess_elite_replace_title] — tekst] 교체 : {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_replace_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Replace: {0}
   PL: Wymiana: {0}
161. [Wydarzenia i Przepustka [limtochess_elite_keyword_head] — tekst] 동기화 {0}단계 인격
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_keyword_head].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Uptie {0} Identity
   PL: Tożsamość z synchronizacją {0}. stopnia
162. [Wydarzenia i Przepustka [limtochess_elite_base_ego] — tekst] 수감자 기본 E.G.O
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_base_ego].content
   limit: do 120 znaków
   EN: Sinner's Base E.G.O
   PL: Podstawowe E.G.O Grzesznika
163. [Wydarzenia i Przepustka [limtochess_elite_growth_title] — tekst] 성장 : 조각 +{0}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_growth_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Upgrade: Slivers +{0}
   PL: Rozwój: odłamki +{0}
164. [Wydarzenia i Przepustka [limtochess_elite_growth_head] — tekst] 전투 편성 내 수감자 1명에게 조각 부여
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_growth_head].content
   limit: do 120 znaków
   EN: Give Sliver(s) to 1 Sinner in the Team
   PL: Przyznaj odłamki 1 Grzesznikowi ze składu do walki
165. [Wydarzenia i Przepustka [limtochess_elite_growth_desc] — tekst] 인격 동기화에 사용됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_growth_desc].content
   limit: do 120 znaków
   EN: Used to Uptie Identities.
   PL: Służą do synchronizacji Tożsamości.
166. [Wydarzenia i Przepustka [limtochess_elite_skip_title] — tekst] 받지 않기
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_skip_title].content
   limit: do 120 znaków
   EN: Decline
   PL: Zrezygnuj
167. [Wydarzenia i Przepustka [limtochess_elite_skip_head] — tekst] 현재 전투 편성 유지
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_skip_head].content
   limit: do 120 znaków
   EN: Keep Current Team
   PL: Zachowaj obecny skład
168. [Wydarzenia i Przepustka [limtochess_elite_sync] — tekst] 동기화 {0}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_sync].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Uptie {0}
   PL: Synchronizacja {0}. stopnia
169. [Wydarzenia i Przepustka [limtochess_elite_fragments_label] — tekst] 보유 {0} 조각
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fragments_label].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Slivers Owned
   PL: Posiadane odłamki: {0}
170. [Wydarzenia i Przepustka [limtochess_elite_back] — tekst] 뒤로가기
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_back].content
   limit: do 120 znaków
   EN: Back
   PL: Wstecz
171. [Wydarzenia i Przepustka [limtochess_elite_confirm] — tekst] 확인
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_confirm].content
   limit: do 120 znaków
   EN: Confirm
   PL: Potwierdź
172. [Wydarzenia i Przepustka [limtochess_confirm_pack_none] — tekst] 인격 카드를 하나도 고르지 않았습니다. 최대 {0}장까지 받을 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_pack_none].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: You haven't selected any Identity cards. You can claim up to {0}.
   PL: Nie wybrano żadnej karty Tożsamości. Możesz otrzymać maksymalnie: {0}.
173. [Wydarzenia i Przepustka [limtochess_confirm_pack_left] — tekst] 인격 카드를 {0}장 더 받을 수 있습니다(고른 {1}/{2}장).
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_pack_left].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: You can claim {0} more Identity card(s) ({1}/{2} selected).
   PL: Możesz otrzymać jeszcze kart Tożsamości: {0} (wybrano {1}/{2}).
174. [Wydarzenia i Przepustka [limtochess_confirm_pack_none_ego] — tekst] E.G.O 카드를 하나도 고르지 않았습니다. 최대 {0}장까지 받을 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_pack_none_ego].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: You haven't selected any E.G.O cards. You can claim up to {0}.
   PL: Nie wybrano żadnej karty E.G.O. Możesz otrzymać maksymalnie: {0}.
175. [Wydarzenia i Przepustka [limtochess_confirm_pack_none_both] — tekst] 카드를 하나도 고르지 않았습니다. 인격 최대 {0}장, E.G.O 최대 {1}장까지 받을 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_pack_none_both].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: You haven't selected any cards. You can claim up to {0} Identity card(s) and {1} E.G.O card(s).
   PL: Nie wybrano żadnej karty. Możesz otrzymać maksymalnie: Tożsamości {0}, E.G.O {1}.
176. [Wydarzenia i Przepustka [limtochess_confirm_pack_left_ego] — tekst] E.G.O 카드를 {0}장 더 받을 수 있습니다(고른 {1}/{2}장).
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_pack_left_ego].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: You can claim {0} more E.G.O card(s) ({1}/{2} selected).
   PL: Możesz otrzymać jeszcze kart E.G.O: {0} (wybrano {1}/{2}).
177. [Wydarzenia i Przepustka [limtochess_confirm_pack_left_both] — tekst] 인격 카드 {0}장, E.G.O 카드 {1}장을 더 받을 수 있습니다(고른 {2}/{3}장).
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_pack_left_both].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}
   EN: You can claim {0} more Identity card(s) and {1} more E.G.O card(s) ({2}/{3} selected).
   PL: Możesz otrzymać jeszcze karty: Tożsamości {0}, E.G.O {1} (wybrano {2}/{3}).
178. [Wydarzenia i Przepustka [limtochess_confirm_reward_skip] — tekst] 받을 수 있는 보상 {0}개 중 하나도 받지 않고 넘어갑니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_reward_skip].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Proceed without claiming any of the {0} available rewards.
   PL: Przejdziesz dalej, nie biorąc żadnej z dostępnych nagród ({0}).
179. [Wydarzenia i Przepustka [limtochess_confirm_reward_rest_generic] — tekst] 범용 조각 {0}개를 이 휴식에서 아직 쓸 수 있습니다(최대 {1}번).\n휴식 보상을 받으면 휴식이 끝나 이번에는 더 쓸 수 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_reward_rest_generic].content
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n
   EN: You can still spend {0} Universal Sliver(s) at this Respite (up to {1} times).\nClaiming a Respite reward ends the Respite, so you won't be able to spend them here afterward.
   PL: Podczas tego odpoczynku możesz jeszcze użyć uniwersalnych odłamków: {0} (maks. {1} razy).\nOdebranie nagrody za odpoczynek kończy go i nie będzie można ich już tu użyć.
180. [Wydarzenia i Przepustka [limtochess_confirm_ego_replace_title] — tekst] E.G.O 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_replace_title].content
   limit: do 120 znaków
   EN: Replace E.G.O
   PL: Wymiana E.G.O
181. [Wydarzenia i Przepustka [limtochess_confirm_ego_replace_desc] — tekst] {0}의 {1} 칸에 이미 '{2}'({3}단계)가 있습니다.\n'{4}'({5}단계)로 덮어쓰시겠습니까?\n취소하면 새 E.G.O는 버립니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_replace_desc].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}, {5}, \n
   EN: {0}'s {1} slot already contains '{2}' (Tier {3}).\nReplace it with '{4}' (Tier {5})?\nCanceling discards the new E.G.O.
   PL: {0}: w slocie {1} jest już ‘{2}’ (etap {3}).\nNadpisać przez ‘{4}’ (etap {5})?\nPo anulowaniu nowe E.G.O przepadnie.
182. [Wydarzenia i Przepustka [limtochess_elite_disabled_swap] — tekst] 바꿀 수 있는 인격이 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_disabled_swap].content
   limit: do 120 znaków
   EN: No Identities can be replaced.
   PL: Nie ma Tożsamości do wymiany.
183. [Wydarzenia i Przepustka [limtochess_elite_disabled_keyword] — tekst] 고를 수 있는 인격이 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_disabled_keyword].content
   limit: do 120 znaków
   EN: No Identities available to select.
   PL: Nie ma Tożsamości do wyboru.
184. [Wydarzenia i Przepustka [limtochess_elite_disabled_growth] — tekst] 조각을 받을 수감자가 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_disabled_growth].content
   limit: do 120 znaków
   EN: No Sinners available to receive Slivers.
   PL: Nie ma Grzesznika, który mógłby otrzymać odłamki.
185. [Wydarzenia i Przepustka [limtochess_elite_head_swap] — tekst] 인격 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_head_swap].content
   limit: do 120 znaków
   EN: Replace Identity
   PL: Wymiana Tożsamości
186. [Wydarzenia i Przepustka [limtochess_elite_head_recruit] — tekst] 인격 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_head_recruit].content
   limit: do 120 znaków
   EN: Recruit Identity
   PL: Wybór do składu
187. [Wydarzenia i Przepustka [limtochess_elite_head_growth] — tekst] 성장
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_head_growth].content
   limit: do 120 znaków
   EN: Upgrade
   PL: Wzrost
188. [Wydarzenia i Przepustka [limtochess_elite_growth_target] — tekst] 전투 편성 내 수감자 1명에게 조각 {0}개 부여
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_growth_target].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Give {0} Sliver(s) to 1 Sinner in the Team
   PL: Przyznaj odłamki ({0}) 1 Grzesznikowi ze składu do walki
189. [Wydarzenia i Przepustka [limtochess_elite_base_ego_equipped] — tekst] 수감자 기본 E.G.O 장착 중
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_base_ego_equipped].content
   limit: do 120 znaków
   EN: Sinner's Base E.G.O Equipped
   PL: Założone podstawowe E.G.O Grzesznika
190. [Wydarzenia i Przepustka [limtochess_elite_roster_full_head] — tekst] 편성 인원 가득 참
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_roster_full_head].content
   limit: do 120 znaków
   EN: Team Full
   PL: Skład pełny
191. [Wydarzenia i Przepustka [limtochess_elite_roster_full_desc] — tekst] 선택 시 기존 인격 {0}명을 제외합니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_roster_full_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Must remove {0} ID from Team to recruit
   PL: Po wybraniu usuniesz dotychczasowe Tożsamości: {0}
192. [Wydarzenia i Przepustka [limtochess_elite_skip_desc] — tekst] 정예 보상을 받지 않고\n진행합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_skip_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Continue without claiming\nElite Reward.
   PL: Kontynuujesz bez\nnagrody elitarnej.
193. [Wydarzenia i Przepustka [limtochess_start_title_direct] — tekst] 시작 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_title_direct].content
   limit: do 120 znaków
   EN: Starting Team
   PL: Skład początkowy
194. [Wydarzenia i Przepustka [limtochess_start_title_auto] — tekst] 시작 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_title_auto].content
   (powtórzenie elementu 193 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
195. [Wydarzenia i Przepustka [limtochess_start_toggle_direct] — tekst] 수동 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_toggle_direct].content
   limit: do 120 znaków
   EN: Manual Team
   PL: Skład ręczny
196. [Wydarzenia i Przepustka [limtochess_start_toggle_auto] — tekst] 자동 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_toggle_auto].content
   limit: do 120 znaków
   EN: Randomize Team
   PL: Skład automatyczny
197. [Wydarzenia i Przepustka [limtochess_start_count] — tekst] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_count].content
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Wydarzenia i Przepustka [limtochess_start_remaining_cost] — tekst] 남은 코스트
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_remaining_cost].content
   limit: do 120 znaków
   EN: Remaining Cost
   PL: Pozostały Cost
199. [Wydarzenia i Przepustka [limtochess_start_clear_all] — tekst] 일괄 편성 해제
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_clear_all].content
   limit: do 120 znaków
   EN: Deselect All
   PL: Usuń wszystkich
200. [Wydarzenia i Przepustka [limtochess_start_empty_slot] — tekst] 편성 가능
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_empty_slot].content
   limit: do 120 znaków
   EN: Available Slot
   PL: Wolne miejsce
201. [Wydarzenia i Przepustka [limtochess_start_empty] — tekst] 편성 해제
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_empty].content
   limit: do 120 znaków
   EN: Deselect
   PL: Usuń ze składu
202. [Wydarzenia i Przepustka [limtochess_start_locked_band] — tekst] 편성 불가
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_locked_band].content
   limit: do 120 znaków
   EN: Cannot Deploy
   PL: Nie można wystawić
203. [Wydarzenia i Przepustka [limtochess_start_locked_list] — tekst] ※ 자동 편성 중에는 목록을 수정할 수 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_locked_list].content
   limit: do 120 znaków
   EN: ※ You cannot edit the list on a Randomized Team.
   PL: ※ Przy składzie automatycznym nie można zmieniać listy.
204. [Wydarzenia i Przepustka [limtochess_start_block_budget] — tekst] 코스트 부족
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_block_budget].content
   limit: do 120 znaków
   EN: Not Enough Cost
   PL: Za mało Cost
205. [Wydarzenia i Przepustka [limtochess_start_block_topcost] — tekst] {0}코스트 제한
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_block_topcost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}-Cost Limit
   PL: Limit Cost {0}
206. [Wydarzenia i Przepustka [limtochess_start_block_full] — tekst] 인원 초과
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_block_full].content
   limit: do 120 znaków
   EN: Team Full
   PL: Skład pełny
207. [Wydarzenia i Przepustka [limtochess_start_block_auto] — tekst] 자동 편성 중
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_block_auto].content
   limit: do 120 znaków
   EN: Randomized Team Active
   PL: Trwa skład automatyczny
208. [Wydarzenia i Przepustka [limtochess_start_desc_auto] — tekst] ※자동 편성 시 패스 경험치 추가 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_desc_auto].content
   limit: do 120 znaków
   EN: ※ Use Randomized Teams to gain extra Pass EXP
   PL: ※ Skład automatyczny daje dodatkowe PD przepustki
209. [Wydarzenia i Przepustka [limtochess_start_start] — tekst] 시작
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_start].content
   limit: do 120 znaków
   EN: Start
   PL: Początek
210. [Wydarzenia i Przepustka [limtochess_start_saved_deck] — tekst] 자동 편성 목록
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_saved_deck].content
   limit: do 120 znaków
   EN: Randomized Teams
   PL: Lista automatyczna
211. [Wydarzenia i Przepustka [limtochess_start_reroll] — tekst] 자동 편성 새로고침
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_reroll].content
   limit: do 120 znaków
   EN: Reshuffle Randomized Team
   PL: Odśwież skład automatyczny
212. [Wydarzenia i Przepustka [limtochess_start_rolls_left] — tekst] 남은 굴림 횟수
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_rolls_left].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Remaining\nRolls
   PL: Pozostałe\nrzuty
213. [Wydarzenia i Przepustka [limtochess_start_rolls_bonus] — tekst] · 지난 판 진행 보너스로 자동 편성 새로고침 기회 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_rolls_bonus].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: · Randomized Team Reshuffles +{0} based on your progress in the previous run
   PL: · Premia za poprzednią rozgrywkę: odświeżenia składu +{0}
214. [Wydarzenia i Przepustka [limtochess_start_reroll_help] — tekst] (더미) 자동 편성을 다시 굴립니다.\n\n· 매일 <color=#5f77fa>{0}회</color> 주어지며, 날짜가 바뀌면 다시 채워집니다.\n· 판이 끝나면(클리어·패배·포기 무관) 처치한 도상 보스 수에 따라 다음 판에 쓸 <color=#f8c200>새로고침 보너스</color>를 받습니다. 보너스는 이전 보너스에 더해지지 않고 새로 정해집니다.\n{1}\n· 보너스는 매일 횟수보다 먼저 쓰이고, 날짜가 바뀌어도 사라지지 않습니다.\n· 매일 남은 횟수와 보너스를 합쳐 최대 {2}회까지 쓸 수 있습니다.\n\n현재 보너스 : <color=#f8c200>{3}</color>
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_reroll_help].content
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#5f77fa>, </color>, <color=#f8c200>, {0}, {1}, {2}, {3}, \n
   EN: (더미) 자동 편성을 다시 굴립니다.\n\n· 매일 <color=#5f77fa>{0}회</color> 주어지며, 날짜가 바뀌면 다시 채워집니다.\n· 판이 끝나면(클리어·패배·포기 무관) 처치한 도상 보스 수에 따라 다음 판에 쓸 <color=#f8c200>새로고침 보너스</color>를 받습니다. 보너스는 이전 보너스에 더해지지 않고 새로 정해집니다.\n{1}\n· 보너스는 매일 횟수보다 먼저 쓰이고, 날짜가 바뀌어도 사라지지 않습니다.\n· 매일 남은 횟수와 보너스를 합쳐 최대 {2}회까지 쓸 수 있습니다.\n\n현재 보너스 : <color=#f8c200>{3}</color>
   PL: (atrapa) Losuje skład od nowa.\n\n· <color=#5f77fa>{0} razy</color> dziennie.\n· Po rozgrywce: <color=#f8c200>premia odświeżeń</color> na następną wg pokonanych bossów schematu (zastępuje starą).\n{1}\n· Premia idzie pierwsza i nie przepada.\n· Łącznie maks. {2} dziennie.\n\nPremia: <color=#f8c200>{3}</color>
215. [Wydarzenia i Przepustka [limtochess_start_reroll_help_tier] — tekst] - 도상 보스 처치 {0} : <color=#f8c200>+{1}</color>
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_reroll_help_tier].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, {0}, {1}
   EN: - Schema Bosses defeated {0} : <color=#f8c200>+{1}</color>
   PL: - Pokonani bossowie schematu {0}: <color=#f8c200>+{1}</color>
216. [Wydarzenia i Przepustka [limtochess_start_reroll_help_single] — tekst] {0}회
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_reroll_help_single].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Time(s)
   PL: {0} raz(y)
217. [Wydarzenia i Przepustka [limtochess_start_reroll_help_range] — tekst] {0}~{1}회
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_reroll_help_range].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} ~ {1} Time(s)
   PL: {0}~{1} raz(y)
218. [Wydarzenia i Przepustka [limtochess_start_reroll_help_open] — tekst] {0}회 이상
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_reroll_help_open].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}+ Time(s)
   PL: {0}+ raz(y)
219. [Wydarzenia i Przepustka [limtochess_packselect_deck_tag_more] — tekst] ...
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_deck_tag_more].content
   limit: do 120 znaków
   EN: ...
   PL: …
220. [Wydarzenia i Przepustka [limtochess_confirm_underfilled_desc] — tekst] 편성 가능한 인원보다 적게 선택했습니다. ({0}/{1}명)
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_underfilled_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Not all Deployable Identities have been selected. ({0} / {1} Deployed)
   PL: Wybrano mniej jednostek, niż można wystawić. ({0}/{1})
221. [Wydarzenia i Przepustka [limtochess_confirm_underfilled_proceed] — tekst] 이대로 진행하시겠습니까?
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_underfilled_proceed].content
   limit: do 120 znaków
   EN: Proceed anyway?
   PL: Kontynuować?
222. [Wydarzenia i Przepustka [limtochess_map_roster_standby] — tekst] 대기
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_roster_standby].content
   limit: do 120 znaków
   EN: Backup
   PL: Rezerwa
223. [Wydarzenia i Przepustka [limtochess_map_extra_move_steps] — tekst] 추가 굴림
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_extra_move_steps].content
   limit: do 120 znaków
   EN: Bonus Rolls
   PL: Dodatkowe rzuty
224. [Wydarzenia i Przepustka [limtochess_map_extra_roll_warning] — tekst] 초과 굴림 시, 도상 왜곡
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_extra_roll_warning].content
   limit: do 120 znaków
   EN: Excess reroll triggers Schema Deformation
   PL: Rzut ponad limit: wypaczenie schematu
225. [Wydarzenia i Przepustka [limtochess_map_elite_conversion_warning] — tekst] (※ 초과 굴림 3번째부터 이번 도상의 남은 일반 전투가 모두 정예 전투로 바뀝니다.)
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_elite_conversion_warning].content
   limit: do 120 znaków
   EN: (brak wersji angielskiej)
   PL: (※ Od 3. rzutu ponad limit wszystkie pozostałe zwykłe walki w tym schemacie stają się elitarne.)
226. [Wydarzenia i Przepustka [limtochess_map_unreachable_room] — tekst] 현재 갈 수 없는 표상입니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_unreachable_room].content
   limit: do 120 znaków
   EN: Cannot travel. This Representation is too far away.
   PL: Do tego wyobrażenia nie można teraz przejść.
227. [Wydarzenia i Przepustka [limtochess_map_legend_title] — tekst] 범례
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_legend_title].content
   limit: do 120 znaków
   EN: Legend
   PL: Legenda
228. [Wydarzenia i Przepustka [limtochess_map_legend_normal] — tekst] 일반 전투
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_legend_normal].content
   limit: do 120 znaków
   EN: Regular Encounter
   PL: Walka zwykła
229. [Wydarzenia i Przepustka [limtochess_map_legend_elite] — tekst] 정예 전투
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_legend_elite].content
   limit: do 120 znaków
   EN: Elite Encounter
   PL: Walka elitarna
230. [Wydarzenia i Przepustka [limtochess_map_legend_boss] — tekst] 보스 전투
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_legend_boss].content
   limit: do 120 znaków
   EN: Boss Encounter
   PL: Walka z bossem
231. [Wydarzenia i Przepustka [limtochess_map_legend_rest] — tekst] 휴식
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_legend_rest].content
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Wydarzenia i Przepustka [limtochess_map_legend_temptation] — tekst] 유혹
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_legend_temptation].content
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
233. [Wydarzenia i Przepustka [limtochess_map_section] — tekst] 제 {0}도상
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_section].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Schema {0}
   PL: Schemat {0}
234. [Wydarzenia i Przepustka [limtochess_roll_penalty_title] — tekst] 도상 왜곡
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_title].content
   limit: do 120 znaków
   EN: Schema Deformation
   PL: Wypaczenie schematu
235. [Wydarzenia i Przepustka [limtochess_roll_penalty_count] — tekst] 도상 왜곡 {0}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Schema Deformation(s)
   PL: Wypaczenia schematu: {0}
236. [Wydarzenia i Przepustka [limtochess_roll_penalty_next] — tekst] 무작위 왜곡 1개 (후보 {0})
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_next].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: 1 Random Deformation (out of {0})
   PL: 1 losowe wypaczenie (z {0})
237. [Wydarzenia i Przepustka [limtochess_roll_penalty_next_short] — tekst] +1
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_next_short].content
   limit: do 120 znaków
   EN: +1
   PL: +1
238. [Wydarzenia i Przepustka [limtochess_roll_penalty_level] — tekst] 적 레벨 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_level].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Enemy Level +{0}
   PL: Poziom wroga +{0}
239. [Wydarzenia i Przepustka [limtochess_roll_penalty_clash_power] — tekst] 합 위력 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_clash_power].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clash Power +{0}
   PL: Siła starcia +{0}
240. [Wydarzenia i Przepustka [limtochess_roll_penalty_final_power] — tekst] 최종 위력 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_final_power].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Final Power +{0}
   PL: Moc końcowa +{0}
241. [Wydarzenia i Przepustka [limtochess_roll_penalty_damage] — tekst] 가하는 피해량 +{0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_damage].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal +{0}% more damage
   PL: Zadawane obrażenia +{0}%
242. [Wydarzenia i Przepustka [limtochess_roll_penalty_max_hp] — tekst] 최대 체력 +{0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_max_hp].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Max HP +{0}%
   PL: Maks. HP +{0}%
243. [Wydarzenia i Przepustka [limtochess_roll_penalty_boss_max_hp] — tekst] 보스 전투 최대 체력 +{0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_boss_max_hp].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Boss Max HP +{0}%
   PL: Maks. HP w walce z bossem +{0}%
244. [Wydarzenia i Przepustka [limtochess_roll_penalty_level_name] — tekst] 적 레벨
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_level_name].content
   limit: do 120 znaków
   EN: Enemy Level
   PL: Poziom wroga
245. [Wydarzenia i Przepustka [limtochess_roll_penalty_clash_power_name] — tekst] 합 위력
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_clash_power_name].content
   limit: do 120 znaków
   EN: Clash Power
   PL: Siła starcia
246. [Wydarzenia i Przepustka [limtochess_roll_penalty_final_power_name] — tekst] 최종 위력
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_final_power_name].content
   limit: do 120 znaków
   EN: Final Power
   PL: Moc końcowa
247. [Wydarzenia i Przepustka [limtochess_roll_penalty_damage_name] — tekst] 가하는 피해량
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_damage_name].content
   limit: do 120 znaków
   EN: Damage Dealt
   PL: Zadawane obrażenia
248. [Wydarzenia i Przepustka [limtochess_roll_penalty_max_hp_name] — tekst] 최대 체력
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_max_hp_name].content
   limit: do 120 znaków
   EN: Max HP
   PL: Maks. HP
249. [Wydarzenia i Przepustka [limtochess_roll_penalty_boss_max_hp_name] — tekst] 보스 전투 최대 체력
   źródło: LimtochessUI.json :: dataList[id=limtochess_roll_penalty_boss_max_hp_name].content
   limit: do 120 znaków
   EN: Boss Max HP
   PL: Maks. HP w walce z bossem
250. [Wydarzenia i Przepustka [limtochess_map_setting_title] — tekst] 설정
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_setting_title].content
   limit: do 120 znaków
   EN: Settings
   PL: Ustawienia
251. [Wydarzenia i Przepustka [limtochess_map_setting_leave] — tekst] 잠시 나가기
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_setting_leave].content
   limit: do 120 znaków
   EN: Pause and Exit
   PL: Wyjdź na chwilę
252. [Wydarzenia i Przepustka [limtochess_map_setting_abandon] — tekst] 도상구축 포기
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_setting_abandon].content
   limit: do 120 znaków
   EN: Forfeit Schemacraft Run
   PL: Porzuć budowę schematu
253. [Wydarzenia i Przepustka [limtochess_map_setting_close] — tekst] 닫기
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_setting_close].content
   limit: do 120 znaków
   EN: Close
   PL: Zamknij
254. [Wydarzenia i Przepustka [limtochess_map_setting_wait] — tekst] 지금은 나갈 수 없습니다. 잠시 뒤 다시 시도해 주세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_map_setting_wait].content
   limit: do 120 znaków
   EN: Cannot exit at the moment. Please try again in a moment.
   PL: Teraz nie można wyjść. Spróbuj ponownie za chwilę.
255. [Wydarzenia i Przepustka [limtochess_confirm_leave_title] — tekst] 잠시 나가기
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_leave_title].content
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Wydarzenia i Przepustka [limtochess_confirm_leave_desc] — tekst] 진행 중인 도상구축을 그대로 두고 로비로 나가시겠습니까?\n입장 화면의 '이어하기'로 돌아올 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_leave_desc].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Pause the in-progress Schemacraft run and return to the lobby?\nTo resume a paused run, select "Continue" at the lobby.
   PL: Zostawić trwającą budowę schematu i wyjść do lobby?\nMożna wrócić przyciskiem ‘Kontynuuj’ na ekranie wejścia.
257. [Wydarzenia i Przepustka [limtochess_confirm_abandon_title] — tekst] 도상구축 포기
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_abandon_title].content
   (powtórzenie elementu 252 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Wydarzenia i Przepustka [limtochess_confirm_abandon_desc] — tekst] 이번 도상구축을 포기하시겠습니까?\n지금까지의 진행도에 따라 보상을 받고 종료됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_abandon_desc].content
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Forfeit the Schemacraft run in progress?\nSelecting "Confirm" will forfeit the run and yield the rewards based on your current Schemacraft progress.
   PL: Porzucić tę budowę schematu?\nOtrzymasz nagrody za dotychczasowy postęp i rozgrywka się zakończy.
259. [Wydarzenia i Przepustka [limtochess_report_title] — tekst] 전투 리포트
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_title].content
   limit: do 120 znaków
   EN: Battle Report
   PL: Raport z walki
260. [Wydarzenia i Przepustka [limtochess_report_tab_hp] — tekst] 진영별 체력
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_tab_hp].content
   limit: do 120 znaków
   EN: Ally / Enemy HP Graph
   PL: HP obu stron
261. [Wydarzenia i Przepustka [limtochess_report_ally] — tekst] 아군
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_ally].content
   (powtórzenie elementu 81 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Wydarzenia i Przepustka [limtochess_report_enemy] — tekst] 적
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_enemy].content
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
263. [Wydarzenia i Przepustka [limtochess_report_legend_death] — tekst] 사망
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_legend_death].content
   limit: do 120 znaków
   EN: Death
   PL: Śmierć
264. [Wydarzenia i Przepustka [limtochess_report_legend_ego] — tekst] E.G.O 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_legend_ego].content
   limit: do 120 znaków
   EN: E.G.O Use
   PL: Użycie E.G.O
265. [Wydarzenia i Przepustka [limtochess_report_detail_ally_death] — tekst] 아군 사망
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_detail_ally_death].content
   limit: do 120 znaków
   EN: Ally Death
   PL: Śmierć sojusznika
266. [Wydarzenia i Przepustka [limtochess_report_detail_ego] — tekst] E.G.O 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_detail_ego].content
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Wydarzenia i Przepustka [limtochess_report_retry_title] — tekst] 재전투
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_retry_title].content
   limit: do 120 znaków
   EN: Retry Battle
   PL: Ponowna walka
268. [Wydarzenia i Przepustka [limtochess_report_retry_desc] — tekst] 같은 전투를 바로 다시 시작하시겠습니까?\n취소하면 도상으로 돌아가며, 이 전투에 다시 들어갈 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_retry_desc].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Retry this Encounter now?\nSelect "Cancel" to return to the Schema map. You may choose to enter this Encounter again.
   PL: Zacząć tę samą walkę od razu od nowa?\nPo anulowaniu wrócisz do schematu i będzie można wejść do tej walki ponownie.
269. [Wydarzenia i Przepustka [limtochess_report_retry_button] — tekst] 재도전 (남은 횟수 <color=#6F87FF>{2}</color>)
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_retry_button].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#6F87FF>, </color>, {2}
   EN: Retry (Remaining: {2})
   PL: Spróbuj ponownie (pozostało: <color=#6F87FF>{2}</color>)
270. [Wydarzenia i Przepustka [limtochess_report_retry_button_unlimited] — tekst] 재도전 <color=#6F87FF>{0}</color>
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_retry_button_unlimited].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#6F87FF>, </color>, {0}
   EN: Retry <color=#6F87FF>{0}</color>
   PL: Spróbuj ponownie <color=#6F87FF>{0}</color>
271. [Wydarzenia i Przepustka [limtochess_final_clear] — tekst] CLEAR
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_clear].content
   limit: do 120 znaków
   EN: CLEARED
   PL: CLEAR
272. [Wydarzenia i Przepustka [limtochess_final_fail] — tekst] FAIL
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_fail].content
   limit: do 120 znaków
   EN: FAILED
   PL: FAIL
273. [Wydarzenia i Przepustka [limtochess_report_defeat_title] — tekst] 구축 실패
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_defeat_title].content
   limit: do 120 znaków
   EN: SCHEMA FAILED
   PL: Budowa nieudana
274. [Wydarzenia i Przepustka [limtochess_report_defeat_title_alt] — tekst] 구축 실패
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_defeat_title_alt].content
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
275. [Wydarzenia i Przepustka [limtochess_report_p0_line] — tekst] 공통 주기 {0} · 합 {1}승 {2}패 · 일방 아군 {3}/적 {4} · 정신력 {5}→{6} · 사망 {7} · 수비 발동 {8}/충족 {9}/큐 부족 {10}
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_p0_line].content
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}, {5}, {6}, {7}, {8}, {9}, {10}
   EN: Shared Turn(s) {0} · Clashes: {1} Won, {2} Lost · Unopp. Atk.: Allies {3} / Enemies {4} · SP {5} → {6} · Killed {7} · Def. Activated {8} / Cond. Met {9} / Queue Missed {10}
   PL: Wspólne tury {0} · Starcia: wygrane {1}, przegrane {2} · Ataki jednostr.: swoi {3}/wróg {4} · Poczytalność {5}→{6} · Zgony {7} · Obrona: użyta {8}/spełniona {9}/brak w kolejce {10}
276. [Wydarzenia i Przepustka [limtochess_report_p0_death] — tekst] {0} ← {1}「{2}」
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_p0_death].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0} ← {1}「{2}」
   PL: {0}, od: {1} ‘{2}’
277. [Wydarzenia i Przepustka [limtochess_report_p0_death_more] — tekst] {0} 외 {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_p0_death_more].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} and {1} other
   PL: {0} i inni: {1}
278. [Wydarzenia i Przepustka [limtochess_report_p0_death_noskill] — tekst] {0} ← {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_p0_death_noskill].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} ← {1}
   PL: {0}, od: {1}
279. [Wydarzenia i Przepustka [limtochess_final_stage] — tekst] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_stage].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} / {1}
   PL: {0}/{1}
280. [Wydarzenia i Przepustka [limtochess_final_time] — tekst] 총 소요 시간 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_time].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Total Elapsed Time {0}
   PL: Łączny czas: {0}
281. [Wydarzenia i Przepustka [limtochess_final_count] — tekst] {0}<color=#a16a3b>/{1}</color>
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#a16a3b>, </color>, {0}, {1}
   EN: {0}<color=#a16a3b>/1</color>
   PL: {0}<color=#a16a3b>/{1}</color>
282. [Wydarzenia i Przepustka [limtochess_final_complete] — tekst] 완성
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_complete].content
   limit: do 120 znaków
   EN: Complete
   PL: Ukończone
283. [Wydarzenia i Przepustka [limtochess_final_incomplete] — tekst] 미완성
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_incomplete].content
   limit: do 120 znaków
   EN: Incomplete
   PL: Nieukończone
284. [Wydarzenia i Przepustka [limtochess_final_gift_enhance] — tekst] {0} +{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_gift_enhance].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} +{1}
   PL: {0} +{1}
285. [Wydarzenia i Przepustka [limtochess_final_empty] — tekst] -
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_empty].content
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Wydarzenia i Przepustka [limtochess_final_completion] — tekst] 완성 판정
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_completion].content
   limit: do 120 znaków
   EN: 완성 판정
   PL: Ocena ukończenia
287. [Wydarzenia i Przepustka [limtochess_final_ego] — tekst] E.G.O
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_ego].content
   limit: do 120 znaków
   EN: E.G.O
   PL: E.G.O
288. [Wydarzenia i Przepustka [limtochess_rest_mp_title] — tekst] 정신력 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_mp_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: SP +{0}
   PL: Poczytalność +{0}
289. [Wydarzenia i Przepustka [limtochess_rest_mp_desc] — tekst] 현재 평균 {0} → {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_mp_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Current Avg. {0} → {1}
   PL: Obecna średnia {0} → {1}
290. [Wydarzenia i Przepustka [limtochess_rest_reroll_title] — tekst] 새로고침 기회 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_reroll_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Reshuffles +{0}
   PL: Odświeżenia +{0}
291. [Wydarzenia i Przepustka [limtochess_rest_reroll_desc] — tekst] 팩 · 인격 · E.G.O 교체에 쓸 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_reroll_desc].content
   limit: do 120 znaków
   EN: Used to reshuffle Packs / Identities / E.G.O.
   PL: Do wymiany pakietów, Tożsamości i E.G.O.
292. [Wydarzenia i Przepustka [limtochess_rest_syncup_title] — tekst] 인격 1명 동기화 +{0}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_syncup_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Uptie +{0} for 1 Identity
   PL: 1 Tożsamość: synchronizacja +{0}
293. [Wydarzenia i Przepustka [limtochess_rest_syncup_desc] — tekst] 전투 편성 내 동기화 {0}단계 이하 인격 1명을 고릅니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_syncup_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Select 1 Identity from the Team to Uptie. Must be Uptie {0} or lower.
   PL: Wybierz 1 Tożsamość ze składu do walki z synchronizacją co najwyżej {0}. stopnia.
294. [Wydarzenia i Przepustka [limtochess_rest_syncup_disabled] — tekst] 동기화를 올릴 수 있는 인격이 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_syncup_disabled].content
   limit: do 120 znaków
   EN: No Identities available for Uptie.
   PL: Nie ma Tożsamości, którym można podnieść synchronizację.
295. [Wydarzenia i Przepustka [limtochess_rest_syncup_unowned_cap] — tekst] 계정에서 보유하지 않은 인격은 최대 동기화 단계가 {0}단계로 제한됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_syncup_unowned_cap].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Identities not in account are limited to Uptie {0}.
   PL: Tożsamości spoza konta mają synchronizację ograniczoną do {0}. stopnia.
296. [Wydarzenia i Przepustka [limtochess_rest_freeroll_title] — tekst] 추가 굴림 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_freeroll_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Bonus Roll(s) +{0}
   PL: Dodatkowe rzuty +{0}
297. [Wydarzenia i Przepustka [limtochess_rest_freeroll_carry] — tekst] 쓰지 않은 추가 굴림은 다음 도상으로 이어집니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_freeroll_carry].content
   limit: do 120 znaków
   EN: Unused Bonus Rolls carry over to the next Schema.
   PL: Niewykorzystane dodatkowe rzuty przechodzą do następnego schematu.
298. [Wydarzenia i Przepustka [limtochess_rest_generic_label] — tekst] 범용 조각
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_generic_label].content
   limit: do 120 znaków
   EN: Universal Sliver
   PL: Uniwersalny odłamek
299. [Wydarzenia i Przepustka [limtochess_rest_generic_use] — tekst] 범용 조각 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_generic_use].content
   limit: do 120 znaków
   EN: Use Universal Sliver(s)
   PL: Użyj uniwersalnych odłamków
300. [Wydarzenia i Przepustka [limtochess_rest_generic_desc] — tekst] 범용 조각으로 동기화 {1}단계 이하 인격을 동기화할 수 있습니다.\n※ 필요 범용 조각 (동기화 1/2/3단계) : 4/6/6개\n※ 보유한 인격 조각 1개당 필요한 범용 조각이 2개씩 줄어듭니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_generic_desc].content
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: {1}, \n
   EN: Use Universal Slivers to Uptie Identities at Uptie {1} or lower.\n※ Needs 4/6/6 Universal Slivers for ID Uptie 1/2/3, respectively.\n※ Each Identity Sliver in your possession reduces Universal Sliver requirement by 2.
   PL: Uniwersalnymi odłamkami możesz synchronizować Tożsamości do {1}. stopnia włącznie.\n※ Potrzebne uniwersalne odłamki (stopień 1/2/3): 4/6/6\n※ Każdy posiadany odłamek danej Tożsamości zmniejsza ten koszt o 2.
301. [Wydarzenia i Przepustka [limtochess_rest_generic_none] — tekst] 범용 조각으로 동기화할 수 있는 인격이 없습니다. (동기화 {0}단계 이하 인격만 가능)
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_generic_none].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: No Identities available for Uptie via Universal Sliver. (available only for Identities at Uptie {0} or lower)
   PL: Brak Tożsamości do synchronizacji uniwersalnymi odłamkami. (tylko Tożsamości do {0}. stopnia)
302. [Wydarzenia i Przepustka [limtochess_rest_generic_confirm] — tekst] 범용 조각을 사용하시겠습니까?
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_generic_confirm].content
   limit: do 120 znaków
   EN: Use Universal Slivers?
   PL: Użyć uniwersalnych odłamków?
303. [Wydarzenia i Przepustka [limtochess_rest_growth_title] — tekst] 휴식 : 성장
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_growth_title].content
   limit: do 120 znaków
   EN: Respite: Upgrade
   PL: Odpoczynek: rozwój
304. [Wydarzenia i Przepustka [limtochess_rest_generic_title] — tekst] 범용 조각 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_generic_title].content
   (powtórzenie elementu 299 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
305. [Wydarzenia i Przepustka [limtochess_rest_empty] — tekst] 비어 있음
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_empty].content
   limit: do 120 znaków
   EN: Unequipped
   PL: Puste
306. [Wydarzenia i Przepustka [limtochess_bossreward_empty_slot] — tekst] 비어 있음
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_empty_slot].content
   (powtórzenie elementu 305 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Wydarzenia i Przepustka [limtochess_rest_sync_change] — tekst] 동기화 {0}단계 → 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_sync_change].content
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Wydarzenia i Przepustka [limtochess_rest_sync_cap] — tekst] 동기화 {0}단계 상한
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_sync_cap].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Uptie Limit at Tier {0}
   PL: Limit synchronizacji: stopień {0}
309. [Wydarzenia i Przepustka [limtochess_rest_generic_need] — tekst] 범용 {0}개 필요
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_generic_need].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Universal Slivers required
   PL: Potrzeba uniwersalnych: {0}
310. [Wydarzenia i Przepustka [limtochess_rest_not_target] — tekst] 대상 아님
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_not_target].content
   limit: do 120 znaków
   EN: Ineligible
   PL: Nie kwalifikuje się
311. [Wydarzenia i Przepustka [limtochess_rest_select] — tekst] 선택
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_select].content
   limit: do 120 znaków
   EN: Select
   PL: Wybierz
312. [Wydarzenia i Przepustka [limtochess_current_deck] — tekst] 편성 확인
   źródło: LimtochessUI.json :: dataList[id=limtochess_current_deck].content
   (powtórzenie elementu 100 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
313. [Wydarzenia i Przepustka [limtochess_current_deck_sync] — tekst] 동기화 {0}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_current_deck_sync].content
   (powtórzenie elementu 168 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [Wydarzenia i Przepustka [limtochess_giftstatus_title] — tekst] E.G.O 기프트 현황
   źródło: LimtochessUI.json :: dataList[id=limtochess_giftstatus_title].content
   limit: do 120 znaków
   EN: E.G.O Gift Status
   PL: Stan E.G.O Gift
315. [Wydarzenia i Przepustka [limtochess_tempt_title_original] — tekst] 유혹
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_title_original].content
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
316. [Wydarzenia i Przepustka [limtochess_tempt_original_title] — tekst] 동기화 {0}단계 인격 + E.G.O
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_original_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Obtain Uptie {0} Identity + E.G.O
   PL: Tożsamość z synchronizacją {0}. stopnia + E.G.O
317. [Wydarzenia i Przepustka [limtochess_tempt_recruit] — tekst] {0} 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_recruit].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Add {0} to Team
   PL: Do składu: {0}
318. [Wydarzenia i Przepustka [limtochess_tempt_replace] — tekst] {0} 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_replace].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Replace {0}
   PL: Wymień: {0}
319. [Wydarzenia i Przepustka [limtochess_tempt_replace_before] — tekst] 기존 인격 {0} 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_replace_before].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Current ID: {0} · Uptie {1}
   PL: Obecna Tożsamość: {0}, synchronizacja {1}. stopnia
320. [Wydarzenia i Przepustka [limtochess_tempt_ego_equip] — tekst] {0} {1} {2}단계 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_ego_equip].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Equip {0} {1} at Tier {2}
   PL: Załóż: {0} {1}, etap {2}
321. [Wydarzenia i Przepustka [limtochess_tempt_ego_no_slot] — tekst] 장착할 수 있는 빈 E.G.O 칸이 없어 E.G.O는 받지 못합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_ego_no_slot].content
   limit: do 120 znaków
   EN: No E.G.O will be received because there are no available E.G.O slots.
   PL: Brak pustego slotu E.G.O, więc E.G.O nie otrzymasz.
322. [Wydarzenia i Przepustka [limtochess_tempt_ego_none] — tekst] 받을 수 있는 E.G.O가 없어 E.G.O는 받지 못합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_ego_none].content
   limit: do 120 znaków
   EN: There is no E.G.O available to receive.
   PL: Brak dostępnych E.G.O, więc E.G.O nie otrzymasz.
323. [Wydarzenia i Przepustka [limtochess_tempt_skip_title] — tekst] 받지 않기
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_skip_title].content
   (powtórzenie elementu 166 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Wydarzenia i Przepustka [limtochess_tempt_skip_desc] — tekst] 지금 전투 편성을 유지합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_skip_desc].content
   limit: do 120 znaków
   EN: Keep your current Team.
   PL: Zachowujesz obecny skład do walki.
325. [Wydarzenia i Przepustka [limtochess_tempt_roll_cost] — tekst] 주사위 굴림 {1}회 차감
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_roll_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {1}
   EN: Lose {1} Dice Reroll(s)
   PL: Utracone rzuty kością: {1}
326. [Wydarzenia i Przepustka [limtochess_tempt_roll_free] — tekst] 주사위 굴림 차감 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_roll_free].content
   limit: do 120 znaków
   EN: No Dice Reroll loss
   PL: Rzuty kością bez zmian
327. [Wydarzenia i Przepustka [limtochess_tempt_roll_penalty] — tekst] 남은 굴림 개수가 부족하여 도상 왜곡 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_roll_penalty].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Not enough Rerolls. Schema Deformation +{0}
   PL: Za mało rzutów: wypaczenie schematu +{0}
328. [Wydarzenia i Przepustka [limtochess_tempt_before_label] — tekst] 기존 인격
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_before_label].content
   limit: do 120 znaków
   EN: Current Identity
   PL: Obecna Tożsamość
329. [Wydarzenia i Przepustka [limtochess_tempt_before_sync] — tekst] 동기화
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_before_sync].content
   (powtórzenie elementu 126 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Wydarzenia i Przepustka [limtochess_battleprep_level_label] — tekst] 현재 인격 레벨
   źródło: LimtochessUI.json :: dataList[id=limtochess_battleprep_level_label].content
   limit: do 120 znaków
   EN: Current ID Lvl.
   PL: Obecny poziom Tożsamości
331. [Wydarzenia i Przepustka [limtochess_briefing_threat_title] — tekst] 위협 등급
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_threat_title].content
   limit: do 120 znaków
   EN: Threat Level
   PL: Poziom zagrożenia
332. [Wydarzenia i Przepustka [limtochess_briefing_threat_reason] — tekst] 레벨 차이 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_threat_reason].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Level Gap {0}
   PL: Różnica poziomów {0}
333. [Wydarzenia i Przepustka [limtochess_briefing_threat_reason_script] — tekst] 레벨 차이 {0} · {2}
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_threat_reason_script].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {2}
   EN: Level Gap {0} · {2}
   PL: Różnica poziomów {0} · {2}
334. [Wydarzenia i Przepustka [limtochess_briefing_threat_script_1] — tekst] 정예 +1
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_threat_script_1].content
   limit: do 120 znaków
   EN: Elite +1
   PL: Elita +1
335. [Wydarzenia i Przepustka [limtochess_briefing_threat_script_2] — tekst] 보스 +2
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_threat_script_2].content
   limit: do 120 znaków
   EN: Boss +2
   PL: Boss +2
336. [Wydarzenia i Przepustka [limtochess_briefing_weak_label] — tekst] 약점
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_weak_label].content
   limit: do 120 znaków
   EN: Weakness
   PL: Słaby punkt
337. [Wydarzenia i Przepustka [limtochess_briefing_weak_none] — tekst] 약점 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_weak_none].content
   limit: do 120 znaków
   EN: No Weaknesses
   PL: Brak słabych punktów
338. [Wydarzenia i Przepustka [limtochess_briefing_egores_title] — tekst] 획득 자원
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_egores_title].content
   limit: do 120 znaków
   EN: Resource Gain
   PL: Zyskane zasoby
339. [Wydarzenia i Przepustka [limtochess_briefing_egores_demand] — tekst] 필요 자원
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_egores_demand].content
   limit: do 120 znaków
   EN: Resource Req.
   PL: Potrzebne zasoby
340. [Wydarzenia i Przepustka [limtochess_briefing_appear] — tekst] 명 출현
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_appear].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Enemies\nFeatured
   PL: wrogów\nna polu
341. [Wydarzenia i Przepustka [limtochess_briefing_reinforce] — tekst] 전투 중 적 {0}명 추가 등장
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_reinforce].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} enemy reinforcements
   PL: Dodatkowi wrogowie w trakcie walki: {0}
342. [Wydarzenia i Przepustka [limtochess_briefing_refill_card] — tekst] 증원 {0}명
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_refill_card].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Backup(s)
   PL: Posiłki: {0}
343. [Wydarzenia i Przepustka [limtochess_packselect_screen_title] — tekst] 전투 보상 : 팩 고르기
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_screen_title].content
   limit: do 120 znaków
   EN: Battle Reward: Pack Choice
   PL: Nagroda za walkę: wybór pakietu
344. [Wydarzenia i Przepustka [limtochess_elite_screen_title] — tekst] 정예 보상 : 선택
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_screen_title].content
   limit: do 120 znaków
   EN: Choose Elite Reward
   PL: Nagroda elitarna: wybór
345. [Wydarzenia i Przepustka [limtochess_bossreward_screen_title] — tekst] 도상 클리어 보상
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_screen_title].content
   limit: do 120 znaków
   EN: Schema Clear Rewards
   PL: Nagrody za ukończenie schematu
346. [Wydarzenia i Przepustka [limtochess_bossreward_gift_rule] — tekst] 한 칸은 전투 편성 키워드에서, 나머지 셋은 무작위입니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_gift_rule].content
   limit: do 120 znaków
   EN: 한 칸은 전투 편성 키워드에서, 나머지 셋은 무작위입니다.
   PL: Jedno miejsce z puli słów kluczowych składu, trzy pozostałe losowe.
347. [Wydarzenia i Przepustka [limtochess_bossreward_gift_rule_pair] — tekst] 전투 편성 키워드 1칸 · 보유 기프트 짝 1칸 · 무작위 2칸
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_gift_rule_pair].content
   limit: do 120 znaków
   EN: 전투 편성 키워드 1칸 · 보유 기프트 짝 1칸 · 무작위 2칸
   PL: Słowo kluczowe składu: 1 · para do posiadanego Giftu: 1 · losowe: 2
348. [Wydarzenia i Przepustka [limtochess_bossreward_gift_skip_full] — tekst] 기프트 {0}개 보유
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_gift_skip_full].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: 기프트 {0}개 보유
   PL: Posiadane Gifty: {0}
349. [Wydarzenia i Przepustka [limtochess_bossreward_gift_skip_none] — tekst] 고를 수 있는 기프트 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_gift_skip_none].content
   limit: do 120 znaków
   EN: 고를 수 있는 기프트 없음
   PL: Brak Giftów do wyboru
350. [Wydarzenia i Przepustka [limtochess_bossreward_progress] — tekst] 완성 : 동기화 4단계 {0}/{1}명 · E.G.O 조건 {2}/{1}명
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_progress].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Team Built: {0}/{1} Uptie 4 Units; {2}/{1} E.G.O Equipped
   PL: Skompletowane: synchronizacja 4. stopnia {0}/{1} · warunek E.G.O {2}/{1}
351. [Wydarzenia i Przepustka [limtochess_bossreward_gift_enhance_title] — tekst] 기프트 강화 +1
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_gift_enhance_title].content
   limit: do 120 znaków
   EN: 기프트 강화 +1
   PL: Wzmocnienie Giftu +1
352. [Wydarzenia i Przepustka [limtochess_bossreward_gift_enhance_desc] — tekst] 선택하면 현재 소지하고 있는 기프트 중 1개가 강화됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_gift_enhance_desc].content
   limit: do 120 znaków
   EN: 선택하면 현재 소지하고 있는 기프트 중 1개가 강화됩니다.
   PL: Po wybraniu 1 z posiadanych Giftów zostanie wzmocniony.
353. [Wydarzenia i Przepustka [limtochess_bossreward_gift_enhance_twice_title] — tekst] 기프트 강화 +1 ({0}회)
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_gift_enhance_twice_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: 기프트 강화 +1 ({0}회)
   PL: Wzmocnienie Giftu +1 ({0} razy)
354. [Wydarzenia i Przepustka [limtochess_bossreward_gift_enhance_twice_desc] — tekst] 선택하면 현재 소지하고 있는 기프트를 {0}번 골라 강화합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_gift_enhance_twice_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: 선택하면 현재 소지하고 있는 기프트를 {0}번 골라 강화합니다.
   PL: Po wybraniu wskażesz i wzmocnisz posiadane Gifty ({0} razy).
355. [Wydarzenia i Przepustka [limtochess_bossreward_gift_enhance_disabled] — tekst] 강화할 수 있는 기프트가 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_gift_enhance_disabled].content
   limit: do 120 znaków
   EN: 강화할 수 있는 기프트가 없습니다.
   PL: Brak Giftów, które można wzmocnić.
356. [Wydarzenia i Przepustka [limtochess_bossreward_reroll_title] — tekst] 새로고침 기회 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_reroll_title].content
   (powtórzenie elementu 290 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
357. [Wydarzenia i Przepustka [limtochess_bossreward_reroll_desc] — tekst] 새로고침 기회를 {0}회 얻습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_reroll_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Reshuffle(s) gained.
   PL: Otrzymujesz odświeżenia: {0}.
358. [Wydarzenia i Przepustka [limtochess_bossreward_sync_under_title] — tekst] 동기화 {0}단계 이하인 인격 1명의 동기화 단계 +{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_sync_under_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Uptie +{1} for 1 Identity with {0} or lower Uptie Tier
   PL: 1 Tożsamość z synchronizacją co najwyżej {0}. stopnia: synchronizacja +{1}
359. [Wydarzenia i Przepustka [limtochess_bossreward_sync_plus_title] — tekst] 동기화 {0}단계 이하인 인격 1명의 동기화 단계 +{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_sync_plus_title].content
   (powtórzenie elementu 358 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Wydarzenia i Przepustka [limtochess_bossreward_sync_desc] — tekst] 조건에 맞는 인격 {0}명 중 1명을 고릅니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_sync_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Select 1 of {0} Identities that fulfil the conditions.
   PL: Wybierz 1 spośród Tożsamości spełniających warunek ({0}).
361. [Wydarzenia i Przepustka [limtochess_bossreward_sync_disabled] — tekst] 동기화를 올릴 수 있는 인격이 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_sync_disabled].content
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Wydarzenia i Przepustka [limtochess_bossreward_generic_title] — tekst] 범용 조각 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_generic_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Universal Sliver +{0}
   PL: Uniwersalne odłamki +{0}
363. [Wydarzenia i Przepustka [limtochess_bossreward_generic_desc] — tekst] 범용 조각이 +{0} 추가됩니다. 휴식에서 다른 인격의 동기화를 올릴 때 씁니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_generic_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Obtain +{0} Universal Slivers. Used to Uptie other Identities at Respites.
   PL: Otrzymujesz uniwersalne odłamki +{0}. Przydadzą się do synchronizacji innych Tożsamości podczas odpoczynku.
364. [Wydarzenia i Przepustka [limtochess_bossreward_gift_pick] — tekst] 도상 클리어 보상 : 기프트 강화
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_gift_pick].content
   limit: do 120 znaków
   EN: Schema Clear Rewards: Gift Upgrade
   PL: Nagroda za schemat: wzmocnienie Giftu
365. [Wydarzenia i Przepustka [limtochess_bossreward_gift_pick_count] — tekst] 도상 클리어 보상 : 기프트 강화 ({0}/{1})
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_gift_pick_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Schema Clear Rewards: Gift Upgrade ({0}/{1})
   PL: Nagroda za schemat: wzmocnienie Giftu ({0}/{1})
366. [Wydarzenia i Przepustka [limtochess_bossreward_enhance_change] — tekst] 강화 {0} → {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_enhance_change].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: 강화 {0} → {1}
   PL: Wzmocnienie {0} → {1}
367. [Wydarzenia i Przepustka [limtochess_bossreward_enhance_max] — tekst] 강화 최대
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_enhance_max].content
   limit: do 120 znaków
   EN: 강화 최대
   PL: Maks. wzmocnienie
368. [Wydarzenia i Przepustka [limtochess_bossreward_sync_pick] — tekst] 도상 클리어 보상 : 성장
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_sync_pick].content
   limit: do 120 znaków
   EN: Schema Clear Rewards: Upgrade
   PL: Nagroda za schemat: rozwój
369. [Wydarzenia i Przepustka [limtochess_bossreward_enhance_none] — tekst] 강화 불가
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_enhance_none].content
   limit: do 120 znaków
   EN: 강화 불가
   PL: Nie można wzmocnić
370. [Wydarzenia i Przepustka [limtochess_bossreward_pack_random] — tekst] + 무작위 팩 1개 ({0}등급)
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_pack_random].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: + 1 Random Pack (Tier {0})
   PL: + 1 losowy pakiet (ranga {0})
371. [Wydarzenia i Przepustka [limtochess_bossreward_pack_sinner] — tekst] + 선택한 수감자 팩 1개 ({0}등급)
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_pack_sinner].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: + Obtain 1 Pack for a selected Sinner (Tier {0})
   PL: + 1 pakiet wybranego Grzesznika (ranga {0})
372. [Wydarzenia i Przepustka [limtochess_bossreward_pack_sinner_pick] — tekst] 도상 클리어 보상 : 수감자 팩
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_pack_sinner_pick].content
   limit: do 120 znaków
   EN: Schema Clear Rewards: Sinner Packs
   PL: Nagroda za schemat: pakiet Grzesznika
373. [Wydarzenia i Przepustka [limtochess_bossreward_pack_sinner_change] — tekst] 수감자 팩 {0}등급
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_pack_sinner_change].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Tier {0} Sinner Pack
   PL: Pakiet Grzesznika rangi {0}
374. [Wydarzenia i Przepustka [limtochess_bossreward_pack_sinner_not_joined] — tekst] 편성 밖 — 인격 카드로 영입
   źródło: LimtochessUI.json :: dataList[id=limtochess_bossreward_pack_sinner_not_joined].content
   limit: do 120 znaków
   EN: Not in Team — Recruit via Identity Card
   PL: Poza składem - werbunek kartą Tożsamości
375. [Wydarzenia i Przepustka [limtochess_gauge_cycle] — tekst] TURN {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_gauge_cycle].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: TURN {0}
   PL: TURN {0}
376. [Wydarzenia i Przepustka [limtochess_unitstatus_break] — tekst] 흐트러짐
   źródło: LimtochessUI.json :: dataList[id=limtochess_unitstatus_break].content
   limit: do 120 znaków
   EN: STAGGER
   PL: Przełamanie
377. [Wydarzenia i Przepustka [limtochess_unitstatus_panic] — tekst] 패닉
   źródło: LimtochessUI.json :: dataList[id=limtochess_unitstatus_panic].content
   limit: do 120 znaków
   EN: Panic
   PL: Panika
378. [Wydarzenia i Przepustka [limtochess_unitstatus_erode] — tekst] 침식
   źródło: LimtochessUI.json :: dataList[id=limtochess_unitstatus_erode].content
   limit: do 120 znaków
   EN: Corrosion
   PL: Korozja
379. [Wydarzenia i Przepustka [limtochess_skillart_awaken] — tekst] 각성
   źródło: LimtochessUI.json :: dataList[id=limtochess_skillart_awaken].content
   limit: do 120 znaków
   EN: Awakening
   PL: Przebudzenie
380. [Wydarzenia i Przepustka [limtochess_skillart_erosion] — tekst] 침식
   źródło: LimtochessUI.json :: dataList[id=limtochess_skillart_erosion].content
   (powtórzenie elementu 378 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
381. [Wydarzenia i Przepustka [limtochess_unitstatus_lowmorale] — tekst] 동요
   źródło: LimtochessUI.json :: dataList[id=limtochess_unitstatus_lowmorale].content
   limit: do 120 znaków
   EN: Uneasy
   PL: Niepokój
382. [Wydarzenia i Przepustka [limtochess_egobar_auto_target] — tekst] 자동 타겟
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_auto_target].content
   limit: do 120 znaków
   EN: Auto-targeted
   PL: Auto-cel
383. [Wydarzenia i Przepustka [limtochess_egobar_waiting] — tekst] 발동 대기
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_waiting].content
   limit: do 120 znaków
   EN: Activation Standby
   PL: Czeka na użycie
384. [Wydarzenia i Przepustka [limtochess_egobar_waiting_target] — tekst] 발동 대기 → {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_waiting_target].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Acitvation Standby → {0}
   PL: Czeka na użycie → {0}
385. [Wydarzenia i Przepustka [limtochess_egobar_lethal] — tekst] 사망 직전
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_lethal].content
   limit: do 120 znaków
   EN: Death Imminent
   PL: Na skraju śmierci
386. [Wydarzenia i Przepustka [limtochess_egobar_aimed] — tekst] 타겟됨 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_aimed].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Targeted {0}
   PL: Na celowniku {0}
387. [Wydarzenia i Przepustka [limtochess_egobar_retreat] — tekst] 퇴각 중
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_retreat].content
   limit: do 120 znaków
   EN: Retreating
   PL: W odwrocie
388. [Wydarzenia i Przepustka [limtochess_egobar_block_defect] — tekst] 결함
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_block_defect].content
   limit: do 120 znaków
   EN: Defective
   PL: Wada
389. [Wydarzenia i Przepustka [limtochess_egobar_block_inactionable] — tekst] 행동 불가
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_block_inactionable].content
   limit: do 120 znaków
   EN: Immobilized
   PL: Unieruchomienie
390. [Wydarzenia i Przepustka [limtochess_egobar_block_resource] — tekst] 자원 부족
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_block_resource].content
   limit: do 120 znaków
   EN: Lack Resources
   PL: Brak zasobów
391. [Wydarzenia i Przepustka [limtochess_egobar_block_unusable] — tekst] 사용 불가
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_block_unusable].content
   limit: do 120 znaków
   EN: Cannot Use
   PL: Nie można użyć
392. [Wydarzenia i Przepustka [limtochess_egobar_onesided] — tekst] 일방 공격
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_onesided].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unopp.\nAtk
   PL: Atak\njednostr.
393. [Wydarzenia i Przepustka [limtochess_egobar_resonance] — tekst] 공명
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_resonance].content
   limit: do 120 znaków
   EN: Resonance
   PL: Rezonans
394. [Wydarzenia i Przepustka [limtochess_egobar_notice_lack] — tekst] 자원 부족 — {0} 더 필요
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_notice_lack].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Missing Resources — Need {0} more
   PL: Brak zasobów - potrzeba jeszcze {0}
395. [Wydarzenia i Przepustka [limtochess_egobar_notice_no_overclock] — tekst] 오버클록 불가 — 침식 스킬 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_egobar_notice_no_overclock].content
   limit: do 120 znaków
   EN: Cannot Overclock — No Corr. Skill
   PL: Nie można przetaktować - brak umiejętności korozji
396. [Wydarzenia i Przepustka [limtochess_roominfo_pack_label] — tekst] {0}등급 {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_pack_label].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Tier {0} {1}
   PL: Ranga {0} {1}
397. [Wydarzenia i Przepustka [limtochess_battle_pause] — tekst] 정지
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_pause].content
   limit: do 120 znaków
   EN: Pause
   PL: Zatrzymanie
398. [Wydarzenia i Przepustka [limtochess_battle_resume] — tekst] 재개
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_resume].content
   limit: do 120 znaków
   EN: Resume
   PL: Wznów
399. [Wydarzenia i Przepustka [limtochess_battle_speed] — tekst] {0}x
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_speed].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: x{0}
   PL: {0}x
400. [Wydarzenia i Przepustka [limtochess_battle_resume_hint] — tekst] [재개]를 눌러 계속
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_resume_hint].content
   limit: do 120 znaków
   EN: Press the [Play/Pause] button to continue
   PL: Naciśnij [Wznów], aby kontynuować
401. [Wydarzenia i Przepustka [limtochess_battle_resume_hint_key] — tekst] [재개]를 눌러 계속
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_resume_hint_key].content
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Wydarzenia i Przepustka [limtochess_battle_tail_speed] — tekst] 후반 배속 {0}x
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_tail_speed].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Tail-end Fast-forward x{0}
   PL: Przyspieszenie końcówki {0}x
403. [Wydarzenia i Przepustka [limtochess_battle_toggle_damage] — tekst] 대미지 숫자
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_toggle_damage].content
   limit: do 120 znaków
   EN: Damage Numbers
   PL: Liczby obrażeń
404. [Wydarzenia i Przepustka [limtochess_battle_toggle_hitfx] — tekst] 타격감
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_toggle_hitfx].content
   limit: do 120 znaków
   EN: 타격감
   PL: Odczucie ciosów
405. [Wydarzenia i Przepustka [limtochess_battle_toggle_ally_cards] — tekst] 아군 카드
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_toggle_ally_cards].content
   limit: do 120 znaków
   EN: Ally Cards
   PL: Karty sojuszników
406. [Wydarzenia i Przepustka [limtochess_battle_toggle_enemy_cards] — tekst] 적 카드
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_toggle_enemy_cards].content
   limit: do 120 znaków
   EN: Enemy Cards
   PL: Karty wrogów
407. [Wydarzenia i Przepustka [limtochess_battle_stage] — tekst] 제 {0}도상 {1}스테이지
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_stage].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Schema {0} Stage {1}
   PL: Schemat {0}, etap {1}
408. [Wydarzenia i Przepustka [limtochess_battle_turn] — tekst] 공통 턴 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_turn].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Shared Turn {0}
   PL: Wspólna tura {0}
409. [Wydarzenia i Przepustka [limtochess_report_seconds] — tekst] {0}s
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_seconds].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}s
   PL: {0}s
410. [Wydarzenia i Przepustka [limtochess_report_time] — tekst] 소요 시간
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_time].content
   limit: do 120 znaków
   EN: Elapsed Time
   PL: Czas trwania
411. [Wydarzenia i Przepustka [limtochess_roominfo_enemy_avg_level] — tekst] 적 평균 레벨
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_enemy_avg_level].content
   limit: do 120 znaków
   EN: Enemy Avg. Lvl
   PL: Średni poziom wroga
412. [Wydarzenia i Przepustka [limtochess_gauge_skill_tier] — tekst] 스킬 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_gauge_skill_tier].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Skill {0}
   PL: Umiejętność {0}
413. [Wydarzenia i Przepustka [limtochess_gauge_clash] — tekst] 합 진행
   źródło: LimtochessUI.json :: dataList[id=limtochess_gauge_clash].content
   limit: do 120 znaków
   EN: Clash
   PL: Starcie
414. [Wydarzenia i Przepustka [limtochess_gauge_onesided] — tekst] 일방 공격
   źródło: LimtochessUI.json :: dataList[id=limtochess_gauge_onesided].content
   limit: do 120 znaków
   EN: Unopposed Attack
   PL: Atak jednostronny
415. [Wydarzenia i Przepustka [limtochess_battle_retry_used_up] — tekst] 마지막 재도전입니다 — 패배하면 도상구축이 종료됩니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_retry_used_up].content
   limit: do 120 znaków
   EN: This is your last Retry! Defeat will end this Schemacraft run.
   PL: To ostatnia próba - porażka zakończy budowę schematu
416. [Wydarzenia i Przepustka [limtochess_battle_retry_count] — tekst] 재도전 {0}회 사용 (남은 횟수 {2})
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_retry_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {2}
   EN: {0} Retries used (Remaining: {2})
   PL: Ponowne próby: {0} (pozostało {2})
417. [Wydarzenia i Przepustka [limtochess_battle_retry_count_unlimited] — tekst] 재도전 {0}회 사용(무제한)
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_retry_count_unlimited].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Retries used (Unlimited)
   PL: Ponowne próby: {0} (bez limitu)
418. [Wydarzenia i Przepustka [limtochess_battle_retry_confirm_title] — tekst] 전투 재도전
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_retry_confirm_title].content
   limit: do 120 znaków
   EN: Retry Battle
   PL: Ponowna próba walki
419. [Wydarzenia i Przepustka [limtochess_battle_retry_confirm_desc] — tekst] 다시 시작하면 재도전 기회를 1회 사용합니다 (남은 횟수 {2}).\n다시 시작하시겠습니까?
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_retry_confirm_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {2}, \n
   EN: Restarting will consume 1 Retry token. (Remaining: {2})\nRestart?
   PL: Ponowne rozpoczęcie zużywa 1 ponowną próbę (pozostało {2}).\nZacząć od nowa?
420. [Wydarzenia i Przepustka [limtochess_battle_giveup_confirm_title] — tekst] 전투 포기
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_giveup_confirm_title].content
   limit: do 120 znaków
   EN: Forfeit Battle
   PL: Porzuć walkę
421. [Wydarzenia i Przepustka [limtochess_battle_giveup_confirm_desc] — tekst] 포기하면 재도전 기회를 1회 사용합니다 (남은 횟수 {2}).\n도상으로 돌아가며, 이 전투에 다시 들어갈 수 있습니다. 포기하시겠습니까?
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_giveup_confirm_desc].content
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {2}, \n
   EN: Forfeiting will consume 1 Retry token. (Remaining: {2})\nYou will be returned to the Schema map, and can choose to enter this Encounter again. Forfeit?
   PL: Porzucenie zużywa 1 ponowną próbę (pozostało {2}).\nWrócisz do schematu i będzie można wejść do tej walki ponownie. Porzucić?
422. [Wydarzenia i Przepustka [limtochess_battle_giveup_confirm_desc_last] — tekst] 재도전 횟수를 모두 사용했습니다.\n포기하면 이번 도상구축이 종료됩니다. 포기하시겠습니까?
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_giveup_confirm_desc_last].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Retries exhausted.\nForfeiting will end this Schemacraft run. Forfeit?
   PL: Wykorzystano wszystkie ponowne próby.\nPorzucenie zakończy tę budowę schematu. Porzucić?
423. [Wydarzenia i Przepustka [limtochess_room_info_elite_fx] — tekst] 정예 효과
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_info_elite_fx].content
   limit: do 120 znaków
   EN: Elite Effects
   PL: Efekty elitarne
424. [Wydarzenia i Przepustka [limtochess_elite_fx_brawler] — tekst] 싸움꾼
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_brawler].content
   limit: do 120 znaków
   EN: Brawlers
   PL: Zabijaki
425. [Wydarzenia i Przepustka [limtochess_elite_fx_brawler_desc] — tekst] 모든 적의 합 위력 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_brawler_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: All enemies gain Clash Power +{0}
   PL: Siła starcia wszystkich wrogów +{0}
426. [Wydarzenia i Przepustka [limtochess_elite_fx_footwork] — tekst] 발놀림
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_footwork].content
   limit: do 120 znaków
   EN: Footwork
   PL: Praca nóg
427. [Wydarzenia i Przepustka [limtochess_elite_fx_footwork_desc] — tekst] 모든 적의 속도 최솟값·최댓값 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_footwork_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: All enemies' Min & Max Speed +{0}
   PL: Min. i maks. szybkość wszystkich wrogów +{0}
428. [Wydarzenia i Przepustka [limtochess_elite_fx_weapon] — tekst] 연장
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_weapon].content
   limit: do 120 znaków
   EN: Tools of the Trade
   PL: Narzędzia fachu
429. [Wydarzenia i Przepustka [limtochess_elite_fx_weapon_desc] — tekst] 모든 적이 가하는 피해량 +{0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_weapon_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: All enemies deal +{0}% more damage
   PL: Obrażenia zadawane przez wszystkich wrogów +{0}%
430. [Wydarzenia i Przepustka [limtochess_elite_fx_firststrike] — tekst] 선제공격
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_firststrike].content
   limit: do 120 znaków
   EN: Strike First
   PL: Uderz pierwszy
431. [Wydarzenia i Przepustka [limtochess_elite_fx_firststrike_desc] — tekst] 전장에 등장한 적이 {0}턴 동안 가하는 피해량 +{1}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_firststrike_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Enemies on the field deal +{1}% more damage for {0} turns
   PL: Przez {0} tur obrażenia zadawane przez wrogów na polu walki +{1}%
432. [Wydarzenia i Przepustka [limtochess_elite_fx_tough] — tekst] 맷집
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_tough].content
   limit: do 120 znaków
   EN: Hardy
   PL: Wytrzymałość
433. [Wydarzenia i Przepustka [limtochess_elite_fx_tough_desc] — tekst] 모든 적의 최대 체력 +{0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_tough_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: All enemies' Max HP +{0}%
   PL: Maks. HP wszystkich wrogów +{0}%
434. [Wydarzenia i Przepustka [limtochess_elite_fx_struggle] — tekst] 발버둥
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_struggle].content
   limit: do 120 znaków
   EN: Tantrum
   PL: Szamotanina
435. [Wydarzenia i Przepustka [limtochess_elite_fx_struggle_desc] — tekst] 턴 시작 시 체력 50% 이하인 적이 피해량 증가 {0}, 신속 {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_struggle_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Turn Start: Enemies at 50% or lower HP gain {0} Damage Up and {1} Haste
   PL: Na początku tury wrogowie z HP 50% lub mniej zyskują: Wzrost Obrażeń {0}, Przyspieszenie {1}
436. [Wydarzenia i Przepustka [limtochess_elite_fx_boss] — tekst] 두목
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_boss].content
   limit: do 120 znaków
   EN: Big Boss
   PL: Herszt
437. [Wydarzenia i Przepustka [limtochess_elite_fx_boss_desc] — tekst] 스테이지 시작 시 최대 체력이 가장 높은 적 1명의 최대 체력 +{0}%, 가하는 피해량 +{1}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_boss_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Encounter Start: 1 enemy with the highest HP gain Max HP +{0}% and deal +{1}% more damage
   PL: Na początku etapu 1 wróg z najwyższym maks. HP: maks. HP +{0}%, zadawane obrażenia +{1}%
438. [Wydarzenia i Przepustka [limtochess_elite_fx_brawl] — tekst] 막싸움
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_brawl].content
   limit: do 120 znaków
   EN: Backstreets Fighters
   PL: Bijatyka
439. [Wydarzenia i Przepustka [limtochess_elite_fx_brawl_desc] — tekst] 적이 가하는 피해량 +{0}%, 적이 받는 피해량 +{1}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_brawl_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Enemies deal +{0}% damage and take +{1}% damage
   PL: Obrażenia zadawane przez wrogów +{0}%, otrzymywane przez wrogów +{1}%
440. [Wydarzenia i Przepustka [limtochess_elite_fx_loyalty] — tekst] 의리
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_loyalty].content
   limit: do 120 znaków
   EN: Loyalty
   PL: Lojalność
441. [Wydarzenia i Przepustka [limtochess_elite_fx_loyalty_desc] — tekst] 적 사망 시 전장의 다른 모든 적이 다음 턴에 공격 레벨 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_loyalty_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: When an enemy is defeated, all other enemies gain Offense Level {0} next turn
   PL: Po śmierci wroga wszyscy pozostali wrogowie na polu walki: poziom ataku +{0} w następnej turze
442. [Wydarzenia i Przepustka [limtochess_elite_fx_interest] — tekst] 이자
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_interest].content
   limit: do 120 znaków
   EN: With Interest
   PL: Z odsetkami
443. [Wydarzenia i Przepustka [limtochess_elite_fx_interest_desc] — tekst] 모든 적의 공격 레벨 +{0}, 턴이 지날 때마다 +{1}씩 (합산 최대 +{2})
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_interest_desc].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: All enemies gain Offense Level +{0}; increases by +{1} with each passing turn (max total +{2})
   PL: Poziom ataku wszystkich wrogów +{0}, co turę kolejne +{1} (łącznie maks. +{2})
444. [Wydarzenia i Przepustka [limtochess_elite_fx_companion] — tekst] 길동무
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_companion].content
   limit: do 120 znaków
   EN: Taking You With Me
   PL: Towarzysz drogi
445. [Wydarzenia i Przepustka [limtochess_elite_fx_companion_desc] — tekst] 적이 받는 스킬 피해 +{0}% 대신, 받은 최종 피해량의 {1}%를 공격한 수감자에게 되돌림
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_companion_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Enemies take +{0}% Skill damage; reflect {1}% of the final damage taken to the Sinner
   PL: Obrażenia umiejętności na wrogach +{0}%, lecz {1}% końcowych obrażeń wraca do atakującego Grzesznika
446. [Wydarzenia i Przepustka [limtochess_elite_fx_intimidate] — tekst] 위압
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_intimidate].content
   limit: do 120 znaków
   EN: Domineer
   PL: Zastraszenie
447. [Wydarzenia i Przepustka [limtochess_elite_fx_intimidate_desc] — tekst] 수감자가 합 패배 시 또는 다른 수감자 사망 시 잃는 정신력 {0}배
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_intimidate_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Lose x{0} SP when a Sinner loses a Clash or when another Sinner is defeated
   PL: Utrata Poczytalności po przegranym starciu Grzesznika lub śmierci innego Grzesznika: x{0}
448. [Wydarzenia i Przepustka [limtochess_elite_fx_backer] — tekst] 뒷배
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_backer].content
   limit: do 120 znaków
   EN: Got Your Back
   PL: Plecy
449. [Wydarzenia i Przepustka [limtochess_elite_fx_backer_desc] — tekst] 대기 중인 적이 전장에 나올 때마다 정신력이 있는 모든 적의 정신력 +{0}, 다음 턴 신속 {1}·더하기 코인 강화 {2}
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fx_backer_desc].content
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Whenever a Backup enemy enters the field, all SP unit enemies heal +{0} SP, then gain {1} Haste and {2} Plus Coin Boost next turn
   PL: Gdy wróg z rezerwy wchodzi na pole walki: Poczytalność wszystkich wrogów z Poczytalnością +{0}, w następnej turze Przyspieszenie {1} · Wzmocnienie dodatniej monety {2}
450. [Wydarzenia i Przepustka [limtochess_event_deck_title] — tekst] 선택지 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_deck_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Choice {0}
   PL: Wybór {0}
451. [Wydarzenia i Przepustka [limtochess_event_deck_text] — tekst] 덱을 다듬을 기회다. 고른 칸의 대가는 판이 끝날 때까지 모든 적에게 걸린다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_deck_text].content
   limit: do 120 znaków
   EN: Time to hone the Team. All enemies gain the "Consequences" until the end of the run.
   PL: Czas dopracować talię. Cena wybranej opcji obciąży wszystkich wrogów do końca rozgrywki.
452. [Wydarzenia i Przepustka [limtochess_event_boss_title] — tekst] 보스 선택지 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Boss Choice {0}
   PL: Wybór bossa {0}
453. [Wydarzenia i Przepustka [limtochess_event_boss_text] — tekst] 이번 판의 최종 보스를 정한다. 대가는 없다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_text].content
   limit: do 120 znaków
   EN: Select the final boss of this run. There are no Consequences.
   PL: Wskaż ostatniego bossa tej rozgrywki. Bez żadnej ceny.
454. [Wydarzenia i Przepustka [limtochess_event_effect_none] — tekst] 효과 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_none].content
   limit: do 120 znaków
   EN: No effect
   PL: Bez efektu
455. [Wydarzenia i Przepustka [limtochess_event_effect_reroll_segment] — tekst] 이번 도상 새로고침 기회 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_reroll_segment].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Reshuffles for this Schema +{0}
   PL: Odświeżenia w tym schemacie +{0}
456. [Wydarzenia i Przepustka [limtochess_event_effect_reroll_carry] — tekst] 새로고침 기회 +{0} (다음 도상 이월)
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_reroll_carry].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Reshuffles +{0} (carries over to the next Schema)
   PL: Odświeżenia +{0} (przechodzą do następnego schematu)
457. [Wydarzenia i Przepustka [limtochess_event_effect_sync_pick] — tekst] 고른 인격 {0}명 동기화 +1단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_sync_pick].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Uptie +1 for {0} selected ID(s)
   PL: Wybrane Tożsamości ({0}): synchronizacja +1 stopień
458. [Wydarzenia i Przepustka [limtochess_event_effect_sync_pick_set] — tekst] 고른 인격 {0}명 동기화 {1}단계로
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_sync_pick_set].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Uptie {0} selected ID(s) to Uptie {1}
   PL: Wybrane Tożsamości ({0}): synchronizacja do {1}. stopnia
459. [Wydarzenia i Przepustka [limtochess_event_effect_sync_random] — tekst] 무작위 인격 {0}명 동기화 +1단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_sync_random].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Uptie +1 for {0} random ID(s)
   PL: Losowe Tożsamości ({0}): synchronizacja +1 stopień
460. [Wydarzenia i Przepustka [limtochess_event_effect_recruit_pick] — tekst] 편성에 없는 수감자 1명 영입\n동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_recruit_pick].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {1}, \n
   EN: Recruit 1 Sinner not in the Team\nRecruited at Uptie {1}
   PL: Zwerbuj 1 Grzesznika spoza składu\nSynchronizacja {1}. stopnia
461. [Wydarzenia i Przepustka [limtochess_event_effect_pack_random] — tekst] 무작위 팩 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_pack_random].content
   limit: do 120 znaków
   EN: Obtain a random Pack
   PL: Otrzymujesz losowy pakiet
462. [Wydarzenia i Przepustka [limtochess_event_effect_pack_keyword] — tekst] 고른 키워드의 팩 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_pack_keyword].content
   limit: do 120 znaków
   EN: Select and obtain a Keyword Pack
   PL: Otrzymujesz pakiet wybranego słowa kluczowego
463. [Wydarzenia i Przepustka [limtochess_event_effect_pack_random_grade] — tekst] 무작위 {0}등급 팩 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_pack_random_grade].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Obtain a Tier {0} Pack
   PL: Otrzymujesz losowy pakiet rangi {0}
464. [Wydarzenia i Przepustka [limtochess_event_effect_pack_keyword_grade] — tekst] 고른 키워드의 {0}등급 팩 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_pack_keyword_grade].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Select and obtain a Tier {0} Keyword Pack
   PL: Otrzymujesz pakiet rangi {0} wybranego słowa kluczowego
465. [Wydarzenia i Przepustka [limtochess_event_effect_ego_pick] — tekst] 편성 수감자의 E.G.O 1개 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_ego_pick].content
   limit: do 120 znaków
   EN: Equip 1 E.G.O for a Sinner in the Team
   PL: Załóż 1 E.G.O Grzesznikowi ze składu
466. [Wydarzenia i Przepustka [limtochess_event_effect_ego_keyword] — tekst] 고른 키워드의 E.G.O 1개 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_ego_keyword].content
   limit: do 120 znaków
   EN: Equip 1 E.G.O from the selected Keyword
   PL: Załóż 1 E.G.O wybranego słowa kluczowego
467. [Wydarzenia i Przepustka [limtochess_event_effect_reroll_to_generic] — tekst] 남은 새로고침 기회 {0}개당 범용 조각 1개로 교환
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_reroll_to_generic].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Obtain 1 Universal Sliver for every {0} remaining Reshuffle
   PL: Wymień pozostałe odświeżenia: za każde {0} - 1 uniwersalny odłamek
468. [Wydarzenia i Przepustka [limtochess_event_effect_swap_affiliation_random] — tekst] 무작위 수감자 {0}명을 같은 소속 인격으로 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_swap_affiliation_random].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Replace the ID(s) of {0} random Sinners with ID(s) of the same faction
   PL: Losowi Grzesznicy ({0}): wymiana na Tożsamość z tej samej frakcji
469. [Wydarzenia i Przepustka [limtochess_event_effect_swap_affiliation_pick] — tekst] 수감자 1명을 같은 소속 인격으로 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_swap_affiliation_pick].content
   limit: do 120 znaków
   EN: Replace 1 Sinner's ID with an ID of the same faction
   PL: 1 Grzesznik: wymiana na Tożsamość z tej samej frakcji
470. [Wydarzenia i Przepustka [limtochess_event_effect_cost_up_tail] — tekst] {0}% 확률로 코스트 +1
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_cost_up_tail].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: {0}% chance for Cost +1
   PL: {0}% szans na Cost +1
471. [Wydarzenia i Przepustka [limtochess_event_effect_swap_pick] — tekst] 편성 수감자 1명을 다른 인격으로 교체\n동기화 유지
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_swap_pick].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Replace 1 Sinner in the Team with a different Identity\nUptie Tier carries over
   PL: Wymień 1 Grzesznika ze składu na inną Tożsamość\nSynchronizacja zostaje
472. [Wydarzenia i Przepustka [limtochess_event_effect_swap_all_cost_up] — tekst] 편성 전원을 무작위 인격으로 교체\n동기화 유지 · {0}% 확률로 코스트 +1
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_swap_all_cost_up].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Replace the entire Team with different, random Identities\nUptie Tier carries over; {0} chance for Cost +1
   PL: Cały skład wymieniony na losowe Tożsamości\nSynchronizacja zostaje · {0}% szans na Cost +1
473. [Wydarzenia i Przepustka [limtochess_event_effect_swap_one_random] — tekst] 무작위 수감자 1명을 무작위 인격으로 교체\n동기화 무작위
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_swap_one_random].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Replace 1 random Sinner in the Team with a random Identity\nUptie Tier randomized
   PL: 1 losowy Grzesznik: wymiana na losową Tożsamość\nLosowa synchronizacja
474. [Wydarzenia i Przepustka [limtochess_event_effect_swap_one_cost_up] — tekst] 무작위 수감자 1명을 무작위 인격으로 교체\n동기화 유지 · {0}% 확률로 코스트 +1
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_swap_one_cost_up].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Replace 1 random Sinner in the Team with a random Identity\nUptie Tier carries over; {0}% chance for Cost +1
   PL: 1 losowy Grzesznik: wymiana na losową Tożsamość\nSynchronizacja zostaje · {0}% szans na Cost +1
475. [Wydarzenia i Przepustka [limtochess_event_effect_pack_grade_open] — tekst] 새로고침 기회 {0}회 소모 · 무작위 {1}등급 팩 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_pack_grade_open].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Spend {0} Reshuffles left · Obtain a Tier {1} Pack
   PL: Zużywasz odświeżenia ({0}) · losowy pakiet rangi {1}
476. [Wydarzenia i Przepustka [limtochess_event_effect_pack_sync_tail] — tekst] 인격 동기화 {0}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_pack_sync_tail].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: ID Uptie Tier {0}
   PL: Synchronizacja Tożsamości {0}. stopnia
477. [Wydarzenia i Przepustka [limtochess_event_reroll_left] — tekst] 남은 새로고침 기회 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_reroll_left].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Remaining Reshuffles: {0}
   PL: Pozostałe odświeżenia: {0}
478. [Wydarzenia i Przepustka [limtochess_event_effect_swap_cost_up_pick] — tekst] 고른 수감자 1명을 코스트 +1 인격으로 교체\n동기화 유지
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_swap_cost_up_pick].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Select and replace 1 Sinner with an Identity of 1 higher Cost\nUptie Tier carries over
   PL: Wymień 1 wybranego Grzesznika na Tożsamość o Cost +1\nSynchronizacja zostaje
479. [Wydarzenia i Przepustka [limtochess_event_effect_swap_cost_up_pick_multi] — tekst] 고른 수감자 {0}명을 코스트 +1 인격으로 교체\n동기화 유지
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_swap_cost_up_pick_multi].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Select and replace {0} Sinner(s) with an Identity of 1 higher Cost\nUptie Tier carries over
   PL: Wymień wybranych Grzeszników ({0}) na Tożsamości o Cost +1\nSynchronizacja zostaje
480. [Wydarzenia i Przepustka [limtochess_event_effect_swap_one_pick] — tekst] 고른 수감자 1명을 무작위 인격으로 교체\n동기화 유지 · 코스트 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_swap_one_pick].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Select and replace 1 Sinner with a random Identity\nUptie Tier carries over; Cost {0}
   PL: Wymień 1 wybranego Grzesznika na losową Tożsamość\nSynchronizacja zostaje · Cost {0}
481. [Wydarzenia i Przepustka [limtochess_event_effect_final_boss] — tekst] 최종 보스 → {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_final_boss].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Final Boss → {0}
   PL: Ostatni boss → {0}
482. [Wydarzenia i Przepustka [limtochess_event_effect_segment_boss] — tekst] 제 {0}도상 보스 → {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_segment_boss].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Schema {0} Boss → {1}
   PL: Boss schematu {0} → {1}
483. [Wydarzenia i Przepustka [limtochess_event_effect_segment_pool] — tekst] 제 {0}도상 전투가 {1}의 적으로 바뀜
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_segment_pool].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Schema {0} Encounters will feature enemies from {1}
   PL: Walki schematu {0}: wrogowie z {1}
484. [Wydarzenia i Przepustka [limtochess_event_effect_stage_unlock] — tekst] 보스 변경 없음 · 보스 선택지 {0} 등장 가능
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_stage_unlock].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: No change to the boss · Boss Option {0} may appear
   PL: Boss bez zmian · może pojawić się wybór bossa {0}
485. [Wydarzenia i Przepustka [limtochess_event_effect_decline] — tekst] 보스 변경 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_decline].content
   limit: do 120 znaków
   EN: No change to the boss
   PL: Boss bez zmian
486. [Wydarzenia i Przepustka [limtochess_event_locked] — tekst] 미해금 — {0} 격파 필요
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_locked].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Locked: Defeat {0}
   PL: Zablokowane - wymaga pokonania: {0}
487. [Wydarzenia i Przepustka [limtochess_event_hardship_hp] — tekst] 모든 적의 체력 +{0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_hardship_hp].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: All enemies gain HP +{0}%
   PL: HP wszystkich wrogów +{0}%
488. [Wydarzenia i Przepustka [limtochess_event_hardship_dmg] — tekst] 모든 적이 가하는 피해량 +{0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_hardship_dmg].content
   (powtórzenie elementu 429 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [Wydarzenia i Przepustka [limtochess_event_hardship_none] — tekst] 고난 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_hardship_none].content
   limit: do 120 znaków
   EN: No Obstacle
   PL: Bez trudów
490. [Wydarzenia i Przepustka [limtochess_event_pick_cost_up_sinner] — tekst] 코스트 +1 인격으로 바꿀 수감자를 고르세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_cost_up_sinner].content
   limit: do 120 znaków
   EN: Select the Sinner to be replaced with an Identity of 1 higher Cost.
   PL: Wybierz Grzesznika do wymiany na Tożsamość o Cost +1.
491. [Wydarzenia i Przepustka [limtochess_event_pick_swap_one_sinner] — tekst] 무작위 인격으로 바꿀 수감자를 고르세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_swap_one_sinner].content
   limit: do 120 znaków
   EN: Select the Sinner to be replaced with a random Identity.
   PL: Wybierz Grzesznika do wymiany na losową Tożsamość.
492. [Wydarzenia i Przepustka [limtochess_event_pick_sinner] — tekst] 동기화를 올릴 인격을 고르세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_sinner].content
   limit: do 120 znaków
   EN: Select the Identity to Uptie.
   PL: Wybierz Tożsamość do synchronizacji.
493. [Wydarzenia i Przepustka [limtochess_event_pick_personality] — tekst] 영입할 인격을 고르세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_personality].content
   limit: do 120 znaków
   EN: Select the Identity to recruit.
   PL: Wybierz Tożsamość do zwerbowania.
494. [Wydarzenia i Przepustka [limtochess_event_pick_ego] — tekst] 장착할 E.G.O를 고르세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_ego].content
   limit: do 120 znaków
   EN: Select the E.G.O to equip.
   PL: Wybierz E.G.O do założenia.
495. [Wydarzenia i Przepustka [limtochess_event_pick_keyword] — tekst] 받을 팩의 키워드를 고르세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_keyword].content
   limit: do 120 znaków
   EN: Select the Pack Keyword.
   PL: Wybierz słowo kluczowe pakietu.
496. [Wydarzenia i Przepustka [limtochess_event_boss_name_jun] — tekst] 흑운회 부조장 쥰
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_name_jun].content
   limit: do 120 znaków
   EN: Kurokumo Clan Captain Jun
   PL: Wicedowódca Klanu Kurokumo Jun
497. [Wydarzenia i Przepustka [limtochess_event_boss_name_ricardo] — tekst] 리카르도
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_name_ricardo].content
   limit: do 120 znaków
   EN: Ricardo
   PL: Ricardo
498. [Wydarzenia i Przepustka [limtochess_event_boss_name_cleaners] — tekst] 도시의 청소부
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_name_cleaners].content
   limit: do 120 znaków
   EN: The City's Sweepers
   PL: Zamiatacze Miasta
499. [Wydarzenia i Przepustka [limtochess_event_boss_name_alley] — tekst] 골목 파수견·포레그
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_name_alley].content
   limit: do 120 znaków
   EN: Alleyway Watchdog & Four-legs
   PL: Zaułkowy Pies Stróżujący · Foreleg
500. [Wydarzenia i Przepustka [limtochess_event_boss_name_blackcloud] — tekst] 흑운회
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_name_blackcloud].content
   limit: do 120 znaków
   EN: Kurokumo Clan
   PL: Klan Kurokumo
501. [Wydarzenia i Przepustka [limtochess_event_skip_text] — tekst] 무작위 패널티 1개 (정신력·조각·체력·공격 레벨·합 위력 감소)
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_skip_text].content
   limit: do 120 znaków
   EN: Random Penalty x1 (selected from: SP/Sliver/HP/Offense Level/Clash Power loss)
   PL: 1 losowa kara (utrata Poczytalności, odłamków, HP, poziomu ataku lub siły starcia)
502. [Wydarzenia i Przepustka [limtochess_event_skip_short] — tekst] 받지 않기
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_skip_short].content
   (powtórzenie elementu 166 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
503. [Wydarzenia i Przepustka [limtochess_event_skip_text_reserve_roll] — tekst] 무작위 패널티 1개 (정신력·조각·체력·공격 레벨·합 위력 감소)
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_skip_text_reserve_roll].content
   (powtórzenie elementu 501 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Wydarzenia i Przepustka [limtochess_event_skip_short_reserve_roll] — tekst] 받지 않기 · 추가 굴림 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_skip_short_reserve_roll].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Decline & Bonus Roll(s) +{0}
   PL: Zrezygnuj · dodatkowe rzuty +{0}
505. [Wydarzenia i Przepustka [limtochess_event_penalty_none] — tekst] 패널티 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_none].content
   limit: do 120 znaków
   EN: No Penalties
   PL: Brak kar
506. [Wydarzenia i Przepustka [limtochess_event_penalty_mentalall] — tekst] 편성 수감자 전원 정신력 −{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_mentalall].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: All Sinners in the Team: SP -{0}
   PL: Poczytalność wszystkich Grzeszników w składzie -{0}
507. [Wydarzenia i Przepustka [limtochess_event_penalty_mentalrandom] — tekst] 무작위 수감자 {0}명 정신력 −{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_mentalrandom].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} Random Sinners: SP -{1}
   PL: Losowi Grzesznicy ({0}): Poczytalność -{1}
508. [Wydarzenia i Przepustka [limtochess_event_penalty_fragmentsinner] — tekst] 수감자 {0}의 동기화 조각을 0으로
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_fragmentsinner].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}'s Uptie Sliver reduced to 0
   PL: Odłamki synchronizacji Grzesznika {0} spadają do 0
509. [Wydarzenia i Przepustka [limtochess_event_penalty_fragmentgeneric] — tekst] 범용 조각 {0}개 잃음
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_fragmentgeneric].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Lost {0} Universal Slivers
   PL: Utracone uniwersalne odłamki: {0}
510. [Wydarzenia i Przepustka [limtochess_event_penalty_fragment_random] — tekst] 무작위 1명
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_fragment_random].content
   limit: do 120 znaków
   EN: 무작위 1명
   PL: 1 losowy Grzesznik
511. [Wydarzenia i Przepustka [limtochess_event_penalty_hpall] — tekst] 스테이지 시작 시 출격 아군 전원 최대 체력의 {0}% 체력 감소
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_hpall].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Encounter Start: All fielded Identities lose {0}% HP
   PL: Na początku etapu wszyscy wystawieni sojusznicy tracą HP równe {0}% maks. HP
512. [Wydarzenia i Przepustka [limtochess_event_penalty_hprandom] — tekst] 스테이지 시작 시 무작위 출격 아군 {0}명 최대 체력의 {1}% 체력 감소
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_hprandom].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Encounter Start: {0} random fielded Identities lose {1}% HP
   PL: Na początku etapu losowi wystawieni sojusznicy ({0}) tracą HP równe {1}% maks. HP
513. [Wydarzenia i Przepustka [limtochess_event_penalty_attackdownall] — tekst] 스테이지 시작 시 출격 아군 전원 공격 레벨 감소 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_attackdownall].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Encounter Start: All fielded Identities lose {0} Offense Level
   PL: Na początku etapu poziom ataku wszystkich wystawionych sojuszników -{0}
514. [Wydarzenia i Przepustka [limtochess_event_penalty_attackdownrandom] — tekst] 스테이지 시작 시 무작위 출격 아군 {0}명 공격 레벨 감소 {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_attackdownrandom].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Encounter Start: {0} random fielded Identities lose {1} Offense Level
   PL: Na początku etapu losowi wystawieni sojusznicy ({0}): poziom ataku -{1}
515. [Wydarzenia i Przepustka [limtochess_event_penalty_clashdownall] — tekst] 스테이지 시작 시 출격 아군 전원 합 위력 감소 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_clashdownall].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Encounter Start: All fielded Identities lose {0} Clash Power
   PL: Na początku etapu siła starcia wszystkich wystawionych sojuszników -{0}
516. [Wydarzenia i Przepustka [limtochess_event_penalty_clashdownrandom] — tekst] 스테이지 시작 시 무작위 출격 아군 {0}명 합 위력 감소 {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_clashdownrandom].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Encounter Start: {0} random fielded Identities lose {1} Clash Power
   PL: Na początku etapu losowi wystawieni sojusznicy ({0}): siła starcia -{1}
517. [Wydarzenia i Przepustka [limtochess_event_penalty_pending] — tekst] 다음 전투 패널티 {0}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_pending].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Penalty(ies) in the next Encounter
   PL: Kary w następnej walce: {0}
518. [Wydarzenia i Przepustka [limtochess_event_penalty_nextbattle] — tekst] 다음 전투 1회 — {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_nextbattle].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: 다음 전투 1회 — {0}
   PL: Tylko następna walka - {0}
519. [Wydarzenia i Przepustka [limtochess_event_penalty_immediate] — tekst] 즉시 — {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_immediate].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: 즉시 — {0}
   PL: Natychmiast - {0}
520. [Wydarzenia i Przepustka [limtochess_event_penalty_fragment_now] — tekst] (지금 {0}개)
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_fragment_now].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: (지금 {0}개)
   PL: (obecnie: {0})
521. [Wydarzenia i Przepustka [limtochess_event_penalty_label] — tekst] 패널티
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_penalty_label].content
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
522. [Wydarzenia i Przepustka [limtochess_hud_hardship] — tekst] 고난 : {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_hardship].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Obstacle: {0}
   PL: Trudy: {0}
523. [Wydarzenia i Przepustka [limtochess_hud_segment_penalty] — tekst] 도상 왜곡 : {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_segment_penalty].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Schema Deformation: {0}
   PL: Wypaczenie schematu: {0}
524. [Wydarzenia i Przepustka [limtochess_hud_none] — tekst] 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_none].content
   limit: do 120 znaków
   EN: None
   PL: Brak
525. [Wydarzenia i Przepustka [limtochess_hud_hardship_hp] — tekst] 적 체력 {0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_hardship_hp].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Enemy HP {0}%
   PL: HP wrogów {0}%
526. [Wydarzenia i Przepustka [limtochess_hud_hardship_dmg] — tekst] 적 피해량 {0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_hardship_dmg].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Enemy Damage {0}%
   PL: Obrażenia wrogów {0}%
527. [Wydarzenia i Przepustka [limtochess_hud_hardship_atk] — tekst] 공격 레벨 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_hardship_atk].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Offense Level {0}
   PL: Poziom ataku {0}
528. [Wydarzenia i Przepustka [limtochess_hud_hardship_def] — tekst] 방어 레벨 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_hardship_def].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defense Level {0}
   PL: Poziom obrony {0}
529. [Wydarzenia i Przepustka [limtochess_hud_hardship_order] — tekst] 고른 고난 : {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_hardship_order].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Selected Obstacle: {0}
   PL: Wybrane trudy: {0}
530. [Wydarzenia i Przepustka [limtochess_hud_penalty_order] — tekst] 적용 순서 : {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_penalty_order].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Order: {0}
   PL: Kolejność działania: {0}
531. [Wydarzenia i Przepustka [limtochess_hud_penalty_target_all] — tekst] 도상 왜곡은 이번 도상의 모든 전투에 적용됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_penalty_target_all].content
   limit: do 120 znaków
   EN: Schema Deformation affects all Encounters in this Schema.
   PL: Wypaczenie schematu dotyczy wszystkich walk w tym schemacie.
532. [Wydarzenia i Przepustka [limtochess_hud_penalty_target_boss] — tekst] 도상 왜곡은 이번 도상의 보스 전투에 적용됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_hud_penalty_target_boss].content
   limit: do 120 znaków
   EN: Schema Deformation affects the Boss Encounter in this Schema.
   PL: Wypaczenie schematu dotyczy walki z bossem w tym schemacie.
533. [Wydarzenia i Przepustka [limtochess_event_pick_swap] — tekst] 바꿔 들일 인격을 고르세요. (동기화 유지)
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_swap].content
   limit: do 120 znaków
   EN: Select the Identity to Swap in. (Uptie Tier carries over)
   PL: Wybierz Tożsamość na zamianę. (synchronizacja zostaje)
534. [Wydarzenia i Przepustka [limtochess_synergy_line] — tekst] 시너지 : {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_line].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Synergy: {0}
   PL: Synergia: {0}
535. [Wydarzenia i Przepustka [limtochess_synergy_item] — tekst] {0}(덱 {1}명)
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_item].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}(덱 {1}명)
   PL: {0} (w talii: {1})
536. [Wydarzenia i Przepustka [limtochess_synergy_item_strength] — tekst] {0} {1}(덱 {2}명)
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_item_strength].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0} {1}(덱 {2}명)
   PL: {0} {1} (w talii: {2})
537. [Wydarzenia i Przepustka [limtochess_synergy_more] — tekst] +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_more].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: +{0}
   PL: +{0}
538. [Wydarzenia i Przepustka [limtochess_synergy_tag] — tekst] {0} {1}명
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_tag].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} {1}명
   PL: {0}: {1}
539. [Wydarzenia i Przepustka [limtochess_synergy_strength_1] — tekst] 약
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_strength_1].content
   limit: do 120 znaków
   EN: Weak
   PL: Słaba
540. [Wydarzenia i Przepustka [limtochess_synergy_strength_2] — tekst] 중
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_strength_2].content
   limit: do 120 znaków
   EN: Average
   PL: Średnia
541. [Wydarzenia i Przepustka [limtochess_synergy_strength_3] — tekst] 강
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_strength_3].content
   limit: do 120 znaków
   EN: Powerful
   PL: Silna
542. [Wydarzenia i Przepustka [limtochess_synergy_set_full_stop_office] — tekst] 마침표 사무소
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_full_stop_office].content
   limit: do 120 znaków
   EN: Full-Stop Office
   PL: Biuro Kropka
543. [Wydarzenia i Przepustka [limtochess_synergy_set_black_beast_hongyuan_lord] — tekst] 흑수 + 홍원 군주 홍루
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_black_beast_hongyuan_lord].content
   limit: do 120 znaków
   EN: The Heishou + The Lord of Hongyuan Hong Lu
   PL: Heishou + Hong Lu (Władca Hongyuan)
544. [Wydarzenia i Przepustka [limtochess_synergy_set_black_beast_horse_family_ga] — tekst] 흑수 - 오 필두 이상 + 가주 후보 이스마엘
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_black_beast_horse_family_ga].content
   limit: do 120 znaków
   EN: Heishou Pack - Wu Branch Adept Yi Sang + Family Hierarch Candidate Ishmael
   PL: Yi Sang (Wataha Heishou - Przodownik Gałęzi Wu) + Ishmael (Kandydat na głowę rodu)
545. [Wydarzenia i Przepustka [limtochess_synergy_set_blade_lineage] — tekst] 검계
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_blade_lineage].content
   limit: do 120 znaków
   EN: Blade Lineage
   PL: Ród Ostrza
546. [Wydarzenia i Przepustka [limtochess_synergy_set_blade_lineage_chakyeong_hwido] — tekst] 검계 + 착영휘도
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_blade_lineage_chakyeong_hwido].content
   limit: do 120 znaków
   EN: Blade Lineage + Shadow-vested Bladesinger
   PL: Ród Ostrza + Ostrze Spowite Cieniem
547. [Wydarzenia i Przepustka [limtochess_synergy_set_black_cloud] — tekst] 흑운회
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_black_cloud].content
   (powtórzenie elementu 500 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
548. [Wydarzenia i Przepustka [limtochess_synergy_set_wedge_office] — tekst] 쐐기 사무소
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_wedge_office].content
   limit: do 120 znaków
   EN: Wedge Office
   PL: Biuro Klin
549. [Wydarzenia i Przepustka [limtochess_synergy_set_wedge_dawn_office] — tekst] 쐐기 + 새벽 사무소
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_wedge_dawn_office].content
   limit: do 120 znaków
   EN: Wedge + Dawn Office
   PL: Klin + Biuro Jutrzenka
550. [Wydarzenia i Przepustka [limtochess_synergy_set_dawn_office] — tekst] 새벽 사무소
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_dawn_office].content
   limit: do 120 znaków
   EN: Dawn Office
   PL: Biuro Jutrzenka
551. [Wydarzenia i Przepustka [limtochess_synergy_set_spider_house] — tekst] 거미집
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_spider_house].content
   limit: do 120 znaków
   EN: The House of Spiders
   PL: Dom Pająków
552. [Wydarzenia i Przepustka [limtochess_synergy_set_spider_house_thumb] — tekst] 거미집 엄지
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_spider_house_thumb].content
   limit: do 120 znaków
   EN: The House of Spiders: The Thumb
   PL: Dom Pająków: Kciuk
553. [Wydarzenia i Przepustka [limtochess_synergy_set_spider_house_middle] — tekst] 거미집 중지
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_spider_house_middle].content
   limit: do 120 znaków
   EN: The House of Spiders: The Middle
   PL: Dom Pająków: Środkowy Palec
554. [Wydarzenia i Przepustka [limtochess_synergy_set_spider_house_ring] — tekst] 거미집 약지
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_spider_house_ring].content
   limit: do 120 znaków
   EN: The House of Spiders: The Ring
   PL: Dom Pająków: Serdeczny Palec
555. [Wydarzenia i Przepustka [limtochess_synergy_set_ring_finger] — tekst] 약지
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ring_finger].content
   limit: do 120 znaków
   EN: The Ring
   PL: Serdeczny Palec
556. [Wydarzenia i Przepustka [limtochess_synergy_set_ring_finger_fauvism] — tekst] 약지 야수파
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ring_finger_fauvism].content
   limit: do 120 znaków
   EN: Fauvists of the Ring
   PL: Fowizm Serdecznego Palca
557. [Wydarzenia i Przepustka [limtochess_synergy_set_index_finger] — tekst] 검지
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_index_finger].content
   limit: do 120 znaków
   EN: The Index
   PL: Wskaziciel
558. [Wydarzenia i Przepustka [limtochess_synergy_set_thumb_finger] — tekst] 엄지
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_thumb_finger].content
   limit: do 120 znaków
   EN: The Thumb
   PL: Kciuk
559. [Wydarzenia i Przepustka [limtochess_synergy_set_middle_finger] — tekst] 중지
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_middle_finger].content
   limit: do 120 znaków
   EN: The Middle
   PL: Środkowy Palec
560. [Wydarzenia i Przepustka [limtochess_synergy_set_middle_finger_spider_house] — tekst] 중지·거미집
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_middle_finger_spider_house].content
   limit: do 120 znaków
   EN: The Middle & The House of Spiders
   PL: Środkowy Palec · Dom Pająków
561. [Wydarzenia i Przepustka [limtochess_synergy_set_le_rouge] — tekst] 르루주
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_le_rouge].content
   limit: do 120 znaków
   EN: Le Rouge
   PL: Le Rouge
562. [Wydarzenia i Przepustka [limtochess_synergy_set_le_noir] — tekst] 르누아르
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_le_noir].content
   limit: do 120 znaków
   EN: Le Noir
   PL: Le Noir
563. [Wydarzenia i Przepustka [limtochess_synergy_set_la_mancha_land] — tekst] 라만차랜드
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_la_mancha_land].content
   limit: do 120 znaków
   EN: La Manchaland
   PL: La Manchaland
564. [Wydarzenia i Przepustka [limtochess_synergy_set_la_mancha_land_mircalla] — tekst] 라만차랜드 + 갈망-미르칼라
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_la_mancha_land_mircalla].content
   limit: do 120 znaków
   EN: La Manchaland + Yearning-Mircalla
   PL: La Manchaland + Pragnienie-Mircalla
565. [Wydarzenia i Przepustka [limtochess_synergy_set_n_corp_ego] — tekst] N사 E.G.O
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_n_corp_ego].content
   limit: do 120 znaków
   EN: N Corp. E.G.O
   PL: E.G.O N Corp.
566. [Wydarzenia i Przepustka [limtochess_synergy_set_n_corp_fanatic] — tekst] N사 광신도
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_n_corp_fanatic].content
   limit: do 120 znaków
   EN: N Corp. Fanatic
   PL: Fanatyk N Corp.
567. [Wydarzenia i Przepustka [limtochess_synergy_set_ego_solemn_lament] — tekst] 엄숙한 애도
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_solemn_lament].content
   limit: do 120 znaków
   EN: Solemn Lament
   PL: Uroczysta Żałoba
568. [Wydarzenia i Przepustka [limtochess_synergy_set_ego_hyungtan] — tekst] 흉탄
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_hyungtan].content
   limit: do 120 znaków
   EN: Fell Bullet
   PL: Złowieszcza Kula
569. [Wydarzenia i Przepustka [limtochess_synergy_set_ego_gyeongmyeol_gyeongoe] — tekst] 경멸, 경외
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_gyeongmyeol_gyeongoe].content
   limit: do 120 znaków
   EN: Contempt, Awe
   PL: Pogarda, Bojaźń
570. [Wydarzenia i Przepustka [limtochess_synergy_set_ego_hongyeomsal] — tekst] 홍염살
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_hongyeomsal].content
   limit: do 120 znaków
   EN: Ardor Blossom Star
   PL: Gwiazda Płomiennego Kwiatu
571. [Wydarzenia i Przepustka [limtochess_synergy_set_ego_aedd] — tekst] AEDD
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_aedd].content
   limit: do 120 znaków
   EN: AEDD
   PL: AEDD
572. [Wydarzenia i Przepustka [limtochess_synergy_set_ego_matan] — tekst] 마탄
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_matan].content
   limit: do 120 znaków
   EN: Magic Bullet
   PL: Zaczarowana Kula
573. [Wydarzenia i Przepustka [limtochess_synergy_set_ego_love_and_hate] — tekst] 사랑과 증오의 이름으로
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_love_and_hate].content
   limit: do 120 znaków
   EN: In the Name of Love and Hate
   PL: W Imię Miłości i Nienawiści
574. [Wydarzenia i Przepustka [limtochess_synergy_set_ego_ohyeol_eupru] — tekst] 오혈읍루
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_ohyeol_eupru].content
   limit: do 120 znaków
   EN: Tears of the Tarnished Blood
   PL: Łzy Skażonej Krwi
575. [Wydarzenia i Przepustka [limtochess_synergy_set_ego_samcheon_daesegye] — tekst] 삼천대세계
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_samcheon_daesegye].content
   limit: do 120 znaków
   EN: Great Trichiliocosm
   PL: Trzy tysiące światów
576. [Wydarzenia i Przepustka [limtochess_synergy_set_wuthering_heights] — tekst] 워더링하이츠
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_wuthering_heights].content
   limit: do 120 znaków
   EN: Wuthering Heights
   PL: Wuthering Heights
577. [Wydarzenia i Przepustka [limtochess_synergy_set_t_corp] — tekst] T사
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_t_corp].content
   limit: do 120 znaków
   EN: T Corp.
   PL: T Corp.
578. [Wydarzenia i Przepustka [limtochess_synergy_set_dieci] — tekst] 디에치 협회
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_dieci].content
   limit: do 120 znaków
   EN: Dieci Association
   PL: Stowarzyszenie Dieci
579. [Wydarzenia i Przepustka [limtochess_synergy_set_pequod] — tekst] 피쿼드호
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_pequod].content
   limit: do 120 znaków
   EN: The Pequod
   PL: Pequod
580. [Wydarzenia i Przepustka [limtochess_synergy_set_seven] — tekst] 세븐 협회
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_seven].content
   limit: do 120 znaków
   EN: Seven Association
   PL: Stowarzyszenie Seven
581. [Wydarzenia i Przepustka [limtochess_synergy_set_cinq] — tekst] 섕크 협회
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_cinq].content
   limit: do 120 znaków
   EN: Cinq Association
   PL: Stowarzyszenie Cinq
582. [Wydarzenia i Przepustka [limtochess_synergy_set_zwei] — tekst] 츠바이 협회
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_zwei].content
   limit: do 120 znaków
   EN: Zwei Association
   PL: Stowarzyszenie Zwei
583. [Wydarzenia i Przepustka [limtochess_synergy_set_liu] — tekst] 리우 협회
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_liu].content
   limit: do 120 znaków
   EN: Liu Association
   PL: Stowarzyszenie Liu
584. [Wydarzenia i Przepustka [limtochess_synergy_set_w_corp] — tekst] W사
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_w_corp].content
   limit: do 120 znaków
   EN: W Corp.
   PL: W Corp.
585. [Wydarzenia i Przepustka [limtochess_synergy_set_ego_equipment] — tekst] E.G.O 장비
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_ego_equipment].content
   limit: do 120 znaków
   EN: E.G.O Gear
   PL: Ekwipunek E.G.O
586. [Wydarzenia i Przepustka [limtochess_synergy_set_fixer] — tekst] 해결사
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_fixer].content
   limit: do 120 znaków
   EN: Fixers
   PL: Fikserzy
587. [Wydarzenia i Przepustka [limtochess_synergy_set_backstreet_cook] — tekst] 료.고.파
   źródło: LimtochessUI.json :: dataList[id=limtochess_synergy_set_backstreet_cook].content
   limit: do 120 znaków
   EN: R.B.
   PL: R.P.M.
588. [Wydarzenia i Przepustka [limtochess_sync_change] — tekst] 동기화 {0}단계 → 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_change].content
   (powtórzenie elementu 131 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [Wydarzenia i Przepustka [limtochess_event_cost_up_sinner] — tekst] {0} · {1} · 코스트 {2} → {3}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_cost_up_sinner].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}
   EN: {0} · {1} · ({2} Cost) → {3}
   PL: {0} · {1} · Cost {2} → {3}
590. [Wydarzenia i Przepustka [limtochess_event_swap_one_sinner] — tekst] {0} · {1} · 코스트 {2}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_swap_one_sinner].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0} · {1} · ({2} Cost)
   PL: {0} · {1} · Cost {2}
591. [Wydarzenia i Przepustka [limtochess_sync_target] — tekst] {0} · {1} 동기화 {2}단계 → 동기화 {3}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_target].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}
   EN: - Uptie {0} ID {1} from Uptie {2} to Uptie {3}
   PL: {0} · {1}: synchronizacja {2}. stopnia → {3}. stopnia
592. [Wydarzenia i Przepustka [limtochess_sync_level] — tekst] 동기화 {0}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_level].content
   (powtórzenie elementu 168 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
593. [Wydarzenia i Przepustka [limtochess_sync_of_cap] — tekst] 동기화 {0}/{1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_of_cap].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Uptie {0}/{1}
   PL: Synchronizacja {0}/{1}
594. [Wydarzenia i Przepustka [limtochess_sync_keep] — tekst] · 동기화 {0}단계 유지
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_keep].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: · Remains Uptie {0}
   PL: · synchronizacja zostaje: {0}. stopień
595. [Wydarzenia i Przepustka [limtochess_sync_card_name] — tekst] {0} 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_card_name].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} 동기화 {1}단계
   PL: {0}: synchronizacja {1}. stopnia
596. [Wydarzenia i Przepustka [limtochess_sync_after_replace] — tekst] 교체 후 동기화 {0}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_after_replace].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Uptie {0} after swap
   PL: Po wymianie: synchronizacja {0}. stopnia
597. [Wydarzenia i Przepustka [limtochess_sync_cap_unowned] — tekst] (미보유 동기화 3단계 상한)
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_cap_unowned].content
   limit: do 120 znaków
   EN: (Not Owned. Uptie Capped at Tier 3)
   PL: (Tożsamości spoza konta: synchronizacja maks. 3. stopnia)
598. [Wydarzenia i Przepustka [limtochess_sync_cap_unowned_sub] — tekst] · 미보유 동기화 3단계 상한
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_cap_unowned_sub].content
   limit: do 120 znaków
   EN: · Not Owned. Uptie Capped at Tier 3
   PL: · Tożsamości spoza konta: synchronizacja maks. 3. stopnia
599. [Wydarzenia i Przepustka [limtochess_sync_generic_cost] — tekst] · 범용 {0}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_generic_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: · 범용 {0}개
   PL: · Uniwersalne: {0}
600. [Wydarzenia i Przepustka [limtochess_pack_outcome_fill] — tekst] 편성되지 않음 → 동기화 {0}단계로 영입
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_outcome_fill].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: 편성되지 않음 → 동기화 {0}단계로 영입
   PL: Spoza składu → werbunek z synchronizacją {0}. stopnia
601. [Wydarzenia i Przepustka [limtochess_pack_outcome_replace] — tekst] 동기화 {0}단계 → 동기화 {1}단계 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_outcome_replace].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Replace: Uptie {0} → Uptie {1}
   PL: Synchronizacja {0}. stopnia → wymiana na {1}. stopień
602. [Wydarzenia i Przepustka [limtochess_pack_outcome_syncup] — tekst] 같은 인격 동기화 {0}단계 → 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_outcome_syncup].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: 같은 인격 동기화 {0}단계 → 동기화 {1}단계
   PL: Ta sama Tożsamość: synchronizacja {0}. stopnia → {1}. stopnia
603. [Wydarzenia i Przepustka [limtochess_pack_outcome_fragment_up] — tekst] 조각 +{0} {1}/{2} → 동기화 {3}단계 → 동기화 {4}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_outcome_fragment_up].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}
   EN: 조각 +{0} {1}/{2} → 동기화 {3}단계 → 동기화 {4}단계
   PL: Odłamki +{0} {1}/{2} → synchronizacja {3}. stopnia → {4}. stopnia
604. [Wydarzenia i Przepustka [limtochess_reward_fragment_up] — tekst] 조각 +{0} → 동기화 {1}단계 → 동기화 {2}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_fragment_up].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: 조각 +{0} → 동기화 {1}단계 → 동기화 {2}단계
   PL: Odłamki +{0} → synchronizacja {1}. stopnia → {2}. stopnia
605. [Wydarzenia i Przepustka [limtochess_cost_label] — tekst] 코스트 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_cost_label].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Cost
   PL: Cost {0}
606. [Wydarzenia i Przepustka [limtochess_affiliation_tail] — tekst] · 소속 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_affiliation_tail].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: · {0} Faction
   PL: · Przynależność: {0}
607. [Wydarzenia i Przepustka [limtochess_start_topcost_block_hint] — tekst] · 코스트 {0} 인격은 {1}명까지
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_topcost_block_hint].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: · 코스트 {0} 인격은 {1}명까지
   PL: · Tożsamości o Cost {0}: maks. {1}
608. [Wydarzenia i Przepustka [limtochess_start_topcost_hint] — tekst] · 직접 편성은 코스트 {0} 인격 {1}명까지(자동 편성은 제한 없음)
   źródło: LimtochessUI.json :: dataList[id=limtochess_start_topcost_hint].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: · 직접 편성은 코스트 {0} 인격 {1}명까지(자동 편성은 제한 없음)
   PL: · W ręcznym składzie Tożsamości o Cost {0}: maks. {1} (skład automatyczny bez limitu)
609. [Wydarzenia i Przepustka [limtochess_sync_cap_unowned_tail] — tekst] · 미보유(동기화 {0}단계 상한)
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_cap_unowned_tail].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: · 미보유(동기화 {0}단계 상한)
   PL: · Spoza konta (synchronizacja maks. {0}. stopnia)
610. [Wydarzenia i Przepustka [limtochess_pack_hover_replace] — tekst] 지금 {0} 동기화 {1}단계\n→ 이 카드 동기화 {2}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_hover_replace].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, \n
   EN: 지금 {0} 동기화 {1}단계\n→ 이 카드 동기화 {2}단계
   PL: Teraz: {0}, synchronizacja {1}. stopnia\n→ ta karta: {2}. stopień
611. [Wydarzenia i Przepustka [limtochess_pack_hover_syncup] — tekst] 지금 같은 인격 동기화 {0}단계\n→ 동기화 {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_pack_hover_syncup].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n
   EN: 지금 같은 인격 동기화 {0}단계\n→ 동기화 {1}단계
   PL: Teraz: ta sama Tożsamość, synchronizacja {0}. stopnia\n→ {1}. stopień
612. [Wydarzenia i Przepustka [limtochess_reward_no_target_sync] — tekst] 대상 없음 (※ 모두 동기화 {0}단계 이상이거나 편성에 없는 경우)
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_no_target_sync].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: No eligible units (※ Either all units are at Uptie {0}+, or are not in your current Team)
   PL: Brak celu (※ wszystkie mają synchronizację co najmniej {0}. stopnia lub nie ma ich w składzie)
613. [Wydarzenia i Przepustka [limtochess_reward_face_sync_plus] — tekst] 동기화 +{0}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_face_sync_plus].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Uptie +{0}
   PL: Synchronizacja +{0}
614. [Wydarzenia i Przepustka [limtochess_reward_why_capped] — tekst] 동기화 {0}단계 · 상한
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_why_capped].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Uptie +{0} · Capped
   PL: Synchronizacja {0}. stopnia · limit
615. [Wydarzenia i Przepustka [limtochess_reward_why_generic_cost] — tekst] 동기화 {0}단계 · 범용 {1}개 필요
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_why_generic_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Uptie {0} · Need {1} Universal Sliver
   PL: Synchronizacja {0}. stopnia · wymaga uniwersalnych: {1}
616. [Wydarzenia i Przepustka [limtochess_reward_why_generic_max] — tekst] 동기화 {0}단계 · 범용은 동기화 {1}단계까지
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_why_generic_max].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Uptie {0} · Universal Sliver can upgrade to Uptie {1}
   PL: Synchronizacja {0}. stopnia · uniwersalne tylko do {1}. stopnia
617. [Wydarzenia i Przepustka [limtochess_reward_why_not_target] — tekst] 동기화 {0}단계 · 대상 아님
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_why_not_target].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Uptie {0} · Ineligible
   PL: Synchronizacja {0}. stopnia · nie jest celem
618. [Wydarzenia i Przepustka [limtochess_reward_title_sync_up_small] — tekst] 보유 인격 1명 동기화 ({0}단계까지)
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_title_sync_up_small].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Uptie 1 Identity in Team (Up to Uptie {0})
   PL: 1 posiadana Tożsamość: synchronizacja (do {0}. stopnia)
619. [Wydarzenia i Przepustka [limtochess_reward_face_sync_personality] — tekst] 동기화 {0}단계 인격
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_face_sync_personality].content
   (powtórzenie elementu 161 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
620. [Wydarzenia i Przepustka [limtochess_reward_title_sync_under] — tekst] 동기화 {0}단계 미만 인격 1명
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_title_sync_under].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: 1 Identity under Uptie {0}
   PL: 1 Tożsamość z synchronizacją poniżej {0}. stopnia
621. [Wydarzenia i Przepustka [limtochess_reward_label_sync_up_small] — tekst] 보유 인격 1명 동기화 +{0}단계 ({1}단계까지)
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_label_sync_up_small].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Uptie +{0} for 1 Identity in Team (up to Uptie {1})
   PL: 1 posiadana Tożsamość: synchronizacja +{0} (do {1}. stopnia)
622. [Wydarzenia i Przepustka [limtochess_sync_cap_unowned_short] — tekst] 미보유(동기화 {0}단계 상한)
   źródło: LimtochessUI.json :: dataList[id=limtochess_sync_cap_unowned_short].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Not Owned (Uptie Capped at Tier {0})
   PL: Spoza konta (synchronizacja maks. {0}. stopnia)
623. [Wydarzenia i Przepustka [limtochess_generic_rule_tail] — tekst] 동기화 {0}단계까지 +1
   źródło: LimtochessUI.json :: dataList[id=limtochess_generic_rule_tail].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: 동기화 {0}단계까지 +1
   PL: Do {0}. stopnia synchronizacji: +1
624. [Wydarzenia i Przepustka [limtochess_completion_sync4] — tekst] 동기화 4단계 {0}/{1}명 (1단계 조건 {2}명)
   źródło: LimtochessUI.json :: dataList[id=limtochess_completion_sync4].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: 동기화 4단계 {0}/{1}명 (1단계 조건 {2}명)
   PL: Synchronizacja 4. stopnia: {0}/{1} (warunek etapu 1: {2})
625. [Wydarzenia i Przepustka [limtochess_completion_stage2] — tekst] 2단계 : 전원 동기화 4단계 + 인격마다 4단계 E.G.O {0}개 ({1}/{2}명)
   źródło: LimtochessUI.json :: dataList[id=limtochess_completion_stage2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Stage 2: All IDs at Uptie 4 + {0} Tier 4 E.G.O per ID ({1}/{2})
   PL: Etap 2: wszyscy z synchronizacją 4. stopnia + po {0} E.G.O 4. stopnia na Tożsamość ({1}/{2})
626. [Wydarzenia i Przepustka [limtochess_completion_record] — tekst] 기록 달성 — {0} 인격 {1}명 동기화 4단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_completion_record].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Record achieved: {1} {0} ID(s) at Uptie 4
   PL: Rekord - synchronizacja 4. stopnia: {0} Tożsamości ({1})
627. [Wydarzenia i Przepustka [limtochess_roominfo_name_battle] — tekst] {0} 전투
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_name_battle].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Encounter
   PL: Walka: {0}
628. [Wydarzenia i Przepustka [limtochess_roominfo_name_room] — tekst] {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_name_room].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}
   PL: {0}
629. [Wydarzenia i Przepustka [limtochess_roominfo_name_hidden] — tekst] 밝혀지지 않은 방
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_name_hidden].content
   limit: do 120 znaków
   EN: Room in Gloom
   PL: Nieodkryty pokój
630. [Wydarzenia i Przepustka [limtochess_roominfo_name_visited] — tekst] {0} · 방문한 방
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_name_visited].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} · Already Visited
   PL: {0} · odwiedzony pokój
631. [Wydarzenia i Przepustka [limtochess_roominfo_name_current] — tekst] {0} · 현재 위치
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_name_current].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} · Current Location
   PL: {0} · obecne położenie
632. [Wydarzenia i Przepustka [limtochess_roominfo_pack_count] — tekst] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_pack_count].content
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
633. [Wydarzenia i Przepustka [limtochess_packtip_cost_low] — tekst] COST 0~1
   źródło: LimtochessUI.json :: dataList[id=limtochess_packtip_cost_low].content
   limit: do 120 znaków
   EN: COST 0~1
   PL: COST 0~1
634. [Wydarzenia i Przepustka [limtochess_packtip_chance_line] — tekst] {0}  {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packtip_chance_line].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}  {1}
   PL: {0}  {1}
635. [Wydarzenia i Przepustka [limtochess_packtip_percent] — tekst] {0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_packtip_percent].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}%
   PL: {0}%
636. [Wydarzenia i Przepustka [limtochess_packtip_percent_under_min] — tekst] 0.01% 미만
   źródło: LimtochessUI.json :: dataList[id=limtochess_packtip_percent_under_min].content
   limit: do 120 znaków
   EN: <0.01%
   PL: poniżej 0,01%
637. [Wydarzenia i Przepustka [limtochess_part_focus_header] — tekst] WARNING
   źródło: LimtochessUI.json :: dataList[id=limtochess_part_focus_header].content
   limit: do 120 znaków
   EN: WARNING
   PL: WARNING
638. [Wydarzenia i Przepustka [limtochess_part_focus_6011_pole] — tekst] 전봇대 우선 공격
   źródło: LimtochessUI.json :: dataList[id=limtochess_part_focus_6011_pole].content
   limit: do 120 znaków
   EN: Prioritize Telepole
   PL: Najpierw atakuj słup telegraficzny
639. [Wydarzenia i Przepustka [limtochess_entrance_pass_locked_title] — tekst] 미개방
   źródło: LimtochessUI.json :: dataList[id=limtochess_entrance_pass_locked_title].content
   limit: do 120 znaków
   EN: Locked
   PL: Zamknięte
640. [Wydarzenia i Przepustka [limtochess_final_title_cleared] — tekst] 구축 성공
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_title_cleared].content
   limit: do 120 znaków
   EN: SCHEMA SUCCESS
   PL: Budowa udana
641. [Wydarzenia i Przepustka [limtochess_final_title_defeated] — tekst] 구축 실패
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_title_defeated].content
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
642. [Wydarzenia i Przepustka [limtochess_final_title_abandoned] — tekst] 구축 포기
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_title_abandoned].content
   limit: do 120 znaków
   EN: Craft Forfeited
   PL: Budowa porzucona
643. [Wydarzenia i Przepustka [limtochess_final_mode_auto] — tekst] 자동 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_mode_auto].content
   limit: do 120 znaków
   EN: Randomized Team
   PL: Skład automatyczny
644. [Wydarzenia i Przepustka [limtochess_final_mode_manual] — tekst] 수동 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_mode_manual].content
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [Wydarzenia i Przepustka [limtochess_final_summary_line] — tekst] {0} · 도상 진행도 {1}/{2} · 편성 인격 {3}명 · 인격 레벨 {4}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_summary_line].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}
   EN: {0} · Schema Progress {1}/{2} · {3} Team Identities · Identity Level {4}
   PL: {0} · postęp schematu {1}/{2} · Tożsamości w składzie: {3} · poziom Tożsamości {4}
646. [Wydarzenia i Przepustka [limtochess_final_auto_bonus] — tekst] ※ 자동 편성 보너스 : 도상구축 패스 경험치 +40%
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_auto_bonus].content
   limit: do 120 znaków
   EN: ※ Randomized Team Bonus: Schemacraft Pass EXP +40%
   PL: ※ Premia za skład automatyczny: PD Przepustki Budowy schematu +40%
647. [Wydarzenia i Przepustka [limtochess_final_measure_line] — tekst] 총 소요 시간 : {0} · 주사위 굴림 횟수 : {1}회
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_measure_line].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Total Time Taken: {0} · Total Reroll Attempts: x{1}
   PL: Łączny czas: {0} · rzuty kośćmi: {1}
648. [Wydarzenia i Przepustka [limtochess_duration_hours] — tekst] {0}시간 {1}분
   źródło: LimtochessUI.json :: dataList[id=limtochess_duration_hours].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} hrs, {1} mins
   PL: {0} godz. {1} min
649. [Wydarzenia i Przepustka [limtochess_duration_minutes] — tekst] {0}분 {1}초
   źródło: LimtochessUI.json :: dataList[id=limtochess_duration_minutes].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} mins, {1} seconds
   PL: {0} min {1} s
650. [Wydarzenia i Przepustka [limtochess_final_defeat_where] — tekst] 패배 스테이지 - {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_defeat_where].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Failed Stage - {0}
   PL: Etap porażki - {0}
651. [Wydarzenia i Przepustka [limtochess_final_completion_none] — tekst] 최종 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_completion_none].content
   limit: do 120 znaków
   EN: Final Team
   PL: Skład końcowy
652. [Wydarzenia i Przepustka [limtochess_final_not_in_roster] — tekst] 편성 제외
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_not_in_roster].content
   limit: do 120 znaków
   EN: Removed from Team
   PL: Poza składem
653. [Wydarzenia i Przepustka [limtochess_final_damage_head] — tekst] 피해 기록 [일반 전투 {0}회, 정예 전투 {1}회, 보스 전투 {2}회 합계]
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_damage_head].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Damage Record: sum of [ {0} Regular Encounter(s), {1} Elite Encounter(s), {2} Boss Encounter(s) ]
   PL: Zapis obrażeń [łącznie: zwykłe walki {0}, walki elitarne {1}, walki z bossami {2}]
654. [Wydarzenia i Przepustka [limtochess_final_damage_row] — tekst] 가한 피해 {0}({1}%) · 받은 피해 {2} · 처치 {3} · 출전 {4}회
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_damage_row].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}
   EN: Dmg Dealt {0} ({1}%) · Dmg Taken {2} · Kills {3} · Deployed {0} times
   PL: Zadane {0} ({1}%) · otrzymane {2} · pokonani {3} · wystawienia {4}
655. [Wydarzenia i Przepustka [limtochess_final_damage_row_deaths] — tekst] · 사망 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_damage_row_deaths].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: · Defeated {0}
   PL: · śmierci {0}
656. [Wydarzenia i Przepustka [limtochess_final_damage_total] — tekst] 합계 — 가한 피해 {0} · 받은 피해 {1} · 처치 {2}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_damage_total].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Sum - Dmg Dealt {0} · Dmg Taken {1} · Kills {2}
   PL: Razem - zadane {0} · otrzymane {1} · pokonani {2}
657. [Wydarzenia i Przepustka [limtochess_final_battle_log_head] — tekst] 전투 기록
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_battle_log_head].content
   limit: do 120 znaków
   EN: Battle Stats
   PL: Zapis walk
658. [Wydarzenia i Przepustka [limtochess_final_battle_log_line] — tekst] {0} — {1} ({2}턴 진행) · 소요 시간 : {3} · 사망한 인격 수 : {4}명
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_battle_log_line].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, {4}
   EN: {0} — {1} ({2} Turns elapsed) · Elapsed Time: {3} · Defeated Allies: {4}
   PL: {0} - {1} (tur: {2}) · czas: {3} · poległe Tożsamości: {4}
659. [Wydarzenia i Przepustka [limtochess_battle_result_win] — tekst] 승리
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_result_win].content
   limit: do 120 znaków
   EN: Victory
   PL: Zwycięstwo
660. [Wydarzenia i Przepustka [limtochess_room_title] — tekst] 제 {0}도상 {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Schema {0} {1}
   PL: Schemat {0}: {1}
661. [Wydarzenia i Przepustka [limtochess_room_label_final_boss] — tekst] 최종 보스 전투
   źródło: LimtochessUI.json :: dataList[id=limtochess_room_label_final_boss].content
   limit: do 120 znaków
   EN: Final Boss Encounter
   PL: Walka z ostatnim bossem
662. [Wydarzenia i Przepustka [limtochess_report_subline] — tekst] {0} · {1}턴
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_subline].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} · {1} Turn(s)
   PL: {0} · tura {1}
663. [Wydarzenia i Przepustka [limtochess_report_round] — tekst] {0}턴
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_round].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Turn(s)
   PL: Tura {0}
664. [Wydarzenia i Przepustka [limtochess_report_retry_left] — tekst] 재전투 (남은 횟수 {0})
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_retry_left].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Retry Battle (Remaining: {0})
   PL: Ponowna walka (pozostało prób: {0})
665. [Wydarzenia i Przepustka [limtochess_report_continue] — tekst] 계속
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_continue].content
   limit: do 120 znaków
   EN: Continue
   PL: Dalej
666. [Wydarzenia i Przepustka [limtochess_event_hardship_stacked] — tekst] 받은 고난 {0}개 — {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_hardship_stacked].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Obstacles Received {0} — 1
   PL: Przyjęte trudy: {0} - {1}
667. [Wydarzenia i Przepustka [limtochess_event_boss_current] — tekst] 현재 최종 보스 : {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_current].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Current Final Boss: {0}
   PL: Obecny ostatni boss: {0}
668. [Wydarzenia i Przepustka [limtochess_event_pick_guide] — tekst] 추가되는 고난은 이후 모든 전투의 적에게 누적되어 적용됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_guide].content
   limit: do 120 znaków
   EN: Added Obstacles will stack and apply to enemies in all subsequent battles.
   PL: Dodane trudy kumulują się na wrogach we wszystkich kolejnych walkach.
669. [Wydarzenia i Przepustka [limtochess_event_card_selected] — tekst] 선택됨
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_card_selected].content
   limit: do 120 znaków
   EN: Selected
   PL: Wybrano
670. [Wydarzenia i Przepustka [limtochess_event_card_select] — tekst] 선택
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_card_select].content
   (powtórzenie elementu 311 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
671. [Wydarzenia i Przepustka [limtochess_event_choice_confirm] — tekst] 확인
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_choice_confirm].content
   (powtórzenie elementu 171 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
672. [Wydarzenia i Przepustka [limtochess_event_keyword_picked] — tekst] 선택한 키워드 : {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_keyword_picked].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Selected Keyword: {0}
   PL: Wybrane słowo kluczowe: {0}
673. [Wydarzenia i Przepustka [limtochess_event_roster_note] — tekst] 편성 {0}/{1}명 — 영입하면 편성된 인격 1명과 교체됩니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_roster_note].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Team: {0}/{1} — Recruiting will replace 1 Identity in the  team
   PL: Skład {0}/{1} - werbunek zastępuje 1 Tożsamość ze składu
674. [Wydarzenia i Przepustka [limtochess_event_none] — tekst] 진행할 수 있는 이벤트가 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_none].content
   limit: do 120 znaków
   EN: No available Events.
   PL: Brak dostępnych wydarzeń.
675. [Wydarzenia i Przepustka [limtochess_event_back_to_map] — tekst] 맵으로 돌아가기
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_back_to_map].content
   limit: do 120 znaków
   EN: Return to Schema Map
   PL: Wróć na mapę
676. [Wydarzenia i Przepustka [limtochess_event_empty_slot] — tekst] 비어 있는 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_empty_slot].content
   limit: do 120 znaków
   EN: Empty Team Slot
   PL: Pusty skład
677. [Wydarzenia i Przepustka [limtochess_event_unknown_personality] — tekst] 알 수 없는 인격
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_unknown_personality].content
   limit: do 120 znaków
   EN: Unknown Identity
   PL: Nieznana Tożsamość
678. [Wydarzenia i Przepustka [limtochess_event_unknown_ego] — tekst] 알 수 없는 E.G.O
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_unknown_ego].content
   limit: do 120 znaków
   EN: Unknown E.G.O
   PL: Nieznane E.G.O
679. [Wydarzenia i Przepustka [limtochess_notice_battle_quit] — tekst] 전투를 중단했습니다. 전투 진입 직전 상태로 되돌아갑니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_battle_quit].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Battle canceled.\nReturning to the state just before the battle.
   PL: Walka przerwana. Następuje powrót do stanu sprzed wejścia do walki.
680. [Wydarzenia i Przepustka [limtochess_notice_server_wait] — tekst] 서버 정보를 불러오는 중입니다. 잠시 후 다시 시도해 주세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_server_wait].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Loading server data.\nPlease try again in a moment.
   PL: Trwa pobieranie danych z serwera. Spróbuj ponownie za chwilę.
681. [Wydarzenia i Przepustka [limtochess_notice_deck_unavailable] — tekst] 지금은 사용할 수 없는 편성입니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_deck_unavailable].content
   limit: do 120 znaków
   EN: This formation is currently unavailable.
   PL: Tego składu nie można teraz użyć.
682. [Wydarzenia i Przepustka [limtochess_notice_rolls_used_up] — tekst] 편성 새로고침 횟수를 전부 소모했습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_rolls_used_up].content
   limit: do 120 znaków
   EN: No more Team Reshuffles.
   PL: Wykorzystano wszystkie odświeżenia składu.
683. [Wydarzenia i Przepustka [limtochess_notice_auto_rolls_used_up] — tekst] 자동 편성 새로고침 횟수를 전부 소모했습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_auto_rolls_used_up].content
   limit: do 120 znaków
   EN: No more Randomized Team Reshuffles.
   PL: Wykorzystano wszystkie odświeżenia składu automatycznego.
684. [Wydarzenia i Przepustka [limtochess_notice_pick_one] — tekst] 인격을 1명 이상 선택해 주세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_pick_one].content
   limit: do 120 znaków
   EN: Select at least 1 Identity.
   PL: Wybierz co najmniej 1 Tożsamość.
685. [Wydarzenia i Przepustka [limtochess_notice_roll_first] — tekst] 먼저 편성 새로고침을 진행해 주세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_roll_first].content
   limit: do 120 znaków
   EN: Please Reshuffle first.
   PL: Najpierw odśwież skład.
686. [Wydarzenia i Przepustka [limtochess_notice_cost_over] — tekst] 코스트가 부족합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_cost_over].content
   limit: do 120 znaków
   EN: Insufficient Cost.
   PL: Za mało Cost.
687. [Wydarzenia i Przepustka [limtochess_notice_max_picks] — tekst] 최대 {0}명까지 편성할 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_max_picks].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: You can add up to {0} Identities to the team.
   PL: Do składu można dodać maksymalnie Tożsamości: {0}.
688. [Wydarzenia i Przepustka [limtochess_notice_run_in_progress] — tekst] 진행 중인 데이터가 확인되었습니다. 이어하기로 진행해 주세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_run_in_progress].content
   limit: do 120 znaków
   EN: A run is already in progress. Select "Continue" to resume.
   PL: Znaleziono trwającą rozgrywkę. Użyj opcji Kontynuuj.
689. [Wydarzenia i Przepustka [limtochess_notice_already_picked] — tekst] 이미 선택한 대상입니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_already_picked].content
   limit: do 120 znaków
   EN: Already selected.
   PL: Ten cel jest już wybrany.
690. [Wydarzenia i Przepustka [limtochess_notice_no_target] — tekst] 선택할 수 있는 대상이 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_no_target].content
   limit: do 120 znaków
   EN: No eligible targets.
   PL: Brak celów do wyboru.
691. [Wydarzenia i Przepustka [limtochess_confirm_ego_swap_desc] — tekst] {0}의 E.G.O를 교체하시겠습니까?
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Replace {0}'s E.G.O?
   PL: Wymienić E.G.O: {0}?
692. [Wydarzenia i Przepustka [limtochess_notice_reroll_charged] — tekst] 새로고침 기회가 {0}회 충전되었습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_reroll_charged].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Reshuffle(s) charged.
   PL: Doładowano odświeżenia: {0}.
693. [Wydarzenia i Przepustka [limtochess_notice_reroll_short] — tekst] 새로고침 기회가 부족합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_reroll_short].content
   limit: do 120 znaków
   EN: Out of Reshuffles.
   PL: Za mało odświeżeń.
694. [Wydarzenia i Przepustka [limtochess_notice_identity_joined] — tekst] 인격을 편성했습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_identity_joined].content
   limit: do 120 znaków
   EN: Identity recruited.
   PL: Tożsamość dodana do składu.
695. [Wydarzenia i Przepustka [limtochess_notice_identity_replaced] — tekst] 인격을 교체했습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_identity_replaced].content
   limit: do 120 znaków
   EN: Identity replaced.
   PL: Tożsamość wymieniona.
696. [Wydarzenia i Przepustka [limtochess_notice_sync_up] — tekst] {0} 인격의 동기화 단계가 {1}단계에서 {2}단계로 상승했습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_sync_up].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: {0} Identity Uptied: Uptie {1} → {2}
   PL: Synchronizacja Tożsamości {0} wzrosła z {1}. do {2}. stopnia.
697. [Wydarzenia i Przepustka [limtochess_notice_level_catch_up] — tekst] 인격 레벨이 {0} → {1} 상승했습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_level_catch_up].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Identity Lvl. Gained: {0} → {1}
   PL: Poziom Tożsamości wzrósł: {0} → {1}.
698. [Wydarzenia i Przepustka [limtochess_formation_cost] — tekst] {0} Cost
   źródło: LimtochessUI.json :: dataList[id=limtochess_formation_cost].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Cost
   PL: {0} Cost
699. [Wydarzenia i Przepustka [limtochess_notice_server_error] — tekst] 서버 오류가 발생했습니다. 잠시 후 다시 시도해 주세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_server_error].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A server error has occurred.\nPlease try again in a moment.
   PL: Wystąpił błąd serwera. Spróbuj ponownie za chwilę.
700. [Wydarzenia i Przepustka [limtochess_notice_battle_enter_failed] — tekst] 전투에 진입하지 못했습니다. 잠시 후 다시 시도해 주세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_battle_enter_failed].content
   limit: do 120 znaków
   EN: Unable to enter battle. Please try again in a moment.
   PL: Nie udało się rozpocząć walki. Spróbuj ponownie za chwilę.

## Wydarzenia i Przepustka: LimtochessUI (część 2/2)
- plik gry: `LimtochessUI.json`

701. [Wydarzenia i Przepustka [limtochess_roster_replace_title] — tekst] 편성 인원 초과 - 제외할 인격 {0}명을 선택하세요
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Team limit exceeded - Select {0} Identities to remove
   PL: Przekroczony limit składu - wybierz Tożsamości do usunięcia: {0}
702. [Wydarzenia i Przepustka [limtochess_roster_replace_desc] — tekst] 이번 도상의 편성 상한은 {0}명이며, 영입하면 편성 인격이 총 {1}명이 됩니다.\n제외된 인격은 장착한 E.G.O를 잃고, 동기화 단계에 따라 그 인격의 조각 일부가 보관됩니다. 다시 영입하면 보관된 조각이 적용됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_desc].content
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n
   EN: This Schema allows up to {0} Identities on your team. Recruiting will bring your team to {1} Identities.\nRemoved Identities lose their equipped E.G.O. Some of their Slivers are saved based on their Uptie Tier. The saved Slivers will be applied if you recruit them again.
   PL: Limit składu w tym schemacie to {0}, a po werbunku skład liczyłby {1}.\nUsunięta Tożsamość traci założone E.G.O, a część jej odłamków, zależnie od stopnia synchronizacji, zostaje zachowana. Po ponownym werbunku zachowane odłamki zostaną użyte.
703. [Wydarzenia i Przepustka [limtochess_roster_replace_confirm] — tekst] 제외하고 받기
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_confirm].content
   limit: do 120 znaków
   EN: Remove and Claim
   PL: Usuń i weź
704. [Wydarzenia i Przepustka [limtochess_roster_replace_count] — tekst] 선택 {0}/{1}명
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Selected {0}/{1}
   PL: Wybrano {0}/{1}
705. [Wydarzenia i Przepustka [limtochess_roster_replace_head] — tekst] 편성 인원 초과
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_head].content
   limit: do 120 znaków
   EN: Team Limit Exceeded
   PL: Przekroczony limit składu
706. [Wydarzenia i Przepustka [limtochess_roster_replace_sub] — tekst] 제외할 인격을 {0}명 선택하세요
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_sub].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Select {0} Identity(ies) to remove
   PL: Wybierz Tożsamości do usunięcia: {0}
707. [Wydarzenia i Przepustka [limtochess_roster_replace_card_power] — tekst] 구축력 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_card_power].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Craftpower {0}
   PL: Siła budowy {0}
708. [Wydarzenia i Przepustka [limtochess_roster_replace_card_refund] — tekst] 제외할 경우, 조각 {0}개 보관
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_card_refund].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Slivers saved if removed: {0}
   PL: Po usunięciu zachowasz odłamki: {0}
709. [Wydarzenia i Przepustka [limtochess_roster_replace_exclude] — tekst] 제외하기
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_exclude].content
   limit: do 120 znaków
   EN: Remove
   PL: Usuń
710. [Wydarzenia i Przepustka [limtochess_roster_replace_cancel] — tekst] 취소
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_cancel].content
   limit: do 120 znaków
   EN: Cancel
   PL: Anuluj
711. [Wydarzenia i Przepustka [limtochess_roster_replace_limit] — tekst] 대체는 {0}명까지 — 고른 수감자를 눌러 빼고 고르세요
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_limit].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: You can replace up to {0} Identities. Tap a selected Sinner to deselect them before choosing another
   PL: Zastąpić można maks. {0} - kliknij wybranego Grzesznika, by go cofnąć, i wybierz innego
712. [Wydarzenia i Przepustka [limtochess_formation_all_join] — tekst] 모든 인격이 전투에 참전해야 진행할 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_formation_all_join].content
   limit: do 120 znaków
   EN: All Identities must participate.
   PL: Aby kontynuować, wszystkie Tożsamości muszą wziąć udział w walce.
713. [Wydarzenia i Przepustka [limtochess_weekly_reset_end_title] — tekst] 구축 종료
   źródło: LimtochessUI.json :: dataList[id=limtochess_weekly_reset_end_title].content
   limit: do 120 znaków
   EN: Run Ended
   PL: Koniec budowy
714. [Wydarzenia i Przepustka [limtochess_weekly_reset_end_desc] — tekst] 주간 초기화로 진행 중이던 구축이 종료되었습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_weekly_reset_end_desc].content
   limit: do 120 znaków
   EN: The weekly reset has ended your current Schemacraft run.
   PL: Trwającą budowę zakończył cotygodniowy reset.
715. [Wydarzenia i Przepustka [limtochess_final_claim_reward] — tekst] 보상받기
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_claim_reward].content
   limit: do 120 znaków
   EN: Claim Rewards
   PL: Odbierz nagrodę
716. [Wydarzenia i Przepustka [limtochess_final_exit] — tekst] 나가기
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_exit].content
   limit: do 120 znaków
   EN: Exit
   PL: Wyjdź
717. [Wydarzenia i Przepustka [limtochess_report_duel_win] — tekst] 아군 합 승리 수
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_duel_win].content
   limit: do 120 znaków
   EN: Ally Clash Wins
   PL: Wygrane starcia sojuszników
718. [Wydarzenia i Przepustka [limtochess_report_mp_avg] — tekst] 아군 정신력 평균
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_mp_avg].content
   limit: do 120 znaków
   EN: SP Average (allies)
   PL: Średnia Poczytalność sojuszników
719. [Wydarzenia i Przepustka [limtochess_report_table_title] — tekst] 전투 기록
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_table_title].content
   (powtórzenie elementu 657 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
720. [Wydarzenia i Przepustka [limtochess_report_dealt] — tekst] 가한 피해
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_dealt].content
   limit: do 120 znaków
   EN: Dmg Dealt
   PL: Zadane obrażenia
721. [Wydarzenia i Przepustka [limtochess_report_taken] — tekst] 받은 피해
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_taken].content
   limit: do 120 znaków
   EN: Dmg Taken
   PL: Otrzymane obrażenia
722. [Wydarzenia i Przepustka [limtochess_report_ego_damage] — tekst] E.G.O 피해
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_ego_damage].content
   limit: do 120 znaków
   EN: E.G.O Dmg dealt
   PL: Obrażenia E.G.O
723. [Wydarzenia i Przepustka [limtochess_report_kill] — tekst] 처치
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_kill].content
   limit: do 120 znaków
   EN: Kills
   PL: Pokonani
724. [Wydarzenia i Przepustka [limtochess_report_duel] — tekst] 합 승리
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_duel].content
   limit: do 120 znaków
   EN: Clashes Won
   PL: Wygrane starcia
725. [Wydarzenia i Przepustka [limtochess_report_dealt_count] — tekst] 가한 피해(횟수)
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_dealt_count].content
   limit: do 120 znaków
   EN: Dmg Dealt (Hits)
   PL: Zadane obrażenia (liczba)
726. [Wydarzenia i Przepustka [limtochess_report_taken_count] — tekst] 받은 피해(횟수)
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_taken_count].content
   limit: do 120 znaków
   EN: Dmg Taken (Hits)
   PL: Otrzymane obrażenia (liczba)
727. [Wydarzenia i Przepustka [limtochess_report_damage_count] — tekst] {0} ({1})
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_damage_count].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} ({1})
   PL: {0} ({1})
728. [Wydarzenia i Przepustka [limtochess_report_duel_rate] — tekst] 합 승률
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_duel_rate].content
   limit: do 120 znaków
   EN: Clashes Won (%)
   PL: Skuteczność w starciach
729. [Wydarzenia i Przepustka [limtochess_report_one_sided] — tekst] 일방 공격 비율
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_one_sided].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unopp.\nAtk. Rate
   PL: Udział ataków jednostronnych
730. [Wydarzenia i Przepustka [limtochess_report_weak_resist] — tekst] <color=#FF6B5E>약점</color>·<color=#6FB2FF>내성</color> 적중
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_weak_resist].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#FF6B5E>, </color>, <color=#6FB2FF>, \n
   EN: <color=#FF6B5E>Weak</color>/<color=#6FB2FF>Resist.</color>\nExploited
   PL: Trafienia w <color=#FF6B5E>słabość</color> · <color=#6FB2FF>odporność</color>
731. [Wydarzenia i Przepustka [limtochess_report_dot] — tekst] 지속 피해
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_dot].content
   limit: do 120 znaków
   EN: Damage over time
   PL: Obrażenia Ciągłe
732. [Wydarzenia i Przepustka [limtochess_report_tab_attack] — tekst] 공격
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_tab_attack].content
   limit: do 120 znaków
   EN: Inflicted
   PL: Atak
733. [Wydarzenia i Przepustka [limtochess_report_tab_hit] — tekst] 피격
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_tab_hit].content
   limit: do 120 znaków
   EN: Taken
   PL: Otrzymane ciosy
734. [Wydarzenia i Przepustka [limtochess_report_total_ally] — tekst] 아군 전체
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_total_ally].content
   limit: do 120 znaków
   EN: Ally Total
   PL: Wszyscy sojusznicy
735. [Wydarzenia i Przepustka [limtochess_report_total_enemy] — tekst] 적 전체
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_total_enemy].content
   limit: do 120 znaków
   EN: Enemy Total
   PL: Wszyscy wrogowie
736. [Wydarzenia i Przepustka [limtochess_sweeper_banner_start_time] — tekst] 새벽 3시 13분
   źródło: LimtochessUI.json :: dataList[id=limtochess_sweeper_banner_start_time].content
   limit: do 120 znaków
   EN: 3:13 AM
   PL: 3:13 nad ranem
737. [Wydarzenia i Przepustka [limtochess_sweeper_banner_elapsed] — tekst] {0}분 경과
   źródło: LimtochessUI.json :: dataList[id=limtochess_sweeper_banner_elapsed].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} min elapsed
   PL: Minęło {0} min
738. [Wydarzenia i Przepustka [limtochess_sweeper_banner_night_start] — tekst] 뒷골목의 밤이 시작됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_sweeper_banner_night_start].content
   limit: do 120 znaków
   EN: The Night in the Backstreets begins.
   PL: Zaczyna się Noc w Zaułkach.
739. [Wydarzenia i Przepustka [limtochess_sweeper_banner_rush] — tekst] 더 많은 청소부가 몰려옵니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_sweeper_banner_rush].content
   limit: do 120 znaków
   EN: More Sweepers are approaching.
   PL: Nadciąga więcej Zamiataczy.
740. [Wydarzenia i Przepustka [limtochess_sweeper_banner_night_end] — tekst] 뒷골목의 밤이 끝나갑니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_sweeper_banner_night_end].content
   limit: do 120 znaków
   EN: The Night in the Backstreets is coming to an end.
   PL: Noc w Zaułkach dobiega końca.
741. [Wydarzenia i Przepustka [limtochess_battle_hardship_label] — tekst] 고난
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_hardship_label].content
   limit: do 120 znaków
   EN: Obstacle
   PL: Trudy
742. [Wydarzenia i Przepustka [limtochess_final_result_title] — tekst] 최종 전투 결과
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_result_title].content
   limit: do 120 znaków
   EN: Final Battle Results
   PL: Wynik ostatniej walki
743. [Wydarzenia i Przepustka [limtochess_final_pass_exp] — tekst] 도상구축 패스 경험치 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_pass_exp].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Schemacraft Pass EXP +{0}
   PL: PD Przepustki Budowy schematu +{0}
744. [Wydarzenia i Przepustka [limtochess_final_segment_progress] — tekst] 도상 진행도
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_segment_progress].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Schema\nProgress
   PL: Postęp schematu
745. [Wydarzenia i Przepustka [limtochess_final_battle_progress] — tekst] 전투 진행 횟수
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_battle_progress].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Encounters\nFought
   PL: Liczba walk
746. [Wydarzenia i Przepustka [limtochess_final_participants] — tekst] 참여 인격
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_participants].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Participating\nIdentities
   PL: Tożsamości w wyprawie
747. [Wydarzenia i Przepustka [limtochess_final_identity_level] — tekst] 인격 레벨
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_identity_level].content
   limit: do 120 znaków
   EN: Identity Lvl.
   PL: Poziom Tożsamości
748. [Wydarzenia i Przepustka [limtochess_final_level_value] — tekst] LV {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_level_value].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: LV {0}
   PL: LV {0}
749. [Wydarzenia i Przepustka [limtochess_final_damage_title] — tekst] 피해 기록
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_damage_title].content
   limit: do 120 znaków
   EN: Damage Record
   PL: Zapis obrażeń
750. [Wydarzenia i Przepustka [limtochess_final_battle_detail_bracket] — tekst] [ 일반 전투 {0}회, 정예 전투 {1}회, 보스 전투 {2}회 ]
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_battle_detail_bracket].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: [ {0} Regular Encounter(s), {1} Elite Encounter(s), {2} Boss Encounter(s) ]
   PL: [ Zwykłe walki {0}, walki elitarne {1}, walki z bossami {2} ]
751. [Wydarzenia i Przepustka [limtochess_final_clash_value] — tekst] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_clash_value].content
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [Wydarzenia i Przepustka [limtochess_final_reward_title] — tekst] 보상 기록
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_reward_title].content
   limit: do 120 znaków
   EN: Reward Record
   PL: Zapis nagród
753. [Wydarzenia i Przepustka [limtochess_final_pack_picked] — tekst] 선택
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_pack_picked].content
   limit: do 120 znaków
   EN: Picked
   PL: Wybierz
754. [Wydarzenia i Przepustka [limtochess_final_reroll_used] — tekst] 새로고침 기회 사용 횟수
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_reroll_used].content
   limit: do 120 znaków
   EN: Reshuffles Used
   PL: Wykorzystane odświeżenia
755. [Wydarzenia i Przepustka [limtochess_final_generic_shards] — tekst] 범용 조각 개수
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_generic_shards].content
   limit: do 120 znaków
   EN: Universal Shards
   PL: Uniwersalne odłamki
756. [Wydarzenia i Przepustka [limtochess_final_acquired_identity] — tekst] 획득한 인격 개수
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_acquired_identity].content
   limit: do 120 znaków
   EN: Identities Recruited
   PL: Zdobyte Tożsamości
757. [Wydarzenia i Przepustka [limtochess_final_acquired_ego] — tekst] 획득한 E.G.O 개수
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_acquired_ego].content
   limit: do 120 znaków
   EN: E.G.O Acquired
   PL: Zdobyte E.G.O
758. [Wydarzenia i Przepustka [limtochess_final_history_title] — tekst] 히스토리
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_history_title].content
   limit: do 120 znaków
   EN: History
   PL: Historia
759. [Wydarzenia i Przepustka [limtochess_final_history_change] — tekst] {0} → {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_history_change].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} → {1}
   PL: {0} → {1}
760. [Wydarzenia i Przepustka [limtochess_final_history_ego] — tekst] [{0}] {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_final_history_ego].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: [{0}] {1}
   PL: [{0}] {1}
761. [Wydarzenia i Przepustka [limtochess_battle_buildpower_label] — tekst] 구축력
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_buildpower_label].content
   limit: do 120 znaków
   EN: Craftpower
   PL: Siła budowy
762. [Wydarzenia i Przepustka [limtochess_battle_distortion_row] — tekst] 도상 왜곡
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_distortion_row].content
   (powtórzenie elementu 234 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
763. [Wydarzenia i Przepustka [limtochess_roominfo_line] — tekst] • {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_line].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: • {0}
   PL: - {0}
764. [Wydarzenia i Przepustka [limtochess_roominfo_effect_hardship] — tekst] {0} 또는 {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_hardship].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} OR {1}
   PL: {0} lub {1}
765. [Wydarzenia i Przepustka [limtochess_roominfo_section_packs] — tekst] 등장 팩 목록
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_section_packs].content
   limit: do 120 znaków
   EN: Available Packs
   PL: Możliwe pakiety
766. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_reroll_segment] — tekst] 새로고침 기회
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_reroll_segment].content
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
767. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_sync_pick] — tekst] 동기화 상승 선택
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_sync_pick].content
   limit: do 120 znaków
   EN: Choose Identity to Uptie
   PL: Wzrost synchronizacji (wybór)
768. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_sync_random] — tekst] 무작위 동기화 상승
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_sync_random].content
   limit: do 120 znaków
   EN: Uptie Random Identity
   PL: Wzrost synchronizacji (losowy)
769. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_recruit_pick] — tekst] 인격 영입
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_recruit_pick].content
   limit: do 120 znaków
   EN: Recruit Identity
   PL: Werbunek Tożsamości
770. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_pack_random] — tekst] 무작위 팩 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_pack_random].content
   (powtórzenie elementu 461 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
771. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_pack_keyword] — tekst] 키워드 팩 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_pack_keyword].content
   limit: do 120 znaków
   EN: Obtain Keyword Pack
   PL: Pakiet słowa kluczowego
772. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_ego_pick] — tekst] E.G.O 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_ego_pick].content
   limit: do 120 znaków
   EN: Equip E.G.O
   PL: Założenie E.G.O
773. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_ego_keyword] — tekst] 키워드 E.G.O 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_ego_keyword].content
   limit: do 120 znaków
   EN: Equip Keyword E.G.O
   PL: Założenie E.G.O słowa kluczowego
774. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_reroll_to_generic] — tekst] 범용 조각 환산
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_reroll_to_generic].content
   limit: do 120 znaków
   EN: Convert to Universal Slivers
   PL: Zamiana na uniwersalne odłamki
775. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_swap_affiliation_random] — tekst] 같은 소속 무작위 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_swap_affiliation_random].content
   limit: do 120 znaków
   EN: Random Same-faction Swap
   PL: Losowa wymiana w ramach przynależności
776. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_swap_affiliation_pick] — tekst] 같은 소속 선택 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_swap_affiliation_pick].content
   limit: do 120 znaków
   EN: Choose Same-faction Swap
   PL: Wybrana wymiana w ramach przynależności
777. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_swap_pick] — tekst] 인격 교체 영입
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_swap_pick].content
   limit: do 120 znaków
   EN: Recruit and Replace Identity
   PL: Werbunek przez wymianę
778. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_swap_all] — tekst] 편성 전원 변경
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_swap_all].content
   limit: do 120 znaków
   EN: Change Entire Team
   PL: Zmiana całego składu
779. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_swap_one] — tekst] 인격 1명 변경
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_swap_one].content
   limit: do 120 znaków
   EN: Change 1 Identity
   PL: Zmiana 1 Tożsamości
780. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_pack_grade_open] — tekst] 등급 팩 개봉
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_pack_grade_open].content
   limit: do 120 znaków
   EN: Open Grade Pack
   PL: Otwarcie pakietu z rangą
781. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_swap_cost_up_pick] — tekst] 코스트 +1 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_swap_cost_up_pick].content
   limit: do 120 znaków
   EN: Cost +1 Swap
   PL: Wymiana na Cost +1
782. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_swap_one_pick] — tekst] 고른 인격 1명 변경
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_swap_one_pick].content
   limit: do 120 znaków
   EN: Change 1 Selected Identity
   PL: Zmiana 1 wybranej Tożsamości
783. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_final_boss] — tekst] 최종 보스 변경
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_final_boss].content
   limit: do 120 znaków
   EN: Change Final Boss
   PL: Zmiana ostatniego bossa
784. [Wydarzenia i Przepustka [limtochess_roominfo_effect_name_stage_unlock] — tekst] 보스 선택지 해금
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_stage_unlock].content
   limit: do 120 znaków
   EN: Unlock Boss Option
   PL: Odblokowanie wyboru bossa
785. [Wydarzenia i Przepustka [limtochess_packtip_deck_match] — tekst] 현재 편성 중인 {1} 인격 {0}명
   źródło: LimtochessUI.json :: dataList[id=limtochess_packtip_deck_match].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {1}, {0}
   EN: {0} {1} Identities in Team
   PL: Tożsamości {1} w obecnym składzie: {0}
786. [Wydarzenia i Przepustka [limtochess_packtip_guarantee_head] — tekst] {1} 카드 최소 {0}장 확정
   źródło: LimtochessUI.json :: dataList[id=limtochess_packtip_guarantee_head].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {1}, {0}
   EN: {0} Guaranteed {1} Card(s)
   PL: Gwarantowane karty {1}: min. {0}
787. [Wydarzenia i Przepustka [limtochess_packtip_chance_head] — tekst] 확률
   źródło: LimtochessUI.json :: dataList[id=limtochess_packtip_chance_head].content
   limit: do 120 znaków
   EN: Odds
   PL: Szansa
788. [Wydarzenia i Przepustka [limtochess_packtip_identity] — tekst] 인격
   źródło: LimtochessUI.json :: dataList[id=limtochess_packtip_identity].content
   limit: do 120 znaków
   EN: Identity
   PL: Tożsamości
789. [Wydarzenia i Przepustka [limtochess_packtip_ego] — tekst] E.G.O
   źródło: LimtochessUI.json :: dataList[id=limtochess_packtip_ego].content
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Wydarzenia i Przepustka [limtochess_packtip_keep] — tekst] 선택\n가능
   źródło: LimtochessUI.json :: dataList[id=limtochess_packtip_keep].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Avail.
   PL: Można\nwybrać
791. [Wydarzenia i Przepustka [limtochess_gauge_cycle_state_extended] — tekst] 공통주기 연장중
   źródło: LimtochessUI.json :: dataList[id=limtochess_gauge_cycle_state_extended].content
   limit: do 120 znaków
   EN: Shared Cycle Extended
   PL: Wspólne tury przedłużane
792. [Wydarzenia i Przepustka [limtochess_option_retry_left] — tekst] 남은 횟수 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_option_retry_left].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Retries Remaining: {0}
   PL: Pozostałe próby: {0}
793. [Wydarzenia i Przepustka [limtochess_roominfo_list_merit] — tekst] 승리 보상
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_merit].content
   limit: do 120 znaków
   EN: Victory Rewards
   PL: Nagrody za zwycięstwo
794. [Wydarzenia i Przepustka [limtochess_roominfo_merit_pack] — tekst] 팩 {0}개 중 1개 개봉
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_merit_pack].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Open 1 of {0} Packs
   PL: Otwórz 1 z {0} pakietów
795. [Wydarzenia i Przepustka [limtochess_roominfo_merit_reroll] — tekst] 새로고침 기회 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_merit_reroll].content
   (powtórzenie elementu 290 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
796. [Wydarzenia i Przepustka [limtochess_roominfo_merit_elite] — tekst] 정예 보상 1개 선택 (인격 및 E.G.O 교체·편성·동기화)
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_merit_elite].content
   limit: do 120 znaków
   EN: Choose 1 Elite Reward (Identity/E.G.O Swap, Formation, or Uptie)
   PL: Wybierz 1 nagrodę elitarną (wymiana, skład i synchronizacja Tożsamości oraz E.G.O)
797. [Wydarzenia i Przepustka [limtochess_roominfo_merit_level] — tekst] 인격 레벨 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_merit_level].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Identity Level +{0}
   PL: Poziom Tożsamości +{0}
798. [Wydarzenia i Przepustka [limtochess_ego_choice_title] — tekst] {0} {1} E.G.O 선택
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_choice_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Select {1} {0} E.G.O
   PL: Wybór E.G.O: {0} {1}
799. [Wydarzenia i Przepustka [limtochess_ego_choice_desc] — tekst] {0}의 {1} 칸에는 E.G.O를 1개만 장착할 수 있습니다. 장착할 E.G.O를 고르세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_choice_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Only 1 E.G.O can be equipped in {0}'s {1} slot. Select the E.G.O to equip.
   PL: {0} może mieć w slocie {1} tylko 1 E.G.O. Wybierz, które założyć.
800. [Wydarzenia i Przepustka [limtochess_ego_choice_warning] — tekst] 고르지 않은 E.G.O는 사라집니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_choice_warning].content
   limit: do 120 znaków
   EN: Unselected E.G.O will be lost.
   PL: Niewybrane E.G.O przepadnie.
801. [Wydarzenia i Przepustka [limtochess_ego_choice_current] — tekst] 기존 E.G.O · {0}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_choice_current].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Current E.G.O · Tier {0}
   PL: Dotychczasowe E.G.O · etap {0}
802. [Wydarzenia i Przepustka [limtochess_ego_choice_new] — tekst] 신규 E.G.O · {0}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_choice_new].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: New E.G.O · Tier {0}
   PL: Nowe E.G.O · etap {0}
803. [Wydarzenia i Przepustka [limtochess_ego_choice_confirm] — tekst] 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_choice_confirm].content
   limit: do 120 znaków
   EN: Equip
   PL: Załóż
804. [Wydarzenia i Przepustka [limtochess_ego_choice_back] — tekst] 뒤로
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_choice_back].content
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
805. [Wydarzenia i Przepustka [limtochess_packselect_summary_ego_keep] — tekst] {0} E.G.O 보관
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_keep].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Store {0} E.G.O
   PL: Zachowujesz E.G.O: {0}
806. [Wydarzenia i Przepustka [limtochess_packselect_ego_same_grade] — tekst] {0}의 {1} E.G.O를 {2}장 골랐습니다. 확정 시 1장만 장착합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_ego_same_grade].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: You have selected {2} {1} E.G.O for {0}. Only one copy will be equipped upon confirmation.
   PL: Wybrano kart E.G.O {1} dla {0}: {2}. Po zatwierdzeniu założona zostanie tylko 1.
807. [Wydarzenia i Przepustka [limtochess_band_ready_buff_turn] — tekst] TURN {0}부터
   źródło: LimtochessUI.json :: dataList[id=limtochess_band_ready_buff_turn].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: From TURN {0}
   PL: Od TURN {0}
808. [Wydarzenia i Przepustka [limtochess_roominfo_choice_1] — tekst] 선택지 1
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_1].content
   limit: do 120 znaków
   EN: Option 1
   PL: Wybór 1
809. [Wydarzenia i Przepustka [limtochess_roominfo_choice_2] — tekst] 선택지 2
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_2].content
   limit: do 120 znaków
   EN: Option 2
   PL: Wybór 2
810. [Wydarzenia i Przepustka [limtochess_roominfo_choice_3] — tekst] 선택지 3
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_3].content
   limit: do 120 znaków
   EN: Option 3
   PL: Wybór 3
811. [Wydarzenia i Przepustka [limtochess_roominfo_choice_4] — tekst] 선택지 4
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_4].content
   limit: do 120 znaków
   EN: Option 4
   PL: Wybór 4
812. [Wydarzenia i Przepustka [limtochess_roominfo_choice_5] — tekst] 선택지 5
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_5].content
   limit: do 120 znaków
   EN: Option 5
   PL: Wybór 5
813. [Wydarzenia i Przepustka [limtochess_roominfo_choice_6] — tekst] 선택지 6
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_6].content
   limit: do 120 znaków
   EN: Option 6
   PL: Wybór 6
814. [Wydarzenia i Przepustka [limtochess_roominfo_choice_7] — tekst] 선택지 7
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_7].content
   limit: do 120 znaków
   EN: Option 7
   PL: Wybór 7
815. [Wydarzenia i Przepustka [limtochess_roominfo_choice_8] — tekst] 선택지 8
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_8].content
   limit: do 120 znaków
   EN: Option 8
   PL: Wybór 8
816. [Wydarzenia i Przepustka [limtochess_roominfo_choice_option] — tekst] {0} · {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_choice_option].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} · {1}
   PL: {0} · {1}
817. [Wydarzenia i Przepustka [limtochess_briefing_skill] — tekst] 스킬
   źródło: LimtochessUI.json :: dataList[id=limtochess_briefing_skill].content
   limit: do 120 znaków
   EN: Skills
   PL: Umiejętność
818. [Wydarzenia i Przepustka [limtochess_ink_lobby_run_title] — tekst] 진행 중인 도상구축
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_lobby_run_title].content
   limit: do 120 znaków
   EN: Schemacrafting in Progress
   PL: Trwająca budowa schematu
819. [Wydarzenia i Przepustka [limtochess_ink_lobby_ticker] — tekst] ※ BETA — 베타 기간 중에는 도상구축의 진행 방식과 화면이 달라질 수 있습니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_lobby_ticker].content
   limit: do 140 znaków
   EN: ※ In BETA—Gameplay systems and visuals of the Schemacraft mode are subject to change over the Beta period.
   PL: ※ BETA - w trakcie bety sposób działania i ekrany budowy schematu mogą się zmienić
820. [Wydarzenia i Przepustka [limtochess_ink_start_ego_resource] — tekst] 시작 E.G.O 자원
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_resource].content
   limit: do 120 znaków
   EN: Starting E.G.O Resource
   PL: Początkowe zasoby E.G.O
821. [Wydarzenia i Przepustka [limtochess_ink_start_primary] — tekst] 구축 시작
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_primary].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Commence\nCraft
   PL: Rozpocznij budowę
822. [Wydarzenia i Przepustka [limtochess_ink_start_reroll_info] — tekst] · 자동 편성 새로고침 기회는 최대 {1}회까지 보유할 수 있습니다.\n· 자동 편성 새로고침 기회는 매일 {0}회씩 충전됩니다.\n· 도상구축을 마치면 진행도에 따라 자동 편성 새로고침 기회를 {1}회까지 획득할 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_reroll_info].content
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: {1}, {0}, \n
   EN: · You can hold up to {1} Randomized Team Reshuffles.\n· You recover {0} Randomized Team Reshuffles each day.\n· When a Schemacraft run ends, you can earn up to {1} Randomized Team Reshuffles based on your progress.
   PL: · Możesz mieć maksymalnie {1} odświeżeń składu automatycznego.\n· Odświeżenia składu automatycznego doładowują się codziennie: {0}.\n· Po ukończeniu budowy schematu, zależnie od postępu, możesz zdobyć do {1} odświeżeń składu automatycznego.
823. [Wydarzenia i Przepustka [limtochess_ink_map_formation] — tekst] 편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_map_formation].content
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
824. [Wydarzenia i Przepustka [limtochess_ink_start_deck_empty] — tekst] · 자동 편성 새로고침으로 등장한 편성은 화면 하단에 저장되며, 원하는 편성을 선택하여 입장할 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_deck_empty].content
   limit: do 170 znaków
   EN: · Teams generated by Randomized Team Reshuffles are saved at the bottom of the screen. Select the team you want to enter with.
   PL: · Składy wylosowane przez odświeżenie składu automatycznego zapisują się u dołu ekranu. Możesz wybrać dowolny z nich i wejść.
825. [Wydarzenia i Przepustka [limtochess_ink_event_pick_skip] — tekst] 받지 않기
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_event_pick_skip].content
   (powtórzenie elementu 166 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
826. [Wydarzenia i Przepustka [limtochess_ink_pass_tab_reward] — tekst] 보상
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_tab_reward].content
   limit: do 120 znaków
   EN: Reward
   PL: Nagroda
827. [Wydarzenia i Przepustka [limtochess_ink_pass_tab_mission_progress] — tekst] 업적 {0}%
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_tab_mission_progress].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Achievement {0}%
   PL: Osiągnięcia {0}%
828. [Wydarzenia i Przepustka [limtochess_ink_pass_max] — tekst] 최고 레벨
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_max].content
   limit: do 120 znaków
   EN: Max Level
   PL: Maks. poziom
829. [Wydarzenia i Przepustka [limtochess_ink_pass_featured] — tekst] Lv {0} 보상
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_featured].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Lv {0} Reward
   PL: Nagroda za Lv {0}
830. [Wydarzenia i Przepustka [limtochess_ink_pass_featured_receivable] — tekst] 지금 받을 수 있습니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_featured_receivable].content
   limit: do 120 znaków
   EN: Available to claim
   PL: Można odebrać teraz
831. [Wydarzenia i Przepustka [limtochess_ink_pass_featured_need] — tekst] 패스 경험치 {0} 더 필요합니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_featured_need].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Requires {0} more Pass EXP
   PL: Brakuje PD przepustki: {0}
832. [Wydarzenia i Przepustka [limtochess_ink_pass_featured_received] — tekst] 받은 보상입니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_featured_received].content
   limit: do 120 znaków
   EN: Reward already claimed
   PL: Nagroda odebrana
833. [Wydarzenia i Przepustka [limtochess_ink_pass_count] — tekst] x{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_count].content
   (powtórzenie elementu 92 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
834. [Wydarzenia i Przepustka [limtochess_ink_pass_coming] — tekst] 준비 중
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_coming].content
   limit: do 120 znaków
   EN: Coming Soon
   PL: Wkrótce
835. [Wydarzenia i Przepustka [limtochess_ink_result_mvp_tag] — tekst] MVP
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_result_mvp_tag].content
   limit: do 120 znaków
   EN: MVP
   PL: MVP
836. [Wydarzenia i Przepustka [limtochess_ink_prep_ego_owned_demand] — tekst] 보유 / 요구
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_prep_ego_owned_demand].content
   limit: do 120 znaków
   EN: Owned / Required
   PL: Posiadane / wymagane
837. [Wydarzenia i Przepustka [limtochess_ink_pass_featured_item] — tekst] {0} x{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_featured_item].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} x {1}
   PL: {0} x{1}
838. [Wydarzenia i Przepustka [limtochess_ink_pass_mission_empty] — tekst] 등록된 업적이 없습니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_mission_empty].content
   limit: do 120 znaków
   EN: No Achievements available
   PL: Brak osiągnięć
839. [Wydarzenia i Przepustka [limtochess_ink_pass_mission_progress] — tekst] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_mission_progress].content
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
840. [Wydarzenia i Przepustka [limtochess_ink_pass_mission_receivable] — tekst] 받기
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_mission_receivable].content
   limit: do 120 znaków
   EN: Claim
   PL: Odbierz
841. [Wydarzenia i Przepustka [limtochess_ink_pass_mission_received] — tekst] 받음
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_mission_received].content
   limit: do 120 znaków
   EN: Claimed
   PL: Odebrano
842. [Wydarzenia i Przepustka [limtochess_battleprep_sortie_label] — tekst] 전투 가능 인원
   źródło: LimtochessUI.json :: dataList[id=limtochess_battleprep_sortie_label].content
   limit: do 120 znaków
   EN: Deployable Units
   PL: Zdolni do walki
843. [Wydarzenia i Przepustka [limtochess_ink_pass_exp] — tekst] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_exp].content
   (powtórzenie elementu 155 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
844. [Wydarzenia i Przepustka [limtochess_ink_pass_beta_notice] — tekst] · 도상구축 플레이로 얻는 패스 경험치는 주마다 최대 1,000까지 획득할 수 있습니다.\n· 현재 개방된 최대 레벨에 도달하면, 도상구축 플레이로 얻는 경험치는 추가로 쌓이지 않습니다.\n· 단, 향후 추가될 업적으로 얻는 경험치의 초과분은 패스 레벨이 확장될 때 자동으로 반영됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_beta_notice].content
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: · You can earn up to 1,000 Pass EXP each week by playing Schemacraft.\n· Once you reach the currently-unlocked level cap, you cannot earn any more EXP from playing Schemacraft.\n· Any excess EXP earned from Achievements added in the future will be applied automatically when the Pass level cap increases.
   PL: · PD przepustki z gry w budowę schematu można zdobyć maksymalnie 1000 tygodniowo.\n· Po osiągnięciu najwyższego obecnie dostępnego poziomu PD z gry w budowę schematu przestają się naliczać.\n· Nadmiar PD z osiągnięć, które zostaną dodane w przyszłości, zostanie jednak automatycznie uwzględniony po rozszerzeniu poziomów przepustki.
845. [Wydarzenia i Przepustka [limtochess_ink_start_drawer_open] — tekst] 출전 인격 선택
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_drawer_open].content
   limit: do 120 znaków
   EN: Select Identity to Deploy
   PL: Wybierz Tożsamości do walki
846. [Wydarzenia i Przepustka [limtochess_ink_gauge_cycle] — tekst] TURN {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_gauge_cycle].content
   (powtórzenie elementu 375 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
847. [Wydarzenia i Przepustka [limtochess_ink_band_ready_buff_turn] — tekst] TURN {0}부터\n효과 적용
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_band_ready_buff_turn].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Effect applied\nfrom TURN {0}
   PL: Efekt działa\nod TURN {0}
848. [Wydarzenia i Przepustka [limtochess_ego_guide_aim_click] — tekst] 대상 적을 선택하세요
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_guide_aim_click].content
   limit: do 120 znaków
   EN: Select target enemy
   PL: Wybierz wroga na cel
849. [Wydarzenia i Przepustka [limtochess_ego_guide_aim_cancel] — tekst] (우클릭 = 취소)
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_guide_aim_cancel].content
   limit: do 120 znaków
   EN: (Right-click to cancel)
   PL: (PPM = anuluj)
850. [Wydarzenia i Przepustka [limtochess_ego_guide_drop_fire] — tekst] 적 위에 놓으면 발동
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_guide_drop_fire].content
   limit: do 120 znaków
   EN: Drop on an enemy to activate
   PL: Upuść na wroga, aby aktywować
851. [Wydarzenia i Przepustka [limtochess_ego_guide_drop_reserve] — tekst] 적 위에 놓으면 사용 예약
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_guide_drop_reserve].content
   limit: do 120 znaków
   EN: Drop on an enemy to queue
   PL: Upuść na wroga, aby zaplanować użycie
852. [Wydarzenia i Przepustka [limtochess_ego_guide_drop_cancel] — tekst] (빈 곳에 놓으면 취소)
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_guide_drop_cancel].content
   limit: do 120 znaków
   EN: (Drop on an empty space to cancel)
   PL: (upuszczenie w puste miejsce anuluje)
853. [Wydarzenia i Przepustka [limtochess_ego_badge_duel] — tekst] 합
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_badge_duel].content
   limit: do 120 znaków
   EN: Clash
   PL: Starcie
854. [Wydarzenia i Przepustka [limtochess_ego_badge_oneside] — tekst] 일방
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_badge_oneside].content
   limit: do 120 znaków
   EN: Unopposed
   PL: Jednostr.
855. [Wydarzenia i Przepustka [limtochess_ego_badge_impossible] — tekst] 불가
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_badge_impossible].content
   limit: do 120 znaków
   EN: Unavailable
   PL: Niemożliwe
856. [Wydarzenia i Przepustka [limtochess_ego_badge_target] — tekst] E.G.O 대상
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_badge_target].content
   limit: do 120 znaków
   EN: E.G.O Target
   PL: Cel E.G.O
857. [Wydarzenia i Przepustka [limtochess_ego_badge_resonance] — tekst] {0} {1}공명
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_badge_resonance].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} {1} Reson.
   PL: {0}: rezonans {1}
858. [Wydarzenia i Przepustka [limtochess_ego_badge_absolute] — tekst] 절대 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_badge_absolute].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Absolute {0}
   PL: Pełny: {0}
859. [Wydarzenia i Przepustka [limtochess_egoaim_guide] — tekst] 적 위로 드래그
   źródło: LimtochessUI.json :: dataList[id=limtochess_egoaim_guide].content
   limit: do 120 znaków
   EN: Drag onto an enemy
   PL: Przeciągnij na wroga
860. [Wydarzenia i Przepustka [limtochess_egoaim_resonance] — tekst] {0}공명
   źródło: LimtochessUI.json :: dataList[id=limtochess_egoaim_resonance].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Reson.
   PL: Rezonans: {0}
861. [Wydarzenia i Przepustka [limtochess_egoaim_absolute] — tekst] {0}완전공명
   źródło: LimtochessUI.json :: dataList[id=limtochess_egoaim_absolute].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} A-Reson.
   PL: Pełny rezonans: {0}
862. [Wydarzenia i Przepustka [limtochess_egoaim_target] — tekst] {0} ({1})
   źródło: LimtochessUI.json :: dataList[id=limtochess_egoaim_target].content
   (powtórzenie elementu 727 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
863. [Wydarzenia i Przepustka [limtochess_packpreview_detail] — tekst] 상세 보기
   źródło: LimtochessUI.json :: dataList[id=limtochess_packpreview_detail].content
   limit: do 120 znaków
   EN: Details
   PL: Szczegóły
864. [Wydarzenia i Przepustka [limtochess_ink_start_exp_up] — tekst] 도상구축 패스 경험치 +40%
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_exp_up].content
   limit: do 120 znaków
   EN: Schemacraft Pass EXP +40%
   PL: PD Przepustki Budowy schematu +40%
865. [Wydarzenia i Przepustka [limtochess_cost_tag] — tekst] COST
   źródło: LimtochessUI.json :: dataList[id=limtochess_cost_tag].content
   limit: do 120 znaków
   EN: COST
   PL: COST
866. [Wydarzenia i Przepustka [limtochess_elite_replace_target_label] — tekst] 교체할 인격
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_replace_target_label].content
   limit: do 120 znaków
   EN: Incoming Identity
   PL: Tożsamość do wymiany
867. [Wydarzenia i Przepustka [limtochess_result_dmg_label] — tekst] DMG
   źródło: LimtochessUI.json :: dataList[id=limtochess_result_dmg_label].content
   limit: do 120 znaków
   EN: DMG
   PL: DMG
868. [Wydarzenia i Przepustka [limtochess_buildpower_help] — tekst] 구축력은 현재 편성이 얼마나 갖춰졌는지를 보여 주는 수치입니다.\n\n인격의 코스트 · 동기화 단계 · 레벨이 높을수록 구축력이 증가합니다. 또한 같은 키워드 · 소속의 인격을 모으거나, 등급이 높은 E.G.O를 장착하는 경우에도 구축력이 증가합니다. 출격 인격은 대기 인격보다 구축력에 더 크게 반영됩니다.\n\n※ 단, 구축력은 편성의 강함을 가늠하는 참고 지표일 뿐이며, 전투에 직접적인 영향은 주지 않습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_help].content
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Craftpower shows how well-developed your current team is.\n\nHigher Identity Costs, Uptie Tiers, and levels increase Craftpower. Bringing Identities with the same keyword or faction and equipping higher-grade E.G.O also increase it. Fielded Identities contribute more than Backup Identities.\n\n※ Craftpower is only a guide to your team's strength and has no direct effect on combat.
   PL: Siła budowy pokazuje, jak dobrze przygotowany jest obecny skład.\n\nRośnie wraz z Cost, stopniem synchronizacji i poziomem Tożsamości. Zwiększa ją też zbieranie Tożsamości o tych samych słowach kluczowych i przynależności oraz zakładanie E.G.O wysokiej rangi. Tożsamości wystawione do walki liczą się bardziej niż rezerwowe.\n\n※ Siła budowy to tylko orientacyjny wskaźnik siły składu i nie wpływa bezpośrednio na walkę.
869. [Wydarzenia i Przepustka [limtochess_event_block_no_boss_set] — tekst] 보스 적 세트 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_block_no_boss_set].content
   limit: do 120 znaków
   EN: No Boss Enemy Set
   PL: Brak zestawu wrogów bossa
870. [Wydarzenia i Przepustka [limtochess_event_block_same_boss] — tekst] 지금 최종 보스와 같음
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_block_same_boss].content
   limit: do 120 znaków
   EN: Same as Current Final Boss
   PL: Ten sam co obecny ostatni boss
871. [Wydarzenia i Przepustka [limtochess_event_block_cleared_boss] — tekst] 이미 깬 보스
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_block_cleared_boss].content
   limit: do 120 znaków
   EN: Boss Already Defeated
   PL: Boss już pokonany
872. [Wydarzenia i Przepustka [limtochess_event_block_no_target] — tekst] 대상 없음
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_block_no_target].content
   limit: do 120 znaków
   EN: No Target
   PL: Brak celu
873. [Wydarzenia i Przepustka [limtochess_event_block_not_enough_reroll] — tekst] 새로고침 기회 부족
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_block_not_enough_reroll].content
   limit: do 120 znaków
   EN: Insufficient Reshuffles
   PL: Za mało odświeżeń
874. [Wydarzenia i Przepustka [limtochess_event_block_skip_off] — tekst] 안 고른다 꺼짐
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_block_skip_off].content
   limit: do 120 znaków
   EN: Skipping Disabled
   PL: Opcja rezygnacji wyłączona
875. [Wydarzenia i Przepustka [limtochess_packselect_roster_cap_short] — tekst] 편성 상한 {0}명 — 대체할 수 있는 수감자가 모자랍니다. 고른 카드를 줄이세요
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_roster_cap_short].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Team limit: {0}. There aren't enough Sinners to replace. Select fewer cards.
   PL: Limit składu: {0} - za mało Grzeszników do zastąpienia. Wybierz mniej kart
876. [Wydarzenia i Przepustka [limtochess_ink_start_auto_cost_info] — tekst] · 자동 편성 선택 시, {0}코스트 안에서 무작위로 인격이 선택됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_auto_cost_info].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: · Selecting Randomized Team picks Identities at random within a Cost limit of {0}.
   PL: · Przy składzie automatycznym Tożsamości są losowane w granicach Cost {0}.
877. [Wydarzenia i Przepustka [limtochess_notice_roster_cap_up] — tekst] 편성 가능한 인격 수가 {0}명에서 {1}명으로 증가했습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_roster_cap_up].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Maximum Team size increased from {0} to {1}.
   PL: Limit Tożsamości w składzie wzrósł z {0} do {1}.
878. [Wydarzenia i Przepustka [limtochess_level_bonus] — tekst] Lv {0}+{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_level_bonus].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Lv {0}+{1}
   PL: Lv {0}+{1}
879. [Wydarzenia i Przepustka [limtochess_ink_gauge_cycle_extended] — tekst] TURN {0} - 연장 중
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_gauge_cycle_extended].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: TURN {0} - Extended
   PL: TURN {0} - trwa przedłużenie
880. [Wydarzenia i Przepustka [limtochess_battle_effect_level] — tekst] 적 레벨 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_effect_level].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Enemy Level {0}
   PL: Poziom wroga {0}
881. [Wydarzenia i Przepustka [limtochess_roster_replace_power_now] — tekst] 현재 구축력
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_power_now].content
   limit: do 120 znaków
   EN: Craftpower
   PL: Obecna siła budowy
882. [Wydarzenia i Przepustka [limtochess_buildpower_recommended_label] — tekst] 권장 구축력
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_recommended_label].content
   limit: do 120 znaków
   EN: Rec. Craftpower
   PL: Zalecana siła budowy
883. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10910] — tekst] 딜리버리 캐리어 - 로쟈가 15 이상이고 퇴각이 가능할 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10910].content
   limit: do 120 znaków
   EN: Use a Defense Skill at 15+ Courier Trunk - Rodion if Retreat is available
   PL: Używa obrony, gdy Courier Trunk - Rodion wynosi co najmniej 15 i możliwy jest odwrót
884. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11011] — tekst] 딜리버리 캐리어 - 싱클레어가 15 이상이고 퇴각이 가능할 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11011].content
   limit: do 120 znaków
   EN: Use a Defense Skill at 15+ Courier Trunk - Sinclair if Retreat is available
   PL: Używa obrony, gdy Courier Trunk - Sinclair wynosi co najmniej 15 i możliwy jest odwrót
885. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10812] — tekst] 시[始]가 3 이상이고 퇴각이 가능할 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10812].content
   limit: do 120 znaków
   EN: Use a Defense Skill at 3+ Launcher [始] if Retreat is available
   PL: Używa obrony, gdy Początek wynosi co najmniej 3 i możliwy jest odwrót
886. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10613] — tekst] 대기·복귀 인원이 있고 퇴각시킬 흑수가 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10613].content
   limit: do 120 znaków
   EN: Use a Defense Skill if a Backup or returning unit is available and a Heishou can Retreat
   PL: Używa obrony, gdy są rezerwowi lub powracający, a któryś z Heishou może się wycofać
887. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10710] — tekst] 듀라한을 준비할 때, 또는 공격받을 때 듀라한이 있고 정신력이 15 이상이어서 강화 반격이 가능하면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10710].content
   limit: do 200 znaków
   EN: Use a Defense Skill when readying Dullahan, or when targeted by an attack if Dullahan is active and this unit is at 15+ SP, allowing an empowered Counter
   PL: Używa obrony, gdy szykuje Dullahana albo, atakowana, ma Dullahana i Poczytalność co najmniej 15, co pozwala na wzmocniony kontratak
888. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10415] — tekst] 천살을 준비할 거미집 아군이 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10415].content
   limit: do 150 znaków
   EN: Use a Defense Skill when Slay the Heavens - Tiansha can be readied against "The House of Spiders" ally on the field
   PL: Używa obrony, gdy któryś sojusznik z Domu Pająków ma przygotować Zgładzić niebiosa
889. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10416] — tekst] 르누아르 개버딘 원단 코트와 아르뮈르 에비이예를 전환할 때, 또는 공격받을 때 강화 공격이 가능하면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10416].content
   limit: do 210 znaków
   EN: Use a Defense Skill when switching between Le Noir: Gabardine Overcoat and Armure Éveillée, or if an empowered attack is available when targeted by an attack
   PL: Używa obrony przy przełączaniu między Płaszczem z gabardyny Le Noir a Armure Éveillée albo gdy, atakowany, może wykonać wzmocniony atak
890. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10216] — tekst] 공격받을 때, 불꽃나비의 관이 30 이상이고 과열된 관이 없으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10216].content
   limit: do 130 znaków
   EN: Use a Defense Skill when targeted by an attack at 30+ Fire Butterfly Coffin and no Overheated Coffin
   PL: Używa obrony, gdy jest atakowany, Trumna Ognistych Motyli wynosi co najmniej 30 i nie ma Przegrzanej Trumny
891. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11216] — tekst] 공격받을 때, 새벽불이 30 이상이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11216].content
   limit: do 120 znaków
   EN: Use a Defense Skill when targeted by an attack at 30+ Light of Daybreak
   PL: Używa obrony, gdy jest atakowany i Ogień Jutrzenki wynosi co najmniej 30
892. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10110] — tekst] 산나비와 죽은나비의 합이 최대치의 25% 이하이고 재장전 뒤 정신력이 -40 초과일 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10110].content
   limit: do 210 znaków
   EN: Use a Defense Skill when the sum of The Living(Ammo) and The Departed(Ammo) totals at 25% or less of their max Stacks and SP is more than -40 after reloading
   PL: Używa obrony, gdy suma Żywych i Martwych Motyli to najwyżej 25% maksimum, a Poczytalność po przeładowaniu przekracza -40
893. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10115] — tekst] 해금 - II를 준비할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10115].content
   limit: do 120 znaków
   EN: Use a Defense Skill when Unlock - II can be readied
   PL: Używa obrony, gdy może przygotować Odblokowanie - II
894. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10213] — tekst] 저격 자세를 준비하거나 섬궁으로 전환할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10213].content
   limit: do 140 znaków
   EN: Use a Defense Skill when Ready to Loose can be readied or this unit's Skill can be switched to Bow's Glimmer
   PL: Używa obrony, gdy może przygotować Postawę Snajperską lub przejść w Lśnienie łuku
895. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10309] — tekst] 시간 대여를 시작할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10309].content
   limit: do 120 znaków
   EN: Use a Defense Skill when Borrowed Time can be activated
   PL: Używa obrony, gdy może rozpocząć Pożyczony Czas
896. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10314] — tekst] 해금 단계를 높일 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10314].content
   limit: do 120 znaków
   EN: Use a Defense Skill when Unlock can advance to the next stage
   PL: Używa obrony, gdy może podnieść poziom Odblokowania
897. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10315] — tekst] 검은 신의 가호가 100 이상이어서 강화 공격을 사용할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10315].content
   limit: do 120 znaków
   EN: Use a Defense Skill at 100+ Blessing of the Obsidian God if an enhanced attack is available
   PL: Używa obrony, gdy Błogosławieństwo Czarnego Boga wynosi co najmniej 100 i może użyć wzmocnionego ataku
898. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10412] — tekst] 시선의 경멸 상태로 진입할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10412].content
   limit: do 120 znaków
   EN: Use a Defense Skill when Contempt of the Gaze can be activated
   PL: Używa obrony, gdy może wejść w stan Pogardy dla Spojrzenia
899. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10514] — tekst] 포자탄[기본]과 포자탄[산탄]의 합이 최대치의 25% 이하이고 재장전 뒤 정신력이 -40 초과일 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10514].content
   limit: do 210 znaków
   EN: Use a Defense Skill when the sum of Spore Round [Base] and Spore Round [Buckshot] totals at 25% or less of their max Stacks and SP is more than -40 after reloading
   PL: Używa obrony, gdy suma Naboi z Zarodnikami [Zwykłych] i [Śrut] to najwyżej 25% maksimum, a Poczytalność po przeładowaniu przekracza -40
900. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10611] — tekst] 탄환이 없고 재장전할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10611].content
   limit: do 120 znaków
   EN: Use a Defense Skill when out of Ammo if reloading is available
   PL: Używa obrony, gdy nie ma amunicji i może przeładować
901. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10713] — tekst] 충전 횟수가 15 미만이고 과충전을 준비할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10713].content
   limit: do 120 znaków
   EN: Use a Defense Skill at fewer than 15 Charge Count if Overcharge can be readied
   PL: Używa obrony, gdy licznik Ładunku jest poniżej 15 i może przygotować Przeciążenie
902. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10813] — tekst] 다음 스킬로 스킬 1이 2개 이상 쌓여 짝패를 바꿀 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10813].content
   limit: do 120 znaków
   EN: Use a Defense Skill to change Suits when at least 2 copies of Skill 1 are queued
   PL: Używa obrony, gdy w kolejce są co najmniej 2 Umiejętności 1 i zmienia Partnera
903. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10816] — tekst] 체력이 10% 이하여서 탈의실에 들어가거나 탈의실에서 체력이 최대 체력 미만이어서 회복할 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10816].content
   limit: do 150 znaków
   EN: Use a Defense Skill to enter Changing Room at 10% HP or less, or to heal while in Changing Room if below max HP
   PL: Używa obrony, gdy HP to najwyżej 10% i wchodzi do Przymierzalni, albo gdy w Przymierzalni ma HP poniżej maks. i się leczy
904. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10902] — tekst] 공격받을 때, 호흡이 5 이상이어서 흑운도 패시브로 강화 반격을 사용할 수 있으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10902].content
   limit: do 160 znaków
   EN: Use a Defense Skill when targeted by an attack if 5+ Poise enables the enhanced Counter from the Dark Cloud Blade Passive
   PL: Używa obrony, gdy jest atakowany, Oddech wynosi co najmniej 5 i pasywka Kokuuntō pozwala na wzmocniony kontratak
905. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10909] — tekst] 시간 대여를 시작할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10909].content
   (powtórzenie elementu 895 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
906. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10913] — tekst] 눈물 벼리기가 3 미만이고 정신력 소모 뒤 정신력이 -40 초과일 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10913].content
   limit: do 130 znaków
   EN: Use a Defense Skill at fewer than 3 Tear-sharpened if SP is more than -40 after paying the SP cost
   PL: Używa obrony, gdy Hartowanie Łzami jest poniżej 3, a po wydaniu Poczytalności zostaje jej więcej niż -40
907. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10915] — tekst] 자신에게 레플렉시옹이 없고 공격해 오는 적의 부정적인 효과가 3개 이상이어서 크리틱을 사용할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10915].content
   limit: do 190 znaków
   EN: Use a Defense Skill if this unit does not have Réflexion and the attacking enemy has 3+ types of negative effect, allowing Critique to activate
   PL: Używa obrony, gdy nie ma Réflexion, a atakujący wróg ma co najmniej 3 negatywne efekty, co pozwala użyć Krytyki
908. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10916] — tekst] 가속탄이 5 미만이어서 보충할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10916].content
   limit: do 120 znaków
   EN: Use a Defense Skill at fewer than 5 Acceleration Rounds if they can be gained
   PL: Używa obrony, gdy Nabojów Przyspieszających jest mniej niż 5 i można je uzupełnić
909. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11113] — tekst] 시간 대여를 시작할 수 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11113].content
   (powtórzenie elementu 895 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
910. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11213] — tekst] 체력 40% 이하인 적이 있고 메르체 추가 공격을 준비할 수 있으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11213].content
   limit: do 130 znaków
   EN: Use a Defense Skill if an enemy is at 40% HP or less and the additional Mercé attack can be readied
   PL: Używa obrony, gdy jest wróg z HP najwyżej 40% i można przygotować dodatkowy atak Mercé
911. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10111] — tekst] 미끼 요정이 3 미만일 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10111].content
   limit: do 120 znaków
   EN: Use a Defense Skill instead of Skill 1 at fewer than 3 Fairy Lure
   PL: Używa obrony zamiast Umiejętności 1, gdy Wróżkowa Przynęta jest poniżej 3
912. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10113] — tekst] 반격할 상대가 있고 찢어진 추억이 2 미만일 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10113].content
   limit: do 130 znaków
   EN: Use a Defense Skill when there is an enemy to Counter and this unit has fewer than 2 Torn Memory
   PL: Używa obrony, gdy ma kogo kontratakować, a Rozdarte Wspomnienia są poniżej 2
913. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10114] — tekst] 각력【오】가 없고 다음 턴에 얻을 예정도 없을 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10114].content
   limit: do 150 znaków
   EN: Use a Defense Skill in place of Skill 1 if this unit does not have Strider [Wu] and is not set to gain it next turn
   PL: Używa obrony zamiast Umiejętności 1, gdy nie ma Siły Nóg [Wu] i nie zyska jej w następnej turze
914. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10207] — tekst] 공격받을 때 진동 횟수가 6 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10207].content
   limit: do 120 znaków
   EN: When targeted by an attack, use a Defense Skill if Tremor Count is fewer than 6
   PL: Używa obrony, gdy jest atakowany, a licznik Drżenia jest poniżej 6
915. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10210] — tekst] 공격받을 때 충전 횟수가 5 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10210].content
   limit: do 120 znaków
   EN: When targeted by an attack, use a Defense Skill if Charge Count is fewer than 5
   PL: Używa obrony, gdy jest atakowany, a licznik Ładunku jest poniżej 5
916. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10211] — tekst] 공격받을 때 자기 화상이 10 이상이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10211].content
   limit: do 120 znaków
   EN: Use a Defense Skill when targeted by an attack and this unit has 10+ Burn on self
   PL: Używa obrony, gdy jest atakowany i ma na sobie co najmniej 10 Oparzenia
917. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10212] — tekst] 반격할 상대가 있고 각력【묘】가 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10212].content
   limit: do 130 znaków
   EN: Use a Defense Skill when there is a target to counter and this unit does not have Strider [Mao]
   PL: Używa obrony, gdy ma kogo kontratakować i nie ma Siły Nóg [Mao]
918. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10312] — tekst] 공격받을 때 사랑/증오 횟수가 4 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10312].content
   limit: do 120 znaków
   EN: Use a Defense Skill when targeted by an attack at fewer than 4 Love/Hate Count
   PL: Używa obrony, gdy jest atakowana, a licznik Miłości/Nienawiści jest poniżej 4
919. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10313] — tekst] 반격할 상대가 있고 발각[發角]이 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10313].content
   limit: do 140 znaków
   EN: Use a Defense Skill when there is a target to counter and this unit does not have Burgeoning of Horns [發角]
   PL: Używa obrony, gdy ma kogo kontratakować i nie ma Wyrzynających się Rogów
920. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10411] — tekst] 반격할 상대가 있고 각력【묘】가 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10411].content
   (powtórzenie elementu 917 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
921. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10413] — tekst] 호위태세가 없을 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10413].content
   limit: do 120 znaków
   EN: Use a Defense Skill in place of Skill 1 if this unit does not have Protector's Stance
   PL: Używa obrony zamiast Umiejętności 1, gdy nie ma Postawy Strażnika
922. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10503] — tekst] 충전 횟수가 5 미만일 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10503].content
   limit: do 120 znaków
   EN: Use a Defense Skill instead of Skill 1 if Charge Count is fewer than 5
   PL: Używa obrony zamiast Umiejętności 1, gdy licznik Ładunku jest poniżej 5
923. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10506] — tekst] 공격받을 때 충전 횟수가 5 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10506].content
   (powtórzenie elementu 915 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
924. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10612] — tekst] 공격받을 때 충전 횟수가 10 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10612].content
   limit: do 120 znaków
   EN: When targeted by an attack, use a Defense Skill if Charge Count is fewer than 10
   PL: Używa obrony, gdy jest atakowany, a licznik Ładunku jest poniżej 10
925. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10709] — tekst] 공격받을 때 충전 횟수가 5 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10709].content
   (powtórzenie elementu 915 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
926. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10714] — tekst] 반격할 상대가 있고 혈염[血炎]이 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10714].content
   limit: do 130 znaków
   EN: Use a Defense Skill when there is a target to counter and this unit does not have Bloodflame [血炎]
   PL: Używa obrony, gdy ma kogo kontratakować i nie ma Krwawego Płomienia
927. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10810] — tekst] 방어 태세가 없을 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10810].content
   limit: do 120 znaków
   EN: Use a Defense Skill instead of Skill 1 if this unit does not have Defensive Stance
   PL: Używa obrony zamiast Umiejętności 1, gdy nie ma Postawy Obronnej
928. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10905] — tekst] 충전 횟수가 5 미만일 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10905].content
   (powtórzenie elementu 922 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
929. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10912] — tekst] 사완이 없고 다음 턴에 얻을 예정도 없을 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10912].content
   limit: do 150 znaków
   EN: Use a Defense Skill in place of Skill 1 if this unit does not have Serpent Arm and is not set to gain it next turn
   PL: Używa obrony zamiast Umiejętności 1, gdy nie ma Wężowego Ramienia i nie zyska go w następnej turze
930. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10914] — tekst] 공격받을 때 충전 횟수가 5 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10914].content
   (powtórzenie elementu 915 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
931. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11010] — tekst] 공격받을 때 진동 횟수가 3 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11010].content
   limit: do 120 znaków
   EN: When targeted by an attack, use a Defense Skill if Tremor Count is fewer than 3
   PL: Używa obrony, gdy jest atakowany, a licznik Drżenia jest poniżej 3
932. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11014] — tekst] 반격할 상대가 있고 혈염[血炎]이 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11014].content
   (powtórzenie elementu 926 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11015] — tekst] 호흡 25 미만이면 스킬 1을 사용할 차례에 수비 사용. 호흡 25 이상이고 공격받을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11015].content
   limit: do 170 znaków
   EN: Use a Defense Skill instead of Skill 1 if Poise is fewer than 25. At 25+ Poise, use a Defense Skill when targeted by an attack
   PL: Gdy Oddech jest poniżej 25, używa obrony zamiast Umiejętności 1. Gdy Oddech wynosi co najmniej 25, używa obrony, będąc atakowanym
934. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11110] — tekst] 공격받을 때 충전 횟수가 15 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11110].content
   limit: do 120 znaków
   EN: When targeted by an attack, use a Defense Skill if Charge Count is fewer than 15
   PL: Używa obrony, gdy jest atakowany, a licznik Ładunku jest poniżej 15
935. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11112] — tekst] 반격할 상대가 있고 각력【묘】가 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11112].content
   (powtórzenie elementu 917 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
936. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11211] — tekst] 12구산 연료가 50 미만일 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11211].content
   limit: do 120 znaków
   EN: Use a Defense Skill instead of Skill 1 if District 12 Fuel is fewer than 50
   PL: Używa obrony zamiast Umiejętności 1, gdy Paliwo z 12. Dzielnicy jest poniżej 50
937. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11212] — tekst] 사완이 없고 다음 턴에 얻을 예정도 없을 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11212].content
   (powtórzenie elementu 929 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
938. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11215] — tekst] 고전압 외피가 없을 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11215].content
   limit: do 120 znaków
   EN: Use a Defense Skill instead of Skill 1 if this unit does not have High-voltage Exoskeleton
   PL: Używa obrony zamiast Umiejętności 1, gdy nie ma Pancerza Wysokiego Napięcia
939. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10105] — tekst] 공격받을 때, 대기 스킬에 스킬 1만 2개 이상 남았으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10105].content
   limit: do 120 znaków
   EN: When targeted by an attack, use a Defense Skill if only 2 or more Skill 1s remain in queue
   PL: Używa obrony, gdy jest atakowany, a w kolejce zostały co najmniej 2 same Umiejętności 1
940. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11105] — tekst] 공격받을 때, 대기 스킬에 스킬 1만 2개 이상 남았으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11105].content
   (powtórzenie elementu 939 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
941. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10108] — tekst] 공격받을 때, 대기 스킬에 스킬 3 없이 탐구한 지식을 유지하거나 올릴 수 있는 버리기가 가능할 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10108].content
   limit: do 170 znaków
   EN: When targeted by an attack, use a Defense Skill if there is no Queued Skill 3 and this unit can Discard to maintain or gain Insight
   PL: Używa obrony, gdy jest atakowany i może odrzucić z kolejki coś innego niż Umiejętność 3, utrzymując lub zwiększając Zgłębioną Wiedzę
942. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10608] — tekst] 공격받을 때, 대기 스킬에 스킬 3 없이 탐구한 지식을 유지하거나 올릴 수 있는 버리기가 가능할 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10608].content
   (powtórzenie elementu 941 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
943. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10510] — tekst] 공격받을 때, 대기 스킬에서 스킬 3을 보존하면서 탐구한 지식을 유지하거나 올릴 수 있으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10510].content
   limit: do 160 znaków
   EN: When targeted by an attack, use a Defense Skill if this unit can maintain or gain Insight without using up Queued Skill 3
   PL: Używa obrony, gdy jest atakowany i może utrzymać lub zwiększyć Zgłębioną Wiedzę, zachowując w kolejce Umiejętność 3
944. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10907] — tekst] 공격받을 때, 대기 스킬에서 스킬 3을 보존하면서 탐구한 지식을 유지하거나 올릴 수 있으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10907].content
   (powtórzenie elementu 943 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
945. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10116] — tekst] 충전 횟수가 7 미만이고 체력 비용을 낸 뒤 체력이 60% 이상이면 스킬 1을 사용할 차례에 수비 사용. 충전 횟수 15 초과·체력 85% 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10116].content
   limit: do 240 znaków
   EN: Use a Defense Skill instead of Skill 1 if Charge Count is fewer than 7 and HP is at 60%+ after paying the HP cost. Also use a Defense Skill if Charge Count is at 15+ and HP is below 85%
   PL: Gdy licznik Ładunku jest poniżej 7, a po zapłaceniu HP zostaje co najmniej 60%, używa obrony zamiast Umiejętności 1. Używa obrony także, gdy licznik Ładunku przekracza 15 i HP jest poniżej 85%
946. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10310] — tekst] 혈찬이 10 이상이고 경혈이 10 미만이며 체력이 60% 이상일 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10310].content
   limit: do 140 znaków
   EN: Use a Defense Skill instead of Skill 1 if this unit has 10+ Bloodfeast, fewer than 10 Hardblood, and 60%+ HP
   PL: Używa obrony zamiast Umiejętności 1, gdy Krwawa Uczta wynosi co najmniej 10, Twarda Krew jest poniżej 10, a HP to co najmniej 60%
947. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10414] — tekst] 공격받을 때, 체력이 80% 이상이고 꽃잎이 10 미만이며 취약이 없으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10414].content
   limit: do 150 znaków
   EN: When targeted by an attack, use a Defense Skill if this unit has 80%+ HP, fewer than 10 Petals, and no Fragile
   PL: Używa obrony, gdy jest atakowany, HP to co najmniej 80%, Płatków jest mniej niż 10 i nie ma Podatności
948. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10513] — tekst] 공격받을 때, 경혈 갑주가 3 미만이고 대상 아군이 출혈 비용을 낸 뒤 체력이 60% 이상이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10513].content
   limit: do 200 znaków
   EN: When targeted by an attack, use a Defense Skill if this unit has fewer than 3 Hardblood Armor and the target ally is at 60%+ HP after paying the Bleed cost
   PL: Używa obrony, gdy jest atakowana, Zbroja Twardej Krwi jest poniżej 3, a sojusznik będący celem po opłacie Krwawienia zachowa co najmniej 60% HP
949. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10605] — tekst] 공격받을 때, 체력이 50% 이하이고 K사 앰플이 2 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10605].content
   limit: do 150 znaków
   EN: When targeted by an attack, use a Defense Skill if this unit has 50% or less HP and fewer than 2 K Corp Ampules
   PL: Używa obrony, gdy jest atakowany, HP to najwyżej 50%, a Ampułek K Corp. jest mniej niż 2
950. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10702] — tekst] 공격받을 때, 호흡 횟수가 3 이상이고 체력 5를 소모한 뒤 체력이 60% 이상이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10702].content
   limit: do 150 znaków
   EN: When targeted by an attack, use a Defense Skill if Poise Count is 3+ and this unit has 60%+ HP after consuming 5 HP
   PL: Używa obrony, gdy jest atakowany, licznik Oddechu wynosi co najmniej 3, a po wydaniu 5 HP zostaje co najmniej 60%
951. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10705] — tekst] 공격받을 때, 체력이 60% 이상이고 정신력이 -20 이상 0 이하이며 자기 침잠이 5 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10705].content
   limit: do 190 znaków
   EN: When targeted by an attack, use a Defense Skill if HP is at 60% or less, SP is between -20 and 0 inclusive, and Sinking on self is fewer than 5
   PL: Używa obrony, gdy jest atakowany, HP to co najmniej 60%, Poczytalność mieści się od -20 do 0, a Zatonięcie na sobie jest poniżej 5
952. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11005] — tekst] 정신력 -30 이하일 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11005].content
   limit: do 120 znaków
   EN: Use a Defense Skill if SP is -30 or lower
   PL: Używa obrony, gdy Poczytalność wynosi -30 lub mniej
953. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11006] — tekst] 공격받을 때, 부적이 4이고 뒤에 전달할 3스킬이 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11006].content
   limit: do 170 znaków
   EN: When targeted by an attack, use a Defense Skill if this unit has 4 Talisman and a Skill 3 available afterward to transfer them
   PL: Używa obrony, gdy jest atakowany, Talizman wynosi 4 i za nim jest komu przekazać Umiejętność 3
954. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11016] — tekst] 폭주 상태가 아니고 맥동 횟수가 15 미만이며 체력 비용을 낸 뒤 체력이 60% 이상일 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11016].content
   limit: do 230 znaków
   EN: Use a Defense Skill instead of Skill 1 if this unit is not in Uncontrollable Rampage state, Pulsation Count is fewer than 15, and this unit has 60%+ HP after paying the HP cost
   PL: Używa obrony zamiast Umiejętności 1, gdy nie jest w Szale, licznik Pulsowania jest poniżej 15, a po zapłaceniu HP zostaje co najmniej 60%
955. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11107] — tekst] 공격받을 때, 마탄이 6 미만이고 정신력 비용을 낸 뒤 정신력이 -20 이상이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11107].content
   limit: do 170 znaków
   EN: When targeted by an attack, use a Defense Skill if Magic Bullet is fewer than 6 and this unit has -20+ SP after paying the SP cost
   PL: Używa obrony, gdy jest atakowany, Zaczarowanych Kul jest mniej niż 6, a po opłacie Poczytalności zostaje co najmniej -20
956. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11210] — tekst] 체력 40% 미만이고 혈찬이 있으면 수비 사용. 그 외에는 닳아버린 마음이 3 미만이고 출혈 비용을 낸 뒤 체력이 60% 이상이면 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11210].content
   limit: do 270 znaków
   EN: Use a Defense Skill if HP is at 40% or less and Bloodfeast is available. Otherwise, use a Defense Skill instead of Skill 1 if Ailing Heart is fewer than 3 and this unit has 60%+ HP after paying the Bleed cost
   PL: Używa obrony, gdy HP jest poniżej 40% i ma Krwawą Ucztę. Poza tym używa obrony zamiast Umiejętności 1, gdy Zużyte Serce jest poniżej 3, a po opłacie Krwawienia zostaje co najmniej 60% HP
957. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11214] — tekst] 램프가 8 미만이고 체력 비용을 낸 뒤 체력이 60% 이상일 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11214].content
   limit: do 150 znaków
   EN: Use a Defense Skill instead of Skill 1 if Lamp is fewer than 8 and this unit has 60%+ HP after paying the HP cost
   PL: Używa obrony zamiast Umiejętności 1, gdy Lampa jest poniżej 8, a po zapłaceniu HP zostaje co najmniej 60%
958. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10215] — tekst] 구속 해제 - 창작 몰입 상태에서 체력 70% 이하인 아군이 있고 원호 방어가 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10215].content
   limit: do 160 znaków
   EN: Use a Defense Skill while in The Self Unbound - Flow State if an ally has 70% HP or less and there is no Assist Defense
   PL: Używa obrony, gdy w stanie Zrzucone Więzy - Twórczy Trans jest sojusznik z HP najwyżej 70% i nie ma Osłaniania
959. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10614] — tekst] 체력 70% 이하인 아군이 있고 원호 방어가 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10614].content
   limit: do 120 znaków
   EN: Use a Defense Skill if an ally has 70% HP or less and there is no Assist Defense
   PL: Używa obrony, gdy jest sojusznik z HP najwyżej 70% i nie ma Osłaniania
960. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10615] — tekst] 공격받을 때, 호흡이 5 미만이고 포박 [홍루]가 부여된 적이 없으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10615].content
   limit: do 140 znaków
   EN: When targeted by an attack, use a Defense Skill at fewer than 5 Poise and no enemies have Trussed [Hong Lu]
   PL: Używa obrony, gdy jest atakowany, Oddech jest poniżej 5 i nie nałożono jeszcze Skrępowania [Hong Lu]
961. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10711] — tekst] 공격받을 때, 원호 가능한 마침표 홍루가 있고 집중【저격】이 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10711].content
   limit: do 190 znaków
   EN: When targeted by an attack, use a Defense Skill if Full-Stop Office Hong Lu is available for Assist and this unit has no Concentration【Sniper】
   PL: Używa obrony, gdy jest atakowany, jest Hong Lu z Kropki, którego można osłonić, i nie ma Skupienia [Snajper]
962. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10808] — tekst] 공격받을 때, 양옆 아군 중 정신력이 35 이하인 아군이 있으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10808].content
   limit: do 120 znaków
   EN: When targeted by an attack, use a Defense Skill if either adjacent ally has 35 or less SP
   PL: Używa obrony, gdy jest atakowany, a któryś z sąsiednich sojuszników ma Poczytalność najwyżej 35
963. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10811] — tekst] 속도가 가장 빠른 흑운회 아군 2명 중 체력 70% 이하이고 수비 위력 증가가 없는 아군이 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10811].content
   limit: do 180 znaków
   EN: Use a Defense Skill if either of the 2 Kurokumo Clan allies with the fastest Speed has 70% or less HP and no allies have Defense Power Up
   PL: Używa obrony, gdy wśród 2 najszybszych sojuszników z Klanu Kurokumo jest ktoś z HP najwyżej 70% i bez Wzrostu Mocy Obrony
964. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10815] — tekst] 체력 70% 이하인 아군이 있고 원호 방어가 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10815].content
   (powtórzenie elementu 959 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
965. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10911] — tekst] 공격받을 때, 출혈이 3 이상인 다른 아군이 있으면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10911].content
   limit: do 120 znaków
   EN: When attacked, use a Defense Skill if another ally has 3+ Bleed
   PL: Używa obrony, gdy jest atakowany, a inny sojusznik ma co najmniej 3 Krwawienia
966. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10917] — tekst] 본인이나 체력 비율이 가장 낮은 아군 2명 중 체력 70% 이하이고 보호막이 없는 대상이 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10917].content
   limit: do 160 znaków
   EN: Use a Defense Skill if this unit or either of the 2 allies with the lowest HP percentages has 70% or less HP and no Shield
   PL: Używa obrony, gdy on sam lub któryś z 2 sojuszników o najniższym procencie HP ma najwyżej 70% HP i nie ma Tarczy
967. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10410] — tekst] 공격받을 때, 반격으로 얻을 적안 또는 참회가 7 미만이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10410].content
   limit: do 180 znaków
   EN: When targeted by an attack, use a Defense Skill if this unit will gain fewer than 7 Red Eyes or Penitence this unit's Counter will grant
   PL: Używa obrony, gdy jest atakowany, a Czerwone Oczy lub Skrucha zyskiwane kontratakiem są poniżej 7
968. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11116] — tekst] 체력 70% 이하인 아군이 있고 원호 방어가 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11116].content
   (powtórzenie elementu 959 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
969. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10316] — tekst] 공격해 오는 적의 쐐기 - 싱클레어가 4 이상일 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10316].content
   limit: do 120 znaków
   EN: Use a Defense Skill if the attacking enemy has 4+ Wedge - Sinclair
   PL: Używa obrony, gdy atakujący wróg ma co najmniej 4 Klina - Sinclair
970. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11017] — tekst] 공격해 오는 적의 쐐기 - 돈키호테가 4 이상일 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11017].content
   limit: do 120 znaków
   EN: Use a Defense Skill if the attacking enemy has 4+ Wedge - Don Quixote
   PL: Używa obrony, gdy atakujący wróg ma co najmniej 4 Klina - Don Quixote
971. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10617] — tekst] 경청의 시간이 있으면 공격받을 때 수비 사용. 그 외에는 체력 70% 이하인 아군이 있고 원호 방어가 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10617].content
   limit: do 220 znaków
   EN: If this unit has Time to Listen, use a Defense Skill when targeted by an attack. Otherwise, use a Defense Skill if an ally has 70% HP or less and there is no Assist Defense
   PL: Gdy ma Czas Słuchania, używa obrony, będąc atakowanym. Poza tym używa obrony, gdy jest sojusznik z HP najwyżej 70% i nie ma Osłaniania
972. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10717] — tekst] 공격 받을 때, 자신의 체력이 50% 이상이면 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10717].content
   limit: do 120 znaków
   EN: When targeted by an attack, use a Defense Skill if this unit's HP is at 50%+
   PL: Używa obrony, gdy jest atakowany, a jego HP to co najmniej 50%
973. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_10117] — tekst] 공격해 오는 적에게 '규칙: 수비 스킬 지정 금지'가 있을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10117].content
   limit: do 120 znaków
   EN: Use a Defense Skill if the attacking enemy has "Rule: Targeting Defense Skills Prohibited"
   PL: Używa obrony, gdy atakujący wróg ma ‘Zasada: zakaz wyznaczania umiejętności obronnej’
974. [Wydarzenia i Przepustka [limtochess_defense_identity_condition_11217] — tekst] 이어진 실을 보유한 아군이 없을 때 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_11217].content
   limit: do 120 znaków
   EN: Use a Defense Skill if no ally has Thread Tether
   PL: Używa obrony, gdy żaden sojusznik nie ma Połączonej Nici
975. [Wydarzenia i Przepustka [limtochess_defense_identity_retreat_support] — tekst] 이스마엘의 지원 효과로 퇴각이 가능할 때
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_retreat_support].content
   limit: do 120 znaków
   EN: When Retreat is available through Ishmael's Support effect
   PL: Gdy dzięki wsparciu Ishmael możliwy jest odwrót
976. [Wydarzenia i Przepustka [limtochess_defense_identity_fallback] — tekst] 이 인격의 고유 조건이 충족될 때
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_fallback].content
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
977. [Wydarzenia i Przepustka [limtochess_event_choice_tag_gain] — tekst] 획득
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_choice_tag_gain].content
   limit: do 120 znaków
   EN: Acquire
   PL: Pozyskanie
978. [Wydarzenia i Przepustka [limtochess_event_choice_tag_cost] — tekst] 대가
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_choice_tag_cost].content
   limit: do 120 znaków
   EN: Consequence
   PL: Koszt
979. [Wydarzenia i Przepustka [limtochess_buildpower_band_low] — tekst] 주의
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_band_low].content
   limit: do 120 znaków
   EN: Risky
   PL: Uwaga
980. [Wydarzenia i Przepustka [limtochess_buildpower_band_fit] — tekst] 적정
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_band_fit].content
   limit: do 120 znaków
   EN: Fair
   PL: Odpowiednia
981. [Wydarzenia i Przepustka [limtochess_buildpower_band_high] — tekst] 여유
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_band_high].content
   limit: do 120 znaków
   EN: Easy
   PL: Niskie
982. [Wydarzenia i Przepustka [limtochess_buildpower_penalty_hint] — tekst] 패널티 상세 확인
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_penalty_hint].content
   limit: do 120 znaków
   EN: View Penalty Details
   PL: Sprawdź szczegóły kary
983. [Wydarzenia i Przepustka [limtochess_buildpower_range] — tekst] {0}~{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_range].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}~{1}
   PL: {0}~{1}
984. [Wydarzenia i Przepustka [limtochess_packselect_cap_title] — tekst] 편성 인원 가득 참
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_cap_title].content
   (powtórzenie elementu 190 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
985. [Wydarzenia i Przepustka [limtochess_packselect_cap_desc] — tekst] 선택 시 기존 인격 1명을 제외합니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_cap_desc].content
   limit: do 120 znaków
   EN: Must remove 1 ID from Team to recruit
   PL: Wybór usunie 1 dotychczasową Tożsamość
986. [Wydarzenia i Przepustka [limtochess_egoreplace_sync_label] — tekst] 환상 해석
   źródło: LimtochessUI.json :: dataList[id=limtochess_egoreplace_sync_label].content
   limit: do 120 znaków
   EN: Threadspinning
   PL: Interpretacja Anomalii
987. [Wydarzenia i Przepustka [limtochess_report_to_formation_retry] — tekst] 편성을 변경하여 재도전
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_to_formation_retry].content
   limit: do 120 znaków
   EN: Change Team and Retry
   PL: Zmień skład i spróbuj ponownie
988. [Wydarzenia i Przepustka [limtochess_rest_generic_short] — tekst] 범용 조각이 부족합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_generic_short].content
   limit: do 120 znaków
   EN: Not enough Universal Slivers.
   PL: Za mało uniwersalnych odłamków.
989. [Wydarzenia i Przepustka [limtochess_lobby_run_level] — tekst] 인격 레벨 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_lobby_run_level].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Identity Level {0}
   PL: Poziom Tożsamości {0}
990. [Wydarzenia i Przepustka [limtochess_packselect_boss_reward] — tekst] 보스 클리어 보상
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_boss_reward].content
   limit: do 120 znaków
   EN: Boss Clear Reward
   PL: Nagroda za pokonanie bossa
991. [Wydarzenia i Przepustka [limtochess_packselect_slot_reroll_identity] — tekst] 새로고침
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_slot_reroll_identity].content
   limit: do 120 znaków
   EN: Reshuffle
   PL: Odśwież
992. [Wydarzenia i Przepustka [limtochess_packselect_slot_reroll_ego] — tekst] 새로고침
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_slot_reroll_ego].content
   (powtórzenie elementu 991 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
993. [Wydarzenia i Przepustka [limtochess_packselect_slot_reroll_used] — tekst] 새로고침 완료
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_slot_reroll_used].content
   (powtórzenie elementu 106 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
994. [Wydarzenia i Przepustka [limtochess_packselect_sync_keep] — tekst] 동기화 {0}단계 유지
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_sync_keep].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Keep Uptie Tier {0}
   PL: Synchronizacja zostaje: {0}. stopień
995. [Wydarzenia i Przepustka [limtochess_roominfo_list_event_skip_head] — tekst] 선택하지 않을 때
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_list_event_skip_head].content
   limit: do 120 znaków
   EN: If no choice is made
   PL: Gdy nie wybierzesz
996. [Wydarzenia i Przepustka [limtochess_packselect_title_event_reward] — tekst] 이벤트 보상
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_title_event_reward].content
   limit: do 120 znaków
   EN: Event Reward
   PL: Nagroda za wydarzenie
997. [Wydarzenia i Przepustka [limtochess_ink_start_reroll_caption] — tekst] 남은 횟수
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_reroll_caption].content
   limit: do 120 znaków
   EN: Reshuffles Left
   PL: Pozostałe kontynuacje
998. [Wydarzenia i Przepustka [limtochess_packselect_title_normal_reward] — tekst] 일반 전투 클리어 보상
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_title_normal_reward].content
   limit: do 120 znaków
   EN: Regular Encounter Clear Reward
   PL: Nagroda za wygraną zwykłą walkę
999. [Wydarzenia i Przepustka [limtochess_packselect_title_elite_reward] — tekst] 정예 전투 클리어 보상
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_title_elite_reward].content
   limit: do 120 znaków
   EN: Elite Encounter Clear Reward
   PL: Nagroda za wygraną walkę elitarną
1000. [Wydarzenia i Przepustka [limtochess_part_focus_6011_pole_broken] — tekst] 전봇대 파괴
   źródło: LimtochessUI.json :: dataList[id=limtochess_part_focus_6011_pole_broken].content
   limit: do 120 znaków
   EN: Telepole Destroyed
   PL: Słup telegraficzny zniszczony
1001. [Wydarzenia i Przepustka [limtochess_part_focus_6011_pole_failed] — tekst] 전봇대 파괴 실패
   źródło: LimtochessUI.json :: dataList[id=limtochess_part_focus_6011_pole_failed].content
   limit: do 120 znaków
   EN: Failed to Destroy Telepole
   PL: Nie udało się zniszczyć słupa telegraficznego
1002. [Wydarzenia i Przepustka [limtochess_part_focus_6011_pole_imminent] — tekst] 적뢰 발동 임박
   źródło: LimtochessUI.json :: dataList[id=limtochess_part_focus_6011_pole_imminent].content
   limit: do 120 znaków
   EN: Red Bolts Imminent
   PL: Czerwone pioruny tuż-tuż
1003. [Wydarzenia i Przepustka [limtochess_report_axis_round] — tekst] T{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_axis_round].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: T{0}
   PL: T{0}
1004. [Wydarzenia i Przepustka [limtochess_packselect_toggle_replace_identity] — tekst] 인격 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_replace_identity].content
   limit: do 120 znaków
   EN: Replace ID
   PL: Wymiana Tożsamości
1005. [Wydarzenia i Przepustka [limtochess_packselect_toggle_replace_ego] — tekst] E.G.O 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_replace_ego].content
   (powtórzenie elementu 180 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1006. [Wydarzenia i Przepustka [limtochess_ink_start_ego_resource_help] — tekst] E.G.O 자원은 다음 전투로 이월되지 않으며, 전투를 시작할 때마다 현재 편성에 따라 E.G.O 자원을 얻고 전투를 진행합니다.\n\nE.G.O 자원의 획득량은 편성한 인격 전원(대기 포함)의 스킬을 속성별로 센 수의 절반(소수점 버림)입니다.\n· 스킬 1·2·3은 각각 3·2·1개로 셉니다.\n· 수비 스킬은 세지 않습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_resource_help].content
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: E.G.O resources do not carry over between battles. At the start of each battle, you gain E.G.O resources based on your current team.\n\nFor each Affinity, you gain half the total Skill count of that Affinity across all Identities in your formation, including Backup Identities (rounded down).\n · Skill 1, Skill 2, and Skill 3 count as 3, 2, and 1, respectively.\n · Defense Skills do not count.
   PL: Zasoby E.G.O nie przechodzą do następnej walki. Na początku każdej walki otrzymujesz zasoby E.G.O zależne od obecnego składu i z nimi walczysz.\n\nIlość zasobów E.G.O to połowa (z zaokrągleniem w dół) liczby umiejętności wszystkich Tożsamości w składzie (także rezerwowych), liczonych według Grzechów.\n· Umiejętności 1, 2 i 3 liczą się odpowiednio za 3, 2 i 1.\n· Umiejętności obronne się nie liczą.
1007. [Wydarzenia i Przepustka [limtochess_pass_weekly_max_limit] — tekst] 주간 획득 한도
   źródło: LimtochessUI.json :: dataList[id=limtochess_pass_weekly_max_limit].content
   limit: do 120 znaków
   EN: Weekly Pass EXP Limit
   PL: Tygodniowy limit zdobywania
1008. [Wydarzenia i Przepustka [limtochess_beta_desc_at_all] — tekst] ※ BETA — 베타 기간 중에는 도상구축의 진행 방식과 화면이 달라질 수 있습니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_beta_desc_at_all].content
   (powtórzenie elementu 819 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1009. [Wydarzenia i Przepustka [limtochess_buildpower_line_change] — tekst] 구축력 {0} → {1} ({2})
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_line_change].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Craftpower {0} → {1} ({2})
   PL: Siła budowy {0} → {1} ({2})
1010. [Wydarzenia i Przepustka [limtochess_buildpower_line_range] — tekst] 구축력 {0} → {1} ~ {2}
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_line_range].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Craftpower {0} → {1} ~ {2}
   PL: Siła budowy {0} → {1} ~ {2}
1011. [Wydarzenia i Przepustka [limtochess_buildpower_roster_drop] — tekst] 제외 시 구축력 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_roster_drop].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Craftpower if removed: {0}
   PL: Po usunięciu: siła budowy {0}
1012. [Wydarzenia i Przepustka [limtochess_buildpower_roster_result_pending] — tekst] 구축력 영입 후 {0} → 제외 후 ?
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_roster_result_pending].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Craftpower: {0} after recruitment → ? after removal
   PL: Siła budowy po werbunku {0} → po usunięciu ?
1013. [Wydarzenia i Przepustka [limtochess_buildpower_roster_result] — tekst] 구축력 영입 후 {0} → 제외 후 {1} ({2})
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_roster_result].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Craftpower: {0} after recruitment → {1} after removal ({2})
   PL: Siła budowy po werbunku {0} → po usunięciu {1} ({2})
1014. [Wydarzenia i Przepustka [limtochess_buildpower_roster_now] — tekst] 지금 {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_buildpower_roster_now].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Current: {0}
   PL: Teraz {0}
1015. [Wydarzenia i Przepustka [limtochess_event_effect_final_boss_weakness] — tekst] 최종 보스 → {0} {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_final_boss_weakness].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Final Boss → {0} {1}
   PL: Ostatni boss → {0} {1}
1016. [Wydarzenia i Przepustka [limtochess_event_boss_hidden_name] — tekst] ???
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_hidden_name].content
   limit: do 120 znaków
   EN: ???
   PL: ???
1017. [Wydarzenia i Przepustka [limtochess_event_boss_weakness_jun] — tekst] [권장 속성 : 참격·탐식·오만]
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_weakness_jun].content
   limit: do 120 znaków
   EN: [Recommended: Slash · Gluttony · Pride]
   PL: [Zalecane: Cięcie · Obżarstwo · Pycha]
1018. [Wydarzenia i Przepustka [limtochess_event_boss_weakness_ricardo] — tekst] [권장 속성 : 타격·나태·질투]
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_weakness_ricardo].content
   limit: do 120 znaków
   EN: [Recommended: Blunt · Sloth · Envy]
   PL: [Zalecane: Uderzenie · Lenistwo · Zazdrość]
1019. [Wydarzenia i Przepustka [limtochess_event_boss_weakness_cleaners] — tekst] [권장 속성 : 관통·색욕·오만]
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_weakness_cleaners].content
   limit: do 120 znaków
   EN: [Recommended: Pierce · Lust · Pride]
   PL: [Zalecane: Przebicie · Żądza · Pycha]
1020. [Wydarzenia i Przepustka [limtochess_event_boss_weakness_alley] — tekst] [권장 속성 : 타격·나태·오만]
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_weakness_alley].content
   limit: do 120 znaków
   EN: [Recommended: Blunt · Sloth · Pride]
   PL: [Zalecane: Uderzenie · Lenistwo · Pycha]
1021. [Wydarzenia i Przepustka [limtochess_event_boss_weakness_blackcloud] — tekst] [권장 속성 : 참격·오만]
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_boss_weakness_blackcloud].content
   limit: do 120 znaków
   EN: [Recommended: Slash · Pride]
   PL: [Zalecane: Cięcie · Pycha]
1022. [Wydarzenia i Przepustka [limtochess_pass_level_up_popup_title] — tekst] 패스 레벨 상승
   źródło: LimtochessUI.json :: dataList[id=limtochess_pass_level_up_popup_title].content
   limit: do 120 znaków
   EN: Pass Level Up
   PL: Wzrost poziomu przepustki
1023. [Wydarzenia i Przepustka [limtochess_pass_level_up_popup_name] — tekst] 도상구축 패스
   źródło: LimtochessUI.json :: dataList[id=limtochess_pass_level_up_popup_name].content
   limit: do 120 znaków
   EN: Schemacraft Pass
   PL: Przepustka\nBudowy schematu

## Wydarzenia i Przepustka: SchemaCraftChoice
- plik gry: `SchemaCraftChoice.json`

1024. [Wydarzenia i Przepustka [schemacraft_choice_1_title] — tekst] 전당포
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_1_title].content
   limit: do 120 znaków
   EN: A Pawnshop
   PL: Lombard
1025. [Wydarzenia i Przepustka [schemacraft_choice_1_text] — tekst] 어중간한 비극과 빈곤으로는 아무도 전당포를 찾지 않지. 너저분하고 구차한 삶의 소음을 묵묵히 견뎌냈음에도, 미래에 걸었던 불투명한 기대마저 사라졌을 때. 사람들은 비로소, 가장 값진 과거를 내려놓으러 이곳으로 모여드는 거야. 양각으로 장식된 오른팔 의수, 어떤 곳으로 향할지 알 수 없는 기차표, 녹슬었지만 그 나름대로의 가치를 할 수 있을 것 같은 만년필 등이 진열되어 있어. 당신은 어색하게 주춤거리지만 주인은 그런 사람들 따위 수도 없이 보았다는 듯 고개도 들지 않고 물었지. '맡길 것?' 주머니를 뒤져 보던 당신은…
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_1_text].content
   limit: do 970 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You see, it takes more than a run of bad luck and an empty wallet for someone to step into a pawnshop willingly. People are more inclined to endure the shabby, wretched racket of "getting by" than one might think. ... Until even their faint hopes for tomorrow desert them.\nThat's when they start crowding this dingy place, ready to part with the most precious pieces of their past.\n\nOn the display, you see a prosthetic right arm adorned with raised patterns, a train ticket to who-knows-where, and a rusted fountain pen that still looks as though it might fetch something.\n\nYou linger awkwardly, but the owner has clearly seen your sort a thousand times before. Without so much as looking up, they ask, "So, what do you have?"\n\nYou rummage through your pockets and...
   PL: Po byle jaką tragedię i byle jaką biedę nikt nie zachodzi do lombardu. Dopiero gdy w milczeniu zniosło się cały ten niechlujny, żałosny zgiełk życia, a mimo to gaśnie nawet mętna nadzieja pokładana w przyszłości… dopiero wtedy ludzie schodzą się tutaj, by zostawić to, co mają najcenniejszego: swoją przeszłość. Na wystawie leżą proteza prawej ręki zdobiona płaskorzeźbą, bilet na pociąg jadący nie wiadomo dokąd i wieczne pióro, zardzewiałe, lecz chyba wciąż zdatne na swój sposób. Wahasz się niezręcznie w progu, a właściciel, jakby widział takich jak ty niezliczoną ilość razy, pyta, nawet nie podnosząc głowy: ‘Zastawia pan coś?’. Grzebiąc po kieszeniach, ty…
1026. [Wydarzenia i Przepustka [schemacraft_choice_1_option_a] — tekst] 가진 것들을 전부 올려놓았다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_1_option_a].content
   limit: do 120 znaków
   EN: Lay everything I have on the counter.
   PL: Wykładasz na ladę wszystko, co masz.
1027. [Wydarzenia i Przepustka [schemacraft_choice_1_option_b] — tekst] 제일 하찮은 것 하나만 내민다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_1_option_b].content
   limit: do 120 znaków
   EN: Offer only the least valuable thing I own.
   PL: Podajesz tylko to, co najmniej warte.
1028. [Wydarzenia i Przepustka [schemacraft_choice_1_skip] — tekst] 훑어오는 시선을 피해 달아난다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_1_skip].content
   limit: do 120 znaków
   EN: Turn away from that appraising gaze and make a run for it.
   PL: Uciekasz przed taksującym wzrokiem.
1029. [Wydarzenia i Przepustka [schemacraft_choice_2_title] — tekst] 대리시험
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_2_title].content
   limit: do 120 znaków
   EN: Stand-in Exam
   PL: Egzamin w zastępstwie
1030. [Wydarzenia i Przepustka [schemacraft_choice_2_text] — tekst] 골목에 모여 있던 사람들이 다가왔어. '알다시피 내일 있는 실기 시험은… 얼굴을 꼼꼼하게 확인하지 않아요' 당신들은 이들이 왜 이런 말을 늘어놓는지 이내 깨달았지. '그리고 우리 아이들은 아직 너무 어려요. 경험도 부족하죠' 곧이어 옆의 사람이 이어 말했어. '하지만 이번 달까지 자격증을 전부 따야 다음 달에 있는 입사 면접에서 가산점을 딸 수 있다던데…' 어떤 시험인지는 말해주지 않아. 하지만 당신들이라면 이들이 둥지 이주에 대한 발판을 마련하는 데 조금의 도움을 줄 수 있을지도 모르지.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_2_text].content
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You are approached by a group gathered in an alley.\n\n"You know, for tomorrow's practical exam... well, let's say they're not too particular about checking faces. \n\nIt doesn't take long for you to work out what they're getting at.\n\n"And my children are still so young. They just don't have much experience."\n\nSomeone beside them picks up the thread.\n\n"But we've heard that if they earn all their certifications by the end of this month, they'll get extra points at next month's job interviews..."\n\nNobody mentions what the exam is actually for. Still, perhaps people like you might be able to give these people a small leg up on their way to achieving that dream of Nest life?
   PL: Podchodzą do was ludzie zebrani w zaułku. ‘Jak wiecie, na jutrzejszym egzaminie praktycznym… nikt dokładnie nie sprawdza twarzy’. Szybko dociera do was, po co to wszystko mówią. ‘A nasze dzieci są jeszcze takie małe. I brakuje im doświadczenia’. Zaraz dorzuca ktoś stojący obok: ‘Ale podobno jeśli do końca tego miesiąca zdobędą wszystkie licencje, dostaną dodatkowe punkty na rozmowie o pracę w przyszłym miesiącu…’. Nie mówią, co to za egzamin. Być może jednak to właśnie wy możecie choć trochę pomóc im zdobyć punkt oparcia do przeprowadzki do Gniazda.
1031. [Wydarzenia i Przepustka [schemacraft_choice_2_option_a] — tekst] 수감자 하나만 보낸다. 내키지 않아 하는 기색이지만 어쩔 수 없지.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_2_option_a].content
   limit: do 120 znaków
   EN: Send one Sinner. They don't look happy about it, but someone has to do it.
   PL: Posyłacie jednego Grzesznika. Widać, że nie ma na to ochoty, ale trudno.
1032. [Wydarzenia i Przepustka [schemacraft_choice_2_option_b] — tekst] 제비뽑기를 통해 뽑힌 둘을 보낸다. 이로써 최대한 많은 합격자가 나올 수 있도록.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_2_option_b].content
   limit: do 130 znaków
   EN: Draw lots and send two Sinners. That should give as many applicants as possible a chance to pass.
   PL: Posyłacie dwóch wyłonionych w losowaniu. Niech zda jak najwięcej dzieci.
1033. [Wydarzenia i Przepustka [schemacraft_choice_2_skip] — tekst] 관여하지 않는다. 둥지로의 이주는 이렇게 쉽게 이뤄지는 게 아니다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_2_skip].content
   limit: do 120 znaków
   EN: Stay out of it. Moving into a Nest is never going to be that easy.
   PL: Nie mieszacie się. Przeprowadzka do Gniazda nie przychodzi tak łatwo.
1034. [Wydarzenia i Przepustka [schemacraft_choice_3_title] — tekst] 자리 없는 놀이터
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_3_title].content
   limit: do 120 znaków
   EN: An Overcrowded Playground
   PL: Plac zabaw bez miejsc
1035. [Wydarzenia i Przepustka [schemacraft_choice_3_text] — tekst] 이삿짐이 놓인 트럭이 좁은 골목을 비집고 들어오고 있어. 놀이터의 아이들은 일제히 고개를 돌리지만 반기는 얼굴은 하나도 없네. ‘하지만 이 놀이터는 이미 꽉 찼어. 빨간 그네에 여덟, 초록 그네에 다섯, 미끄럼틀에 열, 계단에 넷 하고 반, 시소에 열.’ 대장처럼 보이는 아이가 또박또박 말을 해. ‘그렇다면, 새로 오는 아이는 어디에 두지?’
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_3_text].content
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A moving truck loaded with someone's belongings squeezes into the narrow alley. Every child in the playground turns to look, but what a shame—not a single face lights up in welcome.\n\n"But the playground's already full. 8 on the red swings, 5 on the green ones, 10 on the slide, 4.5 on the steps, and 10 on the seesaw."\n\nThe child who seems to be in charge counts the kids off, each syllable crisp and clear.\n\n"Where are we even supposed to put the new kid?"
   PL: Ciężarówka z dobytkiem przeciska się przez wąski zaułek. Dzieci na placu zabaw jak na komendę odwracają głowy, ale ani jedna twarz nie jest przyjazna. ‘Ale ten plac jest już pełny. Na czerwonej huśtawce osiem, na zielonej pięć, na zjeżdżalni dziesięć, na schodkach cztery i pół, na równoważni dziesięć’. Dziecko, które wygląda na przywódcę, mówi wyraźnie, słowo po słowie: ‘To gdzie mamy wsadzić to nowe?’.
1036. [Wydarzenia i Przepustka [schemacraft_choice_3_option_a] — tekst] 모랫바닥. 늦게 온 아이가 있을 곳은 그곳밖에 없다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_3_option_a].content
   limit: do 120 znaków
   EN: On the sand. It's the only place left for a latecomer.
   PL: Na piasek. Dla spóźnionego nie ma innego miejsca.
1037. [Wydarzenia i Przepustka [schemacraft_choice_3_option_b] — tekst] 빨간 그네. 조금 더 비집고 끼워 넣는다면 가능할지도?
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_3_option_b].content
   limit: do 120 znaków
   EN: On the red swings. Maybe there's room to squeeze in just one more?
   PL: Na czerwoną huśtawkę. Może się zmieści, jak się jeszcze trochę ścisną?
1038. [Wydarzenia i Przepustka [schemacraft_choice_3_skip] — tekst] 셈에 끼지 않기로 했다. 아이들을 등지고 걸어간다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_3_skip].content
   limit: do 120 znaków
   EN: Stay out of the headcount. Turn my back on the children and walk away.
   PL: Nie bierzesz udziału w tym rachunku. Odwracasz się do dzieci plecami i odchodzisz.
1039. [Wydarzenia i Przepustka [schemacraft_choice_4_title] — tekst] 위조 명함
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_4_title].content
   limit: do 120 znaków
   EN: Counterfeit Business Card
   PL: Fałszywa wizytówka
1040. [Wydarzenia i Przepustka [schemacraft_choice_4_text] — tekst] ‘무엇이든 될 수 있지. 꿈도 못 꿔본 것들 전부’ 사연 있는 사람들을 수차례 상대해 보았는지 주인은 익숙하게 영업을 해. 거창한 말과는 달리 그자의 손에 들린 것은 몇 장의 명함들 뿐. ‘이 종이에서만큼은, 당신은 K사의 팀장이지. 5급 해결사 사무소의 대표도 될 수 있고. 단 단속반이 온다면, 이곳은 과일 가게가 되는 거고 지금의 당신이 사간 건 잘 익은 사과뿐이 될 테지만.’ 이 자가 교묘하게 만들어준 명함 한 장이면 당신은 누구든 될 수 있어.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_4_text].content
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "You could be anyone. Even someone you never dared to dream of being."\n\nThe owner runs through the pitch with the ease of someone who's heard more than a few hard-luck stories.\nFor all the grand promises, though, they're holding nothing more than a few business cards.\n\n"On this little piece of paper, at least, you're a team leader at K Corp. Or the director of a Grade 5 Fixer Office, if you prefer. Mind you, if the inspectors come knocking, this is a fruit shop, and all you've bought today is a nice, ripe apple."\n\nWith one of those artfully forged cards in hand... you could be anyone.
   PL: ‘Można być kim tylko się zechce. Nawet kimś, o kim się nie śniło’. Właściciel, który najwyraźniej miał już do czynienia z niejednym człowiekiem z przeszłością, zachwala towar z wprawą. Mimo szumnych słów w ręku trzyma tylko kilka wizytówek. ‘Na tym kawałku papieru jest pan kierownikiem zespołu w K Corp. Może pan też być szefem biura Fikserów 5. stopnia. Tyle że jak przyjdzie kontrola, zrobi się tu sklep z owocami, a pan kupił najwyżej dojrzałe jabłko’. Wystarczy jedna wizytówka, sprytnie przez niego spreparowana, i możesz być kimkolwiek.
1041. [Wydarzenia i Przepustka [schemacraft_choice_4_option_a] — tekst] 아무나 되어 본다. 지금의 나만 아니라면 누구든 상관없다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_4_option_a].content
   limit: do 120 znaków
   EN: Try being someone else. Anyone will do, so long as it isn't who I am now.
   PL: Zostać byle kim. Obojętne kim, byle nie tym, kim jesteś teraz.
1042. [Wydarzenia i Przepustka [schemacraft_choice_4_option_b] — tekst] 날개의 입사자가 되어 본다. 많은 이들의 부러움을 받게 될 테니.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_4_option_b].content
   limit: do 120 znaków
   EN: Become a new hire at a Wing. That should leave plenty of people green with envy.
   PL: Zostać pracownikiem któregoś ze Skrzydeł. Wielu będzie ci zazdrościć.
1043. [Wydarzenia i Przepustka [schemacraft_choice_4_skip] — tekst] 지금의 나에게 만족한다. 지금 이대로도 나쁘지 않은 인생이다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_4_skip].content
   limit: do 120 znaków
   EN: Stick with who I am. This life isn't so bad, all things considered.
   PL: Wystarczy ci to, kim jesteś. Takie życie też nie jest złe.
1044. [Wydarzenia i Przepustka [schemacraft_choice_5_title] — tekst] 넝마 언덕
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_5_title].content
   limit: do 120 znaków
   EN: A Hill of Rags
   PL: Wzgórze łachmanów
1045. [Wydarzenia i Przepustka [schemacraft_choice_5_text] — tekst] 혼잡스러운 시장 가판대 사이로 언덕 하나가 보여. 살펴보니 그것은 수많은 옷으로 쌓인 층들이야. 이곳의 모든 이들의 세탁물일지도 모르지. 구겨지고 주름지고 더럽고 냄새나는 경험들. 어쩌면 후일을 위해 한 벌 정도는 가져가 봐도 될지 몰라. 언젠가 우리들의 옷도 흐르고 흘러 이 언덕 아래에 쌓일 테니…
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_5_text].content
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Between the crowded market stalls, a hill rises into your view. You take a closer look, soon realizing that it contains layers upon layers of clothing; perhaps the whole town's laundry has found its way into the pile? It's their lives and experiences worn thin, creased, crumpled, filthy, reeking.\n\nMaybe it wouldn't hurt to take an outfit along, something to set aside for later. Our own clothes will find their way down to the foot of this hill one day...
   PL: Między stoiskami rozgardiaszu na targu widać wzgórze. Przy bliższych oględzinach okazuje się warstwami niezliczonych ubrań. Może to pranie wszystkich tutejszych ludzi. Pomięte, pogniecione, brudne, cuchnące przeżycia. Kto wie, może warto na potem zabrać choć jeden komplet. Kiedyś przecież i nasze ubrania, płynąc z prądem, wylądują na spodzie tego wzgórza…
1046. [Wydarzenia i Przepustka [schemacraft_choice_5_option_a] — tekst] 정장 한 벌을 가져간다. 좀 더 헹구고 다림질을 한다면 꽤나 그럴듯해 보일지도 모른다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_5_option_a].content
   limit: do 120 znaków
   EN: Take a suit. Another rinse and a good ironing might make it look presentable enough.
   PL: Bierzesz garnitur. Po porządnym wypłukaniu i wyprasowaniu może wyglądać całkiem przyzwoicie.
1047. [Wydarzenia i Przepustka [schemacraft_choice_5_option_b] — tekst] 무언가의 가죽 하나를 가져간다. 이곳을 돌아다니다 보면 가끔은 인간처럼 보이지 않아야 할 때가 찾아올 수 있기에.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_5_option_b].content
   limit: do 160 znaków
   EN: Take the hide of... something. Wandering these streets, there may come a time when looking human isn't such a good idea.
   PL: Bierzesz czyjąś skórę. Krążąc po tych stronach, czasem trafia się chwila, gdy lepiej nie wyglądać na człowieka.
1048. [Wydarzenia i Przepustka [schemacraft_choice_5_skip] — tekst] 어떤 것도 가져가지 않는다. 지금 입은 것으로도 충분하다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_5_skip].content
   limit: do 120 znaków
   EN: Take nothing. What I'm wearing will do.
   PL: Niczego nie bierzesz. To, co masz na sobie, w zupełności wystarczy.
1049. [Wydarzenia i Przepustka [schemacraft_choice_6_title] — tekst] 아무도 없는 정류장
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_6_title].content
   limit: do 120 znaków
   EN: An Empty Bus Stop
   PL: Pusty przystanek
1050. [Wydarzenia i Przepustka [schemacraft_choice_6_text] — tekst] 인적이 끊긴 정류장. 어디로 가는지도 어디서 왔는지도 모를 버스가 당신 앞에 멈춰섰어. 기다려온 시간에 보답하듯, 버스는 경적 한 번 울리지 않고 당신을 기다리지. 그러나 기다림은 오래지 않을 거야. 밤이 온 뒤에도, 뒷골목에는 한 번 더 밤이 찾아오기에… 서둘러 귀로를 정해야만 하겠지.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_6_text].content
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You find yourself at a bus stop, not a soul to be seen.\nA bus from nowhere pulls up in front of you; you have no idea where it's going.\nAs though returning the favor for all the time you've spent waiting, it waits patiently without so much as a honk.\nBut it won't wait for you forever.\nEven after night has fallen, the Backstreets have another night in store, after all...\nYou'd better decide how you're getting home, and quickly.
   PL: Przystanek, na którym nie ma żywej duszy. Autobus, o którym nie wiadomo, dokąd jedzie ani skąd przybył, zatrzymał się przed tobą. Jakby chciał wynagrodzić długie czekanie, czeka na ciebie, ani razu nie trąbiąc. Nie będzie jednak czekał długo. Bo w Zaułkach po nocy przychodzi jeszcze jedna noc… Trzeba czym prędzej wybrać drogę powrotną.
1051. [Wydarzenia i Przepustka [schemacraft_choice_6_option_a] — tekst] 버스에 탑승한다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_6_option_a].content
   limit: do 120 znaków
   EN: Get on the bus.
   PL: Wsiadasz do autobusu.
1052. [Wydarzenia i Przepustka [schemacraft_choice_6_option_b] — tekst] 기억하는 방향으로 걸어간다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_6_option_b].content
   limit: do 120 znaków
   EN: Head off on foot, following the way I remember.
   PL: Idziesz w stronę, którą pamiętasz.
1053. [Wydarzenia i Przepustka [schemacraft_choice_6_skip] — tekst] 버스를 보내고 정류장에 남는다. 다음 차가 오기는 할까.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_6_skip].content
   limit: do 120 znaków
   EN: Let the bus go and stay at the stop. But will there even be another one?
   PL: Puszczasz autobus i zostajesz na przystanku. Ciekawe, czy przyjedzie następny.
1054. [Wydarzenia i Przepustka [schemacraft_choice_7_title] — tekst] 백야
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_7_title].content
   limit: do 120 znaków
   EN: White Nights
   PL: Biała noc
1055. [Wydarzenia i Przepustka [schemacraft_choice_7_text] — tekst] 빽빽한 건물들의 틈 사이로, 환한 빛이 솟구쳐 오르고 있어. 밤이라는 것이 세상에서 사라진 것처럼, 온 세상이 밝아지지. 뒷골목의 사람들이 하나둘 고개를 들어 하늘을 바라봐. 그 따사로운 빛 아래서, 당신은…
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_7_text].content
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You see a brilliant pillar of light shooting up to the sky, its rays cutting through the gaps between the tightly packed buildings. Your whole world lights up, as though night itself has ceased to exist.\nOne by one, the people of the Backstreets lift their heads toward the sky.\nBeneath that gentle, warm light, you...
   PL: Ze szczelin między stłoczonymi budynkami tryska jasne światło. Cały świat rozjaśnia się, jakby noc zniknęła z niego na zawsze. Ludzie w Zaułkach jeden po drugim unoszą głowy i patrzą w niebo. A ty, w tym ciepłym blasku…
1056. [Wydarzenia i Przepustka [schemacraft_choice_7_option_a] — tekst] 사람들과 함께 하늘을 올려다본다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_7_option_a].content
   limit: do 120 znaków
   EN: Look up at the sky with everyone else.
   PL: Razem z innymi spoglądasz w niebo.
1057. [Wydarzenia i Przepustka [schemacraft_choice_7_option_b] — tekst] 도로 위 난반사된 빛을 내려다본다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_7_option_b].content
   limit: do 120 znaków
   EN: Look down at the light scattering across the uneven pavement.
   PL: Spoglądasz w dół na światło rozproszone po bruku.
1058. [Wydarzenia i Przepustka [schemacraft_choice_7_skip] — tekst] 그냥 눈을 질끈 감는다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_7_skip].content
   limit: do 120 znaków
   EN: Just squeeze my eyes shut.
   PL: Po prostu mocno zaciskasz powieki.
1059. [Wydarzenia i Przepustka [schemacraft_choice_8_title] — tekst] 소문으로 가득찬 벽
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_8_title].content
   limit: do 120 znaków
   EN: A Wall Full of Rumors
   PL: Ściana pełna pogłosek
1060. [Wydarzenia i Przepustka [schemacraft_choice_8_text] — tekst] 자질구레한 심부름부터 탐사와 청부살인까지. 해결사를 찾는 의뢰는 언제나 끊이질 않나봐. 의뢰의 대가는 표면적으로나마 모두 합당해 보여. 무엇을 맡고, 무엇을 외면할지는 스스로의 선택에 달려있을 거야
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_8_text].content
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: From petty errands to expeditions and contract killings, there's never a shortage of work for a Fixer, is there?\nThe pay for each job looks fair enough. On paper, at least.\nBut which will you take, and which will you turn a blind eye to? The choice is yours.
   PL: Od drobnych sprawunków po ekspedycje i zabójstwa na zlecenie. Zleceń dla Fikserów najwyraźniej nigdy nie brakuje. Zapłata, przynajmniej na pozór, zawsze wydaje się uczciwa. Czego się podjąć, a od czego odwrócić wzrok, zależy już tylko od ciebie.
1061. [Wydarzenia i Przepustka [schemacraft_choice_8_option_a] — tekst] 도시 괴담. 항상 해오던 의뢰를 맡는다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_8_option_a].content
   limit: do 120 znaków
   EN: Urban Myth. Take on the sort of job that's familiar enough.
   PL: Plotka Miasta. Bierzesz zlecenie, jakich zawsze się podejmujesz.
1062. [Wydarzenia i Przepustka [schemacraft_choice_8_option_b] — tekst] 돈이 될만한 뜬소문을 쫓는다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_8_option_b].content
   limit: do 120 znaków
   EN: Follow a Canard that might turn a profit.
   PL: Gonisz za pogłoską, na której da się zarobić.
1063. [Wydarzenia i Przepustka [schemacraft_choice_8_option_c] — tekst] 도시 전설. 막대한 보수가 걸린 의뢰를 맡는다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_8_option_c].content
   limit: do 120 znaków
   EN: Urban Legend. Take on a job that offers a hefty payout.
   PL: Legenda Miasta. Bierzesz zlecenie z ogromną zapłatą.
1064. [Wydarzenia i Przepustka [schemacraft_choice_8_skip] — tekst] 의뢰를 받지 않는다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_8_skip].content
   limit: do 120 znaków
   EN: Take none of the contracts.
   PL: Nie przyjmujesz żadnego zlecenia.
1065. [Wydarzenia i Przepustka [schemacraft_choice_201_title] — tekst] 익숙하면서 낯선 골목
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_title].content
   limit: do 120 znaków
   EN: Familiar Yet Unknown Alleyways
   PL: Znajomy i obcy zaułek
1066. [Wydarzenia i Przepustka [schemacraft_choice_201_text] — tekst] 미로 같은 골목이 이어지고 있어. 이 뒷골목은 기억하고 있는 그 어떤 곳의 골목과도 닮아있으며 동시에 낯설지. 걷고 또 걸어도 끝을 알 수 없는 골목을 걷다 문득 당신의 관심을 끌고 있는 것이 무엇인지를 알아챘어. 그것은…
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_text].content
   limit: do 440 znaków
   EN: The labyrinthine network of alleyways winds on, one turn after another. These Backstreets resemble every alley you can remember, yet somehow none of them feel familiar. You keep walking, turn after turn, but there's no end in sight. Then, all at once, a sudden realization comes to you: this odd feeling that's been tugging at your attention is...
   PL: Ciągnie się labirynt zaułków. Te Zaułki przypominają wszystkie, jakie pamiętasz, a zarazem są obce. Idziesz i idziesz, a końca nie widać, i nagle uświadamiasz sobie, co przykuło twoją uwagę. To…
1067. [Wydarzenia i Przepustka [schemacraft_choice_201_option_a] — tekst] 어두워진 주변이다. 단말기를 꺼내 시간을 살펴보자.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_option_a].content
   limit: do 120 znaków
   EN: The darkness closing in around me. Better take out my PDA and check the time.
   PL: Ściemniało się wokoło. Wyciągasz terminal i sprawdzasz godzinę.
1068. [Wydarzenia i Przepustka [schemacraft_choice_201_option_a_desc] — tekst] 3시 13분. 뒷골목에 밤이 내리면 그들이 찾아온다. 해가 오르면 그 어떠한 흔적도 남지 않도록.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_option_a_desc].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 3:13 AM.\nWhen the "Night" falls on the Backstreets, they come.\nCome sunrise, there won't be a trace of anything left behind.
   PL: 3:13. Gdy na Zaułki spada noc, przychodzą oni. Żeby przed wschodem słońca nie został żaden ślad.
1069. [Wydarzenia i Przepustka [schemacraft_choice_201_option_b] — tekst] 어딘가에서 나는 음악소리였다. 흥겨운 박자다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_option_b].content
   limit: do 120 znaków
   EN: Music drifting from somewhere. It's got a catchy beat.
   PL: Muzyka dobiegająca skądś z oddali. Skoczny rytm.
1070. [Wydarzenia i Przepustka [schemacraft_choice_201_option_b_desc] — tekst] 잘그락거리는 사슬 소리. 과시하는 듯한 웃음 소리. 그래. 중지는 잊는 법이 없다. 그들에게 원한을 산 이상, 언제까지나 도망자 신세일 수밖에 없다. 결국은 어느 골목 어귀에서 그들과 마주치고 말 테니까.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_option_b_desc].content
   limit: do 280 znaków
   EN: Clinking chains. Boisterous guffaw. Right, the Middle never forgets. Once you're in their bad books, you'll be on the run for the rest of your life... only to inevitably find them waiting at the mouth of some alleyway.
   PL: Brzęk łańcuchów. Śmiech jakby na pokaz. Tak. Środkowy Palec nie zapomina. Kto raz ściągnął na siebie ich urazę, na zawsze zostaje zbiegiem. Bo w końcu i tak natknie się na nich u wylotu któregoś zaułka.
1071. [Wydarzenia i Przepustka [schemacraft_choice_201_option_c] — tekst] 무언가가 짖고 있는 소리였다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_option_c].content
   limit: do 120 znaków
   EN: The sound of something barking...
   PL: Coś szczekało.
1072. [Wydarzenia i Przepustka [schemacraft_choice_201_option_c_desc] — tekst] 한 마리가 짖기 시작하자 이내 모든 골목 전체가 따라짖는 소리로 가득찼다. 발이 네개 있는 것들이 골목을 기어다니며 무엇을 지키는지도 모른 채 울부짖는다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_option_c_desc].content
   limit: do 240 znaków
   EN: One starts barking, and soon every alley is barking in tandem. The four-legged things crawl on these streets, howling into the air without even figuring out what they are meant to guard.
   PL: Ledwie jedno zaczęło ujadać, a już całe Zaułki wypełniło szczekanie. Czworonożne stworzenia pełzają po zaułkach i wyją, nie wiedząc nawet, czego pilnują.
1073. [Wydarzenia i Przepustka [schemacraft_choice_201_option_d] — tekst] 관심이 별로 생기지 않는다. 앞으로 계속 걸어간다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_option_d].content
   limit: do 120 znaków
   EN: Nothing worth stopping for. Keep walking.
   PL: Niespecjalnie cię to ciekawi. Idziesz dalej.
1074. [Wydarzenia i Przepustka [schemacraft_choice_201_option_d_desc] — tekst] 앞으로 계속 걸어가기로 했다. 내가 기다리고 있는 것은 이 골목에선 없을지도 모른다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_option_d_desc].content
   limit: do 120 znaków
   EN: I decide to keep moving. What I'm waiting for might not be in this alley at all.
   PL: Postanawiasz iść dalej. To, na co czekam, może wcale nie być w tym zaułku.
1075. [Wydarzenia i Przepustka [schemacraft_choice_201_option_e] — tekst] 의미없는 것이다. 더 이상 아무것도 신경쓰고 싶지 않았다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_option_e].content
   limit: do 120 znaków
   EN: Nothing that matters. I don't want to care about anything anymore.
   PL: To bez znaczenia. Nie chcesz się już niczym przejmować.
1076. [Wydarzenia i Przepustka [schemacraft_choice_201_option_e_desc] — tekst] 어떤 것이든 별로 궁금하지 않았다. 기척은 이내 잦아들 것이다. 그리고 또 다시 새로운 기척으로 채워지겠지.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_201_option_e_desc].content
   limit: do 180 znaków
   EN: Whatever it is, I have no desire to find out. Soon, those stirrings will die away. Then something else will come along to fill the silence.
   PL: Cokolwiek to było, niezbyt cię ciekawiło. Szmery wkrótce ucichną. A potem znów zastąpią je nowe.
1077. [Wydarzenia i Przepustka [schemacraft_choice_202_title] — tekst] 검은 구름
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_202_title].content
   limit: do 120 znaków
   EN: Dark Cloud
   PL: Czarna Chmura
1078. [Wydarzenia i Przepustka [schemacraft_choice_202_text] — tekst] 미로 같은 골목의 끝에서, 텅빈 공터에 발을 들였어. 이 뒷골목은 기억하고 있는 그 어떤 곳의 골목과도 달라 낯설고, 동시에 무관심하지. 그렇기에 기억을 종이 삼아, 그 위로 뒷골목의 삶을 마음대로 그려 봐도 될 거야. 진위도 가리지 않고, 허실도 구분하지 않고… 그렇게 거리의 무관심이 달갑지 않은 관심으로 변하는 순간. 생각에서 피어난 검은 구름이 골목을 따라 길게 드리웠어
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_202_text].content
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You wander into the cul-de-sac of some labyrinthine network of alleyways.\nThis Backstreets you've stepped into is unlike any street you've walked before; it is at once unfamiliar and disinterested.\nWith nothing but your memories as drawing paper, you begin sketching the life in this Backstreets, caring little for what is true or false, what is weak or powerful...\nAs the disinterest of the streets turns into a specific, unwelcome interest, black clouds stretching from your thoughts cast shadows just as long and dark over the alleyway.
   PL: U kresu labiryntu zaułków wychodzisz na pusty plac. Te Zaułki nie przypominają żadnych, jakie pamiętasz, więc są obce, a przy tym obojętne. Możesz więc potraktować wspomnienia jak papier i dowolnie malować na nich życie Zaułków. Nie oddzielając prawdy od fałszu ani rzeczy od ułudy… Aż do chwili, gdy obojętność ulicy zmienia się w niechcianą uwagę. Czarna chmura, która wykwitła z twoich myśli, kładzie się długim cieniem wzdłuż zaułka.
1079. [Wydarzenia i Przepustka [schemacraft_choice_202_option_a] — tekst] 구름을 벤다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_202_option_a].content
   limit: do 120 znaków
   EN: Cut through the cumulus.
   PL: Rozcinasz chmurę.
1080. [Wydarzenia i Przepustka [schemacraft_choice_202_option_a_desc] — tekst] 동부십검. 검귀. 수라. 지옥의 문을 열어 처절히 경험했기에, 나는 그 이름을 가졌던 자들을 기억한다. 이곳에는…
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_202_option_a_desc].content
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ten Blades of the East. Blade Fiend. Ashura.\nEach warrior who held one of those titles has brought me again and again before the gates of hell, searing themselves deep into my memories with agony as their brand.\n\nHere awaits...
   PL: Dziesięć Ostrzy Wschodu. Upiory miecza. Asura. Otworzyłem bramy piekieł i doświadczyłem ich aż do trzewi, dlatego pamiętam tych, którzy nosili te imiona. Tutaj…
1081. [Wydarzenia i Przepustka [schemacraft_choice_202_option_c] — tekst] 구름을 피해 도망친다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_202_option_c].content
   limit: do 120 znaków
   EN: Flee from the cumulus.
   PL: Uciekasz przed chmurą.
1082. [Wydarzenia i Przepustka [schemacraft_choice_202_option_c_desc] — tekst] 구축한 세계에 반드시 발을 들이밀 필요는 없다.
   źródło: SchemaCraftChoice.json :: dataList[id=schemacraft_choice_202_option_c_desc].content
   limit: do 120 znaków
   EN: There is no need to step into the crafted world.
   PL: Do świata, który sam zbudowałeś, wcale nie trzeba wchodzić.
