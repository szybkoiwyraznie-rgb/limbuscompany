# Zwrotka AI K06 — formy Tłumacza (K03) w pozostałych tekstach AI i przecieki etykiet

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K06_nazwy_tlumacza_w_tekstach.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `HellsChicken` · elementów: 5

1. [AI · content] 획득한 봉이 수
   źródło: HellsChicken.json :: dataList[id=earned_doll_count].content
   EN: Bongy Plushies
   PL: Zdobyte Pluszaki Bongi

2. [AI · content] 이벤트 인격 및 E.G.O 편성 시,\n[봉이 인형] 획득량 상승
   źródło: HellsChicken.json :: dataList[id=hells_chicken_additional_effect_desc].content
   EN: Event Identities and E.G.O on the team\nboost the amnt. of [Bongy Plushies] earned.
   PL: Mając w składzie Tożsamości i E.G.O wydarzenia,\nzwiększasz zdobywanie [Pluszaków Bongi]

3. [AI · content] 이벤트 기간 동안 해당 인격, E.G.O 편성 시 <color=#f8c200>[봉이 인형]의 획득량이 상승</color>합니다.
   źródło: HellsChicken.json :: dataList[id=hells_chicken_bonus_description].content
   EN: During the event, having the listed Identities and E.G.O on your team <color=#f8c200>increases the amount of [Bongy Plushies] earned</color>.
   PL: W okresie wydarzenia, mając w składzie wskazane Tożsamości i E.G.O, <color=#f8c200>zwiększasz zdobywanie [Pluszaków Bongi]</color>.

4. [AI · content] 봉이 인형
   źródło: HellsChicken.json :: dataList[id=hells_chicken_doll_name].content
   EN: Bongy Plush
   PL: Pluszak Bongi

5. [AI · content] 헬스 치킨 혹은 주요 이야기의 스테이지, 던전을 클리어하여 <color=#990000>[봉이 인형]</color>을 획득할 수 있습니다.\n\n관리자 님은 획득한 <color=#990000>[봉이 인형]</color>의 수에 비례하여 <color=#990000>[쿠폰 교환]</color>에서 다양한 보상을 얻을 수 있습니다.
   źródło: HellsChicken.json :: dataList[id=hells_chicken_reward_event_description].content
   EN: Clear Hell’s Chicken Event Stages, Main Story Stages, or Dungeons to earn <color=#990000>[Bongy Plushies]</color>.\n\nYou can redeem various rewards from the <color=#990000>[Coupon Trade-in]</color> based on the number of <color=#990000>[Bongy Plushies]</color> you have.
   PL: Ukończywszy etapy i lochy Hell’s Chicken lub Głównej Fabuły, zdobędziesz <color=#990000>[Pluszaki Bongi]</color>.\n\nProporcjonalnie do liczby zdobytych <color=#990000>[Pluszaków Bongi]</color> możesz odbierać różne nagrody w <color=#990000>[Wymianie Kuponów]</color>.
