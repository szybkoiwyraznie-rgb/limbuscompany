# Przedmioty, sklep, Ekstrakcja (Gacha), warunki odblokowania, sztandary i wizytówki (część a) — Limbus Company

Opisy przedmiotów i walut, sklep i pakiety, banery Ekstrakcji, szablony wizytówki gracza, sztandary oraz bilety ozdobne.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Przedmioty, sklep i profil gracza: CouponUIText
- plik gry: `CouponUIText.json`

1. [Przedmioty, sklep i profil gracza [coupon_InputField_block] — tekst] 쿠폰 코드 입력 불가
   źródło: CouponUIText.json :: dataList[id=coupon_InputField_block].content
   limit: do 120 znaków
   EN: Cannot Input Coupon Codes
   PL: Nie można wpisywać kodów kuponów
2. [Przedmioty, sklep i profil gracza [coupon_InputField] — tekst] 쿠폰 코드 입력
   źródło: CouponUIText.json :: dataList[id=coupon_InputField].content
   limit: do 120 znaków
   EN: Input coupon codes here
   PL: Wpisz kod kuponu
3. [Przedmioty, sklep i profil gracza [coupon_popup_title] — tekst] 쿠폰 입력
   źródło: CouponUIText.json :: dataList[id=coupon_popup_title].content
   limit: do 120 znaków
   EN: Input Coupon Code
   PL: Wpisywanie kuponu
4. [Przedmioty, sklep i profil gracza [coupon_popup_desc] — tekst] -쿠폰은 대문자 + 숫자로만 조합됩니다.\n- 같은 쿠폰은 계정마다 한 번만 등록할 수 있습니다.\n- 유효기간이 만료된 쿠폰은 등록할 수 없습니다.\n- 단기간에 다수의 등록 실패 시, 일정 기간 쿠폰 등록이 제한될 수 있습니다.
   źródło: CouponUIText.json :: dataList[id=coupon_popup_desc].content
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Coupons are always combinations of upper-case English alphabets and numbers.\n- No same coupon can be registered more than once for the same account.\n- Coupons past their expiry date cannot be registered.\n- Repeated coupon code input failure within a short timeframe may restrict coupon code for a set amount of time.
   PL: - Kupony składają się wyłącznie z wielkich liter i cyfr.\n- Ten sam kupon można zrealizować na koncie tylko raz.\n- Nie można zrealizować kuponu po terminie ważności.\n- Po wielu nieudanych próbach w krótkim czasie realizacja kuponów może zostać czasowo zablokowana.
5. [Przedmioty, sklep i profil gracza [coupon_use_failed_2] — tekst] 유효하지 않은 쿠폰입니다.
   źródło: CouponUIText.json :: dataList[id=coupon_use_failed_2].content
   limit: do 120 znaków
   EN: This coupon is invalid.
   PL: Ten kupon jest nieprawidłowy.
6. [Przedmioty, sklep i profil gracza [coupon_use_failed_3] — tekst] 유효하지 않은 쿠폰입니다.
   źródło: CouponUIText.json :: dataList[id=coupon_use_failed_3].content
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
7. [Przedmioty, sklep i profil gracza [coupon_use_failed_4] — tekst] 유효기간이 만료된 쿠폰입니다.
   źródło: CouponUIText.json :: dataList[id=coupon_use_failed_4].content
   limit: do 120 znaków
   EN: This coupon is expired.
   PL: Ten kupon stracił ważność.
8. [Przedmioty, sklep i profil gracza [coupon_use_failed_5] — tekst] 이미 사용된 쿠폰입니다.
   źródło: CouponUIText.json :: dataList[id=coupon_use_failed_5].content
   limit: do 120 znaków
   EN: This coupon has already been claimed.
   PL: Ten kupon został już wykorzystany.
9. [Przedmioty, sklep i profil gracza [coupon_use_failed_6] — tekst] 이미 사용된 쿠폰입니다.
   źródło: CouponUIText.json :: dataList[id=coupon_use_failed_6].content
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
10. [Przedmioty, sklep i profil gracza [coupon_use_failed_7] — tekst] 연속 등록 실패로 인해 {0}까지 쿠폰 등록이 중단 중단되었습니다.
   źródło: CouponUIText.json :: dataList[id=coupon_use_failed_7].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Repeated coupon code input failure. Coupon code input restricted until {0}.
   PL: Z powodu kolejnych nieudanych prób realizacja kuponów jest zablokowana do {0}.
11. [Przedmioty, sklep i profil gracza [coupon_InputField_block_desc] — tekst] {0}까지 등록 중단
   źródło: CouponUIText.json :: dataList[id=coupon_InputField_block_desc].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Coupon code input restricted until {0}
   PL: Realizacja zablokowana do {0}
12. [Przedmioty, sklep i profil gracza [coupon_use_failed_unknown] — tekst] 알 수 없는 오류가 발생했습니다.
   źródło: CouponUIText.json :: dataList[id=coupon_use_failed_unknown].content
   limit: do 120 znaków
   EN: An unknown error has occurred.
   PL: Wystąpił nieznany błąd.

## Przedmioty, sklep i profil gracza: GachaNotice
- plik gry: `GachaNotice.json`

13. [Przedmioty, sklep i profil gracza [10316] — tekst] 쐐기 사무소 해결사 돈키호테와 쐐기 사무소 해결사 싱클레어는 추출에서 하나의 3성 인격으로 취급되며, 등장 시 두 인격을 항상 함께 획득합니다.
   źródło: GachaNotice.json :: dataList[id=10316].content
   limit: do 240 znaków
   EN: Wedge Office Fixer Don Quixote and Wedge Office Fixer Sinclair are treated as a single 3★ Identity in the Extraction. Obtaining either Identity will always yield the other in the pair.
   PL: Fikserka Biura Klin Don Quixote i Fikser Biura Klin Sinclair są w wydobyciu traktowani jako jedna Tożsamość 3★ i zawsze otrzymujesz obie Tożsamości naraz.
14. [Przedmioty, sklep i profil gracza [11017] — tekst] 쐐기 사무소 해결사 돈키호테와 쐐기 사무소 해결사 싱클레어는 추출에서 하나의 3성 인격으로 취급되며, 등장 시 두 인격을 항상 함께 획득합니다.
   źródło: GachaNotice.json :: dataList[id=11017].content
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
15. [Przedmioty, sklep i profil gracza [11116] — tekst] 쐐기 사무소 해결사 돈키호테와 쐐기 사무소 해결사 싱클레어는 추출에서 하나의 3성 인격으로 취급되며, 등장 시 두 인격을 항상 함께 획득합니다.
   źródło: GachaNotice.json :: dataList[id=11116].content
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
16. [Przedmioty, sklep i profil gracza [20611] — tekst] 쐐기 사무소 해결사 돈키호테와 쐐기 사무소 해결사 싱클레어는 추출에서 하나의 3성 인격으로 취급되며, 등장 시 두 인격을 항상 함께 획득합니다.
   źródło: GachaNotice.json :: dataList[id=20611].content
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Przedmioty, sklep i profil gracza: GachaTitle
- plik gry: `GachaTitle.json`

17. [Przedmioty, sklep i profil gracza [1] — tekst] 일반 추출
   źródło: GachaTitle.json :: dataList[id=1].content
   limit: do 120 znaków
   EN: Standard Extraction
   PL: Zwykłe wydobycie
18. [Przedmioty, sklep i profil gracza [2] — tekst] 3성 인격 확정 추출
   źródło: GachaTitle.json :: dataList[id=2].content
   limit: do 120 znaków
   EN: Assured Extraction: 3★ Identity
   PL: Gwarantowana Tożsamość 3★
19. [Przedmioty, sklep i profil gracza [3] — tekst] 신입 관리자 기념 추출
   źródło: GachaTitle.json :: dataList[id=3].content
   limit: do 120 znaków
   EN: New Manager’s Welcome Extraction
   PL: Wydobycie powitalne dla nowego Kierownika
20. [Przedmioty, sklep i profil gracza [4] — tekst] 시즌 1 - 3성 인격 확정 추출
   źródło: GachaTitle.json :: dataList[id=4].content
   limit: do 120 znaków
   EN: [Season 1] Assured Extraction: 3★ Identity
   PL: Sezon 1 - gwarantowana Tożsamość 3★
21. [Przedmioty, sklep i profil gracza [101] — tekst] 특정 추출 그레고르
   źródło: GachaTitle.json :: dataList[id=101].content
   limit: do 120 znaków
   EN: Target Extraction: Gregor
   PL: Wyróżnione: Gregor
22. [Przedmioty, sklep i profil gracza [102] — tekst] 신규 특정 추출 N사-#1
   źródło: GachaTitle.json :: dataList[id=102].content
   limit: do 120 znaków
   EN: New Target Extraction: N Corp. #1
   PL: Nowe wyróżnione: N Corp. #1
23. [Przedmioty, sklep i profil gracza [103] — tekst] 특정 추출 로쟈
   źródło: GachaTitle.json :: dataList[id=103].content
   limit: do 120 znaków
   EN: Target Extraction: Rodion
   PL: Wyróżnione: Rodion
24. [Przedmioty, sklep i profil gracza [104] — tekst] 신규 특정 추출 N사-#2
   źródło: GachaTitle.json :: dataList[id=104].content
   limit: do 120 znaków
   EN: New Target Extraction: N Corp. #2
   PL: Nowe wyróżnione: N Corp. #2
25. [Przedmioty, sklep i profil gracza [105] — tekst] 특정 추출 히스클리프
   źródło: GachaTitle.json :: dataList[id=105].content
   limit: do 120 znaków
   EN: Target Extraction: Heathcliff
   PL: Wyróżnione: Heathcliff
26. [Przedmioty, sklep i profil gracza [106] — tekst] 신규 특정 추출 세븐 협회 6과 부장 오티스, 리우 협회 5과 홍루
   źródło: GachaTitle.json :: dataList[id=106].content
   limit: do 120 znaków
   EN: New Target Extraction: Seven S6 Director Outis & Liu S5 Hong Lu
   PL: Nowe wyróżnione: Outis (dyrektor Sekcji 6 Stow. Seven), Hong Lu (Sekcja 5 Stow. Liu)
27. [Przedmioty, sklep i profil gracza [107] — tekst] 특정 추출 돈키호테
   źródło: GachaTitle.json :: dataList[id=107].content
   limit: do 120 znaków
   EN: Target Extraction: Don Quixote
   PL: Wyróżnione: Don Quixote
28. [Przedmioty, sklep i profil gracza [108] — tekst] 신규 특정 추출 헬스 치킨
   źródło: GachaTitle.json :: dataList[id=108].content
   limit: do 120 znaków
   EN: New Target Extraction: Hell’s Chicken
   PL: Nowe wyróżnione: Hell’s Chicken
29. [Przedmioty, sklep i profil gracza [109] — tekst] 특정 추출 홍루
   źródło: GachaTitle.json :: dataList[id=109].content
   limit: do 120 znaków
   EN: Target Extraction: Hong Lu
   PL: Wyróżnione: Hong Lu
30. [Przedmioty, sklep i profil gracza [110] — tekst] 신규 특정 추출 N사-#3
   źródło: GachaTitle.json :: dataList[id=110].content
   limit: do 120 znaków
   EN: New Target Extraction: N Corp. #3
   PL: Nowe wyróżnione: N Corp. #3
31. [Przedmioty, sklep i profil gracza [111] — tekst] 특정 추출 파우스트
   źródło: GachaTitle.json :: dataList[id=111].content
   limit: do 120 znaków
   EN: Target Extraction: Faust
   PL: Wyróżnione: Faust
32. [Przedmioty, sklep i profil gracza [112] — tekst] 특정 추출 E.G.O 차원찢개 이상 · 홍루
   źródło: GachaTitle.json :: dataList[id=112].content
   limit: do 120 znaków
   EN: Target Extraction: Dimension Shredder for Yi Sang & Hong Lu
   PL: Wyróżnione: E.G.O Rozdzieracz Wymiarów: Yi Sang · Hong Lu
33. [Przedmioty, sklep i profil gracza [113] — tekst] 특정 추출 뫼르소
   źródło: GachaTitle.json :: dataList[id=113].content
   limit: do 120 znaków
   EN: Target Extraction: Meursault
   PL: Wyróżnione: Meursault
34. [Przedmioty, sklep i profil gracza [114] — tekst] 신규 특정 추출 장미스패너 공방 사무소
   źródło: GachaTitle.json :: dataList[id=114].content
   limit: do 120 znaków
   EN: New Target Extraction: Rosespanner Workshop
   PL: Nowe wyróżnione: Biuro Warsztatu Różany Klucz
35. [Przedmioty, sklep i profil gracza [5] — tekst] 시즌 2 - 3성 인격 확정 추출
   źródło: GachaTitle.json :: dataList[id=5].content
   limit: do 120 znaków
   EN: [Season 2] Assured Extraction: 3★ Identity
   PL: Sezon 2 - gwarantowana Tożsamość 3★
36. [Przedmioty, sklep i profil gracza [115] — tekst] 신규 특정 추출 기술해방연합 · 장미스패너 공방
   źródło: GachaTitle.json :: dataList[id=115].content
   limit: do 120 znaków
   EN: New Target Extraction: Technology Liberation Alliance & Rosespanner Workshop
   PL: Nowe wyróżnione: Sojusz Wyzwolenia Techniki · Warsztat Różany Klucz
37. [Przedmioty, sklep i profil gracza [116] — tekst] 특정 추출 오티스
   źródło: GachaTitle.json :: dataList[id=116].content
   limit: do 120 znaków
   EN: Target Extraction: Outis
   PL: Wyróżnione: Outis
38. [Przedmioty, sklep i profil gracza [117] — tekst] 신규 특정 추출 기술해방연합#2
   źródło: GachaTitle.json :: dataList[id=117].content
   limit: do 120 znaków
   EN: New Target Extraction: Technology Liberation Alliance #2
   PL: Nowe wyróżnione: Sojusz Wyzwolenia Techniki #2
39. [Przedmioty, sklep i profil gracza [118] — tekst] 특정 추출 싱클레어
   źródło: GachaTitle.json :: dataList[id=118].content
   limit: do 120 znaków
   EN: Target Extraction: Sinclair
   PL: Wyróżnione: Sinclair
40. [Przedmioty, sklep i profil gracza [119] — tekst] 신규 특정 추출 K사 · 기술해방연합#3
   źródło: GachaTitle.json :: dataList[id=119].content
   limit: do 120 znaków
   EN: New Target Extraction: K Corp & Technology Liberation Alliance #3
   PL: Nowe wyróżnione: K Corp. · Sojusz Wyzwolenia Techniki #3
41. [Przedmioty, sklep i profil gracza [120] — tekst] 신규 E.G.O 특정 추출 적안 · 적안(開)
   źródło: GachaTitle.json :: dataList[id=120].content
   limit: do 120 znaków
   EN: Target Extraction: Red Eyes & Red Eyes (Open)
   PL: Nowe wyróżnione E.G.O: Czerwone Oczy · Czerwone Oczy (Otwarte)
42. [Przedmioty, sklep i profil gracza [121] — tekst] 신규 특정 추출 남부 리우 협회 4과 이스마엘
   źródło: GachaTitle.json :: dataList[id=121].content
   limit: do 120 znaków
   EN: New Target Extraction: Liu South Section 4 Ishmael
   PL: Nowe wyróżnione: Ishmael (Południowa Sekcja 4 Stow. Liu)
43. [Przedmioty, sklep i profil gracza [122] — tekst] 특정 추출 이상
   źródło: GachaTitle.json :: dataList[id=122].content
   limit: do 120 znaków
   EN: Target Extraction: Yi Sang
   PL: Wyróżnione: Yi Sang
44. [Przedmioty, sklep i profil gracza [123] — tekst] 신규 특정 추출 R사 제 4무리 코뿔소 팀 뫼르소 · 남부 츠바이 협회 5과 로쟈
   źródło: GachaTitle.json :: dataList[id=123].content
   limit: do 120 znaków
   EN: New Target Extraction: R Corp. 4th Pack Rhino Meursault & Zwei South Section 5 Rodion
   PL: Nowe wyróżnione: Meursault (Zespół Nosorożców R Corp.) · Rodion (Sekcja 5 Stow. Zwei)
45. [Przedmioty, sklep i profil gracza [124] — tekst] 신규 특정 추출 남부 섕크 협회 5과 부장 돈키호테
   źródło: GachaTitle.json :: dataList[id=124].content
   limit: do 120 znaków
   EN: New Target Extraction: Cinq South Section 5 Director Don Quixote
   PL: Nowe wyróżnione: Don Quixote (dyrektor Sekcji 5 Stow. Cinq)
46. [Przedmioty, sklep i profil gracza [125] — tekst] 특정 추출 료슈
   źródło: GachaTitle.json :: dataList[id=125].content
   limit: do 120 znaków
   EN: Target Extraction: Ryōshū
   PL: Wyróżnione: Ryōshū
47. [Przedmioty, sklep i profil gracza [126] — tekst] 신규 인격 · E.G.O 특정 추출 우.미.다
   źródło: GachaTitle.json :: dataList[id=126].content
   limit: do 120 znaków
   EN: New Target Extraction: Identity & E.G.O - S.E.A
   PL: Nowe wyróżnione: Tożsamość i E.G.O - M.O.R.Z.E.
48. [Przedmioty, sklep i profil gracza [127] — tekst] 신규 특정 추출 남부 츠바이 협회 4과 그레고르 · 파우스트
   źródło: GachaTitle.json :: dataList[id=127].content
   limit: do 120 znaków
   EN: New Target Extraction: Zwei South Section 4 Gregor & Faust
   PL: Nowe wyróżnione: Gregor · Faust (Południowa Sekcja 4 Stow. Zwei)
49. [Przedmioty, sklep i profil gracza [128] — tekst] 특정 추출 이스마엘
   źródło: GachaTitle.json :: dataList[id=128].content
   limit: do 120 znaków
   EN: Target Extraction: Ishmael
   PL: Wyróżnione: Ishmael
50. [Przedmioty, sklep i profil gracza [129] — tekst] 신규 특정 추출 W사 3등급 정리요원 료슈 · 2등급 정리요원 홍루
   źródło: GachaTitle.json :: dataList[id=129].content
   limit: do 120 znaków
   EN: New Target Extraction: W Corp. L3 Cleanup Agent Ryōshū & L2 Cleanup Agent Hong Lu
   PL: Nowe wyróżnione: Ryōshū (3. poziom) · Hong Lu (2. poziom) z W Corp.
51. [Przedmioty, sklep i profil gracza [130] — tekst] 특정 추출 돈키호테
   źródło: GachaTitle.json :: dataList[id=130].content
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Przedmioty, sklep i profil gracza [131] — tekst] 신규 특정 추출 남부 세븐 협회 4과 파우스트 · 히스클리프
   źródło: GachaTitle.json :: dataList[id=131].content
   limit: do 120 znaków
   EN: New Target Extraction: Seven South Section 4 Faust & Heathcliff
   PL: Nowe wyróżnione: Faust · Heathcliff (Południowa Sekcja 4 Stow. Seven)
53. [Przedmioty, sklep i profil gracza [132] — tekst] 특정 추출 그레고르
   źródło: GachaTitle.json :: dataList[id=132].content
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Przedmioty, sklep i profil gracza [133] — tekst] 신규 특정 추출 남부 디에치 협회 4과 로쟈
   źródło: GachaTitle.json :: dataList[id=133].content
   limit: do 120 znaków
   EN: New Target Extraction: Dieci South Section 4 Rodion
   PL: Nowe wyróżnione: Rodion (Południowa Sekcja 4 Stow. Dieci)
55. [Przedmioty, sklep i profil gracza [134] — tekst] 특정 추출 홍루
   źródło: GachaTitle.json :: dataList[id=134].content
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
56. [Przedmioty, sklep i profil gracza [135] — tekst] 신규 E.G.O 특정 추출 초롱 싱클레어
   źródło: GachaTitle.json :: dataList[id=135].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: Lantern for Sinclair
   PL: Nowe wyróżnione E.G.O: Latarnia (Sinclair)
57. [Przedmioty, sklep i profil gracza [136] — tekst] 신규 E.G.O 특정 추출 공즉시색 히스클리프
   źródło: GachaTitle.json :: dataList[id=136].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: Ya Śūnyatā Tad Rūpam for Heathcliff
   PL: Nowe wyróżnione E.G.O: Pustka jest formą (Heathcliff)
58. [Przedmioty, sklep i profil gracza [137] — tekst] 특정 추출 로쟈
   źródło: GachaTitle.json :: dataList[id=137].content
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [Przedmioty, sklep i profil gracza [138] — tekst] 제1회 발푸르기스의 밤 특정 추출
   źródło: GachaTitle.json :: dataList[id=138].content
   limit: do 120 znaków
   EN: The 1st Walpurgis Night Target Extraction
   PL: Wyróżnione: Pierwsza Noc Walpurgii
60. [Przedmioty, sklep i profil gracza [139] — tekst] 특정 추출 히스클리프
   źródło: GachaTitle.json :: dataList[id=139].content
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Przedmioty, sklep i profil gracza [140] — tekst] 신규 특정 추출 W사 3등급 정리 요원 이상
   źródło: GachaTitle.json :: dataList[id=140].content
   limit: do 120 znaków
   EN: New Target Extraction: W Corp. L3 Cleanup Agent Yi Sang
   PL: Nowe wyróżnione: Yi Sang (Agent porządkowy 3. poziomu W Corp.)
62. [Przedmioty, sklep i profil gracza [141] — tekst] 특정 추출 파우스트
   źródło: GachaTitle.json :: dataList[id=141].content
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [Przedmioty, sklep i profil gracza [142] — tekst] 신규 특정 추출 쌍갈고리 해적단 부선장 그레고르 · LCCB 대리 료슈
   źródło: GachaTitle.json :: dataList[id=142].content
   limit: do 120 znaków
   EN: New Target Extraction: Twinhook Pirates First mate Gregor & LCCB Assistant Manager Ryōshū
   PL: Nowe wyróżnione: Gregor (Piraci Podwójnego Haka) · Ryōshū (LCCB)
64. [Przedmioty, sklep i profil gracza [143] — tekst] 신규 특정 추출 중지 작은 아우 돈키호테 · 뫼르소
   źródło: GachaTitle.json :: dataList[id=143].content
   limit: do 120 znaków
   EN: New Target Extraction: The Middle Little Sister Don Quixote & Little Brother Meursault
   PL: Nowe wyróżnione: Don Quixote · Meursault (Środkowy Palec)
65. [Przedmioty, sklep i profil gracza [6] — tekst] 시즌 3 - 3성 인격 확정 추출
   źródło: GachaTitle.json :: dataList[id=6].content
   limit: do 120 znaków
   EN: [Season 3] Assured Extraction: 3★ Identity
   PL: Sezon 3 - gwarantowana Tożsamość 3★
66. [Przedmioty, sklep i profil gracza [144] — tekst] 특정 추출 오티스
   źródło: GachaTitle.json :: dataList[id=144].content
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
67. [Przedmioty, sklep i profil gracza [145] — tekst] 신규 특정 추출 피쿼드호 작살잡이 히스클리프 · 일등 항해사 이상
   źródło: GachaTitle.json :: dataList[id=145].content
   limit: do 120 znaków
   EN: New Target Extraction: The Pequod Harpooneer Heathcliff & First Mate Yi Sang
   PL: Nowe wyróżnione: Heathcliff (Harpunnik Pequoda) · Yi Sang (Pierwszy oficer)
68. [Przedmioty, sklep i profil gracza [146] — tekst] 특정 추출 뫼르소
   źródło: GachaTitle.json :: dataList[id=146].content
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
69. [Przedmioty, sklep i profil gracza [147] — tekst] 신규 E.G.O 특정 추출 집행 로쟈
   źródło: GachaTitle.json :: dataList[id=147].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: Pursuance for Rodion
   PL: Nowe wyróżnione E.G.O: Egzekucja (Rodion)
70. [Przedmioty, sklep i profil gracza [148] — tekst] 신규 특정 추출 남부 섕크 협회 4과 부장 싱클레어 · 4과 오티스
   źródło: GachaTitle.json :: dataList[id=148].content
   limit: do 120 znaków
   EN: New Target Extraction: Cinq South S4 Director Sinclair & S4 Outis
   PL: Nowe wyróżnione: Sinclair (dyrektor Sekcji 4 Stow. Cinq) · Outis (Sekcja 4)
71. [Przedmioty, sklep i profil gracza [149] — tekst] 특정 추출 료슈
   źródło: GachaTitle.json :: dataList[id=149].content
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [Przedmioty, sklep i profil gracza [150] — tekst] 신규 E.G.O 특정 추출 20번구의 기적
   źródło: GachaTitle.json :: dataList[id=150].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: Miracle in District 20
   PL: Nowe wyróżnione E.G.O: Cud w Dystrykcie 20
73. [Przedmioty, sklep i profil gracza [151] — tekst] 특정 추출 이상
   źródło: GachaTitle.json :: dataList[id=151].content
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
74. [Przedmioty, sklep i profil gracza [152] — tekst] 제2회 발푸르기스의 밤 특정 추출
   źródło: GachaTitle.json :: dataList[id=152].content
   limit: do 120 znaków
   EN: The 2nd Walpurgis Night Target Extraction
   PL: Wyróżnione: Druga Noc Walpurgii
75. [Przedmioty, sklep i profil gracza [153] — tekst] 특정 추출 싱클레어
   źródło: GachaTitle.json :: dataList[id=153].content
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Przedmioty, sklep i profil gracza [154] — tekst] 신규 특정 추출 남부 디에치 협회 4과 홍루 · 이상
   źródło: GachaTitle.json :: dataList[id=154].content
   limit: do 120 znaków
   EN: New Target Extraction: Dieci South Section 4 Hong Lu & Yi Sang
   PL: Nowe wyróżnione: Hong Lu · Yi Sang (Południowa Sekcja 4 Stow. Dieci)
77. [Przedmioty, sklep i profil gracza [155] — tekst] 특정 추출 그레고르
   źródło: GachaTitle.json :: dataList[id=155].content
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Przedmioty, sklep i profil gracza [156] — tekst] 신규 특정 추출 피쿼드호 선장 이스마엘
   źródło: GachaTitle.json :: dataList[id=156].content
   limit: do 120 znaków
   EN: New Target Extraction: The Pequod Captain Ishmael
   PL: Nowe wyróżnione: Ishmael (Kapitan Pequoda)
79. [Przedmioty, sklep i profil gracza [157] — tekst] 신규 E.G.O 특정 추출 소망석 돈키호테
   źródło: GachaTitle.json :: dataList[id=157].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: Wishing Cairn for Don Quixote
   PL: Nowe wyróżnione E.G.O: Kamień Życzeń (Don Quixote)
80. [Przedmioty, sklep i profil gracza [158] — tekst] 특정 추출 홍루
   źródło: GachaTitle.json :: dataList[id=158].content
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
81. [Przedmioty, sklep i profil gracza [159] — tekst] 신규 특정 추출 육참골단
   źródło: GachaTitle.json :: dataList[id=159].content
   limit: do 120 znaków
   EN: New Target Extraction: Yield My Flesh to Claim Their Bones
   PL: Nowe wyróżnione: Poświęcić ciało, by zmiażdżyć kości
82. [Przedmioty, sklep i profil gracza [160] — tekst] 특정 추출 이스마엘
   źródło: GachaTitle.json :: dataList[id=160].content
   (powtórzenie elementu 49 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [Przedmioty, sklep i profil gracza [161] — tekst] 신규 특정 추출 남부 리우 협회 4과 부장 로쟈 · 4과 료슈
   źródło: GachaTitle.json :: dataList[id=161].content
   limit: do 120 znaków
   EN: New Target Extraction: Liu South S4 Director Rodion & S4 Ryōshū
   PL: Nowe wyróżnione: Rodion (dyrektor Sekcji 4 Stow. Liu) · Ryōshū (Sekcja 4)
84. [Przedmioty, sklep i profil gracza [162] — tekst] 신규 E.G.O 특정 추출 가시 화원 그레고르
   źródło: GachaTitle.json :: dataList[id=162].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: Garden of Thorns for Gregor
   PL: Nowe wyróżnione E.G.O: Ogród Cierni (Gregor)
85. [Przedmioty, sklep i profil gracza [163] — tekst] 특정 추출 돈키호테
   źródło: GachaTitle.json :: dataList[id=163].content
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
86. [Przedmioty, sklep i profil gracza [164] — tekst] 신규 특정 추출 남부 외우피 협회 3과 히스클리프
   źródło: GachaTitle.json :: dataList[id=164].content
   limit: do 120 znaków
   EN: New Target Extraction: Öufi South Section 3 Heathcliff
   PL: Nowe wyróżnione: Heathcliff (Południowa Sekcja 3 Stow. Öufi)
87. [Przedmioty, sklep i profil gracza [7] — tekst] 시즌 4 - 3성 인격 확정 추출
   źródło: GachaTitle.json :: dataList[id=7].content
   limit: do 120 znaków
   EN: [Season 4] Assured Extraction: 3★ Identity
   PL: Sezon 4 - gwarantowana Tożsamość 3★
88. [Przedmioty, sklep i profil gracza [165] — tekst] 신규 특정 추출 워더링하이츠 치프 버틀러 오티스 · 데드레빗츠 보스 뫼르소
   źródło: GachaTitle.json :: dataList[id=165].content
   limit: do 120 znaków
   EN: New Target Extraction: Wuthering Heights Chief Butler Outis & Dead Rabbits Boss Meursault
   PL: Nowe wyróżnione: Outis (Chief Butler Wuthering Heights) · Meursault (Dead Rabbits)
89. [Przedmioty, sklep i profil gracza [166] — tekst] 특정 추출 로쟈
   źródło: GachaTitle.json :: dataList[id=166].content
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
90. [Przedmioty, sklep i profil gracza [167] — tekst] 신규 특정 추출 에드가 가문 승계자 그레고르 · 워더링하이츠 버틀러 파우스트
   źródło: GachaTitle.json :: dataList[id=167].content
   limit: do 120 znaków
   EN: New Target Extraction: Edgar Family Heir Gregor & Wuthering Heights Butler Faust
   PL: Nowe wyróżnione: Gregor (Spadkobierca Rodu Edgarów) · Faust (Butler Wuthering Heights)
91. [Przedmioty, sklep i profil gracza [168] — tekst] 특정 추출 히스클리프
   źródło: GachaTitle.json :: dataList[id=168].content
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Przedmioty, sklep i profil gracza [169] — tekst] 신규 특정 추출 에드가 가문 치프 버틀러 료슈 · 버틀러 이스마엘
   źródło: GachaTitle.json :: dataList[id=169].content
   limit: do 120 znaków
   EN: New Target Extraction: Edgar Family Chief Butler Ryōshū & Butler Ishmael
   PL: Nowe wyróżnione: Ryōshū (Chief Butler Rodu Edgarów) · Ishmael (Butler)
93. [Przedmioty, sklep i profil gracza [170] — tekst] 특정 추출 료슈
   źródło: GachaTitle.json :: dataList[id=170].content
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
94. [Przedmioty, sklep i profil gracza [171] — tekst] 제3회 발푸르기스의 밤 특정 추출
   źródło: GachaTitle.json :: dataList[id=171].content
   limit: do 120 znaków
   EN: The 3rd Walpurgis Night Target Extraction
   PL: Wyróżnione: Trzecia Noc Walpurgii
95. [Przedmioty, sklep i profil gracza [172] — tekst] 특정 추출 파우스트
   źródło: GachaTitle.json :: dataList[id=172].content
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
96. [Przedmioty, sklep i profil gracza [173] — tekst] 신규 특정 추출 약지 점묘파 스튜던트 이상 · 오티스
   źródło: GachaTitle.json :: dataList[id=173].content
   limit: do 120 znaków
   EN: New Target Extraction: The Ring Pointillist Student Yi Sang & Outis
   PL: Nowe wyróżnione: Yi Sang · Outis (Student pointylizmu Serdecznego Palca)
97. [Przedmioty, sklep i profil gracza [174] — tekst] 특정 추출 오티스
   źródło: GachaTitle.json :: dataList[id=174].content
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [Przedmioty, sklep i profil gracza [175] — tekst] 신규 E.G.O 특정 추출 낮은울음 홍루 · 싱클레어
   źródło: GachaTitle.json :: dataList[id=175].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: Cavernous Wailing for Hong Lu & Sinclair
   PL: Nowe wyróżnione E.G.O: Głuche Zawodzenie (Hong Lu · Sinclair)
99. [Przedmioty, sklep i profil gracza [176] — tekst] 특정 추출 뫼르소
   źródło: GachaTitle.json :: dataList[id=176].content
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [Przedmioty, sklep i profil gracza [177] — tekst] 신규 특정 추출 시간살인시간
   źródło: GachaTitle.json :: dataList[id=177].content
   limit: do 120 znaków
   EN: New Target Extraction: Timekilling Time
   PL: Nowe wyróżnione: Czas zabijania czasu
101. [Przedmioty, sklep i profil gracza [178] — tekst] 특정 추출 이상
   źródło: GachaTitle.json :: dataList[id=178].content
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Przedmioty, sklep i profil gracza [179] — tekst] 신규 특정 추출 T사 3등급 징수직 직원 돈키호테 · 2등급 징수직 직원 로쟈
   źródło: GachaTitle.json :: dataList[id=179].content
   limit: do 140 znaków
   EN: New Target Extraction: T Corp. Class 3 Collection Staff Don Quixote & Class 2 Collection Staff Rodion
   PL: Nowe wyróżnione: Don Quixote (3. klasy) · Rodion (2. klasy), poborcy T Corp.
103. [Przedmioty, sklep i profil gracza [180] — tekst] 특정 추출 싱클레어
   źródło: GachaTitle.json :: dataList[id=180].content
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
104. [Przedmioty, sklep i profil gracza [181] — tekst] 신규 인격 · E.G.O 특정 추출 남부 디에치 협회 4과 부장 뫼르소 · 경멸, 경외 료슈
   źródło: GachaTitle.json :: dataList[id=181].content
   limit: do 120 znaków
   EN: New Target Extraction: Dieci South S4 Director Meursault & Contempt, Awe Ryōshū
   PL: Nowe wyróżnione Tożsamość i E.G.O: Meursault (dyrektor Dieci) · Ryōshū (Pogarda, Bojaźń)
105. [Przedmioty, sklep i profil gracza [182] — tekst] 특정 추출 그레고르
   źródło: GachaTitle.json :: dataList[id=182].content
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Przedmioty, sklep i profil gracza [183] — tekst] 신규 인격 · E.G.O 특정 추출 W사 3등급 정리 요원 팀장 오티스 · 흉탄 히스클리프
   źródło: GachaTitle.json :: dataList[id=183].content
   limit: do 120 znaków
   EN: New Target Extraction: W Corp. L3 Cleanup Captain Outis & Fell Bullet Heathcliff
   PL: Nowe wyróżnione Tożsamość i E.G.O: Outis (W Corp.) · Heathcliff (Złowieszcza Kula)
107. [Przedmioty, sklep i profil gracza [184] — tekst] 특정 추출 홍루
   źródło: GachaTitle.json :: dataList[id=184].content
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
108. [Przedmioty, sklep i profil gracza [185] — tekst] 신규 인격 · E.G.O 특정 추출 멀티크랙 사무소 대표 파우스트 · 차원찢개 오티스
   źródło: GachaTitle.json :: dataList[id=185].content
   limit: do 120 znaków
   EN: New Target Extraction: MultiCrack Office Rep Faust & Dimension Shredder Outis
   PL: Nowe wyróżnione Tożsamość i E.G.O: Faust (Biuro MultiCrack) · Outis (Rozdzieracz Wymiarów)
109. [Przedmioty, sklep i profil gracza [186] — tekst] 특정 추출 이스마엘
   źródło: GachaTitle.json :: dataList[id=186].content
   (powtórzenie elementu 49 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [Przedmioty, sklep i profil gracza [187] — tekst] 신규 인격 특정 추출 와일드헌트 히스클리프
   źródło: GachaTitle.json :: dataList[id=187].content
   limit: do 120 znaków
   EN: New Target Extraction: Wild Hunt Heathcliff
   PL: Nowe wyróżnione: Heathcliff (Wild Hunt)
111. [Przedmioty, sklep i profil gracza [188] — tekst] 특정 추출 돈키호테
   źródło: GachaTitle.json :: dataList[id=188].content
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [Przedmioty, sklep i profil gracza [189] — tekst] 제4회 발푸르기스의 밤 특정 추출
   źródło: GachaTitle.json :: dataList[id=189].content
   limit: do 120 znaków
   EN: The 4th Walpurgis Night Target Extraction
   PL: Wyróżnione: Czwarta Noc Walpurgii
113. [Przedmioty, sklep i profil gracza [190] — tekst] 특정 추출 료슈
   źródło: GachaTitle.json :: dataList[id=190].content
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [Przedmioty, sklep i profil gracza [191] — tekst] 신규 인격 · E.G.O 특정 추출 북부 제바찌 협회 3과 로쟈 · 지난 날 이스마엘
   źródło: GachaTitle.json :: dataList[id=191].content
   limit: do 120 znaków
   EN: New Identity & E.G.O Target Extraction: Devyat' North Section 3 Rodion & Bygone Days Ishmael
   PL: Nowe wyróżnione Tożsamość i E.G.O: Rodion (Stow. Devyat') · Ishmael (Minione Dni)
115. [Przedmioty, sklep i profil gracza [192] — tekst] 신규 인격 특정 추출 서부 츠바이 협회 3과 이스마엘
   źródło: GachaTitle.json :: dataList[id=192].content
   limit: do 120 znaków
   EN: New Target Extraction: Zwei West Section 3 Ishmael
   PL: Nowe wyróżnione: Ishmael (Zachodnia Sekcja 3 Stow. Zwei)
116. [Przedmioty, sklep i profil gracza [193] — tekst] 특정 추출 파우스트
   źródło: GachaTitle.json :: dataList[id=193].content
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Przedmioty, sklep i profil gracza [194] — tekst] 신규 인격 특정 추출 서부 섕크 협회 3과 뫼르소 · 서부 츠바이 협회 3과 싱클레어
   źródło: GachaTitle.json :: dataList[id=194].content
   limit: do 120 znaków
   EN: New Target Extraction: Cinq West Section 3 Meursault & Zwei West Section 3 Sinclair
   PL: Nowe wyróżnione: Meursault (Stow. Cinq) · Sinclair (Stow. Zwei), Sekcje Zachodnie 3
118. [Przedmioty, sklep i profil gracza [195] — tekst] 신규 인격 특정 추출 라만차랜드 이발사 오티스 · 송곳니 사냥 사무소 해결사 홍루
   źródło: GachaTitle.json :: dataList[id=195].content
   limit: do 120 znaków
   EN: New Target Extraction: The Barber of La Manchaland Outis & Fanghunt Office Fixer Hong Lu
   PL: Nowe wyróżnione: Outis (Balwierz La Manchalandu) · Hong Lu (Biuro Łowców Kłów)
119. [Przedmioty, sklep i profil gracza [8] — tekst] 시즌 5 - 3성 인격 확정 추출
   źródło: GachaTitle.json :: dataList[id=8].content
   limit: do 120 znaków
   EN: [Season 5] Assured Extraction: 3★ Identity
   PL: Sezon 5 - gwarantowana Tożsamość 3★
120. [Przedmioty, sklep i profil gracza [196] — tekst] 특정 추출 로쟈
   źródło: GachaTitle.json :: dataList[id=196].content
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
121. [Przedmioty, sklep i profil gracza [197] — tekst] 신규 인격 특정 추출 라만차랜드 신부 그레고르
   źródło: GachaTitle.json :: dataList[id=197].content
   limit: do 120 znaków
   EN: New Target Extraction: The Priest of La Manchaland Gregor
   PL: Nowe wyróżnione: Gregor (Ksiądz La Manchalandu)
122. [Przedmioty, sklep i profil gracza [198] — tekst] 특정 추출 뫼르소
   źródło: GachaTitle.json :: dataList[id=198].content
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
123. [Przedmioty, sklep i profil gracza [199] — tekst] 신규 인격 · E.G.O 특정 추출 라만차랜드 공주 로쟈 · 흉탄 이상
   źródło: GachaTitle.json :: dataList[id=199].content
   limit: do 130 znaków
   EN: New Identity & E.G.O Target Extraction: The Princess of La Manchaland Rodion & Fell Bullet Yi Sang
   PL: Nowe wyróżnione Tożsamość i E.G.O: Rodion (Księżniczka La Manchalandu) · Yi Sang (Złowieszcza Kula)
124. [Przedmioty, sklep i profil gracza [200] — tekst] 특정 추출 오티스
   źródło: GachaTitle.json :: dataList[id=200].content
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Przedmioty, sklep i profil gracza [201] — tekst] 신규 인격 · E.G.O  특정 추출 북부 제뱌찌 협회 3과 싱클레어 · 쏠린 관성 히스클리프
   źródło: GachaTitle.json :: dataList[id=201].content
   limit: do 140 znaków
   EN: New Identity & E.G.O Target Extraction: Devyat' North Section 3 Sinclair & Asymmetrical Inertia Heathcliff
   PL: Nowe wyróżnione Tożsamość i E.G.O: Sinclair (Stow. Devyat') · Heathcliff (Przechylona Bezwładność)
126. [Przedmioty, sklep i profil gracza [202] — tekst] 특정 추출 이상
   źródło: GachaTitle.json :: dataList[id=202].content
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [Przedmioty, sklep i profil gracza [203] — tekst] 신규 인격 특정 추출 라만차랜드 실장 돈키호테
   źródło: GachaTitle.json :: dataList[id=203].content
   limit: do 120 znaków
   EN: New Target Extraction: The Manager of La Manchaland Don Quixote
   PL: Nowe wyróżnione: Don Quixote (Zarządca La Manchalandu)
128. [Przedmioty, sklep i profil gracza [204] — tekst] 특정 추출 히스클리프
   źródło: GachaTitle.json :: dataList[id=204].content
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Przedmioty, sklep i profil gracza [205] — tekst] 신규 E.G.O 특정 추출 20번구의 기적 BokGak
   źródło: GachaTitle.json :: dataList[id=205].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: Miracle in District 20 BokGak
   PL: Nowe wyróżnione E.G.O: Cud w Dystrykcie 20 BokGak
130. [Przedmioty, sklep i profil gracza [206] — tekst] 특정 추출 싱클레어
   źródło: GachaTitle.json :: dataList[id=206].content
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
131. [Przedmioty, sklep i profil gracza [207] — tekst] 제5회 발푸르기스의 밤 특정 추출
   źródło: GachaTitle.json :: dataList[id=207].content
   limit: do 120 znaków
   EN: The 5th Walpurgis Night Target Extraction
   PL: Wyróżnione: Piąta Noc Walpurgii
132. [Przedmioty, sklep i profil gracza [208] — tekst] 특정 추출 그레고르
   źródło: GachaTitle.json :: dataList[id=208].content
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Przedmioty, sklep i profil gracza [209] — tekst] 신규 특정 추출 LCB 정기검진
   źródło: GachaTitle.json :: dataList[id=209].content
   limit: do 120 znaków
   EN: New Target Extraction: LCB Regular Check-up
   PL: Nowe wyróżnione: Okresowe badania LCB
134. [Przedmioty, sklep i profil gracza [210] — tekst] 특정 추출 검계 · 흑운회
   źródło: GachaTitle.json :: dataList[id=210].content
   limit: do 120 znaków
   EN: Target Extraction: Blade Lineage & Kurokumo Clan
   PL: Wyróżnione: Ród Ostrza · Klan Kurokumo
135. [Przedmioty, sklep i profil gracza [211] — tekst] 신규 특정 추출 흑운회 부조장 이스마엘
   źródło: GachaTitle.json :: dataList[id=211].content
   limit: do 120 znaków
   EN: New Target Extraction: Kurokumo Clan Captain Ishmael
   PL: Nowe wyróżnione: Ishmael (Wicedowódca Klanu Kurokumo)
136. [Przedmioty, sklep i profil gracza [212] — tekst] 특정 추출 료슈
   źródło: GachaTitle.json :: dataList[id=212].content
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Przedmioty, sklep i profil gracza [213] — tekst] 신규 인격 · E.G.O 특정 추출 남부 리우 협회 3과 이상 · 흉통 파우스트
   źródło: GachaTitle.json :: dataList[id=213].content
   limit: do 120 znaków
   EN: New Identity & E.G.O Target Extraction: Liu South Section 3 Yi Sang & Thoracalgia Faust
   PL: Nowe wyróżnione Tożsamość i E.G.O: Yi Sang (Stow. Liu) · Faust (Ból w Piersi)
138. [Przedmioty, sklep i profil gracza [214] — tekst] 특정 추출 파우스트
   źródło: GachaTitle.json :: dataList[id=214].content
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [Przedmioty, sklep i profil gracza [215] — tekst] 신규 특정 추출 불주먹 사무소 생존자 그레고르 · 동부 섕크 협회 3과 돈키호테
   źródło: GachaTitle.json :: dataList[id=215].content
   limit: do 120 znaków
   EN: New Target Extraction: Firefist Office Survivor Gregor & Cinq East Section 3 Don Quixote
   PL: Nowe wyróżnione: Gregor (ocalały z Biura Ognista Pięść) · Don Quixote (Stow. Cinq)
140. [Przedmioty, sklep i profil gracza [216] — tekst] 특정 추출 홍루
   źródło: GachaTitle.json :: dataList[id=216].content
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
141. [Przedmioty, sklep i profil gracza [217] — tekst] 신규 특정 추출 심야청소
   źródło: GachaTitle.json :: dataList[id=217].content
   limit: do 120 znaków
   EN: New Target Extraction: Nocturnal Sweeping
   PL: Nowe wyróżnione: Nocne zamiatanie
142. [Przedmioty, sklep i profil gracza [218] — tekst] 특정 추출 돈키호테
   źródło: GachaTitle.json :: dataList[id=218].content
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
143. [Przedmioty, sklep i profil gracza [219] — tekst] 신규 특정 추출 중지 작은 아우 싱클레어
   źródło: GachaTitle.json :: dataList[id=219].content
   limit: do 120 znaków
   EN: New Target Extraction: The Middle Little Brother Sinclair
   PL: Nowe wyróżnione: Sinclair (Młodszy Brat Środkowego Palca)
144. [Przedmioty, sklep i profil gracza [220] — tekst] 특정 추출 이스마엘
   źródło: GachaTitle.json :: dataList[id=220].content
   (powtórzenie elementu 49 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
145. [Przedmioty, sklep i profil gracza [221] — tekst] 신규 E.G.O 특정 추출 지정 재판 로쟈
   źródło: GachaTitle.json :: dataList[id=221].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: Indicant's Trial for Rodion
   PL: Nowe wyróżnione E.G.O: Wyznaczony Sąd (Rodion)
146. [Przedmioty, sklep i profil gracza [222] — tekst] 특정 추출 싱클레어
   źródło: GachaTitle.json :: dataList[id=222].content
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
147. [Przedmioty, sklep i profil gracza [223] — tekst] 신규 특정 추출 R사 제 4무리 순록팀 홍루
   źródło: GachaTitle.json :: dataList[id=223].content
   limit: do 120 znaków
   EN: New Target Extraction: R Corp. 4th Pack Reindeer Hong Lu
   PL: Nowe wyróżnione: Hong Lu (Zespół Reniferów 4. Stada R Corp.)
148. [Przedmioty, sklep i profil gracza [9] — tekst] 시즌 6 - 3성 인격 확정 추출
   źródło: GachaTitle.json :: dataList[id=9].content
   limit: do 120 znaków
   EN: [Season 6] Assured Extraction: 3★ Identity
   PL: Sezon 6 - gwarantowana Tożsamość 3★
149. [Przedmioty, sklep i profil gracza [224] — tekst] 특정 추출 오티스
   źródło: GachaTitle.json :: dataList[id=224].content
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
150. [Przedmioty, sklep i profil gracza [225] — tekst] 신규 특정 추출 흑수 - 사 로쟈 · 그레고르
   źródło: GachaTitle.json :: dataList[id=225].content
   limit: do 120 znaków
   EN: New Target Extraction: Heishou Pack - Si Branch Rodion & Gregor
   PL: Nowe wyróżnione: Rodion · Gregor (Wataha Heishou - Gałąź Si)
151. [Przedmioty, sklep i profil gracza [226] — tekst] 신규 특정 추출 흑수 - 묘 필두 파우스트
   źródło: GachaTitle.json :: dataList[id=226].content
   limit: do 120 znaków
   EN: New Target Extraction: Heishou Pack - Mao Branch Adept Faust
   PL: Nowe wyróżnione: Faust (Wataha Heishou - Przodownik Gałęzi Mao)
152. [Przedmioty, sklep i profil gracza [227] — tekst] 특정 추출 히스클리프
   źródło: GachaTitle.json :: dataList[id=227].content
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
153. [Przedmioty, sklep i profil gracza [228] — tekst] 신규 특정 추출 가주 후보 이스마엘
   źródło: GachaTitle.json :: dataList[id=228].content
   limit: do 120 znaków
   EN: New Target Extraction: Family Hierarch Candidate Ishmael
   PL: Nowe wyróżnione: Ishmael (Kandydat na głowę rodu)
154. [Przedmioty, sklep i profil gracza [229] — tekst] 특정 추출 로쟈
   źródło: GachaTitle.json :: dataList[id=229].content
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
155. [Przedmioty, sklep i profil gracza [230] — tekst] 신규 특정 추출 동부 엄지 카포 IIII 뫼르소 · 솔다토 II 싱클레어
   źródło: GachaTitle.json :: dataList[id=230].content
   limit: do 120 znaków
   EN: New Target Extraction: The Thumb East Capo IIII Meursault & Soldato II Sinclair
   PL: Nowe wyróżnione: Meursault (Capo IIII Kciuka) · Sinclair (Soldato II)
156. [Przedmioty, sklep i profil gracza [231] — tekst] 특정 추출 라만차랜드 - 혈귀
   źródło: GachaTitle.json :: dataList[id=231].content
   limit: do 120 znaków
   EN: Target Extraction: La Manchaland - Bloodfiends
   PL: Wyróżnione: La Manchaland - krwiopijcy
157. [Przedmioty, sklep i profil gracza [232] — tekst] 신규 특정 추출 N사 E.G.O::흉탄 이상
   źródło: GachaTitle.json :: dataList[id=232].content
   limit: do 120 znaków
   EN: New Target Extraction: N Corp. E.G.O::Fell Bullet Yi Sang
   PL: Nowe wyróżnione: N Corp. E.G.O:: Złowieszcza Kula: Yi Sang
158. [Przedmioty, sklep i profil gracza [233] — tekst] 제1·2회 발푸르기스의 밤 특정 추출 BokGak
   źródło: GachaTitle.json :: dataList[id=233].content
   limit: do 120 znaków
   EN: The 1st & 2nd Walpurgis Night Target Extraction BokGak
   PL: Wyróżnione: 1. i 2. Noc Walpurgii BokGak
159. [Przedmioty, sklep i profil gracza [234] — tekst] 제6회 발푸르기스의 밤 특정 추출
   źródło: GachaTitle.json :: dataList[id=234].content
   limit: do 120 znaków
   EN: The 6th Walpurgis Night Target Extraction
   PL: Wyróżnione: Szósta Noc Walpurgii
160. [Przedmioty, sklep i profil gracza [235] — tekst] 특정 추출 이상
   źródło: GachaTitle.json :: dataList[id=235].content
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
161. [Przedmioty, sklep i profil gracza [236] — tekst] 신규 특정 추출 시간살인시간 BokGak
   źródło: GachaTitle.json :: dataList[id=236].content
   limit: do 120 znaków
   EN: New Target Extraction: Timekilling Time BokGak
   PL: Nowe wyróżnione: Czas zabijania czasu BokGak
162. [Przedmioty, sklep i profil gracza [237] — tekst] 특정 추출 흑수
   źródło: GachaTitle.json :: dataList[id=237].content
   limit: do 120 znaków
   EN: Target Extraction: Heishou Pack
   PL: Wyróżnione: Wataha Heishou
163. [Przedmioty, sklep i profil gracza [238] — tekst] 신규 특정 추출 홍원 군주 홍루
   źródło: GachaTitle.json :: dataList[id=238].content
   limit: do 120 znaków
   EN: New Target Extraction: The Lord of Hongyuan Hong Lu
   PL: Nowe wyróżnione: Hong Lu (Władca Hongyuan)
164. [Przedmioty, sklep i profil gracza [239] — tekst] 특정 추출 이스마엘
   źródło: GachaTitle.json :: dataList[id=239].content
   (powtórzenie elementu 49 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
165. [Przedmioty, sklep i profil gracza [240] — tekst] 신규 특정 추출 절차탁춘
   źródło: GachaTitle.json :: dataList[id=240].content
   limit: do 120 znaków
   EN: New Target Extraction: Spring Cultivation
   PL: Nowe wyróżnione: Wiosenne szlify
166. [Przedmioty, sklep i profil gracza [241] — tekst] 특정 추출 뫼르소
   źródło: GachaTitle.json :: dataList[id=241].content
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
167. [Przedmioty, sklep i profil gracza [242] — tekst] 신규 특정 추출 N사 E.G.O::경멸, 경외 료슈
   źródło: GachaTitle.json :: dataList[id=242].content
   limit: do 120 znaków
   EN: New Target Extraction: N Corp. E.G.O::Contempt, Awe Ryōshū
   PL: Nowe wyróżnione: N Corp. E.G.O:: Pogarda, Bojaźń: Ryōshū
168. [Przedmioty, sklep i profil gracza [243] — tekst] 특정 추출 돈키호테
   źródło: GachaTitle.json :: dataList[id=243].content
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
169. [Przedmioty, sklep i profil gracza [244] — tekst] 신규 E.G.O 특정 추출 선의의 순례
   źródło: GachaTitle.json :: dataList[id=244].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: Pilgrimage of Compassion
   PL: Nowe wyróżnione E.G.O: Pielgrzymka dobrej woli
170. [Przedmioty, sklep i profil gracza [245] — tekst] 특정 추출 그레고르
   źródło: GachaTitle.json :: dataList[id=245].content
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
171. [Przedmioty, sklep i profil gracza [246] — tekst] 신규 특정 추출 동부 시 협회 3과 파우스트
   źródło: GachaTitle.json :: dataList[id=246].content
   limit: do 120 znaków
   EN: New Target Extraction: Shi East Section 3 Faust
   PL: Nowe wyróżnione: Faust (Wschodnia Sekcja 3 Stow. Shi)
172. [Przedmioty, sklep i profil gracza [247] — tekst] 특정 추출 W사
   źródło: GachaTitle.json :: dataList[id=247].content
   limit: do 120 znaków
   EN: Target Extraction: W Corp.
   PL: Wyróżnione: W Corp.
173. [Przedmioty, sklep i profil gracza [248] — tekst] 신규 특정 추출 워프특급 살인사건 BokGak
   źródło: GachaTitle.json :: dataList[id=248].content
   limit: do 120 znaków
   EN: New Target Extraction: Murder on the WARP Express BokGak
   PL: Nowe wyróżnione: Morderstwo w Warp Expressie BokGak
174. [Przedmioty, sklep i profil gracza [249] — tekst] 제2·3회 발푸르기스의 밤 특정 추출 BokGak
   źródło: GachaTitle.json :: dataList[id=249].content
   limit: do 120 znaków
   EN: The 2nd & 3rd Walpurgis Night Target Extraction BokGak
   PL: Wyróżnione: 2. i 3. Noc Walpurgii BokGak
175. [Przedmioty, sklep i profil gracza [250] — tekst] 제7회 발푸르기스의 밤 특정 추출
   źródło: GachaTitle.json :: dataList[id=250].content
   limit: do 120 znaków
   EN: The 7th Walpurgis Night Target Extraction
   PL: Wyróżnione: Siódma Noc Walpurgii
176. [Przedmioty, sklep i profil gracza [251] — tekst] 특정 추출 홍루
   źródło: GachaTitle.json :: dataList[id=251].content
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Przedmioty, sklep i profil gracza [252] — tekst] 신규 특정 추출 흑수 - 유 필두 히스클리프 · 흑수 미 돈키호테
   źródło: GachaTitle.json :: dataList[id=252].content
   limit: do 120 znaków
   EN: New Target Extraction: Heishou Pack - You Branch Adept Heathcliff & Wei Branch Don Quixote
   PL: Nowe wyróżnione: Heathcliff (Heishou - Gałąź You) · Don Quixote (Heishou - Gałąź Wei)
178. [Przedmioty, sklep i profil gracza [253] — tekst] 특정 추출 이스마엘
   źródło: GachaTitle.json :: dataList[id=253].content
   (powtórzenie elementu 49 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
179. [Przedmioty, sklep i profil gracza [254] — tekst] 신규 특정 추출 홍원 방랑무사 료슈
   źródło: GachaTitle.json :: dataList[id=254].content
   limit: do 120 znaków
   EN: New Target Extraction: Drifting Blade of Hongyuan Ryōshū
   PL: Nowe wyróżnione: Ryōshū (Wędrowny szermierz z Hongyuan)
180. [Przedmioty, sklep i profil gracza [255] — tekst] 특정 추출 오티스
   źródło: GachaTitle.json :: dataList[id=255].content
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
181. [Przedmioty, sklep i profil gracza [256] — tekst] 신규 특정 추출 R사 제 4무리 순록팀 로쟈
   źródło: GachaTitle.json :: dataList[id=256].content
   limit: do 120 znaków
   EN: New Target Extraction: R Corp. 4th Pack Reindeer Rodion
   PL: Nowe wyróżnione: Rodion (Zespół Reniferów 4. Stada R Corp.)
182. [Przedmioty, sklep i profil gracza [10] — tekst] 시즌 7 - 3성 인격 확정 추출
   źródło: GachaTitle.json :: dataList[id=10].content
   limit: do 120 znaków
   EN: [Season 7] Assured Extraction: 3★ Identity
   PL: Sezon 7 - gwarantowana Tożsamość 3★
183. [Przedmioty, sklep i profil gracza [257] — tekst] 특정 추출 료슈
   źródło: GachaTitle.json :: dataList[id=257].content
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Przedmioty, sklep i profil gracza [258] — tekst] 신규 특정 추출 검지 수행자:【쪽지】 파우스트 · LCA 우제트 선봉 3팀 팀장 오티스
   źródło: GachaTitle.json :: dataList[id=258].content
   limit: do 140 znaków
   EN: New Target Extraction: The Index Proselyte:【Paper Slip】 Faust & LCA Udjat Vanguard Team 3 Leader Outis
   PL: Nowe wyróżnione: Faust (Prozelita Wskaziciela: [Karteczka]) · Outis (LCA Udjat)
185. [Przedmioty, sklep i profil gracza [259] — tekst] 신규 특정 추출 검지 대행자 - 개화 E.G.O::대행 돈키호테
   źródło: GachaTitle.json :: dataList[id=259].content
   limit: do 120 znaków
   EN: New Target Extraction: The Index Proxy - Effloresced E.G.O::Procuration Don Quixote
   PL: Nowe wyróżnione: Don Quixote (Pełnomocnik Wskaziciela - Pełnomocnictwo)
186. [Przedmioty, sklep i profil gracza [260] — tekst] 특정 추출 로쟈
   źródło: GachaTitle.json :: dataList[id=260].content
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
187. [Przedmioty, sklep i profil gracza [261] — tekst] 신규 특정 추출 거미집 중지 제자 이스마엘
   źródło: GachaTitle.json :: dataList[id=261].content
   limit: do 120 znaków
   EN: New Target Extraction: The House of Spiders: The Middle Apprentice Ishmael
   PL: Nowe wyróżnione: Ishmael (Dom Pająków: Uczennica Środkowego Palca)
188. [Przedmioty, sklep i profil gracza [262] — tekst] 특정 추출 파우스트
   źródło: GachaTitle.json :: dataList[id=262].content
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Przedmioty, sklep i profil gracza [263] — tekst] 신규 특정 추출 거미집 소지 제자 싱클레어 · 로보토미 E.G.O::램프 그레고르
   źródło: GachaTitle.json :: dataList[id=263].content
   limit: do 140 znaków
   EN: New Target Extraction: The House of Spiders: The Pinky Apprentice Sinclair & Lobotomy E.G.O::Lamp Gregor
   PL: Nowe wyróżnione: Sinclair (Dom Pająków: Uczeń Małego Palca) · Gregor (E.G.O:: Lampa)
190. [Przedmioty, sklep i profil gracza [264] — tekst] 특정 추출 홍루
   źródło: GachaTitle.json :: dataList[id=264].content
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
191. [Przedmioty, sklep i profil gracza [265] — tekst] 특정 추출 홍원
   źródło: GachaTitle.json :: dataList[id=265].content
   limit: do 120 znaków
   EN: Target Extraction: Hongyuan
   PL: Wyróżnione: Hongyuan
192. [Przedmioty, sklep i profil gracza [266] — tekst] 신규 특정 추출 거미집 검지 아비 이상
   źródło: GachaTitle.json :: dataList[id=266].content
   limit: do 120 znaków
   EN: New Target Extraction: The House of Spiders: The Index Nursefather Yi Sang
   PL: Nowe wyróżnione: Yi Sang (Dom Pająków: Ojciec Wskaziciela)
193. [Przedmioty, sklep i profil gracza [267] — tekst] 제3·4회 발푸르기스의 밤 특정 추출 BokGak
   źródło: GachaTitle.json :: dataList[id=267].content
   limit: do 120 znaków
   EN: The 3rd & 4th Walpurgis Night Target Extraction BokGak
   PL: Wyróżnione: 3. i 4. Noc Walpurgii BokGak
194. [Przedmioty, sklep i profil gracza [268] — tekst] 제8회 발푸르기스의 밤 특정 추출
   źródło: GachaTitle.json :: dataList[id=268].content
   limit: do 120 znaków
   EN: The 8th Walpurgis Night Target Extraction
   PL: Wyróżnione: Ósma Noc Walpurgii
195. [Przedmioty, sklep i profil gracza [269] — tekst] 특정 추출 히스클리프
   źródło: GachaTitle.json :: dataList[id=269].content
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
196. [Przedmioty, sklep i profil gracza [270] — tekst] 신규 특정 추출 LCB 정기검진 BokGak
   źródło: GachaTitle.json :: dataList[id=270].content
   limit: do 120 znaków
   EN: New Target Extraction: LCB Regular Check-up BokGak
   PL: Nowe wyróżnione: Okresowe badania LCB BokGak
197. [Przedmioty, sklep i profil gracza [271] — tekst] 특정 추출 이상
   źródło: GachaTitle.json :: dataList[id=271].content
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Przedmioty, sklep i profil gracza [272] — tekst] 신규 특정 추출 거미집 약지 아비 홍루 · 약지 제자 파우스트
   źródło: GachaTitle.json :: dataList[id=272].content
   limit: do 120 znaków
   EN: New Target Extraction: The House of Spiders: The Ring Nursefather Hong Lu & Apprentice Faust
   PL: Nowe wyróżnione: Dom Pająków: Hong Lu (Ojciec) · Faust (Uczeń Serdecznego Palca)
199. [Przedmioty, sklep i profil gracza [273] — tekst] 특정 추출 돈키호테
   źródło: GachaTitle.json :: dataList[id=273].content
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Przedmioty, sklep i profil gracza [274] — tekst] 신규 인격 특정 추출 타래 엮기
   źródło: GachaTitle.json :: dataList[id=274].content
   limit: do 120 znaków
   EN: New Identity Target Extraction: Twining Threads
   PL: Nowe wyróżnione: Splatanie nici
201. [Przedmioty, sklep i profil gracza [275] — tekst] 특정 추출 뫼르소
   źródło: GachaTitle.json :: dataList[id=275].content
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Przedmioty, sklep i profil gracza [276] — tekst] 신규 인격 특정 추출 심야청소 BokGak
   źródło: GachaTitle.json :: dataList[id=276].content
   limit: do 120 znaków
   EN: New Target Extraction: Nocturnal Sweeping BokGak
   PL: Nowe wyróżnione: Nocne zamiatanie BokGak
203. [Przedmioty, sklep i profil gracza [277] — tekst] 특정 추출 싱클레어
   źródło: GachaTitle.json :: dataList[id=277].content
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
204. [Przedmioty, sklep i profil gracza [278] — tekst] 신규 인격 특정 추출 거미집의 검 료슈
   źródło: GachaTitle.json :: dataList[id=278].content
   limit: do 120 znaków
   EN: New Identity Target Extraction: Blade of the House of Spiders Ryōshū
   PL: Nowe wyróżnione: Ryōshū (Ostrze Domu Pająków)
205. [Przedmioty, sklep i profil gracza [279] — tekst] 특정 추출 이스마엘
   źródło: GachaTitle.json :: dataList[id=279].content
   (powtórzenie elementu 49 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Przedmioty, sklep i profil gracza [280] — tekst] 신규 인격 특정 추출 거미집 중지 아비 오티스
   źródło: GachaTitle.json :: dataList[id=280].content
   limit: do 120 znaków
   EN: New Identity Target Extraction: The House of Spiders: The Middle Nursefather Outis
   PL: Nowe wyróżnione: Outis (Dom Pająków: Ojciec Środkowego Palca)
207. [Przedmioty, sklep i profil gracza [281] — tekst] 특정 추출 그레고르
   źródło: GachaTitle.json :: dataList[id=281].content
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [Przedmioty, sklep i profil gracza [282] — tekst] 신규 인격 · E.G.O 특정 추출 경험기억
   źródło: GachaTitle.json :: dataList[id=282].content
   limit: do 120 znaków
   EN: New Identity & E.G.O Target Extraction - Mnestic Experience
   PL: Nowe wyróżnione Tożsamość i E.G.O: Pamięć doświadczeń
209. [Przedmioty, sklep i profil gracza [283] — tekst] 특정 추출 오티스
   źródło: GachaTitle.json :: dataList[id=283].content
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
210. [Przedmioty, sklep i profil gracza [284] — tekst] 신규 인격 특정 추출 거미집 엄지 아비 로쟈 · 엄지 제자 히스클리프
   źródło: GachaTitle.json :: dataList[id=284].content
   limit: do 140 znaków
   EN: New Identity Target Extraction: The House of Spiders: The Thumb Nursefather Rodion & Apprentice Heathcliff
   PL: Nowe wyróżnione: Dom Pająków: Rodion (Ojciec) · Heathcliff (Uczeń Kciuka)
211. [Przedmioty, sklep i profil gracza [285] — tekst] 제4·5회 발푸르기스의 밤 특정 추출 BokGak
   źródło: GachaTitle.json :: dataList[id=285].content
   limit: do 120 znaków
   EN: The 4th & 5th Walpurgis Night Target Extraction BokGak
   PL: Wyróżnione: 4. i 5. Noc Walpurgii BokGak
212. [Przedmioty, sklep i profil gracza [286] — tekst] 제9회 발푸르기스의 밤 특정 추출
   źródło: GachaTitle.json :: dataList[id=286].content
   limit: do 120 znaków
   EN: The 9th Walpurgis Night Target Extraction
   PL: Wyróżnione: Dziewiąta Noc Walpurgii
213. [Przedmioty, sklep i profil gracza [287] — tekst] 특정 추출 로쟈
   źródło: GachaTitle.json :: dataList[id=287].content
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
214. [Przedmioty, sklep i profil gracza [288] — tekst] 신규 인격 특정 추출 LCE E.G.O::차원찢개 이상
   źródło: GachaTitle.json :: dataList[id=288].content
   limit: do 120 znaków
   EN: New Identity Target Extraction: LCE E.G.O::Dimension Shredder Yi Sang
   PL: Nowe wyróżnione: Yi Sang (LCE E.G.O:: Rozdzieracz Wymiarów)
215. [Przedmioty, sklep i profil gracza [289] — tekst] 특정 추출 홍루
   źródło: GachaTitle.json :: dataList[id=289].content
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
216. [Przedmioty, sklep i profil gracza [290] — tekst] 신규 E.G.O 특정 추출 난 가위를 낼게, 너는? 돈키호테
   źródło: GachaTitle.json :: dataList[id=290].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: I'll Go fer Scissors, How 'Bout You? Don Quixote
   PL: Nowe wyróżnione E.G.O: Ja pokażę nożyce, a ty? (Don Quixote)
217. [Przedmioty, sklep i profil gracza [291] — tekst] 특정 추출 파우스트
   źródło: GachaTitle.json :: dataList[id=291].content
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
218. [Przedmioty, sklep i profil gracza [292] — tekst] 신규 인격 특정 추출 동부 섕크 협회 3과 홍루
   źródło: GachaTitle.json :: dataList[id=292].content
   limit: do 120 znaków
   EN: New Target Extraction: Cinq East Section 3 Hong Lu
   PL: Nowe wyróżnione: Hong Lu (Wschodnia Sekcja 3 Stow. Cinq)
219. [Przedmioty, sklep i profil gracza [293] — tekst] 특정 추출 료슈
   źródło: GachaTitle.json :: dataList[id=293].content
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
220. [Przedmioty, sklep i profil gracza [294] — tekst] 신규 E.G.O 특정 추출 입주 신고 그레고르
   źródło: GachaTitle.json :: dataList[id=294].content
   limit: do 120 znaków
   EN: New E.G.O Target Extraction: Move-in Reg. Gregor
   PL: Nowe wyróżnione E.G.O: Zameldowanie (Gregor)
221. [Przedmioty, sklep i profil gracza [295] — tekst] 특정 추출 뫼르소
   źródło: GachaTitle.json :: dataList[id=295].content
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
222. [Przedmioty, sklep i profil gracza [296] — tekst] 신규 인격 특정 추출 오트쿠튀르::르루주 부티크 이스마엘 · 오트쿠튀르::르누아르 신발관 료슈
   źródło: GachaTitle.json :: dataList[id=296].content
   limit: do 120 znaków
   EN: New Identity Target Extraction: Boutique du Rouge Ishmael & Le Noir Footwear Hall Ryōshū
   PL: Nowe wyróżnione: Haute Couture: Ishmael (Boutique du Rouge) · Ryōshū (Le Noir)
223. [Przedmioty, sklep i profil gracza [297] — tekst] 신규 인격 특정 추출 오트쿠튀르::수선실 로쟈
   źródło: GachaTitle.json :: dataList[id=297].content
   limit: do 120 znaków
   EN: New Identity Target Extraction: Haute Couture::Alteration Shop Rodion
   PL: Nowe wyróżnione: Rodion (Haute Couture:: Pracownia przeróbek)
224. [Przedmioty, sklep i profil gracza [298] — tekst] 특정 추출 그레고르
   źródło: GachaTitle.json :: dataList[id=298].content
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
225. [Przedmioty, sklep i profil gracza [299] — tekst] 신규 인격 특정 추출 오트쿠튀르::르누아르 브랜드 매니저 돈키호테
   źródło: GachaTitle.json :: dataList[id=299].content
   limit: do 120 znaków
   EN: New Identity Target Extraction: Haute Couture::Le Noir Brand Manager Don Quixote
   PL: Nowe wyróżnione: Don Quixote (Haute Couture:: Le Noir Menedżer marki)
226. [Przedmioty, sklep i profil gracza [11] — tekst] 시즌 8 - 3성 인격 확정 추출
   źródło: GachaTitle.json :: dataList[id=11].content
   limit: do 120 znaków
   EN: [Season 8] Assured Extraction: 3★ Identity
   PL: Sezon 8 - gwarantowana Tożsamość 3★
227. [Przedmioty, sklep i profil gracza [300] — tekst] 특정 추출 이스마엘
   źródło: GachaTitle.json :: dataList[id=300].content
   (powtórzenie elementu 49 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
228. [Przedmioty, sklep i profil gracza [301] — tekst] 특정 추출 약지
   źródło: GachaTitle.json :: dataList[id=301].content
   limit: do 120 znaków
   EN: Target Extraction: The Ring
   PL: Wyróżnione: Serdeczny Palec
229. [Przedmioty, sklep i profil gracza [302] — tekst] 신규 인격 특정 추출 오트쿠튀르::르루주 붉은 신 싱클레어
   źródło: GachaTitle.json :: dataList[id=302].content
   limit: do 120 znaków
   EN: New Identity Target Extraction: Haute Couture::The Crimson God of Le Rouge Sinclair
   PL: Nowe wyróżnione: Sinclair (Haute Couture:: Szkarłatny Bóg Le Rouge)
230. [Przedmioty, sklep i profil gracza [303] — tekst] 특정 추출 이상
   źródło: GachaTitle.json :: dataList[id=303].content
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
231. [Przedmioty, sklep i profil gracza [304] — tekst] 특정 추출 엄지
   źródło: GachaTitle.json :: dataList[id=304].content
   limit: do 120 znaków
   EN: Target Extraction: The Thumb
   PL: Wyróżnione: Kciuk
232. [Przedmioty, sklep i profil gracza [305] — tekst] 신규 인격 특정 추출 오트쿠튀르::르루주 바느질의 왕 히스클리프 · 오트쿠튀르::르누아르 3F 방송실 홍루
   źródło: GachaTitle.json :: dataList[id=305].content
   limit: do 170 znaków
   EN: New Identity Target Extraction: Haute Couture::Le Rouge King of Needleworks Heathcliff & Le Noir 3F Public Address Room Hong Lu
   PL: Nowe wyróżnione: Haute Couture: Heathcliff (Król Szycia Le Rouge) · Hong Lu (Radiowęzeł Le Noir, 3. piętro)
233. [Przedmioty, sklep i profil gracza [306] — tekst] 제5·6회 발푸르기스의 밤 특정 추출 BokGak
   źródło: GachaTitle.json :: dataList[id=306].content
   limit: do 120 znaków
   EN: The 5th & 6th Walpurgis Night Target Extraction BokGak
   PL: Wyróżnione: 5. i 6. Noc Walpurgii BokGak
234. [Przedmioty, sklep i profil gracza [307] — tekst] 제10회 발푸르기스의 밤 특정 추출
   źródło: GachaTitle.json :: dataList[id=307].content
   limit: do 120 znaków
   EN: The 10th Walpurgis Night Target Extraction
   PL: Wyróżnione: Dziesiąta Noc Walpurgii

## Przedmioty, sklep i profil gracza: IAPProduct-a1c10
- plik gry: `IAPProduct-a1c10.json`

235. [Przedmioty, sklep i profil gracza [607] — nazwa] 시즌 8 시작 광기 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=607].name
   limit: do 50 znaków
   EN: Season 8 Commencement Lunacy Pack
   PL: Pakiet Szaleństwa na start sezonu 8
236. [Przedmioty, sklep i profil gracza [607] — opis] 매 시즌마다 초기화되는 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 1300
   źródło: IAPProduct-a1c10.json :: dataList[id=607].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A Seasonal offer that contains the following:\n\n· Paid Lunacy x1300
   PL: Oferta odnawiana co sezon. Zawiera:\n\n· Płatne Szaleństwo x 1300
237. [Przedmioty, sklep i profil gracza [608] — nazwa] 시즌 8 정착 지원품
   źródło: IAPProduct-a1c10.json :: dataList[id=608].name
   limit: do 40 znaków
   EN: Season 8 Settler Supplies
   PL: Zapasy na zadomowienie w sezonie 8
238. [Przedmioty, sklep i profil gracza [608] — opis] 시즌 8 푼크툼 기간 동안 구입할 수 있으며, 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 5040\n· 추출 10회 티켓 x 3\n· 인격 학습 티켓 IV x 90\n· 인격 학습 티켓 III x 40\n· 끈 x 80\n· 시즌 8 자아 파편 선택 상자 x 40
   źródło: IAPProduct-a1c10.json :: dataList[id=608].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Only available for purchase during Season 8. The pack contains the following:\n\n· Paid Lunacy x5040\n· Decaextraction Ticket x3\n· Identity Training Ticket IV x90\n· Identity Training Ticket III x40\n· Thread x80\n· Season 8 Nominable Egoshard Crate x40
   PL: Do kupienia w okresie Sezonu 8: Punctum. Zawiera:\n\n· Płatne Szaleństwo x 5040\n· Los na 10 wydobyć x 3\n· Bilet szkoleniowy Tożsamości IV x 90\n· Bilet szkoleniowy Tożsamości III x 40\n· Nić x 80\n· Skrzynia Odłamków Ego do wyboru z sezonu 8 x 40
239. [Przedmioty, sklep i profil gracza [162] — nazwa] 주간 경험치 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=162].name
   limit: do 40 znaków
   EN: Weekly EXP Pack
   PL: Tygodniowy pakiet doświadczenia
240. [Przedmioty, sklep i profil gracza [162] — opis] 매주 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c10.json :: dataList[id=162].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A weekly offer that contains the following:\n\n· Identity Training Ticket IV x60\n· Identity Training Ticket III x30
   PL: Oferta odnawiana co tydzień. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
241. [Przedmioty, sklep i profil gracza [163] — nazwa] 월간 경험치 패키지 I
   źródło: IAPProduct-a1c10.json :: dataList[id=163].name
   limit: do 40 znaków
   EN: Monthly EXP Pack I
   PL: Miesięczny pakiet doświadczenia I
242. [Przedmioty, sklep i profil gracza [163] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 140\n· 인격 학습 티켓 III x 40
   źródło: IAPProduct-a1c10.json :: dataList[id=163].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x140\n· Identity Training Ticket III x40
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 140\n· Bilet szkoleniowy Tożsamości III x 40
243. [Przedmioty, sklep i profil gracza [164] — nazwa] 월간 경험치 패키지 II
   źródło: IAPProduct-a1c10.json :: dataList[id=164].name
   limit: do 40 znaków
   EN: Monthly EXP Pack II
   PL: Miesięczny pakiet doświadczenia II
244. [Przedmioty, sklep i profil gracza [164] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 270\n· 인격 학습 티켓 III x 40
   źródło: IAPProduct-a1c10.json :: dataList[id=164].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x270\n· Identity Training Ticket III x40
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 270\n· Bilet szkoleniowy Tożsamości III x 40
245. [Przedmioty, sklep i profil gracza [165] — nazwa] 월간 경험치 패키지 III
   źródło: IAPProduct-a1c10.json :: dataList[id=165].name
   limit: do 40 znaków
   EN: Monthly EXP Pack III
   PL: Miesięczny pakiet doświadczenia III
246. [Przedmioty, sklep i profil gracza [165] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 500\n· 인격 학습 티켓 III x 170
   źródło: IAPProduct-a1c10.json :: dataList[id=165].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x500\n· Identity Training Ticket III x170
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 500\n· Bilet szkoleniowy Tożsamości III x 170
247. [Przedmioty, sklep i profil gracza [109] — nazwa] 월간 성장 지원 패키지 I
   źródło: IAPProduct-a1c10.json :: dataList[id=109].name
   limit: do 40 znaków
   EN: Monthly Training Pack I
   PL: Miesięczny pakiet rozwoju I
248. [Przedmioty, sklep i profil gracza [109] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 1690\n· 추출 10회 티켓 x 2\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c10.json :: dataList[id=109].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Paid Lunacy x1690\n· Decaextraction Ticket x2\n· Identity Training Ticket IV x60\n· Identity Training Ticket III x30
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Płatne Szaleństwo x 1690\n· Los na 10 wydobyć x 2\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
249. [Przedmioty, sklep i profil gracza [504] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=504].name
   limit: do 40 znaków
   EN: Target Extraction Pack
   PL: Pakiet wyróżnionego wydobycia
250. [Przedmioty, sklep i profil gracza [504] — opis] 「신규 인격 특정 추출 오트쿠튀르::르누아르 신발관 료슈 · 오트쿠튀르::르루주 부티크 이스마엘」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c10.json :: dataList[id=504].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Haute Couture::Boutique du Rouge Ishmael & Haute Couture::Le Noir Footwear Hall Ryōshū」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Haute Couture: Ishmael (Boutique du Rouge) · Ryōshū (Le Noir)’. Zawiera:\n\n· Los na 10 wydobyć x 4
251. [Przedmioty, sklep i profil gracza [505] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=505].name
   limit: do 40 znaków
   EN: Identity Growth Pack
   PL: Pakiet rozwoju Tożsamości
252. [Przedmioty, sklep i profil gracza [505] — opis] 「신규 인격 특정 추출 오트쿠튀르::르누아르 신발관 료슈 · 오트쿠튀르::르루주 부티크 이스마엘」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 90\n· 인격 학습 티켓 III x 40
   źródło: IAPProduct-a1c10.json :: dataList[id=505].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Haute Couture::Boutique du Rouge Ishmael & Haute Couture::Le Noir Footwear Hall Ryōshū」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 90\n· Identity Training Ticket III x 40
   PL: Pakiet z okazji premiery: ‘Haute Couture: Ishmael (Boutique du Rouge) · Ryōshū (Le Noir)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 90\n· Bilet szkoleniowy Tożsamości III x 40
253. [Przedmioty, sklep i profil gracza [506] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=506].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
254. [Przedmioty, sklep i profil gracza [506] — opis] 「신규 인격 특정 추출 오트쿠튀르::수선실 로쟈」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c10.json :: dataList[id=506].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Haute Couture::Alteration Shop Rodion」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Rodion (Haute Couture:: Pracownia przeróbek)’. Zawiera:\n\n· Los na 10 wydobyć x 4
255. [Przedmioty, sklep i profil gracza [507] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=507].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
256. [Przedmioty, sklep i profil gracza [507] — opis] 「신규 인격 특정 추출 오트쿠튀르::수선실 로쟈」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 90\n· 인격 학습 티켓 III x 40
   źródło: IAPProduct-a1c10.json :: dataList[id=507].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Haute Couture::Alteration Shop Rodion」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 90\n· Identity Training Ticket III x 40
   PL: Pakiet z okazji premiery: ‘Rodion (Haute Couture:: Pracownia przeróbek)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 90\n· Bilet szkoleniowy Tożsamości III x 40
257. [Przedmioty, sklep i profil gracza [508] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=508].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
258. [Przedmioty, sklep i profil gracza [508] — opis] 「신규 인격 특정 추출 오트쿠튀르::르누아르 브랜드 매니저 돈키호테」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c10.json :: dataList[id=508].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Haute Couture::Le Noir Brand Manager Don Quixote」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Don Quixote (Haute Couture:: Le Noir Menedżer marki)’. Zawiera:\n\n· Los na 10 wydobyć x 4
259. [Przedmioty, sklep i profil gracza [509] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=509].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
260. [Przedmioty, sklep i profil gracza [509] — opis] 「신규 인격 특정 추출 오트쿠튀르::르누아르 브랜드 매니저 돈키호테」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 90\n· 인격 학습 티켓 III x 40
   źródło: IAPProduct-a1c10.json :: dataList[id=509].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Haute Couture::Le Noir Brand Manager Don Quixote」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 90\n· Identity Training Ticket III x 40
   PL: Pakiet z okazji premiery: ‘Don Quixote (Haute Couture:: Le Noir Menedżer marki)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 90\n· Bilet szkoleniowy Tożsamości III x 40
261. [Przedmioty, sklep i profil gracza [510] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=510].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
262. [Przedmioty, sklep i profil gracza [510] — opis] 「신규 인격 특정 추출 오트쿠튀르::르루주 붉은 신 싱클레어」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c10.json :: dataList[id=510].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Haute Couture::The Crimson God of Le Rouge Sinclair」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Sinclair (Haute Couture:: Szkarłatny Bóg Le Rouge)’. Zawiera:\n\n· Los na 10 wydobyć x 4
263. [Przedmioty, sklep i profil gracza [511] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=511].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
264. [Przedmioty, sklep i profil gracza [511] — opis] 「신규 인격 특정 추출 오트쿠튀르::르루주 붉은 신 싱클레어」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 90\n· 인격 학습 티켓 III x 40
   źródło: IAPProduct-a1c10.json :: dataList[id=511].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Haute Couture::The Crimson God of Le Rouge Sinclair」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 90\n· Identity Training Ticket III x 40
   PL: Pakiet z okazji premiery: ‘Sinclair (Haute Couture:: Szkarłatny Bóg Le Rouge)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 90\n· Bilet szkoleniowy Tożsamości III x 40
265. [Przedmioty, sklep i profil gracza [512] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=512].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
266. [Przedmioty, sklep i profil gracza [512] — opis] 「신규 인격 특정 추출 오트쿠튀르::르루주 바느질의 왕 히스클리프 · 오트쿠튀르::르누아르 3F 방송실 홍루」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c10.json :: dataList[id=512].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Haute Couture::Le Rouge King of Needleworks Heathcliff & Le Noir 3F Public Address Room Hong Lu」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Haute Couture: Heathcliff (Król Szycia Le Rouge) · Hong Lu (Radiowęzeł Le Noir, 3. piętro)’. Zawiera:\n\n· Los na 10 wydobyć x 4
267. [Przedmioty, sklep i profil gracza [513] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=513].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Przedmioty, sklep i profil gracza [513] — opis] 「신규 인격 특정 추출 오트쿠튀르::르루주 바느질의 왕 히스클리프 · 오트쿠튀르::르누아르 3F 방송실 홍루」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 90\n· 인격 학습 티켓 III x 40
   źródło: IAPProduct-a1c10.json :: dataList[id=513].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Haute Couture::Le Rouge King of Needleworks Heathcliff & Le Noir 3F Public Address Room Hong Lu」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 90\n· Identity Training Ticket III x 40
   PL: Pakiet z okazji premiery: ‘Haute Couture: Heathcliff (Król Szycia Le Rouge) · Hong Lu (Radiowęzeł Le Noir, 3. piętro)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 90\n· Bilet szkoleniowy Tożsamości III x 40
269. [Przedmioty, sklep i profil gracza [514] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=514].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
270. [Przedmioty, sklep i profil gracza [514] — opis] 「제10회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c10.json :: dataList[id=514].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「The 10th Walpurgis Night」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Dziesiąta Noc Walpurgii’. Zawiera:\n\n· Los na 10 wydobyć x 4
271. [Przedmioty, sklep i profil gracza [515] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=515].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Przedmioty, sklep i profil gracza [515] — opis] 「제10회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 90\n· 인격 학습 티켓 III x 40
   źródło: IAPProduct-a1c10.json :: dataList[id=515].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this「The 10th Walpurgis Night」 release commemorative pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 90\n· Identity Training Ticket III x 40
   PL: Pakiet z okazji premiery: ‘Dziesiąta Noc Walpurgii’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 90\n· Bilet szkoleniowy Tożsamości III x 40
273. [Przedmioty, sklep i profil gracza [516] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct-a1c10.json :: dataList[id=516].name
   limit: do 40 znaków
   EN: E.G.O Upgrade Pack
   PL: Pakiet rozwoju E.G.O
274. [Przedmioty, sklep i profil gracza [516] — opis] 「제10회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - E.G.O 해석 [HE] x 1
   źródło: IAPProduct-a1c10.json :: dataList[id=516].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「The 10th Walpurgis Night」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [HE] x 1
   PL: Pakiet z okazji premiery: ‘Dziesiąta Noc Walpurgii’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [HE] x 1

## Przedmioty, sklep i profil gracza: IAPProduct-a1c7
- plik gry: `IAPProduct-a1c7.json`

275. [Przedmioty, sklep i profil gracza [106] — nazwa] 월간 성장 지원 패키지 I
   źródło: IAPProduct-a1c7.json :: dataList[id=106].name
   (powtórzenie elementu 247 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
276. [Przedmioty, sklep i profil gracza [106] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 광기 x 1690\n· 추출 10회 티켓 x 2\n· 인격 학습 티켓 IV x 30
   źródło: IAPProduct-a1c7.json :: dataList[id=106].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Lunacy x1690\n· Decaextraction Ticket x2\n· Identity Training Ticket IV x30
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Szaleństwo x 1690\n· Los na 10 wydobyć x 2\n· Bilet szkoleniowy Tożsamości IV x 30
277. [Przedmioty, sklep i profil gracza [601] — nazwa] 시즌 5 시작 광기 패키지
   źródło: IAPProduct-a1c7.json :: dataList[id=601].name
   limit: do 50 znaków
   EN: Season 5 Commencement Lunacy Pack
   PL: Pakiet Szaleństwa na start sezonu 5
278. [Przedmioty, sklep i profil gracza [601] — opis] 매 시즌마다 초기화되는 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 광기 x 1300
   źródło: IAPProduct-a1c7.json :: dataList[id=601].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A Seasonal offer that contains the following:\n\n· Lunacy x1300\n\n※ Please note that all Lunacy contained in this pack is Paid Lunacy.
   PL: Oferta odnawiana co sezon. Zawiera:\n\n· Szaleństwo x 1300
279. [Przedmioty, sklep i profil gracza [602] — nazwa] 시즌 5 정착 지원품
   źródło: IAPProduct-a1c7.json :: dataList[id=602].name
   limit: do 40 znaków
   EN: Season 5 Settler Supplies
   PL: Zapasy na zadomowienie w sezonie 5
280. [Przedmioty, sklep i profil gracza [602] — opis] 시즌 5 오블리비언 기간 동안 구입할 수 있으며, 다음 구성품을 획득할 수 있습니다.\n\n· 광기 x 5040\n· 추출 10회 티켓 x 3\n· 인격 학습 티켓 IV x 60\n· 끈 x 80\n· 시즌 5 자아 파편 선택 상자 x 40
   źródło: IAPProduct-a1c7.json :: dataList[id=602].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Only available for purchase during Season 5. The pack contains the following:\n\n· Lunacy x5040\n· Decaextraction Ticket x3\n· Identity Training Ticket IV x60\n· Thread x80\n· Season 5 Nominable Egoshard Crate x40
   PL: Do kupienia w okresie Sezonu 5: Oblivion. Zawiera:\n\n· Szaleństwo x 5040\n· Los na 10 wydobyć x 3\n· Bilet szkoleniowy Tożsamości IV x 60\n· Nić x 80\n· Skrzynia Odłamków Ego do wyboru z sezonu 5 x 40

## Przedmioty, sklep i profil gracza: IAPProduct-a1c8
- plik gry: `IAPProduct-a1c8.json`

281. [Przedmioty, sklep i profil gracza [603] — nazwa] 시즌 6 시작 광기 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=603].name
   limit: do 50 znaków
   EN: Season 6 Commencement Lunacy Pack
   PL: Pakiet Szaleństwa na start sezonu 6
282. [Przedmioty, sklep i profil gracza [603] — opis] 매 시즌마다 초기화되는 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 1300
   źródło: IAPProduct-a1c8.json :: dataList[id=603].desc
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
283. [Przedmioty, sklep i profil gracza [604] — nazwa] 시즌 6 정착 지원품
   źródło: IAPProduct-a1c8.json :: dataList[id=604].name
   limit: do 40 znaków
   EN: Season 6 Settler Supplies
   PL: Zapasy na zadomowienie w sezonie 6
284. [Przedmioty, sklep i profil gracza [604] — opis] 시즌 6 장화인 기간 동안 구입할 수 있으며, 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 5040\n· 추출 10회 티켓 x 3\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30\n· 끈 x 80\n· 시즌 6 자아 파편 선택 상자 x 40
   źródło: IAPProduct-a1c8.json :: dataList[id=604].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Only available for purchase during Season 6. The pack contains the following:\n\n· Paid Lunacy x5040\n· Decaextraction Ticket x3\n· Identity Training Ticket IV x60\n· Identity Training Ticket III x30\n· Thread x80\n· Season 6 Nominable Egoshard Crate x40
   PL: Do kupienia w okresie Sezonu 6: Zang Hua Yin. Zawiera:\n\n· Płatne Szaleństwo x 5040\n· Los na 10 wydobyć x 3\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30\n· Nić x 80\n· Skrzynia Odłamków Ego do wyboru z sezonu 6 x 40
285. [Przedmioty, sklep i profil gracza [425] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=425].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
286. [Przedmioty, sklep i profil gracza [425] — opis] 「신규 특정 추출 흑수 사 - 로쟈 · 그레고르」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=425].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - Heishou Pack - Si Branch Rodion & Gregor」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Rodion · Gregor (Wataha Heishou - Gałąź Si)’. Zawiera:\n\n· Los na 10 wydobyć x 4
287. [Przedmioty, sklep i profil gracza [426] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=426].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
288. [Przedmioty, sklep i profil gracza [426] — opis] 「신규 특정 추출 흑수 사 - 로쟈 · 그레고르」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=426].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - Heishou Pack - Si Branch Rodion & Gregor」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Rodion · Gregor (Wataha Heishou - Gałąź Si)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
289. [Przedmioty, sklep i profil gracza [154] — nazwa] 주간 경험치 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=154].name
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
290. [Przedmioty, sklep i profil gracza [154] — opis] 매주 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 35\n· 인격 학습 티켓 III x 25
   źródło: IAPProduct-a1c8.json :: dataList[id=154].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A weekly offer that contains the following:\n\n· Identity Training Ticket IV x35\n· Identity Training Ticket III x25
   PL: Oferta odnawiana co tydzień. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 35\n· Bilet szkoleniowy Tożsamości III x 25
291. [Przedmioty, sklep i profil gracza [155] — nazwa] 월간 경험치 패키지 I
   źródło: IAPProduct-a1c8.json :: dataList[id=155].name
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
292. [Przedmioty, sklep i profil gracza [155] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 70
   źródło: IAPProduct-a1c8.json :: dataList[id=155].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x80\n· Identity Training Ticket III x70
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 70
293. [Przedmioty, sklep i profil gracza [156] — nazwa] 월간 경험치 패키지 II
   źródło: IAPProduct-a1c8.json :: dataList[id=156].name
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
294. [Przedmioty, sklep i profil gracza [156] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 160\n· 인격 학습 티켓 III x 95
   źródło: IAPProduct-a1c8.json :: dataList[id=156].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x160\n· Identity Training Ticket III x95
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 160\n· Bilet szkoleniowy Tożsamości III x 95
295. [Przedmioty, sklep i profil gracza [157] — nazwa] 월간 경험치 패키지 III
   źródło: IAPProduct-a1c8.json :: dataList[id=157].name
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Przedmioty, sklep i profil gracza [157] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 325\n· 인격 학습 티켓 III x 165
   źródło: IAPProduct-a1c8.json :: dataList[id=157].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x325\n· Identity Training Ticket III x165
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 325\n· Bilet szkoleniowy Tożsamości III x 165
297. [Przedmioty, sklep i profil gracza [107] — nazwa] 월간 성장 지원 패키지 I
   źródło: IAPProduct-a1c8.json :: dataList[id=107].name
   (powtórzenie elementu 247 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
298. [Przedmioty, sklep i profil gracza [107] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 1690\n· 추출 10회 티켓 x 2\n· 인격 학습 티켓 IV x 35\n· 인격 학습 티켓 III x 25
   źródło: IAPProduct-a1c8.json :: dataList[id=107].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Paid Lunacy x1690\n· Decaextraction Ticket x2\n· Identity Training Ticket IV x35\n· Identity Training Ticket III x25
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Płatne Szaleństwo x 1690\n· Los na 10 wydobyć x 2\n· Bilet szkoleniowy Tożsamości IV x 35\n· Bilet szkoleniowy Tożsamości III x 25
299. [Przedmioty, sklep i profil gracza [427] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=427].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
300. [Przedmioty, sklep i profil gracza [427] — opis] 「신규 특정 추출 흑수 - 묘 필두 파우스트」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=427].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - Heishou Pack - Mao Branch Adept Faust」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Faust (Wataha Heishou - Przodownik Gałęzi Mao)’. Zawiera:\n\n· Los na 10 wydobyć x 4
301. [Przedmioty, sklep i profil gracza [428] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=428].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Przedmioty, sklep i profil gracza [428] — opis] 「신규 특정 추출 흑수 - 묘 필두 파우스트」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=428].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - Heishou Pack - Mao Branch Adept Faust」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Faust (Wataha Heishou - Przodownik Gałęzi Mao)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
303. [Przedmioty, sklep i profil gracza [429] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=429].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
304. [Przedmioty, sklep i profil gracza [429] — opis] 「신규 특정 추출 가주 후보 이스마엘」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=429].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - Family Hierarch Candidate Ishmael」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Ishmael (Kandydat na głowę rodu)’. Zawiera:\n\n· Los na 10 wydobyć x 4
305. [Przedmioty, sklep i profil gracza [430] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=430].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
306. [Przedmioty, sklep i profil gracza [430] — opis] 「신규 특정 추출 가주 후보 이스마엘」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=430].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - Family Hierarch Candidate Ishmael」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Ishmael (Kandydat na głowę rodu)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
307. [Przedmioty, sklep i profil gracza [431] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=431].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
308. [Przedmioty, sklep i profil gracza [431] — opis] 「신규 특정 추출 동부 엄지 카포 IIII 뫼르소 · 엄지 솔다토 II 싱클레어」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=431].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The Thumb East Capo IIII Meursault & Soldato II Sinclair」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Meursault (Capo IIII Kciuka) · Sinclair (Soldato II)’. Zawiera:\n\n· Los na 10 wydobyć x 4
309. [Przedmioty, sklep i profil gracza [432] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=432].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
310. [Przedmioty, sklep i profil gracza [432] — opis] 「신규 특정 추출 동부 엄지 카포 IIII 뫼르소 · 엄지 솔다토 II 싱클레어」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=432].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The Thumb East Capo IIII Meursault & Soldato II Sinclair」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Meursault (Capo IIII Kciuka) · Sinclair (Soldato II)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
311. [Przedmioty, sklep i profil gracza [433] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=433].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
312. [Przedmioty, sklep i profil gracza [433] — opis] 「신규 특정 추출 N사 E.G.O::흉탄 이상」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=433].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - N Corp. E.G.O::Fell Bullet Yi Sang」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘N Corp. E.G.O:: Złowieszcza Kula: Yi Sang’. Zawiera:\n\n· Los na 10 wydobyć x 4
313. [Przedmioty, sklep i profil gracza [434] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=434].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
314. [Przedmioty, sklep i profil gracza [434] — opis] 「신규 특정 추출 N사 E.G.O::흉탄 이상」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=434].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - N Corp. E.G.O::Fell Bullet Yi Sang」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘N Corp. E.G.O:: Złowieszcza Kula: Yi Sang’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
315. [Przedmioty, sklep i profil gracza [435] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=435].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
316. [Przedmioty, sklep i profil gracza [435] — opis] 「제6회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=435].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「The 6th Walpurgis Night」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Szósta Noc Walpurgii’. Zawiera:\n\n· Los na 10 wydobyć x 4
317. [Przedmioty, sklep i profil gracza [436] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=436].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Przedmioty, sklep i profil gracza [436] — opis] 「제6회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=436].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this「The 6th Walpurgis Night」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Szósta Noc Walpurgii’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
319. [Przedmioty, sklep i profil gracza [437] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=437].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
320. [Przedmioty, sklep i profil gracza [437] — opis] 「제6회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n·  도약 모듈 - E.G.O 해석 [WAW] x 1
   źródło: IAPProduct-a1c8.json :: dataList[id=437].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「The 6th Walpurgis Night」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [WAW] x 1
   PL: Pakiet z okazji premiery: ‘Szósta Noc Walpurgii’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [WAW] x 1
321. [Przedmioty, sklep i profil gracza [438] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=438].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
322. [Przedmioty, sklep i profil gracza [438] — opis] 「6.5장 시간살인시간 BokGak」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=438].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo IV: Timekilling Time BokGak」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Intervallo IV: Czas zabijania czasu BokGak’. Zawiera:\n\n· Los na 10 wydobyć x 4
323. [Przedmioty, sklep i profil gracza [439] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=439].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Przedmioty, sklep i profil gracza [439] — opis] 「6.5장 시간살인시간 BokGak」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=439].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo IV: Timekilling Time BokGak」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Intervallo IV: Czas zabijania czasu BokGak’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
325. [Przedmioty, sklep i profil gracza [440] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=440].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Przedmioty, sklep i profil gracza [440] — opis] 「6.5장 시간살인시간 BokGak」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n·  도약 모듈 - E.G.O 해석 [WAW] x 1
   źródło: IAPProduct-a1c8.json :: dataList[id=440].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo IV: Timekilling Time BokGak」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [WAW] x 1
   PL: Pakiet z okazji premiery: ‘Intervallo IV: Czas zabijania czasu BokGak’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [WAW] x 1
327. [Przedmioty, sklep i profil gracza [441] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=441].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
328. [Przedmioty, sklep i profil gracza [441] — opis] 「신규 특정 추출 홍원 군주 홍루」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=441].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The Lord of Hongyuan Hong Lu」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Hong Lu (Władca Hongyuan)’. Zawiera:\n\n· Los na 10 wydobyć x 4
329. [Przedmioty, sklep i profil gracza [442] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=442].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
330. [Przedmioty, sklep i profil gracza [442] — opis] 「신규 특정 추출 홍원 군주 홍루」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=442].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The Lord of Hongyuan Hong Lu」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Hong Lu (Władca Hongyuan)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
331. [Przedmioty, sklep i profil gracza [443] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=443].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
332. [Przedmioty, sklep i profil gracza [443] — opis] 「8.5장 절차탁춘」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=443].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo VI: Spring Cultivation」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Intervallo VI: Wiosenne szlify’. Zawiera:\n\n· Los na 10 wydobyć x 4
333. [Przedmioty, sklep i profil gracza [444] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=444].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
334. [Przedmioty, sklep i profil gracza [444] — opis] 「8.5장 절차탁춘」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=444].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo VI: Spring Cultivation」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Intervallo VI: Wiosenne szlify’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
335. [Przedmioty, sklep i profil gracza [445] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=445].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
336. [Przedmioty, sklep i profil gracza [445] — opis] 「신규 특정 추출 N사 E.G.O::경멸, 경외 료슈」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=445].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - N Corp. E.G.O::Contempt, Awe Ryōshū」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘N Corp. E.G.O:: Pogarda, Bojaźń: Ryōshū’. Zawiera:\n\n· Los na 10 wydobyć x 4
337. [Przedmioty, sklep i profil gracza [446] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=446].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
338. [Przedmioty, sklep i profil gracza [446] — opis] 「신규 특정 추출 N사 E.G.O::경멸, 경외 료슈」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=446].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - N Corp. E.G.O::Contempt, Awe Ryōshū」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘N Corp. E.G.O:: Pogarda, Bojaźń: Ryōshū’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
339. [Przedmioty, sklep i profil gracza [447] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=447].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
340. [Przedmioty, sklep i profil gracza [447] — opis] 「8.5장 - EX 선의의 순례」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=447].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Ch. 8.5: EX - Pilgrimage of Compassion」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Rozdział 8.5-EX: Pielgrzymka dobrej woli’. Zawiera:\n\n· Los na 10 wydobyć x 4
341. [Przedmioty, sklep i profil gracza [448] — nazwa] E.G.O [WAW]\n성장 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=448].name
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: E.G.O [WAW]\nUpgrade Pack
   PL: Pakiet rozwoju\nE.G.O [WAW]
342. [Przedmioty, sklep i profil gracza [448] — opis] 「8.5장 - EX 선의의 순례」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n·  도약 모듈 - E.G.O 해석 [WAW] x 1
   źródło: IAPProduct-a1c8.json :: dataList[id=448].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Ch. 8.5: EX - Pilgrimage of Compassion」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [WAW] x 1
   PL: Pakiet z okazji premiery: ‘Rozdział 8.5-EX: Pielgrzymka dobrej woli’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [WAW] x 1
343. [Przedmioty, sklep i profil gracza [449] — nazwa] E.G.O [HE]\n성장 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=449].name
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: E.G.O [HE]\nUpgrade Pack
   PL: Pakiet rozwoju\nE.G.O [HE]
344. [Przedmioty, sklep i profil gracza [449] — opis] 「8.5장 - EX 선의의 순례」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n·  도약 모듈 - E.G.O 해석 [HE] x 1
   źródło: IAPProduct-a1c8.json :: dataList[id=449].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Ch. 8.5: EX - Pilgrimage of Compassion」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [HE] x 1
   PL: Pakiet z okazji premiery: ‘Rozdział 8.5-EX: Pielgrzymka dobrej woli’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [HE] x 1
345. [Przedmioty, sklep i profil gracza [209] — nazwa] 아미야 아나운서 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=209].name
   limit: do 40 znaków
   EN: Amiya Announcer Pack
   PL: Pakiet komentatora: Amiya
346. [Przedmioty, sklep i profil gracza [209] — opis] 림버스 컴퍼니 X 명일방주 콜라보레이션 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 아미야 아나운서\n· 추출 10회 티켓 x 2
   źródło: IAPProduct-a1c8.json :: dataList[id=209].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this Limbus Company X Arknights Collaboration release commemorative Pack.\n\n· Amiya Announcer\n· Decaextraction Ticket x2
   PL: Limitowany pakiet z okazji kolaboracji Limbus Company x Arknights. Zawiera:\n\n· Komentatorka Amiya\n· Los na 10 wydobyć x 2
347. [Przedmioty, sklep i profil gracza [206] — nazwa] Full Moon 2025\n기념 인격 성장 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=206].name
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Full Moon 2025\nCommemorative\nID Upgrade Pack
   PL: Pakiet rozwoju Tożsamości\nFull Moon 2025
348. [Przedmioty, sklep i profil gracza [206] — opis] Full Moon 2025 캠페인 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 140\n\n※ 도약 모듈 - 인격 동기화 사용 시, 선택한 인격의 동기화 단계가 4단계까지 증가합니다.
   źródło: IAPProduct-a1c8.json :: dataList[id=206].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited Full Moon 2025 Campaign Commemorative Pack. Contains the following items:\n\n· Takeoff Module - ID Uptie x1\n· Identity Training Ticket IV x140\n\n※ Using the Takeoff Module - ID Uptie raises the selected Identity's Uptie Tier to 4.
   PL: Limitowany pakiet z okazji kampanii Full Moon 2025. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 140\n\n※ Moduł skoku - synchronizacja Tożsamości podnosi wybraną Tożsamość do 4. stopnia synchronizacji.
349. [Przedmioty, sklep i profil gracza [207] — nazwa] Full Moon 2025\n기념 E.G.O 성장 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=207].name
   limit: do 70 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Full Moon 2025\nCommemorative\nE.G.O Upgrade Pack
   PL: Pakiet rozwoju E.G.O\nFull Moon 2025
350. [Przedmioty, sklep i profil gracza [207] — opis] Full Moon 2025 캠페인 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 3\n· 도약 모듈 - E.G.O 해석 [WAW] x 1\n\n※ 도약 모듈 - E.G.O 해석 [WAW] 사용 시, 선택한 E.G.O의 환상 해석 단계가 4단계까지 증가합니다. (최대 WAW 등급까지 적용 가능)
   źródło: IAPProduct-a1c8.json :: dataList[id=207].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited Full Moon 2025 Campaign Commemorative Pack. Contains the following items:\n\n· Decaextraction Ticket x3\n· Takeoff Module - E.G.O Spinning [WAW] x1\n\n※ Using the Takeoff Module - E.G.O Spinning [WAW] raises the selected E.G.O's Threadspinning tier to 4. (Usable only on E.G.Os WAW Level or lower)
   PL: Limitowany pakiet z okazji kampanii Full Moon 2025. Zawiera:\n\n· Los na 10 wydobyć x 3\n· Moduł skoku - interpretacja E.G.O [WAW] x 1\n\n※ Moduł skoku - interpretacja E.G.O [WAW] podnosi wybrane E.G.O do 4. etapu interpretacji Anomalii. (Działa na E.G.O rangi WAW lub niższej)
351. [Przedmioty, sklep i profil gracza [208] — nazwa] Full Moon 2025\n기념 종합 성장 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=208].name
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Full Moon 2025\nCommemorative\nComplete Pack
   PL: Kompletny pakiet rozwoju\nFull Moon 2025
352. [Przedmioty, sklep i profil gracza [208] — opis] Full Moon 2025 캠페인 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4\n· 도약 모듈 - 인격 동기화 x 1\n· 도약 모듈 - E.G.O 해석 [WAW] x 1\n· 인격 학습 티켓 IV x 140\n· 끈 x 100\n\n※ 도약 모듈 - 인격 동기화 사용 시, 선택한 인격의 동기화 단계가 4단계까지 증가합니다.\n\n※ 도약 모듈 - E.G.O 해석 [WAW] 사용 시, 선택한 E.G.O의 환상 해석 단계가 4단계까지 증가합니다. (최대 WAW 등급까지 적용 가능)
   źródło: IAPProduct-a1c8.json :: dataList[id=208].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited Full Moon 2025 Campaign Commemorative Pack. Contains the following items:\n\n· Decaextraction Ticket x4\n· Takeoff Module - ID Uptie x1\n· Takeoff Module - E.G.O Spinning [WAW] x1\n· Identity Training Ticket IV x140\n· Threads x100\n\n※ Using the Takeoff Module - ID Uptie raises the selected Identity's Uptie Tier to 4.\n\n※ Using the Takeoff Module - E.G.O Spinning [WAW] raises the selected E.G.O's Threadspinning tier to 4. (Usable only on E.G.Os WAW Level or lower)
   PL: Limitowany pakiet z okazji kampanii Full Moon 2025. Zawiera:\n\n· Los na 10 wydobyć x 4\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Moduł skoku - interpretacja E.G.O [WAW] x 1\n· Bilet szkoleniowy Tożsamości IV x 140\n· Nić x 100\n\n※ Moduł skoku - synchronizacja Tożsamości podnosi wybraną Tożsamość do 4. stopnia synchronizacji.\n\n※ Moduł skoku - interpretacja E.G.O [WAW] podnosi wybrane E.G.O do 4. etapu interpretacji Anomalii. (Działa na E.G.O rangi WAW lub niższej)
353. [Przedmioty, sklep i profil gracza [450] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=450].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
354. [Przedmioty, sklep i profil gracza [450] — opis] 「신규 특정 추출 동부 시 협회 3과 파우스트」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=450].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - Shi East Section 3 Faust」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Faust (Wschodnia Sekcja 3 Stow. Shi)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
355. [Przedmioty, sklep i profil gracza [451] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=451].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Przedmioty, sklep i profil gracza [451] — opis] 「6.5장 워프특급 살인사건 BokGak」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=451].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo IV: Murder on the WARP Express BokGak」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Intervallo IV: Morderstwo w Warp Expressie BokGak’. Zawiera:\n\n· Los na 10 wydobyć x 4
357. [Przedmioty, sklep i profil gracza [452] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=452].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
358. [Przedmioty, sklep i profil gracza [452] — opis] 「6.5장 워프특급 살인사건 BokGak」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=452].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo IV: Murder on the WARP Express BokGak」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Intervallo IV: Morderstwo w Warp Expressie BokGak’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
359. [Przedmioty, sklep i profil gracza [453] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=453].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Przedmioty, sklep i profil gracza [453] — opis] 「제7회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=453].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「The 7th Walpurgis Night」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Siódma Noc Walpurgii’. Zawiera:\n\n· Los na 10 wydobyć x 4
361. [Przedmioty, sklep i profil gracza [454] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=454].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
362. [Przedmioty, sklep i profil gracza [454] — opis] 「제7회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=454].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this「The 7th Walpurgis Night」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Siódma Noc Walpurgii’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
363. [Przedmioty, sklep i profil gracza [455] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=455].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
364. [Przedmioty, sklep i profil gracza [455] — opis] 「신규 특정 추출 흑수 - 유 필두 히스클리프 · 흑수 - 미 돈키호테」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=455].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - Heishou Pack - You Branch Adept Heathcliff & Wei Branch Don Quixote」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Heathcliff (Heishou - Gałąź You) · Don Quixote (Heishou - Gałąź Wei)’. Zawiera:\n\n· Los na 10 wydobyć x 4
365. [Przedmioty, sklep i profil gracza [456] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=456].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
366. [Przedmioty, sklep i profil gracza [456] — opis] 「신규 특정 추출 흑수 - 유 필두 히스클리프 · 흑수 - 미 돈키호테」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=456].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - Heishou Pack - You Branch Adept Heathcliff & Wei Branch Don Quixote」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Heathcliff (Heishou - Gałąź You) · Don Quixote (Heishou - Gałąź Wei)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
367. [Przedmioty, sklep i profil gracza [457] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=457].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
368. [Przedmioty, sklep i profil gracza [457] — opis] 「신규 특정 추출 홍원 방랑무사 료슈」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c8.json :: dataList[id=457].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Drifting Blade of Hongyuan Ryōshū」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Ryōshū (Wędrowny szermierz z Hongyuan)’. Zawiera:\n\n· Los na 10 wydobyć x 4
369. [Przedmioty, sklep i profil gracza [458] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=458].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
370. [Przedmioty, sklep i profil gracza [458] — opis] 「신규 특정 추출 홍원 방랑무사 료슈」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=458].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Drifting Blade of Hongyuan Ryōshū」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Ryōshū (Wędrowny szermierz z Hongyuan)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30
371. [Przedmioty, sklep i profil gracza [459] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c8.json :: dataList[id=459].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Przedmioty, sklep i profil gracza [459] — opis] 「신규 특정 추출 R사 제 4무리 순록팀 로쟈」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 60\n· 인격 학습 티켓 III x 30
   źródło: IAPProduct-a1c8.json :: dataList[id=459].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - R Corp. 4th Pack Reindeer Rodion」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 60\n· Identity Training Ticket III x 30
   PL: Pakiet z okazji premiery: ‘Rodion (Zespół Reniferów 4. Stada R Corp.)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 60\n· Bilet szkoleniowy Tożsamości III x 30

## Przedmioty, sklep i profil gracza: IAPProduct-a1c9
- plik gry: `IAPProduct-a1c9.json`

373. [Przedmioty, sklep i profil gracza [605] — nazwa] 시즌 7 시작 광기 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=605].name
   limit: do 50 znaków
   EN: Season 7 Commencement Lunacy Pack
   PL: Pakiet Szaleństwa na start sezonu 7
374. [Przedmioty, sklep i profil gracza [605] — opis] 매 시즌마다 초기화되는 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 1300
   źródło: IAPProduct-a1c9.json :: dataList[id=605].desc
   (powtórzenie elementu 236 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
375. [Przedmioty, sklep i profil gracza [606] — nazwa] 시즌 7 정착 지원품
   źródło: IAPProduct-a1c9.json :: dataList[id=606].name
   limit: do 40 znaków
   EN: Season 7 Settler Supplies
   PL: Zapasy na zadomowienie w sezonie 7
376. [Przedmioty, sklep i profil gracza [606] — opis] 시즌 7 쿠모노 이토 · 아카노 이토 기간 동안 구입할 수 있으며, 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 5040\n· 추출 10회 티켓 x 3\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20\n· 끈 x 80\n· 시즌 7 자아 파편 선택 상자 x 40
   źródło: IAPProduct-a1c9.json :: dataList[id=606].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Only available for purchase during Season 7. The pack contains the following:\n\n· Paid Lunacy x5040\n· Decaextraction Ticket x3\n· Identity Training Ticket IV x80\n· Identity Training Ticket III x20\n· Thread x80\n· Season 7 Nominable Egoshard Crate x40
   PL: Do kupienia w okresie Sezonu 7: Kumo no Ito · Aka no Ito. Zawiera:\n\n· Płatne Szaleństwo x 5040\n· Los na 10 wydobyć x 3\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20\n· Nić x 80\n· Skrzynia Odłamków Ego do wyboru z sezonu 7 x 40
377. [Przedmioty, sklep i profil gracza [158] — nazwa] 주간 경험치 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=158].name
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Przedmioty, sklep i profil gracza [158] — opis] 매주 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 50\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=158].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A weekly offer that contains the following:\n\n· Identity Training Ticket IV x50\n· Identity Training Ticket III x20
   PL: Oferta odnawiana co tydzień. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 50\n· Bilet szkoleniowy Tożsamości III x 20
379. [Przedmioty, sklep i profil gracza [159] — nazwa] 월간 경험치 패키지 I
   źródło: IAPProduct-a1c9.json :: dataList[id=159].name
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
380. [Przedmioty, sklep i profil gracza [159] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 100\n· 인격 학습 티켓 III x 80
   źródło: IAPProduct-a1c9.json :: dataList[id=159].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x100\n· Identity Training Ticket III x80
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 100\n· Bilet szkoleniowy Tożsamości III x 80
381. [Przedmioty, sklep i profil gracza [160] — nazwa] 월간 경험치 패키지 II
   źródło: IAPProduct-a1c9.json :: dataList[id=160].name
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
382. [Przedmioty, sklep i profil gracza [160] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 210\n· 인격 학습 티켓 III x 72
   źródło: IAPProduct-a1c9.json :: dataList[id=160].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x210\n· Identity Training Ticket III x72
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 210\n· Bilet szkoleniowy Tożsamości III x 72
383. [Przedmioty, sklep i profil gracza [161] — nazwa] 월간 경험치 패키지 III
   źródło: IAPProduct-a1c9.json :: dataList[id=161].name
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
384. [Przedmioty, sklep i profil gracza [161] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 400\n· 인격 학습 티켓 III x 192
   źródło: IAPProduct-a1c9.json :: dataList[id=161].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x400\n· Identity Training Ticket III x192
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 400\n· Bilet szkoleniowy Tożsamości III x 192
385. [Przedmioty, sklep i profil gracza [108] — nazwa] 월간 성장 지원 패키지 I
   źródło: IAPProduct-a1c9.json :: dataList[id=108].name
   (powtórzenie elementu 247 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
386. [Przedmioty, sklep i profil gracza [108] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 1690\n· 추출 10회 티켓 x 2\n· 인격 학습 티켓 IV x 50\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=108].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Paid Lunacy x1690\n· Decaextraction Ticket x2\n· Identity Training Ticket IV x50\n· Identity Training Ticket III x20
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Płatne Szaleństwo x 1690\n· Los na 10 wydobyć x 2\n· Bilet szkoleniowy Tożsamości IV x 50\n· Bilet szkoleniowy Tożsamości III x 20
387. [Przedmioty, sklep i profil gracza [460] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=460].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Przedmioty, sklep i profil gracza [460] — opis] 「신규 특정 추출 검지 수행자:【쪽지】 파우스트 · LCA 우제트 선봉 3팀 팀장 오티스」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=460].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The Index Proselyte:【Paper Slip】 Faust & LCA Udjat Vanguard Team 3 Leader Outis」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Faust (Prozelita Wskaziciela: [Karteczka]) · Outis (LCA Udjat)’. Zawiera:\n\n· Los na 10 wydobyć x 4
389. [Przedmioty, sklep i profil gracza [461] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=461].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
390. [Przedmioty, sklep i profil gracza [461] — opis] 「신규 특정 추출 검지 수행자:【쪽지】 파우스트 · LCA 우제트 선봉 3팀 팀장 오티스」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=461].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The Index Proselyte:【Paper Slip】 Faust & LCA Udjat Vanguard Team 3 Leader Outis」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Faust (Prozelita Wskaziciela: [Karteczka]) · Outis (LCA Udjat)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
391. [Przedmioty, sklep i profil gracza [462] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=462].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
392. [Przedmioty, sklep i profil gracza [462] — opis] 「신규 특정 추출 검지 @#$#:【단말기】 돈키호테」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=462].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The Index @#$#: 【Device】 Don Quixote」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Don Quixote (Wskaziciel @#$#: [Terminal])’. Zawiera:\n\n· Los na 10 wydobyć x 4
393. [Przedmioty, sklep i profil gracza [463] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=463].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
394. [Przedmioty, sklep i profil gracza [463] — opis] 「신규 특정 추출 검지 @#$#:【단말기】 돈키호테」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=463].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The Index @#$#: 【Device】 Don Quixote」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Don Quixote (Wskaziciel @#$#: [Terminal])’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
395. [Przedmioty, sklep i profil gracza [464] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=464].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
396. [Przedmioty, sklep i profil gracza [464] — opis] 「신규 특정 추출 거미집 중지 제자 이스마엘」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=464].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The House of Spiders: The Middle Apprentice Ishmael」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Ishmael (Dom Pająków: Uczennica Środkowego Palca)’. Zawiera:\n\n· Los na 10 wydobyć x 4
397. [Przedmioty, sklep i profil gracza [465] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=465].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
398. [Przedmioty, sklep i profil gracza [465] — opis] 「신규 특정 추출 거미집 중지 제자 이스마엘」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=465].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The House of Spiders: The Middle Apprentice Ishmael」 release commemorative pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Ishmael (Dom Pająków: Uczennica Środkowego Palca)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
399. [Przedmioty, sklep i profil gracza [466] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=466].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
400. [Przedmioty, sklep i profil gracza [466] — opis] 「신규 특정 추출 거미집 소지 제자 싱클레어 · 로보토미 E.G.O::램프 그레고르」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=466].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The House of Spiders: The Pinky Apprentice Sinclair & Lobotomy E.G.O::Lamp Gregor」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Sinclair (Dom Pająków: Uczeń Małego Palca) · Gregor (E.G.O:: Lampa)’. Zawiera:\n\n· Los na 10 wydobyć x 4
401. [Przedmioty, sklep i profil gracza [467] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=467].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
402. [Przedmioty, sklep i profil gracza [467] — opis] 「신규 특정 추출 거미집 소지 제자 싱클레어 · 로보토미 E.G.O::램프 그레고르」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=467].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The House of Spiders: The Pinky Apprentice Sinclair & Lobotomy E.G.O::Lamp Gregor」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Sinclair (Dom Pająków: Uczeń Małego Palca) · Gregor (E.G.O:: Lampa)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
403. [Przedmioty, sklep i profil gracza [468] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=468].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
404. [Przedmioty, sklep i profil gracza [468] — opis] 「신규 특정 추출 거미집 검지 아비 이상」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=468].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The House of Spiders: The Index Nursefather Yi Sang」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Yi Sang (Dom Pająków: Ojciec Wskaziciela)’. Zawiera:\n\n· Los na 10 wydobyć x 4
405. [Przedmioty, sklep i profil gracza [469] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=469].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
406. [Przedmioty, sklep i profil gracza [469] — opis] 「신규 특정 추출 거미집 검지 아비 이상」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=469].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The House of Spiders: The Index Nursefather Yi Sang」 release commemorative pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Yi Sang (Dom Pająków: Ojciec Wskaziciela)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
407. [Przedmioty, sklep i profil gracza [210] — nazwa] 3주년 기념 패키지 I
   źródło: IAPProduct-a1c9.json :: dataList[id=210].name
   limit: do 40 znaków
   EN: 3rd Anniversary Pack I
   PL: Pakiet na 3. rocznicę I
408. [Przedmioty, sklep i profil gracza [210] — opis] 3주년 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 앤젤라 (도서관 관장 - 초기) 아나운서 즉시 이용 가능\n· 3성 인격 출현 추출 티켓 x1\n· 인격 성장 도약 티켓 - ver.3 x1\n\n※ 앤젤라 (도서관 관장 - 초기) 아나운서를 이미 보유한 경우, 끈 상자 x50을 획득합니다.\n※ 인격 성장 도약 티켓 - ver.3 사용 시, 선택한 인격의 레벨이 60, 동기화 단계가 4단계까지 증가합니다.
   źródło: IAPProduct-a1c9.json :: dataList[id=210].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited 3rd Anniversary Pack. Contains the following items:\n\n· Immediate access to Angela (Library Director - Early Days) Announcer\n· 3★ Guarantee Decaextraction Ticket x1\n· Identity Takeoff Ticket - ver.3 x1\n\n※ If you have already obtained the Angela (Library Director - Early Days) Announcer, acquire x50 Thread Crates instead.\n※ Identity Takeoff Ticket - ver.3 raises an Identity’s level up to 60, and Uptie Tier up to Tier 4.
   PL: Limitowany pakiet na 3. rocznicę. Zawiera:\n\n· Komentatorka Angela (Dyrektorka Biblioteki - początki), od razu dostępna\n· Los na wydobycie z Tożsamością 3★ x1\n· Bilet skoku Tożsamości - ver.3 x1\n\n※ Jeśli masz już komentatorkę Angelę (Dyrektorka Biblioteki - początki), otrzymasz skrzynie nici x50.\n※ Bilet skoku Tożsamości - ver.3 podnosi wybraną Tożsamość do 60. poziomu i 4. stopnia synchronizacji.
409. [Przedmioty, sklep i profil gracza [211] — nazwa] 3주년 기념 패키지 II
   źródło: IAPProduct-a1c9.json :: dataList[id=211].name
   limit: do 40 znaków
   EN: 3rd Anniversary Pack II
   PL: Pakiet na 3. rocznicę II
410. [Przedmioty, sklep i profil gracza [211] — opis] 3주년 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 3주년 기념 인격 선택권 x1\n\n※ 3주년 기념 인격 선택권 사용 시, 시즌 7 시작 이전에 출시된 인격 (상시 인격과 이벤트를 포함한 시즌 1 ~ 시즌 6 인격) 중 하나를 선택하여 얻을 수 있습니다.\n※ 발푸르기스의 밤 인격과 시즌 7 시작 이후에 출시된 인격은 해당 선택권에 등장하지 않습니다.
   źródło: IAPProduct-a1c9.json :: dataList[id=211].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited 3rd Anniversary Pack. Contains the following item:\n\n· 3rd Anniversary Nominable Identity Ticket x1\n\n※ Use this item to select a Season 1~6 Identity released prior to Season 7 (including Standard Fare and Event Identities) to obtain.\n※ Post-Season 7 commencement and Walpurgis Night Identities are not featured in this ticket.
   PL: Limitowany pakiet na 3. rocznicę. Zawiera:\n\n· Wybór Tożsamości na 3. rocznicę x1\n\n※ Pozwala wybrać jedną Tożsamość wydaną przed sezonem 7 (stałe, z wydarzeń i z sezonów 1-6).\n※ Nie obejmuje Tożsamości z Nocy Walpurgii ani wydanych od sezonu 7.
411. [Przedmioty, sklep i profil gracza [470] — nazwa] 3주년 기념 추출 티켓 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=470].name
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 3rd Anniversary\nExtraction Ticket Pack
   PL: Pakiet losów\nna 3. rocznicę
412. [Przedmioty, sklep i profil gracza [470] — opis] 3주년 기념 한정 상품으로, 추출과 관련된 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 5
   źródło: IAPProduct-a1c9.json :: dataList[id=470].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited 3rd Anniversary Pack. Contains the following items:\n\n· Decaextraction Ticket x5
   PL: Limitowany pakiet na 3. rocznicę (wydobycie). Zawiera:\n\n· Los na 10 wydobyć x 5
413. [Przedmioty, sklep i profil gracza [471] — nazwa] 3주년 기념 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=471].name
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 3rd Anniversary\nIdentity Growth Pack
   PL: Rozwój Tożsamości\nna 3. rocznicę
414. [Przedmioty, sklep i profil gracza [471] — opis] 3주년 기념 한정 상품으로, 인격 육성과 관련된 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 2\n· 인격 학습 티켓 IV x 200
   źródło: IAPProduct-a1c9.json :: dataList[id=471].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited 3rd Anniversary Pack. Contains the following items:\n\n· Takeoff Module - ID Uptie x2\n· Identity Training Ticket IV x200
   PL: Limitowany pakiet na 3. rocznicę (rozwój Tożsamości). Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 2\n· Bilet szkoleniowy Tożsamości IV x 200
415. [Przedmioty, sklep i profil gracza [472] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=472].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
416. [Przedmioty, sklep i profil gracza [472] — opis] 「제8회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=472].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「The 8th Walpurgis Night」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Ósma Noc Walpurgii’. Zawiera:\n\n· Los na 10 wydobyć x 4
417. [Przedmioty, sklep i profil gracza [473] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=473].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
418. [Przedmioty, sklep i profil gracza [473] — opis] 「제8회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=473].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this「The 8th Walpurgis Night」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Ósma Noc Walpurgii’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
419. [Przedmioty, sklep i profil gracza [474] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=474].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
420. [Przedmioty, sklep i profil gracza [474] — opis] 「제8회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n·  도약 모듈 - E.G.O 해석 [HE] x 1
   źródło: IAPProduct-a1c9.json :: dataList[id=474].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「The 8th Walpurgis Night」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [HE] x 1
   PL: Pakiet z okazji premiery: ‘Ósma Noc Walpurgii’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [HE] x 1
421. [Przedmioty, sklep i profil gracza [475] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=475].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
422. [Przedmioty, sklep i profil gracza [475] — opis] 「7.5장 LCB 정기검진 BokGak」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=475].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo V: LCB Regular Check-up BokGak」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Intervallo V: Okresowe badania LCB BokGak’. Zawiera:\n\n· Los na 10 wydobyć x 4
423. [Przedmioty, sklep i profil gracza [476] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=476].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
424. [Przedmioty, sklep i profil gracza [476] — opis] 「7.5장 LCB 정기검진 BokGak」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=476].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo V: LCB Regular Check-up BokGak」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Intervallo V: Okresowe badania LCB BokGak’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
425. [Przedmioty, sklep i profil gracza [477] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=477].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
426. [Przedmioty, sklep i profil gracza [477] — opis] 「7.5장 LCB 정기검진 BokGak」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n·  도약 모듈 - E.G.O 해석 [HE] x 1
   źródło: IAPProduct-a1c9.json :: dataList[id=477].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo V: LCB Regular Check-up BokGak」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [HE] x 1
   PL: Pakiet z okazji premiery: ‘Intervallo V: Okresowe badania LCB BokGak’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [HE] x 1
427. [Przedmioty, sklep i profil gracza [478] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=478].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
428. [Przedmioty, sklep i profil gracza [478] — opis] 「신규 특정 추출 거미집 약지 아비 홍루 · 약지 제자 파우스트」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=478].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction: The House of Spiders: The Ring Nursefather Hong Lu & Apprentice Faust」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Dom Pająków: Hong Lu (Ojciec) · Faust (Uczeń Serdecznego Palca)’. Zawiera:\n\n· Los na 10 wydobyć x 4
429. [Przedmioty, sklep i profil gracza [479] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=479].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
430. [Przedmioty, sklep i profil gracza [479] — opis] 「신규 특정 추출 거미집 약지 아비 홍루 · 약지 제자 파우스트」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=479].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction: The House of Spiders: The Ring Nursefather Hong Lu & Apprentice Faust」 release commemorative pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Dom Pająków: Hong Lu (Ojciec) · Faust (Uczeń Serdecznego Palca)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
431. [Przedmioty, sklep i profil gracza [480] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=480].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
432. [Przedmioty, sklep i profil gracza [480] — opis] 「신규 인격 특정 추출 타래 엮기」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=480].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Twining Threads」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Splatanie nici’. Zawiera:\n\n· Los na 10 wydobyć x 4
433. [Przedmioty, sklep i profil gracza [481] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=481].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
434. [Przedmioty, sklep i profil gracza [481] — opis] 「신규 인격 특정 추출 타래 엮기」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=481].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Twining Threads」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Splatanie nici’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
435. [Przedmioty, sklep i profil gracza [482] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=482].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
436. [Przedmioty, sklep i profil gracza [482] — opis] 「신규 인격 · E.G.O 특정 추출 심야청소 BokGak」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=482].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity & E.G.O Target Extraction - Nocturnal Sweeping BokGak」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Nocne zamiatanie BokGak’. Zawiera:\n\n· Los na 10 wydobyć x 4
437. [Przedmioty, sklep i profil gracza [483] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=483].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
438. [Przedmioty, sklep i profil gracza [483] — opis] 「신규 인격 · E.G.O 특정 추출 심야청소 BokGak」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=483].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity & E.G.O Target Extraction - Nocturnal Sweeping BokGak」 release commemorative pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Nocne zamiatanie BokGak’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
439. [Przedmioty, sklep i profil gracza [484] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=484].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
440. [Przedmioty, sklep i profil gracza [484] — opis] 「신규 인격 · E.G.O 특정 추출 심야청소 BokGak」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - E.G.O 해석 [ZAYIN] x 1
   źródło: IAPProduct-a1c9.json :: dataList[id=484].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity & E.G.O Target Extraction - Nocturnal Sweeping BokGak」 release commemorative pack.\n· Takeoff Module - E.G.O Spinning [ZAYIN] x 1
   PL: Pakiet z okazji premiery: ‘Nocne zamiatanie BokGak’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [ZAYIN] x 1
441. [Przedmioty, sklep i profil gracza [485] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=485].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
442. [Przedmioty, sklep i profil gracza [485] — opis] 「신규 인격 특정 추출 거미집의 검 료슈」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=485].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Blade of the House of Spiders Ryōshū」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Ryōshū (Ostrze Domu Pająków)’. Zawiera:\n\n· Los na 10 wydobyć x 4
443. [Przedmioty, sklep i profil gracza [486] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=486].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
444. [Przedmioty, sklep i profil gracza [486] — opis] 「신규 인격 특정 추출 거미집의 검 료슈」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=486].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Blade of the House of Spiders Ryōshū」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Ryōshū (Ostrze Domu Pająków)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
445. [Przedmioty, sklep i profil gracza [487] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=487].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
446. [Przedmioty, sklep i profil gracza [487] — opis] 「신규 인격 특정 추출 거미집 중지 아비 오티스」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=487].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - The House of Spiders: The Middle Nursefather Outis」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Outis (Dom Pająków: Ojciec Środkowego Palca)’. Zawiera:\n\n· Los na 10 wydobyć x 4
447. [Przedmioty, sklep i profil gracza [488] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=488].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
448. [Przedmioty, sklep i profil gracza [488] — opis] 「신규 인격 특정 추출 거미집 중지 아비 오티스」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=488].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - The House of Spiders: The Middle Nursefather Outis」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Outis (Dom Pająków: Ojciec Środkowego Palca)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
449. [Przedmioty, sklep i profil gracza [489] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=489].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
450. [Przedmioty, sklep i profil gracza [489] — opis] 「신규 인격 · E.G.O 특정 추출 경험기억」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=489].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity & E.G.O Target Extraction - Mnestic Experience」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Pamięć doświadczeń’. Zawiera:\n\n· Los na 10 wydobyć x 4
451. [Przedmioty, sklep i profil gracza [490] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=490].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [Przedmioty, sklep i profil gracza [490] — opis] 「신규 인격 · E.G.O 특정 추출 경험기억」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=490].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity & E.G.O Target Extraction - Mnestic Experience」 release commemorative pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Pamięć doświadczeń’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
453. [Przedmioty, sklep i profil gracza [491] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=491].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
454. [Przedmioty, sklep i profil gracza [491] — opis] 「신규 인격 · E.G.O 특정 추출 경험기억」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n·  도약 모듈 - E.G.O 해석 [HE] x 1
   źródło: IAPProduct-a1c9.json :: dataList[id=491].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity & E.G.O Target Extraction - Mnestic Experience」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [HE] x 1
   PL: Pakiet z okazji premiery: ‘Pamięć doświadczeń’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [HE] x 1
455. [Przedmioty, sklep i profil gracza [492] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=492].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
456. [Przedmioty, sklep i profil gracza [492] — opis] 「신규 인격 특정 추출 거미집 엄지 아비 로쟈 · 엄지 제자 히스클리프」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=492].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction: The House of Spiders: The Thumb Nursefather Rodion & Apprentice Heathcliff」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Dom Pająków: Rodion (Ojciec) · Heathcliff (Uczeń Kciuka)’. Zawiera:\n\n· Los na 10 wydobyć x 4
457. [Przedmioty, sklep i profil gracza [493] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=493].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
458. [Przedmioty, sklep i profil gracza [493] — opis] 「신규 인격 특정 추출 거미집 엄지 아비 로쟈 · 엄지 제자 히스클리프」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=493].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction: The House of Spiders: The Thumb Nursefather Rodion & Apprentice Heathcliff」 release commemorative pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Dom Pająków: Rodion (Ojciec) · Heathcliff (Uczeń Kciuka)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
459. [Przedmioty, sklep i profil gracza [494] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=494].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
460. [Przedmioty, sklep i profil gracza [494] — opis] 「제9회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=494].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「The 9th Walpurgis Night」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji premiery: ‘Dziewiąta Noc Walpurgii’. Zawiera:\n\n· Los na 10 wydobyć x 4
461. [Przedmioty, sklep i profil gracza [495] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=495].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
462. [Przedmioty, sklep i profil gracza [495] — opis] 「제9회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=495].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this「The 9th Walpurgis Night」 release commemorative pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Dziewiąta Noc Walpurgii’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
463. [Przedmioty, sklep i profil gracza [496] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=496].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Przedmioty, sklep i profil gracza [496] — opis] 「제9회 발푸르기스의 밤 특정 추출」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n·  도약 모듈 - E.G.O 해석 [HE] x 1
   źródło: IAPProduct-a1c9.json :: dataList[id=496].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「The 9th Walpurgis Night」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [HE] x 1
   PL: Pakiet z okazji premiery: ‘Dziewiąta Noc Walpurgii’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [HE] x 1
465. [Przedmioty, sklep i profil gracza [497] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=497].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Przedmioty, sklep i profil gracza [497] — opis] 「신규 인격 특정 추출 LCE E.G.O::차원찢개 이상」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=497].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - LCE E.G.O::Dimension Shredder Yi Sang」 release commemorative Pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Yi Sang (LCE E.G.O:: Rozdzieracz Wymiarów)’. Zawiera:\n\n· Los na 10 wydobyć x 4
467. [Przedmioty, sklep i profil gracza [498] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=498].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
468. [Przedmioty, sklep i profil gracza [498] — opis] 「신규 인격 특정 추출 LCE E.G.O::차원찢개 이상」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=498].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - LCE E.G.O::Dimension Shredder Yi Sang」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Yi Sang (LCE E.G.O:: Rozdzieracz Wymiarów)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
469. [Przedmioty, sklep i profil gracza [499] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=499].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Przedmioty, sklep i profil gracza [499] — opis] 「신규 E.G.O 특정 추출 난 가위를 낼게, 너는? 돈키호테」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=499].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「E.G.O Target Extraction - I'll Go fer Scissors, How 'Bout You? Don Quixote」 release commemorative pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Ja pokażę nożyce, a ty? (Don Quixote)’. Zawiera:\n\n· Los na 10 wydobyć x 4
471. [Przedmioty, sklep i profil gracza [500] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=500].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Przedmioty, sklep i profil gracza [500] — opis] 「신규 E.G.O 특정 추출 난 가위를 낼게, 너는? 돈키호테」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - E.G.O 해석 [ZAYIN] x 1
   źródło: IAPProduct-a1c9.json :: dataList[id=500].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「E.G.O Target Extraction - I'll Go fer Scissors, How 'Bout You? Don Quixote」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [ZAYIN] x1
   PL: Pakiet z okazji premiery: ‘Ja pokażę nożyce, a ty? (Don Quixote)’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [ZAYIN] x 1
473. [Przedmioty, sklep i profil gracza [501] — nazwa] 인격 육성 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=501].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
474. [Przedmioty, sklep i profil gracza [501] — opis] 「신규 인격 특정 추출 동부 섕크 협회 3과 홍루」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct-a1c9.json :: dataList[id=501].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Identity Target Extraction - Cinq East Section 3 Hong Lu」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 80\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Hong Lu (Wschodnia Sekcja 3 Stow. Cinq)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Bilet szkoleniowy Tożsamości III x 20
475. [Przedmioty, sklep i profil gracza [502] — nazwa] 특별 추출 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=502].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
476. [Przedmioty, sklep i profil gracza [502] — opis] 「신규 E.G.O 특정 추출 입주 신고 그레고르」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct-a1c9.json :: dataList[id=502].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「E.G.O Target Extraction - Move-in Reg. Gregor」 release commemorative pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Zameldowanie (Gregor)’. Zawiera:\n\n· Los na 10 wydobyć x 4
477. [Przedmioty, sklep i profil gracza [503] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct-a1c9.json :: dataList[id=503].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
478. [Przedmioty, sklep i profil gracza [503] — opis] 「신규 E.G.O 특정 추출 입주 신고 그레고르」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - E.G.O 해석 [TETH] x 1
   źródło: IAPProduct-a1c9.json :: dataList[id=503].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「E.G.O Target Extraction - Move-in Reg. Gregor」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [TETH] x1
   PL: Pakiet z okazji premiery: ‘Zameldowanie (Gregor)’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [TETH] x 1

## Przedmioty, sklep i profil gracza: IAPProduct
- plik gry: `IAPProduct.json`

479. [Przedmioty, sklep i profil gracza [1] — nazwa] 광기
   źródło: IAPProduct.json :: dataList[id=1].name
   limit: do 40 znaków
   EN: Lunacy
   PL: Szaleństwo
480. [Przedmioty, sklep i profil gracza [1] — opis] 유료 광기를 140만큼 획득할 수 있습니다.
   źródło: IAPProduct.json :: dataList[id=1].desc
   limit: do 120 znaków
   EN: Contains 140 Paid Lunacy.
   PL: Zawiera 140 płatnego Szaleństwa.
481. [Przedmioty, sklep i profil gracza [2] — nazwa] 광기 묶음
   źródło: IAPProduct.json :: dataList[id=2].name
   limit: do 40 znaków
   EN: Lunacy Bundle
   PL: Wiązka Szaleństwa
482. [Przedmioty, sklep i profil gracza [2] — opis] 유료 광기를 588만큼 획득할 수 있습니다.
   źródło: IAPProduct.json :: dataList[id=2].desc
   limit: do 120 znaków
   EN: Contains 588 Paid Lunacy.
   PL: Zawiera 588 płatnego Szaleństwa.
483. [Przedmioty, sklep i profil gracza [3] — nazwa] 광기 다발
   źródło: IAPProduct.json :: dataList[id=3].name
   limit: do 40 znaków
   EN: Lunacy Bouquet
   PL: Pęk Szaleństwa
484. [Przedmioty, sklep i profil gracza [3] — opis] 유료 광기를 2028만큼 획득할 수 있습니다.
   źródło: IAPProduct.json :: dataList[id=3].desc
   limit: do 120 znaków
   EN: Contains 2028 Paid Lunacy.
   PL: Zawiera 2028 płatnego Szaleństwa.
485. [Przedmioty, sklep i profil gracza [4] — nazwa] 광기 상자
   źródło: IAPProduct.json :: dataList[id=4].name
   limit: do 40 znaków
   EN: Lunacy Crate
   PL: Skrzynia Szaleństwa
486. [Przedmioty, sklep i profil gracza [4] — opis] 유료 광기를 4294만큼 획득할 수 있습니다.
   źródło: IAPProduct.json :: dataList[id=4].desc
   limit: do 120 znaków
   EN: Contains 4294 Paid Lunacy.
   PL: Zawiera 4294 płatnego Szaleństwa.
487. [Przedmioty, sklep i profil gracza [5] — nazwa] 광기 더미
   źródło: IAPProduct.json :: dataList[id=5].name
   limit: do 40 znaków
   EN: Lunacy Mound
   PL: Stos Szaleństwa
488. [Przedmioty, sklep i profil gracza [5] — opis] 유료 광기를 8206만큼 획득할 수 있습니다.
   źródło: IAPProduct.json :: dataList[id=5].desc
   limit: do 120 znaków
   EN: Contains 8206 Paid Lunacy.
   PL: Zawiera 8206 płatnego Szaleństwa.
489. [Przedmioty, sklep i profil gracza [6] — nazwa] 광기 모음
   źródło: IAPProduct.json :: dataList[id=6].name
   limit: do 40 znaków
   EN: Lunacy Hoard
   PL: Kolekcja Szaleństwa
490. [Przedmioty, sklep i profil gracza [6] — opis] 유료 광기를 16672만큼 획득할 수 있습니다.
   źródło: IAPProduct.json :: dataList[id=6].desc
   limit: do 120 znaków
   EN: Contains 16672 Paid Lunacy.
   PL: Zawiera 16672 płatnego Szaleństwa.
491. [Przedmioty, sklep i profil gracza [11] — nazwa] 광기
   źródło: IAPProduct.json :: dataList[id=11].name
   (powtórzenie elementu 479 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
492. [Przedmioty, sklep i profil gracza [11] — opis] 유료 광기를 70만큼 획득할 수 있습니다.
   źródło: IAPProduct.json :: dataList[id=11].desc
   limit: do 120 znaków
   EN: Contains 70 Paid Lunacy.
   PL: Zawiera 70 płatnego Szaleństwa.
493. [Przedmioty, sklep i profil gracza [12] — nazwa] 광기 묶음
   źródło: IAPProduct.json :: dataList[id=12].name
   (powtórzenie elementu 481 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
494. [Przedmioty, sklep i profil gracza [12] — opis] 유료 광기를 294만큼 획득할 수 있습니다.\n보너스로 무료 광기가 31만큼 추가로 제공됩니다.
   źródło: IAPProduct.json :: dataList[id=12].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Contains 294 Paid Lunacy.\nYou will also receive 31 Free Lunacy as a bonus.
   PL: Zawiera 294 płatnego Szaleństwa.\nBonus: 31 darmowego Szaleństwa.
495. [Przedmioty, sklep i profil gracza [13] — nazwa] 광기 다발
   źródło: IAPProduct.json :: dataList[id=13].name
   (powtórzenie elementu 483 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
496. [Przedmioty, sklep i profil gracza [13] — opis] 유료 광기를 1014만큼 획득할 수 있습니다.\n보너스로 무료 광기가 156만큼 추가로 제공됩니다.
   źródło: IAPProduct.json :: dataList[id=13].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Contains 1014 Paid Lunacy.\nYou will also receive 156 Free Lunacy as a bonus.
   PL: Zawiera 1014 płatnego Szaleństwa.\nBonus: 156 darmowego Szaleństwa.
497. [Przedmioty, sklep i profil gracza [14] — nazwa] 광기 상자
   źródło: IAPProduct.json :: dataList[id=14].name
   (powtórzenie elementu 485 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [Przedmioty, sklep i profil gracza [14] — opis] 유료 광기를 2147만큼 획득할 수 있습니다.\n보너스로 무료 광기가 323만큼 추가로 제공됩니다.
   źródło: IAPProduct.json :: dataList[id=14].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Contains 2147 Paid Lunacy.\nYou will also receive 323 Free Lunacy as a bonus.
   PL: Zawiera 2147 płatnego Szaleństwa.\nBonus: 323 darmowego Szaleństwa.
499. [Przedmioty, sklep i profil gracza [15] — nazwa] 광기 더미
   źródło: IAPProduct.json :: dataList[id=15].name
   (powtórzenie elementu 487 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
500. [Przedmioty, sklep i profil gracza [15] — opis] 유료 광기를 4103만큼 획득할 수 있습니다.\n보너스로 무료 광기가 642만큼 추가로 제공됩니다.
   źródło: IAPProduct.json :: dataList[id=15].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Contains 4103 Paid Lunacy.\nYou will also receive 642 Free Lunacy as a bonus.
   PL: Zawiera 4103 płatnego Szaleństwa.\nBonus: 642 darmowego Szaleństwa.
501. [Przedmioty, sklep i profil gracza [16] — nazwa] 광기 모음
   źródło: IAPProduct.json :: dataList[id=16].name
   (powtórzenie elementu 489 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
502. [Przedmioty, sklep i profil gracza [16] — opis] 유료 광기를 8336만큼 획득할 수 있습니다.\n보너스로 무료 광기가 1349만큼 추가로 제공됩니다.
   źródło: IAPProduct.json :: dataList[id=16].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Contains 8336 Paid Lunacy.\nYou will also receive 1349 Free Lunacy as a bonus.
   PL: Zawiera 8336 płatnego Szaleństwa.\nBonus: 1349 darmowego Szaleństwa.
503. [Przedmioty, sklep i profil gracza [21] — nazwa] 월간 광기
   źródło: IAPProduct.json :: dataList[id=21].name
   limit: do 40 znaków
   EN: Monthly Lunacy Supply
   PL: Miesięczne Szaleństwo
504. [Przedmioty, sklep i profil gracza [21] — opis] 유료 광기를 650만큼 획득할 수 있습니다.\n매일 접속 시, 무료 광기를 65만큼 30일 동안 획득할 수 있습니다.
   źródło: IAPProduct.json :: dataList[id=21].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Get 650 Paid Lunacy instantly upon purchase.\nReceive an additional 65 Free Lunacy each day you log in for 30 days.
   PL: Zawiera 650 płatnego Szaleństwa.\nZa codzienne logowanie przez 30 dni: 65 darmowego Szaleństwa.
505. [Przedmioty, sklep i profil gracza [22] — nazwa] 월간 광기 소형
   źródło: IAPProduct.json :: dataList[id=22].name
   limit: do 40 znaków
   EN: Monthly Lunacy Batch
   PL: Miesięczne Szaleństwo (małe)
506. [Przedmioty, sklep i profil gracza [22] — opis] 유료 광기를 130만큼 획득할 수 있습니다.\n매일 접속 시, 무료 광기를 39만큼 30일 동안 획득할 수 있습니다.
   źródło: IAPProduct.json :: dataList[id=22].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Get 130 Paid Lunacy instantly upon purchase.\nReceive an additional 39 Free Lunacy each day you log in for 30 days.
   PL: Zawiera 130 płatnego Szaleństwa.\nZa codzienne logowanie przez 30 dni: 39 darmowego Szaleństwa.
507. [Przedmioty, sklep i profil gracza [101] — nazwa] 월간 추출 패키지
   źródło: IAPProduct.json :: dataList[id=101].name
   limit: do 40 znaków
   EN: Monthly Extraction Pack
   PL: Miesięczny pakiet wydobycia
508. [Przedmioty, sklep i profil gracza [101] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 650\n· 추출 10회 티켓 x 1
   źródło: IAPProduct.json :: dataList[id=101].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Paid Lunacy x650\n· Decaextraction Ticket x1
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Płatne Szaleństwo x 650\n· Los na 10 wydobyć x 1
509. [Przedmioty, sklep i profil gracza [102] — nazwa] 월간 성장 지원 패키지 I
   źródło: IAPProduct.json :: dataList[id=102].name
   (powtórzenie elementu 247 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Przedmioty, sklep i profil gracza [102] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 1690\n· 추출 10회 티켓 x 2\n· 인격 특수 강화 티켓 II x 1\n· 인격 특수 강화 티켓 I x 2\n· 인격 학습 티켓 III x 10\n· 인격 학습 티켓 II x 30
   źródło: IAPProduct.json :: dataList[id=102].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Paid Lunacy x1690\n· Decaextraction Ticket x2\n· Level Boost Ticket II x1\n· Level Boost Ticket I x2\n· Identity Training Ticket III x10\n· Identity Training Ticket II x30
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Płatne Szaleństwo x 1690\n· Los na 10 wydobyć x 2\n· Bilet specjalnego ulepszenia Tożsamości II x 1\n· Bilet specjalnego ulepszenia Tożsamości I x 2\n· Bilet szkoleniowy Tożsamości III x 10\n· Bilet szkoleniowy Tożsamości II x 30
511. [Przedmioty, sklep i profil gracza [103] — nazwa] 월간 성장 지원 패키지 II
   źródło: IAPProduct.json :: dataList[id=103].name
   limit: do 40 znaków
   EN: Monthly Training Pack II
   PL: Miesięczny pakiet rozwoju II
512. [Przedmioty, sklep i profil gracza [103] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 1690\n· 추출 10회 티켓 x 2\n· 끈 x 120
   źródło: IAPProduct.json :: dataList[id=103].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Paid Lunacy x1690\n· Decaextraction Ticket x2\n· Thread x120
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Płatne Szaleństwo x 1690\n· Los na 10 wydobyć x 2\n· Nić x 120
513. [Przedmioty, sklep i profil gracza [104] — nazwa] 월간 경험치 패키지
   źródło: IAPProduct.json :: dataList[id=104].name
   limit: do 40 znaków
   EN: Monthly EXP Pack
   PL: Miesięczny pakiet doświadczenia
514. [Przedmioty, sklep i profil gracza [104] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 특수 강화 티켓 IV x 2\n· 인격 학습 티켓 IV x 20\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct.json :: dataList[id=104].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Level Boost Ticket IV x2\n· Identity Training Ticket IV x20\n· Identity Training Ticket III x20
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet specjalnego ulepszenia Tożsamości IV x 2\n· Bilet szkoleniowy Tożsamości IV x 20\n· Bilet szkoleniowy Tożsamości III x 20
515. [Przedmioty, sklep i profil gracza [105] — nazwa] 월간 끈 패키지
   źródło: IAPProduct.json :: dataList[id=105].name
   limit: do 40 znaków
   EN: Monthly Thread Pack
   PL: Miesięczny pakiet nici
516. [Przedmioty, sklep i profil gracza [105] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 끈 x 300
   źródło: IAPProduct.json :: dataList[id=105].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Thread x300
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Nić x 300
517. [Przedmioty, sklep i profil gracza [111] — nazwa] 관리자 입사 지원 패키지
   źródło: IAPProduct.json :: dataList[id=111].name
   limit: do 50 znaków
   EN: New Manager’s Onboarding Pack
   PL: Pakiet powitalny Kierownika
518. [Przedmioty, sklep i profil gracza [111] — opis] 신입 관리자를 위한 상품으로 단 한 번만 구입할 수 있으며, 다음 구성품을 획득할 수 있습니다.\n\n· 3성 인격 출현 추출 티켓 x 1\n· 추출 10회 티켓 x 1
   źródło: IAPProduct.json :: dataList[id=111].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A one-time offer for newly recruited managers. The pack contains the following:\n\n· 3★ Guarantee Decaextraction Ticket x1\n· Decaextraction Ticket x1
   PL: Pakiet dla nowych Kierowników, do kupienia tylko raz. Zawiera:\n\n· Los na wydobycie z Tożsamością 3★ x 1\n· Los na 10 wydobyć x 1
519. [Przedmioty, sklep i profil gracza [121] — nazwa] 시즌 1 정착 지원품
   źródło: IAPProduct.json :: dataList[id=121].name
   limit: do 40 znaków
   EN: Season 1 Settler Supplies
   PL: Pakiet startowy sezonu 1
520. [Przedmioty, sklep i profil gracza [121] — opis] 시즌 1 오리엔테이션 기간 동안 구입할 수 있으며, 다음 구성품을 획득할 수 있습니다.\n\n· 광기 x 5040\n· 추출 10회 티켓 x 3\n· 인격 특수 강화 티켓 III x 1\n· 인격 학습 티켓 II x 40\n· 끈 x 80\n· 시즌 1 자아 파편 선택 상자 x 40
   źródło: IAPProduct.json :: dataList[id=121].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Only available for purchase during the orientation period of Season 1. The pack contains the following:\n\n· Lunacy x5040\n· Decaextraction Ticket x3\n· Level Boost Ticket III x1\n· Identity Training Ticket II x40\n· Thread x80\n· Season 1 Nominable Egoshard Crate x40
   PL: Do kupienia w okresie Sezonu 1: Orientation. Zawiera:\n\n· Szaleństwo x 5040\n· Los na 10 wydobyć x 3\n· Bilet specjalnego ulepszenia Tożsamości III x 1\n· Bilet szkoleniowy Tożsamości II x 40\n· Nić x 80\n· Skrzynia Odłamków Ego do wyboru z sezonu 1 x 40
521. [Przedmioty, sklep i profil gracza [122] — nazwa] 시즌 2 정착 지원품
   źródło: IAPProduct.json :: dataList[id=122].name
   limit: do 40 znaków
   EN: Season 2 Settler Supplies
   PL: Pakiet startowy sezonu 2
522. [Przedmioty, sklep i profil gracza [122] — opis] 시즌 2 레미니센스 기간 동안 구입할 수 있으며, 다음 구성품을 획득할 수 있습니다.\n\n· 광기 x 5040\n· 추출 10회 티켓 x 3\n· 인격 특수 강화 티켓 III x 1\n· 인격 학습 티켓 III x 30\n· 끈 x 80\n· 시즌 2 자아 파편 선택 상자 x 40
   źródło: IAPProduct.json :: dataList[id=122].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Only available for purchase during the orientation period of Season 2. The pack contains the following:\n\n· Lunacy x5040\n· Decaextraction Ticket x3\n· Level Boost Ticket III x1\n· Identity Training Ticket III x30\n· Thread x80\n· Season 2 Nominable Egoshard Crate x40
   PL: Do kupienia w okresie Sezonu 2: Reminiscence. Zawiera:\n\n· Szaleństwo x 5040\n· Los na 10 wydobyć x 3\n· Bilet specjalnego ulepszenia Tożsamości III x 1\n· Bilet szkoleniowy Tożsamości III x 30\n· Nić x 80\n· Skrzynia Odłamków Ego do wyboru z sezonu 2 x 40
523. [Przedmioty, sklep i profil gracza [123] — nazwa] 시즌 3 정착 지원품
   źródło: IAPProduct.json :: dataList[id=123].name
   limit: do 40 znaków
   EN: Season 3 Settler Supplies
   PL: Pakiet startowy sezonu 3
524. [Przedmioty, sklep i profil gracza [123] — opis] 시즌 3 본 보야지 기간 동안 구입할 수 있으며, 다음 구성품을 획득할 수 있습니다.\n\n· 광기 x 5040\n· 추출 10회 티켓 x 3\n· 인격 특수 강화 티켓 III x 1\n· 인격 학습 티켓 III x 30\n· 끈 x 80\n· 시즌 3 자아 파편 선택 상자 x 40
   źródło: IAPProduct.json :: dataList[id=123].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Only available for purchase during the orientation period of Season 3. The pack contains the following:\n\n· Lunacy x5040\n· Decaextraction Ticket x3\n· Level Boost Ticket III x1\n· Identity Training Ticket III x30\n· Thread x80\n· Season 3 Nominable Egoshard Crate x40
   PL: Do kupienia w okresie Sezonu 3: Bon Voyage. Zawiera:\n\n· Szaleństwo x 5040\n· Los na 10 wydobyć x 3\n· Bilet specjalnego ulepszenia Tożsamości III x 1\n· Bilet szkoleniowy Tożsamości III x 30\n· Nić x 80\n· Skrzynia Odłamków Ego do wyboru z sezonu 3 x 40
525. [Przedmioty, sklep i profil gracza [131] — nazwa] 주간 추출 패키지
   źródło: IAPProduct.json :: dataList[id=131].name
   limit: do 40 znaków
   EN: Weekly Extraction Pack
   PL: Tygodniowy pakiet wydobycia
526. [Przedmioty, sklep i profil gracza [131] — opis] 매주 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 유료 광기 x 273\n· 추출 티켓 x 5
   źródło: IAPProduct.json :: dataList[id=131].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A weekly offer that contains the following:\n\n· Paid Lunacy x273\n· Extraction Ticket x5
   PL: Oferta odnawiana co tydzień. Zawiera:\n\n· Płatne Szaleństwo x 273\n· Los na wydobycie x 5
527. [Przedmioty, sklep i profil gracza [133] — nazwa] 주간 끈 패키지
   źródło: IAPProduct.json :: dataList[id=133].name
   limit: do 40 znaków
   EN: Weekly Thread Pack
   PL: Tygodniowy pakiet nici
528. [Przedmioty, sklep i profil gracza [133] — opis] 매주 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 끈 x 75
   źródło: IAPProduct.json :: dataList[id=133].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A weekly offer that contains the following:\n\n· Thread x75
   PL: Oferta odnawiana co tydzień. Zawiera:\n\n· Nić x 75
529. [Przedmioty, sklep i profil gracza [134] — nazwa] 주간 엔케팔린 패키지
   źródło: IAPProduct.json :: dataList[id=134].name
   limit: do 40 znaków
   EN: Weekly Enkephalin Pack
   PL: Tygodniowy pakiet Enkefaliny
530. [Przedmioty, sklep i profil gracza [134] — opis] 매주 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 엔케팔린 박스 x 20
   źródło: IAPProduct.json :: dataList[id=134].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A weekly offer that contains the following:\n\n· Enkephalin Box x20
   PL: Oferta odnawiana co tydzień. Zawiera:\n\n· Skrzynka Enkefaliny x 20
531. [Przedmioty, sklep i profil gracza [135] — nazwa] 주간 경험치 패키지
   źródło: IAPProduct.json :: dataList[id=135].name
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
532. [Przedmioty, sklep i profil gracza [135] — opis] 매주 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 특수 강화 티켓 III x 1\n· 인격 학습 티켓 IV x 12\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct.json :: dataList[id=135].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A weekly offer that contains the following:\n\n· Level Boost Ticket III x1\n· Identity Training Ticket IV x12\n· Identity Training Ticket III x20
   PL: Oferta odnawiana co tydzień. Zawiera:\n\n· Bilet specjalnego ulepszenia Tożsamości III x 1\n· Bilet szkoleniowy Tożsamości IV x 12\n· Bilet szkoleniowy Tożsamości III x 20
533. [Przedmioty, sklep i profil gracza [136] — nazwa] 주간 끈 패키지
   źródło: IAPProduct.json :: dataList[id=136].name
   (powtórzenie elementu 527 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
534. [Przedmioty, sklep i profil gracza [136] — opis] 매주 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 끈 x 100
   źródło: IAPProduct.json :: dataList[id=136].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A weekly offer that contains the following:\n\n· Thread x100
   PL: Oferta odnawiana co tydzień. Zawiera:\n\n· Nić x 100
535. [Przedmioty, sklep i profil gracza [141] — nazwa] 월간 추출 티켓 패키지 I
   źródło: IAPProduct.json :: dataList[id=141].name
   limit: do 50 znaków
   EN: Monthly Extraction Ticket Pack I
   PL: Miesięczny pakiet losów I
536. [Przedmioty, sklep i profil gracza [141] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 3
   źródło: IAPProduct.json :: dataList[id=141].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Decaextraction Ticket x3
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Los na 10 wydobyć x 3
537. [Przedmioty, sklep i profil gracza [142] — nazwa] 월간 추출 티켓 패키지 II
   źródło: IAPProduct.json :: dataList[id=142].name
   limit: do 50 znaków
   EN: Monthly Extraction Ticket Pack II
   PL: Miesięczny pakiet losów II
538. [Przedmioty, sklep i profil gracza [142] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 5
   źródło: IAPProduct.json :: dataList[id=142].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Decaextraction Ticket x5
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Los na 10 wydobyć x 5
539. [Przedmioty, sklep i profil gracza [143] — nazwa] 주간 추출 티켓 패키지 I
   źródło: IAPProduct.json :: dataList[id=143].name
   limit: do 50 znaków
   EN: Weekly Extraction Ticket Pack I
   PL: Tygodniowy pakiet losów I
540. [Przedmioty, sklep i profil gracza [143] — opis] 매주 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 추출 티켓 x10
   źródło: IAPProduct.json :: dataList[id=143].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A weekly offer that contains the following:\n\n· Extraction Ticket x10
   PL: Oferta odnawiana co tydzień. Zawiera:\n\n· Los na wydobycie x10
541. [Przedmioty, sklep i profil gracza [144] — nazwa] 월간 경험치 패키지 I
   źródło: IAPProduct.json :: dataList[id=144].name
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
542. [Przedmioty, sklep i profil gracza [144] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 특수 강화 티켓 IV x2\n· 인격 학습 티켓 IV x20\n· 인격 학습 티켓 III x20
   źródło: IAPProduct.json :: dataList[id=144].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Level Boost Ticket IV x2\n· Identity Training Ticket IV x20\n· Identity Training Ticket III x20
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet specjalnego ulepszenia Tożsamości IV x2\n· Bilet szkoleniowy Tożsamości IV x20\n· Bilet szkoleniowy Tożsamości III x20
543. [Przedmioty, sklep i profil gracza [145] — nazwa] 월간 경험치 패키지 II
   źródło: IAPProduct.json :: dataList[id=145].name
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
544. [Przedmioty, sklep i profil gracza [145] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 특수 강화 티켓 IV x4\n· 인격 학습 티켓 IV x20\n· 인격 학습 티켓 III x20
   źródło: IAPProduct.json :: dataList[id=145].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Level Boost Ticket IV x4\n· Identity Training Ticket IV x20\n· Identity Training Ticket III x20
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet specjalnego ulepszenia Tożsamości IV x4\n· Bilet szkoleniowy Tożsamości IV x20\n· Bilet szkoleniowy Tożsamości III x20
545. [Przedmioty, sklep i profil gracza [146] — nazwa] 월간 경험치 패키지 III
   źródło: IAPProduct.json :: dataList[id=146].name
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Przedmioty, sklep i profil gracza [146] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 특수 강화 티켓 IV x8\n· 인격 학습 티켓 IV x40\n· 인격 학습 티켓 III x40
   źródło: IAPProduct.json :: dataList[id=146].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Level Boost Ticket IV x8\n· Identity Training Ticket IV x40\n· Identity Training Ticket III x40
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet specjalnego ulepszenia Tożsamości IV x8\n· Bilet szkoleniowy Tożsamości IV x40\n· Bilet szkoleniowy Tożsamości III x40
547. [Przedmioty, sklep i profil gracza [147] — nazwa] 월간 끈 패키지 I
   źródło: IAPProduct.json :: dataList[id=147].name
   limit: do 40 znaków
   EN: Monthly Thread Pack I
   PL: Miesięczny pakiet nici I
548. [Przedmioty, sklep i profil gracza [147] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 끈 x300
   źródło: IAPProduct.json :: dataList[id=147].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Thread x300
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Nić x300
549. [Przedmioty, sklep i profil gracza [148] — nazwa] 월간 끈 패키지 II
   źródło: IAPProduct.json :: dataList[id=148].name
   limit: do 40 znaków
   EN: Monthly Thread Pack II
   PL: Miesięczny pakiet nici II
550. [Przedmioty, sklep i profil gracza [148] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 끈 x500
   źródło: IAPProduct.json :: dataList[id=148].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Thread x500
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Nić x500
551. [Przedmioty, sklep i profil gracza [149] — nazwa] 월간 끈 패키지 III
   źródło: IAPProduct.json :: dataList[id=149].name
   limit: do 40 znaków
   EN: Monthly Thread Pack III
   PL: Miesięczny pakiet nici III
552. [Przedmioty, sklep i profil gracza [149] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 끈 x1000
   źródło: IAPProduct.json :: dataList[id=149].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Thread x1000
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Nić x1000
553. [Przedmioty, sklep i profil gracza [201] — nazwa] 1주년 기념 패키지
   źródło: IAPProduct.json :: dataList[id=201].name
   limit: do 40 znaków
   EN: 1st Anniversary Pack
   PL: Pakiet na 1. rocznicę
554. [Przedmioty, sklep i profil gracza [201] — opis] 1주년 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 앤젤라 아나운서 즉시 이용 가능\n· 3성 인격 출현 추출 티켓 x1\n· 인격 성장 도약 티켓 x1\n\n※ 앤젤라 아나운서를 이미 보유한 경우, 끈 상자 x50을 획득합니다.\n※ 인격 성장 도약 티켓 사용 시, 선택한 인격의 레벨이 40, 동기화 단계가 4단계까지 증가합니다.
   źródło: IAPProduct.json :: dataList[id=201].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited 1st Anniversary Pack. Contains the following items:\n\n· Immediate access to Angela Announcer\n· 3★ Guarantee Decaextraction Ticket x1\n· Identity Takeoff Ticket x1\n\n※ If you have already obtained the Angela Announcer, acquire x50 Thread Crates instead.\n※ Identity Takeoff Ticket raises an Identity’s level to up to 40, and Uptie Tier up to Tier 4.
   PL: Limitowany pakiet na 1. rocznicę. Zawiera:\n\n· Komentatorka Angela, od razu dostępna\n· Los na wydobycie z Tożsamością 3★ x1\n· Bilet skoku Tożsamości x1\n\n※ Jeśli masz już komentatorkę Angelę, otrzymasz skrzynie nici x50.\n※ Bilet skoku Tożsamości podnosi wybraną Tożsamość do 40. poziomu i 4. stopnia synchronizacji.
555. [Przedmioty, sklep i profil gracza [999] — nazwa] 림버스 패스
   źródło: IAPProduct.json :: dataList[id=999].name
   limit: do 40 znaków
   EN: Limbus Pass
   PL: Przepustka Limbus
556. [Przedmioty, sklep i profil gracza [999] — opis] 배틀 패스를 림버스 패스로 업그레이드할 수 있습니다.\n\n※ 새로운 시즌이 시작되면 기존 효과가 만료됩니다.
   źródło: IAPProduct.json :: dataList[id=999].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Upgrades the Battle Pass into the Limbus Pass.\n\n※ Only applies for the current season’s pass.
   PL: Ulepsza przepustkę bojową do Przepustki Limbus.\n\n※ Efekt wygasa wraz z początkiem nowego sezonu.
557. [Przedmioty, sklep i profil gracza [124] — nazwa] 시즌 4 시작 광기 패키지
   źródło: IAPProduct.json :: dataList[id=124].name
   limit: do 50 znaków
   EN: Season 4 Commencement Lunacy Pack
   PL: Pakiet Szaleństwa na start sezonu 4
558. [Przedmioty, sklep i profil gracza [124] — opis] 매 시즌마다 초기화되는 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 광기 x 1300
   źródło: IAPProduct.json :: dataList[id=124].desc
   (powtórzenie elementu 278 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Przedmioty, sklep i profil gracza [125] — nazwa] 시즌 4 정착 지원품
   źródło: IAPProduct.json :: dataList[id=125].name
   limit: do 40 znaków
   EN: Season 4 Settler Supplies
   PL: Pakiet startowy sezonu 4
560. [Przedmioty, sklep i profil gracza [125] — opis] 시즌 4 클리어 올 캐시 기간 동안 구입할 수 있으며, 다음 구성품을 획득할 수 있습니다.\n\n· 광기 x 5040\n· 추출 10회 티켓 x 3\n· 인격 특수 강화 티켓 III x 1\n· 인격 학습 티켓 III x 30\n· 끈 x 80\n· 시즌 4 자아 파편 선택 상자 x 40
   źródło: IAPProduct.json :: dataList[id=125].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Only available for purchase during Season 4. The pack contains the following:\n\n· Lunacy x5040\n· Decaextraction Ticket x3\n· Level Boost Ticket III x1\n· Identity Training Ticket III x30\n· Thread x80\n· Season 4 Nominable Egoshard Crate x40
   PL: Do kupienia w okresie Sezonu 4: Clear All Cathy. Zawiera:\n\n· Szaleństwo x 5040\n· Los na 10 wydobyć x 3\n· Bilet specjalnego ulepszenia Tożsamości III x 1\n· Bilet szkoleniowy Tożsamości III x 30\n· Nić x 80\n· Skrzynia Odłamków Ego do wyboru z sezonu 4 x 40
561. [Przedmioty, sklep i profil gracza [150] — nazwa] 주간 경험치 패키지
   źródło: IAPProduct.json :: dataList[id=150].name
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
562. [Przedmioty, sklep i profil gracza [150] — opis] 매주 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 25\n· 인격 학습 티켓 III x 18
   źródło: IAPProduct.json :: dataList[id=150].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A weekly offer that contains the following:\n\n· Identity Training Ticket IV x25\n· Identity Training Ticket III x18
   PL: Oferta odnawiana co tydzień. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 25\n· Bilet szkoleniowy Tożsamości III x 18
563. [Przedmioty, sklep i profil gracza [151] — nazwa] 월간 경험치 패키지 I
   źródło: IAPProduct.json :: dataList[id=151].name
   (powtórzenie elementu 241 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [Przedmioty, sklep i profil gracza [151] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x72\n· 인격 학습 티켓 III x48
   źródło: IAPProduct.json :: dataList[id=151].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x72\n· Identity Training Ticket III x48
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x72\n· Bilet szkoleniowy Tożsamości III x48
565. [Przedmioty, sklep i profil gracza [152] — nazwa] 월간 경험치 패키지 II
   źródło: IAPProduct.json :: dataList[id=152].name
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
566. [Przedmioty, sklep i profil gracza [152] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x125\n· 인격 학습 티켓 III x72
   źródło: IAPProduct.json :: dataList[id=152].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x125\n· Identity Training Ticket III x72
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x125\n· Bilet szkoleniowy Tożsamości III x72
567. [Przedmioty, sklep i profil gracza [153] — nazwa] 월간 경험치 패키지 III
   źródło: IAPProduct.json :: dataList[id=153].name
   (powtórzenie elementu 245 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
568. [Przedmioty, sklep i profil gracza [153] — opis] 매월 초기화되는 상품으로 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x250\n· 인격 학습 티켓 III x144
   źródło: IAPProduct.json :: dataList[id=153].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A monthly offer that contains the following:\n\n· Identity Training Ticket IV x250\n· Identity Training Ticket III x144
   PL: Oferta odnawiana co miesiąc. Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x250\n· Bilet szkoleniowy Tożsamości III x144
569. [Przedmioty, sklep i profil gracza [202] — nazwa] Full Moon 2024\n기념 인격 성장 패키지
   źródło: IAPProduct.json :: dataList[id=202].name
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Full Moon 2024\nCommemorative\nID Upgrade Pack
   PL: Pakiet rozwoju Tożsamości\nFull Moon 2024
570. [Przedmioty, sklep i profil gracza [202] — opis] Full Moon 2024 캠페인 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 80\n\n※ 도약 모듈 - 인격 동기화 사용 시, 선택한 인격의 동기화 단계가 4단계까지 증가합니다.
   źródło: IAPProduct.json :: dataList[id=202].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited Full Moon 2024 Campaign Commemorative Pack. Contains the following items:\n\n· Takeoff Module - ID Uptie x1\n· Identity Training Ticket IV x80\n\n※ Using the Takeoff Module - ID Uptie raises the selected Identity's Uptie Tier to 4.
   PL: Limitowany pakiet z okazji kampanii Full Moon 2024. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n\n※ Moduł skoku - synchronizacja Tożsamości podnosi wybraną Tożsamość do 4. stopnia synchronizacji.
571. [Przedmioty, sklep i profil gracza [203] — nazwa] Full Moon 2024\n기념 E.G.O 성장 패키지
   źródło: IAPProduct.json :: dataList[id=203].name
   limit: do 70 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Full Moon 2024\nCommemorative\nE.G.O Upgrade Pack
   PL: Pakiet rozwoju E.G.O\nFull Moon 2024
572. [Przedmioty, sklep i profil gracza [203] — opis] Full Moon 2024 캠페인 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 3\n· 도약 모듈 - E.G.O 해석 [WAW] x 1\n\n※ 도약 모듈 - E.G.O 해석 [WAW] 사용 시, 선택한 E.G.O의 환상 해석 단계가 4단계까지 증가합니다. (최대 WAW 등급까지 적용 가능)
   źródło: IAPProduct.json :: dataList[id=203].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited Full Moon 2024 Campaign Commemorative Pack. Contains the following items:\n\n· Decaextraction Ticket x3\n· Takeoff Module - E.G.O Spinning [WAW] x1\n\n※ Using the Takeoff Module - E.G.O Spinning [WAW] raises the selected E.G.O's Threadspinning tier to 4. (Usable only on E.G.Os WAW Level or lower)
   PL: Limitowany pakiet z okazji kampanii Full Moon 2024. Zawiera:\n\n· Los na 10 wydobyć x 3\n· Moduł skoku - interpretacja E.G.O [WAW] x 1\n\n※ Moduł skoku - interpretacja E.G.O [WAW] podnosi wybrane E.G.O do 4. etapu interpretacji Anomalii. (Działa na E.G.O rangi WAW lub niższej)
573. [Przedmioty, sklep i profil gracza [204] — nazwa] Full Moon 2024\n기념 종합 성장 패키지
   źródło: IAPProduct.json :: dataList[id=204].name
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Full Moon 2024\nCommemorative\nComplete Pack
   PL: Kompletny pakiet rozwoju\nFull Moon 2024
574. [Przedmioty, sklep i profil gracza [204] — opis] Full Moon 2024 캠페인 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4\n· 도약 모듈 - 인격 동기화 x 1\n· 도약 모듈 - E.G.O 해석 [WAW] x 1\n· 인격 학습 티켓 IV x 80\n· 끈 x 100\n\n※ 도약 모듈 - 인격 동기화 사용 시, 선택한 인격의 동기화 단계가 4단계까지 증가합니다.\n\n※ 도약 모듈 - E.G.O 해석 [WAW] 사용 시, 선택한 E.G.O의 환상 해석 단계가 4단계까지 증가합니다. (최대 WAW 등급까지 적용 가능)
   źródło: IAPProduct.json :: dataList[id=204].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited Full Moon 2024 Campaign Commemorative Pack. Contains the following items:\n\n· Decaextraction Ticket x4\n· Takeoff Module - ID Uptie x1\n· Takeoff Module - E.G.O Spinning [WAW] x1\n· Identity Training Ticket IV x80\n· Threads x100\n\n※ Using the Takeoff Module - ID Uptie raises the selected Identity's Uptie Tier to 4.\n\n※ Using the Takeoff Module - E.G.O Spinning [WAW] raises the selected E.G.O's Threadspinning tier to 4. (Usable only on E.G.Os WAW Level or lower)
   PL: Limitowany pakiet z okazji kampanii Full Moon 2024. Zawiera:\n\n· Los na 10 wydobyć x 4\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Moduł skoku - interpretacja E.G.O [WAW] x 1\n· Bilet szkoleniowy Tożsamości IV x 80\n· Nić x 100\n\n※ Moduł skoku - synchronizacja Tożsamości podnosi wybraną Tożsamość do 4. stopnia synchronizacji.\n\n※ Moduł skoku - interpretacja E.G.O [WAW] podnosi wybrane E.G.O do 4. etapu interpretacji Anomalii. (Działa na E.G.O rangi WAW lub niższej)
575. [Przedmioty, sklep i profil gracza [401] — nazwa] 복귀 한정 패키지
   źródło: IAPProduct.json :: dataList[id=401].name
   limit: do 40 znaków
   EN: Back to Office Pack
   PL: Limitowany pakiet powrotny
576. [Przedmioty, sklep i profil gracza [401] — opis] 복귀 유저 대상 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n※ 복귀 유저에게만 표시되며, 복귀 이벤트 기간 동안에만 구매할 수 있습니다.\n\n· 추출 티켓 x 5\n· 인격 학습 티켓 IV x 45\n· 끈 x 100
   źródło: IAPProduct.json :: dataList[id=401].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited package for returning managers. Contains the following items:\n※ This item is only visible to returning users, and can be purchased only during the return event period.\n\n· Extraction Ticket x5\n· Identity Training Ticket IV x45\n· Thread x100
   PL: Limitowany pakiet dla powracających graczy. Zawiera:\n※ Widoczny tylko dla powracających graczy i dostępny wyłącznie podczas wydarzenia powrotnego.\n\n· Los na wydobycie x 5\n· Bilet szkoleniowy Tożsamości IV x 45\n· Nić x 100
577. [Przedmioty, sklep i profil gracza [402] — nazwa] 특별 추출 패키지
   źródło: IAPProduct.json :: dataList[id=402].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
578. [Przedmioty, sklep i profil gracza [402] — opis] 「특정 추출 - 라만차랜드 실장 돈키호테」 출시 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct.json :: dataList[id=402].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this「Target Extraction - The Manager of La Manchaland Don Quixote」release commemorative limited pack.\n\n· Decaextraction Ticket x 4
   PL: Limitowany pakiet z okazji premiery: ‘Don Quixote (Zarządca La Manchalandu)’. Zawiera:\n\n· Los na 10 wydobyć x 4
579. [Przedmioty, sklep i profil gracza [403] — nazwa] 인격 육성 패키지
   źródło: IAPProduct.json :: dataList[id=403].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
580. [Przedmioty, sklep i profil gracza [403] — opis] 「특정 추출 - 라만차랜드 실장 돈키호테」 출시 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 50\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct.json :: dataList[id=403].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this「Target Extraction - The Manager of La Manchaland Don Quixote」release commemorative limited pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 50\n· Identity Training Ticket III x 20
   PL: Limitowany pakiet z okazji premiery: ‘Don Quixote (Zarządca La Manchalandu)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 50\n· Bilet szkoleniowy Tożsamości III x 20
581. [Przedmioty, sklep i profil gracza [404] — nazwa] 특별 추출 패키지
   źródło: IAPProduct.json :: dataList[id=404].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
582. [Przedmioty, sklep i profil gracza [404] — opis] 「5.5장 20번구의 기적 BokGak」 이벤트 등장 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct.json :: dataList[id=404].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo III: Miracle in District 20 BokGak」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji wydarzenia ‘Intervallo III: Cud w Dystrykcie 20 BokGak’. Zawiera:\n\n· Los na 10 wydobyć x 4
583. [Przedmioty, sklep i profil gracza [405] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct.json :: dataList[id=405].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
584. [Przedmioty, sklep i profil gracza [405] — opis] 「5.5장 20번구의 기적 BokGak」 이벤트 등장 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - E.G.O 해석 [HE] x 1
   źródło: IAPProduct.json :: dataList[id=405].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Intervallo III: Miracle in District 20 BokGak」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [HE] x 1
   PL: Pakiet z okazji wydarzenia ‘Intervallo III: Cud w Dystrykcie 20 BokGak’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [HE] x 1
585. [Przedmioty, sklep i profil gracza [406] — nazwa] 특별 추출 패키지
   źródło: IAPProduct.json :: dataList[id=406].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
586. [Przedmioty, sklep i profil gracza [406] — opis] 「제5회 발푸르기스의 밤」 이벤트 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct.json :: dataList[id=406].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「The 5th Walpurgis Night」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji wydarzenia ‘Piąta Noc Walpurgii’. Zawiera:\n\n· Los na 10 wydobyć x 4
587. [Przedmioty, sklep i profil gracza [407] — nazwa] 인격 육성 패키지
   źródło: IAPProduct.json :: dataList[id=407].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
588. [Przedmioty, sklep i profil gracza [407] — opis] 「제5회 발푸르기스의 밤」 이벤트 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 50\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct.json :: dataList[id=407].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this「The 5th Walpurgis Night」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 50\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji wydarzenia ‘Piąta Noc Walpurgii’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 50\n· Bilet szkoleniowy Tożsamości III x 20
589. [Przedmioty, sklep i profil gracza [408] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct.json :: dataList[id=408].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [Przedmioty, sklep i profil gracza [408] — opis] 「제5회 발푸르기스의 밤」 이벤트 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - E.G.O 해석 [HE] x 1
   źródło: IAPProduct.json :: dataList[id=408].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「The 5th Walpurgis Night」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [HE] x 1
   PL: Pakiet z okazji wydarzenia ‘Piąta Noc Walpurgii’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [HE] x 1
591. [Przedmioty, sklep i profil gracza [409] — nazwa] 특별 추출 패키지
   źródło: IAPProduct.json :: dataList[id=409].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
592. [Przedmioty, sklep i profil gracza [409] — opis] 「LCB 정기검진」 이벤트 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct.json :: dataList[id=409].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「LCB Regular Check-up」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji wydarzenia ‘Okresowe badania LCB’. Zawiera:\n\n· Los na 10 wydobyć x 4
593. [Przedmioty, sklep i profil gracza [410] — nazwa] 인격 육성 패키지
   źródło: IAPProduct.json :: dataList[id=410].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
594. [Przedmioty, sklep i profil gracza [410] — opis] 「LCB 정기검진」 이벤트 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 50\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct.json :: dataList[id=410].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「LCB Regular Check-up」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 50\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji wydarzenia ‘Okresowe badania LCB’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 50\n· Bilet szkoleniowy Tożsamości III x 20
595. [Przedmioty, sklep i profil gracza [411] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct.json :: dataList[id=411].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
596. [Przedmioty, sklep i profil gracza [411] — opis] 「LCB 정기검진」 이벤트 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - E.G.O 해석 [HE] x 1
   źródło: IAPProduct.json :: dataList[id=411].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「LCB Regular Check-up」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [HE] x 1
   PL: Pakiet z okazji wydarzenia ‘Okresowe badania LCB’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [HE] x 1
597. [Przedmioty, sklep i profil gracza [412] — nazwa] 특별 추출 패키지
   źródło: IAPProduct.json :: dataList[id=412].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
598. [Przedmioty, sklep i profil gracza [412] — opis] 「육참골단 BokGak」 이벤트 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct.json :: dataList[id=412].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Yield My Flesh to Claim Their Bones BokGak」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji wydarzenia ‘Poświęcić ciało, by zmiażdżyć kości BokGak’. Zawiera:\n\n· Los na 10 wydobyć x 4
599. [Przedmioty, sklep i profil gracza [413] — nazwa] 인격 육성 패키지
   źródło: IAPProduct.json :: dataList[id=413].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
600. [Przedmioty, sklep i profil gracza [413] — opis] 「육참골단 BokGak」 이벤트 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 50\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct.json :: dataList[id=413].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Yield My Flesh to Claim Their Bones BokGak」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 50\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji wydarzenia ‘Poświęcić ciało, by zmiażdżyć kości BokGak’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 50\n· Bilet szkoleniowy Tożsamości III x 20
601. [Przedmioty, sklep i profil gracza [414] — nazwa] 인격 육성 패키지
   źródło: IAPProduct.json :: dataList[id=414].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
602. [Przedmioty, sklep i profil gracza [414] — opis] 「신규 인격 · E.G.O 특정 추출 남부 리우 협회 3과 이상 · 흉통 파우스트」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 50\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct.json :: dataList[id=414].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this「New Identity & E.G.O Target Extraction - Liu Association South Section 3 Yi Sang & Thoracalgia Faust」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 50\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Yi Sang (Stow. Liu) · Faust (Ból w Piersi)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 50\n· Bilet szkoleniowy Tożsamości III x 20
603. [Przedmioty, sklep i profil gracza [415] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct.json :: dataList[id=415].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
604. [Przedmioty, sklep i profil gracza [415] — opis] 「신규 인격 · E.G.O 특정 추출 남부 리우 협회 3과 이상 · 흉통 파우스트」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - E.G.O 해석 [HE] x 1
   źródło: IAPProduct.json :: dataList[id=415].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this「New Identity & E.G.O Target Extraction - Liu Association South Section 3 Yi Sang & Thoracalgia Faust」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [HE] x 1
   PL: Pakiet z okazji premiery: ‘Yi Sang (Stow. Liu) · Faust (Ból w Piersi)’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [HE] x 1
605. [Przedmioty, sklep i profil gracza [416] — nazwa] 2주년 기념\n추출 티켓 패키지
   źródło: IAPProduct.json :: dataList[id=416].name
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 2nd Anniversary\nExtraction Ticket Pack
   PL: Pakiet losów\nna 2. rocznicę
606. [Przedmioty, sklep i profil gracza [416] — opis] 2주년 기념 한정 상품으로, 추출과 관련된 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 5
   źródło: IAPProduct.json :: dataList[id=416].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited 2nd Anniversary Pack. Contains the following items:\n\n· Decaextraction Ticket x5
   PL: Limitowany pakiet na 2. rocznicę (wydobycie). Zawiera:\n\n· Los na 10 wydobyć x 5
607. [Przedmioty, sklep i profil gracza [417] — nazwa] 2주년 기념\n인격 육성 패키지
   źródło: IAPProduct.json :: dataList[id=417].name
   limit: do 50 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 2nd Anniversary\nIdentity Growth Pack
   PL: Rozwój Tożsamości\nna 2. rocznicę
608. [Przedmioty, sklep i profil gracza [417] — opis] 2주년 기념 한정 상품으로, 인격 육성과 관련된 다음 구성품을 획득할 수 있습니다.\n\n· 인격 학습 티켓 IV x 125\n· 끈 x 400
   źródło: IAPProduct.json :: dataList[id=417].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited 2nd Anniversary Pack. Contains the following items:\n\n· Identity Training Ticket IV x125\n· Thread x400
   PL: Limitowany pakiet na 2. rocznicę (rozwój Tożsamości). Zawiera:\n\n· Bilet szkoleniowy Tożsamości IV x 125\n· Nić x 400
609. [Przedmioty, sklep i profil gracza [418] — nazwa] 인격 육성 패키지
   źródło: IAPProduct.json :: dataList[id=418].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
610. [Przedmioty, sklep i profil gracza [418] — opis] 「신규 특정 추출 동부 섕크 협회 3과 돈키호테 · 불주먹 사무소 생존자 그레고르」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 50\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct.json :: dataList[id=418].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this「New Target Extraction - Cinq Association East Section 3 Don Quixote & Firefist Office Survivor Gregor」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 50\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Don Quixote (Stow. Cinq) · Gregor (ocalały z Biura Ognista Pięść)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 50\n· Bilet szkoleniowy Tożsamości III x 20
611. [Przedmioty, sklep i profil gracza [419] — nazwa] 특별 추출 패키지
   źródło: IAPProduct.json :: dataList[id=419].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
612. [Przedmioty, sklep i profil gracza [419] — opis] 「심야청소」 이벤트 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct.json :: dataList[id=419].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Nocturnal Sweeping」 release commemorative pack.\n\n· Decaextraction Ticket x 4
   PL: Pakiet z okazji wydarzenia ‘Nocne zamiatanie’. Zawiera:\n\n· Los na 10 wydobyć x 4
613. [Przedmioty, sklep i profil gracza [420] — nazwa] 인격 육성 패키지
   źródło: IAPProduct.json :: dataList[id=420].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
614. [Przedmioty, sklep i profil gracza [420] — opis] 「심야청소」 이벤트 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 50\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct.json :: dataList[id=420].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「Nocturnal Sweeping」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 50\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji wydarzenia ‘Nocne zamiatanie’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 50\n· Bilet szkoleniowy Tożsamości III x 20
615. [Przedmioty, sklep i profil gracza [205] — nazwa] 2주년 기념\n패키지
   źródło: IAPProduct.json :: dataList[id=205].name
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 2nd Anniversary Pack
   PL: Pakiet\nna 2. rocznicę
616. [Przedmioty, sklep i profil gracza [205] — opis] 2주년 기념 한정 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 베르길리우스 아나운서 즉시 이용 가능\n· 3성 인격 출현 추출 티켓 x1\n· 인격 성장 도약 티켓 - ver.2 x1\n\n※ 베르길리우스 아나운서를 이미 보유한 경우, 끈 상자 x50을 획득합니다.\n※ 인격 성장 도약 티켓 - ver.2 사용 시, 선택한 인격의 레벨이 50, 동기화 단계가 4단계까지 증가합니다.
   źródło: IAPProduct.json :: dataList[id=205].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A limited 2nd Anniversary Pack. Contains the following items:\n\n· Immediate access to Vergilius Announcer\n· 3★ Guarantee Decaextraction Ticket x1\n· Identity Takeoff Ticket - ver.2 x1\n\n※ If you have already obtained the Vergilius Announcer, acquire x50 Thread Crates instead.\n※ Identity Takeoff Ticket - ver.2 raises an Identity’s level to up to 50, and Uptie Tier up to Tier 4.
   PL: Limitowany pakiet na 2. rocznicę. Zawiera:\n\n· Komentator Wergiliusz, od razu dostępny\n· Los na wydobycie z Tożsamością 3★ x1\n· Bilet skoku Tożsamości - ver.2 x1\n\n※ Jeśli masz już komentatora Wergiliusza, otrzymasz skrzynie nici x50.\n※ Bilet skoku Tożsamości - ver.2 podnosi wybraną Tożsamość do 50. poziomu i 4. stopnia synchronizacji.
617. [Przedmioty, sklep i profil gracza [421] — nazwa] 인격 육성 패키지
   źródło: IAPProduct.json :: dataList[id=421].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
618. [Przedmioty, sklep i profil gracza [421] — opis] 「신규 특정 추출 중지 작은 아우 싱클레어」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 50\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct.json :: dataList[id=421].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - The Middle Little Brother Sinclair」 release commemorative pack.\n\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 50\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Sinclair (Młodszy Brat Środkowego Palca)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 50\n· Bilet szkoleniowy Tożsamości III x 20
619. [Przedmioty, sklep i profil gracza [422] — nazwa] 특별 추출 패키지
   źródło: IAPProduct.json :: dataList[id=422].name
   (powtórzenie elementu 249 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
620. [Przedmioty, sklep i profil gracza [422] — opis] 「신규 E.G.O 특정 추출 지정 재판 로쟈」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 추출 10회 티켓 x 4
   źródło: IAPProduct.json :: dataList[id=422].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「E.G.O Target Extraction - Indicant's Trial Rodion」 release commemorative pack.\n\n· Decaextraction Ticket x4
   PL: Pakiet z okazji premiery: ‘Wyznaczony Sąd (Rodion)’. Zawiera:\n\n· Los na 10 wydobyć x 4
621. [Przedmioty, sklep i profil gracza [423] — nazwa] E.G.O 성장 패키지
   źródło: IAPProduct.json :: dataList[id=423].name
   (powtórzenie elementu 273 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
622. [Przedmioty, sklep i profil gracza [423] — opis] 「신규 E.G.O 특정 추출 지정 재판 로쟈」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - E.G.O 해석 [WAW] x 1
   źródło: IAPProduct.json :: dataList[id=423].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「E.G.O Target Extraction - Indicant's Trial Rodion」 release commemorative pack.\n\n· Takeoff Module - E.G.O Spinning [WAW] x1
   PL: Pakiet z okazji premiery: ‘Wyznaczony Sąd (Rodion)’. Zawiera:\n\n· Moduł skoku - interpretacja E.G.O [WAW] x 1
623. [Przedmioty, sklep i profil gracza [424] — nazwa] 인격 육성 패키지
   źródło: IAPProduct.json :: dataList[id=424].name
   (powtórzenie elementu 251 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
624. [Przedmioty, sklep i profil gracza [424] — opis] 「신규 특정 추출 R사 제 4무리 순록팀 홍루」 출시 기념 상품으로, 다음 구성품을 획득할 수 있습니다.\n\n· 도약 모듈 - 인격 동기화 x 1\n· 인격 학습 티켓 IV x 50\n· 인격 학습 티켓 III x 20
   źródło: IAPProduct.json :: dataList[id=424].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: You can obtain the following items from this 「New Target Extraction - R Corp. 4th Pack Reindeer Hong Lu」 release commemorative Pack.\n\n· Takeoff Module - ID Uptie x 1\n· Identity Training Ticket IV x 50\n· Identity Training Ticket III x 20
   PL: Pakiet z okazji premiery: ‘Hong Lu (Zespół Reniferów 4. Stada R Corp.)’. Zawiera:\n\n· Moduł skoku - synchronizacja Tożsamości x 1\n· Bilet szkoleniowy Tożsamości IV x 50\n· Bilet szkoleniowy Tożsamości III x 20

## Przedmioty, sklep i profil gracza: IAPSticker
- plik gry: `IAPSticker.json`

625. [Przedmioty, sklep i profil gracza [135] — tekst] 인격 1인 LV 40 성장 가능
   źródło: IAPSticker.json :: dataList[id=135].content
   limit: do 120 znaków
   EN: Can level x1 ID to 40
   PL: Tożsamości do 40. poz.: 1
626. [Przedmioty, sklep i profil gracza [144] — tekst] 인격 2인 LV 40 성장 가능
   źródło: IAPSticker.json :: dataList[id=144].content
   limit: do 120 znaków
   EN: Can level x2 IDs to 40
   PL: Tożsamości do 40. poz.: 2
627. [Przedmioty, sklep i profil gracza [145] — tekst] 인격 4인 LV 40 성장 가능
   źródło: IAPSticker.json :: dataList[id=145].content
   limit: do 120 znaków
   EN: Can level x4 IDs to 40
   PL: Tożsamości do 40. poz.: 4
628. [Przedmioty, sklep i profil gracza [146] — tekst] 인격 9인 LV 40 성장 가능
   źródło: IAPSticker.json :: dataList[id=146].content
   limit: do 120 znaków
   EN: Can level x9 IDs to 40
   PL: Tożsamości do 40. poz.: 9
