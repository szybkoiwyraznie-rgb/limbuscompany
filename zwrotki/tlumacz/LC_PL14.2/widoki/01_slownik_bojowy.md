# Słownik bojowy — tagi umiejętności, grzechy, słowa kluczowe, statusy i Panika — Limbus Company

Fundament terminologii bojowej Limbus Company: przetłumacz ten dział w pierwszej kolejności, aby zachować spójność nazw statusów i tagów w umiejętnościach oraz Darach E.G.O.

Polski tekst wpisujesz w **jednej linii** po `PL:`. Znacznik `\n` oznacza łamanie linii w oknie gry — zachowaj go tam, gdzie napis ma mieć kilka wierszy. Nie zmieniaj linii `źródło:`, `limit:`, `tokeny:` ani `EN:`.

## Słowa kluczowe bitwy — BattleKeywords-schema
- plik gry: `BattleKeywords-schema.json` (opisy wyświetlane w dymkach pomocy podczas walki)

1. [Słowo kluczowe [RougeManagerTentacle] — nazwa] 소맷자락
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerTentacle].name
   kontekst: identyfikator tagu w tekstach: `[RougeManagerTentacle]`
   limit: do 40 znaków
   EN: Trailing Sleeve
   PL: Powłóczysty Rękaw
2. [Słowo kluczowe [RougeManagerTentacle] — opis] 받는 피해 -50%\n가중치 2 이상 E.G.O 스킬에 받는 피해 +100%
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerTentacle].desc
   limit: do 120 znaków
   tokeny: zachowaj dokładnie: \n
   EN: Take -50% damage\nTake +100% damage from E.G.O Skills with 2+ Atk Weight
   PL: Otrzymywane obrażenia -50%\nObrażenia otrzymywane od umiejętności E.G.O z wagą ataku 2 lub wyższą +100%
3. [Słowo kluczowe [RougeManagerTentacle] — tekst klimatyczny] 상냥하게 요람을 보듬다가도, 방향성에 어긋난 것을 매섭게 쳐내는 늘어진 자락
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerTentacle].flavor
   limit: do 170 znaków
   EN: A trailing sleeve hem that tenderly enfolds the cradle, yet ruthlessly sweeps aside anything that strays from the chosen course.
   PL: Luźny brzeg szaty, który czule otula kołyskę, lecz bezlitośnie odtrąca wszystko, co zboczy z obranego kierunku
4. [Słowo kluczowe [RougeManagerInterior] — nazwa] 붉은 신 맞이
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerInterior].name
   kontekst: identyfikator tagu w tekstach: `[RougeManagerInterior]`
   limit: do 40 znaków
   EN: Welcoming the Crimson God
   PL: Powitanie Szkarłatnego Boga
5. [Słowo kluczowe [RougeManagerInterior] — opis] - 최댓값: 40\n- 수치 1당 르루주 소속이 가하는 피해량 +5% (최대 +200%)\n- 수치 10당 르루주 소속의 합 위력 +1 (최대 +3)
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerInterior].desc
   limit: do 190 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Max Stack: 40\n- "Le Rouge" units deal +5% damage for every Stack (max 200%)\n- "Le Rouge" units gain Clash Power +1 for every 10 Stacks (max +3)
   PL: - Maks. wartość: 40\n- Za każdy punkt wartości obrażenia zadawane przez Le Rouge +5% (maks. +200%)\n- Za każde 10 punktów wartości siła starcia Le Rouge +1 (maks. +3)
6. [Słowo kluczowe [RougeManagerInterior] — tekst klimatyczny] 이 낡고 냄새나는 골목은 이제부터 르루주의 플래그십 스토어가 될 것이랍니다. 저희의 신께서 찾아오실 수 있도록 준비해야죠.
   źródło: BattleKeywords-schema.json :: dataList[id=RougeManagerInterior].flavor
   limit: do 240 znaków
   EN: This dilapidated, foul-smelling alley is to become Le Rouge's flagship fashion store. We will dress it, prepare it with everything in our power so that our new god may find Their way home.
   PL: Ten stary, cuchnący zaułek stanie się odtąd flagowym salonem Le Rouge. Musimy wszystko przygotować, by nasz Bóg mógł do nas trafić.

## Statusy i efekty bojowe — Bufs-schema
- plik gry: `Bufs-schema.json`

7. [Status [RougeManagerTentacle] — nazwa] 소맷자락
   źródło: Bufs-schema.json :: dataList[id=RougeManagerTentacle].name
   kontekst: identyfikator statusu w tekstach: `[RougeManagerTentacle]`
   (powtórzenie elementu 1 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
8. [Status [RougeManagerTentacle] — opis] 받는 피해 -50%\n가중치 2 이상 E.G.O 스킬에 받는 피해 +100%
   źródło: Bufs-schema.json :: dataList[id=RougeManagerTentacle].desc
   (powtórzenie elementu 2 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
9. [Status [RougeManagerTentacle] — tekst klimatyczny] 상냥하게 요람을 보듬다가도, 방향성에 어긋난 것을 매섭게 쳐내는 늘어진 자락
   źródło: Bufs-schema.json :: dataList[id=RougeManagerTentacle].flavor
   (powtórzenie elementu 3 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
10. [Status [RougeManagerInterior] — nazwa] 붉은 신 맞이
   źródło: Bufs-schema.json :: dataList[id=RougeManagerInterior].name
   kontekst: identyfikator statusu w tekstach: `[RougeManagerInterior]`
   (powtórzenie elementu 4 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
11. [Status [RougeManagerInterior] — opis] - 최댓값: 40\n- 수치 1당 르루주 소속이 가하는 피해량 +5% (최대 +200%)\n- 수치 10당 르루주 소속의 합 위력 +1 (최대 +3)
   źródło: Bufs-schema.json :: dataList[id=RougeManagerInterior].desc
   (powtórzenie elementu 5 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)
12. [Status [RougeManagerInterior] — tekst klimatyczny] 이 낡고 냄새나는 골목은 이제부터 르루주의 플래그십 스토어가 될 것이랍니다. 저희의 신께서 찾아오실 수 있도록 준비해야죠.
   źródło: Bufs-schema.json :: dataList[id=RougeManagerInterior].flavor
   (powtórzenie elementu 6 — nie wpisuj tu nic, tłumaczenie dziedziczy się samo)

## Statusy i efekty bojowe — Bufs
- plik gry: `Bufs.json`

13. [Status [MoreJoesu] — opis] - 탄환 - 죄수에 적용되는 효과\n- 탄환 - 죄수가 최대치가 될 때까지 필요한 만큼 자신의 보존 횟수를 소모하고, 소모한 보존 횟수 2당 탄환 - 죄수 1 얻음\n- 자신의 보존 횟수가 2 미만이면, 이 효과 발동하지 않음
   źródło: Bufs.json :: dataList[id=MoreJoesu].desc
   limit: do 320 znaków
   tokeny: zachowaj dokładnie: \n
   EN: - Effect applied to Ammo - Prisoner\n- Consume Preservation Count until this unit has max Ammo - Prisoner Stacks (Gain 1 Ammo - Prisoner for every 2 Preservation Count consumed)\n- If this unit has fewer than 2 Preservation Count, does not activate
   PL: - Efekt dotyczący Amunicji - Więźnia\n- Zużywa licznik Zachowania, aż Amunicja - Więzień osiągnie maksimum; za każde 2 zużyte punkty licznika zyskuje 1 Amunicję - Więźnia\n- Nie działa, jeśli licznik Zachowania wynosi mniej niż 2
