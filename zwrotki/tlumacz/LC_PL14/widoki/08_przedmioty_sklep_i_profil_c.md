# Przedmioty, sklep, Ekstrakcja (Gacha), warunki odblokowania, sztandary i wizytówki (część c) — Limbus Company

Opisy przedmiotów i walut, sklep i pakiety, banery Ekstrakcji, szablony wizytówki gracza, sztandary oraz bilety ozdobne.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Przedmioty, sklep i profil gracza: ShopUI
- plik gry: `ShopUI.json`

1. [Przedmioty, sklep i profil gracza [mainui_shop_charge_enkephalin_tab] — tekst] 엔케팔린 충전
   źródło: ShopUI.json :: dataList[id=mainui_shop_charge_enkephalin_tab].content
   limit: do 120 znaków
   EN: Charge Enkephalin
   PL: Ładowanie Enkefaliny
2. [Przedmioty, sklep i profil gracza [mainui_shop_buy_enkephalin_box_tab] — tekst] 엔케팔린 박스 구매
   źródło: ShopUI.json :: dataList[id=mainui_shop_buy_enkephalin_box_tab].content
   limit: do 120 znaków
   EN: Purchase Enkephalin Box
   PL: Zakup Skrzynki Enkefaliny
3. [Przedmioty, sklep i profil gracza [mainui_shop_buy_enkephalin_box] — tekst] 엔케팔린 박스를 구매하였습니다.
   źródło: ShopUI.json :: dataList[id=mainui_shop_buy_enkephalin_box].content
   limit: do 120 znaków
   EN: Enkephalin Box purchased.
   PL: Zakupiono Skrzynkę Enkefaliny.
4. [Przedmioty, sklep i profil gracza [mainui_shop_scarce_madness] — tekst] 보유 광기가 부족합니다.
   źródło: ShopUI.json :: dataList[id=mainui_shop_scarce_madness].content
   limit: do 120 znaków
   EN: You don’t have enough Lunacy.
   PL: Masz za mało Szaleństwa.
5. [Przedmioty, sklep i profil gracza [mainui_shop_ask_buy_enkephalin_box] — tekst] 엔케팔린 박스를 구매하시겠습니까?
   źródło: ShopUI.json :: dataList[id=mainui_shop_ask_buy_enkephalin_box].content
   limit: do 120 znaków
   EN: Would you like to purchase Enkephalin Boxes?
   PL: Kupić Skrzynkę Enkefaliny?
6. [Przedmioty, sklep i profil gracza [mainui_shop_own] — tekst] 소지
   źródło: ShopUI.json :: dataList[id=mainui_shop_own].content
   limit: do 120 znaków
   EN: Owned
   PL: Mały Palec
7. [Przedmioty, sklep i profil gracza [mainui_shop_enkephalin_fulled] — tekst] 엔케팔린 최대치를 초과하여 충전할 수 없습니다.
   źródło: ShopUI.json :: dataList[id=mainui_shop_enkephalin_fulled].content
   limit: do 120 znaków
   EN: Enkephalin is already at max capacity.
   PL: Nie można naładować Enkefaliny ponad maksimum.
8. [Przedmioty, sklep i profil gracza [mainui_shop_ask_charge_enkephalin] — tekst] 엔케팔린을 충전하시겠습니까?
   źródło: ShopUI.json :: dataList[id=mainui_shop_ask_charge_enkephalin].content
   limit: do 120 znaków
   EN: Would you like to charge Enkephalin?
   PL: Naładować Enkefalinę?
9. [Przedmioty, sklep i profil gracza [mainui_shop_charge_enkephalin] — tekst] 엔케팔린을 충전했습니다.
   źródło: ShopUI.json :: dataList[id=mainui_shop_charge_enkephalin].content
   limit: do 120 znaków
   EN: Enkephalin charged.
   PL: Naładowano Enkefalinę.
10. [Przedmioty, sklep i profil gracza [mainui_shop_enkephalin_number] — tekst] 엔케팔린 수치
   źródło: ShopUI.json :: dataList[id=mainui_shop_enkephalin_number].content
   limit: do 120 znaków
   EN: Enkephalin
   PL: Poziom Enkefaliny
11. [Przedmioty, sklep i profil gracza [mainui_shop_madness_tab] — tekst] 광기 상점
   źródło: ShopUI.json :: dataList[id=mainui_shop_madness_tab].content
   limit: do 120 znaków
   EN: Lunacy Shop
   PL: Sklep za Szaleństwo
12. [Przedmioty, sklep i profil gracza [mainui_shop_package_tab] — tekst] 패키지 상점
   źródło: ShopUI.json :: dataList[id=mainui_shop_package_tab].content
   limit: do 120 znaków
   EN: Packs
   PL: Sklep z pakietami
13. [Przedmioty, sklep i profil gracza [mainui_shop_only_once] — tekst] 초회 한정
   źródło: ShopUI.json :: dataList[id=mainui_shop_only_once].content
   limit: do 120 znaków
   EN: First-time Offers
   PL: Tylko pierwszy zakup
14. [Przedmioty, sklep i profil gracza [mainui_shop_additional_give] — tekst] 추가 증정
   źródło: ShopUI.json :: dataList[id=mainui_shop_additional_give].content
   limit: do 120 znaków
   EN: Bonus Supplies
   PL: Dodatkowy bonus
15. [Przedmioty, sklep i profil gracza [mainui_shop_not_free] — tekst] 유료
   źródło: ShopUI.json :: dataList[id=mainui_shop_not_free].content
   limit: do 120 znaków
   EN: Paid
   PL: Płatne
16. [Przedmioty, sklep i profil gracza [mainui_shop_purchase_per_today_fulled] — tekst] 하루에 구매 가능한 엔케팔린 박스의 수를 초과했습니다.
   źródło: ShopUI.json :: dataList[id=mainui_shop_purchase_per_today_fulled].content
   limit: do 120 znaków
   EN: You’ve reached the maximum of Enkephalin Box purchases for today.
   PL: Przekroczono dzienny limit zakupu Skrzynek Enkefaliny.
17. [Przedmioty, sklep i profil gracza [mainui_shop_purchase_success] — tekst] 구매를 성공했습니다.
   źródło: ShopUI.json :: dataList[id=mainui_shop_purchase_success].content
   limit: do 120 znaków
   EN: Purchase successful.
   PL: Zakup udany.
18. [Przedmioty, sklep i profil gracza [mainui_shop_enkephalin_box_scarce] — tekst] 보유한 엔케팔린 박스가 부족합니다.
   źródło: ShopUI.json :: dataList[id=mainui_shop_enkephalin_box_scarce].content
   limit: do 120 znaków
   EN: You don’t have enough Enkephalin Boxes.
   PL: Masz za mało Skrzynek Enkefaliny.
19. [Przedmioty, sklep i profil gracza [mainui_shop_lunacy_scarce] — tekst] 보유한 광기가 부족합니다.
   źródło: ShopUI.json :: dataList[id=mainui_shop_lunacy_scarce].content
   limit: do 120 znaków
   EN: You don’t have enough Lunacy.
   PL: Masz za mało Szaleństwa.
20. [Przedmioty, sklep i profil gracza [mainui_shop_limit_purchase_permanent] — tekst] {0}회 한정
   źródło: ShopUI.json :: dataList[id=mainui_shop_limit_purchase_permanent].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} Left
   PL: Limit: {0}
21. [Przedmioty, sklep i profil gracza [mainui_shop_limit_purchase_periodic] — tekst] {0}회 가능
   źródło: ShopUI.json :: dataList[id=mainui_shop_limit_purchase_periodic].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} in Stock
   PL: Można jeszcze: {0}
22. [Przedmioty, sklep i profil gracza [mainui_shop_acquire_at_mailbox] — tekst] ※우편함에서 수령할 수 있습니다.
   źródło: ShopUI.json :: dataList[id=mainui_shop_acquire_at_mailbox].content
   limit: do 120 znaków
   EN: ※ Redeemable at the mailbox.
   PL: ※Do odebrania w skrzynce pocztowej.
23. [Przedmioty, sklep i profil gracza [mainui_shop_purchase_product_success] — tekst] {0}(을)를\n구입했습니다.
   źródło: ShopUI.json :: dataList[id=mainui_shop_purchase_product_success].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Successfully purchased\n{0}.
   PL: Zakupiono:\n{0}
24. [Przedmioty, sklep i profil gracza [mainui_shop_remain_days_minutes] — tekst] {0}일 {1}시간
   źródło: ShopUI.json :: dataList[id=mainui_shop_remain_days_minutes].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}D {1}H remain
   PL: {0} d {1} godz.
25. [Przedmioty, sklep i profil gracza [shopui_use_enkephalin_box] — tekst] 엔케팔린 박스 사용
   źródło: ShopUI.json :: dataList[id=shopui_use_enkephalin_box].content
   limit: do 120 znaków
   EN: Use Enkephalin Box
   PL: Użyj Skrzynki Enkefaliny
26. [Przedmioty, sklep i profil gracza [shopui_use_lunacy] — tekst] 광기 사용
   źródło: ShopUI.json :: dataList[id=shopui_use_lunacy].content
   limit: do 120 znaków
   EN: Use Lunacy
   PL: Użyj Szaleństwa
27. [Przedmioty, sklep i profil gracza [shopui_no_more_purchase_chance_today] — tekst] 금일 구매 횟수를 모두 소진하였습니다.
   źródło: ShopUI.json :: dataList[id=shopui_no_more_purchase_chance_today].content
   limit: do 120 znaków
   EN: Reached the daily purchase limit.
   PL: Wykorzystano wszystkie dzisiejsze zakupy.
28. [Przedmioty, sklep i profil gracza [shopui_scarce_lunacy] — tekst] 광기가 부족합니다.
   źródło: ShopUI.json :: dataList[id=shopui_scarce_lunacy].content
   limit: do 120 znaków
   EN: You don’t have enough Lunacy.
   PL: Za mało Szaleństwa.
29. [Przedmioty, sklep i profil gracza [shopui_scarce_enkephalin_box] — tekst] 엔케팔린 박스가 부족합니다.
   źródło: ShopUI.json :: dataList[id=shopui_scarce_enkephalin_box].content
   limit: do 120 znaków
   EN: You don’t have enough Enkephalin Boxes.
   PL: Za mało Skrzynek Enkefaliny.
30. [Przedmioty, sklep i profil gracza [shopui_scarce_enkephalin] — tekst] 엔케팔린이 부족합니다.
   źródło: ShopUI.json :: dataList[id=shopui_scarce_enkephalin].content
   limit: do 120 znaków
   EN: Insufficient Enkephalin.
   PL: Za mało Enkefaliny.
31. [Przedmioty, sklep i profil gracza [shopui_make_enkephalin_module] — tekst] 엔케팔린 모듈 제작
   źródło: ShopUI.json :: dataList[id=shopui_make_enkephalin_module].content
   limit: do 120 znaków
   EN: Assemble Enkephalin Modules
   PL: Produkcja Modułów Enkefaliny
32. [Przedmioty, sklep i profil gracza [shopui_charge_enkephalin_about] — tekst] 엔케팔린을 {0} 만큼 충전하시겠습니까?
   źródło: ShopUI.json :: dataList[id=shopui_charge_enkephalin_about].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Recharge {0} Enkephalin?
   PL: Naładować {0} Enkefaliny?
33. [Przedmioty, sklep i profil gracza [shopui_recover_enkephalin_after_time] — tekst] {0} 이후 엔케팔린 {1} 회복
   źródło: ShopUI.json :: dataList[id=shopui_recover_enkephalin_after_time].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {1} Enkephalin recovered in {0}.
   PL: {1} Enkefaliny odnowi się po {0}
34. [Przedmioty, sklep i profil gracza [shopui_ask_create_enkephalin_module] — tekst] 엔케팔린 모듈을 제작하시겠습니까?
   źródło: ShopUI.json :: dataList[id=shopui_ask_create_enkephalin_module].content
   limit: do 120 znaków
   EN: Would you like to assemble Enkephalin Modules?
   PL: Wyprodukować Moduły Enkefaliny?
35. [Przedmioty, sklep i profil gracza [shopui_charge_as_lunacy] — tekst] 광기로 충전
   źródło: ShopUI.json :: dataList[id=shopui_charge_as_lunacy].content
   limit: do 120 znaków
   EN: Use Lunacy
   PL: Naładuj Szaleństwem
36. [Przedmioty, sklep i profil gracza [shopui_charge_as_box] — tekst] 박스로 충전
   źródło: ShopUI.json :: dataList[id=shopui_charge_as_box].content
   limit: do 120 znaków
   EN: Use Boxes
   PL: Naładuj ze skrzynki
37. [Przedmioty, sklep i profil gracza [shopui_create_module] — tekst] 모듈 제작
   źródło: ShopUI.json :: dataList[id=shopui_create_module].content
   limit: do 120 znaków
   EN: Modules
   PL: Produkuj moduły
38. [Przedmioty, sklep i profil gracza [remain_days] — tekst] {0}일
   źródło: ShopUI.json :: dataList[id=remain_days].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}d
   PL: {0} d
39. [Przedmioty, sklep i profil gracza [remain_hours] — tekst] {0}시간
   źródło: ShopUI.json :: dataList[id=remain_hours].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}h
   PL: {0} godz.
40. [Przedmioty, sklep i profil gracza [remain_minutes] — tekst] {0}분
   źródło: ShopUI.json :: dataList[id=remain_minutes].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}m
   PL: {0} min
41. [Przedmioty, sklep i profil gracza [enkephalin_charge_finished] — tekst] 엔케팔린 충전 완료
   źródło: ShopUI.json :: dataList[id=enkephalin_charge_finished].content
   limit: do 120 znaków
   EN: Enkephalin Charged
   PL: Enkefalina naładowana
42. [Przedmioty, sklep i profil gracza [unable_to_charge] — tekst] 충전 불가
   źródło: ShopUI.json :: dataList[id=unable_to_charge].content
   limit: do 120 znaków
   EN: Cannot Charge
   PL: Nie można naładować
43. [Przedmioty, sklep i profil gracza [lack_of_enkephalin_box] — tekst] 엔케팔린 박스 부족
   źródło: ShopUI.json :: dataList[id=lack_of_enkephalin_box].content
   limit: do 120 znaków
   EN: Not Enough Boxes
   PL: Za mało Skrzynek Enkefaliny
44. [Przedmioty, sklep i profil gracza [enkephalin_full] — tekst] 엔케팔린 수치 최대
   źródło: ShopUI.json :: dataList[id=enkephalin_full].content
   limit: do 120 znaków
   EN: Max Enkephalin
   PL: Enkefalina na maksimum
45. [Przedmioty, sklep i profil gracza [purchase_limitation_full] — tekst] 구매 상한 도달
   źródło: ShopUI.json :: dataList[id=purchase_limitation_full].content
   limit: do 120 znaków
   EN: Purchase Limit Reached
   PL: Osiągnięto limit zakupu
46. [Przedmioty, sklep i profil gracza [lack_of_lunacy] — tekst] 광기 부족
   źródło: ShopUI.json :: dataList[id=lack_of_lunacy].content
   limit: do 120 znaków
   EN: Not Enough Lunacy
   PL: Za mało Szaleństwa
47. [Przedmioty, sklep i profil gracza [create_enkephalin_module_success] — tekst] 엔케팔린 모듈 제작 완료
   źródło: ShopUI.json :: dataList[id=create_enkephalin_module_success].content
   limit: do 120 znaków
   EN: Module Assembled
   PL: Wyprodukowano Moduły Enkefaliny
48. [Przedmioty, sklep i profil gracza [unable_to_create_enkephalin_module] — tekst] 엔케팔린 모듈 제작 불가
   źródło: ShopUI.json :: dataList[id=unable_to_create_enkephalin_module].content
   limit: do 120 znaków
   EN: Cannot Assemble Modules
   PL: Nie można wyprodukować Modułów Enkefaliny
49. [Przedmioty, sklep i profil gracza [lack_of_enkephalin] — tekst] 엔케팔린 부족
   źródło: ShopUI.json :: dataList[id=lack_of_enkephalin].content
   limit: do 120 znaków
   EN: Not Enough Enkephalin
   PL: Za mało Enkefaliny
50. [Przedmioty, sklep i profil gracza [remain_days_with_number] — tekst] 남은 기간 {0}일
   źródło: ShopUI.json :: dataList[id=remain_days_with_number].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}d left
   PL: Pozostało dni: {0}
51. [Przedmioty, sklep i profil gracza [enkephalin_module] — tekst] 엔케팔린 모듈
   źródło: ShopUI.json :: dataList[id=enkephalin_module].content
   limit: do 120 znaków
   EN: Enkephalin Module
   PL: Moduł Enkefaliny
52. [Przedmioty, sklep i profil gracza [enkephalin_box] — tekst] 엔케팔린 박스
   źródło: ShopUI.json :: dataList[id=enkephalin_box].content
   limit: do 120 znaków
   EN: Enkephalin Box
   PL: Skrzynka Enkefaliny
53. [Przedmioty, sklep i profil gracza [today_purchase_count] — tekst] 금일 구매 횟수
   źródło: ShopUI.json :: dataList[id=today_purchase_count].content
   limit: do 120 znaków
   EN: Daily Count
   PL: Dzisiejsze zakupy
54. [Przedmioty, sklep i profil gracza [lack_of_lunacy_ask_to_move_shop] — tekst] 보유 광기가 부족합니다. 상점으로 이동하시겠습니까?
   źródło: ShopUI.json :: dataList[id=lack_of_lunacy_ask_to_move_shop].content
   limit: do 120 znaków
   EN: You don’t have enough Lunacy. Would you like to head to the shop?
   PL: Masz za mało Szaleństwa. Przejść do sklepu?
55. [Przedmioty, sklep i profil gracza [remain_hours_with_number] — tekst] 남은 기간 {0}시간
   źródło: ShopUI.json :: dataList[id=remain_hours_with_number].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}h left
   PL: Pozostało godzin: {0}
56. [Przedmioty, sklep i profil gracza [enkephalin_module_count_max] — tekst] 엔케팔린 모듈 수치 최대
   źródło: ShopUI.json :: dataList[id=enkephalin_module_count_max].content
   limit: do 120 znaków
   EN: Max Enkephalin Modules
   PL: Moduły Enkefaliny na maksimum
57. [Przedmioty, sklep i profil gracza [enkephalin_module_count_max_desc] — tekst] 엔케팔린 모듈 최대치를 초과하여 제작할 수 없습니다.
   źródło: ShopUI.json :: dataList[id=enkephalin_module_count_max_desc].content
   limit: do 120 znaków
   EN: Cannot assemble Modules; you have too many in storage.
   PL: Nie można wyprodukować Modułów Enkefaliny ponad maksimum.
58. [Przedmioty, sklep i profil gracza [mainui_shop_lunacy_package_tab] — tekst] 패키지 상점 2
   źródło: ShopUI.json :: dataList[id=mainui_shop_lunacy_package_tab].content
   limit: do 120 znaków
   EN: Packs #2
   PL: Sklep z pakietami 2
59. [Przedmioty, sklep i profil gracza [mainui_shop_until_season_finished] — tekst] 시즌 7 업데이트 전\n까지
   źródło: ShopUI.json :: dataList[id=mainui_shop_until_season_finished].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Until Season 7 Update
   PL: Do aktualizacji\nsezonu 7
60. [Przedmioty, sklep i profil gracza [mainui_shop_purchase] — tekst] 구매
   źródło: ShopUI.json :: dataList[id=mainui_shop_purchase].content
   limit: do 120 znaków
   EN: Purchase
   PL: Kup
61. [Przedmioty, sklep i profil gracza [mainui_shop_popup_title] — tekst] 상점
   źródło: ShopUI.json :: dataList[id=mainui_shop_popup_title].content
   limit: do 120 znaków
   EN: Shop
   PL: Sklep
62. [Przedmioty, sklep i profil gracza [paidShop_category_SPECIAL] — tekst] 특별
   źródło: ShopUI.json :: dataList[id=paidShop_category_SPECIAL].content
   limit: do 120 znaków
   EN: Special
   PL: Specjalne
63. [Przedmioty, sklep i profil gracza [paidShop_category_PACKAGE] — tekst] 패키지
   źródło: ShopUI.json :: dataList[id=paidShop_category_PACKAGE].content
   limit: do 120 znaków
   EN: Packs
   PL: Pakiety
64. [Przedmioty, sklep i profil gracza [paidShop_category_LUNACY] — tekst] 광기
   źródło: ShopUI.json :: dataList[id=paidShop_category_LUNACY].content
   limit: do 120 znaków
   EN: Lunacy
   PL: Szaleństwo
65. [Przedmioty, sklep i profil gracza [paidShop_category_GROWTH] — tekst] 성장
   źródło: ShopUI.json :: dataList[id=paidShop_category_GROWTH].content
   limit: do 120 znaków
   EN: Growth
   PL: Wzrost
66. [Przedmioty, sklep i profil gracza [returnpolicy_info_title] — tekst] 청약철회 안내
   źródło: ShopUI.json :: dataList[id=returnpolicy_info_title].content
   limit: do 120 znaków
   EN: Refund Policy
   PL: Informacja o odstąpieniu od umowy
67. [Przedmioty, sklep i profil gracza [paidShop_Tab_LIMITED] — tekst] 한정
   źródło: ShopUI.json :: dataList[id=paidShop_Tab_LIMITED].content
   limit: do 120 znaków
   EN: Limited
   PL: Limitowane
68. [Przedmioty, sklep i profil gracza [paidShop_Tab_WEEKLY] — tekst] 주간
   źródło: ShopUI.json :: dataList[id=paidShop_Tab_WEEKLY].content
   limit: do 120 znaków
   EN: Weekly
   PL: Tygodniowe
69. [Przedmioty, sklep i profil gracza [paidShop_Tab_MONTHLY] — tekst] 월간
   źródło: ShopUI.json :: dataList[id=paidShop_Tab_MONTHLY].content
   limit: do 120 znaków
   EN: Monthly
   PL: Miesięczne
70. [Przedmioty, sklep i profil gracza [paidShop_Tab_ALWAYS] — tekst] 상시
   źródło: ShopUI.json :: dataList[id=paidShop_Tab_ALWAYS].content
   limit: do 120 znaków
   EN: Always Available
   PL: Stałe
71. [Przedmioty, sklep i profil gracza [go_to_mail_popup] — tekst] 우편함으로 이동
   źródło: ShopUI.json :: dataList[id=go_to_mail_popup].content
   limit: do 120 znaków
   EN: To Inbox
   PL: Przejdź do skrzynki pocztowej
72. [Przedmioty, sklep i profil gracza [membership_remain_side_title] — tekst] [패키지 기간 알림]
   źródło: ShopUI.json :: dataList[id=membership_remain_side_title].content
   limit: do 120 znaków
   EN: [Pack Expiry Notice]
   PL: [Okres pakietów]
73. [Przedmioty, sklep i profil gracza [membership_remain_side_desc] — tekst] {0}의 이용 기간이 {1}일 남았습니다.
   źródło: ShopUI.json :: dataList[id=membership_remain_side_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {1} day(s) remaining for your {0}.
   PL: {0}: pozostało dni: {1}.
74. [Przedmioty, sklep i profil gracza [returnpolicy_table_battlePassPackge] — tekst] 림버스 패스 패키지
   źródło: ShopUI.json :: dataList[id=returnpolicy_table_battlePassPackge].content
   limit: do 120 znaków
   EN: Limbus Pass Package
   PL: Pakiet Przepustki Limbus
75. [Przedmioty, sklep i profil gracza [paid_runacy_lack] — tekst] 유료 광기가 부족하여 구매할 수 없습니다.
   źródło: ShopUI.json :: dataList[id=paid_runacy_lack].content
   limit: do 120 znaków
   EN: Not enough paid Lunacy.
   PL: Za mało płatnego Szaleństwa, by dokonać zakupu.
76. [Przedmioty, sklep i profil gracza [membership_remain_side_desc_oneDay] — tekst] {0}의 이용 기간 만료일입니다.
   źródło: ShopUI.json :: dataList[id=membership_remain_side_desc_oneDay].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0} expires today.
   PL: Dziś wygasa: {0}.
77. [Przedmioty, sklep i profil gracza [restore_purchase_btn] — tekst] 구매 복구
   źródło: ShopUI.json :: dataList[id=restore_purchase_btn].content
   limit: do 120 znaków
   EN: Restore Purchase
   PL: Przywróć zakupy
78. [Przedmioty, sklep i profil gracza [restore_purchase_no_product] — tekst] 복구 가능한 상품이 없습니다.
   źródło: ShopUI.json :: dataList[id=restore_purchase_no_product].content
   limit: do 120 znaków
   EN: No product available for restoration.
   PL: Brak produktów do przywrócenia.
79. [Przedmioty, sklep i profil gracza [restore_purchase_succeed] — tekst] 미수령 상품의 복구가 완료되었습니다.
   źródło: ShopUI.json :: dataList[id=restore_purchase_succeed].content
   limit: do 120 znaków
   EN: Your unclaimed products have been restored.
   PL: Przywrócono nieodebrane produkty.
80. [Przedmioty, sklep i profil gracza [paid_already] — tekst] 이미 구매한 상품입니다.
   źródło: ShopUI.json :: dataList[id=paid_already].content
   limit: do 120 znaków
   EN: This item has already been purchased.
   PL: Ten produkt został już kupiony.

## Przedmioty, sklep i profil gracza: UnlockCode-1
- plik gry: `UnlockCode-1.json`

81. [Przedmioty, sklep i profil gracza [101] — warunek odblokowania] 주요 이야기 1장 클리어
   źródło: UnlockCode-1.json :: dataList[id=101].openCondition
   limit: do 120 znaków
   EN: Clear Canto 1
   PL: Ukończ rozdział 1 głównej historii
82. [Przedmioty, sklep i profil gracza [101] — powiązany rozdział] Canto I
   źródło: UnlockCode-1.json :: dataList[id=101].relatedChapterText
   limit: do 120 znaków
   EN: Canto I
   PL: Canto I
83. [Przedmioty, sklep i profil gracza [102] — warunek odblokowania] 주요 이야기 2장 클리어
   źródło: UnlockCode-1.json :: dataList[id=102].openCondition
   limit: do 120 znaków
   EN: Clear Canto 2
   PL: Ukończ rozdział 2 głównej historii
84. [Przedmioty, sklep i profil gracza [102] — powiązany rozdział] Canto II
   źródło: UnlockCode-1.json :: dataList[id=102].relatedChapterText
   limit: do 120 znaków
   EN: Canto II
   PL: Canto II
85. [Przedmioty, sklep i profil gracza [103] — warunek odblokowania] 주요 이야기 3장 클리어
   źródło: UnlockCode-1.json :: dataList[id=103].openCondition
   limit: do 120 znaków
   EN: Clear Canto 3
   PL: Ukończ rozdział 3 głównej historii
86. [Przedmioty, sklep i profil gracza [103] — powiązany rozdział] Canto III
   źródło: UnlockCode-1.json :: dataList[id=103].relatedChapterText
   limit: do 120 znaków
   EN: Canto III
   PL: Canto III
87. [Przedmioty, sklep i profil gracza [104] — warunek odblokowania] 주요 이야기 4장 클리어
   źródło: UnlockCode-1.json :: dataList[id=104].openCondition
   limit: do 120 znaków
   EN: Clear Canto 4
   PL: Ukończ rozdział 4 głównej historii
88. [Przedmioty, sklep i profil gracza [104] — powiązany rozdział] Canto IV
   źródło: UnlockCode-1.json :: dataList[id=104].relatedChapterText
   limit: do 120 znaków
   EN: Canto IV
   PL: Canto IV
89. [Przedmioty, sklep i profil gracza [105] — warunek odblokowania] 주요 이야기 5장 클리어
   źródło: UnlockCode-1.json :: dataList[id=105].openCondition
   limit: do 120 znaków
   EN: Clear Canto 5
   PL: Ukończ rozdział 5 głównej historii
90. [Przedmioty, sklep i profil gracza [105] — komunikat limitu poziomu] 인격의 레벨 상한은 스토리 진행도에 따라 개방되며,\n이 티켓으로 달성할 수 있는 최대 레벨(Lv. {0})은\n주요 이야기 5장을 클리어할 경우 개방됩니다.
   źródło: UnlockCode-1.json :: dataList[id=105].askLevelUp
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Identity level caps are unlocked by progressing through the main story,\nand the highest level achievable with this ticket(Lv. {0})\nwill be unlocked upon clearing Main Story Canto V.
   PL: Maksymalny poziom Tożsamości odblokowuje się wraz z postępem fabuły,\na najwyższy poziom osiągalny tym biletem (poz. {0})\nodblokuje się po ukończeniu rozdziału 5 głównej historii.
91. [Przedmioty, sklep i profil gracza [105] — powiązany rozdział] Canto V
   źródło: UnlockCode-1.json :: dataList[id=105].relatedChapterText
   limit: do 120 znaków
   EN: Canto V
   PL: Canto V
92. [Przedmioty, sklep i profil gracza [106] — warunek odblokowania] 주요 이야기 6장 클리어
   źródło: UnlockCode-1.json :: dataList[id=106].openCondition
   limit: do 120 znaków
   EN: Clear Canto 6
   PL: Ukończ rozdział 6 głównej historii
93. [Przedmioty, sklep i profil gracza [106] — komunikat limitu poziomu] 인격의 레벨 상한은 스토리 진행도에 따라 개방되며,\n이 티켓으로 달성할 수 있는 최대 레벨(Lv. {0})은\n주요 이야기 6장을 클리어할 경우 개방됩니다.
   źródło: UnlockCode-1.json :: dataList[id=106].askLevelUp
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Identity level caps are unlocked by progressing through the main story,\nand the highest level achievable with this ticket(Lv. {0})\nwill be unlocked upon clearing Main Story Canto VI.
   PL: Maksymalny poziom Tożsamości odblokowuje się wraz z postępem fabuły,\na najwyższy poziom osiągalny tym biletem (poz. {0})\nodblokuje się po ukończeniu rozdziału 6 głównej historii.
94. [Przedmioty, sklep i profil gracza [106] — powiązany rozdział] Canto VI
   źródło: UnlockCode-1.json :: dataList[id=106].relatedChapterText
   limit: do 120 znaków
   EN: Canto VI
   PL: Canto VI
95. [Przedmioty, sklep i profil gracza [108] — warunek odblokowania] 주요 이야기 8장 클리어
   źródło: UnlockCode-1.json :: dataList[id=108].openCondition
   limit: do 120 znaków
   EN: Clear Canto 8
   PL: Ukończ rozdział 8 głównej historii
96. [Przedmioty, sklep i profil gracza [108] — komunikat limitu poziomu] 인격의 레벨 상한은 스토리 진행도에 따라 개방되며,\n이 티켓으로 달성할 수 있는 최대 레벨(Lv. {0})은\n주요 이야기 8장을 클리어할 경우 개방됩니다.
   źródło: UnlockCode-1.json :: dataList[id=108].askLevelUp
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Identity level caps are unlocked by progressing through the main story,\nand the highest level achievable with this ticket(Lv. {0})\nwill be unlocked upon clearing Main Story Canto VIII.
   PL: Maksymalny poziom Tożsamości odblokowuje się wraz z postępem fabuły,\na najwyższy poziom osiągalny tym biletem (poz. {0})\nodblokuje się po ukończeniu rozdziału 8 głównej historii.
97. [Przedmioty, sklep i profil gracza [108] — wymagany etap] 8-33 클리어
   źródło: UnlockCode-1.json :: dataList[id=108].openConditionNumber
   limit: do 120 znaków
   EN: Clear 8-33
   PL: Ukończ 8-33
98. [Przedmioty, sklep i profil gracza [108] — powiązany rozdział] Canto VIII
   źródło: UnlockCode-1.json :: dataList[id=108].relatedChapterText
   limit: do 120 znaków
   EN: Canto VIII
   PL: Canto VIII
99. [Przedmioty, sklep i profil gracza [9103] — warunek odblokowania] 헬스치킨 클리어
   źródło: UnlockCode-1.json :: dataList[id=9103].openCondition
   limit: do 120 znaków
   EN: Clear Hell's Chicken
   PL: Ukończ: Hell’s Chicken
100. [Przedmioty, sklep i profil gracza [9103] — powiązany rozdział] 헬스치킨
   źródło: UnlockCode-1.json :: dataList[id=9103].relatedChapterText
   limit: do 120 znaków
   EN: Hell's Chicken
   PL: Hell’s Chicken
101. [Przedmioty, sklep i profil gracza [9104] — warunek odblokowania] 우.미.다 클리어
   źródło: UnlockCode-1.json :: dataList[id=9104].openCondition
   limit: do 120 znaków
   EN: Clear S.E.A.
   PL: Ukończ: M.O.R.Z.E.
102. [Przedmioty, sklep i profil gracza [9104] — powiązany rozdział] 우.미.다
   źródło: UnlockCode-1.json :: dataList[id=9104].relatedChapterText
   limit: do 120 znaków
   EN: S.E.A.
   PL: M.O.R.Z.E.
103. [Przedmioty, sklep i profil gracza [9105] — warunek odblokowania] 20번구의 기적 클리어
   źródło: UnlockCode-1.json :: dataList[id=9105].openCondition
   limit: do 120 znaków
   EN: Clear Miracle in District 20
   PL: Ukończ: Cud w Dystrykcie 20
104. [Przedmioty, sklep i profil gracza [9105] — powiązany rozdział] 20번구의 기적
   źródło: UnlockCode-1.json :: dataList[id=9105].relatedChapterText
   limit: do 120 znaków
   EN: Miracle in District 20
   PL: Cud w Dystrykcie 20
105. [Przedmioty, sklep i profil gracza [9106] — warunek odblokowania] 제2회 발푸르기스의 밤 클리어
   źródło: UnlockCode-1.json :: dataList[id=9106].openCondition
   limit: do 120 znaków
   EN: Clear The 2nd Walpurgis Night
   PL: Ukończ: Druga Noc Walpurgii
106. [Przedmioty, sklep i profil gracza [9106] — powiązany rozdział] 제2회 발푸르기스의 밤
   źródło: UnlockCode-1.json :: dataList[id=9106].relatedChapterText
   limit: do 120 znaków
   EN: The 2nd Walpurgis Night
   PL: Druga Noc Walpurgii
107. [Przedmioty, sklep i profil gracza [9107] — warunek odblokowania] 육참골단 클리어
   źródło: UnlockCode-1.json :: dataList[id=9107].openCondition
   limit: do 120 znaków
   EN: Clear Yield My Flesh to Claim Their Bones
   PL: Ukończ: Poświęcić ciało, by zmiażdżyć kości
108. [Przedmioty, sklep i profil gracza [9107] — powiązany rozdział] 육참골단
   źródło: UnlockCode-1.json :: dataList[id=9107].relatedChapterText
   limit: do 120 znaków
   EN: Yield My Flesh to Claim Their Bones
   PL: Poświęcić ciało, by zmiażdżyć kości
109. [Przedmioty, sklep i profil gracza [9108] — warunek odblokowania] 제3회 발푸르기스의 밤 클리어
   źródło: UnlockCode-1.json :: dataList[id=9108].openCondition
   limit: do 120 znaków
   EN: Clear The 3rd Walpurgis Night
   PL: Ukończ: Trzecia Noc Walpurgii
110. [Przedmioty, sklep i profil gracza [9108] — powiązany rozdział] 제3회 발푸르기스의 밤
   źródło: UnlockCode-1.json :: dataList[id=9108].relatedChapterText
   limit: do 120 znaków
   EN: The 3rd Walpurgis Night
   PL: Trzecia Noc Walpurgii
111. [Przedmioty, sklep i profil gracza [9109] — warunek odblokowania] 시간살인시간 클리어
   źródło: UnlockCode-1.json :: dataList[id=9109].openCondition
   limit: do 120 znaków
   EN: Clear Timekilling Time
   PL: Ukończ: Czas zabijania czasu
112. [Przedmioty, sklep i profil gracza [9109] — powiązany rozdział] 시간살인시간
   źródło: UnlockCode-1.json :: dataList[id=9109].relatedChapterText
   limit: do 120 znaków
   EN: Timekilling Time
   PL: Czas zabijania czasu
113. [Przedmioty, sklep i profil gracza [107] — warunek odblokowania] 주요 이야기 7장 클리어
   źródło: UnlockCode-1.json :: dataList[id=107].openCondition
   limit: do 120 znaków
   EN: Clear Canto 7
   PL: Ukończ rozdział 7 głównej historii
114. [Przedmioty, sklep i profil gracza [107] — powiązany rozdział] Canto VII
   źródło: UnlockCode-1.json :: dataList[id=107].relatedChapterText
   limit: do 120 znaków
   EN: Canto VII
   PL: Canto VII
115. [Przedmioty, sklep i profil gracza [9110] — warunek odblokowania] 워프특급 살인사건 클리어
   źródło: UnlockCode-1.json :: dataList[id=9110].openCondition
   limit: do 120 znaków
   EN: Clear Murder on the WARP Express
   PL: Ukończ: Morderstwo w Warp Expressie
116. [Przedmioty, sklep i profil gracza [9110] — powiązany rozdział] 워프특급 살인사건
   źródło: UnlockCode-1.json :: dataList[id=9110].relatedChapterText
   limit: do 120 znaków
   EN: Murder on the WARP Express
   PL: Morderstwo\nw Warp Expressie
117. [Przedmioty, sklep i profil gracza [9111] — warunek odblokowania] 제4회 발푸르기스의 밤 클리어
   źródło: UnlockCode-1.json :: dataList[id=9111].openCondition
   limit: do 120 znaków
   EN: Clear The 4th Walpurgis Night
   PL: Ukończ: Czwarta Noc Walpurgii
118. [Przedmioty, sklep i profil gracza [9111] — powiązany rozdział] 제4회 발푸르기스의 밤
   źródło: UnlockCode-1.json :: dataList[id=9111].relatedChapterText
   limit: do 120 znaków
   EN: The 4th Walpurgis Night
   PL: Czwarta Noc Walpurgii
119. [Przedmioty, sklep i profil gracza [9113] — warunek odblokowania] 제5회 발푸르기스의 밤 클리어
   źródło: UnlockCode-1.json :: dataList[id=9113].openCondition
   limit: do 120 znaków
   EN: Clear The 5th Walpurgis Night
   PL: Ukończ: Piąta Noc Walpurgii
120. [Przedmioty, sklep i profil gracza [9113] — powiązany rozdział] 제5회 발푸르기스의 밤
   źródło: UnlockCode-1.json :: dataList[id=9113].relatedChapterText
   limit: do 120 znaków
   EN: The 5th Walpurgis Night
   PL: Piąta Noc Walpurgii
121. [Przedmioty, sklep i profil gracza [9114] — warunek odblokowania] LCB 정기검진 클리어
   źródło: UnlockCode-1.json :: dataList[id=9114].openCondition
   limit: do 120 znaków
   EN: Clear LCB Regular Check-up
   PL: Ukończ: Okresowe badania LCB
122. [Przedmioty, sklep i profil gracza [9114] — powiązany rozdział] LCB 정기검진
   źródło: UnlockCode-1.json :: dataList[id=9114].relatedChapterText
   limit: do 120 znaków
   EN: LCB Regular Check-up
   PL: Okresowe badania LCB
123. [Przedmioty, sklep i profil gracza [9116] — warunek odblokowania] 심야청소 클리어
   źródło: UnlockCode-1.json :: dataList[id=9116].openCondition
   limit: do 120 znaków
   EN: Clear Nocturnal Sweeping
   PL: Ukończ: Nocne zamiatanie
124. [Przedmioty, sklep i profil gracza [9116] — powiązany rozdział] 심야청소
   źródło: UnlockCode-1.json :: dataList[id=9116].relatedChapterText
   limit: do 120 znaków
   EN: Nocturnal Sweeping
   PL: Nocne zamiatanie
125. [Przedmioty, sklep i profil gracza [9117] — warunek odblokowania] 제6회 발푸르기스의 밤 클리어
   źródło: UnlockCode-1.json :: dataList[id=9117].openCondition
   limit: do 120 znaków
   EN: Clear The 6th Walpurgis Night
   PL: Ukończ: Szósta Noc Walpurgii
126. [Przedmioty, sklep i profil gracza [9117] — powiązany rozdział] 제6회 발푸르기스의 밤
   źródło: UnlockCode-1.json :: dataList[id=9117].relatedChapterText
   limit: do 120 znaków
   EN: The 6th Walpurgis Night
   PL: Szósta Noc Walpurgii
127. [Przedmioty, sklep i profil gracza [9119] — warunek odblokowania] 절차탁춘 클리어
   źródło: UnlockCode-1.json :: dataList[id=9119].openCondition
   limit: do 120 znaków
   EN: Clear Spring Cultivation
   PL: Ukończ: Wiosenne szlify
128. [Przedmioty, sklep i profil gracza [9119] — powiązany rozdział] 절차탁춘
   źródło: UnlockCode-1.json :: dataList[id=9119].relatedChapterText
   limit: do 120 znaków
   EN: Spring Cultivation
   PL: Wiosenne szlify
129. [Przedmioty, sklep i profil gracza [109] — warunek odblokowania] 주요 이야기 9장 클리어
   źródło: UnlockCode-1.json :: dataList[id=109].openCondition
   limit: do 120 znaków
   EN: Clear Canto 9
   PL: Ukończ rozdział 9 głównej historii
130. [Przedmioty, sklep i profil gracza [109] — powiązany rozdział] Canto IX
   źródło: UnlockCode-1.json :: dataList[id=109].relatedChapterText
   limit: do 120 znaków
   EN: Canto IX
   PL: Canto IX
131. [Przedmioty, sklep i profil gracza [9123] — warunek odblokowania] 제8회 발푸르기스의 밤 클리어
   źródło: UnlockCode-1.json :: dataList[id=9123].openCondition
   limit: do 120 znaków
   EN: Clear The 8th Walpurgis Night
   PL: Ukończ: Ósma Noc Walpurgii
132. [Przedmioty, sklep i profil gracza [9123] — powiązany rozdział] 제8회 발푸르기스의 밤
   źródło: UnlockCode-1.json :: dataList[id=9123].relatedChapterText
   limit: do 120 znaków
   EN: The 8th Walpurgis Night
   PL: Ósma Noc Walpurgii
133. [Przedmioty, sklep i profil gracza [9125] — warunek odblokowania] 타래 엮기 클리어
   źródło: UnlockCode-1.json :: dataList[id=9125].openCondition
   limit: do 120 znaków
   EN: Clear Twining Threads
   PL: Ukończ: Splatanie nici
134. [Przedmioty, sklep i profil gracza [9125] — wymagany etap] 9.5-14 클리어
   źródło: UnlockCode-1.json :: dataList[id=9125].openConditionNumber
   limit: do 120 znaków
   EN: Clear 9.5-14
   PL: Ukończ 9.5-14
135. [Przedmioty, sklep i profil gracza [9125] — powiązany rozdział] 타래 엮기
   źródło: UnlockCode-1.json :: dataList[id=9125].relatedChapterText
   limit: do 120 znaków
   EN: Twining Threads
   PL: Splatanie nici
136. [Przedmioty, sklep i profil gracza [912520] — warunek odblokowania] 사영전투][투전영사 - 타래 엮기 Normal 난이도 클리어
   źródło: UnlockCode-1.json :: dataList[id=912520].openCondition
   limit: do 120 znaków
   EN: Clear Reflectrial][lairtcelfeR - Twining Threads on Normal Difficulty
   PL: Ukończ Bój odbić][ićbdo jóB - Splatanie nici na poziomie Normal
137. [Przedmioty, sklep i profil gracza [912521] — warunek odblokowania] 사영전투][투전영사 - 타래 엮기 Hard 난이도 클리어
   źródło: UnlockCode-1.json :: dataList[id=912521].openCondition
   limit: do 120 znaków
   EN: Clear Reflectrial][lairtcelfeR - Twining Threads on Hard Difficulty
   PL: Ukończ Bój odbić][ićbdo jóB - Splatanie nici na poziomie Hard
138. [Przedmioty, sklep i profil gracza [9126] — warunek odblokowania] 심야청소 BokGak 클리어
   źródło: UnlockCode-1.json :: dataList[id=9126].openCondition
   limit: do 120 znaków
   EN: Clear Nocturnal Sweeping BokGak
   PL: Ukończ: Nocne zamiatanie BokGak
139. [Przedmioty, sklep i profil gracza [9126] — wymagany etap] 7.5-26 Hard 클리어
   źródło: UnlockCode-1.json :: dataList[id=9126].openConditionNumber
   limit: do 120 znaków
   EN: Clear 7.5-26 on Hard Difficulty
   PL: Ukończ 7.5-26 (Hard)
140. [Przedmioty, sklep i profil gracza [9126] — powiązany rozdział] 심야청소 BokGak
   źródło: UnlockCode-1.json :: dataList[id=9126].relatedChapterText
   limit: do 120 znaków
   EN: Nocturnal Sweeping BokGak
   PL: Nocne zamiatanie BokGak
141. [Przedmioty, sklep i profil gracza [912620] — warunek odblokowania] 사영전투][투전영사 - 심야청소 BokGak Normal 난이도 클리어
   źródło: UnlockCode-1.json :: dataList[id=912620].openCondition
   limit: do 120 znaków
   EN: Clear Reflectrial][lairtcelfeR - Nocturnal Sweeping BokGak on Normal Difficulty
   PL: Ukończ Bój odbić][ićbdo jóB - Nocne zamiatanie BokGak na poziomie Normal
142. [Przedmioty, sklep i profil gracza [912621] — warunek odblokowania] 사영전투][투전영사 - 심야청소 BokGak Hard 난이도 클리어
   źródło: UnlockCode-1.json :: dataList[id=912621].openCondition
   limit: do 120 znaków
   EN: Clear Reflectrial][lairtcelfeR - Nocturnal Sweeping BokGak on Hard Difficulty
   PL: Ukończ Bój odbić][ićbdo jóB - Nocne zamiatanie BokGak na poziomie Hard
143. [Przedmioty, sklep i profil gracza [9127] — warunek odblokowania] 경험기억 클리어
   źródło: UnlockCode-1.json :: dataList[id=9127].openCondition
   limit: do 120 znaków
   EN: Clear Mnestic Experience
   PL: Ukończ: Pamięć doświadczeń
144. [Przedmioty, sklep i profil gracza [9127] — wymagany etap] 9.5-26 클리어
   źródło: UnlockCode-1.json :: dataList[id=9127].openConditionNumber
   limit: do 120 znaków
   EN: Clear 9.5-26
   PL: Ukończ 9.5-26
145. [Przedmioty, sklep i profil gracza [9127] — powiązany rozdział] 경험기억
   źródło: UnlockCode-1.json :: dataList[id=9127].relatedChapterText
   limit: do 120 znaków
   EN: Mnestic Experience
   PL: Pamięć doświadczeń
146. [Przedmioty, sklep i profil gracza [912720] — warunek odblokowania] 사영전투][투전영사 - 경험기억 Normal 난이도 클리어
   źródło: UnlockCode-1.json :: dataList[id=912720].openCondition
   limit: do 120 znaków
   EN: Clear Reflectrial][lairtcelfeR - Mnestic Experience on Normal Difficulty
   PL: Ukończ Bój odbić][ićbdo jóB - Pamięć doświadczeń na poziomie Normal
147. [Przedmioty, sklep i profil gracza [912721] — warunek odblokowania] 사영전투][투전영사 - 경험기억 Hard 난이도 클리어
   źródło: UnlockCode-1.json :: dataList[id=912721].openCondition
   limit: do 120 znaków
   EN: Clear Reflectrial][lairtcelfeR - Mnestic Experience on Hard Difficulty
   PL: Ukończ Bój odbić][ićbdo jóB - Pamięć doświadczeń na poziomie Hard
148. [Przedmioty, sklep i profil gracza [100001] — warunek odblokowania] 거울굴절철도 1호선 클리어
   źródło: UnlockCode-1.json :: dataList[id=100001].openCondition
   limit: do 120 znaków
   EN: Clear Refraction Railway Line 1
   PL: Ukończ: linia 1 Kolei Refrakcyjnej
149. [Przedmioty, sklep i profil gracza [100001] — powiązany rozdział] 거울굴절철도 1호선
   źródło: UnlockCode-1.json :: dataList[id=100001].relatedChapterText
   limit: do 120 znaków
   EN: Refraction Railway Line 1
   PL: Lustrzana Kolej Refrakcyjna, linia 1
150. [Przedmioty, sklep i profil gracza [100002] — warunek odblokowania] 거울굴절철도 2호선 클리어
   źródło: UnlockCode-1.json :: dataList[id=100002].openCondition
   limit: do 120 znaków
   EN: Clear Refraction Railway Line 2
   PL: Ukończ: linia 2 Kolei Refrakcyjnej
151. [Przedmioty, sklep i profil gracza [100002] — powiązany rozdział] 거울굴절철도 2호선
   źródło: UnlockCode-1.json :: dataList[id=100002].relatedChapterText
   limit: do 120 znaków
   EN: Refraction Railway Line 2
   PL: Lustrzana Kolej Refrakcyjna, linia 2
152. [Przedmioty, sklep i profil gracza [100003] — warunek odblokowania] 거울굴절철도 3호선 클리어
   źródło: UnlockCode-1.json :: dataList[id=100003].openCondition
   limit: do 120 znaków
   EN: Clear Refraction Railway Line 3
   PL: Ukończ: linia 3 Kolei Refrakcyjnej
153. [Przedmioty, sklep i profil gracza [100003] — powiązany rozdział] 거울굴절철도 3호선
   źródło: UnlockCode-1.json :: dataList[id=100003].relatedChapterText
   limit: do 120 znaków
   EN: Refraction Railway Line 3
   PL: Lustrzana Kolej Refrakcyjna, linia 3
154. [Przedmioty, sklep i profil gracza [100004] — warunek odblokowania] 거울굴절철도 4호선 클리어
   źródło: UnlockCode-1.json :: dataList[id=100004].openCondition
   limit: do 120 znaków
   EN: Clear Refraction Railway Line 4
   PL: Ukończ: linia 4 Kolei Refrakcyjnej
155. [Przedmioty, sklep i profil gracza [100004] — powiązany rozdział] 거울굴절철도 4호선
   źródło: UnlockCode-1.json :: dataList[id=100004].relatedChapterText
   limit: do 120 znaków
   EN: Refraction Railway Line 4
   PL: Lustrzana Kolej Refrakcyjna, linia 4
156. [Przedmioty, sklep i profil gracza [100005] — warunek odblokowania] 거울굴절철도 5호선 클리어
   źródło: UnlockCode-1.json :: dataList[id=100005].openCondition
   limit: do 120 znaków
   EN: Clear Refraction Railway Line 5
   PL: Ukończ: linia 5 Kolei Refrakcyjnej
157. [Przedmioty, sklep i profil gracza [100005] — powiązany rozdział] 거울굴절철도 5호선
   źródło: UnlockCode-1.json :: dataList[id=100005].relatedChapterText
   limit: do 120 znaków
   EN: Refraction Railway Line 5
   PL: Lustrzana Kolej Refrakcyjna, linia 5
158. [Przedmioty, sklep i profil gracza [100006] — warunek odblokowania] 거울굴절철도 6호선 클리어
   źródło: UnlockCode-1.json :: dataList[id=100006].openCondition
   limit: do 120 znaków
   EN: Clear Refraction Railway Line 6
   PL: Ukończ: linia 6 Kolei Refrakcyjnej
159. [Przedmioty, sklep i profil gracza [100006] — powiązany rozdział] 거울굴절철도 6호선
   źródło: UnlockCode-1.json :: dataList[id=100006].relatedChapterText
   limit: do 120 znaków
   EN: Refraction Railway Line 6
   PL: Lustrzana Kolej Refrakcyjna, linia 6
160. [Przedmioty, sklep i profil gracza [101001] — warunek odblokowania] 거울굴절철도 1호선 BokGak 클리어
   źródło: UnlockCode-1.json :: dataList[id=101001].openCondition
   limit: do 120 znaków
   EN: Clear Refraction Railway Line 1 BokGak
   PL: Ukończ: linia 1 Kolei Refrakcyjnej BokGak
161. [Przedmioty, sklep i profil gracza [101001] — powiązany rozdział] 거울굴절철도 1호선 BokGak
   źródło: UnlockCode-1.json :: dataList[id=101001].relatedChapterText
   limit: do 120 znaków
   EN: Refraction Railway Line 1 BokGak
   PL: Lustrzana Kolej Refrakcyjna, linia 1 BokGak
162. [Przedmioty, sklep i profil gracza [101002] — warunek odblokowania] 거울굴절철도 2호선 BokGak 클리어
   źródło: UnlockCode-1.json :: dataList[id=101002].openCondition
   limit: do 120 znaków
   EN: Clear Refraction Railway Line 2 BokGak
   PL: Ukończ: linia 2 Kolei Refrakcyjnej BokGak
163. [Przedmioty, sklep i profil gracza [101002] — powiązany rozdział] 거울굴절철도 2호선 BokGak
   źródło: UnlockCode-1.json :: dataList[id=101002].relatedChapterText
   limit: do 120 znaków
   EN: Refraction Railway Line 2 BokGak
   PL: Lustrzana Kolej Refrakcyjna, linia 2 BokGak
164. [Przedmioty, sklep i profil gracza [912722] — warunek odblokowania] 사영전투][투전영사 - 삽시호 Normal 난이도 클리어
   źródło: UnlockCode-1.json :: dataList[id=912722].openCondition
   limit: do 120 znaków
   EN: Clear Reflectrial][lairtcelfeR - Chachihu on Normal Difficulty
   PL: Ukończ Bój odbić][ićbdo jóB - Chachihu na poziomie Normal
165. [Przedmioty, sklep i profil gracza [912723] — warunek odblokowania] 사영전투][투전영사 - 삽시호 Hard 난이도 클리어
   źródło: UnlockCode-1.json :: dataList[id=912723].openCondition
   limit: do 120 znaków
   EN: Clear Reflectrial][lairtcelfeR - Chachihu on Hard Difficulty
   PL: Ukończ Bój odbić][ićbdo jóB - Chachihu na poziomie Hard
166. [Przedmioty, sklep i profil gracza [110] — warunek odblokowania] 주요 이야기 10장 클리어
   źródło: UnlockCode-1.json :: dataList[id=110].openCondition
   limit: do 120 znaków
   EN: Clear Canto 10
   PL: Ukończ rozdział 10 głównej historii
167. [Przedmioty, sklep i profil gracza [110] — wymagany etap] 10-7 클리어
   źródło: UnlockCode-1.json :: dataList[id=110].openConditionNumber
   limit: do 120 znaków
   EN: Clear 10-7
   PL: Ukończ 10-7
168. [Przedmioty, sklep i profil gracza [110] — powiązany rozdział] Canto X
   źródło: UnlockCode-1.json :: dataList[id=110].relatedChapterText
   limit: do 120 znaków
   EN: Canto X
   PL: Canto X
169. [Przedmioty, sklep i profil gracza [9128] — warunek odblokowania] 주요 이야기 10장 클리어
   źródło: UnlockCode-1.json :: dataList[id=9128].openCondition
   (powtórzenie elementu 166 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
170. [Przedmioty, sklep i profil gracza [9128] — wymagany etap] 10-7 클리어
   źródło: UnlockCode-1.json :: dataList[id=9128].openConditionNumber
   (powtórzenie elementu 167 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Przedmioty, sklep i profil gracza [9128] — powiązany rozdział] Canto X
   źródło: UnlockCode-1.json :: dataList[id=9128].relatedChapterText
   (powtórzenie elementu 168 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
172. [Przedmioty, sklep i profil gracza [9129] — warunek odblokowania] 제10회 발푸르기스의 밤 클리어
   źródło: UnlockCode-1.json :: dataList[id=9129].openCondition
   limit: do 120 znaków
   EN: Clear The 10th Walpurgis Night
   PL: Ukończ: Dziesiąta Noc Walpurgii
173. [Przedmioty, sklep i profil gracza [9129] — powiązany rozdział] 제10회 발푸르기스의 밤
   źródło: UnlockCode-1.json :: dataList[id=9129].relatedChapterText
   limit: do 120 znaków
   EN: The 10th Walpurgis Night
   PL: Dziesiąta Noc Walpurgii

## Przedmioty, sklep i profil gracza: UserBanner-a1c7p3
- plik gry: `UserBanner-a1c7p3.json`

174. [Przedmioty, sklep i profil gracza [44] — nazwa — tylko EN w danych gry] Season 5 Celebratory Banner
   źródło: UserBanner-a1c7p3.json :: dataList[id=44].name
   limit: do 40 znaków
   EN: Season 5 Celebratory Banner
   PL: Baner na otwarcie sezonu 5
175. [Przedmioty, sklep i profil gracza [44] — opis — tylko EN w danych gry] Obtained at Season 5 Free Pass Level 1
   źródło: UserBanner-a1c7p3.json :: dataList[id=44].desc
   limit: do 120 znaków
   EN: Obtained at Season 5 Free Pass Level 1
   PL: Do zdobycia na 1. poziomie darmowych nagród Sezonu 5: Oblivion
176. [Przedmioty, sklep i profil gracza [45] — nazwa — tylko EN w danych gry] Season 5 Completion Banner
   źródło: UserBanner-a1c7p3.json :: dataList[id=45].name
   limit: do 40 znaków
   EN: Season 5 Completion Banner
   PL: Baner na ukończenie sezonu 5
177. [Przedmioty, sklep i profil gracza [45] — opis — tylko EN w danych gry] Obtained at Season 5 Limbus Pass Level 120
   źródło: UserBanner-a1c7p3.json :: dataList[id=45].desc
   limit: do 120 znaków
   EN: Obtained at Season 5 Limbus Pass Level 120
   PL: Do zdobycia na 120. poziomie nagród Przepustki Limbus Sezonu 5: Oblivion
178. [Przedmioty, sklep i profil gracza [46] — nazwa — tylko EN w danych gry] Season 5 Limbus Package Special Banner
   źródło: UserBanner-a1c7p3.json :: dataList[id=46].name
   limit: do 60 znaków
   EN: Season 5 Limbus Package Special Banner
   PL: Specjalny baner pakietu Limbus sezonu 5
179. [Przedmioty, sklep i profil gracza [46] — opis — tylko EN w danych gry] Obtained from Season 5 Limbus Pass Package
   źródło: UserBanner-a1c7p3.json :: dataList[id=46].desc
   limit: do 120 znaków
   EN: Obtained from Season 5 Limbus Pass Package
   PL: Do zdobycia z pakietu Przepustki Limbus Sezonu 5: Oblivion
180. [Przedmioty, sklep i profil gracza [47] — nazwa — tylko EN w danych gry] Season 5 Limbus Package Special Banner II
   źródło: UserBanner-a1c7p3.json :: dataList[id=47].name
   limit: do 60 znaków
   EN: Season 5 Limbus Package Special Banner II
   PL: Specjalny baner pakietu Limbus sezonu 5 II
181. [Przedmioty, sklep i profil gracza [47] — opis — tylko EN w danych gry] Obtained from Season 5 Limbus Pass Package
   źródło: UserBanner-a1c7p3.json :: dataList[id=47].desc
   (powtórzenie elementu 179 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserBanner-a1c8p1
- plik gry: `UserBanner-a1c8p1.json`

182. [Przedmioty, sklep i profil gracza [60] — nazwa — tylko EN w danych gry] Season 6 Celebratory Banner
   źródło: UserBanner-a1c8p1.json :: dataList[id=60].name
   limit: do 40 znaków
   EN: Season 6 Celebratory Banner
   PL: Baner na otwarcie sezonu 6
183. [Przedmioty, sklep i profil gracza [60] — opis — tylko EN w danych gry] Obtained at Season 6 Free Pass Level 1
   źródło: UserBanner-a1c8p1.json :: dataList[id=60].desc
   limit: do 120 znaków
   EN: Obtained at Season 6 Free Pass Level 1
   PL: Do zdobycia na 1. poziomie darmowych nagród Sezonu 6: Zang Hua Yin
184. [Przedmioty, sklep i profil gracza [61] — nazwa — tylko EN w danych gry] Season 6 Completion Banner
   źródło: UserBanner-a1c8p1.json :: dataList[id=61].name
   limit: do 40 znaków
   EN: Season 6 Completion Banner
   PL: Baner na ukończenie sezonu 6
185. [Przedmioty, sklep i profil gracza [61] — opis — tylko EN w danych gry] Obtained at Season 6 Limbus Pass Level 120
   źródło: UserBanner-a1c8p1.json :: dataList[id=61].desc
   limit: do 120 znaków
   EN: Obtained at Season 6 Limbus Pass Level 120
   PL: Do zdobycia na 120. poziomie nagród Przepustki Limbus Sezonu 6: Zang Hua Yin
186. [Przedmioty, sklep i profil gracza [62] — nazwa — tylko EN w danych gry] Season 6 Limbus Package Special Banner
   źródło: UserBanner-a1c8p1.json :: dataList[id=62].name
   limit: do 60 znaków
   EN: Season 6 Limbus Package Special Banner
   PL: Specjalny baner pakietu Limbus sezonu 6
187. [Przedmioty, sklep i profil gracza [62] — opis — tylko EN w danych gry] Obtained from Season 6 Limbus Pass Package
   źródło: UserBanner-a1c8p1.json :: dataList[id=62].desc
   limit: do 120 znaków
   EN: Obtained from Season 6 Limbus Pass Package
   PL: Do zdobycia z pakietu Przepustki Limbus Sezonu 6: Zang Hua Yin
188. [Przedmioty, sklep i profil gracza [63] — nazwa — tylko EN w danych gry] Magical Girl
   źródło: UserBanner-a1c8p1.json :: dataList[id=63].name
   limit: do 40 znaków
   EN: Magical Girl
   PL: Magiczna Dziewczyna
189. [Przedmioty, sklep i profil gracza [63] — opis — tylko EN w danych gry] Obtained from the 6th Walpurgis Night event
   źródło: UserBanner-a1c8p1.json :: dataList[id=63].desc
   limit: do 120 znaków
   EN: Obtained from the 6th Walpurgis Night event
   PL: Do zdobycia w wydarzeniu Szóstej Nocy Walpurgii
190. [Przedmioty, sklep i profil gracza [64] — nazwa — tylko EN w danych gry] Spring Cultivation
   źródło: UserBanner-a1c8p1.json :: dataList[id=64].name
   limit: do 40 znaków
   EN: Spring Cultivation
   PL: Wiosenne szlify
191. [Przedmioty, sklep i profil gracza [64] — opis — tylko EN w danych gry] Obtained from the 'Spring Cultivation' event
   źródło: UserBanner-a1c8p1.json :: dataList[id=64].desc
   limit: do 120 znaków
   EN: Obtained from the 'Spring Cultivation' event
   PL: Do zdobycia w wydarzeniu “Wiosenne szlify”
192. [Przedmioty, sklep i profil gracza [65] — nazwa — tylko EN w danych gry] Spring Cultivation - Special Banner
   źródło: UserBanner-a1c8p1.json :: dataList[id=65].name
   limit: do 50 znaków
   EN: Spring Cultivation - Special Banner
   PL: Wiosenne szlify - baner specjalny
193. [Przedmioty, sklep i profil gracza [65] — opis — tylko EN w danych gry] Obtained from the 'Spring Cultivation' event
   źródło: UserBanner-a1c8p1.json :: dataList[id=65].desc
   (powtórzenie elementu 191 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
194. [Przedmioty, sklep i profil gracza [69] — nazwa — tylko EN w danych gry] Pilgrimage of Compassion
   źródło: UserBanner-a1c8p1.json :: dataList[id=69].name
   limit: do 40 znaków
   EN: Pilgrimage of Compassion
   PL: Pielgrzymka dobrej woli
195. [Przedmioty, sklep i profil gracza [69] — opis — tylko EN w danych gry] Obtained from the Pilgrimage of Compassion event
   źródło: UserBanner-a1c8p1.json :: dataList[id=69].desc
   limit: do 120 znaków
   EN: Obtained from the Pilgrimage of Compassion event
   PL: Do zdobycia w wydarzeniu “Pielgrzymka dobrej woli”
196. [Przedmioty, sklep i profil gracza [70] — nazwa — tylko EN w danych gry] Pilgrimage of Compassion - Special Banner
   źródło: UserBanner-a1c8p1.json :: dataList[id=70].name
   limit: do 60 znaków
   EN: Pilgrimage of Compassion - Special Banner
   PL: Pielgrzymka dobrej woli - baner specjalny
197. [Przedmioty, sklep i profil gracza [70] — opis — tylko EN w danych gry] Obtained from the Pilgrimage of Compassion event
   źródło: UserBanner-a1c8p1.json :: dataList[id=70].desc
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserBanner
- plik gry: `UserBanner.json`

198. [Przedmioty, sklep i profil gracza [1] — nazwa] 시즌 1 시작 기념 배너
   źródło: UserBanner.json :: dataList[id=1].name
   limit: do 40 znaków
   EN: Season 1 Celebratory Banner
   PL: Baner na otwarcie sezonu 1
199. [Przedmioty, sklep i profil gracza [1] — opis] 시즌 1 오리엔테이션 무료 보상 1레벨에 획득
   źródło: UserBanner.json :: dataList[id=1].desc
   limit: do 120 znaków
   EN: Obtained at Season 1 Free Pass Level 1
   PL: Do zdobycia na 1. poziomie darmowych nagród Sezonu 1: Orientation
200. [Przedmioty, sklep i profil gracza [2] — nazwa] 시즌 1 완료 기념 배너
   źródło: UserBanner.json :: dataList[id=2].name
   limit: do 40 znaków
   EN: Season 1 Completion Banner
   PL: Baner ukończenia sezonu 1
201. [Przedmioty, sklep i profil gracza [2] — opis] 시즌 1 오리엔테이션 림버스 패스 보상 60레벨에 획득
   źródło: UserBanner.json :: dataList[id=2].desc
   limit: do 120 znaków
   EN: Obtained at Season 1 Limbus Pass Level 60
   PL: Do zdobycia na 60. poziomie nagród Przepustki Limbus Sezonu 1: Orientation
202. [Przedmioty, sklep i profil gracza [3] — nazwa] 근무 실적 우수 사원
   źródło: UserBanner.json :: dataList[id=3].name
   limit: do 40 znaków
   EN: Proof of Diligent Attendance
   PL: Wzorowy pracownik
203. [Przedmioty, sklep i profil gracza [3] — opis] 신입 관리자 근태 보상 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=3].desc
   limit: do 120 znaków
   EN: Obtained from the New-hire’s Attendance Rewards event.
   PL: Do zdobycia w wydarzeniu “Nagrody za obecność dla nowych Kierowników”
204. [Przedmioty, sklep i profil gracza [4] — nazwa] 상냥한 관리자
   źródło: UserBanner.json :: dataList[id=4].name
   limit: do 40 znaków
   EN: Kind Manager
   PL: Życzliwy Kierownik
205. [Przedmioty, sklep i profil gracza [4] — opis] 신입 관리자 근태 보상 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=4].desc
   (powtórzenie elementu 203 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Przedmioty, sklep i profil gracza [5] — nazwa] 거울굴절철도 1호선 기념 배너 I
   źródło: UserBanner.json :: dataList[id=5].name
   limit: do 60 znaków
   EN: Refraction Railway Line 1 Basic Banner
   PL: Baner pamiątkowy: Kolej Refrakcyjna, linia 1 I
207. [Przedmioty, sklep i profil gracza [5] — opis] 거울굴절철도 1호선 13단계 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=5].desc
   limit: do 120 znaków
   EN: Obtained by clearing Station 13 of Refraction Railway Line 1.
   PL: Do zdobycia za ukończenie etapu 13 na linii 1 Kolei Refrakcyjnej
208. [Przedmioty, sklep i profil gracza [6] — nazwa] 거울굴절철도 1호선 기념 배너 II
   źródło: UserBanner.json :: dataList[id=6].name
   limit: do 60 znaków
   EN: Refraction Railway Line 1 Decorated Banner
   PL: Baner pamiątkowy: Kolej Refrakcyjna, linia 1 II
209. [Przedmioty, sklep i profil gracza [6] — opis] 거울굴절철도 1호선 13단계 클리어, 누적 턴 120 이하 시 획득
   źródło: UserBanner.json :: dataList[id=6].desc
   limit: do 120 znaków
   EN: Obtained by clearing Station 13 of Refraction Railway Line 1 under 120 Total Turns.
   PL: Do zdobycia za ukończenie etapu 13 na linii 1 w maks. 120 łącznych tur
210. [Przedmioty, sklep i profil gracza [7] — nazwa] 거울굴절철도 1호선 기념 배너 III
   źródło: UserBanner.json :: dataList[id=7].name
   limit: do 60 znaków
   EN: Refraction Railway Line 1 Embellished Banner
   PL: Baner pamiątkowy: Kolej Refrakcyjna, linia 1 III
211. [Przedmioty, sklep i profil gracza [7] — opis] 거울굴절철도 1호선 13단계 클리어, 누적 턴 120 이하 조건을 이벤트 2주차에 완료 시 획득
   źródło: UserBanner.json :: dataList[id=7].desc
   limit: do 160 znaków
   EN: Obtained by clearing Station 13 of Refraction Railway Line 1 under 120 Total Turns during the first two weeks of the event.
   PL: Do zdobycia za ukończenie etapu 13 na linii 1 w maks. 120 łącznych tur w 2. tygodniu wydarzenia
212. [Przedmioty, sklep i profil gracza [8] — nazwa] 헬스 치킨
   źródło: UserBanner.json :: dataList[id=8].name
   limit: do 40 znaków
   EN: Hell’s Chicken
   PL: Hell’s Chicken
213. [Przedmioty, sklep i profil gracza [8] — opis] 헬스 치킨 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=8].desc
   limit: do 120 znaków
   EN: Obtained from the Hell’s Chicken event.
   PL: Do zdobycia w wydarzeniu “Hell’s Chicken”
214. [Przedmioty, sklep i profil gracza [9] — nazwa] 어머니께...
   źródło: UserBanner.json :: dataList[id=9].name
   limit: do 40 znaków
   EN: To My Mother…
   PL: Do Matki…
215. [Przedmioty, sklep i profil gracza [9] — opis] 헬스 치킨 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=9].desc
   (powtórzenie elementu 213 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Przedmioty, sklep i profil gracza [10] — nazwa] 시즌 2 시작 기념 배너
   źródło: UserBanner.json :: dataList[id=10].name
   limit: do 40 znaków
   EN: Season 2 Celebratory Banner
   PL: Baner na otwarcie sezonu 2
217. [Przedmioty, sklep i profil gracza [10] — opis] 시즌 2 레미니센스 무료 보상 1레벨에 획득
   źródło: UserBanner.json :: dataList[id=10].desc
   limit: do 120 znaków
   EN: Obtained at Season 2 Free Pass Level 1
   PL: Do zdobycia na 1. poziomie darmowych nagród Sezonu 2: Reminiscence
218. [Przedmioty, sklep i profil gracza [11] — nazwa] 시즌 2 완료 기념 배너
   źródło: UserBanner.json :: dataList[id=11].name
   limit: do 40 znaków
   EN: Season 2 Completion Banner
   PL: Baner ukończenia sezonu 2
219. [Przedmioty, sklep i profil gracza [11] — opis] 시즌 2 레미니센스 림버스 패스 보상 60레벨에 획득
   źródło: UserBanner.json :: dataList[id=11].desc
   limit: do 120 znaków
   EN: Obtained at Season 2 Limbus Pass Level 60
   PL: Do zdobycia na 60. poziomie nagród Przepustki Limbus Sezonu 2: Reminiscence
220. [Przedmioty, sklep i profil gracza [12] — nazwa] 우.미.다 장식 배너
   źródło: UserBanner.json :: dataList[id=12].name
   limit: do 50 znaków
   EN: S.E.A Event Ornamental Banner
   PL: Baner ozdobny M.O.R.Z.E.
221. [Przedmioty, sklep i profil gracza [12] — opis] 우.미.다 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=12].desc
   limit: do 120 znaków
   EN: Obtained from the S.E.A event.
   PL: Do zdobycia w wydarzeniu “M.O.R.Z.E.”
222. [Przedmioty, sklep i profil gracza [13] — nazwa] 거울굴절철도 2호선 기념 배너 I
   źródło: UserBanner.json :: dataList[id=13].name
   limit: do 60 znaków
   EN: Refraction Railway Line 2 Basic Banner
   PL: Baner pamiątkowy: Kolej Refrakcyjna, linia 2 I
223. [Przedmioty, sklep i profil gracza [13] — opis] 순환 횟수 3 이상으로 2호선 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=13].desc
   limit: do 120 znaków
   EN: Obtained by clearing Line 2 with 3 or more Cycle Counts
   PL: Do zdobycia za ukończenie linii 2 z co najmniej 3 okrążeniami
224. [Przedmioty, sklep i profil gracza [14] — nazwa] 거울굴절철도 2호선 기념 배너 II
   źródło: UserBanner.json :: dataList[id=14].name
   limit: do 60 znaków
   EN: Refraction Railway Line 2 Decorated Banner
   PL: Baner pamiątkowy: Kolej Refrakcyjna, linia 2 II
225. [Przedmioty, sklep i profil gracza [14] — opis] 순환 횟수 5 이상으로 2호선 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=14].desc
   limit: do 120 znaków
   EN: Obtained by clearing Line 2 with 5 or more Cycle Counts
   PL: Do zdobycia za ukończenie linii 2 z co najmniej 5 okrążeniami
226. [Przedmioty, sklep i profil gracza [15] — nazwa] 거울굴절철도 2호선 기념 배너 III
   źródło: UserBanner.json :: dataList[id=15].name
   limit: do 60 znaków
   EN: Refraction Railway Line 2 Embellished Banner
   PL: Baner pamiątkowy: Kolej Refrakcyjna, linia 2 III
227. [Przedmioty, sklep i profil gracza [15] — opis] 순환 횟수 5 이상, 누적 턴 수 200턴 이하로 2호선 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=15].desc
   limit: do 120 znaków
   EN: Obtained by clearing Line 2 with 5 or more Cycle Counts and under 200 Total Turns
   PL: Do zdobycia za ukończenie linii 2 z co najmniej 5 okrążeniami w maks. 200 łącznych tur
228. [Przedmioty, sklep i profil gracza [16] — nazwa] 거울굴절철도 2호선 특별 기념 배너 I
   źródło: UserBanner.json :: dataList[id=16].name
   limit: do 70 znaków
   EN: Special Refraction Railway Line 2 Basic Banner
   PL: Specjalny baner pamiątkowy: Kolej Refrakcyjna, linia 2 I
229. [Przedmioty, sklep i profil gracza [16] — opis] 시즌 2 레미니센스 기간 내에 순환 횟수 3 이상으로 2호선 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=16].desc
   limit: do 120 znaków
   EN: Obtained by clearing Line 2 with 3 or more Cycle Counts before Season 2: Reminiscence ends
   PL: Do zdobycia za ukończenie linii 2 z co najmniej 3 okrążeniami przed końcem Sezonu 2: Reminiscence
230. [Przedmioty, sklep i profil gracza [17] — nazwa] 거울굴절철도 2호선 특별 기념 배너 II
   źródło: UserBanner.json :: dataList[id=17].name
   limit: do 70 znaków
   EN: Special Refraction Railway Line 2 Decorated Banner
   PL: Specjalny baner pamiątkowy: Kolej Refrakcyjna, linia 2 II
231. [Przedmioty, sklep i profil gracza [17] — opis] 시즌 2 레미니센스 기간 내에 순환 횟수 5 이상으로 2호선 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=17].desc
   limit: do 120 znaków
   EN: Obtained by clearing Line 2 with 5 or more Cycle Counts before Season 2: Reminiscence ends
   PL: Do zdobycia za ukończenie linii 2 z co najmniej 5 okrążeniami przed końcem Sezonu 2: Reminiscence
232. [Przedmioty, sklep i profil gracza [18] — nazwa] 거울굴절철도 2호선 특별 기념 배너 III
   źródło: UserBanner.json :: dataList[id=18].name
   limit: do 70 znaków
   EN: Special Refraction Railway Line 2 Embellished Banner
   PL: Specjalny baner pamiątkowy: Kolej Refrakcyjna, linia 2 III
233. [Przedmioty, sklep i profil gracza [18] — opis] 시즌 2 레미니센스 기간 내에 순환 횟수 5 이상, 누적 턴 수 200턴 이하로 2호선 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=18].desc
   limit: do 160 znaków
   EN: Obtained by clearing Line 2 with 5 or more Cycle Counts and 200 or less Total Turns before Season 2: Reminiscence ends
   PL: Do zdobycia za ukończenie linii 2 w okresie Sezonu 2: Reminiscence z co najmniej 5 okrążeniami w maks. 200 łącznych tur
234. [Przedmioty, sklep i profil gracza [19] — nazwa] 거울굴절철도 2호선 특별 기념 배너 IV
   źródło: UserBanner.json :: dataList[id=19].name
   limit: do 80 znaków
   EN: Special Refraction Railway Line 2 Distinguished Banner
   PL: Specjalny baner pamiątkowy: Kolej Refrakcyjna, linia 2 IV
235. [Przedmioty, sklep i profil gracza [19] — opis] 시즌 2 레미니센스 기간 내에 순환 횟수 5 이상, 누적 턴 수 150턴 이하로 2호선 클리어 시 획득 (단, 23/09/15 20:15 (KST) 이후에 새롭게 시작한 기록을 기준으로 함)
   źródło: UserBanner.json :: dataList[id=19].desc
   limit: do 220 znaków
   EN: Obtained by clearing Line 2 with 5 or more Cycles and under 150 Total Turns before the end of Season 2: Reminiscence (Must be a record made after 2023.09.15 20:15(KST))
   PL: Do zdobycia za ukończenie linii 2 w okresie Sezonu 2: Reminiscence z co najmniej 5 okrążeniami w maks. 150 łącznych tur (liczą się tylko próby rozpoczęte po 23/09/15 20:15 (KST))
236. [Przedmioty, sklep i profil gracza [20] — nazwa] 시즌 3 시작 기념 배너
   źródło: UserBanner.json :: dataList[id=20].name
   limit: do 40 znaków
   EN: Season 3 Celebratory Banner
   PL: Baner na otwarcie sezonu 3
237. [Przedmioty, sklep i profil gracza [20] — opis] 시즌 3 본 보야지 무료 보상 1레벨에 획득
   źródło: UserBanner.json :: dataList[id=20].desc
   limit: do 120 znaków
   EN: Obtained at Season 3 Free Pass Level 1
   PL: Do zdobycia na 1. poziomie darmowych nagród Sezonu 3: Bon Voyage
238. [Przedmioty, sklep i profil gracza [21] — nazwa] 시즌 3 완료 기념 배너
   źródło: UserBanner.json :: dataList[id=21].name
   limit: do 40 znaków
   EN: Season 3 Completion Banner
   PL: Baner ukończenia sezonu 3
239. [Przedmioty, sklep i profil gracza [21] — opis] 시즌 3 본 보야지 림버스 패스 보상 120레벨에 획득
   źródło: UserBanner.json :: dataList[id=21].desc
   limit: do 120 znaków
   EN: Obtained at Season 3 Limbus Pass Level 120
   PL: Do zdobycia na 120. poziomie nagród Przepustki Limbus Sezonu 3: Bon Voyage
240. [Przedmioty, sklep i profil gracza [22] — nazwa] 시즌 3 림버스 패키지 특별 배너
   źródło: UserBanner.json :: dataList[id=22].name
   limit: do 60 znaków
   EN: Season 3 Limbus Pass Package Special Banner
   PL: Specjalny baner pakietu Limbus sezonu 3
241. [Przedmioty, sklep i profil gracza [22] — opis] 시즌 3 본 보야지 림버스 패스 패키지 구매 시 획득
   źródło: UserBanner.json :: dataList[id=22].desc
   limit: do 120 znaków
   EN: Obtained from Season 3 Limbus Pass Package
   PL: Do zdobycia po zakupie pakietu Przepustki Limbus Sezonu 3: Bon Voyage
242. [Przedmioty, sklep i profil gracza [23] — nazwa] 20번구의 기적
   źródło: UserBanner.json :: dataList[id=23].name
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
243. [Przedmioty, sklep i profil gracza [23] — opis] 20번구의 기적 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=23].desc
   limit: do 120 znaków
   EN: Obtained from the Miracle in District 20 Event
   PL: Do zdobycia w wydarzeniu “Cud w Dystrykcie 20”
244. [Przedmioty, sklep i profil gracza [24] — nazwa] 20번구의 기적 - 특별 배너
   źródło: UserBanner.json :: dataList[id=24].name
   limit: do 60 znaków
   EN: Miracle in District 20 - Special Banner
   PL: Cud w Dystrykcie 20 - baner specjalny
245. [Przedmioty, sklep i profil gracza [24] — opis] 20번구의 기적 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=24].desc
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Przedmioty, sklep i profil gracza [25] — nazwa] 2024 - 녹빛 여명
   źródło: UserBanner.json :: dataList[id=25].name
   limit: do 40 znaków
   EN: 2024 - Dawn of Green
   PL: 2024 - Zielony Świt
247. [Przedmioty, sklep i profil gracza [25] — opis] 제2회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=25].desc
   limit: do 120 znaków
   EN: Obtained from the 2nd Walpurgis Night Event
   PL: Do zdobycia w wydarzeniu “Druga Noc Walpurgii”
248. [Przedmioty, sklep i profil gracza [26] — nazwa] 거울굴절철도 3호선 기념 배너 I
   źródło: UserBanner.json :: dataList[id=26].name
   limit: do 60 znaków
   EN: Refraction Railway Line 3 Basic Banner
   PL: Baner pamiątkowy: Kolej Refrakcyjna, linia 3 I
249. [Przedmioty, sklep i profil gracza [26] — opis] 거울굴절철도 3호선 종착역 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=26].desc
   limit: do 120 znaków
   EN: Obtained by clearing the Terminus of Refraction Railway Line 3
   PL: Za ukończenie stacji końcowej linii 3 Lustrzanej Kolei Refrakcyjnej
250. [Przedmioty, sklep i profil gracza [27] — nazwa] 거울굴절철도 3호선 특별 기념 배너 I
   źródło: UserBanner.json :: dataList[id=27].name
   limit: do 70 znaków
   EN: Special Refraction Railway Line 3 Basic Banner
   PL: Specjalny baner pamiątkowy: Kolej Refrakcyjna, linia 3 I
251. [Przedmioty, sklep i profil gracza [27] — opis] 시즌 3 본 보야지 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 3호선 종착역 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=27].desc
   limit: do 150 znaków
   EN: Obtained by clearing the Terminus of Line 3 with 100 Turns or less Total Turns before Season 3: Bon Voyage ends
   PL: Do zdobycia za ukończenie stacji końcowej linii 3 w maks. 100 łącznych tur w okresie Sezonu 3: Bon Voyage
252. [Przedmioty, sklep i profil gracza [28] — nazwa] 육참골단
   źródło: UserBanner.json :: dataList[id=28].name
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
253. [Przedmioty, sklep i profil gracza [28] — opis] 육참골단 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=28].desc
   limit: do 120 znaków
   EN: Obtained from the 'Yield My Flesh to Claim Their Bones' event
   PL: Do zdobycia w wydarzeniu “Poświęcić ciało, by zmiażdżyć kości”
254. [Przedmioty, sklep i profil gracza [29] — nazwa] 육참골단 - 특별 배너
   źródło: UserBanner.json :: dataList[id=29].name
   limit: do 70 znaków
   EN: Yield My Flesh to Claim Their Bones - Special Banner
   PL: Poświęcić ciało, by zmiażdżyć kości - baner specjalny
255. [Przedmioty, sklep i profil gracza [29] — opis] 육참골단 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=29].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Przedmioty, sklep i profil gracza [30] — nazwa] 림버스 컴퍼니 1주년 기념 배너
   źródło: UserBanner.json :: dataList[id=30].name
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Limbus Company\n1st Anniversary Banner
   PL: Baner na 1. rocznicę Limbus Company
257. [Przedmioty, sklep i profil gracza [30] — opis] 1주년 기념 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=30].desc
   limit: do 120 znaków
   EN: Obtained from the 1st Anniversary event
   PL: Do zdobycia w wydarzeniu “obchody 1. rocznicy”
258. [Przedmioty, sklep i profil gracza [31] — nazwa] 시즌 4 시작 기념 배너
   źródło: UserBanner.json :: dataList[id=31].name
   limit: do 40 znaków
   EN: Season 4 Celebratory Banner
   PL: Baner na otwarcie sezonu 4
259. [Przedmioty, sklep i profil gracza [31] — opis] 시즌 4 클리어 올 캐시 무료 보상 1레벨에 획득
   źródło: UserBanner.json :: dataList[id=31].desc
   limit: do 120 znaków
   EN: Obtained at Season 4 Free Pass Level 1
   PL: Do zdobycia na 1. poziomie darmowych nagród Sezonu 4: Clear All Cathy
260. [Przedmioty, sklep i profil gracza [32] — nazwa] 시즌 4 완료 기념 배너
   źródło: UserBanner.json :: dataList[id=32].name
   limit: do 40 znaków
   EN: Season 4 Completion Banner
   PL: Baner ukończenia sezonu 4
261. [Przedmioty, sklep i profil gracza [32] — opis] 시즌 4 클리어 올 캐시 림버스 패스 보상 120레벨에 획득
   źródło: UserBanner.json :: dataList[id=32].desc
   limit: do 120 znaków
   EN: Obtained at Season 4 Limbus Pass Level 120
   PL: Do zdobycia na 120. poziomie nagród Przepustki Limbus Sezonu 4: Clear All Cathy
262. [Przedmioty, sklep i profil gracza [33] — nazwa] 시즌 4 림버스 패키지 특별 배너
   źródło: UserBanner.json :: dataList[id=33].name
   limit: do 60 znaków
   EN: Season 4 Limbus Package Special Banner
   PL: Specjalny baner pakietu Limbus sezonu 4
263. [Przedmioty, sklep i profil gracza [33] — opis] 시즌 4 클리어 올 캐시 림버스 패스 패키지 구매 시 획득
   źródło: UserBanner.json :: dataList[id=33].desc
   limit: do 120 znaków
   EN: Obtained from Season 4 Limbus Pass Package
   PL: Do zdobycia po zakupie pakietu Przepustki Limbus Sezonu 4: Clear All Cathy
264. [Przedmioty, sklep i profil gracza [34] — nazwa] 시즌 4 림버스 패키지 특별 배너 II
   źródło: UserBanner.json :: dataList[id=34].name
   limit: do 60 znaków
   EN: Season 4 Limbus Package Special Banner II
   PL: Specjalny baner pakietu Limbus sezonu 4 II
265. [Przedmioty, sklep i profil gracza [34] — opis] 시즌 4 클리어 올 캐시 림버스 패스 패키지 구매 시 획득
   źródło: UserBanner.json :: dataList[id=34].desc
   (powtórzenie elementu 263 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Przedmioty, sklep i profil gracza [35] — nazwa] 라이브러리 오브 루이나
   źródło: UserBanner.json :: dataList[id=35].name
   limit: do 40 znaków
   EN: Library of Ruina
   PL: Library of Ruina
267. [Przedmioty, sklep i profil gracza [35] — opis] 라이브러리 오브 루이나 구매 특전 쿠폰 등록 시 획득
   źródło: UserBanner.json :: dataList[id=35].desc
   limit: do 120 znaków
   EN: Obtained from entering Library of Ruina special bonus coupon code
   PL: Do zdobycia po zrealizowaniu kuponu za zakup Library of Ruina
268. [Przedmioty, sklep i profil gracza [36] — nazwa] 새벽 사무소
   źródło: UserBanner.json :: dataList[id=36].name
   limit: do 40 znaków
   EN: Dawn Office
   PL: Biuro Jutrzenka
269. [Przedmioty, sklep i profil gracza [36] — opis] 제3회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=36].desc
   limit: do 120 znaków
   EN: Obtained from the 3rd Walpurgis Night Event
   PL: Do zdobycia w wydarzeniu “Trzecia Noc Walpurgii”
270. [Przedmioty, sklep i profil gracza [37] — nazwa] 시간살인시간
   źródło: UserBanner.json :: dataList[id=37].name
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
271. [Przedmioty, sklep i profil gracza [37] — opis] 시간살인시간 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=37].desc
   limit: do 120 znaków
   EN: Obtained from the Timekilling Time event
   PL: Do zdobycia w wydarzeniu “Czas zabijania czasu”
272. [Przedmioty, sklep i profil gracza [38] — nazwa] 시간살인시간 - 특별 배너
   źródło: UserBanner.json :: dataList[id=38].name
   limit: do 50 znaków
   EN: Timekilling Time - Special Banner
   PL: Czas zabijania czasu - baner specjalny
273. [Przedmioty, sklep i profil gracza [38] — opis] 시간살인시간 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=38].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
274. [Przedmioty, sklep i profil gracza [39] — nazwa] 거울굴절철도 4호선 기념 배너
   źródło: UserBanner.json :: dataList[id=39].name
   limit: do 50 znaków
   EN: Refraction Railway Line 4 Banner
   PL: Baner pamiątkowy: Kolej Refrakcyjna, linia 4
275. [Przedmioty, sklep i profil gracza [39] — opis] 거울굴절철도 4호선 제 4 구간 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=39].desc
   limit: do 120 znaków
   EN: Obtained by clearing Section #4 of Refraction Railway Line 4
   PL: Za ukończenie odcinka 4 linii 4 Lustrzanej Kolei Refrakcyjnej
276. [Przedmioty, sklep i profil gracza [40] — nazwa] 거울굴절철도 4호선 특별 기념 배너
   źródło: UserBanner.json :: dataList[id=40].name
   limit: do 60 znaków
   EN: Special Refraction Railway Line 4 Banner
   PL: Specjalny baner pamiątkowy: Kolej Refrakcyjna, linia 4
277. [Przedmioty, sklep i profil gracza [40] — opis] 시즌 4 클리어 올 캐시 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 4호선 제 4 구간 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=40].desc
   limit: do 150 znaków
   EN: Obtained by clearing Section #4 of Line 4 with 100 Turns or fewer Total Turns before Season 4: Clear All Cathy ends
   PL: Do zdobycia za ukończenie odcinka 4 linii 4 w maks. 100 łącznych tur w okresie Sezonu 4: Clear All Cathy
278. [Przedmioty, sklep i profil gracza [41] — nazwa] 워프특급 살인사건
   źródło: UserBanner.json :: dataList[id=41].name
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
279. [Przedmioty, sklep i profil gracza [41] — opis] 워프특급 살인사건 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=41].desc
   limit: do 120 znaków
   EN: Obtained from the Murder on the WARP Express event
   PL: Do zdobycia w wydarzeniu “Morderstwo w Warp Expressie”
280. [Przedmioty, sklep i profil gracza [42] — nazwa] 워프특급 살인사건 - 특별 배너
   źródło: UserBanner.json :: dataList[id=42].name
   limit: do 60 znaków
   EN: Murder on the WARP Express - Special Banner
   PL: Morderstwo w Warp Expressie - baner specjalny
281. [Przedmioty, sklep i profil gracza [42] — opis] 워프특급 살인사건 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=42].desc
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Przedmioty, sklep i profil gracza [43] — nazwa] 자색 정오
   źródło: UserBanner.json :: dataList[id=43].name
   limit: do 40 znaków
   EN: Noon of Violet
   PL: Fioletowe Południe
283. [Przedmioty, sklep i profil gracza [43] — opis] 제4회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=43].desc
   limit: do 120 znaków
   EN: Obtained from the 4th Walpurgis Night event
   PL: Do zdobycia w wydarzeniu “Czwarta Noc Walpurgii”
284. [Przedmioty, sklep i profil gracza [48] — nazwa] 마침표 사무소
   źródło: UserBanner.json :: dataList[id=48].name
   limit: do 40 znaków
   EN: Full-Stop Office
   PL: Biuro Kropka
285. [Przedmioty, sklep i profil gracza [48] — opis] 제5회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=48].desc
   limit: do 120 znaków
   EN: Obtained from the 5th Walpurgis Night event
   PL: Do zdobycia w wydarzeniu “Piąta Noc Walpurgii”
286. [Przedmioty, sklep i profil gracza [49] — nazwa] LCB 정기검진
   źródło: UserBanner.json :: dataList[id=49].name
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Przedmioty, sklep i profil gracza [49] — opis] LCB 정기검진 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=49].desc
   limit: do 120 znaków
   EN: Obtained from the LCB Regular Check-up event
   PL: Do zdobycia w wydarzeniu “Okresowe badania LCB”
288. [Przedmioty, sklep i profil gracza [50] — nazwa] LCB 정기검진 - 특별 배너
   źródło: UserBanner.json :: dataList[id=50].name
   limit: do 60 znaków
   EN: LCB Regular Check-up - Special Banner
   PL: Okresowe badania LCB - baner specjalny
289. [Przedmioty, sklep i profil gracza [50] — opis] LCB 정기검진 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=50].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Przedmioty, sklep i profil gracza [51] — nazwa] 거울굴절철도 5호선 기념 배너
   źródło: UserBanner.json :: dataList[id=51].name
   limit: do 50 znaków
   EN: Refraction Railway Line 5 Banner
   PL: Baner pamiątkowy: Kolej Refrakcyjna, linia 5
291. [Przedmioty, sklep i profil gracza [51] — opis] 거울굴절철도 5호선 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=51].desc
   limit: do 120 znaków
   EN: Obtained by clearing Refraction Railway Line 5
   PL: Za ukończenie linii 5 Lustrzanej Kolei Refrakcyjnej
292. [Przedmioty, sklep i profil gracza [52] — nazwa] 거울굴절철도 5호선 특별 기념 배너
   źródło: UserBanner.json :: dataList[id=52].name
   limit: do 60 znaków
   EN: Special Refraction Railway Line 5 Banner
   PL: Specjalny baner pamiątkowy: Kolej Refrakcyjna, linia 5
293. [Przedmioty, sklep i profil gracza [52] — opis] 시즌 5 오블리비언 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 5호선 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=52].desc
   limit: do 120 znaków
   EN: Obtained by clearing Line 5 with 100 or fewer Total Turns before Season 5: Oblivion ends.
   PL: Do zdobycia za ukończenie linii 5 w maks. 100 łącznych tur w okresie Sezonu 5: Oblivion
294. [Przedmioty, sklep i profil gracza [53] — nazwa] 림버스 컴퍼니 2주년 기념 배너
   źródło: UserBanner.json :: dataList[id=53].name
   limit: do 60 znaków
   EN: Limbus Company 2nd Anniversary Banner
   PL: Baner na 2. rocznicę Limbus Company
295. [Przedmioty, sklep i profil gracza [53] — opis] 2주년 기념 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=53].desc
   limit: do 120 znaków
   EN: Obtained from the 2nd Anniversary event
   PL: Do zdobycia w wydarzeniu “obchody 2. rocznicy”
296. [Przedmioty, sklep i profil gracza [54] — nazwa] 림버스 컴퍼니 2주년 기념 특별 배너
   źródło: UserBanner.json :: dataList[id=54].name
   limit: do 70 znaków
   EN: Limbus Company 2nd Anniversary Special Banner
   PL: Specjalny baner na 2. rocznicę Limbus Company
297. [Przedmioty, sklep i profil gracza [54] — opis] 2주년 기념 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=54].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [Przedmioty, sklep i profil gracza [55] — nazwa] 시즌 5 꿈결의 거울 기념 배너
   źródło: UserBanner.json :: dataList[id=55].name
   limit: do 80 znaków
   EN: Season 5: Mirror of the Dreaming Commemorative Banner
   PL: Baner pamiątkowy: Lustro Snów (sezon 5)
299. [Przedmioty, sklep i profil gracza [55] — opis] 꿈결의 거울 업적 보상으로 획득\n\n※ 「시즌 5 거울 던전 - 꿈결의 거울」을 5층 이상 클리어한 횟수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=55].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Obtained from the Mirror of the Dreaming Achievements Rewards\n\n※ This banner displays the number of times you've completed Floor 5 or higher in the 「Season 5 Mirror Dungeon - Mirror of the Dreaming」.
   PL: Do zdobycia jako nagroda za osiągnięcia: Lustro Snów\n\n※ Baner pokazuje liczbę ukończeń ‘Sezon 5: Loch Lustra - Lustro Snów’ na 5. piętrze lub wyżej.
300. [Przedmioty, sklep i profil gracza [56] — nazwa] 시즌 5 꿈결의 거울 기념 특별 배너
   źródło: UserBanner.json :: dataList[id=56].name
   limit: do 90 znaków
   EN: Season 5: Mirror of the Dreaming Special Commemorative Banner
   PL: Specjalny baner pamiątkowy: Lustro Snów (sezon 5)
301. [Przedmioty, sklep i profil gracza [56] — opis] 꿈결의 거울 업적 보상으로 획득\n\n※ 「시즌 5 거울 던전 - 꿈결의 거울」을 5층 이상 클리어한 횟수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=56].desc
   (powtórzenie elementu 299 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Przedmioty, sklep i profil gracza [57] — nazwa] 심야청소
   źródło: UserBanner.json :: dataList[id=57].name
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
303. [Przedmioty, sklep i profil gracza [57] — opis] 심야청소 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=57].desc
   limit: do 120 znaków
   EN: Obtained from the 'Nocturnal Sweeping' event
   PL: Do zdobycia w wydarzeniu “Nocne zamiatanie”
304. [Przedmioty, sklep i profil gracza [58] — nazwa] 심야청소 - 특별 배너
   źródło: UserBanner.json :: dataList[id=58].name
   limit: do 50 znaków
   EN: Nocturnal Sweeping - Special Banner
   PL: Nocne zamiatanie - baner specjalny
305. [Przedmioty, sklep i profil gracza [58] — opis] 심야청소 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=58].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Przedmioty, sklep i profil gracza [59] — nazwa] 시즌 5 꿈결의 거울 업적 특별 배너
   źródło: UserBanner.json :: dataList[id=59].name
   limit: do 80 znaków
   EN: Season 5: Mirror of the Dreaming Special Achievement Banner
   PL: Specjalny baner osiągnięć: Lustro Snów (sezon 5)
307. [Przedmioty, sklep i profil gracza [59] — opis] 꿈결의 거울 모든 업적 달성 보상으로 획득\n\n해당 아이템 수령 시 시즌 5 꿈결의 거울 기념 배너, 기념 특별 배너 아이템이 업적 특별 배너의 디자인으로 변경됩니다.\n\n※ 「시즌 5 거울 던전 - 꿈결의 거울」을 5층 이상 클리어한 횟수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=59].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Obtained from the Mirror of the Dreaming by completing all Achievements\n\nObtaining this item will update the designs of the following with the Special Achievement Banner look: Season 5: Mirror of the Dreaming Commemorative Banner & Special Commemorative Banner\n\n※ This banner displays the number of times you've completed Floor 5 or higher in the 「Season 5 Mirror Dungeon - Mirror of the Dreaming」.
   PL: Nagroda za zdobycie wszystkich osiągnięć: Lustro Snów\n\nPo odebraniu tego przedmiotu baner pamiątkowy i specjalny baner pamiątkowy sezonu 5: Lustro Snów zmienią wzór na wzór specjalnego banera osiągnięć.\n\n※ Baner pokazuje liczbę ukończeń ‘Sezon 5: Loch Lustra - Lustro Snów’ na 5. piętrze lub wyżej.
308. [Przedmioty, sklep i profil gracza [66] — nazwa] 시즌 6 영생의 거울 기념 배너
   źródło: UserBanner.json :: dataList[id=66].name
   limit: do 70 znaków
   EN: Season 6: Mirror of Immortality Commemorative Banner
   PL: Baner pamiątkowy sezonu 6: Lustro Nieśmiertelności
309. [Przedmioty, sklep i profil gracza [66] — opis] 영생의 거울 업적 보상으로 획득\n\n※ 「시즌 6 거울 던전 - 영생의 거울」을 5층 이상 클리어한 횟수와 도달한 최대 층수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=66].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Obtained from the Mirror of Immortality Achievements Rewards\n\n※ This banner displays the number of times you've completed Floor 5 or higher in the 「Season 6 Mirror Dungeon - Mirror of Immortality」, and the highest Floor you've reached.
   PL: Do zdobycia jako nagroda za osiągnięcia: Lustro Nieśmiertelności\n\n※ Baner pokazuje liczbę ukończeń ‘Sezon 6: Loch Lustra - Lustro Nieśmiertelności’ na 5. piętrze lub wyżej oraz najwyższe osiągnięte piętro.
310. [Przedmioty, sklep i profil gracza [67] — nazwa] 시즌 6 영생의 거울 기념 특별 배너
   źródło: UserBanner.json :: dataList[id=67].name
   limit: do 80 znaków
   EN: Season 6: Mirror of Immortality Special Commemorative Banner
   PL: Specjalny baner pamiątkowy sezonu 6: Lustro Nieśmiertelności
311. [Przedmioty, sklep i profil gracza [67] — opis] 영생의 거울 업적 보상으로 획득\n\n※ 「시즌 6 거울 던전 - 영생의 거울」을 5층 이상 클리어한 횟수와 도달한 최대 층수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=67].desc
   (powtórzenie elementu 309 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Przedmioty, sklep i profil gracza [68] — nazwa] 시즌 6 영생의 거울 업적 특별 배너
   źródło: UserBanner.json :: dataList[id=68].name
   limit: do 80 znaków
   EN: Season 6: Mirror of Immortality Special Achievement Banner
   PL: Specjalny baner osiągnięć sezonu 6: Lustro Nieśmiertelności
313. [Przedmioty, sklep i profil gracza [68] — opis] 영생의 거울 모든 업적 달성 보상으로 획득\n\n해당 아이템 수령 시 시즌 6 영생의 거울 기념 배너, 기념 특별 배너 아이템이 업적 특별 배너의 디자인으로 변경됩니다.\n\n※ 「시즌 6 거울 던전 - 영생의 거울」을 5층 이상 클리어한 횟수와 도달한 최대 층수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=68].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Obtained from the Mirror of Immortality by completing all Achievements\n\nObtaining this item will update the designs of the following with the Special Achievement Banner look: Season 6: Mirror Immortality Commemorative Banner & Special Commemorative Banner\n\n※ This banner displays the number of times you've completed Floor 5 or higher in the 「Season 6 Mirror Dungeon - Mirror Immortality」.
   PL: Nagroda za zdobycie wszystkich osiągnięć: Lustro Nieśmiertelności\n\nPo odebraniu tego przedmiotu baner pamiątkowy i specjalny baner pamiątkowy sezonu 6: Lustro Nieśmiertelności zmienią wzór na wzór specjalnego banera osiągnięć.\n\n※ Baner pokazuje liczbę ukończeń ‘Sezon 6: Loch Lustra - Lustro Nieśmiertelności’ na 5. piętrze lub wyżej oraz najwyższe osiągnięte piętro.
314. [Przedmioty, sklep i profil gracza [44] — nazwa] 시즌 5 시작 기념 배너
   źródło: UserBanner.json :: dataList[id=44].name
   limit: do 40 znaków
   EN: Season 5 Celebratory Banner
   PL: Baner na otwarcie sezonu 5
315. [Przedmioty, sklep i profil gracza [44] — opis] 시즌 5 오블리비언 무료 보상 1레벨에 획득
   źródło: UserBanner.json :: dataList[id=44].desc
   limit: do 120 znaków
   EN: Obtained at Season 5 Free Pass Level 1
   PL: Do zdobycia na 1. poziomie darmowych nagród Sezonu 5: Oblivion
316. [Przedmioty, sklep i profil gracza [45] — nazwa] 시즌 5 완료 기념 배너
   źródło: UserBanner.json :: dataList[id=45].name
   limit: do 40 znaków
   EN: Season 5 Completion Banner
   PL: Baner ukończenia sezonu 5
317. [Przedmioty, sklep i profil gracza [45] — opis] 시즌 5 오블리비언 림버스 패스 보상 120레벨에 획득
   źródło: UserBanner.json :: dataList[id=45].desc
   limit: do 120 znaków
   EN: Obtained at Season 5 Limbus Pass Level 120
   PL: Do zdobycia na 120. poziomie nagród Przepustki Limbus Sezonu 5: Oblivion
318. [Przedmioty, sklep i profil gracza [46] — nazwa] 시즌 5 림버스 패키지 특별 배너
   źródło: UserBanner.json :: dataList[id=46].name
   limit: do 60 znaków
   EN: Season 5 Limbus Package Special Banner
   PL: Specjalny baner pakietu Limbus sezonu 5
319. [Przedmioty, sklep i profil gracza [46] — opis] 시즌 5 오블리비언 림버스 패스 패키지 구매 시 획득
   źródło: UserBanner.json :: dataList[id=46].desc
   limit: do 120 znaków
   EN: Obtained from Season 5 Limbus Pass Package
   PL: Do zdobycia po zakupie pakietu Przepustki Limbus Sezonu 5: Oblivion
320. [Przedmioty, sklep i profil gracza [47] — nazwa] 시즌 5 림버스 패키지 특별 배너 II
   źródło: UserBanner.json :: dataList[id=47].name
   limit: do 60 znaków
   EN: Season 5 Limbus Package Special Banner II
   PL: Specjalny baner pakietu Limbus sezonu 5 II
321. [Przedmioty, sklep i profil gracza [47] — opis] 시즌 5 오블리비언 림버스 패스 패키지 구매 시 획득
   źródło: UserBanner.json :: dataList[id=47].desc
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Przedmioty, sklep i profil gracza [60] — nazwa] 시즌 6 시작 기념 배너
   źródło: UserBanner.json :: dataList[id=60].name
   limit: do 40 znaków
   EN: Season 6 Celebratory Banner
   PL: Baner na otwarcie sezonu 6
323. [Przedmioty, sklep i profil gracza [60] — opis] 시즌 6 장화인 무료 보상 1레벨에 획득
   źródło: UserBanner.json :: dataList[id=60].desc
   limit: do 120 znaków
   EN: Obtained at Season 6 Free Pass Level 1
   PL: Do zdobycia na 1. poziomie darmowych nagród Sezonu 6: Zang Hua Yin
324. [Przedmioty, sklep i profil gracza [61] — nazwa] 시즌 6 완료 기념 배너
   źródło: UserBanner.json :: dataList[id=61].name
   limit: do 40 znaków
   EN: Season 6 Completion Banner
   PL: Baner ukończenia sezonu 6
325. [Przedmioty, sklep i profil gracza [61] — opis] 시즌 6 장화인 림버스 패스 보상 120레벨에 획득
   źródło: UserBanner.json :: dataList[id=61].desc
   limit: do 120 znaków
   EN: Obtained at Season 6 Limbus Pass Level 120
   PL: Do zdobycia na 120. poziomie nagród Przepustki Limbus Sezonu 6: Zang Hua Yin
326. [Przedmioty, sklep i profil gracza [62] — nazwa] 시즌 6 림버스 패키지 특별 배너
   źródło: UserBanner.json :: dataList[id=62].name
   limit: do 60 znaków
   EN: Season 6 Limbus Package Special Banner
   PL: Specjalny baner pakietu Limbus sezonu 6
327. [Przedmioty, sklep i profil gracza [62] — opis] 시즌 6 장화인 림버스 패스 패키지 구매 시 획득
   źródło: UserBanner.json :: dataList[id=62].desc
   limit: do 120 znaków
   EN: Obtained from Season 6 Limbus Pass Package
   PL: Do zdobycia po zakupie pakietu Przepustki Limbus Sezonu 6: Zang Hua Yin
328. [Przedmioty, sklep i profil gracza [63] — nazwa] 마법소녀
   źródło: UserBanner.json :: dataList[id=63].name
   limit: do 40 znaków
   EN: Magical Girl
   PL: Magiczna Dziewczyna
329. [Przedmioty, sklep i profil gracza [63] — opis] 제6회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=63].desc
   limit: do 120 znaków
   EN: Obtained from the 6th Walpurgis Night event
   PL: Do zdobycia w wydarzeniu “Szósta Noc Walpurgii”
330. [Przedmioty, sklep i profil gracza [64] — nazwa] 절차탁춘
   źródło: UserBanner.json :: dataList[id=64].name
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
331. [Przedmioty, sklep i profil gracza [64] — opis] 절차탁춘 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=64].desc
   limit: do 120 znaków
   EN: Obtained from the 'Spring Cultivation' event
   PL: Do zdobycia w wydarzeniu “Wiosenne szlify”
332. [Przedmioty, sklep i profil gracza [65] — nazwa] 절차탁춘 - 특별 배너
   źródło: UserBanner.json :: dataList[id=65].name
   limit: do 50 znaków
   EN: Spring Cultivation - Special Banner
   PL: Wiosenne szlify - baner specjalny
333. [Przedmioty, sklep i profil gracza [65] — opis] 절차탁춘 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=65].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
334. [Przedmioty, sklep i profil gracza [69] — nazwa] 선의의 순례
   źródło: UserBanner.json :: dataList[id=69].name
   limit: do 40 znaków
   EN: Pilgrimage of Compassion
   PL: Pielgrzymka dobrej woli
335. [Przedmioty, sklep i profil gracza [69] — opis] 선의의 순례 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=69].desc
   limit: do 120 znaków
   EN: Obtained from the Pilgrimage of Compassion event
   PL: Do zdobycia w wydarzeniu “Pielgrzymka dobrej woli”
336. [Przedmioty, sklep i profil gracza [70] — nazwa] 선의의 순례 - 특별 배너
   źródło: UserBanner.json :: dataList[id=70].name
   limit: do 60 znaków
   EN: Pilgrimage of Compassion - Special Banner
   PL: Pielgrzymka dobrej woli - baner specjalny
337. [Przedmioty, sklep i profil gracza [70] — opis] 선의의 순례 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=70].desc
   (powtórzenie elementu 335 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
338. [Przedmioty, sklep i profil gracza [71] — nazwa] 어느 도서관의 일반적인 초대
   źródło: UserBanner.json :: dataList[id=71].name
   limit: do 60 znaków
   EN: A Certain Library's General Invitation
   PL: Zwyczajne zaproszenie do pewnej biblioteki
339. [Przedmioty, sklep i profil gracza [71] — opis] 제7회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=71].desc
   limit: do 120 znaków
   EN: Obtained from the 7th Walpurgis Night event
   PL: Do zdobycia w wydarzeniu “Siódma Noc Walpurgii”
340. [Przedmioty, sklep i profil gracza [72] — nazwa] 거울굴절철도 1호선 BokGak 특별 기념 배너
   źródło: UserBanner.json :: dataList[id=72].name
   limit: do 70 znaków
   EN: Special Refraction Railway Line 1 BokGak Banner
   PL: Specjalny baner pamiątkowy: Kolej Refrakcyjna, linia 1 BokGak
341. [Przedmioty, sklep i profil gracza [72] — opis] 누적 턴 수 120턴 이하로 거울굴절철도 1호선 BokGak 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=72].desc
   limit: do 120 znaków
   EN: Obtained by clearing Refraction Railway Line 1 BokGak under 120 total turns
   PL: Do zdobycia za ukończenie linii 1 BokGak w maks. 120 łącznych tur
342. [Przedmioty, sklep i profil gracza [73] — nazwa] 시즌 7 시작 기념 배너
   źródło: UserBanner.json :: dataList[id=73].name
   limit: do 40 znaków
   EN: Season 7 Celebratory Banner
   PL: Baner na otwarcie sezonu 7
343. [Przedmioty, sklep i profil gracza [73] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 무료 보상 1레벨에 획득
   źródło: UserBanner.json :: dataList[id=73].desc
   limit: do 120 znaków
   EN: Obtained at Season 7 Free Pass Level 1
   PL: Do zdobycia na 1. poziomie darmowych nagród Sezonu 7: Kumo no Ito · Aka no Ito
344. [Przedmioty, sklep i profil gracza [74] — nazwa] 시즌 7 완료 기념 배너
   źródło: UserBanner.json :: dataList[id=74].name
   limit: do 40 znaków
   EN: Season 7 Completion Banner
   PL: Baner ukończenia sezonu 7
345. [Przedmioty, sklep i profil gracza [74] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 림버스 패스 보상 120레벨에 획득
   źródło: UserBanner.json :: dataList[id=74].desc
   limit: do 120 znaków
   EN: Obtained at Season 7 Limbus Pass Level 120
   PL: Do zdobycia na 120. poziomie nagród Przepustki Limbus Sezonu 7: Kumo no Ito · Aka no Ito
346. [Przedmioty, sklep i profil gracza [75] — nazwa] 시즌 7 림버스 패키지 특별 배너
   źródło: UserBanner.json :: dataList[id=75].name
   limit: do 60 znaków
   EN: Season 7 Limbus Package Special Banner
   PL: Specjalny baner pakietu Limbus sezonu 7
347. [Przedmioty, sklep i profil gracza [75] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 림버스 패스 패키지 구매 시 획득
   źródło: UserBanner.json :: dataList[id=75].desc
   limit: do 120 znaków
   EN: Obtained from Season 7 Limbus Pass Package
   PL: Do zdobycia po zakupie pakietu Przepustki Limbus Sezonu 7: Kumo no Ito · Aka no Ito
348. [Przedmioty, sklep i profil gracza [76] — nazwa] 림버스 컴퍼니 3주년 기념 배너
   źródło: UserBanner.json :: dataList[id=76].name
   limit: do 60 znaków
   EN: Limbus Company 3rd Anniversary Banner
   PL: Baner na 3. rocznicę Limbus Company
349. [Przedmioty, sklep i profil gracza [76] — opis] 3주년 기념 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=76].desc
   limit: do 120 znaków
   EN: Obtained from the 3rd Anniversary event
   PL: Do zdobycia w wydarzeniu “obchody 3. rocznicy”
350. [Przedmioty, sklep i profil gracza [77] — nazwa] 림버스 컴퍼니 3주년 기념 특별 배너
   źródło: UserBanner.json :: dataList[id=77].name
   limit: do 70 znaków
   EN: Limbus Company 3rd Anniversary Special Banner
   PL: Specjalny baner na 3. rocznicę Limbus Company
351. [Przedmioty, sklep i profil gracza [77] — opis] 3주년 기념 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=77].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [Przedmioty, sklep i profil gracza [78] — nazwa] 호박색 어스름
   źródło: UserBanner.json :: dataList[id=78].name
   limit: do 40 znaków
   EN: The Dusk of Amber
   PL: Bursztynowy Zmierzch
353. [Przedmioty, sklep i profil gracza [78] — opis] 제8회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=78].desc
   limit: do 120 znaków
   EN: Obtained from the 8th Walpurgis Night event
   PL: Do zdobycia w wydarzeniu “Ósma Noc Walpurgii”
354. [Przedmioty, sklep i profil gracza [79] — nazwa] 시즌 7 이름과 거미의 거울 기념 배너
   źródło: UserBanner.json :: dataList[id=79].name
   limit: do 80 znaków
   EN: Season 7: Mirror of Names and Spiders Commemorative Banner
   PL: Baner pamiątkowy sezonu 7: Lustro Imion i Pająków
355. [Przedmioty, sklep i profil gracza [79] — opis] 이름과 거미의 거울 업적 보상으로 획득\n\n※ 「시즌 7 거울 던전 - 이름과 거미의 거울」을 5층 이상 클리어한 횟수와 도달한 최대 층수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=79].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Obtained from the Mirror of Names and Spiders Achievements Rewards\n\n※ This banner displays the number of times you've completed Floor 5 or higher in the 「Season 7 Mirror Dungeon - Mirror of Names and Spiders」, and the highest Floor you've reached.
   PL: Do zdobycia jako nagroda za osiągnięcia: Lustro Imion i Pająków\n\n※ Baner pokazuje liczbę ukończeń ‘Sezon 7: Loch Lustra - Lustro Imion i Pająków’ na 5. piętrze lub wyżej oraz najwyższe osiągnięte piętro.
356. [Przedmioty, sklep i profil gracza [80] — nazwa] 시즌 7 이름과 거미의 거울 기념 특별 배너
   źródło: UserBanner.json :: dataList[id=80].name
   limit: do 90 znaków
   EN: Season 7: Mirror of Names and Spiders Special Commemorative Banner
   PL: Specjalny baner pamiątkowy sezonu 7: Lustro Imion i Pająków
357. [Przedmioty, sklep i profil gracza [80] — opis] 이름과 거미의 거울 업적 보상으로 획득\n\n※ 「시즌 7 거울 던전 - 이름과 거미의 거울」을 5층 이상 클리어한 횟수와 도달한 최대 층수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=80].desc
   (powtórzenie elementu 355 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Przedmioty, sklep i profil gracza [81] — nazwa] 시즌 7 이름과 거미의 거울 업적 특별 배너
   źródło: UserBanner.json :: dataList[id=81].name
   limit: do 90 znaków
   EN: Season 7: Mirror of Names and Spiders Special Achievement Banner
   PL: Specjalny baner osiągnięć sezonu 7: Lustro Imion i Pająków
359. [Przedmioty, sklep i profil gracza [81] — opis] 이름과 거미의 거울 모든 업적 달성 보상으로 획득\n\n해당 아이템 수령 시 시즌 7 이름과 거미의 거울 기념 배너, 기념 특별 배너 아이템이 업적 특별 배너의 디자인으로 변경됩니다.\n\n※ 「시즌 7 거울 던전 - 이름과 거미의 거울」을 5층 이상 클리어한 횟수와 도달한 최대 층수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=81].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Obtained from the Mirror of Names and Spiders by completing all Achievements\n\nObtaining this item will update the designs of the following with the Special Achievement Banner look: Season 7: Mirror of Names and Spiders Commemorative Banner & Special Commemorative Banner\n\n※ This banner displays the number of times you've completed Floor 5 or higher in the 「Season 7 Mirror Dungeon - Mirror of Names and Spiders」.
   PL: Nagroda za zdobycie wszystkich osiągnięć: Lustro Imion i Pająków\n\nPo odebraniu tego przedmiotu baner pamiątkowy i specjalny baner pamiątkowy sezonu 7: Lustro Imion i Pająków zmienią wzór na wzór specjalnego banera osiągnięć.\n\n※ Baner pokazuje liczbę ukończeń ‘Sezon 7: Loch Lustra - Lustro Imion i Pająków’ na 5. piętrze lub wyżej oraz najwyższe osiągnięte piętro.
360. [Przedmioty, sklep i profil gracza [82] — nazwa] 타래 엮기
   źródło: UserBanner.json :: dataList[id=82].name
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
361. [Przedmioty, sklep i profil gracza [82] — opis] 타래 엮기 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=82].desc
   limit: do 120 znaków
   EN: Obtained from the Twining Threads event
   PL: Do zdobycia w wydarzeniu “Splatanie nici”
362. [Przedmioty, sklep i profil gracza [83] — nazwa] 타래 엮기 - 특별 배너
   źródło: UserBanner.json :: dataList[id=83].name
   limit: do 50 znaków
   EN: Twining Threads - Special Banner
   PL: Splatanie nici - baner specjalny
363. [Przedmioty, sklep i profil gracza [83] — opis] 타래 엮기 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=83].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Przedmioty, sklep i profil gracza [84] — nazwa] 거울굴절철도 6호선 기념 배너
   źródło: UserBanner.json :: dataList[id=84].name
   limit: do 50 znaków
   EN: Refraction Railway Line 6 Banner
   PL: Baner pamiątkowy: Kolej Refrakcyjna, linia 6
365. [Przedmioty, sklep i profil gracza [84] — opis] 거울굴절철도 6호선 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=84].desc
   limit: do 120 znaków
   EN: Obtained by clearing Refraction Railway Line 6
   PL: Za ukończenie linii 6 Lustrzanej Kolei Refrakcyjnej
366. [Przedmioty, sklep i profil gracza [85] — nazwa] 거울굴절철도 6호선 특별 기념 배너
   źródło: UserBanner.json :: dataList[id=85].name
   limit: do 60 znaków
   EN: Special Refraction Railway Line 6 Banner
   PL: Specjalny baner pamiątkowy: Kolej Refrakcyjna, linia 6
367. [Przedmioty, sklep i profil gracza [85] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 기간 내에 누적 턴 수 111턴 이하로 거울굴절철도 6호선 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=85].desc
   limit: do 140 znaków
   EN: Obtained by clearing Line 6 with 111 or fewer Total Turns before Season 7: Kumo no Ito · otI on akA ends.
   PL: Do zdobycia za ukończenie linii 6 w maks. 111 łącznych tur w okresie Sezonu 7: Kumo no Ito · Aka no Ito
368. [Przedmioty, sklep i profil gracza [86] — nazwa] 경험기억
   źródło: UserBanner.json :: dataList[id=86].name
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Przedmioty, sklep i profil gracza [86] — opis] 경험기억 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=86].desc
   limit: do 120 znaków
   EN: Obtained from the Mnestic Experience event
   PL: Do zdobycia w wydarzeniu “Pamięć doświadczeń”
370. [Przedmioty, sklep i profil gracza [87] — nazwa] 경험기억 - 특별 배너
   źródło: UserBanner.json :: dataList[id=87].name
   limit: do 50 znaków
   EN: Mnestic Experience - Special Banner
   PL: Pamięć doświadczeń - baner specjalny
371. [Przedmioty, sklep i profil gracza [87] — opis] 경험기억 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=87].desc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Przedmioty, sklep i profil gracza [88] — nazwa] 새벽녘의 해결사
   źródło: UserBanner.json :: dataList[id=88].name
   limit: do 40 znaków
   EN: The Fixer at Dawnbreak
   PL: Fikser o brzasku
373. [Przedmioty, sklep i profil gracza [88] — opis] 제9회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=88].desc
   limit: do 120 znaków
   EN: Obtained from the 9th Walpurgis Night event
   PL: Do zdobycia w wydarzeniu “Dziewiąta Noc Walpurgii”
374. [Przedmioty, sklep i profil gracza [89] — nazwa] 거울굴절철도 2호선 BokGak 특별 기념 배너
   źródło: UserBanner.json :: dataList[id=89].name
   limit: do 70 znaków
   EN: Special Refraction Railway Line 2 BokGak Banner
   PL: Specjalny baner pamiątkowy: Kolej Refrakcyjna, linia 2 BokGak
375. [Przedmioty, sklep i profil gracza [89] — opis] 순환 횟수 5 이상, 누적 턴 수 150턴 이하로 거울굴절철도 2호선 BokGak 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=89].desc
   limit: do 140 znaków
   EN: Obtained by clearing Refraction Railway Line 2 BokGak with 5 or more Cycles and 150 or fewer Total Turns
   PL: Ukończ linię 2 BokGak: co najmniej 5 okrążeń, maks. 150 łącznych tur
376. [Przedmioty, sklep i profil gracza [90] — nazwa] 시즌 8 시작 기념 배너
   źródło: UserBanner.json :: dataList[id=90].name
   limit: do 40 znaków
   EN: Season 8 Celebratory Banner
   PL: Baner na otwarcie sezonu 8
377. [Przedmioty, sklep i profil gracza [90] — opis] 시즌 8 푼크툼 무료 보상 1레벨에 획득
   źródło: UserBanner.json :: dataList[id=90].desc
   limit: do 120 znaków
   EN: Obtained at Season 8 Free Pass Level 1
   PL: Do zdobycia na 1. poziomie darmowych nagród Sezonu 8: Punctum
378. [Przedmioty, sklep i profil gracza [91] — nazwa] 시즌 8 완료 기념 배너
   źródło: UserBanner.json :: dataList[id=91].name
   limit: do 40 znaków
   EN: Season 8 Completion Banner
   PL: Baner ukończenia sezonu 8
379. [Przedmioty, sklep i profil gracza [91] — opis] 시즌 8 푼크툼 림버스 패스 보상 120레벨에 획득
   źródło: UserBanner.json :: dataList[id=91].desc
   limit: do 120 znaków
   EN: Obtained at Season 8 Limbus Pass Level 120
   PL: Do zdobycia na 120. poziomie nagród Przepustki Limbus Sezonu 8: Punctum
380. [Przedmioty, sklep i profil gracza [92] — nazwa] 시즌 8 림버스 패키지 특별 배너
   źródło: UserBanner.json :: dataList[id=92].name
   limit: do 60 znaków
   EN: Season 8 Limbus Package Special Banner
   PL: Specjalny baner pakietu Limbus sezonu 8
381. [Przedmioty, sklep i profil gracza [92] — opis] 시즌 8 푼크툼 림버스 패스 패키지 구매 시 획득
   źródło: UserBanner.json :: dataList[id=92].desc
   limit: do 120 znaków
   EN: Obtained from Season 8 Limbus Pass Package
   PL: Do zdobycia po zakupie pakietu Przepustki Limbus Sezonu 8: Punctum
382. [Przedmioty, sklep i profil gracza [93] — nazwa] 삽시호
   źródło: UserBanner.json :: dataList[id=93].name
   limit: do 40 znaków
   EN: Chachihu
   PL: Chachihu
383. [Przedmioty, sklep i profil gracza [93] — opis] 사영전투][투전영사 - 삽시호 Normal 난이도 24턴 이하로 클리어 시 획득
   źródło: UserBanner.json :: dataList[id=93].desc
   limit: do 130 znaków
   EN: Obtained by clearing Reflectrial][lairtcelfeR - Chachihu on Normal Difficulty with 24 or fewer Turns
   PL: Ukończ Bój odbić][ićbdo jóB - Chachihu (Normal) w maks. 24 turach
384. [Przedmioty, sklep i profil gracza [94] — nazwa] 시즌 8 시지프의 거울 기념 배너
   źródło: UserBanner.json :: dataList[id=94].name
   limit: do 70 znaków
   EN: Season 8: Mirror of Sisyphe Commemorative Banner
   PL: Baner pamiątkowy sezonu 8: Lustro Sisyphe
385. [Przedmioty, sklep i profil gracza [94] — opis] 시지프의 거울 업적 보상으로 획득\n\n※ 「시즌 8 거울 던전 - 시지프의 거울」을 5층 이상 클리어한 횟수와 도달한 최대 층수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=94].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Obtained from the Mirror of Sisyphe Achievements Rewards\n\n※ This banner displays the number of times you've completed Floor 5 or higher in the 「Season 8 Mirror Dungeon - Mirror of Sisyphe」, and the highest Floor you've reached.
   PL: Do zdobycia jako nagroda za osiągnięcia: Lustro Sisyphe\n\n※ Baner pokazuje liczbę ukończeń ‘Sezon 8: Loch Lustra - Lustro Sisyphe’ na 5. piętrze lub wyżej oraz najwyższe osiągnięte piętro.
386. [Przedmioty, sklep i profil gracza [95] — nazwa] 시즌 8 시지프의 거울 기념 특별 배너
   źródło: UserBanner.json :: dataList[id=95].name
   limit: do 80 znaków
   EN: Season 8: Mirror of Sisyphe Special Commemorative Banner
   PL: Specjalny baner pamiątkowy sezonu 8: Lustro Sisyphe
387. [Przedmioty, sklep i profil gracza [95] — opis] 시지프의 거울 업적 보상으로 획득\n\n※ 「시즌 8 거울 던전 - 시지프의 거울」을 5층 이상 클리어한 횟수와 도달한 최대 층수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=95].desc
   (powtórzenie elementu 385 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Przedmioty, sklep i profil gracza [96] — nazwa] 시즌 8 시지프의 거울 업적 특별 배너
   źródło: UserBanner.json :: dataList[id=96].name
   limit: do 80 znaków
   EN: Season 8: Mirror of Sisyphe Special Achievement Banner
   PL: Specjalny baner osiągnięć sezonu 8: Lustro Sisyphe
389. [Przedmioty, sklep i profil gracza [96] — opis] 시지프의 거울 모든 업적 달성 보상으로 획득\n\n해당 아이템 수령 시 시즌 8 시지프의 거울 기념 배너, 기념 특별 배너 아이템이 업적 특별 배너의 디자인으로 변경됩니다.\n\n※ 「시즌 8 거울 던전 - 시지프의 거울」을 5층 이상 클리어한 횟수와 도달한 최대 층수가 배너에 표시됩니다.
   źródło: UserBanner.json :: dataList[id=96].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Obtained from the Mirror of Sisyphe by completing all Achievements\n\nObtaining this item will update the designs of the following with the Special Achievement Banner look: Season 8: Mirror of Sisyphe Commemorative Banner & Special Commemorative Banner\n\n※ This banner displays the number of times you've completed Floor 5 or higher in the 「Season 8 Mirror Dungeon - Mirror of Sisyphe」.
   PL: Nagroda za zdobycie wszystkich osiągnięć: Lustro Sisyphe\n\nPo odebraniu tego przedmiotu baner pamiątkowy i specjalny baner pamiątkowy sezonu 8: Lustro Sisyphe zmienią wzór na wzór specjalnego banera osiągnięć.\n\n※ Baner pokazuje liczbę ukończeń ‘Sezon 8: Loch Lustra - Lustro Sisyphe’ na 5. piętrze lub wyżej oraz najwyższe osiągnięte piętro.
390. [Przedmioty, sklep i profil gracza [97] — nazwa] 쐐기 사무소
   źródło: UserBanner.json :: dataList[id=97].name
   limit: do 40 znaków
   EN: Wedge Office
   PL: Biuro Klin
391. [Przedmioty, sklep i profil gracza [97] — opis] 제10회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserBanner.json :: dataList[id=97].desc
   limit: do 120 znaków
   EN: Obtained from the 10th Walpurgis Night event
   PL: Do zdobycia w wydarzeniu “Dziesiąta Noc Walpurgii”

## Przedmioty, sklep i profil gracza: UserInfo_Friends
- plik gry: `UserInfo_Friends.json`

392. [Przedmioty, sklep i profil gracza [GetConditionTitle] — tekst] 획득조건
   źródło: UserInfo_Friends.json :: dataList[id=GetConditionTitle].content
   limit: do 120 znaków
   EN: Requirements
   PL: Warunek zdobycia
393. [Przedmioty, sklep i profil gracza [BannerSelect] — tekst] 장식 배너
   źródło: UserInfo_Friends.json :: dataList[id=BannerSelect].content
   limit: do 120 znaków
   EN: Banner
   PL: Baner ozdobny
394. [Przedmioty, sklep i profil gracza [Personality] — tekst] 인격
   źródło: UserInfo_Friends.json :: dataList[id=Personality].content
   limit: do 120 znaków
   EN: Identities
   PL: Tożsamości
395. [Przedmioty, sklep i profil gracza [CharacterNumber] — tekst] 번호
   źródło: UserInfo_Friends.json :: dataList[id=CharacterNumber].content
   limit: do 120 znaków
   EN: ID
   PL: Numer
396. [Przedmioty, sklep i profil gracza [Rarity] — tekst] 희귀도
   źródło: UserInfo_Friends.json :: dataList[id=Rarity].content
   limit: do 120 znaków
   EN: Rarity
   PL: Rzadkość
397. [Przedmioty, sklep i profil gracza [Season] — tekst] 시즌
   źródło: UserInfo_Friends.json :: dataList[id=Season].content
   limit: do 120 znaków
   EN: Season
   PL: Sezon
398. [Przedmioty, sklep i profil gracza [Group] — tekst] 소속
   źródło: UserInfo_Friends.json :: dataList[id=Group].content
   limit: do 120 znaków
   EN: Faction
   PL: Przynależność
399. [Przedmioty, sklep i profil gracza [Name] — tekst] 이름
   źródło: UserInfo_Friends.json :: dataList[id=Name].content
   limit: do 120 znaków
   EN: Name
   PL: Nazwa
400. [Przedmioty, sklep i profil gracza [LastLoginDay] — tekst] 최근 접속일
   źródło: UserInfo_Friends.json :: dataList[id=LastLoginDay].content
   limit: do 120 znaków
   EN: Last Online:
   PL: Ostatnie logowanie
401. [Przedmioty, sklep i profil gracza [Manager] — tekst] 관리자
   źródło: UserInfo_Friends.json :: dataList[id=Manager].content
   limit: do 120 znaków
   EN: Manager
   PL: Kierownik
402. [Przedmioty, sklep i profil gracza [Company] — tekst] 회사
   źródło: UserInfo_Friends.json :: dataList[id=Company].content
   limit: do 120 znaków
   EN: Company
   PL: Firma
403. [Przedmioty, sklep i profil gracza [Friends] — tekst] 친구
   źródło: UserInfo_Friends.json :: dataList[id=Friends].content
   limit: do 120 znaków
   EN: Friends
   PL: Przyjaciel
404. [Przedmioty, sklep i profil gracza [Add_Friends] — tekst] 친구 추가
   źródło: UserInfo_Friends.json :: dataList[id=Add_Friends].content
   limit: do 120 znaków
   EN: Add a Friend
   PL: Dodaj znajomego
405. [Przedmioty, sklep i profil gracza [Delete_Friends] — tekst] 친구 삭제
   źródło: UserInfo_Friends.json :: dataList[id=Delete_Friends].content
   limit: do 120 znaków
   EN: Remove Friend
   PL: Usuń znajomego
406. [Przedmioty, sklep i profil gracza [Waiting_Friends] — tekst] 요청 중
   źródło: UserInfo_Friends.json :: dataList[id=Waiting_Friends].content
   limit: do 120 znaków
   EN: Sent Requests
   PL: Wysyłanie prośby
407. [Przedmioty, sklep i profil gracza [Accept_Friends] — tekst] 수락 대기
   źródło: UserInfo_Friends.json :: dataList[id=Accept_Friends].content
   limit: do 120 znaków
   EN: Inbox
   PL: Oczekuje na akceptację
408. [Przedmioty, sklep i profil gracza [Last_Reload] — tekst] {0}초 전
   źródło: UserInfo_Friends.json :: dataList[id=Last_Reload].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}s ago!
   PL: {0} s temu
409. [Przedmioty, sklep i profil gracza [WaitCancle] — tekst] 요청 취소
   źródło: UserInfo_Friends.json :: dataList[id=WaitCancle].content
   limit: do 120 znaków
   EN: Cancel
   PL: Anuluj prośbę
410. [Przedmioty, sklep i profil gracza [Refuse] — tekst] 거절
   źródło: UserInfo_Friends.json :: dataList[id=Refuse].content
   limit: do 120 znaków
   EN: Decline
   PL: Odrzuć
411. [Przedmioty, sklep i profil gracza [Accept] — tekst] 수락
   źródło: UserInfo_Friends.json :: dataList[id=Accept].content
   limit: do 120 znaków
   EN: Accept
   PL: Akceptuj
412. [Przedmioty, sklep i profil gracza [Send_Add_Friends] — tekst] 친구 추가하시겠습니까?
   źródło: UserInfo_Friends.json :: dataList[id=Send_Add_Friends].content
   limit: do 120 znaków
   EN: Send them a friend request?
   PL: Dodać do znajomych?
413. [Przedmioty, sklep i profil gracza [Delete_Friends_Apply] — tekst] 친구 목록에서 삭제하시겠습니까?
   źródło: UserInfo_Friends.json :: dataList[id=Delete_Friends_Apply].content
   limit: do 120 znaków
   EN: Are you sure you want to remove this user from your friend list?
   PL: Usunąć z listy znajomych?
414. [Przedmioty, sklep i profil gracza [SendSendFriend_1] — tekst] 요청가능 상한이 가득찼습니다.
   źródło: UserInfo_Friends.json :: dataList[id=SendSendFriend_1].content
   limit: do 120 znaków
   EN: You have too many requests.
   PL: Osiągnięto limit wysłanych próśb.
415. [Przedmioty, sklep i profil gracza [SendSendFriend_2] — tekst] 친구 상한이 가득찼습니다.
   źródło: UserInfo_Friends.json :: dataList[id=SendSendFriend_2].content
   limit: do 120 znaków
   EN: Your friend list is full.
   PL: Osiągnięto limit znajomych.
416. [Przedmioty, sklep i profil gracza [SendSendFriend_3] — tekst] 상대방의 수락대기열이 가득찼습니다.
   źródło: UserInfo_Friends.json :: dataList[id=SendSendFriend_3].content
   limit: do 120 znaków
   EN: This user currently has too many requests.
   PL: Kolejka oczekujących tej osoby jest pełna.
417. [Przedmioty, sklep i profil gracza [SendSendFriend_4] — tekst] 상대방의 친구 상한이 가득찼습니다.
   źródło: UserInfo_Friends.json :: dataList[id=SendSendFriend_4].content
   limit: do 120 znaków
   EN: This user’s friend list is full.
   PL: Ta osoba osiągnęła limit znajomych.
418. [Przedmioty, sklep i profil gracza [SendSendFriend_5] — tekst] 유효하지 않은 유저입니다.
   źródło: UserInfo_Friends.json :: dataList[id=SendSendFriend_5].content
   limit: do 120 znaków
   EN: Invalid user.
   PL: Nieprawidłowy użytkownik.
419. [Przedmioty, sklep i profil gracza [SendSendFriend_6] — tekst] 이미 요청목록에 있는 유저입니다.
   źródło: UserInfo_Friends.json :: dataList[id=SendSendFriend_6].content
   limit: do 120 znaków
   EN: The user is already on the request list.
   PL: Ten użytkownik jest już na liście próśb.
420. [Przedmioty, sklep i profil gracza [SendSendFriend_7] — tekst] 예기치 못한 오류가 발생했습니다.
   źródło: UserInfo_Friends.json :: dataList[id=SendSendFriend_7].content
   limit: do 120 znaków
   EN: An unexpected error has occurred.
   PL: Wystąpił nieoczekiwany błąd.
421. [Przedmioty, sklep i profil gracza [SendAcceptReceivedFriend_1] — tekst] 친구 상한이 가득찼습니다.
   źródło: UserInfo_Friends.json :: dataList[id=SendAcceptReceivedFriend_1].content
   (powtórzenie elementu 415 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [Przedmioty, sklep i profil gracza [SendAcceptReceivedFriend_2] — tekst] 상대방의 친구 상한이 가득찼습니다.
   źródło: UserInfo_Friends.json :: dataList[id=SendAcceptReceivedFriend_2].content
   limit: do 120 znaków
   EN: This user’s friend list became full.
   PL: Ta osoba osiągnęła limit znajomych.
423. [Przedmioty, sklep i profil gracza [SendAcceptReceivedFriend_3] — tekst] 상대방이 친구요청을 취소했습니다.
   źródło: UserInfo_Friends.json :: dataList[id=SendAcceptReceivedFriend_3].content
   limit: do 120 znaków
   EN: The user canceled their request.
   PL: Ta osoba anulowała prośbę o dodanie do znajomych.
424. [Przedmioty, sklep i profil gracza [SendAcceptReceivedFriend_4] — tekst] 예기치 못한 오류가 발생했습니다.
   źródło: UserInfo_Friends.json :: dataList[id=SendAcceptReceivedFriend_4].content
   (powtórzenie elementu 420 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
425. [Przedmioty, sklep i profil gracza [Today] — tekst] 오늘
   źródło: UserInfo_Friends.json :: dataList[id=Today].content
   limit: do 120 znaków
   EN: Today!
   PL: Dzisiaj
426. [Przedmioty, sklep i profil gracza [Ago] — tekst] {0}일 전
   źródło: UserInfo_Friends.json :: dataList[id=Ago].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: {0}d ago
   PL: {0} dni temu
427. [Przedmioty, sklep i profil gracza [Day_Ago] — tekst] MM월 dd일
   źródło: UserInfo_Friends.json :: dataList[id=Day_Ago].content
   limit: do 120 znaków
   EN: MM/dd
   PL: dd.MM
428. [Przedmioty, sklep i profil gracza [Change_Introduce] — tekst] 인사말 변경
   źródło: UserInfo_Friends.json :: dataList[id=Change_Introduce].content
   limit: do 120 znaków
   EN: Edit Intro Tagline
   PL: Zmień powitanie
429. [Przedmioty, sklep i profil gracza [Sorting_Level] — tekst] 계정 레벨
   źródło: UserInfo_Friends.json :: dataList[id=Sorting_Level].content
   limit: do 120 znaków
   EN: Level
   PL: Poziom konta
430. [Przedmioty, sklep i profil gracza [Sorting_LastLogin] — tekst] 최근 접속일
   źródło: UserInfo_Friends.json :: dataList[id=Sorting_LastLogin].content
   limit: do 120 znaków
   EN: Last Online
   PL: Ostatnie logowanie
431. [Przedmioty, sklep i profil gracza [Season_0] — tekst] 통상
   źródło: UserInfo_Friends.json :: dataList[id=Season_0].content
   limit: do 120 znaków
   EN: Regular
   PL: Zwykłe
432. [Przedmioty, sklep i profil gracza [Season_1] — tekst] 시즌 1
   źródło: UserInfo_Friends.json :: dataList[id=Season_1].content
   limit: do 120 znaków
   EN: Season 1
   PL: Sezon 1
433. [Przedmioty, sklep i profil gracza [Season_2] — tekst] 시즌 2
   źródło: UserInfo_Friends.json :: dataList[id=Season_2].content
   limit: do 120 znaków
   EN: Season 2
   PL: Sezon 2
434. [Przedmioty, sklep i profil gracza [Change] — tekst] 변경
   źródło: UserInfo_Friends.json :: dataList[id=Change].content
   limit: do 120 znaków
   EN: Change
   PL: Zmień
435. [Przedmioty, sklep i profil gracza [Uninstall] — tekst] 해제
   źródło: UserInfo_Friends.json :: dataList[id=Uninstall].content
   limit: do 120 znaków
   EN: Unequip
   PL: Usuń
436. [Przedmioty, sklep i profil gracza [All] — tekst] 전체
   źródło: UserInfo_Friends.json :: dataList[id=All].content
   limit: do 120 znaków
   EN: All
   PL: Wszystko
437. [Przedmioty, sklep i profil gracza [Reset_Company_Title] — tekst] 설정 초기화
   źródło: UserInfo_Friends.json :: dataList[id=Reset_Company_Title].content
   limit: do 120 znaków
   EN: Reset Settings
   PL: Przywróć ustawienia
438. [Przedmioty, sklep i profil gracza [Reset_Company_desc] — tekst] 회사 설정을 초기화하시겠습니까?
   źródło: UserInfo_Friends.json :: dataList[id=Reset_Company_desc].content
   limit: do 120 znaków
   EN: Are you sure you want to reset your company settings?
   PL: Zresetować ustawienia firmy?
439. [Przedmioty, sklep i profil gracza [NO_Friends] — tekst] 아직 이곳에는 아무도 없습니다.
   źródło: UserInfo_Friends.json :: dataList[id=NO_Friends].content
   limit: do 120 znaków
   EN: Nothing to display here yet.
   PL: Jeszcze nikogo tu nie ma.
440. [Przedmioty, sklep i profil gracza [NO_SendFriends] — tekst] 요청한 내용이 없습니다.
   źródło: UserInfo_Friends.json :: dataList[id=NO_SendFriends].content
   limit: do 120 znaków
   EN: No requests made.
   PL: Brak wysłanych próśb.
441. [Przedmioty, sklep i profil gracza [NO_AcceptFriends] — tekst] 요청 받은 내용이 없습니다.
   źródło: UserInfo_Friends.json :: dataList[id=NO_AcceptFriends].content
   limit: do 120 znaków
   EN: No requests received.
   PL: Brak otrzymanych próśb.
442. [Przedmioty, sklep i profil gracza [SupportPersonality_Reset] — tekst] 초기화
   źródło: UserInfo_Friends.json :: dataList[id=SupportPersonality_Reset].content
   limit: do 120 znaków
   EN: Reset
   PL: Resetuj
443. [Przedmioty, sklep i profil gracza [SearchFriends] — tekst] 친구 찾기
   źródło: UserInfo_Friends.json :: dataList[id=SearchFriends].content
   limit: do 120 znaków
   EN: Discover w/ ID
   PL: Szukaj znajomych
444. [Przedmioty, sklep i profil gracza [ReLoad] — tekst] 새로고침
   źródło: UserInfo_Friends.json :: dataList[id=ReLoad].content
   limit: do 120 znaków
   EN: Refresh
   PL: Odśwież
445. [Przedmioty, sklep i profil gracza [Btn_Search] — tekst] 찾기
   źródło: UserInfo_Friends.json :: dataList[id=Btn_Search].content
   limit: do 120 znaków
   EN: Search
   PL: Szukaj
446. [Przedmioty, sklep i profil gracza [Sentence] — tekst] 문장
   źródło: UserInfo_Friends.json :: dataList[id=Sentence].content
   limit: do 120 znaków
   EN: Phrase
   PL: Zdanie
447. [Przedmioty, sklep i profil gracza [Word] — tekst] 단어
   źródło: UserInfo_Friends.json :: dataList[id=Word].content
   limit: do 120 znaków
   EN: Word
   PL: Słowo
448. [Przedmioty, sklep i profil gracza [Uid_Copy] — tekst] 복사
   źródło: UserInfo_Friends.json :: dataList[id=Uid_Copy].content
   limit: do 120 znaków
   EN: Copy
   PL: Kopiuj
449. [Przedmioty, sklep i profil gracza [Uid_Copy_ModalTitle] — tekst] 복사 완료
   źródło: UserInfo_Friends.json :: dataList[id=Uid_Copy_ModalTitle].content
   limit: do 120 znaków
   EN: Copy Success
   PL: Skopiowano
450. [Przedmioty, sklep i profil gracza [Uid_Copy_ModalDesc] — tekst] 아이디가 복사되었습니다.
   źródło: UserInfo_Friends.json :: dataList[id=Uid_Copy_ModalDesc].content
   limit: do 120 znaków
   EN: The ID has been copied.
   PL: Skopiowano ID.
451. [Przedmioty, sklep i profil gracza [TicketCustom_Button] — tekst] 티켓 꾸미기
   źródło: UserInfo_Friends.json :: dataList[id=TicketCustom_Button].content
   limit: do 120 znaków
   EN: Customize
   PL: Ozdabianie biletu
452. [Przedmioty, sklep i profil gracza [TicketCustom_Popup_L] — tekst] 테두리 1
   źródło: UserInfo_Friends.json :: dataList[id=TicketCustom_Popup_L].content
   limit: do 120 znaków
   EN: Border 1
   PL: Ramka 1
453. [Przedmioty, sklep i profil gracza [TicketCustom_Popup_R] — tekst] 테두리 2
   źródło: UserInfo_Friends.json :: dataList[id=TicketCustom_Popup_R].content
   limit: do 120 znaków
   EN: Border 2
   PL: Ramka 2
454. [Przedmioty, sklep i profil gracza [TicketCustom_Popup_EGOBG] — tekst] 배경
   źródło: UserInfo_Friends.json :: dataList[id=TicketCustom_Popup_EGOBG].content
   limit: do 120 znaków
   EN: Bg
   PL: Tło
455. [Przedmioty, sklep i profil gracza [Using] — tekst] 사용중
   źródło: UserInfo_Friends.json :: dataList[id=Using].content
   limit: do 120 znaków
   EN: In Use
   PL: W użyciu
456. [Przedmioty, sklep i profil gracza [IntroduceSort_Default] — tekst] 기본
   źródło: UserInfo_Friends.json :: dataList[id=IntroduceSort_Default].content
   limit: do 120 znaków
   EN: Default
   PL: Podstawowe
457. [Przedmioty, sklep i profil gracza [IntroduceSort_ABC] — tekst] 가나다 순
   źródło: UserInfo_Friends.json :: dataList[id=IntroduceSort_ABC].content
   limit: do 120 znaków
   EN: Alphabetical
   PL: Alfabetycznie
458. [Przedmioty, sklep i profil gracza [IntroduceSort_Acquisition] — tekst] 획득 순
   źródło: UserInfo_Friends.json :: dataList[id=IntroduceSort_Acquisition].content
   limit: do 120 znaków
   EN: Claim Date
   PL: Najnowsze
459. [Przedmioty, sklep i profil gracza [SimilarBanner] — tekst] 배너 목록
   źródło: UserInfo_Friends.json :: dataList[id=SimilarBanner].content
   limit: do 120 znaków
   EN: Banner List
   PL: Lista banerów
460. [Przedmioty, sklep i profil gracza [SimilarTicket] — tekst] 티켓 목록
   źródło: UserInfo_Friends.json :: dataList[id=SimilarTicket].content
   limit: do 120 znaków
   EN: Ticket List
   PL: Lista biletów
461. [Przedmioty, sklep i profil gracza [Choosing] — tekst] 선택 중
   źródło: UserInfo_Friends.json :: dataList[id=Choosing].content
   limit: do 120 znaków
   EN: Selecting
   PL: Wybrano
462. [Przedmioty, sklep i profil gracza [IntroduceSort_Release] — tekst] 출시 순
   źródło: UserInfo_Friends.json :: dataList[id=IntroduceSort_Release].content
   limit: do 120 znaków
   EN: Release Date
   PL: Według daty wydania

## Przedmioty, sklep i profil gracza: UserTicket-EGOBg-a1c10p1
- plik gry: `UserTicket-EGOBg-a1c10p1.json`

463. [Przedmioty, sklep i profil gracza [80] — nazwa] ???
   źródło: UserTicket-EGOBg-a1c10p1.json :: dataList[id=80].name
   limit: do 40 znaków
   EN: ???
   PL: ???
464. [Przedmioty, sklep i profil gracza [80] — opis] 시즌 8 푼크툼 무료 보상 70레벨에 획득
   źródło: UserTicket-EGOBg-a1c10p1.json :: dataList[id=80].desc
   limit: do 120 znaków
   EN: Obtained at Season 8 Free Pass Level 70
   PL: Do zdobycia na 70. poziomie darmowych nagród Sezonu 8: Punctum
465. [Przedmioty, sklep i profil gracza [81] — nazwa] ???
   źródło: UserTicket-EGOBg-a1c10p1.json :: dataList[id=81].name
   (powtórzenie elementu 463 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Przedmioty, sklep i profil gracza [81] — opis] 시즌 8 푼크툼 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-EGOBg-a1c10p1.json :: dataList[id=81].desc
   limit: do 120 znaków
   EN: Obtained at Season 8 Limbus Pass Level 90
   PL: Do zdobycia na 90. poziomie nagród Przepustki Limbus Sezonu 8: Punctum
467. [Przedmioty, sklep i profil gracza [82] — nazwa] ???
   źródło: UserTicket-EGOBg-a1c10p1.json :: dataList[id=82].name
   (powtórzenie elementu 463 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
468. [Przedmioty, sklep i profil gracza [82] — opis] 시즌 8 푼크툼 무료 보상 110레벨에 획득
   źródło: UserTicket-EGOBg-a1c10p1.json :: dataList[id=82].desc
   limit: do 120 znaków
   EN: Obtained at Season 8 Free Pass Level 110
   PL: Do zdobycia na 110. poziomie darmowych nagród Sezonu 8: Punctum

## Przedmioty, sklep i profil gracza: UserTicket-EGOBg-a1c10p3
- plik gry: `UserTicket-EGOBg-a1c10p3.json`

469. [Przedmioty, sklep i profil gracza [80] — nazwa] N사 광장
   źródło: UserTicket-EGOBg-a1c10p3.json :: dataList[id=80].name
   limit: do 40 znaków
   EN: N Corp. Plaza
   PL: Plac N Corp.
470. [Przedmioty, sklep i profil gracza [80] — opis] 시즌 8 푼크툼 무료 보상 70레벨에 획득
   źródło: UserTicket-EGOBg-a1c10p3.json :: dataList[id=80].desc
   (powtórzenie elementu 464 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
471. [Przedmioty, sklep i profil gracza [81] — nazwa] 자살 자판기
   źródło: UserTicket-EGOBg-a1c10p3.json :: dataList[id=81].name
   limit: do 40 znaków
   EN: Suicide Vending Machine
   PL: Automat Samobójczy
472. [Przedmioty, sklep i profil gracza [81] — opis] 시즌 8 푼크툼 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-EGOBg-a1c10p3.json :: dataList[id=81].desc
   (powtórzenie elementu 466 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
473. [Przedmioty, sklep i profil gracza [82] — nazwa] 시지프 백화점
   źródło: UserTicket-EGOBg-a1c10p3.json :: dataList[id=82].name
   limit: do 40 znaków
   EN: Grand Magasin Sisyphe
   PL: Dom Towarowy Sisyphe
474. [Przedmioty, sklep i profil gracza [82] — opis] 시즌 8 푼크툼 무료 보상 110레벨에 획득
   źródło: UserTicket-EGOBg-a1c10p3.json :: dataList[id=82].desc
   (powtórzenie elementu 468 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-EGOBg-a1c7p3
- plik gry: `UserTicket-EGOBg-a1c7p3.json`

475. [Przedmioty, sklep i profil gracza [38] — nazwa — tylko EN w danych gry] La Manchaland of Nightmares
   źródło: UserTicket-EGOBg-a1c7p3.json :: dataList[id=38].name
   limit: do 40 znaków
   EN: La Manchaland of Nightmares
   PL: La Manchaland z koszmaru
476. [Przedmioty, sklep i profil gracza [38] — opis — tylko EN w danych gry] Obtained at Season 5 Free Pass Level 70
   źródło: UserTicket-EGOBg-a1c7p3.json :: dataList[id=38].desc
   limit: do 120 znaków
   EN: Obtained at Season 5 Free Pass Level 70
   PL: Do zdobycia na 70. poziomie darmowych nagród Sezonu 5: Oblivion
477. [Przedmioty, sklep i profil gracza [39] — nazwa — tylko EN w danych gry] A Lighthouse in the Ruins (the Cradle)
   źródło: UserTicket-EGOBg-a1c7p3.json :: dataList[id=39].name
   limit: do 60 znaków
   EN: A Lighthouse in the Ruins (the Cradle)
   PL: Latarnia gdzieś w ruinach (Kołyska)
478. [Przedmioty, sklep i profil gracza [39] — opis — tylko EN w danych gry] Obtained at Season 5 Limbus Pass Level 90
   źródło: UserTicket-EGOBg-a1c7p3.json :: dataList[id=39].desc
   limit: do 120 znaków
   EN: Obtained at Season 5 Limbus Pass Level 90
   PL: Do zdobycia na 90. poziomie nagród Przepustki Limbus Sezonu 5: Oblivion
479. [Przedmioty, sklep i profil gracza [40] — nazwa — tylko EN w danych gry] La Manchaland of Dreams
   źródło: UserTicket-EGOBg-a1c7p3.json :: dataList[id=40].name
   limit: do 40 znaków
   EN: La Manchaland of Dreams
   PL: La Manchaland ze snu
480. [Przedmioty, sklep i profil gracza [40] — opis — tylko EN w danych gry] Obtained at Season 5 Free Pass Level 110
   źródło: UserTicket-EGOBg-a1c7p3.json :: dataList[id=40].desc
   limit: do 120 znaków
   EN: Obtained at Season 5 Free Pass Level 110
   PL: Do zdobycia na 110. poziomie darmowych nagród Sezonu 5: Oblivion

## Przedmioty, sklep i profil gracza: UserTicket-EGOBg-a1c8p1
- plik gry: `UserTicket-EGOBg-a1c8p1.json`

481. [Przedmioty, sklep i profil gracza [52] — nazwa — tylko EN w danych gry] Daguanyuan
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=52].name
   limit: do 40 znaków
   EN: Daguanyuan
   PL: Daguanyuan
482. [Przedmioty, sklep i profil gracza [52] — opis — tylko EN w danych gry] Obtained at Season 6 Free Pass Level 70
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=52].desc
   limit: do 120 znaków
   EN: Obtained at Season 6 Free Pass Level 70
   PL: Do zdobycia na 70. poziomie darmowych nagród Sezonu 6: Zang Hua Yin
483. [Przedmioty, sklep i profil gracza [53] — nazwa — tylko EN w danych gry] Kong Family Laboratory
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=53].name
   limit: do 40 znaków
   EN: Kong Family Laboratory
   PL: Laboratorium rodu Kong
484. [Przedmioty, sklep i profil gracza [53] — opis — tylko EN w danych gry] Obtained at Season 6 Limbus Pass Level 90
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=53].desc
   limit: do 120 znaków
   EN: Obtained at Season 6 Limbus Pass Level 90
   PL: Do zdobycia na 90. poziomie nagród Przepustki Limbus Sezonu 6: Zang Hua Yin
485. [Przedmioty, sklep i profil gracza [54] — nazwa — tylko EN w danych gry] Greeting Path to Tiekan Temple
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=54].name
   limit: do 50 znaków
   EN: Greeting Path to Tiekan Temple
   PL: Droga z uszanowaniem do świątyni Tiekan
486. [Przedmioty, sklep i profil gracza [54] — opis — tylko EN w danych gry] Obtained at Season 6 Free Pass Level 110
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=54].desc
   limit: do 120 znaków
   EN: Obtained at Season 6 Free Pass Level 110
   PL: Do zdobycia na 110. poziomie darmowych nagród Sezonu 6: Zang Hua Yin
487. [Przedmioty, sklep i profil gracza [55] — nazwa — tylko EN w danych gry] L Corp. Central Command Team
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=55].name
   limit: do 40 znaków
   EN: L Corp. Central Command Team
   PL: Zespół Centrali L Corp.
488. [Przedmioty, sklep i profil gracza [55] — opis — tylko EN w danych gry] Obtained from the 6th Walpurgis Night event
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=55].desc
   (powtórzenie elementu 189 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
489. [Przedmioty, sklep i profil gracza [56] — nazwa — tylko EN w danych gry] Spring Cultivation
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=56].name
   (powtórzenie elementu 190 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
490. [Przedmioty, sklep i profil gracza [56] — opis — tylko EN w danych gry] Obtained from the 'Spring Cultivation' event
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=56].desc
   (powtórzenie elementu 191 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
491. [Przedmioty, sklep i profil gracza [57] — nazwa — tylko EN w danych gry] Spring Cultivation - Special Ticket
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=57].name
   limit: do 50 znaków
   EN: Spring Cultivation - Special Ticket
   PL: Wiosenne szlify - bilet specjalny
492. [Przedmioty, sklep i profil gracza [57] — opis — tylko EN w danych gry] Obtained from the 'Spring Cultivation' event
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=57].desc
   (powtórzenie elementu 191 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
493. [Przedmioty, sklep i profil gracza [60] — nazwa — tylko EN w danych gry] Pilgrimage of Compassion
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=60].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Przedmioty, sklep i profil gracza [60] — opis — tylko EN w danych gry] Obtained from the Pilgrimage of Compassion event
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=60].desc
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
495. [Przedmioty, sklep i profil gracza [61] — nazwa — tylko EN w danych gry] Pilgrimage of Compassion - Special Ticket
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=61].name
   limit: do 60 znaków
   EN: Pilgrimage of Compassion - Special Ticket
   PL: Pielgrzymka dobrej woli - bilet specjalny
496. [Przedmioty, sklep i profil gracza [61] — opis — tylko EN w danych gry] Obtained from the Pilgrimage of Compassion event
   źródło: UserTicket-EGOBg-a1c8p1.json :: dataList[id=61].desc
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-EGOBg-a1c9p1
- plik gry: `UserTicket-EGOBg-a1c9p1.json`

497. [Przedmioty, sklep i profil gracza [64] — nazwa] 습격
   źródło: UserTicket-EGOBg-a1c9p1.json :: dataList[id=64].name
   limit: do 40 znaków
   EN: The Raid
   PL: Napad
498. [Przedmioty, sklep i profil gracza [64] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 무료 보상 70레벨에 획득
   źródło: UserTicket-EGOBg-a1c9p1.json :: dataList[id=64].desc
   limit: do 120 znaków
   EN: Obtained at Season 7 Free Pass Level 70
   PL: Do zdobycia na 70. poziomie darmowych nagród Sezonu 7: Kumo no Ito · Aka no Ito
499. [Przedmioty, sklep i profil gracza [65] — nazwa] 거미집
   źródło: UserTicket-EGOBg-a1c9p1.json :: dataList[id=65].name
   limit: do 40 znaków
   EN: The House of Spiders
   PL: Dom Pająków
500. [Przedmioty, sklep i profil gracza [65] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-EGOBg-a1c9p1.json :: dataList[id=65].desc
   limit: do 120 znaków
   EN: Obtained at Season 7 Limbus Pass Level 90
   PL: Do zdobycia na 90. poziomie nagród Przepustki Limbus Sezonu 7: Kumo no Ito · Aka no Ito
501. [Przedmioty, sklep i profil gracza [66] — nazwa] 밤하늘 영사기 아래
   źródło: UserTicket-EGOBg-a1c9p1.json :: dataList[id=66].name
   limit: do 50 znaków
   EN: Under the Projected Night Sky
   PL: Pod projektorem nocnego nieba
502. [Przedmioty, sklep i profil gracza [66] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 무료 보상 110레벨에 획득
   źródło: UserTicket-EGOBg-a1c9p1.json :: dataList[id=66].desc
   limit: do 120 znaków
   EN: Obtained at Season 7 Free Pass Level 110
   PL: Do zdobycia na 110. poziomie darmowych nagród Sezonu 7: Kumo no Ito · Aka no Ito

## Przedmioty, sklep i profil gracza: UserTicket-EGOBg
- plik gry: `UserTicket-EGOBg.json`

503. [Przedmioty, sklep i profil gracza [-1] — nazwa] 림버스 컴퍼니
   źródło: UserTicket-EGOBg.json :: dataList[id=-1].name
   limit: do 40 znaków
   EN: Limbus Company
   PL: Limbus Company
504. [Przedmioty, sklep i profil gracza [-1] — opis] 기본
   źródło: UserTicket-EGOBg.json :: dataList[id=-1].desc
   limit: do 120 znaków
   EN: Base
   PL: Podstawowe
505. [Przedmioty, sklep i profil gracza [1] — nazwa] 죄악 : 분노
   źródło: UserTicket-EGOBg.json :: dataList[id=1].name
   limit: do 40 znaków
   EN: Sin: Wrath
   PL: Grzech: Gniew
506. [Przedmioty, sklep i profil gracza [1] — opis] 기본
   źródło: UserTicket-EGOBg.json :: dataList[id=1].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
507. [Przedmioty, sklep i profil gracza [2] — nazwa] 죄악 : 색욕
   źródło: UserTicket-EGOBg.json :: dataList[id=2].name
   limit: do 40 znaków
   EN: Sin: Lust
   PL: Grzech: Żądza
508. [Przedmioty, sklep i profil gracza [2] — opis] 기본
   źródło: UserTicket-EGOBg.json :: dataList[id=2].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
509. [Przedmioty, sklep i profil gracza [3] — nazwa] 죄악 : 나태
   źródło: UserTicket-EGOBg.json :: dataList[id=3].name
   limit: do 40 znaków
   EN: Sin: Sloth
   PL: Grzech: Lenistwo
510. [Przedmioty, sklep i profil gracza [3] — opis] 기본
   źródło: UserTicket-EGOBg.json :: dataList[id=3].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Przedmioty, sklep i profil gracza [4] — nazwa] 죄악 : 탐식
   źródło: UserTicket-EGOBg.json :: dataList[id=4].name
   limit: do 40 znaków
   EN: Sin: Gluttony
   PL: Grzech: Obżarstwo
512. [Przedmioty, sklep i profil gracza [4] — opis] 기본
   źródło: UserTicket-EGOBg.json :: dataList[id=4].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
513. [Przedmioty, sklep i profil gracza [5] — nazwa] 죄악 : 우울
   źródło: UserTicket-EGOBg.json :: dataList[id=5].name
   limit: do 40 znaków
   EN: Sin: Gloom
   PL: Grzech: Przygnębienie
514. [Przedmioty, sklep i profil gracza [5] — opis] 기본
   źródło: UserTicket-EGOBg.json :: dataList[id=5].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
515. [Przedmioty, sklep i profil gracza [6] — nazwa] 죄악 : 오만
   źródło: UserTicket-EGOBg.json :: dataList[id=6].name
   limit: do 40 znaków
   EN: Sin: Pride
   PL: Grzech: Pycha
516. [Przedmioty, sklep i profil gracza [6] — opis] 기본
   źródło: UserTicket-EGOBg.json :: dataList[id=6].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
517. [Przedmioty, sklep i profil gracza [7] — nazwa] 죄악 : 질투
   źródło: UserTicket-EGOBg.json :: dataList[id=7].name
   limit: do 40 znaków
   EN: Sin: Envy
   PL: Grzech: Zazdrość
518. [Przedmioty, sklep i profil gracza [7] — opis] 기본
   źródło: UserTicket-EGOBg.json :: dataList[id=7].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
519. [Przedmioty, sklep i profil gracza [8] — nazwa] K사의 눈물
   źródło: UserTicket-EGOBg.json :: dataList[id=8].name
   limit: do 40 znaków
   EN: Tears of K Corp.
   PL: Łzy K Corp.
520. [Przedmioty, sklep i profil gracza [8] — opis] 시즌 2 레미니센스 무료 보상 40레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=8].desc
   limit: do 120 znaków
   EN: Obtained at Season 2 Free Pass Level 40
   PL: Do zdobycia na 40. poziomie darmowych nagród Sezonu 2: Reminiscence
521. [Przedmioty, sklep i profil gracza [9] — nazwa] 비 오는 날
   źródło: UserTicket-EGOBg.json :: dataList[id=9].name
   limit: do 40 znaków
   EN: Rainy Day
   PL: Deszczowy dzień
522. [Przedmioty, sklep i profil gracza [9] — opis] 시즌 2 레미니센스 림버스 패스 보상 45레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=9].desc
   limit: do 120 znaków
   EN: Obtained at Season 2 Limbus Pass Level 45
   PL: Do zdobycia na 45. poziomie nagród Przepustki Limbus Sezonu 2: Reminiscence
523. [Przedmioty, sklep i profil gracza [10] — nazwa] 동백
   źródło: UserTicket-EGOBg.json :: dataList[id=10].name
   limit: do 40 znaków
   EN: Dongbaek
   PL: Dongbaek
524. [Przedmioty, sklep i profil gracza [10] — opis] 시즌 2 레미니센스 무료 보상 55레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=10].desc
   limit: do 120 znaków
   EN: Obtained at Season 2 Free Pass Level 55
   PL: Do zdobycia na 55. poziomie darmowych nagród Sezonu 2: Reminiscence
525. [Przedmioty, sklep i profil gracza [11] — nazwa] 우.미.다
   źródło: UserTicket-EGOBg.json :: dataList[id=11].name
   limit: do 40 znaków
   EN: S.E.A
   PL: M.O.R.Z.E.
526. [Przedmioty, sklep i profil gracza [11] — opis] 우.미.다 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=11].desc
   limit: do 120 znaków
   EN: Obtained from the S.E.A event
   PL: Do zdobycia w wydarzeniu “M.O.R.Z.E.”
527. [Przedmioty, sklep i profil gracza [12] — nazwa] 2호선
   źródło: UserTicket-EGOBg.json :: dataList[id=12].name
   limit: do 40 znaków
   EN: Line 2
   PL: Linia 2
528. [Przedmioty, sklep i profil gracza [12] — opis] 순환 횟수 5 이상으로 2호선 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=12].desc
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
529. [Przedmioty, sklep i profil gracza [13] — nazwa] 2호선 : 뫼비우스
   źródło: UserTicket-EGOBg.json :: dataList[id=13].name
   limit: do 40 znaków
   EN: Line 2 : Möbius
   PL: Linia 2: Möbius
530. [Przedmioty, sklep i profil gracza [13] — opis] 시즌 2 레미니센스 기간 내에 순환 횟수 5 이상, 누적 턴 수 200턴 이하로 2호선 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=13].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
531. [Przedmioty, sklep i profil gracza [14] — nazwa] 2호선 : 뫼비우스 II
   źródło: UserTicket-EGOBg.json :: dataList[id=14].name
   limit: do 40 znaków
   EN: Line 2 : Möbius II
   PL: Linia 2: Möbius II
532. [Przedmioty, sklep i profil gracza [14] — opis] 시즌 2 레미니센스 기간 내에 순환 횟수 5 이상, 누적 턴 수 150턴 이하로 거울굴절철도 2호선 클리어 시 획득 (단, 23/09/15 20:15 (KST) 이후에 새롭게 시작한 기록을 기준으로 함)
   źródło: UserTicket-EGOBg.json :: dataList[id=14].desc
   limit: do 240 znaków
   EN: Obtained by clearing Refraction Railway Line 2 with 5 or more Cycle Counts and under 150 Total Turns before Season 2: Reminiscence ends (Must be a record made after 2023.09.15 20:15(KST))
   PL: Do zdobycia za ukończenie linii 2 z co najmniej 5 okrążeniami w maks. 150 łącznych tur przed końcem Sezonu 2: Reminiscence (liczą się tylko próby rozpoczęte po 23/09/15 20:15 (KST))
533. [Przedmioty, sklep i profil gracza [15] — nazwa] 항구 컨테이너
   źródło: UserTicket-EGOBg.json :: dataList[id=15].name
   limit: do 40 znaków
   EN: Shipping Container
   PL: Kontenery w porcie
534. [Przedmioty, sklep i profil gracza [15] — opis] 시즌 3 본 보야지 무료 보상 70레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=15].desc
   limit: do 120 znaków
   EN: Obtained at Season 3 Free Pass Level 70
   PL: Do zdobycia na 70. poziomie darmowych nagród Sezonu 3: Bon Voyage
535. [Przedmioty, sklep i profil gracza [16] — nazwa] 폭풍우 속 선상
   źródło: UserTicket-EGOBg.json :: dataList[id=16].name
   limit: do 40 znaków
   EN: Amidst the Storm
   PL: Na pokładzie w sztormie
536. [Przedmioty, sklep i profil gracza [16] — opis] 시즌 3 본 보야지 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=16].desc
   limit: do 120 znaków
   EN: Obtained at Season 3 Limbus Pass Level 90
   PL: Do zdobycia na 90. poziomie nagród Przepustki Limbus Sezonu 3: Bon Voyage
537. [Przedmioty, sklep i profil gracza [17] — nazwa] 피쿼드타운
   źródło: UserTicket-EGOBg.json :: dataList[id=17].name
   limit: do 40 znaków
   EN: Pequod Town
   PL: Pequod Town
538. [Przedmioty, sklep i profil gracza [17] — opis] 시즌 3 본 보야지 무료 보상 110레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=17].desc
   limit: do 120 znaków
   EN: Obtained at Season 3 Free Pass Level 110
   PL: Do zdobycia na 110. poziomie darmowych nagród Sezonu 3: Bon Voyage
539. [Przedmioty, sklep i profil gracza [18] — nazwa] 메리 크리스마스
   źródło: UserTicket-EGOBg.json :: dataList[id=18].name
   limit: do 40 znaków
   EN: Merry Christmas
   PL: Wesołych Świąt
540. [Przedmioty, sklep i profil gracza [18] — opis] 20번구의 기적 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=18].desc
   limit: do 120 znaków
   EN: Obtained from the Miracle in District 20 event
   PL: Do zdobycia w wydarzeniu “Cud w Dystrykcie 20”
541. [Przedmioty, sklep i profil gracza [19] — nazwa] 메리 크리스마스 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=19].name
   limit: do 50 znaków
   EN: Merry Christmas - Special Ticket
   PL: Wesołych Świąt - bilet specjalny
542. [Przedmioty, sklep i profil gracza [19] — opis] 20번구의 기적 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=19].desc
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
543. [Przedmioty, sklep i profil gracza [20] — nazwa] 로보토미 지휘팀
   źródło: UserTicket-EGOBg.json :: dataList[id=20].name
   limit: do 40 znaków
   EN: L Corp. Control Team
   PL: Zespół Kontroli Lobotomy
544. [Przedmioty, sklep i profil gracza [20] — opis] 제2회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=20].desc
   limit: do 120 znaków
   EN: Obtained from the 2nd Walpurgis Night event
   PL: Do zdobycia w wydarzeniu “Druga Noc Walpurgii”
545. [Przedmioty, sklep i profil gracza [21] — nazwa] 3호선
   źródło: UserTicket-EGOBg.json :: dataList[id=21].name
   limit: do 40 znaków
   EN: Line 3
   PL: Linia 3
546. [Przedmioty, sklep i profil gracza [21] — opis] 거울굴절철도 3호선 종착역 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=21].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
547. [Przedmioty, sklep i profil gracza [22] — nazwa] 3호선 : MirrorClock OrangeRoad
   źródło: UserTicket-EGOBg.json :: dataList[id=22].name
   limit: do 50 znaków
   EN: Line 3 : MirrorClock OrangeRoad
   PL: Linia 3: MirrorClock OrangeRoad
548. [Przedmioty, sklep i profil gracza [22] — opis] 시즌 3 본 보야지 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 3호선 종착역 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=22].desc
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
549. [Przedmioty, sklep i profil gracza [23] — nazwa] 육참골단
   źródło: UserTicket-EGOBg.json :: dataList[id=23].name
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
550. [Przedmioty, sklep i profil gracza [23] — opis] 육참골단 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=23].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
551. [Przedmioty, sklep i profil gracza [24] — nazwa] 육참골단 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=24].name
   limit: do 70 znaków
   EN: Yield My Flesh to Claim Their Bones - Special Ticket
   PL: Poświęcić ciało, by zmiażdżyć kości - bilet specjalny
552. [Przedmioty, sklep i profil gracza [24] — opis] 육참골단 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=24].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
553. [Przedmioty, sklep i profil gracza [25] — nazwa] 1st Birthday
   źródło: UserTicket-EGOBg.json :: dataList[id=25].name
   limit: do 40 znaków
   EN: 1st Birthday
   PL: 1st Birthday
554. [Przedmioty, sklep i profil gracza [25] — opis] 1주년 기념 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=25].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Przedmioty, sklep i profil gracza [26] — nazwa] 폭풍의 언덕
   źródło: UserTicket-EGOBg.json :: dataList[id=26].name
   limit: do 40 znaków
   EN: Wuthering Heights
   PL: Wichrowe Wzgórza
556. [Przedmioty, sklep i profil gracza [26] — opis] 시즌 4 클리어 올 캐시 무료 보상 70레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=26].desc
   limit: do 120 znaków
   EN: Obtained at Season 4 Free Pass Level 70
   PL: Do zdobycia na 70. poziomie darmowych nagród Sezonu 4: Clear All Cathy
557. [Przedmioty, sklep i profil gracza [27] — nazwa] 지하 실험실
   źródło: UserTicket-EGOBg.json :: dataList[id=27].name
   limit: do 40 znaków
   EN: Subterranean Laboratory
   PL: Podziemne laboratorium
558. [Przedmioty, sklep i profil gracza [27] — opis] 시즌 4 클리어 올 캐시 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=27].desc
   limit: do 120 znaków
   EN: Obtained at Season 4 Limbus Pass Level 90
   PL: Do zdobycia na 90. poziomie nagród Przepustki Limbus Sezonu 4: Clear All Cathy
559. [Przedmioty, sklep i profil gracza [28] — nazwa] 누군가 두드리는 유리창
   źródło: UserTicket-EGOBg.json :: dataList[id=28].name
   limit: do 40 znaków
   EN: Knocking on the Window
   PL: Szyba, w którą ktoś puka
560. [Przedmioty, sklep i profil gracza [28] — opis] 시즌 4 클리어 올 캐시 무료 보상 110레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=28].desc
   limit: do 120 znaków
   EN: Obtained at Season 4 Free Pass Level 110
   PL: Do zdobycia na 110. poziomie darmowych nagród Sezonu 4: Clear All Cathy
561. [Przedmioty, sklep i profil gracza [29] — nazwa] 라이브러리 오브 루이나
   źródło: UserTicket-EGOBg.json :: dataList[id=29].name
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
562. [Przedmioty, sklep i profil gracza [29] — opis] 라이브러리 오브 루이나 구매 특전 쿠폰 등록 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=29].desc
   (powtórzenie elementu 267 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
563. [Przedmioty, sklep i profil gracza [30] — nazwa] 새벽 사무소
   źródło: UserTicket-EGOBg.json :: dataList[id=30].name
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [Przedmioty, sklep i profil gracza [30] — opis] 제3회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=30].desc
   limit: do 120 znaków
   EN: Obtained from the 3rd Walpurgis Night event
   PL: Do zdobycia w wydarzeniu “Trzecia Noc Walpurgii”
565. [Przedmioty, sklep i profil gracza [31] — nazwa] 시간살인시간
   źródło: UserTicket-EGOBg.json :: dataList[id=31].name
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Przedmioty, sklep i profil gracza [31] — opis] 시간살인시간 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=31].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
567. [Przedmioty, sklep i profil gracza [32] — nazwa] 시간살인시간 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=32].name
   limit: do 50 znaków
   EN: Timekilling Time - Special Ticket
   PL: Czas zabijania czasu - bilet specjalny
568. [Przedmioty, sklep i profil gracza [32] — opis] 시간살인시간 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=32].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
569. [Przedmioty, sklep i profil gracza [33] — nazwa] 4호선
   źródło: UserTicket-EGOBg.json :: dataList[id=33].name
   limit: do 40 znaków
   EN: Line 4
   PL: Linia 4
570. [Przedmioty, sklep i profil gracza [33] — opis] 거울굴절철도 4호선 제 4 구간 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=33].desc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
571. [Przedmioty, sklep i profil gracza [34] — nazwa] 4호선 : Masquerade
   źródło: UserTicket-EGOBg.json :: dataList[id=34].name
   limit: do 40 znaków
   EN: Line 4 : Masquerade
   PL: Linia 4: Masquerade
572. [Przedmioty, sklep i profil gracza [34] — opis] 시즌 4 클리어 올 캐시 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 4호선 제 4 구간 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=34].desc
   (powtórzenie elementu 277 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [Przedmioty, sklep i profil gracza [35] — nazwa] 워프특급 살인사건
   źródło: UserTicket-EGOBg.json :: dataList[id=35].name
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
574. [Przedmioty, sklep i profil gracza [35] — opis] 워프특급 살인사건 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=35].desc
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
575. [Przedmioty, sklep i profil gracza [36] — nazwa] 워프특급 살인사건 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=36].name
   limit: do 60 znaków
   EN: Murder on the WARP Express - Special Ticket
   PL: Morderstwo w Warp Expressie - bilet specjalny
576. [Przedmioty, sklep i profil gracza [36] — opis] 워프특급 살인사건 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=36].desc
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
577. [Przedmioty, sklep i profil gracza [37] — nazwa] 로보토미 교육팀
   źródło: UserTicket-EGOBg.json :: dataList[id=37].name
   limit: do 40 znaków
   EN: L Corp. Training Team
   PL: Zespół Szkoleniowy Lobotomy
578. [Przedmioty, sklep i profil gracza [37] — opis] 제4회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=37].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
579. [Przedmioty, sklep i profil gracza [41] — nazwa] 마침표 사무소
   źródło: UserTicket-EGOBg.json :: dataList[id=41].name
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
580. [Przedmioty, sklep i profil gracza [41] — opis] 제5회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=41].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [Przedmioty, sklep i profil gracza [42] — nazwa] LCB 정기검진
   źródło: UserTicket-EGOBg.json :: dataList[id=42].name
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Przedmioty, sklep i profil gracza [42] — opis] LCB 정기검진 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=42].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
583. [Przedmioty, sklep i profil gracza [43] — nazwa] LCB 정기검진 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=43].name
   limit: do 60 znaków
   EN: LCB Regular Check-up - Special Ticket
   PL: Okresowe badania LCB - bilet specjalny
584. [Przedmioty, sklep i profil gracza [43] — opis] LCB 정기검진 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=43].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
585. [Przedmioty, sklep i profil gracza [44] — nazwa] 5호선
   źródło: UserTicket-EGOBg.json :: dataList[id=44].name
   limit: do 40 znaków
   EN: Line 5
   PL: Linia 5
586. [Przedmioty, sklep i profil gracza [44] — opis] 거울굴절철도 5호선 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=44].desc
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [Przedmioty, sklep i profil gracza [45] — nazwa] 5호선 : Merry Go Round
   źródło: UserTicket-EGOBg.json :: dataList[id=45].name
   limit: do 40 znaków
   EN: Line 5: Merry Go Round
   PL: Linia 5: Merry Go Round
588. [Przedmioty, sklep i profil gracza [45] — opis] 시즌 5 오블리비언 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 5호선 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=45].desc
   (powtórzenie elementu 293 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
589. [Przedmioty, sklep i profil gracza [48] — nazwa] 2nd Anniversary
   źródło: UserTicket-EGOBg.json :: dataList[id=48].name
   limit: do 40 znaków
   EN: 2nd Anniversary
   PL: 2nd Anniversary
590. [Przedmioty, sklep i profil gracza [48] — opis] 2주년 기념 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=48].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
591. [Przedmioty, sklep i profil gracza [49] — nazwa] 2nd Anniversary (Special)
   źródło: UserTicket-EGOBg.json :: dataList[id=49].name
   limit: do 40 znaków
   EN: 2nd Anniversary (Special)
   PL: 2nd Anniversary (Special)
592. [Przedmioty, sklep i profil gracza [49] — opis] 2주년 기념 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=49].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
593. [Przedmioty, sklep i profil gracza [46] — nazwa] 꿈결의 거울
   źródło: UserTicket-EGOBg.json :: dataList[id=46].name
   limit: do 40 znaków
   EN: Mirror of the Dreaming
   PL: Lustro Snów
594. [Przedmioty, sklep i profil gracza [46] — opis] 꿈결의 거울 업적 보상으로 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=46].desc
   limit: do 120 znaków
   EN: Obtained as a Mirror of the Dreaming Achievement Reward
   PL: Do zdobycia jako nagroda za osiągnięcia: Lustro Snów
595. [Przedmioty, sklep i profil gracza [47] — nazwa] 꿈결의 거울 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=47].name
   limit: do 60 znaków
   EN: Mirror of the Dreaming - Special Ticket
   PL: Lustro Snów - bilet specjalny
596. [Przedmioty, sklep i profil gracza [47] — opis] 꿈결의 거울 업적 보상으로 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=47].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
597. [Przedmioty, sklep i profil gracza [50] — nazwa] 심야청소
   źródło: UserTicket-EGOBg.json :: dataList[id=50].name
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [Przedmioty, sklep i profil gracza [50] — opis] 심야청소 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=50].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [Przedmioty, sklep i profil gracza [51] — nazwa] 심야청소 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=51].name
   limit: do 50 znaków
   EN: Nocturnal Sweeping - Special Ticket
   PL: Nocne zamiatanie - bilet specjalny
600. [Przedmioty, sklep i profil gracza [51] — opis] 심야청소 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=51].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
601. [Przedmioty, sklep i profil gracza [58] — nazwa] 영생의 거울
   źródło: UserTicket-EGOBg.json :: dataList[id=58].name
   limit: do 40 znaków
   EN: Mirror of Immortality
   PL: Lustro Nieśmiertelności
602. [Przedmioty, sklep i profil gracza [58] — opis] 영생의 거울 업적 보상으로 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=58].desc
   limit: do 120 znaków
   EN: Obtained as a Mirror of Immortality Achievement Reward
   PL: Do zdobycia jako nagroda za osiągnięcia: Lustro Nieśmiertelności
603. [Przedmioty, sklep i profil gracza [59] — nazwa] 영생의 거울 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=59].name
   limit: do 60 znaków
   EN: Mirror of Immortality - Special Ticket
   PL: Lustro Nieśmiertelności - bilet specjalny
604. [Przedmioty, sklep i profil gracza [59] — opis] 영생의 거울 업적 보상으로 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=59].desc
   (powtórzenie elementu 602 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
605. [Przedmioty, sklep i profil gracza [38] — nazwa] 악몽의 라만차랜드
   źródło: UserTicket-EGOBg.json :: dataList[id=38].name
   limit: do 40 znaków
   EN: La Manchaland of Nightmares
   PL: La Manchaland z koszmaru
606. [Przedmioty, sklep i profil gracza [38] — opis] 시즌 5 오블리비언 무료 보상 70레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=38].desc
   limit: do 120 znaków
   EN: Obtained at Season 5 Free Pass Level 70
   PL: Do zdobycia na 70. poziomie darmowych nagród Sezonu 5: Oblivion
607. [Przedmioty, sklep i profil gracza [39] — nazwa] 유적 어딘가의 등대 (요람)
   źródło: UserTicket-EGOBg.json :: dataList[id=39].name
   limit: do 60 znaków
   EN: A Lighthouse in the Ruins (the Cradle)
   PL: Latarnia gdzieś w ruinach (Kołyska)
608. [Przedmioty, sklep i profil gracza [39] — opis] 시즌 5 오블리비언 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=39].desc
   limit: do 120 znaków
   EN: Obtained at Season 5 Limbus Pass Level 90
   PL: Do zdobycia na 90. poziomie nagród Przepustki Limbus Sezonu 5: Oblivion
609. [Przedmioty, sklep i profil gracza [40] — nazwa] 꿈의 라만차랜드
   źródło: UserTicket-EGOBg.json :: dataList[id=40].name
   limit: do 40 znaków
   EN: La Manchaland of Dreams
   PL: La Manchaland ze snu
610. [Przedmioty, sklep i profil gracza [40] — opis] 시즌 5 오블리비언 무료 보상 110레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=40].desc
   limit: do 120 znaków
   EN: Obtained at Season 5 Free Pass Level 110
   PL: Do zdobycia na 110. poziomie darmowych nagród Sezonu 5: Oblivion
611. [Przedmioty, sklep i profil gracza [52] — nazwa] 대관원
   źródło: UserTicket-EGOBg.json :: dataList[id=52].name
   limit: do 40 znaków
   EN: Daguanyuan
   PL: Daguanyuan
612. [Przedmioty, sklep i profil gracza [52] — opis] 시즌 6 장화인 무료 보상 70레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=52].desc
   limit: do 120 znaków
   EN: Obtained at Season 6 Free Pass Level 70
   PL: Do zdobycia na 70. poziomie darmowych nagród Sezonu 6: Zang Hua Yin
613. [Przedmioty, sklep i profil gracza [53] — nazwa] 공가의 연구소
   źródło: UserTicket-EGOBg.json :: dataList[id=53].name
   limit: do 40 znaków
   EN: Kong Family Laboratory
   PL: Laboratorium rodu Kong
614. [Przedmioty, sklep i profil gracza [53] — opis] 시즌 6 장화인 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=53].desc
   limit: do 120 znaków
   EN: Obtained at Season 6 Limbus Pass Level 90
   PL: Do zdobycia na 90. poziomie nagród Przepustki Limbus Sezonu 6: Zang Hua Yin
615. [Przedmioty, sklep i profil gracza [54] — nazwa] 철함사로 문안인사 가는 길
   źródło: UserTicket-EGOBg.json :: dataList[id=54].name
   limit: do 50 znaków
   EN: Greeting Path to Tiekan Temple
   PL: Droga z uszanowaniem do świątyni Tiekan
616. [Przedmioty, sklep i profil gracza [54] — opis] 시즌 6 장화인 무료 보상 110레벨에 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=54].desc
   limit: do 120 znaków
   EN: Obtained at Season 6 Free Pass Level 110
   PL: Do zdobycia na 110. poziomie darmowych nagród Sezonu 6: Zang Hua Yin
617. [Przedmioty, sklep i profil gracza [55] — nazwa] 로보토미 중앙본부팀
   źródło: UserTicket-EGOBg.json :: dataList[id=55].name
   limit: do 40 znaków
   EN: L Corp. Central Command Team
   PL: Zespół Centrali Lobotomy
618. [Przedmioty, sklep i profil gracza [55] — opis] 제6회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=55].desc
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
619. [Przedmioty, sklep i profil gracza [56] — nazwa] 절차탁춘
   źródło: UserTicket-EGOBg.json :: dataList[id=56].name
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
620. [Przedmioty, sklep i profil gracza [56] — opis] 절차탁춘 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=56].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [Przedmioty, sklep i profil gracza [57] — nazwa] 절차탁춘 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=57].name
   limit: do 50 znaków
   EN: Spring Cultivation - Special Ticket
   PL: Wiosenne szlify - bilet specjalny
622. [Przedmioty, sklep i profil gracza [57] — opis] 절차탁춘 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=57].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
623. [Przedmioty, sklep i profil gracza [60] — nazwa] 선의의 순례
   źródło: UserTicket-EGOBg.json :: dataList[id=60].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
624. [Przedmioty, sklep i profil gracza [60] — opis] 선의의 순례 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=60].desc
   (powtórzenie elementu 335 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [Przedmioty, sklep i profil gracza [61] — nazwa] 선의의 순례 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=61].name
   limit: do 60 znaków
   EN: Pilgrimage of Compassion - Special Ticket
   PL: Pielgrzymka dobrej woli - bilet specjalny
626. [Przedmioty, sklep i profil gracza [61] — opis] 선의의 순례 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=61].desc
   (powtórzenie elementu 335 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
627. [Przedmioty, sklep i profil gracza [62] — nazwa] 어느 도서관의 일반적인 초대
   źródło: UserTicket-EGOBg.json :: dataList[id=62].name
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
628. [Przedmioty, sklep i profil gracza [62] — opis] 제7회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=62].desc
   (powtórzenie elementu 339 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
629. [Przedmioty, sklep i profil gracza [63] — nazwa] 1호선 BokGak : Madness
   źródło: UserTicket-EGOBg.json :: dataList[id=63].name
   limit: do 40 znaków
   EN: Line 1 BokGak : Madness
   PL: Linia 1 BokGak: Madness
630. [Przedmioty, sklep i profil gracza [63] — opis] 거울굴절철도 1호선 BokGak 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=63].desc
   limit: do 120 znaków
   EN: Obtained by clearing Refraction Railway Line 1 BokGak
   PL: Do zdobycia za ukończenie linii 1 BokGak
631. [Przedmioty, sklep i profil gracza [67] — nazwa] 3rd Anniversary
   źródło: UserTicket-EGOBg.json :: dataList[id=67].name
   limit: do 40 znaków
   EN: 3rd Anniversary
   PL: 3rd Anniversary
632. [Przedmioty, sklep i profil gracza [67] — opis] 3주년 기념 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=67].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
633. [Przedmioty, sklep i profil gracza [68] — nazwa] 3rd Anniversary (Special)
   źródło: UserTicket-EGOBg.json :: dataList[id=68].name
   limit: do 40 znaków
   EN: 3rd Anniversary (Special)
   PL: 3rd Anniversary (Special)
634. [Przedmioty, sklep i profil gracza [68] — opis] 3주년 기념 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=68].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
635. [Przedmioty, sklep i profil gracza [69] — nazwa] 로보토미 복지팀
   źródło: UserTicket-EGOBg.json :: dataList[id=69].name
   limit: do 40 znaków
   EN: L Corp. Welfare Team
   PL: Zespół Socjalny Lobotomy
636. [Przedmioty, sklep i profil gracza [69] — opis] 제8회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=69].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
637. [Przedmioty, sklep i profil gracza [70] — nazwa] 이름과 거미의 거울
   źródło: UserTicket-EGOBg.json :: dataList[id=70].name
   limit: do 40 znaków
   EN: Mirror of Names and Spiders
   PL: Lustro Imion i Pająków
638. [Przedmioty, sklep i profil gracza [70] — opis] 이름과 거미의 거울 업적 보상으로 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=70].desc
   limit: do 120 znaków
   EN: Obtained as a Mirror of Names and Spiders Achievement Reward
   PL: Do zdobycia jako nagroda za osiągnięcia: Lustro Imion i Pająków
639. [Przedmioty, sklep i profil gracza [71] — nazwa] 이름과 거미의 거울 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=71].name
   limit: do 60 znaków
   EN: Mirror of Names and Spiders - Special Ticket
   PL: Lustro Imion i Pająków - bilet specjalny
640. [Przedmioty, sklep i profil gracza [71] — opis] 이름과 거미의 거울 업적 보상으로 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=71].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [Przedmioty, sklep i profil gracza [72] — nazwa] 타래 엮기
   źródło: UserTicket-EGOBg.json :: dataList[id=72].name
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
642. [Przedmioty, sklep i profil gracza [72] — opis] 타래 엮기 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=72].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
643. [Przedmioty, sklep i profil gracza [73] — nazwa] 타래 엮기 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=73].name
   limit: do 50 znaków
   EN: Twining Threads - Special Ticket
   PL: Splatanie nici - bilet specjalny
644. [Przedmioty, sklep i profil gracza [73] — opis] 타래 엮기 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=73].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
645. [Przedmioty, sklep i profil gracza [74] — nazwa] 6호선
   źródło: UserTicket-EGOBg.json :: dataList[id=74].name
   limit: do 40 znaków
   EN: Line 6
   PL: Linia 6
646. [Przedmioty, sklep i profil gracza [74] — opis] 거울굴절철도 6호선 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=74].desc
   (powtórzenie elementu 365 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [Przedmioty, sklep i profil gracza [75] — nazwa] 6호선 : Maru no Uchi no Sanzu no Kawa
   źródło: UserTicket-EGOBg.json :: dataList[id=75].name
   limit: do 60 znaków
   EN: Line 6: Maru no Uchi no Sanzu no Kawa
   PL: Linia 6: Maru no Uchi no Sanzu no Kawa
648. [Przedmioty, sklep i profil gracza [75] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 기간 내에 누적 턴 수 111턴 이하로 거울굴절철도 6호선 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=75].desc
   (powtórzenie elementu 367 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
649. [Przedmioty, sklep i profil gracza [76] — nazwa] 경험기억
   źródło: UserTicket-EGOBg.json :: dataList[id=76].name
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
650. [Przedmioty, sklep i profil gracza [76] — opis] 경험기억 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=76].desc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
651. [Przedmioty, sklep i profil gracza [77] — nazwa] 경험기억 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=77].name
   limit: do 50 znaków
   EN: Mnestic Experience - Special Ticket
   PL: Pamięć doświadczeń - bilet specjalny
652. [Przedmioty, sklep i profil gracza [77] — opis] 경험기억 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=77].desc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
653. [Przedmioty, sklep i profil gracza [78] — nazwa] 새벽녘의 해결사
   źródło: UserTicket-EGOBg.json :: dataList[id=78].name
   (powtórzenie elementu 372 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
654. [Przedmioty, sklep i profil gracza [78] — opis] 제9회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=78].desc
   (powtórzenie elementu 373 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
655. [Przedmioty, sklep i profil gracza [79] — nazwa] 2호선 BokGak : Möbius
   źródło: UserTicket-EGOBg.json :: dataList[id=79].name
   limit: do 40 znaków
   EN: Line 2 BokGak : Möbius
   PL: Linia 2 BokGak: Möbius
656. [Przedmioty, sklep i profil gracza [79] — opis] 거울굴절철도 2호선 BokGak 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=79].desc
   limit: do 120 znaków
   EN: Obtained by clearing Refraction Railway Line 2 BokGak
   PL: Do zdobycia za ukończenie linii 2 BokGak
657. [Przedmioty, sklep i profil gracza [83] — nazwa] 삽시호
   źródło: UserTicket-EGOBg.json :: dataList[id=83].name
   (powtórzenie elementu 382 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
658. [Przedmioty, sklep i profil gracza [83] — opis] 사영전투][투전영사 - 삽시호 Hard 난이도 클리어 시 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=83].desc
   limit: do 120 znaków
   EN: Obtained by clearing Reflectrial][lairtcelfeR - Chachihu on Hard Difficulty
   PL: Do zdobycia za ukończenie Boju odbić][ićbdo jóB - Chachihu na poziomie Hard
659. [Przedmioty, sklep i profil gracza [84] — nazwa] 시지프의 거울
   źródło: UserTicket-EGOBg.json :: dataList[id=84].name
   limit: do 40 znaków
   EN: Mirror of Sisyphe
   PL: Lustro Sisyphe
660. [Przedmioty, sklep i profil gracza [84] — opis] 시지프의 거울 업적 보상으로 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=84].desc
   limit: do 120 znaków
   EN: Obtained as a Mirror of Sisyphe Achievement Reward
   PL: Do zdobycia jako nagroda za osiągnięcia: Lustro Sisyphe
661. [Przedmioty, sklep i profil gracza [85] — nazwa] 시지프의 거울 - 특별 티켓
   źródło: UserTicket-EGOBg.json :: dataList[id=85].name
   limit: do 50 znaków
   EN: Mirror of Sisyphe - Special Ticket
   PL: Lustro Sisyphe - bilet specjalny
662. [Przedmioty, sklep i profil gracza [85] — opis] 시지프의 거울 업적 보상으로 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=85].desc
   (powtórzenie elementu 660 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
663. [Przedmioty, sklep i profil gracza [86] — nazwa] 쐐기 사무소
   źródło: UserTicket-EGOBg.json :: dataList[id=86].name
   (powtórzenie elementu 390 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
664. [Przedmioty, sklep i profil gracza [86] — opis] 제10회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-EGOBg.json :: dataList[id=86].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-L-a1c10p1
- plik gry: `UserTicket-L-a1c10p1.json`

665. [Przedmioty, sklep i profil gracza [80] — nazwa] ???
   źródło: UserTicket-L-a1c10p1.json :: dataList[id=80].name
   (powtórzenie elementu 463 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
666. [Przedmioty, sklep i profil gracza [80] — opis] 시즌 8 푼크툼 무료 보상 70레벨에 획득
   źródło: UserTicket-L-a1c10p1.json :: dataList[id=80].desc
   (powtórzenie elementu 464 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [Przedmioty, sklep i profil gracza [81] — nazwa] ???
   źródło: UserTicket-L-a1c10p1.json :: dataList[id=81].name
   (powtórzenie elementu 463 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
668. [Przedmioty, sklep i profil gracza [81] — opis] 시즌 8 푼크툼 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-L-a1c10p1.json :: dataList[id=81].desc
   (powtórzenie elementu 466 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [Przedmioty, sklep i profil gracza [82] — nazwa] ???
   źródło: UserTicket-L-a1c10p1.json :: dataList[id=82].name
   (powtórzenie elementu 463 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
670. [Przedmioty, sklep i profil gracza [82] — opis] 시즌 8 푼크툼 무료 보상 110레벨에 획득
   źródło: UserTicket-L-a1c10p1.json :: dataList[id=82].desc
   (powtórzenie elementu 468 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-L-a1c10p3
- plik gry: `UserTicket-L-a1c10p3.json`

671. [Przedmioty, sklep i profil gracza [80] — nazwa] N사 광장
   źródło: UserTicket-L-a1c10p3.json :: dataList[id=80].name
   (powtórzenie elementu 469 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
672. [Przedmioty, sklep i profil gracza [80] — opis] 시즌 8 푼크툼 무료 보상 70레벨에 획득
   źródło: UserTicket-L-a1c10p3.json :: dataList[id=80].desc
   (powtórzenie elementu 464 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
673. [Przedmioty, sklep i profil gracza [81] — nazwa] 자살 자판기
   źródło: UserTicket-L-a1c10p3.json :: dataList[id=81].name
   (powtórzenie elementu 471 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
674. [Przedmioty, sklep i profil gracza [81] — opis] 시즌 8 푼크툼 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-L-a1c10p3.json :: dataList[id=81].desc
   (powtórzenie elementu 466 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [Przedmioty, sklep i profil gracza [82] — nazwa] 시지프 백화점
   źródło: UserTicket-L-a1c10p3.json :: dataList[id=82].name
   (powtórzenie elementu 473 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
676. [Przedmioty, sklep i profil gracza [82] — opis] 시즌 8 푼크툼 무료 보상 110레벨에 획득
   źródło: UserTicket-L-a1c10p3.json :: dataList[id=82].desc
   (powtórzenie elementu 468 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-L-a1c7p3
- plik gry: `UserTicket-L-a1c7p3.json`

677. [Przedmioty, sklep i profil gracza [38] — nazwa — tylko EN w danych gry] La Manchaland of Nightmares
   źródło: UserTicket-L-a1c7p3.json :: dataList[id=38].name
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
678. [Przedmioty, sklep i profil gracza [38] — opis — tylko EN w danych gry] Obtained at Season 5 Free Pass Level 70
   źródło: UserTicket-L-a1c7p3.json :: dataList[id=38].desc
   (powtórzenie elementu 476 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
679. [Przedmioty, sklep i profil gracza [39] — nazwa — tylko EN w danych gry] A Lighthouse in the Ruins (the Cradle)
   źródło: UserTicket-L-a1c7p3.json :: dataList[id=39].name
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
680. [Przedmioty, sklep i profil gracza [39] — opis — tylko EN w danych gry] Obtained at Season 5 Limbus Pass Level 90
   źródło: UserTicket-L-a1c7p3.json :: dataList[id=39].desc
   (powtórzenie elementu 478 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [Przedmioty, sklep i profil gracza [40] — nazwa — tylko EN w danych gry] La Manchaland of Dreams
   źródło: UserTicket-L-a1c7p3.json :: dataList[id=40].name
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [Przedmioty, sklep i profil gracza [40] — opis — tylko EN w danych gry] Obtained at Season 5 Free Pass Level 110
   źródło: UserTicket-L-a1c7p3.json :: dataList[id=40].desc
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-L-a1c8p1
- plik gry: `UserTicket-L-a1c8p1.json`

683. [Przedmioty, sklep i profil gracza [52] — nazwa — tylko EN w danych gry] Daguanyuan
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=52].name
   (powtórzenie elementu 481 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [Przedmioty, sklep i profil gracza [52] — opis — tylko EN w danych gry] Obtained at Season 6 Free Pass Level 70
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=52].desc
   (powtórzenie elementu 482 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [Przedmioty, sklep i profil gracza [53] — nazwa — tylko EN w danych gry] Kong Family Laboratory
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=53].name
   (powtórzenie elementu 483 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
686. [Przedmioty, sklep i profil gracza [53] — opis — tylko EN w danych gry] Obtained at Season 6 Limbus Pass Level 90
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=53].desc
   (powtórzenie elementu 484 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
687. [Przedmioty, sklep i profil gracza [54] — nazwa — tylko EN w danych gry] Greeting Path to Tiekan Temple
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=54].name
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
688. [Przedmioty, sklep i profil gracza [54] — opis — tylko EN w danych gry] Obtained at Season 6 Free Pass Level 110
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=54].desc
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
689. [Przedmioty, sklep i profil gracza [55] — nazwa — tylko EN w danych gry] L Corp. Central Command Team
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=55].name
   (powtórzenie elementu 487 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
690. [Przedmioty, sklep i profil gracza [55] — opis — tylko EN w danych gry] Obtained from the 6th Walpurgis Night event
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=55].desc
   (powtórzenie elementu 189 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [Przedmioty, sklep i profil gracza [56] — nazwa — tylko EN w danych gry] Spring Cultivation
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=56].name
   (powtórzenie elementu 190 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
692. [Przedmioty, sklep i profil gracza [56] — opis — tylko EN w danych gry] Obtained from the 'Spring Cultivation' event
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=56].desc
   (powtórzenie elementu 191 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
693. [Przedmioty, sklep i profil gracza [57] — nazwa — tylko EN w danych gry] Spring Cultivation - Special Ticket
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=57].name
   (powtórzenie elementu 491 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
694. [Przedmioty, sklep i profil gracza [57] — opis — tylko EN w danych gry] Obtained from the 'Spring Cultivation' event
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=57].desc
   (powtórzenie elementu 191 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
695. [Przedmioty, sklep i profil gracza [60] — nazwa — tylko EN w danych gry] Pilgrimage of Compassion
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=60].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
696. [Przedmioty, sklep i profil gracza [60] — opis — tylko EN w danych gry] Obtained from the Pilgrimage of Compassion event
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=60].desc
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
697. [Przedmioty, sklep i profil gracza [61] — nazwa — tylko EN w danych gry] Pilgrimage of Compassion - Special Ticket
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=61].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
698. [Przedmioty, sklep i profil gracza [61] — opis — tylko EN w danych gry] Obtained from the Pilgrimage of Compassion event
   źródło: UserTicket-L-a1c8p1.json :: dataList[id=61].desc
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-L-a1c9p1
- plik gry: `UserTicket-L-a1c9p1.json`

699. [Przedmioty, sklep i profil gracza [64] — nazwa] 습격
   źródło: UserTicket-L-a1c9p1.json :: dataList[id=64].name
   (powtórzenie elementu 497 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
700. [Przedmioty, sklep i profil gracza [64] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 무료 보상 70레벨에 획득
   źródło: UserTicket-L-a1c9p1.json :: dataList[id=64].desc
   (powtórzenie elementu 498 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
701. [Przedmioty, sklep i profil gracza [65] — nazwa] 거미집
   źródło: UserTicket-L-a1c9p1.json :: dataList[id=65].name
   (powtórzenie elementu 499 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
702. [Przedmioty, sklep i profil gracza [65] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-L-a1c9p1.json :: dataList[id=65].desc
   (powtórzenie elementu 500 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
703. [Przedmioty, sklep i profil gracza [66] — nazwa] 밤하늘 영사기 아래
   źródło: UserTicket-L-a1c9p1.json :: dataList[id=66].name
   (powtórzenie elementu 501 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
704. [Przedmioty, sklep i profil gracza [66] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 무료 보상 110레벨에 획득
   źródło: UserTicket-L-a1c9p1.json :: dataList[id=66].desc
   (powtórzenie elementu 502 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-L
- plik gry: `UserTicket-L.json`

705. [Przedmioty, sklep i profil gracza [-1] — nazwa] 림버스 컴퍼니
   źródło: UserTicket-L.json :: dataList[id=-1].name
   (powtórzenie elementu 503 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
706. [Przedmioty, sklep i profil gracza [-1] — opis] 기본
   źródło: UserTicket-L.json :: dataList[id=-1].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
707. [Przedmioty, sklep i profil gracza [1] — nazwa] 죄악 : 분노
   źródło: UserTicket-L.json :: dataList[id=1].name
   (powtórzenie elementu 505 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
708. [Przedmioty, sklep i profil gracza [1] — opis] 기본
   źródło: UserTicket-L.json :: dataList[id=1].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [Przedmioty, sklep i profil gracza [2] — nazwa] 죄악 : 색욕
   źródło: UserTicket-L.json :: dataList[id=2].name
   (powtórzenie elementu 507 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
710. [Przedmioty, sklep i profil gracza [2] — opis] 기본
   źródło: UserTicket-L.json :: dataList[id=2].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
711. [Przedmioty, sklep i profil gracza [3] — nazwa] 죄악 : 나태
   źródło: UserTicket-L.json :: dataList[id=3].name
   (powtórzenie elementu 509 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
712. [Przedmioty, sklep i profil gracza [3] — opis] 기본
   źródło: UserTicket-L.json :: dataList[id=3].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [Przedmioty, sklep i profil gracza [4] — nazwa] 죄악 : 탐식
   źródło: UserTicket-L.json :: dataList[id=4].name
   (powtórzenie elementu 511 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
714. [Przedmioty, sklep i profil gracza [4] — opis] 기본
   źródło: UserTicket-L.json :: dataList[id=4].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
715. [Przedmioty, sklep i profil gracza [5] — nazwa] 죄악 : 우울
   źródło: UserTicket-L.json :: dataList[id=5].name
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
716. [Przedmioty, sklep i profil gracza [5] — opis] 기본
   źródło: UserTicket-L.json :: dataList[id=5].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
717. [Przedmioty, sklep i profil gracza [6] — nazwa] 죄악 : 오만
   źródło: UserTicket-L.json :: dataList[id=6].name
   (powtórzenie elementu 515 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
718. [Przedmioty, sklep i profil gracza [6] — opis] 기본
   źródło: UserTicket-L.json :: dataList[id=6].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
719. [Przedmioty, sklep i profil gracza [7] — nazwa] 죄악 : 질투
   źródło: UserTicket-L.json :: dataList[id=7].name
   (powtórzenie elementu 517 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
720. [Przedmioty, sklep i profil gracza [7] — opis] 기본
   źródło: UserTicket-L.json :: dataList[id=7].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
721. [Przedmioty, sklep i profil gracza [8] — nazwa] K사의 눈물
   źródło: UserTicket-L.json :: dataList[id=8].name
   (powtórzenie elementu 519 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
722. [Przedmioty, sklep i profil gracza [8] — opis] 시즌 2 레미니센스 무료 보상 40레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=8].desc
   (powtórzenie elementu 520 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
723. [Przedmioty, sklep i profil gracza [9] — nazwa] 비 오는 날
   źródło: UserTicket-L.json :: dataList[id=9].name
   (powtórzenie elementu 521 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
724. [Przedmioty, sklep i profil gracza [9] — opis] 시즌 2 레미니센스 림버스 패스 보상 45레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=9].desc
   (powtórzenie elementu 522 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
725. [Przedmioty, sklep i profil gracza [10] — nazwa] 동백
   źródło: UserTicket-L.json :: dataList[id=10].name
   (powtórzenie elementu 523 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
726. [Przedmioty, sklep i profil gracza [10] — opis] 시즌 2 레미니센스 무료 보상 55레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=10].desc
   (powtórzenie elementu 524 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
727. [Przedmioty, sklep i profil gracza [11] — nazwa] 우.미.다
   źródło: UserTicket-L.json :: dataList[id=11].name
   (powtórzenie elementu 525 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
728. [Przedmioty, sklep i profil gracza [11] — opis] 우.미.다 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=11].desc
   (powtórzenie elementu 526 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
729. [Przedmioty, sklep i profil gracza [12] — nazwa] 2호선
   źródło: UserTicket-L.json :: dataList[id=12].name
   (powtórzenie elementu 527 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [Przedmioty, sklep i profil gracza [12] — opis] 순환 횟수 5 이상으로 2호선 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=12].desc
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
731. [Przedmioty, sklep i profil gracza [13] — nazwa] 2호선 : 뫼비우스
   źródło: UserTicket-L.json :: dataList[id=13].name
   (powtórzenie elementu 529 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
732. [Przedmioty, sklep i profil gracza [13] — opis] 시즌 2 레미니센스 기간 내에 순환 횟수 5 이상, 누적 턴 수 200턴 이하로 2호선 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=13].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
733. [Przedmioty, sklep i profil gracza [14] — nazwa] 2호선 : 뫼비우스 II
   źródło: UserTicket-L.json :: dataList[id=14].name
   (powtórzenie elementu 531 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
734. [Przedmioty, sklep i profil gracza [14] — opis] 시즌 2 레미니센스 기간 내에 순환 횟수 5 이상, 누적 턴 수 150턴 이하로 거울굴절철도 2호선 클리어 시 획득 (단, 23/09/15 20:15 (KST) 이후에 새롭게 시작한 기록을 기준으로 함)
   źródło: UserTicket-L.json :: dataList[id=14].desc
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [Przedmioty, sklep i profil gracza [15] — nazwa] 항구 컨테이너
   źródło: UserTicket-L.json :: dataList[id=15].name
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
736. [Przedmioty, sklep i profil gracza [15] — opis] 시즌 3 본 보야지 무료 보상 70레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=15].desc
   (powtórzenie elementu 534 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
737. [Przedmioty, sklep i profil gracza [16] — nazwa] 폭풍우 속 선상
   źródło: UserTicket-L.json :: dataList[id=16].name
   (powtórzenie elementu 535 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
738. [Przedmioty, sklep i profil gracza [16] — opis] 시즌 3 본 보야지 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=16].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
739. [Przedmioty, sklep i profil gracza [17] — nazwa] 피쿼드타운
   źródło: UserTicket-L.json :: dataList[id=17].name
   (powtórzenie elementu 537 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
740. [Przedmioty, sklep i profil gracza [17] — opis] 시즌 3 본 보야지 무료 보상 110레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=17].desc
   (powtórzenie elementu 538 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
741. [Przedmioty, sklep i profil gracza [18] — nazwa] 메리 크리스마스
   źródło: UserTicket-L.json :: dataList[id=18].name
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
742. [Przedmioty, sklep i profil gracza [18] — opis] 20번구의 기적 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=18].desc
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
743. [Przedmioty, sklep i profil gracza [19] — nazwa] 메리 크리스마스 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=19].name
   (powtórzenie elementu 541 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
744. [Przedmioty, sklep i profil gracza [19] — opis] 20번구의 기적 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=19].desc
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
745. [Przedmioty, sklep i profil gracza [20] — nazwa] 로보토미 지휘팀
   źródło: UserTicket-L.json :: dataList[id=20].name
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
746. [Przedmioty, sklep i profil gracza [20] — opis] 제2회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=20].desc
   (powtórzenie elementu 544 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
747. [Przedmioty, sklep i profil gracza [21] — nazwa] 3호선
   źródło: UserTicket-L.json :: dataList[id=21].name
   (powtórzenie elementu 545 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
748. [Przedmioty, sklep i profil gracza [21] — opis] 거울굴절철도 3호선 종착역 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=21].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
749. [Przedmioty, sklep i profil gracza [22] — nazwa] 3호선 : MirrorClock OrangeRoad
   źródło: UserTicket-L.json :: dataList[id=22].name
   (powtórzenie elementu 547 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
750. [Przedmioty, sklep i profil gracza [22] — opis] 시즌 3 본 보야지 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 3호선 종착역 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=22].desc
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
751. [Przedmioty, sklep i profil gracza [23] — nazwa] 육참골단
   źródło: UserTicket-L.json :: dataList[id=23].name
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [Przedmioty, sklep i profil gracza [23] — opis] 육참골단 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=23].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
753. [Przedmioty, sklep i profil gracza [24] — nazwa] 육참골단 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=24].name
   (powtórzenie elementu 551 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
754. [Przedmioty, sklep i profil gracza [24] — opis] 육참골단 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=24].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
755. [Przedmioty, sklep i profil gracza [25] — nazwa] 1st Birthday
   źródło: UserTicket-L.json :: dataList[id=25].name
   (powtórzenie elementu 553 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
756. [Przedmioty, sklep i profil gracza [25] — opis] 1주년 기념 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=25].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
757. [Przedmioty, sklep i profil gracza [26] — nazwa] 폭풍의 언덕
   źródło: UserTicket-L.json :: dataList[id=26].name
   (powtórzenie elementu 555 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
758. [Przedmioty, sklep i profil gracza [26] — opis] 시즌 4 클리어 올 캐시 무료 보상 70레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=26].desc
   (powtórzenie elementu 556 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
759. [Przedmioty, sklep i profil gracza [27] — nazwa] 지하 실험실
   źródło: UserTicket-L.json :: dataList[id=27].name
   (powtórzenie elementu 557 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
760. [Przedmioty, sklep i profil gracza [27] — opis] 시즌 4 클리어 올 캐시 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=27].desc
   (powtórzenie elementu 558 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
761. [Przedmioty, sklep i profil gracza [28] — nazwa] 누군가 두드리는 유리창
   źródło: UserTicket-L.json :: dataList[id=28].name
   (powtórzenie elementu 559 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
762. [Przedmioty, sklep i profil gracza [28] — opis] 시즌 4 클리어 올 캐시 무료 보상 110레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=28].desc
   (powtórzenie elementu 560 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
763. [Przedmioty, sklep i profil gracza [29] — nazwa] 라이브러리 오브 루이나
   źródło: UserTicket-L.json :: dataList[id=29].name
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
764. [Przedmioty, sklep i profil gracza [29] — opis] 라이브러리 오브 루이나 구매 특전 쿠폰 등록 시 획득
   źródło: UserTicket-L.json :: dataList[id=29].desc
   (powtórzenie elementu 267 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
765. [Przedmioty, sklep i profil gracza [30] — nazwa] 새벽 사무소
   źródło: UserTicket-L.json :: dataList[id=30].name
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
766. [Przedmioty, sklep i profil gracza [30] — opis] 제3회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=30].desc
   (powtórzenie elementu 564 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
767. [Przedmioty, sklep i profil gracza [31] — nazwa] 시간살인시간
   źródło: UserTicket-L.json :: dataList[id=31].name
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
768. [Przedmioty, sklep i profil gracza [31] — opis] 시간살인시간 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=31].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
769. [Przedmioty, sklep i profil gracza [32] — nazwa] 시간살인시간 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=32].name
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
770. [Przedmioty, sklep i profil gracza [32] — opis] 시간살인시간 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=32].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
771. [Przedmioty, sklep i profil gracza [33] — nazwa] 4호선
   źródło: UserTicket-L.json :: dataList[id=33].name
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
772. [Przedmioty, sklep i profil gracza [33] — opis] 거울굴절철도 4호선 제 4 구간 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=33].desc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
773. [Przedmioty, sklep i profil gracza [34] — nazwa] 4호선 : Masquerade
   źródło: UserTicket-L.json :: dataList[id=34].name
   (powtórzenie elementu 571 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
774. [Przedmioty, sklep i profil gracza [34] — opis] 시즌 4 클리어 올 캐시 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 4호선 제 4 구간 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=34].desc
   (powtórzenie elementu 277 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
775. [Przedmioty, sklep i profil gracza [35] — nazwa] 워프특급 살인사건
   źródło: UserTicket-L.json :: dataList[id=35].name
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
776. [Przedmioty, sklep i profil gracza [35] — opis] 워프특급 살인사건 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=35].desc
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
777. [Przedmioty, sklep i profil gracza [36] — nazwa] 워프특급 살인사건 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=36].name
   (powtórzenie elementu 575 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
778. [Przedmioty, sklep i profil gracza [36] — opis] 워프특급 살인사건 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=36].desc
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
779. [Przedmioty, sklep i profil gracza [37] — nazwa] 로보토미 교육팀
   źródło: UserTicket-L.json :: dataList[id=37].name
   (powtórzenie elementu 577 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
780. [Przedmioty, sklep i profil gracza [37] — opis] 제4회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=37].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
781. [Przedmioty, sklep i profil gracza [41] — nazwa] 마침표 사무소
   źródło: UserTicket-L.json :: dataList[id=41].name
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
782. [Przedmioty, sklep i profil gracza [41] — opis] 제5회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=41].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
783. [Przedmioty, sklep i profil gracza [42] — nazwa] LCB 정기검진
   źródło: UserTicket-L.json :: dataList[id=42].name
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
784. [Przedmioty, sklep i profil gracza [42] — opis] LCB 정기검진 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=42].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
785. [Przedmioty, sklep i profil gracza [43] — nazwa] LCB 정기검진 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=43].name
   (powtórzenie elementu 583 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
786. [Przedmioty, sklep i profil gracza [43] — opis] LCB 정기검진 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=43].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
787. [Przedmioty, sklep i profil gracza [44] — nazwa] 5호선
   źródło: UserTicket-L.json :: dataList[id=44].name
   (powtórzenie elementu 585 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
788. [Przedmioty, sklep i profil gracza [44] — opis] 거울굴절철도 5호선 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=44].desc
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
789. [Przedmioty, sklep i profil gracza [45] — nazwa] 5호선 : Merry Go Round
   źródło: UserTicket-L.json :: dataList[id=45].name
   (powtórzenie elementu 587 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Przedmioty, sklep i profil gracza [45] — opis] 시즌 5 오블리비언 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 5호선 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=45].desc
   (powtórzenie elementu 293 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
791. [Przedmioty, sklep i profil gracza [48] — nazwa] 2nd Anniversary
   źródło: UserTicket-L.json :: dataList[id=48].name
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
792. [Przedmioty, sklep i profil gracza [48] — opis] 2주년 기념 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=48].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
793. [Przedmioty, sklep i profil gracza [49] — nazwa] 2nd Anniversary (Special)
   źródło: UserTicket-L.json :: dataList[id=49].name
   (powtórzenie elementu 591 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
794. [Przedmioty, sklep i profil gracza [49] — opis] 2주년 기념 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=49].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
795. [Przedmioty, sklep i profil gracza [46] — nazwa] 꿈결의 거울
   źródło: UserTicket-L.json :: dataList[id=46].name
   (powtórzenie elementu 593 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
796. [Przedmioty, sklep i profil gracza [46] — opis] 꿈결의 거울 업적 보상으로 획득
   źródło: UserTicket-L.json :: dataList[id=46].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
797. [Przedmioty, sklep i profil gracza [47] — nazwa] 꿈결의 거울 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=47].name
   (powtórzenie elementu 595 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
798. [Przedmioty, sklep i profil gracza [47] — opis] 꿈결의 거울 업적 보상으로 획득
   źródło: UserTicket-L.json :: dataList[id=47].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
799. [Przedmioty, sklep i profil gracza [50] — nazwa] 심야청소
   źródło: UserTicket-L.json :: dataList[id=50].name
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
800. [Przedmioty, sklep i profil gracza [50] — opis] 심야청소 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=50].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
801. [Przedmioty, sklep i profil gracza [51] — nazwa] 심야청소 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=51].name
   (powtórzenie elementu 599 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
802. [Przedmioty, sklep i profil gracza [51] — opis] 심야청소 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=51].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
803. [Przedmioty, sklep i profil gracza [58] — nazwa] 영생의 거울
   źródło: UserTicket-L.json :: dataList[id=58].name
   (powtórzenie elementu 601 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
804. [Przedmioty, sklep i profil gracza [58] — opis] 영생의 거울 업적 보상으로 획득
   źródło: UserTicket-L.json :: dataList[id=58].desc
   (powtórzenie elementu 602 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
805. [Przedmioty, sklep i profil gracza [59] — nazwa] 영생의 거울 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=59].name
   (powtórzenie elementu 603 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
806. [Przedmioty, sklep i profil gracza [59] — opis] 영생의 거울 업적 보상으로 획득
   źródło: UserTicket-L.json :: dataList[id=59].desc
   (powtórzenie elementu 602 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
807. [Przedmioty, sklep i profil gracza [38] — nazwa] 악몽의 라만차랜드
   źródło: UserTicket-L.json :: dataList[id=38].name
   (powtórzenie elementu 605 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
808. [Przedmioty, sklep i profil gracza [38] — opis] 시즌 5 오블리비언 무료 보상 70레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=38].desc
   (powtórzenie elementu 606 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
809. [Przedmioty, sklep i profil gracza [39] — nazwa] 유적 어딘가의 등대 (요람)
   źródło: UserTicket-L.json :: dataList[id=39].name
   (powtórzenie elementu 607 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
810. [Przedmioty, sklep i profil gracza [39] — opis] 시즌 5 오블리비언 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=39].desc
   (powtórzenie elementu 608 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
811. [Przedmioty, sklep i profil gracza [40] — nazwa] 꿈의 라만차랜드
   źródło: UserTicket-L.json :: dataList[id=40].name
   (powtórzenie elementu 609 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
812. [Przedmioty, sklep i profil gracza [40] — opis] 시즌 5 오블리비언 무료 보상 110레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=40].desc
   (powtórzenie elementu 610 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
813. [Przedmioty, sklep i profil gracza [52] — nazwa] 대관원
   źródło: UserTicket-L.json :: dataList[id=52].name
   (powtórzenie elementu 611 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
814. [Przedmioty, sklep i profil gracza [52] — opis] 시즌 6 장화인 무료 보상 70레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=52].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
815. [Przedmioty, sklep i profil gracza [53] — nazwa] 공가의 연구소
   źródło: UserTicket-L.json :: dataList[id=53].name
   (powtórzenie elementu 613 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
816. [Przedmioty, sklep i profil gracza [53] — opis] 시즌 6 장화인 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=53].desc
   (powtórzenie elementu 614 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
817. [Przedmioty, sklep i profil gracza [54] — nazwa] 철함사로 문안인사 가는 길
   źródło: UserTicket-L.json :: dataList[id=54].name
   (powtórzenie elementu 615 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
818. [Przedmioty, sklep i profil gracza [54] — opis] 시즌 6 장화인 무료 보상 110레벨에 획득
   źródło: UserTicket-L.json :: dataList[id=54].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
819. [Przedmioty, sklep i profil gracza [55] — nazwa] 로보토미 중앙본부팀
   źródło: UserTicket-L.json :: dataList[id=55].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
820. [Przedmioty, sklep i profil gracza [55] — opis] 제6회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=55].desc
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
821. [Przedmioty, sklep i profil gracza [56] — nazwa] 절차탁춘
   źródło: UserTicket-L.json :: dataList[id=56].name
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
822. [Przedmioty, sklep i profil gracza [56] — opis] 절차탁춘 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=56].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
823. [Przedmioty, sklep i profil gracza [57] — nazwa] 절차탁춘 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=57].name
   (powtórzenie elementu 621 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
824. [Przedmioty, sklep i profil gracza [57] — opis] 절차탁춘 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=57].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
825. [Przedmioty, sklep i profil gracza [60] — nazwa] 선의의 순례
   źródło: UserTicket-L.json :: dataList[id=60].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
826. [Przedmioty, sklep i profil gracza [60] — opis] 선의의 순례 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=60].desc
   (powtórzenie elementu 335 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
827. [Przedmioty, sklep i profil gracza [61] — nazwa] 선의의 순례 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=61].name
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
828. [Przedmioty, sklep i profil gracza [61] — opis] 선의의 순례 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=61].desc
   (powtórzenie elementu 335 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
829. [Przedmioty, sklep i profil gracza [62] — nazwa] 어느 도서관의 일반적인 초대
   źródło: UserTicket-L.json :: dataList[id=62].name
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
830. [Przedmioty, sklep i profil gracza [62] — opis] 제7회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=62].desc
   (powtórzenie elementu 339 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
831. [Przedmioty, sklep i profil gracza [63] — nazwa] 1호선 BokGak : Madness
   źródło: UserTicket-L.json :: dataList[id=63].name
   (powtórzenie elementu 629 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
832. [Przedmioty, sklep i profil gracza [63] — opis] 거울굴절철도 1호선 BokGak 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=63].desc
   (powtórzenie elementu 630 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
833. [Przedmioty, sklep i profil gracza [67] — nazwa] 3rd Anniversary
   źródło: UserTicket-L.json :: dataList[id=67].name
   (powtórzenie elementu 631 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
834. [Przedmioty, sklep i profil gracza [67] — opis] 3주년 기념 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=67].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
835. [Przedmioty, sklep i profil gracza [68] — nazwa] 3rd Anniversary (Special)
   źródło: UserTicket-L.json :: dataList[id=68].name
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
836. [Przedmioty, sklep i profil gracza [68] — opis] 3주년 기념 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=68].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
837. [Przedmioty, sklep i profil gracza [69] — nazwa] 로보토미 복지팀
   źródło: UserTicket-L.json :: dataList[id=69].name
   (powtórzenie elementu 635 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
838. [Przedmioty, sklep i profil gracza [69] — opis] 제8회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=69].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
839. [Przedmioty, sklep i profil gracza [70] — nazwa] 이름과 거미의 거울
   źródło: UserTicket-L.json :: dataList[id=70].name
   (powtórzenie elementu 637 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
840. [Przedmioty, sklep i profil gracza [70] — opis] 이름과 거미의 거울 업적 보상으로 획득
   źródło: UserTicket-L.json :: dataList[id=70].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
841. [Przedmioty, sklep i profil gracza [71] — nazwa] 이름과 거미의 거울 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=71].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
842. [Przedmioty, sklep i profil gracza [71] — opis] 이름과 거미의 거울 업적 보상으로 획득
   źródło: UserTicket-L.json :: dataList[id=71].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Przedmioty, sklep i profil gracza [72] — nazwa] 타래 엮기
   źródło: UserTicket-L.json :: dataList[id=72].name
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
844. [Przedmioty, sklep i profil gracza [72] — opis] 타래 엮기 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=72].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
845. [Przedmioty, sklep i profil gracza [73] — nazwa] 타래 엮기 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=73].name
   (powtórzenie elementu 643 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
846. [Przedmioty, sklep i profil gracza [73] — opis] 타래 엮기 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=73].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
847. [Przedmioty, sklep i profil gracza [74] — nazwa] 6호선
   źródło: UserTicket-L.json :: dataList[id=74].name
   (powtórzenie elementu 645 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
848. [Przedmioty, sklep i profil gracza [74] — opis] 거울굴절철도 6호선 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=74].desc
   (powtórzenie elementu 365 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
849. [Przedmioty, sklep i profil gracza [75] — nazwa] 6호선 : Maru no Uchi no Sanzu no Kawa
   źródło: UserTicket-L.json :: dataList[id=75].name
   (powtórzenie elementu 647 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
850. [Przedmioty, sklep i profil gracza [75] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 기간 내에 누적 턴 수 111턴 이하로 거울굴절철도 6호선 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=75].desc
   (powtórzenie elementu 367 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
851. [Przedmioty, sklep i profil gracza [76] — nazwa] 경험기억
   źródło: UserTicket-L.json :: dataList[id=76].name
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
852. [Przedmioty, sklep i profil gracza [76] — opis] 경험기억 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=76].desc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
853. [Przedmioty, sklep i profil gracza [77] — nazwa] 경험기억 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=77].name
   (powtórzenie elementu 651 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
854. [Przedmioty, sklep i profil gracza [77] — opis] 경험기억 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=77].desc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
855. [Przedmioty, sklep i profil gracza [78] — nazwa] 새벽녘의 해결사
   źródło: UserTicket-L.json :: dataList[id=78].name
   (powtórzenie elementu 372 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
856. [Przedmioty, sklep i profil gracza [78] — opis] 제9회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=78].desc
   (powtórzenie elementu 373 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
857. [Przedmioty, sklep i profil gracza [79] — nazwa] 2호선 BokGak : Möbius
   źródło: UserTicket-L.json :: dataList[id=79].name
   (powtórzenie elementu 655 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
858. [Przedmioty, sklep i profil gracza [79] — opis] 거울굴절철도 2호선 BokGak 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=79].desc
   (powtórzenie elementu 656 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
859. [Przedmioty, sklep i profil gracza [83] — nazwa] 삽시호
   źródło: UserTicket-L.json :: dataList[id=83].name
   (powtórzenie elementu 382 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
860. [Przedmioty, sklep i profil gracza [83] — opis] 사영전투][투전영사 - 삽시호 Hard 난이도 클리어 시 획득
   źródło: UserTicket-L.json :: dataList[id=83].desc
   (powtórzenie elementu 658 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
861. [Przedmioty, sklep i profil gracza [84] — nazwa] 시지프의 거울
   źródło: UserTicket-L.json :: dataList[id=84].name
   (powtórzenie elementu 659 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
862. [Przedmioty, sklep i profil gracza [84] — opis] 시지프의 거울 업적 보상으로 획득
   źródło: UserTicket-L.json :: dataList[id=84].desc
   (powtórzenie elementu 660 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
863. [Przedmioty, sklep i profil gracza [85] — nazwa] 시지프의 거울 - 특별 티켓
   źródło: UserTicket-L.json :: dataList[id=85].name
   (powtórzenie elementu 661 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
864. [Przedmioty, sklep i profil gracza [85] — opis] 시지프의 거울 업적 보상으로 획득
   źródło: UserTicket-L.json :: dataList[id=85].desc
   (powtórzenie elementu 660 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
865. [Przedmioty, sklep i profil gracza [86] — nazwa] 쐐기 사무소
   źródło: UserTicket-L.json :: dataList[id=86].name
   (powtórzenie elementu 390 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
866. [Przedmioty, sklep i profil gracza [86] — opis] 제10회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-L.json :: dataList[id=86].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-R-a1c10p1
- plik gry: `UserTicket-R-a1c10p1.json`

867. [Przedmioty, sklep i profil gracza [80] — nazwa] ???
   źródło: UserTicket-R-a1c10p1.json :: dataList[id=80].name
   (powtórzenie elementu 463 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
868. [Przedmioty, sklep i profil gracza [80] — opis] 시즌 8 푼크툼 무료 보상 70레벨에 획득
   źródło: UserTicket-R-a1c10p1.json :: dataList[id=80].desc
   (powtórzenie elementu 464 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
869. [Przedmioty, sklep i profil gracza [81] — nazwa] ???
   źródło: UserTicket-R-a1c10p1.json :: dataList[id=81].name
   (powtórzenie elementu 463 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
870. [Przedmioty, sklep i profil gracza [81] — opis] 시즌 8 푼크툼 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-R-a1c10p1.json :: dataList[id=81].desc
   (powtórzenie elementu 466 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
871. [Przedmioty, sklep i profil gracza [82] — nazwa] ???
   źródło: UserTicket-R-a1c10p1.json :: dataList[id=82].name
   (powtórzenie elementu 463 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
872. [Przedmioty, sklep i profil gracza [82] — opis] 시즌 8 푼크툼 무료 보상 110레벨에 획득
   źródło: UserTicket-R-a1c10p1.json :: dataList[id=82].desc
   (powtórzenie elementu 468 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-R-a1c10p3
- plik gry: `UserTicket-R-a1c10p3.json`

873. [Przedmioty, sklep i profil gracza [80] — nazwa] N사 광장
   źródło: UserTicket-R-a1c10p3.json :: dataList[id=80].name
   (powtórzenie elementu 469 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
874. [Przedmioty, sklep i profil gracza [80] — opis] 시즌 8 푼크툼 무료 보상 70레벨에 획득
   źródło: UserTicket-R-a1c10p3.json :: dataList[id=80].desc
   (powtórzenie elementu 464 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
875. [Przedmioty, sklep i profil gracza [81] — nazwa] 자살 자판기
   źródło: UserTicket-R-a1c10p3.json :: dataList[id=81].name
   (powtórzenie elementu 471 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
876. [Przedmioty, sklep i profil gracza [81] — opis] 시즌 8 푼크툼 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-R-a1c10p3.json :: dataList[id=81].desc
   (powtórzenie elementu 466 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
877. [Przedmioty, sklep i profil gracza [82] — nazwa] 시지프 백화점
   źródło: UserTicket-R-a1c10p3.json :: dataList[id=82].name
   (powtórzenie elementu 473 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
878. [Przedmioty, sklep i profil gracza [82] — opis] 시즌 8 푼크툼 무료 보상 110레벨에 획득
   źródło: UserTicket-R-a1c10p3.json :: dataList[id=82].desc
   (powtórzenie elementu 468 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-R-a1c7p3
- plik gry: `UserTicket-R-a1c7p3.json`

879. [Przedmioty, sklep i profil gracza [38] — nazwa — tylko EN w danych gry] La Manchaland of Nightmares
   źródło: UserTicket-R-a1c7p3.json :: dataList[id=38].name
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
880. [Przedmioty, sklep i profil gracza [38] — opis — tylko EN w danych gry] Obtained at Season 5 Free Pass Level 70
   źródło: UserTicket-R-a1c7p3.json :: dataList[id=38].desc
   (powtórzenie elementu 476 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
881. [Przedmioty, sklep i profil gracza [39] — nazwa — tylko EN w danych gry] A Lighthouse in the Ruins (the Cradle)
   źródło: UserTicket-R-a1c7p3.json :: dataList[id=39].name
   (powtórzenie elementu 477 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
882. [Przedmioty, sklep i profil gracza [39] — opis — tylko EN w danych gry] Obtained at Season 5 Limbus Pass Level 90
   źródło: UserTicket-R-a1c7p3.json :: dataList[id=39].desc
   (powtórzenie elementu 478 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
883. [Przedmioty, sklep i profil gracza [40] — nazwa — tylko EN w danych gry] La Manchaland of Dreams
   źródło: UserTicket-R-a1c7p3.json :: dataList[id=40].name
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
884. [Przedmioty, sklep i profil gracza [40] — opis — tylko EN w danych gry] Obtained at Season 5 Free Pass Level 110
   źródło: UserTicket-R-a1c7p3.json :: dataList[id=40].desc
   (powtórzenie elementu 480 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-R-a1c8p1
- plik gry: `UserTicket-R-a1c8p1.json`

885. [Przedmioty, sklep i profil gracza [52] — nazwa — tylko EN w danych gry] Daguanyuan
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=52].name
   (powtórzenie elementu 481 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
886. [Przedmioty, sklep i profil gracza [52] — opis — tylko EN w danych gry] Obtained at Season 6 Free Pass Level 70
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=52].desc
   (powtórzenie elementu 482 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
887. [Przedmioty, sklep i profil gracza [53] — nazwa — tylko EN w danych gry] Kong Family Laboratory
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=53].name
   (powtórzenie elementu 483 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
888. [Przedmioty, sklep i profil gracza [53] — opis — tylko EN w danych gry] Obtained at Season 6 Limbus Pass Level 90
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=53].desc
   (powtórzenie elementu 484 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
889. [Przedmioty, sklep i profil gracza [54] — nazwa — tylko EN w danych gry] Greeting Path to Tiekan Temple
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=54].name
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
890. [Przedmioty, sklep i profil gracza [54] — opis — tylko EN w danych gry] Obtained at Season 6 Free Pass Level 110
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=54].desc
   (powtórzenie elementu 486 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
891. [Przedmioty, sklep i profil gracza [55] — nazwa — tylko EN w danych gry] L Corp. Central Command Team
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=55].name
   (powtórzenie elementu 487 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
892. [Przedmioty, sklep i profil gracza [55] — opis — tylko EN w danych gry] Obtained from the 6th Walpurgis Night event
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=55].desc
   (powtórzenie elementu 189 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
893. [Przedmioty, sklep i profil gracza [56] — nazwa — tylko EN w danych gry] Spring Cultivation
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=56].name
   (powtórzenie elementu 190 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
894. [Przedmioty, sklep i profil gracza [56] — opis — tylko EN w danych gry] Obtained from the 'Spring Cultivation' event
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=56].desc
   (powtórzenie elementu 191 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
895. [Przedmioty, sklep i profil gracza [57] — nazwa — tylko EN w danych gry] Spring Cultivation - Special Ticket
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=57].name
   (powtórzenie elementu 491 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
896. [Przedmioty, sklep i profil gracza [57] — opis — tylko EN w danych gry] Obtained from the 'Spring Cultivation' event
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=57].desc
   (powtórzenie elementu 191 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
897. [Przedmioty, sklep i profil gracza [60] — nazwa — tylko EN w danych gry] Pilgrimage of Compassion
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=60].name
   (powtórzenie elementu 194 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
898. [Przedmioty, sklep i profil gracza [60] — opis — tylko EN w danych gry] Obtained from the Pilgrimage of Compassion event
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=60].desc
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
899. [Przedmioty, sklep i profil gracza [61] — nazwa — tylko EN w danych gry] Pilgrimage of Compassion - Special Ticket
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=61].name
   (powtórzenie elementu 495 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
900. [Przedmioty, sklep i profil gracza [61] — opis — tylko EN w danych gry] Obtained from the Pilgrimage of Compassion event
   źródło: UserTicket-R-a1c8p1.json :: dataList[id=61].desc
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-R-a1c9p1
- plik gry: `UserTicket-R-a1c9p1.json`

901. [Przedmioty, sklep i profil gracza [64] — nazwa] 습격
   źródło: UserTicket-R-a1c9p1.json :: dataList[id=64].name
   (powtórzenie elementu 497 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
902. [Przedmioty, sklep i profil gracza [64] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 무료 보상 70레벨에 획득
   źródło: UserTicket-R-a1c9p1.json :: dataList[id=64].desc
   (powtórzenie elementu 498 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
903. [Przedmioty, sklep i profil gracza [65] — nazwa] 거미집
   źródło: UserTicket-R-a1c9p1.json :: dataList[id=65].name
   (powtórzenie elementu 499 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
904. [Przedmioty, sklep i profil gracza [65] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-R-a1c9p1.json :: dataList[id=65].desc
   (powtórzenie elementu 500 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
905. [Przedmioty, sklep i profil gracza [66] — nazwa] 밤하늘 영사기 아래
   źródło: UserTicket-R-a1c9p1.json :: dataList[id=66].name
   (powtórzenie elementu 501 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
906. [Przedmioty, sklep i profil gracza [66] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 무료 보상 110레벨에 획득
   źródło: UserTicket-R-a1c9p1.json :: dataList[id=66].desc
   (powtórzenie elementu 502 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: UserTicket-R
- plik gry: `UserTicket-R.json`

907. [Przedmioty, sklep i profil gracza [-1] — nazwa] 림버스 컴퍼니
   źródło: UserTicket-R.json :: dataList[id=-1].name
   (powtórzenie elementu 503 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
908. [Przedmioty, sklep i profil gracza [-1] — opis] 기본
   źródło: UserTicket-R.json :: dataList[id=-1].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
909. [Przedmioty, sklep i profil gracza [1] — nazwa] 죄악 : 분노
   źródło: UserTicket-R.json :: dataList[id=1].name
   (powtórzenie elementu 505 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
910. [Przedmioty, sklep i profil gracza [1] — opis] 기본
   źródło: UserTicket-R.json :: dataList[id=1].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
911. [Przedmioty, sklep i profil gracza [2] — nazwa] 죄악 : 색욕
   źródło: UserTicket-R.json :: dataList[id=2].name
   (powtórzenie elementu 507 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
912. [Przedmioty, sklep i profil gracza [2] — opis] 기본
   źródło: UserTicket-R.json :: dataList[id=2].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
913. [Przedmioty, sklep i profil gracza [3] — nazwa] 죄악 : 나태
   źródło: UserTicket-R.json :: dataList[id=3].name
   (powtórzenie elementu 509 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
914. [Przedmioty, sklep i profil gracza [3] — opis] 기본
   źródło: UserTicket-R.json :: dataList[id=3].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
915. [Przedmioty, sklep i profil gracza [4] — nazwa] 죄악 : 탐식
   źródło: UserTicket-R.json :: dataList[id=4].name
   (powtórzenie elementu 511 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
916. [Przedmioty, sklep i profil gracza [4] — opis] 기본
   źródło: UserTicket-R.json :: dataList[id=4].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
917. [Przedmioty, sklep i profil gracza [5] — nazwa] 죄악 : 우울
   źródło: UserTicket-R.json :: dataList[id=5].name
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
918. [Przedmioty, sklep i profil gracza [5] — opis] 기본
   źródło: UserTicket-R.json :: dataList[id=5].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
919. [Przedmioty, sklep i profil gracza [6] — nazwa] 죄악 : 오만
   źródło: UserTicket-R.json :: dataList[id=6].name
   (powtórzenie elementu 515 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
920. [Przedmioty, sklep i profil gracza [6] — opis] 기본
   źródło: UserTicket-R.json :: dataList[id=6].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
921. [Przedmioty, sklep i profil gracza [7] — nazwa] 죄악 : 질투
   źródło: UserTicket-R.json :: dataList[id=7].name
   (powtórzenie elementu 517 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
922. [Przedmioty, sklep i profil gracza [7] — opis] 기본
   źródło: UserTicket-R.json :: dataList[id=7].desc
   (powtórzenie elementu 504 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
923. [Przedmioty, sklep i profil gracza [8] — nazwa] K사의 눈물
   źródło: UserTicket-R.json :: dataList[id=8].name
   (powtórzenie elementu 519 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
924. [Przedmioty, sklep i profil gracza [8] — opis] 시즌 2 레미니센스 무료 보상 40레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=8].desc
   (powtórzenie elementu 520 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
925. [Przedmioty, sklep i profil gracza [9] — nazwa] 비 오는 날
   źródło: UserTicket-R.json :: dataList[id=9].name
   (powtórzenie elementu 521 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
926. [Przedmioty, sklep i profil gracza [9] — opis] 시즌 2 레미니센스 림버스 패스 보상 45레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=9].desc
   (powtórzenie elementu 522 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
927. [Przedmioty, sklep i profil gracza [10] — nazwa] 동백
   źródło: UserTicket-R.json :: dataList[id=10].name
   (powtórzenie elementu 523 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
928. [Przedmioty, sklep i profil gracza [10] — opis] 시즌 2 레미니센스 무료 보상 55레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=10].desc
   (powtórzenie elementu 524 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
929. [Przedmioty, sklep i profil gracza [11] — nazwa] 우.미.다
   źródło: UserTicket-R.json :: dataList[id=11].name
   (powtórzenie elementu 525 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
930. [Przedmioty, sklep i profil gracza [11] — opis] 우.미.다 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=11].desc
   (powtórzenie elementu 526 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
931. [Przedmioty, sklep i profil gracza [12] — nazwa] 2호선
   źródło: UserTicket-R.json :: dataList[id=12].name
   (powtórzenie elementu 527 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
932. [Przedmioty, sklep i profil gracza [12] — opis] 순환 횟수 5 이상으로 2호선 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=12].desc
   (powtórzenie elementu 225 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
933. [Przedmioty, sklep i profil gracza [13] — nazwa] 2호선 : 뫼비우스
   źródło: UserTicket-R.json :: dataList[id=13].name
   (powtórzenie elementu 529 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
934. [Przedmioty, sklep i profil gracza [13] — opis] 시즌 2 레미니센스 기간 내에 순환 횟수 5 이상, 누적 턴 수 200턴 이하로 2호선 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=13].desc
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
935. [Przedmioty, sklep i profil gracza [14] — nazwa] 2호선 : 뫼비우스 II
   źródło: UserTicket-R.json :: dataList[id=14].name
   (powtórzenie elementu 531 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
936. [Przedmioty, sklep i profil gracza [14] — opis] 시즌 2 레미니센스 기간 내에 순환 횟수 5 이상, 누적 턴 수 150턴 이하로 거울굴절철도 2호선 클리어 시 획득 (단, 23/09/15 20:15 (KST) 이후에 새롭게 시작한 기록을 기준으로 함)
   źródło: UserTicket-R.json :: dataList[id=14].desc
   limit: do 240 znaków
   EN: Obtained by clearing Refraction Railway Line 2 with 5 or more Cycle Count and under 150 Total Turns before Season 2: Reminiscence ends (Must be a record made after 2023.09.15 20:15(KST))
   PL: Do zdobycia za ukończenie linii 2 z co najmniej 5 okrążeniami w maks. 150 łącznych tur przed końcem Sezonu 2: Reminiscence (liczą się tylko próby rozpoczęte po 23/09/15 20:15 (KST))
937. [Przedmioty, sklep i profil gracza [15] — nazwa] 항구 컨테이너
   źródło: UserTicket-R.json :: dataList[id=15].name
   (powtórzenie elementu 533 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
938. [Przedmioty, sklep i profil gracza [15] — opis] 시즌 3 본 보야지 무료 보상 70레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=15].desc
   (powtórzenie elementu 534 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
939. [Przedmioty, sklep i profil gracza [16] — nazwa] 폭풍우 속 선상
   źródło: UserTicket-R.json :: dataList[id=16].name
   (powtórzenie elementu 535 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
940. [Przedmioty, sklep i profil gracza [16] — opis] 시즌 3 본 보야지 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=16].desc
   (powtórzenie elementu 536 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
941. [Przedmioty, sklep i profil gracza [17] — nazwa] 피쿼드타운
   źródło: UserTicket-R.json :: dataList[id=17].name
   (powtórzenie elementu 537 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
942. [Przedmioty, sklep i profil gracza [17] — opis] 시즌 3 본 보야지 무료 보상 110레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=17].desc
   (powtórzenie elementu 538 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
943. [Przedmioty, sklep i profil gracza [18] — nazwa] 메리 크리스마스
   źródło: UserTicket-R.json :: dataList[id=18].name
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
944. [Przedmioty, sklep i profil gracza [18] — opis] 20번구의 기적 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=18].desc
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
945. [Przedmioty, sklep i profil gracza [19] — nazwa] 메리 크리스마스 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=19].name
   (powtórzenie elementu 541 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
946. [Przedmioty, sklep i profil gracza [19] — opis] 20번구의 기적 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=19].desc
   (powtórzenie elementu 540 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
947. [Przedmioty, sklep i profil gracza [20] — nazwa] 로보토미 지휘팀
   źródło: UserTicket-R.json :: dataList[id=20].name
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
948. [Przedmioty, sklep i profil gracza [20] — opis] 제2회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=20].desc
   (powtórzenie elementu 544 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
949. [Przedmioty, sklep i profil gracza [21] — nazwa] 3호선
   źródło: UserTicket-R.json :: dataList[id=21].name
   (powtórzenie elementu 545 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
950. [Przedmioty, sklep i profil gracza [21] — opis] 거울굴절철도 3호선 종착역 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=21].desc
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
951. [Przedmioty, sklep i profil gracza [22] — nazwa] 3호선 : MirrorClock OrangeRoad
   źródło: UserTicket-R.json :: dataList[id=22].name
   (powtórzenie elementu 547 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
952. [Przedmioty, sklep i profil gracza [22] — opis] 시즌 3 본 보야지 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 3호선 종착역 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=22].desc
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
953. [Przedmioty, sklep i profil gracza [23] — nazwa] 육참골단
   źródło: UserTicket-R.json :: dataList[id=23].name
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
954. [Przedmioty, sklep i profil gracza [23] — opis] 육참골단 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=23].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
955. [Przedmioty, sklep i profil gracza [24] — nazwa] 육참골단 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=24].name
   (powtórzenie elementu 551 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
956. [Przedmioty, sklep i profil gracza [24] — opis] 육참골단 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=24].desc
   (powtórzenie elementu 253 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
957. [Przedmioty, sklep i profil gracza [25] — nazwa] 1st Birthday
   źródło: UserTicket-R.json :: dataList[id=25].name
   (powtórzenie elementu 553 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
958. [Przedmioty, sklep i profil gracza [25] — opis] 1주년 기념 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=25].desc
   (powtórzenie elementu 257 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
959. [Przedmioty, sklep i profil gracza [26] — nazwa] 폭풍의 언덕
   źródło: UserTicket-R.json :: dataList[id=26].name
   (powtórzenie elementu 555 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
960. [Przedmioty, sklep i profil gracza [26] — opis] 시즌 4 클리어 올 캐시 무료 보상 70레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=26].desc
   (powtórzenie elementu 556 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
961. [Przedmioty, sklep i profil gracza [27] — nazwa] 지하 실험실
   źródło: UserTicket-R.json :: dataList[id=27].name
   (powtórzenie elementu 557 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
962. [Przedmioty, sklep i profil gracza [27] — opis] 시즌 4 클리어 올 캐시 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=27].desc
   (powtórzenie elementu 558 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
963. [Przedmioty, sklep i profil gracza [28] — nazwa] 누군가 두드리는 유리창
   źródło: UserTicket-R.json :: dataList[id=28].name
   (powtórzenie elementu 559 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
964. [Przedmioty, sklep i profil gracza [28] — opis] 시즌 4 클리어 올 캐시 무료 보상 110레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=28].desc
   (powtórzenie elementu 560 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
965. [Przedmioty, sklep i profil gracza [29] — nazwa] 라이브러리 오브 루이나
   źródło: UserTicket-R.json :: dataList[id=29].name
   (powtórzenie elementu 266 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
966. [Przedmioty, sklep i profil gracza [29] — opis] 라이브러리 오브 루이나 구매 특전 쿠폰 등록 시 획득
   źródło: UserTicket-R.json :: dataList[id=29].desc
   (powtórzenie elementu 267 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
967. [Przedmioty, sklep i profil gracza [30] — nazwa] 새벽 사무소
   źródło: UserTicket-R.json :: dataList[id=30].name
   (powtórzenie elementu 268 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
968. [Przedmioty, sklep i profil gracza [30] — opis] 제3회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=30].desc
   (powtórzenie elementu 564 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
969. [Przedmioty, sklep i profil gracza [31] — nazwa] 시간살인시간
   źródło: UserTicket-R.json :: dataList[id=31].name
   (powtórzenie elementu 112 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
970. [Przedmioty, sklep i profil gracza [31] — opis] 시간살인시간 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=31].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
971. [Przedmioty, sklep i profil gracza [32] — nazwa] 시간살인시간 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=32].name
   (powtórzenie elementu 567 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
972. [Przedmioty, sklep i profil gracza [32] — opis] 시간살인시간 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=32].desc
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
973. [Przedmioty, sklep i profil gracza [33] — nazwa] 4호선
   źródło: UserTicket-R.json :: dataList[id=33].name
   (powtórzenie elementu 569 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
974. [Przedmioty, sklep i profil gracza [33] — opis] 거울굴절철도 4호선 제 4 구간 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=33].desc
   (powtórzenie elementu 275 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
975. [Przedmioty, sklep i profil gracza [34] — nazwa] 4호선 : Masquerade
   źródło: UserTicket-R.json :: dataList[id=34].name
   (powtórzenie elementu 571 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
976. [Przedmioty, sklep i profil gracza [34] — opis] 시즌 4 클리어 올 캐시 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 4호선 제 4 구간 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=34].desc
   (powtórzenie elementu 277 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
977. [Przedmioty, sklep i profil gracza [35] — nazwa] 워프특급 살인사건
   źródło: UserTicket-R.json :: dataList[id=35].name
   (powtórzenie elementu 116 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
978. [Przedmioty, sklep i profil gracza [35] — opis] 워프특급 살인사건 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=35].desc
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
979. [Przedmioty, sklep i profil gracza [36] — nazwa] 워프특급 살인사건 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=36].name
   (powtórzenie elementu 575 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
980. [Przedmioty, sklep i profil gracza [36] — opis] 워프특급 살인사건 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=36].desc
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
981. [Przedmioty, sklep i profil gracza [37] — nazwa] 로보토미 교육팀
   źródło: UserTicket-R.json :: dataList[id=37].name
   (powtórzenie elementu 577 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
982. [Przedmioty, sklep i profil gracza [37] — opis] 제4회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=37].desc
   (powtórzenie elementu 283 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
983. [Przedmioty, sklep i profil gracza [41] — nazwa] 마침표 사무소
   źródło: UserTicket-R.json :: dataList[id=41].name
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
984. [Przedmioty, sklep i profil gracza [41] — opis] 제5회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=41].desc
   (powtórzenie elementu 285 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
985. [Przedmioty, sklep i profil gracza [42] — nazwa] LCB 정기검진
   źródło: UserTicket-R.json :: dataList[id=42].name
   (powtórzenie elementu 122 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
986. [Przedmioty, sklep i profil gracza [42] — opis] LCB 정기검진 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=42].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
987. [Przedmioty, sklep i profil gracza [43] — nazwa] LCB 정기검진 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=43].name
   (powtórzenie elementu 583 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
988. [Przedmioty, sklep i profil gracza [43] — opis] LCB 정기검진 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=43].desc
   (powtórzenie elementu 287 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
989. [Przedmioty, sklep i profil gracza [44] — nazwa] 5호선
   źródło: UserTicket-R.json :: dataList[id=44].name
   (powtórzenie elementu 585 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
990. [Przedmioty, sklep i profil gracza [44] — opis] 거울굴절철도 5호선 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=44].desc
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
991. [Przedmioty, sklep i profil gracza [45] — nazwa] 5호선 : Merry Go Round
   źródło: UserTicket-R.json :: dataList[id=45].name
   (powtórzenie elementu 587 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
992. [Przedmioty, sklep i profil gracza [45] — opis] 시즌 5 오블리비언 기간 내에 누적 턴 수 100턴 이하로 거울굴절철도 5호선 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=45].desc
   (powtórzenie elementu 293 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
993. [Przedmioty, sklep i profil gracza [48] — nazwa] 2nd Anniversary
   źródło: UserTicket-R.json :: dataList[id=48].name
   (powtórzenie elementu 589 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
994. [Przedmioty, sklep i profil gracza [48] — opis] 2주년 기념 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=48].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
995. [Przedmioty, sklep i profil gracza [49] — nazwa] 2nd Anniversary (Special)
   źródło: UserTicket-R.json :: dataList[id=49].name
   (powtórzenie elementu 591 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
996. [Przedmioty, sklep i profil gracza [49] — opis] 2주년 기념 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=49].desc
   (powtórzenie elementu 295 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
997. [Przedmioty, sklep i profil gracza [46] — nazwa] 꿈결의 거울
   źródło: UserTicket-R.json :: dataList[id=46].name
   (powtórzenie elementu 593 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
998. [Przedmioty, sklep i profil gracza [46] — opis] 꿈결의 거울 업적 보상으로 획득
   źródło: UserTicket-R.json :: dataList[id=46].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
999. [Przedmioty, sklep i profil gracza [47] — nazwa] 꿈결의 거울 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=47].name
   (powtórzenie elementu 595 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1000. [Przedmioty, sklep i profil gracza [47] — opis] 꿈결의 거울 업적 보상으로 획득
   źródło: UserTicket-R.json :: dataList[id=47].desc
   (powtórzenie elementu 594 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1001. [Przedmioty, sklep i profil gracza [50] — nazwa] 심야청소
   źródło: UserTicket-R.json :: dataList[id=50].name
   (powtórzenie elementu 124 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1002. [Przedmioty, sklep i profil gracza [50] — opis] 심야청소 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=50].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1003. [Przedmioty, sklep i profil gracza [51] — nazwa] 심야청소 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=51].name
   (powtórzenie elementu 599 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1004. [Przedmioty, sklep i profil gracza [51] — opis] 심야청소 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=51].desc
   (powtórzenie elementu 303 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1005. [Przedmioty, sklep i profil gracza [58] — nazwa] 영생의 거울
   źródło: UserTicket-R.json :: dataList[id=58].name
   (powtórzenie elementu 601 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1006. [Przedmioty, sklep i profil gracza [58] — opis] 영생의 거울 업적 보상으로 획득
   źródło: UserTicket-R.json :: dataList[id=58].desc
   (powtórzenie elementu 602 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1007. [Przedmioty, sklep i profil gracza [59] — nazwa] 영생의 거울 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=59].name
   (powtórzenie elementu 603 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1008. [Przedmioty, sklep i profil gracza [59] — opis] 영생의 거울 업적 보상으로 획득
   źródło: UserTicket-R.json :: dataList[id=59].desc
   (powtórzenie elementu 602 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1009. [Przedmioty, sklep i profil gracza [38] — nazwa] 악몽의 라만차랜드
   źródło: UserTicket-R.json :: dataList[id=38].name
   (powtórzenie elementu 605 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1010. [Przedmioty, sklep i profil gracza [38] — opis] 시즌 5 오블리비언 무료 보상 70레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=38].desc
   (powtórzenie elementu 606 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1011. [Przedmioty, sklep i profil gracza [39] — nazwa] 유적 어딘가의 등대 (요람)
   źródło: UserTicket-R.json :: dataList[id=39].name
   (powtórzenie elementu 607 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1012. [Przedmioty, sklep i profil gracza [39] — opis] 시즌 5 오블리비언 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=39].desc
   (powtórzenie elementu 608 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1013. [Przedmioty, sklep i profil gracza [40] — nazwa] 꿈의 라만차랜드
   źródło: UserTicket-R.json :: dataList[id=40].name
   (powtórzenie elementu 609 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1014. [Przedmioty, sklep i profil gracza [40] — opis] 시즌 5 오블리비언 무료 보상 110레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=40].desc
   (powtórzenie elementu 610 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1015. [Przedmioty, sklep i profil gracza [52] — nazwa] 대관원
   źródło: UserTicket-R.json :: dataList[id=52].name
   (powtórzenie elementu 611 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1016. [Przedmioty, sklep i profil gracza [52] — opis] 시즌 6 장화인 무료 보상 70레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=52].desc
   (powtórzenie elementu 612 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1017. [Przedmioty, sklep i profil gracza [53] — nazwa] 공가의 연구소
   źródło: UserTicket-R.json :: dataList[id=53].name
   (powtórzenie elementu 613 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1018. [Przedmioty, sklep i profil gracza [53] — opis] 시즌 6 장화인 림버스 패스 보상 90레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=53].desc
   (powtórzenie elementu 614 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1019. [Przedmioty, sklep i profil gracza [54] — nazwa] 철함사로 문안인사 가는 길
   źródło: UserTicket-R.json :: dataList[id=54].name
   (powtórzenie elementu 615 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1020. [Przedmioty, sklep i profil gracza [54] — opis] 시즌 6 장화인 무료 보상 110레벨에 획득
   źródło: UserTicket-R.json :: dataList[id=54].desc
   (powtórzenie elementu 616 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1021. [Przedmioty, sklep i profil gracza [55] — nazwa] 로보토미 중앙본부팀
   źródło: UserTicket-R.json :: dataList[id=55].name
   (powtórzenie elementu 617 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1022. [Przedmioty, sklep i profil gracza [55] — opis] 제6회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=55].desc
   (powtórzenie elementu 329 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1023. [Przedmioty, sklep i profil gracza [56] — nazwa] 절차탁춘
   źródło: UserTicket-R.json :: dataList[id=56].name
   (powtórzenie elementu 128 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1024. [Przedmioty, sklep i profil gracza [56] — opis] 절차탁춘 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=56].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1025. [Przedmioty, sklep i profil gracza [57] — nazwa] 절차탁춘 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=57].name
   (powtórzenie elementu 621 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1026. [Przedmioty, sklep i profil gracza [57] — opis] 절차탁춘 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=57].desc
   (powtórzenie elementu 331 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1027. [Przedmioty, sklep i profil gracza [60] — nazwa] 선의의 순례
   źródło: UserTicket-R.json :: dataList[id=60].name
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1028. [Przedmioty, sklep i profil gracza [60] — opis] 선의의 순례 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=60].desc
   (powtórzenie elementu 335 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1029. [Przedmioty, sklep i profil gracza [61] — nazwa] 선의의 순례 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=61].name
   (powtórzenie elementu 625 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1030. [Przedmioty, sklep i profil gracza [61] — opis] 선의의 순례 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=61].desc
   (powtórzenie elementu 335 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1031. [Przedmioty, sklep i profil gracza [62] — nazwa] 어느 도서관의 일반적인 초대
   źródło: UserTicket-R.json :: dataList[id=62].name
   (powtórzenie elementu 338 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1032. [Przedmioty, sklep i profil gracza [62] — opis] 제7회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=62].desc
   (powtórzenie elementu 339 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1033. [Przedmioty, sklep i profil gracza [63] — nazwa] 1호선 BokGak : Madness
   źródło: UserTicket-R.json :: dataList[id=63].name
   (powtórzenie elementu 629 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1034. [Przedmioty, sklep i profil gracza [63] — opis] 거울굴절철도 1호선 BokGak 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=63].desc
   (powtórzenie elementu 630 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1035. [Przedmioty, sklep i profil gracza [67] — nazwa] 3rd Anniversary
   źródło: UserTicket-R.json :: dataList[id=67].name
   (powtórzenie elementu 631 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1036. [Przedmioty, sklep i profil gracza [67] — opis] 3주년 기념 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=67].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1037. [Przedmioty, sklep i profil gracza [68] — nazwa] 3rd Anniversary (Special)
   źródło: UserTicket-R.json :: dataList[id=68].name
   (powtórzenie elementu 633 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1038. [Przedmioty, sklep i profil gracza [68] — opis] 3주년 기념 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=68].desc
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1039. [Przedmioty, sklep i profil gracza [69] — nazwa] 로보토미 복지팀
   źródło: UserTicket-R.json :: dataList[id=69].name
   (powtórzenie elementu 635 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1040. [Przedmioty, sklep i profil gracza [69] — opis] 제8회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=69].desc
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1041. [Przedmioty, sklep i profil gracza [70] — nazwa] 이름과 거미의 거울
   źródło: UserTicket-R.json :: dataList[id=70].name
   (powtórzenie elementu 637 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1042. [Przedmioty, sklep i profil gracza [70] — opis] 이름과 거미의 거울 업적 보상으로 획득
   źródło: UserTicket-R.json :: dataList[id=70].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1043. [Przedmioty, sklep i profil gracza [71] — nazwa] 이름과 거미의 거울 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=71].name
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1044. [Przedmioty, sklep i profil gracza [71] — opis] 이름과 거미의 거울 업적 보상으로 획득
   źródło: UserTicket-R.json :: dataList[id=71].desc
   (powtórzenie elementu 638 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1045. [Przedmioty, sklep i profil gracza [72] — nazwa] 타래 엮기
   źródło: UserTicket-R.json :: dataList[id=72].name
   (powtórzenie elementu 135 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1046. [Przedmioty, sklep i profil gracza [72] — opis] 타래 엮기 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=72].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1047. [Przedmioty, sklep i profil gracza [73] — nazwa] 타래 엮기 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=73].name
   (powtórzenie elementu 643 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1048. [Przedmioty, sklep i profil gracza [73] — opis] 타래 엮기 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=73].desc
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1049. [Przedmioty, sklep i profil gracza [74] — nazwa] 6호선
   źródło: UserTicket-R.json :: dataList[id=74].name
   (powtórzenie elementu 645 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1050. [Przedmioty, sklep i profil gracza [74] — opis] 거울굴절철도 6호선 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=74].desc
   (powtórzenie elementu 365 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1051. [Przedmioty, sklep i profil gracza [75] — nazwa] 6호선 : Maru no Uchi no Sanzu no Kawa
   źródło: UserTicket-R.json :: dataList[id=75].name
   (powtórzenie elementu 647 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1052. [Przedmioty, sklep i profil gracza [75] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 기간 내에 누적 턴 수 111턴 이하로 거울굴절철도 6호선 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=75].desc
   (powtórzenie elementu 367 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1053. [Przedmioty, sklep i profil gracza [76] — nazwa] 경험기억
   źródło: UserTicket-R.json :: dataList[id=76].name
   (powtórzenie elementu 145 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1054. [Przedmioty, sklep i profil gracza [76] — opis] 경험기억 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=76].desc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1055. [Przedmioty, sklep i profil gracza [77] — nazwa] 경험기억 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=77].name
   (powtórzenie elementu 651 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1056. [Przedmioty, sklep i profil gracza [77] — opis] 경험기억 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=77].desc
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1057. [Przedmioty, sklep i profil gracza [78] — nazwa] 새벽녘의 해결사
   źródło: UserTicket-R.json :: dataList[id=78].name
   (powtórzenie elementu 372 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1058. [Przedmioty, sklep i profil gracza [78] — opis] 제9회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=78].desc
   (powtórzenie elementu 373 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1059. [Przedmioty, sklep i profil gracza [79] — nazwa] 2호선 BokGak : Möbius
   źródło: UserTicket-R.json :: dataList[id=79].name
   (powtórzenie elementu 655 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1060. [Przedmioty, sklep i profil gracza [79] — opis] 거울굴절철도 2호선 BokGak 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=79].desc
   (powtórzenie elementu 656 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1061. [Przedmioty, sklep i profil gracza [83] — nazwa] 삽시호
   źródło: UserTicket-R.json :: dataList[id=83].name
   (powtórzenie elementu 382 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1062. [Przedmioty, sklep i profil gracza [83] — opis] 사영전투][투전영사 - 삽시호 Hard 난이도 클리어 시 획득
   źródło: UserTicket-R.json :: dataList[id=83].desc
   (powtórzenie elementu 658 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1063. [Przedmioty, sklep i profil gracza [84] — nazwa] 시지프의 거울
   źródło: UserTicket-R.json :: dataList[id=84].name
   (powtórzenie elementu 659 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1064. [Przedmioty, sklep i profil gracza [84] — opis] 시지프의 거울 업적 보상으로 획득
   źródło: UserTicket-R.json :: dataList[id=84].desc
   (powtórzenie elementu 660 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1065. [Przedmioty, sklep i profil gracza [85] — nazwa] 시지프의 거울 - 특별 티켓
   źródło: UserTicket-R.json :: dataList[id=85].name
   (powtórzenie elementu 661 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1066. [Przedmioty, sklep i profil gracza [85] — opis] 시지프의 거울 업적 보상으로 획득
   źródło: UserTicket-R.json :: dataList[id=85].desc
   (powtórzenie elementu 660 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1067. [Przedmioty, sklep i profil gracza [86] — nazwa] 쐐기 사무소
   źródło: UserTicket-R.json :: dataList[id=86].name
   (powtórzenie elementu 390 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1068. [Przedmioty, sklep i profil gracza [86] — opis] 제10회 발푸르기스의 밤 이벤트에서 획득
   źródło: UserTicket-R.json :: dataList[id=86].desc
   (powtórzenie elementu 391 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: reward-popup-text-ProjectGS
- plik gry: `reward-popup-text-ProjectGS.json`

1069. [Przedmioty, sklep i profil gracza [UNIT_LEVEL_UPGRADE] — warunek wzrostu poczytalności] {0}의 레벨 {1} 증가
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=UNIT_LEVEL_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} gained {1} Level(s)
   PL: {0}: poziom +{1}
1070. [Przedmioty, sklep i profil gracza [UNIT_LEVEL_UPGRADE] — warunek spadku poczytalności] {0}의 레벨 {1} 감소
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=UNIT_LEVEL_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} lost {1} Level(s)
   PL: {0}: poziom -{1}
1071. [Przedmioty, sklep i profil gracza [MAX_HP_ADD_UPGRADE] — warunek wzrostu poczytalności] {0}의 최대 체력 {1} 증가
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=MAX_HP_ADD_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} gained {1} max HP
   PL: {0}: maks. HP +{1}
1072. [Przedmioty, sklep i profil gracza [MAX_HP_ADD_UPGRADE] — warunek spadku poczytalności] {0}의 최대 체력 {1} 감소
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=MAX_HP_ADD_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} lost {1} max HP
   PL: {0}: maks. HP -{1}
1073. [Przedmioty, sklep i profil gracza [ATK_UPGRADE] — warunek wzrostu poczytalności] {0}의 공격 레벨 {1} 증가
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATK_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} gained {1} Offense Level(s)
   PL: {0}: poziom ataku +{1}
1074. [Przedmioty, sklep i profil gracza [ATK_UPGRADE] — warunek spadku poczytalności] {0}의 공격 레벨 {1} 감소
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATK_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} lost {1} Offense Level(s)
   PL: {0}: poziom ataku -{1}
1075. [Przedmioty, sklep i profil gracza [DEF_UPGRADE] — warunek wzrostu poczytalności] {0}의 방어 레벨 {1} 증가
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=DEF_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} gained {1} Defense Level(s)
   PL: {0}: poziom obrony +{1}
1076. [Przedmioty, sklep i profil gracza [DEF_UPGRADE] — warunek spadku poczytalności] {0}의 방어 레벨 {1} 감소
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=DEF_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} lost {1} Defense Level(s)
   PL: {0}: poziom obrony -{1}
1077. [Przedmioty, sklep i profil gracza [SPEED_RANGE_UPGRADE] — warunek wzrostu poczytalności] {0}의 속도 최솟값, 최댓값 {1} 증가
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=SPEED_RANGE_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} Min & Max Speed +{1}
   PL: {0}: minimalna i maksymalna szybkość +{1}
1078. [Przedmioty, sklep i profil gracza [SPEED_RANGE_UPGRADE] — warunek spadku poczytalności] {0}의 속도 최솟값, 최댓값 {1} 감소
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=SPEED_RANGE_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} Min & Max Speed -{1}
   PL: {0}: minimalna i maksymalna szybkość -{1}
1079. [Przedmioty, sklep i profil gracza [ATK_SLASH_RESIST_UPGRADE] — warunek wzrostu poczytalności] {0}의 참격 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATK_SLASH_RESIST_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Slash Resist.: {1}
   PL: {0}: odporność na Cięcie {1}
1080. [Przedmioty, sklep i profil gracza [ATK_SLASH_RESIST_UPGRADE] — warunek spadku poczytalności] {0}의 참격 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATK_SLASH_RESIST_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Slash Resist.: +{1}
   PL: {0}: odporność na Cięcie +{1}
1081. [Przedmioty, sklep i profil gracza [ATK_PENETRATE_RESIST_UPGRADE] — warunek wzrostu poczytalności] {0}의 관통 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATK_PENETRATE_RESIST_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Pierce Resist.: {1}
   PL: {0}: odporność na Przebicie {1}
1082. [Przedmioty, sklep i profil gracza [ATK_PENETRATE_RESIST_UPGRADE] — warunek spadku poczytalności] {0}의 관통 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATK_PENETRATE_RESIST_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Pierce Resist.: +{1}
   PL: {0}: odporność na Przebicie +{1}
1083. [Przedmioty, sklep i profil gracza [ATK_HIT_RESIST_UPGRADE] — warunek wzrostu poczytalności] {0}의 타격 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATK_HIT_RESIST_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Blunt Resist.: {1}
   PL: {0}: odporność na Uderzenie {1}
1084. [Przedmioty, sklep i profil gracza [ATK_HIT_RESIST_UPGRADE] — warunek spadku poczytalności] {0}의 타격 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATK_HIT_RESIST_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Blunt Resist.: +{1}
   PL: {0}: odporność na Uderzenie +{1}
1085. [Przedmioty, sklep i profil gracza [ATTRIBUTE_CRIMSON_RESIST_UPGRADE] — warunek wzrostu poczytalności] {0}의 분노 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_CRIMSON_RESIST_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Wrath Resist.: {1}
   PL: {0}: odporność na Gniew {1}
1086. [Przedmioty, sklep i profil gracza [ATTRIBUTE_CRIMSON_RESIST_UPGRADE] — warunek spadku poczytalności] {0}의 분노 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_CRIMSON_RESIST_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Wrath Resist.: +{1}
   PL: {0}: odporność na Gniew +{1}
1087. [Przedmioty, sklep i profil gracza [ATTRIBUTE_SCARLET_RESIST_UPGRADE] — warunek wzrostu poczytalności] {0}의 색욕 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_SCARLET_RESIST_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Lust Resist.: {1}
   PL: {0}: odporność na Żądzę {1}
1088. [Przedmioty, sklep i profil gracza [ATTRIBUTE_SCARLET_RESIST_UPGRADE] — warunek spadku poczytalności] {0}의 색욕 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_SCARLET_RESIST_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Lust Resist.: +{1}
   PL: {0}: odporność na Żądzę +{1}
1089. [Przedmioty, sklep i profil gracza [ATTRIBUTE_AMBER_RESIST_UPGRADE] — warunek wzrostu poczytalności] {0}의 나태 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_AMBER_RESIST_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Sloth Resist.: {1}
   PL: {0}: odporność na Lenistwo {1}
1090. [Przedmioty, sklep i profil gracza [ATTRIBUTE_AMBER_RESIST_UPGRADE] — warunek spadku poczytalności] {0}의 나태 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_AMBER_RESIST_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Sloth Resist.: +{1}
   PL: {0}: odporność na Lenistwo +{1}
1091. [Przedmioty, sklep i profil gracza [ATTRIBUTE_SHAMROCK_RESIST_UPGRADE] — warunek wzrostu poczytalności] {0}의 탐식 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_SHAMROCK_RESIST_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Gluttony Resist.: {1}
   PL: {0}: odporność na Obżarstwo {1}
1092. [Przedmioty, sklep i profil gracza [ATTRIBUTE_SHAMROCK_RESIST_UPGRADE] — warunek spadku poczytalności] {0}의 탐식 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_SHAMROCK_RESIST_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Gluttony Resist.: +{1}
   PL: {0}: odporność na Obżarstwo +{1}
1093. [Przedmioty, sklep i profil gracza [ATTRIBUTE_AZURE_RESIST_UPGRADE] — warunek wzrostu poczytalności] {0}의 우울 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_AZURE_RESIST_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Gloom Resist.: {1}
   PL: {0}: odporność na Przygnębienie {1}
1094. [Przedmioty, sklep i profil gracza [ATTRIBUTE_AZURE_RESIST_UPGRADE] — warunek spadku poczytalności] {0}의 우울 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_AZURE_RESIST_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Gloom Resist.: +{1}
   PL: {0}: odporność na Przygnębienie +{1}
1095. [Przedmioty, sklep i profil gracza [ATTRIBUTE_INDIGO_RESIST_UPGRADE] — warunek wzrostu poczytalności] {0}의 오만 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_INDIGO_RESIST_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Pride Resist.: {1}
   PL: {0}: odporność na Pychę {1}
1096. [Przedmioty, sklep i profil gracza [ATTRIBUTE_INDIGO_RESIST_UPGRADE] — warunek spadku poczytalności] {0}의 오만 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_INDIGO_RESIST_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Pride Resist.: +{1}
   PL: {0}: odporność na Pychę +{1}
1097. [Przedmioty, sklep i profil gracza [ATTRIBUTE_VIOLET_RESIST_UPGRADE] — warunek wzrostu poczytalności] {0}의 질투 내성 {1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_VIOLET_RESIST_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Envy Resist.: {1}
   PL: {0}: odporność na Zazdrość {1}
1098. [Przedmioty, sklep i profil gracza [ATTRIBUTE_VIOLET_RESIST_UPGRADE] — warunek spadku poczytalności] {0}의 질투 내성 +{1}
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ATTRIBUTE_VIOLET_RESIST_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s Envy Resist.: +{1}
   PL: {0}: odporność na Zazdrość +{1}
1099. [Przedmioty, sklep i profil gracza [ACQUIRE_SKILL] — warunek wzrostu poczytalności] {0}(이/가) [{1}] 스킬 습득
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ACQUIRE_SKILL].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} learned [{1}] Skill
   PL: {0}: nowa umiejętność [{1}]
1100. [Przedmioty, sklep i profil gracza [ACQUIRE_SKILL] — warunek spadku poczytalności] {0}(이/가) [{1}] 스킬 상실
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ACQUIRE_SKILL].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} forgot [{1}] Skill
   PL: {0}: utracona umiejętność [{1}]
1101. [Przedmioty, sklep i profil gracza [SKILL_UPGRADE] — warunek wzrostu poczytalności] {0}의 [{1}] 스킬 강화
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=SKILL_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s [{1}] Skill improved!
   PL: {0}: wzmocniona umiejętność [{1}]
1102. [Przedmioty, sklep i profil gracza [SKILL_UPGRADE] — warunek spadku poczytalności] {0}의 [{1}] 스킬 약화
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=SKILL_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} weakened their [{1}] Skill
   PL: {0}: osłabiona umiejętność [{1}]
1103. [Przedmioty, sklep i profil gracza [ACQUIRE_PASSIVE] — warunek wzrostu poczytalności] {0}(이/가) [{1}] 패시브 습득
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ACQUIRE_PASSIVE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} learned [{1}] Passive
   PL: {0}: nowa pasywka [{1}]
1104. [Przedmioty, sklep i profil gracza [ACQUIRE_PASSIVE] — warunek spadku poczytalności] {0}(이/가) [{1}] 패시브 상실
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=ACQUIRE_PASSIVE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} forgot [{1}] Passive
   PL: {0}: utracona pasywka [{1}]
1105. [Przedmioty, sklep i profil gracza [PASSIVE_UPGRADE] — warunek wzrostu poczytalności] {0}의 [{1}] 패시브 강화
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=PASSIVE_UPGRADE].add
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0}'s [{1}] Passive improved!
   PL: {0}: wzmocniona pasywka [{1}]
1106. [Przedmioty, sklep i profil gracza [PASSIVE_UPGRADE] — warunek spadku poczytalności] {0}의 [{1}] 패시브 약화
   źródło: reward-popup-text-ProjectGS.json :: dataList[id=PASSIVE_UPGRADE].min
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, {1}
   EN: {0} weakened their [{1}] Passive
   PL: {0}: osłabiona pasywka [{1}]
