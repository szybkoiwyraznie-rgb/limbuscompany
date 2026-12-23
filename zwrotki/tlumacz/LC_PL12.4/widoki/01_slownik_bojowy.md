# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Słowa kluczowe bitwy — BattleKeywords-BossRaid
- plik gry: `BattleKeywords-BossRaid.json` (opisy wyświetlane w dymkach pomocy podczas walki)

1. [Słowo kluczowe [FavorBuff5021AllyOne] — nazwa] 사영 [무음]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021AllyOne].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5021AllyOne]`
   limit: do 60 znaków
   EN: Shade of Reflection [Emptiness of Sound]
   PL: Odbicie [Bez Dźwięku]
2. [Słowo kluczowe [FavorBuff5021AllyOne] — opis] - 인격의 스킬 중 호흡을 얻거나 오만 속성에 해당되는 기본 스킬의 피해량 +30% (반격 포함)\n- 오만 속성 스킬을 사용했으면, 해당 스킬 등급에 해당하는 호흡 위력을 얻고, 호흡 횟수 2 증가 (턴당 2회)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021AllyOne].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Identity Base Skills that are Pride Skills or gain Poise deal +30% damage (including Counterattacks)\n- When using Pride Skills, gain (Skill's Rank) Poise Potency and +2 Poise Count (2 times per turn)
   PL: - Obrażenia podstawowych umiejętności Tożsamości, które dają Oddech lub są typu Pycha, +30% (także kontry)\n- Po użyciu umiejętności typu Pycha zyskuje moc Oddechu równą randze tej umiejętności i licznik Oddechu +2 (2 razy na turę)
3. [Słowo kluczowe [FavorBuff5021AllyTwo] — nazwa] 사영 [무형]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021AllyTwo].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5021AllyTwo]`
   limit: do 60 znaków
   EN: Shade of Reflection [Emptiness of Form]
   PL: Odbicie [Bez Kształtu]
4. [Słowo kluczowe [FavorBuff5021AllyTwo] — opis] - 인격의 스킬 중 파열, 특수 파열을 부여하거나 탐식 속성에 해당되는 기본 스킬의 피해량 +30% (반격 포함)\n- 인격의 공격 스킬 종료 시 적의 파열 횟수가 3 미만이면, 파열 횟수 3 증가 (턴당 2회)\n- <H사> 인격이 가하는 피해량 +15%, 크리티컬 피해량 +15%
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021AllyTwo].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Identity Base Skills that are Gluttony Skills or inflict Rupture or Unique Rupture deal +30% damage (including Counterattacks)\n- At Identity's Attack Skill End, if the enemy has fewer than 3 Rupture Count, inflict +3 Rupture Count (2 times per turn)\n- Identities that have <H Corp.> Trait Keyword deal +15% damage and deal +15% damage on Critical Hit
   PL: - Obrażenia podstawowych umiejętności Tożsamości, które nakładają Rozerwanie lub specjalne Rozerwanie albo są typu Obżarstwo, +30% (także kontry)\n- Jeśli po umiejętności ataku Tożsamości licznik Rozerwania wroga jest poniżej 3, rośnie o 3 (2 razy na turę)\n- Tożsamości <H Corp.> zadają obrażenia +15% i obrażenia krytyczne +15%
5. [Słowo kluczowe [FavorBuff5021Hard] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021Hard].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5021Hard]`
   limit: do 40 znaków
   EN: Tribulation
   PL: Trudy
6. [Słowo kluczowe [FavorBuff5021Hard] — opis] - 최대 체력 +25%\n- 출혈 위력/출혈 횟수/파열 위력/파열 횟수 부여량 +1
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021Hard].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max HP +25%\n- Inflict +1 more Bleed Potency/Count and Rupture Potency/Count
   PL: - Maks. HP +25%\n- Nakładana moc i licznik Krwawienia oraz Rozerwania +1
7. [Słowo kluczowe [FavorBuff5021HardTwo] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021HardTwo].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5021HardTwo]`
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
8. [Słowo kluczowe [FavorBuff5021HardTwo] — opis] - 최대 체력 +25%\n- 출혈 위력/출혈 횟수 부여량 +1\n- [2페이즈 전용 효과]\n· 턴 시작시 호흡 위력 5, 호흡 횟수 3 얻음\n· '취고(醉靠)' 스킬로 얻는 보호막 300 증가
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021HardTwo].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max HP +25%\n- Inflict +1 more Bleed Potency/Count\n- [Phase 2 Exclusive Effect]\n  · Turn Start: Gain 5 Poise Potency and +3 Poise Count\n  · Gain 300 more Shield from the "Intoxicated Leaning (醉靠)" Skill
   PL: - Maks. HP +25%\n- Nakładana moc i licznik Krwawienia +1\n- [Efekt tylko w 2. fazie]\n· Na początku tury zyskuje Oddech (moc 5, licznik 3)\n· Tarcza z umiejętności ‘Pijackie oparcie’ większa o 300
9. [Słowo kluczowe [FavorBuff5021AllyOneForUI] — nazwa] 사영 [무음]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021AllyOneForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5021AllyOneForUI]`
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
10. [Słowo kluczowe [FavorBuff5021AllyOneForUI] — opis] - 인격의 스킬 중 <color=#f8c200>호흡</color>을 얻거나 <color=#f8c200>오만</color> 속성에 해당되는 기본 스킬의 피해량 +30% (반격 포함)\n- <color=#f8c200>오만</color> 속성 스킬을 사용했으면, 해당 스킬 등급에 해당하는 <color=#f8c200>호흡 위력을 얻고, 호흡 횟수 2 증가</color> (턴당 2회)
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021AllyOneForUI].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - Identity Base Skills that are <color=#f8c200>Pride</color> Skills or gain <color=#f8c200>Poise</color> deal +30% damage (including Counterattacks)\n- When using <color=#f8c200>Pride</color> Skills, <color=#f8c200>gain (Skill's Rank) Poise Potency and +2 Poise Count</color> (2 times per turn)
   PL: - Obrażenia podstawowych umiejętności Tożsamości, które dają <color=#f8c200>Oddech</color> lub są typu <color=#f8c200>Pycha</color>, +30% (także kontry)\n- Po użyciu umiejętności typu <color=#f8c200>Pycha</color> <color=#f8c200>zyskuje moc Oddechu równą jej randze i licznik Oddechu +2</color> (2 razy na turę)
11. [Słowo kluczowe [FavorBuff5021AllyTwoForUI] — nazwa] 사영 [무형]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021AllyTwoForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5021AllyTwoForUI]`
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
12. [Słowo kluczowe [FavorBuff5021AllyTwoForUI] — opis] - 인격의 스킬 중 <color=#f8c200>파열, 특수 파열</color>을 부여하거나 <color=#f8c200>탐식</color> 속성에 해당되는 기본 스킬의 피해량 +30% (반격 포함)\n- 인격의 공격 스킬 종료 시 적의 파열 횟수가 3 미만이면, <color=#f8c200>파열 횟수 3 증가</color> (턴당 2회)\n- <color=#f8c200><H사></color> 인격이 가하는 피해량 +15%, 크리티컬 피해량 +15%
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021AllyTwoForUI].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: <color=#f8c200>, </color>, \n
   EN: - Identity Base Skills that are <color=#f8c200>Gluttony</color> Skills or inflict <color=#f8c200>Rupture or Unique Rupture</color> deal +30% damage (including Counterattacks)\n- At Identity's Attack Skill End, if the enemy has fewer than 3 Rupture Count, <color=#f8c200>inflict +3 Rupture Count</color> (2 times per turn)\n- Identities that have <color=#f8c200><H Corp.> Trait Keyword</color> deal +15% damage and deal +15% damage on Critical Hit
   PL: - Obrażenia podstawowych umiejętności Tożsamości, które nakładają <color=#f8c200>Rozerwanie lub specjalne Rozerwanie</color> albo są typu <color=#f8c200>Obżarstwo</color>, +30% (także kontry)\n- Jeśli po umiejętności ataku Tożsamości licznik Rozerwania wroga jest poniżej 3, <color=#f8c200>licznik Rozerwania +3</color> (2 razy na turę)\n- Tożsamości <color=#f8c200><H Corp.></color> zadają obrażenia +15% i obrażenia krytyczne +15%
13. [Słowo kluczowe [FavorBuff5021HardForUI] — nazwa] 고난
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021HardForUI].name
   kontekst: identyfikator tagu w tekstach: `[FavorBuff5021HardForUI]`
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
14. [Słowo kluczowe [FavorBuff5021HardForUI] — opis] - <color=#ff0000>최대 체력</color> +25%\n- [1페이즈 전용 효과]\n- <color=#ff0000>출혈 위력/출혈 횟수/파열 위력/파열 횟수</color> 부여량 +1\n- [2페이즈 전용 효과]\n- <color=#ff0000>출혈 위력/출혈 횟수</color> 부여량 +1\n· 턴 시작시 <color=#ff0000>호흡 위력 5, 호흡 횟수 3</color> 얻음\n· '취고(醉靠)' 스킬로 얻는 <color=#ff0000>보호막 300 증가</color>
   źródło: BattleKeywords-BossRaid.json :: dataList[id=FavorBuff5021HardForUI].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: <color=#ff0000>, </color>, \n
   EN: - <color=#ff0000>Max HP</color> +25%\n- [Phase 1 Exclusive Effect]\n- Inflict +1 more <color=#ff0000>Bleed Potency/Count and Rupture Potency/Count</color>\n- [Phase 2 Exclusive Effect]\n- Inflict +1 more <color=#ff0000>Bleed Potency/Count</color>\n  · Turn Start: Gain <color=#ff0000>5 Poise Potency and +3 Poise Count</color>\n  · <color=#ff0000>Gain 300 more Shield</color> from the "Intoxicated Leaning (醉靠)" Skill
   PL: - <color=#ff0000>Maks. HP</color> +25%\n- [Efekt tylko w 1. fazie]\n- Nakładana <color=#ff0000>moc i licznik Krwawienia oraz Rozerwania</color> +1\n- [Efekt tylko w 2. fazie]\n- Nakładana <color=#ff0000>moc i licznik Krwawienia</color> +1\n· Na początku tury zyskuje <color=#ff0000>Oddech (moc 5, licznik 3)</color>\n· Umiejętność ‘Pijackie oparcie’ daje <color=#ff0000>Tarczę większą o 300</color>
15. [Słowo kluczowe [DrunkTeaching] — nazwa] 가르침대로
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkTeaching].name
   kontekst: identyfikator tagu w tekstach: `[DrunkTeaching]`
   limit: do 40 znaków
   EN: True to the Teachings
   PL: Jak Nauczono
16. [Słowo kluczowe [DrunkTeaching] — opis] - 최댓값: 4\n- 수치당 공격 레벨 +2, 피해량 +10%\n- 이 효과를 얻을 때 마다 정신력 10 증가
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkTeaching].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- For every Stack, Offense Level +2 and deal +10% damage\n- SP +10 every time this unit gains this effect
   PL: - Maks. wartość: 4\n- Za każdy punkt wartości poziom ataku +2, obrażenia +10%\n- Po każdym zyskaniu tego efektu Poczytalność +10
17. [Słowo kluczowe [DrunkTeaching] — tekst klimatyczny] 잘했다.
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkTeaching].flavor
   limit: do 120 znaków
   EN: Well done.
   PL: Dobra robota.
18. [Słowo kluczowe [DrunkTeacher] — nazwa] 스승
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkTeacher].name
   kontekst: identyfikator tagu w tekstach: `[DrunkTeacher]`
   limit: do 40 znaków
   EN: Master of His Pupils
   PL: Mistrz
19. [Słowo kluczowe [DrunkTeacher] — opis] - 턴 시작시 자신의 스승 수치만큼 가르침대로를 보유하지 않은 수감자에게 가르침대로 부여
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkTeacher].desc
   limit: do 170 znaków
   EN: - Turn Start: Apply ("Master of His Pupils" on self) "True to the Teachings" to Sinners that do not have "True to the Teachings"
   PL: - Na początku tury nakłada efekt Jak Nauczono, o wartości efektu Mistrz na sobie, na Grzeszników, którzy go nie mają
20. [Słowo kluczowe [DrunkTeacher] — tekst klimatyczny] 조금만 더 빨리 만났더라면… 아니, 지금 이곳에서 만났으니, 이런 술맛을 느낄 수 있는 것이겠지.
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkTeacher].flavor
   limit: do 170 znaków
   EN: Had our paths crossed but a little sooner... No. Perhaps only here, at this moment, could I have known such savor in a swig of wine.
   PL: Gdyby nasze drogi przecięły się choć trochę wcześniej… nie, skoro spotkaliśmy się tu i teraz, dlatego właśnie można poznać taki smak trunku.
21. [Słowo kluczowe [DrunkAwakeningHard] — nazwa] 정신 각성
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkAwakeningHard].name
   kontekst: identyfikator tagu w tekstach: `[DrunkAwakeningHard]`
   limit: do 40 znaków
   EN: Mental Awakening
   PL: Przebudzenie Umysłu
22. [Słowo kluczowe [DrunkAwakeningHard] — opis] - 최댓값: 1\n- 이 효과를 지니는 동안 공격 스킬의 최종 위력 4 증가\n- 출혈 위력 부여 효과가 있는 코인 적중 시 추가로 출혈을 2 부여함 (턴당 최대 10)\n- 자신에게 호흡이 있으면, 크리티컬 피해량 +50%\n- 턴 종료시 소멸
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkAwakeningHard].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- As long as this unit has this effect, Attack Skills gain 4 Final Power\n- On Hit with a Coin that inflicts Bleed Potency: Inflict +2 more Bleed On Coin Hit (max 10 per turn)\n- If this unit has Poise, deal +50% damage on Critical Hit\n- Expires at Turn End
   PL: - Maks. wartość: 1\n- Dopóki ma ten efekt, moc końcowa umiejętności ataku +4\n- Po trafieniu monetą nakładającą moc Krwawienia nakłada dodatkowo 2 Krwawienia (maks. 10 na turę)\n- Jeśli ma Oddech, obrażenia krytyczne +50%\n- Znika na koniec tury
23. [Słowo kluczowe [DrunkIntoxication] — nazwa] 취운[醉雲]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkIntoxication].name
   kontekst: identyfikator tagu w tekstach: `[DrunkIntoxication]`
   limit: do 40 znaków
   EN: Drunken Nimbus [醉雲]
   PL: Pijacka Chmura
24. [Słowo kluczowe [DrunkIntoxication] — opis] - 최댓값: 1
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkIntoxication].desc
   limit: do 120 znaków
   EN: - Max Stack: 1
   PL: - Maks. wartość: 1
25. [Słowo kluczowe [DrunkEmpty] — nazwa] 무념
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkEmpty].name
   kontekst: identyfikator tagu w tekstach: `[DrunkEmpty]`
   limit: do 40 znaków
   EN: Emptiness of Mind
   PL: Bez Myśli
26. [Słowo kluczowe [DrunkEmpty] — opis] - 최댓값: 1
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkEmpty].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Słowo kluczowe [DrunkShieldTurn] — nazwa] 호운[護雲]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkShieldTurn].name
   kontekst: identyfikator tagu w tekstach: `[DrunkShieldTurn]`
   limit: do 40 znaków
   EN: Warding Nimbus [護雲]
   PL: Chmura Strażnicza
28. [Słowo kluczowe [DrunkShieldTurn] — opis] 일정 턴 후에 취고(醉靠) 사용
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkShieldTurn].desc
   limit: do 120 znaków
   EN: Use the "Intoxicated Leaning (醉靠)" Skill after a certain number of Turns
   PL: Po określonej liczbie tur używa umiejętności ‘Pijackie oparcie’
29. [Słowo kluczowe [DrunkShieldTurn] — tekst klimatyczny] 나를 보호하는 바람을 몸에 두른다고 상상해보게. 지금까지의 경험과 단련한 무의 성과가 바람이 되어 나를 지켜주는 게야.
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkShieldTurn].flavor
   limit: do 290 znaków
   EN: Picture yourself clad in a mantle of wind—one that wards you from harm. That wind is the culmination of all you have lived through and attained in your pursuit of the art of battle. Such is the wind that shall be your shield.
   PL: Wyobraź sobie, że otula cię wiatr, który cię chroni. Wszystko, co przeżyto, i cała wyćwiczona sztuka walki stają się tym wiatrem i osłaniają cię.
30. [Słowo kluczowe [VulnerableShieldChun] — nazwa] 호운-춘[護雲-春]
   źródło: BattleKeywords-BossRaid.json :: dataList[id=VulnerableShieldChun].name
   kontekst: identyfikator tagu w tekstach: `[VulnerableShieldChun]`
   limit: do 50 znaków
   EN: Warding Nimbus - Spring [護雲-春]
   PL: Chmura Strażnicza - Wiosna
31. [Słowo kluczowe [VulnerableShieldChun] — opis] - 보호막이 있으면, 받는 피해량 증가\n- 턴 종료시 소멸
   źródło: BattleKeywords-BossRaid.json :: dataList[id=VulnerableShieldChun].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If this unit has Shield, take more damage\n- Expires at Turn End
   PL: - Jeśli ma Tarczę, otrzymuje większe obrażenia\n- Znika na koniec tury
32. [Słowo kluczowe [DrunkDrifterHard_LowMorale] — nazwa] 취수야객
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkDrifterHard_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[DrunkDrifterHard_LowMorale]`
   limit: do 50 znaków
   EN: Night Drifter of the Drunken Palm
   PL: Nocny Wędrowiec Pijanej Dłoni
33. [Słowo kluczowe [DrunkDrifterHard_LowMorale] — opis] - 사기 저하\n- 받는 피해량 +10%, 반격으로 주는 피해량 +30%
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkDrifterHard_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Take +10% damage; deal +30% damage with Counterattacks
   PL: - Niskie morale\n- Otrzymywane obrażenia +10%, obrażenia zadawane kontrą +30%
34. [Słowo kluczowe [DrunkDrifterHard_Panic] — nazwa] 취수야객
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkDrifterHard_Panic].name
   kontekst: identyfikator tagu w tekstach: `[DrunkDrifterHard_Panic]`
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Słowo kluczowe [DrunkDrifterHard_Panic] — opis] - 패닉\n- 최종 위력 1 증가, 받는 피해량 +20%, 반격으로 주는 피해량 +50%
   źródło: BattleKeywords-BossRaid.json :: dataList[id=DrunkDrifterHard_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Final Power +1; take +20% damage; deal +50% damage with Counterattacks
   PL: - Panika\n- Moc końcowa +1, otrzymywane obrażenia +20%, obrażenia zadawane kontrą +50%

## Słowa kluczowe bitwy — BattleKeywords-cultivation
- plik gry: `BattleKeywords-cultivation.json` (opisy wyświetlane w dymkach pomocy podczas walki)

36. [Słowo kluczowe [StudyStatSinclair_A] — opis] - 매 턴 정신력 3 회복\n- 속도 최소값, 최대값 1 증가\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_A].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 3 SP every turn\n- Gain 1 Min & Max Speed\n- Gain 2 Offense Levels\n- Gain 2 Defense Levels
   PL: - Co turę odzyskuje 3 pkt Poczytalności\n- Min. i maks. szybkość +1\n- Poziom ataku +2\n- Poziom obrony +2
37. [Słowo kluczowe [StudyStatSinclair_B] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가,\n- 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_B].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 5 SP every turn\n- Gain 1 Min & Max Speed\n- Gain 1 Attack Power Up and 1 Protection every turn\n- Gain 2 Offense Levels\n- Gain 2 Defense Levels
   PL: - Co turę odzyskuje 5 pkt Poczytalności\n- Min. i maks. szybkość +1,\n- Co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Poziom ataku +2\n- Poziom obrony +2
38. [Słowo kluczowe [StudyStatSinclair_C] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 3 증가\n- 방어 레벨 3 증가
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_C].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 5 SP every turn\n- Gain 1 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Gain 3 Offense Levels\n- Gain 3 Defense Levels
   PL: - Co turę odzyskuje 5 pkt Poczytalności\n- Min. i maks. szybkość +1, co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Poziom ataku +3\n- Poziom obrony +3
39. [Słowo kluczowe [StudyStatSinclair_D] — opis] - 매 턴 정신력 10 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 4 증가\n- 방어 레벨 4 증가
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_D].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 10 SP every turn\n- Gain 1 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Gain 4 Offense Levels\n- Gain 4 Defense Levels
   PL: - Co turę odzyskuje 10 pkt Poczytalności\n- Min. i maks. szybkość +1, co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Poziom ataku +4\n- Poziom obrony +4
40. [Słowo kluczowe [StudyStatSinclair_E] — opis] - 매 턴 정신력 15 회복\n- 속도 최소값, 최대값 2 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 기본 스킬 코인 위력 1 증가\n- 공격 레벨 5 증가\n- 방어 레벨 5 증가
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_E].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 15 SP every turn\n- Gain 2 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Base Skills gain 1 Coin Power\n- Gain 5 Offense Levels\n- Gain 5 Defense Levels
   PL: - Co turę odzyskuje 15 pkt Poczytalności\n- Min. i maks. szybkość +2, co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Moc monety podstawowych umiejętności +1\n- Poziom ataku +5\n- Poziom obrony +5

## Statusy i efekty bojowe — Bufs-BossRaid
- plik gry: `Bufs-BossRaid.json`

41. [Status [FavorBuff5021AllyOne] — nazwa] 사영 [무음]
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021AllyOne].name
   kontekst: identyfikator statusu w tekstach: `[FavorBuff5021AllyOne]`
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
42. [Status [FavorBuff5021AllyOne] — opis] - 인격의 스킬 중 호흡을 얻거나 오만 속성에 해당되는 기본 스킬의 피해량 +30% (반격 포함)\n- 오만 속성 스킬을 사용했으면, 해당 스킬 등급에 해당하는 호흡 위력을 얻고, 호흡 횟수 2 증가 (턴당 2회)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021AllyOne].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
43. [Status [FavorBuff5021AllyTwo] — nazwa] 사영 [무형]
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021AllyTwo].name
   kontekst: identyfikator statusu w tekstach: `[FavorBuff5021AllyTwo]`
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
44. [Status [FavorBuff5021AllyTwo] — opis] - 인격의 스킬 중 파열, 특수 파열을 부여하거나 탐식 속성에 해당되는 기본 스킬의 피해량 +30% (반격 포함)\n- 인격의 공격 스킬 종료 시 적의 파열 횟수가 3 미만이면, 파열 횟수 3 증가 (턴당 2회)\n- <H사> 인격이 가하는 피해량 +15%, 크리티컬 피해량 +15%
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021AllyTwo].desc
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
45. [Status [FavorBuff5021Hard] — nazwa] 고난
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021Hard].name
   kontekst: identyfikator statusu w tekstach: `[FavorBuff5021Hard]`
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
46. [Status [FavorBuff5021Hard] — opis] - 최대 체력 +25%\n- 출혈 위력/출혈 횟수/파열 위력/파열 횟수 부여량 +1
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021Hard].desc
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
47. [Status [FavorBuff5021HardTwo] — nazwa] 고난
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021HardTwo].name
   kontekst: identyfikator statusu w tekstach: `[FavorBuff5021HardTwo]`
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
48. [Status [FavorBuff5021HardTwo] — opis] - 최대 체력 +25%\n- 출혈 위력/출혈 횟수 부여량 +1\n- [2페이즈 전용 효과]\n· 턴 시작시 호흡 위력 5, 호흡 횟수 3 얻음\n· '취고(醉靠)' 스킬로 얻는 보호막 300 증가
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021HardTwo].desc
   (powtórzenie elementu 8 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
49. [Status [FavorBuff5021AllyOneForUI] — nazwa] 사영 [무음]
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021AllyOneForUI].name
   kontekst: identyfikator statusu w tekstach: `[FavorBuff5021AllyOneForUI]`
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Status [FavorBuff5021AllyOneForUI] — opis] - 인격의 스킬 중 <color=#f8c200>호흡</color>을 얻거나 <color=#f8c200>오만</color> 속성에 해당되는 기본 스킬의 피해량 +30% (반격 포함)\n- <color=#f8c200>오만</color> 속성 스킬을 사용했으면, 해당 스킬 등급에 해당하는 <color=#f8c200>호흡 위력을 얻고, 호흡 횟수 2 증가</color> (턴당 2회)
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021AllyOneForUI].desc
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [Status [FavorBuff5021AllyTwoForUI] — nazwa] 사영 [무형]
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021AllyTwoForUI].name
   kontekst: identyfikator statusu w tekstach: `[FavorBuff5021AllyTwoForUI]`
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
52. [Status [FavorBuff5021AllyTwoForUI] — opis] - 인격의 스킬 중 <color=#f8c200>파열, 특수 파열</color>을 부여하거나 <color=#f8c200>탐식</color> 속성에 해당되는 기본 스킬의 피해량 +30% (반격 포함)\n- 인격의 공격 스킬 종료 시 적의 파열 횟수가 3 미만이면, <color=#f8c200>파열 횟수 3 증가</color> (턴당 2회)\n- <color=#f8c200><H사></color> 인격이 가하는 피해량 +15%, 크리티컬 피해량 +15%
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021AllyTwoForUI].desc
   (powtórzenie elementu 12 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
53. [Status [FavorBuff5021HardForUI] — nazwa] 고난
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021HardForUI].name
   kontekst: identyfikator statusu w tekstach: `[FavorBuff5021HardForUI]`
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
54. [Status [FavorBuff5021HardForUI] — opis] - <color=#ff0000>최대 체력</color> +25%\n- [1페이즈 전용 효과]\n- <color=#ff0000>출혈 위력/출혈 횟수/파열 위력/파열 횟수</color> 부여량 +1\n- [2페이즈 전용 효과]\n- <color=#ff0000>출혈 위력/출혈 횟수</color> 부여량 +1\n· 턴 시작시 <color=#ff0000>호흡 위력 5, 호흡 횟수 3</color> 얻음\n· '취고(醉靠)' 스킬로 얻는 <color=#ff0000>보호막 300 증가</color>
   źródło: Bufs-BossRaid.json :: dataList[id=FavorBuff5021HardForUI].desc
   (powtórzenie elementu 14 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
55. [Status [DrunkTeaching] — nazwa] 가르침대로
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkTeaching].name
   kontekst: identyfikator statusu w tekstach: `[DrunkTeaching]`
   (powtórzenie elementu 15 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
56. [Status [DrunkTeaching] — opis] - 최댓값: 4\n- 수치당 공격 레벨 +2, 피해량 +10%\n- 이 효과를 얻을 때 마다 정신력 10 증가
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkTeaching].desc
   (powtórzenie elementu 16 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
57. [Status [DrunkTeaching] — tekst klimatyczny] 잘했다.
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkTeaching].flavor
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
58. [Status [DrunkTeacher] — nazwa] 스승
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkTeacher].name
   kontekst: identyfikator statusu w tekstach: `[DrunkTeacher]`
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
59. [Status [DrunkTeacher] — opis] - 턴 시작시 자신의 스승 수치만큼 가르침대로를 보유하지 않은 수감자에게 가르침대로 부여
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkTeacher].desc
   (powtórzenie elementu 19 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
60. [Status [DrunkTeacher] — tekst klimatyczny] 조금만 더 빨리 만났더라면… 아니, 지금 이곳에서 만났으니, 이런 술맛을 느낄 수 있는 것이겠지.
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkTeacher].flavor
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
61. [Status [DrunkAwakeningHard] — nazwa] 정신 각성
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkAwakeningHard].name
   kontekst: identyfikator statusu w tekstach: `[DrunkAwakeningHard]`
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
62. [Status [DrunkAwakeningHard] — opis] - 최댓값: 1\n- 이 효과를 지니는 동안 공격 스킬의 최종 위력 4 증가\n- 출혈 위력 부여 효과가 있는 코인 적중 시 추가로 출혈을 2 부여함 (턴당 최대 10)\n- 자신에게 호흡이 있으면, 크리티컬 피해량 +50%\n- 턴 종료시 소멸
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkAwakeningHard].desc
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
63. [Status [DrunkIntoxication] — nazwa] 취운[醉雲]
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkIntoxication].name
   kontekst: identyfikator statusu w tekstach: `[DrunkIntoxication]`
   (powtórzenie elementu 23 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
64. [Status [DrunkIntoxication] — opis] - 최댓값: 1
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkIntoxication].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
65. [Status [DrunkEmpty] — nazwa] 무념
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkEmpty].name
   kontekst: identyfikator statusu w tekstach: `[DrunkEmpty]`
   (powtórzenie elementu 25 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
66. [Status [DrunkEmpty] — opis] - 최댓값: 1
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkEmpty].desc
   (powtórzenie elementu 24 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
67. [Status [DrunkShieldTurn] — nazwa] 호운[護雲]
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkShieldTurn].name
   kontekst: identyfikator statusu w tekstach: `[DrunkShieldTurn]`
   (powtórzenie elementu 27 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Status [DrunkShieldTurn] — opis] {0}턴 후에 취고(醉靠) 사용
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkShieldTurn].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Use the "Intoxicated Leaning (醉靠)" Skill after {0} turns
   PL: Użycie ‘Pijackiego oparcia’ za: {0} tur
69. [Status [DrunkShieldTurn] — tekst klimatyczny] 나를 보호하는 바람을 몸에 두른다고 상상해보게. 지금까지의 경험과 단련한 무의 성과가 바람이 되어 나를 지켜주는 게야.
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkShieldTurn].flavor
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
70. [Status [VulnerableShieldChun] — nazwa] 호운-춘[護雲-春]
   źródło: Bufs-BossRaid.json :: dataList[id=VulnerableShieldChun].name
   kontekst: identyfikator statusu w tekstach: `[VulnerableShieldChun]`
   (powtórzenie elementu 30 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
71. [Status [VulnerableShieldChun] — opis] - 보호막이 있으면, 받는 피해량 +{0}0%\n- 턴 종료시 소멸
   źródło: Bufs-BossRaid.json :: dataList[id=VulnerableShieldChun].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - If this unit has Shield, take +{0}0% damage\n- Expires at Turn End
   PL: - Jeśli ma Tarczę, otrzymywane obrażenia +{0}0%\n- Znika na koniec tury
72. [Status [DrunkDrifterHard_LowMorale] — nazwa] 취수야객
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkDrifterHard_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[DrunkDrifterHard_LowMorale]`
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
73. [Status [DrunkDrifterHard_LowMorale] — opis] - 사기 저하\n- 받는 피해량 +10%, 반격으로 주는 피해량 +30%
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkDrifterHard_LowMorale].desc
   (powtórzenie elementu 33 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
74. [Status [DrunkDrifterHard_Panic] — nazwa] 취수야객
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkDrifterHard_Panic].name
   kontekst: identyfikator statusu w tekstach: `[DrunkDrifterHard_Panic]`
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [Status [DrunkDrifterHard_Panic] — opis] - 패닉\n- 최종 위력 1 증가, 받는 피해량 +20%, 반격으로 주는 피해량 +50%
   źródło: Bufs-BossRaid.json :: dataList[id=DrunkDrifterHard_Panic].desc
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs-cultivation
- plik gry: `Bufs-cultivation.json`

76. [Status [StudyStatSinclair_A] — opis] - 매 턴 정신력 3 회복\n- 속도 최소값, 최대값 1 증가\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_A].desc
   (powtórzenie elementu 36 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Status [StudyStatSinclair_B] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가,\n- 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_B].desc
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Status [StudyStatSinclair_C] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 3 증가\n- 방어 레벨 3 증가
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_C].desc
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Status [StudyStatSinclair_D] — opis] - 매 턴 정신력 10 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 4 증가\n- 방어 레벨 4 증가
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_D].desc
   (powtórzenie elementu 39 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
80. [Status [StudyStatSinclair_E] — opis] - 매 턴 정신력 15 회복\n- 속도 최소값, 최대값 2 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 기본 스킬 코인 위력 1 증가\n- 공격 레벨 5 증가\n- 방어 레벨 5 증가
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_E].desc
   (powtórzenie elementu 40 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Poczytalność i Panika: PanicInfo
- plik gry: `PanicInfo.json`

81. [Poczytalność i Panika [1127] — nazwa Paniki] 취수야객
   źródło: PanicInfo.json :: dataList[id=1127].panicName
   (powtórzenie elementu 32 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
82. [Poczytalność i Panika [1127] — efekt niskiego morale] 받는 피해량 +10%, 반격으로 주는 피해량 +30%
   źródło: PanicInfo.json :: dataList[id=1127].lowMoraleDescription
   limit: do 120 znaków
   EN: Take +10% damage; deal +30% damage with Counterattacks
   PL: Otrzymywane obrażenia +10%, obrażenia zadawane kontrą +30%
83. [Poczytalność i Panika [1127] — efekt Paniki] 최종 위력 1 증가, 받는 피해량 +20%, 반격으로 주는 피해량 +50%
   źródło: PanicInfo.json :: dataList[id=1127].panicDescription
   limit: do 120 znaków
   EN: Final Power +1; take +20% damage; deal +50% damage with Counterattacks
   PL: Moc końcowa +1, otrzymywane obrażenia +20%, obrażenia zadawane kontrą +50%
