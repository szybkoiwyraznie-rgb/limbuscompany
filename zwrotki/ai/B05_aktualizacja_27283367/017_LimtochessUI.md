# Zwrotka AI B05 — Aktualizacja 27283367: nowe i zmienione teksty

Plik roboczy AI: wpisz przekład w liniach `PL:` (z koreańskiego, EN jako odniesienie); nie zmieniaj pozostałych linii. Gotowy plik → `zwrotki/ai/<ID>_<slug>/` → rejestr `zwrotki/REJESTR.json` → `python tools/rebuild_store.py --write`.

Rodzina plików: `LimtochessUI` · elementów: 108

1. [AI · content] 가한 피해량
   źródło: LimtochessUI.json :: dataList[id=limtochess_battle_dealmeter_title].content
   limit: do 120 znaków
   EN: Damage Tally
   PL: Zadane obrażenia


2. [AI · content] 나가기
   źródło: LimtochessUI.json :: dataList[id=limtochess_battleprep_exit].content
   limit: do 120 znaków
   EN: Exit
   PL: Wyjdź


3. [AI · content] SEASON {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_card_season].content
   limit: do 120 znaków
   EN: SEASON {0}
   PL: SEZON {0}


4. [AI · content] 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_kept_equip].content
   limit: do 120 znaków
   EN: Equip
   PL: Wyposaż


5. [AI · content] 보관
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_kept_store].content
   limit: do 120 znaków
   EN: Store
   PL: Schowaj


6. [AI · content] {0}의 E.G.O를 교체하시겠습니까?\n· 교체하기 : {1} '{2}' · '{3}' → E.G.O 범용 조각 {4}개\n· 조각으로 받기 : {1} '{3}' · '{2}' → E.G.O 범용 조각 {4}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_choice_desc].content
   limit: do 150 znaków
   EN: Replace {0}'s E.G.O?\n · Replacing: {1} "{2}", convert "{3}" into {4} Universal E.G.O Sliver(s)\n · Receive
   PL: Wymienić E.G.O Grzesznika {0}?\n· Wymień: {1} „{2}” · „{3}” → Okruchy Uniw. E.G.O: {4}\n· Weź Okruchy: {1} „{3}” · „{2}” → Okruchy Uniw. E.G.O: {4}


7. [AI · content] {0}의 E.G.O를 교체하시겠습니까?\n어느 쪽을 골라도 E.G.O 범용 조각 {1}개를 받습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_fragment_desc].content
   limit: do 120 znaków
   EN: Replace {0}'s E.G.O?\nYou will receive {1} Univ. E.G.O Sliver(s) regardless of your choice.
   PL: Wymienić E.G.O Grzesznika {0}?\nNiezależnie od wyboru otrzymasz {1} Okruchów Uniwersalnych E.G.O.


8. [AI · content] {0}의 E.G.O를 교체하시겠습니까?\n· 교체하기 : {1} '{2}' · '{3}' → E.G.O 범용 조각 {4}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_pack_desc].content
   limit: do 130 znaków
   EN: Replace {0}'s E.G.O?\n · Replacing: {1} "{2}", convert "{3}" into {4} Universal E.G.O Sliver(s)
   PL: Wymienić E.G.O Grzesznika {0}?\n· Wymień: {1} „{2}” · „{3}” → Okruchy Uniwersalne E.G.O: {4}


9. [AI · content] 교체하기
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_ego_swap_replace].content
   limit: do 120 znaków
   EN: Replace
   PL: Wymień


10. [AI · content] 교체
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_replace_accept].content
   limit: do 120 znaków
   EN: Replace
   PL: Wymiana


11. [AI · content] 취소
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_replace_decline].content ; dataList[id=limtochess_confirm_ego_swap_keep].content ; dataList[id=limtochess_egogrowth_cancel].content
   limit: do 120 znaków
   EN: Cancel
   PL: Anuluj


12. [AI · content] 사용할 수 있는 범용 조각이 남았습니다.\n휴식 보상을 받으면 휴식이 끝나 더 사용할 수 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_confirm_reward_rest_generic].content
   limit: do 180 znaków
   EN: You still have Universal Sliver(s) to spend.\nClaiming a Respite reward ends to respite, so you won't be able to spend them here afterward.
   PL: Masz jeszcze Okruchy Uniwersalne do wydania.\nOdebranie nagrody Wytchnienia kończy je — potem już ich tu nie wydasz.


13. [AI · content] 사완이 없고 다음 턴에 얻을 예정도 없을 때, 스킬 1을 사용할 차례에 수비 사용
   źródło: LimtochessUI.json :: dataList[id=limtochess_defense_identity_condition_10516].content
   limit: do 150 znaków
   EN: Use a Defense Skill in place of Skill 1 if this unit does not have Serpent Arm and is not set to gain it next turn
   PL: Użyj Umiejętności obrony zamiast Umiejętności 1, gdy nie masz Wężowego Ramienia i nie zdobędziesz go w następnej turze


14. [AI · content] 고르지 않은 E.G.O는 E.G.O 범용 조각으로 받습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ego_choice_warning_fragment].content
   limit: do 120 znaków
   EN: Unselected E.G.O will be obtained as Univ. E.G.O Sliver(s).
   PL: Niewybrane E.G.O otrzymasz jako Okruchy Uniwersalne E.G.O.


15. [AI · content] 수감자 선택으로
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_back].content
   limit: do 120 znaków
   EN: To Sinner Selection
   PL: Do wyboru Grzesznika


16. [AI · content] 닫기
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_close].content
   limit: do 120 znaków
   EN: Close
   PL: Zamknij


17. [AI · content] 환상 해석
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_confirm].content
   limit: do 120 znaków
   EN: Threadspin
   PL: Interpretacja Anomalii


18. [AI · content] 현재 편성 확인
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_current_deck].content
   limit: do 120 znaków
   EN: Review Current Team
   PL: Sprawdź obecny skład


19. [AI · content] 장착한 E.G.O를 골라 E.G.O 범용 조각으로 환상 해석 단계를 올립니다. 올린 단계는 이번 구축에서만 유지됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_desc].content
   limit: do 210 znaków
   EN: Select an equipped E.G.O and use Universal E.G.O Slivers to Threadspin it to a higher Tier.\nThreadspun Tier will last only for the duration of this Schemacraft run.
   PL: Wybierz wyposażone E.G.O i podnieś jego Stopień Interpretacji Anomalii za Okruchy Uniwersalne E.G.O. Podniesiony stopień obowiązuje tylko w tej Konstrukcji.


20. [AI · content] E.G.O 환상해석을 진행할 수감자를 선택해 주세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_desc_sinner].content
   limit: do 120 znaków
   EN: Select a Sinner for E.G.O Threadspin.
   PL: Wybierz Grzesznika do Interpretacji Anomalii E.G.O.


21. [AI · content] 장착하거나 보관 중인 E.G.O를 골라 E.G.O 범용 조각으로 환상 해석 단계를 올립니다. 보관 중인 E.G.O는 그 수감자를 영입하면 올린 단계로 장착됩니다. 올린 단계는 이번 구축에서만 유지됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_desc_stored].content
   limit: do 330 znaków
   EN: Select an equipped or stored E.G.O, and use Universal E.G.O Slivers to Threadspin it to a higher Tier. Upon recruitment, the respective Sinner will equip the E.G.O at the Threadspun Tier.\nThreadspun Tier will last only for the duration of this Schemacraft run.
   PL: Wybierz wyposażone lub schowane E.G.O i podnieś jego Stopień Interpretacji Anomalii za Okruchy Uniwersalne E.G.O. Schowane E.G.O zostanie wyposażone na podniesionym stopniu po werbunku tego Grzesznika. Podniesiony stopień obowiązuje tylko w tej Konstrukcji.


22. [AI · content] 이미 최고 단계입니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_notice_max].content
   limit: do 120 znaków
   EN: Already at max Threadspin.
   PL: To już najwyższy stopień.


23. [AI · content] E.G.O 범용 조각이 부족합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_notice_short].content
   limit: do 120 znaków
   EN: Not enough Universal E.G.O Slivers.
   PL: Za mało Okruchów Uniwersalnych E.G.O.


24. [AI · content] 확인
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_ok].content
   limit: do 120 znaków
   EN: Confirm
   PL: Potwierdź


25. [AI · content] {0}의 E.G.O 환상해석을 진행합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_sinner_head].content
   limit: do 120 znaków
   EN: Threadspin {0}'s E.G.O.
   PL: Interpretacja Anomalii E.G.O: {0}.


26. [AI · content] 환상 해석 {0}단계 ▶ {1}단계
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_slot_change].content
   limit: do 120 znaków
   EN: T.Spin {0} ▶ T. Spin {1}
   PL: Interpretacja Anomalii {0} ▶ {1}


27. [AI · content] E.G.O 범용 조각 {0}개 필요
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_slot_cost].content
   limit: do 120 znaków
   EN: Need {0} Univ. E.G.O Sliver(s)
   PL: Potrzeba Okruchów Uniwersalnych E.G.O: {0}


28. [AI · content] E.G.O 범용 조각 {0}개 필요 (부족)
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_slot_cost_short].content
   limit: do 120 znaków
   EN: Need {0} Univ. E.G.O Sliver(s) (insufficient)
   PL: Potrzeba Okruchów Uniwersalnych E.G.O: {0} (za mało)


29. [AI · content] 환상 해석 {0}단계 (최고 단계)
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_slot_max].content
   limit: do 120 znaków
   EN: T.Spin {0} (Max)
   PL: Interpretacja Anomalii {0} (maks.)


30. [AI · content] {0} · 보관 중
   źródło: LimtochessUI.json :: dataList[id=limtochess_egogrowth_slot_stored].content
   limit: do 120 znaków
   EN: {0} · Stored
   PL: {0} · w schowku


31. [AI · content] 보유 범용 조각
   źródło: LimtochessUI.json :: dataList[id=limtochess_elite_fragments_label_generic].content
   limit: do 120 znaków
   EN: Univ. Slivers
   PL: Posiadane Okruchy Uniwersalne


32. [AI · content] 수감자 1명을 고르고, 해당 수감자의 무작위 E.G.O 최대 {0}개 중 1개 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_ego_any_sinner_pick].content
   limit: do 130 znaków
   EN: Select a Sinner. Then, from up to {0} randomly selected E.G.O of the Sinner, select one to equip.
   PL: Wybierz 1 Grzesznika i wyposaż go w 1 z maks. {0} jego losowych E.G.O


33. [AI · content] 편성된 인격 1명을 고르고, 그 인격에 맞는 E.G.O 최대 {0}개 중 1개 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_effect_ego_sinner_pick].content
   limit: do 140 znaków
   EN: Select an Identity in the Team. Then, from up to {0} E.G.O that matches the Identity, select one to equip.
   PL: Wybierz 1 Tożsamość ze składu i wyposaż ją w 1 z maks. {0} pasujących do niej E.G.O


34. [AI · content] 선택한 E.G.O를 바로 장착합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_equip_now_desc].content
   limit: do 120 znaków
   EN: Immediately equips the selected E.G.O.
   PL: Wybrane E.G.O zostanie od razu wyposażone.


35. [AI · content] {0} 칸이 차 있습니다.\nE.G.O 범용 조각 {1}개를 받습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_full_slot_desc].content
   limit: do 120 znaków
   EN: {0} slot already filled.\nSelect to receive {1} Universal E.G.O Sliver.
   PL: Gniazdo {0} jest zajęte.\nOtrzymasz {1} Okruchów Uniwersalnych E.G.O.


36. [AI · content] {0} 보관 칸이 차 있습니다.\nE.G.O 범용 조각 {1}개를 받습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_full_store_desc].content
   limit: do 120 znaków
   EN: {0} storage slot already filled.\nSelect to receive {1} Universal E.G.O Sliver.
   PL: Schowek {0} jest zajęty.\nOtrzymasz {1} Okruchów Uniwersalnych E.G.O.


37. [AI · content] 이미 가진 E.G.O이고 최고 단계입니다.\nE.G.O 범용 조각 {0}개를 받습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_held_max_desc].content
   limit: do 140 znaków
   EN: You already have this E.G.O, and it is at max Threadspin.\nSelect to receive {1} Universal E.G.O Sliver.
   PL: To E.G.O już posiadasz i ma najwyższy stopień.\nOtrzymasz {0} Okruchów Uniwersalnych E.G.O.


38. [AI · content] 이미 가진 E.G.O이고 최고 단계입니다.\n받는 것이 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_held_max_none_desc].content
   limit: do 120 znaków
   EN: You already have this E.G.O, and it is at max Threadspin.\nSelect to receive nothing.
   PL: To E.G.O już posiadasz i ma najwyższy stopień.\nNic nie otrzymasz.


39. [AI · content] 이미 가진 E.G.O입니다.\n환상 해석 단계가 1 오릅니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_held_tier_up_desc].content
   limit: do 120 znaków
   EN: You already have this E.G.O.\nSelect to Threadspin by 1 Tier.
   PL: To E.G.O już posiadasz.\nStopień Interpretacji Anomalii rośnie o 1.


40. [AI · content] 이 인격의 키워드에 맞는 E.G.O를 먼저 제시합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_sinner_desc].content
   limit: do 120 znaków
   EN: Suggests the E.G.O that matches this Identity's Keyword(s).
   PL: Najpierw proponuje E.G.O pasujące do Słów Kluczowych tej Tożsamości.


41. [AI · content] {0} · 미영입\n영입할 때 장착합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_store_desc].content
   limit: do 120 znaków
   EN: {0} Unrecruited\nEquips upon recruitment.
   PL: {0} · niezwerbowany\nZostanie wyposażone przy werbunku.


42. [AI · content] 선택 시 보관하고, 이 수감자를 영입하면 {0} 칸에 장착합니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_ego_store_equip_desc].content
   limit: do 120 znaków
   EN: Select to store. Recruit the Sinner to equip it in the {0} slot.
   PL: Po wybraniu trafi do schowka, a po werbunku tego Grzesznika zostanie wyposażone w gniazdo {0}.


43. [AI · content] E.G.O를 받을 수감자를 고르세요. 영입하지 않은 수감자의 E.G.O는 보관했다가 영입하면 장착됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_ego_any_sinner].content
   limit: do 170 znaków
   EN: Select the Sinner to receive the E.G.O. E.G.O for unrecruited Sinners will be stored, and will be equipped once they are recruited.
   PL: Wybierz Grzesznika, który otrzyma E.G.O. E.G.O niezwerbowanych Grzeszników trafi do schowka i zostanie wyposażone przy werbunku.


44. [AI · content] E.G.O를 장착할 인격을 고르세요.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_ego_sinner].content
   limit: do 120 znaków
   EN: Select the Sinner to equip E.G.O.
   PL: Wybierz Tożsamość, którą wyposażysz w E.G.O.


45. [AI · content] 보관할 E.G.O를 고르세요. 이 수감자를 영입하면 장착됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_pick_ego_store].content
   limit: do 120 znaków
   EN: Select E.G.O to store. Recruiting the respective Sinner will automatically equip it.
   PL: Wybierz E.G.O do schowka. Zostanie wyposażone po werbunku tego Grzesznika.


46. [AI · content] 미영입
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_unrecruited].content
   limit: do 120 znaków
   EN: Unrecruited
   PL: Niezwerbowany


47. [AI · content] {0} · 미영입
   źródło: LimtochessUI.json :: dataList[id=limtochess_event_unrecruited_sinner].content
   limit: do 120 znaków
   EN: {0} · Unrecruited
   PL: {0} · niezwerbowany


48. [AI · content] 일괄 수령
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_pass_claim_all].content
   limit: do 120 znaków
   EN: Claim All
   PL: Odbierz wszystko


49. [AI · content] · 제 {0}도상 보너스로, 다음 자동 편성 새로고침은 {1}코스트 안에서 인격이 선택됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_cost_bonus_info].content
   limit: do 150 znaków
   EN: · Schema {0} Bonus: Your next Randomized Team Reshuffle will pick Identities at random within a Cost limit of {1}.
   PL: · Bonus Schematu {0}: następne odświeżenie Składu Losowego wybierze Tożsamości w limicie {1} Kosztu.


50. [AI · content] 코스트 {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_cost].content
   limit: do 120 znaków
   EN: Cost {0}/{1}
   PL: Koszt {0}/{1}


51. [AI · content] 코스트
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_cost_label].content
   limit: do 120 znaków
   EN: Cost
   PL: Koszt


52. [AI · content] {0}/{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_cost_value].content
   limit: do 120 znaków
   EN: {0}/{1}
   PL: {0}/{1}


53. [AI · content] · E.G.O 자동편성은 {0}코스트 안에서 무작위로 E.G.O가 선택됩니다.\n· E.G.O 새로고침은 첫 편성을 포함해 {1}회까지 할 수 있습니다.\n· 편성하지 않은 수감자의 E.G.O는 해당 수감자를 영입하면 장착됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_info].content
   limit: do 300 znaków
   EN: · Randomized E.G.O Loadout picks E.G.O at random within a Cost limit of {0}.\n· You can hold up to {1} Randomized E.G.O Loadouts, including the first Reshuffle.\n· E.G.O for Sinners not in the Team will be equipped upon recruitment.
   PL: · Losowe E.G.O wybiera E.G.O losowo w limicie {0} Kosztu.\n· E.G.O można odświeżyć do {1} razy, licząc pierwsze losowanie.\n· E.G.O Grzeszników spoza składu zostanie wyposażone po ich werbunku.


54. [AI · content] 영입 시 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_kept].content
   limit: do 120 znaków
   EN: Recruit to Equip
   PL: Wyposaż przy werbunku


55. [AI · content] E.G.O 새로고침
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_reroll].content
   limit: do 120 znaków
   EN: E.G.O Reshuffle
   PL: Odśwież E.G.O


56. [AI · content] 자원 생성/요구
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_resource_demand].content
   limit: do 120 znaków
   EN: Resource Gen. / Req.
   PL: Generowanie/wymóg zasobów


57. [AI · content] {0} · {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_sub].content
   limit: do 120 znaków
   EN: {0} · {1}
   PL: {0} · {1}


58. [AI · content] E.G.O 자동편성
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_ego_title].content
   limit: do 120 znaków
   EN: Randomized E.G.O Loadout
   PL: Losowe E.G.O


59. [AI · content] 보너스 COST +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_ink_start_reroll_cost].content
   limit: do 120 znaków
   EN: Bonus COST +{0}
   PL: Bonus KOSZTU +{0}


60. [AI · content] 전투
   źródło: LimtochessUI.json :: dataList[id=limtochess_mission_category_title_SCHEMA_CRAFT_BATTLE].content
   limit: do 120 znaków
   EN: Combat
   PL: Walka


61. [AI · content] E.G.O 범용 조각을 {0}개 얻었습니다. (보유 {1}개)
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_ego_fragment_gain].content
   limit: do 120 znaków
   EN: Obtained {0} Universal E.G.O Sliver(s). (Owned: {1})
   PL: Zdobyto {0} Okruchów Uniwersalnych E.G.O. (posiadane: {1})


62. [AI · content] E.G.O 편성 새로고침 횟수를 전부 소모했습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_ego_rolls_used_up].content
   limit: do 120 znaków
   EN: No more E.G.O Reshuffles.
   PL: Wykorzystano wszystkie odświeżenia E.G.O.


63. [AI · content] 범용 조각을 {0}개 얻었습니다. (보유 {1}개)
   źródło: LimtochessUI.json :: dataList[id=limtochess_notice_generic_fragment_gain].content
   limit: do 120 znaków
   EN: Obtained {0} Universal Slivers. (Owned: {1})
   PL: Zdobyto {0} Okruchów Uniwersalnych. (posiadane: {1})


64. [AI · content] 남은 횟수
   źródło: LimtochessUI.json :: dataList[id=limtochess_option_retry_left_label].content
   limit: do 120 znaków
   EN: Retries:
   PL: Pozostałe użycia


65. [AI · content] +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_ego_fragments_gain].content
   limit: do 120 znaków
   EN: +{0}
   PL: +{0}


66. [AI · content] 보유 E.G.O 범용 조각
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_ego_fragments_label].content
   limit: do 120 znaków
   EN: Univ. E.G.O Slivers
   PL: Posiadane Okruchy Uniwersalne E.G.O


67. [AI · content] 팩 새로고침 시 아래 팩 중 하나로 바뀝니다
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_rest_desc].content
   limit: do 120 znaków
   EN: Reshuffle to replace the current pack with one of the packs below
   PL: Odświeżenie zamieni pakiet na jeden z poniższych


68. [AI · content] {0} E.G.O 조각으로 받기 · E.G.O 범용 조각 +{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_extra_fragment].content
   limit: do 120 znaków
   EN: Receive as {0}'s E.G.O Slivers · Universal E.G.O Sliver +{1}
   PL: {0} — weź Okruchy E.G.O · Okruchy Uniwersalne E.G.O +{1}


69. [AI · content] {0} E.G.O 유지 · E.G.O 범용 조각 +{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_fragment].content
   limit: do 120 znaków
   EN: {0} keeps current E.G.O · Universal E.G.O Sliver +{1}
   PL: {0} — zachowaj E.G.O · Okruchy Uniwersalne E.G.O +{1}


70. [AI · content] {0} E.G.O 교체 · E.G.O 범용 조각 +{1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_summary_ego_replace_gain].content
   limit: do 120 znaków
   EN: Replace {0}'s E.G.O · Universal E.G.O Sliver +{1}
   PL: {0} — wymień E.G.O · Okruchy Uniwersalne E.G.O +{1}


71. [AI · content] 조각으로 받기
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_ego_fragment].content ; dataList[id=limtochess_confirm_ego_swap_fragment].content
   limit: do 120 znaków
   EN: Receive Slivers
   PL: Weź Okruchy


72. [AI · content] E.G.O 조각 +{0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_packselect_toggle_ego_fragment_count].content
   limit: do 120 znaków
   EN: E.G.O Sliver +{0}
   PL: Okruchy E.G.O +{0}


73. [AI · content] (남은 횟수 <color=#6F87FF>{0}</color>)
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_retry_button_count].content
   limit: do 120 znaków
   EN: (Remaining: <color=#6F87FF>{0}</color>)
   PL: (pozostało: <color=#6F87FF>{0}</color>)


74. [AI · content] 재도전
   źródło: LimtochessUI.json :: dataList[id=limtochess_report_retry_button_label].content
   limit: do 120 znaków
   EN: Retry
   PL: Ponów próbę


75. [AI · content] E.G.O 범용 조각 {0}개를 인격 범용 조각 {1}개로 바꿉니다.\nE.G.O 범용 조각 {2} → {3}\n인격 범용 조각 {4} → {5}\n바꾼 조각은 되돌릴 수 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_confirm].content
   limit: do 240 znaków
   EN: Convert {0} Universal E.G.O Slivers into {1} Universal ID Slivers.\nUniversal E.G.O Slivers {2} → {3}\nUniversal ID Slivers {4} → {5}\nSlivers, once converted, cannot be converted back.
   PL: Zamienia {0} Okruchów Uniwersalnych E.G.O na {1} Okruchów Uniwersalnych Tożsamości.\nOkruchy Uniwersalne E.G.O {2} → {3}\nOkruchy Uniwersalne Tożsamości {4} → {5}\nZamiany nie można cofnąć.


76. [AI · content] {0} / {1}
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_count].content
   limit: do 120 znaków
   EN: {0} / {1}
   PL: {0} / {1}


77. [AI · content] 인격 범용 조각
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_generic_label].content
   limit: do 120 znaków
   EN: Univ. ID Sliver
   PL: Okruch Uniwersalny Tożsamości


78. [AI · content] −
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_minus].content
   limit: do 120 znaków
   EN: −
   PL: −


79. [AI · content] ※ 바꾼 조각은 되돌릴 수 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_notice].content
   limit: do 120 znaków
   EN: ※ Converted Sliver cannot be reverted.
   PL: ※ Zamiany Okruchów nie można cofnąć.


80. [AI · content] +
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_plus].content
   limit: do 120 znaków
   EN: +
   PL: +


81. [AI · content] E.G.O 조각 {0}개 → 인격 1개
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_rate].content
   limit: do 120 znaków
   EN: {0} E.G.O Sliver(s) → 1 ID Sliver
   PL: Okruchy E.G.O: {0} → 1 Tożsamości


82. [AI · content] E.G.O 범용 조각이 {0}개 이상 있어야 교환할 수 있습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_short].content
   limit: do 120 znaków
   EN: Need {0}+ Universal E.G.O Slivers to exchange.
   PL: Do wymiany potrzeba co najmniej {0} Okruchów Uniwersalnych E.G.O.


83. [AI · content] 인격 범용 조각 교환
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_title].content
   limit: do 120 znaków
   EN: Exchange for Universal ID Slivers
   PL: Wymiana na Okruchy Uniwersalne Tożsamości


84. [AI · content] 지금은 교환할 수 없습니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_unavailable].content
   limit: do 120 znaków
   EN: Cannot be exchanged at this moment.
   PL: W tej chwili nie można wymienić.


85. [AI · content] 인격 범용 조각 교환
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egoexchange_use].content
   limit: do 120 znaków
   EN: Exchange for Univ. ID Slivers
   PL: Wymiana na Okruchy Uniwersalne Tożsamości


86. [AI · content] E.G.O 범용 조각 {0}개
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egofragment_count].content
   limit: do 120 znaków
   EN: {0} Univ. E.G.O Sliver(s)
   PL: Okruchy Uniwersalne E.G.O: {0}


87. [AI · content] E.G.O 범용 조각
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egofragment_label].content
   limit: do 120 znaków
   EN: Univ. E.G.O Sliver
   PL: Okruch Uniwersalny E.G.O


88. [AI · content] E.G.O 환상 해석
   źródło: LimtochessUI.json :: dataList[id=limtochess_rest_egofragment_use].content ; dataList[id=limtochess_egogrowth_title].content
   limit: do 120 znaków
   EN: Threadspin E.G.O
   PL: Interpretacja Anomalii E.G.O


89. [AI · content] 동기화 가능
   źródło: LimtochessUI.json :: dataList[id=limtochess_reward_fragment_syncup].content
   limit: do 120 znaków
   EN: Select to Uptie
   PL: Można synchronizować


90. [AI · content] 수감자 지정 E.G.O 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_ego_any_sinner_pick].content
   limit: do 120 znaków
   EN: Select Sinner to equip E.G.O
   PL: E.G.O dla wybranego Grzesznika


91. [AI · content] 인격 맞춤 E.G.O 장착
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_effect_name_ego_sinner_pick].content
   limit: do 120 znaków
   EN: Equip E.G.O that matches the Identity
   PL: E.G.O dopasowane do Tożsamości


92. [AI · content] 승리 보상 : 등장 팩 목록
   źródło: LimtochessUI.json :: dataList[id=limtochess_roominfo_section_packs].content
   limit: do 120 znaków
   EN: Victory Rewards: Available Packs
   PL: Nagrody za zwycięstwo: dostępne Pakiety


93. [AI · content] 이번 도상의 편성 상한은 {0}명이며, 영입하면 편성 인격이 총 {1}명이 됩니다.\n제외된 인격은 동기화 단계에 따라 조각 일부가 보관됩니다. 다시 영입하면 보관된 조각이 적용됩니다.
   źródło: LimtochessUI.json :: dataList[id=limtochess_roster_replace_desc].content
   limit: do 300 znaków
   EN: This Schema allows up to {0} Identities on your team. Recruiting will bring your team to {1} Identities.\nRemoved Identities' Slivers are saved based on their Uptie Tier. The saved Slivers will be applied if you recruit the Sinner again.
   PL: Limit tego Schematu to {0} Tożsamości; werbunek da {1} Tożsamości w składzie.\nCzęść Skrawków usuniętych Tożsamości — zależnie od Stopnia Synchronizacji — zostaje zapisana. Przy ponownym werbunku zapisane Skrawki wracają.


94. [AI · content] 포커스: {0}
   źródło: LimtochessUI.json :: dataList[id=limtochess_sideview_focus_badge].content
   limit: do 120 znaków
   EN: Focusing: {0}
   PL: Fokus: {0}


95. [AI · content] 주사위 굴림 횟수
   źródło: LimtochessUI.json :: dataList[id=limtochess_tempt_roll_count].content
   limit: do 120 znaków
   EN: Die Rolls
   PL: Liczba rzutów kością


96. [AI · content] 도상구축 1회 플레이에서 팩 새로고침 5회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005013].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Packs 5 times or more
   PL: W jednym podejściu do Konstrukcji Schematów odśwież Pakiety 5+ razy i ukończ walkę z bossem Schematu 5


97. [AI · content] 도상구축 1회 플레이에서 팩 새로고침 10회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005014].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Packs 10 times or more
   PL: W jednym podejściu do Konstrukcji Schematów odśwież Pakiety 10+ razy i ukończ walkę z bossem Schematu 5


98. [AI · content] 도상구축 1회 플레이에서 팩 새로고침 15회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005015].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Packs 15 times or more
   PL: W jednym podejściu do Konstrukcji Schematów odśwież Pakiety 15+ razy i ukończ walkę z bossem Schematu 5


99. [AI · content] 도상구축 1회 플레이에서 인격 새로고침 5회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005017].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Identities 5 times or more
   PL: W jednym podejściu do Konstrukcji Schematów odśwież Tożsamości 5+ razy i ukończ walkę z bossem Schematu 5


100. [AI · content] 도상구축 1회 플레이에서 인격 새로고침 10회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005018].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Identities 10 times or more
   PL: W jednym podejściu do Konstrukcji Schematów odśwież Tożsamości 10+ razy i ukończ walkę z bossem Schematu 5


101. [AI · content] 도상구축 1회 플레이에서 인격 새로고침 15회 이상 하고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005019].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter after Reshuffling Identities 15 times or more
   PL: W jednym podejściu do Konstrukcji Schematów odśwież Tożsamości 15+ razy i ukończ walkę z bossem Schematu 5


102. [AI · content] 도상구축 1회 플레이에서 인격 새로고침을 한 번도 하지 않고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005020].content
   limit: do 120 znaków
   EN: In a single run, clear Schema 5 Boss Encounter without Reshuffling Identities even once
   PL: W jednym podejściu do Konstrukcji Schematów ukończ walkę z bossem Schematu 5, ani razu nie odświeżając Tożsamości


103. [AI · content] 자동 편성으로 시작한 인격을 교체하지 않고 모두 출전 인원으로 편성하여 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005025].content
   limit: do 180 znaków
   EN: Clear Schema 5 Boss Encounter with the Identities from the starting Randomized Team (not counting Backup Units; incompletable if replaced)
   PL: Ukończ walkę z bossem Schematu 5, wystawiając do walki wszystkie Tożsamości ze startowego Składu losowego bez wymiany


104. [AI · content] [아무도 없는 정류장] 이벤트에서 [버스에 탑승한다.] 선택지를 고르고 제 5도상 보스 전투 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401005026].content
   limit: do 150 znaków
   EN: Clear Schema 5 Boss Encounter after choosing [Get on the bus.] choice at the [An Empty Bus Stop] Choice Event
   PL: Wybierz w wydarzeniu [Pusty Przystanek] opcję [Wsiadam do autobusu.] i ukończ walkę z bossem Schematu 5


105. [AI · content] 도상구축 1회 플레이에서 인격 1명이 적 30명 이상 처치
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007002].content
   limit: do 120 znaków
   EN: In a single run, defeat at least 30 enemies with the same Identity
   PL: W jednym podejściu do Konstrukcji Schematów pokonaj jedną Tożsamością 30+ wrogów


106. [AI · content] 제 5도상 보스 전투에서 인격 1명이 가한 피해가 아군 전체의 50% 이상인 상태로 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007003].content
   limit: do 170 znaków
   EN: Clear Schema 5 Boss Encounter with a single Identity dealing 50% or more of the total ally damage dealt in the said Encounter
   PL: Ukończ walkę z bossem Schematu 5, gdy jedna Tożsamość zadała 50%+ wszystkich obrażeń sojuszników


107. [AI · content] E.G.O 1회 사용으로 적 3명 이상 처치
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007004].content
   limit: do 120 znaków
   EN: Defeat 3 or more enemies with a single E.G.O use
   PL: Pokonaj 3+ wrogów jednym użyciem E.G.O


108. [AI · content] 제 5도상 보스 전투에서 E.G.O를 5회 이상 사용하고 클리어
   źródło: LimtochessUI.json :: dataList[id=mission_ui_condition_tags_401007005].content
   limit: do 120 znaków
   EN: Clear Schema 5 Boss Encounter after using E.G.O 5 or more times
   PL: Ukończ walkę z bossem Schematu 5, używając E.G.O 5+ razy
