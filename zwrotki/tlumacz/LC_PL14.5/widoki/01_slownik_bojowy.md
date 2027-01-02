# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Pojęcia bazowe i cechy jednostek: SynergyKeyword
- plik gry: `SynergyKeyword.json`

1. [Pojęcia bazowe i cechy jednostek [OVERTIME_REINDEER] — nazwa] 성탄절 선물과 크리스마스 트리와 우는 아이
   źródło: SynergyKeyword.json :: dataList[id=OVERTIME_REINDEER].name
   limit: do 70 znaków
   EN: Holiday Gifts, Christmas Trees, and a Bawling Child
   PL: Świąteczne prezenty, choinka i płaczące dziecko

## Słowa kluczowe bitwy — BattleKeywords
- plik gry: `BattleKeywords.json` (opisy wyświetlane w dymkach pomocy podczas walki)

2. [Słowo kluczowe [WideAreaRampage] — opis] - 이 스킬의 코인을 굴릴 때, 공격 대상 중에 하나를 무작위로 선택해 공격\n· 첫 코인은 반드시 메인 공격 대상을 공격함\n· 모든 적중시 효과, 해당 코인의 피해는 위 효과에서 선택된 공격 대상에게만 적용됨
   źródło: BattleKeywords.json :: dataList[id=WideAreaRampage].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When this Skill flips Coins, each Coin flips against a random enemy among its targets\n· The first Coin always targets the main target\n· All 'On Hit' effects and all damage dealt by each Coin are inflicted only against the random target the Coin selected
   PL: - Przy rzucie każdą monetą tej umiejętności losowo wybiera jeden z celów ataku\n· Pierwsza moneta zawsze trafia w główny cel\n· Wszystkie efekty przy trafieniu i obrażenia monety dotyczą tylko wybranego wyżej celu
3. [Słowo kluczowe [SpreadingDyeAlly] — nazwa] 글로스 미디엄
   źródło: BattleKeywords.json :: dataList[id=SpreadingDyeAlly].name
   kontekst: identyfikator tagu w tekstach: `[SpreadingDyeAlly]`
   limit: do 40 znaków
   EN: Gloss Medium
   PL: Medium Nabłyszczające
4. [Słowo kluczowe [SpreadingDyeAlly] — opis] - 최댓값: 5\n- 기본 스킬 사용 시 메인 타겟에게 속박 또는 염색실이 있으면, 해당 스킬이 아래 효과 얻음\n· 피해량 +20%\n· 진동 횟수를 부여할 때, 진동 횟수 부여량 +1\n\n- 턴 종료 시 수치 1 감소하고, 다음 턴에 신속 1 얻음
   źródło: BattleKeywords.json :: dataList[id=SpreadingDyeAlly].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- On Base Skill Use, if the main target has Bind or Dyed Thread, the said Skill gains the following effects:\n · Deal +20% damage\n · When inflicting Tremor Count, inflict +1 more Tremor Count\n\n- Turn End: Lose 1 Stack and gain 1 Haste next turn
   PL: - Maks. wartość: 5\n- Jeśli przy użyciu podstawowej umiejętności główny cel ma Spętanie lub Farbowaną Nić, ta umiejętność zyskuje:\n· Obrażenia +20%\n· Przy nakładaniu licznika Drżenia: licznik +1\n\n- Na koniec tury wartość maleje o 1 i zyskuje na następną turę Przyspieszenie 1
5. [Słowo kluczowe [ThreadDyeAlly] — nazwa] 염색실
   źródło: BattleKeywords.json :: dataList[id=ThreadDyeAlly].name
   kontekst: identyfikator tagu w tekstach: `[ThreadDyeAlly]`
   limit: do 40 znaków
   EN: Dyed Thread
   PL: Farbowana Nić
6. [Słowo kluczowe [ThreadDyeAlly] — opis] - 최댓값: 4\n- 진동 - 보존 효과로 받는 체력 피해량 +(수치 x 3)% (최대 12%)\n- 턴 종료 시 다음 턴에 얻는 신속 1 감소\n- 턴 종료 시 다음 턴에 속박 1 얻고, 이 효과 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=ThreadDyeAlly].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Take +(Stack x 3)% damage to HP from Tremor - Conservation's effects (max 12%)\n- Turn End: Gain 1 fewer Haste next turn\n- Turn End: Lose 1 Stack and gain 1 Bind next turn
   PL: - Maks. wartość: 4\n- Obrażenia HP od efektu Drżenie - Zachowanie +(wartość x 3)% (maks. 12%)\n- Na koniec tury zysk Przyspieszenia na następną turę -1\n- Na koniec tury zyskuje na następną turę Spętanie 1, a ten efekt maleje o 1
7. [Słowo kluczowe [CompressedCylinderIgnition] — nazwa] 땀수조절장치 가속
   źródło: BattleKeywords.json :: dataList[id=CompressedCylinderIgnition].name
   kontekst: identyfikator tagu w tekstach: `[CompressedCylinderIgnition]`
   limit: do 50 znaków
   EN: Stitch Count Regulator Acceleration
   PL: Przyspieszenie Regulatora Gęstości Ściegu
8. [Słowo kluczowe [CompressedCylinderIgnition] — opis] - 최댓값: 20\n- 공격 레벨 +(수치/10) (최대 2, 소수점 버림)\n- 턴당 최대 4까지 얻을 수 있음
   źródło: BattleKeywords.json :: dataList[id=CompressedCylinderIgnition].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Offense Level +(Stack / 10) (max 2, rounded down)\n- Can gain up to 4 Stacks per turn
   PL: - Maks. wartość: 20\n- Poziom ataku +(wartość/10) (maks. 2, z zaokrągleniem w dół)\n- Można zyskać najwyżej 4 na turę
9. [Słowo kluczowe [OvertimePayDonQuixote] — nazwa] 휴일근로수당
   źródło: BattleKeywords.json :: dataList[id=OvertimePayDonQuixote].name
   kontekst: identyfikator tagu w tekstach: `[OvertimePayDonQuixote]`
   limit: do 40 znaków
   EN: Holiday Shift Premium
   PL: Dodatek Świąteczny
10. [Słowo kluczowe [OvertimePayDonQuixote] — opis] - 최댓값: 3\n- 이 효과를 부여한 캐릭터가 아군이면 턴 종료 시\n· 자신의 정신력을 (수치 x 3)만큼 회복 (최대 6)\n· 자신의 체력을 최대 체력의 (수치 x 4)%만큼 회복 (최대 8%)\n\n- 이 효과를 부여한 캐릭터가 적이면 턴 종료 시 수치만큼 각각 자신의 진동 횟수, 화상 횟수 증가 (최대 3)\n\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=OvertimePayDonQuixote].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn End: If the character that applied this effect is an ally:\n  · Heal (Stack x 3) SP (max 6)\n  · Heal (Stack x 4)% HP (max 8%)\n\n- Turn End: If the character that applied this effect is an enemy, gain +(Stack) Tremor Count and Burn Count (max 3)\n\n- Expires at Turn End
   PL: - Maks. wartość: 3\n- Jeśli nakładający ten efekt jest sojusznikiem, na koniec tury:\n· Odzyskuje (wartość x 3) pkt Poczytalności (maks. 6)\n· Odzyskuje HP równe (wartość x 4)% maks. HP (maks. 8%)\n\n- Jeśli nakładający jest wrogiem, na koniec tury licznik Drżenia i Oparzenia na sobie rośnie o wartość efektu (maks. 3)\n\n- Znika na koniec tury
11. [Słowo kluczowe [ChristmasGiftBox] — nazwa] 선물 상자
   źródło: BattleKeywords.json :: dataList[id=ChristmasGiftBox].name
   kontekst: identyfikator tagu w tekstach: `[ChristmasGiftBox]`
   limit: do 40 znaków
   EN: Gift Box
   PL: Pudełko z Prezentem
12. [Słowo kluczowe [ChristmasGiftBox] — opis] - 최댓값: 10\n- 울보가 있는 메인 타겟에게 스킬 3(E.G.O 스킬 포함) 사용 시 아래 효과 발동 (턴당 1회)\n· 합 위력 +(수치) (최대 2)\n· 더하기 코인이면, 정신력 15 회복\n· 빼기 코인이면, 정신력 15 감소 (이 효과로 정신력이 -40 미만이 되지 않음)\n\n- 울보가 있는 대상에게 스킬 3(E.G.O 스킬 포함)으로 적중 후 공격 종료 시 이 효과를 전부 소모하고, 소모한 수치만큼 대상에게 선물 상자 부여
   źródło: BattleKeywords.json :: dataList[id=ChristmasGiftBox].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- When using a Skill 3 (including E.G.O Skills) against the main target that has "Crybaby," activate the following (once per turn):\n  · Clash Power +(Stack) (max 2)\n  · Plus Coin Skills heal 15 SP\n  · Minus Coin Skills lose 15 SP (this effect does not reduce this unit's SP below -40)\n\n- At Attack End after using a Skill 3 (including E.G.O Skills) to hit a target that has "Crybaby," consume all Stacks of this effect and apply (# of Stacks consumed) Gift Box on target
   PL: - Maks. wartość: 10\n- Przy użyciu umiejętności 3 (także E.G.O) na głównym celu z efektem Beksa działa (1 raz na turę):\n· Siła starcia +(wartość) (maks. 2)\n· Przy monetach dodatnich odzyskuje 15 pkt Poczytalności\n· Przy monetach ujemnych Poczytalność -15 (ten efekt nie zbija jej poniżej -40)\n\n- Po ataku, w którym umiejętność 3 (także E.G.O) trafiła cel z efektem Beksa, zużywa cały ten efekt i nakłada na cel Pudełko z Prezentem o zużytej wartości
13. [Słowo kluczowe [ChristmasCryingChild] — nazwa] 울보
   źródło: BattleKeywords.json :: dataList[id=ChristmasCryingChild].name
   kontekst: identyfikator tagu w tekstach: `[ChristmasCryingChild]`
   limit: do 40 znaków
   EN: Crybaby
   PL: Beksa
14. [Słowo kluczowe [ChristmasCryingChild] — opis] - 선물 상자가 있는 적에게 피격 시 자신의 화상 횟수 2 증가 (스킬당 1회, 턴당 2회)\n- 자신이 흐트러짐 상태거나, 정신력이 0 미만이거나, 자신에게 패닉 유형을 변경하는 효과가 있으면, 받는 피해량 +10%\n- 턴 종료 시 자신의 선물 상자 1당, 다음 턴에 무작위 효과 1개를 얻고, 선물 상자 전부 소모\n· 공격 레벨 감소 1\n· 방어 레벨 감소 1\n· 화상 위력 3\n· 출혈 위력 3\n· 진동 위력 3\n· 파열 위력 3\n· 침잠 위력 3\n\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=ChristmasCryingChild].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When hit by an enemy that has Gift Box, gain +2 Burn Count (once per Skill, 2 times per turn)\n- If this unit is Staggered, is at lower than 0 SP, or has a Panic type changing effect, take +10% damage\n- Turn End: Every Gift Box on self gives this unit a random status next turn, chosen from the following; then, consume all Gift Box on self:\n  · 1 Offense Level Down\n  · 1 Defense Level Down\n  · 3 Burn Potency\n  · 3 Bleed Potency\n  · 3 Tremor Potency\n  · 3 Rupture Potency\n  · 3 Sinking Potency\n\n- Expires at Turn End
   PL: - Po przyjęciu ciosu od wroga z efektem Pudełko z Prezentem: licznik Oparzenia na sobie +2 (1 raz na umiejętność, 2 razy na turę)\n- W stanie przełamania, przy Poczytalności poniżej 0 lub z efektem zmieniającym rodzaj paniki: otrzymywane obrażenia +10%\n- Na koniec tury za każde Pudełko z Prezentem na sobie zyskuje w następnej turze 1 losowy efekt i zużywa wszystkie Pudełka:\n· Spadek Poziomu Ataku 1\n· Spadek Poziomu Obrony 1\n· Oparzenie 3 (moc)\n· Krwawienie 3 (moc)\n· Drżenie 3 (moc)\n· Rozerwanie 3 (moc)\n· Zatonięcie 3 (moc)\n\n- Znika na koniec tury

## Słowa kluczowe bitwy — BattleKeywords_Mirror8
- plik gry: `BattleKeywords_Mirror8.json` (opisy wyświetlane w dymkach pomocy podczas walki)

15. [Słowo kluczowe [BuffetSwordMirror] — nazwa] 르 코르 모르슬레(le corps morcelé)
   źródło: BattleKeywords_Mirror8.json :: dataList[id=BuffetSwordMirror].name
   kontekst: identyfikator tagu w tekstach: `[BuffetSwordMirror]`
   limit: do 40 znaków
   EN: Le Corps Morcelé
   PL: Le Corps Morcelé
16. [Słowo kluczowe [BuffetSwordMirror] — opis] - 최댓값: 10\n- 수치 1당, 출혈로 받는 피해 +5%\n- 수치 5당, 관통 취약 1 얻음
   źródło: BattleKeywords_Mirror8.json :: dataList[id=BuffetSwordMirror].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Take +5% damage from Bleed for every Stack\n- Gain 1 Pierce Fragility for every 5 Stacks
   PL: - Maks. wartość: 10\n- Obrażenia od Krwawienia +5% za każdy punkt wartości\n- Za każde 5 pkt wartości zyskuje Podatność na Przebicie 1
17. [Słowo kluczowe [BirdFree] — nazwa] 자유로운 목소리
   źródło: BattleKeywords_Mirror8.json :: dataList[id=BirdFree].name
   kontekst: identyfikator tagu w tekstach: `[BirdFree]`
   limit: do 40 znaków
   EN: Uncaged Voice
   PL: Wolny Głos
18. [Słowo kluczowe [BirdFree] — opis] - 최댓값: 1\n- 수비 스킬 사용 시 (자신의 방어 레벨 x 3)만큼 보호막을 얻고, 다음 턴에 경청에 대한 감사 1 얻음 (턴당 1회)\n- 공격 스킬 사용 종료 시 혹은 효과를 보유한 아군이 사망하면, 다음 턴 시작 시 효과를 보유하고 있던 아군을 제외한 다른 무작위 아군 1명에게 '자유로운 목소리' 부여
   źródło: BattleKeywords_Mirror8.json :: dataList[id=BirdFree].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- On Defense Skill Use, gain (Defense Level x 3) Shield and gain 1 Gratitude for Listening next turn (once per turn)\n- At Attack Skill End, or when the ally that has this effect is defeated, apply "Uncaged Voice" on 1 random other ally at next Turn Start
   PL: - Maks. wartość: 1\n- Przy użyciu umiejętności obronnej zyskuje (poziom obrony x 3) pkt Tarczy i na następną turę Wdzięczność za Wysłuchanie 1 (1 raz na turę)\n- Po ataku umiejętnością ataku lub gdy zginie sojusznik z tym efektem, na początku następnej tury nakłada ‘Wolny Głos’ na 1 innego losowego sojusznika
19. [Słowo kluczowe [ReliefSenseMirror] — nazwa] 경청에 대한 감사
   źródło: BattleKeywords_Mirror8.json :: dataList[id=ReliefSenseMirror].name
   kontekst: identyfikator tagu w tekstach: `[ReliefSenseMirror]`
   limit: do 40 znaków
   EN: Gratitude for Listening
   PL: Wdzięczność za Wysłuchanie
20. [Słowo kluczowe [ReliefSenseMirror] — opis] - 최댓값: 3\n- 턴 종료 시 1 증가\n- 충전 위력 또는 횟수, 특수 충전을 획득하거나 소모하는 스킬 3 또는 강화 반격 스킬에 다음 효과 적용\n· 가하는 피해량 +(수치 x 25)%\n· 마지막 코인 적중 시 수치 1당, 진동 폭발. 진동 횟수 1 감소\n- 해당 스킬이 적중하면, 스킬 종료 시 소멸
   źródło: BattleKeywords_Mirror8.json :: dataList[id=ReliefSenseMirror].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn End: Gain 1 Stack\n- Skill 3 or Empowered Counter Skills that gain or consume Charge Potency, Count, or Unique Charge gain the following effects:\n  · Deal +(Stack x 25)% damage\n  · On Final Coin Hit, trigger Tremor Burst (Stack) times; then, reduce target's Tremor Count by (Stack)\n- When the affected Skill hits, this effect expires at Skill End
   PL: - Maks. wartość: 3\n- Na koniec tury +1\n- Umiejętności 3 i wzmocnione kontry, które zyskują lub zużywają moc albo licznik Ładunku bądź specjalny Ładunek, zyskują:\n· Zadawane obrażenia +(wartość x 25)%\n· Przy trafieniu ostatnią monetą: Wybuch Drżenia tyle razy, ile wynosi wartość, a licznik Drżenia -1\n- Po trafieniu taką umiejętnością efekt znika po niej
21. [Słowo kluczowe [UnresolvedFeelingsMirror] — nazwa] 리뉴얼 패치워크
   źródło: BattleKeywords_Mirror8.json :: dataList[id=UnresolvedFeelingsMirror].name
   kontekst: identyfikator tagu w tekstach: `[UnresolvedFeelingsMirror]`
   limit: do 40 znaków
   EN: Patchwork (Renewal)
   PL: Patchwork w Nowej Odsłonie
22. [Słowo kluczowe [UnresolvedFeelingsMirror] — opis] - 최댓값: 30\n- 수치만큼 방어 레벨 증가\n- 적중 시 혹은 피격 시 수치 1 감소\n- 턴 종료 시 수치 5 감소
   źródło: BattleKeywords_Mirror8.json :: dataList[id=UnresolvedFeelingsMirror].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Gain Defense Level equal to Stack\n- On Hit, or when hit, lose 1 Stack\n- Turn End: Lose 5 Stacks
   PL: - Maks. wartość: 30\n- Poziom obrony rośnie o wartość efektu\n- Po trafieniu lub przyjęciu ciosu wartość -1\n- Na koniec tury wartość -5
23. [Słowo kluczowe [WarinessMirror] — nazwa] 경계심
   źródło: BattleKeywords_Mirror8.json :: dataList[id=WarinessMirror].name
   kontekst: identyfikator tagu w tekstach: `[WarinessMirror]`
   limit: do 40 znaków
   EN: Guarded Caution
   PL: Czujność
24. [Słowo kluczowe [WarinessMirror] — opis] - 최댓값: 10\n- 수치만큼 공격 레벨 감소, 방어 레벨 감소\n- 이 캐릭터가 합 패배 시, 3 감소
   źródło: BattleKeywords_Mirror8.json :: dataList[id=WarinessMirror].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Lose Offense Level and Defense Level equal to Stack\n- If this unit loses a Clash, lose 3 Stacks
   PL: - Maks. wartość: 10\n- Poziom ataku i poziom obrony maleją o wartość efektu\n- Po przegranym starciu wartość -3
25. [Słowo kluczowe [RestrictDeniedExtreme] — nazwa] 규칙 위반 : 원피 손상
   źródło: BattleKeywords_Mirror8.json :: dataList[id=RestrictDeniedExtreme].name
   kontekst: identyfikator tagu w tekstach: `[RestrictDeniedExtreme]`
   limit: do 50 znaków
   EN: Rule Violated: Raw Hide Damaged
   PL: Naruszenie zasad: Uszkodzona skóra
26. [Słowo kluczowe [RestrictDeniedExtreme] — opis] - 최댓값 : 3\n- 수치당 받는 스킬 피해량 +5%
   źródło: BattleKeywords_Mirror8.json :: dataList[id=RestrictDeniedExtreme].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Take +5% Skill damage for every Stack
   PL: - Maks. wartość: 3\n- Obrażenia otrzymywane od umiejętności +5% za każdy punkt wartości

## Słowa kluczowe bitwy — BattleKeywords_Synergy
- plik gry: `BattleKeywords_Synergy.json` (opisy wyświetlane w dymkach pomocy podczas walki)

27. [Słowo kluczowe [SynergyActivationConditions_OvertimeReindeer] — nazwa] 시너지 발동 조건
   źródło: BattleKeywords_Synergy.json :: dataList[id=SynergyActivationConditions_OvertimeReindeer].name
   kontekst: identyfikator tagu w tekstach: `[SynergyActivationConditions_OvertimeReindeer]`
   limit: do 40 znaków
   EN: Synergy Activation Condition
   PL: Warunek aktywacji synergii
28. [Słowo kluczowe [SynergyActivationConditions_OvertimeReindeer] — opis] [특별 편성 : 크리스마스의 노동] 돈키호테 - 환상 해석 4단계\n[홀리데이] 히스클리프 - 환상 해석 4단계\n[크리스마스 악몽] 이스마엘 - 환상 해석 4단계\n[홀리데이] 오티스 - 환상 해석 4단계\n[크리스마스 악몽] 그레고르 - 환상 해석 4단계
   źródło: BattleKeywords_Synergy.json :: dataList[id=SynergyActivationConditions_OvertimeReindeer].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [TV Special: Christmas Shift] Don Quixote - Threadspin Tier 4\n[Holiday] Heathcliff - Threadspin Tier 4\n[Christmas Nightmare] Ishmael - Threadspin Tier 4\n[Holiday] Outis - Threadspin Tier 4\n[Christmas Nightmare] Gregor - Threadspin Tier 4
   PL: [Wydanie specjalne: Praca w Święta] Don Quixote - interpretacja 4. stopnia\n[Holiday] Heathcliff - interpretacja 4. stopnia\n[Świąteczny Koszmar] Ishmael - interpretacja 4. stopnia\n[Holiday] Outis - interpretacja 4. stopnia\n[Świąteczny Koszmar] Gregor - interpretacja 4. stopnia

## Statusy i efekty bojowe — Bufs
- plik gry: `Bufs.json`

29. [Status [WideAreaRampage] — opis] - 이 스킬의 코인을 굴릴 때, 공격 대상 중에 하나를 무작위로 선택해 공격\n· 첫 코인은 반드시 메인 공격 대상을 공격함\n· 모든 적중시 효과, 해당 코인의 피해는 위 효과에서 선택된 공격 대상에게만 적용됨
   źródło: Bufs.json :: dataList[id=WideAreaRampage].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
30. [Status [SpreadingDyeAlly] — nazwa] 글로스 미디엄
   źródło: Bufs.json :: dataList[id=SpreadingDyeAlly].name
   kontekst: identyfikator statusu w tekstach: `[SpreadingDyeAlly]`
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
31. [Status [SpreadingDyeAlly] — opis] - 최댓값: 5\n- 기본 스킬 사용 시 메인 타겟에게 속박 또는 염색실이 있으면, 해당 스킬이 아래 효과 얻음\n· 피해량 +20%\n· 진동 횟수를 부여할 때, 진동 횟수 부여량 +1\n\n- 턴 종료 시 수치 1 감소하고, 다음 턴에 신속 1 얻음
   źródło: Bufs.json :: dataList[id=SpreadingDyeAlly].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
32. [Status [ThreadDyeAlly] — nazwa] 염색실
   źródło: Bufs.json :: dataList[id=ThreadDyeAlly].name
   kontekst: identyfikator statusu w tekstach: `[ThreadDyeAlly]`
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Status [ThreadDyeAlly] — opis] - 최댓값: 4\n- 진동 - 보존 효과로 받는 체력 피해량 +(수치 x 3)% (최대 12%)\n- 턴 종료 시 다음 턴에 얻는 신속 1 감소\n- 턴 종료 시 다음 턴에 속박 1 얻고, 이 효과 수치 1 감소
   źródło: Bufs.json :: dataList[id=ThreadDyeAlly].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Status [CompressedCylinderIgnition] — nazwa] 땀수조절장치 가속
   źródło: Bufs.json :: dataList[id=CompressedCylinderIgnition].name
   kontekst: identyfikator statusu w tekstach: `[CompressedCylinderIgnition]`
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Status [CompressedCylinderIgnition] — opis] - 최댓값: 20\n- 공격 레벨 +(수치/10) (최대 2, 소수점 버림)\n- 턴당 최대 4까지 얻을 수 있음
   źródło: Bufs.json :: dataList[id=CompressedCylinderIgnition].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Status [OvertimePayDonQuixote] — nazwa] 휴일근로수당
   źródło: Bufs.json :: dataList[id=OvertimePayDonQuixote].name
   kontekst: identyfikator statusu w tekstach: `[OvertimePayDonQuixote]`
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Status [OvertimePayDonQuixote] — opis] - 최댓값: 3\n- 이 효과를 부여한 캐릭터가 아군이면 턴 종료 시\n· 자신의 정신력을 (수치 x 3)만큼 회복 (최대 6)\n· 자신의 체력을 최대 체력의 (수치 x 4)%만큼 회복 (최대 8%)\n\n- 이 효과를 부여한 캐릭터가 적이면 턴 종료 시 수치만큼 각각 자신의 진동 횟수, 화상 횟수 증가 (최대 3)\n\n- 턴 종료 시 소멸
   źródło: Bufs.json :: dataList[id=OvertimePayDonQuixote].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Status [ChristmasGiftBox] — nazwa] 선물 상자
   źródło: Bufs.json :: dataList[id=ChristmasGiftBox].name
   kontekst: identyfikator statusu w tekstach: `[ChristmasGiftBox]`
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
39. [Status [ChristmasGiftBox] — opis] - 최댓값: 10\n- 울보가 있는 메인 타겟에게 스킬 3(E.G.O 스킬 포함) 사용 시 아래 효과 발동 (턴당 1회)\n· 합 위력 +(수치) (최대 2)\n· 더하기 코인이면, 정신력 15 회복\n· 빼기 코인이면, 정신력 15 감소 (이 효과로 정신력이 -40 미만이 되지 않음)\n\n- 울보가 있는 대상에게 스킬 3(E.G.O 스킬 포함)으로 적중 후 공격 종료 시 이 효과를 전부 소모하고, 소모한 수치만큼 대상에게 선물 상자 부여
   źródło: Bufs.json :: dataList[id=ChristmasGiftBox].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
40. [Status [ChristmasCryingChild] — nazwa] 울보
   źródło: Bufs.json :: dataList[id=ChristmasCryingChild].name
   kontekst: identyfikator statusu w tekstach: `[ChristmasCryingChild]`
   (powtórzenie elementu 13 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
41. [Status [ChristmasCryingChild] — opis] - 선물 상자가 있는 적에게 피격 시 자신의 화상 횟수 2 증가 (스킬당 1회, 턴당 2회)\n- 자신이 흐트러짐 상태거나, 정신력이 0 미만이거나, 자신에게 패닉 유형을 변경하는 효과가 있으면, 받는 피해량 +10%\n- 턴 종료 시 자신의 선물 상자 1당, 다음 턴에 무작위 효과 1개를 얻고, 선물 상자 전부 소모\n· 공격 레벨 감소 1\n· 방어 레벨 감소 1\n· 화상 위력 3\n· 출혈 위력 3\n· 진동 위력 3\n· 파열 위력 3\n· 침잠 위력 3\n\n- 턴 종료 시 소멸
   źródło: Bufs.json :: dataList[id=ChristmasCryingChild].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs_Mirror8
- plik gry: `Bufs_Mirror8.json`

42. [Status [BuffetSwordMirror] — nazwa] 르 코르 모르슬레(le corps morcelé)
   źródło: Bufs_Mirror8.json :: dataList[id=BuffetSwordMirror].name
   kontekst: identyfikator statusu w tekstach: `[BuffetSwordMirror]`
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [Status [BuffetSwordMirror] — opis] - 최댓값: 10\n- 수치 1당, 출혈로 받는 피해 +5%\n- 수치 5당, 관통 취약 1 얻음
   źródło: Bufs_Mirror8.json :: dataList[id=BuffetSwordMirror].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [Status [BirdFree] — nazwa] 자유로운 목소리
   źródło: Bufs_Mirror8.json :: dataList[id=BirdFree].name
   kontekst: identyfikator statusu w tekstach: `[BirdFree]`
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Status [BirdFree] — opis] - 최댓값: 1\n- 수비 스킬 사용 시 (자신의 방어 레벨 x 3)만큼 보호막을 얻고, 다음 턴에 경청에 대한 감사 1 얻음 (턴당 1회)\n- 공격 스킬 사용 종료 시 혹은 효과를 보유한 아군이 사망하면, 다음 턴 시작 시 효과를 보유하고 있던 아군을 제외한 다른 무작위 아군 1명에게 '자유로운 목소리' 부여
   źródło: Bufs_Mirror8.json :: dataList[id=BirdFree].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Status [ReliefSenseMirror] — nazwa] 경청에 대한 감사
   źródło: Bufs_Mirror8.json :: dataList[id=ReliefSenseMirror].name
   kontekst: identyfikator statusu w tekstach: `[ReliefSenseMirror]`
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Status [ReliefSenseMirror] — opis] - 최댓값: 3\n- 턴 종료 시 1 증가\n- 충전 위력 또는 횟수, 특수 충전을 획득하거나 소모하는 스킬 3 또는 강화 반격 스킬에 다음 효과 적용\n· 가하는 피해량 +(수치 x 25)%\n· 마지막 코인 적중 시 수치 1당, 진동 폭발. 진동 횟수 1 감소\n- 해당 스킬이 적중하면, 스킬 종료 시 소멸
   źródło: Bufs_Mirror8.json :: dataList[id=ReliefSenseMirror].desc
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Status [UnresolvedFeelingsMirror] — nazwa] 리뉴얼 패치워크
   źródło: Bufs_Mirror8.json :: dataList[id=UnresolvedFeelingsMirror].name
   kontekst: identyfikator statusu w tekstach: `[UnresolvedFeelingsMirror]`
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Status [UnresolvedFeelingsMirror] — opis] - 최댓값: 30\n- 수치만큼 방어 레벨 증가\n- 적중 시 혹은 피격 시 수치 1 감소\n- 턴 종료 시 수치 5 감소
   źródło: Bufs_Mirror8.json :: dataList[id=UnresolvedFeelingsMirror].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Status [WarinessMirror] — nazwa] 경계심
   źródło: Bufs_Mirror8.json :: dataList[id=WarinessMirror].name
   kontekst: identyfikator statusu w tekstach: `[WarinessMirror]`
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [Status [WarinessMirror] — opis] - 최댓값: 10\n- 수치만큼 공격 레벨 감소, 방어 레벨 감소\n- 이 캐릭터가 합 패배 시, 3 감소
   źródło: Bufs_Mirror8.json :: dataList[id=WarinessMirror].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Status [RestrictDeniedExtreme] — nazwa] 규칙 위반 : 원피 손상
   źródło: Bufs_Mirror8.json :: dataList[id=RestrictDeniedExtreme].name
   kontekst: identyfikator statusu w tekstach: `[RestrictDeniedExtreme]`
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Status [RestrictDeniedExtreme] — opis] - 최댓값 : 3\n- 수치당 받는 스킬 피해량 +5%
   źródło: Bufs_Mirror8.json :: dataList[id=RestrictDeniedExtreme].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs_Synergy
- plik gry: `Bufs_Synergy.json`

54. [Status [SynergyActivationConditions_OvertimeReindeer] — nazwa] 시너지 발동 조건
   źródło: Bufs_Synergy.json :: dataList[id=SynergyActivationConditions_OvertimeReindeer].name
   kontekst: identyfikator statusu w tekstach: `[SynergyActivationConditions_OvertimeReindeer]`
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [Status [SynergyActivationConditions_OvertimeReindeer] — opis] [특별 편성 : 크리스마스의 노동] 돈키호테 - 환상 해석 4단계\n[홀리데이] 히스클리프 - 환상 해석 4단계\n[크리스마스 악몽] 이스마엘 - 환상 해석 4단계\n[홀리데이] 오티스 - 환상 해석 4단계\n[크리스마스 악몽] 그레고르 - 환상 해석 4단계
   źródło: Bufs_Synergy.json :: dataList[id=SynergyActivationConditions_OvertimeReindeer].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
