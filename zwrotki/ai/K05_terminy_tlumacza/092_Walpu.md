# Zwrotka AI K05 — terminologia i nazwy według Tłumacza (glossary_pl.tsv, R1)

Korekta: wpisy AI ujednolicone z nomenklaturą Tłumacza (`stan_pracy.zip`: `glossary_pl.tsv`, seria R1) — nazwy o identycznym KR, tytuły wiążące, terminy (Przełamanie, Zniekształcenie, Przygnębienie, Zazdrość, Wskaziciel, Mephistopheles, Kierownik, Lochy Lustra, Lustrzana Kolej Refrakcyjna, Interpretacja Anomalii, Hell’s Chicken, imiona nieodmienne…). Wygenerowano `tools/korekta_ai.py terminy`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `Walpu` · elementów: 13

1. [AI · content] 아군이 5회 이상 흐트러지지 않고 접대 성공
   źródło: Walpu10EventText.json :: dataList[id=missionConditionTitle_10170].content
   EN: Complete the Reception with allies becoming Staggered fewer than 5 times
   PL: Ukończ Przyjęcie, nie dopuszczając do Przełamania sojuszników 5 razy lub więcej

2. [AI · content] 문을 눌러 쉬움 난이도 전투에 입장할 수 있습니다. 전투는 입장 시 엔케팔린 모듈을 소모합니다. 쉬움 난이도 전투에서는 인격의 레벨이 65보다 낮은 경우, 65로 상승합니다. 또한 인격의 동기화 단계, E.G.O의 환상해석 단계가 3단계보다 낮은 경우, 3단계로 상승합니다.
   źródło: Walpu10EventText.json :: dataList[id=tutorial_mainui_walpu10_03_desc_01].content
   EN: Select the door to begin the Easy difficulty Encounter. The Encounter consumes Enkephalin Module upon entry. On Easy difficulty, any Deployed Identities under Level 65 will be raised to Level 65. Also, any Deployed Identities and E.G.O under Tier 3 Uptie/Threadspinning Level will be raised to Tier 3 Uptie/Threadspinning Level.
   PL: Dotknij drzwi, aby wejść do walki na poziomie Łatwym. Walka zużywa Moduł Enkefalinu przy wejściu. Na poziomie Łatwym Tożsamości na poziomie niższym niż 65 podnoszone są do poziomu 65. Ponadto Stopień Synchronizacji Tożsamości i Stopień Interpretacji Anomalii E.G.O niższy niż 3 podnoszony jest do 3.

3. [AI · content] 쉬움 난이도 전투를 클리어하면 어려움 난이도 전투가 개방됩니다. 어려움 난이도 전투는 인격의 레벨, 인격의 동기화 단계, E.G.O의 환상해석 단계가 현재 육성 상태로 반영됩니다.
   źródło: Walpu10EventText.json :: dataList[id=tutorial_mainui_walpu10_03_desc_02].content
   EN: Clearing the Easy difficulty Encounter unlocks the Hard difficulty. In Hard difficulty, your Identities' current Levels, Uptie Tiers, and E.G.O Threadspinning Tiers will be reflected.
   PL: Ukończenie walki na poziomie Łatwym odblokowuje walkę na poziomie Trudnym. Na poziomie Trudnym obowiązują obecne Poziomy Tożsamości, Stopnie Synchronizacji Tożsamości i Stopnie Interpretacji Anomalii E.G.O.

4. [AI · content] 문을 눌러 쉬움 난이도 전투에 입장할 수 있습니다.\n제 3회 발푸르기스의 밤 이벤트 기간 도중에는 전투 입장 시 엔케팔린 모듈을 소모합니다.\n쉬움 난이도 전투에서는 인격의 레벨이 45레벨보다 낮은 경우, 45레벨로 상승합니다.\n또한 인격의 동기화 단계가 3단계보다 낮은 경우,\n3단계로 상승합니다.\nE.G.O의 환상 해석 단계는 현재 육성 상태가 반영됩니다.
   źródło: Walpu3EventText.json :: dataList[id=tutorial_mainui_27_walpu3_03_desc_01].content
   EN: Select the door to begin the Easy difficulty Encounter.\nDuring the 3rd Walpurgis Night Event period, the Encounter consumes an Enkephalin Module upon entry.\nOn Easy difficulty, any Deployed Identities under Level 45 will be raised to Level 45.\nAlso, any Deployed Identities under Tier 3 Uptie Level will be raised to Tier 3 Uptie Level.\nHowever, your current E.G.O Threadspinning Tiers will be reflected.
   PL: Dotknij drzwi, aby wejść do walki na poziomie Łatwym.\nW okresie 3. Nocy Walpurgii walka zużywa Moduł Enkefalinu przy wejściu.\nNa poziomie Łatwym Tożsamości na poziomie niższym niż 45 podnoszone są do poziomu 45.\nPonadto Stopień Synchronizacji Tożsamości niższy niż 3\npodnoszony jest do 3.\nStopień Interpretacji Anomalii E.G.O pozostaje bez zmian.

5. [AI · content] 쉬움 난이도 전투를 클리어하면 어려움 난이도 전투가 개방됩니다.\n어려움 난이도 전투는 인격의 레벨, 인격의 동기화 단계, E.G.O의 환상 해석 단계가 현재 육성 상태로 반영됩니다.
   źródło: Walpu3EventText.json :: dataList[id=tutorial_mainui_27_walpu3_03_desc_02].content
   EN: Clearing the Easy difficulty Encounter unlocks the Hard difficulty.\nIn Hard difficulty, your Identities' current Levels, Uptie Tiers, and E.G.O Threadspinning Tiers will be reflected.
   PL: Ukończenie walki na poziomie Łatwym odblokowuje walkę na poziomie Trudnym.\nNa poziomie Trudnym obowiązują obecne Poziomy Tożsamości, Stopnie Synchronizacji Tożsamości i Stopnie Interpretacji Anomalii E.G.O.

6. [AI · content] 문을 눌러 쉬움 난이도 전투에 입장할 수 있습니다.\n제 4회 발푸르기스의 밤 이벤트 기간 도중에는 전투 입장 시 엔케팔린 모듈을 소모합니다.\n쉬움 난이도 전투에서는 인격의 레벨이 45레벨보다 낮은 경우, 45레벨로 상승합니다.\n또한 인격의 동기화 단계, E.G.O의 환상 해석 단계가 3단계보다 낮은 경우, 3단계로 상승합니다.
   źródło: Walpu4EventText.json :: dataList[id=tutorial_mainui_walpu4_03_desc_01].content
   EN: Select the door to begin the Easy difficulty Encounter.\nDuring the 4th Walpurgis Night Event period, the Encounter consumes an Enkephalin Module upon entry. \nOn Easy difficulty, any Deployed Identities under Level 45 will be raised to Level 45.\nAlso, any Deployed Identities and E.G.O under Tier 3 Uptie/Threadspinning Level will be raised to Tier 3 Uptie Level.
   PL: Dotknij drzwi, aby wejść do walki na poziomie Łatwym.\nW okresie 4. Nocy Walpurgii walka zużywa Moduł Enkefalinu przy wejściu.\nNa poziomie Łatwym Tożsamości na poziomie niższym niż 45 podnoszone są do poziomu 45.\nPonadto Stopień Synchronizacji Tożsamości i Stopień Interpretacji Anomalii E.G.O niższy niż 3 podnoszony jest do 3.

7. [AI · content] 쉬움 난이도 전투를 클리어하면 어려움 난이도 전투가 개방됩니다. 어려움 난이도 전투는 인격의 레벨, 인격의 동기화 단계, E.G.O의 환상해석 단계가 현재 육성 상태로 반영됩니다.
   źródło: Walpu4EventText.json :: dataList[id=tutorial_mainui_walpu4_03_desc_02].content
   EN: Clearing the Easy difficulty Encounter unlocks the Hard difficulty. In Hard difficulty, your Identities' current Levels, Uptie Tiers, and E.G.O Threadspinning Tiers will be reflected.
   PL: Ukończenie walki na poziomie Łatwym odblokowuje walkę na poziomie Trudnym. Na poziomie Trudnym obowiązują obecne Poziomy Tożsamości, Stopnie Synchronizacji Tożsamości i Stopnie Interpretacji Anomalii E.G.O.

8. [AI · content] 문을 눌러 쉬움 난이도 전투에 입장할 수 있습니다.\n제 5회 발푸르기스의 밤 이벤트 기간 도중에는 전투 입장 시 엔케팔린 모듈을 소모합니다.\n쉬움 난이도 전투에서는 인격의 레벨이 50레벨보다 낮은 경우, 50레벨로 상승합니다.\n또한 인격의 동기화 단계가 3단계보다 낮은 경우,\n3단계로 상승합니다.\nE.G.O의 환상 해석 단계는 현재 육성 상태가 반영됩니다.
   źródło: Walpu5EventText.json :: dataList[id=tutorial_mainui_27_Walpu5_03_desc_01].content
   EN: Select the door to begin the Easy difficulty Encounter.\nDuring the 5th Walpurgis Night Event period, the Encounter consumes an Enkephalin Module upon entry. On Easy difficulty, any Deployed Identities under Level 50 will be raised to Level 50.\nAlso, any Deployed Identities under Tier 3 Uptie Level will be raised to Tier 3 Uptie Level.\nHowever, your current E.G.O Threadspinning Tiers will be reflected.
   PL: Dotknij drzwi, aby wejść do walki na poziomie Łatwym.\nW okresie 5. Nocy Walpurgii walka zużywa Moduł Enkefalinu przy wejściu. Na poziomie Łatwym Tożsamości na poziomie niższym niż 50 podnoszone są do poziomu 50.\nPonadto Stopień Synchronizacji Tożsamości niższy niż 3\npodnoszony jest do 3.\nStopień Interpretacji Anomalii E.G.O pozostaje bez zmian.

9. [AI · content] 쉬움 난이도 전투를 클리어하면 어려움 난이도 전투가 개방됩니다.\n어려움 난이도 전투는 인격의 레벨, 인격의 동기화 단계, E.G.O의 환상 해석 단계가 현재 육성 상태로 반영됩니다.
   źródło: Walpu5EventText.json :: dataList[id=tutorial_mainui_27_Walpu5_03_desc_02].content
   EN: Clearing the Easy difficulty Encounter unlocks the Hard difficulty.\nIn Hard difficulty, your Identities' current Levels, Uptie Tiers, and E.G.O Threadspinning Tiers will be reflected.
   PL: Ukończenie walki na poziomie Łatwym odblokowuje walkę na poziomie Trudnym.\nNa poziomie Trudnym obowiązują obecne Poziomy Tożsamości, Stopnie Synchronizacji Tożsamości i Stopnie Interpretacji Anomalii E.G.O.

10. [AI · content] 문을 눌러 쉬움 난이도 전투에 입장할 수 있습니다.\n제 6회 발푸르기스의 밤 이벤트 기간 도중에는 전투 입장 시 엔케팔린 모듈을 소모합니다.\n쉬움 난이도 전투에서는 인격의 레벨이 55레벨보다 낮은 경우, 55레벨로 상승합니다.\n또한 인격의 동기화 단계, E.G.O의 환상 해석 단계가 3단계보다 낮은 경우, 3단계로 상승합니다.
   źródło: Walpu6EventText.json :: dataList[id=tutorial_mainui_walpu6_03_desc_01].content
   EN: Select the door to begin the Easy difficulty Encounter.\nDuring the 6th Walpurgis Night Event period, the Encounter consumes an Enkephalin Module upon entry. \nOn Easy difficulty, any Deployed Identities under Level 55 will be raised to Level 55.\nAlso, any Deployed Identities and E.G.O under Tier 3 Uptie/Threadspinning Level will be raised to Tier 3 Uptie Level.
   PL: Dotknij drzwi, aby wejść do walki na poziomie Łatwym.\nW okresie 6. Nocy Walpurgii walka zużywa Moduł Enkefalinu przy wejściu.\nNa poziomie Łatwym Tożsamości na poziomie niższym niż 55 podnoszone są do poziomu 55.\nPonadto Stopień Synchronizacji Tożsamości i Stopień Interpretacji Anomalii E.G.O niższy niż 3 podnoszony jest do 3.

11. [AI · content] 쉬움 난이도 전투를 클리어하면 어려움 난이도 전투가 개방됩니다. 어려움 난이도 전투는 인격의 레벨, 인격의 동기화 단계, E.G.O의 환상해석 단계가 현재 육성 상태로 반영됩니다.
   źródło: Walpu6EventText.json :: dataList[id=tutorial_mainui_walpu6_03_desc_02].content
   EN: Clearing the Easy difficulty Encounter unlocks the Hard difficulty. In Hard difficulty, your Identities' current Levels, Uptie Tiers, and E.G.O Threadspinning Tiers will be reflected.
   PL: Ukończenie walki na poziomie Łatwym odblokowuje walkę na poziomie Trudnym. Na poziomie Trudnym obowiązują obecne Poziomy Tożsamości, Stopnie Synchronizacji Tożsamości i Stopnie Interpretacji Anomalii E.G.O.

12. [AI · content] 문을 눌러 쉬움 난이도 전투에 입장할 수 있습니다.\n제 8회 발푸르기스의 밤 이벤트 기간 도중에는 전투 입장 시 엔케팔린 모듈을 소모합니다.\n쉬움 난이도 전투에서는 인격의 레벨이 60레벨보다 낮은 경우, 60레벨로 상승합니다.\n또한 인격의 동기화 단계, E.G.O의 환상 해석 단계가 3단계보다 낮은 경우, 3단계로 상승합니다.
   źródło: Walpu8EventText.json :: dataList[id=tutorial_mainui_walpu8_03_desc_01].content
   EN: Select the door to begin the Easy difficulty Encounter.\nDuring the 8th Walpurgis Night Event period, the Encounter consumes an Enkephalin Module upon entry. \nOn Easy difficulty, any Deployed Identities under Level 60 will be raised to Level 60.\nAlso, any Deployed Identities and E.G.O under Tier 3 Uptie/Threadspinning Level will be raised to Tier 3 Uptie Level.
   PL: Dotknij drzwi, aby wejść do walki na poziomie Łatwym.\nW okresie 8. Nocy Walpurgii walka zużywa Moduł Enkefalinu przy wejściu.\nNa poziomie Łatwym Tożsamości na poziomie niższym niż 60 podnoszone są do poziomu 60.\nPonadto Stopień Synchronizacji Tożsamości i Stopień Interpretacji Anomalii E.G.O niższy niż 3 podnoszony jest do 3.

13. [AI · content] 쉬움 난이도 전투를 클리어하면 어려움 난이도 전투가 개방됩니다. 어려움 난이도 전투는 인격의 레벨, 인격의 동기화 단계, E.G.O의 환상해석 단계가 현재 육성 상태로 반영됩니다.
   źródło: Walpu8EventText.json :: dataList[id=tutorial_mainui_walpu8_03_desc_02].content
   EN: Clearing the Easy difficulty Encounter unlocks the Hard difficulty. In Hard difficulty, your Identities' current Levels, Uptie Tiers, and E.G.O Threadspinning Tiers will be reflected.
   PL: Ukończenie walki na poziomie Łatwym odblokowuje walkę na poziomie Trudnym. Na poziomie Trudnym obowiązują obecne Poziomy Tożsamości, Stopnie Synchronizacji Tożsamości i Stopnie Interpretacji Anomalii E.G.O.
