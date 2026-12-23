# Interfejs główny, bitwa, formacja, ustawienia, komunikaty i skróty (część b) — Limbus Company

Przyciski, okna dialogowe, menu ustawień, filtry formacji, komunikaty błędów, regulaminy i FAQ.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Interfejs i ustawienia: ReturnPolicy
- plik gry: `ReturnPolicy.json`

1. [Interfejs i ustawienia [retunPolicy_Info] — tekst] 청약철회 안내
   źródło: ReturnPolicy.json :: dataList[id=retunPolicy_Info].content
   limit: do 120 znaków
   EN: Refund Policy
   PL: Informacja o odstąpieniu od umowy
2. [Interfejs i ustawienia [retunPolicy_Info_Paragraph_1] — tekst] 「림버스 컴퍼니  서비스 이용약관」을 근거로 한 청약철회 정책에 대해 안내드립니다.
   źródło: ReturnPolicy.json :: dataList[id=retunPolicy_Info_Paragraph_1].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We would like to inform you of our Refund Policy as per the information written in the 「Limbus Company Terms of Service」.
   PL: Przedstawiamy zasady odstąpienia od umowy na podstawie “Regulaminu usługi Limbus Company”.
3. [Interfejs i ustawienia [retunPolicy_Info_Desc_1] — tekst] 1. 회사와 유료 콘텐츠의 구매에 관한 계약을 체결한 회원은 구매계약일과 콘텐츠 이용 가능일 중 늦은 날부터 7일 이내에 별도의 수수료‧위약금 등의 부담 없이 청약철회를 할 수 있습니다.
   źródło: ReturnPolicy.json :: dataList[id=retunPolicy_Info_Desc_1].content
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 1. Members who have signed a contract for the purchase of paid Contents with the Company can withdraw their subscription without the burden of additional fees or penalties within 7 days from the later of the date of the purchase contract or the date the Contents is available.
   PL: 1. Użytkownik, który zawarł ze Spółką umowę zakupu płatnych treści, może od niej odstąpić bez dodatkowych opłat i kar umownych w ciągu 7 dni od dnia zawarcia umowy albo od dnia udostępnienia treści, zależnie od tego, który termin jest późniejszy.
4. [Interfejs i ustawienia [retunPolicy_Info_Desc_2] — tekst] 2. 회원은 다음 각 호에 해당하는 경우에는 회사의 의사에 반하여 제1항에 따른 청약철회를 할 수 없습니다. 다만, 가분적 콘텐츠로 구성된 구매계약의 경우에는 가분적 콘텐츠 중 다음 각 호에 해당하지 아니하는 나머지 부분에 대하여는 그러하지 아니합니다.
   źródło: ReturnPolicy.json :: dataList[id=retunPolicy_Info_Desc_2].content
   limit: do 410 znaków
   EN: 2. Members cannot withdraw their subscriptions under Paragraph 1 against the will of the Company in the following cases. However, in the case of a purchase contract consisting of divisible Contents, this does not apply to the remaining parts of divisible Contents that do not fall under each of the following subparagraphs.
   PL: 2. W poniższych przypadkach użytkownik nie może odstąpić od umowy na podstawie ust. 1 wbrew woli Spółki. Jeśli jednak umowa zakupu obejmuje treści podzielne, nie dotyczy to tej ich części, do której poniższe punkty nie mają zastosowania.
5. [Interfejs i ustawienia [retunPolicy_Info_Desc_2_1] — tekst] (1) 구매 즉시 사용되거나 적용되는 콘텐츠
   źródło: ReturnPolicy.json :: dataList[id=retunPolicy_Info_Desc_2_1].content
   limit: do 120 znaków
   EN: (1) Contents used or applied immediately upon purchase
   PL: (1) Treści używane lub stosowane natychmiast po zakupie
6. [Interfejs i ustawienia [retunPolicy_Info_Desc_2_2] — tekst] (2) 추가혜택이 제공되는 경우에 그 추가 혜택이 사용된 콘텐츠
   źródło: ReturnPolicy.json :: dataList[id=retunPolicy_Info_Desc_2_2].content
   limit: do 120 znaków
   EN: (2) Contents in which additional benefits are used, if additional benefits are provided
   PL: (2) Treści z dodatkowymi korzyściami, jeśli te korzyści zostały wykorzystane
7. [Interfejs i ustawienia [retunPolicy_Info_Desc_2_3] — tekst] (3) 개봉 행위를 사용으로 볼 수 있거나 개봉 시 효용이 결정되는 콘텐츠의 개봉 행위가 있는 경우
   źródło: ReturnPolicy.json :: dataList[id=retunPolicy_Info_Desc_2_3].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: (3) If there is an act of opening Contents that can be seen as a use or whose utility is determined at the time of opening
   PL: (3) Treści, których otwarcie można uznać za użycie lub których wartość ustala się w chwili otwarcia, jeśli zostały otwarte
8. [Interfejs i ustawienia [retunPolicy_Info_Desc_3] — tekst] 3. 회사는 제2항 각 호의 규정에 따라 청약철회가 불가능한 콘텐츠의 경우에는 그 사실을 회원이 쉽게 알 수 있는 곳에 명확하게 표시하고, 해당 콘텐츠의 시험사용 상품을 제공(한시적 이용의 허용, 체험용 제공 등)하거나 이에 대한 제공이 곤란한 경우에는 콘텐츠에 관한 정보를 제공함으로써 회원의 청약철회의 권리행사가 방해받지 아니하도록 조치합니다.
   źródło: ReturnPolicy.json :: dataList[id=retunPolicy_Info_Desc_3].content
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 3. In the case of Contents that cannot be withdrawn under each subparagraph of Paragraph 2, the Company clearly displays the fact in a place where Members can easily find out and provides trial use products for the Contents (temporary use permitted, experience only) or if it is difficult to provide it, the Company provides information about the Contents so that the exercise of the Member's right to withdraw the subscription is not hindered.
   PL: 3. W przypadku treści, od których zgodnie z ust. 2 nie można odstąpić, Spółka wyraźnie zaznacza to w miejscu łatwo dostępnym dla użytkownika i udostępnia wersję próbną treści (np. czasowe lub testowe użycie), a jeśli jest to utrudnione, podaje informacje o treściach, tak aby nie utrudniać użytkownikowi wykonania prawa do odstąpienia.
9. [Interfejs i ustawienia [retunPolicy_Info_Paragraph_2] — tekst] [청약철회 기준표]
   źródło: ReturnPolicy.json :: dataList[id=retunPolicy_Info_Paragraph_2].content
   limit: do 120 znaków
   EN: [Refund Policy Guide]
   PL: [Tabela zasad odstąpienia]
10. [Interfejs i ustawienia [table_ItemCategory_Title] — tekst] 항목
   źródło: ReturnPolicy.json :: dataList[id=table_ItemCategory_Title].content
   limit: do 120 znaków
   EN: Category
   PL: Pozycja
11. [Interfejs i ustawienia [table_ItemList_Title] — tekst] 상품명
   źródło: ReturnPolicy.json :: dataList[id=table_ItemList_Title].content
   limit: do 120 znaków
   EN: Title
   PL: Nazwa produktu
12. [Interfejs i ustawienia [table_ReturnPolicy_Title] — tekst] 청약철회 가능 여부
   źródło: ReturnPolicy.json :: dataList[id=table_ReturnPolicy_Title].content
   limit: do 120 znaków
   EN: Refundability
   PL: Możliwość odstąpienia
13. [Interfejs i ustawienia [table_Detail_Title] — tekst] 상세 내용
   źródło: ReturnPolicy.json :: dataList[id=table_Detail_Title].content
   limit: do 120 znaków
   EN: Details
   PL: Szczegóły
14. [Interfejs i ustawienia [BATTLEPASS_A] — tekst] 배틀 패스
   źródło: ReturnPolicy.json :: dataList[id=BATTLEPASS_A].content
   limit: do 120 znaków
   EN: Battle Pass
   PL: Przepustka bojowa
15. [Interfejs i ustawienia [PACKAGE_A] — tekst] 패키지
   źródło: ReturnPolicy.json :: dataList[id=PACKAGE_A].content
   limit: do 120 znaków
   EN: Packs
   PL: Pakiety
16. [Interfejs i ustawienia [PACKAGE_B] — tekst] 패키지
   źródło: ReturnPolicy.json :: dataList[id=PACKAGE_B].content
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
17. [Interfejs i ustawienia [PACKAGE_C] — tekst] 패키지
   źródło: ReturnPolicy.json :: dataList[id=PACKAGE_C].content
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
18. [Interfejs i ustawienia [GROWTH_A] — tekst] 성장
   źródło: ReturnPolicy.json :: dataList[id=GROWTH_A].content
   limit: do 120 znaków
   EN: Growth
   PL: Wzrost
19. [Interfejs i ustawienia [LUNACY_A] — tekst] 광기
   źródło: ReturnPolicy.json :: dataList[id=LUNACY_A].content
   limit: do 120 znaków
   EN: Lunacy
   PL: Szaleństwo
20. [Interfejs i ustawienia [LUNACY_B] — tekst] 광기
   źródło: ReturnPolicy.json :: dataList[id=LUNACY_B].content
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
21. [Interfejs i ustawienia [VENDINGMACHINE_A] — tekst] 자판기
   źródło: ReturnPolicy.json :: dataList[id=VENDINGMACHINE_A].content
   limit: do 120 znaków
   EN: Dispenser
   PL: Automat
22. [Interfejs i ustawienia [PACKAGE_A_Comment] — tekst] [※ 장식 배너, 꾸미기 티켓, 아나운서, 게임 진행으로 얻을 수 없는 특별한 아이템이 포함된 패키지]
   źródło: ReturnPolicy.json :: dataList[id=PACKAGE_A_Comment].content
   limit: do 180 znaków
   EN: [※ Packs with Banners, Decorative Tickets, Announcers, or special items that cannot otherwise be obtained by playing through the game]
   PL: [※ Pakiety z banerami ozdobnymi, biletami dekoracyjnymi, komentatorami lub przedmiotami specjalnymi niedostępnymi w grze]
23. [Interfejs i ustawienia [PACKAGE_B_Comment] — tekst] [※ 시즌 관련 재화가 포함된 패키지]
   źródło: ReturnPolicy.json :: dataList[id=PACKAGE_B_Comment].content
   limit: do 120 znaków
   EN: [※ Packs with Seasonal currency]
   PL: [※ Pakiety z zasobami sezonowymi]
24. [Interfejs i ustawienia [LUNACY_A_Comment] — tekst] [※ 초회 포함]
   źródło: ReturnPolicy.json :: dataList[id=LUNACY_A_Comment].content
   limit: do 120 znaków
   EN: [※ Includes First-time offers]
   PL: [※ Z pierwszym zakupem]
25. [Interfejs i ustawienia [VENDINGMACHINE_A_Comment] — tekst] [※ 자판기에서 유료 광기를 사용하여 구매하는 상품]
   źródło: ReturnPolicy.json :: dataList[id=VENDINGMACHINE_A_Comment].content
   limit: do 120 znaków
   EN: [※ Items purchasable from the Dispenser via Paid Lunacy]
   PL: [※ Produkty kupowane w automacie za płatne Szaleństwo]
26. [Interfejs i ustawienia [detail_not_return] — tekst] - 구매 즉시 사용되거나 적용되는 상품으로 청약철회 불가
   źródło: ReturnPolicy.json :: dataList[id=detail_not_return].content
   limit: do 120 znaków
   EN: - Cannot be refunded: contents used or applied immediately upon purchase
   PL: - Produkt używany lub stosowany natychmiast po zakupie: brak możliwości odstąpienia
27. [Interfejs i ustawienia [detail_return_7day] — tekst] - 구매 후 7일 이내 청약철회 가능
   źródło: ReturnPolicy.json :: dataList[id=detail_return_7day].content
   limit: do 120 znaków
   EN: - Can be refunded within 7 days of purchase
   PL: - Można odstąpić w ciągu 7 dni od zakupu
28. [Interfejs i ustawienia [detail_not_return_get_mail] — tekst] - 우편함에서 패키지 구성품을 수령할 경우, 청약철회 불가
   źródło: ReturnPolicy.json :: dataList[id=detail_not_return_get_mail].content
   limit: do 120 znaków
   EN: - Cannot be refunded if Pack contents are claimed from the Inbox
   PL: - Po odebraniu zawartości pakietu ze skrzynki pocztowej nie można odstąpić
29. [Interfejs i ustawienia [detail_not_return_platform] — tekst] - 단, 해당 상품에 대해서는 플랫폼을 통한 환불 진행 시, 계정당 1회에 한하여 이용 정지 대신 인게임 재화를 회수하는 것으로 대체함
   źródło: ReturnPolicy.json :: dataList[id=detail_not_return_platform].content
   limit: do 250 znaków
   EN: - However, for this product, should the member refund through the platform, the member has a one-time opportunity to have their in-game currency withdrawn instead of receiving account suspension.
   PL: - Jednak przy zwrocie tego produktu przez platformę, jednorazowo na konto, zamiast blokady konta odbieramy zasoby w grze
30. [Interfejs i ustawienia [detail_not_return_get_mail_one_item] — tekst] - 우편함에서 패키지 구성품을 하나라도 수령할 경우, 청약철회 불가
   źródło: ReturnPolicy.json :: dataList[id=detail_not_return_get_mail_one_item].content
   limit: do 120 znaków
   EN: - Cannot be refunded if one or more Pack contents are claimed from the Inbox
   PL: - Po odebraniu choć jednego elementu pakietu ze skrzynki pocztowej nie można odstąpić

## Interfejs i ustawienia: SelectDUI
- plik gry: `SelectDUI.json`

31. [Interfejs i ustawienia [localize_dui_select_popup_using] — tekst] 사용중
   źródło: SelectDUI.json :: dataList[id=localize_dui_select_popup_using].content
   limit: do 120 znaków
   EN: In Use
   PL: W użyciu
32. [Interfejs i ustawienia [localize_dui_select_popup_selecting] — tekst] 선택중
   źródło: SelectDUI.json :: dataList[id=localize_dui_select_popup_selecting].content
   limit: do 120 znaków
   EN: Selected
   PL: Wybrano
33. [Interfejs i ustawienia [localize_dui_select_popup_change_button] — tekst] 변경
   źródło: SelectDUI.json :: dataList[id=localize_dui_select_popup_change_button].content
   limit: do 120 znaków
   EN: Change
   PL: Zmień
34. [Interfejs i ustawienia [dui_mode_name_1] — tekst] 기본
   źródło: SelectDUI.json :: dataList[id=dui_mode_name_1].content
   limit: do 120 znaków
   EN: Default
   PL: Podstawowe
35. [Interfejs i ustawienia [dui_mode_name_2] — tekst] 다크
   źródło: SelectDUI.json :: dataList[id=dui_mode_name_2].content
   limit: do 120 znaków
   EN: Dark
   PL: Ciemny
36. [Interfejs i ustawienia [dui_skin_name_0] — tekst] 기본
   źródło: SelectDUI.json :: dataList[id=dui_skin_name_0].content
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Interfejs i ustawienia [dui_skin_name_1] — tekst] 다크
   źródło: SelectDUI.json :: dataList[id=dui_skin_name_1].content
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Interfejs i ustawienia: SelectLoadingCgUi
- plik gry: `SelectLoadingCgUi.json`

38. [Interfejs i ustawienia [ui_settings_popup_tab_title_change_lobby_cg] — tekst] 로딩 일러스트 설정
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_settings_popup_tab_title_change_lobby_cg].content
   limit: do 120 znaków
   EN: Set Loading Art
   PL: Ustawienia ilustracji ładowania
39. [Interfejs i ustawienia [ui_loading_cg_tab_personality] — tekst] 인격 일러스트
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_loading_cg_tab_personality].content
   limit: do 120 znaków
   EN: <font="EN/title)mikodacs/Mikodacs SDF">Identity Art</font>
   PL: Ilustracje Tożsamości
40. [Interfejs i ustawienia [ui_loading_cg_tab_story] — tekst] 스토리 일러스트
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_loading_cg_tab_story].content
   limit: do 120 znaków
   EN: <font="EN/title)mikodacs/Mikodacs SDF">Story Art</font>
   PL: Ilustracje fabularne
41. [Interfejs i ustawienia [ui_loading_cg_selected_count] — tekst] 선택됨
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_loading_cg_selected_count].content
   limit: do 120 znaków
   EN: Selected
   PL: Wybrano
42. [Interfejs i ustawienia [ui_loading_cg_random_toggle] — tekst] 랜덤 지정
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_loading_cg_random_toggle].content
   limit: do 120 znaków
   EN: Randomize
   PL: Losowo
43. [Interfejs i ustawienia [ui_loading_cg_random_warning] — tekst] 랜덤 설정 중에는 일러스트를 개별 선택할 수 없습니다.
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_loading_cg_random_warning].content
   limit: do 120 znaków
   EN: Art images cannot be selected individually when randomized.
   PL: Przy włączonym losowaniu nie można wybierać ilustracji pojedynczo.
44. [Interfejs i ustawienia [ui_loading_cg_max_count_warning] — tekst] 일러스트는 최대 {0}개까지 선택할 수 있습니다.
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_loading_cg_max_count_warning].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Up to {0} art images can be selected.
   PL: Można wybrać maks. {0} ilustracji.
45. [Interfejs i ustawienia [ui_loading_cg_chapter_title] — tekst] {0}장
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_loading_cg_chapter_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Chapter {0}
   PL: Str. {0}
46. [Interfejs i ustawienia [ui_loading_cg_chapter_lock] — tekst] {0} 클리어 필요
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_loading_cg_chapter_lock].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear {0}
   PL: Ukończ: {0}
47. [Interfejs i ustawienia [ui_loading_cg_cancel] — tekst] 취소
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_loading_cg_cancel].content
   limit: do 120 znaków
   EN: Cancel
   PL: Anuluj
48. [Interfejs i ustawienia [ui_loading_cg_apply] — tekst] 변경
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_loading_cg_apply].content
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Interfejs i ustawienia [ui_loading_cg_random_confirm] — tekst] 선택한 일러스트가 있습니다.\n일러스트의 선택을 취소하고,\n로딩 일러스트를 랜덤으로 지정하시겠습니까?
   źródło: SelectLoadingCgUi.json :: dataList[id=ui_loading_cg_random_confirm].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You have already selected loading art(s).\nCancel selection and randomize?
   PL: Masz wybrane ilustracje.\nUsunąć wybór\ni losować ilustracje ładowania?
50. [Interfejs i ustawienia [tutorial_loading_cg_01] — tekst] 로딩 일러스트 변경
   źródło: SelectLoadingCgUi.json :: dataList[id=tutorial_loading_cg_01].content
   limit: do 120 znaków
   EN: Change Loading Art
   PL: Zmiana ilustracji ładowania
51. [Interfejs i ustawienia [tutorial_loading_cg_02] — tekst] 씬 로딩 중에 표시되는 일러스트를 인격 일러스트, 스토리 CG 중에서 선택하여 변경할 수 있습니다.
   źródło: SelectLoadingCgUi.json :: dataList[id=tutorial_loading_cg_02].content
   limit: do 120 znaków
   EN: Identity Art and Story CG images can be selected as Loading Art.
   PL: Ilustracje wyświetlane podczas ładowania scen możesz zmienić, wybierając spośród ilustracji Tożsamości i CG fabularnych.
52. [Interfejs i ustawienia [tutorial_loading_cg_03] — tekst] 필터
   źródło: SelectLoadingCgUi.json :: dataList[id=tutorial_loading_cg_03].content
   limit: do 120 znaków
   EN: Filters
   PL: Filtr
53. [Interfejs i ustawienia [tutorial_loading_cg_04] — tekst] 특정 키워드를 선택하여 원하는 일러스트만 표시되도록 설정할 수 있습니다.
   źródło: SelectLoadingCgUi.json :: dataList[id=tutorial_loading_cg_04].content
   limit: do 120 znaków
   EN: Specific keywords can be selected to filter the image you want.
   PL: Wybierając słowa kluczowe, możesz wyświetlać tylko pożądane ilustracje.
54. [Interfejs i ustawienia [tutorial_loading_cg_05] — tekst] 선택된 일러스트 확인
   źródło: SelectLoadingCgUi.json :: dataList[id=tutorial_loading_cg_05].content
   limit: do 120 znaków
   EN: Check Selected Image
   PL: Podgląd wybranych ilustracji
55. [Interfejs i ustawienia [tutorial_loading_cg_06] — tekst] 현재 선택한 일러스트 목록을 확인할 수 있으며, 일러스트는 최대 10개까지 선택할 수 있습니다.
   źródło: SelectLoadingCgUi.json :: dataList[id=tutorial_loading_cg_06].content
   limit: do 120 znaków
   EN: Here, you can check your image selection. Up to 10 art images can be selected.
   PL: Tu zobaczysz listę wybranych ilustracji; można wybrać maks. 10.
56. [Interfejs i ustawienia [tutorial_loading_cg_07] — tekst] 일러스트 랜덤 지정
   źródło: SelectLoadingCgUi.json :: dataList[id=tutorial_loading_cg_07].content
   limit: do 120 znaków
   EN: Randomize Art Selection
   PL: Losowy wybór ilustracji
57. [Interfejs i ustawienia [tutorial_loading_cg_08] — tekst] 랜덤 지정 기능을 ON으로 설정할 시, 보유한 일러스트 중 무작위로 선택되어 로딩 화면에 표시됩니다.
   źródło: SelectLoadingCgUi.json :: dataList[id=tutorial_loading_cg_08].content
   limit: do 170 znaków
   EN: Turning on the "Randomize" function will randomly select art images in your possession to be displayed on the loading screen.
   PL: Po włączeniu losowania na ekranie ładowania będą wyświetlane losowo wybrane ilustracje spośród posiadanych.

## Interfejs i ustawienia: ShotcutKeyManual
- plik gry: `ShotcutKeyManual.json`

58. [Interfejs i ustawienia [shotcutKeyManual_confirm_popup] — tekst] [공용] 팝업 확인
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_confirm_popup].content
   limit: do 120 znaków
   EN: [General] Confirm Popup
   PL: [Ogólne] Potwierdź okno
59. [Interfejs i ustawienia [shotcutKeyManual_skip_story] — tekst] [스토리] 대화 넘기기
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_skip_story].content
   limit: do 120 znaków
   EN: [Story] Skip Dialogue
   PL: [Fabuła] Następna kwestia
60. [Interfejs i ustawienia [shotcutKeyManual_skip_extraction] — tekst] [추출] 연출 스킵
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_skip_extraction].content
   limit: do 120 znaków
   EN: [Extractions] Skip Animation
   PL: [Wydobycie] Pomiń animację
61. [Interfejs i ustawienia [shotcutKeyManual_pause_and_play] — tekst] [전투] 일시정지 · 재개
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_pause_and_play].content
   limit: do 120 znaków
   EN: [Encounters] Pause & Resume
   PL: [Walka] Pauza · wznów
62. [Interfejs i ustawienia [shotcutKeyManual_start_battle] — tekst] [전투] 시작
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_start_battle].content
   limit: do 120 znaków
   EN: [Encounters] Start Combat Phase
   PL: [Walka] Start
63. [Interfejs i ustawienia [shotcutKeyManual_button_winning] — tekst] [전투] 승률 버튼
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_button_winning].content
   limit: do 120 znaków
   EN: [Encounters] Win Rate
   PL: [Walka] Przycisk szansy wygranej
64. [Interfejs i ustawienia [shotcutKeyManual_button_damage] — tekst] 피해량 버튼
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_button_damage].content
   limit: do 120 znaków
   EN: Damage Button
   PL: Przycisk obrażeń
65. [Interfejs i ustawienia [shotcutKeyManual_close_popup] — tekst] [공용] 팝업 닫기
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_close_popup].content
   limit: do 120 znaków
   EN: [General] Close Popup
   PL: [Ogólne] Zamknij okno
66. [Interfejs i ustawienia [shotcutKeyManual_cancel_back] — tekst] 취소 · 뒤로 가기
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_cancel_back].content
   limit: do 120 znaków
   EN: Cancel or Return to Previous Menu
   PL: Anuluj · wstecz
67. [Interfejs i ustawienia [shotcutKeyManual_quit_game] — tekst] 게임 종료
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_quit_game].content
   limit: do 120 znaków
   EN: Quit game
   PL: Wyjdź z gry
68. [Interfejs i ustawienia [shotcutKeyManual_move_screen] — tekst] [전투] 화면 이동
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_move_screen].content
   limit: do 120 znaków
   EN: [Encounters] Move Camera
   PL: [Walka] Ruch kamery
69. [Interfejs i ustawienia [shotcutKeyManual_show_current_situation] — tekst] [전투] 화살표 표시
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_show_current_situation].content
   limit: do 120 znaków
   EN: [Encounters] Display Clash Arrows
   PL: [Walka] Pokaż strzałki
70. [Interfejs i ustawienia [shotcutKeyManual_open_manual] — tekst] [공용] UI 매뉴얼 열기
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_open_manual].content
   limit: do 120 znaków
   EN: [General] Open UI Manual
   PL: [Ogólne] Otwórz instrukcję interfejsu
71. [Interfejs i ustawienia [shotcutKeyManual_zoom_inout_battle] — tekst] [전투] 화면 확대 축소
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_zoom_inout_battle].content
   limit: do 120 znaków
   EN: [Encounters] Zoom In & Out
   PL: [Walka] Przybliż/oddal ekran
72. [Interfejs i ustawienia [shotcutKeyManual_mirror_dungeon_side_move] — tekst] [거울 던전] 화면 좌우 이동
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_mirror_dungeon_side_move].content
   limit: do 120 znaków
   EN: [Mirror Dungeon] Scroll camera left & right
   PL: [Loch Lustra] Przesuń ekran w lewo/prawo
73. [Interfejs i ustawienia [shotcutKeyManual_mirror_dungeon_move_node] — tekst] [거울 던전] 노드 이동
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_mirror_dungeon_move_node].content
   limit: do 120 znaków
   EN: [Mirror Dungeon] Select next Node
   PL: [Loch Lustra] Ruch do węzła
74. [Interfejs i ustawienia [shotcutKeyManual_mirror_dungeon_cancel_select_node] — tekst] [거울 던전] 노드 선택 취소
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_mirror_dungeon_cancel_select_node].content
   limit: do 120 znaków
   EN: [Mirror Dungeon] Cancel Node selection
   PL: [Loch Lustra] Anuluj wybór węzła
75. [Interfejs i ustawienia [shotcutKeyManual_choice_event_next_dialog] — tekst] [선택지] 텍스트 넘기기
   źródło: ShotcutKeyManual.json :: dataList[id=shotcutKeyManual_choice_event_next_dialog].content
   limit: do 120 znaków
   EN: [Choice Event] Load next paragraph
   PL: [Wybory] Przewiń tekst

## Interfejs i ustawienia: SkinUI
- plik gry: `SkinUI.json`

76. [Interfejs i ustawienia [title_skin] — tekst] 외형 투영
   źródło: SkinUI.json :: dataList[id=title_skin].content
   limit: do 120 znaków
   EN: Façades
   PL: Projekcja wyglądu
77. [Interfejs i ustawienia [label_skin_equip_warning] — tekst] 외형 투영 시, 인격 연출 호환이 원활하지 않을 수 있습니다.
   źródło: SkinUI.json :: dataList[id=label_skin_equip_warning].content
   limit: do 120 znaków
   EN: Please note that when projecting Façade onto an Identity, visual compatibility may vary.
   PL: Po projekcji wyglądu animacje Tożsamości mogą nie działać prawidłowo.
78. [Interfejs i ustawienia [btn_title_skin_acquisition] — tekst] 입수 방법
   źródło: SkinUI.json :: dataList[id=btn_title_skin_acquisition].content
   limit: do 120 znaków
   EN: Façade Source
   PL: Jak zdobyć
79. [Interfejs i ustawienia [desc_skin_acquisition_Gacksung] — tekst] 해당 인격 획득 이후 동기화 4단계 달성 시, 투영 제작으로 획득 가능
   źródło: SkinUI.json :: dataList[id=desc_skin_acquisition_Gacksung].content
   limit: do 120 znaków
   EN: Acquire and Uptie this Identity to Tier 4, then select "Weave Projection" to obtain
   PL: Po zdobyciu tej Tożsamości osiągnij 4. etap synchronizacji i utkaj projekcję
80. [Interfejs i ustawienia [desc_skin_acquisition_Reward_40501] — tekst] 사영 전투 - 경험 기억 한정 보상으로 획득
   źródło: SkinUI.json :: dataList[id=desc_skin_acquisition_Reward_40501].content
   limit: do 120 znaków
   EN: Reflectrial - Mnestic Experience Limited Reward
   PL: Nagroda tylko z Boju odbić - Pamięć doświadczeń
81. [Interfejs i ustawienia [btn_title_open_UnitInformationPanel] — tekst] 동기화 진행으로 이동
   źródło: SkinUI.json :: dataList[id=btn_title_open_UnitInformationPanel].content
   limit: do 120 znaków
   EN: Proceed to Uptying menu
   PL: Przejdź do synchronizacji
82. [Interfejs i ustawienia [label_have_skin_craft_item_count] — tekst] 보유 수량
   źródło: SkinUI.json :: dataList[id=label_have_skin_craft_item_count].content
   limit: do 120 znaków
   EN: Threadskein Owned
   PL: Posiadane
83. [Interfejs i ustawienia [btn_title_deck_unequip_skin] — tekst] 현재 편성의\n모든 외형 투영 해제
   źródło: SkinUI.json :: dataList[id=btn_title_deck_unequip_skin].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unequip Façade\nfrom all IDs in this Team
   PL: W tym składzie usuń\nwszystkie projekcje
84. [Interfejs i ustawienia [label_can_craft] — tekst] 제작 가능
   źródło: SkinUI.json :: dataList[id=label_can_craft].content
   limit: do 120 znaków
   EN: Weavable
   PL: Można utkać
85. [Interfejs i ustawienia [label_cannot_craft] — tekst] 제작 불가
   źródło: SkinUI.json :: dataList[id=label_cannot_craft].content
   limit: do 120 znaków
   EN: Cannot Weave
   PL: Nie można utkać
86. [Interfejs i ustawienia [btn_title_craft_skin] — tekst] 투영 제작
   źródło: SkinUI.json :: dataList[id=btn_title_craft_skin].content
   limit: do 120 znaków
   EN: Weave Projection
   PL: Utkaj projekcję
87. [Interfejs i ustawienia [btn_title_equip_skin] — tekst] 외형 투영
   źródło: SkinUI.json :: dataList[id=btn_title_equip_skin].content
   limit: do 120 znaków
   EN: Project Façade
   PL: Nałóż projekcję
88. [Interfejs i ustawienia [label_equip_skin_main] — tekst] <현재 적용 중>
   źródło: SkinUI.json :: dataList[id=label_equip_skin_main].content
   limit: do 120 znaków
   EN: <Projected Façade>
   PL: <Obecnie nałożone>
89. [Interfejs i ustawienia [label_equip_skin_list] — tekst] 적용 중
   źródło: SkinUI.json :: dataList[id=label_equip_skin_list].content
   limit: do 120 znaków
   EN: Projected
   PL: Trwa stosowanie
90. [Interfejs i ustawienia [btn_title_can_not_equip_skin] — tekst] 투영 불가능
   źródło: SkinUI.json :: dataList[id=btn_title_can_not_equip_skin].content
   limit: do 120 znaków
   EN: Unprojectable
   PL: Nie można nałożyć
91. [Interfejs i ustawienia [btn_title_unequip_skin] — tekst] 외형 투영 해제
   źródło: SkinUI.json :: dataList[id=btn_title_unequip_skin].content
   limit: do 120 znaków
   EN: Remove Façade Projection
   PL: Usuń projekcję
92. [Interfejs i ustawienia [popup_title_craft_skin] — tekst] 투영 제작
   źródło: SkinUI.json :: dataList[id=popup_title_craft_skin].content
   (powtórzenie elementu 86 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
93. [Interfejs i ustawienia [popup_title_exchange_craft_skin_item] — tekst] 교환
   źródło: SkinUI.json :: dataList[id=popup_title_exchange_craft_skin_item].content
   limit: do 120 znaków
   EN: Exchange
   PL: Wymiana
94. [Interfejs i ustawienia [popup_desc_exchange_craft_skin_item] — tekst] {0}로 교환하시겠습니까?
   źródło: SkinUI.json :: dataList[id=popup_desc_exchange_craft_skin_item].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Exchange for {0}?
   PL: Wymienić na: {0}?
95. [Interfejs i ustawienia [popup_desc_exchange_craft_skin_item_count] — tekst] 보유 수량
   źródło: SkinUI.json :: dataList[id=popup_desc_exchange_craft_skin_item_count].content
   (powtórzenie elementu 82 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
96. [Interfejs i ustawienia [btn_title_expected_skin] — tekst] 투영 불가능
   źródło: SkinUI.json :: dataList[id=btn_title_expected_skin].content
   (powtórzenie elementu 90 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Interfejs i ustawienia [popup_desc_exchange_skin_cost_item] — tekst] {0}로 교환하시겠습니까?
   źródło: SkinUI.json :: dataList[id=popup_desc_exchange_skin_cost_item].content
   (powtórzenie elementu 94 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [Interfejs i ustawienia [modal_desc_craft_skin_caution] — tekst] 일부 인격은 외형 투영 시 연출이 정상적으로 호환되지 않거나, 외형 투영이 불가능할 수 있습니다.\n\n해당 인격의 투영할 외형을 제작하시겠습니까?
   źródło: SkinUI.json :: dataList[id=modal_desc_craft_skin_caution].content
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Please note that not all Identities can equip Façades, and even those that can may look awkward or incompatible when equipped.\n\nWill you weave a projected Façade of this Identity?
   PL: Przy projekcji wyglądu niektórych Tożsamości animacje mogą nie działać prawidłowo albo projekcja może być niemożliwa.\n\nUtkać projekcję dla tej Tożsamości?
99. [Interfejs i ustawienia [btn_exchange_popup_cancel_btn_text_select_character] — tekst] 취소
   źródło: SkinUI.json :: dataList[id=btn_exchange_popup_cancel_btn_text_select_character].content
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [Interfejs i ustawienia [btn_exchange_popup_cancel_btn_text_exchange_controller] — tekst] 교환 재화 선택
   źródło: SkinUI.json :: dataList[id=btn_exchange_popup_cancel_btn_text_exchange_controller].content
   limit: do 120 znaków
   EN: Choose Currency
   PL: Wybierz zasób wymiany
101. [Interfejs i ustawienia [exchange_confirm_popup_exchange_skin_currency] — tekst] {0}를 {1}개로 교환하시겠습니까?
   źródło: SkinUI.json :: dataList[id=exchange_confirm_popup_exchange_skin_currency].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: UNUSED TEXT {0} {1}
   PL: Wymienić {0} na {1} szt.?
102. [Interfejs i ustawienia [exchange_confirm_popup_title] — tekst] 교환 확인
   źródło: SkinUI.json :: dataList[id=exchange_confirm_popup_title].content
   limit: do 120 znaków
   EN: Confirm Exchange
   PL: Potwierdź wymianę
103. [Interfejs i ustawienia [exchange_result_popup_title] — tekst] 교환 완료
   źródło: SkinUI.json :: dataList[id=exchange_result_popup_title].content
   limit: do 120 znaków
   EN: Exchange Complete
   PL: Wymieniono
104. [Interfejs i ustawienia [exchange_result_popup_desc] — tekst] {0}를 {1}개 제작하였습니다.
   źródło: SkinUI.json :: dataList[id=exchange_result_popup_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {1} {0} woven.
   PL: Wytworzono {0}: {1}.
105. [Interfejs i ustawienia [popup_desc_craft_skin_confirm] — tekst] 투영할 외형을 제작하시겠습니까?
   źródło: SkinUI.json :: dataList[id=popup_desc_craft_skin_confirm].content
   limit: do 120 znaków
   EN: Weave this Façade?
   PL: Utkać ten wygląd?
106. [Interfejs i ustawienia [view_skin_status_button_label] — tekst] 외형 투영
   źródło: SkinUI.json :: dataList[id=view_skin_status_button_label].content
   limit: do 120 znaków
   EN: Façade Projection
   PL: Projekcja wyglądu
107. [Interfejs i ustawienia [craft_purchase_confirm_popup_title] — tekst] 제작 확인
   źródło: SkinUI.json :: dataList[id=craft_purchase_confirm_popup_title].content
   limit: do 120 znaków
   EN: Confirm Weaving
   PL: Potwierdź tkanie
108. [Interfejs i ustawienia [label_invalid_personality] — tekst] 미획득
   źródło: SkinUI.json :: dataList[id=label_invalid_personality].content
   limit: do 120 znaków
   EN: Unacquired
   PL: Niezdobyte
109. [Interfejs i ustawienia [button_title_source_item_reset] — tekst] 선택한 재화 되돌리기
   źródło: SkinUI.json :: dataList[id=button_title_source_item_reset].content
   limit: do 120 znaków
   EN: Revert selected currency
   PL: Cofnij wybrane zasoby

## Interfejs i ustawienia: TooltipUIText
- plik gry: `TooltipUIText.json`

110. [Interfejs i ustawienia [unit_info_tooltip_status_0] — tekst] 최대 체력
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_status_0].content
   limit: do 120 znaków
   EN: Max HP
   PL: Maks. HP
111. [Interfejs i ustawienia [unit_info_tooltip_status_1] — tekst] 속도 범위
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_status_1].content
   limit: do 120 znaków
   EN: Speed Range
   PL: Zakres szybkości
112. [Interfejs i ustawienia [unit_info_tooltip_attack_resist_0] — tekst] 참격 내성
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_attack_resist_0].content
   limit: do 120 znaków
   EN: Slash Resistance
   PL: Odporność na Cięcie
113. [Interfejs i ustawienia [unit_info_tooltip_attack_resist_1] — tekst] 관통 내성
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_attack_resist_1].content
   limit: do 120 znaków
   EN: Pierce Resistance
   PL: Odporność na Przebicie
114. [Interfejs i ustawienia [unit_info_tooltip_attack_resist_2] — tekst] 타격 내성
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_attack_resist_2].content
   limit: do 120 znaków
   EN: Blunt Resistance
   PL: Odporność na Uderzenie
115. [Interfejs i ustawienia [unit_info_tooltip_attribute_resist_0] — tekst] 분노 내성
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_attribute_resist_0].content
   limit: do 120 znaków
   EN: Wrath Resistance
   PL: Odporność na Gniew
116. [Interfejs i ustawienia [unit_info_tooltip_attribute_resist_1] — tekst] 색욕 내성
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_attribute_resist_1].content
   limit: do 120 znaków
   EN: Lust Resistance
   PL: Odporność na Żądzę
117. [Interfejs i ustawienia [unit_info_tooltip_attribute_resist_2] — tekst] 나태 내성
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_attribute_resist_2].content
   limit: do 120 znaków
   EN: Sloth Resistance
   PL: Odporność na Lenistwo
118. [Interfejs i ustawienia [unit_info_tooltip_attribute_resist_3] — tekst] 탐식 내성
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_attribute_resist_3].content
   limit: do 120 znaków
   EN: Gluttony Resistance
   PL: Odporność na Obżarstwo
119. [Interfejs i ustawienia [unit_info_tooltip_attribute_resist_4] — tekst] 우울 내성
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_attribute_resist_4].content
   limit: do 120 znaków
   EN: Gloom Resistance
   PL: Odporność na Przygnębienie
120. [Interfejs i ustawienia [unit_info_tooltip_attribute_resist_5] — tekst] 오만 내성
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_attribute_resist_5].content
   limit: do 120 znaków
   EN: Pride Resistance
   PL: Odporność na Pychę
121. [Interfejs i ustawienia [unit_info_tooltip_attribute_resist_6] — tekst] 질투 내성
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_attribute_resist_6].content
   limit: do 120 znaków
   EN: Envy Resistance
   PL: Odporność na Zazdrość
122. [Interfejs i ustawienia [unit_info_tooltip_skill_count] — tekst] 스킬 개수
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_skill_count].content
   limit: do 120 znaków
   EN: Number of Skill copies in the Skill pool
   PL: Liczba umiejętności
123. [Interfejs i ustawienia [unit_info_tooltip_targetting_count] — tekst] 공격 가중치
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_targetting_count].content
   limit: do 120 znaków
   EN: Attack Weight
   PL: Waga ataku
124. [Interfejs i ustawienia [unit_info_tooltip_targetting_count_desc] — tekst] 해당 스킬이 타겟팅 할 수 있는 스킬 슬롯 개수
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_targetting_count_desc].content
   limit: do 120 znaków
   EN: Number of Skill Slots this Skill can target
   PL: Liczba slotów umiejętności, które może obrać ta umiejętność
125. [Interfejs i ustawienia [unit_info_tooltip_ego_resource] — tekst] 스킬 사용에 필요한 EGO 자원 개수
   źródło: TooltipUIText.json :: dataList[id=unit_info_tooltip_ego_resource].content
   limit: do 120 znaków
   EN: Number of E.G.O resources required for this Skill
   PL: Liczba zasobów E.G.O wymaganych do użycia umiejętności
126. [Interfejs i ustawienia [tooltip_ego_resource_ui] — tekst] 보유하고 있는 EGO 자원 개수
   źródło: TooltipUIText.json :: dataList[id=tooltip_ego_resource_ui].content
   limit: do 120 znaków
   EN: Number of owned E.G.O resources
   PL: Liczba posiadanych zasobów E.G.O

## Interfejs i ustawienia: UI_Mission_CultivationEvent
- plik gry: `UI_Mission_CultivationEvent.json`

127. [Interfejs i ustawienia [mission_ui_condition_tags_10059] — tekst] 1차 중간 시험에서 통과한다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10059].content
   limit: do 120 znaków
   EN: Pass the first Midterm.
   PL: Zalicz 1. sprawdzian.
128. [Interfejs i ustawienia [mission_ui_condition_tags_10060] — tekst] 2차 중간 시험에서 통과한다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10060].content
   limit: do 120 znaków
   EN: Pass the second Midterm.
   PL: Zalicz 2. sprawdzian.
129. [Interfejs i ustawienia [mission_ui_condition_tags_10061] — tekst] 3차 중간 시험에서 통과한다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10061].content
   limit: do 120 znaków
   EN: Pass the third Midterm.
   PL: Zalicz 3. sprawdzian.
130. [Interfejs i ustawienia [mission_ui_condition_tags_10062] — tekst] 4차 중간 시험에서 통과한다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10062].content
   limit: do 120 znaków
   EN: Pass the fourth Midterm.
   PL: Zalicz 4. sprawdzian.
131. [Interfejs i ustawienia [mission_ui_condition_tags_10063] — tekst] 모든 선생님의 수업을 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10063].content
   limit: do 120 znaków
   EN: Take every teacher's class.
   PL: Weź lekcje u wszystkich nauczycieli.
132. [Interfejs i ustawienia [mission_ui_condition_tags_10064] — tekst] {0}일 동안 가시춘의 컨디션 최상 단계를 유지한다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10064].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Jia Xichun maintains "Tip-top" Morale for {0} days in a row.
   PL: Utrzymaj szczytową formę Jia Xichun przez {0} dni.
133. [Interfejs i ustawienia [mission_ui_condition_tags_10065] — tekst] 가시춘을 무사히 교육시켰다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10065].content
   limit: do 120 znaków
   EN: Safely see Jia Xichun's training to the end.
   PL: Pomyślnie wyszkolono Jia Xichun.
134. [Interfejs i ustawienia [mission_ui_condition_tags_10066] — tekst] 이상의 수업을 3번 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10066].content
   limit: do 120 znaków
   EN: Take Yi Sang's class 3 times.
   PL: Weź 3 lekcje u Yi Sanga.
135. [Interfejs i ustawienia [mission_ui_condition_tags_10067] — tekst] 파우스트의 수업을 3번 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10067].content
   limit: do 120 znaków
   EN: Take Faust's class 3 times.
   PL: Weź 3 lekcje u Faust.
136. [Interfejs i ustawienia [mission_ui_condition_tags_10068] — tekst] 돈키호테의 수업을 3번 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10068].content
   limit: do 120 znaków
   EN: Take Don Quixote's class 3 times.
   PL: Weź 3 lekcje u Don Quixote.
137. [Interfejs i ustawienia [mission_ui_condition_tags_10069] — tekst] 료슈의 수업을 3번 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10069].content
   limit: do 120 znaków
   EN: Take Ryōshū's class 3 times.
   PL: Weź 3 lekcje u Ryōshū.
138. [Interfejs i ustawienia [mission_ui_condition_tags_10070] — tekst] 뫼르소의 수업을 3번 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10070].content
   limit: do 120 znaków
   EN: Take Meursault's class 3 times.
   PL: Weź 3 lekcje u Meursaulta.
139. [Interfejs i ustawienia [mission_ui_condition_tags_10071] — tekst] 홍루의 수업을 3번 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10071].content
   limit: do 120 znaków
   EN: Take Hong Lu's class 3 times.
   PL: Weź 3 lekcje u Hong Lu.
140. [Interfejs i ustawienia [mission_ui_condition_tags_10072] — tekst] 히스클리프의 수업을 3번 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10072].content
   limit: do 120 znaków
   EN: Take Heathcliff's class 3 times.
   PL: Weź 3 lekcje u Heathcliffa.
141. [Interfejs i ustawienia [mission_ui_condition_tags_10073] — tekst] 이스마엘의 수업을 3번 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10073].content
   limit: do 120 znaków
   EN: Take Ishmael's class 3 times.
   PL: Weź 3 lekcje u Ishmael.
142. [Interfejs i ustawienia [mission_ui_condition_tags_10074] — tekst] 로쟈의 수업을 3번 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10074].content
   limit: do 120 znaków
   EN: Take Rodion's class 3 times.
   PL: Weź 3 lekcje u Rodion.
143. [Interfejs i ustawienia [mission_ui_condition_tags_10075] — tekst] 오티스의 수업을 3번 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10075].content
   limit: do 120 znaków
   EN: Take Outis's class 3 times.
   PL: Weź 3 lekcje u Outis.
144. [Interfejs i ustawienia [mission_ui_condition_tags_10076] — tekst] 그레고르의 수업을 3번 듣는다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10076].content
   limit: do 120 znaków
   EN: Take Gregor's class 3 times.
   PL: Weź 3 lekcje u Gregora.
145. [Interfejs i ustawienia [mission_ui_condition_tags_10077] — tekst] 가시춘의 지 스탯을 {0} 달성한다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10077].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Raise Jia Xichun's "Zhi" stat to {0}.
   PL: Podnieś statystykę Zhi Jia Xichun do {0}.
146. [Interfejs i ustawienia [mission_ui_condition_tags_10079] — tekst] 가시춘의 용 스탯을 {0} 달성한다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10079].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Raise Jia Xichun's "Yong" stat to {0}.
   PL: Podnieś statystykę Yong Jia Xichun do {0}.
147. [Interfejs i ustawienia [mission_ui_condition_tags_10081] — tekst] 가시춘의 인 스탯을 {0} 달성한다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10081].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Raise Jia Xichun's "Ren" stat to {0}.
   PL: Podnieś statystykę Ren Jia Xichun do {0}.
148. [Interfejs i ustawienia [mission_ui_condition_tags_10083] — tekst] 수업 콤보 효과를 {0}개 발견한다.
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10083].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Discover {0} Class Combo combinations.
   PL: Odkryj {0} efektów kombinacji lekcji.
149. [Interfejs i ustawienia [mission_ui_condition_tags_10086] — tekst] 모든 업적 클리어
   źródło: UI_Mission_CultivationEvent.json :: dataList[id=mission_ui_condition_tags_10086].content
   limit: do 120 znaków
   EN: Clear all Achievements.
   PL: Zdobądź wszystkie osiągnięcia

## Interfejs i ustawienia: UI_Mission_MirrorDungeon5Event
- plik gry: `UI_Mission_MirrorDungeon5Event.json`

150. [Interfejs i ustawienia [mission_ui_condition_tags_201001001] — tekst] E.G.O 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} E.G.O Giftami
151. [Interfejs i ustawienia [mission_ui_condition_tags_201001002] — tekst] 화상 키워드 E.G.O 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001002].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Burn E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} E.G.O Giftami ze słowem kluczowym Oparzenie
152. [Interfejs i ustawienia [mission_ui_condition_tags_201001003] — tekst] 출혈 키워드 E.G.O 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001003].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Bleed E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} E.G.O Giftami ze słowem kluczowym Krwawienie
153. [Interfejs i ustawienia [mission_ui_condition_tags_201001004] — tekst] 진동 키워드 E.G.O 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001004].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Tremor E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} E.G.O Giftami ze słowem kluczowym Drżenie
154. [Interfejs i ustawienia [mission_ui_condition_tags_201001005] — tekst] 파열 키워드 E.G.O 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001005].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Rupture E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} E.G.O Giftami ze słowem kluczowym Rozerwanie
155. [Interfejs i ustawienia [mission_ui_condition_tags_201001006] — tekst] 침잠 키워드 E.G.O 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001006].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Sinking E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} E.G.O Giftami ze słowem kluczowym Zatonięcie
156. [Interfejs i ustawienia [mission_ui_condition_tags_201001007] — tekst] 호흡 키워드 E.G.O 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001007].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Poise E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} E.G.O Giftami ze słowem kluczowym Oddech
157. [Interfejs i ustawienia [mission_ui_condition_tags_201001008] — tekst] 충전 키워드 E.G.O 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001008].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Charge E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} E.G.O Giftami ze słowem kluczowym Ładunek
158. [Interfejs i ustawienia [mission_ui_condition_tags_201001009] — tekst] 참격 키워드 E.G.O 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001009].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Slash E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} E.G.O Giftami ze słowem kluczowym Cięcie
159. [Interfejs i ustawienia [mission_ui_condition_tags_201001010] — tekst] 관통 키워드 E.G.O 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001010].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Pierce E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} E.G.O Giftami ze słowem kluczowym Przebicie
160. [Interfejs i ustawienia [mission_ui_condition_tags_201001011] — tekst] 타격 키워드 E.G.O 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001011].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Blunt E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} E.G.O Giftami ze słowem kluczowym Uderzenie
161. [Interfejs i ustawienia [mission_ui_condition_tags_201001012] — tekst] {0}티어 E.G.O 기프트를 {1}개 이상 보유하고 거울 던전 {2}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001012].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Clear Mirror Dungeon at Floor {2} or higher with {1}+ Tier {0} E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {2} lub wyższym z co najmniej {1} E.G.O Giftami {0}. tieru
162. [Interfejs i ustawienia [mission_ui_condition_tags_201001013] — tekst] {0}티어 E.G.O 기프트를 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001013].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with Tier {0} E.G.O Gift(s)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z E.G.O Giftem {0}. tieru
163. [Interfejs i ustawienia [mission_ui_condition_tags_201001014] — tekst] 특정 조합식을 통한 합성으로만 획득 가능한 {0}티어 E.G.O 기프트를 {1}개 이상 보유하고 거울 던전 {2}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001014].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Clear Mirror Dungeon at Floor {2} or higher with {1}+ Fusion Recipe-only Tier {0} E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {2} lub wyższym z co najmniej {1} E.G.O Giftami {0}. tieru zdobywanymi tylko z fuzji
164. [Interfejs i ustawienia [mission_ui_condition_tags_201001015] — tekst] E.G.O 기프트 기록집의 화상 E.G.O 기프트 {0}개 해금
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001015].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unlock {0} Burn E.G.O Gifts in the E.G.O Gift Compendium
   PL: Odblokuj {0} E.G.O Giftów ze słowem kluczowym Oparzenie w Kompendium E.G.O Giftów
165. [Interfejs i ustawienia [mission_ui_condition_tags_201001016] — tekst] E.G.O 기프트 기록집의 출혈 E.G.O 기프트 {0}개 해금
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001016].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unlock {0} Bleed E.G.O Gifts in the E.G.O Gift Compendium
   PL: Odblokuj {0} E.G.O Giftów ze słowem kluczowym Krwawienie w Kompendium E.G.O Giftów
166. [Interfejs i ustawienia [mission_ui_condition_tags_201001017] — tekst] E.G.O 기프트 기록집의 진동 E.G.O 기프트 {0}개 해금
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001017].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unlock {0} Tremor E.G.O Gifts in the E.G.O Gift Compendium
   PL: Odblokuj {0} E.G.O Giftów ze słowem kluczowym Drżenie w Kompendium E.G.O Giftów
167. [Interfejs i ustawienia [mission_ui_condition_tags_201001018] — tekst] E.G.O 기프트 기록집의 파열 E.G.O 기프트 {0}개 해금
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001018].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unlock {0} Rupture E.G.O Gifts in the E.G.O Gift Compendium
   PL: Odblokuj {0} E.G.O Giftów ze słowem kluczowym Rozerwanie w Kompendium E.G.O Giftów
168. [Interfejs i ustawienia [mission_ui_condition_tags_201001019] — tekst] E.G.O 기프트 기록집의 침잠 E.G.O 기프트 {0}개 해금
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001019].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unlock {0} Sinking E.G.O Gifts in the E.G.O Gift Compendium
   PL: Odblokuj {0} E.G.O Giftów ze słowem kluczowym Zatonięcie w Kompendium E.G.O Giftów
169. [Interfejs i ustawienia [mission_ui_condition_tags_201001020] — tekst] E.G.O 기프트 기록집의 호흡 E.G.O 기프트 {0}개 해금
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001020].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unlock {0} Poise E.G.O Gifts in the E.G.O Gift Compendium
   PL: Odblokuj {0} E.G.O Giftów ze słowem kluczowym Oddech w Kompendium E.G.O Giftów
170. [Interfejs i ustawienia [mission_ui_condition_tags_201001021] — tekst] E.G.O 기프트 기록집의 충전 E.G.O 기프트 {0}개 해금
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001021].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unlock {0} Charge E.G.O Gifts in the E.G.O Gift Compendium
   PL: Odblokuj {0} E.G.O Giftów ze słowem kluczowym Ładunek w Kompendium E.G.O Giftów
171. [Interfejs i ustawienia [mission_ui_condition_tags_201001022] — tekst] E.G.O 기프트 기록집의 E.G.O 기프트 {0}개 해금
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001022].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unlock {0} E.G.O Gifts in the E.G.O Gift Compendium
   PL: Odblokuj {0} E.G.O Giftów w Kompendium E.G.O Giftów
172. [Interfejs i ustawienia [mission_ui_condition_tags_201001023] — tekst] 노말 난이도의 테마팩 {0}개 이상 해금
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001023].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unlock {0} or more Normal Difficulty Theme Packs
   PL: Odblokuj co najmniej {0} Theme Packów na poziomie Normal
173. [Interfejs i ustawienia [mission_ui_condition_tags_201001024] — tekst] 하드 난이도의 테마팩 {0}개 이상 해금
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201001024].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unlock {0} or more Hard Difficulty Theme Packs
   PL: Odblokuj co najmniej {0} Theme Packów na poziomie Hard
174. [Interfejs i ustawienia [mission_ui_condition_tags_201002001] — tekst] 거울 던전 {0}층 이상 {1}회 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201002001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {0} or higher {1} time(s)
   PL: Ukończ Loch Lustra na piętrze {0} lub wyższym: {1} razy
175. [Interfejs i ustawienia [mission_ui_condition_tags_201002002] — tekst] 거울 던전의 모든 층을 하드 난이도로 {0}층 이상 {1}회 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201002002].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {0} or higher {1} time(s) - every floor has to be in Hard Difficulty
   PL: Ukończ Loch Lustra na piętrze {0} lub wyższym, mając wszystkie piętra na poziomie Hard: {1} razy
176. [Interfejs i ustawienia [mission_ui_condition_tags_201002003] — tekst] 거울 던전을 {0}층까지 1회 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201002003].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Mirror Dungeon up to Floor {0} once
   PL: Ukończ 1 raz Loch Lustra do {0}. piętra
177. [Interfejs i ustawienia [mission_ui_condition_tags_201003001] — tekst] 클리어 시점에 화상 키워드 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003001].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Burn Keyword Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości ze słowem kluczowym Oparzenie (bez wypożyczonego składu)
178. [Interfejs i ustawienia [mission_ui_condition_tags_201003002] — tekst] 클리어 시점에 출혈 키워드 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003002].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Bleed Keyword Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości ze słowem kluczowym Krwawienie (bez wypożyczonego składu)
179. [Interfejs i ustawienia [mission_ui_condition_tags_201003003] — tekst] 클리어 시점에 진동 키워드 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003003].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Tremor Keyword Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości ze słowem kluczowym Drżenie (bez wypożyczonego składu)
180. [Interfejs i ustawienia [mission_ui_condition_tags_201003004] — tekst] 클리어 시점에 파열 키워드 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003004].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Rupture Keyword Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości ze słowem kluczowym Rozerwanie (bez wypożyczonego składu)
181. [Interfejs i ustawienia [mission_ui_condition_tags_201003005] — tekst] 클리어 시점에 침잠 키워드 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003005].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Sinking Keyword Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości ze słowem kluczowym Zatonięcie (bez wypożyczonego składu)
182. [Interfejs i ustawienia [mission_ui_condition_tags_201003006] — tekst] 클리어 시점에 호흡 키워드 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003006].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Poise Keyword Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości ze słowem kluczowym Oddech (bez wypożyczonego składu)
183. [Interfejs i ustawienia [mission_ui_condition_tags_201003007] — tekst] 클리어 시점에 충전 키워드 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003007].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Charge Keyword Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości ze słowem kluczowym Ładunek (bez wypożyczonego składu)
184. [Interfejs i ustawienia [mission_ui_condition_tags_201003008] — tekst] 클리어 시점에 검계 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003008].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} with {0} or more Blade Lineage Identities in your Loadout at the time of completion
   PL: Ukończ Loch Lustra na piętrze {1}, mając przy ukończeniu w składzie co najmniej {0} Tożsamości z Rodu Ostrza
185. [Interfejs i ustawienia [mission_ui_condition_tags_201003009] — tekst] 클리어 시점에 리우 협회 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003009].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} with {0} or more Liu Assoc. Identities in your Loadout at the time of completion
   PL: Ukończ Loch Lustra na piętrze {1}, mając przy ukończeniu w składzie co najmniej {0} Tożsamości ze Stowarzyszenia Liu
186. [Interfejs i ustawienia [mission_ui_condition_tags_201003010] — tekst] 클리어 시점에 세븐 협회 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003010].content
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Seven Assoc. Identities in your Loadout at the time of completion
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości ze Stowarzyszenia Seven
187. [Interfejs i ustawienia [mission_ui_condition_tags_201003011] — tekst] 클리어 시점에 W사 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003011].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} with {0} or more W Corp. Identities in your Loadout at the time of completion
   PL: Ukończ Loch Lustra na piętrze {1}, mając przy ukończeniu w składzie co najmniej {0} Tożsamości z W Corp.
188. [Interfejs i ustawienia [mission_ui_condition_tags_201003012] — tekst] 클리어 시점에 N사 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003012].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} with {0} or more N Corp. Identities in your Loadout at the time of completion
   PL: Ukończ Loch Lustra na piętrze {1}, mając przy ukończeniu w składzie co najmniej {0} Tożsamości z N Corp.
189. [Interfejs i ustawienia [mission_ui_condition_tags_201003013] — tekst] 클리어 시점에 워더링하이츠와 에드가 가문 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003013].content
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Wuthering Heights and Edgar Family Identities in your Loadout at the time of completion
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości z Wichrowych Wzgórz i rodu Edgarów
190. [Interfejs i ustawienia [mission_ui_condition_tags_201003014] — tekst] 클리어 시점에 디에치 협회 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003014].content
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Dieci Assoc. Identities in your Loadout at the time of completion
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości ze Stowarzyszenia Dieci
191. [Interfejs i ustawienia [mission_ui_condition_tags_201003015] — tekst] 클리어 시점에 피쿼드호 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003015].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} with {0} or more The Pequod Identities in your Loadout at the time of completion
   PL: Ukończ Loch Lustra na piętrze {1}, mając przy ukończeniu w składzie co najmniej {0} Tożsamości z Pequoda
192. [Interfejs i ustawienia [mission_ui_condition_tags_201003016] — tekst] 클리어 시점에 라만차랜드 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003016].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} with {0} or more La Manchaland Identities in your Loadout at the time of completion
   PL: Ukończ Loch Lustra na piętrze {1}, mając przy ukończeniu w składzie co najmniej {0} Tożsamości z La Manchalandu
193. [Interfejs i ustawienia [mission_ui_condition_tags_201003017] — tekst] 클리어 시점에 흑운회 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003017].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} with {0} or more Kurokumo Clan Identities in your Loadout at the time of completion
   PL: Ukończ Loch Lustra na piętrze {1}, mając przy ukończeniu w składzie co najmniej {0} Tożsamości z Klanu Kurokumo
194. [Interfejs i ustawienia [mission_ui_condition_tags_201003018] — tekst] 클리어 시점에 기술해방연합 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201003018].content
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} with {0} or more Technology Liberation Alliance Identities in your Loadout at the time of completion
   PL: Ukończ Loch Lustra na piętrze {1}, mając przy ukończeniu w składzie co najmniej {0} Tożsamości z Sojuszu Wyzwolenia Techniki
195. [Interfejs i ustawienia [mission_ui_condition_tags_201004001] — tekst] 거울 던전 1회 플레이에서 상점 새로고침 기능 {0}회 이상 사용하고 거울 던전 {1}층 이상 클리어 (키워드 새로고침 포함)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201004001].content
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: In a single run, use the Shop Refresh function(including Keyword Refresh) {0} or more times and clear Mirror dungeon at Floor {1} or higher
   PL: W 1 rozgrywce użyj odświeżania sklepu co najmniej {0} razy (także wg słów kluczowych) i ukończ Loch Lustra na piętrze {1} lub wyższym
196. [Interfejs i ustawienia [mission_ui_condition_tags_201004002] — tekst] 거울 던전 1회 플레이에서 상점에서 기프트 {0}개 이상 구매하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201004002].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: In a single run, purchase {0} or more E.G.O Gifts from Shops and clear Mirror Dungeon at Floor {1} or higher
   PL: W 1 rozgrywce kup w sklepie co najmniej {0} Giftów i ukończ Loch Lustra na piętrze {1} lub wyższym
197. [Interfejs i ustawienia [mission_ui_condition_tags_201004003] — tekst] 거울 던전 1회 플레이에서 강화된 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어 (강화 단계 무관)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201004003].content
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: In a single run, clear Mirror Dungeon at Floor {1} or higher while carrying {0} or more Enhanced E.G.O Gifts (Enhancement stage does not matter)
   PL: W 1 rozgrywce ukończ Loch Lustra na piętrze {1} lub wyższym, mając co najmniej {0} wzmocnionych Giftów (dowolny etap wzmocnienia)
198. [Interfejs i ustawienia [mission_ui_condition_tags_201004004] — tekst] 코스트 {0} 이상을 보유한 상태로 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201004004].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Cost
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} pkt Cost
199. [Interfejs i ustawienia [mission_ui_condition_tags_201004005] — tekst] {0}등급 이상의 기프트 1개를 ++단계까지 강화하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201004005].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Enhance 1 Tier {0} or higher E.G.O Gift to Enhancement stage ++; then, clear Mirror Dungeon at Floor {1} or higher
   PL: Wzmocnij 1 Gift {0}. rangi lub wyższy do etapu ++ i ukończ Loch Lustra na piętrze {1} lub wyższym
200. [Interfejs i ustawienia [mission_ui_condition_tags_201004006] — tekst] 아군 1명의 스킬 1을 상점에서 전부 스킬 3으로 교환하고 거울 던전 {0}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201004006].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: For 1 ally, replace all of their Skill 1 copies with Skill 3 in the Shop; then, clear Mirror Dungeon at Floor {0} or higher
   PL: W sklepie wymień 1 sojusznikowi wszystkie umiejętności 1 na umiejętności 3 i ukończ Loch Lustra na piętrze {0} lub wyższym
201. [Interfejs i ustawienia [mission_ui_condition_tags_201005001] — tekst] 스킬 1회 사용으로 적에게 {0} 이상의 스킬 피해 가하기 (보호막 피해, 스킬 적중시 발동되는 침잠 쇄도 및 시간 유예 피해 포함, 키워드 피해를 포함한 그 외 피해 제외)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005001].content
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Deal {0}+ Skill damage against an enemy with a single Skill use (Shield HP dmg & dmg dealt On Hit such as Sinking Deluge or Time Moratorium counts; excludes dmg from Keywords and other sources)
   PL: Zadaj wrogowi 1 użyciem umiejętności co najmniej {0} obrażeń z umiejętności (liczą się obrażenia Tarczy oraz Potop Zatonięcia i Pożyczony czas przy trafieniu, nie liczą się słowa kluczowe i inne)
202. [Interfejs i ustawienia [mission_ui_condition_tags_201005002] — tekst] 스킬 1회 사용으로 적에게 {0} 이상의 스킬 피해 가하기 (보호막 피해, 스킬 적중시 발동되는 침잠 쇄도 및 시간 유예 피해 포함, 키워드 피해를 포함한 그 외 피해 제외)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005002].content
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
203. [Interfejs i ustawienia [mission_ui_condition_tags_201005003] — tekst] 스킬 1회 사용으로 적에게 {0} 이상의 스킬 피해 가하기 (보호막 피해, 스킬 적중시 발동되는 침잠 쇄도 및 시간 유예 피해 포함, 키워드 피해를 포함한 그 외 피해 제외)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005003].content
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Interfejs i ustawienia [mission_ui_condition_tags_201005004] — tekst] 스킬 1회 사용으로 적에게 {0} 이상의 스킬 피해 가하기 (보호막 피해, 스킬 적중시 발동되는 침잠 쇄도 및 시간 유예 피해 포함, 키워드 피해를 포함한 그 외 피해 제외)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005004].content
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
205. [Interfejs i ustawienia [mission_ui_condition_tags_201005005] — tekst] 스킬 1회 사용으로 적에게 {0} 이상의 스킬 피해 가하기 (보호막 피해, 스킬 적중시 발동되는 침잠 쇄도 및 시간 유예 피해 포함, 키워드 피해를 포함한 그 외 피해 제외)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005005].content
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Interfejs i ustawienia [mission_ui_condition_tags_201005006] — tekst] 적 1명에게 부여된 화상 위력 99 달성\n(특수 화상 제외, 집중 전투인 경우 부위로 체크)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005006].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Raise 1 enemy's Burn Potency to 99\n(excluding 'Unique Burn'; in Focused Encounters, a Part)
   PL: Osiągnij 99 mocy Oparzenia na 1 wrogu\n(bez specjalnego Oparzenia; w Walce skupionej liczy się część)
207. [Interfejs i ustawienia [mission_ui_condition_tags_201005007] — tekst] 적 1명에게 부여된 출혈 위력 99 달성\n(특수 출혈 제외, 집중 전투인 경우 부위로 체크)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005007].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Raise 1 enemy's Bleed Potency to 99\n(excluding 'Unique Bleed'; in Focused Encounters, a Part)
   PL: Osiągnij 99 mocy Krwawienia na 1 wrogu\n(bez specjalnego Krwawienia; w Walce skupionej liczy się część)
208. [Interfejs i ustawienia [mission_ui_condition_tags_201005008] — tekst] 적 1명에게 부여된 진동 위력 99 달성\n(특수 진동 제외, 집중 전투인 경우 부위로 체크)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005008].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Raise 1 enemy's Tremor Potency to 99\n(excluding 'Unique Tremor'; in Focused Encounters, a Part)
   PL: Osiągnij 99 mocy Drżenia na 1 wrogu\n(bez specjalnego Drżenia; w Walce skupionej liczy się część)
209. [Interfejs i ustawienia [mission_ui_condition_tags_201005009] — tekst] 적 1명에게 부여된 파열 위력 99 달성\n(특수 파열 제외, 집중 전투인 경우 부위로 체크)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005009].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Raise 1 enemy's Rupture Potency to 99\n(excluding 'Unique Rupture'; in Focused Encounters, a Part)
   PL: Osiągnij 99 mocy Rozerwania na 1 wrogu\n(bez specjalnego Rozerwania; w Walce skupionej liczy się część)
210. [Interfejs i ustawienia [mission_ui_condition_tags_201005010] — tekst] 적 1명에게 부여된 침잠 위력 99 달성\n(특수 침잠 제외, 집중 전투인 경우 부위로 체크)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005010].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Raise 1 enemy's Sinking Potency to 99\n(excluding 'Unique Sinking'; in Focused Encounters, a Part)
   PL: Osiągnij 99 mocy Zatonięcia na 1 wrogu\n(bez specjalnego Zatonięcia; w Walce skupionej liczy się część)
211. [Interfejs i ustawienia [mission_ui_condition_tags_201005011] — tekst] 아군 1명에게 부여된 호흡 위력 99 달성
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005011].content
   limit: do 120 znaków
   EN: Raise 1 ally's Poise Potency to 99
   PL: Osiągnij 99 mocy Oddechu na 1 sojuszniku
212. [Interfejs i ustawienia [mission_ui_condition_tags_201005012] — tekst] 아군 1명에게 부여된 충전 위력 10 달성 (특수 충전 포함, 위력 고정인 특수 충전 제외)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005012].content
   limit: do 150 znaków
   EN: Raise 1 ally's Charge Potency to 10 (including 'Unique Charge', excluding 'Unique Charge' with fixed Potency)
   PL: Osiągnij 10 mocy Ładunku na 1 sojuszniku (liczy się specjalny Ładunek, poza specjalnym Ładunkiem o stałej mocy)
213. [Interfejs i ustawienia [mission_ui_condition_tags_201005013] — tekst] 아군 1명이 보스 스테이지에서 최대 체력의 80%에 해당하는 피해를 받고 생존한 상태로 보스 처치 (각 층의 마지막 스테이지 해당)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005013].content
   limit: do 220 znaków
   EN: Win a boss Encounter after 1 ally takes damage equivalent to 80%+ of its max HP. The said ally must survive the Encounter (applies to the last Encounter of each Floor)
   PL: 1 sojusznik otrzymuje w etapie z bossem obrażenia równe 80% maks. HP, przeżywa i boss zostaje pokonany (dotyczy ostatniego etapu każdego piętra)
214. [Interfejs i ustawienia [mission_ui_condition_tags_201005014_5] — tekst] 전투 중 적이 10명 이상이 되었을 때, 해당 한 턴 동안 10명 이상의 적 모두 처치 (집중 전투인 경우, 본체를 기준으로 판정)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005014_5].content
   limit: do 210 znaków
   EN: Defeat all enemies in the Turn where 10 or more enemies are on the battlefield (in Focused Encounters, a Core and its connected Parts count as a single target)
   PL: Gdy w walce jest co najmniej 10 wrogów, pokonaj ich wszystkich w tej jednej turze (w Walce skupionej liczy się korpus)
215. [Interfejs i ustawienia [mission_ui_condition_tags_201005015_5] — tekst] 공격 스킬 1개로 2개 이상의 부위를 동시에 흐트러짐 상태 또는 부위 파괴 상태로 만들기
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005015_5].content
   limit: do 120 znaków
   EN: Use a single Attack Skill to either Stagger or Part Break 2 or more Parts, simultaneously
   PL: 1 umiejętnością ataku wprowadź co najmniej 2 części naraz w przełamanie lub zniszcz je
216. [Interfejs i ustawienia [mission_ui_condition_tags_201005016_5] — tekst] 한 대상에게 부정적인 효과 10개 부여한 채 전투 승리
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005016_5].content
   limit: do 120 znaków
   EN: Win an Encounter after inflicting 10 types of negative effects on a single target
   PL: Wygraj walkę, nałożywszy na jeden cel 10 negatywnych efektów
217. [Interfejs i ustawienia [mission_ui_condition_tags_201005017_5] — tekst] 거울 던전 1회 플레이에서 ‘인연 얽힘’ E.G.O 기프트의 효과를 발동하고 스테이지 5회 클리어
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005017_5].content
   limit: do 150 znaków
   EN: In a single run, clear 5 Stages after activating the effects of the E.G.O Gift 'Entangled Fate' in each of them
   PL: W 1 rozgrywce ukończ 5 etapów po aktywowaniu w każdym efektu E.G.O Gift “Splątane więzi”
218. [Interfejs i ustawienia [mission_ui_condition_tags_201005018_5] — tekst] 술 관련 E.G.O 기프트 중 5종 이상 들고 ‘이상진역’ 테마팩의 보스 처치\n(원목 술잔, 초록빛 결실, 고혈, 흔들리는 술통, 잔향, 낙수의 잔, 폭우, 데블스 셰어, 엔젤스 컷, 크랲게 뇌수 담금주, 소흥주 중 5종)
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005018_5].content
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Defeat the "Abnormal Seismic Zone" Theme Pack boss while carrying 5 or more liquor-related E.G.O Gifts: "Hardwood Liquor Cup," "Green Spirit," "Blood, Sweat, and Tears," "Wobbling Keg," "Reverberation," "Chalice of Trickle-down," "Downpour," "Devil's Share," "Angel's Cut," "Trash Crab Brain Wine," "Shaoxing Wine"
   PL: Pokonaj bossa Theme Pack “Strefa osobliwych wstrząsów”, mając co najmniej 5 E.G.O Giftów związanych z alkoholem\n(5 z: Czarka z surowego drewna, Zielony Plon, Krwawica, Chwiejąca się beczka, Ulotna Woń, Kielich Skapywania, Ulewa, Devil’s Share, Angel’s Cut, Nalewka na móżdżku śmieciokraba, Wino Shaoxing)
219. [Interfejs i ustawienia [mission_ui_condition_tags_201005019_5] — tekst] 약지 소속 인격을 2명 이상 편성한 상태에서 해당 인격 중 1명이 ‘수작’ E.G.O 기프트로 ‘훌륭한 미감’ 효과 얻고 전투 승리
   źródło: UI_Mission_MirrorDungeon5Event.json :: dataList[id=mission_ui_condition_tags_201005019_5].content
   limit: do 210 znaków
   EN: With 2 or more The Ring Identities in your Loadout, win an Encounter after having one of them gain 'Exquisite Aesthetics' with 'Exquisite Artwork' E.G.O Gift
   PL: Mając w składzie co najmniej 2 Tożsamości Serdecznego Palca, wygraj walkę po tym, jak jedna z nich zyska “Wyborny smak” dzięki E.G.O Gift “Znakomite dzieło”

## Interfejs i ustawienia: UI_Mission_MirrorDungeon6Event
- plik gry: `UI_Mission_MirrorDungeon6Event.json`

220. [Interfejs i ustawienia [mission_ui_condition_tags_201001025] — tekst] 테마팩 한정 합성 기프트를 {0}개 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201001025].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Theme Pack exclusive Fusion E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} Giftami z fuzji tylko dla Theme Pack
221. [Interfejs i ustawienia [mission_ui_condition_tags_201001026] — tekst] 5티어 기프트 혹은 EX티어 기프트를 {0}종 이상 보유하고 거울 던전 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201001026].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0}+ Tier 5 or EX E.G.O Gifts
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym z co najmniej {0} rodzajami Giftów 5. tieru lub tieru EX
222. [Interfejs i ustawienia [mission_ui_condition_tags_201002004] — tekst] 거울 던전을 {0}층까지 {1}회 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201002004].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon up to Floor {0} {1} time(s)
   PL: Ukończ Loch Lustra do {0}. piętra: {1} razy
223. [Interfejs i ustawienia [mission_ui_condition_tags_201002005] — tekst] 거울 던전 1회 플레이에서 거울 굴절 철도 관련 테마팩 {0}종 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201002005].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear {0} Refraction Railway related Theme Packs in a single Mirror Dungeon run
   PL: W 1 rozgrywce w Lochu Lustra ukończ {0} Theme Packów związanych z Koleją Refrakcyjną
224. [Interfejs i ustawienia [mission_ui_condition_tags_201002006] — tekst] 거울 던전 1회 플레이에서 챕터 이름과 동일한 스토리 관련 테마팩 {0}종 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201002006].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear {0} or more Story Theme Packs with Canto names in a single Mirror Dungeon run
   PL: W 1 rozgrywce w Lochu Lustra ukończ {0} fabularnych Theme Packów o nazwach rozdziałów
225. [Interfejs i ustawienia [mission_ui_condition_tags_201003019] — tekst] 클리어 시점에 T사 소속 인격 {0}명과 유로지비 소속 인격 {1}명을 편성된 상태로 거울 던전 {2}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201003019].content
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}
   EN: Clear Mirror Dungeon at Floor {2} or higher with {0}+ T Corp. and {1}+ Yurodiviye Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {2} lub wyższym, mając przy ukończeniu w składzie {0} Tożsamości z T Corp. i {1} Tożsamości Jurodiwych (bez wypożyczonego składu)
226. [Interfejs i ustawienia [mission_ui_condition_tags_201003020] — tekst] 클리어 시점에 R사 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201003020].content
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more R Corp. Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości z R Corp. (bez wypożyczonego składu)
227. [Interfejs i ustawienia [mission_ui_condition_tags_201003021] — tekst] 클리어 시점에 츠바이 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201003021].content
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Zwei Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości Zwei (bez wypożyczonego składu)
228. [Interfejs i ustawienia [mission_ui_condition_tags_201003022] — tekst] 클리어 시점에 섕크 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201003022].content
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Cinq Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości Cinq (bez wypożyczonego składu)
229. [Interfejs i ustawienia [mission_ui_condition_tags_201003023] — tekst] 클리어 시점에 장미 스패너 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201003023].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Rosespanner Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości Różanego Klucza (bez wypożyczonego składu)
230. [Interfejs i ustawienia [mission_ui_condition_tags_201003024] — tekst] 클리어 시점에 흑수 인격이 {0}명 이상 편성된 상태로 거울 던전 {1}층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201003024].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Clear Mirror Dungeon at Floor {1} or higher with {0} or more Heishou Pack Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze {1} lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości Heishou (bez wypożyczonego składu)
231. [Interfejs i ustawienia [mission_ui_condition_tags_201003025] — tekst] ‘쥐어들 자 싱클레어’ 인격을 포함하여 N사 광신도 소속 인격을 {0}명 이상 편성한 상태(대기 인원 포함)에서 ‘마주하지 않는’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201003025].content
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defeat the 'The Unconfronting' Theme Pack boss with {0} or more N Corp. Fanatic Identities, including 'The One Who Shall Grip Sinclair', in your Loadout (Counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej {0} Tożsamości Fanatyków N Corp., w tym Sinclaira “Ten, który będzie dzierżył” (z rezerwowymi), pokonaj bossa Theme Pack “Unikający” (bez wypożyczonego składu)
232. [Interfejs i ustawienia [mission_ui_condition_tags_201003026] — tekst] ‘개화 E.G.O:: 동백 이상’ 인격을 포함하여 기술해방연합 소속 인격을 {0}명 이상 편성한 상태(대기 인원 포함)에서 ‘변하지 않는’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201003026].content
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defeat the 'The Unchanging' Theme Pack boss with {0} or more Technology Liberation Alliance Identities, including 'Effloresced E.G.O::Spicebush Yi Sang', in your Loadout (Counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej {0} Tożsamości Sojuszu Wyzwolenia Techniki, w tym Yi Sanga “Rozkwitłe E.G.O::Kamelia” (z rezerwowymi), pokonaj bossa Theme Pack “Niezmienny” (bez wypożyczonego składu)
233. [Interfejs i ustawienia [mission_ui_condition_tags_201003027] — tekst] ‘피쿼드호 선장 이스마엘’ 인격을 포함하여 피쿼드호 소속 인격을 {0}명 이상 편성한 상태(대기 인원 포함)에서 ‘악으로 규정되는’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201003027].content
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defeat the 'The Evil Defining' Theme Pack boss with {0} or more of The Pequod Identities, including 'The Pequod Captain Ishmael', in your Loadout (Counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej {0} Tożsamości z Pequoda, w tym Ishmael “Kapitan Pequoda” (z rezerwowymi), pokonaj bossa Theme Pack “Uznana za zło” (bez wypożyczonego składu)
234. [Interfejs i ustawienia [mission_ui_condition_tags_201003028] — tekst] ‘홍원 군주 홍루’, ‘가주 후보 이스마엘’ 인격 2명과 흑수 인격 최소 4명을 합하여 {0}명 이상 편성한 상태(대기 인원 포함)에서 ‘바라볼 수 밖에 없는’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201003028].content
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defeat the 'The Surrendered Witnessing' Theme Pack boss with {0} or more Identities Deployed. (Team must include 'The Lord of Hongyuan Hong Lu', 'Family Hierarch Candidate Ishmael', and at least 4 Heishou Pack Identities; counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie łącznie co najmniej {0} Tożsamości (2: Hong Lu “Władca Hongyuan” i Ishmael “Kandydat na głowę rodu” oraz co najmniej 4 Tożsamości Heishou; z rezerwowymi), pokonaj bossa Theme Pack “Skazany na patrzenie” (bez wypożyczonego składu)
235. [Interfejs i ustawienia [mission_ui_condition_tags_201003029] — tekst] 대여 편성을 사용하여 거울 던전 {0}층 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201003029].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Mirror Dungeon Floor {0} using a Rental Team
   PL: Ukończ piętro {0} Lochu Lustra, używając wypożyczonego składu
236. [Interfejs i ustawienia [mission_ui_condition_tags_201004007] — tekst] 아군 1명의 스킬 1과 스킬 2를 상점에서 전부 스킬 3로 교환하고 {0}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201004007].content
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: For 1 ally, replace all of their Skill 1 and Skill 2 copies with Skill 3 in the Shop; then, clear Mirror Dungeon at Floor {0} or higher
   PL: W sklepie wymień 1 sojusznikowi wszystkie umiejętności 1 i 2 na umiejętności 3 i ukończ piętro {0} lub wyższe
237. [Interfejs i ustawienia [mission_ui_condition_tags_201004008] — tekst] 거울 던전 1회 플레이에서 합성을 누적 {0}회 진행하고 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201004008].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: In a single run, use the Fusion function at least {0} times and clear Mirror Dungeon at Floor {1} or higher
   PL: W 1 rozgrywce w Lochu Lustra przeprowadź łącznie {0} fuzji i ukończ piętro {1} lub wyższe
238. [Interfejs i ustawienia [mission_ui_condition_tags_201004009] — tekst] 클리어한 층의 상점에서 보유 코스트가 0인 상태로 거울 던전 {0}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201004009].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Mirror Dungeon at Floor {0} or higher with 0 Cost when exiting the Store on your final floor.
   PL: Ukończ Loch Lustra na piętrze {0} lub wyższym, wychodząc ze sklepu ostatniego piętra z 0 Cost
239. [Interfejs i ustawienia [mission_ui_condition_tags_201005016_6] — tekst] 스킬 1회 사용으로 적에게 {0} 이상의 스킬 피해 가하기 (보호막 피해, 스킬 적중시 발동되는 침잠 쇄도 및 시간 유예 피해 포함, 키워드 피해를 포함한 그 외 피해 제외)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201005016_6].content
   (powtórzenie elementu 201 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
240. [Interfejs i ustawienia [mission_ui_condition_tags_201005017_6] — tekst] 거울 던전 1회 플레이에서 모든 인격 레벨 {0} 이상으로 {1}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201005017_6].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: In a single run, Clear Mirror Dungeon at Floor {1} or higher with all Identities at Level {0}+
   PL: W 1 rozgrywce ukończ piętro {1} lub wyższe, mając wszystkie Tożsamości na poziomie co najmniej {0}
241. [Interfejs i ustawienia [mission_ui_condition_tags_201005018_6] — tekst] 1회 전투에서 첫번째 턴에 {0}명의 수감자가 남아있는 모든 코인으로 메인 타겟에게 크리티컬 공격 적중하기
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201005018_6].content
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: In an Encounter, have {0} Sinners Hit the main target Critically with all of their remaining Coins in the first turn
   PL: W 1 walce niech w pierwszej turze {0} Grzeszników trafi krytycznie główny cel wszystkimi pozostałymi monetami
242. [Interfejs i ustawienia [mission_ui_condition_tags_201005019_6] — tekst] 1회 전투에서 합 위력 {0} 이상 달성하기
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201005019_6].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: In an Encounter, reach Clash Power {0} or higher
   PL: W 1 walce osiągnij siłę starcia co najmniej {0}
243. [Interfejs i ustawienia [mission_ui_condition_tags_201005020] — tekst] 거울 던전 {0}층 이상의 보스 전투에서 {1}턴 이후에 강요된 무게 기프트의 효과를 발동시키고 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201005020].content
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: In a Mirror Dungeon boss fight at Floor {0} or higher, activate the effect of Imposed Weight E.G.O Gift after {1} turns, then clear the Encounter
   PL: W walce z bossem na piętrze {0} lub wyższym Lochu Lustra aktywuj efekt Giftu Narzucony ciężar po {1}. turze i ukończ walkę
244. [Interfejs i ustawienia [mission_ui_condition_tags_201005021] — tekst] 한 턴에 {0}종류의 죄악 속성 스킬 장착하기
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201005021].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: In a single turn, equip {0}+ Skills with different types of Sin Affinities at once
   PL: W jednej turze ustaw umiejętności {0} różnych typów grzechów
245. [Interfejs i ustawienia [mission_ui_condition_tags_201005022] — tekst] 1회 전투에서 한 수감자의 속도 {0} 이상 달성
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201005022].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: In an Encounter, reach a Speed value of {0} or higher with a Sinner
   PL: W 1 walce osiągnij 1 Grzesznikiem szybkość co najmniej {0}
246. [Interfejs i ustawienia [mission_ui_condition_tags_201006001] — tekst] ‘레벨 강화’ 제약 1개 이상 선택하여 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006001].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon with 1 or more 'Level Boost' Adversities
   PL: Ukończ Loch Lustra z co najmniej 1 ograniczeniem “Wzmocnienie poziomu”
247. [Interfejs i ustawienia [mission_ui_condition_tags_201006002] — tekst] ‘쇠약’ 제약 1개 이상 선택하여 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006002].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon with 1 or more 'Frailness' Adversities
   PL: Ukończ Loch Lustra z co najmniej 1 ograniczeniem “Osłabienie”
248. [Interfejs i ustawienia [mission_ui_condition_tags_201006003] — tekst] ‘불꽃 낙인’ 제약 1개 이상 선택하여 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006003].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon with 1 or more 'Mark of Fire' Adversities
   PL: Ukończ Loch Lustra z co najmniej 1 ograniczeniem “Piętno Ognia”
249. [Interfejs i ustawienia [mission_ui_condition_tags_201006004] — tekst] ‘인플레이션’ 제약 1개 이상 선택하여 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006004].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon with 1 or more 'Inflation' Adversities
   PL: Ukończ Loch Lustra z co najmniej 1 ograniczeniem “Inflacja”
250. [Interfejs i ustawienia [mission_ui_condition_tags_201006005] — tekst] ‘자아 간섭’ 제약 1개 이상 선택하여 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006005].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon with 1 or more 'Ego Interference' Adversities
   PL: Ukończ Loch Lustra z co najmniej 1 ograniczeniem “Zakłócenie Ego”
251. [Interfejs i ustawienia [mission_ui_condition_tags_201006006] — tekst] ‘정신 착란’ 제약 1개 이상 선택하여 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006006].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon with 1 or more 'Mental Psychosis' Adversities
   PL: Ukończ Loch Lustra z co najmniej 1 ograniczeniem “Zamroczenie umysłu”
252. [Interfejs i ustawienia [mission_ui_condition_tags_201006007] — tekst] ‘신경 촉진’ 제약 1개 이상 선택하여 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006007].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon with 1 or more 'Nerve Acceleration' Adversities
   PL: Ukończ Loch Lustra z co najmniej 1 ograniczeniem “Pobudzenie nerwów”
253. [Interfejs i ustawienia [mission_ui_condition_tags_201006008] — tekst] ‘정신력 고갈’ 제약 1개 이상 선택하여 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006008].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon with 1 or more 'SP Fatigue' Adversities
   PL: Ukończ Loch Lustra z co najmniej 1 ograniczeniem “Wyczerpanie Poczytalności”
254. [Interfejs i ustawienia [mission_ui_condition_tags_201006009] — tekst] ‘진동 차단’ 제약 선택하여 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006009].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon with 1 or more 'Tremor Barrier' Adversities
   PL: Ukończ Loch Lustra z ograniczeniem “Blokada Drżenia”
255. [Interfejs i ustawienia [mission_ui_condition_tags_201006010] — tekst] ‘생명력 증폭’ 제약 선택하여 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006010].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon with 1 or more 'Vitality Boost' Adversities
   PL: Ukończ Loch Lustra z ograniczeniem “Spotęgowana żywotność”
256. [Interfejs i ustawienia [mission_ui_condition_tags_201006011] — tekst] ‘파괴력’ 제약 선택하여 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006011].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon with 1 or more 'Brutality' Adversities
   PL: Ukończ Loch Lustra z ograniczeniem “Siła niszcząca”
257. [Interfejs i ustawienia [mission_ui_condition_tags_201006012] — tekst] 제약 점수 {0}점 이상으로 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201006012].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Mirror Dungeon with {0} or higher Adversity Score
   PL: Ukończ Loch Lustra z wynikiem ograniczeń co najmniej {0}
258. [Interfejs i ustawienia [mission_ui_condition_tags_201000001] — tekst] 모든 업적 달성 (히든 업적은 포함하지 않음)
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201000001].content
   limit: do 120 znaków
   EN: Clear All Achievements (Not counting Achievements in the "Hidden" category)
   PL: Zdobądź wszystkie osiągnięcia (bez ukrytych)
259. [Interfejs i ustawienia [ui_condition_clear_201100001_CLEAR] — tekst] 히든 노드 클리어 - 돈키호테
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=ui_condition_clear_201100001_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - Don Quixote
   PL: Ukończ ukryty węzeł - Don Quixote
260. [Interfejs i ustawienia [ui_condition_clear_201100002_CLEAR] — tekst] 히든 노드 클리어 - 뇌횡
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=ui_condition_clear_201100002_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - Lei Heng
   PL: Ukończ ukryty węzeł - Lei Heng
261. [Interfejs i ustawienia [ui_condition_clear_201100003_CLEAR] — tekst] 히든 노드 클리어 - 리카르도
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=ui_condition_clear_201100003_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - Ricardo
   PL: Ukończ ukryty węzeł - Ricardo
262. [Interfejs i ustawienia [ui_condition_clear_201100004_CLEAR] — tekst] 히든 노드 클리어 - 꼬미와 베르길리우스
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=ui_condition_clear_201100004_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - Kkomi & Vergilius
   PL: Ukończ ukryty węzeł - Kkomi i Vergilius
263. [Interfejs i ustawienia [mission_ui_condition_tags_201100005] — tekst] E.G.O 기프트 기록집의 EX등급 E.G.O 기프트 부 해금
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201100005].content
   limit: do 120 znaków
   EN: Unlock the EX-Tier E.G.O Gift "Wealth" in the E.G.O Gift Compendium
   PL: Odblokuj E.G.O Gift tieru EX “Bogactwo” w Kompendium E.G.O Giftów
264. [Interfejs i ustawienia [mission_ui_condition_tags_201100006] — tekst] E.G.O 기프트 기록집의 EX등급 E.G.O 기프트 어떤 철학 해금
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=mission_ui_condition_tags_201100006].content
   limit: do 120 znaków
   EN: Unlock the EX-Tier E.G.O Gift "A Certain Philosophy" in the E.G.O Gift Compendium
   PL: Odblokuj E.G.O Gift tieru EX “Pewna filozofia” w Kompendium E.G.O Giftów
265. [Interfejs i ustawienia [ui_condition_clear_201100001_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=ui_condition_clear_201100001_NONE].content
   limit: do 120 znaków
   EN: Clear Hidden Node - ???
   PL: Ukończ ukryty węzeł - ???
266. [Interfejs i ustawienia [ui_condition_clear_201100002_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=ui_condition_clear_201100002_NONE].content
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Interfejs i ustawienia [ui_condition_clear_201100003_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=ui_condition_clear_201100003_NONE].content
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Interfejs i ustawienia [ui_condition_clear_201100004_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon6Event.json :: dataList[id=ui_condition_clear_201100004_NONE].content
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Interfejs i ustawienia: UI_Mission_MirrorDungeon7Event
- plik gry: `UI_Mission_MirrorDungeon7Event.json`

269. [Interfejs i ustawienia [mission_ui_condition_tags_201001027] — tekst] 익스트림 난이도 테마팩 {0}개 이상 해금
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201001027].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Unlock {0} or more EXTREME Difficulty Theme Packs
   PL: Odblokuj co najmniej {0} Theme Packów na poziomie Extreme
270. [Interfejs i ustawienia [mission_ui_condition_tags_201006013] — tekst] E.G.O 기프트 ‘달의 기억’을 획득한 적 없이 거울 던전 15층 클리어
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201006013].content
   limit: do 120 znaków
   EN: Clear Floor 15 of the Mirror Dungeon without obtaining E.G.O Gift 'Lunar Memory'
   PL: Ukończ piętro 15 Lochu Lustra, ani razu nie zdobywając E.G.O Gift “Pamięć księżyca”
271. [Interfejs i ustawienia [mission_ui_condition_tags_201004010] — tekst] 스킬 교체 관측을 1회 이상 사용하고 거울 던전 5층 이상 클리어
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201004010].content
   limit: do 120 znaków
   EN: Clear Mirror Dungeon at Floor 5 or higher after using the Skill Search function once or more
   PL: Użyj co najmniej raz obserwacji wymiany umiejętności i ukończ piętro 5 lub wyższe Lochu Lustra
272. [Interfejs i ustawienia [mission_ui_condition_tags_201003030] — tekst] 클리어 시점에 리우 협회 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 5층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201003030].content
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Mirror Dungeon at Floor 5 or higher with {0} or more Liu Assoc. Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze 5 lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości ze Stowarzyszenia Liu (bez wypożyczonego składu)
273. [Interfejs i ustawienia [mission_ui_condition_tags_201003031] — tekst] 클리어 시점에 중지 소속 인격이 {0}명 이상 편성된 상태로 거울 던전 5층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201003031].content
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Mirror Dungeon at Floor 5 or higher with {0} or more The Middle Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze 5 lub wyższym, mając przy ukończeniu w składzie co najmniej {0} Tożsamości Środkowego Palca (bez wypożyczonego składu)
274. [Interfejs i ustawienia [mission_ui_condition_tags_201003032] — tekst] ‘LCB 수감자 료슈’ 인격과 거미집 소속 인격을 3명 이상 편성한 상태(대기인원은 포함하지 않음)에서 ‘현혹, 방황, 불신’, ‘교본’, ‘검과 작품’, ‘끊어지지 않는’ 테마팩의 보스 4종 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201003032].content
   limit: do 330 znaków
   EN: Defeat the 4 'Charm, Wander, Doubt,' 'Textbook,' 'Blade and Artwork,' and 'The Unsevering' Theme Pack bosses with 3 or more The House of Spiders Identities, with 'LCB Sinner Ryōshū', in your Loadout (Not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej 3 Tożsamości Domu Pająków oraz Ryōshū “Grzesznik LCB” (bez rezerwowych), pokonaj 4 bossów Theme Packów “Oczarowanie, błądzenie, nieufność”, “Podręcznik”, “Miecz i dzieło”, “Nierozerwana” (bez wypożyczonego składu)
275. [Interfejs i ustawienia [mission_ui_condition_tags_201003033] — tekst] ‘와일드헌트 히스클리프’ 인격을 포함하여 워더링하이츠 소속 인격을 3명 편성한 상태(대기인원은 포함하지 않음)에서 ‘마음이 어긋나는’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201003033].content
   limit: do 260 znaków
   EN: Defeat the 'The Heartbreaking' Theme Pack boss with 3 or more Wuthering Heights Identities, including 'Wild Hunt Heathcliff', in your Loadout (Not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie 3 Tożsamości z Wichrowych Wzgórz, w tym Heathcliffa “Wild Hunt” (bez rezerwowych), pokonaj bossa Theme Pack “Rozdarty” (bez wypożyczonego składu)
276. [Interfejs i ustawienia [mission_ui_condition_tags_201003034] — tekst] ‘서부 섕크 협회 3과 뫼르소’, ‘서부 츠바이 협회 3과 싱클레어’, ‘송곳니 사냥 사무소 해결사 홍루’, ‘불주먹 사무소 생존자 그레고르’ 인격을 4명 편성한 상태(대기인원은 포함하지 않음)에서 ‘끝나지 않는 행렬’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201003034].content
   limit: do 360 znaków
   EN: Defeat the 'The Infinite Procession' Theme Pack boss with 'Cinq West Section 3 Meursault,' 'Zwei West Section 3 Sinclair,' 'Fanghunt Office Fixer Hong Lu,' and 'Firefist Office Survivor Gregor' Identities in your Loadout (Not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie 4 Tożsamości: Meursault “Zachodnia Sekcja 3 Stowarzyszenia Cinq”, Sinclair “Zachodnia Sekcja 3 Stowarzyszenia Zwei”, Hong Lu “Fikser Biura Łowców Kłów” i Gregor “Ocalały z Biura Ognista Pięść” (bez rezerwowych), pokonaj bossa Theme Pack “Niekończący się pochód” (bez wypożyczonego składu)
277. [Interfejs i ustawienia [mission_ui_condition_tags_201003035] — tekst] 혈귀 인격을 4명 이상 편성한 상태(대기인원은 포함하지 않음)에서 ‘워프특급 살인사건 BokGak’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201003035].content
   limit: do 230 znaków
   EN: Defeat the 'Murder on the WARP Express BokGak' Theme Pack boss with 4 or more Bloodfiend Identities in your Loadout (Not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej 4 Tożsamości Krwiopijców (bez rezerwowych), pokonaj bossa Theme Pack “Morderstwo w Warp Expressie BokGak” (bez wypożyczonego składu)
278. [Interfejs i ustawienia [mission_ui_condition_tags_201003036] — tekst] 기계 융화 생명체 인격을 2명 이상 편성한 상태(대기인원은 포함하지 않음)에서 ‘마주하지 않는’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201003036].content
   limit: do 220 znaków
   EN: Defeat the 'The Unconfronting' Theme Pack boss with 2 or more Mechanical Amalgam Identities in your Loadout (Not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej 2 Tożsamości istot zespolonych z maszyną (bez rezerwowych), pokonaj bossa Theme Pack “Unikający” (bez wypożyczonego składu)
279. [Interfejs i ustawienia [mission_ui_condition_tags_201003037] — tekst] 히스클리프와 돈키호테의 인격만 전투에 참여한 상태(대기인원은 포함하지 않음)에서 ‘20번구의 기적 BokGak’ 테마팩의 보스 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201003037].content
   limit: do 230 znaków
   EN: Defeat the 'Miracle in District 20 BokGak' Theme Pack boss with only Heathcliff and Don Quixote Identities on the field (Not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w walce wyłącznie Tożsamości Heathcliffa i Don Quixote (bez rezerwowych), pokonaj bossa Theme Pack “Cud w Dystrykcie 20 BokGak” (bez wypożyczonego składu)
280. [Interfejs i ustawienia [mission_ui_condition_tags_201003038] — tekst] T사 소속 인격을 2명 이상 편성한 상태(대기인원은 포함하지 않음)에서 ‘시간 살인 시간 BokGak’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201003038].content
   limit: do 210 znaków
   EN: Defeat the 'Timekilling Time BokGak' Theme Pack boss with 2 or more T Corp. Identities in your Loadout (Not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej 2 Tożsamości z T Corp. (bez rezerwowych), pokonaj bossa Theme Pack “Czas zabijania czasu BokGak” (bez wypożyczonego składu)
281. [Interfejs i ustawienia [mission_ui_condition_tags_201003039] — tekst] ‘와일드헌트 히스클리프’ 인격을 편성한 상태(대기인원은 포함하지 않음)에서 ‘아름다운 목소리’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201003039].content
   limit: do 200 znaków
   EN: Defeat the 'A Beautiful Voice' Theme Pack boss with 'Wild Hunt Heathcliff' Identity on the field (Not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie Heathcliffa “Wild Hunt” (bez rezerwowych), pokonaj bossa Theme Pack “Piękny głos” (bez wypożyczonego składu)
282. [Interfejs i ustawienia [mission_ui_condition_tags_201003040] — tekst] ‘라만차랜드 실장 돈키호테’ 인격을 편성한 상태(대기인원은 포함하지 않음)에서 ‘워프특급 살인사건’, ‘워프특급 살인사건 BokGak’, ‘다시 열린 라만차랜드’, ‘끝나지 않는 행렬’, ‘꿈이 끝나는’ 테마팩의 보스 5종 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=mission_ui_condition_tags_201003040].content
   limit: do 390 znaków
   EN: Defeat the 5 'Murder on the WARP Express,' 'Murder on the WARP Express BokGak,' 'La Manchaland Re-opening,' 'The Infinite Procession,' and 'The Dream Ending' Theme Pack bosses with 'The Manager of La Manchaland Don Quixote' Identity on the field (Not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie Don Quixote “Zarządca La Manchalandu” (bez rezerwowych), pokonaj 5 bossów Theme Packów “Morderstwo w Warp Expressie”, “Morderstwo w Warp Expressie BokGak”, “La Manchaland znów otwarte”, “Niekończący się pochód”, “Przebudzona” (bez wypożyczonego składu)
283. [Interfejs i ustawienia [ui_condition_clear_201100007_CLEAR] — tekst] 히든 노드 클리어 - 거미집 엄지
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100007_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - The House of Spiders: The Thumb
   PL: Ukończ ukryty węzeł - Dom Pająków: Kciuk
284. [Interfejs i ustawienia [ui_condition_clear_201100008_CLEAR] — tekst] 히든 노드 클리어 - 거미집 검지
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100008_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - The House of Spiders: The Index
   PL: Ukończ ukryty węzeł - Dom Pająków: Wskaziciel
285. [Interfejs i ustawienia [ui_condition_clear_201100009_CLEAR] — tekst] 히든 노드 클리어 - 거미집 중지
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100009_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - The House of Spiders: The Middle
   PL: Ukończ ukryty węzeł - Dom Pająków: Środkowy Palec
286. [Interfejs i ustawienia [ui_condition_clear_201100010_CLEAR] — tekst] 히든 노드 클리어 - 거미집 약지
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100010_CLEAR].content
   limit: do 120 znaków
   EN: Clear Hidden Node - The House of Spiders: The Ring
   PL: Ukończ ukryty węzeł - Dom Pająków: Serdeczny Palec
287. [Interfejs i ustawienia [ui_condition_clear_201100011_CLEAR] — tekst] 저주 E.G.O 기프트를 정화하여 E.G.O 기프트 기록집의 E.G.O 기프트 신검합일 해금
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100011_CLEAR].content
   limit: do 120 znaków
   EN: Purify a Cursed E.G.O Gift and unlock "One with the Blade" in the E.G.O Gift Compendium
   PL: Oczyść przeklęty E.G.O Gift i odblokuj “Jedność ciała i miecza” w Kompendium E.G.O Giftów
288. [Interfejs i ustawienia [ui_condition_clear_201100012_CLEAR] — tekst] 저주 E.G.O 기프트를 정화하여 E.G.O 기프트 기록집의 E.G.O 기프트 황금빛 시간 해금
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100012_CLEAR].content
   limit: do 120 znaków
   EN: Purify a Cursed E.G.O Gift and unlock "Golden Hour" in the E.G.O Gift Compendium
   PL: Oczyść przeklęty E.G.O Gift i odblokuj “Złocisty czas” w Kompendium E.G.O Giftów
289. [Interfejs i ustawienia [ui_condition_clear_201100013_CLEAR] — tekst] 저주 E.G.O 기프트를 정화하여 E.G.O 기프트 기록집의 E.G.O 기프트 가능성 해금
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100013_CLEAR].content
   limit: do 120 znaków
   EN: Purify a Cursed E.G.O Gift and unlock "Potentialities" in the E.G.O Gift Compendium
   PL: Oczyść przeklęty E.G.O Gift i odblokuj “Możliwości” w Kompendium E.G.O Giftów
290. [Interfejs i ustawienia [ui_condition_clear_201100007_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100007_NONE].content
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
291. [Interfejs i ustawienia [ui_condition_clear_201100008_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100008_NONE].content
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
292. [Interfejs i ustawienia [ui_condition_clear_201100009_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100009_NONE].content
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
293. [Interfejs i ustawienia [ui_condition_clear_201100010_NONE] — tekst] 히든 노드 클리어 - ???
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100010_NONE].content
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Interfejs i ustawienia [ui_condition_clear_201100011_NONE] — tekst] 저주 E.G.O 기프트를 정화하여 E.G.O 기프트 기록집의 E.G.O 기프트 ??? 해금
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100011_NONE].content
   limit: do 120 znaków
   EN: Purify a Cursed E.G.O Gift and unlock ??? in the E.G.O Gift Compendium
   PL: Oczyść przeklęty E.G.O Gift i odblokuj “???” w Kompendium E.G.O Giftów
295. [Interfejs i ustawienia [ui_condition_clear_201100012_NONE] — tekst] 저주 E.G.O 기프트를 정화하여 E.G.O 기프트 기록집의 E.G.O 기프트 ??? 해금
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100012_NONE].content
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Interfejs i ustawienia [ui_condition_clear_201100013_NONE] — tekst] 저주 E.G.O 기프트를 정화하여 E.G.O 기프트 기록집의 E.G.O 기프트 ??? 해금
   źródło: UI_Mission_MirrorDungeon7Event.json :: dataList[id=ui_condition_clear_201100013_NONE].content
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Interfejs i ustawienia: UI_Mission_MirrorDungeon8Event
- plik gry: `UI_Mission_MirrorDungeon8Event.json`

297. [Interfejs i ustawienia [mission_ui_condition_tags_201004011] — tekst] 1번의 상점 방문에서 기프트 구매로 코스트 {0}을 한 번에 사용하고 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201004011].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Mirror Dungeon after spending {0} Cost on E.G.O Gifts in a single Shop visit
   PL: Wydaj {0} Cost na Gifty podczas 1 wizyty w sklepie i ukończ Loch Lustra
298. [Interfejs i ustawienia [mission_ui_condition_tags_201004012] — tekst] 거울 던전 1회 플레이에서 상점에서 기프트 판매로 총합 코스트 {0} 얻고 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201004012].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Mirror Dungeon after obtaining {0} total Cost by selling Gifts at the Shop in a single run
   PL: W 1 rozgrywce uzyskaj łącznie {0} Cost ze sprzedaży Giftów w sklepie i ukończ Loch Lustra
299. [Interfejs i ustawienia [mission_ui_condition_tags_201004013] — tekst] 상점에서 새로고침과 키워드 새로고침을 한 번도 진행하지 않은 채 거울 던전 {0}층 이상을 클리어
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201004013].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Floor {0} or above in the Mirror Dungeon using neither the Refresh nor the Keyword Refresh functions in the shop
   PL: Ukończ piętro {0} lub wyższe Lochu Lustra, ani razu nie używając w sklepie odświeżania ani odświeżania wg słów kluczowych
300. [Interfejs i ustawienia [mission_ui_condition_tags_201004014] — tekst] 거울 던전 1회 플레이에서 E.G.O 기프트 리베이트 토큰 효과를 누적 {0}회 발동하고 거울 던전 클리어
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201004014].content
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Mirror Dungeon after triggering the Rebate Token E.G.O Gift effect for a total of {0} times during a single run
   PL: W 1 rozgrywce aktywuj łącznie {0} razy efekt E.G.O Gift Żeton rabatowy i ukończ Loch Lustra
301. [Interfejs i ustawienia [mission_ui_condition_tags_201003041] — tekst] 클리어 시점에 시지프 소속 인격이 5명 이상 편성된 상태로 거울 던전 5층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201003041].content
   limit: do 200 znaków
   EN: Clear Mirror Dungeon at Floor 5 or higher with 5 or more Sisyphe Identities in your Loadout at the time of completion (incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze 5 lub wyższym, mając przy ukończeniu w składzie co najmniej 5 Tożsamości Sisyphe (bez wypożyczonego składu)
302. [Interfejs i ustawienia [mission_ui_condition_tags_201003042] — tekst] 클리어 시점에 엄지 소속 인격이 2명 이상 편성된 상태로 거울 던전 5층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201003042].content
   limit: do 200 znaków
   EN: Clear Mirror Dungeon at Floor 5 or higher with 2 or more The Thumb Identities in your Loadout at the time of completion (incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze 5 lub wyższym, mając przy ukończeniu w składzie co najmniej 2 Tożsamości Kciuka (bez wypożyczonego składu)
303. [Interfejs i ustawienia [mission_ui_condition_tags_201003043] — tekst] ‘오트쿠튀르::르누아르 브랜드 매니저 돈키호테’ 인격을 포함한 르누아르 소속 인격을 3명 이상 편성한 상태(대기인원은 포함하지 않음)에서 ‘탐식의 재림’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201003043].content
   limit: do 280 znaków
   EN: Defeat the "Readvent of Gluttony" Theme Pack boss with 3 or more Le Noir Identities, including "Haute Couture::Le Noir Brand Manager Don Quixote" in your Loadout (not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej 3 Tożsamości Le Noir, w tym Don Quixote “Haute Couture::Le Noir Menedżer marki” (bez rezerwowych), pokonaj bossa Theme Pack “Powrót obżarstwa” (bez wypożyczonego składu)
304. [Interfejs i ustawienia [mission_ui_condition_tags_201003044] — tekst] ‘오트쿠튀르::르루주 붉은 신 싱클레어’ 인격을 포함한 르루주 소속 인격을 3명 이상 편성한 상태(대기인원은 포함하지 않음)에서 ‘보존의 신념’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201003044].content
   limit: do 290 znaków
   EN: Defeat the "Creed of Preservation" Theme Pack boss with 3 or more Le Rouge Identities, including "Haute Couture::The Crimson God of Le Rouge Sinclair" in your Loadout (not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej 3 Tożsamości Le Rouge, w tym Sinclaira “Haute Couture::Szkarłatny Bóg Le Rouge” (bez rezerwowych), pokonaj bossa Theme Pack “Wiara w zachowanie” (bez wypożyczonego składu)
305. [Interfejs i ustawienia [mission_ui_condition_tags_201003045] — tekst] ‘료. 고. 파. 주방장 료슈’, ‘료. 고. 파. 조수 그레고르’ 인격을 2명 편성한 상태(대기인원은 포함하지 않음)에서 ‘헬스치킨’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201003045].content
   limit: do 250 znaków
   EN: Defeat the "Hell's Chicken" Theme Pack boss with "R.B. Chef de Cuisine Ryōshū" and "R.B. Sous-chef Gregor" Identities in your Loadout (not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie Ryōshū “Szef kuchni R.P.M.” i Gregora “Pomoc kuchenna R.P.M.” (bez rezerwowych), pokonaj bossa Theme Pack “Hell’s Chicken” (bez wypożyczonego składu)
306. [Interfejs i ustawienia [mission_ui_condition_tags_201003046] — tekst] 어금니 사무소 소속 인격을 4명 편성한 상태(대기인원은 포함하지 않음)에서 ‘우.미.다’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201003046].content
   limit: do 190 znaków
   EN: Defeat the "S.E.A." Theme Pack boss with 4 Molar Office Identities in your Loadout (not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie 4 Tożsamości Biura Trzonowiec (bez rezerwowych), pokonaj bossa Theme Pack “M.O.R.Z.E.” (bez wypożyczonego składu)
307. [Interfejs i ustawienia [mission_ui_condition_tags_201003047] — tekst] 클리어 시점에 사무소 및 공방 소속 해결사 인격이 6명 이상 편성된 상태로 거울 던전 5층 이상 클리어 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201003047].content
   limit: do 210 znaków
   EN: Clear Mirror Dungeon at Floor 5 or higher with 6 or more Office or Workshop Identities in your Loadout at the time of completion (Incompletable by Rental Teams)
   PL: Ukończ Loch Lustra na piętrze 5 lub wyższym, mając przy ukończeniu w składzie co najmniej 6 Tożsamości Fikserów z biur i warsztatów (bez wypożyczonego składu)
308. [Interfejs i ustawienia [mission_ui_condition_tags_201003048] — tekst] ‘피쿼드호 선장 이스마엘’ 인격을 포함한 피쿼드호 소속 인격을 3명 이상 편성한 상태(대기인원은 포함하지 않음)에서 ‘기어오는 심연’, ‘악으로 규정되는’, ‘우.미.다 게.판’ 테마팩의 보스 3종 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201003048].content
   limit: do 310 znaków
   EN: Defeat the "Crawling Abyss", "The Evil Defining", and "S.E.A. C.R" Theme Pack bosses with 3 or more of The Pequod Identities, including "The Pequod Captain Ishmael" in your Loadout (not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej 3 Tożsamości z Pequoda, w tym Ishmael “Kapitan Pequoda” (bez rezerwowych), pokonaj 3 bossów Theme Packów “Pełzająca otchłań”, “Uznana za zło”, “M.O.R.Z.E. K.R.A.B.” (bez wypożyczonego składu)
309. [Interfejs i ustawienia [mission_ui_condition_tags_201003049] — tekst] ‘흑운회 부조장 그레고르’ 인격을 포함한 흑운회 소속 인격을 6명 이상 편성한 상태(대기인원은 포함하지 않음)에서 ‘육참골단 BokGak’ 테마팩의 보스 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201003049].content
   limit: do 300 znaków
   EN: Defeat the "Yield My Flesh to Claim Their Bones BokGak" Theme Pack boss with 6 or more of Kurokumo Clan Identities, including "Kurokumo Clan Captain Gregor" in your Loadout (not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej 6 Tożsamości Klanu Kurokumo, w tym Gregora “Wicedowódca Klanu Kurokumo” (bez rezerwowych), pokonaj bossa Theme Pack “Poświęcić ciało, by zmiażdżyć kości BokGak” (bez wypożyczonego składu)
310. [Interfejs i ustawienia [mission_ui_condition_tags_201003050] — tekst] ‘검계 우두머리 뫼르소’ 인격을 포함한 검계 소속 인격을 6명 이상 편성한 상태(대기인원은 포함하지 않음)에서 ‘탄환이 찍은 마침표’, ‘육참골단 BokGak’, ‘경험기억’ 테마팩의 보스 3종 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201003050].content
   limit: do 370 znaków
   EN: Defeat the "Full-Stopped by a Bullet", "Yield My Flesh to Claim Their Bones BokGak", and "Mnestic Experience" Theme Pack bosses with 6 or more of Blade Lineage Identities, including "Blade Lineage Mentor Meursault" in your Loadout (not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej 6 Tożsamości Rodu Ostrza, w tym Meursaulta “Przywódca Rodu Ostrza” (bez rezerwowych), pokonaj 3 bossów Theme Packów “Kropka postawiona kulą”, “Poświęcić ciało, by zmiażdżyć kości BokGak”, “Pamięć doświadczeń” (bez wypożyczonego składu)
311. [Interfejs i ustawienia [mission_ui_condition_tags_201003051] — tekst] ‘홍원 군주 홍루’, ‘가주 후보 이스마엘’ 인격을 포함한 H사 소속 인격을 7명 이상 편성한 상태(대기인원은 포함하지 않음)에서 ‘심야청소’, ‘사대 가문과 욕망’, ‘바라볼 수밖에 없는’, ‘절차탁춘’ 테마팩의 보스 4종 처치 (대여 편성으로 클리어 불가)
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201003051].content
   limit: do 410 znaków
   EN: Defeat the "Nocturnal Sweeping", "Four Houses and Greed", "The Surrendered Witnessing", and "Spring Cultivation" Theme Pack bosses with 7 or more of H Corp. Identities, including "The Lord of Hongyuan Hong Lu" and "Family Hierarch Candidate Ishmael" in your Loadout (not counting Backup Units; incompletable by Rental Teams)
   PL: Mając w składzie co najmniej 7 Tożsamości H Corp., w tym Hong Lu “Władca Hongyuan” i Ishmael “Kandydat na głowę rodu” (bez rezerwowych), pokonaj 4 bossów Theme Packów “Nocne zamiatanie”, “Cztery rody i żądze”, “Skazany na patrzenie”, “Wiosenne szlify” (bez wypożyczonego składu)
312. [Interfejs i ustawienia [mission_ui_condition_tags_201005101] — tekst] 조합 E.G.O 기프트 없이 거울 던전 {0}층 이상 클리어
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201005101].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Floor {0} or higher of Mirror Dungeon without any Fusion E.G.O Gifts
   PL: Ukończ piętro {0} lub wyższe Lochu Lustra bez E.G.O Giftów z fuzji
313. [Interfejs i ustawienia [mission_ui_condition_tags_201005014] — tekst] 한 턴에 인격 6명 이상이 모두 속도 12 이상 달성
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201005014].content
   limit: do 120 znaków
   EN: Have 6 or more Identities reach 12+ Speed in the same turn
   PL: Niech w jednej turze co najmniej 6 Tożsamości osiągnie szybkość 12 lub wyższą
314. [Interfejs i ustawienia [mission_ui_condition_tags_201005015] — tekst] 한 턴에 모든 아군이 공격 스킬로 충전 횟수를 총합 {0} 이상 소모하기
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201005015].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Consume a combined total of {0} or more Charge Count with all allies' Attack Skills in a single turn
   PL: W jednej turze zużyj umiejętnościami ataku wszystkich sojuszników łącznie co najmniej {0} licznika Ładunku
315. [Interfejs i ustawienia [mission_ui_condition_tags_201005019] — tekst] 한 턴에 적 1명에게 진동 {0}종류 이상 진폭 변환
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201005019].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Perform {0} or more different Tremor Amplitude Conversions on a single enemy in one turn
   PL: W jednej turze wykonaj na 1 wrogu co najmniej {0} rodzajów Przekształcenia Amplitudy Drżenia
316. [Interfejs i ustawienia [mission_ui_condition_tags_201005016] — tekst] 한 전투에서 원호 방어 전용 스킬을 {0}회 이상 사용한 채로 전투 클리어
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201005016].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Win a battle after using Assist Defense exclusive Skills {0} or more times in that battle
   PL: Wygraj walkę, używając w niej co najmniej {0} razy umiejętności przeznaczonych do Osłaniania
317. [Interfejs i ustawienia [mission_ui_condition_tags_201005017] — tekst] 한 턴에 한 수감자가 보호막 {0} 이상 얻기
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201005017].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Have a single Sinner gain {0} or more Shield in one turn
   PL: Niech w jednej turze 1 Grzesznik zyska co najmniej {0} pkt Tarczy
318. [Interfejs i ustawienia [mission_ui_condition_tags_201005018] — tekst] 환상체 ‘나는 비워내느니’ 전투 중 ‘업보’를 통해 적을 {0}명 처치
   źródło: UI_Mission_MirrorDungeon8Event.json :: dataList[id=mission_ui_condition_tags_201005018].content
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Kill {0} enemies via the "Karma" effect during battle against the Abnormality "My Form Empties"
   PL: W walce z Anomalią “Moja Postać Się Opróżnia” pokonaj {0} wrogów efektem “Karma”

## Interfejs i ustawienia: UI_Mission_NewReturnUserEvent
- plik gry: `UI_Mission_NewReturnUserEvent.json`

319. [Interfejs i ustawienia [mission_ui_condition_tags_103001001] — tekst] 1장 이후의 임의의 스토리 스테이지 누적 {0}회 클리어
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103001001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Past Canto I, clear any {0} Story Stages
   PL: Ukończ łącznie {0} dowolnych etapów fabularnych po 1. rozdziale
320. [Interfejs i ustawienia [mission_ui_condition_tags_103002001] — tekst] 경험치 채광 누적 {0}회 클리어
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103002001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear EXP Luxcavation a total of {0} time(s)
   PL: Ukończ wydobycie EXP łącznie {0} razy
321. [Interfejs i ustawienia [mission_ui_condition_tags_103003001] — tekst] 끈 채광 누적 {0}회 클리어
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103003001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear Thread Luxcavation a total of {0} time(s)
   PL: Ukończ wydobycie nici łącznie {0} razy
322. [Interfejs i ustawienia [mission_ui_condition_tags_103004001] — tekst] 거울 던전 노드(전투 스테이지 노드) {0}개 클리어
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103004001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear {0} Mirror Dungeon (combat)Nodes
   PL: Ukończ {0} węzłów (bojowych) Lochu Lustra
323. [Interfejs i ustawienia [mission_ui_condition_tags_103004002] — tekst] 거울 던전 노말 이상 난이도를 최소 {0}층까지 도달한 후 클리어
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103004002].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear a Mirror Dungeon (Normal or higher difficulty) after reaching Floor {0}
   PL: Dotrzyj co najmniej do {0}. piętra Lochu Lustra na poziomie Normal lub wyższym i ukończ go
324. [Interfejs i ustawienia [mission_ui_condition_tags_103004003] — tekst] 거울 던전 노말 이상 난이도를 최소 {0}층까지 도달한 후 클리어
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103004003].content
   (powtórzenie elementu 323 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
325. [Interfejs i ustawienia [mission_ui_condition_tags_103004004] — tekst] 거울 던전 노말 이상 난이도 {0}회 클리어\n(마지막 층 보스전까지 클리어 필요)
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103004004].content
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Clear a Mirror Dungeon (Normal or harder) {0} time(s)\n(Must finish the final floor boss fight as well)
   PL: Ukończ Loch Lustra na poziomie Normal lub wyższym {0} razy\n(trzeba pokonać także bossa ostatniego piętra)
326. [Interfejs i ustawienia [mission_ui_condition_tags_103005001] — tekst] 임의의 인격 {0}명 {1}레벨 달성
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103005001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Level up {0} Identity(Identities) to Level {1}
   PL: Awansuj {0} dowolnych Tożsamości na poziom {1}
327. [Interfejs i ustawienia [mission_ui_condition_tags_103005002] — tekst] 기본 인격이 아닌 임의의 인격 {0}명 동기화 {1}단계 달성
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103005002].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Uptie {0} non-LCB Sinner Identity(Identities) to Uptie Tier {1}
   PL: Zsynchronizuj {0} dowolnych Tożsamości innych niż podstawowe do etapu {1}
328. [Interfejs i ustawienia [mission_ui_condition_tags_103005003] — tekst] 임의의 인격 {0}명 동기화 {1}단계 달성
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103005003].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Uptie any {0} Identity(Identities) to Uptie Tier {1}
   PL: Zsynchronizuj {0} dowolnych Tożsamości do etapu {1}
329. [Interfejs i ustawienia [mission_ui_condition_tags_103005004] — tekst] 임의의 E.G.O {0}개 환상 해석 {1}단계 달성
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103005004].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: Threadspin any {0} E.G.O to Threadspin Tier {1}
   PL: Zinterpretuj {0} dowolnych E.G.O do etapu {1} interpretacji Anomalii
330. [Interfejs i ustawienia [mission_ui_condition_tags_103006001] — tekst] 일일 미션 {0}개 클리어
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103006001].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear {0} Daily Missions
   PL: Wykonaj {0} misji dziennych
331. [Interfejs i ustawienia [mission_ui_condition_tags_103006002] — tekst] 주간 미션 {0}개 클리어
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_ui_condition_tags_103006002].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Clear {0} Weekly Missions
   PL: Wykonaj {0} misji tygodniowych
332. [Interfejs i ustawienia [mission_condition_ui_group_2] — tekst] 스토리 스테이지
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_condition_ui_group_2].content
   limit: do 120 znaków
   EN: Story Stages
   PL: Etapy fabularne
333. [Interfejs i ustawienia [mission_condition_ui_group_3] — tekst] 경험치 채광
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_condition_ui_group_3].content
   limit: do 120 znaków
   EN: EXP Luxcavation
   PL: Wydobycie doświadczenia
334. [Interfejs i ustawienia [mission_condition_ui_group_4] — tekst] 끈 채광
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_condition_ui_group_4].content
   limit: do 120 znaków
   EN: Thread Luxcavation
   PL: Wydobycie nici
335. [Interfejs i ustawienia [mission_condition_ui_group_6] — tekst] 거울 던전
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_condition_ui_group_6].content
   limit: do 120 znaków
   EN: Mirror Dungeon
   PL: Lochy Lustra
336. [Interfejs i ustawienia [mission_condition_ui_group_8] — tekst] 육성
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_condition_ui_group_8].content
   limit: do 120 znaków
   EN: Upgrading
   PL: Rozwój
337. [Interfejs i ustawienia [mission_condition_ui_group_11] — tekst] 배틀 패스
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_condition_ui_group_11].content
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
338. [Interfejs i ustawienia [return_user_remain_Luxcavation_bonus] — tekst] 잔여 일일 복귀 보너스
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=return_user_remain_Luxcavation_bonus].content
   limit: do 120 znaków
   EN: Remaining Daily Bonuses for Returnees
   PL: Pozostałe dzienne premie za powrót
339. [Interfejs i ustawienia [move_to_luxcavation] — tekst] 채광으로 이동
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=move_to_luxcavation].content
   limit: do 120 znaków
   EN: Go to Luxcavations
   PL: Przejdź do wydobycia
340. [Interfejs i ustawienia [move_to_shop] — tekst] 상점으로 이동
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=move_to_shop].content
   limit: do 120 znaków
   EN: Go to Shop
   PL: Przejdź do sklepu
341. [Interfejs i ustawienia [information_about_luxcavation] — tekst] 채광 보너스 안내
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=information_about_luxcavation].content
   limit: do 120 znaków
   EN: About Lux. Bonus
   PL: O premii za wydobycie
342. [Interfejs i ustawienia [information_about_returning_user_package] — tekst] 복귀 한정 패키지 안내
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=information_about_returning_user_package].content
   limit: do 120 znaków
   EN: About the Back to Office Pack
   PL: O pakiecie dla powracających
343. [Interfejs i ustawienia [information_about_returning_user_package_desc] — tekst] 이벤트 기간 동안 복귀 한정 패키지를\n상점에서 구매하실 수 있습니다.
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=information_about_returning_user_package_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: During the Event period, the Back to Office Pack\nwill become available from the Shop.
   PL: W czasie wydarzenia pakiet dla powracających\nbędzie można kupić w sklepie.
344. [Interfejs i ustawienia [returning_user_exp_luxcavation_bonus_desc] — tekst] 경험치 채광 일일 보너스 횟수 : {0} 회
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=returning_user_exp_luxcavation_bonus_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Exp Lux. Daily Bonus Count : {0}
   PL: Dzienne premie wydobycia EXP : {0}
345. [Interfejs i ustawienia [returning_user_thread_luxcavation_bonus_desc] — tekst] 끈 채광 일일 보너스 횟수 : {0} 회
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=returning_user_thread_luxcavation_bonus_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Thread Lux. Daily Bonus Count : {0}
   PL: Dzienne premie wydobycia nici : {0}
346. [Interfejs i ustawienia [returning_user_luxcavation_bonus_desc] — tekst] 이벤트 기간 동안 채광 클리어 시 기본 보상을 추가로 획득할 수 있습니다.
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=returning_user_luxcavation_bonus_desc].content
   limit: do 120 znaków
   EN: You can obtain bonus Luxcavation rewards during the Event period.
   PL: W czasie wydarzenia ukończenie wydobycia daje dodatkowo nagrodę podstawową.
347. [Interfejs i ustawienia [returning_user_mission] — tekst] 복귀 미션
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=returning_user_mission].content
   limit: do 120 znaków
   EN: Returning Manager Missions
   PL: Misje powrotne
348. [Interfejs i ustawienia [attendance_check] — tekst] 출석 체크
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=attendance_check].content
   limit: do 120 znaków
   EN: Attendance Check
   PL: Lista obecności
349. [Interfejs i ustawienia [welcome_returning_user] — tekst] 업무 복귀를 환영합니다. 관리자님!
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=welcome_returning_user].content
   limit: do 120 znaków
   EN: Welcome back to the office, Manager!
   PL: Witaj z powrotem w pracy, Kierowniku!
350. [Interfejs i ustawienia [luxcavation_bonus_and_package] — tekst] 채광 보너스&패키지
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=luxcavation_bonus_and_package].content
   limit: do 120 znaków
   EN: Luxcavation Bonus & Pack
   PL: Premia za wydobycie i pakiet
351. [Interfejs i ustawienia [until_event_finish_date] — tekst] 이벤트 종료까지 {0}일 남음
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=until_event_finish_date].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Days until the end of Event
   PL: Do końca wydarzenia: {0} dni
352. [Interfejs i ustawienia [event_for_new_user_from_date] — tekst] 대상 : <color=#990000>{2}년 {0}월 {1}일</color> 12:00(KST) 이후 신규 생성된 계정
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=event_for_new_user_from_date].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#990000>, </color>, {2}, {0}, {1}
   EN: For : new accounts created after <color=#990000>{0}/{1}/{2}</color>, 12:00(KST)
   PL: Dla: konta utworzone od <color=#990000>{2}.{0}.{1}</color> 12:00 (KST)
353. [Interfejs i ustawienia [mission_progress_rate] — tekst] 미션 진행도
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=mission_progress_rate].content
   limit: do 120 znaków
   EN: Mission Progress
   PL: Postęp misji
354. [Interfejs i ustawienia [welcome_returing_user_title] — tekst] 복귀 지원\n물품 지급
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=welcome_returing_user_title].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Work Re-adjustment\nResources
   PL: Wsparcie powrotne\nWydawanie zapasów
355. [Interfejs i ustawienia [welcome_returing_user_desc] — tekst] 관리자님의 복귀를 환영합니다.
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=welcome_returing_user_desc].content
   limit: do 120 znaków
   EN: Welcome back to the office, Manager.
   PL: Witamy z powrotem, Kierowniku.
356. [Interfejs i ustawienia [returning_user_attendance_check_title] — tekst] 복귀 관리자님을 위한 출석 체크 이벤트
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=returning_user_attendance_check_title].content
   limit: do 120 znaków
   EN: Roll Call for our returning Manager
   PL: Lista obecności dla powracającego Kierownika
357. [Interfejs i ustawienia [returning_user_attendance_check_desc] — tekst] ※ 이벤트 기간 동안 누적 출석 일수에 따라 보상을 획득할 수 있습니다.\n\n※ 일간 초기화를 기준으로 서버 통신이 진행되면 당일 출석한 것으로 인정됩니다.
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=returning_user_attendance_check_desc].content
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ※ Collect more attendance checks and unlock greater rewards.\n\n※ Log in after the daily reset period and receive your daily attendance checks.
   PL: ※ W czasie wydarzenia otrzymujesz nagrody za łączną liczbę dni obecności.\n\n※ Obecność liczy się, gdy po dziennym resecie nastąpi łączność z serwerem.
358. [Interfejs i ustawienia [complete_to_receive] — tekst] 수령 완료
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=complete_to_receive].content
   limit: do 120 znaków
   EN: Claimed
   PL: Odebrano
359. [Interfejs i ustawienia [already_owned] — tekst] 보유 중
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=already_owned].content
   limit: do 120 znaków
   EN: Owned
   PL: Posiadane
360. [Interfejs i ustawienia [move_shortcut] — tekst] 바로가기
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=move_shortcut].content
   limit: do 120 znaków
   EN: Go to
   PL: Przejdź
361. [Interfejs i ustawienia [warning_about_change_season_item] — tekst] 시즌 4 동기화, 환상해석 전용 파편 아이템은 새로운 시즌이 시작될 때 절반으로 감소한 뒤 이월되는 아이템입니다.\n그래도 수령하시겠습니까?
   źródło: UI_Mission_NewReturnUserEvent.json :: dataList[id=warning_about_change_season_item].content
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When a new Season starts, only half of your stock of 'Season 4 Uptie & Threadspinning only Shard' will be migrated to the upcoming Season.\nClaim them anyway?
   PL: Przedmioty-Odłamki do synchronizacji i interpretacji Anomalii z 4. sezonu z początkiem nowego sezonu zostają zmniejszone o połowę i przeniesione.\nOdebrać mimo to?

## Interfejs i ustawienia: UI_ModuleDevice
- plik gry: `UI_ModuleDevice.json`

362. [Interfejs i ustawienia [select_personality_gacksung_up_ticket] — tekst] 상승 도약 인격 선택
   źródło: UI_ModuleDevice.json :: dataList[id=select_personality_gacksung_up_ticket].content
   limit: do 120 znaków
   EN: Select Identity to Takeoff
   PL: Wybierz Tożsamość do skoku
363. [Interfejs i ustawienia [tip_long_click_to_view_personality] — tekst] ※ 길게 터치하면 인격의 상세 정보를 확인할 수 있습니다.
   źródło: UI_ModuleDevice.json :: dataList[id=tip_long_click_to_view_personality].content
   limit: do 120 znaków
   EN: ※ Long-press an Identity to view more detailed info.
   PL: ※ Przytrzymaj, aby zobaczyć szczegóły Tożsamości.
364. [Interfejs i ustawienia [leap_up_confim_main_only_gacksung] — tekst] [{0}] 인격의 동기화 단계가 다음과 같이 변경됩니다.
   źródło: UI_ModuleDevice.json :: dataList[id=leap_up_confim_main_only_gacksung].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: [{0}] Identity's Uptie Tier will be changed as follows.
   PL: Etap synchronizacji Tożsamości [{0}] zmieni się następująco.
365. [Interfejs i ustawienia [select_ego_gacksung_up_ticket] — tekst] 상승 도약 E.G.O 선택
   źródło: UI_ModuleDevice.json :: dataList[id=select_ego_gacksung_up_ticket].content
   limit: do 120 znaków
   EN: Select E.G.O to Takeoff
   PL: Wybierz E.G.O do skoku
366. [Interfejs i ustawienia [tip_long_click_to_view_ego] — tekst] ※ 길게 터치하면 E.G.O의 상세 정보를 확인할 수 있습니다.
   źródło: UI_ModuleDevice.json :: dataList[id=tip_long_click_to_view_ego].content
   limit: do 120 znaków
   EN: ※ Long-press an E.G.O to view more detailed info.
   PL: ※ Przytrzymaj, aby zobaczyć szczegóły E.G.O.
367. [Interfejs i ustawienia [ego_leap_up_confim_main_only_gacksung] — tekst] [{0}] E.G.O의 환상 해석 단계가 다음과 같이 변경됩니다.
   źródło: UI_ModuleDevice.json :: dataList[id=ego_leap_up_confim_main_only_gacksung].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: [{0}] E.G.O's Threadspinning Tier will be changed as follows.
   PL: Etap interpretacji Anomalii E.G.O [{0}] zmieni się następująco.
368. [Interfejs i ustawienia [all_egos] — tekst] 전체 E.G.O
   źródło: UI_ModuleDevice.json :: dataList[id=all_egos].content
   limit: do 120 znaków
   EN: All E.G.Os
   PL: Wszystkie E.G.O
369. [Interfejs i ustawienia [leap_up_able_uptie_ego_tier] — tekst] 환상 해석 단계 상승 가능
   źródło: UI_ModuleDevice.json :: dataList[id=leap_up_able_uptie_ego_tier].content
   limit: do 120 znaków
   EN: Can be Threadspun
   PL: Można podnieść etap interpretacji
370. [Interfejs i ustawienia [ego_gacksung_grade] — tekst] 환상 해석 단계
   źródło: UI_ModuleDevice.json :: dataList[id=ego_gacksung_grade].content
   limit: do 120 znaków
   EN: Threadspin Tier
   PL: Etap interpretacji Anomalii
371. [Interfejs i ustawienia [leap_up_ego_confim_title] — tekst] E.G.O 선택
   źródło: UI_ModuleDevice.json :: dataList[id=leap_up_ego_confim_title].content
   limit: do 120 znaków
   EN: Selecting E.G.O
   PL: Wybór E.G.O
372. [Interfejs i ustawienia [check_default_personality_leap_up] — tekst] 선택한 인격은 주요 이야기 진행을 통해 동기화 단계를 최대 3단계까지 재화 소모 없이 상승시킬 수 있습니다.\n\n그럼에도 동기화를 진행하시겠습니까?
   źródło: UI_ModuleDevice.json :: dataList[id=check_default_personality_leap_up].content
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This is an Identity that can be Uptied for free to Tier 3 by progressing through the Main Story.\n\nUptie this Identity anyway?
   PL: Wybraną Tożsamość można synchronizować do 3. etapu bez zużywania zasobów, przechodząc główną fabułę.\n\nZsynchronizować mimo to?
373. [Interfejs i ustawienia [check_default_ego_leap_up] — tekst] 선택한 E.G.O는 주요 이야기 진행을 통해 환상 해석 단계를 최대 3단계까지 재화 소모 없이 상승시킬 수 있습니다.\n\n그럼에도 환상 해석을 진행하시겠습니까?
   źródło: UI_ModuleDevice.json :: dataList[id=check_default_ego_leap_up].content
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This is an E.G.O that can be Threadspun for free to Tier 3 by progressing through the Main Story.\n\nUptie this Identity anyway?
   PL: Wybrane E.G.O można interpretować do 3. etapu bez zużywania zasobów, przechodząc główną fabułę.\n\nZinterpretować mimo to?
374. [Interfejs i ustawienia [select_identity_popup_title] — tekst] 인격 선택
   źródło: UI_ModuleDevice.json :: dataList[id=select_identity_popup_title].content
   limit: do 120 znaków
   EN: Select Identity
   PL: Wybór Tożsamości
375. [Interfejs i ustawienia [select_identity_popup_title_season_1] — tekst] 시즌 1 인격 선택
   źródło: UI_ModuleDevice.json :: dataList[id=select_identity_popup_title_season_1].content
   limit: do 120 znaków
   EN: Select Season 1 Identity
   PL: Wybór Tożsamości z sezonu 1
376. [Interfejs i ustawienia [select_ego_popup_title_season_1_battlepass] — tekst] 시즌 1 배틀 패스 E.G.O 선택
   źródło: UI_ModuleDevice.json :: dataList[id=select_ego_popup_title_season_1_battlepass].content
   limit: do 120 znaków
   EN: Select Season 1 Battle Pass E.G.O
   PL: Wybór E.G.O z przepustki bojowej sezonu 1
377. [Interfejs i ustawienia [select_ego_popup_title] — tekst] E.G.O 선택
   źródło: UI_ModuleDevice.json :: dataList[id=select_ego_popup_title].content
   limit: do 120 znaków
   EN: Select E.G.O
   PL: Wybór E.G.O

## Interfejs i ustawienia: UI_x1p1c1
- plik gry: `UI_x1p1c1.json`

378. [Interfejs i ustawienia [fools_2026_entrance_popup_title] — tekst] 한봄 밤의 꿈 3
   źródło: UI_x1p1c1.json :: dataList[id=fools_2026_entrance_popup_title].content
   limit: do 120 znaków
   EN: A Midspring Night's Dream 3
   PL: Sen nocy wiosennej 3
379. [Interfejs i ustawienia [fools_2026_entrance_popup_desc] — tekst] 한봄 밤의 꿈 3 스토리에 입장하시겠습니까?
   źródło: UI_x1p1c1.json :: dataList[id=fools_2026_entrance_popup_desc].content
   limit: do 120 znaków
   EN: Enter A Midspring Night's Dream 3 Story?
   PL: Wejść do historii “Sen nocy wiosennej 3”?
380. [Interfejs i ustawienia [fools_2026_entrance_popup_desc_not_cleared_target_chapter] — tekst] 한봄 밤의 꿈 3 스토리에 입장하시겠습니까?\n\n<size=35>※ 진행 기간 : 2026.04.01 00:00 ~ 04.09 00:00 (KST) \n\n<color=#b01c37>※주의 : 해당 스토리는 9장 끊어지지 않는 챕터의 스포일러가 포함되어있습니다.</color></size>
   źródło: UI_x1p1c1.json :: dataList[id=fools_2026_entrance_popup_desc_not_cleared_target_chapter].content
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <size=35>, <color=#b01c37>, </color>, </size>, \n
   EN: Enter A Midspring Night's Dream 3 Story?\n\n<size=35>※ Event Period: 2026.04.01 00:00 ~ 04.09 00:00 (KST)\n\n\n<color=#b01c37>※ WARNING: The following story contains spoilers for Canto IX: The Unsevering.</color></size>
   PL: Wejść do historii “Sen nocy wiosennej 3”?\n\n<size=35>※ Czas trwania : 2026.04.01 00:00 ~ 04.09 00:00 (KST) \n\n<color=#b01c37>※Uwaga : ta historia zawiera spoilery z 9. rozdziału “Nierozerwana”.</color></size>

## Interfejs i ustawienia: UpgradeCharacterUI
- plik gry: `UpgradeCharacterUI.json`

381. [Interfejs i ustawienia [upgrade_character_exp_up] — tekst] 경험치가\n상승했습니다.
   źródło: UpgradeCharacterUI.json :: dataList[id=upgrade_character_exp_up].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Experience\ngained.
   PL: Wzrosło\ndoświadczenie.
382. [Interfejs i ustawienia [upgrade_character_level_up] — tekst] 레벨 상승
   źródło: UpgradeCharacterUI.json :: dataList[id=upgrade_character_level_up].content
   limit: do 120 znaków
   EN: Level Up
   PL: Awans
383. [Interfejs i ustawienia [upgrade_character_level_max] — tekst] <color=#f8c200>최대 레벨</color>에\n도달했습니다.
   źródło: UpgradeCharacterUI.json :: dataList[id=upgrade_character_level_max].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: <color=#f8c200>MAX LEVEL</color>\nhas been reached.
   PL: Osiągnięto\n<color=#f8c200>maksymalny poziom</color>.

## Interfejs i ustawienia: UserAgreements
- plik gry: `UserAgreements.json`

384. [Interfejs i ustawienia [UserAgreement_popup_title] — tekst] 서비스 이용약관
   źródło: UserAgreements.json :: dataList[id=UserAgreement_popup_title].content
   limit: do 120 znaków
   EN: Terms of Service
   PL: Regulamin usługi
385. [Interfejs i ustawienia [UserAgreement_title] — tekst] 이용 약관
   źródło: UserAgreements.json :: dataList[id=UserAgreement_title].content
   limit: do 120 znaków
   EN: User Agreement
   PL: Warunki korzystania
386. [Interfejs i ustawienia [UserAgreement_personality_title] — tekst] 개인 정보 수집 및 이용에 대한 안내
   źródło: UserAgreements.json :: dataList[id=UserAgreement_personality_title].content
   limit: do 120 znaków
   EN: Information and Privacy Policy
   PL: Informacja o gromadzeniu i wykorzystywaniu danych osobowych
387. [Interfejs i ustawienia [UserAgreement_agreed] — tekst] 동의합니다.
   źródło: UserAgreements.json :: dataList[id=UserAgreement_agreed].content
   limit: do 120 znaków
   EN: I agree.
   PL: Wyrażam zgodę.

## Interfejs i ustawienia: kr_settings-ui-donttranslate
- plik gry: `kr_settings-ui-donttranslate.json`

388. [Interfejs i ustawienia [mainui_settings_game] — tekst] 기본 설정
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_game].content
   limit: do 120 znaków
   EN: General
   PL: Ustawienia ogólne
389. [Interfejs i ustawienia [mainui_settings_graphic] — tekst] 그래픽
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_graphic].content
   limit: do 120 znaków
   EN: Graphics
   PL: Grafika
390. [Interfejs i ustawienia [mainui_settings_sound] — tekst] 음성
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_sound].content
   limit: do 120 znaków
   EN: Audio
   PL: Dźwięk
391. [Interfejs i ustawienia [mainui_settings_notice] — tekst] 알림
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_notice].content
   limit: do 120 znaków
   EN: Notifs
   PL: Powiadomienia
392. [Interfejs i ustawienia [mainui_settings_etc] — tekst] 기타
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_etc].content
   limit: do 120 znaków
   EN: Misc.
   PL: Inne
393. [Interfejs i ustawienia [mainui_settings_download] — tekst] 다운로드
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_download].content
   limit: do 120 znaków
   EN: Download
   PL: Pobierz
394. [Interfejs i ustawienia [mainui_settings_download_complete] — tekst] 다운로드 완료
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_download_complete].content
   limit: do 120 znaków
   EN: Download Complete
   PL: Pobieranie zakończone
395. [Interfejs i ustawienia [mainui_settings_video_resource] — tekst] 영상 리소스
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_video_resource].content
   limit: do 120 znaków
   EN: Video Resources
   PL: Zasoby wideo
396. [Interfejs i ustawienia [mainui_settings_audio_resource] — tekst] 음성 리소스
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_audio_resource].content
   limit: do 120 znaków
   EN: Audio Resources
   PL: Zasoby dźwięku
397. [Interfejs i ustawienia [mainui_settings_animation_resource] — tekst] 애니메이션 리소스
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_animation_resource].content
   limit: do 120 znaków
   EN: Animation Resources
   PL: Zasoby animacji
398. [Interfejs i ustawienia [mainui_settings_ego_presentation] — tekst] E.G.O 연출
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_ego_presentation].content
   limit: do 120 znaków
   EN: E.G.O Animation
   PL: Animacja E.G.O
399. [Interfejs i ustawienia [mainui_settings_on] — tekst] 켜기
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_on].content
   limit: do 120 znaków
   EN: On
   PL: Włącz
400. [Interfejs i ustawienia [mainui_settings_off] — tekst] 끄기
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_off].content
   limit: do 120 znaków
   EN: Off
   PL: Wyłącz
401. [Interfejs i ustawienia [mainui_settings_play_once_per_day] — tekst] 하루에 한 번만 재생
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_play_once_per_day].content
   limit: do 120 znaków
   EN: Once per Day
   PL: Odtwarzaj raz dziennie
402. [Interfejs i ustawienia [mainui_settings_resolution] — tekst] 해상도
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_resolution].content
   limit: do 120 znaków
   EN: Resolution
   PL: Rozdzielczość
403. [Interfejs i ustawienia [mainui_settings_resolution_windowded] — tekst] 창모드
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_resolution_windowded].content
   limit: do 120 znaków
   EN: Windowed
   PL: W oknie
404. [Interfejs i ustawienia [mainui_settings_resolution_fullscreen] — tekst] 전체화면
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_resolution_fullscreen].content
   limit: do 120 znaków
   EN: Fullscreen
   PL: Pełny ekran
405. [Interfejs i ustawienia [mainui_settings_texquality] — tekst] 텍스쳐 품질
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_texquality].content
   limit: do 120 znaków
   EN: Texture Quality
   PL: Jakość tekstur
406. [Interfejs i ustawienia [mainui_settings_resolution_warning] — tekst] 화질이 높을수록 전력 소모 증가 및 발열 현상이 유발될 수 있습니다.
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_resolution_warning].content
   limit: do 120 znaków
   EN: Higher resolutions may cause the device to heat and consume additional power.
   PL: Wyższa rozdzielczość może zwiększać zużycie energii i nagrzewanie urządzenia.
407. [Interfejs i ustawienia [mainui_settings_fps_warning] — tekst] 프레임이 높을수록 전력 소모 및 발열 현상이 유발될 수 있습니다.
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_fps_warning].content
   limit: do 120 znaków
   EN: Higher framerates may cause the device to heat and consume additional power.
   PL: Wyższa liczba klatek może zwiększać zużycie energii i nagrzewanie urządzenia.
408. [Interfejs i ustawienia [mainui_settings_low] — tekst] 저
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_low].content
   limit: do 120 znaków
   EN: Low
   PL: Niska
409. [Interfejs i ustawienia [mainui_settings_middle] — tekst] 중
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_middle].content
   limit: do 120 znaków
   EN: Medium
   PL: Średnia
410. [Interfejs i ustawienia [mainui_settings_high] — tekst] 고
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_high].content
   limit: do 120 znaków
   EN: High
   PL: Wysoka
411. [Interfejs i ustawienia [mainui_settings_postprocessing] — tekst] 포스트프로세싱
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_postprocessing].content
   limit: do 120 znaków
   EN: Post-processing
   PL: Postprocessing
412. [Interfejs i ustawienia [mainui_settings_ppon] — tekst] 켜기
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_ppon].content
   (powtórzenie elementu 399 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [Interfejs i ustawienia [mainui_settings_ppoff] — tekst] 끄기
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_ppoff].content
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
414. [Interfejs i ustawienia [mainui_settings_ppdesc] — tekst] 전투에서 사용하는 카메라 효과를 제어합니다. 성능에 영향을 줍니다.
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_ppdesc].content
   limit: do 120 znaków
   EN: Controls camera effects in battle. Affects game performance.
   PL: Steruje efektami kamery w walce. Wpływa na wydajność.
415. [Interfejs i ustawienia [mainui_settings_antialiasing] — tekst] 안티앨리어싱
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_antialiasing].content
   limit: do 120 znaków
   EN: Anti-aliasing
   PL: Antyaliasing
416. [Interfejs i ustawienia [mainui_settings_clear] — tekst] 설정 초기화
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_clear].content
   limit: do 120 znaków
   EN: Reset
   PL: Przywróć ustawienia
417. [Interfejs i ustawienia [mainui_settings_clear_ask] — tekst] 모든 설정을 초기화하시겠습니까?
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_clear_ask].content
   limit: do 120 znaków
   EN: Reset everything to default?
   PL: Zresetować wszystkie ustawienia?
418. [Interfejs i ustawienia [mainui_settings_render_acceleration] — tekst] 렌더링 가속
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_render_acceleration].content
   limit: do 120 znaków
   EN: Accelerated Rendering
   PL: Przyspieszenie renderowania
419. [Interfejs i ustawienia [mainui_settings_sound_master] — tekst] 마스터
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_sound_master].content
   limit: do 120 znaków
   EN: Master
   PL: Główna
420. [Interfejs i ustawienia [mainui_settings_sound_sfx] — tekst] 효과음
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_sound_sfx].content
   limit: do 120 znaków
   EN: SFX
   PL: Efekty dźwiękowe
421. [Interfejs i ustawienia [mainui_settings_sound_voice] — tekst] 보이스
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_sound_voice].content
   limit: do 120 znaków
   EN: Voice
   PL: Głosy
422. [Interfejs i ustawienia [mainui_settings_sound_battle_announcer] — tekst] 아나운서
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_sound_battle_announcer].content
   limit: do 120 znaków
   EN: Announcer
   PL: Komentator
423. [Interfejs i ustawienia [mainui_settings_notice_enkephalin_full] — tekst] 엔케팔린 충전 완료 알림
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_notice_enkephalin_full].content
   limit: do 120 znaków
   EN: Enkephalin Recovery
   PL: Powiadomienie o pełnej Enkefalinie
424. [Interfejs i ustawienia [mainui_settings_notice_ads] — tekst] 홍보성 알림
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_notice_ads].content
   limit: do 120 znaków
   EN: Promotional Notices
   PL: Powiadomienia promocyjne
425. [Interfejs i ustawienia [mainui_settings_notice_ads_night] — tekst] 홍보성 알림 (야간)
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_notice_ads_night].content
   limit: do 120 znaków
   EN: Promotional Notices (Night)
   PL: Powiadomienia promocyjne (nocne)
426. [Interfejs i ustawienia [mainui_settings_change_launguage] — tekst] 언어 변경
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_change_launguage].content
   limit: do 120 znaków
   EN: Language
   PL: Zmień język
427. [Interfejs i ustawienia [mainui_settings_change_launguage_ask] — tekst] 언어 변경은 게임 재시작 시 정상 적용됩니다.
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_change_launguage_ask].content
   limit: do 120 znaków
   EN: Language changes apply after restarting the game.
   PL: Zmiana języka zacznie obowiązywać po ponownym uruchomieniu gry.
428. [Interfejs i ustawienia [mainui_settings_faq_btn] — tekst] 고객 센터
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_faq_btn].content
   limit: do 120 znaków
   EN: Customer Service
   PL: Centrum obsługi
429. [Interfejs i ustawienia [connect_to_google_account] — tekst] Google 연동
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=connect_to_google_account].content
   limit: do 120 znaków
   EN: Link with Google
   PL: Powiąż z Google
430. [Interfejs i ustawienia [connect_to_apple_account] — tekst] Apple 연동
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=connect_to_apple_account].content
   limit: do 120 znaków
   EN: Link with Apple
   PL: Powiąż z Apple
431. [Interfejs i ustawienia [explain_sucession] — tekst] 이용하시는 계정 탈퇴 시 모든 계정 및 구매 정보가 삭제됩니다.
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=explain_sucession].content
   limit: do 120 znaków
   EN: If you close the account, all gameplay and purchase data will be deleted.
   PL: Usunięcie używanego konta skasuje wszystkie dane konta i zakupów.
432. [Interfejs i ustawienia [explain_sucession_remain_days] — tekst] 계정 탈퇴 기간은 7일이며 기간 내 접속 시 탈퇴 취소가 가능합니다.
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=explain_sucession_remain_days].content
   limit: do 150 znaków
   EN: You will be given a 7-day grace period. You can restore the account if you sign in before the end of the period.
   PL: Okres usuwania konta trwa 7 dni; logując się w tym czasie, można anulować usunięcie.
433. [Interfejs i ustawienia [explain_writing_code_for_sucession] — tekst] ※ 위 내용에 동의하실 경우,\n텍스트 박스 내 문자를 입력해주세요.
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=explain_writing_code_for_sucession].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: ※ If you agree to the terms above,\nplease enter the letters you see in the box.
   PL: ※ Jeśli zgadzasz się z powyższym,\nwpisz znaki w polu tekstowym.
434. [Interfejs i ustawienia [explain_secession_status] — tekst] 해당 계정은 탈퇴 처리 중입니다.\n남은시간 : {0} 일 {1} 시간 {2} 분\n지금 로그인 하시면 복구할 수 있습니다.\n계정 복구 하시겠습니까?
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=explain_secession_status].content
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: {0}, {1}, {2}, \n
   EN: The account is currently under a closure period.\nTime Remaining: {0}D {1}H {2}M\nYou can recover the account if you sign in now.\nRecover the account?
   PL: To konto jest w trakcie usuwania.\nPozostały czas : {0} dni {1} godz. {2} min\nLogując się teraz, możesz je przywrócić.\nPrzywrócić konto?
435. [Interfejs i ustawienia [recover] — tekst] 복구
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=recover].content
   limit: do 120 znaków
   EN: Recover
   PL: Przywróć
436. [Interfejs i ustawienia [request_sucession] — tekst] 탈퇴 신청
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=request_sucession].content
   limit: do 120 znaków
   EN: Request Closure
   PL: Zgłoś usunięcie
437. [Interfejs i ustawienia [request_sucession_success] — tekst] 탈퇴 신청을 성공하셨습니다.
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=request_sucession_success].content
   limit: do 120 znaków
   EN: Closure successfully requested.
   PL: Zgłoszenie usunięcia przyjęte.
438. [Interfejs i ustawienia [mainui_settings_account] — tekst] 계정
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_account].content
   limit: do 120 znaków
   EN: Account
   PL: Konto
439. [Interfejs i ustawienia [account_secede] — tekst] 계정 탈퇴
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=account_secede].content
   limit: do 120 znaków
   EN: Close Account
   PL: Usuń konto
440. [Interfejs i ustawienia [connected_accounts] — tekst] 연동된 계정
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=connected_accounts].content
   limit: do 120 znaków
   EN: Linked Accounts
   PL: Powiązane konta
441. [Interfejs i ustawienia [mainui_settings_bloom] — tekst] 블룸
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_bloom].content
   limit: do 120 znaków
   EN: Bloom
   PL: Bloom
442. [Interfejs i ustawienia [mainui_settings_blur] — tekst] 블러
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_blur].content
   limit: do 120 znaków
   EN: Blur
   PL: Rozmycie
443. [Interfejs i ustawienia [mainui_settings_bloomdesc] — tekst] 빛 번짐 효과를 제어합니다. 성능에 영향을 줍니다.
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_bloomdesc].content
   limit: do 120 znaków
   EN: Controls spread of light effects. Affects game performance.
   PL: Steruje poświatą. Wpływa na wydajność.
444. [Interfejs i ustawienia [mainui_settings_blurdesc] — tekst] 흐려짐 효과를 제어합니다. 성능에 영향을 줍니다.
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_blurdesc].content
   limit: do 120 znaków
   EN: Controls blur effects. Affects game performance.
   PL: Steruje efektem rozmycia. Wpływa na wydajność.
445. [Interfejs i ustawienia [mainui_settings_fps_common] — tekst] 일반 FPS
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_fps_common].content
   limit: do 120 znaków
   EN: Normal FPS
   PL: Zwykłe FPS
446. [Interfejs i ustawienia [mainui_settings_fps_battle] — tekst] 전투 FPS
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_fps_battle].content
   limit: do 120 znaków
   EN: Combat FPS
   PL: FPS w walce
447. [Interfejs i ustawienia [mainui_settings_renderingscale] — tekst] 렌더링 스케일
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_renderingscale].content
   limit: do 120 znaków
   EN: Render Scaling
   PL: Skala renderowania
448. [Interfejs i ustawienia [mainui_settings_renderingscale_warning] — tekst] PC 환경에서는 「고」, 모바일 환경에서는 「중」 이하의 값을 권장합니다.\n렌더링 스케일 값이 높을수록 전력 소모 증가 및 발열 현상이 유발될 수 있습니다.
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_renderingscale_warning].content
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: We recommend that you set it to 「High」 on PC. On mobile, 「Medium」 or lower is recommended.\nHigher rendering scale value may lead to increased power drainage and heat.
   PL: Na PC zalecamy wartość “Wysoka”, na urządzeniach mobilnych “Średnia” lub niższą.\nWyższa skala renderowania może zwiększać zużycie energii i nagrzewanie.
449. [Interfejs i ustawienia [mainui_settings_story_voice_download_title] — tekst] 스토리 보이스
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_story_voice_download_title].content
   limit: do 120 znaków
   EN: Story Voices Management
   PL: Głosy fabularne
450. [Interfejs i ustawienia [mainui_settings_story_voice_download_desc] — tekst] 스토리 보이스 다운로드 및 삭제를 관리합니다
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_story_voice_download_desc].content
   limit: do 120 znaków
   EN: Download or delete story voice files here
   PL: Zarządzaj pobieraniem i usuwaniem głosów fabularnych
451. [Interfejs i ustawienia [mainui_settings_story_voice_download_button] — tekst] 관리
   źródło: kr_settings-ui-donttranslate.json :: dataList[id=mainui_settings_story_voice_download_button].content
   limit: do 120 znaków
   EN: Manage
   PL: Zarządzaj
