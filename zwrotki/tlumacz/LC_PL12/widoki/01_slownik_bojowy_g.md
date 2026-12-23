# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika (część g) — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Statusy i efekty bojowe — Bufs-a1c9p3
- plik gry: `Bufs-a1c9p3.json`

1. [Status [MosesWhiteBreathMental] — nazwa] 하얀 숨 - 정신 보호
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesWhiteBreathMental].name
   kontekst: identyfikator statusu w tekstach: `[MosesWhiteBreathMental]`
   limit: do 50 znaków
   EN: White Breath - Safeguard the Mind
   PL: Biały Oddech - Ochrona Umysłu
2. [Status [MosesWhiteBreathMental] — opis] - 캐릭터의 기본 정신력 증가 조건에 의한 정신력 회복량 5 증가\n- 캐릭터의 기본 정신력 감소 조건에 의한 정신력 감소량 5 감소\n- 턴 종료시 1 감소
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesWhiteBreathMental].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Amount of SP healed due to the unit's 'Base factors increasing Sanity(SP)' increases by 5\n- Amount of SP lost due to the unit's 'Base factors decreasing Sanity(SP)' decreases by 5\n- Turn End: Lose 1 Stack
   PL: - Odzyskiwana Poczytalność z podstawowych warunków wzrostu tej postaci +5\n- Utrata Poczytalności z podstawowych warunków spadku tej postaci -5\n- Na koniec tury wartość -1
3. [Status [MosesRedBreathBody] — nazwa] 붉은 숨 - 육체 강화
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesRedBreathBody].name
   kontekst: identyfikator statusu w tekstach: `[MosesRedBreathBody]`
   limit: do 50 znaków
   EN: Red Breath - Strengthen the Body
   PL: Czerwony Oddech - Wzmocnienie Ciała
4. [Status [MosesRedBreathBody] — opis] - (자신의 정신력 / 10)만큼 공격 레벨, 방어 레벨이 증가함 (소수점 버림)\n- 턴 종료시 1 감소
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesRedBreathBody].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain +(SP/10) Offense Level and Defense Level (rounded down)\n- Turn End: Lose 1 Stack
   PL: - Poziom ataku i obrony +(własna Poczytalność / 10) (z zaokrągleniem w dół)\n- Na koniec tury wartość -1
5. [Status [MosesRedBreathShield] — nazwa] 붉은 숨 - 보호
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesRedBreathShield].name
   kontekst: identyfikator statusu w tekstach: `[MosesRedBreathShield]`
   limit: do 40 znaków
   EN: Red Breath - Protect
   PL: Czerwony Oddech - Ochrona
6. [Status [MosesRedBreathShield] — opis] - 턴 시작시 이번 턴 동안 보호막 30 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesRedBreathShield].desc
   limit: do 120 znaków
   EN: - Turn Start: Gain 30 Shield for this turn
   PL: - Na początku tury zyskuje na tę turę 30 pkt Tarczy
7. [Status [MosesPurpleBreathBind] — nazwa] 보라색 숨 - 히스테릭
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesPurpleBreathBind].name
   kontekst: identyfikator statusu w tekstach: `[MosesPurpleBreathBind]`
   limit: do 40 znaków
   EN: Purple Breath - Hysteria
   PL: Fioletowy Oddech - Histeria
8. [Status [MosesPurpleBreathBind] — opis] - 최댓값: 4\n- 턴 종료시 체력, 정신력 수치만큼 감소\n- 턴 종료시 모제스의 체력, 정신력 수치만큼 감소\n- 다음 턴에 취약 2, 속박 3, 더하기 코인 약화 3 얻음\n- 효과 발동시 1 감소
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesPurpleBreathBind].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Turn End: Lose HP and SP equal to Stack\n- Turn End: Moses loses HP and SP equal to Stack\n- Gain 2 Fragile, 3 Bind, and 3 Plus Coin Drop next turn\n- Lose 1 Stack when this effect is triggered
   PL: - Maks. wartość: 4\n- Na koniec tury traci HP i Poczytalność równe wartości\n- Na koniec tury HP i Poczytalność Moses maleją o wartość\n- W następnej turze Podatność 2, Spętanie 3, Osłabienie Monet Dodatnich 3\n- Po aktywacji wartość -1
9. [Status [MosesRedBreathCharge] — nazwa] 깊은 숨 - 붉은색
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesRedBreathCharge].name
   kontekst: identyfikator statusu w tekstach: `[MosesRedBreathCharge]`
   limit: do 40 znaków
   EN: Deep Breath - Red
   PL: Głęboki Oddech - Czerwień
10. [Status [MosesRedBreathCharge] — opis] - 최댓값: 3\n- <color=#ff6000><mark color=#ff000040><b><u>턴 종료시 최댓값이면, 강력한 스킬을 사용함</color></mark></b></u>\n- 특정 스킬 사용시 소모됨\n- 해당 버프가 있으면 패닉 상태가 되지 않음\n- 받는 피해 +(수치 x 20)%, 방어 레벨 수치만큼 감소\n- 턴 종료시 체력 피해 10, 정신력 피해 20 받음
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesRedBreathCharge].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Max Stack: 3\n- <color=#ff6000><mark color=#ff000040><b><u>Turn End: At Max Stack, use a powerful Skill</color></mark></b></u>\n- Consumed when using a certain Skill\n- Becomes immune to Panic under this effect\n- Take +(Stack x 20)% damage and lose Defense Level equal to Stack\n- Turn End: Take 10 HP damage and 20 SP damage
   PL: - Maks. wartość: 3\n- <color=#ff6000><mark color=#ff000040><b><u>Przy maks. wartości na koniec tury potężna umiejętność</color></mark></b></u>\n- Zużywają ją określone umiejętności\n- Nie wpada w Panikę\n- Otrzymywane obrażenia +(wartość x 20)%, poziom obrony -wartość\n- Na koniec tury -10 HP i -20 Poczytalności
11. [Status [MosesRedBreathCharge] — tekst klimatyczny] 깊게 가라앉아, 호흡 하나마다 붉은색의 표상을 떠올리며 숨을 삼킨다.
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesRedBreathCharge].flavor
   limit: do 120 znaków
   EN: Sink deeper and let the crimson images surface with every breath.
   PL: Zanurza się głęboko i z każdym wdechem przywołuje obraz czerwieni, łykając oddech.
12. [Status [MosesRedBreathAttack] — nazwa] 붉은 숨 - 내달리는 몸
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesRedBreathAttack].name
   kontekst: identyfikator statusu w tekstach: `[MosesRedBreathAttack]`
   limit: do 50 znaków
   EN: Red Breath - Push the Body's Limit
   PL: Czerwony Oddech - Ciało w Pędzie
13. [Status [MosesRedBreathAttack] — opis] - 공격 레벨 5 증가\n- 기본 스킬의 합 위력 +5
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesRedBreathAttack].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 5 Offense Level\n- Base Skill Clash Power +5
   PL: - Poziom ataku +5\n- Siła starcia podstawowych umiejętności +5
14. [Status [MosesSin] — nazwa] 신(心) - 모제스
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesSin].name
   kontekst: identyfikator statusu w tekstach: `[MosesSin]`
   limit: do 40 znaków
   EN: Shin (心) - Moses
   PL: Shin - Moses
15. [Status [MosesSin] — opis] - 방어 레벨 +3, 수비 위력 +2\n- 스킬 효과로 자신의 정신력을 감소했으면, 다음 턴에 보호를 (정신력 감소량 / 5)만큼 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesSin].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Defense Level +3, Defense Power +2\n- If this unit lost SP due to its Skill's SP loss effects, gain Protection equal to (SP lost / 5) next turn
   PL: - Poziom obrony +3, moc obrony +2\n- Jeśli efekt umiejętności obniżył własną Poczytalność, zyskuje na następną turę Ochronę równą (utracona Poczytalność / 5)
16. [Status [MosesWarPTSD] — nazwa] 그 날의 기억
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesWarPTSD].name
   kontekst: identyfikator statusu w tekstach: `[MosesWarPTSD]`
   limit: do 40 znaków
   EN: Memories of that Day
   PL: Wspomnienia Tamtego Dnia
17. [Status [MosesWarPTSD] — opis] - 기본 공격 레벨 -??\n- 기본 방어 레벨 -??\n- 턴 시작시 신속 5 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesWarPTSD].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Attack Level -??\n- Base Defense Level -??\n- Turn Start: Gain 5 Haste
   PL: - Bazowy poziom ataku -??\n- Bazowy poziom obrony -??\n- Na początku tury zyskuje Przyspieszenie 5
18. [Status [MosesMiddle_LowMorale] — nazwa] 돌이킬 수 없이 망가진 몸
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesMiddle_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[MosesMiddle_LowMorale]`
   limit: do 40 znaków
   EN: Body Broken Beyond Repair
   PL: Ciało Zniszczone Bezpowrotnie
19. [Status [MosesMiddle_LowMorale] — opis] - 사기 저하\n- 턴 시작시 에즈라, 베스파에게 수비 위력 증가 +2 부여, 취약 1 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesMiddle_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Fragile and apply +2 Defense Power Up to Ezra and Vespa
   PL: - Niskie morale\n- Na początku tury nakłada na Ezrę i Vespę Wzrost Mocy Obrony +2, zyskuje Podatność 1
20. [Status [MosesMiddle_Panic] — nazwa] 돌이킬 수 없이 망가진 몸
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesMiddle_Panic].name
   kontekst: identyfikator statusu w tekstach: `[MosesMiddle_Panic]`
   (powtórzenie elementu 18 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
21. [Status [MosesMiddle_Panic] — opis] - 패닉\n- 취약을 1 얻고, ‘숨 고르기’를 사용함
   źródło: Bufs-a1c9p3.json :: dataList[id=MosesMiddle_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 1 Fragile and use 'Steady the Breath'
   PL: - Panika\n- Zyskuje Podatność 1 i używa ‘Złapania oddechu’
22. [Status [EzraMiddle_LowMorale] — nazwa] 자기 방어 - 가면
   źródło: Bufs-a1c9p3.json :: dataList[id=EzraMiddle_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[EzraMiddle_LowMorale]`
   limit: do 40 znaków
   EN: Insecurity: Mask
   PL: Samoobrona - Maska
23. [Status [EzraMiddle_LowMorale] — opis] - 사기 저하\n- 공격 위력 감소 1 얻음\n- 방어 레벨 증가 2 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=EzraMiddle_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Attack Power Down\n- Gain 2 Defense Level Up
   PL: - Niskie morale\n- Zyskuje Spadek Mocy Ataku 1\n- Zyskuje Wzrost Poziomu Obrony 2
24. [Status [EzraMiddle_Panic] — nazwa] 자기 방어 - 가면
   źródło: Bufs-a1c9p3.json :: dataList[id=EzraMiddle_Panic].name
   kontekst: identyfikator statusu w tekstach: `[EzraMiddle_Panic]`
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Status [EzraMiddle_Panic] — opis] - 패닉\n- 공격 위력 감소 1 얻음\n- 방어 레벨 증가 3 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=EzraMiddle_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 1 Attack Power Down\n- Gain 3 Defense Level Up
   PL: - Panika\n- Zyskuje Spadek Mocy Ataku 1\n- Zyskuje Wzrost Poziomu Obrony 3
26. [Status [DimensionalBagEzraA] — nazwa] 차원가방 - 알라스 공방
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraA].name
   kontekst: identyfikator statusu w tekstach: `[DimensionalBagEzraA]`
   limit: do 50 znaków
   EN: Dimensional Bag - Allas Workshop
   PL: Teczka Wymiarowa - Warsztat Allas
27. [Status [DimensionalBagEzraA] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 알라스 공방 장갑\n- 다음 공방 무기: 네스터 공방 망치
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraA].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: Allas Workshop Gloves\n- Next Workshop weapon: Nester Workshop Hammer
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: rękawica Warsztatu Allas\n- Następna: młot Warsztatu Nester
28. [Status [DimensionalBagEzraA] — tekst klimatyczny] “여기 제품들은 하나같이 가속력이 빵! 하고 터져 나와서 시원시원해!”
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraA].flavor
   limit: do 140 znaków
   EN: "Everything from this Workshop kicks off the acceleration with a bang! It's super punchy and satisfying!"
   PL: “Wszystkie ich wyroby mają takie przyspieszenie, że aż łup! Czysta przyjemność!”
29. [Status [DimensionalBagEzraB] — nazwa] 차원가방 - 네스터 공방
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraB].name
   kontekst: identyfikator statusu w tekstach: `[DimensionalBagEzraB]`
   limit: do 50 znaków
   EN: Dimensional Bag - Nester Workshop
   PL: Teczka Wymiarowa - Warsztat Nester
30. [Status [DimensionalBagEzraB] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 네스터 공방 망치\n- 다음 공방 무기: 스크류 아틀리에제 드릴 망치
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraB].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: Nester Workshop Hammer\n- Next Workshop weapon: Screw Atelier Drill Hammer
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: młot Warsztatu Nester\n- Następna: młot wiertniczy Screw Atelier
31. [Status [DimensionalBagEzraB] — tekst klimatyczny] “이게 참… 타격이 들어가는 절묘한 타이밍에 버튼을 눌러주면 진동과 함께 무기의 충격 면적이 극대화되는데, 적응만 잘하면 재밌어!”
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraB].flavor
   limit: do 220 znaków
   EN: "Alright, so... Hit the button <i>right</i> as the strike lands, and bam! The vibration goes nuts and maximizes the area of the impact. It's a riot once you get the hang of it!"
   PL: “To jest… jak wciśniesz guzik w idealnym momencie uderzenia, broń zadrży i powierzchnia rażenia urośnie do maksimum. Jak się człowiek wprawi, to świetna zabawa!”
32. [Status [DimensionalBagEzraC] — nazwa] 차원가방 - 스크류 아틀리에
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraC].name
   kontekst: identyfikator statusu w tekstach: `[DimensionalBagEzraC]`
   limit: do 50 znaków
   EN: Dimensional Bag - Screw Atelier
   PL: Teczka Wymiarowa - Screw Atelier
33. [Status [DimensionalBagEzraC] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 스크류 아틀리에제 드릴 망치\n- 다음 공방 무기: 나미르 공방 건틀릿
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraC].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: Screw Atelier Drill Hammer\n- Next Workshop weapon: Namir Workshop Gauntlets
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: młot wiertniczy Screw Atelier\n- Następna: rękawica bojowa Warsztatu Namir
34. [Status [DimensionalBagEzraC] — tekst klimatyczny] “여기 걸 다룰 땐 조심해야 해. 잘못했다간, 휘두른 사람이 감전될 수도 있어!”
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraC].flavor
   limit: do 150 znaków
   EN: "Seriously, gotta be careful with this Workshop's babies. One bad slip and you'll end up zapping yourself instead!"
   PL: “Przy ich sprzęcie trzeba uważać. Jeden błąd i ten, kto macha, sam może oberwać prądem!”
35. [Status [DimensionalBagEzraD] — nazwa] 차원가방 - 나미르 공방
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraD].name
   kontekst: identyfikator statusu w tekstach: `[DimensionalBagEzraD]`
   limit: do 50 znaków
   EN: Dimensional Bag - Namir Workshop
   PL: Teczka Wymiarowa - Warsztat Namir
36. [Status [DimensionalBagEzraD] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 나미르 공방 건틀릿\n- 다음 공방 무기: 알라스 공방 장갑
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraD].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: Namir Workshop Gauntlets\n- Next Workshop weapon: Allas Workshop Gloves
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: rękawica bojowa Warsztatu Namir\n- Następna: rękawica Warsztatu Allas
37. [Status [DimensionalBagEzraD] — tekst klimatyczny] “G사 특이점인 구가 들어간 제품인데, 잘 쓰려면 공중에서 스위치를 눌러 발동시킨 다음, 무게로 찍어 눌러야 해. 제대로 꽂히면 진짜 아파!”
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraD].flavor
   limit: do 280 znaków
   EN: "Now this one's got G Corp.'s Singularity baked in—the Sphere! Here's how it works: You float up, pop the switch midair, and crush down with the weight of the gravity. Land a solid hit, and it's gonna be... brutal."
   PL: “Ma w środku kulę, czyli Osobliwość G Corp. Żeby dobrze jej użyć, wciskasz przełącznik w powietrzu, a potem wbijasz całym ciężarem. Jak trafi jak trzeba, to naprawdę boli!”
38. [Status [DimensionalBagEzraE] — nazwa] 차원가방 - 유리아 공방
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraE].name
   kontekst: identyfikator statusu w tekstach: `[DimensionalBagEzraE]`
   limit: do 50 znaków
   EN: Dimensional Bag - YuRia Atelier
   PL: Teczka Wymiarowa - Warsztat YuRia
39. [Status [DimensionalBagEzraE] — opis] - 현재 공방 무기: 유리아 공방 특제 수제작 골든 리트리버 전용 도끼
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraE].desc
   limit: do 120 znaków
   EN: - Current Workshop Weapon: YuRia Atelier Special Handmade Golden Retriever-Exclusive Axe
   PL: - Obecna broń: ręcznie robiona specjalność Warsztatu YuRia, topór wyłącznie dla golden retrievera
40. [Status [DimensionalBagEzraE] — tekst klimatyczny] “유리아? 지금은 독립해서 공방을 운영하고 있어. 예전보다 더 잘나간다더라.”\n“인형에서 사람 몸으로 되돌렸던 그 사건이 진짜 대박이었는데.”
   źródło: Bufs-a1c9p3.json :: dataList[id=DimensionalBagEzraE].flavor
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Oh, YuRia? Yeah, she's gone full solo now, and her Workshop—man, it's totally blowin' up."\n\n"Speaking of, I still remember her turning back from plush doll to human... Haha, that case sure was one hell of a bombshell."
   PL: “YuRia? Poszła na swoje i prowadzi własny warsztat. Podobno idzie jej lepiej niż kiedyś.”\n“A ta sprawa, jak z lalki przywrócono ludzkie ciało, to był dopiero hit.”
41. [Status [MiddleFingerEzraSin] — nazwa] 신(心) - 에즈라
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFingerEzraSin].name
   kontekst: identyfikator statusu w tekstach: `[MiddleFingerEzraSin]`
   limit: do 40 znaków
   EN: Shin (心) - Ezra
   PL: Shin - Ezra
42. [Status [MiddleFingerEzraSin] — opis] - 기본 방어 레벨 +2\n- 기본 공격 위력 +1, 수비 위력 +2\n- 모제스의 깊은 숨 - 붉은색 1당 에즈라, 베스파가 사용하는 원호 방어로 에즈라가 받는 정신력 회복량 +4 (최대 12)
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFingerEzraSin].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Defense Level +2\n- Base Attack Power +1, Defense Power +2\n- For every 'Deep Breath - Red' Stack on Moses, Ezra and Vespa's Assist Defense heals 4 more SP for Ezra (max 12)
   PL: - Bazowy poziom obrony +2\n- Bazowa moc ataku +1, moc obrony +2\n- Za każdy punkt efektu Głęboki Oddech - Czerwień u Moses odzyskiwana przez Ezrę Poczytalność z Osłaniania używanego przez Ezrę i Vespę +4 (maks. 12)
43. [Status [VengeanceBookSpider] — nazwa] 앙갚음 장부
   źródło: Bufs-a1c9p3.json :: dataList[id=VengeanceBookSpider].name
   kontekst: identyfikator statusu w tekstach: `[VengeanceBookSpider]`
   limit: do 40 znaków
   EN: The Book of Vengeance
   PL: Księga Zemsty
44. [Status [VengeanceBookSpider] — opis] 중지 아비 - 마티아스나 중지 제자 - 키라가 이 효과를 보유한 대상에게 스킬 적중시 정신력 회복 7 (스킬당 1회)
   źródło: Bufs-a1c9p3.json :: dataList[id=VengeanceBookSpider].desc
   limit: do 200 znaków
   EN: When The Middle Nursefather - Matthias or The Middle Apprentice - Kira uses a Skill to hit a target who has this effect, they heal 7 SP (once per Skill)
   PL: Gdy Ojciec Środkowego Palca - Matthias lub Uczennica Środkowego Palca - Kira trafi umiejętnością cel z tym efektem, odzyskuje 7 pkt Poczytalności (1 raz na umiejętność)
45. [Status [VengeanceBookSpider] — tekst klimatyczny] “네놈들… 즉결 처형이다.”
   źródło: Bufs-a1c9p3.json :: dataList[id=VengeanceBookSpider].flavor
   limit: do 120 znaków
   EN: "Bastards... Prepare to face complete and total extermination."
   PL: “Wy… dostaniecie egzekucję na miejscu.”
46. [Status [ResentmentSpider] — nazwa] 중지 - 원한
   źródło: Bufs-a1c9p3.json :: dataList[id=ResentmentSpider].name
   kontekst: identyfikator statusu w tekstach: `[ResentmentSpider]`
   limit: do 40 znaków
   EN: The Middle - Grudge
   PL: Środkowy Palec - Uraza
47. [Status [ResentmentSpider] — opis] - 최댓값: 10\n- 특정 스킬 사용시 감소\n- 수치당 공격 레벨 +1, 방어 레벨 -2, 반격 스킬의 피해량 +5%\n- 최댓값일 시, 받는 피해량 +20%
   źródło: Bufs-a1c9p3.json :: dataList[id=ResentmentSpider].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Reduced when using certain Skills\n- For every Stack, Offense Level +1, Defense Level -2, and Counter Skills deal +5% damage\n- At max Stack, take +20% damage
   PL: - Maks. wartość: 10\n- Maleje przy użyciu określonych umiejętności\n- Za każdy punkt wartości poziom ataku +1, poziom obrony -2, obrażenia Kontry +5%\n- Przy maks. wartości otrzymywane obrażenia +20%
48. [Status [ResentmentSpider] — tekst klimatyczny] 중지는 잊지 않아.
   źródło: Bufs-a1c9p3.json :: dataList[id=ResentmentSpider].flavor
   limit: do 120 znaków
   EN: The Middle never forgets.
   PL: Środkowy Palec nie zapomina.
49. [Status [ResentmentSpiderDaughter] — nazwa] 중지 - 원한
   źródło: Bufs-a1c9p3.json :: dataList[id=ResentmentSpiderDaughter].name
   kontekst: identyfikator statusu w tekstach: `[ResentmentSpiderDaughter]`
   (powtórzenie elementu 46 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
50. [Status [ResentmentSpiderDaughter] — opis] - 최댓값: 10\n- 특정 스킬 사용시 감소\n- 수치당 공격 레벨 +1, 방어 레벨 -2, 반격 스킬의 피해량 +5%\n- 최댓값일 시, 받는 피해량 +20%
   źródło: Bufs-a1c9p3.json :: dataList[id=ResentmentSpiderDaughter].desc
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
51. [Status [GotACompliment] — nazwa] 칭찬 받았다!
   źródło: Bufs-a1c9p3.json :: dataList[id=GotACompliment].name
   kontekst: identyfikator statusu w tekstach: `[GotACompliment]`
   limit: do 40 znaków
   EN: I Got Praised!
   PL: Pochwała!
52. [Status [GotACompliment] — opis] - 최댓값: 10\n- 스킬 2회 피격 시 1 감소\n- 수치 2당 기본 위력 +1\n- 수치당 참격, 타격 스킬의 피해량 +8%
   źródło: Bufs-a1c9p3.json :: dataList[id=GotACompliment].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Reduced by 1 when this unit is hit by 2 Skills\n- Base Power +1 for every 2 Stack\n- Slash and Blunt Skills deal +8% damage for every Stack
   PL: - Maks. wartość: 10\n- -1 po 2 przyjętych ciosach umiejętności\n- Za każde 2 punkty wartości moc bazowa +1\n- Za każdy punkt wartości obrażenia umiejętności Cięcia i Uderzenia +8%
53. [Status [DaughterEducationSpider] — nazwa] 잘 봐둬라 딸!
   źródło: Bufs-a1c9p3.json :: dataList[id=DaughterEducationSpider].name
   kontekst: identyfikator statusu w tekstach: `[DaughterEducationSpider]`
   limit: do 40 znaków
   EN: Check This Out, Kiddo!
   PL: Patrz uważnie, córcia!
54. [Status [DaughterEducationSpider] — opis] - 최댓값: 10\n- 스킬 2회 피격 시 1 감소\n- 수치 2당 기본 위력 +1\n- 수치당 참격, 타격 스킬의 피해량 +5%
   źródło: Bufs-a1c9p3.json :: dataList[id=DaughterEducationSpider].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Reduced by 1 when this unit is hit by 2 Skills\n- Base Power +1 for every 2 Stack\n- Slash and Blunt Skills deal +5% damage for every Stack
   PL: - Maks. wartość: 10\n- -1 po 2 przyjętych ciosach umiejętności\n- Za każde 2 punkty wartości moc bazowa +1\n- Za każdy punkt wartości obrażenia umiejętności Cięcia i Uderzenia +5%
55. [Status [ReinforcedTattooSpider] — nazwa] 중지 - 원한 문신 [<s>큰 형님</s>]
   źródło: Bufs-a1c9p3.json :: dataList[id=ReinforcedTattooSpider].name
   kontekst: identyfikator statusu w tekstach: `[ReinforcedTattooSpider]`
   limit: do 70 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: The Middle - Vengeance Tattoo [<s>Great Brother</s>]
   PL: Środkowy Palec - Tatuaż Zemsty [<s>Wielki Brat</s>]
56. [Status [ReinforcedTattooSpider] — opis] - 최댓값: 2\n- 턴 종료시 소멸\n- 타격, 질투 속성의 피해량 +10%
   źródło: Bufs-a1c9p3.json :: dataList[id=ReinforcedTattooSpider].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- Expires at Turn End\n- Deal +10% Blunt and Envy damage
   PL: - Maks. wartość: 2\n- Znika na koniec tury\n- Obrażenia od Uderzenia i Zazdrości +10%
57. [Status [ReinforcedTattooSpider] — tekst klimatyczny] 누구보다 의리를 잘 지켜 큰 형님이 되었지만, 검 하나 때문에 의리를 저버린 놈.
   źródło: Bufs-a1c9p3.json :: dataList[id=ReinforcedTattooSpider].flavor
   limit: do 150 znaków
   EN: A Great Brother whose prestige was secured by his loyalty; a fool who has abandoned that very thing over a sword.
   PL: Trzymał się lojalności lepiej niż ktokolwiek i został Wielkim Bratem, a potem zdradził ją dla jednego miecza.
58. [Status [ReinforcedTattooSpiderDaughter] — nazwa] 중지식 강화 문신
   źródło: Bufs-a1c9p3.json :: dataList[id=ReinforcedTattooSpiderDaughter].name
   kontekst: identyfikator statusu w tekstach: `[ReinforcedTattooSpiderDaughter]`
   limit: do 60 znaków
   EN: The Middle Styled Augmentation Tattoos
   PL: Wzmacniające Tatuaże Środkowego Palca
59. [Status [ReinforcedTattooSpiderDaughter] — opis] - 최댓값: 3\n- 턴 종료시 소멸\n- 타격, 질투 속성의 피해량 +10%
   źródło: Bufs-a1c9p3.json :: dataList[id=ReinforcedTattooSpiderDaughter].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Expires at Turn End\n- Deal +10% Blunt and Envy damage
   PL: - Maks. wartość: 3\n- Znika na koniec tury\n- Obrażenia od Uderzenia i Zazdrości +10%
60. [Status [HeatingWireOnSpider] — nazwa] 열선 ON
   źródło: Bufs-a1c9p3.json :: dataList[id=HeatingWireOnSpider].name
   kontekst: identyfikator statusu w tekstach: `[HeatingWireOnSpider]`
   limit: do 40 znaków
   EN: Thermal Blades ON
   PL: Rozgrzane Ostrza WŁ.
61. [Status [HeatingWireOnSpider] — opis] 열선 스킬의 코인 적중시 출혈 위력 및 횟수 부여량 만큼 화상 위력 및 횟수 추가 부여
   źródło: Bufs-a1c9p3.json :: dataList[id=HeatingWireOnSpider].desc
   limit: do 170 znaków
   EN: On Hit with Thermal Blade Skill Coins: additionally inflict Burn Potency and Count equal to Bleed Potency and Count inflicted
   PL: Przy trafieniu monetą umiejętności Rozgrzanych Ostrzy dodatkowo nakłada Oparzenie o mocy i liczniku równych nakładanemu Krwawieniu
62. [Status [HeatingWireOnSpider] — tekst klimatyczny] 아빠 거만큼은 아니지만, 내 검으로도 녹이면서 벨 수 있어! 하지만 아빠 거처럼 계속 켜둘 순 없어…
   źródło: Bufs-a1c9p3.json :: dataList[id=HeatingWireOnSpider].flavor
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It's not as good as papa's, but I can also slice and sizzle at the same time!\nBut unlike papa's, I gotta let it cool from time to time...
   PL: Nie tak jak miecz taty, ale moim też da się ciąć i topić! Tylko nie może być ciągle włączony jak taty…
63. [Status [HeatingWireOffSpider] — nazwa] 열선 OFF
   źródło: Bufs-a1c9p3.json :: dataList[id=HeatingWireOffSpider].name
   kontekst: identyfikator statusu w tekstach: `[HeatingWireOffSpider]`
   limit: do 40 znaków
   EN: Thermal Blades OFF
   PL: Rozgrzane Ostrza WYŁ.
64. [Status [HeatingWireOffSpider] — opis] 열선 스킬의 추가 효과가 발동되지 않음
   źródło: Bufs-a1c9p3.json :: dataList[id=HeatingWireOffSpider].desc
   limit: do 120 znaków
   EN: Additional effects of Thermal Blade Skills do not activate
   PL: Dodatkowe efekty umiejętności Rozgrzanych Ostrzy nie działają
65. [Status [HeatingWireOffSpider] — tekst klimatyczny] 검의 열선이 꺼져있다
   źródło: Bufs-a1c9p3.json :: dataList[id=HeatingWireOffSpider].flavor
   limit: do 120 znaków
   EN: The sword's thermal wires are deactivated.
   PL: Żarnik miecza jest wyłączony
66. [Status [MiddleFatherGuts] — nazwa] 초근성
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherGuts].name
   kontekst: identyfikator statusu w tekstach: `[MiddleFatherGuts]`
   limit: do 40 znaków
   EN: Ridiculous Grit
   PL: Niedorzeczny Hart Ducha
67. [Status [MiddleFatherGuts] — opis] - 받는 피해를 1로 고정함 (키워드 피해 포함)\n- 합 승리시 (합 횟수 x 5)만큼 정신력 추가로 오름 (최대 15)\n- 턴 종료시 자신의 스킬 효과로 이번 턴 정신력이 감소했으면, 다음 턴에 피해량 증가 3 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherGuts].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Reduce all incoming damage to 1 (including Keyword damages)\n- On Clash Win, heal (Clash count x 5) more SP (max 15)\n- Turn End: If this unit lost SP this turn due to its Skill effects, gain 3 Damage Up next turn
   PL: - Otrzymywane obrażenia zawsze wynoszą 1 (też od słów kluczowych)\n- Po wygranym starciu Poczytalność rośnie dodatkowo o (liczba starć x 5) (maks. 15)\n- Jeśli efekty własnych umiejętności obniżyły w tej turze Poczytalność, na koniec tury zyskuje na następną turę Wzrost Obrażeń 3
68. [Status [MiddleFatherGuts] — tekst klimatyczny] “신(心)이니 뭐니 다 필요 없어. 이 악물고 지금까지 새겨 온 모든 문신의 힘을 끌어 올리면, 신(心) 같은 기술 없이도 난 충분히 강하다.”
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherGuts].flavor
   limit: do 250 znaków
   EN: "I don't need some stupid crutch like that "Shin (心)" crap. I just gotta pull as much power as I can from these tattoos and grit my teeth, and I'll overpower your fancy little tricks no problem."
   PL: “Shin czy co innego, nic mi nie trzeba. Zacisnę zęby, wydobędę moc ze wszystkich wyrytych dotąd tatuaży, i będę dość silna bez takich sztuczek jak Shin.”
69. [Status [MiddleFingerDaddy_LowMorale] — nazwa] 광분
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFingerDaddy_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[MiddleFingerDaddy_LowMorale]`
   limit: do 40 znaków
   EN: Mad Rampage
   PL: Szaleńczy Amok
70. [Status [MiddleFingerDaddy_LowMorale] — opis] - 사기 저하\n턴 시작 시 공격 위력 증가 2, 방어 레벨 감소 4를 얻고,\n이전 턴에 받은 체력 피해량 30당 피해량 증가 1을 얻음 (최대 5)
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFingerDaddy_LowMorale].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: Gain 2 Attack Power Up and 4 Defense Level Down; gain 1 Damage Up for every 30 HP damage taken last turn (max 5)
   PL: - Niskie morale\nNa początku tury zyskuje Wzrost Mocy Ataku 2, Spadek Poziomu Obrony 4,\na za każde 30 pkt obrażeń HP z poprzedniej tury Wzrost Obrażeń 1 (maks. 5)
71. [Status [MiddleFingerDaddy_Panic] — nazwa] 광분
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFingerDaddy_Panic].name
   kontekst: identyfikator statusu w tekstach: `[MiddleFingerDaddy_Panic]`
   (powtórzenie elementu 69 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
72. [Status [MiddleFingerDaddy_Panic] — opis] - 패닉\n턴 시작 시 공격 위력 증가 3, 방어 레벨 감소 5를 얻고,\n이전 턴에 받은 체력 피해량 25당 피해량 증가 1을 얻음 (최대 5)
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFingerDaddy_Panic].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: Gain 3 Attack Power Up and 5 Defense Level Down; gain 1 Damage Up for every 25 HP damage taken last turn (max 5)
   PL: - Panika\nNa początku tury zyskuje Wzrost Mocy Ataku 3, Spadek Poziomu Obrony 5,\na za każde 25 pkt obrażeń HP z poprzedniej tury Wzrost Obrażeń 1 (maks. 5)
73. [Status [MiddleFingerDaughter_LowMorale] — nazwa] 흥분
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFingerDaughter_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[MiddleFingerDaughter_LowMorale]`
   limit: do 40 znaków
   EN: Fervor
   PL: Podniecenie
74. [Status [MiddleFingerDaughter_LowMorale] — opis] - 사기 저하\n턴 시작 시 방어 레벨 감소 2을 얻고,\n이전 턴에 받은 체력 피해량 30당 피해량 증가 1을 얻음 (최대 5)
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFingerDaughter_LowMorale].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nTurn Start: Gain 2 Defense Level Down; gain 1 Damage Up for every 30 HP damage taken last turn (max 5)
   PL: - Niskie morale\nNa początku tury zyskuje Spadek Poziomu Obrony 2,\na za każde 30 pkt obrażeń HP z poprzedniej tury Wzrost Obrażeń 1 (maks. 5)
75. [Status [MiddleFingerDaughter_Panic] — nazwa] 흥분
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFingerDaughter_Panic].name
   kontekst: identyfikator statusu w tekstach: `[MiddleFingerDaughter_Panic]`
   (powtórzenie elementu 73 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
76. [Status [MiddleFingerDaughter_Panic] — opis] - 패닉\n턴 시작 시 공격 위력 증가 1,방어 레벨 감소 3를 얻고,\n이전 턴에 받은 체력 피해량 25당 피해량 증가 1을 얻음 (최대 5)
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFingerDaughter_Panic].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nTurn Start: Gain 1 Attack Power Up and 3 Defense Level Down; gain 1 Damage Up for every 25 HP damage taken last turn (max 5)
   PL: - Panika\nNa początku tury zyskuje Wzrost Mocy Ataku 1, Spadek Poziomu Obrony 3,\na za każde 25 pkt obrażeń HP z poprzedniej tury Wzrost Obrażeń 1 (maks. 5)
77. [Status [HumanBoneTheRings] — nazwa] 생체 재료(뼈)
   źródło: Bufs-a1c9p3.json :: dataList[id=HumanBoneTheRings].name
   kontekst: identyfikator statusu w tekstach: `[HumanBoneTheRings]`
   limit: do 40 znaków
   EN: Corpus Ingredient (Bones)
   PL: Materiał z Ciała (Kości)
78. [Status [HumanBoneTheRings] — opis] - 최댓값: 206\n- 특수 충전 (위력 고정)
   źródło: Bufs-a1c9p3.json :: dataList[id=HumanBoneTheRings].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 206\n- Unique Charge (fixed Potency)
   PL: - Maks. wartość: 206\n- Specjalny Ładunek (stała moc)
79. [Status [HumanBloodTheRings] — nazwa] 생체 재료(피)
   źródło: Bufs-a1c9p3.json :: dataList[id=HumanBloodTheRings].name
   kontekst: identyfikator statusu w tekstach: `[HumanBloodTheRings]`
   limit: do 40 znaków
   EN: Corpus Ingredient (Blood)
   PL: Materiał z Ciała (Krew)
80. [Status [HumanBloodTheRings] — opis] - 최댓값: 5\n- 특수 충전 (위력 고정)
   źródło: Bufs-a1c9p3.json :: dataList[id=HumanBloodTheRings].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Unique Charge (fixed Potency)
   PL: - Maks. wartość: 5\n- Specjalny Ładunek (stała moc)
81. [Status [LivingSpecimenTheRings] — nazwa] 신체관극
   źródło: Bufs-a1c9p3.json :: dataList[id=LivingSpecimenTheRings].name
   kontekst: identyfikator statusu w tekstach: `[LivingSpecimenTheRings]`
   limit: do 40 znaków
   EN: Corpus Theater
   PL: Teatr Ciał
82. [Status [LivingSpecimenTheRings] — opis] - 버프, 체력, 정신력이 갱신되지 않는 행동 불가능 상태가 되고, 이 캐릭터와 연결된 신체관극이 생성됨
   źródło: Bufs-a1c9p3.json :: dataList[id=LivingSpecimenTheRings].desc
   limit: do 170 znaków
   EN: - Enter an 'immobilized' state where this unit's buffs, HP, and SP cannot be changed. Forms a Corpus Theater connected to this unit
   PL: - Stan unieruchomienia, w którym wzmocnienia, HP i Poczytalność się nie zmieniają; powstaje Teatr Ciał połączony z tą postacią
83. [Status [MineTheRings] — nazwa] 작품명: 티비아
   źródło: Bufs-a1c9p3.json :: dataList[id=MineTheRings].name
   kontekst: identyfikator statusu w tekstach: `[MineTheRings]`
   limit: do 40 znaków
   EN: Artwork: Tibia
   PL: Tytuł Dzieła: Tibia
84. [Status [MineTheRings] — opis] - 턴 시작 시, 위력 증가 4, 참격 위력 증가 2 얻음\n- 공격 스킬로 출혈 부여 시, 출혈 위력 2 추가 부여
   źródło: Bufs-a1c9p3.json :: dataList[id=MineTheRings].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 4 Power Up and 2 Slash Power Up\n- When inflicting Bleed with Attack Skills, inflict 2 more Bleed Potency
   PL: - Na początku tury zyskuje Wzrost Mocy 4, Wzrost Mocy Cięcia 2\n- Przy nakładaniu Krwawienia umiejętnością ataku dodatkowo nakłada Krwawienie 2
85. [Status [ObservationTheRings] — nazwa] 조망
   źródło: Bufs-a1c9p3.json :: dataList[id=ObservationTheRings].name
   kontekst: identyfikator statusu w tekstach: `[ObservationTheRings]`
   limit: do 40 znaków
   EN: Viewing the Tableau
   PL: Oglądanie Obrazu
86. [Status [ObservationTheRings] — opis] - 기본 공격 레벨 20 감소\n- 기본 방어 레벨 20 감소\n- 수감자 및 조력자의 퇴각 관련 기능이 작동하지 않음\n- 약지 제자가 전투 가능 상태면, 턴 시작 시 보호 7 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=ObservationTheRings].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -20\n- Base Defense Level -20\n- The Sinners & Assist Units' Retreat-related abilities do not activate\n- Turn Start: Gain 7 Protection if The Ring Apprentice has not retreated from this Encounter
   PL: - Bazowy poziom ataku -20\n- Bazowy poziom obrony -20\n- Funkcje wycofania Grzeszników i jednostek wsparcia nie działają\n- Jeśli Uczeń Serdecznego Palca może walczyć, na początku tury zyskuje Ochronę 7
87. [Status [ObservationTheRings] — tekst klimatyczny] “갤러리에서 작품을 감상할 때는 느긋하고 여유롭게. 서두르지 않는 것이 중요하답니다.”
   źródło: Bufs-a1c9p3.json :: dataList[id=ObservationTheRings].flavor
   limit: do 180 znaków
   EN: "The appreciation of artwork in a gallery calls for unhurried contemplation. Please remember—impatience dulls the appreciation of art."
   PL: “Dzieła w galerii ogląda się powoli i na spokojnie. Ważne, by się nie spieszyć.”
88. [Status [RedemptionTheRings] — nazwa] 재료가 떨어지는 상처
   źródło: Bufs-a1c9p3.json :: dataList[id=RedemptionTheRings].name
   kontekst: identyfikator statusu w tekstach: `[RedemptionTheRings]`
   limit: do 40 znaków
   EN: Ingredient-shedding Wound
   PL: Rana Gubiąca Materiał
89. [Status [RedemptionTheRings] — opis] 스킬 사용 시, 공격 레벨 감소 2 얻음 (턴당 최대 3회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RedemptionTheRings].desc
   limit: do 120 znaków
   EN: Gain 2 Offense Level Down when using a Skill (max 3 times per turn)
   PL: Przy użyciu umiejętności zyskuje Spadek Poziomu Ataku 2 (maks. 3 razy na turę)
90. [Status [SpecimenTheRings] — nazwa] 전시회의 완성
   źródło: Bufs-a1c9p3.json :: dataList[id=SpecimenTheRings].name
   kontekst: identyfikator statusu w tekstach: `[SpecimenTheRings]`
   limit: do 40 znaków
   EN: The Exhibition is Complete!
   PL: Wystawa Ukończona
91. [Status [SpecimenTheRings] — opis] 모든 수감자 및 조력자가 신체관극이 되면 전투에서 패배함
   źródło: Bufs-a1c9p3.json :: dataList[id=SpecimenTheRings].desc
   limit: do 120 znaków
   EN: Lose the Encounter when all Sinners and Assist Units fall under the effect of Corpus Theater
   PL: Jeśli wszyscy Grzesznicy i jednostki wsparcia staną się Teatrem Ciał, walka jest przegrana
92. [Status [SpecimenTheRings] — tekst klimatyczny] 모든 살과 근육이 있어야 할 그곳 그 제자리에.
   źródło: Bufs-a1c9p3.json :: dataList[id=SpecimenTheRings].flavor
   limit: do 130 znaków
   EN: That precise, delicate spot where all elements of flesh and muscles are arranged to perfection.
   PL: Wszystkie mięśnie i ciało tam, gdzie ich miejsce.
93. [Status [KAmpouleA1C94TH] — nazwa] 비상용 K사 앰플
   źródło: Bufs-a1c9p3.json :: dataList[id=KAmpouleA1C94TH].name
   kontekst: identyfikator statusu w tekstach: `[KAmpouleA1C94TH]`
   limit: do 40 znaków
   EN: K Corp. Emergency Ampule
   PL: Awaryjna Ampułka K Corp.
94. [Status [KAmpouleA1C94TH] — opis] 자신을 제외한 아군이 생존했을 때, 자신의 체력이 0이 되는 피해를 받으면, 아래 효과 발동\n- 흐트러짐 상태면, 흐트러짐 상태 해제\n- 체력 전부 회복\n- 아군이 보유한 모든 비상용 K사 앰플 수치 1 감소\n- 이 효과는 인격/EGO 패시브로 체력이 1 미만으로 감소하지 않는 효과보다 우선적으로 발동함
   źródło: Bufs-a1c9p3.json :: dataList[id=KAmpouleA1C94TH].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: If at least one ally other than this unit is alive, activate the following effects upon taking damage that would reduce this unit's HP to 0:\n- If Staggered, recover from Stagger\n- Fully heal HP\n- All allies lose 1 K Corp. Emergency Ampule\n- This effect activates before the "X does not reduce HP below 1" effects from Identities & E.G.O Passives
   PL: Gdy żyje inny sojusznik, a HP ma spaść do 0, aktywuje się:\n- wyjście z przełamania, jeśli w nim jest\n- odzyskanie całego HP\n- wartość każdej Awaryjnej Ampułki K Corp. u sojuszników -1\n- Ten efekt ma pierwszeństwo przed pasywkami Tożsamości/E.G.O, które nie pozwalają HP spaść poniżej 1
95. [Status [LanternHohenheimBigBird] — nazwa] 램프
   źródło: Bufs-a1c9p3.json :: dataList[id=LanternHohenheimBigBird].name
   kontekst: identyfikator statusu w tekstach: `[LanternHohenheimBigBird]`
   limit: do 40 znaków
   EN: Lamp
   PL: Lampa
96. [Status [LanternHohenheimBigBird] — opis] - 최댓값: 20\n- 다음 턴에 수치 2당 속박 1 얻음 (최대 10)\n- 턴 종료 시 다음 턴에 (수치 / 자신의 슬롯 수)만큼 자신의 각 슬롯의 도발치 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=LanternHohenheimBigBird].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Gain 1 Bind for every 2 Stack next turn (max 10)\n- Turn End: Gain +(Stack / # of this unit's Slot) Aggro to each of this unit's Skill Slot next turn
   PL: - Maks. wartość: 20\n- W następnej turze za każde 2 punkty wartości zyskuje Spętanie 1 (maks. 10)\n- Na koniec tury zwiększa w następnej turze Prowokację każdego własnego slotu o (wartość / liczba własnych slotów)
97. [Status [DelusionHohenheimBigBird] — nazwa] 현혹
   źródło: Bufs-a1c9p3.json :: dataList[id=DelusionHohenheimBigBird].name
   kontekst: identyfikator statusu w tekstach: `[DelusionHohenheimBigBird]`
   limit: do 40 znaków
   EN: Dazzle
   PL: Oczarowanie
98. [Status [DelusionHohenheimBigBird] — opis] - 턴 시작 시 흐트러짐 상태가 아니면, 마지막 스킬 슬롯에 장착한 공격 스킬은 대상 변경 불가 스킬이 되고, 호엔하임을 우선 공격함\n- 효과가 발동된 턴 종료 시 효과 소멸
   źródło: Bufs-a1c9p3.json :: dataList[id=DelusionHohenheimBigBird].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: If this unit is not Staggered, the Attack Skill equipped in this unit's last Skill Slot prioritizes Hohenheim and cannot be redirected\n- This effect expires at the end of the turn it is activated
   PL: - Jeśli na początku tury nie jest w przełamaniu, umiejętność ataku w ostatnim slocie nie może zmienić celu i atakuje najpierw Hohenheima\n- Efekt znika na koniec tury, w której się aktywował
99. [Status [LvUpHohenheimBigBird] — nazwa] E.G.O 감응도 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=LvUpHohenheimBigBird].name
   kontekst: identyfikator statusu w tekstach: `[LvUpHohenheimBigBird]`
   limit: do 40 znaków
   EN: E.G.O Attunement Boost
   PL: Wzrost dostrojenia E.G.O
100. [Status [LvUpHohenheimBigBird] — opis] - 기본 공격 레벨 15 증가\n- 기본 방어 레벨 15 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=LvUpHohenheimBigBird].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +15\n- Base Defense Level +15
   PL: - Bazowy poziom ataku +15\n- Bazowy poziom obrony +15
101. [Status [LvUpHohenheimBigBird_Over] — nazwa] E.G.O 감응도 과잉
   źródło: Bufs-a1c9p3.json :: dataList[id=LvUpHohenheimBigBird_Over].name
   kontekst: identyfikator statusu w tekstach: `[LvUpHohenheimBigBird_Over]`
   limit: do 40 znaków
   EN: E.G.O Attunement Overload
   PL: Przesyt Dostrojenia E.G.O
102. [Status [LvUpHohenheimBigBird_Over] — opis] - 기본 공격 레벨 15 증가\n- 기본 방어 레벨 15 증가\n- 턴 종료 시 램프를 20이 되도록 얻고, 얻은 수치 1당 체력 2, 정신력 1 소모 (이 효과로 체력이 1 미만이 되지 않음)
   źródło: Bufs-a1c9p3.json :: dataList[id=LvUpHohenheimBigBird_Over].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +15\n- Base Defense Level +15\n- Turn End: Increase Lamp Stack to 20; lose 2 HP and 1 SP for every Stack gained (this effect does not reduce this unit's HP below 1)
   PL: - Bazowy poziom ataku +15\n- Bazowy poziom obrony +15\n- Na koniec tury zyskuje Lampę do 20 i za każdy zdobyty punkt traci 2 pkt HP i 1 pkt Poczytalności (ten efekt nie obniża HP poniżej 1)
103. [Status [LvUpHohenheimBigBird_Over] — tekst klimatyczny] 추출된 E.G.O의 힘을 무리하게 끌어내고 있다.
   źródło: Bufs-a1c9p3.json :: dataList[id=LvUpHohenheimBigBird_Over].flavor
   limit: do 120 znaków
   EN: Overdrawing the power of the Extracted E.G.O.
   PL: Moc wydobytego E.G.O jest wyciągana na siłę.
104. [Status [HohenheimBigBird_LowMorale] — nazwa] 쏟아지는 잠
   źródło: Bufs-a1c9p3.json :: dataList[id=HohenheimBigBird_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[HohenheimBigBird_LowMorale]`
   limit: do 40 znaków
   EN: Wave of Somnolence
   PL: Napływająca Senność
105. [Status [HohenheimBigBird_LowMorale] — opis] - 사기 저하\n- 스킬로 얻는 램프 획득량 1 감소
   źródło: Bufs-a1c9p3.json :: dataList[id=HohenheimBigBird_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 fewer Lamp from Skills
   PL: - Niskie morale\n- Lampa zyskiwana z umiejętności -1
106. [Status [HohenheimBigBird_Panic] — nazwa] 쏟아지는 잠
   źródło: Bufs-a1c9p3.json :: dataList[id=HohenheimBigBird_Panic].name
   kontekst: identyfikator statusu w tekstach: `[HohenheimBigBird_Panic]`
   (powtórzenie elementu 104 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
107. [Status [HohenheimBigBird_Panic] — opis] - 패닉\n- 한 턴 동안 행동하지 않음
   źródło: Bufs-a1c9p3.json :: dataList[id=HohenheimBigBird_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Does not act for this turn
   PL: - Panika\n- Nie działa przez 1 turę
108. [Status [LvUpFireFly] — nazwa] E.G.O 감응도 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=LvUpFireFly].name
   kontekst: identyfikator statusu w tekstach: `[LvUpFireFly]`
   (powtórzenie elementu 99 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
109. [Status [LvUpFireFly] — opis] - 기본 공격 레벨 10 증가\n- 기본 방어 레벨 10 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=LvUpFireFly].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +10\n- Base Defense Level +10
   PL: - Bazowy poziom ataku +10\n- Bazowy poziom obrony +10
110. [Status [LvUpFireFly_Over] — nazwa] E.G.O 감응도 과잉
   źródło: Bufs-a1c9p3.json :: dataList[id=LvUpFireFly_Over].name
   kontekst: identyfikator statusu w tekstach: `[LvUpFireFly_Over]`
   (powtórzenie elementu 101 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
111. [Status [LvUpFireFly_Over] — opis] - 기본 공격 레벨 10 증가\n- 기본 방어 레벨 10 증가\n- 턴 종료 시, 화상 4 얻음. 정신력 5 소모
   źródło: Bufs-a1c9p3.json :: dataList[id=LvUpFireFly_Over].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +10\n- Base Defense Level +10\n- Turn End: Gain 4 Burn and lose 5 SP
   PL: - Bazowy poziom ataku +10\n- Bazowy poziom obrony +10\n- Na koniec tury zyskuje Oparzenie 4. Traci 5 pkt Poczytalności
112. [Status [LvUpFireFly_Over] — tekst klimatyczny] 추출된 E.G.O의 힘을 무리하게 끌어내고 있다.
   źródło: Bufs-a1c9p3.json :: dataList[id=LvUpFireFly_Over].flavor
   (powtórzenie elementu 103 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
113. [Status [LCEFireFly_LowMorale] — nazwa] 열화침식
   źródło: Bufs-a1c9p3.json :: dataList[id=LCEFireFly_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[LCEFireFly_LowMorale]`
   limit: do 40 znaków
   EN: Degraded Corrosion
   PL: Degradująca Korozja
114. [Status [LCEFireFly_LowMorale] — opis] - 사기 저하\n- 턴 시작 시 취약 1 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=LCEFireFly_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Podatność 1
115. [Status [LCEFireFly_Panic] — nazwa] 열화침식
   źródło: Bufs-a1c9p3.json :: dataList[id=LCEFireFly_Panic].name
   kontekst: identyfikator statusu w tekstach: `[LCEFireFly_Panic]`
   (powtórzenie elementu 113 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
116. [Status [LCEFireFly_Panic] — opis] - 패닉\n- 턴 시작 시 취약 1, 화상 5 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=LCEFireFly_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 1 Fragile and 5 Burn
   PL: - Panika\n- Na początku tury zyskuje Podatność 1, Oparzenie 5
117. [Status [Cubism_LowMorale] — nazwa] 한물간 예술
   źródło: Bufs-a1c9p3.json :: dataList[id=Cubism_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Cubism_LowMorale]`
   limit: do 40 znaków
   EN: Outmoded Art
   PL: Przebrzmiała Sztuka
118. [Status [Cubism_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 공격 레벨 증가 1 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=Cubism_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Offense Level Up
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Poziomu Ataku 1
119. [Status [Cubism_Panic] — nazwa] 한물간 예술
   źródło: Bufs-a1c9p3.json :: dataList[id=Cubism_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Cubism_Panic]`
   (powtórzenie elementu 117 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
120. [Status [Cubism_Panic] — opis] - 패닉\n- 턴 시작 시, 공격 레벨 증가 2 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=Cubism_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Offense Level Up
   PL: - Panika\n- Na początku tury zyskuje Wzrost Poziomu Ataku 2
121. [Status [FutureEyeOn] — nazwa] 예지안
   źródło: Bufs-a1c9p3.json :: dataList[id=FutureEyeOn].name
   kontekst: identyfikator statusu w tekstach: `[FutureEyeOn]`
   limit: do 40 znaków
   EN: Eye of Precognition
   PL: Oko Przewidywania
122. [Status [FutureEyeOn] — opis] - 최댓값: 30\n- 합 위력 +2\n- 턴 시작 시 10 증가\n- 턴 시작 시 (수치/4)만큼 정신력 회복
   źródło: Bufs-a1c9p3.json :: dataList[id=FutureEyeOn].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Clash Power +2\n- Turn Start: Gain 10 Stack\n- Turn Start: Heal (Stack / 4) SP
   PL: - Maks. wartość: 30\n- Siła starcia +2\n- Na początku tury +10\n- Na początku tury odzyskuje Poczytalność równą (wartość / 4)
123. [Status [FutureEyeOn] — tekst klimatyczny] ‘마법처럼 미래를 보여 주는 건 아니다. 이 눈은 시야에 들어온 모든 것을 분석해 앞으로 다가올 찰나의 순간을 예측해 주는 계산기에 가깝다.’
   źródło: Bufs-a1c9p3.json :: dataList[id=FutureEyeOn].flavor
   limit: do 290 znaków
   EN: "The eye does not possess some supernatural power that shows its user the destined future. It is more akin to a computing device that analyzes everything it sees and provides the most likely scenario in the upcoming instant."
   PL: ‘To nie magia ukazująca przyszłość. To oko bliższe jest kalkulatorowi, który analizuje wszystko w polu widzenia i przewiduje nadchodzące ułamki sekundy.’
124. [Status [FutureEyeOff] — nazwa] 예지안 과열
   źródło: Bufs-a1c9p3.json :: dataList[id=FutureEyeOff].name
   kontekst: identyfikator statusu w tekstach: `[FutureEyeOff]`
   limit: do 50 znaków
   EN: Eye of Precognition - Overheat
   PL: Przegrzane Oko Przewidywania
125. [Status [FutureEyeOff] — opis] - 최댓값: 30\n- 공격 스킬로 가하는 피해량 -20%\n- 가속탄을 소모하는 스킬의 모든 코인이 파괴 불가 코인으로 변경됨\n- 턴 시작 시 10 증가\n- 수치가 30이면, ‘예지안’으로 변환
   źródło: Bufs-a1c9p3.json :: dataList[id=FutureEyeOff].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Attack Skills deal -20% damage\n- Convert all Coins on Skills that spend Acceleration Round to Unbreakable Coins\n- Turn Start: Gain 10 Stack\n- At 30 Stack, convert into "Eye of Precognition"
   PL: - Maks. wartość: 30\n- Obrażenia zadawane umiejętnościami ataku -20%\n- Wszystkie monety umiejętności zużywających Nabój Przyspieszający stają się Niezniszczalnymi Monetami\n- Na początku tury +10\n- Przy wartości 30 zmienia się w ‘Oko Przewidywania’
126. [Status [LookingFuture] — nazwa] 가속하는 미래
   źródło: Bufs-a1c9p3.json :: dataList[id=LookingFuture].name
   kontekst: identyfikator statusu w tekstach: `[LookingFuture]`
   limit: do 40 znaków
   EN: Accelerating Future
   PL: Przyspieszająca Przyszłość
127. [Status [LookingFuture] — opis] - 최댓값: 10\n- 수치 1당, 합 위력 +1\n- 수치 5당, 코인 위력 +1\n- 스킬 종료 시 소멸
   źródło: Bufs-a1c9p3.json :: dataList[id=LookingFuture].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Clash Power +1 for every Stack\n- Coin Power +1 for every 5 Stack\n- Expires at Skill End
   PL: - Maks. wartość: 10\n- Za każdy punkt wartości siła starcia +1\n- Za każde 5 punktów wartości moc monety +1\n- Znika po użyciu umiejętności
128. [Status [LookingFuture] — tekst klimatyczny] 합을 더 오래, 더 많이 맞댈수록 팔레르모는 가속한다.
   źródło: Bufs-a1c9p3.json :: dataList[id=LookingFuture].flavor
   limit: do 120 znaków
   EN: The Palermitan Style is known to accelerate the longer a duel lasts.
   PL: Im dłużej i częściej krzyżują się starcia, tym bardziej Palermo przyspiesza.
129. [Status [ObsessionAndGreed] — nazwa] 신(心) - 발렌치나
   źródło: Bufs-a1c9p3.json :: dataList[id=ObsessionAndGreed].name
   kontekst: identyfikator statusu w tekstach: `[ObsessionAndGreed]`
   limit: do 40 znaków
   EN: Shin (心) - Valencina
   PL: Shin - Valencina
130. [Status [ObsessionAndGreed] — opis] - 이전 턴에 합 패배한 횟수만큼 방어 레벨 +3 (최대 6)\n자신의 호흡 위력 1당, 가하는 피해량 +3% (최대 15%)
   źródło: Bufs-a1c9p3.json :: dataList[id=ObsessionAndGreed].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Defense Level +3 for every instance of Clash Lose in the last turn (max 6)\n- Deal +3% damage for every Poise Potency on self (max 15%)
   PL: - Poziom obrony +3 za każde starcie przegrane w poprzedniej turze (maks. 6)\nZa każdy punkt mocy własnego Oddechu zadawane obrażenia +3% (maks. 15%)
131. [Status [AccelBullet] — nazwa] 가속탄
   źródło: Bufs-a1c9p3.json :: dataList[id=AccelBullet].name
   kontekst: identyfikator statusu w tekstach: `[AccelBullet]`
   limit: do 40 znaków
   EN: Acceleration Round
   PL: Nabój Przyspieszający
132. [Status [AccelBullet] — opis] - 최댓값: 10\n- 특수 탄환\n- 특정 스킬 사용 시 소모
   źródło: Bufs-a1c9p3.json :: dataList[id=AccelBullet].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Capacity: 10\n- Unique Ammo\n- Spent by certain Skills
   PL: - Maks. wartość: 10\n- Specjalna Amunicja\n- Zużywa się przy użyciu określonych umiejętności
133. [Status [TeachersPrey] — nazwa] 사냥 표적
   źródło: Bufs-a1c9p3.json :: dataList[id=TeachersPrey].name
   kontekst: identyfikator statusu w tekstach: `[TeachersPrey]`
   limit: do 40 znaków
   EN: Game Target
   PL: Cel Polowania
134. [Status [TeachersPrey] — opis] 속도가 1로 고정되며, ‘엄지 아비 - 발렌치나’ 모든 공격 스킬의 타겟으로 지정됨
   źródło: Bufs-a1c9p3.json :: dataList[id=TeachersPrey].desc
   limit: do 140 znaków
   EN: Fix this unit's Speed to 1; all Attack Skills of "The Thumb Nursefather - Valencina" targets this unit
   PL: Szybkość zostaje ustalona na 1, a wszystkie umiejętności ataku ‘Ojca Kciuka - Valenciny’ biorą ją na cel
135. [Status [TeachersPrey] — tekst klimatyczny] 보냐텔리 가의 표적이 되었다면 사냥은 피할 수 없다.
   źródło: Bufs-a1c9p3.json :: dataList[id=TeachersPrey].flavor
   limit: do 120 znaków
   EN: Prey marked by Famiglia Bognatelli will be hunted down without fail.
   PL: Kto stanie się celem rodu Bognatelli, nie uniknie polowania.
136. [Status [AaCfPcBiv2] — nazwa] 고열기전
   źródło: Bufs-a1c9p3.json :: dataList[id=AaCfPcBiv2].name
   kontekst: identyfikator statusu w tekstach: `[AaCfPcBiv2]`
   limit: do 40 znaków
   EN: Superthermogenesis
   PL: Mechanizm Gorączki
137. [Status [AaCfPcBiv2] — opis] 턴 종료 시 수치에 비례하여 최대 체력의 (수치*0.5)%만큼 고정 피해를 받고 효과 소멸
   źródło: Bufs-a1c9p3.json :: dataList[id=AaCfPcBiv2].desc
   limit: do 120 znaków
   EN: Turn End: Take fixed damage equal to (Stack x 0.5)% of Max HP, then the effect expires
   PL: Na koniec tury otrzymuje stałe obrażenia równe (wartość*0,5)% maks. HP, a efekt znika
138. [Status [VergiliusSin] — nazwa] 신(心) - 붉은시선
   źródło: Bufs-a1c9p3.json :: dataList[id=VergiliusSin].name
   kontekst: identyfikator statusu w tekstach: `[VergiliusSin]`
   limit: do 40 znaków
   EN: Shin (心) - The Red Gaze
   PL: Shin - Szkarłatne Spojrzenie
139. [Status [VergiliusSin] — opis] 분노 속성의 가하는 피해량 +50%
   źródło: Bufs-a1c9p3.json :: dataList[id=VergiliusSin].desc
   limit: do 120 znaków
   EN: Deal +50% Wrath damage
   PL: Zadawane obrażenia od Gniewu +50%
140. [Status [VergiliusSin] — podsumowanie] 피해량 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=VergiliusSin].summary
   limit: do 120 znaków
   EN: Deal more damage
   PL: Wzrost Obrażeń
141. [Status [BloodBranch] — nazwa] 망혈[盲血]
   źródło: Bufs-a1c9p3.json :: dataList[id=BloodBranch].name
   kontekst: identyfikator statusu w tekstach: `[BloodBranch]`
   limit: do 40 znaków
   EN: Blinding Blood [盲血]
   PL: Oślepiająca Krew
142. [Status [BloodBranch] — opis] 수치 1당, 다음 턴에 속박 1 얻음\n턴 종료 시 자신의 (출혈 위력 x 수치) 만큼 체력 피해를 입음\n전투 시작 시 수치 1당, 출혈 3 얻고 소멸
   źródło: Bufs-a1c9p3.json :: dataList[id=BloodBranch].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain 1 Bind next turn for every Stack\nTurn End: Take (Bleed Potency x Stack) HP damage\nCombat Start: Gain 3 Bleed for every Stack, then expire
   PL: Za 1 pkt wartości w następnej turze zyskuje Spętanie 1\nNa koniec tury traci HP równe (moc Krwawienia x wartość)\nNa początku walki za 1 pkt wartości zyskuje Krwawienie 3 i efekt znika
143. [Status [BloodBranch] — tekst klimatyczny] “피를 시선에 담아낼 수만 있다면, 모으고 응축해서 꿰뚫을 수 있어. 물론 눈을 멀게도 할 수 있을 거야.”
   źródło: Bufs-a1c9p3.json :: dataList[id=BloodBranch].flavor
   limit: do 190 znaków
   EN: "If blood can be contained within a gaze, it can also be accumulated and condensed for piercing. It can also, of course, be used to blind. Okay?"
   PL: “Wystarczy przelać krew w spojrzenie, a można ją zebrać, zagęścić i przebić. Oczywiście da się nią także oślepić.”
144. [Status [Gebura_Reinforcement] — nazwa] 게부라의 칼날
   źródło: Bufs-a1c9p3.json :: dataList[id=Gebura_Reinforcement].name
   kontekst: identyfikator statusu w tekstach: `[Gebura_Reinforcement]`
   limit: do 40 znaków
   EN: Gebura's Blade
   PL: Ostrze Gebury
145. [Status [Gebura_Reinforcement] — opis] - 모든 스킬 코인이 파괴 불가 코인으로 변경됨\n- 피해량 +100%\n- 더하기 코인 스킬인 경우, 코인 위력 +1, 빼기 코인 스킬인 경우, 최종 위력 +1\n- 이번 턴에 모든 피해로 흐트러짐 상태가 되지 않음\n- 자신의 체력이 10 이하면, 10으로 회복함\n- 이번 턴 동안 피해로 인해 체력이 10 미만으로 감소하지 않음\n- 이번 턴동안 기본 공격 스킬과 반격 스킬의 코인 적중시 피해량의 10%만큼 체력 회복 (스킬당 최대 회복량 : 100) \n- 턴 종료시 소멸
   źródło: Bufs-a1c9p3.json :: dataList[id=Gebura_Reinforcement].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Convert all Skill Coins into Unbreakable Coins\n- Deal +100% damage\n- Plus Coin Skills gain Coin Power +1; Minus Coin Skills gain Final Power +1\n- For this turn, this unit cannot be Staggered from all sources of damage\n- At less than 10 HP, heal to 10 HP\n- For this turn, this unit's HP does not drop below 10\n- For this turn, every Coin Hit from Base Attack Skills and Counter Skills heals 10% of the damage dealt (max healing from each Skill: 100)\n- Expires at Turn End
   PL: - Wszystkie monety umiejętności stają się Niezniszczalnymi Monetami\n- Obrażenia +100%\n- Przy umiejętności z monetami dodatnimi moc monety +1, przy umiejętności z monetami ujemnymi moc końcowa +1\n- W tej turze żadne obrażenia nie wywołują przełamania\n- Jeśli własne HP wynosi 10 lub mniej, odzyskuje do 10\n- W tej turze obrażenia nie obniżają HP poniżej 10\n- W tej turze przy trafieniu monetą podstawowej umiejętności ataku i Kontry odzyskuje HP równe 10% obrażeń (maks. 100 na umiejętność) \n- Znika na koniec tury
146. [Status [Gebura_Reinforcement] — podsumowanie] 게부라의 칼날 효과 적용
   źródło: Bufs-a1c9p3.json :: dataList[id=Gebura_Reinforcement].summary
   limit: do 120 znaków
   EN: Gebura's Blade activated
   PL: Działa efekt Ostrze Gebury
147. [Status [ThreeMirrorpartYiSang] — nazwa] 깨어진 세계
   źródło: Bufs-a1c9p3.json :: dataList[id=ThreeMirrorpartYiSang].name
   kontekst: identyfikator statusu w tekstach: `[ThreeMirrorpartYiSang]`
   limit: do 40 znaków
   EN: Shattered World
   PL: Rozbity Świat
148. [Status [ThreeMirrorpartYiSang] — opis] - 최댓값: 1\n- 턴 종료시 소멸\n- 화상으로 받는 피해 1.2배 (소수점 버림, 특수 화상 제외)\n- 이상의 분노 속성과 우울 속성 기본 공격 스킬로 받는 피해량 +10%
   źródło: Bufs-a1c9p3.json :: dataList[id=ThreeMirrorpartYiSang].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Expires at Turn End\n- Take x1.2 damage from Burn (rounded down; except Unique Burn)\n- Take +10% damage from Yi Sang's Wrath and Gloom Base Attack Skills
   PL: - Maks. wartość: 1\n- Znika na koniec tury\n- Obrażenia od Oparzenia x1,2 (z zaokrągleniem w dół, bez specjalnego)\n- Obrażenia otrzymywane od podstawowych umiejętności ataku Yi Sanga typu Gniew i Przygnębienie +10%
149. [Status [RyoshuEGOPF] — nazwa] 나생[羅生]
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuEGOPF].name
   kontekst: identyfikator statusu w tekstach: `[RyoshuEGOPF]`
   limit: do 40 znaków
   EN: Entangled Life [羅生]
   PL: Splątane Żywoty
150. [Status [RyoshuEGOPF] — opis] 최댓값 : 999\n- 료슈가 가한 스킬 피해 1당 수치 1 증가\n- 수치 33당 기본 스킬 피해량 1% 증가 (최대 10%)
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuEGOPF].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 999\n- Gain 1 Stack for every HP damage dealt by Ryōshū's Skills\n- Deal +1% damage with Base Skills for every 33 Stack (max 10%)
   PL: Maks. wartość: 999\n- +1 za każdy punkt obrażeń zadanych umiejętnością Ryōshū\n- Za każde 33 punkty wartości obrażenia podstawowych umiejętności +1% (maks. 10%)
151. [Status [RyoshuEGOPF] — tekst klimatyczny] ‘꼬일 대로 꼬이고 꼬여, 엮여 만들어진 번데기. 실.삶.세상.’
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuEGOPF].flavor
   limit: do 120 znaków
   EN: 'Twisted and entangled beyond measure, bound and woven into a cocoon. Thread. Life. World.'
   PL: ‘Kokon spleciony, poskręcany do granic możliwości. Nić. Życie. Świat.’
152. [Status [OffenseBug] — nazwa] 공격 해충[바퀴]
   źródło: Bufs-a1c9p3.json :: dataList[id=OffenseBug].name
   kontekst: identyfikator statusu w tekstach: `[OffenseBug]`
   limit: do 40 znaków
   EN: Hurting Pest [Roaches]
   PL: Szkodnik Atakujący [Karaluchy]
153. [Status [OffenseBug] — opis] - 최댓값: 50\n- 최대 체력이 수치당 1%씩 감소\n- 전투 시작 시 (수치x12)만큼 고정 피해를 입음\n- 수치가 감소 될 시, 감소된 수치만큼 무작위 E.G.O 자원을 얻음 (최대 15)
   źródło: Bufs-a1c9p3.json :: dataList[id=OffenseBug].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 50\n- Lose 1% max HP per Stack\n- Combat Start: Take (Stack x 12) fixed damage\n- Whenever this unit loses Stack of this effect, gain E.G.O resources of random Affinities equal to Stack lost (max 15)
   PL: - Maks. wartość: 50\n- Maks. HP -1% za każdy punkt wartości\n- Na początku walki otrzymuje stałe obrażenia (wartość x 12)\n- Gdy wartość maleje, zyskuje losowe zasoby E.G.O w liczbie równej ubytkowi (maks. 15)
154. [Status [OffenseBug] — tekst klimatyczny] ‘해충이라 불리는 것 중에서 이것이 제일이다.’
   źródło: Bufs-a1c9p3.json :: dataList[id=OffenseBug].flavor
   limit: do 120 znaków
   EN: "This creature is unmatched among those scorned as pests."
   PL: ‘Spośród tego, co zwie się szkodnikami, ten jest najlepszy.’
155. [Status [DefenseBug] — nazwa] 방어 해충[바퀴]
   źródło: Bufs-a1c9p3.json :: dataList[id=DefenseBug].name
   kontekst: identyfikator statusu w tekstach: `[DefenseBug]`
   limit: do 40 znaków
   EN: Protecting Pest [Roaches]
   PL: Szkodnik Broniący [Karaluchy]
156. [Status [DefenseBug] — opis] - 최댓값: 50\n- 자신에게 (화상, 출혈, 진동, 파열, 침잠)의 위력 또는 횟수가 부여될 시, 부여될 효과의 수치만큼 감소하고, 해당 효과를 부여받지 않음\n- 턴 종료시 소멸
   źródło: Bufs-a1c9p3.json :: dataList[id=DefenseBug].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 50\n- Whenever this unit is inflicted with (Burn, Bleed, Tremor, Rupture, Sinking) Potency or Count, instead of gaining those effects, lose the same amount of Stack of this effect instead\n- Expires at Turn End
   PL: - Maks. wartość: 50\n- Gdy ma otrzymać moc lub licznik (Oparzenia, Krwawienia, Drżenia, Rozerwania, Zatonięcia), maleje o tę wartość i nie otrzymuje efektu\n- Znika na koniec tury
157. [Status [DefenseBug] — tekst klimatyczny] ‘하나하나가 해롭고 징그럽고 질기다’
   źródło: Bufs-a1c9p3.json :: dataList[id=DefenseBug].flavor
   limit: do 120 znaków
   EN: "They are baleful and stubborn, not to mention tenacious."
   PL: ‘Każdy z osobna szkodliwy, obrzydliwy i wytrzymały’
158. [Status [LvDownLittleFingerBossTwo] — nazwa] 천살성상[天殺星傷]
   źródło: Bufs-a1c9p3.json :: dataList[id=LvDownLittleFingerBossTwo].name
   kontekst: identyfikator statusu w tekstach: `[LvDownLittleFingerBossTwo]`
   limit: do 50 znaków
   EN: Tiansha Star's Bladewound [天殺星傷]
   PL: Rana Gwiazdy Niebobójczej
159. [Status [LvDownLittleFingerBossTwo] — opis] - 기본 공격 레벨 15 감소\n- 기본 방어 레벨 15 감소
   źródło: Bufs-a1c9p3.json :: dataList[id=LvDownLittleFingerBossTwo].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -15\n- Base Defense Level -15
   PL: - Bazowy poziom ataku -15\n- Bazowy poziom obrony -15
160. [Status [LvDownLittleFingerBossTwo] — podsumowanie] 기본 공격, 방어 레벨 감소
   źródło: Bufs-a1c9p3.json :: dataList[id=LvDownLittleFingerBossTwo].summary
   limit: do 120 znaków
   EN: - Lose Base Offense and Base Defense Level
   PL: Spadek bazowego poziomu ataku i obrony
161. [Status [LvDownLittleFingerBossTwo] — tekst klimatyczny] 천살성도 - 아라야시키로 벤 것에는 타오르는 듯한 검흔이 남는다. 이 검흔은 어떤 방법으로도 사라지지 않는다.\n휘두른 자의 존재를 대가로 상대의 존재도 베어낸 것이기에.
   źródło: Bufs-a1c9p3.json :: dataList[id=LvDownLittleFingerBossTwo].flavor
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: A cut from the Tiansha Star's Blade - Arayashiki leaves a blade wound that seems to burn with implacable fire.\nThis burning mark can never fade, for the wielder has slashed through the existence of their opponent at the cost of their own.
   PL: To, co przetnie Miecz Gwiazdy Rzezi Niebios - Arayashiki, nosi płonący Ślad Ostrza. Żaden sposób go nie usunie.\nBo ten, kto nim włada, w zamian za własne istnienie przeciął też istnienie przeciwnika.
162. [Status [SojiAbiAgePast] — nazwa] 역행 - 미움
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiAgePast].name
   kontekst: identyfikator statusu w tekstach: `[SojiAbiAgePast]`
   limit: do 40 znaków
   EN: Backward Flow - Bitterness
   PL: Pod Prąd - Nienawiść
163. [Status [SojiAbiAgePast] — opis] - 최댓값 : 20\n- 수치당 가하는 피해량, 받는 피해량 +2%
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiAgePast].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Deal and take +2% damage for every Stack
   PL: - Maks. wartość: 20\n- Za każdy punkt wartości zadawane i otrzymywane obrażenia +2%
164. [Status [SojiAbiAgePast] — podsumowanie] 가하는 피해량, 받는 피해량 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiAgePast].summary
   limit: do 120 znaków
   EN: Deal and take more damage
   PL: Zadawane i otrzymywane obrażenia rosną
165. [Status [SojiAbiAgePast] — tekst klimatyczny] ‘나를 잊어 버리고 간 기억이 매듭처럼 끊어지지가 않아.’
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiAgePast].flavor
   limit: do 160 znaków
   EN: 'The memory of being forgotten and abandoned by you refuses to let go... like a stubborn knot of thread that clings.'
   PL: ‘Wspomnienie tego, jak mnie zapomnieli i odeszli, nie chce pęknąć, niczym węzeł.’
166. [Status [SojiAbiAgeFuture] — nazwa] 순행 - 연민
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiAgeFuture].name
   kontekst: identyfikator statusu w tekstach: `[SojiAbiAgeFuture]`
   limit: do 40 znaków
   EN: Forward Flow - Compassion
   PL: Z Prądem - Współczucie
167. [Status [SojiAbiAgeFuture] — opis] - 최댓값 : 20\n- 수치당 가하는 피해량, 받는 피해량 -2%
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiAgeFuture].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Deal and take -2% damage for every Stack
   PL: - Maks. wartość: 20\n- Za każdy punkt wartości zadawane i otrzymywane obrażenia -2%
168. [Status [SojiAbiAgeFuture] — podsumowanie] 가하는 피해량, 받는 피해량 감소
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiAgeFuture].summary
   limit: do 120 znaków
   EN: Deal and take less damage
   PL: Zadawane i otrzymywane obrażenia maleją
169. [Status [SojiAbiAgeFuture] — tekst klimatyczny] ‘당신을 이해하고 안아줄 수 있을지도 모르겠다는 생각을 하게 된 건, 시간이 지나 나이가 들었기 때문일까.’
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiAgeFuture].flavor
   limit: do 170 znaków
   EN: 'Perhaps it was the passage of time and the years weighing on me that led me to believe I could finally understand and embrace you.'
   PL: ‘Czy dlatego, że minął czas i przybyło mi lat, zaczęłam myśleć, że być może potrafiłabym cię zrozumieć i przytulić.’
170. [Status [TimeEntangleUnstable] — nazwa] 폭주 - 잔상 얽힘
   źródło: Bufs-a1c9p3.json :: dataList[id=TimeEntangleUnstable].name
   kontekst: identyfikator statusu w tekstach: `[TimeEntangleUnstable]`
   limit: do 50 znaków
   EN: Paroxysm - Afterimage Entanglement
   PL: Szał - Splątanie Powidoków
171. [Status [TimeEntangleUnstable] — opis] - 최댓값 : 10\n- 자신의 공격 적중시 수치에 따라 아래 효과 적용\n  · (해당 코인 최종 피해량 / 10)만큼 참격 피해 (수치만큼 발동)\n  · 2 이상 : 화상 1 부여\n  · 3 이상 : 출혈 1 부여\n  · 4 이상 : 다음 턴에 속박 1 부여\n  · 5 이상 : 독 1 부여
   źródło: Bufs-a1c9p3.json :: dataList[id=TimeEntangleUnstable].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- On Hit, activate the following effects based on Stack:\n  · Deal Slash damage equal to (final damage of the Coin / 10) (activates (# of Stack) times)\n  · 2+: Inflict 1 Burn\n  · 3+: Inflict 1 Bleed\n  · 4+: Inflict 1 Bind next turn\n  · 5+: Inflict 1 Poison
   PL: - Maks. wartość: 10\n- Przy trafieniu własnym atakiem, zależnie od wartości:\n  · obrażenia od Cięcia równe (końcowe obrażenia tej monety / 10) (aktywuje się tyle razy, ile wynosi wartość)\n  · 2+: nakłada Oparzenie 1\n  · 3+: nakłada Krwawienie 1\n  · 4+: nakłada na następną turę Spętanie 1\n  · 5+: nakłada Truciznę 1
172. [Status [TimeEntangleUnstable] — podsumowanie] 버프 수치에 따라 공격에 추가 효과 적용
   źródło: Bufs-a1c9p3.json :: dataList[id=TimeEntangleUnstable].summary
   limit: do 120 znaków
   EN: Apply additional effects to this unit's attacks based on Stack
   PL: Zależnie od wartości wzmocnienia ataki zyskują dodatkowe efekty
173. [Status [WillAwakenSinclair] — nazwa] 신(心) - 어느 싱클레어
   źródło: Bufs-a1c9p3.json :: dataList[id=WillAwakenSinclair].name
   kontekst: identyfikator statusu w tekstach: `[WillAwakenSinclair]`
   limit: do 50 znaków
   EN: Shin (心) - A Certain Sinclair
   PL: Shin - Pewien Sinclair
174. [Status [WillAwakenSinclair] — opis] - 속도 최솟값, 최댓값 3 증가\n- 일방 공격으로 가하는 피해량 +20%\n- 자신의 스킬로 얻는 호흡 위력 +2, 호흡 횟수 +1\n- 정신력이 20 이상이면, 더하기 코인 앞면 나올 확률 +10%\n- 턴 종료 시 정신력 10당, 다음 턴에 신속 1 얻음 (최대 4)\n- 턴 종료 시 정신력 20당, 다음 턴에 위력 증가 1 얻음 (최대 2)
   źródło: Bufs-a1c9p3.json :: dataList[id=WillAwakenSinclair].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +3\n- Deal +20% damage with Unopposed Attack\n- Gain 2 more Poise Potency and +1 more Poise Count from Skills\n- At 20+ SP, +10% chance to flip Heads for Plus Coins\n- Turn End: Gain 1 Haste next turn for every 10 SP (max 4)\n- Turn End: Gain 1 Power Up next turn for every 20 SP (max 2)
   PL: - Min. i maks. szybkość +3\n- Obrażenia zadawane atakiem jednostronnym +20%\n- Oddech z umiejętności: moc +2, licznik +1\n- Przy Poczytalności 20+ szansa na orła na monecie dodatniej +10%\n- Na koniec tury za każde 10 pkt Poczytalności w następnej turze Przyspieszenie 1 (maks. 4)\n- Na koniec tury za każde 20 pkt Poczytalności w następnej turze Wzrost Mocy 1 (maks. 2)
175. [Status [SignAwakenSinclair] — nazwa] 표지 - 미래현현
   źródło: Bufs-a1c9p3.json :: dataList[id=SignAwakenSinclair].name
   kontekst: identyfikator statusu w tekstach: `[SignAwakenSinclair]`
   limit: do 50 znaków
   EN: Sign - Manifestation of the Future
   PL: Znak - Objawienie Przyszłości
176. [Status [SignAwakenSinclair] — opis] - 자신보다 레벨이 높은 적과 합 진행 시, 합 위력 +2\n- 턴 종료 시, 흐트러짐 상태면 다음 턴에 흐트러짐 상태를 해제함
   źródło: Bufs-a1c9p3.json :: dataList[id=SignAwakenSinclair].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When Clashing against higher-level targets, Clash Power +2\n- Turn End: If Staggered, recover from Stagger next turn
   PL: - W starciu z wrogiem o wyższym poziomie siła starcia +2\n- Jeśli na koniec tury jest w przełamaniu, wychodzi z niego w następnej turze
177. [Status [SignAwakenSinclair] — tekst klimatyczny] Abraxas
   źródło: Bufs-a1c9p3.json :: dataList[id=SignAwakenSinclair].flavor
   limit: do 120 znaków
   EN: Abraxas
   PL: Abraxas
178. [Status [LimitedAwakenSinclair] — nazwa] 움브라 금제 해제
   źródło: Bufs-a1c9p3.json :: dataList[id=LimitedAwakenSinclair].name
   kontekst: identyfikator statusu w tekstach: `[LimitedAwakenSinclair]`
   limit: do 40 znaków
   EN: Umbra Unsealed
   PL: Zdjęta Pieczęć Umbry
179. [Status [LimitedAwakenSinclair] — opis] - 기본 공격 스킬로 가하는 피해량 +10%\n- 턴 시작 시, 더하기 코인 강화 1 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=LimitedAwakenSinclair].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +10% damage with Base Attack Skills\n- Turn Start: Gain 1 Plus Coin Boost
   PL: - Obrażenia zadawane podstawowymi umiejętnościami ataku +10%\n- Na początku tury zyskuje Wzmocnienie Monet Dodatnich 1
180. [Status [Veteran_LowMorale] — nazwa] 제 2차 연기전쟁의
   źródło: Bufs-a1c9p3.json :: dataList[id=Veteran_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Veteran_LowMorale]`
   limit: do 40 znaków
   EN: Of the Second Smoke War
   PL: Z Drugiej Wojny Dymnej
181. [Status [Veteran_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 취약 1 얻음\n- 정신력 회복 효율 +2
   źródło: Bufs-a1c9p3.json :: dataList[id=Veteran_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Fragile\n- SP Heal Efficiency +2
   PL: - Niskie morale\n- Na początku tury zyskuje Podatność 1\n- Skuteczność odzyskiwania Poczytalności +2
182. [Status [Veteran_Panic] — nazwa] 제 2차 연기전쟁의
   źródło: Bufs-a1c9p3.json :: dataList[id=Veteran_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Veteran_Panic]`
   (powtórzenie elementu 180 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
183. [Status [Veteran_Panic] — opis] - 패닉\n- 턴 시작 시, 취약 2, 합 위력 증가 2 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=Veteran_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Fragile and 2 Clash Power Up
   PL: - Panika\n- Na początku tury zyskuje Podatność 2, Wzrost Siły Starcia 2
184. [Status [MiddleFatherSwordOne] — nazwa] 봉인된 검
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordOne].name
   kontekst: identyfikator statusu w tekstach: `[MiddleFatherSwordOne]`
   limit: do 40 znaków
   EN: Sealed Sword
   PL: Zapieczętowany Miecz
185. [Status [MiddleFatherSwordOne] — opis] 검의 상태에 따라 특정 스킬을 사용할 수 있다.
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordOne].desc
   limit: do 120 znaków
   EN: Unlocks access to certain Skills based on the state of the sword.
   PL: Zależnie od stanu miecza można użyć określonych umiejętności.
186. [Status [MiddleFatherSwordOne] — tekst klimatyczny] 우애 좋은 세 남매는 유적 깊은 곳으로 향했다
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordOne].flavor
   limit: do 120 znaków
   EN: A trio of tight-knit siblings together journeyed into the depths of the Ruins.
   PL: Troje zgodnego rodzeństwa ruszyło w głąb ruin
187. [Status [MiddleFatherSwordTwo] — nazwa] 1단계 봉인 해제
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordTwo].name
   kontekst: identyfikator statusu w tekstach: `[MiddleFatherSwordTwo]`
   limit: do 40 znaków
   EN: First Seal Removed
   PL: Zdjęta Pierwsza Pieczęć
188. [Status [MiddleFatherSwordTwo] — opis] 검의 상태에 따라 특정 스킬을 사용할 수 있다.
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordTwo].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
189. [Status [MiddleFatherSwordTwo] — tekst klimatyczny] 도착한 곳은, 뜨겁고 이글거리는 용암 위로 빌딩이 떠다니는 동굴이었다.\n열기의 근원에는 어느 검… 아니, 검이라 부르기도 힘든 이글거리는 쇳덩어리가 놓여 있었다.
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordTwo].flavor
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: There, they came upon a sweltering cavern where a river of lava flowed, carrying buildings on its currents.\nThey traced the river to the source of its heat, and found a sword... that could hardly be called a sword. It was more like a hunk of white-hot metal.
   PL: Dotarli do jaskini, w której nad gorącą, rozżarzoną lawą unosiły się budynki.\nU źródła żaru leżał jakiś miecz… nie, rozżarzony kawał żelaza, który trudno było nazwać mieczem.
190. [Status [MiddleFatherSwordThree] — nazwa] 2단계 봉인 해제
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordThree].name
   kontekst: identyfikator statusu w tekstach: `[MiddleFatherSwordThree]`
   limit: do 40 znaków
   EN: Second Seal Removed
   PL: Zdjęta Druga Pieczęć
191. [Status [MiddleFatherSwordThree] — opis] 검의 상태에 따라 특정 스킬을 사용할 수 있다.
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordThree].desc
   (powtórzenie elementu 185 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
192. [Status [MiddleFatherSwordThree] — tekst klimatyczny] “이 검은 제일 형님인 내가 가져가마.”\n그 말을 들은 한 아우는 타오르는 욕망과 질투를 참을 수 없었다.\n\n형님과 누님을 죽이고 검을 취했다. 어떤 흔적도 남지 않았겠지.\n하지만 의심받았고, 저항 없이 나락에 떨어졌다.\n그래도 웃음을 잃지 않았다. \n이 전설의 검은 내 것이니까.
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordThree].flavor
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "As the eldest brother, I claim this sword as mine."\nThe eldest brother's declaration sparked the inappeasable flame of desire and envy in the youngest brother.\n\nSo, I killed my brother and sister both, and took the sword as my own. I left no evidence behind.\nBut the eyes still gazed upon me with doubt, and when they cast me into this hell, I fell without resistance.\nStill, I did not lose my smile.\nFor the sword of legends was mine.
   PL: “Ten miecz zabieram ja, najstarszy brat.”\nSłysząc to, jeden z młodszych nie zdołał powstrzymać płonącej żądzy i zazdrości.\n\nZabił brata i siostrę i przejął miecz. Żaden ślad na pewno nie został.\nMimo to padło na niego podejrzenie i bez oporu runął w otchłań.\nA jednak uśmiech mu nie zgasł. \nBo ten legendarny miecz należy do niego.
193. [Status [MiddleFatherSwordFour] — nazwa] 레바테인
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordFour].name
   kontekst: identyfikator statusu w tekstach: `[MiddleFatherSwordFour]`
   limit: do 40 znaków
   EN: Lævateinn
   PL: Lævateinn
194. [Status [MiddleFatherSwordFour] — opis] 검의 상태에 따라 특정 스킬을 사용할 수 있다.\n턴 시작 시 모든 캐릭터에게 화상 5 부여, 화상 횟수 2 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordFour].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unlocks access to certain Skills based on the state of the sword.\nTurn Start: Inflict 5 Burn and +2 Burn Count against all units
   PL: Zależnie od stanu miecza można użyć określonych umiejętności.\nNa początku tury nakłada na wszystkie postacie Oparzenie 5 (licznik +2)
195. [Status [MiddleFatherSwordFour] — tekst klimatyczny] 안타깝게도 마티아스는 이 검을 제대로 다루지 못했다.\n물론 보통의 사람들은 쥘 수조차 없을 만큼, 까다로운 유물이다.\n그저 쥐고 휘두르기엔 충분했으나, 온전히 다루기에는 적성이 모자랐을 뿐.\n하지만 그에겐 상관 없었다.\n어릴 적부터 꿈꿔왔던 전설의 검을, 자신이 소유하고 휘두를 수 있다는 게 중요했으니.
   źródło: Bufs-a1c9p3.json :: dataList[id=MiddleFatherSwordFour].flavor
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ironically, the blade was beyond Matthias's ability to properly wield.\nOf course, he would not have been able to hold this sword at all had he not the aptitude for it. It was simply that fickle of a Relic.\nThe truth of the matter was, nevertheless, that his aptitude was nowhere near enough to handle the weapon to its fullest potential.\nBut the man was unconcerned.\nAll that mattered was that the selfsame sword of legends he had dreamed of wielding since childhood was now in his possession, to be swung at his whim.
   PL: Niestety Matthias nie potrafił należycie władać tym mieczem.\nZwykły człowiek nie zdołałby go nawet uchwycić, tak wymagający to relikt.\nChwycić i machać mógł bez trudu, lecz by władać nim w pełni, brakło mu predyspozycji.\nJemu jednak było wszystko jedno.\nLiczyło się, że legendarny miecz, o którym marzył od dziecka, należy do niego i może nim wywijać.
196. [Status [SojiAbiBuffOne] — nazwa] 계명(雞鳴)
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiBuffOne].name
   kontekst: identyfikator statusu w tekstach: `[SojiAbiBuffOne]`
   limit: do 40 znaków
   EN: Dawn's First Crow (雞鳴)
   PL: Pierwsze Pianie Koguta
197. [Status [SojiAbiBuffOne] — opis] 적의 특정 슬롯에 합이 가능해진 상태
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiBuffOne].desc
   limit: do 120 znaków
   EN: Able to Clash with the enemy's specific Slot
   PL: Określony slot wroga można teraz wciągnąć w starcie
198. [Status [SojiAbiBuffTwo] — nazwa] 일입(日入)
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiBuffTwo].name
   kontekst: identyfikator statusu w tekstach: `[SojiAbiBuffTwo]`
   limit: do 40 znaków
   EN: The Sun's Descent (日入)
   PL: Zachód Słońca
199. [Status [SojiAbiBuffTwo] — opis] 적의 특정 슬롯에 합이 가능해진 상태
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiBuffTwo].desc
   (powtórzenie elementu 197 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
200. [Status [SojiAbiBuffThree] — nazwa] 황혼(黃昏)
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiBuffThree].name
   kontekst: identyfikator statusu w tekstach: `[SojiAbiBuffThree]`
   limit: do 40 znaków
   EN: Eventide Glow (黃昏)
   PL: Blask Zmierzchu
201. [Status [SojiAbiBuffThree] — opis] 적의 특정 슬롯에 합이 가능해진 상태
   źródło: Bufs-a1c9p3.json :: dataList[id=SojiAbiBuffThree].desc
   (powtórzenie elementu 197 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
202. [Status [RyoshuParrySojiTwo] — nazwa] 끊어지지 않은 기억
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiTwo].name
   kontekst: identyfikator statusu w tekstach: `[RyoshuParrySojiTwo]`
   limit: do 40 znaków
   EN: Unsevered Memory
   PL: Nieprzecięte Wspomnienia
203. [Status [RyoshuParrySojiTwo] — opis] - 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음\n- 퇴각 불가능
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiTwo].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn\n- Cannot Retreat
   PL: - Obrażenia zadawane Ojcu Małego Palca i od niego otrzymywane +20%; po wygranym starciu Poczytalność Ojca Małego Palca -5\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1\n- Nie może się wycofać
204. [Status [RyoshuParrySojiTwo] — podsumowanie] 료슈 특수 효과
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiTwo].summary
   limit: do 120 znaków
   EN: Ryōshū Exclusive Effect
   PL: Efekt specjalny Ryōshū
205. [Status [RyoshuParrySojiThree] — nazwa] 끊어지지 않는 시간
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiThree].name
   kontekst: identyfikator statusu w tekstach: `[RyoshuParrySojiThree]`
   limit: do 40 znaków
   EN: Unseverable Time
   PL: Nierozrywalny Czas
206. [Status [RyoshuParrySojiThree] — opis] - 소지 아비에게 가하는 피해량, 받는 피해량 +20%, 합 승리 시, 소지 아비 정신력 -5\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능 (아군 포함)
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiThree].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +20% damage to and take +20% damage from The Pinky Nursefather; On Clash Win, deal 5 SP damage to The Pinky Nursefather\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; then, gain 1 Attack Power Up next turn\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat (including allies)
   PL: - Obrażenia zadawane Ojcu Małego Palca i od niego otrzymywane +20%; po wygranym starciu Poczytalność Ojca Małego Palca -5\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1\n- W tej walce przy użyciu własnej umiejętności: zasób E.G.O jej typu +1, losowy najmniej zgromadzony zasób E.G.O +1 (2 razy na turę)\n- Nie może się wycofać (także sojusznicy)
207. [Status [RyoshuParrySojiThree] — podsumowanie] 료슈 특수 효과
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiThree].summary
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
208. [Status [HeavenlyKillerStar] — nazwa] 천살성도 - 아라야시키 [天殺星刀阿賴耶識]
   źródło: Bufs-a1c9p3.json :: dataList[id=HeavenlyKillerStar].name
   kontekst: identyfikator statusu w tekstach: `[HeavenlyKillerStar]`
   limit: do 60 znaków
   EN: Tiansha Star's Blade - Arayashiki [天殺星刀阿賴耶識]
   PL: Miecz Gwiazdy Rzezi Niebios - Arayashiki
209. [Status [HeavenlyKillerStar] — opis] - 속도 최솟값, 최댓값 +6\n- 공격 레벨 +6\n- 스킬로 부여하는 출혈 위력 +3\n- 턴 시작 시, 이번 전투에서 처치한 적 하나당 공격 레벨 증가 3 얻음 (최대 6)
   źródło: Bufs-a1c9p3.json :: dataList[id=HeavenlyKillerStar].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +6\n- Offense Level +6\n- Inflict 3 more Bleed Potency with Skills\n- Turn Start: Gain 3 Offense Level Up for every enemy killed in this Encounter (max 6)
   PL: - Min. i maks. szybkość +6\n- Poziom ataku +6\n- Moc Krwawienia nakładanego umiejętnościami +3\n- Na początku tury za każdego wroga zabitego w tej walce zyskuje Wzrost Poziomu Ataku 3 (maks. 6)
210. [Status [HeavenlyKillerStar] — tekst klimatyczny] ‘하늘조차 죽인다. 하늘과 땅과 사람, 그리고 나. 이 별은 모든 존재와 시간을 하나로 인식하여 베어낼 수 있는 자에게 뜨는 별.’
   źródło: Bufs-a1c9p3.json :: dataList[id=HeavenlyKillerStar].flavor
   limit: do 230 znaków
   EN: 'The heavens themselves are not spared—heaven, earth, man, and the self. This star rises only for the one who perceives all existence and time as a single whole to sever them all.'
   PL: ‘Zabija nawet niebiosa. Niebo, ziemia, ludzie i ja. Ta gwiazda wschodzi temu, kto potrafi ujrzeć wszelkie istnienie i czas jako jedno i je przeciąć.’
211. [Status [CutoffRyoshu] — nazwa] 절사 [切絲]
   źródło: Bufs-a1c9p3.json :: dataList[id=CutoffRyoshu].name
   kontekst: identyfikator statusu w tekstach: `[CutoffRyoshu]`
   limit: do 40 znaków
   EN: Sever the Thread [切絲]
   PL: Przecięcie Nici
212. [Status [CutoffRyoshu] — opis] - 턴 시작 시,\n· 출혈 3 얻음, 출혈 횟수 3 증가\n· (수치/3)만큼 참격 피해를 받음\n- 피격 시, (수치/5)만큼 참격 피해를 받음\n- 이 수치가 증가할수록......\n- 최대 100
   źródło: Bufs-a1c9p3.json :: dataList[id=CutoffRyoshu].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 3 Bleed and +3 Bleed Count\n· Take Slash damage equal to (Stack / 3)\n- When hit, take Slash damage equal to (Stack / 5)\n- The more this effect stacks...\n- Max Stack: 100
   PL: - Na początku tury\n· zyskuje Krwawienie 3 (licznik +3)\n· otrzymuje obrażenia od Cięcia równe (wartość/3)\n- Po przyjęciu ciosu otrzymuje obrażenia od Cięcia równe (wartość/5)\n- Im wyższa ta wartość……\n- Maks. 100
213. [Status [CutoffRyoshu] — tekst klimatyczny] ‘모든 것을 끊어낸다. 너도 나도, 지금까지와 앞으로의 모든 것을.’\n\n‘그렇게 해서 아라야를 데리고 온다.’
   źródło: Bufs-a1c9p3.json :: dataList[id=CutoffRyoshu].flavor
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'Let everything be severed—you, me, all that has been, and all that will be.'\n\n'Once it is done... I will take Araya back.'
   PL: ‘Przetnę wszystko. Ciebie i mnie, wszystko, co dotąd, i wszystko, co dopiero będzie.’\n\n‘I tak sprowadzę Arayę.’
214. [Status [CutbondRyoshu] — nazwa] 무아 [無我]
   źródło: Bufs-a1c9p3.json :: dataList[id=CutbondRyoshu].name
   kontekst: identyfikator statusu w tekstach: `[CutbondRyoshu]`
   limit: do 40 znaków
   EN: Muga [無我]
   PL: Nie-ja
215. [Status [CutbondRyoshu] — opis] - 턴 시작 시, 수치 10당 공격 레벨 증가 1, 방어 레벨 증가 1 얻음\n- 이 수치가 증가할수록......\n- 최대 100
   źródło: Bufs-a1c9p3.json :: dataList[id=CutbondRyoshu].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 1 Offense Level Up and 1 Defense Level Up for every 10 Stack\n- The more this effect stacks...\n- Max Stack: 100
   PL: - Na początku tury za każde 10 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1\n- Im wyższa ta wartość……\n- Maks. 100
216. [Status [CutbondRyoshu] — tekst klimatyczny] ‘그러니 칼날을 아낀다. 준비가 되었을 때, 다시 거미집으로 들어간다.’
   źródło: Bufs-a1c9p3.json :: dataList[id=CutbondRyoshu].flavor
   limit: do 120 znaków
   EN: 'So I must hold back on using the blade. And once I'm ready, I will return to that House.'
   PL: ‘Dlatego oszczędzam ostrze. Kiedy przyjdzie pora, znów wejdę do Domu Pająków.’
217. [Status [EsteemNeeds] — nazwa] 인정 욕구
   źródło: Bufs-a1c9p3.json :: dataList[id=EsteemNeeds].name
   kontekst: identyfikator statusu w tekstach: `[EsteemNeeds]`
   limit: do 40 znaków
   EN: Desire for Acknowledgement
   PL: Pragnienie Uznania
218. [Status [EsteemNeeds] — opis] - 수치 1당 료슈에게 가하는 피해량과 받는 피해량 +5% (최대 100%)\n- 수치 5당, 료슈를 메인 타겟으로 공격 시 최종 위력 +1 (최대 4)\n- 수치가 10 이상이면, 합 패배 시 5만큼 정신력 피해\n- 최대 20
   źródło: Bufs-a1c9p3.json :: dataList[id=EsteemNeeds].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - For every Stack, Deal +5% damage to and take +5% damage from Ryōshū (max 100%)\n- Final Power +1 for every 5 Stack when attacking Ryōshū as the main target (max 4)\n- At 10+ Stack, lose 5 SP upon Clash Lose\n- Max Stack: 20
   PL: - Za każdy punkt wartości obrażenia zadawane Ryōshū i od niej otrzymywane +5% (maks. 100%)\n- Za każde 5 punktów wartości przy ataku z Ryōshū jako głównym celem moc końcowa +1 (maks. 4)\n- Przy wartości co najmniej 10 po przegranym starciu otrzymuje 5 pkt obrażeń Poczytalności\n- Maks. 20
219. [Status [EsteemNeeds] — tekst klimatyczny] ‘돌아가면 뤼,뤼엔 씨에게 칭찬받아야지….’
   źródło: Bufs-a1c9p3.json :: dataList[id=EsteemNeeds].flavor
   limit: do 120 znaków
   EN: 'Once I'm back home, M-Mister Rien will tell me I did good...'
   PL: ‘Jak wrócę, pan R-Rien musi mnie pochwalić…’
220. [Status [Fugacious] — nazwa] 검의 길
   źródło: Bufs-a1c9p3.json :: dataList[id=Fugacious].name
   kontekst: identyfikator statusu w tekstach: `[Fugacious]`
   limit: do 40 znaków
   EN: Way of the Blade
   PL: Droga Miecza
221. [Status [Fugacious] — opis] - 턴 시작시,\n· 수치 5당 공격 레벨 증가 1, 방어 레벨 감소 1 얻음\n· 수치 10당 피해량 증가 1, 취약 1 얻음\n- 최댓값 : 50
   źródło: Bufs-a1c9p3.json :: dataList[id=Fugacious].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 1 Offense Level Up and 1 Defense Level Down for every 5 Stack\n· Gain 1 Damage Up and 1 Fragile for every 10 Stack\n- Max Stack: 50
   PL: - Na początku tury\n· za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 1, Spadek Poziomu Obrony 1\n· za każde 10 punktów wartości zyskuje Wzrost Obrażeń 1, Podatność 1\n- Maks. wartość: 50
222. [Status [Fugacious] — tekst klimatyczny] 덧없는 꿈이어도 괜찮다.\n이번 생에 별의 이름을 얻지 못해도, 검의 길을 걷는 것만으로 검은 예리해지고 검술은 단조될 테니.
   źródło: Bufs-a1c9p3.json :: dataList[id=Fugacious].flavor
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: It matters not if this dream is but a fleeting one.\nThough I may fail to inherit the name of a Star in this life, walking the Way of the Blade shall sharpen and temper this sword of mine.
   PL: Niech to będzie i ulotny sen.\nChoć w tym życiu nie zdobędę imienia gwiazdy, samo kroczenie drogą miecza wyostrzy ostrze i wykuje szermierkę.
223. [Status [ObsessedTeacher_LowMorale] — nazwa] 가문의 수치
   źródło: Bufs-a1c9p3.json :: dataList[id=ObsessedTeacher_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[ObsessedTeacher_LowMorale]`
   limit: do 40 znaków
   EN: Shame of the Family
   PL: Hańba Rodziny
224. [Status [ObsessedTeacher_LowMorale] — opis] - 턴 시작 시 참격 피해 증가 1, 합 위력 증가 1, 취약 1 얻음\n- 스킬 사용 시 망을 얻을 수 없음
   źródło: Bufs-a1c9p3.json :: dataList[id=ObsessedTeacher_LowMorale].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 1 Slash DMG Up, 1 Clash Power Up, and 1 Fragile\n- Cannot gain Mang when using Skills
   PL: - Na początku tury zyskuje Wzrost Obrażeń od Cięcia 1, Wzrost Siły Starcia 1, Podatność 1\n- Przy użyciu umiejętności nie może zyskać Mang
225. [Status [ObsessedTeacher_Panic] — nazwa] 가문의 수치
   źródło: Bufs-a1c9p3.json :: dataList[id=ObsessedTeacher_Panic].name
   kontekst: identyfikator statusu w tekstach: `[ObsessedTeacher_Panic]`
   (powtórzenie elementu 223 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
226. [Status [ObsessedTeacher_Panic] — opis] - 턴 시작 시 참격 피해 증가 2, 합 위력 증가 2, 취약 2 얻음\n- 스킬 사용 시 망을 얻을 수 없음
   źródło: Bufs-a1c9p3.json :: dataList[id=ObsessedTeacher_Panic].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 2 Slash DMG Up, 2 Clash Power Up, and 2 Fragile\n- Cannot gain Mang when using Skills
   PL: - Na początku tury zyskuje Wzrost Obrażeń od Cięcia 2, Wzrost Siły Starcia 2, Podatność 2\n- Przy użyciu umiejętności nie może zyskać Mang
227. [Status [AgainstMyWill_LowMorale] — nazwa] ‘나, 날… 죽여줘..’
   źródło: Bufs-a1c9p3.json :: dataList[id=AgainstMyWill_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[AgainstMyWill_LowMorale]`
   limit: do 40 znaków
   EN: "K-kill... kill me..."
   PL: ‘M-mnie… za-zabij mnie..’
228. [Status [AgainstMyWill_LowMorale] — opis] 턴 시작 시 합 위력 감소 8, 위력 감소 5 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=AgainstMyWill_LowMorale].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 8 Clash Power Down and 5 Power Down
   PL: Na początku tury zyskuje Spadek Siły Starcia 8, Spadek Mocy 5
229. [Status [AgainstMyWill_Panic] — nazwa] ‘나, 날… 죽여줘..’
   źródło: Bufs-a1c9p3.json :: dataList[id=AgainstMyWill_Panic].name
   kontekst: identyfikator statusu w tekstach: `[AgainstMyWill_Panic]`
   (powtórzenie elementu 227 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
230. [Status [AgainstMyWill_Panic] — opis] 턴 시작 시 합 위력 감소 10, 위력 감소 5 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=AgainstMyWill_Panic].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 10 Clash Power Down and 5 Power Down
   PL: Na początku tury zyskuje Spadek Siły Starcia 10, Spadek Mocy 5
231. [Status [IndexPrescriptRien_0] — nazwa] 지령[단말기] I
   źródło: Bufs-a1c9p3.json :: dataList[id=IndexPrescriptRien_0].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptRien_0]`
   limit: do 40 znaków
   EN: Prescript: [Device] I
   PL: Nakaz [Urządzenie] I
232. [Status [IndexPrescriptRien_0] — opis] 지령 대상을 공격하여 적중한다. 기한은 첫 번째 턴까지.\n\n- 턴 시작 시 해금이 없을 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 3
   źródło: Bufs-a1c9p3.json :: dataList[id=IndexPrescriptRien_0].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack and hit a Prescript's Target before the first turn ends.\n\n- Turn Start: Gain this effect when this unit has no Unlock\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 3
   PL: Zaatakuj i traf cel Nakazu. Termin: do pierwszej tury.\n\n- Zyskiwany na początku tury, gdy brak Odblokowania\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 3
233. [Status [IndexPrescriptRien_1] — nazwa] 지령[단말기] II
   źródło: Bufs-a1c9p3.json :: dataList[id=IndexPrescriptRien_1].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptRien_1]`
   limit: do 40 znaków
   EN: Prescript: [Device] II
   PL: Nakaz [Urządzenie] II
234. [Status [IndexPrescriptRien_1] — opis] 지령 대상을 공격하여 적중한다. 또는 이번 턴에 공격을 4회 이상 적중한다. 기한은 네 번째 턴까지.\n\n- 턴 시작 시 해금 - I일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 6
   źródło: Bufs-a1c9p3.json :: dataList[id=IndexPrescriptRien_1].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack and hit a Prescript's Target; or, before this turn passes, hit with 4 or more attacks. Complete before the 4th turn.\n\n- Turn Start: Gain this effect when this unit has Unlock - 1\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 6
   PL: Zaatakuj i traf cel Nakazu. Albo traf atakiem co najmniej 4 razy w tej turze. Termin: do czwartej tury.\n\n- Zyskiwany na początku tury przy Odblokowaniu - I\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 6
235. [Status [IndexPrescriptRien_2] — nazwa] 지령[단말기] III
   źródło: Bufs-a1c9p3.json :: dataList[id=IndexPrescriptRien_2].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptRien_2]`
   limit: do 40 znaków
   EN: Prescript: [Device] III
   PL: Nakaz [Urządzenie] III
236. [Status [IndexPrescriptRien_2] — opis] 아홉 종류의 무기를 사용하는 강력한 스킬을 사용한다.\n\n- 턴 시작 시 해금 - II일 경우 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: Bufs-a1c9p3.json :: dataList[id=IndexPrescriptRien_2].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Use a powerful Skill that uses 9 different weapon types.\n\n- Turn Start: Gain this effect if this unit has Unlock - II\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Użyj potężnej umiejętności z dziewięcioma rodzajami broni.\n\n- Zyskiwany na początku tury przy Odblokowaniu - II\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 9
237. [Status [IndexPrescriptRien_3] — nazwa] 지령[단말기] IV
   źródło: Bufs-a1c9p3.json :: dataList[id=IndexPrescriptRien_3].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptRien_3]`
   limit: do 40 znaków
   EN: Prescript: [Device] IV
   PL: Nakaz [Urządzenie] IV
238. [Status [IndexPrescriptRien_3] — opis] 모든 방해물을 처치한다. 기한은 다음 지령이 오기 전까지.\n\n- 턴 시작 시 해금 - III일 경우 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=IndexPrescriptRien_3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Eliminate all obstacles before the next Prescript arrives.\n\n- Turn Start: Gain this effect if this unit has Unlock - III
   PL: Zabij wszystkich, którzy stoją na drodze. Termin: do nadejścia następnego Nakazu.\n\n- Zyskiwany na początku tury przy Odblokowaniu - III
239. [Status [IndexPrescript_RienSecondPhase] — nazwa] 지령[단말기] - 경고
   źródło: Bufs-a1c9p3.json :: dataList[id=IndexPrescript_RienSecondPhase].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescript_RienSecondPhase]`
   limit: do 50 znaków
   EN: Prescript: [Device] - Warning
   PL: Nakaz [Urządzenie] - Ostrzeżenie
240. [Status [IndexPrescript_RienSecondPhase] — opis] 지령 대상을 우선적으로 처치한다.\n\n- 두 번째 페이즈부터 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=IndexPrescript_RienSecondPhase].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Prioritize eliminating The Prescript's Target.\n\n- Gain this effect starting from the 2nd phase
   PL: Najpierw zabij cel Nakazu.\n\n- Zyskiwany od drugiej fazy
241. [Status [IndexPrescript_RienSecondPhase] — tekst klimatyczny] ‘지령이 수행되지 않을 때마다 단말기가 내는 비프음은 점차 빨라진다.’\n\n‘그 긴박한 울림에 나의 심박수도 높아져가는 것만 같다.’
   źródło: Bufs-a1c9p3.json :: dataList[id=IndexPrescript_RienSecondPhase].flavor
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: 'The Device's beeping accelerates with every second I let pass without fulfilling a Prescript.'\n\n'And with it, so do the intervals of my heartbeat.'
   PL: ‘Ilekroć Nakaz nie zostaje wykonany, urządzenie pika coraz szybciej.’\n\n‘Zdaje się, że od tego naglącego dźwięku i mnie przyspiesza tętno.’
242. [Status [UnlockBuff_Rien1] — nazwa] 해금 - I
   źródło: Bufs-a1c9p3.json :: dataList[id=UnlockBuff_Rien1].name
   kontekst: identyfikator statusu w tekstach: `[UnlockBuff_Rien1]`
   limit: do 40 znaków
   EN: Unlock - I
   PL: Odblokowanie - I
243. [Status [UnlockBuff_Rien1] — opis] - 공격 레벨 +1, 방어 레벨 +1\n- 전투 종료 시, 정신력 10 회복
   źródło: Bufs-a1c9p3.json :: dataList[id=UnlockBuff_Rien1].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +1, Defense Level +1\n- Combat End: Heal 10 SP
   PL: - Poziom ataku +1, poziom obrony +1\n- Na koniec walki odzyskuje 10 pkt Poczytalności
244. [Status [UnlockBuff_Rien2] — nazwa] 해금 - II
   źródło: Bufs-a1c9p3.json :: dataList[id=UnlockBuff_Rien2].name
   kontekst: identyfikator statusu w tekstach: `[UnlockBuff_Rien2]`
   limit: do 40 znaków
   EN: Unlock - II
   PL: Odblokowanie - II
245. [Status [UnlockBuff_Rien2] — opis] - 공격 레벨 +2, 방어 레벨 +2\n- 전투 종료 시, 정신력 20 회복
   źródło: Bufs-a1c9p3.json :: dataList[id=UnlockBuff_Rien2].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +2, Defense Level +2\n- Combat End: Heal 20 SP
   PL: - Poziom ataku +2, poziom obrony +2\n- Na koniec walki odzyskuje 20 pkt Poczytalności
246. [Status [UnlockBuff_Rien3] — nazwa] 해금 - III
   źródło: Bufs-a1c9p3.json :: dataList[id=UnlockBuff_Rien3].name
   kontekst: identyfikator statusu w tekstach: `[UnlockBuff_Rien3]`
   limit: do 40 znaków
   EN: Unlock - III
   PL: Odblokowanie - III
247. [Status [UnlockBuff_Rien3] — opis] - 공격 레벨 +3, 방어 레벨 +3\n- 전투 종료 시, 정신력 30 회복
   źródło: Bufs-a1c9p3.json :: dataList[id=UnlockBuff_Rien3].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level +3, Defense Level +3\n- Combat End: Heal 30 SP
   PL: - Poziom ataku +3, poziom obrony +3\n- Na koniec walki odzyskuje 30 pkt Poczytalności
248. [Status [KarmaOfIndexRien] — nazwa] 카르마
   źródło: Bufs-a1c9p3.json :: dataList[id=KarmaOfIndexRien].name
   kontekst: identyfikator statusu w tekstach: `[KarmaOfIndexRien]`
   limit: do 40 znaków
   EN: Karmic Consequence
   PL: Karma
249. [Status [KarmaOfIndexRien] — opis] - 턴 시작 시\n· 수치 10당 방어 레벨 감소 1 얻음\n· 수치 20당 취약 1 얻음\n- 수치 40당 합 위력 감소 1 얻음\n- 최대 100
   źródło: Bufs-a1c9p3.json :: dataList[id=KarmaOfIndexRien].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 1 Defense Level Down for every 10 Stack\n· Gain 1 Fragile for every 20 Stack\n· Gain 1 Clash Power Down for every 40 Stack\n- Max Stack: 100
   PL: - Na początku tury\n· za każde 10 punktów wartości zyskuje Spadek Poziomu Obrony 1\n· za każde 20 punktów wartości zyskuje Podatność 1\n- Za każde 40 punktów wartości zyskuje Spadek Siły Starcia 1\n- Maks. 100
250. [Status [KarmaOfIndexRien_2Phase] — nazwa] 카르마 [포르투나]
   źródło: Bufs-a1c9p3.json :: dataList[id=KarmaOfIndexRien_2Phase].name
   kontekst: identyfikator statusu w tekstach: `[KarmaOfIndexRien_2Phase]`
   limit: do 40 znaków
   EN: Karmic Consequence [Fortuna]
   PL: Karma [Fortuna]
251. [Status [KarmaOfIndexRien_2Phase] — opis] - 턴 시작 시\n· 수치 10당 방어 레벨 감소 1 얻음\n· 수치 20당 취약 1 얻음\n- 수치 40당 합 위력 감소 1 얻음\n- 최대 200
   źródło: Bufs-a1c9p3.json :: dataList[id=KarmaOfIndexRien_2Phase].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 1 Defense Level Down for every 10 Stack\n· Gain 1 Fragile for every 20 Stack\n· Gain 1 Clash Power Down for every 40 Stack\n- Max Stack: 200
   PL: - Na początku tury\n· za każde 10 punktów wartości zyskuje Spadek Poziomu Obrony 1\n· za każde 20 punktów wartości zyskuje Podatność 1\n- Za każde 40 punktów wartości zyskuje Spadek Siły Starcia 1\n- Maks. 200
252. [Status [KarmaOfIndexRien_2Phase] — tekst klimatyczny] O Fortúna velut luna statu variabilis
   źródło: Bufs-a1c9p3.json :: dataList[id=KarmaOfIndexRien_2Phase].flavor
   limit: do 120 znaków
   EN: O Fortúna velut luna statu variabilis
   PL: O Fortúna velut luna statu variabilis
253. [Status [BurningWoundRien_Mask] — nazwa] 뤼엔의 가면
   źródło: Bufs-a1c9p3.json :: dataList[id=BurningWoundRien_Mask].name
   kontekst: identyfikator statusu w tekstach: `[BurningWoundRien_Mask]`
   limit: do 40 znaków
   EN: Rien's Mask
   PL: Maska Riena
254. [Status [BurningWoundRien_Mask] — opis] - 공격 레벨 -5, 방어 레벨 -5\n- 수치 1당, 화상 또는 출혈을 부여하는 스킬(위력, 횟수, 특수 키워드 포함)로 받는 피해 +5%\n· 화상과 출혈 둘 다 부여 시, 대신 +7.5%\n- 최대 1
   źródło: Bufs-a1c9p3.json :: dataList[id=BurningWoundRien_Mask].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -5, Defense Level -5\n- For every Stack, take +5% damage from Skills that inflict Burn or Bleed (includes Potency, Count, and Unique variants)\n· If the Skill inflicts both Burn and Bleed, take +7.5% damage for every Stack instead\n- Max Stack: 1
   PL: - Poziom ataku -5, poziom obrony -5\n- Za każdy punkt wartości otrzymywane obrażenia od umiejętności nakładających Oparzenie lub Krwawienie (moc, licznik i specjalne słowa kluczowe) +5%\n· przy nakładaniu obu zamiast tego +7,5%\n- Maks. 1
255. [Status [BurningWoundRien_Mask] — tekst klimatyczny] “볼 때마다 아파서 가리고 있어.”
   źródło: Bufs-a1c9p3.json :: dataList[id=BurningWoundRien_Mask].flavor
   limit: do 120 znaków
   EN: "I keep it covered because it hurts to even look at."
   PL: “Zasłaniam, bo boli za każdym razem, gdy patrzę.”
256. [Status [BurningWoundRien] — nazwa] 이글거리는 상처
   źródło: Bufs-a1c9p3.json :: dataList[id=BurningWoundRien].name
   kontekst: identyfikator statusu w tekstach: `[BurningWoundRien]`
   limit: do 40 znaków
   EN: Sizzling Wound
   PL: Skwiercząca Rana
257. [Status [BurningWoundRien] — opis] - 공격 레벨 -5, 방어 레벨 -5\n- 턴 시작 시 수치 1당, 화상 횟수 1, 출혈 횟수 1 증가\n- 수치 1당, 화상 또는 출혈을 부여하는 스킬(위력, 횟수, 특수 키워드 포함)로 받는 피해 +10%\n· 화상과 출혈 둘 다 부여 시, 대신 +15%\n- 최대 5
   źródło: Bufs-a1c9p3.json :: dataList[id=BurningWoundRien].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -5, Defense Level -5\n- Turn Start: Gain +1 Burn Count and +1 Bleed Count for every Stack\n- For every Stack, take +10% damage from Skills that inflict Burn or Bleed (includes Potency, Count, and Unique variants)\n· If the Skill inflicts both Burn and Bleed, take +15% damage for every Stack instead\n- Max Stack: 5
   PL: - Poziom ataku -5, poziom obrony -5\n- Na początku tury za każdy punkt wartości licznik Oparzenia +1, licznik Krwawienia +1\n- Za każdy punkt wartości otrzymywane obrażenia od umiejętności nakładających Oparzenie lub Krwawienie (moc, licznik i specjalne słowa kluczowe) +10%\n· przy nakładaniu obu zamiast tego +15%\n- Maks. 5
258. [Status [BurningWoundRien] — tekst klimatyczny] 그 검이 가까워지면 상처는 아물지 않고, 검결의 열로 타들어간 살점이 다시 익어간다.
   źródło: Bufs-a1c9p3.json :: dataList[id=BurningWoundRien].flavor
   limit: do 130 znaków
   EN: When in proximity of the sword, the wound unheals and the flesh that once cooled burns once again.
   PL: Gdy ten miecz się zbliża, rana się nie goi, a ciało spalone żarem sensu ostrza piecze się na nowo.
259. [Status [Shin_Rien] — nazwa] 신(心) - 뤼엔
   źródło: Bufs-a1c9p3.json :: dataList[id=Shin_Rien].name
   kontekst: identyfikator statusu w tekstach: `[Shin_Rien]`
   limit: do 40 znaków
   EN: Shin (心) - Rien
   PL: Shin - Rien
260. [Status [Shin_Rien] — opis] - 턴 시작 시 잃은 체력에 비례하여,\n· 15%당 피해량 증가 1 얻음 (최대 5)\n· 40%당 공격 위력 증가 1 얻음 (최대 2)\n- 자신의 스킬로 얻는 호흡 위력 +1, 호흡 횟수 +1\n- 자신의 정신력이 대상보다 높으면, 정신력 차이 2당 피해량 +1% (최대 30%)
   źródło: Bufs-a1c9p3.json :: dataList[id=Shin_Rien].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Based on the missing HP on this unit...\n· Gain 1 Damage Up for every 15% missing HP (max 5)\n· Gain 1 Attack Power Up for every 40% missing HP (max 2)\n- Gain +1 more Poise Potency and Count from this unit's Skills\n- If this unit's SP is higher than the target's, deal +1% damage for every 2 SP difference (max 30%)
   PL: - Na początku tury, zależnie od utraconego HP:\n· za każde 15% zyskuje Wzrost Obrażeń 1 (maks. 5)\n· za każde 40% zyskuje Wzrost Mocy Ataku 1 (maks. 2)\n- Oddech zyskiwany z własnych umiejętności: moc +1, licznik +1\n- Jeśli własna Poczytalność jest wyższa niż u celu, obrażenia +1% za każde 2 punkty różnicy (maks. 30%)
261. [Status [StackRienSpecialSkill] — nazwa] 대행 [헤르메스]
   źródło: Bufs-a1c9p3.json :: dataList[id=StackRienSpecialSkill].name
   kontekst: identyfikator statusu w tekstach: `[StackRienSpecialSkill]`
   limit: do 40 znaków
   EN: Procuration [Hermes]
   PL: Pełnomocnictwo [Hermes]
262. [Status [StackRienSpecialSkill] — opis] - 공격 스킬 사용 시, 1 얻음 (스킬별 1회, 동일한 스킬로 2 이상 획득 불가)\n- 턴 시작 시 수치가 9면, 강력한 스킬을 사용\n- 특정 스킬에서 소모
   źródło: Bufs-a1c9p3.json :: dataList[id=StackRienSpecialSkill].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 1 Stack when using an Attack Skill (once per Skill; does not gain Stack from the same Skill twice)\n- Turn Start: at 9 Stack, use a powerful Skill\n- Consumed when using a certain Skill
   PL: - Przy użyciu umiejętności ataku zyskuje 1 (1 raz na umiejętność, ta sama umiejętność nie daje 2 lub więcej)\n- Jeśli na początku tury wartość wynosi 9, używa potężnej umiejętności\n- Zużywane przez określone umiejętności
263. [Status [StackRienSpecialSkill] — tekst klimatyczny] “신의 뜻에 따라.”
   źródło: Bufs-a1c9p3.json :: dataList[id=StackRienSpecialSkill].flavor
   limit: do 120 znaków
   EN: "As my god commands."
   PL: “Zgodnie z wolą boską.”
264. [Status [RienWeapon01Hatchet] — nazwa] 손도끼로 갈비뼈를 찍어 내릴 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon01Hatchet].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon01Hatchet]`
   limit: do 70 znaków
   EN: When hacking through the ribs with a hatchet...
   PL: Gdy toporkiem trzeba rąbać żebra…
265. [Status [RienWeapon01Hatchet] — opis] - 타격 피해를 입힘\n- 파괴되지 않고 적중 시, 호흡 2 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon01Hatchet].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- On Hit without Cracking, gain 2 Poise
   PL: - Zadaje obrażenia od Uderzenia\n- Przy trafieniu całą monetą zyskuje Oddech 2
266. [Status [RienWeapon01Hatchet2phase] — nazwa] 손도끼로 갈비뼈를 찍어 내릴 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon01Hatchet2phase].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon01Hatchet2phase]`
   (powtórzenie elementu 264 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
267. [Status [RienWeapon01Hatchet2phase] — opis] - 타격 피해를 입힘\n- 파괴되지 않고 적중 시, 호흡 2 얻음, 호흡 횟수 2 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon01Hatchet2phase].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- On Hit without Cracking, gain 2 Poise and +2 Poise Count
   PL: - Zadaje obrażenia od Uderzenia\n- Przy trafieniu całą monetą zyskuje Oddech 2 (licznik +2)
268. [Status [RienWeapon01Hatchet2phase] — tekst klimatyczny] “이건 꽝에 가깝지만 포크보다는 낫지.”
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon01Hatchet2phase].flavor
   limit: do 120 znaków
   EN: "This is barely a weapon, but it's better than a fork."
   PL: “To właściwie pudło, ale i tak lepsze od widelca.”
269. [Status [RienWeapon02Stiletto] — nazwa] 스틸레토로 허파를 꿰뚫을 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon02Stiletto].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon02Stiletto]`
   limit: do 70 znaków
   EN: When penetrating the lungs with a stiletto...
   PL: Gdy sztyletem trzeba przebić płuco…
270. [Status [RienWeapon02Stiletto] — opis] - 관통 피해를 입힘\n- 파괴되지 않고 적중 시, 침잠 2 부여
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon02Stiletto].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- On Hit Without Cracking, inflict 2 Sinking
   PL: - Zadaje obrażenia od Przebicia\n- Przy trafieniu całą monetą nakłada Zatonięcie 2
271. [Status [RienWeapon02Stiletto2phase] — nazwa] 스틸레토로 허파를 꿰뚫을 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon02Stiletto2phase].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon02Stiletto2phase]`
   (powtórzenie elementu 269 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
272. [Status [RienWeapon02Stiletto2phase] — opis] - 관통 피해를 입힘\n- 파괴되지 않고 적중 시, 침잠 2 부여, 침잠 횟수 2 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon02Stiletto2phase].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- On Hit without Cracking, inflict 2 Sinking and +2 Sinking Count
   PL: - Zadaje obrażenia od Przebicia\n- Przy trafieniu całą monetą nakłada Zatonięcie 2 (licznik +2)
273. [Status [RienWeapon02Stiletto2phase] — tekst klimatyczny] “횡으로 휘둘러야 하는 상황에 이게 나왔을 때는 식은땀이 나더구나. 나하고는 맞지 않아.”
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon02Stiletto2phase].flavor
   limit: do 230 znaków
   EN: "I couldn't help but feel a dreadful chill run down my back whenever I'm given this weapon when the situation calls for a horizontal swing. I find it hard to work with this."
   PL: “Kiedy wypadł w chwili, gdy trzeba było ciąć w poprzek, oblał mnie zimny pot. Nie pasuje do mnie.”
274. [Status [RienWeapon03Greatsword] — nazwa] 바스타드 소드로 어깨와 머리를 짓이길 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon03Greatsword].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon03Greatsword]`
   limit: do 100 znaków
   EN: When cleaving through the shoulder and the skull with a bastard sword...
   PL: Gdy półtorakiem trzeba zmiażdżyć bark i głowę…
275. [Status [RienWeapon03Greatsword] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시, 다음 턴에 공격 레벨 증가 1 얻음 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon03Greatsword].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +5% damage\n- On Hit without Cracking, gain 1 Offense Level Up next turn (2 times per turn)
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +5%\n- Przy trafieniu całą monetą zyskuje na następną turę Wzrost Poziomu Ataku 1 (2 razy na turę)
276. [Status [RienWeapon03Greatsword2phase] — nazwa] 바스타드 소드로 어깨와 머리를 짓이길 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon03Greatsword2phase].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon03Greatsword2phase]`
   (powtórzenie elementu 274 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
277. [Status [RienWeapon03Greatsword2phase] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +7.5%\n- 파괴되지 않고 적중 시, 다음 턴까지 공격 레벨 증가 1 얻음 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon03Greatsword2phase].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +7.5% damage\n- On Hit without Cracking, gain 1 Offense Level Up until next turn (2 times per turn)
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +7,5%\n- Przy trafieniu całą monetą zyskuje do następnej tury Wzrost Poziomu Ataku 1 (2 razy na turę)
278. [Status [RienWeapon03Greatsword2phase] — tekst klimatyczny] “이 검은 무난하지만, 너무 무난해서 아쉬울 때가 있지. 그래도 기본기를 갖췄다면 충분히 쓸 만하단다.”
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon03Greatsword2phase].flavor
   limit: do 240 znaków
   EN: "This sword, it's... passable, but that quality in and of itself leaves a lot to be desired. Nevertheless, it can still be a trusty weapon as long as your fundamental skills are solid."
   PL: “Ten miecz jest przyzwoity, ale przez tę przyzwoitość czasem czegoś brakuje. Jeśli jednak ma się podstawy, całkiem wystarczy.”
279. [Status [RienWeapon04Rapier] — nazwa] 레이피어로 몸에 10개 이상의 구멍을 내야할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon04Rapier].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon04Rapier]`
   limit: do 80 znaków
   EN: When punching 10 or more holes in the torso with a rapier...
   PL: Gdy rapierem trzeba zrobić w ciele co najmniej 10 dziur…
280. [Status [RienWeapon04Rapier] — opis] - 관통 피해를 입힘\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시, 다음 턴에 방어 레벨 감소 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon04Rapier].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- This Coin deals +5% damage\n- On Hit without Cracking, inflict 1 Defense Level Down next turn (2 times per turn)
   PL: - Zadaje obrażenia od Przebicia\n- Obrażenia tej monety +5%\n- Przy trafieniu całą monetą nakłada na następną turę Spadek Poziomu Obrony 1 (2 razy na turę)
281. [Status [RienWeapon04Rapier2phase] — nazwa] 레이피어로 몸에 10개 이상의 구멍을 내야할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon04Rapier2phase].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon04Rapier2phase]`
   (powtórzenie elementu 279 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
282. [Status [RienWeapon04Rapier2phase] — opis] - 관통 피해를 입힘\n- 해당 코인의 피해량 +7.5%\n- 파괴되지 않고 적중 시, 다음 턴까지 방어 레벨 감소 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon04Rapier2phase].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- This Coin deals +7.5% damage\n- On Hit without Cracking, inflict 1 Defense Level Down until next turn (2 times per turn)
   PL: - Zadaje obrażenia od Przebicia\n- Obrażenia tej monety +7,5%\n- Przy trafieniu całą monetą nakłada do następnej tury Spadek Poziomu Obrony 1 (2 razy na turę)
283. [Status [RienWeapon04Rapier2phase] — tekst klimatyczny] “스틸레토보다 예리하고 긴 무기지. 나는 기교를 좋아해서, 레이피어도 좋아한단다.”
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon04Rapier2phase].flavor
   limit: do 180 znaków
   EN: "A weapon longer and sharper than the stiletto. I enjoy the rapier as well, as it lends itself quite well to more dexterous techniques."
   PL: “Broń ostrzejsza i dłuższa niż sztylet. Lubię finezję, więc rapier też lubię.”
284. [Status [RienWeapon05Sledgehammer] — nazwa] 망치로 뒤통수를 으깨야 할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon05Sledgehammer]`
   limit: do 80 znaków
   EN: When caving in the back of the skull with a hammer...
   PL: Gdy młotem trzeba rozbić potylicę…
285. [Status [RienWeapon05Sledgehammer] — opis] - 타격 피해를 입힘\n- 해당 코인의 피해량 +5%\n- 파괴되지 않고 적중 시, 3만큼 흐트러짐 피해
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- This Coin deals +5% damage\n- On Hit without Cracking, raise target's Stagger Threshold by 3
   PL: - Zadaje obrażenia od Uderzenia\n- Obrażenia tej monety +5%\n- Przy trafieniu całą monetą zadaje 3 pkt obrażeń przełamania
286. [Status [RienWeapon05Sledgehammer2phase] — nazwa] 망치로 뒤통수를 으깨야 할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer2phase].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon05Sledgehammer2phase]`
   (powtórzenie elementu 284 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
287. [Status [RienWeapon05Sledgehammer2phase] — opis] - 타격 피해를 입힘\n- 해당 코인의 피해량 +7.5%\n- 파괴되지 않고 적중 시, 5만큼 흐트러짐 피해
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer2phase].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- This Coin deals +7.5% damage\n- On Hit without Cracking, raise target's Stagger Threshold by 5
   PL: - Zadaje obrażenia od Uderzenia\n- Obrażenia tej monety +7,5%\n- Przy trafieniu całą monetą zadaje 5 pkt obrażeń przełamania
288. [Status [RienWeapon05Sledgehammer2phase] — tekst klimatyczny] “단순하지만 확실하지. 손도끼처럼 애매하지 않아. 확실히 터트릴 수 있어.”
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon05Sledgehammer2phase].flavor
   limit: do 120 znaków
   EN: "Simple, but final. It's not a half-measure like a hatchet—it <i>will</i> crush whatever it hits."
   PL: “Prosty, ale pewny. Nie taki nijaki jak toporek. Rozsadza jak należy.”
289. [Status [RienWeapon06Ultragreatsword] — nazwa] 커다란 검으로 몸통을 갈라야 할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon06Ultragreatsword].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon06Ultragreatsword]`
   limit: do 60 znaków
   EN: When rending the body with a greatsword...
   PL: Gdy wielkim mieczem trzeba rozpłatać tułów…
290. [Status [RienWeapon06Ultragreatsword] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +10%\n- 파괴되지 않고 적중 시, 참격 취약 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon06Ultragreatsword].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +10% damage\n- On Hit without Cracking, inflict 1 Slash Fragility (2 times per turn)
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +10%\n- Przy trafieniu całą monetą nakłada Podatność na Cięcie 1 (2 razy na turę)
291. [Status [RienWeapon06Ultragreatsword2phase] — nazwa] 커다란 검으로 몸통을 갈라야 할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon06Ultragreatsword2phase].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon06Ultragreatsword2phase]`
   limit: do 60 znaków
   EN: When rending the body with a great sword...
   PL: Gdy wielkim mieczem trzeba rozpłatać tułów…
292. [Status [RienWeapon06Ultragreatsword2phase] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +15%\n- 파괴되지 않고 적중 시, 다음 턴까지 참격 취약 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon06Ultragreatsword2phase].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +15% damage\n- On Hit without Cracking, inflict 1 Slash Fragility until next turn (2 times per turn)
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +15%\n- Przy trafieniu całą monetą nakłada do następnej tury Podatność na Cięcie 1 (2 razy na turę)
293. [Status [RienWeapon06Ultragreatsword2phase] — tekst klimatyczny] “이렇게 크고 무거운 검은 무엇보다 무게중심이 중요하단다.”\n“그리고 중량을 이용하는 게 좋지.”\n“5층 옥상에서 떨어지며 이걸로 1급 해결사를 암살했을 때가 생각나는구나.”
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon06Ultragreatsword2phase].flavor
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "When it comes to wielding blades of ponderous size and weight, such as this one, it is important to find your center of gravity."\n"And of course, don't forget to take advantage of its sheer mass."\n"I once jumped from the rooftop of a five-story building with this weapon and dropped on top of a Grade 1 Fixer's head, killing him instantly."
   PL: “W tak wielkim i ciężkim mieczu najważniejszy jest środek ciężkości.”\n“I dobrze jest wykorzystać masę.”\n“Przypomina mi się, jak spadając z dachu piątego piętra, zabiłem nim Fiksera 1. klasy.”
294. [Status [RienWeapon07Lance] — nazwa] 랜스로 20인치의 구멍을 내야 할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon07Lance].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon07Lance]`
   limit: do 60 znaków
   EN: When boring a 20-inch hole with a lance...
   PL: Gdy lancą trzeba wybić 20-calową dziurę…
295. [Status [RienWeapon07Lance] — opis] - 관통 피해를 입힘\n- 해당 코인의 피해량 +10%\n- 파괴되지 않고 적중 시, 관통 취약 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon07Lance].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- This Coin deals +10% damage\n- On Hit without Cracking, inflict 1 Pierce Fragility (2 times per turn)
   PL: - Zadaje obrażenia od Przebicia\n- Obrażenia tej monety +10%\n- Przy trafieniu całą monetą nakłada Podatność na Przebicie 1 (2 razy na turę)
296. [Status [RienWeapon07Lance2phase] — nazwa] 랜스로 20인치의 구멍을 내야 할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon07Lance2phase].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon07Lance2phase]`
   (powtórzenie elementu 294 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
297. [Status [RienWeapon07Lance2phase] — opis] - 관통 피해를 입힘\n- 해당 코인의 피해량 +15%\n- 파괴되지 않고 적중 시, 다음 턴까지 관통 취약 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon07Lance2phase].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Pierce damage\n- This Coin deals +15% damage\n- On Hit without Cracking, inflict 1 Pierce Fragility until next turn (2 times per turn)
   PL: - Zadaje obrażenia od Przebicia\n- Obrażenia tej monety +15%\n- Przy trafieniu całą monetą nakłada do następnej tury Podatność na Przebicie 1 (2 razy na turę)
298. [Status [RienWeapon07Lance2phase] — tekst klimatyczny] “당첨인 무기야. 이 랜스에는 자체적인 가속 기능도 있어서 저 멀리서도 벽이나 가로막는 자들을 다 뚫어가며 목표까지 꿰뚫을 수 있지.”
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon07Lance2phase].flavor
   limit: do 290 znaków
   EN: "I'd consider this weapon a jackpot. This lance has a self-propelling property as well, which is what allows it to punch through the target—and anything that stands between us as well, whether that is a wall or a person."
   PL: “To wygrany los. Ta lanca ma własne przyspieszenie, więc nawet z daleka przebije ściany i wszystkich, którzy stoją na drodze, aż do celu.”
299. [Status [RienWeapon08Chain] — nazwa] 채찍으로 살점을 만 갈래 떼어내야 할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon08Chain].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon08Chain]`
   limit: do 80 znaków
   EN: When ripping the flesh to ten thousand strips with a whip...
   PL: Gdy biczem trzeba poszarpać ciało na dziesięć tysięcy strzępów…
300. [Status [RienWeapon08Chain] — opis] - 타격 피해를 입힘\n- 해당 코인의 피해량 +10%\n- 파괴되지 않고 적중 시, 타격 취약 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon08Chain].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- This Coin deals +10% damage\n- On Hit without Cracking, inflict 1 Blunt Fragility (2 times per turn)
   PL: - Zadaje obrażenia od Uderzenia\n- Obrażenia tej monety +10%\n- Przy trafieniu całą monetą nakłada Podatność na Uderzenie 1 (2 razy na turę)
301. [Status [RienWeapon08Chain2phase] — nazwa] 채찍으로 살점을 만 갈래 떼어내야 할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon08Chain2phase].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon08Chain2phase]`
   (powtórzenie elementu 299 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
302. [Status [RienWeapon08Chain2phase] — opis] - 타격 피해를 입힘\n- 해당 코인의 피해량 +15%\n- 파괴되지 않고 적중 시, 다음 턴까지 타격 취약 1 부여 (턴당 2회)
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon08Chain2phase].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Blunt damage\n- This Coin deals +15% damage\n- On Hit without Cracking, inflict 1 Blunt Fragility until next turn (2 times per turn)
   PL: - Zadaje obrażenia od Uderzenia\n- Obrażenia tej monety +15%\n- Przy trafieniu całą monetą nakłada do następnej tury Podatność na Uderzenie 1 (2 razy na turę)
303. [Status [RienWeapon08Chain2phase] — tekst klimatyczny] “누군가에게는 꽝일 수 있겠지만… 나는 마음에 들어.”\n“이 채찍에 맞은 사람은 살점이 떨어져 피를 흘린단다. 그러다가 점점 고통과 탈진으로 허덕이지.”\n“점점 약해져 가는 모습을 볼 수 있는 게 좋아. 그리고 급할 때는 교살용으로도 쓸 수 있지.”
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon08Chain2phase].flavor
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "While some may equate this weapon to losing a lottery... I am quite fond of it."\n"When this whip cracks, it doesn't just make them bleed; it tears a strip off the target's flesh, and with it their resolve and energy."\n"I appreciate that it lets me observe the full process of how someone is deconstructed as they are weakened. Oh, and it can also be used to strangle in a pinch."
   PL: “Dla kogoś to może pudło… ale mnie się podoba.”\n“Od tego bicza odpada ciało i płynie krew. A potem człowiek coraz bardziej męczy się z bólu i wyczerpania.”\n“Lubię patrzeć, jak słabnie. A w nagłej potrzebie można nim też dusić.”
304. [Status [RienWeapon09Scythe] — nazwa] 낫으로… 누군가처럼 공간을 따라 베어내야 할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon09Scythe].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon09Scythe]`
   limit: do 110 znaków
   EN: When lacerating through space itself with a scythe, like a certain someone...
   PL: Gdy kosą… trzeba ciąć wzdłuż samej przestrzeni, jak pewna osoba…
305. [Status [RienWeapon09Scythe] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +20%\n- 파괴되지 않고 적중 시, 반드시 크리티컬로 적중
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon09Scythe].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +20% damage\n- On Hit without Cracking, it hits a guaranteed Crit
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +20%\n- Przy trafieniu całą monetą zawsze trafia krytycznie
306. [Status [RienWeapon09Scythe2phase] — nazwa] 낫으로… 누군가처럼 공간을 따라 베어내야 할 때는…
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon09Scythe2phase].name
   kontekst: identyfikator statusu w tekstach: `[RienWeapon09Scythe2phase]`
   (powtórzenie elementu 304 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
307. [Status [RienWeapon09Scythe2phase] — opis] - 참격 피해를 입힘\n- 해당 코인의 피해량 +30%\n- 파괴되지 않고 적중 시, 반드시 크리티컬로 적중
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon09Scythe2phase].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals Slash damage\n- This Coin deals +30% damage\n- On Hit without Cracking, it hits a guaranteed Crit
   PL: - Zadaje obrażenia od Cięcia\n- Obrażenia tej monety +30%\n- Przy trafieniu całą monetą zawsze trafia krytycznie
308. [Status [RienWeapon09Scythe2phase] — tekst klimatyczny] “낫은… 너무나 난해했지만, 푸른잔향이 싸우는 모습을 보니 감이 오더구나.”\n“그 후로도 한동안 지령이 내게 낫만을 쓰게 해서 어떤 무기보다 이 낫을 잘 다루고 좋아한단다.”\n“그리고 가장 잘 벨 수도 있지. 공간을 베는 기술에는 여러 가지가 있지만… 음. 이건 나중에 들려주는 게 좋겠어.”
   źródło: Bufs-a1c9p3.json :: dataList[id=RienWeapon09Scythe2phase].flavor
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "The scythe... I could not for the life of me understand how to use this weapon until I saw that Blue Reverberation wield his own."\n"Even after I had observed him, the Prescript continued to give me no other weapons than the scythe for a while. Eventually, it became my favorite, most familiar, and sharpest weapon."\n"This weapon also cuts the best out of them all. While there are many techniques to cut through space itself— Hm. Perhaps this story is best saved for another time."
   PL: “Kosa… była o wiele za trudna, ale zobaczyłem, jak walczy Błękitny Pogłos, i załapałem.”\n“Potem Nakaz przez jakiś czas kazał mi używać wyłącznie kosy, więc władam nią lepiej niż czymkolwiek i ją lubię.”\n“No i tnie najlepiej. Technik cięcia przestrzeni jest kilka, ale… hm. O tym lepiej opowiem później.”
309. [Status [Ryoshu_RienBattle_1Phase] — nazwa] 케츠엔 [けつえん]
   źródło: Bufs-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_1Phase].name
   kontekst: identyfikator statusu w tekstach: `[Ryoshu_RienBattle_1Phase]`
   limit: do 40 znaków
   EN: Ketsuen [けつえん]
   PL: Ketsuen
310. [Status [Ryoshu_RienBattle_1Phase] — opis] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 료슈의 체력이 1 미만으로 내려가지 않음\n- 합 위력 +1, 공격 적중 시 피해량 +10%\n- 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 3개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: Bufs-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_1Phase].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ryōshū's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Clash Power +1; On Hit, deal +10% damage\n- On Clash Win, gain 1 E.G.O resource for each of the 3 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 1 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeśli w tej walce żyje co najmniej 1 inny sojusznik, HP Ryōshū nie spada poniżej 1\n- Siła starcia +1, obrażenia przy trafieniu +10%\n- Po wygranym starciu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1 (bez limitu na walkę)\n- Nie może się wycofać
311. [Status [Ryoshu_RienBattle_1Phase] — tekst klimatyczny] 천살성도 - 아라야시키를 제어하기 위해서 만들어진 료슈만의 검집. 꺼지지 않는 불 속에서 단조된 아라야의 E.G.O.
   źródło: Bufs-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_1Phase].flavor
   limit: do 190 znaków
   EN: Ryōshū's one and only scabbard, created to control the Tiansha Star's Blade - Arayashiki. This is Araya's E.G.O, forged in the eternal flame.
   PL: Pochwa stworzona dla samej Ryōshū, by okiełznać Miecz Gwiazdy Rzezi Niebios - Arayashiki. E.G.O Arai wykute w niegasnącym ogniu.
312. [Status [Ryoshu_RienBattle_2Phase] — nazwa] 렌케츠엔 [れんけつえん]
   źródło: Bufs-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_2Phase].name
   kontekst: identyfikator statusu w tekstach: `[Ryoshu_RienBattle_2Phase]`
   limit: do 40 znaków
   EN: Renketsuen [れんけつえん]
   PL: Renketsuen
313. [Status [Ryoshu_RienBattle_2Phase] — opis] - 이번 전투에서 다른 아군이 1명 이상 살아있는 경우, 료슈의 체력이 1 미만으로 내려가지 않음\n- 합 위력 +2, 공격 적중 시 피해량 +25%\n- 대상의 이글거리는 상처 1당\n· 공격 레벨 +1, 방어 레벨 +1\n· 공격 적중 시 피해량 +5% (최대 25%), 기본 E.G.O 스킬을 사용했으면 대신 피해량 +50% (최대 250%)\n- 합 승리 시, 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 1개씩 총 3개 획득\n- 흐트러짐 상태가 되는 피해를 받을 때, 흐트러짐 상태가 되지 않고, 해당 흐트러짐 구간을 제거함. 이후 다음 턴에 공격 위력 증가 1 얻음 (전투당 횟수 제한 없음)\n- 퇴각 불가능
   źródło: Bufs-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_2Phase].desc
   limit: do 780 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Ryōshū's HP cannot drop below 1 as long as there is 1 or more surviving allies in this Encounter\n- Clash Power +2; On Hit, deal +25% damage\n- For every Sizzling Wound Stack on target:\n· Offense Level +1, Defense Level +1\n· Deal +5% damage On Hit (max 25%); if this unit used a Base E.G.O Skill, deal +50% damage per Stack instead (max 250%)\n- On Clash Win, gain 1 E.G.O resource for each of the 3 least-owned Affinities\n- When taking damage that would Stagger this unit, does not get Staggered and remove the corresponding Stagger Threshold; and gain 1 Attack Power Up next turn (no activation cap)\n- Cannot Retreat
   PL: - Jeśli w tej walce żyje co najmniej 1 inny sojusznik, HP Ryōshū nie spada poniżej 1\n- Siła starcia +2, obrażenia przy trafieniu +25%\n- Za każdy punkt efektu Skwiercząca Rana celu:\n· poziom ataku +1, poziom obrony +1\n· obrażenia przy trafieniu +5% (maks. 25%), a przy podstawowej umiejętności E.G.O zamiast tego +50% (maks. 250%)\n- Po wygranym starciu zyskuje łącznie 3 zasoby E.G.O, po 1 losowego typu spośród najsłabiej zgromadzonych\n- Po obrażeniach mających wywołać przełamanie nie wpada w nie i usuwa ten próg przełamania, potem zyskuje na następną turę Wzrost Mocy Ataku 1 (bez limitu na walkę)\n- Nie może się wycofać
314. [Status [Ryoshu_RienBattle_2Phase] — tekst klimatyczny] 희미한 자아만이 남아있는 역설적인 E.G.O.\n오직 상대를 위하는 것처럼 보이더라도, 이는 절대적인 이타성이 아니다.\n타인의 삶이 가진 의미를 자신의 삶보다 우선 시하기 위해서는 절대적인 이기심이 필요하다.\n\n“엄마가 나를 잊지 않았으면 좋겠지만, 이대로 엄마를 잃는 게 나는 더 싫어.”\n“그러니까 나를 먼저 잊고, 자신을 더 소중히 해.”
   źródło: Bufs-a1c9p3.json :: dataList[id=Ryoshu_RienBattle_2Phase].flavor
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: An E.G.O of paradoxical existence, for its ego is faint.\nDo not equate what appears to be utter devotion toward someone else with absolute altruism.\nOne must possess absolute egoism to put the significance of another's life before one's own.\n\n"I don't want mommy to forget about me, but... more than that, I don't wanna lose her."\n"So forget me for now, and take care of yourself."
   PL: Paradoksalne E.G.O, w którym została tylko nikła jaźń.\nChoćby wyglądało na oddane wyłącznie drugiej osobie, nie jest to bezwzględny altruizm.\nBy sens cudzego życia postawić ponad własnym, trzeba bezwzględnego egoizmu.\n\n“Chciałabym, żeby mama mnie nie zapomniała, ale jeszcze bardziej nie chcę jej tak stracić.”\n“Więc najpierw zapomnij o mnie i zadbaj bardziej o siebie.”
315. [Status [PainfulScar_Panic] — nazwa] 모조된 아비
   źródło: Bufs-a1c9p3.json :: dataList[id=PainfulScar_Panic].name
   kontekst: identyfikator statusu w tekstach: `[PainfulScar_Panic]`
   limit: do 40 znaków
   EN: Imitation of a Father
   PL: Imitacja Ojca
316. [Status [PainfulScar_Panic] — opis] - 패닉\n- 턴 시작 시, 화상 5, 화상 횟수 3, 출혈 5, 출혈 횟수 3 얻음\n- 수감자 료슈에게 받는 피해량 +20%
   źródło: Bufs-a1c9p3.json :: dataList[id=PainfulScar_Panic].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 5 Burn, +3 Burn Count, 5 Bleed, and +3 Bleed Count\n- Take +20% damage from Sinner Ryōshū
   PL: - Panika\n- Na początku tury zyskuje Oparzenie 5 (licznik +3), Krwawienie 5 (licznik +3)\n- Obrażenia otrzymywane od Grzesznicy Ryōshū +20%
317. [Status [PainfulScar_LowMorale] — nazwa] 모조된 아비
   źródło: Bufs-a1c9p3.json :: dataList[id=PainfulScar_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[PainfulScar_LowMorale]`
   (powtórzenie elementu 315 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
318. [Status [PainfulScar_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 화상 5, 출혈 5 얻음\n- 수감자 료슈에게 받는 피해량 +10%
   źródło: Bufs-a1c9p3.json :: dataList[id=PainfulScar_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 5 Burn and 5 Bleed\n- Take +10% damage from Sinner Ryōshū
   PL: - Niskie morale\n- Na początku tury zyskuje Oparzenie 5, Krwawienie 5\n- Obrażenia otrzymywane od Grzesznicy Ryōshū +10%
319. [Status [BlackNightmare] — nazwa] 지령 탐닉
   źródło: Bufs-a1c9p3.json :: dataList[id=BlackNightmare].name
   kontekst: identyfikator statusu w tekstach: `[BlackNightmare]`
   limit: do 40 znaków
   EN: Indulgence in Prescripts
   PL: Pogrążenie w Nakazach
320. [Status [BlackNightmare] — opis] - 부여하는 침잠 위력과 횟수 +2\n- 턴 종료 시, 사라지고 (이번 턴에 합 패배한 스킬 수 x 5)만큼 카르마 얻음
   źródło: Bufs-a1c9p3.json :: dataList[id=BlackNightmare].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Inflict +2 more Sinking Potency and Count\n- Expires at Turn End; then, gain (number of Skills that lost a Clash this turn x 5) Karmic Consequence
   PL: - Moc i licznik nakładanego Zatonięcia +2\n- Na koniec tury znika, a postać zyskuje Karmę równą (liczba umiejętności, których starcie przegrano w tej turze, x 5)
321. [Status [BlackNightmare] — tekst klimatyczny] 겉으로는 기꺼이 지령을 수행하는 듯 보이나, 그 이면에는 지령에 대한 원망 또한 엿보인다.\n그러나 모든 고통과 쾌락을 지령이라는 가면을 쓰고 행할 수 있었기에, 그 본망은 지령에 대한 감사함으로 귀결된다.
   źródło: Bufs-a1c9p3.json :: dataList[id=BlackNightmare].flavor
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The acceptance of the Prescripts is apparent in his execution of them; yet, on the other side of the mask, one may glimpse a hint of resentment for them.\nHowever, as he could indulge in all the suffering and pleasures of the world behind the mask of "Prescripts," his true immanent yearning is concluded by that of gratitude.
   PL: Na zewnątrz zdaje się chętnie wypełniać Nakazy, lecz pod spodem widać też żal do nich.\nA jednak cały ból i rozkosz mogła zadawać w masce Nakazu, więc prawdziwe pragnienie sprowadza się do wdzięczności wobec niego.
322. [Status [RyoshuParrySojiWe] — nazwa] 붉은 실
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiWe].name
   kontekst: identyfikator statusu w tekstach: `[RyoshuParrySojiWe]`
   limit: do 40 znaków
   EN: Red String
   PL: Czerwona Nić
323. [Status [RyoshuParrySojiWe] — opis] - 스킬 슬롯 수 +3\n소지 아비에게 가하는 피해량 +50%\n- 이번 전투에서 자신의 스킬 사용 시, 해당 속성의 E.G.O 자원 +1, 가장 수량이 적은 무작위 E.G.O 자원 +1 (턴당 2회)\n- 퇴각 불가능
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiWe].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +3\n- Deal +50% damage to The Pinky Nursefather\n- For this Encounter: After using a Skill, gain 1 E.G.O resource of the Skill's Affinity and 1 E.G.O resource for the least-owned E.G.O resource (2 times per turn)\n- Cannot Retreat
   PL: - Sloty umiejętności +3\nObrażenia zadawane Ojcu Małego Palca +50%\n- W tej walce przy użyciu własnej umiejętności: zasób E.G.O jej typu +1, losowy najmniej zgromadzony zasób E.G.O +1 (2 razy na turę)\n- Nie może się wycofać
324. [Status [RyoshuParrySojiWe] — tekst klimatyczny] ‘이 가느다란 실 하나만이 너와 나를 이어주고 있다면, 나는 온 힘을 다해 이 실을 놓지 않을 거다.’
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiWe].flavor
   limit: do 140 znaków
   EN: 'If this single thread is the only thing that connects you and me, I will cling to it with all my being.'
   PL: ‘Jeśli tylko ta cienka nić łączy ciebie i mnie, ze wszystkich sił jej nie wypuszczę.’
325. [Status [RyoshuParrySojiThey] — nazwa] 붉은 실
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiThey].name
   kontekst: identyfikator statusu w tekstach: `[RyoshuParrySojiThey]`
   (powtórzenie elementu 322 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
326. [Status [RyoshuParrySojiThey] — opis] - 모든 스킬 코인이 파괴 불가 코인으로 변경됨\n- 최종 위력 +4
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiThey].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Converts all Skill Coins into Unbreakable Coins\n- Final Power +4
   PL: - Wszystkie monety umiejętności stają się Niezniszczalnymi Monetami\n- Moc końcowa +4
327. [Status [RyoshuParrySojiThey] — tekst klimatyczny] ‘당신과 나는 이 실 때문에 결국 만나. 피하고 싶어도 계속 마주하게 돼. 이 실은 도무지 끊어지질 않아.’
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParrySojiThey].flavor
   limit: do 160 znaków
   EN: 'Escape as we might, this stubborn thread will force us to cross paths still. It refuses to break, no matter what I do...'
   PL: ‘Przez tę nić ty i ja w końcu się spotkamy. Choćby chciało się tego uniknąć, wciąż stajemy naprzeciw siebie. Ta nić w żaden sposób nie chce pęknąć.’
328. [Status [CriticalDamageUp] — nazwa] 크리티컬 피해량 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=CriticalDamageUp].name
   kontekst: identyfikator statusu w tekstach: `[CriticalDamageUp]`
   limit: do 40 znaków
   EN: Crit DMG Up
   PL: Wzrost Obrażeń Krytycznych
329. [Status [CriticalDamageUp] — opis] 한 턴 동안 스킬로 가하는 크리티컬 피해량이 수치당 10% 증가
   źródło: Bufs-a1c9p3.json :: dataList[id=CriticalDamageUp].desc
   limit: do 120 znaków
   EN: For this turn: Deal +10% damage on Critical Hit for every Stack
   PL: Przez 1 turę obrażenia krytyczne umiejętności rosną o 10% za każdy punkt wartości
330. [Status [KAA1C9ActivateEffect] — nazwa] K사 앰플 사용
   źródło: Bufs-a1c9p3.json :: dataList[id=KAA1C9ActivateEffect].name
   kontekst: identyfikator statusu w tekstach: `[KAA1C9ActivateEffect]`
   limit: do 40 znaków
   EN: K Corp. Ampule Used
   PL: Użyta Ampułka K Corp.
331. [Status [KAA1C9ActivateEffect] — opis] 사용된 K사 앰플
   źródło: Bufs-a1c9p3.json :: dataList[id=KAA1C9ActivateEffect].desc
   limit: do 120 znaków
   EN: Used K Corp. Ampule
   PL: Zużyta ampułka K Corp.
332. [Status [RyoshuParryIndexFingerWe] — nazwa] 붉은 실
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParryIndexFingerWe].name
   kontekst: identyfikator statusu w tekstach: `[RyoshuParryIndexFingerWe]`
   (powtórzenie elementu 322 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
333. [Status [RyoshuParryIndexFingerThey] — nazwa] 붉은 실
   źródło: Bufs-a1c9p3.json :: dataList[id=RyoshuParryIndexFingerThey].name
   kontekst: identyfikator statusu w tekstach: `[RyoshuParryIndexFingerThey]`
   (powtórzenie elementu 322 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs-cultivation
- plik gry: `Bufs-cultivation.json`

334. [Status [LegStrengthHorse] — nazwa] 각력【오】
   źródło: Bufs-cultivation.json :: dataList[id=LegStrengthHorse].name
   kontekst: identyfikator statusu w tekstach: `[LegStrengthHorse]`
   limit: do 40 znaków
   EN: Strider【Wu】
   PL: Siła Nóg [Wu]
335. [Status [LegStrengthHorse] — opis] - 최댓값: 3\n- 턴 종료 시 다음 턴에 신속 2, 방어 레벨 증가를 (수치 x 2)만큼 얻음\n- 스킬 적중시 진동 위력을 수치만큼 추가로 부여 (턴 당 최대 6)
   źródło: Bufs-cultivation.json :: dataList[id=LegStrengthHorse].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn End: gain 2 Haste and (Stack x 2) Defense Level Up next turn\n- On Hit with a Skill, inflict additional Tremor Potency equal to Stack (max 6 per turn)
   PL: - Maks. wartość: 3\n- Na koniec tury zyskuje na następną turę Przyspieszenie 2 i Wzrost Poziomu Obrony (wartość x 2)\n- Przy trafieniu umiejętnością dodatkowo nakłada Drżenie o mocy równej wartości (maks. 6 na turę)
336. [Status [ConcussionWei] — nazwa] 뇌진탕
   źródło: Bufs-cultivation.json :: dataList[id=ConcussionWei].name
   kontekst: identyfikator statusu w tekstach: `[ConcussionWei]`
   limit: do 40 znaków
   EN: Concussion
   PL: Wstrząs Mózgu
337. [Status [ConcussionWei] — opis] - 최댓값: 3\n- 피격 시 피해량을 수치 당 30% 추가로 받음 (최대 90%)\n- 이 효과가 있는 동안 파열 피해와 진동 폭발로 인한 흐트러짐 손상을 1.5배로 받음. (소수점 버림)\n- 최대 수치에 도달했다면 턴 종료시 전부 소모되고 다음 턴 강제 흐트러짐
   źródło: Bufs-cultivation.json :: dataList[id=ConcussionWei].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- When hit, take +30% damage for every Stack (max 90%)\n- Multiply the amount of Stagger Threshold raised by Tremor Burst and Rupture damage dealt against this unit by 1.5 (rounded down)\n- At max Stack, consume all of it at Turn End and enter forced Stagger state next turn
   PL: - Maks. wartość: 3\n- Po przyjęciu ciosu obrażenia +30% za każdy punkt wartości (maks. 90%)\n- Dopóki trwa ten efekt, obrażenia od Rozerwania i obrażenia przełamania od Wybuchu Drżenia x1,5. (z zaokrągleniem w dół)\n- Po osiągnięciu maks. wartości na koniec tury cały efekt zostaje zużyty, a w następnej turze wymuszone przełamanie
338. [Status [SweptAwayWei] — nazwa] 휩쓸림
   źródło: Bufs-cultivation.json :: dataList[id=SweptAwayWei].name
   kontekst: identyfikator statusu w tekstach: `[SweptAwayWei]`
   limit: do 40 znaków
   EN: Galestruck
   PL: Porwanie Wichrem
339. [Status [SweptAwayWei] — opis] - 최댓값: 10\n- 진동 폭발로 인한 흐트러짐 손상을 2배로 받음.\n- 턴 종료 시 1 감소
   źródło: Bufs-cultivation.json :: dataList[id=SweptAwayWei].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Double the amount of Stagger Threshold raised on this unit due to Tremor Burst\n- Reduced by 1 at Turn End
   PL: - Maks. wartość: 10\n- Obrażenia przełamania od Wybuchu Drżenia x2.\n- Na koniec tury wartość -1
340. [Status [ReboundWei] — nazwa] 반동
   źródło: Bufs-cultivation.json :: dataList[id=ReboundWei].name
   kontekst: identyfikator statusu w tekstach: `[ReboundWei]`
   limit: do 40 znaków
   EN: Recoiling
   PL: Odrzut
341. [Status [ReboundWei] — opis] - 최댓값: 5
   źródło: Bufs-cultivation.json :: dataList[id=ReboundWei].desc
   limit: do 120 znaków
   EN: - Max Stack: 5
   PL: - Maks. wartość: 5
342. [Status [ReboundWei] — tekst klimatyczny] 잘못된 대상에게 진동 폭발을 입힘으로 생긴 반동이다.
   źródło: Bufs-cultivation.json :: dataList[id=ReboundWei].flavor
   limit: do 140 znaków
   EN: Triggered Tremor Burst against the wrong target. Every action has an equal and opposite reaction, after all.
   PL: Odrzut powstały po wywołaniu Wybuchu Drżenia u niewłaściwego celu.
343. [Status [SipOfAlcoholJin] — nazwa] 한 모금(眞)
   źródło: Bufs-cultivation.json :: dataList[id=SipOfAlcoholJin].name
   kontekst: identyfikator statusu w tekstach: `[SipOfAlcoholJin]`
   limit: do 40 znaków
   EN: Swig (眞)
   PL: Łyk (Prawdziwy)
344. [Status [SipOfAlcoholJin] — opis] - 최대값: 5\n- 턴 종료 시 다음 턴에 (수치 x 2) 만큼 호흡 위력 획득\n- 턴 종료 시 다음 턴에 (수치 / 2) 만큼 신속 획득 (소수점 버림)\n- 턴 종료 시 수치가 3 이상이면, 전체 체력의 1.5%만큼 회복 (본체, 부위)
   źródło: Bufs-cultivation.json :: dataList[id=SipOfAlcoholJin].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn End: gain (Stack x 2) Poise Potency next turn\n- Turn End: gain (Stack / 2) Haste next turn (rounded down)\n- Turn End: at 3+ Stack, heal 1.5% HP (both Core & Part)
   PL: - Maks. wartość: 5\n- Na koniec tury na następną turę: moc Oddechu (wartość x 2)\n- Na koniec tury na następną turę: Przyspieszenie (wartość / 2) (w dół)\n- Przy wartości 3+ na koniec tury odzyskuje 1,5% całego HP (Korpus, części)
345. [Status [DrunkBlood] — nazwa] 혈주(血注)
   źródło: Bufs-cultivation.json :: dataList[id=DrunkBlood].name
   kontekst: identyfikator statusu w tekstach: `[DrunkBlood]`
   limit: do 40 znaków
   EN: Bloodpour (血注)
   PL: Wlew Krwi
346. [Status [DrunkBlood] — opis] - 최댓값: 5\n- 특수 출혈\n- 공격 스킬의 코인 판정 시, 수치만큼 고정 체력 피해를 받음
   źródło: Bufs-cultivation.json :: dataList[id=DrunkBlood].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Unique Bleed\n- When tossing an attack Coin, take fixed damage by the effect’s Stack.
   PL: - Maks. wartość: 5\n- Specjalne Krwawienie\n- Przy rzucie monetą umiejętności ataku otrzymuje stałe obrażenia HP równe wartości
347. [Status [DrunkAwakening] — nazwa] 정신 각성
   źródło: Bufs-cultivation.json :: dataList[id=DrunkAwakening].name
   kontekst: identyfikator statusu w tekstach: `[DrunkAwakening]`
   limit: do 40 znaków
   EN: Mental Awakening
   PL: Przebudzenie Umysłu
348. [Status [DrunkAwakening] — opis] - 최댓값: 1\n- 이 효과를 지니는 동안 최종 위력 4 증가, 받는 피해량 30% 증가\n- 출혈 위력 부여 코인 적중 시 추가로 출혈을 2 부여함 (턴 당 최대 10)\n- 자신에게 호흡이 있으면 크리티컬 피해량 +50%
   źródło: Bufs-cultivation.json :: dataList[id=DrunkAwakening].desc
   limit: do 300 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- As long as this unit has this effect, gain 4 Final Power and take +30% damage\n- On Hit with a Coin that inflicts Bleed Potency: inflict +2 more Bleed On Hit (max 10 per turn)\n- If this unit has Poise, deal +50% damage
   PL: - Maks. wartość: 1\n- Dopóki trwa ten efekt: moc końcowa +4, otrzymywane obrażenia +30%\n- Przy trafieniu monetą nakładającą Krwawienie dodatkowo nakłada Krwawienie 2 (maks. 10 na turę)\n- Jeśli ma Oddech, obrażenia krytyczne +50%
349. [Status [RunawayHorseWei_LowMorale] — nazwa] 고삐 풀린 말
   źródło: Bufs-cultivation.json :: dataList[id=RunawayHorseWei_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[RunawayHorseWei_LowMorale]`
   limit: do 40 znaków
   EN: Unbridled Steed
   PL: Rozpętany Koń
350. [Status [RunawayHorseWei_LowMorale] — opis] - 사기 저하\n- 턴 시작 시, 공격 레벨 증가 2, 취약 1을 얻음
   źródło: Bufs-cultivation.json :: dataList[id=RunawayHorseWei_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 2 Offense Level Up and 1 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Poziomu Ataku 2, Podatność 1
351. [Status [RunawayHorseWei_Panic] — nazwa] 고삐 풀린 말
   źródło: Bufs-cultivation.json :: dataList[id=RunawayHorseWei_Panic].name
   kontekst: identyfikator statusu w tekstach: `[RunawayHorseWei_Panic]`
   (powtórzenie elementu 349 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
352. [Status [RunawayHorseWei_Panic] — opis] - 패닉\n- 턴 시작 시, 최대 속도 1 증가, 공격 레벨 증가 2, 취약 2를 얻음
   źródło: Bufs-cultivation.json :: dataList[id=RunawayHorseWei_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 1 Max Speed, 2 Offense Level Up, and 2 Fragile
   PL: - Panika\n- Na początku tury maks. szybkość +1, zyskuje Wzrost Poziomu Ataku 2, Podatność 2
353. [Status [DrunkDrifter_LowMorale] — nazwa] 취수야객
   źródło: Bufs-cultivation.json :: dataList[id=DrunkDrifter_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[DrunkDrifter_LowMorale]`
   limit: do 50 znaków
   EN: Night Drifter of the Drunken Palm
   PL: Nocny Wędrowiec Pijanej Dłoni
354. [Status [DrunkDrifter_LowMorale] — opis] - 사기 저하\n- 가시춘에 의한 받는 피해량 +10%, 반격으로 주는 피해량 +30%
   źródło: Bufs-cultivation.json :: dataList[id=DrunkDrifter_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Take +10% damage from Jia Xichun; deal +30% damage with Counterattacks
   PL: - Niskie morale\n- Obrażenia otrzymywane od Jia Xichun +10%, obrażenia zadawane Kontrą +30%
355. [Status [DrunkDrifter_Panic] — nazwa] 취수야객
   źródło: Bufs-cultivation.json :: dataList[id=DrunkDrifter_Panic].name
   kontekst: identyfikator statusu w tekstach: `[DrunkDrifter_Panic]`
   (powtórzenie elementu 353 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
356. [Status [DrunkDrifter_Panic] — opis] - 패닉\n- 최종 위력 1 증가, 가시춘에 의한 받는 피해량 +20%, 반격으로 주는 피해량 +50%
   źródło: Bufs-cultivation.json :: dataList[id=DrunkDrifter_Panic].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Final Power +1; take +20% damage from Jia Xichun; deal +50% damage with Counterattacks
   PL: - Panika\n- Moc końcowa +1, obrażenia otrzymywane od Jia Xichun +20%, obrażenia zadawane Kontrą +50%
357. [Status [DarkBeastSnake_LowMorale] — nazwa] 암완
   źródło: Bufs-cultivation.json :: dataList[id=DarkBeastSnake_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[DarkBeastSnake_LowMorale]`
   limit: do 40 znaków
   EN: Shadow Arm
   PL: Ramię Mroku
358. [Status [DarkBeastSnake_LowMorale] — opis] - 사기 저하\n- 합 위력 -1, 받는 피해량 -10%
   źródło: Bufs-cultivation.json :: dataList[id=DarkBeastSnake_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Clash Power -1; take -10% damage
   PL: - Niskie morale\n- Siła starcia -1, otrzymywane obrażenia -10%
359. [Status [DarkBeastSnake_Panic] — nazwa] 암완
   źródło: Bufs-cultivation.json :: dataList[id=DarkBeastSnake_Panic].name
   kontekst: identyfikator statusu w tekstach: `[DarkBeastSnake_Panic]`
   (powtórzenie elementu 357 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
360. [Status [DarkBeastSnake_Panic] — opis] - 패닉\n- 합 위력 -2, 받는 피해량 -20%
   źródło: Bufs-cultivation.json :: dataList[id=DarkBeastSnake_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Clash Power -2; take -20% damage
   PL: - Panika\n- Siła starcia -2, otrzymywane obrażenia -20%
361. [Status [NightDrifterGuilty] — nazwa] 미약한 죄책감
   źródło: Bufs-cultivation.json :: dataList[id=NightDrifterGuilty].name
   kontekst: identyfikator statusu w tekstach: `[NightDrifterGuilty]`
   limit: do 40 znaków
   EN: Faint Guilt
   PL: Nikłe Poczucie Winy
362. [Status [NightDrifterGuilty] — opis] - 공격 레벨 15 감소\n- 방어 레벨 15 감소
   źródło: Bufs-cultivation.json :: dataList[id=NightDrifterGuilty].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -15\n- Defense Level -15
   PL: - Poziom ataku -15\n- Poziom obrony -15
363. [Status [StudyStatSinclair] — nazwa] 알에서 나오기 위한 몸부림
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair].name
   kontekst: identyfikator statusu w tekstach: `[StudyStatSinclair]`
   limit: do 40 znaków
   EN: Thrashing to Hatch
   PL: Szamotanina u Wylotu Jaja
364. [Status [StudyStatSinclair] — opis] - 수업으로 얻는 인/지/용의 합에 비례하여 효과 강화
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair].desc
   limit: do 120 znaków
   EN: - Enhance effects based on the sum of Zhi, Yong, and Ren gained from classes
   PL: Efekt rośnie proporcjonalnie do sumy Dobroci, Mądrości i Odwagi zdobytych na lekcjach
365. [Status [StudyStatSinclair_A] — nazwa] 알에서 나오기 위한 몸부림 Ⅰ
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_A].name
   kontekst: identyfikator statusu w tekstach: `[StudyStatSinclair_A]`
   limit: do 40 znaków
   EN: Thrashing to Hatch Ⅰ
   PL: Szamotanina u Wylotu Jaja Ⅰ
366. [Status [StudyStatSinclair_A] — opis] - 매 턴 정신력 3 회복\n- 속도 최소값, 최대값 1 증가\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_A].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 3 SP every turn\n- Gain 1 Min & Max Speed\n- Gain 2 Offense Levels\n- Gain 2 Defense Levels
   PL: - Co turę odzyskuje 3 pkt Poczytalności\n- Min. i maks. szybkość +1\n- Poziom ataku +2\n- Poziom obrony +2
367. [Status [StudyStatSinclair_B] — nazwa] 알에서 나오기 위한 몸부림 ⅠⅠ
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_B].name
   kontekst: identyfikator statusu w tekstach: `[StudyStatSinclair_B]`
   limit: do 40 znaków
   EN: Thrashing to Hatch ⅠⅠ
   PL: Szamotanina u Wylotu Jaja ⅠⅠ
368. [Status [StudyStatSinclair_B] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가,\n- 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 공격 레벨 2 증가\n- 방어 레벨 2 증가
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_B].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 5 SP every turn\n- Gain 1 Min & Max Speed\n- Gain 1 Attack Power Up and 1 Protection every turn\n- Gain 2 Offense Levels\n- Gain 2 Defense Levels
   PL: - Co turę odzyskuje 5 pkt Poczytalności\n- Min. i maks. szybkość +1,\n- Co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Poziom ataku +2\n- Poziom obrony +2
369. [Status [StudyStatSinclair_C] — nazwa] 알에서 나오기 위한 몸부림 ⅠⅠⅠ
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_C].name
   kontekst: identyfikator statusu w tekstach: `[StudyStatSinclair_C]`
   limit: do 40 znaków
   EN: Thrashing to Hatch ⅠⅠⅠ
   PL: Szamotanina u Wylotu Jaja ⅠⅠⅠ
370. [Status [StudyStatSinclair_C] — opis] - 매 턴 정신력 5 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 3 증가\n- 방어 레벨 3 증가
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_C].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 5 SP every turn\n- Gain 1 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Gain 3 Offense Levels\n- Gain 3 Defense Levels
   PL: - Co turę odzyskuje 5 pkt Poczytalności\n- Min. i maks. szybkość +1, co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Poziom ataku +3\n- Poziom obrony +3
371. [Status [StudyStatSinclair_D] — nazwa] 알에서 나오기 위한 몸부림 ⅠⅤ
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_D].name
   kontekst: identyfikator statusu w tekstach: `[StudyStatSinclair_D]`
   limit: do 40 znaków
   EN: Thrashing to Hatch ⅠⅤ
   PL: Szamotanina u Wylotu Jaja ⅠⅤ
372. [Status [StudyStatSinclair_D] — opis] - 매 턴 정신력 10 회복\n- 속도 최소값, 최대값 1 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 공격 레벨 4 증가\n- 방어 레벨 4 증가
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_D].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 10 SP every turn\n- Gain 1 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Gain 4 Offense Levels\n- Gain 4 Defense Levels
   PL: - Co turę odzyskuje 10 pkt Poczytalności\n- Min. i maks. szybkość +1, co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Poziom ataku +4\n- Poziom obrony +4
373. [Status [StudyStatSinclair_E] — nazwa] 알에서 나오기 위한 몸부림 Ⅴ
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_E].name
   kontekst: identyfikator statusu w tekstach: `[StudyStatSinclair_E]`
   limit: do 40 znaków
   EN: Thrashing to Hatch Ⅴ
   PL: Szamotanina u Wylotu Jaja Ⅴ
374. [Status [StudyStatSinclair_E] — opis] - 매 턴 정신력 15 회복\n- 속도 최소값, 최대값 2 증가, 매 턴 공격 위력 증가 1, 보호 1 얻음\n- 기본 스킬 합 위력 1 증가\n- 기본 스킬 코인 위력 1 증가\n- 공격 레벨 5 증가\n- 방어 레벨 5 증가
   źródło: Bufs-cultivation.json :: dataList[id=StudyStatSinclair_E].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 15 SP every turn\n- Gain 2 Min & Max Speed; gain 1 Attack Power Up and 1 Protection every turn\n- Base Skills gain 1 Clash Power\n- Base Skills gain 1 Coin Power\n- Gain 5 Offense Levels\n- Gain 5 Defense Levels
   PL: - Co turę odzyskuje 15 pkt Poczytalności\n- Min. i maks. szybkość +2, co turę zyskuje Wzrost Mocy Ataku 1, Ochronę 1\n- Siła starcia podstawowych umiejętności +1\n- Moc monety podstawowych umiejętności +1\n- Poziom ataku +5\n- Poziom obrony +5
375. [Status [StudySignSinclair] — nazwa] 어느 표지
   źródło: Bufs-cultivation.json :: dataList[id=StudySignSinclair].name
   kontekst: identyfikator statusu w tekstach: `[StudySignSinclair]`
   limit: do 40 znaków
   EN: A Sign
   PL: Pewien Znak
376. [Status [StudySignSinclair] — opis] - 다음 턴 정신력 30 회복\n- 턴 종료 시, 사라짐
   źródło: Bufs-cultivation.json :: dataList[id=StudySignSinclair].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 30 SP next turn\n- Turn End: Expires
   PL: - W następnej turze odzyskuje 30 pkt Poczytalności\n- Znika na koniec tury
377. [Status [StudySignSinclair] — tekst klimatyczny] 태어나려는 자는 한 세계를 파괴해야만 한다.
   źródło: Bufs-cultivation.json :: dataList[id=StudySignSinclair].flavor
   limit: do 120 znaków
   EN: One who seeks to be born must first destroy a world.
   PL: Kto chce się narodzić, musi zburzyć świat.
378. [Status [CrazyWei] — nazwa] 광폭화
   źródło: Bufs-cultivation.json :: dataList[id=CrazyWei].name
   kontekst: identyfikator statusu w tekstach: `[CrazyWei]`
   limit: do 40 znaków
   EN: Berserking
   PL: Rozjuszenie
379. [Status [CrazyWei] — opis] - 공격 레벨 15 감소\n- 방어 레벨 15 감소\n\n- 턴 종료 시 각력【오】 버프로 방어 레벨을 얻지 않고, 공격 레벨 증가를 각력【오】 수치 만큼 얻음
   źródło: Bufs-cultivation.json :: dataList[id=CrazyWei].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Lose 15 Offense Level\n- Lose 15 Defense Level\n\n- Turn End: does not gain Defense Level from Strider【Wu】; instead, gain Offense Level Up equal to Strider【Wu】 Stack
   PL: - Poziom ataku -15\n- Poziom obrony -15\n\n- Na koniec tury zamiast poziomu obrony ze wzmocnienia Siła Nóg [Wu] zyskuje Wzrost Poziomu Ataku równy jego wartości
380. [Status [CrazyWei] — tekst klimatyczny] “…아가씨를 해하려는 모든 것들을… 짓밟아 죽이리…”
   źródło: Bufs-cultivation.json :: dataList[id=CrazyWei].flavor
   limit: do 120 znaków
   EN: "I'll trample anyone who dares to hurt my lady... I'll trample them to death... "
   PL: “…Wszystko, co chce skrzywdzić panienkę… zdepczę i zabiję…”
381. [Status [SnakePoisonJinWeak] — nazwa] 뱀 독
   źródło: Bufs-cultivation.json :: dataList[id=SnakePoisonJinWeak].name
   kontekst: identyfikator statusu w tekstach: `[SnakePoisonJinWeak]`
   limit: do 40 znaków
   EN: Snake Venom
   PL: Jad Węża
382. [Status [SnakePoisonJinWeak] — opis] - 공격 레벨 1 감소\n- 방어 레벨 1 감소
   źródło: Bufs-cultivation.json :: dataList[id=SnakePoisonJinWeak].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -1\n- Defense Level -1
   PL: - Poziom ataku -1\n- Poziom obrony -1
383. [Status [SnakePoisonJin] — nazwa] 퍼지는 뱀 독
   źródło: Bufs-cultivation.json :: dataList[id=SnakePoisonJin].name
   kontekst: identyfikator statusu w tekstach: `[SnakePoisonJin]`
   limit: do 40 znaków
   EN: Spreading Snake Venom
   PL: Rozpełzający się Jad Węża
384. [Status [SnakePoisonJin] — opis] - 공격 레벨 7 감소\n- 방어 레벨 7 감소\n합 진행 시 최대 체력의 1%만큼 피해를 받음
   źródło: Bufs-cultivation.json :: dataList[id=SnakePoisonJin].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -7\n- Defense Level -7\nTake 1% HP damage with every Clash
   PL: - Poziom ataku -7\n- Poziom obrony -7\nW starciu otrzymuje obrażenia równe 1% maks. HP

## Statusy i efekty bojowe — Bufs-exme
- plik gry: `Bufs-exme.json`

385. [Status [ScratchesHurt] — nazwa] 찢긴 상처
   źródło: Bufs-exme.json :: dataList[id=ScratchesHurt].name
   kontekst: identyfikator statusu w tekstach: `[ScratchesHurt]`
   limit: do 40 znaków
   EN: Avulsion Wound
   PL: Rana Szarpana
386. [Status [ScratchesHurt] — opis] - 최댓값: 3\n- 턴 시작 시 수치 1당, 출혈 2 얻음\n• 수치가 최댓값이면, 출혈 횟수 1 추가 증가\n- 턴 종료 시 다음 턴에 수치 만큼 속박 1 얻음\n• 수치가 최댓값이면, 다음 턴에 공격 위력 감소 1 추가 얻음\n- 이번 턴 동안 크리티컬 피해를 받지 않았다면, 턴 종료 시 1 감소
   źródło: Bufs-exme.json :: dataList[id=ScratchesHurt].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Turn Start: Gain 2 Bleed for every Stack\n• At max Stack, gain +1 Bleed Count\n- Turn End: Gain Bind equal to Stack next turn\n• At Max Stack, gain 1 Attack Power Down as well next turn\n- Turn End: If this unit did not take any Critical Hit this turn, lose 1 Stack
   PL: - Maks. wartość: 3\n- Na początku tury za każdy punkt wartości zyskuje Krwawienie 2\n· przy maks. wartości dodatkowo licznik Krwawienia +1\n- Na koniec tury zyskuje na następną turę Spętanie 1 za każdy punkt wartości\n· przy maks. wartości też zyskuje Spadek Mocy Ataku 1\n- Bez obrażeń krytycznych w tej turze: na koniec wartość -1
387. [Status [TiedRope] — nazwa] 포박
   źródło: Bufs-exme.json :: dataList[id=TiedRope].name
   kontekst: identyfikator statusu w tekstach: `[TiedRope]`
   limit: do 40 znaków
   EN: Trussed
   PL: Więzy
388. [Status [TiedRope] — opis] - 기본값: 3\n- 속도가 1로 고정됨\n- 기본 스킬의 코인 위력이 0으로 고정됨\n- 턴 종료 시 1 감소\n- 자신에게 효과를 부여한 대상의 ‘압송 채비’ 버프가 소멸하면, 해당 효과 함께 소멸
   źródło: Bufs-exme.json :: dataList[id=TiedRope].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 3\n- Fix this unit's Speed to 1\n- Fix this unit's Base Skills' Coin Power to 0\n- Turn End: Lose 1 Stack\n- If the "Prisoner Transport Arrangements" buff on the inflicter expires, this effect expires as well
   PL: - Wartość bazowa: 3\n- Szybkość zostaje ustalona na 1\n- Moc monety podstawowych umiejętności zostaje ustalona na 0\n- Na koniec tury wartość -1\n- Gdy zniknie wzmocnienie ‘Przygotowania do Eskorty Więźnia’ nakładającego, ten efekt też znika
389. [Status [TiedRope] — tekst klimatyczny] 아랫것이 아랫것을 잡아 위로 올린다.
   źródło: Bufs-exme.json :: dataList[id=TiedRope].flavor
   limit: do 120 znaków
   EN: Look how the baseborn hunt the other baseborn to serve them up to the powers that be.
   PL: Podlejszy chwyta podlejszego i wynosi go na górę.
390. [Status [TiedWithRope] — nazwa] 압송 채비
   źródło: Bufs-exme.json :: dataList[id=TiedWithRope].name
   kontekst: identyfikator statusu w tekstach: `[TiedWithRope]`
   limit: do 50 znaków
   EN: Prisoner Transport Arrangements
   PL: Przygotowania do Eskorty Więźnia
391. [Status [TiedWithRope] — opis] - 기본값: 1\n- {0} 포박중\n- 속도가 1로 고정됨\n- 자신이 대상에게 부여한 포박 효과가 소멸하거나, 자신(추노꾼)이 사망 혹은 흐트러짐 상태가 되면, 버프 소멸\n- 자신이 포박을 부여한 대상이 이번 턴에 사망한 경우, ‘압송 채비’ 버프 소멸
   źródło: Bufs-exme.json :: dataList[id=TiedWithRope].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - Base Stack: 1\n- Currently Trussing {0}\n- Fix this unit's Speed to 1\n- If the Trussed effect this unit inflicted on target expires, or if this unit is defeated or Staggered, lose this effect\n- If the target this unit inflicted "Trussed" on is defeated this turn, lose the "Prisoner Transport Arrangements" effect
   PL: - Wartość bazowa: 1\n- W Więzach trzyma: {0}\n- Szybkość zostaje ustalona na 1\n- Gdy Więzy nałożone na cel znikną albo ta postać (Łowca zbiegów) zginie lub wpadnie w przełamanie, wzmocnienie znika\n- Jeśli cel z nałożonymi Więzami zginie w tej turze, wzmocnienie ‘Przygotowania do Eskorty Więźnia’ znika
392. [Status [RegretSCorp] — nazwa] 지끈거리는 기억
   źródło: Bufs-exme.json :: dataList[id=RegretSCorp].name
   kontekst: identyfikator statusu w tekstach: `[RegretSCorp]`
   limit: do 40 znaków
   EN: Headsplitting Memory
   PL: Rozsadzające Głowę Wspomnienie
393. [Status [RegretSCorp] — opis] - 최댓값: 1\n- 턴 종료 시 다음 턴에 속박 1 얻음\n- 턴 종료 시 다음 턴에 (현재 턴 수 / 4)만큼 합 위력 증가 얻음 (소수점 버림, 최대 3)\n- 턴 종료 시 소멸
   źródło: Bufs-exme.json :: dataList[id=RegretSCorp].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Turn End: Gain 1 Bind next turn\n- Turn End: Gain (current turn count / 4) Clash Power Up (rounded down, max 3)\n- Expires at Turn End
   PL: - Maks. wartość: 1\n- Na koniec tury na następną turę: Spętanie 1\n- Na koniec tury na następną turę: Wzrost Siły Starcia (tura / 4) (w dół, maks. 3)\n- Znika na koniec tury
394. [Status [TakePicture] — nazwa] 정보 취득
   źródło: Bufs-exme.json :: dataList[id=TakePicture].name
   kontekst: identyfikator statusu w tekstach: `[TakePicture]`
   limit: do 40 znaków
   EN: Intelligence Gathering
   PL: Zbieranie Informacji
395. [Status [TakePicture] — opis] - 촬영된 스킬 등급과 동일한 등급의 스킬 사용 시 합 위력 -5\n(※수비 스킬, E.G.O 스킬은 별개로 구분)\n({0})\n- 턴 종료 시 소멸
   źródło: Bufs-exme.json :: dataList[id=TakePicture].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - When using a Skill of identical rank to the Skill photographed, Clash Power -5\n(※ Defense Skills and E.G.O Skills are counted separately)\n({0})\n- Expires at Turn End
   PL: Przy użyciu umiejętności tej samej rangi co sfotografowana siła starcia -5\n(※umiejętności obronne i E.G.O liczone osobno)\n({0})\n- Znika na koniec tury
396. [Status [LensmanNail] — nazwa] 고정 못
   źródło: Bufs-exme.json :: dataList[id=LensmanNail].name
   kontekst: identyfikator statusu w tekstach: `[LensmanNail]`
   limit: do 40 znaków
   EN: Pinning Nail
   PL: Gwóźdź Utrwalający
397. [Status [LensmanNail] — opis] - 최댓값 : 10\n- 턴 시작 시 속박 수치 2당, 공격 레벨 감소 1 얻음 (최대 3)\n- 턴 시작 시 수치 만큼 출혈 얻음\n- 진동 폭발 시 수치 만큼 출혈 횟수 증가 (턴당 1회)\n- 턴 종료 시 수치 만큼 다음 턴에 속박을 얻고 (최대 6), 수치 1 감소
   źródło: Bufs-exme.json :: dataList[id=LensmanNail].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Turn Start: Gain 1 Offense Level Down for every 2 Bind (max 3)\n- Turn Start: Gain Bleed equal to Stack\n- On Tremor Burst, gain Bleed Count equal to Stack (once per turn)\n- Turn End: Gain Bind equal to Stack next turn (max 6), then lose 1 Stack
   PL: - Maks. wartość: 10\n- Na początku tury za każde 2 punkty Spętania zyskuje Spadek Poziomu Ataku 1 (maks. 3)\n- Na początku tury zyskuje Krwawienie równe wartości\n- Przy Wybuchu Drżenia licznik Krwawienia +wartość (1 raz na turę)\n- Na koniec tury zyskuje na następną turę Spętanie równe wartości (maks. 6), po czym wartość -1
398. [Status [PhotoTransition] — nazwa] 기억 전환
   źródło: Bufs-exme.json :: dataList[id=PhotoTransition].name
   kontekst: identyfikator statusu w tekstach: `[PhotoTransition]`
   limit: do 40 znaków
   EN: Memory Transition
   PL: Przełączenie Wspomnień
399. [Status [PhotoTransition] — opis] - 기본값 : 3\n- 턴 종료 시 수치 1 감소. 턴 시작 시 수치가 0이면, 특정 유닛과 버프가 변경됨\n(흐트러짐 상태면, 흐트러짐 해제)\n\n- 위 효과 발동 후 기억 전환 수치는 기본값으로 돌아감
   źródło: Bufs-exme.json :: dataList[id=PhotoTransition].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 3\n- Turn End: Lose 1 Stack. If this unit has 0 Stacks of this effect at Turn Start, certain units and effects transform\n(when Staggered, recover from Stagger)\n\n- Once the above effect activates, reset Memory Transition Stack to Base Stack
   PL: - Wartość bazowa: 3\n- Na koniec tury wartość -1. Jeśli na początku tury wartość wynosi 0, określone jednostki i wzmocnienia ulegają zmianie\n(w stanie przełamania: wychodzi z przełamania)\n\n- Po aktywacji powyższego efektu wartość Przełączenia Wspomnień wraca do bazowej
400. [Status [AengduNewArm] — nazwa] 도깨비팔
   źródło: Bufs-exme.json :: dataList[id=AengduNewArm].name
   kontekst: identyfikator statusu w tekstach: `[AengduNewArm]`
   limit: do 40 znaków
   EN: Dokkaebi Arms
   PL: Ramiona Dokkaebi
401. [Status [AengduNewArm] — opis] - 기본 공격 레벨 4 증가\n- 기본 방어 레벨 4 증가\n- 받는 피해 20% 감소\n- 스킬 사용 시 다음 턴에 신속 1 얻음 (턴당 2회)\n- 전투 종료 시 호흡 횟수 2 증가
   źródło: Bufs-exme.json :: dataList[id=AengduNewArm].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +4\n- Base Defense Level +4\n- Take -20% damage\n- On Skill Use, gain 1 Haste next turn (2 times per turn)\n- Combat End: Gain +2 Poise Count
   PL: - Bazowy poziom ataku +4\n- Bazowy poziom obrony +4\n- Otrzymywane obrażenia -20%\n- Przy użyciu umiejętności: na następną turę Przyspieszenie 1 (2 razy na turę)\n- Na koniec walki licznik Oddechu +2
402. [Status [AengduNewArm] — tekst klimatyczny] “…도깨비팔? 옛이야기에서 종종 나오는 그 도깨비를 말하는 것인가. 으음…”\n“믿기진 않지만, 림버스 컴퍼니에 몸담고 봐온 것들을 생각하면, 민담 속의 도깨비가 있다 해도 이상하지 않을 터.”\n“그러고 보니 도깨비 부대… 라는 것은 들어본 적 있는 것 같소.”
   źródło: Bufs-exme.json :: dataList[id=AengduNewArm].flavor
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "... Dokkaebi Arms? Do you, perchance, speak of Dokkaebis that often appear in tales of old? Hmm..."\n"I can scarcely believe it, yet after all I have witnessed while relying on the hospitality of Limbus Company, the existence of Dokkaebis from folklore may well be within reason."\n"Come to think of it... I do recall hearing of a name called 'Dokkaebi Unit'..."
   PL: “…Ramiona dokkaebi? Czyżby mowa o tych dokkaebi, które tak często pojawiają się w dawnych opowieściach? Hmm…”\n“Trudno w to uwierzyć, lecz gdy pomyślę o tym, co widziałam, odkąd związałam się z Limbus Company, nie byłoby dziwne, gdyby dokkaebi z ludowych podań istniały naprawdę.”\n“A skoro o tym mowa… zdaje mi się, żem słyszała o czymś takim jak oddział dokkaebi.”
403. [Status [WindBlade] — nazwa] 묵 공방 - 예[銳] 2식 발도 / 추력:도깨비불
   źródło: Bufs-exme.json :: dataList[id=WindBlade].name
   kontekst: identyfikator statusu w tekstach: `[WindBlade]`
   limit: do 100 znaków
   EN: Mook Workshop - Ye [銳] Type II Bladedraw / Thrust Force: Dokkaebi Fire
   PL: Warsztat Mook - Ye wz. 2: Dobycie Ostrza / Ciąg: Ogień Dokkaebi
404. [Status [WindBlade] — opis] - 최댓값: 20\n- 수치만큼 참격 피해량 +1% (최대 10%)\n- 수치 2당, 수비 스킬의 합 위력 -1 (최대 5)\n- 턴 종료 시 다음 턴에 수치 5당, 신속 1 얻음 (최대 3)
   źródło: Bufs-exme.json :: dataList[id=WindBlade].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Deal +1% Slash damage for every Stack (max 10%)\n- Defense Skills lose 1 Clash Power for every 2 Stacks (max 5)\n- Turn End: Gain 1 Haste next turn for every 5 Stacks (max 3)
   PL: - Maks. wartość: 20\n- Obrażenia od Cięcia +1% za punkt (maks. 10%)\n- Za każde 2 punkty siła starcia umiejętności obronnych -1 (maks. 5)\n- Na koniec tury za każde 5 punktów zyskuje na następną turę Przyspieszenie 1 (maks. 3)
405. [Status [WindBlade] — tekst klimatyczny] “뭐야? 혹시 그 모델 맘에 들어? 울 막둥이 보는 눈이 좋은데? 사장님~ 요 모델 시착해 봐도 괜찮을까요? 에이~ 그럼요! 망가뜨리면 살 테니까 걱정 마세요! 히히. 내가 말했지? 단골이라 이런 건 다 된다니까~ 검이랑 검집이랑 세트니까 같이 들어봐. 어때, 보기보다 좀 가볍지?”\n“호오…”\n“묵 공방에서 특허를 가지고 있는 입자? 가루? 그런 게 요 검집 안에 들어있어. 그래서 납도한 뒤에 발도할 때마다 날이 엄청 예리해지고, 순간적으로 검이 엄청 가벼워지거든? 그중에서도 예리함에 중점을 두고 만들어진 게 막둥이가 지금 들고 있는 모델이야. 아무튼 검을 검집에서 뽑을 때마다 삥~ 하고 버프가 걸린다는 느낌인 거지.”\n“묵 공방의 클래식 모델 중 하나인 예[銳] 시리즈 중 하나일 텐데… 마감 처리를 보면… 뭐야!? 이거 지금은 단종된 예[銳] 2식이잖아!? 이거 구하기 진짜 힘든 건데 여기 하나 남아있었네!?”\n“그리 귀한 것이오? 그렇다면 차라리 소저가 다루는 것이...”\n“으으으… 아냐! 척 봐도 막둥이 껀데 뭘! 의수에서 나오는 부스터 기능이랑 궁합도 괜찮을 거구. 익숙해지려면 시간이 좀 걸리긴 하겠지만, 제대로 다룰 수 있게 되면 어디 가서 꿇리진 않을걸? 아무튼 임시 떼고 정식으로 막둥이가 된 기념으로 이 선배가 사주는 거야!”\n“그렇다면… 감사히 받겠네. ”\n“아. 클래식 모델인 만큼 튼튼하긴 엄청 튼튼한데, 그래도 섬세한 부분이 있으니 부서지지 않게 조심… 아니, 부서지는 건 괜찮아. 그냥...”\n“죽지만 마.”\n“…그 말씀, 마음 깊이 새기겠소.”
   źródło: Bufs-exme.json :: dataList[id=WindBlade].flavor
   limit: do 2200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "Hm? You like that model? Ooh, new girl's got an eye for quality! Excuse me~! Can we try this model? Oh, c'mon, relax! I know the deal—'You break it, you buy it.' Thanks! Hehe... See? Told ya I'm a regular here~ Okay, so the sword and the scabbard come as a set, so grab 'em both and feel the weight. How's that? Not as heavy as they look, huh?"\n"Oho..."\n"So there's this particle? Powder? Thingy in that scabbard under patent by Mook Workshop! Every time you sheathe and unsheathe the sword, for a brief moment, its blade comes out way sharper and lighter! And that model you're holding happens to focus on the <i>sharpness</i>! So it's like, *Ding!* and voila, you get a nice buff on your weapon!"\n"I think it's one of the Ye [銳] series models—that's Mook Workshop's classic lineup, by the way. Check out the finish here, it's... What the heck?! Hey, this is the Ye [銳] 'Type II' model that went out of production! You know what, this stuff really isn't easy to come by—we're lucky we found one here!"\n"If it's such a rarity, Lady Ezra, perhaps you ought to wield it instead..."\n"Hnngh... No, it's fine... Well, I can see it's literally made for you! And it'll work real nice with those boosters on your new prosthetic arms. It'll need some getting used to, but you'll be one heck of a fighter once you get the hang of it! Anyway, consider it a gift from yours truly—you're officially one of us now. Officially our new girl! No more temp ID."\n"Then... I shall accept with gratitude."\n"By the way... Remember that 'classic lineup' part? It's super durable, but there <i>are</i> delicate parts that you should watch out not to break—okay, you know what, let 'em break if it really comes to that. Just..."\n"Just don't die on us."\n"... I shall take your words to heart."
   PL: “Co jest? Czyżby ten model wpadł ci w oko? No, no, nasza najmłodsza ma nosa! Szefie~ można przymierzyć ten model? Oj, no jasne! Jak zepsujemy, to kupimy, bez obaw! Hi, hi. Mówiłam? Stała klientka, więc takie rzeczy przechodzą~ Miecz i pochwa to komplet, więc weź oba do ręki. I jak, lżejsze, niż się wydaje, co?”\n“Ho…”\n“W tej pochwie siedzą jakieś cząstki? Proszek? Coś, na co Warsztat Mook ma patent. Dlatego za każdym razem, gdy chowasz ostrze i dobywasz je znowu, robi się niesamowicie ostre, a miecz na moment staje się piekielnie lekki, kumasz? A model, który trzymasz, zrobiono właśnie z naciskiem na ostrość. No, w każdym razie za każdym dobyciem robi ci się takie dzyń~ i masz wzmocnienie.”\n“To pewnie któryś z serii Ye [Ostrze], jednego z klasyków Warsztatu Mook… a sądząc po wykończeniu… co?! Przecież to Ye wz. 2, którego już nie produkują?! Strasznie trudno go zdobyć, a tu się jeszcze jeden uchował?!”\n“Aż tak cenny? W takim razie może lepiej, gdyby władała nim panna…”\n“Uuugh… nie! Przecież na pierwszy rzut oka widać, że jest twój! I powinien dobrze zgrać się z dopalaczami w twoich protezach. Trochę potrwa, zanim się przyzwyczaisz, ale jak go porządnie opanujesz, nigdzie nie będziesz musiała spuszczać głowy. W każdym razie to prezent od starszej koleżanki z okazji tego, że przestałaś być na próbę i oficjalnie jesteś naszą najmłodszą!”\n“W takim razie… przyjmuję z wdzięcznością.”\n“Aha. To klasyczny model, więc jest naprawdę wytrzymały, ale ma też delikatne części, więc uważaj, żeby ich nie połamać… nie, jak się połamią, to trudno. Po prostu…”\n“Tylko nie umieraj.”\n“…Te słowa głęboko wyryję w sercu.”
406. [Status [Collage_LowMorale] — nazwa] 뒤섞인 기억
   źródło: Bufs-exme.json :: dataList[id=Collage_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Collage_LowMorale]`
   limit: do 40 znaków
   EN: Jumbled Memories
   PL: Pomieszane Wspomnienia
407. [Status [Collage_LowMorale] — opis] - 턴 시작 시 공격 레벨 증가 1~3, 방어 레벨 감소 1~3 얻음
   źródło: Bufs-exme.json :: dataList[id=Collage_LowMorale].desc
   limit: do 120 znaków
   EN: - Turn Start: Gain 1~3 Offense Level Up and 1~3 Defense Level Down
   PL: - Na początku tury zyskuje Wzrost Poziomu Ataku 1~3, Spadek Poziomu Obrony 1~3
408. [Status [Collage_Panic] — nazwa] 뒤섞인 기억
   źródło: Bufs-exme.json :: dataList[id=Collage_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Collage_Panic]`
   (powtórzenie elementu 406 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
409. [Status [Collage_Panic] — opis] - 턴 시작 시 공격 레벨 증가 1~5, 방어 레벨 감소 1~5 얻음
   źródło: Bufs-exme.json :: dataList[id=Collage_Panic].desc
   limit: do 120 znaków
   EN: - Turn Start: Gain 1~5 Offense Level Up and 1~5 Defense Level Down
   PL: - Na początku tury zyskuje Wzrost Poziomu Ataku 1~5, Spadek Poziomu Obrony 1~5
410. [Status [Lensman_LowMorale] — nazwa] 정보 집착
   źródło: Bufs-exme.json :: dataList[id=Lensman_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Lensman_LowMorale]`
   limit: do 40 znaków
   EN: Intelligence Obsession
   PL: Obsesja Informacji
411. [Status [Lensman_LowMorale] — opis] - 정보 취득을 보유한 대상과 합 진행 시 기본 위력 +1, 가하는 피해량 +10%\n- 턴 시작 시 취약 1 얻음
   źródło: Bufs-exme.json :: dataList[id=Lensman_LowMorale].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash against targets that have Intelligence Gathering, Base Power +1 and deal +10% damage\n- Turn Start: Gain 1 Fragile
   PL: - W starciu z celem mającym Zbieranie Informacji moc bazowa +1, zadawane obrażenia +10%\n- Na początku tury zyskuje Podatność 1
412. [Status [Lensman_Panic] — nazwa] 정보 집착
   źródło: Bufs-exme.json :: dataList[id=Lensman_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Lensman_Panic]`
   (powtórzenie elementu 410 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
413. [Status [Lensman_Panic] — opis] - 정보 취득을 보유한 대상과 합 진행 시 기본 위력 +1, 가하는 피해량 +20%\n- 턴 시작 시 취약 2 얻음
   źródło: Bufs-exme.json :: dataList[id=Lensman_Panic].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash against targets that have Intelligence Gathering, Base Power +1 and deal +20% damage\n- Turn Start: Gain 2 Fragile
   PL: - W starciu z celem mającym Zbieranie Informacji moc bazowa +1, zadawane obrażenia +20%\n- Na początku tury zyskuje Podatność 2
414. [Status [Aengdu_Lowmorale] — nazwa] 원망
   źródło: Bufs-exme.json :: dataList[id=Aengdu_Lowmorale].name
   kontekst: identyfikator statusu w tekstach: `[Aengdu_Lowmorale]`
   limit: do 40 znaków
   EN: Resentment
   PL: Żal
415. [Status [Aengdu_Lowmorale] — opis] - 턴 시작 시 공격 위력 증가 1, 수비 위력 감소 1 얻음\n- 턴 종료 시 다음 턴에 신속 2 얻음
   źródło: Bufs-exme.json :: dataList[id=Aengdu_Lowmorale].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 1 Attack Power Up and 1 Defense Power Down\n- Turn End: Gain 2 Haste next turn
   PL: - Na początku tury zyskuje Wzrost Mocy Ataku 1, Spadek Mocy Obrony 1\n- Na koniec tury na następną turę: Przyspieszenie 2
416. [Status [Aengdu_Panic] — nazwa] 원망
   źródło: Bufs-exme.json :: dataList[id=Aengdu_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Aengdu_Panic]`
   (powtórzenie elementu 414 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
417. [Status [Aengdu_Panic] — opis] - 턴 시작 시 공격 위력 증가 2, 수비 위력 감소 2 얻음\n턴 종료 시 다음 턴에 신속 2 얻음
   źródło: Bufs-exme.json :: dataList[id=Aengdu_Panic].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 2 Attack Power Up and 2 Defense Power Down\n- Turn End: Gain 2 Haste next turn
   PL: - Na początku tury zyskuje Wzrost Mocy Ataku 2, Spadek Mocy Obrony 2\nNa koniec tury na następną turę: Przyspieszenie 2
418. [Status [BrandedKimSatgat] — nazwa] 낙인[奴]
   źródło: Bufs-exme.json :: dataList[id=BrandedKimSatgat].name
   kontekst: identyfikator statusu w tekstach: `[BrandedKimSatgat]`
   limit: do 40 znaków
   EN: Brand - No [奴]
   PL: Piętno [Niewolnik]
419. [Status [BrandedKimSatgat] — opis] - 기본 공격 레벨 ?? 감소\n- 기본 방어 레벨 ?? 감소
   źródło: Bufs-exme.json :: dataList[id=BrandedKimSatgat].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level -??\n- Base Defense Level -??
   PL: - Bazowy poziom ataku -??\n- Bazowy poziom obrony -??
420. [Status [DimensionalBagEzraETwo] — nazwa] 차원가방 - 유리아 공방
   źródło: Bufs-exme.json :: dataList[id=DimensionalBagEzraETwo].name
   kontekst: identyfikator statusu w tekstach: `[DimensionalBagEzraETwo]`
   (powtórzenie elementu 38 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
421. [Status [DimensionalBagEzraETwo] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 유리아 공방 도끼\n- 다음 공방 무기: 알라스 공방 장갑
   źródło: Bufs-exme.json :: dataList[id=DimensionalBagEzraETwo].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: YuRia Atelier Axe\n- Next Workshop weapon: Allas Workshop Gloves
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: topór Warsztatu YuRia\n- Następna: rękawica Warsztatu Allas
422. [Status [RestingKimSatgat_LowMorale] — nazwa] 가라앉은 회한
   źródło: Bufs-exme.json :: dataList[id=RestingKimSatgat_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[RestingKimSatgat_LowMorale]`
   limit: do 40 znaków
   EN: Deep-rooted Regret
   PL: Osiadła Zgryzota
423. [Status [RestingKimSatgat_LowMorale] — opis] - 사기 저하\n- 턴 시작 시 피해량 감소 2 얻고 자신의 체력 40 회복
   źródło: Bufs-exme.json :: dataList[id=RestingKimSatgat_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 2 Damage Down and heal 40 HP
   PL: - Niskie morale\n- Na początku tury zyskuje Spadek Obrażeń 2 i odzyskuje 40 pkt HP
424. [Status [RestingKimSatgat_Panic] — nazwa] 가라앉은 회한
   źródło: Bufs-exme.json :: dataList[id=RestingKimSatgat_Panic].name
   kontekst: identyfikator statusu w tekstach: `[RestingKimSatgat_Panic]`
   (powtórzenie elementu 422 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
425. [Status [RestingKimSatgat_Panic] — opis] - 패닉\n- 턴 시작 시 피해량 감소 3 얻고 자신의 체력 60 회복
   źródło: Bufs-exme.json :: dataList[id=RestingKimSatgat_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 3 Damage Down and heal 60 HP
   PL: - Panika\n- Na początku tury zyskuje Spadek Obrażeń 3 i odzyskuje 60 pkt HP
426. [Status [ChoiSwordsmanship] — nazwa] 본국검술[살]
   źródło: Bufs-exme.json :: dataList[id=ChoiSwordsmanship].name
   kontekst: identyfikator statusu w tekstach: `[ChoiSwordsmanship]`
   limit: do 50 znaków
   EN: Swordplay of the Homeland [Sal]
   PL: Ojczysta Szermierka [Sal]
427. [Status [ChoiSwordsmanship] — opis] - 최솟값: 1, 최댓값: 9\n- 스킬 사용시 수치가 최솟값이거나 최댓값이면, 자신이 사용하는 모든 코인이 <color=#ff6000><mark color=#ff000040><b><u>파괴 불가 코인</color></mark></b></u>으로 변경됨\n- <color=#ff6000><mark color=#ff000040><b><u>수치에 따라 스킬의 기본 위력과 코인 위력에 증감이 적용됨</color></mark></b></u>\n· 1 ~ 2: 기본 위력 -6, 코인 위력 +4\n· 3 ~ 4: 기본 위력 -3, 코인 위력 +2\n· 5: 효과 없음\n· 6 ~ 7: 기본 위력 +4, 코인 위력 -2\n· 8 ~ 9: 기본 위력 +8, 코인 위력 -3
   źródło: Bufs-exme.json :: dataList[id=ChoiSwordsmanship].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Min Stack 1; Max Stack 9\n- On Skill Use, at Min or Max Stacks, convert all Coins this unit uses to <color=#ff6000><mark color=#ff000040><b><u>Unbreakable Coins</color></mark></b></u>\n- <color=#ff6000><mark color=#ff000040><b><u>Skill Base Power and Coin Power shift based on Stack</color></mark></b></u>\n· 1 ~ 2 Stack: Base Power -6, Coin Power +4\n· 3 ~ 4 Stack: Base Power -3, Coin Power +2\n· 5 Stack: No effect\n· 6 ~ 7 Stack: Base Power +4, Coin Power -2\n· 8 ~ 9: Base Power +8, Coin Power -3
   PL: - Min. wartość: 1, maks. wartość: 9\n- Jeśli przy użyciu umiejętności wartość jest minimalna lub maksymalna, wszystkie własne monety zmieniają się w <color=#ff6000><mark color=#ff000040><b><u>Niezniszczalne Monety</color></mark></b></u>\n- <color=#ff6000><mark color=#ff000040><b><u>Moc bazowa i moc monety umiejętności zależą od wartości</color></mark></b></u>\n· 1 ~ 2: moc bazowa -6, moc monety +4\n· 3 ~ 4: moc bazowa -3, moc monety +2\n· 5: brak efektu\n· 6 ~ 7: moc bazowa +4, moc monety -2\n· 8 ~ 9: moc bazowa +8, moc monety -3
428. [Status [ChoiSwordsmanshipOne] — nazwa] 본국태세 - 곰 사냥
   źródło: Bufs-exme.json :: dataList[id=ChoiSwordsmanshipOne].name
   kontekst: identyfikator statusu w tekstach: `[ChoiSwordsmanshipOne]`
   limit: do 60 znaków
   EN: Battleform of the Homeland - Bearhunt
   PL: Ojczysta Postawa - Polowanie na Niedźwiedzia
429. [Status [ChoiSwordsmanshipOne] — opis] {0}턴 뒤 본국태세를 변경함\n<color=#ff6000><mark color=#ff000040><b><u>단일 코인</color></mark></b></u> 스킬로 이루어진 패턴을 사용함\n\n본국검술[살] 수치가 <color=#ff6000><mark color=#ff000040><b><u>높을수록</color></mark></b></u> 임경업이 유리함
   źródło: Bufs-exme.json :: dataList[id=ChoiSwordsmanshipOne].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, {0}, \n
   EN: Assume a different Battleform of the Homeland after {0} turns\nUse a pattern made of <color=#ff6000><mark color=#ff000040><b><u>single-coin</color></mark></b></u> Skills\n\nIm Gyeong-eop gains advantage at <color=#ff6000><mark color=#ff000040><b><u>higher</color></mark></b></u> Swordplay of the Homeland [Sal] Stack
   PL: Tury do zmiany postawy: {0}\nWzorzec umiejętności <color=#ff6000><mark color=#ff000040><b><u>z jedną monetą</color></mark></b></u>\n\nAtut Im Gyeong-eop: <color=#ff6000><mark color=#ff000040><b><u>wysoka</color></mark></b></u> Ojczysta Szermierka [Sal]
430. [Status [ChoiSwordsmanshipOne] — tekst klimatyczny] S사가 있는 19구의 산에는 온갖 짐승이 산다.\n그중에서도 곰은 그 덩치와 힘이 절벽에서 굴러오는 바위와 같아, 첫 합에서 밀리지 않고 일격에 베어내야 한다.
   źródło: Bufs-exme.json :: dataList[id=ChoiSwordsmanshipOne].flavor
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: The mountains of S Corp.'s District 19 are home to all manner of beasts.\nAmongst them, the bear, in particular, boasts strength and force akin to boulders falling from the cliff in a landslide. Giving ground to the creature's charge is ill-advised—one must aim to hew it down with the first slash of the blade.
   PL: W górach 19. Dzielnicy, gdzie leży S Corp., żyją wszelkie bestie.\nWśród nich niedźwiedź ma cielsko i siłę głazu toczącego się z urwiska, toteż trzeba nie ustąpić w pierwszym starciu i ściąć go jednym ciosem.
431. [Status [ChoiSwordsmanshipMany] — nazwa] 본국태세 - 범 사냥
   źródło: Bufs-exme.json :: dataList[id=ChoiSwordsmanshipMany].name
   kontekst: identyfikator statusu w tekstach: `[ChoiSwordsmanshipMany]`
   limit: do 60 znaków
   EN: Battleform of the Homeland - Tigerhunt
   PL: Ojczysta Postawa - Polowanie na Tygrysa
432. [Status [ChoiSwordsmanshipMany] — opis] {0}턴 뒤 본국태세를 변경함\n<color=#ff6000><mark color=#ff000040><b><u>다 코인</color></mark></b></u> 스킬로 이루어진 패턴을 사용함\n\n본국검술[살] 수치가 <color=#ff6000><mark color=#ff000040><b><u>낮을수록</color></mark></b></u> 임경업이 유리함
   źródło: Bufs-exme.json :: dataList[id=ChoiSwordsmanshipMany].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, {0}, \n
   EN: Assume a different Battleform of the Homeland after {0} turns\nUse a pattern made of <color=#ff6000><mark color=#ff000040><b><u>multi-coin</color></mark></b></u> Skills\n\nIm Gyeong-eop gains advantage at <color=#ff6000><mark color=#ff000040><b><u>lower</color></mark></b></u> Swordplay of the Homeland [Sal] Stack
   PL: Tury do zmiany postawy: {0}\nWzorzec umiejętności <color=#ff6000><mark color=#ff000040><b><u>z wieloma monetami</color></mark></b></u>\n\nAtut Im Gyeong-eop: <color=#ff6000><mark color=#ff000040><b><u>niska</color></mark></b></u> Ojczysta Szermierka [Sal]
433. [Status [ChoiSwordsmanshipMany] — tekst klimatyczny] 범은 영리하고 포악하다.\n일격에 살을 내어주는 범은 없다. 끝없이 몰아치는 연격으로 범의 숨통을 조이고, 끝내 그 목숨을 쳐내야 한다.\n그러지 못해 살아남은 범은 언젠가 산군이 된다.\n그것이 사람에게 영험한 운수를 안겨줄지, 악독한 재액으로 되돌아올지는 알 수 없다.
   źródło: Bufs-exme.json :: dataList[id=ChoiSwordsmanshipMany].flavor
   limit: do 560 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Tigers are cunning and ferocious.\nOne cannot hope to cut through a tiger's flesh with a single stroke. Only a relentless flurry of chained slashes can overwhelm the creature until it is felled at last.\nFail to do so, and the tiger will escape death—or best its opponent to one day grow into a Sangun, a Lord of the Mountain.\nWhether these beings will grant auspicious fortune on men or return as malevolent calamity is impossible to tell.
   PL: Tygrys jest sprytny i srogi.\nNie ma tygrysa, który oddałby ciało za jednym cięciem. Trzeba nieustającą nawałą ciosów zacisnąć mu gardło i wreszcie odebrać życie.\nTygrys, któremu pozwoli się ujść z życiem, zostanie kiedyś panem gór.\nCzy przyniesie ludziom cudowną pomyślność, czy wróci do nich jako okrutne nieszczęście, tego nikt nie wie.
434. [Status [ChoiSwordsmanshipShield] — nazwa] 두정갑[살]
   źródło: Bufs-exme.json :: dataList[id=ChoiSwordsmanshipShield].name
   kontekst: identyfikator statusu w tekstach: `[ChoiSwordsmanshipShield]`
   limit: do 40 znaków
   EN: Dujeong Brigandine [Sal]
   PL: Brygantyna Dujeong [Sal]
435. [Status [ChoiSwordsmanshipShield] — opis] - 최댓값: 5\n- 이 효과를 얻을 때, 수치당 자신의 최대 체력의 10%만큼의 보호막을 얻음 (최소 1, 소수점 버림, 이 효과로 얻은 보호막은 턴 종료시에도 사라지지 않음)\n- 전투 시작시, 수치 2당 방어 레벨 감소 1 얻음 (소수점 올림)\n- 참격 피해량 +(수치 x 2.5)%\n- <color=#ff6000><mark color=#ff000040><b><u>최대 체력의 10%에 해당하는 보호막 피해를 받았을 때 수치 1 감소</color></mark></b></u> (현재 수치 감소까지 남은 보호막 피해량 : {0})
   źródło: Bufs-exme.json :: dataList[id=ChoiSwordsmanshipShield].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, {0}, \n
   EN: - Max Stack: 5\n- When gaining this effect, gain Shield equal to 10% of this unit's max HP for every Stack (min 1, rounded down; Shield gained due to this effect does not expire at Turn End)\n- Combat Start: Gain 1 Defense Level Down for every 2 Stack (rounded up)\n- Deal +(Stack x 2.5)% Slash damage\n- <color=#ff6000><mark color=#ff000040><b><u>Lose 1 Stack when taking Shield damage equal to 10% of this unit's max HP</color></mark></b></u> (Remaining Shield damage until Stack loss: {0})
   PL: - Maks. wartość: 5\n- Przy zyskaniu tego efektu za każdy punkt wartości zyskuje Tarczę równą 10% maks. HP (min. 1, z zaokrągleniem w dół; ta Tarcza nie znika na koniec tury)\n- Na początku walki za każde 2 punkty zyskuje Spadek Poziomu Obrony 1 (w górę)\n- Obrażenia od Cięcia +(wartość x 2,5)%\n- <color=#ff6000><mark color=#ff000040><b><u>Gdy Tarcza przyjmie obrażenia równe 10% maks. HP, wartość -1</color></mark></b></u> (do spadku wartości brakuje obrażeń Tarczy: {0})
436. [Status [PhotoTransitionChoi] — nazwa] 기억 전환
   źródło: Bufs-exme.json :: dataList[id=PhotoTransitionChoi].name
   kontekst: identyfikator statusu w tekstach: `[PhotoTransitionChoi]`
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
437. [Status [PhotoTransitionChoi] — opis] - 기본값: 3\n- 턴 종료 시 수치 1 감소\n- <color=#ff6000><mark color=#ff000040><b><u>턴 시작 시 수치가 0이면, 퇴각하고 맵이 변경됨</color></mark></b></u>\n- 복귀 시 퇴각해있던 턴 만큼 본국태세에 따라 본국검술[살]을 얻거나 잃음\n· 본국태세 - 곰 사냥: 얻음\n· 본국태세 - 범 사냥: 잃음
   źródło: Bufs-exme.json :: dataList[id=PhotoTransitionChoi].desc
   limit: do 500 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, \n
   EN: - Base Stack: 3\n- Turn End: Lose 1 Stack\n- <color=#ff6000><mark color=#ff000040><b><u>Turn Start: At 0 Stack, Retreat and transition into a different location</color></mark></b></u>\n- When Returning to the field, based on current Battleform of the Homeland, gain or lose (# of turns spent in Retreat) Swordplay of the Homeland [Sal] Stack\n· When in Battleform of the Homeland - Bearhunt: Gain Stack\n· When in Battleform of the Homeland - Tigerhunt: Lose Stack
   PL: - Wartość bazowa: 3\n- Na koniec tury wartość -1\n- <color=#ff6000><mark color=#ff000040><b><u>Jeśli na początku tury wartość wynosi 0, wycofuje się i zmienia się mapa</color></mark></b></u>\n- Po powrocie za każdą turę nieobecności zyskuje lub traci Ojczystą Szermierkę [Sal] zależnie od Ojczystej Postawy\n· Polowanie na Niedźwiedzia: zyskuje\n· Polowanie na Tygrysa: traci
438. [Status [PhotoTransitionChoiCamera] — nazwa] 기억 전환
   źródło: Bufs-exme.json :: dataList[id=PhotoTransitionChoiCamera].name
   kontekst: identyfikator statusu w tekstach: `[PhotoTransitionChoiCamera]`
   (powtórzenie elementu 398 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
439. [Status [PhotoTransitionChoiCamera] — opis] - 기본값: 3\n- 턴 종료 시 수치 1 감소\n- <color=#ff6000><mark color=#ff000040><b><u>턴 시작 시 수치가 0이면, 소멸하고 맵이 변경됨</color></mark></b></u>\n- 임경업이 퇴각한 턴 만큼 복귀 시 임경업의 본국태세에 따라 임경업이 본국검술[살]을 얻거나 잃음 (현재 {0}턴)\n· 본국태세 - 곰 사냥: 얻음\n· 본국태세 - 범 사냥: 잃음
   źródło: Bufs-exme.json :: dataList[id=PhotoTransitionChoiCamera].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: <color=#ff6000>, <mark color=#ff000040>, <b>, <u>, </color>, </mark>, </b>, </u>, {0}, \n
   EN: - Base Stack: 3\n- Turn End: Lose 1 Stack\n- <color=#ff6000><mark color=#ff000040><b><u>Turn Start: At 0 Stack, remove this unit and transition to a different location</color></mark></b></u>\n- When Returning to the field, based on Im Gyeong-eop's current Battleform of the Homeland, Im Gyeong-eop gains or loses (# of turns Im Gyeong-eop spent in Retreat) Swordplay of the Homeland [Sal] Stack (Currently at {0} turns)\n· When in Battleform of the Homeland - Bearhunt: Gain Stack\n· When in Battleform of the Homeland - Tigerhunt: Lose Stack
   PL: - Wartość bazowa: 3\n- Na koniec tury wartość -1\n- <color=#ff6000><mark color=#ff000040><b><u>Jeśli na początku tury wartość wynosi 0, efekt znika i zmienia się mapa</color></mark></b></u>\n- Po powrocie Im Gyeong-eop zyskuje lub traci Ojczystą Szermierkę [Sal] o tyle, ile tur trwał odwrót, zależnie od swojej ojczystej postawy (tury: {0})\n· Ojczysta Postawa - Polowanie na Niedźwiedzia: zyskuje\n· Ojczysta Postawa - Polowanie na Tygrysa: traci
440. [Status [ChoiSword_LowMorale] — nazwa] 현상된 기억
   źródło: Bufs-exme.json :: dataList[id=ChoiSword_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[ChoiSword_LowMorale]`
   limit: do 40 znaków
   EN: Developed Memories
   PL: Wywołane Wspomnienia
441. [Status [ChoiSword_LowMorale] — opis] - 사기 저하\n- 취약 1 얻음, 피해량 +10%, 크리티컬 피해량 +15%
   źródło: Bufs-exme.json :: dataList[id=ChoiSword_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Fragile, deal +10% damage, and deal +15% damage on Critical Hit
   PL: - Niskie morale\n- Zyskuje Podatność 1, obrażenia +10%, obrażenia krytyczne +15%
442. [Status [ChoiSword_Panic] — nazwa] 현상된 기억
   źródło: Bufs-exme.json :: dataList[id=ChoiSword_Panic].name
   kontekst: identyfikator statusu w tekstach: `[ChoiSword_Panic]`
   (powtórzenie elementu 440 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
443. [Status [ChoiSword_Panic] — opis] - 패닉\n- 취약 2 얻음, 피해량 +10%, 크리티컬 피해량 +30%, 본국궁[살] - 살 날리기의 코인으로 부여하는 효과 2배로 부여
   źródło: Bufs-exme.json :: dataList[id=ChoiSword_Panic].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 Fragile, deal +10% damage, deal +30% damage on Critical Hit, and double the effects inflicted by the Coins of the "Bow of the Homeland [Sal] - Arrowloose" Skill
   PL: - Panika\n- Zyskuje Podatność 2, obrażenia +10%, obrażenia krytyczne +30%, efekty nakładane monetami ‘Ojczysty łuk [Sal] - Wypuszczenie strzały’ są podwojone
444. [Status [DimensionalBagEzraDTwo] — nazwa] 차원가방 - 나미르 공방
   źródło: Bufs-exme.json :: dataList[id=DimensionalBagEzraDTwo].name
   kontekst: identyfikator statusu w tekstach: `[DimensionalBagEzraDTwo]`
   (powtórzenie elementu 35 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
445. [Status [DimensionalBagEzraDTwo] — opis] 차원가방에서 다음 공방 무기를 꺼냄\n- 현재 공방 무기: 나미르 공방 건틀릿\n- 다음 공방 무기: 유리아 공방 도끼
   źródło: Bufs-exme.json :: dataList[id=DimensionalBagEzraDTwo].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Draws the next Workshop weapon from the Dimensional Bag\n- Current Workshop weapon: Namir Workshop Gauntlets\n- Next Workshop weapon: YuRia Atelier Axe
   PL: Wyjmuje z teczki wymiarowej następną broń warsztatową\n- Obecna: rękawica bojowa Warsztatu Namir\n- Następna: topór Warsztatu YuRia
446. [Status [DimensionalBagEzraDTwo] — tekst klimatyczny] “G사 특이점인 구가 들어간 제품인데, 잘 쓰려면 공중에서 스위치를 눌러 발동시킨 다음, 무게로 찍어 눌러야 해. 제대로 꽂히면 진짜 아파!”
   źródło: Bufs-exme.json :: dataList[id=DimensionalBagEzraDTwo].flavor
   (powtórzenie elementu 37 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
447. [Status [SlaveHunersPower] — nazwa] 압송 명령
   źródło: Bufs-exme.json :: dataList[id=SlaveHunersPower].name
   kontekst: identyfikator statusu w tekstach: `[SlaveHunersPower]`
   limit: do 40 znaków
   EN: Prisoner Transport Order
   PL: Rozkaz Eskorty Więźnia
448. [Status [SlaveHunersPower] — opis] - 기본 공격 레벨 5 증가\n- 기본 방어 레벨 5 증가
   źródło: Bufs-exme.json :: dataList[id=SlaveHunersPower].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Offense Level +5\n- Base Defense Level +5
   PL: - Bazowy poziom ataku +5\n- Bazowy poziom obrony +5
449. [Status [LensmanPower] — nazwa] 조사 명령
   źródło: Bufs-exme.json :: dataList[id=LensmanPower].name
   kontekst: identyfikator statusu w tekstach: `[LensmanPower]`
   limit: do 40 znaków
   EN: Investigation Order
   PL: Rozkaz Śledztwa
450. [Status [LensmanPower] — opis] - 기본 공격 레벨 5 증가\n- 기본 방어 레벨 5 증가
   źródło: Bufs-exme.json :: dataList[id=LensmanPower].desc
   (powtórzenie elementu 448 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs-fools
- plik gry: `Bufs-fools.json`

451. [Status [CandyForCharon] — nazwa] 사탕?
   źródło: Bufs-fools.json :: dataList[id=CandyForCharon].name
   kontekst: identyfikator statusu w tekstach: `[CandyForCharon]`
   limit: do 40 znaków
   EN: Candy?
   PL: Cukierek?
452. [Status [CandyForCharon] — opis] - 최댓값: 1\n- 사탕을 가지고 있을까?
   źródło: Bufs-fools.json :: dataList[id=CandyForCharon].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 1\n- Where's the candy?
   PL: - Maks. wartość: 1\n- Czy ma cukierka?
453. [Status [TickTockTickTock] — nazwa] 째깍째깍?!
   źródło: Bufs-fools.json :: dataList[id=TickTockTickTock].name
   kontekst: identyfikator statusu w tekstach: `[TickTockTickTock]`
   limit: do 40 znaków
   EN: Tick-Tock?!
   PL: Tik-tak?!
454. [Status [TickTockTickTock] — opis] - 턴 종료 시, 정신력을 10 회복
   źródło: Bufs-fools.json :: dataList[id=TickTockTickTock].desc
   limit: do 120 znaków
   EN: - Heal 10 SP at Turn End
   PL: - Na koniec tury odzyskuje 10 pkt Poczytalności
455. [Status [CandyForCharon_LowMorale] — nazwa] 사탕
   źródło: Bufs-fools.json :: dataList[id=CandyForCharon_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[CandyForCharon_LowMorale]`
   limit: do 40 znaków
   EN: Candy
   PL: Cukierek
456. [Status [CandyForCharon_LowMorale] — opis] - 사기 저하\n- 사탕을 가지고 있는 인격과 합 진행 시, 합 위력 +3, 그 외의 인격과 합 진행시, 합 위력 -1
   źródło: Bufs-fools.json :: dataList[id=CandyForCharon_LowMorale].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- When Clashing against Identities with Candy, Clash Power +3; when clashing against other Identities, Clash Power -1
   PL: - Niskie morale\n- W starciu z Tożsamością z cukierkiem siła starcia +3, z innymi -1
457. [Status [CandyForCharon_LowMorale] — podsumowanie] 조건에 따라 합위력 증감
   źródło: Bufs-fools.json :: dataList[id=CandyForCharon_LowMorale].summary
   limit: do 120 znaków
   EN: Conditional Clash Power increase
   PL: Siła starcia zależy od warunku
458. [Status [CandyForCharon_Panic] — nazwa] 사탕
   źródło: Bufs-fools.json :: dataList[id=CandyForCharon_Panic].name
   kontekst: identyfikator statusu w tekstach: `[CandyForCharon_Panic]`
   (powtórzenie elementu 455 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
459. [Status [CandyForCharon_Panic] — opis] - 패닉\n- 사탕을 가지고 있는 인격과 합 진행 시, 합 위력 +5, 그 외의 인격과 합 진행시, 합 위력 -2
   źródło: Bufs-fools.json :: dataList[id=CandyForCharon_Panic].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- When Clashing against Identities with Candy, Clash Power +5; when clashing against other Identities, Clash Power -2
   PL: - Panika\n- W starciu z Tożsamością z cukierkiem siła starcia +5, z innymi -2
460. [Status [CandyForCharon_Panic] — podsumowanie] 조건에 따라 합위력 증감
   źródło: Bufs-fools.json :: dataList[id=CandyForCharon_Panic].summary
   (powtórzenie elementu 457 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs-mowe
- plik gry: `Bufs-mowe.json`

461. [Status [KeptBlood] — nazwa] 머금은 피
   źródło: Bufs-mowe.json :: dataList[id=KeptBlood].name
   kontekst: identyfikator statusu w tekstach: `[KeptBlood]`
   limit: do 40 znaków
   EN: Stored Blood
   PL: Zatrzymana Krew
462. [Status [KeptBlood] — opis] - 최대 10\n- 최대 체력의 5%를 잃을 때마다 1씩 감소함.\n- 적중 시 최대 체력의 1%만큼 체력 회복
   źródło: Bufs-mowe.json :: dataList[id=KeptBlood].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Lose 1 value every time this unit loses 5% HP.\n- On Hit, heal 1% of this unit's HP
   PL: - Maks. 10\n- Za każde utracone 5% maks. HP maleje o 1.\n- Przy trafieniu odzyskuje HP równe 1% maks. HP
463. [Status [BloodyCrave] — nazwa] 핏빛 갈구
   źródło: Bufs-mowe.json :: dataList[id=BloodyCrave].name
   kontekst: identyfikator statusu w tekstach: `[BloodyCrave]`
   limit: do 40 znaków
   EN: Bloodtinged Craving
   PL: Szkarłatne Łaknienie
464. [Status [BloodyCrave] — opis] - 합 위력 증가 1 , 피해량 증가 1 얻음\n- 적중 시, 머금은 피를  1 얻음\n- 이번 턴에 머금은 피를 얻지 못했다면,  매 턴 얻는 효과 대신 다음 턴에 취약 2, 신속 1, 공격 레벨 증가 4 얻음
   źródło: Bufs-mowe.json :: dataList[id=BloodyCrave].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 1 Clash Power Up and 1 Damage Up\n- On Hit, gain 1 Stored Blood\n- If this unit did not gain Stored Blood this turn, gain 2 Fragile, 1 Haste, and 4 Offense Level Up next turn instead of the above effect
   PL: - Zyskuje Wzrost Siły Starcia 1, Wzrost Obrażeń 1\n- Przy trafieniu zyskuje 1 Zatrzymanej krwi\n- Jeśli w tej turze nie zyskano Zatrzymanej krwi, zamiast efektu co turę zyskuje na następną turę: Podatność 2, Przyspieszenie 1, Wzrost Poziomu Ataku 4
465. [Status [BloodPocket_LowMorale] — nazwa] 흡혈 갈망
   źródło: Bufs-mowe.json :: dataList[id=BloodPocket_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[BloodPocket_LowMorale]`
   limit: do 40 znaków
   EN: Bloodthirst
   PL: Pragnienie Krwi
466. [Status [BloodPocket_LowMorale] — opis] 턴 시작 시 취약, 피해량 증가 1 얻음
   źródło: Bufs-mowe.json :: dataList[id=BloodPocket_LowMorale].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 1 Fragile and Damage Up
   PL: Na początku tury zyskuje Podatność i Wzrost Obrażeń 1
467. [Status [BloodPocket_Panic] — nazwa] 흡혈 갈망
   źródło: Bufs-mowe.json :: dataList[id=BloodPocket_Panic].name
   kontekst: identyfikator statusu w tekstach: `[BloodPocket_Panic]`
   (powtórzenie elementu 465 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
468. [Status [BloodPocket_Panic] — opis] 턴 시작시 취약, 피해량 증가 2 얻음
   źródło: Bufs-mowe.json :: dataList[id=BloodPocket_Panic].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 2 Fragile and Damage Up
   PL: Na początku tury zyskuje Podatność i Wzrost Obrażeń 2
469. [Status [HardenedBlood] — nazwa] 경화 혈액
   źródło: Bufs-mowe.json :: dataList[id=HardenedBlood].name
   kontekst: identyfikator statusu w tekstach: `[HardenedBlood]`
   limit: do 40 znaków
   EN: Coagulated Blood
   PL: Stwardniała Krew
470. [Status [HardenedBlood] — opis] 수치만큼 자신의 공격 레벨과 방어 레벨이 증가 (최대 5)
   źródło: Bufs-mowe.json :: dataList[id=HardenedBlood].desc
   limit: do 120 znaków
   EN: Gain Offense Level and Defense Level equal to the value (max 5)
   PL: Poziom ataku i poziom obrony rosną o wartość efektu (maks. 5)

## Statusy i efekty bojowe — Bufs-night-clean-up-re
- plik gry: `Bufs-night-clean-up-re.json`

471. [Status [RepressedMurderousIntendHard] — nazwa] 억눌린 살기
   źródło: Bufs-night-clean-up-re.json :: dataList[id=RepressedMurderousIntendHard].name
   kontekst: identyfikator statusu w tekstach: `[RepressedMurderousIntendHard]`
   limit: do 40 znaków
   EN: Repressed Bloodthirst
   PL: Tłumiona Żądza Krwi
472. [Status [RepressedMurderousIntendHard] — opis] 기본 공격 레벨 -5, 기본 방어 레벨 -5
   źródło: Bufs-night-clean-up-re.json :: dataList[id=RepressedMurderousIntendHard].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Offense Level -5\nBase Defense Level -5
   PL: Bazowy poziom ataku -5, bazowy poziom obrony -5
473. [Status [WeighedMurderousIntendHard] — nazwa] 짓눌린 살기
   źródło: Bufs-night-clean-up-re.json :: dataList[id=WeighedMurderousIntendHard].name
   kontekst: identyfikator statusu w tekstach: `[WeighedMurderousIntendHard]`
   limit: do 40 znaków
   EN: Crushed Bloodthirst
   PL: Zdławiona Żądza Krwi
474. [Status [WeighedMurderousIntendHard] — opis] 기본 공격 레벨 -15, 기본 방어 레벨 -15
   źródło: Bufs-night-clean-up-re.json :: dataList[id=WeighedMurderousIntendHard].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Base Offense Level -15\nBase Defense Level -15
   PL: Bazowy poziom ataku -15, bazowy poziom obrony -15

## Statusy i efekty bojowe — Bufs-pilgrimage
- plik gry: `Bufs-pilgrimage.json`

475. [Status [NetherseaBrand] — nazwa] 명흔
   źródło: Bufs-pilgrimage.json :: dataList[id=NetherseaBrand].name
   kontekst: identyfikator statusu w tekstach: `[NetherseaBrand]`
   limit: do 40 znaków
   EN: Nethersea Brand
   PL: Piętno Otchłani
476. [Status [NetherseaBrand] — opis] 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n- 1단계 : 시테러 진영\n- 2단계 : 전방 수감자 2명\n- 3단계 : 전방 수감자 5명\n- 4단계 : 모든 수감자
   źródło: Bufs-pilgrimage.json :: dataList[id=NetherseaBrand].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Nethersea Brand expands toward the Sinners with each passing turn.\n- Stage 1 : Sea Terror territory\n- Stage 2 : 2 frontmost Sinners\n- Stage 3 : 5 frontmost Sinners\n- Stage 4 : All Sinners
   PL: Z każdą turą zasięg Piętna Otchłani rozlewa się ku stronie Grzeszników\n- Stadium 1: strona Sea Terrorów\n- Stadium 2: 2 Grzeszników z przodu\n- Stadium 3: 5 Grzeszników z przodu\n- Stadium 4: wszyscy Grzesznicy
477. [Status [NetherseaBrand] — podsumowanie] 턴이 지날 때마다 명흔 확산
   źródło: Bufs-pilgrimage.json :: dataList[id=NetherseaBrand].summary
   limit: do 120 znaków
   EN: The Nethersea Brand expands with each turn
   PL: Z każdą turą Piętno Otchłani się rozlewa
478. [Status [NetherseaBrandUnit] — nazwa] 명흔
   źródło: Bufs-pilgrimage.json :: dataList[id=NetherseaBrandUnit].name
   kontekst: identyfikator statusu w tekstach: `[NetherseaBrandUnit]`
   (powtórzenie elementu 475 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
479. [Status [NetherseaBrandUnit] — opis] - 명흔 위의 수감자가 턴 종료 시 최대 체력의 5%만큼 고정 피해를 입고 신경 손상 3 얻음\n- 명흔 위의 시테러가 수감자에게 가하는 신경 손상이 크게 증가\n- 턴이 지날 때마다 명흔의 영향 범위가 수감자 진영으로 확산\n· 1단계 : 시테러 진영\n· 2단계 : 제일 앞에 있는 수감자 2명까지 적용\n· 3단계 : 제일 앞에 있는 수감자 5명까지 적용\n· 4단계 : 모든 수감자에게 적용
   źródło: Bufs-pilgrimage.json :: dataList[id=NetherseaBrandUnit].desc
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Sinners on top of Nethersea Brand: at Turn End, take fixed damage equal to 5% HP and gain 3 Nervous Impairment\n- Greatly increases the Nervous Impairment Stack Sea Terrors on top of Nethersea Brand inflict against Sinners\n- Nethersea Brand's influence expands toward Sinner territory with each passing turn\n· Stage 1 : Sea Terror territory\n· Stage 2 : Affects 2 frontmost Sinners\n· Stage 3 : Affects 5 frontmost Sinners\n· Stage 4 : Affects all Sinners
   PL: - Grzesznicy stojący na Piętnie Otchłani otrzymują na koniec tury stałe obrażenia równe 5% maks. HP i zyskują 3 Uszkodzenia nerwów\n- Sea Terrory na Piętnie Otchłani zadają Grzesznikom znacznie większe Uszkodzenie nerwów\n- Z każdą turą zasięg Piętna Otchłani rozlewa się ku stronie Grzeszników\n· Stadium 1: strona Sea Terrorów\n· Stadium 2: do 2 Grzeszników na samym przodzie\n· Stadium 3: do 5 Grzeszników na samym przodzie\n· Stadium 4: wszyscy Grzesznicy
480. [Status [NetherseaBrandUnit] — podsumowanie] 명흔 위의 아군이 고정 피해와 신경 손상 얻음.\n명흔 위의 적이 아군에게 가하는 신경 손상 크게 증가
   źródło: Bufs-pilgrimage.json :: dataList[id=NetherseaBrandUnit].summary
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Allies on top of Nethersea Brand takes fixed damage and gain Nervous Impairment.\nGreatly increase the amount of Nervous Impairment inflicted against allies by enemies on top of Nethersea Brand
   PL: Sojusznicy na Piętnie Otchłani otrzymują stałe obrażenia i Uszkodzenie nerwów.\nWrogowie na nim zadają sojusznikom znacznie większe Uszkodzenie nerwów
481. [Status [SeaTerrorCell] — nazwa] 시테러 동화
   źródło: Bufs-pilgrimage.json :: dataList[id=SeaTerrorCell].name
   kontekst: identyfikator statusu w tekstach: `[SeaTerrorCell]`
   limit: do 40 znaków
   EN: Sea Terror Assimilation
   PL: Asymilacja z Sea Terrorami
482. [Status [SeaTerrorCell] — opis] - 최댓값 : 5\n- 턴 시작 시 수치 1 증가\n- 수치 1 당 공격 레벨 감소 1, 방어 레벨 감소 1 얻음\n- 턴 종료시 아군 수감자의 버프 수치가 5면 전장 이탈.\n- 아군 수감자가 버프 보유시, 수비 스킬을 장착하고 전투를 시작하면, 턴 종료시 전장 이탈
   źródło: Bufs-pilgrimage.json :: dataList[id=SeaTerrorCell].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack : 5\n- Gain 1 Stack at Turn Start\n- Gain 1 Offense Level Down and 1 Defense Level Down per Stack\n- Turn End: if an allied Sinner has 5 Stacks of this effect, it Escapes Battlefield.\n- When an allied Sinner has a Defense Skill equipped while it has this effect, they Escape Battlefield at Combat Start
   PL: - Maks. wartość: 5\n- Na początku tury wartość +1\n- Za każdy punkt wartości zyskuje Spadek Poziomu Ataku 1 i Spadek Poziomu Obrony 1\n- Jeśli na koniec tury wartość wzmocnienia sojuszniczego Grzesznika wynosi 5, opuszcza on pole walki.\n- Jeśli sojuszniczy Grzesznik z tym wzmocnieniem rozpocznie walkę z umiejętnością obronną, na koniec tury opuszcza pole walki
483. [Status [SeaTerrorCell] — podsumowanie] 수치에 비례하여 공격 레벨 감소, 방어 레벨 감소 얻음
   źródło: Bufs-pilgrimage.json :: dataList[id=SeaTerrorCell].summary
   limit: do 120 znaków
   EN: Gains Offense Level Down and Defense Level Down based on the Stack
   PL: Zyskuje Spadek Poziomu Ataku i Obrony proporcjonalnie do wartości
484. [Status [NervousImpairment] — nazwa] 신경 손상
   źródło: Bufs-pilgrimage.json :: dataList[id=NervousImpairment].name
   kontekst: identyfikator statusu w tekstach: `[NervousImpairment]`
   limit: do 40 znaków
   EN: Nervous Impairment
   PL: Uszkodzenie Nerwów
485. [Status [NervousImpairment] — opis] - 최댓값 : 30\n- 수치가 30이면, 흐트러진 다음 최대 체력의 25%만큼 고정 피해를 입고 이 효과 제거
   źródło: Bufs-pilgrimage.json :: dataList[id=NervousImpairment].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack : 30\n- At 30 Stack, become Staggered; then, take fixed damage equal to 25% of this unit's max HP, and remove this effect
   PL: - Maks. wartość: 30\n- Przy wartości 30 wpada w przełamanie, otrzymuje stałe obrażenia równe 25% maks. HP i efekt znika
486. [Status [NervousImpairment] — podsumowanie] 흐트러지고 큰 체력 피해를 입음
   źródło: Bufs-pilgrimage.json :: dataList[id=NervousImpairment].summary
   limit: do 120 znaków
   EN: Become Staggered and take significant HP damage
   PL: Wpada w przełamanie i otrzymuje duże obrażenia HP
487. [Status [WaitingforCommandMod] — nazwa] 명령 대기
   źródło: Bufs-pilgrimage.json :: dataList[id=WaitingforCommandMod].name
   kontekst: identyfikator statusu w tekstach: `[WaitingforCommandMod]`
   limit: do 40 znaków
   EN: Standby State
   PL: Oczekiwanie na Rozkaz
488. [Status [WaitingforCommandMod] — opis] - 명령 대기 상태에서는 피해를 입기 전까지 공격 스킬을 사용하지 않음
   źródło: Bufs-pilgrimage.json :: dataList[id=WaitingforCommandMod].desc
   limit: do 120 znaków
   EN: - When in Standby State, this unit does not use Attack Skills until it takes damage
   PL: - Czekając na rozkaz, nie używa umiejętności ataku, dopóki nie otrzyma obrażeń
489. [Status [WaitingforCommandMod] — podsumowanie] 명령 대기 상태에서는 피해를 입기 전까지 공격 스킬을 사용하지 않음
   źródło: Bufs-pilgrimage.json :: dataList[id=WaitingforCommandMod].summary
   limit: do 120 znaków
   EN: When in Standby State, this unit does not use Attack Skills until it takes damage
   PL: Czekając na rozkaz, nie używa umiejętności ataku, dopóki nie otrzyma obrażeń
490. [Status [ParticipationMod] — nazwa] 참전
   źródło: Bufs-pilgrimage.json :: dataList[id=ParticipationMod].name
   kontekst: identyfikator statusu w tekstach: `[ParticipationMod]`
   limit: do 40 znaków
   EN: Combat-Ready State
   PL: Wejście do Walki
491. [Status [ParticipationMod] — opis] - 피해를 받아 공격 스킬을 사용하는 상태로 돌입\n- 참전 상태에서 턴 시작 시,\n· 모든 적에게 신경 손상 3 부여\n· 속도 최솟값, 최댓값 3 증가\n· 잃은 체력 10%당 공격 레벨 증가 1 얻음 (최대 8)\n- 참전 상태에서 턴 종료 시, 최대 체력의 10%만큼 고정 체력 피해를 입음
   źródło: Bufs-pilgrimage.json :: dataList[id=ParticipationMod].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - After taking damage, this unit has begun to use its Attack Skills.\n- Turn Start while in Combat-Ready State:\n· Inflict 3 Nervous Impairment to all enemies\n· Min & Max Speed +3\n· Gain 1 Offense Level Up for every 10% missing HP (max 8)\n- Turn End while in Combat-Ready State: take fixed damage equal to 10% HP
   PL: - Po otrzymaniu obrażeń przechodzi w stan używania umiejętności ataku\n- Po wejściu do walki, na początku tury:\n· nakłada na wszystkich wrogów Uszkodzenie nerwów 3\n· min. i maks. szybkość +3\n· za każde 10% utraconego HP zyskuje Wzrost Poziomu Ataku 1 (maks. 8)\n- Po wejściu do walki na koniec tury otrzymuje stałe obrażenia HP równe 10% maks. HP
492. [Status [ParticipationMod] — podsumowanie] 피해를 받아 공격 스킬을 사용하는 상태로 돌입
   źródło: Bufs-pilgrimage.json :: dataList[id=ParticipationMod].summary
   limit: do 120 znaków
   EN: After taking damage, this unit begins to use its Attack Skills
   PL: Po otrzymaniu obrażeń zaczyna używać umiejętności ataku
493. [Status [AbyssalVitality] — nazwa] 깊은 바다의 생명력
   źródło: Bufs-pilgrimage.json :: dataList[id=AbyssalVitality].name
   kontekst: identyfikator statusu w tekstach: `[AbyssalVitality]`
   limit: do 40 znaków
   EN: Abyssal Vitality
   PL: Witalność Głębin
494. [Status [AbyssalVitality] — opis] - 최댓값 : 100\n- 특정 스킬 사용 시 소모됨\n- 소모될 때마다 그 수치만큼 자신의 정신력 회복
   źródło: Bufs-pilgrimage.json :: dataList[id=AbyssalVitality].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack : 100\n- Consumed when using certain Skills\n- Every time this effect is consumed, Heal SP on self by the amount consumed
   PL: - Maks. wartość: 100\n- Zużywana przy użyciu określonych umiejętności\n- Przy każdym zużyciu odzyskuje Poczytalność o zużytą wartość
495. [Status [AbyssalVitality] — podsumowanie] 특정 스킬 사용 시 소모\n- 소모될 때마다 정신력 회복
   źródło: Bufs-pilgrimage.json :: dataList[id=AbyssalVitality].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Consumed when using certain Skills\n- Every time this effect is consumed, Heal SP
   PL: Zużywana przez określone umiejętności\n- Przy zużyciu odzyskuje Poczytalność
496. [Status [IndelibleGoodwill] — nazwa] 지워지지 않을 선의
   źródło: Bufs-pilgrimage.json :: dataList[id=IndelibleGoodwill].name
   kontekst: identyfikator statusu w tekstach: `[IndelibleGoodwill]`
   limit: do 40 znaków
   EN: Indelible Compassion
   PL: Niezatarta Dobra Wola
497. [Status [IndelibleGoodwill] — opis] - 턴 종료 시 보호막이 사라지지 않음 (피해, 효과로 사라지는 경우는 제외)\n- 보호막이 피격을 받아 파괴되면, 흐트러지고 다음 턴까지 취약 5 얻음\n- 흐트러짐 손상으로 흐트러지면, 다음 턴까지 취약 5 얻음\n- 이 버프 효과로 얻는 취약은 중첩되지 않음\n- 보호막 수치는 중첩 가능하며, 이 효과가 적용 중인 경우에는 보호막의 수치가 보호막 적용 대상의 최대 체력 50%를 넘을 수 없음\n- 이 효과는 보호막 관리 효과로 취급됨 (다른 보호막 관리 효과 적용 시, 교체됨)
   źródło: Bufs-pilgrimage.json :: dataList[id=IndelibleGoodwill].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This unit does not lose Shield at Turn End (unless removed by damage or certain effects)\n- When the Shield breaks due to getting hit, become Staggered and gain 5 Fragile until next turn\n- When becoming Staggered due to raised Stagger threshold, gain 5 Fragile until next turn\n- Fragile gained due to this buff's effects do not stack\n- Shield HP can stack, however; when this effect is active, the shield HP cannot be more than 50% of the Shielded unit's max HP\n- This effect counts as a 'Shield Management' effect. (replaced when gaining a different Shield Management effect)
   PL: - Tarcza nie znika na koniec tury (nie dotyczy znikania od obrażeń i efektów)\n- Gdy Tarcza zostanie rozbita ciosem, wpada w przełamanie i zyskuje Podatność 5 do następnej tury\n- Przy przełamaniu od obrażeń przełamania zyskuje Podatność 5 do następnej tury\n- Podatność z tego wzmocnienia się nie kumuluje\n- Tarcza się kumuluje, lecz pod tym efektem nie może przekroczyć 50% maks. HP osłanianego celu\n- Liczy się jako efekt zarządzania Tarczą (zastępuje go inny taki efekt)
498. [Status [IndelibleGoodwill] — podsumowanie] 턴 종료 시 보호막이 사라지지 않음\n보호막이 파괴되면 크게 약해짐
   źródło: Bufs-pilgrimage.json :: dataList[id=IndelibleGoodwill].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Does not lose Shield at Turn End\nWhen the Shield breaks, become very fragile
   PL: Tarcza nie znika na koniec tury\nRozbicie Tarczy mocno osłabia
499. [Status [ColdAirDOQ] — nazwa] 냉기
   źródło: Bufs-pilgrimage.json :: dataList[id=ColdAirDOQ].name
   kontekst: identyfikator statusu w tekstach: `[ColdAirDOQ]`
   limit: do 40 znaków
   EN: Cold
   PL: Mróz
500. [Status [ColdAirDOQ] — opis] - 최댓값 : 3\n- 냉기 1당, 속도 1 감소\n- 스킬 종료 시 수치가 3이면, 우울 피해 20과 정신력 피해 20을 받고, 이번 턴과 다음 턴에 빙결 1 얻음 모든 효과 발동 후 냉기 소멸\n- 턴 종료 시 이번 턴에 마지막 기사를 공격하지 않았으면, 소멸
   źródło: Bufs-pilgrimage.json :: dataList[id=ColdAirDOQ].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Lose 1 Speed for every Cold Stack\n- If this unit has 3 Stacks after Skill End: take 20 Gloom damage and 20 SP damage; then, gain 1 Frozen this turn and next turn.\n- Cold Stack expires after all effects are activated\n- Turn End: if this unit did not attack The Last Knight, expires
   PL: - Maks. wartość: 3\n- Za każdy punkt Mrozu szybkość -1\n- Jeśli po umiejętności wartość wynosi 3, otrzymuje 20 pkt obrażeń od Przygnębienia i 20 pkt obrażeń Poczytalności, zyskuje Zamrożenie 1 w tej i następnej turze, a po wszystkich efektach Mróz znika\n- Znika na koniec tury, jeśli w tej turze nie zaatakowano Ostatniego Rycerza
501. [Status [FreezingDOQ] — nazwa] 빙결
   źródło: Bufs-pilgrimage.json :: dataList[id=FreezingDOQ].name
   kontekst: identyfikator statusu w tekstach: `[FreezingDOQ]`
   limit: do 40 znaków
   EN: Frozen
   PL: Zamrożenie
502. [Status [FreezingDOQ] — opis] - 특수 냉기\n- 이번 턴동안 행동할 수 없음\n- 체력이 1이 될 시 일부 스킬 발동을 무효화함
   źródło: Bufs-pilgrimage.json :: dataList[id=FreezingDOQ].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Cold\n- Cannot act for this turn\n- Certain Skill activations become nullified at 1 HP
   PL: - Specjalny Mróz\n- W tej turze nie może działać\n- Gdy HP spadnie do 1, unieważnia aktywację części umiejętności
503. [Status [BloodborneDOQ] — nazwa] 기사의 피와 뼈
   źródło: Bufs-pilgrimage.json :: dataList[id=BloodborneDOQ].name
   kontekst: identyfikator statusu w tekstach: `[BloodborneDOQ]`
   limit: do 40 znaków
   EN: The Knight's Corpus
   PL: Krew i Kości Rycerza
504. [Status [BloodborneDOQ] — opis] 받는 피해량 +80%
   źródło: Bufs-pilgrimage.json :: dataList[id=BloodborneDOQ].desc
   limit: do 120 znaków
   EN: Take +80% damage
   PL: Otrzymywane obrażenia +80%
505. [Status [WeakenDOQ] — nazwa] 재난과 시련
   źródło: Bufs-pilgrimage.json :: dataList[id=WeakenDOQ].name
   kontekst: identyfikator statusu w tekstach: `[WeakenDOQ]`
   limit: do 40 znaków
   EN: Misery and Calamity
   PL: Klęski i Próby
506. [Status [WeakenDOQ] — opis] - 공격 레벨 ?? 감소\n- 방어 레벨 ?? 감소
   źródło: Bufs-pilgrimage.json :: dataList[id=WeakenDOQ].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Offense Level -??\n- Defense Level -??
   PL: - Poziom ataku -??\n- Poziom obrony -??
507. [Status [DOQ_LowMorale] — nazwa] 군체 의식
   źródło: Bufs-pilgrimage.json :: dataList[id=DOQ_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[DOQ_LowMorale]`
   limit: do 40 znaków
   EN: Hive Mind
   PL: Świadomość Kolonii
508. [Status [DOQ_LowMorale] — opis] 모든 내성이 보통 상태가 됨
   źródło: Bufs-pilgrimage.json :: dataList[id=DOQ_LowMorale].desc
   limit: do 120 znaków
   EN: All Resistances change to 'Normal'
   PL: Wszystkie odporności zmieniają się na Normę
509. [Status [DOQ_LowMorale] — podsumowanie] 모든 내성이 보통 상태가 됨
   źródło: Bufs-pilgrimage.json :: dataList[id=DOQ_LowMorale].summary
   (powtórzenie elementu 508 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
510. [Status [DOQ_Panic] — nazwa] 군체 의식
   źródło: Bufs-pilgrimage.json :: dataList[id=DOQ_Panic].name
   kontekst: identyfikator statusu w tekstach: `[DOQ_Panic]`
   (powtórzenie elementu 507 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
511. [Status [DOQ_Panic] — opis] 모든 내성이 보통 상태가 됨\n스킬로 받는 화상, 출혈, 진동, 파열의 위력을 2배로 받음
   źródło: Bufs-pilgrimage.json :: dataList[id=DOQ_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All Resistances change to 'Normal'\nDouble the amount of Burn, Bleed, Tremor, and Rupture Potency gained due to Skill effects
   PL: Wszystkie odporności zmieniają się na Normę\nMoc Oparzenia, Krwawienia, Drżenia i Rozerwania z umiejętności x2
512. [Status [DOQ_Panic] — podsumowanie] 모든 내성이 보통 상태가 됨\n스킬로 받는 화상, 출혈, 진동, 파열의 위력을 2배로 받음
   źródło: Bufs-pilgrimage.json :: dataList[id=DOQ_Panic].summary
   (powtórzenie elementu 511 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
513. [Status [CallOfSea_LowMorale] — nazwa] 동족의 부름
   źródło: Bufs-pilgrimage.json :: dataList[id=CallOfSea_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[CallOfSea_LowMorale]`
   limit: do 40 znaków
   EN: Call of the Bloodkin
   PL: Zew Pobratymców
514. [Status [CallOfSea_LowMorale] — opis] 턴 종료시 자신의 체력을 최대 체력의 3% 소모하여 자신을 포함한 모든 아군에게 다음 턴에 공격 위력 증가 1, 취약 1 부여
   źródło: Bufs-pilgrimage.json :: dataList[id=CallOfSea_LowMorale].desc
   limit: do 150 znaków
   EN: Turn End: consume 3% HP to apply 1 Attack Power Up and 1 Fragile to all allies, including this unit, next turn
   PL: Na koniec tury traci HP równe 3% maks. HP i nakłada na następną turę na wszystkich sojuszników (i siebie): Wzrost Mocy Ataku 1, Podatność 1
515. [Status [CallOfSea_LowMorale] — podsumowanie] 체력을 소모하여 아군에게 공격 위력 증가, 취약 부여
   źródło: Bufs-pilgrimage.json :: dataList[id=CallOfSea_LowMorale].summary
   limit: do 120 znaków
   EN: Consume HP to apply Attack Power Up and Fragile to allies
   PL: Zużywa HP, by dać sojusznikom Wzrost Mocy Ataku i Podatność
516. [Status [CallOfSea_Panic] — nazwa] 동족의 부름
   źródło: Bufs-pilgrimage.json :: dataList[id=CallOfSea_Panic].name
   kontekst: identyfikator statusu w tekstach: `[CallOfSea_Panic]`
   (powtórzenie elementu 513 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
517. [Status [CallOfSea_Panic] — opis] 턴 종료시 자신의 체력을 최대 체력의 5% 소모하여 취약 1을 얻고 자신을 포함한 모든 아군에게 다음 턴에 공격 위력 증가 1, 취약 1 부여
   źródło: Bufs-pilgrimage.json :: dataList[id=CallOfSea_Panic].desc
   limit: do 170 znaków
   EN: Turn End: consume 5% HP and gain 1 Fragile to apply 1 Attack Power Up and 1 Fragile to all allies, including this unit, next turn
   PL: Na koniec tury traci 5% maks. HP, zyskuje Podatność 1 i nakłada na następną turę na sojuszników (i siebie): Wzrost Mocy Ataku 1, Podatność 1
518. [Status [CallOfSea_Panic] — podsumowanie] 체력을 소모하여 아군에게 공격 위력 증가, 취약 부여
   źródło: Bufs-pilgrimage.json :: dataList[id=CallOfSea_Panic].summary
   (powtórzenie elementu 515 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
519. [Status [BitOfEmotion] — nazwa] 감정 공유
   źródło: Bufs-pilgrimage.json :: dataList[id=BitOfEmotion].name
   kontekst: identyfikator statusu w tekstach: `[BitOfEmotion]`
   limit: do 40 znaków
   EN: Emotional Connection
   PL: Dzielenie Emocji
520. [Status [BitOfEmotion] — opis] - 적에게 공격 적중 시, (50/스킬의 코인 수)% 확률로 사용한 스킬 속성의 E.G.O 자원 1개 얻음\n- 아군의 스킬 공격 종료 시 적이 사망했다면, 가장 적게 보유한 무작위 E.G.O 자원 2개 얻음\n- 이번 전투에서 다음 E.G.O 스킬 사용 시, 소모한 자원을 종류 별로 1개씩 획득 (오버클록 시, 2개씩 획득)\n· 영작오 홍루\n· 명령 : 용해 파우스트\n· 눈부시지 않은 영광 그레고르\n· 파도의 만가 이스마엘
   źródło: Bufs-pilgrimage.json :: dataList[id=BitOfEmotion].desc
   limit: do 590 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Hit against enemies: (50 / # of Coins)% chance to gain 1 E.G.O resource corresponding to the used Skill's Affinity\n- When an enemy dies after an allied unit's Skill attack ends, gain 2 least-owned E.G.O Resources\n- In an Encounter, gain 1 E.G.O resource of each Affinity consumed when using the following E.G.O Skills (2 of each when using Overclocked Skills)\n· To Remain Oneself Hong Lu\n· Command : Meltdown Faust\n· Unbrilliant Glory Gregor\n· Tidal Elegy Ishmael
   PL: - Przy trafieniu wroga (50/liczba monet umiejętności)% szans na 1 zasób E.G.O typu użytej umiejętności\n- Jeśli po umiejętności ataku sojusznika wróg ginie, zyskuje 2 losowe zasoby E.G.O z najmniej zgromadzonych\n- Przy następnym użyciu umiejętności E.G.O w tej walce odzyskuje po 1 zużytym zasobie każdego typu (przy Overclocku po 2)\n· Wolę Być Sobą Hong Lu\n· Rozkaz: Stopienie Faust\n· Nieolśniewająca Chwała Gregor\n· Elegia Fal Ishmael
521. [Status [BitOfEmotion] — podsumowanie] 공격이 적중하거나 적 사망 시, E.G.O 자원 얻음\n특정 E.G.O 스킬 사용 시, E.G.O 자원 얻음
   źródło: Bufs-pilgrimage.json :: dataList[id=BitOfEmotion].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On Hit, or on enemyt death, gain E.G.O Resources\nWhen using certain E.G.O Skills, gain E.G.O Resources
   PL: Trafienie lub śmierć wroga daje zasoby E.G.O\nOkreślone umiejętności E.G.O dają zasoby E.G.O
522. [Status [WildernessSurvivalModule] — nazwa] 조력자 - 야외 생존 유닛
   źródło: Bufs-pilgrimage.json :: dataList[id=WildernessSurvivalModule].name
   kontekst: identyfikator statusu w tekstach: `[WildernessSurvivalModule]`
   limit: do 60 znaków
   EN: Little Handy - Wilderness Survival Module
   PL: Pomocnik - moduł przetrwania w terenie
523. [Status [WildernessSurvivalModule] — opis] - 최대 체력이 20% 증가하고 스킬, 패시브, 버프 효과로 회복하는 체력 회복량이 40%만큼 증가
   źródło: Bufs-pilgrimage.json :: dataList[id=WildernessSurvivalModule].desc
   limit: do 120 znaków
   EN: - Max HP +20%. Heal +40% more from Skills, Passives, and buff effects
   PL: - Maks. HP +20%, HP odzyskiwane z umiejętności, pasywek i wzmocnień +40%
524. [Status [WildernessSurvivalModule] — podsumowanie] 최대 체력과 체력 회복량이 증가
   źródło: Bufs-pilgrimage.json :: dataList[id=WildernessSurvivalModule].summary
   limit: do 120 znaków
   EN: Gain max HP and heal more
   PL: Większe maks. HP i odzyskiwanie HP
525. [Status [HousekeepingAssistantModule] — nazwa] 조력자 - 가사 보조 모듈
   źródło: Bufs-pilgrimage.json :: dataList[id=HousekeepingAssistantModule].name
   kontekst: identyfikator statusu w tekstach: `[HousekeepingAssistantModule]`
   limit: do 60 znaków
   EN: Little Handy - Housekeeping Assistant Module
   PL: Pomocnik - Moduł Pomocy Domowej
526. [Status [HousekeepingAssistantModule] — opis] - 성도의 손 사용 시, 다음 턴에 1회 추가로 발동\n- 턴 시작 시, 이번 전투 동안 성도의 손으로 명흔을 제거한 횟수만큼 공격 레벨 증가, 방어 레벨 증가 얻음 (각각 최대 4)
   źródło: Bufs-pilgrimage.json :: dataList[id=HousekeepingAssistantModule].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When activating the Hand of the Saint, it activates again once next turn\n- Turn Start: gain Offense Level Up and Defense Level Up equal to the number of times Nethersea Brand was removed by using the Hand of the Saint during this Encounter (max 4 each)
   PL: - Po użyciu Dłoni Świętego w następnej turze aktywuje się ona jeszcze 1 raz\n- Na początku tury zyskuje Wzrost Poziomu Ataku i Obrony o liczbę usunięć Piętna Otchłani Dłonią Świętego w tej walce (maks. po 4)
527. [Status [HousekeepingAssistantModule] — podsumowanie] 성도의 손 사용 시, 다음 턴에 1회 추가 발동\n명흔 제거한 횟수만큼 공격 레벨 증가, 방어 레벨 증가 얻음
   źródło: Bufs-pilgrimage.json :: dataList[id=HousekeepingAssistantModule].summary
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When activating the Hand of the Saint, it activates again once next turn\nTurn Start: gain Offense Level Up and Defense Level Up equal to the number of times Nethersea Brand was removed
   PL: Dłoń Świętego działa jeszcze raz w następnej turze\nZyskuje Wzrost Poziomu Ataku i Obrony za usunięte Piętno Otchłani
528. [Status [IncrementalMotionFirmware] — nazwa] 조력자 - 운동 증량 펌웨어
   źródło: Bufs-pilgrimage.json :: dataList[id=IncrementalMotionFirmware].name
   kontekst: identyfikator statusu w tekstach: `[IncrementalMotionFirmware]`
   limit: do 60 znaków
   EN: Little Handy - Incremental Motion Firmware
   PL: Pomocnik - Firmware Zwiększający Ruchliwość
529. [Status [IncrementalMotionFirmware] — opis] - 모든 아군의 제일 앞에 있는 흐트러짐 선을 하나 제거\n- 흐트러질 경우, 1회에 한하여 다음 턴 시작 시 흐트러짐 상태에서 즉시 해제
   źródło: Bufs-pilgrimage.json :: dataList[id=IncrementalMotionFirmware].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Remove 1 highest Stagger threshold from every allied unit\n- When Staggered, immediately recover from Stagger at the start of the next turn (once)
   PL: - Usuwa jeden próg przełamania z przodu u wszystkich sojuszników\n- Po przełamaniu 1 raz natychmiast wychodzi z przełamania na początku następnej tury
530. [Status [IncrementalMotionFirmware] — podsumowanie] 흐트러짐 선 하나 제거\n흐트러질 시, 다음 턴에 흐트러짐 상태에서 즉시 해제
   źródło: Bufs-pilgrimage.json :: dataList[id=IncrementalMotionFirmware].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Remove one Stagger Threshold\nWhen Staggered, immediately recover next turn
   PL: Usuwa próg przełamania\nPrzełamanie mija w następnej turze
531. [Status [MiniDecontaminationKit] — nazwa] 조력자 - 얼룩 제거 세트
   źródło: Bufs-pilgrimage.json :: dataList[id=MiniDecontaminationKit].name
   kontekst: identyfikator statusu w tekstach: `[MiniDecontaminationKit]`
   limit: do 60 znaków
   EN: Little Handy - Mini Decontamination Kit
   PL: Pomocnik - zestaw do usuwania plam
532. [Status [MiniDecontaminationKit] — opis] - 명흔이 아군에게 더 이상 피해를 입히지 않고 신경 손상을 부여하지 않음
   źródło: Bufs-pilgrimage.json :: dataList[id=MiniDecontaminationKit].desc
   limit: do 120 znaków
   EN: - Nethersea Brand no longer inflicts Nervous Impairment or deals damage to allies
   PL: - Piętno Otchłani nie zadaje sojusznikom obrażeń ani nie nakłada Uszkodzenia nerwów
533. [Status [MiniDecontaminationKit] — podsumowanie] 명흔이 아군에게 더 이상 피해를 입히지 않고 신경 손상을 부여하지 않음
   źródło: Bufs-pilgrimage.json :: dataList[id=MiniDecontaminationKit].summary
   limit: do 120 znaków
   EN: Nethersea Brand no longer inflicts Nervous Impairment or deals damage to allies
   PL: Piętno Otchłani nie zadaje sojusznikom obrażeń ani nie nakłada Uszkodzenia nerwów
534. [Status [ExternalUpgradeModule] — nazwa] 조력자 - 외장 강화 장치
   źródło: Bufs-pilgrimage.json :: dataList[id=ExternalUpgradeModule].name
   kontekst: identyfikator statusu w tekstach: `[ExternalUpgradeModule]`
   limit: do 60 znaków
   EN: Little Handy - External Upgrade Module
   PL: Pomocnik - Zewnętrzny Moduł Wzmacniający
535. [Status [ExternalUpgradeModule] — opis] - 효과 획득 이후 3턴 동안 턴 시작 시 위력 증가 2, 피해량 증가 2 얻음 (대기 해제된 인격은 대기 해제된 턴부터 적용)
   źródło: Bufs-pilgrimage.json :: dataList[id=ExternalUpgradeModule].desc
   limit: do 210 znaków
   EN: - For 3 turns after gaining this effect: gain 2 Power Up and 2 Damage Up at the start of each turn (Substituting units earn it in the turn they Substitute in)
   PL: - Przez 3 tury po zyskaniu, na początku tury zyskuje Wzrost Mocy 2, Wzrost Obrażeń 2 (Tożsamości z rezerwy: od tury wejścia)
536. [Status [ExternalUpgradeModule] — podsumowanie] 효과 획득 후 3턴 동안 위력 증가, 피해량 증가 얻음
   źródło: Bufs-pilgrimage.json :: dataList[id=ExternalUpgradeModule].summary
   limit: do 120 znaków
   EN: For 3 turns after gaining this effect: gain Power Up and Damage Up
   PL: Przez 3 tury zyskuje Wzrost Mocy i Obrażeń
537. [Status [DesireToSave_LowMorale] — nazwa] 선의의 마음
   źródło: Bufs-pilgrimage.json :: dataList[id=DesireToSave_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[DesireToSave_LowMorale]`
   limit: do 40 znaków
   EN: Heart of Compassion
   PL: Serce Dobrej Woli
538. [Status [DesireToSave_LowMorale] — opis] - 가하는 피해량이 (대상이 보유한 신경 손상/2)%만큼 증가 (최대 15%)\n턴 시작 시, 피해량 증가 1, 취약 2 얻음
   źródło: Bufs-pilgrimage.json :: dataList[id=DesireToSave_LowMorale].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +(Nervous Impairment on target / 2)% damage (max 15%)\n- Turn Start: gain 1 Damage Up and 2 Fragile
   PL: - Zadawane obrażenia +(Uszkodzenie nerwów celu/2)% (maks. 15%)\nNa początku tury zyskuje Wzrost Obrażeń 1, Podatność 2
539. [Status [DesireToSave_LowMorale] — podsumowanie] 대상의 신경 손상에 비례하여 피해량 증가
   źródło: Bufs-pilgrimage.json :: dataList[id=DesireToSave_LowMorale].summary
   limit: do 120 znaków
   EN: Deal more damage based on Nervous Impairment on target
   PL: Obrażenia rosną z Uszkodzeniem nerwów celu
540. [Status [DesireToSave_Panic] — nazwa] 선의의 마음
   źródło: Bufs-pilgrimage.json :: dataList[id=DesireToSave_Panic].name
   kontekst: identyfikator statusu w tekstach: `[DesireToSave_Panic]`
   (powtórzenie elementu 537 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
541. [Status [DesireToSave_Panic] — opis] - 가하는 피해량이 (대상이 보유한 신경 손상)%만큼 증가 (최대 30%)\n- 턴 시작 시, 피해량 증가 2, 취약 3 얻음
   źródło: Bufs-pilgrimage.json :: dataList[id=DesireToSave_Panic].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +(Nervous Impairment on target)% damage (max 30%)\n- Turn Start: gain 2 Damage Up and 3 Fragile
   PL: - Zadawane obrażenia +(Uszkodzenie nerwów celu)% (maks. 30%)\n- Na początku tury zyskuje Wzrost Obrażeń 2, Podatność 3
542. [Status [DesireToSave_Panic] — podsumowanie] 대상의 신경 손상에 비례하여 피해량 증가
   źródło: Bufs-pilgrimage.json :: dataList[id=DesireToSave_Panic].summary
   (powtórzenie elementu 539 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs-tkt-re
- plik gry: `Bufs-tkt-re.json`

543. [Status [AccumulatedPastSinner] — nazwa] 축적된 과거
   źródło: Bufs-tkt-re.json :: dataList[id=AccumulatedPastSinner].name
   kontekst: identyfikator statusu w tekstach: `[AccumulatedPastSinner]`
   limit: do 40 znaków
   EN: Accumulated Past
   PL: Nagromadzona Przeszłość
544. [Status [AccumulatedPastSinner] — opis] - 최대값 : 12\n- 턴 시작시 수치 3 당, 합 위력 증가 1, 공격 레벨 증가 1 얻음
   źródło: Bufs-tkt-re.json :: dataList[id=AccumulatedPastSinner].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 12\n- Turn Start: gain 1 Clash Power Up and 1 Offense Level Up for every 3 Stack
   PL: - Maks. wartość: 12\n- Na początku tury za każde 3 punkty wartości zyskuje Wzrost Siły Starcia 1, Wzrost Poziomu Ataku 1
545. [Status [OutisNoHat] — nazwa] 강력 징수 집행
   źródło: Bufs-tkt-re.json :: dataList[id=OutisNoHat].name
   kontekst: identyfikator statusu w tekstach: `[OutisNoHat]`
   limit: do 40 znaków
   EN: Violent Collections
   PL: Egzekucja Poboru Siłowego
546. [Status [OutisNoHat] — opis] - 자신에게 신속이 있을 때, 자신의 기본 스킬로 얻는 자신의 진동 횟수 +1\n- 자신의 속도가 대상보다 빠르면, 피해량 (대상과의 속도 차이 x 3)% (최대 15%)
   źródło: Bufs-tkt-re.json :: dataList[id=OutisNoHat].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If this unit has Haste, gain +1 more Tremor Count from its Base Skills\n- If this unit's Speed is faster than the target's, deal +(Speed difference x 3)% damage (max 15%)
   PL: - Mając Przyspieszenie, podstawowe umiejętności dają sobie licznik Drżenia +1\n- Przy szybkości większej niż u celu obrażenia +(różnica szybkości x 3)% (maks. 15%)

## Statusy i efekty bojowe — Bufs-tkt
- plik gry: `Bufs-tkt.json`

547. [Status [FusionVibration] — nazwa] 진폭 얽힘
   źródło: Bufs-tkt.json :: dataList[id=FusionVibration].name
   kontekst: identyfikator statusu w tekstach: `[FusionVibration]`
   limit: do 40 znaków
   EN: Amplitude Entanglement
   PL: Splątanie Amplitud
548. [Status [FusionVibration] — opis] - 얽힘시키는 진동 효과와 대상의 진동 계열을 진동 - 중첩으로 합침.\n- 얽힘 시 기존 진동의 위력, 횟수가 유지됨.\n- 진동 - 중첩에 진폭 변환 발동 시 변환시키려는 진동 효과가 얽힘으로 적용됨.\n- 턴 종료시, 진동으로 변환됨
   źródło: Bufs-tkt.json :: dataList[id=FusionVibration].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Fuses the effects of the Tremor type added by Amplitude Entanglement and the Tremor type currently on target together under Tremor - Superposition.\n- Potency and Count values do not change over Entanglement.\n- When triggering Amplitude Conversion on Tremor - Superposition, it activates as Amplitude Entanglement instead.\n- Turn End: converted into base Tremor.
   PL: - Splatany efekt Drżenia i Drżenia celu łączą się w Drżenie - Nakładanie.\n- Przy splątaniu moc i licznik dotychczasowego Drżenia zostają.\n- Przekształcenie Amplitudy na Drżeniu - Nakładaniu dodaje nowe Drżenie przez splątanie.\n- Na koniec tury zmienia się w Drżenie
549. [Status [VibrationNesting] — nazwa] 진동 - 중첩
   źródło: Bufs-tkt.json :: dataList[id=VibrationNesting].name
   kontekst: identyfikator statusu w tekstach: `[VibrationNesting]`
   limit: do 40 znaków
   EN: Tremor - Superposition
   PL: Drżenie - Nakładanie
550. [Status [VibrationNesting] — opis] - 진폭 얽힘을 통해 얻을 수 얻을 수 있음.\n- 진폭 변환시 진동 - 중첩에 해당 특수 진동이 추가됨.
   źródło: Bufs-tkt.json :: dataList[id=VibrationNesting].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gained through Amplitude Entanglement\n- When triggering Amplitude Conversion, add the effects of the resulting Tremor type to the list of active Tremor effects under Tremor - Superposition.
   PL: - Można je uzyskać przez Splątanie Amplitud.\n- Przy Przekształceniu Amplitudy Drżenie - Nakładanie przyjmuje dany specjalny rodzaj Drżenia.
551. [Status [VibrationDistribution] — nazwa] 진동 - 분배
   źródło: Bufs-tkt.json :: dataList[id=VibrationDistribution].name
   kontekst: identyfikator statusu w tekstach: `[VibrationDistribution]`
   limit: do 40 znaków
   EN: Tremor - Distribution
   PL: Drżenie - Rozdział
552. [Status [VibrationDistribution] — opis] - 턴 종료 시 (아군 전체의 진동 횟수의 합 / 살아있는 아군 수)만큼 다음 턴에 공격 레벨 증가를 얻음 (최대 5)\n- {1}턴 동안 진동 폭발 스킬로 피격 시, {0}만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-tkt.json :: dataList[id=VibrationDistribution].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: {1}, {0}, \n
   EN: - Turn End: Gain ((sum of all allies' Tremor Count) / (# of surviving allies)) Offense Level Up next turn (max 5)\n- For {1} turns, when hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by {0}\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Na koniec tury zyskuje na następną turę Wzrost Poziomu Ataku (suma liczników Drżenia sojuszników / żywi sojusznicy) (maks. 5)\n- Po przyjęciu ciosu umiejętnością z Wybuchem Drżenia otrzymuje {0} pkt obrażeń przełamania. Pozostałe tury: {1}\n- Na koniec tury licznik -1\n- (działają na to efekty zmieniające moc i licznik Drżenia)
553. [Status [TcorpSpecialInvestigator] — nazwa] T사 특별 수사관 배지
   źródło: Bufs-tkt.json :: dataList[id=TcorpSpecialInvestigator].name
   kontekst: identyfikator statusu w tekstach: `[TcorpSpecialInvestigator]`
   limit: do 50 znaków
   EN: T Corp. Special Investigator Badge
   PL: Odznaka Specjalnego Śledczego T Corp.
554. [Status [TcorpSpecialInvestigator] — opis] - 체력이 0이 될 때, 체력이 1 미만으로 감소하지 않고, 전체 체력의 80%만큼 즉시 회복. 흐트러짐 상태 해제 (전투당 1회 발동)\n- 버프 효과 발동 시 다음 턴부터 5턴 동안 턴 시작 시 공격 위력 증가 2 얻음.
   źródło: Bufs-tkt.json :: dataList[id=TcorpSpecialInvestigator].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: -When this unit takes lethal damage, their HP does not drop below 1, instantly heals 80% of their max HP, and recovers from Stagger. (Once per Encounter)\n- When this buff effect activates, starting next turn, this unit gains 2 Attack Power Up at every Turn Start for 5 turns.
   PL: - Gdy HP spadłoby do 0, nie spada poniżej 1, natychmiast odzyskuje 80% HP i wychodzi z przełamania (1 raz na walkę)\n- Po aktywacji przez 5 tur od następnej na początku tury zyskuje Wzrost Mocy Ataku 2.
555. [Status [VibrationChain] — nazwa] 진동 - 사슬
   źródło: Bufs-tkt.json :: dataList[id=VibrationChain].name
   kontekst: identyfikator statusu w tekstach: `[VibrationChain]`
   limit: do 40 znaków
   EN: Tremor - Chain
   PL: Drżenie - Łańcuch
556. [Status [VibrationChain] — opis] - 진동 위력 10 당 합 위력 1 감소 (최대 3)\n- {1}턴 동안 진동 폭발 스킬로 피격 시 {0}만큼 흐트러짐 손상\n- 턴 종료 후 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: Bufs-tkt.json :: dataList[id=VibrationChain].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: {1}, {0}, \n
   EN: - Lose 1 Clash Power for every 10 Tremor Potency on self (max 3)\n- For {1} Turns: When Hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by {0}.\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Za każde 10 punktów mocy Drżenia siła starcia -1 (maks. 3)\n- Po przyjęciu ciosu umiejętnością z Wybuchem Drżenia otrzymuje {0} pkt obrażeń przełamania. Pozostałe tury: {1}\n- Na koniec tury licznik -1\n- (działają na to efekty zmieniające moc i licznik Drżenia)
557. [Status [VibrationChain] — podsumowanie] 진동 위력 10 당 합 위력 1 감소\n{0}만큼 흐트러짐 손상
   źródło: Bufs-tkt.json :: dataList[id=VibrationChain].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: Lose 1 Clash Power for every 10 Tremor Potency on self\nRaise Stagger Threshold by {0}
   PL: Siła starcia -1 za każde 10 punktów mocy Drżenia\nObrażenia przełamania: {0}
558. [Status [TimeRentalTwo] — nazwa] T사의 시간 대여
   źródło: Bufs-tkt.json :: dataList[id=TimeRentalTwo].name
   kontekst: identyfikator statusu w tekstach: `[TimeRentalTwo]`
   limit: do 40 znaków
   EN: T Corp. Borrowed Time
   PL: Pożyczony Czas T Corp.
559. [Status [TimeRentalTwo] — opis] 턴 종료시\n-다음 턴에 신속, 합 위력 증가, 취약 {1} 만큼 얻음.\n- 횟수가 1이면, 턴 종료시 효과를 대신하여 다음 턴에 속박 {0} 얻음\n- 위력 1 증가, 횟수 1 감소\n- 가지고 있는 신속보다 속박이 많을 경우 시간 대여 해제, 흐트러짐 상태가 됨.
   źródło: Bufs-tkt.json :: dataList[id=TimeRentalTwo].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: {1}, {0}, \n
   EN: Turn End:\n- Gain {1} Haste, Clash Power Up, and Fragile next turn.\n- At 1 Count, gain {0} Bind next turn instead.\n- Gain 1 Stack and lose 1 Count\n- If this unit has more Bind than it has Haste, the Borrowed Time effect expires and this unit gets Staggered.
   PL: Na koniec tury:\n- Zyskuje na następną turę Przyspieszenie, Wzrost Siły Starcia i Podatność o wartości {1}.\n- Przy liczniku 1 zamiast tego zyskuje na następną turę Spętanie {0}.\n- Moc +1, licznik -1\n- Gdy Spętanie przewyższy Przyspieszenie, Pożyczony Czas znika i następuje przełamanie.
560. [Status [TimeAccumulation] — nazwa] 시간 누진
   źródło: Bufs-tkt.json :: dataList[id=TimeAccumulation].name
   kontekst: identyfikator statusu w tekstach: `[TimeAccumulation]`
   limit: do 40 znaków
   EN: Time Delay
   PL: Progresja Czasu
561. [Status [TimeAccumulation] — opis] 이 효과가 있는 동안 피해를 받지 않고 저장함.\n턴 종료 시 1 감소\n턴 종료 시 수치가 1이면, 저장한 피해의 2배만큼 나태 피해를 주고 효과 제거\n이 효과가 존재할 때, 추가로 얻거나 갱신되지 않음
   źródło: Bufs-tkt.json :: dataList[id=TimeAccumulation].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: As long as this effect is active, damage dealt against this unit is stored and not taken.\nTurn End: reduce value by 1\nTurn End: If there is only 1 value left of this effect, the effect expires after dealing (2 x stored damage) Sloth damage to this unit\nWhen this effect is active, its value cannot be gained or be refreshed.
   PL: Dopóki trwa ten efekt, nie otrzymuje obrażeń, lecz je gromadzi.\nNa koniec tury -1\nJeśli na koniec tury wartość wynosi 1, otrzymuje obrażenia od Lenistwa równe 2x zgromadzonych i efekt znika\nDopóki trwa, nie można go zyskać ani odnowić
562. [Status [ParryingResultDown] — nazwa] 합 위력 감소
   źródło: Bufs-tkt.json :: dataList[id=ParryingResultDown].name
   kontekst: identyfikator statusu w tekstach: `[ParryingResultDown]`
   limit: do 40 znaków
   EN: Clash Power Down
   PL: Spadek Siły Starcia
563. [Status [ParryingResultDown] — opis] 합 진행 시, 합 위력이 수치만큼 감소
   źródło: Bufs-tkt.json :: dataList[id=ParryingResultDown].desc
   limit: do 120 znaków
   EN: In a Clash, lose Clash Power equal to the value
   PL: W starciu siła starcia maleje o wartość efektu
564. [Status [ParryingResultUp] — nazwa] 합 위력 증가
   źródło: Bufs-tkt.json :: dataList[id=ParryingResultUp].name
   kontekst: identyfikator statusu w tekstach: `[ParryingResultUp]`
   limit: do 40 znaków
   EN: Clash Power Up
   PL: Wzrost Siły Starcia
565. [Status [ParryingResultUp] — opis] 합 진행 시, 합 위력이 수치만큼 증가
   źródło: Bufs-tkt.json :: dataList[id=ParryingResultUp].desc
   limit: do 120 znaków
   EN: In a Clash, gain Clash Power equal to the value
   PL: W starciu siła starcia rośnie o wartość efektu
566. [Status [ParryingResultUp] — podsumowanie] 합 진행 시, 합 위력이 수치만큼 증가
   źródło: Bufs-tkt.json :: dataList[id=ParryingResultUp].summary
   (powtórzenie elementu 565 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
567. [Status [LimitedTime] — nazwa] 빼앗은 시간
   źródło: Bufs-tkt.json :: dataList[id=LimitedTime].name
   kontekst: identyfikator statusu w tekstach: `[LimitedTime]`
   limit: do 40 znaków
   EN: Stolen Time
   PL: Odebrany Czas
568. [Status [LimitedTime] — opis] - 턴 시작 시 수치가 200 이상이면, ({0} - 200)/50만큼 공격 레벨 증가, 방어 레벨 증가를 얻음.\n- 턴 시작 시 수치가 200 미만이면, (200 - {0})/50 만큼 공격 레벨 감소, 방어 레벨 감소를 얻음.
   źródło: Bufs-tkt.json :: dataList[id=LimitedTime].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - Turn Start: At 200+ value, gain ({0}- 200)/50 Offense Level Up & Defense Level Up.\n- Turn Start: At less than 200 value, gain (200 - {0})/50 Offense Level Down & Defense Level Down.
   PL: - Jeśli na początku tury wartość wynosi co najmniej 200, zyskuje Wzrost Poziomu Ataku i Obrony ({0} - 200)/50.\n- Jeśli na początku tury wartość jest poniżej 200, zyskuje Spadek Poziomu Ataku i Obrony (200 - {0})/50.
569. [Status [OwnTime] — nazwa] 분담 시간
   źródło: Bufs-tkt.json :: dataList[id=OwnTime].name
   kontekst: identyfikator statusu w tekstach: `[OwnTime]`
   limit: do 40 znaków
   EN: Shared Time
   PL: Czas do Podziału
570. [Status [OwnTime] — opis] - 턴 시작 시 수치가 40 이상이면, ({0} - 40)/10 만큼 공격 레벨 증가, 방어 레벨 증가를 얻음.\n- 턴 시작 시 수치가 40 미만이면, (40 - {0})/10 만큼 공격 레벨 감소, 방어 레벨 감소를 얻음.
   źródło: Bufs-tkt.json :: dataList[id=OwnTime].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: {0}, \n
   EN: - Turn Start: At 40+ value, gain ({0}- 40)/10 Offense Level Up & Defense Level Up.\n- Turn Start: At less than 40 value, gain (40 - {0})/10 Offense Level Down & Defense Level Down.
   PL: - Jeśli na początku tury wartość wynosi co najmniej 40, zyskuje Wzrost Poziomu Ataku i Obrony ({0} - 40)/10.\n- Jeśli na początku tury wartość jest poniżej 40, zyskuje Spadek Poziomu Ataku i Obrony (40 - {0})/10.
571. [Status [EquitableDistribution] — nazwa] 시간 공동 분담 지출
   źródło: Bufs-tkt.json :: dataList[id=EquitableDistribution].name
   kontekst: identyfikator statusu w tekstach: `[EquitableDistribution]`
   limit: do 40 znaków
   EN: Joint Time Expenditure
   PL: Wspólne Wydatkowanie Czasu
572. [Status [EquitableDistribution] — opis] 분담 시간이 소모될 때, 모든 뇌가 공정하게 시간을 지출함.
   źródło: Bufs-tkt.json :: dataList[id=EquitableDistribution].desc
   limit: do 120 znaków
   EN: When spending Shared Time, the Brains spend an equal amount of time across the board.
   PL: Gdy zużywa się Czas do Podziału, wszystkie mózgi wydają czas sprawiedliwie.
573. [Status [UnfairDistribution] — nazwa] 내부 분열
   źródło: Bufs-tkt.json :: dataList[id=UnfairDistribution].name
   kontekst: identyfikator statusu w tekstach: `[UnfairDistribution]`
   limit: do 40 znaków
   EN: Infighting
   PL: Wewnętrzny Rozłam
574. [Status [UnfairDistribution] — opis] 분담 시간이 소모될 때 각 뇌가 내키는대로 시간을 지출함.\n턴 시작 시 남은 시간이 동일하지 않은 부위의 수만큼 모든 부위가 보호를 잃음.
   źródło: Bufs-tkt.json :: dataList[id=UnfairDistribution].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When spending Shared Time, the Brains no longer spend an equal amount of time across the board.\nTurn Start: all parts lose Protection equal to the number of Parts with different remaining Time values.
   PL: Gdy zużywa się Czas do Podziału, każdy mózg wydaje go wedle woli.\nNa początku tury wszystkie części tracą Ochronę za każdą część o innym pozostałym czasie.
575. [Status [TimeAcceleration] — nazwa] 시간 가속
   źródło: Bufs-tkt.json :: dataList[id=TimeAcceleration].name
   kontekst: identyfikator statusu w tekstach: `[TimeAcceleration]`
   limit: do 40 znaków
   EN: Time Acceleration
   PL: Przyspieszenie Czasu
576. [Status [TimeAcceleration] — opis] - 자신의 속도 5 증가\n- 자신의 스킬이 강화됨.\n- 취약 1을 얻고, 진동 폭발, 스킬, 코인 효과로 받는 흐트러짐 손상이 50% 증가함.
   źródło: Bufs-tkt.json :: dataList[id=TimeAcceleration].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 5 Speed\n- Enhances this unit's Skills.\n- Gain 1 Fragile; when Tremor Burst, Skill or Coin effect raises this unit's Stagger Threshold, it raises it by +50% more.
   PL: - Szybkość +5\n- Własne umiejętności zostają wzmocnione.\n- Zyskuje Podatność 1; obrażenia przełamania od Wybuchu Drżenia, umiejętności i monet +50%.
577. [Status [Yurodivy_LowMorale] — nazwa] 어긋난 단결
   źródło: Bufs-tkt.json :: dataList[id=Yurodivy_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Yurodivy_LowMorale]`
   limit: do 40 znaków
   EN: Broken Unity
   PL: Wykoślawiona Jedność
578. [Status [Yurodivy_LowMorale] — opis] - 사기 저하\n취약 1 얻음. 피격시, 자신의 진동 횟수 1 증가. (최대 3회)
   źródło: Bufs-tkt.json :: dataList[id=Yurodivy_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\nGain 1 Fragile. Gain 1 Tremor Count when hit. (3 times max)
   PL: - Niskie morale\nZyskuje Podatność 1. Po przyjęciu ciosu licznik Drżenia +1. (maks. 3 razy)
579. [Status [Yurodivy_Panic] — nazwa] 어긋난 단결
   źródło: Bufs-tkt.json :: dataList[id=Yurodivy_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Yurodivy_Panic]`
   (powtórzenie elementu 577 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
580. [Status [Yurodivy_Panic] — opis] - 패닉\n취약 2 얻음. 피격 시, 자신의 진동 횟수 2 증가. (최대 3회)
   źródło: Bufs-tkt.json :: dataList[id=Yurodivy_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\nGain 2 Fragile. Gain 2 Tremor Count when hit. (3 times max)
   PL: - Panika\nZyskuje Podatność 2. Po przyjęciu ciosu licznik Drżenia +2. (maks. 3 razy)
581. [Status [TimeKillerWatch] — nazwa] 시간 구제 대상
   źródło: Bufs-tkt.json :: dataList[id=TimeKillerWatch].name
   kontekst: identyfikator statusu w tekstach: `[TimeKillerWatch]`
   limit: do 40 znaków
   EN: Time Relief Entitlement
   PL: Kandydat do Czasowego Zbawienia
582. [Status [TimeKillerWatch] — opis] 시간 가속 상태동안 시간 살인마의 공격 대상이 됨.
   źródło: Bufs-tkt.json :: dataList[id=TimeKillerWatch].desc
   limit: do 120 znaków
   EN: Targeted by the Time Ripper while Time Acceleration is active.
   PL: W stanie Przyspieszenia Czasu staje się celem ataków Rozpruwacza Czasu.
583. [Status [UltraPrecisionTimeAcceleration] — nazwa] 초정밀 시간 가속
   źródło: Bufs-tkt.json :: dataList[id=UltraPrecisionTimeAcceleration].name
   kontekst: identyfikator statusu w tekstach: `[UltraPrecisionTimeAcceleration]`
   limit: do 50 znaków
   EN: Microprecision Time Acceleration
   PL: Superprecyzyjne Przyspieszenie Czasu
584. [Status [UltraPrecisionTimeAcceleration] — opis] 수치만큼 자신의 속도 최저 기본값과 최고 기본값이 증가\n진동 위력, 횟수를 부여하거나, 진동 폭발 효과를 보유한 스킬의 기본 위력 +(수치), 적에게 가하는 피해량 +(수치 X 10)%, 적에게 진동 폭발로 가하는 흐트러짐 손상 (수치 X 10)% 증가 (E.G.O 스킬 포함)\n턴 종료 시 1 감소\n수치가 1이면, 0이 되지 않고 스테이지동안 유지됨
   źródło: Bufs-tkt.json :: dataList[id=UltraPrecisionTimeAcceleration].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: This unit gains base Min and Max Speed by Stack\nSkills that inflict Tremor Potency, Count, or trigger Tremor Burst: gain Base Power +(Stack), deal +(Stack x 10)% damage against enemies, and when raising Stagger Thresholds via Tremor Burst, increase the amount raised by (Stack x 10)% (including E.G.O Skills)\nReduced by 1 at Turn End\nAt 1 Stack, the Stack does not drop below 0, and is maintained through the Encounter.
   PL: Min. i maks. bazowa szybkość rośnie o wartość efektu\nUmiejętności nakładające moc lub licznik Drżenia albo z Wybuchem Drżenia: moc bazowa +(wartość), zadawane obrażenia +(wartość x 10)%, obrażenia przełamania od Wybuchu Drżenia +(wartość x 10)% (także E.G.O)\nNa koniec tury -1\nPrzy wartości 1 nie spada do 0 i trwa do końca etapu

## Statusy i efekty bojowe — Bufs-twth
- plik gry: `Bufs-twth.json`

585. [Status [BearClawWound] — nazwa] 찢긴 색채 [루주]
   źródło: Bufs-twth.json :: dataList[id=BearClawWound].name
   kontekst: identyfikator statusu w tekstach: `[BearClawWound]`
   limit: do 40 znaków
   EN: Mauled Color [Rouge]
   PL: Rozdarta Barwa [Rouge]
586. [Status [BearClawWound] — opis] - 최댓값 : 9\n- 피격 시 수치 3당, 출혈 위력 1 얻음 (턴당 1회)\n- 턴 종료 시 다음 턴에 수치 4당 방어 레벨 감소 1 얻음 (최대 2)\n- 턴 종료 시 1 감소
   źródło: Bufs-twth.json :: dataList[id=BearClawWound].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 9\n- When hit, gain 1 Bleed Potency for every 3 Stack (once per turn)\n- Turn End: Gain 1 Defense Level Down next turn for every 4 Stack (max 2)\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 9\n- Po przyjęciu ciosu za każde 3 punkty wartości zyskuje Krwawienie 1 (1 raz na turę)\n- Na koniec tury za każde 4 punkty wartości zyskuje na następną turę Spadek Poziomu Obrony 1 (maks. 2)\n- Na koniec tury -1
587. [Status [BearClawWound] — tekst klimatyczny] ‘약지의 물감은 강화 문신과 재료가 같다는 말이 있죠. 한 번 새겨지면 색이 쉽게 빠지지 않고 지워지지 않으니까.’
   źródło: Bufs-twth.json :: dataList[id=BearClawWound].flavor
   limit: do 240 znaków
   EN: 'Some say that the Ring's paint is made from the same base material as Augmentation Tattoos—they are both nigh-indelible pigments that take considerable effort to erase, let alone bleach.'
   PL: ‘Mówią, że farby Serdecznego Palca to ten sam materiał co tatuaże wzmacniające. Raz wyryte, nie blakną łatwo i nie dają się usunąć.’
588. [Status [EagleClawWound] — nazwa] 찢긴 색채 [블뢰]
   źródło: Bufs-twth.json :: dataList[id=EagleClawWound].name
   kontekst: identyfikator statusu w tekstach: `[EagleClawWound]`
   limit: do 40 znaków
   EN: Mauled Color [Bleu]
   PL: Rozdarta Barwa [Bleu]
589. [Status [EagleClawWound] — opis] - 최댓값 : 9\n- 피격 시 수치 3당, 침잠 위력 1 얻음 (턴당 1회)\n- 턴 종료 시 수치가 5 이상이면, 정신력 5 감소\n- 턴 종료 시 1 감소
   źródło: Bufs-twth.json :: dataList[id=EagleClawWound].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 9\n- When hit, gain 1 Sinking Potency for every 3 Stack (once per turn)\n- Turn End: At 5+ Stack, lose 5 SP\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 9\n- Po przyjęciu ciosu za każde 3 punkty zyskuje Zatonięcie 1 (1 raz na turę)\n- Jeśli na koniec tury wartość to 5 lub więcej, Poczytalność -5\n- Na koniec tury -1
590. [Status [EagleClawWound] — tekst klimatyczny] ‘중지의 문신이 스스로 새겨 넣어 강화하는 것이라면, 약지의 문신은 대상에게 강제로 새겨 약화시키는 것일까?’
   źródło: Bufs-twth.json :: dataList[id=EagleClawWound].flavor
   limit: do 200 znaków
   EN: 'If the Middle uses their tattoos for self-augmentation, does that make the Ring's tattoos more brands that, when forcibly applied, weaken their enemies?'
   PL: ‘Jeśli tatuaże Środkowego Palca wyrywa się na sobie, by się wzmocnić, to czy tatuaże Serdecznego Palca wyrywa się innym przemocą, by ich osłabić?’
591. [Status [BoldBrushstrokes] — nazwa] 과감한 터치
   źródło: Bufs-twth.json :: dataList[id=BoldBrushstrokes].name
   kontekst: identyfikator statusu w tekstach: `[BoldBrushstrokes]`
   limit: do 40 znaków
   EN: Touche Hardie
   PL: Touche Hardie
592. [Status [BoldBrushstrokes] — opis] - 이 효과가 있는 동안 출혈과 침잠으로 인한 체력 피해와 정신력 피해를 2배로 받음\n- 턴 종료 시 1 감소\n- 최댓값 : 1
   źródło: Bufs-twth.json :: dataList[id=BoldBrushstrokes].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - While this unit has this effect, double the amount of HP and SP damage this unit takes from Bleed and Sinking\n- Turn End: Lose 1 Stack\n- Max Stack: 1
   PL: - Dopóki trwa ten efekt, obrażenia HP i Poczytalności od Krwawienia i Zatonięcia x2\n- Na koniec tury -1\n- Maks. wartość: 1
593. [Status [BoldBrushstrokes] — tekst klimatyczny] “늑대의 발톱과 스라소니의 발톱, 그리고 잘 보이지 않는 여러 거북이의 발톱으로 디테일을 챙기다니… 과감하군요.”
   źródło: Bufs-twth.json :: dataList[id=BoldBrushstrokes].flavor
   limit: do 160 znaków
   EN: "Wolven claws, lynx claws... and even those of turtles, so minuscule yet intricately arranged... What a bold expression."
   PL: “Dopracować detale pazurem wilka, pazurem rysia i ledwie widocznymi pazurami kilku żółwi… śmiałe.”
594. [Status [IntenseColors] — nazwa] 강렬한 색채
   źródło: Bufs-twth.json :: dataList[id=IntenseColors].name
   kontekst: identyfikator statusu w tekstach: `[IntenseColors]`
   limit: do 40 znaków
   EN: Palette Vibrante
   PL: Palette Vibrante
595. [Status [IntenseColors] — opis] - 약지 소속에게 받는 피해량 +(수치x5)%\n· 대상이 약지 야수파 소속이면 효과가 강화되어, 대신 피해량 +(수치x10)%\n- 전투 시작 시 (수치+1)만큼 출혈, 침잠 얻고 출혈 횟수, 침잠 횟수 증가\n- 전투 종료 시 이 효과가 소멸되고 찢긴 색채 [루주], 찢긴 색채 [블뢰] 수치가 절반으로 감소 (소수점 버림)\n- 최댓값 : 4
   źródło: Bufs-twth.json :: dataList[id=IntenseColors].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take +(Stack x 5)% damage from The Ring-faction units\n· If the attacker is in The Ring School of Fauvism faction, take +(Stack x 10)% damage instead\n- Combat Start: Gain (Stack +1) Bleed, Sinking, Bleed Count, and Sinking Count\n- Combat End: This effect expires. Halve Mauled Color [Rouge] and Mauled Color [Bleu] Stacks on this unit (rounded down)\n- Max Stack: 4
   PL: - Obrażenia otrzymywane od członków Serdecznego Palca +(wartość x 5)%\n· jeśli cel należy do fowizmu Serdecznego Palca, efekt silniejszy: zamiast tego +(wartość x 10)%\n- Na początku walki zyskuje Krwawienie i Zatonięcie (wartość + 1) oraz licznik Krwawienia i Zatonięcia\n- Na koniec walki efekt znika, a Rozdarta Barwa [Rouge] i [Bleu] maleją o połowę (w dół)\n- Maks. wartość: 4
596. [Status [FaubismWolfMask] — nazwa] 야수파 - 마스크 드 루
   źródło: Bufs-twth.json :: dataList[id=FaubismWolfMask].name
   kontekst: identyfikator statusu w tekstach: `[FaubismWolfMask]`
   limit: do 40 znaków
   EN: Le Fauvisme - Masque de Loup
   PL: Fowizm - Masque De Loup
597. [Status [FaubismWolfMask] — opis] - 속도 최솟값, 최댓값 +1\n- 스킬로 부여하는 출혈, 침잠 위력 부여량 +1\n- 적중 전 대상에게 침잠이 없으면, 대상의 침잠 횟수 2 증가 (턴당 수감자별 1회)\n- 피격 직전 대상에게 출혈이 없으면, 대상의 출혈 횟수 2 증가 (턴당 수감자별 1회)
   źródło: Bufs-twth.json :: dataList[id=FaubismWolfMask].desc
   limit: do 360 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Min & Max Speed +1\n- Inflict +1 more Bleed and Sinking Potency with Skills\n- Before hitting, if target does not have Sinking, inflict +2 Sinking Count (once per Sinner per turn)\n- Before Getting Hit, if target does not have Bleed, inflict +2 Bleed Count (once per Sinner per turn)
   PL: - Min. i maks. szybkość +1\n- Moc Krwawienia i Zatonięcia nakładana umiejętnościami +1\n- Jeśli przed trafieniem cel nie ma Zatonięcia, licznik Zatonięcia celu +2 (1 raz na turę na Grzesznika)\n- Jeśli tuż przed przyjęciem ciosu cel nie ma Krwawienia, licznik Krwawienia celu +2 (1 raz na turę na Grzesznika)
598. [Status [FaubismWolfMask] — tekst klimatyczny] “흑수, R사 혹은 다른 짐승을 이용한 무언가들과 야수파가 무엇이 다른가 싶을 수 있죠.”\n\n“흑수가 짐승을 몸에 박아 넣은 것이라면, 야수파는 덧씌워 입는 작품으로 표현해내는 것.”
   źródło: Bufs-twth.json :: dataList[id=FaubismWolfMask].flavor
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: "One might ask: What even distinguishes les Fauves from factions such as Heishous, R Corp. Packs, and more that incorporate beasts into their identities?"\n\n"A reasonable query, of that there is no doubt; to that I say we are distinguished by the transcendence of beastliness into artistic costumery, while the Heishous have mindlessly jammed it into their anatomies, disregarding their aesthetic qualities."
   PL: “Można by spytać, czym fowizm różni się od Heishou, R Corp. czy innych rzeczy korzystających z bestii.”\n\n“Heishou to bestia wbita w ciało, a fowizm wyraża ją jako dzieło, które się na siebie nakłada.”
599. [Status [FaubismWolfMaskBlooded] — nazwa] 야수파 - 마스크 드 루 앙상글랑테
   źródło: Bufs-twth.json :: dataList[id=FaubismWolfMaskBlooded].name
   kontekst: identyfikator statusu w tekstach: `[FaubismWolfMaskBlooded]`
   limit: do 60 znaków
   EN: Le Fauvisme - Masque de Loup Ensanglanté
   PL: Fowizm - Masque de Loup Ensanglanté
600. [Status [FaubismWolfMaskBlooded] — opis] - 피해량 +20%, 모든 코인이 파괴 불가 코인으로 변경됨\n- 속도 최솟값, 최댓값 +1\n- 스킬로 부여하는 다음 부정적인 효과의 부여량 +1\n· 출혈 위력과 횟수\n· 침잠 위력과 횟수\n- 적중 전 대상에게 침잠이 없으면, 대상의 침잠 횟수 2 증가 (턴당 수감자별 3회)\n- 피격 직전 대상에게 출혈이 없으면, 대상의 출혈 횟수 2 증가 (턴당 수감자별 3회)
   źródło: Bufs-twth.json :: dataList[id=FaubismWolfMaskBlooded].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +20% damage; convert all Coins into Unbreakable Coins\n- Min & Max Speed +1\n- Inflict +1 more of the following negative effects with Skills\n· Bleed Potency and Count\n· Sinking Potency and Count\n- Before hitting, if target does not have Sinking, inflict +2 Sinking Count (3 times per Sinner per turn)\n- Before Getting Hit, if target does not have Bleed, inflict +2 Bleed Count (3 times per Sinner per turn)
   PL: - Obrażenia +20%, wszystkie monety stają się Niezniszczalnymi Monetami\n- Min. i maks. szybkość +1\n- Umiejętności nakładają o 1 więcej następujących negatywnych efektów:\n· moc i licznik Krwawienia\n· moc i licznik Zatonięcia\n- Jeśli przed trafieniem cel nie ma Zatonięcia, licznik Zatonięcia celu +2 (3 razy na turę na Grzesznika)\n- Jeśli tuż przed przyjęciem ciosu cel nie ma Krwawienia, licznik Krwawienia celu +2 (3 razy na turę na Grzesznika)
601. [Status [FaubismWolfMaskBlooded] — tekst klimatyczny] 단순히 짐승 탈을 머리에 쓴다고 해서 야성이 일깨워지고 전투력이 상승하는 것은 아니다.\n탈 안에는 야수파의 물감으로 칠해진 수많은 바늘이 있어, 탈을 뒤집어쓰는 것만으로도 바늘들이 몸속으로 물감을 주입한다.\n\n약지의 물감. 결국 모든 약지는 물감을 사용할 수밖에 없다.
   źródło: Bufs-twth.json :: dataList[id=FaubismWolfMaskBlooded].flavor
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: One does not simply awaken the power of one's inner ferity by donning a beastly mask.\nThe interior of each headgear worn by these artists is lined with a mat of needles dipped in the Fauvist paint, which is injected into the body upon equipment. \n\nThus is the paint of the Ring—and these artists, regardless of their School, are all bound to use it.
   PL: Samo włożenie zwierzęcej maski nie budzi dzikości i nie czyni nikogo silniejszym.\nWewnątrz maski tkwią niezliczone igły powleczone farbą fowizmu, toteż wystarczy ją naciągnąć, a igły wstrzykują farbę w ciało.\n\nFarby Serdecznego Palca. Koniec końców żaden Serdeczny Palec nie obejdzie się bez nich.
602. [Status [PanicChangeLock] — nazwa] 패닉 변경 불가
   źródło: Bufs-twth.json :: dataList[id=PanicChangeLock].name
   kontekst: identyfikator statusu w tekstach: `[PanicChangeLock]`
   limit: do 40 znaków
   EN: Fixed Panic
   PL: Stała Panika
603. [Status [PanicChangeLock] — opis] - 패닉 유형을 변경하는 버프 획득 시, 패닉 유형이 변경되지 않는 대신 정신력이 없는 대상에게 부여되는 효과가 부여됨
   źródło: Bufs-twth.json :: dataList[id=PanicChangeLock].desc
   limit: do 240 znaków
   EN: This unit's Panic Type does not change when inflicted with an effect that changes Panic Types. Instead, this unit is inflicted with an effect that is inflicted against Non-SP Units.
   PL: - Przy zyskaniu wzmocnienia zmieniającego typ paniki typ się nie zmienia, lecz nakładany jest efekt przeznaczony dla celów bez Poczytalności
604. [Status [Fauvism_Lowmorale] — nazwa] 떨어지는 영감
   źródło: Bufs-twth.json :: dataList[id=Fauvism_Lowmorale].name
   kontekst: identyfikator statusu w tekstach: `[Fauvism_Lowmorale]`
   limit: do 40 znaków
   EN: Faltering Inspiration
   PL: Opadające Natchnienie
605. [Status [Fauvism_Lowmorale] — opis] - 사기 저하\n- 자신이 공격하는 대상에게 찢긴 색채가 있으면, 피해량 10% 증가\n- 취약 1 얻음
   źródło: Bufs-twth.json :: dataList[id=Fauvism_Lowmorale].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- If target this unit attacks has Mauled Color, deal +10% damage\n- Gain 1 Fragile
   PL: - Niskie morale\n- Jeśli atakowany cel ma Rozdartą Barwę, obrażenia +10%\n- Zyskuje Podatność 1
606. [Status [Fauvism_Panic] — nazwa] 떨어지는 영감
   źródło: Bufs-twth.json :: dataList[id=Fauvism_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Fauvism_Panic]`
   (powtórzenie elementu 604 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
607. [Status [Fauvism_Panic] — opis] - 패닉\n- 자신이 공격하는 대상에게 찢긴 색채가 있으면, 피해량 20% 증가\n- 취약 2 얻음
   źródło: Bufs-twth.json :: dataList[id=Fauvism_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- If target this unit attacks has Mauled Color, deal +20% damage\n- Gain 2 Fragile
   PL: - Panika\n- Jeśli atakowany cel ma Rozdartą Barwę, obrażenia +20%\n- Zyskuje Podatność 2
608. [Status [FauvismDocent_Lowmorale] — nazwa] 충동적인 채색
   źródło: Bufs-twth.json :: dataList[id=FauvismDocent_Lowmorale].name
   kontekst: identyfikator statusu w tekstach: `[FauvismDocent_Lowmorale]`
   limit: do 40 znaków
   EN: Coloriage Impulsif
   PL: Impulsywne Barwienie
609. [Status [FauvismDocent_Lowmorale] — opis] - 사기 저하\n- 자신이 공격하는 대상이 보유한 부정적인 효과 1개당, 피해량 +2.5% (최대 15%)\n- 취약 1 얻음
   źródło: Bufs-twth.json :: dataList[id=FauvismDocent_Lowmorale].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal +2.5% damage for every type of negative effect on target this unit attacks (max 15%)\n- Gain 1 Fragile
   PL: - Niskie morale\n- Obrażenia +2,5% za każdy negatywny efekt atakowanego celu (maks. 15%)\n- Zyskuje Podatność 1
610. [Status [FauvismDocent_Panic] — nazwa] 충동적인 채색
   źródło: Bufs-twth.json :: dataList[id=FauvismDocent_Panic].name
   kontekst: identyfikator statusu w tekstach: `[FauvismDocent_Panic]`
   (powtórzenie elementu 608 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
611. [Status [FauvismDocent_Panic] — opis] - 패닉\n- 자신이 공격하는 대상이 보유한 부정적인 효과 1개당, 피해량 +5% (최대 30%)\n- 취약 2 얻음
   źródło: Bufs-twth.json :: dataList[id=FauvismDocent_Panic].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Deal +5% damage for every type of negative effect on target this unit attacks (max 30%)\n- Gain 2 Fragile
   PL: - Panika\n- Obrażenia +5% za każdy negatywny efekt atakowanego celu (maks. 30%)\n- Zyskuje Podatność 2
612. [Status [IndexPrescriptEnemy_0] — nazwa] 지령[쪽지] I
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_0].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptEnemy_0]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] I
   PL: Nakaz [Karteczka] I
613. [Status [IndexPrescriptEnemy_0] — opis] 수감자를 공격하여 적중한다.\n\n- 턴 시작 시 지령의 가호가 0~2일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 3
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_0].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack and hit a Sinner.\n\n- Turn Start: At 0~2 Grace of the Prescript, gain this effect\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 3
   PL: Zaatakuj i traf Grzesznika.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 0-2\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 3
614. [Status [IndexPrescriptEnemy_0] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_0].flavor
   limit: do 220 znaków
   EN: The Prescripts are delivered by many means, their medium determined with finality akin to divine prophecy. Those who receive them hold no power over how they arrive.
   PL: Nakazy docierają w rozmaitej postaci. W jakiej przyjdzie ci otrzymać Nakaz, nie wybierasz: zostaje to rozstrzygnięte za ciebie, jednostronnie, niczym w wyroczni.
615. [Status [IndexPrescriptEnemy_1] — nazwa] 지령[쪽지] II
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_1].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptEnemy_1]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] II
   PL: Nakaz [Karteczka] II
616. [Status [IndexPrescriptEnemy_1] — opis] 지령 대상을 공격하여 적중한다.\n\n- 턴 시작 시 지령의 가호가 3~5일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 6
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_1].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack and hit a Prescript's Target.\n\n- Turn Start: At 3~5 Grace of the Prescript, gain this effect\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 6
   PL: Zaatakuj i traf cel Nakazu.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 3-5\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 6
617. [Status [IndexPrescriptEnemy_1] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_1].flavor
   (powtórzenie elementu 614 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
618. [Status [IndexPrescriptEnemy_2] — nazwa] 지령[쪽지] III
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_2].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptEnemy_2]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] III
   PL: Nakaz [Karteczka] III
619. [Status [IndexPrescriptEnemy_2] — opis] 자신을 포함한 아군이 무작위 수감자를 흐트러뜨리거나 처치한다.\n\n- 턴 시작 시 지령의 가호가 6~8일 때 얻음\n- 이 지령으로 달성할 수 있는 지령의 가호 최댓값: 9
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_2].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Stagger or eliminate a random Sinner, either by you or your ally.\n\n- Turn Start: At 6~8 Grace of the Prescript, gain this effect\n- Maximum stackable Grace of the Prescript with this Prescript is limited to 9
   PL: Jednostka lub jej sojusznicy przełamią albo zabiją losowego Grzesznika.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 6-8\n- Maks. Błogosławieństwo Nakazu osiągalne tym Nakazem: 9
620. [Status [IndexPrescriptEnemy_2] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_2].flavor
   (powtórzenie elementu 614 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [Status [IndexPrescriptEnemy_3] — nazwa] 지령[쪽지] IV
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_3].name
   kontekst: identyfikator statusu w tekstach: `[IndexPrescriptEnemy_3]`
   limit: do 40 znaków
   EN: Prescript: [Paper Slip] IV
   PL: Nakaz [Karteczka] IV
622. [Status [IndexPrescriptEnemy_3] — opis] 모든 적을 처치한다. 기한은 다음 지령이 오기 전까지.\n\n- 턴 시작 시 지령의 가호가 9일 때 얻음
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_3].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Eliminate all enemies before the next Prescript arrives.\n\n- Turn Start: At 9 Grace of the Prescript, gain this effect
   PL: Zabij wszystkich wrogów. Termin: do nadejścia następnego Nakazu.\n\n- Zyskiwany na początku tury, gdy Błogosławieństwo Nakazu wynosi 9
623. [Status [IndexPrescriptEnemy_3] — tekst klimatyczny] 지령은 다양한 형태로 전달된다. 지령을 어떤 형태로 전달받게 될지는, 마치 신탁처럼 일방향적으로 선택당해 결정되는 것.
   źródło: Bufs-twth.json :: dataList[id=IndexPrescriptEnemy_3].flavor
   (powtórzenie elementu 614 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
624. [Status [KarmaOfIndexEnemy] — nazwa] 카르마
   źródło: Bufs-twth.json :: dataList[id=KarmaOfIndexEnemy].name
   kontekst: identyfikator statusu w tekstach: `[KarmaOfIndexEnemy]`
   (powtórzenie elementu 248 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [Status [KarmaOfIndexEnemy] — opis] - 턴 시작 시\n· 수치 10당 방어 레벨 감소 1 얻음\n· 수치 20당 취약 1 얻음\n- 최대 100
   źródło: Bufs-twth.json :: dataList[id=KarmaOfIndexEnemy].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start:\n· Gain 1 Defense Level Down for every 10 Stacks\n· Gain 1 Fragile for every 20 Stacks\n- Max Stack: 100
   PL: - Na początku tury\n· za każde 10 punktów wartości zyskuje Spadek Poziomu Obrony 1\n· za każde 20 punktów wartości zyskuje Podatność 1\n- Maks. 100
626. [Status [KarmaOfIndexEnemy] — tekst klimatyczny] 지령을 받고, 수행한다. 그것은 하나의 업이 되어, 돌고 돌아 축적되기 마련.
   źródło: Bufs-twth.json :: dataList[id=KarmaOfIndexEnemy].flavor
   limit: do 200 znaków
   EN: Receive the Prescript and undertake it. Its execution is etched as karma, drawn into a ceaseless cycle that circles back to the hand of its executor.
   PL: Przyjmujesz Nakaz i go wypełniasz. Staje się on karmą, która krąży, wraca i nieuchronnie się gromadzi.
627. [Status [ResentmentSpiderDaughterTwo] — nazwa] <s>중지</s> - 원한
   źródło: Bufs-twth.json :: dataList[id=ResentmentSpiderDaughterTwo].name
   kontekst: identyfikator statusu w tekstach: `[ResentmentSpiderDaughterTwo]`
   limit: do 40 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: <s>The Middle</s> - Grudge
   PL: <s>Środkowy Palec</s> - Uraza
628. [Status [ResentmentSpiderDaughterTwo] — opis] - 최댓값: 10\n- 특정 스킬 사용시 감소\n- 수치당 공격 레벨 +1, 방어 레벨 -2, 반격 스킬의 피해량 +5%\n- 최댓값일 시, 받는 피해량 +20%
   źródło: Bufs-twth.json :: dataList[id=ResentmentSpiderDaughterTwo].desc
   (powtórzenie elementu 47 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
629. [Status [ReinforcedTattooSpiderDaughterTwo] — nazwa] <s>중지식</s> 강화문신
   źródło: Bufs-twth.json :: dataList[id=ReinforcedTattooSpiderDaughterTwo].name
   kontekst: identyfikator statusu w tekstach: `[ReinforcedTattooSpiderDaughterTwo]`
   limit: do 60 znaków
   tokeny: zachowaj dokładnie: <s>, </s>
   EN: <s>The Middle Styled</s> Augmentation Tattoos
   PL: <s>Środkowego Palca</s> Tatuaż Wzmacniający
630. [Status [ReinforcedTattooSpiderDaughterTwo] — opis] - 최댓값: 3\n- 타격, 질투 속성의 피해량 +10%
   źródło: Bufs-twth.json :: dataList[id=ReinforcedTattooSpiderDaughterTwo].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Deal +10% Blunt and Envy damage
   PL: - Maks. wartość: 3\n- Obrażenia od Uderzenia i Zazdrości +10%
631. [Status [HeatingWireOnSpiderTwo] — nazwa] 열선 ON
   źródło: Bufs-twth.json :: dataList[id=HeatingWireOnSpiderTwo].name
   kontekst: identyfikator statusu w tekstach: `[HeatingWireOnSpiderTwo]`
   (powtórzenie elementu 60 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
632. [Status [HeatingWireOnSpiderTwo] — opis] 열선 스킬의 코인 적중시 출혈 위력 및 횟수 부여량 만큼 화상 위력 및 횟수 추가 부여
   źródło: Bufs-twth.json :: dataList[id=HeatingWireOnSpiderTwo].desc
   limit: do 170 znaków
   EN: On Hit with Thermal Blade Skill Coins: Additionally inflict Burn Potency and Count equal to Bleed Potency and Count inflicted
   PL: Przy trafieniu monetą umiejętności Rozgrzanych Ostrzy dodatkowo nakłada Oparzenie o mocy i liczniku równych nakładanemu Krwawieniu

## Statusy i efekty bojowe — Bufs-walpu10
- plik gry: `Bufs-walpu10.json`

633. [Status [Emulation] — nazwa] 본받는 자세
   źródło: Bufs-walpu10.json :: dataList[id=Emulation].name
   kontekst: identyfikator statusu w tekstach: `[Emulation]`
   limit: do 40 znaków
   EN: Learning by Example
   PL: Postawa Naśladowania
634. [Status [Emulation] — opis] 최댓값: 30\n다음 조건에 따라서 수치가 상승\n- 자신이 합 승리 시 수치 2, 기본 공격 스킬 적중 시 수치 1, 공격 종료시 적이 사망했으면, 수치 3 얻음.\n- 자신을 제외한 아군이 기본 공격 스킬로 합 승리 시 수치 2 얻음.\n· 자신과 같은 소속사인 자신을 제외한 아군이 기본 공격 스킬로 합 승리 시 대신 수치 4 얻음.\n\n수치에 따라 다음 효과를 누적하여 적용.\n- 수치 1당, 기본 공격 스킬의 피해량 +1% (최대 30%)\n- 10 이상 : 기본 공격 스킬의 합 위력 +1.\n- 20 이상 : 기본 공격 스킬의 코인 위력 +1.
   źródło: Bufs-walpu10.json :: dataList[id=Emulation].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 30\nGain Stacks based on the following conditions:\n- On Clash Win, gain 2 Stacks; On Hit using Base Attack Skills, gain 1 Stack; At Attack End, if the enemy was defeated, gain 3 Stacks\n- On Clash Win using Base Attack Skills by other allies, gain 2 Stacks\n · On Clash Win using Base Attack Skills by other allies in the same faction as this unit, gain 4 Stacks instead\n\nGain the following effects cumulatively based on Stacks:\n- Base Attack Skills deal +1% damage for every Stack (max 30%)\n- 10+: Base Attack Skills Clash Power +1\n- 20+: Base Attack Skills Coin Power +1
   PL: Maks. wartość: 30\nWartość rośnie, gdy spełnione są poniższe warunki:\n- Po wygranym starciu: wartość +2; przy trafieniu bazową umiejętnością ataku: +1; jeśli po ataku wróg nie żyje: +3.\n- Po wygranym starciu innego sojusznika bazową umiejętnością ataku: +2.\n· Jeśli to inny sojusznik z tej samej przynależności co ta jednostka, zamiast tego: +4.\n\nW zależności od wartości kumulują się poniższe efekty:\n- Za każdy punkt wartości obrażenia bazowych umiejętności ataku +1% (maks. 30%)\n- 10 lub więcej: siła starcia bazowych umiejętności ataku +1.\n- 20 lub więcej: moc monety bazowych umiejętności ataku +1.
635. [Status [Emulation] — podsumowanie] 특정 조건에 따라 수치 증가\n수치에 따라 피해량, 합 위력, 코인 위력 증가
   źródło: Bufs-walpu10.json :: dataList[id=Emulation].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Stacks based on certain conditions\nDeal more damage, gain Clash Power, gain Coin Power based on Stacks
   PL: Wartość rośnie po spełnieniu określonych warunków\nWraz z nią rosną obrażenia, siła starcia i moc monety
636. [Status [CursedBlessing] — nazwa] 절망의 시험
   źródło: Bufs-walpu10.json :: dataList[id=CursedBlessing].name
   kontekst: identyfikator statusu w tekstach: `[CursedBlessing]`
   limit: do 40 znaków
   EN: A Test of Despair
   PL: Próba Rozpaczy
637. [Status [CursedBlessing] — opis] - 모든 슬롯의 도발치 20 증가\n- 공격 스킬 사용 시 정신력 20 감소\n- 사망 시 자신을 제외한 모든 아군 정신력 20 감소
   źródło: Bufs-walpu10.json :: dataList[id=CursedBlessing].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - All Slots gain +20 Aggro\n- On Attack Skill Use, lose 20 SP\n- On Death, all other allies lose 20 SP
   PL: - Prowokacja wszystkich slotów +20\n- Przy ataku Poczytalność -20\n- Po śmierci: inni sojusznicy -20 Poczytalności
638. [Status [BeyondDespair] — nazwa] 절망을 넘어선 자
   źródło: Bufs-walpu10.json :: dataList[id=BeyondDespair].name
   kontekst: identyfikator statusu w tekstach: `[BeyondDespair]`
   limit: do 40 znaków
   EN: The One Beyond Despair
   PL: Poza Granicą Rozpaczy
639. [Status [BeyondDespair] — opis] - 턴 시작 시 보호 2, 공격 위력 증가 1 얻음\n- 수비 스킬 사용 시 수비 위력 증가 3 얻음 (턴당 1회)\n- 합 승리 시 정신력 5 회복 (턴당 2회)\n· 정신력이 최대치이면, 자신이 보유한 해제 가능한 부정적인 효과 1개 제거\n- 기본 스킬 종료 시 해당 스킬이 각 적에게 가한 피해량 10%만큼 오만 피해\n\n- 체력이 0이 되는 피해를 받으면, 해당 턴 피해를 받지 않음 (전투당 1회)\n· 위 효과가 발동한 다음 턴에 체력을 모두 회복하고, 전투 종료 시까지 자신의 보호 수치 1당, 가하는 피해량 +10% (최대 80%)
   źródło: Bufs-walpu10.json :: dataList[id=BeyondDespair].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 2 Protection and 1 Attack Power Up\n- On Defense Skill Use, gain 3 Defense Power Up (once per turn)\n- On Clash Win, heal 5 SP (2 times per turn)\n · At max SP, remove 1 removable negative effect applied to self\n- At Base Skill End, deal Pride damage equal to 10% of damage the said Skill dealt to each enemy\n\n- When this unit takes damage that brings its HP down to 0, it does not take damage for the turn (once per Encounter)\n · After the above effect activates, heal all HP next turn; then, deal +10% damage for every Protection on self until Combat End (max 80%)
   PL: - Na początku tury zyskuje Ochronę 2 i Wzrost Mocy Ataku 1\n- Przy użyciu umiejętności obronnej zyskuje Wzrost Mocy Obrony 3 (1 raz na turę)\n- Po wygranym starciu odzyskuje 5 pkt Poczytalności (2 razy na turę)\n· Przy maksymalnej Poczytalności usuwa 1 usuwalny negatywny efekt na sobie\n- Po użyciu umiejętności bazowej każdy wróg otrzymuje obrażenia od Pychy równe 10% obrażeń, które ta umiejętność mu zadała\n\n- Po otrzymaniu obrażeń sprowadzających HP do 0 nie otrzymuje obrażeń w tej turze (1 raz na walkę)\n· W turze po aktywacji powyższego efektu odzyskuje całe HP, a do końca walki za każdy punkt wartości Ochrony na sobie zadawane obrażenia +10% (maks. 80%)
640. [Status [EmbeddedSpearhead] — nazwa] 박힌 창날
   źródło: Bufs-walpu10.json :: dataList[id=EmbeddedSpearhead].name
   kontekst: identyfikator statusu w tekstach: `[EmbeddedSpearhead]`
   limit: do 40 znaków
   EN: Embedded Spearhead
   PL: Wbity Grot Włóczni
641. [Status [EmbeddedSpearhead] — opis] - 최댓값: 1\n- 이 효과를 부여한 대상 이외의 대상에게 관통 기본 공격 스킬로 크리티컬 피격 시, 받는 피해량 +15%\n- '연' 효과가 있는 스킬로 피격 시, 받는 피해량 + 20% 추가\n- 피격한 스킬 종료 후 소멸
   źródło: Bufs-walpu10.json :: dataList[id=EmbeddedSpearhead].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- On Crit using Pierce Base Attack Skills by targets other than the target that inflicted this effect, take +15% damage\n- When hit by Skills that have the "Joint Combo" effect, take an additional +20% damage\n- At Skill End of the Skill that hit, expires
   PL: - Maks. wartość: 1\n- Po trafieniu krytycznym bazową umiejętnością ataku typu Przebicie od celu innego niż ten, który nałożył ten efekt, otrzymywane obrażenia +15%\n- Po trafieniu umiejętnością z efektem ‘Współdziałanie’ otrzymywane obrażenia dodatkowo +20%\n- Znika po zakończeniu umiejętności, która trafiła
642. [Status [WalpuTenWedgeOffice] — nazwa] 쐐기 사무소
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenWedgeOffice].name
   kontekst: identyfikator statusu w tekstach: `[WalpuTenWedgeOffice]`
   limit: do 40 znaków
   EN: Wedge Office
   PL: Biuro Klin
643. [Status [WalpuTenWedgeOffice] — opis] - 최댓값 : 3\n- 수치 1당, 공격 레벨 1 증가\n- 수치가 3이면, 턴 시작 시 관통 피해량 증가 1 얻음\n- 턴 시작 시 자신을 제외하고 ‘쐐기 사무소’를 보유한 아군이 모두 사망했으면 소멸
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenWedgeOffice].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Offense Level +1 for every Stack\n- Turn Start: At 3 Stacks, gain 1 Pierce DMG Up\n- Turn Start: If all other allies that have "Wedge Office" are defeated, this effect expires
   PL: - Maks. wartość: 3\n- Za każdy punkt wartości poziom ataku +1\n- Przy wartości 3 na początku tury zyskuje Wzrost Obrażeń od Przebicia 1\n- Znika na początku tury, jeśli zginęli wszyscy pozostali sojusznicy z efektem ‘Biuro Klin’
644. [Status [WalpuTenComboWedge] — nazwa] 승기
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenComboWedge].name
   kontekst: identyfikator statusu w tekstach: `[WalpuTenComboWedge]`
   limit: do 40 znaków
   EN: Momentum
   PL: Zwycięski Impet
645. [Status [WalpuTenComboWedge] — opis] - 최댓값 : 30\n- 특정 스킬에서 소모\n- 턴당 최대 20까지 얻을 수 있음
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenComboWedge].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Consumed by certain Skills\n- Can gain up to 20 Stacks per turn
   PL: - Maks. wartość: 30\n- Zużywany przez określone umiejętności\n- Można zyskać najwyżej 20 na turę
646. [Status [WalpuTenBattleFieldKnow] — nazwa] 전장 파악
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenBattleFieldKnow].name
   kontekst: identyfikator statusu w tekstach: `[WalpuTenBattleFieldKnow]`
   limit: do 40 znaków
   EN: Field Analysis
   PL: Rozeznanie w Polu Walki
647. [Status [WalpuTenBattleFieldKnow] — opis] - 최대값: 4\n- 이 효과를 얻을 때, 자신의 호흡 횟수 2 증가\n- 턴 종료 시 (수치 x 2)만큼 자신의 호흡 횟수 증가\n- 이 효과 수치에 따라 스킬이 아래 효과 얻음\n· 1 ~ : 적에게 가하는 피해량 +(수치 x 2.5)%\n· 2 ~ : 합 진행 시 2합당, 합 위력 +1 (최대 2)\n· 3 ~ : 코인 위력 +1, 마지막 코인이 파괴 불가 코인이 됨\n· 4 ~ : 공격 종료 시까지 공격 대상의 관통 내성 +0.1
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenBattleFieldKnow].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Gain +2 Poise Count when gaining this effect\n- Turn End: Gain +(Stack x 2) Poise Count\n- Skills gain the following effects based on Stack:\n · 1+: Deal +(Stack x 2.5)% damage against enemies\n · 2+: In a Clash, Clash Power +1 for every 2 Clashes (max 2)\n · 3+: Coin Power +1, the final Coin becomes Unbreakable Coin\n · 4+: Target's Pierce Resist. +0.1 until Attack End
   PL: - Maks. wartość: 4\n- Przy zyskaniu tego efektu licznik Oddechu na sobie rośnie o 2\n- Na koniec tury licznik Oddechu na sobie rośnie o (wartość x 2)\n- Umiejętności zyskują poniższe efekty w zależności od wartości:\n· 1 ~ : obrażenia zadawane wrogom +(wartość x 2,5)%\n· 2 ~ : w starciu za każde 2 starcia siła starcia +1 (maks. 2)\n· 3 ~ : moc monety +1, ostatnia moneta staje się Niezniszczalną Monetą\n· 4 ~ : do końca ataku odporność celu na Przebicie +0,1
648. [Status [WalpuTenWedgeMarkSilver] — nazwa] 은색 표식[쐐기]
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenWedgeMarkSilver].name
   kontekst: identyfikator statusu w tekstach: `[WalpuTenWedgeMarkSilver]`
   limit: do 40 znaków
   EN: Silver Mark [Wedge]
   PL: Srebrny Znak [Klin]
649. [Status [WalpuTenWedgeMarkSilver] — opis] - 최댓값 : 5\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 진영에 쐐기 사무소 소속이 없으면, 이 효과 소멸
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenWedgeMarkSilver].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no "Wedge Office" enemies on the field, this effect expires
   PL: - Maks. wartość: 5\n- Na koniec tury licznik Drżenia na sobie rośnie o 1\n- Znika, jeśli na początku tury po stronie wroga na polu walki nie ma nikogo z Biura Klin
650. [Status [WalpuTenWedgeMarkGold] — nazwa] 금색 표식[쐐기]
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenWedgeMarkGold].name
   kontekst: identyfikator statusu w tekstach: `[WalpuTenWedgeMarkGold]`
   limit: do 40 znaków
   EN: Golden Mark [Wedge]
   PL: Złoty Znak [Klin]
651. [Status [WalpuTenWedgeMarkGold] — opis] - 최댓값 : 5\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 진영에 쐐기 사무소 소속이 없으면, 이 효과 소멸
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenWedgeMarkGold].desc
   (powtórzenie elementu 649 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
652. [Status [DawnOfficeStigmaSOne] — nazwa] 새벽불
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaSOne].name
   kontekst: identyfikator statusu w tekstach: `[DawnOfficeStigmaSOne]`
   limit: do 40 znaków
   EN: Light of Daybreak
   PL: Ogień Jutrzenki
653. [Status [DawnOfficeStigmaSOne] — opis] - 최댓값 : 30\n- 턴 시작 시 수치 5당 화상을 1 얻음\n- 턴 시작 시 수치 10당 자신의 화상 횟수 1 증가\n- 수치가 10 이상이면, 적에게 기본 스킬로 부여하는 화상 위력 부여량 +1\n- 수치가 20 이상이면, 적에게 기본 스킬로 부여하는 화상 횟수 부여량 +1
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaSOne].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Turn Start: Gain 1 Burn for every 5 Stacks\n- Turn Start: Gain +1 Burn Count for every 10 Stacks\n- At 10+ Stacks, inflict +1 more Burn Potency using Base Skills against the enemy\n- At 20+ Stacks, inflict +1 more Burn Count using Base Skills against the enemy
   PL: - Maks. wartość: 30\n- Na początku tury za każde 5 punktów wartości zyskuje Oparzenie 1\n- Na początku tury za każde 10 punktów wartości licznik Oparzenia na sobie rośnie o 1\n- Przy wartości 10 lub więcej moc Oparzenia nakładanego na wrogów umiejętnościami bazowymi +1\n- Przy wartości 20 lub więcej licznik Oparzenia nakładanego na wrogów umiejętnościami bazowymi +1
654. [Status [DawnOfficeStigmaSOne] — tekst klimatyczny] 새벽을 밝히는 불은, 무언가를 태우는 불이 아닌 누군가를 비추는 불이다.
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaSOne].flavor
   limit: do 120 znaków
   EN: The first flare of dawn is not a fire that scorches, but one that casts its glow on people.
   PL: Ogień rozjaśniający świt nie jest ogniem, który coś spala, lecz ogniem, który kogoś oświetla.
655. [Status [DawnOfficeStigmaSTwo] — nazwa] 새벽불
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaSTwo].name
   kontekst: identyfikator statusu w tekstach: `[DawnOfficeStigmaSTwo]`
   (powtórzenie elementu 652 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
656. [Status [DawnOfficeStigmaSTwo] — opis] - 최댓값 : 30\n- 턴 시작 시 수치 5당 화상을 1 얻음\n- 턴 시작 시 수치 10당 자신의 화상 횟수 1 증가\n- 수치가 10 이상이면, 적에게 기본 스킬로 부여하는 화상 위력 부여량 +1\n- 수치가 20 이상이면, 적에게 기본 스킬로 부여하는 화상 횟수 부여량 +1
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaSTwo].desc
   (powtórzenie elementu 653 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
657. [Status [DawnOfficeStigmaSTwo] — tekst klimatyczny] 새벽을 밝히는 불은, 무언가를 태우는 불이 아닌 누군가를 비추는 불이다.
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaSTwo].flavor
   (powtórzenie elementu 654 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
658. [Status [DawnOfficeStigmaSThree] — nazwa] 새벽불
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaSThree].name
   kontekst: identyfikator statusu w tekstach: `[DawnOfficeStigmaSThree]`
   (powtórzenie elementu 652 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
659. [Status [DawnOfficeStigmaSThree] — opis] - 최댓값 : 30\n- 턴 시작 시 수치 5당 화상을 1 얻음\n- 턴 시작 시 수치 10당 자신의 화상 횟수 1 증가\n- 수치가 10 이상이면, 적에게 기본 스킬로 부여하는 화상 위력 부여량 +1\n- 수치가 20 이상이면, 적에게 기본 스킬로 부여하는 화상 횟수 부여량 +1
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaSThree].desc
   (powtórzenie elementu 653 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
660. [Status [DawnOfficeStigmaSThree] — tekst klimatyczny] 새벽을 밝히는 불은, 무언가를 태우는 불이 아닌 누군가를 비추는 불이다.
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaSThree].flavor
   (powtórzenie elementu 654 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
661. [Status [DawnOfficeStigmaYOne] — nazwa] 불꽃나비의 관
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaYOne].name
   kontekst: identyfikator statusu w tekstach: `[DawnOfficeStigmaYOne]`
   limit: do 40 znaków
   EN: Fire Butterfly Coffin
   PL: Trumna Ognistych Motyli
662. [Status [DawnOfficeStigmaYOne] — opis] - 최댓값 : 30\n- 기본 스킬 적중시 3 얻음\n· 새벽 사무소 - 선배 패시브로 사용하는 스킬 1이면, 1 추가로 얻음\n· 대상에게 화상이 있으면, 1 추가로 얻음\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaYOne].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- On Hit using Base Skills, gain 3 Stacks\n · If the said Skill is Skill 1 used via the "Dawn Office - Seonbae" Passive, gain 1 more Stack\n · If target has Burn, gain 1 more Stack\n- Turn End: At more than 20 Stacks, gain (excess Stack / 2) Burn next turn (rounded down)\n · At 30 Stacks, gain 5 Burn and +2 Burn Count instead
   PL: - Maks. wartość: 30\n- Przy trafieniu umiejętnością bazową zyskuje 3\n· Jeśli to Umiejętność 1 użyta przez pasywkę ‘Biuro Jutrzenka - Starsza koleżanka’, zyskuje o 1 więcej\n· Jeśli cel ma Oparzenie, zyskuje o 1 więcej\n- Jeśli na koniec tury wartość przekracza 20, w następnej turze zyskuje Oparzenie równe połowie nadwyżki (z zaokrągleniem w dół)\n· Przy wartości 30 zamiast tego zyskuje Oparzenie 5, a licznik Oparzenia rośnie o 2
663. [Status [DawnOfficeStigmaYOne] — tekst klimatyczny] 관 속에서 달궈진 나비들이, 덮치듯 나와 대상을 녹이고 찢어 놓는다.\n\n“필립, 너에겐 아직 이른 무기지만, 특성을 미리 공부하는 것도 괜찮겠네..”\n“관 속에 있는 여러 칼날 덕에 여러 명을 상대할 때 편해. 보통은 혼자 수행하기 어려운 의뢰도 맡을 수 있고.”
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaYOne].flavor
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heated to a smoldering temperature within the coffin are butterflies, the kaleidoscope spilling forth to melt and tear the target apart.\n\n"This type of weapon is still too premature for you to wield, Philip, but it shouldn't hurt to at least learn how it works."\n\n"All those blades inside the coffin make it much easier to deal with multiple opponents at once. That way, you can even take on jobs that would normally be too much for a single Fixer to handle."
   PL: Motyle rozżarzone w trumnie wypadają z niej hurmem, by stopić i rozszarpać cel.\n\n“Philip, to dla ciebie jeszcze za wcześnie na taką broń, ale nie zaszkodzi zawczasu poznać jej właściwości..”\n“Dzięki tym wszystkim ostrzom w trumnie łatwiej walczyć z wieloma naraz. Można nawet brać zlecenia, z którymi w pojedynkę zwykle trudno sobie poradzić.”
664. [Status [DawnOfficeStigmaYTwo] — nazwa] 불꽃나비의 관
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaYTwo].name
   kontekst: identyfikator statusu w tekstach: `[DawnOfficeStigmaYTwo]`
   (powtórzenie elementu 661 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
665. [Status [DawnOfficeStigmaYTwo] — opis] - 최댓값 : 30\n- 기본 스킬 적중시 3 얻음\n· 새벽 사무소 - 선배 패시브로 사용하는 스킬 1이면, 1 추가로 얻음\n· 대상에게 화상이 있으면, 1 추가로 얻음\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaYTwo].desc
   (powtórzenie elementu 662 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
666. [Status [DawnOfficeStigmaYTwo] — tekst klimatyczny] 관 속에서 달궈진 나비들이, 덮치듯 나와 대상을 녹이고 찢어 놓는다.\n\n“필립, 너에겐 아직 이른 무기지만, 특성을 미리 공부하는 것도 괜찮겠네..”\n“관 속에 있는 여러 칼날 덕에 여러 명을 상대할 때 편해. 보통은 혼자 수행하기 어려운 의뢰도 맡을 수 있고.”
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaYTwo].flavor
   (powtórzenie elementu 663 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
667. [Status [DawnOfficeStigmaYThree] — nazwa] 불꽃나비의 관
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaYThree].name
   kontekst: identyfikator statusu w tekstach: `[DawnOfficeStigmaYThree]`
   (powtórzenie elementu 661 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
668. [Status [DawnOfficeStigmaYThree] — opis] - 최댓값 : 30\n- 기본 스킬 적중시 3 얻음\n· 새벽 사무소 - 선배 패시브로 사용하는 스킬 1이면, 1 추가로 얻음\n· 대상에게 화상이 있으면, 1 추가로 얻음\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaYThree].desc
   (powtórzenie elementu 662 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
669. [Status [DawnOfficeStigmaYThree] — tekst klimatyczny] 관 속에서 달궈진 나비들이, 덮치듯 나와 대상을 녹이고 찢어 놓는다.\n\n“필립, 너에겐 아직 이른 무기지만, 특성을 미리 공부하는 것도 괜찮겠네..”\n“관 속에 있는 여러 칼날 덕에 여러 명을 상대할 때 편해. 보통은 혼자 수행하기 어려운 의뢰도 맡을 수 있고.”
   źródło: Bufs-walpu10.json :: dataList[id=DawnOfficeStigmaYThree].flavor
   (powtórzenie elementu 663 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
670. [Status [LoneFixer] — nazwa] 고독한 해결사
   źródło: Bufs-walpu10.json :: dataList[id=LoneFixer].name
   kontekst: identyfikator statusu w tekstach: `[LoneFixer]`
   limit: do 40 znaków
   EN: The Lone Fixer
   PL: Samotny Fikser
671. [Status [LoneFixer] — opis] - 최종 위력 +3\n- 공격 레벨 +3\n- 방어 레벨 +3
   źródło: Bufs-walpu10.json :: dataList[id=LoneFixer].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Final Power +3\n- Offense Level +3\n- Defense Level +3
   PL: - Moc końcowa +3\n- Poziom ataku +3\n- Poziom obrony +3
672. [Status [PhilipReady] — nazwa] 타오르는 일격 준비
   źródło: Bufs-walpu10.json :: dataList[id=PhilipReady].name
   kontekst: identyfikator statusu w tekstach: `[PhilipReady]`
   limit: do 40 znaków
   EN: Readying Blazing Strike
   PL: Szykowanie Płonącego Ciosu
673. [Status [PhilipReady] — opis] {0}턴 후에 타오르는 일격 사용
   źródło: Bufs-walpu10.json :: dataList[id=PhilipReady].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Use "Blazing Strike" after {0} turns
   PL: Tury do użycia Płonącego Ciosu: {0}
674. [Status [PhilipShield] — nazwa] 깃털 방패
   źródło: Bufs-walpu10.json :: dataList[id=PhilipShield].name
   kontekst: identyfikator statusu w tekstach: `[PhilipShield]`
   limit: do 40 znaków
   EN: Feather Shield
   PL: Tarcza z Piór
675. [Status [PhilipShield] — opis] - 피격 시 공격자에게 화상 2 부여\n- 공격으로 받는 피해 5% 감소
   źródło: Bufs-walpu10.json :: dataList[id=PhilipShield].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When hit, inflict 2 Burn on the attacker\n- Take -5% damage from Attack Skills
   PL: - Po przyjęciu ciosu nakłada na atakującego Oparzenie 2\n- Obrażenia otrzymywane od ataków -5%
676. [Status [PhilipSword] — nazwa] 이글거리는 검
   źródło: Bufs-walpu10.json :: dataList[id=PhilipSword].name
   kontekst: identyfikator statusu w tekstach: `[PhilipSword]`
   limit: do 40 znaków
   EN: Searing Sword
   PL: Rozżarzone Ostrze
677. [Status [PhilipSword] — opis] 공격 적중시 대상에게 화상 2 부여
   źródło: Bufs-walpu10.json :: dataList[id=PhilipSword].desc
   limit: do 120 znaków
   EN: On Hit, inflict 2 Burn
   PL: Przy trafieniu atakiem nakłada na cel Oparzenie 2
678. [Status [PhilipPower] — nazwa] 슬픔과 함께 일어설 수 있는 길
   źródło: Bufs-walpu10.json :: dataList[id=PhilipPower].name
   kontekst: identyfikator statusu w tekstach: `[PhilipPower]`
   limit: do 60 znaków
   EN: Getting Back on One's Feet Amid Sadness
   PL: Droga, by Powstać Wraz ze Smutkiem
679. [Status [PhilipPower] — opis] - 자신의 스킬 종료 후 정신력 5 회복\n- 진동을 보유한 적에게 가하는 피해량 +20%\n- 턴 시작시 흐트러짐 상태면, 흐트러짐을 해제하고 해당 턴 동안 자신의 모든 내성을 1.5로 고정함
   źródło: Bufs-walpu10.json :: dataList[id=PhilipPower].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - At Skill End, heal 5 SP\n- Deal +20% damage to enemies that have Tremor\n- Turn Start: When Staggered, recover from Stagger; then, all Resist. on self are fixed to 1.5 for the turn
   PL: - Po użyciu własnej umiejętności odzyskuje 5 pkt Poczytalności\n- Obrażenia zadawane wrogom z Drżeniem +20%\n- Jeśli na początku tury jest w stanie przełamania, wychodzi z niego i na tę turę wszystkie odporności na sobie zostają ustalone na 1,5
680. [Status [PhilipPower] — tekst klimatyczny] ‘그 누구보다 슬퍼하고 있는 나를 위해서…’
   źródło: Bufs-walpu10.json :: dataList[id=PhilipPower].flavor
   limit: do 120 znaków
   EN: 'For me, who's feeling sadder than anyone...'
   PL: ‘Dla mnie, który smuci się bardziej niż ktokolwiek inny…’
681. [Status [PhilipWax] — nazwa] 불확실한 슬픔의 감정
   źródło: Bufs-walpu10.json :: dataList[id=PhilipWax].name
   kontekst: identyfikator statusu w tekstach: `[PhilipWax]`
   limit: do 40 znaków
   EN: Emotion of Uncertain Sorrow
   PL: Uczucie Niepewnego Smutku
682. [Status [PhilipWax] — opis] - 최댓값 : 5\n- 수치 1당 화상 위력 최댓값 +10\n· 이 효과 감소 및 소멸 시, 초과되는 화상 위력은 소멸함\n- 수치 1당 화상 발동으로 받는 피해 +10%\n- 화상 발동 시 1 감소
   źródło: Bufs-walpu10.json :: dataList[id=PhilipWax].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Burn Potency Cap +10 for every Stack\n · When this effect expires or is reduced, the surplus Burn Potency expires\n- Take +10% damage from Burn activation for every Stack\n- When Burn activates, lose 1 Stack
   PL: - Maks. wartość: 5\n- Za każdy punkt wartości maks. moc Oparzenia +10\n· Gdy ten efekt maleje lub znika, nadmiarowa moc Oparzenia przepada\n- Za każdy punkt wartości obrażenia otrzymywane od aktywacji Oparzenia +10%\n- Przy aktywacji Oparzenia maleje o 1
683. [Status [PatronLibrarianofHistorysPage] — nazwa] 지정 사서 [역사의 층]
   źródło: Bufs-walpu10.json :: dataList[id=PatronLibrarianofHistorysPage].name
   kontekst: identyfikator statusu w tekstach: `[PatronLibrarianofHistorysPage]`
   limit: do 50 znaków
   EN: Patron Librarian [Floor of History]
   PL: Bibliotekarz Piętra [Piętro Historii]
684. [Status [PatronLibrarianofHistorysPage] — opis] - 해당 캐릭터의 슬롯 +1, 1스킬 수량 -1, 3스킬 수량 +1\n- 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동을 부여할 때, 부여값 +1(특수 상태이상 포함)\n- 자신이 스킬로 호흡, 충전(특수 충전)을 얻을 때, 부여값 +1\n- 관통 속성 스킬 사용시 피해량 +30%\n- 스킬 적중시 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 +1 (스킬당 2회)
   źródło: Bufs-walpu10.json :: dataList[id=PatronLibrarianofHistorysPage].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1, lose 1 use of Skill 1, gain 1 use of Skill 3\n- Increase the amount of Burn, Bleed, Rupture, Sinking, or Tremor inflicted using Skills by +1 (including Unique Status Effects)\n- Increase the amount of Poise or Charge (including Unique Charge) gained from Skills by +1\n- Pierce Skills deal +30% damage On Use\n- On Hit using Skills, gain 1 random least-owned E.G.O resource (2 times per Skill)
   PL: - Sloty tej postaci +1, Umiejętność 1: -1 szt., Umiejętność 3: +1 szt.\n- Gdy nakłada umiejętnością Oparzenie, Krwawienie, Rozerwanie, Zatonięcie lub Drżenie, nakładana wartość +1 (w tym specjalne statusy)\n- Gdy zyskuje umiejętnością Oddech lub Ładunek (specjalny Ładunek), zyskiwana wartość +1\n- Przy użyciu umiejętności typu Przebicie obrażenia +30%\n- Przy trafieniu umiejętnością zyskuje 1 zasób E.G.O losowego typu spośród najmniej zgromadzonych (2 razy na umiejętność)
685. [Status [EmotionLevelZero] — nazwa] 감정 0단계
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelZero].name
   kontekst: identyfikator statusu w tekstach: `[EmotionLevelZero]`
   limit: do 40 znaków
   EN: Emotion Level 0
   PL: Emocje - Stadium 0
686. [Status [EmotionLevelZero] — opis] - 최댓값 : 30\n- 화상 효과로 받는 피해량 -75% (소수점 버림)\n- 모든 아군의 감정 단계 수치가 9가 될 때까지 9 초과로 증가하지 않음\n- 합 승리 시, 코인 앞면 적중 시, 적 처치 시 3 증가\n- 합 패배, 코인 뒷면 적중 시, 아군 사망 시 1 증가\n- 턴 종료시 모든 아군의 감정 단계 수치가 9면, 1 추가로 얻고 감정 단계 증가
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelZero].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Take -75% damage from Burn effects (rounded down)\n- Does not increase beyond 9 Stacks until all allies are at 9 Emotion Level Stacks\n- Gain 3 Stacks On Clash Win, On Heads Hit, and On Kill\n- Gain 1 Stack On Clash Lose, On Tails Hit, and on Ally Death\n- Turn End: If all allies are at 9 Emotion Level Stacks, gain 1 more Stack and increase Emotion Level stage
   PL: - Maks. wartość: 30\n- Obrażenia otrzymywane od efektu Oparzenie -75% (z zaokrągleniem w dół)\n- Nie rośnie powyżej 9, dopóki stadium emocji sojuszników nie ma wartości 9\n- Po wygranym starciu, przy trafieniu monetą z orłem i po zabiciu wroga rośnie o 3\n- Po przegranym starciu, przy trafieniu monetą z reszką i po śmierci sojusznika rośnie o 1\n- Jeśli na koniec tury wartość stadium emocji wszystkich sojuszników wynosi 9, zyskuje o 1 więcej i stadium emocji rośnie
687. [Status [EmotionLevelOne] — nazwa] 감정 1단계
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelOne].name
   kontekst: identyfikator statusu w tekstach: `[EmotionLevelOne]`
   limit: do 40 znaków
   EN: Emotion Level 1
   PL: Emocje - Stadium 1
688. [Status [EmotionLevelOne] — opis] - 최댓값 : 30\n- 최종 위력 +1\n- 화상 효과로 받는 피해량 -75% (소수점 버림)\n- 모든 아군의 감정 단계 수치가 19가 될 때까지 19 초과로 증가하지 않음\n- 합 승리 시, 코인 앞면 적중 시, 적 처치 시 3 증가\n- 합 패배, 코인 뒷면 적중 시, 아군 사망 시 1 증가\n- 턴 종료시 모든 아군의 감정 단계 수치가 19면, 1 추가로 얻고 감정 단계 증가\n\n[지정 사서 전용 효과]\n- 재 : 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelOne].desc
   limit: do 750 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Final Power +1\n- Take -75% damage from Burn effects (rounded down)\n- Does not increase beyond 19 Stacks until all allies are at 19 Emotion Level Stacks\n- Gain 3 Stacks On Clash Win, On Heads Hit, and On Kill\n- Gain 1 Stack On Clash Lose, On Tails Hit, and on Ally Death\n- Turn End: If all allies are at 19 Emotion Level Stacks, gain 1 more Stack and increase Emotion Level stage\n\n[Patron Librarian Exclusive Effect]\n- Ashes: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)
   PL: - Maks. wartość: 30\n- Moc końcowa +1\n- Obrażenia otrzymywane od efektu Oparzenie -75% (z zaokrągleniem w dół)\n- Nie rośnie powyżej 19, dopóki stadium emocji sojuszników nie ma wartości 19\n- Po wygranym starciu, przy trafieniu monetą z orłem i po zabiciu wroga rośnie o 3\n- Po przegranym starciu, przy trafieniu monetą z reszką i po śmierci sojusznika rośnie o 1\n- Jeśli na koniec tury wartość stadium emocji wszystkich sojuszników wynosi 19, zyskuje o 1 więcej i stadium emocji rośnie\n\n[Efekt tylko dla Bibliotekarza Piętra]\n- Popiół: po przyjęciu ciosu nakłada na atakującego Oparzenie 1~3. Po przyjęciu ciosu ma 40% szans, by na następną turę zyskać zdolność ‘przy trafieniu umiejętnością nakłada Oparzenie 1’ (nie kumuluje się)
689. [Status [EmotionLevelTwo] — nazwa] 감정 2단계
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelTwo].name
   kontekst: identyfikator statusu w tekstach: `[EmotionLevelTwo]`
   limit: do 40 znaków
   EN: Emotion Level 2
   PL: Emocje - Stadium 2
690. [Status [EmotionLevelTwo] — opis] - 최댓값 : 30\n- 최종 위력 +2\n- 화상 효과로 받는 피해량 -75% (소수점 버림)\n- 모든 아군의 감정 단계 수치가 29가 될 때까지 29 초과로 증가하지 않음\n- 합 승리 시, 코인 앞면 적중 시, 적 처치 시 3 증가\n- 합 패배, 코인 뒷면 적중 시, 아군 사망 시 1 증가\n- 턴 종료시 모든 아군의 감정 단계 수치가 29면, 1 추가로 얻고 감정 단계 증가\n\n[지정 사서 전용 효과]\n- 재 : 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)\n- 그리웠던 옛날의 포옹 : 합 승리 시 20% 확률로 대상에게 진동 폭발. 동일한 대상과 합을 할수록 확률이 증가함 (1합당 2%, 최대 50%)
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelTwo].desc
   limit: do 980 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Final Power +2\n- Take -75% damage from Burn effects (rounded down)\n- Does not increase beyond 29 Stacks until all allies are at 29 Emotion Level Stacks\n- Gain 3 Stacks On Clash Win, On Heads Hit, and On Kill\n- Gain 1 Stack On Clash Lose, On Tails Hit, and on Ally Death\n- Turn End: If all allies are at 29 Emotion Level Stacks, gain 1 more Stack and increase Emotion Level stage\n\n[Patron Librarian Exclusive Effect]\n- Ashes: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)\n- Nostalgic Embrace of the Old Days: On Clash Win, 20% chance to trigger Tremor Burst on target; chance increases with every Clash against the same target (2% for every Clash, max 50%)
   PL: - Maks. wartość: 30\n- Moc końcowa +2\n- Obrażenia otrzymywane od efektu Oparzenie -75% (z zaokrągleniem w dół)\n- Nie rośnie powyżej 29, dopóki wartość stadium emocji wszystkich sojuszników nie osiągnie 29\n- Po wygranym starciu, przy trafieniu monetą z orłem i po zabiciu wroga rośnie o 3\n- Po przegranym starciu, przy trafieniu monetą z reszką i po śmierci sojusznika rośnie o 1\n- Jeśli na koniec tury wartość stadium emocji wszystkich sojuszników wynosi 29, zyskuje o 1 więcej i stadium emocji rośnie\n\n[Efekt tylko dla Bibliotekarza Piętra]\n- Popiół: po przyjęciu ciosu nakłada na atakującego Oparzenie 1~3. Po przyjęciu ciosu ma 40% szans, by na następną turę zyskać zdolność ‘przy trafieniu umiejętnością nakłada Oparzenie 1’ (nie kumuluje się)\n- Uścisk z utęsknionych dni: po wygranym starciu 20% szans na wywołanie Wybuchu Drżenia u celu. Szansa rośnie z każdym starciem z tym samym celem (2% za starcie, maks. 50%)
691. [Status [EmotionLevelThree] — nazwa] 감정 3단계
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelThree].name
   kontekst: identyfikator statusu w tekstach: `[EmotionLevelThree]`
   limit: do 40 znaków
   EN: Emotion Level 3
   PL: Emocje - Stadium 3
692. [Status [EmotionLevelThree] — opis] - 최댓값 : 30\n- 최종 위력 +3\n- 화상 효과로 받는 피해량 -75% (소수점 버림)\n\n[지정 사서 전용 효과]\n- 재 : 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)\n- 그리웠던 옛날의 포옹 : 합 승리 시 20% 확률로 대상에게 진동 폭발. 동일한 대상과 합을 할수록 확률이 증가함 (1합당 2%, 최대 50%)\n- 식탐 : 자신의 공격 대상이 이번 턴에 피해를 받았다면, 적중 시 피해량이 1-3 증가하고, 체력을 2-5 회복함
   źródło: Bufs-walpu10.json :: dataList[id=EmotionLevelThree].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Final Power +3\n- Take -75% damage from Burn effects (rounded down)\n\n[Patron Librarian Exclusive Effect]\n- Ashes: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)\n- Nostalgic Embrace of the Old Days: On Clash Win, 20% chance to trigger Tremor Burst on target; chance increases with every Clash against the same target (2% for every Clash, max 50%)\n- Gluttony: If this unit's attack target has taken damage this turn, deal 1-3 additional damage On Hit and heal 2-5 HP
   PL: - Maks. wartość: 30\n- Moc końcowa +3\n- Obrażenia otrzymywane od efektu Oparzenie -75% (z zaokrągleniem w dół)\n\n[Efekt tylko dla Bibliotekarza Piętra]\n- Popiół: po przyjęciu ciosu nakłada na atakującego Oparzenie 1~3. Po przyjęciu ciosu ma 40% szans, by na następną turę zyskać zdolność ‘przy trafieniu umiejętnością nakłada Oparzenie 1’ (nie kumuluje się)\n- Uścisk z utęsknionych dni: po wygranym starciu 20% szans na wywołanie Wybuchu Drżenia u celu. Szansa rośnie z każdym starciem z tym samym celem (2% za starcie, maks. 50%)\n- Łakomstwo: jeśli cel ataku ma już w tej turze zadane obrażenia, przy trafieniu obrażenia +1-3 i odzyskuje 2-5 pkt HP
693. [Status [WalpuTenHard] — nazwa] 어려움 난이도
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenHard].name
   kontekst: identyfikator statusu w tekstach: `[WalpuTenHard]`
   limit: do 40 znaków
   EN: Hard Difficulty
   PL: Poziom Trudności Hard
694. [Status [WalpuTenHard] — opis] - 최대 체력 50% 증가\n- 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n- 공격 레벨 +3\n- 화상, 출혈, 진동, 파열, 침잠의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨\n- 출혈, 진동, 파열, 침잠으로 받는 피해량 -30%
   źródło: Bufs-walpu10.json :: dataList[id=WalpuTenHard].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max HP +50%\n- Remove the first Stagger Threshold\n- Offense Level +3\n- Max Potency cap for Burn, Bleed, Tremor, Rupture, Sinking: 30\n- Max Count cap for Burn, Bleed, Tremor, Rupture, Sinking: 10\n- Take -30% damage from Bleed, Tremor, Rupture, Sinking
   PL: - Maks. HP +50%\n- Usuwa pierwszy próg przełamania\n- Poziom ataku +3\n- Moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia kumuluje się maks. do 30, a licznik maks. do 10\n- Obrażenia otrzymywane od Krwawienia, Drżenia, Rozerwania i Zatonięcia -30%
695. [Status [HistoryAshes] — nazwa] 도서관의 책장 - 재
   źródło: Bufs-walpu10.json :: dataList[id=HistoryAshes].name
   kontekst: identyfikator statusu w tekstach: `[HistoryAshes]`
   limit: do 40 znaków
   EN: Pages of the Library - Ashes
   PL: Stronica z Biblioteki - Popiół
696. [Status [HistoryAshes] — opis] 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)
   źródło: Bufs-walpu10.json :: dataList[id=HistoryAshes].desc
   limit: do 200 znaków
   EN: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)
   PL: Po przyjęciu ciosu nakłada na atakującego Oparzenie 1~3. Po przyjęciu ciosu ma 40% szans, by na następną turę zyskać zdolność ‘przy trafieniu umiejętnością nakłada Oparzenie 1’ (nie kumuluje się)
697. [Status [HistoryAshes] — tekst klimatyczny] “까맣게 타버린 몸은 그 아이의 부서진 희망, 그럼에도 여전히 타오르는 촛불은 애정을 갈구하는 집착이라고 볼 수 있습니다.”
   źródło: Bufs-walpu10.json :: dataList[id=HistoryAshes].flavor
   limit: do 170 znaków
   EN: "The charred body represents the child's crumbled hope, while the ever-blazing flame represents the obsession for affection."
   PL: “Zwęglone na czarno ciało to jej strzaskana nadzieja, a wciąż płonącą świecę można uznać za obsesyjne łaknienie czułości.”
698. [Status [HistoryNostalgicEmbraceOfTheOldDays] — nazwa] 도서관의 책장 - 그리웠던 옛날의 포옹
   źródło: Bufs-walpu10.json :: dataList[id=HistoryNostalgicEmbraceOfTheOldDays].name
   kontekst: identyfikator statusu w tekstach: `[HistoryNostalgicEmbraceOfTheOldDays]`
   limit: do 80 znaków
   EN: Pages of the Library - Nostalgic Embrace of the Old Days
   PL: Stronica z Biblioteki - Uścisk z utęsknionych dni
699. [Status [HistoryNostalgicEmbraceOfTheOldDays] — opis] 합 승리 시 20% 확률로 대상에게 진동 폭발. 동일한 대상과 합을 할수록 확률이 증가함 (1합당 2%, 최대 50%)
   źródło: Bufs-walpu10.json :: dataList[id=HistoryNostalgicEmbraceOfTheOldDays].desc
   limit: do 190 znaków
   EN: On Clash Win, 20% chance to trigger Tremor Burst on target; chance increases with every Clash against the same target (2% for every Clash, max 50%)
   PL: Po wygranym starciu 20% szans na wywołanie Wybuchu Drżenia u celu. Szansa rośnie z każdym starciem z tym samym celem (2% za starcie, maks. 50%)
700. [Status [HistoryNostalgicEmbraceOfTheOldDays] — tekst klimatyczny] 테디가 누군가를 꽉 껴안고 있었죠. 테디는 포옹을 매우 좋아했거든요. 그런데 조금 이상했어요.
   źródło: Bufs-walpu10.json :: dataList[id=HistoryNostalgicEmbraceOfTheOldDays].flavor
   limit: do 120 znaków
   EN: Teddy was hugging someone tightly. Teddy loved hugs. But something was odd.
   PL: Teddy ściskał kogoś z całej siły. Teddy przecież uwielbiał się przytulać. Tylko że coś tu było nie tak.
701. [Status [HistoryGluttony] — nazwa] 도서관의 책장 - 식탐
   źródło: Bufs-walpu10.json :: dataList[id=HistoryGluttony].name
   kontekst: identyfikator statusu w tekstach: `[HistoryGluttony]`
   limit: do 50 znaków
   EN: Pages of the Library - Gluttony
   PL: Stronica z Biblioteki - Łakomstwo
702. [Status [HistoryGluttony] — opis] 자신의 공격 대상이 이번 턴에 피해를 받았다면, 적중 시 피해량이 1-3 증가하고, 체력을 2-5 회복함
   źródło: Bufs-walpu10.json :: dataList[id=HistoryGluttony].desc
   limit: do 140 znaków
   EN: If this unit's attack target has taken damage this turn, deal 1-3 additional damage On Hit and heal 2-5 HP
   PL: Jeśli cel ataku otrzymał już w tej turze obrażenia, przy trafieniu obrażenia +1-3 i odzyskuje 2-5 pkt HP
703. [Status [HistoryGluttony] — tekst klimatyczny] 요정들은 단지 고기를 좋아하는 괴물이었고, '보호하는' 행위는 고기의 신선도가 떨어지는 걸 방지하기 위해서였다.
   źródło: Bufs-walpu10.json :: dataList[id=HistoryGluttony].flavor
   limit: do 150 znaków
   EN: The fairies were no more than carnivorous monsters, and their "protection" was their method to keep the meat fresh.
   PL: Wróżki były zwykłymi mięsożernymi potworami, a całe ich ‘opiekowanie się’ służyło temu, żeby mięso nie straciło świeżości.
704. [Status [DawnOffice_LowMorale] — nazwa] 새벽 사무소
   źródło: Bufs-walpu10.json :: dataList[id=DawnOffice_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[DawnOffice_LowMorale]`
   limit: do 40 znaków
   EN: Dawn Office
   PL: Biuro Jutrzenka
705. [Status [DawnOffice_LowMorale] — opis] - 사기 저하\n- 화상이 있는 적에게 가하는 피해량 -5%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +5%
   źródło: Bufs-walpu10.json :: dataList[id=DawnOffice_LowMorale].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal -5% damage to enemies that have Burn\n- +5% to Stagger Threshold raised against enemies that have Tremor
   PL: - Niskie morale\n- Obrażenia zadawane wrogom z Oparzeniem -5%\n- Obrażenia przełamania zadawane wrogom z Drżeniem +5%
706. [Status [DawnOffice_Panic] — nazwa] 새벽 사무소
   źródło: Bufs-walpu10.json :: dataList[id=DawnOffice_Panic].name
   kontekst: identyfikator statusu w tekstach: `[DawnOffice_Panic]`
   (powtórzenie elementu 704 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
707. [Status [DawnOffice_Panic] — opis] - 패닉\n- 화상이 있는 적에게 가하는 피해량 -10%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +10%
   źródło: Bufs-walpu10.json :: dataList[id=DawnOffice_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Deal -10% damage to enemies that have Burn\n- +10% to Stagger Threshold raised against enemies that have Tremor
   PL: - Panika\n- Obrażenia zadawane wrogom z Oparzeniem -10%\n- Obrażenia przełamania zadawane wrogom z Drżeniem +10%
708. [Status [WedgeOffice_LowMorale] — nazwa] 쐐기 사무소
   źródło: Bufs-walpu10.json :: dataList[id=WedgeOffice_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[WedgeOffice_LowMorale]`
   (powtórzenie elementu 642 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
709. [Status [WedgeOffice_LowMorale] — opis] - 사기 저하\n- 크리티컬 피해량 -5%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +5%
   źródło: Bufs-walpu10.json :: dataList[id=WedgeOffice_LowMorale].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal -5% damage on Critical hit\n- +5% to Stagger Threshold raised against enemies that have Tremor
   PL: - Niskie morale\n- Obrażenia krytyczne -5%\n- Obrażenia przełamania zadawane wrogom z Drżeniem +5%
710. [Status [WedgeOffice_Panic] — nazwa] 쐐기 사무소
   źródło: Bufs-walpu10.json :: dataList[id=WedgeOffice_Panic].name
   kontekst: identyfikator statusu w tekstach: `[WedgeOffice_Panic]`
   (powtórzenie elementu 642 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
711. [Status [WedgeOffice_Panic] — opis] - 패닉\n- 크리티컬 피해량 -10%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +10%
   źródło: Bufs-walpu10.json :: dataList[id=WedgeOffice_Panic].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Deal -10% damage on Critical Hit\n- +10% to Stagger Threshold raised against enemies that have Tremor
   PL: - Panika\n- Obrażenia krytyczne -10%\n- Obrażenia przełamania zadawane wrogom z Drżeniem +10%
712. [Status [WaxWing_LowMorale] — nazwa] 밀랍날개
   źródło: Bufs-walpu10.json :: dataList[id=WaxWing_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[WaxWing_LowMorale]`
   limit: do 40 znaków
   EN: Waxen Pinion
   PL: Woskowe Skrzydła
713. [Status [WaxWing_LowMorale] — opis] - 사기 저하\n- 취약 1 얻음\n- 화상이 있는 적에게 가하는 피해량 +10%
   źródło: Bufs-walpu10.json :: dataList[id=WaxWing_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Fragile\n- Deal +10% damage to enemies that have Burn
   PL: - Niskie morale\n- Zyskuje Podatność 1\n- Obrażenia zadawane wrogom z Oparzeniem +10%
714. [Status [WaxWing_Panic] — nazwa] 밀랍날개
   źródło: Bufs-walpu10.json :: dataList[id=WaxWing_Panic].name
   kontekst: identyfikator statusu w tekstach: `[WaxWing_Panic]`
   (powtórzenie elementu 712 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
715. [Status [WaxWing_Panic] — opis] - 패닉\n- 취약 1 얻음\n- 화상이 있는 적에게 가하는 피해량 +25%
   źródło: Bufs-walpu10.json :: dataList[id=WaxWing_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Fragile\n- Deal +25% damage to enemies that have Burn
   PL: - Panika\n- Zyskuje Podatność 1\n- Obrażenia zadawane wrogom z Oparzeniem +25%

## Statusy i efekty bojowe — Bufs-walpu4
- plik gry: `Bufs-walpu4.json`

716. [Status [RedEyeFirst] — nazwa] 적안
   źródło: Bufs-walpu4.json :: dataList[id=RedEyeFirst].name
   kontekst: identyfikator statusu w tekstach: `[RedEyeFirst]`
   limit: do 40 znaków
   EN: Red Eyes
   PL: Czerwone Oczy
717. [Status [RedEyeFirst] — opis] - 기본 스킬 코인 효과의 출혈 부여 값 +1\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 적안\n· 2단계 (8~15) : 적안 - 경계\n· 3단계 (16~20) : 적안 - 포식\n- 버프를 강화하면 기본 스킬 코인 효과의 출혈 부여량이 강화 단계만큼 증가 (최대 3)
   źródło: Bufs-walpu4.json :: dataList[id=RedEyeFirst].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Skill Coin effects inflict +1 more Bleed\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Resource used by certain Skills for additional effects\n- Enhances the buff Stage based on Value\n· Stage 1 (1~7) : Red Eyes\n· Stage 2 (8~15) : Red Eyes - Alert\n· Stage 3 (16~20) : Red Eyes - Devouring\n- The amount of additional bleed inflicted by the first line of this buff is equal to the buff enhancement Stage (max 3)
   PL: - Wartość Krwawienia nakładanego efektami monet umiejętności bazowych +1\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Czerwone Oczy\n· Stopień 2 (8~15): Czerwone Oczy - Czujność\n· Stopień 3 (16~20): Czerwone Oczy - Pożeranie\n- Po wzmocnieniu Krwawienie nakładane efektami monet umiejętności bazowych rośnie o stopień wzmocnienia (maks. 3)
718. [Status [RedEyeSecond] — nazwa] 적안 - 경계
   źródło: Bufs-walpu4.json :: dataList[id=RedEyeSecond].name
   kontekst: identyfikator statusu w tekstach: `[RedEyeSecond]`
   limit: do 40 znaków
   EN: Red Eyes - Alert
   PL: Czerwone Oczy - Czujność
719. [Status [RedEyeSecond] — opis] - 기본 스킬 코인 효과의 출혈 부여 값 +2\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 적안\n· 2단계 (8~15) : 적안 - 경계\n· 3단계 (16~20) : 적안 - 포식\n- 버프를 강화하면 기본 스킬 코인 효과의 출혈 부여량이 강화 단계만큼 증가 (최대 3)
   źródło: Bufs-walpu4.json :: dataList[id=RedEyeSecond].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Skill Coin effects inflict +2 more Bleed\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Resource used by certain Skills for additional effects\n- Enhances the buff Stage based on Value\n· Stage 1 (1~7) : Red Eyes\n· Stage 2 (8~15) : Red Eyes - Alert\n· Stage 3 (16~20) : Red Eyes - Devouring\n- The amount of additional bleed inflicted by the first line of this buff is equal to the buff enhancement Stage (max 3)
   PL: - Wartość Krwawienia nakładanego efektami monet umiejętności bazowych +2\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Czerwone Oczy\n· Stopień 2 (8~15): Czerwone Oczy - Czujność\n· Stopień 3 (16~20): Czerwone Oczy - Pożeranie\n- Po wzmocnieniu Krwawienie nakładane efektami monet umiejętności bazowych rośnie o stopień wzmocnienia (maks. 3)
720. [Status [RedEyeThird] — nazwa] 적안 - 포식
   źródło: Bufs-walpu4.json :: dataList[id=RedEyeThird].name
   kontekst: identyfikator statusu w tekstach: `[RedEyeThird]`
   limit: do 40 znaków
   EN: Red Eyes - Devouring
   PL: Czerwone Oczy - Pożeranie
721. [Status [RedEyeThird] — opis] - 기본 스킬 코인 효과의 출혈 부여 값 +3\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 적안\n· 2단계 (8~15) : 적안 - 경계\n· 3단계 (16~20) : 적안 - 포식\n- 버프를 강화하면 기본 스킬 코인 효과의 출혈 부여량이 강화 단계만큼 증가 (최대 3)
   źródło: Bufs-walpu4.json :: dataList[id=RedEyeThird].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Skill Coin effects inflict +3 more Bleed\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Resource used by certain Skills for additional effects\n- Enhances the buff Stage based on Value\n· Stage 1 (1~7) : Red Eyes\n· Stage 2 (8~15) : Red Eyes - Alert\n· Stage 3 (16~20) : Red Eyes - Devouring\n- The amount of additional bleed inflicted by the first line of this buff is equal to the buff enhancement Stage (max 3)
   PL: - Wartość Krwawienia nakładanego efektami monet umiejętności bazowych +3\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Czerwone Oczy\n· Stopień 2 (8~15): Czerwone Oczy - Czujność\n· Stopień 3 (16~20): Czerwone Oczy - Pożeranie\n- Po wzmocnieniu Krwawienie nakładane efektami monet umiejętności bazowych rośnie o stopień wzmocnienia (maks. 3)
722. [Status [PenanceFirst] — nazwa] 참회
   źródło: Bufs-walpu4.json :: dataList[id=PenanceFirst].name
   kontekst: identyfikator statusu w tekstach: `[PenanceFirst]`
   limit: do 40 znaków
   EN: Penitence
   PL: Skrucha
723. [Status [PenanceFirst] — opis] - 참회를 얻는 기본 스킬 코인 적중 시, 2만큼 정신력 회복\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 턴 시작 시, 최대 체력의 (참회)%만큼 보호막을 얻음\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 참회\n· 2단계 (8~15) : 참회 - 경계\n· 3단계 (16~20) : 참회 - 고해\n- 버프를 강화하면 참회를 얻는 기본 스킬 코인 적중 시, (강화 단계 x 2)만큼 정신력 회복.
   źródło: Bufs-walpu4.json :: dataList[id=PenanceFirst].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 2 SP On Hit with Base Skill Coins that gain Penitence\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Turn Start: gain (Penitence)% of max HP as Shield\n- Resource used by certain Skills for additional effects\n- Enhances the buff Stage based on Value\n· Stage 1 (1~7) : Penitence\n· Stage 2 (8~15) : Penitence - Periphery\n· Stage 3 (16~20) : Penitence - Confession\n- The amount of SP healed by the first line of this buff is based on the enhancement Stage (enhancement Stage x 2)
   PL: - Przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje 2 pkt Poczytalności\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Na początku tury zyskuje Tarczę równą (Skrucha)% maks. HP\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Skrucha\n· Stopień 2 (8~15): Skrucha - Czujność\n· Stopień 3 (16~20): Skrucha - Spowiedź\n- Po wzmocnieniu przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje (stopień wzmocnienia x 2) pkt Poczytalności.
724. [Status [PenanceSecond] — nazwa] 참회 - 경계
   źródło: Bufs-walpu4.json :: dataList[id=PenanceSecond].name
   kontekst: identyfikator statusu w tekstach: `[PenanceSecond]`
   limit: do 40 znaków
   EN: Penitence - Periphery
   PL: Skrucha - Czujność
725. [Status [PenanceSecond] — opis] - 참회를 얻는 기본 스킬 코인 적중 시, 4만큼 정신력 회복\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 턴 시작 시, 최대 체력의 (참회)%만큼 보호막을 얻음\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 참회\n· 2단계 (8~15) : 참회 - 경계\n· 3단계 (16~20) : 참회 - 고해\n- 버프를 강화하면 참회를 얻는 기본 스킬 코인 적중 시, (강화 단계 x 2)만큼 정신력 회복.
   źródło: Bufs-walpu4.json :: dataList[id=PenanceSecond].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 4 SP On Hit with Base Skill Coins that gain Penitence\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Turn Start: gain (Penitence)% of max HP as Shield\n- Resource used by certain Skills for additional effects\n- Enhances the buff Stage based on Value\n· Stage 1 (1~7) : Penitence\n· Stage 2 (8~15) : Penitence - Periphery\n· Stage 3 (16~20) : Penitence - Confession\n- The amount of SP healed by the first line of this buff is based on the enhancement Stage (enhancement Stage x 2)
   PL: - Przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje 4 pkt Poczytalności\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Na początku tury zyskuje Tarczę równą (Skrucha)% maks. HP\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Skrucha\n· Stopień 2 (8~15): Skrucha - Czujność\n· Stopień 3 (16~20): Skrucha - Spowiedź\n- Po wzmocnieniu przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje (stopień wzmocnienia x 2) pkt Poczytalności.
726. [Status [PenanceThird] — nazwa] 참회 - 고해
   źródło: Bufs-walpu4.json :: dataList[id=PenanceThird].name
   kontekst: identyfikator statusu w tekstach: `[PenanceThird]`
   limit: do 40 znaków
   EN: Penitence - Confession
   PL: Skrucha - Spowiedź
727. [Status [PenanceThird] — opis] - 참회를 얻는 기본 스킬 코인 적중 시, 6만큼 정신력 회복\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 턴 시작 시, 최대 체력의 (참회)%만큼 보호막을 얻음\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 참회\n· 2단계 (8~15) : 참회 - 경계\n· 3단계 (16~20) : 참회 - 고해\n- 버프를 강화하면 참회를 얻는 기본 스킬 코인 적중 시, (강화 단계 x 2)만큼 정신력 회복.
   źródło: Bufs-walpu4.json :: dataList[id=PenanceThird].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 6 SP On Hit with Base Skill Coins that gain Penitence\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Turn Start: gain (Penitence)% of max HP as Shield\n- Resource used by certain Skills for additional effects\n- Enhances the buff Stage based on Value\n· Stage 1 (1~7) : Penitence\n· Stage 2 (8~15) : Penitence - Periphery\n· Stage 3 (16~20) : Penitence - Confession\n- The amount of SP healed by the first line of this buff is based on the enhancement Stage (enhancement Stage x 2)
   PL: - Przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje 6 pkt Poczytalności\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Na początku tury zyskuje Tarczę równą (Skrucha)% maks. HP\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Skrucha\n· Stopień 2 (8~15): Skrucha - Czujność\n· Stopień 3 (16~20): Skrucha - Spowiedź\n- Po wzmocnieniu przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje (stopień wzmocnienia x 2) pkt Poczytalności.
728. [Status [Emptiness] — nazwa] 하얗게 태워버렸군
   źródło: Bufs-walpu4.json :: dataList[id=Emptiness].name
   kontekst: identyfikator statusu w tekstach: `[Emptiness]`
   limit: do 40 znaków
   EN: Only Ashes Remain
   PL: Do Białego Popiołu
729. [Status [Emptiness] — opis] - 적안과 참회를 보유할 수 없음\n- 기본 스킬 효과로 적안 획득 시, 자신과 현재 체력 비율이 가장 낮은 아군의 체력을 자신의 최대 체력의 (적안 획득량)%만큼 회복 (턴 당 2회)\n- 기본 스킬 효과로 참회 획득 시, 자신과 현재 정신력이 가장 낮은 아군의 정신력을 (참회 획득량/2)만큼 회복 (턴 당 2회)\n- 턴 종료 시 효과 소멸됨
   źródło: Bufs-walpu4.json :: dataList[id=Emptiness].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Cannot maintain Red Eyes & Penitence\n- When gaining Red Eyes with Base Skill effects, heal self and 1 ally with the lowest HP percentage by (Red Eyes gained)% of this unit's max HP (2 times per turn)\n- When gaining Penitence with Base Skill effects, heal self and 1 ally with the least SP by ((Penitence gained)/2) SP (2 times per turn)\n- Turn End: this effect expires
   PL: - Nie może mieć Czerwonych Oczu ani Skruchy\n- Przy zyskaniu Czerwonych Oczu z efektu umiejętności bazowej ta jednostka i sojusznik z najniższym obecnie procentem HP odzyskują HP równe (zyskana wartość Czerwonych Oczu)% maks. HP tej jednostki (2 razy na turę)\n- Przy zyskaniu Skruchy z efektu umiejętności bazowej ta jednostka i sojusznik z najniższą obecnie Poczytalnością odzyskują (zyskana wartość Skruchy/2) pkt Poczytalności (2 razy na turę)\n- Efekt znika na koniec tury
730. [Status [SinkingWhite] — nazwa] 나비
   źródło: Bufs-walpu4.json :: dataList[id=SinkingWhite].name
   kontekst: identyfikator statusu w tekstach: `[SinkingWhite]`
   limit: do 40 znaków
   EN: Butterfly
   PL: Motyl
731. [Status [SinkingWhite] — opis] - 특수 침잠\n- 기본값 : 0, 최댓값 : 15\n- 피격 시 공격자의 정신력을 {2}만큼 회복.\n- 피격 시 정신력이 0 미만이면, {3}만큼 우울 피해를 받음.\n- 턴 종료 시 이 효과의 죽은나비 0으로 초기화, 이 효과의 산나비(위력)만큼 침잠 부여 후 산나비가 죽은나비(횟수)로 변환.\n- 산나비와 죽은나비가 모두 0이 되면 효과가 제거됨.
   źródło: Bufs-walpu4.json :: dataList[id=SinkingWhite].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: {2}, {3}, \n
   EN: - Unique Sinking\n- Base Value: 0, Max Value: 15\n- When hit, the attacker heals {2} SP.\n- When hit, and if this unit's SP is at less than 0, take {3} Gloom damage.\n- Turn End: Reset The Departed of this effect to 0; gain Sinking equal to The Living(Potency) and convert The Living into The Departed(Count).\n- This effect expires when both The Living and The Departed reach 0.
   PL: - Specjalne Zatonięcie\n- Wartość bazowa: 0, maks. wartość: 15\n- Po przyjęciu ciosu atakujący odzyskuje {2} pkt Poczytalności.\n- Jeśli po przyjęciu ciosu Poczytalność jest poniżej 0, otrzymuje {3} pkt obrażeń od Przygnębienia.\n- Na koniec tury Martwe Motyle tego efektu wracają do 0, nakłada Zatonięcie równe Żywym Motylom (moc), po czym Żywe Motyle zmieniają się w Martwe (licznik).\n- Efekt znika, gdy Żywe i Martwe Motyle spadną do 0.
732. [Status [SinkingBlack] — nazwa] 구버전 효과
   źródło: Bufs-walpu4.json :: dataList[id=SinkingBlack].name
   kontekst: identyfikator statusu w tekstach: `[SinkingBlack]`
   limit: do 40 znaków
   EN: !!!OUDATED EFFECT!!!
   PL: Efekt ze Starej Wersji
733. [Status [BulletLament] — nazwa] 산나비·죽은나비
   źródło: Bufs-walpu4.json :: dataList[id=BulletLament].name
   kontekst: identyfikator statusu w tekstach: `[BulletLament]`
   limit: do 40 znaków
   EN: The Living & The Departed
   PL: Żywe i Martwe Motyle
734. [Status [BulletLament] — opis] - 특수 탄환\n- 위력 + 횟수의 최댓값 : 20\n- 특정 스킬 사용 시 소모.\n- 소모 시 이 효과의 산나비(위력)와 죽은나비(횟수)를 무작위로 소모.\n- 소모 시 수치가 부족한 경우, 공격이 취소됨.
   źródło: Bufs-walpu4.json :: dataList[id=BulletLament].desc
   limit: do 260 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- Potency + Count = Max 20\n- Consumed for certain Skills.\n- When consumed, randomly selected between The Living(Potency) or The Departed(Count).\n- Some attacks cancel if lacking Ammo.
   PL: - Specjalna Amunicja\n- Maks. suma mocy i licznika: 20\n- Zużywana przy użyciu określonych umiejętności.\n- Zużywa losowo Żywe Motyle (moc) i Martwe Motyle (licznik) tego efektu.\n- Jeśli przy zużyciu brakuje wartości, atak zostaje anulowany.
735. [Status [TrainTeamCaptain] — nazwa] 교육팀 팀장
   źródło: Bufs-walpu4.json :: dataList[id=TrainTeamCaptain].name
   kontekst: identyfikator statusu w tekstach: `[TrainTeamCaptain]`
   limit: do 40 znaków
   EN: Training Team Captain
   PL: Szef Zespołu Szkoleniowego
736. [Status [TrainTeamCaptain] — opis] 해당 캐릭터의 슬롯 +1\n1스킬 수량 -1, 3스킬 수량 +1\n턴 시작 시 정신력 15 회복\n자신이 스킬로 화상, 출혈, 파열, 침잠, 진동을 부여할 때, 부여값 +1(특수 상태이상 포함)\n자신이 스킬로 호흡, 충전(특수 충전)을 얻을 때, 부여값 +1\n적 처치시 적을 처치한 속성의 EGO 자원 +2, 모든 속성의 EGO 자원 +1
   źródło: Bufs-walpu4.json :: dataList[id=TrainTeamCaptain].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skill Slot +1\nModify Skill pool: Gain 1 use of Skill 3, but lose 1 use of Skill 1\nTurn Start: heal 15 SP\nIncrease the amount of Burn, Bleed, Rupture, Sinking, or Tremor inflicted by +1 (including 'Unique Status Effects')\nIncrease the amount of Poise or Charge(including 'Unique Charge') gained by +1\nOn Kill, Gain +2 E.G.O resource to the Affinity of the Skill that defeated the enemy; gain +1 E.G.O resource to rest of the Affinities
   PL: Sloty tej postaci +1\nUmiejętność 1: -1 szt., Umiejętność 3: +1 szt.\nNa początku tury odzyskuje 15 pkt Poczytalności\nGdy nakłada umiejętnością Oparzenie, Krwawienie, Rozerwanie, Zatonięcie lub Drżenie, nakładana wartość +1 (w tym specjalne statusy)\nGdy zyskuje umiejętnością Oddech lub Ładunek (specjalny Ładunek), zyskiwana wartość +1\nPo zabiciu wroga zyskuje 2 zasoby E.G.O typu, którym zginął, i po 1 zasobie E.G.O każdego typu
737. [Status [VioletUnderstand] — nazwa] 이해
   źródło: Bufs-walpu4.json :: dataList[id=VioletUnderstand].name
   kontekst: identyfikator statusu w tekstach: `[VioletUnderstand]`
   limit: do 40 znaków
   EN: Understanding
   PL: Zrozumienie
738. [Status [VioletUnderstand] — opis] 스택당 가하는 피해량 +5%\n스택당 받는 피해량 + 5%\n(최댓값 : 5)
   źródło: Bufs-walpu4.json :: dataList[id=VioletUnderstand].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +5% damage per Stack\n- Take +5% damage per Stack\n(max value : 5)
   PL: Za każdy punkt wartości zadawane obrażenia +5%\nZa każdy punkt wartości otrzymywane obrażenia +5%\n(Maks. wartość: 5)
739. [Status [MentalCrack] — nazwa] 정신 균열
   źródło: Bufs-walpu4.json :: dataList[id=MentalCrack].name
   kontekst: identyfikator statusu w tekstach: `[MentalCrack]`
   limit: do 40 znaków
   EN: Mental Fracture
   PL: Pęknięcie Psychiki
740. [Status [MentalCrack] — opis] 스택당 정신력 감소 효율 +1 (최대 5)\n5스택에 도달하면 스택이 소멸하고 정신력 10 피해\n턴 당 스택 1 감소
   źródło: Bufs-walpu4.json :: dataList[id=MentalCrack].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: SP Loss Efficiency +1 per Stack (max 5)\nExpires when it reaches 5 Stack, and take 10 SP damage\nLose 1 Stack per turn
   PL: Za każdy punkt wartości utrata Poczytalności +1 (maks. 5)\nPo osiągnięciu 5 efekt znika i zadaje 10 pkt obrażeń Poczytalności\nWartość maleje o 1 na turę
741. [Status [ImpendingCollapse] — nazwa] 붕괴 임박
   źródło: Bufs-walpu4.json :: dataList[id=ImpendingCollapse].name
   kontekst: identyfikator statusu w tekstach: `[ImpendingCollapse]`
   limit: do 40 znaków
   EN: Imminent Decay
   PL: Nieuchronny Rozpad
742. [Status [ImpendingCollapse] — opis] 턴 종료 시 스택 1 감소\n턴 시작 시 스택이 1 이하면, 특수 스킬을 사용함
   źródło: Bufs-walpu4.json :: dataList[id=ImpendingCollapse].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Lose 1 Stack\nTurn Start: At 1- Stack, use a special Skill
   PL: Na koniec tury wartość maleje o 1\nJeśli na początku tury wartość wynosi najwyżej 1, używa specjalnej umiejętności
743. [Status [ReloadLament] — nazwa] 재장전
   źródło: Bufs-walpu4.json :: dataList[id=ReloadLament].name
   kontekst: identyfikator statusu w tekstach: `[ReloadLament]`
   limit: do 40 znaków
   EN: Reload
   PL: Przeładowanie
744. [Status [ReloadLament] — opis] - 정신력을 ((30 - 보유한 산나비·죽은나비)/2)만큼 소모. (소수점 버림)\n- 보유한 산나비·죽은나비를 0으로 만들고, 산나비·죽은나비를 합하여 최댓값만큼 '죽어가는나비를본다.' 패시브의 확률에 따라 얻음.\n- 재장전 시 산나비와 죽은나비를 최소 1씩 얻음.
   źródło: Bufs-walpu4.json :: dataList[id=ReloadLament].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Consume (30 - (The Living + The Departed))/2 SP. (rounded down)\n- Reset both The Living and The Departed values on self to 0, and gain the max value of their sum based on the probabilities listed in the Passive 'ISeeTheDyingButterfly.'\n- On Reload, gain at least 1 of The Living and The Departed.
   PL: - Zużywa ((30 - posiadane Żywe i Martwe Motyle)/2) pkt Poczytalności. (z zaokrągleniem w dół)\n- Zeruje posiadane Żywe i Martwe Motyle, po czym zyskuje je w łącznej liczbie równej maks. wartości, zgodnie z szansami z pasywki ‘Widok umierającego motyla’.\n- Przy przeładowaniu zyskuje co najmniej po 1 Żywym i Martwym Motylu.

## Statusy i efekty bojowe — Bufs-walpu5
- plik gry: `Bufs-walpu5.json`

745. [Status [Smoke] — nazwa] 연기
   źródło: Bufs-walpu5.json :: dataList[id=Smoke].name
   kontekst: identyfikator statusu w tekstach: `[Smoke]`
   limit: do 40 znaków
   EN: Smoke
   PL: Dym
746. [Status [Smoke] — opis] - 위력 최댓값: 10\n- 횟수 최댓값: 5\n- 수치가 9 이상이면, 최종 위력 +1\n- 수치당 받는 피해량 +5%\n- 턴 종료 시 횟수 1 감소
   źródło: Bufs-walpu5.json :: dataList[id=Smoke].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Potency: 10\n- Max Count: 5\n- At 9+ Potency, Final Power +1\n- Take +5% damage for every Potency\n- Lose 1 Count at Turn End
   PL: - Maks. moc: 10\n- Maks. licznik: 5\n- Przy wartości 9 lub więcej moc końcowa +1\n- Za każdy punkt wartości otrzymywane obrażenia +5%\n- Na koniec tury licznik -1
747. [Status [Church_LowMorale] — nazwa] 교단
   źródło: Bufs-walpu5.json :: dataList[id=Church_LowMorale].name
   kontekst: identyfikator statusu w tekstach: `[Church_LowMorale]`
   limit: do 40 znaków
   EN: The Church
   PL: Kościół
748. [Status [Church_LowMorale] — opis] - 사기저하\n- 전투 중 연기 혹은 연기 횟수를 얻을 때, 추가로 1 얻음.\n- 턴 시작 시 취약 3, 피해량 증가 2, 수비 위력 증가 1 얻음
   źródło: Bufs-walpu5.json :: dataList[id=Church_LowMorale].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 additional Smoke or Smoke Count when gaining them\n- Turn Start: gain 3 Fragility, 2 Damage Up, and 1 Defense Power Up
   PL: - Niskie morale\n- Gdy w walce zyskuje Dym lub licznik Dymu, zyskuje o 1 więcej.\n- Na początku tury zyskuje Podatność 3, Wzrost Obrażeń 2 i Wzrost Mocy Obrony 1
749. [Status [Church_Panic] — nazwa] 교단
   źródło: Bufs-walpu5.json :: dataList[id=Church_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Church_Panic]`
   (powtórzenie elementu 747 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
750. [Status [Church_Panic] — opis] - 패닉\n- 전투 중 연기 혹은 연기 횟수를 얻을 때, 추가로 2 얻음.\n- 턴 시작 시 취약 3, 피해량 증가 4, 수비 위력 증가 2 얻음
   źródło: Bufs-walpu5.json :: dataList[id=Church_Panic].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 additional Smoke or Smoke Count when gaining them\n- Turn Start: gain 3 Fragility, 4 Damage Up, and 2 Defense Power Up
   PL: - Panika\n- Gdy w walce zyskuje Dym lub licznik Dymu, zyskuje o 2 więcej.\n- Na początku tury zyskuje Podatność 3, Wzrost Obrażeń 4 i Wzrost Mocy Obrony 2
751. [Status [MeatGearForce] — nazwa] 고기 톱니:강제
   źródło: Bufs-walpu5.json :: dataList[id=MeatGearForce].name
   kontekst: identyfikator statusu w tekstach: `[MeatGearForce]`
   limit: do 40 znaków
   EN: Meat Gear: Coercion
   PL: Mięsne Tryby: Przymus
752. [Status [MeatGearForce] — opis] - 체력이 1이 되더라도 전투 중에 죽지않음.\n- 턴 종료시 체력이 1 이라면, 사망함.
   źródło: Bufs-walpu5.json :: dataList[id=MeatGearForce].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - HP does not drop below 1 HP during the Combat Phase.\n- This unit dies if it has 1 HP at Turn End.
   PL: - W trakcie walki nie ginie, nawet gdy HP spadnie do 1.\n- Ginie, jeśli na koniec tury ma 1 pkt HP.
753. [Status [AllSetForShooting] — nazwa] 사격 준비 만전
   źródło: Bufs-walpu5.json :: dataList[id=AllSetForShooting].name
   kontekst: identyfikator statusu w tekstach: `[AllSetForShooting]`
   limit: do 40 znaków
   EN: Ready to Fire
   PL: Pełna Gotowość do Strzału
754. [Status [AllSetForShooting] — opis] - 스킬 슬롯 수 +1\n- 스킬 3 수량 +1, 대신 스킬 1 수량 -1\n- 사용하는 기본 공격 스킬에서 탄환을 소모하는 수만큼 피해량 +10%\n- 사용하는 공격 스킬에서 탄환을 얻는 스킬은 현재 보유한 마탄만큼 피해량 +10% (가장 높은 피해량 증가가 반영됨)\n- 스킬로 적 처치 시 자신을 포함하여 정신력이 가장 낮은 아군 2명 정신력 25 회복, 적을 처치한 스킬 속성의 E.G.O 자원 +2, 나머지 속성의 E.G.O 자원 +1
   źródło: Bufs-walpu5.json :: dataList[id=AllSetForShooting].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Modify Skill pool: Gain 1 use of Skill 3, but lose 1 use of Skill 1\n- Deal +10% damage for every Ammo the Base Attack Skill spends\n- Attack Skills that gain Ammo deal +10% damage for every Magic Bullet (applies whichever that has the highest damage gain)\n- On Kill with a Skill: heal 25 SP for 2 allies(including self) with the least SP; +2 E.G.O resources for the Affinity of the Skill that defeated the target; +1 E.G.O resource for all other Affinities
   PL: - Sloty umiejętności +1\n- Umiejętność 3: +1 szt., za to Umiejętność 1: -1 szt.\n- Obrażenia +10% za każdy punkt Amunicji zużywany przez używaną bazową umiejętność ataku\n- Używane umiejętności ataku dające Amunicję zadają o 10% więcej obrażeń za każdą posiadaną Zaczarowaną Kulę (liczy się najwyższy wzrost obrażeń)\n- Po zabiciu wroga umiejętnością 2 sojuszników z najniższą Poczytalnością (w tym ta jednostka) odzyskuje 25 pkt Poczytalności; zyskuje 2 zasoby E.G.O typu umiejętności, która zabiła, i po 1 zasobie pozostałych typów

## Statusy i efekty bojowe — Bufs-walpu6
- plik gry: `Bufs-walpu6.json`

755. [Status [ColdBlackTear] — nazwa] 차갑고 검은 눈물
   źródło: Bufs-walpu6.json :: dataList[id=ColdBlackTear].name
   kontekst: identyfikator statusu w tekstach: `[ColdBlackTear]`
   limit: do 40 znaków
   EN: Cold, Black Tears
   PL: Zimne, Czarne Łzy
756. [Status [ColdBlackTear] — opis] - 최댓값: 5\n- 턴 시작시 합 위력 감소 1 얻음\n- 이 효과가 있는 상태로 피격 시 정신력이 (스택 x 2)만큼 감소함 (턴 당 1회, 적중한 코인이 파괴되었다면 발동 하지 않음)\n- 이 효과가 증오의 여왕에 의해 감소되었다면, 정신력 5 회복\n- 이 효과로 감소하는 정신력은 -40 이하로 내려가지 않음
   źródło: Bufs-walpu6.json :: dataList[id=ColdBlackTear].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn Start: gain 1 Clash Power Down\n- If this unit is hit while it has this effect, lose (Stack x 2) SP (once per turn; does not activate when hit by a Cracked Coin)\n- If Queen of Hatred reduced this effect, heal 5 SP\n- This effect cannot reduce this unit's SP below -40
   PL: - Maks. wartość: 5\n- Na początku tury zyskuje Spadek Siły Starcia 1\n- Po przyjęciu ciosu z tym efektem Poczytalność maleje o (wartość x 2) (1 raz na turę; nie działa, jeśli moneta, która trafiła, została zniszczona)\n- Jeśli ten efekt zmniejszyła Królowa Nienawiści, odzyskuje 5 pkt Poczytalności\n- Ten efekt nie obniża Poczytalności poniżej -40
757. [Status [HelplessTear] — nazwa] 무력한 눈물
   źródło: Bufs-walpu6.json :: dataList[id=HelplessTear].name
   kontekst: identyfikator statusu w tekstach: `[HelplessTear]`
   limit: do 40 znaków
   EN: Helpless Tears
   PL: Bezsilne Łzy
758. [Status [HelplessTear] — opis] - 최댓값: 1\n- 공격 레벨 증가 3\n- 방어 레벨 감소 6\n- 모든 스킬의 가중치가 1 늘어남\n- 모든 스킬이 파괴 불가 코인이 됨\n- 침잠 위력 및 횟수 부여량 1 증가
   źródło: Bufs-walpu6.json :: dataList[id=HelplessTear].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Gain 3 Offense Levels\n- Lose 6 Defense Levels\n- All Skills gain +1 Atk Weight\n- All Skills become Unbreakable Coins\n- Inflict +1 more Sinking Potency and Count
   PL: - Maks. wartość: 1\n- Wzrost Poziomu Ataku 3\n- Spadek Poziomu Obrony 6\n- Waga ataku wszystkich umiejętności rośnie o 1\n- Monety wszystkich umiejętności stają się Niezniszczalnymi Monetami\n- Nakładana moc i licznik Zatonięcia +1
759. [Status [WornOutKnight] — nazwa] 닳디 닳은 기사
   źródło: Bufs-walpu6.json :: dataList[id=WornOutKnight].name
   kontekst: identyfikator statusu w tekstach: `[WornOutKnight]`
   limit: do 40 znaków
   EN: Weathered Knight
   PL: Wysłużony Rycerz
760. [Status [WornOutKnight] — opis] 이번 턴 동안 받는 피해량 +100%
   źródło: Bufs-walpu6.json :: dataList[id=WornOutKnight].desc
   limit: do 120 znaków
   EN: Take +100% damage this turn
   PL: W tej turze otrzymywane obrażenia +100%
761. [Status [WornOutKnight] — tekst klimatyczny] <color=#2e72b9>다른 이를 구함으로써 스스로를 구하고 싶었던 기사는, 이제 절망의 기사라는 불명예로 불리운 채, 다른 이들과 마찬가지로 사람들의 기억 속에서 사라져갔다.</color>
   źródło: Bufs-walpu6.json :: dataList[id=WornOutKnight].flavor
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <color=#2e72b9>, </color>
   EN: <color=#2e72b9>The knight who wanted to redeem herself by saving others was now dishonorably called the Knight of Despair; forgotten from the people's memory, just like the others.</color>
   PL: <color=#2e72b9>Rycerka, która pragnęła ocalić siebie, ocalając innych, nosi dziś niesławne miano Rycerza Rozpaczy i jak wszyscy przed nią zaciera się w ludzkiej pamięci.</color>
762. [Status [SignOfDespair] — nazwa] 절망의 가호
   źródło: Bufs-walpu6.json :: dataList[id=SignOfDespair].name
   kontekst: identyfikator statusu w tekstach: `[SignOfDespair]`
   limit: do 40 znaków
   EN: Blessing of Despair
   PL: Błogosławieństwo Rozpaczy
763. [Status [SignOfDespair] — opis] 공격 종료 시 차갑고 검은 눈물이 없는 대상이 있을 경우, 다음 턴에 해제됨\n\n합 위력 증가 1, 피해량 증가 1 얻음\n차갑고 검은 눈물 부여량 1 증가
   źródło: Bufs-walpu6.json :: dataList[id=SignOfDespair].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack End: If there are targets without Cold, Black Tears, removes this effect next turn\n\nGain 1 Clash Power Up and 1 Damage Up\nInflict +1 more Cold, Black Tears
   PL: Jeśli po ataku jest cel bez efektu ‘Zimne, Czarne Łzy’, znika w następnej turze\n\nZyskuje Wzrost Siły Starcia 1 i Wzrost Obrażeń 1\nNakładana wartość Zimnych, Czarnych Łez +1
764. [Status [CollapsedPride] — nazwa] 무너져 내린 긍지
   źródło: Bufs-walpu6.json :: dataList[id=CollapsedPride].name
   kontekst: identyfikator statusu w tekstach: `[CollapsedPride]`
   limit: do 40 znaków
   EN: Crumbled Pride
   PL: Zdruzgotana Duma
765. [Status [CollapsedPride] — opis] 닳디 닳은 기사 패시브에서 사용됨
   źródło: Bufs-walpu6.json :: dataList[id=CollapsedPride].desc
   limit: do 120 znaków
   EN: Used for "Weathered Knight" Passive
   PL: Używane w pasywce ‘Wysłużony rycerz’
766. [Status [CollapsedPride] — tekst klimatyczny] <color=#2e72b9>남은 건 닳디 닳은 기사라는 볼품없는 긍지 하나뿐이다.</color>
   źródło: Bufs-walpu6.json :: dataList[id=CollapsedPride].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#2e72b9>, </color>
   EN: <color=#2e72b9>All that remains is the hollow pride of a weathered knight.</color>
   PL: <color=#2e72b9>Pozostała tylko jedna, żałosna duma: bycie wysłużonym rycerzem.</color>
767. [Status [FailedToAssistQueen] — nazwa] 내가… 무슨 쓸모…야?
   źródło: Bufs-walpu6.json :: dataList[id=FailedToAssistQueen].name
   kontekst: identyfikator statusu w tekstach: `[FailedToAssistQueen]`
   limit: do 40 znaków
   EN: What use... am I...?
   PL: Po co… ja komu… jestem?
768. [Status [FailedToAssistQueen] — opis] - 최댓값: 1\n- 공격 레벨 감소 3\n- 방어 레벨 감소 3
   źródło: Bufs-walpu6.json :: dataList[id=FailedToAssistQueen].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Lose 3 Offense Levels\n- Lose 3 Defense Levels
   PL: - Maks. wartość: 1\n- Spadek Poziomu Ataku 3\n- Spadek Poziomu Obrony 3
769. [Status [UsedTooMuchPower] — nazwa] 힘을 너무 많이 썼나봐
   źródło: Bufs-walpu6.json :: dataList[id=UsedTooMuchPower].name
   kontekst: identyfikator statusu w tekstach: `[UsedTooMuchPower]`
   limit: do 40 znaków
   EN: I used too much power
   PL: Chyba Zużyłam za Dużo Mocy
770. [Status [UsedTooMuchPower] — opis] - 최댓값: 1\n- 턴 종료 시 전투에서 이탈함
   źródło: Bufs-walpu6.json :: dataList[id=UsedTooMuchPower].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Turn End: escapes from the Encounter
   PL: - Maks. wartość: 1\n- Na koniec tury opuszcza walkę
771. [Status [UsedTooMuchPower] — tekst klimatyczny] <color=#ff3d8f>힘이 다해 움직일 수 없다</color>
   źródło: Bufs-walpu6.json :: dataList[id=UsedTooMuchPower].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff3d8f>, </color>
   EN: <color=#ff3d8f>Exhausted and unable to move.</color>
   PL: <color=#ff3d8f>Siły się wyczerpały, nie da się ruszyć</color>
772. [Status [ChasingArcana] — nazwa] 영창 - 아르카나 슬레이브
   źródło: Bufs-walpu6.json :: dataList[id=ChasingArcana].name
   kontekst: identyfikator statusu w tekstach: `[ChasingArcana]`
   limit: do 40 znaków
   EN: Chanting - Arcana Slave
   PL: Inkantacja - Arcana Slave
773. [Status [ChasingArcana] — opis] - 최댓값: 3\n- 턴 시작 시 1 증가\n- 스택이 3이 되면, 다음 턴에 속도 20을 얻고 아르카나 슬레이브를 사용함
   źródło: Bufs-walpu6.json :: dataList[id=ChasingArcana].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Gain 1 at Turn Start\n- At 3 Stack, gains 20 Speed and uses ARCANA SLAVE next turn
   PL: - Maks. wartość: 3\n- Na początku tury rośnie o 1\n- Gdy osiągnie 3, w następnej turze zyskuje 20 szybkości i używa Arcana Slave
774. [Status [PowerOfLoveAndJustice] — nazwa] 사랑/정의
   źródło: Bufs-walpu6.json :: dataList[id=PowerOfLoveAndJustice].name
   kontekst: identyfikator statusu w tekstach: `[PowerOfLoveAndJustice]`
   limit: do 40 znaków
   EN: Love/Justice
   PL: Miłość/Sprawiedliwość
775. [Status [PowerOfLoveAndJustice] — opis] - 위력 당 파열 위력 부여량 1 증가
   źródło: Bufs-walpu6.json :: dataList[id=PowerOfLoveAndJustice].desc
   limit: do 120 znaków
   EN: - For every Stack, inflict +1 more Rupture Potency
   PL: - Za każdy punkt mocy nakładana moc Rozerwania +1
776. [Status [CentralCommandTeamCaptain] — nazwa] 중앙본부팀 팀장
   źródło: Bufs-walpu6.json :: dataList[id=CentralCommandTeamCaptain].name
   kontekst: identyfikator statusu w tekstach: `[CentralCommandTeamCaptain]`
   limit: do 40 znaków
   EN: Central Command Team Captain
   PL: Szef Zespołu Centrali
777. [Status [CentralCommandTeamCaptain] — opis] - 해당 캐릭터의 슬롯 +1, 1스킬 수량 -1, 3스킬 수량 +1\n- 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동 위력을 부여할 때, 부여값 +1 (특수 상태이상 포함)\n- 자신이 스킬로 호흡 위력, 충전 횟수(특수 충전 포함)를 얻을 때, 획득값 +1\n- 패닉 및 침식 상태를 무시하고, 다음 턴에 정신력 0이 됨 (전투 당 1회)\n- 공격 가중치가 2 이상인 기본 스킬의 피해량 +30%\n- 적 처치시 적을 처치한 속성의 EGO 자원 +2, 모든 속성의 EGO 자원 +1
   źródło: Bufs-walpu6.json :: dataList[id=CentralCommandTeamCaptain].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Modify Skill pool: Gain 1 use of Skill 3, but lose 1 use of Skill 1\n- Increase the amount of Burn, Bleed, Rupture, Sinking, or Tremor Potency inflicted with Skills by +1 (including 'Unique Status Effects')\n- Increase the amount of Poise Potency or Charge Count(including 'Unique Charge') gained from Skills by +1\n- Instead of Panicking or Corroding, reset SP to 0 next turn (once per Encounter)\n- Base Attack Skills with 2+ Atk Weight deal +30% damage\n- On Kill, Gain +2 E.G.O resource to the Affinity of the Skill that defeated the enemy; gain +1 E.G.O resource to rest of the Affinities
   PL: - Sloty tej postaci +1, Umiejętność 1: -1 szt., Umiejętność 3: +1 szt.\n- Gdy nakłada umiejętnością moc Oparzenia, Krwawienia, Rozerwania, Zatonięcia lub Drżenia, nakładana wartość +1 (w tym specjalne statusy)\n- Gdy zyskuje umiejętnością moc Oddechu lub licznik Ładunku (w tym specjalnego), zyskiwana wartość +1\n- Ignoruje stan paniki i korozji, a w następnej turze Poczytalność wynosi 0 (1 raz na walkę)\n- Obrażenia umiejętności bazowych z wagą ataku co najmniej 2 +30%\n- Po zabiciu wroga zyskuje 2 zasoby E.G.O typu, którym zginął, i po 1 zasobie E.G.O każdego typu
778. [Status [BestWelfareTeamMember] — nazwa] 복지팀 우수 직원
   źródło: Bufs-walpu6.json :: dataList[id=BestWelfareTeamMember].name
   kontekst: identyfikator statusu w tekstach: `[BestWelfareTeamMember]`
   limit: do 40 znaków
   EN: Welfare Team Model Employee
   PL: Wzorowy Agent Zespołu Socjalnego
779. [Status [BestWelfareTeamMember] — opis] - 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동 위력을 부여할 때, 부여값 +1 (특수 상태이상 포함)\n- 패닉 및 침식 상태를 무시하고, 다음 턴에 정신력 0이 됨 (전투 당 1회)\n- 이 효과를 받는 게 로보토미 E.G.O::눈물로 벼려낸 검 로쟈라면, 매 턴 시작시 관통 피해량 증가 1 얻음
   źródło: Bufs-walpu6.json :: dataList[id=BestWelfareTeamMember].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When inflicting Burn, Bleed, Rupture, Sinking, and Tremor Potency with this unit's Skills, inflict +1 more of each (including 'Unique Status Effects')\n- Instead of Panicking or Corroding, reset this unit's SP to 0 next turn (once per Encounter)\n- If this effect is applied to Lobotomy E.G.O::The Sword Sharpened with Tears Rodion, gain 1 Pierce DMG Up at every Turn Start
   PL: - Gdy nakłada umiejętnością moc Oparzenia, Krwawienia, Rozerwania, Zatonięcia lub Drżenia, nakładana wartość +1 (w tym specjalne statusy)\n- Ignoruje stan paniki i korozji, a w następnej turze Poczytalność wynosi 0 (1 raz na walkę)\n- Jeśli ten efekt ma Lobotomy E.G.O::Miecz Hartowany Łzami Rodion, na początku każdej tury zyskuje Wzrost Obrażeń od Przebicia 1
780. [Status [ChasingArcanahard] — nazwa] 영창 - 아르카나 슬레이브
   źródło: Bufs-walpu6.json :: dataList[id=ChasingArcanahard].name
   kontekst: identyfikator statusu w tekstach: `[ChasingArcanahard]`
   (powtórzenie elementu 772 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
781. [Status [ChasingArcanahard] — opis] - 최댓값: 3\n- 턴 시작 시 1 증가\n- 스택이 3이 되면, 다음 턴에 속박을 20 얻고 아르카나 슬레이브를 사용함
   źródło: Bufs-walpu6.json :: dataList[id=ChasingArcanahard].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Gain 1 at Turn Start\n- At 3 Stack: next turn, gain 20 Bind and use ARCANA SLAVE
   PL: - Maks. wartość: 3\n- Na początku tury rośnie o 1\n- Gdy osiągnie 3, w następnej turze zyskuje Spętanie 20 i używa Arcana Slave
782. [Status [HystericGauge] — nazwa] 히스테리
   źródło: Bufs-walpu6.json :: dataList[id=HystericGauge].name
   kontekst: identyfikator statusu w tekstach: `[HystericGauge]`
   limit: do 40 znaków
   EN: Hysteria
   PL: Histeria
783. [Status [HystericGauge] — opis] - 기본값: 0\n- 최댓값: 3\n- 턴 종료 시\n· 정신력이 0 이상이면, 1 감소\n· 정신력이 0 미만이면, 1 증가
   źródło: Bufs-walpu6.json :: dataList[id=HystericGauge].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 0\n- Max Stack: 3\n- At Turn End...\n· At 0 or higher SP, lose 1 Stack\n· At less than 0 SP, gain 1 Stack
   PL: - Wartość bazowa: 0\n- Maks. wartość: 3\n- Na koniec tury\n· Przy Poczytalności 0 lub wyższej maleje o 1\n· Przy Poczytalności poniżej 0 rośnie o 1
784. [Status [MagicalGirlAppear] — nazwa] 마법소녀 등장!
   źródło: Bufs-walpu6.json :: dataList[id=MagicalGirlAppear].name
   kontekst: identyfikator statusu w tekstach: `[MagicalGirlAppear]`
   limit: do 40 znaków
   EN: Here Comes Magical Girl!
   PL: Wkracza Magiczna Dziewczyna!
785. [Status [MagicalGirlAppear] — opis] - 이번 턴에 사용하는 기본 공격 스킬이 더하기 코인 스킬로 변경됨\n\n- 자신의 사랑/증오당 기본 공격 스킬의 피해량 +3% (최대 15%)
   źródło: Bufs-walpu6.json :: dataList[id=MagicalGirlAppear].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - For this turn, this unit uses Plus Coin Base Attack Skills\n\n- Base Attack Skills deal +3% damage for every Love/Hate on self (max 15%)
   PL: - Bazowe umiejętności ataku używane w tej turze zmieniają się w umiejętności z monetami dodatnimi\n\n- Obrażenia bazowych umiejętności ataku +3% za każdy punkt Miłości/Nienawiści na sobie (maks. 15%)
786. [Status [NoVillain] — nazwa] 역변-리버스드
   źródło: Bufs-walpu6.json :: dataList[id=NoVillain].name
   kontekst: identyfikator statusu w tekstach: `[NoVillain]`
   limit: do 50 znaków
   EN: Regressive Transformation - Reversed
   PL: Zwrot Wstecz - Reversed
787. [Status [NoVillain] — opis] - 이번 턴에 사용하는 기본 공격 스킬이 빼기 코인 스킬로 변경됨
   źródło: Bufs-walpu6.json :: dataList[id=NoVillain].desc
   limit: do 120 znaków
   EN: - For this turn, this unit uses Minus Coin Base Attack Skills
   PL: - Bazowe umiejętności ataku używane w tej turze zmieniają się w umiejętności z monetami ujemnymi
788. [Status [VillainMark] — nazwa] 악당 표식
   źródło: Bufs-walpu6.json :: dataList[id=VillainMark].name
   kontekst: identyfikator statusu w tekstach: `[VillainMark]`
   limit: do 40 znaków
   EN: Mark of Villainy
   PL: Znak Złoczyńcy
789. [Status [VillainMark] — opis] - 돈키호테의 공격에 받는 피해량 +10%\n\n- 턴마다 가장 먼저 부여 받은 대상에게만 부여됨
   źródło: Bufs-walpu6.json :: dataList[id=VillainMark].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take +10% damage from Don Quixote\n\n- Applies only to the first target to receive the effect in each turn
   PL: - Obrażenia otrzymywane od ataków Don Quixote +10%\n\n- Nakładany tylko na cel, który w danej turze otrzymał go jako pierwszy
790. [Status [ArcanaQueenOfHate] — nazwa] 매지컬 아르카나
   źródło: Bufs-walpu6.json :: dataList[id=ArcanaQueenOfHate].name
   kontekst: identyfikator statusu w tekstach: `[ArcanaQueenOfHate]`
   limit: do 40 znaków
   EN: Magical Arcana
   PL: Magical Arcana
791. [Status [ArcanaQueenOfHate] — opis] - 최댓값: 3\n- 자신의 기본 공격 스킬의  피해량 +(수치 X 5)%\n- 턴 종료 시 수치가 3이고 정신력이 -25이상이면, 정신력이 -25가 됨
   źródło: Bufs-walpu6.json :: dataList[id=ArcanaQueenOfHate].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Base Attack Skills deal +(Stack x 5)% damage\n- Turn End: At 3 Stack and with -25 or higher SP, change SP to -25
   PL: - Maks. wartość: 3\n- Obrażenia własnych bazowych umiejętności ataku +(wartość x 5)%\n- Jeśli na koniec tury wartość wynosi 3, a Poczytalność -25 lub więcej, Poczytalność zmienia się na -25
792. [Status [ThePowerOfLoveAndHate] — nazwa] 사랑/증오
   źródło: Bufs-walpu6.json :: dataList[id=ThePowerOfLoveAndHate].name
   kontekst: identyfikator statusu w tekstach: `[ThePowerOfLoveAndHate]`
   limit: do 40 znaków
   EN: Love/Hate
   PL: Miłość/Nienawiść
793. [Status [ThePowerOfLoveAndHate] — opis] - 횟수 최댓값: 20\n- 특수 충전\n- 소모 시 특정 스킬의 능력이 상승함. 횟수를 최대 20까지 얻을 수 있음. 턴 종료 시 횟수 1 감소\n(충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)\n\n<color=#1aece7>횟수 누적 소모량: {2}</color>
   źródło: Bufs-walpu6.json :: dataList[id=ThePowerOfLoveAndHate].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: <color=#1aece7>, </color>, {2}, \n
   EN: - Max Count: 20\n- Unique Charge\n- Resource used by certain skills for additional effects. Its Count can go up to 20. Count lowers by 1 at the end of each turn.\n(Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency/Count)\n\n<color=#1aece7>Total Count consumed: {2}</color>
   PL: - Maks. licznik: 20\n- Specjalny Ładunek\n- Po zużyciu wzmacnia określone umiejętności. Licznik rośnie maks. do 20. Na koniec tury licznik -1\n(efekty zmieniające moc i licznik Ładunku działają tak samo)\n\n<color=#1aece7>Łącznie zużyty licznik: {2}</color>
794. [Status [MagicalGirlResponse] — nazwa] 마법소녀의 영창
   źródło: Bufs-walpu6.json :: dataList[id=MagicalGirlResponse].name
   kontekst: identyfikator statusu w tekstach: `[MagicalGirlResponse]`
   limit: do 40 znaków
   EN: Magical Girl's Chant
   PL: Inkantacja Magicznej Dziewczyny
795. [Status [MagicalGirlResponse] — opis] - 최댓값: 2\n- 이 효과를 얻으면, 공격 위력 증가 1, 피해량 증가 1 얻음\n- 자신의 충전 횟수를 증가하거나 충전 횟수를 소모하는 공격 스킬의 최종 위력 +1, 피해량 +10%\n- 턴 종료 시 1 감소
   źródło: Bufs-walpu6.json :: dataList[id=MagicalGirlResponse].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- When gaining this effect, gain 1 Attack Power Up and 1 Damage Up\n- This unit's Attack Skills that gain or consume Charge Count gain Final Power +1 and deal +10% damage\n- Reduced by 1 at Turn End
   PL: - Maks. wartość: 2\n- Po zyskaniu tego efektu zyskuje Wzrost Mocy Ataku 1 i Wzrost Obrażeń 1\n- Umiejętności ataku, które zwiększają lub zużywają licznik Ładunku na sobie: moc końcowa +1, obrażenia +10%\n- Na koniec tury maleje o 1
796. [Status [BlessingAlly] — nazwa] 가호
   źródło: Bufs-walpu6.json :: dataList[id=BlessingAlly].name
   kontekst: identyfikator statusu w tekstach: `[BlessingAlly]`
   limit: do 40 znaków
   EN: Blessing
   PL: Błogosławieństwo
797. [Status [BlessingAlly] — opis] - 턴 시작 시 정신력 8당, 지키는 검 1 얻음 (최대 5)\n- 합 종료 시, 대상에게 침잠 2 부여 (턴당 1회)\n- 피격 시, 공격한 대상에게 침잠 2 부여 (턴당 1회)\n- 정신력 20당, 이 버프 효과로 부여하는 침잠 위력 부여값 +1 (최대 2)\n- 사용하는 기본 스킬이 더하기 코인 스킬로 변경됨
   źródło: Bufs-walpu6.json :: dataList[id=BlessingAlly].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Protecting Sword for every 8 SP (max 5)\n- When Clash ends, inflict 2 Sinking (once per turn)\n- When hit, inflict 2 Sinking on the attacker (once per turn)\n- For every 20 SP, inflict +1 more Sinking Potency with above effects (max 2)\n- Replace this unit's Base Skills with Plus Coin Skills
   PL: - Na początku tury za każde 8 pkt Poczytalności zyskuje Strzegący Miecz 1 (maks. 5)\n- Po zakończeniu starcia nakłada na cel Zatonięcie 2 (1 raz na turę)\n- Po przyjęciu ciosu nakłada na atakującego Zatonięcie 2 (1 raz na turę)\n- Za każde 20 pkt Poczytalności moc Zatonięcia nakładana przez ten efekt +1 (maks. 2)\n- Używane umiejętności bazowe zmieniają się w umiejętności z monetami dodatnimi
798. [Status [ProtectiveSword] — nazwa] 지키는 검
   źródło: Bufs-walpu6.json :: dataList[id=ProtectiveSword].name
   kontekst: identyfikator statusu w tekstach: `[ProtectiveSword]`
   limit: do 40 znaków
   EN: Protecting Sword
   PL: Strzegący Miecz
799. [Status [ProtectiveSword] — opis] - 턴 시작 시, 수치 1당 방어 레벨 증가 1 얻음 (최대 5)\n- 턴 시작 시, 조작 패널에서 가장 왼쪽의 스킬 슬롯 도발치가 (수치 x 3)만큼 증가 (최대 15)\n- 최댓값 : 5\n- 턴 종료 시, 사라짐
   źródło: Bufs-walpu6.json :: dataList[id=ProtectiveSword].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Defense Level Up for every Stack (max 5)\n- Turn Start: +(Stack x 3) Aggro to the leftmost Skill Slot on the Dashboard (max 15)\n- Max Stack: 5\n- Expires at Turn End
   PL: - Na początku tury za każdy punkt wartości zyskuje Wzrost Poziomu Obrony 1 (maks. 5)\n- Na początku tury Prowokacja pierwszego slotu od lewej na panelu sterowania rośnie o (wartość x 3) (maks. 15)\n- Maks. wartość: 5\n- Znika na koniec tury
800. [Status [DespairAlly] — nazwa] 절망
   źródło: Bufs-walpu6.json :: dataList[id=DespairAlly].name
   kontekst: identyfikator statusu w tekstach: `[DespairAlly]`
   limit: do 40 znaków
   EN: Despair
   PL: Rozpacz
801. [Status [DespairAlly] — opis] - 턴 시작 시, 정신력 -8당 꿰뚫는 검 1 얻음 (최대 5)\n- 합 종료 시, 대상의 침잠 횟수 1 증가 (턴당 1회)\n- 기본 공격 스킬의 첫 번째 코인 적중 시, 대상의 침잠 횟수 1 증가 (턴당 1회)\n- 정신력 -20당, 이 버프 효과로 부여하는 침잠 횟수의 부여값 +1 (최대 2)\n- 사용하는 기본 스킬이 빼기 코인 스킬로 변경됨
   źródło: Bufs-walpu6.json :: dataList[id=DespairAlly].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Piercing Sword for every -8 SP (max 5)\n- When Clash ends, inflict +1 Sinking Count (once per turn)\n- On Hit with the first Coin of a Base Attack Skill, inflict +1 Sinking Count (once per turn)\n- For every -20 SP, inflict +1 more Sinking Count with above effects (max 2)\n- Replace this unit's Base Skills with Minus Coin Skills
   PL: - Na początku tury za każde -8 pkt Poczytalności zyskuje Przeszywający Miecz 1 (maks. 5)\n- Po zakończeniu starcia licznik Zatonięcia celu rośnie o 1 (1 raz na turę)\n- Po trafieniu pierwszą monetą bazowej umiejętności ataku licznik Zatonięcia celu rośnie o 1 (1 raz na turę)\n- Za każde -20 pkt Poczytalności licznik Zatonięcia nakładany przez ten efekt +1 (maks. 2)\n- Używane umiejętności bazowe zmieniają się w umiejętności z monetami ujemnymi
802. [Status [PenetratingSword] — nazwa] 꿰뚫는 검
   źródło: Bufs-walpu6.json :: dataList[id=PenetratingSword].name
   kontekst: identyfikator statusu w tekstach: `[PenetratingSword]`
   limit: do 40 znaków
   EN: Piercing Sword
   PL: Przeszywający Miecz
803. [Status [PenetratingSword] — opis] - 턴 시작 시, 수치 1당 공격 레벨 증가 1 얻음 (최대 5)\n- 턴 시작 시, 모든 스킬 슬롯의 도발치가 (수치 x 0.15)만큼 감소 (최대 0.75)\n- 최댓값 : 5\n- 턴 종료 시, 사라짐
   źródło: Bufs-walpu6.json :: dataList[id=PenetratingSword].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Offense Level Up for every Stack (max 5)\n- Turn Start: -(Stack x 0.15) Aggro to all Skill Slots on the Dashboard (max 0.75)\n- Max Stack: 5\n- Expires at Turn End
   PL: - Na początku tury za każdy punkt wartości zyskuje Wzrost Poziomu Ataku 1 (maks. 5)\n- Na początku tury Prowokacja wszystkich slotów umiejętności maleje o (wartość x 0,15) (maks. 0,75)\n- Maks. wartość: 5\n- Znika na koniec tury
804. [Status [SwordCutwithTear] — nazwa] 눈물 벼리기
   źródło: Bufs-walpu6.json :: dataList[id=SwordCutwithTear].name
   kontekst: identyfikator statusu w tekstach: `[SwordCutwithTear]`
   limit: do 40 znaków
   EN: Tear-sharpened
   PL: Hartowanie Łzami
805. [Status [SwordCutwithTear] — opis] - 턴 시작 시, 깊은 눈물 5 얻음\n· 수치가 3이면, 깊은 눈물 5 추가로 얻음\n- 턴 종료 시, (수치 x 15)만큼 정신력 감소\n- 기본 공격 스킬의 피해량이 (수치 x 10)%만큼 증가 (최대 30%)\n- 가호 상태면, 턴 시작 시 수치만큼 합 위력 증가 얻음\n- 절망 상태면, 턴 시작 시 수치만큼 관통 위력 증가 얻음\n- 최댓값 : 3
   źródło: Bufs-walpu6.json :: dataList[id=SwordCutwithTear].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 5 Deep Tears\n· At 3 Stack, gain additional 5 Deep Tears\n- Turn End: lose (Stack x 15) SP\n- Base Attack Skills deal +(Stack x 10)% damage (max 30%)\n- If this unit has Blessing, gain Clash Power Up by the effect's Stack at Turn Start\n- If this unit has Despair, gain Pierce Power Up by the effect's Stack at Turn Start\n- Max Stack: 3
   PL: - Na początku tury zyskuje Głębokie Łzy 5\n· Przy wartości 3 zyskuje dodatkowo Głębokie Łzy 5\n- Na koniec tury Poczytalność maleje o (wartość x 15)\n- Obrażenia bazowych umiejętności ataku +(wartość x 10)% (maks. 30%)\n- Przy efekcie Błogosławieństwo na początku tury zyskuje Wzrost Siły Starcia równy wartości\n- Przy efekcie Rozpacz na początku tury zyskuje Wzrost Mocy Przebicia równy wartości\n- Maks. wartość: 3
806. [Status [BlackTearsAlly] — nazwa] 깊은 눈물
   źródło: Bufs-walpu6.json :: dataList[id=BlackTearsAlly].name
   kontekst: identyfikator statusu w tekstach: `[BlackTearsAlly]`
   limit: do 40 znaków
   EN: Deep Tears
   PL: Głębokie Łzy
807. [Status [BlackTearsAlly] — opis] - 특수 충전 (위력 고정)\n- 소모 시, 특정 스킬의 능력이 상승함\n- 최댓값 : 20
   źródło: Bufs-walpu6.json :: dataList[id=BlackTearsAlly].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Charge (fixed Potency)\n- Resource used by certain skills for additional effects\n- Max Stack: 20
   PL: - Specjalny Ładunek (stała moc)\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Maks. wartość: 20
808. [Status [KnightBless] — nazwa] 가호
   źródło: Bufs-walpu6.json :: dataList[id=KnightBless].name
   kontekst: identyfikator statusu w tekstach: `[KnightBless]`
   (powtórzenie elementu 796 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
809. [Status [KnightBless] — opis] - 턴 시작 시 보호 2 얻음\n- 1을 초과하는 물리 내성이 1로 조정됨 (흐트러짐 상태 제외)
   źródło: Bufs-walpu6.json :: dataList[id=KnightBless].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 2 Protection\n- Adjust any Attack Type Resistances exceeding 1 to 1 (unless Staggered)
   PL: - Na początku tury zyskuje Ochronę 2\n- Odporności fizyczne przekraczające 1 zostają zmienione na 1 (poza stanem przełamania)
810. [Status [TraumaShield] — nazwa] 트라우마 방지장
   źródło: Bufs-walpu6.json :: dataList[id=TraumaShield].name
   kontekst: identyfikator statusu w tekstach: `[TraumaShield]`
   limit: do 40 znaków
   EN: Trauma Shield
   PL: Bariera Przeciwtraumatyczna
811. [Status [TraumaShield] — opis] - 적에게 받는 정신력 피해 80% 감소\n- 침잠 피해 80% 감소\n- 턴 종료시 수치 1 감소
   źródło: Bufs-walpu6.json :: dataList[id=TraumaShield].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Reduce SP damage from enemies by 80%\n- Reduce Sinking damage taken by 80%\n- Reduced by 1 at Turn End
   PL: - Obrażenia Poczytalności otrzymywane od wrogów -80%\n- Obrażenia od Zatonięcia -80%\n- Na koniec tury maleje o 1

## Statusy i efekty bojowe — Bufs-walpu8
- plik gry: `Bufs-walpu8.json`

812. [Status [DesperadoBuff] — nazwa] 데스페라도
   źródło: Bufs-walpu8.json :: dataList[id=DesperadoBuff].name
   kontekst: identyfikator statusu w tekstach: `[DesperadoBuff]`
   limit: do 40 znaków
   EN: Desperado
   PL: Desperado
813. [Status [DesperadoBuff] — opis] - 최댓값: 2\n- 수치 1당, 기본 공격 스킬의 합 위력 +1, 기본 위력 +1\n- 수치가 2면, 기본 공격 스킬의 더하기 코인 위력 +1, 빼기 코인 위력 -1\n- 턴 종료 시 효과 소멸
   źródło: Bufs-walpu8.json :: dataList[id=DesperadoBuff].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- For every Stack, Base Attack Skill Clash Power +1, Base Power +1\n- At 2 Stack, Base Attack Skill Plus Coin Power +1, Minus Coin Power -1\n- Expires at Turn End
   PL: - Maks. wartość: 2\n- Za każdy punkt wartości bazowe umiejętności ataku: siła starcia +1, moc bazowa +1\n- Przy wartości 2 bazowe umiejętności ataku: moc monet dodatnich +1, moc monet ujemnych -1\n- Efekt znika na koniec tury
814. [Status [TensionUp] — nazwa] 텐션 업
   źródło: Bufs-walpu8.json :: dataList[id=TensionUp].name
   kontekst: identyfikator statusu w tekstach: `[TensionUp]`
   limit: do 40 znaków
   EN: Hyped-up
   PL: Tension Up
815. [Status [TensionUp] — opis] - 최댓값: 3\n- 수치 1당, 분노, 색욕 속성 스킬로 가하는 피해량 +5%\n- 피격 시 (5 x 수치)만큼 흐트러짐 피해 입음\n- 턴 종료 시 효과 소멸
   źródło: Bufs-walpu8.json :: dataList[id=TensionUp].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- For every Stack, deal +5% damage with Wrath and Lust Skills\n- When hit, raise this unit's Stagger Threshold by (5 x Stack)\n- Expires at Turn End
   PL: - Maks. wartość: 3\n- Za każdy punkt wartości obrażenia zadawane umiejętnościami typu Gniew i Żądza +5%\n- Po przyjęciu ciosu otrzymuje (5 x wartość) obrażeń przełamania\n- Efekt znika na koniec tury
816. [Status [PinkPetals] — nazwa] 분홍 꽃잎
   źródło: Bufs-walpu8.json :: dataList[id=PinkPetals].name
   kontekst: identyfikator statusu w tekstach: `[PinkPetals]`
   limit: do 40 znaków
   EN: Pink Petals
   PL: Różowe Płatki
817. [Status [PinkPetals] — opis] - 최댓값: 30\n- 수치 1당, 우울 속성 스킬로 피격 시 받는 피해량 +1% (최대 15%)\n- 수치 10당, 피격 시 침잠 횟수 1 증가 (턴당 2회)\n- 진동 폭발 시 (침잠 위력과 분홍 꽃잎 수치의 합/5)만큼 우울 피해\n- 턴 종료 시 1 감소
   źródło: Bufs-walpu8.json :: dataList[id=PinkPetals].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- For every Stack, take +1% damage when hit by Gloom Skills (max 15%)\n- For every 10 Stack, gain +1 Sinking Count when hit (2 times per turn)\n- When Tremor Burst is triggered on this unit, take ((Sinking Potency + Pink Petals) / 5) Gloom damage\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 30\n- Za każdy punkt wartości obrażenia otrzymywane od umiejętności typu Przygnębienie +1% (maks. 15%)\n- Za każde 10 punktów wartości po przyjęciu ciosu licznik Zatonięcia rośnie o 1 (2 razy na turę)\n- Przy Wybuchu Drżenia otrzymuje (suma mocy Zatonięcia i wartości Różowych Płatków/5) obrażeń od Przygnębienia\n- Na koniec tury maleje o 1
818. [Status [QueenBeepheromone] — nazwa] 페로몬
   źródło: Bufs-walpu8.json :: dataList[id=QueenBeepheromone].name
   kontekst: identyfikator statusu w tekstach: `[QueenBeepheromone]`
   limit: do 40 znaków
   EN: Pheromone
   PL: Feromon
819. [Status [QueenBeepheromone] — opis] - 도발치 10 증가\n- 피격 시 대상에게 화상 3 부여
   źródło: Bufs-walpu8.json :: dataList[id=QueenBeepheromone].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain +10 Aggro\n- When hit, inflict 3 Burn on target
   PL: - Prowokacja +10\n- Po przyjęciu ciosu nakłada na cel Oparzenie 3
820. [Status [QueenBeeMark] — nazwa] 페로몬 표식
   źródło: Bufs-walpu8.json :: dataList[id=QueenBeeMark].name
   kontekst: identyfikator statusu w tekstach: `[QueenBeeMark]`
   limit: do 40 znaków
   EN: Pheromone Mark
   PL: Znak Feromonu
821. [Status [QueenBeeMark] — opis] - 자신의 화상 수치 3당, 피격시 받는 피해량 +1% (최대 20%)\n- 턴 종료 시 효과 소멸
   źródło: Bufs-walpu8.json :: dataList[id=QueenBeeMark].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - For every 3 Burn on self, take +1% damage when hit (max 20%)\n- Expires at Turn End
   PL: - Za każde 3 punkty Oparzenia na sobie obrażenia otrzymywane po przyjęciu ciosu +1% (maks. 20%)\n- Efekt znika na koniec tury
822. [Status [RunHallway] — nazwa] 무리 이동 준비
   źródło: Bufs-walpu8.json :: dataList[id=RunHallway].name
   kontekst: identyfikator statusu w tekstach: `[RunHallway]`
   limit: do 40 znaków
   EN: Preparing Herd Migration
   PL: Przygotowanie do Wędrówki Stada
823. [Status [RunHallway] — opis] - 최댓값: 3\n- 전투 시작 시 1 감소\n- 0이 되면, 턴 시작 시 '무리 이동' 스킬 사용
   źródło: Bufs-walpu8.json :: dataList[id=RunHallway].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Combat Start: Lose 1 Stack\n- At 0 Stack, use 'Herd Migration' at Turn Start
   PL: - Maks. wartość: 3\n- Na początku walki maleje o 1\n- Gdy spadnie do 0, na początku tury używa umiejętności ‘Wędrówka stada’
824. [Status [NextHallway] — nazwa] 무리 이주
   źródło: Bufs-walpu8.json :: dataList[id=NextHallway].name
   kontekst: identyfikator statusu w tekstach: `[NextHallway]`
   limit: do 40 znaków
   EN: Herd Relocation
   PL: Przesiedlenie Stada
825. [Status [NextHallway] — opis] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함\n(강제 흐트러짐 제외, 사망으로 처리되지 않음)\n- 연속 전투 인 경우, 퇴각 시 대기 인원에게 자신의 슬롯 수를 이전한 뒤 교체되고, 대기 인원 목록의 마지막 순서로 이동
   źródło: Bufs-walpu8.json :: dataList[id=NextHallway].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: recover from Stagger and escape from the Encounter\n(excluding forced Stagger; does not count as death)\n- In Chain Battles, give this unit's Slots to a Substituted unit and move to the rearmost place in the Backup units' Deployment order
   PL: - Na koniec tury wychodzi z przełamania i opuszcza walkę\n(z wyjątkiem wymuszonego przełamania; nie liczy się jako śmierć)\n- W walkach łańcuchowych przy odwrocie przekazuje swoją liczbę slotów oczekującej jednostce, zostaje zastąpiona i przechodzi na koniec listy oczekujących
826. [Status [PumpkinJelly] — nazwa] 오렌지맛 뀽뀽이
   źródło: Bufs-walpu8.json :: dataList[id=PumpkinJelly].name
   kontekst: identyfikator statusu w tekstach: `[PumpkinJelly]`
   limit: do 40 znaków
   EN: BongBong Orange
   PL: BongBong Pomarańczowy
827. [Status [PumpkinJelly] — opis] - 최댓값: 1\n턴 시작 시 현재 체력이 최대 체력의 60% 미만이면, 최대 체력의 30% 만큼 체력 회복하고 버프 소멸
   źródło: Bufs-walpu8.json :: dataList[id=PumpkinJelly].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\nTurn Start: At less than 60% HP, heal 30% HP and lose this effect
   PL: - Maks. wartość: 1\nJeśli na początku tury obecne HP jest poniżej 60% maks. HP, odzyskuje 30% maks. HP, a efekt znika
828. [Status [BestWelfareTeamCaptain] — nazwa] 복지팀 팀장
   źródło: Bufs-walpu8.json :: dataList[id=BestWelfareTeamCaptain].name
   kontekst: identyfikator statusu w tekstach: `[BestWelfareTeamCaptain]`
   limit: do 40 znaków
   EN: Welfare Team Captain
   PL: Szef Zespołu Socjalnego
829. [Status [BestWelfareTeamCaptain] — opis] - 해당 캐릭터의 슬롯 +1, 1스킬 수량 -1, 3스킬 수량 +1\n- 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동 위력을 부여할 때, 부여값 +2  (특수 상태이상 포함)\n- 탄환을 얻음 또는 소모하는 기본 스킬의 피해량 + 30%\n- 탄환을 얻음 또는 소모하는 기본 스킬 사용 시 자신을 포함하여, 정신력이 가장 낮은 아군 1명 정신력 10 회복\n- 적 처치시 다음 효과 발동\n· 적을 처치한 속성의 EGO 자원 +2, 모든 속성의 EGO 자원 +1\n· 다음 턴에 해당 적이 보유했던 화상, 출혈, 파열, 침잠, 진동의 위력과 횟수를 각각 모든 적에게 무작위로 부여. (최소 1)
   źródło: Bufs-walpu8.json :: dataList[id=BestWelfareTeamCaptain].desc
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n  - Modify Skill pool: Gain 1 copy of Skill 3, but lose 1 copy of Skill 1\n- Increase the amount of Burn, Bleed, Rupture, Sinking, or Tremor Potency inflicted with Skills by +2 (including 'Unique Status Effects')\n- Base Skills that gain or spend Ammo deal +30% damage\n- On Use with Base Skills that gain or spend Ammo, heal 10 SP for 1 ally with the lowest SP (including this unit)\n- On Kill, activate the following:\n· E.G.O Resource +2 to the Affinity that killed the enemy; E.G.O Resource +1 to all Affinities\n· Next turn, inflict the remaining Burn, Bleed, Rupture, Sinking, and Tremor Potency and Count on the said enemy randomly between all enemies (min 1)
   PL: - Sloty tej postaci +1, Umiejętność 1: -1 szt., Umiejętność 3: +1 szt.\n- Gdy nakłada umiejętnością moc Oparzenia, Krwawienia, Rozerwania, Zatonięcia lub Drżenia, nakładana wartość +2 (w tym specjalne statusy)\n- Obrażenia umiejętności bazowych, które dają lub zużywają Amunicję, +30%\n- Przy użyciu umiejętności bazowej, która daje lub zużywa Amunicję, 1 sojusznik z najniższą Poczytalnością (wliczając tę jednostkę) odzyskuje 10 pkt Poczytalności\n- Po zabiciu wroga:\n· zyskuje 2 zasoby E.G.O typu, którym zginął, i po 1 zasobie E.G.O każdego typu\n· w następnej turze moc i licznik Oparzenia, Krwawienia, Rozerwania, Zatonięcia i Drżenia, które miał ten wróg, nakłada losowo na wszystkich wrogów. (min. 1)

## Statusy i efekty bojowe — Bufs-x1p1c1
- plik gry: `Bufs-x1p1c1.json`

830. [Status [LeakedOutSauce] — nazwa] 새어나온 양념장
   źródło: Bufs-x1p1c1.json :: dataList[id=LeakedOutSauce].name
   kontekst: identyfikator statusu w tekstach: `[LeakedOutSauce]`
   limit: do 40 znaków
   EN: Leaking Marinade
   PL: Wyciekająca Marynata
831. [Status [LeakedOutSauce] — opis] - 턴 종료 시 수치 2당, 다음 턴에 신속 1 얻음 (최대 10)\n- 턴 종료 시 소멸
   źródło: Bufs-x1p1c1.json :: dataList[id=LeakedOutSauce].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Gain 1 Haste next turn for every 2 Stack (max 10)\n- Expires at Turn End
   PL: - Na koniec tury za każde 2 punkty wartości zyskuje na następną turę Przyspieszenie 1 (maks. 10)\n- Znika na koniec tury
832. [Status [DeliciousSauce] — nazwa] 황금 비법 소스
   źródło: Bufs-x1p1c1.json :: dataList[id=DeliciousSauce].name
   kontekst: identyfikator statusu w tekstach: `[DeliciousSauce]`
   limit: do 40 znaków
   EN: Golden Recipe Sauce
   PL: Złoty Sos z Tajnej Receptury
833. [Status [DeliciousSauce] — opis] - 합 위력 +2
   źródło: Bufs-x1p1c1.json :: dataList[id=DeliciousSauce].desc
   limit: do 120 znaków
   EN: - Clash Power +2
   PL: - Siła starcia +2
834. [Status [Yummy_Lowmorale] — nazwa] 맛있어짐
   źródło: Bufs-x1p1c1.json :: dataList[id=Yummy_Lowmorale].name
   kontekst: identyfikator statusu w tekstach: `[Yummy_Lowmorale]`
   limit: do 40 znaków
   EN: Yummers
   PL: Mniam, Coraz Smaczniej
835. [Status [Yummy_Lowmorale] — opis] - 사기 저하\n- 턴 시작시 취약 1 얻음
   źródło: Bufs-x1p1c1.json :: dataList[id=Yummy_Lowmorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Podatność 1
836. [Status [Yummy_Lowmorale] — podsumowanie] 취약 얻음
   źródło: Bufs-x1p1c1.json :: dataList[id=Yummy_Lowmorale].summary
   limit: do 120 znaków
   EN: Gain Fragile
   PL: Zyskuje Podatność
837. [Status [Yummy_Panic] — nazwa] 맛있어짐
   źródło: Bufs-x1p1c1.json :: dataList[id=Yummy_Panic].name
   kontekst: identyfikator statusu w tekstach: `[Yummy_Panic]`
   (powtórzenie elementu 834 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
838. [Status [Yummy_Panic] — opis] - 패닉\n- 턴 시작시 취약 2 얻음
   źródło: Bufs-x1p1c1.json :: dataList[id=Yummy_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Fragile
   PL: - Panika\n- Na początku tury zyskuje Podatność 2
839. [Status [Yummy_Panic] — podsumowanie] 취약 얻음
   źródło: Bufs-x1p1c1.json :: dataList[id=Yummy_Panic].summary
   (powtórzenie elementu 836 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs-ycgd
- plik gry: `Bufs-ycgd.json`

840. [Status [Grudge] — nazwa] 맺혀가는 응어리
   źródło: Bufs-ycgd.json :: dataList[id=Grudge].name
   kontekst: identyfikator statusu w tekstach: `[Grudge]`
   limit: do 40 znaków
   EN: Growing Resentment
   PL: Narastająca Uraza
841. [Status [Grudge] — opis] 버프가 있을 때, 받은 피해량만큼 수치를 얻음. 턴 종료 시 소멸됨
   źródło: Bufs-ycgd.json :: dataList[id=Grudge].desc
   limit: do 140 znaków
   EN: When this unit has a relevant buff: gain Growing Resentment equal to damage taken. Expires at Turn End
   PL: Gdy ma efekt, zyskuje wartość równą otrzymanym obrażeniom. Znika na koniec tury
842. [Status [AaCePbBg] — nazwa] 원한
   źródło: Bufs-ycgd.json :: dataList[id=AaCePbBg].name
   kontekst: identyfikator statusu w tekstach: `[AaCePbBg]`
   limit: do 40 znaków
   EN: Resentment
   PL: Uraza
843. [Status [AaCePbBg] — opis] 턴 시작 시 피해량 증가 2, 방어 레벨 감소 3을 얻음
   źródło: Bufs-ycgd.json :: dataList[id=AaCePbBg].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 2 Damage Up and 3 Defense Level Down
   PL: Na początku tury zyskuje Wzrost Obrażeń 2 i Spadek Poziomu Obrony 3
844. [Status [AaCePbBh] — nazwa] 원한
   źródło: Bufs-ycgd.json :: dataList[id=AaCePbBh].name
   kontekst: identyfikator statusu w tekstach: `[AaCePbBh]`
   (powtórzenie elementu 842 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
845. [Status [AaCePbBh] — opis] 턴 시작 시 공격 위력 증가 1, 방어 레벨 감소 5를 얻음
   źródło: Bufs-ycgd.json :: dataList[id=AaCePbBh].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 1 Attack Power Up and 5 Defense Level Down
   PL: Na początku tury zyskuje Wzrost Mocy Ataku 1 i Spadek Poziomu Obrony 5
