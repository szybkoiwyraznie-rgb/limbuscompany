# Loch Lustra (Mirror Dungeon), Kolej Refrakcji (Refraction Railway) i pozostałe tryby (część a) — Limbus Company

Motywy pięter, wzmocnienia startowe, stacje Kolei Refrakcji, interfejs Lochu Lustra, Ekstrakcji Nici i ekspedycji.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Tryby lochów i Kolei Refrakcji: BossRaidUI-2
- plik gry: `BossRaidUI-2.json`

1. [Tryby lochów i Kolei Refrakcji [boss_raid_reward_ui_desc] — tekst] 사영전투][투전영사 클리어를 통해 <color=#f8c200>[익은 렌즈]</color>를 획득할 수 있습니다.\n\n<color=#f8c200>[익은 렌즈]</color>을 지불하여 다양한 보상을 얻을 수 있습니다.
   źródło: BossRaidUI-2.json :: dataList[id=boss_raid_reward_ui_desc].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: Clear Reflectrial][lairtcelfeR battles to earn <color=#f8c200>[Burnt-in Lens]</color>.\n\nSpend <color=#f8c200>[Burnt-in Lens]</color> to earn various rewards.
   PL: Zaliczaj walki Boju odbić][ićbdo jóB, by zdobywać <color=#f8c200>[Wypalone soczewki]</color>.\n\n<color=#f8c200>[Wypalone soczewki]</color> wymienisz na różne nagrody.
2. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_reward_button_label] — tekst] 교환 상점
   źródło: BossRaidUI-2.json :: dataList[id=boss_raid_ui_reward_button_label].content
   limit: do 120 znaków
   EN: Reward Exchange
   PL: Wymiana nagród
3. [Tryby lochów i Kolei Refrakcji [boss_raid_reward_ui_permanent_reward_tab_label] — tekst] 상시 보상
   źródło: BossRaidUI-2.json :: dataList[id=boss_raid_reward_ui_permanent_reward_tab_label].content
   limit: do 120 znaków
   EN: Standard Rewards
   PL: Nagrody stałe
4. [Tryby lochów i Kolei Refrakcji [boss_raid_reward_ui_limited_reward_tab_label] — tekst] 한정 보상
   źródło: BossRaidUI-2.json :: dataList[id=boss_raid_reward_ui_limited_reward_tab_label].content
   limit: do 120 znaków
   EN: Limited Rewards
   PL: Nagrody limitowane
5. [Tryby lochów i Kolei Refrakcji [boss_raid_reward_ui_event_item_count] — tekst] 보유 재화 수
   źródło: BossRaidUI-2.json :: dataList[id=boss_raid_reward_ui_event_item_count].content
   limit: do 120 znaków
   EN: Currency Owned
   PL: Posiadana waluta
6. [Tryby lochów i Kolei Refrakcji [boss_raid_10002_boss_title] — tekst] 중지 작은 형님 리카르도
   źródło: BossRaidUI-2.json :: dataList[id=boss_raid_10002_boss_title].content
   limit: do 120 znaków
   EN: Ricardo, Big Brother of the Middle
   PL: Ricardo, Starszy Brat Środkowego Palca
7. [Tryby lochów i Kolei Refrakcji [boss_raid_10002_banner_title] — tekst] 심야청소
   źródło: BossRaidUI-2.json :: dataList[id=boss_raid_10002_banner_title].content
   limit: do 120 znaków
   EN: Nocturnal Sweeping
   PL: Nocne zamiatanie
8. [Tryby lochów i Kolei Refrakcji [boss_raid_rule_popup_desc_10002] — tekst] - ‘사영전투][투전영사’는 <color=#ff0000>고난이도 콘텐츠</color>로,\n인격과 E.G.O를 권장 사양에 맞추어 <color=#ff0000>충분히 성장시킨 후 도전</color>하는 것을 권장드립니다.\n(※ 지원 인격은 사용할 수 없습니다.)\n\n- 보스 전투마다 특별한 효과가 반영됩니다.\n사영 효과는 모든 난이도, <color=#f8c200>고난은 Hard 난이도</color>에서만 적용됩니다.\n\n- 전투에서는 최대 <color=#f8c200>3개의 편성</color>을 순차적으로 사용할 수 있습니다.\n단, 이전 편성에 포함된 인격은 이후 편성에서 다시 사용할 수 없습니다.\n\n- 편성 하나당 최대 <color=#f8c200>12턴</color> 동안 전투를 진행할 수 있습니다.\n전투 진행 중 12턴이 넘거나 전투 종료를 선택하면\n보스의 페이즈와 체력, 정신력, 남은 E.G.O 자원이 저장되고\n다음 편성으로 이어서 진행할 수 있습니다.\n(※ 보스의 패턴, 보스 이외 적들의 체력과 정신력, 적들이 보유한 효과는 저장되지 않습니다.)\n\n- 두 번째 편성부터는 입장할 때 누적 턴수에 비례하여\n<color=#f8c200>시작 정신력이 증가</color>합니다 (※ 턴당 5).\n\n빼기 코인을 사용하는 인격의 경우에는 시작 정신력이 음수 값으로 적용됩니다 (※ 턴당 -5, 최소 -25).
   źródło: BossRaidUI-2.json :: dataList[id=boss_raid_rule_popup_desc_10002].content
   limit: do 1520 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, <color=#f8c200>, \n
   EN: - "Reflectrial][lairtcelfeR" is a <color=#ff0000>high-difficulty challenge</color>.\nLevel up and Uptie/Threadspin your Identities and E.G.O to <color=#ff0000>meet the recommended specs</color> before entering the battle.\n(※ Support Identities cannot be used.)\n\n- Each boss battle features unique effects.\n"Shade of Reflection" effects apply on all difficulties.\n<color=#f8c200>"Tribulation" effects apply on Hard Difficulty only.</color>\n\n- Reflectrial][lairtcelfeR battles <color=#f8c200>allow a maximum of 3 Team Loadouts</color> to be used in order.\nHowever, Identities assigned to a previous loadout cannot be reused in subsequent Loadouts.\n\n- <color=#f8c200>A 12-turn limit</color> is applied to each Team Loadout.\nExceeding 12 turns or opting to end the battle on your current loadout will save the state of battle progression (Boss Unit's Combat Phase, HP, and SP; as well as E.G.O Resources owned). You may continue progressing through the battle with the next loadout.'\n(※ The Boss unit's pattern, the non-Boss enemies' HP and SP, and status effects on enemies are not saved)\n\n- Starting from the second Loadout, <color=#f8c200>the starting SP of your team increases</color> upon entering the battle, based on the cumulative Turn count (※ 5 per turn).\n\nMinus Coin Identities start with negative SP numbers instead (※ -5 per turn, min -25).
   PL: - “Bój odbić][ićbdo jóB” to <color=#ff0000>treść o wysokim poziomie trudności</color>:\nzalecamy <color=#ff0000>najpierw dostatecznie rozwinąć</color> Tożsamości i E.G.O do zalecanych parametrów.\n(※ Nie można używać Tożsamości wsparcia.)\n\n- Każda walka z bossem ma własne efekty.\nEfekty Odbicia działają na wszystkich poziomach trudności, a <color=#f8c200>Trudy tylko na poziomie Hard</color>.\n\n- W walce można użyć po kolei maks. <color=#f8c200>3 składów</color>.\nTożsamości z wcześniejszego składu nie można użyć w kolejnych.\n\n- Każdy skład może walczyć maks. przez <color=#f8c200>12 tur</color>.\nPo przekroczeniu 12 tur lub wybraniu zakończenia walki\nzapisywane są faza, HP i Poczytalność bossa oraz pozostałe zasoby E.G.O,\na walkę można kontynuować kolejnym składem.\n(※ Wzorce bossa, HP i Poczytalność pozostałych wrogów oraz efekty wrogów nie są zapisywane.)\n\n- Od drugiego składu <color=#f8c200>początkowa Poczytalność rośnie</color> przy wejściu\nproporcjonalnie do łącznej liczby tur (※ 5 na turę).\n\nDla Tożsamości z Monetami Ujemnymi początkowa Poczytalność jest ujemna (※ -5 na turę, min. -25).
9. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_enter_battle_button_label_impossible] — tekst] 입장 불가
   źródło: BossRaidUI-2.json :: dataList[id=boss_raid_ui_enter_battle_button_label_impossible].content
   limit: do 120 znaków
   EN: Cannot Enter
   PL: Brak wejścia
10. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_tab_timer_label_event_finished] — tekst] 이벤트 종료
   źródło: BossRaidUI-2.json :: dataList[id=boss_raid_ui_tab_timer_label_event_finished].content
   limit: do 120 znaków
   EN: Event Closed
   PL: Wydarzenie zakończone

## Tryby lochów i Kolei Refrakcji: BossRaidUI-3
- plik gry: `BossRaidUI-3.json`

11. [Tryby lochów i Kolei Refrakcji [boss_raid_10003_boss_title] — tekst] 섬광 현상 - 임경업
   źródło: BossRaidUI-3.json :: dataList[id=boss_raid_10003_boss_title].content
   limit: do 120 znaków
   EN: Flash Phenomenon - Im Gyeong-eop
   PL: Zjawisko Błysku - Im Gyeong-eop
12. [Tryby lochów i Kolei Refrakcji [boss_raid_10003_banner_title] — tekst] 경험기억
   źródło: BossRaidUI-3.json :: dataList[id=boss_raid_10003_banner_title].content
   limit: do 120 znaków
   EN: Mnestic Experience
   PL: Pamięć doświadczeń
13. [Tryby lochów i Kolei Refrakcji [boss_raid_reward_ui_warning_10003] — tekst] <size=80%>※ 2026. 06. 18 12:00 ~ 2026. 07. 16 10:00 (KST) 총 4주 동안 보상을 수령할 수 있습니다.\n수령 기한이 지나면 보상을 획득할 수 없으니 주의하시길 바랍니다.</size>
   źródło: BossRaidUI-3.json :: dataList[id=boss_raid_reward_ui_warning_10003].content
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <size=80%>, </size>, \n
   EN: <size=80%>※ Reward claim period is open for a total of 4 weeks, from 2026. 06. 18 12:00 to 2026. 07. 16 10:00 (KST)\nPlease note that rewards cannot be claimed past the Reward claim period.</size>
   PL: <size=80%>※ Nagrody można odbierać przez 4 tygodnie: 2026. 06. 18 12:00 ~ 2026. 07. 16 10:00 (KST).\nPo tym terminie nie będzie można ich odebrać.</size>
14. [Tryby lochów i Kolei Refrakcji [boss_raid_rule_popup_desc_10003] — tekst] - ‘사영전투][투전영사’는 <color=#ff0000>고난이도 콘텐츠</color>로,\n인격과 E.G.O를 권장 사양에 맞추어 <color=#ff0000>충분히 성장시킨 후 도전</color>하는 것을 권장드립니다.\n(※ 지원 인격은 사용할 수 없습니다.)\n\n- 보스 전투마다 특별한 효과가 반영됩니다.\n사영 효과는 모든 난이도, <color=#f8c200>고난은 Hard 난이도</color>에서만 적용됩니다.\n\n- 전투에서는 최대 <color=#f8c200>3개의 편성</color>을 순차적으로 사용할 수 있습니다.\n단, 이전 편성에 포함된 인격은 이후 편성에서 다시 사용할 수 없습니다.\n\n- 편성 하나당 최대 <color=#f8c200>12턴</color> 동안 전투를 진행할 수 있습니다.\n전투 진행 중 12턴이 넘거나 전투 종료를 선택하면\n보스의 <color=#f8c200>페이즈, 패턴, 일부 보유 효과, 체력, 정신력, 남은 E.G.O 자원</color>이 저장되고\n다음 편성으로 이어서 진행할 수 있습니다.\n\n- 두 번째 편성부터는 입장할 때 누적 턴수에 비례하여\n<color=#f8c200>시작 정신력이 증가</color>합니다 (※ 턴당 5).\n\n빼기 코인을 사용하는 인격의 경우에는 시작 정신력이 음수 값으로 적용됩니다 (※ 턴당 -5, 최소 -25).
   źródło: BossRaidUI-3.json :: dataList[id=boss_raid_rule_popup_desc_10003].content
   limit: do 1420 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, <color=#f8c200>, \n
   EN: - "Reflectrial][lairtcelfeR" is a <color=#ff0000>high-difficulty challenge</color>.\nLevel up and Uptie/Threadspin your Identities and E.G.O to <color=#ff0000>meet the recommended specs</color> before entering the battle.\n(※ Support Identities cannot be used.)\n\n- Each boss battle features unique effects.\n"Shade of Reflection" effects apply on all difficulties.\n<color=#f8c200>"Tribulation" effects apply on Hard Difficulty only.</color>\n\n- Reflectrial][lairtcelfeR battles <color=#f8c200>allow a maximum of 3 Team Loadouts</color> to be used in order.\nHowever, Identities assigned to a previous loadout cannot be reused in subsequent Loadouts.\n\n- <color=#f8c200>A 12-turn limit</color> is applied to each Team Loadout.\nExceeding 12 turns or opting to end the battle on your current loadout will save the state of battle progression (Boss Unit's <color=#f8c200>Combat Phase, Pattern, certain owned Effects, HP and SP, and E.G.O Resources owned</color>). You may continue progressing through the battle with the next loadout.\n\n- Starting from the second Loadout, <color=#f8c200>the starting SP of your team increases</color> upon entering the battle, based on the cumulative Turn count (※ 5 per turn).\n\nMinus Coin Identities start with negative SP numbers instead (※ -5 per turn, min -25).
   PL: - “Bój odbić][ićbdo jóB” to <color=#ff0000>treść o wysokim poziomie trudności</color>:\nzalecamy <color=#ff0000>najpierw dostatecznie rozwinąć</color> Tożsamości i E.G.O do zalecanych parametrów.\n(※ Nie można używać Tożsamości wsparcia.)\n\n- Każda walka z bossem ma własne efekty.\nEfekty Odbicia działają na wszystkich poziomach trudności, a <color=#f8c200>Trudy tylko na poziomie Hard</color>.\n\n- W walce można użyć po kolei maks. <color=#f8c200>3 składów</color>.\nTożsamości z wcześniejszego składu nie można użyć w kolejnych.\n\n- Każdy skład może walczyć maks. przez <color=#f8c200>12 tur</color>.\nPo przekroczeniu 12 tur lub wybraniu zakończenia walki\nzapisywane są <color=#f8c200>faza, wzorzec, część efektów, HP i Poczytalność bossa oraz pozostałe zasoby E.G.O</color>,\na walkę można kontynuować kolejnym składem.\n\n- Od drugiego składu <color=#f8c200>początkowa Poczytalność rośnie</color> przy wejściu\nproporcjonalnie do łącznej liczby tur (※ 5 na turę).\n\nDla Tożsamości z Monetami Ujemnymi początkowa Poczytalność jest ujemna (※ -5 na turę, min. -25).
15. [Tryby lochów i Kolei Refrakcji [boss_raid_reward_ui_desc_10003] — tekst] 사영전투][투전영사 - 경험기억 클리어를 통해 <color=#f8c200>[풀린 필름]</color>을 획득할 수 있습니다.\n\n<color=#f8c200>[풀린 필름]</color>을 지불하여 다양한 보상을 얻을 수 있습니다.
   źródło: BossRaidUI-3.json :: dataList[id=boss_raid_reward_ui_desc_10003].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: Clear Reflectrial][lairtcelfeR battles to earn <color=#f8c200>[Unrolled Film]</color>.\n\nSpend <color=#f8c200>[Unrolled Film]</color> to earn various rewards.
   PL: Zalicz Bój odbić][ićbdo jóB - Pamięć doświadczeń, by zdobyć <color=#f8c200>[Rozwinięty film]</color>.\n\n<color=#f8c200>[Rozwinięty film]</color> wymienisz na różne nagrody.

## Tryby lochów i Kolei Refrakcji: BossRaidUI-4
- plik gry: `BossRaidUI-4.json`

16. [Tryby lochów i Kolei Refrakcji [boss_raid_10004_banner_title] — tekst] 삽시호
   źródło: BossRaidUI-4.json :: dataList[id=boss_raid_10004_banner_title].content
   limit: do 120 znaków
   EN: Chachihu
   PL: Chachihu
17. [Tryby lochów i Kolei Refrakcji [boss_raid_10004_boss_title] — tekst] 뇌횡
   źródło: BossRaidUI-4.json :: dataList[id=boss_raid_10004_boss_title].content
   limit: do 120 znaków
   EN: Lei Heng
   PL: Lei Heng
18. [Tryby lochów i Kolei Refrakcji [boss_raid_rule_popup_desc_10004] — tekst] - ‘사영전투][투전영사’는 <color=#ff0000>고난이도 콘텐츠</color>로,\n인격과 E.G.O를 권장 사양에 맞추어 <color=#ff0000>충분히 성장시킨 후 도전</color>하는 것을 권장드립니다.\n(※ 지원 인격은 사용할 수 없습니다.)\n\n- 보스 전투마다 특별한 효과가 반영됩니다.\n사영 효과는 모든 난이도, <color=#f8c200>고난은 Hard 난이도</color>에서만 적용됩니다.\n\n- 전투에서는 최대 <color=#f8c200>3개의 편성</color>을 순차적으로 사용할 수 있습니다.\n단, 이전 편성에 포함된 인격은 이후 편성에서 다시 사용할 수 없습니다.\n\n- 편성 하나당 최대 <color=#f8c200>12턴</color> 동안 전투를 진행할 수 있습니다.\n전투 진행 중 12턴이 넘거나 전투 종료를 선택하면\n보스의 페이즈와 체력, 정신력, 남은 E.G.O 자원이 저장되고\n다음 편성으로 이어서 진행할 수 있습니다.\n(※ 보스의 패턴, 보스 이외 적들의 체력과 정신력, 적들이 보유한 효과는 저장되지 않습니다.)\n\n- 두 번째 편성부터는 입장할 때 누적 턴수에 비례하여\n<color=#f8c200>시작 정신력이 증가</color>합니다 (※ 턴당 5).\n\n빼기 코인을 사용하는 인격의 경우에는 시작 정신력이 음수 값으로 적용됩니다 (※ 턴당 -5, 최소 -25).
   źródło: BossRaidUI-4.json :: dataList[id=boss_raid_rule_popup_desc_10004].content
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Tryby lochów i Kolei Refrakcji: BossRaidUI
- plik gry: `BossRaidUI.json`

19. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_check_reward] — tekst] 보상 확인
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_check_reward].content
   limit: do 120 znaków
   EN: Check Rewards
   PL: Sprawdź nagrody
20. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_battle_effect_button_label] — tekst] 적용 효과
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_battle_effect_button_label].content
   limit: do 120 znaków
   EN: Active Effects
   PL: Aktywne efekty
21. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_battle_rule_button_label] — tekst] 진행 방식
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_battle_rule_button_label].content
   limit: do 120 znaków
   EN: Progression
   PL: Przebieg
22. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_enter_battle_button_label] — tekst] 입장
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_enter_battle_button_label].content
   limit: do 120 znaków
   EN: Enter
   PL: Wejdź
23. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_give_up_button_label] — tekst] 진행 상황 초기화
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_give_up_button_label].content
   limit: do 120 znaków
   EN: Reset Progress
   PL: Zresetuj postęp
24. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_challenging_phase] — tekst] 도전 중 :: 페이즈 {0}
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_challenging_phase].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Trial in Progress :: Phase {0}
   PL: Trwa wyzwanie :: faza {0}
25. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_remain_hp] — tekst] 남은 체력
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_remain_hp].content
   limit: do 120 znaków
   EN: Remaining HP
   PL: Pozostałe HP
26. [Tryby lochów i Kolei Refrakcji [boss_raid_result_ui_result] — tekst] 전투 결과
   źródło: BossRaidUI.json :: dataList[id=boss_raid_result_ui_result].content
   limit: do 120 znaków
   EN: Battle Outcome
   PL: Wynik walki
27. [Tryby lochów i Kolei Refrakcji [boss_raid_result_ui_total_turn] — tekst] 누적 턴수
   źródło: BossRaidUI.json :: dataList[id=boss_raid_result_ui_total_turn].content
   limit: do 120 znaków
   EN: Total Turns
   PL: Łączna liczba tur
28. [Tryby lochów i Kolei Refrakcji [boss_raid_result_ui_statistics_button_label] — tekst] 상세 정보
   źródło: BossRaidUI.json :: dataList[id=boss_raid_result_ui_statistics_button_label].content
   limit: do 120 znaków
   EN: Details
   PL: Szczegóły
29. [Tryby lochów i Kolei Refrakcji [boss_raid_result_ui_party_formation] — tekst] 참여 편성
   źródło: BossRaidUI.json :: dataList[id=boss_raid_result_ui_party_formation].content
   limit: do 120 znaków
   EN: Teams Played
   PL: Użyte składy
30. [Tryby lochów i Kolei Refrakcji [boss_raid_result_ui_party_turn] — tekst] 턴수
   źródło: BossRaidUI.json :: dataList[id=boss_raid_result_ui_party_turn].content
   limit: do 120 znaków
   EN: Turn Count
   PL: Liczba tur
31. [Tryby lochów i Kolei Refrakcji [boss_raid_result_ui_party_give_damage] — tekst] 가한 피해량
   źródło: BossRaidUI.json :: dataList[id=boss_raid_result_ui_party_give_damage].content
   limit: do 120 znaków
   EN: Damage Dealt
   PL: Zadane obrażenia
32. [Tryby lochów i Kolei Refrakcji [boss_raid_result_ui_party_receive_damage] — tekst] 받은 피해량
   źródło: BossRaidUI.json :: dataList[id=boss_raid_result_ui_party_receive_damage].content
   limit: do 120 znaków
   EN: Damage Taken
   PL: Otrzymane obrażenia
33. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_total_turn] — tekst] 전체 누적 턴수
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_total_turn].content
   limit: do 120 znaków
   EN: Total Turns
   PL: Łączna liczba tur
34. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_settings_title] — tekst] 환경 설정
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_settings_title].content
   limit: do 120 znaków
   EN: Settings
   PL: Ustawienia
35. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_settings_desc] — tekst] 게임 내 시스템 및 주요 환경을 조정합니다.
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_settings_desc].content
   limit: do 120 znaków
   EN: Adjust various in-game settings.
   PL: Dostosuj system i najważniejsze opcje gry.
36. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_retry_title] — tekst] 스테이지 재도전
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_retry_title].content
   limit: do 120 znaków
   EN: Retry Stage
   PL: Powtórz etap
37. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_retry_desc] — tekst] 현재 설정한 편성 상태를 유지한 채로 스테이지를 재도전합니다.
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_retry_desc].content
   limit: do 120 znaków
   EN: Retry the Stage with your current Team loadout.
   PL: Powtarza etap z obecnym ustawieniem składu.
38. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_exit_title] — tekst] 스테이지 포기
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_exit_title].content
   limit: do 120 znaków
   EN: Forfeit Stage
   PL: Porzuć etap
39. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_exit_desc] — tekst] 진행 중인 스테이지를 포기하고 전투 진입 전으로 돌아갑니다.
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_exit_desc].content
   limit: do 120 znaków
   EN: Forfeit the current Stage progress and return to the pre-battle state.
   PL: Porzuca etap i wraca do stanu sprzed walki.
40. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_end_title] — tekst] 스테이지 종료 후 진행도 저장
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_end_title].content
   limit: do 120 znaków
   EN: Quit Battle and Save Progress
   PL: Zakończ etap i zapisz postęp
41. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_end_desc] — tekst] 진행 중인 스테이지를 종료하고 진행도를 저장합니다.
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_end_desc].content
   limit: do 120 znaków
   EN: Quit the current Stage and save your progress.
   PL: Kończy trwający etap i zapisuje postęp.
42. [Tryby lochów i Kolei Refrakcji [boss_raid_10001_boss_title] — tekst] 약지 야수파 도슨트 루포
   źródło: BossRaidUI.json :: dataList[id=boss_raid_10001_boss_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Rufo, Docent of \nThe Ring's School of Fauvism
   PL: Rufo, przewodnik po fowizmie Serdecznego Palca
43. [Tryby lochów i Kolei Refrakcji [boss_raid_10001_banner_title] — tekst] 타래 엮기
   źródło: BossRaidUI.json :: dataList[id=boss_raid_10001_banner_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Twining<size=46%>\n\n</size>Threads
   PL: Splatanie nici
44. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_current_formation] — tekst] 현재 도전 중 :: 편성 {0}
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_current_formation].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Trial in Progress :: TEAM {0}
   PL: Trwa wyzwanie :: skład {0}
45. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_phase_before] — tekst] PHASE {0}\n진행 전
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_phase_before].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: PHASE {0}\nUnreached
   PL: PHASE {0}\nprzed nami
46. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_phase_current] — tekst] PHASE {0}\n진행 중
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_phase_current].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: PHASE {0}\nIn Progress
   PL: PHASE {0}\nw toku
47. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_phase_cleared] — tekst] PHASE {0}\n완료
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_phase_cleared].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: PHASE {0}\nComplete
   PL: PHASE {0}\nukończona
48. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_enter_from_event_ui] — tekst] 사영전투][투전영사
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_enter_from_event_ui].content
   limit: do 120 znaków
   EN: Reflectrial][lairtcelfeR
   PL: Bój odbić][ićbdo jóB
49. [Tryby lochów i Kolei Refrakcji [boss_raid_result_ui_failed] — tekst] 전투 결과
   źródło: BossRaidUI.json :: dataList[id=boss_raid_result_ui_failed].content
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Tryby lochów i Kolei Refrakcji [boss_raid_result_ui_progressing] — tekst] 진행 중인 전투
   źródło: BossRaidUI.json :: dataList[id=boss_raid_result_ui_progressing].content
   limit: do 120 znaków
   EN: Battle in Progress
   PL: Trwająca walka
51. [Tryby lochów i Kolei Refrakcji [boss_raid_reward_ui_turn_condition] — tekst] {0}턴 이하
   źródło: BossRaidUI.json :: dataList[id=boss_raid_reward_ui_turn_condition].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Turns or less
   PL: Tury: maks. {0}
52. [Tryby lochów i Kolei Refrakcji [boss_raid_reward_ui_warning_10001] — tekst] <size=80%>※ 2026. 04. 23 12:00 ~ 2026. 05. 21 10:00 (KST) 총 4주 동안 보상을 수령할 수 있습니다.\n수령 기한이 지나면 보상을 획득할 수 없으니 주의하시길 바랍니다.</size>
   źródło: BossRaidUI.json :: dataList[id=boss_raid_reward_ui_warning_10001].content
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <size=80%>, </size>, \n
   EN: <size=80%>※ Reward claim period is open for a total of 4 weeks, from 2026. 04. 23 12:00 to 2026. 05. 21 10:00 (KST)\nPlease note that rewards cannot be claimed past the Reward claim period.</size>
   PL: <size=80%>※ Nagrody można odbierać przez 4 tygodnie: 2026. 04. 23 12:00 ~ 2026. 05. 21 10:00 (KST).\nPo tym terminie nie będzie można ich odebrać.</size>
53. [Tryby lochów i Kolei Refrakcji [boss_raid_reward_tab_text_NORMAL] — tekst] 노말 보상
   źródło: BossRaidUI.json :: dataList[id=boss_raid_reward_tab_text_NORMAL].content
   limit: do 120 znaków
   EN: Normal
   PL: Nagrody Normal
54. [Tryby lochów i Kolei Refrakcji [boss_raid_reward_tab_text_HARD] — tekst] 하드 보상
   źródło: BossRaidUI.json :: dataList[id=boss_raid_reward_tab_text_HARD].content
   limit: do 120 znaków
   EN: Hard
   PL: Nagrody Hard
55. [Tryby lochów i Kolei Refrakcji [boss_raid_result_ui_formation_number] — tekst] 편성 {0}
   źródło: BossRaidUI.json :: dataList[id=boss_raid_result_ui_formation_number].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Team {0}
   PL: Skład {0}
56. [Tryby lochów i Kolei Refrakcji [boss_raid_ask_give_up_popup_title] — tekst] 스테이지 종료 후 진행도 저장
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ask_give_up_popup_title].content
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Tryby lochów i Kolei Refrakcji [boss_raid_ask_give_up_popup_desc] — tekst] 진행 중인 전투를 종료하고\n다음 편성으로 이어서 전투를 진행하시겠습니까?
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ask_give_up_popup_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Quit the battle in progress\nand resume with your next Team?
   PL: Zakończyć trwającą walkę\ni kontynuować ją kolejnym składem?
58. [Tryby lochów i Kolei Refrakcji [boss_raid_ask_give_up_popup_desc_detail] — tekst] <size=80%>확인 버튼 선택 시, <color=#f8c200>보스의 페이즈와\n체력, 정신력, 남은 E.G.O 자원이 저장</color>되고\n다음 편성으로 이어서 전투를 진행할 수 있습니다.</size>
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ask_give_up_popup_desc_detail].content
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <size=80%>, <color=#f8c200>, </color>, </size>, \n
   EN: <size=80%>Selecting "Confirm" below will <color=#f8c200>save the boss enemy's current phase, HP, SP, and your remaining E.G.O resources</color>.\nThen, you can choose to continue with your next Team of choice.</size>
   PL: <size=80%>Po zatwierdzeniu <color=#f8c200>zapisane zostaną faza, HP, Poczytalność\nbossa i pozostałe zasoby E.G.O</color>,\na walkę można kontynuować kolejnym składem.</size>
59. [Tryby lochów i Kolei Refrakcji [boss_raid_ask_exit_popup_title] — tekst] 스테이지 포기
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ask_exit_popup_title].content
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Tryby lochów i Kolei Refrakcji [boss_raid_ask_exit_popup_desc] — tekst] 진행 중인 전투를 포기하시겠습니까?
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ask_exit_popup_desc].content
   limit: do 120 znaków
   EN: Forfeit the battle in progress?
   PL: Porzucić trwającą walkę?
61. [Tryby lochów i Kolei Refrakcji [boss_raid_ask_exit_popup_desc_detail] — tekst] <size=80%>확인 버튼 선택 시, 현재 편성이\n<color=#f8c200>전투에 참여하기 직전</color>의 상태로 돌아갑니다.</size>
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ask_exit_popup_desc_detail].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <size=80%>, <color=#f8c200>, </color>, </size>, \n
   EN: <size=80%>Selecting "Confirm" below will revert you to the state <color=#f8c200>immediately before entering the battle</color> with your current Team.</size>
   PL: <size=80%>Po zatwierdzeniu obecny skład wróci do stanu\n<color=#f8c200>sprzed wejścia do walki</color>.</size>
62. [Tryby lochów i Kolei Refrakcji [boss_raid_phase_buff_view_ui_title] — tekst] 적용 효과
   źródło: BossRaidUI.json :: dataList[id=boss_raid_phase_buff_view_ui_title].content
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [Tryby lochów i Kolei Refrakcji [boss_raid_rule_popup_title] — tekst] 진행 방식
   źródło: BossRaidUI.json :: dataList[id=boss_raid_rule_popup_title].content
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
64. [Tryby lochów i Kolei Refrakcji [boss_raid_rule_popup_desc_10001] — tekst] - ‘사영전투][투전영사’는 <color=#ff0000>고난이도 콘텐츠</color>로,\n인격과 E.G.O를 권장 사양에 맞추어 <color=#ff0000>충분히 성장시킨 후 도전</color>하는 것을 권장드립니다.\n(※ 지원 인격은 사용할 수 없습니다.)\n\n- 보스 전투마다 특별한 효과가 반영됩니다.\n사영 효과는 모든 난이도, <color=#f8c200>고난은 Hard 난이도</color>에서만 적용됩니다.\n\n- 전투에서는 최대 <color=#f8c200>3개의 편성</color>을 순차적으로 사용할 수 있습니다.\n단, 이전 편성에 포함된 인격은 이후 편성에서 다시 사용할 수 없습니다.\n\n- 편성 하나당 최대 <color=#f8c200>12턴</color> 동안 전투를 진행할 수 있습니다.\n전투 진행 중 12턴이 넘거나 전투 종료를 선택하면\n보스의 페이즈와 체력, 정신력, 남은 E.G.O 자원이 저장되고\n다음 편성으로 이어서 진행할 수 있습니다.\n(※ 보스의 패턴, 보스 이외 적들의 체력과 정신력, 적들이 보유한 효과는 저장되지 않습니다.)\n\n- 두 번째 편성부터는 입장할 때 누적 턴수에 비례하여\n<color=#f8c200>시작 정신력이 증가</color>합니다 (※ 턴당 5).\n\n빼기 코인을 사용하는 인격의 경우에는 시작 정신력이 음수 값으로 적용됩니다 (※ 턴당 -5, 최소 -25).
   źródło: BossRaidUI.json :: dataList[id=boss_raid_rule_popup_desc_10001].content
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Tryby lochów i Kolei Refrakcji [boss_raid_reward_ui_only_clear] — tekst] 전투 클리어
   źródło: BossRaidUI.json :: dataList[id=boss_raid_reward_ui_only_clear].content
   limit: do 120 znaków
   EN: Clear Battle
   PL: Zalicz walkę
66. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_view_current_progress_state] — tekst] 전투 현황
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_view_current_progress_state].content
   limit: do 120 znaków
   EN: Battle Progress
   PL: Stan walki
67. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_special_buff] — tekst] 사영 효과
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_special_buff].content
   limit: do 120 znaków
   EN: Effects: Shade of Reflection
   PL: Efekty Odbicia
68. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_special_buff_hardship] — tekst] 고난
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_special_buff_hardship].content
   limit: do 120 znaków
   EN: Tribulation
   PL: Trudy
69. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_statistics_popup_title] — tekst] 상세 정보
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_statistics_popup_title].content
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
70. [Tryby lochów i Kolei Refrakcji [boss_raid_hard_ship_buff_apply_only_for_hard_alarm] — tekst] 고난 효과는 HARD 난이도에서만 적용됩니다.
   źródło: BossRaidUI.json :: dataList[id=boss_raid_hard_ship_buff_apply_only_for_hard_alarm].content
   limit: do 120 znaków
   EN: Tribulation effects are activated only for the HARD Difficulty.
   PL: Efekty Trudów działają tylko na poziomie HARD.
71. [Tryby lochów i Kolei Refrakcji [boss_raid_warning_lack_of_personality_before_start] — tekst] 해당 콘텐츠에서는 최대 {0}개의 편성을 사용할 수 있으나, 현재 인격 수가 {0}개 미만인 수감자가 있습니다.\n전투에 참여한 인격은 이후 전투에서 사용할 수 없게 되므로, 진행 과정에서 편성을 만들 수 없어 <color=#ff0000>진행이 불가능한 상황</color>이 발생할 수 있습니다.\n그럼에도 불구하고 입장하시겠습니까?
   źródło: BossRaidUI.json :: dataList[id=boss_raid_warning_lack_of_personality_before_start].content
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, {0}, \n
   EN: Up to {0} Teams can be used for this content. However, there is a Sinner with fewer than {0} Identities.\nPlease note that this may cause your attempt to be incompletable, as once an Identity has participated in the battle, they become inaccessible for the rest of the attempt.\nWill you still enter?
   PL: W tej treści można użyć maks. {0} składów, ale są Grzesznicy z mniej niż {0} Tożsamościami.\nTożsamości użytych w walce nie można użyć ponownie, więc może dojść do sytuacji, w której nie da się ułożyć składu i <color=#ff0000>nie można iść dalej</color>.\nMimo to wejść?
72. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_ask_to_quit] — tekst] 확인 버튼 선택 시, 해당 보스의\n<color=#ff0000>현재 진행 중인 전투 기록이 완전히 초기화</color>됩니다.\n\n진행 상황을 초기화하시겠습니까?
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_ask_to_quit].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: Select "Confirm" below to <color=#ff0000>completely reset and erase the current battle progress.</color>\n\nReset battle progression?
   PL: Po zatwierdzeniu <color=#ff0000>zapis trwającej walki\nz tym bossem zostanie całkowicie wyzerowany</color>.\n\nZresetować postęp?
73. [Tryby lochów i Kolei Refrakcji [boss_raid_preview_boss_info_button_label] — tekst] 적 정보\n확인
   źródło: BossRaidUI.json :: dataList[id=boss_raid_preview_boss_info_button_label].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: View\nEnemy Info
   PL: Informacje\no wrogach
74. [Tryby lochów i Kolei Refrakcji [boss_raid_difficulty_blocked] — tekst] 개방 조건 : {0}
   źródło: BossRaidUI.json :: dataList[id=boss_raid_difficulty_blocked].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: To Unlock: {0}
   PL: Warunek odblokowania: {0}
75. [Tryby lochów i Kolei Refrakcji [boss_raid_next_difficulty_opened_side_popup] — tekst] {0} 난이도가 개방되었습니다.
   źródło: BossRaidUI.json :: dataList[id=boss_raid_next_difficulty_opened_side_popup].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Difficulty unlocked.
   PL: Odblokowano poziom trudności: {0}.
76. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_recommend_state_title] — tekst] 권장 사양
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_recommend_state_title].content
   limit: do 120 znaków
   EN: Recommended Specs
   PL: Zalecane parametry
77. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_recommend_state_desc] — tekst] - 인격 : 동기화 <color=#ff0000>{1}단계</color>·레벨 <color=#ff0000>{0}</color>\n- E.G.O : 환상 해석 <color=#ff0000>{1}단계</color>
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_recommend_state_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, {1}, {0}, \n
   EN: - Identities : Uptie <color=#ff0000>Tier {1}</color>, Level <color=#ff0000>{0}</color>\n- E.G.O : Threadspinning <color=#ff0000>Tier {1}</color>
   PL: - Tożsamość: synchronizacja <color=#ff0000>{1}. stopnia</color> · poziom <color=#ff0000>{0}</color>\n- E.G.O: interpretacja Anomalii <color=#ff0000>{1}. stopnia</color>
78. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_progressing] — tekst] 진행 중
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_progressing].content
   limit: do 120 znaków
   EN: In Progress
   PL: W toku
79. [Tryby lochów i Kolei Refrakcji [boss_raid_banned_personality_exist] — tekst] 사용할 수 없는 인격이 편성되어있습니다.
   źródło: BossRaidUI.json :: dataList[id=boss_raid_banned_personality_exist].content
   limit: do 120 znaków
   EN: An Undeployable Identity is Deployed.
   PL: W składzie są niedostępne Tożsamości.
80. [Tryby lochów i Kolei Refrakcji [boss_raid_ask_give_up_popup_title_last_formation] — tekst] 스테이지 종료
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ask_give_up_popup_title_last_formation].content
   limit: do 120 znaków
   EN: Quit Battle
   PL: Zakończenie etapu
81. [Tryby lochów i Kolei Refrakcji [boss_raid_ask_give_up_popup_desc_last_formation] — tekst] 진행 중인 전투를 종료하시겠습니까?
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ask_give_up_popup_desc_last_formation].content
   limit: do 120 znaków
   EN: Quit the battle in progress?
   PL: Zakończyć trwającą walkę?
82. [Tryby lochów i Kolei Refrakcji [boss_raid_ask_give_up_popup_desc_detail_last_formation] — tekst] <size=80%>확인 버튼 선택 시, <color=#f8c200>전투를 종료</color>합니다.\n\n(※ 마지막으로 사용 가능한 편성이므로, <color=#ff0000>패배 상태</color>로 종료됩니다.)</size>
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ask_give_up_popup_desc_detail_last_formation].content
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <size=80%>, <color=#f8c200>, </color>, <color=#ff0000>, </size>, \n
   EN: <size=80%>Selecting "Confirm" below will <color=#f8c200>immediately forfeit the battle.</color>\n\n(※ This is your last available Team. Progress will not be saved, and this attempt will <color=#ff0000>end in defeat.</color>)</size>
   PL: <size=80%>Po zatwierdzeniu <color=#f8c200>walka zostanie zakończona</color>.\n\n(※ To ostatni dostępny skład, więc walka skończy się <color=#ff0000>porażką</color>.)</size>
83. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_end_title_last_formation] — tekst] 스테이지 종료
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_end_title_last_formation].content
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
84. [Tryby lochów i Kolei Refrakcji [boss_raid_battle_pause_ui_end_desc_last_formation] — tekst] 진행 중인 스테이지를 종료합니다.\n(※ 마지막 편성은 진행도가 저장되지 않고 즉시 종료됩니다.)
   źródło: BossRaidUI.json :: dataList[id=boss_raid_battle_pause_ui_end_desc_last_formation].content
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Quit the battle in progress.\n(※ This is your last available Team. Progress will not be saved, and this attempt will end in defeat.)
   PL: Kończy trwający etap.\n(※ Ostatni skład kończy walkę od razu, bez zapisu postępu.)
85. [Tryby lochów i Kolei Refrakcji [boss_raid_shop_infinite_item_warning_text] — tekst] ※ 선택한 재화는 다른 재화보다 교환 효율이 낮습니다.\n※ 현재 교환 가능한 다른 재화가 남아 있습니다.\n\n위 사항에도 불구하고 해당 재화로 교환하시겠습니까?
   źródło: BossRaidUI.json :: dataList[id=boss_raid_shop_infinite_item_warning_text].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ※ The currency has a worse exchange rate than other currencies.\n※ There are other remaining currencies available for exchange.\n\nExchange with this currency anyway?
   PL: ※ Wybrana waluta ma gorszy przelicznik niż inne.\n※ Są jeszcze inne waluty do wymiany.\n\nMimo to wymienić tę walutę?
86. [Tryby lochów i Kolei Refrakcji [boss_raid_limited_coin_converted] — tekst] 이벤트 기간이 종료되어, 사용하지 않은 {0} {1}개가 {2} {3}개로 변환되었습니다.
   źródło: BossRaidUI.json :: dataList[id=boss_raid_limited_coin_converted].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}
   EN: With the end of the event period, {1} unused {0} has been converted to {3} {2}.
   PL: Wydarzenie dobiegło końca: niewykorzystane {0} ({1} szt.) zamieniono na {2} ({3} szt.).
87. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_max_level_adjusted] — tekst] 초과 레벨이 {0}으로 조정되었습니다.
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_max_level_adjusted].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Excess level has been adjusted to {0}.
   PL: Nadmiarowe poziomy wyrównano do {0}.
88. [Tryby lochów i Kolei Refrakcji [boss_raid_ui_recommend_state_desc_with_max_level_adjust] — tekst] - 인격 : 동기화 <color=#ff0000>{1}단계</color>·레벨 <color=#ff0000>{0}</color>\n(최대 레벨 <color=#ff0000>{2}</color>)\n- E.G.O : 환상 해석 <color=#ff0000>{1}단계</color>
   źródło: BossRaidUI.json :: dataList[id=boss_raid_ui_recommend_state_desc_with_max_level_adjust].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, {1}, {0}, {2}, \n
   EN: - Identities : Uptie <color=#ff0000>Tier {1}</color>, Level <color=#ff0000>{0}</color>\n(Max level <color=#ff0000>{2}</color>)\n- E.G.O : Threadspinning <color=#ff0000>Tier {1}</color>
   PL: - Tożsamość: synchronizacja <color=#ff0000>{1}. stopnia</color> · poziom <color=#ff0000>{0}</color>\n(maks. poziom <color=#ff0000>{2}</color>)\n- E.G.O: interpretacja Anomalii <color=#ff0000>{1}. stopnia</color>

## Tryby lochów i Kolei Refrakcji: DungeonStartBuffs
- plik gry: `DungeonStartBuffs.json`

89. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_COST_RATE_ON_CLEAR_FLOOR] — opis] 층 이동 시, <color=#5bffde>보유 코스트</color> {0}% 증가 (최대 100)
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_COST_RATE_ON_CLEAR_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: When moving to the next Floor, increase current <color=#5bffde>Cost balance</color> by {0}% (max 100)
   PL: Przejście na piętro: posiadany <color=#5bffde>Cost</color> +{0}% (maks. 100)
90. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE] — opis] <color=#5bffde>기프트 판매 비용</color> {0}% 증가 (상점별 1회)
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Increase <color=#5bffde>E.G.O Gift sale price</color> by {0}% (once per Shop)
   PL: <color=#5bffde>Cena sprzedaży E.G.O Gift</color> +{0}% (1 raz na sklep)
91. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_FLOOR_THEME_SLOT] — opis] <color=#5bffde>테마팩 목록</color> +{0}
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_FLOOR_THEME_SLOT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: <color=#5bffde>Theme Pack Selection</color> +{0}
   PL: <color=#5bffde>Lista Theme Packów</color> +{0}
92. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_FLOOR_THEME_REFRESH] — opis] <color=#5bffde>테마팩 새로고침 횟수</color> +{0}
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_FLOOR_THEME_REFRESH].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: <color=#5bffde>Theme Pack Refresh Chance</color> +{0}
   PL: <color=#5bffde>Odświeżenia Theme Packów</color> +{0}
93. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_SELECT_NEW_FLOOR_THEME] — opis] 기록 없는 테마팩 선택 시, 모든 <color=#5bffde>인격 레벨</color> +{0} (최대 9)
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_SELECT_NEW_FLOOR_THEME].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: When choosing a new Theme Pack for the first time, all Identities gain +{0} <color=#5bffde>Level(s)</color> (max 9)
   PL: Wybór nieodnotowanego Theme Packa: <color=#5bffde>poziom Tożsamości</color> +{0} (maks. 9)
94. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_SHOP_EGO_GIFT_SLOT] — opis] <color=#5bffde>상점 기프트 목록</color> +{0}
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_SHOP_EGO_GIFT_SLOT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: <color=#5bffde>Shop E.G.O Gift Selection</color> +{0}
   PL: <color=#5bffde>Lista E.G.O Gift w sklepie</color> +{0}
95. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_ENTER_1ST_FLOOR] — opis] 입장 시, <color=#5bffde>인격 레벨</color> +{0}
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_ENTER_1ST_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Upon entry, all Identities gain {0} <color=#5bffde>Level(s)</color>
   PL: Na wejściu: <color=#5bffde>poziom Tożsamości</color> +{0}
96. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_CLEAR_FLOOR] — opis] 층 클리어 시, <color=#5bffde>인격 레벨</color> +{0} (최대 5)
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_CLEAR_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Upon Floor clear, all Identities gain {0} <color=#5bffde>Level(s)</color> (max 5)
   PL: Ukończenie piętra: <color=#5bffde>poziom Tożsamości</color> +{0} (maks. 5)
97. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP] — opis] 상점 입장 시, 3등급 이하 무작위 <color=#5bffde>합성·판매용 기프트</color> {0}개 획득
   źródło: DungeonStartBuffs.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Upon entering a Shop, gain {0} random Tier 3 or less <color=#5bffde>For Fuse or Sale only E.G.O Gift(s)</color>
   PL: Wejście do sklepu: losowe <color=#5bffde>E.G.O Gift do fuzji i sprzedaży</color> rangi 3 lub niższej: {0}
98. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3RD_FLOOR] — opis] 3층 입장 시, 무작위 <color=#5bffde>3등급 기프트</color> {0}개 획득
   źródło: DungeonStartBuffs.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3RD_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Upon entering Floor 3, gain {0} random <color=#5bffde>Tier 3 E.G.O Gift(s)</color>
   PL: Wejście na 3. piętro: losowe <color=#5bffde>E.G.O Gift rangi 3</color>: {0}
99. [Tryby lochów i Kolei Refrakcji [ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE] — opis] 합성 시, 합성 결과(3등급 이상)보다 두 단계 낮은 무작위 <color=#5bffde>기프트</color> 획득 (상점별 1회)
   źródło: DungeonStartBuffs.json :: dataList[id=ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE].description
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>
   EN: When Fusing, gain a <color=#5bffde>random additional E.G.O Gift</color> 2 Tiers below the Fusion result(must be Tier 3 or higher) (once per Shop)
   PL: Fuzja: dodatkowy losowy <color=#5bffde>E.G.O Gift</color> o 2 rangi niższy od wyniku fuzji (od 3. rangi; 1 raz na sklep)
100. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_START_EGO_GIFT_SELECT] — opis] <color=#5bffde>시작 기프트</color> 수 +{0}
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_START_EGO_GIFT_SELECT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: <color=#5bffde>Starting E.G.O Gift</color> Choice +{0}
   PL: Liczba <color=#5bffde>startowych E.G.O Gift</color> +{0}
101. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR] — opis] 입장 시, 선택한 키워드의 무작위 <color=#5bffde>3등급 기프트 중 {0}개 선택</color>하여 획득
   źródło: DungeonStartBuffs.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Upon entry, gain {0} <color=#5bffde>Tier 3 E.G.O Gift(s) of your choice</color> for your selected Keyword category
   PL: Na wejściu: wybierz <color=#5bffde>E.G.O Gift rangi 3</color> wybranego słowa kluczowego: {0}
102. [Tryby lochów i Kolei Refrakcji [REVIVE_ONCE_PER_FLOOR] — opis] 전투 종료 시, 사망한 아군 {0}명 부활 (층별 1회)
   źródło: DungeonStartBuffs.json :: dataList[id=REVIVE_ONCE_PER_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Upon Encounter End: Revive {0} ally(-ies) (once per Floor)
   PL: Koniec walki: wskrzeszenie poległych sojuszników: {0} (1 raz na piętro)
103. [Tryby lochów i Kolei Refrakcji [FREE_SHOP_REFRESH_EGO_GIFT_ONCE] — opis] 상점 <color=#5bffde>일반 새로고침</color> 1회 무료
   źródło: DungeonStartBuffs.json :: dataList[id=FREE_SHOP_REFRESH_EGO_GIFT_ONCE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>
   EN: One Free <color=#5bffde>normal Refresh</color> for Shops
   PL: 1 darmowe <color=#5bffde>zwykłe odświeżenie</color> sklepu
104. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_START_COST] — opis] <color=#5bffde>시작 코스트</color> +{0}
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_START_COST].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: <color=#5bffde>Starting Cost</color> +{0}
   PL: <color=#5bffde>Startowy Cost</color> +{0}
105. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_COST_AFTER_WIN_BATTLE] — opis] <color=#5bffde>전투 보상 코스트</color> +{0}%
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_COST_AFTER_WIN_BATTLE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: <color=#5bffde>Encounter Reward Cost</color> +{0}%
   PL: <color=#5bffde>Cost z nagród za walkę</color> +{0}%
106. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_SHOP_HIGH_TIER_EGO_GIFT_CHANCE] — opis] 상점에서 <color=#5bffde>높은 등급 기프트</color> 등장 확률 상승
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_SHOP_HIGH_TIER_EGO_GIFT_CHANCE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>
   EN: Greater chance for <color=#5bffde>high Tier E.G.O Gifts</color> to appear in Shops
   PL: Większa szansa na <color=#5bffde>E.G.O Gift wysokiej rangi</color> w sklepie
107. [Tryby lochów i Kolei Refrakcji [FREE_SHOP_KEYWORD_REFRESH_EGO_GIFT_ONCE] — opis] 상점 <color=#5bffde>키워드 새로고침</color> 1회 무료
   źródło: DungeonStartBuffs.json :: dataList[id=FREE_SHOP_KEYWORD_REFRESH_EGO_GIFT_ONCE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>
   EN: One Free <color=#5bffde>Keyword Refresh</color> for Shops
   PL: 1 darmowe <color=#5bffde>odświeżenie słowa kluczowego</color> w sklepie
108. [Tryby lochów i Kolei Refrakcji [ACQUIRE_2_TIER_RANDOM_EGO_GIFT_ON_ENTER_2ND_FLOOR] — opis] 2층 입장 시, 무작위 <color=#5bffde>2등급 기프트</color> {0}개 획득
   źródło: DungeonStartBuffs.json :: dataList[id=ACQUIRE_2_TIER_RANDOM_EGO_GIFT_ON_ENTER_2ND_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Upon entering Floor 2, gain {0} random <color=#5bffde>Tier 2 E.G.O Gift(s)</color>
   PL: Wejście na 2. piętro: losowe <color=#5bffde>E.G.O Gift rangi 2</color>: {0}
109. [Tryby lochów i Kolei Refrakcji [ACQUIRE_1_TIER_RANDOM_EGO_GIFT_ON_ENTER_1ST_FLOOR] — opis] 1층 입장 시, 무작위 <color=#5bffde>1등급 기프트</color> {0}개 획득
   źródło: DungeonStartBuffs.json :: dataList[id=ACQUIRE_1_TIER_RANDOM_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Upon entering Floor 1, gain {0} random <color=#5bffde>Tier 1 E.G.O Gift(s)</color>
   PL: Wejście na 1. piętro: losowe <color=#5bffde>E.G.O Gift rangi 1</color>: {0}
110. [Tryby lochów i Kolei Refrakcji [MaxSpeedUpAdder] — opis] <color=#5bffde>속도</color> 최댓값 +{0}
   źródło: DungeonStartBuffs.json :: dataList[id=MaxSpeedUpAdder].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: <color=#5bffde>Max Speed</color> +{0}
   PL: Maks. <color=#5bffde>szybkość</color> +{0}
111. [Tryby lochów i Kolei Refrakcji [GiveBuffOnRoundStart] — opis] <color=#5bffde>{1}</color> {2} 얻음
   źródło: DungeonStartBuffs.json :: dataList[id=GiveBuffOnRoundStart].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {1}, {2}
   EN: Gain {2} <color=#5bffde>{1}</color>
   PL: Zyskuje: <color=#5bffde>{1}</color> {2}
112. [Tryby lochów i Kolei Refrakcji [GiveBuffOnRSOnNewFloorTheme] — opis] 기록되지 않은 테마팩 전투 ({4}층 이하)에서 <color=#5bffde>{1}</color> {2} 얻음
   źródło: DungeonStartBuffs.json :: dataList[id=GiveBuffOnRSOnNewFloorTheme].description
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {4}, {1}, {2}
   EN: When choosing a new Theme Pack for the first time(in Floor {4} or lower only), gain {2} <color=#5bffde>{1}</color> in its combat Encounters.
   PL: W walkach nieodnotowanych Theme Packów (piętro {4} lub niższe) zyskuje: <color=#5bffde>{1}</color> {2}
113. [Tryby lochów i Kolei Refrakcji [GiveBuffOnRSOnThemePackUnlockCount] — opis] 테마팩 도감의 테마팩이 {4}개 이상 해금되어 있으면 <color=#5bffde>{1}</color> {2} 얻음
   źródło: DungeonStartBuffs.json :: dataList[id=GiveBuffOnRSOnThemePackUnlockCount].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {4}, {1}, {2}
   EN: If {4}+ Theme Packs are unlocked in the Theme Pack Compendium, gain {2} <color=#5bffde>{1}</color>
   PL: Przy co najmniej {4} Theme Packach odblokowanych w kompendium zyskuje: <color=#5bffde>{1}</color> {2}

## Tryby lochów i Kolei Refrakcji: DungeonStartBuffs_MD6
- plik gry: `DungeonStartBuffs_MD6.json`

114. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_START_COST] — opis] 시작 <color=#5bffde>코스트</color> +{0}
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_START_COST].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Starting <color=#5bffde>Cost</color> +{0}
   PL: Startowy <color=#5bffde>Cost</color> +{0}
115. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_FLOOR_THEME_SLOT] — opis] <color=#5bffde>테마팩</color> 목록 +{0}
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_FLOOR_THEME_SLOT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: <color=#5bffde>Theme Pack</color> Selection +{0}
   PL: Lista <color=#5bffde>Theme Packów</color> +{0}
116. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_SHOP_EGO_GIFT_SLOT] — opis] <color=#5bffde>상점 기프트</color> 목록 +{0}
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_SHOP_EGO_GIFT_SLOT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: <color=#5bffde>Shop E.G.O Gift</color> Choice +{0}
   PL: Lista <color=#5bffde>E.G.O Gift w sklepie</color> +{0}
117. [Tryby lochów i Kolei Refrakcji [FREE_SHOP_REFRESH_EGO_GIFT_ONCE] — opis] <color=#5bffde>상점 일반 새로고침</color> {0}회 무료
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=FREE_SHOP_REFRESH_EGO_GIFT_ONCE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: {0} Free <color=#5bffde>normal Refresh(es) for Shops</color>
   PL: Darmowe <color=#5bffde>zwykłe odświeżenia sklepu</color>: {0}
118. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_START_COST_TEXT_HIGHLIGHT] — opis] 시작 <color=#5bffde>코스트</color> <color=#f8c200>+{0}</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_START_COST_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {0}
   EN: Starting <color=#5bffde>Cost</color> <color=#f8c200>+{0}</color>
   PL: Startowy <color=#5bffde>Cost</color> <color=#f8c200>+{0}</color>
119. [Tryby lochów i Kolei Refrakcji [FREE_SHOP_REFRESH_EGO_GIFT_ONCE_TEXT_HIGHLIGHT] — opis] <color=#5bffde>상점 일반 새로고침</color> <color=#f8c200>{0}회</color> 무료
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=FREE_SHOP_REFRESH_EGO_GIFT_ONCE_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {0}
   EN: <color=#f8c200>{0}</color> Free <color=#5bffde>normal Refresh(es) for Shops</color>
   PL: Darmowe <color=#5bffde>zwykłe odświeżenia sklepu</color>: <color=#f8c200>{0}</color>
120. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_COST_RATE_ON_CLEAR_FLOOR] — opis] 층 이동 시, 보유 <color=#5bffde>코스트</color> {0}% 증가 (최대 {1})
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_COST_RATE_ON_CLEAR_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}, {1}
   EN: When moving to the next floor, increase current <color=#5bffde>Cost balance</color> by {0}% (max {1})
   PL: Przejście na piętro: posiadany <color=#5bffde>Cost</color> +{0}% (maks. {1})
121. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE] — opis] <color=#5bffde>기프트 판매 비용</color> {0}% 증가 (상점별 1회)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE].description
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_COST_RATE_ON_CLEAR_FLOOR_TEXT_HIGHLIGHT] — opis] 층 이동 시, 보유 <color=#5bffde>코스트</color> <color=#f8c200>{0}%</color> 증가 (최대 <color=#f8c200>{1}</color>)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_COST_RATE_ON_CLEAR_FLOOR_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {0}, {1}
   EN: When moving to the next floor, increase current <color=#5bffde>Cost balance</color> by <color=#f8c200>{0}%</color> (max <color=#f8c200>{1}</color>)
   PL: Przejście na piętro: posiadany <color=#5bffde>Cost</color> <color=#f8c200>+{0}%</color> (maks. <color=#f8c200>{1}</color>)
123. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE_TEXT_HIGHLIGHT] — opis] <color=#5bffde>기프트 판매 비용</color> <color=#f8c200>{0}%</color> 증가 (상점별 1회)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {0}
   EN: Increase <color=#5bffde>E.G.O Gift sale price</color> by <color=#f8c200>{0}%</color> (once per Shop)
   PL: <color=#5bffde>Cena sprzedaży E.G.O Gift</color> <color=#f8c200>+{0}%</color> (1 raz na sklep)
124. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_FLOOR_THEME_REFRESH] — opis] <color=#5bffde>테마팩 새로고침</color> 횟수 +{0}
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_FLOOR_THEME_REFRESH].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: <color=#5bffde>Theme Pack Refresh </color> Chance +{0}
   PL: <color=#5bffde>Odświeżenia Theme Packów</color> +{0}
125. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_SELECT_NEW_FLOOR_THEME] — opis] 기록 없는 테마팩 선택 시, 모든 <color=#5bffde>인격 레벨</color> +{0} (최대 9)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_SELECT_NEW_FLOOR_THEME].description
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_FLOOR_THEME_REFRESH_TEXT_HIGHLIGHT] — opis] <color=#5bffde>테마팩 새로고침</color> 횟수 <color=#f8c200>+{0}</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_FLOOR_THEME_REFRESH_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {0}
   EN: <color=#5bffde>Theme Pack Refresh </color> Chance <color=#f8c200>+{0}</color>
   PL: <color=#5bffde>Odświeżenia Theme Packów</color> <color=#f8c200>+{0}</color>
127. [Tryby lochów i Kolei Refrakcji [GiveBuffOnRSOnNewFloorTheme] — opis] <color=#f8c200>기록 없는 테마팩 전투 ({4}층 이하)에서 {1} {2} 얻음</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=GiveBuffOnRSOnNewFloorTheme].description
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, {4}, {1}, {2}
   EN: <color=#f8c200>When choosing a new Theme Pack for the first time(in Floor {4} or lower only), gain {2} {1} in its combat Encounters</color>
   PL: <color=#f8c200>W walkach nieodnotowanych Theme Packów (piętro {4} lub niższe) zyskuje: {1} {2}</color>
128. [Tryby lochów i Kolei Refrakcji [GiveBuffOnRSOnThemePackUnlockCount] — opis] <color=#f8c200>테마팩 도감의 테마팩이 {4}개 이상 해금되어 있으면, {1} {2} 얻음</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=GiveBuffOnRSOnThemePackUnlockCount].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, {4}, {1}, {2}
   EN: <color=#f8c200>If {4}+ Theme Packs are unlocked in the Theme Pack Compendium, gain {2} {1}</color>
   PL: <color=#f8c200>Przy co najmniej {4} Theme Packach odblokowanych w kompendium zyskuje: {1} {2}</color>
129. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_START_EGO_GIFT_SELECT] — opis] 시작 <color=#5bffde>기프트</color> 수 +{0}
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_START_EGO_GIFT_SELECT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Starting <color=#5bffde>E.G.O Gift</color> Choice +{0}
   PL: Liczba startowych <color=#5bffde>E.G.O Gift</color> +{0}
130. [Tryby lochów i Kolei Refrakcji [ACQUIRE_COST_AFTER_SELECT_STARLIGHT_BATTLE_REWARD] — opis] <color=#f8c200>전투 보상 카드에서 별빛 선택 시, 코스트 +{0}</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_COST_AFTER_SELECT_STARLIGHT_BATTLE_REWARD].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, {0}
   EN: <color=#f8c200>When Choosing Starlight from Encounter Reward Cards, Cost +{0}</color>
   PL: <color=#f8c200>Wybór Światła Gwiazd z kart nagród za walkę: Cost +{0}</color>
131. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_COST_AFTER_WIN_BATTLE] — opis] 전투 보상 <color=#5bffde>코스트</color> +{0}%
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_COST_AFTER_WIN_BATTLE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Encounter Reward <color=#5bffde>Cost</color> +{0}%
   PL: <color=#5bffde>Cost</color> z nagród za walkę +{0}%
132. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_SHOP_HIGH_TIER_EGO_GIFT_CHANCE] — opis] 상점에서 <color=#5bffde>높은 등급 기프트 등장 확률 상승</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_SHOP_HIGH_TIER_EGO_GIFT_CHANCE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>
   EN: <color=#5bffde>Greater chance for high Tier E.G.O Gifts</color> to appear in Shops
   PL: Większa <color=#5bffde>szansa na E.G.O Gift wysokiej rangi</color> w sklepie
133. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_COST_AFTER_WIN_BATTLE_TEXT_HIGHLIGHT] — opis] 전투 보상 <color=#5bffde>코스트</color> <color=#f8c200>+{0}%</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_COST_AFTER_WIN_BATTLE_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {0}
   EN: Encounter Reward <color=#5bffde>Cost</color> <color=#f8c200>+{0}%</color>
   PL: <color=#5bffde>Cost</color> z nagród za walkę <color=#f8c200>+{0}%</color>
134. [Tryby lochów i Kolei Refrakcji [ACQUIRE_COST_BY_EGOGIFT_TIER_TOTAL_ON_ENTER_SHOP] — opis] <color=#f8c200>상점 입장 시, 보유한 기프트 등급 합계만큼 코스트 획득 (최대 {1})</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_COST_BY_EGOGIFT_TIER_TOTAL_ON_ENTER_SHOP].description
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, {1}
   EN: <color=#f8c200>Upon entering a Shop, add up all the Tier numbers of currently owned E.G.O Gifts and gain it as Cost (max {1})</color>
   PL: <color=#f8c200>Wejście do sklepu: Cost równy sumie rang posiadanych E.G.O Gift (maks. {1})</color>
135. [Tryby lochów i Kolei Refrakcji [FREE_SHOP_KEYWORD_REFRESH_EGO_GIFT_ONCE] — opis] <color=#5bffde>상점 키워드 새로고침</color> {0}회 무료
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=FREE_SHOP_KEYWORD_REFRESH_EGO_GIFT_ONCE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: {0} Free <color=#5bffde>Keyword Refresh(es) for Shops</color>
   PL: Darmowe <color=#5bffde>odświeżenia słowa kluczowego</color> w sklepie: {0}
136. [Tryby lochów i Kolei Refrakcji [ACQUIRE_1_TIER_RANDOM_EGO_GIFT_ON_ENTER_1ST_FLOOR] — opis] 1층 입장 시, 무작위 1등급 <color=#5bffde>기프트</color> {0}개 획득
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_1_TIER_RANDOM_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Upon entering Floor 1, gain {0} random Tier 1 <color=#5bffde>E.G.O Gift(s)</color>
   PL: Wejście na 1. piętro: losowe <color=#5bffde>E.G.O Gift</color> rangi 1: {0}
137. [Tryby lochów i Kolei Refrakcji [FREE_SHOP_KEYWORD_REFRESH_EGO_GIFT_ONCE_TEXT_HIGHLIGHT] — opis] <color=#5bffde>상점 키워드 새로고침</color> <color=#f8c200>{0}회</color> 무료
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=FREE_SHOP_KEYWORD_REFRESH_EGO_GIFT_ONCE_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {0}
   EN: <color=#f8c200>{0}</color> Free <color=#5bffde>Keyword Refresh(es) for Shops</color>
   PL: Darmowe <color=#5bffde>odświeżenia słowa kluczowego</color> w sklepie: <color=#f8c200>{0}</color>
138. [Tryby lochów i Kolei Refrakcji [ACQUIRE_1_TIER_RANDOM_EGO_GIFT_ON_ENTER_1ST_FLOOR_TEXT_HIGHLIGHT] — opis] 1층 입장 시, 무작위 1등급 <color=#5bffde>기프트</color> <color=#f8c200>{0}개</color> 획득
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_1_TIER_RANDOM_EGO_GIFT_ON_ENTER_1ST_FLOOR_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {0}
   EN: Upon entering Floor 1, gain <color=#f8c200>{0}</color> random Tier 1 <color=#5bffde>E.G.O Gift(s)</color>
   PL: Wejście na 1. piętro: losowe <color=#5bffde>E.G.O Gift</color> rangi 1: <color=#f8c200>{0}</color>
139. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_ENHANCED_SHOP_APPEARANCE_PROB] — opis] <color=#f8c200>강화 상점 등장 확률 +{0}%</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_ENHANCED_SHOP_APPEARANCE_PROB].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, {0}
   EN: <color=#f8c200>+{0}% chance for Super Shop to appear</color>
   PL: <color=#f8c200>Szansa na ulepszony sklep +{0}%</color>
140. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_ENTER_1ST_FLOOR] — opis] 1층 입장 시, <color=#5bffde>인격 레벨</color> +{0}
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_ENTER_1ST_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Upon entering Floor 1, all Identities gain {0} <color=#5bffde>Level(s)</color>
   PL: Wejście na 1. piętro: <color=#5bffde>poziom Tożsamości</color> +{0}
141. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_CLEAR_FLOOR] — opis] 층 클리어 시, <color=#5bffde>인격 레벨</color> +{0} (최대 {1})
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_CLEAR_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}, {1}
   EN: Upon Floor clear, all Identities gain {0} <color=#5bffde>Level(s)</color> (max {1})
   PL: Ukończenie piętra: <color=#5bffde>poziom Tożsamości</color> +{0} (maks. {1})
142. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_CLEAR_FLOOR_TEXT_HIGHLIGHT] — opis] 층 클리어 시, <color=#5bffde>인격 레벨</color> +{0} (최대 <color=#f8c200>{1}</color>)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_CLEAR_FLOOR_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {0}, {1}
   EN: Upon Floor clear, all Identities gain {0} <color=#5bffde>Level(s)</color> (max <color=#f8c200>{1}</color>)
   PL: Ukończenie piętra: <color=#5bffde>poziom Tożsamości</color> +{0} (maks. <color=#f8c200>{1}</color>)
143. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_ENTER_6TH_FLOOR] — opis] <color=#f8c200>6층 입장 시, 인격 레벨 +{0}</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_ENTER_6TH_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, {0}
   EN: <color=#f8c200>Upon entering Floor 6, all Identities gain {0} Level(s)</color>
   PL: <color=#f8c200>Wejście na 6. piętro: poziom Tożsamości +{0}</color>
144. [Tryby lochów i Kolei Refrakcji [MaxSpeedUpAdder] — opis] <color=#5bffde>속도 최댓값</color> +{0}
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=MaxSpeedUpAdder].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: <color=#5bffde>Max Speed</color> +{0}
   PL: Maks. <color=#5bffde>szybkość</color> +{0}
145. [Tryby lochów i Kolei Refrakcji [GiveBuffOnRoundStart] — opis] <color=#5bffde>{1}</color> {2} 얻음
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=GiveBuffOnRoundStart].description
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
146. [Tryby lochów i Kolei Refrakcji [MaxSpeedUpAdder_TEXT_HIGHLIGHT] — opis] <color=#5bffde>속도 최댓값</color> <color=#f8c200>+{0}</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=MaxSpeedUpAdder_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {0}
   EN: <color=#5bffde>Max Speed</color> <color=#f8c200>+{0}</color>
   PL: Maks. <color=#5bffde>szybkość</color> <color=#f8c200>+{0}</color>
147. [Tryby lochów i Kolei Refrakcji [GiveBuffOnRoundStart_TEXT_HIGHLIGHT] — opis] <color=#5bffde>{1}</color> <color=#f8c200>{2}</color> 얻음
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=GiveBuffOnRoundStart_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {1}, {2}
   EN: Gain <color=#f8c200>{2}</color> <color=#5bffde>{1}</color>
   PL: Zyskuje: <color=#5bffde>{1}</color> <color=#f8c200>{2}</color>
148. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP] — opis] 상점 입장 시, 3등급 이하 무작위 <color=#5bffde>합성·판매용 기프트</color> {0}개 획득
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP].description
   (powtórzenie elementu 97 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3RD_FLOOR] — opis] 3층 입장 시, 무작위 3등급 <color=#5bffde>기프트</color> {0}개 획득
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3RD_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Upon entering Floor 3, gain {0} random Tier 3 <color=#5bffde>E.G.O Gift(s)</color>
   PL: Wejście na 3. piętro: losowe <color=#5bffde>E.G.O Gift</color> rangi 3: {0}
150. [Tryby lochów i Kolei Refrakcji [ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE] — opis] 합성 시, 합성 결과(3등급 이상)보다 두 단계 낮은 무작위 <color=#5bffde>기프트</color> 획득 (상점별 1회)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE].description
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
151. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_2] — opis] 상점 입장 시, <color=#5bffde>합성 · 판매용 기프트</color> 1개 획득\n<color=#f8c200>· 5층 이하 : 1~3등급\n· 6층 이상 : 2~3등급</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_2].description
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, \n
   EN: Upon entering a Shop, gain 1 <color=#5bffde>'For Fuse or Sale only E.G.O Gift'</color>\n<color=#f8c200>· Floor 5 or lower : Tier 1~3\n· Floor 6 or higher : Tier 2~3</color>
   PL: Wejście do sklepu: <color=#5bffde>E.G.O Gift do fuzji i sprzedaży</color>: 1\n<color=#f8c200>· Piętro 5 i niższe: rangi 1~3\n· Piętro 6 i wyższe: rangi 2~3</color>
152. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_3] — opis] 상점 입장 시, <color=#5bffde>합성 · 판매용 기프트</color> 1개 획득\n<color=#f8c200>· 5층 이하 : 2~3등급\n· 6층 이상 : 3~4등급</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_3].description
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, \n
   EN: Upon entering a Shop, gain 1 <color=#5bffde>'For Fuse or Sale only E.G.O Gift'</color>\n<color=#f8c200>· Floor 5 or lower : Tier 2~3\n· Floor 6 or higher : Tier 3~4</color>
   PL: Wejście do sklepu: <color=#5bffde>E.G.O Gift do fuzji i sprzedaży</color>: 1\n<color=#f8c200>· Piętro 5 i niższe: rangi 2~3\n· Piętro 6 i wyższe: rangi 3~4</color>
153. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3F_5F] — opis] 3<color=#f8c200>/5층</color> 입장 시, <color=#f8c200>선택한 키워드</color>의 무작위 3등급 <color=#5bffde>기프트</color> 1개 획득
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3F_5F].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, <color=#5bffde>
   EN: Upon entering Floor 3<color=#f8c200>/Floor 5</color>, gain 1 Tier 3 <color=#5bffde>E.G.O Gift</color> from the <color=#f8c200>selected Keyword category</color>
   PL: Wejście na 3.<color=#f8c200> / 5. piętro</color>: losowy <color=#5bffde>E.G.O Gift</color> rangi 3 <color=#f8c200>wybranego słowa kluczowego</color>: 1
154. [Tryby lochów i Kolei Refrakcji [ACQUIRE_4_TIER_RANDOM_EGO_GIFT_ON_ENTER_3F_5F_7F] — opis] 3<color=#f8c200>/5/7층</color> 입장 시, <color=#f8c200>선택한 키워드</color>의 무작위 <color=#f8c200>4등급</color> <color=#5bffde>기프트</color> {0}개 획득
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_4_TIER_RANDOM_EGO_GIFT_ON_ENTER_3F_5F_7F].description
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, <color=#5bffde>, {0}
   EN: Upon entering Floor 3<color=#f8c200>/Floor 5/Floor 7</color>, gain {0} random <color=#f8c200>Tier 4</color> <color=#5bffde>E.G.O Gift(s)</color> from the <color=#f8c200>selected Keyword category</color>
   PL: Wejście na 3.<color=#f8c200> / 5. / 7. piętro</color>: losowe <color=#5bffde>E.G.O Gift</color> <color=#f8c200>rangi 4</color> <color=#f8c200>wybranego słowa kluczowego</color>: {0}
155. [Tryby lochów i Kolei Refrakcji [ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE_1] — opis] 합성 시, 합성 결과(3등급 이상)보다 <color=#f8c200>한 단계</color> 낮은 무작위 <color=#5bffde>기프트</color> 획득 (상점별 1회)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE_1].description
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, <color=#5bffde>
   EN: When Fusing, gain a <color=#5bffde>random additional E.G.O Gift</color> <color=#f8c200>1 Tier</color> below the Fusion result(must be Tier 3 or higher) (once per Shop)
   PL: Fuzja: dodatkowy losowy <color=#5bffde>E.G.O Gift</color> o <color=#f8c200>1 rangę</color> niższy od wyniku fuzji (od 3. rangi; 1 raz na sklep)
156. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR] — opis] 입장 시, 선택한 키워드의 무작위 3등급 <color=#5bffde>기프트</color> 중 {0}개 선택하여 획득 (해당 등급 없을 시, 낮은 등급 출현)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, {0}
   EN: Upon entry, gain {0} Tier 3 <color=#5bffde>E.G.O Gift(s)</color> of your choice for the selected Keyword (if no remaining Gifts meet the conditions, a lower Tier one will appear instead)
   PL: Na wejściu wybierz <color=#5bffde>E.G.O Gift</color> rangi 3 wybranego słowa kluczowego: {0} (gdy brak, pojawi się niższa ranga)
157. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR_TEXT_HIGHLIGHT] — opis] 입장 시, 선택한 키워드의 무작위 3등급 <color=#5bffde>기프트</color> 중 <color=#f8c200>{0}개 선택</color>하여 획득 (해당 등급 없을 시, 낮은 등급 출현)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR_TEXT_HIGHLIGHT].description
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <color=#5bffde>, </color>, <color=#f8c200>, {0}
   EN: Upon entry, gain <color=#f8c200>{0} Tier 3</color> <color=#5bffde>E.G.O Gift(s)</color> <color=#f8c200>of your choice</color> for the selected Keyword (if no remaining Gifts meet the conditions, a lower Tier one will appear instead)
   PL: Na wejściu wybierz <color=#5bffde>E.G.O Gift</color> rangi 3 wybranego słowa kluczowego: <color=#f8c200>{0}</color> (gdy brak, pojawi się niższa ranga)

## Tryby lochów i Kolei Refrakcji: DungeonStartBuffs_MD7
- plik gry: `DungeonStartBuffs_MD7.json`

158. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_START_COST] — opis] 시작 <color=#627eff>코스트</color> +{0}
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_START_COST].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: Starting <color=#627eff>Cost</color> +{0}
   PL: Startowy <color=#627eff>Cost</color> +{0}
159. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_FLOOR_THEME_SLOT] — opis] <color=#627eff>테마팩</color> 목록 +{0}
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_FLOOR_THEME_SLOT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: <color=#627eff>Theme Pack</color> Selection +{0}
   PL: Lista <color=#627eff>Theme Packów</color> +{0}
160. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_SHOP_EGO_GIFT_SLOT] — opis] <color=#627eff>상점 기프트</color> 목록 +{0}
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_SHOP_EGO_GIFT_SLOT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: <color=#627eff>Shop E.G.O Gift</color> Choice +{0}
   PL: Lista <color=#627eff>E.G.O Gift w sklepie</color> +{0}
161. [Tryby lochów i Kolei Refrakcji [FREE_SHOP_REFRESH_EGO_GIFT_ONCE] — opis] <color=#627eff>상점 일반 새로고침</color> {0}회 무료
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=FREE_SHOP_REFRESH_EGO_GIFT_ONCE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: {0} Free <color=#627eff>normal Refresh(es) for Shops</color>
   PL: Darmowe <color=#627eff>zwykłe odświeżenia sklepu</color>: {0}
162. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_START_COST_TEXT_HIGHLIGHT] — opis] 시작 <color=#627eff>코스트</color> <color=#f8c200>+{0}</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_START_COST_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {0}
   EN: Starting <color=#627eff>Cost</color> <color=#f8c200>+{0}</color>
   PL: Startowy <color=#627eff>Cost</color> <color=#f8c200>+{0}</color>
163. [Tryby lochów i Kolei Refrakcji [FREE_SHOP_REFRESH_EGO_GIFT_ONCE_TEXT_HIGHLIGHT] — opis] <color=#627eff>상점 일반 새로고침</color> <color=#f8c200>{0}회</color> 무료
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=FREE_SHOP_REFRESH_EGO_GIFT_ONCE_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {0}
   EN: <color=#f8c200>{0}</color> Free <color=#627eff>normal Refresh(es) for Shops</color>
   PL: Darmowe <color=#627eff>zwykłe odświeżenia sklepu</color>: <color=#f8c200>{0}</color>
164. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_COST_RATE_ON_CLEAR_FLOOR] — opis] 층 이동 시, 보유 <color=#627eff>코스트</color> {0}% 증가 (최대 {1})
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_COST_RATE_ON_CLEAR_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}, {1}
   EN: When moving to the next floor, increase current <color=#627eff>Cost balance</color> by {0}% (max {1})
   PL: Przejście na piętro: posiadany <color=#627eff>Cost</color> +{0}% (maks. {1})
165. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE] — opis] <color=#627eff>기프트 판매 비용</color> {0}% 증가 (상점별 1회)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: Increase <color=#627eff>E.G.O Gift sale price</color> by {0}% (once per Shop)
   PL: <color=#627eff>Cena sprzedaży E.G.O Gift</color> +{0}% (1 raz na sklep)
166. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_COST_RATE_ON_CLEAR_FLOOR_TEXT_HIGHLIGHT] — opis] 층 이동 시, 보유 <color=#627eff>코스트</color> <color=#f8c200>{0}%</color> 증가 (최대 <color=#f8c200>{1}</color>)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_COST_RATE_ON_CLEAR_FLOOR_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {0}, {1}
   EN: When moving to the next floor, increase current <color=#627eff>Cost balance</color> by <color=#f8c200>{0}%</color> (max <color=#f8c200>{1}</color>)
   PL: Przejście na piętro: posiadany <color=#627eff>Cost</color> <color=#f8c200>+{0}%</color> (maks. <color=#f8c200>{1}</color>)
167. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE_TEXT_HIGHLIGHT] — opis] <color=#627eff>기프트 판매 비용</color> <color=#f8c200>{0}%</color> 증가 (상점별 1회)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {0}
   EN: Increase <color=#627eff>E.G.O Gift sale price</color> by <color=#f8c200>{0}%</color> (once per Shop)
   PL: <color=#627eff>Cena sprzedaży E.G.O Gift</color> <color=#f8c200>+{0}%</color> (1 raz na sklep)
168. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_FLOOR_THEME_REFRESH] — opis] <color=#627eff>테마팩 새로고침</color> 횟수 +{0}
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_FLOOR_THEME_REFRESH].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: <color=#627eff>Theme Pack Refresh </color> Chance +{0}
   PL: <color=#627eff>Odświeżenia Theme Packów</color> +{0}
169. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_SELECT_NEW_FLOOR_THEME] — opis] 기록 없는 테마팩 선택 시, 모든 <color=#627eff>인격 레벨</color> +{0} (최대 9)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_SELECT_NEW_FLOOR_THEME].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: When choosing a new Theme Pack for the first time, all Identities gain +{0} <color=#627eff>Level(s)</color> (max 9)
   PL: Wybór nieodnotowanego Theme Packa: <color=#627eff>poziom Tożsamości</color> +{0} (maks. 9)
170. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_FLOOR_THEME_REFRESH_TEXT_HIGHLIGHT] — opis] <color=#627eff>테마팩 새로고침</color> 횟수 <color=#f8c200>+{0}</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_FLOOR_THEME_REFRESH_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {0}
   EN: <color=#627eff>Theme Pack Refresh </color> Chance <color=#f8c200>+{0}</color>
   PL: <color=#627eff>Odświeżenia Theme Packów</color> <color=#f8c200>+{0}</color>
171. [Tryby lochów i Kolei Refrakcji [GiveBuffOnRSOnNewFloorTheme] — opis] <color=#f8c200>기록 없는 테마팩 전투 ({4}층 이하)에서 {1} {2} 얻음</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=GiveBuffOnRSOnNewFloorTheme].description
   (powtórzenie elementu 127 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Tryby lochów i Kolei Refrakcji [GiveBuffOnRSOnThemePackUnlockCount] — opis] <color=#f8c200>테마팩 도감의 테마팩이 {4}개 이상 해금되어 있으면, {1} {2} 얻음</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=GiveBuffOnRSOnThemePackUnlockCount].description
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
173. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_START_EGO_GIFT_SELECT] — opis] 시작 <color=#627eff>기프트</color> 수 +{0}
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_START_EGO_GIFT_SELECT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: Starting <color=#627eff>E.G.O Gift</color> Choice +{0}
   PL: Liczba startowych <color=#627eff>E.G.O Gift</color> +{0}
174. [Tryby lochów i Kolei Refrakcji [ACQUIRE_COST_AFTER_SELECT_STARLIGHT_BATTLE_REWARD] — opis] <color=#f8c200>전투 보상 카드에서 별빛 선택 시, 코스트 +{0}</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_COST_AFTER_SELECT_STARLIGHT_BATTLE_REWARD].description
   (powtórzenie elementu 130 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
175. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_COST_AFTER_WIN_BATTLE] — opis] 전투 보상 <color=#627eff>코스트</color> +{0}%
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_COST_AFTER_WIN_BATTLE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: Encounter Reward <color=#627eff>Cost</color> +{0}%
   PL: <color=#627eff>Cost</color> z nagród za walkę +{0}%
176. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_SHOP_HIGH_TIER_EGO_GIFT_CHANCE] — opis] 상점에서 <color=#627eff>높은 등급 기프트 등장 확률 상승</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_SHOP_HIGH_TIER_EGO_GIFT_CHANCE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>
   EN: <color=#627eff>Greater chance for high Tier E.G.O Gifts</color> to appear in Shops
   PL: Większa <color=#627eff>szansa na E.G.O Gift wysokiej rangi</color> w sklepie
177. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_COST_AFTER_WIN_BATTLE_TEXT_HIGHLIGHT] — opis] 전투 보상 <color=#627eff>코스트</color> <color=#f8c200>+{0}%</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_COST_AFTER_WIN_BATTLE_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {0}
   EN: Encounter Reward <color=#627eff>Cost</color> <color=#f8c200>+{0}%</color>
   PL: <color=#627eff>Cost</color> z nagród za walkę <color=#f8c200>+{0}%</color>
178. [Tryby lochów i Kolei Refrakcji [ACQUIRE_COST_BY_EGOGIFT_TIER_TOTAL_ON_ENTER_SHOP] — opis] <color=#f8c200>상점 입장 시, 보유한 기프트 등급 합계만큼 코스트 획득 (최대 {1})</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_COST_BY_EGOGIFT_TIER_TOTAL_ON_ENTER_SHOP].description
   (powtórzenie elementu 134 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Tryby lochów i Kolei Refrakcji [FREE_SHOP_KEYWORD_REFRESH_EGO_GIFT_ONCE] — opis] <color=#627eff>상점 키워드 새로고침</color> {0}회 무료
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=FREE_SHOP_KEYWORD_REFRESH_EGO_GIFT_ONCE].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: {0} Free <color=#627eff>Keyword Refresh(es) for Shops</color>
   PL: Darmowe <color=#627eff>odświeżenia słowa kluczowego</color> w sklepie: {0}
180. [Tryby lochów i Kolei Refrakcji [ACQUIRE_1_TIER_RANDOM_EGO_GIFT_ON_ENTER_1ST_FLOOR] — opis] 1층 입장 시, 무작위 1등급 <color=#627eff>기프트</color> {0}개 획득
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_1_TIER_RANDOM_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: Upon entering Floor 1, gain {0} random Tier 1 <color=#627eff>E.G.O Gift(s)</color>
   PL: Wejście na 1. piętro: losowe <color=#627eff>E.G.O Gift</color> rangi 1: {0}
181. [Tryby lochów i Kolei Refrakcji [FREE_SHOP_KEYWORD_REFRESH_EGO_GIFT_ONCE_TEXT_HIGHLIGHT] — opis] <color=#627eff>상점 키워드 새로고침</color> <color=#f8c200>{0}회</color> 무료
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=FREE_SHOP_KEYWORD_REFRESH_EGO_GIFT_ONCE_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {0}
   EN: <color=#f8c200>{0}</color> Free <color=#627eff>Keyword Refresh(es) for Shops</color>
   PL: Darmowe <color=#627eff>odświeżenia słowa kluczowego</color> w sklepie: <color=#f8c200>{0}</color>
182. [Tryby lochów i Kolei Refrakcji [ACQUIRE_1_TIER_RANDOM_EGO_GIFT_ON_ENTER_1ST_FLOOR_TEXT_HIGHLIGHT] — opis] 1층 입장 시, 무작위 1등급 <color=#627eff>기프트</color> <color=#f8c200>{0}개</color> 획득
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_1_TIER_RANDOM_EGO_GIFT_ON_ENTER_1ST_FLOOR_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {0}
   EN: Upon entering Floor 1, gain <color=#f8c200>{0}</color> random Tier 1 <color=#627eff>E.G.O Gift(s)</color>
   PL: Wejście na 1. piętro: losowe <color=#627eff>E.G.O Gift</color> rangi 1: <color=#f8c200>{0}</color>
183. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_ENHANCED_SHOP_APPEARANCE_PROB] — opis] <color=#f8c200>강화 상점 등장 확률 +{0}%</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_ENHANCED_SHOP_APPEARANCE_PROB].description
   (powtórzenie elementu 139 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_ENTER_1ST_FLOOR] — opis] 1층 입장 시, <color=#627eff>인격 레벨</color> +{0}
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_ENTER_1ST_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: Upon entering Floor 1, all Identities gain {0} <color=#627eff>Level(s)</color>
   PL: Wejście na 1. piętro: <color=#627eff>poziom Tożsamości</color> +{0}
185. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_CLEAR_FLOOR] — opis] 층 클리어 시, <color=#627eff>인격 레벨</color> +{0} (최대 {1})
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_CLEAR_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}, {1}
   EN: Upon Floor clear, all Identities gain {0} <color=#627eff>Level(s)</color> (max {1})
   PL: Ukończenie piętra: <color=#627eff>poziom Tożsamości</color> +{0} (maks. {1})
186. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_CLEAR_FLOOR_TEXT_HIGHLIGHT] — opis] 층 클리어 시, <color=#627eff>인격 레벨</color> +{0} (최대 <color=#f8c200>{1}</color>)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_CLEAR_FLOOR_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {0}, {1}
   EN: Upon Floor clear, all Identities gain {0} <color=#627eff>Level(s)</color> (max <color=#f8c200>{1}</color>)
   PL: Ukończenie piętra: <color=#627eff>poziom Tożsamości</color> +{0} (maks. <color=#f8c200>{1}</color>)
187. [Tryby lochów i Kolei Refrakcji [ADDITIONAL_PERSONALITY_LEVEL_ON_ENTER_6TH_FLOOR] — opis] <color=#f8c200>6층 입장 시, 인격 레벨 +{0}</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_PERSONALITY_LEVEL_ON_ENTER_6TH_FLOOR].description
   (powtórzenie elementu 143 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
188. [Tryby lochów i Kolei Refrakcji [MaxSpeedUpAdder] — opis] <color=#627eff>속도 최댓값</color> +{0}
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=MaxSpeedUpAdder].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: <color=#627eff>Max Speed</color> +{0}
   PL: Maks. <color=#627eff>szybkość</color> +{0}
189. [Tryby lochów i Kolei Refrakcji [GiveBuffOnRoundStart] — opis] <color=#627eff>{1}</color> {2} 얻음
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=GiveBuffOnRoundStart].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {1}, {2}
   EN: Gain {2} <color=#627eff>{1}</color>
   PL: Zyskuje: <color=#627eff>{1}</color> {2}
190. [Tryby lochów i Kolei Refrakcji [MaxSpeedUpAdder_TEXT_HIGHLIGHT] — opis] <color=#627eff>속도 최댓값</color> <color=#f8c200>+{0}</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=MaxSpeedUpAdder_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {0}
   EN: <color=#627eff>Max Speed</color> <color=#f8c200>+{0}</color>
   PL: Maks. <color=#627eff>szybkość</color> <color=#f8c200>+{0}</color>
191. [Tryby lochów i Kolei Refrakcji [GiveBuffOnRoundStart_TEXT_HIGHLIGHT] — opis] <color=#627eff>{1}</color> <color=#f8c200>{2}</color> 얻음
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=GiveBuffOnRoundStart_TEXT_HIGHLIGHT].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {1}, {2}
   EN: Gain <color=#f8c200>{2}</color> <color=#627eff>{1}</color>
   PL: Zyskuje: <color=#627eff>{1}</color> <color=#f8c200>{2}</color>
192. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP] — opis] 상점 입장 시, 3등급 이하 무작위 <color=#627eff>합성·판매용 기프트</color> {0}개 획득
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: Upon entering a Shop, gain {0} random Tier 3 or less <color=#627eff>For Fuse or Sale only E.G.O Gift(s)</color>
   PL: Wejście do sklepu: losowe <color=#627eff>E.G.O Gift do fuzji i sprzedaży</color> rangi 3 lub niższej: {0}
193. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3RD_FLOOR] — opis] 3층 입장 시, 무작위 3등급 <color=#627eff>기프트</color> {0}개 획득
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3RD_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: Upon entering Floor 3, gain {0} random Tier 3 <color=#627eff>E.G.O Gift(s)</color>
   PL: Wejście na 3. piętro: losowe <color=#627eff>E.G.O Gift</color> rangi 3: {0}
194. [Tryby lochów i Kolei Refrakcji [ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE] — opis] 합성 시, 합성 결과(3등급 이상)보다 두 단계 낮은 무작위 <color=#627eff>기프트</color> 획득 (상점별 1회)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE].description
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>
   EN: When Fusing, gain a <color=#627eff>random additional E.G.O Gift</color> 2 Tiers below the Fusion result(must be Tier 3 or higher) (once per Shop)
   PL: Fuzja: dodatkowy losowy <color=#627eff>E.G.O Gift</color> o 2 rangi niższy od wyniku fuzji (od 3. rangi; 1 raz na sklep)
195. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_2] — opis] 상점 입장 시, <color=#627eff>합성 · 판매용 기프트</color> 1개 획득\n<color=#f8c200>· 5층 이하 : 1~3등급\n· 6층 이상 : 2~3등급</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_2].description
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, \n
   EN: Upon entering a Shop, gain 1 <color=#627eff>'For Fuse or Sale only E.G.O Gift'</color>\n<color=#f8c200>· Floor 5 or lower : Tier 1~3\n· Floor 6 or higher : Tier 2~3</color>
   PL: Wejście do sklepu: <color=#627eff>E.G.O Gift do fuzji i sprzedaży</color>: 1\n<color=#f8c200>· Piętro 5 i niższe: rangi 1~3\n· Piętro 6 i wyższe: rangi 2~3</color>
196. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_3] — opis] 상점 입장 시, <color=#627eff>합성 · 판매용 기프트</color> 1개 획득\n<color=#f8c200>· 5층 이하 : 2~3등급\n· 6층 이상 : 3~4등급</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_3].description
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, \n
   EN: Upon entering a Shop, gain 1 <color=#627eff>'For Fuse or Sale only E.G.O Gift'</color>\n<color=#f8c200>· Floor 5 or lower : Tier 2~3\n· Floor 6 or higher : Tier 3~4</color>
   PL: Wejście do sklepu: <color=#627eff>E.G.O Gift do fuzji i sprzedaży</color>: 1\n<color=#f8c200>· Piętro 5 i niższe: rangi 2~3\n· Piętro 6 i wyższe: rangi 3~4</color>
197. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3F_5F] — opis] 3<color=#f8c200>/5층</color> 입장 시, <color=#f8c200>선택한 키워드</color>의 무작위 3등급 <color=#627eff>기프트</color> 1개 획득
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3F_5F].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, <color=#627eff>
   EN: Upon entering Floor 3<color=#f8c200>/Floor 5</color>, gain 1 Tier 3 <color=#627eff>E.G.O Gift</color> from the <color=#f8c200>selected Keyword category</color>
   PL: Wejście na 3.<color=#f8c200> / 5. piętro</color>: losowy <color=#627eff>E.G.O Gift</color> rangi 3 <color=#f8c200>wybranego słowa kluczowego</color>: 1
198. [Tryby lochów i Kolei Refrakcji [ACQUIRE_4_TIER_RANDOM_EGO_GIFT_ON_ENTER_3F_5F_7F] — opis] 3<color=#f8c200>/5/7층</color> 입장 시, <color=#f8c200>선택한 키워드</color>의 무작위 <color=#f8c200>4등급</color> <color=#627eff>기프트</color> {0}개 획득
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_4_TIER_RANDOM_EGO_GIFT_ON_ENTER_3F_5F_7F].description
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, <color=#627eff>, {0}
   EN: Upon entering Floor 3<color=#f8c200>/Floor 5/Floor 7</color>, gain {0} random <color=#f8c200>Tier 4</color> <color=#627eff>E.G.O Gift(s)</color> from the <color=#f8c200>selected Keyword category</color>
   PL: Wejście na 3.<color=#f8c200> / 5. / 7. piętro</color>: losowe <color=#627eff>E.G.O Gift</color> <color=#f8c200>rangi 4</color> <color=#f8c200>wybranego słowa kluczowego</color>: {0}
199. [Tryby lochów i Kolei Refrakcji [ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE_1] — opis] 합성 시, 합성 결과(3등급 이상)보다 <color=#f8c200>한 단계</color> 낮은 무작위 <color=#627eff>기프트</color> 획득 (상점별 1회)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE_1].description
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, <color=#627eff>
   EN: When Fusing, gain a <color=#627eff>random additional E.G.O Gift</color> <color=#f8c200>1 Tier</color> below the Fusion result(must be Tier 3 or higher) (once per Shop)
   PL: Fuzja: dodatkowy losowy <color=#627eff>E.G.O Gift</color> o <color=#f8c200>1 rangę</color> niższy od wyniku fuzji (od 3. rangi; 1 raz na sklep)
200. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR] — opis] 입장 시, 선택한 키워드의 무작위 3등급 <color=#627eff>기프트</color> 중 {0}개 선택하여 획득 (해당 등급 없을 시, 낮은 등급 출현)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, {0}
   EN: Upon entry, gain {0} Tier 3 <color=#627eff>E.G.O Gift(s)</color> of your choice for the selected Keyword (if no remaining Gifts meet the conditions, a lower Tier one will appear instead)
   PL: Na wejściu wybierz <color=#627eff>E.G.O Gift</color> rangi 3 wybranego słowa kluczowego: {0} (gdy brak, pojawi się niższa ranga)
201. [Tryby lochów i Kolei Refrakcji [ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR_TEXT_HIGHLIGHT] — opis] 입장 시, 선택한 키워드의 무작위 3등급 <color=#627eff>기프트</color> 중 <color=#f8c200>{0}개 선택</color>하여 획득 (해당 등급 없을 시, 낮은 등급 출현)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR_TEXT_HIGHLIGHT].description
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>, <color=#f8c200>, {0}
   EN: Upon entry, gain <color=#f8c200>{0} Tier 3</color> <color=#627eff>E.G.O Gift(s)</color> <color=#f8c200>of your choice</color> for the selected Keyword (if no remaining Gifts meet the conditions, a lower Tier one will appear instead)
   PL: Na wejściu wybierz <color=#627eff>E.G.O Gift</color> rangi 3 wybranego słowa kluczowego: <color=#f8c200>{0}</color> (gdy brak, pojawi się niższa ranga)
202. [Tryby lochów i Kolei Refrakcji [ACQUIRE_1_TIER_MATERIAL_EGO_GIFT_ON_ENTER_1ST_FLOOR] — opis] 입장 시, <color=#627eff>어두운 잔영</color> 1개 획득
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_1_TIER_MATERIAL_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, </color>
   EN: Upon entry, gain 1 <color=#627eff>Dark Vestige</color>
   PL: Na wejściu: <color=#627eff>Mroczny powidok</color>: 1
203. [Tryby lochów i Kolei Refrakcji [ACQUIRE_12_TIER_MATERIAL_EGO_GIFT_ON_ENTER_1ST_FLOOR] — opis] 입장 시, <color=#627eff>어두운 잔영, <color=#f8c200>아스라한 잔영</color></color> 각각 1개 획득
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_12_TIER_MATERIAL_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, <color=#f8c200>, </color>
   EN: Upon entry, gain 1 <color=#627eff>Dark Vestige</color> and 1 <color=#f8c200>Faint Vestige</color> each
   PL: Na wejściu po 1: <color=#627eff>Mroczny powidok, <color=#f8c200>Nikły powidok</color></color>
204. [Tryby lochów i Kolei Refrakcji [ACQUIRE_123_TIER_MATERIAL_EGO_GIFT_ON_ENTER_1ST_FLOOR] — opis] 입장 시, <color=#627eff>어두운 잔영, <color=#f8c200>아스라한 잔영, 빛나는 잔영</color></color> 각각 1개 획득
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_123_TIER_MATERIAL_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#627eff>, <color=#f8c200>, </color>
   EN: Upon entry, gain 1 <color=#627eff>Dark Vestige</color>,1 <color=#f8c200>Faint Vestige, and 1 Twinkling Vestige</color> each
   PL: Na wejściu po 1: <color=#627eff>Mroczny powidok, <color=#f8c200>Nikły powidok, Jasny powidok</color></color>

## Tryby lochów i Kolei Refrakcji: HellsChickenDungeonNode
- plik gry: `HellsChickenDungeonNode.json`

205. [Tryby lochów i Kolei Refrakcji [910301] — tytuł] 고소한 향을 따라서
   źródło: HellsChickenDungeonNode.json :: dataList[id=910301].title
   limit: do 40 znaków
   EN: Following a Crispy Scent
   PL: Za chrupiącym zapachem
206. [Tryby lochów i Kolei Refrakcji [910301] — opis] 어디선가 바삭하고 고소한 향이 솔솔 올라온다.
   źródło: HellsChickenDungeonNode.json :: dataList[id=910301].desc
   limit: do 120 znaków
   EN: A waft of something crisp and well-roasted tickles the nose.
   PL: Skądś snuje się zapach czegoś chrupiącego i przyrumienionego.
207. [Tryby lochów i Kolei Refrakcji [910701] — tytuł] 김삿갓의 심상
   źródło: HellsChickenDungeonNode.json :: dataList[id=910701].title
   limit: do 40 znaków
   EN: Bamboo-hatted Kim's Fathoms
   PL: Wyobrażenia Kima w Kapeluszu
208. [Tryby lochów i Kolei Refrakcji [910701] — opis] 일렁이는 심상 속으로,\n시릴 정도로 푸른 밤의 거리가 보인다.
   źródło: HellsChickenDungeonNode.json :: dataList[id=910701].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: In the shimmering fathoms of ego,\nA painfully pale nightly trail unfolds before us.
   PL: W głąb falujących wyobrażeń:\nwidać ulicę w noc błękitną aż do bólu.
209. [Tryby lochów i Kolei Refrakcji [910901] — tytuł] 시간살인마의 심상
   źródło: HellsChickenDungeonNode.json :: dataList[id=910901].title
   limit: do 40 znaków
   EN: Time Ripper's Fathoms
   PL: Wyobrażenia Rozpruwacza Czasu
210. [Tryby lochów i Kolei Refrakcji [911401] — tytuł] 호엔하임의 심상
   źródło: HellsChickenDungeonNode.json :: dataList[id=911401].title
   limit: do 40 znaków
   EN: Hohenheim's Fathoms
   PL: Wyobrażenia Hohenheima
211. [Tryby lochów i Kolei Refrakcji [912401] — tytuł] 호엔하임의 심상
   źródło: HellsChickenDungeonNode.json :: dataList[id=912401].title
   (powtórzenie elementu 210 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
212. [Tryby lochów i Kolei Refrakcji [912711] — tytuł] ???의 심상
   źródło: HellsChickenDungeonNode.json :: dataList[id=912711].title
   limit: do 40 znaków
   EN: ???'s Fathoms
   PL: Wyobrażenia ???

## Tryby lochów i Kolei Refrakcji: MirrorDungeonAbName
- plik gry: `MirrorDungeonAbName.json`

213. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9001] — tekst] 지옥나비의 꿈
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9001].content
   limit: do 120 znaków
   EN: Hellterfly’s Dream
   PL: Sen Piekielnego Motyla
214. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9002] — tekst] 도착증
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9002].content
   limit: do 120 znaków
   EN: Perversion
   PL: Perwersja
215. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9003] — tekst] 재에서 재로
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9003].content
   limit: do 120 znaków
   EN: Ashes to Ashes
   PL: Z popiołu w popiół
216. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9004] — tekst] 혈액 포집팩
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9004].content
   limit: do 120 znaków
   EN: Phlebotomy Pack
   PL: Zestaw do pobierania krwi
217. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9005] — tekst] 상처붙이
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9005].content
   limit: do 120 znaków
   EN: Wound Clerid
   PL: Plaster na ranę
218. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9006] — tekst] 커피와 종이학
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9006].content
   limit: do 120 znaków
   EN: Coffee and Cranes
   PL: Kawa i papierowe żurawie
219. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9007] — tekst] 주홍 나방떼
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9007].content
   limit: do 120 znaków
   EN: Eclipse of Scarlet Moths
   PL: Chmara szkarłatnych ciem
220. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9008] — tekst] 늘어붙은 쇠말뚝
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9008].content
   limit: do 120 znaków
   EN: Grimy Iron Stake
   PL: Lepki żelazny pal
221. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9009] — tekst] 작열우모
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9009].content
   limit: do 120 znaków
   EN: Fiery Down
   PL: Rozżarzony Puch
222. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9010] — tekst] 블러디가젯
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9010].content
   limit: do 120 znaków
   EN: Bloody Gadget
   PL: Bloody Gadget
223. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9011] — tekst] 여우비
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9011].content
   limit: do 120 znaków
   EN: Sunshower
   PL: Ślepy Deszcz
224. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9012] — tekst] 오늘의 표정
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9012].content
   limit: do 120 znaków
   EN: Today’s Expression
   PL: Dzisiejsza mina
225. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9013] — tekst] 부적 묶음
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9013].content
   limit: do 120 znaków
   EN: Talisman Bundle
   PL: Pęk Talizmanów
226. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9014] — tekst] 녹슨 기념 주화
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9014].content
   limit: do 120 znaków
   EN: Rusty Commemorative Coin
   PL: Zardzewiała Moneta Pamiątkowa
227. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9015] — tekst] 고혈
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9015].content
   limit: do 120 znaków
   EN: Blood, Sweat, and Tears
   PL: Krwawica
228. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9016] — tekst] 초록빛 결실
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9016].content
   limit: do 120 znaków
   EN: Green Spirit
   PL: Zielony Plon
229. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9017] — tekst] 문자 석판
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9017].content
   limit: do 120 znaków
   EN: Lithograph
   PL: Kamienna tablica z pismem
230. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9018] — tekst] 장미 면류관
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9018].content
   limit: do 120 znaków
   EN: Crown of Roses
   PL: Korona z róż
231. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9019] — tekst] 끈적거리는 진액
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9019].content
   limit: do 120 znaków
   EN: Sticky Muck
   PL: Lepka Maź
232. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9020] — tekst] 흰 국화
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9020].content
   limit: do 120 znaków
   EN: White Chrysanthemum
   PL: Biała chryzantema
233. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9021] — tekst] 쪽빛 지포라이터
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9021].content
   limit: do 120 znaków
   EN: Blue Zippo Lighter
   PL: Indygowa Zapalniczka Zippo
234. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9022] — tekst] 환상통
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9022].content
   limit: do 120 znaków
   EN: Phantom Pain
   PL: Ból fantomowy
235. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9023] — tekst] 벼락 가지
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9023].content
   limit: do 120 znaków
   EN: Thunderbranch
   PL: Gałąź gromu
236. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9024] — tekst] 녹아내린 눈알
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9024].content
   limit: do 120 znaków
   EN: Melty Eyeball
   PL: Roztopiona gałka oczna
237. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9025] — tekst] 잿빛 코트
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9025].content
   limit: do 120 znaków
   EN: Grey Coat
   PL: Popielaty płaszcz
238. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9026] — tekst] 대기만성형 타투
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9026].content
   limit: do 120 znaków
   EN: Late-bloomer’s Tattoo
   PL: Tatuaż późnego rozkwitu
239. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9027] — tekst] 가장 낮은 별
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9027].content
   limit: do 120 znaków
   EN: Lowest Star
   PL: Najniższa gwiazda
240. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9028] — tekst] 편견
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9028].content
   limit: do 120 znaków
   EN: Prejudice
   PL: Uprzedzenie
241. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9029] — tekst] 작고 나쁠 인형
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9029].content
   limit: do 120 znaków
   EN: Little and To-be-Naughty Plushie
   PL: Maskotka, z której wyrośnie licho
242. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9030] — tekst] 수집하는 해골
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9030].content
   limit: do 120 znaków
   EN: Gathering Skulls
   PL: Czaszka zbieraczka
243. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9031] — tekst] 닉시 다이버전스
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9031].content
   limit: do 120 znaków
   EN: Nixie Divergence
   PL: Nixie Divergence
244. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9032] — tekst] 꿈을 꾸는 전기양
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9032].content
   limit: do 120 znaków
   EN: Dreaming Electric Sheep
   PL: Śniąca elektryczna owca
245. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9033] — tekst] 근무용 통상 배터리
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9033].content
   limit: do 120 znaków
   EN: Standard-duty Battery
   PL: Służbowa Bateria Standardowa
246. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9034] — tekst] 일점타격논리회로
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9034].content
   limit: do 120 znaków
   EN: Pinpoint Logic Circuit
   PL: Obwód Logiczny Punktowego Uderzenia
247. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9035] — tekst] 저주 인형
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9035].content
   limit: do 120 znaków
   EN: Voodoo Doll
   PL: Laleczka Klątwy
248. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9036] — tekst] 카르밀라
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9036].content
   limit: do 120 znaków
   EN: Carmilla
   PL: Carmilla
249. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9037] — tekst] 플라스크 속의 아이
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9037].content
   limit: do 120 znaków
   EN: Child within a Flask
   PL: Dziecię w kolbie
250. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9038] — tekst] 환상 사냥
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9038].content
   limit: do 120 znaków
   EN: Illusory Hunt
   PL: Iluzoryczne Łowy
251. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9039] — tekst] 귀로
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9039].content
   limit: do 120 znaków
   EN: Homeward
   PL: Droga do domu
252. [Tryby lochów i Kolei Refrakcji [mirrordungeon_egogift_temp_ab_name_9040] — tekst] 내일의 운세
   źródło: MirrorDungeonAbName.json :: dataList[id=mirrordungeon_egogift_temp_ab_name_9040].content
   limit: do 120 znaków
   EN: Tomorrow’s Fortune
   PL: Wróżba na jutro

## Tryby lochów i Kolei Refrakcji: MirrorDungeonBattleRewardCase
- plik gry: `MirrorDungeonBattleRewardCase.json`

253. [Tryby lochów i Kolei Refrakcji [dungeon_battle_reward_case_format_cost_acquisition] — tekst] 코스트 {0} 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_cost_acquisition].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gain {0} Cost
   PL: Cost +{0}
254. [Tryby lochów i Kolei Refrakcji [dungeon_battle_reward_case_format_cost_and_gift_acquisition] — tekst] 코스트 {0} 획득\n{1}% 확률로 {2}등급 이하의 무작위 (입장 시 선택한 키워드) E.G.O 기프트 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_cost_and_gift_acquisition].content
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, \n
   EN: Gain {0} Cost\n{1}% chance to gain a random Tier {2} or lower E.G.O Gift of the Keyword Category selected at the start of the Mirror Dungeon
   PL: Cost +{0}\n{1}% szans na losowy E.G.O Gift rangi {2} lub niższej (ze słowa kluczowego wybranego na wejściu)
255. [Tryby lochów i Kolei Refrakcji [dungeon_battle_reward_case_format_cost_and_all_tier_gift_acquisition] — tekst] 코스트 {0} 획득\n{1}% 확률로 무작위 E.G.O 기프트 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_cost_and_all_tier_gift_acquisition].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, \n
   EN: Gain {0} Cost\n{1}% chance to gain a random E.G.O Gift
   PL: Cost +{0}\n{1}% szans na losowy E.G.O Gift
256. [Tryby lochów i Kolei Refrakcji [dungeon_battle_reward_case_format_random_gift_acquisition] — tekst] {0}등급 무작위 E.G.O 기프트 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_random_gift_acquisition].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gain a random Tier {0} E.G.O Gift
   PL: Losowy E.G.O Gift rangi {0}
257. [Tryby lochów i Kolei Refrakcji [dungeon_battle_reward_case_format_chip_acquisition] — tekst] 최종 클리어 시, 별빛 {0} 추가 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_chip_acquisition].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Gain additional {0} Starlight upon clearing the Mirror Dungeon
   PL: Po ukończeniu lochu: dodatkowe Światło Gwiazd: {0}
258. [Tryby lochów i Kolei Refrakcji [dungeon_battle_reward_case_format_random_ego_resource_acquisition] — tekst] 무작위 E.G.O 자원 {0}종 +{1}
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_random_ego_resource_acquisition].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: E.G.O Resource +{1} for {0} different Affinities
   PL: {0} losowe zasoby E.G.O +{1}
259. [Tryby lochów i Kolei Refrakcji [dungeon_battle_reward_case_format_least_ego_resource_acquisition] — tekst] 제일 적은 E.G.O 자원 {0}종 +{1}
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_least_ego_resource_acquisition].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: E.G.O Resource +{1} for {0} of the least-owned Affinities
   PL: {0} najmniej liczne zasoby E.G.O +{1}
260. [Tryby lochów i Kolei Refrakcji [dungeon_battle_reward_case_format_cost_and_gift_acquisition_from_start_keyword] — tekst] 코스트 {0} 획득\n{1}% 확률로 {2}등급 무작위 {3} E.G.O 기프트 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_cost_and_gift_acquisition_from_start_keyword].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, {3}, \n
   EN: Gain {0} Cost\n{1}% chance to gain a random Tier {2} {3} E.G.O Gift
   PL: Cost +{0}\n{1}% szans na losowy E.G.O Gift ({3}) rangi {2}
261. [Tryby lochów i Kolei Refrakcji [dungeon_battle_reward_case_format_cost_and_gift_acquisition_from_start_keyword_none_or_random] — tekst] 코스트 {0} 획득\n{1}% 확률로 {2}등급 무작위 E.G.O 기프트 획득
   źródło: MirrorDungeonBattleRewardCase.json :: dataList[id=dungeon_battle_reward_case_format_cost_and_gift_acquisition_from_start_keyword_none_or_random].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, \n
   EN: Gain {0} Cost\n{1}% chance to gain a random Tier {2} E.G.O Gift
   PL: Cost +{0}\n{1}% szans na losowy E.G.O Gift rangi {2}

## Tryby lochów i Kolei Refrakcji: MirrorDungeonName
- plik gry: `MirrorDungeonName.json`

262. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_1] — tekst] 시작의 거울
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_1].content
   limit: do 120 znaków
   EN: Mirror of the Beginning
   PL: Lustro Początku
263. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_2] — tekst] 거울의 거울
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_2].content
   limit: do 120 znaków
   EN: Mirror of Mirrors
   PL: Lustro w Lustrze
264. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_1_0] — tekst] 시작의 거울
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_1_0].content
   (powtórzenie elementu 262 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_2_0] — tekst] 거울의 거울 - 보통 난이도
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_2_0].content
   limit: do 120 znaków
   EN: Mirror of Mirrors - Normal
   PL: Lustro w Lustrze - poziom Normal
266. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_2_1] — tekst] 거울의 거울 - 어려움 난이도
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_2_1].content
   limit: do 120 znaków
   EN: Mirror of Mirrors - Hard
   PL: Lustro w Lustrze - poziom Hard
267. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_3] — tekst] 호수의 거울
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_3].content
   limit: do 120 znaków
   EN: Mirror of the Lake
   PL: Lustro Jeziora
268. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_3_0] — tekst] 호수의 거울 - 일반 난이도
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_3_0].content
   limit: do 120 znaków
   EN: Mirror of the Lake - Normal
   PL: Lustro Jeziora - poziom Normal
269. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_3_1] — tekst] 호수의 거울 - 어려움 난이도
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_3_1].content
   limit: do 120 znaków
   EN: Mirror of the Lake - Hard
   PL: Lustro Jeziora - poziom Hard
270. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_4] — tekst] 폭풍의 거울
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_4].content
   limit: do 120 znaków
   EN: Mirror of the Wuthering
   PL: Wichrowe Lustro
271. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_4_0] — tekst] 폭풍의 거울 - 시뮬레이션 난이도
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_4_0].content
   limit: do 120 znaków
   EN: Mirror of the Wuthering - Simulation
   PL: Wichrowe Lustro - poziom Symulacja
272. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_4_1] — tekst] 폭풍의 거울 - 리토르넬로 난이도
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_4_1].content
   limit: do 120 znaków
   EN: Mirror of the Wuthering - Ritornello
   PL: Wichrowe Lustro - poziom Ritornello
273. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_5] — tekst] 꿈결의 거울
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_5].content
   limit: do 120 znaków
   EN: Mirror of the Dreaming
   PL: Lustro Snów
274. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_5_0] — tekst] 꿈결의 거울 [NORMAL]
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_5_0].content
   limit: do 120 znaków
   EN: Mirror of the Dreaming [NORMAL]
   PL: Lustro Snów [NORMAL]
275. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_5_1] — tekst] 꿈결의 거울 [HARD]
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_5_1].content
   limit: do 120 znaków
   EN: Mirror of the Dreaming [HARD]
   PL: Lustro Snów [HARD]
276. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_6] — tekst] 영생의 거울
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_6].content
   limit: do 120 znaków
   EN: Mirror of Immortality
   PL: Lustro Nieśmiertelności
277. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_6_0] — tekst] 영생의 거울 [NORMAL]
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_6_0].content
   limit: do 120 znaków
   EN: Mirror of Immortality [NORMAL]
   PL: Lustro Nieśmiertelności [NORMAL]
278. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_6_1] — tekst] 영생의 거울 [HARD]
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_6_1].content
   limit: do 120 znaków
   EN: Mirror of Immortality [HARD]
   PL: Lustro Nieśmiertelności [HARD]
279. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_7] — tekst] 이름과 거미의 거울
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_7].content
   limit: do 120 znaków
   EN: Mirror of Names and Spiders
   PL: Lustro Imion i Pająków
280. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_7_0] — tekst] 이름과 거미의 거울 [NORMAL]
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_7_0].content
   limit: do 120 znaków
   EN: Mirror of Names and Spiders [NORMAL]
   PL: Lustro Imion i Pająków [NORMAL]
281. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_7_1] — tekst] 이름과 거미의 거울 [HARD]
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_7_1].content
   limit: do 120 znaków
   EN: Mirror of Names and Spiders [HARD]
   PL: Lustro Imion i Pająków [HARD]
282. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_8] — tekst] 시지프의 거울
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_8].content
   limit: do 120 znaków
   EN: Mirror of Sisyphe
   PL: Lustro Sisyphe
283. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_8_0] — tekst] 시지프의 거울 [NORMAL]
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_8_0].content
   limit: do 120 znaków
   EN: Mirror of Sisyphe [NORMAL]
   PL: Lustro Sisyphe [NORMAL]
284. [Tryby lochów i Kolei Refrakcji [mirrordungeon_name_8_1] — tekst] 시지프의 거울 [HARD]
   źródło: MirrorDungeonName.json :: dataList[id=mirrordungeon_name_8_1].content
   limit: do 120 znaków
   EN: Mirror of Sisyphe [HARD]
   PL: Lustro Sisyphe [HARD]

## Tryby lochów i Kolei Refrakcji: MirrorDungeonNode1-1
- plik gry: `MirrorDungeonNode1-1.json`

285. [Tryby lochów i Kolei Refrakcji [2010000] — tytuł] 특정하기 어려운 공간
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2010000].title
   limit: do 40 znaków
   EN: Indistinguishable Space
   PL: Przestrzeń trudna do określenia
286. [Tryby lochów i Kolei Refrakcji [2010000] — opis] 고요한 소음이 이곳에는 있다. 이 공간 안으로 걸음 하면 어디로 이어지게 될지 도무지 감이 잡히지 않는다.\n그 공간 안에서는 냄새도 난다. 달콤하다가도, 금방\n시어지고, 쿱쿱하다가, 상쾌하고 청량하기도 하다.\n\n그 체험이 문 밖에서도, 공간을 걸음 하면서도\n자꾸만 바뀌어 간다.
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2010000].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A quiet noise is in the air. You cannot begin to imagine what might await here once you enter.\nIt exudes a smell.\nAt one moment, it’s sweet.\nYet it soon turns sour, musky, then refreshing, clear.\n\nThe experience shifts repeatedly even as you approach the door from outside.
   PL: Jest tu cichy zgiełk. Nie sposób zgadnąć, dokąd zaprowadzi krok w głąb tej przestrzeni.\nCzuć w niej też zapach. Słodki, lecz zaraz\nkwaśny, potem stęchły, to znów rześki i orzeźwiający.\n\nTo wrażenie, czy stoi się za drzwiami, czy stąpa po wnętrzu,\nwciąż się odmienia.
287. [Tryby lochów i Kolei Refrakcji [2011000] — tytuł] 적의가 느껴지는 공간
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2011000].title
   limit: do 40 znaków
   EN: Radiating Malice
   PL: Przestrzeń pełna wrogości
288. [Tryby lochów i Kolei Refrakcji [2011000] — opis] 이 기이한 공간들 안에서 그나마 마음이 놓이는 것 같다.\n분명한 적의가 저 너머에서 느껴지고 있지만, 이보다 두렵고 소름돋는 공간이 존재함을 알기 때문이다.\n\n물론, 긴장을 놓아서는 안된다. 공간에서 마주하는 적들은 언제든지 수감자들을 부숴버릴 수 있을 테니까.
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2011000].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Seeing this gives you an odd sense of relief.\nEven though you can feel a clear hostility coming from the area, you know well that there are far more terrifying encounters in this spiral of uncanny spaces.\n\nOf course, this does not mean that you can relax.\nThe enemies you face here might crush your Sinners at any moment.
   PL: Wśród tych dziwacznych przestrzeni ta zdaje się niemal dawać wytchnienie.\nZ oddali bije wyraźna wrogość, lecz wiadomo, że są miejsca straszniejsze i bardziej mrożące krew.\n\nRzecz jasna, nie wolno tracić czujności. Wrogowie, na których się tu natkniemy, mogą w każdej chwili roztrzaskać Grzeszników.
289. [Tryby lochów i Kolei Refrakcji [2011001] — tytuł] 적의가 느껴지는 공간
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2011001].title
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Tryby lochów i Kolei Refrakcji [2011001] — opis] 이 공간은 이전보다도 더 짙은 적의를 내뿜고 있다.\n수감자들은 처음과 같은 상태가 아니다.\n아래로 내려오면서, 그들은 피로한 몸을 이끌고 있다.\n긴장하지 않으면, 가장 보통의 공간에서 수감자들을 잃을 수도 있을 것이다.
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2011001].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This zone is radiating an even deeper malice.\nThe Sinners are no longer in their top shapes.\nThey are all exhausted, barely dragging their feet onward after this long journey.\nWe shouldn't let our guards down... lest we lose the Sinners here.
   PL: Ta przestrzeń zieje jeszcze gęstszą wrogością niż poprzednie.\nGrzesznicy nie są już tacy jak na początku.\nSchodząc coraz niżej, wloką za sobą umęczone ciała.\nJeśli stracimy czujność, możemy ich stracić w najzwyklejszym z miejsc.
291. [Tryby lochów i Kolei Refrakcji [2011002] — tytuł] 적의가 느껴지는 공간
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2011002].title
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
292. [Tryby lochów i Kolei Refrakcji [2011002] — opis] 도달한 이 공간의 무게는 이제\n처음 느꼈던 것과는 크게 달라졌다.\n공간 하나 하나를 건널 때마다 수감자들이 크게 피로해진다.\n\n이곳에서 피로를 제어하지 못한다면, 위험한 공간에 들어서자마자 우리는 산산히 찢겨나갈 것이다.
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2011002].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The air in these spots has become considerably more oppressive than it was at first.\nEach step forward is a considerable undertaking for the Sinners.\n\nIf you’re unable to keep fatigue from taking over, any level of danger is sure to tear your team apart.
   PL: Ciężar tej przestrzeni\njest już zupełnie inny niż ten odczuwany na początku.\nZ każdą przekraczaną przestrzenią Grzesznicy męczą się coraz bardziej.\n\nJeśli nie zapanujemy tu nad zmęczeniem, ledwie wejdziemy w niebezpieczne miejsce, a zostaniemy rozszarpani na strzępy.
293. [Tryby lochów i Kolei Refrakcji [2012000] — tytuł] 기이한 감각이 새어나오는 공간
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2012000].title
   limit: do 40 znaków
   EN: Uncanny Presentiment
   PL: Przestrzeń sącząca dziwne przeczucie
294. [Tryby lochów i Kolei Refrakcji [2012000] — opis] 온 몸의 털 끝이 저릿저릿 곤두선다.\n아직 아무것도 눈에 담지 않았지만, 이 앞에 분명하게 무언가 이해하기 어려운 것이 도사리고 있다는 것을 느낄 수 있다.\n\n가늠조차 할 수 없는, 이 세상의 것이\n아닌 듯한 무언가와 조우할 것만 같다.
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2012000].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The space ahead induces a hair-raising sensation.\nThough you’ve yet to see anything, you get the vivid feeling that something strange awaits ahead.\n\nYou know you’re about to come face to face with an unfathomable and otherworldly being.
   PL: Każdy włosek na ciele jeży się i drętwieje.\nOczy nie dostrzegły jeszcze niczego, a jednak wyraźnie czuć, że przed nami czai się coś niepojętego.\n\nZdaje się, że zaraz staniemy wobec czegoś, czego nie da się nawet zmierzyć,\nczegoś nie z tego świata.
295. [Tryby lochów i Kolei Refrakcji [2012001] — tytuł] 기이한 감각이 새어나오는 공간
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2012001].title
   (powtórzenie elementu 293 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Tryby lochów i Kolei Refrakcji [2012001] — opis] 털 끝이 곤두서는 감각에 이 공간이 어떤 곳인지 순식간에 파악이 된다. 그것들은 이 세상의 것이 아니었다. 단순히 머리를 베고, 척추를 끊는 것으로 해결되지 않는 무언가였다. 어떤 것들이 그 자리에 도사리고 있을지는 모른다.\n\n우리가 할 수 있는 것은,\n최대한 빨리 그것을 파악하는 것 뿐이다.
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2012001].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The chill up your spine tells you what this space contains.\nThose things did not belong to this world. Neither a removed head nor a detached spinal cord ended their lives. You don’t know what you will face this time.\n\nThe one thing we can do…\nIs study them as quickly as possible.
   PL: Po zjeżonej skórze od razu wiadomo, czym jest to miejsce. Tamte istoty nie były z tego świata. Nie dało się z nimi skończyć, po prostu ścinając głowę czy łamiąc kręgosłup. Nie wiadomo, co się tam zaczaiło.\n\nMożemy zrobić tylko jedno:\njak najprędzej to rozpoznać.
297. [Tryby lochów i Kolei Refrakcji [2013000] — tytuł] 알 수 없는 괴성이 흘러나오는 공간
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2013000].title
   limit: do 40 znaków
   EN: Unknown Screams
   PL: Przestrzeń pełna nieznanych wrzasków
298. [Tryby lochów i Kolei Refrakcji [2013000] — opis] 다른 공간보다 위험한 것이 기다리고 있는 것 같다.\n정체 모를 동물의 피비린내가 한층 더 짙고,\n조명이 더욱 공포스럽게 깜빡 대서 만은 아니다.\n오감에게 포착되지 않는 형언키 어려운 감각이\n전신을 핥아 내리고 있는 것이 그 이유이다.\n\n단단한 채비를 하지 않으면, 헤쳐 나가기 어려울 것 같다.
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2013000].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Something even more threatening seems to be ahead.\nThe scent of an unknown animal’s blood is stronger than ever.\nThe lights flicker eerily, but those are not your only clues.\nAn indescribable feeling, beyond your five senses…\nIt licks your entire body with a clear warning.\n\nYou must brace yourself to get through this area.
   PL: Czeka tu chyba coś groźniejszego niż gdzie indziej.\nNie tylko dlatego, że odór krwi nieznanego zwierzęcia jest jeszcze gęstszy,\na światło migocze upiorniej.\nPowodem jest nieuchwytne dla pięciu zmysłów, niewysłowione doznanie,\nktóre liże całe ciało.\n\nBez solidnego przygotowania trudno będzie się przez to przebić.
299. [Tryby lochów i Kolei Refrakcji [2013001] — tytuł] 알 수 없는 괴성이 흘러나오는 공간
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2013001].title
   (powtórzenie elementu 297 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Tryby lochów i Kolei Refrakcji [2013001] — opis] 위기감이 뒷목을 쓸고 내려가는 감각은 이전보다 더욱 짙어져있다.  기이한 악몽, 광기 어린 비명, 과육을 짜내듯 불쾌한 소리가 시시각각 사방에서 터져나온다.\n어느 순간인지 모를 순간 부터, 허벅지에 경련이 오는 것을 느꼈다. 걸음을 옮기지 말라는 몸의 경고임을 알 수 있다.\n\n하지만 나아가는 것 만이 답이라는 것 또한, 알고있다.
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2013001].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A more vivid sense of danger breathes down your neck. Strange nightmares, maddening shrills, and eerie noises in mimicry of a fruit being drained of its lifeblood all constantly assault your senses.\nAt one point, your thighs even begin to tremble. Your own body might be trying to prevent you from approaching such imminent peril.\n\nNevertheless, you know that the only path is forward.
   PL: Poczucie zagrożenia spływające po karku jest jeszcze gęstsze niż przedtem. Dziwaczne koszmary, obłąkane krzyki, ohydne odgłosy jak przy wyciskaniu miąższu wybuchają co chwila ze wszystkich stron.\nNie wiedzieć kiedy uda zaczęły drżeć w skurczach. To ciało ostrzega, by nie stawiać kroku.\n\nA jednak wiadomo też, że jedyna odpowiedź to iść dalej.
301. [Tryby lochów i Kolei Refrakcji [2014000] — tytuł] 비치우는 공간이 가장 강렬히 왜곡되는 공간
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2014000].title
   limit: do 50 znaków
   EN: Inordinately Warped Reflection
   PL: Przestrzeń najsilniej wypaczonego odbicia
302. [Tryby lochów i Kolei Refrakcji [2014000] — opis] 이곳에서 또 한 번 굴절될 것만 같다.\n이곳을 무사히 지날 수만 있다면.\n그러나 어째서인지, 더 깊은 곳으로 꺾여 들어가기 보다는 튕겨져 나갈 것만 같다는 예감도 사무친다. 어느 방향으로 비추어지든, 그 이전으로 돌아갈 수는 없을 것이다.\n\n단단한 벽으로 된 것만 같은 공포감에 압도되어 버린다.
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2014000].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This looks to be another point of refraction.\nIf you can just make it past here…\nBut, you also get the feeling that it might repel you rather than take you deeper inside. Whichever direction it decides to lead you, there will be no going back.\n\nA solid wall of fear overwhelms you.
   PL: Zdaje się, że tu znów nastąpi załamanie.\nOby tylko udało się przejść.\nA jednak dręczy też przeczucie, że zamiast zagiąć się ku głębinom, zostaniemy odrzuceni. Dokądkolwiek padnie odbicie, nie będzie już powrotu do tego, co przedtem.\n\nPrzytłacza strach niczym lita, twarda ściana.
303. [Tryby lochów i Kolei Refrakcji [2014001] — tytuł] 비치우는 공간이 가장 강렬히 왜곡되는 공간
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2014001].title
   (powtórzenie elementu 301 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Tryby lochów i Kolei Refrakcji [2014001] — opis] 한 번은 겪었던 공간이다.\n그러나 여전히 흉악한 공포감이 단단한 성벽처럼 서 있다.\n이전과 같이, 이번에도 굴절되어 아래로 향할 수 있을까.\n아니면 파손된 거울의 갈라진 틈새에 튕겨나가 소멸될까.\n\n이제 와서 돌아갈 수는 없을 것이다.\n그저 받아들이는 수 밖에 없다.
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2014001].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You’ve been through this at least once before.\nEven still, foreboding terror stands tall like a castle wall.\nWill you be able to refract downwards to the area below?\nWill you be reflected between the cracks of the damaged mirror straight into nothingness?\n\nTurning back is out of the question now.\nYou have to accept whatever outcome it grants you.
   PL: Przez tę przestrzeń już raz przeszliśmy.\nA mimo to ohydna groza wciąż stoi jak potężny mur.\nCzy tym razem, jak przedtem, załamiemy się i spłyniemy w dół?\nCzy może odbijemy się w szczelinie pękniętego lustra i przepadniemy?\n\nTeraz nie da się już zawrócić.\nPozostaje to przyjąć.
305. [Tryby lochów i Kolei Refrakcji [2014002] — tytuł] 비치우는 공간이 가장 강렬히 왜곡되는 공간
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2014002].title
   (powtórzenie elementu 301 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Tryby lochów i Kolei Refrakcji [2014002] — opis] 또 다시 이 벽에 다다랐다.\n언제든지 벽이 넘어져 나와 수감자를 덮칠 것만 같다.\n그래서, 어떻게든 돌아가기 위해 왼쪽으로, 오른쪽으로 달려보지만 벽은 끝이 없다. 뒤로 돌아 이 곳을 벗어나지\n않는 이상, 방법은 벽을 부수는 것 밖에 없을 것이다.\n\n공포를 직면하는 것 만이 자신을 지키는 길이니까.
   źródło: MirrorDungeonNode1-1.json :: dataList[id=2014002].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You meet the wall once again.\nIt seems as though it might tip over and crush your Sinners at any second.\nYou try running left and right to circumvent it, but the wall is endless.\nYour only two choices are to turn around and walk away…\nOr break this wall to move forward.\n\nFacing the fear is how you secure your safety.
   PL: Znów dotarliśmy do tej ściany.\nZdaje się, że w każdej chwili może runąć i przygnieść Grzeszników.\nBiegniemy więc w lewo, w prawo, byle jakoś zawrócić, lecz ściana nie ma końca. Jeśli nie odwrócimy się\ni stąd nie odejdziemy, zostaje tylko ją zburzyć.\n\nBo jedyna droga, by ocalić siebie, to stanąć twarzą w twarz ze strachem.

## Tryby lochów i Kolei Refrakcji: MirrorDungeonRentalName
- plik gry: `MirrorDungeonRentalName.json`

307. [Tryby lochów i Kolei Refrakcji [1] — tekst] 관통, 호흡
   źródło: MirrorDungeonRentalName.json :: dataList[id=1].content
   limit: do 120 znaków
   EN: Pierce, Poise
   PL: Przebicie, Oddech
308. [Tryby lochów i Kolei Refrakcji [2] — tekst] 진동
   źródło: MirrorDungeonRentalName.json :: dataList[id=2].content
   limit: do 120 znaków
   EN: Tremor
   PL: Drżenie
309. [Tryby lochów i Kolei Refrakcji [3] — tekst] 파열
   źródło: MirrorDungeonRentalName.json :: dataList[id=3].content
   limit: do 120 znaków
   EN: Rupture
   PL: Rozerwanie
310. [Tryby lochów i Kolei Refrakcji [4] — tekst] 진동, 화상, 파열, 호흡, 충전
   źródło: MirrorDungeonRentalName.json :: dataList[id=4].content
   limit: do 120 znaków
   EN: Tremor, Burn, Rupture, Poise, Charge
   PL: Drżenie, Oparzenie, Rozerwanie, Oddech, Ładunek
311. [Tryby lochów i Kolei Refrakcji [5] — tekst] 화상, 출혈, 진동
   źródło: MirrorDungeonRentalName.json :: dataList[id=5].content
   limit: do 120 znaków
   EN: Burn, Bleed, Tremor
   PL: Oparzenie, Krwawienie, Drżenie
312. [Tryby lochów i Kolei Refrakcji [6] — tekst] 침잠
   źródło: MirrorDungeonRentalName.json :: dataList[id=6].content
   limit: do 120 znaków
   EN: Sinking
   PL: Zatonięcie
313. [Tryby lochów i Kolei Refrakcji [7] — tekst] 출혈, 호흡
   źródło: MirrorDungeonRentalName.json :: dataList[id=7].content
   limit: do 120 znaków
   EN: Bleed, Poise
   PL: Krwawienie, Oddech
314. [Tryby lochów i Kolei Refrakcji [8] — tekst] 충전, 파열
   źródło: MirrorDungeonRentalName.json :: dataList[id=8].content
   limit: do 120 znaków
   EN: Charge, Rupture
   PL: Ładunek, Rozerwanie
315. [Tryby lochów i Kolei Refrakcji [9] — tekst] 출혈
   źródło: MirrorDungeonRentalName.json :: dataList[id=9].content
   limit: do 120 znaków
   EN: Bleed
   PL: Krwawienie
316. [Tryby lochów i Kolei Refrakcji [10] — tekst] 파열
   źródło: MirrorDungeonRentalName.json :: dataList[id=10].content
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
317. [Tryby lochów i Kolei Refrakcji [11] — tekst] 관통, 호흡
   źródło: MirrorDungeonRentalName.json :: dataList[id=11].content
   (powtórzenie elementu 307 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Tryby lochów i Kolei Refrakcji [12] — tekst] 충전
   źródło: MirrorDungeonRentalName.json :: dataList[id=12].content
   limit: do 120 znaków
   EN: Charge
   PL: Ładunek
319. [Tryby lochów i Kolei Refrakcji [13] — tekst] 침잠
   źródło: MirrorDungeonRentalName.json :: dataList[id=13].content
   (powtórzenie elementu 312 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Tryby lochów i Kolei Refrakcji [14] — tekst] 침잠, 호흡
   źródło: MirrorDungeonRentalName.json :: dataList[id=14].content
   limit: do 120 znaków
   EN: Sinking, Poise
   PL: Zatonięcie, Oddech
321. [Tryby lochów i Kolei Refrakcji [15] — tekst] 출혈, 질투
   źródło: MirrorDungeonRentalName.json :: dataList[id=15].content
   limit: do 120 znaków
   EN: Bleed, Envy
   PL: Krwawienie, Zazdrość
322. [Tryby lochów i Kolei Refrakcji [16] — tekst] 침잠
   źródło: MirrorDungeonRentalName.json :: dataList[id=16].content
   (powtórzenie elementu 312 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
323. [Tryby lochów i Kolei Refrakcji [17] — tekst] 침잠
   źródło: MirrorDungeonRentalName.json :: dataList[id=17].content
   (powtórzenie elementu 312 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Tryby lochów i Kolei Refrakcji [18] — tekst] 침잠, 호흡
   źródło: MirrorDungeonRentalName.json :: dataList[id=18].content
   (powtórzenie elementu 320 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Tryby lochów i Kolei Refrakcji [19] — tekst] 파열
   źródło: MirrorDungeonRentalName.json :: dataList[id=19].content
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Tryby lochów i Kolei Refrakcji [20] — tekst] 충전, 파열
   źródło: MirrorDungeonRentalName.json :: dataList[id=20].content
   (powtórzenie elementu 314 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
327. [Tryby lochów i Kolei Refrakcji [21] — tekst] 출혈, 충전
   źródło: MirrorDungeonRentalName.json :: dataList[id=21].content
   limit: do 120 znaków
   EN: Bleed, Charge
   PL: Krwawienie, Ładunek
328. [Tryby lochów i Kolei Refrakcji [22] — tekst] 출혈
   źródło: MirrorDungeonRentalName.json :: dataList[id=22].content
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
329. [Tryby lochów i Kolei Refrakcji [23] — tekst] 질투, 출혈
   źródło: MirrorDungeonRentalName.json :: dataList[id=23].content
   limit: do 120 znaków
   EN: Envy, Bleed
   PL: Zazdrość, Krwawienie
330. [Tryby lochów i Kolei Refrakcji [24] — tekst] 출혈
   źródło: MirrorDungeonRentalName.json :: dataList[id=24].content
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Tryby lochów i Kolei Refrakcji [25] — tekst] 질투, 출혈
   źródło: MirrorDungeonRentalName.json :: dataList[id=25].content
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
332. [Tryby lochów i Kolei Refrakcji [26] — tekst] 출혈, 호흡
   źródło: MirrorDungeonRentalName.json :: dataList[id=26].content
   (powtórzenie elementu 313 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Tryby lochów i Kolei Refrakcji [27] — tekst] 진동, 화상
   źródło: MirrorDungeonRentalName.json :: dataList[id=27].content
   limit: do 120 znaków
   EN: Tremor, Burn
   PL: Drżenie, Oparzenie
334. [Tryby lochów i Kolei Refrakcji [28] — tekst] 파열
   źródło: MirrorDungeonRentalName.json :: dataList[id=28].content
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
335. [Tryby lochów i Kolei Refrakcji [29] — tekst] 충전, 파열
   źródło: MirrorDungeonRentalName.json :: dataList[id=29].content
   (powtórzenie elementu 314 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
336. [Tryby lochów i Kolei Refrakcji [30] — tekst] 출혈
   źródło: MirrorDungeonRentalName.json :: dataList[id=30].content
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Tryby lochów i Kolei Refrakcji [31] — tekst] 호흡, 관통
   źródło: MirrorDungeonRentalName.json :: dataList[id=31].content
   limit: do 120 znaków
   EN: Poise, Pierce
   PL: Oddech, Przebicie
338. [Tryby lochów i Kolei Refrakcji [32] — tekst] 질투, 출혈
   źródło: MirrorDungeonRentalName.json :: dataList[id=32].content
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
339. [Tryby lochów i Kolei Refrakcji [33] — tekst] 충전
   źródło: MirrorDungeonRentalName.json :: dataList[id=33].content
   (powtórzenie elementu 318 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [Tryby lochów i Kolei Refrakcji [34] — tekst] 충전
   źródło: MirrorDungeonRentalName.json :: dataList[id=34].content
   (powtórzenie elementu 318 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
341. [Tryby lochów i Kolei Refrakcji [35] — tekst] 진동, 충전
   źródło: MirrorDungeonRentalName.json :: dataList[id=35].content
   limit: do 120 znaków
   EN: Tremor, Charge
   PL: Drżenie, Ładunek
342. [Tryby lochów i Kolei Refrakcji [36] — tekst] 출혈
   źródło: MirrorDungeonRentalName.json :: dataList[id=36].content
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
343. [Tryby lochów i Kolei Refrakcji [37] — tekst] 출혈
   źródło: MirrorDungeonRentalName.json :: dataList[id=37].content
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
344. [Tryby lochów i Kolei Refrakcji [38] — tekst] 충전
   źródło: MirrorDungeonRentalName.json :: dataList[id=38].content
   (powtórzenie elementu 318 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
345. [Tryby lochów i Kolei Refrakcji [39] — tekst] 거미집
   źródło: MirrorDungeonRentalName.json :: dataList[id=39].content
   limit: do 120 znaków
   EN: The House of Spiders
   PL: Dom Pająków

## Tryby lochów i Kolei Refrakcji: MirrorDungeonRentalUI
- plik gry: `MirrorDungeonRentalUI.json`

346. [Tryby lochów i Kolei Refrakcji [mirror_rental_title] — tekst] 편성 대여
   źródło: MirrorDungeonRentalUI.json :: dataList[id=mirror_rental_title].content
   limit: do 120 znaków
   EN: Team Rental
   PL: Wypożyczenie składu
347. [Tryby lochów i Kolei Refrakcji [mirror_rental_no_item] — tekst] 현재 사용 가능한 대여 편성이 없습니다.
   źródło: MirrorDungeonRentalUI.json :: dataList[id=mirror_rental_no_item].content
   limit: do 120 znaków
   EN: No available Rental Teams.
   PL: Brak dostępnych wypożyczonych składów.
348. [Tryby lochów i Kolei Refrakcji [mirror_rental_period] — tekst] 대여 기간
   źródło: MirrorDungeonRentalUI.json :: dataList[id=mirror_rental_period].content
   limit: do 120 znaków
   EN: Rental Period
   PL: Okres wypożyczenia
349. [Tryby lochów i Kolei Refrakcji [mirror_rental_keyword_label] — tekst] 키워드
   źródło: MirrorDungeonRentalUI.json :: dataList[id=mirror_rental_keyword_label].content
   limit: do 120 znaków
   EN: Keywords
   PL: Słowa kluczowe
350. [Tryby lochów i Kolei Refrakcji [mirror_rental_ask_to_enter] — tekst] 대여 편성을 사용하여\n{0}에 입장하시겠습니까?
   źródło: MirrorDungeonRentalUI.json :: dataList[id=mirror_rental_ask_to_enter].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: <font="EN/Pretendard/Pretendard-Regular SDF">Use {0} with a Rental Team?</font>
   PL: Wejść do {0}\nz wypożyczonym składem?
351. [Tryby lochów i Kolei Refrakcji [mirror_rental_warnings] — tekst] • 대여 기간 중 1회 한정으로 편성을 대여하여 거울 던전을 플레이할 수 있습니다.\n\n • 대여 편성 사용시 상점에서 인격 및 E.G.O 스킬 교체를 할 수 없으며, 평행 중첩 모드에 진입할 수 없습니다.\n\n • 대여 편성으로 거울 던전 클리어 시에도 거울 던전 클리어 보상과 이벤트 재화를 획득할 수 있습니다. \n\n• 주간 추가 보상 기회는 3회 중 1회만 소모할 수 있습니다.\n\n• 거울 던전 클리어 보상 수령 시 대여 횟수가 차감됩니다.
   źródło: MirrorDungeonRentalUI.json :: dataList[id=mirror_rental_warnings].content
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <font="EN/Pretendard/Pretendard-Regular SDF">• Players have one Rental chance to rent the Team over the rental period to play through the Mirror Dungeon.\n\n• When using a rental Team, the Mirror Dungeon Identity & E.G.O swap function and the Parallel Superposition Mode(Infinity Mode) will not be accessible.\n\n• You can obtain Mirror Dungeon clear rewards and Event currencies by clearing the Mirror Dungeon using the Rental team.\n\n• Only one out of three Weekly Bonuses can be consumed when clearing a Mirror Dungeon with a Rental Team.\n\n• Claiming the Mirror Dungeon Clear Reward will consume your Rental chance.\n\n\n\n\n</font>
   PL: - W okresie wypożyczenia można raz wypożyczyć skład i zagrać nim w Lochu Lustra.\n\n - Przy wypożyczonym składzie nie można w sklepie wymieniać Tożsamości ani umiejętności E.G.O, a tryb Równoległego Nałożenia jest niedostępny.\n\n - Ukończenie Lochu Lustra wypożyczonym składem także daje nagrody za ukończenie i walutę wydarzenia. \n\n- Z 3 tygodniowych szans na premię można zużyć tylko 1.\n\n- Odbiór nagrody za ukończenie Lochu Lustra zużywa szansę wypożyczenia.
352. [Tryby lochów i Kolei Refrakcji [mirror_rental_unable_by_running_other] — tekst] 던전 진행 중
   źródło: MirrorDungeonRentalUI.json :: dataList[id=mirror_rental_unable_by_running_other].content
   limit: do 120 znaków
   EN: Dungeon In Progress
   PL: Loch w toku
353. [Tryby lochów i Kolei Refrakcji [mirror_rental_already_reward_acquired] — tekst] 보상 획득 완료
   źródło: MirrorDungeonRentalUI.json :: dataList[id=mirror_rental_already_reward_acquired].content
   limit: do 120 znaków
   EN: Rewards Claimed
   PL: Nagrody odebrane
354. [Tryby lochów i Kolei Refrakcji [unable_to_change_formation_by_rental_formation] — tekst] 편성 변경 불가
   źródło: MirrorDungeonRentalUI.json :: dataList[id=unable_to_change_formation_by_rental_formation].content
   limit: do 120 znaków
   EN: Fixed Team
   PL: Nie można zmienić składu
355. [Tryby lochów i Kolei Refrakcji [mirror_rental_failed_to_enter] — tekst] 유효하지 않은 대여 편성 데이터입니다. UI가 최신화되었습니다.\n(error code : {0})
   źródło: MirrorDungeonRentalUI.json :: dataList[id=mirror_rental_failed_to_enter].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Invalid Rental Team Data. UI has been refreshed.\n(error code : {0})
   PL: Nieprawidłowe dane wypożyczonego składu. Interfejs odświeżono.\n(error code : {0})
356. [Tryby lochów i Kolei Refrakcji [mirror_rental_button_label] — tekst] 대여
   źródło: MirrorDungeonRentalUI.json :: dataList[id=mirror_rental_button_label].content
   limit: do 120 znaków
   EN: Rental
   PL: Wypożycz
357. [Tryby lochów i Kolei Refrakcji [mirror_unable_to_infinity_by_rental] — tekst] 대여 편성 사용시 적용 불가
   źródło: MirrorDungeonRentalUI.json :: dataList[id=mirror_unable_to_infinity_by_rental].content
   limit: do 120 znaków
   EN: Cannot activate with a Rental Team
   PL: Niedostępne z wypożyczonym składem

## Tryby lochów i Kolei Refrakcji: MirrorDungeonTheme-1
- plik gry: `MirrorDungeonTheme-1.json`

358. [Tryby lochów i Kolei Refrakcji [1001] — nazwa] 잊혀진 자들
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1001].name
   limit: do 40 znaków
   EN: The Forgotten
   PL: Zapomniani
359. [Tryby lochów i Kolei Refrakcji [1002] — nazwa] 속하지 못하는
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1002].name
   limit: do 40 znaków
   EN: The Outcast
   PL: Nieprzynależny
360. [Tryby lochów i Kolei Refrakcji [1003] — nazwa] 카지노 푸어
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1003].name
   limit: do 40 znaków
   EN: Flat-broke Gamblers
   PL: Spłukani hazardziści
361. [Tryby lochów i Kolei Refrakcji [1004] — nazwa] 공장 자동화
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1004].name
   limit: do 40 znaków
   EN: Automated Factory
   PL: Automatyzacja fabryki
362. [Tryby lochów i Kolei Refrakcji [1005] — nazwa] 사랑할 수 없는
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1005].name
   limit: do 40 znaków
   EN: The Unloving
   PL: Niekochająca
363. [Tryby lochów i Kolei Refrakcji [1006] — nazwa] 못과 망치
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1006].name
   limit: do 40 znaków
   EN: Nagel und Hammer
   PL: Nagel und Hammer
364. [Tryby lochów i Kolei Refrakcji [1007] — nazwa] 신앙과 침식
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1007].name
   limit: do 40 znaków
   EN: Faith & Erosion
   PL: Wiara i erozja
365. [Tryby lochów i Kolei Refrakcji [1008] — nazwa] 마주하지 않는
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1008].name
   limit: do 40 znaków
   EN: The Unconfronting
   PL: Unikający
366. [Tryby lochów i Kolei Refrakcji [1009] — nazwa] 둥지, 공방, 기술
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1009].name
   limit: do 50 znaków
   EN: Nest, Workshop, and Technology
   PL: Gniazdo, warsztat i technika
367. [Tryby lochów i Kolei Refrakcji [1010] — nazwa] 낙화
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1010].name
   limit: do 40 znaków
   EN: Falling Flowers
   PL: Opadające kwiaty
368. [Tryby lochów i Kolei Refrakcji [1011] — nazwa] 흘리는 것들
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1011].name
   limit: do 40 znaków
   EN: Tearful Things
   PL: To, co się roni
369. [Tryby lochów i Kolei Refrakcji [1012] — nazwa] 변하지 않는
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1012].name
   limit: do 40 znaków
   EN: The Unchanging
   PL: Niezmienny
370. [Tryby lochów i Kolei Refrakcji [1013] — nazwa] 레이크 월드
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1013].name
   limit: do 40 znaków
   EN: Lake World
   PL: Jeziorny świat
371. [Tryby lochów i Kolei Refrakcji [1014] — nazwa] 기어오는 심연
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1014].name
   limit: do 40 znaków
   EN: Crawling Abyss
   PL: Pełzająca otchłań
372. [Tryby lochów i Kolei Refrakcji [1015] — nazwa] 악으로 규정되는
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1015].name
   limit: do 40 znaków
   EN: The Evil Defining
   PL: Uznana za zło
373. [Tryby lochów i Kolei Refrakcji [1016] — nazwa] 저택의 부산물
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1016].name
   limit: do 40 znaków
   EN: Dregs of the Manor
   PL: Pozostałości dworu
374. [Tryby lochów i Kolei Refrakcji [1017] — nazwa] 어느 세계
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1017].name
   limit: do 40 znaków
   EN: A Certain World
   PL: Pewien świat
375. [Tryby lochów i Kolei Refrakcji [1101] — nazwa] 헬스치킨
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1101].name
   limit: do 40 znaków
   EN: Hell's Chicken
   PL: Hell’s Chicken
376. [Tryby lochów i Kolei Refrakcji [1102] — nazwa] 우.미.다
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1102].name
   limit: do 40 znaków
   EN: S.E.A.
   PL: M.O.R.Z.E.
377. [Tryby lochów i Kolei Refrakcji [1103] — nazwa] 20번구의 기적
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1103].name
   limit: do 40 znaków
   EN: Miracle in District 20
   PL: Cud w Dystrykcie 20
378. [Tryby lochów i Kolei Refrakcji [1104] — nazwa] 육참골단
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1104].name
   limit: do 50 znaków
   EN: Yield My Flesh to Claim Their Bones
   PL: Poświęcić ciało, by zmiażdżyć kości
379. [Tryby lochów i Kolei Refrakcji [1201] — nazwa] 가르고 베는 이들
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1201].name
   limit: do 40 znaków
   EN: Slicers & Dicers
   PL: Ci, którzy tną
380. [Tryby lochów i Kolei Refrakcji [1202] — nazwa] 베어낼 것
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1202].name
   limit: do 40 znaków
   EN: To be Cleaved
   PL: To, co pójdzie pod ostrze
381. [Tryby lochów i Kolei Refrakcji [1203] — nazwa] 꿰고 뚫는 이들
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1203].name
   limit: do 40 znaków
   EN: Piercers & Penetrators
   PL: Ci, którzy przebijają
382. [Tryby lochów i Kolei Refrakcji [1204] — nazwa] 꿰뚫을 것
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1204].name
   limit: do 40 znaków
   EN: To be Pierced
   PL: To, co zostanie przebite
383. [Tryby lochów i Kolei Refrakcji [1205] — nazwa] 부수고 깨뜨릴 이들
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1205].name
   limit: do 40 znaków
   EN: Crushers & Breakers
   PL: Ci, którzy kruszą
384. [Tryby lochów i Kolei Refrakcji [1206] — nazwa] 바스라질 것
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1206].name
   limit: do 40 znaków
   EN: To be Crushed
   PL: To, co się rozsypie
385. [Tryby lochów i Kolei Refrakcji [1301] — nazwa] 억눌린 분노
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1301].name
   limit: do 40 znaków
   EN: Repressed Wrath
   PL: Stłumiony gniew
386. [Tryby lochów i Kolei Refrakcji [1302] — nazwa] 해방된 분노
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1302].name
   limit: do 40 znaków
   EN: Unbound Wrath
   PL: Uwolniony gniew
387. [Tryby lochów i Kolei Refrakcji [1303] — nazwa] 감정에 짓눌리는 것
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1303].name
   limit: do 40 znaków
   EN: Emotional Repression
   PL: Przygniecione uczuciem
388. [Tryby lochów i Kolei Refrakcji [1304] — nazwa] 빠져드는 색욕
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1304].name
   limit: do 40 znaków
   EN: Addicting Lust
   PL: Wciągająca żądza
389. [Tryby lochów i Kolei Refrakcji [1305] — nazwa] 옭아매는 색욕
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1305].name
   limit: do 40 znaków
   EN: Tangling Lust
   PL: Oplatająca żądza
390. [Tryby lochów i Kolei Refrakcji [1306] — nazwa] 감정에 홀리는 것
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1306].name
   limit: do 40 znaków
   EN: Emotional Seduction
   PL: Urzeczone uczuciem
391. [Tryby lochów i Kolei Refrakcji [1307] — nazwa] 헛도는 나태
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1307].name
   limit: do 40 znaków
   EN: Treadwheel Sloth
   PL: Jałowe lenistwo
392. [Tryby lochów i Kolei Refrakcji [1308] — nazwa] 멎어버린 나태
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1308].name
   limit: do 40 znaków
   EN: Inert Sloth
   PL: Zastygłe lenistwo
393. [Tryby lochów i Kolei Refrakcji [1309] — nazwa] 감정 앞에 게으른 것
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1309].name
   limit: do 40 znaków
   EN: Emotional Indolence
   PL: Gnuśne wobec uczuć
394. [Tryby lochów i Kolei Refrakcji [1310] — nazwa] 먹어치운 탐식
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1310].name
   limit: do 40 znaków
   EN: Devoured Gluttony
   PL: Pożarte obżarstwo
395. [Tryby lochów i Kolei Refrakcji [1311] — nazwa] 넘쳐흐른 탐식
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1311].name
   limit: do 40 znaków
   EN: Excessive Gluttony
   PL: Przelane obżarstwo
396. [Tryby lochów i Kolei Refrakcji [1312] — nazwa] 감정에 굶주린 것
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1312].name
   limit: do 40 znaków
   EN: Emotional Craving
   PL: Wygłodniałe uczuć
397. [Tryby lochów i Kolei Refrakcji [1313] — nazwa] 전락하는 우울
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1313].name
   limit: do 40 znaków
   EN: Degraded Gloom
   PL: Staczające się przygnębienie
398. [Tryby lochów i Kolei Refrakcji [1314] — nazwa] 가라앉은 우울
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1314].name
   limit: do 40 znaków
   EN: Sunk Gloom
   PL: Zatopione przygnębienie
399. [Tryby lochów i Kolei Refrakcji [1315] — nazwa] 감정에 침수된 것
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1315].name
   limit: do 40 znaków
   EN: Emotional Flood
   PL: Zalane uczuciem
400. [Tryby lochów i Kolei Refrakcji [1316] — nazwa] 허세짙은 오만
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1316].name
   limit: do 40 znaków
   EN: Vain Pride
   PL: Nadęta pycha
401. [Tryby lochów i Kolei Refrakcji [1317] — nazwa] 독선적인 오만
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1317].name
   limit: do 40 znaków
   EN: Tyrannical Pride
   PL: Samowładna pycha
402. [Tryby lochów i Kolei Refrakcji [1318] — nazwa] 감정에 복종한 것
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1318].name
   limit: do 40 znaków
   EN: Emotional Subservience
   PL: Uległe uczuciu
403. [Tryby lochów i Kolei Refrakcji [1319] — nazwa] 초라한 질투
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1319].name
   limit: do 40 znaków
   EN: Insignificant Envy
   PL: Nędzna zazdrość
404. [Tryby lochów i Kolei Refrakcji [1320] — nazwa] 처량한 질투
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1320].name
   limit: do 40 znaków
   EN: Pitiful Envy
   PL: Żałosna zazdrość
405. [Tryby lochów i Kolei Refrakcji [1321] — nazwa] 감정으로 평가된 것
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1321].name
   limit: do 40 znaków
   EN: Emotional Judgment
   PL: Osądzone uczuciem
406. [Tryby lochów i Kolei Refrakcji [1401] — nazwa] 타오르는 일렁임
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1401].name
   limit: do 40 znaków
   EN: Burning Haze
   PL: Płonące falowanie
407. [Tryby lochów i Kolei Refrakcji [1402] — nazwa] 화왕지절
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1402].name
   limit: do 40 znaków
   EN: Season of the Flame
   PL: Czas panowania ognia
408. [Tryby lochów i Kolei Refrakcji [1403] — nazwa] 새어나온 적혈
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1403].name
   limit: do 40 znaków
   EN: Trickled Sanguine Blood
   PL: Sączący się szkarłat
409. [Tryby lochów i Kolei Refrakcji [1404] — nazwa] 시산혈해
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1404].name
   limit: do 50 znaków
   EN: Mountain of Corpses, Sea of Blood
   PL: Góry trupów i morza krwi
410. [Tryby lochów i Kolei Refrakcji [1405] — nazwa] 어지러운 파동
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1405].name
   limit: do 40 znaków
   EN: Dizzying Waves
   PL: Zawrotne fale
411. [Tryby lochów i Kolei Refrakcji [1406] — nazwa] 이상진역
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1406].name
   limit: do 40 znaków
   EN: Abnormal Seismic Zone
   PL: Strefa osobliwych wstrząsów
412. [Tryby lochów i Kolei Refrakcji [1407] — nazwa] 부서뜨리는 외력
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1407].name
   limit: do 40 znaków
   EN: Crushing External Force
   PL: Krusząca siła z zewnątrz
413. [Tryby lochów i Kolei Refrakcji [1408] — nazwa] 파죽지세
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1408].name
   limit: do 40 znaków
   EN: Unrelenting Might
   PL: Niepowstrzymany impet
414. [Tryby lochów i Kolei Refrakcji [1409] — nazwa] 잠겨드는 아림
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1409].name
   limit: do 40 znaków
   EN: Sinking Pang
   PL: Grzęznący ból
415. [Tryby lochów i Kolei Refrakcji [1410] — nazwa] 침잠쇄도
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1410].name
   limit: do 40 znaków
   EN: Sinking Deluge
   PL: Potop Zatonięcia
416. [Tryby lochów i Kolei Refrakcji [1411] — nazwa] 내쉬어진 한숨
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1411].name
   limit: do 40 znaków
   EN: Deep Sigh
   PL: Wypuszczone westchnienie
417. [Tryby lochów i Kolei Refrakcji [1412] — nazwa] 순환호흡
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1412].name
   limit: do 40 znaków
   EN: Poised Breathing
   PL: Krążący oddech
418. [Tryby lochów i Kolei Refrakcji [1413] — nazwa] 차오르는 동력
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1413].name
   limit: do 40 znaków
   EN: Rising Power Supply
   PL: Wzbierający napęd
419. [Tryby lochów i Kolei Refrakcji [1414] — nazwa] 벽력섬전
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1414].name
   limit: do 40 znaków
   EN: Thunder and Lightning
   PL: Grom i błyskawica
420. [Tryby lochów i Kolei Refrakcji [1105] — nazwa] 시간살인시간
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1105].name
   limit: do 40 znaków
   EN: Timekilling Time
   PL: Czas zabijania czasu
421. [Tryby lochów i Kolei Refrakcji [1106] — nazwa] 워프특급 살인사건
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1106].name
   limit: do 40 znaków
   EN: Murder on the WARP Express
   PL: Morderstwo\nw Warp Expressie
422. [Tryby lochów i Kolei Refrakcji [1107] — nazwa] 자색 정오의 시련
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1107].name
   limit: do 40 znaków
   EN: The Noon of Violet
   PL: Próba Fioletowego Południa
423. [Tryby lochów i Kolei Refrakcji [1018] — nazwa] 마음이 어긋나는
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1018].name
   limit: do 40 znaków
   EN: The Heartbreaking
   PL: Rozdarty
424. [Tryby lochów i Kolei Refrakcji [1019] — nazwa] 다시 열린 라만차랜드
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1019].name
   limit: do 40 znaków
   EN: La Manchaland Re-opening
   PL: La Manchaland znów otwarte
425. [Tryby lochów i Kolei Refrakcji [1020] — nazwa] 끝나지 않는 행렬
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1020].name
   limit: do 40 znaków
   EN: The Infinite Procession
   PL: Niekończący się pochód
426. [Tryby lochów i Kolei Refrakcji [1108] — nazwa] 1호선
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1108].name
   limit: do 40 znaków
   EN: Line 1
   PL: Linia 1
427. [Tryby lochów i Kolei Refrakcji [1109] — nazwa] 2호선
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1109].name
   limit: do 40 znaków
   EN: Line 2
   PL: Linia 2
428. [Tryby lochów i Kolei Refrakcji [1110] — nazwa] 3호선
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1110].name
   limit: do 40 znaków
   EN: Line 3
   PL: Linia 3
429. [Tryby lochów i Kolei Refrakcji [1111] — nazwa] 4호선 - 제 3 구간
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1111].name
   limit: do 40 znaków
   EN: Line 4 - Section #3
   PL: Linia 4 - odcinek 3
430. [Tryby lochów i Kolei Refrakcji [1112] — nazwa] 4호선 - 제 4 구간
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1112].name
   limit: do 40 znaków
   EN: Line 4 - Section #4
   PL: Linia 4 - odcinek 4
431. [Tryby lochów i Kolei Refrakcji [1113] — nazwa] 20번구의 기적 BokGak
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1113].name
   limit: do 50 znaków
   EN: Miracle in District 20 BokGak
   PL: Cud w Dystrykcie 20 BokGak
432. [Tryby lochów i Kolei Refrakcji [1114] — nazwa] 탄환이 찍은 마침표
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1114].name
   limit: do 40 znaków
   EN: Full-Stopped by a Bullet
   PL: Kropka postawiona kulą
433. [Tryby lochów i Kolei Refrakcji [1115] — nazwa] LCB 정기검진
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1115].name
   limit: do 40 znaków
   EN: LCB Regular Check-up
   PL: Okresowe badania LCB
434. [Tryby lochów i Kolei Refrakcji [1116] — nazwa] 육참골단 BokGak
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1116].name
   limit: do 60 znaków
   EN: Yield My Flesh to Claim Their Bones BokGak
   PL: Poświęcić ciało, by zmiażdżyć kości BokGak
435. [Tryby lochów i Kolei Refrakcji [1117] — nazwa] 심야청소
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1117].name
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Tryby lochów i Kolei Refrakcji [1118] — nazwa] 5호선
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1118].name
   limit: do 40 znaków
   EN: Line 5
   PL: Linia 5
437. [Tryby lochów i Kolei Refrakcji [1021] — nazwa] 꿈이 끝나는
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1021].name
   limit: do 40 znaków
   EN: The Dream Ending
   PL: Przebudzona
438. [Tryby lochów i Kolei Refrakcji [1022] — nazwa] 사대 가문과 욕망
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1022].name
   limit: do 40 znaków
   EN: Four Houses and Greed
   PL: Cztery rody i żądze
439. [Tryby lochów i Kolei Refrakcji [1023] — nazwa] 바라볼 수밖에 없는
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1023].name
   limit: do 40 znaków
   EN: The Surrendered Witnessing
   PL: Skazany na patrzenie
440. [Tryby lochów i Kolei Refrakcji [1119] — nazwa] 증오와 절망
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1119].name
   limit: do 40 znaków
   EN: Hatred and Despair
   PL: Nienawiść i rozpacz
441. [Tryby lochów i Kolei Refrakcji [1119] — nazwa specjalna] <color=#ee4893>증오와</color> <color=#0060c5>절망</color>
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1119].specialName
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: <color=#ee4893>, </color>, <color=#0060c5>
   EN: <color=#ee4893>Hatred</color> and <color=#0060c5>Despair</color>
   PL: <color=#ee4893>Nienawiść i</color> <color=#0060c5>rozpacz</color>
442. [Tryby lochów i Kolei Refrakcji [1120] — nazwa] 시간살인시간 BokGak
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1120].name
   limit: do 40 znaków
   EN: Timekilling Time BokGak
   PL: Czas zabijania czasu BokGak
443. [Tryby lochów i Kolei Refrakcji [1121] — nazwa] 절차탁춘
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1121].name
   limit: do 40 znaków
   EN: Spring Cultivation
   PL: Wiosenne szlify
444. [Tryby lochów i Kolei Refrakcji [1501] — nazwa] N사 신 구인회
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1501].name
   limit: do 60 znaków
   EN: N Corp. New League of Nine Littérateurs
   PL: Nowe Koło Dziewięciu N Corp.
445. [Tryby lochów i Kolei Refrakcji [1502] — nazwa] 개화하는 녹림
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1502].name
   limit: do 40 znaków
   EN: Efflorescing Greenery
   PL: Rozkwitająca puszcza
446. [Tryby lochów i Kolei Refrakcji [1503] — nazwa] 3호선 - 종착역
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1503].name
   limit: do 40 znaków
   EN: Line 3 - Terminus
   PL: Linia 3 - stacja końcowa
447. [Tryby lochów i Kolei Refrakcji [1504] — nazwa] 영겁의 굴레
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1504].name
   limit: do 40 znaków
   EN: Bridle of Infinity
   PL: Jarzmo wieczności
448. [Tryby lochów i Kolei Refrakcji [1505] — nazwa] 우.미.다 게.판
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1505].name
   limit: do 40 znaków
   EN: S.E.A. C.R
   PL: M.O.R.Z.E. K.R.A.B.
449. [Tryby lochów i Kolei Refrakcji [1506] — nazwa] 끝도 없이 막힌 길
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1506].name
   limit: do 40 znaków
   EN: Impenetrable Path
   PL: Droga bez wyjścia
450. [Tryby lochów i Kolei Refrakcji [1507] — nazwa] 혈귀가 되지 못한 자들
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1507].name
   limit: do 40 znaków
   EN: Who Couldn't be Bloodfiends
   PL: Ci, którzy nie stali się Krwiopijcami
451. [Tryby lochów i Kolei Refrakcji [1122] — nazwa] 선의의 순례
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1122].name
   limit: do 40 znaków
   EN: Pilgrimage of Compassion
   PL: Pielgrzymka dobrej woli
452. [Tryby lochów i Kolei Refrakcji [1508] — nazwa] 아름다운 목소리
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1508].name
   limit: do 40 znaków
   EN: A Beautiful Voice
   PL: Piękny głos
453. [Tryby lochów i Kolei Refrakcji [1509] — nazwa] 녹빛 여명의 시련
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1509].name
   limit: do 40 znaków
   EN: The Dawn of Green
   PL: Próba Zielonego Świtu
454. [Tryby lochów i Kolei Refrakcji [1510] — nazwa] 어느 도서관의 어떤 책 속으로
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1510].name
   limit: do 50 znaków
   EN: Into a Certain Library's Book
   PL: W głąb pewnej księgi z pewnej biblioteki
455. [Tryby lochów i Kolei Refrakcji [1123] — nazwa] 워프특급 살인사건 BokGak
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1123].name
   limit: do 50 znaków
   EN: Murder on the WARP Express BokGak
   PL: Morderstwo w Warp Expressie BokGak
456. [Tryby lochów i Kolei Refrakcji [1024] — nazwa] 현혹, 방황, 불신
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1024].name
   limit: do 40 znaków
   EN: Charm, Wander, Doubt
   PL: Oczarowanie, błądzenie, nieufność
457. [Tryby lochów i Kolei Refrakcji [1025] — nazwa] 교본
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1025].name
   limit: do 40 znaków
   EN: Textbook
   PL: Podręcznik
458. [Tryby lochów i Kolei Refrakcji [1026] — nazwa] 검과 작품
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1026].name
   limit: do 40 znaków
   EN: Blade and Artwork
   PL: Miecz i dzieło
459. [Tryby lochów i Kolei Refrakcji [1027] — nazwa] 끊어지지 않는
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1027].name
   limit: do 40 znaków
   EN: The Unsevering
   PL: Nierozerwana
460. [Tryby lochów i Kolei Refrakcji [1124] — nazwa] 호박색 어스름의 시련
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1124].name
   limit: do 40 znaków
   EN: The Dusk of Amber
   PL: Próba Bursztynowego Zmierzchu
461. [Tryby lochów i Kolei Refrakcji [1125] — nazwa] LCB 정기검진 BokGak
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1125].name
   limit: do 40 znaków
   EN: LCB Regular Check-up BokGak
   PL: Okresowe badania LCB BokGak
462. [Tryby lochów i Kolei Refrakcji [3001] — nazwa] 뽕.황
   źródło: MirrorDungeonTheme-1.json :: dataList[id=3001].name
   limit: do 40 znaków
   EN: The B.E.
   PL: The B.E.
463. [Tryby lochów i Kolei Refrakcji [1126] — nazwa] 타래 엮기
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1126].name
   limit: do 40 znaków
   EN: Twining Threads
   PL: Splatanie nici
464. [Tryby lochów i Kolei Refrakcji [1127] — nazwa] 심야청소 BokGak
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1127].name
   limit: do 40 znaków
   EN: Nocturnal Sweeping BokGak
   PL: Nocne zamiatanie BokGak
465. [Tryby lochów i Kolei Refrakcji [1511] — nazwa] 코드 퍼플
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1511].name
   limit: do 40 znaków
   EN: Code Purple
   PL: Code Purple
466. [Tryby lochów i Kolei Refrakcji [1512] — nazwa] 무게를 진 자들
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1512].name
   limit: do 40 znaków
   EN: Bearers of Weight
   PL: Dźwigający ciężar
467. [Tryby lochów i Kolei Refrakcji [1513] — nazwa] 1호선 : 광기
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1513].name
   limit: do 40 znaków
   EN: Line 1 : MADNESS
   PL: Linia 1: SZALEŃSTWO
468. [Tryby lochów i Kolei Refrakcji [1514] — nazwa] 축복의 카니발
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1514].name
   limit: do 40 znaków
   EN: Blessed Carnival
   PL: Błogosławiony karnawał
469. [Tryby lochów i Kolei Refrakcji [1515] — nazwa] 페어리테일
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1515].name
   limit: do 40 znaków
   EN: Fairy Tale
   PL: Baśń
470. [Tryby lochów i Kolei Refrakcji [1516] — nazwa] 핏물진 비린내
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1516].name
   limit: do 40 znaków
   EN: Bloodtinged Ichthyic Odor
   PL: Krwawy, rybi odór
471. [Tryby lochów i Kolei Refrakcji [1517] — nazwa] 즉결처형의 시간
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1517].name
   limit: do 50 znaków
   EN: Complete & Total Extermination
   PL: Czas egzekucji doraźnej
472. [Tryby lochów i Kolei Refrakcji [1518] — nazwa] 라만차랜드의 주인
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1518].name
   limit: do 40 znaków
   EN: The Master of La Manchaland
   PL: Pan La Manchaland
473. [Tryby lochów i Kolei Refrakcji [1519] — nazwa] 삽시호
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1519].name
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Tryby lochów i Kolei Refrakcji [1520] — nazwa] 한 봄 밤의 꿈 2
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1520].name
   limit: do 40 znaków
   EN: A Midspring Night's Dream 2
   PL: Sen nocy wiosennej 2
475. [Tryby lochów i Kolei Refrakcji [1128] — nazwa] 경험기억
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1128].name
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Tryby lochów i Kolei Refrakcji [1028] — nazwa] 오픈런
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1028].name
   limit: do 40 znaków
   EN: Storefront Campout
   PL: Szturm na otwarcie
477. [Tryby lochów i Kolei Refrakcji [1029] — nazwa] 번잡한 색채
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1029].name
   limit: do 40 znaków
   EN: An Anarchy of Colors
   PL: Zgiełk barw
478. [Tryby lochów i Kolei Refrakcji [1030] — nazwa] 보존의 신념
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1030].name
   limit: do 40 znaków
   EN: Creed of Preservation
   PL: Wiara w zachowanie
479. [Tryby lochów i Kolei Refrakcji [1031] — nazwa] 탐식의 재림
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1031].name
   limit: do 40 znaków
   EN: Readvent of Gluttony
   PL: Powrót obżarstwa
480. [Tryby lochów i Kolei Refrakcji [1129] — nazwa] 새벽 뒤 꿰뚫어 오는 쐐기
   źródło: MirrorDungeonTheme-1.json :: dataList[id=1129].name
   limit: do 50 znaków
   EN: The Wedge in the Wake of Dawnbreak
   PL: Klin nadciągający za świtem

## Tryby lochów i Kolei Refrakcji: MirrorDungeonUI
- plik gry: `MirrorDungeonUI.json`

481. [Tryby lochów i Kolei Refrakcji [mirrordungeonui_level_up] — tekst] 성장 인격 선택
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeonui_level_up].content
   limit: do 120 znaków
   EN: Choose Identity to Level Up
   PL: Wybór Tożsamości do rozwoju
482. [Tryby lochów i Kolei Refrakcji [mirrordungeonui_ask_level_up] — tekst] 해당 인격을 성장시키겠습니까?
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeonui_ask_level_up].content
   limit: do 120 znaków
   EN: Will you enhance the selected Identity?
   PL: Rozwinąć tę Tożsamość?
483. [Tryby lochów i Kolei Refrakcji [mirrordungeonui_warning_stop_dungeon] — tekst] ※탐사를 마칠 시, 현재까지 클리어한 층을 기준으로 보상이 지급됩니다.
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeonui_warning_stop_dungeon].content
   limit: do 120 znaków
   EN: ※ If you quit exploration, you’ll return with rewards based on the floors you’ve cleared.
   PL: ※ Po zakończeniu eksploracji nagrody zostaną przyznane za dotąd ukończone piętra.
484. [Tryby lochów i Kolei Refrakcji [mirrordungeonui_current_reward] — tekst] 현재 보상
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeonui_current_reward].content
   limit: do 120 znaków
   EN: Current Rewards
   PL: Obecne nagrody
485. [Tryby lochów i Kolei Refrakcji [mirrordungeonui_acquire_new_character] — tekst] 인격 획득
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeonui_acquire_new_character].content
   limit: do 120 znaków
   EN: Identity Acquired
   PL: Pozyskanie Tożsamości
486. [Tryby lochów i Kolei Refrakcji [mirrordungeonui_level_up_complete] — tekst] 인격 성장 완료
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeonui_level_up_complete].content
   limit: do 120 znaków
   EN: Identity Upgraded
   PL: Tożsamość rozwinięta
487. [Tryby lochów i Kolei Refrakcji [mirrordungeonui_continue] — tekst] 탐사를 계속 진행하겠습니까?
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeonui_continue].content
   limit: do 120 znaków
   EN: Will you continue exploration?
   PL: Kontynuować eksplorację?
488. [Tryby lochów i Kolei Refrakcji [mirrordungeonui_select_character] — tekst] 수감자 선택
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeonui_select_character].content
   limit: do 120 znaków
   EN: Select Sinner
   PL: Wybór Grzesznika
489. [Tryby lochów i Kolei Refrakcji [mirrordungeonui_able_to_equip] — tekst] 장착 가능
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeonui_able_to_equip].content
   limit: do 120 znaków
   EN: Can Equip
   PL: Można założyć
490. [Tryby lochów i Kolei Refrakcji [mirrordungeon_success_to_levelup] — tekst] 인격 단계 상승!
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_success_to_levelup].content
   limit: do 120 znaków
   EN: Identity Powered Up!
   PL: Stopień Tożsamości w górę!
491. [Tryby lochów i Kolei Refrakcji [mirrordungeon_additional_exp] — tekst] 금일 패스 경험치 추가 보상
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_additional_exp].content
   limit: do 120 znaków
   EN: Daily Pass EXP Bonus
   PL: Dzienna premia EXP przepustki
492. [Tryby lochów i Kolei Refrakcji [mirrordungeon_already_in_member] — tekst] 출전 중
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_already_in_member].content
   limit: do 120 znaków
   EN: On Team
   PL: W walce
493. [Tryby lochów i Kolei Refrakcji [mirrordungeon_select_start_character] — tekst] 거울 세계 진입
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_select_start_character].content
   limit: do 120 znaków
   EN: Enter Mirror World
   PL: Wejdź do lustrzanego świata
494. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_ego_gift_popup] — tekst] E.G.O 기프트를 획득하였습니다!
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_acquire_ego_gift_popup].content
   limit: do 120 znaków
   EN: E.G.O Gift GET!
   PL: Zdobyto E.G.O Gift!
495. [Tryby lochów i Kolei Refrakcji [mirrordungeon_additional_exp_weekly] — tekst] 금주 패스 경험치 추가 보상
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_additional_exp_weekly].content
   limit: do 120 znaków
   EN: Weekly Pass EXP Bonus
   PL: Tygodniowa premia EXP przepustki
496. [Tryby lochów i Kolei Refrakcji [mirrordungeon_daily_free] — tekst] 일일 1회 무료
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_daily_free].content
   limit: do 120 znaków
   EN: Daily Free Entry
   PL: 1 darmowe wejście dziennie
497. [Tryby lochów i Kolei Refrakcji [mirrordungeon_entrance_quit_former_simulation] — tekst] 기존 시뮬레이션을 그만 두시겠습니까?
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_entrance_quit_former_simulation].content
   limit: do 120 znaków
   EN: Terminate the ongoing simulation?
   PL: Porzucić dotychczasową symulację?
498. [Tryby lochów i Kolei Refrakcji [mirrordungeon_progress_rate_simulation] — tekst] {0} 시뮬레이션 진행도
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_progress_rate_simulation].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Simulation Progress
   PL: Postęp symulacji {0}
499. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resume_simulation] — tekst] 시뮬레이션 재개
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_resume_simulation].content
   limit: do 120 znaków
   EN: Resume Simulation
   PL: Wznów symulację
500. [Tryby lochów i Kolei Refrakcji [mirrordungeon_stop_simulation] — tekst] 시뮬레이션 중단
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_stop_simulation].content
   limit: do 120 znaków
   EN: Halt Simulation
   PL: Przerwij symulację
501. [Tryby lochów i Kolei Refrakcji [mirrordungeon_simulation_info_1] — tekst] ◆ 소비 엔케팔린 없음
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_simulation_info_1].content
   limit: do 120 znaków
   EN: ◆ No Enkephalin Cost
   PL: ◆ Bez zużycia Enkefaliny
502. [Tryby lochów i Kolei Refrakcji [mirrordungeon_simulation_info_2] — tekst] ◆ 획득 보상 없음
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_simulation_info_2].content
   limit: do 120 znaków
   EN: ◆ No Rewards
   PL: ◆ Brak nagród
503. [Tryby lochów i Kolei Refrakcji [mirrordungeon_progress] — tekst] 탐사 재개
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_progress].content
   limit: do 120 znaków
   EN: Resume
   PL: Wznów eksplorację
504. [Tryby lochów i Kolei Refrakcji [mirrordungeon_stop] — tekst] 탐사 중단
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_stop].content
   limit: do 120 znaków
   EN: Halt Exploration
   PL: Przerwij eksplorację
505. [Tryby lochów i Kolei Refrakcji [mirrordungeon_dungeon_name_simulation] — tekst] {0} 시뮬레이션
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_dungeon_name_simulation].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Simulation
   PL: Symulacja {0}
506. [Tryby lochów i Kolei Refrakcji [mirrordungeon_warning_not_equip_ego] — tekst] E.G.O를 장착하지 않았습니다.\n이대로 진행하시겠습니까?
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_warning_not_equip_ego].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: E.G.O not equipped.\nAre you sure you wish to proceed?
   PL: Nie założono E.G.O.\nKontynuować?
507. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards] — tekst] 보상 수령
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_acquire_rewards].content
   limit: do 120 znaków
   EN: Claim Rewards
   PL: Odbierz nagrody
508. [Tryby lochów i Kolei Refrakcji [mirrordungeon_ask_select_character_level_up] — tekst] 성장 인격 선택 가능 횟수
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_ask_select_character_level_up].content
   limit: do 120 znaków
   EN: Enhancements Used
   PL: Dostępne wybory rozwoju Tożsamości
509. [Tryby lochów i Kolei Refrakcji [mirrordungeon_simulation_info_no_use_module] — tekst] ◆ 엔케팔린 모듈 소비하지 않음
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_simulation_info_no_use_module].content
   limit: do 120 znaków
   EN: ◆ No Enkephalin Module Cost
   PL: ◆ Bez zużycia modułów Enkefaliny
510. [Tryby lochów i Kolei Refrakcji [mirrordungeon_after_levelup] — tekst] {0} 단계 완료
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_after_levelup].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Level Up #{0}
   PL: Stopień {0} ukończony
511. [Tryby lochów i Kolei Refrakcji [mirrordunge_ego_gift_history_button_label] — tekst] E.G.O 기프트 기록집
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordunge_ego_gift_history_button_label].content
   limit: do 120 znaków
   EN: E.G.O Gift Compendium
   PL: Kompendium E.G.O Gift
512. [Tryby lochów i Kolei Refrakcji [mirrordungeon_weekly_reset_description] — tekst] 주간 기록이 초기화되었습니다.\n유리창으로 이동합니다.
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_weekly_reset_description].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The weekly record has been reset.\nMoving over to the Window.
   PL: Zapisy tygodniowe zostały wyzerowane.\nPrzejście do Okna.
513. [Tryby lochów i Kolei Refrakcji [mirrordungeon_simulation_on] — tekst] ! 시뮬레이션 중
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_simulation_on].content
   limit: do 120 znaków
   EN: ! Simulating… !
   PL: ! Trwa symulacja
514. [Tryby lochów i Kolei Refrakcji [mirrordungeon_participated] — tekst] 참여 중
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_participated].content
   limit: do 120 znaków
   EN: Participant
   PL: Uczestniczy
515. [Tryby lochów i Kolei Refrakcji [select_ego_gift] — tekst] E.G.O 기프트 선택
   źródło: MirrorDungeonUI.json :: dataList[id=select_ego_gift].content
   limit: do 120 znaków
   EN: Select E.G.O Gift
   PL: Wybór E.G.O Gift
516. [Tryby lochów i Kolei Refrakcji [explore_dungeon_finished] — tekst] 탐사 완료
   źródło: MirrorDungeonUI.json :: dataList[id=explore_dungeon_finished].content
   limit: do 120 znaków
   EN: Exploration Complete
   PL: Eksploracja ukończona
517. [Tryby lochów i Kolei Refrakcji [participated_personality] — tekst] 참여 인격
   źródło: MirrorDungeonUI.json :: dataList[id=participated_personality].content
   limit: do 120 znaków
   EN: Identities
   PL: Tożsamości w wyprawie
518. [Tryby lochów i Kolei Refrakcji [dungeon_final_area] — tekst] 최종 탐사 구역
   źródło: MirrorDungeonUI.json :: dataList[id=dungeon_final_area].content
   limit: do 120 znaków
   EN: Last Reached
   PL: Ostatni osiągnięty obszar
519. [Tryby lochów i Kolei Refrakcji [total_progress_rate] — tekst] 총 진행도
   źródło: MirrorDungeonUI.json :: dataList[id=total_progress_rate].content
   limit: do 120 znaków
   EN: Total Progress
   PL: Całkowity postęp
520. [Tryby lochów i Kolei Refrakcji [mirrordungeon_weekly_reset] — tekst] 이전 플레이 기록이 만료되었습니다.\n보상을 수령하십시오.
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordungeon_weekly_reset].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The previous session has expired.\nPlease claim your rewards.
   PL: Poprzedni zapis rozgrywki wygasł.\nOdbierz nagrody.
521. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_error_desc] — tekst] 서버 오류로 인하여 데이터가 손실되었습니다.
   źródło: MirrorDungeonUI.json :: dataList[id=mirror_dungeon_error_desc].content
   limit: do 120 znaków
   EN: Data was lost due to a server error.
   PL: Dane utracone z powodu błędu serwera.
522. [Tryby lochów i Kolei Refrakcji [mirrordunge_achievement_history_button_label] — tekst] 거울 투영 / 업적
   źródło: MirrorDungeonUI.json :: dataList[id=mirrordunge_achievement_history_button_label].content
   limit: do 120 znaków
   EN: Mirror Projection / Achievements
   PL: Projekcja lustrzana / Osiągnięcia

## Tryby lochów i Kolei Refrakcji: MirrorDungeonUI_2
- plik gry: `MirrorDungeonUI_2.json`

523. [Tryby lochów i Kolei Refrakcji [mirrordungeon_product_list] — tekst] 상품 목록
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_product_list].content
   limit: do 120 znaków
   EN: Product Catalogue
   PL: Lista towarów
524. [Tryby lochów i Kolei Refrakcji [ego_gift_list] — tekst] 보유 E.G.O 기프트
   źródło: MirrorDungeonUI_2.json :: dataList[id=ego_gift_list].content
   limit: do 120 znaków
   EN: E.G.O Gifts Owned
   PL: Posiadane E.G.O Gift
525. [Tryby lochów i Kolei Refrakcji [normal_difficulty] — tekst] 일반 난이도
   źródło: MirrorDungeonUI_2.json :: dataList[id=normal_difficulty].content
   limit: do 120 znaków
   EN: Normal
   PL: Poziom Normal
526. [Tryby lochów i Kolei Refrakcji [hard_difficulty] — tekst] 어려움 난이도
   źródło: MirrorDungeonUI_2.json :: dataList[id=hard_difficulty].content
   limit: do 120 znaków
   EN: Hard
   PL: Poziom Trudności Hard
527. [Tryby lochów i Kolei Refrakcji [start_buffs] — tekst] 적용 효과 목록
   źródło: MirrorDungeonUI_2.json :: dataList[id=start_buffs].content
   limit: do 120 znaków
   EN: Active Effects
   PL: Aktywne efekty
528. [Tryby lochów i Kolei Refrakcji [enter_normal_difficulty] — tekst] 일반 난이도 입장
   źródło: MirrorDungeonUI_2.json :: dataList[id=enter_normal_difficulty].content
   limit: do 120 znaków
   EN: Enter Normal Dungeon
   PL: Wejdź na poziom Normal
529. [Tryby lochów i Kolei Refrakcji [enter_hard_difficulty] — tekst] 어려움 난이도 입장
   źródło: MirrorDungeonUI_2.json :: dataList[id=enter_hard_difficulty].content
   limit: do 120 znaków
   EN: Enter Hard Dungeon
   PL: Wejdź na poziom Hard
530. [Tryby lochów i Kolei Refrakcji [list_of_applied_effects] — tekst] 적용 효과 목록
   źródło: MirrorDungeonUI_2.json :: dataList[id=list_of_applied_effects].content
   (powtórzenie elementu 527 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
531. [Tryby lochów i Kolei Refrakcji [activation_complete] — tekst] 활성화 완료
   źródło: MirrorDungeonUI_2.json :: dataList[id=activation_complete].content
   limit: do 120 znaków
   EN: Activated
   PL: Aktywowano
532. [Tryby lochów i Kolei Refrakcji [lack_of_points] — tekst] 별빛이 부족합니다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=lack_of_points].content
   limit: do 120 znaków
   EN: Not enough Starlight.
   PL: Za mało Światła Gwiazd.
533. [Tryby lochów i Kolei Refrakcji [require_to_activate_former_buffs] — tekst] 이전 단계 버프를\n별새김해야 합니다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=require_to_activate_former_buffs].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Engrave Stars on the previous\nstage's Starter Buffs first.
   PL: Najpierw wyryj w gwiazdach\nwzmocnienia poprzedniego stopnia.
534. [Tryby lochów i Kolei Refrakcji [weekly_bonus_reward] — tekst] 주간 추가 보상
   źródło: MirrorDungeonUI_2.json :: dataList[id=weekly_bonus_reward].content
   limit: do 120 znaków
   EN: Weekly Bonuses
   PL: Premia tygodniowa
535. [Tryby lochów i Kolei Refrakcji [hard_dungeon_reward] — tekst] 어려움 난이도 보상
   źródło: MirrorDungeonUI_2.json :: dataList[id=hard_dungeon_reward].content
   limit: do 120 znaków
   EN: Hard Rewards
   PL: Nagrody poziomu Hard
536. [Tryby lochów i Kolei Refrakcji [dungeon_shop_return_title] — tekst] 구매하지 않는다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_return_title].content
   limit: do 120 znaków
   EN: Don't purchase.
   PL: Nie kupuj.
537. [Tryby lochów i Kolei Refrakcji [dungeon_shop_return_desc] — tekst] 상점 화면으로 이동
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_return_desc].content
   limit: do 120 znaków
   EN: Move to Shop
   PL: Przejście do ekranu sklepu
538. [Tryby lochów i Kolei Refrakcji [dungeon_shop_heal_title_one] — tekst] 값비싼 자양강장제를 선택한다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_heal_title_one].content
   limit: do 120 znaków
   EN: Choose the expensive tonic.
   PL: Wybierz drogi tonik.
539. [Tryby lochów i Kolei Refrakcji [dungeon_shop_heal_desc_one_hp_perc_mp_int] — tekst] 선택한 수감자 체력 {0}%, 정신력 {1} 회복
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_heal_desc_one_hp_perc_mp_int].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: The selected Sinner heals {0}% HP and {1} SP
   PL: Wybrany Grzesznik odzyskuje {0}% HP i {1} pkt Poczytalności
540. [Tryby lochów i Kolei Refrakcji [dungeon_shop_heal_title_all] — tekst] 에너지 드링크를 선택한다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_heal_title_all].content
   limit: do 120 znaków
   EN: Choose the energy drinks.
   PL: Wybierz napoje energetyczne.
541. [Tryby lochów i Kolei Refrakcji [dungeon_shop_heal_desc_all_hp_perc_mp_int] — tekst] 모든 수감자 체력 {0}%, 정신력 {1} 회복
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_heal_desc_all_hp_perc_mp_int].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: All Sinners heal {0}% HP and {1} SP
   PL: Wszyscy Grzesznicy odzyskują {0}% HP i {1} pkt Poczytalności
542. [Tryby lochów i Kolei Refrakcji [dungeon_shop_purchase_title] — tekst] 구매한다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_purchase_title].content
   limit: do 120 znaków
   EN: Purchase.
   PL: Kup.
543. [Tryby lochów i Kolei Refrakcji [dungeon_shop_change_formation_title] — tekst] 부스러기 안에 보이는 거울 조각을 집어든다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_change_formation_title].content
   limit: do 120 znaków
   EN: Pick up a mirror shard amid the crumbs.
   PL: Podnieś odłamek lustra widoczny wśród okruchów.
544. [Tryby lochów i Kolei Refrakcji [dungeon_shop_change_formation_desc] — tekst] 현재 편성에 새로운 인격 또는 E.G.O를 추가
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_change_formation_desc].content
   limit: do 120 znaków
   EN: Add a new Identity or E.G.O to the current team
   PL: Dodaje nową Tożsamość lub E.G.O do obecnego składu
545. [Tryby lochów i Kolei Refrakcji [dungeon_shop_heal_character] — tekst] 수감자 회복
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_heal_character].content
   limit: do 120 znaków
   EN: Heal Sinner
   PL: Lecz Grzesznika
546. [Tryby lochów i Kolei Refrakcji [dungeon_shop_change_formation] — tekst] 편성
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_change_formation].content
   limit: do 120 znaków
   EN: Team
   PL: Skład
547. [Tryby lochów i Kolei Refrakcji [dungeon_shop_upgrade_personality] — tekst] {0} 스킬 교체
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_upgrade_personality].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Replace {0}'s Skill
   PL: Wymiana umiejętności: {0}
548. [Tryby lochów i Kolei Refrakcji [dungeon_shop_upgrade_personality_0_title] — tekst] 적당한 비용을 치룬다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_upgrade_personality_0_title].content
   limit: do 120 znaków
   EN: Pay a moderate price.
   PL: Zapłać umiarkowaną cenę.
549. [Tryby lochów i Kolei Refrakcji [dungeon_shop_upgrade_personality_1_title] — tekst] 큰 값을 치룬다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_upgrade_personality_1_title].content
   limit: do 120 znaków
   EN: Pay a large sum.
   PL: Zapłać wysoką cenę.
550. [Tryby lochów i Kolei Refrakcji [dungeon_shop_upgrade_personality_2_title] — tekst] 어마어마한 값을 치룬다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_upgrade_personality_2_title].content
   limit: do 120 znaków
   EN: Pay a tremendous price.
   PL: Zapłać horrendalną cenę.
551. [Tryby lochów i Kolei Refrakcji [dungeon_shop_upgrade_personality_desc] — tekst] 해당 인격이 보유한 [스킬 {2} - {0}] 중 하나를 [스킬 {3} - {1}]으로 변경
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_upgrade_personality_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {2}, {0}, {3}, {1}
   EN: Change one of the Identity's [skills {2} - {0}] to a [skill {3} - {1}]
   PL: Zmienia 1 z [umiejętności {2} - {0}] tej Tożsamości na [umiejętność {3} - {1}]
552. [Tryby lochów i Kolei Refrakcji [dungeon_shop_out] — tekst] 나가기
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_shop_out].content
   limit: do 120 znaków
   EN: Leave
   PL: Wyjdź
553. [Tryby lochów i Kolei Refrakcji [mirrordungeon_2_hard_open_at] — tekst] 거울의 거울 보통 난이도 클리어 시 개방
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_2_hard_open_at].content
   limit: do 120 znaków
   EN: Clear Mirror of Mirrors on Normal to unlock
   PL: Odblokowanie: ukończ Lustro w Lustrze na poziomie Normal
554. [Tryby lochów i Kolei Refrakcji [mirrordungeon_with_number] — tekst] 거울 던전 {0}
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_with_number].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Mirror Dungeon {0}
   PL: Loch Lustra {0}
555. [Tryby lochów i Kolei Refrakcji [mirrordungeon_select_buffs_title] — tekst] 선택지 효과 선택
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_select_buffs_title].content
   limit: do 120 znaków
   EN: Select Event Effect
   PL: Wybór efektu opcji
556. [Tryby lochów i Kolei Refrakcji [acquire_additional_rewards] — tekst] 추가 보상 받기
   źródło: MirrorDungeonUI_2.json :: dataList[id=acquire_additional_rewards].content
   limit: do 120 znaków
   EN: Receive additional rewards
   PL: Odbierz dodatkowe nagrody
557. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_using_chance_desc] — tekst] 「주간 추가 보상」 기회를 소모하여 보너스 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_using_chance_desc].content
   limit: do 120 znaków
   EN: Spend your 「Weekly Bonuses」 to claim the bonus rewards?
   PL: Zużyć szansę “Premii tygodniowej” i odebrać premię?
558. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_not_using_chance_desc] — tekst] 「주간 추가 보상」 기회가 남아있습니다. "주간 추가 보상" 기회를 사용하지 않고 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_not_using_chance_desc].content
   limit: do 170 znaków
   EN: You have Weekly Bonus Eligibility remaining. Are you sure you want to claim the current rewards without using the Eligibility?
   PL: Zostały szanse “Premii tygodniowej”. Odebrać nagrody bez ich użycia?
559. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_no_chance_desc] — tekst] 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_no_chance_desc].content
   limit: do 120 znaków
   EN: Claim the rewards?
   PL: Odebrać nagrody?
560. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_start_buffs_chip_name] — tekst] 별빛
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_start_buffs_chip_name].content
   limit: do 120 znaków
   EN: Starlight
   PL: Światło Gwiazd
561. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_exit_without_acquire_rewards] — tekst] 보상을 수령하지 않고 탐사를 종료하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_exit_without_acquire_rewards].content
   limit: do 120 znaków
   EN: End expedition without claiming rewards?
   PL: Zakończyć eksplorację bez odbierania nagród?
562. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_1] — tekst] 반걸음 더
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_1].content
   limit: do 120 znaków
   EN: Half a Step More
   PL: Jeszcze pół kroku
563. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_2] — tekst] 투지
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_2].content
   limit: do 120 znaków
   EN: Fighting Spirit
   PL: Wola walki
564. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_3] — tekst] 약점 파악
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_3].content
   limit: do 120 znaków
   EN: Spotting Vulnerabilities
   PL: Rozpoznanie słabości
565. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_4] — tekst] 나아갈 투지
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_4].content
   limit: do 120 znaków
   EN: Spirit to Push Ahead
   PL: Wola, by iść naprzód
566. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_5] — tekst] 약점 집중
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_5].content
   limit: do 120 znaków
   EN: Focusing Vulnerabilities
   PL: Skupienie na słabościach
567. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_6] — tekst] 체력 단련
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_6].content
   limit: do 120 znaków
   EN: Physical Training
   PL: Trening ciała
568. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_7] — tekst] 엿보이는 간절함
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_7].content
   limit: do 120 znaków
   EN: Glimpse of Earnestness
   PL: Przebłysk determinacji
569. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_8] — tekst] 고강도 체력 단련
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_8].content
   limit: do 120 znaków
   EN: Intense Training
   PL: Intensywny trening
570. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_9] — tekst] 자생
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_9].content
   limit: do 120 znaków
   EN: Autogenic
   PL: Samoodnowa
571. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_10] — tekst] 맞물린 가능성
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_10].content
   limit: do 120 znaków
   EN: Meshed Possibilities
   PL: Zazębiające się Możliwości
572. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_11] — tekst] 단 하나의 주머니
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_11].content
   limit: do 120 znaków
   EN: Just One Pocket
   PL: Jedna jedyna sakiewka
573. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_12] — tekst] 한걸음 더
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_12].content
   limit: do 120 znaków
   EN: One Step Further
   PL: Jeszcze jeden krok
574. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_13] — tekst] 우연한 습득물
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_13].content
   limit: do 120 znaków
   EN: Fortuitous Find
   PL: Przypadkowe znalezisko
575. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_14] — tekst] 돋보이는 주머니
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_14].content
   limit: do 120 znaków
   EN: Distinct Pocket
   PL: Pokaźna sakiewka
576. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_15] — tekst] 견고한 수비
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_15].content
   limit: do 120 znaków
   EN: Solid Defense
   PL: Twarda obrona
577. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_16] — tekst] 재빠른 다리
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_16].content
   limit: do 120 znaków
   EN: Quick Legs
   PL: Zwinne nogi
578. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_17] — tekst] 준족
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_17].content
   limit: do 120 znaków
   EN: Fleet-footed
   PL: Rącze nogi
579. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_18] — tekst] 스쳐가는 공격
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_18].content
   limit: do 120 znaków
   EN: Grazing Attack
   PL: Muskający atak
580. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_buffs_title_19] — tekst] 굳센 정신
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_buffs_title_19].content
   limit: do 120 znaków
   EN: Stalwart Spirit
   PL: Niezłomny Duch
581. [Tryby lochów i Kolei Refrakcji [mirrordungeon_unable_to_purchase_buffs_when_running_dungeon] — tekst] 던전 진행 중에는 시작 버프를 구매할 수 없습니다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_unable_to_purchase_buffs_when_running_dungeon].content
   limit: do 120 znaków
   EN: You may not purchase starter buffs while an expedition is in progress.
   PL: Podczas trwającej wyprawy nie można kupować wzmocnień startowych.
582. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resting_open] — tekst] 부디 편히 쉬었다 가시길!\n\n혹여 원하는 게 만남이라면, 책상 위에 그것을 올려주세요.\n\n- 자판기를 찾아 미로를 여행하는 편의점 주인 올림
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_resting_open].content
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Feel free to take a rest here!\n\nIf you'd like a chance meeting, please place that on the desk.\n\n- Convenience store owner exploring the maze for a dispenser
   PL: Oby odpoczynek był udany!\n\nJeśli przypadkiem szukasz spotkania, połóż to na biurku.\n\n- Właściciel sklepu całodobowego, wędrujący po labiryncie w poszukiwaniu automatu
583. [Tryby lochów i Kolei Refrakcji [mirrordungeon_shop_open] — tekst] 자판기에서 흘러나오는 진동음이 공간을 가득 메운다.\n\n그것은 우리가 무엇을 원하는지 알고 있다.\n\n우리 역시 그게 원하는 것이 무엇인지를 알고 있다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_shop_open].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The dispenser's hum fills the air.\n\nIt knows what we want.\n\nWe also know what it wants.
   PL: Pomruk płynący z automatu wypełnia przestrzeń.\n\nOn wie, czego chcemy.\n\nA my też wiemy, czego chce on.
584. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resting_heal_title] — tekst] 편히 쉰다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_resting_heal_title].content
   limit: do 120 znaków
   EN: Take a rest.
   PL: Odpocznij.
585. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resting_heal_desc] — tekst] 수감자 회복
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_resting_heal_desc].content
   limit: do 120 znaków
   EN: Sinners heal HP
   PL: Leczy Grzeszników
586. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resting_heal_desc_1] — tekst] 선택한 수감자 체력 {0}% 회복
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_resting_heal_desc_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: The selected Sinner heals {0}% HP
   PL: Wybrany Grzesznik odzyskuje {0}% HP
587. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resting_heal_desc_2] — tekst] 모든 수감자 체력 {0}% 회복
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_resting_heal_desc_2].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: All Sinners heal {0}% HP
   PL: Wszyscy Grzesznicy odzyskują {0}% HP
588. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resting_change_formation_title] — tekst] 부스러기를 테이블 위에 올려둔다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_resting_change_formation_title].content
   limit: do 120 znaków
   EN: Place the crumb on the table.
   PL: Połóż okruch na stole.
589. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resting_change_formation_desc] — tekst] 현재 편성에 새로운 인격 또는 E.G.O를 추가
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_resting_change_formation_desc].content
   (powtórzenie elementu 544 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [Tryby lochów i Kolei Refrakcji [hard_difficulty_en] — tekst] 어려움 난이도
   źródło: MirrorDungeonUI_2.json :: dataList[id=hard_difficulty_en].content
   (powtórzenie elementu 526 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [Tryby lochów i Kolei Refrakcji [mirrordungeon_2_normal_open_at] — tekst] 주요이야기 4-54, 시작의 거울 클리어 시 개방
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_2_normal_open_at].content
   limit: do 120 znaków
   EN: Clear Main Story 4-54 and Mirror of the Beginning to unlock
   PL: Odblokowanie: ukończ Główną historię 4-54 i Lustro Początku
592. [Tryby lochów i Kolei Refrakcji [mirrordungeon_2_shop_stageinfo_title] — tekst] 진동음이 굵게 울리는 공간
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_2_shop_stageinfo_title].content
   limit: do 120 znaków
   EN: Thick Rumbling Hum
   PL: Przestrzeń z głębokim pomrukiem
593. [Tryby lochów i Kolei Refrakcji [mirrordungeon_2_shop_stageinfo_desc] — tekst] 섬뜩하리만치 텅 빈 공간이 자판기에서 흘러나오는 진동음으로 메워진다.\n\n그 목소리는 말한다. 너희가 가진 그 부스러기를 바친다면 쓸모있는 것으로 바꾸어 주겠다고.\n\n정체를 알 수 없는 그것을 향해 홀린 듯이 다가간다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_2_shop_stageinfo_desc].content
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The eerily empty space is occupied by the hum coming from the dispenser.\n\nThe voice speaks: 'Yield that crumb you have, and it'll be exchanged for something useful.'\n\nYou're drawn by the mysterious object.
   PL: Upiornie pustą przestrzeń wypełnia pomruk płynący z automatu.\n\nGłos mówi: oddajcie te wasze okruchy, a zamienię je w coś pożytecznego.\n\nJak urzeczony podchodzę do tego czegoś, czego natury nie sposób odgadnąć.
594. [Tryby lochów i Kolei Refrakcji [mirrordungeon_2_resting_stageinfo_title] — tekst] 고요함이 짙게 드리운 공간
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_2_resting_stageinfo_title].content
   limit: do 120 znaków
   EN: Dense Quietness
   PL: Przestrzeń spowita gęstą ciszą
595. [Tryby lochów i Kolei Refrakcji [mirrordungeon_2_resting_stageinfo_desc] — tekst] 고요함에 고통을 묻어두거나,\n그 속에서 고통을 함께할 자를 꺼내어보자.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_2_resting_stageinfo_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You may bury your pain in the quiet,\nor bring out someone to share the pain with.
   PL: Można pogrzebać ból w ciszy\nalbo wydobyć z niej kogoś, kto będzie go dzielił.
596. [Tryby lochów i Kolei Refrakcji [dungeon_resting_change_formation_title] — tekst] 부스러기 안에 보이는 거울 조각을 집어든다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_resting_change_formation_title].content
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [Tryby lochów i Kolei Refrakcji [dungeon_resting_change_formation_desc] — tekst] 현재 편성에 새로운 인격 또는 E.G.O를 추가
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_resting_change_formation_desc].content
   (powtórzenie elementu 544 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [Tryby lochów i Kolei Refrakcji [dungeon_resting_heal_title_one] — tekst] 제일 피곤해보이는 수감자를 의자에 눕힌다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_resting_heal_title_one].content
   limit: do 120 znaków
   EN: Place the most tired Sinner in the chair.
   PL: Połóż na krześle Grzesznika, który wygląda na najbardziej zmęczonego.
599. [Tryby lochów i Kolei Refrakcji [dungeon_resting_heal_title_all] — tekst] 수감자 전원이 의자에 걸터앉아 휴식을 취한다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_resting_heal_title_all].content
   limit: do 120 znaków
   EN: All Sinners take a seat to rest.
   PL: Wszyscy Grzesznicy przysiadają na krzesłach i odpoczywają.
600. [Tryby lochów i Kolei Refrakcji [ego_gift_info] — tekst] E.G.O 기프트 정보
   źródło: MirrorDungeonUI_2.json :: dataList[id=ego_gift_info].content
   limit: do 120 znaków
   EN: E.G.O Gift Info
   PL: Informacje o E.G.O Gift
601. [Tryby lochów i Kolei Refrakcji [mirrordungeon_shop_gift_entrance] — tekst] 기이하고 신비로운 것에 자꾸만 시선이 간다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_shop_gift_entrance].content
   limit: do 120 znaków
   EN: The bizarre and curious things draw your attention.
   PL: Wzrok wciąż ucieka ku temu, co dziwne i tajemnicze.
602. [Tryby lochów i Kolei Refrakcji [mirrordungeon_shop_gift_purchase] — tekst] 철컹거리며 무언가가 떨어지는 소리가 들린다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_shop_gift_purchase].content
   limit: do 120 znaków
   EN: You hear something drop with a clang.
   PL: Słychać, jak coś spada ze szczękiem.
603. [Tryby lochów i Kolei Refrakcji [mirrordungeon_reenter] — tekst] 더 살 게 있을까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_reenter].content
   limit: do 120 znaków
   EN: Anything else to buy?
   PL: Czy zostało jeszcze coś do kupienia?
604. [Tryby lochów i Kolei Refrakcji [mirrordungeon_shop_heal_one_who] — tekst] 안타깝게도 이 귀한 피로회복제는 하나 뿐이다.\n누가 마시는 게 좋을까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_shop_heal_one_who].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unfortunately, there's only one of this precious restorative drink.\nWho should drink it?
   PL: Niestety, ten cenny środek na zmęczenie jest tylko jeden.\nKto powinien go wypić?
605. [Tryby lochów i Kolei Refrakcji [mirrordungeon_shop_heal_one_answer] — tekst] 비싼 물건은 그 값을 하나보다.\n자양강장제를 맛본 수감자의 얼굴에는 피로는 커녕 광채가 어른거린다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_shop_heal_one_answer].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It looks like the item was well worth the price.\nAfter drinking the tonic, the Sinner is almost glowing with vigor.
   PL: Drogie rzeczy są warte swojej ceny.\nNa twarzy Grzesznika, który skosztował toniku, zamiast zmęczenia igra blask.
606. [Tryby lochów i Kolei Refrakcji [mirrordungeon_shop_heal_all_answer] — tekst] 수감자 수만큼 에너지 드링크를 뽑았다.\n달고 시큼한 것을 맛보며, 모두의 얼굴에 이제야 피로가 좀 풀리는 모습이다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_shop_heal_all_answer].content
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You bought energy drinks for every Sinner.\nTasting the sweet and sour liquid, fatigue seems to be leaving the Sinners' faces.
   PL: Kupiłem po napoju energetycznym dla każdego Grzesznika.\nSłodko-kwaśny smak sprawił, że z twarzy wszystkich wreszcie zaczyna schodzić zmęczenie.
607. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resting_heal_one_answer] — tekst] 잠시 누워 눈을 붙이도록 했다.\n휴식 시간이 끝날 무렵에 다시 보니 다행히 기운을 차린 듯한 모습이다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_resting_heal_one_answer].content
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: I had the Sinner take a light nap.\nThankfully, the Sinner seems to have recovered their strength when I looked at them by the end of the break.
   PL: Kazałem się na chwilę położyć i zdrzemnąć.\nGdy zajrzałem pod koniec przerwy, na szczęście widać było, że siły wróciły.
608. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resting_heal_all_answer] — tekst] 모두 앉으려니 조금 비좁기는 했지만,\n모처럼 단비 같은 휴식이었다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_resting_heal_all_answer].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It was a bit cramped for everyone to sit,\nBut the rest was blissful to have nonetheless.
   PL: Siadając wszyscy naraz, trochę się gnietliśmy,\nale był to odpoczynek jak deszcz po suszy.
609. [Tryby lochów i Kolei Refrakcji [mirrordungeon_shop_heal_one_after] — tekst] 모두 앉으려니 조금 비좁기는 했지만,\n모처럼 단비 같은 휴식이었다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_shop_heal_one_after].content
   (powtórzenie elementu 608 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
610. [Tryby lochów i Kolei Refrakcji [mirrordungeon_shop_heal_one_who_right] — tekst] 피곤해 보이는 수감자를 선택한다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_shop_heal_one_who_right].content
   limit: do 120 znaków
   EN: Choose the Sinner that looks tired.
   PL: Wybierz Grzesznika, który wygląda na zmęczonego.
611. [Tryby lochów i Kolei Refrakcji [mirrordungeon_shop_upgrade_start_left] — tekst] 이 자판기 안에는 무한한 가능성이라는 개념이 실재하는 것일까.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_shop_upgrade_start_left].content
   limit: do 120 znaków
   EN: Could infinite possibilities really reside within this dispenser?
   PL: Czyżby w tym automacie naprawdę istniała nieskończoność możliwości?
612. [Tryby lochów i Kolei Refrakcji [dungeon_encounter_guide_mirror_shop] — tekst] 상점
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_encounter_guide_mirror_shop].content
   limit: do 120 znaków
   EN: Shop
   PL: Sklep
613. [Tryby lochów i Kolei Refrakcji [dungeon_encounter_guide_mirror_select_event] — tekst] 쉼터
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_encounter_guide_mirror_select_event].content
   limit: do 120 znaków
   EN: Rest Stop
   PL: Schronienie
614. [Tryby lochów i Kolei Refrakcji [dungeon_explore_floor] — tekst] {0}층 탐사 중
   źródło: MirrorDungeonUI_2.json :: dataList[id=dungeon_explore_floor].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Exploring Floor {0}
   PL: Eksploracja piętra {0}
615. [Tryby lochów i Kolei Refrakcji [lack_of_point_for_shop] — tekst] 코스트 부족
   źródło: MirrorDungeonUI_2.json :: dataList[id=lack_of_point_for_shop].content
   limit: do 120 znaków
   EN: Not Enough Cost
   PL: Za mało Cost
616. [Tryby lochów i Kolei Refrakcji [mirrordungeon_select_less_character_at_start] — tekst] 선택가능한 수감자 수보다 적게 편성되었습니다.\n이대로 진행하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_select_less_character_at_start].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You've deployed fewer Sinners than your max for the team.\nAre you sure you want to proceed?
   PL: W składzie jest mniej Grzeszników, niż można wybrać.\nKontynuować?
617. [Tryby lochów i Kolei Refrakcji [list_of_applied_effects_is_empty] — tekst] 현재 적용된 효과가 없습니다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=list_of_applied_effects_is_empty].content
   limit: do 120 znaków
   EN: No effects active.
   PL: Brak aktywnych efektów.
618. [Tryby lochów i Kolei Refrakcji [give_up_rewards] — tekst] 수령 포기
   źródło: MirrorDungeonUI_2.json :: dataList[id=give_up_rewards].content
   limit: do 120 znaków
   EN: Give Up Rewards
   PL: Zrezygnuj z nagród
619. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_rewards_back_to_lobby_button] — tekst] 유리창으로 이동
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_rewards_back_to_lobby_button].content
   limit: do 120 znaków
   EN: To Window
   PL: Przejdź do Okna
620. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_rewards_back_to_lobby_desc] — tekst] 유리창으로 이동하시겠습니까?\n탐사 종료 보상 창은 이후 거울 던전에 다시 입장할 때 재등장합니다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_rewards_back_to_lobby_desc].content
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Would you like to move to the Window?\nThe expedition rewards popup will reappear when you return to the Mirror Dungeons menu.
   PL: Przejść do Okna?\nOkno nagród za eksplorację pojawi się ponownie przy kolejnym wejściu do Lochu Lustra.
621. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_rewards_back_to_lobby_button_lobby] — tekst] 목록으로 이동
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_rewards_back_to_lobby_button_lobby].content
   limit: do 120 znaków
   EN: To List
   PL: Przejdź do listy
622. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resting_heal_one_who] — tekst] 자리가 그다지 넓진 않다.\n누구를 쉬게 하는 게 좋을까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_resting_heal_one_who].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The space isn't all that wide.\nWho should take the rest?
   PL: Nie ma tu zbyt wiele miejsca.\nKomu dać odpocząć?
623. [Tryby lochów i Kolei Refrakcji [mirrordungeon_resting_heal_one_who_right] — tekst] 피곤해 보이는 수감자를 선택한다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_resting_heal_one_who_right].content
   (powtórzenie elementu 610 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
624. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_change_formation_release_character] — tekst] 선택 항목 일괄 취소
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_change_formation_release_character].content
   limit: do 120 znaków
   EN: Cancel All Selected
   PL: Anuluj wszystkie wybory
625. [Tryby lochów i Kolei Refrakcji [mirrordungeon_exit_shop] — tekst] 상점에서 나가시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_exit_shop].content
   limit: do 120 znaków
   EN: Leave the shop?
   PL: Wyjść ze sklepu?
626. [Tryby lochów i Kolei Refrakcji [mirrordungeon_exit_resting] — tekst] 쉼터에서 나가시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_exit_resting].content
   limit: do 120 znaków
   EN: Leave the rest stop?
   PL: Wyjść ze schronienia?
627. [Tryby lochów i Kolei Refrakcji [mirrordungeon_change_formation_confirm_less_participants] — tekst] 선택 횟수가 남았습니다.\n이대로 편성하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_change_formation_confirm_less_participants].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You have selections remaining.\nAre you sure you want to finish the setup?
   PL: Zostały jeszcze wybory.\nZatwierdzić taki skład?
628. [Tryby lochów i Kolei Refrakcji [mirrordungeon_change_formation_confirm_exact_participants] — tekst] 코스트를 사용하여 선택한 인격과 E.G.O를 편성하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_change_formation_confirm_exact_participants].content
   limit: do 120 znaków
   EN: Spend the Cost to deploy the selected Identities and E.G.O?
   PL: Wydać Cost, by dodać wybrane Tożsamości i E.G.O do składu?
629. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_clear_battle_reward_label] — tekst] 클리어 보상
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_clear_battle_reward_label].content
   limit: do 120 znaków
   EN: Clear Rewards
   PL: Nagrody za ukończenie
630. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_start_change_formation_but_button] — tekst] 구매
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_start_change_formation_but_button].content
   limit: do 120 znaków
   EN: Buy
   PL: Kup
631. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_give_up_ego_gift] — tekst] 선택하지 않음
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_give_up_ego_gift].content
   limit: do 120 znaków
   EN: Refuse Gift
   PL: Nie wybieraj
632. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_give_up_ego_gift_ask] — tekst] E.G.O 기프트를 선택하지 않고 진행하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_give_up_ego_gift_ask].content
   limit: do 120 znaków
   EN: Continue without choosing an E.G.O Gift?
   PL: Kontynuować bez wybierania E.G.O Gift?
633. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_challenge_mode_description] — tekst] 도전 모드를 활성화할 경우, 무작위 편성이 진행됩니다.\n조합된 편성은 해당 편성으로 보상을 수령하기 전까지 변경되지 않습니다.\n도전 모드 상태로 클리어 시, 보상이 증가합니다.
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_challenge_mode_description].content
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: While Challenge Mode is active, the team will be set up randomly.\nThe setup will not change until you have claimed rewards for an expedition with the team.\nYou can receive more rewards in Challenge Mode clears.
   PL: Po włączeniu trybu wyzwania skład jest losowany.\nWylosowany skład nie zmieni się, dopóki nie odbierzesz z nim nagród.\nUkończenie w trybie wyzwania zwiększa nagrody.
634. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_challenge_mode_ask] — tekst] 도전 모드를 활성화하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_challenge_mode_ask].content
   limit: do 120 znaków
   EN: Activate Challenge Mode?
   PL: Włączyć tryb wyzwania?
635. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_challenge_mode] — tekst] 도전 모드
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_challenge_mode].content
   limit: do 120 znaków
   EN: Challenge Mode
   PL: Tryb wyzwania
636. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_hard_require_condition_title] — tekst] 권장 조건
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_hard_require_condition_title].content
   limit: do 120 znaków
   EN: Recommendations
   PL: Zalecane warunki
637. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_hard_require_condition_level] — tekst] - 인격 레벨 45
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_hard_require_condition_level].content
   limit: do 120 znaków
   EN: - Identity Levels 45
   PL: - Poziom Tożsamości 45
638. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_hard_require_condition_ego_gacksung] — tekst] - E.G.O 환상 해석 3 단계
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_hard_require_condition_ego_gacksung].content
   limit: do 120 znaków
   EN: - E.G.O Threadspin Tier 3
   PL: - Interpretacja Anomalii E.G.O 3. stopnia
639. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_hard_require_condition_personality_gacksung] — tekst] - 인격 동기화 3 단계
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_hard_require_condition_personality_gacksung].content
   limit: do 120 znaków
   EN: - Identity Uptie Tier 3
   PL: - Synchronizacja Tożsamości 3. stopnia
640. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_hard_require_condition_start_buf] — tekst] - 시작 버프 전체 활성화
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_hard_require_condition_start_buf].content
   limit: do 120 znaków
   EN: - All Starter Buffs Active
   PL: - Wszystkie wzmocnienia startowe aktywne
641. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_using_hard_using_chance_desc] — tekst] 남은 <color=#a16a3b>주간 추가 보상</color>과 <color=#ff0000>어려움 난이도 보상</color>을 전부 소모하여 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_using_hard_using_chance_desc].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#a16a3b>, </color>, <color=#ff0000>
   EN: Consume all of your remaining <color=#a16a3b>Weekly Bonuses</color> and <color=#ff0000>Hard Difficulty Reward count</color> to claim the rewards?
   PL: Zużyć wszystkie pozostałe <color=#a16a3b>Premie tygodniowe</color> i <color=#ff0000>nagrody poziomu Hard</color>, by odebrać nagrody?
642. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_using_hard_not_using_chance_desc] — tekst] 사용 가능한 <color=#a16a3b>주간 추가 보상</color>이 있습니다.\n\n<color=#ff0000>어려움 난이도 보상</color>만 소모하여 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_using_hard_not_using_chance_desc].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <color=#a16a3b>, </color>, <color=#ff0000>, \n
   EN: You have remaining <color=#a16a3b>Weekly Bonuses</color>.\n\nConsume only the <color=#ff0000>Hard Difficulty Reward counts</color> to unlock the rewards?
   PL: Są dostępne <color=#a16a3b>Premie tygodniowe</color>.\n\nZużyć tylko <color=#ff0000>nagrody poziomu Hard</color> i odebrać nagrody?
643. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_using_hard_no_chance_desc] — tekst] <color=#ff0000>어려움 난이도 보상</color>을 소모하여 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_using_hard_no_chance_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>
   EN: Spend <color=#ff0000>Hard Difficulty Rewards count</color> to unlock the rewards?
   PL: Zużyć <color=#ff0000>nagrody poziomu Hard</color> i odebrać nagrody?
644. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_not_using_hard_chance_using_chance_desc] — tekst] 사용 가능한 <color=#ff0000>어려움 난이도 보상</color>이 있습니다.\n\n<color=#a16a3b>주간 추가 보상</color>만 소모하여 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_not_using_hard_chance_using_chance_desc].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, <color=#a16a3b>, \n
   EN: You have remaining <color=#ff0000>Hard Difficulty Reward counts</color>.\n\nConsume only the <color=#a16a3b>Weekly Bonuses</color> to unlock the rewards?
   PL: Są dostępne <color=#ff0000>nagrody poziomu Hard</color>.\n\nZużyć tylko <color=#a16a3b>Premie tygodniowe</color> i odebrać nagrody?
645. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_not_using_hard_chance_not_using_chance_desc] — tekst] 사용 가능한 <color=#a16a3b>주간 추가 보상</color>과 <color=#ff0000>어려움 난이도 보상</color>이 있습니다.\n\n이를 소모하지 않고 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_not_using_hard_chance_not_using_chance_desc].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: <color=#a16a3b>, </color>, <color=#ff0000>, \n
   EN: You have remaining <color=#a16a3b>Weekly Bonuses</color> and <color=#ff0000>Hard Difficulty Reward counts</color>.\n\nUnlock the rewards without spending them?
   PL: Są dostępne <color=#a16a3b>Premie tygodniowe</color> i <color=#ff0000>nagrody poziomu Hard</color>.\n\nOdebrać nagrody bez ich zużywania?
646. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_not_using_hard_chance_no_chance_desc] — tekst] 사용 가능한 <color=#ff0000>어려움 난이도 보상</color>이 있습니다.\n\n이를 소모하지 않고 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_not_using_hard_chance_no_chance_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: You have remaining <color=#ff0000>Hard Difficulty Reward counts</color>.\n\nUnlock the rewards without spending them?
   PL: Są dostępne <color=#ff0000>nagrody poziomu Hard</color>.\n\nOdebrać nagrody bez ich zużywania?
647. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_no_hard_chance_using_chance_desc] — tekst] <color=#a16a3b>주간 추가 보상</color>을 소모하여 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_no_hard_chance_using_chance_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#a16a3b>, </color>
   EN: Spend <color=#a16a3b>Weekly Bonuses</color> to unlock the rewards?
   PL: Zużyć <color=#a16a3b>Premie tygodniowe</color> i odebrać nagrody?
648. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_no_hard_chance_not_using_chance_desc] — tekst] 사용 가능한 <color=#a16a3b>주간 추가 보상</color>이 있습니다.\n\n이를 소모하지 않고 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_no_hard_chance_not_using_chance_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#a16a3b>, </color>, \n
   EN: You have remaining <color=#a16a3b>Weekly Bonuses</color>.\n\nUnlock the rewards without spending them?
   PL: Są dostępne <color=#a16a3b>Premie tygodniowe</color>.\n\nOdebrać nagrody bez ich zużywania?
649. [Tryby lochów i Kolei Refrakcji [mirrordungeon_acquire_rewards_no_hard_chance_no_chance_desc] — tekst] 보상을 수령하시겠습니까?
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_acquire_rewards_no_hard_chance_no_chance_desc].content
   (powtórzenie elementu 559 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
650. [Tryby lochów i Kolei Refrakcji [mirrordungeon_hard_no_reward_desc] — tekst] <color=#ff0000>해당 콘텐츠 보상을 이미 획득하여, 보상을 획득할 수 없습니다.</color>
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirrordungeon_hard_no_reward_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>
   EN: <color=#ff0000>The rewards for this content has already been claimed.</color>
   PL: <color=#ff0000>Nagrody za tę treść już odebrano, więc nie można ich otrzymać.</color>
651. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_1] — tekst] 여정의 시작
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_1].content
   limit: do 120 znaków
   EN: A Journey's Start
   PL: Początek wyprawy
652. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_2] — tekst] 기회 잡기
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_2].content
   limit: do 120 znaków
   EN: Seize the Opportunity
   PL: Łap okazję
653. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_3] — tekst] 유비무환
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_3].content
   limit: do 120 znaków
   EN: Just in Case
   PL: Przezorny zawsze ubezpieczony
654. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_4] — tekst] 노력의 산물
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_4].content
   limit: do 120 znaków
   EN: Fruits of Labor
   PL: Owoc trudu
655. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_5] — tekst] 값진 결실
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_5].content
   limit: do 120 znaków
   EN: Worthy Prize
   PL: Cenny plon
656. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_6] — tekst] 새로운 발견
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_6].content
   limit: do 120 znaków
   EN: New Discovery
   PL: Nowe odkrycie
657. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_7] — tekst] 전리품
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_7].content
   limit: do 120 znaków
   EN: The Spoils of War
   PL: Łupy wojenne
658. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_8] — tekst] 다다익선
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_8].content
   limit: do 120 znaków
   EN: More the Better
   PL: Im więcej, tym lepiej
659. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_9] — tekst] 다져진 신뢰
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_9].content
   limit: do 120 znaków
   EN: Established Trust
   PL: Ugruntowane zaufanie
660. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_10] — tekst] 절차탁마
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_10].content
   limit: do 120 znaków
   EN: Perseverance
   PL: Szlifowanie bez wytchnienia
661. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_11] — tekst] 이름값
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_11].content
   limit: do 120 znaków
   EN: Namesake
   PL: Renoma zobowiązuje
662. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_12] — tekst] 명성과 위업
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_12].content
   limit: do 120 znaków
   EN: Fame and Feats
   PL: Sława i czyny
663. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_13] — tekst] 권리
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_13].content
   limit: do 120 znaków
   EN: Rights
   PL: Prawa
664. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_14] — tekst] 금의환향
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_14].content
   limit: do 120 znaków
   EN: Triumphant Return
   PL: Triumfalny powrót
665. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_15] — tekst] 목표
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_15].content
   limit: do 120 znaków
   EN: Goals
   PL: Cel
666. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_16] — tekst] 준비성
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_16].content
   limit: do 120 znaków
   EN: Readiness
   PL: Przygotowanie
667. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_17] — tekst] 나아갈 투지
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_17].content
   (powtórzenie elementu 565 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
668. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_buffs_title_18] — tekst] 체력 단련
   źródło: MirrorDungeonUI_2.json :: dataList[id=mirror_dungeon_3_buffs_title_18].content
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_101] — tekst] 3등급 기프트 등장
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_101].content
   limit: do 120 znaków
   EN: Tier 3 Gift Appearance
   PL: Pojawiają się E.G.O Gift rangi 3
670. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1011] — tekst] 화상 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1011].content
   limit: do 120 znaków
   EN: Higher Tier Burn Gifts appear
   PL: Wyższa ranga E.G.O Gift (Oparzenie)
671. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1012] — tekst] 출혈 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1012].content
   limit: do 120 znaków
   EN: Higher Tier Bleed Gifts appear
   PL: Wyższa ranga E.G.O Gift (Krwawienie)
672. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1013] — tekst] 진동 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1013].content
   limit: do 120 znaków
   EN: Higher Tier Tremor Gifts appear
   PL: Wyższa ranga E.G.O Gift (Drżenie)
673. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1014] — tekst] 파열 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1014].content
   limit: do 120 znaków
   EN: Higher Tier Rupture Gifts appear
   PL: Wyższa ranga E.G.O Gift (Rozerwanie)
674. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1015] — tekst] 침잠 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1015].content
   limit: do 120 znaków
   EN: Higher Tier Sinking Gifts appear
   PL: Wyższa ranga E.G.O Gift (Zatonięcie)
675. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1016] — tekst] 호흡 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1016].content
   limit: do 120 znaków
   EN: Higher Tier Poise Gifts appear
   PL: Wyższa ranga E.G.O Gift (Oddech)
676. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1017] — tekst] 충전 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1017].content
   limit: do 120 znaków
   EN: Higher Tier Charge Gifts appear
   PL: Wyższa ranga E.G.O Gift (Ładunek)
677. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1018] — tekst] 무작위 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1018].content
   limit: do 120 znaków
   EN: Higher Tier Random Gifts appear
   PL: Wyższa ranga losowych E.G.O Gift
678. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_102] — tekst] 4등급 이상 기프트 등장 및 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_102].content
   limit: do 120 znaków
   EN: Tier 4+ Gifts appear & Higher Tier Gifts appear
   PL: Pojawiają się E.G.O Gift rangi 4+ i rośnie ranga E.G.O Gift
679. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1021] — tekst] 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1021].content
   limit: do 120 znaków
   EN: Higher Tier Gifts appear
   PL: Wyższa ranga E.G.O Gift
680. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1022] — tekst] 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1022].content
   (powtórzenie elementu 679 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1023] — tekst] 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1023].content
   (powtórzenie elementu 679 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_103] — tekst] 등장하는 기프트 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_103].content
   limit: do 120 znaków
   EN: Selectable E.G.O Gift +1
   PL: Liczba E.G.O Gift do wyboru +1
683. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1031] — tekst] 등장하는 기프트 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1031].content
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_104] — tekst] 등장하는 기프트 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_104].content
   (powtórzenie elementu 682 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1041] — tekst] 등장하는 화상 기프트 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1041].content
   limit: do 120 znaków
   EN: Selectable Burn E.G.O Gift +1
   PL: Liczba E.G.O Gift (Oparzenie) do wyboru +1
686. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1042] — tekst] 등장하는 출혈 기프트 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1042].content
   limit: do 120 znaków
   EN: Selectable Bleed E.G.O Gift +1
   PL: Liczba E.G.O Gift (Krwawienie) do wyboru +1
687. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1043] — tekst] 등장하는 진동 기프트 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1043].content
   limit: do 120 znaków
   EN: Selectable Tremor E.G.O Gift +1
   PL: Liczba E.G.O Gift (Drżenie) do wyboru +1
688. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1044] — tekst] 등장하는 파열 기프트 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1044].content
   limit: do 120 znaków
   EN: Selectable Rupture E.G.O Gift +1
   PL: Liczba E.G.O Gift (Rozerwanie) do wyboru +1
689. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1045] — tekst] 등장하는 침잠 기프트 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1045].content
   limit: do 120 znaków
   EN: Selectable Sinking E.G.O Gift +1
   PL: Liczba E.G.O Gift (Zatonięcie) do wyboru +1
690. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1046] — tekst] 등장하는 호흡 기프트 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1046].content
   limit: do 120 znaków
   EN: Selectable Poise E.G.O Gift +1
   PL: Liczba E.G.O Gift (Oddech) do wyboru +1
691. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1047] — tekst] 등장하는 충전 기프트 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1047].content
   limit: do 120 znaków
   EN: Selectable Charge E.G.O Gift +1
   PL: Liczba E.G.O Gift (Ładunek) do wyboru +1
692. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1048] — tekst] 등장하는 무작위 기프트 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1048].content
   limit: do 120 znaków
   EN: Selectable Random E.G.O Gift +1
   PL: Liczba losowych E.G.O Gift do wyboru +1
693. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_105] — tekst] 시작 코스트 50 획득
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_105].content
   limit: do 120 znaków
   EN: Gain +50 Starting Cost
   PL: Zyskuje 50 startowego Cost
694. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1051] — tekst] 시작 코스트 +50
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1051].content
   limit: do 120 znaków
   EN: Starting Cost +50
   PL: Startowy Cost +50
695. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1052] — tekst] 시작 코스트 +50
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1052].content
   (powtórzenie elementu 694 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
696. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1053] — tekst] 시작 코스트 +50
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1053].content
   (powtórzenie elementu 694 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
697. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_106] — tekst] 기프트 3종 추가 등장
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_106].content
   limit: do 120 znaków
   EN: Introduce 3 new Gifts
   PL: Dodatkowe 3 E.G.O Gift w puli
698. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1061] — tekst] 화상 기프트 2종 추가 등장
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1061].content
   limit: do 120 znaków
   EN: Introduce 2 new Burn Gifts
   PL: Dodatkowe 2 E.G.O Gift (Oparzenie) w puli
699. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1062] — tekst] 출혈 기프트 2종 추가 등장
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1062].content
   limit: do 120 znaków
   EN: Introduce 2 new Bleed Gifts
   PL: Dodatkowe 2 E.G.O Gift (Krwawienie) w puli
700. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1063] — tekst] 진동 기프트 2종 추가 등장
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1063].content
   limit: do 120 znaków
   EN: Introduce 2 new Tremor Gifts
   PL: Dodatkowe 2 E.G.O Gift (Drżenie) w puli
701. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1064] — tekst] 파열 기프트 2종 추가 등장
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1064].content
   limit: do 120 znaków
   EN: Introduce 2 new Rupture Gifts
   PL: Dodatkowe 2 E.G.O Gift (Rozerwanie) w puli
702. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1065] — tekst] 침잠 기프트 2종 추가 등장
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1065].content
   limit: do 120 znaków
   EN: Introduce 2 new Sinking Gifts
   PL: Dodatkowe 2 E.G.O Gift (Zatonięcie) w puli
703. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1066] — tekst] 호흡 기프트 2종 추가 등장
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1066].content
   limit: do 120 znaków
   EN: Introduce 2 new Poise Gifts
   PL: Dodatkowe 2 E.G.O Gift (Oddech) w puli
704. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1067] — tekst] 충전 기프트 2종 추가 등장
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1067].content
   limit: do 120 znaków
   EN: Introduce 2 new Charge Gifts
   PL: Dodatkowe 2 E.G.O Gift (Ładunek) w puli
705. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_107] — tekst] 전투에서 획득하는 코스트 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_107].content
   limit: do 120 znaków
   EN: Gain more Cost from Combat Encounters
   PL: Więcej Cost z walk
706. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1071] — tekst] 일반 전투에서 획득하는 코스트 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1071].content
   limit: do 120 znaków
   EN: Gain more Cost from Regular Encounters
   PL: Więcej Cost ze zwykłych walk
707. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1072] — tekst] 집중 전투에서 획득하는 코스트 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1072].content
   limit: do 120 znaków
   EN: Gain more Cost from Focused Encounters
   PL: Więcej Cost ze skupionych walk
708. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1073] — tekst] 위험 전투에서 획득하는 코스트 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1073].content
   limit: do 120 znaków
   EN: Gain more Cost from Risky Encounters
   PL: Więcej Cost z ryzykownych walk
709. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1074] — tekst] 층 보스 전투에서 획득하는 코스트 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1074].content
   limit: do 120 znaków
   EN: Gain more Cost from Floor Boss Encounters
   PL: Więcej Cost z walk z bossem piętra
710. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_108] — tekst] 기프트 선택 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_108].content
   limit: do 120 znaków
   EN: Gift Choice +1
   PL: Liczba wyborów E.G.O Gift +1
711. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_109] — tekst] 새로고침 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_109].content
   limit: do 120 znaków
   EN: Cheaper Refresh Cost
   PL: Tańsze odświeżanie
712. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1091] — tekst] 새로고침 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1091].content
   (powtórzenie elementu 711 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1092] — tekst] 낮은 확률로 새로 고침 비용 소모 없음
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1092].content
   limit: do 120 znaków
   EN: Small chance for a free Refresh
   PL: Niewielka szansa na darmowe odświeżenie
714. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1093] — tekst] 스킬 교체 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1093].content
   limit: do 120 znaków
   EN: [Shops] Cheaper Skill Replacement Cost
   PL: Tańsza wymiana umiejętności
715. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1094] — tekst] 스킬 교체 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1094].content
   (powtórzenie elementu 714 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_110] — tekst] 강화 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_110].content
   limit: do 120 znaków
   EN: Cheaper Enhancement Cost
   PL: Tańsze wzmacnianie
717. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1101] — tekst] 낮은 확률로 강화 비용 소모 없음
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1101].content
   limit: do 120 znaków
   EN: Small chance for a free Enhance
   PL: Niewielka szansa na darmowe wzmocnienie
718. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1102] — tekst] 화상 기프트 강화 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1102].content
   limit: do 120 znaków
   EN: Cheaper Burn Gift Enhancement Cost
   PL: Tańsze wzmacnianie E.G.O Gift (Oparzenie)
719. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1103] — tekst] 출혈 기프트 강화 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1103].content
   limit: do 120 znaków
   EN: Cheaper Bleed Gift Enhancement Cost
   PL: Tańsze wzmacnianie E.G.O Gift (Krwawienie)
720. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1104] — tekst] 진동 기프트 강화 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1104].content
   limit: do 120 znaków
   EN: Cheaper Tremor Gift Enhancement Cost
   PL: Tańsze wzmacnianie E.G.O Gift (Drżenie)
721. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1105] — tekst] 파열 기프트 강화 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1105].content
   limit: do 120 znaków
   EN: Cheaper Rupture Gift Enhancement Cost
   PL: Tańsze wzmacnianie E.G.O Gift (Rozerwanie)
722. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1106] — tekst] 침잠 기프트 강화 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1106].content
   limit: do 120 znaków
   EN: Cheaper Sinking Gift Enhancement Cost
   PL: Tańsze wzmacnianie E.G.O Gift (Zatonięcie)
723. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1107] — tekst] 호흡 기프트 강화 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1107].content
   limit: do 120 znaków
   EN: Cheaper Poise Gift Enhancement Cost
   PL: Tańsze wzmacnianie E.G.O Gift (Oddech)
724. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1108] — tekst] 충전 기프트 강화 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1108].content
   limit: do 120 znaków
   EN: Cheaper Charge Gift Enhancement Cost
   PL: Tańsze wzmacnianie E.G.O Gift (Ładunek)
725. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_111] — tekst] 기프트 판매 비용 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_111].content
   limit: do 120 znaków
   EN: Gain more Cost from selling Gifts
   PL: Wyższa cena sprzedaży E.G.O Gift
726. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1111] — tekst] 기프트 판매 비용 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1111].content
   (powtórzenie elementu 725 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
727. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_112] — tekst] 기프트 구매 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_112].content
   limit: do 120 znaków
   EN: Cheaper Gift Purchase Cost
   PL: Tańszy zakup E.G.O Gift
728. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1121] — tekst] 화상 기프트 구매 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1121].content
   limit: do 120 znaków
   EN: Cheaper Burn Gift Purchase Cost
   PL: Tańszy zakup E.G.O Gift (Oparzenie)
729. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1122] — tekst] 출혈 기프트 구매 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1122].content
   limit: do 120 znaków
   EN: Cheaper Bleed Gift Purchase Cost
   PL: Tańszy zakup E.G.O Gift (Krwawienie)
730. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1123] — tekst] 진동 기프트 구매 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1123].content
   limit: do 120 znaków
   EN: Cheaper Tremor Gift Purchase Cost
   PL: Tańszy zakup E.G.O Gift (Drżenie)
731. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1124] — tekst] 파열 기프트 구매 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1124].content
   limit: do 120 znaków
   EN: Cheaper Rupture Gift Purchase Cost
   PL: Tańszy zakup E.G.O Gift (Rozerwanie)
732. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1125] — tekst] 침잠 기프트 구매 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1125].content
   limit: do 120 znaków
   EN: Cheaper Sinking Gift Purchase Cost
   PL: Tańszy zakup E.G.O Gift (Zatonięcie)
733. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1126] — tekst] 호흡 기프트 구매 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1126].content
   limit: do 120 znaków
   EN: Cheaper Poise Gift Purchase Cost
   PL: Tańszy zakup E.G.O Gift (Oddech)
734. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1127] — tekst] 충전 기프트 구매 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1127].content
   limit: do 120 znaków
   EN: Cheaper Charge Gift Purchase Cost
   PL: Tańszy zakup E.G.O Gift (Ładunek)
735. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1128] — tekst] 범용 기프트 구매 비용 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1128].content
   limit: do 120 znaków
   EN: Cheaper Keywordless Gift Purchase Cost
   PL: Tańszy zakup uniwersalnych E.G.O Gift
736. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_151] — tekst] E.G.O 기프트 선택 수 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_151].content
   limit: do 120 znaków
   EN: E.G.O Gift Selection +1
   PL: Liczba wyborów E.G.O Gift +1
737. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_152] — tekst] 시작 코스트 + 250
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_152].content
   limit: do 120 znaków
   EN: Starting Cost +250
   PL: Startowy Cost +250
738. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_153] — tekst] 시작 단계에서 선택한 항목의 4등급 무작위 E.G.O 기프트를 추가로 획득
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_153].content
   limit: do 120 znaków
   EN: After selecting a Starting E.G.O Gift, receive a random Tier 4 E.G.O Gift
   PL: Dodatkowy losowy E.G.O Gift rangi 4 z kategorii wybranej na starcie
739. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_121] — tekst] 모든 속성 E.G.O 자원 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_121].content
   limit: do 120 znaków
   EN: +1 E.G.O resource for all Affinities
   PL: +1 zasób E.G.O każdego typu
740. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1211] — tekst] 모든 속성 E.G.O 자원 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1211].content
   (powtórzenie elementu 739 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
741. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1212] — tekst] 속도 최댓값 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1212].content
   limit: do 120 znaków
   EN: Max Speed +1
   PL: Maks. szybkość +1
742. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1213] — tekst] 속도 최댓값 +1
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1213].content
   (powtórzenie elementu 741 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
743. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_122] — tekst] 가하는 피해량 3% 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_122].content
   limit: do 120 znaków
   EN: Deal +3% damage
   PL: Zadawane obrażenia +3%
744. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1221] — tekst] 가하는 피해량 3% 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1221].content
   (powtórzenie elementu 743 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
745. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1222] — tekst] 공격 레벨 1 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1222].content
   limit: do 120 znaków
   EN: Offense Level +1
   PL: Poziom ataku +1
746. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1223] — tekst] 공격 레벨 1 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1223].content
   (powtórzenie elementu 745 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
747. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1224] — tekst] 가하는 참격 피해량 4% 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1224].content
   limit: do 120 znaków
   EN: Deal +4% Slash Damage
   PL: Zadawane obrażenia od Cięcia +4%
748. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1225] — tekst] 가하는 관통 피해량 4% 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1225].content
   limit: do 120 znaków
   EN: Deal +4% Pierce Damage
   PL: Zadawane obrażenia od Przebicia +4%
749. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1226] — tekst] 가하는 타격 피해량 4% 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1226].content
   limit: do 120 znaków
   EN: Deal +4% Blunt Damage
   PL: Zadawane obrażenia od Uderzenia +4%
750. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_123] — tekst] 받는 피해량 3% 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_123].content
   limit: do 120 znaków
   EN: Take -3% damage
   PL: Otrzymywane obrażenia -3%
751. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1231] — tekst] 받는 피해량 3% 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1231].content
   (powtórzenie elementu 750 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1232] — tekst] 방어 레벨 1 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1232].content
   limit: do 120 znaków
   EN: Defense Level +1
   PL: Poziom obrony +1
753. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1233] — tekst] 방어 레벨 2 증가
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1233].content
   limit: do 120 znaków
   EN: Defense Level +2
   PL: Poziom obrony +2
754. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1234] — tekst] 참격 내성 0.1만큼 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1234].content
   limit: do 120 znaków
   EN: Slash Resistance -0.1
   PL: Odporność na Cięcie -0,1
755. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1235] — tekst] 관통 내성 0.1만큼 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1235].content
   limit: do 120 znaków
   EN: Pierce Resistance -0.1
   PL: Odporność na Przebicie -0,1
756. [Tryby lochów i Kolei Refrakcji [md3_buffs_summaryDesc_1236] — tekst] 타격 내성 0.1만큼 감소
   źródło: MirrorDungeonUI_2.json :: dataList[id=md3_buffs_summaryDesc_1236].content
   limit: do 120 znaków
   EN: Blunt Resistance -0.1
   PL: Odporność na Uderzenie -0,1

## Tryby lochów i Kolei Refrakcji: MirrorDungeonUI_3
- plik gry: `MirrorDungeonUI_3.json`

757. [Tryby lochów i Kolei Refrakcji [dungeon_shop_ego_gift_upgrade] — tekst] 기프트 강화
   źródło: MirrorDungeonUI_3.json :: dataList[id=dungeon_shop_ego_gift_upgrade].content
   limit: do 120 znaków
   EN: Enhance Gifts
   PL: Wzmocnij E.G.O Gift
758. [Tryby lochów i Kolei Refrakcji [dungeon_shop_ego_gift_composite] — tekst] 기프트 합성
   źródło: MirrorDungeonUI_3.json :: dataList[id=dungeon_shop_ego_gift_composite].content
   limit: do 120 znaków
   EN: Fuse Gifts
   PL: Fuzja E.G.O Gift
759. [Tryby lochów i Kolei Refrakcji [dungeon_shop_ego_gift_sell] — tekst] 기프트 판매
   źródło: MirrorDungeonUI_3.json :: dataList[id=dungeon_shop_ego_gift_sell].content
   limit: do 120 znaków
   EN: Sell Gifts
   PL: Sprzedaj E.G.O Gift
760. [Tryby lochów i Kolei Refrakcji [dungeon_shop_refresh] — tekst] 새로고침
   źródło: MirrorDungeonUI_3.json :: dataList[id=dungeon_shop_refresh].content
   limit: do 120 znaków
   EN: Refresh
   PL: Odśwież
761. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_selected_ego_gift] — tekst] 선택한 E.G.O 기프트
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_selected_ego_gift].content
   limit: do 120 znaków
   EN: Selected E.G.O Gift
   PL: Wybrany E.G.O Gift
762. [Tryby lochów i Kolei Refrakcji [ego_gift_upgrade_ui_title] — tekst] E.G.O 기프트 강화
   źródło: MirrorDungeonUI_3.json :: dataList[id=ego_gift_upgrade_ui_title].content
   limit: do 120 znaków
   EN: Enhance E.G.O Gift
   PL: Wzmacnianie E.G.O Gift
763. [Tryby lochów i Kolei Refrakcji [ego_gift_upgrade_confirm_format] — tekst] 코스트 <color=#F8C200>{0}</color>을(를) 소모하여 강화를 진행하시겠습니까?
   źródło: MirrorDungeonUI_3.json :: dataList[id=ego_gift_upgrade_confirm_format].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#F8C200>, </color>, {0}
   EN: Spend <color=#F8C200>{0}</color> Cost to Enhance the E.G.O Gift?
   PL: Zużyć <color=#F8C200>{0}</color> Cost na wzmocnienie?
764. [Tryby lochów i Kolei Refrakcji [ego_gift_upgrade_not_enough_cost_format] — tekst] 강화에 필요한 코스트가 <color=#990000>{0}</color>부족합니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=ego_gift_upgrade_not_enough_cost_format].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#990000>, </color>, {0}
   EN: You need <color=#990000>{0}</color> more Cost to Enhance this E.G.O Gift.
   PL: Do wzmocnienia brakuje <color=#990000>{0}</color> Cost.
765. [Tryby lochów i Kolei Refrakcji [ego_gift_combine_ui_title] — tekst] E.G.O 기프트 합성
   źródło: MirrorDungeonUI_3.json :: dataList[id=ego_gift_combine_ui_title].content
   limit: do 120 znaków
   EN: Fuse E.G.O Gift
   PL: Fuzja E.G.O Gift
766. [Tryby lochów i Kolei Refrakcji [combine] — tekst] 합성
   źródło: MirrorDungeonUI_3.json :: dataList[id=combine].content
   limit: do 120 znaków
   EN: Fuse
   PL: Połącz
767. [Tryby lochów i Kolei Refrakcji [selected_gift] — tekst] 선택한 기프트
   źródło: MirrorDungeonUI_3.json :: dataList[id=selected_gift].content
   limit: do 120 znaków
   EN: Selected E.G.O Gifts
   PL: Wybrane E.G.O Gift
768. [Tryby lochów i Kolei Refrakcji [expectation] — tekst] 예상
   źródło: MirrorDungeonUI_3.json :: dataList[id=expectation].content
   limit: do 120 znaków
   EN: Prediction
   PL: Przewidywany wynik
769. [Tryby lochów i Kolei Refrakcji [ego_gift_combine_ui_main_text] — tekst] 선택한 E.G.O 기프트를 조합하시겠습니까?
   źródło: MirrorDungeonUI_3.json :: dataList[id=ego_gift_combine_ui_main_text].content
   limit: do 120 znaków
   EN: Fuse the selected E.G.O Gifts?
   PL: Połączyć wybrane E.G.O Gift?
770. [Tryby lochów i Kolei Refrakcji [mirror_dungeon3_normal_reward_info] — tekst] 일반
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon3_normal_reward_info].content
   limit: do 120 znaków
   EN: Normal
   PL: Normal
771. [Tryby lochów i Kolei Refrakcji [mirror_dungeon3_hard_reward_info] — tekst] 어려움
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon3_hard_reward_info].content
   limit: do 120 znaków
   EN: Hard
   PL: Hard
772. [Tryby lochów i Kolei Refrakcji [mirror_dungeon3_current_explore] — tekst] 탐사 현황
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon3_current_explore].content
   limit: do 120 znaków
   EN: Exploring:
   PL: Stan eksploracji
773. [Tryby lochów i Kolei Refrakcji [mirror_dungeon3_entrance_button_formation] — tekst] 수감자
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon3_entrance_button_formation].content
   limit: do 120 znaków
   EN: Sinners
   PL: Grzesznicy
774. [Tryby lochów i Kolei Refrakcji [mirror_dungeon3_entrance_button_start_buff] — tekst] 시작 버프
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon3_entrance_button_start_buff].content
   limit: do 120 znaków
   EN: Starter Buffs
   PL: Wzmocnienia startowe
775. [Tryby lochów i Kolei Refrakcji [mirror_dungeon3_entrance_hard_hint_before_release] — tekst] 4장 클리어 시 개방
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon3_entrance_hard_hint_before_release].content
   limit: do 120 znaków
   EN: Clear Canto IV to Unlock
   PL: Odblokowanie: ukończ Rozdział 4
776. [Tryby lochów i Kolei Refrakcji [mirror_dungeon3_start_buff_summary_detail] — tekst] 요약/상세
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon3_start_buff_summary_detail].content
   limit: do 120 znaków
   EN: Summary/Details
   PL: Skrót/Szczegóły
777. [Tryby lochów i Kolei Refrakcji [mirror_dungeon3_start_buff_summary] — tekst] 요약
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon3_start_buff_summary].content
   limit: do 120 znaków
   EN: Summary
   PL: Skrót
778. [Tryby lochów i Kolei Refrakcji [mirror_dungeon3_start_buff_detail] — tekst] 상세
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon3_start_buff_detail].content
   limit: do 120 znaków
   EN: Details
   PL: Szczegóły
779. [Tryby lochów i Kolei Refrakcji [ego_gift_sell_ui_title] — tekst] E.G.O 기프트 판매
   źródło: MirrorDungeonUI_3.json :: dataList[id=ego_gift_sell_ui_title].content
   limit: do 120 znaków
   EN: Sell E.G.O Gift
   PL: Sprzedaż E.G.O Gift
780. [Tryby lochów i Kolei Refrakcji [sell] — tekst] 판매
   źródło: MirrorDungeonUI_3.json :: dataList[id=sell].content
   limit: do 120 znaków
   EN: Sell
   PL: Sprzedaj
781. [Tryby lochów i Kolei Refrakcji [guided_sell_ego_gift] — tekst] 판매할 E.G.O 기프트를 선택해주세요.
   źródło: MirrorDungeonUI_3.json :: dataList[id=guided_sell_ego_gift].content
   limit: do 120 znaków
   EN: Select the E.G.O Gift you would like to sell.
   PL: Wybierz E.G.O Gift na sprzedaż.
782. [Tryby lochów i Kolei Refrakcji [ego_gift_sell_confirm_format] — tekst] [{0}]을(를) 코스트 {1}에 판매하시겠습니까?
   źródło: MirrorDungeonUI_3.json :: dataList[id=ego_gift_sell_confirm_format].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Sell [{0}] for {1} Cost?
   PL: Sprzedać [{0}] za {1} Cost?
783. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_start_buff_name] — tekst] 시작 버프 - 별의 이정표
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_3_start_buff_name].content
   limit: do 120 znaków
   EN: Starter Buffs - Astral Milestones
   PL: Wzmocnienia startowe - Gwiezdne drogowskazy
784. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_3_purchase_start_buff] — tekst] 별새김
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_3_purchase_start_buff].content
   limit: do 120 znaków
   EN: Engrave Stars
   PL: Wyryj w gwiazdach
785. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_give_up_getting_ego_gift_with_enemy_buff] — tekst] E.G.O 기프트를 선택하지 않으면 무작위 층 버프가 선택됩니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_give_up_getting_ego_gift_with_enemy_buff].content
   limit: do 130 znaków
   EN: If you choose to continue without an E.G.O Gift, a random floor buff will be selected instead.
   PL: Jeśli nie wybierzesz E.G.O Gift, zostanie wybrane losowe wzmocnienie piętra.
786. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_shop_could_not_refresh] — tekst] 새로고침 불가
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_shop_could_not_refresh].content
   limit: do 120 znaków
   EN: Cannot Refresh
   PL: Nie można odświeżyć
787. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_shop_change_formation_count] — tekst] 편성 인원
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_shop_change_formation_count].content
   limit: do 120 znaków
   EN: Team Participants
   PL: Liczba w składzie
788. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_exploring] — tekst] ! 탐사 중 !
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_exploring].content
   limit: do 120 znaków
   EN: ! Exploring !
   PL: ! Trwa eksploracja !
789. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_progress_text_before] — tekst] 진입 전
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_progress_text_before].content
   limit: do 120 znaków
   EN: Before Entry
   PL: Przed wejściem
790. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_progress_text_3_normal] — tekst] 일반 난이도 {0} 층
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_progress_text_3_normal].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Normal Floor {0}
   PL: Poziom Normal, piętro {0}
791. [Tryby lochów i Kolei Refrakcji [normal_difficulty_simple] — tekst] 일반
   źródło: MirrorDungeonUI_3.json :: dataList[id=normal_difficulty_simple].content
   (powtórzenie elementu 770 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
792. [Tryby lochów i Kolei Refrakcji [hard_difficulty_simple] — tekst] 어려움
   źródło: MirrorDungeonUI_3.json :: dataList[id=hard_difficulty_simple].content
   (powtórzenie elementu 771 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
793. [Tryby lochów i Kolei Refrakcji [starchip_ui_difficulty_ratio_format] — tekst] ※ 난이도: {0} [x{1}]
   źródło: MirrorDungeonUI_3.json :: dataList[id=starchip_ui_difficulty_ratio_format].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: ※ Difficulty: {0} [x{1}]
   PL: ※ Poziom trudności: {0} [x{1}]
794. [Tryby lochów i Kolei Refrakcji [number_of_cleared_floors] — tekst] 클리어 층 수
   źródło: MirrorDungeonUI_3.json :: dataList[id=number_of_cleared_floors].content
   limit: do 120 znaków
   EN: Cleared Floors
   PL: Ukończone piętra
795. [Tryby lochów i Kolei Refrakcji [number_of_cleared_nodes] — tekst] 클리어 노드 수
   źródło: MirrorDungeonUI_3.json :: dataList[id=number_of_cleared_nodes].content
   limit: do 120 znaków
   EN: Cleared Nodes
   PL: Ukończone węzły
796. [Tryby lochów i Kolei Refrakcji [number_of_starlight_nodes] — tekst] 별빛 노드 수
   źródło: MirrorDungeonUI_3.json :: dataList[id=number_of_starlight_nodes].content
   limit: do 120 znaków
   EN: Starlight Nodes
   PL: Węzły Światła Gwiazd
797. [Tryby lochów i Kolei Refrakcji [number_of_battles] — tekst] 전투 횟수
   źródło: MirrorDungeonUI_3.json :: dataList[id=number_of_battles].content
   limit: do 120 znaków
   EN: Encounters
   PL: Liczba walk
798. [Tryby lochów i Kolei Refrakcji [number_of_acquired_ego_gift] — tekst] 획득한 E.G.O 기프트 수
   źródło: MirrorDungeonUI_3.json :: dataList[id=number_of_acquired_ego_gift].content
   limit: do 120 znaków
   EN: Acquired E.G.O Gifts
   PL: Zdobyte E.G.O Gift
799. [Tryby lochów i Kolei Refrakcji [choose_starting_ego_gift] — tekst] 시작 E.G.O 기프트 선택
   źródło: MirrorDungeonUI_3.json :: dataList[id=choose_starting_ego_gift].content
   limit: do 120 znaków
   EN: Starting E.G.O Gift Choice
   PL: Wybór startowego E.G.O Gift
800. [Tryby lochów i Kolei Refrakcji [rest_gauge] — tekst] 휴식 보너스
   źródło: MirrorDungeonUI_3.json :: dataList[id=rest_gauge].content
   limit: do 120 znaków
   EN: Rest Bonus
   PL: Premia za odpoczynek
801. [Tryby lochów i Kolei Refrakcji [starlight_reward] — tekst] 별빛 보상
   źródło: MirrorDungeonUI_3.json :: dataList[id=starlight_reward].content
   limit: do 120 znaków
   EN: Starlight
   PL: Nagroda: Światło Gwiazd
802. [Tryby lochów i Kolei Refrakcji [battlepass_progress_reward] — tekst] 패스 경험치 보상
   źródło: MirrorDungeonUI_3.json :: dataList[id=battlepass_progress_reward].content
   limit: do 120 znaków
   EN: Pass XP Reward
   PL: Nagroda: EXP przepustki
803. [Tryby lochów i Kolei Refrakcji [side_title_unable_ego_gift_upgrade] — tekst] 강화 불가
   źródło: MirrorDungeonUI_3.json :: dataList[id=side_title_unable_ego_gift_upgrade].content
   limit: do 120 znaków
   EN: Cannot Enhance
   PL: Nie można wzmocnić
804. [Tryby lochów i Kolei Refrakcji [side_content_not_have_any_ego_gift] — tekst] 보유 중인 E.G.O 기프트가 없습니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=side_content_not_have_any_ego_gift].content
   limit: do 120 znaków
   EN: No E.G.O Gifts owned.
   PL: Brak posiadanych E.G.O Gift.
805. [Tryby lochów i Kolei Refrakcji [side_content_ego_gift_is_not_upgradeable] — tekst] 강화할 수 없는 E.G.O 기프트입니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=side_content_ego_gift_is_not_upgradeable].content
   limit: do 120 znaków
   EN: This E.G.O Gift cannot be Enhanced.
   PL: Tego E.G.O Gift nie można wzmocnić.
806. [Tryby lochów i Kolei Refrakcji [side_content_ego_gift_is_maximum_upgraded] — tekst] 최대로 강화된 E.G.O 기프트입니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=side_content_ego_gift_is_maximum_upgraded].content
   limit: do 120 znaków
   EN: This E.G.O Gift is already fully Enhanced.
   PL: Ten E.G.O Gift jest już w pełni wzmocniony.
807. [Tryby lochów i Kolei Refrakcji [side_title_unable_ego_gift_combine] — tekst] 합성 불가
   źródło: MirrorDungeonUI_3.json :: dataList[id=side_title_unable_ego_gift_combine].content
   limit: do 120 znaków
   EN: Cannot Fuse
   PL: Nie można połączyć
808. [Tryby lochów i Kolei Refrakcji [side_content_need_more_ego_gift] — tekst] 최소 2개 이상의 E.G.O 기프트가 필요합니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=side_content_need_more_ego_gift].content
   limit: do 120 znaków
   EN: You need to own at least 2 E.G.O Gifts.
   PL: Potrzeba co najmniej 2 E.G.O Gift.
809. [Tryby lochów i Kolei Refrakcji [side_content_need_lower_tier_ego_gift] — tekst] 3등급 이하의 E.G.O 기프트만 선택할 수 있습니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=side_content_need_lower_tier_ego_gift].content
   limit: do 120 znaków
   EN: You can select only Tier 3 or lower E.G.O Gifts.
   PL: Można wybrać tylko E.G.O Gift rangi 3 lub niższej.
810. [Tryby lochów i Kolei Refrakcji [side_title_unable_ego_gift_sell] — tekst] 판매 불가
   źródło: MirrorDungeonUI_3.json :: dataList[id=side_title_unable_ego_gift_sell].content
   limit: do 120 znaków
   EN: Cannot Sell
   PL: Nie można sprzedać
811. [Tryby lochów i Kolei Refrakcji [side_content_ego_gift_is_not_for_sale] — tekst] 판매할 수 없는 E.G.O 기프트입니다
   źródło: MirrorDungeonUI_3.json :: dataList[id=side_content_ego_gift_is_not_for_sale].content
   limit: do 120 znaków
   EN: You cannot sell this E.G.O Gift.
   PL: Tego E.G.O Gift nie można sprzedać.
812. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_already_participated] — tekst] 참여 중
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_already_participated].content
   limit: do 120 znaków
   EN: Participating
   PL: Uczestniczy
813. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_acquire_ego_gift_desc] — tekst] 획득 E.G.O 기프트
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_acquire_ego_gift_desc].content
   limit: do 120 znaków
   EN: Acquire E.G.O Gift
   PL: Zdobywany E.G.O Gift
814. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_acquire_enemy_buff] — tekst] 추가되는 고난
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_acquire_enemy_buff].content
   limit: do 120 znaków
   EN: Mounting Trials
   PL: Kolejne Trudy
815. [Tryby lochów i Kolei Refrakcji [mirror_dungeon3_entrance_hard_hint_after_release] — tekst] <개방 조건>\n4-54 클리어\n호수의 거울 일반 난이도 클리어
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon3_entrance_hard_hint_after_release].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <Unlock Conditions>\nClear 4-54\nClear Mirror of the Lake Normal Difficulty
   PL: <Warunki odblokowania>\nUkończ 4-54\nUkończ Lustro Jeziora na poziomie Normal
816. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_reload_select_ego_gift_category] — tekst] 새로고침 (1회)
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_reload_select_ego_gift_category].content
   limit: do 120 znaków
   EN: Refresh (Once)
   PL: Odśwież (1 raz)
817. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_select_chip_effect] — tekst] 별의 소원
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_select_chip_effect].content
   limit: do 120 znaków
   EN: Wish of Stars
   PL: Życzenie gwiazd
818. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_select_chip_effect_desc_selected] — tekst] 별빛 {0}을 소모하여 이번 거울 던전 탐사 과정에서 선택한 효과를 적용합니다.\n선택을 해제하거나 별빛을 모두 소모하기 전까지는 선택한 효과가 시작 시 자동으로 적용됩니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_select_chip_effect_desc_selected].content
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Spend {0} Starlight to activate the selected effect for this Mirror Dungeon run.\nUnless you deactivate the effect, or unless you deplete your Starlight, the selected effect will be automatically applied upon starting a new Mirror Dungeon run.
   PL: Zużyj {0} Światła Gwiazd, by w tej wyprawie do Lochu Lustra działał wybrany efekt.\nDopóki nie anulujesz wyboru ani nie wyczerpiesz Światła Gwiazd, efekt będzie włączany automatycznie na starcie.
819. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_select_chip_effect_desc_not_selected] — tekst] 보유한 별빛을 소모하여 이번 거울 던전 탐사 과정에서 특별한 효과를 적용할 수 있습니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_select_chip_effect_desc_not_selected].content
   limit: do 120 znaków
   EN: Spend Starlight to activate special effects for this Mirror Dungeon run.
   PL: Za posiadane Światło Gwiazd można włączyć specjalne efekty na tę wyprawę do Lochu Lustra.
820. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_atart_buff_activation] — tekst] 활성화
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_atart_buff_activation].content
   limit: do 120 znaków
   EN: Activate
   PL: Aktywuj
821. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_atart_buff_diactivation] — tekst] 비활성화
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_atart_buff_diactivation].content
   limit: do 120 znaków
   EN: Deactivate
   PL: Dezaktywuj
822. [Tryby lochów i Kolei Refrakcji [mirrordungeon_unable_to_change_activation_buffs_when_running_dungeon] — tekst] 거울 던전 진행 중에는 시작 버프 활성화 여부를 변경할 수 없습니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirrordungeon_unable_to_change_activation_buffs_when_running_dungeon].content
   limit: do 130 znaków
   EN: You cannot activate or deactivate your Starter Buffs while a Mirror Dungeon run is in progress.
   PL: Podczas wyprawy do Lochu Lustra nie można zmieniać aktywacji wzmocnień startowych.
823. [Tryby lochów i Kolei Refrakcji [mirrordungeon_edit_start_buff_activation] — tekst] 빠른 편집
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirrordungeon_edit_start_buff_activation].content
   limit: do 120 znaków
   EN: Quick Edit
   PL: Szybka edycja
824. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_progress_text_3_hard] — tekst] 어려움 난이도 {0} 층
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_progress_text_3_hard].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Hard Floor {0}
   PL: Poziom Hard, piętro {0}
825. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_unable_to_modify_activation_of_start_buff_during_running] — tekst] 거울 던전 진행 중에는 시작 버프 활성화 여부를 변경할 수 없습니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungeon_unable_to_modify_activation_of_start_buff_during_running].content
   (powtórzenie elementu 822 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
826. [Tryby lochów i Kolei Refrakcji [add_enemy_level] — tekst] 적 레벨 증가
   źródło: MirrorDungeonUI_3.json :: dataList[id=add_enemy_level].content
   limit: do 120 znaków
   EN: Enemy Level Up
   PL: Wyższy poziom wrogów
827. [Tryby lochów i Kolei Refrakcji [mirrordungeon_unable_to_change_activation_buffs_when_parent_buff_off] — tekst] 주요 버프가 비활성화된 상태에서는 보조 버프를 활성화할 수 없습니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirrordungeon_unable_to_change_activation_buffs_when_parent_buff_off].content
   limit: do 120 znaków
   EN: You cannot activate the Secondary Buffs while the Primary Buffs are deactivated.
   PL: Przy wyłączonym wzmocnieniu głównym nie można włączyć pomocniczego.
828. [Tryby lochów i Kolei Refrakcji [mirrordungeon_purchase_buffs_when_parent_buff_off] — tekst] 주요 버프가 비활성화된 상태에서는 보조 버프를 별새김할 수 없습니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirrordungeon_purchase_buffs_when_parent_buff_off].content
   limit: do 120 znaków
   EN: You cannot Engrave Stars on Secondary Buffs while the Primary Buffs are deactivated.
   PL: Przy wyłączonym wzmocnieniu głównym nie można wyryć w gwiazdach pomocniczego.
829. [Tryby lochów i Kolei Refrakcji [side_content_already_owned_tier_ego_gift] — tekst] 현재 쉼터에서 더이상 해당 등급의 E.G.O 기프트를 합성으로 얻을 수 없습니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=side_content_already_owned_tier_ego_gift].content
   limit: do 120 znaków
   EN: You can no longer obtain that Tier of E.G.O Gifts via 'Fuse Gift' from the Rest Stops.
   PL: W tym schronieniu nie można już uzyskać przez fuzję E.G.O Gift tej rangi.
830. [Tryby lochów i Kolei Refrakcji [mirror_dungoen_ego_gift_history_view_desc] — tekst] 설명 보기
   źródło: MirrorDungeonUI_3.json :: dataList[id=mirror_dungoen_ego_gift_history_view_desc].content
   limit: do 120 znaków
   EN: View Desc.
   PL: Pokaż opis
831. [Tryby lochów i Kolei Refrakcji [side_content_ego_gift_is_unable_combine] — tekst] 합성할 수 없는 E.G.O 기프트입니다.
   źródło: MirrorDungeonUI_3.json :: dataList[id=side_content_ego_gift_is_unable_combine].content
   limit: do 120 znaków
   EN: This E.G.O Gift cannot be Fused.
   PL: Tego E.G.O Gift nie można użyć w fuzji.

## Tryby lochów i Kolei Refrakcji: MirrorDungeonUI_4
- plik gry: `MirrorDungeonUI_4.json`

832. [Tryby lochów i Kolei Refrakcji [dungeon_selectable] — tekst] 선택 가능
   źródło: MirrorDungeonUI_4.json :: dataList[id=dungeon_selectable].content
   limit: do 120 znaków
   EN: Selectable
   PL: Można wybrać
833. [Tryby lochów i Kolei Refrakcji [dungeon_battle_reawrd_card_selection] — tekst] 전투 보상 카드 선택
   źródło: MirrorDungeonUI_4.json :: dataList[id=dungeon_battle_reawrd_card_selection].content
   limit: do 120 znaków
   EN: Select Encounter Reward Card
   PL: Wybór karty nagrody za walkę
834. [Tryby lochów i Kolei Refrakcji [dungeon_opportunity_to_select_rewards_remaining] — tekst] 보상 선택 기회가 남아있습니다.\n보상을 선택하지 않고 진행하시겠습니까?
   źródło: MirrorDungeonUI_4.json :: dataList[id=dungeon_opportunity_to_select_rewards_remaining].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You have not selected a reward yet.\nContinue without choosing a reward?
   PL: Zostały wybory nagród.\nKontynuować bez wybrania nagrody?
835. [Tryby lochów i Kolei Refrakcji [mirrordungeon_appear_able_theme_pack_title] — tekst] {0} - 등장 테마팩
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirrordungeon_appear_able_theme_pack_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} - Featured Theme Packs
   PL: {0} - występujące Theme Packi
836. [Tryby lochów i Kolei Refrakcji [mirrordungeon_theme_pack_boss] — tekst] 등장 보스
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirrordungeon_theme_pack_boss].content
   limit: do 120 znaków
   EN: Featured Boss
   PL: Bossowie
837. [Tryby lochów i Kolei Refrakcji [mirrordungeon_theme_pack_ego_gift] — tekst] 등장 E.G.O 기프트
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirrordungeon_theme_pack_ego_gift].content
   limit: do 120 znaków
   EN: Featured E.G.O Gifts
   PL: Występujące E.G.O Gift
838. [Tryby lochów i Kolei Refrakcji [mirrordunge_theme_pack_history_button_label] — tekst] 테마팩 기록집
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirrordunge_theme_pack_history_button_label].content
   limit: do 120 znaków
   EN: Theme Pack Compendium
   PL: Kompendium Theme Packów
839. [Tryby lochów i Kolei Refrakcji [simulation_difficulty] — tekst] 시뮬레이션 난이도
   źródło: MirrorDungeonUI_4.json :: dataList[id=simulation_difficulty].content
   limit: do 120 znaków
   EN: Simulation
   PL: Poziom Symulacja
840. [Tryby lochów i Kolei Refrakcji [ritournelle_difficulty] — tekst] 리토르넬로 난이도
   źródło: MirrorDungeonUI_4.json :: dataList[id=ritournelle_difficulty].content
   limit: do 120 znaków
   EN: Ritornello
   PL: Poziom Ritornello
841. [Tryby lochów i Kolei Refrakcji [enter_simulation_difficulty] — tekst] 시뮬레이션 난이도 입장
   źródło: MirrorDungeonUI_4.json :: dataList[id=enter_simulation_difficulty].content
   limit: do 120 znaków
   EN: Enter Simulation
   PL: Wejdź na poziom Symulacja
842. [Tryby lochów i Kolei Refrakcji [enter_ritournelle_difficulty] — tekst] 리토르넬로 난이도 입장
   źródło: MirrorDungeonUI_4.json :: dataList[id=enter_ritournelle_difficulty].content
   limit: do 120 znaków
   EN: Enter Ritornello
   PL: Wejdź na poziom Ritornello
843. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_progress_text_4_normal] — tekst] 시뮬레이션 {0}층
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_progress_text_4_normal].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Simulation Floor {0}
   PL: Symulacja, piętro {0}
844. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_progress_text_4_hard] — tekst] 리토르넬로 {0}층
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_progress_text_4_hard].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Ritornello Floor {0}
   PL: Ritornello, piętro {0}
845. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_progress_text_before_exploration] — tekst] 탐사 전
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_progress_text_before_exploration].content
   limit: do 120 znaków
   EN: Before Entry
   PL: Przed eksploracją
846. [Tryby lochów i Kolei Refrakcji [mirror_dungeon4_entrance_hard_hint_after_release] — tekst] <개방 조건>\n주요 이야기 5-36 클리어\n폭풍의 거울 시뮬레이션 난이도 클리어
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon4_entrance_hard_hint_after_release].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: <Unlock Conditions>\nClear 5-36\nClear Mirror of the Wuthering\nSimulation Difficulty
   PL: <Warunki odblokowania>\nUkończ Główną historię 5-36\nUkończ Wichrowe Lustro na poziomie Symulacja
847. [Tryby lochów i Kolei Refrakcji [dungeon_encounter_guide_elite_battle] — tekst] 정예 전투
   źródło: MirrorDungeonUI_4.json :: dataList[id=dungeon_encounter_guide_elite_battle].content
   limit: do 120 znaków
   EN: Elite Encounter
   PL: Walka elitarna
848. [Tryby lochów i Kolei Refrakcji [purchase_ego_gift] — tekst] E.G.O 기프트 구매
   źródło: MirrorDungeonUI_4.json :: dataList[id=purchase_ego_gift].content
   limit: do 120 znaków
   EN: Purchase E.G.O Gifts
   PL: Kup E.G.O Gift
849. [Tryby lochów i Kolei Refrakcji [purchase_personality_skill_desc] — tekst] 코스트 <color=#f8c200>{0}</color>을 소모하여 교체하시겠습니까?
   źródło: MirrorDungeonUI_4.json :: dataList[id=purchase_personality_skill_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, {0}
   EN: Spend <color=#f8c200>{0}</color> Cost to replace this Skill?
   PL: Zużyć <color=#f8c200>{0}</color> Cost na wymianę?
850. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_start_buff_name] — tekst] 별의 귀로
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_start_buff_name].content
   limit: do 120 znaków
   EN: Path of Stars
   PL: Gwiezdny powrót
851. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_1] — tekst] 폭풍의 눈
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_1].content
   limit: do 120 znaków
   EN: Eye of the Storm
   PL: Oko burzy
852. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_2] — tekst] 벽력성
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_2].content
   limit: do 120 znaków
   EN: Thunder
   PL: Głos gromu
853. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_3] — tekst] 칼바람
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_3].content
   limit: do 120 znaków
   EN: Biting Wind
   PL: Tnący wiatr
854. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_4] — tekst] 순풍
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_4].content
   limit: do 120 znaków
   EN: Fair Winds
   PL: Pomyślny wiatr
855. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_5] — tekst] 무리 지은 번개
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_5].content
   limit: do 120 znaków
   EN: Cascade of Levin
   PL: Stado błyskawic
856. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_6] — tekst] 모여드는 폭풍
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_6].content
   limit: do 120 znaków
   EN: Gathering Storm
   PL: Zbierająca się burza
857. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_7] — tekst] 용오름
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_7].content
   limit: do 120 znaków
   EN: Tornado
   PL: Trąba powietrzna
858. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_8] — tekst] 제야의 울림
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_8].content
   limit: do 120 znaków
   EN: Ringing of the New Year's Eve
   PL: Dzwony ostatniej nocy roku
859. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_9] — tekst] 희미한 땅거미
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_9].content
   limit: do 120 znaków
   EN: Faint Evenfall
   PL: Nikły zmierzch
860. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_10] — tekst] 검은 극야
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_10].content
   limit: do 120 znaków
   EN: Black Polar Night
   PL: Czarna noc polarna
861. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_11] — tekst] 고요한 새벽
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_11].content
   limit: do 120 znaków
   EN: Still Dawn
   PL: Cichy świt
862. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_12] — tekst] 차가운 여명
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_12].content
   limit: do 120 znaków
   EN: Wintry Daybreak
   PL: Zimny brzask
863. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_13] — tekst] 불야성
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_13].content
   limit: do 120 znaków
   EN: Nightless City
   PL: Miasto, które nie śpi
864. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_14] — tekst] 양떼구름
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_14].content
   limit: do 120 znaków
   EN: Sheepback Clouds
   PL: Baranki na niebie
865. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_15] — tekst] 드높은 운해
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_15].content
   limit: do 120 znaków
   EN: Grand Sea of Clouds
   PL: Wyniosłe morze chmur
866. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_16] — tekst] 재넘이
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_16].content
   limit: do 120 znaków
   EN: Katabatic Wind
   PL: Wiatr z przełęczy
867. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_17] — tekst] 거센 돌풍
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_17].content
   limit: do 120 znaków
   EN: Fierce Gust
   PL: Gwałtowny poryw
868. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_18] — tekst] 서풍의 귀로
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_18].content
   limit: do 120 znaków
   EN: Path of the West Wind
   PL: Powrót z zachodnim wiatrem
869. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_19] — tekst] 상승기류
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_19].content
   limit: do 120 znaków
   EN: Updraft
   PL: Prąd wznoszący
870. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_19_1] — tekst] 밤 소나기
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_19_1].content
   limit: do 120 znaków
   EN: Night Rain
   PL: Nocna ulewa
871. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_20] — tekst] 낙뢰향연
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_20].content
   limit: do 120 znaków
   EN: Feast of Lightning
   PL: Uczta piorunów
872. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_21] — tekst] 뒤따르는 뇌명
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_21].content
   limit: do 120 znaków
   EN: Impending Thunder
   PL: Nadciągający grzmot
873. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_22] — tekst] 두터운 안개
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_22].content
   limit: do 120 znaków
   EN: Hazy Mist
   PL: Gęsta mgła
874. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_23] — tekst] 산돌림
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_23].content
   limit: do 120 znaków
   EN: Itinerant Rain
   PL: Wędrowny deszcz
875. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_24] — tekst] 끝없는 대류
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_24].content
   limit: do 120 znaków
   EN: Endless Current
   PL: Nieskończona konwekcja
876. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_25] — tekst] 사건의 지평선
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_25].content
   limit: do 120 znaków
   EN: Event Horizon
   PL: Horyzont zdarzeń
877. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_26] — tekst] 은하수
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_26].content
   limit: do 120 znaków
   EN: Milky Way
   PL: Droga Mleczna
878. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_4_buffs_title_27] — tekst] 다가오는 혜성
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_4_buffs_title_27].content
   limit: do 120 znaków
   EN: Impending Comet
   PL: Zbliżająca się kometa
879. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_100] — tekst] [한정]\n별새김 진행 시, 별빛 200 획득 (최초 1회 한정, 활성화 영향을 받지 않음)
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_100].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Limited]\nGain 200 Starlight upon engraving this Star (1-time only, unaffected by activation status)
   PL: [Limitowane]\nWyrycie w gwiazdach daje 200 Światła Gwiazd (tylko 1 raz, niezależnie od aktywacji)
880. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_101] — tekst] [시작 E.G.O 기프트]\n신규 E.G.O 기프트 7종 시작 E.G.O 기프트 목록에 추가
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_101].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nIntroduce 7 new E.G.O Gifts to the Starting E.G.O Gift pool
   PL: [Startowy E.G.O Gift]\nDo listy startowych E.G.O Gift dochodzi 7 nowych
881. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1011] — tekst] [시작 E.G.O 기프트]\n화상 E.G.O 기프트 항목 개방
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1011].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nUnlocks Burn E.G.O Gifts Category
   PL: [Startowy E.G.O Gift]\nOdblokowanie kategorii E.G.O Gift: Oparzenie
882. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1012] — tekst] [시작 E.G.O 기프트]\n출혈 E.G.O 기프트 항목 개방
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1012].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nUnlocks Bleed E.G.O Gifts category
   PL: [Startowy E.G.O Gift]\nOdblokowanie kategorii E.G.O Gift: Krwawienie
883. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1013] — tekst] [시작 E.G.O 기프트]\n진동 E.G.O 기프트 항목 개방
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1013].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nUnlocks Tremor E.G.O Gifts category
   PL: [Startowy E.G.O Gift]\nOdblokowanie kategorii E.G.O Gift: Drżenie
884. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1014] — tekst] [시작 E.G.O 기프트]\n파열 E.G.O 기프트 항목 개방
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1014].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nUnlocks Rupture E.G.O Gifts category
   PL: [Startowy E.G.O Gift]\nOdblokowanie kategorii E.G.O Gift: Rozerwanie
885. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1015] — tekst] [시작 E.G.O 기프트]\n침잠 E.G.O 기프트 항목 개방
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1015].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nUnlocks Sinking E.G.O Gifts category
   PL: [Startowy E.G.O Gift]\nOdblokowanie kategorii E.G.O Gift: Zatonięcie
886. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1016] — tekst] [시작 E.G.O 기프트]\n호흡 E.G.O 기프트 항목 개방
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1016].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nUnlocks Poise E.G.O Gifts category
   PL: [Startowy E.G.O Gift]\nOdblokowanie kategorii E.G.O Gift: Oddech
887. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1017] — tekst] [시작 E.G.O 기프트]\n충전 E.G.O 기프트 항목 개방
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1017].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nUnlocks Charge E.G.O Gifts category
   PL: [Startowy E.G.O Gift]\nOdblokowanie kategorii E.G.O Gift: Ładunek
888. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_102] — tekst] [시작 E.G.O 기프트]\n신규 E.G.O 기프트 6종 시작 E.G.O 기프트 목록에 추가
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_102].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nIntroduce 6 new E.G.O Gifts to the Starting E.G.O Gift pool
   PL: [Startowy E.G.O Gift]\nDo listy startowych E.G.O Gift dochodzi 6 nowych
889. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1021] — tekst] [시작 E.G.O 기프트]\n참격 E.G.O 기프트 항목 개방
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1021].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nUnlocks Slash E.G.O Gifts category
   PL: [Startowy E.G.O Gift]\nOdblokowanie kategorii E.G.O Gift: Cięcie
890. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1022] — tekst] [시작 E.G.O 기프트]\n관통 E.G.O 기프트 항목 개방
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1022].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nUnlocks Pierce E.G.O Gifts category
   PL: [Startowy E.G.O Gift]\nOdblokowanie kategorii E.G.O Gift: Przebicie
891. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1023] — tekst] [시작 E.G.O 기프트]\n타격 E.G.O 기프트 항목 개방
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1023].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nUnlocks Blunt E.G.O Gifts category
   PL: [Startowy E.G.O Gift]\nOdblokowanie kategorii E.G.O Gift: Uderzenie
892. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1024] — tekst] (사용 안 함)
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1024].content
   limit: do 120 znaków
   EN: (NOT USED)
   PL: (nieużywane)
893. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_103] — tekst] [공용]\n시작 코스트 50 획득
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_103].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Universal]\nGain +50 Starting Cost
   PL: [Ogólne]\nZyskuje 50 startowego Cost
894. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1031] — tekst] [공용]\n시작 코스트 +50
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1031].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Universal]\nGain +50 Starting Cost
   PL: [Ogólne]\nStartowy Cost +50
895. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1032] — tekst] [공용]\n시작 코스트 +50
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1032].content
   (powtórzenie elementu 894 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
896. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1033] — tekst] [공용]\n시작 코스트 +50
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1033].content
   (powtórzenie elementu 894 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
897. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_104] — tekst] [공용]\n2등급 신규 E.G.O 기프트 16종 상점, 합성 결과, 전투 보상에 추가
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_104].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Universal]\nIntroduce 16 new Tier 2 E.G.O Gifts to the Shops, Gift Fusion results, and Encounter Rewards pool
   PL: [Ogólne]\n16 nowych E.G.O Gift rangi 2 w sklepach, wynikach fuzji i nagrodach za walkę
898. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1041] — tekst] [시작 E.G.O 기프트]\n화상 E.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1041].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nNumber of E.G.O Gifts appearing in the Burn Category +1
   PL: [Startowy E.G.O Gift]\nLiczba E.G.O Gift w kategorii Oparzenie +1
899. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1042] — tekst] [시작 E.G.O 기프트]\n출혈 E.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1042].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nNumber of E.G.O Gifts appearing in the Bleed Category +1
   PL: [Startowy E.G.O Gift]\nLiczba E.G.O Gift w kategorii Krwawienie +1
900. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1043] — tekst] [시작 E.G.O 기프트]\n진동 E.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1043].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nNumber of E.G.O Gifts appearing in the Tremor Category +1
   PL: [Startowy E.G.O Gift]\nLiczba E.G.O Gift w kategorii Drżenie +1
901. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1044] — tekst] [시작 E.G.O 기프트]\n파열 E.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1044].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nNumber of E.G.O Gifts appearing in the Rupture Category +1
   PL: [Startowy E.G.O Gift]\nLiczba E.G.O Gift w kategorii Rozerwanie +1
902. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1045] — tekst] [시작 E.G.O 기프트]\n침잠 E.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1045].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nNumber of E.G.O Gifts appearing in the Sinking Category +1
   PL: [Startowy E.G.O Gift]\nLiczba E.G.O Gift w kategorii Zatonięcie +1
903. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1046] — tekst] [시작 E.G.O 기프트]\n호흡 E.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1046].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nNumber of E.G.O Gifts appearing in the Poise Category +1
   PL: [Startowy E.G.O Gift]\nLiczba E.G.O Gift w kategorii Oddech +1
904. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1047] — tekst] [시작 E.G.O 기프트]\n충전 E.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1047].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nNumber of E.G.O Gifts appearing in the Charge Category +1
   PL: [Startowy E.G.O Gift]\nLiczba E.G.O Gift w kategorii Ładunek +1
905. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_105] — tekst] [공용]\n3~4등급 신규 E.G.O 기프트 28종 상점, 합성 결과, 전투 보상에 추가
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_105].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Universal]\nIntroduce 28 new Tier 3~4 E.G.O Gifts to the Shops, Gift Fusion results, and Encounter Rewards pool
   PL: [Ogólne]\n28 nowych E.G.O Gift rang 3~4 w sklepach, wynikach fuzji i nagrodach za walkę
906. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1051] — tekst] [시작 E.G.O 기프트]\n참격 E.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1051].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nNumber of E.G.O Gifts appearing in the Slash Category +1
   PL: [Startowy E.G.O Gift]\nLiczba E.G.O Gift w kategorii Cięcie +1
907. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1052] — tekst] [시작 E.G.O 기프트]\n관통 E.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1052].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nNumber of E.G.O Gifts appearing in the Pierce Category +1
   PL: [Startowy E.G.O Gift]\nLiczba E.G.O Gift w kategorii Przebicie +1
908. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1053] — tekst] [시작 E.G.O 기프트]\n타격 E.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1053].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nNumber of E.G.O Gifts appearing in the Blunt Category +1
   PL: [Startowy E.G.O Gift]\nLiczba E.G.O Gift w kategorii Uderzenie +1
909. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1054] — tekst] [시작 E.G.O 기프트]\n무작위 E.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1054].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Starting E.G.O Gift]\nNumber of E.G.O Gifts appearing in the Random Category +1
   PL: [Startowy E.G.O Gift]\nLiczba losowych E.G.O Gift +1
910. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_106] — tekst] [상점]\n선택 가능한 E.G.O 기프트 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_106].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nNumber of E.G.O Gifts sold at Shops +1
   PL: [Sklep]\nLiczba E.G.O Gift do wyboru +1
911. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_111] — tekst] [상점]\nE.G.O 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_111].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nSells higher Tier E.G.O Gifts
   PL: [Sklep]\nWyższa ranga E.G.O Gift
912. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1111] — tekst] [상점]\nE.G.O 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1111].content
   (powtórzenie elementu 911 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
913. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1112] — tekst] [상점]\nE.G.O 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1112].content
   (powtórzenie elementu 911 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
914. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1113] — tekst] [상점]\nE.G.O 기프트 출현 등급 상승
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1113].content
   (powtórzenie elementu 911 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
915. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_112] — tekst] [상점]\n등장 E.G.O 기프트 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_112].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nNumber of E.G.O Gifts sold at Shops +1
   PL: [Sklep]\nLiczba oferowanych E.G.O Gift +1
916. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1121] — tekst] [상점]\n새로고침 비용 -20%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1121].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nRefresh Cost -20%
   PL: [Sklep]\nKoszt odświeżenia -20%
917. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1122] — tekst] [상점]\n새로고침 비용 -20%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1122].content
   (powtórzenie elementu 916 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
918. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_113] — tekst] [상점]\nE.G.O 기프트 구매 비용 -5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_113].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nE.G.O Gift purchase Cost -5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift -5%
919. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1131] — tekst] [상점]\n1등급 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1131].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nTier 1 E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift rangi 1 -7,5%
920. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1132] — tekst] [상점]\n2등급 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1132].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nTier 2E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift rangi 2 -7,5%
921. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1133] — tekst] [상점]\n3등급 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1133].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nTier 3 E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift rangi 3 -7,5%
922. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1134] — tekst] [상점]\n4등급 이상 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1134].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nTier 4+ E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift rangi 4 i wyższej -7,5%
923. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_114] — tekst] [상점]\nE.G.O 기프트 구매 비용 -5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_114].content
   (powtórzenie elementu 918 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
924. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1141] — tekst] [상점]\n화상 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1141].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nBurn E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift (Oparzenie) -7,5%
925. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1142] — tekst] [상점]\n출혈 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1142].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nBleed E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift (Krwawienie) -7,5%
926. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1143] — tekst] [상점]\n진동 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1143].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nTremor E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift (Drżenie) -7,5%
927. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1144] — tekst] [상점]\n파열 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1144].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nRupture E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift (Rozerwanie) -7,5%
928. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1145] — tekst] [상점]\n침잠 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1145].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nSinking E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift (Zatonięcie) -7,5%
929. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1146] — tekst] [상점]\n호흡 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1146].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nPoise E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift (Oddech) -7,5%
930. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1147] — tekst] [상점]\n충전 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1147].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nCharge E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift (Ładunek) -7,5%
931. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_115] — tekst] [상점]\nE.G.O 기프트 구매 비용 -5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_115].content
   (powtórzenie elementu 918 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
932. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1151] — tekst] [상점]\n참격 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1151].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nSlash E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift (Cięcie) -7,5%
933. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1152] — tekst] [상점]\n관통 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1152].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nPierce E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift (Przebicie) -7,5%
934. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1153] — tekst] [상점]\n타격 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1153].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nBlunt E.G.O Gift purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift (Uderzenie) -7,5%
935. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1154] — tekst] [상점]\n키워드가 없는 E.G.O 기프트 구매 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1154].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nKeywordless E.G.O Gift Purchase Cost -7.5%
   PL: [Sklep]\nKoszt zakupu E.G.O Gift bez słowa kluczowego -7,5%
936. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_116] — tekst] [상점]\nE.G.O 기프트 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_116].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nNumber of E.G.O Gifts sold at Shops +1
   PL: [Sklep]\nLiczba oferowanych E.G.O Gift +1
937. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1161] — tekst] [상점]\n1등급 E.G.O 기프트 판매 비용 +20%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1161].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nTier 1 E.G.O Gift sale Cost +20%
   PL: [Sklep]\nCena sprzedaży E.G.O Gift rangi 1 +20%
938. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1162] — tekst] [상점]\n2등급 E.G.O 기프트 판매 비용 +20%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1162].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nTier 2 E.G.O Gift sale Cost +20%
   PL: [Sklep]\nCena sprzedaży E.G.O Gift rangi 2 +20%
939. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1163] — tekst] [상점]\n3등급 E.G.O 기프트 판매 비용 +20%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1163].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nTier 3 E.G.O Gift sale Cost +20%
   PL: [Sklep]\nCena sprzedaży E.G.O Gift rangi 3 +20%
940. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1164] — tekst] [상점]\n4등급 이상 E.G.O 기프트 판매 비용 +20%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1164].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nTier 4+ E.G.O Gift sale Cost +20%
   PL: [Sklep]\nCena sprzedaży E.G.O Gift rangi 4 i wyższej +20%
941. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1165] — tekst] [상점]\n스킬 교체 비용 -20%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1165].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\nSkill Replacement Cost -20%
   PL: [Sklep]\nKoszt wymiany umiejętności -20%
942. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1166] — tekst] [상점]\n스킬 교체 비용 -20%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1166].content
   (powtórzenie elementu 941 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
943. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_121] — tekst] [쉼터]\nE.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_121].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nE.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift -7,5%
944. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1211] — tekst] [쉼터]\n1등급 E.G.O 기프트의 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1211].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nTier 1 E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift rangi 1 -7,5%
945. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1212] — tekst] [쉼터]\n2등급 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1212].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nTier 2 E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift rangi 2 -7,5%
946. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1213] — tekst] [쉼터]\n3등급 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1213].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nTier 3 E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift rangi 3 -7,5%
947. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1214] — tekst] [쉼터]\n4등급 이상 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1214].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nTier 4+ E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift rangi 4 i wyższej -7,5%
948. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_122] — tekst] [상점]\n20% 확률로 새로고침 시 무료
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_122].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Shops]\n20% chance for a Cost-free Refresh
   PL: [Sklep]\n20% szans na darmowe odświeżenie
949. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_123] — tekst] [쉼터]\nE.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_123].content
   (powtórzenie elementu 943 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
950. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1231] — tekst] [쉼터]\n화상 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1231].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nBurn E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift (Oparzenie) -7,5%
951. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1232] — tekst] [쉼터]\n출혈 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1232].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nBleed E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift (Krwawienie) -7,5%
952. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1233] — tekst] [쉼터]\n진동 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1233].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nTremor E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift (Drżenie) -7,5%
953. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1234] — tekst] [쉼터]\n파열 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1234].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nRupture E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift (Rozerwanie) -7,5%
954. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1235] — tekst] [쉼터]\n침잠 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1235].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nSinking E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift (Zatonięcie) -7,5%
955. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1236] — tekst] [쉼터]\n호흡 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1236].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nPoise E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift (Oddech) -7,5%
956. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1237] — tekst] [쉼터]\n충전 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1237].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nCharge E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift (Ładunek) -7,5%
957. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_124] — tekst] [쉼터]\n20% 확률로 강화 시 비용 반환
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_124].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\n20% chance to refund Enhancement Cost
   PL: [Schronienie]\n20% szans na zwrot kosztu wzmocnienia
958. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_125] — tekst] [쉼터]\nE.G.O 기프트 강화 비용 -10%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_125].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nE.G.O Gift Enhance Cost -10%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift -10%
959. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1251] — tekst] [쉼터]\n참격 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1251].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nSlash E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift (Cięcie) -7,5%
960. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1252] — tekst] [쉼터]\n관통 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1252].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nPierce E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift (Przebicie) -7,5%
961. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1253] — tekst] [쉼터]\n타격 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1253].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nBlunt E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift (Uderzenie) -7,5%
962. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1254] — tekst] [쉼터]\n키워드가 없는 E.G.O 기프트 강화 비용 -7.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1254].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rest Stops]\nKeywordless E.G.O Gift Enhance Cost -7.5%
   PL: [Schronienie]\nKoszt wzmacniania E.G.O Gift bez słowa kluczowego -7,5%
963. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_126] — tekst] [공용]\n전투 승리 시 획득 코스트 +10%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_126].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Universal]\nGain +10% more Cost after winning a Combat Encounter
   PL: [Ogólne]\nCost za wygraną walkę +10%
964. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1261] — tekst] [공용]\n일반 전투 승리 시 획득 코스트 +10%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1261].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Universal]\nGain +10% more Cost after winning a Regular Encounter
   PL: [Ogólne]\nCost za wygraną zwykłą walkę +10%
965. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1262] — tekst] [공용]\n집중 전투 승리 시, 획득하는 코스트 +10%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1262].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Universal]\nGain +10% more Cost after winning a Focused Encounter
   PL: [Ogólne]\nCost za wygraną skupioną walkę +10%
966. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1263] — tekst] [공용]\n정예 전투 승리 시, 획득 코스트 +10%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1263].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Universal]\nGain +10% more Cost after winning an Elite Encounter
   PL: [Ogólne]\nCost za wygraną walkę elitarną +10%
967. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1264] — tekst] [공용]\n보스 전투 승리 시, 획득 코스트 +10%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1264].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Universal]\nGain +10% more Cost after winning a Boss Encounter
   PL: [Ogólne]\nCost za wygraną walkę z bossem +10%
968. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_131] — tekst] [층 테마]\n층 테마 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_131].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Floor Theme]\nNumber of Floor Theme Choices +1
   PL: [Motyw piętra]\nLiczba motywów piętra do wyboru +1
969. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_132] — tekst] [전투]\n가하는 피해량 +2.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_132].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Encounters]\nDeal +2.5% damage
   PL: [Walka]\nZadawane obrażenia +2,5%
970. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1321] — tekst] [전투]\n가하는 피해량 +2.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1321].content
   (powtórzenie elementu 969 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
971. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1322] — tekst] [전투]\n가하는 피해량 +2.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1322].content
   (powtórzenie elementu 969 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
972. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1323] — tekst] [전투]\n가하는 피해량 +2.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1323].content
   (powtórzenie elementu 969 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
973. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1324] — tekst] [전투]\n공격 레벨 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1324].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Encounters]\nOffense Level +1
   PL: [Walka]\nPoziom ataku +1
974. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1325] — tekst] [전투]\n공격 레벨 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1325].content
   (powtórzenie elementu 973 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
975. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_133] — tekst] [전투 보상 카드]\n전투 보상 카드 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_133].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Encounter Reward Cards]\nNumber of Encounter Reward Card Choices +1
   PL: [Karty nagród za walkę]\nLiczba kart do wyboru +1
976. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_134] — tekst] [전투]\n받는 피해량 -2.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_134].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Encounters]\nTake -2.5% damage
   PL: [Walka]\nOtrzymywane obrażenia -2,5%
977. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1341] — tekst] [전투]\n받는 피해량 -2.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1341].content
   (powtórzenie elementu 976 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
978. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1342] — tekst] [전투]\n받는 피해량 -2.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1342].content
   (powtórzenie elementu 976 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
979. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1343] — tekst] [전투]\n받는 피해량 -2.5%
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1343].content
   (powtórzenie elementu 976 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
980. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1344] — tekst] [전투]\n방어 레벨 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1344].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Encounters]\nDefense Level +1
   PL: [Walka]\nPoziom obrony +1
981. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1345] — tekst] [전투]\n방어 레벨 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1345].content
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
982. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1346] — tekst] [전투]\n방어 레벨 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1346].content
   (powtórzenie elementu 980 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
983. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_135] — tekst] [층 테마]\n층 테마 등장 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_135].content
   (powtórzenie elementu 968 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
984. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_136] — tekst] [전투]\n모든 속성 E.G.O 자원 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_136].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Encounters]\n+1 to all E.G.O resources at the start of the Mirror Dungeon run
   PL: [Walka]\n+1 zasób E.G.O każdego typu
985. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1361] — tekst] [전투]\n모든 속성 E.G.O 자원 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1361].content
   (powtórzenie elementu 984 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
986. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1362] — tekst] [전투]\n속도 최댓값 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1362].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Encounters]\nMax Speed +1
   PL: [Walka]\nMaks. szybkość +1
987. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_1363] — tekst] [전투]\n속도 최댓값 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_1363].content
   (powtórzenie elementu 986 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
988. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_141] — tekst] E.G.O 기프트 선택 수 +1
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_141].content
   (powtórzenie elementu 736 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
989. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_142] — tekst] 시작 코스트 + 250
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_142].content
   (powtórzenie elementu 737 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
990. [Tryby lochów i Kolei Refrakcji [md4_buffs_summaryDesc_14] — tekst] 시작 단계에서 선택한 항목의 4등급 무작위 E.G.O 기프트를 추가로 획득
   źródło: MirrorDungeonUI_4.json :: dataList[id=md4_buffs_summaryDesc_14].content
   (powtórzenie elementu 738 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
991. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_desc_1] — tekst] 합성에서는 <color=#f8c200>E.G.O 기프트의 키워드를 동일하게 맞추어 조합</color>하였을 때, 해당 키워드의 E.G.O 기프트를 획득할 확률이 증가합니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_desc_1].content
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>
   EN: In E.G.O Gift Fusion, <color=#f8c200>fusing E.G.O Gifts with the same Keyword</color> raises the chance of obtaining an E.G.O Gift of the corresponding Keyword.
   PL: Łącząc <color=#f8c200>E.G.O Gift o tym samym słowie kluczowym</color>, zwiększasz szansę na E.G.O Gift z tym słowem.
992. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_desc_2] — tekst] 두 개의 E.G.O 기프트를 조합하는 경우, 예상되는 E.G.O 기프트 단계는 다음과 같습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_desc_2].content
   limit: do 120 znaków
   EN: The following are the E.G.O Gift Tier forecasts when fusing 2 E.G.O Gifts together.
   PL: Przy łączeniu dwóch E.G.O Gift przewidywana ranga wyniku jest następująca.
993. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_diffrent_keyword] — tekst] 서로 키워드가 다른 경우
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_diffrent_keyword].content
   limit: do 120 znaków
   EN: Combining Gifts with different Keywords
   PL: Różne słowa kluczowe
994. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_identical_keyword] — tekst] 키워드가 전부 동일한 경우
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_identical_keyword].content
   limit: do 120 znaków
   EN: Combining Gifts with the same Keyword
   PL: Wszystkie słowa kluczowe jednakowe
995. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_two_same_keywords] — tekst] 두 개의 키워드가 같고 하나가 다른 경우
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_two_same_keywords].content
   limit: do 120 znaków
   EN: Combining Gifts when only 2/3 Gifts share the Keyword
   PL: Dwa jednakowe słowa kluczowe i jedno inne
996. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_1_0] — tekst] 1등급 + 1등급 => 1등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_1_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 1 => Tier 1
   PL: Ranga 1 + ranga 1 => ranga 1
997. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_1_1] — tekst] 1등급 + 1등급 => <color=#f8c200>2등급</color>
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>
   EN: Tier 1 + Tier 1 => <color=#f8c200>Tier 2</color>
   PL: Ranga 1 + ranga 1 => <color=#f8c200>ranga 2</color>
998. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_2_0] — tekst] 1등급 + 2등급 => 1등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_2_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 2 => Tier 1
   PL: Ranga 1 + ranga 2 => ranga 1
999. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_2_1] — tekst] 1등급 + 2등급 => <color=#f8c200>2등급</color>
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_2_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>
   EN: Tier 1 + Tier 2 => <color=#f8c200>Tier 2</color>
   PL: Ranga 1 + ranga 2 => <color=#f8c200>ranga 2</color>
1000. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_3_0] — tekst] 1등급 + 3등급 => 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_3_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 3 => Tier 2
   PL: Ranga 1 + ranga 3 => ranga 2
1001. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_3_1] — tekst] 1등급 + 3등급 => 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_3_1].content
   (powtórzenie elementu 1000 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1002. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_4_0] — tekst] 2등급 + 2등급 => 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_4_0].content
   limit: do 120 znaków
   EN: Tier 2 + Tier 2 => Tier 2
   PL: Ranga 2 + ranga 2 => ranga 2
1003. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_4_1] — tekst] 2등급 + 2등급 => 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_4_1].content
   (powtórzenie elementu 1002 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1004. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_5_0] — tekst] 2등급 + 3등급 => 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_5_0].content
   limit: do 120 znaków
   EN: Tier 2 + Tier 3 => Tier 2
   PL: Ranga 2 + ranga 3 => ranga 2
1005. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_5_1] — tekst] 2등급 + 3등급 => 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_5_1].content
   (powtórzenie elementu 1004 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1006. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_6_0] — tekst] 3등급 + 3등급 => 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_6_0].content
   limit: do 120 znaków
   EN: Tier 3 + Tier 3 => Tier 3
   PL: Ranga 3 + ranga 3 => ranga 3
1007. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_1_desc_6_1] — tekst] 3등급 + 3등급 => 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_1_desc_6_1].content
   (powtórzenie elementu 1006 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1008. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_desc_3] — tekst] 두 개의 E.G.O 기프트를 조합하는 경우, 예상되는 E.G.O 기프트의 키워드는 다음과 같습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_desc_3].content
   limit: do 120 znaków
   EN: The following are the E.G.O Gift Keyword forecasts when fusing 2 E.G.O Gifts together.
   PL: Przy łączeniu dwóch E.G.O Gift przewidywane słowo kluczowe wyniku jest następujące.
1009. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_2_desc_1_0] — tekst] 재료로 사용되는 E.G.O 기프트 키워드 등장 확률이 각각 37.5%\n나머지 키워드 등장 확률 합계가 25%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_2_desc_1_0].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Rates for Keywords on the Ingredient E.G.O Gifts: 37.5% each\nCombined Rate for every other Keyword: 25%
   PL: Słowa kluczowe składników: po 37,5%\nPozostałe słowa kluczowe łącznie: 25%
1010. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_2_desc_1_1] — tekst] 재료로 사용되는 E.G.O 기프트 키워드 등장 확률이 75%\n나머지 키워드 등장 확률 합계가 25%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_2_desc_1_1].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Rate for Keyword on the Ingredient E.G.O Gifts: 75%\nCombined Rate for every other Keyword: 25%
   PL: Słowo kluczowe składników: 75%\nPozostałe słowa kluczowe łącznie: 25%
1011. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_desc_4] — tekst] 세 개의 E.G.O 기프트를 조합하는 경우, 예상되는 E.G.O 기프트 단계는 다음과 같습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_desc_4].content
   limit: do 120 znaków
   EN: The following are the E.G.O Gift Tier forecasts when fusing 3 E.G.O Gifts together.
   PL: Przy łączeniu trzech E.G.O Gift przewidywana ranga wyniku jest następująca.
1012. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_1_0] — tekst] 1등급 + 1등급 + 1등급 => 1등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_1_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 1 + Tier 1 => Tier 1
   PL: Ranga 1 + ranga 1 + ranga 1 => ranga 1
1013. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_1_1] — tekst] 1등급 + 1등급 + 1등급 => <color=#f8c200>2등급</color>
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>
   EN: Tier 1 + Tier 1 + Tier 1 => <color=#f8c200>Tier 2</color>
   PL: Ranga 1 + ranga 1 + ranga 1 => <color=#f8c200>ranga 2</color>
1014. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_2_0] — tekst] 1등급 + 1등급 + 2등급 => 1등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_2_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 1 + Tier 2 => Tier 1
   PL: Ranga 1 + ranga 1 + ranga 2 => ranga 1
1015. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_2_1] — tekst] 1등급 + 1등급 + 2등급 => <color=#f8c200>2등급</color>
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_2_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>
   EN: Tier 1 + Tier 1 + Tier 2 => <color=#f8c200>Tier 2</color>
   PL: Ranga 1 + ranga 1 + ranga 2 => <color=#f8c200>ranga 2</color>
1016. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_3_0] — tekst] 1등급 + 1등급 + 3등급 => 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_3_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 1 + Tier 3 => Tier 2
   PL: Ranga 1 + ranga 1 + ranga 3 => ranga 2
1017. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_3_1] — tekst] 1등급 + 1등급 + 3등급 => 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_3_1].content
   (powtórzenie elementu 1016 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1018. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_4_0] — tekst] 1등급 + 2등급 + 2등급 => 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_4_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 2 + Tier 2 => Tier 2
   PL: Ranga 1 + ranga 2 + ranga 2 => ranga 2
1019. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_4_1] — tekst] 1등급 + 2등급 + 2등급 => 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_4_1].content
   (powtórzenie elementu 1018 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1020. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_5_0] — tekst] 1등급 + 2등급 + 3등급 => 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_5_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 2 + Tier 3 => Tier 2
   PL: Ranga 1 + ranga 2 + ranga 3 => ranga 2
1021. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_5_1] — tekst] 1등급 + 2등급 + 3등급 => <color=#f8c200>3등급</color>
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_5_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>
   EN: Tier 1 + Tier 2 + Tier 3 => <color=#f8c200>Tier 3</color>
   PL: Ranga 1 + ranga 2 + ranga 3 => <color=#f8c200>ranga 3</color>
1022. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_6_0] — tekst] 1등급 + 3등급 + 3등급 => 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_6_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 3 + Tier 3 => Tier 3
   PL: Ranga 1 + ranga 3 + ranga 3 => ranga 3
1023. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_6_1] — tekst] 1등급 + 3등급 + 3등급 => 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_6_1].content
   (powtórzenie elementu 1022 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1024. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_7_0] — tekst] 2등급 + 2등급 + 2등급 => 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_7_0].content
   limit: do 120 znaków
   EN: Tier 2 + Tier 2 + Tier 2 => Tier 3
   PL: Ranga 2 + ranga 2 + ranga 2 => ranga 3
1025. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_7_1] — tekst] 2등급 + 2등급 + 2등급 => 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_7_1].content
   (powtórzenie elementu 1024 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1026. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_8_0] — tekst] 2등급 + 2등급 + 3등급 => 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_8_0].content
   limit: do 120 znaków
   EN: Tier 2 + Tier 2 + Tier 3 => Tier 3
   PL: Ranga 2 + ranga 2 + ranga 3 => ranga 3
1027. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_8_1] — tekst] 2등급 + 2등급 + 3등급 => 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_8_1].content
   limit: do 120 znaków
   EN: Tier 2 + Tier 2 + Tier 2 => Tier 3
   PL: Ranga 2 + ranga 2 + ranga 3 => ranga 3
1028. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_9_0] — tekst] 2등급 + 3등급 + 3등급 => 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_9_0].content
   limit: do 120 znaków
   EN: Tier 2 + Tier 3 + Tier 3 => Tier 3
   PL: Ranga 2 + ranga 3 + ranga 3 => ranga 3
1029. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_9_1] — tekst] 2등급 + 3등급 + 3등급 => <color=#f8c200>4등급</color>
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_9_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>
   EN: Tier 2 + Tier 3 + Tier 3 => <color=#f8c200>Tier 4</color>
   PL: Ranga 2 + ranga 3 + ranga 3 => <color=#f8c200>ranga 4</color>
1030. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_10_0] — tekst] 3등급 + 3등급 + 3등급 => 4등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_10_0].content
   limit: do 120 znaków
   EN: Tier 3 + Tier 3 + Tier 3 => Tier 4
   PL: Ranga 3 + ranga 3 + ranga 3 => ranga 4
1031. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_3_desc_10_1] — tekst] 3등급 + 3등급 + 3등급 => 4등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_3_desc_10_1].content
   (powtórzenie elementu 1030 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1032. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_desc_5] — tekst] 세 개의 E.G.O 기프트를 조합하는 경우, 예상되는 E.G.O 기프트의 키워드는 다음과 같습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_desc_5].content
   limit: do 120 znaków
   EN: The following are the E.G.O Gift Keyword forecasts when fusing 3 E.G.O Gifts together.
   PL: Przy łączeniu trzech E.G.O Gift przewidywane słowo kluczowe wyniku jest następujące.
1033. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_4_desc_1_0] — tekst] 재료로 사용되는 E.G.O 기프트 키워드 등장 확률이 각각 25%\n\n나머지 키워드 등장 확률 합계가 25%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_4_desc_1_0].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Rates for Keywords on the Ingredient E.G.O Gifts: 25% each\nCombined Rate for every other Keyword: 25%
   PL: Słowa kluczowe składników: po 25%\n\nPozostałe słowa kluczowe łącznie: 25%
1034. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_4_desc_1_1] — tekst] 재료로 사용되는 E.G.O 기프트(셋 중 키워드가 겹치는 두 개의 기프트) 키워드 등장 확률이 50%\n\n재료로 사용되는 E.G.O 기프트(셋 중 키워드가 겹치지 않는 기프트) 키워드 등장 확률이 25%\n\n나머지 키워드 등장 확률 합계가 25%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_4_desc_1_1].content
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Rate for the Keyword on the Ingredient E.G.O Gifts that share the Keyword: 50%\n\nRate for the Keyword on the Ingredient E.G.O Gift that doesn't share the Keyword: 25%\n\nCombined Rate for every other Keyword: 25%
   PL: Słowo kluczowe składników (dwa z trzech Gift, ze wspólnym słowem): 50%\n\nSłowo kluczowe składnika (trzeci Gift, z innym słowem): 25%\n\nPozostałe słowa kluczowe łącznie: 25%
1035. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_table_4_desc_1_2] — tekst] 재료로 사용되는 E.G.O 기프트 키워드 등장 확률이 75%\n\n나머지 키워드 등장 확률 합계가 25%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_table_4_desc_1_2].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Rate for Keyword on the Ingredient E.G.O Gifts: 75%\n\nCombined Rate for every other Keyword: 25%
   PL: Słowo kluczowe składników: 75%\n\nPozostałe słowa kluczowe łącznie: 25%
1036. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_desc_6] — tekst] ※ 단, 위 조건에 해당하는 E.G.O 기프트를 해당 합성 시점에서 더 이상 획득할 수 없는 경우에는 다른 등급 또는 키워드의 E.G.O 기프트를 획득할 수 있습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_desc_6].content
   limit: do 200 znaków
   EN: ※ However, if there are no more obtainable E.G.O Gifts fitting the above conditions, Gift Fusion may result in E.G.O Gifts of different Tiers or Keywords.
   PL: ※ Jeśli jednak w chwili fuzji nie można już zdobyć E.G.O Gift spełniającego powyższe warunki, możesz otrzymać E.G.O Gift innej rangi lub z innym słowem kluczowym.
1037. [Tryby lochów i Kolei Refrakcji [mirror_ego_gift_combine_guide_popup_title] — tekst] 합성 안내
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_ego_gift_combine_guide_popup_title].content
   limit: do 120 znaków
   EN: Fusion Guide
   PL: Zasady fuzji
1038. [Tryby lochów i Kolei Refrakcji [mirrordungeon_select_theme_pack_at_floor] — tekst] {0}층 테마팩 선택
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirrordungeon_select_theme_pack_at_floor].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Select Floor {0} Theme Pack
   PL: Wybór Theme Packa - piętro {0}
1039. [Tryby lochów i Kolei Refrakcji [mirrordungeon_ego_gift_appear_rate_up] — tekst] 등장 확률 업
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirrordungeon_ego_gift_appear_rate_up].content
   limit: do 120 znaków
   EN: Rate Up
   PL: Większa szansa
1040. [Tryby lochów i Kolei Refrakcji [mirrordungeon_ego_gift_appearable] — tekst] 등장 가능
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirrordungeon_ego_gift_appearable].content
   limit: do 120 znaków
   EN: Featured
   PL: Może się pojawić
1041. [Tryby lochów i Kolei Refrakcji [mirrordungeon_selected_floor_theme_label] — tekst] 선택 층 테마
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirrordungeon_selected_floor_theme_label].content
   limit: do 120 znaków
   EN: Selected Floor Theme
   PL: Wybrany motyw piętra
1042. [Tryby lochów i Kolei Refrakcji [mirrordungeon_ego_gift_sort_by_tier] — tekst] 등급 순
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirrordungeon_ego_gift_sort_by_tier].content
   limit: do 120 znaków
   EN: By Tier
   PL: Według rangi
1043. [Tryby lochów i Kolei Refrakcji [mirrordungeon_ego_gift_sort_by_keyword] — tekst] 키워드 순
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirrordungeon_ego_gift_sort_by_keyword].content
   limit: do 120 znaków
   EN: By Keyword
   PL: Według słowa kluczowego
1044. [Tryby lochów i Kolei Refrakcji [side_content_cannot_acquire_specific_ego_gift] — tekst] 현재 층 테마에서 획득할 수 있는 {0}등급 E.G.O 기프트가 없습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=side_content_cannot_acquire_specific_ego_gift].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: There are no Tier {0} E.G.O Gifts obtainable from your current Floor Theme.
   PL: W obecnym motywie piętra nie ma do zdobycia E.G.O Gift rangi {0}.
1045. [Tryby lochów i Kolei Refrakcji [side_content_free_refresh] — tekst] [신상품 팜플렛] 효과 발동\n새로 고침 비용 반환
   źródło: MirrorDungeonUI_4.json :: dataList[id=side_content_free_refresh].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [New Release Pamphlet] Buff Activated\nRefresh Cost Refunded
   PL: Efekt [Broszura o nowościach]\nZwrot kosztu odświeżenia
1046. [Tryby lochów i Kolei Refrakcji [side_content_egogift_free_upgrade] — tekst] [리베이트 토큰] 효과 발동\n강화 비용 반환
   źródło: MirrorDungeonUI_4.json :: dataList[id=side_content_egogift_free_upgrade].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Rebate Token] Buff Activated\nEnhancement Cost Refunded
   PL: Efekt [Żeton rabatowy]\nZwrot kosztu wzmocnienia
1047. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_finished_panel_floor_theme] — tekst] 층 테마
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_finished_panel_floor_theme].content
   limit: do 120 znaków
   EN: Floor Theme
   PL: Motyw piętra
1048. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_finished_panel_battle_reward] — tekst] 전투 보상카드
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_finished_panel_battle_reward].content
   limit: do 120 znaków
   EN: Encounter Reward Cards
   PL: Karty nagród za walkę
1049. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_finished_panel_used] — tekst] 소모 별빛
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_finished_panel_used].content
   limit: do 120 znaków
   EN: Starlight Cost
   PL: Zużyte Światło Gwiazd
1050. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_appeared_ego_gift] — tekst] 등장 E.G.O 기프트 목록
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_appeared_ego_gift].content
   limit: do 120 znaków
   EN: Featured E.G.O Gifts
   PL: Lista występujących E.G.O Gift
1051. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_select_theme_drag] — tekst] 드래그
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_select_theme_drag].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Select a Pack\nAnd Pull
   PL: Przeciągnij
1052. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_cannot_acquired_ego_gift] — tekst] E.G.O 기프트 획득 실패
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_cannot_acquired_ego_gift].content
   limit: do 120 znaków
   EN: Did Not Gain an E.G.O Gift
   PL: Nie zdobyto E.G.O Gift
1053. [Tryby lochów i Kolei Refrakcji [simulation_difficulty_short] — tekst] 시뮬레이션
   źródło: MirrorDungeonUI_4.json :: dataList[id=simulation_difficulty_short].content
   limit: do 120 znaków
   EN: Simulation
   PL: Symulacja
1054. [Tryby lochów i Kolei Refrakcji [ritournelle_difficulty_short] — tekst] 리토르넬로
   źródło: MirrorDungeonUI_4.json :: dataList[id=ritournelle_difficulty_short].content
   limit: do 120 znaków
   EN: Ritornello
   PL: Ritornello
1055. [Tryby lochów i Kolei Refrakcji [easy_difficulty_simple] — tekst] 쉬움
   źródło: MirrorDungeonUI_4.json :: dataList[id=easy_difficulty_simple].content
   limit: do 120 znaków
   EN: Easy
   PL: Łatwy
1056. [Tryby lochów i Kolei Refrakcji [refresh_shop_item_by_chip_warning] — tekst] 별빛을 소모하여 새로 고침을 진행하시겠습니까?\n\n<size=70%>※「별빛 새로 고침」은 <color=#990000>입장 시 보유한 별빛</color>과 <color=#990000>\n던전 진행 중에 획득한 별빛</color>을 소모하여 진행할 수\n있습니다. 단, 이를 초과하여 별빛을 소모할 수 없습니다.</size>\n\n<size=85%>입장 시 보유한 별빛 : {0}</size>
   źródło: MirrorDungeonUI_4.json :: dataList[id=refresh_shop_item_by_chip_warning].content
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: <size=70%>, <color=#990000>, </color>, </size>, <size=85%>, {0}, \n
   EN: Consume Starlight to Refresh?\n\n<size=70%>※「Starlight Refresh」 uses <color=#990000>Starlight owned at the start of the Dungeon</color> and <color=#990000>any Starlight obtained during the Dungeon run</color>.\nHowever, you cannot spend more Starlight than what you have.</size>\n\n<size=85%>Starlight owned at the start of the Dungeon: {0}</size>
   PL: Zużyć Światło Gwiazd na odświeżenie?\n\n<size=70%>※ “Gwiezdne odświeżenie” zużywa <color=#990000>Światło Gwiazd posiadane na wejściu</color> i <color=#990000>\nŚwiatło Gwiazd zdobyte w trakcie lochu</color>.\nNie można jednak wydać więcej, niż się posiada.</size>\n\n<size=85%>Światło Gwiazd na wejściu: {0}</size>
1057. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_theme_ego_gift_popup_valid_atk] — tekst] 유효 속성
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_theme_ego_gift_popup_valid_atk].content
   limit: do 120 znaków
   EN: Effective Affinities
   PL: Skuteczne typy
1058. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_shop_keyword_refresh] — tekst] 키워드 새로고침
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_shop_keyword_refresh].content
   limit: do 120 znaków
   EN: Keyword Refresh
   PL: Odświeżenie słowa kluczowego
1059. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_shop_refresh_by_chip] — tekst] 별빛 새로고침
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_shop_refresh_by_chip].content
   limit: do 120 znaków
   EN: Starlight Refresh
   PL: Gwiezdne odświeżenie
1060. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_shop_keyword_refresh_popup_title] — tekst] 상점-키워드 새로고침
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_shop_keyword_refresh_popup_title].content
   limit: do 120 znaków
   EN: Shop - Keyword Refresh
   PL: Sklep - odświeżenie słowa kluczowego
1061. [Tryby lochów i Kolei Refrakcji [mirror_dungeon_shop_keyword_refresh_popup_desc] — tekst] 선택한 키워드의 E.G.O 기프트가 등장할 확률이 크게 증가합니다.\n{0} 코스트를 사용하여 키워드 새로고침을 진행하시겠습니까?
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_dungeon_shop_keyword_refresh_popup_desc].content
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: 'Keyword Refresh' to raise the chances of getting E.G.O Gifts of the selected Keyword category in the Shop.\nSpend {0} Cost to Keyword Refresh?
   PL: Szansa na E.G.O Gift z wybranym słowem kluczowym znacznie wzrośnie.\nZużyć {0} Cost na odświeżenie słowa kluczowego?
1062. [Tryby lochów i Kolei Refrakcji [ego_gift_combine_ui_plz_select_keyword] — tekst] 키워드를 선택해주세요.
   źródło: MirrorDungeonUI_4.json :: dataList[id=ego_gift_combine_ui_plz_select_keyword].content
   limit: do 120 znaków
   EN: Select a Keyword.
   PL: Wybierz słowo kluczowe.
1063. [Tryby lochów i Kolei Refrakcji [ego_gift_select_keyword_ui_title] — tekst] 합성 - 키워드 선택
   źródło: MirrorDungeonUI_4.json :: dataList[id=ego_gift_select_keyword_ui_title].content
   limit: do 120 znaków
   EN: Fusion - Keyword Selection
   PL: Fuzja - wybór słowa kluczowego
1064. [Tryby lochów i Kolei Refrakcji [ego_gift_select_keyword_ui_desc] — tekst] 원하는 키워드를 선택해주세요.
   źródło: MirrorDungeonUI_4.json :: dataList[id=ego_gift_select_keyword_ui_desc].content
   limit: do 120 znaków
   EN: Please choose a Keyword you want to Fuse into.
   PL: Wybierz pożądane słowo kluczowe.
1065. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_desc_1] — tekst] <합성 - 키워드 선택> 창에서 키워드를 설정하였다면, 예상되는 E.G.O 기프트의 키워드는 다음과 같습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_desc_1].content
   limit: do 190 znaków
   EN: The following is the E.G.O Gift Keyword forecast once you've selected the Keyword you want to Fuse into in the <Fusion - Keyword Selection> screen.
   PL: Po ustawieniu słowa kluczowego w oknie <Fuzja - wybór słowa kluczowego> przewidywane słowo kluczowe E.G.O Gift jest następujące.
1066. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_1_col_1_title] — tekst] 합성 재료로 사용하는 E.G.O 기프트의 수량
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_1_col_1_title].content
   limit: do 120 znaków
   EN: Number of ingredient E.G.O Gifts used for Fusion
   PL: Liczba E.G.O Gift użytych jako składniki
1067. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_1_col_2_title] — tekst] 설정한 키워드 등장 확률
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_1_col_2_title].content
   limit: do 120 znaków
   EN: Rates for an E.G.O Gift with your selected Keyword
   PL: Szansa na ustawione słowo kluczowe
1068. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_1_desc_1_0] — tekst] 2개
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_1_desc_1_0].content
   limit: do 120 znaków
   EN: 2 Gifts
   PL: 2 szt.
1069. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_1_desc_1_1] — tekst] 60%
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_1_desc_1_1].content
   limit: do 120 znaków
   EN: 60%
   PL: 60%
1070. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_1_desc_2_0] — tekst] 3개
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_1_desc_2_0].content
   limit: do 120 znaków
   EN: 3 Gifts
   PL: 3 szt.
1071. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_1_desc_2_1] — tekst] 90%
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_1_desc_2_1].content
   limit: do 120 znaków
   EN: 90%
   PL: 90%
1072. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_diffrent_keyword_notice] — tekst] ※ 재료로 사용되는 E.G.O 기프트의 키워드는 결과물의 키워드에 별도의 영향을 주지 않습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_diffrent_keyword_notice].content
   limit: do 120 znaków
   EN: ※ Keywords on the ingredient E.G.O Gifts do not affect the outcome of the Fusion.
   PL: ※ Słowa kluczowe składników nie mają osobnego wpływu na słowo kluczowe wyniku.
1073. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_desc_2] — tekst] 두 개의 E.G.O 기프트를 조합하는 경우, E.G.O 기프트의 단계는 최대 3등급까지 획득할 수 있으며, 예상되는 E.G.O 기프트 단계는 다음과 같습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_desc_2].content
   limit: do 220 znaków
   EN: The following are the E.G.O Gift Tier forecasts when fusing 2 E.G.O Gifts. Please note that you can receive up to Tier 3 E.G.O Gifts when fusing 2 E.G.O Gifts together.
   PL: Przy łączeniu dwóch E.G.O Gift można zdobyć najwyżej rangę 3. Przewidywane rangi są następujące.
1074. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_2_col_1_title] — tekst] 재료로 사용한 E.G.O 기프트의 등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_2_col_1_title].content
   limit: do 120 znaków
   EN: Ingredient E.G.O Gift Tiers
   PL: Rangi użytych E.G.O Gift
1075. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_2_col_2_title] — tekst] 예상되는 E.G.O 기프트 단계
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_2_col_2_title].content
   limit: do 120 znaków
   EN: E.G.O Gift Tier Forecast
   PL: Przewidywana ranga E.G.O Gift
1076. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_2_desc_1_0] — tekst] 1등급 + 1등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_2_desc_1_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 1
   PL: Ranga 1 + ranga 1
1077. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_2_desc_2_0] — tekst] 1등급 + 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_2_desc_2_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 2
   PL: Ranga 1 + ranga 2
1078. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_2_desc_3_0] — tekst] 1등급 + 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_2_desc_3_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 3
   PL: Ranga 1 + ranga 3
1079. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_2_desc_4_0] — tekst] 2등급 + 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_2_desc_4_0].content
   limit: do 120 znaków
   EN: Tier 2 + Tier 2
   PL: Ranga 2 + ranga 2
1080. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_2_desc_5_0] — tekst] 2등급 + 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_2_desc_5_0].content
   limit: do 120 znaków
   EN: Tier 2 + Tier 3
   PL: Ranga 2 + ranga 3
1081. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_2_desc_6_0] — tekst] 3등급 + 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_2_desc_6_0].content
   limit: do 120 znaków
   EN: Tier 3 + Tier 3
   PL: Ranga 3 + ranga 3
1082. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_desc_3] — tekst] 세 개의 E.G.O 기프트를 조합하는 경우, E.G.O 기프트의 단계는 최대 4등급까지 획득할 수 있으며, 예상되는 E.G.O 기프트 단계는 다음과 같습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_desc_3].content
   limit: do 220 znaków
   EN: The following are the E.G.O Gift Tier forecasts when fusing 3 E.G.O Gifts. Please note that you can receive up to Tier 4 E.G.O Gifts when fusing 3 E.G.O Gifts together.
   PL: Przy łączeniu trzech E.G.O Gift można zdobyć najwyżej rangę 4. Przewidywane rangi są następujące.
1083. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_col_1_title] — tekst] 서로 키워드가 다른 경우
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_col_1_title].content
   (powtórzenie elementu 993 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1084. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_col_2_title] — tekst] 예상되는 E.G.O 기프트 단계
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_col_2_title].content
   (powtórzenie elementu 1075 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1085. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_desc_1_0] — tekst] 1등급 + 1등급 + 1등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_desc_1_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 1 + Tier 1
   PL: Ranga 1 + ranga 1 + ranga 1
1086. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_desc_2_0] — tekst] 1등급 + 1등급 + 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_desc_2_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 1 + Tier 2
   PL: Ranga 1 + ranga 1 + ranga 2
1087. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_desc_3_0] — tekst] 1등급 + 1등급 + 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_desc_3_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 1 + Tier 3
   PL: Ranga 1 + ranga 1 + ranga 3
1088. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_desc_4_0] — tekst] 1등급 + 2등급 + 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_desc_4_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 2 + Tier 2
   PL: Ranga 1 + ranga 2 + ranga 2
1089. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_desc_5_0] — tekst] 1등급 + 2등급 + 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_desc_5_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 2 + Tier 3
   PL: Ranga 1 + ranga 2 + ranga 3
1090. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_desc_6_0] — tekst] 1등급 + 3등급 + 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_desc_6_0].content
   limit: do 120 znaków
   EN: Tier 1 + Tier 3 + Tier 3
   PL: Ranga 1 + ranga 3 + ranga 3
1091. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_desc_7_0] — tekst] 2등급 + 2등급 + 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_desc_7_0].content
   limit: do 120 znaków
   EN: Tier 2 + Tier 2 + Tier 2
   PL: Ranga 2 + ranga 2 + ranga 2
1092. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_desc_8_0] — tekst] 2등급 + 2등급 + 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_desc_8_0].content
   limit: do 120 znaków
   EN: Tier 2 + Tier 2 + Tier 3
   PL: Ranga 2 + ranga 2 + ranga 3
1093. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_desc_9_0] — tekst] 2등급 + 3등급 + 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_desc_9_0].content
   limit: do 120 znaków
   EN: Tier 2 + Tier 3 + Tier 3
   PL: Ranga 2 + ranga 3 + ranga 3
1094. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_table_3_desc_10_0] — tekst] 3등급 + 3등급 + 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_table_3_desc_10_0].content
   limit: do 120 znaków
   EN: Tier 3 + Tier 3 + Tier 3
   PL: Ranga 3 + ranga 3 + ranga 3
1095. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_tier_1] — tekst] 1등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_tier_1].content
   limit: do 120 znaków
   EN: Tier 1
   PL: Ranga 1
1096. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_tier_2] — tekst] 2등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_tier_2].content
   limit: do 120 znaków
   EN: Tier 2
   PL: Ranga 2
1097. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_tier_3] — tekst] 3등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_tier_3].content
   limit: do 120 znaków
   EN: Tier 3
   PL: Ranga 3
1098. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_tier_4] — tekst] 4등급
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_tier_4].content
   limit: do 120 znaków
   EN: Tier 4
   PL: Ranga 4
1099. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_desc_4] — tekst] 단, 해당 등급의 선택한 키워드 E.G.O 기프트를 전부 획득하였거나 현재 층의 선택지, 보스 클리어 시 등장하는 E.G.O 기프트에 이미 배정되어 획득할 수 없는 경우에는 <u><b>해당 등급 기프트 중 선택하지 않은 키워드의 E.G.O 기프트를 획득</u></b>할 수 있습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_desc_4].content
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: <u>, <b>, </u>, </b>
   EN: However, if you have already acquired every single E.G.O Gift in the above Keyword & Tier combination, or if those E.G.O Gifts have already been assigned to Mirror Dungeon Events or the Boss Rewards of this Floor, then <u><b>you might acquire an E.G.O Gift of a different Tier or a Keyword category</u></b> from the chart listed above.
   PL: Jeśli jednak zdobyto już wszystkie E.G.O Gift wybranego słowa kluczowego z danej rangi albo są już przypisane do wyborów na obecnym piętrze lub nagród za bossa i nie można ich zdobyć, możesz <u><b>otrzymać E.G.O Gift tej rangi z innym, niewybranym słowem kluczowym</b></u>.
1100. [Tryby lochów i Kolei Refrakcji [new_ego_gift_combine_guide_desc_5] — tekst] 만약 키워드 관계 없이 해당 등급의 E.G.O 기프트를 전부 획득하였거나 앞서 설명한 내용으로 인해 추가로 획득할 수 없는 경우에는 <u><b>합성을 진행할 수 없습니다.</u></b>
   źródło: MirrorDungeonUI_4.json :: dataList[id=new_ego_gift_combine_guide_desc_5].content
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <u>, <b>, </u>, </b>
   EN: If you have already acquired all E.G.O Gifts in the corresponding Tier or are unable to obtain them due to the aforementioned reasons, then <u><b>you cannot proceed with the Fusion</u></b>.
   PL: Jeśli zaś zdobyto wszystkie E.G.O Gift danej rangi bez względu na słowo kluczowe albo z powyższych powodów nie można zdobyć kolejnych, <u><b>fuzji nie można przeprowadzić.</b></u>
1101. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_popup_title] — tekst] 전투 보상 카드 안내
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_popup_title].content
   limit: do 120 znaków
   EN: Encounter Reward Cards Guide
   PL: Karty nagród za walkę - zasady
1102. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_text_1] — tekst] 전투 클리어 시, 거울 던전 난이도와 진행 중인 층에 따라 전투 보상 카드를 획득할 수 있습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_text_1].content
   limit: do 260 znaków
   EN: You may have a chance to obtain an Encounter Reward Card upon clearing an Encounter. Variables such as Mirror Dungeon Difficulty and your Current floor affect which Encounter Reward Cards you can get.
   PL: Po wygranej walce można zdobyć kartę nagrody, zależnie od poziomu trudności Lochu Lustra i bieżącego piętra.
1103. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_text_2] — tekst] 전투 보상 카드의 등장 확률은 다음과 같습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_text_2].content
   limit: do 120 znaków
   EN: The following are the appearance rates for the Encounter Reward Cards.
   PL: Szanse na pojawienie się kart nagród za walkę są następujące.
1104. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_0_1] — tekst] 거울 던전 시뮬레이션
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_0_1].content
   limit: do 120 znaków
   EN: Mirror Dungeon Simulation
   PL: Loch Lustra: Symulacja
1105. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_0_2] — tekst] 거울 던전 리토르넬로
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_0_2].content
   limit: do 120 znaków
   EN: Mirror Dungeon Ritornello
   PL: Loch Lustra: Ritornello
1106. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_1_0] — tekst] 1층
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_1_0].content
   limit: do 120 znaków
   EN: Floor 1
   PL: Piętro 1
1107. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_1_1] — tekst] 일반 전투 : 7.5%\n집중 전투 : -\n정예 전투 : -\n보스 전투 : 100%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_1_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Regular Encounter : 7.5%\nFocused Encounter : -\nElite Encounter : -\nBoss Encounter : 100%
   PL: Zwykła walka: 7,5%\nSkupiona walka: -\nWalka elitarna: -\nWalka z bossem: 100%
1108. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_1_2] — tekst] 일반 전투 : 7.5%\n집중 전투 : -\n정예 전투 : -\n보스 전투 : 100%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_1_2].content
   (powtórzenie elementu 1107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1109. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_2_0] — tekst] 2층
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_2_0].content
   limit: do 120 znaków
   EN: Floor 2
   PL: Piętro 2
1110. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_2_1] — tekst] 일반 전투 : 10%\n집중 전투 : 20%\n정예 전투 : 33%\n보스 전투 : 100%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_2_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Regular Encounter : 10%\nFocused Encounter : 20%\nElite Encounter : 33%\nBoss Encounter : 100%
   PL: Zwykła walka: 10%\nSkupiona walka: 20%\nWalka elitarna: 33%\nWalka z bossem: 100%
1111. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_2_2] — tekst] 일반 전투 : 10%\n집중 전투 : 20%\n정예 전투 : 33%\n보스 전투 : 100%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_2_2].content
   (powtórzenie elementu 1110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1112. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_3_0] — tekst] 3층
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_3_0].content
   limit: do 120 znaków
   EN: Floor 3
   PL: Piętro 3
1113. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_3_1] — tekst] 일반 전투 : 10%\n집중 전투 : 20%\n정예 전투 : 33%\n보스 전투 : 100%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_3_1].content
   (powtórzenie elementu 1110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1114. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_3_2] — tekst] 일반 전투 : 10%\n집중 전투 : 20%\n정예 전투 : 33%\n보스 전투 : 100%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_3_2].content
   (powtórzenie elementu 1110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1115. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_4_0] — tekst] 4층
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_4_0].content
   limit: do 120 znaków
   EN: Floor 4
   PL: Piętro 4
1116. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_4_1] — tekst] 일반 전투 : 12.5%\n집중 전투 : 25%\n정예 전투 : 50%\n보스 전투 : -
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_4_1].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Regular Encounter : 12.5%\nFocused Encounter : 25%\nElite Encounter : 50%\nBoss Encounter : -
   PL: Zwykła walka: 12,5%\nSkupiona walka: 25%\nWalka elitarna: 50%\nWalka z bossem: -
1117. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_4_2] — tekst] 일반 전투 : 12.5%\n집중 전투 : 25%\n정예 전투 : 50%\n보스 전투 : 100%
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_4_2].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Regular Encounter : 12.5%\nFocused Encounter : 25%\nElite Encounter : 50%\nBoss Encounter : 100%
   PL: Zwykła walka: 12,5%\nSkupiona walka: 25%\nWalka elitarna: 50%\nWalka z bossem: 100%
1118. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_5_0] — tekst] 5층 이후
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_5_0].content
   limit: do 120 znaków
   EN: Floor 5+
   PL: Od 5. piętra
1119. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_5_1] — tekst] -
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_5_1].content
   limit: do 120 znaków
   EN: -
   PL: -
1120. [Tryby lochów i Kolei Refrakcji [mirror_battle_reward_card_guide_table_1_desc_5_2] — tekst] 일반 전투 : 12.5%\n집중 전투 : 25%\n정예 전투 : 50%\n보스 전투 : -
   źródło: MirrorDungeonUI_4.json :: dataList[id=mirror_battle_reward_card_guide_table_1_desc_5_2].content
   (powtórzenie elementu 1116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1121. [Tryby lochów i Kolei Refrakcji [expected_result] — tekst] 예상 결과
   źródło: MirrorDungeonUI_4.json :: dataList[id=expected_result].content
   limit: do 120 znaków
   EN: Forecasts
   PL: Przewidywany wynik
1122. [Tryby lochów i Kolei Refrakcji [confirmed] — tekst] 확정
   źródło: MirrorDungeonUI_4.json :: dataList[id=confirmed].content
   limit: do 120 znaków
   EN: Guaranteed
   PL: Pewne
1123. [Tryby lochów i Kolei Refrakcji [combine_tooltip_title] — tekst] 다음 상황일 때, 합성 결과로 나오는 E.G.O 기프트가 기존 합성 공식을 따르지 않을 수 있습니다. 이러한 경우에는 예상 키워드가 ?(무작위)로 표시됩니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=combine_tooltip_title].content
   limit: do 240 znaków
   EN: The following are the circumstances in which the resulting E.G.O Gift from the Fusion won't match the Fusion Forecasts. In such cases, Keyword Forecast will be marked as "?(Random)".
   PL: W poniższych sytuacjach E.G.O Gift z fuzji może nie odpowiadać zwykłym zasadom. Przewidywane słowo kluczowe jest wtedy oznaczone jako ? (losowe).
1124. [Tryby lochów i Kolei Refrakcji [combine_tooltip_desc1] — tekst] 선택한 키워드의 해당 등급 E.G.O 기프트를 전부 획득하였을 경우
   źródło: MirrorDungeonUI_4.json :: dataList[id=combine_tooltip_desc1].content
   limit: do 140 znaków
   EN: When every available E.G.O Gift in the selected Keyword category & forecasted Tier has already been obtained
   PL: Zdobyto już wszystkie E.G.O Gift wybranego słowa kluczowego z danej rangi
1125. [Tryby lochów i Kolei Refrakcji [combine_tooltip_desc2] — tekst] 선택한 키워드의 해당 등급 E.G.O 기프트가 현재 층의 선택지, 보스 클리어 시 등장하는 E.G.O 기프트에 이미 배정된 경우 (다음 층에서 획득 가능)
   źródło: MirrorDungeonUI_4.json :: dataList[id=combine_tooltip_desc2].content
   limit: do 260 znaków
   EN: When E.G.O Gifts of the selected Keyword category & the forecasted Tier have all been assigned to that Floor's Mirror Dungeon Events or Boss Encounter Reward pool (Can be obtained in the next Floor)
   PL: E.G.O Gift wybranego słowa kluczowego z danej rangi są już przypisane do wyborów na obecnym piętrze lub nagród za bossa (można je zdobyć na następnym piętrze)
1126. [Tryby lochów i Kolei Refrakcji [combine_tooltip_notice] — tekst] 예상 결과로 나올 수 있는 등급의 E.G.O 기프트를 전부 획득한 경우에는 합성을 진행할 수 없습니다.
   źródło: MirrorDungeonUI_4.json :: dataList[id=combine_tooltip_notice].content
   limit: do 130 znaków
   EN: You cannot continue with the Fusion if you have collected every E.G.O Gift in the forecasted Tier.
   PL: Gdy zdobyto już wszystkie E.G.O Gift z rang możliwych jako wynik, fuzji nie można przeprowadzić.
