# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika (część c) — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Słowa kluczowe bitwy — BattleKeywords-walpu10
- plik gry: `BattleKeywords-walpu10.json` (opisy wyświetlane w dymkach pomocy podczas walki)

1. [Słowo kluczowe [Emulation] — nazwa] 본받는 자세
   źródło: BattleKeywords-walpu10.json :: dataList[id=Emulation].name
   kontekst: identyfikator tagu w tekstach: `[Emulation]`
   limit: do 40 znaków
   EN: Learning by Example
   PL: Postawa Naśladowania
2. [Słowo kluczowe [Emulation] — opis] 최댓값: 30\n다음 조건에 따라서 수치가 상승\n- 자신이 합 승리 시 수치 2, 기본 공격 스킬 적중 시 수치 1, 공격 종료시 적이 사망했으면, 수치 3 얻음.\n- 자신을 제외한 아군이 기본 공격 스킬로 합 승리 시 수치 2 얻음.\n· 자신과 같은 소속사인 자신을 제외한 아군이 기본 공격 스킬로 합 승리 시 대신 수치 4 얻음.\n\n수치에 따라 다음 효과를 누적하여 적용.\n- 수치 1당, 기본 공격 스킬의 피해량 +1% (최대 30%)\n- 10 이상 : 기본 공격 스킬의 합 위력 +1.\n- 20 이상 : 기본 공격 스킬의 코인 위력 +1.
   źródło: BattleKeywords-walpu10.json :: dataList[id=Emulation].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 30\nGain Stacks based on the following conditions:\n- On Clash Win, gain 2 Stacks; On Hit using Base Attack Skills, gain 1 Stack; At Attack End, if the enemy was defeated, gain 3 Stacks\n- On Clash Win using Base Attack Skills by other allies, gain 2 Stacks\n · On Clash Win using Base Attack Skills by other allies in the same faction as this unit, gain 4 Stacks instead\n\nGain the following effects cumulatively based on Stacks:\n- Base Attack Skills deal +1% damage for every Stack (max 30%)\n- 10+: Base Attack Skills Clash Power +1\n- 20+: Base Attack Skills Coin Power +1
   PL: Maks. wartość: 30\nWartość rośnie, gdy spełnione są poniższe warunki:\n- Po wygranym starciu: wartość +2; przy trafieniu bazową umiejętnością ataku: +1; jeśli po ataku wróg nie żyje: +3.\n- Po wygranym starciu innego sojusznika bazową umiejętnością ataku: +2.\n· Jeśli to inny sojusznik z tej samej przynależności co ta jednostka, zamiast tego: +4.\n\nW zależności od wartości kumulują się poniższe efekty:\n- Za każdy punkt wartości obrażenia bazowych umiejętności ataku +1% (maks. 30%)\n- 10 lub więcej: siła starcia bazowych umiejętności ataku +1.\n- 20 lub więcej: moc monety bazowych umiejętności ataku +1.
3. [Słowo kluczowe [Emulation] — podsumowanie] 특정 조건에 따라 수치 증가\n수치에 따라 피해량, 합 위력, 코인 위력 증가
   źródło: BattleKeywords-walpu10.json :: dataList[id=Emulation].summary
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Stacks based on certain conditions\nDeal more damage, gain Clash Power, gain Coin Power based on Stacks
   PL: Wartość rośnie po spełnieniu określonych warunków\nWraz z nią rosną obrażenia, siła starcia i moc monety
4. [Słowo kluczowe [CursedBlessing] — nazwa] 절망의 시험
   źródło: BattleKeywords-walpu10.json :: dataList[id=CursedBlessing].name
   kontekst: identyfikator tagu w tekstach: `[CursedBlessing]`
   limit: do 40 znaków
   EN: A Test of Despair
   PL: Próba Rozpaczy
5. [Słowo kluczowe [CursedBlessing] — opis] - 모든 슬롯의 도발치 20 증가\n- 공격 스킬 사용 시 정신력 20 감소\n- 사망 시 자신을 제외한 모든 아군 정신력 20 감소
   źródło: BattleKeywords-walpu10.json :: dataList[id=CursedBlessing].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - All Slots gain +20 Aggro\n- On Attack Skill Use, lose 20 SP\n- On Death, all other allies lose 20 SP
   PL: - Prowokacja wszystkich slotów +20\n- Przy ataku Poczytalność -20\n- Po śmierci: inni sojusznicy -20 Poczytalności
6. [Słowo kluczowe [BeyondDespair] — nazwa] 절망을 넘어선 자
   źródło: BattleKeywords-walpu10.json :: dataList[id=BeyondDespair].name
   kontekst: identyfikator tagu w tekstach: `[BeyondDespair]`
   limit: do 40 znaków
   EN: The One Beyond Despair
   PL: Poza Granicą Rozpaczy
7. [Słowo kluczowe [BeyondDespair] — opis] - 턴 시작 시 보호 2, 공격 위력 증가 1 얻음\n- 수비 스킬 사용 시 수비 위력 증가 3 얻음 (턴당 1회)\n- 합 승리 시 정신력 5 회복 (턴당 2회)\n· 정신력이 최대치이면, 자신이 보유한 해제 가능한 부정적인 효과 1개 제거\n- 기본 스킬 종료 시 해당 스킬이 각 적에게 가한 피해량 10%만큼 오만 피해\n\n- 체력이 0이 되는 피해를 받으면, 해당 턴 피해를 받지 않음 (전투당 1회)\n· 위 효과가 발동한 다음 턴에 체력을 모두 회복하고, 전투 종료 시까지 자신의 보호 수치 1당, 가하는 피해량 +10% (최대 80%)
   źródło: BattleKeywords-walpu10.json :: dataList[id=BeyondDespair].desc
   limit: do 740 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: Gain 2 Protection and 1 Attack Power Up\n- On Defense Skill Use, gain 3 Defense Power Up (once per turn)\n- On Clash Win, heal 5 SP (2 times per turn)\n · At max SP, remove 1 removable negative effect applied to self\n- At Base Skill End, deal Pride damage equal to 10% of damage the said Skill dealt to each enemy\n\n- When this unit takes damage that brings its HP down to 0, it does not take damage for the turn (once per Encounter)\n · After the above effect activates, heal all HP next turn; then, deal +10% damage for every Protection on self until Combat End (max 80%)
   PL: - Na początku tury zyskuje Ochronę 2 i Wzrost Mocy Ataku 1\n- Przy użyciu umiejętności obronnej zyskuje Wzrost Mocy Obrony 3 (1 raz na turę)\n- Po wygranym starciu odzyskuje 5 pkt Poczytalności (2 razy na turę)\n· Przy maksymalnej Poczytalności usuwa 1 usuwalny negatywny efekt na sobie\n- Po użyciu umiejętności bazowej każdy wróg otrzymuje obrażenia od Pychy równe 10% obrażeń, które ta umiejętność mu zadała\n\n- Po otrzymaniu obrażeń sprowadzających HP do 0 nie otrzymuje obrażeń w tej turze (1 raz na walkę)\n· W turze po aktywacji powyższego efektu odzyskuje całe HP, a do końca walki za każdy punkt wartości Ochrony na sobie zadawane obrażenia +10% (maks. 80%)
8. [Słowo kluczowe [EmbeddedSpearhead] — nazwa] 박힌 창날
   źródło: BattleKeywords-walpu10.json :: dataList[id=EmbeddedSpearhead].name
   kontekst: identyfikator tagu w tekstach: `[EmbeddedSpearhead]`
   limit: do 40 znaków
   EN: Embedded Spearhead
   PL: Wbity Grot Włóczni
9. [Słowo kluczowe [EmbeddedSpearhead] — opis] - 최댓값: 1\n- 이 효과를 부여한 대상 이외의 대상에게 관통 기본 공격 스킬로 크리티컬 피격 시, 받는 피해량 +15%\n- '연' 효과가 있는 스킬로 피격 시, 받는 피해량 + 20% 추가\n- 피격한 스킬 종료 후 소멸
   źródło: BattleKeywords-walpu10.json :: dataList[id=EmbeddedSpearhead].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- On Crit using Pierce Base Attack Skills by targets other than the target that inflicted this effect, take +15% damage\n- When hit by Skills that have the "Joint Combo" effect, take an additional +20% damage\n- At Skill End of the Skill that hit, expires
   PL: - Maks. wartość: 1\n- Po trafieniu krytycznym bazową umiejętnością ataku typu Przebicie od celu innego niż ten, który nałożył ten efekt, otrzymywane obrażenia +15%\n- Po trafieniu umiejętnością z efektem ‘Współdziałanie’ otrzymywane obrażenia dodatkowo +20%\n- Znika po zakończeniu umiejętności, która trafiła
10. [Słowo kluczowe [WalpuTenWedgeOffice] — nazwa] 쐐기 사무소
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenWedgeOffice].name
   kontekst: identyfikator tagu w tekstach: `[WalpuTenWedgeOffice]`
   limit: do 40 znaków
   EN: Wedge Office
   PL: Biuro Klin
11. [Słowo kluczowe [WalpuTenWedgeOffice] — opis] - 최댓값 : 3\n- 수치 1당, 공격 레벨 1 증가\n- 수치가 3이면, 턴 시작 시 관통 피해량 증가 1 얻음\n- 턴 시작 시 자신을 제외하고 ‘쐐기 사무소’를 보유한 아군이 모두 사망했으면 소멸
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenWedgeOffice].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Offense Level +1 for every Stack\n- Turn Start: At 3 Stacks, gain 1 Pierce DMG Up\n- Turn Start: If all other allies that have "Wedge Office" are defeated, this effect expires
   PL: - Maks. wartość: 3\n- Za każdy punkt wartości poziom ataku +1\n- Przy wartości 3 na początku tury zyskuje Wzrost Obrażeń od Przebicia 1\n- Znika na początku tury, jeśli zginęli wszyscy pozostali sojusznicy z efektem ‘Biuro Klin’
12. [Słowo kluczowe [WalpuTenComboWedge] — nazwa] 승기
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenComboWedge].name
   kontekst: identyfikator tagu w tekstach: `[WalpuTenComboWedge]`
   limit: do 40 znaków
   EN: Momentum
   PL: Zwycięski Impet
13. [Słowo kluczowe [WalpuTenComboWedge] — opis] - 최댓값 : 30\n- 특정 스킬에서 소모\n- 턴당 최대 20까지 얻을 수 있음
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenComboWedge].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Consumed by certain Skills\n- Can gain up to 20 Stacks per turn
   PL: - Maks. wartość: 30\n- Zużywany przez określone umiejętności\n- Można zyskać najwyżej 20 na turę
14. [Słowo kluczowe [WalpuTenBattleFieldKnow] — nazwa] 전장 파악
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenBattleFieldKnow].name
   kontekst: identyfikator tagu w tekstach: `[WalpuTenBattleFieldKnow]`
   limit: do 40 znaków
   EN: Field Analysis
   PL: Rozeznanie w Polu Walki
15. [Słowo kluczowe [WalpuTenBattleFieldKnow] — opis] - 최대값: 4\n- 이 효과를 얻을 때, 자신의 호흡 횟수 2 증가\n- 턴 종료 시 (수치 x 2)만큼 자신의 호흡 횟수 증가\n- 이 효과 수치에 따라 스킬이 아래 효과 얻음\n· 1 ~ : 적에게 가하는 피해량 +(수치 x 2.5)%\n· 2 ~ : 합 진행 시 2합당, 합 위력 +1 (최대 2)\n· 3 ~ : 코인 위력 +1, 마지막 코인이 파괴 불가 코인이 됨\n· 4 ~ : 공격 종료 시까지 공격 대상의 관통 내성 +0.1
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenBattleFieldKnow].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 4\n- Gain +2 Poise Count when gaining this effect\n- Turn End: Gain +(Stack x 2) Poise Count\n- Skills gain the following effects based on Stack:\n · 1+: Deal +(Stack x 2.5)% damage against enemies\n · 2+: In a Clash, Clash Power +1 for every 2 Clashes (max 2)\n · 3+: Coin Power +1, the final Coin becomes Unbreakable Coin\n · 4+: Target's Pierce Resist. +0.1 until Attack End
   PL: - Maks. wartość: 4\n- Przy zyskaniu tego efektu licznik Oddechu na sobie rośnie o 2\n- Na koniec tury licznik Oddechu na sobie rośnie o (wartość x 2)\n- Umiejętności zyskują poniższe efekty w zależności od wartości:\n· 1 ~ : obrażenia zadawane wrogom +(wartość x 2,5)%\n· 2 ~ : w starciu za każde 2 starcia siła starcia +1 (maks. 2)\n· 3 ~ : moc monety +1, ostatnia moneta staje się Niezniszczalną Monetą\n· 4 ~ : do końca ataku odporność celu na Przebicie +0,1
16. [Słowo kluczowe [WalpuTenWedgeMarkSilver] — nazwa] 은색 표식[쐐기]
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenWedgeMarkSilver].name
   kontekst: identyfikator tagu w tekstach: `[WalpuTenWedgeMarkSilver]`
   limit: do 40 znaków
   EN: Silver Mark [Wedge]
   PL: Srebrny Znak [Klin]
17. [Słowo kluczowe [WalpuTenWedgeMarkSilver] — opis] - 최댓값 : 5\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 진영에 쐐기 사무소 소속이 없으면, 이 효과 소멸
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenWedgeMarkSilver].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn End: Gain +1 Tremor Count\n- Turn Start: If there are no "Wedge Office" enemies on the field, this effect expires
   PL: - Maks. wartość: 5\n- Na koniec tury licznik Drżenia na sobie rośnie o 1\n- Znika, jeśli na początku tury po stronie wroga na polu walki nie ma nikogo z Biura Klin
18. [Słowo kluczowe [WalpuTenWedgeMarkGold] — nazwa] 금색 표식[쐐기]
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenWedgeMarkGold].name
   kontekst: identyfikator tagu w tekstach: `[WalpuTenWedgeMarkGold]`
   limit: do 40 znaków
   EN: Golden Mark [Wedge]
   PL: Złoty Znak [Klin]
19. [Słowo kluczowe [WalpuTenWedgeMarkGold] — opis] - 최댓값 : 5\n- 턴 종료 시 자신의 진동 횟수 1 증가\n- 턴 시작 시 전장에 적 진영에 쐐기 사무소 소속이 없으면, 이 효과 소멸
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenWedgeMarkGold].desc
   (powtórzenie elementu 17 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
20. [Słowo kluczowe [DawnOfficeStigmaSOne] — nazwa] 새벽불
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaSOne].name
   kontekst: identyfikator tagu w tekstach: `[DawnOfficeStigmaSOne]`
   limit: do 40 znaków
   EN: Light of Daybreak
   PL: Ogień Jutrzenki
21. [Słowo kluczowe [DawnOfficeStigmaSOne] — opis] - 최댓값 : 30\n- 턴 시작 시 수치 5당 화상을 1 얻음\n- 턴 시작 시 수치 10당 자신의 화상 횟수 1 증가\n- 수치가 10 이상이면, 적에게 기본 스킬로 부여하는 화상 위력 부여량 +1\n- 수치가 20 이상이면, 적에게 기본 스킬로 부여하는 화상 횟수 부여량 +1
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaSOne].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Turn Start: Gain 1 Burn for every 5 Stacks\n- Turn Start: Gain +1 Burn Count for every 10 Stacks\n- At 10+ Stacks, inflict +1 more Burn Potency using Base Skills against the enemy\n- At 20+ Stacks, inflict +1 more Burn Count using Base Skills against the enemy
   PL: - Maks. wartość: 30\n- Na początku tury za każde 5 punktów wartości zyskuje Oparzenie 1\n- Na początku tury za każde 10 punktów wartości licznik Oparzenia na sobie rośnie o 1\n- Przy wartości 10 lub więcej moc Oparzenia nakładanego na wrogów umiejętnościami bazowymi +1\n- Przy wartości 20 lub więcej licznik Oparzenia nakładanego na wrogów umiejętnościami bazowymi +1
22. [Słowo kluczowe [DawnOfficeStigmaSOne] — tekst klimatyczny] 새벽을 밝히는 불은, 무언가를 태우는 불이 아닌 누군가를 비추는 불이다.
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaSOne].flavor
   limit: do 120 znaków
   EN: The first flare of dawn is not a fire that scorches, but one that casts its glow on people.
   PL: Ogień rozjaśniający świt nie jest ogniem, który coś spala, lecz ogniem, który kogoś oświetla.
23. [Słowo kluczowe [DawnOfficeStigmaSTwo] — nazwa] 새벽불
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaSTwo].name
   kontekst: identyfikator tagu w tekstach: `[DawnOfficeStigmaSTwo]`
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
24. [Słowo kluczowe [DawnOfficeStigmaSTwo] — opis] - 최댓값 : 30\n- 턴 시작 시 수치 5당 화상을 1 얻음\n- 턴 시작 시 수치 10당 자신의 화상 횟수 1 증가\n- 수치가 10 이상이면, 적에게 기본 스킬로 부여하는 화상 위력 부여량 +1\n- 수치가 20 이상이면, 적에게 기본 스킬로 부여하는 화상 횟수 부여량 +1
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaSTwo].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
25. [Słowo kluczowe [DawnOfficeStigmaSTwo] — tekst klimatyczny] 새벽을 밝히는 불은, 무언가를 태우는 불이 아닌 누군가를 비추는 불이다.
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaSTwo].flavor
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
26. [Słowo kluczowe [DawnOfficeStigmaSThree] — nazwa] 새벽불
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaSThree].name
   kontekst: identyfikator tagu w tekstach: `[DawnOfficeStigmaSThree]`
   (powtórzenie elementu 20 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
27. [Słowo kluczowe [DawnOfficeStigmaSThree] — opis] - 최댓값 : 30\n- 턴 시작 시 수치 5당 화상을 1 얻음\n- 턴 시작 시 수치 10당 자신의 화상 횟수 1 증가\n- 수치가 10 이상이면, 적에게 기본 스킬로 부여하는 화상 위력 부여량 +1\n- 수치가 20 이상이면, 적에게 기본 스킬로 부여하는 화상 횟수 부여량 +1
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaSThree].desc
   (powtórzenie elementu 21 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
28. [Słowo kluczowe [DawnOfficeStigmaSThree] — tekst klimatyczny] 새벽을 밝히는 불은, 무언가를 태우는 불이 아닌 누군가를 비추는 불이다.
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaSThree].flavor
   (powtórzenie elementu 22 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
29. [Słowo kluczowe [DawnOfficeStigmaYOne] — nazwa] 불꽃나비의 관
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaYOne].name
   kontekst: identyfikator tagu w tekstach: `[DawnOfficeStigmaYOne]`
   limit: do 40 znaków
   EN: Fire Butterfly Coffin
   PL: Trumna Ognistych Motyli
30. [Słowo kluczowe [DawnOfficeStigmaYOne] — opis] - 최댓값 : 30\n- 기본 스킬 적중시 3 얻음\n· 새벽 사무소 - 선배 패시브로 사용하는 스킬 1이면, 1 추가로 얻음\n· 대상에게 화상이 있으면, 1 추가로 얻음\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaYOne].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- On Hit using Base Skills, gain 3 Stacks\n · If the said Skill is Skill 1 used via the "Dawn Office - Seonbae" Passive, gain 1 more Stack\n · If target has Burn, gain 1 more Stack\n- Turn End: At more than 20 Stacks, gain (excess Stack / 2) Burn next turn (rounded down)\n · At 30 Stacks, gain 5 Burn and +2 Burn Count instead
   PL: - Maks. wartość: 30\n- Przy trafieniu umiejętnością bazową zyskuje 3\n· Jeśli to Umiejętność 1 użyta przez pasywkę ‘Biuro Jutrzenka - Starsza Koleżanka’, zyskuje o 1 więcej\n· Jeśli cel ma Oparzenie, zyskuje o 1 więcej\n- Jeśli na koniec tury wartość przekracza 20, w następnej turze zyskuje Oparzenie równe połowie nadwyżki (z zaokrągleniem w dół)\n· Przy wartości 30 zamiast tego zyskuje Oparzenie 5, a licznik Oparzenia rośnie o 2
31. [Słowo kluczowe [DawnOfficeStigmaYOne] — tekst klimatyczny] 관 속에서 달궈진 나비들이, 덮치듯 나와 대상을 녹이고 찢어 놓는다.\n\n“필립, 너에겐 아직 이른 무기지만, 특성을 미리 공부하는 것도 괜찮겠네..”\n“관 속에 있는 여러 칼날 덕에 여러 명을 상대할 때 편해. 보통은 혼자 수행하기 어려운 의뢰도 맡을 수 있고.”
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaYOne].flavor
   limit: do 580 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Heated to a smoldering temperature within the coffin are butterflies, the kaleidoscope spilling forth to melt and tear the target apart.\n\n"This type of weapon is still too premature for you to wield, Philip, but it shouldn't hurt to at least learn how it works."\n\n"All those blades inside the coffin make it much easier to deal with multiple opponents at once. That way, you can even take on jobs that would normally be too much for a single Fixer to handle."
   PL: Motyle rozżarzone w trumnie wypadają z niej hurmem, by stopić i rozszarpać cel.\n\n“Philip, to dla ciebie jeszcze za wcześnie na taką broń, ale nie zaszkodzi zawczasu poznać jej właściwości..”\n“Dzięki tym wszystkim ostrzom w trumnie łatwiej walczyć z wieloma naraz. Można nawet brać zlecenia, z którymi w pojedynkę zwykle trudno sobie poradzić.”
32. [Słowo kluczowe [DawnOfficeStigmaYTwo] — nazwa] 불꽃나비의 관
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaYTwo].name
   kontekst: identyfikator tagu w tekstach: `[DawnOfficeStigmaYTwo]`
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
33. [Słowo kluczowe [DawnOfficeStigmaYTwo] — opis] - 최댓값 : 30\n- 기본 스킬 적중시 3 얻음\n· 새벽 사무소 - 선배 패시브로 사용하는 스킬 1이면, 1 추가로 얻음\n· 대상에게 화상이 있으면, 1 추가로 얻음\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaYTwo].desc
   (powtórzenie elementu 30 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
34. [Słowo kluczowe [DawnOfficeStigmaYTwo] — tekst klimatyczny] 관 속에서 달궈진 나비들이, 덮치듯 나와 대상을 녹이고 찢어 놓는다.\n\n“필립, 너에겐 아직 이른 무기지만, 특성을 미리 공부하는 것도 괜찮겠네..”\n“관 속에 있는 여러 칼날 덕에 여러 명을 상대할 때 편해. 보통은 혼자 수행하기 어려운 의뢰도 맡을 수 있고.”
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaYTwo].flavor
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
35. [Słowo kluczowe [DawnOfficeStigmaYThree] — nazwa] 불꽃나비의 관
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaYThree].name
   kontekst: identyfikator tagu w tekstach: `[DawnOfficeStigmaYThree]`
   (powtórzenie elementu 29 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
36. [Słowo kluczowe [DawnOfficeStigmaYThree] — opis] - 최댓값 : 30\n- 기본 스킬 적중시 3 얻음\n· 새벽 사무소 - 선배 패시브로 사용하는 스킬 1이면, 1 추가로 얻음\n· 대상에게 화상이 있으면, 1 추가로 얻음\n- 턴 종료 시 수치가 20을 초과하면, 초과되는 수치의 절반만큼 다음 턴에 화상 얻음 (소수점 버림)\n· 수치가 30이면, 대신 화상 5 얻고 화상 횟수 2 증가
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaYThree].desc
   (powtórzenie elementu 30 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
37. [Słowo kluczowe [DawnOfficeStigmaYThree] — tekst klimatyczny] 관 속에서 달궈진 나비들이, 덮치듯 나와 대상을 녹이고 찢어 놓는다.\n\n“필립, 너에겐 아직 이른 무기지만, 특성을 미리 공부하는 것도 괜찮겠네..”\n“관 속에 있는 여러 칼날 덕에 여러 명을 상대할 때 편해. 보통은 혼자 수행하기 어려운 의뢰도 맡을 수 있고.”
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOfficeStigmaYThree].flavor
   (powtórzenie elementu 31 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
38. [Słowo kluczowe [LoneFixer] — nazwa] 고독한 해결사
   źródło: BattleKeywords-walpu10.json :: dataList[id=LoneFixer].name
   kontekst: identyfikator tagu w tekstach: `[LoneFixer]`
   limit: do 40 znaków
   EN: The Lone Fixer
   PL: Samotny Fikser
39. [Słowo kluczowe [LoneFixer] — opis] - 최종 위력 +3\n- 공격 레벨 +3\n- 방어 레벨 +3
   źródło: BattleKeywords-walpu10.json :: dataList[id=LoneFixer].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Final Power +3\n- Offense Level +3\n- Defense Level +3
   PL: - Moc końcowa +3\n- Poziom ataku +3\n- Poziom obrony +3
40. [Słowo kluczowe [PhilipReady] — nazwa] 타오르는 일격 준비
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipReady].name
   kontekst: identyfikator tagu w tekstach: `[PhilipReady]`
   limit: do 40 znaków
   EN: Readying Blazing Strike
   PL: Szykowanie Płonącego Ciosu
41. [Słowo kluczowe [PhilipReady] — opis] 일정 턴 후에 타오르는 일격 사용
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipReady].desc
   limit: do 120 znaków
   EN: Use "Blazing Strike" after a certain number of turns
   PL: Po upływie określonej liczby tur używa Płonącego Ciosu
42. [Słowo kluczowe [PhilipShield] — nazwa] 깃털 방패
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipShield].name
   kontekst: identyfikator tagu w tekstach: `[PhilipShield]`
   limit: do 40 znaków
   EN: Feather Shield
   PL: Tarcza z Piór
43. [Słowo kluczowe [PhilipShield] — opis] - 피격 시 공격자에게 화상 2 부여\n- 공격으로 받는 피해 5% 감소
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipShield].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When hit, inflict 2 Burn on the attacker\n- Take -5% damage from Attack Skills
   PL: - Po przyjęciu ciosu nakłada na atakującego Oparzenie 2\n- Obrażenia otrzymywane od ataków -5%
44. [Słowo kluczowe [PhilipSword] — nazwa] 이글거리는 검
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipSword].name
   kontekst: identyfikator tagu w tekstach: `[PhilipSword]`
   limit: do 40 znaków
   EN: Searing Sword
   PL: Rozżarzone Ostrze
45. [Słowo kluczowe [PhilipSword] — opis] 공격 적중시 대상에게 화상 2 부여
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipSword].desc
   limit: do 120 znaków
   EN: On Hit, inflict 2 Burn
   PL: Przy trafieniu atakiem nakłada na cel Oparzenie 2
46. [Słowo kluczowe [PhilipPower] — nazwa] 슬픔과 함께 일어설 수 있는 길
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipPower].name
   kontekst: identyfikator tagu w tekstach: `[PhilipPower]`
   limit: do 60 znaków
   EN: Getting Back on One's Feet Amid Sadness
   PL: Droga, by Powstać Wraz ze Smutkiem
47. [Słowo kluczowe [PhilipPower] — opis] - 자신의 스킬 종료 후 정신력 5 회복\n- 진동을 보유한 적에게 가하는 피해량 +20%\n- 턴 시작시 흐트러짐 상태면, 흐트러짐을 해제하고 해당 턴 동안 자신의 모든 내성을 1.5로 고정함
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipPower].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - At Skill End, heal 5 SP\n- Deal +20% damage to enemies that have Tremor\n- Turn Start: When Staggered, recover from Stagger; then, all Resist. on self are fixed to 1.5 for the turn
   PL: - Po użyciu własnej umiejętności odzyskuje 5 pkt Poczytalności\n- Obrażenia zadawane wrogom z Drżeniem +20%\n- Jeśli na początku tury jest w stanie przełamania, wychodzi z niego i na tę turę wszystkie odporności na sobie zostają ustalone na 1,5
48. [Słowo kluczowe [PhilipPower] — tekst klimatyczny] ‘그 누구보다 슬퍼하고 있는 나를 위해서…’
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipPower].flavor
   limit: do 120 znaków
   EN: 'For me, who's feeling sadder than anyone...'
   PL: ‘Dla mnie, który smuci się bardziej niż ktokolwiek inny…’
49. [Słowo kluczowe [PhilipWax] — nazwa] 불확실한 슬픔의 감정
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipWax].name
   kontekst: identyfikator tagu w tekstach: `[PhilipWax]`
   limit: do 40 znaków
   EN: Emotion of Uncertain Sorrow
   PL: Uczucie Niepewnego Smutku
50. [Słowo kluczowe [PhilipWax] — opis] - 최댓값 : 5\n- 수치 1당 화상 위력 최댓값 +10\n· 이 효과 감소 및 소멸 시, 초과되는 화상 위력은 소멸함\n- 수치 1당 화상 발동으로 받는 피해 +10%\n- 화상 발동 시 1 감소
   źródło: BattleKeywords-walpu10.json :: dataList[id=PhilipWax].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Burn Potency Cap +10 for every Stack\n · When this effect expires or is reduced, the surplus Burn Potency expires\n- Take +10% damage from Burn activation for every Stack\n- When Burn activates, lose 1 Stack
   PL: - Maks. wartość: 5\n- Za każdy punkt wartości maks. moc Oparzenia +10\n· Gdy ten efekt maleje lub znika, nadmiarowa moc Oparzenia przepada\n- Za każdy punkt wartości obrażenia otrzymywane od aktywacji Oparzenia +10%\n- Przy aktywacji Oparzenia maleje o 1
51. [Słowo kluczowe [PatronLibrarianofHistorysPage] — nazwa] 지정 사서 [역사의 층]
   źródło: BattleKeywords-walpu10.json :: dataList[id=PatronLibrarianofHistorysPage].name
   kontekst: identyfikator tagu w tekstach: `[PatronLibrarianofHistorysPage]`
   limit: do 50 znaków
   EN: Patron Librarian [Floor of History]
   PL: Bibliotekarz Piętra [Piętro Historii]
52. [Słowo kluczowe [PatronLibrarianofHistorysPage] — opis] - 해당 캐릭터의 슬롯 +1, 1스킬 수량 -1, 3스킬 수량 +1\n- 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동을 부여할 때, 부여값 +1(특수 상태이상 포함)\n- 자신이 스킬로 호흡, 충전(특수 충전)을 얻을 때, 부여값 +1\n- 관통 속성 스킬 사용시 피해량 +30%\n- 스킬 적중시 수량이 가장 적은 E.G.O 자원 중 무작위 속성 자원 +1 (스킬당 2회)
   źródło: BattleKeywords-walpu10.json :: dataList[id=PatronLibrarianofHistorysPage].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1, lose 1 use of Skill 1, gain 1 use of Skill 3\n- Increase the amount of Burn, Bleed, Rupture, Sinking, or Tremor inflicted using Skills by +1 (including Unique Status Effects)\n- Increase the amount of Poise or Charge (including Unique Charge) gained from Skills by +1\n- Pierce Skills deal +30% damage On Use\n- On Hit using Skills, gain 1 random least-owned E.G.O resource (2 times per Skill)
   PL: - Sloty tej postaci +1, Umiejętność 1: -1 szt., Umiejętność 3: +1 szt.\n- Gdy nakłada umiejętnością Oparzenie, Krwawienie, Rozerwanie, Zatonięcie lub Drżenie, nakładana wartość +1 (w tym specjalne statusy)\n- Gdy zyskuje umiejętnością Oddech lub Ładunek (specjalny Ładunek), zyskiwana wartość +1\n- Przy użyciu umiejętności typu Przebicie obrażenia +30%\n- Przy trafieniu umiejętnością zyskuje 1 zasób E.G.O losowego typu spośród najmniej zgromadzonych (2 razy na umiejętność)
53. [Słowo kluczowe [EmotionLevelZero] — nazwa] 감정 0단계
   źródło: BattleKeywords-walpu10.json :: dataList[id=EmotionLevelZero].name
   kontekst: identyfikator tagu w tekstach: `[EmotionLevelZero]`
   limit: do 40 znaków
   EN: Emotion Level 0
   PL: Emocje - Stadium 0
54. [Słowo kluczowe [EmotionLevelZero] — opis] - 최댓값 : 30\n- 모든 아군의 감정 단계 수치가 9가 될 때까지 9 초과로 증가하지 않음\n- 합 승리 시, 코인 앞면 적중 시, 적 처치 시 3 증가\n- 합 패배, 코인 뒷면 적중 시, 아군 사망 시 1 증가\n- 턴 종료시 모든 아군의 감정 단계 수치가 9면, 1 추가로 얻고 감정 단계 증가
   źródło: BattleKeywords-walpu10.json :: dataList[id=EmotionLevelZero].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Does not increase beyond 9 Stacks until all allies are at 9 Emotion Level Stacks\n- Gain 3 Stacks On Clash Win, On Heads Hit, and On Kill\n- Gain 1 Stack On Clash Lose, On Tails Hit, and on Ally Death\n- Turn End: If all allies are at 9 Emotion Level Stacks, gain 1 more Stack and increase Emotion Level stage
   PL: - Maks. wartość: 30\n- Nie rośnie powyżej 9, dopóki wartość stadium emocji wszystkich sojuszników nie osiągnie 9\n- Po wygranym starciu, przy trafieniu monetą z orłem i po zabiciu wroga rośnie o 3\n- Po przegranym starciu, przy trafieniu monetą z reszką i po śmierci sojusznika rośnie o 1\n- Jeśli na koniec tury wartość stadium emocji wszystkich sojuszników wynosi 9, zyskuje o 1 więcej i stadium emocji rośnie
55. [Słowo kluczowe [EmotionLevelOne] — nazwa] 감정 1단계
   źródło: BattleKeywords-walpu10.json :: dataList[id=EmotionLevelOne].name
   kontekst: identyfikator tagu w tekstach: `[EmotionLevelOne]`
   limit: do 40 znaków
   EN: Emotion Level 1
   PL: Emocje - Stadium 1
56. [Słowo kluczowe [EmotionLevelOne] — opis] - 최댓값 : 30\n- 최종 위력 +1\n- 모든 아군의 감정 단계 수치가 19가 될 때까지 19 초과로 증가하지 않음\n- 합 승리 시, 코인 앞면 적중 시, 적 처치 시 3 증가\n- 합 패배, 코인 뒷면 적중 시, 아군 사망 시 1 증가\n- 턴 종료시 모든 아군의 감정 단계 수치가 19면, 1 추가로 얻고 감정 단계 증가\n\n[지정 사서 전용 효과]\n- 재 : 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)
   źródło: BattleKeywords-walpu10.json :: dataList[id=EmotionLevelOne].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Final Power +1\n- Does not increase beyond 19 Stacks until all allies are at 19 Emotion Level Stacks\n- Gain 3 Stacks On Clash Win, On Heads Hit, and On Kill\n- Gain 1 Stack On Clash Lose, On Tails Hit, and on Ally Death\n- Turn End: If all allies are at 19 Emotion Level Stacks, gain 1 more Stack and increase Emotion Level stage\n\n[Patron Librarian Exclusive Effect]\n- Ashes: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)
   PL: - Maks. wartość: 30\n- Moc końcowa +1\n- Nie rośnie powyżej 19, dopóki wartość stadium emocji wszystkich sojuszników nie osiągnie 19\n- Po wygranym starciu, przy trafieniu monetą z orłem i po zabiciu wroga rośnie o 3\n- Po przegranym starciu, przy trafieniu monetą z reszką i po śmierci sojusznika rośnie o 1\n- Jeśli na koniec tury wartość stadium emocji wszystkich sojuszników wynosi 19, zyskuje o 1 więcej i stadium emocji rośnie\n\n[Efekt tylko dla Bibliotekarza Piętra]\n- Popiół: po przyjęciu ciosu nakłada na atakującego Oparzenie 1~3. Po przyjęciu ciosu ma 40% szans, by na następną turę zyskać zdolność ‘przy trafieniu umiejętnością nakłada Oparzenie 1’ (nie kumuluje się)
57. [Słowo kluczowe [EmotionLevelTwo] — nazwa] 감정 2단계
   źródło: BattleKeywords-walpu10.json :: dataList[id=EmotionLevelTwo].name
   kontekst: identyfikator tagu w tekstach: `[EmotionLevelTwo]`
   limit: do 40 znaków
   EN: Emotion Level 2
   PL: Emocje - Stadium 2
58. [Słowo kluczowe [EmotionLevelTwo] — opis] - 최댓값 : 30\n- 최종 위력 +2\n- 모든 아군의 감정 단계 수치가 29가 될 때까지 29 초과로 증가하지 않음\n- 합 승리 시, 코인 앞면 적중 시, 적 처치 시 3 증가\n- 합 패배, 코인 뒷면 적중 시, 아군 사망 시 1 증가\n- 턴 종료시 모든 아군의 감정 단계 수치가 29면, 1 추가로 얻고 감정 단계 증가\n\n[지정 사서 전용 효과]\n- 재 : 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)\n- 그리웠던 옛날의 포옹 : 합 승리 시 20% 확률로 대상에게 진동 폭발. 동일한 대상과 합을 할수록 확률이 증가함 (1합당 2%, 최대 50%)
   źródło: BattleKeywords-walpu10.json :: dataList[id=EmotionLevelTwo].desc
   limit: do 920 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Final Power +2\n- Does not increase beyond 29 Stacks until all allies are at 29 Emotion Level Stacks\n- Gain 3 Stacks On Clash Win, On Heads Hit, and On Kill\n- Gain 1 Stack On Clash Lose, On Tails Hit, and on Ally Death\n- Turn End: If all allies are at 29 Emotion Level Stacks, gain 1 more Stack and increase Emotion Level stage\n\n[Patron Librarian Exclusive Effect]\n- Ashes: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)\n- Nostalgic Embrace of the Old Days: On Clash Win, 20% chance to trigger Tremor Burst on target; chance increases with every Clash against the same target (2% for every Clash, max 50%)
   PL: - Maks. wartość: 30\n- Moc końcowa +2\n- Nie rośnie powyżej 29, dopóki wartość stadium emocji wszystkich sojuszników nie osiągnie 29\n- Po wygranym starciu, przy trafieniu monetą z orłem i po zabiciu wroga rośnie o 3\n- Po przegranym starciu, przy trafieniu monetą z reszką i po śmierci sojusznika rośnie o 1\n- Jeśli na koniec tury wartość stadium emocji wszystkich sojuszników wynosi 29, zyskuje o 1 więcej i stadium emocji rośnie\n\n[Efekt tylko dla Bibliotekarza Piętra]\n- Popiół: po przyjęciu ciosu nakłada na atakującego Oparzenie 1~3. Po przyjęciu ciosu ma 40% szans, by na następną turę zyskać zdolność ‘przy trafieniu umiejętnością nakłada Oparzenie 1’ (nie kumuluje się)\n- Uścisk z utęsknionych dni: po wygranym starciu 20% szans na wywołanie Wybuchu Drżenia u celu. Szansa rośnie z każdym starciem z tym samym celem (2% za starcie, maks. 50%)
59. [Słowo kluczowe [EmotionLevelThree] — nazwa] 감정 3단계
   źródło: BattleKeywords-walpu10.json :: dataList[id=EmotionLevelThree].name
   kontekst: identyfikator tagu w tekstach: `[EmotionLevelThree]`
   limit: do 40 znaków
   EN: Emotion Level 3
   PL: Emocje - Stadium 3
60. [Słowo kluczowe [EmotionLevelThree] — opis] - 최댓값 : 30\n- 최종 위력 +3\n\n[지정 사서 전용 효과]\n- 재 : 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)\n- 그리웠던 옛날의 포옹 : 합 승리 시 20% 확률로 대상에게 진동 폭발. 동일한 대상과 합을 할수록 확률이 증가함 (1합당 2%, 최대 50%)\n- 식탐 : 자신의 공격 대상이 이번 턴에 피해를 받았다면, 적중 시 피해량이 1-3 증가하고, 체력을 2-5 회복함
   źródło: BattleKeywords-walpu10.json :: dataList[id=EmotionLevelThree].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Final Power +3\n\n[Patron Librarian Exclusive Effect]\n- Ashes: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)\n- Nostalgic Embrace of the Old Days: On Clash Win, 20% chance to trigger Tremor Burst on target; chance increases with every Clash against the same target (2% for every Clash, max 50%)\n- Gluttony: If this unit's attack target has taken damage this turn, deal 1-3 additional damage On Hit and heal 2-5 HP
   PL: - Maks. wartość: 30\n- Moc końcowa +3\n\n[Efekt tylko dla Bibliotekarza Piętra]\n- Popiół: po przyjęciu ciosu nakłada na atakującego Oparzenie 1~3. Po przyjęciu ciosu ma 40% szans, by na następną turę zyskać zdolność ‘przy trafieniu umiejętnością nakłada Oparzenie 1’ (nie kumuluje się)\n- Uścisk z utęsknionych dni: po wygranym starciu 20% szans na wywołanie Wybuchu Drżenia u celu. Szansa rośnie z każdym starciem z tym samym celem (2% za starcie, maks. 50%)\n- Łakomstwo: jeśli cel ataku otrzymał już w tej turze obrażenia, przy trafieniu obrażenia +1-3 i odzyskuje 2-5 pkt HP
61. [Słowo kluczowe [WalpuTenHard] — nazwa] 어려움 난이도
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenHard].name
   kontekst: identyfikator tagu w tekstach: `[WalpuTenHard]`
   limit: do 40 znaków
   EN: Hard Difficulty
   PL: Poziom Trudności Hard
62. [Słowo kluczowe [WalpuTenHard] — opis] - 최대 체력 50% 증가\n- 흐트러짐 구간 중 첫번째 흐트러짐 구간 삭제\n- 공격 레벨 +3\n- 화상, 출혈, 진동, 파열, 침잠의 위력이 최대 30까지 누적되고 횟수는 최대 10까지 누적됨\n- 출혈, 진동, 파열, 침잠으로 받는 피해량 -30%
   źródło: BattleKeywords-walpu10.json :: dataList[id=WalpuTenHard].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max HP +50%\n- Remove the first Stagger Threshold\n- Offense Level +3\n- Max Potency cap for Burn, Bleed, Tremor, Rupture, Sinking: 30\n- Max Count cap for Burn, Bleed, Tremor, Rupture, Sinking: 10\n- Take -30% damage from Bleed, Tremor, Rupture, Sinking
   PL: - Maks. HP +50%\n- Usuwa pierwszy próg przełamania\n- Poziom ataku +3\n- Moc Oparzenia, Krwawienia, Drżenia, Rozerwania i Zatonięcia kumuluje się maks. do 30, a licznik maks. do 10\n- Obrażenia otrzymywane od Krwawienia, Drżenia, Rozerwania i Zatonięcia -30%
63. [Słowo kluczowe [HistoryAshes] — nazwa] 도서관의 책장 - 재
   źródło: BattleKeywords-walpu10.json :: dataList[id=HistoryAshes].name
   kontekst: identyfikator tagu w tekstach: `[HistoryAshes]`
   limit: do 40 znaków
   EN: Pages of the Library - Ashes
   PL: Stronica z Biblioteki - Popiół
64. [Słowo kluczowe [HistoryAshes] — opis] 피격 시 공격자에게 화상을 1~3 부여. 피격 시 40% 확률로 다음 턴 동안 '스킬 적중 시 화상 1 부여' 능력을 얻음 (중첩불가)
   źródło: BattleKeywords-walpu10.json :: dataList[id=HistoryAshes].desc
   limit: do 200 znaków
   EN: When hit, inflict 1~3 Burn on the attacker and 40% chance to gain the "On Hit using Skills, inflict 1 Burn" effect for the next turn (does not Stack)
   PL: Po przyjęciu ciosu nakłada na atakującego Oparzenie 1~3. Po przyjęciu ciosu ma 40% szans, by na następną turę zyskać zdolność ‘przy trafieniu umiejętnością nakłada Oparzenie 1’ (nie kumuluje się)
65. [Słowo kluczowe [HistoryAshes] — tekst klimatyczny] “까맣게 타버린 몸은 그 아이의 부서진 희망, 그럼에도 여전히 타오르는 촛불은 애정을 갈구하는 집착이라고 볼 수 있습니다.”
   źródło: BattleKeywords-walpu10.json :: dataList[id=HistoryAshes].flavor
   limit: do 170 znaków
   EN: "The charred body represents the child's crumbled hope, while the ever-blazing flame represents the obsession for affection."
   PL: “Zwęglone na czarno ciało to jej strzaskana nadzieja, a wciąż płonącą świecę można uznać za obsesyjne łaknienie czułości.”
66. [Słowo kluczowe [HistoryNostalgicEmbraceOfTheOldDays] — nazwa] 도서관의 책장 - 그리웠던 옛날의 포옹
   źródło: BattleKeywords-walpu10.json :: dataList[id=HistoryNostalgicEmbraceOfTheOldDays].name
   kontekst: identyfikator tagu w tekstach: `[HistoryNostalgicEmbraceOfTheOldDays]`
   limit: do 80 znaków
   EN: Pages of the Library - Nostalgic Embrace of the Old Days
   PL: Stronica z Biblioteki - Uścisk z utęsknionych dni
67. [Słowo kluczowe [HistoryNostalgicEmbraceOfTheOldDays] — opis] 합 승리 시 20% 확률로 대상에게 진동 폭발. 동일한 대상과 합을 할수록 확률이 증가함 (1합당 2%, 최대 50%)
   źródło: BattleKeywords-walpu10.json :: dataList[id=HistoryNostalgicEmbraceOfTheOldDays].desc
   limit: do 190 znaków
   EN: On Clash Win, 20% chance to trigger Tremor Burst on target; chance increases with every Clash against the same target (2% for every Clash, max 50%)
   PL: Po wygranym starciu 20% szans na wywołanie Wybuchu Drżenia u celu. Szansa rośnie z każdym starciem z tym samym celem (2% za starcie, maks. 50%)
68. [Słowo kluczowe [HistoryNostalgicEmbraceOfTheOldDays] — tekst klimatyczny] 테디가 누군가를 꽉 껴안고 있었죠. 테디는 포옹을 매우 좋아했거든요. 그런데 조금 이상했어요.
   źródło: BattleKeywords-walpu10.json :: dataList[id=HistoryNostalgicEmbraceOfTheOldDays].flavor
   limit: do 120 znaków
   EN: Teddy was hugging someone tightly. Teddy loved hugs. But something was odd.
   PL: Teddy ściskał kogoś z całej siły. Teddy przecież uwielbiał się przytulać. Tylko że coś tu było nie tak.
69. [Słowo kluczowe [HistoryGluttony] — nazwa] 도서관의 책장 - 식탐
   źródło: BattleKeywords-walpu10.json :: dataList[id=HistoryGluttony].name
   kontekst: identyfikator tagu w tekstach: `[HistoryGluttony]`
   limit: do 50 znaków
   EN: Pages of the Library - Gluttony
   PL: Stronica z Biblioteki - Łakomstwo
70. [Słowo kluczowe [HistoryGluttony] — opis] 자신의 공격 대상이 이번 턴에 피해를 받았다면, 적중 시 피해량이 1-3 증가하고, 체력을 2-5 회복함
   źródło: BattleKeywords-walpu10.json :: dataList[id=HistoryGluttony].desc
   limit: do 140 znaków
   EN: If this unit's attack target has taken damage this turn, deal 1-3 additional damage On Hit and heal 2-5 HP
   PL: Jeśli cel ataku otrzymał już w tej turze obrażenia, przy trafieniu obrażenia +1-3 i odzyskuje 2-5 pkt HP
71. [Słowo kluczowe [HistoryGluttony] — tekst klimatyczny] 요정들은 단지 고기를 좋아하는 괴물이었고, '보호하는' 행위는 고기의 신선도가 떨어지는 걸 방지하기 위해서였다.
   źródło: BattleKeywords-walpu10.json :: dataList[id=HistoryGluttony].flavor
   limit: do 150 znaków
   EN: The fairies were no more than carnivorous monsters, and their "protection" was their method to keep the meat fresh.
   PL: Wróżki były zwykłymi mięsożernymi potworami, a całe ich ‘opiekowanie się’ służyło temu, żeby mięso nie straciło świeżości.
72. [Słowo kluczowe [DawnOffice_LowMorale] — nazwa] 새벽 사무소
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOffice_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[DawnOffice_LowMorale]`
   limit: do 40 znaków
   EN: Dawn Office
   PL: Biuro Jutrzenka
73. [Słowo kluczowe [DawnOffice_LowMorale] — opis] - 사기 저하\n- 화상이 있는 적에게 가하는 피해량 -5%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +5%
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOffice_LowMorale].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal -5% damage to enemies that have Burn\n- +5% to Stagger Threshold raised against enemies that have Tremor
   PL: - Niskie morale\n- Obrażenia zadawane wrogom z Oparzeniem -5%\n- Obrażenia przełamania zadawane wrogom z Drżeniem +5%
74. [Słowo kluczowe [DawnOffice_Panic] — nazwa] 새벽 사무소
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOffice_Panic].name
   kontekst: identyfikator tagu w tekstach: `[DawnOffice_Panic]`
   (powtórzenie elementu 72 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
75. [Słowo kluczowe [DawnOffice_Panic] — opis] - 패닉\n- 화상이 있는 적에게 가하는 피해량 -10%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +10%
   źródło: BattleKeywords-walpu10.json :: dataList[id=DawnOffice_Panic].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Deal -10% damage to enemies that have Burn\n- +10% to Stagger Threshold raised against enemies that have Tremor
   PL: - Panika\n- Obrażenia zadawane wrogom z Oparzeniem -10%\n- Obrażenia przełamania zadawane wrogom z Drżeniem +10%
76. [Słowo kluczowe [WedgeOffice_LowMorale] — nazwa] 쐐기 사무소
   źródło: BattleKeywords-walpu10.json :: dataList[id=WedgeOffice_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[WedgeOffice_LowMorale]`
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
77. [Słowo kluczowe [WedgeOffice_LowMorale] — opis] - 사기 저하\n- 크리티컬 피해량 -5%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +5%
   źródło: BattleKeywords-walpu10.json :: dataList[id=WedgeOffice_LowMorale].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Deal -5% damage on Critical Hit\n- +5% to Stagger Threshold raised against enemies that have Tremor
   PL: - Niskie morale\n- Obrażenia krytyczne -5%\n- Obrażenia przełamania zadawane wrogom z Drżeniem +5%
78. [Słowo kluczowe [WedgeOffice_Panic] — nazwa] 쐐기 사무소
   źródło: BattleKeywords-walpu10.json :: dataList[id=WedgeOffice_Panic].name
   kontekst: identyfikator tagu w tekstach: `[WedgeOffice_Panic]`
   (powtórzenie elementu 10 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
79. [Słowo kluczowe [WedgeOffice_Panic] — opis] - 패닉\n- 크리티컬 피해량 -10%\n- 진동이 있는 적에게 가하는 흐트러짐 피해량 +10%
   źródło: BattleKeywords-walpu10.json :: dataList[id=WedgeOffice_Panic].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Deal -10% damage on Critical Hit\n- +10% to Stagger Threshold raised against enemies that have Tremor
   PL: - Panika\n- Obrażenia krytyczne -10%\n- Obrażenia przełamania zadawane wrogom z Drżeniem +10%
80. [Słowo kluczowe [WaxWing_LowMorale] — nazwa] 밀랍날개
   źródło: BattleKeywords-walpu10.json :: dataList[id=WaxWing_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[WaxWing_LowMorale]`
   limit: do 40 znaków
   EN: Waxen Pinion
   PL: Woskowe Skrzydła
81. [Słowo kluczowe [WaxWing_LowMorale] — opis] - 사기 저하\n- 취약 1 얻음\n- 화상이 있는 적에게 가하는 피해량 +10%
   źródło: BattleKeywords-walpu10.json :: dataList[id=WaxWing_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 Fragile\n- Deal +10% damage to enemies that have Burn
   PL: - Niskie morale\n- Zyskuje Podatność 1\n- Obrażenia zadawane wrogom z Oparzeniem +10%
82. [Słowo kluczowe [WaxWing_Panic] — nazwa] 밀랍날개
   źródło: BattleKeywords-walpu10.json :: dataList[id=WaxWing_Panic].name
   kontekst: identyfikator tagu w tekstach: `[WaxWing_Panic]`
   (powtórzenie elementu 80 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
83. [Słowo kluczowe [WaxWing_Panic] — opis] - 패닉\n- 취약 1 얻음\n- 화상이 있는 적에게 가하는 피해량 +25%
   źródło: BattleKeywords-walpu10.json :: dataList[id=WaxWing_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 1 Fragile\n- Deal +25% damage to enemies that have Burn
   PL: - Panika\n- Zyskuje Podatność 1\n- Obrażenia zadawane wrogom z Oparzeniem +25%

## Słowa kluczowe bitwy — BattleKeywords-walpu4
- plik gry: `BattleKeywords-walpu4.json` (opisy wyświetlane w dymkach pomocy podczas walki)

84. [Słowo kluczowe [RedEyeFirst] — nazwa] 적안
   źródło: BattleKeywords-walpu4.json :: dataList[id=RedEyeFirst].name
   kontekst: identyfikator tagu w tekstach: `[RedEyeFirst]`
   limit: do 40 znaków
   EN: Red Eyes
   PL: Czerwone Oczy
85. [Słowo kluczowe [RedEyeFirst] — opis] - 기본 스킬 코인 효과의 출혈 부여 값 +1\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 적안\n· 2단계 (8~15) : 적안 - 경계\n· 3단계 (16~20) : 적안 - 포식\n- 버프를 강화하면 기본 스킬 코인 효과의 출혈 부여량이 강화 단계만큼 증가 (최대 3)
   źródło: BattleKeywords-walpu4.json :: dataList[id=RedEyeFirst].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Skill Coin effects inflict +1 more Bleed\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Resource used by certain Skills for additional effects\n- Enhances the buff based on Value\n· Stage 1 (1~7) : Red Eyes\n· Stage 2 (8~15) : Red Eyes - Alert\n· Stage 3 (16~20) : Red Eyes - Devouring\n- The amount of additional bleed inflicted by the first line of this buff is equal to the buff enhancement Stage (max 3)
   PL: - Wartość Krwawienia nakładanego efektami monet umiejętności bazowych +1\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Czerwone Oczy\n· Stopień 2 (8~15): Czerwone Oczy - Czujność\n· Stopień 3 (16~20): Czerwone Oczy - Pożeranie\n- Po wzmocnieniu Krwawienie nakładane efektami monet umiejętności bazowych rośnie o stopień wzmocnienia (maks. 3)
86. [Słowo kluczowe [RedEyeSecond] — nazwa] 적안 - 경계
   źródło: BattleKeywords-walpu4.json :: dataList[id=RedEyeSecond].name
   kontekst: identyfikator tagu w tekstach: `[RedEyeSecond]`
   limit: do 40 znaków
   EN: Red Eyes - Alert
   PL: Czerwone Oczy - Czujność
87. [Słowo kluczowe [RedEyeSecond] — opis] - 기본 스킬 코인 효과의 출혈 부여 값 +2\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 적안\n· 2단계 (8~15) : 적안 - 경계\n· 3단계 (16~20) : 적안 - 포식\n- 버프를 강화하면 기본 스킬 코인 효과의 출혈 부여량이 강화 단계만큼 증가 (최대 3)
   źródło: BattleKeywords-walpu4.json :: dataList[id=RedEyeSecond].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Skill Coin effects inflict +2 more Bleed\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Resource used by certain Skills for additional effects\n- Enhances the buff based on Value\n· Stage 1 (1~7) : Red Eyes\n· Stage 2 (8~15) : Red Eyes - Alert\n· Stage 3 (16~20) : Red Eyes - Devouring\n- The amount of additional bleed inflicted by the first line of this buff is equal to the buff enhancement Stage (max 3)
   PL: - Wartość Krwawienia nakładanego efektami monet umiejętności bazowych +2\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Czerwone Oczy\n· Stopień 2 (8~15): Czerwone Oczy - Czujność\n· Stopień 3 (16~20): Czerwone Oczy - Pożeranie\n- Po wzmocnieniu Krwawienie nakładane efektami monet umiejętności bazowych rośnie o stopień wzmocnienia (maks. 3)
88. [Słowo kluczowe [RedEyeThird] — nazwa] 적안 - 포식
   źródło: BattleKeywords-walpu4.json :: dataList[id=RedEyeThird].name
   kontekst: identyfikator tagu w tekstach: `[RedEyeThird]`
   limit: do 40 znaków
   EN: Red Eyes - Devouring
   PL: Czerwone Oczy - Pożeranie
89. [Słowo kluczowe [RedEyeThird] — opis] - 기본 스킬 코인 효과의 출혈 부여 값 +3\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 적안\n· 2단계 (8~15) : 적안 - 경계\n· 3단계 (16~20) : 적안 - 포식\n- 버프를 강화하면 기본 스킬 코인 효과의 출혈 부여량이 강화 단계만큼 증가 (최대 3)
   źródło: BattleKeywords-walpu4.json :: dataList[id=RedEyeThird].desc
   limit: do 530 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Skill Coin effects inflict +3 more Bleed\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Resource used by certain Skills for additional effects\n- Enhances the buff based on Value\n· Stage 1 (1~7) : Red Eyes\n· Stage 2 (8~15) : Red Eyes - Alert\n· Stage 3 (16~20) : Red Eyes - Devouring\n- The amount of additional bleed inflicted by the first line of this buff is equal to the buff enhancement Stage (max 3)
   PL: - Wartość Krwawienia nakładanego efektami monet umiejętności bazowych +3\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Czerwone Oczy\n· Stopień 2 (8~15): Czerwone Oczy - Czujność\n· Stopień 3 (16~20): Czerwone Oczy - Pożeranie\n- Po wzmocnieniu Krwawienie nakładane efektami monet umiejętności bazowych rośnie o stopień wzmocnienia (maks. 3)
90. [Słowo kluczowe [PenanceFirst] — nazwa] 참회
   źródło: BattleKeywords-walpu4.json :: dataList[id=PenanceFirst].name
   kontekst: identyfikator tagu w tekstach: `[PenanceFirst]`
   limit: do 40 znaków
   EN: Penitence
   PL: Skrucha
91. [Słowo kluczowe [PenanceFirst] — opis] - 참회를 얻는 기본 스킬 코인 적중 시, 2만큼 정신력 회복\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 턴 시작 시, 최대 체력의 (참회)%만큼 보호막을 얻음\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 참회\n· 2단계 (8~15) : 참회 - 경계\n· 3단계 (16~20) : 참회 - 고해\n- 버프를 강화하면 참회를 얻는 기본 스킬 코인 적중 시, (강화 단계 x 2)만큼 정신력 회복.
   źródło: BattleKeywords-walpu4.json :: dataList[id=PenanceFirst].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 2 SP On Hit with Base Skill Coins that gain Penitence\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Turn Start: gain (Penitence)% of max HP as Shield\n- Resource used by certain Skills for additional effects\n- Enhances the buff Stage based on Value\n· Stage 1 (1~7) : Penitence\n· Stage 2 (8~15) : Penitence - Periphery\n· Stage 3 (16~20) : Penitence - Confession\n- The amount of SP healed by the first line of this buff is based on the enhancement Stage (enhancement Stage x 2)
   PL: - Przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje 2 pkt Poczytalności\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Na początku tury zyskuje Tarczę równą (Skrucha)% maks. HP\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Skrucha\n· Stopień 2 (8~15): Skrucha - Czujność\n· Stopień 3 (16~20): Skrucha - Spowiedź\n- Po wzmocnieniu przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje (stopień wzmocnienia x 2) pkt Poczytalności.
92. [Słowo kluczowe [PenanceSecond] — nazwa] 참회 - 경계
   źródło: BattleKeywords-walpu4.json :: dataList[id=PenanceSecond].name
   kontekst: identyfikator tagu w tekstach: `[PenanceSecond]`
   limit: do 40 znaków
   EN: Penitence - Periphery
   PL: Skrucha - Czujność
93. [Słowo kluczowe [PenanceSecond] — opis] - 참회를 얻는 기본 스킬 코인 적중 시, 4만큼 정신력 회복\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 턴 시작 시, 최대 체력의 (참회)%만큼 보호막을 얻음\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 참회\n· 2단계 (8~15) : 참회 - 경계\n· 3단계 (16~20) : 참회 - 고해\n- 버프를 강화하면 참회를 얻는 기본 스킬 코인 적중 시, (강화 단계 x 2)만큼 정신력 회복.
   źródło: BattleKeywords-walpu4.json :: dataList[id=PenanceSecond].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 4 SP On Hit with Base Skill Coins that gain Penitence\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Turn Start: gain (Penitence)% of max HP as Shield\n- Resource used by certain Skills for additional effects\n- Enhances the buff Stage based on Value\n· Stage 1 (1~7) : Penitence\n· Stage 2 (8~15) : Penitence - Periphery\n· Stage 3 (16~20) : Penitence - Confession\n- The amount of SP healed by the first line of this buff is based on the enhancement Stage (enhancement Stage x 2)
   PL: - Przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje 4 pkt Poczytalności\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Na początku tury zyskuje Tarczę równą (Skrucha)% maks. HP\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Skrucha\n· Stopień 2 (8~15): Skrucha - Czujność\n· Stopień 3 (16~20): Skrucha - Spowiedź\n- Po wzmocnieniu przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje (stopień wzmocnienia x 2) pkt Poczytalności.
94. [Słowo kluczowe [PenanceThird] — nazwa] 참회 - 고해
   źródło: BattleKeywords-walpu4.json :: dataList[id=PenanceThird].name
   kontekst: identyfikator tagu w tekstach: `[PenanceThird]`
   limit: do 40 znaków
   EN: Penitence - Confession
   PL: Skrucha - Spowiedź
95. [Słowo kluczowe [PenanceThird] — opis] - 참회를 얻는 기본 스킬 코인 적중 시, 6만큼 정신력 회복\n- 최댓값 : 20\n- 특수 충전 (위력 고정)\n- 턴 시작 시, 최대 체력의 (참회)%만큼 보호막을 얻음\n- 소모 시, 특정 스킬의 능력이 상승함\n- 수치에 따라 버프가 강화됨\n· 1단계 (1~7) : 참회\n· 2단계 (8~15) : 참회 - 경계\n· 3단계 (16~20) : 참회 - 고해\n- 버프를 강화하면 참회를 얻는 기본 스킬 코인 적중 시, (강화 단계 x 2)만큼 정신력 회복.
   źródło: BattleKeywords-walpu4.json :: dataList[id=PenanceThird].desc
   limit: do 620 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Heal 6 SP On Hit with Base Skill Coins that gain Penitence\n- Max Value : 20\n- Unique Charge (fixed Potency)\n- Turn Start: gain (Penitence)% of max HP as Shield\n- Resource used by certain Skills for additional effects\n- Enhances the buff Stage based on Value\n· Stage 1 (1~7) : Penitence\n· Stage 2 (8~15) : Penitence - Periphery\n· Stage 3 (16~20) : Penitence - Confession\n- The amount of SP healed by the first line of this buff is based on the enhancement Stage (enhancement Stage x 2)
   PL: - Przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje 6 pkt Poczytalności\n- Maks. wartość: 20\n- Specjalny Ładunek (stała moc)\n- Na początku tury zyskuje Tarczę równą (Skrucha)% maks. HP\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Wzmocnienie rośnie wraz z wartością:\n· Stopień 1 (1~7): Skrucha\n· Stopień 2 (8~15): Skrucha - Czujność\n· Stopień 3 (16~20): Skrucha - Spowiedź\n- Po wzmocnieniu przy trafieniu monetą umiejętności bazowej, która daje Skruchę, odzyskuje (stopień wzmocnienia x 2) pkt Poczytalności.
96. [Słowo kluczowe [Emptiness] — nazwa] 하얗게 태워버렸군
   źródło: BattleKeywords-walpu4.json :: dataList[id=Emptiness].name
   kontekst: identyfikator tagu w tekstach: `[Emptiness]`
   limit: do 40 znaków
   EN: Only Ashes Remain
   PL: Do Białego Popiołu
97. [Słowo kluczowe [Emptiness] — opis] - 적안과 참회를 보유할 수 없음\n- 기본 스킬 효과로 적안 획득 시, 자신과 현재 체력 비율이 가장 낮은 아군의 체력을 자신의 최대 체력의 (적안 획득량)%만큼 회복 (턴 당 2회)\n- 기본 스킬 효과로 참회 획득 시, 자신과 현재 정신력이 가장 낮은 아군의 정신력을 (참회 획득량/2)만큼 회복 (턴 당 2회)\n- 턴 종료 시 효과 소멸됨
   źródło: BattleKeywords-walpu4.json :: dataList[id=Emptiness].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Cannot maintain Red Eyes & Penitence\n- When gaining Red Eyes with Base Skill effects, heal self and 1 ally with the lowest HP percentage by (Red Eyes gained)% of this unit's max HP (2 times per turn)\n- When gaining Penitence with Base Skill effects, heal self and 1 ally with the least SP by ((Penitence gained)/2) SP (2 times per turn)\n- Turn End: this effect expires
   PL: - Nie może mieć Czerwonych Oczu ani Skruchy\n- Przy zyskaniu Czerwonych Oczu z efektu umiejętności bazowej ta jednostka i sojusznik z najniższym obecnie procentem HP odzyskują HP równe (zyskana wartość Czerwonych Oczu)% maks. HP tej jednostki (2 razy na turę)\n- Przy zyskaniu Skruchy z efektu umiejętności bazowej ta jednostka i sojusznik z najniższą obecnie Poczytalnością odzyskują (zyskana wartość Skruchy/2) pkt Poczytalności (2 razy na turę)\n- Efekt znika na koniec tury
98. [Słowo kluczowe [SinkingWhite] — nazwa] 나비
   źródło: BattleKeywords-walpu4.json :: dataList[id=SinkingWhite].name
   kontekst: identyfikator tagu w tekstach: `[SinkingWhite]`
   limit: do 40 znaków
   EN: Butterfly
   PL: Motyl
99. [Słowo kluczowe [SinkingWhite] — opis] - 특수 침잠\n- 기본값 : 0, 최댓값 : 15\n- 이 효과의 위력을 산나비, 횟수를 죽은나비로 간주함.\n- 피격 시 공격자의 정신력을 (산나비/4)만큼 회복 (최소 1. 소수점 버림).\n- 피격 시 정신력이 0 미만이면, 죽은나비 1당 (침잠 위력/5)만큼 우울 피해를 받음. (최대 우울 피해 값 : 30. 소수점 버림. 정신력이 없는 대상에게는 피해가 절반으로 적용.)\n- 턴 종료 시 이 효과의 죽은나비 0으로 초기화, 이 효과의 산나비만큼 침잠 부여 후 산나비가 죽은나비로 변환.\n- 이 효과의 부여값은 외부 효과로 늘릴 수 없음. 침잠 부여값+ 효과를 받으면, 추가 부여값만큼 나비 대신 침잠이 부여됨.\n- 산나비와 죽은나비가 모두 0이 되면 효과가 제거됨.
   źródło: BattleKeywords-walpu4.json :: dataList[id=SinkingWhite].desc
   limit: do 1010 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Sinking\n- Base Value: 0, Max Value: 15\n- The Potency and the Count of this effect are called "The Living" and "The Departed", respectively.\n- When hit, the attacker heals (The Living/4) SP. (min 1; rounded down)\n- When hit, and if this unit's SP is at less than 0, take (Sinking Potency/5) Gloom damage for every value of The Departed. (max Gloom damage 30; rounded down; deals half damage to targets that are Non-SP Units.)\n- Turn End: Reset The Departed of this effect to 0; then, gain Sinking equal to The Living and convert The Living into The Departed.\n- No external effects can raise the amount of Butterfly inflicted. "Inflict additional Sinking" effects inflict additional Sinking instead of additional Butterfly.\n- This effect expires when both The Living and The Departed reach 0.
   PL: - Specjalne Zatonięcie\n- Wartość bazowa: 0, maks. wartość: 15\n- Moc tego efektu to Żywe Motyle, a licznik to Martwe Motyle.\n- Po przyjęciu ciosu atakujący odzyskuje (Żywe Motyle/4) pkt Poczytalności (min. 1; z zaokrągleniem w dół).\n- Jeśli po przyjęciu ciosu Poczytalność jest poniżej 0, za każdy punkt Martwych Motyli otrzymuje (moc Zatonięcia/5) obrażeń od Przygnębienia. (Maks. obrażenia od Przygnębienia: 30. Z zaokrągleniem w dół. Cele bez Poczytalności otrzymują połowę obrażeń.)\n- Na koniec tury Martwe Motyle tego efektu wracają do 0, nakłada Zatonięcie równe Żywym Motylom tego efektu, po czym Żywe Motyle zmieniają się w Martwe Motyle.\n- Nakładanej wartości tego efektu nie można zwiększyć efektami z zewnątrz. Przy efekcie zwiększającym nakładane Zatonięcie zamiast Motyla nakładane jest Zatonięcie o tę dodatkową wartość.\n- Efekt znika, gdy Żywe i Martwe Motyle spadną do 0.
100. [Słowo kluczowe [SinkingBlack] — nazwa] 구버전 효과
   źródło: BattleKeywords-walpu4.json :: dataList[id=SinkingBlack].name
   kontekst: identyfikator tagu w tekstach: `[SinkingBlack]`
   limit: do 40 znaków
   EN: !!!OUDATED EFFECT!!!
   PL: Efekt ze Starej Wersji
101. [Słowo kluczowe [BulletLament] — nazwa] 산나비·죽은나비
   źródło: BattleKeywords-walpu4.json :: dataList[id=BulletLament].name
   kontekst: identyfikator tagu w tekstach: `[BulletLament]`
   limit: do 40 znaków
   EN: The Living & The Departed
   PL: Żywe i Martwe Motyle
102. [Słowo kluczowe [BulletLament] — opis] - 특수 탄환\n- 위력 + 횟수의 최댓값 : 20\n- 특정 스킬 사용 시 소모.\n- 소모 시 이 효과의 산나비(위력)와 죽은나비(횟수)를 무작위로 소모.\n- 소모 시 수치가 부족한 경우, 공격이 취소됨.
   źródło: BattleKeywords-walpu4.json :: dataList[id=BulletLament].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Ammo\n- The sum of Potency and Count maxes out at 20.\n- Consumed for certain Skills.\n- Whether The Living(Potency) or The Departed(Count) will be consumed for each shot is randomly determined\n- Some attacks cancel if this unit runs out of ammo.
   PL: - Specjalna Amunicja\n- Maks. suma mocy i licznika: 20\n- Zużywana przy użyciu określonych umiejętności.\n- Zużywa losowo Żywe Motyle (moc) i Martwe Motyle (licznik) tego efektu.\n- Jeśli przy zużyciu brakuje wartości, atak zostaje anulowany.
103. [Słowo kluczowe [TrainTeamCaptain] — nazwa] 교육팀 팀장
   źródło: BattleKeywords-walpu4.json :: dataList[id=TrainTeamCaptain].name
   kontekst: identyfikator tagu w tekstach: `[TrainTeamCaptain]`
   limit: do 40 znaków
   EN: Training Team Captain
   PL: Szef Zespołu Szkoleniowego
104. [Słowo kluczowe [TrainTeamCaptain] — opis] 해당 캐릭터의 슬롯 +1\n1스킬 수량 -1, 3스킬 수량 +1\n턴 시작 시 정신력 15 회복\n자신이 스킬로 화상, 출혈, 파열, 침잠, 진동을 부여할 때, 부여값 +1(특수 상태이상 포함)\n자신이 스킬로 호흡, 충전(특수 충전)을 얻을 때, 부여값 +1\n적 처치시 적을 처치한 속성의 EGO 자원 +2, 모든 속성의 EGO 자원 +1
   źródło: BattleKeywords-walpu4.json :: dataList[id=TrainTeamCaptain].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Skill Slot +1\nModify Skill pool: Gain 1 use of Skill 3, but lose 1 use of Skill 1\nTurn Start: heal 15 SP\nIncrease the amount of Burn, Bleed, Rupture, Sinking, or Tremor inflicted by +1 (including 'Unique Status Effects')\nIncrease the amount of Poise or Charge(including 'Unique Charge') gained by +1\nOn Kill, Gain +2 E.G.O resource to the Affinity of the Skill that defeated the enemy; gain +1 E.G.O resource to rest of the Affinities
   PL: Sloty tej postaci +1\nUmiejętność 1: -1 szt., Umiejętność 3: +1 szt.\nNa początku tury odzyskuje 15 pkt Poczytalności\nGdy nakłada umiejętnością Oparzenie, Krwawienie, Rozerwanie, Zatonięcie lub Drżenie, nakładana wartość +1 (w tym specjalne statusy)\nGdy zyskuje umiejętnością Oddech lub Ładunek (specjalny Ładunek), zyskiwana wartość +1\nPo zabiciu wroga zyskuje 2 zasoby E.G.O typu, którym zginął, i po 1 zasobie E.G.O każdego typu
105. [Słowo kluczowe [VioletUnderstand] — nazwa] 이해
   źródło: BattleKeywords-walpu4.json :: dataList[id=VioletUnderstand].name
   kontekst: identyfikator tagu w tekstach: `[VioletUnderstand]`
   limit: do 40 znaków
   EN: Understanding
   PL: Zrozumienie
106. [Słowo kluczowe [VioletUnderstand] — opis] 스택당 가하는 피해량 +5%\n스택당 받는 피해량 + 5%\n(최댓값 : 5)
   źródło: BattleKeywords-walpu4.json :: dataList[id=VioletUnderstand].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +5% damage per Stack\n- Take +5% damage per Stack\n(max value : 5)
   PL: Za każdy punkt wartości zadawane obrażenia +5%\nZa każdy punkt wartości otrzymywane obrażenia +5%\n(Maks. wartość: 5)
107. [Słowo kluczowe [MentalCrack] — nazwa] 정신 균열
   źródło: BattleKeywords-walpu4.json :: dataList[id=MentalCrack].name
   kontekst: identyfikator tagu w tekstach: `[MentalCrack]`
   limit: do 40 znaków
   EN: Mental Fracture
   PL: Pęknięcie Psychiki
108. [Słowo kluczowe [MentalCrack] — opis] 스택당 정신력 감소 효율 +1 (최대 5)\n5스택에 도달하면 스택이 소멸하고 정신력 10 피해\n턴 당 스택 1 감소
   źródło: BattleKeywords-walpu4.json :: dataList[id=MentalCrack].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: SP Loss Efficiency +1 per Stack (max 5)\nExpires when it reaches 5 Stack, and take 10 SP damage\nLose 1 Stack per turn
   PL: Za każdy punkt wartości utrata Poczytalności +1 (maks. 5)\nPo osiągnięciu 5 efekt znika i zadaje 10 pkt obrażeń Poczytalności\nWartość maleje o 1 na turę
109. [Słowo kluczowe [ImpendingCollapse] — nazwa] 붕괴 임박
   źródło: BattleKeywords-walpu4.json :: dataList[id=ImpendingCollapse].name
   kontekst: identyfikator tagu w tekstach: `[ImpendingCollapse]`
   limit: do 40 znaków
   EN: Imminent Decay
   PL: Nieuchronny Rozpad
110. [Słowo kluczowe [ImpendingCollapse] — opis] 턴 종료 시 스택 1 감소\n턴 시작 시 스택이 1 이하면, 특수 스킬을 사용함
   źródło: BattleKeywords-walpu4.json :: dataList[id=ImpendingCollapse].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Lose 1 Stack\nTurn Start: At 1- Stack, use a special Skill
   PL: Na koniec tury wartość maleje o 1\nJeśli na początku tury wartość wynosi najwyżej 1, używa specjalnej umiejętności
111. [Słowo kluczowe [ReloadLament] — nazwa] 재장전
   źródło: BattleKeywords-walpu4.json :: dataList[id=ReloadLament].name
   kontekst: identyfikator tagu w tekstach: `[ReloadLament]`
   limit: do 40 znaków
   EN: Reload
   PL: Przeładowanie
112. [Słowo kluczowe [ReloadLament] — opis] - 산나비·죽은나비(특수 탄환)에 적용되는 효과\n- 정신력을 ((30 - 보유한 산나비·죽은나비)/2)만큼 소모. (소수점 버림)\n- 보유한 산나비·죽은나비를 0으로 만들고, 산나비·죽은나비를 합하여 최댓값만큼 '죽어가는나비를본다.' 패시브의 확률에 따라 얻음.\n- 재장전 시 산나비와 죽은나비를 최소 1씩 얻음.
   źródło: BattleKeywords-walpu4.json :: dataList[id=ReloadLament].desc
   limit: do 460 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Effect applied to The Living & The Departed(Unique Ammo)\n- Consume (30 - (The Living + The Departed))/2 SP. (rounded down)\n- Reset both The Living and The Departed values on self to 0, and gain the max value of their sum based on the probabilities listed in the Passive 'ISeeTheDyingButterfly.'\n- On Reload, gain at least 1 of The Living and The Departed.
   PL: - Efekt stosowany do Żywych i Martwych Motyli (specjalnej Amunicji)\n- Zużywa ((30 - posiadane Żywe i Martwe Motyle)/2) pkt Poczytalności. (Z zaokrągleniem w dół)\n- Zeruje posiadane Żywe i Martwe Motyle, po czym zyskuje je w łącznej liczbie równej maks. wartości, zgodnie z szansami z pasywki ‘Widok umierającego motyla’.\n- Przy przeładowaniu zyskuje co najmniej po 1 Żywym i Martwym Motylu.

## Słowa kluczowe bitwy — BattleKeywords-walpu5
- plik gry: `BattleKeywords-walpu5.json` (opisy wyświetlane w dymkach pomocy podczas walki)

113. [Słowo kluczowe [Smoke] — nazwa] 연기
   źródło: BattleKeywords-walpu5.json :: dataList[id=Smoke].name
   kontekst: identyfikator tagu w tekstach: `[Smoke]`
   limit: do 40 znaków
   EN: Smoke
   PL: Dym
114. [Słowo kluczowe [Smoke] — opis] - 위력 최댓값: 10\n- 횟수 최댓값: 5\n- 수치가 9 이상이면, 최종 위력 +1\n- 수치당 받는 피해량 +5%\n- 턴 종료 시 횟수 1 감소
   źródło: BattleKeywords-walpu5.json :: dataList[id=Smoke].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Potency: 10\n- Max Count: 5\n- At 9+ Potency, Final Power +1\n- Take +5% damage for every Potency\n- Lose 1 Count at Turn End
   PL: - Maks. moc: 10\n- Maks. licznik: 5\n- Przy wartości 9 lub więcej moc końcowa +1\n- Za każdy punkt wartości otrzymywane obrażenia +5%\n- Na koniec tury licznik -1
115. [Słowo kluczowe [Church_LowMorale] — nazwa] 교단
   źródło: BattleKeywords-walpu5.json :: dataList[id=Church_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Church_LowMorale]`
   limit: do 40 znaków
   EN: The Church
   PL: Kościół
116. [Słowo kluczowe [Church_LowMorale] — opis] - 사기저하\n- 전투 중 연기 혹은 연기 횟수를 얻을 때, 추가로 1 얻음.\n- 턴 시작 시 취약 3, 피해량 증가 2, 수비 위력 증가 1 얻음
   źródło: BattleKeywords-walpu5.json :: dataList[id=Church_LowMorale].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Gain 1 additional Smoke or Smoke Count when gaining them\n- Turn Start: gain 3 Fragility, 2 Damage Up, and 1 Defense Power Up
   PL: - Niskie morale\n- Gdy w walce zyskuje Dym lub licznik Dymu, zyskuje o 1 więcej.\n- Na początku tury zyskuje Podatność 3, Wzrost Obrażeń 2 i Wzrost Mocy Obrony 1
117. [Słowo kluczowe [Church_Panic] — nazwa] 교단
   źródło: BattleKeywords-walpu5.json :: dataList[id=Church_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Church_Panic]`
   (powtórzenie elementu 115 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
118. [Słowo kluczowe [Church_Panic] — opis] - 패닉\n- 전투 중 연기 혹은 연기 횟수를 얻을 때, 추가로 2 얻음.\n- 턴 시작 시 취약 3, 피해량 증가 4, 수비 위력 증가 2 얻음
   źródło: BattleKeywords-walpu5.json :: dataList[id=Church_Panic].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Gain 2 additional Smoke or Smoke Count when gaining them\n- Turn Start: gain 3 Fragility, 4 Damage Up, and 2 Defense Power Up
   PL: - Panika\n- Gdy w walce zyskuje Dym lub licznik Dymu, zyskuje o 2 więcej.\n- Na początku tury zyskuje Podatność 3, Wzrost Obrażeń 4 i Wzrost Mocy Obrony 2
119. [Słowo kluczowe [MeatGearForce] — nazwa] 고기 톱니:강제
   źródło: BattleKeywords-walpu5.json :: dataList[id=MeatGearForce].name
   kontekst: identyfikator tagu w tekstach: `[MeatGearForce]`
   limit: do 40 znaków
   EN: Meat Gear: Coercion
   PL: Mięsne Tryby: Przymus
120. [Słowo kluczowe [MeatGearForce] — opis] - 체력이 1이 되더라도 전투 중에 죽지않음.\n- 턴 종료시 체력이 1 이라면, 사망함.
   źródło: BattleKeywords-walpu5.json :: dataList[id=MeatGearForce].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - HP does not drop below 1 HP during the Combat Phase.\n- This unit dies if it has 1 HP at Turn End.
   PL: - W trakcie walki nie ginie, nawet gdy HP spadnie do 1.\n- Ginie, jeśli na koniec tury ma 1 pkt HP.
121. [Słowo kluczowe [AllSetForShooting] — nazwa] 사격 준비 만전
   źródło: BattleKeywords-walpu5.json :: dataList[id=AllSetForShooting].name
   kontekst: identyfikator tagu w tekstach: `[AllSetForShooting]`
   limit: do 40 znaków
   EN: Ready to Fire
   PL: Pełna Gotowość do Strzału
122. [Słowo kluczowe [AllSetForShooting] — opis] - 스킬 슬롯 수 +1\n- 스킬 3 수량 +1, 대신 스킬 1 수량 -1\n- 사용하는 기본 공격 스킬에서 탄환을 소모하는 수만큼 피해량 +10%\n- 사용하는 공격 스킬에서 탄환을 얻는 스킬은 현재 보유한 마탄만큼 피해량 +10% (가장 높은 피해량 증가가 반영됨)\n- 스킬로 적 처치 시 자신을 포함하여 정신력이 가장 낮은 아군 2명 정신력 25 회복, 적을 처치한 스킬 속성의 E.G.O 자원 +2, 나머지 속성의 E.G.O 자원 +1
   źródło: BattleKeywords-walpu5.json :: dataList[id=AllSetForShooting].desc
   limit: do 600 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Modify Skill pool: Gain 1 use of Skill 3, but lose 1 use of Skill 1\n- Deal +10% damage for every Ammo the Base Attack Skill spends\n- Attack Skills that gain Ammo deal +10% damage for every Magic Bullet (applies whichever that has the highest damage gain)\n- On Kill with a Skill: heal 25 SP for 2 allies(including self) with the least SP; +2 E.G.O resources for the Affinity of the Skill that defeated the target; +1 E.G.O resource for all other Affinities
   PL: - Sloty umiejętności +1\n- Umiejętność 3: +1 szt., za to Umiejętność 1: -1 szt.\n- Obrażenia +10% za każdy punkt Amunicji zużywany przez używaną bazową umiejętność ataku\n- Używane umiejętności ataku dające Amunicję zadają o 10% więcej obrażeń za każdą posiadaną Zaczarowaną Kulę (liczy się najwyższy wzrost obrażeń)\n- Po zabiciu wroga umiejętnością 2 sojuszników z najniższą Poczytalnością (w tym ta jednostka) odzyskuje 25 pkt Poczytalności; zyskuje 2 zasoby E.G.O typu umiejętności, która zabiła, i po 1 zasobie pozostałych typów

## Słowa kluczowe bitwy — BattleKeywords-walpu6
- plik gry: `BattleKeywords-walpu6.json` (opisy wyświetlane w dymkach pomocy podczas walki)

123. [Słowo kluczowe [ColdBlackTear] — nazwa] 차갑고 검은 눈물
   źródło: BattleKeywords-walpu6.json :: dataList[id=ColdBlackTear].name
   kontekst: identyfikator tagu w tekstach: `[ColdBlackTear]`
   limit: do 40 znaków
   EN: Cold, Black Tears
   PL: Zimne, Czarne Łzy
124. [Słowo kluczowe [ColdBlackTear] — opis] - 최댓값: 5\n- 턴 시작시 합 위력 감소 1 얻음\n- 이 효과가 있는 상태로 피격 시 정신력이 (스택 x 2)만큼 감소함 (턴 당 1회, 적중한 코인이 파괴되었다면 발동 하지 않음)\n- 이 효과가 증오의 여왕에 의해 감소되었다면, 정신력 5 회복\n- 이 효과로 감소하는 정신력은 -40 이하로 내려가지 않음
   źródło: BattleKeywords-walpu6.json :: dataList[id=ColdBlackTear].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 5\n- Turn Start: gain 1 Clash Power Down\n- If this unit is hit while it has this effect, lose (Stack x 2) SP (once per turn; does not activate when hit by a Cracked Coin)\n- If Queen of Hatred reduced this effect, heal 5 SP\n- This effect cannot reduce this unit's SP below -40
   PL: - Maks. wartość: 5\n- Na początku tury zyskuje Spadek Siły Starcia 1\n- Po przyjęciu ciosu z tym efektem Poczytalność maleje o (wartość x 2) (1 raz na turę; nie działa, jeśli moneta, która trafiła, została zniszczona)\n- Jeśli ten efekt zmniejszyła Królowa Nienawiści, odzyskuje 5 pkt Poczytalności\n- Ten efekt nie obniża Poczytalności poniżej -40
125. [Słowo kluczowe [HelplessTear] — nazwa] 무력한 눈물
   źródło: BattleKeywords-walpu6.json :: dataList[id=HelplessTear].name
   kontekst: identyfikator tagu w tekstach: `[HelplessTear]`
   limit: do 40 znaków
   EN: Helpless Tears
   PL: Bezsilne Łzy
126. [Słowo kluczowe [HelplessTear] — opis] - 최댓값: 1\n- 공격 레벨 증가 3\n- 방어 레벨 감소 6\n- 모든 스킬의 가중치가 1 늘어남\n- 모든 스킬이 파괴 불가 코인이 됨\n- 침잠 위력 및 횟수 부여량 1 증가
   źródło: BattleKeywords-walpu6.json :: dataList[id=HelplessTear].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Gain 3 Offense Levels\n- Lose 6 Defense Levels\n- All Skills gain +1 Atk Weight\n- All Skills become Unbreakable Coins\n- Inflict +1 more Sinking Potency and Count
   PL: - Maks. wartość: 1\n- Wzrost Poziomu Ataku 3\n- Spadek Poziomu Obrony 6\n- Waga ataku wszystkich umiejętności rośnie o 1\n- Monety wszystkich umiejętności stają się Niezniszczalnymi Monetami\n- Nakładana moc i licznik Zatonięcia +1
127. [Słowo kluczowe [WornOutKnight] — nazwa] 닳디 닳은 기사
   źródło: BattleKeywords-walpu6.json :: dataList[id=WornOutKnight].name
   kontekst: identyfikator tagu w tekstach: `[WornOutKnight]`
   limit: do 40 znaków
   EN: Weathered Knight
   PL: Wysłużony Rycerz
128. [Słowo kluczowe [WornOutKnight] — opis] 이번 턴 동안 받는 피해량 +100%
   źródło: BattleKeywords-walpu6.json :: dataList[id=WornOutKnight].desc
   limit: do 120 znaków
   EN: Take +100% damage this turn
   PL: W tej turze otrzymywane obrażenia +100%
129. [Słowo kluczowe [WornOutKnight] — tekst klimatyczny] <color=#2e72b9>다른 이를 구함으로써 스스로를 구하고 싶었던 기사는, 이제 절망의 기사라는 불명예로 불리운 채, 다른 이들과 마찬가지로 사람들의 기억 속에서 사라져갔다.</color>
   źródło: BattleKeywords-walpu6.json :: dataList[id=WornOutKnight].flavor
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: <color=#2e72b9>, </color>
   EN: <color=#2e72b9>The knight who wanted to redeem herself by saving others was now dishonorably called the Knight of Despair; forgotten from the people's memory, just like the others.</color>
   PL: <color=#2e72b9>Rycerka, która pragnęła ocalić siebie, ocalając innych, nosi dziś niesławne miano Rycerza Rozpaczy i jak wszyscy przed nią zaciera się w ludzkiej pamięci.</color>
130. [Słowo kluczowe [SignOfDespair] — nazwa] 절망의 가호
   źródło: BattleKeywords-walpu6.json :: dataList[id=SignOfDespair].name
   kontekst: identyfikator tagu w tekstach: `[SignOfDespair]`
   limit: do 40 znaków
   EN: Blessing of Despair
   PL: Błogosławieństwo Rozpaczy
131. [Słowo kluczowe [SignOfDespair] — opis] 공격 종료 시 차갑고 검은 눈물이 없는 대상이 있을 경우, 다음 턴에 해제됨\n\n합 위력 증가 1, 피해량 증가 1 얻음\n차갑고 검은 눈물 부여량 1 증가
   źródło: BattleKeywords-walpu6.json :: dataList[id=SignOfDespair].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Attack End: If there are targets without Cold, Black Tears, removes this effect next turn\n\nGain 1 Clash Power Up and 1 Damage Up\nInflict +1 more Cold, Black Tears
   PL: Jeśli po ataku jest cel bez efektu ‘Zimne, Czarne Łzy’, znika w następnej turze\n\nZyskuje Wzrost Siły Starcia 1 i Wzrost Obrażeń 1\nNakładana wartość Zimnych, Czarnych Łez +1
132. [Słowo kluczowe [CollapsedPride] — nazwa] 무너져 내린 긍지
   źródło: BattleKeywords-walpu6.json :: dataList[id=CollapsedPride].name
   kontekst: identyfikator tagu w tekstach: `[CollapsedPride]`
   limit: do 40 znaków
   EN: Crumbled Pride
   PL: Zdruzgotana Duma
133. [Słowo kluczowe [CollapsedPride] — opis] 닳디 닳은 기사 패시브에서 사용됨
   źródło: BattleKeywords-walpu6.json :: dataList[id=CollapsedPride].desc
   limit: do 120 znaków
   EN: Used for "Weathered Knight" Passive
   PL: Używane w pasywce ‘Wysłużony Rycerz’
134. [Słowo kluczowe [CollapsedPride] — tekst klimatyczny] <color=#2e72b9>남은 건 닳디 닳은 기사라는 볼품없는 긍지 하나뿐이다.</color>
   źródło: BattleKeywords-walpu6.json :: dataList[id=CollapsedPride].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#2e72b9>, </color>
   EN: <color=#2e72b9>All that remains is the hollow pride of a weathered knight.</color>
   PL: <color=#2e72b9>Pozostała tylko jedna, żałosna duma: bycie wysłużonym rycerzem.</color>
135. [Słowo kluczowe [FailedToAssistQueen] — nazwa] 내가… 무슨 쓸모…야?
   źródło: BattleKeywords-walpu6.json :: dataList[id=FailedToAssistQueen].name
   kontekst: identyfikator tagu w tekstach: `[FailedToAssistQueen]`
   limit: do 40 znaków
   EN: What use... am I...?
   PL: Po co… ja komu… jestem?
136. [Słowo kluczowe [FailedToAssistQueen] — opis] - 최댓값: 1\n- 공격 레벨 감소 3\n- 방어 레벨 감소 3
   źródło: BattleKeywords-walpu6.json :: dataList[id=FailedToAssistQueen].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Lose 3 Offense Levels\n- Lose 3 Defense Levels
   PL: - Maks. wartość: 1\n- Spadek Poziomu Ataku 3\n- Spadek Poziomu Obrony 3
137. [Słowo kluczowe [UsedTooMuchPower] — nazwa] 힘을 너무 많이 썼나봐
   źródło: BattleKeywords-walpu6.json :: dataList[id=UsedTooMuchPower].name
   kontekst: identyfikator tagu w tekstach: `[UsedTooMuchPower]`
   limit: do 40 znaków
   EN: I used too much power
   PL: Chyba Zużyłam za Dużo Mocy
138. [Słowo kluczowe [UsedTooMuchPower] — opis] - 최댓값: 1\n- 턴 종료 시 전투에서 이탈함
   źródło: BattleKeywords-walpu6.json :: dataList[id=UsedTooMuchPower].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\n- Turn End: escapes from the Encounter
   PL: - Maks. wartość: 1\n- Na koniec tury opuszcza walkę
139. [Słowo kluczowe [UsedTooMuchPower] — tekst klimatyczny] <color=#ff3d8f>힘이 다해 움직일 수 없다</color>
   źródło: BattleKeywords-walpu6.json :: dataList[id=UsedTooMuchPower].flavor
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: <color=#ff3d8f>, </color>
   EN: <color=#ff3d8f>Exhausted and unable to move.</color>
   PL: <color=#ff3d8f>Siły się wyczerpały, nie da się ruszyć</color>
140. [Słowo kluczowe [ChasingArcana] — nazwa] 영창 - 아르카나 슬레이브
   źródło: BattleKeywords-walpu6.json :: dataList[id=ChasingArcana].name
   kontekst: identyfikator tagu w tekstach: `[ChasingArcana]`
   limit: do 40 znaków
   EN: Chanting - Arcana Slave
   PL: Inkantacja - Arcana Slave
141. [Słowo kluczowe [ChasingArcana] — opis] - 최댓값: 3\n- 턴 시작 시 1 증가\n- 스택이 3이 되면, 다음 턴에 속도 20을 얻고 아르카나 슬레이브를 사용함
   źródło: BattleKeywords-walpu6.json :: dataList[id=ChasingArcana].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Gain 1 at Turn Start\n- At 3 Stack, gains 20 Speed and uses ARCANA SLAVE next turn
   PL: - Maks. wartość: 3\n- Na początku tury rośnie o 1\n- Gdy osiągnie 3, w następnej turze zyskuje 20 szybkości i używa Arcana Slave
142. [Słowo kluczowe [PowerOfLoveAndJustice] — nazwa] 사랑/정의
   źródło: BattleKeywords-walpu6.json :: dataList[id=PowerOfLoveAndJustice].name
   kontekst: identyfikator tagu w tekstach: `[PowerOfLoveAndJustice]`
   limit: do 40 znaków
   EN: Love/Justice
   PL: Miłość/Sprawiedliwość
143. [Słowo kluczowe [PowerOfLoveAndJustice] — opis] - 위력 당 파열 위력 부여량 1 증가
   źródło: BattleKeywords-walpu6.json :: dataList[id=PowerOfLoveAndJustice].desc
   limit: do 120 znaków
   EN: - For every Stack, inflict +1 more Rupture Potency
   PL: - Za każdy punkt mocy nakładana moc Rozerwania +1
144. [Słowo kluczowe [CentralCommandTeamCaptain] — nazwa] 중앙본부팀 팀장
   źródło: BattleKeywords-walpu6.json :: dataList[id=CentralCommandTeamCaptain].name
   kontekst: identyfikator tagu w tekstach: `[CentralCommandTeamCaptain]`
   limit: do 40 znaków
   EN: Central Command Team Captain
   PL: Szef Zespołu Centrali
145. [Słowo kluczowe [CentralCommandTeamCaptain] — opis] - 해당 캐릭터의 슬롯 +1, 1스킬 수량 -1, 3스킬 수량 +1\n- 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동 위력을 부여할 때, 부여값 +1 (특수 상태이상 포함)\n- 자신이 스킬로 호흡 위력, 충전 횟수(특수 충전 포함)를 얻을 때, 획득값 +1\n- 패닉 및 침식 상태를 무시하고, 다음 턴에 정신력 0이 됨 (전투 당 1회)\n- 공격 가중치가 2 이상인 기본 스킬의 피해량 +30%\n- 적 처치시 적을 처치한 속성의 EGO 자원 +2, 모든 속성의 EGO 자원 +1
   źródło: BattleKeywords-walpu6.json :: dataList[id=CentralCommandTeamCaptain].desc
   limit: do 770 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Modify Skill pool: Gain 1 use of Skill 3, but lose 1 use of Skill 1\n- Increase the amount of Burn, Bleed, Rupture, Sinking, or Tremor Potency inflicted with Skills by +1 (including 'Unique Status Effects')\n- Increase the amount of Poise Potency or Charge Count(including 'Unique Charge') gained from Skills by +1\n- Instead of Panicking or Corroding, reset SP to 0 next turn (once per Encounter)\n- Base Attack Skills with 2+ Atk Weight deal +30% damage\n- On Kill, Gain +2 E.G.O resource to the Affinity of the Skill that defeated the enemy; gain +1 E.G.O resource to rest of the Affinities
   PL: - Sloty tej postaci +1, Umiejętność 1: -1 szt., Umiejętność 3: +1 szt.\n- Gdy nakłada umiejętnością moc Oparzenia, Krwawienia, Rozerwania, Zatonięcia lub Drżenia, nakładana wartość +1 (w tym specjalne statusy)\n- Gdy zyskuje umiejętnością moc Oddechu lub licznik Ładunku (w tym specjalnego), zyskiwana wartość +1\n- Ignoruje stan paniki i korozji, a w następnej turze Poczytalność wynosi 0 (1 raz na walkę)\n- Obrażenia umiejętności bazowych z wagą ataku co najmniej 2 +30%\n- Po zabiciu wroga zyskuje 2 zasoby E.G.O typu, którym zginął, i po 1 zasobie E.G.O każdego typu
146. [Słowo kluczowe [BestWelfareTeamMember] — nazwa] 복지팀 우수 직원
   źródło: BattleKeywords-walpu6.json :: dataList[id=BestWelfareTeamMember].name
   kontekst: identyfikator tagu w tekstach: `[BestWelfareTeamMember]`
   limit: do 40 znaków
   EN: Welfare Team Model Employee
   PL: Wzorowy Agent Zespołu Socjalnego
147. [Słowo kluczowe [BestWelfareTeamMember] — opis] - 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동 위력을 부여할 때, 부여값 +1 (특수 상태이상 포함)\n- 패닉 및 침식 상태를 무시하고, 다음 턴에 정신력 0이 됨 (전투 당 1회)\n- 이 효과를 받는 게 로보토미 E.G.O::눈물로 벼려낸 검 로쟈라면, 매 턴 시작시 관통 피해량 증가 1 얻음
   źródło: BattleKeywords-walpu6.json :: dataList[id=BestWelfareTeamMember].desc
   limit: do 480 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When inflicting Burn, Bleed, Rupture, Sinking, and Tremor Potency with this unit's Skills, inflict +1 more of each (including 'Unique Status Effects')\n- Instead of Panicking or Corroding, reset this unit's SP to 0 next turn (once per Encounter)\n- If this effect is applied to Lobotomy E.G.O::The Sword Sharpened with Tears Rodion, gain 1 Pierce DMG Up at every Turn Start
   PL: - Gdy nakłada umiejętnością moc Oparzenia, Krwawienia, Rozerwania, Zatonięcia lub Drżenia, nakładana wartość +1 (w tym specjalne statusy)\n- Ignoruje stan paniki i korozji, a w następnej turze Poczytalność wynosi 0 (1 raz na walkę)\n- Jeśli ten efekt ma Lobotomy E.G.O::Miecz Hartowany Łzami Rodion, na początku każdej tury zyskuje Wzrost Obrażeń od Przebicia 1
148. [Słowo kluczowe [ChasingArcanahard] — nazwa] 영창 - 아르카나 슬레이브
   źródło: BattleKeywords-walpu6.json :: dataList[id=ChasingArcanahard].name
   kontekst: identyfikator tagu w tekstach: `[ChasingArcanahard]`
   (powtórzenie elementu 140 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
149. [Słowo kluczowe [ChasingArcanahard] — opis] - 최댓값: 3\n- 턴 시작 시 1 증가\n- 스택이 3이 되면, 다음 턴에 속박을 20 얻고 아르카나 슬레이브를 사용함
   źródło: BattleKeywords-walpu6.json :: dataList[id=ChasingArcanahard].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Gain 1 at Turn Start\n- At 3 Stack: next turn, gain 20 Bind and use ARCANA SLAVE
   PL: - Maks. wartość: 3\n- Na początku tury rośnie o 1\n- Gdy osiągnie 3, w następnej turze zyskuje Spętanie 20 i używa Arcana Slave
150. [Słowo kluczowe [HystericGauge] — nazwa] 히스테리
   źródło: BattleKeywords-walpu6.json :: dataList[id=HystericGauge].name
   kontekst: identyfikator tagu w tekstach: `[HystericGauge]`
   limit: do 40 znaków
   EN: Hysteria
   PL: Histeria
151. [Słowo kluczowe [HystericGauge] — opis] - 기본값: 0\n- 최댓값: 3\n- 턴 종료 시\n· 정신력이 0 이상이면, 1 감소\n· 정신력이 0 미만이면, 1 증가
   źródło: BattleKeywords-walpu6.json :: dataList[id=HystericGauge].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Stack: 0\n- Max Stack: 3\n- At Turn End...\n· At 0 or higher SP, lose 1 Stack\n· At less than 0 SP, gain 1 Stack
   PL: - Wartość bazowa: 0\n- Maks. wartość: 3\n- Na koniec tury\n· Przy Poczytalności 0 lub wyższej maleje o 1\n· Przy Poczytalności poniżej 0 rośnie o 1
152. [Słowo kluczowe [MagicalGirlAppear] — nazwa] 마법소녀 등장!
   źródło: BattleKeywords-walpu6.json :: dataList[id=MagicalGirlAppear].name
   kontekst: identyfikator tagu w tekstach: `[MagicalGirlAppear]`
   limit: do 40 znaków
   EN: Here Comes Magical Girl!
   PL: Wkracza Magiczna Dziewczyna!
153. [Słowo kluczowe [MagicalGirlAppear] — opis] - 이번 턴에 사용하는 기본 공격 스킬이 더하기 코인 스킬로 변경됨\n\n- 자신의 사랑/증오당 기본 공격 스킬의 피해량 +3% (최대 15%)
   źródło: BattleKeywords-walpu6.json :: dataList[id=MagicalGirlAppear].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - For this turn, this unit uses Plus Coin Base Attack Skills\n\n- Base Attack Skills deal +3% damage for every Love/Hate on self (max 15%)
   PL: - Bazowe umiejętności ataku używane w tej turze zmieniają się w umiejętności z monetami dodatnimi\n\n- Obrażenia bazowych umiejętności ataku +3% za każdy punkt Miłości/Nienawiści na sobie (maks. 15%)
154. [Słowo kluczowe [NoVillain] — nazwa] 역변-리버스드
   źródło: BattleKeywords-walpu6.json :: dataList[id=NoVillain].name
   kontekst: identyfikator tagu w tekstach: `[NoVillain]`
   limit: do 50 znaków
   EN: Regressive Transformation - Reversed
   PL: Zwrot Wstecz - Reversed
155. [Słowo kluczowe [NoVillain] — opis] - 이번 턴에 사용하는 기본 공격 스킬이 빼기 코인 스킬로 변경됨
   źródło: BattleKeywords-walpu6.json :: dataList[id=NoVillain].desc
   limit: do 120 znaków
   EN: - For this turn, this unit uses Minus Coin Base Attack Skills
   PL: - Bazowe umiejętności ataku używane w tej turze zmieniają się w umiejętności z monetami ujemnymi
156. [Słowo kluczowe [VillainMark] — nazwa] 악당 표식
   źródło: BattleKeywords-walpu6.json :: dataList[id=VillainMark].name
   kontekst: identyfikator tagu w tekstach: `[VillainMark]`
   limit: do 40 znaków
   EN: Mark of Villainy
   PL: Znak Złoczyńcy
157. [Słowo kluczowe [VillainMark] — opis] - 돈키호테의 공격에 받는 피해량 +10%\n\n- 턴마다 가장 먼저 부여 받은 대상에게만 부여됨
   źródło: BattleKeywords-walpu6.json :: dataList[id=VillainMark].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Take +10% damage from Don Quixote\n\n- Applies only to the first target to receive the effect in each turn
   PL: - Obrażenia otrzymywane od ataków Don Quixote +10%\n\n- Nakładany tylko na cel, który w danej turze otrzymał go jako pierwszy
158. [Słowo kluczowe [ArcanaQueenOfHate] — nazwa] 매지컬 아르카나
   źródło: BattleKeywords-walpu6.json :: dataList[id=ArcanaQueenOfHate].name
   kontekst: identyfikator tagu w tekstach: `[ArcanaQueenOfHate]`
   limit: do 40 znaków
   EN: Magical Arcana
   PL: Magical Arcana
159. [Słowo kluczowe [ArcanaQueenOfHate] — opis] - 최댓값: 3\n- 자신의 기본 공격 스킬의  피해량 +(수치 X 5)%\n- 턴 종료 시 수치가 3이고 정신력이 -25이상이면, 정신력이 -25가 됨
   źródło: BattleKeywords-walpu6.json :: dataList[id=ArcanaQueenOfHate].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Base Attack Skills deal +(Stack x 5)% damage\n- Turn End: At 3 Stack and with -25 or higher SP, change SP to -25
   PL: - Maks. wartość: 3\n- Obrażenia własnych bazowych umiejętności ataku +(wartość x 5)%\n- Jeśli na koniec tury wartość wynosi 3, a Poczytalność -25 lub więcej, Poczytalność zmienia się na -25
160. [Słowo kluczowe [ThePowerOfLoveAndHate] — nazwa] 사랑/증오
   źródło: BattleKeywords-walpu6.json :: dataList[id=ThePowerOfLoveAndHate].name
   kontekst: identyfikator tagu w tekstach: `[ThePowerOfLoveAndHate]`
   limit: do 40 znaków
   EN: Love/Hate
   PL: Miłość/Nienawiść
161. [Słowo kluczowe [ThePowerOfLoveAndHate] — opis] - 횟수 최댓값: 20\n- 특수 충전\n- 소모 시 특정 스킬의 능력이 상승함. 횟수를 최대 20까지 얻을 수 있음. 턴 종료 시 횟수 1 감소\n(충전 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords-walpu6.json :: dataList[id=ThePowerOfLoveAndHate].desc
   limit: do 330 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Count: 20\n- Unique Charge\n- Resource used by certain skills for additional effects. Its Count can go up to 20. Count lowers by 1 at the end of each turn.\n(Interacts the same way as normal Charge does to effects that raise or reduce Charge Potency/Count)
   PL: - Maks. licznik: 20\n- Specjalny Ładunek\n- Po zużyciu wzmacnia działanie określonych umiejętności. Licznik można zwiększać maks. do 20. Na koniec tury licznik -1\n(efekty zwiększające i zmniejszające moc i licznik Ładunku działają tak samo)
162. [Słowo kluczowe [MagicalGirlResponse] — nazwa] 마법소녀의 영창
   źródło: BattleKeywords-walpu6.json :: dataList[id=MagicalGirlResponse].name
   kontekst: identyfikator tagu w tekstach: `[MagicalGirlResponse]`
   limit: do 40 znaków
   EN: Magical Girl's Chant
   PL: Inkantacja Magicznej Dziewczyny
163. [Słowo kluczowe [MagicalGirlResponse] — opis] - 최댓값: 2\n- 이 효과를 얻으면, 공격 위력 증가 1, 피해량 증가 1 얻음\n- 자신의 충전 횟수를 증가하거나 충전 횟수를 소모하는 공격 스킬의 최종 위력 +1, 피해량 +10%\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-walpu6.json :: dataList[id=MagicalGirlResponse].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- When gaining this effect, gain 1 Attack Power Up and 1 Damage Up\n- This unit's Attack Skills that gain or consume Charge Count gain Final Power +1 and deal +10% damage\n- Reduced by 1 at Turn End
   PL: - Maks. wartość: 2\n- Po zyskaniu tego efektu zyskuje Wzrost Mocy Ataku 1 i Wzrost Obrażeń 1\n- Umiejętności ataku, które zwiększają lub zużywają licznik Ładunku na sobie: moc końcowa +1, obrażenia +10%\n- Na koniec tury maleje o 1
164. [Słowo kluczowe [BlessingAlly] — nazwa] 가호
   źródło: BattleKeywords-walpu6.json :: dataList[id=BlessingAlly].name
   kontekst: identyfikator tagu w tekstach: `[BlessingAlly]`
   limit: do 40 znaków
   EN: Blessing
   PL: Błogosławieństwo
165. [Słowo kluczowe [BlessingAlly] — opis] - 턴 시작 시 정신력 8당, 지키는 검 1 얻음 (최대 5)\n- 합 종료 시, 대상에게 침잠 2 부여 (턴당 1회)\n- 피격 시, 공격한 대상에게 침잠 2 부여 (턴당 1회)\n- 정신력 20당, 이 버프 효과로 부여하는 침잠 위력 부여값 +1 (최대 2)\n- 사용하는 기본 스킬이 더하기 코인 스킬로 변경됨
   źródło: BattleKeywords-walpu6.json :: dataList[id=BlessingAlly].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Protecting Sword for every 8 SP (max 5)\n- When Clash ends, inflict 2 Sinking (once per turn)\n- When hit, inflict 2 Sinking on the attacker (once per turn)\n- For every 20 SP, inflict +1 more Sinking Potency with above effects (max 2)\n- Replace this unit's Base Skills with Plus Coin Skills
   PL: - Na początku tury za każde 8 pkt Poczytalności zyskuje Strzegący Miecz 1 (maks. 5)\n- Po zakończeniu starcia nakłada na cel Zatonięcie 2 (1 raz na turę)\n- Po przyjęciu ciosu nakłada na atakującego Zatonięcie 2 (1 raz na turę)\n- Za każde 20 pkt Poczytalności moc Zatonięcia nakładana przez ten efekt +1 (maks. 2)\n- Używane umiejętności bazowe zmieniają się w umiejętności z monetami dodatnimi
166. [Słowo kluczowe [ProtectiveSword] — nazwa] 지키는 검
   źródło: BattleKeywords-walpu6.json :: dataList[id=ProtectiveSword].name
   kontekst: identyfikator tagu w tekstach: `[ProtectiveSword]`
   limit: do 40 znaków
   EN: Protecting Sword
   PL: Strzegący Miecz
167. [Słowo kluczowe [ProtectiveSword] — opis] - 턴 시작 시, 수치 1당 방어 레벨 증가 1 얻음 (최대 5)\n- 턴 시작 시, 조작 패널에서 가장 왼쪽의 스킬 슬롯 도발치가 (수치 x 3)만큼 증가 (최대 15)\n- 최댓값 : 5\n- 턴 종료 시, 사라짐
   źródło: BattleKeywords-walpu6.json :: dataList[id=ProtectiveSword].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Defense Level Up for every Stack (max 5)\n- Turn Start: +(Stack x 3) Aggro to the leftmost Skill Slot on the Dashboard (max 15)\n- Max Stack: 5\n- Expires at Turn End
   PL: - Na początku tury za każdy punkt wartości zyskuje Wzrost Poziomu Obrony 1 (maks. 5)\n- Na początku tury Prowokacja pierwszego slotu od lewej na panelu sterowania rośnie o (wartość x 3) (maks. 15)\n- Maks. wartość: 5\n- Znika na koniec tury
168. [Słowo kluczowe [DespairAlly] — nazwa] 절망
   źródło: BattleKeywords-walpu6.json :: dataList[id=DespairAlly].name
   kontekst: identyfikator tagu w tekstach: `[DespairAlly]`
   limit: do 40 znaków
   EN: Despair
   PL: Rozpacz
169. [Słowo kluczowe [DespairAlly] — opis] - 턴 시작 시, 정신력 -8당 꿰뚫는 검 1 얻음 (최대 5)\n- 합 종료 시, 대상의 침잠 횟수 1 증가 (턴당 1회)\n- 기본 공격 스킬의 첫 번째 코인 적중 시, 대상의 침잠 횟수 1 증가 (턴당 1회)\n- 정신력 -20당, 이 버프 효과로 부여하는 침잠 횟수의 부여값 +1 (최대 2)\n- 사용하는 기본 스킬이 빼기 코인 스킬로 변경됨
   źródło: BattleKeywords-walpu6.json :: dataList[id=DespairAlly].desc
   limit: do 440 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Piercing Sword for every -8 SP (max 5)\n- When Clash ends, inflict +1 Sinking Count (once per turn)\n- On Hit with the first Coin of a Base Attack Skill, inflict +1 Sinking Count (once per turn)\n- For every -20 SP, inflict +1 more Sinking Count with above effects (max 2)\n- Replace this unit's Base Skills with Minus Coin Skills
   PL: - Na początku tury za każde -8 pkt Poczytalności zyskuje Przeszywający Miecz 1 (maks. 5)\n- Po zakończeniu starcia licznik Zatonięcia celu rośnie o 1 (1 raz na turę)\n- Po trafieniu pierwszą monetą bazowej umiejętności ataku licznik Zatonięcia celu rośnie o 1 (1 raz na turę)\n- Za każde -20 pkt Poczytalności licznik Zatonięcia nakładany przez ten efekt +1 (maks. 2)\n- Używane umiejętności bazowe zmieniają się w umiejętności z monetami ujemnymi
170. [Słowo kluczowe [PenetratingSword] — nazwa] 꿰뚫는 검
   źródło: BattleKeywords-walpu6.json :: dataList[id=PenetratingSword].name
   kontekst: identyfikator tagu w tekstach: `[PenetratingSword]`
   limit: do 40 znaków
   EN: Piercing Sword
   PL: Przeszywający Miecz
171. [Słowo kluczowe [PenetratingSword] — opis] - 턴 시작 시, 수치 1당 공격 레벨 증가 1 얻음 (최대 5)\n- 턴 시작 시, 모든 스킬 슬롯의 도발치가 (수치 x 0.15)만큼 감소 (최대 0.75)\n- 최댓값 : 5\n- 턴 종료 시, 사라짐
   źródło: BattleKeywords-walpu6.json :: dataList[id=PenetratingSword].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 1 Offense Level Up for every Stack (max 5)\n- Turn Start: -(Stack x 0.15) Aggro to all Skill Slots on the Dashboard (max 0.75)\n- Max Stack: 5\n- Expires at Turn End
   PL: - Na początku tury za każdy punkt wartości zyskuje Wzrost Poziomu Ataku 1 (maks. 5)\n- Na początku tury Prowokacja wszystkich slotów umiejętności maleje o (wartość x 0,15) (maks. 0,75)\n- Maks. wartość: 5\n- Znika na koniec tury
172. [Słowo kluczowe [SwordCutwithTear] — nazwa] 눈물 벼리기
   źródło: BattleKeywords-walpu6.json :: dataList[id=SwordCutwithTear].name
   kontekst: identyfikator tagu w tekstach: `[SwordCutwithTear]`
   limit: do 40 znaków
   EN: Tear-sharpened
   PL: Hartowanie Łzami
173. [Słowo kluczowe [SwordCutwithTear] — opis] - 턴 시작 시, 깊은 눈물 5 얻음\n· 수치가 3이면, 깊은 눈물 5 추가로 얻음\n- 턴 종료 시, (수치 x 15)만큼 정신력 감소\n- 기본 공격 스킬의 피해량이 (수치 x 10)%만큼 증가 (최대 30%)\n- 가호 상태면, 턴 시작 시 수치만큼 합 위력 증가 얻음\n- 절망 상태면, 턴 시작 시 수치만큼 관통 위력 증가 얻음\n- 최댓값 : 3
   źródło: BattleKeywords-walpu6.json :: dataList[id=SwordCutwithTear].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 5 Deep Tears\n· At 3 Stack, gain additional 5 Deep Tears\n- Turn End: lose (Stack x 15) SP\n- Base Attack Skills deal +(Stack x 10)% damage (max 30%)\n- If this unit has Blessing, gain Clash Power Up by the effect's Stack at Turn Start\n- If this unit has Despair, gain Pierce Power Up by the effect's Stack at Turn Start\n- Max Stack: 3
   PL: - Na początku tury zyskuje Głębokie Łzy 5\n· Przy wartości 3 zyskuje dodatkowo Głębokie Łzy 5\n- Na koniec tury Poczytalność maleje o (wartość x 15)\n- Obrażenia bazowych umiejętności ataku +(wartość x 10)% (maks. 30%)\n- Przy efekcie Błogosławieństwo na początku tury zyskuje Wzrost Siły Starcia równy wartości\n- Przy efekcie Rozpacz na początku tury zyskuje Wzrost Mocy Przebicia równy wartości\n- Maks. wartość: 3
174. [Słowo kluczowe [BlackTearsAlly] — nazwa] 깊은 눈물
   źródło: BattleKeywords-walpu6.json :: dataList[id=BlackTearsAlly].name
   kontekst: identyfikator tagu w tekstach: `[BlackTearsAlly]`
   limit: do 40 znaków
   EN: Deep Tears
   PL: Głębokie Łzy
175. [Słowo kluczowe [BlackTearsAlly] — opis] - 특수 충전 (위력 고정)\n- 소모 시, 특정 스킬의 능력이 상승함\n- 최댓값 : 20
   źródło: BattleKeywords-walpu6.json :: dataList[id=BlackTearsAlly].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Charge (fixed Potency)\n- Resource used by certain skills for additional effects\n- Max Stack: 20
   PL: - Specjalny Ładunek (stała moc)\n- Po zużyciu wzmacnia działanie określonych umiejętności\n- Maks. wartość: 20
176. [Słowo kluczowe [KnightBless] — nazwa] 가호
   źródło: BattleKeywords-walpu6.json :: dataList[id=KnightBless].name
   kontekst: identyfikator tagu w tekstach: `[KnightBless]`
   (powtórzenie elementu 164 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
177. [Słowo kluczowe [KnightBless] — opis] - 턴 시작 시 보호 2 얻음\n- 1을 초과하는 물리 내성이 1로 조정됨 (흐트러짐 상태 제외)
   źródło: BattleKeywords-walpu6.json :: dataList[id=KnightBless].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn Start: gain 2 Protection\n- Adjust any Attack Type Resistances exceeding 1 to 1 (unless Staggered)
   PL: - Na początku tury zyskuje Ochronę 2\n- Odporności fizyczne przekraczające 1 zostają zmienione na 1 (poza stanem przełamania)
178. [Słowo kluczowe [TraumaShield] — nazwa] 트라우마 방지장
   źródło: BattleKeywords-walpu6.json :: dataList[id=TraumaShield].name
   kontekst: identyfikator tagu w tekstach: `[TraumaShield]`
   limit: do 40 znaków
   EN: Trauma Shield
   PL: Bariera Przeciwtraumatyczna
179. [Słowo kluczowe [TraumaShield] — opis] - 적에게 받는 정신력 피해 80% 감소\n- 침잠 피해 80% 감소\n- 턴 종료시 수치 1 감소
   źródło: BattleKeywords-walpu6.json :: dataList[id=TraumaShield].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Reduce SP damage from enemies by 80%\n- Reduce Sinking damage taken by 80%\n- Reduced by 1 at Turn End
   PL: - Obrażenia Poczytalności otrzymywane od wrogów -80%\n- Obrażenia od Zatonięcia -80%\n- Na koniec tury maleje o 1

## Słowa kluczowe bitwy — BattleKeywords-walpu8
- plik gry: `BattleKeywords-walpu8.json` (opisy wyświetlane w dymkach pomocy podczas walki)

180. [Słowo kluczowe [DesperadoBuff] — nazwa] 데스페라도
   źródło: BattleKeywords-walpu8.json :: dataList[id=DesperadoBuff].name
   kontekst: identyfikator tagu w tekstach: `[DesperadoBuff]`
   limit: do 40 znaków
   EN: Desperado
   PL: Desperado
181. [Słowo kluczowe [DesperadoBuff] — opis] - 최댓값: 2\n- 수치 1당, 기본 공격 스킬의 합 위력 +1, 기본 위력 +1\n- 수치가 2면, 기본 공격 스킬의 더하기 코인 위력 +1, 빼기 코인 위력 -1\n- 턴 종료 시 효과 소멸
   źródło: BattleKeywords-walpu8.json :: dataList[id=DesperadoBuff].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 2\n- For every Stack, Base Attack Skill Clash Power +1, Base Power +1\n- At 2 Stack, Base Attack Skill Plus Coin Power +1, Minus Coin Power -1\n- Expires at Turn End
   PL: - Maks. wartość: 2\n- Za każdy punkt wartości bazowe umiejętności ataku: siła starcia +1, moc bazowa +1\n- Przy wartości 2 bazowe umiejętności ataku: moc monet dodatnich +1, moc monet ujemnych -1\n- Efekt znika na koniec tury
182. [Słowo kluczowe [TensionUp] — nazwa] 텐션 업
   źródło: BattleKeywords-walpu8.json :: dataList[id=TensionUp].name
   kontekst: identyfikator tagu w tekstach: `[TensionUp]`
   limit: do 40 znaków
   EN: Hyped-up
   PL: Tension Up
183. [Słowo kluczowe [TensionUp] — opis] - 최댓값: 3\n- 수치 1당, 분노, 색욕 속성 스킬로 가하는 피해량 +5%\n- 피격 시 (5 x 수치)만큼 흐트러짐 피해 입음\n- 턴 종료 시 효과 소멸
   źródło: BattleKeywords-walpu8.json :: dataList[id=TensionUp].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- For every Stack, deal +5% damage with Wrath and Lust Skills\n- When hit, raise this unit's Stagger Threshold by (5 x Stack)\n- Expires at Turn End
   PL: - Maks. wartość: 3\n- Za każdy punkt wartości obrażenia zadawane umiejętnościami typu Gniew i Żądza +5%\n- Po przyjęciu ciosu otrzymuje (5 x wartość) obrażeń przełamania\n- Efekt znika na koniec tury
184. [Słowo kluczowe [PinkPetals] — nazwa] 분홍 꽃잎
   źródło: BattleKeywords-walpu8.json :: dataList[id=PinkPetals].name
   kontekst: identyfikator tagu w tekstach: `[PinkPetals]`
   limit: do 40 znaków
   EN: Pink Petals
   PL: Różowe Płatki
185. [Słowo kluczowe [PinkPetals] — opis] - 최댓값: 30\n- 수치 1당, 우울 속성 스킬로 피격 시 받는 피해량 +1% (최대 15%)\n- 수치 10당, 피격 시 침잠 횟수 1 증가 (턴당 2회)\n- 진동 폭발 시 (침잠 위력과 분홍 꽃잎 수치의 합/5)만큼 우울 피해\n- 턴 종료 시 1 감소
   źródło: BattleKeywords-walpu8.json :: dataList[id=PinkPetals].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- For every Stack, take +1% damage when hit by Gloom Skills (max 15%)\n- For every 10 Stack, gain +1 Sinking Count when hit (2 times per turn)\n- When Tremor Burst is triggered on this unit, take ((Sinking Potency + Pink Petals) / 5) Gloom damage\n- Turn End: Lose 1 Stack
   PL: - Maks. wartość: 30\n- Za każdy punkt wartości obrażenia otrzymywane od umiejętności typu Przygnębienie +1% (maks. 15%)\n- Za każde 10 punktów wartości po przyjęciu ciosu licznik Zatonięcia rośnie o 1 (2 razy na turę)\n- Przy Wybuchu Drżenia otrzymuje (suma mocy Zatonięcia i wartości Różowych Płatków/5) obrażeń od Przygnębienia\n- Na koniec tury maleje o 1
186. [Słowo kluczowe [QueenBeepheromone] — nazwa] 페로몬
   źródło: BattleKeywords-walpu8.json :: dataList[id=QueenBeepheromone].name
   kontekst: identyfikator tagu w tekstach: `[QueenBeepheromone]`
   limit: do 40 znaków
   EN: Pheromone
   PL: Feromon
187. [Słowo kluczowe [QueenBeepheromone] — opis] - 도발치 10 증가\n- 피격 시 대상에게 화상 3 부여
   źródło: BattleKeywords-walpu8.json :: dataList[id=QueenBeepheromone].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain +10 Aggro\n- When hit, inflict 3 Burn on target
   PL: - Prowokacja +10\n- Po przyjęciu ciosu nakłada na cel Oparzenie 3
188. [Słowo kluczowe [QueenBeeMark] — nazwa] 페로몬 표식
   źródło: BattleKeywords-walpu8.json :: dataList[id=QueenBeeMark].name
   kontekst: identyfikator tagu w tekstach: `[QueenBeeMark]`
   limit: do 40 znaków
   EN: Pheromone Mark
   PL: Znak Feromonu
189. [Słowo kluczowe [QueenBeeMark] — opis] - 자신의 화상 수치 3당, 피격시 받는 피해량 +1% (최대 20%)\n- 턴 종료 시 효과 소멸
   źródło: BattleKeywords-walpu8.json :: dataList[id=QueenBeeMark].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - For every 3 Burn on self, take +1% damage when hit (max 20%)\n- Expires at Turn End
   PL: - Za każde 3 punkty Oparzenia na sobie obrażenia otrzymywane po przyjęciu ciosu +1% (maks. 20%)\n- Efekt znika na koniec tury
190. [Słowo kluczowe [RunHallway] — nazwa] 무리 이동 준비
   źródło: BattleKeywords-walpu8.json :: dataList[id=RunHallway].name
   kontekst: identyfikator tagu w tekstach: `[RunHallway]`
   limit: do 40 znaków
   EN: Preparing Herd Migration
   PL: Przygotowanie do Wędrówki Stada
191. [Słowo kluczowe [RunHallway] — opis] - 최댓값: 3\n- 전투 시작 시 1 감소\n- 0이 되면, 턴 시작 시 '무리 이동' 스킬 사용
   źródło: BattleKeywords-walpu8.json :: dataList[id=RunHallway].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 3\n- Combat Start: Lose 1 Stack\n- At 0 Stack, use 'Herd Migration' at Turn Start
   PL: - Maks. wartość: 3\n- Na początku walki maleje o 1\n- Gdy spadnie do 0, na początku tury używa umiejętności ‘Wędrówka Stada’
192. [Słowo kluczowe [NextHallway] — nazwa] 무리 이주
   źródło: BattleKeywords-walpu8.json :: dataList[id=NextHallway].name
   kontekst: identyfikator tagu w tekstach: `[NextHallway]`
   limit: do 40 znaków
   EN: Herd Relocation
   PL: Przesiedlenie Stada
193. [Słowo kluczowe [NextHallway] — opis] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함\n(강제 흐트러짐 제외, 사망으로 처리되지 않음)\n- 연속 전투 인 경우, 퇴각 시 대기 인원에게 자신의 슬롯 수를 이전한 뒤 교체되고, 대기 인원 목록의 마지막 순서로 이동
   źródło: BattleKeywords-walpu8.json :: dataList[id=NextHallway].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Recover from Stagger and escape from the Encounter\n(excluding forced Stagger; does not count as death)\n- In Chain Battles, give this unit's Slots to a Substituted unit and move to the rearmost place in the Backup units' Deployment order
   PL: - Na koniec tury wychodzi z przełamania i opuszcza walkę\n(z wyjątkiem wymuszonego przełamania; nie liczy się jako śmierć)\n- W walkach łańcuchowych przy odwrocie przekazuje swoją liczbę slotów oczekującej jednostce, zostaje zastąpiona i przechodzi na koniec listy oczekujących
194. [Słowo kluczowe [PumpkinJelly] — nazwa] 오렌지맛 뀽뀽이
   źródło: BattleKeywords-walpu8.json :: dataList[id=PumpkinJelly].name
   kontekst: identyfikator tagu w tekstach: `[PumpkinJelly]`
   limit: do 40 znaków
   EN: BongBong Orange
   PL: BongBong Pomarańczowy
195. [Słowo kluczowe [PumpkinJelly] — opis] - 최댓값: 1\n턴 시작 시 현재 체력이 최대 체력의 60% 미만이면, 최대 체력의 30% 만큼 체력 회복하고 버프 소멸
   źródło: BattleKeywords-walpu8.json :: dataList[id=PumpkinJelly].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 1\nTurn Start: At less than 60% HP, heal 30% HP and lose this effect
   PL: - Maks. wartość: 1\nJeśli na początku tury obecne HP jest poniżej 60% maks. HP, odzyskuje 30% maks. HP, a efekt znika
196. [Słowo kluczowe [BestWelfareTeamCaptain] — nazwa] 복지팀 팀장
   źródło: BattleKeywords-walpu8.json :: dataList[id=BestWelfareTeamCaptain].name
   kontekst: identyfikator tagu w tekstach: `[BestWelfareTeamCaptain]`
   limit: do 40 znaków
   EN: Welfare Team Captain
   PL: Szef Zespołu Socjalnego
197. [Słowo kluczowe [BestWelfareTeamCaptain] — opis] - 해당 캐릭터의 슬롯 +1, 1스킬 수량 -1, 3스킬 수량 +1\n- 자신이 스킬로 화상, 출혈, 파열, 침잠, 진동 위력을 부여할 때, 부여값 +2  (특수 상태이상 포함)\n- 탄환을 얻음 또는 소모하는 기본 스킬의 피해량 + 30%\n- 탄환을 얻음 또는 소모하는 기본 스킬 사용 시 자신을 포함하여, 정신력이 가장 낮은 아군 1명 정신력 10 회복\n- 적 처치시 다음 효과 발동\n· 적을 처치한 속성의 EGO 자원 +2, 모든 속성의 EGO 자원 +1\n· 다음 턴에 해당 적이 보유했던 화상, 출혈, 파열, 침잠, 진동의 위력과 횟수를 각각 모든 적에게 무작위로 부여. (최소 1)
   źródło: BattleKeywords-walpu8.json :: dataList[id=BestWelfareTeamCaptain].desc
   limit: do 850 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n  - Modify Skill pool: Gain 1 copy of Skill 3, but lose 1 copy of Skill 1\n- Increase the amount of Burn, Bleed, Rupture, Sinking, or Tremor Potency inflicted with Skills by +2 (including 'Unique Status Effects')\n- Base Skills that gain or spend Ammo deal +30% damage\n- On Use with Base Skills that gain or spend Ammo, heal 10 SP for 1 ally with the lowest SP (including this unit)\n- On Kill, activate the following:\n· E.G.O Resource +2 to the Affinity that killed the enemy; E.G.O Resource +1 to all Affinities\n· Next turn, inflict the remaining Burn, Bleed, Rupture, Sinking, and Tremor Potency and Count on the said enemy randomly between all enemies (min 1)
   PL: - Sloty tej postaci +1, Umiejętność 1: -1 szt., Umiejętność 3: +1 szt.\n- Gdy nakłada umiejętnością moc Oparzenia, Krwawienia, Rozerwania, Zatonięcia lub Drżenia, nakładana wartość +2 (w tym specjalne statusy)\n- Obrażenia umiejętności bazowych, które dają lub zużywają Amunicję, +30%\n- Przy użyciu umiejętności bazowej, która daje lub zużywa Amunicję, 1 sojusznik z najniższą Poczytalnością (wliczając tę jednostkę) odzyskuje 10 pkt Poczytalności\n- Po zabiciu wroga:\n· zyskuje 2 zasoby E.G.O typu, którym zginął, i po 1 zasobie E.G.O każdego typu\n· w następnej turze moc i licznik Oparzenia, Krwawienia, Rozerwania, Zatonięcia i Drżenia, które miał ten wróg, nakłada losowo na wszystkich wrogów. (min. 1)

## Słowa kluczowe bitwy — BattleKeywords-x1p1c1
- plik gry: `BattleKeywords-x1p1c1.json` (opisy wyświetlane w dymkach pomocy podczas walki)

198. [Słowo kluczowe [LeakedOutSauce] — nazwa] 새어나온 양념장
   źródło: BattleKeywords-x1p1c1.json :: dataList[id=LeakedOutSauce].name
   kontekst: identyfikator tagu w tekstach: `[LeakedOutSauce]`
   limit: do 40 znaków
   EN: Leaking Marinade
   PL: Wyciekająca Marynata
199. [Słowo kluczowe [LeakedOutSauce] — opis] - 턴 종료 시 수치 2당, 다음 턴에 신속 1 얻음 (최대 10)\n- 턴 종료 시 소멸
   źródło: BattleKeywords-x1p1c1.json :: dataList[id=LeakedOutSauce].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Gain 1 Haste next turn for every 2 Stack (max 10)\n- Expires at Turn End
   PL: - Na koniec tury za każde 2 punkty wartości zyskuje na następną turę Przyspieszenie 1 (maks. 10)\n- Znika na koniec tury
200. [Słowo kluczowe [DeliciousSauce] — nazwa] 황금 비법 소스
   źródło: BattleKeywords-x1p1c1.json :: dataList[id=DeliciousSauce].name
   kontekst: identyfikator tagu w tekstach: `[DeliciousSauce]`
   limit: do 40 znaków
   EN: Golden Recipe Sauce
   PL: Złoty Sos z Tajnej Receptury
201. [Słowo kluczowe [DeliciousSauce] — opis] - 합 위력 +2
   źródło: BattleKeywords-x1p1c1.json :: dataList[id=DeliciousSauce].desc
   limit: do 120 znaków
   EN: - Clash Power +2
   PL: - Siła starcia +2
202. [Słowo kluczowe [Yummy_Lowmorale] — nazwa] 맛있어짐
   źródło: BattleKeywords-x1p1c1.json :: dataList[id=Yummy_Lowmorale].name
   kontekst: identyfikator tagu w tekstach: `[Yummy_Lowmorale]`
   limit: do 40 znaków
   EN: Yummers
   PL: Mniam, Coraz Smaczniej
203. [Słowo kluczowe [Yummy_Lowmorale] — opis] - 사기 저하\n- 턴 시작시 취약 1 얻음
   źródło: BattleKeywords-x1p1c1.json :: dataList[id=Yummy_Lowmorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 1 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Podatność 1
204. [Słowo kluczowe [Yummy_Lowmorale] — podsumowanie] 취약 얻음
   źródło: BattleKeywords-x1p1c1.json :: dataList[id=Yummy_Lowmorale].summary
   limit: do 120 znaków
   EN: Gain Fragile
   PL: Zyskuje Podatność
205. [Słowo kluczowe [Yummy_Panic] — nazwa] 맛있어짐
   źródło: BattleKeywords-x1p1c1.json :: dataList[id=Yummy_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Yummy_Panic]`
   (powtórzenie elementu 202 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
206. [Słowo kluczowe [Yummy_Panic] — opis] - 패닉\n- 턴 시작시 취약 2 얻음
   źródło: BattleKeywords-x1p1c1.json :: dataList[id=Yummy_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Gain 2 Fragile
   PL: - Panika\n- Na początku tury zyskuje Podatność 2
207. [Słowo kluczowe [Yummy_Panic] — podsumowanie] 취약 얻음
   źródło: BattleKeywords-x1p1c1.json :: dataList[id=Yummy_Panic].summary
   (powtórzenie elementu 204 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Słowa kluczowe bitwy — BattleKeywords-ycgd
- plik gry: `BattleKeywords-ycgd.json` (opisy wyświetlane w dymkach pomocy podczas walki)

208. [Słowo kluczowe [Grudge] — nazwa] 맺혀가는 응어리
   źródło: BattleKeywords-ycgd.json :: dataList[id=Grudge].name
   kontekst: identyfikator tagu w tekstach: `[Grudge]`
   limit: do 40 znaków
   EN: Growing Resentment
   PL: Narastająca Uraza
209. [Słowo kluczowe [Grudge] — opis] 버프가 있을 때, 받은 피해량만큼 수치를 얻음. 턴 종료 시 소멸됨
   źródło: BattleKeywords-ycgd.json :: dataList[id=Grudge].desc
   limit: do 140 znaków
   EN: When this unit has a relevant buff: gain Growing Resentment equal to damage taken. Expires at Turn End
   PL: Gdy ma efekt, zyskuje wartość równą otrzymanym obrażeniom. Znika na koniec tury
210. [Słowo kluczowe [AaCePbBg] — nazwa] 원한
   źródło: BattleKeywords-ycgd.json :: dataList[id=AaCePbBg].name
   kontekst: identyfikator tagu w tekstach: `[AaCePbBg]`
   limit: do 40 znaków
   EN: Resentment
   PL: Uraza
211. [Słowo kluczowe [AaCePbBg] — opis] 턴 시작 시 피해량 증가 2, 방어 레벨 감소 3을 얻음
   źródło: BattleKeywords-ycgd.json :: dataList[id=AaCePbBg].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 2 Damage Up and 3 Defense Level Down
   PL: Na początku tury zyskuje Wzrost Obrażeń 2 i Spadek Poziomu Obrony 3
212. [Słowo kluczowe [AaCePbBh] — nazwa] 원한
   źródło: BattleKeywords-ycgd.json :: dataList[id=AaCePbBh].name
   kontekst: identyfikator tagu w tekstach: `[AaCePbBh]`
   (powtórzenie elementu 210 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
213. [Słowo kluczowe [AaCePbBh] — opis] 턴 시작 시 공격 위력 증가 1, 방어 레벨 감소 5를 얻음
   źródło: BattleKeywords-ycgd.json :: dataList[id=AaCePbBh].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 1 Attack Power Up and 5 Defense Level Down
   PL: Na początku tury zyskuje Wzrost Mocy Ataku 1 i Spadek Poziomu Obrony 5

## Słowa kluczowe bitwy — BattleKeywords (część 1/3)
- plik gry: `BattleKeywords.json` (opisy wyświetlane w dymkach pomocy podczas walki)

214. [Słowo kluczowe [AreaAtk] — nazwa] 광역 공격
   źródło: BattleKeywords.json :: dataList[id=AreaAtk].name
   kontekst: identyfikator tagu w tekstach: `[AreaAtk]`
   limit: do 40 znaków
   EN: AoE Attack
   PL: Atak Obszarowy
215. [Słowo kluczowe [AreaAtk] — opis] 2명 이상의 적을 공격
   źródło: BattleKeywords.json :: dataList[id=AreaAtk].desc
   limit: do 120 znaków
   EN: Targets 2 or more foes.
   PL: Atakuje co najmniej 2 wrogów
216. [Słowo kluczowe [Enhancement] — nazwa] 공격 위력 증가
   źródło: BattleKeywords.json :: dataList[id=Enhancement].name
   kontekst: identyfikator tagu w tekstach: `[Enhancement]`
   limit: do 40 znaków
   EN: Attack Power Up
   PL: Wzrost Mocy Ataku
217. [Słowo kluczowe [Enhancement] — opis] 한 턴동안 공격 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=Enhancement].desc
   limit: do 120 znaków
   EN: Attack skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności ataku rośnie o wartość efektu
218. [Słowo kluczowe [Agility] — nazwa] 신속
   źródło: BattleKeywords.json :: dataList[id=Agility].name
   kontekst: identyfikator tagu w tekstach: `[Agility]`
   limit: do 40 znaków
   EN: Haste
   PL: Przyspieszenie
219. [Słowo kluczowe [Agility] — opis] 한 턴 동안 속도가 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=Agility].desc
   limit: do 120 znaków
   EN: Speed increases by the effect’s Count for one turn.
   PL: Na 1 turę szybkość rośnie o wartość efektu
220. [Słowo kluczowe [Endurance] — nazwa] 수비 위력 증가
   źródło: BattleKeywords.json :: dataList[id=Endurance].name
   kontekst: identyfikator tagu w tekstach: `[Endurance]`
   limit: do 40 znaków
   EN: Defense Power Up
   PL: Wzrost Mocy Obrony
221. [Słowo kluczowe [Endurance] — opis] 한 턴 동안 수비 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=Endurance].desc
   limit: do 120 znaków
   EN: Defense skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności obronnych rośnie o wartość efektu
222. [Słowo kluczowe [Reduction] — nazwa] 공격 위력 감소
   źródło: BattleKeywords.json :: dataList[id=Reduction].name
   kontekst: identyfikator tagu w tekstach: `[Reduction]`
   limit: do 40 znaków
   EN: Attack Power Down
   PL: Spadek Mocy Ataku
223. [Słowo kluczowe [Reduction] — opis] 한 턴 동안 공격 스킬의 최종 위력이 수치만큼 감소
   źródło: BattleKeywords.json :: dataList[id=Reduction].desc
   limit: do 120 znaków
   EN: Attack skills lose final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności ataku maleje o wartość efektu
224. [Słowo kluczowe [Binding] — nazwa] 속박
   źródło: BattleKeywords.json :: dataList[id=Binding].name
   kontekst: identyfikator tagu w tekstach: `[Binding]`
   limit: do 40 znaków
   EN: Bind
   PL: Spętanie
225. [Słowo kluczowe [Binding] — opis] 한 턴 동안 속도가 수치만큼 감소
   źródło: BattleKeywords.json :: dataList[id=Binding].desc
   limit: do 120 znaków
   EN: Speed decreases by the effect’s Count for one turn.
   PL: Na 1 turę szybkość maleje o wartość efektu
226. [Słowo kluczowe [Vulnerable] — nazwa] 취약
   źródło: BattleKeywords.json :: dataList[id=Vulnerable].name
   kontekst: identyfikator tagu w tekstach: `[Vulnerable]`
   limit: do 40 znaków
   EN: Fragile
   PL: Podatność
227. [Słowo kluczowe [Vulnerable] — opis] 한 턴 동안 스킬로 받는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=Vulnerable].desc
   limit: do 120 znaków
   EN: Take more damage from skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności rosną proporcjonalnie do wartości efektu (maks. 10)
228. [Słowo kluczowe [Vulnerable] — podsumowanie] 받는 피해량 +{0}0
   źródło: BattleKeywords.json :: dataList[id=Vulnerable].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: +{0}0% Damage Taken
   PL: Otrzymywane obrażenia +{0}0%
229. [Słowo kluczowe [Taunt] — nazwa] 도발
   źródło: BattleKeywords.json :: dataList[id=Taunt].name
   kontekst: identyfikator tagu w tekstach: `[Taunt]`
   limit: do 40 znaków
   EN: Taunt
   PL: Prowokowanie
230. [Słowo kluczowe [Stun] — nazwa] 기절
   źródło: BattleKeywords.json :: dataList[id=Stun].name
   kontekst: identyfikator tagu w tekstach: `[Stun]`
   limit: do 40 znaków
   EN: Stun
   PL: Ogłuszenie
231. [Słowo kluczowe [ElectricShock] — nazwa] 감전
   źródło: BattleKeywords.json :: dataList[id=ElectricShock].name
   kontekst: identyfikator tagu w tekstach: `[ElectricShock]`
   limit: do 40 znaków
   EN: Shock
   PL: Porażenie
232. [Słowo kluczowe [ElectricShock] — opis] 이번 턴동안 받는 피해가 수치만큼 고정 증가
   źródło: BattleKeywords.json :: dataList[id=ElectricShock].desc
   limit: do 120 znaków
   EN: Take more damage by the effect’s value for the turn
   PL: W tej turze otrzymywane obrażenia rosną o stałą wartość równą wartości efektu
233. [Słowo kluczowe [Burn] — nazwa] 화상
   źródło: BattleKeywords.json :: dataList[id=Burn].name
   kontekst: identyfikator tagu w tekstach: `[Burn]`
   limit: do 40 znaków
   EN: Burn
   PL: Oparzenie
234. [Słowo kluczowe [Burn] — opis] 턴 종료 시 스택만큼 고정 피해를 받고 절반 감소
   źródło: BattleKeywords.json :: dataList[id=Burn].desc
   limit: do 120 znaków
   EN: At the end of the turn, take fixed damage by the effect’s Count, then halve it.
   PL: Na koniec tury otrzymuje stałe obrażenia równe wartości efektu, po czym wartość spada o połowę
235. [Słowo kluczowe [Bleeding] — nazwa] 출혈
   źródło: BattleKeywords.json :: dataList[id=Bleeding].name
   kontekst: identyfikator tagu w tekstach: `[Bleeding]`
   limit: do 40 znaków
   EN: Bleed
   PL: Krwawienie
236. [Słowo kluczowe [Bleeding] — opis] 공격 시작 시 현재 체력의 (스택)%만큼 고정 피해를 받고 절반 감소
   źródło: BattleKeywords.json :: dataList[id=Bleeding].desc
   limit: do 120 znaków
   EN: When attacking, take fixed damage equal to (Count)% of current HP, then halve it.
   PL: Na początku ataku otrzymuje stałe obrażenia równe (wartość)% obecnego HP, po czym wartość spada o połowę
237. [Słowo kluczowe [Target] — nazwa] 표적
   źródło: BattleKeywords.json :: dataList[id=Target].name
   kontekst: identyfikator tagu w tekstach: `[Target]`
   limit: do 40 znaków
   EN: Marked
   PL: Oznaczenie
238. [Słowo kluczowe [Target] — opis] [날카로운 칼] 패시브를 가지고 있는 캐릭터의 공격 대상이 됨
   źródło: BattleKeywords.json :: dataList[id=Target].desc
   limit: do 120 znaków
   EN: Targeted by the character with the Passive [Sharp Edge].
   PL: Staje się celem ataku postaci z pasywką [Wyostrzone ostrze]
239. [Słowo kluczowe [SelfHarm_LowMorale] — nazwa] 자해
   źródło: BattleKeywords.json :: dataList[id=SelfHarm_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[SelfHarm_LowMorale]`
   limit: do 40 znaków
   EN: Compulsion
   PL: Samookaleczenie
240. [Słowo kluczowe [SelfHarm_LowMorale] — opis] - 사기 저하\n- 턴 시작 시 신속, 취약 2를 얻음
   źródło: BattleKeywords.json :: dataList[id=SelfHarm_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 2 Haste and 2 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Przyspieszenie 2 i Podatność 2
241. [Słowo kluczowe [SelfHarm_Panic] — nazwa] 자해
   źródło: BattleKeywords.json :: dataList[id=SelfHarm_Panic].name
   kontekst: identyfikator tagu w tekstach: `[SelfHarm_Panic]`
   (powtórzenie elementu 239 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
242. [Słowo kluczowe [SelfHarm_Panic] — opis] - 패닉\n- 턴 시작 시 자신의 체력 -10
   źródło: BattleKeywords.json :: dataList[id=SelfHarm_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: Lose 10 HP
   PL: - Panika\n- Na początku tury traci 10 pkt HP
243. [Słowo kluczowe [Blame_LowMorale] — nazwa] 비난
   źródło: BattleKeywords.json :: dataList[id=Blame_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Blame_LowMorale]`
   limit: do 40 znaków
   EN: Outlash
   PL: Obwinianie
244. [Słowo kluczowe [Blame_LowMorale] — opis] - 사기 저하\n- 턴 시작 시 공격 위력 증가, 취약 2를 얻음
   źródło: BattleKeywords.json :: dataList[id=Blame_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn Start: Gain 2 Attack Power Up and 2 Fragile
   PL: - Niskie morale\n- Na początku tury zyskuje Wzrost Mocy Ataku 2 i Podatność 2
245. [Słowo kluczowe [Blame_Panic] — nazwa] 비난
   źródło: BattleKeywords.json :: dataList[id=Blame_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Blame_Panic]`
   (powtórzenie elementu 243 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
246. [Słowo kluczowe [Blame_Panic] — opis] - 패닉\n- 턴 시작 시 무작위 아군의 정신력 -20
   źródło: BattleKeywords.json :: dataList[id=Blame_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn Start: A random ally loses 20 SP
   PL: - Panika\n- Na początku tury losowy sojusznik traci 20 pkt Poczytalności
247. [Słowo kluczowe [Charge] — nazwa] 충전
   źródło: BattleKeywords.json :: dataList[id=Charge].name
   kontekst: identyfikator tagu w tekstach: `[Charge]`
   limit: do 40 znaków
   EN: Charge
   PL: Ładunek
248. [Słowo kluczowe [Charge] — opis] 소모 시 특정 스킬의 능력이 상승함. 횟수를 최대 20까지 얻을 수 있음. 턴 종료 시 횟수 1 감소.
   źródło: BattleKeywords.json :: dataList[id=Charge].desc
   limit: do 170 znaków
   EN: Resource used by certain skills for additional effects. Its Count can go up to 20. Count lowers by 1 at the end of each turn.
   PL: Niektóre umiejętności zużywają go, by zyskać dodatkowe działanie. Licznik może sięgnąć 20. Na koniec tury licznik spada o 1.
249. [Słowo kluczowe [DamageOverTime] — nazwa] 지속 피해
   źródło: BattleKeywords.json :: dataList[id=DamageOverTime].name
   kontekst: identyfikator tagu w tekstach: `[DamageOverTime]`
   limit: do 40 znaków
   EN: Ongoing Damage
   PL: Obrażenia Ciągłe
250. [Słowo kluczowe [DamageOverTime] — opis] 턴 시작 시 스택만큼 고정 피해를 입음
   źródło: BattleKeywords.json :: dataList[id=DamageOverTime].desc
   limit: do 120 znaków
   EN: At the start of the turn, take fixed damage by the effect’s Count.
   PL: Na początku tury otrzymuje stałe obrażenia równe wartości efektu
251. [Słowo kluczowe [ResultEnhancement] — nazwa] 위력 증가
   źródło: BattleKeywords.json :: dataList[id=ResultEnhancement].name
   kontekst: identyfikator tagu w tekstach: `[ResultEnhancement]`
   limit: do 40 znaków
   EN: Power Up
   PL: Wzrost Mocy
252. [Słowo kluczowe [ResultEnhancement] — opis] 한 턴 동안 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=ResultEnhancement].desc
   limit: do 120 znaków
   EN: Skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności rośnie o wartość efektu
253. [Słowo kluczowe [ResultEnhancement] — podsumowanie] 스킬의 최종 위력 +{0}
   źródło: BattleKeywords.json :: dataList[id=ResultEnhancement].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Skill Final Power +{0}
   PL: Moc końcowa umiejętności +{0}
254. [Słowo kluczowe [Protection] — nazwa] 보호
   źródło: BattleKeywords.json :: dataList[id=Protection].name
   kontekst: identyfikator tagu w tekstach: `[Protection]`
   limit: do 40 znaków
   EN: Protection
   PL: Ochrona
255. [Słowo kluczowe [Protection] — opis] 한 턴 동안 스킬로 받는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=Protection].desc
   limit: do 120 znaków
   EN: Take less damage from skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności maleją proporcjonalnie do wartości efektu (maks. 10)
256. [Słowo kluczowe [Protection] — podsumowanie] 받는 피해량 -{0}
   źródło: BattleKeywords.json :: dataList[id=Protection].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: -{0}0% Damage Taken
   PL: Otrzymywane obrażenia -{0}0%
257. [Słowo kluczowe [AttackDmgUp] — nazwa] 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=AttackDmgUp].name
   kontekst: identyfikator tagu w tekstach: `[AttackDmgUp]`
   limit: do 40 znaków
   EN: Damage Up
   PL: Wzrost Obrażeń
258. [Słowo kluczowe [AttackDmgUp] — opis] 한 턴 동안 스킬로 가하는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=AttackDmgUp].desc
   limit: do 120 znaków
   EN: Deal more damage with skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami rosną proporcjonalnie do wartości efektu (maks. 10)
259. [Słowo kluczowe [AttackDmgUp] — podsumowanie] 가하는 피해량 +{0}0%
   źródło: BattleKeywords.json :: dataList[id=AttackDmgUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: +{0}0% Damage Dealt
   PL: Zadawane obrażenia +{0}0%
260. [Słowo kluczowe [DefenseUp] — nazwa] 방어 레벨 증가
   źródło: BattleKeywords.json :: dataList[id=DefenseUp].name
   kontekst: identyfikator tagu w tekstach: `[DefenseUp]`
   limit: do 40 znaków
   EN: Defense Level Up
   PL: Wzrost Poziomu Obrony
261. [Słowo kluczowe [DefenseUp] — opis] 한 턴 동안 방어 레벨이 수치에 비례하여 증가
   źródło: BattleKeywords.json :: dataList[id=DefenseUp].desc
   limit: do 120 znaków
   EN: Defense Level increases based on the effect's Potency for one turn.
   PL: Na 1 turę poziom obrony rośnie proporcjonalnie do wartości efektu
262. [Słowo kluczowe [DefenseUp] — podsumowanie] 방어 레벨 +{0}
   źródło: BattleKeywords.json :: dataList[id=DefenseUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defense Level +{0}
   PL: Poziom obrony +{0}
263. [Słowo kluczowe [PlusCoinValueUp] — nazwa] 더하기 코인 강화
   źródło: BattleKeywords.json :: dataList[id=PlusCoinValueUp].name
   kontekst: identyfikator tagu w tekstach: `[PlusCoinValueUp]`
   limit: do 40 znaków
   EN: Plus Coin Boost
   PL: Wzmocnienie Monet Dodatnich
264. [Słowo kluczowe [PlusCoinValueUp] — opis] 더하기 코인 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=PlusCoinValueUp].desc
   limit: do 120 znaków
   EN: Raise the Power of Plus Coins by the effect’s Count.
   PL: Moc monet dodatnich rośnie o wartość efektu
265. [Słowo kluczowe [MinusCoinValueUp] — nazwa] 빼기 코인 강화
   źródło: BattleKeywords.json :: dataList[id=MinusCoinValueUp].name
   kontekst: identyfikator tagu w tekstach: `[MinusCoinValueUp]`
   limit: do 40 znaków
   EN: Minus Coin Boost
   PL: Wzmocnienie Monet Ujemnych
266. [Słowo kluczowe [MinusCoinValueUp] — opis] 빼기 코인 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=MinusCoinValueUp].desc
   limit: do 120 znaków
   EN: Raise the Power of Minus Coins by the effect’s Count.
   PL: Moc monet ujemnych rośnie o wartość efektu
267. [Słowo kluczowe [TimesCoinValueUp] — nazwa] 곱하기 코인 강화
   źródło: BattleKeywords.json :: dataList[id=TimesCoinValueUp].name
   kontekst: identyfikator tagu w tekstach: `[TimesCoinValueUp]`
   limit: do 40 znaków
   EN: Multiply Coin Boost
   PL: Wzmocnienie Monet Mnożących
268. [Słowo kluczowe [TimesCoinValueUp] — opis] 곱하기 코인 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=TimesCoinValueUp].desc
   limit: do 120 znaków
   EN: Raise the Power of Multiply Coins by the effect’s Count.
   PL: Moc monet mnożących rośnie o wartość efektu
269. [Słowo kluczowe [Disarming] — nazwa] 수비 위력 감소
   źródło: BattleKeywords.json :: dataList[id=Disarming].name
   kontekst: identyfikator tagu w tekstach: `[Disarming]`
   limit: do 40 znaków
   EN: Defense Power Down
   PL: Spadek Mocy Obrony
270. [Słowo kluczowe [Disarming] — opis] 한 턴 동안 수비 스킬의 최종 위력이 수치만큼 감소
   źródło: BattleKeywords.json :: dataList[id=Disarming].desc
   limit: do 120 znaków
   EN: Defense skills lose final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności obronnych maleje o wartość efektu
271. [Słowo kluczowe [ResultReduction] — nazwa] 위력 감소
   źródło: BattleKeywords.json :: dataList[id=ResultReduction].name
   kontekst: identyfikator tagu w tekstach: `[ResultReduction]`
   limit: do 40 znaków
   EN: Power Down
   PL: Spadek Mocy
272. [Słowo kluczowe [ResultReduction] — opis] 한 턴 동안 스킬의 최종 위력이 수치만큼 감소
   źródło: BattleKeywords.json :: dataList[id=ResultReduction].desc
   limit: do 120 znaków
   EN: All skills lose final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności maleje o wartość efektu
273. [Słowo kluczowe [ResultReduction] — podsumowanie] 스킬의 최종 위력 -{0}
   źródło: BattleKeywords.json :: dataList[id=ResultReduction].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Skill Final Power -{0}
   PL: Moc końcowa umiejętności -{0}
274. [Słowo kluczowe [AttackDmgDown] — nazwa] 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=AttackDmgDown].name
   kontekst: identyfikator tagu w tekstach: `[AttackDmgDown]`
   limit: do 40 znaków
   EN: Damage Down
   PL: Spadek Obrażeń
275. [Słowo kluczowe [AttackDmgDown] — opis] 한 턴 동안 스킬로 가하는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=AttackDmgDown].desc
   limit: do 120 znaków
   EN: Deal less damage with skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami maleją proporcjonalnie do wartości efektu (maks. 10)
276. [Słowo kluczowe [AttackDmgDown] — podsumowanie] 가하는 피해량 -{0}0%
   źródło: BattleKeywords.json :: dataList[id=AttackDmgDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: -{0}0% Damage Dealt
   PL: Zadawane obrażenia -{0}0%
277. [Słowo kluczowe [DefenseDown] — nazwa] 방어 레벨 감소
   źródło: BattleKeywords.json :: dataList[id=DefenseDown].name
   kontekst: identyfikator tagu w tekstach: `[DefenseDown]`
   limit: do 40 znaków
   EN: Defense Level Down
   PL: Spadek Poziomu Obrony
278. [Słowo kluczowe [DefenseDown] — opis] 한 턴 동안 방어 레벨이 수치에 비례하여 감소
   źródło: BattleKeywords.json :: dataList[id=DefenseDown].desc
   limit: do 120 znaków
   EN: Defense Level decreases based on the effect's Potency for one turn.
   PL: Na 1 turę poziom obrony maleje proporcjonalnie do wartości efektu
279. [Słowo kluczowe [DefenseDown] — podsumowanie] 방어 레벨 -{0}
   źródło: BattleKeywords.json :: dataList[id=DefenseDown].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Defense Level -{0}
   PL: Poziom obrony -{0}
280. [Słowo kluczowe [Paralysis] — nazwa] 마비
   źródło: BattleKeywords.json :: dataList[id=Paralysis].name
   kontekst: identyfikator tagu w tekstach: `[Paralysis]`
   limit: do 40 znaków
   EN: Paralyze
   PL: Paraliż
281. [Słowo kluczowe [Paralysis] — opis] 한 턴 동안 수치만큼 코인 위력이 0으로 고정
   źródło: BattleKeywords.json :: dataList[id=Paralysis].desc
   limit: do 120 znaków
   EN: Fix the Power of Coins to 0 for one turn, with one Coin per the effect’s Count.
   PL: Na 1 turę moc tylu monet, ile wynosi wartość efektu, zostaje ustalona na 0
282. [Słowo kluczowe [PlusCoinValueDown] — nazwa] 더하기 코인 약화
   źródło: BattleKeywords.json :: dataList[id=PlusCoinValueDown].name
   kontekst: identyfikator tagu w tekstach: `[PlusCoinValueDown]`
   limit: do 40 znaków
   EN: Plus Coin Drop
   PL: Osłabienie Monet Dodatnich
283. [Słowo kluczowe [PlusCoinValueDown] — opis] 한 턴 동안 더하기 코인 위력이 수치만큼 감소
   źródło: BattleKeywords.json :: dataList[id=PlusCoinValueDown].desc
   limit: do 120 znaków
   EN: Reduce the power of Plus Coins by the effect’s Count.
   PL: Na 1 turę moc monet dodatnich maleje o wartość efektu
284. [Słowo kluczowe [MinusCoinValueDown] — nazwa] 빼기 코인 약화
   źródło: BattleKeywords.json :: dataList[id=MinusCoinValueDown].name
   kontekst: identyfikator tagu w tekstach: `[MinusCoinValueDown]`
   limit: do 40 znaków
   EN: Minus Coin Drop
   PL: Osłabienie Monet Ujemnych
285. [Słowo kluczowe [MinusCoinValueDown] — opis] 한 턴 동안 빼기 코인 위력이 수치만큼 감소
   źródło: BattleKeywords.json :: dataList[id=MinusCoinValueDown].desc
   limit: do 120 znaków
   EN: Reduce the power of Minus Coins by the effect’s Count.
   PL: Na 1 turę moc monet ujemnych maleje o wartość efektu
286. [Słowo kluczowe [TimesCoinValueDown] — nazwa] 곱하기 코인 약화
   źródło: BattleKeywords.json :: dataList[id=TimesCoinValueDown].name
   kontekst: identyfikator tagu w tekstach: `[TimesCoinValueDown]`
   limit: do 40 znaków
   EN: Multiply Coin Drop
   PL: Osłabienie Monet Mnożących
287. [Słowo kluczowe [TimesCoinValueDown] — opis] 한 턴 동안 곱하기 코인 위력이 수치만큼 감소
   źródło: BattleKeywords.json :: dataList[id=TimesCoinValueDown].desc
   limit: do 120 znaków
   EN: Reduce the power of Multiply Coins by the effect’s Count.
   PL: Na 1 turę moc monet mnożących maleje o wartość efektu
288. [Słowo kluczowe [MoonLight] — nazwa] 달빛
   źródło: BattleKeywords.json :: dataList[id=MoonLight].name
   kontekst: identyfikator tagu w tekstach: `[MoonLight]`
   limit: do 40 znaków
   EN: Moonlight
   PL: Blask Księżyca
289. [Słowo kluczowe [MoonLight] — opis] 특정 스킬 사용 시 달빛을 소모하여 추가 효과가 발동함
   źródło: BattleKeywords.json :: dataList[id=MoonLight].desc
   limit: do 120 znaków
   EN: Resource used by certain skills for additional effects.
   PL: Niektóre umiejętności zużywają Blask Księżyca, by wywołać dodatkowe działanie
290. [Słowo kluczowe [Anger] — nazwa] 분노
   źródło: BattleKeywords.json :: dataList[id=Anger].name
   kontekst: identyfikator tagu w tekstach: `[Anger]`
   limit: do 40 znaków
   EN: Rage
   PL: Wściekłość
291. [Słowo kluczowe [Anger] — opis] 특정 스킬에 의해 소모됨. 분노를 소모하여 특정 스킬 사용
   źródło: BattleKeywords.json :: dataList[id=Anger].desc
   limit: do 120 znaków
   EN: Spent by certain skills. Required for the use of certain skills.
   PL: Zużywana przez niektóre umiejętności. Określonych umiejętności można użyć tylko kosztem Wściekłości
292. [Słowo kluczowe [Inactible] — nazwa] 행동 불가
   źródło: BattleKeywords.json :: dataList[id=Inactible].name
   kontekst: identyfikator tagu w tekstach: `[Inactible]`
   limit: do 40 znaków
   EN: Immobilize
   PL: Unieruchomienie
293. [Słowo kluczowe [Inactible] — opis] 이번 턴 동안 행동하지 않음
   źródło: BattleKeywords.json :: dataList[id=Inactible].desc
   limit: do 120 znaków
   EN: Does not act for the turn.
   PL: W tej turze nie wykonuje żadnego działania
294. [Słowo kluczowe [Combustion] — nazwa] 화상
   źródło: BattleKeywords.json :: dataList[id=Combustion].name
   kontekst: identyfikator tagu w tekstach: `[Combustion]`
   (powtórzenie elementu 233 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
295. [Słowo kluczowe [Combustion] — opis] 턴 종료 시, 효과 위력만큼 고정 체력 피해를 받음\n턴 종료 후 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=Combustion].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the end of the turn, take fixed damage by the effect’s Potency.\nThen, reduce its Count by 1.
   PL: Na koniec tury otrzymuje stałe obrażenia HP równe mocy efektu\nPotem licznik spada o 1
296. [Słowo kluczowe [Laceration] — nazwa] 출혈
   źródło: BattleKeywords.json :: dataList[id=Laceration].name
   kontekst: identyfikator tagu w tekstach: `[Laceration]`
   (powtórzenie elementu 235 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
297. [Słowo kluczowe [Laceration] — opis] 공격 스킬의 코인 판정 시, 효과 위력만큼 고정 체력 피해를 받음\n공격 스킬의 코인 판정 후 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=Laceration].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When tossing an attack Coin, take fixed damage by the effect’s Potency.\nThen, reduce its Count by 1.
   PL: Przy rzucie monetą umiejętności ataku otrzymuje stałe obrażenia HP równe mocy efektu\nPotem licznik spada o 1
298. [Słowo kluczowe [Vibration] — nazwa] 진동
   źródło: BattleKeywords.json :: dataList[id=Vibration].name
   kontekst: identyfikator tagu w tekstach: `[Vibration]`
   limit: do 40 znaków
   EN: Tremor
   PL: Drżenie
299. [Słowo kluczowe [Vibration] — opis] 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n턴 종료 후 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=Vibration].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When attacked by skills that trigger Tremor Burst, raise the Stagger Threshold by the effect’s Potency.\nAt the end of the turn, reduce the Count by 1.
   PL: Po przyjęciu ciosu umiejętnością wywołującą Wybuch Drżenia otrzymuje obrażenia przełamania równe mocy efektu\nNa koniec tury licznik spada o 1
300. [Słowo kluczowe [Burst] — nazwa] 파열
   źródło: BattleKeywords.json :: dataList[id=Burst].name
   kontekst: identyfikator tagu w tekstach: `[Burst]`
   limit: do 40 znaków
   EN: Rupture
   PL: Rozerwanie
301. [Słowo kluczowe [Burst] — opis] 공격 스킬로 피격 시, 효과 위력만큼 고정 체력 피해를 받음\n피격 후 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=Burst].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When hit by an attack, take fixed damage by the effect’s Potency.\nThen, reduce its Count by 1.
   PL: Po przyjęciu ciosu umiejętnością ataku otrzymuje stałe obrażenia HP równe mocy efektu\nPotem licznik spada o 1
302. [Słowo kluczowe [Sinking] — nazwa] 침잠
   źródło: BattleKeywords.json :: dataList[id=Sinking].name
   kontekst: identyfikator tagu w tekstach: `[Sinking]`
   limit: do 40 znaków
   EN: Sinking
   PL: Zatonięcie
303. [Słowo kluczowe [Sinking] — opis] 공격 스킬로 피격 시, 효과 위력만큼 고정 정신력 피해를 받음 (정신력이 없는 대상에게는 우울 속성 피해로 적용됨)\n피격 후 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=Sinking].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: When hit by an attack, take fixed SP damage by the effect’s Potency.\n(Non-SP Units take Gloom damage instead.)\nThen, reduce its Count by 1.
   PL: Po przyjęciu ciosu umiejętnością ataku otrzymuje stałe obrażenia Poczytalności równe mocy efektu (jednostki bez Poczytalności: obrażenia od Przygnębienia)\nPotem licznik spada o 1
304. [Słowo kluczowe [Breath] — nazwa] 호흡
   źródło: BattleKeywords.json :: dataList[id=Breath].name
   kontekst: identyfikator tagu w tekstach: `[Breath]`
   limit: do 40 znaków
   EN: Poise
   PL: Oddech
305. [Słowo kluczowe [Breath] — opis] 적중 시 효과 위력에 비례한 확률로 치명타 피해를 입힘\n턴 종료 시, 치명타 발동 후 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=Breath].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: On hit, gain a Potency-based chance to deal critical damage, reducing the Count by 1 if successful.\nAt the end of the turn, reduce the Count by 1.
   PL: Przy trafieniu daje szansę na obrażenia krytyczne zależną od mocy efektu\nNa koniec tury i po trafieniu krytycznym licznik spada o 1
306. [Słowo kluczowe [BloodPocket] — nazwa] 피주머니
   źródło: BattleKeywords.json :: dataList[id=BloodPocket].name
   kontekst: identyfikator tagu w tekstach: `[BloodPocket]`
   limit: do 40 znaków
   EN: Blood Sac
   PL: Bukłak Krwi
307. [Słowo kluczowe [BloodPocket] — opis] 특정 수치에 강력한 공격을 사용함.
   źródło: BattleKeywords.json :: dataList[id=BloodPocket].desc
   limit: do 120 znaków
   EN: Use a powerful attack after the Count reaches a certain amount.
   PL: Po osiągnięciu określonej wartości używa potężnego ataku.
308. [Słowo kluczowe [WaterPocket] — nazwa] 물주머니
   źródło: BattleKeywords.json :: dataList[id=WaterPocket].name
   kontekst: identyfikator tagu w tekstach: `[WaterPocket]`
   limit: do 40 znaków
   EN: Fluid Sac
   PL: Bukłak Płynu
309. [Słowo kluczowe [WaterPocket] — opis] 수치에 비례하여 체력을 회복함
   źródło: BattleKeywords.json :: dataList[id=WaterPocket].desc
   limit: do 120 znaków
   EN: Heals HP based on the Count.
   PL: Odzyskuje HP proporcjonalnie do wartości efektu
310. [Słowo kluczowe [DogThunder] — nazwa] 번개
   źródło: BattleKeywords.json :: dataList[id=DogThunder].name
   kontekst: identyfikator tagu w tekstach: `[DogThunder]`
   limit: do 40 znaków
   EN: Lightning
   PL: Błyskawica
311. [Słowo kluczowe [DogThunder] — opis] 특정 수치에 자신을 강화함.
   źródło: BattleKeywords.json :: dataList[id=DogThunder].desc
   limit: do 120 znaków
   EN: Powers up after the Count reaches a certain amount.
   PL: Po osiągnięciu określonej wartości wzmacnia się.
312. [Słowo kluczowe [Run_Panic] — nazwa] 압도
   źródło: BattleKeywords.json :: dataList[id=Run_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Run_Panic]`
   limit: do 40 znaków
   EN: Oppression
   PL: Przytłoczenie
313. [Słowo kluczowe [Run_Panic] — opis] 한 턴 동안 행동 불가. 피격 시 공격자의 스킬이 종료된 후 도주함.
   źródło: BattleKeywords.json :: dataList[id=Run_Panic].desc
   limit: do 120 znaków
   EN: Cannot act for one turn. When hit, flees battle after the attacker’s skill has finished.
   PL: Na 1 turę nie może działać. Po przyjęciu ciosu ucieka z walki, gdy umiejętność atakującego dobiegnie końca.
314. [Słowo kluczowe [Operation] — nazwa] 시술
   źródło: BattleKeywords.json :: dataList[id=Operation].name
   kontekst: identyfikator tagu w tekstach: `[Operation]`
   limit: do 40 znaków
   EN: Surgery
   PL: Zabieg
315. [Słowo kluczowe [Operation] — opis] 이 수치가 5가 되면 사망함\n최대 체력이 수치에 비례하여 20%씩 감소 \n가하는 피해량이 수치에 비례하여 20%씩 증가\n매 턴마다 수치만큼 신속을 얻음
   źródło: BattleKeywords.json :: dataList[id=Operation].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Die when Count reaches 5.\nReduce Max HP by 20% (per Count).\nDeal 20% (per Count) more damage.\nAt the start of the turn, gain Haste by the effect’s Count.
   PL: Przy wartości 5 jednostka umiera\nMaks. HP -20% za każdy punkt wartości\nZadawane obrażenia +20% za każdy punkt wartości\nCo turę zyskuje Przyspieszenie równe wartości efektu
316. [Słowo kluczowe [Emergency_Operation] — nazwa] 긴급_시술
   źródło: BattleKeywords.json :: dataList[id=Emergency_Operation].name
   kontekst: identyfikator tagu w tekstach: `[Emergency_Operation]`
   limit: do 40 znaków
   EN: Makeshift Surgery
   PL: Zabieg Doraźny
317. [Słowo kluczowe [Emergency_Operation] — opis] 자신의 '긴급 시술' 수에 비례하여 최대 체력이 25%, 위력이 1만큼 증가함.\nn매 턴마다 '긴급 시술'을 1 얻음\n'긴급 시술'이 5가 될 경우, 사망함
   źródło: BattleKeywords.json :: dataList[id=Emergency_Operation].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Boost Max HP by 25% and skill Power by 1 per this effect’s Count.\nEach turn, increase this effect’s Count by 1.\nDie when Count reaches 5.
   PL: Za każdy punkt ‘Zabiegu Doraźnego’ maks. HP rośnie o 25%, a moc o 1.\nCo turę zyskuje 1 punkt ‘Zabiegu Doraźnego’\nPrzy 5 punktach ‘Zabiegu Doraźnego’ jednostka umiera
318. [Słowo kluczowe [BabayagaTimeLimit] — nazwa] 다가오는 바바야가
   źródło: BattleKeywords.json :: dataList[id=BabayagaTimeLimit].name
   kontekst: identyfikator tagu w tekstach: `[BabayagaTimeLimit]`
   limit: do 40 znaków
   EN: Baba Yaga’s Coming!
   PL: Nadchodzi Baba Jaga
319. [Słowo kluczowe [PinkRibbon] — nazwa] 분홍 리본
   źródło: BattleKeywords.json :: dataList[id=PinkRibbon].name
   kontekst: identyfikator tagu w tekstach: `[PinkRibbon]`
   limit: do 40 znaków
   EN: Pink Ribbons
   PL: Różowe Wstążki
320. [Słowo kluczowe [PinkRibbon] — opis] 턴 종료 시 스택이 5 이상되면, 스택을 초기화하고 다음 턴 동안 '탐욕' 상태가 됨
   źródło: BattleKeywords.json :: dataList[id=PinkRibbon].desc
   limit: do 120 znaków
   EN: At the end of the turn, if at 5+ Potency, remove this effect and apply ‘Desirous’ next turn.
   PL: Na koniec tury, jeśli wartość wynosi co najmniej 5, zeruje ją i na następną turę wpada w stan ‘Chciwość’
321. [Słowo kluczowe [Greedy] — nazwa] 탐욕
   źródło: BattleKeywords.json :: dataList[id=Greedy].name
   kontekst: identyfikator tagu w tekstach: `[Greedy]`
   limit: do 40 znaków
   EN: Desirous
   PL: Chciwość
322. [Słowo kluczowe [Greedy] — opis] 턴 시작 시 속박 10 얻음\n모든 물리 내성이 취약으로 변경됨\n공격 스킬의 스킬 위력 +2\n수비 스킬의 스킬 위력 -2
   źródło: BattleKeywords.json :: dataList[id=Greedy].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the turn, gain 10 Bind.\nAll phys. resistances change to ‘Fatal’.\nAttack Skill Power +2.\nDefense Skill Power -2.
   PL: Na początku tury zyskuje Spętanie 10\nWszystkie odporności fizyczne zmieniają się na Podatność\nMoc umiejętności ataku +2\nMoc umiejętności obronnych -2
323. [Słowo kluczowe [PinkRibbon_Ishmael] — nazwa] 분홍 리본
   źródło: BattleKeywords.json :: dataList[id=PinkRibbon_Ishmael].name
   kontekst: identyfikator tagu w tekstach: `[PinkRibbon_Ishmael]`
   (powtórzenie elementu 319 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
324. [Słowo kluczowe [PinkRibbon_Ishmael] — opis] 이번 턴 동안 공격 스킬의 코인을 사용할 때마다 수치 증가.\n턴 종료 시 수치만큼 속박을 얻은 뒤 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=PinkRibbon_Ishmael].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Count increases by 1 whenever the affected unit tosses an attack skill Coin.\nAt the end of the turn, inflict Bind by the effect’s Count, then remove the effect.
   PL: W tej turze wartość rośnie przy każdym użyciu monety umiejętności ataku.\nNa koniec tury zyskuje Spętanie równe wartości, po czym efekt znika
325. [Słowo kluczowe [Muckworm] — nazwa] 구더기
   źródło: BattleKeywords.json :: dataList[id=Muckworm].name
   kontekst: identyfikator tagu w tekstach: `[Muckworm]`
   limit: do 40 znaków
   EN: Maggots
   PL: Czerwie
326. [Słowo kluczowe [Muckworm] — opis] 턴 종료 시 수치만큼 탐식 피해를 받고, 출혈 횟수가 1 증가한 뒤 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=Muckworm].desc
   limit: do 120 znaków
   EN: Turn End: Take Gluttony damage by the Count, then lower it by 1; Bleed Count +1.
   PL: Na koniec tury otrzymuje obrażenia od Obżarstwa równe wartości, licznik Krwawienia rośnie o 1, a wartość spada o 1
327. [Słowo kluczowe [AttackUp] — nazwa] 공격 레벨 증가
   źródło: BattleKeywords.json :: dataList[id=AttackUp].name
   kontekst: identyfikator tagu w tekstach: `[AttackUp]`
   limit: do 40 znaków
   EN: Offense Level Up
   PL: Wzrost Poziomu Ataku
328. [Słowo kluczowe [AttackUp] — opis] 한 턴 동안 공격 레벨이 수치에 비례하여 증가
   źródło: BattleKeywords.json :: dataList[id=AttackUp].desc
   limit: do 120 znaków
   EN: Offense level increases based on the effect's Potency for one turn.
   PL: Na 1 turę poziom ataku rośnie proporcjonalnie do wartości efektu
329. [Słowo kluczowe [AttackDown] — nazwa] 공격 레벨 감소
   źródło: BattleKeywords.json :: dataList[id=AttackDown].name
   kontekst: identyfikator tagu w tekstach: `[AttackDown]`
   limit: do 40 znaków
   EN: Offense Level Down
   PL: Spadek Poziomu Ataku
330. [Słowo kluczowe [AttackDown] — opis] 한 턴 동안 공격 레벨이 수치에 비례하여 감소
   źródło: BattleKeywords.json :: dataList[id=AttackDown].desc
   limit: do 120 znaków
   EN: Offense level decreases based on the effect's Potency for one turn.
   PL: Na 1 turę poziom ataku maleje proporcjonalnie do wartości efektu
331. [Słowo kluczowe [Liu_Meursault_Guard_Buff] — nazwa] 태산
   źródło: BattleKeywords.json :: dataList[id=Liu_Meursault_Guard_Buff].name
   kontekst: identyfikator tagu w tekstach: `[Liu_Meursault_Guard_Buff]`
   limit: do 40 znaków
   EN: Great Mountain
   PL: Wielka Góra
332. [Słowo kluczowe [Liu_Meursault_Guard_Buff] — opis] 피격 시 대상에게 화상 횟수 1 증가
   źródło: BattleKeywords.json :: dataList[id=Liu_Meursault_Guard_Buff].desc
   limit: do 120 znaków
   EN: When attacked, inflict +1 Burn Count on the attacker.
   PL: Po otrzymaniu ataku licznik Oparzenia atakującego rośnie o 1
333. [Słowo kluczowe [SlashResistUp] — nazwa] 참격 내성 강화
   źródło: BattleKeywords.json :: dataList[id=SlashResistUp].name
   kontekst: identyfikator tagu w tekstach: `[SlashResistUp]`
   limit: do 40 znaków
   EN: Slash Resist Up
   PL: Wzmocnienie Odporności na Cięcie
334. [Słowo kluczowe [SlashResistUp] — opis] 대상의 참격 내성을 (스택 * 0.1) 감소
   źródło: BattleKeywords.json :: dataList[id=SlashResistUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Decrease Slash Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Cięcia otrzymywanych przez cel maleje o 0,1 na każdy punkt wartości efektu
335. [Słowo kluczowe [PenetrateResistUp] — nazwa] 관통 내성 강화
   źródło: BattleKeywords.json :: dataList[id=PenetrateResistUp].name
   kontekst: identyfikator tagu w tekstach: `[PenetrateResistUp]`
   limit: do 40 znaków
   EN: Pierce Resist Up
   PL: Wzmocnienie Odporności na Przebicie
336. [Słowo kluczowe [PenetrateResistUp] — opis] 대상의 관통 내성을 (스택 * 0.1) 감소
   źródło: BattleKeywords.json :: dataList[id=PenetrateResistUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Decrease Pierce Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Przebicia otrzymywanych przez cel maleje o 0,1 na każdy punkt wartości efektu
337. [Słowo kluczowe [HitResistUp] — nazwa] 타격 내성 강화
   źródło: BattleKeywords.json :: dataList[id=HitResistUp].name
   kontekst: identyfikator tagu w tekstach: `[HitResistUp]`
   limit: do 40 znaków
   EN: Blunt Resist Up
   PL: Wzmocnienie Odporności na Uderzenie
338. [Słowo kluczowe [HitResistUp] — opis] 대상의 타격 내성을 (스택 * 0.1) 감소
   źródło: BattleKeywords.json :: dataList[id=HitResistUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Decrease Blunt Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Uderzenia otrzymywanych przez cel maleje o 0,1 na każdy punkt wartości efektu
339. [Słowo kluczowe [SlashDamageUp] — nazwa] 참격 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=SlashDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[SlashDamageUp]`
   limit: do 40 znaków
   EN: Slash DMG Up
   PL: Wzrost Obrażeń od Cięcia
340. [Słowo kluczowe [SlashDamageUp] — opis] 한 턴 동안 참격 속성 스킬로 가하는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=SlashDamageUp].desc
   limit: do 120 znaków
   EN: Deal more damage with Slash skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Cięcie rosną proporcjonalnie do wartości efektu (maks. 10)
341. [Słowo kluczowe [PenetrateDamageUp] — nazwa] 관통 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=PenetrateDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[PenetrateDamageUp]`
   limit: do 40 znaków
   EN: Pierce DMG Up
   PL: Wzrost Obrażeń od Przebicia
342. [Słowo kluczowe [PenetrateDamageUp] — opis] 한 턴 동안 관통 속성 스킬로 가하는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=PenetrateDamageUp].desc
   limit: do 120 znaków
   EN: Deal more damage with Pierce skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Przebicie rosną proporcjonalnie do wartości efektu (maks. 10)
343. [Słowo kluczowe [HitDamageUp] — nazwa] 타격 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=HitDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[HitDamageUp]`
   limit: do 40 znaków
   EN: Blunt DMG Up
   PL: Wzrost Obrażeń od Uderzenia
344. [Słowo kluczowe [HitDamageUp] — opis] 한 턴 동안 타격 속성 스킬로 가하는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=HitDamageUp].desc
   limit: do 120 znaków
   EN: Deal more damage with Blunt skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Uderzenie rosną proporcjonalnie do wartości efektu (maks. 10)
345. [Słowo kluczowe [SlashResistDown] — nazwa] 참격 내성 약화
   źródło: BattleKeywords.json :: dataList[id=SlashResistDown].name
   kontekst: identyfikator tagu w tekstach: `[SlashResistDown]`
   limit: do 40 znaków
   EN: Slash Resist Down
   PL: Osłabienie Odporności na Cięcie
346. [Słowo kluczowe [SlashResistDown] — opis] 대상의 참격 내성을 (스택 * 0.1) 증가
   źródło: BattleKeywords.json :: dataList[id=SlashResistDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Slash Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Cięcia otrzymywanych przez cel rośnie o 0,1 na każdy punkt wartości efektu
347. [Słowo kluczowe [PenetrateResistDown] — nazwa] 관통 내성 약화
   źródło: BattleKeywords.json :: dataList[id=PenetrateResistDown].name
   kontekst: identyfikator tagu w tekstach: `[PenetrateResistDown]`
   limit: do 40 znaków
   EN: Pierce Resist Down
   PL: Osłabienie Odporności na Przebicie
348. [Słowo kluczowe [PenetrateResistDown] — opis] 대상의 관통 내성을 (스택 * 0.1) 증가
   źródło: BattleKeywords.json :: dataList[id=PenetrateResistDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Pierce Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Przebicia otrzymywanych przez cel rośnie o 0,1 na każdy punkt wartości efektu
349. [Słowo kluczowe [HitResistDown] — nazwa] 타격 내성 약화
   źródło: BattleKeywords.json :: dataList[id=HitResistDown].name
   kontekst: identyfikator tagu w tekstach: `[HitResistDown]`
   limit: do 40 znaków
   EN: Blunt Resist Down
   PL: Osłabienie Odporności na Uderzenie
350. [Słowo kluczowe [HitResistDown] — opis] 대상의 타격 내성을 (스택 * 0.1) 증가
   źródło: BattleKeywords.json :: dataList[id=HitResistDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Blunt Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Uderzenia otrzymywanych przez cel rośnie o 0,1 na każdy punkt wartości efektu
351. [Słowo kluczowe [SlashDamageDown] — nazwa] 참격 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=SlashDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[SlashDamageDown]`
   limit: do 40 znaków
   EN: Slash DMG Down
   PL: Spadek Obrażeń od Cięcia
352. [Słowo kluczowe [SlashDamageDown] — opis] 한 턴 동안 참격 속성 스킬로 가하는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=SlashDamageDown].desc
   limit: do 120 znaków
   EN: Deal less damage with Slash skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Cięcie maleją proporcjonalnie do wartości efektu (maks. 10)
353. [Słowo kluczowe [PenetrateDamageDown] — nazwa] 관통 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=PenetrateDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[PenetrateDamageDown]`
   limit: do 40 znaków
   EN: Pierce DMG Down
   PL: Spadek Obrażeń od Przebicia
354. [Słowo kluczowe [PenetrateDamageDown] — opis] 한 턴 동안 관통 속성 스킬로 가하는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=PenetrateDamageDown].desc
   limit: do 120 znaków
   EN: Deal less damage with Pierce skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Przebicie maleją proporcjonalnie do wartości efektu (maks. 10)
355. [Słowo kluczowe [HitDamageDown] — nazwa] 타격 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=HitDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[HitDamageDown]`
   limit: do 40 znaków
   EN: Blunt DMG Down
   PL: Spadek Obrażeń od Uderzenia
356. [Słowo kluczowe [HitDamageDown] — opis] 한 턴 동안 타격 속성 스킬로 가하는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=HitDamageDown].desc
   limit: do 120 znaków
   EN: Deal less damage with Blunt skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Uderzenie maleją proporcjonalnie do wartości efektu (maks. 10)
357. [Słowo kluczowe [CrimsonResistDown] — nazwa] 분노 내성 약화
   źródło: BattleKeywords.json :: dataList[id=CrimsonResistDown].name
   kontekst: identyfikator tagu w tekstach: `[CrimsonResistDown]`
   limit: do 40 znaków
   EN: Wrath Resist Down
   PL: Osłabienie Odporności na Gniew
358. [Słowo kluczowe [CrimsonResistDown] — opis] 대상의 분노 내성을 (스택 * 0.1) 증가
   źródło: BattleKeywords.json :: dataList[id=CrimsonResistDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Wrath Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Gniewu otrzymywanych przez cel rośnie o 0,1 na każdy punkt wartości efektu
359. [Słowo kluczowe [ScarletResistDown] — nazwa] 색욕 내성 약화
   źródło: BattleKeywords.json :: dataList[id=ScarletResistDown].name
   kontekst: identyfikator tagu w tekstach: `[ScarletResistDown]`
   limit: do 40 znaków
   EN: Lust Resist Down
   PL: Osłabienie Odporności na Żądzę
360. [Słowo kluczowe [ScarletResistDown] — opis] 대상의 색욕 내성을 (스택 * 0.1) 증가
   źródło: BattleKeywords.json :: dataList[id=ScarletResistDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Lust Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Żądzy otrzymywanych przez cel rośnie o 0,1 na każdy punkt wartości efektu
361. [Słowo kluczowe [AmberResistDown] — nazwa] 나태 내성 약화
   źródło: BattleKeywords.json :: dataList[id=AmberResistDown].name
   kontekst: identyfikator tagu w tekstach: `[AmberResistDown]`
   limit: do 40 znaków
   EN: Sloth Resist Down
   PL: Osłabienie Odporności na Lenistwo
362. [Słowo kluczowe [AmberResistDown] — opis] 대상의 나태 내성을 (스택 * 0.1) 증가
   źródło: BattleKeywords.json :: dataList[id=AmberResistDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Sloth Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Lenistwa otrzymywanych przez cel rośnie o 0,1 na każdy punkt wartości efektu
363. [Słowo kluczowe [ShamrockResistDown] — nazwa] 탐식 내성 약화
   źródło: BattleKeywords.json :: dataList[id=ShamrockResistDown].name
   kontekst: identyfikator tagu w tekstach: `[ShamrockResistDown]`
   limit: do 40 znaków
   EN: Gluttony Resist Down
   PL: Osłabienie Odporności na Obżarstwo
364. [Słowo kluczowe [ShamrockResistDown] — opis] 대상의 탐식 내성을 (스택 * 0.1) 증가
   źródło: BattleKeywords.json :: dataList[id=ShamrockResistDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Gluttony Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Obżarstwa otrzymywanych przez cel rośnie o 0,1 na każdy punkt wartości efektu
365. [Słowo kluczowe [AzureResistDown] — nazwa] 우울 내성 약화
   źródło: BattleKeywords.json :: dataList[id=AzureResistDown].name
   kontekst: identyfikator tagu w tekstach: `[AzureResistDown]`
   limit: do 40 znaków
   EN: Gloom Resist Down
   PL: Osłabienie Odporności na Przygnębienie
366. [Słowo kluczowe [AzureResistDown] — opis] 대상의 우울 내성을 (스택 * 0.1) 증가
   źródło: BattleKeywords.json :: dataList[id=AzureResistDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Gloom Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Przygnębienia otrzymywanych przez cel rośnie o 0,1 na każdy punkt wartości efektu
367. [Słowo kluczowe [IndigoResistDown] — nazwa] 오만 내성 약화
   źródło: BattleKeywords.json :: dataList[id=IndigoResistDown].name
   kontekst: identyfikator tagu w tekstach: `[IndigoResistDown]`
   limit: do 40 znaków
   EN: Pride Resist Down
   PL: Osłabienie Odporności na Pychę
368. [Słowo kluczowe [IndigoResistDown] — opis] 대상의 오만 내성을 (스택 * 0.1) 증가
   źródło: BattleKeywords.json :: dataList[id=IndigoResistDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Pride Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Pychy otrzymywanych przez cel rośnie o 0,1 na każdy punkt wartości efektu
369. [Słowo kluczowe [VioletResistDown] — nazwa] 질투 내성 약화
   źródło: BattleKeywords.json :: dataList[id=VioletResistDown].name
   kontekst: identyfikator tagu w tekstach: `[VioletResistDown]`
   limit: do 40 znaków
   EN: Envy Resist Down
   PL: Osłabienie Odporności na Zazdrość
370. [Słowo kluczowe [VioletResistDown] — opis] 대상의 질투 내성을 (스택 * 0.1) 증가
   źródło: BattleKeywords.json :: dataList[id=VioletResistDown].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increase Envy Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Zazdrości otrzymywanych przez cel rośnie o 0,1 na każdy punkt wartości efektu
371. [Słowo kluczowe [CrimsonResistUp] — nazwa] 분노 내성 강화
   źródło: BattleKeywords.json :: dataList[id=CrimsonResistUp].name
   kontekst: identyfikator tagu w tekstach: `[CrimsonResistUp]`
   limit: do 40 znaków
   EN: Wrath Resist Up
   PL: Wzmocnienie Odporności na Gniew
372. [Słowo kluczowe [CrimsonResistUp] — opis] 대상의 분노 내성을 (스택 * 0.1) 감소
   źródło: BattleKeywords.json :: dataList[id=CrimsonResistUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Reduce Wrath Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Gniewu otrzymywanych przez cel maleje o 0,1 na każdy punkt wartości efektu
373. [Słowo kluczowe [ScarletResistUp] — nazwa] 색욕 내성 강화
   źródło: BattleKeywords.json :: dataList[id=ScarletResistUp].name
   kontekst: identyfikator tagu w tekstach: `[ScarletResistUp]`
   limit: do 40 znaków
   EN: Lust Resist Up
   PL: Wzmocnienie Odporności na Żądzę
374. [Słowo kluczowe [ScarletResistUp] — opis] 대상의 색욕 내성을 (스택 * 0.1) 감소
   źródło: BattleKeywords.json :: dataList[id=ScarletResistUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Reduce Lust Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Żądzy otrzymywanych przez cel maleje o 0,1 na każdy punkt wartości efektu
375. [Słowo kluczowe [AmberResistUp] — nazwa] 나태 내성 강화
   źródło: BattleKeywords.json :: dataList[id=AmberResistUp].name
   kontekst: identyfikator tagu w tekstach: `[AmberResistUp]`
   limit: do 40 znaków
   EN: Sloth Resist Up
   PL: Wzmocnienie Odporności na Lenistwo
376. [Słowo kluczowe [AmberResistUp] — opis] 대상의 나태 내성을 (스택 * 0.1) 감소
   źródło: BattleKeywords.json :: dataList[id=AmberResistUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Decrease Sloth Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Lenistwa otrzymywanych przez cel maleje o 0,1 na każdy punkt wartości efektu
377. [Słowo kluczowe [ShamrockResistUp] — nazwa] 탐식 내성 강화
   źródło: BattleKeywords.json :: dataList[id=ShamrockResistUp].name
   kontekst: identyfikator tagu w tekstach: `[ShamrockResistUp]`
   limit: do 40 znaków
   EN: Gluttony Resist Up
   PL: Wzmocnienie Odporności na Obżarstwo
378. [Słowo kluczowe [ShamrockResistUp] — opis] 대상의 탐식 내성을 (스택 * 0.1) 감소
   źródło: BattleKeywords.json :: dataList[id=ShamrockResistUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Decrease Gluttony Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Obżarstwa otrzymywanych przez cel maleje o 0,1 na każdy punkt wartości efektu
379. [Słowo kluczowe [AzureResistUp] — nazwa] 우울 내성 강화
   źródło: BattleKeywords.json :: dataList[id=AzureResistUp].name
   kontekst: identyfikator tagu w tekstach: `[AzureResistUp]`
   limit: do 40 znaków
   EN: Gloom Resist Up
   PL: Wzmocnienie Odporności na Przygnębienie
380. [Słowo kluczowe [AzureResistUp] — opis] 대상의 우울 내성을 (스택 * 0.1) 감소
   źródło: BattleKeywords.json :: dataList[id=AzureResistUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Decrease Gloom Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Przygnębienia otrzymywanych przez cel maleje o 0,1 na każdy punkt wartości efektu
381. [Słowo kluczowe [IndigoResistUp] — nazwa] 오만 내성 강화
   źródło: BattleKeywords.json :: dataList[id=IndigoResistUp].name
   kontekst: identyfikator tagu w tekstach: `[IndigoResistUp]`
   limit: do 40 znaków
   EN: Pride Resist Up
   PL: Wzmocnienie Odporności na Pychę
382. [Słowo kluczowe [IndigoResistUp] — opis] 대상의 오만 내성을 (스택 * 0.1) 감소
   źródło: BattleKeywords.json :: dataList[id=IndigoResistUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Decrease Pride Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Pychy otrzymywanych przez cel maleje o 0,1 na każdy punkt wartości efektu
383. [Słowo kluczowe [VioletResistUp] — nazwa] 질투 내성 강화
   źródło: BattleKeywords.json :: dataList[id=VioletResistUp].name
   kontekst: identyfikator tagu w tekstach: `[VioletResistUp]`
   limit: do 40 znaków
   EN: Envy Resist Up
   PL: Wzmocnienie Odporności na Zazdrość
384. [Słowo kluczowe [VioletResistUp] — opis] 대상의 질투 내성을 (스택 * 0.1) 감소
   źródło: BattleKeywords.json :: dataList[id=VioletResistUp].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Decrease Envy Resistance based on Stack.\n(0.1 per Stack)
   PL: Mnożnik obrażeń od Zazdrości otrzymywanych przez cel maleje o 0,1 na każdy punkt wartości efektu
385. [Słowo kluczowe [CrimsonDamageDown] — nazwa] 분노 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=CrimsonDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[CrimsonDamageDown]`
   limit: do 40 znaków
   EN: Wrath DMG Down
   PL: Spadek Obrażeń od Gniewu
386. [Słowo kluczowe [CrimsonDamageDown] — opis] 한 턴 동안 분노 속성 스킬로 가하는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=CrimsonDamageDown].desc
   limit: do 120 znaków
   EN: Deal less damage with Wrath skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Gniew maleją proporcjonalnie do wartości efektu (maks. 10)
387. [Słowo kluczowe [ScarletDamageDown] — nazwa] 색욕 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=ScarletDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[ScarletDamageDown]`
   limit: do 40 znaków
   EN: Lust DMG Down
   PL: Spadek Obrażeń od Żądzy
388. [Słowo kluczowe [ScarletDamageDown] — opis] 한 턴 동안 색욕 속성 스킬로 가하는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=ScarletDamageDown].desc
   limit: do 120 znaków
   EN: Deal less damage with Lust skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Żądza maleją proporcjonalnie do wartości efektu (maks. 10)
389. [Słowo kluczowe [AmberDamageDown] — nazwa] 나태 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=AmberDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[AmberDamageDown]`
   limit: do 40 znaków
   EN: Sloth DMG Down
   PL: Spadek Obrażeń od Lenistwa
390. [Słowo kluczowe [AmberDamageDown] — opis] 한 턴 동안 나태 속성 스킬로 가하는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=AmberDamageDown].desc
   limit: do 120 znaków
   EN: Deal less damage with Sloth skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Lenistwo maleją proporcjonalnie do wartości efektu (maks. 10)
391. [Słowo kluczowe [ShamrockDamageDown] — nazwa] 탐식 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=ShamrockDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[ShamrockDamageDown]`
   limit: do 40 znaków
   EN: Gluttony DMG Down
   PL: Spadek Obrażeń od Obżarstwa
392. [Słowo kluczowe [ShamrockDamageDown] — opis] 한 턴 동안 탐식 속성 스킬로 가하는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=ShamrockDamageDown].desc
   limit: do 120 znaków
   EN: Deal less damage with Gluttony skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Obżarstwo maleją proporcjonalnie do wartości efektu (maks. 10)
393. [Słowo kluczowe [AzureDamageDown] — nazwa] 우울 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=AzureDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[AzureDamageDown]`
   limit: do 40 znaków
   EN: Gloom DMG Down
   PL: Spadek Obrażeń od Przygnębienia
394. [Słowo kluczowe [AzureDamageDown] — opis] 한 턴 동안 우울 속성 스킬로 가하는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=AzureDamageDown].desc
   limit: do 120 znaków
   EN: Deal less damage with Gloom skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Przygnębienie maleją proporcjonalnie do wartości efektu (maks. 10)
395. [Słowo kluczowe [IndigoDamageDown] — nazwa] 오만 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=IndigoDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[IndigoDamageDown]`
   limit: do 40 znaków
   EN: Pride DMG Down
   PL: Spadek Obrażeń od Pychy
396. [Słowo kluczowe [IndigoDamageDown] — opis] 한 턴 동안 오만 속성 스킬로 가하는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=IndigoDamageDown].desc
   limit: do 120 znaków
   EN: Deal less damage with Pride skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Pycha maleją proporcjonalnie do wartości efektu (maks. 10)
397. [Słowo kluczowe [VioletDamageDown] — nazwa] 질투 피해량 감소
   źródło: BattleKeywords.json :: dataList[id=VioletDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[VioletDamageDown]`
   limit: do 40 znaków
   EN: Envy DMG Down
   PL: Spadek Obrażeń od Zazdrości
398. [Słowo kluczowe [VioletDamageDown] — opis] 한 턴 동안 질투 속성 스킬로 가하는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=VioletDamageDown].desc
   limit: do 120 znaków
   EN: Deal less damage with Envy skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Zazdrość maleją proporcjonalnie do wartości efektu (maks. 10)
399. [Słowo kluczowe [CrimsonDamageUp] — nazwa] 분노 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=CrimsonDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[CrimsonDamageUp]`
   limit: do 40 znaków
   EN: Wrath DMG Up
   PL: Wzrost Obrażeń od Gniewu
400. [Słowo kluczowe [CrimsonDamageUp] — opis] 한 턴 동안 분노 속성 스킬로 가하는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=CrimsonDamageUp].desc
   limit: do 120 znaków
   EN: Deal more damage with Wrath skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Gniew rosną proporcjonalnie do wartości efektu (maks. 10)
401. [Słowo kluczowe [ScarletDamageUp] — nazwa] 색욕 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=ScarletDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[ScarletDamageUp]`
   limit: do 40 znaków
   EN: Lust DMG Up
   PL: Wzrost Obrażeń od Żądzy
402. [Słowo kluczowe [ScarletDamageUp] — opis] 한 턴 동안 색욕 속성 스킬로 가하는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=ScarletDamageUp].desc
   limit: do 120 znaków
   EN: Deal more damage with Lust skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Żądza rosną proporcjonalnie do wartości efektu (maks. 10)
403. [Słowo kluczowe [AmberDamageUp] — nazwa] 나태 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=AmberDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[AmberDamageUp]`
   limit: do 40 znaków
   EN: Sloth DMG Up
   PL: Wzrost Obrażeń od Lenistwa
404. [Słowo kluczowe [AmberDamageUp] — opis] 한 턴 동안 나태 속성 스킬로 가하는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=AmberDamageUp].desc
   limit: do 120 znaków
   EN: Deal more damage with Sloth skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Lenistwo rosną proporcjonalnie do wartości efektu (maks. 10)
405. [Słowo kluczowe [ShamrockDamageUp] — nazwa] 탐식 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=ShamrockDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[ShamrockDamageUp]`
   limit: do 40 znaków
   EN: Gluttony DMG Up
   PL: Wzrost Obrażeń od Obżarstwa
406. [Słowo kluczowe [ShamrockDamageUp] — opis] 한 턴 동안 탐식 속성 스킬로 가하는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=ShamrockDamageUp].desc
   limit: do 120 znaków
   EN: Deal more damage with Gluttony skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Obżarstwo rosną proporcjonalnie do wartości efektu (maks. 10)
407. [Słowo kluczowe [AzureDamageUp] — nazwa] 우울 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=AzureDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[AzureDamageUp]`
   limit: do 40 znaków
   EN: Gloom DMG Up
   PL: Wzrost Obrażeń od Przygnębienia
408. [Słowo kluczowe [AzureDamageUp] — opis] 한 턴 동안 우울 속성 스킬로 가하는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=AzureDamageUp].desc
   limit: do 120 znaków
   EN: Deal more damage with Gloom skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Przygnębienie rosną proporcjonalnie do wartości efektu (maks. 10)
409. [Słowo kluczowe [IndigoDamageUp] — nazwa] 오만 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=IndigoDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[IndigoDamageUp]`
   limit: do 40 znaków
   EN: Pride DMG Up
   PL: Wzrost Obrażeń od Pychy
410. [Słowo kluczowe [IndigoDamageUp] — opis] 한 턴 동안 오만 속성 스킬로 가하는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=IndigoDamageUp].desc
   limit: do 120 znaków
   EN: Deal more damage with Pride skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Pycha rosną proporcjonalnie do wartości efektu (maks. 10)
411. [Słowo kluczowe [VioletDamageUp] — nazwa] 질투 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=VioletDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[VioletDamageUp]`
   limit: do 40 znaków
   EN: Envy DMG Up
   PL: Wzrost Obrażeń od Zazdrości
412. [Słowo kluczowe [VioletDamageUp] — opis] 한 턴 동안 질투 속성 스킬로 가하는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=VioletDamageUp].desc
   limit: do 120 znaków
   EN: Deal more damage with Envy skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia zadawane umiejętnościami typu Zazdrość rosną proporcjonalnie do wartości efektu (maks. 10)
413. [Słowo kluczowe [Curse] — nazwa] 저주
   źródło: BattleKeywords.json :: dataList[id=Curse].name
   kontekst: identyfikator tagu w tekstach: `[Curse]`
   limit: do 40 znaków
   EN: Curse
   PL: Klątwa
414. [Słowo kluczowe [Curse] — opis] 턴 종료 시 다음 턴에 공격 위력 감소 1, 수비 위력 감소 1, 공격 레벨 감소 2, 방어 레벨 감소 2 중 무작위 1개의 효과를 얻고, 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=Curse].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Next turn, randomly gain one of the following, then reduce this effect’s Count by 1.\n1 Attack Power Down/1 Defense Power Down/2 Offense Level Down/2 Defense Level Down.
   PL: Na koniec tury zyskuje na następną turę jeden losowy efekt: Spadek Mocy Ataku 1, Spadek Mocy Obrony 1, Spadek Poziomu Ataku 2 lub Spadek Poziomu Obrony 2; potem wartość spada o 1
415. [Słowo kluczowe [AttackDmgUp_Weak] — nazwa] 약점 공격 시 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=AttackDmgUp_Weak].name
   kontekst: identyfikator tagu w tekstach: `[AttackDmgUp_Weak]`
   limit: do 40 znaków
   EN: Weak-resist DMG Boost
   PL: Wzrost Obrażeń w Słaby Punkt
416. [Słowo kluczowe [AttackDmgUp_Weak] — opis] 약점 공격 시 피해 (스택)% 증가
   źródło: BattleKeywords.json :: dataList[id=AttackDmgUp_Weak].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Boost the damage of attacks against Weak resistances by a % based on Count.\n(10% per Count)
   PL: Obrażenia ataków w słaby punkt rosną o (wartość)%
417. [Słowo kluczowe [Bullet] — nazwa] 탄환
   źródło: BattleKeywords.json :: dataList[id=Bullet].name
   kontekst: identyfikator tagu w tekstach: `[Bullet]`
   limit: do 40 znaków
   EN: Ammo
   PL: Amunicja
418. [Słowo kluczowe [Bullet] — opis] 특정 스킬 사용 시 탄환이 소모됨\n탄환이 없을 때 공격이 취소됨
   źródło: BattleKeywords.json :: dataList[id=Bullet].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Spent by certain skills.\nSome attacks cancel if lacking Ammo.
   PL: Zużywana przez niektóre umiejętności\nBez amunicji atak zostaje anulowany
419. [Słowo kluczowe [Meursault_Last_Remodeling] — nazwa] 마지막 개조
   źródło: BattleKeywords.json :: dataList[id=Meursault_Last_Remodeling].name
   kontekst: identyfikator tagu w tekstach: `[Meursault_Last_Remodeling]`
   limit: do 40 znaków
   EN: Final Augment
   PL: Ostatnia Modyfikacja
420. [Słowo kluczowe [Meursault_Last_Remodeling] — opis] 매 턴마다 공격 위력 증가, 수비 위력 증가, 신속 3을 얻고, 3턴 뒤 사망함
   źródło: BattleKeywords.json :: dataList[id=Meursault_Last_Remodeling].desc
   limit: do 130 znaków
   EN: At the start of the turn, gain 3 Attack Power Up, Defense Power Up, and Haste; die after 3 turns.
   PL: Co turę zyskuje Wzrost Mocy Ataku, Wzrost Mocy Obrony i Przyspieszenie 3, a po 3 turach umiera
421. [Słowo kluczowe [Choice_90103301] — nazwa] 바둥거림
   źródło: BattleKeywords.json :: dataList[id=Choice_90103301].name
   kontekst: identyfikator tagu w tekstach: `[Choice_90103301]`
   limit: do 40 znaków
   EN: Struggle
   PL: Szamotanina
422. [Słowo kluczowe [Choice_90103301] — opis] 이번 전투 동안 속도 +1
   źródło: BattleKeywords.json :: dataList[id=Choice_90103301].desc
   limit: do 120 znaków
   EN: Speed +1 for this battle.
   PL: W tej walce szybkość +1
423. [Słowo kluczowe [Choice_90103301] — podsumowanie] 속도 +1
   źródło: BattleKeywords.json :: dataList[id=Choice_90103301].summary
   limit: do 120 znaków
   EN: SPD +1
   PL: Szybkość +1
424. [Słowo kluczowe [Choice_90103402] — nazwa] 후련함
   źródło: BattleKeywords.json :: dataList[id=Choice_90103402].name
   kontekst: identyfikator tagu w tekstach: `[Choice_90103402]`
   limit: do 40 znaków
   EN: Relief
   PL: Ulga
425. [Słowo kluczowe [Choice_90103402] — opis] 이번 전투 동안 속도 +2
   źródło: BattleKeywords.json :: dataList[id=Choice_90103402].desc
   limit: do 120 znaków
   EN: Speed +2 for this battle.
   PL: W tej walce szybkość +2
426. [Słowo kluczowe [Choice_90103402] — podsumowanie] 속도 +2
   źródło: BattleKeywords.json :: dataList[id=Choice_90103402].summary
   limit: do 120 znaków
   EN: SPD +2
   PL: Szybkość +2
427. [Słowo kluczowe [Choice_901001] — nazwa] 불번짐
   źródło: BattleKeywords.json :: dataList[id=Choice_901001].name
   kontekst: identyfikator tagu w tekstach: `[Choice_901001]`
   limit: do 40 znaków
   EN: Spreading Flame
   PL: Szerzący się Ogień
428. [Słowo kluczowe [Choice_901001] — opis] 전투 시작 시 분노 속성 공격 스킬을 보유하지 않은 인격이 분노 피해 5를 입음
   źródło: BattleKeywords.json :: dataList[id=Choice_901001].desc
   limit: do 120 znaków
   EN: Combat Start: Allies without Wrath Affinity Attack Skill take 5 Wrath damage
   PL: Na początku walki Tożsamości bez umiejętności ataku typu Gniew otrzymują 5 obrażeń od Gniewu
429. [Słowo kluczowe [Choice_901007] — nazwa] 나긋한 배웅
   źródło: BattleKeywords.json :: dataList[id=Choice_901007].name
   kontekst: identyfikator tagu w tekstach: `[Choice_901007]`
   limit: do 40 znaków
   EN: Gentle Sendoff
   PL: Łagodne Pożegnanie
430. [Słowo kluczowe [Choice_901007] — opis] 턴 시작 시 10만큼 체력과 정신력 회복 (최대 3턴)
   źródło: BattleKeywords.json :: dataList[id=Choice_901007].desc
   limit: do 120 znaków
   EN: Turn Start: Heal 10 HP and SP. (Up to 3 turns)
   PL: Na początku tury odzyskuje 10 pkt HP i Poczytalności (maks. 3 tury)
431. [Słowo kluczowe [Choice_901007] — podsumowanie] 체력, 정신력 +10
   źródło: BattleKeywords.json :: dataList[id=Choice_901007].summary
   limit: do 120 znaków
   EN: HP & SP +10
   PL: HP i Poczytalność +10
432. [Słowo kluczowe [Choice_901009] — nazwa] 명순응
   źródło: BattleKeywords.json :: dataList[id=Choice_901009].name
   kontekst: identyfikator tagu w tekstach: `[Choice_901009]`
   limit: do 40 znaków
   EN: Photopia
   PL: Adaptacja do Światła
433. [Słowo kluczowe [Choice_901009] — opis] 전투 시작 시 스킬 최종 위력 -1
   źródło: BattleKeywords.json :: dataList[id=Choice_901009].desc
   limit: do 120 znaków
   EN: Combat Start: Skill Final Power -1.
   PL: Na początku walki moc końcowa umiejętności -1
434. [Słowo kluczowe [Choice_901009] — podsumowanie] 스킬 최종 위력 -1
   źródło: BattleKeywords.json :: dataList[id=Choice_901009].summary
   limit: do 120 znaków
   EN: Skill Final Power -1
   PL: Moc końcowa umiejętności -1
435. [Słowo kluczowe [Choice_901010] — nazwa] 비워짐
   źródło: BattleKeywords.json :: dataList[id=Choice_901010].name
   kontekst: identyfikator tagu w tekstach: `[Choice_901010]`
   limit: do 40 znaków
   EN: Emptied
   PL: Opróżnienie
436. [Słowo kluczowe [Choice_901010] — opis] 전투 시작 시 색욕 속성 공격 스킬을 보유하지 않은 인격이 흐트러짐 상태로 시작함
   źródło: BattleKeywords.json :: dataList[id=Choice_901010].desc
   limit: do 120 znaków
   EN: Combat Start: Allies without Lust Affinity Attack Skill are Staggered.
   PL: Na początku walki Tożsamości bez umiejętności ataku typu Żądza zaczynają w stanie przełamania
437. [Słowo kluczowe [Choice_901019] — nazwa] 오물
   źródło: BattleKeywords.json :: dataList[id=Choice_901019].name
   kontekst: identyfikator tagu w tekstach: `[Choice_901019]`
   limit: do 40 znaków
   EN: Contamination
   PL: Nieczystości
438. [Słowo kluczowe [Choice_901019] — opis] 전투 시작 시 속도 -2
   źródło: BattleKeywords.json :: dataList[id=Choice_901019].desc
   limit: do 120 znaków
   EN: Combat Start: Speed -2.
   PL: Na początku walki szybkość -2
439. [Słowo kluczowe [Choice_901019] — podsumowanie] 속도 -2
   źródło: BattleKeywords.json :: dataList[id=Choice_901019].summary
   limit: do 120 znaków
   EN: SPD -2
   PL: Szybkość -2
440. [Słowo kluczowe [Aggressive] — nazwa] 본능
   źródło: BattleKeywords.json :: dataList[id=Aggressive].name
   kontekst: identyfikator tagu w tekstach: `[Aggressive]`
   limit: do 40 znaków
   EN: Instincts
   PL: Instynkt
441. [Słowo kluczowe [Aggressive] — opis] 턴 종료 시 수치가 4 이상이면 상태가 공격적으로 변경됨.
   źródło: BattleKeywords.json :: dataList[id=Aggressive].desc
   limit: do 120 znaków
   EN: Turn End: At 4+ Stack, change to an “aggressive” state.
   PL: Na koniec tury, jeśli wartość wynosi co najmniej 4, jednostka przechodzi w stan agresji.
442. [Słowo kluczowe [Cromer_Target] — nazwa] 쥐는 자의 주시
   źródło: BattleKeywords.json :: dataList[id=Cromer_Target].name
   kontekst: identyfikator tagu w tekstach: `[Cromer_Target]`
   limit: do 40 znaków
   EN: Gaze of the One Who Grips
   PL: Spojrzenie Dzierżącej
443. [Słowo kluczowe [Cromer_Target] — opis] 한 턴 동안 흐트러짐 상태가 되고, 크로머에게 받는 피해량 +100%
   źródło: BattleKeywords.json :: dataList[id=Cromer_Target].desc
   limit: do 120 znaków
   EN: Staggered for one turn. Take +100% damage from Kromer.
   PL: Na 1 turę wpada w stan przełamania, a obrażenia otrzymywane od Kromer rosną o 100%
444. [Słowo kluczowe [Poison] — nazwa] 독
   źródło: BattleKeywords.json :: dataList[id=Poison].name
   kontekst: identyfikator tagu w tekstach: `[Poison]`
   limit: do 40 znaków
   EN: Poison
   PL: Trucizna
445. [Słowo kluczowe [Poison] — opis] 턴 종료 시 수치만큼 피해를 주고, 수치가 반으로 감소
   źródło: BattleKeywords.json :: dataList[id=Poison].desc
   limit: do 120 znaków
   EN: At the end of the turn, take fixed damage by the Count, then halve the Count.
   PL: Na koniec tury otrzymuje obrażenia równe wartości efektu, po czym wartość spada o połowę
446. [Słowo kluczowe [Desire] — nazwa] 욕망
   źródło: BattleKeywords.json :: dataList[id=Desire].name
   kontekst: identyfikator tagu w tekstach: `[Desire]`
   limit: do 40 znaków
   EN: Urge
   PL: Pożądanie
447. [Słowo kluczowe [Desire] — opis] 턴 종료 시 스택이 5 이상이면 정신 피해를 30 주고, 다음 턴에 취약 2, 속박 10을 부여한 뒤 소멸.
   źródło: BattleKeywords.json :: dataList[id=Desire].desc
   limit: do 150 znaków
   EN: At the end of the turn, if at 5+ stacks, take 30 SP damage, gain 2 Fragile and 10 Bind, and remove this effect.
   PL: Na koniec tury, jeśli wartość wynosi min. 5, otrzymuje 30 obrażeń Poczytalności i na następną turę zyskuje Podatność 2 i Spętanie 10; efekt znika.
448. [Słowo kluczowe [Assemble] — nazwa] 광신
   źródło: BattleKeywords.json :: dataList[id=Assemble].name
   kontekst: identyfikator tagu w tekstach: `[Assemble]`
   limit: do 40 znaków
   EN: Fanatic
   PL: Fanatyzm
449. [Słowo kluczowe [Assemble] — opis] 이번 턴 동안 못이 부여된 대상 공격 시 최종 위력이 수치만큼 증가 (합 진행 시에도 적용됨)
   źródło: BattleKeywords.json :: dataList[id=Assemble].desc
   limit: do 160 znaków
   EN: Raise Skill Final Power by the effect’s Count against units that have Nails for the turn. (Applies to clashes as well)
   PL: W tej turze przy ataku na cel z Gwoździami moc końcowa rośnie o wartość efektu (działa także w starciach)
450. [Słowo kluczowe [Nail] — nazwa] N사의 못
   źródło: BattleKeywords.json :: dataList[id=Nail].name
   kontekst: identyfikator tagu w tekstach: `[Nail]`
   limit: do 40 znaków
   EN: N Corp’s Nails
   PL: Gwoździe N Corp.
451. [Słowo kluczowe [Nail] — opis] 턴 시작 시 출혈 1을 주고, 출혈 횟수가 수치만큼 증가. 턴 종료 시 1 감소.
   źródło: BattleKeywords.json :: dataList[id=Nail].desc
   limit: do 180 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the turn, gain 1 Bleed and increase the Bleed Count by this effect’s Count.\nAt the end of the turn, reduce the Count by 1.
   PL: Na początku tury otrzymuje Krwawienie 1, a licznik Krwawienia rośnie o wartość efektu. Na koniec tury wartość spada o 1.
452. [Słowo kluczowe [BeingGolden] — nazwa] 황금빛
   źródło: BattleKeywords.json :: dataList[id=BeingGolden].name
   kontekst: identyfikator tagu w tekstach: `[BeingGolden]`
   limit: do 40 znaków
   EN: Golden Sheen
   PL: Złoty Blask
453. [Słowo kluczowe [BeingGolden] — opis] 턴 시작 시 수치당 10만큼 체력 회복
   źródło: BattleKeywords.json :: dataList[id=BeingGolden].desc
   limit: do 120 znaków
   EN: At the start of the turn, heal 10 HP per Count.
   PL: Na początku tury odzyskuje 10 pkt HP za każdy punkt wartości
454. [Słowo kluczowe [SlashTakeDamageDown] — nazwa] 참격 보호
   źródło: BattleKeywords.json :: dataList[id=SlashTakeDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[SlashTakeDamageDown]`
   limit: do 40 znaków
   EN: Slash Protection
   PL: Ochrona przed Cięciem
455. [Słowo kluczowe [SlashTakeDamageDown] — opis] 한 턴 동안 참격 스킬로 받는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=SlashTakeDamageDown].desc
   limit: do 120 znaków
   EN: Take less damage from Slash skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Cięcie maleją proporcjonalnie do wartości efektu (maks. 10)
456. [Słowo kluczowe [PenetrateTakeDamageDown] — nazwa] 관통 보호
   źródło: BattleKeywords.json :: dataList[id=PenetrateTakeDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[PenetrateTakeDamageDown]`
   limit: do 40 znaków
   EN: Pierce Protection
   PL: Ochrona przed Przebiciem
457. [Słowo kluczowe [PenetrateTakeDamageDown] — opis] 한 턴 동안 관통 스킬로 받는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=PenetrateTakeDamageDown].desc
   limit: do 120 znaków
   EN: Take less damage from Pierce skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Przebicie maleją proporcjonalnie do wartości efektu (maks. 10)
458. [Słowo kluczowe [HitTakeDamageDown] — nazwa] 타격 보호
   źródło: BattleKeywords.json :: dataList[id=HitTakeDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[HitTakeDamageDown]`
   limit: do 40 znaków
   EN: Blunt Protection
   PL: Ochrona przed Uderzeniem
459. [Słowo kluczowe [HitTakeDamageDown] — opis] 한 턴 동안 타격 속성 스킬로 받는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=HitTakeDamageDown].desc
   limit: do 120 znaków
   EN: Take less damage from Blunt skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Uderzenie maleją proporcjonalnie do wartości efektu (maks. 10)
460. [Słowo kluczowe [CrimsonTakeDamageDown] — nazwa] 분노 보호
   źródło: BattleKeywords.json :: dataList[id=CrimsonTakeDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[CrimsonTakeDamageDown]`
   limit: do 40 znaków
   EN: Wrath Protection
   PL: Ochrona przed Gniewem
461. [Słowo kluczowe [CrimsonTakeDamageDown] — opis] 한 턴 동안 분노 속성 스킬로 받는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=CrimsonTakeDamageDown].desc
   limit: do 120 znaków
   EN: Take less damage from Wrath skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Gniew maleją proporcjonalnie do wartości efektu (maks. 10)
462. [Słowo kluczowe [ScarletTakeDamageDown] — nazwa] 색욕 보호
   źródło: BattleKeywords.json :: dataList[id=ScarletTakeDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[ScarletTakeDamageDown]`
   limit: do 40 znaków
   EN: Lust Protection
   PL: Ochrona przed Żądzą
463. [Słowo kluczowe [ScarletTakeDamageDown] — opis] 한 턴 동안 색욕 속성 스킬로 받는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=ScarletTakeDamageDown].desc
   limit: do 120 znaków
   EN: Take less damage from Lust skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Żądza maleją proporcjonalnie do wartości efektu (maks. 10)
464. [Słowo kluczowe [AmberTakeDamageDown] — nazwa] 나태 보호
   źródło: BattleKeywords.json :: dataList[id=AmberTakeDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[AmberTakeDamageDown]`
   limit: do 40 znaków
   EN: Sloth Protection
   PL: Ochrona przed Lenistwem
465. [Słowo kluczowe [AmberTakeDamageDown] — opis] 한 턴 동안 나태 속성 스킬로 받는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=AmberTakeDamageDown].desc
   limit: do 120 znaków
   EN: Take less damage from Sloth skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Lenistwo maleją proporcjonalnie do wartości efektu (maks. 10)
466. [Słowo kluczowe [ShamrockTakeDamageDown] — nazwa] 탐식 보호
   źródło: BattleKeywords.json :: dataList[id=ShamrockTakeDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[ShamrockTakeDamageDown]`
   limit: do 40 znaków
   EN: Gluttony Protection
   PL: Ochrona przed Obżarstwem
467. [Słowo kluczowe [ShamrockTakeDamageDown] — opis] 한 턴 동안 탐식 속성 스킬로 받는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=ShamrockTakeDamageDown].desc
   limit: do 120 znaków
   EN: Take less damage from Gluttony skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Obżarstwo maleją proporcjonalnie do wartości efektu (maks. 10)
468. [Słowo kluczowe [AzureTakeDamageDown] — nazwa] 우울 보호
   źródło: BattleKeywords.json :: dataList[id=AzureTakeDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[AzureTakeDamageDown]`
   limit: do 40 znaków
   EN: Gloom Protection
   PL: Ochrona przed Przygnębieniem
469. [Słowo kluczowe [AzureTakeDamageDown] — opis] 한 턴 동안 우울 속성 스킬로 받는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=AzureTakeDamageDown].desc
   limit: do 120 znaków
   EN: Take less damage from Gloom skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Przygnębienie maleją proporcjonalnie do wartości efektu (maks. 10)
470. [Słowo kluczowe [IndigoTakeDamageDown] — nazwa] 오만 보호
   źródło: BattleKeywords.json :: dataList[id=IndigoTakeDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[IndigoTakeDamageDown]`
   limit: do 40 znaków
   EN: Pride Protection
   PL: Ochrona przed Pychą
471. [Słowo kluczowe [IndigoTakeDamageDown] — opis] 한 턴 동안 오만 속성 스킬로 받는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=IndigoTakeDamageDown].desc
   limit: do 120 znaków
   EN: Take less damage from Pride skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Pycha maleją proporcjonalnie do wartości efektu (maks. 10)
472. [Słowo kluczowe [VioletTakeDamageDown] — nazwa] 질투 보호
   źródło: BattleKeywords.json :: dataList[id=VioletTakeDamageDown].name
   kontekst: identyfikator tagu w tekstach: `[VioletTakeDamageDown]`
   limit: do 40 znaków
   EN: Envy Protection
   PL: Ochrona przed Zazdrością
473. [Słowo kluczowe [VioletTakeDamageDown] — opis] 한 턴 동안 질투 속성 스킬로 받는 피해가 수치에 비례하여 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=VioletTakeDamageDown].desc
   limit: do 120 znaków
   EN: Take less damage from Envy skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Zazdrość maleją proporcjonalnie do wartości efektu (maks. 10)
474. [Słowo kluczowe [SlashTakeDamageUp] — nazwa] 참격 취약
   źródło: BattleKeywords.json :: dataList[id=SlashTakeDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[SlashTakeDamageUp]`
   limit: do 40 znaków
   EN: Slash Fragility
   PL: Podatność na Cięcie
475. [Słowo kluczowe [SlashTakeDamageUp] — opis] 한 턴 동안 참격 스킬로 받는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=SlashTakeDamageUp].desc
   limit: do 120 znaków
   EN: Take more damage from Slash skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Cięcie rosną proporcjonalnie do wartości efektu (maks. 10)
476. [Słowo kluczowe [PenetrateTakeDamageUp] — nazwa] 관통 취약
   źródło: BattleKeywords.json :: dataList[id=PenetrateTakeDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[PenetrateTakeDamageUp]`
   limit: do 40 znaków
   EN: Pierce Fragility
   PL: Podatność na Przebicie
477. [Słowo kluczowe [PenetrateTakeDamageUp] — opis] 한 턴 동안 관통 스킬로 받는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=PenetrateTakeDamageUp].desc
   limit: do 120 znaków
   EN: Take more damage from Pierce skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Przebicie rosną proporcjonalnie do wartości efektu (maks. 10)
478. [Słowo kluczowe [HitTakeDamageUp] — nazwa] 타격 취약
   źródło: BattleKeywords.json :: dataList[id=HitTakeDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[HitTakeDamageUp]`
   limit: do 40 znaków
   EN: Blunt Fragility
   PL: Podatność na Uderzenie
479. [Słowo kluczowe [HitTakeDamageUp] — opis] 한 턴 동안 타격 속성 스킬로 받는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=HitTakeDamageUp].desc
   limit: do 120 znaków
   EN: Take more damage from Blunt skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Uderzenie rosną proporcjonalnie do wartości efektu (maks. 10)
480. [Słowo kluczowe [CrimsonTakeDamageUp] — nazwa] 분노 취약
   źródło: BattleKeywords.json :: dataList[id=CrimsonTakeDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[CrimsonTakeDamageUp]`
   limit: do 40 znaków
   EN: Wrath Fragility
   PL: Podatność na Gniew
481. [Słowo kluczowe [CrimsonTakeDamageUp] — opis] 한 턴 동안 분노 속성 스킬로 받는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=CrimsonTakeDamageUp].desc
   limit: do 120 znaków
   EN: Take more damage from Wrath skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Gniew rosną proporcjonalnie do wartości efektu (maks. 10)
482. [Słowo kluczowe [ScarletTakeDamageUp] — nazwa] 색욕 취약
   źródło: BattleKeywords.json :: dataList[id=ScarletTakeDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[ScarletTakeDamageUp]`
   limit: do 40 znaków
   EN: Lust Fragility
   PL: Podatność na Żądzę
483. [Słowo kluczowe [ScarletTakeDamageUp] — opis] 한 턴 동안 색욕 속성 스킬로 받는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=ScarletTakeDamageUp].desc
   limit: do 120 znaków
   EN: Take more damage from Lust skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Żądza rosną proporcjonalnie do wartości efektu (maks. 10)
484. [Słowo kluczowe [AmberTakeDamageUp] — nazwa] 나태 취약
   źródło: BattleKeywords.json :: dataList[id=AmberTakeDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[AmberTakeDamageUp]`
   limit: do 40 znaków
   EN: Sloth Fragility
   PL: Podatność na Lenistwo
485. [Słowo kluczowe [AmberTakeDamageUp] — opis] 한 턴 동안 나태 속성 스킬로 받는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=AmberTakeDamageUp].desc
   limit: do 120 znaków
   EN: Take more damage from Sloth skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Lenistwo rosną proporcjonalnie do wartości efektu (maks. 10)
486. [Słowo kluczowe [ShamrockTakeDamageUp] — nazwa] 탐식 취약
   źródło: BattleKeywords.json :: dataList[id=ShamrockTakeDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[ShamrockTakeDamageUp]`
   limit: do 40 znaków
   EN: Gluttony Fragility
   PL: Podatność na Obżarstwo
487. [Słowo kluczowe [ShamrockTakeDamageUp] — opis] 한 턴 동안 탐식 속성 스킬로 받는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=ShamrockTakeDamageUp].desc
   limit: do 120 znaków
   EN: Take more damage from Gluttony skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Obżarstwo rosną proporcjonalnie do wartości efektu (maks. 10)
488. [Słowo kluczowe [AzureTakeDamageUp] — nazwa] 우울 취약
   źródło: BattleKeywords.json :: dataList[id=AzureTakeDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[AzureTakeDamageUp]`
   limit: do 40 znaków
   EN: Gloom Fragility
   PL: Podatność na Przygnębienie
489. [Słowo kluczowe [AzureTakeDamageUp] — opis] 한 턴 동안 우울 속성 스킬로 받는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=AzureTakeDamageUp].desc
   limit: do 120 znaków
   EN: Take more damage from Gloom skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Przygnębienie rosną proporcjonalnie do wartości efektu (maks. 10)
490. [Słowo kluczowe [IndigoTakeDamageUp] — nazwa] 오만 취약
   źródło: BattleKeywords.json :: dataList[id=IndigoTakeDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[IndigoTakeDamageUp]`
   limit: do 40 znaków
   EN: Pride Fragility
   PL: Podatność na Pychę
491. [Słowo kluczowe [IndigoTakeDamageUp] — opis] 한 턴 동안 오만 속성 스킬로 받는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=IndigoTakeDamageUp].desc
   limit: do 120 znaków
   EN: Take more damage from Pride skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Pycha rosną proporcjonalnie do wartości efektu (maks. 10)
492. [Słowo kluczowe [VioletTakeDamageUp] — nazwa] 질투 취약
   źródło: BattleKeywords.json :: dataList[id=VioletTakeDamageUp].name
   kontekst: identyfikator tagu w tekstach: `[VioletTakeDamageUp]`
   limit: do 40 znaków
   EN: Envy Fragility
   PL: Podatność na Zazdrość
493. [Słowo kluczowe [VioletTakeDamageUp] — opis] 한 턴 동안 질투 속성 스킬로 받는 피해가 수치에 비례하여 증가 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=VioletTakeDamageUp].desc
   limit: do 120 znaków
   EN: Take more damage from Envy skills based on the effect’s Count for one turn. (Max 10)
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Zazdrość rosną proporcjonalnie do wartości efektu (maks. 10)
494. [Słowo kluczowe [NailPersonality] — nazwa] 못
   źródło: BattleKeywords.json :: dataList[id=NailPersonality].name
   kontekst: identyfikator tagu w tekstach: `[NailPersonality]`
   limit: do 40 znaków
   EN: Nails
   PL: Gwoździe
495. [Słowo kluczowe [NailPersonality] — opis] 특수 출혈\n턴 시작 시 출혈 1을 주고, 출혈 횟수가 수치만큼 증가. 턴 종료 시 수치가 절반 감소 (소수점 버림)
   źródło: BattleKeywords.json :: dataList[id=NailPersonality].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Unique Bleed\nTurn Start: Gain 1 Bleed and increase the Bleed Count by this effect’s Count.\nTurn End: Halve the Count. (Rounded down)
   PL: Specjalne Krwawienie\nNa początku tury otrzymuje Krwawienie 1, a licznik Krwawienia rośnie o wartość efektu. Na koniec tury wartość spada o połowę (z zaokrągleniem w dół)
496. [Słowo kluczowe [AssemblePersonality] — nazwa] 광신
   źródło: BattleKeywords.json :: dataList[id=AssemblePersonality].name
   kontekst: identyfikator tagu w tekstach: `[AssemblePersonality]`
   (powtórzenie elementu 448 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
497. [Słowo kluczowe [AssemblePersonality] — opis] 이번 턴 동안 못이 부여된 대상 공격 시 최종 위력이 수치만큼 증가 (합 진행 시에도 적용됨)
   źródło: BattleKeywords.json :: dataList[id=AssemblePersonality].desc
   (powtórzenie elementu 449 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
498. [Słowo kluczowe [MarkOfHeresy] — nazwa] 주시
   źródło: BattleKeywords.json :: dataList[id=MarkOfHeresy].name
   kontekst: identyfikator tagu w tekstach: `[MarkOfHeresy]`
   limit: do 40 znaków
   EN: Gaze
   PL: Baczne Spojrzenie
499. [Słowo kluczowe [MarkOfHeresy] — opis] 한 턴동안 관통, 타격 속성 스킬로 받는 피해 20% 증가. 표적이 찍힌 적 처치 시 처치한 아군의 정신력이 10 회복되며, 해당 아군이 N사 광신도면 다음 턴에 광신 1을 얻음
   źródło: BattleKeywords.json :: dataList[id=MarkOfHeresy].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Take +20% damage from Pierce and Blunt skills for one turn.\nThe ally that defeats the marked unit heals 10 SP; if the ally is an 'N Corp. Fanatic', also apply 1 Fanatic next turn.
   PL: Na 1 turę obrażenia otrzymywane od umiejętności typu Przebicie i Uderzenie rosną o 20%. Sojusznik, który zabije oznaczonego wroga, odzyskuje 10 pkt Poczytalności; jeśli to Fanatyk N Corp., na następną turę zyskuje Fanatyzm 1
500. [Słowo kluczowe [HitResultUp] — nazwa] 타격 위력 증가
   źródło: BattleKeywords.json :: dataList[id=HitResultUp].name
   kontekst: identyfikator tagu w tekstach: `[HitResultUp]`
   limit: do 40 znaków
   EN: Blunt Power Up
   PL: Wzrost Mocy Uderzenia
501. [Słowo kluczowe [HitResultUp] — opis] 한 턴 동안 타격 속성 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=HitResultUp].desc
   limit: do 120 znaków
   EN: Blunt skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności typu Uderzenie rośnie o wartość efektu
502. [Słowo kluczowe [WeaknessAnalysis] — nazwa] 약점 분석
   źródło: BattleKeywords.json :: dataList[id=WeaknessAnalysis].name
   kontekst: identyfikator tagu w tekstach: `[WeaknessAnalysis]`
   limit: do 40 znaków
   EN: Weakness Analyzed
   PL: Analiza Słabości
503. [Słowo kluczowe [WeaknessAnalysis] — opis] 한 턴 동안 공격 유형 내성에서 '견딤', '보통' 내성 중 무작위 하나를 선택하여 약화[+0.2]시킴
   źródło: BattleKeywords.json :: dataList[id=WeaknessAnalysis].desc
   limit: do 140 znaków
   EN: A random “Endure” or “Normal” attack type resistance is weakened [+0.2 to damage multiplier] for one turn.
   PL: Na 1 turę osłabia [+0,2] losową odporność na typ ataku spośród ‘Wytrzymałość’ i ‘Norma’
504. [Słowo kluczowe [Cycle] — nazwa] 업보
   źródło: BattleKeywords.json :: dataList[id=Cycle].name
   kontekst: identyfikator tagu w tekstach: `[Cycle]`
   limit: do 40 znaków
   EN: Karma
   PL: Karma
505. [Słowo kluczowe [Cycle] — opis] 수치당 받는 피해량이 1% 증가한다. 턴 종료 시 수치가 108이 되면 사망한다.
   źródło: BattleKeywords.json :: dataList[id=Cycle].desc
   limit: do 120 znaków
   EN: Take +1% damage per Count. At the end of the turn, if at 108+ Count, the unit dies.
   PL: Otrzymywane obrażenia rosną o 1% za każdy punkt wartości. Gdy na koniec tury wartość osiągnie 108, jednostka umiera.
506. [Słowo kluczowe [Duress] — nazwa] 구속
   źródło: BattleKeywords.json :: dataList[id=Duress].name
   kontekst: identyfikator tagu w tekstach: `[Duress]`
   limit: do 40 znaków
   EN: Captivity
   PL: Niewola
507. [Słowo kluczowe [Duress] — opis] 3턴간 흐트러짐 상태가 되고 퇴각 관련 기능이 작동하지 않음\nkqe-1j-23이 흐트러짐 상태인 경우 해제됨
   źródło: BattleKeywords.json :: dataList[id=Duress].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Become Staggered for 3 turns; disable any Retreat-related abilities\nRemove this effect when kqe-1j-23 becomes Staggered
   PL: Na 3 tury wpada w stan przełamania, a funkcje związane z odwrotem nie działają\nEfekt znika, gdy kqe-1j-23 wpadnie w stan przełamania
508. [Słowo kluczowe [ShamrockResultUp] — nazwa] 탐식 위력 증가
   źródło: BattleKeywords.json :: dataList[id=ShamrockResultUp].name
   kontekst: identyfikator tagu w tekstach: `[ShamrockResultUp]`
   limit: do 40 znaków
   EN: Gluttony Power Up
   PL: Wzrost Mocy Obżarstwa
509. [Słowo kluczowe [ShamrockResultUp] — opis] 한 턴 동안 탐식 속성 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=ShamrockResultUp].desc
   limit: do 120 znaków
   EN: Gluttony Skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności typu Obżarstwo rośnie o wartość efektu
510. [Słowo kluczowe [VioletResultUp] — nazwa] 질투 위력 증가
   źródło: BattleKeywords.json :: dataList[id=VioletResultUp].name
   kontekst: identyfikator tagu w tekstach: `[VioletResultUp]`
   limit: do 40 znaków
   EN: Envy Power Up
   PL: Wzrost Mocy Zazdrości
511. [Słowo kluczowe [VioletResultUp] — opis] 한 턴 동안 질투 속성 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=VioletResultUp].desc
   limit: do 120 znaków
   EN: Envy skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności typu Zazdrość rośnie o wartość efektu
512. [Słowo kluczowe [CyclingKarma] — nazwa] 순환하는 업보
   źródło: BattleKeywords.json :: dataList[id=CyclingKarma].name
   kontekst: identyfikator tagu w tekstach: `[CyclingKarma]`
   limit: do 40 znaków
   EN: Cyclical Karma
   PL: Krążąca Karma
513. [Słowo kluczowe [CyclingKarma] — opis] 모든 캐릭터가 공격 적중 시마다 업보를 공격 대상에게 옮긴다. 아군이 살아있는동안에는 나는 비워내느니에게는 업보가 옮겨지지 않는다.
   źródło: BattleKeywords.json :: dataList[id=CyclingKarma].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: All units transfer their Karma to their targets after a successful attack.\nKarma is not transferred to My Form Empties as long as its allies are alive.
   PL: Każda postać przy każdym trafieniu przenosi swoją karmę na cel ataku. Dopóki żyją sojusznicy Mojej Postaci Się Opróżnia, karma nie przechodzi na nią.
514. [Słowo kluczowe [CyclingKarma] — podsumowanie] 합 승리 시 업보 이동
   źródło: BattleKeywords.json :: dataList[id=CyclingKarma].summary
   limit: do 120 znaków
   EN: Karma transferred on Clash win
   PL: Przeniesienie karmy po wygranym starciu
515. [Słowo kluczowe [Cromer_Ecstasy] — nazwa] 희열
   źródło: BattleKeywords.json :: dataList[id=Cromer_Ecstasy].name
   kontekst: identyfikator tagu w tekstach: `[Cromer_Ecstasy]`
   limit: do 40 znaków
   EN: Ecstatic
   PL: Ekstaza
516. [Słowo kluczowe [Cromer_Ecstasy] — opis] 입 부위의 모든 물리 내성이 취약으로 변경됨.
   źródło: BattleKeywords.json :: dataList[id=Cromer_Ecstasy].desc
   limit: do 120 znaków
   EN: All the Maw’s physical resistances change to ‘Fatal’.
   PL: Wszystkie odporności fizyczne paszczy zmieniają się na Podatność.
517. [Słowo kluczowe [Cromer_Madness] — nazwa] 순수
   źródło: BattleKeywords.json :: dataList[id=Cromer_Madness].name
   kontekst: identyfikator tagu w tekstach: `[Cromer_Madness]`
   limit: do 40 znaków
   EN: Purity
   PL: Czystość
518. [Słowo kluczowe [Cromer_Madness] — opis] 모든 부위가 속박 3, 피해량 증가 3을 얻고, 모든 물리 내성이 취약으로 변경됨.
   źródło: BattleKeywords.json :: dataList[id=Cromer_Madness].desc
   limit: do 120 znaków
   EN: All parts gain 3 Bind and 3 Damage Up, and their phys. resistances change to ‘Fatal’.
   PL: Wszystkie części zyskują Spętanie 3 i Wzrost Obrażeń 3, a wszystkie ich odporności fizyczne zmieniają się na Podatność.
519. [Słowo kluczowe [TakeHpHealReduce] — nazwa] 체력 회복 감소
   źródło: BattleKeywords.json :: dataList[id=TakeHpHealReduce].name
   kontekst: identyfikator tagu w tekstach: `[TakeHpHealReduce]`
   limit: do 40 znaków
   EN: HP Healing Down
   PL: Osłabienie Leczenia HP
520. [Słowo kluczowe [TakeHpHealReduce] — opis] 패시브, 스킬, 코인의 효과로 회복하는 체력이 수치에 비례하여 감소 (최대 5)
   źródło: BattleKeywords.json :: dataList[id=TakeHpHealReduce].desc
   limit: do 150 znaków
   EN: HP healed by Passives, Skill effects, or Coin effects decreases proportionally to the value of this effect. (Max 5)
   PL: Leczenie HP z efektów pasywek, umiejętności i monet maleje proporcjonalnie do wartości efektu (maks. 5)
521. [Słowo kluczowe [AttackLevelAdder] — nazwa] 공격 레벨+
   źródło: BattleKeywords.json :: dataList[id=AttackLevelAdder].name
   kontekst: identyfikator tagu w tekstach: `[AttackLevelAdder]`
   limit: do 40 znaków
   EN: Offense level+
   PL: Poziom Ataku+
522. [Słowo kluczowe [AttackLevelAdder] — opis] 한 턴 동안 공격 레벨이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=AttackLevelAdder].desc
   limit: do 120 znaków
   EN: Offense Level increases by the effect’s Count for one turn.
   PL: Na 1 turę poziom ataku rośnie o wartość efektu
523. [Słowo kluczowe [Thirst] — nazwa] 갈증
   źródło: BattleKeywords.json :: dataList[id=Thirst].name
   kontekst: identyfikator tagu w tekstach: `[Thirst]`
   limit: do 40 znaków
   EN: Appetite
   PL: Pragnienie
524. [Słowo kluczowe [Thirst] — opis] 즉흥 조리 패시브의 회복량이 수치에 비례하여 증가. 패시브 발동 시 전부 소모.
   źródło: BattleKeywords.json :: dataList[id=Thirst].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Increases the healing provided by the Passive [Rustle Up].\nSpent when the Passive activates.
   PL: Leczenie z pasywki [Improwizacja w kuchni] rośnie proporcjonalnie do wartości. Zużywane w całości po aktywacji pasywki.
525. [Słowo kluczowe [GainSinStockAdder] — nazwa] E.G.O 자원 획득량 +
   źródło: BattleKeywords.json :: dataList[id=GainSinStockAdder].name
   kontekst: identyfikator tagu w tekstach: `[GainSinStockAdder]`
   limit: do 40 znaków
   EN: E.G.O Resource Amp
   PL: Przyrost Zasobów E.G.O +
526. [Słowo kluczowe [GainSinStockAdder] — opis] 한 턴 동안 스킬 사용 시 획득하는 E.G.O 자원 수가 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=GainSinStockAdder].desc
   limit: do 130 znaków
   EN: Increases the amount of E.G.O resources earned from skills by the effect’s Count for one turn.
   PL: Na 1 turę liczba zasobów E.G.O zdobywanych przy użyciu umiejętności rośnie o wartość efektu
527. [Słowo kluczowe [Enrage] — nazwa] 광란
   źródło: BattleKeywords.json :: dataList[id=Enrage].name
   kontekst: identyfikator tagu w tekstach: `[Enrage]`
   limit: do 40 znaków
   EN: Frenzy
   PL: Furia
528. [Słowo kluczowe [Enrage] — opis] 이번 턴동안 공격 위력 증가 3, 취약 3을 얻고, 스킬 패턴이 변경됨. 피격 시 본능을 얻지 않음.
   źródło: BattleKeywords.json :: dataList[id=Enrage].desc
   limit: do 140 znaków
   EN: Gain 3 Attack Power Up and 3 Fragile this turn, and change behavior. Does not gain Instincts when attacked.
   PL: W tej turze zyskuje Wzrost Mocy Ataku 3 i Podatność 3 oraz zmienia wzorzec umiejętności. Po otrzymaniu trafienia nie zyskuje Instynktu.
529. [Słowo kluczowe [DimensionRift] — nazwa] 차원 균열
   źródło: BattleKeywords.json :: dataList[id=DimensionRift].name
   kontekst: identyfikator tagu w tekstach: `[DimensionRift]`
   limit: do 40 znaków
   EN: Dimensional Rift
   PL: Pęknięcie Wymiaru
530. [Słowo kluczowe [DimensionRift] — opis] 턴 종료 시 파열 횟수가 수치만큼 증가한 뒤 이 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=DimensionRift].desc
   limit: do 120 znaków
   EN: At the end of the turn, gain Rupture Count by this effect’s Stack. Then, remove this effect.
   PL: Na koniec tury licznik Rozerwania rośnie o wartość efektu, po czym efekt znika
531. [Słowo kluczowe [ShardOfUmbrella] — nazwa] 우산 파편
   źródło: BattleKeywords.json :: dataList[id=ShardOfUmbrella].name
   kontekst: identyfikator tagu w tekstach: `[ShardOfUmbrella]`
   limit: do 40 znaków
   EN: Umbrella Splinters
   PL: Odłamki Parasola
532. [Słowo kluczowe [ShardOfUmbrella] — opis] 턴 종료 시 수치당 5만큼 파열 얻음
   źródło: BattleKeywords.json :: dataList[id=ShardOfUmbrella].desc
   limit: do 120 znaków
   EN: Gain 5 Rupture per Count at turn end
   PL: Na koniec tury zyskuje 5 punktów Rozerwania za każdy punkt wartości
533. [Słowo kluczowe [ShardOfUmbrella] — podsumowanie] 턴 종료 시 수치당 5만큼 파열 얻음
   źródło: BattleKeywords.json :: dataList[id=ShardOfUmbrella].summary
   (powtórzenie elementu 532 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
534. [Słowo kluczowe [WrappedCurseTag] — nazwa] 얽혀온 저주 부적
   źródło: BattleKeywords.json :: dataList[id=WrappedCurseTag].name
   kontekst: identyfikator tagu w tekstach: `[WrappedCurseTag]`
   limit: do 40 znaków
   EN: Entangled Curse Talisman
   PL: Wplątany Talizman Klątwy
535. [Słowo kluczowe [WrappedCurseTag] — opis] 가하는 피해량 수치당 1% 증가\n수치가 9이상이라면, 턴 시작 시 공격 위력 감소 2 얻음
   źródło: BattleKeywords.json :: dataList[id=WrappedCurseTag].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Deal +1% damage per Stack\nAt 9+ Stack, gain 2 Attack Power Down at turn start
   PL: Za każdy punkt wartości zadawane obrażenia +1%\nPrzy wartości 9 lub więcej na początku tury zyskuje Spadek Mocy Ataku 2
536. [Słowo kluczowe [WrappedCurseTag] — podsumowanie] 가하는 피해량 수치당 1%, 9이상이라면, 턴 시작 시 공격 위력 감소 2 얻음
   źródło: BattleKeywords.json :: dataList[id=WrappedCurseTag].summary
   limit: do 120 znaków
   EN: Deal +1% damage per Stack; at 9+ Stack, gain 2 Attack Power Down at turn start
   PL: Obrażenia +1% za punkt wartości; przy 9 lub więcej na początku tury Spadek Mocy Ataku 2
537. [Słowo kluczowe [ReattachedCurseTag] — nazwa] 다시 붙여진 저주 부적
   źródło: BattleKeywords.json :: dataList[id=ReattachedCurseTag].name
   kontekst: identyfikator tagu w tekstach: `[ReattachedCurseTag]`
   limit: do 40 znaków
   EN: Reattached Curse Talisman
   PL: Ponownie Przyklejony Talizman Klątwy
538. [Słowo kluczowe [ReattachedCurseTag] — opis] 수치가 9이상이라면, 턴 시작 시 속박 5 얻음.\n12이상이라면, 턴 시작 시 공격 위력 감소 5 얻음.
   źródło: BattleKeywords.json :: dataList[id=ReattachedCurseTag].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At 9+, gain 5 Bind at the start of the turn.\nAt 12+, gain 5 Attack Power Down at the start of the turn.
   PL: Przy wartości 9 lub więcej na początku tury zyskuje Spętanie 5.\nPrzy 12 lub więcej na początku tury zyskuje Spadek Mocy Ataku 5.
539. [Słowo kluczowe [ReattachedCurseTag] — podsumowanie] 수치가 9이상이라면, 턴 시작 시 속박 5 얻음.\n12이상이라면, 턴 시작 시 공격 위력 감소 5 얻음.
   źródło: BattleKeywords.json :: dataList[id=ReattachedCurseTag].summary
   (powtórzenie elementu 538 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
540. [Słowo kluczowe [ElectricStorage] — nazwa] 축전
   źródło: BattleKeywords.json :: dataList[id=ElectricStorage].name
   kontekst: identyfikator tagu w tekstach: `[ElectricStorage]`
   limit: do 40 znaków
   EN: Capacitor
   PL: Kumulacja Prądu
541. [Słowo kluczowe [ElectricStorage] — opis] 몸에 전류가 쌓이는 것 같다.
   źródło: BattleKeywords.json :: dataList[id=ElectricStorage].desc
   limit: do 120 znaków
   EN: It seems to be storing electricity in its body.
   PL: W ciele zdaje się gromadzić prąd.
542. [Słowo kluczowe [ElectricStorage] — podsumowanie] 표시용
   źródło: BattleKeywords.json :: dataList[id=ElectricStorage].summary
   limit: do 120 znaków
   EN: 표시용
   PL: Do wyświetlania
543. [Słowo kluczowe [SelfCharge] — nazwa] 자가 충전
   źródło: BattleKeywords.json :: dataList[id=SelfCharge].name
   kontekst: identyfikator tagu w tekstach: `[SelfCharge]`
   limit: do 40 znaków
   EN: Self-charge
   PL: Samoładowanie
544. [Słowo kluczowe [SelfCharge] — opis] 몸 주변으로 전류가 흐르는 것 같다.\n죽음을 맞이한 후 자가 충전이 남아있다면 전부 소모하기 전까지 체력 1로 고정. (최대 20)
   źródło: BattleKeywords.json :: dataList[id=SelfCharge].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Electric currents seem to flow around its body.\nAfter the unit faces death, as long as it has Self-charge, its HP is fixed at 1 until it is fully consumed. (Max 20)
   PL: Wokół ciała zdaje się płynąć prąd.\nPo śmiertelnym ciosie, jeśli zostało Samoładowanie, HP pozostaje równe 1, aż zostanie ono w całości zużyte. (Maks. 20)
545. [Słowo kluczowe [SelfCharge] — podsumowanie] 표시용
   źródło: BattleKeywords.json :: dataList[id=SelfCharge].summary
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
546. [Słowo kluczowe [Exalted] — nazwa] 고양
   źródło: BattleKeywords.json :: dataList[id=Exalted].name
   kontekst: identyfikator tagu w tekstach: `[Exalted]`
   limit: do 40 znaków
   EN: Morale Boost
   PL: Podniesienie Morale
547. [Słowo kluczowe [Exalted] — opis] 매 턴마다 피해량 증가를 수치만큼 얻음 (최대 5)\n취기가 있을 때, 얻을 수 없음.
   źródło: BattleKeywords.json :: dataList[id=Exalted].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Gain Damage Up by the the effect's Count every turn (Max 5)\nCannot gain the status while Tipsy
   PL: W każdej turze zyskuje Wzrost Obrażeń równy wartości (maks. 5)\nNie można zyskać przy efekcie Upojenie.
548. [Słowo kluczowe [Exalted] — podsumowanie] 매 턴마다 피해량 증가를 수치만큼 얻음 취기가 있을 때, 얻을 수 없음.
   źródło: BattleKeywords.json :: dataList[id=Exalted].summary
   limit: do 120 znaków
   EN: Gain Damage Up by the effect's Count every turn; Cannot gain the status while Tipsy
   PL: Co turę Wzrost Obrażeń równy wartości. Nie można zyskać przy Upojeniu.
549. [Słowo kluczowe [Tipsiness] — nazwa] 취기
   źródło: BattleKeywords.json :: dataList[id=Tipsiness].name
   kontekst: identyfikator tagu w tekstach: `[Tipsiness]`
   limit: do 40 znaków
   EN: Tipsy
   PL: Upojenie
550. [Słowo kluczowe [Tipsiness] — opis] 합 위력이 수치만큼 감소 (최대 5)
   źródło: BattleKeywords.json :: dataList[id=Tipsiness].desc
   limit: do 120 znaków
   EN: Lose Clash Power equal to Stack (max 5)
   PL: Siła starcia maleje o wartość efektu (maks. 5)
551. [Słowo kluczowe [Tipsiness] — podsumowanie] 합 위력이 수치만큼 감소
   źródło: BattleKeywords.json :: dataList[id=Tipsiness].summary
   limit: do 120 znaków
   EN: Lose Clash Power equal to Stack
   PL: Siła starcia maleje o wartość efektu
552. [Słowo kluczowe [Predation] — nazwa] 포식
   źródło: BattleKeywords.json :: dataList[id=Predation].name
   kontekst: identyfikator tagu w tekstach: `[Predation]`
   limit: do 40 znaków
   EN: Predation
   PL: Pożeranie
553. [Słowo kluczowe [Predation] — opis] 강력한 기술을 사용하는 것 같다.
   źródło: BattleKeywords.json :: dataList[id=Predation].desc
   limit: do 120 znaków
   EN: It seems to be preparing a powerful move.
   PL: Zdaje się szykować potężną technikę.
554. [Słowo kluczowe [Predation] — podsumowanie] 표시용
   źródło: BattleKeywords.json :: dataList[id=Predation].summary
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
555. [Słowo kluczowe [ATL_EndureCombustion] — nazwa] 화상 저항
   źródło: BattleKeywords.json :: dataList[id=ATL_EndureCombustion].name
   kontekst: identyfikator tagu w tekstach: `[ATL_EndureCombustion]`
   limit: do 40 znaków
   EN: Burn Resistance
   PL: Odporność na Oparzenie
556. [Słowo kluczowe [ATL_EndureCombustion] — opis] 화상에 피해를 입을 때, 수치당 10%만큼 피해량 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=ATL_EndureCombustion].desc
   limit: do 120 znaków
   EN: When taking damage from Burn, reduce the damage by 10% per Count (Max 10)
   PL: Przy otrzymywaniu obrażeń od Oparzenia obrażenia maleją o 10% za każdy punkt wartości (maks. 10)
557. [Słowo kluczowe [ATL_EndureCombustion] — podsumowanie] 화상에 피해를 입을 때, 수치당 10%만큼 감소한 피해를 입는다.
   źródło: BattleKeywords.json :: dataList[id=ATL_EndureCombustion].summary
   limit: do 120 znaków
   EN: When taking damage from Burn, take 10% less damage per Count
   PL: Obrażenia od Oparzenia mniejsze o 10% za każdy punkt wartości.
558. [Słowo kluczowe [Resonate] — nazwa] 공진
   źródło: BattleKeywords.json :: dataList[id=Resonate].name
   kontekst: identyfikator tagu w tekstach: `[Resonate]`
   limit: do 40 znaków
   EN: Resonant
   PL: Współdrganie
559. [Słowo kluczowe [Resonate] — opis] 대상에게 진동 폭발 또는 흐트러짐 손상을 줄 때, 추가로 고정 피해량을 수치당 3만큼 입힘. 흐트러짐 손상을 수치당 3%만큼 입힘.
   źródło: BattleKeywords.json :: dataList[id=Resonate].desc
   limit: do 180 znaków
   EN: When triggering Tremor Burst or raising Stagger Threshold, deal 3 fixed damage per Count and further raise stagger threshold by 3% per Count
   PL: Przy wywoływaniu Wybuchu Drżenia lub zadawaniu obrażeń przełamania celowi zadaje dodatkowo 3 pkt stałych obrażeń za każdy punkt wartości. Zadaje o 3% więcej obrażeń przełamania za punkt wartości.
560. [Słowo kluczowe [Resonate] — podsumowanie] 진동 폭발 혹은 흐트러짐 손상을 줄 때, 피해량과 흐트러짐 손상을 추가로 줌.
   źródło: BattleKeywords.json :: dataList[id=Resonate].summary
   limit: do 140 znaków
   EN: When triggering Tremor Burst or raising Stagger Thresholds, deal damage and raise Stagger Threshold further
   PL: Przy Wybuchu Drżenia lub obrażeniach przełamania zadaje dodatkowe obrażenia i obrażenia przełamania.
561. [Słowo kluczowe [VibrationAssimilation] — nazwa] 진동 동화
   źródło: BattleKeywords.json :: dataList[id=VibrationAssimilation].name
   kontekst: identyfikator tagu w tekstach: `[VibrationAssimilation]`
   limit: do 40 znaków
   EN: Tremor Sync
   PL: Asymilacja Drżenia
562. [Słowo kluczowe [VibrationAssimilation] — opis] 대상이 가지고 있는 진동 5마다, 대상의 합 위력 -1
   źródło: BattleKeywords.json :: dataList[id=VibrationAssimilation].desc
   limit: do 120 znaków
   EN: In a clash, the opponent has -1 Clash Power for every 5 Tremor they have
   PL: Za każde 5 punktów Drżenia celu siła starcia celu -1
563. [Słowo kluczowe [VibrationAssimilation] — podsumowanie] 대상이 가지고 있는 진동 5마다, 대상의 합 위력 -1
   źródło: BattleKeywords.json :: dataList[id=VibrationAssimilation].summary
   (powtórzenie elementu 562 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
564. [Słowo kluczowe [CollapseAmpoule] — nazwa] 붕괴 앰플
   źródło: BattleKeywords.json :: dataList[id=CollapseAmpoule].name
   kontekst: identyfikator tagu w tekstach: `[CollapseAmpoule]`
   limit: do 40 znaków
   EN: Decay Ampule
   PL: Ampułki Rozpadu
565. [Słowo kluczowe [CollapseAmpoule] — opis] 최대 체력의 수치당 2%만큼 피해 입힘.
   źródło: BattleKeywords.json :: dataList[id=CollapseAmpoule].desc
   limit: do 120 znaków
   EN: Take damage by 2% of Max HP per Count
   PL: Otrzymuje obrażenia równe 2% maks. HP za każdy punkt wartości.
566. [Słowo kluczowe [CollapseAmpoule] — podsumowanie] 최대 체력의 수치당 2%만큼 피해 입힘.
   źródło: BattleKeywords.json :: dataList[id=CollapseAmpoule].summary
   (powtórzenie elementu 565 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
567. [Słowo kluczowe [InterlockingTime] — nazwa] 맞물리는 시간
   źródło: BattleKeywords.json :: dataList[id=InterlockingTime].name
   kontekst: identyfikator tagu w tekstach: `[InterlockingTime]`
   limit: do 40 znaków
   EN: Interlocking Time
   PL: Zazębiający się Czas
568. [Słowo kluczowe [InterlockingTime] — opis] 최종 피해의 30%만큼 감소 및 저장. 수치가 3이 되면, 쌓인 피해량의 1.5배만큼 고정 피해를 입음.
   źródło: BattleKeywords.json :: dataList[id=InterlockingTime].desc
   limit: do 150 znaków
   EN: Reduce final damage by 30% and store it. At 3 Stacks, take fixed damage equal to 1.5 times the accumulated damage
   PL: Końcowe obrażenia maleją o 30%, a ta część zostaje zmagazynowana. Gdy wartość wyniesie 3, otrzymuje stałe obrażenia równe 1,5 x nagromadzone obrażenia.
569. [Słowo kluczowe [InterlockingTime] — podsumowanie] 최종 피해의 30%만큼 감소 및 저장. 수치가 3이 되면, 쌓인 피해량의 1.5배만큼 고정 피해를 입음.
   źródło: BattleKeywords.json :: dataList[id=InterlockingTime].summary
   (powtórzenie elementu 568 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
570. [Słowo kluczowe [TimeRental] — nazwa] 심상 속 시간 대여
   źródło: BattleKeywords.json :: dataList[id=TimeRental].name
   kontekst: identyfikator tagu w tekstach: `[TimeRental]`
   limit: do 40 znaków
   EN: Borrowed Time of the Fathoms
   PL: Pożyczony Czas z Wyobrażeń
571. [Słowo kluczowe [TimeRental] — opis] 턴 종료 시 신속 3, 피해량 증가 2 얻음. 턴 종료 시 수치가 1 남았다면, 다음 턴에 속박 4, 공격 위력 감소 1 얻음
   źródło: BattleKeywords.json :: dataList[id=TimeRental].desc
   limit: do 160 znaków
   EN: At the end of the turn, gain 3 Haste and 2 Damage Up; If only 1 Stack remains, gain 4 Bind and 1 Attack Power Down next turn
   PL: Na koniec tury zyskuje Przyspieszenie 3 i Wzrost Obrażeń 2. Jeśli na koniec tury została 1 wartość, w następnej turze zyskuje Spętanie 4 i Spadek Mocy Ataku 1
572. [Słowo kluczowe [TimeRental] — podsumowanie] 턴 종료 시 신속 3, 피해량 증가 2 얻음. 턴 종료 시 수치가 1 남았다면, 다음 턴에 속박 4, 공격 위력 감소 1 얻음
   źródło: BattleKeywords.json :: dataList[id=TimeRental].summary
   (powtórzenie elementu 571 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
573. [Słowo kluczowe [ATL_EndureLaceration] — nazwa] 출혈 저항
   źródło: BattleKeywords.json :: dataList[id=ATL_EndureLaceration].name
   kontekst: identyfikator tagu w tekstach: `[ATL_EndureLaceration]`
   limit: do 40 znaków
   EN: Bleed Resistance
   PL: Odporność na Krwawienie
574. [Słowo kluczowe [ATL_EndureLaceration] — opis] 출혈에 피해를 입을 때, 수치당 10%만큼 피해량 감소 (최대 10)
   źródło: BattleKeywords.json :: dataList[id=ATL_EndureLaceration].desc
   limit: do 120 znaków
   EN: When taking damage from Bleed, reduce the damage by 10% per Count (Max 10)
   PL: Przy otrzymywaniu obrażeń od Krwawienia obrażenia maleją o 10% za każdy punkt wartości (maks. 10)
575. [Słowo kluczowe [ATL_EndureLaceration] — podsumowanie] 출혈에 피해를 입을 때, 수치당 10%만큼 감소한 피해를 입는다.
   źródło: BattleKeywords.json :: dataList[id=ATL_EndureLaceration].summary
   limit: do 120 znaków
   EN: When taking damage from Bleed, take 10% less damage per Count
   PL: Obrażenia od Krwawienia mniejsze o 10% za każdy punkt wartości.
576. [Słowo kluczowe [Bull_Sadness] — nazwa] 해소되지 않은 슬픔
   źródło: BattleKeywords.json :: dataList[id=Bull_Sadness].name
   kontekst: identyfikator tagu w tekstach: `[Bull_Sadness]`
   limit: do 40 znaków
   EN: Unresolved Sorrow
   PL: Niewygasły Smutek
577. [Słowo kluczowe [Bull_Sadness] — opis] 턴 시작 시 수치만큼 공격 위력 감소를 얻음\n턴 종료 시 수치가 3 이상이면, 팽창하는 슬픔 으로 교체됨
   źródło: BattleKeywords.json :: dataList[id=Bull_Sadness].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the turn, gain Attack Power Down by the Count.\nAt the end of the turn, if this effect is at 3+ Count, changes to Expanding Sorrow
   PL: Na początku tury zyskuje Spadek Mocy Ataku równy wartości\nJeśli na koniec tury wartość wynosi 3 lub więcej, zmienia się we Wzbierający Smutek
578. [Słowo kluczowe [Bull_BuzzingEmotion] — nazwa] 울렁이는 감정
   źródło: BattleKeywords.json :: dataList[id=Bull_BuzzingEmotion].name
   kontekst: identyfikator tagu w tekstach: `[Bull_BuzzingEmotion]`
   limit: do 40 znaków
   EN: Wavering Emotions
   PL: Wzburzone Emocje
579. [Słowo kluczowe [Bull_BuzzingEmotion] — opis] 턴 시작 시 공격 위력 감소, 마비, 속박 중 무작위로 수치만큼 얻고 소멸
   źródło: BattleKeywords.json :: dataList[id=Bull_BuzzingEmotion].desc
   limit: do 150 znaków
   EN: Turn Start: Randomly gain Attack Power Down, Paralyze, or Bind by this effect's Count, then remove this effect
   PL: Na początku tury zyskuje losowo Spadek Mocy Ataku, Paraliż albo Spętanie równe wartości, po czym efekt znika
580. [Słowo kluczowe [Bull_BuzzingEmotion] — podsumowanie] 턴 시작 시 공격 위력 감소, 마비, 속박 중 무작위로 수치만큼 얻고 소멸
   źródło: BattleKeywords.json :: dataList[id=Bull_BuzzingEmotion].summary
   (powtórzenie elementu 579 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
581. [Słowo kluczowe [Scared] — nazwa] 두려움
   źródło: BattleKeywords.json :: dataList[id=Scared].name
   kontekst: identyfikator tagu w tekstach: `[Scared]`
   limit: do 40 znaków
   EN: Fear
   PL: Strach
582. [Słowo kluczowe [Scared] — opis] 정신력이 -20이하일 때, 턴 종료 시 다음 턴에 보호 1 얻음.
   źródło: BattleKeywords.json :: dataList[id=Scared].desc
   limit: do 120 znaków
   EN: Turn End: At -20 SP or lower, gain 1 Protection next turn.
   PL: Na koniec tury, jeśli Poczytalność wynosi -20 lub mniej, zyskuje Ochronę 1 na następną turę.
583. [Słowo kluczowe [Scared] — podsumowanie] 정신력이 -20이하일 때, 턴 종료 시 다음 턴에 보호 1 얻음.
   źródło: BattleKeywords.json :: dataList[id=Scared].summary
   (powtórzenie elementu 582 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
584. [Słowo kluczowe [Stressed] — nazwa] 스트레스
   źródło: BattleKeywords.json :: dataList[id=Stressed].name
   kontekst: identyfikator tagu w tekstach: `[Stressed]`
   limit: do 40 znaków
   EN: Stressed
   PL: Stres
585. [Słowo kluczowe [Stressed] — opis] 정신력이 -25이하일 때, 턴 종료 시 다음 턴에 수비 위력 증가 1 얻음.
   źródło: BattleKeywords.json :: dataList[id=Stressed].desc
   limit: do 120 znaków
   EN: Turn End: At -25 SP or lower, gain 1 Defense Power Up next turn
   PL: Na koniec tury, jeśli Poczytalność wynosi -25 lub mniej, zyskuje Wzrost Mocy Obrony 1 na następną turę.
586. [Słowo kluczowe [Stressed] — podsumowanie] 정신력이 -25이하일 때, 턴 종료 시 다음 턴에 수비 위력 증가 1 얻음.
   źródło: BattleKeywords.json :: dataList[id=Stressed].summary
   (powtórzenie elementu 585 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
587. [Słowo kluczowe [Nervous] — nazwa] 초조함
   źródło: BattleKeywords.json :: dataList[id=Nervous].name
   kontekst: identyfikator tagu w tekstach: `[Nervous]`
   limit: do 40 znaków
   EN: Nervous
   PL: Niepokój
588. [Słowo kluczowe [Nervous] — opis] 정신력이 -15이하일 때, 턴 종료 시 다음 턴에 방어 레벨 증가 5 얻음.
   źródło: BattleKeywords.json :: dataList[id=Nervous].desc
   limit: do 120 znaków
   EN: Turn End: At -15 SP or lower, gain 5 Defense Level Up next turn
   PL: Na koniec tury, jeśli Poczytalność wynosi -15 lub mniej, zyskuje Wzrost Poziomu Obrony 5 na następną turę.
589. [Słowo kluczowe [Nervous] — podsumowanie] 정신력이 -15이하일 때, 턴 종료 시 다음 턴에 방어 레벨 증가 5 얻음.
   źródło: BattleKeywords.json :: dataList[id=Nervous].summary
   (powtórzenie elementu 588 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
590. [Słowo kluczowe [ATL_Agility] — nazwa] 더 빠르게!
   źródło: BattleKeywords.json :: dataList[id=ATL_Agility].name
   kontekst: identyfikator tagu w tekstach: `[ATL_Agility]`
   limit: do 40 znaków
   EN: Faster!
   PL: Jeszcze szybciej!
591. [Słowo kluczowe [ATL_Agility] — opis] 신속 2 얻음
   źródło: BattleKeywords.json :: dataList[id=ATL_Agility].desc
   limit: do 120 znaków
   EN: Gain 2 Haste
   PL: Zyskuje Przyspieszenie 2
592. [Słowo kluczowe [ATL_Agility] — podsumowanie] 표시용
   źródło: BattleKeywords.json :: dataList[id=ATL_Agility].summary
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
593. [Słowo kluczowe [ATL_Breath] — nazwa] 더 정확하게!
   źródło: BattleKeywords.json :: dataList[id=ATL_Breath].name
   kontekst: identyfikator tagu w tekstach: `[ATL_Breath]`
   limit: do 40 znaków
   EN: Aim True!
   PL: Jeszcze celniej!
594. [Słowo kluczowe [ATL_Breath] — opis] 호흡 3 얻음
   źródło: BattleKeywords.json :: dataList[id=ATL_Breath].desc
   limit: do 120 znaków
   EN: Gain 3 Poise
   PL: Zyskuje Oddech 3
595. [Słowo kluczowe [ATL_Breath] — podsumowanie] 표시용
   źródło: BattleKeywords.json :: dataList[id=ATL_Breath].summary
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
596. [Słowo kluczowe [ATL_Target] — nazwa] 저 놈 잡아!
   źródło: BattleKeywords.json :: dataList[id=ATL_Target].name
   kontekst: identyfikator tagu w tekstach: `[ATL_Target]`
   limit: do 40 znaków
   EN: Get 'Em!
   PL: Brać go!
597. [Słowo kluczowe [ATL_Target] — opis] 한 명의 적을 동시 공격합니다.
   źródło: BattleKeywords.json :: dataList[id=ATL_Target].desc
   limit: do 120 znaków
   EN: Simultaneously attacks one unit.
   PL: Atakują jednocześnie jednego wroga.
598. [Słowo kluczowe [ATL_Target] — podsumowanie] 표시용
   źródło: BattleKeywords.json :: dataList[id=ATL_Target].summary
   (powtórzenie elementu 542 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
599. [Słowo kluczowe [Bull_FadedHeat] — nazwa] 잠시 사그라든 열기
   źródło: BattleKeywords.json :: dataList[id=Bull_FadedHeat].name
   kontekst: identyfikator tagu w tekstach: `[Bull_FadedHeat]`
   limit: do 40 znaków
   EN: Momentary Cool
   PL: Chwilowo Przygasły Żar
600. [Słowo kluczowe [Bull_FadedHeat] — opis] 본체와 몸통 부위의 최대 체력 -50%
   źródło: BattleKeywords.json :: dataList[id=Bull_FadedHeat].desc
   limit: do 120 znaków
   EN: Core and body lose 50% Max HP
   PL: Maks. HP części Korpus i Tułów -50%
601. [Słowo kluczowe [Bull_Fever] — nazwa] 흥분
   źródło: BattleKeywords.json :: dataList[id=Bull_Fever].name
   kontekst: identyfikator tagu w tekstach: `[Bull_Fever]`
   limit: do 40 znaków
   EN: Fever
   PL: Podniecenie
602. [Słowo kluczowe [Bull_Fever] — opis] 가하는 피해량 수치x10%만큼 증가.\n턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=Bull_Fever].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Deal +10% damage per Count\nReduced by 1 at turn end
   PL: Zadawane obrażenia rosną o (wartość x 10)%.\nNa koniec tury maleje o 1
603. [Słowo kluczowe [Bull_ReinforcedSadness] — nazwa] 팽창하는 슬픔
   źródło: BattleKeywords.json :: dataList[id=Bull_ReinforcedSadness].name
   kontekst: identyfikator tagu w tekstach: `[Bull_ReinforcedSadness]`
   limit: do 40 znaków
   EN: Expanding Sorrow
   PL: Wzbierający Smutek
604. [Słowo kluczowe [Bull_ReinforcedSadness] — opis] 스킬 패턴이 변경됨.
   źródło: BattleKeywords.json :: dataList[id=Bull_ReinforcedSadness].desc
   limit: do 120 znaków
   EN: Changes behavior.
   PL: Zmienia się schemat umiejętności.
605. [Słowo kluczowe [Bull_ReinforcedSadness] — podsumowanie] 스킬 패턴이 변경됨.
   źródło: BattleKeywords.json :: dataList[id=Bull_ReinforcedSadness].summary
   (powtórzenie elementu 604 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
606. [Słowo kluczowe [Crazy_LowMorale] — nazwa] 광인
   źródło: BattleKeywords.json :: dataList[id=Crazy_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Crazy_LowMorale]`
   limit: do 40 znaków
   EN: Maddened
   PL: Szaleniec
607. [Słowo kluczowe [Crazy_LowMorale] — opis] - 사기 저하\n- 첫 사기저하일 때, 피아식별 불가상태
   źródło: BattleKeywords.json :: dataList[id=Crazy_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- When at low morale for the first time, targets units indiscriminately
   PL: - Niskie morale\n- Przy pierwszym niskim morale: stan ataku na oślep
608. [Słowo kluczowe [Crazy_Panic] — nazwa] 광인
   źródło: BattleKeywords.json :: dataList[id=Crazy_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Crazy_Panic]`
   (powtórzenie elementu 606 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
609. [Słowo kluczowe [Crazy_Panic] — opis] - 패닉\n- 피아식별 불가상태, 합 위력 +1, 피해량 증가 2 얻음
   źródło: BattleKeywords.json :: dataList[id=Crazy_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Targets indiscriminately; Clash Power +1, and gain 2 Damage Up
   PL: - Panika\n- Stan ataku na oślep, siła starcia +1, zyskuje Wzrost Obrażeń 2
610. [Słowo kluczowe [Suicide_LowMorale] — nazwa] 자살
   źródło: BattleKeywords.json :: dataList[id=Suicide_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Suicide_LowMorale]`
   limit: do 40 znaków
   EN: Suicidal
   PL: Samobójstwo
611. [Słowo kluczowe [Suicide_LowMorale] — opis] - 사기 저하\n- 첫 사기저하 상태였을 때, 행동 불가 상태.
   źródło: BattleKeywords.json :: dataList[id=Suicide_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- When at low morale for the first time, become unable to act
   PL: - Niskie morale\n- Przy pierwszym stanie niskiego morale: unieruchomienie.
612. [Słowo kluczowe [Suicide_Panic] — nazwa] 자살
   źródło: BattleKeywords.json :: dataList[id=Suicide_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Suicide_Panic]`
   (powtórzenie elementu 610 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
613. [Słowo kluczowe [Suicide_Panic] — opis] - 패닉\n- 3턴 간 행동불가 상태. 턴 시작 시 죽음. 모든 아군 고정 정신력 -10
   źródło: BattleKeywords.json :: dataList[id=Suicide_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Cannot act for 3 turns. Unit dies at turn start; all its allies lose 10 SP
   PL: - Panika\n- Unieruchomienie na 3 tury. Na początku tury umiera. Wszyscy sojusznicy: -10 Poczytalności (stałe)
614. [Słowo kluczowe [Prowl_LowMorale] — nazwa] 배회
   źródło: BattleKeywords.json :: dataList[id=Prowl_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Prowl_LowMorale]`
   limit: do 40 znaków
   EN: Wandering
   PL: Włóczęga
615. [Słowo kluczowe [Prowl_LowMorale] — opis] - 사기 저하\n- 턴 종료 시 아군에게 정신력 2 피해
   źródło: BattleKeywords.json :: dataList[id=Prowl_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Turn End: Deal 2 SP damage to allies
   PL: - Niskie morale\n- Na koniec tury zadaje sojusznikom 2 pkt obrażeń Poczytalności
616. [Słowo kluczowe [Prowl_Panic] — nazwa] 배회
   źródło: BattleKeywords.json :: dataList[id=Prowl_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Prowl_Panic]`
   (powtórzenie elementu 614 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
617. [Słowo kluczowe [Prowl_Panic] — opis] - 패닉\n- 3턴 간 턴 종료 시 아군에게 정신력 5 피해. 3턴 종료 시 도주
   źródło: BattleKeywords.json :: dataList[id=Prowl_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Turn End: Deal 5 SP damage to allies. Flees from battle after 3 turns have passed
   PL: - Panika\n- Przez 3 tury na koniec tury zadaje sojusznikom 5 pkt obrażeń Poczytalności. Po 3. turze ucieka
618. [Słowo kluczowe [Blue_LowMorale] — nazwa] 우울
   źródło: BattleKeywords.json :: dataList[id=Blue_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Blue_LowMorale]`
   limit: do 40 znaków
   EN: Dejection
   PL: Przygnębienie
619. [Słowo kluczowe [Blue_LowMorale] — opis] - 사기 저하\n- 합 중 코인이 한 번이라도 뒷면이라면, 해당 합 동안 대상의 합 위력 -1
   źródło: BattleKeywords.json :: dataList[id=Blue_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- In a clash, if any Coin lands tails, Clash Power -1 for the clash
   PL: - Niskie morale\n- Jeśli w starciu choć raz wypadnie reszka, siła starcia celu -1 w tym starciu
620. [Słowo kluczowe [Blue_Panic] — nazwa] 우울
   źródło: BattleKeywords.json :: dataList[id=Blue_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Blue_Panic]`
   (powtórzenie elementu 618 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
621. [Słowo kluczowe [Blue_Panic] — opis] - 패닉\n- 합 중 코인이 한 번이라도 뒷면이라면, 해당 합 동안 대상의 합 위력 -3
   źródło: BattleKeywords.json :: dataList[id=Blue_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- In a clash, if any Coin lands tails, Clash Power -3 for the clash
   PL: - Panika\n- Jeśli w starciu choć raz wypadnie reszka, siła starcia celu -3 w tym starciu
622. [Słowo kluczowe [DongbaekGrow] — nazwa] 성장
   źródło: BattleKeywords.json :: dataList[id=DongbaekGrow].name
   kontekst: identyfikator tagu w tekstach: `[DongbaekGrow]`
   limit: do 40 znaków
   EN: Growing
   PL: Wzrost
623. [Słowo kluczowe [DongbaekGrow] — opis] 턴 종료 시 수치가 1 증가하고, 수치에 비례하여 최대 체력이 증가한다. (최대 3)
   źródło: BattleKeywords.json :: dataList[id=DongbaekGrow].desc
   limit: do 120 znaków
   EN: At the end of the turn, add +1 Count, and gain Max HP proportional to the Count. (Max 3)
   PL: Na koniec tury wartość rośnie o 1, a maks. HP rośnie proporcjonalnie do wartości. (Maks. 3)
624. [Słowo kluczowe [DongbaekGrow] — podsumowanie] 턴 종료 시 수치가 1 증가하고, 수치에 비례하여 최대 체력이 증가한다. (최대 3)
   źródło: BattleKeywords.json :: dataList[id=DongbaekGrow].summary
   (powtórzenie elementu 623 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
625. [Słowo kluczowe [DongbaekFlorescence] — nazwa] 개화
   źródło: BattleKeywords.json :: dataList[id=DongbaekFlorescence].name
   kontekst: identyfikator tagu w tekstach: `[DongbaekFlorescence]`
   limit: do 40 znaków
   EN: Blooming
   PL: Rozkwit
626. [Słowo kluczowe [DongbaekFlorescence] — opis] 턴 종료 시 수치가 5 이상이면, 최대 체력의 (수치)%만큼 나태 속성 피해를 받고 만개 상태가 됨\n수치가 5 미만이면, (수치x5)만큼 정신력 피해를 받고, 수치가 1 감소함
   źródło: BattleKeywords.json :: dataList[id=DongbaekFlorescence].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: At 5+ Count, take Sloth damage by (Count)% of Max HP, and become Fully Bloomed\nAt less than 5 Count, lose (Count * 5) SP, then reduce Count by 1
   PL: Koniec tury, wartość 5+: obrażenia od Lenistwa równe (wartość)% maks. HP i Pełen Rozkwit\nWartość poniżej 5: (wartość x 5) obrażeń Poczytalności, wartość -1
627. [Słowo kluczowe [DongbaekFullBloom] — nazwa] 만개
   źródło: BattleKeywords.json :: dataList[id=DongbaekFullBloom].name
   kontekst: identyfikator tagu w tekstach: `[DongbaekFullBloom]`
   limit: do 40 znaków
   EN: Fully Bloomed
   PL: Pełen Rozkwit
628. [Słowo kluczowe [DongbaekFullBloom] — opis] 행동 불가\n턴 종료 시 정신력 -20. 정신력이 -45가 된 경우 정신력을 최대로 회복하고, 다음 턴에 아찔한 정신 상태가 됨\n2턴 동안 해제되지 않으면, 턴 종료 시 상태 해제
   źródło: BattleKeywords.json :: dataList[id=DongbaekFullBloom].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Cannot act\nAt the end of the turn, lose 20 SP; if SP reaches -45, fully heal SP, then gain 'Dazzled Mind' next turn.\nIf this effect isn't removed for 2 turns, remove it at the end of the turn.
   PL: Unieruchomienie\nNa koniec tury Poczytalność -20. Gdy Poczytalność spadnie do -45, odzyskuje ją do maksimum, a w następnej turze wchodzi w stan Zamroczony Umysł\nJeśli nie zostanie usunięty przez 2 tury, znika na koniec tury
629. [Słowo kluczowe [DongbaekFascination] — nazwa] 아찔한 정신
   źródło: BattleKeywords.json :: dataList[id=DongbaekFascination].name
   kontekst: identyfikator tagu w tekstach: `[DongbaekFascination]`
   limit: do 40 znaków
   EN: Dazzled Mind
   PL: Zamroczony Umysł
630. [Słowo kluczowe [DongbaekFascination] — opis] 이번 턴 동안 아군을 공격함\n흐트러짐 상태가 되면 다음 턴 시작 시 상태 해제\n2턴 동안 해제되지 않으면, 턴 종료 시 정신력이 30 감소하고, 상태 해제
   źródło: BattleKeywords.json :: dataList[id=DongbaekFascination].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Targets allies for attacks\nWhen staggered, remove this effect next turn.\nIf this effect isn't removed for 2 turns, lose 30 SP and remove it at the end of the turn.
   PL: W tej turze atakuje sojuszników\nPo przełamaniu stan znika na początku następnej tury\nJeśli nie zostanie usunięty przez 2 tury, na koniec tury Poczytalność maleje o 30, a stan znika
631. [Słowo kluczowe [DongbaekShowdown] — nazwa] 대결
   źródło: BattleKeywords.json :: dataList[id=DongbaekShowdown].name
   kontekst: identyfikator tagu w tekstach: `[DongbaekShowdown]`
   limit: do 40 znaków
   EN: Dueling
   PL: Pojedynek
632. [Słowo kluczowe [DongbaekShowdown] — opis] 턴 시작 시 이 효과를 보유하지 않은 대상이 만개 상태가 됨.\n보유한 캐릭터가 이상이면, 동백이 공격 위력 증가 1을 얻음
   źródło: BattleKeywords.json :: dataList[id=DongbaekShowdown].desc
   limit: do 170 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: Units without this status go into a 'Fully Bloomed' status\nIf Yi Sang has this effect, Dongbaek gains 1 Attack Power Up
   PL: Na początku tury cel bez tego efektu wchodzi w stan Pełnego Rozkwitu.\nJeśli ten efekt ma Yi Sang, Dongbaek zyskuje Wzrost Mocy Ataku 1
633. [Słowo kluczowe [DongbaekScatterPetal] — nazwa] 흩어지는 꽃잎
   źródło: BattleKeywords.json :: dataList[id=DongbaekScatterPetal].name
   kontekst: identyfikator tagu w tekstach: `[DongbaekScatterPetal]`
   limit: do 40 znaków
   EN: Scattering Petals
   PL: Rozsypujące się Płatki
634. [Słowo kluczowe [DongbaekScatterPetal] — opis] 턴 종료 시 수치가 6 이상이면 흐트러짐 상태가 됨
   źródło: BattleKeywords.json :: dataList[id=DongbaekScatterPetal].desc
   limit: do 120 znaków
   EN: Turn End: At 6+ Count, become staggered
   PL: Jeśli na koniec tury wartość wynosi 6 lub więcej, wpada w stan przełamania
635. [Słowo kluczowe [Thorn] — nazwa] 가시
   źródło: BattleKeywords.json :: dataList[id=Thorn].name
   kontekst: identyfikator tagu w tekstach: `[Thorn]`
   limit: do 40 znaków
   EN: Thorns
   PL: Ciernie
636. [Słowo kluczowe [Thorn] — opis] 피격 시 자신이 받은 피해량의 50%를 공격자에게 돌려줌
   źródło: BattleKeywords.json :: dataList[id=Thorn].desc
   limit: do 120 znaków
   EN: When hit, return 50% of the damage taken to the attacker
   PL: Po otrzymaniu trafienia odbija na atakującego 50% otrzymanych obrażeń
637. [Słowo kluczowe [Thorn] — podsumowanie] 받은 피해의 50%를 공격자에게 입힘
   źródło: BattleKeywords.json :: dataList[id=Thorn].summary
   limit: do 120 znaków
   EN: Deal 50% of damage taken to attacker
   PL: Zadaje atakującemu 50% otrzymanych obrażeń
638. [Słowo kluczowe [Fragile_Mind_LowMorale] — nazwa] 위태로운 마음
   źródło: BattleKeywords.json :: dataList[id=Fragile_Mind_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[Fragile_Mind_LowMorale]`
   limit: do 40 znaków
   EN: Perilous Heart
   PL: Chwiejne Serce
639. [Słowo kluczowe [Fragile_Mind_LowMorale] — opis] 턴 시작 시 공격 위력 증가 2 , 속박 3 얻음
   źródło: BattleKeywords.json :: dataList[id=Fragile_Mind_LowMorale].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 2 Attack Power Up and 3 Bind
   PL: Na początku tury zyskuje Wzrost Mocy Ataku 2 i Spętanie 3
640. [Słowo kluczowe [Fragile_Mind_LowMorale] — podsumowanie] 턴 시작 시 공격 위력 증가 2 , 속박 3 얻음
   źródło: BattleKeywords.json :: dataList[id=Fragile_Mind_LowMorale].summary
   (powtórzenie elementu 639 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
641. [Słowo kluczowe [Fragile_Mind_Panic] — nazwa] 흐트러진 마음
   źródło: BattleKeywords.json :: dataList[id=Fragile_Mind_Panic].name
   kontekst: identyfikator tagu w tekstach: `[Fragile_Mind_Panic]`
   limit: do 40 znaków
   EN: Faltering Heart
   PL: Rozchwiane Serce
642. [Słowo kluczowe [Fragile_Mind_Panic] — opis] 패닉 상태면 흐트러짐 상태가 됨
   źródło: BattleKeywords.json :: dataList[id=Fragile_Mind_Panic].desc
   limit: do 120 znaków
   EN: In panic, become staggered.
   PL: W stanie paniki wpada w stan przełamania
643. [Słowo kluczowe [Fragile_Mind_Panic] — podsumowanie] 패닉 상태면 흐트러짐 상태가 됨
   źródło: BattleKeywords.json :: dataList[id=Fragile_Mind_Panic].summary
   (powtórzenie elementu 642 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
644. [Słowo kluczowe [ErodingMind] — nazwa] 침식되는 마음
   źródło: BattleKeywords.json :: dataList[id=ErodingMind].name
   kontekst: identyfikator tagu w tekstach: `[ErodingMind]`
   limit: do 40 znaków
   EN: Corroding Heart
   PL: Korodujące Serce
645. [Słowo kluczowe [ErodingMind] — opis] 턴 시작 시 공격 위력 감소 2, 취약 2, 속박 5를 얻음
   źródło: BattleKeywords.json :: dataList[id=ErodingMind].desc
   limit: do 120 znaków
   EN: Turn Start: Gain 2 Attack Power Down, 2 Fragile, and 5 Bind
   PL: Na początku tury zyskuje Spadek Mocy Ataku 2, Podatność 2 i Spętanie 5
646. [Słowo kluczowe [ErodingMind] — podsumowanie] 턴 시작 시 공격 위력 감소 2, 취약 2, 속박 5를 얻음
   źródło: BattleKeywords.json :: dataList[id=ErodingMind].summary
   (powtórzenie elementu 645 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
647. [Słowo kluczowe [CrimsonResultUp] — nazwa] 분노 위력 증가
   źródło: BattleKeywords.json :: dataList[id=CrimsonResultUp].name
   kontekst: identyfikator tagu w tekstach: `[CrimsonResultUp]`
   limit: do 40 znaków
   EN: Wrath Power Up
   PL: Wzrost Mocy Gniewu
648. [Słowo kluczowe [CrimsonResultUp] — opis] 한 턴 동안 분노 속성 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=CrimsonResultUp].desc
   limit: do 120 znaków
   EN: Wrath skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności typu Gniew rośnie o wartość efektu
649. [Słowo kluczowe [EmittedCurrent] — nazwa] 방출 전류
   źródło: BattleKeywords.json :: dataList[id=EmittedCurrent].name
   kontekst: identyfikator tagu w tekstach: `[EmittedCurrent]`
   limit: do 40 znaków
   EN: Spark Discharge
   PL: Wyładowanie Prądu
650. [Słowo kluczowe [EmittedCurrent] — opis] 피격 시 공격자의 충전 횟수 1 증가. 우울 속성으로 피격 시 자신의 파열 횟수 1 증가. 이후 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=EmittedCurrent].desc
   limit: do 160 znaków
   EN: When hit, the attacker gains +1 Charge Count; when hit with a Gloom attack, gain +1 Rupture Count, then reduce Count by 1
   PL: Po przyjęciu ciosu licznik Ładunku atakującego rośnie o 1. Po ciosie typu Przygnębienie licznik Rozerwania na sobie rośnie o 1. Potem wartość maleje o 1
651. [Słowo kluczowe [DistortedDongrangRadiantVanity] — nazwa] 빛나는 허영
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangRadiantVanity].name
   kontekst: identyfikator tagu w tekstach: `[DistortedDongrangRadiantVanity]`
   limit: do 40 znaków
   EN: Radiant Vanity
   PL: Lśniąca Próżność
652. [Słowo kluczowe [DistortedDongrangRadiantVanity] — opis] 턴 시작 시 동랑에게 보호 1, 공격 위력 증가 1 부여
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangRadiantVanity].desc
   limit: do 120 znaków
   EN: At the start of the turn, Dongrang gains 1 Protection and 1 Attack Power Up.
   PL: Na początku tury nakłada na Dongranga Ochronę 1 i Wzrost Mocy Ataku 1
653. [Słowo kluczowe [DistortedDongrangEmptyMark] — nazwa] 텅 빈 징표
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangEmptyMark].name
   kontekst: identyfikator tagu w tekstach: `[DistortedDongrangEmptyMark]`
   limit: do 40 znaków
   EN: Empty Mark
   PL: Pusty Znak
654. [Słowo kluczowe [DistortedDongrangEmptyMark] — opis] 동랑의 타겟이 됨. 매 턴 시작 시 속박 2를 얻고, 동랑에게 받는 피해량 +50%
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangEmptyMark].desc
   limit: do 120 znaków
   EN: Targeted by Dongrang. Gain 2 Bind every turn, and take +50% damage from Dongrang.
   PL: Cel Dongranga. Na początku każdej tury zyskuje Spętanie 2, a obrażenia otrzymywane od Dongranga +50%
655. [Słowo kluczowe [DistortedDongrangEarnestAchievement] — nazwa] 간절한 성과
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangEarnestAchievement].name
   kontekst: identyfikator tagu w tekstach: `[DistortedDongrangEarnestAchievement]`
   limit: do 40 znaków
   EN: Earnest Accomplishment
   PL: Upragnione Osiągnięcie
656. [Słowo kluczowe [DistortedDongrangEarnestAchievement] — opis] 이 유닛의 체력을 1로 만들거나, 처치하면 공격자가 강화 효과를 얻음
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangEarnestAchievement].desc
   limit: do 120 znaków
   EN: If this unit is defeated or its HP is brought to 1, the attacker gains buffs.
   PL: Kto sprowadzi HP tej jednostki do 1 lub ją zabije, zyskuje efekt wzmacniający
657. [Słowo kluczowe [DistortedDongrangEmptyHonor] — nazwa] 공허한 영예
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangEmptyHonor].name
   kontekst: identyfikator tagu w tekstach: `[DistortedDongrangEmptyHonor]`
   limit: do 40 znaków
   EN: Empty Honor
   PL: Pusty Zaszczyt
658. [Słowo kluczowe [DistortedDongrangEmptyHonor] — opis] 동랑이 이 유닛을 처치하면, 체력을 잃은 뒤 공허함 1을 얻고 다음 턴에 약화됨
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangEmptyHonor].desc
   limit: do 120 znaków
   EN: If Dongrang defeats this unit, he loses HP, gains 1 Emptiness, and is weakened next turn.
   PL: Gdy Dongrang zabije tę jednostkę, traci HP, zyskuje Pustkę 1 i słabnie w następnej turze
659. [Słowo kluczowe [DistortedDongrangMomentaryGlory] — nazwa] 찰나의 영광
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangMomentaryGlory].name
   kontekst: identyfikator tagu w tekstach: `[DistortedDongrangMomentaryGlory]`
   limit: do 40 znaków
   EN: Momentary Glory
   PL: Ulotna Chwała
660. [Słowo kluczowe [DistortedDongrangMomentaryGlory] — opis] 수치가 3 이상이면 동랑이 강화 상태가 됨
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangMomentaryGlory].desc
   limit: do 120 znaków
   EN: At 3+ Count, Dongrang becomes more powerful.
   PL: Przy wartości 3 lub więcej Dongrang wchodzi w stan wzmocnienia
661. [Słowo kluczowe [DistortedDongrangEmptiness] — nazwa] 공허함
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangEmptiness].name
   kontekst: identyfikator tagu w tekstach: `[DistortedDongrangEmptiness]`
   limit: do 40 znaków
   EN: Emptiness
   PL: Pustka
662. [Słowo kluczowe [DistortedDongrangEmptiness] — opis] 수치가 4 이상이면 동랑이 흐트러짐 상태가 됨
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangEmptiness].desc
   limit: do 120 znaków
   EN: At 4+ Count, Dongrang becomes staggered.
   PL: Przy wartości 4 lub więcej Dongrang wpada w stan przełamania
663. [Słowo kluczowe [DistortedDongrangFruition] — nazwa] 맺힌 결실
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangFruition].name
   kontekst: identyfikator tagu w tekstach: `[DistortedDongrangFruition]`
   limit: do 40 znaków
   EN: Borne Fruition
   PL: Zawiązany Owoc
664. [Słowo kluczowe [DistortedDongrangFruition] — opis] 이 유닛을 처치한 대상은 체력을 회복하고, 다음 턴에 신속 1, 공격 위력 증가 1을 얻음
   źródło: BattleKeywords.json :: dataList[id=DistortedDongrangFruition].desc
   limit: do 120 znaków
   EN: The unit that defeated this unit heals HP, and gains 1 Haste and 1 Attack Power Up next turn
   PL: Kto zabije tę jednostkę, odzyskuje HP i w następnej turze zyskuje Przyspieszenie 1 i Wzrost Mocy Ataku 1
665. [Słowo kluczowe [EgoAwakenDongrangRadiantDesire] — nazwa] 빛나는 욕망
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangRadiantDesire].name
   kontekst: identyfikator tagu w tekstach: `[EgoAwakenDongrangRadiantDesire]`
   limit: do 40 znaków
   EN: Radiant Desire
   PL: Lśniące Pragnienie
666. [Słowo kluczowe [EgoAwakenDongrangRadiantDesire] — opis] 동랑이 턴 시작 시 피해량 증가, 보호 1을 얻음
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangRadiantDesire].desc
   limit: do 120 znaków
   EN: Turn Start: Dongrang gains 1 Damage Up and 1 Protection.
   PL: Na początku tury Dongrang zyskuje Wzrost Obrażeń i Ochronę 1
667. [Słowo kluczowe [EgoAwakenDongrangSeed] — nazwa] 씨앗
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangSeed].name
   kontekst: identyfikator tagu w tekstach: `[EgoAwakenDongrangSeed]`
   limit: do 40 znaków
   EN: Seeds
   PL: Nasiono
668. [Słowo kluczowe [EgoAwakenDongrangSeed] — opis] 턴 종료 시 수치가 5 이상이면, 2턴 동안 양분 흡수 상태가 됨. 수치가 5 미만이면 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangSeed].desc
   limit: do 130 znaków
   EN: Turn End: At 5+ Count, gain Nutrient Drain for 2 turns; at less than 5 Count, reduce Count by 1
   PL: Jeśli na koniec tury wartość wynosi 5 lub więcej, na 2 tury wchodzi w stan Wchłaniania Składników Odżywczych. Poniżej 5 wartość maleje o 1
669. [Słowo kluczowe [EgoAwakenDongrangTree] — nazwa] 양분 흡수
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangTree].name
   kontekst: identyfikator tagu w tekstach: `[EgoAwakenDongrangTree]`
   limit: do 40 znaków
   EN: Nutrient Drain
   PL: Wchłanianie Składników Odżywczych
670. [Słowo kluczowe [EgoAwakenDongrangTree] — opis] 매 턴 종료 시 동랑의 체력 10 회복
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangTree].desc
   limit: do 120 znaków
   EN: Turn End: Dongrang heals 10 HP
   PL: Na koniec każdej tury Dongrang odzyskuje 10 pkt HP
671. [Słowo kluczowe [EgoAwakenDongrangOverHeal] — nazwa] 과잉 회복
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangOverHeal].name
   kontekst: identyfikator tagu w tekstach: `[EgoAwakenDongrangOverHeal]`
   limit: do 40 znaków
   EN: Overheal
   PL: Nadmierne Leczenie
672. [Słowo kluczowe [EgoAwakenDongrangOverHeal] — opis] 동랑이 회복시킨 체력만큼 수치 증가. 수치가 50 이상이 되면 수치만큼 탐식 피해를 주고, 다음 턴에 취약 5 부여 후 효과가 소멸됨.
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangOverHeal].desc
   limit: do 200 znaków
   EN: Count rises by the amount of HP Dongrang caused to heal; at 50+ Count, take Gluttony damage by the effect's Count, gain 5 Fragile, and remove the effect.
   PL: Wartość rośnie o HP przywrócone przez Dongranga. Przy 50 lub więcej zadaje obrażenia od Obżarstwa równe wartości, w następnej turze nakłada Podatność 5 i znika.
673. [Słowo kluczowe [SinkingSurge] — nazwa] 침잠쇄도
   źródło: BattleKeywords.json :: dataList[id=SinkingSurge].name
   kontekst: identyfikator tagu w tekstach: `[SinkingSurge]`
   limit: do 40 znaków
   EN: Sinking Deluge
   PL: Potop Zatonięcia
674. [Słowo kluczowe [SinkingSurge] — opis] (침잠 횟수 x 침잠 위력)만큼 정신 피해를 주고, 침잠 제거\n대상의 정신력이 -45 이하면 초과된 정신 피해를 우울 속성 피해로 가함.\n(정신력이 없는 대상에게는 전부 우울 속성 피해로 적용됨)
   źródło: BattleKeywords.json :: dataList[id=SinkingSurge].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Deal SP damage by (Sinking Count * Sinking Potency), then remove Sinking\nIf target's SP is -45 or lower, the excess SP damage is dealt as Gloom-affinity HP damage\n(Non-SP Units take all of it as Gloom HP damage)
   PL: Zadaje obrażenia Poczytalności równe (licznik x moc Zatonięcia) i usuwa Zatonięcie\nGdy Poczytalność celu wynosi -45 lub mniej, nadwyżka przechodzi w obrażenia od Przygnębienia.\n(Jednostki bez Poczytalności: całość jako obrażenia od Przygnębienia)
675. [Słowo kluczowe [AmberResultUp] — nazwa] 나태 위력 증가
   źródło: BattleKeywords.json :: dataList[id=AmberResultUp].name
   kontekst: identyfikator tagu w tekstach: `[AmberResultUp]`
   limit: do 40 znaków
   EN: Sloth Power Up
   PL: Wzrost Mocy Lenistwa
676. [Słowo kluczowe [AmberResultUp] — opis] 한 턴 동안 나태 속성 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=AmberResultUp].desc
   limit: do 120 znaków
   EN: Sloth skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności typu Lenistwo rośnie o wartość efektu
677. [Słowo kluczowe [AmberResultUp] — podsumowanie] 나태 속성 스킬의 최종 위력 +{0}
   źródło: BattleKeywords.json :: dataList[id=AmberResultUp].summary
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: {0}
   EN: Sloth Skill Final Power +{0}
   PL: Moc końcowa umiejętności typu Lenistwo +{0}
678. [Słowo kluczowe [Blue] — nazwa] 눈물
   źródło: BattleKeywords.json :: dataList[id=Blue].name
   kontekst: identyfikator tagu w tekstach: `[Blue]`
   limit: do 40 znaków
   EN: Tears
   PL: Łzy
679. [Słowo kluczowe [Blue] — opis] 턴 종료 시, 자신의 정신력 5 감소.\n뒷면 적중 시 침잠 2 부여
   źródło: BattleKeywords.json :: dataList[id=Blue].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: Lose 5 SP\nTails Coins inflict 2 Sinking
   PL: Na koniec tury Poczytalność maleje o 5.\nPrzy trafieniu reszką nakłada Zatonięcie 2
680. [Słowo kluczowe [EgoAwakenDongrangTreeDisplay] — nazwa] 양분 흡수
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangTreeDisplay].name
   kontekst: identyfikator tagu w tekstach: `[EgoAwakenDongrangTreeDisplay]`
   (powtórzenie elementu 669 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
681. [Słowo kluczowe [EgoAwakenDongrangTreeDisplay] — opis] 매 턴 종료 시 동랑의 체력 10 회복
   źródło: BattleKeywords.json :: dataList[id=EgoAwakenDongrangTreeDisplay].desc
   (powtórzenie elementu 670 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
682. [Słowo kluczowe [DongbaekFullBloomDisplay] — nazwa] 만개
   źródło: BattleKeywords.json :: dataList[id=DongbaekFullBloomDisplay].name
   kontekst: identyfikator tagu w tekstach: `[DongbaekFullBloomDisplay]`
   (powtórzenie elementu 627 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
683. [Słowo kluczowe [DongbaekFullBloomDisplay] — opis] 행동 불가\n턴 종료 시 정신력 -20. 정신력이 -45가 된 경우 정신력을 최대로 회복하고, 다음 턴에 아찔한 정신 상태가 됨\n2턴 동안 해제되지 않으면, 턴 종료 시 상태 해제
   źródło: BattleKeywords.json :: dataList[id=DongbaekFullBloomDisplay].desc
   (powtórzenie elementu 628 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
684. [Słowo kluczowe [TakeHpHealIncrease] — nazwa] 체력 회복 증가
   źródło: BattleKeywords.json :: dataList[id=TakeHpHealIncrease].name
   kontekst: identyfikator tagu w tekstach: `[TakeHpHealIncrease]`
   limit: do 40 znaków
   EN: HP Healing Boost
   PL: Wzmocnienie Leczenia HP
685. [Słowo kluczowe [TakeHpHealIncrease] — opis] 패시브, 스킬, 코인의 효과로 회복하는 체력이 수치에 비례하여 증가 (최대 5)
   źródło: BattleKeywords.json :: dataList[id=TakeHpHealIncrease].desc
   limit: do 150 znaków
   EN: HP healed by Passives, Skill effects, or Coin effects increases proportionally to the value of this effect. (Max 5)
   PL: Leczenie HP z efektów pasywek, umiejętności i monet rośnie proporcjonalnie do wartości efektu (maks. 5)
686. [Słowo kluczowe [SkillPowerUp] — nazwa] 기본 위력 증가
   źródło: BattleKeywords.json :: dataList[id=SkillPowerUp].name
   kontekst: identyfikator tagu w tekstach: `[SkillPowerUp]`
   limit: do 40 znaków
   EN: Base Power Up
   PL: Wzrost Mocy Bazowej
687. [Słowo kluczowe [SkillPowerUp] — opis] 스킬 기본 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=SkillPowerUp].desc
   limit: do 120 znaków
   EN: Raise the Base Power of Skills by the effect's Count.
   PL: Moc bazowa umiejętności rośnie o wartość efektu
688. [Słowo kluczowe [MaxHpMultiplier] — nazwa] 최대 체력 증가
   źródło: BattleKeywords.json :: dataList[id=MaxHpMultiplier].name
   kontekst: identyfikator tagu w tekstach: `[MaxHpMultiplier]`
   limit: do 40 znaków
   EN: Max HP Up
   PL: Wzrost Maks. HP
689. [Słowo kluczowe [MaxHpMultiplier] — opis] 최대 체력이 수치당 10% 증가
   źródło: BattleKeywords.json :: dataList[id=MaxHpMultiplier].desc
   limit: do 120 znaków
   EN: Raise the Max HP by 10% per Count.
   PL: Maks. HP rośnie o 10% za każdy punkt wartości
690. [Słowo kluczowe [KCorpSerum] — nazwa] K사 앰플
   źródło: BattleKeywords.json :: dataList[id=KCorpSerum].name
   kontekst: identyfikator tagu w tekstach: `[KCorpSerum]`
   limit: do 40 znaków
   EN: K Corp Ampule
   PL: Ampułka K Corp.
691. [Słowo kluczowe [KCorpSerum] — opis] 턴 시작 시 4 미만이면, 최대 체력의 (수치 X 5) %만큼 체력 회복.\n수치가 4 이상이면, 사망
   źródło: BattleKeywords.json :: dataList[id=KCorpSerum].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn Start: At less than 4 Count, heal by (Count * 5)% of Max HP\nAt 4+ Count, the unit dies
   PL: Jeśli na początku tury wartość jest mniejsza niż 4, odzyskuje (wartość x 5)% maks. HP.\nPrzy wartości 4 lub więcej umiera
692. [Słowo kluczowe [Talisman] — nazwa] 부적
   źródło: BattleKeywords.json :: dataList[id=Talisman].name
   kontekst: identyfikator tagu w tekstach: `[Talisman]`
   limit: do 40 znaków
   EN: Talisman
   PL: Talizman
693. [Słowo kluczowe [Talisman] — opis] 최댓값 : 6\n- 공격 적중 시 대상의 파열 횟수를 1 소모하여 (수치/2)만큼 파열 부여 (파열 횟수를 소모한 경우 최소 1 부여. 소수점 버림)\n- 피격 시 (수치/2)만큼 파열을 얻고 수치 1 감소 (최소 1 얻음, 소수점 버림)\n- 턴 종료 시 수치가 6 이상이면, 부적을 전부 소모하고 수치만큼 고정 피해를 받음
   źródło: BattleKeywords.json :: dataList[id=Talisman].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Stack: 6\nOn Hit, consume 1 Rupture Count on target to inflict (Stack / 2) Rupture (inflicts at least 1 Rupture if Rupture Count was consumed; rounded down)\nWhen hit, gain (Stack / 2) Rupture and lose 1 Stack (gain at least 1 Rupture; rounded down)\nTurn End: at 6+ Stack, remove all Talisman on self and take fixed damage by Stack
   PL: Maks. wartość: 6\n- Przy trafieniu zużywa 1 punkt licznika Rozerwania celu i nakłada Rozerwanie równe (wartość/2) (co najmniej 1, jeśli zużyto licznik; z zaokrągleniem w dół)\n- Po otrzymaniu trafienia zyskuje Rozerwanie równe (wartość/2), a wartość spada o 1 (co najmniej 1; z zaokrągleniem w dół)\n- Na koniec tury, jeśli wartość wynosi co najmniej 6, zużywa wszystkie Talizmany i otrzymuje stałe obrażenia równe wartości
694. [Słowo kluczowe [Talisman] — podsumowanie] 공격 적중 시 파열 횟수를 소모하여 파열 부여, 피격 시 파열 얻고 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=Talisman].summary
   limit: do 130 znaków
   EN: On Hit, consume Rupture Count on target to inflict Rupture; when hit, gain Rupture and lose 1 Stack
   PL: Przy trafieniu zużywa licznik Rozerwania celu, by nałożyć Rozerwanie; po przyjęciu ciosu zyskuje Rozerwanie, a wartość spada o 1
695. [Słowo kluczowe [Choice_90104001] — nazwa] 이해
   źródło: BattleKeywords.json :: dataList[id=Choice_90104001].name
   kontekst: identyfikator tagu w tekstach: `[Choice_90104001]`
   (powtórzenie elementu 105 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
696. [Słowo kluczowe [Choice_90104001] — opis] 이번 전투 시작 시 모든 속성의 E.G.O 자원+2
   źródło: BattleKeywords.json :: dataList[id=Choice_90104001].desc
   limit: do 120 znaków
   EN: At the start of the battle, gain 2 E.G.O resources for every Affinity.
   PL: Na początku tej walki zasoby E.G.O wszystkich typów +2
697. [Słowo kluczowe [Choice_90104001] — podsumowanie] 모든 속성 E.G.O 자원 +2
   źródło: BattleKeywords.json :: dataList[id=Choice_90104001].summary
   limit: do 120 znaków
   EN: Gain +2 E.G.O resource for all Affinities
   PL: Zasoby E.G.O wszystkich typów +2
698. [Słowo kluczowe [Choice_9010400101] — nazwa] 각오
   źródło: BattleKeywords.json :: dataList[id=Choice_9010400101].name
   kontekst: identyfikator tagu w tekstach: `[Choice_9010400101]`
   limit: do 40 znaków
   EN: Determined
   PL: Determinacja
699. [Słowo kluczowe [Choice_9010400101] — opis] 이번 전투 동안 모든 인격이 최종 스킬 위력 +2
   źródło: BattleKeywords.json :: dataList[id=Choice_9010400101].desc
   limit: do 120 znaków
   EN: All Ally Units gain +2 Skill Final Power for this battle
   PL: W tej walce wszystkie Tożsamości: moc końcowa umiejętności +2
700. [Słowo kluczowe [Choice_9010400101] — podsumowanie] 최종 스킬 위력 +2
   źródło: BattleKeywords.json :: dataList[id=Choice_9010400101].summary
   limit: do 120 znaków
   EN: Skill Final Power +2
   PL: Moc końcowa umiejętności +2
701. [Słowo kluczowe [Choice_90104002] — nazwa] 회모
   źródło: BattleKeywords.json :: dataList[id=Choice_90104002].name
   kontekst: identyfikator tagu w tekstach: `[Choice_90104002]`
   limit: do 40 znaków
   EN: Longing
   PL: Tęsknota
702. [Słowo kluczowe [Choice_90104002] — opis] 이번 전투 동안 모든 인격이 스킬 위력 +1
   źródło: BattleKeywords.json :: dataList[id=Choice_90104002].desc
   limit: do 120 znaków
   EN: All Ally Units gain +1 Skill Power for this battle
   PL: W tej walce wszystkie Tożsamości: moc umiejętności +1
703. [Słowo kluczowe [Choice_90104002] — podsumowanie] 스킬 위력 +1
   źródło: BattleKeywords.json :: dataList[id=Choice_90104002].summary
   limit: do 120 znaków
   EN: Skill Power +1
   PL: Moc umiejętności +1
704. [Słowo kluczowe [MentalSystemResultIncrease_Typo] — nazwa] 정신력 회복 효율
   źródło: BattleKeywords.json :: dataList[id=MentalSystemResultIncrease_Typo].name
   kontekst: identyfikator tagu w tekstach: `[MentalSystemResultIncrease_Typo]`
   limit: do 40 znaków
   EN: SP Heal Efficiency
   PL: Skuteczność Odzyskiwania Poczytalności
705. [Słowo kluczowe [MentalSystemResultIncrease_Typo] — opis] 인격의 기본 정신력 증가 조건에 의한 정신력 회복량
   źródło: BattleKeywords.json :: dataList[id=MentalSystemResultIncrease_Typo].desc
   limit: do 120 znaków
   EN: Amount of SP healed due to the Identity's 'Base factors increasing Sanity(SP)'
   PL: Ilość Poczytalności odzyskiwanej dzięki podstawowym warunkom wzrostu Poczytalności Tożsamości
706. [Słowo kluczowe [MentalSystemResultDecrease_Typo] — nazwa] 정신력 감소 효율
   źródło: BattleKeywords.json :: dataList[id=MentalSystemResultDecrease_Typo].name
   kontekst: identyfikator tagu w tekstach: `[MentalSystemResultDecrease_Typo]`
   limit: do 40 znaków
   EN: SP Loss Efficiency
   PL: Skuteczność Utraty Poczytalności
707. [Słowo kluczowe [MentalSystemResultDecrease_Typo] — opis] 인격의 기본 정신력 감소 조건에 의한 정신력 감소량
   źródło: BattleKeywords.json :: dataList[id=MentalSystemResultDecrease_Typo].desc
   limit: do 120 znaków
   EN: Amount of SP lost due to the Identity's 'Base factors decreasing Sanity(SP)'
   PL: Ilość Poczytalności traconej przez podstawowe warunki spadku Poczytalności Tożsamości
708. [Słowo kluczowe [DuelDeclaration] — nazwa] 결투 선포
   źródło: BattleKeywords.json :: dataList[id=DuelDeclaration].name
   kontekst: identyfikator tagu w tekstach: `[DuelDeclaration]`
   limit: do 40 znaków
   EN: Declared Duel
   PL: Wyzwanie na Pojedynek
709. [Słowo kluczowe [DuelDeclaration] — opis] 결투 선포를 부여한 캐릭터가 부여된 캐릭터와 합 진행 시 합 위력 +1, 공격 적중 시 다음 턴에 신속 1을 얻음. (턴 당 최대 4회) 부여한 캐릭터가 다른 대상에게 이 효과를 부여하면 소멸. 다른 캐릭터의 결투 선포가 부여될 경우 교체됨.
   źródło: BattleKeywords.json :: dataList[id=DuelDeclaration].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash between the unit that inflicted Declared Duel and the unit with the status, the declarer has +1 Clash Power. On Hit, the declarer gains 1 Haste next turn. (4 times per turn)\n- Expires when the unit inflicts Declared Duel on a different target. Replaced when another unit inflicts Declared Duel on the same target.
   PL: Gdy postać, która nałożyła Wyzwanie na Pojedynek, jest w starciu z celem tego efektu: siła starcia +1; po trafieniu atakiem zyskuje na następną turę Przyspieszenie 1. (Maks. 4 razy na turę) Efekt znika, gdy nakładający nałoży go na inny cel. Wyzwanie od innej postaci zastępuje dotychczasowe.
710. [Słowo kluczowe [Aggro] — nazwa] 도발치
   źródło: BattleKeywords.json :: dataList[id=Aggro].name
   kontekst: identyfikator tagu w tekstach: `[Aggro]`
   limit: do 40 znaków
   EN: Aggro
   PL: Prowokacja
711. [Słowo kluczowe [Aggro] — opis] 집중 전투에서 도발치가 높은 슬롯일수록 적에게 공격 받을 확률이 증가함
   źródło: BattleKeywords.json :: dataList[id=Aggro].desc
   limit: do 130 znaków
   EN: In focused encounters, slots with higher Aggro values are more likely to be targeted by enemies.
   PL: W skupionej walce sloty z wyższą Prowokacją częściej stają się celem ataków wroga
712. [Słowo kluczowe [BurstVulnerable] — nazwa] 파열 취약
   źródło: BattleKeywords.json :: dataList[id=BurstVulnerable].name
   kontekst: identyfikator tagu w tekstach: `[BurstVulnerable]`
   limit: do 40 znaków
   EN: Rupture Fragility
   PL: Podatność na Rozerwanie
713. [Słowo kluczowe [BurstVulnerable] — opis] 한 턴 동안 파열 효과로 받는 피해 수치당 1 증가
   źródło: BattleKeywords.json :: dataList[id=BurstVulnerable].desc
   limit: do 120 znaków
   EN: Take +1 damage per Count from Rupture effects for one turn.
   PL: Na 1 turę obrażenia otrzymywane od efektu Rozerwania rosną o 1 za każdy punkt wartości
714. [Słowo kluczowe [EmergencyFeed] — nazwa] 긴급 영양 보급
   źródło: BattleKeywords.json :: dataList[id=EmergencyFeed].name
   kontekst: identyfikator tagu w tekstach: `[EmergencyFeed]`
   limit: do 40 znaków
   EN: Emergency Nutrient Supply
   PL: Awaryjne Uzupełnienie Składników
715. [Słowo kluczowe [EmergencyFeed] — opis] 턴 종료 시 총 회복한 양이 자신의 체력 15% 이상이면, 다음 턴에 몸통 부위 회복.
   źródło: BattleKeywords.json :: dataList[id=EmergencyFeed].desc
   limit: do 140 znaków
   EN: At the end of the turn, if this unit has healed 15% of Max HP or more, the body is restored next turn.
   PL: Jeśli do końca tury łączne leczenie wyniosło co najmniej 15% HP tej jednostki, w następnej turze odzyskuje Tułów.
716. [Słowo kluczowe [Bullet_Crab] — nazwa] 오래된 게딱지 탄
   źródło: BattleKeywords.json :: dataList[id=Bullet_Crab].name
   kontekst: identyfikator tagu w tekstach: `[Bullet_Crab]`
   limit: do 40 znaków
   EN: Molted Shell Shot
   PL: Pocisk ze Starej Skorupy
717. [Słowo kluczowe [Bullet_Crab] — opis] 특정 스킬 사용 시 오래된 게딱지 탄이 소모됨
   źródło: BattleKeywords.json :: dataList[id=Bullet_Crab].desc
   limit: do 120 znaków
   EN: Resource used by certain skills for additional effects.
   PL: Przy użyciu określonych umiejętności zużywany jest Pocisk ze starej skorupy
718. [Słowo kluczowe [SinkingVulnerable] — nazwa] 침잠 취약
   źródło: BattleKeywords.json :: dataList[id=SinkingVulnerable].name
   kontekst: identyfikator tagu w tekstach: `[SinkingVulnerable]`
   limit: do 40 znaków
   EN: Sinking Fragility
   PL: Podatność na Zatonięcie
719. [Słowo kluczowe [SinkingVulnerable] — opis] 한 턴 동안 침잠 효과로 받는 피해 수치당 1 증가
   źródło: BattleKeywords.json :: dataList[id=SinkingVulnerable].desc
   limit: do 120 znaków
   EN: Take +1 damage per Count from Sinking effects for one turn.
   PL: Na 1 turę obrażenia otrzymywane od efektu Zatonięcia rosną o 1 za każdy punkt wartości
720. [Słowo kluczowe [BurstProtection] — nazwa] 파열 보호
   źródło: BattleKeywords.json :: dataList[id=BurstProtection].name
   kontekst: identyfikator tagu w tekstach: `[BurstProtection]`
   limit: do 40 znaków
   EN: Rupture Protection
   PL: Ochrona przed Rozerwaniem
721. [Słowo kluczowe [BurstProtection] — opis] 한 턴 동안 파열 효과로 받는 피해 수치당 1 감소
   źródło: BattleKeywords.json :: dataList[id=BurstProtection].desc
   limit: do 120 znaków
   EN: Take -1 damage per Count from Rupture effects for one turn.
   PL: Na 1 turę obrażenia otrzymywane od efektu Rozerwania maleją o 1 za każdy punkt wartości
722. [Słowo kluczowe [PseudoLastBoss_KingCrap] — nazwa] 분.게
   źródło: BattleKeywords.json :: dataList[id=PseudoLastBoss_KingCrap].name
   kontekst: identyfikator tagu w tekstach: `[PseudoLastBoss_KingCrap]`
   limit: do 40 znaków
   EN: Crab Rage
   PL: Wk.Krab
723. [Słowo kluczowe [PseudoLastBoss_KingCrap] — opis] 매 턴 시작 시 자신을 제외한 모든 아군 게에게 공격 위력 증가 1 부여하고, 소라가 파괴되지 않았으면, 보호 2를 얻음.\n스킬 사용시 대상의 정신력 5 감소.\n체력이 50% 미만이 되면 모든 부위가 공격 위력 증가 2, 취약 2를 얻음
   źródło: BattleKeywords.json :: dataList[id=PseudoLastBoss_KingCrap].desc
   limit: do 290 znaków
   tokeny: zachowaj dokładnie: \n
   EN: At the start of the turn, apply Attack Power Up to all other allied crabs, and gain 2 Protection if its Shell isn't broken.\n-5 SP to target when using a skill.\nAt 50%- HP, every part gains 2 Attack Power Up and 2 Fragile.
   PL: Na początku każdej tury nakłada na wszystkie pozostałe sojusznicze kraby Wzrost Mocy Ataku 1, a jeśli muszla nie została zniszczona, zyskuje Ochronę 2.\nPrzy użyciu umiejętności Poczytalność celu -5.\nGdy HP spadnie poniżej 50%, wszystkie części zyskują Wzrost Mocy Ataku 2 i Podatność 2
724. [Słowo kluczowe [ChargeForceField] — nazwa] 충전 역장
   źródło: BattleKeywords.json :: dataList[id=ChargeForceField].name
   kontekst: identyfikator tagu w tekstach: `[ChargeForceField]`
   limit: do 40 znaków
   EN: Charge Barrier
   PL: Pole Siłowe Ładunku
725. [Słowo kluczowe [ChargeForceField] — opis] - (충전 역장 수치 x 3)만큼 보호막을 얻음\n- (충전 역장 수치 x 3)만큼 보호막을 잃으면, 충전 역장 1 감소\n- (효과가 부여된 대상이 W사 직원이면, 보호막 계수가 3 대신 5로 적용됨)\n- 턴 종료 시 충전 횟수를 충전 역장 수치만큼 얻고, 충전 역장과 충전 역장 효과로 얻는 보호막 소멸.
   źródło: BattleKeywords.json :: dataList[id=ChargeForceField].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain (Charge Barrier # x 3) Shield.\n- Lose 1 Charge Barrier after losing (Charge Barrier # x 3) Shield.\n- (If the unit is a W Corp. employee, ALL Charge Barrier effects activate at (Charge Barrier # x 5) instead of at (Charge Barrier # x 3))\n- Turn End: Gain a Charge Count for each Charge Barrier #, and Charge Barrier and Shield gained from Charge Barrier expire completely next turn
   PL: - Zyskuje Tarczę równą (wartość Pola Siłowego Ładunku x 3)\n- Po utracie Tarczy równej (wartość Pola Siłowego Ładunku x 3) Pole Siłowe Ładunku maleje o 1\n- (Jeśli jednostka z tym efektem to pracownik W Corp., mnożnik Tarczy wynosi 5 zamiast 3)\n- Na koniec tury licznik Ładunku rośnie o wartość Pola Siłowego Ładunku, po czym Pole Siłowe Ładunku i pochodząca z niego Tarcza znikają.
726. [Słowo kluczowe [SlashResultUp] — nazwa] 참격 위력 증가
   źródło: BattleKeywords.json :: dataList[id=SlashResultUp].name
   kontekst: identyfikator tagu w tekstach: `[SlashResultUp]`
   limit: do 40 znaków
   EN: Slash Power Up
   PL: Wzrost Mocy Cięcia
727. [Słowo kluczowe [SlashResultUp] — opis] 한 턴 동안 참격 속성 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=SlashResultUp].desc
   limit: do 120 znaków
   EN: Slash skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności typu Cięcie rośnie o wartość efektu
728. [Słowo kluczowe [Discard] — nazwa] 버림
   źródło: BattleKeywords.json :: dataList[id=Discard].name
   kontekst: identyfikator tagu w tekstach: `[Discard]`
   limit: do 40 znaków
   EN: Discard
   PL: Odrzucenie
729. [Słowo kluczowe [Discard] — opis] - 명령 페이즈 때 선택 가능한 스킬 중 조건에 맞는 스킬을 패널에서 제거함. (수비, E.G.O 스킬 제외. 버린 스킬은 다음 스킬 목록에서 사라지지 않음)\n- 버려지는 스킬은 버림 관련 효과 외의 스킬, 코인 효과가 발동하지 않으며, 해당 스킬의 E.G.O 자원을 얻지 않음.
   źródło: BattleKeywords.json :: dataList[id=Discard].desc
   limit: do 430 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Delete Skills that fit the condition and are selectable during the Chaining Phase from the Dashboard. (Defensive & E.G.O Skills do not count. Does not delete the Skill from the upcoming Skills list)\n- Discarded Skills will not activate Skill effects or Coin effects other than effects from Discard, and will not give E.G.O resources.
   PL: - W fazie rozkazów usuwa z panelu umiejętności spełniające warunek spośród dostępnych do wyboru. (Nie dotyczy umiejętności obronnych i E.G.O. Odrzucona umiejętność nie znika z listy kolejnych umiejętności)\n- Odrzucone umiejętności nie aktywują efektów umiejętności ani monet poza efektami związanymi z odrzuceniem i nie dają zasobów E.G.O.
730. [Słowo kluczowe [KnowledgeExplored] — nazwa] 탐구한 지식
   źródło: BattleKeywords.json :: dataList[id=KnowledgeExplored].name
   kontekst: identyfikator tagu w tekstach: `[KnowledgeExplored]`
   limit: do 40 znaków
   EN: Insight
   PL: Zgłębiona Wiedza
731. [Słowo kluczowe [KnowledgeExplored] — opis] 이 효과를 보유한 캐릭터가 마지막으로 버린 스킬의 등급 (기본값: 1)
   źródło: BattleKeywords.json :: dataList[id=KnowledgeExplored].desc
   limit: do 120 znaków
   EN: The rank of the last Skill Discarded by the unit with this effect (Base Value: 1)
   PL: Ranga ostatniej umiejętności odrzuconej przez postać z tym efektem (wartość bazowa: 1)
732. [Słowo kluczowe [Unjust_Enrichment] — nazwa] 부당 수익
   źródło: BattleKeywords.json :: dataList[id=Unjust_Enrichment].name
   kontekst: identyfikator tagu w tekstach: `[Unjust_Enrichment]`
   limit: do 40 znaków
   EN: Unjust Enrichment
   PL: Nieuczciwy Zysk
733. [Słowo kluczowe [Unjust_Enrichment] — opis] - 출혈이 부여된 대상에게 앞면 적중시 획득 (최대 4)\n- 총알은 비싸다고 패시브의 효과 발동 시 이 버프를 전부 소모하여 추가 피해를 줌
   źródło: BattleKeywords.json :: dataList[id=Unjust_Enrichment].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gained on Heads Hit against targets that have Bleed (Max 4)\n- When 'Bullets are Pricey' Passive activates, consume all Unjust Enrichment stack to deal bonus damage
   PL: - Zyskiwany przy trafieniu orłem celu z Krwawieniem (maks. 4)\n- Przy aktywacji pasywki ‘Kule Są Drogie’ zużywa cały ten efekt, by zadać dodatkowe obrażenia
734. [Słowo kluczowe [Resentment] — nazwa] 원한
   źródło: BattleKeywords.json :: dataList[id=Resentment].name
   kontekst: identyfikator tagu w tekstach: `[Resentment]`
   (powtórzenie elementu 210 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
735. [Słowo kluczowe [Resentment] — opis] <sprite name="RetaliationBook"><color=#e30000><u><link="RetaliationBook">앙갚음 장부</color></link></u>가 부여된 대상에게 공격이 적중한 경우, 공격 종료 시 소멸\n턴 종료 시 남아있으면 소멸
   źródło: BattleKeywords.json :: dataList[id=Resentment].desc
   limit: do 160 znaków
   tokeny: zachowaj dokładnie: <sprite name="RetaliationBook">, <color=#e30000>, <u>, <link="RetaliationBook">, </color>, </link>, </u>, \n
   EN: If the enemy with the <sprite name="RetaliationBook"><color=#e30000><link="RetaliationBook">Vengeance Mark</color></link></u> is hit by an attack, this effect expires at Attack End.\nExpires at the end of the turn
   PL: Po trafieniu atakiem celu z <sprite name="RetaliationBook"><color=#e30000><u><link="RetaliationBook">Księgą Zemsty</color></link></u> znika po ataku\nJeśli zostanie do końca tury, znika
736. [Słowo kluczowe [RetaliationBook] — nazwa] 앙갚음 대상
   źródło: BattleKeywords.json :: dataList[id=RetaliationBook].name
   kontekst: identyfikator tagu w tekstach: `[RetaliationBook]`
   limit: do 40 znaków
   EN: Vengeance Mark
   PL: Cel Zemsty
737. [Słowo kluczowe [RetaliationBook] — opis] 이전 턴에 아군에게 스킬로 가장 많이 피해를 준 대상에게 부여됨. (최대 1회 부여 가능)
   źródło: BattleKeywords.json :: dataList[id=RetaliationBook].desc
   limit: do 120 znaków
   EN: Applied to the unit that dealt the most damage to an ally (Max 1)
   PL: Nakładany na cel, który w poprzedniej turze zadał umiejętnościami najwięcej obrażeń sojusznikom. (Można nałożyć maks. 1 raz)
738. [Słowo kluczowe [PenetrateResultUp] — nazwa] 관통 위력 증가
   źródło: BattleKeywords.json :: dataList[id=PenetrateResultUp].name
   kontekst: identyfikator tagu w tekstach: `[PenetrateResultUp]`
   limit: do 40 znaków
   EN: Pierce Power Up
   PL: Wzrost Mocy Przebicia
739. [Słowo kluczowe [PenetrateResultUp] — opis] 한 턴 동안 관통 속성 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=PenetrateResultUp].desc
   limit: do 120 znaków
   EN: Pierce skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności typu Przebicie rośnie o wartość efektu
740. [Słowo kluczowe [DuelDeclaration_DonQuixote] — nazwa] 결투 선포 - 돈키호테
   źródło: BattleKeywords.json :: dataList[id=DuelDeclaration_DonQuixote].name
   kontekst: identyfikator tagu w tekstach: `[DuelDeclaration_DonQuixote]`
   limit: do 40 znaków
   EN: Declared Duel - Don Quixote
   PL: Wyzwanie na Pojedynek - Don Quixote
741. [Słowo kluczowe [DuelDeclaration_DonQuixote] — opis] 결투 선포를 부여한 캐릭터가 부여된 캐릭터와 합 진행 시 합 위력 +1, 공격 적중 시 다음 턴에 신속 1을 얻음. (턴 당 최대 4회) 부여한 캐릭터가 다른 대상에게 이 효과를 부여하면 소멸. 다른 캐릭터의 결투 선포가 부여될 경우 교체됨.
   źródło: BattleKeywords.json :: dataList[id=DuelDeclaration_DonQuixote].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash between the unit that inflicted Declared Duel and the unit with the status, the declarer has +1 Clash Power. On Hit, the declarer gains 1 Haste next turn. (4 times per turn)\n- Expires when the unit inflicts Declared Duel on a different target. Replaced when other unit inflicts Declared Duel on the same target.
   PL: Gdy postać, która nałożyła Wyzwanie na Pojedynek, jest w starciu z celem tego efektu: siła starcia +1; po trafieniu atakiem zyskuje na następną turę Przyspieszenie 1. (Maks. 4 razy na turę) Efekt znika, gdy nakładający nałoży go na inny cel. Wyzwanie od innej postaci zastępuje dotychczasowe.
742. [Słowo kluczowe [DuelDeclaration_Outis] — nazwa] 결투 선포 - 오티스
   źródło: BattleKeywords.json :: dataList[id=DuelDeclaration_Outis].name
   kontekst: identyfikator tagu w tekstach: `[DuelDeclaration_Outis]`
   limit: do 40 znaków
   EN: Declared Duel - Outis
   PL: Wyzwanie na Pojedynek - Outis
743. [Słowo kluczowe [DuelDeclaration_Outis] — opis] 결투 선포를 부여한 캐릭터가 부여된 캐릭터와 합 진행 시 합 위력 +1, 공격 적중 시 다음 턴에 신속 1을 얻음. (턴 당 최대 4회) 부여한 캐릭터가 다른 대상에게 이 효과를 부여하면 소멸. 다른 캐릭터의 결투 선포가 부여될 경우 교체됨.
   źródło: BattleKeywords.json :: dataList[id=DuelDeclaration_Outis].desc
   (powtórzenie elementu 741 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
744. [Słowo kluczowe [DuelDeclaration_Sinclair] — nazwa] 결투 선포 - 싱클레어
   źródło: BattleKeywords.json :: dataList[id=DuelDeclaration_Sinclair].name
   kontekst: identyfikator tagu w tekstach: `[DuelDeclaration_Sinclair]`
   limit: do 40 znaków
   EN: Declared Duel - Sinclair
   PL: Wyzwanie na Pojedynek - Sinclair
745. [Słowo kluczowe [DuelDeclaration_Sinclair] — opis] 결투 선포를 부여한 캐릭터가 부여된 캐릭터와 합 진행 시 합 위력 +1, 공격 적중 시 다음 턴에 신속 1을 얻음. (턴 당 최대 4회) 부여한 캐릭터가 다른 대상에게 이 효과를 부여하면 소멸. 다른 캐릭터의 결투 선포가 부여될 경우 교체됨.
   źródło: BattleKeywords.json :: dataList[id=DuelDeclaration_Sinclair].desc
   limit: do 420 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In a Clash between the unit that inflicted Declared Duel and the unit that has the status, the declarer has +1 Clash Power. On Hit, the declarer gains 1 Haste next turn. (4 times per turn)\n- Expires when the unit inflicts Declared Duel on a different target. Replaced when another unit inflicts Declared Duel on the same target.
   PL: Gdy postać, która nałożyła Wyzwanie na Pojedynek, jest w starciu z celem tego efektu: siła starcia +1; po trafieniu atakiem zyskuje na następną turę Przyspieszenie 1. (Maks. 4 razy na turę) Efekt znika, gdy nakładający nałoży go na inny cel. Wyzwanie od innej postaci zastępuje dotychczasowe.
746. [Słowo kluczowe [VibrationExplosion] — nazwa] 진동 폭발
   źródło: BattleKeywords.json :: dataList[id=VibrationExplosion].name
   kontekst: identyfikator tagu w tekstach: `[VibrationExplosion]`
   limit: do 40 znaków
   EN: Tremor Burst
   PL: Wybuch Drżenia
747. [Słowo kluczowe [VibrationExplosion] — opis] 대상의 진동 위력만큼 흐트러짐 손상을 입힘
   źródło: BattleKeywords.json :: dataList[id=VibrationExplosion].desc
   limit: do 120 znaków
   EN: Raise target's Stagger Threshold by Tremor Potency on target
   PL: Zadaje obrażenia przełamania równe mocy Drżenia celu
748. [Słowo kluczowe [OneOnOneDuel] — nazwa] 1대1 대결
   źródło: BattleKeywords.json :: dataList[id=OneOnOneDuel].name
   kontekst: identyfikator tagu w tekstach: `[OneOnOneDuel]`
   limit: do 40 znaków
   EN: Single Combat
   PL: Pojedynek Jeden na Jednego
749. [Słowo kluczowe [OneOnOneDuel] — opis] 피격을 당하는 슬롯이 한 유닛에게만 타겟됨. 동시에 피격을 당하는 슬롯의 스킬과 합을 하는 공격 스킬과만 1대1 대결이 성립됨. (단, 스킬 재사용의 경우에는 적용되지 않음)
   źródło: BattleKeywords.json :: dataList[id=OneOnOneDuel].desc
   limit: do 280 znaków
   EN: Established when the attacked Slot is targeted by a single unit, and only by that single unit. This condition is established only between the attacking unit and the attacked Slot. (Does not apply to reused Skills)
   PL: Atakowany slot jest celem tylko jednej jednostki. Pojedynek jeden na jednego powstaje tylko z umiejętnością ataku, która jest w starciu z umiejętnością atakowanego slotu. (Nie dotyczy ponownego użycia umiejętności)
750. [Słowo kluczowe [BulletFreischutz] — nazwa] 사용하지 않음
   źródło: BattleKeywords.json :: dataList[id=BulletFreischutz].name
   kontekst: identyfikator tagu w tekstach: `[BulletFreischutz]`
   limit: do 40 znaków
   EN: 사용하지 않음
   PL: Nieużywane
751. [Słowo kluczowe [BulletFreischutz] — opis] 사용하지 않음
   źródło: BattleKeywords.json :: dataList[id=BulletFreischutz].desc
   (powtórzenie elementu 750 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
752. [Słowo kluczowe [FreischutzShotCount] — nazwa] 마탄
   źródło: BattleKeywords.json :: dataList[id=FreischutzShotCount].name
   kontekst: identyfikator tagu w tekstach: `[FreischutzShotCount]`
   limit: do 40 znaków
   EN: Magic Bullet
   PL: Zaczarowana Kula
753. [Słowo kluczowe [FreischutzShotCount] — opis] - 최댓값: 7\n- 특정 스킬 효과에 따라 수치가 변경됨.\n- [로보토미 E.G.O::마탄 오티스 인격 전용 효과]\n· 수치가 증가할수록 스킬 3의 기본 위력, 코인 위력 증가
   źródło: BattleKeywords.json :: dataList[id=FreischutzShotCount].desc
   limit: do 230 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max: 7\n- Value changes depending on certain Skill effects.\n- [Lobotomy E.G.O::Magic Bullet Outis Only]\n· The higher the value, the higher the Base Power and Coin Power of Skill 3
   PL: - Maks. wartość: 7\n- Wartość zmienia się pod wpływem efektów określonych umiejętności.\n- [Efekt tylko dla Tożsamości Lobotomy E.G.O::Zaczarowana Kula Outis]\n· Im wyższa wartość, tym wyższa moc bazowa i moc monety Umiejętności 3
754. [Słowo kluczowe [DarkFlame] — nazwa] 흑염
   źródło: BattleKeywords.json :: dataList[id=DarkFlame].name
   kontekst: identyfikator tagu w tekstach: `[DarkFlame]`
   limit: do 40 znaków
   EN: Dark Flame
   PL: Czarny Płomień
755. [Słowo kluczowe [DarkFlame] — opis] - 특수 화상\n- 최댓값: 7\n- 수치만큼 대상의 방어 레벨 감소\n- 턴 종료 시 (수치 x 대상의 화상)만큼 오만 속성 피해를 주고, 효과 소멸
   źródło: BattleKeywords.json :: dataList[id=DarkFlame].desc
   limit: do 220 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Burn\n- Max Value: 7\n- Target loses Defense Level equal to the value of this effect\n- Turn End: Deal (Value x Burn on target) Pride Affinity damage, then expires
   PL: - Specjalne Oparzenie\n- Maks. wartość: 7\n- Poziom obrony celu maleje o wartość efektu\n- Na koniec tury zadaje obrażenia typu Pycha równe (wartość x Oparzenie celu), po czym znika
756. [Słowo kluczowe [CtrlTeamCaptain] — nazwa] 지휘팀 팀장
   źródło: BattleKeywords.json :: dataList[id=CtrlTeamCaptain].name
   kontekst: identyfikator tagu w tekstach: `[CtrlTeamCaptain]`
   limit: do 40 znaków
   EN: Control Team Captain
   PL: Szef Zespołu Kontroli
757. [Słowo kluczowe [CtrlTeamCaptain] — opis] - 스킬 슬롯 수 +1\n- 스킬 3 수량 +1, 대신 스킬 1 수량 -1\n- 스킬로 적 처치 시 자신을 포함하여 정신력이 가장 낮은 아군 2명 정신력 25 회복, 적을 처치한 스킬 속성의 EGO 자원 +2, 나머지 속성의 EGO 자원 +1
   źródło: BattleKeywords.json :: dataList[id=CtrlTeamCaptain].desc
   limit: do 410 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Skill Slot +1\n- Modify Skill pool: Gain 1 use of Skill 3, but lose 1 use of Skill 1\n- When this unit defeats an enemy with a Skill, 2 allies(including this unit) with the least SP heal 25 SP. Gain +2 E.G.O resource to the Affinity of the Skill that defeated the enemy; gain +1 E.G.O resource to rest of the Affinities
   PL: - Sloty umiejętności +1\n- Umiejętność 3: +1 szt., za to Umiejętność 1: -1 szt.\n- Po zabiciu wroga umiejętnością 2 sojuszników z najniższą Poczytalnością (w tym ta jednostka) odzyskuje 25 pkt Poczytalności; zyskuje 2 zasoby E.G.O typu umiejętności, która zabiła, i po 1 zasobie pozostałych typów
758. [Słowo kluczowe [HeatedGasHarpoon] — nazwa] 가열된 가스 작살
   źródło: BattleKeywords.json :: dataList[id=HeatedGasHarpoon].name
   kontekst: identyfikator tagu w tekstach: `[HeatedGasHarpoon]`
   limit: do 40 znaków
   EN: Heated Gas Harpoon
   PL: Rozgrzany Harpun Gazowy
759. [Słowo kluczowe [HeatedGasHarpoon] — opis] 한 턴 동안 공격 앞면 적중 시 화상 1 부여
   źródło: BattleKeywords.json :: dataList[id=HeatedGasHarpoon].desc
   limit: do 120 znaków
   EN: For 1 turn, inflict 1 Burn with Heads Hit
   PL: Przez 1 turę przy trafieniu atakiem z orłem nakłada Oparzenie 1
760. [Słowo kluczowe [OverHeatedGasHarpoon] — nazwa] 과열된 가스 작살
   źródło: BattleKeywords.json :: dataList[id=OverHeatedGasHarpoon].name
   kontekst: identyfikator tagu w tekstach: `[OverHeatedGasHarpoon]`
   limit: do 40 znaków
   EN: Overheated Gas Harpoon
   PL: Przegrzany Harpun Gazowy
761. [Słowo kluczowe [OverHeatedGasHarpoon] — opis] 한 턴 동안 공격 적중 시 화상 1 부여
   źródło: BattleKeywords.json :: dataList[id=OverHeatedGasHarpoon].desc
   limit: do 120 znaków
   EN: For 1 turn, inflict 1 Burn On Hit
   PL: Przez 1 turę przy trafieniu atakiem nakłada Oparzenie 1
762. [Słowo kluczowe [CoverAttack] — nazwa] 원호 공격
   źródło: BattleKeywords.json :: dataList[id=CoverAttack].name
   kontekst: identyfikator tagu w tekstach: `[CoverAttack]`
   limit: do 40 znaków
   EN: Assist Attack
   PL: Atak Wspierający
763. [Słowo kluczowe [CoverAttack] — opis] - 이 효과를 부여한 대상의 공격 스킬 종료 시, 부여 대상이 공격한 적을 스킬 1로 일방 공격 함.\n- 원호 공격 시 해당 캐릭터의 사용할 스킬 목록에 영향을 주지 않음.
   źródło: BattleKeywords.json :: dataList[id=CoverAttack].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - If unit A applies this effect to unit B: Unit B follows up with an Unopposed Attack with its Skill 1 against the same enemy Unit A attacked with its Skill. Activates at Unit A's Attack End.\n- The Skill used as an Assist Attack does not affect Unit B's upcoming Skills list.
   PL: - Gdy jednostka, która nałożyła ten efekt, zakończy umiejętność ataku, jednostka z efektem wykonuje Umiejętnością 1 atak jednostronny na zaatakowanego przez nią wroga.\n- Atak wspierający nie wpływa na listę umiejętności, których ta postać użyje.
764. [Słowo kluczowe [ReCompulsion] — nazwa] 반전 강박
   źródło: BattleKeywords.json :: dataList[id=ReCompulsion].name
   kontekst: identyfikator tagu w tekstach: `[ReCompulsion]`
   limit: do 40 znaków
   EN: Reverse Compulsion
   PL: Przymus Odwrócenia
765. [Słowo kluczowe [ReCompulsion] — opis] 매 턴 시작 시 정신력 15 회복
   źródło: BattleKeywords.json :: dataList[id=ReCompulsion].desc
   limit: do 120 znaków
   EN: Heal 15 SP at every Turn Start
   PL: Na początku każdej tury odzyskuje 15 pkt Poczytalności
766. [Słowo kluczowe [IndigoResultUp] — nazwa] 오만 위력 증가
   źródło: BattleKeywords.json :: dataList[id=IndigoResultUp].name
   kontekst: identyfikator tagu w tekstach: `[IndigoResultUp]`
   limit: do 40 znaków
   EN: Pride Power Up
   PL: Wzrost Mocy Pychy
767. [Słowo kluczowe [IndigoResultUp] — opis] 한 턴 동안 오만 속성 스킬의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=IndigoResultUp].desc
   limit: do 120 znaków
   EN: Pride Skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności typu Pycha rośnie o wartość efektu
768. [Słowo kluczowe [BladeResultUpTier1] — nazwa] 본국검 - 세법 전수
   źródło: BattleKeywords.json :: dataList[id=BladeResultUpTier1].name
   kontekst: identyfikator tagu w tekstach: `[BladeResultUpTier1]`
   limit: do 50 znaków
   EN: Sword of the Homeland - Rending
   PL: Ojczysta Szermierka - Nauka Cięcia
769. [Słowo kluczowe [BladeResultUpTier1] — opis] 이번 턴 동안 스킬 1의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=BladeResultUpTier1].desc
   limit: do 120 znaków
   EN: Skill 1 gains Final Power by the effect’s Count for this turn.
   PL: W tej turze moc końcowa Umiejętności 1 rośnie o wartość efektu
770. [Słowo kluczowe [BladeResultUpTier2] — nazwa] 본국검 - 자법 전수
   źródło: BattleKeywords.json :: dataList[id=BladeResultUpTier2].name
   kontekst: identyfikator tagu w tekstach: `[BladeResultUpTier2]`
   limit: do 50 znaków
   EN: Sword of the Homeland - Penetrating
   PL: Ojczysta Szermierka - Nauka Pchnięcia
771. [Słowo kluczowe [BladeResultUpTier2] — opis] 이번 턴 동안 스킬 2의 최종 위력이 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=BladeResultUpTier2].desc
   limit: do 120 znaków
   EN: Skill 2 gains Final Power by the effect’s Count for this turn.
   PL: W tej turze moc końcowa Umiejętności 2 rośnie o wartość efektu
772. [Słowo kluczowe [SwordPlayOfTheHomeland] — nazwa] 본국검술
   źródło: BattleKeywords.json :: dataList[id=SwordPlayOfTheHomeland].name
   kontekst: identyfikator tagu w tekstach: `[SwordPlayOfTheHomeland]`
   limit: do 40 znaków
   EN: Swordplay of the Homeland
   PL: Ojczysta Szermierka
773. [Słowo kluczowe [SwordPlayOfTheHomeland] — opis] - 스킬 사용 시 호흡이 5 이상이면, 스킬 1, 2의 코인 위력 +(3/코인 수, 최소 1), 크리티컬 피해량 +(30/코인수)%\n- 스킬 사용 시 호흡이 7 이상이면, 스킬 3의 피해량 +(30/코인 수)%, 크리티컬 피해량 +(50/코인수)%
   źródło: BattleKeywords.json :: dataList[id=SwordPlayOfTheHomeland].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When at 5+ Poise, upon Skill use, Skill 1 and Skill 2 gain Coin Power +(3/# of Coins, minimum 1) and deal +(30/# of Coins)% damage on Critical Hit\n- When at 7+ Poise, upon Skill use, Skill 3 deals +(30/# of Coins)% damage and deals +(50/# of Coins)% damage on Critical Hit
   PL: - Jeśli przy użyciu umiejętności Oddech wynosi co najmniej 5: moc monety Umiejętności 1 i 2 +(3/liczba monet, min. 1), obrażenia krytyczne +(30/liczba monet)%\n- Jeśli przy użyciu umiejętności Oddech wynosi co najmniej 7: obrażenia Umiejętności 3 +(30/liczba monet)%, obrażenia krytyczne +(50/liczba monet)%
774. [Słowo kluczowe [SwordPlayOfTheMemorial] — nazwa] 추모
   źródło: BattleKeywords.json :: dataList[id=SwordPlayOfTheMemorial].name
   kontekst: identyfikator tagu w tekstach: `[SwordPlayOfTheMemorial]`
   limit: do 40 znaków
   EN: Remembrance
   PL: Ku Pamięci
775. [Słowo kluczowe [SwordPlayOfTheMemorial] — opis] - 스킬 사용 시 호흡이 5 이상이면, 스킬 1, 2의 코인 위력 +(3/코인 수, 최소 1), 크리티컬 피해량 +(30/코인수)%\n- 스킬 사용 시 호흡이 7 이상이면, 스킬 3의 피해량 +(30/코인 수)%, 크리티컬 피해량 +(50/코인수)%
   źródło: BattleKeywords.json :: dataList[id=SwordPlayOfTheMemorial].desc
   (powtórzenie elementu 773 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
776. [Słowo kluczowe [RedApricotBlossom] — nazwa] 홍매화
   źródło: BattleKeywords.json :: dataList[id=RedApricotBlossom].name
   kontekst: identyfikator tagu w tekstach: `[RedApricotBlossom]`
   limit: do 40 znaków
   EN: Red Plum Blossom
   PL: Czerwony Kwiat Śliwy
777. [Słowo kluczowe [RedApricotBlossom] — opis] - 특수 출혈\n- 최댓값: 10\n- 메인 타겟이면 피격 시 크리티컬 발동 확률 +10%\n- 크리티컬로 피격 시 수치의 절반만큼 출혈을 얻고, 받는 크리티컬 피해량이 (수치x3)% 증가\n- 피격 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=RedApricotBlossom].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Unique Bleed\n- Max value: 10\n- +10% chance for this unit to be Critically Hit if this unit is the main target\n- When struck by a Critical Hit, gain Bleed equal to the half of the value and take +(value x 3)% damage on Critical Hit\n- Reduce value by 1 when hit
   PL: - Specjalne Krwawienie\n- Maks. wartość: 10\n- Jeśli cel jest głównym celem, szansa na trafienie go krytycznie +10%\n- Po trafieniu krytycznym zyskuje Krwawienie równe połowie wartości, a otrzymywane obrażenia krytyczne rosną o (wartość x 3)%\n- Po przyjęciu ciosu maleje o 1
778. [Słowo kluczowe [RedApricotBlossom] — podsumowanie] 피격 시 크리티컬 발동 확률, 받는 크리티컬 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=RedApricotBlossom].summary
   limit: do 120 znaków
   EN: Higher chance to be Critically Hit; take more damage upon Critical Hit
   PL: Większa szansa na przyjęcie trafienia krytycznego i większe obrażenia krytyczne
779. [Słowo kluczowe [VibrationCollapse] — nazwa] 진동 - 붕괴
   źródło: BattleKeywords.json :: dataList[id=VibrationCollapse].name
   kontekst: identyfikator tagu w tekstach: `[VibrationCollapse]`
   limit: do 40 znaków
   EN: Tremor - Decay
   PL: Drżenie - Rozpad
780. [Słowo kluczowe [VibrationCollapse] — opis] 대상의 진동 위력 4 당 방어 레벨 1 감소\n진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n턴 종료 후 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords.json :: dataList[id=VibrationCollapse].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Lose 1 Defense Level for every 4 Tremor Potency on self\nWhen Hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\nTurn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raises or reduces Tremor Potency/Count)
   PL: Za każde 4 punkty mocy Drżenia celu poziom obrony maleje o 1\nPo trafieniu umiejętnością z Wybuchem Drżenia otrzymuje obrażenia przełamania równe mocy efektu\nPo turze licznik -1\n(efekty zwiększające i zmniejszające moc i licznik Drżenia działają tak samo)
781. [Słowo kluczowe [EchoOfMansion] — nazwa] 저택의 메아리
   źródło: BattleKeywords.json :: dataList[id=EchoOfMansion].name
   kontekst: identyfikator tagu w tekstach: `[EchoOfMansion]`
   limit: do 40 znaków
   EN: Echoes of the Manor
   PL: Echo Dworu
782. [Słowo kluczowe [EchoOfMansion] — opis] - 스킬, 코인의 효과로 침잠 위력이나 횟수가 부여될 때, 50% 확률로 침잠 횟수 1 증가\n- 정신력이 있는 대상인 경우, 패닉 유형이 '저택의 메아리'로 변경되고, 패닉이 되면 다음 턴에 자신을 제외한 같은 팀의 무작위 캐릭터 2명에게 저택의 메아리 2 부여\n- 정신력이 없는 대상인 경우, 앞면이 나올 확률 -10%\n- 턴 종료 시 1 감소\n- 이 효과는 합산되지 않고, 갱신됨.\n- 패닉 유형을 변경할 수 없는 일부 정신력이 있는 적에게는 정신력이 없는 대상의 효과가 적용됨.
   źródło: BattleKeywords.json :: dataList[id=EchoOfMansion].desc
   limit: do 680 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - 50% chance to gain +1 Sinking Count when gaining Sinking Potency or Count from Skill or Coin effects\n- SP Units: Change Panic Type to Echoes of the Manor. When this unit Panics, inflict 2 Echoes of the Manor to 2 random other allies of this unit next turn\n- Non-SP Units: -10% chance to flip Heads\n- Reduced by 1 at Turn End\nThis effect is not cumulative; inflicting it will replace the current value with the inflicted value.\n※ Apply the "Non-SP Units" conditional to certain enemies that have SP but can't change their Panic Types.
   PL: - Gdy efekt umiejętności lub monety nakłada moc albo licznik Zatonięcia, z 50% szans licznik Zatonięcia rośnie o 1\n- U celów z Poczytalnością typ paniki zmienia się na ‘Echo Dworu’; po wpadnięciu w panikę w następnej turze nakłada Echo Dworu 2 na 2 losowe inne postacie ze swojej drużyny\n- U celów bez Poczytalności szansa na orła -10%\n- Na koniec tury maleje o 1\n- Ten efekt się nie sumuje, lecz jest zastępowany nową wartością.\n- U niektórych wrogów z Poczytalnością, którym nie można zmienić typu paniki, działa efekt dla celów bez Poczytalności.
783. [Słowo kluczowe [Switch_Vibration] — nazwa] 진폭 변환
   źródło: BattleKeywords.json :: dataList[id=Switch_Vibration].name
   kontekst: identyfikator tagu w tekstach: `[Switch_Vibration]`
   limit: do 40 znaków
   EN: Amplitude Conversion
   PL: Przekształcenie Amplitudy
784. [Słowo kluczowe [Switch_Vibration] — opis] 대상의 진동과 변경된 진동을 다른 유형의 진동으로 변경함.\n변경 시 기존 진동의 위력, 횟수가 유지됨.
   źródło: BattleKeywords.json :: dataList[id=Switch_Vibration].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Converts Tremor or already converted Tremor on target to a different type of Tremor.\nPotency and Count values do not change over the conversion.
   PL: Zmienia Drżenie celu (także już przekształcone) w Drżenie innego rodzaju.\nMoc i licznik dotychczasowego Drżenia zostają zachowane.
785. [Słowo kluczowe [AzureResultUp] — nazwa] 우울 위력 증가
   źródło: BattleKeywords.json :: dataList[id=AzureResultUp].name
   kontekst: identyfikator tagu w tekstach: `[AzureResultUp]`
   limit: do 40 znaków
   EN: Gloom Power Up
   PL: Wzrost Mocy Przygnębienia
786. [Słowo kluczowe [AzureResultUp] — opis] 이번 턴 동안 우울 속성 스킬의 최종 위력 수치만큼 증가
   źródło: BattleKeywords.json :: dataList[id=AzureResultUp].desc
   limit: do 120 znaków
   EN: Gloom Skills gain final Power by the effect’s Count for one turn.
   PL: Na 1 turę moc końcowa umiejętności typu Przygnębienie rośnie o wartość efektu
787. [Słowo kluczowe [VibrationCrack] — nazwa] 진동 - 균열
   źródło: BattleKeywords.json :: dataList[id=VibrationCrack].name
   kontekst: identyfikator tagu w tekstach: `[VibrationCrack]`
   limit: do 40 znaków
   EN: Tremor - Fracture
   PL: Drżenie - Pęknięcie
788. [Słowo kluczowe [VibrationCrack] — opis] - 흐트러짐 상태가 되었을 때, 자신의 진동 위력과 횟수의 합이 20 이상이면, 흐트러짐 단계 1 증가\n- 해당 효과로 최대 흐트러짐 단계를 초과할 수 없음\n\n진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n턴 종료 후 횟수 1 감소\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords.json :: dataList[id=VibrationCrack].desc
   limit: do 510 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When Staggered, and when the sum of Tremor Potency and Count adds up to 20 or higher, raise Stagger Level by 1\n- Cannot exceed maximum Stagger Level with this effect\n\nWhen hit by attacks that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\nTurn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raises or reduces Tremor Potency/Count)
   PL: - Jeśli przy wpadnięciu w stan przełamania suma mocy i licznika Drżenia na sobie wynosi co najmniej 20, stopień przełamania rośnie o 1\n- Ten efekt nie może przekroczyć maksymalnego stopnia przełamania\n\nPo trafieniu umiejętnością z Wybuchem Drżenia otrzymuje obrażenia przełamania równe mocy efektu\nPo turze licznik -1\n(efekty zwiększające i zmniejszające moc i licznik Drżenia działają tak samo)
789. [Słowo kluczowe [ForwardToTheKing] — nazwa] 왕의 앞으로
   źródło: BattleKeywords.json :: dataList[id=ForwardToTheKing].name
   kontekst: identyfikator tagu w tekstach: `[ForwardToTheKing]`
   limit: do 40 znaków
   EN: Before the King
   PL: Przed Oblicze Króla
790. [Słowo kluczowe [ForwardToTheKing] — opis] 공격 가중치가 1인 자신의 공격 적중 시 코인 결과 값의 50%만큼 동일한 대상이 아닌 공격 가능한 적 중 체력이 가장 낮은 적 2명에게 공격한 스킬의 속성과 같은 속성의 피해를 준다.
   źródło: BattleKeywords.json :: dataList[id=ForwardToTheKing].desc
   limit: do 280 znaków
   EN: When this unit's attack with 1 Atk Weight hits, inflict 50% of the resulting Coin value On Hit as (Affinity/Attack Type of the Attack Skill used to hit) damage against 2 other attackable enemies with the least HP.
   PL: Po trafieniu własnym atakiem z wagą ataku 1 zadaje 2 wrogom z najniższym HP spośród możliwych do zaatakowania, innym niż ten cel, obrażenia tego samego typu co użyta umiejętność, równe 50% wyniku monety.
791. [Słowo kluczowe [ForwardToTheBoundKing] — nazwa] 묶인 왕의 앞으로
   źródło: BattleKeywords.json :: dataList[id=ForwardToTheBoundKing].name
   kontekst: identyfikator tagu w tekstach: `[ForwardToTheBoundKing]`
   limit: do 40 znaków
   EN: Before the King in Binds
   PL: Przed Oblicze Spętanego Króla
792. [Słowo kluczowe [ForwardToTheBoundKing] — opis] 공격 가중치가 1인 자신의 공격 적중 시 코인 결과 값의 100%만큼 동일한 대상이 아닌 공격 가능한 적 중 체력이 가장 낮은 적 2명에게 공격한 스킬의 속성과 같은 속성의 피해를 준다.
   źródło: BattleKeywords.json :: dataList[id=ForwardToTheBoundKing].desc
   limit: do 280 znaków
   EN: When this unit's attack with 1 Atk Weight hits, inflict 100% of the resulting Coin value On Hit as (Affinity/Attack Type of the Attack Skill used to hit) damage against 2 other attackable enemies with the least HP
   PL: Po trafieniu własnym atakiem z wagą ataku 1 zadaje 2 wrogom z najniższym HP spośród możliwych do zaatakowania, innym niż ten cel, obrażenia tego samego typu co użyta umiejętność, równe 100% wyniku monety.
793. [Słowo kluczowe [MarkOfButler] — nazwa] 버.표
   źródło: BattleKeywords.json :: dataList[id=MarkOfButler].name
   kontekst: identyfikator tagu w tekstach: `[MarkOfButler]`
   limit: do 40 znaków
   EN: B.M.
   PL: Z.Kam.
794. [Słowo kluczowe [MarkOfButler] — opis] 이 효과가 있는 대상에게 에드가 가문 치프 버틀러 료슈의 스킬이 강화됨.\n턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=MarkOfButler].desc
   limit: do 150 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Enhances Edgar Family Chief Butler Ryōshū Skills against targets with this effect.\nTurn End: reduce the Count by 1
   PL: Wobec celu z tym efektem umiejętności Ryōshū (Chief Butler Rodu Edgarów) są wzmocnione.\nNa koniec tury maleje o 1
795. [Słowo kluczowe [PreparedMeat] — nazwa] 준비된 고기
   źródło: BattleKeywords.json :: dataList[id=PreparedMeat].name
   kontekst: identyfikator tagu w tekstach: `[PreparedMeat]`
   limit: do 40 znaków
   EN: Prepared Meat
   PL: Przygotowane Mięso
796. [Słowo kluczowe [PreparedMeat] — opis] 조건이 만족되면 턴 종료 시 여왕 요정이 이 캐릭터를 처치함
   źródło: BattleKeywords.json :: dataList[id=PreparedMeat].desc
   limit: do 120 znaków
   EN: If conditions are met, Fairy Queen kills this unit at Turn End
   PL: Jeśli warunki zostaną spełnione, na koniec tury Wróżkowa Królowa zabija tę postać
797. [Słowo kluczowe [Hunger] — nazwa] 굶주림
   źródło: BattleKeywords.json :: dataList[id=Hunger].name
   kontekst: identyfikator tagu w tekstach: `[Hunger]`
   limit: do 40 znaków
   EN: Hunger
   PL: Głód
798. [Słowo kluczowe [Hunger] — opis] 턴 종료 시 준비된 고기가 부여된 아군을 처치하지 못했으면 1 증가\n체력이 75% 미만이면, 2 증가, 체력이 50% 미만이면, 3 증가.\n턴 시작 시 준비된 고기가 부여된 아군을 처치했으면 1 감소.\n이후 수치가 0이면, 공격 위력 감소, 수비 위력 감소를 (이번 턴에 처치한 아군 수 x 3)만큼 얻음.
   źródło: BattleKeywords.json :: dataList[id=Hunger].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End: gain 1 if this unit failed to defeat an ally with Prepared Meat.\nAt 75%- HP, gain 2. At 50%- HP, gain 3.\nTurn Start: lose 1 if this unit defeated an ally with Prepared Meat.\nAt 0 value, gain (# of allies defeated x 3)Attack Power Down and Defense Power Down.
   PL: Jeśli na koniec tury nie udało się zabić sojusznika z Przygotowanym Mięsem, rośnie o 1\nPrzy HP poniżej 75% rośnie o 2, poniżej 50% o 3.\nJeśli na początku tury sojusznik z Przygotowanym Mięsem został zabity, maleje o 1.\nJeśli potem wartość wynosi 0, zyskuje Spadek Mocy Ataku i Spadek Mocy Obrony równe (liczba sojuszników zabitych w tej turze x 3).
799. [Słowo kluczowe [UnstableFeeling] — nazwa] 불안정한 격정
   źródło: BattleKeywords.json :: dataList[id=UnstableFeeling].name
   kontekst: identyfikator tagu w tekstach: `[UnstableFeeling]`
   limit: do 40 znaków
   EN: Volatile Passion
   PL: Niestabilna Namiętność
800. [Słowo kluczowe [UnstableFeeling] — opis] - 공격 적중 시 화상 1 부여\n- 메인 타겟에게 화상이 있으면 최종 위력 +1\n- 수비 스킬을 연결하고 전투를 시작하면, 해당 턴동안 피격 시 공격자에게 화상 1 부여\n- 턴 종료 시 정신력이 (변신 유지 턴 수 x 5)만큼 감소.(최대 정신력 감소량 : 40)
   źródło: BattleKeywords.json :: dataList[id=UnstableFeeling].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Hit, inflict 1 Burn\n- If the main target has Burn, Final Power +1\n- When hit, if this unit had a Defense Skill chained at Combat Start, inflict Burn against the attacker for the turn\n- Turn End: lose (# of turns spent in Volatile E.G.O state x 5) SP. (Max SP loss : 40)
   PL: - Przy trafieniu atakiem nakłada Oparzenie 1\n- Jeśli główny cel ma Oparzenie, moc końcowa +1\n- Po rozpoczęciu walki z podłączoną umiejętnością obronną w tej turze po przyjęciu ciosu nakłada na atakującego Oparzenie 1\n- Na koniec tury Poczytalność maleje o (liczba tur w przemianie x 5). (Maks. spadek Poczytalności: 40)
801. [Słowo kluczowe [VibrationEcho] — nazwa] 진동 - 반향
   źródło: BattleKeywords.json :: dataList[id=VibrationEcho].name
   kontekst: identyfikator tagu w tekstach: `[VibrationEcho]`
   limit: do 40 znaków
   EN: Tremor - Reverb
   PL: Drżenie - Pogłos
802. [Słowo kluczowe [VibrationEcho] — opis] - 진동 폭발 시 진동 위력만큼 나태 피해를 입음.\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상.\n- 턴 종료 후 횟수 1 감소.\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords.json :: dataList[id=VibrationEcho].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Tremor Burst, take Sloth damage equal to Tremor Potency on self.\n- When hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency.\n- Turn End: reduce the Count by 1.\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wybuchu Drżenia otrzymuje obrażenia od Lenistwa równe mocy Drżenia.\n- Po trafieniu umiejętnością z Wybuchem Drżenia otrzymuje obrażenia przełamania równe mocy efektu.\n- Po turze licznik -1.\n(efekty zwiększające i zmniejszające moc i licznik Drżenia działają tak samo)
803. [Słowo kluczowe [ShieldManagerCryingToad] — nazwa] 울음 방울
   źródło: BattleKeywords.json :: dataList[id=ShieldManagerCryingToad].name
   kontekst: identyfikator tagu w tekstach: `[ShieldManagerCryingToad]`
   limit: do 40 znaków
   EN: Blubberbubble
   PL: Bulgoczący Bąbel
804. [Słowo kluczowe [ShieldManagerCryingToad] — opis] - 이 효과는 보호막 관리 효과로 취급됨.\n- 턴 종료 시, 1 감소\n- 울음 방울 효과가 적용되는 동안 턴 종료 시 보호막이 사라지지 않음 (피해나 효과에 의해 사라지는 경우는 제외).\n- 울음 방울 효과가 적용된 보호막이 피격을 받아 파괴될 경우, 공격한 대상에게 침잠 위력과 침잠 횟수를 합하여 4만큼 무작위로 부여.\n- 보호막 수치는 중첩 가능하며, 울음 방울 효과가 적용 중인 경우에는 보호막의 수치가 보호막 적용 대상의 최대 체력 60%를 넘을 수 없음.
   źródło: BattleKeywords.json :: dataList[id=ShieldManagerCryingToad].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This effect counts as a 'Shield Management' effect.\n- Turn End: Reduce Count by 1\n- This unit does not lose Shield at Turn End as long as it has the Blubberbubble effect (unless depleted by damage or effect)\n- If the Shield affected by Blubberbubble breaks due to taking damage, inflict 4 Sinking Potency/Count against the attacker. (How much of that '4' value is Potency or Count is randomly determined)\n- This unit can stack their Shield value by using this effect. However, as long as Blubberbubble is in effect, the Shield value cannot exceed 60% of this unit's Max HP.
   PL: - Ten efekt liczy się jako efekt zarządzania Tarczą.\n- Na koniec tury maleje o 1\n- Dopóki działa Bulgoczący Bąbel, Tarcza nie znika na koniec tury (nie dotyczy utraty przez obrażenia lub efekty).\n- Gdy Tarcza objęta Bulgoczącym Bąblem pęknie od ciosu, nakłada na atakującego losowo rozdzielone moc i licznik Zatonięcia o łącznej wartości 4.\n- Wartość Tarczy może się kumulować, ale dopóki działa Bulgoczący Bąbel, nie może przekroczyć 60% maks. HP jednostki z Tarczą.
805. [Słowo kluczowe [VibrationContinue] — nazwa] 진동 - 영속
   źródło: BattleKeywords.json :: dataList[id=VibrationContinue].name
   kontekst: identyfikator tagu w tekstach: `[VibrationContinue]`
   limit: do 40 znaków
   EN: Tremor - Everlasting
   PL: Drżenie - Wieczność
806. [Słowo kluczowe [VibrationContinue] — opis] - 스킬, 코인 효과로 진동 폭발 시 자신의 (진동 위력)% 확률로 진동 폭발 1회 추가 발동. (최대 50%)\n- 스킬, 코인 효과로 진동 폭발 시 자신의 (진동 횟수)% 확률로 진동 폭발 1회 추가 발동. (최대 50%)\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소.\n(진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords.json :: dataList[id=VibrationContinue].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - When hit by Skills or Coin effects that trigger Tremor Burst, (Tremor Potency on self)% chance to trigger an additional Tremor Burst. (max 50%)\n- When hit by Skills or Coin effects that trigger Tremor Burst, (Tremor Count on self)% chance to trigger an additional Tremor Burst. (max 50%)\n- When hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n(Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Przy Wybuchu Drżenia od umiejętności lub monety z szansą (moc Drżenia)% na sobie następuje 1 dodatkowy Wybuch Drżenia. (Maks. 50%)\n- Przy Wybuchu Drżenia od umiejętności lub monety z szansą (licznik Drżenia)% na sobie następuje 1 dodatkowy Wybuch Drżenia. (Maks. 50%)\n- Po trafieniu umiejętnością z Wybuchem Drżenia otrzymuje obrażenia przełamania równe mocy efektu\n- Na koniec tury licznik -1.\n(efekty zwiększające i zmniejszające moc i licznik Drżenia działają tak samo)
807. [Słowo kluczowe [TimeSuspend] — nazwa] 시간 유예
   źródło: BattleKeywords.json :: dataList[id=TimeSuspend].name
   kontekst: identyfikator tagu w tekstach: `[TimeSuspend]`
   limit: do 40 znaków
   EN: Time Moratorium
   PL: Odroczenie Czasu
808. [Słowo kluczowe [TimeSuspend] — opis] - 이 효과가 있는 동안 모든 피해를 받지 않고 저장함\n- 전투 종료 시 횟수가 1이면, 저장된 피해량의 (100 + 위력 x 15)%만큼 나태 피해를 입히고 위력만큼 진동 폭발\n- 턴 종료 시 위력 1 증가, 횟수 1 감소\n- 시간 유예가 적용된 대상에게 시간 유예를 추가로 부여 시, 시간 유예의 나태 피해와 진동 폭발 효과가 즉시 발동하고 버프 해제
   źródło: BattleKeywords.json :: dataList[id=TimeSuspend].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Does not take any damage as long as this effect is active; store all damage received instead\n- Combat End: If there is only 1 Count left of this effect, the effect triggers Tremor Burst (Stack) times after dealing (100 + (Stack x 15))% of stored damage as Sloth damage\n- Turn End: Gain 1 Stack and lose 1 Count\n- The Time Moratorium will immediately expire after triggering the Tremor Burst and the Sloth damage effect if another instance of Time Moratorium is inflicted on a unit that has Time Moratorium.
   PL: - Dopóki działa ten efekt, nie otrzymuje żadnych obrażeń, lecz je magazynuje\n- Jeśli na koniec walki licznik wynosi 1, zadaje obrażenia od Lenistwa równe (100 + moc x 15)% zmagazynowanych obrażeń i wywołuje Wybuch Drżenia tyle razy, ile wynosi moc\n- Na koniec tury moc +1, licznik -1\n- Po ponownym nałożeniu Odroczenia Czasu na cel z tym efektem obrażenia od Lenistwa i Wybuch Drżenia z Odroczenia Czasu aktywują się natychmiast, a efekt znika
809. [Słowo kluczowe [TimeRentalTwoPersonality] — nazwa] 시간 대여
   źródło: BattleKeywords.json :: dataList[id=TimeRentalTwoPersonality].name
   kontekst: identyfikator tagu w tekstach: `[TimeRentalTwoPersonality]`
   limit: do 40 znaków
   EN: Borrowed Time
   PL: Pożyczony Czas
810. [Słowo kluczowe [TimeRentalTwoPersonality] — opis] 턴 종료 시 횟수가 2 이상이면,\n- 다음 턴에 신속, 합 위력 증가, 취약을 (시간 대여 횟수 - 1)만큼 얻음.\n- 다음 턴에 얻을 신속보다 속박이 많을 경우, 다음 턴 시작 시 시간 대여 해제, 흐트러짐 상태가 됨\n턴 종료 시 횟수가 1이면, 다음 턴에 속박을 (시간 대여 위력 - 1) X 2만큼 얻음\n턴 종료 시 위력 1 증가, 횟수 1 감소
   źródło: BattleKeywords.json :: dataList[id=TimeRentalTwoPersonality].desc
   limit: do 450 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Turn End at 2+ Count:\n- Gain (Borrowed Time Count - 1) Haste, Clash Power Up, and Fragile next turn\n- If this unit is set to gain more Bind than Haste next turn, the Borrowed Time effect expires at the next Turn Start, and this unit gets Staggered\n\nTurn End: At 1 Count, gain 2(Borrowed Time Stack - 1) Bind next turn\nTurn End: Gain 1 Stack, lose 1 Count
   PL: Jeśli na koniec tury licznik wynosi co najmniej 2:\n- W następnej turze zyskuje Przyspieszenie, Wzrost Siły Starcia i Podatność o wartości (licznik Pożyczonego Czasu - 1).\n- Jeśli Spętania jest więcej niż Przyspieszenia do zyskania w następnej turze, na jej początku Pożyczony Czas znika, a jednostka wpada w stan przełamania\nJeśli na koniec tury licznik wynosi 1, w następnej turze zyskuje Spętanie równe (moc Pożyczonego Czasu - 1) x 2\nNa koniec tury moc +1, licznik -1
811. [Słowo kluczowe [VibrationChainPersonality] — nazwa] 진동 - 사슬
   źródło: BattleKeywords.json :: dataList[id=VibrationChainPersonality].name
   kontekst: identyfikator tagu w tekstach: `[VibrationChainPersonality]`
   limit: do 40 znaków
   EN: Tremor - Chain
   PL: Drżenie - Łańcuch
812. [Słowo kluczowe [VibrationChainPersonality] — opis] - 진동 위력 10 당 합 위력 1 감소 (최대 3)\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords.json :: dataList[id=VibrationChainPersonality].desc
   limit: do 380 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Lose 1 Clash Power for every 10 Tremor Potency on self (max 3)\n- When Hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Za każde 10 punktów mocy Drżenia siła starcia -1 (maks. 3)\n- Po trafieniu umiejętnością z Wybuchem Drżenia otrzymuje obrażenia przełamania równe mocy efektu\n- Na koniec tury licznik -1\n- (efekty zwiększające i zmniejszające moc i licznik Drżenia działają tak samo)
813. [Słowo kluczowe [GazePersonality] — nazwa] 경멸의 시선
   źródło: BattleKeywords.json :: dataList[id=GazePersonality].name
   kontekst: identyfikator tagu w tekstach: `[GazePersonality]`
   limit: do 40 znaków
   EN: Gaze of Contempt
   PL: Pogardliwe Spojrzenie
814. [Słowo kluczowe [GazePersonality] — opis] - 최댓값 : 7\n- 경멸의 시선 1당 가하는 피해량 +7%\n- 턴 종료 시 효과 소멸됨\n- 턴 종료 시 경멸의 시선이 7이면, 효과가 소멸되는 대신 다음 턴에 시선의 경멸로 변환됨\n\n[시선의 경멸]\n- 보호 7 얻음\n- 피해량 감소 7 얻음\n- 보유 중인 스킬 슬롯 중 하나의 도발치 20 증가\n- 시선의 경멸이 유지되는 동안 경멸의 시선을 얻을 수 없음\n- 턴 종료 시 효과 소멸됨
   źródło: BattleKeywords.json :: dataList[id=GazePersonality].desc
   limit: do 520 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 7\n- Deal +7% damage for every Gaze of Contempt\n- Turn End: this effect expires\n- Turn End: At 7 Gaze of Contempt value, convert it to Contempt of the Gaze next turn instead of expiring\n\n[Contempt of the Gaze]\n- Gain 7 Protection\n- Gain 7 Damage Down\n- One of this unit's Slots gains +20 Aggro\n- Cannot gain Gaze of Contempt as long as Contempt of the Gaze is active\n- Turn End: this effect expires
   PL: - Maks. wartość: 7\n- Za każdy punkt Pogardliwego Spojrzenia zadawane obrażenia +7%\n- Efekt znika na koniec tury\n- Jeśli na koniec tury Pogardliwe Spojrzenie wynosi 7, zamiast zniknąć zmienia się w następnej turze w Pogardę dla Spojrzenia\n\n[Pogarda dla Spojrzenia]\n- Zyskuje Ochronę 7\n- Zyskuje Spadek Obrażeń 7\n- Prowokacja jednego z posiadanych slotów umiejętności +20\n- Dopóki działa Pogarda dla Spojrzenia, nie można zyskać Pogardliwego Spojrzenia\n- Efekt znika na koniec tury
815. [Słowo kluczowe [ContemptPersonality] — nazwa] 시선의 경멸
   źródło: BattleKeywords.json :: dataList[id=ContemptPersonality].name
   kontekst: identyfikator tagu w tekstach: `[ContemptPersonality]`
   limit: do 40 znaków
   EN: Contempt of the Gaze
   PL: Pogarda dla Spojrzenia
816. [Słowo kluczowe [ContemptPersonality] — opis] - 보호 7 얻음\n- 피해량 감소 7 얻음\n- 보유 중인 스킬 슬롯 중 하나의 도발치 20 증가\n- 시선의 경멸이 유지되는 동안 경멸의 시선을 얻을 수 없음\n- 턴 종료 시 효과 소멸됨
   źródło: BattleKeywords.json :: dataList[id=ContemptPersonality].desc
   limit: do 250 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Gain 7 Protection\n- Gain 7 Damage Down\n- One of this unit's Skill Slots gains +20 Aggro\n- Cannot gain Gaze of Contempt as long as Contempt of the Gaze is active\n- Turn End: this effect expires
   PL: - Zyskuje Ochronę 7\n- Zyskuje Spadek Obrażeń 7\n- Prowokacja jednego z posiadanych slotów umiejętności +20\n- Dopóki działa Pogarda dla Spojrzenia, nie można zyskać Pogardliwego Spojrzenia\n- Efekt znika na koniec tury
817. [Słowo kluczowe [KnowledgeTraining] — nazwa] 지식 단련
   źródło: BattleKeywords.json :: dataList[id=KnowledgeTraining].name
   kontekst: identyfikator tagu w tekstach: `[KnowledgeTraining]`
   limit: do 40 znaków
   EN: Erudition
   PL: Hartowanie Wiedzy
818. [Słowo kluczowe [KnowledgeTraining] — opis] - 최댓값 : 6\n- 스킬을 버릴 때 자신의 최대 체력의 (지식 단련 x 1.5)%만큼의 보호막을 얻음 (턴 당 1회)\n- 탐구한 지식이 2 이상인 상태에서 스킬을 버릴 때, 합 위력 증가 1 얻음 (턴 당 1회)\n- 적에게 공격 스킬로 피격받아 체력 피해를 입을 때마다 1 감소\n- 흐트러질 시 효과 소멸됨
   źródło: BattleKeywords.json :: dataList[id=KnowledgeTraining].desc
   limit: do 390 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 6\n- When Discarding a Skill, gain (Erudition x 1.5)% of this unit's max HP as Shield (once per turn)\n- If this unit Discards a Skill at 2+ Insight, gain 1 Clash Power (once per turn)\n- Reduced by 1 when taking HP damage after getting hit by an enemy's Attack Skill\n- Expires when Staggered
   PL: - Maks. wartość: 6\n- Przy odrzuceniu umiejętności zyskuje Tarczę równą (Hartowanie Wiedzy x 1,5)% maks. HP (1 raz na turę)\n- Przy odrzuceniu umiejętności przy Zgłębionej Wiedzy co najmniej 2 zyskuje Wzrost Siły Starcia 1 (1 raz na turę)\n- Maleje o 1 za każdym razem, gdy po ciosie umiejętnością ataku wroga traci HP\n- Znika po przełamaniu
819. [Słowo kluczowe [BoseProjektil] — nazwa] 찢어진 추억
   źródło: BattleKeywords.json :: dataList[id=BoseProjektil].name
   kontekst: identyfikator tagu w tekstach: `[BoseProjektil]`
   limit: do 40 znaków
   EN: Torn Memory
   PL: Rozdarte Wspomnienia
820. [Słowo kluczowe [BoseProjektil] — opis] - 최댓값 : 7\n- 특정 스킬에 사용됨
   źródło: BattleKeywords.json :: dataList[id=BoseProjektil].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value : 7\n- Used for certain Skills
   PL: - Maks. wartość: 7\n- Używany przez określone umiejętności
821. [Słowo kluczowe [ChargeLoad] — nazwa] 부하
   źródło: BattleKeywords.json :: dataList[id=ChargeLoad].name
   kontekst: identyfikator tagu w tekstach: `[ChargeLoad]`
   limit: do 40 znaków
   EN: Load
   PL: Obciążenie
822. [Słowo kluczowe [ChargeLoad] — opis] - 최댓값 : 6\n- 충전 횟수를 소모한 공격 스킬의 피해량이 수치당 2.5% 증가. (최대 15%)\n- 효과가 부여된 대상이 W사 직원이면, 수치당 5% 증가로 적용됨. (최대 30%)\n- 턴 종료시 소멸
   źródło: BattleKeywords.json :: dataList[id=ChargeLoad].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value : 6\n- Attack Skills that consumed Charge Count deal +2.5% damage for every value on self (max 15%)\n- If the affected unit is a W Corp. employee., deal +5% damage for every value instead (max 30%)\n- Turn End: this effect expires
   PL: - Maks. wartość: 6\n- Obrażenia umiejętności ataku, które zużyły licznik Ładunku, rosną o 2,5% za każdy punkt wartości. (Maks. 15%)\n- Jeśli jednostka z efektem to pracownik W Corp., 5% za punkt wartości. (Maks. 30%)\n- Znika na koniec tury
823. [Słowo kluczowe [PhotoElectricity] — nazwa] 광전
   źródło: BattleKeywords.json :: dataList[id=PhotoElectricity].name
   kontekst: identyfikator tagu w tekstach: `[PhotoElectricity]`
   limit: do 40 znaków
   EN: Photoelectricity
   PL: Fotoelektryczność
824. [Słowo kluczowe [PhotoElectricity] — opis] 최댓값 : 3\n피격 시 공격자의 충전 횟수가 수치만큼 증가 (스킬당 1회)\n- 공격자의 충전 횟수가 5 이하면, 충전 횟수 3 추가로 얻음\n턴 종료 시 효과 소멸됨
   źródło: BattleKeywords.json :: dataList[id=PhotoElectricity].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Max Value: 3\nWhen this unit is hit, the Attacker gains Charge Count equal to the value (once per Skill)\n- If the Attacker has 5- Charge Count, they gain +3 additional Charge Count\nTurn End: this effect expires
   PL: Maks. wartość: 3\nPo przyjęciu ciosu licznik Ładunku atakującego rośnie o wartość efektu (1 raz na umiejętność)\n- Jeśli licznik Ładunku atakującego wynosi 5 lub mniej, zyskuje jeszcze 3\nEfekt znika na koniec tury
825. [Słowo kluczowe [Coffin] — nazwa] 관
   źródło: BattleKeywords.json :: dataList[id=Coffin].name
   kontekst: identyfikator tagu w tekstach: `[Coffin]`
   limit: do 40 znaków
   EN: Coffin
   PL: Trumna
826. [Słowo kluczowe [Coffin] — opis] - 최대 10\n- 턴 종료 시 다음 턴에\n3당 피해량 증가 2 얻음 (최대 6)\n4당 속도 최솟값 1 증가 (최대 2)\n5당 합 위력 증가 1 얻음 (최대 2)
   źródło: BattleKeywords.json :: dataList[id=Coffin].desc
   limit: do 280 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- At Turn End:\n  - Gain 2 Damage Up next turn for every 3 Value (max 6)\n  - Raise minimum Speed by 1 next turn for every 4 Value (max 2)\n  - Gain 1 Clash Power Up next turn for every 5 Value (max 2)
   PL: - Maks. 10\n- Na koniec tury na następną turę:\nza każde 3 zyskuje Wzrost Obrażeń 2 (maks. 6)\nza każde 4 minimalna szybkość +1 (maks. 2)\nza każde 5 zyskuje Wzrost Siły Starcia 1 (maks. 2)
827. [Słowo kluczowe [WildHunt] — nazwa] 와일드헌트
   źródło: BattleKeywords.json :: dataList[id=WildHunt].name
   kontekst: identyfikator tagu w tekstach: `[WildHunt]`
   limit: do 40 znaków
   EN: Wild Hunt
   PL: Wild Hunt
828. [Słowo kluczowe [WildHunt] — opis] - 처음 부여받은 턴동안 체력이 1 남고 턴 종료 시 전체 체력의 50%만큼 체력 회복, 정신력이 0으로 초기화됨.\n- 사망시, 가장 적은 E.G.O 자원을 1 얻음\n- 공격에 의해 사망시, 마지막으로 자신을 공격한 대상에게 침잠 3 부여\n- 부활한 턴 종료시 사망
   źródło: BattleKeywords.json :: dataList[id=WildHunt].desc
   limit: do 470 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - In the same turn this unit gained Wild Hunt for the first time, always have 1 remaining HP; "revive"(heal 50% HP and reset SP to 0) this unit at Turn End.\n- On death, gain 1 E.G.O resource for the least-owned E.G.O resource\n- If this unit is killed by an attack, inflict 3 Sinking against the last attacker\n- Dies at the end of the same turn this unit was revived in
   PL: - W turze pierwszego otrzymania efektu HP nie spada poniżej 1, a na koniec tury odzyskuje 50% maks. HP i Poczytalność wraca do 0.\n- Po śmierci zyskuje 1 zasób E.G.O najmniej zgromadzonego typu\n- Po śmierci od ataku nakłada Zatonięcie 3 na ostatniego atakującego\n- Umiera na koniec tury, w której następuje wskrzeszenie
829. [Słowo kluczowe [NightPathfinding] — nazwa] 듀라한
   źródło: BattleKeywords.json :: dataList[id=NightPathfinding].name
   kontekst: identyfikator tagu w tekstach: `[NightPathfinding]`
   limit: do 40 znaków
   EN: Dullahan
   PL: Dullahan
830. [Słowo kluczowe [NightPathfinding] — opis] - 최대 3\n- 공격 레벨 3 증가\n- 방어 레벨 3 감소\n- 속도 최솟값, 최댓값 1 증가\n- 턴 종료 시, 다음 턴에 1 얻음 (단, 자신의 정신력이 -25 이하면 제거)\n- 턴 종료 시 듀라한이 있으면, 자신의 정신력이 (15 - (관 수치/2))만큼 감소 (최소 10)
   źródło: BattleKeywords.json :: dataList[id=NightPathfinding].desc
   limit: do 340 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 3\n- Gain 3 Offense Level\n- Lose 3 Defense Level\n- Raise Min & Max Speed values by 1\n- Turn End: Gain 1 Dullahan next turn (At -25 SP or less, however, completely lose Dullahan)\n- Turn End: If this unit has Dullahan, lose (15 - (Coffin/2)) SP. (min 10)
   PL: - Maks. 3\n- Poziom ataku +3\n- Poziom obrony -3\n- Minimalna i maksymalna szybkość +1\n- Na koniec tury zyskuje 1 na następną turę (przy własnej Poczytalności -25 lub mniejszej efekt zostaje usunięty)\n- Jeśli na koniec tury ma Dullahana, traci (15 - (wartość Trumny/2)) pkt Poczytalności (min. 10)
831. [Słowo kluczowe [WanderingFootsteps] — nazwa] 다가오는 파탄
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps].name
   kontekst: identyfikator tagu w tekstach: `[WanderingFootsteps]`
   limit: do 40 znaków
   EN: Impending Ruin
   PL: Nadchodząca Ruina
832. [Słowo kluczowe [WanderingFootsteps] — opis] - 정신력이 있는 대상인 경우, 패닉 유형이 '파탄'으로 변경됨.\n(파탄: 사기저하가 되면, 매 턴 종료 시 침잠 3 얻음. 자신의 합 위력 -1\n패닉이 되면 매 턴 종료시 침잠 5 얻음, 침잠 횟수 3 증가. 자신의 합 위력 -2)\n- 정신력이 없는 대상인 경우, 앞면이 나올 확률 -10%\n- 턴 종료 시 1 감소\n- 이 효과는 합산되지 않고, 갱신됨.\n- 패닉 유형을 변경할 수 없는 일부 정신력이 있는 적에게는 정신력이 없는 대상의 효과가 적용됨.
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps].desc
   limit: do 670 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - SP Units: change their Panic Type to "Ruin".\n(Ruin: When this unit enters Low Morale state, gain 3 Sinking at every Turn End and lose 1 Clash Power. When this unit Panics, gain 5 Sinking and 3 Sinking Count at every Turn End and lose 2 Clash Power)\n- Non-SP Units: -10% chance to flip Heads\n- Reduced by 1 at Turn End\n- This effect is not cumulative; inflicting it will replace the current value with the inflicted value.\n※ Apply the "Non-SP Units" conditional to certain enemies that have SP but can't change their Panic Types.
   PL: - U celów z Poczytalnością typ paniki zmienia się na ‘Ruina’.\n(Ruina: przy niskim morale na koniec każdej tury zyskuje Zatonięcie 3, własna siła starcia -1\nPrzy panice na koniec każdej tury zyskuje Zatonięcie 5, licznik Zatonięcia +3, własna siła starcia -2)\n- U celów bez Poczytalności szansa na orła -10%\n- Na koniec tury maleje o 1\n- Ten efekt się nie sumuje, lecz jest zastępowany nową wartością.\n- U niektórych wrogów z Poczytalnością, którym nie można zmienić typu paniki, działa efekt dla celów bez Poczytalności.
833. [Słowo kluczowe [WanderingFootsteps_Main] — nazwa] 다가오는 파탄
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps_Main].name
   kontekst: identyfikator tagu w tekstach: `[WanderingFootsteps_Main]`
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
834. [Słowo kluczowe [WanderingFootsteps_Main] — opis] - 정신력이 있는 대상인 경우, 패닉 유형이 '파탄'으로 변경됨\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps_Main].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - SP Units: Change their Panic Type to 'Ruin'\n- Reduced by 1 at Turn End
   PL: - U celów z Poczytalnością typ paniki zmienia się na ‘Ruina’\n- Na koniec tury maleje o 1
835. [Słowo kluczowe [WanderingFootsteps_Sub] — nazwa] 다가오는 파탄
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps_Sub].name
   kontekst: identyfikator tagu w tekstach: `[WanderingFootsteps_Sub]`
   (powtórzenie elementu 831 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
836. [Słowo kluczowe [WanderingFootsteps_Sub] — opis] - 앞면이 나올 확률 -10%\n- 턴 종료 시 1 감소
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps_Sub].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - -10% chance to flip Heads\n- Reduced by 1 at Turn End
   PL: - Szansa na orła -10%\n- Na koniec tury maleje o 1
837. [Słowo kluczowe [WanderingFootsteps_LowMorale] — nazwa] 파탄
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps_LowMorale].name
   kontekst: identyfikator tagu w tekstach: `[WanderingFootsteps_LowMorale]`
   limit: do 40 znaków
   EN: Ruin
   PL: Ruina
838. [Słowo kluczowe [WanderingFootsteps_LowMorale] — opis] - 사기 저하\n- 자신의 합 위력 -1. 매 턴 종료시 침잠 3 얻음
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps_LowMorale].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Low Morale\n- Clash Power -1 on self. Gain 3 Sinking at every Turn End
   PL: - Niskie morale\n- Własna siła starcia -1. Na koniec każdej tury zyskuje Zatonięcie 3
839. [Słowo kluczowe [WanderingFootsteps_LowMorale] — podsumowanie] 자신의 합 위력 -1. 매 턴 종료시 침잠 3 얻음
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps_LowMorale].summary
   limit: do 120 znaków
   EN: Clash Power -1 on self. Gain 3 Sinking at every Turn End
   PL: Siła starcia -1. Na koniec każdej tury zyskuje Zatonięcie 3
840. [Słowo kluczowe [WanderingFootsteps_Panic] — nazwa] 파탄
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps_Panic].name
   kontekst: identyfikator tagu w tekstach: `[WanderingFootsteps_Panic]`
   (powtórzenie elementu 837 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
841. [Słowo kluczowe [WanderingFootsteps_Panic] — opis] - 패닉\n- 자신의 합 위력 -2. 매 턴 종료시 침잠 5 얻음, 침잠 횟수 3 증가
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps_Panic].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Panic\n- Clash Power -2 on self. Gain 5 Sinking and +3 Sinking Count at every Turn End
   PL: - Panika\n- Własna siła starcia -2. Na koniec każdej tury zyskuje Zatonięcie 5, licznik Zatonięcia +3
842. [Słowo kluczowe [WanderingFootsteps_Panic] — podsumowanie] 자신의 합 위력 -2. 매 턴 종료시 침잠 5 얻음, 침잠 횟수 3 증가
   źródło: BattleKeywords.json :: dataList[id=WanderingFootsteps_Panic].summary
   limit: do 120 znaków
   EN: Clash Power -2 on self. Gain 5 Sinking and +3 Sinking Count at every Turn End
   PL: Siła starcia -2. Na koniec każdej tury zyskuje Zatonięcie 5, licznik Zatonięcia +3
843. [Słowo kluczowe [UninvitedGuestPersonality] — nazwa] 초청받지 않은 자
   źródło: BattleKeywords.json :: dataList[id=UninvitedGuestPersonality].name
   kontekst: identyfikator tagu w tekstach: `[UninvitedGuestPersonality]`
   limit: do 40 znaków
   EN: The Uninvited
   PL: Nieproszony Gość
844. [Słowo kluczowe [UninvitedGuestPersonality] — opis] - 최대 2\n- 사망 시 마지막 공격자의 정신력 3 회복, 이 효과가 효과를 보유하지 않은 무작위 아군에게 2로 옮겨감.\n- 자신의 침잠 1당 받는 피해량 +0.5% (최대 10%, 집중 전투일 경우 부위마다 별도로 판정)\n- 턴 종료시 1 감소
   źródło: BattleKeywords.json :: dataList[id=UninvitedGuestPersonality].desc
   limit: do 350 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 2\n- Upon death, the last attacker heals 3 SP; then, a random ally without this effect gains 2 Stacks of this effect.\n- Take +0.5% damage for every Sinking on self (max 10%; for Focused Encounters, count Sinking on each Part separately)\n- Turn End: reduced by 1
   PL: - Maks. 2\n- Po śmierci ostatni atakujący odzyskuje 3 pkt Poczytalności, a efekt o wartości 2 przechodzi na losowego sojusznika bez tego efektu.\n- Za każdy punkt własnego Zatonięcia otrzymywane obrażenia +0,5% (maks. 10%; w skupionej walce liczone osobno dla każdej części)\n- Na koniec tury maleje o 1
845. [Słowo kluczowe [DevyatDimensionalSack] — nazwa] 딜리버리 캐리어 - 로쟈
   źródło: BattleKeywords.json :: dataList[id=DevyatDimensionalSack].name
   kontekst: identyfikator tagu w tekstach: `[DevyatDimensionalSack]`
   limit: do 40 znaków
   EN: Courier Trunk - Rodion
   PL: Courier Trunk - Rodion
846. [Słowo kluczowe [DevyatDimensionalSack] — opis] - 기본값 : 0\n- 턴 시작 시, 3 얻음\n- 스택은 퇴각 시 사라지지 않고 저장됨\n- 10 이상이면, 속도 최솟값, 최댓값 1 증가\n- 20 이상이면, 합 위력 증가 1, 참격 피해량 증가 1 얻음\n- 30 이상이면,\n· 스킬 사용 시 최대 체력의 (스택/3)%만큼 체력 피해와 (스택/3)만큼의 정신력 피해를 받음\n· 턴 종료 시 최대 체력의 (스택/2)%만큼 체력 피해와 (스택/2)만큼 정신력 피해를 받음 (퇴각 전에 적용됨)
   źródło: BattleKeywords.json :: dataList[id=DevyatDimensionalSack].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Value: 0\n- Turn Start: gain 3 Stack\n- Stack does not expire upon Retreat; it is stored instead\n- At 10+ Stack: raise Min & Max Speed values by 1\n- At 20+ Stack: Gain 1 Clash Power Up and 1 Slash Damage Up\n- At 30+ Stack:\n· On Skill Use, take (Stack/3)% HP damage and (Stack/3) SP damage\n· On Turn End, take (Stack/2)% HP damage and (Stack/2) SP damage (applies before Retreat)
   PL: - Wartość bazowa: 0\n- Na początku tury zyskuje 3\n- Wartość nie znika przy odwrocie, lecz zostaje zachowana\n- Przy 10 lub więcej minimalna i maksymalna szybkość +1\n- Przy 20 lub więcej zyskuje Wzrost Siły Starcia 1 i Wzrost Obrażeń od Cięcia 1\n- Przy 30 lub więcej:\n· przy użyciu umiejętności otrzymuje obrażenia HP równe (wartość/3)% maks. HP i (wartość/3) obrażeń Poczytalności\n· na koniec tury otrzymuje obrażenia HP równe (wartość/2)% maks. HP i (wartość/2) obrażeń Poczytalności (przed odwrotem)
847. [Słowo kluczowe [Retreat] — nazwa] 전략적 휴식 복지 모드
   źródło: BattleKeywords.json :: dataList[id=Retreat].name
   kontekst: identyfikator tagu w tekstach: `[Retreat]`
   limit: do 40 znaków
   EN: Strategic R&R Mode
   PL: Tryb Strategicznego Odpoczynku
848. [Słowo kluczowe [Retreat] — opis] - 턴 종료 시 흐트러짐 상태를 해제하고 전투에서 이탈함 (강제 흐트러짐 제외, 사망으로 처리되지 않음)\n· 연속 전투인 경우, 퇴각 시 대기 인원에게 자신의 슬롯 수를 이전한 뒤 교체되고, 대기 인원 목록의 마지막 순서로 이동 (다음 턴에 교체 가능한 대기 인원이 없으면 이탈함. 복귀 시 퇴각 순서대로 복귀)\n· 전투 복귀 시 자신의 슬롯 수가 1로 초기화, 자신에게 부여된 일부 효과를 제외한 모든 효과 제거, 퇴각 시의 체력과 정신력이 유지됨 (정신력이 0 미만이면, 0으로 초기화)
   źródło: BattleKeywords.json :: dataList[id=Retreat].desc
   limit: do 830 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Turn End: Recover from Stagger and Retreat from the Encounter (excluding forced Staggers; does not count as death)\n· In Chain Battles, give this unit's Slots to a Substituted unit and move to the rearmost place in the Backup units' Deployment order (escape from the Encounter entirely if there are no other Backup Units remaining to swap places with next turn. When returning to battle, return in the order they retreated in)\n· When returning to battle, return with the same amount of HP and SP this unit had when it retreated, and eliminate all effects on self save for a select few (if this unit had less than 0 SP when retreating, reset SP to 0 instead)
   PL: - Na koniec tury wychodzi z przełamania i opuszcza walkę (z wyjątkiem wymuszonego przełamania; nie liczy się jako śmierć)\n· W walkach łańcuchowych przy odwrocie przekazuje swoją liczbę slotów oczekującej jednostce, zostaje zastąpiona i przechodzi na koniec listy oczekujących (jeśli w następnej turze nie ma kto zastąpić, opuszcza walkę. Powroty w kolejności odwrotów)\n· Po powrocie do walki liczba slotów wraca do 1, znikają wszystkie nałożone efekty poza niektórymi, a HP i Poczytalność zostają takie jak przy odwrocie (Poczytalność poniżej 0 wraca do 0)
849. [Słowo kluczowe [DefensiveStance] — nazwa] 방어 태세
   źródło: BattleKeywords.json :: dataList[id=DefensiveStance].name
   kontekst: identyfikator tagu w tekstach: `[DefensiveStance]`
   limit: do 40 znaków
   EN: Defensive Stance
   PL: Postawa Obronna
850. [Słowo kluczowe [DefensiveStance] — opis] - 최댓값: 2\n- 이 효과는 합산되지 않고, 갱신됨\n- 턴 종료 시 1 감소\n- 이 효과를 얻으면 다음 턴에 아래 효과 적용\n· 속도가 최솟값으로 고정됨\n· 방어 레벨 증가 5 얻음\n· (10 / 자신의 슬롯 수)만큼 자신의 각 슬롯 도발치 증가\n· 스킬 지정 시 속도에 관계 없이 공격 대상을 자신으로 변경할 수 있음 (집중 전투 전용)\n· 합 승리시 진동 폭발\n· 피해로 인해 흐트러짐 상태가 되지 않음
   źródło: BattleKeywords.json :: dataList[id=DefensiveStance].desc
   limit: do 690 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 2\n- This effect does not compound in potency; stacking it only extends its duration.\n- Reduced by 1 at Turn End\n- When a unit gains this effect, gain the following effects next turn:\n  · Fix this unit's Speed to its minimum value\n  · Gain 5 Defense Level Up\n  · Each of this unit's Slots gain +(10 / this unit's # of Slots) Aggro\n  · When chaining Skills, this unit can draw enemies' attack toward this unit regardless of Speed (Focused Encounters only)\n  · Upon Clash Win, trigger Tremor Burst\n  · Cannot be Staggered by damage
   PL: - Maks. wartość: 2\n- Efekt się nie sumuje, tylko odnawia\n- Na koniec tury spada o 1\n- Po zyskaniu efektu w następnej turze działa:\n· Szybkość ustalona na minimum\n· Zyskuje Wzrost Poziomu Obrony 5\n· Prowokacja każdego własnego slotu rośnie o (10 / liczba własnych slotów)\n· Przy wyznaczaniu umiejętności może ściągnąć atak wroga na siebie niezależnie od szybkości (tylko skupiona walka)\n· Po wygranym starciu: Wybuch Drżenia\n· Obrażenia nie wywołują przełamania
851. [Słowo kluczowe [CanDuelGuard] — nazwa] 합 가능 가드
   źródło: BattleKeywords.json :: dataList[id=CanDuelGuard].name
   kontekst: identyfikator tagu w tekstach: `[CanDuelGuard]`
   limit: do 40 znaków
   EN: Clashable Guard
   PL: Garda Podejmująca Starcie
852. [Słowo kluczowe [CanDuelGuard] — opis] - 합 승리 시 대상에게 마지막 합 위력만큼 흐트러짐 손상을 입힘.\n- 합 패배 후 피격 시 최종 위력만큼 공격자의 스킬 최종 위력을 감소시킴.\n- 합 패배 시 공격 스킬과의 레벨 차이, 공명으로 인해 최종 위력이 증가하지 않음.
   źródło: BattleKeywords.json :: dataList[id=CanDuelGuard].desc
   limit: do 400 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - On Clash Win: raise the target's Stagger Threshold by this unit's final Clash Power.\n- On Clash Lose: when hit, reduce the attacker's final Skill Power by this unit's Final Power.\n- On Clash Lose: does not gain Final Power from the following sources: Resonance and the Level disparity against the Attack Skill
   PL: - Po wygranym starciu zadaje celowi obrażenia przełamania równe ostatniej sile starcia.\n- Po przegranym starciu i przyjęciu ciosu zmniejsza moc końcową umiejętności atakującego o własną moc końcową.\n- Po przegranym starciu moc końcowa nie rośnie z różnicy poziomów wobec umiejętności ataku ani z rezonansu.
853. [Słowo kluczowe [SuperCoin] — nazwa] 파괴 불가 코인
   źródło: BattleKeywords.json :: dataList[id=SuperCoin].name
   kontekst: identyfikator tagu w tekstach: `[SuperCoin]`
   limit: do 40 znaków
   EN: Unbreakable Coin
   PL: Niezniszczalna Moneta
854. [Słowo kluczowe [SuperCoin] — opis] - 합 패배 시 코인이 파괴되지 않음.\n- 공격 스킬에 해당 코인이 있으면, 피격 후 해당 코인으로 공격함.\n- 합 패배 시 파괴되지 않은 코인은 코인 위력이 1이 됨.
   źródło: BattleKeywords.json :: dataList[id=SuperCoin].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - This coin does not break upon Clash Lose.\n- If an Attack Skill has this Coin, attack with this Coin after getting hit.\n- Upon Clash Lose, fix the Coin Power of the unbroken Coin to 1
   PL: - Po przegranym starciu moneta nie zostaje zniszczona.\n- Jeśli umiejętność ataku ma tę monetę, po otrzymaniu trafienia atakuje nią.\n- Moc monety, która przetrwała przegrane starcie, wynosi 1.
855. [Słowo kluczowe [BloodScissorPersonalityFirst] — nazwa] 핏빛 가위날
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalityFirst].name
   kontekst: identyfikator tagu w tekstach: `[BloodScissorPersonalityFirst]`
   limit: do 40 znaków
   EN: Blood-tinged Scissorblades
   PL: Krwawe Ostrza Nożyc
856. [Słowo kluczowe [BloodScissorPersonalityFirst] — opis] - 최댓값: 10\n- 핏빛 가위날 1단계\n- 핏빛 가위날이 10 이상이면, 핏빛 가위날 II로 전환됨.\n- 핏빛 가위날이 20 이상이면, 핏빛 가위날 III으로 전환됨.\n- 핏빛 가위날이 소모되어, 부족해지면 이전 단계가 됨.\n- 핏빛 가위날은 1 미만으로 감소하지 않음.\n- 핏빛 가위날 II면, 수치에 비례하여 공격 레벨 증가 1, 방어 레벨 감소 1을 얻음\n- 핏빛 가위날 III이면, 수치에 비례하여 공격 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalityFirst].desc
   limit: do 660 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Stage 1 Blood-tinged Scissorblades\n- At 10+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades II.\n- At 20+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- Blood-tinged Scissorblades does not drop below 1.\n- At Blood-tinged Scissorblades II, gain 1 Offense Level Up and 1 Defense Level Down based on the Stack\n- At Blood-tinged Scissorblades III, gain 1 Offense Level Up based on the Stack
   PL: - Maks. wartość: 10\n- Krwawe Ostrza Nożyc, stopień 1\n- Przy Krwawych Ostrzach Nożyc 10 lub więcej zmienia się w Krwawe Ostrza Nożyc II.\n- Przy Krwawych Ostrzach Nożyc 20 lub więcej zmienia się w Krwawe Ostrza Nożyc III.\n- Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.\n- Krwawe Ostrza Nożyc nie spadają poniżej 1.\n- Przy Krwawych Ostrzach Nożyc II zyskuje Wzrost Poziomu Ataku 1 i Spadek Poziomu Obrony 1 proporcjonalnie do wartości\n- Przy Krwawych Ostrzach Nożyc III zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości
857. [Słowo kluczowe [BloodScissorPersonalitySecond] — nazwa] 핏빛 가위날 II
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalitySecond].name
   kontekst: identyfikator tagu w tekstach: `[BloodScissorPersonalitySecond]`
   limit: do 50 znaków
   EN: Blood-tinged Scissorblades II
   PL: Krwawe Ostrza Nożyc II
858. [Słowo kluczowe [BloodScissorPersonalitySecond] — opis] - 최댓값: 20\n- 핏빛 가위날 2단계\n- 턴 시작시 수치 5 당, 공격 레벨 증가 1, 방어 레벨 감소 1 얻음\n- 핏빛 가위날이 10 이상이면, 핏빛 가위날 II로 전환됨.\n- 핏빛 가위날이 20 이상이면, 핏빛 가위날 III으로 전환됨.\n- 핏빛 가위날이 소모되어, 부족해지면 이전 단계가 됨.\n- 핏빛 가위날은 1 미만으로 감소하지 않음.\n- 핏빛 가위날 II면, 수치에 비례하여 공격 레벨 증가 1, 방어 레벨 감소 1을 얻음\n- 핏빛 가위날 III이면, 수치에 비례하여 공격 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalitySecond].desc
   limit: do 760 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 20\n- Stage 2 Blood-tinged Scissorblades\n- Turn Start: gain 1 Offense Level Up and 1 Defense Level Down for every 5 Stack\n- At 10+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades II.\n- At 20+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- Blood-tinged Scissorblades does not drop below 1.\n- At Blood-tinged Scissorblades II, gain 1 Offense Level Up and 1 Defense Level Down based on the Stack\n- At Blood-tinged Scissorblades III, gain 1 Offense Level Up based on the Stack
   PL: - Maks. wartość: 20\n- Krwawe Ostrza Nożyc, stopień 2\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Spadek Poziomu Obrony 1\n- Przy Krwawych Ostrzach Nożyc 10 lub więcej zmienia się w Krwawe Ostrza Nożyc II.\n- Przy Krwawych Ostrzach Nożyc 20 lub więcej zmienia się w Krwawe Ostrza Nożyc III.\n- Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.\n- Krwawe Ostrza Nożyc nie spadają poniżej 1.\n- Przy Krwawych Ostrzach Nożyc II zyskuje Wzrost Poziomu Ataku 1 i Spadek Poziomu Obrony 1 proporcjonalnie do wartości\n- Przy Krwawych Ostrzach Nożyc III zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości
859. [Słowo kluczowe [BloodScissorPersonalityThird] — nazwa] 핏빛 가위날 III
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalityThird].name
   kontekst: identyfikator tagu w tekstach: `[BloodScissorPersonalityThird]`
   limit: do 50 znaków
   EN: Blood-tinged Scissorblades III
   PL: Krwawe Ostrza Nożyc III
860. [Słowo kluczowe [BloodScissorPersonalityThird] — opis] - 최댓값: 30\n- 핏빛 가위날 3단계\n- 턴 시작시 수치 5 당, 공격 레벨 증가 1 얻음\n- 핏빛 가위날이 10 이상이면, 핏빛 가위날 II로 전환됨.\n- 핏빛 가위날이 20 이상이면, 핏빛 가위날 III으로 전환됨.\n- 핏빛 가위날이 소모되어, 부족해지면 이전 단계가 됨.\n- 핏빛 가위날은 1 미만으로 감소하지 않음.\n- 핏빛 가위날 II면, 수치에 비례하여 공격 레벨 증가 1, 방어 레벨 감소 1을 얻음\n- 핏빛 가위날 III이면, 수치에 비례하여 공격 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=BloodScissorPersonalityThird].desc
   limit: do 730 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 30\n- Stage 3 Blood-tinged Scissorblades\n- Turn Start: gain 1 Offense Level Up for every 5 Stack\n- At 10+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades II.\n- At 20+ Blood-tinged Scissorblades, converts to Blood-tinged Scissorblades III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- Blood-tinged Scissorblades does not drop below 1.\n- At Blood-tinged Scissorblades II, gain 1 Offense Level Up and 1 Defense Level Down based on the Stack\n- At Blood-tinged Scissorblades III, gain 1 Offense Level Up based on the Stack
   PL: - Maks. wartość: 30\n- Krwawe Ostrza Nożyc, stopień 3\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 1\n- Przy Krwawych Ostrzach Nożyc 10 lub więcej zmienia się w Krwawe Ostrza Nożyc II.\n- Przy Krwawych Ostrzach Nożyc 20 lub więcej zmienia się w Krwawe Ostrza Nożyc III.\n- Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.\n- Krwawe Ostrza Nożyc nie spadają poniżej 1.\n- Przy Krwawych Ostrzach Nożyc II zyskuje Wzrost Poziomu Ataku 1 i Spadek Poziomu Obrony 1 proporcjonalnie do wartości\n- Przy Krwawych Ostrzach Nożyc III zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości
861. [Słowo kluczowe [LineCuttingPersonality] — nazwa] 재봉 대상
   źródło: BattleKeywords.json :: dataList[id=LineCuttingPersonality].name
   kontekst: identyfikator tagu w tekstach: `[LineCuttingPersonality]`
   limit: do 40 znaków
   EN: Sewing Target
   PL: Cel Szycia
862. [Słowo kluczowe [LineCuttingPersonality] — opis] - 최댓값: 1\n- 출혈당 받는 피해량 +0.5% (최대 10%)\n- 턴 종료 시, 1 감소
   źródło: BattleKeywords.json :: dataList[id=LineCuttingPersonality].desc
   limit: do 130 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 1\n- Take +0.5% damage for every Bleed on self (max 10%)\n- Turn End: reduced by 1
   PL: - Maks. wartość: 1\n- Za każdy punkt Krwawienia otrzymywane obrażenia +0,5% (maks. 10%)\n- Na koniec tury maleje o 1
863. [Słowo kluczowe [Snare] — nazwa] 올가미
   źródło: BattleKeywords.json :: dataList[id=Snare].name
   kontekst: identyfikator tagu w tekstach: `[Snare]`
   limit: do 40 znaków
   EN: Lasso
   PL: Pętla
864. [Słowo kluczowe [Snare] — opis] - 최댓값 : 3\n- 턴 종료시 자신의 현재 속도만큼 파열 위력 얻음 (최대 5), 다음 턴에 속박 1 얻음\n- 턴 종료시 수치 1 감소
   źródło: BattleKeywords.json :: dataList[id=Snare].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 3\n- Turn End: gain Rupture Potency equal to this unit's current Speed value (max 5), and gain 1 Bind next turn\n- Turn End: reduced by 1
   PL: - Maks. wartość: 3\n- Na koniec tury zyskuje moc Rozerwania równą własnej obecnej szybkości (maks. 5) i Spętanie 1 na następną turę\n- Na koniec tury wartość maleje o 1
865. [Słowo kluczowe [BloodyHandGregFirst] — nazwa] 피로 물든 손
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregFirst].name
   kontekst: identyfikator tagu w tekstach: `[BloodyHandGregFirst]`
   limit: do 40 znaków
   EN: Bloodied Hand
   PL: Ręka Zbroczona Krwią
866. [Słowo kluczowe [BloodyHandGregFirst] — opis] - 최댓값 : 10\n- 피로 물든 손 1단계\n- 피로 물든 손이 10 이상이면, 피로 물든 손 II 로 전환됨.\n- 피로 물든 손이 20 이상이면, 피로 물든 손 III 으로 전환됨.\n- 피로 물든 손이 소모되어, 부족해지면 이전 단계가 됨.\n- 피로 물든 손 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 피로 물든 손 III이면, 수치에 비례하여 공격 레벨 증가 1을 얻고, 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregFirst].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Stage 1 Bloodied Hand\n- At 10+ Bloodied Hand, converts to Bloodied Hand II.\n- At 20+ Bloodied Hand, converts to Bloodied Hand III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- At Bloodied Hand II, gain 1 Offense Level Up based on the Stack\n- At Bloodied Hand III, gain 1 Offense Level Up based on the Stack, and additionally inflict 1 Rupture and 1 Bleed On Hit with Base Skills
   PL: - Maks. wartość: 10\n- Ręka Zbroczona Krwią, stopień 1\n- Przy Ręce Zbroczonej Krwią 10 lub więcej zmienia się w Rękę Zbroczoną Krwią II.\n- Przy Ręce Zbroczonej Krwią 20 lub więcej zmienia się w Rękę Zbroczoną Krwią III.\n- Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.\n- Przy Ręce Zbroczonej Krwią II zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości\n- Przy Ręce Zbroczonej Krwią III zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości, a przy każdym trafieniu umiejętnością bazową nakłada dodatkowo Rozerwanie 1 i Krwawienie 1
867. [Słowo kluczowe [BloodyHandGregSecond] — nazwa] 피로 물든 손 II
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregSecond].name
   kontekst: identyfikator tagu w tekstach: `[BloodyHandGregSecond]`
   limit: do 40 znaków
   EN: Bloodied Hand II
   PL: Ręka Zbroczona Krwią II
868. [Słowo kluczowe [BloodyHandGregSecond] — opis] - 최댓값 : 20\n- 피로 물든 손 2단계\n- 턴 시작시, 수치 10당 공격 레벨 증가 1 얻음\n- 피로 물든 손이 10 이상이면, 피로 물든 손 II 로 전환됨.\n- 피로 물든 손이 20 이상이면, 피로 물든 손 III 으로 전환됨.\n- 피로 물든 손이 소모되어, 부족해지면 이전 단계가 됨.\n- 피로 물든 손 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 피로 물든 손 III이면, 수치에 비례하여 공격 레벨 증가 1을 얻고, 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregSecond].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 20\n- Stage 2 Bloodied Hand\n- Turn Start: gain 1 Offense Level Up for every 10 Stack\n- At 10+ Bloodied Hand, converts to Bloodied Hand II.\n- At 20+ Bloodied Hand, converts to Bloodied Hand III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- At Bloodied Hand II, gain 1 Offense Level Up based on the Stack\n- At Bloodied Hand III, gain 1 Offense Level Up based on the Stack, and additionally inflict 1 Rupture and 1 Bleed On Hit with Base Skills
   PL: - Maks. wartość: 20\n- Ręka Zbroczona Krwią, stopień 2\n- Na początku tury za każde 10 punktów wartości zyskuje Wzrost Poziomu Ataku 1\n- Przy Ręce Zbroczonej Krwią 10 lub więcej zmienia się w Rękę Zbroczoną Krwią II.\n- Przy Ręce Zbroczonej Krwią 20 lub więcej zmienia się w Rękę Zbroczoną Krwią III.\n- Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.\n- Przy Ręce Zbroczonej Krwią II zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości\n- Przy Ręce Zbroczonej Krwią III zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości, a przy każdym trafieniu umiejętnością bazową nakłada dodatkowo Rozerwanie 1 i Krwawienie 1
869. [Słowo kluczowe [BloodyHandGregThird] — nazwa] 피로 물든 손 III
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregThird].name
   kontekst: identyfikator tagu w tekstach: `[BloodyHandGregThird]`
   limit: do 40 znaków
   EN: Bloodied Hand III
   PL: Ręka Zbroczona Krwią III
870. [Słowo kluczowe [BloodyHandGregThird] — opis] - 최댓값 : 30\n- 피로 물든 손 3단계\n- 턴 시작시, 수치 10당 공격 레벨 증가 1 얻음\n- 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여\n- 피로 물든 손이 10 이상이면, 피로 물든 손 II 로 전환됨.\n- 피로 물든 손이 20 이상이면, 피로 물든 손 III 으로 전환됨.\n- 피로 물든 손이 소모되어, 부족해지면 이전 단계가 됨.\n- 피로 물든 손 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 피로 물든 손 III이면, 수치에 비례하여 공격 레벨 증가 1을 얻고, 기본 스킬 적중시마다 파열 1, 출혈 1 추가로 부여
   źródło: BattleKeywords.json :: dataList[id=BloodyHandGregThird].desc
   limit: do 700 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 30\n- Stage 3 Bloodied Hand\n- Turn Start: gain 1 Offense Level Up for every 10 Stack\n- On Hit with Base Skills: additionally inflict 1 Rupture and 1 Bleed\n- At 10+ Bloodied Hand, converts to Bloodied Hand II.\n- At 20+ Bloodied Hand, converts to Bloodied Hand III.\n- Reverts to previous Stage when the Stack drops below the requirements.\n- At Bloodied Hand II, gain 1 Offense Level Up based on the Stack\n- At Bloodied Hand III, gain 1 Offense Level Up based on the Stack, and additionally inflict 1 Rupture and 1 Bleed On Hit with Base Skills
   PL: - Maks. wartość: 30\n- Ręka Zbroczona Krwią, stopień 3\n- Na początku tury za każde 10 punktów wartości zyskuje Wzrost Poziomu Ataku 1\n- Przy każdym trafieniu umiejętnością bazową nakłada dodatkowo Rozerwanie 1 i Krwawienie 1\n- Przy Ręce Zbroczonej Krwią 10 lub więcej zmienia się w Rękę Zbroczoną Krwią II.\n- Przy Ręce Zbroczonej Krwią 20 lub więcej zmienia się w Rękę Zbroczoną Krwią III.\n- Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.\n- Przy Ręce Zbroczonej Krwią II zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości\n- Przy Ręce Zbroczonej Krwią III zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości, a przy każdym trafieniu umiejętnością bazową nakłada dodatkowo Rozerwanie 1 i Krwawienie 1
871. [Słowo kluczowe [WornHeartGreg] — nazwa] 닳아버린 마음
   źródło: BattleKeywords.json :: dataList[id=WornHeartGreg].name
   kontekst: identyfikator tagu w tekstach: `[WornHeartGreg]`
   limit: do 40 znaków
   EN: Ailing Heart
   PL: Zużyte Serce
872. [Słowo kluczowe [WornHeartGreg] — opis] - 최댓값 : 10\n- 턴 종료시, 수치 1 증가\n- 턴 시작시 수치 3당 방어 레벨 증가 1 얻음\n- 자신의 체력이 50% 미만이면 수치 3당 방어 레벨이 1 증가함\n- 자신의 현재 체력이 최대 체력의 40% 미만이면, 기본 스킬 적중시 피해량의 (수치 x 5)% 만큼 체력 회복 (최소 1. 소수점 버림. 스킬 당 최대 30 회복)
   źródło: BattleKeywords.json :: dataList[id=WornHeartGreg].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Turn End: gain 1 Stack\n- Turn Start: gain 1 Defense Level Up for every 3 Stack\n- At 50%- HP, gain 1 Defense Level for every 3 Stack\n- At 40%- HP, On Hit with Base Skills, heal (Stack x 5)% of damage dealt On Hit as HP (min 1; rounded down; heal up to 30 HP per Skill)
   PL: - Maks. wartość: 10\n- Na koniec tury rośnie o 1\n- Na początku tury za każde 3 punkty wartości zyskuje Wzrost Poziomu Obrony 1\n- Przy własnym HP poniżej 50% poziom obrony rośnie o 1 za każde 3 punkty wartości\n- Przy obecnym HP poniżej 40% maks. HP po trafieniu umiejętnością bazową odzyskuje HP równe (wartość x 5)% obrażeń (min. 1; z zaokrągleniem w dół; maks. 30 na umiejętność)
873. [Słowo kluczowe [BloomingThornsRodionFirst] — nazwa] 피어나는 가시
   źródło: BattleKeywords.json :: dataList[id=BloomingThornsRodionFirst].name
   kontekst: identyfikator tagu w tekstach: `[BloomingThornsRodionFirst]`
   limit: do 40 znaków
   EN: Blooming Thorn
   PL: Kwitnący Cierń
874. [Słowo kluczowe [BloomingThornsRodionFirst] — opis] - 최댓값 : 10\n- 피어나는 가시 1단계\n- 수치 2당 방어 레벨 1 증가 (최대 5)\n- 피격 시 공격자에게 출혈 1 부여 후 수치 1 감소\n- [라만차랜드 공주 로쟈 인격 전용 효과]\n· 수치가 최대치면 다음 단계로 전환.\n· 기본 스킬 코인 효과의 출혈, 파열 위력 부여량이 (현재 단계 - 1)만큼 증가.\n·  피어나는 가시가 소모되어 부족해지면 이전 단계가 됨.
   źródło: BattleKeywords.json :: dataList[id=BloomingThornsRodionFirst].desc
   limit: do 550 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Stage 1 Blooming Thorn\n- Gain 1 Defense Level for every 2 Stack (max 5)\n- When hit, inflict 1 Bleed against the attacker and lose 1 Stack\n- [The Princess of La Manchaland Rodion Only]\n· At max Stack, convert to the next Stage of this effect.\n· Inflict +(Stage - 1) more Bleed and Rupture Potency using this unit's Base Attack Skill Coin effects.\n· Reverts to previous Stage when the Stack drops below the requirements.
   PL: - Maks. wartość: 10\n- Kwitnący Cierń, stopień 1\n- Za każde 2 punkty wartości poziom obrony +1 (maks. 5)\n- Po przyjęciu ciosu nakłada na atakującego Krwawienie 1, a wartość maleje o 1\n- [Efekt tylko dla Tożsamości Księżniczka La Manchalandu Rodion]\n· Przy maks. wartości przechodzi na następny stopień.\n· Moc Krwawienia i Rozerwania nakładana efektami monet umiejętności bazowych rośnie o (obecny stopień - 1).\n· Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.
875. [Słowo kluczowe [BloomingThornsRodionSecond] — nazwa] 피어나는 가시 II
   źródło: BattleKeywords.json :: dataList[id=BloomingThornsRodionSecond].name
   kontekst: identyfikator tagu w tekstach: `[BloomingThornsRodionSecond]`
   limit: do 40 znaków
   EN: Blooming Thorn II
   PL: Kwitnący Cierń II
876. [Słowo kluczowe [BloomingThornsRodionSecond] — opis] - 최댓값 : 20\n- 피어나는 가시 2단계\n- 수치 2당 방어 레벨 1 증가 (최대 5)\n- 피격 시 공격자에게 출혈 1 부여 후 수치 1 감소\n- [라만차랜드 공주 로쟈 인격 전용 효과]\n· 수치가 최대치면 다음 단계로 전환.\n· 기본 스킬 코인 효과의 출혈, 파열 위력 부여량이 (현재 단계 - 1)만큼 증가.\n·  피어나는 가시가 소모되어 부족해지면 이전 단계가 됨.
   źródło: BattleKeywords.json :: dataList[id=BloomingThornsRodionSecond].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 20\n- Stage 2 Blooming Thorn\n- Gain 1 Defense Level for every 2 Stack (max 5)\n- When hit, inflict 1 Bleed against the attacker and lose 1 Stack\n- [The Princess of La Manchaland Rodion Only]\n· At max Stack, convert to the next Stage of this effect.\n· Inflict +(Stage - 1) more Bleed and Rupture using this unit's Base Attack Skill Coin effects.\n· Reverts to previous Stage when the Stack drops below the requirements.
   PL: - Maks. wartość: 20\n- Kwitnący Cierń, stopień 2\n- Za każde 2 punkty wartości poziom obrony +1 (maks. 5)\n- Po przyjęciu ciosu nakłada na atakującego Krwawienie 1, a wartość maleje o 1\n- [Efekt tylko dla Tożsamości Księżniczka La Manchalandu Rodion]\n· Przy maks. wartości przechodzi na następny stopień.\n· Moc Krwawienia i Rozerwania nakładana efektami monet umiejętności bazowych rośnie o (obecny stopień - 1).\n· Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.
877. [Słowo kluczowe [BloomingThornsRodionThird] — nazwa] 피어나는 가시 III
   źródło: BattleKeywords.json :: dataList[id=BloomingThornsRodionThird].name
   kontekst: identyfikator tagu w tekstach: `[BloomingThornsRodionThird]`
   limit: do 40 znaków
   EN: Blooming Thorn III
   PL: Kwitnący Cierń III
878. [Słowo kluczowe [BloomingThornsRodionThird] — opis] - 최댓값 : 30\n- 피어나는 가시 3단계\n- 수치 2당 방어 레벨 1 증가 (최대 5)\n- 피격 시 공격자에게 출혈 1 부여 후 수치 1 감소\n- [라만차랜드 공주 로쟈 인격 전용 효과]\n· 수치가 최대치면 다음 단계로 전환.\n· 기본 스킬 코인 효과의 출혈, 파열 위력 부여량이 (현재 단계 - 1)만큼 증가.\n·  피어나는 가시가 소모되어 부족해지면 이전 단계가 됨.
   źródło: BattleKeywords.json :: dataList[id=BloomingThornsRodionThird].desc
   limit: do 540 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 30\n- Stage 3 Blooming Thorn\n- Gain 1 Defense Level for every 2 Stack (max 5)\n- When hit, inflict 1 Bleed against the attacker and lose 1 Stack\n- [The Princess of La Manchaland Rodion Only]\n· At max Stack, convert to the next Stage of this effect.\n· Inflict +(Stage - 1) more Bleed and Rupture using this unit's Base Attack Skill Coin effects.\n· Reverts to previous Stage when the Stack drops below the requirements.
   PL: - Maks. wartość: 30\n- Kwitnący Cierń, stopień 3\n- Za każde 2 punkty wartości poziom obrony +1 (maks. 5)\n- Po przyjęciu ciosu nakłada na atakującego Krwawienie 1, a wartość maleje o 1\n- [Efekt tylko dla Tożsamości Księżniczka La Manchalandu Rodion]\n· Przy maks. wartości przechodzi na następny stopień.\n· Moc Krwawienia i Rozerwania nakładana efektami monet umiejętności bazowych rośnie o (obecny stopień - 1).\n· Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.
879. [Słowo kluczowe [FestivalFeverRodion] — nazwa] 축제의 열기
   źródło: BattleKeywords.json :: dataList[id=FestivalFeverRodion].name
   kontekst: identyfikator tagu w tekstach: `[FestivalFeverRodion]`
   limit: do 40 znaków
   EN: Festive Fever
   PL: Festynowy Żar
880. [Słowo kluczowe [FestivalFeverRodion] — opis] - 최댓값 : 10\n- 턴 종료시 소멸\n- 수치당 출혈이 부여된 대상에게 가하는 피해량 +1.5%\n- 혈찬을 소모하거나 얻는 스킬이면, 대신 수치당 가하는 피해량 +3%
   źródło: BattleKeywords.json :: dataList[id=FestivalFeverRodion].desc
   limit: do 240 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 10\n- Expires at Turn End\n- Against targets that have Bleed: deal +1.5% damage for every Stack\n- Skills that consume or gain Bloodfeast deal +3% damage for every Stack instead
   PL: - Maks. wartość: 10\n- Znika na koniec tury\n- Za każdy punkt wartości obrażenia zadawane celom z Krwawieniem +1,5%\n- W umiejętnościach, które zużywają lub dają Krwawą Ucztę, zamiast tego zadawane obrażenia +3% za punkt wartości
881. [Słowo kluczowe [VibrationSpring] — nazwa] 진동 - 태엽감기
   źródło: BattleKeywords.json :: dataList[id=VibrationSpring].name
   kontekst: identyfikator tagu w tekstach: `[VibrationSpring]`
   limit: do 40 znaków
   EN: Tremor - Clockwinding
   PL: Drżenie - Nakręcanie
882. [Słowo kluczowe [VibrationSpring] — opis] - 속도 최댓값 +2\n- 자신이 스킬, 코인 효과로 진동 위력이나 진동 횟수를 부여할 때, 자신의 진동 횟수를 1 소모하여 부여량 +1\n- 진동 폭발 스킬로 피격 시, 효과 위력만큼 흐트러짐 손상\n- 턴 종료 시 횟수 1 감소\n- (진동 위력 및 횟수를 증가, 감소시키는 효과를 동일하게 적용받음)
   źródło: BattleKeywords.json :: dataList[id=VibrationSpring].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Speed + 2\n- Consume Tremor Count on self to inflict 1 more of Tremor Potency or Count when inflicting them with this unit's Skill or Coin effects\n- When hit by Skills that trigger Tremor Burst, raise the Stagger Threshold by the effect's Potency\n- Turn End: reduce the Count by 1\n- (Interacts the same way as normal Tremor does to effects that raise or reduce Tremor Potency/Count)
   PL: - Maks. szybkość +2\n- Gdy efekt własnej umiejętności lub monety nakłada moc lub licznik Drżenia, zużywa 1 licznik własnego Drżenia i nakładana wartość +1\n- Po trafieniu umiejętnością z Wybuchem Drżenia otrzymuje obrażenia przełamania równe mocy efektu\n- Na koniec tury licznik -1\n- (efekty zwiększające i zmniejszające moc i licznik Drżenia działają tak samo)
883. [Słowo kluczowe [DevyatDimensionalSackSinclair] — nazwa] 딜리버리 캐리어 - 싱클레어
   źródło: BattleKeywords.json :: dataList[id=DevyatDimensionalSackSinclair].name
   kontekst: identyfikator tagu w tekstach: `[DevyatDimensionalSackSinclair]`
   limit: do 40 znaków
   EN: Courier Trunk - Sinclair
   PL: Courier Trunk - Sinclair
884. [Słowo kluczowe [DevyatDimensionalSackSinclair] — opis] - 기본값 : 0\n- 턴 시작 시, 3 얻음\n- 스택은 퇴각 시 사라지지 않고 저장됨\n- 10 이상이면, 속도 최솟값, 최댓값 1 증가\n- 20 이상이면, 합 위력 증가 1, 타격 피해량 증가 1 얻음\n- 30 이상이면,\n· 스킬 사용 시 최대 체력의 (스택/3)%만큼 체력 피해와 (스택/3)만큼의 정신력 피해를 받음\n· 턴 종료 시 최대 체력의 (스택/2)%만큼 체력 피해와 (스택/2)만큼 정신력 피해를 받음 (퇴각 전에 적용됨)
   źródło: BattleKeywords.json :: dataList[id=DevyatDimensionalSackSinclair].desc
   limit: do 490 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Base Value: 0\n- Turn Start: gain 3 Stack\n- Stack does not expire upon Retreat; it is stored instead\n- At 10+ Stack: raise Min & Max Speed values by 1\n- At 20+ Stack: Gain 1 Clash Power Up and 1 Blunt Damage Up\n- At 30+ Stack:\n· On Skill Use, take (Stack/3)% HP damage and (Stack/3) SP damage\n· On Turn End, take (Stack/2)% HP damage and (Stack/2) SP damage (applies before Retreat)
   PL: - Wartość bazowa: 0\n- Na początku tury zyskuje 3\n- Wartość nie znika przy odwrocie, lecz zostaje zachowana\n- Przy 10 lub więcej minimalna i maksymalna szybkość +1\n- Przy 20 lub więcej zyskuje Wzrost Siły Starcia 1 i Wzrost Obrażeń od Uderzenia 1\n- Przy 30 lub więcej:\n· przy użyciu umiejętności otrzymuje obrażenia HP równe (wartość/3)% maks. HP i (wartość/3) obrażeń Poczytalności\n· na koniec tury otrzymuje obrażenia HP równe (wartość/2)% maks. HP i (wartość/2) obrażeń Poczytalności (przed odwrotem)
885. [Słowo kluczowe [Zazen] — nazwa] 참선
   źródło: BattleKeywords.json :: dataList[id=Zazen].name
   kontekst: identyfikator tagu w tekstach: `[Zazen]`
   limit: do 40 znaków
   EN: Dhyāna
   PL: Medytacja Zen
886. [Słowo kluczowe [Zazen] — opis] - 최댓값 : 108\n- 수치당 가하는 피해량 +1%
   źródło: BattleKeywords.json :: dataList[id=Zazen].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 108\n- Deal +1% damage for every Stack
   PL: - Maks. wartość: 108\n- Za każdy punkt wartości zadawane obrażenia +1%
887. [Słowo kluczowe [Zazen] — podsumowanie] 가하는 피해량 증가
   źródło: BattleKeywords.json :: dataList[id=Zazen].summary
   limit: do 120 znaków
   EN: Deal more damage
   PL: Większe zadawane obrażenia
888. [Słowo kluczowe [SwirlingBloodPersonality] — nazwa] 일렁임【혈귀】
   źródło: BattleKeywords.json :: dataList[id=SwirlingBloodPersonality].name
   kontekst: identyfikator tagu w tekstach: `[SwirlingBloodPersonality]`
   limit: do 40 znaków
   EN: Shimmering【Bloodfiend】
   PL: Falowanie [Krwiopijca]
889. [Słowo kluczowe [SwirlingBloodPersonality] — opis] - 최댓값: 50\n- 이 버프가 있는 동안 보호막 체력이 받는 출혈 피해는 혈찬이 됨.\n- 부여될 때 수치만큼 보호막 체력을 얻음.\n- 턴 종료시 제거됨.
   źródło: BattleKeywords.json :: dataList[id=SwirlingBloodPersonality].desc
   limit: do 270 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 50\n- As long as this effect exists, all Bleed damage taken by the Shield HP is converted to Bloodfeast.\n- Gain Shield HP equal to the Stack at the moment of its application\n- Expires at Turn End
   PL: - Maks. wartość: 50\n- Dopóki działa ten efekt, obrażenia od Krwawienia zadane Tarczy stają się Krwawą Ucztą.\n- Po nałożeniu zyskuje Tarczę równą wartości.\n- Znika na koniec tury.
890. [Słowo kluczowe [BloodArmorPersonalityFirst] — nazwa] 경혈
   źródło: BattleKeywords.json :: dataList[id=BloodArmorPersonalityFirst].name
   kontekst: identyfikator tagu w tekstach: `[BloodArmorPersonalityFirst]`
   limit: do 40 znaków
   EN: Hardblood
   PL: Twarda Krew
891. [Słowo kluczowe [BloodArmorPersonalityFirst] — opis] - 최댓값: 10\n- 경혈 1단계\n- 경혈이 10 이상이면, 경혈 II로 전환됨.\n- 경혈이 20 이상이면, 경혈 III으로 전환됨.\n- 경혈이 소모되어, 부족해지면 이전 단계가 됨.\n- 경혈은 1 미만으로 감소하지 않음.\n- 경혈 10 당, 속도 최솟값, 최댓값 1 증가\n- 경혈 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 경혈 III이면, 수치에 비례하여 공격 레벨 증가 1 얻음, 방어 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=BloodArmorPersonalityFirst].desc
   limit: do 570 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 10\n- Stage 1 Hardblood\n- At 10+ Hardblood, converts to Hardblood II.\n- At 20+ Hardblood, converts to Hardblood III.\n- Reverts to the previous Stage when the Stack drops below the requirements.\n- Hardblood does not drop below 1.\n- Raise Min & Max Speed values by 1 for every 10 Hardblood\n- At Hardblood II, gain 1 Offense Level Up based on the Stack\n- At Hardblood III, gain 1 Offense Level Up and 1 Defense Level Up based on the Stack
   PL: - Maks. wartość: 10\n- Twarda Krew, stopień 1\n- Przy Twardej Krwi 10 lub więcej zmienia się w Twardą Krew II.\n- Przy Twardej Krwi 20 lub więcej zmienia się w Twardą Krew III.\n- Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.\n- Twarda Krew nie spada poniżej 1.\n- Za każde 10 punktów Twardej Krwi minimalna i maksymalna szybkość +1\n- Przy Twardej Krwi II zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości\n- Przy Twardej Krwi III zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1 proporcjonalnie do wartości
892. [Słowo kluczowe [BloodArmorPersonalitySecond] — nazwa] 경혈 II
   źródło: BattleKeywords.json :: dataList[id=BloodArmorPersonalitySecond].name
   kontekst: identyfikator tagu w tekstach: `[BloodArmorPersonalitySecond]`
   limit: do 40 znaków
   EN: Hardblood II
   PL: Twarda Krew II
893. [Słowo kluczowe [BloodArmorPersonalitySecond] — opis] - 최댓값: 20\n- 경혈 2단계\n- 턴 시작시 수치 5 당 공격 레벨 증가 1 얻음\n- 속도 최솟값, 최댓값 1 증가\n- 경혈이 10 이상이면, 경혈 II로 전환됨.\n- 경혈이 20 이상이면, 경혈 III으로 전환됨.\n- 경혈이 소모되어, 부족해지면 이전 단계가 됨.\n- 경혈은 1 미만으로 감소하지 않음.\n- 경혈 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 경혈 III이면, 수치에 비례하여 공격 레벨 증가 1 얻음, 방어 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=BloodArmorPersonalitySecond].desc
   limit: do 610 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 20\n- Stage 2 Hardblood\n- Turn Start: gain 1 Offense Level Up for every 5 Stack\n- Raise Min & Max Speed values by 1\n- At 10+ Hardblood, converts to Hardblood II.\n- At 20+ Hardblood, converts to Hardblood III.\n- Reverts to the previous Stage when the Stack drops below the requirements.\n- Hardblood does not drop below 1.\n- At Hardblood II, gain 1 Offense Level Up based on the Stack\n- At Hardblood III, gain 1 Offense Level Up and 1 Defense Level Up based on the Stack
   PL: - Maks. wartość: 20\n- Twarda Krew, stopień 2\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 1\n- Minimalna i maksymalna szybkość +1\n- Przy Twardej Krwi 10 lub więcej zmienia się w Twardą Krew II.\n- Przy Twardej Krwi 20 lub więcej zmienia się w Twardą Krew III.\n- Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.\n- Twarda Krew nie spada poniżej 1.\n- Przy Twardej Krwi II zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości\n- Przy Twardej Krwi III zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1 proporcjonalnie do wartości
894. [Słowo kluczowe [BloodArmorPersonalityThird] — nazwa] 경혈 III
   źródło: BattleKeywords.json :: dataList[id=BloodArmorPersonalityThird].name
   kontekst: identyfikator tagu w tekstach: `[BloodArmorPersonalityThird]`
   limit: do 40 znaków
   EN: Hardblood III
   PL: Twarda Krew III
895. [Słowo kluczowe [BloodArmorPersonalityThird] — opis] - 최댓값: 30\n- 경혈 3단계\n- 턴 시작시 수치 5 당 공격 레벨 증가 1, 방어 레벨 증가 1 얻음\n- 속도 최솟값, 최댓값 2 증가\n- 경혈이 10 이상이면, 경혈 II로 전환됨.\n- 경혈이 20 이상이면, 경혈 III으로 전환됨.\n- 경혈이 소모되어, 부족해지면 이전 단계가 됨.\n- 경혈은 1 미만으로 감소하지 않음.\n- 경혈 II면, 수치에 비례하여 공격 레벨 증가 1 얻음\n- 경혈 III이면, 수치에 비례하여 공격 레벨 증가 1 얻음, 방어 레벨 증가 1 얻음
   źródło: BattleKeywords.json :: dataList[id=BloodArmorPersonalityThird].desc
   limit: do 640 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 30\n- Stage 3 Hardblood\n- Turn Start: gain 1 Offense Level Up and 1 Defense Level Up for every 5 Stack\n- Raise Min & Max Speed values by 2\n- At 10+ Hardblood, converts to Hardblood II.\n- At 20+ Hardblood, converts to Hardblood III.\n- Reverts to the previous Stage when the Stack drops below the requirements.\n- Hardblood does not drop below 1.\n- At Hardblood II, gain 1 Offense Level Up based on the Stack\n- At Hardblood III, gain 1 Offense Level Up and 1 Defense Level Up based on the Stack
   PL: - Maks. wartość: 30\n- Twarda Krew, stopień 3\n- Na początku tury za każde 5 punktów wartości zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1\n- Minimalna i maksymalna szybkość +2\n- Przy Twardej Krwi 10 lub więcej zmienia się w Twardą Krew II.\n- Przy Twardej Krwi 20 lub więcej zmienia się w Twardą Krew III.\n- Gdy po zużyciu wartości zabraknie, wraca do poprzedniego stopnia.\n- Twarda Krew nie spada poniżej 1.\n- Przy Twardej Krwi II zyskuje Wzrost Poziomu Ataku 1 proporcjonalnie do wartości\n- Przy Twardej Krwi III zyskuje Wzrost Poziomu Ataku 1 i Wzrost Poziomu Obrony 1 proporcjonalnie do wartości
896. [Słowo kluczowe [SadLamanchaland] — nazwa] 책임감
   źródło: BattleKeywords.json :: dataList[id=SadLamanchaland].name
   kontekst: identyfikator tagu w tekstach: `[SadLamanchaland]`
   limit: do 40 znaków
   EN: Responsibility
   PL: Poczucie Odpowiedzialności
897. [Słowo kluczowe [SadLamanchaland] — opis] - 최댓값: 1\n- 합 위력 +1\n- 가하는 피해량 +20%\n- 받는 피해량 +20%
   źródło: BattleKeywords.json :: dataList[id=SadLamanchaland].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Value: 1\n- Clash Power +1\n- Deal +20% damage\n- Take +20% damage
   PL: - Maks. wartość: 1\n- Siła starcia +1\n- Zadawane obrażenia +20%\n- Otrzymywane obrażenia +20%
898. [Słowo kluczowe [FreishutzOutisEgoBullet_1st] — nazwa] 첫번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_1st].name
   kontekst: identyfikator tagu w tekstach: `[FreishutzOutisEgoBullet_1st]`
   limit: do 40 znaków
   EN: The First Magic Bullet
   PL: Pierwsza Zaczarowana Kula
899. [Słowo kluczowe [FreishutzOutisEgoBullet_1st] — opis] - 가하는 피해량 +20%\n- 대상에게 피해량만큼 흐트러짐 손상을 입힘 (최대 30)
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_1st].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deals +20% damage\n- Raise the target's Stagger Threshold by damage dealt (max 30)
   PL: - Zadawane obrażenia +20%\n- Zadaje celowi obrażenia przełamania równe zadanym obrażeniom (maks. 30)
900. [Słowo kluczowe [FreishutzOutisEgoBullet_2nd] — nazwa] 두번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_2nd].name
   kontekst: identyfikator tagu w tekstach: `[FreishutzOutisEgoBullet_2nd]`
   limit: do 40 znaków
   EN: The Second Magic Bullet
   PL: Druga Zaczarowana Kula
901. [Słowo kluczowe [FreishutzOutisEgoBullet_2nd] — opis] - 가하는 피해량 +10%\n- 메인 대상을 제외한 대상에게 피해를 입힘 (대상 수: 최대 4명), 메인 대상이 받는 피해는 0이 됨\n- 적중시 마비 3 부여
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_2nd].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +10% damage\n- Deal damage to targets other than the main target (max targets: 4); the main target takes 0 damage\n- On Hit, inflict 3 Paralyze
   PL: - Zadawane obrażenia +10%\n- Zadaje obrażenia celom innym niż główny (maks. 4 cele); obrażenia głównego celu wynoszą 0\n- Przy trafieniu nakłada Paraliż 3
902. [Słowo kluczowe [FreishutzOutisEgoBullet_3rd] — nazwa] 세번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_3rd].name
   kontekst: identyfikator tagu w tekstach: `[FreishutzOutisEgoBullet_3rd]`
   limit: do 40 znaków
   EN: The Third Magic Bullet
   PL: Trzecia Zaczarowana Kula
903. [Słowo kluczowe [FreishutzOutisEgoBullet_3rd] — opis] - 가하는 피해량 +20%\n- 공격 시작 전 가중치 2 증가\n- 적중시 대상에게 공격 위력 감소 2, 화상 10 부여
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_3rd].desc
   limit: do 140 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +20% damage\n- Before Attack: gain +2 Atk Weight\n- On Hit, inflict 2 Attack Power Down and 10 Burn
   PL: - Zadawane obrażenia +20%\n- Przed atakiem waga ataku +2\n- Przy trafieniu nakłada na cel Spadek Mocy Ataku 2 i Oparzenie 10
904. [Słowo kluczowe [FreishutzOutisEgoBullet_4th] — nazwa] 네번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_4th].name
   kontekst: identyfikator tagu w tekstach: `[FreishutzOutisEgoBullet_4th]`
   limit: do 40 znaków
   EN: The Fourth Magic Bullet
   PL: Czwarta Zaczarowana Kula
905. [Słowo kluczowe [FreishutzOutisEgoBullet_4th] — opis] - 가하는 피해량 +30%\n- 공격 시작 전 가중치 3 증가\n- 적중시 대상에게 피해량만큼 흐트러짐 손상을 입힘 (최대 20), 다음 턴에 취약 3 부여
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_4th].desc
   limit: do 210 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +30% damage\n- Before Attack: gain +3 Atk Weight\n- On Hit, raise the target's Stagger Threshold by damage dealt (max 20); then, inflict 3 Fragility next turn
   PL: - Zadawane obrażenia +30%\n- Przed atakiem waga ataku +3\n- Przy trafieniu zadaje celowi obrażenia przełamania równe zadanym obrażeniom (maks. 20) i nakłada na następną turę Podatność 3
906. [Słowo kluczowe [FreishutzOutisEgoBullet_5th] — nazwa] 다섯번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_5th].name
   kontekst: identyfikator tagu w tekstach: `[FreishutzOutisEgoBullet_5th]`
   limit: do 40 znaków
   EN: The Fifth Magic Bullet
   PL: Piąta Zaczarowana Kula
907. [Słowo kluczowe [FreishutzOutisEgoBullet_5th] — opis] - 가하는 피해량 +30%\n- 공격 시작 전 가중치 4 증가\n- 적중시 대상에게 화상 10 부여. 다음 턴에 공격 레벨 감소 4, 방어 레벨 감소 4 부여
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_5th].desc
   limit: do 200 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +30% damage\n- Before Attack: gain +4 Atk Weight\n- On Hit, inflict 10 Burn; then, inflict 4 Offense Level down and 4 Defense Level Down next turn
   PL: - Zadawane obrażenia +30%\n- Przed atakiem waga ataku +4\n- Przy trafieniu nakłada na cel Oparzenie 10. Nakłada na następną turę Spadek Poziomu Ataku 4 i Spadek Poziomu Obrony 4
908. [Słowo kluczowe [FreishutzOutisEgoBullet_6th] — nazwa] 여섯번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_6th].name
   kontekst: identyfikator tagu w tekstach: `[FreishutzOutisEgoBullet_6th]`
   limit: do 40 znaków
   EN: The Sixth Magic Bullet
   PL: Szósta Zaczarowana Kula
909. [Słowo kluczowe [FreishutzOutisEgoBullet_6th] — opis] - 공격 시작 전 가중치 6 증가\n- 적중시 대상에게 피해량만큼 흐트러짐 손상을 입힘 (최대 30)\n- 메인 타겟의 화상 7당 코인을 재사용함 (최대 2회 재사용)\n- 더하기 코인 스킬 기본 위력 16 감소\n- 빼기 코인 스킬 기본 위력 22 감소\n - 더하기 코인 위력 8 감소\n - 빼기 코인 위력 12 감소
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_6th].desc
   limit: do 370 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Before Attack: gain +6 Atk Weight\n- On Hit, raise the target's Stagger Threshold by damage dealt (max 30)\n- Reuse the Coin for every 7 Burn on the main target (2 times max)\n- Plus Coin Skill Base Power -16\n- Minus Coin Skill Base Power -22\n - Plus Coin Power -8\n - Minus Coin Power -12
   PL: - Przed atakiem waga ataku +6\n- Przy trafieniu zadaje celowi obrażenia przełamania równe zadanym obrażeniom (maks. 30)\n- Za każde 7 Oparzenia głównego celu ponownie używa monety (maks. 2 ponowne użycia)\n- Moc bazowa umiejętności z monetami dodatnimi -16\n- Moc bazowa umiejętności z monetami ujemnymi -22\n - Moc monet dodatnich -8\n - Moc monet ujemnych -12
910. [Słowo kluczowe [FreishutzOutisEgoBullet_7th] — nazwa] 일곱번째 마탄
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_7th].name
   kontekst: identyfikator tagu w tekstach: `[FreishutzOutisEgoBullet_7th]`
   limit: do 40 znaków
   EN: The Seventh Magic Bullet
   PL: Siódma Zaczarowana Kula
911. [Słowo kluczowe [FreishutzOutisEgoBullet_7th] — opis] - 가하는 피해량 +200%\n- 대상의 잃은 체력 1%당 피해량 +2.5% (최대 200%)\n- 공격 시작 전 대상이나 자신의 관통 속성 내성이 2.0 미만이면, 이 공격에 한해 취약(x2.0)으로 변경함\n- 공격 종료 시, 사망함
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBullet_7th].desc
   limit: do 310 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Deal +200% damage\n- Deal +2.5% damage for every 1% missing HP on target (max 200%)\n- Before Attack: for this attack, if the Pierce Damage Res. on target or on self are less than 2.0, change them to Fatal(x2.0)\n- Attack End: kills this unit
   PL: - Zadawane obrażenia +200%\n- Za każdy 1% utraconego HP celu obrażenia +2,5% (maks. 200%)\n- Jeśli przed atakiem odporność celu lub własna na Przebicie jest mniejsza niż 2,0, na czas tego ataku zmienia się na Podatność (x2,0)\n- Po ataku umiera
912. [Słowo kluczowe [FreishutzOutisEgoBulletCnt] — nazwa] 사수의 탄환
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBulletCnt].name
   kontekst: identyfikator tagu w tekstach: `[FreishutzOutisEgoBulletCnt]`
   limit: do 40 znaków
   EN: Marksman's Bullet
   PL: Kula Strzelca
913. [Słowo kluczowe [FreishutzOutisEgoBulletCnt] — opis] 사수의 탄환에 따라 사용하는 탄환이 달라짐
   źródło: BattleKeywords.json :: dataList[id=FreishutzOutisEgoBulletCnt].desc
   limit: do 120 znaków
   EN: Uses a different Ammo depending on Marksman's Bullet
   PL: Używana kula zależy od Kuli Strzelca
