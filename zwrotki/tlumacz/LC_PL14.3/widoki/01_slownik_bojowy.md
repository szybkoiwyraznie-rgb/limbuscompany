# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Tagi warunków umiejętności (SkillTag)
- Te etykiety (np. `[On Use]`, `[Heads Hit]`) gra wstawia automatycznie w miejsce tagów `[WhenUse]`, `[OnSucceedAttackHead]` w opisach umiejętności.

1. [Tag umiejętności [AlwaysUseEGOPassive2081131] — nazwa] [가주 후보 이스마엘 전용 상시 효과]
   źródło: SkillTag.json :: dataList[id=AlwaysUseEGOPassive2081131].name
   kontekst: w opisach umiejętności zapisywany jako `[AlwaysUseEGOPassive2081131]` — gra podstawia tu ten napis
   limit: do 90 znaków
   EN: [Always Active - Family Hierarch Candidate Ishmael Exclusive Effect]
   PL: [Stały efekt Ishmael - kandydatki na głowę rodu]

## Pojęcia bazowe i cechy jednostek: SynergyKeyword
- plik gry: `SynergyKeyword.json`

2. [Pojęcia bazowe i cechy jednostek [TEARS_OF_THE_TARNISHED_BLOOD] — nazwa] 오혈읍루
   źródło: SynergyKeyword.json :: dataList[id=TEARS_OF_THE_TARNISHED_BLOOD].name
   limit: do 40 znaków
   EN: Tears of the Tarnished Blood
   PL: Łzy Skażonej Krwi

## Pojęcia bazowe i cechy jednostek: UnitKeyword-a1c9p3
- plik gry: `UnitKeyword-a1c9p3.json`

3. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BIG_BROTHER_PAST] — tekst] <color=#7d7d7d><s>큰 형님</s></color>
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_BIG_BROTHER_PAST].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Great Brother</s></color>
   PL: <color=#7d7d7d><s>Wielki Brat</s></color>
4. [Pojęcia bazowe i cechy jednostek [UnitKeyword_UNDERBOSS_FIRED] — tekst] <color=#7d7d7d><s>언더보스</s></color>
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_UNDERBOSS_FIRED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Sottocapo</s></color>
   PL: <color=#7d7d7d><s>Underboss</s></color>
5. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SEVENFAMILIES_CANCELED] — tekst] <color=#7d7d7d><s>7대 패밀리</s></color>
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_SEVENFAMILIES_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Le Sette Famiglie</s></color>
   PL: <color=#7d7d7d><s>Siedem Wielkich Rodzin</s></color>
6. [Pojęcia bazowe i cechy jednostek [UnitKeyword_MAESTRO_FORMER] — tekst] <color=#7d7d7d><s>마에스트로</s></color>
   źródło: UnitKeyword-a1c9p3.json :: dataList[id=UnitKeyword_MAESTRO_FORMER].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Maestro</s></color>
   PL: <color=#7d7d7d><s>Maestro</s></color>

## Pojęcia bazowe i cechy jednostek: UnitKeyword
- plik gry: `UnitKeyword.json`

7. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FAMILY_GA_CANCELED] — tekst] <color=#7d7d7d><s>가씨 가문</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_FAMILY_GA_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Jia Family</s></color>
   PL: <color=#7d7d7d><s>Ród Jia</s></color>
8. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BLACK_BEAST_CHIEF_FORMER] — tekst] <color=#7d7d7d><s>흑수 필두</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BLACK_BEAST_CHIEF_FORMER].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Heishou Pack Adept</s></color>
   PL: <color=#7d7d7d><s>Przodownik Heishou</s></color>
9. [Pojęcia bazowe i cechy jednostek [UnitKeyword_FINGER_CANCELED] — tekst] <color=#7d7d7d><s>손가락</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_FINGER_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Fingers</s></color>
   PL: <color=#7d7d7d><s>Palce</s></color>
10. [Pojęcia bazowe i cechy jednostek [UnitKeyword_MIDDLE_FINGER_CANCELED] — tekst] <color=#7d7d7d><s>중지</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_MIDDLE_FINGER_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>The Middle</s></color>
   PL: <color=#7d7d7d><s>Środkowy Palec</s></color>
11. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SPIDER_HOUSE_CANCELED] — tekst] <color=#7d7d7d><s>거미집</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_SPIDER_HOUSE_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>The House of Spiders</s></color>
   PL: <color=#7d7d7d><s>Dom Pająków</s></color>
12. [Pojęcia bazowe i cechy jednostek [UnitKeyword_DIHUI_STAR_CANCELED] — tekst] <color=#7d7d7d><s>지혜성</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_DIHUI_STAR_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Dihui Star</s></color>
   PL: <color=#7d7d7d><s>Gwiazda Mądrości Ziemi</s></color>
13. [Pojęcia bazowe i cechy jednostek [UnitKeyword_BIG_SISTER_PAST] — tekst] <color=#7d7d7d><s>큰 누님</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_BIG_SISTER_PAST].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Great Sister</s></color>
   PL: <color=#7d7d7d><s>Wielka Siostra</s></color>
14. [Pojęcia bazowe i cechy jednostek [UnitKeyword_TEN_BLADES_EAST_CANCELED] — tekst] <color=#7d7d7d><s>동부십검</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_TEN_BLADES_EAST_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Ten Blades of the East</s></color>
   PL: <color=#7d7d7d><s>Dziesięć Ostrzy Wschodu</s></color>
15. [Pojęcia bazowe i cechy jednostek [UnitKeyword_EASTERN] — tekst] 동부
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_EASTERN].content
   limit: do 120 znaków
   EN: East
   PL: Wschód
16. [Pojęcia bazowe i cechy jednostek [UnitKeyword_MENTOR] — tekst] 스승
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_MENTOR].content
   limit: do 120 znaków
   EN: Teacher
   PL: Mistrz
17. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LORD] — tekst] 통치하는 자
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LORD].content
   limit: do 120 znaków
   EN: Those Who Govern
   PL: Władający
18. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SERVANT] — tekst] 보필하는 자
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_SERVANT].content
   limit: do 120 znaków
   EN: Those Who Attend
   PL: Wspierający
19. [Pojęcia bazowe i cechy jednostek [UnitKeyword_LORD_CANCELED] — tekst] <color=#7d7d7d><s>통치하는 자</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_LORD_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Those Who Govern</s></color>
   PL: <color=#7d7d7d><s>Władający</s></color>
20. [Pojęcia bazowe i cechy jednostek [UnitKeyword_SERVANT_CANCELED] — tekst] <color=#7d7d7d><s>보필하는 자</s></color>
   źródło: UnitKeyword.json :: dataList[id=UnitKeyword_SERVANT_CANCELED].content
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#7d7d7d>, <s>, </s>, </color>
   EN: <color=#7d7d7d><s>Those Who Attend</s></color>
   PL: <color=#7d7d7d><s>Wspierający</s></color>

## Słowa kluczowe bitwy — BattleKeywords-cultivation-re
- plik gry: `BattleKeywords-cultivation-re.json` (opisy wyświetlane w dymkach pomocy podczas walki)

21. [Słowo kluczowe [CrazyWeiBokGak] — nazwa] 광폭화
   źródło: BattleKeywords-cultivation-re.json :: dataList[id=CrazyWeiBokGak].name
   kontekst: identyfikator tagu w tekstach: `[CrazyWeiBokGak]`
   limit: do 40 znaków
   EN: Berserking
   PL: Rozjuszenie
22. [Słowo kluczowe [CrazyWeiBokGak] — opis] - 공격 레벨 10 감소\n- 턴 종료 시 각력【오】 효과로 방어 레벨을 얻지 않고, 공격 레벨 증가를 각력【오】 수치 만큼 얻음
   źródło: BattleKeywords-cultivation-re.json :: dataList[id=CrazyWeiBokGak].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -10\n- Turn End: does not gain Defense Level from Strider【Wu】; instead, gain Offense Level Up equal to Strider【Wu】 Stack
   PL: - Poziom ataku -10\n- Na koniec tury efekt Siła Nóg [Wu] nie daje poziomu obrony; zamiast tego zyskuje Wzrost Poziomu Ataku równy jego wartości
23. [Słowo kluczowe [CrazyWeiBokGak] — tekst klimatyczny] “…아가씨를 해하려는 모든 것들을… 짓밟아 죽이리…”
   źródło: BattleKeywords-cultivation-re.json :: dataList[id=CrazyWeiBokGak].flavor
   limit: do 120 znaków
   EN: "I'll trample anyone who dares to hurt my lady... I'll trample them to death... "
   PL: “…Wszystko, co chce skrzywdzić panienkę… zdepczę i zabiję…”
24. [Słowo kluczowe [SnakePoisonJinBokGak] — nazwa] 퍼지는 뱀 독
   źródło: BattleKeywords-cultivation-re.json :: dataList[id=SnakePoisonJinBokGak].name
   kontekst: identyfikator tagu w tekstach: `[SnakePoisonJinBokGak]`
   limit: do 40 znaków
   EN: Spreading Snake Venom
   PL: Rozpełzający się Jad Węża
25. [Słowo kluczowe [SnakePoisonJinBokGak] — opis] - 공격 레벨 3 감소\n- 방어 레벨 3 감소\n- 합 진행 시 최대 체력의 1%만큼 피해를 받음
   źródło: BattleKeywords-cultivation-re.json :: dataList[id=SnakePoisonJinBokGak].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -3\n- Defense Level -3\n- Take 1% HP damage with every Clash
   PL: - Poziom ataku -3\n- Poziom obrony -3\n- W starciu otrzymuje obrażenia równe 1% maks. HP

## Słowa kluczowe bitwy — BattleKeywords-cultivation
- plik gry: `BattleKeywords-cultivation.json` (opisy wyświetlane w dymkach pomocy podczas walki)

26. [Słowo kluczowe [DrunkAwakening] — opis] - 최댓값: 1\n- 이 효과를 지니는 동안 공격 스킬의 최종 위력 4 증가, 받는 피해량 30% 증가\n- 출혈 위력 부여 코인 적중 시 추가로 출혈을 2 부여함 (턴 당 최대 10)\n- 자신에게 호흡이 있으면 크리티컬 피해량 +50%\n- 턴 종료시 소멸
   źródło: BattleKeywords-cultivation.json :: dataList[id=DrunkAwakening].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- As long as this unit has this effect, Attack Skills gain 4 Final Power and take +30% damage\n- On Hit with a Coin that inflicts Bleed Potency: inflict +2 more Bleed On Hit (max 10 per turn)\n- If this unit has Poise, deal +50% damage\n- Expires at Turn End
   PL: - Maks. wartość: 1\n- Dopóki ma ten efekt: moc końcowa umiejętności ataku +4, otrzymywane obrażenia +30%\n- Po trafieniu monetą nakładającą moc Krwawienia nakłada dodatkowo 2 Krwawienia (maks. 10 na turę)\n- Jeśli ma Oddech, obrażenia krytyczne +50%\n- Znika na koniec tury
27. [Słowo kluczowe [StudyStatSinclair_A] — opis] - 매 턴 정신력 3 회복\n- 속도 최소값, 최대값 1 증가\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가\n- 출혈을 얻지 않음
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_A].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 3 SP every turn\n- Gain 1 Min & Max Speed\n- Gain 2 Offense Levels\n- Gain 2 Defense Levels\n- Does not gain Bleed
   PL: - Co turę odzyskuje 3 pkt Poczytalności\n- Minimalna i maksymalna szybkość +1\n- Poziom ataku +2\n- Poziom obrony +2\n- Nie zyskuje Krwawienia
28. [Słowo kluczowe [StudyStatSinclair_B] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가,\n- 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가\n- 출혈을 얻지 않음
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_B].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 5 SP every turn\n- Gain 1 Min & Max Speed\n- Gain 1 Attack Power Up and 1 Protection every turn\n- Gain 2 Offense Levels\n- Gain 2 Defense Levels\n- Does not gain Bleed
   PL: - Co turę odzyskuje 5 pkt Poczytalności\n- Minimalna i maksymalna szybkość +1,\n- Co turę zyskuje Wzrost Mocy Ataku 1 i Ochronę 1\n- Poziom ataku +2\n- Poziom obrony +2\n- Nie zyskuje Krwawienia
29. [Słowo kluczowe [StudyStatSinclair_C] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 3 증가\n- 방어 레벨 3 증가\n- 출혈을 얻지 않음
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_C].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 5 SP every turn\n- Gain 1 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Gain 3 Offense Levels\n- Gain 3 Defense Levels\n- Does not gain Bleed
   PL: - Co turę odzyskuje 5 pkt Poczytalności\n- Minimalna i maksymalna szybkość +1, co turę zyskuje Wzrost Mocy Ataku 1 i Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Poziom ataku +3\n- Poziom obrony +3\n- Nie zyskuje Krwawienia
30. [Słowo kluczowe [StudyStatSinclair_D] — opis] - 매 턴 정신력 10 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 4 증가\n- 방어 레벨 4 증가\n- 출혈을 얻지 않음
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_D].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 10 SP every turn\n- Gain 1 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Gain 4 Offense Levels\n- Gain 4 Defense Levels\n- Does not gain Bleed
   PL: - Co turę odzyskuje 10 pkt Poczytalności\n- Minimalna i maksymalna szybkość +1, co turę zyskuje Wzrost Mocy Ataku 1 i Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Poziom ataku +4\n- Poziom obrony +4\n- Nie zyskuje Krwawienia
31. [Słowo kluczowe [StudyStatSinclair_E] — opis] - 매 턴 정신력 15 회복\n- 속도 최소값, 최대값 2 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 기본 스킬 코인 위력 1 증가\n- 공격 레벨 5 증가\n- 방어 레벨 5 증가\n- 출혈을 얻지 않음
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_E].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 15 SP every turn\n- Gain 2 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Base Skills gain 1 Coin Power\n- Gain 5 Offense Levels\n- Gain 5 Defense Levels\n- Does not gain Bleed
   PL: - Co turę odzyskuje 15 pkt Poczytalności\n- Minimalna i maksymalna szybkość +2, co turę zyskuje Wzrost Mocy Ataku 1 i Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Moc monety podstawowych umiejętności +1\n- Poziom ataku +5\n- Poziom obrony +5\n- Nie zyskuje Krwawienia
32. [Słowo kluczowe [CrazyWei] — opis] - 공격 레벨 15 감소\n- 방어 레벨 15 감소\n\n- 턴 종료 시 각력【오】 효과로 방어 레벨을 얻지 않고, 공격 레벨 증가를 각력【오】 수치 만큼 얻음
   źródło: BattleKeywords-cultivation.json :: dataList[id=CrazyWei].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -15\n- Defense Level -15\n\n- Turn End: does not gain Defense Level from Strider【Wu】; instead, gain Offense Level Up equal to Strider【Wu】 Stack
   PL: - Poziom ataku -15\n- Poziom obrony -15\n\n- Na koniec tury efekt Siła Nóg [Wu] nie daje poziomu obrony; zamiast tego zyskuje Wzrost Poziomu Ataku równy jego wartości
33. [Słowo kluczowe [SnakePoisonJin] — opis] - 공격 레벨 7 감소\n- 방어 레벨 7 감소\n- 합 진행 시 최대 체력의 1%만큼 피해를 받음
   źródło: BattleKeywords-cultivation.json :: dataList[id=SnakePoisonJin].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -7\n- Defense Level -7\n- Take 1% HP damage with every Clash
   PL: - Poziom ataku -7\n- Poziom obrony -7\n- W starciu otrzymuje obrażenia równe 1% maks. HP

## Słowa kluczowe bitwy — BattleKeywords
- plik gry: `BattleKeywords.json` (opisy wyświetlane w dymkach pomocy podczas walki)

34. [Słowo kluczowe [BurstPoison] — opis] - 기본값 : 5\n- 주살\n- 대상에게 크리티컬 피해를 받아 파열이 발동될 때, 1 감소\n- 버프 효과에 의해 감소할 때, 공격 레벨 감소 1 또는 방어 레벨 감소 1 얻음 (턴당 최대 3회)\n- 버프 효과에 의해 감소할 때, 수치가 0이면, (파열 위력)만큼 탐식 피해를 받음\n※ 이 효과는 갱신되지 않음.
   źródło: BattleKeywords.json :: dataList[id=BurstPoison].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 5\n- Deathrite\n- When getting Rupture triggered by a Critical Hit from the target, lose 1 Stack\n- When losing Stacks due to this effect, gain 1 Offense Level Down or 1 Defense Level Down (3 times per turn)\n- When losing Stacks due to this effect, if the Stack drops to 0, take Gluttony damage equal to Rupture Potency on self\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: - Wartość bazowa: 5\n- Wyrok\n- Gdy krytyczne trafienie celu wywoła Rozerwanie, -1\n- Gdy wartość maleje od efektu wzmocnienia, zyskuje Spadek Poziomu Ataku 1 lub Spadek Poziomu Obrony 1 (maks. 3 razy na turę)\n- Jeśli przy tym spadnie do 0, otrzymuje obrażenia od Obżarstwa równe mocy Rozerwania\n※ Ten efekt się nie odświeża.
35. [Słowo kluczowe [HeishouComboCountHonglu] — opis] - 최댓값 : 11\n- 연계를 진행한 흑수에 따라 홍원 군주 홍루가 강화됨\n- 강화 효과는 중첩됨\n\n· 흑수 - 오 필두 이상 : 기본 스킬의 마지막 코인 적중 시, 진동 폭발 1회 (턴 당 1회)\n· 흑수 - 묘 필두 파우스트 : 받는 스킬 피해 -5%\n· 흑수 - 미 돈키호테 : 스킬로 파열 위력 또는 횟수 부여 시, 침잠 1 부여 (턴당 3회)\n· 흑수 - 묘 료슈 : 자신의 속도가 대상보다 빠르면, 피해량 +5%\n· 흑수 - 사 필두 뫼르소 : 기본 스킬 최종 위력 +2, H사 소속 아군 인격에게 존명을 명령했으면, 피해량 증가 2 부여, H사 소속 아군 인격이 대기 해제 또는 복귀했으면, 피해량 증가 2 부여\n· 흑수 - 유 필두 히스클리프 : 자신의 기본 스킬로 공격 적중 시 해당 적에게 가한 탐식 피해의 5%만큼 분노 피해를 줌\n· 흑수 - 사 로쟈 : 크리티컬 적중 시, 파열 1 부여 (턴 당 3회)\n· 흑수 - 유 싱클레어 : 스킬로 파열 위력 또는 횟수 부여 시, 화상 1 부여 (턴 당 3회)\n· 흑수 - 묘 오티스 : 일방 공격 적중 시, 파열 횟수 1 증가 (턴 당 1회)\n· 흑수 - 사 그레고르 : 파열 피해를 가하면, 호흡 횟수 1 얻음 (턴 당 1회)
   źródło: BattleKeywords.json :: dataList[id=HeishouComboCountHonglu].desc
   limit: do 1690 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 11\n- Empowers The Lord of Hongyuan Hong Lu based on which Heishou he activated combo with\n- The Heishou Bolus Contamination effects can stack with each other\n\n  · Heishou - Wu Adept Yi Sang: On Hit with a Base Skill's Final Coin, trigger Tremor Burst once (once per turn)\n  · Heishou - Mao Adept Faust: take -5% damage from Skills\n  · Heishou - Wei Don Quixote: Inflict 1 Sinking upon inflicting Rupture Potency or Count by using a Skill (3 times per turn)\n  · Heishou - Mao Ryōshū: if this unit's Speed is faster than the target's, deal +5% damage\n  · Heishou - Si Adept Meursault: Base Skills gain Final Power +2; when bestowing Exalted Command on allied <H Corp.> Identities, apply 2 Damage Up on the said Identity; when an allied <H Corp.> Identity Substitutes in or Returns to the field, apply 2 Damage Up on the said Identity\n  · Heishou - You Adept Heathcliff: On Hit using this unit's Base Skill: Deal 5% of Gluttony damage dealt as Wrath damage\n  · Heishou - Si Rodion: Inflict 1 Rupture On Critical Hit (3 times per turn)\n  · Heishou - You Sinclair: When using a Skill to inflict Rupture Potency or Count, inflict 1 Burn (3 times per turn)\n  · Heishou - Mao Outis: inflict +1 Rupture Count On Hit with Unopposed Attacks (once per turn)\n  · Heishou - Si Gregor: Gain +1 Poise Count when dealing Rupture damage (once per turn)
   PL: - Maks. wartość: 11\n- Władca Hongyuan Hong Lu wzmacnia się zależnie od Heishou, z którymi przeprowadzono połączoną akcję\n- Wzmocnienia się kumulują\n\n· Przodownik Gałęzi Wu Heishou - Yi Sang: po trafieniu ostatnią monetą podstawowej umiejętności 1 Wybuch Drżenia (1 raz na turę)\n· Przodownik Gałęzi Mao Heishou - Faust: obrażenia otrzymywane od umiejętności -5%\n· Heishou z Gałęzi Wei - Don Quixote: nakładając umiejętnością moc lub licznik Rozerwania, nakłada Zatonięcie 1 (3 razy na turę)\n· Heishou z Gałęzi Mao - Ryōshū: jeśli własna szybkość jest wyższa niż celu, obrażenia +5%\n· Przodownik Gałęzi Si Heishou - Meursault: moc końcowa podstawowych umiejętności +2; wydając rozkaz Wedle Rozkazu sojuszniczej Tożsamości H Corp., nakłada Wzrost Obrażeń 2; gdy sojusznicza Tożsamość H Corp. wejdzie z rezerwy lub wróci, nakłada Wzrost Obrażeń 2\n· Przodownik Gałęzi You Heishou - Heathcliff: po trafieniu wroga podstawową umiejętnością zadaje obrażenia od Gniewu równe 5% zadanych obrażeń od Obżarstwa\n· Heishou z Gałęzi Si - Rodion: przy trafieniu krytycznym nakłada Rozerwanie 1 (3 razy na turę)\n· Heishou z Gałęzi You - Sinclair: nakładając umiejętnością moc lub licznik Rozerwania, nakłada Oparzenie 1 (3 razy na turę)\n· Heishou z Gałęzi Mao - Outis: przy trafieniu atakiem jednostronnym licznik Rozerwania rośnie o 1 (1 raz na turę)\n· Heishou z Gałęzi Si - Gregor: po zadaniu obrażeń od Rozerwania zyskuje licznik Oddechu 1 (1 raz na turę)
36. [Słowo kluczowe [SnakeHeatMeursault] — nazwa] 패사암야[伯巳暗夜]
   źródło: BattleKeywords.json :: dataList[id=SnakeHeatMeursault].name
   kontekst: identyfikator tagu w tekstach: `[SnakeHeatMeursault]`
   limit: do 50 znaków
   EN: Headserpent's Shadowskulk [伯巳暗夜]
   PL: Mroczna Noc Pierwszego Węża
37. [Słowo kluczowe [SnakeHeatMeursault] — opis] - 최댓값 : 20\n- 수치 10당 공격 레벨 +1\n- 턴당 최대 10까지 얻을 수 있음
   źródło: BattleKeywords.json :: dataList[id=SnakeHeatMeursault].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Offense Level +1 for every 10 Stack\n- Can be gained up to 10 Stacks per turn
   PL: - Maks. wartość: 20\n- Za każde 10 punktów wartości poziom ataku +1\n- Na turę można zyskać maks. 10
38. [Słowo kluczowe [SnakePoison] — nazwa] 뱀 독
   źródło: BattleKeywords.json :: dataList[id=SnakePoison].name
   kontekst: identyfikator tagu w tekstach: `[SnakePoison]`
   limit: do 40 znaków
   EN: Snake Venom
   PL: Jad Węża
39. [Słowo kluczowe [SnakePoison] — opis] - 최댓값 : 2\n- 합 위력 -1\n- 공격 레벨 -1\n- 방어 레벨 -1\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=SnakePoison].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Clash Power -1\n- Offense Level -1\n- Defense Level -1\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 2\n- Siła starcia -1\n- Poziom ataku -1\n- Poziom obrony -1\n- Na koniec tury -1
40. [Słowo kluczowe [YesdragonBlood] — nazwa] 오혈루
   źródło: BattleKeywords.json :: dataList[id=YesdragonBlood].name
   kontekst: identyfikator tagu w tekstach: `[YesdragonBlood]`
   limit: do 40 znaków
   EN: Tarnished Bloodtears
   PL: Łza Skażonej Krwi
41. [Słowo kluczowe [YesdragonBlood] — opis] - 최댓값 : 10\n- 파열 위력 또는 횟수를 부여하는 기본 스킬로 받는 피해량 +(수치)%\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=YesdragonBlood].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Take +(Stack)% damage from Base Skills that inflict Rupture Potency or Count\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 10\n- Obrażenia otrzymywane od podstawowych umiejętności nakładających moc lub licznik Rozerwania +(wartość)%\n- Na koniec tury -1
42. [Słowo kluczowe [YesdragonHarpoon] — nazwa] 매화첨-춘[埋花櫼-春]
   źródło: BattleKeywords.json :: dataList[id=YesdragonHarpoon].name
   kontekst: identyfikator tagu w tekstach: `[YesdragonHarpoon]`
   limit: do 60 znaków
   EN: Flower-burying Wedge - Spring [埋花櫼-春]
   PL: Klin Grzebiący Kwiaty - Wiosna
43. [Słowo kluczowe [YesdragonHarpoon] — opis] - 최댓값 : 1\n- 자신의 조작 패널에서 가장 왼쪽 기본 공격 스킬의 코인이 파괴 불가 코인이 됨\n- 턴 시작 시 공격 레벨 증가 3, 방어 레벨 감소 3 얻음\n- 사망, 퇴각 시 제거됨\n\n- 이번 턴에 체력이 1 미만으로 감소하는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함\n이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 '오혈읍루' E.G.O의 각성 스킬을 사용함. 해당 스킬 종료 시 매화첨-춘 제거\n\n- 턴 종료 시 체력이 1 미만으로 감소하는 피해를 받은 경우, 다음 턴에 속도에 따라 '오혈읍루' E.G.O의 각성 스킬 사용
   źródło: BattleKeywords.json :: dataList[id=YesdragonHarpoon].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- All Coins on this unit's leftmost Base Attack Skill on the Dashboard become Unbreakable Coins\n- Turn Start: gain 3 Offense Level Up and 3 Defense Level Down\n- Expires upon death or Retreat\n\n- When this unit takes damage that brings its HP below 1, this unit's HP does not drop below 1 for the turn, and it recovers from Stagger due to damage\n- For the rest of the turn, this unit cannot be Staggered or defeated due to damage, and uses the Awakening Skill of the "Tears of the Tarnished Blood" E.G.O at the very end of that turn. Remove Flower-burying Wedge - Spring when the Skill ends\n\n- When this unit takes damage that brings its HP below 1 at Turn End, use the Awakening Skill of the "Tears of the Tarnished Blood" E.G.O based on this unit's Speed next turn
   PL: - Maks. wartość: 1\n- Monety pierwszej od lewej podstawowej umiejętności ataku na panelu sterowania stają się Niezniszczalnymi Monetami\n- Na początku tury zyskuje Wzrost Poziomu Ataku 3 i Spadek Poziomu Obrony 3\n- Znika po śmierci lub odwrocie\n\n- Po otrzymaniu w tej turze obrażeń, które sprowadziłyby HP poniżej 1, HP do końca tury nie spada poniżej 1, a przełamanie wywołane obrażeniami zostaje usunięte\nDo końca tej tury obrażenia nie przełamują ani nie zabijają tej jednostki, a na końcu kolejności tej tury używa umiejętności przebudzenia E.G.O ‘Łzy Skażonej Krwi’. Po jej zakończeniu Klin Grzebiący Kwiaty - Wiosna znika\n\n- Jeśli na koniec tury otrzyma obrażenia sprowadzające HP poniżej 1, w następnej turze używa umiejętności przebudzenia E.G.O ‘Łzy Skażonej Krwi’ w kolejności według szybkości
44. [Słowo kluczowe [YesdragonEnhance] — nazwa] 용취[龍取]
   źródło: BattleKeywords.json :: dataList[id=YesdragonEnhance].name
   kontekst: identyfikator tagu w tekstach: `[YesdragonEnhance]`
   limit: do 40 znaków
   EN: Dragon's Claim [龍取]
   PL: Smoczy Chwyt
45. [Słowo kluczowe [YesdragonEnhance] — opis] - 최댓값 : 2\n- 수치당 받는 피해 -5%\n\n- 자신이 <동부> 인격이면서 <보필하는 자> 인격이면,\n· 기본 공격 스킬의 최종 위력 +1\n· 수치가 2면, 기본 공격 스킬의 가하는 피해량 +20%\n\n- 자신이 <동부> 인격이면서 <통치하는 자> 인격이면,\n· 기본 공격 스킬 사용시 자신의 호흡 횟수 1 증가\n· 기본 공격 스킬의 최종 위력 +(수치)\n· 3스킬 사용시 메인 타겟의 부정적인 효과 2개당, 최종 위력 +(수치) (최대 4)
   źródło: BattleKeywords.json :: dataList[id=YesdragonEnhance].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Take -5% damage for every Stack\n\n- If this Identity has both <East> and <Those Who Attend> Trait Keywords,\n  · Base Attack Skills gain Final Power +1\n  · At 2 Stacks, Base Attack Skills deal +20% damage\n\n- If this Identity has both <East> and <Those Who Govern> Trait Keywords,\n  · On Base Attack Skill Use, gain +1 Poise Count\n  · Base Attack Skills gain Final Power +(Stack)\n  · On Skill 3 Use, Final Power +(Stack) for every 2 types of negative effects on the main target (max 4)
   PL: - Maks. wartość: 2\n- Za każdy punkt wartości otrzymywane obrażenia -5%\n\n- Jeśli jest Tożsamością <Wschód> i zarazem <Wspierający>:\n· Moc końcowa podstawowych umiejętności ataku +1\n· Przy wartości 2 obrażenia zadawane podstawowymi umiejętnościami ataku +20%\n\n- Jeśli jest Tożsamością <Wschód> i zarazem <Władający>:\n· Przy użyciu podstawowej umiejętności ataku licznik Oddechu +1\n· Moc końcowa podstawowych umiejętności ataku +(wartość)\n· Przy użyciu Umiejętności 3: za każde 2 negatywne efekty głównego celu moc końcowa +(wartość) (maks. 4)
46. [Słowo kluczowe [YesdragonEnhanceHead] — nazwa] 혈혈단신-군[孑孑單身-君]
   źródło: BattleKeywords.json :: dataList[id=YesdragonEnhanceHead].name
   kontekst: identyfikator tagu w tekstach: `[YesdragonEnhanceHead]`
   limit: do 50 znaków
   EN: Lonesome Stand - Lord [孑孑單身-君]
   PL: Samotny Bój - Władca
47. [Słowo kluczowe [YesdragonEnhanceHead] — opis] - 최댓값 : 1\n- 체력이 1 미만으로 감소하는 피해를 받으면, 해당 턴동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함 (전투당 1회)\n· 이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 '오혈읍루' E.G.O의 각성 스킬을 사용함\n· 해당 스킬 종료시 최대 체력의 60%만큼 체력 회복한 뒤, 적우[積雨]를 얻음\n· 홍루인 경우, 오혈읍루 - 종으로 발동하고, 해당 스킬 종료 시 매화첨 제거\n· 싱클레어인 경우, 해당 스킬 종료시 불허 제거\n· 이스마엘인 경우, 해당 스킬 종료시 매화첨-춘 제거\n· 자신에게 매화첨, 매화첨-춘이 있는 경우, 이 효과가 먼저 발동됨.\n· 이 효과로 발동된 E.G.O는 E.G.O 자원을 소모하지 않음.\n\n- 오혈읍루 E.G.O에 아래 효과 적용\n· 피해량 +30%\n· 공격 시작 전 해당 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +10%
   źródło: BattleKeywords.json :: dataList[id=YesdragonEnhanceHead].desc
   limit: do 1350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- When this unit takes damage that brings its HP below 1, this unit's HP does not drop below 1 for the turn and recovers from Stagger due to damage (once per Encounter)\n  · For the rest of the turn, this unit cannot be Staggered or defeated due to damage; then, use the Awakening Skill of the "Tears of the Tarnished Blood" E.G.O at the very end of that turn\n  · At its Skill End, heal 60% HP, then gain Gathering Rain [積雨]\n  · For Hong Lu, activate as "Tears of the Tarnished Blood - The End"; then, at its Skill End, remove Flower-burying Wedge\n  · For Sinclair, at its Skill End, remove Denial\n  · For Ishmael, at its Skill End, remove Flower-burying Wedge - Spring\n  · If this unit has Flower-burying Wedge - Spring or Flower-burying Wedge, this effect takes precedence.\n  · E.G.O activated due to this effect does not consume E.G.O resources.\n\n- Apply the following on the Tears of the Tarnished Blood E.G.O\n  · Deal +30% damage\n  · Before Attack: Deal +10% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)
   PL: - Maks. wartość: 1\n- Po otrzymaniu obrażeń, które sprowadziłyby HP poniżej 1, HP do końca tury nie spada poniżej 1, a przełamanie wywołane obrażeniami zostaje usunięte (1 raz na walkę)\n· Do końca tej tury obrażenia nie przełamują ani nie zabijają tej jednostki, a na końcu kolejności tej tury używa umiejętności przebudzenia E.G.O ‘Łzy Skażonej Krwi’\n· Po jej zakończeniu odzyskuje 60% maks. HP i zyskuje Zbierający się deszcz\n· U Hong Lu aktywuje się jako Łzy Skażonej Krwi - Koniec, a po tej umiejętności znika Klin Grzebiący Kwiaty\n· U Sinclaira po tej umiejętności znika Odmowa\n· U Ishmael po tej umiejętności znika Klin Grzebiący Kwiaty - Wiosna\n· Jeśli ma Klin Grzebiący Kwiaty lub Klin Grzebiący Kwiaty - Wiosna, ten efekt działa jako pierwszy.\n· E.G.O aktywowane tym efektem nie zużywa zasobów E.G.O.\n\n- E.G.O Łzy Skażonej Krwi zyskuje:\n· Obrażenia +30%\n· Przed atakiem obrażenia +10% za każdy cel mniej niż waga ataku tej umiejętności
48. [Słowo kluczowe [YesdragonBloodAlly] — nazwa] 적우[積雨]
   źródło: BattleKeywords.json :: dataList[id=YesdragonBloodAlly].name
   kontekst: identyfikator tagu w tekstach: `[YesdragonBloodAlly]`
   limit: do 40 znaków
   EN: Gathering Rain [積雨]
   PL: Zbierający się deszcz
49. [Słowo kluczowe [YesdragonBloodAlly] — opis] - 최댓값 : 1\n- 기본 공격 스킬 적중 시 오혈루 1 부여 (턴 당 10회)
   źródło: BattleKeywords.json :: dataList[id=YesdragonBloodAlly].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- On Base Attack Skill Hit, inflict 1 Tarnished Bloodtears (10 times per turn)
   PL: - Maks. wartość: 1\n- Po trafieniu podstawową umiejętnością ataku nakłada Łzę Skażonej Krwi 1 (10 razy na turę)
50. [Słowo kluczowe [DrunkAwakeningAlly] — nazwa] 정신 각성[취기]
   źródło: BattleKeywords.json :: dataList[id=DrunkAwakeningAlly].name
   kontekst: identyfikator tagu w tekstach: `[DrunkAwakeningAlly]`
   limit: do 50 znaków
   EN: Mental Awakening [Drunken Haze]
   PL: Przebudzenie Umysłu [Upojenie]
51. [Słowo kluczowe [DrunkAwakeningAlly] — opis] - 메인 타겟에게 기본 공격 스킬로 가하는 크리티컬 피해량 +20%
   źródło: BattleKeywords.json :: dataList[id=DrunkAwakeningAlly].desc
   limit: do 120 znaków
   EN: - Base Attack Skills deal +20% damage on Critical Hit against the main target
   PL: - Obrażenia krytyczne zadawane głównemu celowi podstawowymi umiejętnościami ataku +20%
52. [Słowo kluczowe [DrunkAwakeningAlly] — tekst klimatyczny] 취기에 모든 것이 흔들려 보여도 떨어지던 딸아이만큼은 늘 선명하구나.
   źródło: BattleKeywords.json :: dataList[id=DrunkAwakeningAlly].flavor
   limit: do 170 znaków
   EN: No matter how the drink makes the world reel, the sight of my daughter falling through the air... haunts me with horrifying clarity.
   PL: Choć od trunku wszystko się chwieje, tylko moja spadająca córka zawsze staje mi przed oczami wyraźnie.
53. [Słowo kluczowe [SamjaeGeombeop] — nazwa] 낭랑검법
   źródło: BattleKeywords.json :: dataList[id=SamjaeGeombeop].name
   kontekst: identyfikator tagu w tekstach: `[SamjaeGeombeop]`
   limit: do 50 znaków
   EN: Blade Art of Unrestrained Ripples
   PL: Szermierka Rozkołysanych Fal
54. [Słowo kluczowe [SamjaeGeombeop] — opis] - 공격 레벨 +2\n- 기본 스킬의 피해량 +(60/코인 수)% (소수점 버림)\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=SamjaeGeombeop].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +2\n- Base Skills deal +(60 / # of Coins)% damage (rounded down)\n- Expires at Turn End
   PL: - Poziom ataku +2\n- Obrażenia podstawowych umiejętności +(60/liczba monet)% (z zaokrągleniem w dół)\n- Znika na koniec tury
55. [Słowo kluczowe [SipOfAlcoholAlly] — nazwa] 한 모금(眞)
   źródło: BattleKeywords.json :: dataList[id=SipOfAlcoholAlly].name
   kontekst: identyfikator tagu w tekstach: `[SipOfAlcoholAlly]`
   limit: do 40 znaków
   EN: Swig (眞)
   PL: Łyk (Prawdziwy)
56. [Słowo kluczowe [SipOfAlcoholAlly] — opis] - 최댓값: 12\n- 이 효과의 수치가 증가할 때, 자신의 호흡 횟수 1 증가\n- 전투 종료 시 (수치/2)만큼 자신의 호흡 횟수 증가 (최대 4, 소수점 버림)\n- 턴 종료 시 다음 턴에 (수치/2)만큼 신속 얻음 (최대 3, 소수점 버림)\n- 턴 종료 시 수치 1당, 자신의 체력을 최대 체력의 1% 회복 (최대 8%)
   źródło: BattleKeywords.json :: dataList[id=SipOfAlcoholAlly].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 12\n- When this effect's Stack increases, gain +1 Poise Count\n- Combat End: Gain +(Stack / 2) Poise Count (max 4, rounded down)\n- Turn End: Gain (Stack / 2) Haste next turn (max 3, rounded down)\n- Turn End: Heal 1% HP for every Stack (max 8%)
   PL: - Maks. wartość: 12\n- Gdy wartość tego efektu rośnie, licznik Oddechu +1\n- Na koniec walki licznik Oddechu +(wartość/2) (maks. 4, z zaokrągleniem w dół)\n- Na koniec tury zyskuje na następną turę Przyspieszenie (wartość/2) (maks. 3, z zaokrągleniem w dół)\n- Na koniec tury za każdy punkt wartości odzyskuje 1% maks. HP (maks. 8%)
57. [Słowo kluczowe [Paju] — nazwa] 파주
   źródło: BattleKeywords.json :: dataList[id=Paju].name
   kontekst: identyfikator tagu w tekstach: `[Paju]`
   limit: do 40 znaków
   EN: Ruinpour
   PL: Zgubny Trunek
58. [Słowo kluczowe [Paju] — opis] - 파열 효과로 받는 피해량 +10%\n- 파열 인격 또는 호흡 인격에게 받는 피해량 +10%\n- 턴 종료 시 소멸
   źródło: BattleKeywords.json :: dataList[id=Paju].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take +10% damage from Rupture\n- Take +10% damage from Rupture IDs or Poise IDs\n- Expires at Turn End
   PL: - Obrażenia otrzymywane od efektu Rozerwanie +10%\n- Obrażenia otrzymywane od Tożsamości Rozerwania lub Oddechu +10%\n- Znika na koniec tury
59. [Słowo kluczowe [Hoegwangbanjo] — nazwa] 낭랑[浪浪]
   źródło: BattleKeywords.json :: dataList[id=Hoegwangbanjo].name
   kontekst: identyfikator tagu w tekstach: `[Hoegwangbanjo]`
   limit: do 40 znaków
   EN: Unrestrained Ripples [浪浪]
   PL: Rozkołysane Fale
60. [Słowo kluczowe [Hoegwangbanjo] — opis] - ‘취수낭랑’ 사용 시 해당 스킬의 공격 종료 시까지 자신의 체력이 10 미만으로 내려가지 않음
   źródło: BattleKeywords.json :: dataList[id=Hoegwangbanjo].desc
   limit: do 160 znaków
   EN: - When using "Plastered Sleep, Unrestrained Ripples", this unit's HP cannot drop below 10 until the said Skill's Attack End
   PL: - Przy użyciu ‘Pijackiego snu, rozkołysanych fal’ HP nie spada poniżej 10 do końca ataku tej umiejętności

## Słowa kluczowe bitwy — BattleKeywords_Mirror8
- plik gry: `BattleKeywords_Mirror8.json` (opisy wyświetlane w dymkach pomocy podczas walki)

61. [Słowo kluczowe [SoundOfStorm] — opis] - 최댓값: 3\n- 수치 1당 코인 위력 +1, 적에게 가하는 기본 스킬 피해량 +15%\n- 와일드헌트 히스클리프가 퇴각 및 사망했으면, 소멸
   źródło: BattleKeywords_Mirror8.json :: dataList[id=SoundOfStorm].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- For every Stack:\n  · Coin Power +1\n  · Base Skills deal +15% damage against enemies\n- If Wild Hunt Heathcliff has been defeated or Retreated, expires
   PL: - Maks. wartość: 3\n- Za każdy punkt wartości moc monety +1, obrażenia podstawowych umiejętności zadawane wrogom +15%\n- Znika, gdy Wild Hunt Heathcliff wycofa się lub zginie
62. [Słowo kluczowe [YesDragonGift] — nazwa] 매화첨
   źródło: BattleKeywords_Mirror8.json :: dataList[id=YesDragonGift].name
   kontekst: identyfikator tagu w tekstach: `[YesDragonGift]`
   limit: do 40 znaków
   EN: Flower-burying Wedge
   PL: Klin Grzebiący Kwiaty
63. [Słowo kluczowe [YesDragonGift] — opis] - 최댓값: 1\n- 자신의 조작 패널에서 가장 왼쪽의 기본 공격 스킬이 파괴 불가 코인이 됨\n- 턴 시작 시 공격 레벨 증가 6, 방어 레벨 감소 6 얻음\n- 사망, 퇴각 시 제거됨
   źródło: BattleKeywords_Mirror8.json :: dataList[id=YesDragonGift].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- All Coins on this unit's leftmost Base Attack Skill on the Dashboard become Unbreakable Coins\n- Turn Start: Gain 6 Offense Level Up and 6 Defense Level Down\n- Expires upon defeat or Retreat
   PL: - Maks. wartość: 1\n- Pierwsza od lewej podstawowa umiejętność ataku na panelu sterowania zyskuje Niezniszczalne Monety\n- Na początku tury zyskuje Wzrost Poziomu Ataku 6 i Spadek Poziomu Obrony 6\n- Znika po śmierci lub odwrocie
64. [Słowo kluczowe [YesDragonHostility] — nazwa] 역린
   źródło: BattleKeywords_Mirror8.json :: dataList[id=YesDragonHostility].name
   kontekst: identyfikator tagu w tekstach: `[YesDragonHostility]`
   limit: do 40 znaków
   EN: Inverted Scale
   PL: Odwrócona Łuska
65. [Słowo kluczowe [YesDragonHostility] — opis] - 최댓값: 1\n- 최종 위력 +1\n- 이 효과 보유 시, 보호 1 얻음
   źródło: BattleKeywords_Mirror8.json :: dataList[id=YesDragonHostility].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Final Power +1\n- Gain 1 Protection when this unit has this effect
   PL: - Maks. wartość: 1\n- Moc końcowa +1\n- Mając ten efekt, zyskuje Ochronę 1
66. [Słowo kluczowe [RailWayTwoGift] — nazwa] 순환
   źródło: BattleKeywords_Mirror8.json :: dataList[id=RailWayTwoGift].name
   kontekst: identyfikator tagu w tekstach: `[RailWayTwoGift]`
   limit: do 40 znaków
   EN: Cycle
   PL: Obieg
67. [Słowo kluczowe [RailWayTwoGift] — opis] - 최댓값: 15\n- (현재 턴 수 + 현재 층 수)만큼 아래 효과 중 랜덤 적용\n· 가하는 분노 피해량 +10%\n· 가하는 색욕 피해량 +10%\n· 가하는 나태 피해량 +10%\n· 가하는 탐식 피해량 +10%\n· 가하는 우울 피해량 +10%\n· 가하는 오만 피해량 +10%\n· 가하는 질투 피해량 +10%
   źródło: BattleKeywords_Mirror8.json :: dataList[id=RailWayTwoGift].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 15\n- Current Stack: Current Turn Count + Floor Count\n- Randomly gain one of the following effects for every Stack\n  · Deal +10% Wrath damage\n  · Deal +10% Lust damage\n  · Deal +10% Sloth damage\n  · Deal +10% Gluttony damage\n  · Deal +10% Gloom damage\n  · Deal +10% Pride damage\n  · Deal +10% Envy damage
   PL: - Maks. wartość: 15\n- Losowo działa (numer tury + numer piętra) razy jeden z efektów:\n· Zadawane obrażenia od Gniewu +10%\n· Zadawane obrażenia od Żądzy +10%\n· Zadawane obrażenia od Lenistwa +10%\n· Zadawane obrażenia od Obżarstwa +10%\n· Zadawane obrażenia od Przygnębienia +10%\n· Zadawane obrażenia od Pychy +10%\n· Zadawane obrażenia od Zazdrości +10%
68. [Słowo kluczowe [AlriuneGift] — nazwa] 분홍빛 꽃의 잔향
   źródło: BattleKeywords_Mirror8.json :: dataList[id=AlriuneGift].name
   kontekst: identyfikator tagu w tekstach: `[AlriuneGift]`
   limit: do 50 znaków
   EN: Faint Aroma of the Pink Bouquet
   PL: Ulotna Woń Różowego Kwiatu
69. [Słowo kluczowe [AlriuneGift] — opis] - 최댓값: 1\n- 침잠 피해와 진동 폭발로 받는 체력 피해, 흐트러짐 피해 +10%
   źródło: BattleKeywords_Mirror8.json :: dataList[id=AlriuneGift].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Take +10% HP damage from Sinking; +10% to Stagger Threshold raised by Tremor Burst
   PL: - Maks. wartość: 1\n- Obrażenia HP i przełamania otrzymywane od Zatonięcia i Wybuchu Drżenia +10%
70. [Słowo kluczowe [FlowerLaurelWreathMirror] — nazwa] 속죄의 월계관
   źródło: BattleKeywords_Mirror8.json :: dataList[id=FlowerLaurelWreathMirror].name
   kontekst: identyfikator tagu w tekstach: `[FlowerLaurelWreathMirror]`
   limit: do 40 znaków
   EN: Laurel Wreath of Atonement
   PL: Wieniec Laurowy Pokuty
71. [Słowo kluczowe [FlowerLaurelWreathMirror] — opis] - 자신의 흐트러짐 선 모두 제거\n- 합 위력 +2\n- 침잠으로 받는 정신 피해 -50% (소수점 버림)\n- 턴 종료시 정신력 10 회복, 다음 턴에 신속 5 얻음\n- <color=#ff6000><mark color=#ff000040><b><u>합 승리시 본인과 조력자를 포함한 모든 아군의 정신력 5 회복</color></mark></b></u>\n- 웨이브 변경 시 제거됨
   źródło: BattleKeywords_Mirror8.json :: dataList[id=FlowerLaurelWreathMirror].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Remove all Stagger Thresholds\n- Clash Power +2\n- Take -50% SP damage from Sinking (rounded down)\n- Turn End: Heal 10 SP and gain 5 Haste next turn\n- <color=#ff6000><mark color=#ff000040><b><u>Clash Win: Heal 5 SP for all allies including this unit and Assist Units</color></mark></b></u>\n- Expires at Wave change
   PL: - Brak progów przełamania\n- Siła starcia +2\n- Obrażenia Poczytalności od Zatonięcia -50%\n- Na koniec tury +10 Poczytalności, potem Przyspieszenie 5\n- <color=#ff6000><mark color=#ff000040><b><u>Po wygranym starciu sojusznicy i wsparcie: +5 Poczytalności</color></mark></b></u>\n- Znika przy zmianie fali
72. [Słowo kluczowe [FlowerLaurelWreathMirror] — tekst klimatyczny] 죄를 고하는 그 모습, 꽃향기 아래에서 피어나라
   źródło: BattleKeywords_Mirror8.json :: dataList[id=FlowerLaurelWreathMirror].flavor
   limit: do 120 znaków
   EN: Let the confession of its sins bloom beneath the fragrance of flowers.
   PL: Niech postać wyznająca grzech rozkwitnie pod wonią kwiatów.
73. [Słowo kluczowe [AlriuneSillageMirror] — nazwa] 잔향
   źródło: BattleKeywords_Mirror8.json :: dataList[id=AlriuneSillageMirror].name
   kontekst: identyfikator tagu w tekstach: `[AlriuneSillageMirror]`
   limit: do 40 znaków
   EN: Faint Aroma
   PL: Ulotna Woń
74. [Słowo kluczowe [AlriuneSillageMirror] — opis] - 최댓값 : 30\n- 턴 종료 시 수치만큼 정신력 피해\n- 침잠 피해를 받으면, 수치 1 증가\n- 진동 폭발시, 자신을 제외한 무작위 아군 3명에게 잔향 1 ~ 2 부여\n- 수치가 최대면 진동을 2 얻고 진동 폭발, 자신의 침잠만큼 우울 피해를 받고 잔향 소멸. 이번 턴 동안 잔향을 얻을 수 없음\n- 사망 시, 아군에게 자신의 잔향을 수치의 절반만큼 무작위로 나눠서 부여 (소수점 버림)\n- 웨이브 변경 시 제거됨
   źródło: BattleKeywords_Mirror8.json :: dataList[id=AlriuneSillageMirror].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Turn End: Take SP damage equal to Stack\n- If this unit took Sinking damage, gain 1 Stack\n- On Tremor Burst, apply 1 ~ 2 Faint Aroma on 3 other random allies\n- At max Stack:\n · Gain 2 Tremor and trigger Tremor Burst on self\n · Take Gloom damage equal to Sinking on self\n · Faint Aroma expires\n · Cannot gain for the rest of the turn\n- On death, apply half of this unit's Faint Aroma Stack randomly between this unit's allies (rounded down)\n- Expires at Wave change
   PL: - Maks. wartość: 30\n- Na koniec tury obrażenia Poczytalności równe wartości\n- Po otrzymaniu obrażeń od Zatonięcia wartość +1\n- Przy Wybuchu Drżenia nakłada na 3 losowych innych sojuszników Ulotną Woń 1 ~ 2\n- Przy maksymalnej wartości zyskuje 2 Drżenia i następuje Wybuch Drżenia, otrzymuje obrażenia od Przygnębienia równe własnemu Zatonięciu, a Ulotna Woń znika. W tej turze nie można jej zyskać\n- Po śmierci rozdziela losowo między sojuszników połowę wartości własnej Ulotnej Woni (z zaokrągleniem w dół)\n- Znika przy zmianie fali
75. [Słowo kluczowe [AlriuneSillageMirror] — tekst klimatyczny] 향기는 그리움을. 그리움은 사무침을.
   źródło: BattleKeywords_Mirror8.json :: dataList[id=AlriuneSillageMirror].flavor
   limit: do 120 znaków
   EN: Fragrance begets longing. Longing, in turn, becomes yearning.
   PL: Woń rodzi tęsknotę, a tęsknota ściska serce.
76. [Słowo kluczowe [BlackYarnEX_LowMorale] — nazwa] 자식 잃은 것
   źródło: BattleKeywords_Mirror8.json :: dataList[id=BlackYarnEX_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[BlackYarnEX_LowMorale]`
   limit: do 40 znaków
   EN: Bereaved of Child
   PL: To, co straciło dziecko
77. [Słowo kluczowe [BlackYarnEX_LowMorale] — opis] - 사기 저하\n- 피격 시 공격자에게 엉킴 1 부여 (스킬당 3회)\n- 스킬 사용 시 메인 타겟이 편성 순서가 가장 빠르면, 합 위력 +1
   źródło: BattleKeywords_Mirror8.json :: dataList[id=BlackYarnEX_LowMorale].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- When hit, inflict 1 Tangling on the attacker (3 times per Skill)\n- On Skill Use, if the main target has the earliest Deployment Order, Clash Power +1
   PL: - Niskie morale\n- Po przyjęciu ciosu nakłada na atakującego Zaplątanie 1 (3 razy na umiejętność)\n- Jeśli przy użyciu umiejętności główny cel ma najwcześniejszą pozycję w składzie, siła starcia +1
78. [Słowo kluczowe [BlackYarnEX_Panic] — nazwa] 자식 잃은 것
   źródło: BattleKeywords_Mirror8.json :: dataList[id=BlackYarnEX_Panic].name
   kontekst: identyfikator tagu w tekstach: `[BlackYarnEX_Panic]`
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Słowo kluczowe [BlackYarnEX_Panic] — opis] - 패닉\n- 모든 공격의 대상을 편성 순서가 가장 빠른 인격으로 지정\n- 스킬 사용 시 메인 타겟이 편성 순서가 가장 빠른 인격이면, 합 위력 +3\n- 전투 시작 시 스킬의 모든 코인이 [파괴 불가 코인]으로 변경됨\n- 피격 시 공격자에게 엉킴 1 부여 (스킬당 6회)
   źródło: BattleKeywords_Mirror8.json :: dataList[id=BlackYarnEX_Panic].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- All Attacks target the Identity with the earliest Deployment Order\n- On Skill Use, if the main target has the earliest Deployment Order, Clash Power +3\n- Combat Start: Convert all Skill Coins into [Unbreakable Coin]s\n- When hit, inflict 1 Tangling on the attacker (6 times per Skill)
   PL: - Panika\n- Wszystkie ataki celują w Tożsamość o najwcześniejszej pozycji w składzie\n- Jeśli przy użyciu umiejętności głównym celem jest Tożsamość o najwcześniejszej pozycji w składzie, siła starcia +3\n- Na początku walki wszystkie monety umiejętności zmieniają się w [Niezniszczalne Monety]\n- Po przyjęciu ciosu nakłada na atakującego Zaplątanie 1 (6 razy na umiejętność)

## Statusy i efekty bojowe — BuffAbilities
- plik gry: `BuffAbilities.json`

80. [Status [Heishou10516] — opis] 흑수 - 사 필두 뫼르소 : 기본 스킬 최종 위력 +2, <H사> 소속 아군 인격에게 존명을 명령했으면, 피해량 증가 2 부여, <H사> 소속 아군 인격이 대기 해제 또는 복귀했으면, 피해량 증가 2 부여
   źródło: BuffAbilities.json :: dataList[id=Heishou10516].desc
   limit: do 310 znaków
   EN: Heishou Pack - Si Branch Adept Meursault: Base Skill Final Power +2; when bestowing Exalted Command on an allied <H Corp.> Identity, apply 2 Damage Up; when an allied <H Corp.> Identity Substitutes in or Returns to the field, apply 2 Damage Up
   PL: Przodownik Gałęzi Si Heishou - Meursault: moc końcowa podstawowych umiejętności +2; wydając rozkaz Wedle Rozkazu sojuszniczej Tożsamości <H Corp.>, nakłada Wzrost Obrażeń 2; gdy sojusznicza Tożsamość <H Corp.> wejdzie z rezerwy lub wróci, nakłada Wzrost Obrażeń 2

## Statusy i efekty bojowe — Bufs-cultivation-re
- plik gry: `Bufs-cultivation-re.json`

81. [Status [CrazyWeiBokGak] — nazwa] 광폭화
   źródło: Bufs-cultivation-re.json :: dataList[id=CrazyWeiBokGak].name
   kontekst: identyfikator statusu w tekstach: `[CrazyWeiBokGak]`
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
82. [Status [CrazyWeiBokGak] — opis] - 공격 레벨 10 감소\n- 턴 종료 시 각력【오】 효과로 방어 레벨을 얻지 않고, 공격 레벨 증가를 각력【오】 수치 만큼 얻음
   źródło: Bufs-cultivation-re.json :: dataList[id=CrazyWeiBokGak].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [Status [CrazyWeiBokGak] — tekst klimatyczny] “…아가씨를 해하려는 모든 것들을… 짓밟아 죽이리…”
   źródło: Bufs-cultivation-re.json :: dataList[id=CrazyWeiBokGak].flavor
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
84. [Status [SnakePoisonJinBokGak] — nazwa] 퍼지는 뱀 독
   źródło: Bufs-cultivation-re.json :: dataList[id=SnakePoisonJinBokGak].name
   kontekst: identyfikator statusu w tekstach: `[SnakePoisonJinBokGak]`
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
85. [Status [SnakePoisonJinBokGak] — opis] - 공격 레벨 3 감소\n- 방어 레벨 3 감소\n- 합 진행 시 최대 체력의 1%만큼 피해를 받음
   źródło: Bufs-cultivation-re.json :: dataList[id=SnakePoisonJinBokGak].desc
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs-cultivation
- plik gry: `Bufs-cultivation.json`

86. [Status [DrunkAwakening] — opis] - 최댓값: 1\n- 이 효과를 지니는 동안 공격 스킬의 최종 위력 4 증가, 받는 피해량 30% 증가\n- 출혈 위력 부여 코인 적중 시 추가로 출혈을 2 부여함 (턴 당 최대 10)\n- 자신에게 호흡이 있으면 크리티컬 피해량 +50%\n- 턴 종료시 소멸
   źródło: Bufs-cultivation.json :: dataList[id=DrunkAwakening].desc
   (powtórzenie elementu 26 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
87. [Status [StudyStatSinclair_A] — opis] - 매 턴 정신력 3 회복\n- 속도 최소값, 최대값 1 증가\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가\n- 출혈을 얻지 않음
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_A].desc
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
88. [Status [StudyStatSinclair_B] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가,\n- 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가\n- 출혈을 얻지 않음
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_B].desc
   (powtórzenie elementu 28 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
89. [Status [StudyStatSinclair_C] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 3 증가\n- 방어 레벨 3 증가\n- 출혈을 얻지 않음
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_C].desc
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
90. [Status [StudyStatSinclair_D] — opis] - 매 턴 정신력 10 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 4 증가\n- 방어 레벨 4 증가\n- 출혈을 얻지 않음
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_D].desc
   (powtórzenie elementu 30 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
91. [Status [StudyStatSinclair_E] — opis] - 매 턴 정신력 15 회복\n- 속도 최소값, 최대값 2 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 기본 스킬 코인 위력 1 증가\n- 공격 레벨 5 증가\n- 방어 레벨 5 증가\n- 출혈을 얻지 않음
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_E].desc
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
92. [Status [CrazyWei] — opis] - 공격 레벨 15 감소\n- 방어 레벨 15 감소\n\n- 턴 종료 시 각력【오】 효과로 방어 레벨을 얻지 않고, 공격 레벨 증가를 각력【오】 수치 만큼 얻음
   źródło: Bufs-cultivation.json :: dataList[id=CrazyWei].desc
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
93. [Status [SnakePoisonJin] — opis] - 공격 레벨 7 감소\n- 방어 레벨 7 감소\n- 합 진행 시 최대 체력의 1%만큼 피해를 받음
   źródło: Bufs-cultivation.json :: dataList[id=SnakePoisonJin].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs
- plik gry: `Bufs.json`

94. [Status [BurstPoison] — opis] - 기본값 : 5\n- 주살\n- 대상에게 크리티컬 피해를 받아 파열이 발동될 때, 1 감소\n- 버프 효과에 의해 감소할 때, 공격 레벨 감소 1 또는 방어 레벨 감소 1 얻음 (턴당 최대 3회)\n- 버프 효과에 의해 감소할 때, 수치가 0이면, (파열 위력)만큼 탐식 피해를 받음\n※ 이 효과는 갱신되지 않음.
   źródło: Bufs.json :: dataList[id=BurstPoison].desc
   (powtórzenie elementu 34 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
95. [Status [HeishouComboCountHonglu] — opis] - 최댓값 : 11\n- 연계를 진행한 흑수에 따라 홍원 군주 홍루가 강화되며, 강화 효과는 중첩됨
   źródło: Bufs.json :: dataList[id=HeishouComboCountHonglu].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 11\n- Empowers The Lord of Hongyuan Hong Lu based on which Heishou he activated combo with
   PL: - Maks. wartość: 11\n- Władca Hongyuan Hong Lu wzmacnia się zależnie od Heishou z połączonej akcji; wzmocnienia się kumulują
96. [Status [SnakeHeatMeursault] — nazwa] 패사암야[伯巳暗夜]
   źródło: Bufs.json :: dataList[id=SnakeHeatMeursault].name
   kontekst: identyfikator statusu w tekstach: `[SnakeHeatMeursault]`
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
97. [Status [SnakeHeatMeursault] — opis] - 최댓값 : 20\n- 수치 10당 공격 레벨 +1\n- 턴당 최대 10까지 얻을 수 있음
   źródło: Bufs.json :: dataList[id=SnakeHeatMeursault].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
98. [Status [SnakePoison] — nazwa] 뱀 독
   źródło: Bufs.json :: dataList[id=SnakePoison].name
   kontekst: identyfikator statusu w tekstach: `[SnakePoison]`
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
99. [Status [SnakePoison] — opis] - 최댓값 : 2\n- 합 위력 -1\n- 공격 레벨 -1\n- 방어 레벨 -1\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=SnakePoison].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
100. [Status [YesdragonBlood] — nazwa] 오혈루
   źródło: Bufs.json :: dataList[id=YesdragonBlood].name
   kontekst: identyfikator statusu w tekstach: `[YesdragonBlood]`
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
101. [Status [YesdragonBlood] — opis] - 최댓값 : 10\n- 파열 위력 또는 횟수를 부여하는 기본 스킬로 받는 피해량 +(수치)%\n- 턴 종료 시 1 감소
   źródło: Bufs.json :: dataList[id=YesdragonBlood].desc
   (powtórzenie elementu 41 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
102. [Status [YesdragonHarpoon] — nazwa] 매화첨-춘[埋花櫼-春]
   źródło: Bufs.json :: dataList[id=YesdragonHarpoon].name
   kontekst: identyfikator statusu w tekstach: `[YesdragonHarpoon]`
   (powtórzenie elementu 42 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
103. [Status [YesdragonHarpoon] — opis] - 최댓값 : 1\n- 자신의 조작 패널에서 가장 왼쪽 기본 공격 스킬의 코인이 파괴 불가 코인이 됨\n- 턴 시작 시 공격 레벨 증가 3, 방어 레벨 감소 3 얻음\n- 사망, 퇴각 시 제거됨\n\n- 이번 턴에 체력이 1 미만으로 감소하는 피해를 받으면, 해당 턴 동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함\n이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 '오혈읍루' E.G.O의 각성 스킬을 사용함. 해당 스킬 종료 시 매화첨-춘 제거\n\n- 턴 종료 시 체력이 1 미만으로 감소하는 피해를 받은 경우, 다음 턴에 속도에 따라 '오혈읍루' E.G.O의 각성 스킬 사용
   źródło: Bufs.json :: dataList[id=YesdragonHarpoon].desc
   (powtórzenie elementu 43 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
104. [Status [YesdragonEnhance] — nazwa] 용취[龍取]
   źródło: Bufs.json :: dataList[id=YesdragonEnhance].name
   kontekst: identyfikator statusu w tekstach: `[YesdragonEnhance]`
   (powtórzenie elementu 44 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
105. [Status [YesdragonEnhance] — opis] - 최댓값 : 2\n- 수치당 받는 피해 -5%\n\n- 자신이 <동부> 인격이면서 <보필하는 자> 인격이면,\n· 기본 공격 스킬의 최종 위력 +1\n· 수치가 2면, 기본 공격 스킬의 가하는 피해량 +20%\n\n- 자신이 <동부> 인격이면서 <통치하는 자> 인격이면,\n· 기본 공격 스킬 사용시 자신의 호흡 횟수 1 증가\n· 기본 공격 스킬의 최종 위력 +(수치)\n· 3스킬 사용시 메인 타겟의 부정적인 효과 2개당, 최종 위력 +(수치) (최대 4)
   źródło: Bufs.json :: dataList[id=YesdragonEnhance].desc
   (powtórzenie elementu 45 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Status [YesdragonEnhanceHead] — nazwa] 혈혈단신-군[孑孑單身-君]
   źródło: Bufs.json :: dataList[id=YesdragonEnhanceHead].name
   kontekst: identyfikator statusu w tekstach: `[YesdragonEnhanceHead]`
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
107. [Status [YesdragonEnhanceHead] — opis] - 최댓값 : 1\n- 체력이 1 미만으로 감소하는 피해를 받으면, 해당 턴동안 체력이 1 미만으로 감소하지 않고, 피해로 인한 흐트러짐 상태를 해제함 (전투당 1회)\n· 이후 해당 턴 동안 피해로 인해 흐트러지거나 사망하지 않고, 해당 턴의 마지막 순서에 '오혈읍루' E.G.O의 각성 스킬을 사용함\n· 해당 스킬 종료시 최대 체력의 60%만큼 체력 회복한 뒤, 적우[積雨]를 얻음\n· 홍루인 경우, 오혈읍루 - 종으로 발동하고, 해당 스킬 종료 시 매화첨 제거\n· 싱클레어인 경우, 해당 스킬 종료시 불허 제거\n· 이스마엘인 경우, 해당 스킬 종료시 매화첨-춘 제거\n· 자신에게 매화첨, 매화첨-춘이 있는 경우, 이 효과가 먼저 발동됨.\n· 이 효과로 발동된 E.G.O는 E.G.O 자원을 소모하지 않음.\n\n- 오혈읍루 E.G.O에 아래 효과 적용\n· 피해량 +30%\n· 공격 시작 전 해당 스킬 공격 가중치보다 낮은 공격 대상 1당 피해량 +10%
   źródło: Bufs.json :: dataList[id=YesdragonEnhanceHead].desc
   limit: do 1350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- When this unit takes damage that brings its HP below 1, this unit's HP does not drop below 1 for the turn and recover from Stagger due to damage (once per Encounter)\n  · For the rest of the turn, this unit cannot be Staggered or defeated due to damage; then, use the Awakening Skill of the "Tears of the Tarnished Blood" E.G.O at the very end of that turn\n  · At its Skill End, heal 60% HP, then gain Gathering Rain [積雨]\n  · For Hong Lu, activate as "Tears of the Tarnished Blood - The End"; then, at its Skill End, remove Flower-burying Wedge\n  · For Sinclair, at its Skill End, remove Denial\n  · For Ishmael, at its Skill End, remove Flower-burying Wedge - Spring\n  · If this unit has Flower-burying Wedge - Spring or Flower-burying Wedge, this effect takes precedence.\n  · E.G.O activated due to this effect does not consume E.G.O resources.\n\n- Apply the following on the Tears of the Tarnished Blood E.G.O\n  · Deal +30% damage\n  · Before Attack: Deal +10% damage for every excess Atk Weight beyond the # of actual targets (in Focused Encounters, Parts)
   PL: - Maks. wartość: 1\n- Po otrzymaniu obrażeń, które sprowadziłyby HP poniżej 1, HP do końca tury nie spada poniżej 1, a przełamanie wywołane obrażeniami zostaje usunięte (1 raz na walkę)\n· Do końca tej tury obrażenia nie przełamują ani nie zabijają tej jednostki, a na końcu kolejności tej tury używa umiejętności przebudzenia E.G.O ‘Łzy Skażonej Krwi’\n· Po jej zakończeniu odzyskuje 60% maks. HP i zyskuje Zbierający się deszcz\n· U Hong Lu aktywuje się jako Łzy Skażonej Krwi - Koniec, a po tej umiejętności znika Klin Grzebiący Kwiaty\n· U Sinclaira po tej umiejętności znika Odmowa\n· U Ishmael po tej umiejętności znika Klin Grzebiący Kwiaty - Wiosna\n· Jeśli ma Klin Grzebiący Kwiaty lub Klin Grzebiący Kwiaty - Wiosna, ten efekt działa jako pierwszy.\n· E.G.O aktywowane tym efektem nie zużywa zasobów E.G.O.\n\n- E.G.O Łzy Skażonej Krwi zyskuje:\n· Obrażenia +30%\n· Przed atakiem obrażenia +10% za każdy cel mniej niż waga ataku tej umiejętności
108. [Status [YesdragonBloodAlly] — nazwa] 적우[積雨]
   źródło: Bufs.json :: dataList[id=YesdragonBloodAlly].name
   kontekst: identyfikator statusu w tekstach: `[YesdragonBloodAlly]`
   (powtórzenie elementu 48 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
109. [Status [YesdragonBloodAlly] — opis] - 최댓값 : 1\n- 기본 공격 스킬 적중 시 오혈루 1 부여 (턴 당 10회)
   źródło: Bufs.json :: dataList[id=YesdragonBloodAlly].desc
   (powtórzenie elementu 49 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [Status [DrunkAwakeningAlly] — nazwa] 정신 각성[취기]
   źródło: Bufs.json :: dataList[id=DrunkAwakeningAlly].name
   kontekst: identyfikator statusu w tekstach: `[DrunkAwakeningAlly]`
   (powtórzenie elementu 50 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Status [DrunkAwakeningAlly] — opis] - 메인 타겟에게 기본 공격 스킬로 가하는 크리티컬 피해량 +20%
   źródło: Bufs.json :: dataList[id=DrunkAwakeningAlly].desc
   (powtórzenie elementu 51 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
112. [Status [DrunkAwakeningAlly] — tekst klimatyczny] 취기에 모든 것이 흔들려 보여도 떨어지던 딸아이만큼은 늘 선명하구나.
   źródło: Bufs.json :: dataList[id=DrunkAwakeningAlly].flavor
   (powtórzenie elementu 52 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
113. [Status [SamjaeGeombeop] — nazwa] 낭랑검법
   źródło: Bufs.json :: dataList[id=SamjaeGeombeop].name
   kontekst: identyfikator statusu w tekstach: `[SamjaeGeombeop]`
   (powtórzenie elementu 53 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [Status [SamjaeGeombeop] — opis] - 공격 레벨 +2\n- 기본 스킬의 피해량 +(60/코인 수)% (소수점 버림)\n- 턴 종료 시 소멸
   źródło: Bufs.json :: dataList[id=SamjaeGeombeop].desc
   (powtórzenie elementu 54 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
115. [Status [SipOfAlcoholAlly] — nazwa] 한 모금(眞)
   źródło: Bufs.json :: dataList[id=SipOfAlcoholAlly].name
   kontekst: identyfikator statusu w tekstach: `[SipOfAlcoholAlly]`
   (powtórzenie elementu 55 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
116. [Status [SipOfAlcoholAlly] — opis] - 최댓값: 12\n- 이 효과의 수치가 증가할 때, 자신의 호흡 횟수 1 증가\n- 전투 종료 시 (수치/2)만큼 자신의 호흡 횟수 증가 (최대 4, 소수점 버림)\n- 턴 종료 시 다음 턴에 (수치/2)만큼 신속 얻음 (최대 3, 소수점 버림)\n- 턴 종료 시 수치 1당, 자신의 체력을 최대 체력의 1% 회복 (최대 8%)
   źródło: Bufs.json :: dataList[id=SipOfAlcoholAlly].desc
   (powtórzenie elementu 56 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
117. [Status [Paju] — nazwa] 파주
   źródło: Bufs.json :: dataList[id=Paju].name
   kontekst: identyfikator statusu w tekstach: `[Paju]`
   (powtórzenie elementu 57 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Status [Paju] — opis] - 파열 효과로 받는 피해량 +10%\n- 파열 인격 또는 호흡 인격에게 받는 피해량 +10%\n- 턴 종료 시 소멸
   źródło: Bufs.json :: dataList[id=Paju].desc
   (powtórzenie elementu 58 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
119. [Status [Hoegwangbanjo] — nazwa] 낭랑[浪浪]
   źródło: Bufs.json :: dataList[id=Hoegwangbanjo].name
   kontekst: identyfikator statusu w tekstach: `[Hoegwangbanjo]`
   (powtórzenie elementu 59 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [Status [Hoegwangbanjo] — opis] - ‘취수낭랑’ 사용 시 해당 스킬의 공격 종료 시까지 자신의 체력이 10 미만으로 내려가지 않음
   źródło: Bufs.json :: dataList[id=Hoegwangbanjo].desc
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs_Mirror8
- plik gry: `Bufs_Mirror8.json`

121. [Status [SoundOfStorm] — opis] - 최댓값: 3\n- 수치 1당 코인 위력 +1, 적에게 가하는 기본 스킬 피해량 +15%\n- 와일드헌트 히스클리프가 퇴각 및 사망했으면, 소멸
   źródło: Bufs_Mirror8.json :: dataList[id=SoundOfStorm].desc
   (powtórzenie elementu 61 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Status [YesDragonGift] — nazwa] 매화첨
   źródło: Bufs_Mirror8.json :: dataList[id=YesDragonGift].name
   kontekst: identyfikator statusu w tekstach: `[YesDragonGift]`
   (powtórzenie elementu 62 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
123. [Status [YesDragonGift] — opis] - 최댓값: 1\n- 자신의 조작 패널에서 가장 왼쪽의 기본 공격 스킬이 파괴 불가 코인이 됨\n- 턴 시작 시 공격 레벨 증가 6, 방어 레벨 감소 6 얻음\n- 사망, 퇴각 시 제거됨
   źródło: Bufs_Mirror8.json :: dataList[id=YesDragonGift].desc
   (powtórzenie elementu 63 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
124. [Status [YesDragonHostility] — nazwa] 역린
   źródło: Bufs_Mirror8.json :: dataList[id=YesDragonHostility].name
   kontekst: identyfikator statusu w tekstach: `[YesDragonHostility]`
   (powtórzenie elementu 64 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
125. [Status [YesDragonHostility] — opis] - 최댓값: 1\n- 최종 위력 +1\n- 이 효과 보유 시, 보호 1 얻음
   źródło: Bufs_Mirror8.json :: dataList[id=YesDragonHostility].desc
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
126. [Status [RailWayTwoGift] — nazwa] 순환
   źródło: Bufs_Mirror8.json :: dataList[id=RailWayTwoGift].name
   kontekst: identyfikator statusu w tekstach: `[RailWayTwoGift]`
   (powtórzenie elementu 66 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
127. [Status [RailWayTwoGift] — opis] 최댓값: 15\n현재 적용 중인 효과\n{0}
   źródło: Bufs_Mirror8.json :: dataList[id=RailWayTwoGift].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Max Stack: 15\nCurrently Active:\n{0}
   PL: Maks. wartość: 15\nAktywne efekty\n{0}
128. [Status [AlriuneGift] — nazwa] 분홍빛 꽃의 잔향
   źródło: Bufs_Mirror8.json :: dataList[id=AlriuneGift].name
   kontekst: identyfikator statusu w tekstach: `[AlriuneGift]`
   (powtórzenie elementu 68 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
129. [Status [AlriuneGift] — opis] - 최댓값: 1\n- 침잠 피해와 진동 폭발로 받는 체력 피해, 흐트러짐 피해 +10%
   źródło: Bufs_Mirror8.json :: dataList[id=AlriuneGift].desc
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
130. [Status [FlowerLaurelWreathMirror] — nazwa] 속죄의 월계관
   źródło: Bufs_Mirror8.json :: dataList[id=FlowerLaurelWreathMirror].name
   kontekst: identyfikator statusu w tekstach: `[FlowerLaurelWreathMirror]`
   (powtórzenie elementu 70 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
131. [Status [FlowerLaurelWreathMirror] — opis] - 자신의 흐트러짐 선 모두 제거\n- 합 위력 +2\n- 침잠으로 받는 정신 피해 -50% (소수점 버림)\n- 턴 종료시 정신력 10 회복, 다음 턴에 신속 5 얻음\n- <color=#ff6000><mark color=#ff000040><b><u>합 승리시 본인과 조력자를 포함한 모든 아군의 정신력 5 회복</color></mark></b></u>\n- 웨이브 변경 시 제거됨
   źródło: Bufs_Mirror8.json :: dataList[id=FlowerLaurelWreathMirror].desc
   (powtórzenie elementu 71 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Status [FlowerLaurelWreathMirror] — tekst klimatyczny] 죄를 고하는 그 모습, 꽃향기 아래에서 피어나라
   źródło: Bufs_Mirror8.json :: dataList[id=FlowerLaurelWreathMirror].flavor
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
133. [Status [AlriuneSillageMirror] — nazwa] 잔향
   źródło: Bufs_Mirror8.json :: dataList[id=AlriuneSillageMirror].name
   kontekst: identyfikator statusu w tekstach: `[AlriuneSillageMirror]`
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
134. [Status [AlriuneSillageMirror] — opis] - 최댓값 : 30\n- 턴 종료 시 수치만큼 정신력 피해\n- 침잠 피해를 받으면, 수치 1 증가\n- 진동 폭발시, 자신을 제외한 무작위 아군 3명에게 잔향 1 ~ 2 부여\n- 수치가 최대면 진동을 2 얻고 진동 폭발, 자신의 침잠만큼 우울 피해를 받고 잔향 소멸. 이번 턴 동안 잔향을 얻을 수 없음\n- 사망 시, 아군에게 자신의 잔향을 수치의 절반만큼 무작위로 나눠서 부여 (소수점 버림)\n- 웨이브 변경 시 제거됨
   źródło: Bufs_Mirror8.json :: dataList[id=AlriuneSillageMirror].desc
   (powtórzenie elementu 74 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Status [AlriuneSillageMirror] — tekst klimatyczny] 향기는 그리움을. 그리움은 사무침을.
   źródło: Bufs_Mirror8.json :: dataList[id=AlriuneSillageMirror].flavor
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Status [BlackYarnEX_LowMorale] — nazwa] 자식 잃은 것
   źródło: Bufs_Mirror8.json :: dataList[id=BlackYarnEX_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[BlackYarnEX_LowMorale]`
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Status [BlackYarnEX_LowMorale] — opis] - 사기 저하\n- 피격 시 공격자에게 엉킴 1 부여 (스킬당 3회)\n- 스킬 사용 시 메인 타겟이 편성 순서가 가장 빠르면, 합 위력 +1
   źródło: Bufs_Mirror8.json :: dataList[id=BlackYarnEX_LowMorale].desc
   (powtórzenie elementu 77 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
138. [Status [BlackYarnEX_Panic] — nazwa] 자식 잃은 것
   źródło: Bufs_Mirror8.json :: dataList[id=BlackYarnEX_Panic].name
   kontekst: identyfikator statusu w tekstach: `[BlackYarnEX_Panic]`
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
139. [Status [BlackYarnEX_Panic] — opis] - 패닉\n- 모든 공격의 대상을 편성 순서가 가장 빠른 인격으로 지정\n- 스킬 사용 시 메인 타겟이 편성 순서가 가장 빠른 인격이면, 합 위력 +3\n- 전투 시작 시 스킬의 모든 코인이 [파괴 불가 코인]으로 변경됨\n- 피격 시 공격자에게 엉킴 1 부여 (스킬당 6회)
   źródło: Bufs_Mirror8.json :: dataList[id=BlackYarnEX_Panic].desc
   (powtórzenie elementu 79 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Poczytalność i Panika: PanicInfo-Mirror8
- plik gry: `PanicInfo-Mirror8.json`

140. [Poczytalność i Panika [1128] — nazwa Paniki] 자식 잃은 것
   źródło: PanicInfo-Mirror8.json :: dataList[id=1128].panicName
   (powtórzenie elementu 76 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
141. [Poczytalność i Panika [1128] — efekt niskiego morale] - 피격 시 공격자에게 엉킴 1 부여 (스킬당 3회)\n- 스킬 사용 시 메인 타겟이 편성 순서가 가장 빠르면, 합 위력 +1
   źródło: PanicInfo-Mirror8.json :: dataList[id=1128].lowMoraleDescription
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When hit, inflict 1 Tangling on the attacker (3 times per Skill)\n- On Skill Use, if the main target has the earliest Deployment Order, Clash Power +1
   PL: - Po przyjęciu ciosu nakłada na atakującego Zaplątanie 1 (3 razy na umiejętność)\n- Jeśli przy użyciu umiejętności główny cel ma najwcześniejszą pozycję w składzie, siła starcia +1
142. [Poczytalność i Panika [1128] — efekt Paniki] - 모든 공격의 대상을 편성 순서가 가장 빠른 인격으로 지정\n- 스킬 사용 시 메인 타겟이 편성 순서가 가장 빠른 인격이면, 합 위력 +3\n- 전투 시작 시 스킬의 모든 코인이 [파괴 불가 코인]으로 변경됨\n- 피격 시 공격자에게 엉킴 1 부여 (스킬당 6회)
   źródło: PanicInfo-Mirror8.json :: dataList[id=1128].panicDescription
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - All Attacks target the Identity with the earliest Deployment Order\n- On Skill Use, if the main target has the earliest Deployment Order, Clash Power +3\n- Combat Start: Convert all Skill Coins into [Unbreakable Coin]s\n- When hit, inflict 1 Tangling on the attacker (6 times per Skill)
   PL: - Wszystkie ataki celują w Tożsamość o najwcześniejszej pozycji w składzie\n- Jeśli przy użyciu umiejętności głównym celem jest Tożsamość o najwcześniejszej pozycji w składzie, siła starcia +3\n- Na początku walki wszystkie monety umiejętności zmieniają się w [Niezniszczalne Monety]\n- Po przyjęciu ciosu nakłada na atakującego Zaplątanie 1 (6 razy na umiejętność)
