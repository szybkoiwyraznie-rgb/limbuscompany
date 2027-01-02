# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika (część b) — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Słowa kluczowe bitwy — BattleKeywords-a1c7p3
- plik gry: `BattleKeywords-a1c7p3.json` (opisy wyświetlane w dymkach pomocy podczas walki)

1. [Słowo kluczowe [BloodyHand_2nd] — nazwa] 피로 물든 손 II
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodyHand_2nd].name
   kontekst: identyfikator tagu w tekstach: `[BloodyHand_2nd]`
   limit: do 40 znaków
   EN: Bloodied Hand II
   PL: Ręka Zbroczona Krwią II
2. [Słowo kluczowe [BloodyHand_2nd] — opis] - 피로 물든 손을 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 20\n- 기본값 : 10\n- 수치 6당 공격 레벨 1 증가
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodyHand_2nd].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Any effects that gain Bloodied Hand gain this effect instead\n- Max Value: 20\n- Base Value: 10\n- Gain 1 Offense Level for every 6 Stack
   PL: - Efekty dające Rękę Zbroczoną Krwią dają zamiast niej ten efekt\n- Maks. wartość: 20\n- Wartość bazowa: 10\n- Za każde 6 punktów wartości poziom ataku +1
3. [Słowo kluczowe [BloodyHand_3rd] — nazwa] 피로 물든 손 III
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodyHand_3rd].name
   kontekst: identyfikator tagu w tekstach: `[BloodyHand_3rd]`
   limit: do 40 znaków
   EN: Bloodied Hand III
   PL: Ręka Zbroczona Krwią III
4. [Słowo kluczowe [BloodyHand_3rd] — opis] - 피로 물든 손을 얻는 효과가 해당 버프를 얻는 효과로 변경됨\n- 최댓값 : 30\n- 기본값 : 20\n- 공격 위력 1 증가\n- 수치가 30이면, 자신의 스킬 적중시 파열 2, 파열 횟수 1 추가로 부여\n- 수치가 30이면, 자신의 스킬 적중시 자신과 공격 대상에게 서로 출혈 3 부여
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodyHand_3rd].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Any effects that gain Bloodied Hand gain this effect instead\n- Max Value: 30\n- Base Value: 20\n- Gain 1 Attack Power\n- At 30 Stack: On Hit with this unit's Skill, inflict additional 2 Rupture and +1 Rupture Count\n- At 30 Stack: On Hit with this unit's Skill, inflict 3 Bleed both on self and against the target
   PL: - Efekty dające Rękę Zbroczoną Krwią dają zamiast niej ten efekt\n- Maks. wartość: 30\n- Wartość bazowa: 20\n- Moc ataku +1\n- Przy wartości 30 trafienie umiejętnością nakłada dodatkowo Rozerwanie 2 (licznik +1)\n- Przy wartości 30 trafienie umiejętnością nakłada Krwawienie 3 na siebie i na cel ataku
5. [Słowo kluczowe [WornHeart] — nazwa] 닳아버린 마음
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=WornHeart].name
   kontekst: identyfikator tagu w tekstach: `[WornHeart]`
   limit: do 40 znaków
   EN: Ailing Heart
   PL: Zużyte Serce
6. [Słowo kluczowe [WornHeart] — opis] - 최대 10 스택\n- 처음부터 3을 가지고 전투 시작.\n- 턴 시작시, 수치 1당 방어 레벨 감소 1 얻음\n- 턴 시작시, 수치 2당 공격 레벨 증가 1 얻음\n- 턴 시작시, 수치가 10이면 취약 3 얻고 정신력 5 감소\n- 수치가 10이면, 자신의 공격 적중시 피해량의 40%만큼 부위와 본체 체력 회복하고 피로 물든 손을 2 얻음
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=WornHeart].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Enters Encounter with 3 Stack\n- Turn Start: gain 1 Defense Level Down for every Stack\n- Turn Start: gain 1 Offense Level Up for every 2 Stack\n- Turn Start: at 10 Stack, gain 3 Fragile and lose 5 SP\n- At 10 Stack: On Hit, heal 40% of the damage dealt to this unit's Part and Core, and gain 2 Bloodied Hand
   PL: - Maks. wartość: 10\n- Zaczyna walkę z wartością 3.\n- Na początku tury za każdy punkt wartości zyskuje Spadek Poziomu Obrony 1\n- Na początku tury za każde 2 punkty wartości zyskuje Wzrost Poziomu Ataku 1\n- Jeśli na początku tury wartość wynosi 10, zyskuje Podatność 3 i Poczytalność spada o 5\n- Przy 10 po trafieniu leczy HP części i Korpusu o 40% obrażeń, zyskuje Rękę Zbroczoną Krwią 2
7. [Słowo kluczowe [StarvingPriestTwo] — nazwa] 노쇠
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=StarvingPriestTwo].name
   kontekst: identyfikator tagu w tekstach: `[StarvingPriestTwo]`
   limit: do 40 znaków
   EN: Withered
   PL: Zgrzybiałość
8. [Słowo kluczowe [StarvingPriestTwo] — opis] - 오랫동안 피를 마시지 못했다.\n- 기본 공격 레벨 25 감소\n- 기본 방어 레벨 25 감소
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=StarvingPriestTwo].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Starved for blood for a long, long time.\n- Lose 25 Base Offense Level\n- Lose 25 Base Defense Level
   PL: - Od dawna bez kropli krwi.\n- Bazowy poziom ataku -25\n- Bazowy poziom obrony -25
9. [Słowo kluczowe [Guilt_LowMorale] — nazwa] 죄책감
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=Guilt_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Guilt_LowMorale]`
   limit: do 40 znaków
   EN: Guilt
   PL: Poczucie Winy
10. [Słowo kluczowe [Guilt_LowMorale] — opis] 턴 종료 시 다음 턴에 취약, 정신력 회복 효율 감소 1 얻음
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=Guilt_LowMorale].desc
   limit: do 120 znaków
   EN: Turn End: gain 1 Fragile and SP Heal Efficiency Down next turn
   PL: Na koniec tury zyskuje na następną turę Podatność i Mniejsze Odzyskiwanie Poczytalności 1
11. [Słowo kluczowe [Guilt_Panic] — nazwa] 죄책감
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=Guilt_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Guilt_Panic]`
   (powtórzenie elementu 9 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
12. [Słowo kluczowe [Guilt_Panic] — opis] 턴 종료 시 다음 턴에 취약, 정신력 회복 효율 감소 2 얻음
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=Guilt_Panic].desc
   limit: do 120 znaków
   EN: Turn End: gain 2 Fragile and SP Heal Efficiency Down next turn
   PL: Na koniec tury zyskuje na następną turę Podatność i Mniejsze Odzyskiwanie Poczytalności 2
13. [Słowo kluczowe [MentalIncreaseDown] — nazwa] 정신력 회복 효율 감소
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=MentalIncreaseDown].name
   kontekst: identyfikator tagu w tekstach: `[MentalIncreaseDown]`
   limit: do 40 znaków
   EN: SP Heal Efficiency Down
   PL: Mniejsze Odzyskiwanie Poczytalności
14. [Słowo kluczowe [MentalIncreaseDown] — opis] 정신력 회복 효율이 스택만큼 감소
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=MentalIncreaseDown].desc
   limit: do 120 znaków
   EN: SP Heal Efficiency decreases by the effect's Stack
   PL: Skuteczność odzyskiwania Poczytalności spada o wartość efektu
15. [Słowo kluczowe [AffectionTeddy] — nazwa] 애착
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=AffectionTeddy].name
   kontekst: identyfikator tagu w tekstach: `[AffectionTeddy]`
   limit: do 40 znaków
   EN: Attachment
   PL: Przywiązanie
16. [Słowo kluczowe [AffectionTeddy] — opis] - 최댓값 : 9\n- 공격자가 이 효과를 보유한 대상을 공격할 때, 수치만큼 합 위력 증가\n- 턴 종료 시, 1 감소
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=AffectionTeddy].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 9\n- When the Attacker attacks the target with this effect, the Attacker gains Clash Power equal to the Stack\n- Turn End: reduce by 1
   PL: - Maks. wartość: 9\n- Gdy atakujący uderza w cel z tym efektem, siła starcia rośnie o wartość efektu\n- Na koniec tury maleje o 1
17. [Słowo kluczowe [FaintMemory] — nazwa] 아련한 기억
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=FaintMemory].name
   kontekst: identyfikator tagu w tekstach: `[FaintMemory]`
   limit: do 40 znaków
   EN: Faint Memories
   PL: Mgliste Wspomnienie
18. [Słowo kluczowe [FaintMemory] — opis] - 기본값 : 10\n- 턴 시작 시, 수치만큼 방어 레벨 증가를 얻음\n- 합 패배 시, 1 감소
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=FaintMemory].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Value: 10\n- Turn Start: gain Defense Level Up equal to the Stack\n- Clash Lose: reduce by 1
   PL: - Wartość bazowa: 10\n- Na początku tury zyskuje Wzrost Poziomu Obrony o wartości efektu\n- Po przegranym starciu maleje o 1
19. [Słowo kluczowe [CursePackage] — nazwa] 저주 꾸러미
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=CursePackage].name
   kontekst: identyfikator tagu w tekstach: `[CursePackage]`
   limit: do 40 znaków
   EN: Box of Curses
   PL: Zawiniątko z Klątwą
20. [Słowo kluczowe [CursePackage] — opis] - 최댓값 : 1\n- 턴 종료시, 공격 위력 감소 1, 수비 위력 감소 1, 공격 레벨 감소 2, 방어 레벨 감소 2를 얻고 수치 1 감소
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=CursePackage].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 1\n- Turn End: gain 1 Attack Power Down, 1 Defense Power Down, 2 Offense Level Down, 2 Defense Level Down, and reduce the Stack of this effect by 1
   PL: - Maks. wartość: 1\n- Na koniec tury zyskuje Spadek Mocy Ataku 1, Spadek Mocy Obrony 1, Spadek Poziomu Ataku 2 i Spadek Poziomu Obrony 2, a wartość spada o 1
21. [Słowo kluczowe [TinyCarmilla] — nazwa] 작은 카르밀라
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=TinyCarmilla].name
   kontekst: identyfikator tagu w tekstach: `[TinyCarmilla]`
   limit: do 40 znaków
   EN: Little Carmilla
   PL: Mała Carmilla
22. [Słowo kluczowe [TinyCarmilla] — opis] - 최댓값 3\n- 작은 카르밀라를 얻을 때마다 출혈을 2 얻음\n- 턴 종료시, 출혈 횟수 2 증가\n- 턴 종료시, 3이면 대상의 최대 체력 15%만큼 고정 피해를 입히고 모든 적들의 최대 체력의 5% 회복 이후 제거됨
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=TinyCarmilla].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Gain 2 Bleed every time this unit gains Little Carmilla\n- Turn End: gain +2 Bleed Count\n- Turn End: at 3 Stack, take fixed damage equal to 15% of this unit's max HP, heal HP equal to 5% of each enemy's max HP, then this effect expires
   PL: - Maks. wartość: 3\n- Przy każdym zyskaniu Małej Carmilli zyskuje Krwawienie 2\n- Na koniec tury licznik Krwawienia +2\n- Jeśli na koniec tury wynosi 3, zadaje celowi stałe obrażenia równe 15% maks. HP i przywraca wszystkim wrogom 5% maks. HP, a następnie znika
23. [Słowo kluczowe [OneDropNutrition] — nazwa] 한 방울의 양분
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=OneDropNutrition].name
   kontekst: identyfikator tagu w tekstach: `[OneDropNutrition]`
   limit: do 40 znaków
   EN: A Drop of Nourishment
   PL: Kropla Pożywienia
24. [Słowo kluczowe [OneDropNutrition] — opis] - 최댓값: 10\n- 자신의 공격으로 체력 회복할 때, 회복한 최대 체력의 비율 10%당, 1 증가\n- 회복한 체력 비율이 표시됨
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=OneDropNutrition].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Gain 1 Stack every time this unit heals 10% of its max HP with its HP-healing Attacks\n- Shows the % of HP healed
   PL: - Maks. wartość: 10\n- Gdy własny atak leczy HP, rośnie o 1 za każde 10% maks. HP odzyskane\n- Pokazuje odsetek odzyskanego HP
25. [Słowo kluczowe [ThornNoose] — nazwa] 가시 올가미
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=ThornNoose].name
   kontekst: identyfikator tagu w tekstach: `[ThornNoose]`
   limit: do 40 znaków
   EN: Barbed Lasso
   PL: Kolczasta Pętla
26. [Słowo kluczowe [ThornNoose] — opis] - 최댓값: 3\n- 턴 종료 시 파열 2, 파열 횟수 2 증가\n- 턴 종료 시 수치가 1 이상이면, 다음 턴에 속도가 1로 고정됨.\n- 턴 종료 시 수치가 2가 되면, 20의 탐식 피해를 입음.\n- 턴 종료 시 수치가 3이 되면, 다음 턴에 강제 흐트러짐 상태가 됨.  버프 제거 및 연결된 가시 올가미 제거됨.\n- 턴 시작 시 1 증가
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=ThornNoose].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn End: gain 2 Rupture and +2 Rupture Count\n- Turn End: at 1+ Stack, fix this unit's Speed to 1.\n- Turn End: at 2 Stack, take 20 Gluttony damage.\n- Turn End: at 3 Stack, become forcibly Staggered next turn. This effect and the connected Barbed Lasso both expire.\n- Gain 1 at Turn Start
   PL: - Maks. wartość: 3\n- Na koniec tury Rozerwanie +2, licznik Rozerwania +2\n- Jeśli na koniec tury wartość wynosi co najmniej 1, w następnej turze szybkość stale wynosi 1.\n- Przy 2 na koniec tury: 20 pkt obrażeń od Obżarstwa.\n- Przy 3 na koniec tury w następnej turze popada w wymuszone przełamanie. Znika wraz z powiązaną Kolczastą Pętlą.\n- Na początku tury rośnie o 1
27. [Słowo kluczowe [SwirlingBlood] — nazwa] 일렁임【혈귀】
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=SwirlingBlood].name
   kontekst: identyfikator tagu w tekstach: `[SwirlingBlood]`
   limit: do 40 znaków
   EN: Shimmering【Bloodfiend】
   PL: Falowanie [Krwiopijca]
28. [Słowo kluczowe [SwirlingBlood] — opis] - 이 버프가 있을 때, 피해를 입으면 대상의 공격 종료 시 출혈 5를 부여함.\n- 이 버프가 있는 동안 보호막 체력은 턴 종료 시 사라지지 않음\n- 조건 만족 시, 소멸 및 패턴 변경전까지 취약을 3 얻음
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=SwirlingBlood].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - While this effect is active: when this unit takes damage, the Attacker gains 5 Bleed at Attack End.\n- While this effect is active: the Shield HP does not expire at Turn End\n- When conditions are met, gain 3 Fragile until this effect expires and this unit gains a new pattern
   PL: - Z tym efektem po otrzymaniu obrażeń i zakończeniu ataku celu nakłada Krwawienie 5.\n- Dopóki trwa ten efekt, HP Tarczy nie znika na koniec tury\n- Po spełnieniu warunku do zniknięcia i zmiany wzorca zyskuje Podatność 3
29. [Słowo kluczowe [BloodArmor] — nazwa] 경혈
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodArmor].name
   kontekst: identyfikator tagu w tekstach: `[BloodArmor]`
   limit: do 40 znaków
   EN: Hardblood
   PL: Twarda Krew
30. [Słowo kluczowe [BloodArmor] — opis] - 최댓값: 10\n- 경혈 1단계\n- 특수 스킬에 사용됨
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodArmor].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Stage 1 Hardblood\n- Used for special Skills
   PL: - Maks. wartość: 10\n- Twarda Krew, stopień 1\n- Służy umiejętnościom specjalnym
31. [Słowo kluczowe [BloodArmor_2nd] — nazwa] 경혈 II
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodArmor_2nd].name
   kontekst: identyfikator tagu w tekstach: `[BloodArmor_2nd]`
   limit: do 40 znaków
   EN: Hardblood II
   PL: Twarda Krew II
32. [Słowo kluczowe [BloodArmor_2nd] — opis] - 최댓값: 20\n- 경혈 2단계\n- 턴 시작시 수치 6당 공격 레벨 1, 방어 레벨 1 증가\n- 속도 최솟값, 최댓값 1 증가\n- 특수 스킬에 사용됨
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodArmor_2nd].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 20\n- Stage 2 Hardblood\n- Turn Start: gain 1 Offense Level and Defense Level for every 6 Stack\n- Raise Min & Max Speed values by 1\n- Used for special Skills
   PL: - Maks. wartość: 20\n- Twarda Krew, stopień 2\n- Na początku tury za każde 6 punktów wartości poziom ataku +1 i poziom obrony +1\n- Min. i maks. szybkość +1\n- Służy umiejętnościom specjalnym
33. [Słowo kluczowe [BloodArmor_3rd] — nazwa] 경혈 III
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodArmor_3rd].name
   kontekst: identyfikator tagu w tekstach: `[BloodArmor_3rd]`
   limit: do 40 znaków
   EN: Hardblood III
   PL: Twarda Krew III
34. [Słowo kluczowe [BloodArmor_3rd] — opis] - 최댓값: 30\n- 경혈 3단계\n- 턴 시작시 수치 6당 공격 레벨 2, 방어 레벨 2 증가\n- 속도 최솟값, 최댓값 2 증가\n- 특수 스킬에 사용됨
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodArmor_3rd].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 30\n- Stage 3 Hardblood\n- Turn Start: gain 2 Offense Level and Defense Level for every 6 Stack\n- Raise Min & Max Speed values by 2\n- Used for special Skills
   PL: - Maks. wartość: 30\n- Twarda Krew, stopień 3\n- Na początku tury za każde 6 punktów wartości poziom ataku +2 i poziom obrony +2\n- Min. i maks. szybkość +2\n- Służy umiejętnościom specjalnym
35. [Słowo kluczowe [Dreamy] — nazwa] 꿈결속 망설임
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=Dreamy].name
   kontekst: identyfikator tagu w tekstach: `[Dreamy]`
   limit: do 40 znaków
   EN: Dreamy Hesitation
   PL: Senne Wahanie
36. [Słowo kluczowe [Dreamy] — opis] - 기본 공격 레벨 35 감소\n- 기본 방어 레벨 35 감소
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=Dreamy].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Lose 35 Base Offense Level\n- Lose 35 Base Defense Level
   PL: - Bazowy poziom ataku -35\n- Bazowy poziom obrony -35
37. [Słowo kluczowe [BloodDinner_Common_Accumulation] — nazwa] 공용 누적 소모 혈찬
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodDinner_Common_Accumulation].name
   kontekst: identyfikator tagu w tekstach: `[BloodDinner_Common_Accumulation]`
   limit: do 40 znaków
   EN: Bloodfeast Consumed (shared)
   PL: Wspólnie Zużyta Krwawa Uczta
38. [Słowo kluczowe [BloodDinner_Common_Accumulation] — opis] 이번 전투 동안 누적 소모한 혈찬
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=BloodDinner_Common_Accumulation].desc
   limit: do 120 znaków
   EN: Total Bloodfeast consumed in this Encounter
   PL: Krwawa Uczta zużyta łącznie w tej walce
39. [Słowo kluczowe [ThirstyRose] — nazwa] 목마른 장미
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=ThirstyRose].name
   kontekst: identyfikator tagu w tekstach: `[ThirstyRose]`
   limit: do 40 znaków
   EN: Polydipsic Rose
   PL: Spragniona Róża
40. [Słowo kluczowe [ThirstyRose] — opis] - 최댓값: 5\n- 턴 종료 시 자신의 출혈 위력이 10이상일 때, 자신의 최대 체력 1%만큼 색욕 피해를 입음. (최대 30)\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=ThirstyRose].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 5\n- Turn End: at 10+ Bleed Potency, take Lust damage equal to 1% of this unit's max HP. (max 30)\n- Turn End: reduced by 1
   PL: - Maks. wartość: 5\n- Jeśli na koniec tury moc Krwawienia na sobie wynosi co najmniej 10, otrzymuje obrażenia od Żądzy równe 1% maks. HP. (maks. 30)\n- Na koniec tury maleje o 1
41. [Słowo kluczowe [RoseWedge] — nazwa] 장미 쐐기
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=RoseWedge].name
   kontekst: identyfikator tagu w tekstach: `[RoseWedge]`
   limit: do 40 znaków
   EN: Rose Wedge
   PL: Różany Klin
42. [Słowo kluczowe [RoseWedge] — opis] - 위력 최댓값 : 10\n- 횟수 최댓값 : 4\n- 출혈 피해를 10 받을 때마다, 위력 1 증가.\n- 피격시 자신에게 스킬 효과로 출혈, 특수 출혈이 부여될 때마다 출혈 2를 얻고, 공격자에게 출혈 1을 부여함. (턴 당 최대 5회)\n· 이 효과의 위력이 10이면, 위 효과 발동 시 추가로 출혈 횟수가 1 증가함.\n- 턴 종료 시 횟수 1 감소\n- 전투 종료 시 위력 10 또는 횟수 1이면, 버프가 소멸하고 (위력 x 10)만큼 색욕 피해를 받음.\n- 부여 대상이 사망하거나 버프 소멸 시 (위력 x 10)만큼 혈찬 증가, 부여 대상의 모든 아군 유닛에게 (위력 x 2)만큼 색욕 피해를 입힘 (최소 1)
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=RoseWedge].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Potency: 10\n- Max Count: 4\n- Gain 1 Potency every time this unit takes 10 Bleed damage\n- When gaining Bleed or 'Unique Bleed' from getting hit, gain 2 Bleed and inflict 1 Bleed against the Attacker. (5 times per turn)\n· At 10 Potency, gain +1 Bleed Count as well when triggering the above effect.\n- Turn End: lose 1 Count\n- Combat End: at 10 Potency or 1 Count, this effect expires, and this unit takes (Potency x 10) Lust damage.\n- If the unit inflicted with this effect dies, or when this effect expires: increase Bloodfeast by (Potency x 10), and deal (Potency x 2) Lust damage against all of its allies (min 1)
   PL: - Maks. moc: 10\n- Maks. licznik: 4\n- Za każde 10 otrzymanych obrażeń od Krwawienia moc +1.\n- Gdy po przyjęciu ciosu efekt umiejętności nakłada na jednostkę Krwawienie lub specjalne Krwawienie, zyskuje Krwawienie 2 i nakłada na atakującego Krwawienie 1. (maks. 5 razy na turę)\n· Przy mocy 10 tego efektu aktywacja dodaje jeszcze licznik Krwawienia 1.\n- Na koniec tury licznik -1\n- Jeśli na koniec walki moc wynosi 10 lub licznik 1, efekt znika i otrzymuje (moc x 10) obrażeń od Żądzy.\n- Po śmierci celu lub zniknięciu efektu Krwawa Uczta rośnie o (moc x 10), a wszystkie jednostki sojusznicze celu otrzymują (moc x 2) obrażeń od Żądzy (min. 1)
43. [Słowo kluczowe [FerrisWheel] — nazwa] 돌고도는 관람차
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=FerrisWheel].name
   kontekst: identyfikator tagu w tekstach: `[FerrisWheel]`
   limit: do 40 znaków
   EN: The Endless Wheel
   PL: Kręcący się Diabelski Młyn
44. [Słowo kluczowe [FerrisWheel] — opis] 곤돌라가 처치될 때마다 1 감소.\n이 수치가 0이고, 다음 턴에 생성될 유닛이 없으면 다음 페이즈로 넘어감.
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=FerrisWheel].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Reduced by 1 every time a Gondola is defeated.\nIf this value is at 0, and if there are no units to be spawned next turn, move on to the next phase.
   PL: Maleje o 1 po pokonaniu każdej gondoli.\nGdy wartość wynosi 0 i w następnej turze nie pojawi się żadna jednostka, następuje kolejna faza.
45. [Słowo kluczowe [StarvingDonqui] — nazwa] 굶주림과 노쇠
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=StarvingDonqui].name
   kontekst: identyfikator tagu w tekstach: `[StarvingDonqui]`
   limit: do 40 znaków
   EN: Starved and Withered
   PL: Głód i Zgrzybiałość
46. [Słowo kluczowe [StarvingDonqui] — opis] - 기본 공격 레벨 10 감소\n- 기본 방어 레벨 10 감소
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=StarvingDonqui].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Lose 10 Base Offense Level\n- Lose 10 Base Defense Level
   PL: - Bazowy poziom ataku -10\n- Bazowy poziom obrony -10
47. [Słowo kluczowe [RegainedStrength] — nazwa] 다시 도는 피의 충동
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=RegainedStrength].name
   kontekst: identyfikator tagu w tekstach: `[RegainedStrength]`
   limit: do 40 znaków
   EN: Returning Bloodlust
   PL: Powracająca Żądza Krwi
48. [Słowo kluczowe [RegainedStrength] — opis] - 최댓값: 10\n- 다시 도는 피의 충동 1단계
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=RegainedStrength].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Stage 1 Returning Bloodlust
   PL: - Maks. wartość: 10\n- Powracająca żądza krwi, stopień 1
49. [Słowo kluczowe [RegainedStrength_2nd] — nazwa] 다시 도는 피의 충동 II
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=RegainedStrength_2nd].name
   kontekst: identyfikator tagu w tekstach: `[RegainedStrength_2nd]`
   limit: do 40 znaków
   EN: Returning Bloodlust II
   PL: Powracająca Żądza Krwi II
50. [Słowo kluczowe [RegainedStrength_2nd] — opis] - 최대 20\n- 다시 도는 피의 충동 2단계\n- 턴 시작시 수치 5 당, 공격 레벨 증가 1, 방어 레벨 증가 1 얻음\n- 다시 도는 피의 충동을 소모하는 스킬의 합 위력 +1, 해당 스킬에서 부여하는 출혈, 파열의 위력과 횟수 +1
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=RegainedStrength_2nd].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 20\n- Stage 2 Returning Bloodlust\n- Turn Start: gain 1 Offense Level up and 1 Defense Level Up for every 5 Value\n- Clash Power +1 to Skills that consume Returning Bloodlust; inflict +1 more of Potency and Count for Bleed and Rupture inflicted by the said Skill
   PL: - Maks. 20\n- Powracająca żądza krwi, stopień 2\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1\n- Siła starcia umiejętności zużywających Powracającą żądzę krwi +1, a nakładane przez nie Krwawienie i Rozerwanie mają moc i licznik +1
51. [Słowo kluczowe [RegainedStrength_3rd] — nazwa] 다시 도는 피의 충동 III
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=RegainedStrength_3rd].name
   kontekst: identyfikator tagu w tekstach: `[RegainedStrength_3rd]`
   limit: do 40 znaków
   EN: Returning Bloodlust III
   PL: Powracająca Żądza Krwi III
52. [Słowo kluczowe [RegainedStrength_3rd] — opis] - 최대 30\n- 다시 도는 피의 충동 3단계\n- 턴 시작시 수치 5 당, 공격 레벨 증가 2, 방어 레벨 증가 1 얻음\n- 다시 도는 피의 충동을 소모하는 스킬의 코인 위력 +1, 해당 스킬에서 부여하는 출혈, 파열의 위력과 횟수 +1
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=RegainedStrength_3rd].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 30\n- Stage 3 Returning Bloodlust\n- Turn Start: gain 2 Offense Level up and 1 Defense Level Up for every 5 Value\n- Coin Power +1 to Skills that consume Returning Bloodlust; inflict +1 more of Potency and Count for Bleed and Rupture inflicted by the said Skill
   PL: - Maks. 30\n- Powracająca żądza krwi, stopień 3\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 2 i Wzrost Poziomu Obrony 1\n- Moc monety umiejętności zużywających Powracającą żądzę krwi +1, a nakładane przez nie Krwawienie i Rozerwanie mają moc i licznik +1
53. [Słowo kluczowe [WeightOfResponsibility_LowMorale] — nazwa] 내 꿈을 버리고 이제는...
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=WeightOfResponsibility_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[WeightOfResponsibility_LowMorale]`
   limit: do 40 znaków
   EN: Time to abandon my dream...
   PL: Porzucam swój sen i teraz…
54. [Słowo kluczowe [WeightOfResponsibility_LowMorale] — opis] - 사기 저하\n- 공격 위력 증가 2, 취약  1 얻음, 속도 최댓값 2 증가\n- 체력 회복량 30% 증가\n- 턴 종료 시 턴 시작 시보다 다시 도는 피의 충동의 수치가 낮으면 다음 턴에 공격 레벨 증가 2, 방어 레벨 감소 2 얻음.
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=WeightOfResponsibility_LowMorale].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 2 Attack Power Up and 1 Fragile; raise max Speed value by 2\n- Heal +30% more HP when healing\n- Turn End: if the current Returning Bloodlust is lower than its value at Turn Start, gain 2 Offense Level Up and 2 Defense Level Down
   PL: - Niskie morale\n- Zyskuje Wzrost Mocy Ataku 2 i Podatność 1, maks. szybkość +2\n- Odzyskiwane HP +30%\n- Jeśli na koniec tury Powracająca żądza krwi jest niższa niż na początku, w następnej turze zyskuje Wzrost Poziomu Ataku 2 i Spadek Poziomu Obrony 2.
55. [Słowo kluczowe [WeightOfResponsibility_Panic] — nazwa] 어버이로써 가족을 위해....
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=WeightOfResponsibility_Panic].name
   kontekst: identyfikator tagu w tekstach: `[WeightOfResponsibility_Panic]`
   limit: do 60 znaków
   EN: ... For my Family, as their Father...
   PL: Jako Ojciec, dla rodziny…
56. [Słowo kluczowe [WeightOfResponsibility_Panic] — opis] - 패닉\n- 공격 위력 증가 2, 신속 2, 취약 2 얻음\n- 체력 회복량 50% 증가\n- 턴 종료 시 턴 시작 시보다 다시 도는 피의 충동의 수치가 낮으면 다음 턴에 공격 레벨 증가 3, 방어 레벨 감소 5 얻음
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=WeightOfResponsibility_Panic].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Attack Power Up, 2 Haste, and 2 Fragile\n- Heal +50% more HP when healing\n- Turn End: if the current Returning Bloodlust is lower than its value at Turn Start, gain 3 Offense Level Up and 5 Defense Level Down
   PL: - Panika\n- Zyskuje Wzrost Mocy Ataku 2, Przyspieszenie 2 i Podatność 2\n- Odzyskiwane HP +50%\n- Jeśli na koniec tury Powracająca żądza krwi jest niższa niż na początku, w następnej turze zyskuje Wzrost Poziomu Ataku 3 i Spadek Poziomu Obrony 5.
57. [Słowo kluczowe [Precarious] — nazwa] 무책임한 꿈
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=Precarious].name
   kontekst: identyfikator tagu w tekstach: `[Precarious]`
   limit: do 40 znaków
   EN: Irresponsible Dream
   PL: Nieodpowiedzialny Sen
58. [Słowo kluczowe [Precarious] — opis] 돈키호테에게 피격 시 처치됨.
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=Precarious].desc
   limit: do 120 znaków
   EN: Killed when hit by Don Quixote.
   PL: Ginie po przyjęciu ciosu od Don Quixote.
59. [Słowo kluczowe [Penetration] — nazwa] 굳어가는 피
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=Penetration].name
   kontekst: identyfikator tagu w tekstach: `[Penetration]`
   limit: do 40 znaków
   EN: Congealing Blood
   PL: Tężejąca Krew
60. [Słowo kluczowe [Penetration] — opis] 2턴동안 행동이 불가능하며, 아군을 꿰뚫은 창 유닛이 생성됨.
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=Penetration].desc
   limit: do 120 znaków
   EN: Cannot act for 2 turns; spawns an Impaling Spear unit over the ally.
   PL: Przez 2 tury nie może działać; powstaje jednostka włóczni przebijającej sojusznika.
61. [Słowo kluczowe [DecreamentalDefense] — nazwa] 심각한 부상
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=DecreamentalDefense].name
   kontekst: identyfikator tagu w tekstach: `[DecreamentalDefense]`
   limit: do 40 znaków
   EN: Crippling Injury
   PL: Ciężkie Obrażenia
62. [Słowo kluczowe [DecreamentalDefense] — opis] - 이전 전투의 부상이 아직 회복되지 않았다.\n- 최대 체력 대폭 감소\n- 턴 시작시, 누적된 턴 1 당 방어 레벨 감소 1 추가로 얻음 (최대 15)
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=DecreamentalDefense].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Yet to recover from the wounds gained in the previous battle.\n- Massively reduce max HP\n- Turn Start: gain 1 Defense Level Down for every cumulative turn (max 15)
   PL: - Rany z poprzedniej walki jeszcze się nie zagoiły.\n- Maks. HP znacznie zmniejszone\n- Na początku tury za każdą minioną turę zyskuje dodatkowo Spadek Poziomu Obrony 1 (maks. 15)
63. [Słowo kluczowe [UnfinishedDream] — nazwa] 물보다 진한 피에서 벗어나,
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=UnfinishedDream].name
   kontekst: identyfikator tagu w tekstach: `[UnfinishedDream]`
   limit: do 90 znaków
   EN: IN WHICH IS RECOUNTED THE LIBERATION FROM BLOOD THICKER THAN WATER
   PL: Wyrwawszy się z krwi gęstszej niż woda,
64. [Słowo kluczowe [UnfinishedDream] — opis] - 매 턴 종료 시, 다음 턴에 신속 1, 공격 레벨 증가 3 얻음\n- 누적된 턴 3 당, 공격 레벨 증가 2 추가로 얻음 (최대 6)\n- 합 승리 시 정신력 3 회복\n- 적 처치 시 다음 턴에 합 위력 증가 1 얻음 (턴 당 1회)
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=UnfinishedDream].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - At every Turn End: gain 1 Haste and 3 Offense Level Up next turn\n- Gain 2 additional Offense Level Up after every 3 cumulative turns (max 6)\n- On Clash Win, heal 3 SP\n- On Kill, gain 1 Clash Power Up next turn (once per turn)
   PL: - Na koniec każdej tury zyskuje na następną turę Przyspieszenie 1 i Wzrost Poziomu Ataku 3\n- Co 3 minione tury dodatkowo Wzrost Poziomu Ataku 2 (maks. 6)\n- Po wygranym starciu odzyskuje 3 pkt Poczytalności\n- Po zabiciu wroga, na następną turę: Wzrost Siły Starcia 1 (1 raz na turę)
65. [Słowo kluczowe [SanchoMind_LowMorale] — nazwa] 깨어나는 살육의 고양감
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=SanchoMind_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[SanchoMind_LowMorale]`
   limit: do 40 znaków
   EN: Reawakening Joy Of Carnage
   PL: Budzące się Upojenie Rzezią
66. [Słowo kluczowe [SanchoMind_LowMorale] — opis] - 사기 저하\n매 턴 시작 시, 공격 레벨 증가 2 얻음. 정신력 효율 +2
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=SanchoMind_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nGain 2 Attack Power Up at every Turn Start; +2 SP Efficiency
   PL: - Niskie morale\nNa początku każdej tury zyskuje Wzrost Poziomu Ataku 2. Skuteczność Poczytalności +2
67. [Słowo kluczowe [SanchoMind_Panic] — nazwa] 깨어나는 살육의 고양감
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=SanchoMind_Panic].name
   kontekst: identyfikator tagu w tekstach: `[SanchoMind_Panic]`
   (powtórzenie elementu 65 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
68. [Słowo kluczowe [SanchoMind_Panic] — opis] - 패닉\n턴 시작 시, 방어 레벨 증가 6 얻음. 다음 턴에 공격 레벨 증가 3 얻음
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=SanchoMind_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: gain 6 Defense Level Up. Gain 3 Offense Level Up next turn
   PL: - Panika\nNa początku tury zyskuje Wzrost Poziomu Obrony 6. W następnej turze zyskuje Wzrost Poziomu Ataku 3
69. [Słowo kluczowe [FragmentOfHope] — nazwa] 버스에서 동료들과 함께 여러 모험을 겪었으며,
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=FragmentOfHope].name
   kontekst: identyfikator tagu w tekstach: `[FragmentOfHope]`
   limit: do 80 znaków
   EN: WHICH TREATS THE BUS, THE COMPANIONS, AND THE ADVENTURES
   PL: Przeżywszy w autobusie wiele przygód z towarzyszami,
70. [Słowo kluczowe [FragmentOfHope] — opis] 수치만큼 합 위력 증가
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=FragmentOfHope].desc
   limit: do 120 znaków
   EN: Gain Clash Power equal to the value
   PL: Siła starcia rośnie o wartość efektu
71. [Słowo kluczowe [FragmentOfHopeTwo] — nazwa] 꿈을 끝내지 않을 산초이자 우리의 돈키호테에 대하여
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=FragmentOfHopeTwo].name
   kontekst: identyfikator tagu w tekstach: `[FragmentOfHopeTwo]`
   limit: do 80 znaków
   EN: OF HOW SANCHO, OUR DON QUIXOTE, REFUSED TO END THE DREAM
   PL: O Sancho, która nie zakończy snu, a zarazem naszym Don Quixote
72. [Słowo kluczowe [FragmentOfHopeTwo] — opis] 수치당 합 위력 +4\n전투 시작 시 자신과 아군에게 보호막 부여
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=FragmentOfHopeTwo].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Clash Power +4 for every value\nApply Shield to self and all allies at Combat Start
   PL: Za każdy punkt wartości siła starcia +4\nNa początku walki nakłada Tarczę na siebie i sojuszników
73. [Słowo kluczowe [ConfinementOfGoldenBranch] — nazwa] 황금가지의 강제 조율
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=ConfinementOfGoldenBranch].name
   kontekst: identyfikator tagu w tekstach: `[ConfinementOfGoldenBranch]`
   limit: do 60 znaków
   EN: The Golden Bough's Forced Arbitration
   PL: Wymuszony Arbitraż Złotej Gałęzi
74. [Słowo kluczowe [ConfinementOfGoldenBranch] — opis] - 기본 공격 레벨 30 감소\n- 기본 방어 레벨 30 감소
   źródło: BattleKeywords-a1c7p3.json :: dataList[id=ConfinementOfGoldenBranch].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Lose 30 Base Offense Level\n- Lose 30 Base Defense Level
   PL: - Bazowy poziom ataku -30\n- Bazowy poziom obrony -30

## Słowa kluczowe bitwy — BattleKeywords-a1c8p1
- plik gry: `BattleKeywords-a1c8p1.json` (opisy wyświetlane w dymkach pomocy podczas walki)

75. [Słowo kluczowe [TheDrifter_LowMorale] — nazwa] 박도
   źródło: BattleKeywords-a1c8p1.json :: dataList[id=TheDrifter_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[TheDrifter_LowMorale]`
   limit: do 40 znaków
   EN: Podao
   PL: Tasak
76. [Słowo kluczowe [TheDrifter_LowMorale] — opis] - 사기저하\n- 일방 공격에 의한 받는 피해량 +10%, 반격으로 주는 피해량 +30%
   źródło: BattleKeywords-a1c8p1.json :: dataList[id=TheDrifter_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Take +10% damage from Unopposed Attacks; deal +30% damage with Counterattacks
   PL: - Niskie morale\n- Obrażenia otrzymywane od ataków jednostronnych +10%, obrażenia zadawane Kontrą +30%
77. [Słowo kluczowe [TheDrifter_Panic] — nazwa] 박도
   źródło: BattleKeywords-a1c8p1.json :: dataList[id=TheDrifter_Panic].name
   kontekst: identyfikator tagu w tekstach: `[TheDrifter_Panic]`
   (powtórzenie elementu 75 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
78. [Słowo kluczowe [TheDrifter_Panic] — opis] - 패닉\n- 일방 공격에 의한 받는 피해량 +20%, 반격으로 주는 피해량 +50%
   źródło: BattleKeywords-a1c8p1.json :: dataList[id=TheDrifter_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Take +20% damage from Unopposed Attacks; deal +50% damage with Counterattacks
   PL: - Panika\n- Obrażenia otrzymywane od ataków jednostronnych +20%, obrażenia zadawane Kontrą +50%
79. [Słowo kluczowe [SipOfAlcohol] — nazwa] 한 모금
   źródło: BattleKeywords-a1c8p1.json :: dataList[id=SipOfAlcohol].name
   kontekst: identyfikator tagu w tekstach: `[SipOfAlcohol]`
   limit: do 40 znaków
   EN: Swig
   PL: Łyk
80. [Słowo kluczowe [SipOfAlcohol] — opis] - 최대값: 5\n- 턴 종료 시 수치가 3 이상이면, 전체 체력의 3%만큼 회복 (본체, 부위)\n- 턴 종료 시 수치가 5라면, 다음 턴에 공격 위력 증가 3, 취약 2 얻음
   źródło: BattleKeywords-a1c8p1.json :: dataList[id=SipOfAlcohol].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack :5\n- Turn End: at 3 Stack, heal 3% HP (Core, Part)\n- Turn End: at 5 Stack, gain 3 Attack Power Up and 2 Fragile next turn
   PL: - Maks. wartość: 5\n- Koniec tury, co najmniej 3: leczy 3% HP (Korpus, części)\n- Koniec tury, 5: na następną turę Wzrost Mocy Ataku 3 i Podatność 2

## Słowa kluczowe bitwy — BattleKeywords-a1c8p2
- plik gry: `BattleKeywords-a1c8p2.json` (opisy wyświetlane w dymkach pomocy podczas walki)

81. [Słowo kluczowe [ExaminationOfQiu] — nazwa] 일말의 기대
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=ExaminationOfQiu].name
   kontekst: identyfikator tagu w tekstach: `[ExaminationOfQiu]`
   limit: do 40 znaków
   EN: A Sliver of Anticipation
   PL: Cień Oczekiwania
82. [Słowo kluczowe [ExaminationOfQiu] — opis] 전력으로 싸우고 있지 않다.\n- 기본 공격 레벨 35 감소, 기본 방어 레벨 35 감소\n- 대상에게 일방 공격 시 피해량 +30%
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=ExaminationOfQiu].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: He's not giving it his all.\n- Lose 35 Base Offense Level, Lose 35 Base Defense Level\n- Deal +30% damage with Unopposed Attacks
   PL: Nie walczy z całych sił.\n- Bazowy poziom ataku -35, bazowy poziom obrony -35\n- Przy ataku jednostronnym na cel obrażenia +30%
83. [Słowo kluczowe [BurstStop] — nazwa] 주살【물동】
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=BurstStop].name
   kontekst: identyfikator tagu w tekstach: `[BurstStop]`
   limit: do 40 znaków
   EN: Deathrite 【Halt】
   PL: Wyrok [Bezruch]
84. [Słowo kluczowe [BurstStop] — opis] 기본값: 4\n- 주살\n- 속박이 3 이상 있는 상태에서 파열이 발동될 때, 1 감소.\n- 수치 감소 시 10만큼 흐트러짐 손상\n- 수치가 0이 될 때, 파열 위력만큼 흐트러짐 손상. 소멸함\n- ※ 이 효과는 갱신되지 않음.
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=BurstStop].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 4\n- Deathrite\n- When getting Rupture triggered while this unit has 3+ Bind, lose 1 Stack\n- When losing Stacks, raise this unit's Stagger Threshold by 10\n- At 0 Stack, raise this unit's Stagger Threshold by Rupture Potency on self, then expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 4\n- Wyrok\n- Gdy Rozerwanie zostaje wywołane przy Spętaniu co najmniej 3, maleje o 1.\n- Przy spadku wartości 10 obrażeń przełamania\n- Gdy wartość spadnie do 0, obrażenia przełamania równe mocy Rozerwania. Znika\n- ※ Efekt się nie odnawia.
85. [Słowo kluczowe [BurstSuppress] — nazwa] 주살【철주】
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=BurstSuppress].name
   kontekst: identyfikator tagu w tekstach: `[BurstSuppress]`
   limit: do 40 znaków
   EN: Deathrite 【Impede】
   PL: Wyrok [Pęta]
86. [Słowo kluczowe [BurstSuppress] — opis] 기본값: 10\n- 주살\n- 다른 주살이 조건에 의해 감소할 때, 수치 1 감소. (턴 당 최대 4)\n- 수치가 0이 될 때, 다음 턴동안 공격 레벨 감소 6 얻음. 소멸함\n- ※ 이 효과는 갱신되지 않음.
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=BurstSuppress].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 10\n- Deathrite\n- When this unit loses other Deathrites' Stacks due to their conditions, lose 1 Stack (max 4 per turn)\n- At 0 Stack, gain 6 Offense Level Down for the next turn, then expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 10\n- Wyrok\n- Gdy inny Wyrok maleje wskutek warunku, wartość spada o 1. (maks. 4 na turę)\n- Gdy wartość spadnie do 0, przez następną turę ma Spadek Poziomu Ataku 6. Znika\n- ※ Efekt się nie odnawia.
87. [Słowo kluczowe [BurstWave] — nazwa] 주살【즉감】
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=BurstWave].name
   kontekst: identyfikator tagu w tekstach: `[BurstWave]`
   limit: do 40 znaków
   EN: Deathrite 【Wane】
   PL: Wyrok [Ubytek]
88. [Słowo kluczowe [BurstWave] — opis] 기본값: 10\n- 주살\n부여자에 의해 파열이 발동될 때, 1 감소.\n- 해당 효과를 제외한 자신이 가지고 있는 주살 중 무작위 1개의 수치가 1 감소함.\n- 수치가 0이 될 때, 소멸함\n- ※ 이 효과는 갱신되지 않음.
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=BurstWave].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 10\n- Deathrite\nWhen the unit that inflicted this effect triggers Rupture, lose 1 Stack\n- Also lose 1 Stack of a random Deathrite on self, except for this Deathrite\n- At 0 Stack, expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 10\n- Wyrok\nGdy nakładający wywołuje Rozerwanie, maleje o 1.\n- Wartość 1 losowego innego Wyroku na tej jednostce spada o 1.\n- Gdy wartość spadnie do 0, znika\n- ※ Efekt się nie odnawia.
89. [Słowo kluczowe [Teaching] — nazwa] 문답
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=Teaching].name
   kontekst: identyfikator tagu w tekstach: `[Teaching]`
   limit: do 40 znaków
   EN: Dialogues
   PL: Pytania i Odpowiedzi
90. [Słowo kluczowe [Teaching] — opis] 최댓값: 3\n- 턴 종료시, 정신력 5 회복\n- 전투 중 체력이 0이 될 때 체력을 최대 체력만큼 회복함 (수치만큼 발동)
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=Teaching].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 3\n- Turn End: heal 5 SP\n- When HP drops to 0 during the Encounter, heal up to max HP (activates as many times as this unit has Stacks)
   PL: Maks. wartość: 3\n- Na koniec tury odzyskuje 5 pkt Poczytalności\n- Gdy w walce HP spada do 0, odzyskuje HP do maksimum (aktywacji tyle, ile wynosi wartość)
91. [Słowo kluczowe [BurstWeakness] — nazwa] 주살【약화】
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=BurstWeakness].name
   kontekst: identyfikator tagu w tekstach: `[BurstWeakness]`
   limit: do 40 znaków
   EN: Deathrite 【Enfeeble】
   PL: Wyrok [Osłabienie]
92. [Słowo kluczowe [BurstWeakness] — opis] 기본값: 5\n- 주살\n- 대상의 속도가 빠르고, 속도 차이가 5 이상일 때, 피격 시 파열이 발동될 때, 1 감소.\n- 수치 감소 시 다음 턴에 방어 레벨 감소 1 을 얻음 (턴 당 최대 1)\n- 수치가 0이 될 때, 다음 턴 방어 레벨 감소 3, 속박 1을 얻고 소멸\n- ※ 이 효과는 갱신되지 않음.
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=BurstWeakness].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 5\n- Deathrite\n- If the target's Speed is faster than this unit's, and if the Speed difference 5 or greater: when getting Rupture triggered, lose 1 Stack\n- When losing Stacks, gain 1 Defense Level Down next turn (once per turn)\n- At 0 Stack, gain 3 Defense Level Down and 1 Bind next turn, then expires\n- ※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 5\n- Wyrok\n- Gdy cel jest szybszy o co najmniej 5 i przyjęcie ciosu wywołuje Rozerwanie, maleje o 1.\n- Przy spadku wartości w następnej turze zyskuje Spadek Poziomu Obrony 1 (maks. 1 na turę)\n- Gdy wartość spadnie do 0, w następnej turze zyskuje Spadek Poziomu Obrony 3 i Spętanie 1, po czym znika\n- ※ Efekt się nie odnawia.
93. [Słowo kluczowe [Qiu_LowMorale] — nazwa] 가치우
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=Qiu_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Qiu_LowMorale]`
   limit: do 40 znaków
   EN: Jia Qiu
   PL: Jia Qiu
94. [Słowo kluczowe [Qiu_LowMorale] — opis] - 사기저하\n- 홍루를 제외한 대상에게 가하는 피해량 +10%
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=Qiu_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal +10% damage against targets that aren't Hong Lu
   PL: - Niskie morale\n- Obrażenia zadawane celom innym niż Hong Lu +10%
95. [Słowo kluczowe [Qiu_Panic] — nazwa] 가치우
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=Qiu_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Qiu_Panic]`
   (powtórzenie elementu 93 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
96. [Słowo kluczowe [Qiu_Panic] — opis] - 패닉\n- 홍루를 제외한 대상에게 가하는 피해량 +20%
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=Qiu_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Deal +20% damage against targets that aren't Hong Lu
   PL: - Panika\n- Obrażenia zadawane celom innym niż Hong Lu +20%
97. [Słowo kluczowe [QiuAndHonglu] — nazwa] 나의 진짜 마음…
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=QiuAndHonglu].name
   kontekst: identyfikator tagu w tekstach: `[QiuAndHonglu]`
   limit: do 40 znaków
   EN: My True Heart...
   PL: Moje prawdziwe serce…
98. [Słowo kluczowe [QiuAndHonglu] — opis] - 홍루의 모든 스킬의 최종 위력 +1\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=QiuAndHonglu].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Skills gain +1 Final Power\n- On Clash Win, 1 ally(including this unit) with the least SP heals 5 SP\n- When an ally dies, remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)
   PL: - Moc końcowa wszystkich umiejętności Hong Lu +1\n- Po wygranym starciu sojusznik z najniższą Poczytalnością (także ta jednostka) odzyskuje jej 5 pkt\n- Po śmierci sojusznika reszta na koniec tury zyskuje na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)
99. [Słowo kluczowe [ProtectStance] — nazwa] 보호 태세
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=ProtectStance].name
   kontekst: identyfikator tagu w tekstach: `[ProtectStance]`
   limit: do 40 znaków
   EN: Protective Stance
   PL: Postawa Ochronna
100. [Słowo kluczowe [ProtectStance] — opis] 최댓값 : 2\n이 효과는 합산되지 않고, 갱신됨\n턴 종료 시 1 감소\n이 효과를 얻으면 다음 턴에 아래 효과 적용\n- 보호 2 얻음\n- 자신의 각 슬롯 도발치 5 증가
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=ProtectStance].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 2\nThis effect does not compound in potency; stacking it only extends its duration\nReduced by 1 at Turn End\nWhen a unit gains this effect, gain the following effects next turn:\n- Gain 2 Protection\n- Gain 5 Aggro to each of this unit's Slots
   PL: Maks. wartość: 2\nEfekt się nie sumuje, tylko odnawia\nNa koniec tury maleje o 1\nPo zyskaniu efektu w następnej turze:\n- zyskuje Ochronę 2\n- Prowokacja każdego własnego slotu +5
101. [Słowo kluczowe [ZiluDebuff] — nazwa] 살기 억제
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=ZiluDebuff].name
   kontekst: identyfikator tagu w tekstach: `[ZiluDebuff]`
   limit: do 40 znaków
   EN: Bloodthirst Suppressed
   PL: Powściąganie Żądzy Krwi
102. [Słowo kluczowe [ZiluDebuff] — opis] - 기본 공격 레벨 20 감소, 기본 방어 레벨 20 감소
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=ZiluDebuff].desc
   limit: do 120 znaków
   EN: - Lose 20 Base Offense Level, Lose 20 Base Defense Level
   PL: - Bazowy poziom ataku -20, bazowy poziom obrony -20
103. [Słowo kluczowe [WitheredWood_LowMorale] — nazwa] 고목화
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=WitheredWood_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[WitheredWood_LowMorale]`
   limit: do 40 znaków
   EN: Eldtree Mutation
   PL: Obumieranie
104. [Słowo kluczowe [WitheredWood_LowMorale] — opis] - 사기 저하\n- 피해량 증가 1, 취약 1, 파열 취약 1 얻음
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=WitheredWood_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Damage Up, 1 Fragile, and 1 Rupture Fragility
   PL: - Niskie morale\n- Zyskuje Wzrost Obrażeń 1, Podatność 1 i Podatność na Rozerwanie 1
105. [Słowo kluczowe [WitheredWood_Panic] — nazwa] 고목화
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=WitheredWood_Panic].name
   kontekst: identyfikator tagu w tekstach: `[WitheredWood_Panic]`
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
106. [Słowo kluczowe [WitheredWood_Panic] — opis] - 패닉\n- 피해량 증가 2, 취약 2, 파열 취약 2 얻음
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=WitheredWood_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Damage Up, 2 Fragile, and 2 Rupture Fragility
   PL: - Panika\n- Zyskuje Wzrost Obrażeń 2, Podatność 2 i Podatność na Rozerwanie 2
107. [Słowo kluczowe [EvilHeart_LowMorale] — nazwa] 사심
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=EvilHeart_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[EvilHeart_LowMorale]`
   limit: do 40 znaków
   EN: Heart of Evil
   PL: Nieczyste Intencje
108. [Słowo kluczowe [EvilHeart_LowMorale] — opis] - 사기 저하\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +2\n턴 시작 시 피해량 증가 2, 취약 1 얻음
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=EvilHeart_LowMorale].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nWhen Clashing against targets with Omen Talisman, Clash Power +2\nTurn Start: gain 2 Damage Up and 1 Fragile
   PL: - Niskie morale\nW starciu z celem mającym Złowieszczy Talizman siła starcia +2\nNa początku tury zyskuje Wzrost Obrażeń 2 i Podatność 1
109. [Słowo kluczowe [EvilHeart_Panic] — nazwa] 사심
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=EvilHeart_Panic].name
   kontekst: identyfikator tagu w tekstach: `[EvilHeart_Panic]`
   (powtórzenie elementu 107 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
110. [Słowo kluczowe [EvilHeart_Panic] — opis] - 패닉\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +3\n턴 시작 시 피해량 증가 3, 취약 2 얻음
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=EvilHeart_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nWhen Clashing against targets with Omen Talisman, Clash Power +3\nTurn Start: gain 3 Damage Up and 2 Fragile
   PL: - Panika\nW starciu z celem mającym Złowieszczy Talizman siła starcia +3\nNa początku tury zyskuje Wzrost Obrażeń 3 i Podatność 2
111. [Słowo kluczowe [DeepEvilHeart_LowMorale] — nazwa] 짙은 사심
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=DeepEvilHeart_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[DeepEvilHeart_LowMorale]`
   limit: do 40 znaków
   EN: Heart of Oppressive Evil
   PL: Głębokie Nieczyste Intencje
112. [Słowo kluczowe [DeepEvilHeart_LowMorale] — opis] - 사기 저하\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +2\n턴 시작 시 피해량 증가 3, 취약 1 얻음
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=DeepEvilHeart_LowMorale].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nWhen Clashing against targets with Omen Talisman, Clash Power +2\nTurn Start: gain 3 Damage Up and 1 Fragile
   PL: - Niskie morale\nW starciu z celem mającym Złowieszczy Talizman siła starcia +2\nNa początku tury zyskuje Wzrost Obrażeń 3 i Podatność 1
113. [Słowo kluczowe [DeepEvilHeart_Panic] — nazwa] 짙은 사심
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=DeepEvilHeart_Panic].name
   kontekst: identyfikator tagu w tekstach: `[DeepEvilHeart_Panic]`
   (powtórzenie elementu 111 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
114. [Słowo kluczowe [DeepEvilHeart_Panic] — opis] - 패닉\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +3\n턴 시작 시 피해량 증가 4, 취약 2 얻음
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=DeepEvilHeart_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nWhen Clashing against targets with Omen Talisman, Clash Power +3\nTurn Start: gain 4 Damage Up and 2 Fragile
   PL: - Panika\nW starciu z celem mającym Złowieszczy Talizman siła starcia +3\nNa początku tury zyskuje Wzrost Obrażeń 4 i Podatność 2
115. [Słowo kluczowe [OminousTalisman] — nazwa] 불길한 부적
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=OminousTalisman].name
   kontekst: identyfikator tagu w tekstach: `[OminousTalisman]`
   limit: do 40 znaków
   EN: Omen Talisman
   PL: Złowieszczy Talizman
116. [Słowo kluczowe [OminousTalisman] — opis] - 기본값 : 10\n- 수치가 0이 될 때, 파열 위력만큼 탐식 속성 피해와 정신력 피해를 받고 소멸 (정신력 피해 최대 20)\n- 불길한 부적이 감소할 때 감소한 수치만큼 파열 위력을 얻고 그 수치의 절반만큼 파열 횟수가 증가 (소수점 버림)\n※ 이 효과는 갱신되지 않음
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=OminousTalisman].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- When dropping to 0 Stack: take Gluttony damage and SP damage equal to Rupture Potency on self, then expires (max SP damage: 20)\n- When losing Omen Talismans, gain Rupture Potency equal to the number of Omen Talismans lost; then, gain half of Rupture Potency lost as Rupture Count (rounded down)\n※ Cannot gain additional Stacks of this effect while it is already active
   PL: - Wartość bazowa: 10\n- Gdy wartość spadnie do 0, otrzymuje obrażenia typu Obżarstwo i obrażenia Poczytalności równe mocy Rozerwania i efekt znika (maks. 20 obrażeń Poczytalności)\n- Gdy Złowieszczy Talizman maleje, zyskuje moc Rozerwania równą spadkowi, a licznik Rozerwania rośnie o połowę tej liczby (z zaokrągleniem w dół)\n※ Efekt się nie odnawia
117. [Słowo kluczowe [RepressedMurderousIntendTwo] — nazwa] 눌린 살기
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=RepressedMurderousIntendTwo].name
   kontekst: identyfikator tagu w tekstach: `[RepressedMurderousIntendTwo]`
   limit: do 40 znaków
   EN: Concealed Bloodthirst
   PL: Stłumiona Żądza Krwi
118. [Słowo kluczowe [RepressedMurderousIntendTwo] — opis] 기본 공격 레벨 5 감소\n기본 방어 레벨 5 감소
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=RepressedMurderousIntendTwo].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lose 5 Base Offense Level\nLose 5 Base Defense Level
   PL: Bazowy poziom ataku -5\nBazowy poziom obrony -5
119. [Słowo kluczowe [UncontrolledChargeAxe_LowMorale] — nazwa] 충전 회로 역류
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=UncontrolledChargeAxe_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[UncontrolledChargeAxe_LowMorale]`
   limit: do 50 znaków
   EN: Charge Circuitry Countercurrent
   PL: Przepięcie Zwrotne Obwodów
120. [Słowo kluczowe [UncontrolledChargeAxe_LowMorale] — opis] - 사기 저하\n파열을 보유한 대상과 합 진행 시, 충전 횟수 3, 취약 1 얻음 (턴 당 2회)
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=UncontrolledChargeAxe_LowMorale].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nWhen Clashing against targets with Rupture, gain +3 Charge Count and 1 Fragile (2 times per turn)
   PL: - Niskie morale\n- W starciu z celem mającym Rozerwanie zyskuje Ładunek (licznik 3) i Podatność 1 (2 razy na turę)
121. [Słowo kluczowe [UncontrolledChargeAxe_Panic] — nazwa] 충전 회로 역류
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=UncontrolledChargeAxe_Panic].name
   kontekst: identyfikator tagu w tekstach: `[UncontrolledChargeAxe_Panic]`
   (powtórzenie elementu 119 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
122. [Słowo kluczowe [UncontrolledChargeAxe_Panic] — opis] - 패닉\n파열을 보유한 대상과 합 진행 시, 충전 횟수 5, 피해량 증가 1, 취약 2 얻음 (턴 당 2회)
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=UncontrolledChargeAxe_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nWhen Clashing against targets with Rupture, gain +5 Charge Count, 1 Damage Up, and 2 Fragile (2 times per turn)
   PL: - Panika\n- W starciu z celem mającym Rozerwanie zyskuje Ładunek (licznik 5), Wzrost Obrażeń 1 i Podatność 2 (2 razy na turę)
123. [Słowo kluczowe [MadFeather] — nazwa] 눈알 깃
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=MadFeather].name
   kontekst: identyfikator tagu w tekstach: `[MadFeather]`
   limit: do 40 znaków
   EN: Eyeball Pinion
   PL: Pióro z Okiem
124. [Słowo kluczowe [MadFeather] — opis] - 최대값 : 10\n- 턴 종료시, (수치/2)만큼 파열 횟수, 출혈 횟수 얻음 (소수점 버림)\n- 턴 종료시, 수치 1 감소
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=MadFeather].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Turn End: gain (Stack / 2) Rupture Count and Bleed Count (rounded down)\n- Turn End: lose 1 Stack
   PL: - Maks. wartość: 10\n- Koniec tury: licznik Rozerwania i Krwawienia +(wartość/2) (w dół)\n- Koniec tury: wartość -1
125. [Słowo kluczowe [MadFeather_LowMorale] — nazwa] 양날깃
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=MadFeather_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[MadFeather_LowMorale]`
   limit: do 40 znaków
   EN: Double-edged Feather
   PL: Obosieczne Pióro
126. [Słowo kluczowe [MadFeather_LowMorale] — opis] - 사기 저하\n턴 시작시 취약 1, 체력 회복 증가 1 얻음. 자신의 공격 적중시 파열 1, 출혈 1 부여
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=MadFeather_LowMorale].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: gain 1 Fragile and 1 HP Healing Boost. On Hit, inflict 1 Rupture and 1 Bleed
   PL: - Niskie morale\nPoczątek tury: Podatność 1 i Wzmocnienie Leczenia HP 1. Trafienia nakładają Rozerwanie 1 i Krwawienie 1
127. [Słowo kluczowe [MadFeather_Panic] — nazwa] 양날깃
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=MadFeather_Panic].name
   kontekst: identyfikator tagu w tekstach: `[MadFeather_Panic]`
   (powtórzenie elementu 125 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
128. [Słowo kluczowe [MadFeather_Panic] — opis] - 패닉\n턴 시작시 취약 2, 체력 회복 증가 2 얻음. 자신의 공격 적중시 파열 1, 출혈 1 부여
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=MadFeather_Panic].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: -Panic\nTurn Start: gain 2 Fragile and 2 HP Healing Boost. On Hit, inflict 1 Rupture and 1 Bleed
   PL: - Panika\nPoczątek tury: Podatność 2 i Wzmocnienie Leczenia HP 2. Trafienia nakładają Rozerwanie 1 i Krwawienie 1
129. [Słowo kluczowe [JarMaster_LowMorale] — nazwa] 돌격 지시
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=JarMaster_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[JarMaster_LowMorale]`
   limit: do 40 znaków
   EN: Charge Order
   PL: Rozkaz Szarży
130. [Słowo kluczowe [JarMaster_LowMorale] — opis] - 사기 저하\n턴 시작시 취약 1을 얻고, 모든 아군에게 피해량 증가 1 부여
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=JarMaster_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: gain 1 Fragile and apply 1 Damage Up to all allies
   PL: - Niskie morale\nNa początku tury zyskuje Podatność 1 i nakłada na wszystkich sojuszników Wzrost Obrażeń 1
131. [Słowo kluczowe [JarMaster_Panic] — nazwa] 돌격 지시
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=JarMaster_Panic].name
   kontekst: identyfikator tagu w tekstach: `[JarMaster_Panic]`
   (powtórzenie elementu 129 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
132. [Słowo kluczowe [JarMaster_Panic] — opis] - 패닉\n턴 시작시 취약 2를 얻고, 모든 아군에게 피해량 증가 2 부여
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=JarMaster_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: gain 2 Fragile and apply 2 Damage Up to all allies
   PL: - Panika\nNa początku tury zyskuje Podatność 2 i nakłada na wszystkich sojuszników Wzrost Obrażeń 2
133. [Słowo kluczowe [DeepAngry_LowMorale] — nazwa] 울분
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=DeepAngry_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[DeepAngry_LowMorale]`
   limit: do 40 znaków
   EN: Angst
   PL: Rozgoryczenie
134. [Słowo kluczowe [DeepAngry_LowMorale] — opis] - 사기 저하\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +2\n턴 시작 시 피해량 증가 2, 취약 1 얻음
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=DeepAngry_LowMorale].desc
   (powtórzenie elementu 108 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
135. [Słowo kluczowe [DeepAngry_Panic] — nazwa] 울분
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=DeepAngry_Panic].name
   kontekst: identyfikator tagu w tekstach: `[DeepAngry_Panic]`
   (powtórzenie elementu 133 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
136. [Słowo kluczowe [DeepAngry_Panic] — opis] - 패닉\n불길한 부적을 보유한 대상과 합 진행 시, 합 위력 +3\n턴 시작 시 피해량 증가 3, 취약 2 얻음
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=DeepAngry_Panic].desc
   (powtórzenie elementu 110 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
137. [Słowo kluczowe [TakeBreath_LowMorale] — nazwa] 숨 돌리기
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=TakeBreath_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[TakeBreath_LowMorale]`
   limit: do 40 znaków
   EN: Catching Breath
   PL: Chwila Oddechu
138. [Słowo kluczowe [TakeBreath_LowMorale] — opis] - 사기 저하\n턴 시작시 방어 레벨 증가 2를 얻고 호흡 위력 2 감소
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=TakeBreath_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: gain 2 Defense Level Up and lose 2 Poise Potency
   PL: - Niskie morale\nNa początku tury zyskuje Wzrost Poziomu Obrony 2, a moc Oddechu spada o 2
139. [Słowo kluczowe [TakeBreath_Panic] — nazwa] 숨 돌리기
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=TakeBreath_Panic].name
   kontekst: identyfikator tagu w tekstach: `[TakeBreath_Panic]`
   (powtórzenie elementu 137 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
140. [Słowo kluczowe [TakeBreath_Panic] — opis] - 패닉\n턴 시작시 방어 레벨 증가 5를 얻고 호흡 위력 5 감소
   źródło: BattleKeywords-a1c8p2.json :: dataList[id=TakeBreath_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: gain 5 Defense Level Up and lose 5 Poise Potency
   PL: - Panika\nNa początku tury zyskuje Wzrost Poziomu Obrony 5, a moc Oddechu spada o 5

## Słowa kluczowe bitwy — BattleKeywords-a1c8p3
- plik gry: `BattleKeywords-a1c8p3.json` (opisy wyświetlane w dymkach pomocy podczas walki)

141. [Słowo kluczowe [Bothersome] — nazwa] 절참 [切斬]
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Bothersome].name
   kontekst: identyfikator tagu w tekstach: `[Bothersome]`
   limit: do 40 znaków
   EN: Severing Slash [切斬]
   PL: Odcinające Cięcie
142. [Słowo kluczowe [Bothersome] — opis] - 대상의 참격 내성을 약점(1.5)으로 취급함 (대상의 참격 내성이 1.5 이상인 경우에는 적용되지 않음)\n- 턴 종료 시, 사라짐
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Bothersome].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - The target's Slash Resistance counts as 'Weak'(1.5). (does not activate against targets with 1.5 or higher Slash Resistance)\n- Expires at Turn End
   PL: - Odporność celu na Cięcie traktuje jak Słaby punkt (1,5) (nie dotyczy celów z odpornością na Cięcie co najmniej 1,5)\n- Znika na koniec tury
143. [Słowo kluczowe [VibrationIgnition] — nazwa] 진동 - 작열
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=VibrationIgnition].name
   kontekst: identyfikator tagu w tekstach: `[VibrationIgnition]`
   limit: do 40 znaków
   EN: Tremor - Scorch
   PL: Drżenie - Żar
144. [Słowo kluczowe [VibrationIgnition] — opis] - 진동 폭발 시 (진동 위력과 화상 위력의 합/2)만큼 분노 피해를 입고 화상 횟수 1 감소\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=VibrationIgnition].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Tremor Burst, take Wrath Damage equal to (sum of Tremor Potency and Burn Potency / 2), and lose 1 Burn Count\n- When hit by Skills that trigger Tremor Burst, raise this unit's Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wybuchu Drżenia otrzymuje obrażenia od Gniewu równe (suma mocy Drżenia i mocy Oparzenia/2), a licznik Oparzenia -1\n- Po przyjęciu ciosu umiejętnością z Wybuchem Drżenia otrzymuje obrażenia przełamania równe mocy efektu\n- Po zakończeniu tury licznik -1\n(podlega tym samym efektom zwiększającym i zmniejszającym moc i licznik Drżenia)
145. [Słowo kluczowe [BulletPropellant] — nazwa] 호표탄
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BulletPropellant].name
   kontekst: identyfikator tagu w tekstach: `[BulletPropellant]`
   limit: do 40 znaków
   EN: Tigermark Round
   PL: Nabój Tygrysiego Znaku
146. [Słowo kluczowe [BulletPropellant] — opis] - 특수 탄환\n- 특정 스킬 사용 시 소모\n- 최댓값 : 6
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BulletPropellant].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Spent by certain Skills\n- Max Stack: 6
   PL: - Specjalna Amunicja\n- Zużywana przy użyciu określonych umiejętności\n- Maks. wartość: 6
147. [Słowo kluczowe [BulletPropellantSpecial] — nazwa] 맹호표탄
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BulletPropellantSpecial].name
   kontekst: identyfikator tagu w tekstach: `[BulletPropellantSpecial]`
   limit: do 40 znaków
   EN: Savage Tigermark Round
   PL: Nabój Srogiego Tygrysiego Znaku
148. [Słowo kluczowe [BulletPropellantSpecial] — opis] - 특수 탄환\n- 특정 스킬 사용 시 소모 (호표탄의 효과가 적용됨)\n- 장착한 탄환과 남은 탄환이 이 효과의 위력과 횟수로 표기됨\n· 위력 최댓값 (장착한 탄환) : 6\n- 이 탄환을 소모한 코인의 피해량이 30%만큼 증가하고, 부여하는 화상 위력, 화상 횟수의 부여값이 2배로 증가\n- 장착한 탄환과 남은 탄환을 전부 소모하면 호표탄으로 변경
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BulletPropellantSpecial].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Spent by certain Skills (actives the same way as Tigermark Round does)\n- The Potency and the Count of this effect are "Loaded Ammo" and "Remaining Ammo", respectively\n· Max Potency (Loaded Ammo): 6\n- Coins that spent this Ammo deal +30% damage, and inflict double the normal amount of Burn Potency and Count\n- When all Loaded Ammo and Remaining Ammo are spent, converts back to Tigermark Round
   PL: - Specjalna Amunicja\n- Zużywana przy użyciu określonych umiejętności (działa efekt Naboju Tygrysiego Znaku)\n- Moc i licznik tego efektu pokazują załadowaną i pozostałą Amunicję\n· Maks. moc (załadowana Amunicja): 6\n- Obrażenia monety zużywającej ten nabój +30%, a nakładana przez nią moc i licznik Oparzenia są podwojone\n- Po zużyciu całej załadowanej i pozostałej Amunicji zmienia się w Nabój Tygrysiego Znaku
149. [Słowo kluczowe [Prey] — nazwa] 사냥감
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Prey].name
   kontekst: identyfikator tagu w tekstach: `[Prey]`
   limit: do 40 znaków
   EN: Prey
   PL: Zwierzyna
150. [Słowo kluczowe [Prey] — opis] - 적과 합 진행 시, 합 위력 - 5\n- 전투 시작 시,\n· 공격 스킬을 장착하였다면 공격 스킬로 뇌횡에게 가하는 피해량이 50%만큼 감소\n· 수비 스킬을 장착하였다면 뇌횡에게 받는 피해량이 75%만큼 감소\n- 이 효과를 보유한 상태에서 뇌횡과 합하여 승리 시, 제일 적게 보유한 E.G.O 자원 3개 획득\n- 턴 종료 시 사라지고, 자신의 정신력 10 회복
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Prey].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash with an enemy, Clash Power -5\n- Combat Start:\n· If this unit equipped an Attack Skill, deal -50% damage against Lei Heng using Attack Skills\n· If this unit equipped a Defense Skill, take -75% damage from Lei Heng\n- If this unit wins a Clash against Lei Heng while under this effect, gain 3 of the least-owned E.G.O Resources\n- Expires at Turn End; this unit heals 10 SP
   PL: - W starciu z wrogiem siła starcia -5\n- Na początku walki:\n· Z wyposażoną umiejętnością ataku obrażenia zadawane Lei Hengowi umiejętnościami ataku maleją o 50%\n· Z wyposażoną umiejętnością obronną obrażenia otrzymywane od Lei Henga maleją o 75%\n- Po wygranym starciu z Lei Hengiem z tym efektem zyskuje po 3 zasoby E.G.O z najsłabiej zgromadzonych\n- Na koniec tury znika i odzyskuje 10 pkt Poczytalności
151. [Słowo kluczowe [Complacency] — nazwa] 오버히트
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Complacency].name
   kontekst: identyfikator tagu w tekstach: `[Complacency]`
   limit: do 40 znaków
   EN: Overheat
   PL: Przegrzanie
152. [Słowo kluczowe [Complacency] — opis] - 최댓값 : 5\n- 턴 시작 시, 수치만큼 합 위력 감소, 취약 얻음\n- 턴 종료 시, 사라짐
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Complacency].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn Start: gain Clash Power Down and Fragile equal to the Stack\n- Expires at Turn End
   PL: - Maks. wartość: 5\n- Na początku tury siła starcia spada o wartość efektu, zyskuje Podatność\n- Znika na koniec tury
153. [Słowo kluczowe [BattleSense] — nazwa] 저력 [底力]
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BattleSense].name
   kontekst: identyfikator tagu w tekstach: `[BattleSense]`
   limit: do 40 znaków
   EN: Inner Strength [底力]
   PL: Ukryta Siła
154. [Słowo kluczowe [BattleSense] — opis] - 최댓값 : 25\n- 특정 스킬 사용 시 소모하며, 해당 턴 종료 시 소모한 수치만큼 정신력을 회복\n- 합을 진행할 때마다 1 증가 (스킬당 최대 5). 합 패배 시, 해당 합에서 얻은 스택을 잃음\n- 일방 공격으로 적중 시 2 증가 (스킬당 최대 10)\n- 누적 소모한 수치에 비례하여 턴 종료 시 다음 턴에 신속 얻음 (수치 25당 신속 1, 최대 2)\n- 특정 패턴 시, 버프가 변경됨
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BattleSense].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 25\n- Consumed by certain Skills; at Turn End, heal SP equal to the Stack consumed by the end of the turn\n- Gain 1 Stack with every Clash (max 5 per Skill). On Clash Lose, lose the Stacks gained from the said Clash\n- Gain 2 Stack when hitting with an Unopposed Attack (max 10 per Skill)\n- Turn End: next turn, gain Haste based on the total Stack consumed this turn (1 Haste per 25 Stack; max 2)\n- Gains a different buff when using a specific pattern
   PL: - Maks. wartość: 25\n- Zużywana przy użyciu określonych umiejętności; na koniec tej tury odzyskuje Poczytalność równą zużytej wartości\n- Rośnie o 1 z każdym starciem (maks. 5 na umiejętność). Po przegranym starciu traci wartość zyskaną w tym starciu\n- Po trafieniu atakiem jednostronnym rośnie o 2 (maks. 10 na umiejętność)\n- Na koniec tury zyskuje na następną turę Przyspieszenie zależnie od łącznie zużytej wartości (Przyspieszenie 1 za każde 25 wartości, maks. 2)\n- Przy określonym wzorcu efekt się zmienia
155. [Słowo kluczowe [RestoredBattleSense] — nazwa] 극력 [極力]
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=RestoredBattleSense].name
   kontekst: identyfikator tagu w tekstach: `[RestoredBattleSense]`
   limit: do 40 znaków
   EN: Extreme Strength [極力]
   PL: Skrajna Siła
156. [Słowo kluczowe [RestoredBattleSense] — opis] - 최댓값 : 50\n- 저력으로 취급함. 특정 스킬 사용 시 소모하며, 해당 턴 종료 시 소모한 수치만큼 정신력을 회복\n- 합을 진행할 때마다 2 증가 (스킬당 최대 10). 합 패배 시, 해당 합에서 얻은 스택을 잃음\n- 일방 공격으로 적중 시 3 증가 (스킬당 최대 15)\n- 누적 소모한 수치에 비례하여 턴 종료 시 다음 턴에 신속 얻음 (수치 25당 신속 1, 최대 5)
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=RestoredBattleSense].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 50\n- Counts as "Inner Strength". Consumed by certain Skills; at Turn End, heal SP equal to the Stack consumed by the end of the turn.\n- Gain 2 Stack with every Clash (max 10 per Skill). On Clash Lose, lose the Stacks gained from the said Clash\n- Gain 3 Stack when hitting with an Unopposed Attack (max 15 per Skill)\n- Turn End: next turn, gain Haste based on the total Stack consumed this turn (1 Haste per 25 Stack, max 5)
   PL: - Maks. wartość: 50\n- Liczy się jako Ukryta Siła. Zużywana przy użyciu określonych umiejętności; na koniec tej tury odzyskuje Poczytalność równą zużytej wartości\n- Rośnie o 2 z każdym starciem (maks. 10 na umiejętność). Po przegranym starciu traci wartość zyskaną w tym starciu\n- Po trafieniu atakiem jednostronnym rośnie o 3 (maks. 15 na umiejętność)\n- Na koniec tury zyskuje na następną turę Przyspieszenie zależnie od łącznie zużytej wartości (Przyspieszenie 1 za każde 25 wartości, maks. 5)
157. [Słowo kluczowe [Irritation] — nazwa] 천퇴성[天退星]
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Irritation].name
   kontekst: identyfikator tagu w tekstach: `[Irritation]`
   limit: do 40 znaków
   EN: Tiantui Star [天退星]
   PL: Gwiazda Odwrotu Niebios
158. [Słowo kluczowe [Irritation] — opis] - 턴 시작 시, 잃은 체력 20%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 3)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +2\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 20%)\n- '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경\n- 특정 패턴 시, 이 버프가 신(心) - 천퇴성[天退星]으로 변경
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Irritation].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Damage Up and 1 Power Up for every 20% missing HP on self (max 3 each)\n- Inflict +2 more Tremor Potency with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 20%)\n- Convert the final Coin of 'Triple Slash - Blast' to an Unbreakable Coin\n- This buff changes into Shin (心) - Tiantui Star [天退星] when using a specific pattern
   PL: - Na początku tury za każde 20% utraconego HP zyskuje Wzrost Obrażeń 1 i Wzrost Mocy 1 (maks. po 3)\n- Nakładana wrogom umiejętnościami moc Drżenia +2\n- Jeśli własna szybkość jest wyższa od szybkości celu o co najmniej 3, obrażenia +(różnica szybkości x 5)% (maks. 20%)\n- Ostatnia moneta ‘Potrójnego ciosu - Wybuch’ zmienia się w Niezniszczalną Monetę\n- Przy określonym wzorcu efekt zmienia się w Shin - Gwiazdę Odwrotu Niebios
159. [Słowo kluczowe [HugeIrritation] — nazwa] 신(心) - 천퇴성[天退星]
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=HugeIrritation].name
   kontekst: identyfikator tagu w tekstach: `[HugeIrritation]`
   limit: do 50 znaków
   EN: Shin (心) - Tiantui Star [天退星]
   PL: Shin - Gwiazda Odwrotu Niebios
160. [Słowo kluczowe [HugeIrritation] — opis] - 턴 시작 시, 잃은 체력 15%당 피해량 증가 1, 위력 증가 1 얻음 (각각 최대 5)\n- 적에게 스킬로 부여하는 진동 위력 부여량 +3, 진동 횟수 증가량 +1\n- 자신의 속도가 대상의 속도보다 3 이상 높으면, 피해량 +(대상과의 속도 차이 x 5)% (최대 20%)\n- '이연참-폭', '삼연격-폭'의 마지막 코인이 파괴 불가 코인으로 변경
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=HugeIrritation].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Damage Up and 1 Power Up for every 15% missing HP on self (max 5 each)\n- Inflict +3 more Tremor Potency and +1 more Tremor Count with this unit's Skills\n- If this unit's Speed is faster than the target's by 3 or more, deal +(Speed difference x 5)% damage (max 20%)\n- Convert the final Coins of 'Double Slash - Blast' and 'Triple Slash - Blast' to Unbreakable Coins
   PL: - Na początku tury za każde 15% utraconego HP zyskuje Wzrost Obrażeń 1 i Wzrost Mocy 1 (maks. po 5)\n- Nakładana wrogom umiejętnościami moc Drżenia +3, przyrost licznika Drżenia +1\n- Jeśli własna szybkość jest wyższa od szybkości celu o co najmniej 3, obrażenia +(różnica szybkości x 5)% (maks. 20%)\n- Ostatnie monety ‘Podwójnego cięcia - Wybuch’ i ‘Potrójnego ciosu - Wybuch’ zmieniają się w Niezniszczalne Monety
161. [Słowo kluczowe [ReloadKeepAmmo] — nazwa] 재장전 - 잔탄 유지
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=ReloadKeepAmmo].name
   kontekst: identyfikator tagu w tekstach: `[ReloadKeepAmmo]`
   limit: do 40 znaków
   EN: Reload - Tactical
   PL: Przeładowanie - Zachowanie Naboi
162. [Słowo kluczowe [ReloadKeepAmmo] — opis] - 탄환을 획득 가능한 최대 수치만큼 다시 얻음 (단, 보유한 탄환을 버리지 않음)
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=ReloadKeepAmmo].desc
   limit: do 120 znaków
   EN: - Restore this unit's Ammo to its maximum capacity (does not discard any remaining Ammo)
   PL: - Zyskuje Amunicję ponownie do maksimum (posiadanej Amunicji nie odrzuca)
163. [Słowo kluczowe [BeastEyes_LowMorale] — nazwa] 맹수의 본능 - 사기저하
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BeastEyes_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[BeastEyes_LowMorale]`
   limit: do 50 znaków
   EN: Beastly Instinct - Low Morale
   PL: Instynkt Bestii - Niskie Morale
164. [Słowo kluczowe [BeastEyes_LowMorale] — opis] - 자신보다 남은 체력 비율이 더 높은 대상에게 입히는 피해량이 (체력 비율 차이/2)%만큼 증가 (최대 10%)\n- 턴 시작 시, 최종 위력 증가 1, 피해량 증가 1, 취약 1 얻음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BeastEyes_LowMorale].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals +(HP percentage difference / 2)% damage to targets with higher HP percentages that this unit's (max 10%)\n- Turn Start: gain 1 Final Power Up, 1 Damage Up, and 1 Fragile
   PL: - Obrażenia zadawane celom o wyższym odsetku pozostałego HP rosną o (różnica odsetków HP/2)% (maks. 10%)\n- Na początku tury zyskuje Wzrost Mocy Końcowej 1, Wzrost Obrażeń 1 i Podatność 1
165. [Słowo kluczowe [BeastEyes_Panic] — nazwa] 맹수의 본능 - 패닉
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BeastEyes_Panic].name
   kontekst: identyfikator tagu w tekstach: `[BeastEyes_Panic]`
   limit: do 40 znaków
   EN: Beastly Instinct - Panic
   PL: Instynkt Bestii - Panika
166. [Słowo kluczowe [BeastEyes_Panic] — opis] - 자신보다 남은 체력 비율이 더 높은 대상에게 입히는 피해량이 (체력 비율 차이)%만큼 증가 (최대 25%)\n- 턴 시작 시, 코인 위력 증가 1, 피해량 증가 2, 취약 2 얻음\n- 다음 턴 시작 시, 자신의 잃은 체력 비율 수치만큼 정신력 회복 (최대 25)
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BeastEyes_Panic].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals +(HP percentage difference)% damage to targets with higher HP percentages that this unit's (max 25%)\n- Turn Start: gain 1 Coin Power Up, 2 Damage Up, and 2 Fragile\n- Next Turn Start: heal SP equal to this unit's missing HP percentage (max 25)
   PL: - Obrażenia zadawane celom o wyższym odsetku pozostałego HP rosną o (różnica odsetków HP)% (maks. 25%)\n- Na początku tury zyskuje Wzrost Mocy Monety 1, Wzrost Obrażeń 2 i Podatność 2\n- Na początku następnej tury odzyskuje Poczytalność równą odsetkowi własnego utraconego HP (maks. 25)
167. [Słowo kluczowe [DisengageCombat] — nazwa] 전투 이탈
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=DisengageCombat].name
   kontekst: identyfikator tagu w tekstach: `[DisengageCombat]`
   limit: do 40 znaków
   EN: Escape Battle
   PL: Wycofanie z Walki
168. [Słowo kluczowe [DisengageCombat] — opis] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음)
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=DisengageCombat].desc
   limit: do 150 znaków
   EN: - Turn End: recover from Stagger and escape from the Encounter (excluding forced Staggers; does not count as death)
   PL: - Na koniec tury wychodzi z przełamania i opuszcza walkę (z wyjątkiem wymuszonego przełamania; nie liczy się jako śmierć)
169. [Słowo kluczowe [Chesed_Mercy] — nazwa] 헤세드의 자비
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Chesed_Mercy].name
   kontekst: identyfikator tagu w tekstach: `[Chesed_Mercy]`
   limit: do 40 znaków
   EN: Chesed's Mercy
   PL: Miłosierdzie Chesed
170. [Słowo kluczowe [Chesed_Mercy] — opis] - 모든 캐릭터의 공격 레벨, 방어 레벨이 평균으로 조정됨\n- 아군 인격은 헤세드 효과가 적용된 후 공격 레벨 3, 방어 레벨 6을 추가로 얻음\n- [최초 개방 효과] 헤세드의 자비가 이번 전투 동안 지속됨
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Chesed_Mercy].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Averages the Offense Level and Defense Level of all units\n- After the Chesed effect activates, allied Identities gain 3 Offense Levels and 6 Defense Levels\n- First-time Unleashing Effect: "Chesed's Mercy" lasts for the duration of this Encounter
   PL: - Poziom ataku i poziom obrony wszystkich postaci wyrównują się do średniej\n- Sojusznicze Tożsamości po zastosowaniu efektu Chesed zyskują dodatkowo poziom ataku +3 i poziom obrony +6\n- [Efekt pierwszego otwarcia] Miłosierdzie Chesed trwa do końca tej walki
171. [Słowo kluczowe [Ryoshu_Attackup] — nazwa] 난도질당한 기억
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Ryoshu_Attackup].name
   kontekst: identyfikator tagu w tekstach: `[Ryoshu_Attackup]`
   limit: do 40 znaków
   EN: Mutilated Memory
   PL: Posiekane Wspomnienie
172. [Słowo kluczowe [Ryoshu_Attackup] — opis] [료슈 특수 효과]\n- 이번 전투에서 뇌횡에게 입히는 피해량 +(현재 턴 수 x 2.5)% (최대 30%)
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Ryoshu_Attackup].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Ryōshū Exclusive Effect]\n- Deal +(Current Turn Count x 2.5)% damage against Lei Heng in this Encounter (max 30%)
   PL: [Specjalny efekt Ryōshū]\n- W tej walce obrażenia zadawane Lei Hengowi +(numer obecnej tury x 2,5)% (maks. 30%)
173. [Słowo kluczowe [Honglu_EGOResourceup] — nazwa] 나의 마음과 생각...
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Honglu_EGOResourceup].name
   kontekst: identyfikator tagu w tekstach: `[Honglu_EGOResourceup]`
   limit: do 40 znaków
   EN: My Heart, My Own Thoughts...
   PL: Moje serce i myśli…
174. [Słowo kluczowe [Honglu_EGOResourceup] — opis] [홍루 특수 효과]\n- 이번 전투에서 자신의 스킬 공격 종료 시 해당 속성의 E.G.O 자원 2개를 추가로 얻음 (턴당 1회)
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Honglu_EGOResourceup].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: [Hong Lu Exclusive Effect]\n- For this Encounter: after using a Skill Attack, gain 2 additional E.G.O resources of the Skill's Affinity (once per turn)
   PL: [Specjalny efekt Hong Lu]\n- W tej walce po zakończeniu ataku własną umiejętnością zyskuje dodatkowo 2 zasoby E.G.O jej typu (1 raz na turę)
175. [Słowo kluczowe [BudgetBulletPropellant] — nazwa] 추진탄
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BudgetBulletPropellant].name
   kontekst: identyfikator tagu w tekstach: `[BudgetBulletPropellant]`
   limit: do 40 znaków
   EN: Propellant Ammo
   PL: Nabój Miotający
176. [Słowo kluczowe [BudgetBulletPropellant] — opis] - 특수 탄환\n- 특정 스킬 사용 시 소모\n- 최댓값 : 4
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BudgetBulletPropellant].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Spent by certain Skills\n- Max Stack: 4
   PL: - Specjalna Amunicja\n- Zużywana przy użyciu określonych umiejętności\n- Maks. wartość: 4
177. [Słowo kluczowe [NEgoFleshSpatula_LowMorale] — nazwa] 살점 주걱
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=NEgoFleshSpatula_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[NEgoFleshSpatula_LowMorale]`
   limit: do 40 znaków
   EN: Flesh Scoop
   PL: Łopatka do Mięsa
178. [Słowo kluczowe [NEgoFleshSpatula_LowMorale] — opis] - 사기 저하\n- 턴 시작시 출혈 5 획득, 공격 위력 증가 1 얻음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=NEgoFleshSpatula_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: Gain 5 Bleed and 1 Attack Power Up
   PL: - Niskie morale\n- Na początku tury zyskuje Krwawienie 5 i Wzrost Mocy Ataku 1
179. [Słowo kluczowe [NEgoFleshSpatula_Panic] — nazwa] 살점 주걱
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=NEgoFleshSpatula_Panic].name
   kontekst: identyfikator tagu w tekstach: `[NEgoFleshSpatula_Panic]`
   (powtórzenie elementu 177 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
180. [Słowo kluczowe [NEgoFleshSpatula_Panic] — opis] - 패닉\n- 턴 시작시 출혈 10 획득, 공격 위력 증가 2 얻음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=NEgoFleshSpatula_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: Gain 10 Bleed and 2 Attack Power Up
   PL: - Panika\n- Na początku tury zyskuje Krwawienie 10 i Wzrost Mocy Ataku 2
181. [Słowo kluczowe [LeRegole_LowMorale] — nazwa] 규율
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LeRegole_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[LeRegole_LowMorale]`
   limit: do 40 znaków
   EN: Le Regole
   PL: Dyscyplina
182. [Słowo kluczowe [LeRegole_LowMorale] — opis] - 사기 저하\n- 전 턴에 진동을 2 이상 부여 했다면, 나태 피해량 증가 1 획득,\n- 전 턴에 화상을 2 이상 부여 했다면, 분노 피해량 증가 1 획득,\n- 아무것도 부여하지 못했으면, 방어 레벨 감소 2 얻음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LeRegole_LowMorale].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- If this unit inflicted 2+ Tremor last turn, gain 1 Sloth DMG Up\n- If this unit inflicted 2+ Burn last turn, gain 1 Wrath DMG Up\n- If this unit failed to inflict anything, gain 2 Defense Level Down
   PL: - Niskie morale\n- Jeśli w poprzedniej turze nakłada co najmniej 2 Drżenia, zyskuje Wzrost Obrażeń od Lenistwa 1,\n- jeśli w poprzedniej turze nakłada co najmniej 2 Oparzenia, zyskuje Wzrost Obrażeń od Gniewu 1,\n- jeśli nic nie nałożono, zyskuje Spadek Poziomu Obrony 2
183. [Słowo kluczowe [LeRegole_Panic] — nazwa] 규율
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LeRegole_Panic].name
   kontekst: identyfikator tagu w tekstach: `[LeRegole_Panic]`
   (powtórzenie elementu 181 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
184. [Słowo kluczowe [LeRegole_Panic] — opis] - 패닉\n- 전 턴에 진동을 2 이상 부여 했다면, 나태 피해량 증가 2 획득,\n- 전 턴에 화상을 2 이상 부여 했다면, 분노 피해량 증가 2 획득,\n- 아무것도 부여하지 못했으면, 방어 레벨 감소 3 얻음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LeRegole_Panic].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- If this unit inflicted 2+ Tremor last turn, gain 2 Sloth DMG Up\n- If this unit inflicted 2+ Burn last turn, gain 2 Wrath DMG Up\n- If this unit failed to inflict anything, gain 3 Defense Level Down
   PL: - Panika\n- Jeśli w poprzedniej turze nakłada co najmniej 2 Drżenia, zyskuje Wzrost Obrażeń od Lenistwa 2,\n- jeśli w poprzedniej turze nakłada co najmniej 2 Oparzenia, zyskuje Wzrost Obrażeń od Gniewu 2,\n- jeśli nic nie nałożono, zyskuje Spadek Poziomu Obrony 3
185. [Słowo kluczowe [GazeReplica] — nazwa] 시선
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GazeReplica].name
   kontekst: identyfikator tagu w tekstach: `[GazeReplica]`
   limit: do 40 znaków
   EN: Gaze
   PL: Spojrzenie
186. [Słowo kluczowe [GazeReplica] — opis] - 최대치 : 7\n- 수치 1당 가환에게 받는 피해량과 가하는 피해량 모두 +10%\n- 수치가 7이 되면 경멸로 변경됨
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GazeReplica].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 7\n- Take and deal +10% damage from and against Jia Huan\n- At 7 Stack, converts to Contempt
   PL: - Maks.: 7\n- Za każdy punkt wartości obrażenia otrzymywane od Jia Huana i zadawane mu +10%\n- Gdy wartość osiągnie 7, zmienia się w Pogardę
187. [Słowo kluczowe [ContemptReplica] — nazwa] 경멸
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=ContemptReplica].name
   kontekst: identyfikator tagu w tekstach: `[ContemptReplica]`
   limit: do 40 znaków
   EN: Contempt
   PL: Pogarda
188. [Słowo kluczowe [ContemptReplica] — opis] - 최대치 : 1\n- 가환에게 받는 피해량과 가하는 피해량 -50%\n- 경멸이 있는 대상은 시선을 얻을 수 없음\n- 턴 종료시 소멸
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=ContemptReplica].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Take and deal -50% damage from and against Jia Huan\n- Targets with Contempt cannot gain Gaze\n- Expires at Turn End
   PL: - Maks. wartość: 1\n- Obrażenia otrzymywane od Jia Huana i mu zadawane -50%\n- Cel z Pogardą nie może zyskać Spojrzenia\n- Znika na koniec tury
189. [Słowo kluczowe [GraspReplica] — nazwa] 손아귀
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GraspReplica].name
   kontekst: identyfikator tagu w tekstach: `[GraspReplica]`
   limit: do 40 znaków
   EN: Grasp
   PL: Uchwyt
190. [Słowo kluczowe [GraspReplica] — opis] - 최대치 : 4\n- 턴 종료시 다음 턴에 속박 10 얻음\n- 턴 종료시 수치 1 감소
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GraspReplica].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Turn End: gain 10 Bind next turn\n- Turn End: lose 1 Stack
   PL: - Maks. wartość: 4\n- Na koniec tury zyskuje na następną turę Spętanie 10\n- Na koniec tury wartość -1
191. [Słowo kluczowe [EgoErodeReplica] — nazwa] E.G.O 침식 - N사
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=EgoErodeReplica].name
   kontekst: identyfikator tagu w tekstach: `[EgoErodeReplica]`
   limit: do 40 znaków
   EN: E.G.O Corrosion - N Corp.
   PL: Korozja E.G.O - N Corp.
192. [Słowo kluczowe [EgoErodeReplica] — opis] - 최대치 : 10\n- 턴 시작시마다 아래 효과 적용\n· 수치만큼 정신력 감소\n· 수치 3당 공격 위력 증가 1 얻음\n- 수치가 최대치면 턴 종료시 최대 체력의 5%만큼 피해
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=EgoErodeReplica].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- The following effects activate at every Turn Start:\n· Lose SP by the effect's Stack\n· Gain 1 Attack Power Up for every 3 Stack\n- At Max Stack, take 5% HP damage at Turn End
   PL: - Maks. wartość: 10\n- Na początku każdej tury:\n· traci Poczytalność równą wartości\n· za każde 3 punkty wartości zyskuje Wzrost Mocy Ataku 1\n- Przy maks. wartości na koniec tury obrażenia równe 5% maks. HP
193. [Słowo kluczowe [BoseProjektilReplica] — nazwa] 찢어진 추억
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BoseProjektilReplica].name
   kontekst: identyfikator tagu w tekstach: `[BoseProjektilReplica]`
   limit: do 40 znaków
   EN: Torn Memory
   PL: Rozdarte Wspomnienia
194. [Słowo kluczowe [BoseProjektilReplica] — opis] 최대치: 7
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=BoseProjektilReplica].desc
   limit: do 120 znaków
   EN: Max Stack: 7
   PL: Maks. wartość: 7
195. [Słowo kluczowe [EgoErodeContempt_LowMorale] — nazwa] 여린 금으로 주조한 마음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=EgoErodeContempt_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[EgoErodeContempt_LowMorale]`
   limit: do 40 znaków
   EN: Soft Goldcasted Heart
   PL: Serce Odlane z Miękkiego Złota
196. [Słowo kluczowe [EgoErodeContempt_LowMorale] — opis] - 사기 저하\n- 턴 시작시 공격 위력 증가 1, 취약 1 얻음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=EgoErodeContempt_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Attack Power Up and 1 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Mocy Ataku 1, Podatność 1
197. [Słowo kluczowe [EgoErodeContempt_Panic] — nazwa] 여린 금으로 주조한 마음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=EgoErodeContempt_Panic].name
   kontekst: identyfikator tagu w tekstach: `[EgoErodeContempt_Panic]`
   (powtórzenie elementu 195 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
198. [Słowo kluczowe [EgoErodeContempt_Panic] — opis] - 패닉\n- 턴 시작시 공격 위력 증가 2, 취약 2 얻음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=EgoErodeContempt_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Attack Power Up and 2 Fragile
   PL: - Panika\n- Na początku tury zyskuje Wzrost Mocy Ataku 2, Podatność 2
199. [Słowo kluczowe [EgoErodeMemory_LowMorale] — nazwa] 새 시대로 향하는 마음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=EgoErodeMemory_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[EgoErodeMemory_LowMorale]`
   limit: do 40 znaków
   EN: Heart Toward the New Era
   PL: Serce Zwrócone ku Nowej Erze
200. [Słowo kluczowe [EgoErodeMemory_LowMorale] — opis] - 사기 저하\n- 공격 적중시 자신의 정신력 3 소모, 침잠 2 부여
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=EgoErodeMemory_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- On Hit, consume 3 SP on self to inflict 2 Sinking
   PL: - Niskie morale\n- Przy trafieniu traci 3 pkt Poczytalności i nakłada Zatonięcie 2
201. [Słowo kluczowe [EgoErodeMemory_Panic] — nazwa] 새 시대로 향하는 마음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=EgoErodeMemory_Panic].name
   kontekst: identyfikator tagu w tekstach: `[EgoErodeMemory_Panic]`
   (powtórzenie elementu 199 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Słowo kluczowe [EgoErodeMemory_Panic] — opis] - 패닉\n- 공격 적중시 침잠 3 부여, 침잠 1 얻음
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=EgoErodeMemory_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- On Hit, inflict 3 Sinking and gain 1 Sinking
   PL: - Panika\n- Przy trafieniu nakłada Zatonięcie 3, zyskuje Zatonięcie 1
203. [Słowo kluczowe [PileObedient] — nazwa] 쌓이는 순종
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=PileObedient].name
   kontekst: identyfikator tagu w tekstach: `[PileObedient]`
   limit: do 40 znaków
   EN: Heaping Obedience
   PL: Rosnące Posłuszeństwo
204. [Słowo kluczowe [PileObedient] — opis] - 턴 종료 시 수치가 3이면, 다음 턴에 이 효과가 공허한 순종으로 변경됨
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=PileObedient].desc
   limit: do 120 znaków
   EN: - Turn End: at 3 Stack, convert this effect to Hollow Obedience next turn
   PL: - Jeśli na koniec tury wartość wynosi 3, w następnej turze efekt zmienia się w Puste Posłuszeństwo
205. [Słowo kluczowe [Obedient] — nazwa] 공허한 순종
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Obedient].name
   kontekst: identyfikator tagu w tekstach: `[Obedient]`
   limit: do 40 znaków
   EN: Hollow Obedience
   PL: Puste Posłuszeństwo
206. [Słowo kluczowe [Obedient] — opis] - 가모와 합 진행 시 합 위력 -2\n- 이 캐릭터의 정신력이 45가 되거나 수치가 0이 되면 해제됨\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Obedient].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Clash Power -2 in Clashes against Jia Mu\n- Expires when this unit's SP reaches 45, or when the Stack drops to 0\n- Turn End: lose 1 Stack
   PL: - W starciu z Jia Mu siła starcia -2\n- Znika, gdy Poczytalność tej postaci osiągnie 45 lub wartość spadnie do 0\n- Na koniec tury wartość -1
207. [Słowo kluczowe [ExpensiveJade] — nazwa] 보옥요람
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=ExpensiveJade].name
   kontekst: identyfikator tagu w tekstach: `[ExpensiveJade]`
   limit: do 40 znaków
   EN: Precious Jade's Cradle
   PL: Nefrytowa Kołyska
208. [Słowo kluczowe [ExpensiveJade] — opis] - 버프, 체력, 정신력이 갱신되지 않는 행동 불가능 상태가 되고, 이 캐릭터와 연결된 보옥이 생성됨
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=ExpensiveJade].desc
   limit: do 170 znaków
   EN: - Enter an 'Immobilized' state where this unit's buffs, HP, and SP cannot be changed. Forms a Precious Jade connected to this unit
   PL: - Stan unieruchomienia, w którym wzmocnienia, HP i Poczytalność się nie zmieniają; powstaje Baoyu połączone z tą postacią
209. [Słowo kluczowe [FamilyTreasure] — nazwa] 폭발유희
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=FamilyTreasure].name
   kontekst: identyfikator tagu w tekstach: `[FamilyTreasure]`
   limit: do 40 znaków
   EN: Explosive Amusement
   PL: Wybuchowa Zabawa
210. [Słowo kluczowe [FamilyTreasure] — opis] - 턴 종료 시\n· 기본 값 : 1\n· 이 유닛과 연결된 캐릭터의 체력이 최대 체력의 25%만큼 회복, 정신력 20 감소\n· 수치 1 증가\n· 수치가 3이면, 자폭 스킬을 사용함. 이 캐릭터가 자폭으로 사망한 경우, 갇혀있던 캐릭터에게 다음 턴에 공허한 순종 3을 부여함
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=FamilyTreasure].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Turn End:\n· Base Stack: 1\n· The unit connected to this unit heals 25% HP and loses 20 SP\n· Gain 1 Stack\n· At 3 Stack, use a self-detonation Skill. If this unit is killed by self-detonation, inflict the caged character with 3 Hollow Obedience next turn
   PL: - Na koniec tury\n· wartość bazowa: 1\n· postać połączona z tą jednostką odzyskuje HP równe 25% maks. HP, Poczytalność -20\n· wartość +1\n· przy wartości 3 używa umiejętności samozniszczenia. Jeśli ta postać zginie od samozniszczenia, nakłada na następną turę na uwięzioną postać Puste Posłuszeństwo 3
211. [Słowo kluczowe [OutpouringAnger] — nazwa] 발악
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=OutpouringAnger].name
   kontekst: identyfikator tagu w tekstach: `[OutpouringAnger]`
   limit: do 40 znaków
   EN: Rampage
   PL: Ostatni Zryw
212. [Słowo kluczowe [OutpouringAnger] — opis] - ‘너희는 그 눈의 힘과 특별함을 아직도 한참을 모르고 있구나’ 스킬의 메인 공격 대상이 홍루면, 해당 스킬의 모든 코인이 스킬 효과를 무시하고 파괴 불가 코인이 됨
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=OutpouringAnger].desc
   limit: do 250 znaków
   EN: - If the 'You do not know the fathoms of the eye's powers, its special nature' Skill's main target is Hong Lu, ignore all Skill effects and convert all Coins on that Skill to Unbreakable Coins
   PL: - Jeśli głównym celem umiejętności ‘Wciąż nie Pojmujesz Potęgi i Wyjątkowości Tego Oka’ jest Hong Lu, wszystkie jej monety pomijają efekty umiejętności i stają się Niezniszczalnymi Monetami
213. [Słowo kluczowe [Honglu_Xi] — nazwa] 기쁨
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Honglu_Xi].name
   kontekst: identyfikator tagu w tekstach: `[Honglu_Xi]`
   limit: do 40 znaków
   EN: Happiness
   PL: Radość
214. [Słowo kluczowe [Honglu_Xi] — opis] - 홍루의 합 위력 +1\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n- 이번 페이즈에서 1회 보옥 상태가 되지 않음. 보옥 상태로 만드는 스킬과 합 진행 시 합 위력 +5, 해당 스킬과 합에서 승리한 경우, 보옥 상태가 되지 않고 자신의 흐트러짐 해제, 가모의 정신력 10 감소, 가모에게 취약 2 부여\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Honglu_Xi].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Clash Power +1\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\n- Nullfies the effect that turns this unit into a Precious Jade once. When clashing against Skills that turns this unit into a Precious Jade, Clash Power +5; if this unit wins that Clash, this unit does not become a Precious Jade, recovers from Stagger, reduces Jia Mu's SP by 10, and inflicts 2 Fragile against Jia Mu\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Siła starcia Hong Lu +1\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\n- W tej fazie 1 raz nie wpada w stan Baoyu. W starciu z umiejętnością wprawiającą w stan Baoyu siła starcia +5; po wygraniu z nią starcia nie wpada w stan Baoyu, wychodzi z przełamania, Poczytalność Jia Mu -10, nakłada na Jia Mu Podatność 2\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
215. [Słowo kluczowe [Honglu_Le] — nazwa] 기쁨, 즐거움
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Honglu_Le].name
   kontekst: identyfikator tagu w tekstach: `[Honglu_Le]`
   limit: do 40 znaków
   EN: Happiness, Joy
   PL: Radość, Uciecha
216. [Słowo kluczowe [Honglu_Le] — opis] - 홍루의 최종 위력 +1\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Honglu_Le].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Final Power +1\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa Hong Lu +1\n- Po wygranym starciu sojusznik z najniższą Poczytalnością (wliczając siebie) odzyskuje 5 pkt Poczytalności\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
217. [Słowo kluczowe [Honglu_Ai] — nazwa] 기쁨, 즐거움, 슬픔
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Honglu_Ai].name
   kontekst: identyfikator tagu w tekstach: `[Honglu_Ai]`
   limit: do 40 znaków
   EN: Happiness, Joy, Sorrow
   PL: Radość, Uciecha, Żal
218. [Słowo kluczowe [Honglu_Ai] — opis] - 홍루의 최종 위력 +3\n- 합 승리 시, 정신력이 가장 낮은 아군 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Honglu_Ai].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Final Power +3\n- On Clash Win, heal 5 SP for 1 ally with the least SP (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa Hong Lu +3\n- Po wygranym starciu sojusznik z najniższą Poczytalnością (wliczając siebie) odzyskuje 5 pkt Poczytalności\n- Jeśli zginął sojusznik, na koniec tury pozostali sojusznicy zyskują na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
219. [Słowo kluczowe [Honglu_Nu] — nazwa] 기쁨, 즐거움, 슬픔, 분노
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Honglu_Nu].name
   kontekst: identyfikator tagu w tekstach: `[Honglu_Nu]`
   limit: do 50 znaków
   EN: Happiness, Joy, Sorrow, Wrath
   PL: Radość, Uciecha, Żal, Gniew
220. [Słowo kluczowe [Honglu_Nu] — opis] - 홍루의 최종 위력 +5\n- 매 턴 시작 시 모든 아군의 정신력 5 회복 (자신 포함)\n- 아군이 사망한 경우, 턴 종료 시 남은 아군이 다음 턴에 공격 위력 증가 1을 얻음 (턴 당 1회)\n- 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 홍루의 체력이 1이 되는 피해를 받았을 때, 사망하지 않고 최대 체력의 50%만큼 체력을 회복함\n- 이번 전투에서 누적으로 잃은 체력 비율의 30%만큼 피해량 증가 (최대 100%)\n가모와 합 승리 시 수량이 가장 부족한 E.G.O 자원 중 무작위 속성의 자원을 1개씩, 총 3개 획득
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=Honglu_Nu].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Hong Lu's Final Power +5\n- Allies heal 5 SP at every Turn Start (including this unit)\n- When an ally is killed, the remaining allies at Turn End gain 1 Attack Power Up next turn (once per turn)\n- When there are 1 or more surviving allies in this Encounter: upon taking fatal damage, Hong Lu does not die and heals 50% HP instead\n- Increases damage dealt by 30% of the total HP percentage this unit has cumulatively lost during this Encounter (max 100%)\nOn Clash Win against Jia Mu, gain 1 random E.G.O Resource each from 3 of the E.G.O Affinities with the least amount of resources
   PL: - Moc końcowa Hong Lu +5\n- Na początku każdej tury wszyscy sojusznicy (wliczając siebie) odzyskują 5 pkt Poczytalności\n- Jeśli zginął sojusznik, na koniec tury pozostali sojusznicy zyskują na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\n- Jeśli w tej walce żyje co najmniej 1 inny sojusznik, po obrażeniach sprowadzających HP do 1 Hong Lu nie ginie i odzyskuje HP równe 50% maks. HP\n- Obrażenia rosną o 30% procentu HP utraconego łącznie w tej walce (maks. 100%)\nPo wygranym starciu z Jia Mu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych
221. [Słowo kluczowe [SupremeEternalLife] — nazwa] 지고한 불사
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=SupremeEternalLife].name
   kontekst: identyfikator tagu w tekstach: `[SupremeEternalLife]`
   limit: do 40 znaków
   EN: Sublime Immortality
   PL: Najwyższa Nieśmiertelność
222. [Słowo kluczowe [SupremeEternalLife] — opis] - 턴 시작 시 가모의 본체와 모든 부위에 각 최대 체력의 5%만큼 보호막 부여
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=SupremeEternalLife].desc
   limit: do 120 znaków
   EN: - Turn Start: Jia Mu's Core and every Part gain 5% of each of their max HP as Shield
   PL: - Na początku tury Korpus i wszystkie części Jia Mu otrzymują Tarczę równą 5% ich maks. HP
223. [Słowo kluczowe [ImperfectEternalLife] — nazwa] 불완전한 불사
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=ImperfectEternalLife].name
   kontekst: identyfikator tagu w tekstach: `[ImperfectEternalLife]`
   limit: do 40 znaków
   EN: Imperfect Immortality
   PL: Niedoskonała Nieśmiertelność
224. [Słowo kluczowe [ImperfectEternalLife] — opis] - 가모의 특정 스킬에 피격 시 흡수 당함\n- 이 효과가 가모에게 부여된 경우, 수치당 취약 1 얻고, 수치가 5면, 흐트러짐 상태가 됨
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=ImperfectEternalLife].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Absorbed when struck by certain Skills of Jia Mu\n- If this effect was inflicted against Jia Mu, gain 1 Fragile per Stack; at 5 Stack, become Staggered
   PL: - Po przyjęciu ciosu określoną umiejętnością Jia Mu zostaje wchłonięte\n- Gdy ten efekt nałożono na Jia Mu: za każdy punkt wartości zyskuje Podatność 1, przy wartości 5 wpada w przełamanie
225. [Słowo kluczowe [GoldenBoughSync] — nazwa] 부감응
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GoldenBoughSync].name
   kontekst: identyfikator tagu w tekstach: `[GoldenBoughSync]`
   limit: do 40 znaków
   EN: Malattunement
   PL: Rozstrojenie
226. [Słowo kluczowe [GoldenBoughSync] — opis] - 기본 공격 레벨 +2, 기본 방어 레벨 +2
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GoldenBoughSync].desc
   limit: do 120 znaków
   EN: - Base Offense Level +2, Base Defense Level +2
   PL: - Bazowy poziom ataku +2, bazowy poziom obrony +2
227. [Słowo kluczowe [GoldenBoughSyncDistorted] — nazwa] 괴력난신
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GoldenBoughSyncDistorted].name
   kontekst: identyfikator tagu w tekstach: `[GoldenBoughSyncDistorted]`
   limit: do 60 znaków
   EN: Supernatural, Strength, Chaos, and Spirits
   PL: Dziwy, Siła, Zamęt i Duchy
228. [Słowo kluczowe [GoldenBoughSyncDistorted] — opis] - 기본 공격 레벨 +4, 기본 방어 레벨 +4
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GoldenBoughSyncDistorted].desc
   limit: do 120 znaków
   EN: - Base Offense Level +4, Base Defense Level +4
   PL: - Bazowy poziom ataku +4, bazowy poziom obrony +4
229. [Słowo kluczowe [LastingHongwonWill_LowMorale] — nazwa] 계승된 홍원의 뜻
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LastingHongwonWill_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[LastingHongwonWill_LowMorale]`
   limit: do 40 znaków
   EN: Inherited Will of Hongyuan
   PL: Odziedziczona Wola Hongyuan
230. [Słowo kluczowe [LastingHongwonWill_LowMorale] — opis] - 사기저하\n- 공격 위력 증가 2, 속박 1 얻음\n- 홍루에게 몸통 부위가 합 패배 시 다음 턴에 몸통 부위가 피해량 증가 1, 취약 1 얻음 (턴 당 1회)
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LastingHongwonWill_LowMorale].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 2 Attack Power Up and 1 Bind\n- When the Body Part loses a Clash against Hong Lu: the Body Part gains 1 Damage Up and 1 Fragile next turn (once per turn)
   PL: - Niskie morale\n- Zyskuje Wzrost Mocy Ataku 2, Spętanie 1\n- Gdy Tułów przegra starcie z Hong Lu, zyskuje na następną turę Wzrost Obrażeń 1, Podatność 1 (1 raz na turę)
231. [Słowo kluczowe [LastingHongwonWill_Panic] — nazwa] 계승된 홍원의 뜻
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LastingHongwonWill_Panic].name
   kontekst: identyfikator tagu w tekstach: `[LastingHongwonWill_Panic]`
   (powtórzenie elementu 229 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
232. [Słowo kluczowe [LastingHongwonWill_Panic] — opis] - 패닉\n- 공격 위력 증가 2, 속박 2 얻음\n- 홍루에게 몸통 부위가 합 패배 시 다음 턴에 몸통 부위가 피해량 증가 2, 취약 2 얻음 (턴 당 1회)
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LastingHongwonWill_Panic].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Attack Power Up and 2 Bind\n- When the Body Part loses a Clash against Hong Lu: the Body Part gains 2 Damage Up and 2 Fragile next turn (once per turn)
   PL: - Panika\n- Zyskuje Wzrost Mocy Ataku 2, Spętanie 2\n- Gdy Tułów przegra starcie z Hong Lu, zyskuje na następną turę Wzrost Obrażeń 2, Podatność 2 (1 raz na turę)
233. [Słowo kluczowe [LongLastingHongwonWill_LowMorale] — nazwa] 유구히 계승될 홍원의 뜻
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LongLastingHongwonWill_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[LongLastingHongwonWill_LowMorale]`
   limit: do 60 znaków
   EN: Infinitely Bequeathing Will of Hongyuan
   PL: Wola Hongyuan Dziedziczona po Wieki
234. [Słowo kluczowe [LongLastingHongwonWill_LowMorale] — opis] - 사기저하\n- 공격 위력 증가 2, 취약 1 얻음\n- 자신이 생성한 유닛이 방어 레벨 감소 3 얻음\n- 가하는 피해량 20% 증가. 가마 부위의 체력이 0이면, 대신 가하는 피해량 10% 감소
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LongLastingHongwonWill_LowMorale].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 2 Attack Power Up and 1 Fragile\n- Units generated by this unit gain 3 Defense Level Down\n- Deal +20% damage. If the Palanquin Part's HP drops to 0, deal -10% damage instead
   PL: - Niskie morale\n- Zyskuje Wzrost Mocy Ataku 2, Podatność 1\n- Jednostki stworzone przez tę postać zyskują Spadek Poziomu Obrony 3\n- Zadawane obrażenia +20%. Jeśli HP części Lektyka wynosi 0, zamiast tego zadawane obrażenia -10%
235. [Słowo kluczowe [LongLastingHongwonWill_Panic] — nazwa] 유구히 계승될 홍원의 뜻
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LongLastingHongwonWill_Panic].name
   kontekst: identyfikator tagu w tekstach: `[LongLastingHongwonWill_Panic]`
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
236. [Słowo kluczowe [LongLastingHongwonWill_Panic] — opis] - 패닉\n- 공격 위력 증가 2, 취약 2 얻음\n- 자신이 생성한 유닛이 방어 레벨 감소 6 얻음\n- 가하는 피해량 30% 증가. 가마 부위의 체력이 0이면, 대신 가하는 피해량 15% 감소
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=LongLastingHongwonWill_Panic].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Attack Power Up and 2 Fragile\n- Units generated by this unit gain 6 Defense Level Down\n- Deal +30% damage. If the Palanquin Part's HP drops to 0, deal -15% damage instead
   PL: - Panika\n- Zyskuje Wzrost Mocy Ataku 2, Podatność 2\n- Jednostki stworzone przez tę postać zyskują Spadek Poziomu Obrony 6\n- Zadawane obrażenia +30%. Jeśli HP części Lektyka wynosi 0, zamiast tego zadawane obrażenia -15%
237. [Słowo kluczowe [YisangParryGubo] — nazwa] 책임감
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=YisangParryGubo].name
   kontekst: identyfikator tagu w tekstach: `[YisangParryGubo]`
   limit: do 40 znaków
   EN: Responsibility
   PL: Poczucie Odpowiedzialności
238. [Słowo kluczowe [YisangParryGubo] — opis] 구보와 합을 진행할 때, 합 위력 +2
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=YisangParryGubo].desc
   limit: do 120 znaków
   EN: In Clashes against Gubo, Clash Power +2
   PL: W starciu z Gubo siła starcia +2
239. [Słowo kluczowe [HongluParryGahwan] — nazwa] 마주하려는 의지
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=HongluParryGahwan].name
   kontekst: identyfikator tagu w tekstach: `[HongluParryGahwan]`
   limit: do 40 znaków
   EN: The Will to Confront
   PL: Wola Stawienia Czoła
240. [Słowo kluczowe [HongluParryGahwan] — opis] 가환과 합을 진행할 때, 합 위력 +2
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=HongluParryGahwan].desc
   limit: do 120 znaków
   EN: In Clashes against Jia Huan, Clash Power +2
   PL: W starciu z Jia Huanem siła starcia +2
241. [Słowo kluczowe [GahwanEgoContempt] — nazwa] 불안정 E.G.O 감응 - 경멸
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GahwanEgoContempt].name
   kontekst: identyfikator tagu w tekstach: `[GahwanEgoContempt]`
   limit: do 50 znaków
   EN: Volatile E.G.O Attunement - Contempt
   PL: Niestabilne Dostrojenie E.G.O - Pogarda
242. [Słowo kluczowe [GahwanEgoContempt] — opis] - N사에서 추출한 E.G.O 장비. 적성에는 맞으나 경험은 적어 아직 사용에 익숙하지 않다.\n- 최대값 : 5\n- 공격 레벨, 방어 레벨 -7\n- 합 승리 시 수치 1 증가\n- 수치 1 당 공격 레벨 1 감소, 방어 레벨 1 증가\n- 수치가 최대치면, 다음 턴에 보호 2를 얻고 수치 0으로 초기화
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GahwanEgoContempt].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - E.G.O Gear extracted by N Corp. While the user meets the aptitude requirements, the lack of experience may cause issues.\n- Max Stack: 5\n- Offense Level, Defense Level -7\n- On Clash Win, gain 1 Stack\n- Lose 1 Offense Level and gain 1 Defense Level for every Stack\n- At Max Stack: next turn, gain 2 Protection and reset the Stack to 0
   PL: - Sprzęt E.G.O wydobyty przez N Corp. Użytkownik ma predyspozycje, lecz mało doświadczenia i jeszcze nie przywykł.\n- Maks. wartość: 5\n- Poziom ataku i obrony -7\n- Po wygranym starciu wartość +1\n- Za każdy punkt wartości poziom ataku -1, poziom obrony +1\n- Przy maks. wartości zyskuje na następną turę Ochronę 2, a wartość wraca do 0
243. [Słowo kluczowe [GuboEgoShooter] — nazwa] 불안정 E.G.O 감응 - 흉탄
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GuboEgoShooter].name
   kontekst: identyfikator tagu w tekstach: `[GuboEgoShooter]`
   limit: do 60 znaków
   EN: Volatile E.G.O Attunement - Fell Bullet
   PL: Niestabilne Dostrojenie E.G.O - Złowieszcza Kula
244. [Słowo kluczowe [GuboEgoShooter] — opis] - N사에서 추출한 E.G.O 장비. 적성에는 맞으나 경험은 적어 아직 사용에 익숙하지 않다.\n- 최대값 : 5\n- 공격 레벨, 방어 레벨  -2\n- 합 패배 시 수치 1 증가\n- 수치 1 당 공격 레벨 1 증가, 방어 레벨 1 감소\n- 수치가 최대치면, 다음 턴에 피해량 증가 2를 얻고 수치 0으로 초기화
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=GuboEgoShooter].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - E.G.O Gear extracted by N Corp. While the user meets the aptitude requirements, the lack of experience may cause issues.\n- Max Stack: 5\n- Offense Level, Defense Level -2\n- On Clash Lose, gain 1 Stack\n- Gain 1 Offense Level and lose 1 Defense Level for every Stack\n- At Max Stack: next turn, gain 2 Damage Up and reset the Stack to 0
   PL: - Sprzęt E.G.O wydobyty przez N Corp. Użytkownik ma predyspozycje, lecz mało doświadczenia i jeszcze nie przywykł.\n- Maks. wartość: 5\n- Poziom ataku i obrony -2\n- Po przegranym starciu wartość +1\n- Za każdy punkt wartości poziom ataku +1, poziom obrony -1\n- Przy maks. wartości zyskuje na następną turę Wzrost Obrażeń 2, a wartość wraca do 0
245. [Słowo kluczowe [FellBulletMarkReplica] — nazwa] 징표
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=FellBulletMarkReplica].name
   kontekst: identyfikator tagu w tekstach: `[FellBulletMarkReplica]`
   limit: do 40 znaków
   EN: Stigmatized
   PL: Piętno
246. [Słowo kluczowe [FellBulletMarkReplica] — opis] - 구보의 표적이 됨\n- 턴 종료시 제거됨
   źródło: BattleKeywords-a1c8p3.json :: dataList[id=FellBulletMarkReplica].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Tageted by Gubo\n- Expires at Turn End
   PL: - Cel Gubo\n- Znika na koniec tury

## Słowa kluczowe bitwy — BattleKeywords-a1c9114
- plik gry: `BattleKeywords-a1c9114.json` (opisy wyświetlane w dymkach pomocy podczas walki)

247. [Słowo kluczowe [A1c971a] — nazwa] 끓어오르는 분노
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971a].name
   kontekst: identyfikator tagu w tekstach: `[A1c971a]`
   limit: do 40 znaków
   EN: Boiling Wrath
   PL: Wrzący Gniew
248. [Słowo kluczowe [A1c971a] — opis] 매 턴 시작 시, 턴 수만큼 화상을 얻음.
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971a].desc
   limit: do 120 znaków
   EN: Every Turn Start: gain Burn equal to Turn Count
   PL: Na początku każdej tury zyskuje Oparzenie równe liczbie tur.
249. [Słowo kluczowe [A1c971b] — nazwa] 퍼져나가는 우울
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971b].name
   kontekst: identyfikator tagu w tekstach: `[A1c971b]`
   limit: do 40 znaków
   EN: Propagating Gloom
   PL: Rozlewające się Przygnębienie
250. [Słowo kluczowe [A1c971b] — opis] 턴 종료 시, 수치가 1이라면 체력이 가장 적은 적에게 자신의 현재 체력만큼 피해를 입히고 사망함\n턴 종료 시, 1 감소
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971b].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: at 1 Stack, inflict damage equal to this unit's current HP against the enemy with the least HP, then die\nReduced by 1 at Turn End
   PL: Jeśli na koniec tury wartość wynosi 1, zadaje wrogowi z najniższym HP obrażenia równe własnemu aktualnemu HP i ginie\nNa koniec tury wartość -1
251. [Słowo kluczowe [A1c971c] — nazwa] 계속되는 탐식
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971c].name
   kontekst: identyfikator tagu w tekstach: `[A1c971c]`
   limit: do 40 znaków
   EN: Perpetuating Gluttony
   PL: Nieustające Obżarstwo
252. [Słowo kluczowe [A1c971c] — opis] 턴 시작 시, 진행된 턴 수 2당 체력 회복량 증가 1 얻음 (최대 5)\n턴 시작 시, 회복한 체력량 10당 피해량 증가 1, 합 위력 증가 1 얻음 (최대 5)\n\n회복한 체력량: {0}
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971c].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Turn Start: gain 1 HP heal boost every 2 turns (max 5)\nTurn Start: gain 1 Damage Up and 1 Clash Power Up for every 10 HP healed (max 5)\n\nHP Healed: {0}
   PL: Na początku tury co 2 minione tury zyskuje Wzmocnienie Leczenia HP 1 (maks. 5)\nNa początku tury za 10 pkt odzyskanego HP zyskuje Wzrost Obrażeń 1 i Wzrost Siły Starcia 1 (maks. 5)\n\nUleczone HP: {0}
253. [Słowo kluczowe [A1c971d] — nazwa] 뱉어내는 호흡
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971d].name
   kontekst: identyfikator tagu w tekstach: `[A1c971d]`
   limit: do 40 znaków
   EN: Gasping Breath
   PL: Wyrzucany Oddech
254. [Słowo kluczowe [A1c971d] — opis] 호흡을 얻을 때, 호흡 추가 3 얻음 혹은 호흡 횟수 추가 2 증가
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971d].desc
   limit: do 120 znaków
   EN: When gaining Poise, gain 3 additional Poise or +2 additional Poise Count
   PL: Przy zyskiwaniu Oddechu zyskuje dodatkowo Oddech 3 lub licznik Oddechu rośnie o dodatkowe 2
255. [Słowo kluczowe [A1c971e] — nazwa] 상처속의 상처
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971e].name
   kontekst: identyfikator tagu w tekstach: `[A1c971e]`
   limit: do 40 znaków
   EN: Wounded Wound
   PL: Rana w Ranie
256. [Słowo kluczowe [A1c971e] — opis] 적중시, 출혈 추가 2 부여 혹은 출혈 횟수 추가 1 증가
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971e].desc
   limit: do 120 znaków
   EN: On Hit, inflict 2 additional Bleed or +1 additional Bleed Count
   PL: Przy trafieniu dodatkowo nakłada Krwawienie 2 lub zwiększa licznik Krwawienia o dodatkowe 1
257. [Słowo kluczowe [A1c971f] — nazwa] 게으른 나태
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971f].name
   kontekst: identyfikator tagu w tekstach: `[A1c971f]`
   limit: do 40 znaków
   EN: Lazy Sloth
   PL: Leniwe Lenistwo
258. [Słowo kluczowe [A1c971f] — opis] 턴 종료 시 1 감소.\n0이 되면, EX클리어 실패.
   źródło: BattleKeywords-a1c9114.json :: dataList[id=A1c971f].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Reduced by 1 at Turn End.\nFails Extra Condition at 0
   PL: Na koniec tury wartość -1.\nGdy spadnie do 0, ukończenie EX się nie powiedzie.

## Słowa kluczowe bitwy — BattleKeywords-a1c9116
- plik gry: `BattleKeywords-a1c9116.json` (opisy wyświetlane w dymkach pomocy podczas walki)

259. [Słowo kluczowe [BurstAgility] — nazwa] 주살【신속】
   źródło: BattleKeywords-a1c9116.json :: dataList[id=BurstAgility].name
   kontekst: identyfikator tagu w tekstach: `[BurstAgility]`
   limit: do 40 znaków
   EN: Deathrite【Haste】
   PL: Wyrok [Pęd]
260. [Słowo kluczowe [BurstAgility] — opis] 기본값: 3\n속도가 10 이상인 대상에게 공격 스킬로 피격되어 파열이 발동될 때 1 감소, 자신의 파열 횟수 1 증가\n수치가 0이 될 때, (파열 위력)만큼 탐식 속성 피해를 받고 소멸\n※ 이 효과는 갱신되지 않음
   źródło: BattleKeywords-a1c9116.json :: dataList[id=BurstAgility].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Stack: 3\nWhen getting Rupture triggered by getting hit by an Attack Skill from a target with 10+ Speed, lose 1 Stack and gain +1 Rupture Count\nAt 0 Stack, take Gluttony damage equal to Rupture Potency on self; then, this effect expires\n※ Cannot gain additional Stacks of this effect while it is already active
   PL: Wartość bazowa: 3\nGdy cios z umiejętności ataku celu o szybkości co najmniej 10 wywoła Rozerwanie: wartość -1, licznik własnego Rozerwania +1\nGdy wartość spadnie do 0, otrzymuje obrażenia od Obżarstwa równe mocy Rozerwania i efekt znika\n※ Efekt nie jest odnawiany
261. [Słowo kluczowe [BurstAgility] — podsumowanie] 조건 만족시, 탐식 추가 피해 입힘
   źródło: BattleKeywords-a1c9116.json :: dataList[id=BurstAgility].summary
   limit: do 120 znaków
   EN: If conditions are met: inflict Gluttony bonus damage
   PL: Po spełnieniu warunku zadaje dodatkowe obrażenia od Obżarstwa
262. [Słowo kluczowe [LegStrength] — nazwa] 각력【묘】
   źródło: BattleKeywords-a1c9116.json :: dataList[id=LegStrength].name
   kontekst: identyfikator tagu w tekstach: `[LegStrength]`
   limit: do 40 znaków
   EN: Strider【Mao】
   PL: Siła Nóg [Mao]
263. [Słowo kluczowe [LegStrength] — opis] 최댓값: 3\n턴 종료 시 다음 턴에 신속을 5 얻음\n턴 종료 시 1 감소
   źródło: BattleKeywords-a1c9116.json :: dataList[id=LegStrength].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 3\nTurn End: gain 5 Haste next turn\nReduced by 1 at Turn End
   PL: Maks. wartość: 3\nNa koniec tury zyskuje na następną turę Przyspieszenie 5\nNa koniec tury wartość -1
264. [Słowo kluczowe [LegStrength] — podsumowanie] 조건 만족시, 탐식 추가 피해 입힘
   źródło: BattleKeywords-a1c9116.json :: dataList[id=LegStrength].summary
   (powtórzenie elementu 261 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
265. [Słowo kluczowe [DarkBeast_LowMorale] — nazwa] 암수
   źródło: BattleKeywords-a1c9116.json :: dataList[id=DarkBeast_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[DarkBeast_LowMorale]`
   limit: do 40 znaków
   EN: Deception
   PL: Podstęp
266. [Słowo kluczowe [DarkBeast_LowMorale] — opis] - 사기 저하\n- 자신의 속도가 대상보다 빠르거나 일방 공격을 할 경우, 대상에게 피해량 +10%
   źródło: BattleKeywords-a1c9116.json :: dataList[id=DarkBeast_LowMorale].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- If this unit's Speed is faster than the target's or when using an Unopposed Attack, deal +10% damage against the target
   PL: - Niskie morale\n- Jeśli jest szybsza od celu lub atakuje jednostronnie, obrażenia zadawane celowi +10%
267. [Słowo kluczowe [DarkBeast_Panic] — nazwa] 암수
   źródło: BattleKeywords-a1c9116.json :: dataList[id=DarkBeast_Panic].name
   kontekst: identyfikator tagu w tekstach: `[DarkBeast_Panic]`
   (powtórzenie elementu 265 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
268. [Słowo kluczowe [DarkBeast_Panic] — opis] - 패닉\n- 자신의 속도가 대상보다 빠르거나 일방 공격을 할 경우, 대상에게 피해량 +20%, 자신의 속도가 대상보다 빠르면, 받는 피해량 -20%
   źródło: BattleKeywords-a1c9116.json :: dataList[id=DarkBeast_Panic].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- If this unit's Speed is faster than the target's or when using an Unopposed Attack, deal +20% damage against the target; if this unit's Speed is faster than the target's, take -20% damage
   PL: - Panika\n- Jeśli jest szybsza od celu lub atakuje jednostronnie, obrażenia zadawane celowi +20%; jeśli jest szybsza od celu, otrzymywane obrażenia -20%
269. [Słowo kluczowe [RepressedMurderousIntend] — nazwa] 억눌린 살기
   źródło: BattleKeywords-a1c9116.json :: dataList[id=RepressedMurderousIntend].name
   kontekst: identyfikator tagu w tekstach: `[RepressedMurderousIntend]`
   limit: do 40 znaków
   EN: Repressed Bloodthirst
   PL: Tłumiona Żądza Krwi
270. [Słowo kluczowe [RepressedMurderousIntend] — opis] 기본 공격 레벨 -10, 기본 방어 레벨 -10
   źródło: BattleKeywords-a1c9116.json :: dataList[id=RepressedMurderousIntend].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Offense Level -10\nBase Defense Level -10
   PL: Bazowy poziom ataku -10, bazowy poziom obrony -10
271. [Słowo kluczowe [WeighedMurderousIntend] — nazwa] 짓눌린 살기
   źródło: BattleKeywords-a1c9116.json :: dataList[id=WeighedMurderousIntend].name
   kontekst: identyfikator tagu w tekstach: `[WeighedMurderousIntend]`
   limit: do 40 znaków
   EN: Crushed Bloodthirst
   PL: Zdławiona Żądza Krwi
272. [Słowo kluczowe [WeighedMurderousIntend] — opis] 기본 공격 레벨 -25, 기본 방어 레벨 -25
   źródło: BattleKeywords-a1c9116.json :: dataList[id=WeighedMurderousIntend].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Offense Level -25\nBase Defense Level -25
   PL: Bazowy poziom ataku -25, bazowy poziom obrony -25
273. [Słowo kluczowe [MiddleFingerBook] — nazwa] 중지의 복수 대상
   źródło: BattleKeywords-a1c9116.json :: dataList[id=MiddleFingerBook].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFingerBook]`
   limit: do 40 znaków
   EN: The Middle's Vendetta Mark
   PL: Cel Odwetu Środkowego Palca
274. [Słowo kluczowe [MiddleFingerBook] — opis] 최댓값 : 10\n중지 소속에게 공격당할 때, 받는 피해량 +3% (최대 30%)
   źródło: BattleKeywords-a1c9116.json :: dataList[id=MiddleFingerBook].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 10\nWhen attacked by The Middle, take +3% damage per Stack (max 30%)
   PL: Maks. wartość: 10\nOtrzymywane obrażenia od ataków członków Środkowego Palca +3% (maks. 30%)
275. [Słowo kluczowe [Persistent] — nazwa] 끈질김
   źródło: BattleKeywords-a1c9116.json :: dataList[id=Persistent].name
   kontekst: identyfikator tagu w tekstach: `[Persistent]`
   limit: do 40 znaków
   EN: Persistence
   PL: Nieustępliwość
276. [Słowo kluczowe [Persistent] — opis] 최댓값 : 4\n체력이 0이 되는 피해를 받으면, 80% 확률로 해당 피해를 받지 않고, 체력을 60 회복, 흐트러짐 해제하고 이 버프 소멸\n\n아래 상황에서는 사망 방지 및 회복 효과가 발동하지 않음\n- 피격 시 코인 피해량이 자신의 최대 체력을 초과\n- 체력 회복 감소 효과를 보유\n턴 종료시 수치 1 감소
   źródło: BattleKeywords-a1c9116.json :: dataList[id=Persistent].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 4\nWhen taking lethal damage, 80% chance to not take that damage, heal 60 HP, recover from Stagger, and lose this effect\n\nThe above effects do not activate under the following conditions:\n- When the Coin damage taken exceeds this unit's max HP\n- When this unit has the HP Healing Down effect\nReduced by 1 at Turn End
   PL: Maks. wartość: 4\nPo obrażeniach sprowadzających HP do 0 z szansą 80% nie otrzymuje ich, odzyskuje 60 pkt HP, wychodzi z przełamania, a wzmocnienie znika\n\nOchrona przed śmiercią i leczenie nie działają, gdy\n- obrażenia monety przekraczają maks. HP\n- ma efekt Osłabienie Leczenia HP\nNa koniec tury wartość -1
277. [Słowo kluczowe [BackstreetsNight_LowMorale] — nazwa] 뒷골목의 밤
   źródło: BattleKeywords-a1c9116.json :: dataList[id=BackstreetsNight_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[BackstreetsNight_LowMorale]`
   limit: do 40 znaków
   EN: Night in the Backstreets
   PL: Noc w Zaułkach
278. [Słowo kluczowe [BackstreetsNight_LowMorale] — opis] 턴 시작시 공격 위력 증가 1, 체력 회복 증가 1, 취약 1을 얻음
   źródło: BattleKeywords-a1c9116.json :: dataList[id=BackstreetsNight_LowMorale].desc
   limit: do 120 znaków
   EN: Turn Start: gain 1 Attack Power Up, 1 HP Healing Boost, and 1 Fragile
   PL: Na początku tury zyskuje Wzrost Mocy Ataku 1, Wzmocnienie Leczenia HP 1, Podatność 1
279. [Słowo kluczowe [BackstreetsNight_Panic] — nazwa] 뒷골목의 밤
   źródło: BattleKeywords-a1c9116.json :: dataList[id=BackstreetsNight_Panic].name
   kontekst: identyfikator tagu w tekstach: `[BackstreetsNight_Panic]`
   (powtórzenie elementu 277 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
280. [Słowo kluczowe [BackstreetsNight_Panic] — opis] 턴 시작시 공격 위력 증가 2, 체력 회복 증가 2, 취약 1을 얻음
   źródło: BattleKeywords-a1c9116.json :: dataList[id=BackstreetsNight_Panic].desc
   limit: do 120 znaków
   EN: Turn Start: gain 2 Attack Power Up, 2 HP Healing Boost, and 1 Fragile
   PL: Na początku tury zyskuje Wzrost Mocy Ataku 2, Wzmocnienie Leczenia HP 2, Podatność 1
281. [Słowo kluczowe [SweeperA] — nazwa] 제 1파
   źródło: BattleKeywords-a1c9116.json :: dataList[id=SweeperA].name
   kontekst: identyfikator tagu w tekstach: `[SweeperA]`
   limit: do 40 znaków
   EN: The First Wave
   PL: Pierwsza Fala
282. [Słowo kluczowe [SweeperA] — opis] {0}턴 후 제 1파 종료
   źródło: BattleKeywords-a1c9116.json :: dataList[id=SweeperA].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: The first wave ends after {0} turn(s)
   PL: Pierwsza fala kończy się za (w turach): {0}
283. [Słowo kluczowe [SweeperB] — nazwa] 제 2파
   źródło: BattleKeywords-a1c9116.json :: dataList[id=SweeperB].name
   kontekst: identyfikator tagu w tekstach: `[SweeperB]`
   limit: do 40 znaków
   EN: The Second Wave
   PL: Druga Fala
284. [Słowo kluczowe [SweeperB] — opis] {0}턴 후 제 2파 종료
   źródło: BattleKeywords-a1c9116.json :: dataList[id=SweeperB].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: The second wave ends after {0} turn(s)
   PL: Druga fala kończy się za (w turach): {0}
285. [Słowo kluczowe [SweeperC] — nazwa] 제 3파
   źródło: BattleKeywords-a1c9116.json :: dataList[id=SweeperC].name
   kontekst: identyfikator tagu w tekstach: `[SweeperC]`
   limit: do 40 znaków
   EN: The Third Wave
   PL: Trzecia Fala
286. [Słowo kluczowe [SweeperC] — opis] {0}턴 후 제 3파 종료
   źródło: BattleKeywords-a1c9116.json :: dataList[id=SweeperC].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: The third wave ends after {0} turn(s)
   PL: Trzecia fala kończy się za (w turach): {0}

## Słowa kluczowe bitwy — BattleKeywords-a1c951
- plik gry: `BattleKeywords-a1c951.json` (opisy wyświetlane w dymkach pomocy podczas walki)

287. [Słowo kluczowe [AaCeSeBa] — nazwa] 호!호!호!
   źródło: BattleKeywords-a1c951.json :: dataList[id=AaCeSeBa].name
   kontekst: identyfikator tagu w tekstach: `[AaCeSeBa]`
   limit: do 40 znaków
   EN: HO! HO! HO!
   PL: Ho! Ho! Ho!
288. [Słowo kluczowe [AaCeSeBa] — opis] 턴 종료 시 (가지고 있는 호흡 / 5)만큼 다음 턴에 호흡 횟수를 얻음.\n충전이 0이되면, 제거됨.
   źródło: BattleKeywords-a1c951.json :: dataList[id=AaCeSeBa].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Gain (Poise on self/5) Poise Count next turn.\nExpires at 0 Charge.
   PL: Na koniec tury zyskuje na następną turę licznik Oddechu równy (Oddech / 5).\nGdy Ładunek spadnie do 0, efekt znika.
289. [Słowo kluczowe [AaCeSeBb] — nazwa] 선물로 만들어주마
   źródło: BattleKeywords-a1c951.json :: dataList[id=AaCeSeBb].name
   kontekst: identyfikator tagu w tekstach: `[AaCeSeBb]`
   limit: do 40 znaków
   EN: I'll Gift-wrap You
   PL: Zapakuję cię w prezent!
290. [Słowo kluczowe [AaCeSeBb] — opis] 매 턴마다 호흡 3을 얻음.\n턴 종료시 피해를 입힌 공격 스킬당 정신력 3 회복
   źródło: BattleKeywords-a1c951.json :: dataList[id=AaCeSeBb].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain 3 Poise every turn.\nTurn End: Heal 3 SP for every Attack Skill that dealt damage
   PL: Co turę zyskuje Oddech 3.\nNa koniec tury odzyskuje 3 pkt Poczytalności za każdą umiejętność ataku z obrażeniami

## Słowa kluczowe bitwy — BattleKeywords-a1c971
- plik gry: `BattleKeywords-a1c971.json` (opisy wyświetlane w dymkach pomocy podczas walki)

291. [Słowo kluczowe [Bloodthirst] — nazwa] 피갈망
   źródło: BattleKeywords-a1c971.json :: dataList[id=Bloodthirst].name
   kontekst: identyfikator tagu w tekstach: `[Bloodthirst]`
   limit: do 40 znaków
   EN: Yearning for Blood
   PL: Głód Krwi
292. [Słowo kluczowe [Bloodthirst] — opis] - 기본 공격 레벨 35 감소\n- 기본 방어 레벨 35 감소
   źródło: BattleKeywords-a1c971.json :: dataList[id=Bloodthirst].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -35\n- Base Defense Level -35
   PL: - Bazowy poziom ataku -35\n- Bazowy poziom obrony -35
293. [Słowo kluczowe [ObservedPerson] — nazwa] 피관찰자
   źródło: BattleKeywords-a1c971.json :: dataList[id=ObservedPerson].name
   kontekst: identyfikator tagu w tekstach: `[ObservedPerson]`
   limit: do 40 znaków
   EN: Subject of Observation
   PL: Obiekt Obserwacji
294. [Słowo kluczowe [ObservedPerson] — opis] - 최대 30\n- 턴 시작 시, 3 증가 (획득한 다음 턴부터 적용)\n- 뒤틀린 호엔하임에게 공격 스킬 효과로 피해를 받거나 입힐 때마다 1 증가\n- (수치 x 4)%만큼 적에게 받는 피해량 증가\n- (수치 x 2)%만큼 가하는 피해량이 증가하는 대신 적중 시 입힌 피해량의 (수치 / 2)%만큼 체력 피해를 입음 (이 효과로 흐트러지지 않음)
   źródło: BattleKeywords-a1c971.json :: dataList[id=ObservedPerson].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Turn Start: gain 3 Stack (starting from the turn after this unit gained this effect)\n- Gain 1 Stack every time this unit takes or deals damage with an Attack Skill effect against Distorted Hohenheim\n- Take +(Stack x 4)% damage from enemies\n- Deal +(Stack x 2)% damage, but On Hit, take (Stack / 2)% of the damage dealt as HP damage (cannot be Staggered from this effect)
   PL: - Maks. 30\n- Na początku tury +3 (od tury po zdobyciu)\n- +1 za każde otrzymanie lub zadanie obrażeń efektem umiejętności ataku w walce ze Zniekształconym Hohenheimem\n- Obrażenia otrzymywane od wrogów +(wartość x 4)%\n- Zadawane obrażenia +(wartość x 2)%, ale przy trafieniu traci HP równe (wartość / 2)% zadanych obrażeń (ten efekt nie wywołuje przełamania)
295. [Słowo kluczowe [BloodthirstHard] — nazwa] 피갈망
   źródło: BattleKeywords-a1c971.json :: dataList[id=BloodthirstHard].name
   kontekst: identyfikator tagu w tekstach: `[BloodthirstHard]`
   (powtórzenie elementu 291 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
296. [Słowo kluczowe [BloodthirstHard] — opis] - 기본 공격 레벨 25 감소\n- 기본 방어 레벨 25 감소
   źródło: BattleKeywords-a1c971.json :: dataList[id=BloodthirstHard].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -25\n- Base Defense Level -25
   PL: - Bazowy poziom ataku -25\n- Bazowy poziom obrony -25

## Słowa kluczowe bitwy — BattleKeywords-a1c9p1
- plik gry: `BattleKeywords-a1c9p1.json` (opisy wyświetlane w dymkach pomocy podczas walki)

297. [Słowo kluczowe [MuscleContraction] — nazwa] 근섬유의 기계적 수축과 이완
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=MuscleContraction].name
   kontekst: identyfikator tagu w tekstach: `[MuscleContraction]`
   limit: do 40 znaków
   EN: Automated Myofiber Activity
   PL: Mechaniczne Skurcze i Rozkurcze Włókien
298. [Słowo kluczowe [MuscleContraction] — opis] 최댓값: 2\n수치 당 피해량 +15%\n수치가 2일경우, 전투 시작 시 자신이 사용하는 공격 스킬의 모든 코인이 파괴 불가 코인으로 변경됨.\n공격 종료 시 버프 소멸
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=MuscleContraction].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Deal +15% damage per Stack\n- Combat Start: At 2 Stacks, convert all Coins of this unit's Attack Skills into Unbreakable Coins.\n- Attack End: Lose this effect
   PL: Maks. wartość: 2\nObrażenia +15% za każdy punkt wartości\nPrzy wartości 2 na początku walki wszystkie monety własnych umiejętności ataku stają się Niezniszczalnymi Monetami.\nWzmocnienie znika po ataku
299. [Słowo kluczowe [DuelEdge] — nazwa] 결투 고조
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=DuelEdge].name
   kontekst: identyfikator tagu w tekstach: `[DuelEdge]`
   limit: do 40 znaków
   EN: The Duel Escalates
   PL: Wzmagający się Pojedynek
300. [Słowo kluczowe [DuelEdge] — opis] - 최댓값: 20\n- '엄지 제자 - 루치오'와 합을 진행할 시 '엄지 제자 - 루치오'의 스킬 위력과 피해량 증가\n- 매 턴마다 '엄지 제자 - 루치오'와 합을 하지 않으면 턴 종료 시 소멸
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=DuelEdge].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- 'The Thumb Apprentice - Lucio' gains Skill Power and deals more damage with every Clash with this unit\n- Expires at Turn End if this unit did not Clash with 'The Thumb Apprentice - Lucio' this turn
   PL: - Maks. wartość: 20\n- W starciu z ‘Uczniem Kciuka - Lucio’ moc jego umiejętności i obrażenia rosną\n- Jeśli w danej turze nie ma starcia z ‘Uczniem Kciuka - Lucio’, znika na koniec tury
301. [Słowo kluczowe [HostageCharon] — nazwa] 인질극
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=HostageCharon].name
   kontekst: identyfikator tagu w tekstach: `[HostageCharon]`
   limit: do 40 znaków
   EN: Hostage Situation
   PL: Sytuacja Zakładnicza
302. [Słowo kluczowe [HostageCharon] — opis] - '엄지 제자 - 루치오'와 합을 진행할 시 합 위력 -1\n- '엄지 제자 - 루치오'에게 가하는 피해량 -20%
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=HostageCharon].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When Clashing with 'The Thumb Apprentice - Lucio', Clash Power -1\n- Deal -20% damage to 'The Thumb Apprentice - Lucio'
   PL: - W starciu z ‘Uczniem Kciuka - Lucio’ siła starcia -1\n- Obrażenia zadawane ‘Uczniowi Kciuka - Lucio’ -20%
303. [Słowo kluczowe [SeveredTendon] — nazwa] 힘줄 절단
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=SeveredTendon].name
   kontekst: identyfikator tagu w tekstach: `[SeveredTendon]`
   limit: do 40 znaków
   EN: Severed Tendon
   PL: Przecięte Ścięgno
304. [Słowo kluczowe [SeveredTendon] — opis] - 최댓값 3\n- 수치 1당 기본 공격 스킬의 기본 위력 -1\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=SeveredTendon].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Base Attack Skill Base Power -1 for every Stack\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 3\n- Za każdy punkt wartości moc bazowa podstawowych umiejętności ataku -1\n- Na koniec tury wartość -1
305. [Słowo kluczowe [HowDareYouApple] — nazwa] 감히…!
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=HowDareYouApple].name
   kontekst: identyfikator tagu w tekstach: `[HowDareYouApple]`
   limit: do 40 znaków
   EN: The Audacity...!
   PL: Jak śmiesz…!
306. [Słowo kluczowe [HowDareYouApple] — opis] - 최댓값: 4\n- 수치당 피해량 +20%\n- 특정 스킬 사용시 소모됨
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=HowDareYouApple].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Deal +20% damage for every Stack\n- Consumed when using certain Skills
   PL: - Maks. wartość: 4\n- Obrażenia +20% za każdy punkt wartości\n- Zużywa się przy użyciu określonych umiejętności
307. [Słowo kluczowe [RapidGrowthApple] — nazwa] 급한 성장
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=RapidGrowthApple].name
   kontekst: identyfikator tagu w tekstach: `[RapidGrowthApple]`
   limit: do 40 znaków
   EN: Rapid Growth
   PL: Gwałtowny Wzrost
308. [Słowo kluczowe [RapidGrowthApple] — opis] - 최댓값: 3\n- 수치당 부위의 방어 레벨 1 감소 (최소 방어 레벨 1)\n- 팔 부위 전부 파괴 시 소멸
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=RapidGrowthApple].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Lose 1 Defense Level for every Stack; minimum Defense Level due to this effect: 1\n- Lose this effect when all Arms are broken
   PL: - Maks. wartość: 3\n- Za każdy punkt wartości poziom obrony części -1 (min. 1)\n- Znika po zniszczeniu wszystkich części Ramię
309. [Słowo kluczowe [HumanFleshTheRings] — nazwa] 생체 재료
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=HumanFleshTheRings].name
   kontekst: identyfikator tagu w tekstach: `[HumanFleshTheRings]`
   limit: do 40 znaków
   EN: Corpus Ingredient
   PL: Materiał z Ciała
310. [Słowo kluczowe [HumanFleshTheRings] — opis] - 최댓값: 2\n- 특수 충전 (위력 고정)
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=HumanFleshTheRings].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Unique Charge (fixed Potency)
   PL: - Maks. wartość: 2\n- Specjalny Ładunek (stała moc)
311. [Słowo kluczowe [BoneBladeTheRings] — nazwa] 작품명: 파시아
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=BoneBladeTheRings].name
   kontekst: identyfikator tagu w tekstach: `[BoneBladeTheRings]`
   limit: do 40 znaków
   EN: Artwork: Fascia
   PL: Tytuł Dzieła: Fascia
312. [Słowo kluczowe [BoneBladeTheRings] — opis] - 턴 시작 시, 기본 위력 증가 4 얻음\n- 공격 스킬로 출혈 부여 시, 출혈 위력 2 추가 부여
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=BoneBladeTheRings].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 4 Base Power Up\n- When inflicting Bleed with Attack Skills, inflict additional 2 Bleed Potency
   PL: - Na początku tury zyskuje Wzrost Mocy Bazowej 4\n- Przy nakładaniu Krwawienia umiejętnością ataku dodatkowo nakłada Krwawienie 2
313. [Słowo kluczowe [UnsteadyTheRings] — nazwa] 심하게 울리는 갑주
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=UnsteadyTheRings].name
   kontekst: identyfikator tagu w tekstach: `[UnsteadyTheRings]`
   limit: do 40 znaków
   EN: Impact-rattled Armor
   PL: Mocno Rozedrgana Zbroja
314. [Słowo kluczowe [UnsteadyTheRings] — opis] - 최댓값: 3\n- ‘억압당한 육체’ 사용 시 수치 1당, 최종 위력 10 감소\n- ‘억압당한 육체’ 공격 종료 후 수치가 3이면, 효과 소멸하고 다음 턴까지 흐트러짐 상태가 됨
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=UnsteadyTheRings].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- When using 'Repressed Flesh', lose 10 Final Power for every Stack\n- At 3 Stacks after using 'Repressed Flesh', lose this effect and become Staggered until next turn
   PL: - Maks. wartość: 3\n- Przy użyciu ‘Stłamszonego ciała’ za każdy punkt wartości moc końcowa -10\n- Jeśli po ataku ‘Stłamszonym ciałem’ wartość wynosi 3, efekt znika i wpada w przełamanie do następnej tury
315. [Słowo kluczowe [IronMaiden_LowMorale] — nazwa] 아이언 메이든
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IronMaiden_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[IronMaiden_LowMorale]`
   limit: do 40 znaków
   EN: Iron Maiden
   PL: Iron Maiden
316. [Słowo kluczowe [IronMaiden_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 공격 레벨 감소 1, 방어 레벨 증가 1 얻음
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IronMaiden_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Offense Level Down and 1 Defense Level Up
   PL: - Niskie morale\n- Na początku tury zyskuje Spadek Poziomu Ataku 1, Wzrost Poziomu Obrony 1
317. [Słowo kluczowe [IronMaiden_LowMorale] — podsumowanie] 턴 시작 시, 공격 레벨 감소 1, 방어 레벨 증가 1 얻음
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IronMaiden_LowMorale].summary
   limit: do 120 znaków
   EN: Turn Start: Gain 1 Offense Level Down and 1 Defense Level Up
   PL: Na początku tury zyskuje Spadek Poziomu Ataku 1, Wzrost Poziomu Obrony 1
318. [Słowo kluczowe [IronMaiden_Panic] — nazwa] 아이언 메이든
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IronMaiden_Panic].name
   kontekst: identyfikator tagu w tekstach: `[IronMaiden_Panic]`
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
319. [Słowo kluczowe [IronMaiden_Panic] — opis] - 패닉\n- 턴 시작 시, 공격 레벨 감소 2, 방어 레벨 증가 2 얻음
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IronMaiden_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Offense Level Down and 2 Defense Level Up
   PL: - Panika\n- Na początku tury zyskuje Spadek Poziomu Ataku 2, Wzrost Poziomu Obrony 2
320. [Słowo kluczowe [IronMaiden_Panic] — podsumowanie] 턴 시작 시, 공격 레벨 감소 2, 방어 레벨 증가 2 얻음
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IronMaiden_Panic].summary
   limit: do 120 znaków
   EN: Turn Start: Gain 2 Offense Level Down and 2 Defense Level Up
   PL: Na początku tury zyskuje Spadek Poziomu Ataku 2, Wzrost Poziomu Obrony 2
321. [Słowo kluczowe [DicipleLittleFinger] — nazwa] 월하청도
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=DicipleLittleFinger].name
   kontekst: identyfikator tagu w tekstach: `[DicipleLittleFinger]`
   limit: do 40 znaków
   EN: Moonlit Azure Blade
   PL: Lazurowe Ostrze w Blasku Księżyca
322. [Słowo kluczowe [DicipleLittleFinger] — opis] - 최댓값 : 50\n- 턴 시작시 수치 1당 보호막 5 얻음\n- 수치 1당 자신의 크리티컬 피해량 +1%\n- 피격 시 수치 1 감소
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=DicipleLittleFinger].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 50\n- Turn Start: Gain 5 Shield for every Stack\n- +1% Damage on Critical Hit for every Stack\n- Lose 1 Stack when hit
   PL: - Maks. wartość: 50\n- Na początku tury za każdy punkt wartości zyskuje 5 pkt Tarczy\n- Obrażenia krytyczne +1% za każdy punkt wartości\n- Po przyjęciu ciosu wartość -1
323. [Słowo kluczowe [RyoshuSlotPlusA1C9] — nazwa] 과거의 악취
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=RyoshuSlotPlusA1C9].name
   kontekst: identyfikator tagu w tekstach: `[RyoshuSlotPlusA1C9]`
   limit: do 40 znaków
   EN: Stench of Times Past
   PL: Odór Przeszłości
324. [Słowo kluczowe [RyoshuSlotPlusA1C9] — opis] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=RyoshuSlotPlusA1C9].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)\n- Cannot Retreat
   PL: - Sloty umiejętności +1\n- Obrażenia zadawane wrogom z Domu Pająków +10%\n- Po przełamaniu na początku następnej tury wychodzi z niego i zyskuje Wzrost Mocy Ataku 1 (1 raz na walkę)\n- Nie może się wycofać
325. [Słowo kluczowe [RyoshuSlotPlusA1C9] — podsumowanie] 거미집 소속 적에게 가하는 피해량 증가
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=RyoshuSlotPlusA1C9].summary
   limit: do 120 znaków
   EN: Deal more damage to The House of Spiders enemies
   PL: Obrażenia zadawane wrogom z Domu Pająków rosną
326. [Słowo kluczowe [ObservationMoses] — nazwa] 관찰력
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=ObservationMoses].name
   kontekst: identyfikator tagu w tekstach: `[ObservationMoses]`
   limit: do 40 znaków
   EN: Keen Observation
   PL: Bystre Oko
327. [Słowo kluczowe [ObservationMoses] — opis] - 매혹 대상이 되지 않음\n- 요정 부위에 가하는 피해량 +25%
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=ObservationMoses].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Cannot be targeted for Charmed\n- Deal +25% damage to Fairy
   PL: - Nie można jej oczarować\n- Obrażenia zadawane części Wróżka +25%
328. [Słowo kluczowe [CalmAnalysisMoses] — nazwa] 차분한 분석
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=CalmAnalysisMoses].name
   kontekst: identyfikator tagu w tekstach: `[CalmAnalysisMoses]`
   limit: do 40 znaków
   EN: Untroubled Analysis
   PL: Spokojna Analiza
329. [Słowo kluczowe [CalmAnalysisMoses] — opis] - 요정 초롱에게 가하는 피해량 +25%
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=CalmAnalysisMoses].desc
   limit: do 120 znaków
   EN: - Deal +25% damage to Faelantern
   PL: - Obrażenia zadawane Wróżkowej Latarni +25%
330. [Słowo kluczowe [TeachersCommand] — nazwa] 엄지 아비의 명령
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=TeachersCommand].name
   kontekst: identyfikator tagu w tekstach: `[TeachersCommand]`
   limit: do 50 znaków
   EN: The Thumb Nursefather's Command
   PL: Rozkaz Ojca Kciuka
331. [Słowo kluczowe [TeachersCommand] — opis] - 공격 레벨 5 감소
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=TeachersCommand].desc
   limit: do 120 znaków
   EN: - Lose 5 Offense Levels
   PL: - Poziom ataku -5
332. [Słowo kluczowe [RyoshuStartA1C9] — nazwa] 되살아나는 희열
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=RyoshuStartA1C9].name
   kontekst: identyfikator tagu w tekstach: `[RyoshuStartA1C9]`
   limit: do 40 znaków
   EN: Rekindled Exhilaration
   PL: Odżywająca Ekstaza
333. [Słowo kluczowe [RyoshuStartA1C9] — opis] - 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=RyoshuStartA1C9].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)
   PL: - Obrażenia zadawane wrogom z Domu Pająków +10%\n- Po przełamaniu na początku następnej tury wychodzi z niego i zyskuje Wzrost Mocy Ataku 1 (1 raz na walkę)
334. [Słowo kluczowe [BreathLoss_LowMorale] — nazwa] 흐트러진 숨
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=BreathLoss_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[BreathLoss_LowMorale]`
   limit: do 40 znaków
   EN: Ragged Breath
   PL: Rwący się Oddech
335. [Słowo kluczowe [BreathLoss_LowMorale] — opis] 턴 시작시 자신의 호흡 위력 3 감소
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=BreathLoss_LowMorale].desc
   limit: do 120 znaków
   EN: Turn Start: Lose 3 Poise Potency
   PL: Na początku tury moc własnego Oddechu -3
336. [Słowo kluczowe [BreathLoss_Panic] — nazwa] 흐트러진 숨
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=BreathLoss_Panic].name
   kontekst: identyfikator tagu w tekstach: `[BreathLoss_Panic]`
   (powtórzenie elementu 334 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
337. [Słowo kluczowe [BreathLoss_Panic] — opis] 턴 시작시 자신의 호흡 위력 5 감소
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=BreathLoss_Panic].desc
   limit: do 120 znaków
   EN: Turn Start: Lose 5 Poise Potency
   PL: Na początku tury moc własnego Oddechu -5
338. [Słowo kluczowe [IndexPrescriptTargetMarkToEnemy] — nazwa] 지령 표식
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptTargetMarkToEnemy].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptTargetMarkToEnemy]`
   limit: do 40 znaków
   EN: Mark of the Prescript
   PL: Znak Nakazu
339. [Słowo kluczowe [IndexPrescriptTargetMarkToEnemy] — opis] - 조작 슬롯에 배치된 기본 공격 스킬 중 하나에 지령 표식이 새겨짐
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptTargetMarkToEnemy].desc
   limit: do 120 znaków
   EN: - Apply Mark of the Prescript to a Base Attack Skill on this unit's Dashboard
   PL: - Na jednej z podstawowych umiejętności ataku w panelu sterowania zostaje wyryty Znak Nakazu
340. [Słowo kluczowe [IndexPrescriptTargetToEnemy] — nazwa] 지령 대상
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptTargetToEnemy].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptTargetToEnemy]`
   limit: do 40 znaków
   EN: The Prescript's Target
   PL: Cel Nakazu
341. [Słowo kluczowe [IndexPrescriptTargetToEnemy] — opis] - 검지 소속에게 받는 피해 +10%\n- 검지 소속 인격 수와 상관없이 매 턴마다 하나의 대상에게만 적용됨
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptTargetToEnemy].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take +10% damage from The Index units\n- This effect is applied to a single target every turn regardless of the number of The Index units deployed
   PL: - Obrażenia otrzymywane od członków Wskaziciela +10%\n- Niezależnie od liczby Tożsamości Wskaziciela w każdej turze dotyczy tylko jednego celu
342. [Słowo kluczowe [BlessingOfIndexPrescriptAlly] — nazwa] 지령의 가호
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=BlessingOfIndexPrescriptAlly].name
   kontekst: identyfikator tagu w tekstach: `[BlessingOfIndexPrescriptAlly]`
   limit: do 40 znaków
   EN: Grace of the Prescript
   PL: Błogosławieństwo Nakazu
343. [Słowo kluczowe [BlessingOfIndexPrescriptAlly] — opis] - 수치 3당 공격 레벨 +1\n- 최대 9
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=BlessingOfIndexPrescriptAlly].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +1 for every 3 Stacks\n- Max Stack: 9
   PL: - Za każde 3 punkty wartości poziom ataku +1\n- Maks. 9
344. [Słowo kluczowe [IndexPrescript_Base] — nazwa] 지령
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescript_Base].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescript_Base]`
   limit: do 40 znaków
   EN: Prescript
   PL: Nakaz
345. [Słowo kluczowe [IndexPrescript_Base] — opis] - 특정 조건에 따라 지령[쪽지]가 주어짐
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescript_Base].desc
   limit: do 120 znaków
   EN: - Receive 'Prescript: [Paper Slip]' under specific conditions
   PL: - Pod określonymi warunkami otrzymuje Nakaz [Karteczka]
346. [Słowo kluczowe [IndexPrescript_Base] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescript_Base].flavor
   limit: do 220 znaków
   EN: The Prescripts are delivered by many means, their medium determined with finality akin to divine prophecy. Those who receive them hold no power over how they arrive.
   PL: Nakazy docierają w rozmaitej postaci. W jakiej przyjdzie ci otrzymać Nakaz, nie wybierasz: zostaje to rozstrzygnięte za ciebie, jednostronnie, niczym w wyroczni.
347. [Słowo kluczowe [IndexPrescriptFaust_0] — nazwa] 지령[쪽지] I
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_0].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptFaust_0]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] I
   PL: Nakaz [Karteczka] I
348. [Słowo kluczowe [IndexPrescriptFaust_0] — opis] 지령 표식이 새겨진 스킬을 사용하거나 적중한다.\n\n- 턴 시작 시 지령의 가호가 0~2일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 3
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_0].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Use a Skill marked with Mark of the Prescript or hit a target with a marked Skill.\n\n- Turn Start: At 0~2 Grace of the Prescript, gain this effect \n- Maximum stackable Grace of the Prescript with this Prescript is limited to 3
   PL: Użyj umiejętności ze Znakiem Nakazu lub traf nią.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 0-2\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 3
349. [Słowo kluczowe [IndexPrescriptFaust_0] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_0].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
350. [Słowo kluczowe [IndexPrescriptFaust_1] — nazwa] 지령[쪽지] II
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_1].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptFaust_1]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] II
   PL: Nakaz [Karteczka] II
351. [Słowo kluczowe [IndexPrescriptFaust_1] — opis] 지령 표식이 새겨진 스킬이 적중한다.\n\n- 턴 시작 시 지령의 가호가 3~5일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 6
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hit a target with a Skill marked with Mark of the Prescript.\n\n- Turn Start: At 3~5 Grace of the Prescript, gain this effect\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 6
   PL: Traf umiejętnością ze Znakiem Nakazu.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 3-5\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 6
352. [Słowo kluczowe [IndexPrescriptFaust_1] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_1].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
353. [Słowo kluczowe [IndexPrescriptFaust_2] — nazwa] 지령[쪽지] III
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_2].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptFaust_2]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] III
   PL: Nakaz [Karteczka] III
354. [Słowo kluczowe [IndexPrescriptFaust_2] — opis] E.G.O 각성 스킬 또는 지령 표식이 새겨진 ‘스킬 3’이 적중한다.\n\n- 턴 시작 시 지령의 가호가 6~8일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_2].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hit a target with E.G.O Awakening Skill or 'Skill 3' marked with Mark of the Prescript.\n\n- Turn Start: At 6~8 Grace of the Prescript, gain this effect\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Traf umiejętnością Przebudzenia E.G.O lub ‘Umiejętnością 3’ ze Znakiem Nakazu.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 6-8\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 9
355. [Słowo kluczowe [IndexPrescriptFaust_2] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_2].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Słowo kluczowe [IndexPrescriptFaust_3] — nazwa] 지령[쪽지] IV
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_3].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptFaust_3]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] IV
   PL: Nakaz [Karteczka] IV
357. [Słowo kluczowe [IndexPrescriptFaust_3] — opis] 모든 적을 처치한다. 기한은 다음 지령이 오기 전까지.\n\n- 턴 시작 시 지령의 가호가 9일 때 얻음
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Eliminate all enemies before the next Prescript arrives.\n\n- Turn Start: At 9 Grace of the Prescript, gain this effect
   PL: Zabij wszystkich wrogów. Termin: do nadejścia następnego Nakazu.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 9
358. [Słowo kluczowe [IndexPrescriptFaust_3] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=IndexPrescriptFaust_3].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
359. [Słowo kluczowe [KarmaOfIndexAlly] — nazwa] 카르마
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=KarmaOfIndexAlly].name
   kontekst: identyfikator tagu w tekstach: `[KarmaOfIndexAlly]`
   limit: do 40 znaków
   EN: Karmic Consequence
   PL: Karma
360. [Słowo kluczowe [KarmaOfIndexAlly] — opis] - 턴 시작 시,\n· 수치 10당 방어 레벨 감소 1 얻음\n· 수치 20당 취약 1 얻음\n- 최대 100
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=KarmaOfIndexAlly].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 1 Defense Level Down for every 10 Stacks\n· Gain 1 Fragile for every 20 Stacks\n- Max Stack: 100
   PL: - Na początku tury\n· za każde 10 punktów wartości zyskuje Spadek Poziomu Obrony 1\n· za każde 20 punktów wartości zyskuje Podatność 1\n- Maks. 100
361. [Słowo kluczowe [KarmaOfIndexAlly] — tekst klimatyczny] 지령을 받고, 수행한다. 그것은 하나의 업이 되어, 돌고 돌아 축적되기 마련.
   źródło: BattleKeywords-a1c9p1.json :: dataList[id=KarmaOfIndexAlly].flavor
   limit: do 200 znaków
   EN: Receive the Prescript and undertake it. Its execution is etched as karma, drawn into a ceaseless cycle that circles back to the hand of its executor.
   PL: Przyjmujesz Nakaz i go wypełniasz. Staje się on karmą, która krąży, wraca i nieuchronnie się gromadzi.

## Słowa kluczowe bitwy — BattleKeywords-a1c9p2
- plik gry: `BattleKeywords-a1c9p2.json` (opisy wyświetlane w dymkach pomocy podczas walki)

362. [Słowo kluczowe [IndexPrescriptTargetToPersonality] — nazwa] 검지의 지령 대상
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptTargetToPersonality].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptTargetToPersonality]`
   limit: do 50 znaków
   EN: The Prescript's Target - The Index
   PL: Cel Nakazu - Wskaziciel
363. [Słowo kluczowe [IndexPrescriptTargetToPersonality] — opis] 검지 소속 적에게 사용하는 스킬 위력 -2, 받는 피해량 +20%
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptTargetToPersonality].desc
   limit: do 120 znaków
   EN: Skill Power -2 against and take +20% damage from The Index enemies
   PL: Moc umiejętności użytych przeciw wrogom ze Wskaziciela -2, otrzymywane obrażenia +20%
364. [Słowo kluczowe [BlessingOfIndexPrescriptEnemy] — nazwa] 지령의 가호
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=BlessingOfIndexPrescriptEnemy].name
   kontekst: identyfikator tagu w tekstach: `[BlessingOfIndexPrescriptEnemy]`
   (powtórzenie elementu 342 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
365. [Słowo kluczowe [BlessingOfIndexPrescriptEnemy] — opis] - 수치 3당 공격 레벨 +1\n- 최대 9
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=BlessingOfIndexPrescriptEnemy].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +1 for every 3 Stack\n- Max Stack: 9
   PL: - Za każde 3 punkty wartości poziom ataku +1\n- Maks. 9
366. [Słowo kluczowe [IndexPrescript_Base_2nd] — nazwa] 지령
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescript_Base_2nd].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescript_Base_2nd]`
   (powtórzenie elementu 344 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
367. [Słowo kluczowe [IndexPrescript_Base_2nd] — opis] 특정 조건에 따라 지령[단말기]가 주어짐
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescript_Base_2nd].desc
   limit: do 120 znaków
   EN: Receive Prescript: [Device] under specific conditions
   PL: Pod określonymi warunkami otrzymuje Nakaz [Urządzenie]
368. [Słowo kluczowe [IndexPrescript_Base_2nd] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescript_Base_2nd].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
369. [Słowo kluczowe [IndexPrescriptStudent_0] — nazwa] 지령[단말기] I
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_0].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptStudent_0]`
   limit: do 40 znaków
   EN: Prescript: [Device] I
   PL: Nakaz [Urządzenie] I
370. [Słowo kluczowe [IndexPrescriptStudent_0] — opis] 지령 대상을 공격하여 적중한다.\n\n- 턴 시작 시 해금이 없을 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 3
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_0].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack and hit a Prescript's Target.\n\n- Turn Start: Gain this effect when this unit has no Unlock\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 3
   PL: Zaatakuj i traf cel Nakazu.\n\n- Zyskiwany na początku tury, gdy brak Odblokowania\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 3
371. [Słowo kluczowe [IndexPrescriptStudent_0] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_0].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
372. [Słowo kluczowe [IndexPrescriptStudent_1] — nazwa] 지령[단말기] II
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_1].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptStudent_1]`
   limit: do 40 znaków
   EN: Prescript: [Device] II
   PL: Nakaz [Urządzenie] II
373. [Słowo kluczowe [IndexPrescriptStudent_1] — opis] 지령 대상에게 첫 번째 슬롯에 장착된 스킬이 적중한다. 또는 무작위 상대를 처치한다.\n\n- 턴 시작 시 해금 - I일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 6
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_1].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hit a Prescript's Target with the Skill equipped in the first Slot, or eliminate a random target.\n\n- Turn Start: Gain this effect if this unit has Unlock - I\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 6
   PL: Traf cel Nakazu umiejętnością z pierwszego slotu. Albo zabij losowego przeciwnika.\n\n- Zyskiwany na początku tury przy Odblokowaniu - I\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 6
374. [Słowo kluczowe [IndexPrescriptStudent_1] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_1].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
375. [Słowo kluczowe [IndexPrescriptStudent_2] — nazwa] 지령[단말기] III
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_2].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptStudent_2]`
   limit: do 40 znaków
   EN: Prescript: [Device] III
   PL: Nakaz [Urządzenie] III
376. [Słowo kluczowe [IndexPrescriptStudent_2] — opis] 무작위 상대를 흐트러뜨리거나 처치한다.\n\n- 턴 시작 시 해금 - II일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_2].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stagger or eliminate a random target.\n\n- Turn Start: Gain this effect if this unit has Unlock - II\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Przełam lub zabij losowego przeciwnika.\n\n- Zyskiwany na początku tury przy Odblokowaniu - II\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 9
377. [Słowo kluczowe [IndexPrescriptStudent_2] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_2].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
378. [Słowo kluczowe [IndexPrescriptStudent_3] — nazwa] 지령[단말기] IV
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_3].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptStudent_3]`
   limit: do 40 znaków
   EN: Prescript: [Device] IV
   PL: Nakaz [Urządzenie] IV
379. [Słowo kluczowe [IndexPrescriptStudent_3] — opis] 모든 방해물을 처치한다. 기한은 다음 지령이 오기 전까지.\n\n- 턴 시작 시 해금 - III일 경우 얻음
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Eliminate all obstacles before the next Prescript arrives.\n\n- Turn Start: Gain this effect if this unit has Unlock - III
   PL: Zabij wszystkich, którzy stoją na drodze. Termin: do nadejścia następnego Nakazu.\n\n- Zyskiwany na początku tury przy Odblokowaniu - III
380. [Słowo kluczowe [IndexPrescriptStudent_3] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptStudent_3].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
381. [Słowo kluczowe [UnlockBuff_1] — nazwa] 해금 - I
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuff_1].name
   kontekst: identyfikator tagu w tekstach: `[UnlockBuff_1]`
   limit: do 40 znaków
   EN: Unlock - I
   PL: Odblokowanie - I
382. [Słowo kluczowe [UnlockBuff_1] — opis] - 공격 레벨 +1, 방어 레벨 +1\n- 전투 종료 시, 정신력 15 회복
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuff_1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +1, Defense Level +1\n- Combat End: Heal 15 SP
   PL: - Poziom ataku +1, poziom obrony +1\n- Na koniec walki odzyskuje 15 pkt Poczytalności
383. [Słowo kluczowe [UnlockBuff_2] — nazwa] 해금 - II
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuff_2].name
   kontekst: identyfikator tagu w tekstach: `[UnlockBuff_2]`
   limit: do 40 znaków
   EN: Unlock - II
   PL: Odblokowanie - II
384. [Słowo kluczowe [UnlockBuff_2] — opis] - 공격 레벨 +2, 방어 레벨 +2\n- 전투 종료 시, 정신력 30 회복
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuff_2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +2, Defense Level +2\n- Combat End: Heal 30 SP
   PL: - Poziom ataku +2, poziom obrony +2\n- Na koniec walki odzyskuje 30 pkt Poczytalności
385. [Słowo kluczowe [UnlockBuff_3] — nazwa] 해금 - III
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuff_3].name
   kontekst: identyfikator tagu w tekstach: `[UnlockBuff_3]`
   limit: do 40 znaków
   EN: Unlock - III
   PL: Odblokowanie - III
386. [Słowo kluczowe [UnlockBuff_3] — opis] - 공격 레벨 +3, 방어 레벨 +3\n- 전투 종료 시, 정신력 45 회복
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuff_3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +3, Defense Level +3\n- Combat End: Heal 45 SP
   PL: - Poziom ataku +3, poziom obrony +3\n- Na koniec walki odzyskuje 45 pkt Poczytalności
387. [Słowo kluczowe [KarmaOfIndexStudent] — nazwa] 카르마
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=KarmaOfIndexStudent].name
   kontekst: identyfikator tagu w tekstach: `[KarmaOfIndexStudent]`
   (powtórzenie elementu 359 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
388. [Słowo kluczowe [KarmaOfIndexStudent] — opis] - 턴 시작 시\n· 수치 10당 방어 레벨 감소 1 얻음\n· 수치 20당 취약 1 얻음\n- 최대 100
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=KarmaOfIndexStudent].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 1 Defense Level Down for every 10 Stacks\n· Gain 1 Fragile for every 20 Stacks\n- Max Stack: 100
   PL: - Na początku tury\n· za każde 10 punktów wartości zyskuje Spadek Poziomu Obrony 1\n· za każde 20 punktów wartości zyskuje Podatność 1\n- Maks. 100
389. [Słowo kluczowe [KarmaOfIndexStudent] — tekst klimatyczny] 지령을 받고, 수행한다. 그것은 하나의 업이 되어, 돌고 돌아 축적되기 마련.
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=KarmaOfIndexStudent].flavor
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
390. [Słowo kluczowe [Blandishment_Enemy] — nazwa] 당연한 믿음
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Blandishment_Enemy].name
   kontekst: identyfikator tagu w tekstach: `[Blandishment_Enemy]`
   limit: do 40 znaków
   EN: Faith Beyond Question
   PL: Niekwestionowana Wiara
391. [Słowo kluczowe [Blandishment_Enemy] — opis] - 속도 최솟값, 최댓값 1 증가\n- 공격 레벨 +3, 방어 레벨 +3\n- 스킬로 획득하는 호흡 위력 +1
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Blandishment_Enemy].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Offense Level +3, Defense Level +3\n- Gain +1 more Poise Potency from Skills
   PL: - Min. i maks. szybkość +1\n- Poziom ataku +3, poziom obrony +3\n- Moc Oddechu zyskiwana z umiejętności +1
392. [Słowo kluczowe [Blandishment_Enemy] — tekst klimatyczny] “다, 당연한 것 아닌가요? 삐삐가 전해주는 말들은 당연히… 다, 당연한 거잖아요?”
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Blandishment_Enemy].flavor
   limit: do 140 znaków
   EN: "Isn't... Isn't it self-evident? Each word that the beeper grants is unquestionably... b-beyond question."
   PL: “C-czy to nie oczywiste? To, co przekazuje mi Pikacz, to przecież… p-przecież oczywistość, prawda?”
393. [Słowo kluczowe [Blandishment_Shin_Enemy] — nazwa] 신(心) - 소라
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Blandishment_Shin_Enemy].name
   kontekst: identyfikator tagu w tekstach: `[Blandishment_Shin_Enemy]`
   limit: do 40 znaków
   EN: Shin (心) - Sora
   PL: Shin - Sora
394. [Słowo kluczowe [Blandishment_Shin_Enemy] — opis] - 속도 최솟값, 최댓값 1 증가\n- 공격 레벨 +2, 방어 레벨 +2\n- 스킬로 획득하는 호흡 위력과 횟수 +1\n- 가하는 피해량 +(25+잃은 체력 비율)% (최대 100%)
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Blandishment_Shin_Enemy].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Offense Level +2, Defense Level +2\n- Gain +1 more Poise Potency and Poise Count from Skills\n- Deal +(missing HP percentage + 25)% damage (max 100%)
   PL: - Min. i maks. szybkość +1\n- Poziom ataku +2, poziom obrony +2\n- Moc i licznik Oddechu zyskiwane z umiejętności +1\n- Zadawane obrażenia +(25 + procent utraconego HP)% (maks. 100%)
395. [Słowo kluczowe [PressureOfPrescript] — nazwa] 압박감
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=PressureOfPrescript].name
   kontekst: identyfikator tagu w tekstach: `[PressureOfPrescript]`
   limit: do 40 znaków
   EN: Onus
   PL: Presja
396. [Słowo kluczowe [PressureOfPrescript] — opis] - 수치 1당 가하는 피해량 +25% (최대 50%)\n- 개화 E.G.O::대행 상태면,\n· 수치가 1일 때, 최종 위력 +1\n· 수치가 2일 때, 대신 최종 위력 +3\n- 최대 2
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=PressureOfPrescript].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +25% damage for every Stack (max 50%)\n- Under Effloresced E.G.O::Procuration state:\n· At 1 Stack, Final Power +1\n· At 2 Stack, Final Power +3 instead\n- Max Stack: 2
   PL: - Zadawane obrażenia +25% za każdy punkt wartości (maks. 50%)\n- W stanie Rozkwitłe E.G.O::Pełnomocnictwo:\n· przy wartości 1 moc końcowa +1\n· przy wartości 2 zamiast tego moc końcowa +3\n- Maks. 2
397. [Słowo kluczowe [PressureOfPrescript] — tekst klimatyczny] ‘어,어떡하지. 당연한 건 당연히 수행되어야만 하는데….’
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=PressureOfPrescript].flavor
   limit: do 120 znaków
   EN: 'W-what should I do? What is unquestionable must be carried out unquestionably...'
   PL: ‘C-co robić. To, co oczywiste, oczywiście musi zostać wykonane…’
398. [Słowo kluczowe [PressureOfPrescript_2nd] — nazwa] 극심한 압박감
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=PressureOfPrescript_2nd].name
   kontekst: identyfikator tagu w tekstach: `[PressureOfPrescript_2nd]`
   limit: do 40 znaków
   EN: Extreme Onus
   PL: Skrajna Presja
399. [Słowo kluczowe [PressureOfPrescript_2nd] — opis] - 수치 1당 가하는 피해량 +50% (최대 100%)\n- 개화 E.G.O::대행 상태면,\n· 수치가 1일 때, 최종 위력 +2\n· 수치가 2일 때, 대신 더하기 코인 위력 +1, 최종 위력 +3\n- 최대 2\n- 특정 스킬 사용 시, 압박감과 동일하게 취급되어 소모됨
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=PressureOfPrescript_2nd].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +50% damage for every Stack (max 100%)\n- Under Effloresced E.G.O::Procuration state:\n· At 1 Stack, Final Power +2\n· At 2 Stack, Plus Coin Power +1 and Final Power +3 instead\n- Max Stack: 2\n- When using certain Skills, counts as Onus and is consumed
   PL: - Zadawane obrażenia +50% za każdy punkt wartości (maks. 100%)\n- W stanie Rozkwitłe E.G.O::Pełnomocnictwo:\n· przy wartości 1 moc końcowa +2\n· przy wartości 2 zamiast tego moc monety dodatniej +1, moc końcowa +3\n- Maks. 2\n- Przy użyciu określonych umiejętności liczy się jak Presja i zostaje zużyta
400. [Słowo kluczowe [BlindFaith_LowMorale] — nazwa] 지령 붕괴 위기
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=BlindFaith_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[BlindFaith_LowMorale]`
   limit: do 40 znaków
   EN: Prescript Incompliance Risk
   PL: Groźba Załamania Nakazu
401. [Słowo kluczowe [BlindFaith_LowMorale] — opis] - 사기저하\n- 지령 대상에게 가하는 피해량 +20%\n지령 대상이 아닌 대상에게 받는 피해량 +10%
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=BlindFaith_LowMorale].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal +20% damage to targets that have The Prescript's Target\n- Take +10% damage from targets that do not have The Prescript's Target
   PL: - Niskie morale\n- Obrażenia zadawane celowi Nakazu +20%\nObrażenia otrzymywane od innych celów niż cel Nakazu +10%
402. [Słowo kluczowe [BlindFaith_Panic] — nazwa] 지령 붕괴 위기
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=BlindFaith_Panic].name
   kontekst: identyfikator tagu w tekstach: `[BlindFaith_Panic]`
   (powtórzenie elementu 400 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
403. [Słowo kluczowe [BlindFaith_Panic] — opis] - 패닉\n- 지령 대상에게 가하는 피해량 +30%\n지령 대상이 아닌 대상에게 받는 피해량 +20%
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=BlindFaith_Panic].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Deal +30% damage to targets that have The Prescript's Target\n- Take +20% damage from targets that do not have The Prescript's Target
   PL: - Panika\n- Obrażenia zadawane celowi Nakazu +30%\nObrażenia otrzymywane od innych celów niż cel Nakazu +20%
404. [Słowo kluczowe [YellowHarpoon] — nazwa] 노란작살
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=YellowHarpoon].name
   kontekst: identyfikator tagu w tekstach: `[YellowHarpoon]`
   limit: do 40 znaków
   EN: The Yellow Harpoon
   PL: Żółty Harpun
405. [Słowo kluczowe [YellowHarpoon] — opis] - 턴 시작시, 신속 4, 호흡 8 얻음\n- 턴 종료시 박힌 작살을 보유한 적이 있으면, 호흡 횟수 3 증가
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=YellowHarpoon].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 4 Haste and 8 Poise\n- Turn End: Gain +3 Poise Count if an enemy has Nested Harpoon
   PL: - Na początku tury zyskuje Przyspieszenie 4, Oddech 8\n- Jeśli na koniec tury któryś wróg ma Wbity Harpun, licznik Oddechu +3
406. [Słowo kluczowe [YellowHarpoonSin] — nazwa] 신(心) - 노란작살
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=YellowHarpoonSin].name
   kontekst: identyfikator tagu w tekstach: `[YellowHarpoonSin]`
   limit: do 40 znaków
   EN: Shin(心) - The Yellow Harpoon
   PL: Shin - Żółty Harpun
407. [Słowo kluczowe [YellowHarpoonSin] — opis] - 기본 공격 레벨 +3, 기본 방어 레벨 +3\n- 전 턴에 자신을 공격한 대상 공격 시 정신력 3 회복\n- 자신의 정신력이 0 이상이면, (정신력 / 10)만큼 최종 위력 증가 (소수점 버림)
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=YellowHarpoonSin].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +3, Base Defense Level +3\n- Heal 3 SP when attacking target that attacked this unit last turn\n- At 0+ SP, gain Final Power by (SP / 10) (rounded down)
   PL: - Bazowy poziom ataku i obrony +3\n- Atakując cel, który w poprzedniej turze atakował tę postać, odzyskuje 3 pkt Poczytalności\n- Przy Poczytalności 0+ moc końcowa +(Poczytalność / 10) (w dół)
408. [Słowo kluczowe [BeeSting] — nazwa] 박힌 작살 [벌침]
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=BeeSting].name
   kontekst: identyfikator tagu w tekstach: `[BeeSting]`
   limit: do 40 znaków
   EN: Nested Harpoon [Beesting]
   PL: Wbity Harpun [Żądło Pszczoły]
409. [Słowo kluczowe [BeeSting] — opis] - 참격 내성 +0.2, 나태 내성 +0.2\n- 턴 종료 시 다음 턴에 속박 2 얻음\n- 공격 적중시 출혈 위력 1 얻음\n- 베스파에게 피격 시 궁니르 공명 2 얻음\n- 효과 제거 시 자신의 출혈 1회 발동
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=BeeSting].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Slash Resist. +0.2, Sloth Resist. +0.2\n- Turn End: Gain 2 Bind next turn\n- On Hit: Gain 1 Bleed Potency\n- When attacked by Vespa, gain 2 Gungnir's Droning\n- Activate Bleed on this unit once when this effect is removed
   PL: - Odporność na Cięcie +0,2, odporność na Lenistwo +0,2\n- Na koniec tury zyskuje na następną turę Spętanie 2\n- Przy trafieniu atakiem zyskuje Krwawienie 1\n- Po przyjęciu ciosu od Vespy zyskuje Brzęczenie Gungnira 2\n- Po usunięciu efektu własne Krwawienie aktywuje się 1 raz
410. [Słowo kluczowe [ArtifactBeeSting] — nazwa] 박힌 작살 [말벌침]
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=ArtifactBeeSting].name
   kontekst: identyfikator tagu w tekstach: `[ArtifactBeeSting]`
   limit: do 40 znaków
   EN: Nested Harpoon [Waspsting]
   PL: Wbity Harpun [Żądło Szerszenia]
411. [Słowo kluczowe [ArtifactBeeSting] — opis] - 참격 내성 +1, 나태 내성 +1\n- 턴 종료 시 다음 턴에 속박 4 얻음\n- 공격 적중시 출혈 위력 3 얻음\n- 베스파에게 피격 시 궁니르 공명 3 얻음\n- 효과 제거 시 자신의 출혈 2회 발동
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=ArtifactBeeSting].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Slash Resist. +1, Sloth Resist. +1\n- Turn End: Gain 4 Bind next turn\n- On Hit: Gain 3 Bleed Potency\n- When attacked by Vespa, gain 3 Gungnir's Droning\n- Activate Bleed on this unit 2 times when this effect is removed
   PL: - Odporność na Cięcie +1, odporność na Lenistwo +1\n- Na koniec tury zyskuje na następną turę Spętanie 4\n- Przy trafieniu atakiem zyskuje Krwawienie 3\n- Po przyjęciu ciosu od Vespy zyskuje Brzęczenie Gungnira 3\n- Po usunięciu efektu własne Krwawienie aktywuje się 2 razy
412. [Słowo kluczowe [HornetPoison] — nazwa] 궁니르 공명
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=HornetPoison].name
   kontekst: identyfikator tagu w tekstach: `[HornetPoison]`
   limit: do 40 znaków
   EN: Gungnir's Droning
   PL: Brzęczenie Gungnira
413. [Słowo kluczowe [HornetPoison] — opis] - 베스파에게 피격 시 효과 위력만큼 고정 피해를 입음\n- 턴 종료 후 횟수 1 감소 (진동 횟수를 증가시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=HornetPoison].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When attacked by Vespa, take fixed damage equal to this effect's Potency\n- Reduce Count by 1 after Turn End (Interacts the same way as normal Tremor does to effects that raise Tremor Count)
   PL: - Po przyjęciu ciosu od Vespy otrzymuje stałe obrażenia równe mocy efektu\n- Po turze licznik -1 (działają na niego efekty zwiększające licznik Drżenia)
414. [Słowo kluczowe [HornetPoison] — tekst klimatyczny] <color=#fde55d>이 작살에 박힌 상대는 공격받을수록 강해지는 떨림으로 인해 붕괴된다.</color>
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=HornetPoison].flavor
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: <color=#fde55d>, </color>
   EN: <color=#fde55d>Those impaled by the harpoon are pulverized as successive strikes amplify its vibrating force.</color>
   PL: <color=#fde55d>Kto ma w ciele ten harpun, rozpada się od drżenia, które z każdym ciosem przybiera na sile.</color>
415. [Słowo kluczowe [CriticalDmgUpVespa] — nazwa] 섬봉광검술 - 환도
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=CriticalDmgUpVespa].name
   kontekst: identyfikator tagu w tekstach: `[CriticalDmgUpVespa]`
   limit: do 50 znaków
   EN: Apic Flashburst Blade Art - Hwando
   PL: Szermierka Rozbłysku Ostrza - Szabla
416. [Słowo kluczowe [CriticalDmgUpVespa] — opis] 이번 턴 동안 치명타로 가하는 피해량이 수치당 추가로 10%씩 증가함
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=CriticalDmgUpVespa].desc
   limit: do 120 znaków
   EN: Deal +10% more damage on Critical Hit for every Stack this turn
   PL: W tej turze obrażenia krytyczne rosną o dodatkowe 10% za każdy punkt wartości
417. [Słowo kluczowe [CriticalDmgUpVespa] — tekst klimatyczny] <color=#fde55d>공간이동에 가까운 순간적이고 폭발적인 도약법을 다루는 자에게 알맞은 검술.\n동부에서 전해져 내려온다.\n소년은 생과 사를 오가는 시술을 필사의 마음으로 받아들였고, 끝내 이겨내어 자격을 증명했다.</color>
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=CriticalDmgUpVespa].flavor
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <color=#fde55d>, </color>, \n
   EN: <color=#fde55d>A swordfighting style originating from the East, suited to those who employ instantaneous bursts of leaping movement that verge on teleportation.\n\nThe boy braved the life-threatening augmentation with a desperate resolve, and his survival proved his worth.</color>
   PL: <color=#fde55d>Szermierka dla tych, którzy władają gwałtownym, wybuchowym skokiem, niemal równym teleportacji.\nPrzekazywana na Wschodzie.\nChłopiec z determinacją przyjął zabieg na granicy życia i śmierci, przetrwał go i dowiódł swej godności.</color>
418. [Słowo kluczowe [Vespa_LowMorale] — nazwa] 언짢음
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Vespa_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Vespa_LowMorale]`
   limit: do 40 znaków
   EN: Vexation
   PL: Irytacja
419. [Słowo kluczowe [Vespa_LowMorale] — opis] - 사기 저하\n- 관통 위력 증가 1, 정신력 회복 효율 감소 1 얻음
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Vespa_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Pierce Power Up and 1 SP Heal Efficiency Down
   PL: - Niskie morale\n- Zyskuje Wzrost Mocy Przebicia 1, Mniejsze Odzyskiwanie Poczytalności 1
420. [Słowo kluczowe [Vespa_Panic] — nazwa] 언짢음
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Vespa_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Vespa_Panic]`
   (powtórzenie elementu 418 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Słowo kluczowe [Vespa_Panic] — opis] - 패닉\n- 관통 위력 증가 2, 관통 피해량 증가 1, 정신력 회복 효율 감소 2 얻음
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Vespa_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Pierce Power Up, 1 Pierce DMG Up, and 2 SP Heal Efficiency Down
   PL: - Panika\n- Zyskuje Wzrost Mocy Przebicia 2, Wzrost Obrażeń od Przebicia 1, Mniejsze Odzyskiwanie Poczytalności 2
422. [Słowo kluczowe [ScarBygoneDays_LowMorale] — nazwa] 애증
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=ScarBygoneDays_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[ScarBygoneDays_LowMorale]`
   limit: do 40 znaków
   EN: Affection and Resentment
   PL: Miłość i Uraza
423. [Słowo kluczowe [ScarBygoneDays_LowMorale] — opis] 료슈에게 가하는 피해량과 받는 피해량 +10%
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=ScarBygoneDays_LowMorale].desc
   limit: do 120 znaków
   EN: Deal +10% damage to and take +10% damage from Ryōshū
   PL: Obrażenia zadawane Ryōshū i otrzymywane od niej +10%
424. [Słowo kluczowe [ScarBygoneDays_Panic] — nazwa] 애증
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=ScarBygoneDays_Panic].name
   kontekst: identyfikator tagu w tekstach: `[ScarBygoneDays_Panic]`
   (powtórzenie elementu 422 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
425. [Słowo kluczowe [ScarBygoneDays_Panic] — opis] 료슈에게 가하는 피해량과 받는 피해량 +20%
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=ScarBygoneDays_Panic].desc
   limit: do 120 znaków
   EN: Deal +20% damage to and take +20% damage from Ryōshū
   PL: Obrażenia zadawane Ryōshū i otrzymywane od niej +20%
426. [Słowo kluczowe [PhantomIncision] — nazwa] 검흔[잔상]
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=PhantomIncision].name
   kontekst: identyfikator tagu w tekstach: `[PhantomIncision]`
   limit: do 40 znaków
   EN: Bladetrail [Afterimage]
   PL: Ślad Ostrza [Powidok]
427. [Słowo kluczowe [PhantomIncision] — opis] - 최댓값 : 99\n- 턴 시작시 수치 10당 취약 1 얻음 (최대 5)
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=PhantomIncision].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 99\n- Turn Start: Gain 1 Fragile for every 10 Stack (max 5)
   PL: - Maks. wartość: 99\n- Na początku tury za każde 10 punktów wartości zyskuje Podatność 1 (maks. 5)
428. [Słowo kluczowe [PhantomIncisionTotal] — nazwa] 지혜성도
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=PhantomIncisionTotal].name
   kontekst: identyfikator tagu w tekstach: `[PhantomIncisionTotal]`
   limit: do 40 znaków
   EN: Dihui Star's Blade
   PL: Miecz Gwiazdy Mądrości Ziemi
429. [Słowo kluczowe [PhantomIncisionTotal] — opis] - 현재 스테이지의 검흔[잔상] 수치 총합
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=PhantomIncisionTotal].desc
   limit: do 120 znaków
   EN: - Total sum of Bladetrail [Afterimage] Stack in this Encounter
   PL: - Suma wartości efektów Ślad Ostrza [Powidok] na bieżącym etapie
430. [Słowo kluczowe [LvDownLittleFingerBoss] — nazwa] 관망
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=LvDownLittleFingerBoss].name
   kontekst: identyfikator tagu w tekstach: `[LvDownLittleFingerBoss]`
   limit: do 40 znaków
   EN: Silent Regard
   PL: Obserwacja z Dystansu
431. [Słowo kluczowe [LvDownLittleFingerBoss] — opis] 미사용 버프
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=LvDownLittleFingerBoss].desc
   limit: do 120 znaków
   EN: UNUSED BUFF
   PL: Nieużywane wzmocnienie
432. [Słowo kluczowe [TimeGapAb] — nazwa] 괴리
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeGapAb].name
   kontekst: identyfikator tagu w tekstach: `[TimeGapAb]`
   limit: do 40 znaków
   EN: Disjunction
   PL: Rozdźwięk
433. [Słowo kluczowe [TimeGapAb] — opis] - 턴 시작 시 수치만큼 부위가 보호막 얻음\n- 보호막이 감소하면 수치도 감소함
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeGapAb].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: The Part gains Shield equal to Stack\n- Reduction in the Shield reduces the Stack as well
   PL: - Na początku tury części zyskują Tarczę równą wartości\n- Gdy Tarcza maleje, maleje też wartość
434. [Słowo kluczowe [TimeEntangleFour] — nazwa] 4중 잔상 얽힘
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleFour].name
   kontekst: identyfikator tagu w tekstach: `[TimeEntangleFour]`
   limit: do 50 znaków
   EN: Fourfold Afterimage Entanglement
   PL: Poczwórne Splątanie Powidoków
435. [Słowo kluczowe [TimeEntangleFour] — opis] 잔상 얽힘 4단계\n- 자신의 속도 최댓값, 최솟값 -2\n- 자신의 공격 적중시 아래 효과 적용\n  · 독 1 부여\n  · 출혈 2 부여\n  · 다음 턴에 속박 1 부여\n  · 화상 2 부여
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleFour].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stage 4 Afterimage Entanglement\n- Min & Max Speed -2 for this unit\n- On Hit, activate the following effects:\n  · Inflict 1 Poison\n  · Inflict 2 Bleed\n  · Inflict 1 Bind next turn\n  · Inflict 2 Burn
   PL: Splątanie powidoków, stopień 4\n- Własna maks. i min. szybkość -2\n- Przy trafieniu własnym atakiem:\n  · nakłada Truciznę 1\n  · nakłada Krwawienie 2\n  · nakłada na następną turę Spętanie 1\n  · nakłada Oparzenie 2
436. [Słowo kluczowe [TimeEntangleFour] — podsumowanie] 잔상 얽힘 4단계
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleFour].summary
   limit: do 120 znaków
   EN: Stage 4 Afterimage Entanglement
   PL: Splątanie powidoków, stopień 4
437. [Słowo kluczowe [TimeEntangleThree] — nazwa] 3중 잔상 얽힘
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleThree].name
   kontekst: identyfikator tagu w tekstach: `[TimeEntangleThree]`
   limit: do 50 znaków
   EN: Threefold Afterimage Entanglement
   PL: Potrójne Splątanie Powidoków
438. [Słowo kluczowe [TimeEntangleThree] — opis] 잔상 얽힘 3단계\n- 자신의 공격 적중시 아래 효과 적용\n  · 출혈 2 부여\n  · 다음 턴에 속박 1 부여\n  · 화상 2 부여
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleThree].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stage 3 Afterimage Entanglement\n- On Hit, activate the following effects:\n  · Inflict 2 Bleed\n  · Inflict 1 Bind next turn\n  · Inflict 2 Burn
   PL: Splątanie powidoków, stopień 3\n- Przy trafieniu własnym atakiem:\n  · nakłada Krwawienie 2\n  · nakłada na następną turę Spętanie 1\n  · nakłada Oparzenie 2
439. [Słowo kluczowe [TimeEntangleThree] — podsumowanie] 잔상 얽힘 3단계
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleThree].summary
   limit: do 120 znaków
   EN: Stage 3 Afterimage Entanglement
   PL: Splątanie powidoków, stopień 3
440. [Słowo kluczowe [TimeEntangleTwo] — nazwa] 2중 잔상 얽힘
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleTwo].name
   kontekst: identyfikator tagu w tekstach: `[TimeEntangleTwo]`
   limit: do 50 znaków
   EN: Twofold Afterimage Entanglement
   PL: Podwójne Splątanie Powidoków
441. [Słowo kluczowe [TimeEntangleTwo] — opis] 잔상 얽힘 2단계\n- 자신의 공격 적중시 아래 효과 적용\n  · 다음 턴에 속박 1 부여\n  · 화상 2 부여
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleTwo].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stage 2 Afterimage Entanglement\n- On Hit, activate the following effects:\n  · Inflict 1 Bind next turn\n  · Inflict 2 Burn
   PL: Splątanie powidoków, stopień 2\n- Przy trafieniu własnym atakiem:\n  · nakłada na następną turę Spętanie 1\n  · nakłada Oparzenie 2
442. [Słowo kluczowe [TimeEntangleTwo] — podsumowanie] 잔상 얽힘 2단계
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleTwo].summary
   limit: do 120 znaków
   EN: Stage 2 Afterimage Entanglement
   PL: Splątanie powidoków, stopień 2
443. [Słowo kluczowe [TimeEntangleOne] — nazwa] 1중 잔상 얽힘
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleOne].name
   kontekst: identyfikator tagu w tekstach: `[TimeEntangleOne]`
   limit: do 50 znaków
   EN: Onefold Afterimage Entanglement
   PL: Pojedyncze Splątanie Powidoków
444. [Słowo kluczowe [TimeEntangleOne] — opis] 잔상 얽힘 1단계\n- 자신의 공격 적중시 아래 효과 적용\n  · 화상 2 부여
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleOne].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stage 1 Afterimage Entanglement\n- On Hit, activate the following effects:\n  · Inflict 2 Burn
   PL: Splątanie powidoków, stopień 1\n- Przy trafieniu własnym atakiem:\n  · nakłada Oparzenie 2
445. [Słowo kluczowe [TimeEntangleOne] — podsumowanie] 잔상 얽힘 1단계
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleOne].summary
   limit: do 120 znaków
   EN: Stage 1 Afterimage Entanglement
   PL: Splątanie powidoków, stopień 1
446. [Słowo kluczowe [LittleFingerBoss_Shin] — nazwa] 신(心) - 지혜성
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=LittleFingerBoss_Shin].name
   kontekst: identyfikator tagu w tekstach: `[LittleFingerBoss_Shin]`
   limit: do 40 znaków
   EN: Shin (心) - Dihui Star
   PL: Shin - Gwiazda Mądrości Ziemi
447. [Słowo kluczowe [LittleFingerBoss_Shin] — opis] - 최댓값 : 3\n- 턴 시작 시 아래 효과 적용\n· 수치 1당 호흡 위력 5, 호흡 횟수 1 얻음\n· 자신의 잃은 체력 15% 당 참격 피해량 증가 1 얻음 (최대 5)
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=LittleFingerBoss_Shin].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn Start: Apply the following effects\n· Gain 5 Poise Potency and +1 Poise Count for every Stack\n· Gain 1 Slash DMG Up for every 15% missing HP on self (max 5)
   PL: - Maks. wartość: 3\n- Na początku tury:\n· za każdy punkt wartości zyskuje Oddech 5 (licznik +1)\n· za każde 15% utraconego HP zyskuje Wzrost Obrażeń od Cięcia 1 (maks. 5)
448. [Słowo kluczowe [RyoshuParrySoji] — nazwa] 뒤엉키고 틀어진 기억과 추억
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=RyoshuParrySoji].name
   kontekst: identyfikator tagu w tekstach: `[RyoshuParrySoji]`
   limit: do 70 znaków
   EN: Twisted and Disjointed Memory and Recollection
   PL: Splątane, Wypaczone Wspomnienia i Pamięć
449. [Słowo kluczowe [RyoshuParrySoji] — opis] - 스킬 슬롯 수 +1\n- 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (턴당 1회)\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=RyoshuParrySoji].desc
   limit: do 630 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn (once per turn)\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Sloty umiejętności +1\n- Obrażenia zadawane Ojcu Małego Palca i od niego otrzymywane +20%; po wygranym starciu Poczytalność Ojca Małego Palca -5\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\n- W tej walce przy użyciu własnej umiejętności: zasób E.G.O jej typu +1, losowy najmniej zgromadzony zasób E.G.O +1 (2 razy na turę)\n- Nie może się wycofać
450. [Słowo kluczowe [RyoshuParrySoji] — podsumowanie] 생존한 아군이 있으면, 체력이 1 미만으로 감소하지 않음
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=RyoshuParrySoji].summary
   limit: do 120 znaków
   EN: If there is a surviving ally, HP does not drop below 1
   PL: Dopóki żyje jakiś sojusznik, HP nie spada poniżej 1
451. [Słowo kluczowe [RyoshuStartA1C9P2] — nazwa] 난도질당한 기억
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=RyoshuStartA1C9P2].name
   kontekst: identyfikator tagu w tekstach: `[RyoshuStartA1C9P2]`
   (powtórzenie elementu 171 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
452. [Słowo kluczowe [RyoshuStartA1C9P2] — opis] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되면, 다음 턴 시작 시 흐트러짐 해제하고, 공격 위력 증가 1 얻음 (전투당 1회)
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=RyoshuStartA1C9P2].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When Staggered, immediately recover from Stagger at the start of the next turn and gain 1 Attack Power Up (once per Encounter)
   PL: - Sloty umiejętności +1\n- Obrażenia zadawane wrogom z Domu Pająków +10%\n- Po przełamaniu na początku następnej tury wychodzi z niego i zyskuje Wzrost Mocy Ataku 1 (1 raz na walkę)
453. [Słowo kluczowe [Ryoshu_IndexFightBuff] — nazwa] 난도질당한 기억과 추억
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Ryoshu_IndexFightBuff].name
   kontekst: identyfikator tagu w tekstach: `[Ryoshu_IndexFightBuff]`
   limit: do 50 znaków
   EN: Mutilated Memory and Recollection
   PL: Poszatkowane Wspomnienia i Pamięć
454. [Słowo kluczowe [Ryoshu_IndexFightBuff] — opis] - 스킬 슬롯 수 +1\n- 거미집 소속 적에게 입히는 피해량 +10%\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (턴당 1회)\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Ryoshu_IndexFightBuff].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Deal +10% damage to The House of Spiders enemies\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn (once per turn)\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Sloty umiejętności +1\n- Obrażenia zadawane wrogom z Domu Pająków +10%\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1 (1 raz na turę)\n- W tej walce przy użyciu własnej umiejętności: zasób E.G.O jej typu +1, losowy najmniej zgromadzony zasób E.G.O +1 (2 razy na turę)\n- Nie może się wycofać
455. [Słowo kluczowe [Ryoshu_IndexFightBuff] — podsumowanie] 료슈 특수 효과
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Ryoshu_IndexFightBuff].summary
   limit: do 120 znaków
   EN: Ryōshū Exclusive Effect
   PL: Efekt specjalny Ryōshū
456. [Słowo kluczowe [Malkuth_Imperfect] — nazwa] 말쿠트의 통치 - 불완전 현현
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Malkuth_Imperfect].name
   kontekst: identyfikator tagu w tekstach: `[Malkuth_Imperfect]`
   limit: do 60 znaków
   EN: Malkuth's Reign - Imperfect Manifestation
   PL: Panowanie Malkuth - Niepełne Objawienie
457. [Słowo kluczowe [Malkuth_Imperfect] — opis] <i><color=#d3a562>완전하지는 않지만 왕국을 다스릴 힘의 편린</color></i>
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Malkuth_Imperfect].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <i>, <color=#d3a562>, </color>, </i>
   EN: <i><color=#d3a562>An imperfect glimpse of the power that shall reign over the Kingdom</color></i>
   PL: <i><color=#d3a562>Okruch mocy, która, choć niepełna, wystarczy, by rządzić królestwem</color></i>
458. [Słowo kluczowe [TimeEntangleDesc] — nazwa] 잔상 얽힘
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleDesc].name
   kontekst: identyfikator tagu w tekstach: `[TimeEntangleDesc]`
   limit: do 40 znaków
   EN: Afterimage Entanglement
   PL: Splątanie Powidoków
459. [Słowo kluczowe [TimeEntangleDesc] — opis] 잔상이 얽혀있는 상태\n패턴이 진행됨에 따라 단계가 변화함
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=TimeEntangleDesc].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Afterimages are Entangled\nEffect Stage changes with the progress of combat pattern
   PL: Stan splątanych powidoków\nStopień zmienia się w miarę postępu wzorca
460. [Słowo kluczowe [IndexPrescriptDon_0] — nazwa] 지령[단말기] I
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_0].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptDon_0]`
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
461. [Słowo kluczowe [IndexPrescriptDon_0] — opis] 지령 표식이 새겨진 스킬을 사용하거나 적중한다.\n\n- 턴 시작 시 해금이 없을 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 3
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_0].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Use a Skill marked with Mark of the Prescript or hit a target with a marked Skill.\n\n- Turn Start: Gain this effect when this unit has no Unlock\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 3
   PL: Użyj umiejętności ze Znakiem Nakazu lub traf nią.\n\n- Zyskiwany na początku tury, gdy brak Odblokowania\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 3
462. [Słowo kluczowe [IndexPrescriptDon_0] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_0].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
463. [Słowo kluczowe [IndexPrescriptDon_1] — nazwa] 지령[단말기] II
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_1].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptDon_1]`
   (powtórzenie elementu 372 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
464. [Słowo kluczowe [IndexPrescriptDon_1] — opis] 지령 표식이 새겨진 스킬이 적중한다.\n\n- 턴 시작 시 해금 - I일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 6
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_1].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hit a target with a Skill marked with Mark of the Prescript.\n\n- Turn Start: Gain this effect if this unit has Unlock - I\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 6
   PL: Traf umiejętnością ze Znakiem Nakazu.\n\n- Zyskiwany na początku tury przy Odblokowaniu - I\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 6
465. [Słowo kluczowe [IndexPrescriptDon_1] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_1].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
466. [Słowo kluczowe [IndexPrescriptDon_2] — nazwa] 지령[단말기] III
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_2].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptDon_2]`
   (powtórzenie elementu 375 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
467. [Słowo kluczowe [IndexPrescriptDon_2] — opis] E.G.O 각성 스킬 또는 개화 E.G.O::대행 상태에서 지령 표식이 새겨진 ‘스킬 3’이 적중한다.\n\n- 턴 시작 시 해금 - II일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_2].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Hit a target with E.G.O Awakening Skill, or, in Effloresced E.G.O::Procuration state, 'Skill 3' marked with Mark of the Prescript.\n\n- Turn Start: Gain this effect if this unit has Unlock - II\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Traf umiejętnością Przebudzenia E.G.O lub ‘Umiejętnością 3’ ze Znakiem Nakazu w stanie Rozkwitłe E.G.O::Pełnomocnictwo.\n\n- Zyskiwany na początku tury przy Odblokowaniu - II\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 9
468. [Słowo kluczowe [IndexPrescriptDon_2] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_2].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
469. [Słowo kluczowe [IndexPrescriptDon_3] — nazwa] 지령[단말기] IV
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_3].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptDon_3]`
   (powtórzenie elementu 378 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
470. [Słowo kluczowe [IndexPrescriptDon_3] — opis] 모든 적을 처치한다. 기한은 다음 지령이 오기 전까지.\n\n- 턴 시작 시 해금 - III일 경우 얻음
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Eliminate all enemies before the next Prescript arrives.\n\n- Turn Start: Gain this effect if this unit has Unlock - III
   PL: Zabij wszystkich wrogów. Termin: do nadejścia następnego Nakazu.\n\n- Zyskiwany na początku tury przy Odblokowaniu - III
471. [Słowo kluczowe [IndexPrescriptDon_3] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=IndexPrescriptDon_3].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
472. [Słowo kluczowe [UnlockBuff_Base] — nazwa] 해금
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuff_Base].name
   kontekst: identyfikator tagu w tekstach: `[UnlockBuff_Base]`
   limit: do 40 znaków
   EN: Unlock
   PL: Odblokowanie
473. [Słowo kluczowe [UnlockBuff_Base] — opis] - 지령의 가호가 일정 수치 이상이면 획득\n- 지령의 가호 수치에 따라 단계 증가\n- 최대 3단계까지 달성 가능
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuff_Base].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain this effect when over certain Grace of the Prescript Stack\n- Effect stage increases based on Grace of the Prescript Stack\n- Max: Stage 3
   PL: - Zyskiwane, gdy Błogosławieństwo Nakazu osiągnie odpowiednią wartość\n- Stopień rośnie wraz z wartością Błogosławieństwa Nakazu\n- Maks. 3 stopnie
474. [Słowo kluczowe [UnlockBuffAlly_1] — nazwa] 해금 - I
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuffAlly_1].name
   kontekst: identyfikator tagu w tekstach: `[UnlockBuffAlly_1]`
   (powtórzenie elementu 381 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
475. [Słowo kluczowe [UnlockBuffAlly_1] — opis] - 방어 레벨 +1\n- 전투 종료 시, 정신력 5 회복
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuffAlly_1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Defense Level +1\n- Combat End: Heal 5 SP
   PL: - Poziom obrony +1\n- Na koniec walki odzyskuje 5 pkt Poczytalności
476. [Słowo kluczowe [UnlockBuffAlly_2] — nazwa] 해금 - II
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuffAlly_2].name
   kontekst: identyfikator tagu w tekstach: `[UnlockBuffAlly_2]`
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
477. [Słowo kluczowe [UnlockBuffAlly_2] — opis] - 방어 레벨 +2\n- 전투 종료 시, 정신력 10 회복
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuffAlly_2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Defense Level +2\n- Combat End: Heal 10 SP
   PL: - Poziom obrony +2\n- Na koniec walki odzyskuje 10 pkt Poczytalności
478. [Słowo kluczowe [UnlockBuffAlly_3] — nazwa] 해금 - III
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuffAlly_3].name
   kontekst: identyfikator tagu w tekstach: `[UnlockBuffAlly_3]`
   (powtórzenie elementu 385 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
479. [Słowo kluczowe [UnlockBuffAlly_3] — opis] - 방어 레벨 +3\n- 전투 종료 시, 정신력 15 회복
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=UnlockBuffAlly_3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Defense Level +3\n- Combat End: Heal 15 SP
   PL: - Poziom obrony +3\n- Na koniec walki odzyskuje 15 pkt Poczytalności
480. [Słowo kluczowe [Blandishment] — nazwa] 당연한 믿음
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Blandishment].name
   kontekst: identyfikator tagu w tekstach: `[Blandishment]`
   (powtórzenie elementu 390 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
481. [Słowo kluczowe [Blandishment] — opis] - 속도 최솟값, 최댓값 1 증가\n- 공격 레벨 +2, 방어 레벨 +2\n- 기본 스킬로 획득하는 호흡 위력 +1\n- 기본 공격 스킬의 정신력 감소 효과로 정신력이 -15 미만으로 내려가지 않음\n- 최댓값 : 1
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Blandishment].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Offense Level +2, Defense Level +2\n- Gain 1 more Poise Potency from Base Skills\n- This unit's SP does not drop below -15 from SP loss effects on this unit's Base Attack Skills\n- Max Stack: 1
   PL: - Min. i maks. szybkość +1\n- Poziom ataku +2, poziom obrony +2\n- Moc Oddechu zyskiwana z podstawowych umiejętności +1\n- Spadek Poczytalności z efektów podstawowych umiejętności ataku nie schodzi poniżej -15\n- Maks. wartość: 1
482. [Słowo kluczowe [Blandishment_Shin] — nazwa] 신(心) - 대행
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Blandishment_Shin].name
   kontekst: identyfikator tagu w tekstach: `[Blandishment_Shin]`
   limit: do 40 znaków
   EN: Shin (心) - Procuration
   PL: Shin - Pełnomocnictwo
483. [Słowo kluczowe [Blandishment_Shin] — opis] - 속도 최솟값, 최댓값 2 증가\n- 공격 레벨 +1, 방어 레벨 +1\n- 기본 스킬로 획득하는 호흡 위력과 횟수 +1\n- 기본 스킬의 피해량 +(잃은 체력 비율/2)% (최대 40%)\n- 최댓값 : 1
   źródło: BattleKeywords-a1c9p2.json :: dataList[id=Blandishment_Shin].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +2\n- Offense Level +1, Defense Level +1\n- Gain 1 more Poise Potency and Poise Count from Base Skills\n- Deal +(missing HP percentage / 2)% damage with Base Skills (max 40%)\n- Max Stack: 1
   PL: - Min. i maks. szybkość +2\n- Poziom ataku +1, poziom obrony +1\n- Moc i licznik Oddechu zyskiwane z podstawowych umiejętności +1\n- Obrażenia podstawowych umiejętności +(procent utraconego HP / 2)% (maks. 40%)\n- Maks. wartość: 1

## Słowa kluczowe bitwy — BattleKeywords-a1c9p3
- plik gry: `BattleKeywords-a1c9p3.json` (opisy wyświetlane w dymkach pomocy podczas walki)

484. [Słowo kluczowe [MosesWhiteBreathMental] — nazwa] 하얀 숨 - 정신 보호
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesWhiteBreathMental].name
   kontekst: identyfikator tagu w tekstach: `[MosesWhiteBreathMental]`
   limit: do 50 znaków
   EN: White Breath - Safeguard the Mind
   PL: Biały Oddech - Ochrona Umysłu
485. [Słowo kluczowe [MosesWhiteBreathMental] — opis] - 캐릭터의 기본 정신력 증가 조건에 의한 정신력 회복량 5 증가\n- 캐릭터의 기본 정신력 감소 조건에 의한 정신력 감소량 5 감소\n- 턴 종료시 1 감소
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesWhiteBreathMental].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Amount of SP healed due to the unit's 'Base factors increasing Sanity(SP)' increases by 5\n- Amount of SP lost due to the unit's 'Base factors decreasing Sanity(SP)' decreases by 5\n- Turn End: Lose 1 Stack
   PL: - Odzyskiwana Poczytalność z podstawowych warunków wzrostu tej postaci +5\n- Utrata Poczytalności z podstawowych warunków spadku tej postaci -5\n- Na koniec tury wartość -1
486. [Słowo kluczowe [MosesRedBreathBody] — nazwa] 붉은 숨 - 육체 강화
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesRedBreathBody].name
   kontekst: identyfikator tagu w tekstach: `[MosesRedBreathBody]`
   limit: do 50 znaków
   EN: Red Breath - Strengthen the Body
   PL: Czerwony Oddech - Wzmocnienie Ciała
487. [Słowo kluczowe [MosesRedBreathBody] — opis] - (자신의 정신력 / 10)만큼 공격 레벨, 방어 레벨이 증가함 (소수점 버림)\n- 턴 종료시 1 감소
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesRedBreathBody].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain +(SP/10) Offense Level and Defense Level (rounded down)\n- Turn End: Lose 1 Stack
   PL: - Poziom ataku i obrony +(własna Poczytalność / 10) (z zaokrągleniem w dół)\n- Na koniec tury wartość -1
488. [Słowo kluczowe [MosesRedBreathShield] — nazwa] 붉은 숨 - 보호
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesRedBreathShield].name
   kontekst: identyfikator tagu w tekstach: `[MosesRedBreathShield]`
   limit: do 40 znaków
   EN: Red Breath - Protect
   PL: Czerwony Oddech - Ochrona
489. [Słowo kluczowe [MosesRedBreathShield] — opis] - 턴 시작시 이번 턴 동안 보호막 30 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesRedBreathShield].desc
   limit: do 120 znaków
   EN: - Turn Start: Gain 30 Shield for this turn
   PL: - Na początku tury zyskuje na tę turę 30 pkt Tarczy
490. [Słowo kluczowe [MosesPurpleBreathBind] — nazwa] 보라색 숨 - 히스테릭
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesPurpleBreathBind].name
   kontekst: identyfikator tagu w tekstach: `[MosesPurpleBreathBind]`
   limit: do 40 znaków
   EN: Purple Breath - Hysteria
   PL: Fioletowy Oddech - Histeria
491. [Słowo kluczowe [MosesPurpleBreathBind] — opis] - 최댓값: 4\n- 턴 종료시 체력, 정신력 수치만큼 감소\n- 턴 종료시 모제스의 체력, 정신력 수치만큼 감소\n- 다음 턴에 취약 2, 속박 3, 더하기 코인 약화 3 얻음\n- 효과 발동시 1 감소
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesPurpleBreathBind].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Turn End: Lose HP and SP equal to Stack\n- Turn End: Moses loses HP and SP equal to Stack\n- Gain 2 Fragile, 3 Bind, and 3 Plus Coin Drop next turn\n- Lose 1 Stack when this effect is triggered
   PL: - Maks. wartość: 4\n- Na koniec tury traci HP i Poczytalność równe wartości\n- Na koniec tury HP i Poczytalność Moses maleją o wartość\n- W następnej turze Podatność 2, Spętanie 3, Osłabienie Monet Dodatnich 3\n- Po aktywacji wartość -1
492. [Słowo kluczowe [MosesRedBreathCharge] — nazwa] 깊은 숨 - 붉은색
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesRedBreathCharge].name
   kontekst: identyfikator tagu w tekstach: `[MosesRedBreathCharge]`
   limit: do 40 znaków
   EN: Deep Breath - Red
   PL: Głęboki Oddech - Czerwień
493. [Słowo kluczowe [MosesRedBreathCharge] — opis] - 최댓값: 3\n- <color=#ff6000><mark color=#ff000040><b><u>턴 종료시 최댓값이면, 강력한 스킬을 사용함</color></mark></b></u>\n- 특정 스킬 사용시 소모됨\n- 해당 버프가 있으면 패닉 상태가 되지 않음\n- 받는 피해 +(수치 x 20)%, 방어 레벨 수치만큼 감소\n- 턴 종료시 체력 피해 10, 정신력 피해 20 받음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesRedBreathCharge].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Max Stack: 3\n- <color=#ff6000><mark color=#ff000040><b><u>Turn End: At Max Stack, use a powerful Skill</color></mark></b></u>\n- Consumed when using a certain Skill\n- Becomes immune to Panic under this effect\n- Take +(Stack x 20)% damage and lose Defense Level equal to Stack\n- Turn End: Take 10 HP damage and 20 SP damage
   PL: - Maks. wartość: 3\n- <color=#ff6000><mark color=#ff000040><b><u>Przy maks. wartości na koniec tury potężna umiejętność</color></mark></b></u>\n- Zużywają ją określone umiejętności\n- Nie wpada w Panikę\n- Otrzymywane obrażenia +(wartość x 20)%, poziom obrony -wartość\n- Na koniec tury -10 HP i -20 Poczytalności
494. [Słowo kluczowe [MosesRedBreathCharge] — tekst klimatyczny] 깊게 가라앉아, 호흡 하나마다 붉은색의 표상을 떠올리며 숨을 삼킨다.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesRedBreathCharge].flavor
   limit: do 120 znaków
   EN: Sink deeper and let the crimson images surface with every breath.
   PL: Zanurza się głęboko i z każdym wdechem przywołuje obraz czerwieni, łykając oddech.
495. [Słowo kluczowe [MosesRedBreathAttack] — nazwa] 붉은 숨 - 내달리는 몸
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesRedBreathAttack].name
   kontekst: identyfikator tagu w tekstach: `[MosesRedBreathAttack]`
   limit: do 50 znaków
   EN: Red Breath - Push the Body's Limit
   PL: Czerwony Oddech - Ciało w Pędzie
496. [Słowo kluczowe [MosesRedBreathAttack] — opis] - 공격 레벨 5 증가\n- 기본 스킬의 합 위력 +5
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesRedBreathAttack].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 5 Offense Level\n- Base Skill Clash Power +5
   PL: - Poziom ataku +5\n- Siła starcia podstawowych umiejętności +5
497. [Słowo kluczowe [MosesSin] — nazwa] 신(心) - 모제스
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesSin].name
   kontekst: identyfikator tagu w tekstach: `[MosesSin]`
   limit: do 40 znaków
   EN: Shin (心) - Moses
   PL: Shin - Moses
498. [Słowo kluczowe [MosesSin] — opis] - 방어 레벨 +3, 수비 위력 +2\n- 스킬 효과로 자신의 정신력을 감소했으면, 다음 턴에 보호를 (정신력 감소량 / 5)만큼 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesSin].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Defense Level +3, Defense Power +2\n- If this unit lost SP due to its Skill's SP loss effects, gain Protection equal to (SP lost / 5) next turn
   PL: - Poziom obrony +3, moc obrony +2\n- Jeśli efekt umiejętności obniżył własną Poczytalność, zyskuje na następną turę Ochronę równą (utracona Poczytalność / 5)
499. [Słowo kluczowe [MosesWarPTSD] — nazwa] 그 날의 기억
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesWarPTSD].name
   kontekst: identyfikator tagu w tekstach: `[MosesWarPTSD]`
   limit: do 40 znaków
   EN: Memories of that Day
   PL: Wspomnienia Tamtego Dnia
500. [Słowo kluczowe [MosesWarPTSD] — opis] - 기본 공격 레벨 -??\n- 기본 방어 레벨 -??\n- 턴 시작시 신속 5 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesWarPTSD].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Attack Level -??\n- Base Defense Level -??\n- Turn Start: Gain 5 Haste
   PL: - Bazowy poziom ataku -??\n- Bazowy poziom obrony -??\n- Na początku tury zyskuje Przyspieszenie 5
501. [Słowo kluczowe [MosesMiddle_LowMorale] — nazwa] 돌이킬 수 없이 망가진 몸
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesMiddle_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[MosesMiddle_LowMorale]`
   limit: do 40 znaków
   EN: Body Broken Beyond Repair
   PL: Ciało Zniszczone Bezpowrotnie
502. [Słowo kluczowe [MosesMiddle_LowMorale] — opis] - 사기 저하\n- 턴 시작시 에즈라, 베스파에게 수비 위력 증가 +2 부여, 취약 1 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesMiddle_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Fragile and apply +2 Defense Power Up to Ezra and Vespa
   PL: - Niskie morale\n- Na początku tury nakłada na Ezrę i Vespę Wzrost Mocy Obrony +2, zyskuje Podatność 1
503. [Słowo kluczowe [MosesMiddle_Panic] — nazwa] 돌이킬 수 없이 망가진 몸
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesMiddle_Panic].name
   kontekst: identyfikator tagu w tekstach: `[MosesMiddle_Panic]`
   (powtórzenie elementu 501 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
504. [Słowo kluczowe [MosesMiddle_Panic] — opis] - 패닉\n- 취약을 1 얻고, ‘숨 고르기’를 사용함
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MosesMiddle_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 1 Fragile and use 'Steady the Breath'
   PL: - Panika\n- Zyskuje Podatność 1 i używa ‘Złapania oddechu’
505. [Słowo kluczowe [EzraMiddle_LowMorale] — nazwa] 자기 방어 - 가면
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=EzraMiddle_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[EzraMiddle_LowMorale]`
   limit: do 40 znaków
   EN: Insecurity: Mask
   PL: Samoobrona - Maska
506. [Słowo kluczowe [EzraMiddle_LowMorale] — opis] - 사기 저하\n- 공격 위력 감소 1 얻음\n- 방어 레벨 증가 2 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=EzraMiddle_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Attack Power Down\n- Gain 2 Defense Level Up
   PL: - Niskie morale\n- Zyskuje Spadek Mocy Ataku 1\n- Zyskuje Wzrost Poziomu Obrony 2
507. [Słowo kluczowe [EzraMiddle_Panic] — nazwa] 자기 방어 - 가면
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=EzraMiddle_Panic].name
   kontekst: identyfikator tagu w tekstach: `[EzraMiddle_Panic]`
   (powtórzenie elementu 505 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
508. [Słowo kluczowe [EzraMiddle_Panic] — opis] - 패닉\n- 공격 위력 감소 1 얻음\n- 방어 레벨 증가 3 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=EzraMiddle_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 1 Attack Power Down\n- Gain 3 Defense Level Up
   PL: - Panika\n- Zyskuje Spadek Mocy Ataku 1\n- Zyskuje Wzrost Poziomu Obrony 3
509. [Słowo kluczowe [DimensionalBagEzraA] — nazwa] 차원가방 - 알라스 공방
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraA].name
   kontekst: identyfikator tagu w tekstach: `[DimensionalBagEzraA]`
   limit: do 50 znaków
   EN: Dimensional Bag - Allas Workshop
   PL: Teczka Wymiarowa - Warsztat Allas
510. [Słowo kluczowe [DimensionalBagEzraA] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 알라스 공방 장갑\n- 다음 공방 무기: 네스터 공방 망치
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraA].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: Allas Workshop Gloves\n- Next Workshop weapon: Nester Workshop Hammer
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: rękawica Warsztatu Allas\n- Następna: młot Warsztatu Nester
511. [Słowo kluczowe [DimensionalBagEzraA] — tekst klimatyczny] “여기 제품들은 하나같이 가속력이 빵! 하고 터져 나와서 시원시원해!”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraA].flavor
   limit: do 140 znaków
   EN: "Everything from this Workshop kicks off the acceleration with a bang! It's super punchy and satisfying!"
   PL: “Wszystkie ich wyroby mają takie przyspieszenie, że aż łup! Czysta przyjemność!”
512. [Słowo kluczowe [DimensionalBagEzraB] — nazwa] 차원가방 - 네스터 공방
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraB].name
   kontekst: identyfikator tagu w tekstach: `[DimensionalBagEzraB]`
   limit: do 50 znaków
   EN: Dimensional Bag - Nester Workshop
   PL: Teczka Wymiarowa - Warsztat Nester
513. [Słowo kluczowe [DimensionalBagEzraB] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 네스터 공방 망치\n- 다음 공방 무기: 스크류 아틀리에제 드릴 망치
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraB].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: Nester Workshop Hammer\n- Next Workshop weapon: Screw Atelier Drill Hammer
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: młot Warsztatu Nester\n- Następna: młot wiertniczy Screw Atelier
514. [Słowo kluczowe [DimensionalBagEzraB] — tekst klimatyczny] “이게 참… 타격이 들어가는 절묘한 타이밍에 버튼을 눌러주면 진동과 함께 무기의 충격 면적이 극대화되는데, 적응만 잘하면 재밌어!”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraB].flavor
   limit: do 220 znaków
   EN: "Alright, so... Hit the button <i>right</i> as the strike lands, and bam! The vibration goes nuts and maximizes the area of the impact. It's a riot once you get the hang of it!"
   PL: “To jest… jak wciśniesz guzik w idealnym momencie uderzenia, broń zadrży i powierzchnia rażenia urośnie do maksimum. Jak się człowiek wprawi, to świetna zabawa!”
515. [Słowo kluczowe [DimensionalBagEzraC] — nazwa] 차원가방 - 스크류 아틀리에
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraC].name
   kontekst: identyfikator tagu w tekstach: `[DimensionalBagEzraC]`
   limit: do 50 znaków
   EN: Dimensional Bag - Screw Atelier
   PL: Teczka Wymiarowa - Screw Atelier
516. [Słowo kluczowe [DimensionalBagEzraC] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 스크류 아틀리에제 드릴 망치\n- 다음 공방 무기: 나미르 공방 건틀릿
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraC].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: Screw Atelier Drill Hammer\n- Next Workshop weapon: Namir Workshop Gauntlets
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: młot wiertniczy Screw Atelier\n- Następna: rękawica bojowa Warsztatu Namir
517. [Słowo kluczowe [DimensionalBagEzraC] — tekst klimatyczny] “여기 걸 다룰 땐 조심해야 해. 잘못했다간, 휘두른 사람이 감전될 수도 있어!”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraC].flavor
   limit: do 150 znaków
   EN: "Seriously, gotta be careful with this Workshop's babies. One bad slip and you'll end up zapping yourself instead!"
   PL: “Przy ich sprzęcie trzeba uważać. Jeden błąd i ten, kto macha, sam może oberwać prądem!”
518. [Słowo kluczowe [DimensionalBagEzraD] — nazwa] 차원가방 - 나미르 공방
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraD].name
   kontekst: identyfikator tagu w tekstach: `[DimensionalBagEzraD]`
   limit: do 50 znaków
   EN: Dimensional Bag - Namir Workshop
   PL: Teczka Wymiarowa - Warsztat Namir
519. [Słowo kluczowe [DimensionalBagEzraD] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 나미르 공방 건틀릿\n- 다음 공방 무기: 알라스 공방 장갑
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraD].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: Namir Workshop Gauntlets\n- Next Workshop weapon: Allas Workshop Gloves
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: rękawica bojowa Warsztatu Namir\n- Następna: rękawica Warsztatu Allas
520. [Słowo kluczowe [DimensionalBagEzraD] — tekst klimatyczny] “G사 특이점인 구가 들어간 제품인데, 잘 쓰려면 공중에서 스위치를 눌러 발동시킨 다음, 무게로 찍어 눌러야 해. 제대로 꽂히면 진짜 아파!”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraD].flavor
   limit: do 280 znaków
   EN: "Now this one's got G Corp.'s Singularity baked in—the Sphere! Here's how it works: You float up, pop the switch midair, and crush down with the weight of the gravity. Land a solid hit, and it's gonna be... brutal."
   PL: “Ma w środku kulę, czyli Osobliwość G Corp. Żeby dobrze jej użyć, wciskasz przełącznik w powietrzu, a potem wbijasz całym ciężarem. Jak trafi jak trzeba, to naprawdę boli!”
521. [Słowo kluczowe [DimensionalBagEzraE] — nazwa] 차원가방 - 유리아 공방
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraE].name
   kontekst: identyfikator tagu w tekstach: `[DimensionalBagEzraE]`
   limit: do 50 znaków
   EN: Dimensional Bag - YuRia Atelier
   PL: Teczka Wymiarowa - Warsztat YuRia
522. [Słowo kluczowe [DimensionalBagEzraE] — opis] - 현재 공방 무기: 유리아 공방 특제 수제작 골든 리트리버 전용 도끼
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraE].desc
   limit: do 120 znaków
   EN: - Current Workshop Weapon: YuRia Atelier Special Handmade Golden Retriever-Exclusive Axe
   PL: - Obecna broń: ręcznie robiona specjalność Warsztatu YuRia, topór wyłącznie dla golden retrievera
523. [Słowo kluczowe [DimensionalBagEzraE] — tekst klimatyczny] “유리아? 지금은 독립해서 공방을 운영하고 있어. 예전보다 더 잘나간다더라.”\n“인형에서 사람 몸으로 되돌렸던 그 사건이 진짜 대박이었는데.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DimensionalBagEzraE].flavor
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Oh, YuRia? Yeah, she's gone full solo now, and her Workshop—man, it's totally blowin' up."\n\n"Speaking of, I still remember her turning back from plush doll to human... Haha, that case sure was one hell of a bombshell."
   PL: “YuRia? Poszła na swoje i prowadzi własny warsztat. Podobno idzie jej lepiej niż kiedyś.”\n“A ta sprawa, jak z lalki przywrócono ludzkie ciało, to był dopiero hit.”
524. [Słowo kluczowe [MiddleFingerEzraSin] — nazwa] 신(心) - 에즈라
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFingerEzraSin].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFingerEzraSin]`
   limit: do 40 znaków
   EN: Shin (心) - Ezra
   PL: Shin - Ezra
525. [Słowo kluczowe [MiddleFingerEzraSin] — opis] - 기본 방어 레벨 +2\n- 기본 공격 위력 +1, 수비 위력 +2\n- 모제스의 깊은 숨 - 붉은색 1당 에즈라, 베스파가 사용하는 원호 방어로 에즈라가 받는 정신력 회복량 +4 (최대 12)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFingerEzraSin].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Defense Level +2\n- Base Attack Power +1, Defense Power +2\n For every 'Deep Breath - Red' Stack on Moses, Ezra and Vespa's Assist Defense heals 4 more SP for Ezra (max 12)
   PL: - Bazowy poziom obrony +2\n- Bazowa moc ataku +1, moc obrony +2\n- Za każdy punkt efektu Głęboki Oddech - Czerwień u Moses odzyskiwana przez Ezrę Poczytalność z Osłaniania używanego przez Ezrę i Vespę +4 (maks. 12)
526. [Słowo kluczowe [VengeanceBookSpider] — nazwa] 앙갚음 장부
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=VengeanceBookSpider].name
   kontekst: identyfikator tagu w tekstach: `[VengeanceBookSpider]`
   limit: do 40 znaków
   EN: The Book of Vengeance
   PL: Księga Zemsty
527. [Słowo kluczowe [VengeanceBookSpider] — opis] 중지 아비 - 마티아스나 중지 제자 - 키라가 이 효과를 보유한 대상에게 스킬 적중시 정신력 회복 7 (스킬당 1회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=VengeanceBookSpider].desc
   limit: do 200 znaków
   EN: When The Middle Nursefather - Matthias or The Middle Apprentice - Kira uses a Skill to hit a target who has this effect, they heal 7 SP (once per Skill)
   PL: Gdy Ojciec Środkowego Palca - Matthias lub Uczennica Środkowego Palca - Kira trafi umiejętnością cel z tym efektem, odzyskuje 7 pkt Poczytalności (1 raz na umiejętność)
528. [Słowo kluczowe [VengeanceBookSpider] — tekst klimatyczny] “네놈들… 즉결 처형이다.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=VengeanceBookSpider].flavor
   limit: do 120 znaków
   EN: "Bastards... Prepare to face complete and total extermination."
   PL: “Wy… dostaniecie egzekucję na miejscu.”
529. [Słowo kluczowe [ResentmentSpider] — nazwa] 중지 - 원한
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ResentmentSpider].name
   kontekst: identyfikator tagu w tekstach: `[ResentmentSpider]`
   limit: do 40 znaków
   EN: The Middle - Grudge
   PL: Środkowy Palec - Uraza
530. [Słowo kluczowe [ResentmentSpider] — opis] - 최댓값: 10\n- 특정 스킬 사용시 감소\n- 수치당 공격 레벨 +1, 방어 레벨 -2, 반격 스킬의 피해량 +5%\n- 최댓값일 시, 받는 피해량 +20%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ResentmentSpider].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Reduced when using certain Skills\n- For every Stack, Offense Level +1, Defense Level -2, and Counter Skills deal +5% damage\n- At max Stack, take +20% damage
   PL: - Maks. wartość: 10\n- Maleje przy użyciu określonych umiejętności\n- Za każdy punkt wartości poziom ataku +1, poziom obrony -2, obrażenia Kontry +5%\n- Przy maks. wartości otrzymywane obrażenia +20%
531. [Słowo kluczowe [ResentmentSpider] — tekst klimatyczny] 중지는 잊지 않아.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ResentmentSpider].flavor
   limit: do 120 znaków
   EN: The Middle never forgets.
   PL: Środkowy Palec nie zapomina.
532. [Słowo kluczowe [ResentmentSpiderDaughter] — nazwa] 중지 - 원한
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ResentmentSpiderDaughter].name
   kontekst: identyfikator tagu w tekstach: `[ResentmentSpiderDaughter]`
   (powtórzenie elementu 529 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
533. [Słowo kluczowe [ResentmentSpiderDaughter] — opis] - 최댓값: 10\n- 특정 스킬 사용시 감소\n- 수치당 공격 레벨 +1, 방어 레벨 -2, 반격 스킬의 피해량 +5%\n- 최댓값일 시, 받는 피해량 +20%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ResentmentSpiderDaughter].desc
   (powtórzenie elementu 530 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
534. [Słowo kluczowe [GotACompliment] — nazwa] 칭찬 받았다!
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=GotACompliment].name
   kontekst: identyfikator tagu w tekstach: `[GotACompliment]`
   limit: do 40 znaków
   EN: I Got Praised!
   PL: Pochwała!
535. [Słowo kluczowe [GotACompliment] — opis] - 최댓값: 10\n- 스킬 2회 피격 시 1 감소\n- 수치 2당 기본 위력 +1\n- 수치당 참격, 타격 스킬의 피해량 +8%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=GotACompliment].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Reduced by 1 when this unit is hit by 2 Skills\n- Base Power +1 for every 2 Stack\n- Slash and Blunt Skills deal +8% damage for every Stack
   PL: - Maks. wartość: 10\n- -1 po 2 przyjętych ciosach umiejętności\n- Za każde 2 punkty wartości moc bazowa +1\n- Za każdy punkt wartości obrażenia umiejętności Cięcia i Uderzenia +8%
536. [Słowo kluczowe [DaughterEducationSpider] — nazwa] 잘 봐둬라 딸!
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DaughterEducationSpider].name
   kontekst: identyfikator tagu w tekstach: `[DaughterEducationSpider]`
   limit: do 40 znaków
   EN: Check This Out, Kiddo!
   PL: Patrz uważnie, córcia!
537. [Słowo kluczowe [DaughterEducationSpider] — opis] - 최댓값: 10\n- 스킬 2회 피격 시 1 감소\n- 수치 2당 기본 위력 +1\n- 수치당 참격, 타격 스킬의 피해량 +5%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DaughterEducationSpider].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Reduced by 1 when this unit is hit by 2 Skills\n- Base Power +1 for every 2 Stack\n- Slash and Blunt Skills deal +5% damage for every Stack
   PL: - Maks. wartość: 10\n- -1 po 2 przyjętych ciosach umiejętności\n- Za każde 2 punkty wartości moc bazowa +1\n- Za każdy punkt wartości obrażenia umiejętności Cięcia i Uderzenia +5%
538. [Słowo kluczowe [ReinforcedTattooSpider] — nazwa] 중지 - 원한 문신 [<s>큰 형님</s>]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ReinforcedTattooSpider].name
   kontekst: identyfikator tagu w tekstach: `[ReinforcedTattooSpider]`
   limit: do 70 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: The Middle - Vengeance Tattoo [<s>Great Brother</s>]
   PL: Środkowy Palec - Tatuaż Zemsty [<s>Wielki Brat</s>]
539. [Słowo kluczowe [ReinforcedTattooSpider] — opis] - 최댓값: 2\n- 턴 종료시 소멸\n- 타격, 질투 속성의 피해량 +10%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ReinforcedTattooSpider].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Expires at Turn End\n- Deal +10% Blunt and Envy damage
   PL: - Maks. wartość: 2\n- Znika na koniec tury\n- Obrażenia od Uderzenia i Zazdrości +10%
540. [Słowo kluczowe [ReinforcedTattooSpider] — tekst klimatyczny] 누구보다 의리를 잘 지켜 큰 형님이 되었지만, 검 하나 때문에 의리를 저버린 놈.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ReinforcedTattooSpider].flavor
   limit: do 150 znaków
   EN: A Great Brother whose prestige was secured by his loyalty; a fool who has abandoned that very thing over a sword.
   PL: Trzymał się lojalności lepiej niż ktokolwiek i został Wielkim Bratem, a potem zdradził ją dla jednego miecza.
541. [Słowo kluczowe [ReinforcedTattooSpiderDaughter] — nazwa] 중지식 강화 문신
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ReinforcedTattooSpiderDaughter].name
   kontekst: identyfikator tagu w tekstach: `[ReinforcedTattooSpiderDaughter]`
   limit: do 60 znaków
   EN: The Middle Styled Augmentation Tattoos
   PL: Wzmacniające Tatuaże Środkowego Palca
542. [Słowo kluczowe [ReinforcedTattooSpiderDaughter] — opis] - 최댓값: 3\n- 턴 종료시 소멸\n- 타격, 질투 속성의 피해량 +10%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ReinforcedTattooSpiderDaughter].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Expires at Turn End\n- Deal +10% Blunt and Envy damage
   PL: - Maks. wartość: 3\n- Znika na koniec tury\n- Obrażenia od Uderzenia i Zazdrości +10%
543. [Słowo kluczowe [HeatingWireOnSpider] — nazwa] 열선 ON
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HeatingWireOnSpider].name
   kontekst: identyfikator tagu w tekstach: `[HeatingWireOnSpider]`
   limit: do 40 znaków
   EN: Thermal Blades ON
   PL: Rozgrzane Ostrza WŁ.
544. [Słowo kluczowe [HeatingWireOnSpider] — opis] 열선 스킬의 코인 적중시 출혈 위력 및 횟수 부여량 만큼 화상 위력 및 횟수 추가 부여
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HeatingWireOnSpider].desc
   limit: do 170 znaków
   EN: On Hit with Thermal Blade Skill Coins: additionally inflict Burn Potency and Count equal to Bleed Potency and Count inflicted
   PL: Przy trafieniu monetą umiejętności Rozgrzanych Ostrzy dodatkowo nakłada Oparzenie o mocy i liczniku równych nakładanemu Krwawieniu
545. [Słowo kluczowe [HeatingWireOnSpider] — tekst klimatyczny] 아빠 거만큼은 아니지만, 내 검으로도 녹이면서 벨 수 있어! 하지만 아빠 거처럼 계속 켜둘 순 없어…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HeatingWireOnSpider].flavor
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It's not as good as papa's, but I can also slice and sizzle at the same time!\nBut unlike papa's, I gotta let it cool from time to time...
   PL: Nie tak jak miecz taty, ale moim też da się ciąć i topić! Tylko nie może być ciągle włączony jak taty…
546. [Słowo kluczowe [HeatingWireOffSpider] — nazwa] 열선 OFF
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HeatingWireOffSpider].name
   kontekst: identyfikator tagu w tekstach: `[HeatingWireOffSpider]`
   limit: do 40 znaków
   EN: Thermal Blades OFF
   PL: Rozgrzane Ostrza WYŁ.
547. [Słowo kluczowe [HeatingWireOffSpider] — opis] 열선 스킬의 추가 효과가 발동되지 않음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HeatingWireOffSpider].desc
   limit: do 120 znaków
   EN: Additional effects of Thermal Blade Skills do not activate
   PL: Dodatkowe efekty umiejętności Rozgrzanych Ostrzy nie działają
548. [Słowo kluczowe [HeatingWireOffSpider] — tekst klimatyczny] 검의 열선이 꺼져있다
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HeatingWireOffSpider].flavor
   limit: do 120 znaków
   EN: The sword's thermal wires are deactivated.
   PL: Żarnik miecza jest wyłączony
549. [Słowo kluczowe [MiddleFatherGuts] — nazwa] 초근성
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherGuts].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFatherGuts]`
   limit: do 40 znaków
   EN: Ridiculous Grit
   PL: Niedorzeczny Hart Ducha
550. [Słowo kluczowe [MiddleFatherGuts] — opis] - 받는 피해를 1로 고정함 (키워드 피해 포함)\n- 합 승리시 (합 횟수 x 5)만큼 정신력 추가로 오름 (최대 15)\n- 턴 종료시 자신의 스킬 효과로 이번 턴 정신력이 감소했으면, 다음 턴에 피해량 증가 3 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherGuts].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Reduce all incoming damage to 1 (including Keyword damages)\n- On Clash Win, heal (Clash count x 5) more SP (max 15)\n- Turn End: If this unit lost SP this turn due to its Skill effects, gain 3 Damage Up next turn
   PL: - Otrzymywane obrażenia zawsze wynoszą 1 (też od słów kluczowych)\n- Po wygranym starciu Poczytalność rośnie dodatkowo o (liczba starć x 5) (maks. 15)\n- Jeśli efekty własnych umiejętności obniżyły w tej turze Poczytalność, na koniec tury zyskuje na następną turę Wzrost Obrażeń 3
551. [Słowo kluczowe [MiddleFatherGuts] — tekst klimatyczny] “신(心)이니 뭐니 다 필요 없어. 이 악물고 지금까지 새겨 온 모든 문신의 힘을 끌어 올리면, 신(心) 같은 기술 없이도 난 충분히 강하다.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherGuts].flavor
   limit: do 250 znaków
   EN: "I don't need some stupid crutch like that "Shin (心)" crap. I just gotta pull as much power as I can from these tattoos and grit my teeth, and I'll overpower your fancy little tricks no problem."
   PL: “Shin czy co innego, nic mi nie trzeba. Zacisnę zęby, wydobędę moc ze wszystkich wyrytych dotąd tatuaży, i będę dość silna bez takich sztuczek jak Shin.”
552. [Słowo kluczowe [MiddleFingerDaddy_LowMorale] — nazwa] 광분
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFingerDaddy_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFingerDaddy_LowMorale]`
   limit: do 40 znaków
   EN: Mad Rampage
   PL: Szaleńczy Amok
553. [Słowo kluczowe [MiddleFingerDaddy_LowMorale] — opis] - 사기 저하\n턴 시작 시 공격 위력 증가 2, 방어 레벨 감소 4를 얻고,\n이전 턴에 받은 체력 피해량 30당 피해량 증가 1을 얻음 (최대 5)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFingerDaddy_LowMorale].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: Gain 2 Attack Power Up and 4 Defense Level Down; gain 1 Damage Up for every 30 HP damage taken last turn (max 5)
   PL: - Niskie morale\nNa początku tury zyskuje Wzrost Mocy Ataku 2, Spadek Poziomu Obrony 4,\na za każde 30 pkt obrażeń HP z poprzedniej tury Wzrost Obrażeń 1 (maks. 5)
554. [Słowo kluczowe [MiddleFingerDaddy_Panic] — nazwa] 광분
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFingerDaddy_Panic].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFingerDaddy_Panic]`
   (powtórzenie elementu 552 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Słowo kluczowe [MiddleFingerDaddy_Panic] — opis] - 패닉\n턴 시작 시 공격 위력 증가 3, 방어 레벨 감소 5를 얻고,\n이전 턴에 받은 체력 피해량 25당 피해량 증가 1을 얻음 (최대 5)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFingerDaddy_Panic].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: Gain 3 Attack Power Up and 5 Defense Level Down; gain 1 Damage Up for every 25 HP damage taken last turn (max 5)
   PL: - Panika\nNa początku tury zyskuje Wzrost Mocy Ataku 3, Spadek Poziomu Obrony 5,\na za każde 25 pkt obrażeń HP z poprzedniej tury Wzrost Obrażeń 1 (maks. 5)
556. [Słowo kluczowe [MiddleFingerDaughter_LowMorale] — nazwa] 흥분
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFingerDaughter_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFingerDaughter_LowMorale]`
   limit: do 40 znaków
   EN: Fervor
   PL: Podniecenie
557. [Słowo kluczowe [MiddleFingerDaughter_LowMorale] — opis] - 사기 저하\n턴 시작 시 방어 레벨 감소 2을 얻고,\n이전 턴에 받은 체력 피해량 30당 피해량 증가 1을 얻음 (최대 5)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFingerDaughter_LowMorale].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: Gain 2 Defense Level Down; gain 1 Damage Up for every 30 HP damage taken last turn (max 5)
   PL: - Niskie morale\nNa początku tury zyskuje Spadek Poziomu Obrony 2,\na za każde 30 pkt obrażeń HP z poprzedniej tury Wzrost Obrażeń 1 (maks. 5)
558. [Słowo kluczowe [MiddleFingerDaughter_Panic] — nazwa] 흥분
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFingerDaughter_Panic].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFingerDaughter_Panic]`
   (powtórzenie elementu 556 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
559. [Słowo kluczowe [MiddleFingerDaughter_Panic] — opis] - 패닉\n턴 시작 시 공격 위력 증가 1,방어 레벨 감소 3를 얻고,\n이전 턴에 받은 체력 피해량 25당 피해량 증가 1을 얻음 (최대 5)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFingerDaughter_Panic].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: Gain 1 Attack Power Up and 3 Defense Level Down; gain 1 Damage Up for every 25 HP damage taken last turn (max 5)
   PL: - Panika\nNa początku tury zyskuje Wzrost Mocy Ataku 1, Spadek Poziomu Obrony 3,\na za każde 25 pkt obrażeń HP z poprzedniej tury Wzrost Obrażeń 1 (maks. 5)
560. [Słowo kluczowe [HumanBoneTheRings] — nazwa] 생체 재료(뼈)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HumanBoneTheRings].name
   kontekst: identyfikator tagu w tekstach: `[HumanBoneTheRings]`
   limit: do 40 znaków
   EN: Corpus Ingredient (Bones)
   PL: Materiał z Ciała (Kości)
561. [Słowo kluczowe [HumanBoneTheRings] — opis] - 최댓값: 206\n- 특수 충전 (위력 고정)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HumanBoneTheRings].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 206\n- Unique Charge (fixed Potency)
   PL: - Maks. wartość: 206\n- Specjalny Ładunek (stała moc)
562. [Słowo kluczowe [HumanBloodTheRings] — nazwa] 생체 재료(피)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HumanBloodTheRings].name
   kontekst: identyfikator tagu w tekstach: `[HumanBloodTheRings]`
   limit: do 40 znaków
   EN: Corpus Ingredient (Blood)
   PL: Materiał z Ciała (Krew)
563. [Słowo kluczowe [HumanBloodTheRings] — opis] - 최댓값: 5\n- 특수 충전 (위력 고정)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HumanBloodTheRings].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Unique Charge (fixed Potency)
   PL: - Maks. wartość: 5\n- Specjalny Ładunek (stała moc)
564. [Słowo kluczowe [LivingSpecimenTheRings] — nazwa] 신체관극
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LivingSpecimenTheRings].name
   kontekst: identyfikator tagu w tekstach: `[LivingSpecimenTheRings]`
   limit: do 40 znaków
   EN: Corpus Theater
   PL: Teatr Ciał
565. [Słowo kluczowe [LivingSpecimenTheRings] — opis] - 버프, 체력, 정신력이 갱신되지 않는 행동 불가능 상태가 되고, 이 캐릭터와 연결된 신체관극이 생성됨
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LivingSpecimenTheRings].desc
   limit: do 170 znaków
   EN: - Enter an 'immobilized' state where this unit's buffs, HP, and SP cannot be changed. Forms a Corpus Theater connected to this unit
   PL: - Stan unieruchomienia, w którym wzmocnienia, HP i Poczytalność się nie zmieniają; powstaje Teatr Ciał połączony z tą postacią
566. [Słowo kluczowe [MineTheRings] — nazwa] 작품명: 티비아
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MineTheRings].name
   kontekst: identyfikator tagu w tekstach: `[MineTheRings]`
   limit: do 40 znaków
   EN: Artwork: Tibia
   PL: Tytuł Dzieła: Tibia
567. [Słowo kluczowe [MineTheRings] — opis] - 턴 시작 시, 위력 증가 4, 참격 위력 증가 2 얻음\n- 공격 스킬로 출혈 부여 시, 출혈 위력 2 추가 부여
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MineTheRings].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 4 Power Up and 2 Slash Power Up\n- When inflicting Bleed with Attack Skills, inflict 2 more Bleed Potency
   PL: - Na początku tury zyskuje Wzrost Mocy 4, Wzrost Mocy Cięcia 2\n- Przy nakładaniu Krwawienia umiejętnością ataku dodatkowo nakłada Krwawienie 2
568. [Słowo kluczowe [ObservationTheRings] — nazwa] 조망
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObservationTheRings].name
   kontekst: identyfikator tagu w tekstach: `[ObservationTheRings]`
   limit: do 40 znaków
   EN: Viewing the Tableau
   PL: Oglądanie Obrazu
569. [Słowo kluczowe [ObservationTheRings] — opis] - 기본 공격 레벨 20 감소\n- 기본 방어 레벨 20 감소\n- 수감자 및 조력자의 퇴각 관련 기능이 작동하지 않음\n- 약지 제자가 전투 가능 상태면, 턴 시작 시 보호 7 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObservationTheRings].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -20\n- Base Defense Level -20\n- The Sinners & Assist Units' Retreat-related abilities do not activate\n- Turn Start: Gain 7 Protection if The Ring Apprentice has not retreated from this Encounter
   PL: - Bazowy poziom ataku -20\n- Bazowy poziom obrony -20\n- Funkcje wycofania Grzeszników i jednostek wsparcia nie działają\n- Jeśli Uczeń Serdecznego Palca może walczyć, na początku tury zyskuje Ochronę 7
570. [Słowo kluczowe [ObservationTheRings] — tekst klimatyczny] “갤러리에서 작품을 감상할 때는 느긋하고 여유롭게. 서두르지 않는 것이 중요하답니다.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObservationTheRings].flavor
   limit: do 180 znaków
   EN: "The appreciation of artwork in a gallery calls for unhurried contemplation. Please remember—impatience dulls the appreciation of art."
   PL: “Dzieła w galerii ogląda się powoli i na spokojnie. Ważne, by się nie spieszyć.”
571. [Słowo kluczowe [RedemptionTheRings] — nazwa] 재료가 떨어지는 상처
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RedemptionTheRings].name
   kontekst: identyfikator tagu w tekstach: `[RedemptionTheRings]`
   limit: do 40 znaków
   EN: Ingredient-shedding Wound
   PL: Rana Gubiąca Materiał
572. [Słowo kluczowe [RedemptionTheRings] — opis] 스킬 사용 시, 공격 레벨 감소 2 얻음 (턴당 최대 3회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RedemptionTheRings].desc
   limit: do 120 znaków
   EN: Gain 2 Offense Level Down when using a Skill (max 3 times per turn)
   PL: Przy użyciu umiejętności zyskuje Spadek Poziomu Ataku 2 (maks. 3 razy na turę)
573. [Słowo kluczowe [SpecimenTheRings] — nazwa] 전시회의 완성
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SpecimenTheRings].name
   kontekst: identyfikator tagu w tekstach: `[SpecimenTheRings]`
   limit: do 40 znaków
   EN: The Exhibition is Complete!
   PL: Wystawa Ukończona
574. [Słowo kluczowe [SpecimenTheRings] — opis] 모든 수감자 및 조력자가 신체관극이 되면 전투에서 패배함
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SpecimenTheRings].desc
   limit: do 120 znaków
   EN: Lose the Encounter when all Sinners and Assist Units fall under the effect of Corpus Theater
   PL: Jeśli wszyscy Grzesznicy i jednostki wsparcia staną się Teatrem Ciał, walka jest przegrana
575. [Słowo kluczowe [SpecimenTheRings] — tekst klimatyczny] 모든 살과 근육이 있어야 할 그곳 그 제자리에.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SpecimenTheRings].flavor
   limit: do 130 znaków
   EN: That precise, delicate spot where all elements of flesh and muscles are arranged to perfection.
   PL: Wszystkie mięśnie i ciało tam, gdzie ich miejsce.
576. [Słowo kluczowe [KAmpouleA1C94TH] — nazwa] 비상용 K사 앰플
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=KAmpouleA1C94TH].name
   kontekst: identyfikator tagu w tekstach: `[KAmpouleA1C94TH]`
   limit: do 40 znaków
   EN: K Corp. Emergency Ampule
   PL: Awaryjna Ampułka K Corp.
577. [Słowo kluczowe [KAmpouleA1C94TH] — opis] 자신을 제외한 아군이 생존했을 때, 자신의 체력이 0이 되는 피해를 받으면, 아래 효과 발동\n- 흐트러짐 상태면, 흐트러짐 상태 해제\n- 체력 전부 회복\n- 아군이 보유한 모든 비상용 K사 앰플 수치 1 감소\n- 이 효과는 인격/EGO 패시브로 체력이 1 미만으로 감소하지 않는 효과보다 우선적으로 발동함
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=KAmpouleA1C94TH].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If at least one ally other than this unit is alive, activate the following effects upon taking damage that would reduce this unit's HP to 0:\n- If Staggered, recover from Stagger\n- Fully heal HP\n- All allies lose 1 K Corp. Emergency Ampule\n- This effect activates before the "X does not reduce HP below 1" effects from Identities & E.G.O Passives
   PL: Gdy żyje inny sojusznik, a HP ma spaść do 0, aktywuje się:\n- wyjście z przełamania, jeśli w nim jest\n- odzyskanie całego HP\n- wartość każdej Awaryjnej Ampułki K Corp. u sojuszników -1\n- Ten efekt ma pierwszeństwo przed pasywkami Tożsamości/E.G.O, które nie pozwalają HP spaść poniżej 1
578. [Słowo kluczowe [LanternHohenheimBigBird] — nazwa] 램프
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LanternHohenheimBigBird].name
   kontekst: identyfikator tagu w tekstach: `[LanternHohenheimBigBird]`
   limit: do 40 znaków
   EN: Lamp
   PL: Lampa
579. [Słowo kluczowe [LanternHohenheimBigBird] — opis] - 최댓값: 20\n- 다음 턴에 수치 2당 속박 1 얻음 (최대 10)\n- 턴 종료 시 다음 턴에 (수치 / 자신의 슬롯 수)만큼 자신의 각 슬롯의 도발치 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LanternHohenheimBigBird].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Gain 1 Bind for every 2 Stack next turn (max 10)\n- Turn End: Gain +(Stack / # of this unit's Slot) Aggro to each of this unit's Skill Slot next turn
   PL: - Maks. wartość: 20\n- W następnej turze za każde 2 punkty wartości zyskuje Spętanie 1 (maks. 10)\n- Na koniec tury zwiększa w następnej turze Prowokację każdego własnego slotu o (wartość / liczba własnych slotów)
580. [Słowo kluczowe [DelusionHohenheimBigBird] — nazwa] 현혹
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DelusionHohenheimBigBird].name
   kontekst: identyfikator tagu w tekstach: `[DelusionHohenheimBigBird]`
   limit: do 40 znaków
   EN: Dazzle
   PL: Oczarowanie
581. [Słowo kluczowe [DelusionHohenheimBigBird] — opis] - 턴 시작 시 흐트러짐 상태가 아니면, 마지막 스킬 슬롯에 장착한 공격 스킬은 대상 변경 불가 스킬이 되고, 호엔하임을 우선 공격함\n- 효과가 발동된 턴 종료 시 효과 소멸
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DelusionHohenheimBigBird].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: If this unit is not Staggered, the Attack Skill equipped in this unit's last Skill Slot prioritizes Hohenheim and cannot be redirected\n- This effect expires at the end of the turn it is activated
   PL: - Jeśli na początku tury nie jest w przełamaniu, umiejętność ataku w ostatnim slocie nie może zmienić celu i atakuje najpierw Hohenheima\n- Efekt znika na koniec tury, w której się aktywował
582. [Słowo kluczowe [LvUpHohenheimBigBird] — nazwa] E.G.O 감응도 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvUpHohenheimBigBird].name
   kontekst: identyfikator tagu w tekstach: `[LvUpHohenheimBigBird]`
   limit: do 40 znaków
   EN: E.G.O Attunement Boost
   PL: Wzrost dostrojenia E.G.O
583. [Słowo kluczowe [LvUpHohenheimBigBird] — opis] - 기본 공격 레벨 15 증가\n- 기본 방어 레벨 15 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvUpHohenheimBigBird].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +15\n- Base Defense Level +15
   PL: - Bazowy poziom ataku +15\n- Bazowy poziom obrony +15
584. [Słowo kluczowe [LvUpHohenheimBigBird_Over] — nazwa] E.G.O 감응도 과잉
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvUpHohenheimBigBird_Over].name
   kontekst: identyfikator tagu w tekstach: `[LvUpHohenheimBigBird_Over]`
   limit: do 40 znaków
   EN: E.G.O Attunement Overload
   PL: Przesyt Dostrojenia E.G.O
585. [Słowo kluczowe [LvUpHohenheimBigBird_Over] — opis] - 기본 공격 레벨 15 증가\n- 기본 방어 레벨 15 증가\n- 턴 종료 시 램프를 20이 되도록 얻고, 얻은 수치 1당 체력 2, 정신력 1 소모 (이 효과로 체력이 1 미만이 되지 않음)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvUpHohenheimBigBird_Over].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +15\n- Base Defense Level +15\n- Turn End: Increase Lamp Stack to 20; lose 2 HP and 1 SP for every Stack gained (this effect does not reduce this unit's HP below 1)
   PL: - Bazowy poziom ataku +15\n- Bazowy poziom obrony +15\n- Na koniec tury zyskuje Lampę do 20 i za każdy zdobyty punkt traci 2 pkt HP i 1 pkt Poczytalności (ten efekt nie obniża HP poniżej 1)
586. [Słowo kluczowe [LvUpHohenheimBigBird_Over] — tekst klimatyczny] 추출된 E.G.O의 힘을 무리하게 끌어내고 있다.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvUpHohenheimBigBird_Over].flavor
   limit: do 120 znaków
   EN: Overdrawing the power of the Extracted E.G.O.
   PL: Moc wydobytego E.G.O jest wyciągana na siłę.
587. [Słowo kluczowe [HohenheimBigBird_LowMorale] — nazwa] 쏟아지는 잠
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HohenheimBigBird_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[HohenheimBigBird_LowMorale]`
   limit: do 40 znaków
   EN: Wave of Somnolence
   PL: Napływająca Senność
588. [Słowo kluczowe [HohenheimBigBird_LowMorale] — opis] - 사기 저하\n- 스킬로 얻는 램프 획득량 1 감소
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HohenheimBigBird_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 fewer Lamp from Skills
   PL: - Niskie morale\n- Lampa zyskiwana z umiejętności -1
589. [Słowo kluczowe [HohenheimBigBird_Panic] — nazwa] 쏟아지는 잠
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HohenheimBigBird_Panic].name
   kontekst: identyfikator tagu w tekstach: `[HohenheimBigBird_Panic]`
   (powtórzenie elementu 587 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [Słowo kluczowe [HohenheimBigBird_Panic] — opis] - 패닉\n- 한 턴 동안 행동하지 않음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HohenheimBigBird_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Does not act for this turn
   PL: - Panika\n- Nie działa przez 1 turę
591. [Słowo kluczowe [LvUpFireFly] — nazwa] E.G.O 감응도 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvUpFireFly].name
   kontekst: identyfikator tagu w tekstach: `[LvUpFireFly]`
   (powtórzenie elementu 582 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
592. [Słowo kluczowe [LvUpFireFly] — opis] - 기본 공격 레벨 10 증가\n- 기본 방어 레벨 10 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvUpFireFly].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +10\n- Base Defense Level +10
   PL: - Bazowy poziom ataku +10\n- Bazowy poziom obrony +10
593. [Słowo kluczowe [LvUpFireFly_Over] — nazwa] E.G.O 감응도 과잉
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvUpFireFly_Over].name
   kontekst: identyfikator tagu w tekstach: `[LvUpFireFly_Over]`
   (powtórzenie elementu 584 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
594. [Słowo kluczowe [LvUpFireFly_Over] — opis] - 기본 공격 레벨 10 증가\n- 기본 방어 레벨 10 증가\n- 턴 종료 시, 화상 4 얻음. 정신력 5 소모
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvUpFireFly_Over].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +10\n- Base Defense Level +10\n- Turn End: Gain 4 Burn and lose 5 SP
   PL: - Bazowy poziom ataku +10\n- Bazowy poziom obrony +10\n- Na koniec tury zyskuje Oparzenie 4. Traci 5 pkt Poczytalności
595. [Słowo kluczowe [LvUpFireFly_Over] — tekst klimatyczny] 추출된 E.G.O의 힘을 무리하게 끌어내고 있다.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvUpFireFly_Over].flavor
   (powtórzenie elementu 586 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
596. [Słowo kluczowe [LCEFireFly_LowMorale] — nazwa] 열화침식
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LCEFireFly_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[LCEFireFly_LowMorale]`
   limit: do 40 znaków
   EN: Degraded Corrosion
   PL: Degradująca Korozja
597. [Słowo kluczowe [LCEFireFly_LowMorale] — opis] - 사기 저하\n- 턴 시작 시 취약 1 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LCEFireFly_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Podatność 1
598. [Słowo kluczowe [LCEFireFly_Panic] — nazwa] 열화침식
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LCEFireFly_Panic].name
   kontekst: identyfikator tagu w tekstach: `[LCEFireFly_Panic]`
   (powtórzenie elementu 596 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [Słowo kluczowe [LCEFireFly_Panic] — opis] - 패닉\n- 턴 시작 시 취약 1, 화상 5 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LCEFireFly_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 1 Fragile and 5 Burn
   PL: - Panika\n- Na początku tury zyskuje Podatność 1, Oparzenie 5
600. [Słowo kluczowe [Cubism_LowMorale] — nazwa] 한물간 예술
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Cubism_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Cubism_LowMorale]`
   limit: do 40 znaków
   EN: Outmoded Art
   PL: Przebrzmiała Sztuka
601. [Słowo kluczowe [Cubism_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 공격 레벨 증가 1 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Cubism_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Offense Level Up
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Poziomu Ataku 1
602. [Słowo kluczowe [Cubism_Panic] — nazwa] 한물간 예술
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Cubism_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Cubism_Panic]`
   (powtórzenie elementu 600 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
603. [Słowo kluczowe [Cubism_Panic] — opis] - 패닉\n- 턴 시작 시, 공격 레벨 증가 2 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Cubism_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Offense Level Up
   PL: - Panika\n- Na początku tury zyskuje Wzrost Poziomu Ataku 2
604. [Słowo kluczowe [FutureEyeOn] — nazwa] 예지안
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=FutureEyeOn].name
   kontekst: identyfikator tagu w tekstach: `[FutureEyeOn]`
   limit: do 40 znaków
   EN: Eye of Precognition
   PL: Oko Przewidywania
605. [Słowo kluczowe [FutureEyeOn] — opis] - 최댓값: 30\n- 합 위력 +2\n- 턴 시작 시 10 증가\n- 턴 시작 시 (수치/4)만큼 정신력 회복
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=FutureEyeOn].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Clash Power +2\n- Turn Start: Gain 10 Stack\n- Turn Start: Heal (Stack / 4) SP
   PL: - Maks. wartość: 30\n- Siła starcia +2\n- Na początku tury +10\n- Na początku tury odzyskuje Poczytalność równą (wartość / 4)
606. [Słowo kluczowe [FutureEyeOn] — tekst klimatyczny] ‘마법처럼 미래를 보여 주는 건 아니다. 이 눈은 시야에 들어온 모든 것을 분석해 앞으로 다가올 찰나의 순간을 예측해 주는 계산기에 가깝다.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=FutureEyeOn].flavor
   limit: do 290 znaków
   EN: "The eye does not possess some supernatural power that shows its user the destined future. It is more akin to a computing device that analyzes everything it sees and provides the most likely scenario in the upcoming instant."
   PL: ‘To nie magia ukazująca przyszłość. To oko bliższe jest kalkulatorowi, który analizuje wszystko w polu widzenia i przewiduje nadchodzące ułamki sekundy.’
607. [Słowo kluczowe [FutureEyeOff] — nazwa] 예지안 과열
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=FutureEyeOff].name
   kontekst: identyfikator tagu w tekstach: `[FutureEyeOff]`
   limit: do 50 znaków
   EN: Eye of Precognition - Overheat
   PL: Przegrzane Oko Przewidywania
608. [Słowo kluczowe [FutureEyeOff] — opis] - 최댓값: 30\n- 공격 스킬로 가하는 피해량 -20%\n- 가속탄을 소모하는 스킬의 모든 코인이 파괴 불가 코인으로 변경됨\n- 턴 시작 시 10 증가\n- 수치가 30이면, ‘예지안’으로 변환
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=FutureEyeOff].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Attack Skills deal -20% damage\n- Convert all Coins on Skills that spend Acceleration Round to Unbreakable Coins\n- Turn Start: Gain 10 Stack\n- At 30 Stack, convert into "Eye of Precognition"
   PL: - Maks. wartość: 30\n- Obrażenia zadawane umiejętnościami ataku -20%\n- Wszystkie monety umiejętności zużywających Nabój Przyspieszający stają się Niezniszczalnymi Monetami\n- Na początku tury +10\n- Przy wartości 30 zmienia się w ‘Oko Przewidywania’
609. [Słowo kluczowe [LookingFuture] — nazwa] 가속하는 미래
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LookingFuture].name
   kontekst: identyfikator tagu w tekstach: `[LookingFuture]`
   limit: do 40 znaków
   EN: Accelerating Future
   PL: Przyspieszająca Przyszłość
610. [Słowo kluczowe [LookingFuture] — opis] - 최댓값: 10\n- 수치 1당, 합 위력 +1\n- 수치 5당, 코인 위력 +1\n- 스킬 종료 시 소멸
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LookingFuture].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Clash Power +1 for every Stack\n- Coin Power +1 for every 5 Stack\n- Expires at Skill End
   PL: - Maks. wartość: 10\n- Za każdy punkt wartości siła starcia +1\n- Za każde 5 punktów wartości moc monety +1\n- Znika po użyciu umiejętności
611. [Słowo kluczowe [LookingFuture] — tekst klimatyczny] 합을 더 오래, 더 많이 맞댈수록 팔레르모는 가속한다.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LookingFuture].flavor
   limit: do 120 znaków
   EN: The Palermitan Style is known to accelerate the longer a duel lasts.
   PL: Im dłużej i częściej krzyżują się starcia, tym bardziej Palermo przyspiesza.
612. [Słowo kluczowe [ObsessionAndGreed] — nazwa] 신(心) - 발렌치나
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObsessionAndGreed].name
   kontekst: identyfikator tagu w tekstach: `[ObsessionAndGreed]`
   limit: do 40 znaków
   EN: Shin (心) - Valencina
   PL: Shin - Valencina
613. [Słowo kluczowe [ObsessionAndGreed] — opis] - 이전 턴에 합 패배한 횟수만큼 방어 레벨 +3 (최대 6)\n자신의 호흡 위력 1당, 가하는 피해량 +3% (최대 15%)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObsessionAndGreed].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Defense Level +3 for every instance of Clash Lose in the last turn (max 6)\n- Deal +3% damage for every Poise Potency on self (max 15%)
   PL: - Poziom obrony +3 za każde starcie przegrane w poprzedniej turze (maks. 6)\nZa każdy punkt mocy własnego Oddechu zadawane obrażenia +3% (maks. 15%)
614. [Słowo kluczowe [AccelBullet] — nazwa] 가속탄
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=AccelBullet].name
   kontekst: identyfikator tagu w tekstach: `[AccelBullet]`
   limit: do 40 znaków
   EN: Acceleration Round
   PL: Nabój Przyspieszający
615. [Słowo kluczowe [AccelBullet] — opis] - 최댓값: 10\n- 특수 탄환\n- 특정 스킬 사용 시 소모
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=AccelBullet].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Capacity: 10\n- Unique Ammo\n- Spent by certain Skills
   PL: - Maks. wartość: 10\n- Specjalna Amunicja\n- Zużywa się przy użyciu określonych umiejętności
616. [Słowo kluczowe [TeachersPrey] — nazwa] 사냥 표적
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=TeachersPrey].name
   kontekst: identyfikator tagu w tekstach: `[TeachersPrey]`
   limit: do 40 znaków
   EN: Game Target
   PL: Cel Polowania
617. [Słowo kluczowe [TeachersPrey] — opis] 속도가 1로 고정되며, ‘엄지 아비 - 발렌치나’ 모든 공격 스킬의 타겟으로 지정됨
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=TeachersPrey].desc
   limit: do 140 znaków
   EN: Fix this unit's Speed to 1; all Attack Skills of "The Thumb Nursefather - Valencina" targets this unit
   PL: Szybkość zostaje ustalona na 1, a wszystkie umiejętności ataku ‘Ojca Kciuka - Valenciny’ biorą ją na cel
618. [Słowo kluczowe [TeachersPrey] — tekst klimatyczny] 보냐텔리 가의 표적이 되었다면 사냥은 피할 수 없다.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=TeachersPrey].flavor
   limit: do 120 znaków
   EN: Prey marked by Famiglia Bognatelli will be hunted down without fail.
   PL: Kto stanie się celem rodu Bognatelli, nie uniknie polowania.
619. [Słowo kluczowe [AaCfPcBiv2] — nazwa] 고열기전
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=AaCfPcBiv2].name
   kontekst: identyfikator tagu w tekstach: `[AaCfPcBiv2]`
   limit: do 40 znaków
   EN: Superthermogenesis
   PL: Mechanizm Gorączki
620. [Słowo kluczowe [AaCfPcBiv2] — opis] 턴 종료 시 수치에 비례하여 최대 체력의 (수치*0.5)%만큼 고정 피해를 받고 효과 소멸
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=AaCfPcBiv2].desc
   limit: do 120 znaków
   EN: Turn End: Take fixed damage equal to (Stack x 0.5)% of Max HP, then the effect expires
   PL: Na koniec tury otrzymuje stałe obrażenia równe (wartość*0,5)% maks. HP, a efekt znika
621. [Słowo kluczowe [VergiliusSin] — nazwa] 신(心) - 붉은시선
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=VergiliusSin].name
   kontekst: identyfikator tagu w tekstach: `[VergiliusSin]`
   limit: do 40 znaków
   EN: Shin (心) - The Red Gaze
   PL: Shin - Szkarłatne Spojrzenie
622. [Słowo kluczowe [VergiliusSin] — opis] 분노 속성의 가하는 피해량 +50%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=VergiliusSin].desc
   limit: do 120 znaków
   EN: Deal +50% Wrath damage
   PL: Zadawane obrażenia od Gniewu +50%
623. [Słowo kluczowe [VergiliusSin] — podsumowanie] 피해량 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=VergiliusSin].summary
   limit: do 120 znaków
   EN: Deal more damage
   PL: Wzrost Obrażeń
624. [Słowo kluczowe [BloodBranch] — nazwa] 망혈[盲血]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BloodBranch].name
   kontekst: identyfikator tagu w tekstach: `[BloodBranch]`
   limit: do 40 znaków
   EN: Blinding Blood [盲血]
   PL: Oślepiająca Krew
625. [Słowo kluczowe [BloodBranch] — opis] 수치 1당, 다음 턴에 속박 1 얻음\n턴 종료 시 자신의 (출혈 위력 x 수치) 만큼 체력 피해를 입음\n전투 시작 시 수치 1당, 출혈 3 얻고 소멸
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BloodBranch].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain 1 Bind next turn for every Stack\nTurn End: Take (Bleed Potency x Stack) HP damage\nCombat Start: Gain 3 Bleed for every Stack, then expire
   PL: Za 1 pkt wartości w następnej turze zyskuje Spętanie 1\nNa koniec tury traci HP równe (moc Krwawienia x wartość)\nNa początku walki za 1 pkt wartości zyskuje Krwawienie 3 i efekt znika
626. [Słowo kluczowe [BloodBranch] — tekst klimatyczny] “피를 시선에 담아낼 수만 있다면, 모으고 응축해서 꿰뚫을 수 있어. 물론 눈을 멀게도 할 수 있을 거야.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BloodBranch].flavor
   limit: do 190 znaków
   EN: "If blood can be contained within a gaze, it can also be accumulated and condensed for piercing. It can also, of course, be used to blind. Okay?"
   PL: “Wystarczy przelać krew w spojrzenie, a można ją zebrać, zagęścić i przebić. Oczywiście da się nią także oślepić.”
627. [Słowo kluczowe [Gebura_Reinforcement] — nazwa] 게부라의 칼날
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Gebura_Reinforcement].name
   kontekst: identyfikator tagu w tekstach: `[Gebura_Reinforcement]`
   limit: do 40 znaków
   EN: Gebura's Blade
   PL: Ostrze Gebury
628. [Słowo kluczowe [Gebura_Reinforcement] — opis] - 모든 스킬 코인이 파괴 불가 코인으로 변경됨\n- 피해량 +100%\n- 더하기 코인 스킬인 경우, 코인 위력 +1, 빼기 코인 스킬인 경우, 최종 위력 +1\n- 이번 턴에 모든 피해로 흐트러짐 상태가 되지 않음\n- 자신의 체력이 10 이하면, 10으로 회복함\n- 이번 턴 동안 피해로 인해 체력이 10 미만으로 감소하지 않음\n- 이번 턴동안 기본 공격 스킬과 반격 스킬의 코인 적중시 피해량의 10%만큼 체력 회복 (스킬당 최대 회복량 : 100) \n- 턴 종료시 소멸
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Gebura_Reinforcement].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Convert all Skill Coins into Unbreakable Coins\n- Deal +100% damage\n- Plus Coin Skills gain Coin Power +1; Minus Coin Skills gain Final Power +1\n- For this turn, this unit cannot be Staggered from all sources of damage\n- At less than 10 HP, heal to 10 HP\n- For this turn, this unit's HP does not drop below 10\n- For this turn, every Coin Hit from Base Attack Skills and Counter Skills heals 10% of the damage dealt (max healing from each Skill: 100)\n- Expires at Turn End
   PL: - Wszystkie monety umiejętności stają się Niezniszczalnymi Monetami\n- Obrażenia +100%\n- Przy umiejętności z monetami dodatnimi moc monety +1, przy umiejętności z monetami ujemnymi moc końcowa +1\n- W tej turze żadne obrażenia nie wywołują przełamania\n- Jeśli własne HP wynosi 10 lub mniej, odzyskuje do 10\n- W tej turze obrażenia nie obniżają HP poniżej 10\n- W tej turze przy trafieniu monetą podstawowej umiejętności ataku i Kontry odzyskuje HP równe 10% obrażeń (maks. 100 na umiejętność) \n- Znika na koniec tury
629. [Słowo kluczowe [Gebura_Reinforcement] — podsumowanie] 게부라의 칼날 효과 적용
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Gebura_Reinforcement].summary
   limit: do 120 znaków
   EN: Gebura's Blade activated
   PL: Działa efekt Ostrze Gebury
630. [Słowo kluczowe [ThreeMirrorpartYiSang] — nazwa] 깨어진 세계
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ThreeMirrorpartYiSang].name
   kontekst: identyfikator tagu w tekstach: `[ThreeMirrorpartYiSang]`
   limit: do 40 znaków
   EN: Shattered World
   PL: Rozbity Świat
631. [Słowo kluczowe [ThreeMirrorpartYiSang] — opis] - 최댓값: 1\n- 턴 종료시 소멸\n- 화상으로 받는 피해 1.2배 (소수점 버림, 특수 화상 제외)\n- 이상의 분노 속성과 우울 속성 기본 공격 스킬로 받는 피해량 +10%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ThreeMirrorpartYiSang].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Expires at Turn End\n- Take x1.2 damage from Burn (rounded down; except Unique Burn)\n- Take +10% damage from Yi Sang's Wrath and Gloom Base Attack Skills
   PL: - Maks. wartość: 1\n- Znika na koniec tury\n- Obrażenia od Oparzenia x1,2 (z zaokrągleniem w dół, bez specjalnego)\n- Obrażenia otrzymywane od podstawowych umiejętności ataku Yi Sanga typu Gniew i Przygnębienie +10%
632. [Słowo kluczowe [RyoshuEGOPF] — nazwa] 나생[羅生]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuEGOPF].name
   kontekst: identyfikator tagu w tekstach: `[RyoshuEGOPF]`
   limit: do 40 znaków
   EN: Entangled Life [羅生]
   PL: Splątane Żywoty
633. [Słowo kluczowe [RyoshuEGOPF] — opis] 최댓값 : 999\n- 료슈가 가한 스킬 피해 1당 수치 1 증가\n- 수치 33당 기본 스킬 피해량 1% 증가 (최대 10%)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuEGOPF].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 999\n- Gain 1 Stack for every HP damage dealt by Ryōshū's Skills\n- Deal +1% damage with Base Skills for every 33 Stack (max 10%)
   PL: Maks. wartość: 999\n- +1 za każdy punkt obrażeń zadanych umiejętnością Ryōshū\n- Za każde 33 punkty wartości obrażenia podstawowych umiejętności +1% (maks. 10%)
634. [Słowo kluczowe [RyoshuEGOPF] — tekst klimatyczny] ‘꼬일 대로 꼬이고 꼬여, 엮여 만들어진 번데기. 실.삶.세상.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuEGOPF].flavor
   limit: do 120 znaków
   EN: 'Twisted and entangled beyond measure, bound and woven into a cocoon. Thread. Life. World.'
   PL: ‘Kokon spleciony, poskręcany do granic możliwości. Nić. Życie. Świat.’
635. [Słowo kluczowe [OffenseBug] — nazwa] 공격 해충[바퀴]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=OffenseBug].name
   kontekst: identyfikator tagu w tekstach: `[OffenseBug]`
   limit: do 40 znaków
   EN: Hurting Pest [Roaches]
   PL: Szkodnik Atakujący [Karaluchy]
636. [Słowo kluczowe [OffenseBug] — opis] - 최댓값: 50\n- 최대 체력이 수치당 1%씩 감소\n- 전투 시작 시 (수치x12)만큼 고정 피해를 입음\n- 수치가 감소 될 시, 감소된 수치만큼 무작위 E.G.O 자원을 얻음 (최대 15)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=OffenseBug].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 50\n- Lose 1% max HP per Stack\n- Combat Start: Take (Stack x 12) fixed damage\n- Whenever this unit loses Stack of this effect, gain E.G.O resources of random Affinities equal to Stack lost (max 15)
   PL: - Maks. wartość: 50\n- Maks. HP -1% za każdy punkt wartości\n- Na początku walki otrzymuje stałe obrażenia (wartość x 12)\n- Gdy wartość maleje, zyskuje losowe zasoby E.G.O w liczbie równej ubytkowi (maks. 15)
637. [Słowo kluczowe [OffenseBug] — tekst klimatyczny] ‘해충이라 불리는 것 중에서 이것이 제일이다.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=OffenseBug].flavor
   limit: do 120 znaków
   EN: "This creature is unmatched among those scorned as pests."
   PL: ‘Spośród tego, co zwie się szkodnikami, ten jest najlepszy.’
638. [Słowo kluczowe [DefenseBug] — nazwa] 방어 해충[바퀴]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DefenseBug].name
   kontekst: identyfikator tagu w tekstach: `[DefenseBug]`
   limit: do 40 znaków
   EN: Protecting Pest [Roaches]
   PL: Szkodnik Broniący [Karaluchy]
639. [Słowo kluczowe [DefenseBug] — opis] - 최댓값: 50\n- 자신에게 (화상, 출혈, 진동, 파열, 침잠)의 위력 또는 횟수가 부여될 시, 부여될 효과의 수치만큼 감소하고, 해당 효과를 부여받지 않음\n- 턴 종료시 소멸
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DefenseBug].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 50\n- Whenever this unit is inflicted with (Burn, Bleed, Tremor, Rupture, Sinking) Potency or Count, instead of gaining those effects, lose the same amount of Stack of this effect instead\n- Expires at Turn End
   PL: - Maks. wartość: 50\n- Gdy ma otrzymać moc lub licznik (Oparzenia, Krwawienia, Drżenia, Rozerwania, Zatonięcia), maleje o tę wartość i nie otrzymuje efektu\n- Znika na koniec tury
640. [Słowo kluczowe [DefenseBug] — tekst klimatyczny] ‘하나하나가 해롭고 징그럽고 질기다’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=DefenseBug].flavor
   limit: do 120 znaków
   EN: "They are baleful and stubborn, not to mention tenacious."
   PL: ‘Każdy z osobna szkodliwy, obrzydliwy i wytrzymały’
641. [Słowo kluczowe [LvDownLittleFingerBossTwo] — nazwa] 천살성상[天殺星傷]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvDownLittleFingerBossTwo].name
   kontekst: identyfikator tagu w tekstach: `[LvDownLittleFingerBossTwo]`
   limit: do 50 znaków
   EN: Tiansha Star's Bladewound [天殺星傷]
   PL: Rana Gwiazdy Niebobójczej
642. [Słowo kluczowe [LvDownLittleFingerBossTwo] — opis] - 기본 공격 레벨 15 감소\n- 기본 방어 레벨 15 감소
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvDownLittleFingerBossTwo].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -15\n- Base Defense Level -15
   PL: - Bazowy poziom ataku -15\n- Bazowy poziom obrony -15
643. [Słowo kluczowe [LvDownLittleFingerBossTwo] — podsumowanie] 기본 공격, 방어 레벨 감소
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvDownLittleFingerBossTwo].summary
   limit: do 120 znaków
   EN: - Lose Base Offense and Base Defense Level
   PL: Spadek bazowego poziomu ataku i obrony
644. [Słowo kluczowe [LvDownLittleFingerBossTwo] — tekst klimatyczny] 천살성도 - 아라야시키로 벤 것에는 타오르는 듯한 검흔이 남는다. 이 검흔은 어떤 방법으로도 사라지지 않는다.\n휘두른 자의 존재를 대가로 상대의 존재도 베어낸 것이기에.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LvDownLittleFingerBossTwo].flavor
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A cut from the Tiansha Star's Blade - Arayashiki leaves a blade wound that seems to burn with implacable fire.\nThis burning mark can never fade, for the wielder has slashed through the existence of their opponent at the cost of their own.
   PL: To, co przetnie Miecz Gwiazdy Rzezi Niebios - Arayashiki, nosi płonący Ślad Ostrza. Żaden sposób go nie usunie.\nBo ten, kto nim włada, w zamian za własne istnienie przeciął też istnienie przeciwnika.
645. [Słowo kluczowe [SojiAbiAgePast] — nazwa] 역행 - 미움
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiAgePast].name
   kontekst: identyfikator tagu w tekstach: `[SojiAbiAgePast]`
   limit: do 40 znaków
   EN: Backward Flow - Bitterness
   PL: Pod Prąd - Nienawiść
646. [Słowo kluczowe [SojiAbiAgePast] — opis] - 최댓값 : 20\n- 수치당 가하는 피해량, 받는 피해량 +2%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiAgePast].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Deal and take +2% damage for every Stack
   PL: - Maks. wartość: 20\n- Za każdy punkt wartości zadawane i otrzymywane obrażenia +2%
647. [Słowo kluczowe [SojiAbiAgePast] — podsumowanie] 가하는 피해량, 받는 피해량 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiAgePast].summary
   limit: do 120 znaków
   EN: Deal and take more damage
   PL: Zadawane i otrzymywane obrażenia rosną
648. [Słowo kluczowe [SojiAbiAgePast] — tekst klimatyczny] ‘나를 잊어 버리고 간 기억이 매듭처럼 끊어지지가 않아.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiAgePast].flavor
   limit: do 160 znaków
   EN: 'The memory of being forgotten and abandoned by you refuses to let go... like a stubborn knot of thread that clings.'
   PL: ‘Wspomnienie tego, jak mnie zapomnieli i odeszli, nie chce pęknąć, niczym węzeł.’
649. [Słowo kluczowe [SojiAbiAgeFuture] — nazwa] 순행 - 연민
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiAgeFuture].name
   kontekst: identyfikator tagu w tekstach: `[SojiAbiAgeFuture]`
   limit: do 40 znaków
   EN: Forward Flow - Compassion
   PL: Z Prądem - Współczucie
650. [Słowo kluczowe [SojiAbiAgeFuture] — opis] - 최댓값 : 20\n- 수치당 가하는 피해량, 받는 피해량 -2%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiAgeFuture].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Deal and take -2% damage for every Stack
   PL: - Maks. wartość: 20\n- Za każdy punkt wartości zadawane i otrzymywane obrażenia -2%
651. [Słowo kluczowe [SojiAbiAgeFuture] — podsumowanie] 가하는 피해량, 받는 피해량 감소
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiAgeFuture].summary
   limit: do 120 znaków
   EN: Deal and take less damage
   PL: Zadawane i otrzymywane obrażenia maleją
652. [Słowo kluczowe [SojiAbiAgeFuture] — tekst klimatyczny] ‘당신을 이해하고 안아줄 수 있을지도 모르겠다는 생각을 하게 된 건, 시간이 지나 나이가 들었기 때문일까.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiAgeFuture].flavor
   limit: do 170 znaków
   EN: 'Perhaps it was the passage of time and the years weighing on me that led me to believe I could finally understand and embrace you.'
   PL: ‘Czy dlatego, że minął czas i przybyło mi lat, zaczęłam myśleć, że być może potrafiłabym cię zrozumieć i przytulić.’
653. [Słowo kluczowe [TimeEntangleUnstable] — nazwa] 폭주 - 잔상 얽힘
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=TimeEntangleUnstable].name
   kontekst: identyfikator tagu w tekstach: `[TimeEntangleUnstable]`
   limit: do 50 znaków
   EN: Paroxysm - Afterimage Entanglement
   PL: Szał - Splątanie Powidoków
654. [Słowo kluczowe [TimeEntangleUnstable] — opis] - 최댓값 : 10\n- 자신의 공격 적중시 수치에 따라 아래 효과 적용\n  · (해당 코인 최종 피해량 / 10)만큼 참격 피해 (수치만큼 발동)\n  · 2 이상 : 화상 1 부여\n  · 3 이상 : 출혈 1 부여\n  · 4 이상 : 다음 턴에 속박 1 부여\n  · 5 이상 : 독 1 부여
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=TimeEntangleUnstable].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- On Hit, activate the following effects based on Stack:\n  · Deal Slash damage equal to (final damage of the Coin / 10) (activates (# of Stack) times)\n  · 2+: Inflict 1 Burn\n  · 3+: Inflict 1 Bleed\n  · 4+: Inflict 1 Bind next turn\n  · 5+: Inflict 1 Poison
   PL: - Maks. wartość: 10\n- Przy trafieniu własnym atakiem, zależnie od wartości:\n  · obrażenia od Cięcia równe (końcowe obrażenia tej monety / 10) (aktywuje się tyle razy, ile wynosi wartość)\n  · 2+: nakłada Oparzenie 1\n  · 3+: nakłada Krwawienie 1\n  · 4+: nakłada na następną turę Spętanie 1\n  · 5+: nakłada Truciznę 1
655. [Słowo kluczowe [TimeEntangleUnstable] — podsumowanie] 버프 수치에 따라 공격에 추가 효과 적용
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=TimeEntangleUnstable].summary
   limit: do 120 znaków
   EN: Apply additional effects to this unit's attacks based on Stack
   PL: Zależnie od wartości wzmocnienia ataki zyskują dodatkowe efekty
656. [Słowo kluczowe [WillAwakenSinclair] — nazwa] 신(心) - 어느 싱클레어
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=WillAwakenSinclair].name
   kontekst: identyfikator tagu w tekstach: `[WillAwakenSinclair]`
   limit: do 50 znaków
   EN: Shin (心) - A Certain Sinclair
   PL: Shin - Pewien Sinclair
657. [Słowo kluczowe [WillAwakenSinclair] — opis] - 속도 최솟값, 최댓값 3 증가\n- 일방 공격으로 가하는 피해량 +20%\n- 자신의 스킬로 얻는 호흡 위력 +2, 호흡 횟수 +1\n- 정신력이 20 이상이면, 더하기 코인 앞면 나올 확률 +10%\n- 턴 종료 시 정신력 10당, 다음 턴에 신속 1 얻음 (최대 4)\n- 턴 종료 시 정신력 20당, 다음 턴에 위력 증가 1 얻음 (최대 2)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=WillAwakenSinclair].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +3\n- Deal +20% damage with Unopposed Attack\n- Gain 2 more Poise Potency and +1 more Poise Count from Skills\n- At 20+ SP, +10% chance to flip Heads for Plus Coins\n- Turn End: Gain 1 Haste next turn for every 10 SP (max 4)\n- Turn End: Gain 1 Power Up next turn for every 20 SP (max 2)
   PL: - Min. i maks. szybkość +3\n- Obrażenia zadawane atakiem jednostronnym +20%\n- Oddech z umiejętności: moc +2, licznik +1\n- Przy Poczytalności 20+ szansa na orła na monecie dodatniej +10%\n- Na koniec tury za każde 10 pkt Poczytalności w następnej turze Przyspieszenie 1 (maks. 4)\n- Na koniec tury za każde 20 pkt Poczytalności w następnej turze Wzrost Mocy 1 (maks. 2)
658. [Słowo kluczowe [SignAwakenSinclair] — nazwa] 표지 - 미래현현
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SignAwakenSinclair].name
   kontekst: identyfikator tagu w tekstach: `[SignAwakenSinclair]`
   limit: do 50 znaków
   EN: Sign - Manifestation of the Future
   PL: Znak - Objawienie Przyszłości
659. [Słowo kluczowe [SignAwakenSinclair] — opis] - 자신보다 레벨이 높은 적과 합 진행 시, 합 위력 +2\n- 턴 종료 시, 흐트러짐 상태면 다음 턴에 흐트러짐 상태를 해제함
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SignAwakenSinclair].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When Clashing against higher-level targets, Clash Power +2\n- Turn End: If Staggered, recover from Stagger next turn
   PL: - W starciu z wrogiem o wyższym poziomie siła starcia +2\n- Jeśli na koniec tury jest w przełamaniu, wychodzi z niego w następnej turze
660. [Słowo kluczowe [SignAwakenSinclair] — tekst klimatyczny] Abraxas
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SignAwakenSinclair].flavor
   limit: do 120 znaków
   EN: Abraxas
   PL: Abraxas
661. [Słowo kluczowe [LimitedAwakenSinclair] — nazwa] 움브라 금제 해제
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LimitedAwakenSinclair].name
   kontekst: identyfikator tagu w tekstach: `[LimitedAwakenSinclair]`
   limit: do 40 znaków
   EN: Umbra Unsealed
   PL: Zdjęta Pieczęć Umbry
662. [Słowo kluczowe [LimitedAwakenSinclair] — opis] - 기본 공격 스킬로 가하는 피해량 +10%\n- 턴 시작 시, 더하기 코인 강화 1 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=LimitedAwakenSinclair].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +10% damage with Base Attack Skills\n- Turn Start: Gain 1 Plus Coin Boost
   PL: - Obrażenia zadawane podstawowymi umiejętnościami ataku +10%\n- Na początku tury zyskuje Wzmocnienie Monet Dodatnich 1
663. [Słowo kluczowe [Veteran_LowMorale] — nazwa] 제 2차 연기전쟁의
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Veteran_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Veteran_LowMorale]`
   limit: do 40 znaków
   EN: Of the Second Smoke War
   PL: Z Drugiej Wojny Dymnej
664. [Słowo kluczowe [Veteran_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 취약 1 얻음\n- 정신력 회복 효율 +2
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Veteran_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Fragile\n- SP Heal Efficiency +2
   PL: - Niskie morale\n- Na początku tury zyskuje Podatność 1\n- Skuteczność odzyskiwania Poczytalności +2
665. [Słowo kluczowe [Veteran_Panic] — nazwa] 제 2차 연기전쟁의
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Veteran_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Veteran_Panic]`
   (powtórzenie elementu 663 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
666. [Słowo kluczowe [Veteran_Panic] — opis] - 패닉\n- 턴 시작 시, 취약 2, 합 위력 증가 2 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Veteran_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Fragile and 2 Clash Power Up
   PL: - Panika\n- Na początku tury zyskuje Podatność 2, Wzrost Siły Starcia 2
667. [Słowo kluczowe [MiddleFatherSwordOne] — nazwa] 봉인된 검
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordOne].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFatherSwordOne]`
   limit: do 40 znaków
   EN: Sealed Sword
   PL: Zapieczętowany Miecz
668. [Słowo kluczowe [MiddleFatherSwordOne] — opis] 검의 상태에 따라 특정 스킬을 사용할 수 있다.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordOne].desc
   limit: do 120 znaków
   EN: Unlocks access to certain Skills based on the state of the sword.
   PL: Zależnie od stanu miecza można użyć określonych umiejętności.
669. [Słowo kluczowe [MiddleFatherSwordOne] — tekst klimatyczny] 우애 좋은 세 남매는 유적 깊은 곳으로 향했다
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordOne].flavor
   limit: do 120 znaków
   EN: A trio of tight-knit siblings together journeyed into the depths of the Ruins.
   PL: Troje zgodnego rodzeństwa ruszyło w głąb ruin
670. [Słowo kluczowe [MiddleFatherSwordTwo] — nazwa] 1단계 봉인 해제
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordTwo].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFatherSwordTwo]`
   limit: do 40 znaków
   EN: First Seal Removed
   PL: Zdjęta Pierwsza Pieczęć
671. [Słowo kluczowe [MiddleFatherSwordTwo] — opis] 검의 상태에 따라 특정 스킬을 사용할 수 있다.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordTwo].desc
   (powtórzenie elementu 668 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
672. [Słowo kluczowe [MiddleFatherSwordTwo] — tekst klimatyczny] 도착한 곳은, 뜨겁고 이글거리는 용암 위로 빌딩이 떠다니는 동굴이었다.\n열기의 근원에는 어느 검… 아니, 검이라 부르기도 힘든 이글거리는 쇳덩어리가 놓여 있었다.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordTwo].flavor
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There, they came upon a sweltering cavern where a river of lava flowed, carrying buildings on its currents.\nThey traced the river to the source of its heat, and found a sword... that could hardly be called a sword. It was more like a hunk of white-hot metal.
   PL: Dotarli do jaskini, w której nad gorącą, rozżarzoną lawą unosiły się budynki.\nU źródła żaru leżał jakiś miecz… nie, rozżarzony kawał żelaza, który trudno było nazwać mieczem.
673. [Słowo kluczowe [MiddleFatherSwordThree] — nazwa] 2단계 봉인 해제
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordThree].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFatherSwordThree]`
   limit: do 40 znaków
   EN: Second Seal Removed
   PL: Zdjęta Druga Pieczęć
674. [Słowo kluczowe [MiddleFatherSwordThree] — opis] 검의 상태에 따라 특정 스킬을 사용할 수 있다.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordThree].desc
   (powtórzenie elementu 668 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
675. [Słowo kluczowe [MiddleFatherSwordThree] — tekst klimatyczny] “이 검은 제일 형님인 내가 가져가마.”\n그 말을 들은 한 아우는 타오르는 욕망과 질투를 참을 수 없었다.\n\n형님과 누님을 죽이고 검을 취했다. 어떤 흔적도 남지 않았겠지.\n하지만 의심받았고, 저항 없이 나락에 떨어졌다.\n그래도 웃음을 잃지 않았다. \n이 전설의 검은 내 것이니까.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordThree].flavor
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "As the eldest brother, I claim this sword as mine."\nThe eldest brother's declaration sparked the inappeasable flame of desire and envy in the youngest brother.\n\nSo, I killed my brother and sister both, and took the sword as my own. I left no evidence behind.\nBut the eyes still gazed upon me with doubt, and when they cast me into this hell, I fell without resistance.\nStill, I did not lose my smile.\nFor the sword of legends was mine.
   PL: “Ten miecz zabieram ja, najstarszy brat.”\nSłysząc to, jeden z młodszych nie zdołał powstrzymać płonącej żądzy i zazdrości.\n\nZabił brata i siostrę i przejął miecz. Żaden ślad na pewno nie został.\nMimo to padło na niego podejrzenie i bez oporu runął w otchłań.\nA jednak uśmiech mu nie zgasł. \nBo ten legendarny miecz należy do niego.
676. [Słowo kluczowe [MiddleFatherSwordFour] — nazwa] 레바테인
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordFour].name
   kontekst: identyfikator tagu w tekstach: `[MiddleFatherSwordFour]`
   limit: do 40 znaków
   EN: Lævateinn
   PL: Lævateinn
677. [Słowo kluczowe [MiddleFatherSwordFour] — opis] 검의 상태에 따라 특정 스킬을 사용할 수 있다.\n턴 시작 시 모든 캐릭터에게 화상 5 부여, 화상 횟수 2 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordFour].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unlocks access to certain Skills based on the state of the sword.\nTurn Start: Inflict 5 Burn and +2 Burn Count against all units
   PL: Zależnie od stanu miecza można użyć określonych umiejętności.\nNa początku tury nakłada na wszystkie postacie Oparzenie 5 (licznik +2)
678. [Słowo kluczowe [MiddleFatherSwordFour] — tekst klimatyczny] 안타깝게도 마티아스는 이 검을 제대로 다루지 못했다.\n물론 보통의 사람들은 쥘 수조차 없을 만큼, 까다로운 유물이다.\n그저 쥐고 휘두르기엔 충분했으나, 온전히 다루기에는 적성이 모자랐을 뿐.\n하지만 그에겐 상관 없었다.\n어릴 적부터 꿈꿔왔던 전설의 검을, 자신이 소유하고 휘두를 수 있다는 게 중요했으니.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=MiddleFatherSwordFour].flavor
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ironically, the blade was beyond Matthias's ability to properly wield.\nOf course, he would not have been able to hold this sword at all had he not the aptitude for it. It was simply that fickle of a Relic.\nThe truth of the matter was, nevertheless, that his aptitude was nowhere near enough to handle the weapon to its fullest potential.\nBut the man was unconcerned.\nAll that mattered was that the selfsame sword of legends he had dreamed of wielding since childhood was now in his possession, to be swung at his whim.
   PL: Niestety Matthias nie potrafił należycie władać tym mieczem.\nZwykły człowiek nie zdołałby go nawet uchwycić, tak wymagający to relikt.\nChwycić i machać mógł bez trudu, lecz by władać nim w pełni, brakło mu predyspozycji.\nJemu jednak było wszystko jedno.\nLiczyło się, że legendarny miecz, o którym marzył od dziecka, należy do niego i może nim wywijać.
679. [Słowo kluczowe [SojiAbiBuffOne] — nazwa] 계명(雞鳴)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiBuffOne].name
   kontekst: identyfikator tagu w tekstach: `[SojiAbiBuffOne]`
   limit: do 40 znaków
   EN: Dawn's First Crow (雞鳴)
   PL: Pierwsze Pianie Koguta
680. [Słowo kluczowe [SojiAbiBuffOne] — opis] 적의 특정 슬롯에 합이 가능해진 상태
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiBuffOne].desc
   limit: do 120 znaków
   EN: Able to Clash with the enemy's specific Slot
   PL: Określony slot wroga można teraz wciągnąć w starcie
681. [Słowo kluczowe [SojiAbiBuffTwo] — nazwa] 일입(日入)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiBuffTwo].name
   kontekst: identyfikator tagu w tekstach: `[SojiAbiBuffTwo]`
   limit: do 40 znaków
   EN: The Sun's Descent (日入)
   PL: Zachód Słońca
682. [Słowo kluczowe [SojiAbiBuffTwo] — opis] 적의 특정 슬롯에 합이 가능해진 상태
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiBuffTwo].desc
   (powtórzenie elementu 680 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
683. [Słowo kluczowe [SojiAbiBuffThree] — nazwa] 황혼(黃昏)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiBuffThree].name
   kontekst: identyfikator tagu w tekstach: `[SojiAbiBuffThree]`
   limit: do 40 znaków
   EN: Eventide Glow (黃昏)
   PL: Blask Zmierzchu
684. [Słowo kluczowe [SojiAbiBuffThree] — opis] 적의 특정 슬롯에 합이 가능해진 상태
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=SojiAbiBuffThree].desc
   (powtórzenie elementu 680 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
685. [Słowo kluczowe [RyoshuParrySojiTwo] — nazwa] 끊어지지 않은 기억
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiTwo].name
   kontekst: identyfikator tagu w tekstach: `[RyoshuParrySojiTwo]`
   limit: do 40 znaków
   EN: Unsevered Memory
   PL: Nieprzecięte Wspomnienia
686. [Słowo kluczowe [RyoshuParrySojiTwo] — opis] - 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiTwo].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn\n- Cannot Retreat
   PL: - Obrażenia zadawane Ojcu Małego Palca i od niego otrzymywane +20%; po wygranym starciu Poczytalność Ojca Małego Palca -5\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1\n- Nie może się wycofać
687. [Słowo kluczowe [RyoshuParrySojiTwo] — podsumowanie] 료슈 특수 효과
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiTwo].summary
   (powtórzenie elementu 455 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
688. [Słowo kluczowe [RyoshuParrySojiThree] — nazwa] 끊어지지 않는 시간
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiThree].name
   kontekst: identyfikator tagu w tekstach: `[RyoshuParrySojiThree]`
   limit: do 40 znaków
   EN: Unseverable Time
   PL: Nierozrywalny Czas
689. [Słowo kluczowe [RyoshuParrySojiThree] — opis] - 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능 (아군 포함)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiThree].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat (including allies)
   PL: - Obrażenia zadawane Ojcu Małego Palca i od niego otrzymywane +20%; po wygranym starciu Poczytalność Ojca Małego Palca -5\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1\n- W tej walce przy użyciu własnej umiejętności: zasób E.G.O jej typu +1, losowy najmniej zgromadzony zasób E.G.O +1 (2 razy na turę)\n- Nie może się wycofać (także sojusznicy)
690. [Słowo kluczowe [RyoshuParrySojiThree] — podsumowanie] 료슈 특수 효과
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiThree].summary
   (powtórzenie elementu 455 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
691. [Słowo kluczowe [HeavenlyKillerStar] — nazwa] 천살성도 - 아라야시키 [天殺星刀阿賴耶識]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HeavenlyKillerStar].name
   kontekst: identyfikator tagu w tekstach: `[HeavenlyKillerStar]`
   limit: do 60 znaków
   EN: Tiansha Star's Blade - Arayashiki [天殺星刀阿賴耶識]
   PL: Miecz Gwiazdy Rzezi Niebios - Arayashiki
692. [Słowo kluczowe [HeavenlyKillerStar] — opis] - 속도 최솟값, 최댓값 +6\n- 공격 레벨 +6\n- 스킬로 부여하는 출혈 위력 +3\n- 턴 시작 시, 이번 전투에서 처치한 적 하나당 공격 레벨 증가 3 얻음 (최대 6)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HeavenlyKillerStar].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +6\n- Offense Level +6\n- Inflict 3 more Bleed Potency with Skills\n- Turn Start: Gain 3 Offense Level Up for every enemy killed in this Encounter (max 6)
   PL: - Min. i maks. szybkość +6\n- Poziom ataku +6\n- Moc Krwawienia nakładanego umiejętnościami +3\n- Na początku tury za każdego wroga zabitego w tej walce zyskuje Wzrost Poziomu Ataku 3 (maks. 6)
693. [Słowo kluczowe [HeavenlyKillerStar] — tekst klimatyczny] ‘하늘조차 죽인다. 하늘과 땅과 사람, 그리고 나. 이 별은 모든 존재와 시간을 하나로 인식하여 베어낼 수 있는 자에게 뜨는 별.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=HeavenlyKillerStar].flavor
   limit: do 230 znaków
   EN: 'The heavens themselves are not spared—heaven, earth, man, and the self. This star rises only for the one who perceives all existence and time as a single whole to sever them all.'
   PL: ‘Zabija nawet niebiosa. Niebo, ziemia, ludzie i ja. Ta gwiazda wschodzi temu, kto potrafi ujrzeć wszelkie istnienie i czas jako jedno i je przeciąć.’
694. [Słowo kluczowe [CutoffRyoshu] — nazwa] 절사 [切絲]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=CutoffRyoshu].name
   kontekst: identyfikator tagu w tekstach: `[CutoffRyoshu]`
   limit: do 40 znaków
   EN: Sever the Thread [切絲]
   PL: Przecięcie Nici
695. [Słowo kluczowe [CutoffRyoshu] — opis] - 턴 시작 시,\n· 출혈 3 얻음, 출혈 횟수 3 증가\n· (수치/3)만큼 참격 피해를 받음\n- 피격 시, (수치/5)만큼 참격 피해를 받음\n- 이 수치가 증가할수록......\n- 최대 100
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=CutoffRyoshu].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 3 Bleed and +3 Bleed Count\n· Take Slash damage equal to (Stack / 3)\n- When hit, take Slash damage equal to (Stack / 5)\n- The more this effect stacks...\n- Max Stack: 100
   PL: - Na początku tury\n· zyskuje Krwawienie 3 (licznik +3)\n· otrzymuje obrażenia od Cięcia równe (wartość/3)\n- Po przyjęciu ciosu otrzymuje obrażenia od Cięcia równe (wartość/5)\n- Im wyższa ta wartość……\n- Maks. 100
696. [Słowo kluczowe [CutoffRyoshu] — tekst klimatyczny] ‘모든 것을 끊어낸다. 너도 나도, 지금까지와 앞으로의 모든 것을.’\n\n‘그렇게 해서 아라야를 데리고 온다.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=CutoffRyoshu].flavor
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Let everything be severed—you, me, all that has been, and all that will be.'\n\n'Once it is done... I will take Araya back.'
   PL: ‘Przetnę wszystko. Ciebie i mnie, wszystko, co dotąd, i wszystko, co dopiero będzie.’\n\n‘I tak sprowadzę Arayę.’
697. [Słowo kluczowe [CutbondRyoshu] — nazwa] 무아 [無我]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=CutbondRyoshu].name
   kontekst: identyfikator tagu w tekstach: `[CutbondRyoshu]`
   limit: do 40 znaków
   EN: Muga [無我]
   PL: Nie-ja
698. [Słowo kluczowe [CutbondRyoshu] — opis] - 턴 시작 시, 수치 10당 공격 레벨 증가 1, 방어 레벨 증가 1 얻음\n- 이 수치가 증가할수록......\n- 최대 100
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=CutbondRyoshu].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 1 Offense Level Up and 1 Defense Level Up for every 10 Stack\n- The more this effect stacks...\n- Max Stack: 100
   PL: - Na początku tury za każde 10 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1\n- Im wyższa ta wartość……\n- Maks. 100
699. [Słowo kluczowe [CutbondRyoshu] — tekst klimatyczny] ‘그러니 칼날을 아낀다. 준비가 되었을 때, 다시 거미집으로 들어간다.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=CutbondRyoshu].flavor
   limit: do 120 znaków
   EN: 'So I must hold back on using the blade. And once I'm ready, I will return to that House.'
   PL: ‘Dlatego oszczędzam ostrze. Kiedy przyjdzie pora, znów wejdę do Domu Pająków.’
700. [Słowo kluczowe [EsteemNeeds] — nazwa] 인정 욕구
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=EsteemNeeds].name
   kontekst: identyfikator tagu w tekstach: `[EsteemNeeds]`
   limit: do 40 znaków
   EN: Desire for Acknowledgement
   PL: Pragnienie Uznania
701. [Słowo kluczowe [EsteemNeeds] — opis] - 수치 1당 료슈에게 가하는 피해량과 받는 피해량 +5% (최대 100%)\n- 수치 5당, 료슈를 메인 타겟으로 공격 시 최종 위력 +1 (최대 4)\n- 수치가 10 이상이면, 합 패배 시 5만큼 정신력 피해\n- 최대 20
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=EsteemNeeds].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - For every Stack, Deal +5% damage to and take +5% damage from Ryōshū (max 100%)\n- Final Power +1 for every 5 Stack when attacking Ryōshū as the main target (max 4)\n- At 10+ Stack, lose 5 SP upon Clash Lose\n- Max Stack: 20
   PL: - Za każdy punkt wartości obrażenia zadawane Ryōshū i od niej otrzymywane +5% (maks. 100%)\n- Za każde 5 punktów wartości przy ataku z Ryōshū jako głównym celem moc końcowa +1 (maks. 4)\n- Przy wartości co najmniej 10 po przegranym starciu otrzymuje 5 pkt obrażeń Poczytalności\n- Maks. 20
702. [Słowo kluczowe [EsteemNeeds] — tekst klimatyczny] ‘돌아가면 뤼,뤼엔 씨에게 칭찬받아야지….’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=EsteemNeeds].flavor
   limit: do 120 znaków
   EN: 'Once I'm back home, M-Mister Rien will tell me I did good...'
   PL: ‘Jak wrócę, pan R-Rien musi mnie pochwalić…’
703. [Słowo kluczowe [Fugacious] — nazwa] 검의 길
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Fugacious].name
   kontekst: identyfikator tagu w tekstach: `[Fugacious]`
   limit: do 40 znaków
   EN: Way of the Blade
   PL: Droga Miecza
704. [Słowo kluczowe [Fugacious] — opis] - 턴 시작시,\n· 수치 5당 공격 레벨 증가 1, 방어 레벨 감소 1 얻음\n· 수치 10당 피해량 증가 1, 취약 1 얻음\n- 최댓값 : 50
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Fugacious].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 1 Offense Level Up and 1 Defense Level Down for every 5 Stack\n· Gain 1 Damage Up and 1 Fragile for every 10 Stack\n- Max Stack: 50
   PL: - Na początku tury\n· za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 1, Spadek Poziomu Obrony 1\n· za każde 10 punktów wartości zyskuje Wzrost Obrażeń 1, Podatność 1\n- Maks. wartość: 50
705. [Słowo kluczowe [Fugacious] — tekst klimatyczny] 덧없는 꿈이어도 괜찮다.\n이번 생에 별의 이름을 얻지 못해도, 검의 길을 걷는 것만으로 검은 예리해지고 검술은 단조될 테니.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Fugacious].flavor
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It matters not if this dream is but a fleeting one.\nThough I may fail to inherit the name of a Star in this life, walking the Way of the Blade shall sharpen and temper this sword of mine.
   PL: Niech to będzie i ulotny sen.\nChoć w tym życiu nie zdobędę imienia gwiazdy, samo kroczenie drogą miecza wyostrzy ostrze i wykuje szermierkę.
706. [Słowo kluczowe [ObsessedTeacher_LowMorale] — nazwa] 가문의 수치
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObsessedTeacher_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[ObsessedTeacher_LowMorale]`
   limit: do 40 znaków
   EN: Shame of the Family
   PL: Hańba Rodziny
707. [Słowo kluczowe [ObsessedTeacher_LowMorale] — opis] - 턴 시작 시 참격 피해 증가 1, 합 위력 증가 1, 취약 1 얻음\n- 스킬 사용 시 망을 얻을 수 없음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObsessedTeacher_LowMorale].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 1 Slash DMG Up, 1 Clash Power Up, and 1 Fragile\n- Cannot gain Mang when using Skills
   PL: - Na początku tury zyskuje Wzrost Obrażeń od Cięcia 1, Wzrost Siły Starcia 1, Podatność 1\n- Przy użyciu umiejętności nie może zyskać Mang
708. [Słowo kluczowe [ObsessedTeacher_Panic] — nazwa] 가문의 수치
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObsessedTeacher_Panic].name
   kontekst: identyfikator tagu w tekstach: `[ObsessedTeacher_Panic]`
   (powtórzenie elementu 706 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [Słowo kluczowe [ObsessedTeacher_Panic] — opis] - 턴 시작 시 참격 피해 증가 2, 합 위력 증가 2, 취약 2 얻음\n- 스킬 사용 시 망을 얻을 수 없음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=ObsessedTeacher_Panic].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 2 Slash DMG Up, 2 Clash Power Up, and 2 Fragile\n- Cannot gain Mang when using Skills
   PL: - Na początku tury zyskuje Wzrost Obrażeń od Cięcia 2, Wzrost Siły Starcia 2, Podatność 2\n- Przy użyciu umiejętności nie może zyskać Mang
710. [Słowo kluczowe [AgainstMyWill_LowMorale] — nazwa] ‘나, 날… 죽여줘..’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=AgainstMyWill_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[AgainstMyWill_LowMorale]`
   limit: do 40 znaków
   EN: "K-kill... kill me..."
   PL: ‘M-mnie… za-zabij mnie..’
711. [Słowo kluczowe [AgainstMyWill_LowMorale] — opis] 턴 시작 시 합 위력 감소 8, 위력 감소 5 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=AgainstMyWill_LowMorale].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 8 Clash Power Down and 5 Power Down
   PL: Na początku tury zyskuje Spadek Siły Starcia 8, Spadek Mocy 5
712. [Słowo kluczowe [AgainstMyWill_Panic] — nazwa] ‘나, 날… 죽여줘..’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=AgainstMyWill_Panic].name
   kontekst: identyfikator tagu w tekstach: `[AgainstMyWill_Panic]`
   (powtórzenie elementu 710 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
713. [Słowo kluczowe [AgainstMyWill_Panic] — opis] 턴 시작 시 합 위력 감소 10, 위력 감소 5 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=AgainstMyWill_Panic].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 10 Clash Power Down and 5 Power Down
   PL: Na początku tury zyskuje Spadek Siły Starcia 10, Spadek Mocy 5
714. [Słowo kluczowe [IndexPrescriptRien_0] — nazwa] 지령[단말기] I
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=IndexPrescriptRien_0].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptRien_0]`
   (powtórzenie elementu 369 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
715. [Słowo kluczowe [IndexPrescriptRien_0] — opis] 지령 대상을 공격하여 적중한다. 기한은 첫 번째 턴까지.\n\n- 턴 시작 시 해금이 없을 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 3
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=IndexPrescriptRien_0].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack and hit a Prescript's Target before the first turn ends.\n\n- Turn Start: Gain this effect when this unit has no Unlock\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 3
   PL: Zaatakuj i traf cel Nakazu. Termin: do pierwszej tury.\n\n- Zyskiwany na początku tury, gdy brak Odblokowania\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 3
716. [Słowo kluczowe [IndexPrescriptRien_1] — nazwa] 지령[단말기] II
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=IndexPrescriptRien_1].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptRien_1]`
   (powtórzenie elementu 372 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
717. [Słowo kluczowe [IndexPrescriptRien_1] — opis] 지령 대상을 공격하여 적중한다. 또는 이번 턴에 공격을 4회 이상 적중한다. 기한은 네 번째 턴까지.\n\n- 턴 시작 시 해금 - I일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 6
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=IndexPrescriptRien_1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack and hit a Prescript's Target; or, before this turn passes, hit with 4 or more attacks. Complete before the 4th turn.\n\n- Turn Start: Gain this effect when this unit has Unlock - 1\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 6
   PL: Zaatakuj i traf cel Nakazu. Albo traf atakiem co najmniej 4 razy w tej turze. Termin: do czwartej tury.\n\n- Zyskiwany na początku tury przy Odblokowaniu - I\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 6
718. [Słowo kluczowe [IndexPrescriptRien_2] — nazwa] 지령[단말기] III
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=IndexPrescriptRien_2].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptRien_2]`
   (powtórzenie elementu 375 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
719. [Słowo kluczowe [IndexPrescriptRien_2] — opis] 아홉 종류의 무기를 사용하는 강력한 스킬을 사용한다.\n\n- 턴 시작 시 해금 - II일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=IndexPrescriptRien_2].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Use a powerful Skill that uses 9 different weapon types.\n\n- Turn Start: Gain this effect if this unit has Unlock - II\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Użyj potężnej umiejętności z dziewięcioma rodzajami broni.\n\n- Zyskiwany na początku tury przy Odblokowaniu - II\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 9
720. [Słowo kluczowe [IndexPrescriptRien_3] — nazwa] 지령[단말기] IV
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=IndexPrescriptRien_3].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptRien_3]`
   (powtórzenie elementu 378 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
721. [Słowo kluczowe [IndexPrescriptRien_3] — opis] 모든 방해물을 처치한다. 기한은 다음 지령이 오기 전까지.\n\n- 턴 시작 시 해금 - III일 경우 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=IndexPrescriptRien_3].desc
   (powtórzenie elementu 379 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
722. [Słowo kluczowe [IndexPrescript_RienSecondPhase] — nazwa] 지령[단말기] - 경고
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=IndexPrescript_RienSecondPhase].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescript_RienSecondPhase]`
   limit: do 50 znaków
   EN: Prescript: [Device] - Warning
   PL: Nakaz [Urządzenie] - Ostrzeżenie
723. [Słowo kluczowe [IndexPrescript_RienSecondPhase] — opis] 지령 대상을 우선적으로 처치한다.\n\n- 두 번째 페이즈부터 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=IndexPrescript_RienSecondPhase].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Prioritize eliminating The Prescript's Target.\n\n- Gain this effect starting from the 2nd phase
   PL: Najpierw zabij cel Nakazu.\n\n- Zyskiwany od drugiej fazy
724. [Słowo kluczowe [IndexPrescript_RienSecondPhase] — tekst klimatyczny] ‘지령이 수행되지 않을 때마다 단말기가 내는 비프음은 점차 빨라진다.’\n\n‘그 긴박한 울림에 나의 심박수도 높아져가는 것만 같다.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=IndexPrescript_RienSecondPhase].flavor
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'The Device's beeping accelerates with every second I let pass without fulfilling a Prescript.'\n\n'And with it, so do the intervals of my heartbeat.'
   PL: ‘Ilekroć Nakaz nie zostaje wykonany, urządzenie pika coraz szybciej.’\n\n‘Zdaje się, że od tego naglącego dźwięku i mnie przyspiesza tętno.’
725. [Słowo kluczowe [UnlockBuff_Rien1] — nazwa] 해금 - I
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=UnlockBuff_Rien1].name
   kontekst: identyfikator tagu w tekstach: `[UnlockBuff_Rien1]`
   (powtórzenie elementu 381 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
726. [Słowo kluczowe [UnlockBuff_Rien1] — opis] - 공격 레벨 +1, 방어 레벨 +1\n- 전투 종료 시, 정신력 10 회복
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=UnlockBuff_Rien1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +1, Defense Level +1\n- Combat End: Heal 10 SP
   PL: - Poziom ataku +1, poziom obrony +1\n- Na koniec walki odzyskuje 10 pkt Poczytalności
727. [Słowo kluczowe [UnlockBuff_Rien2] — nazwa] 해금 - II
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=UnlockBuff_Rien2].name
   kontekst: identyfikator tagu w tekstach: `[UnlockBuff_Rien2]`
   (powtórzenie elementu 383 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
728. [Słowo kluczowe [UnlockBuff_Rien2] — opis] - 공격 레벨 +2, 방어 레벨 +2\n- 전투 종료 시, 정신력 20 회복
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=UnlockBuff_Rien2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +2, Defense Level +2\n- Combat End: Heal 20 SP
   PL: - Poziom ataku +2, poziom obrony +2\n- Na koniec walki odzyskuje 20 pkt Poczytalności
729. [Słowo kluczowe [UnlockBuff_Rien3] — nazwa] 해금 - III
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=UnlockBuff_Rien3].name
   kontekst: identyfikator tagu w tekstach: `[UnlockBuff_Rien3]`
   (powtórzenie elementu 385 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
730. [Słowo kluczowe [UnlockBuff_Rien3] — opis] - 공격 레벨 +3, 방어 레벨 +3\n- 전투 종료 시, 정신력 30 회복
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=UnlockBuff_Rien3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +3, Defense Level +3\n- Combat End: Heal 30 SP
   PL: - Poziom ataku +3, poziom obrony +3\n- Na koniec walki odzyskuje 30 pkt Poczytalności
731. [Słowo kluczowe [KarmaOfIndexRien] — nazwa] 카르마
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=KarmaOfIndexRien].name
   kontekst: identyfikator tagu w tekstach: `[KarmaOfIndexRien]`
   (powtórzenie elementu 359 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
732. [Słowo kluczowe [KarmaOfIndexRien] — opis] - 턴 시작 시\n· 수치 10당 방어 레벨 감소 1 얻음\n· 수치 20당 취약 1 얻음\n- 수치 40당 합 위력 감소 1 얻음\n- 최대 100
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=KarmaOfIndexRien].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 1 Defense Level Down for every 10 Stack\n· Gain 1 Fragile for every 20 Stack\n· Gain 1 Clash Power Down for every 40 Stack\n- Max Stack: 100
   PL: - Na początku tury\n· za każde 10 punktów wartości zyskuje Spadek Poziomu Obrony 1\n· za każde 20 punktów wartości zyskuje Podatność 1\n- Za każde 40 punktów wartości zyskuje Spadek Siły Starcia 1\n- Maks. 100
733. [Słowo kluczowe [KarmaOfIndexRien_2Phase] — nazwa] 카르마 [포르투나]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=KarmaOfIndexRien_2Phase].name
   kontekst: identyfikator tagu w tekstach: `[KarmaOfIndexRien_2Phase]`
   limit: do 40 znaków
   EN: Karmic Consequence [Fortuna]
   PL: Karma [Fortuna]
734. [Słowo kluczowe [KarmaOfIndexRien_2Phase] — opis] - 턴 시작 시\n· 수치 10당 방어 레벨 감소 1 얻음\n· 수치 20당 취약 1 얻음\n- 수치 40당 합 위력 감소 1 얻음\n- 최대 200
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=KarmaOfIndexRien_2Phase].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 1 Defense Level Down for every 10 Stack\n· Gain 1 Fragile for every 20 Stack\n· Gain 1 Clash Power Down for every 40 Stack\n- Max Stack: 200
   PL: - Na początku tury\n· za każde 10 punktów wartości zyskuje Spadek Poziomu Obrony 1\n· za każde 20 punktów wartości zyskuje Podatność 1\n- Za każde 40 punktów wartości zyskuje Spadek Siły Starcia 1\n- Maks. 200
735. [Słowo kluczowe [KarmaOfIndexRien_2Phase] — tekst klimatyczny] O Fortúna velut luna statu variabilis
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=KarmaOfIndexRien_2Phase].flavor
   limit: do 120 znaków
   EN: O Fortúna velut luna statu variabilis
   PL: O Fortúna velut luna statu variabilis
736. [Słowo kluczowe [BurningWoundRien_Mask] — nazwa] 뤼엔의 가면
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BurningWoundRien_Mask].name
   kontekst: identyfikator tagu w tekstach: `[BurningWoundRien_Mask]`
   limit: do 40 znaków
   EN: Rien's Mask
   PL: Maska Riena
737. [Słowo kluczowe [BurningWoundRien_Mask] — opis] - 공격 레벨 -5, 방어 레벨 -5\n- 수치 1당, 화상 또는 출혈을 부여하는 스킬(위력, 횟수, 특수 키워드 포함)로 받는 피해 +5%\n· 화상과 출혈 둘 다 부여 시, 대신 +7.5%\n- 최대 1
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BurningWoundRien_Mask].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -5, Defense Level -5\n- For every Stack, take +5% damage from Skills that inflict Burn or Bleed (includes Potency, Count, and Unique variants)\n· If the Skill inflicts both Burn and Bleed, take +7.5% damage for every Stack instead\n- Max Stack: 1
   PL: - Poziom ataku -5, poziom obrony -5\n- Za każdy punkt wartości otrzymywane obrażenia od umiejętności nakładających Oparzenie lub Krwawienie (moc, licznik i specjalne słowa kluczowe) +5%\n· przy nakładaniu obu zamiast tego +7,5%\n- Maks. 1
738. [Słowo kluczowe [BurningWoundRien_Mask] — tekst klimatyczny] “볼 때마다 아파서 가리고 있어.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BurningWoundRien_Mask].flavor
   limit: do 120 znaków
   EN: "I keep it covered because it hurts to even look at."
   PL: “Zasłaniam, bo boli za każdym razem, gdy patrzę.”
739. [Słowo kluczowe [BurningWoundRien] — nazwa] 이글거리는 상처
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BurningWoundRien].name
   kontekst: identyfikator tagu w tekstach: `[BurningWoundRien]`
   limit: do 40 znaków
   EN: Sizzling Wound
   PL: Skwiercząca Rana
740. [Słowo kluczowe [BurningWoundRien] — opis] - 공격 레벨 -5, 방어 레벨 -5\n- 턴 시작 시 수치 1당, 화상 횟수 1, 출혈 횟수 1 증가\n- 수치 1당, 화상 또는 출혈을 부여하는 스킬(위력, 횟수, 특수 키워드 포함)로 받는 피해 +10%\n· 화상과 출혈 둘 다 부여 시, 대신 +15%\n- 최대 5
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BurningWoundRien].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -5, Defense Level -5\n- Turn Start: Gain +1 Burn Count and +1 Bleed Count for every Stack\n- For every Stack, take +10% damage from Skills that inflict Burn or Bleed (includes Potency, Count, and Unique variants)\n· If the Skill inflicts both Burn and Bleed, take +15% damage for every Stack instead\n- Max Stack: 5
   PL: - Poziom ataku -5, poziom obrony -5\n- Na początku tury za każdy punkt wartości licznik Oparzenia +1, licznik Krwawienia +1\n- Za każdy punkt wartości otrzymywane obrażenia od umiejętności nakładających Oparzenie lub Krwawienie (moc, licznik i specjalne słowa kluczowe) +10%\n· przy nakładaniu obu zamiast tego +15%\n- Maks. 5
741. [Słowo kluczowe [BurningWoundRien] — tekst klimatyczny] 그 검이 가까워지면 상처는 아물지 않고, 검결의 열로 타들어간 살점이 다시 익어간다.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BurningWoundRien].flavor
   limit: do 130 znaków
   EN: When in proximity of the sword, the wound unheals and the flesh that once cooled burns once again.
   PL: Gdy ten miecz się zbliża, rana się nie goi, a ciało spalone żarem sensu ostrza piecze się na nowo.
742. [Słowo kluczowe [Shin_Rien] — nazwa] 신(心) - 뤼엔
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Shin_Rien].name
   kontekst: identyfikator tagu w tekstach: `[Shin_Rien]`
   limit: do 40 znaków
   EN: Shin (心) - Rien
   PL: Shin - Rien
743. [Słowo kluczowe [Shin_Rien] — opis] - 턴 시작 시 잃은 체력에 비례하여,\n· 15%당 피해량 증가 1 얻음 (최대 5)\n· 40%당 공격 위력 증가 1 얻음 (최대 2)\n- 자신의 스킬로 얻는 호흡 위력 +1, 호흡 횟수 +1\n- 자신의 정신력이 대상보다 높으면, 정신력 차이 2당 피해량 +1% (최대 30%)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Shin_Rien].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Based on the missing HP on this unit...\n· Gain 1 Damage Up for every 15% missing HP (max 5)\n· Gain 1 Attack Power Up for every 40% missing HP (max 2)\n- Gain +1 more Poise Potency and Count from this unit's Skills\n- If this unit's SP is higher than the target's, deal +1% damage for every 2 SP difference (max 30%)
   PL: - Na początku tury, zależnie od utraconego HP:\n· za każde 15% zyskuje Wzrost Obrażeń 1 (maks. 5)\n· za każde 40% zyskuje Wzrost Mocy Ataku 1 (maks. 2)\n- Oddech zyskiwany z własnych umiejętności: moc +1, licznik +1\n- Jeśli własna Poczytalność jest wyższa niż u celu, obrażenia +1% za każde 2 punkty różnicy (maks. 30%)
744. [Słowo kluczowe [StackRienSpecialSkill] — nazwa] 대행 [헤르메스]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=StackRienSpecialSkill].name
   kontekst: identyfikator tagu w tekstach: `[StackRienSpecialSkill]`
   limit: do 40 znaków
   EN: Procuration [Hermes]
   PL: Pełnomocnictwo [Hermes]
745. [Słowo kluczowe [StackRienSpecialSkill] — opis] - 공격 스킬 사용 시, 1 얻음 (스킬별 1회, 동일한 스킬로 2 이상 획득 불가)\n- 턴 시작 시 수치가 9면, 강력한 스킬을 사용\n- 특정 스킬에서 소모
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=StackRienSpecialSkill].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 1 Stack when using an Attack Skill (once per Skill; does not gain Stack from the same Skill twice)\n- Turn Start: at 9 Stack, use a powerful Skill\n- Consumed when using a certain Skill
   PL: - Przy użyciu umiejętności ataku zyskuje 1 (1 raz na umiejętność, ta sama umiejętność nie daje 2 lub więcej)\n- Jeśli na początku tury wartość wynosi 9, używa potężnej umiejętności\n- Zużywane przez określone umiejętności
746. [Słowo kluczowe [StackRienSpecialSkill] — tekst klimatyczny] “신의 뜻에 따라.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=StackRienSpecialSkill].flavor
   limit: do 120 znaków
   EN: "As my god commands."
   PL: “Zgodnie z wolą boską.”
747. [Słowo kluczowe [RienWeapon01Hatchet] — nazwa] 손도끼로 갈비뼈를 찍어 내릴 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon01Hatchet].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon01Hatchet]`
   limit: do 70 znaków
   EN: When hacking through the ribs with a hatchet...
   PL: Gdy toporkiem trzeba rąbać żebra…
748. [Słowo kluczowe [RienWeapon01Hatchet] — opis] - 타격 피해를 입힘\n- 파괴되지 않고 적중 시, 호흡 2 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon01Hatchet].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- On Hit without Cracking, gain 2 Poise
   PL: - Zadaje obrażenia od Uderzenia\n- Przy trafieniu całą monetą zyskuje Oddech 2
749. [Słowo kluczowe [RienWeapon01Hatchet2phase] — nazwa] 손도끼로 갈비뼈를 찍어 내릴 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon01Hatchet2phase].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon01Hatchet2phase]`
   (powtórzenie elementu 747 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
750. [Słowo kluczowe [RienWeapon01Hatchet2phase] — opis] - 타격 피해를 입힘\n- 파괴되지 않고 적중 시, 호흡 2 얻음, 호흡 횟수 2 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon01Hatchet2phase].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- On Hit without Cracking, gain 2 Poise and +2 Poise Count
   PL: - Zadaje obrażenia od Uderzenia\n- Przy trafieniu całą monetą zyskuje Oddech 2 (licznik +2)
751. [Słowo kluczowe [RienWeapon01Hatchet2phase] — tekst klimatyczny] “이건 꽝에 가깝지만 포크보다는 낫지.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon01Hatchet2phase].flavor
   limit: do 120 znaków
   EN: "This is barely a weapon, but it's better than a fork."
   PL: “To właściwie pudło, ale i tak lepsze od widelca.”
752. [Słowo kluczowe [RienWeapon02Stiletto] — nazwa] 스틸레토로 허파를 꿰뚫을 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon02Stiletto].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon02Stiletto]`
   limit: do 70 znaków
   EN: When penetrating the lungs with a stiletto...
   PL: Gdy sztyletem trzeba przebić płuco…
753. [Słowo kluczowe [RienWeapon02Stiletto] — opis] - 관통 피해를 입힘\n- 파괴되지 않고 적중 시, 침잠 2 부여
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon02Stiletto].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- On Hit Without Cracking, inflict 2 Sinking
   PL: - Zadaje obrażenia od Przebicia\n- Przy trafieniu całą monetą nakłada Zatonięcie 2
754. [Słowo kluczowe [RienWeapon02Stiletto2phase] — nazwa] 스틸레토로 허파를 꿰뚫을 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon02Stiletto2phase].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon02Stiletto2phase]`
   (powtórzenie elementu 752 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
755. [Słowo kluczowe [RienWeapon02Stiletto2phase] — opis] - 관통 피해를 입힘\n- 파괴되지 않고 적중 시, 침잠 2 부여, 침잠 횟수 2 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon02Stiletto2phase].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- On Hit without Cracking, inflict 2 Sinking and +2 Sinking Count
   PL: - Zadaje obrażenia od Przebicia\n- Przy trafieniu całą monetą nakłada Zatonięcie 2 (licznik +2)
756. [Słowo kluczowe [RienWeapon02Stiletto2phase] — tekst klimatyczny] “횡으로 휘둘러야 하는 상황에 이게 나왔을 때는 식은땀이 나더구나. 나하고는 맞지 않아.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon02Stiletto2phase].flavor
   limit: do 230 znaków
   EN: "I couldn't help but feel a dreadful chill run down my back whenever I'm given this weapon when the situation calls for a horizontal swing. I find it hard to work with this."
   PL: “Kiedy wypadł w chwili, gdy trzeba było ciąć w poprzek, oblał mnie zimny pot. Nie pasuje do mnie.”
757. [Słowo kluczowe [RienWeapon03Greatsword] — nazwa] 바스타드 소드로 어깨와 머리를 짓이길 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon03Greatsword].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon03Greatsword]`
   limit: do 100 znaków
   EN: When cleaving through the shoulder and the skull with a bastard sword...
   PL: Gdy półtorakiem trzeba zmiażdżyć bark i głowę…
758. [Słowo kluczowe [RienWeapon03Greatsword] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시, 다음 턴에 공격 레벨 증가 1 얻음 (턴당 2회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon03Greatsword].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +5% damage\n- On Hit without Cracking, gain 1 Offense Level Up next turn (2 times per turn)
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +5%\n- Przy trafieniu całą monetą zyskuje na następną turę Wzrost Poziomu Ataku 1 (2 razy na turę)
759. [Słowo kluczowe [RienWeapon03Greatsword2phase] — nazwa] 바스타드 소드로 어깨와 머리를 짓이길 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon03Greatsword2phase].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon03Greatsword2phase]`
   (powtórzenie elementu 757 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
760. [Słowo kluczowe [RienWeapon03Greatsword2phase] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +7.5%\n- 파괴되지 않고 적중 시, 다음 턴까지 공격 레벨 증가 1 얻음 (턴당 2회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon03Greatsword2phase].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +7.5% damage\n- On Hit without Cracking, gain 1 Offense Level Up until next turn (2 times per turn)
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +7,5%\n- Przy trafieniu całą monetą zyskuje do następnej tury Wzrost Poziomu Ataku 1 (2 razy na turę)
761. [Słowo kluczowe [RienWeapon03Greatsword2phase] — tekst klimatyczny] “이 검은 무난하지만, 너무 무난해서 아쉬울 때가 있지. 그래도 기본기를 갖췄다면 충분히 쓸 만하단다.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon03Greatsword2phase].flavor
   limit: do 240 znaków
   EN: "This sword, it's... passable, but that quality in and of itself leaves a lot to be desired. Nevertheless, it can still be a trusty weapon as long as your fundamental skills are solid."
   PL: “Ten miecz jest przyzwoity, ale przez tę przyzwoitość czasem czegoś brakuje. Jeśli jednak ma się podstawy, całkiem wystarczy.”
762. [Słowo kluczowe [RienWeapon04Rapier] — nazwa] 레이피어로 몸에 10개 이상의 구멍을 내야할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon04Rapier].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon04Rapier]`
   limit: do 80 znaków
   EN: When punching 10 or more holes in the torso with a rapier...
   PL: Gdy rapierem trzeba zrobić w ciele co najmniej 10 dziur…
763. [Słowo kluczowe [RienWeapon04Rapier] — opis] - 관통 피해를 입힘\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시, 다음 턴에 방어 레벨 감소 1 부여 (턴당 2회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon04Rapier].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- This Coin deals +5% damage\n- On Hit without Cracking, inflict 1 Defense Level Down next turn (2 times per turn)
   PL: - Zadaje obrażenia od Przebicia\n- Obrażenia tej monety +5%\n- Przy trafieniu całą monetą nakłada na następną turę Spadek Poziomu Obrony 1 (2 razy na turę)
764. [Słowo kluczowe [RienWeapon04Rapier2phase] — nazwa] 레이피어로 몸에 10개 이상의 구멍을 내야할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon04Rapier2phase].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon04Rapier2phase]`
   (powtórzenie elementu 762 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
765. [Słowo kluczowe [RienWeapon04Rapier2phase] — opis] - 관통 피해를 입힘\n- 해당 코인의 피해량 +7.5%\n- 파괴되지 않고 적중 시, 다음 턴까지 방어 레벨 감소 1 부여 (턴당 2회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon04Rapier2phase].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- This Coin deals +7.5% damage\n- On Hit without Cracking, inflict 1 Defense Level Down until next turn (2 times per turn)
   PL: - Zadaje obrażenia od Przebicia\n- Obrażenia tej monety +7,5%\n- Przy trafieniu całą monetą nakłada do następnej tury Spadek Poziomu Obrony 1 (2 razy na turę)
766. [Słowo kluczowe [RienWeapon04Rapier2phase] — tekst klimatyczny] “스틸레토보다 예리하고 긴 무기지. 나는 기교를 좋아해서, 레이피어도 좋아한단다.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon04Rapier2phase].flavor
   limit: do 180 znaków
   EN: "A weapon longer and sharper than the stiletto. I enjoy the rapier as well, as it lends itself quite well to more dexterous techniques."
   PL: “Broń ostrzejsza i dłuższa niż sztylet. Lubię finezję, więc rapier też lubię.”
767. [Słowo kluczowe [RienWeapon05Sledgehammer] — nazwa] 망치로 뒤통수를 으깨야 할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon05Sledgehammer]`
   limit: do 80 znaków
   EN: When caving in the back of the skull with a hammer...
   PL: Gdy młotem trzeba rozbić potylicę…
768. [Słowo kluczowe [RienWeapon05Sledgehammer] — opis] - 타격 피해를 입힘\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시, 3만큼 흐트러짐 피해
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- This Coin deals +5% damage\n- On Hit without Cracking, raise target's Stagger Threshold by 3
   PL: - Zadaje obrażenia od Uderzenia\n- Obrażenia tej monety +5%\n- Przy trafieniu całą monetą zadaje 3 pkt obrażeń przełamania
769. [Słowo kluczowe [RienWeapon05Sledgehammer2phase] — nazwa] 망치로 뒤통수를 으깨야 할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer2phase].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon05Sledgehammer2phase]`
   (powtórzenie elementu 767 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
770. [Słowo kluczowe [RienWeapon05Sledgehammer2phase] — opis] - 타격 피해를 입힘\n- 해당 코인의 피해량 +7.5%\n- 파괴되지 않고 적중 시, 5만큼 흐트러짐 피해
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer2phase].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- This Coin deals +7.5% damage\n- On Hit without Cracking, raise target's Stagger Threshold by 5
   PL: - Zadaje obrażenia od Uderzenia\n- Obrażenia tej monety +7,5%\n- Przy trafieniu całą monetą zadaje 5 pkt obrażeń przełamania
771. [Słowo kluczowe [RienWeapon05Sledgehammer2phase] — tekst klimatyczny] “단순하지만 확실하지. 손도끼처럼 애매하지 않아. 확실히 터트릴 수 있어.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer2phase].flavor
   limit: do 120 znaków
   EN: "Simple, but final. It's not a half-measure like a hatchet—it <i>will</i> crush whatever it hits."
   PL: “Prosty, ale pewny. Nie taki nijaki jak toporek. Rozsadza jak należy.”
772. [Słowo kluczowe [RienWeapon06Ultragreatsword] — nazwa] 커다란 검으로 몸통을 갈라야 할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon06Ultragreatsword].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon06Ultragreatsword]`
   limit: do 60 znaków
   EN: When rending the body with a greatsword...
   PL: Gdy wielkim mieczem trzeba rozpłatać tułów…
773. [Słowo kluczowe [RienWeapon06Ultragreatsword] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +10%\n- 파괴되지 않고 적중 시, 참격 취약 1 부여 (턴당 2회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon06Ultragreatsword].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +10% damage\n- On Hit without Cracking, inflict 1 Slash Fragility (2 times per turn)
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +10%\n- Przy trafieniu całą monetą nakłada Podatność na Cięcie 1 (2 razy na turę)
774. [Słowo kluczowe [RienWeapon06Ultragreatsword2phase] — nazwa] 커다란 검으로 몸통을 갈라야 할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon06Ultragreatsword2phase].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon06Ultragreatsword2phase]`
   limit: do 60 znaków
   EN: When rending the body with a great sword...
   PL: Gdy wielkim mieczem trzeba rozpłatać tułów…
775. [Słowo kluczowe [RienWeapon06Ultragreatsword2phase] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +15%\n- 파괴되지 않고 적중 시, 다음 턴까지 참격 취약 1 부여 (턴당 2회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon06Ultragreatsword2phase].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +15% damage\n- On Hit without Cracking, inflict 1 Slash Fragility until next turn (2 times per turn)
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +15%\n- Przy trafieniu całą monetą nakłada do następnej tury Podatność na Cięcie 1 (2 razy na turę)
776. [Słowo kluczowe [RienWeapon06Ultragreatsword2phase] — tekst klimatyczny] “이렇게 크고 무거운 검은 무엇보다 무게중심이 중요하단다.”\n“그리고 중량을 이용하는 게 좋지.”\n“5층 옥상에서 떨어지며 이걸로 1급 해결사를 암살했을 때가 생각나는구나.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon06Ultragreatsword2phase].flavor
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "When it comes to wielding blades of ponderous size and weight, such as this one, it is important to find your center of gravity."\n"And of course, don't forget to take advantage of its sheer mass."\n"I once jumped from the rooftop of a five-story building with this weapon and dropped on top of a Grade 1 Fixer's head, killing him instantly."
   PL: “W tak wielkim i ciężkim mieczu najważniejszy jest środek ciężkości.”\n“I dobrze jest wykorzystać masę.”\n“Przypomina mi się, jak spadając z dachu piątego piętra, zabiłem nim Fiksera 1. klasy.”
777. [Słowo kluczowe [RienWeapon07Lance] — nazwa] 랜스로 20인치의 구멍을 내야 할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon07Lance].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon07Lance]`
   limit: do 60 znaków
   EN: When boring a 20-inch hole with a lance...
   PL: Gdy lancą trzeba wybić 20-calową dziurę…
778. [Słowo kluczowe [RienWeapon07Lance] — opis] - 관통 피해를 입힘\n- 해당 코인의 피해량 +10%\n- 파괴되지 않고 적중 시, 관통 취약 1 부여 (턴당 2회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon07Lance].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- This Coin deals +10% damage\n- On Hit without Cracking, inflict 1 Pierce Fragility (2 times per turn)
   PL: - Zadaje obrażenia od Przebicia\n- Obrażenia tej monety +10%\n- Przy trafieniu całą monetą nakłada Podatność na Przebicie 1 (2 razy na turę)
779. [Słowo kluczowe [RienWeapon07Lance2phase] — nazwa] 랜스로 20인치의 구멍을 내야 할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon07Lance2phase].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon07Lance2phase]`
   (powtórzenie elementu 777 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
780. [Słowo kluczowe [RienWeapon07Lance2phase] — opis] - 관통 피해를 입힘\n- 해당 코인의 피해량 +15%\n- 파괴되지 않고 적중 시, 다음 턴까지 관통 취약 1 부여 (턴당 2회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon07Lance2phase].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- This Coin deals +15% damage\n- On Hit without Cracking, inflict 1 Pierce Fragility until next turn (2 times per turn)
   PL: - Zadaje obrażenia od Przebicia\n- Obrażenia tej monety +15%\n- Przy trafieniu całą monetą nakłada do następnej tury Podatność na Przebicie 1 (2 razy na turę)
781. [Słowo kluczowe [RienWeapon07Lance2phase] — tekst klimatyczny] “당첨인 무기야. 이 랜스에는 자체적인 가속 기능도 있어서 저 멀리서도 벽이나 가로막는 자들을 다 뚫어가며 목표까지 꿰뚫을 수 있지.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon07Lance2phase].flavor
   limit: do 290 znaków
   EN: "I'd consider this weapon a jackpot. This lance has a self-propelling property as well, which is what allows it to punch through the target—and anything that stands between us as well, whether that is a wall or a person."
   PL: “To wygrany los. Ta lanca ma własne przyspieszenie, więc nawet z daleka przebije ściany i wszystkich, którzy stoją na drodze, aż do celu.”
782. [Słowo kluczowe [RienWeapon08Chain] — nazwa] 채찍으로 살점을 만 갈래 떼어내야 할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon08Chain].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon08Chain]`
   limit: do 80 znaków
   EN: When ripping the flesh to ten thousand strips with a whip...
   PL: Gdy biczem trzeba poszarpać ciało na dziesięć tysięcy strzępów…
783. [Słowo kluczowe [RienWeapon08Chain] — opis] - 타격 피해를 입힘\n- 해당 코인의 피해량 +10%\n- 파괴되지 않고 적중 시, 타격 취약 1 부여 (턴당 2회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon08Chain].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- This Coin deals +10% damage\n- On Hit without Cracking, inflict 1 Blunt Fragility (2 times per turn)
   PL: - Zadaje obrażenia od Uderzenia\n- Obrażenia tej monety +10%\n- Przy trafieniu całą monetą nakłada Podatność na Uderzenie 1 (2 razy na turę)
784. [Słowo kluczowe [RienWeapon08Chain2phase] — nazwa] 채찍으로 살점을 만 갈래 떼어내야 할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon08Chain2phase].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon08Chain2phase]`
   (powtórzenie elementu 782 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
785. [Słowo kluczowe [RienWeapon08Chain2phase] — opis] - 타격 피해를 입힘\n- 해당 코인의 피해량 +15%\n- 파괴되지 않고 적중 시, 다음 턴까지 타격 취약 1 부여 (턴당 2회)
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon08Chain2phase].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- This Coin deals +15% damage\n- On Hit without Cracking, inflict 1 Blunt Fragility until next turn (2 times per turn)
   PL: - Zadaje obrażenia od Uderzenia\n- Obrażenia tej monety +15%\n- Przy trafieniu całą monetą nakłada do następnej tury Podatność na Uderzenie 1 (2 razy na turę)
786. [Słowo kluczowe [RienWeapon08Chain2phase] — tekst klimatyczny] “누군가에게는 꽝일 수 있겠지만… 나는 마음에 들어.”\n“이 채찍에 맞은 사람은 살점이 떨어져 피를 흘린단다. 그러다가 점점 고통과 탈진으로 허덕이지.”\n“점점 약해져 가는 모습을 볼 수 있는 게 좋아. 그리고 급할 때는 교살용으로도 쓸 수 있지.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon08Chain2phase].flavor
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "While some may equate this weapon to losing a lottery... I am quite fond of it."\n"When this whip cracks, it doesn't just make them bleed; it tears a strip off the target's flesh, and with it their resolve and energy."\n"I appreciate that it lets me observe the full process of how someone is deconstructed as they are weakened. Oh, and it can also be used to strangle in a pinch."
   PL: “Dla kogoś to może pudło… ale mnie się podoba.”\n“Od tego bicza odpada ciało i płynie krew. A potem człowiek coraz bardziej męczy się z bólu i wyczerpania.”\n“Lubię patrzeć, jak słabnie. A w nagłej potrzebie można nim też dusić.”
787. [Słowo kluczowe [RienWeapon09Scythe] — nazwa] 낫으로… 누군가처럼 공간을 따라 베어내야 할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon09Scythe].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon09Scythe]`
   limit: do 110 znaków
   EN: When lacerating through space itself with a scythe, like a certain someone...
   PL: Gdy kosą… trzeba ciąć wzdłuż samej przestrzeni, jak pewna osoba…
788. [Słowo kluczowe [RienWeapon09Scythe] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +20%\n- 파괴되지 않고 적중 시, 반드시 크리티컬로 적중
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon09Scythe].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +20% damage\n- On Hit without Cracking, it hits a guaranteed Crit
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +20%\n- Przy trafieniu całą monetą zawsze trafia krytycznie
789. [Słowo kluczowe [RienWeapon09Scythe2phase] — nazwa] 낫으로… 누군가처럼 공간을 따라 베어내야 할 때는…
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon09Scythe2phase].name
   kontekst: identyfikator tagu w tekstach: `[RienWeapon09Scythe2phase]`
   (powtórzenie elementu 787 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
790. [Słowo kluczowe [RienWeapon09Scythe2phase] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +30%\n- 파괴되지 않고 적중 시, 반드시 크리티컬로 적중
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon09Scythe2phase].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +30% damage\n- On Hit without Cracking, it hits a guaranteed Crit
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +30%\n- Przy trafieniu całą monetą zawsze trafia krytycznie
791. [Słowo kluczowe [RienWeapon09Scythe2phase] — tekst klimatyczny] “낫은… 너무나 난해했지만, 푸른잔향이 싸우는 모습을 보니 감이 오더구나.”\n“그 후로도 한동안 지령이 내게 낫만을 쓰게 해서 어떤 무기보다 이 낫을 잘 다루고 좋아한단다.”\n“그리고 가장 잘 벨 수도 있지. 공간을 베는 기술에는 여러 가지가 있지만… 음. 이건 나중에 들려주는 게 좋겠어.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RienWeapon09Scythe2phase].flavor
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "The scythe... I could not for the life of me understand how to use this weapon until I saw that Blue Reverberation wield his own."\n"Even after I had observed him, the Prescript continued to give me no other weapons than the scythe for a while. Eventually, it became my favorite, most familiar, and sharpest weapon."\n"This weapon also cuts the best out of them all. While there are many techniques to cut through space itself— Hm. Perhaps this story is best saved for another time."
   PL: “Kosa… była o wiele za trudna, ale zobaczyłem, jak walczy Błękitny Pogłos, i załapałem.”\n“Potem Nakaz przez jakiś czas kazał mi używać wyłącznie kosy, więc władam nią lepiej niż czymkolwiek i ją lubię.”\n“No i tnie najlepiej. Technik cięcia przestrzeni jest kilka, ale… hm. O tym lepiej opowiem później.”
792. [Słowo kluczowe [Ryoshu_RienBattle_1Phase] — nazwa] 케츠엔 [けつえん]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_1Phase].name
   kontekst: identyfikator tagu w tekstach: `[Ryoshu_RienBattle_1Phase]`
   limit: do 40 znaków
   EN: Ketsuen [けつえん]
   PL: Ketsuen
793. [Słowo kluczowe [Ryoshu_RienBattle_1Phase] — opis] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 료슈의 체력이 1 미만으로 내려가지 않음\n- 합 위력 +1, 공격 적중 시 피해량 +10%\n- 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 3개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_1Phase].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ryōshū's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Clash Power +1; On Hit, deal +10% damage\n- On Clash Win, gain 1 E.G.O resource for each of the 3 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 1 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeśli w tej walce żyje co najmniej 1 inny sojusznik, HP Ryōshū nie spada poniżej 1\n- Siła starcia +1, obrażenia przy trafieniu +10%\n- Po wygranym starciu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1 (bez limitu na walkę)\n- Nie może się wycofać
794. [Słowo kluczowe [Ryoshu_RienBattle_1Phase] — tekst klimatyczny] 천살성도 - 아라야시키를 제어하기 위해서 만들어진 료슈만의 검집. 꺼지지 않는 불 속에서 단조된 아라야의 E.G.O.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_1Phase].flavor
   limit: do 190 znaków
   EN: Ryōshū's one and only scabbard, created to control the Tiansha Star's Blade - Arayashiki. This is Araya's E.G.O, forged in the eternal flame.
   PL: Pochwa stworzona dla samej Ryōshū, by okiełznać Miecz Gwiazdy Rzezi Niebios - Arayashiki. E.G.O Arai wykute w niegasnącym ogniu.
795. [Słowo kluczowe [Ryoshu_RienBattle_2Phase] — nazwa] 렌케츠엔 [れんけつえん]
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_2Phase].name
   kontekst: identyfikator tagu w tekstach: `[Ryoshu_RienBattle_2Phase]`
   limit: do 40 znaków
   EN: Renketsuen [れんけつえん]
   PL: Renketsuen
796. [Słowo kluczowe [Ryoshu_RienBattle_2Phase] — opis] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 료슈의 체력이 1 미만으로 내려가지 않음\n- 합 위력 +2, 공격 적중 시 피해량 +25%\n- 대상의 이글거리는 상처 1당\n· 공격 레벨 +1, 방어 레벨 +1\n· 공격 적중 시 피해량 +5% (최대 25%), 기본 E.G.O 스킬을 사용했으면 대신 피해량 +50% (최대 250%)\n- 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 3개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_2Phase].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ryōshū's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Clash Power +2; On Hit, deal +25% damage\n- For every Sizzling Wound Stack on target:\n· Offense Level +1, Defense Level +1\n· Deal +5% damage On Hit (max 25%); if this unit used a Base E.G.O Skill, deal +50% damage per Stack instead (max 250%)\n- On Clash Win, gain 1 E.G.O resource for each of the 3 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 1 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeśli w tej walce żyje co najmniej 1 inny sojusznik, HP Ryōshū nie spada poniżej 1\n- Siła starcia +2, obrażenia przy trafieniu +25%\n- Za każdy punkt efektu Skwiercząca Rana celu:\n· poziom ataku +1, poziom obrony +1\n· obrażenia przy trafieniu +5% (maks. 25%), a przy podstawowej umiejętności E.G.O zamiast tego +50% (maks. 250%)\n- Po wygranym starciu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1 (bez limitu na walkę)\n- Nie może się wycofać
797. [Słowo kluczowe [Ryoshu_RienBattle_2Phase] — tekst klimatyczny] 희미한 자아만이 남아있는 역설적인 E.G.O.\n오직 상대를 위하는 것처럼 보이더라도, 이는 절대적인 이타성이 아니다.\n타인의 삶이 가진 의미를 자신의 삶보다 우선 시하기 위해서는 절대적인 이기심이 필요하다.\n\n“엄마가 나를 잊지 않았으면 좋겠지만, 이대로 엄마를 잃는 게 나는 더 싫어.”\n“그러니까 나를 먼저 잊고, 자신을 더 소중히 해.”
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_2Phase].flavor
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An E.G.O of paradoxical existence, for its ego is faint.\nDo not equate what appears to be utter devotion toward someone else with absolute altruism.\nOne must possess absolute egoism to put the significance of another's life before one's own.\n\n"I don't want mommy to forget about me, but... more than that, I don't wanna lose her."\n"So forget me for now, and take care of yourself."
   PL: Paradoksalne E.G.O, w którym została tylko nikła jaźń.\nChoćby wyglądało na oddane wyłącznie drugiej osobie, nie jest to bezwzględny altruizm.\nBy sens cudzego życia postawić ponad własnym, trzeba bezwzględnego egoizmu.\n\n“Chciałabym, żeby mama mnie nie zapomniała, ale jeszcze bardziej nie chcę jej tak stracić.”\n“Więc najpierw zapomnij o mnie i zadbaj bardziej o siebie.”
798. [Słowo kluczowe [PainfulScar_Panic] — nazwa] 모조된 아비
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=PainfulScar_Panic].name
   kontekst: identyfikator tagu w tekstach: `[PainfulScar_Panic]`
   limit: do 40 znaków
   EN: Imitation of a Father
   PL: Imitacja Ojca
799. [Słowo kluczowe [PainfulScar_Panic] — opis] - 패닉\n- 턴 시작 시, 화상 5, 화상 횟수 3, 출혈 5, 출혈 횟수 3 얻음\n- 수감자 료슈에게 받는 피해량 +20%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=PainfulScar_Panic].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 5 Burn, +3 Burn Count, 5 Bleed, and +3 Bleed Count\n- Take +20% damage from Sinner Ryōshū
   PL: - Panika\n- Na początku tury zyskuje Oparzenie 5 (licznik +3), Krwawienie 5 (licznik +3)\n- Obrażenia otrzymywane od Grzesznicy Ryōshū +20%
800. [Słowo kluczowe [PainfulScar_LowMorale] — nazwa] 모조된 아비
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=PainfulScar_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[PainfulScar_LowMorale]`
   (powtórzenie elementu 798 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
801. [Słowo kluczowe [PainfulScar_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 화상 5, 출혈 5 얻음\n- 수감자 료슈에게 받는 피해량 +10%
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=PainfulScar_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 5 Burn and 5 Bleed\n- Take +10% damage from Sinner Ryōshū
   PL: - Niskie morale\n- Na początku tury zyskuje Oparzenie 5, Krwawienie 5\n- Obrażenia otrzymywane od Grzesznicy Ryōshū +10%
802. [Słowo kluczowe [BlackNightmare] — nazwa] 지령 탐닉
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BlackNightmare].name
   kontekst: identyfikator tagu w tekstach: `[BlackNightmare]`
   limit: do 40 znaków
   EN: Indulgence in Prescripts
   PL: Pogrążenie w Nakazach
803. [Słowo kluczowe [BlackNightmare] — opis] - 부여하는 침잠 위력과 횟수 +2\n- 턴 종료 시, 사라지고 (이번 턴에 합 패배한 스킬 수 x 5)만큼 카르마 얻음
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BlackNightmare].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Inflict +2 more Sinking Potency and Count\n- Expires at Turn End; then, gain (number of Skills that lost a Clash this turn x 5) Karmic Consequence
   PL: - Moc i licznik nakładanego Zatonięcia +2\n- Na koniec tury znika, a postać zyskuje Karmę równą (liczba umiejętności, których starcie przegrano w tej turze, x 5)
804. [Słowo kluczowe [BlackNightmare] — tekst klimatyczny] 겉으로는 기꺼이 지령을 수행하는 듯 보이나, 그 이면에는 지령에 대한 원망 또한 엿보인다.\n그러나 모든 고통과 쾌락을 지령이라는 가면을 쓰고 행할 수 있었기에, 그 본망은 지령에 대한 감사함으로 귀결된다.
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=BlackNightmare].flavor
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The acceptance of the Prescripts is apparent in his execution of them; yet, on the other side of the mask, one may glimpse a hint of resentment for them.\nHowever, as he could indulge in all the suffering and pleasures of the world behind the mask of "Prescripts," his true immanent yearning is concluded by that of gratitude.
   PL: Na zewnątrz zdaje się chętnie wypełniać Nakazy, lecz pod spodem widać też żal do nich.\nA jednak cały ból i rozkosz mogła zadawać w masce Nakazu, więc prawdziwe pragnienie sprowadza się do wdzięczności wobec niego.
805. [Słowo kluczowe [RyoshuParrySojiWe] — nazwa] 붉은 실
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiWe].name
   kontekst: identyfikator tagu w tekstach: `[RyoshuParrySojiWe]`
   limit: do 40 znaków
   EN: Red String
   PL: Czerwona Nić
806. [Słowo kluczowe [RyoshuParrySojiWe] — opis] - 스킬 슬롯 수 +3\n소지 아비에게 가하는 피해량 +50%\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiWe].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +3\n- Deal +50% damage to The Pinky Nursefather\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Sloty umiejętności +3\nObrażenia zadawane Ojcu Małego Palca +50%\n- W tej walce przy użyciu własnej umiejętności: zasób E.G.O jej typu +1, losowy najmniej zgromadzony zasób E.G.O +1 (2 razy na turę)\n- Nie może się wycofać
807. [Słowo kluczowe [RyoshuParrySojiWe] — tekst klimatyczny] ‘이 가느다란 실 하나만이 너와 나를 이어주고 있다면, 나는 온 힘을 다해 이 실을 놓지 않을 거다.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiWe].flavor
   limit: do 140 znaków
   EN: 'If this single thread is the only thing that connects you and me, I will cling to it with all my being.'
   PL: ‘Jeśli tylko ta cienka nić łączy ciebie i mnie, ze wszystkich sił jej nie wypuszczę.’
808. [Słowo kluczowe [RyoshuParrySojiThey] — nazwa] 붉은 실
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiThey].name
   kontekst: identyfikator tagu w tekstach: `[RyoshuParrySojiThey]`
   (powtórzenie elementu 805 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
809. [Słowo kluczowe [RyoshuParrySojiThey] — opis] - 모든 스킬 코인이 파괴 불가 코인으로 변경됨\n- 최종 위력 +4
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiThey].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Converts all Skill Coins into Unbreakable Coins\n- Final Power +4
   PL: - Wszystkie monety umiejętności stają się Niezniszczalnymi Monetami\n- Moc końcowa +4
810. [Słowo kluczowe [RyoshuParrySojiThey] — tekst klimatyczny] ‘당신과 나는 이 실 때문에 결국 만나. 피하고 싶어도 계속 마주하게 돼. 이 실은 도무지 끊어지질 않아.’
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParrySojiThey].flavor
   limit: do 160 znaków
   EN: 'Escape as we might, this stubborn thread will force us to cross paths still. It refuses to break, no matter what I do...'
   PL: ‘Przez tę nić ty i ja w końcu się spotkamy. Choćby chciało się tego uniknąć, wciąż stajemy naprzeciw siebie. Ta nić w żaden sposób nie chce pęknąć.’
811. [Słowo kluczowe [CriticalDamageUp] — nazwa] 크리티컬 피해량 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=CriticalDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[CriticalDamageUp]`
   limit: do 40 znaków
   EN: Crit DMG Up
   PL: Wzrost Obrażeń Krytycznych
812. [Słowo kluczowe [CriticalDamageUp] — opis] 한 턴 동안 스킬로 가하는 크리티컬 피해량이 수치당 10% 증가
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=CriticalDamageUp].desc
   limit: do 120 znaków
   EN: For this turn: Deal +10% damage on Critical Hit for every Stack
   PL: Przez 1 turę obrażenia krytyczne umiejętności rosną o 10% za każdy punkt wartości
813. [Słowo kluczowe [KAA1C9ActivateEffect] — nazwa] K사 앰플 사용
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=KAA1C9ActivateEffect].name
   kontekst: identyfikator tagu w tekstach: `[KAA1C9ActivateEffect]`
   limit: do 40 znaków
   EN: K Corp. Ampule Used
   PL: Użyta Ampułka K Corp.
814. [Słowo kluczowe [KAA1C9ActivateEffect] — opis] 사용된 K사 앰플
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=KAA1C9ActivateEffect].desc
   limit: do 120 znaków
   EN: Used K Corp. Ampule
   PL: Zużyta ampułka K Corp.
815. [Słowo kluczowe [RyoshuParryIndexFingerWe] — nazwa] 붉은 실
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParryIndexFingerWe].name
   kontekst: identyfikator tagu w tekstach: `[RyoshuParryIndexFingerWe]`
   (powtórzenie elementu 805 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
816. [Słowo kluczowe [RyoshuParryIndexFingerThey] — nazwa] 붉은 실
   źródło: BattleKeywords-a1c9p3.json :: dataList[id=RyoshuParryIndexFingerThey].name
   kontekst: identyfikator tagu w tekstach: `[RyoshuParryIndexFingerThey]`
   (powtórzenie elementu 805 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Słowa kluczowe bitwy — BattleKeywords-cultivation
- plik gry: `BattleKeywords-cultivation.json` (opisy wyświetlane w dymkach pomocy podczas walki)

817. [Słowo kluczowe [LegStrengthHorse] — nazwa] 각력【오】
   źródło: BattleKeywords-cultivation.json :: dataList[id=LegStrengthHorse].name
   kontekst: identyfikator tagu w tekstach: `[LegStrengthHorse]`
   limit: do 40 znaków
   EN: Strider【Wu】
   PL: Siła Nóg [Wu]
818. [Słowo kluczowe [LegStrengthHorse] — opis] - 최댓값: 3\n- 턴 종료 시 다음 턴에 신속 2, 방어 레벨 증가를 (수치 x 2)만큼 얻음\n- 스킬 적중시 진동 위력을 수치만큼 추가로 부여 (턴 당 최대 6)
   źródło: BattleKeywords-cultivation.json :: dataList[id=LegStrengthHorse].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn End: gain 2 Haste and (Stack x 2) Defense Level Up next turn\n- On Hit with a Skill, inflict additional Tremor Potency equal to Stack (max 6 per turn)
   PL: - Maks. wartość: 3\n- Na koniec tury zyskuje na następną turę Przyspieszenie 2 i Wzrost Poziomu Obrony (wartość x 2)\n- Przy trafieniu umiejętnością dodatkowo nakłada Drżenie o mocy równej wartości (maks. 6 na turę)
819. [Słowo kluczowe [ConcussionWei] — nazwa] 뇌진탕
   źródło: BattleKeywords-cultivation.json :: dataList[id=ConcussionWei].name
   kontekst: identyfikator tagu w tekstach: `[ConcussionWei]`
   limit: do 40 znaków
   EN: Concussion
   PL: Wstrząs Mózgu
820. [Słowo kluczowe [ConcussionWei] — opis] - 최댓값: 3\n- 피격 시 피해량을 수치 당 30% 추가로 받음 (최대 90%)\n- 이 효과가 있는 동안 파열 피해와 진동 폭발로 인한 흐트러짐 손상을 1.5배로 받음. (소수점 버림)\n- 최대 수치에 도달했다면 턴 종료시 전부 소모되고 다음 턴 강제 흐트러짐
   źródło: BattleKeywords-cultivation.json :: dataList[id=ConcussionWei].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- When hit, take +30% damage for every Stack (max 90%)\n- Multiply the amount of Stagger Threshold raised by Tremor Burst and Rupture damage dealt against this unit by 1.5 (rounded down)\n- At max Stack, consume all of it at Turn End and enter forced Stagger state next turn
   PL: - Maks. wartość: 3\n- Po przyjęciu ciosu obrażenia +30% za każdy punkt wartości (maks. 90%)\n- Dopóki trwa ten efekt, obrażenia od Rozerwania i obrażenia przełamania od Wybuchu Drżenia x1,5. (z zaokrągleniem w dół)\n- Po osiągnięciu maks. wartości na koniec tury cały efekt zostaje zużyty, a w następnej turze wymuszone przełamanie
821. [Słowo kluczowe [SweptAwayWei] — nazwa] 휩쓸림
   źródło: BattleKeywords-cultivation.json :: dataList[id=SweptAwayWei].name
   kontekst: identyfikator tagu w tekstach: `[SweptAwayWei]`
   limit: do 40 znaków
   EN: Galestruck
   PL: Porwanie Wichrem
822. [Słowo kluczowe [SweptAwayWei] — opis] - 최댓값: 10\n- 진동 폭발로 인한 흐트러짐 손상을 2배로 받음.\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-cultivation.json :: dataList[id=SweptAwayWei].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Double the amount of Stagger Threshold raised on this unit due to Tremor Burst\n- Reduced by 1 at Turn End
   PL: - Maks. wartość: 10\n- Obrażenia przełamania od Wybuchu Drżenia x2.\n- Na koniec tury wartość -1
823. [Słowo kluczowe [ReboundWei] — nazwa] 반동
   źródło: BattleKeywords-cultivation.json :: dataList[id=ReboundWei].name
   kontekst: identyfikator tagu w tekstach: `[ReboundWei]`
   limit: do 40 znaków
   EN: Recoiling
   PL: Odrzut
824. [Słowo kluczowe [ReboundWei] — opis] - 최댓값: 5
   źródło: BattleKeywords-cultivation.json :: dataList[id=ReboundWei].desc
   limit: do 120 znaków
   EN: - Max Stack: 5
   PL: - Maks. wartość: 5
825. [Słowo kluczowe [ReboundWei] — tekst klimatyczny] 잘못된 대상에게 진동 폭발을 입힘으로 생긴 반동이다.
   źródło: BattleKeywords-cultivation.json :: dataList[id=ReboundWei].flavor
   limit: do 140 znaków
   EN: Triggered Tremor Burst against the wrong target. Every action has an equal and opposite reaction, after all.
   PL: Odrzut powstały po wywołaniu Wybuchu Drżenia u niewłaściwego celu.
826. [Słowo kluczowe [SipOfAlcoholJin] — nazwa] 한 모금(眞)
   źródło: BattleKeywords-cultivation.json :: dataList[id=SipOfAlcoholJin].name
   kontekst: identyfikator tagu w tekstach: `[SipOfAlcoholJin]`
   limit: do 40 znaków
   EN: Swig (眞)
   PL: Łyk (Prawdziwy)
827. [Słowo kluczowe [SipOfAlcoholJin] — opis] - 최대값: 5\n- 턴 종료 시 다음 턴에 (수치 x 2) 만큼 호흡 위력 획득\n- 턴 종료 시 다음 턴에 (수치 / 2) 만큼 신속 획득 (소수점 버림)\n- 턴 종료 시 수치가 3 이상이면, 전체 체력의 1.5%만큼 회복 (본체, 부위)
   źródło: BattleKeywords-cultivation.json :: dataList[id=SipOfAlcoholJin].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn End: gain (Stack x 2) Poise Potency next turn\n- Turn End: gain (Stack / 2) Haste next turn (rounded down)\n- Turn End: at 3+ Stack, heal 1.5% HP (both Core & Part)
   PL: - Maks. wartość: 5\n- Na koniec tury na następną turę: moc Oddechu (wartość x 2)\n- Na koniec tury na następną turę: Przyspieszenie (wartość / 2) (w dół)\n- Przy wartości 3+ na koniec tury odzyskuje 1,5% całego HP (Korpus, części)
828. [Słowo kluczowe [DrunkBlood] — nazwa] 혈주(血注)
   źródło: BattleKeywords-cultivation.json :: dataList[id=DrunkBlood].name
   kontekst: identyfikator tagu w tekstach: `[DrunkBlood]`
   limit: do 40 znaków
   EN: Bloodpour (血注)
   PL: Wlew Krwi
829. [Słowo kluczowe [DrunkBlood] — opis] - 최댓값: 5\n- 특수 출혈\n- 공격 스킬의 코인 판정 시, 수치만큼 고정 체력 피해를 받음
   źródło: BattleKeywords-cultivation.json :: dataList[id=DrunkBlood].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Unique Bleed\n- When tossing an attack Coin, take fixed damage by the effect’s Stack.
   PL: - Maks. wartość: 5\n- Specjalne Krwawienie\n- Przy rzucie monetą umiejętności ataku otrzymuje stałe obrażenia HP równe wartości
830. [Słowo kluczowe [DrunkAwakening] — nazwa] 정신 각성
   źródło: BattleKeywords-cultivation.json :: dataList[id=DrunkAwakening].name
   kontekst: identyfikator tagu w tekstach: `[DrunkAwakening]`
   limit: do 40 znaków
   EN: Mental Awakening
   PL: Przebudzenie Umysłu
831. [Słowo kluczowe [DrunkAwakening] — opis] - 최댓값: 1\n- 이 효과를 지니는 동안 최종 위력 4 증가, 받는 피해량 30% 증가\n- 출혈 위력 부여 코인 적중 시 추가로 출혈을 2 부여함 (턴 당 최대 10)\n- 자신에게 호흡이 있으면 크리티컬 피해량 +50%
   źródło: BattleKeywords-cultivation.json :: dataList[id=DrunkAwakening].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- As long as this unit has this effect, gain 4 Final Power and take +30% damage\n- On Hit with a Coin that inflicts Bleed Potency: inflict +2 more Bleed On Hit (max 10 per turn)\n- If this unit has Poise, deal +50% damage
   PL: - Maks. wartość: 1\n- Dopóki trwa ten efekt: moc końcowa +4, otrzymywane obrażenia +30%\n- Przy trafieniu monetą nakładającą Krwawienie dodatkowo nakłada Krwawienie 2 (maks. 10 na turę)\n- Jeśli ma Oddech, obrażenia krytyczne +50%
832. [Słowo kluczowe [RunawayHorseWei_LowMorale] — nazwa] 고삐 풀린 말
   źródło: BattleKeywords-cultivation.json :: dataList[id=RunawayHorseWei_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[RunawayHorseWei_LowMorale]`
   limit: do 40 znaków
   EN: Unbridled Steed
   PL: Rozpętany Koń
833. [Słowo kluczowe [RunawayHorseWei_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 공격 레벨 증가 2, 취약 1을 얻음
   źródło: BattleKeywords-cultivation.json :: dataList[id=RunawayHorseWei_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 2 Offense Level Up and 1 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Poziomu Ataku 2, Podatność 1
834. [Słowo kluczowe [RunawayHorseWei_Panic] — nazwa] 고삐 풀린 말
   źródło: BattleKeywords-cultivation.json :: dataList[id=RunawayHorseWei_Panic].name
   kontekst: identyfikator tagu w tekstach: `[RunawayHorseWei_Panic]`
   (powtórzenie elementu 832 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
835. [Słowo kluczowe [RunawayHorseWei_Panic] — opis] - 패닉\n- 턴 시작 시, 최대 속도 1 증가, 공격 레벨 증가 2, 취약 2를 얻음
   źródło: BattleKeywords-cultivation.json :: dataList[id=RunawayHorseWei_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 1 Max Speed, 2 Offense Level Up, and 2 Fragile
   PL: - Panika\n- Na początku tury maks. szybkość +1, zyskuje Wzrost Poziomu Ataku 2, Podatność 2
836. [Słowo kluczowe [DrunkDrifter_LowMorale] — nazwa] 취수야객
   źródło: BattleKeywords-cultivation.json :: dataList[id=DrunkDrifter_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[DrunkDrifter_LowMorale]`
   limit: do 50 znaków
   EN: Night Drifter of the Drunken Palm
   PL: Nocny Wędrowiec Pijanej Dłoni
837. [Słowo kluczowe [DrunkDrifter_LowMorale] — opis] - 사기 저하\n- 가시춘에 의한 받는 피해량 +10%, 반격으로 주는 피해량 +30%
   źródło: BattleKeywords-cultivation.json :: dataList[id=DrunkDrifter_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Take +10% damage from Jia Xichun; deal +30% damage with Counterattacks
   PL: - Niskie morale\n- Obrażenia otrzymywane od Jia Xichun +10%, obrażenia zadawane Kontrą +30%
838. [Słowo kluczowe [DrunkDrifter_Panic] — nazwa] 취수야객
   źródło: BattleKeywords-cultivation.json :: dataList[id=DrunkDrifter_Panic].name
   kontekst: identyfikator tagu w tekstach: `[DrunkDrifter_Panic]`
   (powtórzenie elementu 836 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
839. [Słowo kluczowe [DrunkDrifter_Panic] — opis] - 패닉\n- 최종 위력 1 증가, 가시춘에 의한 받는 피해량 +20%, 반격으로 주는 피해량 +50%
   źródło: BattleKeywords-cultivation.json :: dataList[id=DrunkDrifter_Panic].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Final Power +1; take +20% damage from Jia Xichun; deal +50% damage with Counterattacks
   PL: - Panika\n- Moc końcowa +1, obrażenia otrzymywane od Jia Xichun +20%, obrażenia zadawane Kontrą +50%
840. [Słowo kluczowe [DarkBeastSnake_LowMorale] — nazwa] 암완
   źródło: BattleKeywords-cultivation.json :: dataList[id=DarkBeastSnake_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[DarkBeastSnake_LowMorale]`
   limit: do 40 znaków
   EN: Shadow Arm
   PL: Ramię Mroku
841. [Słowo kluczowe [DarkBeastSnake_LowMorale] — opis] - 사기 저하\n- 합 위력 -1, 받는 피해량 -10%
   źródło: BattleKeywords-cultivation.json :: dataList[id=DarkBeastSnake_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Clash Power -1; take -10% damage
   PL: - Niskie morale\n- Siła starcia -1, otrzymywane obrażenia -10%
842. [Słowo kluczowe [DarkBeastSnake_Panic] — nazwa] 암완
   źródło: BattleKeywords-cultivation.json :: dataList[id=DarkBeastSnake_Panic].name
   kontekst: identyfikator tagu w tekstach: `[DarkBeastSnake_Panic]`
   (powtórzenie elementu 840 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
843. [Słowo kluczowe [DarkBeastSnake_Panic] — opis] - 패닉\n- 합 위력 -2, 받는 피해량 -20%
   źródło: BattleKeywords-cultivation.json :: dataList[id=DarkBeastSnake_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Clash Power -2; take -20% damage
   PL: - Panika\n- Siła starcia -2, otrzymywane obrażenia -20%
844. [Słowo kluczowe [NightDrifterGuilty] — nazwa] 미약한 죄책감
   źródło: BattleKeywords-cultivation.json :: dataList[id=NightDrifterGuilty].name
   kontekst: identyfikator tagu w tekstach: `[NightDrifterGuilty]`
   limit: do 40 znaków
   EN: Faint Guilt
   PL: Nikłe Poczucie Winy
845. [Słowo kluczowe [NightDrifterGuilty] — opis] - 공격 레벨 15 감소\n- 방어 레벨 15 감소
   źródło: BattleKeywords-cultivation.json :: dataList[id=NightDrifterGuilty].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -15\n- Defense Level -15
   PL: - Poziom ataku -15\n- Poziom obrony -15
846. [Słowo kluczowe [StudyStatSinclair] — nazwa] 알에서 나오기 위한 몸부림
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair].name
   kontekst: identyfikator tagu w tekstach: `[StudyStatSinclair]`
   limit: do 40 znaków
   EN: Thrashing to Hatch
   PL: Szamotanina u Wylotu Jaja
847. [Słowo kluczowe [StudyStatSinclair] — opis] - 수업으로 얻는 인/지/용의 합에 비례하여 효과 강화
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair].desc
   limit: do 120 znaków
   EN: - Enhance effects based on the sum of Zhi, Yong, and Ren gained from classes
   PL: Efekt rośnie proporcjonalnie do sumy Dobroci, Mądrości i Odwagi zdobytych na lekcjach
848. [Słowo kluczowe [StudyStatSinclair_A] — nazwa] 알에서 나오기 위한 몸부림 Ⅰ
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_A].name
   kontekst: identyfikator tagu w tekstach: `[StudyStatSinclair_A]`
   limit: do 40 znaków
   EN: Thrashing to Hatch Ⅰ
   PL: Szamotanina u Wylotu Jaja Ⅰ
849. [Słowo kluczowe [StudyStatSinclair_A] — opis] - 매 턴 정신력 3 회복\n- 속도 최소값, 최대값 1 증가\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_A].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 3 SP every turn\n- Gain 1 Min & Max Speed\n- Gain 2 Offense Levels\n- Gain 2 Defense Levels
   PL: - Co turę odzyskuje 3 pkt Poczytalności\n- Min. i maks. szybkość +1\n- Poziom ataku +2\n- Poziom obrony +2
850. [Słowo kluczowe [StudyStatSinclair_B] — nazwa] 알에서 나오기 위한 몸부림 ⅠⅠ
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_B].name
   kontekst: identyfikator tagu w tekstach: `[StudyStatSinclair_B]`
   limit: do 40 znaków
   EN: Thrashing to Hatch ⅠⅠ
   PL: Szamotanina u Wylotu Jaja ⅠⅠ
851. [Słowo kluczowe [StudyStatSinclair_B] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가,\n- 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_B].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 5 SP every turn\n- Gain 1 Min & Max Speed\n- Gain 1 Attack Power Up and 1 Protection every turn\n- Gain 2 Offense Levels\n- Gain 2 Defense Levels
   PL: - Co turę odzyskuje 5 pkt Poczytalności\n- Min. i maks. szybkość +1,\n- Co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Poziom ataku +2\n- Poziom obrony +2
852. [Słowo kluczowe [StudyStatSinclair_C] — nazwa] 알에서 나오기 위한 몸부림 ⅠⅠⅠ
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_C].name
   kontekst: identyfikator tagu w tekstach: `[StudyStatSinclair_C]`
   limit: do 40 znaków
   EN: Thrashing to Hatch ⅠⅠⅠ
   PL: Szamotanina u Wylotu Jaja ⅠⅠⅠ
853. [Słowo kluczowe [StudyStatSinclair_C] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 3 증가\n- 방어 레벨 3 증가
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_C].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 5 SP every turn\n- Gain 1 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Gain 3 Offense Levels\n- Gain 3 Defense Levels
   PL: - Co turę odzyskuje 5 pkt Poczytalności\n- Min. i maks. szybkość +1, co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Poziom ataku +3\n- Poziom obrony +3
854. [Słowo kluczowe [StudyStatSinclair_D] — nazwa] 알에서 나오기 위한 몸부림 ⅠⅤ
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_D].name
   kontekst: identyfikator tagu w tekstach: `[StudyStatSinclair_D]`
   limit: do 40 znaków
   EN: Thrashing to Hatch ⅠⅤ
   PL: Szamotanina u Wylotu Jaja ⅠⅤ
855. [Słowo kluczowe [StudyStatSinclair_D] — opis] - 매 턴 정신력 10 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 4 증가\n- 방어 레벨 4 증가
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_D].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 10 SP every turn\n- Gain 1 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Gain 4 Offense Levels\n- Gain 4 Defense Levels
   PL: - Co turę odzyskuje 10 pkt Poczytalności\n- Min. i maks. szybkość +1, co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Poziom ataku +4\n- Poziom obrony +4
856. [Słowo kluczowe [StudyStatSinclair_E] — nazwa] 알에서 나오기 위한 몸부림 Ⅴ
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_E].name
   kontekst: identyfikator tagu w tekstach: `[StudyStatSinclair_E]`
   limit: do 40 znaków
   EN: Thrashing to Hatch Ⅴ
   PL: Szamotanina u Wylotu Jaja Ⅴ
857. [Słowo kluczowe [StudyStatSinclair_E] — opis] - 매 턴 정신력 15 회복\n- 속도 최소값, 최대값 2 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 기본 스킬 코인 위력 1 증가\n- 공격 레벨 5 증가\n- 방어 레벨 5 증가
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudyStatSinclair_E].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 15 SP every turn\n- Gain 2 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Base Skills gain 1 Coin Power\n- Gain 5 Offense Levels\n- Gain 5 Defense Levels
   PL: - Co turę odzyskuje 15 pkt Poczytalności\n- Min. i maks. szybkość +2, co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Moc monety podstawowych umiejętności +1\n- Poziom ataku +5\n- Poziom obrony +5
858. [Słowo kluczowe [StudySignSinclair] — nazwa] 어느 표지
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudySignSinclair].name
   kontekst: identyfikator tagu w tekstach: `[StudySignSinclair]`
   limit: do 40 znaków
   EN: A Sign
   PL: Pewien Znak
859. [Słowo kluczowe [StudySignSinclair] — opis] - 다음 턴 정신력 30 회복\n- 턴 종료 시, 사라짐
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudySignSinclair].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 30 SP next turn\n- Turn End: Expires
   PL: - W następnej turze odzyskuje 30 pkt Poczytalności\n- Znika na koniec tury
860. [Słowo kluczowe [StudySignSinclair] — tekst klimatyczny] 태어나려는 자는 한 세계를 파괴해야만 한다.
   źródło: BattleKeywords-cultivation.json :: dataList[id=StudySignSinclair].flavor
   limit: do 120 znaków
   EN: One who seeks to be born must first destroy a world.
   PL: Kto chce się narodzić, musi zburzyć świat.
861. [Słowo kluczowe [CrazyWei] — nazwa] 광폭화
   źródło: BattleKeywords-cultivation.json :: dataList[id=CrazyWei].name
   kontekst: identyfikator tagu w tekstach: `[CrazyWei]`
   limit: do 40 znaków
   EN: Berserking
   PL: Rozjuszenie
862. [Słowo kluczowe [CrazyWei] — opis] - 공격 레벨 15 감소\n- 방어 레벨 15 감소\n\n- 턴 종료 시 각력【오】 버프로 방어 레벨을 얻지 않고, 공격 레벨 증가를 각력【오】 수치 만큼 얻음
   źródło: BattleKeywords-cultivation.json :: dataList[id=CrazyWei].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Lose 15 Offense Level\n- Lose 15 Defense Level\n\n- Turn End: does not gain Defense Level from Strider【Wu】; instead, gain Offense Level Up equal to Strider【Wu】 Stack
   PL: - Poziom ataku -15\n- Poziom obrony -15\n\n- Na koniec tury zamiast poziomu obrony ze wzmocnienia Siła Nóg [Wu] zyskuje Wzrost Poziomu Ataku równy jego wartości
863. [Słowo kluczowe [CrazyWei] — tekst klimatyczny] “…아가씨를 해하려는 모든 것들을… 짓밟아 죽이리…”
   źródło: BattleKeywords-cultivation.json :: dataList[id=CrazyWei].flavor
   limit: do 120 znaków
   EN: "I'll trample anyone who dares to hurt my lady... I'll trample them to death... "
   PL: “…Wszystko, co chce skrzywdzić panienkę… zdepczę i zabiję…”
864. [Słowo kluczowe [SnakePoisonJinWeak] — nazwa] 뱀 독
   źródło: BattleKeywords-cultivation.json :: dataList[id=SnakePoisonJinWeak].name
   kontekst: identyfikator tagu w tekstach: `[SnakePoisonJinWeak]`
   limit: do 40 znaków
   EN: Snake Venom
   PL: Jad Węża
865. [Słowo kluczowe [SnakePoisonJinWeak] — opis] - 공격 레벨 1 감소\n- 방어 레벨 1 감소
   źródło: BattleKeywords-cultivation.json :: dataList[id=SnakePoisonJinWeak].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -1\n- Defense Level -1
   PL: - Poziom ataku -1\n- Poziom obrony -1
866. [Słowo kluczowe [SnakePoisonJin] — nazwa] 퍼지는 뱀 독
   źródło: BattleKeywords-cultivation.json :: dataList[id=SnakePoisonJin].name
   kontekst: identyfikator tagu w tekstach: `[SnakePoisonJin]`
   limit: do 40 znaków
   EN: Spreading Snake Venom
   PL: Rozpełzający się Jad Węża
867. [Słowo kluczowe [SnakePoisonJin] — opis] - 공격 레벨 7 감소\n- 방어 레벨 7 감소\n합 진행 시 최대 체력의 1%만큼 피해를 받음
   źródło: BattleKeywords-cultivation.json :: dataList[id=SnakePoisonJin].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -7\n- Defense Level -7\nTake 1% HP damage with every Clash
   PL: - Poziom ataku -7\n- Poziom obrony -7\nW starciu otrzymuje obrażenia równe 1% maks. HP

## Słowa kluczowe bitwy — BattleKeywords-exme
- plik gry: `BattleKeywords-exme.json` (opisy wyświetlane w dymkach pomocy podczas walki)

868. [Słowo kluczowe [ScratchesHurt] — nazwa] 찢긴 상처
   źródło: BattleKeywords-exme.json :: dataList[id=ScratchesHurt].name
   kontekst: identyfikator tagu w tekstach: `[ScratchesHurt]`
   limit: do 40 znaków
   EN: Avulsion Wound
   PL: Rana Szarpana
869. [Słowo kluczowe [ScratchesHurt] — opis] - 최댓값: 3\n- 턴 시작 시 수치 1당, 출혈 2 얻음\n• 수치가 최댓값이면, 출혈 횟수 1 추가 증가\n- 턴 종료 시 다음 턴에 수치 만큼 속박 1 얻음\n• 수치가 최댓값이면, 다음 턴에 공격 위력 감소 1 추가 얻음\n- 이번 턴 동안 크리티컬 피해를 받지 않았다면, 턴 종료 시 1 감소
   źródło: BattleKeywords-exme.json :: dataList[id=ScratchesHurt].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn Start: Gain 2 Bleed for every Stack\n• At max Stack, gain +1 Bleed Count\n- Turn End: Gain Bind equal to Stack next turn\n• At Max Stack, gain 1 Attack Power Down as well next turn\n- Turn End: If this unit did not take any Critical Hit this turn, lose 1 Stack
   PL: - Maks. wartość: 3\n- Na początku tury za każdy punkt wartości zyskuje Krwawienie 2\n· przy maks. wartości dodatkowo licznik Krwawienia +1\n- Na koniec tury zyskuje na następną turę Spętanie 1 za każdy punkt wartości\n· przy maks. wartości też zyskuje Spadek Mocy Ataku 1\n- Bez obrażeń krytycznych w tej turze: na koniec wartość -1
870. [Słowo kluczowe [TiedRope] — nazwa] 포박
   źródło: BattleKeywords-exme.json :: dataList[id=TiedRope].name
   kontekst: identyfikator tagu w tekstach: `[TiedRope]`
   limit: do 40 znaków
   EN: Trussed
   PL: Więzy
871. [Słowo kluczowe [TiedRope] — opis] - 기본값: 3\n- 속도가 1로 고정됨\n- 기본 스킬의 코인 위력이 0으로 고정됨\n- 턴 종료 시 1 감소\n- 자신에게 효과를 부여한 대상의 ‘압송 채비’ 버프가 소멸하면, 해당 효과 함께 소멸
   źródło: BattleKeywords-exme.json :: dataList[id=TiedRope].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 3\n- Fix this unit's Speed to 1\n- Fix this unit's Base Skills' Coin Power to 0\n- Turn End: Lose 1 Stack\n- If the "Prisoner Transport Arrangements" buff on the inflicter expires, this effect expires as well
   PL: - Wartość bazowa: 3\n- Szybkość zostaje ustalona na 1\n- Moc monety podstawowych umiejętności zostaje ustalona na 0\n- Na koniec tury wartość -1\n- Gdy zniknie wzmocnienie ‘Przygotowania do Eskorty Więźnia’ nakładającego, ten efekt też znika
872. [Słowo kluczowe [TiedRope] — tekst klimatyczny] 아랫것이 아랫것을 잡아 위로 올린다.
   źródło: BattleKeywords-exme.json :: dataList[id=TiedRope].flavor
   limit: do 120 znaków
   EN: Look how the baseborn hunt the other baseborn to serve them up to the powers that be.
   PL: Podlejszy chwyta podlejszego i wynosi go na górę.
873. [Słowo kluczowe [TiedWithRope] — nazwa] 압송 채비
   źródło: BattleKeywords-exme.json :: dataList[id=TiedWithRope].name
   kontekst: identyfikator tagu w tekstach: `[TiedWithRope]`
   limit: do 50 znaków
   EN: Prisoner Transport Arrangements
   PL: Przygotowania do Eskorty Więźnia
874. [Słowo kluczowe [TiedWithRope] — opis] - 기본값: 1\n- 속도가 1로 고정됨\n- 자신이 대상에게 부여한 포박 효과가 소멸하거나, 자신(추노꾼)이 사망 혹은 흐트러짐 상태가 되면, 버프 소멸\n- 자신이 포박을 부여한 대상이 이번 턴에 사망한 경우, ‘압송 채비’ 버프 소멸
   źródło: BattleKeywords-exme.json :: dataList[id=TiedWithRope].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 1\n- Fix this unit's Speed to 1\n- If the Trussed effect this unit inflicted on target expires, or if this unit is defeated or Staggered, lose this effect\n- If the target this unit inflicted "Trussed" on is defeated this turn, lose the "Prisoner Transport Arrangements" effect
   PL: - Wartość bazowa: 1\n- Szybkość zostaje ustalona na 1\n- Gdy Więzy nałożone na cel znikną albo ta postać (Łowca zbiegów) zginie lub wpadnie w przełamanie, wzmocnienie znika\n- Jeśli cel z nałożonymi Więzami zginie w tej turze, wzmocnienie ‘Przygotowania do Eskorty Więźnia’ znika
875. [Słowo kluczowe [RegretSCorp] — nazwa] 지끈거리는 기억
   źródło: BattleKeywords-exme.json :: dataList[id=RegretSCorp].name
   kontekst: identyfikator tagu w tekstach: `[RegretSCorp]`
   limit: do 40 znaków
   EN: Headsplitting Memory
   PL: Rozsadzające Głowę Wspomnienie
876. [Słowo kluczowe [RegretSCorp] — opis] - 최댓값: 1\n- 턴 종료 시 다음 턴에 속박 1 얻음\n- 턴 종료 시 다음 턴에 (현재 턴 수 / 4)만큼 합 위력 증가 얻음 (소수점 버림, 최대 3)\n- 턴 종료 시 소멸
   źródło: BattleKeywords-exme.json :: dataList[id=RegretSCorp].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Turn End: Gain 1 Bind next turn\n- Turn End: Gain (current turn count / 4) Clash Power Up (rounded down, max 3)\n- Expires at Turn End
   PL: - Maks. wartość: 1\n- Na koniec tury na następną turę: Spętanie 1\n- Na koniec tury na następną turę: Wzrost Siły Starcia (tura / 4) (w dół, maks. 3)\n- Znika na koniec tury
877. [Słowo kluczowe [TakePicture] — nazwa] 정보 취득
   źródło: BattleKeywords-exme.json :: dataList[id=TakePicture].name
   kontekst: identyfikator tagu w tekstach: `[TakePicture]`
   limit: do 40 znaków
   EN: Intelligence Gathering
   PL: Zbieranie Informacji
878. [Słowo kluczowe [TakePicture] — opis] - 촬영된 스킬 등급과 동일한 등급의 스킬 사용 시 합 위력 -5\n(※수비 스킬, E.G.O 스킬은 별개로 구분)\n- 턴 종료 시 소멸
   źródło: BattleKeywords-exme.json :: dataList[id=TakePicture].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When using a Skill of identical rank to the Skill photographed, Clash Power -5\n(※ Defense Skills and E.G.O Skills are counted separately)\n- Expires at Turn End
   PL: - Przy użyciu umiejętności tej samej rangi co sfotografowana: siła starcia -5\n(※Umiejętności obronne i E.G.O liczone są osobno)\n- Znika na koniec tury
879. [Słowo kluczowe [LensmanNail] — nazwa] 고정 못
   źródło: BattleKeywords-exme.json :: dataList[id=LensmanNail].name
   kontekst: identyfikator tagu w tekstach: `[LensmanNail]`
   limit: do 40 znaków
   EN: Pinning Nail
   PL: Gwóźdź Utrwalający
880. [Słowo kluczowe [LensmanNail] — opis] - 최댓값 : 10\n- 턴 시작 시 속박 수치 2당, 공격 레벨 감소 1 얻음 (최대 3)\n- 턴 시작 시 수치 만큼 출혈 얻음\n- 진동 폭발 시 수치 만큼 출혈 횟수 증가 (턴당 1회)\n- 턴 종료 시 수치 만큼 다음 턴에 속박을 얻고 (최대 6), 수치 1 감소
   źródło: BattleKeywords-exme.json :: dataList[id=LensmanNail].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Turn Start: Gain 1 Offense Level Down for every 2 Bind (max 3)\n- Turn Start: Gain Bleed equal to Stack\n- On Tremor Burst, gain Bleed Count equal to Stack (once per turn)\n- Turn End: Gain Bind equal to Stack next turn (max 6), then lose 1 Stack
   PL: - Maks. wartość: 10\n- Na początku tury za każde 2 punkty Spętania zyskuje Spadek Poziomu Ataku 1 (maks. 3)\n- Na początku tury zyskuje Krwawienie równe wartości\n- Przy Wybuchu Drżenia licznik Krwawienia +wartość (1 raz na turę)\n- Na koniec tury zyskuje na następną turę Spętanie równe wartości (maks. 6), po czym wartość -1
881. [Słowo kluczowe [PhotoTransition] — nazwa] 기억 전환
   źródło: BattleKeywords-exme.json :: dataList[id=PhotoTransition].name
   kontekst: identyfikator tagu w tekstach: `[PhotoTransition]`
   limit: do 40 znaków
   EN: Memory Transition
   PL: Przełączenie Wspomnień
882. [Słowo kluczowe [PhotoTransition] — opis] - 기본값 : 3\n- 턴 종료 시 수치 1 감소. 턴 시작 시 수치가 0이면, 특정 유닛과 버프가 변경됨\n(흐트러짐 상태면, 흐트러짐 해제)\n\n- 위 효과 발동 후 기억 전환 수치는 기본값으로 돌아감
   źródło: BattleKeywords-exme.json :: dataList[id=PhotoTransition].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 3\n- Turn End: Lose 1 Stack. If this unit has 0 Stacks of this effect at Turn Start, certain units and effects transform\n(when Staggered, recover from Stagger)\n\n- Once the above effect activates, reset Memory Transition Stack to Base Stack
   PL: - Wartość bazowa: 3\n- Na koniec tury wartość -1. Jeśli na początku tury wartość wynosi 0, określone jednostki i wzmocnienia ulegają zmianie\n(w stanie przełamania: wychodzi z przełamania)\n\n- Po aktywacji powyższego efektu wartość Przełączenia Wspomnień wraca do bazowej
883. [Słowo kluczowe [AengduNewArm] — nazwa] 도깨비팔
   źródło: BattleKeywords-exme.json :: dataList[id=AengduNewArm].name
   kontekst: identyfikator tagu w tekstach: `[AengduNewArm]`
   limit: do 40 znaków
   EN: Dokkaebi Arms
   PL: Ramiona Dokkaebi
884. [Słowo kluczowe [AengduNewArm] — opis] - 기본 공격 레벨 4 증가\n- 기본 방어 레벨 4 증가\n- 받는 피해 20% 감소\n- 스킬 사용 시 다음 턴에 신속 1 얻음 (턴당 2회)\n- 전투 종료 시 호흡 횟수 2 증가
   źródło: BattleKeywords-exme.json :: dataList[id=AengduNewArm].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +4\n- Base Defense Level +4\n- Take -20% damage\n- On Skill Use, gain 1 Haste next turn (2 times per turn)\n- Combat End: Gain +2 Poise Count
   PL: - Bazowy poziom ataku +4\n- Bazowy poziom obrony +4\n- Otrzymywane obrażenia -20%\n- Przy użyciu umiejętności: na następną turę Przyspieszenie 1 (2 razy na turę)\n- Na koniec walki licznik Oddechu +2
885. [Słowo kluczowe [AengduNewArm] — tekst klimatyczny] “…도깨비팔? 옛이야기에서 종종 나오는 그 도깨비를 말하는 것인가. 으음…”\n“믿기진 않지만, 림버스 컴퍼니에 몸담고 봐온 것들을 생각하면, 민담 속의 도깨비가 있다 해도 이상하지 않을 터.”\n“그러고 보니 도깨비 부대… 라는 것은 들어본 적 있는 것 같소.”
   źródło: BattleKeywords-exme.json :: dataList[id=AengduNewArm].flavor
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... Dokkaebi Arms? Do you, perchance, speak of Dokkaebis that often appear in tales of old? Hmm..."\n"I can scarcely believe it, yet after all I have witnessed while relying on the hospitality of Limbus Company, the existence of Dokkaebis from folklore may well be within reason."\n"Come to think of it... I do recall hearing of a name called 'Dokkaebi Unit'..."
   PL: “…Ramiona dokkaebi? Czyżby mowa o tych dokkaebi, które tak często pojawiają się w dawnych opowieściach? Hmm…”\n“Trudno w to uwierzyć, lecz gdy pomyślę o tym, co widziałam, odkąd związałam się z Limbus Company, nie byłoby dziwne, gdyby dokkaebi z ludowych podań istniały naprawdę.”\n“A skoro o tym mowa… zdaje mi się, żem słyszała o czymś takim jak oddział dokkaebi.”
886. [Słowo kluczowe [WindBlade] — nazwa] 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불
   źródło: BattleKeywords-exme.json :: dataList[id=WindBlade].name
   kontekst: identyfikator tagu w tekstach: `[WindBlade]`
   limit: do 100 znaków
   EN: Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   PL: Warsztat Mook - Ye wz. 2: Dobycie Ostrza / Ciąg: Ogień Dokkaebi
887. [Słowo kluczowe [WindBlade] — opis] - 최댓값: 20\n- 수치만큼 참격 피해량 +1% (최대 10%)\n- 수치 2당, 수비 스킬의 합 위력 -1 (최대 5)\n- 턴 종료 시 다음 턴에 수치 5당, 신속 1 얻음 (최대 3)
   źródło: BattleKeywords-exme.json :: dataList[id=WindBlade].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Deal +1% Slash damage for every Stack (max 10%)\n- Defense Skills lose 1 Clash Power for every 2 Stacks (max 5)\n- Turn End: Gain 1 Haste next turn for every 5 Stacks (max 3)
   PL: - Maks. wartość: 20\n- Obrażenia od Cięcia +1% za punkt (maks. 10%)\n- Za każde 2 punkty siła starcia umiejętności obronnych -1 (maks. 5)\n- Na koniec tury za każde 5 punktów zyskuje na następną turę Przyspieszenie 1 (maks. 3)
888. [Słowo kluczowe [WindBlade] — tekst klimatyczny] “뭐야? 혹시 그 모델 맘에 들어? 울 막둥이 보는 눈이 좋은데? 사장님~ 요 모델 시착해 봐도 괜찮을까요? 에이~ 그럼요! 망가뜨리면 살 테니까 걱정 마세요! 히히. 내가 말했지? 단골이라 이런 건 다 된다니까~ 검이랑 검집이랑 세트니까 같이 들어봐. 어때, 보기보다 좀 가볍지?”\n“호오…”\n“묵 공방에서 특허를 가지고 있는 입자? 가루? 그런 게 요 검집 안에 들어있어. 그래서 납도한 뒤에 발도할 때마다 날이 엄청 예리해지고, 순간적으로 검이 엄청 가벼워지거든? 그중에서도 예리함에 중점을 두고 만들어진 게 막둥이가 지금 들고 있는 모델이야. 아무튼 검을 검집에서 뽑을 때마다 삥~ 하고 버프가 걸린다는 느낌인 거지.”\n“묵 공방의 클래식 모델 중 하나인 예[銳] 시리즈 중 하나일 텐데… 마감 처리를 보면… 뭐야!? 이거 지금은 단종된 예[銳] 2식이잖아!? 이거 구하기 진짜 힘든 건데 여기 하나 남아있었네!?”\n“그리 귀한 것이오? 그렇다면 차라리 소저가 다루는 것이...”\n“으으으… 아냐! 척 봐도 막둥이 껀데 뭘! 의수에서 나오는 부스터 기능이랑 궁합도 괜찮을 거구. 익숙해지려면 시간이 좀 걸리긴 하겠지만, 제대로 다룰 수 있게 되면 어디 가서 꿇리진 않을걸? 아무튼 임시 떼고 정식으로 막둥이가 된 기념으로 이 선배가 사주는 거야!”\n“그렇다면… 감사히 받겠네. ”\n“아. 클래식 모델인 만큼 튼튼하긴 엄청 튼튼한데, 그래도 섬세한 부분이 있으니 부서지지 않게 조심… 아니, 부서지는 건 괜찮아. 그냥...”\n“죽지만 마.”\n“…그 말씀, 마음 깊이 새기겠소.”
   źródło: BattleKeywords-exme.json :: dataList[id=WindBlade].flavor
   limit: do 2200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Hm? You like that model? Ooh, new girl's got an eye for quality! Excuse me~! Can we try this model? Oh, c'mon, relax! I know the deal—'You break it, you buy it.' Thanks! Hehe... See? Told ya I'm a regular here~ Okay, so the sword and the scabbard come as a set, so grab 'em both and feel the weight. How's that? Not as heavy as they look, huh?"\n"Oho..."\n"So there's this particle? Powder? Thingy in that scabbard under patent by Mook Workshop! Every time you sheathe and unsheathe the sword, for a brief moment, its blade comes out way sharper and lighter! And that model you're holding happens to focus on the <i>sharpness</i>! So it's like, *Ding!* and voila, you get a nice buff on your weapon!"\n"I think it's one of the Ye [銳] series models—that's Mook Workshop's classic lineup, by the way. Check out the finish here, it's... What the heck?! Hey, this is the Ye [銳] 'Type II' model that went out of production! You know what, this stuff really isn't easy to come by—we're lucky we found one here!"\n"If it's such a rarity, Lady Ezra, perhaps you ought to wield it instead..."\n"Hnngh... No, it's fine... Well, I can see it's literally made for you! And it'll work real nice with those boosters on your new prosthetic arms. It'll need some getting used to, but you'll be one heck of a fighter once you get the hang of it! Anyway, consider it a gift from yours truly—you're officially one of us now. Officially our new girl! No more temp ID."\n"Then... I shall accept with gratitude."\n"By the way... Remember that 'classic lineup' part? It's super durable, but there <i>are</i> delicate parts that you should watch out not to break—okay, you know what, let 'em break if it really comes to that. Just..."\n"Just don't die on us."\n"... I shall take your words to heart."
   PL: “Co jest? Czyżby ten model wpadł ci w oko? No, no, nasza najmłodsza ma nosa! Szefie~ można przymierzyć ten model? Oj, no jasne! Jak zepsujemy, to kupimy, bez obaw! Hi, hi. Mówiłam? Stała klientka, więc takie rzeczy przechodzą~ Miecz i pochwa to komplet, więc weź oba do ręki. I jak, lżejsze, niż się wydaje, co?”\n“Ho…”\n“W tej pochwie siedzą jakieś cząstki? Proszek? Coś, na co Warsztat Mook ma patent. Dlatego za każdym razem, gdy chowasz ostrze i dobywasz je znowu, robi się niesamowicie ostre, a miecz na moment staje się piekielnie lekki, kumasz? A model, który trzymasz, zrobiono właśnie z naciskiem na ostrość. No, w każdym razie za każdym dobyciem robi ci się takie dzyń~ i masz wzmocnienie.”\n“To pewnie któryś z serii Ye [Ostrze], jednego z klasyków Warsztatu Mook… a sądząc po wykończeniu… co?! Przecież to Ye wz. 2, którego już nie produkują!? Strasznie trudno go zdobyć, a tu się jeszcze jeden uchował!?”\n“Aż tak cenny? W takim razie może lepiej, gdyby władała nim panna…”\n“Uuugh… nie! Przecież na pierwszy rzut oka widać, że jest twój! I powinien dobrze zgrać się z dopalaczami w twoich protezach. Trochę potrwa, zanim się przyzwyczaisz, ale jak go porządnie opanujesz, nigdzie nie będziesz musiała spuszczać głowy. W każdym razie to prezent od starszej koleżanki z okazji tego, że przestałaś być na próbę i oficjalnie jesteś naszą najmłodszą!”\n“W takim razie… przyjmuję z wdzięcznością.”\n“Aha. To klasyczny model, więc jest naprawdę wytrzymały, ale ma też delikatne części, więc uważaj, żeby ich nie połamać… nie, jak się połamią, to trudno. Po prostu…”\n“Tylko nie umieraj.”\n“…Te słowa głęboko wyryję w sercu.”
889. [Słowo kluczowe [Collage_LowMorale] — nazwa] 뒤섞인 기억
   źródło: BattleKeywords-exme.json :: dataList[id=Collage_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Collage_LowMorale]`
   limit: do 40 znaków
   EN: Jumbled Memories
   PL: Pomieszane Wspomnienia
890. [Słowo kluczowe [Collage_LowMorale] — opis] - 턴 시작 시 공격 레벨 증가 1~3, 방어 레벨 감소 1~3 얻음
   źródło: BattleKeywords-exme.json :: dataList[id=Collage_LowMorale].desc
   limit: do 120 znaków
   EN: - Turn Start: Gain 1~3 Offense Level Up and 1~3 Defense Level Down
   PL: - Na początku tury zyskuje Wzrost Poziomu Ataku 1~3, Spadek Poziomu Obrony 1~3
891. [Słowo kluczowe [Collage_Panic] — nazwa] 뒤섞인 기억
   źródło: BattleKeywords-exme.json :: dataList[id=Collage_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Collage_Panic]`
   (powtórzenie elementu 889 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
892. [Słowo kluczowe [Collage_Panic] — opis] - 턴 시작 시 공격 레벨 증가 1~5, 방어 레벨 감소 1~5 얻음
   źródło: BattleKeywords-exme.json :: dataList[id=Collage_Panic].desc
   limit: do 120 znaków
   EN: - Turn Start: Gain 1~5 Offense Level Up and 1~5 Defense Level Down
   PL: - Na początku tury zyskuje Wzrost Poziomu Ataku 1~5, Spadek Poziomu Obrony 1~5
893. [Słowo kluczowe [Lensman_LowMorale] — nazwa] 정보 집착
   źródło: BattleKeywords-exme.json :: dataList[id=Lensman_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Lensman_LowMorale]`
   limit: do 40 znaków
   EN: Intelligence Obsession
   PL: Obsesja Informacji
894. [Słowo kluczowe [Lensman_LowMorale] — opis] - 정보 취득을 보유한 대상과 합 진행 시 기본 위력 +1, 가하는 피해량 +10%\n- 턴 시작 시 취약 1 얻음
   źródło: BattleKeywords-exme.json :: dataList[id=Lensman_LowMorale].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash against targets that have Intelligence Gathering, Base Power +1 and deal +10% damage\n- Turn Start: Gain 1 Fragile
   PL: - W starciu z celem mającym Zbieranie Informacji moc bazowa +1, zadawane obrażenia +10%\n- Na początku tury zyskuje Podatność 1
895. [Słowo kluczowe [Lensman_Panic] — nazwa] 정보 집착
   źródło: BattleKeywords-exme.json :: dataList[id=Lensman_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Lensman_Panic]`
   (powtórzenie elementu 893 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
896. [Słowo kluczowe [Lensman_Panic] — opis] - 정보 취득을 보유한 대상과 합 진행 시 기본 위력 +1, 가하는 피해량 +20%\n- 턴 시작 시 취약 2 얻음
   źródło: BattleKeywords-exme.json :: dataList[id=Lensman_Panic].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash against targets that have Intelligence Gathering, Base Power +1 and deal +20% damage\n- Turn Start: Gain 2 Fragile
   PL: - W starciu z celem mającym Zbieranie Informacji moc bazowa +1, zadawane obrażenia +20%\n- Na początku tury zyskuje Podatność 2
897. [Słowo kluczowe [Aengdu_Lowmorale] — nazwa] 원망
   źródło: BattleKeywords-exme.json :: dataList[id=Aengdu_Lowmorale].name
   kontekst: identyfikator tagu w tekstach: `[Aengdu_Lowmorale]`
   limit: do 40 znaków
   EN: Resentment
   PL: Żal
898. [Słowo kluczowe [Aengdu_Lowmorale] — opis] - 턴 시작 시 공격 위력 증가 1, 수비 위력 감소 1 얻음\n- 턴 종료 시 다음 턴에 신속 2 얻음
   źródło: BattleKeywords-exme.json :: dataList[id=Aengdu_Lowmorale].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 1 Attack Power Up and 1 Defense Power Down\n- Turn End: Gain 2 Haste next turn
   PL: - Na początku tury zyskuje Wzrost Mocy Ataku 1, Spadek Mocy Obrony 1\n- Na koniec tury na następną turę: Przyspieszenie 2
899. [Słowo kluczowe [Aengdu_Panic] — nazwa] 원망
   źródło: BattleKeywords-exme.json :: dataList[id=Aengdu_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Aengdu_Panic]`
   (powtórzenie elementu 897 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
900. [Słowo kluczowe [Aengdu_Panic] — opis] - 턴 시작 시 공격 위력 증가 2, 수비 위력 감소 2 얻음\n턴 종료 시 다음 턴에 신속 2 얻음
   źródło: BattleKeywords-exme.json :: dataList[id=Aengdu_Panic].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 2 Attack Power Up and 2 Defense Power Down\n- Turn End: Gain 2 Haste next turn
   PL: - Na początku tury zyskuje Wzrost Mocy Ataku 2, Spadek Mocy Obrony 2\nNa koniec tury na następną turę: Przyspieszenie 2
901. [Słowo kluczowe [BrandedKimSatgat] — nazwa] 낙인[奴]
   źródło: BattleKeywords-exme.json :: dataList[id=BrandedKimSatgat].name
   kontekst: identyfikator tagu w tekstach: `[BrandedKimSatgat]`
   limit: do 40 znaków
   EN: Brand - No [奴]
   PL: Piętno [Niewolnik]
902. [Słowo kluczowe [BrandedKimSatgat] — opis] - 기본 공격 레벨 ?? 감소\n- 기본 방어 레벨 ?? 감소
   źródło: BattleKeywords-exme.json :: dataList[id=BrandedKimSatgat].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -??\n- Base Defense Level -??
   PL: - Bazowy poziom ataku -??\n- Bazowy poziom obrony -??
903. [Słowo kluczowe [DimensionalBagEzraETwo] — nazwa] 차원가방 - 유리아 공방
   źródło: BattleKeywords-exme.json :: dataList[id=DimensionalBagEzraETwo].name
   kontekst: identyfikator tagu w tekstach: `[DimensionalBagEzraETwo]`
   (powtórzenie elementu 521 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
904. [Słowo kluczowe [DimensionalBagEzraETwo] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 유리아 공방 도끼\n- 다음 공방 무기: 알라스 공방 장갑
   źródło: BattleKeywords-exme.json :: dataList[id=DimensionalBagEzraETwo].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: YuRia Atelier Axe\n- Next Workshop weapon: Allas Workshop Gloves
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: topór Warsztatu YuRia\n- Następna: rękawica Warsztatu Allas
905. [Słowo kluczowe [RestingKimSatgat_LowMorale] — nazwa] 가라앉은 회한
   źródło: BattleKeywords-exme.json :: dataList[id=RestingKimSatgat_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[RestingKimSatgat_LowMorale]`
   limit: do 40 znaków
   EN: Deep-rooted Regret
   PL: Osiadła Zgryzota
906. [Słowo kluczowe [RestingKimSatgat_LowMorale] — opis] - 사기 저하\n- 턴 시작 시 피해량 감소 2 얻고 자신의 체력 40 회복
   źródło: BattleKeywords-exme.json :: dataList[id=RestingKimSatgat_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 2 Damage Down and heal 40 HP
   PL: - Niskie morale\n- Na początku tury zyskuje Spadek Obrażeń 2 i odzyskuje 40 pkt HP
907. [Słowo kluczowe [RestingKimSatgat_Panic] — nazwa] 가라앉은 회한
   źródło: BattleKeywords-exme.json :: dataList[id=RestingKimSatgat_Panic].name
   kontekst: identyfikator tagu w tekstach: `[RestingKimSatgat_Panic]`
   (powtórzenie elementu 905 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
908. [Słowo kluczowe [RestingKimSatgat_Panic] — opis] - 패닉\n- 턴 시작 시 피해량 감소 3 얻고 자신의 체력 60 회복
   źródło: BattleKeywords-exme.json :: dataList[id=RestingKimSatgat_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 3 Damage Down and heal 60 HP
   PL: - Panika\n- Na początku tury zyskuje Spadek Obrażeń 3 i odzyskuje 60 pkt HP
909. [Słowo kluczowe [ChoiSwordsmanship] — nazwa] 본국검술[살]
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSwordsmanship].name
   kontekst: identyfikator tagu w tekstach: `[ChoiSwordsmanship]`
   limit: do 50 znaków
   EN: Swordplay of the Homeland [Sal]
   PL: Ojczysta Szermierka [Sal]
910. [Słowo kluczowe [ChoiSwordsmanship] — opis] - 최솟값: 1, 최댓값: 9\n- 스킬 사용시 수치가 최솟값이거나 최댓값이면, 자신이 사용하는 모든 코인이 <color=#ff6000><mark color=#ff000040><b><u>파괴 불가 코인</color></mark></b></u>으로 변경됨\n- <color=#ff6000><mark color=#ff000040><b><u>수치에 따라 스킬의 기본 위력과 코인 위력에 증감이 적용됨</color></mark></b></u>\n· 1 ~ 2: 기본 위력 -6, 코인 위력 +4\n· 3 ~ 4: 기본 위력 -3, 코인 위력 +2\n· 5: 효과 없음\n· 6 ~ 7: 기본 위력 +4, 코인 위력 -2\n· 8 ~ 9: 기본 위력 +8, 코인 위력 -3
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSwordsmanship].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Min Stack 1; Max Stack 9\n- On Skill Use, at Min or Max Stacks, convert all Coins this unit uses to <color=#ff6000><mark color=#ff000040><b><u>Unbreakable Coins</color></mark></b></u>\n- <color=#ff6000><mark color=#ff000040><b><u>Skill Base Power and Coin Power shift based on Stack</color></mark></b></u>\n· 1 ~ 2 Stack: Base Power -6, Coin Power +4\n· 3 ~ 4 Stack: Base Power -3, Coin Power +2\n· 5 Stack: No effect\n· 6 ~ 7 Stack: Base Power +4, Coin Power -2\n· 8 ~ 9: Base Power +8, Coin Power -3
   PL: - Min. wartość: 1, maks. wartość: 9\n- Jeśli przy użyciu umiejętności wartość jest minimalna lub maksymalna, wszystkie własne monety zmieniają się w <color=#ff6000><mark color=#ff000040><b><u>Niezniszczalne Monety</color></mark></b></u>\n- <color=#ff6000><mark color=#ff000040><b><u>Moc bazowa i moc monety umiejętności zależą od wartości</color></mark></b></u>\n· 1 ~ 2: moc bazowa -6, moc monety +4\n· 3 ~ 4: moc bazowa -3, moc monety +2\n· 5: brak efektu\n· 6 ~ 7: moc bazowa +4, moc monety -2\n· 8 ~ 9: moc bazowa +8, moc monety -3
911. [Słowo kluczowe [ChoiSwordsmanshipOne] — nazwa] 본국태세 - 곰 사냥
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSwordsmanshipOne].name
   kontekst: identyfikator tagu w tekstach: `[ChoiSwordsmanshipOne]`
   limit: do 60 znaków
   EN: Battleform of the Homeland - Bearhunt
   PL: Ojczysta Postawa - Polowanie na Niedźwiedzia
912. [Słowo kluczowe [ChoiSwordsmanshipOne] — opis] <color=#ff6000><mark color=#ff000040><b><u>단일 코인</color></mark></b></u> 스킬로 이루어진 패턴을 사용함\n\n본국검술[살] 수치가 <color=#ff6000><mark color=#ff000040><b><u>높을수록</color></mark></b></u> 임경업이 유리함
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSwordsmanshipOne].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: Use a pattern made of <color=#ff6000><mark color=#ff000040><b><u>single-coin</color></mark></b></u> Skills\n\nIm Gyeong-eop gains advantage at <color=#ff6000><mark color=#ff000040><b><u>higher</color></mark></b></u> Swordplay of the Homeland [Sal] Stack
   PL: Używa wzorca złożonego z umiejętności z <color=#ff6000><mark color=#ff000040><b><u>pojedynczą monetą</color></mark></b></u>\n\nIm <color=#ff6000><mark color=#ff000040><b><u>wyższa</color></mark></b></u> wartość Ojczystej Szermierki [Sal], tym lepiej dla Im Gyeong-eop
913. [Słowo kluczowe [ChoiSwordsmanshipOne] — tekst klimatyczny] S사가 있는 19구의 산에는 온갖 짐승이 산다.\n그중에서도 곰은 그 덩치와 힘이 절벽에서 굴러오는 바위와 같아, 첫 합에서 밀리지 않고 일격에 베어내야 한다.
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSwordsmanshipOne].flavor
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The mountains of S Corp.'s District 19 are home to all manner of beasts.\nAmongst them, the bear, in particular, boasts strength and force akin to boulders falling from the cliff in a landslide. Giving ground to the creature's charge is ill-advised—one must aim to hew it down with the first slash of the blade.
   PL: W górach 19. Dzielnicy, gdzie leży S Corp., żyją wszelkie bestie.\nWśród nich niedźwiedź ma cielsko i siłę głazu toczącego się z urwiska, toteż trzeba nie ustąpić w pierwszym starciu i ściąć go jednym ciosem.
914. [Słowo kluczowe [ChoiSwordsmanshipMany] — nazwa] 본국태세 - 범 사냥
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSwordsmanshipMany].name
   kontekst: identyfikator tagu w tekstach: `[ChoiSwordsmanshipMany]`
   limit: do 60 znaków
   EN: Battleform of the Homeland - Tigerhunt
   PL: Ojczysta Postawa - Polowanie na Tygrysa
915. [Słowo kluczowe [ChoiSwordsmanshipMany] — opis] <color=#ff6000><mark color=#ff000040><b><u>다 코인</color></mark></b></u> 스킬로 이루어진 패턴을 사용함\n\n본국검술[살] 수치가 <color=#ff6000><mark color=#ff000040><b><u>낮을수록</color></mark></b></u> 임경업이 유리함
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSwordsmanshipMany].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: Use a pattern made of <color=#ff6000><mark color=#ff000040><b><u>multi-coin</color></mark></b></u> Skills\n\nIm Gyeong-eop gains advantage at <color=#ff6000><mark color=#ff000040><b><u>lower</color></mark></b></u> Swordplay of the Homeland [Sal] Stack
   PL: Używa wzorca złożonego z umiejętności z <color=#ff6000><mark color=#ff000040><b><u>wieloma monetami</color></mark></b></u>\n\nIm <color=#ff6000><mark color=#ff000040><b><u>niższa</color></mark></b></u> wartość Ojczystej Szermierki [Sal], tym lepiej dla Im Gyeong-eop
916. [Słowo kluczowe [ChoiSwordsmanshipMany] — tekst klimatyczny] 범은 영리하고 포악하다.\n일격에 살을 내어주는 범은 없다. 끝없이 몰아치는 연격으로 범의 숨통을 조이고, 끝내 그 목숨을 쳐내야 한다.\n그러지 못해 살아남은 범은 언젠가 산군이 된다.\n그것이 사람에게 영험한 운수를 안겨줄지, 악독한 재액으로 되돌아올지는 알 수 없다.
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSwordsmanshipMany].flavor
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Tigers are cunning and ferocious.\nOne cannot hope to cut through a tiger's flesh with a single stroke. Only a relentless flurry of chained slashes can overwhelm the creature until it is felled at last.\nFail to do so, and the tiger will escape death—or best its opponent to one day grow into a Sangun, a Lord of the Mountain.\nWhether these beings will grant auspicious fortune on men or return as malevolent calamity is impossible to tell.
   PL: Tygrys jest sprytny i srogi.\nNie ma tygrysa, który oddałby ciało za jednym cięciem. Trzeba nieustającą nawałą ciosów zacisnąć mu gardło i wreszcie odebrać życie.\nTygrys, któremu pozwoli się ujść z życiem, zostanie kiedyś panem gór.\nCzy przyniesie ludziom cudowną pomyślność, czy wróci do nich jako okrutne nieszczęście, tego nikt nie wie.
917. [Słowo kluczowe [ChoiSwordsmanshipShield] — nazwa] 두정갑[살]
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSwordsmanshipShield].name
   kontekst: identyfikator tagu w tekstach: `[ChoiSwordsmanshipShield]`
   limit: do 40 znaków
   EN: Dujeong Brigandine [Sal]
   PL: Brygantyna Dujeong [Sal]
918. [Słowo kluczowe [ChoiSwordsmanshipShield] — opis] - 최댓값: 5\n- 이 효과를 얻을 때, 수치당 자신의 최대 체력의 10%만큼의 보호막을 얻음 (최소 1, 소수점 버림, 이 효과로 얻은 보호막은 턴 종료시에도 사라지지 않음)\n- 전투 시작시, 수치 2당 방어 레벨 감소 1 얻음 (소수점 올림)\n- 참격 피해량 +(수치 x 2.5)%\n- <color=#ff6000><mark color=#ff000040><b><u>최대 체력의 10%에 해당하는 보호막 피해를 받았을 때 수치 1 감소</color></mark></b></u>
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSwordsmanshipShield].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Max Stack: 5\n- When gaining this effect, gain Shield equal to 10% of this unit's max HP for every Stack (min 1, rounded down; Shield gained due to this effect does not expire at Turn End)\n- Combat Start: Gain 1 Defense Level Down for every 2 Stack (rounded up)\n- Deal +(Stack x 2.5)% Slash damage\n- <color=#ff6000><mark color=#ff000040><b><u>Lose 1 Stack when taking Shield damage equal to 10% of this unit's max HP</color></mark></b></u>
   PL: - Maks. wartość: 5\n- Przy zyskaniu tego efektu zyskuje Tarczę równą 10% maks. HP za każdy punkt wartości (min. 1, w dół; Tarcza z tego efektu nie znika na koniec tury)\n- Na początku walki za każde 2 punkty wartości zyskuje Spadek Poziomu Obrony 1 (w górę)\n- Obrażenia od Cięcia +(wartość x 2,5)%\n- <color=#ff6000><mark color=#ff000040><b><u>Po przyjęciu obrażeń Tarczy równych 10% maks. HP wartość -1</color></mark></b></u>
919. [Słowo kluczowe [PhotoTransitionChoi] — nazwa] 기억 전환
   źródło: BattleKeywords-exme.json :: dataList[id=PhotoTransitionChoi].name
   kontekst: identyfikator tagu w tekstach: `[PhotoTransitionChoi]`
   (powtórzenie elementu 881 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
920. [Słowo kluczowe [PhotoTransitionChoi] — opis] - 기본값: 3\n- 턴 종료 시 수치 1 감소\n- <color=#ff6000><mark color=#ff000040><b><u>턴 시작 시 수치가 0이면, 퇴각하고 맵이 변경됨</color></mark></b></u>\n- 복귀 시 퇴각해있던 턴 만큼 본국태세에 따라 본국검술[살]을 얻거나 잃음\n· 본국태세 - 곰 사냥: 얻음\n· 본국태세 - 범 사냥: 잃음
   źródło: BattleKeywords-exme.json :: dataList[id=PhotoTransitionChoi].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Base Stack: 3\n- Turn End: Lose 1 Stack\n- <color=#ff6000><mark color=#ff000040><b><u>Turn Start: At 0 Stack, Retreat and transition into a different location</color></mark></b></u>\n- When Returning to the field, based on current Battleform of the Homeland, gain or lose (# of turns spent in Retreat) Swordplay of the Homeland [Sal] Stack\n· When in Battleform of the Homeland - Bearhunt: Gain Stack\n· When in Battleform of the Homeland - Tigerhunt: Lose Stack
   PL: - Wartość bazowa: 3\n- Na koniec tury wartość -1\n- <color=#ff6000><mark color=#ff000040><b><u>Jeśli na początku tury wartość wynosi 0, wycofuje się i zmienia się mapa</color></mark></b></u>\n- Po powrocie za każdą turę nieobecności zyskuje lub traci Ojczystą Szermierkę [Sal] zależnie od Ojczystej Postawy\n· Polowanie na Niedźwiedzia: zyskuje\n· Polowanie na Tygrysa: traci
921. [Słowo kluczowe [PhotoTransitionChoiCamera] — nazwa] 기억 전환
   źródło: BattleKeywords-exme.json :: dataList[id=PhotoTransitionChoiCamera].name
   kontekst: identyfikator tagu w tekstach: `[PhotoTransitionChoiCamera]`
   (powtórzenie elementu 881 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
922. [Słowo kluczowe [PhotoTransitionChoiCamera] — opis] - 기본값: 3\n- 턴 종료 시 수치 1 감소\n- <color=#ff6000><mark color=#ff000040><b><u>턴 시작 시 수치가 0이면, 소멸하고 맵이 변경됨</color></mark></b></u>\n- 임경업이 퇴각한 턴 만큼 복귀 시 임경업의 본국태세에 따라 임경업이 본국검술[살]을 얻거나 잃음\n· 본국태세 - 곰 사냥: 얻음\n· 본국태세 - 범 사냥: 잃음
   źródło: BattleKeywords-exme.json :: dataList[id=PhotoTransitionChoiCamera].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Base Stack: 3\n- Turn End: Lose 1 Stack\n- <color=#ff6000><mark color=#ff000040><b><u>Turn Start: At 0 Stack, remove this unit and transition to a different location</color></mark></b></u>\n- When Returning to the field, based on Im Gyeong-eop's current Battleform of the Homeland, Im Gyeong-eop gains or loses (# of turns Im Gyeong-eop spent in Retreat) Swordplay of the Homeland [Sal] Stack \n· When in Battleform of the Homeland - Bearhunt: Gain Stack\n· When in Battleform of the Homeland - Tigerhunt: Lose Stack
   PL: - Wartość bazowa: 3\n- Na koniec tury wartość -1\n- <color=#ff6000><mark color=#ff000040><b><u>Jeśli na początku tury wartość wynosi 0, znika i zmienia się mapa</color></mark></b></u>\n- Po powrocie Im Gyeong-eop za każdą turę jej nieobecności zyskuje lub traci Ojczystą Szermierkę [Sal] zależnie od swojej Ojczystej Postawy\n· Polowanie na Niedźwiedzia: zyskuje\n· Polowanie na Tygrysa: traci
923. [Słowo kluczowe [ChoiSword_LowMorale] — nazwa] 현상된 기억
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSword_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[ChoiSword_LowMorale]`
   limit: do 40 znaków
   EN: Developed Memories
   PL: Wywołane Wspomnienia
924. [Słowo kluczowe [ChoiSword_LowMorale] — opis] - 사기 저하\n- 취약 1 얻음, 피해량 +10%, 크리티컬 피해량 +15%
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSword_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Fragile, deal +10% damage, and deal +15% damage on Critical Hit
   PL: - Niskie morale\n- Zyskuje Podatność 1, obrażenia +10%, obrażenia krytyczne +15%
925. [Słowo kluczowe [ChoiSword_Panic] — nazwa] 현상된 기억
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSword_Panic].name
   kontekst: identyfikator tagu w tekstach: `[ChoiSword_Panic]`
   (powtórzenie elementu 923 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
926. [Słowo kluczowe [ChoiSword_Panic] — opis] - 패닉\n- 취약 2 얻음, 피해량 +10%, 크리티컬 피해량 +30%, 본국궁[살] - 살 날리기의 코인으로 부여하는 효과 2배로 부여
   źródło: BattleKeywords-exme.json :: dataList[id=ChoiSword_Panic].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Fragile, deal +10% damage, deal +30% damage on Critical Hit, and double the effects inflicted by the Coins of the "Bow of the Homeland [Sal] - Arrowloose" Skill
   PL: - Panika\n- Zyskuje Podatność 2, obrażenia +10%, obrażenia krytyczne +30%, efekty nakładane monetami ‘Ojczysty łuk [Sal] - Wypuszczenie strzały’ są podwojone
927. [Słowo kluczowe [DimensionalBagEzraDTwo] — nazwa] 차원가방 - 나미르 공방
   źródło: BattleKeywords-exme.json :: dataList[id=DimensionalBagEzraDTwo].name
   kontekst: identyfikator tagu w tekstach: `[DimensionalBagEzraDTwo]`
   (powtórzenie elementu 518 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
928. [Słowo kluczowe [DimensionalBagEzraDTwo] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 나미르 공방 건틀릿\n- 다음 공방 무기: 유리아 공방 도끼
   źródło: BattleKeywords-exme.json :: dataList[id=DimensionalBagEzraDTwo].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: Namir Workshop Gauntlets\n- Next Workshop weapon: YuRia Atelier Axe
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: rękawica bojowa Warsztatu Namir\n- Następna: topór Warsztatu YuRia
929. [Słowo kluczowe [DimensionalBagEzraDTwo] — tekst klimatyczny] “G사 특이점인 구가 들어간 제품인데, 잘 쓰려면 공중에서 스위치를 눌러 발동시킨 다음, 무게로 찍어 눌러야 해. 제대로 꽂히면 진짜 아파!”
   źródło: BattleKeywords-exme.json :: dataList[id=DimensionalBagEzraDTwo].flavor
   (powtórzenie elementu 520 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
930. [Słowo kluczowe [SlaveHunersPower] — nazwa] 압송 명령
   źródło: BattleKeywords-exme.json :: dataList[id=SlaveHunersPower].name
   kontekst: identyfikator tagu w tekstach: `[SlaveHunersPower]`
   limit: do 40 znaków
   EN: Prisoner Transport Order
   PL: Rozkaz Eskorty Więźnia
931. [Słowo kluczowe [SlaveHunersPower] — opis] - 기본 공격 레벨 5 증가\n- 기본 방어 레벨 5 증가
   źródło: BattleKeywords-exme.json :: dataList[id=SlaveHunersPower].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +5\n- Base Defense Level +5
   PL: - Bazowy poziom ataku +5\n- Bazowy poziom obrony +5
932. [Słowo kluczowe [LensmanPower] — nazwa] 조사 명령
   źródło: BattleKeywords-exme.json :: dataList[id=LensmanPower].name
   kontekst: identyfikator tagu w tekstach: `[LensmanPower]`
   limit: do 40 znaków
   EN: Investigation Order
   PL: Rozkaz Śledztwa
933. [Słowo kluczowe [LensmanPower] — opis] - 기본 공격 레벨 5 증가\n- 기본 방어 레벨 5 증가
   źródło: BattleKeywords-exme.json :: dataList[id=LensmanPower].desc
   (powtórzenie elementu 931 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Słowa kluczowe bitwy — BattleKeywords-fools
- plik gry: `BattleKeywords-fools.json` (opisy wyświetlane w dymkach pomocy podczas walki)

934. [Słowo kluczowe [CandyForCharon] — nazwa] 사탕?
   źródło: BattleKeywords-fools.json :: dataList[id=CandyForCharon].name
   kontekst: identyfikator tagu w tekstach: `[CandyForCharon]`
   limit: do 40 znaków
   EN: Candy?
   PL: Cukierek?
935. [Słowo kluczowe [CandyForCharon] — opis] - 최댓값: 1\n- 사탕을 가지고 있을까?
   źródło: BattleKeywords-fools.json :: dataList[id=CandyForCharon].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 1\n- Where's the candy?
   PL: - Maks. wartość: 1\n- Czy ma cukierka?
936. [Słowo kluczowe [TickTockTickTock] — nazwa] 째깍째깍?!
   źródło: BattleKeywords-fools.json :: dataList[id=TickTockTickTock].name
   kontekst: identyfikator tagu w tekstach: `[TickTockTickTock]`
   limit: do 40 znaków
   EN: Tick-Tock?!
   PL: Tik-tak?!
937. [Słowo kluczowe [TickTockTickTock] — opis] - 턴 종료 시, 정신력을 10 회복
   źródło: BattleKeywords-fools.json :: dataList[id=TickTockTickTock].desc
   limit: do 120 znaków
   EN: - Heal 10 SP at Turn End
   PL: - Na koniec tury odzyskuje 10 pkt Poczytalności
938. [Słowo kluczowe [CandyForCharon_LowMorale] — nazwa] 사탕
   źródło: BattleKeywords-fools.json :: dataList[id=CandyForCharon_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[CandyForCharon_LowMorale]`
   limit: do 40 znaków
   EN: Candy
   PL: Cukierek
939. [Słowo kluczowe [CandyForCharon_LowMorale] — opis] - 사기 저하\n- 사탕을 가지고 있는 인격과 합 진행 시, 합 위력 +3, 그 외의 인격과 합 진행시, 합 위력 -1
   źródło: BattleKeywords-fools.json :: dataList[id=CandyForCharon_LowMorale].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- When Clashing against Identities with Candy, Clash Power +3; when clashing against other Identities, Clash Power -1
   PL: - Niskie morale\n- W starciu z Tożsamością z cukierkiem siła starcia +3, z innymi -1
940. [Słowo kluczowe [CandyForCharon_LowMorale] — podsumowanie] 조건에 따라 합위력 증감
   źródło: BattleKeywords-fools.json :: dataList[id=CandyForCharon_LowMorale].summary
   limit: do 120 znaków
   EN: Conditional Clash Power fluctuation
   PL: Siła starcia zależy od warunku
941. [Słowo kluczowe [CandyForCharon_Panic] — nazwa] 사탕
   źródło: BattleKeywords-fools.json :: dataList[id=CandyForCharon_Panic].name
   kontekst: identyfikator tagu w tekstach: `[CandyForCharon_Panic]`
   (powtórzenie elementu 938 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
942. [Słowo kluczowe [CandyForCharon_Panic] — opis] - 패닉\n- 사탕을 가지고 있는 인격과 합 진행 시, 합 위력 +5, 그 외의 인격과 합 진행시, 합 위력 -2
   źródło: BattleKeywords-fools.json :: dataList[id=CandyForCharon_Panic].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- When Clashing against Identities with Candy, Clash Power +5; when clashing against other Identities, Clash Power -2
   PL: - Panika\n- W starciu z Tożsamością z cukierkiem siła starcia +5, z innymi -2
943. [Słowo kluczowe [CandyForCharon_Panic] — podsumowanie] 조건에 따라 합위력 증감
   źródło: BattleKeywords-fools.json :: dataList[id=CandyForCharon_Panic].summary
   (powtórzenie elementu 940 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Słowa kluczowe bitwy — BattleKeywords-mowe
- plik gry: `BattleKeywords-mowe.json` (opisy wyświetlane w dymkach pomocy podczas walki)

944. [Słowo kluczowe [KeptBlood] — nazwa] 머금은 피
   źródło: BattleKeywords-mowe.json :: dataList[id=KeptBlood].name
   kontekst: identyfikator tagu w tekstach: `[KeptBlood]`
   limit: do 40 znaków
   EN: Stored Blood
   PL: Zatrzymana Krew
945. [Słowo kluczowe [KeptBlood] — opis] - 최대 10\n- 최대 체력의 5%를 잃을 때마다 1씩 감소함.\n- 적중 시 최대 체력의 1%만큼 체력 회복
   źródło: BattleKeywords-mowe.json :: dataList[id=KeptBlood].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Lose 1 value every time this unit loses 5% HP.\n- On Hit, heal 1% of this unit's HP
   PL: - Maks. 10\n- Za każde utracone 5% maks. HP maleje o 1.\n- Przy trafieniu odzyskuje HP równe 1% maks. HP
946. [Słowo kluczowe [BloodyCrave] — nazwa] 핏빛 갈구
   źródło: BattleKeywords-mowe.json :: dataList[id=BloodyCrave].name
   kontekst: identyfikator tagu w tekstach: `[BloodyCrave]`
   limit: do 40 znaków
   EN: Bloodtinged Craving
   PL: Szkarłatne Łaknienie
947. [Słowo kluczowe [BloodyCrave] — opis] - 합 위력 증가 1 , 피해량 증가 1 얻음\n- 적중 시, 머금은 피를  1 얻음\n- 이번 턴에 머금은 피를 얻지 못했다면,  매 턴 얻는 효과 대신 다음 턴에 취약 2, 신속 1, 공격 레벨 증가 4 얻음
   źródło: BattleKeywords-mowe.json :: dataList[id=BloodyCrave].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 1 Clash Power Up and 1 Damage Up\n- On Hit, gain 1 Stored Blood\n- If this unit did not gain Stored Blood this turn, gain 2 Fragile, 1 Haste, and 4 Offense Level Up next turn instead of the above effect
   PL: - Zyskuje Wzrost Siły Starcia 1, Wzrost Obrażeń 1\n- Przy trafieniu zyskuje 1 Zatrzymanej krwi\n- Jeśli w tej turze nie zyskano Zatrzymanej krwi, zamiast efektu co turę zyskuje na następną turę: Podatność 2, Przyspieszenie 1, Wzrost Poziomu Ataku 4
948. [Słowo kluczowe [BloodPocket_LowMorale] — nazwa] 흡혈 갈망
   źródło: BattleKeywords-mowe.json :: dataList[id=BloodPocket_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[BloodPocket_LowMorale]`
   limit: do 40 znaków
   EN: Bloodthirst
   PL: Pragnienie Krwi
949. [Słowo kluczowe [BloodPocket_LowMorale] — opis] 턴 시작 시 취약, 피해량 증가 1 얻음
   źródło: BattleKeywords-mowe.json :: dataList[id=BloodPocket_LowMorale].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 1 Fragile and Damage Up
   PL: Na początku tury zyskuje Podatność i Wzrost Obrażeń 1
950. [Słowo kluczowe [BloodPocket_Panic] — nazwa] 흡혈 갈망
   źródło: BattleKeywords-mowe.json :: dataList[id=BloodPocket_Panic].name
   kontekst: identyfikator tagu w tekstach: `[BloodPocket_Panic]`
   (powtórzenie elementu 948 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
951. [Słowo kluczowe [BloodPocket_Panic] — opis] 턴 시작시 취약, 피해량 증가 2 얻음
   źródło: BattleKeywords-mowe.json :: dataList[id=BloodPocket_Panic].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 2 Fragile and Damage Up
   PL: Na początku tury zyskuje Podatność i Wzrost Obrażeń 2
952. [Słowo kluczowe [HardenedBlood] — nazwa] 경화 혈액
   źródło: BattleKeywords-mowe.json :: dataList[id=HardenedBlood].name
   kontekst: identyfikator tagu w tekstach: `[HardenedBlood]`
   limit: do 40 znaków
   EN: Coagulated Blood
   PL: Stwardniała Krew
953. [Słowo kluczowe [HardenedBlood] — opis] 수치만큼 자신의 공격 레벨과 방어 레벨이 증가 (최대 5)
   źródło: BattleKeywords-mowe.json :: dataList[id=HardenedBlood].desc
   limit: do 120 znaków
   EN: Gain Offense Level and Defense Level equal to the value (max 5)
   PL: Poziom ataku i poziom obrony rosną o wartość efektu (maks. 5)

## Słowa kluczowe bitwy — BattleKeywords-night-clean-up-re
- plik gry: `BattleKeywords-night-clean-up-re.json` (opisy wyświetlane w dymkach pomocy podczas walki)

954. [Słowo kluczowe [RepressedMurderousIntendHard] — nazwa] 억눌린 살기
   źródło: BattleKeywords-night-clean-up-re.json :: dataList[id=RepressedMurderousIntendHard].name
   kontekst: identyfikator tagu w tekstach: `[RepressedMurderousIntendHard]`
   (powtórzenie elementu 269 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
955. [Słowo kluczowe [RepressedMurderousIntendHard] — opis] 기본 공격 레벨 -5, 기본 방어 레벨 -5
   źródło: BattleKeywords-night-clean-up-re.json :: dataList[id=RepressedMurderousIntendHard].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Offense Level -5\nBase Defense Level -5
   PL: Bazowy poziom ataku -5, bazowy poziom obrony -5
956. [Słowo kluczowe [WeighedMurderousIntendHard] — nazwa] 짓눌린 살기
   źródło: BattleKeywords-night-clean-up-re.json :: dataList[id=WeighedMurderousIntendHard].name
   kontekst: identyfikator tagu w tekstach: `[WeighedMurderousIntendHard]`
   (powtórzenie elementu 271 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
957. [Słowo kluczowe [WeighedMurderousIntendHard] — opis] 기본 공격 레벨 -15, 기본 방어 레벨 -15
   źródło: BattleKeywords-night-clean-up-re.json :: dataList[id=WeighedMurderousIntendHard].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Offense Level -15\nBase Defense Level -15
   PL: Bazowy poziom ataku -15, bazowy poziom obrony -15

## Słowa kluczowe bitwy — BattleKeywords-pilgrimage
- plik gry: `BattleKeywords-pilgrimage.json` (opisy wyświetlane w dymkach pomocy podczas walki)

958. [Słowo kluczowe [NetherseaBrand] — nazwa] 명흔
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrand].name
   kontekst: identyfikator tagu w tekstach: `[NetherseaBrand]`
   limit: do 40 znaków
   EN: Nethersea Brand
   PL: Piętno Otchłani
959. [Słowo kluczowe [NetherseaBrand] — opis] 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n- 1단계 : 시테러 진영\n- 2단계 : 전방 수감자 2명\n- 3단계 : 전방 수감자 5명\n- 4단계 : 모든 수감자
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrand].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Nethersea Brand expands toward the Sinners with each passing turn.\n- Stage 1 : Sea Terror territory\n- Stage 2 : 2 frontmost Sinners\n- Stage 3 : 5 frontmost Sinners\n- Stage 4 : All Sinners
   PL: Z każdą turą zasięg Piętna Otchłani rozlewa się ku stronie Grzeszników\n- Stadium 1: strona Sea Terrorów\n- Stadium 2: 2 Grzeszników z przodu\n- Stadium 3: 5 Grzeszników z przodu\n- Stadium 4: wszyscy Grzesznicy
960. [Słowo kluczowe [NetherseaBrand] — podsumowanie] 턴이 지날 때마다 명흔 확산
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrand].summary
   limit: do 120 znaków
   EN: The Nethersea Brand expands with each turn
   PL: Z każdą turą Piętno Otchłani się rozlewa
961. [Słowo kluczowe [NetherseaBrandUnit] — nazwa] 명흔
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrandUnit].name
   kontekst: identyfikator tagu w tekstach: `[NetherseaBrandUnit]`
   (powtórzenie elementu 958 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
962. [Słowo kluczowe [NetherseaBrandUnit] — opis] - 명흔 위의 수감자가 턴 종료 시 최대 체력의 5%만큼 고정 피해를 입고 신경 손상 3 얻음\n- 명흔 위의 시테러가 수감자에게 가하는 신경 손상이 크게 증가\n- 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n· 1단계 : 시테러 진영\n· 2단계 : 제일 앞에 있는 수감자 2명까지 적용\n· 3단계 : 제일 앞에 있는 수감자 5명까지 적용\n· 4단계 : 모든 수감자에게 적용
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrandUnit].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Sinners on top of Nethersea Brand: at Turn End, take fixed damage equal to 5% HP and gain 3 Nervous Impairment\n- Greatly increases the Nervous Impairment Stack Sea Terrors on top of Nethersea Brand inflict against Sinners\n- Nethersea Brand's influence expands toward Sinner territory with each passing turn\n· Stage 1 : Sea Terror territory\n· Stage 2 : Affects 2 frontmost Sinners\n· Stage 3 : Affects 5 frontmost Sinners\n· Stage 4 : Affects all Sinners
   PL: - Grzesznicy stojący na Piętnie Otchłani otrzymują na koniec tury stałe obrażenia równe 5% maks. HP i zyskują 3 Uszkodzenia nerwów\n- Sea Terrory na Piętnie Otchłani zadają Grzesznikom znacznie większe Uszkodzenie nerwów\n- Z każdą turą zasięg Piętna Otchłani rozlewa się ku stronie Grzeszników\n· Stadium 1: strona Sea Terrorów\n· Stadium 2: do 2 Grzeszników na samym przodzie\n· Stadium 3: do 5 Grzeszników na samym przodzie\n· Stadium 4: wszyscy Grzesznicy
963. [Słowo kluczowe [NetherseaBrandUnit] — podsumowanie] 명흔 위의 아군이 고정 피해와 신경 손상 얻음.\n명흔 위의 적이 아군에게 가하는 신경 손상 크게 증가
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NetherseaBrandUnit].summary
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Allies on top of Nethersea Brand takes fixed damage and gain Nervous Impairment.\nGreatly increase the amount of Nervous Impairment inflicted against allies by enemies on top of Nethersea Brand
   PL: Sojusznicy na Piętnie Otchłani otrzymują stałe obrażenia i Uszkodzenie nerwów.\nWrogowie na nim zadają sojusznikom znacznie większe Uszkodzenie nerwów
964. [Słowo kluczowe [SeaTerrorCell] — nazwa] 시테러 동화
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=SeaTerrorCell].name
   kontekst: identyfikator tagu w tekstach: `[SeaTerrorCell]`
   limit: do 40 znaków
   EN: Sea Terror Assimilation
   PL: Asymilacja z Sea Terrorami
965. [Słowo kluczowe [SeaTerrorCell] — opis] - 최댓값 : 5\n- 턴 시작 시 수치 1 증가\n- 수치 1 당 공격 레벨 감소 1, 방어 레벨 감소 1 얻음\n- 턴 종료시 아군 수감자의 버프 수치가 5면 전장 이탈.\n- 아군 수감자가 버프 보유시, 수비 스킬을 장착하고 전투를 시작하면, 턴 종료시 전장 이탈
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=SeaTerrorCell].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack : 5\n- Gain 1 Stack at Turn Start\n- Gain 1 Offense Level Down and 1 Defense Level Down per Stack\n- Turn End: if an allied Sinner has 5 Stacks of this effect, it Escapes Battlefield.\n- When an allied Sinner has a Defense Skill equipped while it has this effect, they Escape Battlefield at Combat Start
   PL: - Maks. wartość: 5\n- Na początku tury wartość +1\n- Za każdy punkt wartości zyskuje Spadek Poziomu Ataku 1 i Spadek Poziomu Obrony 1\n- Jeśli na koniec tury wartość wzmocnienia sojuszniczego Grzesznika wynosi 5, opuszcza on pole walki.\n- Jeśli sojuszniczy Grzesznik z tym wzmocnieniem rozpocznie walkę z umiejętnością obronną, na koniec tury opuszcza pole walki
966. [Słowo kluczowe [SeaTerrorCell] — podsumowanie] 수치에 비례하여 공격 레벨 감소, 방어 레벨 감소 얻음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=SeaTerrorCell].summary
   limit: do 120 znaków
   EN: Gains Offense Level Down and Defense Level Down based on the Stack
   PL: Zyskuje Spadek Poziomu Ataku i Obrony proporcjonalnie do wartości
967. [Słowo kluczowe [NervousImpairment] — nazwa] 신경 손상
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NervousImpairment].name
   kontekst: identyfikator tagu w tekstach: `[NervousImpairment]`
   limit: do 40 znaków
   EN: Nervous Impairment
   PL: Uszkodzenie Nerwów
968. [Słowo kluczowe [NervousImpairment] — opis] - 최댓값 : 30\n- 수치가 30이면, 흐트러진 다음 최대 체력의 25%만큼 고정 피해를 입고 이 효과 제거
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NervousImpairment].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack : 30\n- At 30 Stack, become Staggered; then, take fixed damage equal to 25% HP, and remove this effect
   PL: - Maks. wartość: 30\n- Przy wartości 30 wpada w przełamanie, otrzymuje stałe obrażenia równe 25% maks. HP i efekt znika
969. [Słowo kluczowe [NervousImpairment] — podsumowanie] 흐트러지고 큰 체력 피해를 입음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=NervousImpairment].summary
   limit: do 120 znaków
   EN: Become Staggered and take significant HP damage
   PL: Wpada w przełamanie i otrzymuje duże obrażenia HP
970. [Słowo kluczowe [WaitingforCommandMod] — nazwa] 명령 대기
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=WaitingforCommandMod].name
   kontekst: identyfikator tagu w tekstach: `[WaitingforCommandMod]`
   limit: do 40 znaków
   EN: Standby State
   PL: Oczekiwanie na Rozkaz
971. [Słowo kluczowe [WaitingforCommandMod] — opis] - 명령 대기 상태에서는 피해를 입기 전까지 공격 스킬을 사용하지 않음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=WaitingforCommandMod].desc
   limit: do 120 znaków
   EN: - When in Standby State, this unit does not use Attack Skills until it takes damage
   PL: - Czekając na rozkaz, nie używa umiejętności ataku, dopóki nie otrzyma obrażeń
972. [Słowo kluczowe [WaitingforCommandMod] — podsumowanie] 명령 대기 상태에서는 피해를 입기 전까지 공격 스킬을 사용하지 않음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=WaitingforCommandMod].summary
   limit: do 120 znaków
   EN: When in Standby State, this unit does not use Attack Skills until it takes damage
   PL: Czekając na rozkaz, nie używa umiejętności ataku, dopóki nie otrzyma obrażeń
973. [Słowo kluczowe [ParticipationMod] — nazwa] 참전
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=ParticipationMod].name
   kontekst: identyfikator tagu w tekstach: `[ParticipationMod]`
   limit: do 40 znaków
   EN: Combat-Ready State
   PL: Wejście do Walki
974. [Słowo kluczowe [ParticipationMod] — opis] - 피해를 받아 공격 스킬을 사용하는 상태로 돌입\n- 참전 상태에서 턴 시작 시,\n· 모든 적에게 신경 손상 3 부여\n· 속도 최솟값, 최댓값 3 증가\n· 잃은 체력 10%당 공격 레벨 증가 1 얻음 (최대 8)\n- 참전 상태에서 턴 종료 시, 최대 체력의 10%만큼 고정 체력 피해를 입음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=ParticipationMod].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - After taking damage, this unit has begun to use its Attack Skills.\n- Turn Start while in Combat-Ready State:\n· Inflict 3 Nervous Impairment to all enemies\n· Min & Max Speed +3\n· Gain 1 Offense Level Up for every 10% missing HP (max 8)\n- Turn End while in Combat-Ready State: take fixed damage equal to 10% HP
   PL: - Po otrzymaniu obrażeń przechodzi w stan używania umiejętności ataku\n- Po wejściu do walki, na początku tury:\n· nakłada na wszystkich wrogów Uszkodzenie nerwów 3\n· min. i maks. szybkość +3\n· za każde 10% utraconego HP zyskuje Wzrost Poziomu Ataku 1 (maks. 8)\n- Po wejściu do walki na koniec tury otrzymuje stałe obrażenia HP równe 10% maks. HP
975. [Słowo kluczowe [ParticipationMod] — podsumowanie] 피해를 받아 공격 스킬을 사용하는 상태로 돌입
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=ParticipationMod].summary
   limit: do 120 znaków
   EN: After taking damage, this unit begins to use its Attack Skills
   PL: Po otrzymaniu obrażeń zaczyna używać umiejętności ataku
976. [Słowo kluczowe [AbyssalVitality] — nazwa] 깊은 바다의 생명력
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=AbyssalVitality].name
   kontekst: identyfikator tagu w tekstach: `[AbyssalVitality]`
   limit: do 40 znaków
   EN: Abyssal Vitality
   PL: Witalność Głębin
977. [Słowo kluczowe [AbyssalVitality] — opis] - 최댓값 : 100\n- 특정 스킬 사용 시 소모됨\n- 소모될 때마다 그 수치만큼 자신의 정신력 회복
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=AbyssalVitality].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack : 100\n- Consumed when using certain Skills\n- Every time this effect is consumed, Heal SP on self by the amount consumed
   PL: - Maks. wartość: 100\n- Zużywana przy użyciu określonych umiejętności\n- Przy każdym zużyciu odzyskuje Poczytalność o zużytą wartość
978. [Słowo kluczowe [AbyssalVitality] — podsumowanie] 특정 스킬 사용 시 소모\n- 소모될 때마다 정신력 회복
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=AbyssalVitality].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Consumed when using certain Skills\n- Every time this effect is consumed, Heal SP
   PL: Zużywana przez określone umiejętności\n- Przy zużyciu odzyskuje Poczytalność
979. [Słowo kluczowe [IndelibleGoodwill] — nazwa] 지워지지 않을 선의
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=IndelibleGoodwill].name
   kontekst: identyfikator tagu w tekstach: `[IndelibleGoodwill]`
   limit: do 40 znaków
   EN: Indelible Compassion
   PL: Niezatarta Dobra Wola
980. [Słowo kluczowe [IndelibleGoodwill] — opis] - 턴 종료 시 보호막이 사라지지 않음 (피해, 효과로 사라지는 경우는 제외)\n- 보호막이 피격을 받아 파괴되면, 흐트러지고 다음 턴까지 취약 5 얻음\n- 흐트러짐 손상으로 흐트러지면, 다음 턴까지 취약 5 얻음\n- 이 버프 효과로 얻는 취약은 중첩되지 않음\n- 보호막 수치는 중첩 가능하며, 이 효과가 적용 중인 경우에는 보호막의 수치가 보호막 적용 대상의 최대 체력 50%를 넘을 수 없음\n- 이 효과는 보호막 관리 효과로 취급됨 (다른 보호막 관리 효과 적용 시, 교체됨)
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=IndelibleGoodwill].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This unit does not lose Shield at Turn End (unless removed by damage or certain effects)\n- When the Shield breaks due to getting hit, become Staggered and gain 5 Fragile until next turn\n- When becoming Staggered due to raised Stagger threshold, gain 5 Fragile until next turn\n- Fragile gained due to this buff's effects do not stack\n- Shield HP can stack, however; when this effect is active, the shield HP cannot be more than 50% of the Shielded unit's max HP\n- This effect counts as a 'Shield Management' effect. (replaced when gaining a different Shield Management effect)
   PL: - Tarcza nie znika na koniec tury (nie dotyczy znikania od obrażeń i efektów)\n- Gdy Tarcza zostanie rozbita ciosem, wpada w przełamanie i zyskuje Podatność 5 do następnej tury\n- Przy przełamaniu od obrażeń przełamania zyskuje Podatność 5 do następnej tury\n- Podatność z tego wzmocnienia się nie kumuluje\n- Tarcza się kumuluje, lecz pod tym efektem nie może przekroczyć 50% maks. HP osłanianego celu\n- Liczy się jako efekt zarządzania Tarczą (zastępuje go inny taki efekt)
981. [Słowo kluczowe [IndelibleGoodwill] — podsumowanie] 턴 종료 시 보호막이 사라지지 않음\n보호막이 파괴되면 크게 약해짐
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=IndelibleGoodwill].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Does not lose Shield at Turn End\nWhen the Shield breaks, become very fragile
   PL: Tarcza nie znika na koniec tury\nRozbicie Tarczy mocno osłabia
982. [Słowo kluczowe [ColdAirDOQ] — nazwa] 냉기
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=ColdAirDOQ].name
   kontekst: identyfikator tagu w tekstach: `[ColdAirDOQ]`
   limit: do 40 znaków
   EN: Cold
   PL: Mróz
983. [Słowo kluczowe [ColdAirDOQ] — opis] - 최댓값 : 3\n- 냉기 1당, 속도 1 감소\n- 스킬 종료 시 수치가 3이면, 우울 피해 20과 정신력 피해 20을 받고, 이번 턴과 다음 턴에 빙결 1 얻음 모든 효과 발동 후 냉기 소멸\n- 턴 종료 시 이번 턴에 마지막 기사를 공격하지 않았으면, 소멸
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=ColdAirDOQ].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Lose 1 Speed for every Cold Stack\n- If this unit has 3 Stacks after Skill End: take 20 Gloom damage and 20 SP damage; then, gain 1 Frozen this turn and next turn.\n- Cold Stack expires after all effects are activated\n- Turn End: if this unit did not attack The Last Knight, expires
   PL: - Maks. wartość: 3\n- Za każdy punkt Mrozu szybkość -1\n- Jeśli po umiejętności wartość wynosi 3, otrzymuje 20 pkt obrażeń od Przygnębienia i 20 pkt obrażeń Poczytalności, zyskuje Zamrożenie 1 w tej i następnej turze, a po wszystkich efektach Mróz znika\n- Znika na koniec tury, jeśli w tej turze nie zaatakowano Ostatniego Rycerza
984. [Słowo kluczowe [FreezingDOQ] — nazwa] 빙결
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=FreezingDOQ].name
   kontekst: identyfikator tagu w tekstach: `[FreezingDOQ]`
   limit: do 40 znaków
   EN: Frozen
   PL: Zamrożenie
985. [Słowo kluczowe [FreezingDOQ] — opis] - 특수 냉기\n- 이번 턴동안 행동할 수 없음\n- 체력이 1이 될 시 일부 스킬 발동을 무효화함
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=FreezingDOQ].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Cold\n- Cannot act for this turn\n- Certain Skill activations become nullified at 1 HP
   PL: - Specjalny Mróz\n- W tej turze nie może działać\n- Gdy HP spadnie do 1, unieważnia aktywację części umiejętności
986. [Słowo kluczowe [BloodborneDOQ] — nazwa] 기사의 피와 뼈
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=BloodborneDOQ].name
   kontekst: identyfikator tagu w tekstach: `[BloodborneDOQ]`
   limit: do 40 znaków
   EN: The Knight's Corpus
   PL: Krew i Kości Rycerza
987. [Słowo kluczowe [BloodborneDOQ] — opis] 받는 피해량 +80%
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=BloodborneDOQ].desc
   limit: do 120 znaków
   EN: Take +80% damage
   PL: Otrzymywane obrażenia +80%
988. [Słowo kluczowe [WeakenDOQ] — nazwa] 재난과 시련
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=WeakenDOQ].name
   kontekst: identyfikator tagu w tekstach: `[WeakenDOQ]`
   limit: do 40 znaków
   EN: Misery and Calamity
   PL: Klęski i Próby
989. [Słowo kluczowe [WeakenDOQ] — opis] - 공격 레벨 ?? 감소\n- 방어 레벨 ?? 감소
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=WeakenDOQ].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -??\n- Defense Level -??
   PL: - Poziom ataku -??\n- Poziom obrony -??
990. [Słowo kluczowe [DOQ_LowMorale] — nazwa] 군체 의식
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DOQ_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[DOQ_LowMorale]`
   limit: do 40 znaków
   EN: Hive Mind
   PL: Świadomość Kolonii
991. [Słowo kluczowe [DOQ_LowMorale] — opis] 모든 내성이 보통 상태가 됨
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DOQ_LowMorale].desc
   limit: do 120 znaków
   EN: All Resistances change to 'Normal'
   PL: Wszystkie odporności zmieniają się na Normę
992. [Słowo kluczowe [DOQ_LowMorale] — podsumowanie] 모든 내성이 보통 상태가 됨
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DOQ_LowMorale].summary
   (powtórzenie elementu 991 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
993. [Słowo kluczowe [DOQ_Panic] — nazwa] 군체 의식
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DOQ_Panic].name
   kontekst: identyfikator tagu w tekstach: `[DOQ_Panic]`
   (powtórzenie elementu 990 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
994. [Słowo kluczowe [DOQ_Panic] — opis] 모든 내성이 보통 상태가 됨\n스킬로 받는 화상, 출혈, 진동, 파열의 위력을 2배로 받음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DOQ_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All Resistances change to 'Normal'\nDouble the amount of Burn, Bleed, Tremor, and Rupture Potency gained due to Skill effects
   PL: Wszystkie odporności zmieniają się na Normę\nMoc Oparzenia, Krwawienia, Drżenia i Rozerwania z umiejętności x2
995. [Słowo kluczowe [DOQ_Panic] — podsumowanie] 모든 내성이 보통 상태가 됨\n스킬로 받는 화상, 출혈, 진동, 파열의 위력을 2배로 받음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DOQ_Panic].summary
   (powtórzenie elementu 994 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
996. [Słowo kluczowe [CallOfSea_LowMorale] — nazwa] 동족의 부름
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=CallOfSea_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[CallOfSea_LowMorale]`
   limit: do 40 znaków
   EN: Call of the Bloodkin
   PL: Zew Pobratymców
997. [Słowo kluczowe [CallOfSea_LowMorale] — opis] 턴 종료시 자신의 체력을 최대 체력의 3% 소모하여 자신을 포함한 모든 아군에게 다음 턴에 공격 위력 증가 1, 취약 1 부여
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=CallOfSea_LowMorale].desc
   limit: do 150 znaków
   EN: Turn End: consume 3% HP to apply 1 Attack Power Up and 1 Fragile to all allies, including this unit, next turn
   PL: Na koniec tury traci HP równe 3% maks. HP i nakłada na następną turę na wszystkich sojuszników (i siebie): Wzrost Mocy Ataku 1, Podatność 1
998. [Słowo kluczowe [CallOfSea_LowMorale] — podsumowanie] 체력을 소모하여 아군에게 공격 위력 증가, 취약 부여
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=CallOfSea_LowMorale].summary
   limit: do 120 znaków
   EN: Consume HP to apply Attack Power Up and Fragile to allies
   PL: Zużywa HP, by dać sojusznikom Wzrost Mocy Ataku i Podatność
999. [Słowo kluczowe [CallOfSea_Panic] — nazwa] 동족의 부름
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=CallOfSea_Panic].name
   kontekst: identyfikator tagu w tekstach: `[CallOfSea_Panic]`
   (powtórzenie elementu 996 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1000. [Słowo kluczowe [CallOfSea_Panic] — opis] 턴 종료시 자신의 체력을 최대 체력의 5% 소모하여 취약 1을 얻고 자신을 포함한 모든 아군에게 다음 턴에 공격 위력 증가 1, 취약 1 부여
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=CallOfSea_Panic].desc
   limit: do 170 znaków
   EN: Turn End: consume 5% HP and gain 1 Fragile to apply 1 Attack Power Up and 1 Fragile to all allies, including this unit, next turn
   PL: Na koniec tury traci 5% maks. HP, zyskuje Podatność 1 i nakłada na następną turę na sojuszników (i siebie): Wzrost Mocy Ataku 1, Podatność 1
1001. [Słowo kluczowe [CallOfSea_Panic] — podsumowanie] 체력을 소모하여 아군에게 공격 위력 증가, 취약 부여
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=CallOfSea_Panic].summary
   (powtórzenie elementu 998 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1002. [Słowo kluczowe [BitOfEmotion] — nazwa] 감정 공유
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=BitOfEmotion].name
   kontekst: identyfikator tagu w tekstach: `[BitOfEmotion]`
   limit: do 40 znaków
   EN: Emotional Connection
   PL: Dzielenie Emocji
1003. [Słowo kluczowe [BitOfEmotion] — opis] - 적에게 공격 적중 시, (50/스킬의 코인 수)% 확률로 사용한 스킬 속성의 E.G.O 자원 1개 얻음\n- 아군의 스킬 공격 종료 시 적이 사망했다면, 가장 적게 보유한 무작위 E.G.O 자원 2개 얻음\n- 이번 전투에서 다음 E.G.O 스킬 사용 시, 소모한 자원을 종류 별로 1개씩 획득 (오버클록 시, 2개씩 획득)\n· 영작오 홍루\n· 명령 : 용해 파우스트\n· 눈부시지 않은 영광 그레고르\n· 파도의 만가 이스마엘
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=BitOfEmotion].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Hit against enemies: (50 / # of Coins)% chance to gain 1 E.G.O resource corresponding to the used Skill's Affinity\n- When an enemy dies after an allied unit's Skill attack ends, gain 2 least-owned E.G.O Resources\n- In an Encounter, gain 1 E.G.O resource of each Affinity consumed when using the following E.G.O Skills (2 of each when using Overclocked Skills)\n· To Remain Oneself Hong Lu\n· Command : Meltdown Faust\n· Unbrilliant Glory Gregor\n· Tidal Elegy Ishmael
   PL: - Przy trafieniu wroga (50/liczba monet umiejętności)% szans na 1 zasób E.G.O typu użytej umiejętności\n- Jeśli po umiejętności ataku sojusznika wróg ginie, zyskuje 2 losowe zasoby E.G.O z najmniej zgromadzonych\n- Przy następnym użyciu umiejętności E.G.O w tej walce odzyskuje po 1 zużytym zasobie każdego typu (przy Overclocku po 2)\n· Wolę Być Sobą Hong Lu\n· Rozkaz: Stopienie Faust\n· Nieolśniewająca Chwała Gregor\n· Elegia Fal Ishmael
1004. [Słowo kluczowe [BitOfEmotion] — podsumowanie] 공격이 적중하거나 적 사망 시, E.G.O 자원 얻음\n특정 E.G.O 스킬 사용 시, E.G.O 자원 얻음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=BitOfEmotion].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Hit, or on enemyt death, gain E.G.O Resources\nWhen using certain E.G.O Skills, gain E.G.O Resources
   PL: Trafienie lub śmierć wroga daje zasoby E.G.O\nOkreślone umiejętności E.G.O dają zasoby E.G.O
1005. [Słowo kluczowe [WildernessSurvivalModule] — nazwa] 조력자 - 야외 생존 유닛
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=WildernessSurvivalModule].name
   kontekst: identyfikator tagu w tekstach: `[WildernessSurvivalModule]`
   limit: do 60 znaków
   EN: Little Handy - Wilderness Survival Module
   PL: Pomocnik - moduł przetrwania w terenie
1006. [Słowo kluczowe [WildernessSurvivalModule] — opis] - 최대 체력이 20% 증가하고 스킬, 패시브, 버프 효과로 회복하는 체력 회복량이 40%만큼 증가
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=WildernessSurvivalModule].desc
   limit: do 120 znaków
   EN: - Max HP +20%. Heal +40% more from Skills, Passives, and buff effects
   PL: - Maks. HP +20%, HP odzyskiwane z umiejętności, pasywek i wzmocnień +40%
1007. [Słowo kluczowe [WildernessSurvivalModule] — podsumowanie] 최대 체력과 체력 회복량이 증가
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=WildernessSurvivalModule].summary
   limit: do 120 znaków
   EN: Gain max HP and heal more
   PL: Większe maks. HP i odzyskiwanie HP
1008. [Słowo kluczowe [HousekeepingAssistantModule] — nazwa] 조력자 - 가사 보조 모듈
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=HousekeepingAssistantModule].name
   kontekst: identyfikator tagu w tekstach: `[HousekeepingAssistantModule]`
   limit: do 60 znaków
   EN: Little Handy - Housekeeping Assistant Module
   PL: Pomocnik - Moduł Pomocy Domowej
1009. [Słowo kluczowe [HousekeepingAssistantModule] — opis] - 성도의 손 사용 시, 다음 턴에 1회 추가로 발동\n- 턴 시작 시, 이번 전투 동안 성도의 손으로 명흔을 제거한 횟수만큼 공격 레벨 증가, 방어 레벨 증가 얻음 (각각 최대 4)
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=HousekeepingAssistantModule].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When activating the Hand of the Saint, it activates again once next turn\n- Turn Start: gain Offense Level Up and Defense Level Up equal to the number of times Nethersea Brand was removed by using the Hand of the Saint during this Encounter (max 4 each)
   PL: - Po użyciu Dłoni Świętego w następnej turze aktywuje się ona jeszcze 1 raz\n- Na początku tury zyskuje Wzrost Poziomu Ataku i Obrony o liczbę usunięć Piętna Otchłani Dłonią Świętego w tej walce (maks. po 4)
1010. [Słowo kluczowe [HousekeepingAssistantModule] — podsumowanie] 성도의 손 사용 시, 다음 턴에 1회 추가 발동\n명흔 제거한 횟수만큼 공격 레벨 증가, 방어 레벨 증가 얻음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=HousekeepingAssistantModule].summary
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When activating the Hand of the Saint, it activates again once next turn\nTurn Start: gain Offense Level Up and Defense Level Up equal to the number of times Nethersea Brand was removed
   PL: Dłoń Świętego działa jeszcze raz w następnej turze\nZyskuje Wzrost Poziomu Ataku i Obrony za usunięte Piętno Otchłani
1011. [Słowo kluczowe [IncrementalMotionFirmware] — nazwa] 조력자 - 운동 증량 펌웨어
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=IncrementalMotionFirmware].name
   kontekst: identyfikator tagu w tekstach: `[IncrementalMotionFirmware]`
   limit: do 60 znaków
   EN: Little Handy - Incremental Motion Firmware
   PL: Pomocnik - Firmware Zwiększający Ruchliwość
1012. [Słowo kluczowe [IncrementalMotionFirmware] — opis] - 모든 아군의 제일 앞에 있는 흐트러짐 선을 하나 제거\n- 흐트러질 경우, 1회에 한하여 다음 턴 시작 시 흐트러짐 상태에서 즉시 해제
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=IncrementalMotionFirmware].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Remove 1 highest Stagger threshold from every allied unit\n- When Staggered, immediately recover from Stagger at the start of the next turn (once)
   PL: - Usuwa jeden próg przełamania z przodu u wszystkich sojuszników\n- Po przełamaniu 1 raz natychmiast wychodzi z przełamania na początku następnej tury
1013. [Słowo kluczowe [IncrementalMotionFirmware] — podsumowanie] 흐트러짐 선 하나 제거\n흐트러질 시, 다음 턴에 흐트러짐 상태에서 즉시 해제
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=IncrementalMotionFirmware].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Remove one Stagger Threshold\nWhen Staggered, immediately recover next turn
   PL: Usuwa próg przełamania\nPrzełamanie mija w następnej turze
1014. [Słowo kluczowe [MiniDecontaminationKit] — nazwa] 조력자 - 얼룩 제거 세트
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=MiniDecontaminationKit].name
   kontekst: identyfikator tagu w tekstach: `[MiniDecontaminationKit]`
   limit: do 60 znaków
   EN: Little Handy - Mini Decontamination Kit
   PL: Pomocnik - zestaw do usuwania plam
1015. [Słowo kluczowe [MiniDecontaminationKit] — opis] - 명흔이 아군에게 더 이상 피해를 입히지 않고 신경 손상을 부여하지 않음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=MiniDecontaminationKit].desc
   limit: do 120 znaków
   EN: - Nethersea Brand no longer inflicts Nervous Impairment or deals damage to allies
   PL: - Piętno Otchłani nie zadaje sojusznikom obrażeń ani nie nakłada Uszkodzenia nerwów
1016. [Słowo kluczowe [MiniDecontaminationKit] — podsumowanie] 명흔이 아군에게 더 이상 피해를 입히지 않고 신경 손상을 부여하지 않음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=MiniDecontaminationKit].summary
   limit: do 120 znaków
   EN: Nethersea Brand no longer inflicts Nervous Impairment or deals damage to allies
   PL: Piętno Otchłani nie zadaje sojusznikom obrażeń ani nie nakłada Uszkodzenia nerwów
1017. [Słowo kluczowe [ExternalUpgradeModule] — nazwa] 조력자 - 외장 강화 장치
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=ExternalUpgradeModule].name
   kontekst: identyfikator tagu w tekstach: `[ExternalUpgradeModule]`
   limit: do 60 znaków
   EN: Little Handy - External Upgrade Module
   PL: Pomocnik - Zewnętrzny Moduł Wzmacniający
1018. [Słowo kluczowe [ExternalUpgradeModule] — opis] - 효과 획득 이후 3턴 동안 턴 시작 시 위력 증가 2, 피해량 증가 2 얻음 (대기 해제된 인격은 대기 해제된 턴부터 적용)
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=ExternalUpgradeModule].desc
   limit: do 210 znaków
   EN: - For 3 turns after gaining this effect: gain 2 Power Up and 2 Damage Up at the start of each turn (Substituting units earn it in the turn they Substitute in)
   PL: - Przez 3 tury po zyskaniu, na początku tury zyskuje Wzrost Mocy 2, Wzrost Obrażeń 2 (Tożsamości z rezerwy: od tury wejścia)
1019. [Słowo kluczowe [ExternalUpgradeModule] — podsumowanie] 효과 획득 후 3턴 동안 위력 증가, 피해량 증가 얻음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=ExternalUpgradeModule].summary
   limit: do 120 znaków
   EN: For 3 turns after gaining this effect: gain Power Up and Damage Up
   PL: Przez 3 tury zyskuje Wzrost Mocy i Obrażeń
1020. [Słowo kluczowe [DesireToSave_LowMorale] — nazwa] 선의의 마음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DesireToSave_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[DesireToSave_LowMorale]`
   limit: do 40 znaków
   EN: Heart of Compassion
   PL: Serce Dobrej Woli
1021. [Słowo kluczowe [DesireToSave_LowMorale] — opis] - 가하는 피해량이 (대상이 보유한 신경 손상/2)%만큼 증가 (최대 15%)\n턴 시작 시, 피해량 증가 1, 취약 2 얻음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DesireToSave_LowMorale].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +(Nervous Impairment on target / 2)% damage (max 15%)\n- Turn Start: gain 1 Damage Up and 2 Fragile
   PL: - Zadawane obrażenia +(Uszkodzenie nerwów celu/2)% (maks. 15%)\nNa początku tury zyskuje Wzrost Obrażeń 1, Podatność 2
1022. [Słowo kluczowe [DesireToSave_LowMorale] — podsumowanie] 대상의 신경 손상에 비례하여 피해량 증가
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DesireToSave_LowMorale].summary
   limit: do 120 znaków
   EN: Deal more damage based on Nervous Impairment on target
   PL: Obrażenia rosną z Uszkodzeniem nerwów celu
1023. [Słowo kluczowe [DesireToSave_Panic] — nazwa] 선의의 마음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DesireToSave_Panic].name
   kontekst: identyfikator tagu w tekstach: `[DesireToSave_Panic]`
   (powtórzenie elementu 1020 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1024. [Słowo kluczowe [DesireToSave_Panic] — opis] - 가하는 피해량이 (대상이 보유한 신경 손상)%만큼 증가 (최대 30%)\n- 턴 시작 시, 피해량 증가 2, 취약 3 얻음
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DesireToSave_Panic].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +(Nervous Impairment on target)% damage (max 30%)\n- Turn Start: gain 2 Damage Up and 3 Fragile
   PL: - Zadawane obrażenia +(Uszkodzenie nerwów celu)% (maks. 30%)\n- Na początku tury zyskuje Wzrost Obrażeń 2, Podatność 3
1025. [Słowo kluczowe [DesireToSave_Panic] — podsumowanie] 대상의 신경 손상에 비례하여 피해량 증가
   źródło: BattleKeywords-pilgrimage.json :: dataList[id=DesireToSave_Panic].summary
   (powtórzenie elementu 1022 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Słowa kluczowe bitwy — BattleKeywords-tkt-re
- plik gry: `BattleKeywords-tkt-re.json` (opisy wyświetlane w dymkach pomocy podczas walki)

1026. [Słowo kluczowe [AccumulatedPastSinner] — nazwa] 축적된 과거
   źródło: BattleKeywords-tkt-re.json :: dataList[id=AccumulatedPastSinner].name
   kontekst: identyfikator tagu w tekstach: `[AccumulatedPastSinner]`
   limit: do 40 znaków
   EN: Accumulated Past
   PL: Nagromadzona Przeszłość
1027. [Słowo kluczowe [AccumulatedPastSinner] — opis] - 최대값 : 12\n- 턴 시작시 수치 3 당, 합 위력 증가 1, 공격 레벨 증가 1 얻음
   źródło: BattleKeywords-tkt-re.json :: dataList[id=AccumulatedPastSinner].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 12\n- Turn Start: gain 1 Clash Power Up and 1 Offense Level Up for every 3 Stack
   PL: - Maks. wartość: 12\n- Na początku tury za każde 3 punkty wartości zyskuje Wzrost Siły Starcia 1, Wzrost Poziomu Ataku 1
1028. [Słowo kluczowe [OutisNoHat] — nazwa] 강력 징수 집행
   źródło: BattleKeywords-tkt-re.json :: dataList[id=OutisNoHat].name
   kontekst: identyfikator tagu w tekstach: `[OutisNoHat]`
   limit: do 40 znaków
   EN: Violent Collections
   PL: Egzekucja Poboru Siłowego
1029. [Słowo kluczowe [OutisNoHat] — opis] - 자신에게 신속이 있을 때, 자신의 기본 스킬로 얻는 자신의 진동 횟수 +1\n- 자신의 속도가 대상보다 빠르면, 피해량 (대상과의 속도 차이 x 3)% (최대 15%)
   źródło: BattleKeywords-tkt-re.json :: dataList[id=OutisNoHat].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If this unit has Haste, gain +1 more Tremor Count from its Base Skills\n- If this unit's Speed is faster than the target's, deal +(Speed difference x 3)% damage (max 15%)
   PL: - Mając Przyspieszenie, podstawowe umiejętności dają sobie licznik Drżenia +1\n- Przy szybkości większej niż u celu obrażenia +(różnica szybkości x 3)% (maks. 15%)

## Słowa kluczowe bitwy — BattleKeywords-tkt
- plik gry: `BattleKeywords-tkt.json` (opisy wyświetlane w dymkach pomocy podczas walki)

1030. [Słowo kluczowe [FusionVibration] — nazwa] 진폭 얽힘
   źródło: BattleKeywords-tkt.json :: dataList[id=FusionVibration].name
   kontekst: identyfikator tagu w tekstach: `[FusionVibration]`
   limit: do 40 znaków
   EN: Amplitude Entanglement
   PL: Splątanie Amplitud
1031. [Słowo kluczowe [FusionVibration] — opis] - 얽힘시키는 진동 효과와 대상의 진동 계열을 진동 - 중첩으로 합침.\n- 얽힘 시 기존 진동의 위력, 횟수가 유지됨.\n- 진동 - 중첩에 진폭 변환 발동 시 변환시키려는 진동 효과가 얽힘으로 적용됨.\n- 턴 종료시, 진동으로 변환됨
   źródło: BattleKeywords-tkt.json :: dataList[id=FusionVibration].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Fuses the effects of the Tremor type added by Amplitude Entanglement and the Tremor type currently on target together under Tremor - Superposition.\n- Potency and Count values do not change over Entanglement.\n- When triggering Amplitude Conversion on Tremor - Superposition, it activates as Amplitude Entanglement instead.\n- Turn End: converted into base Tremor.
   PL: - Splatany efekt Drżenia i Drżenia celu łączą się w Drżenie - Nakładanie.\n- Przy splątaniu moc i licznik dotychczasowego Drżenia zostają.\n- Przekształcenie Amplitudy na Drżeniu - Nakładaniu dodaje nowe Drżenie przez splątanie.\n- Na koniec tury zmienia się w Drżenie
1032. [Słowo kluczowe [VibrationNesting] — nazwa] 진동 - 중첩
   źródło: BattleKeywords-tkt.json :: dataList[id=VibrationNesting].name
   kontekst: identyfikator tagu w tekstach: `[VibrationNesting]`
   limit: do 40 znaków
   EN: Tremor - Superposition
   PL: Drżenie - Nakładanie
1033. [Słowo kluczowe [VibrationNesting] — opis] - 진폭 얽힘을 통해 얻을 수 얻을 수 있음.\n- 진폭 변환시 진동 - 중첩에 해당 특수 진동이 추가됨.
   źródło: BattleKeywords-tkt.json :: dataList[id=VibrationNesting].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gained through Amplitude Entanglement\n- When triggering Amplitude Conversion, add the effects of the resulting Tremor type to the list of active Tremor effects under Tremor - Superposition.
   PL: - Można je uzyskać przez Splątanie Amplitud.\n- Przy Przekształceniu Amplitudy Drżenie - Nakładanie przyjmuje dany specjalny rodzaj Drżenia.
1034. [Słowo kluczowe [VibrationDistribution] — nazwa] 진동 - 분배
   źródło: BattleKeywords-tkt.json :: dataList[id=VibrationDistribution].name
   kontekst: identyfikator tagu w tekstach: `[VibrationDistribution]`
   limit: do 40 znaków
   EN: Tremor - Distribution
   PL: Drżenie - Rozdział
1035. [Słowo kluczowe [VibrationDistribution] — opis] - 턴 종료 시 (아군 전체의 진동 횟수의 합 / 살아있는 아군 수)만큼 다음 턴에 공격 레벨 증가를 얻음 (최대 5)\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords-tkt.json :: dataList[id=VibrationDistribution].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Gain ((sum of all allies' Tremor Count) / (# of surviving allies)) Offense Level Up next turn (max 5)\n- When hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Na koniec tury zyskuje na następną turę Wzrost Poziomu Ataku (suma liczników Drżenia sojuszników / żywi sojusznicy) (maks. 5)\n- Trafienie umiejętnością z Wybuchem Drżenia zadaje obrażenia przełamania równe mocy efektu\n- Po turze licznik -1\n- (działają na to efekty zmieniające moc i licznik Drżenia)
1036. [Słowo kluczowe [TcorpSpecialInvestigator] — nazwa] T사 특별 수사관 배지
   źródło: BattleKeywords-tkt.json :: dataList[id=TcorpSpecialInvestigator].name
   kontekst: identyfikator tagu w tekstach: `[TcorpSpecialInvestigator]`
   limit: do 50 znaków
   EN: T Corp. Special Investigator Badge
   PL: Odznaka Specjalnego Śledczego T Corp.
1037. [Słowo kluczowe [TcorpSpecialInvestigator] — opis] - 체력이 0이 될 때, 체력이 1 미만으로 감소하지 않고, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제 (전투당 1회 발동)\n- 버프 효과 발동 시 다음 턴부터 5턴 동안 턴 시작 시 공격 위력 증가 2 얻음.
   źródło: BattleKeywords-tkt.json :: dataList[id=TcorpSpecialInvestigator].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: -When this unit takes lethal damage, their HP does not drop below 1, instantly heals 80% of their max HP, and recovers from Stagger. (Once per Encounter)\n- When this buff effect activates, starting next turn, this unit gains 2 Attack Power Up at every Turn Start for 5 turns.
   PL: - Gdy HP spadłoby do 0, nie spada poniżej 1, natychmiast odzyskuje 80% HP i wychodzi z przełamania (1 raz na walkę)\n- Po aktywacji przez 5 tur od następnej na początku tury zyskuje Wzrost Mocy Ataku 2.
1038. [Słowo kluczowe [VibrationChain] — nazwa] 진동 - 사슬
   źródło: BattleKeywords-tkt.json :: dataList[id=VibrationChain].name
   kontekst: identyfikator tagu w tekstach: `[VibrationChain]`
   limit: do 40 znaków
   EN: Tremor - Chain
   PL: Drżenie - Łańcuch
1039. [Słowo kluczowe [VibrationChain] — opis] - 진동 위력 10 당 합 위력 1 감소 (최대 3)\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords-tkt.json :: dataList[id=VibrationChain].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Lose 1 Clash Power for every 10 Tremor Potency on self (max 3)\n- When Hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Za każde 10 punktów mocy Drżenia siła starcia -1 (maks. 3)\n- Trafienie umiejętnością z Wybuchem Drżenia zadaje obrażenia przełamania równe mocy efektu\n- Po turze licznik -1\n- (działają na to efekty zmieniające moc i licznik Drżenia)
1040. [Słowo kluczowe [TimeRentalTwo] — nazwa] T사의 시간 대여
   źródło: BattleKeywords-tkt.json :: dataList[id=TimeRentalTwo].name
   kontekst: identyfikator tagu w tekstach: `[TimeRentalTwo]`
   limit: do 40 znaków
   EN: T Corp. Borrowed Time
   PL: Pożyczony Czas T Corp.
1041. [Słowo kluczowe [TimeRentalTwo] — opis] 턴 종료시\n-다음 턴에 신속, 합 위력 증가, 취약을 (시간 대여 횟수 - 1)만큼 얻음.\n- 횟수가 1이면, 턴 종료시 효과를 대신하여 다음 턴에 속박을 (시간 대여 위력-1) X 2만큼 얻음\n- 위력 1 증가, 횟수 1 감소\n- 가지고 있는 신속보다 속박이 많을 경우 시간 대여 해제, 흐트러짐 상태가 됨.
   źródło: BattleKeywords-tkt.json :: dataList[id=TimeRentalTwo].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End:\n- Gain (Borrowed Time Count - 1) Haste, Clash Power Up, and Fragile next turn.\n- At 1 Count, gain (2 x (Borrowed Time Stack - 1) Bind next turn instead.\n- Gain 1 Stack and lose 1 Count\n- If this unit has more Bind than it has Haste, the Borrowed Time effect expires and this unit gets Staggered.
   PL: Na koniec tury\n- zyskuje na następną turę Przyspieszenie, Wzrost Siły Starcia i Podatność (licznik pożyczki - 1).\n- Przy liczniku 1 zamiast tego zyskuje na następną turę Spętanie (moc pożyczki - 1) x 2\n- Moc +1, licznik -1\n- Gdy Spętania jest więcej niż Przyspieszenia, pożyczka się kończy i następuje przełamanie.
1042. [Słowo kluczowe [TimeAccumulation] — nazwa] 시간 누진
   źródło: BattleKeywords-tkt.json :: dataList[id=TimeAccumulation].name
   kontekst: identyfikator tagu w tekstach: `[TimeAccumulation]`
   limit: do 40 znaków
   EN: Time Delay
   PL: Progresja Czasu
1043. [Słowo kluczowe [TimeAccumulation] — opis] 이 효과가 있는 동안 피해를 받지 않고 저장함.\n턴 종료 시 1 감소\n턴 종료 시 수치가 1이면, 저장한 피해의 2배만큼 나태 피해를 주고 효과 제거\n이 효과가 존재할 때, 추가로 얻거나 갱신되지 않음
   źródło: BattleKeywords-tkt.json :: dataList[id=TimeAccumulation].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As long as this effect is active, damage dealt against this unit is stored and not taken.\nTurn End: reduce value by 1\nTurn End: If there is only 1 value left of this effect, the effect expires after dealing (2 x stored damage) Sloth damage to this unit\nWhen this effect is active, its value cannot be gained or be refreshed.
   PL: Dopóki trwa ten efekt, nie otrzymuje obrażeń, lecz je gromadzi.\nNa koniec tury -1\nJeśli na koniec tury wartość wynosi 1, otrzymuje obrażenia od Lenistwa równe 2x zgromadzonych i efekt znika\nDopóki trwa, nie można go zyskać ani odnowić
1044. [Słowo kluczowe [ParryingResultDown] — nazwa] 합 위력 감소
   źródło: BattleKeywords-tkt.json :: dataList[id=ParryingResultDown].name
   kontekst: identyfikator tagu w tekstach: `[ParryingResultDown]`
   limit: do 40 znaków
   EN: Clash Power Down
   PL: Spadek Siły Starcia
1045. [Słowo kluczowe [ParryingResultDown] — opis] 합 진행 시, 합 위력이 수치만큼 감소
   źródło: BattleKeywords-tkt.json :: dataList[id=ParryingResultDown].desc
   limit: do 120 znaków
   EN: In a Clash, lose Clash Power equal to the value
   PL: W starciu siła starcia maleje o wartość efektu
1046. [Słowo kluczowe [ParryingResultUp] — nazwa] 합 위력 증가
   źródło: BattleKeywords-tkt.json :: dataList[id=ParryingResultUp].name
   kontekst: identyfikator tagu w tekstach: `[ParryingResultUp]`
   limit: do 40 znaków
   EN: Clash Power Up
   PL: Wzrost Siły Starcia
1047. [Słowo kluczowe [ParryingResultUp] — opis] 합 진행 시, 합 위력이 수치만큼 증가
   źródło: BattleKeywords-tkt.json :: dataList[id=ParryingResultUp].desc
   limit: do 120 znaków
   EN: In a Clash, gain Clash Power equal to the value
   PL: W starciu siła starcia rośnie o wartość efektu
1048. [Słowo kluczowe [ParryingResultUp] — podsumowanie] 합 진행 시, 합 위력이 수치만큼 증가
   źródło: BattleKeywords-tkt.json :: dataList[id=ParryingResultUp].summary
   (powtórzenie elementu 1047 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1049. [Słowo kluczowe [LimitedTime] — nazwa] 빼앗은 시간
   źródło: BattleKeywords-tkt.json :: dataList[id=LimitedTime].name
   kontekst: identyfikator tagu w tekstach: `[LimitedTime]`
   limit: do 40 znaków
   EN: Stolen Time
   PL: Odebrany Czas
1050. [Słowo kluczowe [LimitedTime] — opis] - 턴 시작 시 수치가 200 이상이면, (수치 - 200)/50만큼 공격 레벨 증가, 방어 레벨 증가를 얻음.\n- 턴 시작 시 수치가 200 미만이면, (200 - 수치)/50 만큼 공격 레벨 감소, 방어 레벨 감소를 얻음.
   źródło: BattleKeywords-tkt.json :: dataList[id=LimitedTime].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: At 200+ value, gain (value - 200)/50 Offense Level Up & Defense Level Up.\n- Turn Start: At less than 200 value, gain (200 - value)/50 Offense Level Down & Defense Level Down.
   PL: - Jeśli na początku tury wartość wynosi co najmniej 200, zyskuje Wzrost Poziomu Ataku i Obrony (wartość - 200)/50.\n- Jeśli jest poniżej 200, zyskuje Spadek Poziomu Ataku i Obrony (200 - wartość)/50.
1051. [Słowo kluczowe [OwnTime] — nazwa] 분담 시간
   źródło: BattleKeywords-tkt.json :: dataList[id=OwnTime].name
   kontekst: identyfikator tagu w tekstach: `[OwnTime]`
   limit: do 40 znaków
   EN: Shared Time
   PL: Czas do Podziału
1052. [Słowo kluczowe [OwnTime] — opis] - 턴 시작 시 수치가 40 이상이면, (수치 - 40)/10 만큼 공격 레벨 증가, 방어 레벨 증가를 얻음.\n- 턴 시작 시 수치가 40 미만이면, (40 - 수치)/10 만큼 공격 레벨 감소, 방어 레벨 감소를 얻음.
   źródło: BattleKeywords-tkt.json :: dataList[id=OwnTime].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: At 40+ value, gain (value - 40)/10 Offense Level Up & Defense Level Up.\n- Turn Start: At less than 40 value, gain (40 - value)/10 Offense Level Down & Defense Level Down.
   PL: - Jeśli na początku tury wartość wynosi co najmniej 40, zyskuje Wzrost Poziomu Ataku i Obrony (wartość - 40)/10.\n- Jeśli jest poniżej 40, zyskuje Spadek Poziomu Ataku i Obrony (40 - wartość)/10.
1053. [Słowo kluczowe [EquitableDistribution] — nazwa] 시간 공동 분담 지출
   źródło: BattleKeywords-tkt.json :: dataList[id=EquitableDistribution].name
   kontekst: identyfikator tagu w tekstach: `[EquitableDistribution]`
   limit: do 40 znaków
   EN: Joint Time Expenditure
   PL: Wspólne Wydatkowanie Czasu
1054. [Słowo kluczowe [EquitableDistribution] — opis] 분담 시간이 소모될 때, 모든 뇌가 공정하게 시간을 지출함.
   źródło: BattleKeywords-tkt.json :: dataList[id=EquitableDistribution].desc
   limit: do 120 znaków
   EN: When spending Shared Time, the Brains spend an equal amount of time across the board.
   PL: Gdy zużywa się Czas do Podziału, wszystkie mózgi wydają czas sprawiedliwie.
1055. [Słowo kluczowe [UnfairDistribution] — nazwa] 내부 분열
   źródło: BattleKeywords-tkt.json :: dataList[id=UnfairDistribution].name
   kontekst: identyfikator tagu w tekstach: `[UnfairDistribution]`
   limit: do 40 znaków
   EN: Infighting
   PL: Wewnętrzny Rozłam
1056. [Słowo kluczowe [UnfairDistribution] — opis] 분담 시간이 소모될 때 각 뇌가 내키는대로 시간을 지출함.\n턴 시작 시 남은 시간이 동일하지 않은 부위의 수만큼 모든 부위가 보호를 잃음.
   źródło: BattleKeywords-tkt.json :: dataList[id=UnfairDistribution].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When spending Shared Time, the Brains no longer spend an equal amount of time across the board.\nTurn Start: all parts lose Protection equal to the number of Parts with different remaining Time values.
   PL: Gdy zużywa się Czas do Podziału, każdy mózg wydaje go wedle woli.\nNa początku tury wszystkie części tracą Ochronę za każdą część o innym pozostałym czasie.
1057. [Słowo kluczowe [TimeAcceleration] — nazwa] 시간 가속
   źródło: BattleKeywords-tkt.json :: dataList[id=TimeAcceleration].name
   kontekst: identyfikator tagu w tekstach: `[TimeAcceleration]`
   limit: do 40 znaków
   EN: Time Acceleration
   PL: Przyspieszenie Czasu
1058. [Słowo kluczowe [TimeAcceleration] — opis] - 자신의 속도 5 증가\n- 자신의 스킬이 강화됨.\n- 취약 1을 얻고, 진동 폭발, 스킬, 코인 효과로 받는 흐트러짐 손상이 50% 증가함.
   źródło: BattleKeywords-tkt.json :: dataList[id=TimeAcceleration].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 5 Speed\n- Enhances this unit's Skills.\n- Gain 1 Fragile; when Tremor Burst, Skill or Coin effect raises this unit's Stagger Threshold, it raises it by +50% more.
   PL: - Szybkość +5\n- Własne umiejętności zostają wzmocnione.\n- Zyskuje Podatność 1; obrażenia przełamania od Wybuchu Drżenia, umiejętności i monet +50%.
1059. [Słowo kluczowe [Yurodivy_LowMorale] — nazwa] 어긋난 단결
   źródło: BattleKeywords-tkt.json :: dataList[id=Yurodivy_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Yurodivy_LowMorale]`
   limit: do 40 znaków
   EN: Broken Unity
   PL: Wykoślawiona Jedność
1060. [Słowo kluczowe [Yurodivy_LowMorale] — opis] - 사기 저하\n취약 1 얻음. 피격시, 자신의 진동 횟수 1 증가. (최대 3회)
   źródło: BattleKeywords-tkt.json :: dataList[id=Yurodivy_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nGain 1 Fragile. Gain 1 Tremor Count when hit. (3 times max)
   PL: - Niskie morale\nZyskuje Podatność 1. Po przyjęciu ciosu licznik Drżenia +1. (maks. 3 razy)
1061. [Słowo kluczowe [Yurodivy_Panic] — nazwa] 어긋난 단결
   źródło: BattleKeywords-tkt.json :: dataList[id=Yurodivy_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Yurodivy_Panic]`
   (powtórzenie elementu 1059 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1062. [Słowo kluczowe [Yurodivy_Panic] — opis] - 패닉\n취약 2 얻음. 피격 시, 자신의 진동 횟수 2 증가. (최대 3회)
   źródło: BattleKeywords-tkt.json :: dataList[id=Yurodivy_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nGain 2 Fragile. Gain 2 Tremor Count when hit. (3 times max)
   PL: - Panika\nZyskuje Podatność 2. Po przyjęciu ciosu licznik Drżenia +2. (maks. 3 razy)
1063. [Słowo kluczowe [TimeKillerWatch] — nazwa] 시간 구제 대상
   źródło: BattleKeywords-tkt.json :: dataList[id=TimeKillerWatch].name
   kontekst: identyfikator tagu w tekstach: `[TimeKillerWatch]`
   limit: do 40 znaków
   EN: Time Rescue Target
   PL: Kandydat do Czasowego Zbawienia
1064. [Słowo kluczowe [TimeKillerWatch] — opis] 시간 가속 상태동안 시간 살인마의 공격 대상이 됨.
   źródło: BattleKeywords-tkt.json :: dataList[id=TimeKillerWatch].desc
   limit: do 120 znaków
   EN: Targeted by the Time Ripper while Time Acceleration is active.
   PL: W stanie Przyspieszenia Czasu staje się celem ataków Rozpruwacza Czasu.
1065. [Słowo kluczowe [UltraPrecisionTimeAcceleration] — nazwa] 초정밀 시간 가속
   źródło: BattleKeywords-tkt.json :: dataList[id=UltraPrecisionTimeAcceleration].name
   kontekst: identyfikator tagu w tekstach: `[UltraPrecisionTimeAcceleration]`
   limit: do 50 znaków
   EN: Microprecision Time Acceleration
   PL: Superprecyzyjne Przyspieszenie Czasu
1066. [Słowo kluczowe [UltraPrecisionTimeAcceleration] — opis] 수치만큼 자신의 속도 최저 기본값과 최고 기본값이 증가\n진동 위력, 횟수를 부여하거나, 진동 폭발 효과를 보유한 스킬의 기본 위력 +(수치), 적에게 가하는 피해량 +(수치 X 10)%, 적에게 진동 폭발로 가하는 흐트러짐 손상 (수치 X 10)% 증가 (E.G.O 스킬 포함)\n턴 종료 시 1 감소\n수치가 1이면, 0이 되지 않고 스테이지동안 유지됨
   źródło: BattleKeywords-tkt.json :: dataList[id=UltraPrecisionTimeAcceleration].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This unit gains base Min and Max Speed by Stack\nSkills that inflict Tremor Potency, Count, or trigger Tremor Burst: gain Base Power +(Stack), deal +(Stack x 10)% damage against enemies, and when raising Stagger Thresholds via Tremor Burst, increase the amount raised by (Stack x 10)% (including E.G.O Skills)\nReduced by 1 at Turn End\nAt 1 Stack, the Stack does not drop below 0, and is maintained through the Encounter.
   PL: Min. i maks. bazowa szybkość rośnie o wartość efektu\nUmiejętności nakładające moc lub licznik Drżenia albo z Wybuchem Drżenia: moc bazowa +(wartość), zadawane obrażenia +(wartość x 10)%, obrażenia przełamania od Wybuchu Drżenia +(wartość x 10)% (także E.G.O)\nNa koniec tury -1\nPrzy wartości 1 nie spada do 0 i trwa do końca etapu

## Słowa kluczowe bitwy — BattleKeywords-twth
- plik gry: `BattleKeywords-twth.json` (opisy wyświetlane w dymkach pomocy podczas walki)

1067. [Słowo kluczowe [BearClawWound] — nazwa] 찢긴 색채 [루주]
   źródło: BattleKeywords-twth.json :: dataList[id=BearClawWound].name
   kontekst: identyfikator tagu w tekstach: `[BearClawWound]`
   limit: do 40 znaków
   EN: Mauled Color [Rouge]
   PL: Rozdarta Barwa [Rouge]
1068. [Słowo kluczowe [BearClawWound] — opis] - 최댓값 : 9\n- 피격 시 수치 3당, 출혈 위력 1 얻음 (턴당 1회)\n- 턴 종료 시 다음 턴에 수치 4당 방어 레벨 감소 1 얻음 (최대 2)\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-twth.json :: dataList[id=BearClawWound].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 9\n- When hit, gain 1 Bleed Potency for every 3 Stack (once per turn)\n- Turn End: Gain 1 Defense Level Down next turn for every 4 Stack (max 2)\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 9\n- Po przyjęciu ciosu za każde 3 punkty wartości zyskuje Krwawienie 1 (1 raz na turę)\n- Na koniec tury za każde 4 punkty wartości zyskuje na następną turę Spadek Poziomu Obrony 1 (maks. 2)\n- Na koniec tury -1
1069. [Słowo kluczowe [BearClawWound] — tekst klimatyczny] ‘약지의 물감은 강화 문신과 재료가 같다는 말이 있죠. 한 번 새겨지면 색이 쉽게 빠지지 않고 지워지지 않으니까.’
   źródło: BattleKeywords-twth.json :: dataList[id=BearClawWound].flavor
   limit: do 240 znaków
   EN: 'Some say that the Ring's paint is made from the same base material as Augmentation Tattoos—they are both nigh-indelible pigments that take considerable effort to erase, let alone bleach.'
   PL: ‘Mówią, że farby Serdecznego Palca to ten sam materiał co tatuaże wzmacniające. Raz wyryte, nie blakną łatwo i nie dają się usunąć.’
1070. [Słowo kluczowe [EagleClawWound] — nazwa] 찢긴 색채 [블뢰]
   źródło: BattleKeywords-twth.json :: dataList[id=EagleClawWound].name
   kontekst: identyfikator tagu w tekstach: `[EagleClawWound]`
   limit: do 40 znaków
   EN: Mauled Color [Bleu]
   PL: Rozdarta Barwa [Bleu]
1071. [Słowo kluczowe [EagleClawWound] — opis] - 최댓값 : 9\n- 피격 시 수치 3당, 침잠 위력 1 얻음 (턴당 1회)\n- 턴 종료 시 수치가 5 이상이면, 정신력 5 감소\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-twth.json :: dataList[id=EagleClawWound].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 9\n- When hit, gain 1 Sinking Potency for every 3 Stack (once per turn)\n- Turn End: At 5+ Stack, lose 5 SP\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 9\n- Po przyjęciu ciosu za każde 3 punkty zyskuje Zatonięcie 1 (1 raz na turę)\n- Jeśli na koniec tury wartość to 5 lub więcej, Poczytalność -5\n- Na koniec tury -1
1072. [Słowo kluczowe [EagleClawWound] — tekst klimatyczny] ‘중지의 문신이 스스로 새겨 넣어 강화하는 것이라면, 약지의 문신은 대상에게 강제로 새겨 약화시키는 것일까?’
   źródło: BattleKeywords-twth.json :: dataList[id=EagleClawWound].flavor
   limit: do 200 znaków
   EN: 'If the Middle uses their tattoos for self-augmentation, does that make the Ring's tattoos more brands that, when forcibly applied, weaken their enemies?'
   PL: ‘Jeśli tatuaże Środkowego Palca wyrywa się na sobie, by się wzmocnić, to czy tatuaże Serdecznego Palca wyrywa się innym przemocą, by ich osłabić?’
1073. [Słowo kluczowe [BoldBrushstrokes] — nazwa] 과감한 터치
   źródło: BattleKeywords-twth.json :: dataList[id=BoldBrushstrokes].name
   kontekst: identyfikator tagu w tekstach: `[BoldBrushstrokes]`
   limit: do 40 znaków
   EN: Touche Hardie
   PL: Touche Hardie
1074. [Słowo kluczowe [BoldBrushstrokes] — opis] - 이 효과가 있는 동안 출혈과 침잠으로 인한 체력 피해와 정신력 피해를 2배로 받음\n- 턴 종료 시 1 감소\n- 최댓값 : 1
   źródło: BattleKeywords-twth.json :: dataList[id=BoldBrushstrokes].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - While this unit has this effect, double the amount of HP and SP damage this unit takes from Bleed and Sinking\n- Turn End: Lose 1 Stack\n- Max Stack: 1
   PL: - Dopóki trwa ten efekt, obrażenia HP i Poczytalności od Krwawienia i Zatonięcia x2\n- Na koniec tury -1\n- Maks. wartość: 1
1075. [Słowo kluczowe [BoldBrushstrokes] — tekst klimatyczny] “늑대의 발톱과 스라소니의 발톱, 그리고 잘 보이지 않는 여러 거북이의 발톱으로 디테일을 챙기다니… 과감하군요.”
   źródło: BattleKeywords-twth.json :: dataList[id=BoldBrushstrokes].flavor
   limit: do 160 znaków
   EN: "Wolven claws, lynx claws... and even those of turtles, so minuscule yet intricately arranged... What a bold expression."
   PL: “Dopracować detale pazurem wilka, pazurem rysia i ledwie widocznymi pazurami kilku żółwi… śmiałe.”
1076. [Słowo kluczowe [IntenseColors] — nazwa] 강렬한 색채
   źródło: BattleKeywords-twth.json :: dataList[id=IntenseColors].name
   kontekst: identyfikator tagu w tekstach: `[IntenseColors]`
   limit: do 40 znaków
   EN: Palette Vibrante
   PL: Palette Vibrante
1077. [Słowo kluczowe [IntenseColors] — opis] - 약지 소속에게 받는 피해량 +(수치x5)%\n· 대상이 약지 야수파 소속이면 효과가 강화되어, 대신 피해량 +(수치x10)%\n- 전투 시작 시 (수치+1)만큼 출혈, 침잠 얻고 출혈 횟수, 침잠 횟수 증가\n- 전투 종료 시 이 효과가 소멸되고 찢긴 색채 [루주], 찢긴 색채 [블뢰] 수치가 절반으로 감소 (소수점 버림)\n- 최댓값 : 4
   źródło: BattleKeywords-twth.json :: dataList[id=IntenseColors].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take +(Stack x 5)% damage from The Ring-faction units\n· If the attacker is in The Ring School of Fauvism faction, take +(Stack x 10)% damage instead\n- Combat Start: Gain (Stack +1) Bleed, Sinking, Bleed Count, and Sinking Count\n- Combat End: This effect expires. Halve Mauled Color [Rouge] and Mauled Color [Bleu] Stacks on this unit (rounded down)\n- Max Stack: 4
   PL: - Obrażenia otrzymywane od członków Serdecznego Palca +(wartość x 5)%\n· jeśli cel należy do fowizmu Serdecznego Palca, efekt silniejszy: zamiast tego +(wartość x 10)%\n- Na początku walki zyskuje Krwawienie i Zatonięcie (wartość + 1) oraz licznik Krwawienia i Zatonięcia\n- Na koniec walki efekt znika, a Rozdarta Barwa [Rouge] i [Bleu] maleją o połowę (w dół)\n- Maks. wartość: 4
1078. [Słowo kluczowe [FaubismWolfMask] — nazwa] 야수파 - 마스크 드 루
   źródło: BattleKeywords-twth.json :: dataList[id=FaubismWolfMask].name
   kontekst: identyfikator tagu w tekstach: `[FaubismWolfMask]`
   limit: do 40 znaków
   EN: Le Fauvisme - Masque de Loup
   PL: Fowizm - Masque De Loup
1079. [Słowo kluczowe [FaubismWolfMask] — opis] - 속도 최솟값, 최댓값 +1\n- 스킬로 부여하는 출혈, 침잠 위력 부여량 +1\n- 적중 전 대상에게 침잠이 없으면, 대상의 침잠 횟수 2 증가 (턴당 수감자별 1회)\n- 피격 직전 대상에게 출혈이 없으면, 대상의 출혈 횟수 2 증가 (턴당 수감자별 1회)
   źródło: BattleKeywords-twth.json :: dataList[id=FaubismWolfMask].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Inflict +1 more Bleed and Sinking Potency with Skills\n- Before hitting, if target does not have Sinking, inflict +2 Sinking Count (once per Sinner per turn)\n- Before Getting Hit, if target does not have Bleed, inflict +2 Bleed Count (once per Sinner per turn)
   PL: - Min. i maks. szybkość +1\n- Moc Krwawienia i Zatonięcia nakładana umiejętnościami +1\n- Jeśli przed trafieniem cel nie ma Zatonięcia, licznik Zatonięcia celu +2 (1 raz na turę na Grzesznika)\n- Jeśli tuż przed przyjęciem ciosu cel nie ma Krwawienia, licznik Krwawienia celu +2 (1 raz na turę na Grzesznika)
1080. [Słowo kluczowe [FaubismWolfMask] — tekst klimatyczny] “흑수, R사 혹은 다른 짐승을 이용한 무언가들과 야수파가 무엇이 다른가 싶을 수 있죠.”\n\n“흑수가 짐승을 몸에 박아 넣은 것이라면, 야수파는 덧씌워 입는 작품으로 표현해내는 것.”
   źródło: BattleKeywords-twth.json :: dataList[id=FaubismWolfMask].flavor
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "One might ask: What even distinguishes les Fauves from factions such as Heishous, R Corp. Packs, and more that incorporate beasts into their identities?"\n\n"A reasonable query, of that there is no doubt; to that I say we are distinguished by the transcendence of beastliness into artistic costumery, while the Heishous have mindlessly jammed it into their anatomies, disregarding their aesthetic qualities."
   PL: “Można by spytać, czym fowizm różni się od Heishou, R Corp. czy innych rzeczy korzystających z bestii.”\n\n“Heishou to bestia wbita w ciało, a fowizm wyraża ją jako dzieło, które się na siebie nakłada.”
1081. [Słowo kluczowe [FaubismWolfMaskBlooded] — nazwa] 야수파 - 마스크 드 루 앙상글랑테
   źródło: BattleKeywords-twth.json :: dataList[id=FaubismWolfMaskBlooded].name
   kontekst: identyfikator tagu w tekstach: `[FaubismWolfMaskBlooded]`
   limit: do 60 znaków
   EN: Le Fauvisme - Masque de Loup Ensanglanté
   PL: Fowizm - Masque de Loup Ensanglanté
1082. [Słowo kluczowe [FaubismWolfMaskBlooded] — opis] - 피해량 +20%, 모든 코인이 파괴 불가 코인으로 변경됨\n- 속도 최솟값, 최댓값 +1\n- 스킬로 부여하는 다음 부정적인 효과의 부여량 +1\n· 출혈 위력과 횟수\n· 침잠 위력과 횟수\n- 적중 전 대상에게 침잠이 없으면, 대상의 침잠 횟수 2 증가 (턴당 수감자별 3회)\n- 피격 직전 대상에게 출혈이 없으면, 대상의 출혈 횟수 2 증가 (턴당 수감자별 3회)
   źródło: BattleKeywords-twth.json :: dataList[id=FaubismWolfMaskBlooded].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +20% damage; convert all Coins into Unbreakable Coins\n- Min & Max Speed +1\n- Inflict +1 more of the following negative effects with Skills\n· Bleed Potency and Count\n· Sinking Potency and Count\n- Before hitting, if target does not have Sinking, inflict +2 Sinking Count (3 times per Sinner per turn)\n- Before Getting Hit, if target does not have Bleed, inflict +2 Bleed Count (3 times per Sinner per turn)
   PL: - Obrażenia +20%, wszystkie monety stają się Niezniszczalnymi Monetami\n- Min. i maks. szybkość +1\n- Umiejętności nakładają o 1 więcej następujących negatywnych efektów:\n· moc i licznik Krwawienia\n· moc i licznik Zatonięcia\n- Jeśli przed trafieniem cel nie ma Zatonięcia, licznik Zatonięcia celu +2 (3 razy na turę na Grzesznika)\n- Jeśli tuż przed przyjęciem ciosu cel nie ma Krwawienia, licznik Krwawienia celu +2 (3 razy na turę na Grzesznika)
1083. [Słowo kluczowe [FaubismWolfMaskBlooded] — tekst klimatyczny] 단순히 짐승 탈을 머리에 쓴다고 해서 야성이 일깨워지고 전투력이 상승하는 것은 아니다.\n탈 안에는 야수파의 물감으로 칠해진 수많은 바늘이 있어, 탈을 뒤집어쓰는 것만으로도 바늘들이 몸속으로 물감을 주입한다.\n\n약지의 물감. 결국 모든 약지는 물감을 사용할 수밖에 없다.
   źródło: BattleKeywords-twth.json :: dataList[id=FaubismWolfMaskBlooded].flavor
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: One does not simply awaken the power of one's inner ferity by donning a beastly mask.\nThe interior of each headgear worn by these artists is lined with a mat of needles dipped in the Fauvist paint, which is injected into the body upon equipment. \n\nThus is the paint of the Ring—and these artists, regardless of their School, are all bound to use it.
   PL: Samo włożenie zwierzęcej maski nie budzi dzikości i nie czyni nikogo silniejszym.\nWewnątrz maski tkwią niezliczone igły powleczone farbą fowizmu, toteż wystarczy ją naciągnąć, a igły wstrzykują farbę w ciało.\n\nFarby Serdecznego Palca. Koniec końców żaden Serdeczny Palec nie obejdzie się bez nich.
1084. [Słowo kluczowe [PanicChangeLock] — nazwa] 패닉 변경 불가
   źródło: BattleKeywords-twth.json :: dataList[id=PanicChangeLock].name
   kontekst: identyfikator tagu w tekstach: `[PanicChangeLock]`
   limit: do 40 znaków
   EN: Fixed Panic
   PL: Stała Panika
1085. [Słowo kluczowe [PanicChangeLock] — opis] - 패닉 유형을 변경하는 버프 획득 시, 패닉 유형이 변경되지 않는 대신 정신력이 없는 대상에게 부여되는 효과가 부여됨
   źródło: BattleKeywords-twth.json :: dataList[id=PanicChangeLock].desc
   limit: do 240 znaków
   EN: This unit's Panic Type does not change when inflicted with an effect that changes Panic Types. Instead, this unit is inflicted with an effect that is inflicted against Non-SP Units.
   PL: - Przy zyskaniu wzmocnienia zmieniającego typ paniki typ się nie zmienia, lecz nakładany jest efekt przeznaczony dla celów bez Poczytalności
1086. [Słowo kluczowe [Fauvism_Lowmorale] — nazwa] 떨어지는 영감
   źródło: BattleKeywords-twth.json :: dataList[id=Fauvism_Lowmorale].name
   kontekst: identyfikator tagu w tekstach: `[Fauvism_Lowmorale]`
   limit: do 40 znaków
   EN: Faltering Inspiration
   PL: Opadające Natchnienie
1087. [Słowo kluczowe [Fauvism_Lowmorale] — opis] - 사기 저하\n- 자신이 공격하는 대상에게 찢긴 색채가 있으면, 피해량 10% 증가\n- 취약 1 얻음
   źródło: BattleKeywords-twth.json :: dataList[id=Fauvism_Lowmorale].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- If target this unit attacks has Mauled Color, deal +10% damage\n- Gain 1 Fragile
   PL: - Niskie morale\n- Jeśli atakowany cel ma Rozdartą Barwę, obrażenia +10%\n- Zyskuje Podatność 1
1088. [Słowo kluczowe [Fauvism_Panic] — nazwa] 떨어지는 영감
   źródło: BattleKeywords-twth.json :: dataList[id=Fauvism_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Fauvism_Panic]`
   (powtórzenie elementu 1086 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1089. [Słowo kluczowe [Fauvism_Panic] — opis] - 패닉\n- 자신이 공격하는 대상에게 찢긴 색채가 있으면, 피해량 20% 증가\n- 취약 2 얻음
   źródło: BattleKeywords-twth.json :: dataList[id=Fauvism_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- If target this unit attacks has Mauled Color, deal +20% damage\n- Gain 2 Fragile
   PL: - Panika\n- Jeśli atakowany cel ma Rozdartą Barwę, obrażenia +20%\n- Zyskuje Podatność 2
1090. [Słowo kluczowe [FauvismDocent_Lowmorale] — nazwa] 충동적인 채색
   źródło: BattleKeywords-twth.json :: dataList[id=FauvismDocent_Lowmorale].name
   kontekst: identyfikator tagu w tekstach: `[FauvismDocent_Lowmorale]`
   limit: do 40 znaków
   EN: Coloriage Impulsif
   PL: Impulsywne Barwienie
1091. [Słowo kluczowe [FauvismDocent_Lowmorale] — opis] - 사기 저하\n- 자신이 공격하는 대상이 보유한 부정적인 효과 1개당, 피해량 +2.5% (최대 15%)\n- 취약 1 얻음
   źródło: BattleKeywords-twth.json :: dataList[id=FauvismDocent_Lowmorale].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal +2.5% damage for every type of negative effect on target this unit attacks (max 15%)\n- Gain 1 Fragile
   PL: - Niskie morale\n- Obrażenia +2,5% za każdy negatywny efekt atakowanego celu (maks. 15%)\n- Zyskuje Podatność 1
1092. [Słowo kluczowe [FauvismDocent_Panic] — nazwa] 충동적인 채색
   źródło: BattleKeywords-twth.json :: dataList[id=FauvismDocent_Panic].name
   kontekst: identyfikator tagu w tekstach: `[FauvismDocent_Panic]`
   (powtórzenie elementu 1090 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1093. [Słowo kluczowe [FauvismDocent_Panic] — opis] - 패닉\n- 자신이 공격하는 대상이 보유한 부정적인 효과 1개당, 피해량 +5% (최대 30%)\n- 취약 2 얻음
   źródło: BattleKeywords-twth.json :: dataList[id=FauvismDocent_Panic].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Deal +5% damage for every type of negative effect on target this unit attacks (max 30%)\n- Gain 2 Fragile
   PL: - Panika\n- Obrażenia +5% za każdy negatywny efekt atakowanego celu (maks. 30%)\n- Zyskuje Podatność 2
1094. [Słowo kluczowe [IndexPrescriptEnemy_0] — nazwa] 지령[쪽지] I
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_0].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptEnemy_0]`
   (powtórzenie elementu 347 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1095. [Słowo kluczowe [IndexPrescriptEnemy_0] — opis] 수감자를 공격하여 적중한다.\n\n- 턴 시작 시 지령의 가호가 0~2일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 3
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_0].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack and hit a Sinner.\n\n- Turn Start: At 0~2 Grace of the Prescript, gain this effect\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 3
   PL: Zaatakuj i traf Grzesznika.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 0-2\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 3
1096. [Słowo kluczowe [IndexPrescriptEnemy_0] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_0].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1097. [Słowo kluczowe [IndexPrescriptEnemy_1] — nazwa] 지령[쪽지] II
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_1].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptEnemy_1]`
   (powtórzenie elementu 350 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1098. [Słowo kluczowe [IndexPrescriptEnemy_1] — opis] 지령 대상을 공격하여 적중한다.\n\n- 턴 시작 시 지령의 가호가 3~5일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 6
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack and hit a Prescript's Target.\n\n- Turn Start: At 3~5 Grace of the Prescript, gain this effect\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 6
   PL: Zaatakuj i traf cel Nakazu.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 3-5\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 6
1099. [Słowo kluczowe [IndexPrescriptEnemy_1] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_1].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1100. [Słowo kluczowe [IndexPrescriptEnemy_2] — nazwa] 지령[쪽지] III
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_2].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptEnemy_2]`
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1101. [Słowo kluczowe [IndexPrescriptEnemy_2] — opis] 자신을 포함한 아군이 무작위 수감자를 흐트러뜨리거나 처치한다.\n\n- 턴 시작 시 지령의 가호가 6~8일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_2].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stagger or eliminate a random Sinner, either by you or your ally.\n\n- Turn Start: At 6~8 Grace of the Prescript, gain this effect\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Jednostka lub jej sojusznicy przełamią albo zabiją losowego Grzesznika.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 6-8\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 9
1102. [Słowo kluczowe [IndexPrescriptEnemy_2] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_2].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1103. [Słowo kluczowe [IndexPrescriptEnemy_3] — nazwa] 지령[쪽지] IV
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_3].name
   kontekst: identyfikator tagu w tekstach: `[IndexPrescriptEnemy_3]`
   (powtórzenie elementu 356 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1104. [Słowo kluczowe [IndexPrescriptEnemy_3] — opis] 모든 적을 처치한다. 기한은 다음 지령이 오기 전까지.\n\n- 턴 시작 시 지령의 가호가 9일 때 얻음
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_3].desc
   (powtórzenie elementu 357 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1105. [Słowo kluczowe [IndexPrescriptEnemy_3] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: BattleKeywords-twth.json :: dataList[id=IndexPrescriptEnemy_3].flavor
   (powtórzenie elementu 346 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1106. [Słowo kluczowe [KarmaOfIndexEnemy] — nazwa] 카르마
   źródło: BattleKeywords-twth.json :: dataList[id=KarmaOfIndexEnemy].name
   kontekst: identyfikator tagu w tekstach: `[KarmaOfIndexEnemy]`
   (powtórzenie elementu 359 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1107. [Słowo kluczowe [KarmaOfIndexEnemy] — opis] - 턴 시작 시\n· 수치 10당 방어 레벨 감소 1 얻음\n· 수치 20당 취약 1 얻음\n- 최대 100
   źródło: BattleKeywords-twth.json :: dataList[id=KarmaOfIndexEnemy].desc
   (powtórzenie elementu 388 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1108. [Słowo kluczowe [KarmaOfIndexEnemy] — tekst klimatyczny] 지령을 받고, 수행한다. 그것은 하나의 업이 되어, 돌고 돌아 축적되기 마련.
   źródło: BattleKeywords-twth.json :: dataList[id=KarmaOfIndexEnemy].flavor
   (powtórzenie elementu 361 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1109. [Słowo kluczowe [ResentmentSpiderDaughterTwo] — nazwa] <s>중지</s> - 원한
   źródło: BattleKeywords-twth.json :: dataList[id=ResentmentSpiderDaughterTwo].name
   kontekst: identyfikator tagu w tekstach: `[ResentmentSpiderDaughterTwo]`
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: <s>The Middle</s> - Grudge
   PL: <s>Środkowy Palec</s> - Uraza
1110. [Słowo kluczowe [ResentmentSpiderDaughterTwo] — opis] - 최댓값: 10\n- 특정 스킬 사용시 감소\n- 수치당 공격 레벨 +1, 방어 레벨 -2, 반격 스킬의 피해량 +5%\n- 최댓값일 시, 받는 피해량 +20%
   źródło: BattleKeywords-twth.json :: dataList[id=ResentmentSpiderDaughterTwo].desc
   (powtórzenie elementu 530 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1111. [Słowo kluczowe [ReinforcedTattooSpiderDaughterTwo] — nazwa] <s>중지식</s> 강화문신
   źródło: BattleKeywords-twth.json :: dataList[id=ReinforcedTattooSpiderDaughterTwo].name
   kontekst: identyfikator tagu w tekstach: `[ReinforcedTattooSpiderDaughterTwo]`
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: <s>The Middle Styled</s> Augmentation Tattoos
   PL: <s>Środkowego Palca</s> Tatuaż Wzmacniający
1112. [Słowo kluczowe [ReinforcedTattooSpiderDaughterTwo] — opis] - 최댓값: 3\n- 타격, 질투 속성의 피해량 +10%
   źródło: BattleKeywords-twth.json :: dataList[id=ReinforcedTattooSpiderDaughterTwo].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Deal +10% Blunt and Envy damage
   PL: - Maks. wartość: 3\n- Obrażenia od Uderzenia i Zazdrości +10%
1113. [Słowo kluczowe [HeatingWireOnSpiderTwo] — nazwa] 열선 ON
   źródło: BattleKeywords-twth.json :: dataList[id=HeatingWireOnSpiderTwo].name
   kontekst: identyfikator tagu w tekstach: `[HeatingWireOnSpiderTwo]`
   (powtórzenie elementu 543 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
1114. [Słowo kluczowe [HeatingWireOnSpiderTwo] — opis] 열선 스킬의 코인 적중시 출혈 위력 및 횟수 부여량 만큼 화상 위력 및 횟수 추가 부여
   źródło: BattleKeywords-twth.json :: dataList[id=HeatingWireOnSpiderTwo].desc
   limit: do 170 znaków
   EN: On Hit with Thermal Blade Skill Coins: Additionally inflict Burn Potency and Count equal to Bleed Potency and Count inflicted
   PL: Przy trafieniu monetą umiejętności Rozgrzanych Ostrzy dodatkowo nakłada Oparzenie o mocy i liczniku równych nakładanemu Krwawieniu
