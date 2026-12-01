# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `ShopUI` · elementów: 3

1. [AI · content] 엔케팔린 충전
   źródło: ShopUI.json :: dataList[id=mainui_shop_charge_enkephalin_tab].content
   EN: Charge Enkephalin
   PL: Ładunek Enkefaliny

2. [AI · content] 박스로 충전
   źródło: ShopUI.json :: dataList[id=shopui_charge_as_box].content
   EN: Use Boxes
   PL: Ładunek za Skrzynki

3. [AI · content] 광기로 충전
   źródło: ShopUI.json :: dataList[id=shopui_charge_as_lunacy].content
   EN: Use Lunacy
   PL: Ładunek za Szaleństwo
