# Zwrotka AI K11 — formy Tłumacza w tekstach AI według K11_zasady_kr_nazwy.tsv

Korekta: w tekstach AI stare formy nazw zastąpione formami Tłumacza (`stan_pracy.zip`) według jawnej tabeli `K11_zasady_kr_nazwy.tsv` (zakres KR → wzorzec → zamiana). Wpisy pozostają `origin: ai` — zwrotka Tłumacza je zastąpi. Wygenerowano `tools/korekta_ai.py podmiany`; import wyłącznie przez `tools/import_zwrotki.py --ai`.

Rodzina plików: `BattleKeywords` · elementów: 21

1. [AI · name] 조력자 - 외장 강화 장치
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=ExternalUpgradeModule].name
   EN: Little Handy - External Upgrade Module
   PL: Pomocnik - Zewnętrzne Urządzenie Wzmacniające

2. [AI · desc] - 성도의 손 사용 시, 다음 턴에 1회 추가로 발동\n- 턴 시작 시, 이번 전투 동안 성도의 손으로 명흔을 제거한 횟수만큼 공격 레벨 증가, 방어 레벨 증가 얻음 (각각 최대 4)
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=HousekeepingAssistantModule].desc
   EN: - When activating the Hand of the Saint, it activates again once next turn\n- Turn Start: gain Offense Level Up and Defense Level Up equal to the number of times Nethersea Brand was removed by using the Hand of the Saint during this Encounter (max 4 each)
   PL: - Przy aktywacji Dłoni Świętego aktywuje się ponownie raz w następnej turze\n- Na początku tury zyskuje Wzrost Poziomu Ataku i Wzrost Poziomu Obrony równy liczbie usunięć Piętna Morza Otchłani przez Dłoń Świętego w tej walce (każdy maks. 4)

3. [AI · name] 조력자 - 가사 보조 모듈
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=HousekeepingAssistantModule].name
   EN: Little Handy - Housekeeping Assistant Module
   PL: Pomocnik - Moduł Pomocy Domowej

4. [AI · summary] 성도의 손 사용 시, 다음 턴에 1회 추가 발동\n명흔 제거한 횟수만큼 공격 레벨 증가, 방어 레벨 증가 얻음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=HousekeepingAssistantModule].summary
   EN: When activating the Hand of the Saint, it activates again once next turn\nTurn Start: gain Offense Level Up and Defense Level Up equal to the number of times Nethersea Brand was removed
   PL: Przy aktywacji Dłoni Świętego aktywuje się ponownie raz w następnej turze\nZyskuje Wzrost Poziomu Ataku i Wzrost Poziomu Obrony równy liczbie usunięć Piętna Morza Otchłani

5. [AI · name] 조력자 - 운동 증량 펌웨어
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=IncrementalMotionFirmware].name
   EN: Little Handy - Incremental Motion Firmware
   PL: Pomocnik - Firmware Zwiększania Ruchu

6. [AI · desc] - 명흔이 아군에게 더 이상 피해를 입히지 않고 신경 손상을 부여하지 않음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=MiniDecontaminationKit].desc
   EN: - Nethersea Brand no longer inflicts Nervous Impairment or deals damage to allies
   PL: - Piętno Morza Otchłani nie zadaje już sojusznikom obrażeń ani nie nakłada Uszkodzeń Nerwów

7. [AI · name] 조력자 - 얼룩 제거 세트
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=MiniDecontaminationKit].name
   EN: Little Handy - Mini Decontamination Kit
   PL: Pomocnik - Zestaw do Usuwania Plam

8. [AI · summary] 명흔이 아군에게 더 이상 피해를 입히지 않고 신경 손상을 부여하지 않음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=MiniDecontaminationKit].summary
   EN: Nethersea Brand no longer inflicts Nervous Impairment or deals damage to allies
   PL: Piętno Morza Otchłani nie zadaje już sojusznikom obrażeń ani nie nakłada Uszkodzeń Nerwów

9. [AI · desc] - 명흔 위의 수감자가 턴 종료 시 최대 체력의 5%만큼 고정 피해를 입고 신경 손상 3 얻음\n- 명흔 위의 시테러가 수감자에게 가하는 신경 손상이 크게 증가\n- 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n· 1단계 : 시테러 진영\n· 2단계 : 제일 앞에 있는 수감자 2명까지 적용\n· 3단계 : 제일 앞에 있는 수감자 5명까지 적용\n· 4단계 : 모든 수감자에게 적용
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrandUnit].desc
   EN: - Sinners on top of Nethersea Brand: at Turn End, take fixed damage equal to 5% HP and gain 3 Nervous Impairment\n- Greatly increases the Nervous Impairment Stack Sea Terrors on top of Nethersea Brand inflict against Sinners\n- Nethersea Brand's influence expands toward Sinner territory with each passing turn\n· Stage 1 : Sea Terror territory\n· Stage 2 : Affects 2 frontmost Sinners\n· Stage 3 : Affects 5 frontmost Sinners\n· Stage 4 : Affects all Sinners
   PL: - Grzesznicy na Piętnie Morza Otchłani na koniec tury otrzymują obrażenia stałe równe 5% HP i zyskują 3 Uszkodzenia Nerwów\n- Sea Terrory na Piętnie Morza Otchłani znacznie zwiększają nakładane na Grzeszników Uszkodzenia Nerwów\n- Z każdą turą wpływy Piętna Morza Otchłani rozszerzają się na Grzeszników\n· 1. stopień: terytorium Sea Terrorów\n· 2. stopień: 2 Grzeszników z przodu\n· 3. stopień: 5 Grzeszników z przodu\n· 4. stopień: wszyscy Grzesznicy

10. [AI · name] 명흔
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrandUnit].name ; dataList[id=NetherseaBrand].name
   EN: Nethersea Brand
   PL: Piętno Morza Otchłani

11. [AI · summary] 명흔 위의 아군이 고정 피해와 신경 손상 얻음.\n명흔 위의 적이 아군에게 가하는 신경 손상 크게 증가
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrandUnit].summary
   EN: Allies on top of Nethersea Brand takes fixed damage and gain Nervous Impairment.\nGreatly increase the amount of Nervous Impairment inflicted against allies by enemies on top of Nethersea Brand
   PL: Sojusznicy na Piętnie Morza Otchłani otrzymują obrażenia stałe i zyskują Uszkodzenia Nerwów.\nWrogowie na Piętnie Morza Otchłani znacznie zwiększają nakładane na sojuszników Uszkodzenia Nerwów

12. [AI · desc] 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n- 1단계 : 시테러 진영\n- 2단계 : 전방 수감자 2명\n- 3단계 : 전방 수감자 5명\n- 4단계 : 모든 수감자
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrand].desc
   EN: Nethersea Brand expands toward the Sinners with each passing turn.\n- Stage 1 : Sea Terror territory\n- Stage 2 : 2 frontmost Sinners\n- Stage 3 : 5 frontmost Sinners\n- Stage 4 : All Sinners
   PL: Z każdą turą wpływy Piętna Morza Otchłani rozszerzają się na Grzeszników.\n- 1. stopień: terytorium Sea Terrorów\n- 2. stopień: 2 Grzeszników z przodu\n- 3. stopień: 5 Grzeszników z przodu\n- 4. stopień: wszyscy Grzesznicy

13. [AI · summary] 턴이 지날 때마다 명흔 확산
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrand].summary
   EN: The Nethersea Brand expands with each turn
   PL: Piętno Morza Otchłani rozszerza się z każdą turą

14. [AI · name] 시테러 동화
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=SeaTerrorCell].name
   EN: Sea Terror Assimilation
   PL: Asymilacja Sea Terror

15. [AI · name] 조력자 - 야외 생존 유닛
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=WildernessSurvivalModule].name
   EN: Little Handy - Wilderness Survival Module
   PL: Pomocnik - Jednostka Przetrwania w Terenie

16. [AI · desc] - 최댓값 : 100\n- 스킬 슬롯에 ‘발도 자세’가 장착된 상태에서 자신의 스킬 코인 적중 시, 10 얻음 (스킬당 1회)\n- 특정 스킬에서 소모됨
   źródło: BattleKeywords-schema.json :: dataList[id=SharpSensibility].desc
   EN: - Max Stack: 100\n- On Hit using Skill Coins while "Battō Shisei" is equipped on Skill Slot, gain 10 Stacks (once per Skill)\n- Consumed by certain Skills
   PL: - Maks. stosów: 100\n- Przy trafieniu Monetami Umiejętności, gdy „Postawa Dobycia” jest wyposażona w slot, zyskuje 10 stosów (1 raz na Umiejętność)\n- Zużywana przez określone Umiejętności

17. [AI · desc] - 나생접::고치의 스킬 ‘나생 - 회귀’와 합을 진행한 스킬의 공격 유형, 속성 유형에 해당하는 내성 +0.25
   źródło: BattleKeywords_Refraction6.json :: dataList[id=HeatedWingScalesExplain].desc
   EN: - +0.25 to Resistances against Attack Types and Affinities of Skills that Clashed against "Entangled Life - Regression" Skill of "Butterfly of Entangled Lives::The Pupa"
   PL: - +0.25 do Odporności na Typy Ataku i Atrybuty Umiejętności, które prowadziły Starcie z Umiejętnością 'Splątany Żywot - Regres' Motyla Splątanych Żywotów::Kokonu

18. [AI · desc] - 나생접::고치의 ‘나생 - 회귀’와 합을 진행한 스킬의 공격 유형, 속성 유형에 해당하는 내성 +0.25
   źródło: BattleKeywords_Refraction6.json :: dataList[id=HeatedWingScales].desc
   EN: - +0.25 to Resistances against Attack Types and Affinities of Skills that Clashed against "Entangled Life - Regression" Skill of "Butterfly of Entangled Lives::The Pupa"
   PL: - +0.25 do Odporności na Typy Ataku i Atrybuty Umiejętności, które prowadziły Starcie z 'Splątany Żywot - Regres' Motyla Splątanych Żywotów::Kokonu

19. [AI · desc] - 나생접::고치의 스킬 ‘나생 - 도래’와 합을 진행한 스킬의 공격 유형, 속성 유형에 해당하는 내성 +0.25
   źródło: BattleKeywords_Refraction6.json :: dataList[id=RustedWingScalesExplain].desc ; dataList[id=RustedWingScales].desc
   EN: - +0.25 to Resistances against Attack Types and Affinities of Skills that Clashed against "Entangled Life - Advent" Skill of "Butterfly of Entangled Lives::The Pupa"
   PL: - +0.25 do Odporności na Typy Ataku i Atrybuty Umiejętności, które prowadziły Starcie z Umiejętnością 'Splątany Żywot - Nadejście' Motyla Splątanych Żywotów::Kokonu

20. [AI · desc] - 나생접::고치의 스킬 ‘나생 - 현현’과 합을 진행한 스킬의 공격 유형, 속성 유형에 해당하는 내성 +0.25
   źródło: BattleKeywords_Refraction6.json :: dataList[id=TransparentWingScalesExplain].desc
   EN: - +0.25 to Resistances against Attack Types and Affinities of Skills that Clashed against "Entangled Life - Manifestation" Skill of "Butterfly of Entangled Lives::The Pupa"
   PL: - +0.25 do Odporności na Typy Ataku i Atrybuty Umiejętności, które prowadziły Starcie z Umiejętnością 'Splątany Żywot - Manifestacja' Motyla Splątanych Żywotów::Kokonu

21. [AI · desc] - 나생접::고치의 ‘나생 - 현현’과 합을 진행한 스킬의 공격 유형, 속성 유형에 해당하는 내성 +0.25
   źródło: BattleKeywords_Refraction6.json :: dataList[id=TransparentWingScales].desc
   EN: - +0.25 to Resistances against Attack Types and Affinities of Skills that Clashed against "Entangled Life - Manifestation" Skill of "Butterfly of Entangled Lives::The Pupa"
   PL: - +0.25 do Odporności na Typy Ataku i Atrybuty Umiejętności, które prowadziły Starcie z 'Splątany Żywot - Manifestacja' Motyla Splątanych Żywotów::Kokonu
