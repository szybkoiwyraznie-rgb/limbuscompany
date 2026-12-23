# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Tagi warunków umiejętności (SkillTag)
- Te etykiety (np. `[On Use]`, `[Heads Hit]`) gra wstawia automatycznie w miejsce tagów `[WhenUse]`, `[OnSucceedAttackHead]` w opisach umiejętności.

1. [Tag umiejętności [SynergyActivationConditions] — nazwa] [발동 조건]
   źródło: SkillTag.json :: dataList[id=SynergyActivationConditions].name
   kontekst: w opisach umiejętności zapisywany jako `[SynergyActivationConditions]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Activation Conditions]
   PL: [Warunki aktywacji]
2. [Tag umiejętności [SynergyActivationEffect] — nazwa] [발동 효과]
   źródło: SkillTag.json :: dataList[id=SynergyActivationEffect].name
   kontekst: w opisach umiejętności zapisywany jako `[SynergyActivationEffect]` — gra podstawia tu ten napis
   limit: do 40 znaków
   EN: [Activation Effects]
   PL: [Efekty aktywacji]

## Pojęcia bazowe i cechy jednostek: SynergyKeyword
- plik gry: `SynergyKeyword.json`

3. [Pojęcia bazowe i cechy jednostek [FOURTH_MATCH_FLAME] — nazwa] 4번째 성냥불
   źródło: SynergyKeyword.json :: dataList[id=FOURTH_MATCH_FLAME].name
   limit: do 40 znaków
   EN: 4th Match Flame
   PL: Płomień Czwartej Zapałki

## Słowa kluczowe bitwy — BattleKeywords-schema
- plik gry: `BattleKeywords-schema.json` (opisy wyświetlane w dymkach pomocy podczas walki)

4. [Słowo kluczowe [BlackCloudBladeEnemy] — nazwa] 흑운도
   źródło: BattleKeywords-schema.json :: dataList[id=BlackCloudBladeEnemy].name
   kontekst: identyfikator tagu w tekstach: `[BlackCloudBladeEnemy]`
   limit: do 40 znaków
   EN: Dark Cloud Blade
   PL: Kokuuntō
5. [Słowo kluczowe [BlackCloudBladeEnemy] — opis] - 최댓값 : 1\n- 참격 위력 1 증가\n- 참격 스킬로 공격 적중시 출혈 1 부여
   źródło: BattleKeywords-schema.json :: dataList[id=BlackCloudBladeEnemy].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Slash Power +1\n- On Hit using Slash Skills, inflict 1 Bleed
   PL: - Maks. wartość: 1\n- Siła Cięcia +1\n- Po trafieniu umiejętnością Cięcia nakłada 1 Krwawienie
6. [Słowo kluczowe [EngageToBattleEnemy] — nazwa] 임전
   źródło: BattleKeywords-schema.json :: dataList[id=EngageToBattleEnemy].name
   kontekst: identyfikator tagu w tekstach: `[EngageToBattleEnemy]`
   limit: do 40 znaków
   EN: Battle Ready
   PL: Gotów do Boju
7. [Słowo kluczowe [EngageToBattleEnemy] — opis] - 최댓값 : 1\n- 자신의 스킬, 코인 효과로 출혈 위력, 횟수를 부여할 때 부여하는 값 +1\n- 이번 전투 동안 참격 위력 증가 1, 참격 피해량 증가 3 얻음
   źródło: BattleKeywords-schema.json :: dataList[id=EngageToBattleEnemy].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Bleed Potency and Count inflicted using this unit's Skill or Coin effects: +1\n- Gain 1 Slash Power Up and 3 Slash DMG Up for the duration of this Encounter
   PL: - Maks. wartość: 1\n- Moc i licznik Krwawienia nakładane efektami własnych umiejętności i monet +1\n- Na czas tej walki zyskuje Wzrost Mocy Cięcia 1 i Wzrost Obrażeń od Cięcia 3
8. [Słowo kluczowe [SharpSensibility] — nazwa] 칼질의 재미
   źródło: BattleKeywords-schema.json :: dataList[id=SharpSensibility].name
   kontekst: identyfikator tagu w tekstach: `[SharpSensibility]`
   limit: do 40 znaków
   EN: Delightful Swordbutchery
   PL: Radość siekania
9. [Słowo kluczowe [SharpSensibility] — opis] - 최댓값 : 100\n- 스킬 슬롯에 ‘발도 자세’가 장착된 상태에서 자신의 스킬 코인 적중 시, 10 얻음 (스킬당 1회)\n- 특정 스킬에서 소모됨
   źródło: BattleKeywords-schema.json :: dataList[id=SharpSensibility].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 100\n- On Hit using Skill Coins while "Battō Shisei" is equipped on Skill Slot, gain 10 Stacks (once per Skill)\n- Consumed by certain Skills
   PL: - Maks. wartość: 100\n- Po trafieniu monetą umiejętności, gdy w slocie umiejętności jest ‘Postawa dobycia’, zyskuje 10 (1 raz na umiejętność)\n- Zużywane przez określone umiejętności
10. [Słowo kluczowe [SharpSensibility] — tekst klimatyczny] ‘검에 집중하고 검을 뽑고 누군가가 쓰러지고. 이렇게 삶과 죽음이 교차하는 검 놀이가 제일 재밌단 말이지.’
   źródło: BattleKeywords-schema.json :: dataList[id=SharpSensibility].flavor
   limit: do 330 znaków
   EN: 'The mind settles on the hilt grasped within my palms, then the blade leaps outta its sheath. Blink, and somebody's already hittin' the floor. Swords go <i>clang</i>, and crossroads of life and death flash before our eyes... There ain't no better game than that.'
   PL: ‘Skupiasz się na ostrzu, dobywasz je i ktoś pada. Zabawa mieczem, w której życie mija się ze śmiercią, nie ma sobie równych.’
11. [Słowo kluczowe [InkwashShadow_LowMorale] — nazwa] 안하무인
   źródło: BattleKeywords-schema.json :: dataList[id=InkwashShadow_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[InkwashShadow_LowMorale]`
   limit: do 40 znaków
   EN: Overbearing Hubris
   PL: Zadufanie
12. [Słowo kluczowe [InkwashShadow_LowMorale] — opis] - 사기 저하\n- 턴 시작 시 피해량 증가 1, 취약 1을 얻음
   źródło: BattleKeywords-schema.json :: dataList[id=InkwashShadow_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Damage Up and 1 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Obrażeń 1 i Podatność 1
13. [Słowo kluczowe [InkwashShadow_Panic] — nazwa] 안하무인
   źródło: BattleKeywords-schema.json :: dataList[id=InkwashShadow_Panic].name
   kontekst: identyfikator tagu w tekstach: `[InkwashShadow_Panic]`
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
14. [Słowo kluczowe [InkwashShadow_Panic] — opis] - 패닉\n- 턴 시작 시 피해량 증가 2, 취약 2를 얻음
   źródło: BattleKeywords-schema.json :: dataList[id=InkwashShadow_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Damage Up and 2 Fragile
   PL: - Panika\n- Na początku tury zyskuje Wzrost Obrażeń 2 i Podatność 2
15. [Słowo kluczowe [ElectricPolePower] — nazwa] 고압 방전
   źródło: BattleKeywords-schema.json :: dataList[id=ElectricPolePower].name
   kontekst: identyfikator tagu w tekstach: `[ElectricPolePower]`
   limit: do 40 znaków
   EN: High-voltage Discharge
   PL: Wyładowanie wysokiego napięcia
16. [Słowo kluczowe [ElectricPolePower] — opis] - 최댓값 : 10\n- 진동 폭발 피격 시 5 감소 (스킬당 1회)\n- 나태 속성 스킬 피격 시 1 감소 (스킬당 1회)\n- 나태 속성이 아닌 스킬에 받는 피해량 -100%\n- 흐트러짐 상태가 되지 않음
   źródło: BattleKeywords-schema.json :: dataList[id=ElectricPolePower].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- When hit by Tremor Burst, lose 5 Stacks (once per Skill)\n- When hit by Sloth Skills, lose 1 Stack (once per Skill)\n- Take -100% damage from non-Sloth Skills\n- Cannot become Staggered
   PL: - Maks. wartość: 10\n- Po przyjęciu ciosu Wybuchem Drżenia -5 (1 raz na umiejętność)\n- Po przyjęciu ciosu umiejętnością Lenistwa -1 (1 raz na umiejętność)\n- Obrażenia otrzymywane od umiejętności innych niż Lenistwo -100%\n- Nie ulega przełamaniu
17. [Słowo kluczowe [SweeperSchema] — nazwa] 청소 시간
   źródło: BattleKeywords-schema.json :: dataList[id=SweeperSchema].name
   kontekst: identyfikator tagu w tekstach: `[SweeperSchema]`
   limit: do 40 znaków
   EN: Time to <i>Sweep</i>
   PL: Czas sprzątania
18. [Słowo kluczowe [SweeperSchema] — opis] {0}턴 후 청소 종료
   źródło: BattleKeywords-schema.json :: dataList[id=SweeperSchema].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: The Sweeping ends after {0} turn(s)
   PL: Sprzątanie kończy się za: {0} tur

## Słowa kluczowe bitwy — BattleKeywords
- plik gry: `BattleKeywords.json` (opisy wyświetlane w dymkach pomocy podczas walki)

19. [Słowo kluczowe [PersonalityVibration] — nazwa] 진동 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityVibration].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityVibration]`
   limit: do 40 znaków
   EN: Tremor ID
   PL: Tożsamość Drżenia
20. [Słowo kluczowe [PersonalityBreath] — nazwa] 호흡 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityBreath].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityBreath]`
   limit: do 40 znaków
   EN: Poise ID
   PL: Tożsamość Oddechu
21. [Słowo kluczowe [PersonalityCharge] — nazwa] 충전 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityCharge].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityCharge]`
   limit: do 40 znaków
   EN: Charge ID
   PL: Tożsamość Ładunku
22. [Słowo kluczowe [PersonalityCombustion] — nazwa] 화상 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityCombustion].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityCombustion]`
   limit: do 40 znaków
   EN: Burn ID
   PL: Tożsamość Oparzenia
23. [Słowo kluczowe [PersonalityLaceration] — nazwa] 출혈 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityLaceration].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityLaceration]`
   limit: do 40 znaków
   EN: Bleed ID
   PL: Tożsamość Krwawienia
24. [Słowo kluczowe [PersonalityBurst] — nazwa] 파열 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalityBurst].name
   kontekst: identyfikator tagu w tekstach: `[PersonalityBurst]`
   limit: do 40 znaków
   EN: Rupture ID
   PL: Tożsamość Rozerwania
25. [Słowo kluczowe [PersonalitySinking] — nazwa] 침잠 인격
   źródło: BattleKeywords.json :: dataList[id=PersonalitySinking].name
   kontekst: identyfikator tagu w tekstach: `[PersonalitySinking]`
   limit: do 40 znaków
   EN: Sinking ID
   PL: Tożsamość Zatonięcia
26. [Słowo kluczowe [RougeFamilySinclair] — opis] 자신을 제외한 르루주 소속 아군이 조건 만족 시 다음 효과 발동\n- 해당 캐릭터가 사망한 상태여도 효과 유지\n\n오트쿠튀르::르루주 부티크 이스마엘\n- 해당 캐릭터가 새단장 상태이면, 자신의 최대 체력 10% 증가. 기본 공격 적중 시 자신의 최대 체력의 5%만큼 체력 회복 (소수점 올림, 턴당 5회)\n\n오트쿠튀르::르루주 바느질의 왕 히스클리프\n- '라 드망드(la demande)'스킬 코인 적중 시 맥동 횟수를 1 얻고, 자신의 최대 체력의 5%만큼 회복\n\n오트쿠튀르::르루주 B2F 타래둥지 그레고르\n- 맥동 횟수 최대치 +5\n‘라 보라시테’, ‘라 카스트라시옹’ 스킬 사용 전 맥동 횟수 5 얻음
   źródło: BattleKeywords.json :: dataList[id=RougeFamilySinclair].desc
   limit: do 870 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When conditions are met by other "Le Rouge" allies, activate corresponding effects for Haute Couture::The Crimson God of Le Rouge Sinclair\n- Effects remain active even if the corresponding ally is defeated\n\nHaute Couture::Boutique du Rouge Ishmael\n- If Ishmael is in "Full Makeover" state, Sinclair's max HP +10%; Sinclair heals 5% max HP On Base Attack Hit (rounded up, 5 times per turn)\n\nHaute Couture::Le Rouge King of Needleworks Heathcliff\n- On Hit using the "La Demande" Skill's Coins, gain +1 Pulsation Count and heal 5% HP\n\nHaute Couture::Le Rouge B2F Skein Nest Gregor\n- Pulsation Count max cap +5\nGain +5 Pulsation Count before using the "La Voracité" and "La Castration" Skills
   PL: Gdy inny sojusznik Le Rouge spełni warunek, aktywują się efekty:\n- Efekt trwa nawet po śmierci tej postaci\n\nHaute Couture::Boutique du Rouge Ishmael\n- Jeśli ma stan Nowa Odsłona, własne maks. HP +10%. Po trafieniu podstawowym atakiem odzyskuje HP równe 5% maks. HP (z zaokrągleniem w górę, 5 razy na turę)\n\nHaute Couture::Król Szycia Le Rouge Heathcliff\n- Po trafieniu monetą umiejętności ‘La Demande’ zyskuje 1 licznik Pulsowania i odzyskuje HP równe 5% maks. HP\n\nHaute Couture::Gniazdo Kłębków Le Rouge, poziom -2, Gregor\n- Maks. licznik Pulsowania +5\nPrzed użyciem umiejętności ‘La Voracité’ i ‘La Castration’ zyskuje 5 licznika Pulsowania
27. [Słowo kluczowe [BurningMatch] — nazwa] 4번째 성냥불
   źródło: BattleKeywords.json :: dataList[id=BurningMatch].name
   kontekst: identyfikator tagu w tekstach: `[BurningMatch]`
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
28. [Słowo kluczowe [BurningMatch] — opis] - 위력/횟수 최대값 : 100/4\n- 화상 위력, 횟수, 특수 화상을 부여하는 스킬로 피격 후 피격받은 스킬의 공격 종료 시, 위력 5 증가 (스킬당 1회)\n- 턴 종료 시, 횟수 1 증가\n- 횟수가 4이면, (위력 x 횟수 + 44)만큼 분노 피해를 받고 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=BurningMatch].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Potency/Count cap: 100/4\n- When hit by Skills that inflict Burn Potency, Count, or Unique Burn: At Attack End of the said Skills, gain 5 Potency (once per Skill)\n- Turn End: Gain +1 Count\n- At 4 Count, take (Potency x Count + 44) Wrath damage; then, this effect expires
   PL: - Maks. moc/licznik: 100/4\n- Po zakończeniu ataku umiejętności nakładającej moc Oparzenia, licznik Oparzenia lub specjalne Oparzenie, którą przyjęto, moc +5 (1 raz na umiejętność)\n- Na koniec tury licznik +1\n- Przy liczniku 4 otrzymuje (moc x licznik + 44) obrażeń od Gniewu i ten efekt wygasa
29. [Słowo kluczowe [BurningMatch] — tekst klimatyczny] ‘세 번째 성냥불이 꺼지고, 네 번째 성냥불에 불이 붙었을 때....’
   źródło: BattleKeywords.json :: dataList[id=BurningMatch].flavor
   limit: do 120 znaków
   EN: "When the light of the third match goes out, and the fourth bursts into flame..."
   PL: ‘Kiedy gaśnie trzecia zapałka i zapala się czwarta....’
30. [Słowo kluczowe [BulletJoesu] — nazwa] 탄환 - 죄수
   źródło: BattleKeywords.json :: dataList[id=BulletJoesu].name
   kontekst: identyfikator tagu w tekstach: `[BulletJoesu]`
   limit: do 40 znaków
   EN: Ammo - Prisoner
   PL: Amunicja - Więzień
31. [Słowo kluczowe [BulletJoesu] — opis] - 특수 탄환\n- 최댓값: 6\n- 소모하여 적중 시 소모한 수치만큼 메인 타겟에게 무두질된 죄수 부여\n- 이 탄환은 인력 충원을 제외한 외부 효과로 얻거나, 값이 증가할 수 없음\n- 수치가 0이 되어도 이 효과는 소멸하지 않음
   źródło: BattleKeywords.json :: dataList[id=BulletJoesu].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Max Capacity: 6\n- On Hit, if Ammo - Prisoner was spent, inflict (Ammo - Prisoner spent) Tanned Prisoner Stacks on the main target\n- This Ammo's count cannot be gained or raised due to external effects other than "Replenish Personnel"\n- Does not expire at 0 Stacks
   PL: - Specjalna Amunicja\n- Maks. wartość: 6\n- Gdy trafi po zużyciu, nakłada na główny cel Wygarbowanego Więźnia w liczbie równej zużytej wartości\n- Tej amunicji nie można zyskać ani zwiększyć efektami zewnętrznymi poza Uzupełnieniem Kadr\n- Ten efekt nie wygasa, gdy wartość spadnie do 0
32. [Słowo kluczowe [MoodooJoesu] — nazwa] 무두질된 죄수
   źródło: BattleKeywords.json :: dataList[id=MoodooJoesu].name
   kontekst: identyfikator tagu w tekstach: `[MoodooJoesu]`
   limit: do 40 znaków
   EN: Tanned Prisoner
   PL: Wygarbowany Więzień
33. [Słowo kluczowe [MoodooJoesu] — opis] - 최댓값: 6\n- 공격 레벨 -(수치/3) (소수점 올림)\n- 방어 레벨 -(수치/2) (소수점 올림)\n- 턴 종료 시 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=MoodooJoesu].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 6\n- Offense Level -(Stack / 3) (rounded up)\n- Defense Level -(Stack / 2) (rounded up)\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 6\n- Poziom ataku -(wartość/3) (z zaokrągleniem w górę)\n- Poziom obrony -(wartość/2) (z zaokrągleniem w górę)\n- Na koniec tury wartość -1
34. [Słowo kluczowe [RuleDontA] — nazwa] 규칙: 르누아르 지정 금지
   źródło: BattleKeywords.json :: dataList[id=RuleDontA].name
   kontekst: identyfikator tagu w tekstach: `[RuleDontA]`
   limit: do 50 znaków
   EN: Rule: Targeting Le Noir Prohibited
   PL: Zasada: zakaz wskazywania Le Noir
35. [Słowo kluczowe [RuleDontA] — opis] - <color=#ff0000>전투 시작 시</color> 자신의 스킬 슬롯에서 가장 왼쪽의 <color=#ff0000>공격 스킬로 지정한 적이 르누아르 소속</color>이면, 아래 효과 발동 (메인 타겟 기준, 조력자 포함)\n· 태너리 규칙 위반 1 얻음\n· 이 효과 소멸\n- 턴 종료 시 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RuleDontA].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - <color=#ff0000>Combat Start:</color> If the main target of this unit's leftmost <color=#ff0000>Attack Skill on its Skill Slots is a "Le Noir" enemy,</color> activate the following (including Assist Units):\n  · Gain 1 Tannery Rule Violation\n  · This effect expires\n- Turn End: This effect expires
   PL: - <color=#ff0000>Na początku walki</color>, jeśli <color=#ff0000>wróg wskazany pierwszą od lewej umiejętnością ataku</color> w slotach tej jednostki należy do Le Noir, aktywują się efekty (liczy się główny cel; też jednostki wsparcia)\n· Zyskuje Złamanie Zasad Garbarni 1\n· Ten efekt wygasa\n- Na koniec tury ten efekt wygasa
36. [Słowo kluczowe [RuleDontB] — nazwa] 규칙: 공격 스킬 지정 금지
   źródło: BattleKeywords.json :: dataList[id=RuleDontB].name
   kontekst: identyfikator tagu w tekstach: `[RuleDontB]`
   limit: do 60 znaków
   EN: Rule: Targeting Attack Skills Prohibited
   PL: Zasada: zakaz wskazywania ataków
37. [Słowo kluczowe [RuleDontB] — opis] - <color=#ff0000>전투 시작 시</color> 자신의 스킬 슬롯에서 가장 왼쪽의 <color=#ff0000>공격 스킬로 지정한 적의 스킬이 공격 스킬</color>이면, 아래 효과 발동 (메인 타겟 기준, 조력자 포함)\n· 태너리 규칙 위반 1 얻음\n· 이 효과 소멸\n- 턴 종료 시 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RuleDontB].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - <color=#ff0000>Combat Start:</color> If the main target of this unit's leftmost <color=#ff0000>Attack Skill on its Skill Slots is an enemy Attack Skill,</color> activate the following (including Assist Units):\n  · Gain 1 Tannery Rule Violation\n  · This effect expires\n- Turn End: This effect expires
   PL: - <color=#ff0000>Na początku walki</color>, jeśli <color=#ff0000>pierwsza od lewej umiejętność ataku w slotach wskazuje wroga, którego umiejętność jest atakiem</color>, aktywują się efekty (liczy się główny cel; też jednostki wsparcia)\n· Zyskuje Złamanie Zasad Garbarni 1\n· Ten efekt wygasa\n- Na koniec tury ten efekt wygasa
38. [Słowo kluczowe [RuleDontC] — nazwa] 규칙: 수비 스킬 지정 금지
   źródło: BattleKeywords.json :: dataList[id=RuleDontC].name
   kontekst: identyfikator tagu w tekstach: `[RuleDontC]`
   limit: do 60 znaków
   EN: Rule: Targeting Defense Skills Prohibited
   PL: Zasada: zakaz wskazywania obrony
39. [Słowo kluczowe [RuleDontC] — opis] - <color=#ff0000>전투 시작 시</color> 자신의 스킬 슬롯에서 가장 왼쪽의 <color=#ff0000>공격 스킬로 지정한 적의 스킬이 수비 스킬</color>이면, 아래 효과 발동 (메인 타겟 기준, 조력자 포함)\n· 태너리 규칙 위반 1 얻음\n· 이 효과 소멸\n- 턴 종료 시 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RuleDontC].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - <color=#ff0000>Combat Start:</color> If the main target of this unit's leftmost <color=#ff0000>Attack Skill on its Skill Slots is an enemy Defense Skill,</color> activate the following (including Assist Units):\n  · Gain 1 Tannery Rule Violation\n  · This effect expires\n- Turn End: This effect expires
   PL: - <color=#ff0000>Na początku walki</color>, jeśli <color=#ff0000>pierwsza od lewej umiejętność ataku w slotach wskazuje wroga, którego umiejętność jest obronna</color>, aktywują się efekty (liczy się główny cel; też jednostki wsparcia)\n· Zyskuje Złamanie Zasad Garbarni 1\n· Ten efekt wygasa\n- Na koniec tury ten efekt wygasa
40. [Słowo kluczowe [RuleViolation] — nazwa] 태너리 규칙 위반
   źródło: BattleKeywords.json :: dataList[id=RuleViolation].name
   kontekst: identyfikator tagu w tekstach: `[RuleViolation]`
   limit: do 40 znaków
   EN: Tannery Rule Violation
   PL: Złamanie Zasad Garbarni
41. [Słowo kluczowe [RuleViolation] — opis] - 최댓값: 3\n- 오트쿠튀르::르누아르 B3F 건조장 이상에게 기본 공격 스킬로 받는 피해량 +(수치 x 5)%\n- 오트쿠튀르::르누아르 B3F 건조장 이상의 ‘퍼니싱 버니싱 피니싱’ 스킬로 받는 피해량 +(수치 x 20)%\n- 자신이 사망했으면, 다음 턴 시작 시 본체 최대 체력이 가장 높은 아군(부위)에게 이 효과를 부여함 (수치 유지, 대상 지정이 불가능한 아군은 부여 대상에서 제외, 다음 웨이브로 넘어가지 않음)\n- 턴 시작 시 적 오트쿠튀르::르누아르 B3F 건조장 이상이 없으면, 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=RuleViolation].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Take +(Stack x 5)% damage from Haute Couture::Le Noir B3F Drying Room Yi Sang's Base Attack Skills\n- Take +(Stack x 20)% damage from Haute Couture::Le Noir B3F Drying Room Yi Sang's "Punishing Burnishing Finishing" Skill\n- If this unit is defeated, at the next Turn Start, inflict this effect on the ally (Part) that has the highest Core HP (Stack carries over; excluding untargetable allies; does not carry over to the next wave)\n- Turn Start: If there is no enemy Haute Couture::Le Noir B3F Drying Room Yi Sang, expires
   PL: - Maks. wartość: 3\n- Obrażenia otrzymywane od podstawowych umiejętności ataku Yi Sanga (Haute Couture:: Suszarnia Le Noir, poziom -3) +(wartość x 5)%\n- Obrażenia otrzymywane od jego umiejętności ‘Punishing Burnishing Finishing’ +(wartość x 20)%\n- Jeśli ta jednostka zginęła, na początku następnej tury nakłada ten efekt na sojusznika (część) z najwyższym maks. HP korpusu (wartość zostaje zachowana, sojusznicy, których nie można wskazać, są pomijani; nie przechodzi do następnej fali)\n- Jeśli na początku tury nie ma wrogiego Yi Sanga (Haute Couture:: Suszarnia Le Noir, poziom -3), ten efekt wygasa
42. [Słowo kluczowe [RuleSanction] — nazwa] 규칙위반에의하는벌칙
   źródło: BattleKeywords.json :: dataList[id=RuleSanction].name
   kontekst: identyfikator tagu w tekstach: `[RuleSanction]`
   limit: do 40 znaków
   EN: <size=120%>V</size>IOLENCE<size=120%>F</size>OR<size=120%>R</size>ULES<size=120%>V</size>IOLATED
   PL: KaraZaZłamanieZasad
43. [Słowo kluczowe [RuleSanction] — opis] - 최댓값: 5
   źródło: BattleKeywords.json :: dataList[id=RuleSanction].desc
   limit: do 120 znaków
   EN: - Max Stack: 5
   PL: - Maks. wartość: 5
44. [Słowo kluczowe [MoreJoesu] — nazwa] 인력 충원
   źródło: BattleKeywords.json :: dataList[id=MoreJoesu].name
   kontekst: identyfikator tagu w tekstach: `[MoreJoesu]`
   limit: do 40 znaków
   EN: Replenish Personnel
   PL: Uzupełnienie Kadr
45. [Słowo kluczowe [MoreJoesu] — opis] - 탄환 - 죄수에 적용되는 효과\n- 탄환 - 죄수가 최대치가 될 때까지 필요한 만큼 자신의 보존 횟수를 소모하고, 소모한 보존 횟수 2당 탄환 - 죄수 1 얻음\n- 자신의 보존 횟수가 2 미만이면, 이 효과 발동하지 않음
   źródło: BattleKeywords.json :: dataList[id=MoreJoesu].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Effect applied to Ammo - Prisoner\n- Consume Preservation Count until this unit has max Ammo - Prisoner Stacks (Gain 1 Ammo - Prisoner for every 2 Preservation Count consumed)\n- If this unit has fewer than 2 Preservation Count, does not activate
   PL: - Efekt dotyczący Amunicji - Więźnia\n- Zużywa licznik Zachowania, aż Amunicja - Więzień osiągnie maksimum; za każde 2 zużyte punkty licznika zyskuje 1 Amunicję - Więźnia\n- Nie działa, jeśli licznik Zachowania wynosi mniej niż 2
46. [Słowo kluczowe [RougeGregRed] — nazwa] 욕망의 붉은 실
   źródło: BattleKeywords.json :: dataList[id=RougeGregRed].name
   kontekst: identyfikator tagu w tekstach: `[RougeGregRed]`
   limit: do 40 znaków
   EN: Ruby Thread of Desire
   PL: Szkarłatna Nić Pożądania
47. [Słowo kluczowe [RougeGregRed] — opis] - 자신의 맥동 횟수 최대치를 초과하여 맥동 횟수를 얻었으면, 초과값만큼 이어진 실을 보유한 아군에게 충전 횟수를 부여 (턴당 최대 10)
   źródło: BattleKeywords.json :: dataList[id=RougeGregRed].desc
   limit: do 210 znaków
   EN: - If this unit gained Pulsation Count past its max cap, apply Charge Count equal to surplus Pulsation Count to allies that have Thread Tether (max 10 per turn)
   PL: - Licznik Pulsowania zyskany ponad własne maksimum przechodzi na sojusznika z Połączoną Nicią jako licznik Ładunku, w liczbie równej nadwyżce (maks. 10 na turę)
48. [Słowo kluczowe [RougeGregYellow] — nazwa] 원망의 황금 실
   źródło: BattleKeywords.json :: dataList[id=RougeGregYellow].name
   kontekst: identyfikator tagu w tekstach: `[RougeGregYellow]`
   limit: do 40 znaków
   EN: Golden Thread of Yearning
   PL: Złota Nić Urazy
49. [Słowo kluczowe [RougeGregYellow] — opis] - 이어진 실을 보유한 아군의 스킬 피해량 +(색욕 공명 수 x 5)% (최대 20%)
   źródło: BattleKeywords.json :: dataList[id=RougeGregYellow].desc
   limit: do 120 znaków
   EN: - Allies that have Thread Tether deal +(Lust Reson. x 5)% damage using Skills (max 20%)
   PL: - Obrażenia umiejętności sojusznika z Połączoną Nicią +(rezonans Żądzy x 5)% (maks. 20%)
50. [Słowo kluczowe [RougeGregBlue] — nazwa] 안락의 푸른 실
   źródło: BattleKeywords.json :: dataList[id=RougeGregBlue].name
   kontekst: identyfikator tagu w tekstach: `[RougeGregBlue]`
   limit: do 40 znaków
   EN: Sapphire Thread of Comfort
   PL: Błękitna Nić Ukojenia
51. [Słowo kluczowe [RougeGregBlue] — opis] - 자신의 체력을 회복할 때, 회복량만큼 이어진 실을 보유한 아군의 체력 회복 (최대 체력 초과값 포함)
   źródło: BattleKeywords.json :: dataList[id=RougeGregBlue].desc
   limit: do 160 znaków
   EN: - When healing HP on self, heal HP on the ally that has Thread Tether by an equal amount (including surplus healing amount)
   PL: - Gdy odzyskuje HP, sojusznik z Połączoną Nicią odzyskuje tyle samo HP (wliczając nadwyżkę ponad maks. HP)
52. [Słowo kluczowe [RougeGregWarmUp] — nazwa] 붉은 결속
   źródło: BattleKeywords.json :: dataList[id=RougeGregWarmUp].name
   kontekst: identyfikator tagu w tekstach: `[RougeGregWarmUp]`
   limit: do 40 znaków
   EN: Bound in Crimson
   PL: Szkarłatna Więź
53. [Słowo kluczowe [RougeGregWarmUp] — opis] - 최댓값 : 2\n- 수치당 자신의 스킬 피해량 +5% (E.G.O 스킬 포함)
   źródło: BattleKeywords.json :: dataList[id=RougeGregWarmUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Skills deal +5% damage for every Stack (including E.G.O Skills)
   PL: - Maks. wartość: 2\n- Za każdy punkt wartości obrażenia własnych umiejętności +5% (także umiejętności E.G.O)
54. [Słowo kluczowe [RougeGregLink] — nazwa] 이어진 실
   źródło: BattleKeywords.json :: dataList[id=RougeGregLink].name
   kontekst: identyfikator tagu w tekstach: `[RougeGregLink]`
   limit: do 40 znaków
   EN: Thread Tether
   PL: Połączona Nić
55. [Słowo kluczowe [RougeGregLink] — opis] - 부여한 캐릭터가 퇴각 또는 사망하거나, 다른 대상에게 이 효과를 부여하면 소멸.
   źródło: BattleKeywords.json :: dataList[id=RougeGregLink].desc
   limit: do 160 znaków
   EN: - Expires when the character that applied this effect retreats, is defeated, or applies this effect on another target
   PL: - Wygasa, gdy postać, która go nałożyła, wycofa się lub zginie albo nałoży ten efekt na inny cel.
56. [Słowo kluczowe [RougeGregAutoHeal] — nazwa] 스티치
   źródło: BattleKeywords.json :: dataList[id=RougeGregAutoHeal].name
   kontekst: identyfikator tagu w tekstach: `[RougeGregAutoHeal]`
   limit: do 40 znaków
   EN: Stitched
   PL: Ścieg
57. [Słowo kluczowe [RougeGregAutoHeal] — opis] - 최댓값 : 3\n- 자신의 체력이 감소하면 최대 체력의 6% 회복하고 이 효과 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=RougeGregAutoHeal].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Upon losing HP, heal 6% HP and lose 1 Stack
   PL: - Maks. wartość: 3\n- Gdy traci HP, odzyskuje 6% maks. HP, a wartość tego efektu -1
58. [Słowo kluczowe [GoldBuffet] — nazwa] 황금 수의
   źródło: BattleKeywords.json :: dataList[id=GoldBuffet].name
   kontekst: identyfikator tagu w tekstach: `[GoldBuffet]`
   limit: do 40 znaków
   EN: Golden Shroud
   PL: Złoty Całun
59. [Słowo kluczowe [GoldBuffet] — opis] - 최댓값 : 1\n- 방어 레벨 +3\n- 이번 전투에서 처음으로 흐트러지면, 턴 종료시 흐트러짐을 해제 (강제 흐트러짐 제외. 전투당 1회)
   źródło: BattleKeywords.json :: dataList[id=GoldBuffet].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Defense Level +3\n- Turn End: If this unit was Staggered for the first time in this Encounter, recover from Stagger (excluding forced Stagger; once per Encounter)
   PL: - Maks. wartość: 1\n- Poziom obrony +3\n- Jeśli w tej walce zostanie przełamana po raz pierwszy, na koniec tury wychodzi z przełamania (z wyjątkiem wymuszonego przełamania; 1 raz na walkę)

## Słowa kluczowe bitwy — BattleKeywords_Mirror3
- plik gry: `BattleKeywords_Mirror3.json` (opisy wyświetlane w dymkach pomocy podczas walki)

60. [Słowo kluczowe [MDcFbBh] — nazwa] 체력 증진
   źródło: BattleKeywords_Mirror3.json :: dataList[id=MDcFbBh].name
   kontekst: identyfikator tagu w tekstach: `[MDcFbBh]`
   limit: do 40 znaków
   EN: Max HP+
   PL: Krzepa

## Słowa kluczowe bitwy — BattleKeywords_Synergy
- plik gry: `BattleKeywords_Synergy.json` (opisy wyświetlane w dymkach pomocy podczas walki)

61. [Słowo kluczowe [SynergyActivationConditions_ForthMatchFlame] — nazwa] 시너지 발동 조건
   źródło: BattleKeywords_Synergy.json :: dataList[id=SynergyActivationConditions_ForthMatchFlame].name
   kontekst: identyfikator tagu w tekstach: `[SynergyActivationConditions_ForthMatchFlame]`
   limit: do 40 znaków
   EN: Synergy Activation Condition
   PL: Warunek aktywacji synergii
62. [Słowo kluczowe [SynergyActivationConditions_ForthMatchFlame] — opis] - [4번째 성냥불] 이상 : 환상 해석 5단계\n- [4번째 성냥불] 료슈 : 환상 해석 5단계\n- [4번째 성냥불] 로쟈 : 환상 해석 5단계
   źródło: BattleKeywords_Synergy.json :: dataList[id=SynergyActivationConditions_ForthMatchFlame].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - [4th Match Flame] Yi Sang: Threadspin Tier 5\n- [4th Match Flame] Ryōshū: Threadspin Tier 5\n- [4th Match Flame] Rodion: Threadspin Tier 5
   PL: - [Płomień Czwartej Zapałki] Yi Sang: 5. etap interpretacji\n- [Płomień Czwartej Zapałki] Ryōshū: 5. etap interpretacji\n- [Płomień Czwartej Zapałki] Rodion: 5. etap interpretacji

## Statusy i efekty bojowe — BuffAbilities
- plik gry: `BuffAbilities.json`

63. [Status [RougeFamily11217] — opis] 오트쿠튀르::르루주 B2F 타래둥지 그레고르\n- 맥동 횟수 최대치 +5\n‘라 보라시테’, ‘라 카스트라시옹’ 스킬 사용 전 맥동 횟수 5 얻음
   źródło: BuffAbilities.json :: dataList[id=RougeFamily11217].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Haute Couture::Le Rouge B2F Skein Nest Gregor\n- Pulsation Count max cap +5\nGain +5 Pulsation Count before using the "La Voracité" and "La Castration" Skills
   PL: Haute Couture::Gniazdo Kłębków Le Rouge, poziom -2, Gregor\n- Maks. licznik Pulsowania +5\nPrzed użyciem umiejętności ‘La Voracité’ i ‘La Castration’ zyskuje 5 licznika Pulsowania

## Statusy i efekty bojowe — Bufs-schema
- plik gry: `Bufs-schema.json`

64. [Status [BlackCloudBladeEnemy] — nazwa] 흑운도
   źródło: Bufs-schema.json :: dataList[id=BlackCloudBladeEnemy].name
   kontekst: identyfikator statusu w tekstach: `[BlackCloudBladeEnemy]`
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Status [BlackCloudBladeEnemy] — opis] - 최댓값 : 1\n- 참격 위력 1 증가\n- 참격 스킬로 공격 적중시 출혈 1 부여
   źródło: Bufs-schema.json :: dataList[id=BlackCloudBladeEnemy].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Status [EngageToBattleEnemy] — nazwa] 임전
   źródło: Bufs-schema.json :: dataList[id=EngageToBattleEnemy].name
   kontekst: identyfikator statusu w tekstach: `[EngageToBattleEnemy]`
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
67. [Status [EngageToBattleEnemy] — opis] - 최댓값 : 1\n- 자신의 스킬, 코인 효과로 출혈 위력, 횟수를 부여할 때 부여하는 값 +1\n- 이번 전투 동안 참격 위력 증가 1, 참격 피해량 증가 3 얻음
   źródło: Bufs-schema.json :: dataList[id=EngageToBattleEnemy].desc
   (powtórzenie elementu 7 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Status [SharpSensibility] — nazwa] 칼질의 재미
   źródło: Bufs-schema.json :: dataList[id=SharpSensibility].name
   kontekst: identyfikator statusu w tekstach: `[SharpSensibility]`
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
69. [Status [SharpSensibility] — opis] - 최댓값 : 100\n- 스킬 슬롯에 ‘발도 자세’가 장착된 상태에서 자신의 스킬 코인 적중 시, 10 얻음 (스킬당 1회)\n- 특정 스킬에서 소모됨
   źródło: Bufs-schema.json :: dataList[id=SharpSensibility].desc
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
70. [Status [SharpSensibility] — tekst klimatyczny] ‘검에 집중하고 검을 뽑고 누군가가 쓰러지고. 이렇게 삶과 죽음이 교차하는 검 놀이가 제일 재밌단 말이지.’
   źródło: Bufs-schema.json :: dataList[id=SharpSensibility].flavor
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
71. [Status [InkwashShadow_LowMorale] — nazwa] 안하무인
   źródło: Bufs-schema.json :: dataList[id=InkwashShadow_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[InkwashShadow_LowMorale]`
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [Status [InkwashShadow_LowMorale] — opis] - 사기 저하\n- 턴 시작 시 피해량 증가 1, 취약 1을 얻음
   źródło: Bufs-schema.json :: dataList[id=InkwashShadow_LowMorale].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [Status [InkwashShadow_Panic] — nazwa] 안하무인
   źródło: Bufs-schema.json :: dataList[id=InkwashShadow_Panic].name
   kontekst: identyfikator statusu w tekstach: `[InkwashShadow_Panic]`
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
74. [Status [InkwashShadow_Panic] — opis] - 패닉\n- 턴 시작 시 피해량 증가 2, 취약 2를 얻음
   źródło: Bufs-schema.json :: dataList[id=InkwashShadow_Panic].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [Status [ElectricPolePower] — nazwa] 고압 방전
   źródło: Bufs-schema.json :: dataList[id=ElectricPolePower].name
   kontekst: identyfikator statusu w tekstach: `[ElectricPolePower]`
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Status [ElectricPolePower] — opis] - 최댓값 : 10\n- 진동 폭발 피격 시 5 감소 (스킬당 1회)\n- 나태 속성 스킬 피격 시 1 감소 (스킬당 1회)\n- 나태 속성이 아닌 스킬에 받는 피해량 -100%\n- 흐트러짐 상태가 되지 않음
   źródło: Bufs-schema.json :: dataList[id=ElectricPolePower].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Status [SweeperSchema] — nazwa] 청소 시간
   źródło: Bufs-schema.json :: dataList[id=SweeperSchema].name
   kontekst: identyfikator statusu w tekstach: `[SweeperSchema]`
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Status [SweeperSchema] — opis] {0}턴 후 청소 종료
   źródło: Bufs-schema.json :: dataList[id=SweeperSchema].desc
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs
- plik gry: `Bufs.json`

79. [Status [PersonalityVibration] — nazwa] 진동 인격
   źródło: Bufs.json :: dataList[id=PersonalityVibration].name
   kontekst: identyfikator statusu w tekstach: `[PersonalityVibration]`
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [Status [PersonalityBreath] — nazwa] 호흡 인격
   źródło: Bufs.json :: dataList[id=PersonalityBreath].name
   kontekst: identyfikator statusu w tekstach: `[PersonalityBreath]`
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
81. [Status [PersonalityCharge] — nazwa] 충전 인격
   źródło: Bufs.json :: dataList[id=PersonalityCharge].name
   kontekst: identyfikator statusu w tekstach: `[PersonalityCharge]`
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
82. [Status [NoirScissorShield] — opis] - 최댓값 : 1\n- 공격 레벨 +3, 방어 레벨 +3\n- 충전 인격이면, 스킬 사용시 정신력 5 회복 (턴당 1회)\n- 기본 스킬 적중시, 해당 코인 최종 피해량의 5%만큼 참격 피해\n- 턴 종료시 소멸
   źródło: Bufs.json :: dataList[id=NoirScissorShield].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Offense Level +3, Defense Level +3\n- On Skill Use, heal 5 SP if this unit is a Charge ID (once per turn)\n- On Base Skill Hit, deal Slash damage equal to 5% of each Coin's final damage\n- Expires at Turn End
   PL: - Maks. wartość : 1\n- Poziom ataku +3, poziom obrony +3\n- Tożsamość Ładunku: przy użyciu umiejętności odzyskuje 5 pkt Poczytalności (1 raz na turę)\n- Po trafieniu podstawową umiejętnością zadaje obrażenia od Cięcia równe 5% końcowych obrażeń danej monety\n- Znika na koniec tury
83. [Status [PersonalityCombustion] — nazwa] 화상 인격
   źródło: Bufs.json :: dataList[id=PersonalityCombustion].name
   kontekst: identyfikator statusu w tekstach: `[PersonalityCombustion]`
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
84. [Status [PersonalityLaceration] — nazwa] 출혈 인격
   źródło: Bufs.json :: dataList[id=PersonalityLaceration].name
   kontekst: identyfikator statusu w tekstach: `[PersonalityLaceration]`
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
85. [Status [PersonalityBurst] — nazwa] 파열 인격
   źródło: Bufs.json :: dataList[id=PersonalityBurst].name
   kontekst: identyfikator statusu w tekstach: `[PersonalityBurst]`
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
86. [Status [PersonalitySinking] — nazwa] 침잠 인격
   źródło: Bufs.json :: dataList[id=PersonalitySinking].name
   kontekst: identyfikator statusu w tekstach: `[PersonalitySinking]`
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
87. [Status [BurningMatch] — nazwa] 4번째 성냥불
   źródło: Bufs.json :: dataList[id=BurningMatch].name
   kontekst: identyfikator statusu w tekstach: `[BurningMatch]`
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
88. [Status [BurningMatch] — opis] - 위력/횟수 최대값 : 100/4\n- 화상 위력, 횟수, 특수 화상을 부여하는 스킬로 피격 후 피격받은 스킬의 공격 종료 시, 위력 5 증가 (스킬당 1회)\n- 턴 종료 시, 횟수 1 증가\n- 횟수가 4이면, (위력 x 횟수 + 44)만큼 분노 피해를 받고 이 효과 소멸
   źródło: Bufs.json :: dataList[id=BurningMatch].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
89. [Status [BurningMatch] — tekst klimatyczny] ‘세 번째 성냥불이 꺼지고, 네 번째 성냥불에 불이 붙었을 때....’
   źródło: Bufs.json :: dataList[id=BurningMatch].flavor
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
90. [Status [BulletJoesu] — nazwa] 탄환 - 죄수
   źródło: Bufs.json :: dataList[id=BulletJoesu].name
   kontekst: identyfikator statusu w tekstach: `[BulletJoesu]`
   (powtórzenie elementu 30 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
91. [Status [BulletJoesu] — opis] - 특수 탄환\n- 최댓값: 6\n- 소모하여 적중 시 소모한 수치만큼 메인 타겟에게 무두질된 죄수 부여\n- 이 탄환은 인력 충원을 제외한 외부 효과로 얻거나, 값이 증가할 수 없음\n- 수치가 0이 되어도 이 효과는 소멸하지 않음
   źródło: Bufs.json :: dataList[id=BulletJoesu].desc
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Status [MoodooJoesu] — nazwa] 무두질된 죄수
   źródło: Bufs.json :: dataList[id=MoodooJoesu].name
   kontekst: identyfikator statusu w tekstach: `[MoodooJoesu]`
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
93. [Status [MoodooJoesu] — opis] - 최댓값: 6\n- 공격 레벨 -(수치/3) (소수점 올림)\n- 방어 레벨 -(수치/2) (소수점 올림)\n- 턴 종료 시 수치 1 감소
   źródło: Bufs.json :: dataList[id=MoodooJoesu].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
94. [Status [RuleDontA] — nazwa] 규칙: 르누아르 지정 금지
   źródło: Bufs.json :: dataList[id=RuleDontA].name
   kontekst: identyfikator statusu w tekstach: `[RuleDontA]`
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [Status [RuleDontA] — opis] - <color=#ff0000>전투 시작 시</color> 자신의 스킬 슬롯에서 가장 왼쪽의 <color=#ff0000>공격 스킬로 지정한 적이 르누아르 소속</color>이면, 아래 효과 발동 (메인 타겟 기준, 조력자 포함)\n· 태너리 규칙 위반 1 얻음\n· 이 효과 소멸\n- 턴 종료 시 이 효과 소멸
   źródło: Bufs.json :: dataList[id=RuleDontA].desc
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
96. [Status [RuleDontB] — nazwa] 규칙: 공격 스킬 지정 금지
   źródło: Bufs.json :: dataList[id=RuleDontB].name
   kontekst: identyfikator statusu w tekstach: `[RuleDontB]`
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Status [RuleDontB] — opis] - <color=#ff0000>전투 시작 시</color> 자신의 스킬 슬롯에서 가장 왼쪽의 <color=#ff0000>공격 스킬로 지정한 적의 스킬이 공격 스킬</color>이면, 아래 효과 발동 (메인 타겟 기준, 조력자 포함)\n· 태너리 규칙 위반 1 얻음\n· 이 효과 소멸\n- 턴 종료 시 이 효과 소멸
   źródło: Bufs.json :: dataList[id=RuleDontB].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [Status [RuleDontC] — nazwa] 규칙: 수비 스킬 지정 금지
   źródło: Bufs.json :: dataList[id=RuleDontC].name
   kontekst: identyfikator statusu w tekstach: `[RuleDontC]`
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
99. [Status [RuleDontC] — opis] - <color=#ff0000>전투 시작 시</color> 자신의 스킬 슬롯에서 가장 왼쪽의 <color=#ff0000>공격 스킬로 지정한 적의 스킬이 수비 스킬</color>이면, 아래 효과 발동 (메인 타겟 기준, 조력자 포함)\n· 태너리 규칙 위반 1 얻음\n· 이 효과 소멸\n- 턴 종료 시 이 효과 소멸
   źródło: Bufs.json :: dataList[id=RuleDontC].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [Status [RuleViolation] — nazwa] 태너리 규칙 위반
   źródło: Bufs.json :: dataList[id=RuleViolation].name
   kontekst: identyfikator statusu w tekstach: `[RuleViolation]`
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [Status [RuleViolation] — opis] - 최댓값: 3\n- 오트쿠튀르::르누아르 B3F 건조장 이상에게 기본 공격 스킬로 받는 피해량 +(수치 x 5)%\n- 오트쿠튀르::르누아르 B3F 건조장 이상의 ‘퍼니싱 버니싱 피니싱’ 스킬로 받는 피해량 +(수치 x 20)%\n- 자신이 사망했으면, 다음 턴 시작 시 본체 최대 체력이 가장 높은 아군(부위)에게 이 효과를 부여함 (수치 유지, 대상 지정이 불가능한 아군은 부여 대상에서 제외, 다음 웨이브로 넘어가지 않음)\n- 턴 시작 시 적 오트쿠튀르::르누아르 B3F 건조장 이상이 없으면, 이 효과 소멸
   źródło: Bufs.json :: dataList[id=RuleViolation].desc
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Status [RuleSanction] — nazwa] 규칙위반에의하는벌칙
   źródło: Bufs.json :: dataList[id=RuleSanction].name
   kontekst: identyfikator statusu w tekstach: `[RuleSanction]`
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
103. [Status [RuleSanction] — opis] - 최댓값: 5
   źródło: Bufs.json :: dataList[id=RuleSanction].desc
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
104. [Status [MoreJoesu] — nazwa] 인력 충원
   źródło: Bufs.json :: dataList[id=MoreJoesu].name
   kontekst: identyfikator statusu w tekstach: `[MoreJoesu]`
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Status [MoreJoesu] — opis] - 탄환 - 죄수에 적용되는 효과\n- 탄환 - 죄수가 최대치가 될 때까지 필요한 만큼 자신의 보존 횟수를 소모하고, 소모한 보존 횟수 2당 탄환 - 죄수 1 얻음\n- 자신의 보존 횟수가 2 미만이면, 이 효과 발동하지 않음
   źródło: Bufs.json :: dataList[id=MoreJoesu].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Effect applied to Ammo - Prisoner\n- Consume Preservation Count until this unit has max Ammo - Prisoner Stacks. (Gain 1 Ammo - Prisoner for every 2 Preservation Count consumed)\n- If this unit has fewer than 2 Preservation Count, does not activate
   PL: - Efekt dotyczący Amunicji - Więźnia\n- Zużywa licznik Zachowania, aż Amunicja - Więzień osiągnie maksimum; za każde 2 zużyte punkty licznika zyskuje 1 Amunicję - Więźnia\n- Nie działa, jeśli licznik Zachowania wynosi mniej niż 2
106. [Status [RougeGregRed] — nazwa] 욕망의 붉은 실
   źródło: Bufs.json :: dataList[id=RougeGregRed].name
   kontekst: identyfikator statusu w tekstach: `[RougeGregRed]`
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
107. [Status [RougeGregRed] — opis] - 자신의 맥동 횟수 최대치를 초과하여 맥동 횟수를 얻었으면, 초과값만큼 이어진 실을 보유한 아군에게 충전 횟수를 부여 (턴당 최대 10)
   źródło: Bufs.json :: dataList[id=RougeGregRed].desc
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
108. [Status [RougeGregYellow] — nazwa] 원망의 황금 실
   źródło: Bufs.json :: dataList[id=RougeGregYellow].name
   kontekst: identyfikator statusu w tekstach: `[RougeGregYellow]`
   (powtórzenie elementu 48 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
109. [Status [RougeGregYellow] — opis] - 이어진 실을 보유한 아군의 스킬 피해량 +(색욕 공명 수 x 5)% (최대 20%)
   źródło: Bufs.json :: dataList[id=RougeGregYellow].desc
   (powtórzenie elementu 49 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [Status [RougeGregBlue] — nazwa] 안락의 푸른 실
   źródło: Bufs.json :: dataList[id=RougeGregBlue].name
   kontekst: identyfikator statusu w tekstach: `[RougeGregBlue]`
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Status [RougeGregBlue] — opis] - 자신의 체력을 회복할 때, 회복량만큼 이어진 실을 보유한 아군의 체력 회복 (최대 체력 초과값 포함)
   źródło: Bufs.json :: dataList[id=RougeGregBlue].desc
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [Status [RougeGregWarmUp] — nazwa] 붉은 결속
   źródło: Bufs.json :: dataList[id=RougeGregWarmUp].name
   kontekst: identyfikator statusu w tekstach: `[RougeGregWarmUp]`
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
113. [Status [RougeGregWarmUp] — opis] - 최댓값 : 2\n- 수치당 자신의 스킬 피해량 +5% (E.G.O 스킬 포함)
   źródło: Bufs.json :: dataList[id=RougeGregWarmUp].desc
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [Status [RougeGregLink] — nazwa] 이어진 실
   źródło: Bufs.json :: dataList[id=RougeGregLink].name
   kontekst: identyfikator statusu w tekstach: `[RougeGregLink]`
   (powtórzenie elementu 54 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
115. [Status [RougeGregLink] — opis] - 부여한 캐릭터가 퇴각 또는 사망하거나, 다른 대상에게 이 효과를 부여하면 소멸.
   źródło: Bufs.json :: dataList[id=RougeGregLink].desc
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
116. [Status [RougeGregAutoHeal] — nazwa] 스티치
   źródło: Bufs.json :: dataList[id=RougeGregAutoHeal].name
   kontekst: identyfikator statusu w tekstach: `[RougeGregAutoHeal]`
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Status [RougeGregAutoHeal] — opis] - 최댓값 : 3\n- 자신의 체력이 감소하면 최대 체력의 6% 회복하고 이 효과 수치 1 감소
   źródło: Bufs.json :: dataList[id=RougeGregAutoHeal].desc
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Status [GoldBuffet] — nazwa] 황금 수의
   źródło: Bufs.json :: dataList[id=GoldBuffet].name
   kontekst: identyfikator statusu w tekstach: `[GoldBuffet]`
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [Status [GoldBuffet] — opis] - 최댓값 : 1\n- 방어 레벨 +3\n- 이번 전투에서 처음으로 흐트러지면, 턴 종료시 흐트러짐을 해제 (강제 흐트러짐 제외. 전투당 1회)
   źródło: Bufs.json :: dataList[id=GoldBuffet].desc
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs_Mirror3
- plik gry: `Bufs_Mirror3.json`

120. [Status [MDcFbBh] — nazwa] 체력 증진
   źródło: Bufs_Mirror3.json :: dataList[id=MDcFbBh].name
   kontekst: identyfikator statusu w tekstach: `[MDcFbBh]`
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs_Synergy
- plik gry: `Bufs_Synergy.json`

121. [Status [SynergyActivationConditions_ForthMatchFlame] — nazwa] 시너지 발동 조건
   źródło: Bufs_Synergy.json :: dataList[id=SynergyActivationConditions_ForthMatchFlame].name
   kontekst: identyfikator statusu w tekstach: `[SynergyActivationConditions_ForthMatchFlame]`
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Status [SynergyActivationConditions_ForthMatchFlame] — opis] - [4번째 성냥불] 이상 : 환상 해석 5단계\n- [4번째 성냥불] 료슈 : 환상 해석 5단계\n- [4번째 성냥불] 로쟈 : 환상 해석 5단계
   źródło: Bufs_Synergy.json :: dataList[id=SynergyActivationConditions_ForthMatchFlame].desc
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Poczytalność i Panika: PanicInfo-schema
- plik gry: `PanicInfo-schema.json`

123. [Poczytalność i Panika [1126] — nazwa Paniki] 안하무인
   źródło: PanicInfo-schema.json :: dataList[id=1126].panicName
   (powtórzenie elementu 11 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
124. [Poczytalność i Panika [1126] — efekt niskiego morale] 턴 시작 시 [AttackDmgUp] 1, [Vulnerable] 1을 얻음
   źródło: PanicInfo-schema.json :: dataList[id=1126].lowMoraleDescription
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp], [Vulnerable]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up; [Vulnerable] = 취약 / Fragile
   EN: Turn Start: Gain 1 [AttackDmgUp] and 1 [Vulnerable]
   PL: Na początku tury zyskuje: [AttackDmgUp] 1, [Vulnerable] 1
125. [Poczytalność i Panika [1126] — efekt Paniki] 턴 시작 시 [AttackDmgUp] 2, [Vulnerable] 2를 얻음
   źródło: PanicInfo-schema.json :: dataList[id=1126].panicDescription
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: [AttackDmgUp], [Vulnerable]
   znaczenie tagów: [AttackDmgUp] = 피해량 증가 / Damage Up; [Vulnerable] = 취약 / Fragile
   EN: Turn Start: Gain 2 [AttackDmgUp] and 2 [Vulnerable]
   PL: Na początku tury zyskuje: [AttackDmgUp] 2, [Vulnerable] 2
