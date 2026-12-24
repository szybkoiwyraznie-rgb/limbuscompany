# Interfejs główny, bitwa, formacja, ustawienia, komunikaty i skróty — Limbus Company

Przyciski, okna dialogowe, menu ustawień, filtry formacji, komunikaty błędów, regulaminy i FAQ.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Interfejs i ustawienia: MainUIText
- plik gry: `MainUIText.json`

1. [Interfejs i ustawienia [buy_skin] — tekst] 외형 투영 구매
   źródło: MainUIText.json :: dataList[id=buy_skin].content
   limit: do 120 znaków
   EN: Purchase Façade
   PL: Kup projekcję wyglądu
2. [Interfejs i ustawienia [mainui_lobby_illust_skin_empty] — tekst] 보유한 외형 투영이 없습니다.
   źródło: MainUIText.json :: dataList[id=mainui_lobby_illust_skin_empty].content
   limit: do 120 znaków
   EN: No Façades owned.
   PL: Brak posiadanych projekcji wyglądu.
3. [Interfejs i ustawienia [xmas26_attendance_makeup_title] — tekst] 출석 보충
   źródło: MainUIText.json :: dataList[id=xmas26_attendance_makeup_title].content
   limit: do 120 znaków
   EN: Attendance Catch-up
   PL: Uzupełnianie obecności
4. [Interfejs i ustawienia [xmas26_attendance_makeup_desc] — tekst] 구매 해금된 보상을 <color=#E5452F>유료 광기 {0}개</color>로 구매할 수 있습니다. (매일 06:00(KST) 기준으로 구매 해금)
   źródło: MainUIText.json :: dataList[id=xmas26_attendance_makeup_desc].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: <color=#E5452F>, </color>, {0}
   EN: You may purchase the unlocked reward with <color=#E5452F>{0} Paid Lunacy</color> (rewards are unlocked at 06:00 (KST) every day).
   PL: Odblokowane nagrody możesz kupić za <color=#E5452F>{0} płatnego Szaleństwa</color>. (Odblokowanie zakupu codziennie o 06:00 (KST))
5. [Interfejs i ustawienia [xmas26_attendance_makeup_consume] — tekst] ({0} 소모)
   źródło: MainUIText.json :: dataList[id=xmas26_attendance_makeup_consume].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: (Cost: {0} Paid Lunacy)
   PL: (Koszt: {0})
6. [Interfejs i ustawienia [xmas26_attendance_title] — tekst] 크리스마스 출석 이벤트
   źródło: MainUIText.json :: dataList[id=xmas26_attendance_title].content
   limit: do 120 znaków
   EN: Christmas Attendance Check Event
   PL: Świąteczna lista obecności
7. [Interfejs i ustawienia [xmas26_attendance_desc] — tekst] 이벤트 기간 동안 누적 접속 일차에 따라 보상을 획득할 수 있습니다.\n매일 06:00(KST) 기준으로 출석 보충이 가능해지고,\n출석 보충이 해금된 보상은 유료광기 130개로 구매할 수 있습니다.
   źródło: MainUIText.json :: dataList[id=xmas26_attendance_desc].content
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Collect more attendance checks during the event and unlock greater rewards.\nRewards for missed attendance checks unlock daily at 06:00 (KST).\nYou may spend 130 Paid Lunacy to claim each one.
   PL: W czasie wydarzenia otrzymujesz nagrody za łączną liczbę dni logowania.\nCodziennie o 06:00 (KST) otwiera się uzupełnianie obecności,\na każdą odblokowaną tak nagrodę można kupić za 130 płatnego Szaleństwa.
8. [Interfejs i ustawienia [xmas26_vending_skin_package_desc] — tekst] 2026 크리스마스 이벤트 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 외형 투영 : 외곽 이웃들을 위한 선물을 준비하던 성탄 전야\n· 유저 배너 : 2026 크리스마스 이벤트 배너\n· 티켓 꾸미기 : 2026 크리스마스 이벤트\n\n※ 이미 보유한 유저 배너, 티켓 꾸미기를 중복하여 획득하는 경우에는 각각 끈 상자 25개로 전환되어 획득하게 됩니다.
   źródło: MainUIText.json :: dataList[id=xmas26_vending_skin_package_desc].content
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 2026 Christmas Event commemorative pack.\n\n· Façade: Vigil of the Nativity: Loading Sledfuls of Gifts for Our Neighbors of the Outskirts\n· User Banner: 2026 Christmas Event Banner\n· Ticket Deco: 2026 Christmas Event\n\nObtaining a duplicate of a User Banner or a Ticket Deco you already have will yield 25 Thread Crates each instead.
   PL: Pakiet upamiętniający wydarzenie świąteczne 2026. Zawiera:\n\n· Projekcja wyglądu: Wigilia, w którą szykowano prezenty dla sąsiadów z Peryferii\n· Baner użytkownika: Baner wydarzenia świątecznego 2026\n· Ozdoba biletu: Wydarzenie świąteczne 2026\n\n※ Posiadany już baner lub ozdoba biletu zamienia się przy ponownym zdobyciu w 25 skrzyń nici.
9. [Interfejs i ustawienia [mainui_replace_if_owned_reward_title] — tekst] 중복 획득 시 전환 보상
   źródło: MainUIText.json :: dataList[id=mainui_replace_if_owned_reward_title].content
   limit: do 120 znaków
   EN: Replacement Rewards for Duplicates
   PL: Nagroda zamienna za duplikat
10. [Interfejs i ustawienia [mainui_replace_if_owned_reward_desc] — tekst] 해당 보상을 이미 보유한 경우에는 아래 보상으로 전환되어 획득하게 됩니다.
   źródło: MainUIText.json :: dataList[id=mainui_replace_if_owned_reward_desc].content
   limit: do 120 znaków
   EN: If you already own this reward, you will receive the reward shown below instead.
   PL: Jeśli masz już tę nagrodę, zamiast niej otrzymasz poniższą.

## Interfejs i ustawienia: SelectDUI
- plik gry: `SelectDUI.json`

11. [Interfejs i ustawienia [dui_skin_name_10002] — tekst] 2026 크리스마스 이벤트 - UI 스킨
   źródło: SelectDUI.json :: dataList[id=dui_skin_name_10002].content
   limit: do 120 znaków
   EN: 2026 Christmas Event - UI Skin
   PL: Wydarzenie świąteczne 2026 - skórka interfejsu

## Interfejs i ustawienia: SkinUI
- plik gry: `SkinUI.json`

12. [Interfejs i ustawienia [label_recommended_identity] — tekst] 추천 인격
   źródło: SkinUI.json :: dataList[id=label_recommended_identity].content
   limit: do 120 znaków
   EN: Recommended ID
   PL: Polecana Tożsamość
13. [Interfejs i ustawienia [desc_skin_acquisition_Reward_40701] — tekst] 자판기 - 2026 크리스마스 이벤트 기념 상품 구매로 획득
   źródło: SkinUI.json :: dataList[id=desc_skin_acquisition_Reward_40701].content
   limit: do 120 znaków
   EN: Dispenser - Obtained by purchasing the 2026 Christmas Event Celebratory Bundle
   PL: Automat - zakup pakietu upamiętniającego wydarzenie świąteczne 2026
14. [Interfejs i ustawienia [desc_skin_acquisition_Reward_41101] — tekst] 크리스마스 출석 이벤트 - 누적 출석 14일차 보상으로 획득
   źródło: SkinUI.json :: dataList[id=desc_skin_acquisition_Reward_41101].content
   limit: do 120 znaków
   EN: Obtained via 14 cumulative attendance checks during the Christmas Attendance Check Event
   PL: Świąteczna lista obecności - nagroda za 14. dzień obecności

## Interfejs i ustawienia: UI_Mission_MirrorDungeon8Event
- plik gry: `UI_Mission_MirrorDungeon8Event.json`

15. [Interfejs i ustawienia [ui_condition_clear_201100014_CLEAR] — tekst] 저주 E.G.O 기프트를 정화하여 E.G.O 기프트 기록집의 E.G.O 기프트 기사의 긍지 해금
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=ui_condition_clear_201100014_CLEAR].content
   limit: do 120 znaków
   EN: Purify a Cursed E.G.O Gift and unlock "Pride of the Knight" in the E.G.O Gift Compendium
   PL: Oczyść przeklęty E.G.O Gift i odblokuj “Duma rycerza” w Kompendium E.G.O Giftów
16. [Interfejs i ustawienia [ui_condition_clear_201100014_NONE] — tekst] 저주 E.G.O 기프트를 정화하여 E.G.O 기프트 기록집의 E.G.O 기프트 ??? 해금
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=ui_condition_clear_201100014_NONE].content
   limit: do 120 znaków
   EN: Purify a Cursed E.G.O Gift and unlock ??? in the E.G.O Gift Compendium
   PL: Oczyść przeklęty E.G.O Gift i odblokuj “???” w Kompendium E.G.O Giftów
17. [Interfejs i ustawienia [mission_ui_condition_tags_201100015] — tekst] LCB 수감자 뫼르소 인격과 시지프 소속 인격을 6명 이상 편성한 상태(대기인원은 포함하지 않음)에서 ‘오픈런’, ‘번잡한 색채’, ‘보존의 신념’, ‘탐식의 재림’ 테마팩의 보스 4종 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201100015].content
   limit: do 340 znaków
   EN: Defeat the 4 'Storefront Campout,' 'An Anarchy of Colors,' 'Creed of Preservation,' and 'Readvent of Gluttony' Theme Pack bosses with 6 or more Sisyphe Identities, with 'LCB Sinner Meursault', in your Loadout (Not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej 6 Tożsamości z Sisyphe oraz Meursaulta “Grzesznik LCB” (bez rezerwowych), pokonaj 4 bossów Theme Packów “Szturm na otwarcie”, “Zgiełk barw”, “Wiara w zachowanie” i “Powrót obżarstwa” (nie liczy się skład wypożyczony)
18. [Interfejs i ustawienia [ui_condition_clear_201100020_CLEAR] — tekst] 히든 노드 클리어 - 붉은 신[완숙]
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=ui_condition_clear_201100020_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - The Crimson God [Adulthood]
   PL: Ukończ ukryty węzeł - Szkarłatny Bóg [Dojrzały]
19. [Interfejs i ustawienia [ui_condition_clear_201100020_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=ui_condition_clear_201100020_NONE].content
   limit: do 120 znaków
   EN: Clear Hidden Node - ???
   PL: Ukończ ukryty węzeł - ???
20. [Interfejs i ustawienia [ui_condition_clear_201100021_CLEAR] — tekst] 히든 노드 클리어 - 신부
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=ui_condition_clear_201100021_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - The Chaplain
   PL: Ukończ ukryty węzeł - Kapelan
21. [Interfejs i ustawienia [ui_condition_clear_201100021_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=ui_condition_clear_201100021_NONE].content
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
22. [Interfejs i ustawienia [ui_condition_clear_201100022_CLEAR] — tekst] 히든 노드 클리어 - 통제자
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=ui_condition_clear_201100022_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - The Overseer
   PL: Ukończ ukryty węzeł - Nadzorca
23. [Interfejs i ustawienia [ui_condition_clear_201100022_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=ui_condition_clear_201100022_NONE].content
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [Interfejs i ustawienia [ui_condition_clear_201100023_CLEAR] — tekst] 히든 노드 클리어 - 3층 플로어 매니저
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=ui_condition_clear_201100023_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - 3F Floor Manager
   PL: Ukończ ukryty węzeł - Menedżer 3. piętra
25. [Interfejs i ustawienia [ui_condition_clear_201100023_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=ui_condition_clear_201100023_NONE].content
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
