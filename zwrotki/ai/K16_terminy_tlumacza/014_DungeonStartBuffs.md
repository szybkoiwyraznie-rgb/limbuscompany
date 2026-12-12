# Zwrotka AI K16 — K16 — terminy statusów według Tłumacza (LC_PL5)

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K16_terminy_tlumacza.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `DungeonStartBuffs` · elementów: 32

1. [AI · description] 입장 시, 선택한 키워드의 무작위 <color=#5bffde>3등급 기프트 중 {0}개 선택</color>하여 획득
   źródło: DungeonStartBuffs.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   EN: Upon entry, gain {0} <color=#5bffde>Tier 3 E.G.O Gift(s) of your choice</color> for your selected Keyword category
   PL: Przy wejściu <color=#5bffde>wybierasz {0} spośród losowych E.G.O Gift rangi 3</color> wybranego słowa kluczowego

2. [AI · description] 합성 시, 합성 결과(3등급 이상)보다 두 단계 낮은 무작위 <color=#5bffde>기프트</color> 획득 (상점별 1회)
   źródło: DungeonStartBuffs.json :: dataList[id=ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE].description
   EN: When Fusing, gain a <color=#5bffde>random additional E.G.O Gift</color> 2 Tiers below the Fusion result(must be Tier 3 or higher) (once per Shop)
   PL: Przy Syntezowaniu otrzymujesz losowy <color=#5bffde>E.G.O Gift</color> o 2 rangi niższy od wyniku Syntezy (min. ranga 3; 1 raz na Sklep)

3. [AI · description] <color=#5bffde>상점 기프트 목록</color> +{0}
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_SHOP_EGO_GIFT_SLOT].description
   EN: <color=#5bffde>Shop E.G.O Gift Selection</color> +{0}
   PL: <color=#5bffde>Oferta E.G.O Gift w Sklepie</color> +{0}

4. [AI · description] 상점에서 <color=#5bffde>높은 등급 기프트</color> 등장 확률 상승
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_SHOP_HIGH_TIER_EGO_GIFT_CHANCE].description
   EN: Greater chance for <color=#5bffde>high Tier E.G.O Gifts</color> to appear in Shops
   PL: Większa szansa na pojawienie się <color=#5bffde>E.G.O Gift wysokiej rangi</color> w Sklepie

5. [AI · description] <color=#5bffde>기프트 판매 비용</color> {0}% 증가 (상점별 1회)
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE].description
   EN: Increase <color=#5bffde>E.G.O Gift sale price</color> by {0}% (once per Shop)
   PL: <color=#5bffde>Cena sprzedaży E.G.O Gift</color> +{0}% (1 raz na Sklep)

6. [AI · description] <color=#5bffde>시작 기프트</color> 수 +{0}
   źródło: DungeonStartBuffs.json :: dataList[id=ADDITIONAL_START_EGO_GIFT_SELECT].description
   EN: <color=#5bffde>Starting E.G.O Gift</color> Choice +{0}
   PL: Liczba <color=#5bffde>początkowych E.G.O Gift</color> +{0}

7. [AI · description] 3<color=#f8c200>/5층</color> 입장 시, <color=#f8c200>선택한 키워드</color>의 무작위 3등급 <color=#5bffde>기프트</color> 1개 획득
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3F_5F].description
   EN: Upon entering Floor 3<color=#f8c200>/Floor 5</color>, gain 1 Tier 3 <color=#5bffde>E.G.O Gift</color> from the <color=#f8c200>selected Keyword category</color>
   PL: Przy wejściu na 3.<color=#f8c200>/5. piętro</color> otrzymujesz 1 los. <color=#5bffde>E.G.O Gift</color> rangi 3 z <color=#f8c200>wybranego słowa kluczowego</color>

8. [AI · description] 입장 시, 선택한 키워드의 무작위 3등급 <color=#5bffde>기프트</color> 중 {0}개 선택하여 획득 (해당 등급 없을 시, 낮은 등급 출현)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   EN: Upon entry, gain {0} Tier 3 <color=#5bffde>E.G.O Gift(s)</color> of your choice for the selected Keyword (if no remaining Gifts meet the conditions, a lower Tier one will appear instead)
   PL: Przy wejściu wybierasz {0} spośród losowych <color=#5bffde>E.G.O Gift</color> rangi 3 wybranego słowa kluczowego (w razie braku — niższej rangi)

9. [AI · description] 입장 시, 선택한 키워드의 무작위 3등급 <color=#5bffde>기프트</color> 중 <color=#f8c200>{0}개 선택</color>하여 획득 (해당 등급 없을 시, 낮은 등급 출현)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR_TEXT_HIGHLIGHT].description
   EN: Upon entry, gain <color=#f8c200>{0} Tier 3</color> <color=#5bffde>E.G.O Gift(s)</color> <color=#f8c200>of your choice</color> for the selected Keyword (if no remaining Gifts meet the conditions, a lower Tier one will appear instead)
   PL: Przy wejściu <color=#f8c200>wybierasz {0}</color> spośród losowych <color=#5bffde>E.G.O Gift</color> rangi 3 wybranego słowa kluczowego (w razie braku — niższej rangi)

10. [AI · description] 상점 입장 시, <color=#5bffde>합성 · 판매용 기프트</color> 1개 획득\n<color=#f8c200>· 5층 이하 : 1~3등급\n· 6층 이상 : 2~3등급</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_2].description
   EN: Upon entering a Shop, gain 1 <color=#5bffde>'For Fuse or Sale only E.G.O Gift'</color>\n<color=#f8c200>· Floor 5 or lower : Tier 1~3\n· Floor 6 or higher : Tier 2~3</color>
   PL: Przy wejściu do Sklepu otrzymujesz 1 <color=#5bffde>E.G.O Gift do Syntezy/Sprzedaży</color>\n<color=#f8c200>· Piętro 5 lub niższe: ranga 1~3\n· Piętro 6 lub wyższe: ranga 2~3</color>

11. [AI · description] 상점 입장 시, <color=#5bffde>합성 · 판매용 기프트</color> 1개 획득\n<color=#f8c200>· 5층 이하 : 2~3등급\n· 6층 이상 : 3~4등급</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_3].description
   EN: Upon entering a Shop, gain 1 <color=#5bffde>'For Fuse or Sale only E.G.O Gift'</color>\n<color=#f8c200>· Floor 5 or lower : Tier 2~3\n· Floor 6 or higher : Tier 3~4</color>
   PL: Przy wejściu do Sklepu otrzymujesz 1 <color=#5bffde>E.G.O Gift do Syntezy/Sprzedaży</color>\n<color=#f8c200>· Piętro 5 lub niższe: ranga 2~3\n· Piętro 6 lub wyższe: ranga 3~4</color>

12. [AI · description] <color=#f8c200>상점 입장 시, 보유한 기프트 등급 합계만큼 코스트 획득 (최대 {1})</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_COST_BY_EGOGIFT_TIER_TOTAL_ON_ENTER_SHOP].description
   EN: <color=#f8c200>Upon entering a Shop, add up all the Tier numbers of currently owned E.G.O Gifts and gain it as Cost (max {1})</color>
   PL: <color=#f8c200>Przy wejściu do Sklepu zyskujesz Koszt równy sumie rang posiadanych E.G.O Gift (maks. {1})</color>

13. [AI · description] 합성 시, 합성 결과(3등급 이상)보다 두 단계 낮은 무작위 <color=#5bffde>기프트</color> 획득 (상점별 1회)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE].description
   EN: When Fusing, gain a <color=#5bffde>random additional E.G.O Gift</color> 2 Tiers below the Fusion result(must be Tier 3 or higher) (once per Shop)
   PL: Przy Syntezowaniu otrzymujesz losowy <color=#5bffde>E.G.O Gift</color> o 2 rangi niższy od wyniku Syntezy (min. ranga 3; 1 raz na Sklep)

14. [AI · description] 합성 시, 합성 결과(3등급 이상)보다 <color=#f8c200>한 단계</color> 낮은 무작위 <color=#5bffde>기프트</color> 획득 (상점별 1회)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE_1].description
   EN: When Fusing, gain a <color=#5bffde>random additional E.G.O Gift</color> <color=#f8c200>1 Tier</color> below the Fusion result(must be Tier 3 or higher) (once per Shop)
   PL: Przy Syntezowaniu otrzymujesz losowy <color=#5bffde>E.G.O Gift</color> o <color=#f8c200>1 rangę</color> niższy od wyniku Syntezy (min. ranga 3; 1 raz na Sklep)

15. [AI · description] <color=#5bffde>상점 기프트</color> 목록 +{0}
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_SHOP_EGO_GIFT_SLOT].description
   EN: <color=#5bffde>Shop E.G.O Gift</color> Choice +{0}
   PL: Oferta <color=#5bffde>E.G.O Gift w Sklepie</color> +{0}

16. [AI · description] 상점에서 <color=#5bffde>높은 등급 기프트 등장 확률 상승</color>
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_SHOP_HIGH_TIER_EGO_GIFT_CHANCE].description
   EN: <color=#5bffde>Greater chance for high Tier E.G.O Gifts</color> to appear in Shops
   PL: <color=#5bffde>Większa szansa na E.G.O Gift wysokiej rangi</color> w Sklepie

17. [AI · description] <color=#5bffde>기프트 판매 비용</color> {0}% 증가 (상점별 1회)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE].description
   EN: Increase <color=#5bffde>E.G.O Gift sale price</color> by {0}% (once per Shop)
   PL: <color=#5bffde>Cena sprzedaży E.G.O Gift</color> +{0}% (1 raz na Sklep)

18. [AI · description] <color=#5bffde>기프트 판매 비용</color> <color=#f8c200>{0}%</color> 증가 (상점별 1회)
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE_TEXT_HIGHLIGHT].description
   EN: Increase <color=#5bffde>E.G.O Gift sale price</color> by <color=#f8c200>{0}%</color> (once per Shop)
   PL: <color=#5bffde>Cena sprzedaży E.G.O Gift</color> +<color=#f8c200>{0}%</color> (1 raz na Sklep)

19. [AI · description] 시작 <color=#5bffde>기프트</color> 수 +{0}
   źródło: DungeonStartBuffs_MD6.json :: dataList[id=ADDITIONAL_START_EGO_GIFT_SELECT].description
   EN: Starting <color=#5bffde>E.G.O Gift</color> Choice +{0}
   PL: Liczba początkowych <color=#5bffde>E.G.O Gift</color> +{0}

20. [AI · description] 3<color=#f8c200>/5층</color> 입장 시, <color=#f8c200>선택한 키워드</color>의 무작위 3등급 <color=#627eff>기프트</color> 1개 획득
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_EGO_GIFT_ON_ENTER_3F_5F].description
   EN: Upon entering Floor 3<color=#f8c200>/Floor 5</color>, gain 1 Tier 3 <color=#627eff>E.G.O Gift</color> from the <color=#f8c200>selected Keyword category</color>
   PL: Przy wejściu na 3.<color=#f8c200>/5. piętro</color> otrzymujesz 1 los. <color=#627eff>E.G.O Gift</color> rangi 3 z <color=#f8c200>wybranego słowa kluczowego</color>

21. [AI · description] 입장 시, 선택한 키워드의 무작위 3등급 <color=#627eff>기프트</color> 중 {0}개 선택하여 획득 (해당 등급 없을 시, 낮은 등급 출현)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR].description
   EN: Upon entry, gain {0} Tier 3 <color=#627eff>E.G.O Gift(s)</color> of your choice for the selected Keyword (if no remaining Gifts meet the conditions, a lower Tier one will appear instead)
   PL: Przy wejściu wybierasz {0} spośród losowych <color=#627eff>E.G.O Gift</color> rangi 3 wybranego słowa kluczowego (w razie braku — niższej rangi)

22. [AI · description] 입장 시, 선택한 키워드의 무작위 3등급 <color=#627eff>기프트</color> 중 <color=#f8c200>{0}개 선택</color>하여 획득 (해당 등급 없을 시, 낮은 등급 출현)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_KEYWORD_EGO_GIFT_ON_ENTER_1ST_FLOOR_TEXT_HIGHLIGHT].description
   EN: Upon entry, gain <color=#f8c200>{0} Tier 3</color> <color=#627eff>E.G.O Gift(s)</color> <color=#f8c200>of your choice</color> for the selected Keyword (if no remaining Gifts meet the conditions, a lower Tier one will appear instead)
   PL: Przy wejściu <color=#f8c200>wybierasz {0}</color> spośród losowych <color=#627eff>E.G.O Gift</color> rangi 3 wybranego słowa kluczowego (w razie braku — niższej rangi)

23. [AI · description] 상점 입장 시, <color=#627eff>합성 · 판매용 기프트</color> 1개 획득\n<color=#f8c200>· 5층 이하 : 1~3등급\n· 6층 이상 : 2~3등급</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_2].description
   EN: Upon entering a Shop, gain 1 <color=#627eff>'For Fuse or Sale only E.G.O Gift'</color>\n<color=#f8c200>· Floor 5 or lower : Tier 1~3\n· Floor 6 or higher : Tier 2~3</color>
   PL: Przy wejściu do Sklepu otrzymujesz 1 <color=#627eff>E.G.O Gift do Syntezy/Sprzedaży</color>\n<color=#f8c200>· Piętro 5 lub niższe: ranga 1~3\n· Piętro 6 lub wyższe: ranga 2~3</color>

24. [AI · description] 상점 입장 시, <color=#627eff>합성 · 판매용 기프트</color> 1개 획득\n<color=#f8c200>· 5층 이하 : 2~3등급\n· 6층 이상 : 3~4등급</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_3_TIER_RANDOM_MATERIAL_EGO_GIFT_ON_ENTER_SHOP_3].description
   EN: Upon entering a Shop, gain 1 <color=#627eff>'For Fuse or Sale only E.G.O Gift'</color>\n<color=#f8c200>· Floor 5 or lower : Tier 2~3\n· Floor 6 or higher : Tier 3~4</color>
   PL: Przy wejściu do Sklepu otrzymujesz 1 <color=#627eff>E.G.O Gift do Syntezy/Sprzedaży</color>\n<color=#f8c200>· Piętro 5 lub niższe: ranga 2~3\n· Piętro 6 lub wyższe: ranga 3~4</color>

25. [AI · description] <color=#f8c200>상점 입장 시, 보유한 기프트 등급 합계만큼 코스트 획득 (최대 {1})</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_COST_BY_EGOGIFT_TIER_TOTAL_ON_ENTER_SHOP].description
   EN: <color=#f8c200>Upon entering a Shop, add up all the Tier numbers of currently owned E.G.O Gifts and gain it as Cost (max {1})</color>
   PL: <color=#f8c200>Przy wejściu do Sklepu zyskujesz Koszt równy sumie rang posiadanych E.G.O Gift (maks. {1})</color>

26. [AI · description] 합성 시, 합성 결과(3등급 이상)보다 두 단계 낮은 무작위 <color=#627eff>기프트</color> 획득 (상점별 1회)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE].description
   EN: When Fusing, gain a <color=#627eff>random additional E.G.O Gift</color> 2 Tiers below the Fusion result(must be Tier 3 or higher) (once per Shop)
   PL: Przy Syntezowaniu otrzymujesz losowy <color=#627eff>E.G.O Gift</color> o 2 rangi niższy od wyniku Syntezy (min. ranga 3; 1 raz na Sklep)

27. [AI · description] 합성 시, 합성 결과(3등급 이상)보다 <color=#f8c200>한 단계</color> 낮은 무작위 <color=#627eff>기프트</color> 획득 (상점별 1회)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ACQUIRE_LOWER_TIER_RANDOM_EGO_GIFT_ON_COMBINE_1].description
   EN: When Fusing, gain a <color=#627eff>random additional E.G.O Gift</color> <color=#f8c200>1 Tier</color> below the Fusion result(must be Tier 3 or higher) (once per Shop)
   PL: Przy Syntezowaniu otrzymujesz losowy <color=#627eff>E.G.O Gift</color> o <color=#f8c200>1 rangę</color> niższy od wyniku Syntezy (min. ranga 3; 1 raz na Sklep)

28. [AI · description] <color=#627eff>상점 기프트</color> 목록 +{0}
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_SHOP_EGO_GIFT_SLOT].description
   EN: <color=#627eff>Shop E.G.O Gift</color> Choice +{0}
   PL: Oferta <color=#627eff>E.G.O Gift w Sklepie</color> +{0}

29. [AI · description] 상점에서 <color=#627eff>높은 등급 기프트 등장 확률 상승</color>
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_SHOP_HIGH_TIER_EGO_GIFT_CHANCE].description
   EN: <color=#627eff>Greater chance for high Tier E.G.O Gifts</color> to appear in Shops
   PL: <color=#627eff>Większa szansa na E.G.O Gift wysokiej rangi</color> w Sklepie

30. [AI · description] <color=#627eff>기프트 판매 비용</color> {0}% 증가 (상점별 1회)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE].description
   EN: Increase <color=#627eff>E.G.O Gift sale price</color> by {0}% (once per Shop)
   PL: <color=#627eff>Cena sprzedaży E.G.O Gift</color> +{0}% (1 raz na Sklep)

31. [AI · description] <color=#627eff>기프트 판매 비용</color> <color=#f8c200>{0}%</color> 증가 (상점별 1회)
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_SHOP_SELL_EGO_GIFT_COST_RATE_ONCE_TEXT_HIGHLIGHT].description
   EN: Increase <color=#627eff>E.G.O Gift sale price</color> by <color=#f8c200>{0}%</color> (once per Shop)
   PL: <color=#627eff>Cena sprzedaży E.G.O Gift</color> +<color=#f8c200>{0}%</color> (1 raz na Sklep)

32. [AI · description] 시작 <color=#627eff>기프트</color> 수 +{0}
   źródło: DungeonStartBuffs_MD7.json :: dataList[id=ADDITIONAL_START_EGO_GIFT_SELECT].description
   EN: Starting <color=#627eff>E.G.O Gift</color> Choice +{0}
   PL: Liczba początkowych <color=#627eff>E.G.O Gift</color> +{0}
